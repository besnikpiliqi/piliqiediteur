"""Contrôle « caisses » (plan à part des caisses) : les chiffres de caisse d'une page tiennent entre eux et avec les autres pages.

Usage : python3 -I c-caisses.py [--commit <sha>] [--sortie resultats/<nom>/caisses.json]

Erreurs (pages suivies) :
 1. compteur sous le numéro : une tuile, un onglet ou une séquence du registre compte moins de clôtures du jour ou de tickets
    que le plus grand numéro de la même série montré sur la page (les séries sont continues et commencent à 1 chaque année :
    documents-de-vente.md l. 27 ; un Z chaque jour : caisse-et-clotures.md l. 47) ;
 2. grand total d'une liste ≠ réel du dernier Z : le « Total TTC » d'une liste des clôtures du jour « Toutes les dates » diffère
    du grand total réel du Z le plus récent qu'elle montre, lu sur la fiche de ce Z (caisse-et-clotures.md l. 49 et l. 68) ;
 3. contenu d'un Z ≠ son total : sur la fiche d'un Z, le net des particuliers, plus les factures aux professionnels, moins leurs
    avoirs, plus les lignes sur la marge et les acomptes, diffère du « Total de la journée » ; ou la somme des modes d'encaissement
    diffère de leur total (caisse-et-clotures.md l. 51 à l. 57) ;
 4. grands totaux entre deux Z : le réel du Z n moins le réel du Z m (fiches) diffère de la somme des totaux des Z m+1 à n (listes),
    ou l'absolu moins le réel n'est pas le double des avoirs cumulés qu'impliquent les listes (caisse-et-clotures.md l. 68) ;
 5. ticket hors de sa suite : un même ticket montré à deux dates ou heures différentes, ou des tickets dont l'ordre des numéros
    n'est pas celui de leurs dates et heures (documents-de-vente.md l. 27) ;
 6. relevé faux : la somme des modes d'une ligne de relevé diffère de son « Total » encaissé, ou, pour une journée dont la page
    montre tous les vendeurs, la somme des encaissés des vendeurs, plus les paiements saisis hors d'une caisse que la page montre pour
    ce jour (note « Hors des caisses », QM117 a), diffère de l'encaissé du Z de ce jour (caisse-et-clotures.md l. 57).
 7. e-reporting d'une journée : deux numéros pour une même journée, ou un montant (base HT + TVA d'une liste ou d'une fiche de
    journée, TTC net de l'aperçu de la fiche du Z) différent de celui des autres pages (caisse-et-clotures.md l. 51 et l. 81).
 8. règlement d'une charge : au grand livre 512, le « Règlement de » un loyer, l'assurance ou les honoraires de novembre ne vaut
    aucune des charges de même sorte montrées pour novembre (même établissement pour un loyer).
Pourquoi : `compteurs` et `totaux` ne comparent un nombre qu'aux lignes de sa propre liste ; aucun contrôle ne recoupe une liste
avec une fiche, ni deux pages entre elles.
Règle : nouveau-piliqi.md l. 35 (zéro erreur).
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import commun as c

SRC = 'nouveau-piliqi.md l. 35 (zéro erreur)'
MT = r'−? ?\d{1,3}(?: \d{3})*,\d\d €'
EXCLUS = ('/depart-', 'essai-factures-recues/', 'site-public/')


def cts(s):
    s = s.replace('€', '').replace(' ', '').replace('−', '-').replace(',', '')
    return int(s)


def eur(x):
    s = '−' if x < 0 else ''
    x = abs(x)
    return s + '{:,}'.format(x // 100).replace(',', ' ') + ',%02d €' % (x % 100)


def norm(t):
    return re.sub(r'\s+', ' ', (t or '').replace('\u202f', ' ').replace('\u00a0', ' ').replace('·', ' ')).strip()


RX_ZL = re.compile(r'Z-([A-Z]{3})-2027-(\d{6}) (?:Journée )?(\d\d/\d\d/\d{4}) (?:Ventes )?((?:\d+ tickets?|Aucune vente)(?: \d+ factures?)?(?: \d+ acomptes?)?) '
                   r'(?:Avoirs )?(\d+) (?:Total TTC )?(' + MT + r') (?:Encaissé )?(' + MT + r')')
RX_FICHE = re.compile(r'Numéro ?Z-([A-Z]{3})-2027-(\d{6}) Journée clôturée ?(\d\d/\d\d/\d{4})')
RX_RL = re.compile(r'(H\. Perrin|R\. Diallo|T\. Girard) (\d\d/\d\d/\d{4}) à \d\d:\d\d (?:\d\d/\d\d/\d{4} à \d\d:\d\d|—) (?:Par le vendeur|Automatique, à la clôture de la journée|'
                   r'Fermée automatiquement à la clôture de la journée|Ouverte) \d+ ' + MT + r' ((?:(?:CB|ESP|CHQ|VIR) ?' + MT + r' )+)(?:Total (' + MT + r'))?')


def lab(t, l, n):
    """Montants (ou nombre puis montants) qui suivent l'étiquette l, n montants attendus ; None si absente."""
    m = re.search(r'(?<![\w’])' + re.escape(l) + r'(?: \d+)? ((?:' + MT + r' ?){%d})' % n, t)
    if not m:
        return None
    return [cts(x) for x in re.findall(MT, m.group(1))]


def main():
    commit, S, V, reg = c.charger()
    err = []
    T = {p: norm(v.get('main', '')) for p, v in V.items() if not any(x in p for x in EXCLUS)}
    # relevés de tout le jeu : listes des Z et fiches
    zl = {}      # (code, n) -> (date, total, encaissé, avoirs, page)
    fiches = {}  # (code, n) -> (réel, absolu, page)
    for p, t in T.items():
        for m in RX_ZL.finditer(t):
            zl.setdefault((m.group(1), int(m.group(2))), []).append((m.group(3), cts(m.group(6)), cts(m.group(7)), int(m.group(5)), p))
        f = RX_FICHE.search(t)
        if f:
            r = re.search(r'Grand total perpétuel réel ?(' + MT + ')', t)
            a = re.search(r'Grand total perpétuel absolu ?(' + MT + ')', t)
            if r and a:
                fiches.setdefault((f.group(1), int(f.group(2))), []).append((cts(r.group(1)), cts(a.group(1)), p))
    # 1. compteurs sous le plus grand numéro montré
    for p, t in T.items():
        zs = [int(x) for x in re.findall(r'Z-MTR-2027-(\d{6})', t)]
        tk = [int(x) for x in re.findall(r'TK-MTR-2027-(\d{6})', t)]
        for m in re.finditer(r'Clôtures (\d+)(?= Dernière)', t):
            codes = set(re.findall(r'Z-([A-Z]{3})-2027-\d{6}', t))
            nz = max([int(x) for co in codes for x in re.findall(r'Z-%s-2027-(\d{6})' % co, t)] or [0])
            if int(m.group(1)) < nz:
                err.append(c.erreur(p, m.group(0), 'au moins %d (le Z n° %d est montré)' % (nz, nz), SRC + ' ; caisse-et-clotures.md l. 47', regle='compteur'))
        m = re.search(r'Ventes [\d ]+? (\d[\d ]*) factures (\d[\d ]*) tickets', t)
        if m and tk and int(m.group(2).replace(' ', '')) < max(tk):
            err.append(c.erreur(p, m.group(0), 'au moins %d tickets (TK-MTR-2027-%06d est montré)' % (max(tk), max(tk)), SRC + ' ; documents-de-vente.md l. 27', regle='compteur'))
        for m in re.finditer(r'Tickets (?:Séquence ?)?(\d+) (?:Type ou code ?)?TICKET_EMIS', t):
            if tk and int(m.group(1)) < max(tk):
                err.append(c.erreur(p, m.group(0), 'séquence au moins %d' % max(tk), SRC + ' ; documents-de-vente.md l. 27', regle='compteur'))
                break
        for m in re.finditer(r'Clôtures (?:Séquence ?)?(\d+) (?:Type ou code ?)?CLOTURE_JOURNEE', t):
            if zs and int(m.group(1)) < max(zs):
                err.append(c.erreur(p, m.group(0), 'séquence au moins %d' % max(zs), SRC + ' ; caisse-et-clotures.md l. 47', regle='compteur'))
                break
    # 2. grand total d'une liste « Toutes les dates » ≠ réel du dernier Z montré
    for p, t in T.items():
        if 'Toutes les dates' not in t:
            continue
        rows = [(m.group(1), int(m.group(2))) for m in RX_ZL.finditer(t)]
        tot = re.search(r'Total TTC ?: (' + MT + ')', t)
        if not rows or not tot:
            continue
        code, n = max(rows, key=lambda x: x[1])
        ref = fiches.get(('MTR', n)) if code != 'MTR' else fiches.get((code, n))
        if ref and cts(tot.group(1)) != ref[0][0]:
            err.append(c.erreur(p, tot.group(0), 'Total TTC : %s (réel du Z n° %d, %s)' % (eur(ref[0][0]), n, ref[0][2]), SRC + ' ; caisse-et-clotures.md l. 49 et l. 68',
                                regle='grand-total'))
    # 3. contenu d'un Z ≠ son total ; modes ≠ total
    for p, t in T.items():
        if not RX_FICHE.search(t):
            continue
        tj = lab(t, 'Total de la journée', 3)
        net = lab(t, 'Net des particuliers', 3)
        if tj and net:
            pros = lab(t, 'Factures aux professionnels', 3) or [0, 0, 0]
            avp = lab(t, 'Avoirs aux professionnels', 3) or [0, 0, 0]
            marge = lab(t, 'Occasions (smartphones)', 3) or [0, 0, 0]
            aco = lab(t, 'Acomptes reçus, comptés à leur encaissement', 1) or [0]
            calc = net[2] + pros[2] + avp[2] + marge[2] + aco[0]
            if calc != tj[2]:
                err.append(c.erreur(p, 'Total de la journée %s' % eur(tj[2]), 'net des particuliers %s + professionnels %s − leurs avoirs %s + marge %s + acomptes %s = %s' % (
                    eur(net[2]), eur(pros[2]), eur(-avp[2]), eur(marge[2]), eur(aco[0]), eur(calc)), SRC + ' ; caisse-et-clotures.md l. 51 à l. 55', regle='contenu'))
        modes = re.search(r'Carte bancaire \d+ \d+ (' + MT + r') Espèces \d+ \d+ (' + MT + r') Chèque \d+ \d+ (' + MT + r')(?: Paiement en ligne \d+ \d+ (' + MT + r'))? Total (' + MT + ')', t)
        if modes:
            s = sum(cts(x) for x in modes.groups()[:4] if x)
            if s != cts(modes.group(5)):
                err.append(c.erreur(p, 'Total %s' % modes.group(5), 'somme des modes %s' % eur(s), SRC + ' ; caisse-et-clotures.md l. 57', regle='contenu'))
    # 4. grands totaux entre deux Z
    tot_z = {}
    for k, l in zl.items():
        if k[0] == 'MTR':
            tot_z[k[1]] = l[0]
    nums = sorted(n for (co, n) in fiches if co == 'MTR')
    for i in range(1, len(nums)):
        a, b = nums[i - 1], nums[i]
        if all(n in tot_z for n in range(a + 1, b + 1)):
            ra, aa, pa = fiches[('MTR', a)][0]
            rb, ab, pb = fiches[('MTR', b)][0]
            s = sum(tot_z[n][1] for n in range(a + 1, b + 1))
            if rb - ra != s:
                err.append(c.erreur(pb, 'réel %s (Z n° %d) et %s (Z n° %d, %s)' % (eur(rb), b, eur(ra), a, pa), 'écart %s = somme des Z %d à %d' % (eur(s), a + 1, b),
                                    SRC + ' ; caisse-et-clotures.md l. 68', regle='grands-totaux'))
            av = sum(tot_z[n][3] for n in range(a + 1, b + 1))
            if (ab - rb) - (aa - ra) != 0 and av == 0:
                err.append(c.erreur(pb, 'absolu − réel : %s (Z n° %d), %s (Z n° %d)' % (eur(ab - rb), b, eur(aa - ra), a), 'égal, les listes ne montrant aucun avoir entre eux',
                                    SRC + ' ; caisse-et-clotures.md l. 68', regle='grands-totaux'))
    # 5. ticket hors de sa suite
    vu = {}
    for p, t in T.items():
        for m in re.finditer(r'TK-MTR-2027-(\d{6}) Ticket (\d\d)/(\d\d)/(\d{4}) à (\d\d:\d\d)', t):
            vu.setdefault(int(m.group(1)), set()).add(('%s-%s-%s %s' % (m.group(4), m.group(3), m.group(2), m.group(5)), p))
        f = RX_FICHE.search(t)
        if f and f.group(1) == 'MTR':
            j = f.group(3)
            dj = '%s-%s-%s' % (j[6:], j[3:5], j[:2])
            for m in re.finditer(r'TK-MTR-2027-(\d{6}) (\d\d:\d\d) ', t):
                vu.setdefault(int(m.group(1)), set()).add(('%s %s' % (dj, m.group(2)), p))
    for n, s in sorted(vu.items()):
        quand = sorted(set(x[0] for x in s))
        if len(quand) > 1:
            err.append(c.erreur(sorted(s)[0][1], 'TK-MTR-2027-%06d : %s' % (n, ' ; '.join(quand)), 'une seule date et heure pour un ticket',
                                SRC + ' ; documents-de-vente.md l. 27', regle='suite', pages=sorted(set(x[1] for x in s))))
    prem = sorted((n, min(x[0] for x in s)) for n, s in vu.items())
    for (n1, d1), (n2, d2) in zip(prem, prem[1:]):
        if d2 < d1:
            err.append(c.erreur(sorted(vu[n2])[0][1], 'TK-MTR-2027-%06d le %s après TK-MTR-2027-%06d le %s' % (n2, d2, n1, d1), 'numéros dans l’ordre des dates et heures',
                                SRC + ' ; documents-de-vente.md l. 27', regle='suite'))
    # 6. relevés
    RX_HORS = re.compile(r'(\d\d/\d\d/\d{4}) ((?:(?:CB|ESP|CHQ|VIR) ?' + MT + r' )+)Total ?(' + MT + ')')
    RX_NOTE = re.compile(r'Hors des caisses [^:]*: ((?:\d\d/\d\d/\d{4} (?:(?:CB|ESP|CHQ|VIR) ?' + MT + r' )+Total ?' + MT + r'(?: ; )?)+)')
    for p, t in T.items():
        hors = {}
        note = RX_NOTE.search(t)
        if note:
            for m in RX_HORS.finditer(note.group(1)):
                ms = [cts(x) for x in re.findall(MT, m.group(2))]
                if sum(ms) != cts(m.group(3)):
                    err.append(c.erreur(p, m.group(0)[:120], 'Total %s (somme des modes)' % eur(sum(ms)), SRC + ' ; caisse-et-clotures.md l. 57', regle='releve'))
                hors[m.group(1)] = cts(m.group(3))
        par_jour = {}
        for m in RX_RL.finditer(t):
            ms = [cts(x) for x in re.findall(MT, m.group(3))]
            if m.group(4):
                if sum(ms) != cts(m.group(4)):
                    err.append(c.erreur(p, m.group(0)[:120], 'Total %s (somme des modes)' % eur(sum(ms)), SRC + ' ; caisse-et-clotures.md l. 57', regle='releve'))
                par_jour.setdefault(m.group(2), {})[m.group(1)] = cts(m.group(4))
        for j, d in par_jour.items():
            if set(d) == {'H. Perrin', 'R. Diallo'}:
                z = [v for (co, n), l in zl.items() if co == 'MTR' for v in l if v[0] == j]
                if z and sum(d.values()) + hors.get(j, 0) != z[0][2]:
                    err.append(c.erreur(p, 'relevés du %s : %s%s' % (j, eur(sum(d.values())), (' et hors des caisses %s' % eur(hors[j])) if j in hors else ''),
                                        'encaissé du Z du %s : %s (%s)' % (j, eur(z[0][2]), z[0][4]),
                                        SRC + ' ; caisse-et-clotures.md l. 57', regle='releve'))
    # 7. e-reporting d'une journée : un seul numéro et un seul montant (base HT + TVA, ou TTC net de l'aperçu de la fiche du Z) partout
    er = {}  # date -> [(numéro ou None, TTC, page)]
    for p, t in T.items():
        for m in re.finditer(r'(\d\d/\d\d/2027) ?(?:Numéro ?)?ER-MTR-2027-(\d{4}) ?(?:Base HT déclarée ?)?(' + MT + r') ?(?:TVA déclarée ?)?(' + MT + ')', t):
            er.setdefault(m.group(1), []).append((m.group(2), cts(m.group(3)) + cts(m.group(4)), p))
        d = re.search(r'Totaux journaliers.*?(\d\d/\d\d/2027)', t)
        m = re.search(r'Total déclaré ?(' + MT + r') HT ?·? ?(' + MT + ') de TVA', t)
        if d and m and 'ER-MTR' in t:
            er.setdefault(d.group(1), []).append((None, cts(m.group(1)) + cts(m.group(2)), p))
        f = RX_FICHE.search(t)
        m = re.search(r'(\d+) ventes aux particuliers ?Montant TTC net ?(' + MT + ')', t)
        if f and m and f.group(1) == 'MTR':
            er.setdefault(f.group(3), []).append((None, cts(m.group(2)), p))
    n_er = 0
    for j, l in sorted(er.items()):
        n_er += len(l)
        nums = sorted(set(x[0] for x in l if x[0]))
        if len(nums) > 1:
            for x in l:
                err.append(c.erreur(x[2], 'journée du %s : ER-MTR-2027-%s' % (j, x[0]), 'un seul numéro d’e-reporting par journée (%s)' % ', '.join(nums),
                                    SRC + ' ; caisse-et-clotures.md l. 81', regle='e-reporting'))
        vals = [x[1] for x in l]
        ref = max(set(vals), key=lambda v: (vals.count(v), v))
        for x in l:
            if x[1] != ref:
                err.append(c.erreur(x[2], 'e-reporting du %s : %s TTC' % (j, eur(x[1])), '%s TTC comme les autres pages (%d sur %d)' % (eur(ref), vals.count(ref), len(vals)),
                                    SRC + ' ; caisse-et-clotures.md l. 51 et l. 81', regle='e-reporting'))
    # 8. charge et son règlement au grand livre 512 : même montant (loyer par établissement, assurance, honoraires)
    ETAB = r'(Montreuil ?·? ?Croix-de-Chavaux|Paris 11e ?·? ?Oberkampf|Vincennes ?·? ?Château|Toute la société)'
    ch = {}
    for p, t in T.items():
        for m in re.finditer(r'(Loyer|Assurances|Honoraires) ?Pièce du \d\d/11/2027 .{0,80}?N° ?\S+ .{0,40}?' + ETAB + r' ?(' + MT + ')', t):
            k = ('Loyer', re.sub(r'\W', '', m.group(2))) if m.group(1) == 'Loyer' else (m.group(1), '')
            ch.setdefault(k, set()).add((cts(m.group(3)), p))
    n_gl = 0
    for p, t in T.items():
        for m in re.finditer(r'Règlement de (Loyer ' + ETAB + r'|Assurance multirisque|Honoraires du cabinet comptable) de novembre ?– ?(\d{1,3}(?: \d{3})*,\d\d)(?!\d)', t):
            n_gl += 1
            k = ('Loyer', re.sub(r'\W', '', m.group(2))) if m.group(1).startswith('Loyer') else ('Assurances' if m.group(1).startswith('Assurance') else 'Honoraires', '')
            vals = sorted(ch.get(k, ()))
            if vals and cts(m.group(3)) not in set(v for v, _ in vals):
                err.append(c.erreur(p, m.group(0)[:120], 'le montant d’une charge montrée : %s' % ' ; '.join('%s (%s)' % (eur(v), pc) for v, pc in vals[:3]),
                                    SRC, regle='512'))
    c.finir('caisses', err, notes=['%d fiches de Z lues, %d lignes de listes des Z, %d tickets datés, %d montants d’e-reporting lus' % (
        len(fiches), sum(len(l) for l in zl.values()), len(vu), n_er) + ', %d charges lues, %d règlements de novembre au 512' % (sum(len(v) for v in ch.values()), n_gl)], commit=commit)


if __name__ == '__main__':
    main()

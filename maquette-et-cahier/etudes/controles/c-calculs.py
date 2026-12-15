"""Contrôle « calculs » : un total est la somme de ses lignes ; HT + TVA = TTC ; la TVA d'une ligne est le TTC × taux ÷ (1 + taux)
arrondi une fois au centime (prix-et-tva.md l. 79 à 81) ; quantité × prix unitaire − remise = montant de la ligne (l. 73).

Usage : python3 -I c-calculs.py [--commit 4f55a495] [--sortie resultats/<date>/calculs.json]

Erreurs :
 - HT + TVA ≠ TTC : sur une ligne de tableau (colonnes HT, TVA, TTC), dans un bloc « Total HT … TVA … Total TTC », dans une phrase
   « X € HT, Y € de TVA, Z € TTC » ;
 - TVA de la ligne : écart de plus d'un centime avec TTC × taux ÷ (1 + taux) arrondi au centime le plus proche (l. 79 et l. 81) ;
 - ligne : quantité × PU TTC − remise ≠ total TTC de la ligne (l. 73), ou quantité × PU HT ≠ total HT à un centime près (sans remise) ;
 - total : ligne « Total » d'un tableau entier différente de la somme de la colonne ; écriture dont le débit ne vaut pas le crédit.
"""
import os
import re
import sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import commun as c

SRC_TVA = 'prix-et-tva.md l. 79 à 81 (TVA de la ligne = TTC × taux ÷ (1 + taux), arrondie une fois au centime, ±1 centime d’ajustement)'
SRC_SOMME = 'prix-et-tva.md l. 79 (HT = TTC − TVA) ; un total est la somme de ses lignes'
SRC_LIGNE = 'prix-et-tva.md l. 73 (TTC de la ligne = quantité × prix unitaire TTC − remise)'
H_HT = re.compile(r'^(Total HT|HT|Montant HT|HT de la ligne|Base HT|HT net)$', re.I)
H_TVA = re.compile(r'^(TVA|Montant TVA|Total TVA|TVA collectée|TVA de la ligne)$', re.I)
H_TTC = re.compile(r'^(Total TTC|TTC|Montant TTC)$', re.I)
H_TAUX = re.compile(r'^(Taux|Taux TVA|Taux de TVA|TVA)$', re.I)
H_QTE = re.compile(r'^(Qté|Quantité|Qte)$', re.I)
H_PU_TTC = re.compile(r'^(PU TTC|Prix unitaire TTC|P\.U\. TTC)$', re.I)
H_PU_HT = re.compile(r'^(PU HT|Prix unitaire HT|P\.U\. HT|PU HT net)$', re.I)
H_REMISE = re.compile(r'^(Remise)$', re.I)
AMT = r'[−–-]?\s?\d{1,3}(?:[  ]\d{3})*,\d{2}'


def montant(s):
    s = c.ns(s).strip()
    m = re.search(r'([−–-]\s?)?(\d{1,3}(?:[ ]\d{3})*|\d+),(\d{2,4})(?!\d)\s?€?', s)
    if not m or '%' in s[m.end():m.end() + 2]:
        return None
    ent = int(m.group(2).replace(' ', ''))
    dec = m.group(3)
    v = Fraction(ent) + Fraction(int(dec), 10 ** len(dec))
    return -v if m.group(1) else v


def cents(fr):
    return None if fr is None else int((fr * 100).numerator // (fr * 100).denominator) if (fr * 100).denominator == 1 else None


def arrondi(fr):
    """Arrondi au centime le plus proche, moitié vers le haut (en valeur absolue)."""
    x = abs(fr) * 100
    e = int(x)
    r = e + (1 if x - e >= Fraction(1, 2) else 0)
    return r if fr >= 0 else -r


def taux(s):
    m = re.fullmatch(r'\s*(\d{1,2}(?:,\d{1,2})?)\s?%\s*', c.ns(s))
    return Fraction(m.group(1).replace(',', '.')) / 100 if m else None


def main():
    commit, S, V, reg = c.charger()
    err = []
    verifie = {'lignes HT+TVA': 0, 'lignes TVA': 0, 'lignes qté': 0, 'totaux': 0, 'blocs': 0}
    for p, v in V.items():
        achat = bool(re.search(r'(achat|facture-recue|factures-recues|charge|fournisseur)', p)) or any(re.search(r'(reçue|achat|fournisseur|charge)', h, re.I) for h in v.get('h1', []))
        for ti, t in enumerate(v.get('tableaux', [])):
            cols = [c.ns(x).replace('↓', '').replace('↑', '').strip() for x in t['cols']]
            lignes = [l for l in t['lignes'] if not l['th']]

            def idx(rx):
                return next((i for i, h in enumerate(cols) if rx.match(h)), None)
            iht, itva, ittc, itx = idx(H_HT), idx(H_TVA), idx(H_TTC), next((i for i, h in enumerate(cols) if H_TAUX.match(h) and i != idx(H_TVA)), None)
            iq, iput, ipuh, irem = idx(H_QTE), idx(H_PU_TTC), idx(H_PU_HT), idx(H_REMISE)
            for li, l in enumerate(lignes):
                cs = l['c']
                if len(cs) != len(cols) or (cs and re.match(r'^(Total|Totaux|Sous-total)', c.ns(cs[0]))):
                    continue
                g = lambda i: montant(cs[i]) if i is not None and i < len(cs) else None
                ht, tva, ttc = g(iht), g(itva), g(ittc)
                tx = taux(cs[itx]) if itx is not None else (taux(cs[itva]) if itva is not None and g(itva) is None else None)
                lig = ' | '.join(cs)[:200]
                if ht is not None and tva is not None and ttc is not None:
                    verifie['lignes HT+TVA'] += 1
                if ht is not None and tva is not None and ttc is not None and arrondi(ht + tva) != arrondi(ttc):
                    err.append(c.erreur(p, lig, 'HT + TVA = %s' % c.euros(arrondi(ht + tva)), SRC_SOMME, genre='HT + TVA ≠ TTC', ou='tableau %d, ligne %d' % (ti + 1, li + 1)))
                if tx is not None and ttc is not None and tva is not None and not achat:
                    verifie['lignes TVA'] += 1
                    attendu = arrondi(ttc * tx / (1 + tx))
                    if abs(arrondi(tva) - attendu) > 1:
                        err.append(c.erreur(p, lig, 'TVA = %s (TTC %s × %s ÷ (1 + %s))' % (c.euros(attendu), c.euros(arrondi(ttc)), cs[itx] if itx is not None else '', cs[itx] if itx is not None else ''),
                                            SRC_TVA, genre='TVA de la ligne', ou='tableau %d, ligne %d' % (ti + 1, li + 1)))
                q = None
                if iq is not None and iq < len(cs):
                    mq = re.fullmatch(r'\s*[−–-]?\d+(?:,\d+)?\s*', c.ns(cs[iq]))
                    q = Fraction(c.ns(cs[iq]).strip().replace(',', '.').replace('−', '-').replace('–', '-')) if mq else None
                rem_txt = c.ns(cs[irem]).strip() if irem is not None and irem < len(cs) else ''
                rem = Fraction(0) if rem_txt in ('', '—', '–', '-', '0,00 €') else (montant(rem_txt) if '%' not in rem_txt else None)
                if q is not None and iput is not None and ittc is not None and rem is not None:
                    pu = g(iput)
                    if pu is not None and ttc is not None:
                        verifie['lignes qté'] += 1
                    if pu is not None and ttc is not None and arrondi(q * pu - abs(rem)) != arrondi(ttc):
                        err.append(c.erreur(p, lig, 'quantité × PU TTC − remise = %s' % c.euros(arrondi(q * pu - abs(rem))), SRC_LIGNE, genre='ligne',
                                            ou='tableau %d, ligne %d' % (ti + 1, li + 1)))
                if q is not None and ipuh is not None and iht is not None and rem == 0 and iput is None and achat:
                    verifie['lignes qté'] += 1
                    pu = g(ipuh)
                    if pu is not None and ht is not None and abs(arrondi(q * pu) - arrondi(ht)) > 1:
                        err.append(c.erreur(p, lig, 'quantité × PU HT = %s' % c.euros(arrondi(q * pu)), 'prix-et-tva-des-achats.md (montants de la facture) ; quantité × prix', genre='ligne',
                                            ou='tableau %d, ligne %d' % (ti + 1, li + 1)))
            # totaux de colonne (liste entière seulement : pas de pied « sur N » plus grand que les lignes)
            tot = [l for l in t['lignes'] + t['pied'] if l['c'] and re.match(r'^(Total|Totaux)\b', c.ns(l['c'][0])) and not re.match(r'^Total de l', c.ns(l['c'][0]))]
            data = [l for l in lignes if len(l['c']) == len(cols) and not re.match(r'^(Total|Totaux|Sous-total|Solde)', c.ns(l['c'][0]))]
            entier = all(int(re.sub(r'\D', '', m.group(2))) <= len(data) for m in re.finditer(r'(\d[\d ]*)\s+sur\s+(\d[\d ]*)', ' '.join(v.get('pieds', []))))
            if tot and len(data) >= 2 and entier and len(tot) == 1:
                tl = tot[0]['c']
                decal = len(cols) - len(tl)
                for i, h in enumerate(cols):
                    if not re.search(r'(HT|TVA|TTC|Montant|Débit|Crédit|Total|Encaissé|Payé|Reste)', h):
                        continue
                    j = i - decal
                    if j < 1 or j >= len(tl):
                        continue
                    vt = montant(tl[j])
                    vals = [montant(l['c'][i]) for l in data]
                    if vt is None or any(x is None for x in vals):
                        continue
                    s = sum(vals)
                    verifie['totaux'] += 1
                    if arrondi(s) != arrondi(vt):
                        err.append(c.erreur(p, '%s : %s (colonne « %s »)' % (c.ns(tl[0])[:40], tl[j], h), 'somme des %d lignes : %s' % (len(vals), c.euros(arrondi(s))), SRC_SOMME,
                                            genre='total', ou='tableau %d' % (ti + 1)))
            # écritures : débit = crédit
            for l in t['lignes'] + t['pied']:
                if l['c'] and re.match(r'^Total de l.écriture', c.ns(l['c'][0])) and len(l['c']) >= 3:
                    d, cr = montant(l['c'][1]), montant(l['c'][2])
                    if d is not None and cr is not None and d != cr:
                        err.append(c.erreur(p, ' | '.join(l['c'])[:120], 'débit = crédit', 'comptabilite.md (une écriture est équilibrée)', genre='écriture déséquilibrée'))
        # blocs « Total HT … TVA … Total TTC » et phrases « X € HT, Y € de TVA, Z € TTC »
        t = c.ns(v.get('main', ''))
        for m in re.finditer(r'Total HT\s*:?\s*(%s)\s*€?((?:\s+(?:Total )?TVA[^€\d]{0,40}?\s*:?\s*%s\s*€?)+)\s+Total TTC\s*:?\s*(%s)' % (AMT, AMT, AMT), t):
            ht = montant(m.group(1))
            tvas = [montant(x) for x in re.findall(AMT, m.group(2))]
            ttc = montant(m.group(3))
            verifie['blocs'] += 1
            if None not in tvas and ht is not None and ttc is not None and arrondi(ht + sum(tvas)) != arrondi(ttc):
                err.append(c.erreur(p, m.group(0)[:200], 'Total HT + TVA = %s' % c.euros(arrondi(ht + sum(tvas))), SRC_SOMME, genre='HT + TVA ≠ TTC', ou='bloc des totaux'))
        for m in re.finditer(r'(%s) € HT(?:,| et| ;| \+)?\s+(%s) € (?:de )?TVA(?:,| et| ;| soit| =)?\s+(%s) € TTC' % (AMT, AMT, AMT), t):
            ht, tva, ttc = montant(m.group(1)), montant(m.group(2)), montant(m.group(3))
            if None not in (ht, tva, ttc) and arrondi(ht + tva) != arrondi(ttc):
                err.append(c.erreur(p, m.group(0), 'HT + TVA = %s' % c.euros(arrondi(ht + tva)), SRC_SOMME, genre='HT + TVA ≠ TTC', ou='phrase'))
    c.finir('calculs', err, ['vérifiés : ' + ', '.join('%s %d' % kv for kv in verifie.items())], commit)


if __name__ == '__main__':
    main()

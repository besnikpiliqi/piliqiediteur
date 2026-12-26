"""Contrôle « dossiers » : un dossier du cabinet a partout un seul client, les mêmes missions (paie ou non), les mêmes honoraires et
la même DSN ; ce que la société dit de sa paie s'accorde avec la lettre de mission.

Usage : python3 -I c-dossiers.py [--commit 4f55a495] [--sortie resultats/<date>/dossiers.json]

Dossier d'une page : le fil « Dossiers › Dossier 0427 », sinon le titre (h1) qui nomme le client, sinon, sur une page de la société,
la société du sélecteur (registre.dossier_de_la_page).

Erreurs (genre) :
 - client : numéro de dossier suivi du nom du client d'un autre dossier, ou nom suivi du numéro d'un autre dossier ;
 - paie : bloc « Mission » d'un dossier dont la lettre prévoit la paie (0427, 0641, 0655, 0702 ; données fixes l. 81) qui ne la
   cite pas, ou bloc d'un dossier sans paie (0633, et un dossier « sans salarié ») qui la cite ;
 - salariés : « Paie et DSN (N salariés) » différent de la lettre (0655 : 2, l. 137 ; 0702 : 6, l. 123) ou du nombre de salariés
   que la même page donne au dossier (« · 7 salariés ») ;
 - honoraires : « N € HT par mois » du bloc « Mission » différent du registre (l. 120, l. 123) ; pour un dossier que le registre
   ne chiffre pas, montant différent de celui que montrent le plus de pages ;
 - DSN : DSN de novembre de 0641 ou 0655 dite « Déposée par le prestataire de paie » (l. 137 : leur paie est tenue par le
   cabinet) ; montant différent du registre (0655 : 1 836 €, l. 107) ; pour 0641, pages hors du montant le plus montré (conflit) ;
 - paie société : page de la société de 0641 ou 0655 qui dit sa paie confiée à un prestataire (l. 81 et l. 137).
"""
import collections
import os
import re
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
import commun as c  # noqa: E402
import registre as R  # noqa: E402  (lecture partagée de la DSN et de la société d'une page)

DF = 'donnees-fixes-des-images.md'
SRC = {
    'paie': DF + ' l. 81 (la lettre de mission de 0427, 0641, 0655 et 0702 prévoit la paie ; celle de 0633 ne la prévoit pas)',
    'hon': DF + ' l. 120 et l. 123 (honoraires mensuels des dossiers)',
    'dsn': DF + ' l. 137 (0641 et 0655 : paie tenue par le cabinet ; DSN de novembre « À déposer avant le 15/12 · PILIQI ne paie rien » ; '
                'les pages qui la disent « Déposée par le prestataire de paie » restent à revoir)',
    'dsn655': DF + ' l. 107 (DSN de novembre de 0655 : 1 836 €)',
    'sal': DF + ' l. 123 (0702 : 6 salariés) et l. 137 (0655 : « Paie et DSN (2 salariés) »)',
}
def src_u(d, defaut):
    """Source d'une valeur du dossier : la ligne ajoutée par l'étude U (après la l. 150 des données fixes) qui la fixe, sinon la source générale."""
    for s in d.get('sources', []):
        m = re.search(r'donnees-fixes-des-images\.md l\. (\d+)', s)
        if m and int(m.group(1)) > 150:
            return '%s ; %s' % (s, defaut)
    return defaut


def etat_jean_p(dos, t):
    """État de la l. 141 des données fixes (et l. 83) : SARL Troc Multimédia (0655) sans cabinet lié, Jean P. (Cabinet Voisin) son
    expert-comptable déclaré ; sa paie y est faite par un prestataire, qui dépose la DSN (QM85, option a). La page le dit en nommant
    Jean P. ; la paie confiée à un prestataire y est juste."""
    return dos == '0655' and 'Jean P.' in t


SOC_PRESTATAIRE = re.compile(r"(paie confiée à un prestataire(?: extérieur)?|journal de paie du prestataire|déposée par votre prestataire de paie|"
                             r"Paie\s*:\s*prestataire)", re.I)
MONTANT_MOIS = re.compile(r'(?<![\d,])(\d{1,3}(?: \d{3})*|\d+)(?:,\d{2})? € HT par mois(?:\s*\(([^)]{0,100})\))?')
ENTETE_MISSION = re.compile(r'Mission 2027|Mission et équipe|[Ll]ettre de mission|Lettre 20\d\d')


def page_dossier(v, D, courts):
    m = re.search(r'Dossiers › Dossier (\d{4}) ', c.ns(v.get('main', '')))
    if m and m.group(1) in D:
        return m.group(1)
    for h in v.get('h1') or []:
        for code, nom in courts.items():
            if nom and nom in h:
                return code
    if v.get('sp') in ('soc', 'etab'):
        return R.dossier_de_la_page(v)
    return None


def blocs_mission(t):
    """Honoraires d'un bloc « Mission » : (début, fin, corps, montant en euros) ; le corps va du dernier titre de mission
    (« Mission 2027 », « Mission et équipe », « Lettre de mission », « Lettre 2027 ») au montant, avec sa parenthèse."""
    out = []
    for m in MONTANT_MOIS.finditer(t):
        av = t[max(0, m.start() - 450):m.start()]
        hs = list(ENTETE_MISSION.finditer(av))
        if not hs or re.search(r'loyer|abonnement|compté dans', av[-150:], re.I):
            continue
        corps = av[hs[-1].start():] + ' ' + (m.group(2) or '')
        out.append((m.start() - (len(av) - hs[-1].start()), m.end(), corps, int(m.group(1).replace(' ', ''))))
    return out


def main():
    commit, S, V, reg = c.charger()
    D = reg['dossiers']
    courts = {code: re.sub(r'^(SAS|SARL|EI) ', '', d['nom']).split(',')[0] for code, d in D.items()}
    err, notes = [], []
    hon_vus = collections.defaultdict(lambda: collections.defaultdict(list))
    deja = set()

    def ajoute(p, ecran, attendu, source, genre, dossier):
        k = (p, genre, dossier, ecran[:80])
        if k not in deja:
            deja.add(k)
            err.append(c.erreur(p, ecran, attendu, source, genre=genre, dossier=dossier))

    for p, v in V.items():
        t = c.ns(v.get('main', ''))
        # 1. client du dossier
        for code, nom in courts.items():
            for code2, nom2 in courts.items():
                if code2 == code:
                    continue
                for m in re.finditer(r'(?<![\d,./-])%s(?!\d)\s*(?:·|—|-|:|,)?\s*(?:SAS |SARL |EI )?%s' % (code, re.escape(nom2)), t):
                    ajoute(p, c.extrait(t, m.start(), m.end(), 30), '%s %s' % (code, D[code]['nom']), D[code]['sources'][0], 'client', code)
                for m in re.finditer(r'%s\s*(?:·|—|-|\(|,)\s*(?:dossier |n° )?%s(?!\d)' % (re.escape(nom2), code), t):
                    ajoute(p, c.extrait(t, m.start(), m.end(), 30), '%s %s' % (code, D[code]['nom']), D[code]['sources'][0], 'client', code)
        dos = page_dossier(v, D, courts)
        if not dos or dos not in D:
            continue
        d = D[dos]
        # 2. missions : paie, salariés, honoraires
        entete = t[:400]
        m_sal = re.search(r'· (\d+) salariés?\b', entete)
        sans_salarie = bool(re.search(r'sans salarié', entete))
        for deb, fin, corps, val in blocs_mission(t):
            ext = c.extrait(t, deb, fin, 0)
            a_paie = bool(re.search(r'\bpaie\b', corps, re.I))
            if d.get('paie') is True and not a_paie:
                ajoute(p, ext, 'dossier %s : la mission comprend la paie (« Paie et DSN »)' % dos, SRC['paie'], 'paie', dos)
            if (d.get('paie') is False or sans_salarie) and a_paie:
                pourquoi = 'la lettre de mission ne prévoit pas la paie' if d.get('paie') is False else 'le dossier est « sans salarié »'
                ajoute(p, ext, 'dossier %s : mission sans la paie (%s)' % (dos, pourquoi),
                       src_u(d, SRC['paie']) if d.get('paie') is False else 'en-tête de la même page (« sans salarié »)', 'paie', dos)
            for ms in re.finditer(r'Paie et DSN \((\d+) (salariés|bulletins)\)', corps):
                n = int(ms.group(1))
                if d.get('salaries') and n != d['salaries']:
                    ajoute(p, ms.group(0), 'Paie et DSN (%d salariés)' % d['salaries'], SRC['sal'], 'salariés', dos)
                elif m_sal and n != int(m_sal.group(1)):
                    ajoute(p, ms.group(0), '%s salariés, comme l’en-tête de la page (« %s »)' % (m_sal.group(1), m_sal.group(0)),
                           'en-tête de la même page', 'salariés', dos)
            h = (d.get('honoraires_mensuels') or {}).get('ht_euros')
            if h and val != h:
                ajoute(p, ext[-160:], '%d € HT par mois (dossier %s)' % (h, dos), src_u(d, SRC['hon']), 'honoraires', dos)
            elif not h:
                hon_vus[dos][val].append((p, ext[-160:]))
        # 3. ce que la société dit de sa paie (une erreur par page, ses phrases réunies)
        if v.get('sp') in ('soc', 'etab') and dos in ('0641', '0655') and d.get('paie') and not etat_jean_p(dos, c.ns(v.get('ecran', ''))):
            vus = [c.extrait(t, m.start(), m.end(), 40) for m in SOC_PRESTATAIRE.finditer(t)]
            if vus:
                ajoute(p, ' … '.join(vus), 'paie tenue par le cabinet (lettre de mission du dossier %s)' % dos, SRC['dsn'], 'paie société', dos)
    # honoraires d'un dossier que le registre ne chiffre pas : le montant le plus montré
    for dos, vals in hon_vus.items():
        if len(vals) < 2:
            continue
        o = sorted(vals.items(), key=lambda kv: -len({x[0] for x in kv[1]}))
        n0, n1 = len({x[0] for x in o[0][1]}), len({x[0] for x in o[1][1]})
        resume = ', '.join('%d € (%d pages)' % (k, len({x[0] for x in xs})) for k, xs in o)
        if n0 == n1:
            notes.append('honoraires du dossier %s : égalité entre %s, non comptée' % (dos, resume))
            continue
        for val, xs in o[1:]:
            for p, ext in xs:
                ajoute(p, ext, '%d € HT par mois, comme %d autres pages (aucune donnée fixe ne chiffre ce dossier)' % (o[0][0], n0),
                       'pages du dossier %s : %s' % (dos, resume), 'honoraires', dos)
    # 4. DSN de novembre
    dsn_vus = collections.defaultdict(lambda: collections.defaultdict(set))
    for dos, val, etat, p in R.dsn_vues(V):
        if not dos:
            dos = page_dossier(V[p], D, courts)
        if not dos or dos not in D:
            continue
        d = D[dos]
        if dos in ('0641', '0655') and d.get('paie') and re.search(r'prestataire de paie', etat, re.I) and not etat_jean_p(dos, c.ns(V[p].get('ecran', ''))):
            ajoute(p, 'DSN de novembre et cotisations sociales %s %s €' % (etat, val), 'À déposer avant le 15/12 · PILIQI ne paie rien (paie tenue par le cabinet)', SRC['dsn'], 'DSN', dos)
        dn = d.get('dsn_novembre') if isinstance(d.get('dsn_novembre'), dict) else {}
        if dn.get('montant_cotisations_euros') and int(val.replace(' ', '')) != dn['montant_cotisations_euros']:
            ajoute(p, 'DSN de novembre %s €' % val, '%s €' % format(dn['montant_cotisations_euros'], ',').replace(',', ' '), SRC['dsn655'], 'DSN', dos)
        dsn_vus[dos][val].add(p)
    for dos, vals in dsn_vus.items():
        idc = next(iter(D[dos].get('conflits', [])), None)
        if len(vals) > 1 and idc:
            o = sorted(vals.items(), key=lambda kv: -len(kv[1]))
            for val, ps in o[1:]:
                for p in sorted(ps):
                    ajoute(p, 'DSN de novembre %s €' % val, 'un seul montant partout (autres pages : %s)' % ', '.join('%s € (%d pages)' % (k, len(x)) for k, x in o if k != val),
                           'conflit %s de conflits.md (aucune donnée fixe ne donne le montant)' % idc, 'DSN montant', dos)
        elif len(vals) > 1:
            notes.append('DSN de novembre du dossier %s : %s' % (dos, ', '.join('%s € (%d pages)' % (k, len(x)) for k, x in vals.items())))
    c.finir('dossiers', err, notes, commit)


if __name__ == '__main__':
    main()

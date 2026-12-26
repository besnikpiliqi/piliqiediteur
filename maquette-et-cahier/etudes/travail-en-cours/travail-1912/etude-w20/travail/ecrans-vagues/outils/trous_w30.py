"""Pages du propriétaire dont le menu (ou le texte qui parle de « Paiement en ligne ») change avec W30 lot 1
(« Paiement par lien » passe dans le forfait), et que le relevé W30 (lot 1 et lot 2) ne couvre pas.

Lancer : python3 -I ecrans-vagues/outils/trous_w30.py (après recouvrements.py)
Écrit : ecrans-vagues/trous-du-releve-w30.md et ecrans-vagues/trous-du-releve-w30.tsv

Convention des menus des images (nouveau-piliqi.md l. 35) : le menu complet d'une sorte de compte se dessine sur
sa page de référence (REF-*) ; une autre image peut omettre des entrées que le compte a, mais n'en montre
jamais une qu'il n'a pas. Avec W30 lot 1, toute société a « Paiement par lien », donc l'entrée « Paiement en
ligne » au menu de chaque établissement, pour le propriétaire et le responsable (ecrans.md l. 96).
Un menu change donc avec W30 lot 1 quand :
  1. c'est une page de référence du menu d'un établissement sans « Paiement en ligne » (l'entrée s'ajoute) ;
  2. la page dit, dans son texte ou sa bande, que « Paiement en ligne » ou le paiement par lien dépend d'une
     formule ou de la fonction payante (le texte change) ;
  3. la carte la change pour « Paiement par lien » (fonction à 20 €), changement que W30 lot 1 dépasse.
Les autres pages sans l'entrée l'omettent seulement (permis par la convention) : comptées à part.
"""
import csv
import collections
import json
import os
import re
import sys

TRAVAIL = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/'
EV = TRAVAIL + 'ecrans-vagues/'
EC = EV + 'arbre-9e5a6807/maquette-et-cahier/en-cours/'
W30 = TRAVAIL + 'W30-cabinet-gratuit-commission/'
sys.path.insert(0, TRAVAIL + 'W27/archi')
from norm import visible  # noqa: E402

with open(EV + 'w29-releve/menus.json', encoding='utf-8') as f:
    MENUS = {d['f']: d for d in json.load(f)}
FICHIERS = set()
for racine, _, noms in os.walk(EC):
    for nom in noms:
        FICHIERS.add(os.path.relpath(os.path.join(racine, nom), EC))
DOSSIERS = sorted({f.split('/', 1)[0] for f in FICHIERS if '/' in f}, key=len, reverse=True)
COPIES = ('images-module-1c', 'images-module-1d')


def normaliser(c):
    c = c.strip().strip('`')
    i = c.find('en-cours/')
    return c[i + len('en-cours/'):] if i >= 0 else c


def original(c):
    d, b = c.split('/', 1) if '/' in c else ('', c)
    if d in COPIES:
        for dossier in DOSSIERS:
            if dossier not in COPIES and b.startswith(dossier + '-'):
                return dossier + '/' + b[len(dossier) + 1:]
    return c


def est_depart(c):
    n = c.rsplit('/', 1)[-1]
    return n.startswith('depart-')


def vivante(c):
    o = original(c)
    d, b = o.split('/', 1) if '/' in o else ('', o)
    v = [o] if o in FICHIERS else []
    for cp in COPIES:
        p = cp + '/' + d + '-' + b
        if p in FICHIERS:
            v.append(p)
    v = [p for p in v if not est_depart(p)]
    return v[-1] if v else c


def couverts_w30():
    out = {}
    with open(W30 + 'releve-ecrans.tsv', encoding='utf-8') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            out[vivante(normaliser(r['chemin']))] = 'W30 lot 1, groupe ' + r['groupe']
    with open(W30 + 'releve-ecrans-cabinet.tsv', encoding='utf-8') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            out.setdefault(vivante(normaliser(r['chemin'])), 'W30 lot 2, groupe ' + r['groupe'])
    return out


COUVERTS = couverts_w30()
CARTE_PPL = {}
with open(EV + 'recouvrements-lignes.tsv', encoding='utf-8') as f:
    for r in csv.DictReader(f, delimiter='\t'):
        if r['lot'] == 'carte' and r['ou_elle_tombe'] in ('page vivante', 'variante à corriger') and \
                re.search(r'Paiement par lien|Paiement en ligne', r['changement']):
            CARTE_PPL[r['page_vivante']] = r['changement']

RE_TEXTE = re.compile(r'(Paiement en ligne|paiement en ligne|Paiement par lien|paiement par lien|lien de paiement)'
                      r'[^.]{0,160}?(formule|Complète|fonction|20 €|abonnement|option)'
                      r'|(formule|Complète|fonction|option)[^.]{0,160}?'
                      r'(Paiement en ligne|paiement en ligne|Paiement par lien|paiement par lien)')

lignes = []
omis = collections.Counter()
omis_resp = collections.Counter()
vues = set()
for c, m in MENUS.items():
    if est_depart(c) or c in vues:
        continue
    v = vivante(c)
    if v != c:
        continue
    vues.add(c)
    who = m.get('who') or ['', '']
    role = who[1] if len(who) > 1 else ''
    bctx = (m.get('bctx') or [''])[0] if m.get('bctx') else ''
    nav = m.get('nav') or []
    proprio = role.startswith('Propriétaire') and 'cabinet' not in role.lower() and 'Cabinet Exemple' not in role
    respo = role.startswith('Responsable')
    if bctx == 'Établissement' and 'Paiement en ligne' not in nav:
        if proprio:
            omis[role] += 1
        elif respo:
            omis_resp[role] += 1
    if not proprio:
        continue
    raisons = []
    nom = c.rsplit('/', 1)[-1]
    if bctx == 'Établissement' and nom.startswith('REF-') and 'Paiement en ligne' not in nav:
        raisons.append('page de référence du menu de l\'établissement sans « Paiement en ligne » : l\'entrée s\'ajoute')
    with open(EC + c, encoding='utf-8', errors='replace') as f:
        brut = f.read()
    t_vis = visible(brut)
    t_tout = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', re.sub(r'<script\b.*?</script>|<style\b.*?</style>', ' ',
                                                                 brut, flags=re.S)))
    mt = RE_TEXTE.search(t_tout)
    if mt:
        ou = 'image' if RE_TEXTE.search(t_vis) else 'bande'
        raisons.append('le texte (%s) lie le paiement en ligne à une formule ou à la fonction : « …%s… »'
                       % (ou, mt.group(0)[:160]))
    if c in CARTE_PPL:
        raisons.append('la carte la change pour « Paiement par lien » : « %s »' % CARTE_PPL[c][:200])
    if not raisons:
        continue
    lignes.append([c, role, bctx or 'sans menu', 'oui' if 'Paiement en ligne' in nav else 'non',
                   COUVERTS.get(c, ''), ' ; '.join(raisons)])

REFS_SOCIETE = {}
for d_m in MENUS.values():
    nom_m = d_m['f'].rsplit('/', 1)[-1]
    if (nom_m.startswith('REF-') or '-REF-' in nom_m) and d_m.get('bctx') and d_m['bctx'][0] != 'Établissement':
        REFS_SOCIETE[d_m['f']] = (d_m['bctx'][0], (d_m.get('who') or ['', ''])[1],
                                  'Intégrations' in (d_m.get('nav') or []))
trous = [l for l in lignes if not l[4]]
couverts = [l for l in lignes if l[4]]
with open(EV + 'trous-du-releve-w30.tsv', 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n')
    w.writerow(['page_vivante', 'compte', 'contexte', 'menu_montre_paiement_en_ligne', 'couverte_par_w30', 'raison'])
    w.writerows(sorted(lignes, key=lambda l: (bool(l[4]), l[0])))
with open(EV + 'trous-du-releve-w30.md', 'w', encoding='utf-8') as f:
    f.write('# Pages du propriétaire que W30 lot 1 change et que le relevé W30 ne couvre pas\n\n')
    f.write('Script : `ecrans-vagues/outils/trous_w30.py`. Pages vivantes seulement, copies depart-* exclues, '
            'arbre 9e5a6807. Détail : `trous-du-releve-w30.tsv`.\n\n')
    f.write('## Ce qui compte comme un menu changé par W30 lot 1\n\n')
    f.write('Avec W30 lot 1, « Paiement par lien » passe dans le forfait : chaque établissement de chaque société '
            'a l\'entrée « Paiement en ligne », pour le propriétaire et le responsable (ecrans.md l. 96). La '
            'convention des images (nouveau-piliqi.md l. 35) donne le menu complet sur la page de référence de '
            'chaque sorte de compte et permet à une autre image d\'omettre une entrée que le compte a, jamais d\'en '
            'montrer une qu\'il n\'a pas. Une page du propriétaire change donc avec W30 lot 1 si : c\'est une page '
            'de référence d\'un menu d\'établissement sans l\'entrée ; son texte ou sa bande lie le paiement en '
            'ligne à une formule ou à la fonction payante ; ou la carte la change pour « Paiement par lien » à '
            '20 €.\n\n')
    f.write('## Trous : %d pages\n\n' % len(trous))
    for l in sorted(trous):
        f.write('- `%s` (%s, %s) : %s\n' % (l[0], l[1], l[2], l[5]))
    if not trous:
        f.write('Aucune.\n')
    f.write('\n## Pages du même genre déjà couvertes par le relevé W30 : %d\n\n' % len(couverts))
    for l in sorted(couverts):
        f.write('- `%s` : %s\n' % (l[0], l[4]))
    f.write('\n## Entrée « Paiement en ligne » omise, permis par la convention (ne change pas avec W30)\n\n')
    f.write('Pages vivantes du panneau d\'un établissement sans l\'entrée « Paiement en ligne » au menu ; la '
            'société a déjà « Paiement par lien » (les neuf fonctions, carte, « Données fixes ») ou l\'image omet '
            'l\'entrée : rien ne change avec W30. Le propriétaire de chaque société :\n\n')
    for k, v in omis.most_common():
        f.write('- %s : %d\n' % (k, v))
    f.write('\nLe responsable (hors du champ demandé, pour mémoire) :\n\n')
    for k, v in omis_resp.most_common():
        f.write('- %s : %d\n' % (k, v))
    f.write('\nTotal propriétaire : %d ; responsable : %d.\n' % (sum(omis.values()), sum(omis_resp.values())))
    f.write('\n## Pages de référence des menus de la société et entrée « Intégrations »\n\n')
    f.write('Le compte Stripe se connecte dans « Intégrations » (menu de la société) ; W30 lot 1 y annonce la '
            'commission (decisions-de-claude.md de W30, Q1). Pages de référence hors du panneau d\'un '
            'établissement :\n\n')
    for f_ref in sorted(REFS_SOCIETE):
        d_ref = REFS_SOCIETE[f_ref]
        f.write('- `%s` (%s, %s) : « Intégrations » %s\n' % (
            f_ref, d_ref[0], d_ref[1], 'au menu' if d_ref[2] else 'absente du menu'))
    f.write('\nDans le menu « Administration de la société », le propriétaire a « Intégrations » sur ses deux pages '
            'de référence (REF-1, société ; REF-14, administration du cabinet) : aucun trou de ce côté. Les autres '
            'pages de référence sans l\'entrée sont d\'autres menus (espace du cabinet, espace client proposé, '
            'expert-comptable déclaré) ou d\'autres comptes (administrateur d\'une sélection), que W30 lot 1 ne '
            'change pas. '
            'La page « Intégrations » elle-même (N23.5, propriétaire et administrateur) est au relevé W30 '
            '(groupe b).\n')
print('lignes', len(lignes), 'trous', len(trous), 'couverts', len(couverts), 'omis proprio', sum(omis.values()),
      'omis resp', sum(omis_resp.values()))

"""Contrôle de decoupage/societe.json, sans rien écrire."""
import csv
import json
import re
from collections import Counter, defaultdict

P = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
H = '/tmp/claude-0/s/776445562285/scratchpad/historique/parties'
d = json.load(open(f'{P}/decoupage/societe.json', encoding='utf-8'))
pb = []

cles = {'groupe', 'parties', 'parties_d_autres_espaces', 'communs_proposes', 'ecrans', 'regles', 'remarques'}
if set(d) != cles:
    pb(f'clés : {sorted(d)}')
SORTES = {'entrée de menu', 'onglet du dossier', 'étape', 'sous-menu', 'page hors menu', 'page publique', 'sans bouton'}
CHAMPS = {'id', 'titre', 'espace', 'boutons', 'vient_de', 'description', 'paths', 'communs', 'lots'}
ids = set()
for p in d['parties']:
    if set(p) != CHAMPS:
        pb.append(f"champs de {p['id']} : {sorted(set(p) ^ CHAMPS)}")
    if not re.fullmatch(r'societe/[a-z0-9-]+', p['id']) or p['espace'] != 'societe':
        pb.append(f"id ou espace : {p['id']}")
    if p['id'] in ids:
        pb.append(f"double : {p['id']}")
    ids.add(p['id'])
    for b in p['boutons']:
        if set(b) != {'libelle', 'sorte', 'comptes'} or b['sorte'] not in SORTES:
            pb.append(f"bouton de {p['id']} : {b}")
    if not p['boutons'] or not p['vient_de'] or not p['paths'] or not p['communs'] or not p['lots']:
        pb.append(f"champ vide : {p['id']}")
communs = {c['id'] for c in d['communs_proposes']}

ecr = list(csv.DictReader(open(f'{H}/ecrans-par-partie.tsv', encoding='utf-8'), delimiter='\t'))
lig = list(csv.DictReader(open(f'{P}/donnees/lignes-regles.tsv', encoding='utf-8'), delimiter='\t'))
chemins = {e['chemin'] for e in ecr}
lids = {l['id'] for l in lig}

anc = defaultdict(set)
for p in d['parties']:
    for v in p['vient_de']:
        anc[v].add(p['id'])
anciennes = sorted({e['partie proposée'] for e in ecr if e['partie proposée'].startswith('societe/')} |
                   {l['partie_etude'] for l in lig if l['partie_etude'].startswith('societe/')})
print(len(anciennes), 'anciennes parties de la société')
for a in anciennes:
    if a not in anc:
        pb.append(f'ancienne partie sans suite : {a}')

re_e = {}
for e in d['ecrans']:
    if e['chemin'] not in chemins:
        pb.append(f"écran inconnu : {e['chemin']}")
    if e['chemin'] in re_e:
        pb.append(f"écran en double : {e['chemin']}")
    re_e[e['chemin']] = e['partie']
re_r = {}
for r in d['regles']:
    if r['id'] not in lids:
        pb.append(f"ligne inconnue : {r['id']}")
    if r['id'] in re_r:
        pb.append(f"ligne en double : {r['id']}")
    re_r[r['id']] = r['partie']

EXTERNES = {'cabinet/echanges', 'cabinet/paie-et-dsn', 'cabinet/juridique', 'cabinet/mission', 'cabinet/echeancier',
            'cabinet/ventes-et-achats', 'cabinet/pieces', 'cabinet/foyer-fiscal', 'cabinet/synthese',
            'etablissement/les-caisses', 'etablissement/telecharger-les-documents', 'etablissement/paiement-en-ligne',
            'commun/ventes-hors-de-france', 'commun/versions-des-regles-fiscales'}
for x in d['parties_d_autres_espaces']:
    if set(x) != {'bouton', 'partie', 'raison'} or x['partie'] not in EXTERNES:
        pb.append(f'autre espace : {x}')
cibles = set(re_e.values()) | set(re_r.values())
for c in cibles:
    if c not in ids and c not in communs and c not in EXTERNES:
        pb.append(f'cible inconnue : {c}')
ext_utilises = {c for c in cibles if c in EXTERNES} | {x['partie'] for x in d['parties_d_autres_espaces']}
print('externes utilisés :', sorted(ext_utilises))

# chaque ancienne partie coupée : tout listé
coupees = [a for a, s in anc.items() if len(s) > 1]
print('coupées :', sorted(coupees))
for a in coupees:
    if not a.startswith('societe/'):
        continue
    for e in ecr:
        if e['partie proposée'] == a and e['chemin'] not in re_e:
            pb.append(f"écran non réaffecté de {a} : {e['chemin']}")
    for l in lig:
        if l['partie_etude'] == a and l['id'] not in re_r:
            pb.append(f"ligne non réaffectée de {a} : {l['id']}")

# destination finale et sous-puces
part = {}
for l in lig:
    a = l['partie_etude']
    if l['id'] in re_r:
        part[l['id']] = re_r[l['id']]
    elif a.startswith('societe/'):
        s = anc.get(a, set())
        part[l['id']] = next(iter(s)) if len(s) == 1 else '?'
    else:
        part[l['id']] = a
src = {}
nouveaux = []
for i, pid in part.items():
    if not (pid.startswith('societe/') or i in re_r):
        continue
    f, n = i.rsplit(':', 1)
    if f not in src:
        src[f] = open(f'/home/user/piliqiediteur/.claude/rules/{f}', encoding='utf-8').read().split('\n')
    s = src[f]
    n = int(n)
    ligne = s[n - 1]
    ind = len(ligne) - len(ligne.lstrip(' '))
    if ind == 0 or not ligne.lstrip().startswith(('- ', '* ')):
        continue
    for k in range(n - 2, -1, -1):
        if s[k].strip() and len(s[k]) - len(s[k].lstrip(' ')) < ind:
            m = f'{f}:{k + 1}'
            if part.get(m) != pid:
                avant_m = next((l['partie_etude'] for l in lig if l['id'] == m), None)
                avant_i = next((l['partie_etude'] for l in lig if l['id'] == i), None)
                deja = avant_m != avant_i
                nouveaux.append((deja, i, pid, m, part.get(m)))
            break
for deja, i, pid, m, pm in sorted(nouveaux):
    if not deja:
        pb.append(f'nouvelle sous-puce séparée : {i} ({pid}) sous {m} ({pm})')
print('sous-puces déjà séparées par l’étude :', sum(1 for x in nouveaux if x[0]))

# parties vides et tailles
texte = {l['id']: l['texte'] for l in lig}
taille, nl = Counter(), Counter()
for i, pid in part.items():
    taille[pid] += len(texte[i]) + 1
    nl[pid] += 1
ne = Counter()
for e in ecr:
    a = e['partie proposée']
    if e['chemin'] in re_e:
        ne[re_e[e['chemin']]] += 1
    elif a.startswith('societe/'):
        s = anc.get(a, set())
        ne[next(iter(s)) if len(s) == 1 else '?'] += 1
for p in d['parties']:
    if not nl[p['id']] and not ne[p['id']]:
        pb.append(f"partie vide : {p['id']}")
    if taille[p['id']] > 35000:
        pb.append(f"règles trop longues : {p['id']} {taille[p['id']]}")
if '?' in nl or '?' in ne:
    pb.append('destination inconnue')

# boutons du menu couverts
libelles = ' | '.join(b['libelle'] for p in d['parties'] for b in p['boutons']) + ' | ' + ' | '.join(x['bouton'] for x in d['parties_d_autres_espaces'])
MENU = ['Tableau de bord', 'Cabinet comptable', 'Comptes', 'Vérification', 'Identité', 'Établissements', 'Paramètres fiscaux',
        'Les caisses', 'Ventes', 'Recettes', 'Achats et dépenses', 'Fournisseurs', 'Stock et occasions', 'Charges', 'TVA',
        'Facture électronique', 'Télécharger les documents', 'Journal d’audit', 'Banque', 'Trésorerie', 'Impôts et taxes',
        'Rémunérations', 'Associés et dividendes', 'Tenue de l’exercice', 'Écritures', 'Grand livre', 'Balance', 'Lettrage',
        'Immobilisations', 'Contrôles', 'Clôture de l’exercice', 'Fichier des écritures', 'Données personnelles', 'Intégrations',
        'Abonnement', 'Assistance de PILIQI', 'Vue d’ensemble', 'Messages', 'Documents', 'Comptabilité', 'Déclarations', 'Paie',
        'Juridique', 'Mission et honoraires', 'Le dossier vu par le cabinet', 'Liaison et partage', 'Règles fiscales',
        'Après votre départ', 'Livre des recettes', 'Registre des achats', 'Bonjour', 'Ventes et achats', 'Échanges',
        'Pièces', 'Justificatifs', 'La société', 'Charges de l’établissement', 'Mes notes de frais', 'Coordonnées',
        'Paiement en ligne', 'Ma déclaration de revenus', 'Registres et occasions', 'Mon expert-comptable']
for m in MENU:
    if m not in libelles:
        pb.append(f'bouton du menu sans partie : {m}')

print(len(d['parties']), 'parties ;', len(re_e), 'écrans ;', len(re_r), 'lignes')
print(len(pb), 'problème(s)')
for m in pb:
    print(' -', m)

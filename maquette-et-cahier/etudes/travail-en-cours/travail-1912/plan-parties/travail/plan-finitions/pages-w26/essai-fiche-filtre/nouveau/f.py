"""Rassemble, pour chaque partie, ses écrans, tous leurs boutons et ce qu'ils affichent.

Entrées :
- donnees/ecrans-par-partie.tsv (écrit par outils/appliquer_decoupage.py : chemin, code, partie, titre,
  ecran_galerie, etat) ; avec l'option --etude, l'ancien relevé historique/parties/ecrans-par-partie.tsv
  (colonne « partie proposée »), pour essayer l'outil avant la fin du découpage ;
- donnees/donnees-par-ecran.jsonl (outils/donnees_ecrans.py) ;
- historique/parties/boutons-par-ecran.tsv (chaque geste de chaque écran, sa cible et la partie de la cible).

Sorties :
- donnees/parties/<espace>/<nom>.ecrans.json : par écran de la galerie (code), ses pages (chemin, titre,
  état), ses boutons sans doublon, et ce qu'il affiche (intitulés, colonnes des tableaux, champs, termes,
  cartes, fenêtres et leurs champs), réunis sur toutes ses pages ;
- donnees/parties-taille.tsv : pour chaque partie, le nombre d'écrans, de pages, de boutons, de champs,
  de colonnes affichées et de lignes de règles (si donnees/regles-par-partie.tsv existe).
Les pages « retirée de la galerie » ne comptent pas : ce sont d'anciennes versions.

Sans partie en argument, toutes les parties s'écrivent. Avec des parties en argument (« python3 -I
outils/fiche_ecrans.py cabinet/juridique societe/tva … »), seules leurs fiches s'écrivent et seules leurs lignes de
donnees/parties-taille.tsv se refont ; les autres fiches et lignes restent telles quelles (par exemple, celles des
parties d'essai qu'un réalignement reprendra). Une partie inconnue arrête l'outil sans rien écrire.
"""
import csv
import json
import os
import sys
from collections import OrderedDict, defaultdict

R = '/tmp/claude-0/s/776445562285/scratchpad'
P = f'{R}/plan-parties'
H = f'{R}/historique/parties'

ETUDE = '--etude' in sys.argv
CHOIX = [a for a in sys.argv[1:] if not a.startswith('--')]
if ETUDE:
    src = f'{H}/ecrans-par-partie.tsv'
    col_partie, col_gal, col_etat = 'partie proposée', 'écran de la galerie', 'état'
    sortie = f'{P}/donnees/parties-etude'
else:
    src = f'{P}/donnees/ecrans-par-partie.tsv'
    col_partie, col_gal, col_etat = 'partie', 'ecran_galerie', 'etat'
    sortie = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties/travail/plan-finitions/pages-w26/essai-fiche-filtre/nouveau/parties'
if not os.path.exists(src):
    sys.exit(f'absent : {src} (lancer outils/appliquer_decoupage.py, ou --etude pour essayer)')

ecrans = [e for e in csv.DictReader(open(src, encoding='utf-8'), delimiter='\t')
          if (e.get('chemin') or '').endswith('.html') and (e.get(col_etat) or '') != 'retirée de la galerie']

donnees = {}
for ligne in open(f'{P}/donnees/donnees-par-ecran.jsonl', encoding='utf-8'):
    d = json.loads(ligne)
    donnees[d['chemin']] = d

boutons = defaultdict(list)
for b in csv.DictReader(open(f'{H}/boutons-par-ecran.tsv', encoding='utf-8'), delimiter='\t'):
    if b.get('écran') and b.get('libellé du bouton') is not None:
        boutons[b['écran']].append(b)


def ajoute(liste, valeur):
    if valeur and valeur not in liste:
        liste.append(valeur)


def zone_vide():
    return {'intitules': [], 'tableaux': OrderedDict(), 'champs': OrderedDict(), 'termes': OrderedDict(), 'cartes': []}


def verse(z, zone):
    for i in zone.get('intitules', []):
        ajoute(z['intitules'], i)
    for t in zone.get('tableaux', []):
        cle = ' | '.join(t.get('colonnes', []))
        if cle and cle not in z['tableaux']:
            z['tableaux'][cle] = {'colonnes': t.get('colonnes', []), 'exemple': t.get('exemple', [])}
    for c in zone.get('champs', []):
        cle = (c.get('libelle') or '') + '\t' + (c.get('nom') or '') + '\t' + (c.get('type') or '')
        if cle.strip() and cle not in z['champs']:
            z['champs'][cle] = {k: v for k, v in c.items() if k != 'valeur'}
    for t in zone.get('termes', []):
        if t and t[0] not in z['termes']:
            z['termes'][t[0]] = t[1] if len(t) > 1 else ''
    for c in zone.get('cartes', []):
        ajoute(z['cartes'], c[:160])


def fige(z):
    return {'intitules': z['intitules'], 'tableaux': list(z['tableaux'].values()),
            'champs': list(z['champs'].values()), 'termes': [[k, v] for k, v in z['termes'].items()],
            'cartes': z['cartes']}


parties = defaultdict(lambda: OrderedDict())
for e in ecrans:
    p = e[col_partie]
    code = e['code'] or e['chemin']
    g = parties[p].setdefault(code, {'code': e['code'], 'galerie': e.get(col_gal, ''), 'pages': [],
                                     'page': zone_vide(), 'fenetres': OrderedDict(), 'boutons': OrderedDict(),
                                     '_titres': set()})
    g['pages'].append({'chemin': e['chemin'], 'titre': e['titre'], 'etat': e.get(col_etat, '')})
    d = donnees.get(e['chemin'])
    if d:
        verse(g['page'], d['page'])
        for f in d.get('fenetres', []):
            titre = f.get('titre') or (f.get('intitules') or [''])[0] or '(fenêtre sans titre)'
            z = g['fenetres'].setdefault(titre, zone_vide())
            verse(z, f)
    etiquette = f"{e['code']} · {e['titre']}"
    if etiquette not in g['_titres']:
        g['_titres'].add(etiquette)
        for b in boutons.get(etiquette, []):
            if b['précision'] == 'autre exemple du même écran':
                continue
            cle = (b['libellé du bouton'], b['sorte'], b['cible'], b['précision'])
            if cle not in g['boutons']:
                g['boutons'][cle] = {'libelle': b['libellé du bouton'], 'sorte': b['sorte'], 'cible': b['cible'],
                                     'partie_cible': b['partie de la cible'], 'zone': b['zone'],
                                     'precision': b['précision'], 'premiere_page': b['première page où il paraît']}

inconnues = sorted(set(CHOIX) - set(parties))
if inconnues:
    sys.exit(f'partie inconnue (aucun écran à elle dans {src}) : {", ".join(inconnues)} ; rien n’est écrit')

regles = defaultdict(int)
if os.path.exists(f'{P}/donnees/regles-par-partie.tsv'):
    for r in csv.DictReader(open(f'{P}/donnees/regles-par-partie.tsv', encoding='utf-8'), delimiter='\t'):
        regles[r.get('partie', '')] += 1

tailles = []
for p, groupes in sorted(parties.items()):
    if CHOIX and p not in CHOIX:
        continue
    sortie_p = []
    nb_b = nb_c = nb_col = nb_pages = 0
    for code, g in groupes.items():
        item = {'code': g['code'], 'galerie': g['galerie'], 'pages': g['pages'], 'page': fige(g['page']),
                'fenetres': [dict(titre=t, **fige(z)) for t, z in g['fenetres'].items()],
                'boutons': list(g['boutons'].values())}
        nb_b += len(item['boutons'])
        nb_c += len(item['page']['champs']) + sum(len(f['champs']) for f in item['fenetres'])
        nb_col += sum(len(t['colonnes']) for t in item['page']['tableaux']) + len(item['page']['termes'])
        nb_pages += len(g['pages'])
        sortie_p.append(item)
    chemin = f"{sortie}/{p.replace(':', '-')}.ecrans.json"
    os.makedirs(os.path.dirname(chemin), exist_ok=True)
    json.dump({'partie': p, 'ecrans': sortie_p}, open(chemin, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    tailles.append([p, len(groupes), nb_pages, nb_b, nb_c, nb_col, regles.get(p, '')])

nom_tailles = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties/travail/plan-finitions/pages-w26/essai-fiche-filtre/nouveau/parties-taille.tsv'
ENTETE = ['partie', 'ecrans', 'pages', 'boutons', 'champs', 'donnees_affichees', 'lignes_regles']
if CHOIX and os.path.exists(nom_tailles):
    # seules les lignes des parties choisies se refont ; les autres se gardent telles quelles
    lignes_t = {r[0]: r for r in csv.reader(open(nom_tailles, encoding='utf-8'), delimiter='\t') if r and r[0] != 'partie'}
    for t in tailles:
        lignes_t[t[0]] = t
    tailles = [lignes_t[k] for k in sorted(lignes_t)]
with open(nom_tailles, 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n')
    w.writerow(ENTETE)
    w.writerows(tailles)
sans = sum(1 for e in ecrans if e['chemin'] not in donnees and (not CHOIX or e[col_partie] in CHOIX))
print(f'{len(CHOIX) if CHOIX else len(parties)} parties écrites sur {len(parties)}, '
      f'{sum(1 for e in ecrans if not CHOIX or e[col_partie] in CHOIX)} pages ({sans} sans relevé de données) → '
      f'{sortie}/ ; tailles : {nom_tailles}')

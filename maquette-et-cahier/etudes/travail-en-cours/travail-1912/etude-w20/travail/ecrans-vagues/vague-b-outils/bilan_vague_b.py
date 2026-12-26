"""Écrit travail/ecrans-vagues/vague-b.md : lots de la vague B, nombres, ordre du dessin et chaînes parallèles, porte et essai,
ce qui reste pour la vague C et décisions de Claude. Lit les lots, generation.json, la sortie de la porte officielle, celle de l'essai,
vague-b-ecarts.md et questions.md. Vérifie que deux lots n'ont aucun fichier commun et que l'ordre tient chaque dépendance
(index d'un module qui montre les écrans d'un autre lot, écran nouveau dont le modèle est une page d'un autre lot, accueil SP1).
Lancer : python3 -I bilan_vague_b.py (après generer_vague_b.py, ecarts_vague_b.py, la porte et l'essai)."""
import collections
import csv
import json
import os
import re

W = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/'
V = W + 'travail/ecrans-vagues/'
O = V + 'vague-b-outils/'
LOTS = ['WBa', 'WBb', 'WBc', 'WBd', 'WBe', 'WBf', 'WBg', 'WBh', 'WBi', 'WBj']
CHAINES = [('Chaîne 1', ['WBa', 'WBj']), ('Chaîne 2', ['WBc', 'WBi']), ('Chaîne 3', ['WBb', 'WBd']), ('Chaîne 4', ['WBf', 'WBg', 'WBh'])]
APRES_LES_CHAINES = ['WBe']

lots = {k: json.load(open(W + 'lots/%s.json' % k, encoding='utf-8')) for k in LOTS}
gen = json.load(open(O + 'generation.json', encoding='utf-8'))
liens = json.load(open(W + 'lots/WB-liens.json', encoding='utf-8'))
porte = open(V + 'o-porte-vague-b.txt', encoding='utf-8').read()
essai = open(V + 'essai-porte-b/o-essai.txt', encoding='utf-8').read()
ecarts = open(V + 'vague-b-ecarts.md', encoding='utf-8').read()
questions = open(V + 'questions.md', encoding='utf-8').read()
# Dernière décision de la vague, lue dans questions.md (Q35 et suivantes)
DERNIERE_Q = max(int(x) for x in re.findall(r'^## Q(\d+)\.', questions, re.M))
# Défauts de pages de vague C relevés à la vérification de la vague B, hors du balayage : (page vivante, défaut)
RELEVES_VAGUE_C = [
    ('images-module-1d/images-module-17-N17.10-noter-un-depot-fenetre-expert-comptable-declare.html',
     "menu de l'expert-comptable déclaré qui allume « TVA » au lieu de « Impôts et taxes » (sa page de fond, "
     "N17.10-impots-et-taxes-expert-comptable-declare, allume « Impôts et taxes ») ; à corriger au dessin de la vague C (questions.md Q44)"),
]

# ------------------------------------------------------------------ fichiers de chaque lot : aucun fichier commun à deux lots
fichiers = collections.defaultdict(set)
for k, d in lots.items():
    for e in d['pages_a_corriger']:
        fichiers[e['chemin']].add(k)
    for x in d['ecrans_nouveaux']:
        fichiers[x['chemin']].add(k)
    for r in d['pages_a_retirer']:
        fichiers[r['chemin']].add(k)
communs = {c: sorted(ks) for c, ks in fichiers.items() if len(ks) > 1}
if communs:
    raise SystemExit('fichiers communs à deux lots : %s' % communs)
lot_de = {c: next(iter(ks)) for c, ks in fichiers.items()}

# ------------------------------------------------------------------ dépendances
deps = collections.defaultdict(dict)
for k, d in lots.items():
    for x in d['ecrans_nouveaux']:
        o = lot_de.get(x['modele'])
        if o and o != k:
            deps[k].setdefault(o, []).append("l'écran nouveau %s part de %s, page du lot %s" % (x['id'], os.path.basename(x['modele']), o))
    for e in d['pages_a_corriger']:
        if e['sorte'] != 'index':
            continue
        for h_ in e.get('html_doit_contenir', []):
            h = h_['texte'] if isinstance(h_, dict) else str(h_)
            for c, o in lot_de.items():
                if o != k and c.endswith('.html') and os.path.basename(c) in h:
                    deps[k].setdefault(o, [])
                    raison = "l'index %s montre les écrans du lot %s" % (e['chemin'], o)
                    if raison not in deps[k][o]:
                        deps[k][o].append(raison)
deps['WBj'].setdefault('WBa', []).append("l'accueil du site public (SP1) montre l'image de la page « Abonnement » (lot WBa)")

# ordre : chaque lot d'une chaîne après le précédent ; WBe après les chaînes
fait_avant = {}
for _, ch in CHAINES:
    for i, k in enumerate(ch):
        fait_avant[k] = set(ch[:i])
tous_premiers = set()
for _, ch in CHAINES:
    tous_premiers |= set(ch)
for k in APRES_LES_CHAINES:
    fait_avant[k] = set(tous_premiers)
if set(fait_avant) != set(LOTS):
    raise SystemExit('lots hors des chaînes : %s' % (set(LOTS) - set(fait_avant)))
for k, ds in deps.items():
    for o in ds:
        if o not in fait_avant[k]:
            raise SystemExit("l'ordre ne tient pas : %s doit venir après %s" % (k, o))
dossiers_communs = collections.defaultdict(set)
for c, k in lot_de.items():
    dossiers_communs[os.path.dirname(c)].add(k)


def compte(d, sorte):
    return sum(1 for e in d['pages_a_corriger'] if e['sorte'] == sorte)


def section_porte(lettre):
    m = re.search(r'^== %s\.[^\n]*' % re.escape(lettre), porte, re.M)
    return m.group(0)[3:] if m else '(absente)'


def titres_questions(de, a):
    out = []
    for m in re.finditer(r'^## Q(\d+)\. (.+)$', questions, re.M):
        if de <= int(m.group(1)) <= a:
            out.append((int(m.group(1)), m.group(2)))
    return out


def tableau_de_section(titre_contient):
    """Lignes « | `page` | vague | ce qui y est | » des sections ### de vague-b-ecarts.md dont le titre répond à l'expression."""
    out = []
    for m in re.finditer(r'^### (.+?) \((\d+)\)\n(.*?)(?=^### |^## |\Z)', ecarts, re.M | re.S):
        if re.search(titre_contient, m.group(1)):
            for li in m.group(3).split('\n'):
                c = re.match(r'\| `([^`]+)` \| ([^|]+) \| (.+) \|$', li)
                if c:
                    out.append((c.group(1), c.group(2).strip(), c.group(3).strip(), m.group(1)))
    return out


L = []
A = L.append
A('# Vague B : lots de dessin de la carte, de l\'abonnement, de « Paiement par lien », de la commission et de la place des documents')
A('')
A("Maquette : commit 28b7ae5c (vague A commitée), branche claude/sauvegarde-maquette-cahier. Règles : commit a38cd995 (W30 lots 1, 1 bis et 2 bis), "
  "lues par `git show`. Rien n'est dessiné dans ce travail : les lots disent quoi dessiner, `W/consignes-vague-b.md` comment, et "
  "la porte le contrôle. Ce fichier se refait par `vague-b-outils/bilan_vague_b.py`.")
A('')
A("Règle des vagues (décision de Claude) : chaque page se redessine une seule fois, dans la vague de sa dernière dépendance. Vague A : "
  "faite (W29 et part de W27i). Vague B : maintenant (carte, abonnement, « Paiement par lien », commission, « Stockage » et place des "
  "documents, avec les pages de W29 et de W27i qui les recoupent). Vague C : après le commit des règles de W30 lot 2 (espace du "
  "cabinet, pages vues par un membre du cabinet ou par l'expert-comptable déclaré, W28) ; aucune page de vague C n'entre en vague B.")
A('')
A("Page vivante : la copie de images-module-1d, sinon celle de images-module-1c, sinon l'original. Une autre variante se corrige "
  "(sa propre entrée, « variante à corriger ») si son texte visible est celui de la page vivante ; sinon elle est figée et ne se "
  "touche pas. Les pages depart-* ne se touchent jamais. Les prix sont ceux des règles, les montants ceux de "
  "`vague-b-outils/calculs-vague-b.json`.")
A('')
A('W = `/tmp/claude-0/s/776445562285/scratchpad/etude-w20`')
A('')
A('## Fichiers')
A('')
A('- Lots : `W/lots/WBa.json` à `W/lots/WBj.json` ; liens à écrire dans la maquette cliquable : `W/lots/WB-liens.json`.')
A('- Consignes de dessin : `W/consignes-vague-b.md`.')
A('- Porte : `W/verif/porte-vague-b.py` ; sortie `W/travail/ecrans-vagues/o-porte-vague-b.txt` ; empreintes des variantes figées '
  '`W/travail/ecrans-vagues/empreintes-vague-b-avant-dessin.json` (questions.md Q46).')
A('- Table recalibrée : `W/travail/ecrans-vagues/vague-b-table.tsv` ; écart au relevé : `W/travail/ecrans-vagues/vague-b-ecarts.md` ; '
  'décisions : `W/travail/ecrans-vagues/questions.md` (Q35 à Q%d).' % DERNIERE_Q)
A('- Outils : `W/travail/ecrans-vagues/vague-b-outils/` (`generer_vague_b.py` et ses modules, `calculs-vague-b.json`, '
  '`ecarts_vague_b.py`, `consignes_vague_b.py`, `bilan_vague_b.py`) ; essai de la porte : `W/travail/ecrans-vagues/essai-porte-b/`.')
A('')
A('## Nombres')
A('')
A('| Lot | Objet | Pages vivantes | Index | Variantes à corriger | Variantes figées | Écrans nouveaux | Page à retirer |')
A('|---|---|---|---|---|---|---|---|')
tot = collections.Counter()
for k, d in lots.items():
    pv, ix, va = compte(d, 'page vivante'), compte(d, 'index'), compte(d, 'variante à corriger')
    fg, en, rt = len(d['exclus']), len(d['ecrans_nouveaux']), len(d['pages_a_retirer'])
    tot.update({'pv': pv, 'ix': ix, 'va': va, 'fg': fg, 'en': en, 'rt': rt, 'entrees': len(d['pages_a_corriger'])})
    A('| %s | %s | %d | %d | %d | %d | %d | %d |' % (k, d['objet'], pv, ix, va, fg, en, rt))
A('| Total | | %d | %d | %d | %d | %d | %d |' % (tot['pv'], tot['ix'], tot['va'], tot['fg'], tot['en'], tot['rt']))
A('')
A("Vague B : %d pages vivantes et %d index (de %d à %d par lot, index compris), %d entrées de lot en tout, %d écrans nouveaux ; chaque "
  "page vivante est dans un seul lot, ses variantes à corriger avec elle. %d pages que le relevé rangeait en vague B en sortent "
  "(questions.md Q41) ; %d liens s'écrivent dans la maquette cliquable après le dessin (`lots/WB-liens.json`) ; %d écrans nouveaux "
  "s'ouvrent par un état ou une adresse et se relient quand la page qui les ouvre existe (`vague-b-ecarts.md`)."
  % (tot['pv'], tot['ix'], min(compte(d, 'page vivante') + compte(d, 'index') for d in lots.values()),
     max(compte(d, 'page vivante') + compte(d, 'index') for d in lots.values()), tot['entrees'], tot['en'], len(gen['sorties']),
     len(liens), len(gen['ecrans_sans_lien'])))
A('')
A("## Ordre du dessin")
A('')
A("Deux lots se dessinent en même temps seulement s'ils n'ont aucun fichier commun : c'est le cas de tous les lots (vérifié par cet "
  "outil sur les pages, les écrans nouveaux et la page retirée). Les captures de chaque lot vont dans son propre dossier "
  "(`dessin-1d/ECH-<lot>/`), ce que `cap-lot.sh` permet en parallèle. La porte se lance sous `flock` : deux lots ne la lancent "
  "jamais en même temps.")
A('')
A('Dépendances :')
A('')
for k in LOTS:
    for o, raisons in sorted(deps.get(k, {}).items()):
        A('- %s après %s : %s.' % (k, o, ' ; '.join(raisons) if raisons else 'voir le lot'))
A('')
A('Chaînes, en parallèle, chacune dans son ordre :')
A('')
for nom, ch in CHAINES:
    A('- %s : %s.' % (nom, ', puis '.join(ch)))
A('- Quand WBa, WBb, WBc et WBd sont faits (porte du lot à 0 en A à E) : %s, en parallèle des lots qui restent.'
  % ', '.join(APRES_LES_CHAINES))
A('')
A('Après le dessin, le coordinateur, dans cet ordre :')
A('')
for r in [r for d in lots.values() for r in d['pages_a_retirer']]:
    A("1. Une fois WBi fait (l'index du module 05 n'a plus le lien, questions.md Q50) : retirer `%s` et ses images vers "
      "`/tmp/claude-0/s/776445562285/scratchpad/retires/vague-b/` (section F), puis écrire « (retirée en vague B) » à la ligne 18 de "
      "`images-module-1d/LISEZMOI-ECH-W2.md` (section D)." % r['chemin'])
A("2. Relier la maquette cliquable : les %d liens de `lots/WB-liens.json` (le bouton « Proposer depuis le stock bas » de N5.13 et les "
  "écrans nouveaux), puis les écrans nouveaux qui s'ouvrent par un état, et ôter la page retirée du moteur (`decisions.json`, "
  "`_reliure.json`, `_global.json`) : section G." % len(liens))
A("3. Relancer la porte jusqu'à 0, puis commiter la maquette avec les listes `travail/vague-b-dessin/<lot>-a-commiter.txt`.")
A('')
A('## Porte')
A('')
A('`cd /tmp/claude-0/s/776445562285/scratchpad/etude-w20 && flock verif/porte.lock python3 -I verif/porte-vague-b.py [--lot <lot>]`')
A('')
A("Sections : A montants (chaque montant nouveau d'un cas de l'entrée ou des règles) ; B consignes justes avant le dessin (textes de "
  "la règle, citations, lots disjoints, aucune page de vague C, liens) ; C pages corrigées et écrans nouveaux (« doit disparaître », "
  "« doit apparaître », menu cible et « Caisse » en tête de « Ventes » pour un propriétaire, ni « moi-même ici », ni « neuf "
  "fonctions », ni « Paiement par lien » vendu ou à 20 €, bulle à 0,22 € TTC au texte de la règle, aucun ancien texte de la commission, bande, citations, variantes figées "
  "inchangées, écran nouveau qui n'est pas son modèle et ne nomme aucune ancienne formule) ; D liens et documents de la page retirée ; "
  "E écrans et captures (marques de travail, « magasin », citations hors de la bande, quatre images récentes, alertes du rapport) ; "
  "« Reste à dessiner » ; F page à retirer ; G liens à relier. Code 1 tant qu'il reste quelque chose, 2 pour un lot inconnu.")
A('')
A('Résultat avant tout dessin :')
A('')
for lettre in ('A', 'B', 'C', 'D', 'E', 'Reste à dessiner', 'F', 'G'):
    A('- %s' % (section_porte(lettre) if len(lettre) == 1 else re.search(r'^== (%s[^\n]*)' % lettre, porte, re.M).group(1)))
m_tot = re.search(r'^TOTAL[^\n]*', porte, re.M)
A('- %s ; code 1.' % (m_tot.group(0) if m_tot else 'TOTAL absent'))
A('')
A("B est à 0 : les consignes sont justes avant le dessin ; C, D et E n'ont rien à dire tant que rien n'est dessiné.")
A('')
A('## Essai de la porte')
A('')
ok = [li for li in essai.split('\n') if li.startswith('OK')]
ko = [li for li in essai.split('\n') if li.startswith('ÉCHEC')]
A("`essai-porte-b/essai.py` fait chaque cas dans une copie à part (`essai-porte-b/cas/<cas>/`, jamais dans la maquette), avec "
  "`--superpose`, `--avant`, `--rapports`, `--sortie` et `--empreintes`, et vérifie que la porte trouve ce qu'elle doit : "
  "%d cas justes sur %d (`essai-porte-b/o-essai.txt`)." % (len(ok), len(ok) + len(ko)))
A('')
for li in ok + ko:
    A('- %s' % li.replace('OK   ', 'OK · ').replace('ÉCHEC ', 'ÉCHEC · '))
A('')
A('## Lots')
A('')
for k, d in lots.items():
    A('### %s' % k)
    A('')
    A('%s Se dessine après : %s.' % (d['objet'], d['apres_le_lot']))
    A('')
    for e in d['pages_a_corriger']:
        A('- %s `%s` (%s)' % (e['id'], e['chemin'], e['sorte']))
    for x in d['ecrans_nouveaux']:
        A('- %s `%s` (écran nouveau : %s)' % (x['id'], x['chemin'], x['nom']))
    for r in d['pages_a_retirer']:
        A('- `%s` (page à retirer par le coordinateur)' % r['chemin'])
    if d['exclus']:
        A('- Variantes figées, qui ne se touchent pas : %s.' % ', '.join('`%s`' % (x if isinstance(x, str) else x.get('chemin', ''))
                                                                         for x in d['exclus']))
    A('')
A('## Pages qui sortent de la vague B (questions.md Q41)')
A('')
for c, raison in gen['sorties']:
    A('- `%s` : %s.' % (c, raison))
A('')
A('## Ce qui reste pour la vague C (après le commit des règles de W30 lot 2)')
A('')
A("Chaque page s'y dessine une seule fois, avec ses changements de la vague B (questions.md Q44) : forfait et fonctions au lieu des "
  "formules, « 1 compte en plus de celui du propriétaire », bulle de « Paiement par lien » au texte de la règle, « Caisse » en tête de "
  "« Ventes » pour un propriétaire, plus de « moi-même ici », citations mortes corrigées.")
A('')
rec = list(csv.reader(open(V + 'recouvrements.tsv', encoding='utf-8'), delimiter='\t'))
entete = rec[0]
rec_c = [dict(zip(entete, x)) for x in rec[1:] if dict(zip(entete, x)).get('vague') == 'C']
par_lot = collections.Counter()
nb_var_c = 0
for d_ in rec_c:
    for l_ in d_['lots'].replace(',', ' ').split():
        par_lot[l_] += 1
    nb_var_c += len([v_ for v_ in d_['variantes_a_corriger'].split(' ; ') if v_.strip()])
A("`recouvrements.tsv` range %d pages vivantes en vague C, avec %d variantes à corriger (%s ; une page peut venir de plusieurs "
  "lots) ; celles que touchent la carte ou W30 lot 1 y prennent leurs changements de la vague B." % (
      len(rec_c), nb_var_c, ', '.join('%s %d' % (k_, v_) for k_, v_ in par_lot.most_common())))
A('')
A("Le balayage de toute la maquette (`vague-b-outils/scan-vague-b.json`) trouve encore une marque de la vague B sur ces pages de "
  "vague C, hors des lots :")
A('')
ETIQUETTES = {'formule :': 'ancienne formule :', 'trois_comptes :': '« 3 comptes » :', 'moimeme :': '« moi-même ici » :'}
rangees = tableau_de_section(r'[Vv]ague C')
vues = set()
for c, vague, quoi, titre in rangees:
    if c in vues:
        continue
    vues.add(c)
    for k_, v_ in ETIQUETTES.items():
        quoi = re.sub(r'(^|; )' + re.escape(k_), r'\1' + v_, quoi)
    A('- `%s` (%s) : %s.' % (c, vague, quoi.rstrip('.')))
for li in ecarts.split('\n'):
    mm = re.match(r'\| (C14, C16|page « Abonnement » du cabinet[^|]*) \| ([^|]+) \|$', li)
    if mm:
        A('- %s : %s.' % (mm.group(1), mm.group(2).strip()))
for c_, defaut_ in RELEVES_VAGUE_C:
    if c_ not in vues:
        vues.add(c_)
        A('- `%s` (C) : %s.' % (c_, defaut_))
mc = re.search(r'^## Citations mortes laissées à la vague C\n\n(.+?)$', ecarts, re.M)
if mc:
    A('- %s' % mc.group(1))
A('')
A("%d pages de vague C hors des lots portent encore une marque ; les pages qu'un autre lot retire (W28, W30 lot 2) ne se "
  "redessinent pas (questions.md Q6) ; la page de l'API refusée (N22.2) ne se redessine dans aucune vague (Q2). Le détail, avec les "
  "faux positifs, est dans `vague-b-ecarts.md`." % len(vues))
A('')
A('## Décisions de Claude (questions.md)')
A('')
for num, titre in titres_questions(35, DERNIERE_Q):
    A('- Q%d. %s (décision de Claude, option recommandée).' % (num, titre))
A('')
A("Décisions déjà écrites qui servent ici : Q2 (N22.2 et les autres pages de l'API) ; Q4 (pages qui omettent « Paiement en ligne » "
  "et vague B) ; Q6 (page qu'un lot change et qu'un autre retire).")

open(V + 'vague-b.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('vague-b.md : %d lignes ; %d pages vivantes, %d index, %d variantes, %d figées, %d écrans ; essai %d/%d ; vague C %d pages'
      % (len(L), tot['pv'], tot['ix'], tot['va'], tot['fg'], tot['en'], len(ok), len(ok) + len(ko), len(vues)))

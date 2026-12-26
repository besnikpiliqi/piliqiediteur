"""Écrit etude-w20/consignes-vague-b.md : consignes de dessin des lots WBa à WBj, sur le modèle de consignes-w29.md.
Lit les lots (lots/WB*.json), les textes de règle de verif/porte-vague-b.py (TEXTES_REGLE, lus par ast, sans lancer la porte) et la
liste des fichiers de règles au commit a38cd995 (git ls-tree, lecture seule). N'écrit que consignes-vague-b.md.
Lancer : python3 -I consignes_vague_b.py (après generer_vague_b.py)."""
import ast
import collections
import json
import os
import re
import subprocess

R = '/tmp/claude-0/s/776445562285/scratchpad/'
W = R + 'etude-w20/'
EC = R + 'maquette/maquette-et-cahier/en-cours/'
DEPOT = '/home/user/piliqiediteur'
COMMIT = 'a38cd995'
LOTS = ['WBa', 'WBb', 'WBc', 'WBd', 'WBe', 'WBf', 'WBg', 'WBh', 'WBi', 'WBj']
CAP = 'cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-%s %s %s'
CITATION = re.compile(r'([\w-]+\.md),? ((?:l\. \d+(?:,| et)? ?)+)')

# Dernière décision de la vague, lue dans questions.md (Q35 et suivantes)
DERNIERE_Q = max(int(x) for x in re.findall(r'^## Q(\d+)\.', open('/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/ecrans-vagues/questions.md', encoding='utf-8').read(), re.M))
lots = {k: json.load(open(W + 'lots/%s.json' % k, encoding='utf-8')) for k in LOTS}
liens = json.load(open(W + 'lots/WB-liens.json', encoding='utf-8'))
arbre = subprocess.run(['git', '-C', DEPOT, 'ls-tree', '--name-only', COMMIT, '.claude/rules/'], capture_output=True, text=True)
FICHIERS_REGLES = {os.path.basename(x) for x in arbre.stdout.split()}
if not FICHIERS_REGLES:
    raise SystemExit('liste des règles au commit %s illisible' % COMMIT)

porte = ast.parse(open(W + 'verif/porte-vague-b.py', encoding='utf-8').read())
TEXTES_REGLE = None
for noeud in porte.body:
    if isinstance(noeud, ast.Assign) and any(isinstance(t, ast.Name) and t.id == 'TEXTES_REGLE' for t in noeud.targets):
        TEXTES_REGLE = ast.literal_eval(noeud.value)
if not TEXTES_REGLE:
    raise SystemExit('TEXTES_REGLE introuvable dans la porte')

# règles citées par les lots (raisons des entrées, règles des écrans nouveaux), au commit a38cd995
cites = collections.defaultdict(set)
for d in lots.values():
    textes = [e['raison'] for e in d['pages_a_corriger']] + [x['regle'] for x in d['ecrans_nouveaux']]
    textes += [r['raison'] for r in d['pages_a_retirer']]
    for t in textes:
        for fic, suite in CITATION.findall(t):
            if fic in FICHIERS_REGLES:
                for k in re.findall(r'\d+', suite):
                    cites[fic].add(int(k))


def texte_regle(fic):
    r_ = subprocess.run(['git', '-C', DEPOT, 'show', '%s:.claude/rules/%s' % (COMMIT, fic)], capture_output=True, text=True)
    return r_.stdout.split('\n') if r_.returncode == 0 else []


def lignes_de(fic):
    """Lignes citées, hors lignes vides au commit (une citation morte, comme developpement.md l. 35, ne se lit pas)."""
    t = texte_regle(fic)
    v = [k for k in sorted(cites[fic]) if k <= len(t) and t[k - 1].strip()]
    return ', '.join('l. %d' % k for k in v)


def sortes(d):
    c = collections.Counter(e['sorte'] for e in d['pages_a_corriger'])
    morceaux = ['%d vivantes' % c['page vivante']]
    if c['variante à corriger']:
        morceaux.append('%d variante%s' % (c['variante à corriger'], 's' if c['variante à corriger'] > 1 else ''))
    if c['index']:
        morceaux.append('%d index' % c['index'])
    return '%d (%s)' % (len(d['pages_a_corriger']), ', '.join(morceaux))


def captures(lot, d):
    pages = [e['chemin'] for e in d['pages_a_corriger'] if e['sorte'] != 'index'] + [x['chemin'] for x in d['ecrans_nouveaux']]
    par_dossier = collections.OrderedDict()
    for c in pages:
        par_dossier.setdefault(os.path.dirname(c), []).append(os.path.basename(c)[:-5])
    out = []
    dossiers_du_nom = collections.defaultdict(set)
    for dossier, noms in par_dossier.items():
        for i in range(0, len(noms), 12):
            out.append(CAP % (lot, dossier, ' '.join(noms[i:i + 12])))
        for nm in noms:
            dossiers_du_nom[nm].add(dossier)
    doubles = sorted(nm for nm, ds in dossiers_du_nom.items() if len(ds) > 1)
    return out, doubles, len(pages)


nb = {k: collections.Counter() for k in ('tot',)}
tot = collections.Counter()
for d in lots.values():
    for e in d['pages_a_corriger']:
        tot[e['sorte']] += 1
        if e.get('menu_cible') and e.get('menu_cible') != e.get('menu_avant'):
            tot['menus'] += 1
        if e.get('bande_a_creer'):
            tot['bande_a_creer'] += 1
        if e.get('consigne_de_la_carte'):
            tot['carte'] += 1
        if e.get('calcul'):
            tot['calcul'] += 1
        for b in e.get('bande_doit_disparaitre', []):
            if b['texte'].startswith('Retiré · « Caisse »'):
                tot['retire_caisse'] += 1
            if b.get('consigne', '').startswith('citation morte'):
                tot['citation_35'] += 1
                tot.setdefault('entrees_mortes', set()).add(e['id'])
    tot['exclus'] += len(d['exclus'])
    tot['ecrans'] += len(d['ecrans_nouveaux'])
retrait = [r for d in lots.values() for r in d['pages_a_retirer']]
lot_du_retrait = [k for k, d in lots.items() if d['pages_a_retirer']]

L = []
A = L.append
A('# Lots WBa à WBj : la carte, l\'abonnement, « Paiement par lien », la commission et la place des documents (vague B)')
A('')
A("La société paie le forfait (13,00 € HT par mois : 1 établissement, 1 compte en plus de celui du propriétaire, 20 factures) et "
  "les fonctions qu'elle prend, sous un plafond de 79 € HT par mois (`abonnements-formules.md` l. 19 et l. 54). « Paiement par lien » "
  "est dans le forfait, sans case ni prix, avec sa bulle « i » ; Stripe retient pour PILIQI 0,22 € TTC sur chaque paiement réussi "
  "par un lien, la même somme dans tous les territoires, et rien n'est jamais rendu ; la facture du mois des commissions tire son HT et "
  "sa TVA de ce que Stripe a retenu, et se dit déjà payée (`abonnements-formules.md` l. 26 ; `commission-paiement-en-ligne.md` l. 22 à "
  "l. 24 et l. 28). La place des documents déposés est de 1 Go "
  "compris, sans limite avec « Stockage » (`place-des-documents.md` l. 21 et l. 22). Il n'y a plus de formule, ni de « neuf "
  "fonctions » : le forfait et huit fonctions.")
A('')
A("Ces consignes valent pour les dix lots WBa à WBj de la vague B. Chaque page se dessine une seule fois, avec tous les changements "
  "qui la touchent : W29, W27i, la carte et W30 lot 1. Une page vue par un cabinet ou par l'expert-comptable déclaré n'est dans aucun "
  "lot : elle se dessine en vague C (questions.md Q44). Tu dessines un lot à la fois, seul, sans commit.")
A('')
A('W = `/tmp/claude-0/s/776445562285/scratchpad/etude-w20`')
A('EC = `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours`')
A('PB = `W/travail/vague-b-dessin`')
A('O = `W/travail/ecrans-vagues/vague-b-outils`')
A('')
A("## À lire d'abord, en entier")
A('')
A("- `W/consignes-w20.md` : interdits, nouvel écran et sa bande (l. 48), marques de travail (l. 47), page trop haute (l. 51), "
  "contraste (l. 67), captures, LISEZMOI.")
A("- `W/lots/<lot>.json` : `pages_a_corriger`, `ecrans_nouveaux`, `pages_a_retirer` et `exclus`. Chaque entrée de `pages_a_corriger` "
  "donne :")
A('  - `chemin`, `page`, `sorte`, `who`, `famille`, `societes` ;')
A("  - `ce_qui_change` : tout ce que la page change, consigne de la carte comprise, déjà corrigée aux règles ;")
A("  - `consigne_de_la_carte` : la ligne de `W/travail/carte/consignes-ecrans.md` (`source`), son texte d'origine "
  "(`texte_de_la_carte`), le texte suivi (`texte`) et les corrections faites (`corrigee_pour_la_vague_b`) ;")
A("  - `calcul` : les cas de `O/calculs-vague-b.json` d'où vient chaque montant de la page ;")
A("  - `doit_disparaitre`, `doit_apparaitre` et `deja_sur_la_page` (texte visible ; `deja_sur_la_page` : textes justes déjà là, qui "
  "restent) ;")
A('  - `attributs_a_corriger` et `html_doit_contenir` ;')
A('  - `menu_avant` et `menu_cible` ;')
A("  - `bande_doit_disparaitre`, `bande_doit_apparaitre`, `bande_a_creer` et `ligne_changee_proposee` ;")
A('  - `figees` et `raison`.')
A("- Chaque entrée de `ecrans_nouveaux` donne `id`, `chemin`, `nom`, `depart` et `page_de_depart`, `compte`, `modele`, `regle`, "
  "`calcul`, `etats` (`rempli`, `vide`, `refus`), `doit_apparaitre` et `lien_maquette_cliquable` ; certains donnent aussi `espace` "
  "(« panneau » : le panneau d'un établissement ; « societe » : l'espace de la société) et `doit_manquer` (textes que l'écran ne "
  "montre jamais).")
A("- `W/travail/ecrans-vagues/vague-b.md` (lots, ordre du dessin, ce qui reste à la vague C), `W/travail/ecrans-vagues/vague-b-ecarts.md` "
  "et `W/travail/ecrans-vagues/questions.md` (décisions de la vague : Q2, Q6, Q35 à Q%d)." % DERNIERE_Q)
A("- `O/calculs-vague-b.json` : les cas de calcul (montants HT, TVA, TTC, plafond, commissions, place).")
A("- Les règles au commit %s, en lecture seule, par `git -C /home/user/piliqiediteur show %s:.claude/rules/<fichier>` (jamais "
  "l'arbre de travail du dépôt, qui a pu avancer). Lignes citées par les lots :" % (COMMIT, COMMIT))
for fic in sorted(cites):
    A('  - `%s` %s ;' % (fic, lignes_de(fic)))
A("  - les autres lignes que cite la `raison` de chaque entrée.")
A('- Chaque page de ton lot, avec sa capture claire 1280, et le modèle de chaque écran nouveau.')
A('')
A('## Interdits')
A('')
A('- Ne commite rien, ne pousse rien, ne publie rien.')
A("- N'écris jamais dans :")
A('  - `/home/user/piliqiediteur` (ni règles, ni `CLAUDE.md`, ni `.claude/`) ;')
A('  - `/tmp/claude-0/s/776445562285/scratchpad/plan-parties/` ;')
A('  - `/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/` (une intégration y tourne) ;')
A('  - `/tmp/claude-0/s/776445562285/scratchpad/notes/` et `/tmp/claude-0/s/776445562285/scratchpad/historique/` ;')
A('  - `maquette-et-cahier/cahier/`.')
A('- Ne modifie jamais :')
A("  - un fichier `depart-*`, `m01.js`, `piliqi-demo.html`, `maquette-et-cahier/maquette/`, les cahiers 6 et 7 ;")
A("  - une variante figée (champ `figees` d'une entrée, `exclus` d'un lot) ;")
A("  - une page hors de ton lot, ni une page des lots ou des portes de la vague A ;")
A("  - la porte, les fichiers de lot, `W/lots/WB-liens.json`, `O/calculs-vague-b.json` et les fichiers d'empreintes ;")
A("  - `donnees-fixes-des-images.md`, `TEXTES.md` et les LISEZMOI des modules (hors le `LISEZMOI-ECH-<lot>.md` de ton lot).")
A('- Ne lance aucune chaîne de la maquette cliquable.')
A("- N'efface jamais un fichier qui existait avant toi.")
A('- Python : toujours `python3 -I`. Une longue recherche passe par `/usr/bin/rg`, par `grep` avec `timeout`, ou par un script Python.')
A("- Aucune requête sur Internet. N'arrête que les programmes que tu lances.")
A("- N'affaiblis jamais une porte, un contrôle ni un essai : ni exception, ni seuil, ni liste blanche ajoutés pour passer.")
A("- Aucun prix inventé : chaque prix est celui des règles, chaque montant celui d'un cas de `O/calculs-vague-b.json`.")
A("- Ne pose aucune question. Un point qu'aucune consigne ne tranche : prends l'option la plus conforme aux règles et écris-la dans ton "
  "compte rendu, suivie de « (décision de Claude, option recommandée) ».")
A("- Aucune adresse e-mail réelle ni aucun identifiant de modèle d'IA dans ce que tu écris.")
A('')
A('## Les dix lots')
A('')
A("Il n'y a pas d'outil de dessin pour la vague B : chaque page se dessine à la main, entrée par entrée (questions.md Q49).")
A('')
A("| Lot | Objet | Entrées | Écrans nouveaux | Variantes figées | Se dessine après |")
A('|---|---|---|---|---|---|')
for k, d in lots.items():
    A('| %s | %s | %s | %d | %d | %s |' % (k, d['objet'], sortes(d), len(d['ecrans_nouveaux']), len(d['exclus']), d['apres_le_lot']))
A('')
A("Total : %d pages vivantes et %d index, %d variantes à corriger, %d variantes figées, %d écrans nouveaux, %d page à retirer (%s)."
  % (tot['page vivante'], tot['index'], tot['variante à corriger'], tot['exclus'], tot['ecrans'], len(retrait), ', '.join(lot_du_retrait)))
A('')
A('## Sortes de pages')
A('')
A("- **Page vivante.** C'est la copie de `images-module-1d`, sinon celle de `images-module-1c`, sinon l'original. Corrige ce fichier-là, "
  "au chemin exact de l'entrée.")
A("- **Variante à corriger.** C'est une autre copie de la même page, au même texte visible, qui a sa propre entrée. Elle se corrige "
  "comme la page vivante, avec les consignes de son entrée.")
A("- **Variante figée** (`figees` d'une entrée, `exclus` du lot). Son texte visible n'est pas celui de la page vivante : elle ne se "
  "touche jamais, même si elle dit encore une formule. La porte vérifie son empreinte.")
A("- **Index** (`sorte` = `index`) :")
A("  - corrige le sommaire et la galerie comme le dit l'entrée : légendes, attributs `alt`, textes ;")
A("  - ajoute la vignette de chaque écran nouveau que nomme l'entrée, comme les autres vignettes de l'index : lien vers la page, image "
  "claire 1280, image sombre 1280 si les autres en ont, légende et attribut `alt` (questions.md Q48) ; `html_doit_contenir` nomme "
  "chaque page et chaque image ;")
A("  - l'index du module 24 est dans WBe et montre les écrans nouveaux de WBa à WBd : WBe se dessine après eux ;")
A("  - un index n'a ni bande, ni ligne « Changé », ni images à capturer.")
A("- **Écran nouveau** (`ecrans_nouveaux`). Une page qui n'existe pas encore : voir « Écrans nouveaux ».")
for r in retrait:
    A("- **Page à retirer** (`pages_a_retirer` de %s) : `%s`. Le coordinateur la retire après le dessin (porte, section F) ; ne la "
      "touche pas et ne la retire pas toi-même. L'index du module 05 (WBi) ôte son lien et sa vignette en se dessinant (questions.md Q50)." % (
          ', '.join(lot_du_retrait), r['chemin']))
A('')
A("## Ordre de travail d'un lot")
A('')
A('1. Lis ces consignes, ton fichier de lot, chaque page de ton lot et le modèle de chaque écran nouveau.')
A("2. Lance la porte de ton lot : `cd /tmp/claude-0/s/776445562285/scratchpad/etude-w20 && flock verif/porte.lock python3 -I "
  "verif/porte-vague-b.py --lot <lot>`. Avant le dessin, A et B sont à 0 et toutes tes pages sont sous « Reste à dessiner ».")
A('3. Pour chaque page, dans l\'ordre du fichier de lot :')
A('   - fais sa copie « avant », juste avant ta première modification ;')
A("   - applique toutes les consignes de son entrée, et rien d'autre (voir « Ce qui change sur une page »).")
A('4. Dessine chaque écran nouveau (voir « Écrans nouveaux »).')
A('5. Captures, puis alertes.')
A('6. LISEZMOI et liste à commiter.')
A('7. Relance la porte de ton lot jusqu\'à ce que le lot soit fait (voir « Quand un lot est fait »).')
A('')
A('## Copie « avant »')
A('')
A("La porte compte une page comme dessinée seulement si sa copie « avant » existe, et la compare à cette copie.")
A('')
A("- Chemin de la copie : `PB/avant/<lot>/<chemin avec / remplacé par __>`, c'est-à-dire `W/` + `copies_avant` du lot + chemin.")
A('- Exemple : `W/travail/vague-b-dessin/avant/WBa/images-module-24__N24.1-abonnement-actif.html`.')
A("- Fais-la toi-même, octet pour octet, sans jamais écraser une copie déjà faite :")
A('')
A('```')
A('L=<lot> ; c=<chemin> ; d=/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/vague-b-dessin/avant/$L/$(echo "$c" | sed \'s#/#__#g\') ; '
  'mkdir -p "$(dirname "$d")" ; if [ ! -e "$d" ]; then cp -p "/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/$c" "$d"; fi')
A('```')
A('')
A("- Un écran nouveau n'a pas de copie « avant » : il compte comme dessiné dès que son fichier existe.")
A('')
A('## Ce qui change sur une page')
A('')
A("Une page se corrige avec toutes les consignes de son entrée, et rien d'autre ne change : ni date, ni état, ni nom, ni montant qui "
  "n'est pas dans `ce_qui_change`. Seules exceptions : les points que la porte exige et que cette page-ci rend nécessaires (marques de "
  "travail, citations mortes de la bande, alertes de capture), décrits plus bas.")
A('')
A("- **Texte.** Chaque texte de `doit_disparaitre` quitte le texte visible. Chaque texte de `doit_apparaitre` y entre, mot pour mot.")
A("- **HTML exigé.** Chaque texte de `html_doit_contenir` est dans le HTML de la page.")
A("- **Montants.** Chaque montant vient d'un cas de `O/calculs-vague-b.json` nommé dans `calcul`, ou d'un prix des règles : jamais "
  "d'un calcul à la main. `ce_qui_change` donne chaque montant à remplacer et son cas (« « 205,00 € » devient « 215,00 € » (cas "
  "ME-DEC) »). La porte refuse tout montant nouveau qui n'est ni d'un cas de l'entrée ni des règles (section A). %d entrées ont des "
  "cas." % tot['calcul'])
A("- **Consigne de la carte** (%d entrées). Suis `texte`, déjà corrigé aux règles (huit fonctions, plafond de 79 €, « Changer vos "
  "fonctions et vos options », « Place des documents déposés », « Paiement par lien » dans le forfait ; questions.md Q36) ; "
  "`ce_qui_change` la détaille. Ne reprends jamais le texte d'origine quand il diffère." % tot['carte'])
A("- **Le forfait et les fonctions.** Jamais une formule (Simple, Essentielle, Étendue, Complète), jamais « neuf fonctions » : le "
  "forfait et huit fonctions, chacune à son prix ; la ligne « Plafond de 79 € HT par mois » quand le plafond joue. « 3 comptes et 20 "
  "factures compris » devient « 1 compte en plus de celui du propriétaire » (questions.md Q45). « Changer votre formule » devient "
  "« Changer vos fonctions et vos options » pour le propriétaire ; l'administrateur lit « Seul le propriétaire change les fonctions "
  "et les options. ».")
A("- **Rien ne reste des formules** (questions.md Q52). Chaque texte de `doit_disparaitre` qui nomme une formule (« l'Étendue », "
  "« la Complète », « Formule de base Étendue », « la formule », « les formules », « Formule ou options », les cartes « Simple 13 € HT », "
  "« Essentielle 25 € HT », « Étendue 45 € HT », « Complète 79 € HT » et leurs « 2 comptes compris », « 3 comptes compris ») se récrit "
  "avec le forfait, les fonctions et les options, jamais laissé en blanc ni coupé au milieu d'une phrase. Une fenêtre ou une étape qui "
  "faisait choisir une formule fait choisir les fonctions : le forfait d'office, « Paiement par lien » nommé dedans avec sa bulle, puis "
  "les huit fonctions à cocher avec leurs prix. Les légendes des index se récrivent de même ; celles des pages du cabinet (vague C) "
  "perdent seulement le nom de la formule, en mots neutres (« les options du cabinet », « son abonnement »), sans rien annoncer de "
  "la page à venir ; les noms de fichiers ne changent pas. Un montant qui « disparaît, sans montant à sa place » laisse la place aux "
  "lignes du forfait et des fonctions de son cas, chacune à son prix HT (questions.md Q53). Restent, parce qu'ils ne sont pas de l'abonnement : « formule d'arrondi », « formule à prix "
  "unique », « formule de tableur », « formule de calcul », et le nombre de comptes d'un établissement ou d'une société. La porte "
  "refuse, sur une page dessinée, tout ancien nom de formule (C) et tout prix en euros entiers nouveau qui n'est ni des règles ni des "
  "cas de l'entrée (A).")
A("- **« Paiement par lien ».** Il est dans le forfait : sans case, sans prix, jamais vendu à la carte ni à 20 €. Là où il se nomme "
  "avec le forfait, sa bulle « i » le suit (`abonnements-formules.md` l. 26) : fenêtre « Changer vos fonctions et vos options », page "
  "« Abonnement » d'une entreprise, page « Intégrations » (`commission-paiement-en-ligne.md` l. 28 ; la page publique des abonnements, "
  "SP8, est en vague C). Elle dit mot pour mot : "
  "« Chaque paiement réussi par un lien : 0,22 € TTC pour PILIQI, en plus des frais de Stripe. » (questions.md Q38). Jamais le texte "
  "du relevé « 0,20 € HT par paiement », ni un ancien texte de la commission (0,20 € HT, 0,24 € retenus, trop retenu à rendre, "
  "remise d'une hausse du taux) : la porte les refuse. Pour SAS Logistique Rivage, au forfait propre à 0 € : « Aucune commission pour PILIQI : "
  "seuls les frais de Stripe s'appliquent. » (questions.md Q37).")
A("- **Commission ailleurs.** Aucune page d'un établissement ne montre la commission hors de la page « Paiement en ligne » : ni la "
  "fenêtre du lien, ni son e-mail, ni la fiche payée, ni le remboursement ou la contestation (`commission-paiement-en-ligne.md` l. 26 "
  "et l. 28).")
A("- **Textes de règle, mot pour mot.** Quand une entrée en demande un, il est exactement l'un de ceux-ci (la porte les relit à leur "
  "ligne de règle) :")
for i_, (t, fic, ligne, _) in enumerate(TEXTES_REGLE):
    A('  - « %s » (`%s` l. %d)%s' % (t, fic, ligne, '.' if i_ == len(TEXTES_REGLE) - 1 else ' ;'))
A("- **Place des documents déposés** : SARL Boulangerie des Quais à 819,2 Mo sur 1 Go (80 %) le 13/12/2027, puis un premier envoi "
  "refusé le 10/01/2028 (il reste 2,1 Mo, l'envoi pèse 4,2 Mo : C23, C23b, C27, EM-C2 et le bandeau de la page « Abonnement ») et "
  "« 1,2 Go utilisés sur 1 Go compris » le 20/01/2028 (W30-PLACE-PLEINE) ; chaque écran dit sa date (questions.md Q40, Q66). SAS "
  "Mobile Express « 1,4 Go utilisés · sans limite avec « Stockage » », EI Atelier Lemoine à 37 Mo, SAS Logistique Rivage « 3,1 Go "
  "utilisés sur 5 Go compris », place comprise de son forfait propre (questions.md Q67). Les alertes vont au propriétaire, avec "
  "« Ajouter « Stockage » », et à l'administrateur de tous les établissements sans bouton (`place-des-documents.md` l. 21).")
A("- **Place dans le panneau d'un établissement.** Aucun écran d'un établissement ne montre la place : ni chiffre, ni barre, ni "
  "alerte, ni le bouton « Ajouter « Stockage » » ; seulement le refus d'un envoi, sans chiffre (`place-des-documents.md` l. 18 et "
  "l. 22). « Il reste [x] Mo ; cet envoi pèse [y] Mo. » et le bouton ne vont que dans l'espace de la société (C23b). La porte refuse "
  "dans un panneau tout chiffre de la place, et sur un écran nouveau chaque texte de son `doit_manquer`.")
A("- **Factures de l'année** (SARL Hôtel des Tilleuls, payée à l'année) : les compteurs, les alertes et les factures au-delà se "
  "comptent sur l'année payée, jamais sur le mois : 240 factures, puis 305 après la hausse du 03/12/2027 (cas HT-FACTURES-ANNEE ; "
  "`abonnements-formules.md` l. 48 ; questions.md Q65). La porte refuse « Vos factures ce mois-ci » sur ses pages.")
A("- **Factures en plus.** Par dizaine, de 30 à 480 en plus des 20 comprises (de 50 à 500 par mois) ; au-delà de 500 par mois, sur "
  "devis (« Devis pour plus de 500 factures par mois ») ; jamais 490 ni 510 (`abonnements-formules.md` l. 33 et l. 34 ; questions.md "
  "Q72).")
A("- **« … moi-même ici » nulle part.** Aucune forme de « moi-même ici » ne reste dans le HTML de la page : texte, bande, attributs, "
  "commentaires, scripts, données.")
A("- **Pas de citation à l'écran.** Aucune citation de règle ni de question hors de la bande. Jamais le mot « magasin ». Chaque tableau "
  "tient à 1 280 px, sans défilement de côté.")
A('')
A('### Menu')
A('')
A("- La porte lit chaque menu principal de la page (`<nav … class=\"side…\">`, `id=\"side\"` ou `aria-label=\"Menu principal\"`) comme "
  "une liste : chaque entrée vaut le texte de son `<span class=\"nl\">`, chaque titre de groupe vaut `#` suivi du texte de son "
  "`<div class=\"ng\">`.")
A("- Chaque menu doit être exactement `menu_cible`, avec les mêmes entrées, les mêmes groupes et le même ordre. %d entrées changent "
  "leur menu ; les autres gardent le leur." % tot['menus'])
A("- « Caisse » ajouté juste après `#Ventes` reprend le balisage de l'entrée qui la suit dans le même menu (mêmes attributs, même code "
  "d'établissement, sans `on`), avec le libellé « Caisse », la cible `\"t\":\"caisse\"` et l'icône du panier de "
  "`images-module-1d/REF-8-menu-responsable-panneau-de-montreuil.html`.")
A("- Quand `who` commence par « Propriétaire », « Caisse » est la première entrée de « Ventes » dans chaque menu de la page. La porte "
  "le vérifie.")
A('')
A('### Liens vers la page retirée')
A('')
for r in retrait:
    A("- Aucune page de ton lot ne garde un `href` ou un `src` vers `%s` (ni `.html`, ni ses images `-clair-…`/`-sombre-….webp`)." % r['chemin'])
    A("- Documents qui la nomment :")
    for dn in r['documents_qui_la_nomment']:
        A("  - `%s` l. %s : %s." % (dn['document'], ', '.join(str(x) for x in dn['lignes']), dn['consigne']))
A("- Le bouton « Proposer depuis le stock bas » de N5.13 mène, dans la maquette cliquable, à `05:N5.13-proposer-depuis-le-stock-bas` "
  "(questions.md Q41) ; le coordinateur le relie après le dessin (section G). Tu n'y touches pas.")
A('')
A('### Marques de travail héritées')
A('')
A("- Aucune marque de travail ne reste à l'écran, hors de la bande :")
A("  - classes `ajout`, `ajout-col`, `ajout-ligne`, `correction`, `correction--ligne`, `correction--bloc`, `correction--suite` ;")
A("  - `data-etiquette` « Ajout », « Correction proposée », « Nouvel écran », « Nouveau », « Changé », « Retiré ».")
A("- Ôte la marque, garde l'élément (`W/consignes-w20.md` l. 47). L'attribut `class` s'ôte s'il reste vide. Un modificateur "
  "`ajout--…` ou `correction--…` qui ne faisait que la place du cadre s'ôte aussi, comme dans `W/consignes-w29.md` (« Marques de "
  "travail héritées »).")
A('- La porte les refuse (section E).')
A('')
A('## Écrans nouveaux')
A('')
A("- Chaque écran nouveau part de son `modele` : copie-le à son `chemin`, puis change-le pour montrer ce que dit l'écran, avec le compte "
  "de `compte` et les montants de ses cas (`calcul`). Rien n'y reste de l'abonnement par formules : la porte refuse un écran "
  "identique à son modèle et tout ancien nom de formule (Simple, Essentielle, Étendue, Complète, « votre formule », « formule "
  "propre ») (questions.md Q51). Un modèle qu'un autre lot corrige se copie une fois ce lot dessiné (champ `apres_le_lot`).")
A("- L'écran montre l'état `rempli`. Les états `vide` et `refus`, quand ils ne sont ni « sans objet » ni un autre écran nouveau, "
  "s'écrivent chacun en une ligne `<li><b>Ajout</b> · …</li>` de sa bande (questions.md Q49).")
A("- Chaque texte de `doit_apparaitre` est à l'écran, mot pour mot ; aucun texte de `doit_manquer` n'y est.")
A("- **Modèle d'une autre société.** Quand le modèle est la page d'une autre société (Mobile Express, Montreuil), il ne donne que la "
  "mise en page : société, établissement, compte, fournisseur et dates sont ceux de `compte` et des `etats` (questions.md Q70).")
A("- **Bande.** Vide la liste de la bande du modèle et écris d'abord `<li><b class=\"marque marque--nouveau\">Nouvel écran</b> · "
  "<nom> : <ce qu'il montre, en une phrase> (<règle de `regle`>).</li>`, puis une ligne `Ajout` par élément qui vient d'une règle, "
  "avec sa citation (`W/consignes-w20.md` l. 48). La porte veut la première ligne « Nouvel écran » et une citation de la règle de "
  "l'écran.")
A("- Un écran nouveau vu par le propriétaire a « Caisse » en tête de « Ventes » dans chaque menu.")
A("- Les écrans nouveaux d'un dossier de module prennent leur vignette dans l'index de ce module (voir « Index ») ; ceux de "
  "`images-module-1d`, qui n'a pas d'index, se nomment seulement dans le `LISEZMOI-ECH-<lot>.md`.")
A("- Le lien qui ouvre chaque écran est dans `W/lots/WB-liens.json` ou, à défaut, dans `lien_maquette_cliquable` : le coordinateur "
  "l'écrit dans la maquette cliquable après le dessin. Tu n'y touches pas.")
A('')
A('## Bande `<aside class="annotation">`')
A('')
A("- **Nouvelle ligne « Changé ».** Chaque page corrigée, hors index, ajoute à la fin de la liste de sa bande une ligne "
  "`<li><b>Changé</b> · …</li>` nouvelle.")
A("  - Prends la ou les lignes de `ligne_changee_proposee` de l'entrée, telles quelles. Toutes citent une règle de la `raison`.")
A("  - La ligne ne nomme jamais un ancien texte : ni une formule, ni « neuf fonctions », ni « … moi-même ici ».")
A("  - Elle ne recopie jamais une ligne ni une citation déjà dans la bande.")
A("  - La porte veut plus de lignes « Changé » que dans la copie « avant », et une citation d'une règle de la `raison`.")
A("- **Lignes à ôter ou à récrire** (`bande_doit_disparaitre`), chacune exactement comme le dit sa `consigne` :")
A("  - %d entrées ôtent la ligne entière « Retiré · « Caisse » … » : le propriétaire a « Caisse » (`comptes-et-equipe.md` l. 33) ;"
  % tot['retire_caisse'])
A("  - une ligne qui nomme une formule se récrit sans elle, avec la règle de la `raison`.")
A("- **Lignes à faire apparaître** (`bande_doit_apparaitre`) : elles sont dans la bande après ta correction.")
A("- **Lignes à garder.** Toutes les autres lignes de la bande restent telles quelles. Seule exception : les citations mortes "
  "ci-dessous.")
if tot['bande_a_creer']:
    A("- **Bande à créer** (`bande_a_creer`, %d entrées) : recopie, juste avant `</style>`, les règles `.annotation…` de "
      "`images-module-2/N2-fenetre-changer-d-application-expert-comptable.html`, puis place la bande juste après `<body…>`, avec son "
      "titre « Annotation de maquette · ne se code pas », et mets-y la ligne « Changé » proposée." % tot['bande_a_creer'])
else:
    A("- **Bande à créer** : aucune page corrigée de la vague B n'est sans bande. Un écran nouveau garde la bande de son modèle, "
      "vidée et récrite (voir « Écrans nouveaux »).")
A("- **Citations mortes.** La porte refuse, dans la bande d'une page corrigée, une citation vers une ligne vide ou au-delà de la fin "
  "d'un fichier de règles, ou vers un fichier qui n'est pas une règle au commit %s (section C), lue dans le texte de la bande, balises "
  "`<code>` ôtées, nombres nus compris (« comptabilite.md l. 103, 90 »). Chaque citation morte d'une bande est dans "
  "`bande_doit_disparaitre` de son entrée (%d textes cités dans %d entrées), avec sa consigne, et la citation juste est dans "
  "`bande_doit_apparaitre`, sauf quand une autre ligne de la bande la cite déjà : remplace, dans la même ligne, seulement le texte cité par la citation juste, sans changer le reste de la "
  "ligne (questions.md Q42 et Q60). Les autres citations, vivantes au commit %s, restent telles quelles."
  % (COMMIT, tot['citation_35'], len(tot.get('entrees_mortes', ())), COMMIT))
A("- Aucune citation de règle ni de question hors de la bande. Jamais « magasin ».")
A('')
A('## Captures')
A('')
A("- Avant chaque série de captures : `df -h /`. S'il reste moins de 2 Go, arrête-toi et dis-le dans ton compte rendu.")
A("- Captures depuis EC, avec un délai de 600 000 ms par appel. Chaque appel prend un seul dossier et 12 noms au plus :")
A('')
A('  `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-<lot> <dossier> <noms sans .html…>`')
A('')
A("  Chaque appel fait les quatre images de chaque page (clair et sombre, 1 280 et 390 px), en WebP, dans le dossier de la page : "
  "`<nom>-clair-1280.webp`, `-clair-390.webp`, `-sombre-1280.webp`, `-sombre-390.webp`. Les commandes exactes de chaque lot sont en "
  "fin de fichier, écrans nouveaux compris. Les index ne se capturent pas.")
A("- La porte veut quatre images par page et par écran nouveau, plus récentes que la page. Une page modifiée après sa capture se "
  "recapture.")
A("- **Langue.** Elle est déjà réglée par l'outil de capture (`--lang=fr-FR`, `LANG=fr_FR.UTF-8`, fuseau `Europe/Paris`). Ne change "
  "rien. Une date ou un champ en anglais sur une capture est un défaut de la page.")
A("- **Rapport.** `/tmp/claude-0/s/776445562285/scratchpad/dessin-1d/ECH-<lot>/rapport-cumule.json` ne doit garder, pour tes pages, "
  "aucune alerte :")
A("  - « contraste » : se corrige dans le `<style>` de la page (`W/consignes-w20.md` l. 67) ;")
A("  - « page trop haute » : `W/consignes-w20.md` l. 51 ;")
A("  - à 1 280 px, « défilement de côté » ou « élément hors de l'écran » : un tableau tient à 1 280 px sans défilement de côté ;")
A("  - « texte coupé » : la porte ne le lit pas ; lis-le toi-même dans le rapport.")
A("- Une page recapturée remplace ses alertes dans le rapport cumulé. Deux pages du même nom dans deux dossiers du lot n'y gardent que "
  "la dernière capture : lis le journal de chaque appel.")
A("- **Alerte que la page avait déjà avant toi** : capture aussi sa copie « avant », dans un dossier à toi, jamais dans EC. Contraste, "
  "page trop haute, défilement de côté et élément hors de l'écran se corrigent quand même, dans le `<style>` de la page. Un « texte "
  "coupé ? » que la copie « avant » a déjà, sur le même élément, se nomme dans ton compte rendu (décision de Claude, option "
  "recommandée).")
A("- Regarde au moins la capture 1 280 clair de chaque sorte d'écran de ton lot (outil Read sur le `.webp`) et corrige ce qui est "
  "cassé.")
A('')
A('## LISEZMOI et liste à commiter')
A('')
A("- **LISEZMOI** : `EC/images-module-1d/LISEZMOI-ECH-<lot>.md`.")
A("  - Un court texte, puis un tableau dont l'en-tête est exactement `| Id | Dossier | Page | Titre | Compte | Sorte | Ce qui se montre "
  "| Règles |`.")
A("  - Une ligne par page corrigée, index compris, avec l'id de son entrée, et une ligne par écran nouveau, avec son id (sorte "
  "« écran nouveau »).")
A("- **Liste à commiter** : `PB/<lot>-a-commiter.txt`, un chemin par ligne, relatif au dépôt de la maquette "
  "(`maquette-et-cahier/en-cours/…`) :")
A('  - chaque page corrigée et chaque écran nouveau ;')
A('  - leurs quatre images (pas pour un index) ;')
A('  - le LISEZMOI.')
A("  Rien d'autre : ni copie « avant », ni rapport, ni fichier de travail.")
A('')
A('## Ce que tu ne fais pas')
A('')
A("- **Retrait.** Tu ne retires aucune page (section F). Le coordinateur déplace la page retirée et ses images dans "
  "`/tmp/claude-0/s/776445562285/scratchpad/retires/vague-b/` après le dessin, puis marque « (retirée en vague B) » la ligne 18 de "
  "`EC/images-module-1d/LISEZMOI-ECH-W2.md` (section D).")
A("- **Maquette cliquable.** Tu ne la touches pas et ne lances aucune de ses chaînes (section G) : le coordinateur relie après le "
  "dessin, avec `W/lots/WB-liens.json`.")
A("- **Vague C.** Tu ne touches à aucune page de l'espace du cabinet ni vue par l'expert-comptable déclaré, même si elle porte une "
  "formule ou un ancien prix : elle se dessine en vague C (questions.md Q44 ; liste dans `vague-b-ecarts.md`).")
A("- **Hors de ton lot.** Tu ne touches ni les lots de la vague A ni leurs pages, ni `m01.js`, ni `donnees-fixes-des-images.md`.")
A('')
A('## Quand un lot est fait')
A('')
A('`cd /tmp/claude-0/s/776445562285/scratchpad/etude-w20 && flock verif/porte.lock python3 -I verif/porte-vague-b.py --lot <lot>`')
A('')
A("- L'option `--lot` ne fait que filtrer l'affichage : la porte contrôle toujours tout. Le fichier de sortie "
  "`W/travail/ecrans-vagues/o-porte-vague-b.txt` reste complet.")
A('- Le lot est fait quand :')
A('  - aucune ligne du lot ne reste en A, B, C, D et E ;')
A("  - aucune entrée ni aucun écran nouveau du lot ne reste sous « Reste à dessiner ».")
A("- Le code de sortie reste 1 à cause des sections F (page à retirer) et G (liens à relier), qui sont le travail du coordinateur après "
  "le dessin.")
A('- Un lot inconnu donne le code 2.')
A('')
A('## Ton compte rendu')
A('')
A('Court, en français :')
A('- le résultat de la porte pour ton lot ;')
A('- les pages corrigées et les écrans nouveaux dessinés ;')
A('- les alertes que la page avait déjà, nommées ;')
A('- les décisions prises, suivies de « (décision de Claude, option recommandée) » ;')
A("- ce que tu n'as pas pu faire, et pourquoi.")
A('')
A('## Captures de chaque lot (commandes exactes)')
A('')
nb_captures = 0
for k, d in lots.items():
    cmds, doubles, n_ = captures(k, d)
    nb_captures += n_
    A('- **%s** (%d pages et écrans)' % (k, n_))
    for c in cmds:
        A('  - `%s`' % c)
    if doubles:
        A("  - Même nom dans deux dossiers (le rapport cumulé ne garde que la dernière capture de ce nom ; lis le journal de chaque "
          "appel) : %s." % ', '.join('`%s`' % x for x in doubles))
A('')
A('Total : %d pages et écrans à capturer.' % nb_captures)

open(W + 'consignes-vague-b.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('consignes-vague-b.md : %d lignes, %d pages et écrans à capturer, règles citées : %s' % (
    len(L), nb_captures, ', '.join('%s (%d)' % (f, len(v)) for f, v in sorted(cites.items()))))

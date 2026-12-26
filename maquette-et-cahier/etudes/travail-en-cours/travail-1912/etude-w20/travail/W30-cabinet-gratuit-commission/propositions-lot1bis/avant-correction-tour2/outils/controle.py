"""Contrôle des propositions de règles du lot W30 (lot 1 bis : commission de 0,22 € TTC partout).

Copie adaptée de propositions-lot1/outils/controle.py, laissé tel quel. Changements :
  - les questions se lisent dans questions-lot1bis.md (à côté de ce dossier) et dans propositions-lot1/questions-lot1.md ;
  - un numéro de question peut porter « bis » (QW30-6 bis, QW30-7 bis) ;
  - contrôles en plus de l'état final (restes de l'ancienne commission) : « 0,20 € HT » hors les factures en plus,
    « 0,24 € », « 0,217 », « 0,22 € » hors commission-paiement-en-ligne.md, « trop retenu », « somme rendue »,
    « prix HT figé », « [prix HT] », « somme retenue par territoire », « Arrondi et trop retenu », « Tables du trop retenu »,
    « vous seront rendus », « quatre tables », passages expirés à un nouveau taux, QW30-1, QW30-3 et QW30-5 ;
  - chaque fichier sous 40 000 caractères et même nombre de lignes avant et après (aucune ligne insérée ni enlevée au milieu).

Usage : python3 -I controle.py [--partiel] [--depot CHEMIN] propositions1.json [propositions2.json ...]
  « - » à la place d'un fichier lit le JSON sur l'entrée standard (essais construits sans fichier).

  --partiel : contrôle d'un seul groupe (G1 ou G2). Ce qui reste de « Paiement par lien » comme fonction,
  « neuf fonctions », la ligne du tableau d'un nouveau fichier ou la phrase « au début de chaque lot »,
  dans un fichier qu'aucune entrée donnée ne touche, s'affiche « reste, autre groupe » sans compter
  comme erreur ; dans un fichier que les entrées touchent, cela reste une erreur. Sans --partiel
  (contrôle final, tous les groupes ensemble), tout compte.

Chaque fichier JSON est une liste d'entrées (une liste vide est permise) :
  {"fichier": ".claude/rules/x.md" ou "CLAUDE.md", "ligne": n ou "fin" ou "nouveau",
   "avant": ligne actuelle mot pour mot ("" pour "fin" et "nouveau"),
   "apres": ligne complète (pour "nouveau" : tout le contenu du fichier),
   "raison": "...", "questions": ["QW30-n", ...]}

Contrôles de chaque entrée :
  - « avant » est la ligne actuelle du dépôt à son numéro ; « fin » et « nouveau » ont un « avant » vide ;
  - une seule entrée par (fichier, numéro) et un seul « nouveau » par fichier ; plusieurs « fin » sont permises,
    ajoutées dans l'ordre des arguments puis des entrées ;
  - aucun saut de ligne dans « apres », sauf pour « nouveau » et sauf l'ajout d'une ligne du tableau de CLAUDE.md :
    « avant » est une ligne du tableau et chaque ligne de « apres » en est une aussi ;
  - le retrait et la puce (ou le niveau de titre, ou la barre du tableau) de la ligne sont gardés ;
  - une ligne ne se vide pas et une ligne vide ne se remplit pas (aucune ligne ajoutée ni retirée au milieu) ;
  - « raison » est remplie ; « questions » ne cite que des QW30-n ;
  - chaque QW30-n cité dans « apres » ou dans « questions » a sa question dans questions-lot1.md,
    avec une option a) marquée « recommandée » ;
  - aucune adresse e-mail ni identifiant de modèle d'IA dans « apres » ou « raison » ;
  - un fichier « nouveau » n'existe pas encore, est dans .claude/rules/ et commence par une clé « paths » qui liste au moins un chemin ;
  - « apres » n'est pas identique à « avant » ;
  - le texte ajouté (dans « apres », absent de « avant ») ne porte ni date de décision (jour/mois sans année, « décision de l'éditeur du … »),
    ni citation de l'éditeur (six mots de suite tirés de ses mots notés « mot pour mot » dans les fichiers d'étude), ni code de l'étude
    (P1 à P8, Q1 à Q13, K1 à K8, PO1 à PO99), ni « déplacé » (une règle se remplace, jamais ne se déplace) ;
  - une entrée dont la « raison » cite une décision P1 à P8 de l'éditeur et qui ajoute une marque « décision de Claude » ajoute aussi
    « décision de l'éditeur » : la marque de Claude ne couvre que sa partie (limite : le contrôle se fie à la raison) ;
  - aucune entrée "fin" dans lois-a-relire.md (ses nouvelles entrées vont dans lois-a-relire-suite.md) ;
  - aucune ligne du tableau en "fin" de CLAUDE.md (une ligne du tableau s'ajoute dans le tableau, avec la ligne qu'elle suit) ;
  - chaque QW30-n cité dans « raison » existe aussi dans questions-lot1.md.
Contrôles de l'état final, toutes les entrées de tous les fichiers appliquées :
  - chaque fichier de .claude/rules/ et CLAUDE.md fait moins de 40 000 caractères (len() du texte) ;
  - plus aucune mention de « Paiement par lien » comme fonction de la carte (à 20 €, « fonction », « avec » ou « sans ») ;
  - « Paiement par lien » à 20 € ou à vingt euros, sous toutes leurs formes ;
  - « neuf fonctions » absent de CLAUDE.md, de .claude/rules/ et de la feuille de route ;
  - plus aucun reste de l'abonnement à part du cabinet : « page dédiée », « abonnement à part », « abonnement est à part »,
    « ne fixe pas sa place comprise » ;
  - aucune entrée de lois-a-relire.md perdue (chaque identifiant **…** en tête de ligne reste) ;
  - chaque nouveau fichier de règles a sa ligne dans le tableau de CLAUDE.md, dans le tableau lui-même (lignes qui suivent son en-tête) ;
  - si lois-a-relire-suite.md existe, la phrase « au début de chaque lot » de CLAUDE.md le nomme.
Les restes (Paiement par lien, neuf fonctions, abonnement à part, ligne du tableau, phrase « au début de chaque lot ») passent par
« reste » : avec --partiel, dans un fichier qu'aucune entrée ne touche, ils ne comptent pas comme erreur.
Ces contrôles de l'état final portent sur tout le dépôt : lancés sans --partiel sur une seule partie des
propositions, ils listent aussi ce que l'autre partie doit encore changer.
Affiche « AUCUNE ERREUR » ou la liste des erreurs ; code de sortie 0 ou 1.
"""

import json
import os
import re
import sys

DEPOT_DEFAUT = '/home/user/piliqiediteur'
ICI = os.path.dirname(os.path.abspath(__file__))
ETUDE = os.path.dirname(os.path.dirname(ICI))
QUESTIONS_TOUTES = [os.path.join(os.path.dirname(ICI), 'questions-lot1bis.md'),
                    os.path.join(ETUDE, 'propositions-lot1', 'questions-lot1.md')]
QUESTIONS = QUESTIONS_TOUTES[0]
MOTS_EDITEUR = [
    os.path.join(ETUDE, 'decisions-de-claude.md'),
    os.path.join(os.path.dirname(ETUDE), 'W28-abonnement', 'decision-editeur-23-12-gratuit-et-commission.md'),
]
LIMITE = 40000
TAILLE_CITATION = 6

RE_FICHIER = re.compile(r'^(CLAUDE\.md|\.claude/(rules/)?[a-z0-9][a-z0-9-]*\.md)$')
RE_PREFIXE = re.compile(r'^([ \t]*)([-*+][ \t]+|\d+[.)][ \t]+|#{1,6}[ \t]+|\|)?')
RE_QUESTION = re.compile(r'QW30-\d+(?: bis)?')
RE_EMAIL = re.compile(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(\.[A-Za-z0-9-]+)+')
RE_MODELES = [
    re.compile(r'\bclaude[-_. ]?(?:v?\d|opus|sonnet|haiku|instant|fable|mythos)', re.IGNORECASE),
    re.compile(r'\b(?:opus|sonnet|haiku|fable|mythos)[-_. ]?v?\d', re.IGNORECASE),
    re.compile(r'\banthropic[./:][a-z]', re.IGNORECASE),
    re.compile(r'\bgpt[-_. ]?(?:\d|o\b|4o)', re.IGNORECASE),
    re.compile(r'\bo[134][-_](?:mini|preview|pro)\b', re.IGNORECASE),
    re.compile(r'\bgemini[-_. ]?(?:\d|pro\b|flash|ultra|nano)', re.IGNORECASE),
    re.compile(r'\b(?:llama|mistral|mixtral|qwen|deepseek|codestral|grok|phi)[-_. ]?v?\d', re.IGNORECASE),
]
RE_DATE_DECISION = [
    re.compile(r'(?<![\d/,.])\d{1,2}/\d{1,2}(?![\d/,.])'),
    re.compile(r"\b(?:décision|réponse|précision|message|accord)s? (?:de l'éditeur|de Claude) (?:du|le|en date du)\s+\d", re.IGNORECASE),
]
RE_CODE_ETUDE = re.compile(r'(?<![\w.])(?:P[1-8]|Q(?:1[0-3]|[1-9])|K[1-8]|PO\d{1,2})(?![\w.])')
RE_DEPLACE = re.compile(r'\bdéplacée?s?\b|\((?:supprimée?|retirée?)\)', re.IGNORECASE)
RE_P_EDITEUR = re.compile(r'(?<![\w.])P[1-8](?![\w.])')
RE_ID_LOI = re.compile(r'^- \*\*([A-Z0-9][\w.-]*)\*\*')
RESTES_COMMISSION = [
    (re.compile(r'0,20\s*€\s*HT'), '« 0,20 € HT »', lambda rel, l: 'factures en plus' in l),
    (re.compile(r'0,24\s*€'), '« 0,24 € »', None),
    (re.compile(r'0,217'), '« 0,217 »', None),
    (re.compile(r'0,22\s*€'), '« 0,22 € » hors commission-paiement-en-ligne.md', lambda rel, l: rel.endswith('commission-paiement-en-ligne.md')),
    (re.compile(r'trop[ _]retenu', re.IGNORECASE), '« trop retenu »', None),
    (re.compile(r'somme rendue|sommes rendues|part rendue'), '« somme rendue »', None),
    (re.compile(r'prix HT figé|\[prix HT\]'), '« prix HT figé » ou « [prix HT] »', None),
    (re.compile(r'somme retenue par territoire'), '« somme retenue par territoire »', None),
    (re.compile(r'Arrondi et trop retenu|Tables du trop retenu'), 'ancien titre de la commission', None),
    (re.compile(r'vous seront rendus'), '« vous seront rendus »', None),
    (re.compile(r'quatre tables'), '« quatre tables »', None),
    (re.compile(r"nouveau prix(?: de la commission)? ou (?:à |d')?(?:un )?nouveau taux"), 'passages expirés à un nouveau taux', None),
    (re.compile(r'QW30-[135](?![\d ])|QW30-[135]$'), 'QW30-1, QW30-3 ou QW30-5 (tranchée ou sans objet)', None),
    (re.compile(r"commission[^.;]{0,80}\bprix HT\b|\bprix HT\b[^.;]{0,40}commission"), '« prix HT » de la commission', None),
]
RESTES_CABINET = [
    (re.compile(r'page dédiée'), '« page dédiée »'),
    (re.compile(r'abonnement (?:est )?à part'), '« abonnement à part »'),
    (re.compile(r'ne fixe pas sa place comprise'), '« ne fixe pas sa place comprise »'),
]
CARTE = [
    (re.compile(r'«\s*Paiement par lien\s*»[\s,:(à]*20\s*€'), '« Paiement par lien » à 20 €'),
    (re.compile(r'[Ff]onction\s+«\s*Paiement par lien\s*»'), 'la fonction « Paiement par lien »'),
    (re.compile(r'\b(?:[Ss]ans|[Aa]vec)\s+«\s*Paiement par lien\s*»'), '« avec » ou « sans » « Paiement par lien »'),
    (re.compile(r'«\s*Paiement par lien\s*»\s+ajoute'), '« Paiement par lien » qui « ajoute » une fonction'),
    (re.compile(r'«\s*Paiement par lien\s*»[^.;]{0,30}?(?:(?<![\d,])20\s*(?:€|euros?\b)|\bvingt\s+euros?\b)', re.IGNORECASE),
     '« Paiement par lien » à 20 € ou à vingt euros'),
]


def lire_texte(chemin):
    with open(chemin, encoding='utf-8') as fh:
        texte = fh.read()
    fin_nl = texte.endswith('\n')
    lignes = texte.split('\n')
    if fin_nl:
        lignes = lignes[:-1]
    return lignes, fin_nl


def prefixe(s):
    m = RE_PREFIXE.match(s)
    return (m.group(1), (m.group(2) or '').strip())


def est_ligne_tableau(s):
    t = s.strip()
    return len(t) >= 2 and t.startswith('|') and t.endswith('|')


def mots(texte):
    t = texte.lower().replace('\u2019', "'").replace('\u00a0', ' ')
    return re.findall(r"[a-z0-9àâäçéèêëîïôöùûüÿœæ]+", t)


def bardeaux(texte, n=TAILLE_CITATION):
    m = mots(texte)
    return {' '.join(m[i:i + n]) for i in range(len(m) - n + 1)}


def lire_mots_editeur():
    """Mots de l'éditeur notés « mot pour mot » : la fin d'une ligne qui dit « mot pour mot », et les lignes entre guillemets
    d'une section dont le titre dit « mot pour mot »."""
    citations = []
    manquants = []
    for chemin in MOTS_EDITEUR:
        if not os.path.isfile(chemin):
            manquants.append(chemin)
            continue
        with open(chemin, encoding='utf-8') as fh:
            section = False
            for ligne in fh.read().split('\n'):
                if re.match(r'^#{1,6}\s', ligne):
                    section = 'mot pour mot' in ligne
                    continue
                if 'mot pour mot' in ligne:
                    fin = ligne.split('mot pour mot', 1)[1]
                    citations += re.findall(r'«([^»]*)»', fin)
                elif section and ligne.lstrip().startswith('«'):
                    citations += re.findall(r'«([^»]*)»', ligne)
    tous = set()
    for c in citations:
        tous |= bardeaux(c)
    return tous, manquants


def ajoute(motif, apres, avant):
    """Ce que le motif trouve dans « apres » sans le trouver dans « avant »."""
    deja = set(m.group(0) for m in motif.finditer(avant))
    return [m.group(0) for m in motif.finditer(apres) if m.group(0) not in deja]


def bloc_tableau(lignes):
    """Lignes du tableau des fichiers de règles de CLAUDE.md : l'en-tête et les lignes de tableau qui le suivent sans coupure."""
    for i, l in enumerate(lignes):
        if re.match(r'^\|\s*Le lire avant tout travail sur', l):
            bloc = []
            for x in lignes[i:]:
                if not est_ligne_tableau(x):
                    break
                bloc.append(x)
            return bloc
    return []


def paths_non_vide(contenu):
    lignes = contenu.split('\n')
    if not lignes or lignes[0] != '---':
        return False
    try:
        fin = lignes.index('---', 1)
    except ValueError:
        return False
    tete = lignes[1:fin]
    for i, l in enumerate(tete):
        if re.match(r'^paths:\s*$', l):
            return any(re.match(r'^[ \t]+-[ \t]+\S', x) for x in tete[i + 1:i + 2])
    return False


def lire_questions():
    if not any(os.path.isfile(x) for x in QUESTIONS_TOUTES):
        return None
    texte = ''
    for chemin in QUESTIONS_TOUTES:
        if os.path.isfile(chemin):
            with open(chemin, encoding='utf-8') as fh:
                texte += fh.read() + '\n# fin du fichier\n'
    sections = {}
    courant = None
    for ligne in texte.split('\n'):
        m = re.match(r'^#{2,4}\s+(QW30-\d+(?: bis)?)(?![\w-])', ligne)
        if m:
            courant = m.group(1)
            sections[courant] = []
            continue
        if re.match(r'^#{1,4}\s', ligne):
            courant = None
        if courant:
            sections[courant].append(ligne)
    return {k: '\n'.join(v) for k, v in sections.items()}


def option_a_recommandee(corps):
    for ligne in corps.split('\n'):
        if re.search(r'\ba\)', ligne) and 'recommandée' in ligne:
            return True
    return False


def charger(chemin_json, erreurs):
    try:
        if chemin_json == '-':
            donnees = json.load(sys.stdin)
        else:
            with open(chemin_json, encoding='utf-8') as fh:
                donnees = json.load(fh)
    except (OSError, ValueError) as exc:
        erreurs.append(f'{chemin_json} : JSON illisible ({exc})')
        return []
    if isinstance(donnees, dict):
        for cle in ('entrees', 'propositions'):
            if isinstance(donnees.get(cle), list):
                donnees = donnees[cle]
                break
    if not isinstance(donnees, list):
        erreurs.append(f'{chemin_json} : il faut une liste d\'entrées')
        return []
    return donnees


def main(argv):
    depot = DEPOT_DEFAUT
    partiel = False
    args = list(argv)
    usage = 'Usage : python3 -I controle.py [--partiel] [--depot CHEMIN] propositions.json ...'
    while args and args[0].startswith('--'):
        if args[0] == '--partiel':
            partiel = True
            args = args[1:]
        elif args[0] == '--depot' and len(args) >= 2:
            depot = args[1]
            args = args[2:]
        else:
            print(usage)
            return 2
    if not args:
        print(usage)
        return 2

    erreurs = []
    autre_groupe = []
    questions = lire_questions()
    citations_editeur, manquants = lire_mots_editeur()
    for chemin in manquants:
        erreurs.append(f'mots de l\'éditeur introuvables ({chemin}) : contrôle des citations impossible')
    cache = {}

    def fichier_actuel(rel):
        if rel not in cache:
            chemin = os.path.join(depot, rel)
            cache[rel] = lire_texte(chemin) if os.path.isfile(chemin) else None
        return cache[rel]

    vus = {}
    nouveaux = {}
    remplacements = {}
    fins = {}
    cites = set()

    for chemin_json in args:
        nom = os.path.basename(chemin_json)
        for idx, e in enumerate(charger(chemin_json, erreurs), 1):
            ou = f'{nom} #{idx}'
            if not isinstance(e, dict):
                erreurs.append(f'{ou} : l\'entrée n\'est pas un objet')
                continue
            manque = [k for k in ('fichier', 'ligne', 'avant', 'apres', 'raison') if k not in e]
            if manque:
                erreurs.append(f'{ou} : clés manquantes {", ".join(manque)}')
                continue
            f, n, avant, apres, raison = e['fichier'], e['ligne'], e['avant'], e['apres'], e['raison']
            qs = e.get('questions', [])
            ou = f'{nom} #{idx} ({f}:{n})'
            if not all(isinstance(x, str) for x in (f, avant, apres, raison)):
                erreurs.append(f'{ou} : fichier, avant, apres et raison sont des textes')
                continue
            if not RE_FICHIER.match(f) or '..' in f:
                erreurs.append(f'{ou} : fichier hors de CLAUDE.md et de .claude/')
                continue
            if not raison.strip():
                erreurs.append(f'{ou} : raison vide')
            if not isinstance(qs, list) or not all(isinstance(q, str) and re.fullmatch(r'QW30-\d+(?: bis)?', q) for q in qs):
                erreurs.append(f'{ou} : « questions » doit être une liste de QW30-n')
                qs = []
            for champ, val in (('apres', apres), ('raison', raison)):
                if RE_EMAIL.search(val):
                    erreurs.append(f'{ou} : adresse e-mail dans « {champ} »')
                if any(m.search(val) for m in RE_MODELES):
                    erreurs.append(f'{ou} : identifiant de modèle d\'IA dans « {champ} »')
            for q in set(RE_QUESTION.findall(apres)) | set(RE_QUESTION.findall(raison)) | set(qs):
                cites.add((q, ou))
            if apres == avant:
                erreurs.append(f'{ou} : « apres » identique à « avant » (rien ne change)')
            for motif in RE_DATE_DECISION:
                for trouve in ajoute(motif, apres, avant):
                    erreurs.append(f'{ou} : date de décision dans le texte ajouté (« {trouve} ») : aucun fichier ne garde d\'historique')
            for trouve in ajoute(RE_CODE_ETUDE, apres, avant):
                erreurs.append(f'{ou} : code de l\'étude dans le texte ajouté (« {trouve} ») : une règle dit la décision, pas son code d\'étude')
            for trouve in ajoute(RE_DEPLACE, apres, avant):
                erreurs.append(f'{ou} : « {trouve} » dans le texte ajouté : une règle se remplace sur place, jamais ne se déplace ni ne se perd')
            cites_editeur = sorted((bardeaux(apres) - bardeaux(avant)) & citations_editeur)
            if cites_editeur:
                erreurs.append(f'{ou} : citation de l\'éditeur dans le texte ajouté (« {cites_editeur[0]} ») : la règle dit la décision, sans ses mots')
            if RE_P_EDITEUR.search(raison):
                claude_ajoute = apres.count('décision de Claude') - avant.count('décision de Claude')
                editeur_ajoute = apres.count("décision de l'éditeur") - avant.count("décision de l'éditeur")
                if claude_ajoute > 0 and editeur_ajoute <= 0:
                    erreurs.append(f'{ou} : la raison cite une décision de l\'éditeur (P1 à P8) et le texte ajoute une marque « décision de Claude » sans « décision de l\'éditeur »')

            if isinstance(n, bool) or not (isinstance(n, int) or n in ('fin', 'nouveau')):
                erreurs.append(f'{ou} : « ligne » doit être un numéro, "fin" ou "nouveau"')
                continue

            if n == 'nouveau':
                if avant != '':
                    erreurs.append(f'{ou} : « avant » doit être vide pour "nouveau"')
                if f in nouveaux:
                    erreurs.append(f'{ou} : deux entrées "nouveau" pour ce fichier ({nouveaux[f][0]})')
                    continue
                if fichier_actuel(f) is not None:
                    erreurs.append(f'{ou} : "nouveau" pour un fichier qui existe déjà')
                    continue
                if not f.startswith('.claude/rules/'):
                    erreurs.append(f'{ou} : un nouveau fichier de règles va dans .claude/rules/')
                if not apres.strip():
                    erreurs.append(f'{ou} : contenu du nouveau fichier vide')
                elif not re.match(r'^---\n(?:.*\n)*?paths:\s*\n(?:.*\n)*?---\n', apres):
                    erreurs.append(f'{ou} : le nouveau fichier doit commencer par un en-tête --- avec une clé « paths »')
                elif not paths_non_vide(apres):
                    erreurs.append(f'{ou} : la clé « paths » du nouveau fichier ne liste aucun chemin')
                if '\r' in apres:
                    erreurs.append(f'{ou} : retour chariot dans le contenu')
                nouveaux[f] = (ou, apres)
                continue

            multi = '\n' in apres or '\r' in apres
            if n == 'fin':
                if avant != '':
                    erreurs.append(f'{ou} : « avant » doit être vide pour "fin"')
                if multi:
                    erreurs.append(f'{ou} : saut de ligne dans « apres » (une entrée "fin" ajoute une seule ligne)')
                if not apres.strip():
                    erreurs.append(f'{ou} : « apres » vide')
                if f == '.claude/rules/lois-a-relire.md':
                    erreurs.append(f'{ou} : aucune entrée ne s\'ajoute à lois-a-relire.md : elle va dans lois-a-relire-suite.md')
                if f == 'CLAUDE.md' and est_ligne_tableau(apres):
                    erreurs.append(f'{ou} : une ligne du tableau ne s\'ajoute pas en fin de CLAUDE.md : elle va dans le tableau, avec la ligne qu\'elle suit')
                fins.setdefault(f, []).append((ou, apres))
                continue

            # numéro de ligne
            if n < 1:
                erreurs.append(f'{ou} : numéro de ligne invalide')
                continue
            cle = (f, n)
            if cle in vus:
                erreurs.append(f'{ou} : deuxième entrée pour cette ligne (première : {vus[cle]})')
                continue
            vus[cle] = ou
            actuel = fichier_actuel(f)
            if actuel is None:
                erreurs.append(f'{ou} : fichier absent du dépôt (un fichier nouveau n\'a pas de numéro de ligne)')
                continue
            lignes, _ = actuel
            if n > len(lignes):
                erreurs.append(f'{ou} : le fichier n\'a que {len(lignes)} lignes')
                continue
            if lignes[n - 1] != avant:
                erreurs.append(f'{ou} : « avant » ne correspond pas à la ligne actuelle (début actuel : « {lignes[n - 1][:70]} »)')
                continue
            if avant.strip() == '':
                erreurs.append(f'{ou} : une ligne vide ne se remplace pas (ce serait une ligne ajoutée au milieu)')
                continue
            if not apres.strip():
                erreurs.append(f'{ou} : « apres » vide (une ligne ne se retire pas : elle se remplace par la règle qui la remplace)')
                continue
            nouvelles = apres.split('\n')
            if multi:
                exception = (f == 'CLAUDE.md' and '\r' not in apres and est_ligne_tableau(avant)
                             and all(est_ligne_tableau(x) for x in nouvelles))
                if not exception:
                    erreurs.append(f'{ou} : saut de ligne dans « apres » (permis seulement pour "nouveau" et pour des lignes du tableau de CLAUDE.md)')
                    continue
            if prefixe(avant) != prefixe(nouvelles[0]):
                erreurs.append(f'{ou} : retrait ou puce changés (avant {prefixe(avant)!r}, après {prefixe(nouvelles[0])!r})')
            remplacements[cle] = nouvelles

    # Questions citées
    for q, ou in sorted(cites):
        if questions is None:
            erreurs.append(f'{ou} : {q} cité, mais questions-lot1.md est absent')
        elif q not in questions:
            erreurs.append(f'{ou} : {q} cité, sans sa question dans questions-lot1.md')
        elif not option_a_recommandee(questions[q]):
            erreurs.append(f'{ou} : {q} n\'a pas d\'option a) marquée « recommandée » dans questions-lot1.md')

    # État final
    final = {}
    a_lire = {'CLAUDE.md', '.claude/feuille-de-route.md'}
    dossier_regles = os.path.join(depot, '.claude', 'rules')
    if os.path.isdir(dossier_regles):
        for nomf in os.listdir(dossier_regles):
            if nomf.endswith('.md'):
                a_lire.add('.claude/rules/' + nomf)
    a_lire |= set(nouveaux) | set(fins) | {k[0] for k in remplacements}
    for rel in sorted(a_lire):
        if rel in nouveaux:
            contenu = nouveaux[rel][1]
            fin_nl = contenu.endswith('\n')
            lignes = contenu.split('\n')
            if fin_nl:
                lignes = lignes[:-1]
        else:
            actuel = fichier_actuel(rel)
            if actuel is None:
                if rel in fins:
                    for ou, _ in fins[rel]:
                        erreurs.append(f'{ou} : "fin" sur un fichier qui n\'existe pas et n\'est pas créé')
                continue
            lignes, fin_nl = actuel
            nouvelles_lignes = []
            for i, l in enumerate(lignes, 1):
                nouvelles_lignes.extend(remplacements.get((rel, i), [l]))
            lignes = nouvelles_lignes
        for ou, apres in fins.get(rel, []):
            lignes = lignes + [apres]
        final[rel] = '\n'.join(lignes) + ('\n' if fin_nl else '')

    touches = set(nouveaux) | set(fins) | {k[0] for k in remplacements}

    def reste(rel, message):
        if partiel and rel not in touches:
            autre_groupe.append(message)
        else:
            erreurs.append(message)

    for rel, texte in sorted(final.items()):
        if (rel == 'CLAUDE.md' or rel.startswith('.claude/rules/')) and len(texte) >= LIMITE:
            erreurs.append(f'{rel} : {len(texte)} caractères après les propositions (limite : moins de {LIMITE})')
        for i, l in enumerate(texte.split('\n'), 1):
            for motif, quoi in CARTE + RESTES_CABINET:
                m = motif.search(l)
                if m:
                    debut = max(0, m.start() - 40)
                    reste(rel, f'{rel}:{i} : reste {quoi} : « …{l[debut:m.end() + 40]}… »')
            for motif, quoi, permis in RESTES_COMMISSION:
                m = motif.search(l)
                if m and not (permis and permis(rel, l)):
                    debut = max(0, m.start() - 40)
                    reste(rel, f'{rel}:{i} : reste {quoi} : « …{l[debut:m.end() + 40]}… »')
            if re.search(r'neuf\s+fonctions', l, re.IGNORECASE):
                reste(rel, f'{rel}:{i} : « neuf fonctions » reste')

    for rel in sorted(final):
        actuel = fichier_actuel(rel)
        if actuel is not None and rel not in fins and rel not in nouveaux:
            if len(final[rel].split('\n')) != len(actuel[0]) + (1 if actuel[1] else 0):
                erreurs.append(f'{rel} : nombre de lignes changé (aucune ligne ne s\'insère ni ne s\'enlève au milieu)')

    loi = '.claude/rules/lois-a-relire.md'
    actuel_loi = fichier_actuel(loi)
    if actuel_loi is not None and loi in final:
        avant_ids = [m.group(1) for l in actuel_loi[0] for m in [RE_ID_LOI.match(l)] if m]
        apres_ids = {m.group(1) for l in final[loi].split('\n') for m in [RE_ID_LOI.match(l)] if m}
        for ident in avant_ids:
            if ident not in apres_ids:
                erreurs.append(f'{loi} : l\'entrée {ident} a disparu (une entrée ne se déplace ni ne se perd)')

    claude = final.get('CLAUDE.md', '')
    lignes_tableau = bloc_tableau(claude.split('\n'))
    for rel in sorted(nouveaux):
        base = os.path.basename(rel)
        if not any(f'`{base}`' in l for l in lignes_tableau):
            reste('CLAUDE.md', f'{nouveaux[rel][0]} : {base} n\'a pas sa ligne dans le tableau de CLAUDE.md')
    suite = '.claude/rules/lois-a-relire-suite.md'
    if suite in final:
        phrase = [l for l in claude.split('\n') if 'au début de chaque lot' in l]
        if not any('lois-a-relire-suite.md' in l for l in phrase):
            reste('CLAUDE.md', 'CLAUDE.md : la phrase « au début de chaque lot » ne nomme pas lois-a-relire-suite.md')

    if autre_groupe:
        print(f'Reste, autre groupe ({len(autre_groupe)}, contrôle partiel : pas compté comme erreur) :')
        for note in autre_groupe:
            print('- ' + note)

    if erreurs:
        print(f'ERREURS ({len(erreurs)}) :')
        for err in erreurs:
            print('- ' + err)
        return 1
    print('AUCUNE ERREUR')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))

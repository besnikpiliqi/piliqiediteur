"""Contrôle des propositions de règles du lot W30 (lot 2 : seulement les clients liés, fin du lien, départ d'un cabinet).

Usage : python3 -I controle.py [--partiel] [--depot CHEMIN] propositions1.json [propositions2.json ...]
  « - » à la place d'un fichier lit le JSON sur l'entrée standard.
  Dépôt par défaut : la copie des règles au commit du lot 1 (regles-w30).

  --partiel : contrôle d'un seul groupe (G1 ou G2). Un reste (dossier non lié, Je vends moi-même, trois mois offerts,
  ligne du tableau d'un nouveau fichier…) dans un fichier qu'aucune entrée donnée ne touche s'affiche « reste, autre groupe »
  sans compter comme erreur ; dans un fichier que les entrées touchent, il reste une erreur. Sans --partiel, tout compte.

Chaque fichier JSON est une liste d'entrées (une liste vide est permise) :
  {"fichier": ".claude/rules/x.md" ou "CLAUDE.md", "ligne": n ou "fin" ou "nouveau",
   "avant": ligne actuelle mot pour mot ("" pour "fin" et "nouveau"),
   "apres": ligne complète (pour "nouveau" : tout le contenu du fichier),
   "raison": "...", "questions": ["QW30-n" ou "E1", "E3", "E4", ...]}

Contrôles de chaque entrée :
  - « avant » est la ligne actuelle du dépôt à son numéro ; « fin » et « nouveau » ont un « avant » vide ;
  - une seule entrée par (fichier, numéro) et un seul « nouveau » par fichier ; plusieurs « fin » sont permises ;
  - aucun saut de ligne dans « apres », sauf pour « nouveau » et sauf une ligne du tableau de CLAUDE.md qui devient plusieurs
    lignes du tableau ;
  - le retrait et la puce (ou le niveau de titre, ou la barre du tableau) de la ligne sont gardés ;
  - une ligne ne se vide pas et une ligne vide ne se remplit pas ;
  - « raison » est remplie ; « questions » ne cite que des QW30-n et E1 à E4 ;
  - chaque QW30-n cité (« apres », « raison », « questions ») a sa question : QW30-1 à 5 dans questions-lot1.md, QW30-6 et
    plus dans questions-lot2.md, chacune avec une option a) marquée « recommandée » ; chaque E1 à E4 de « questions »
    a sa section dans questions-lot2.md ;
  - aucune adresse e-mail ni identifiant de modèle d'IA dans « apres » ou « raison » ;
  - un fichier « nouveau » n'existe pas encore, est dans .claude/rules/ et commence par une clé « paths » qui liste un chemin ;
  - « apres » n'est pas identique à « avant » ;
  - le texte ajouté ne porte ni date de décision, ni citation de l'éditeur (six mots de suite de ses mots notés « mot pour mot »),
    ni code de l'étude (P1 à P8, Q1 à Q13, K1 à K8, PO, E1 à E4, N1 à N10, C1 à C23, A, B et D des relevés), ni « déplacé » ;
  - une entrée dont la raison cite une décision de l'éditeur et qui ajoute une marque « décision de Claude » garde
    « décision de l'éditeur » dans sa ligne (limite : le contrôle se fie à la raison) ;
  - aucune entrée dans lois-a-relire.md qui l'allonge (ses nouvelles entrées vont dans lois-a-relire-suite.md) ;
  - aucune ligne du tableau en "fin" de CLAUDE.md.
Contrôles de l'état final, toutes les entrées appliquées :
  - chaque fichier de .claude/rules/ et CLAUDE.md fait moins de 40 000 caractères (len() du texte) ;
  - plus aucun reste : « dossier non lié » ni « non lié » comme sorte de dossier, « liés ou non » pour des dossiers,
    dossier « en invitation », « Inviter sur PILIQI », « Nouveau dossier », création d'un dossier à la main, invitation
    depuis le dossier, téléphone saisi par le cabinet, client « qui n'est pas sur PILIQI », lettre « signée hors de PILIQI »,
    « le cabinet gardant son dossier, sans lien », « Je vends moi-même », « Je facture moi-même », « trois mois offerts »,
    lien qui continue dans une société résiliée, résiliation d'un cabinet qui suspend seulement l'accès, foyer fiscal
    tenu à part des dossiers, « hors la seule facture » (la version stricte est écrite), et les restes du lot 1
    (« Paiement par lien » comme fonction, « neuf fonctions », abonnement à part du cabinet) ;
  - les mots cités ailleurs se lisent encore : chaque « phrase » citée après un nom de fichier (`x.md`, « phrase ») ou après
    le titre d'un fichier (« Titre », « phrase ») et qui s'y lisait avant s'y lit encore, et chaque renvoi ajouté se lit
    dans le fichier qu'il nomme ou dans sa suite ; les mots que la tâche garde (« se garde cinq ans après la fin »,
    « Lettre de mission (décision de Claude », « Établissement et honoraires », « Dossiers du cabinet », « Un cabinet validé »,
    « Ce SIREN ne peut pas être invité par votre cabinet. ») restent dans leur fichier ;
  - aucune entrée de lois-a-relire.md ni de lois-a-relire-suite.md perdue, aucun identifiant **…** ajouté en double
    (les doubles qui existent déjà ne comptent pas) ;
  - chaque nouveau fichier de règles a sa ligne dans le tableau de CLAUDE.md ;
  - si lois-a-relire-suite.md existe, la phrase « au début de chaque lot » de CLAUDE.md le nomme.
Affiche « AUCUNE ERREUR » ou la liste des erreurs ; code de sortie 0 ou 1.
"""

import json
import os
import re
import sys

DEPOT_DEFAUT = '/tmp/claude-0/s/776445562285/scratchpad/regles-w30'
ICI = os.path.dirname(os.path.abspath(__file__))
PROPOSITIONS = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W30-cabinet-gratuit-commission/propositions-lot2bis'
ETUDE = os.path.dirname(PROPOSITIONS)
QUESTIONS_LOT1 = os.path.join(ETUDE, 'propositions-lot1', 'questions-lot1.md')
QUESTIONS_LOT2 = os.path.join(PROPOSITIONS, 'questions-lot2.md')
MOTS_EDITEUR = [
    os.path.join(ETUDE, 'decisions-de-claude.md'),
    os.path.join(os.path.dirname(ETUDE), 'W28-abonnement', 'decision-editeur-23-12-gratuit-et-commission.md'),
]
LIMITE = 40000
TAILLE_CITATION = 6
LOIS = '.claude/rules/lois-a-relire.md'
LOIS_SUITE = '.claude/rules/lois-a-relire-suite.md'

RE_FICHIER = re.compile(r'^(CLAUDE\.md|\.claude/(rules/)?[a-z0-9][a-z0-9-]*\.md)$')
RE_PREFIXE = re.compile(r'^([ \t]*)([-*+][ \t]+|\d+[.)][ \t]+|#{1,6}[ \t]+|\|)?')
RE_QUESTION = re.compile(r'QW30-\d+')
RE_CODE_QUESTION = re.compile(r'^(?:QW30-\d+|E[1-4])$')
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
MOIS = r'(?:janvier|février|fevrier|mars|avril|mai|juin|juillet|août|aout|septembre|octobre|novembre|décembre|decembre)'
DATE = r'(?:\d{1,2}/\d{1,2}(?:/\d{2,4})?|(?:1er|\d{1,2})\s+' + MOIS + r'(?:\s+\d{4})?|' + MOIS + r'\s+\d{4})'
RE_DATE_DECISION = [
    re.compile(r'(?<![\d/,.])\d{1,2}/\d{1,2}(?![\d/,.])'),
    # date en chiffres ou en lettres près d'une décision, d'une réponse, d'un accord ou d'une précision, sans franchir « ; ( ) . »
    re.compile(r"\b(?:décision|réponse|précision|message|accord)s? (?:de l'éditeur|de Claude)[^;().]{0,40}?" + DATE, re.IGNORECASE),
    re.compile(DATE + r"[^;().]{0,20}?\b(?:décision|réponse|précision|accord)s? (?:de l'éditeur|de Claude)", re.IGNORECASE),
    # « accepté le 24/12/2026 », « tranché le 1er janvier », « arrêté le … » ; « arrêté du 3 août 2013 » (un texte de loi) passe
    re.compile(r"\b(?:accepté|arrêté|tranché|validé|décidé|convenu)e?s?\s+le\s+" + DATE, re.IGNORECASE),
    re.compile(r"\b(?:accepté|tranché|validé|décidé|convenu)e?s?\s+(?:du|en date du)\s+" + DATE, re.IGNORECASE),
]
RE_CODE_ETUDE = re.compile(
    r'(?<![\w.])(?:P[1-8]|Q(?:1[0-3]|[1-9])|K[1-8]|PO\d{1,2}|E[1-4]|N(?:10|[1-9])|C(?:2[0-3]|1\d|[1-9])|A\d{1,2}|B\d{1,2}|D\d{1,2})(?!\w|\.\w)')
RE_DEPLACE = re.compile(r'\bdéplacée?s?\b|\((?:supprimée?|retirée?)\)', re.IGNORECASE)
RE_ID_LOI = re.compile(r'^- \*\*([A-Z0-9][\w.-]*)\*\*')
RE_RENVOI_FICHIER = re.compile(r"`([a-z0-9-]+\.md)`(?:, | \(| :|,)\s*«\s*([^«»]{3,90}?)\s*»")
RE_RENVOI_TITRE = re.compile(r"«\s*([^«»]{3,90}?)\s*»\s*,\s*«\s*([^«»]{3,90}?)\s*»")
# « voir « X » », « voir ci-dessus, « X » », « ci-dessous, « X » » seuls (non suivis de « , « ») : X est un titre de fichier ou se lit dans le fichier qui cite
RE_RENVOI_SEUL = re.compile(r"(?:\bvoir\s+(?:(?:ci-dessus|ci-dessous)\s*,\s*)?|\b(?:ci-dessus|ci-dessous)\s*,\s*)«\s*([^«»]{3,90}?)\s*»(?!\s*,\s*«)")
# forme inverse : « phrase » dans `x.md`, « phrase » de `x.md`, « phrase » (`x.md`)
RE_RENVOI_INVERSE = re.compile(r"«\s*([^«»]{3,90}?)\s*»\s*(?:(?:dans|de)\s+|\(\s*)`([a-z0-9-]+\.md)`")
RE_MENTION_FICHIER = re.compile(r"`([a-z0-9][a-z0-9-]*\.md)`")
# suite d'un renvoi : « … » et « Y » (chaque Y se lit comme le premier élément)
RE_ET_SUITE = re.compile(r"\s+et\s+«\s*([^«»]{3,90}?)\s*»")


def suites(texte, fin, debut):
    """Les éléments « Y » qui suivent un renvoi par « et « Y » » : (Y, texte du renvoi jusqu'à Y)."""
    sortie = []
    m = RE_ET_SUITE.match(texte, fin)
    while m:
        sortie.append((m.group(1), texte[debut:m.end()]))
        m = RE_ET_SUITE.match(texte, m.end())
    return sortie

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
RESTES_LOT2 = [
    (re.compile(r'\bnon[- ]li(?:é|ée|és|ées)\b', re.IGNORECASE), '« non lié » (aucun dossier hors des clients liés)'),
    (re.compile(r'dossiers?\b[^.;]{0,25}, liée?s? ou non\b'), '« dossiers, liés ou non »'),
    (re.compile(r'\ben invitation\b'), 'dossier « en invitation » (un dossier est « lié » ou « au lien terminé »)'),
    (re.compile(r'Inviter sur PILIQI'), '« Inviter sur PILIQI » (le geste est « Inviter un client »)'),
    (re.compile(r'nouveau dossier ou client|«\s*Nouveau dossier\s*»', re.IGNORECASE), '« Nouveau dossier » (aucun dossier ne se crée à la main)'),
    (re.compile(r"crée les dossiers|[Cc]réer un dossier\b|à la création du dossier|\bcrée un dossier\b|crée et travaille ses dossiers"),
     'création d\'un dossier à la main'),
    (re.compile(r'invite depuis le dossier'), 'invitation « depuis le dossier »'),
    (re.compile(r'téléphone que le cabinet a saisi|seul téléphone saisi'), 'téléphone saisi par le cabinet'),
    (re.compile(r"client qui n'est pas sur PILIQI|se tape pour un client"), 'client « qui n\'est pas sur PILIQI » chez un cabinet'),
    (re.compile(r'saisie à la main restant possible'), 'fiche client tapée à la main dans un établissement d\'un cabinet'),
    (re.compile(r'[Ss]ignée? hors de PILIQI'), 'lettre de mission « signée hors de PILIQI »'),
    (re.compile(r'gardant son dossier, sans lien'), '« le cabinet gardant son dossier, sans lien »'),
    (re.compile(r'\bdossiers? sans lien\b', re.IGNORECASE), '« dossier sans lien » (tout dossier naît d\'un lien)'),
    (re.compile(r"\bdossiers? d'un client hors de PILIQI", re.IGNORECASE), '« dossier d\'un client hors de PILIQI »'),
    (re.compile(r"\bdossiers? (?:pour|d') ?un prospect", re.IGNORECASE), 'dossier d\'un prospect (tout dossier naît d\'un lien)'),
    (re.compile(r'Je vends moi-même', re.IGNORECASE), '« Je vends moi-même ici »'),
    (re.compile(r'Je facture moi-même', re.IGNORECASE), '« Je facture moi-même ici »'),
    (re.compile(r'(?:trois|3)\s+mois\s+offerts|mois\s+offerts', re.IGNORECASE), '« trois mois offerts »'),
    (re.compile(r'continuent dans une société suspendue ou résiliée'), 'lien qui continue dans une société résiliée'),
    (re.compile(r'résiliation ne retirent aucune fonction : le lien'), 'lien qui continue dans une société résiliée'),
    (re.compile(r'active, suspendue, résiliée, close'), 'état « résiliée » ou « close » d\'un client lié'),
    (re.compile(r"sa résiliation suspend seulement l'accès"), 'résiliation d\'un cabinet qui suspend seulement l\'accès'),
    (re.compile(r'à part de ses dossiers|dossier du cabinet sans lien avec la société'), 'foyer fiscal tenu à part des dossiers'),
    (re.compile(r"la création d'un dossier d'un cabinet"), 'création d\'un dossier d\'un cabinet'),
    (re.compile(r'hors la seule facture'), '« hors la seule facture » (version stricte : aucune facture après la fin du lien)'),
]
MOTS_GARDES = [
    ('.claude/rules/equipe-du-cabinet.md', 'se garde cinq ans après la fin'),
    ('.claude/rules/equipe-du-cabinet.md', 'Lettre de mission (décision de Claude'),
    ('.claude/rules/equipe-du-cabinet.md', 'Dossiers du cabinet'),
    ('.claude/rules/equipe-du-cabinet.md', 'Ce SIREN ne peut pas être invité par votre cabinet.'),
    ('.claude/rules/cabinets.md', 'Établissement et honoraires'),
    ('.claude/rules/cabinets.md', 'Un cabinet validé'),
    ('.claude/rules/cabinets.md', "Le cabinet hors des établissements de son client : voir `cabinet-hors-des-etablissements.md`"),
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
    deja = set(m.group(0) for m in motif.finditer(avant))
    return [m.group(0) for m in motif.finditer(apres) if m.group(0) not in deja]


def bloc_tableau(lignes):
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


def lire_questions(chemin):
    if not os.path.isfile(chemin):
        return None
    with open(chemin, encoding='utf-8') as fh:
        texte = fh.read()
    sections = {}
    courant = None
    for ligne in texte.split('\n'):
        m = re.match(r'^#{2,4}\s+(QW30-\d+|E[1-4])\b', ligne)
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


def titres_des_fichiers(textes):
    """Titre (première ligne « # ») de chaque fichier de règles → fichier."""
    titres = {}
    for rel, texte in textes.items():
        if not rel.startswith('.claude/rules/'):
            continue
        m = re.search(r'^# (.+)$', texte, re.M)
        if m:
            titres[m.group(1).strip()] = rel
    return titres


def cibles(rel, textes):
    """Le fichier nommé et sa suite (x.md et x-suite.md), s'ils existent."""
    base = rel[:-3]
    return [t for t in (rel, base + '-suite.md') if t in textes]


def renvois(textes):
    """Chaque renvoi « phrase » d'un fichier vers un autre : (fichier qui cite, fichier cité, phrase, position).

    Formes lues : `x.md`, « phrase » ; « Titre », « phrase » ; « phrase » dans `x.md` (forme inverse).
    Le fichier cité est None quand il n'existe pas (fichier absent, ou titre qu'aucun fichier ne porte).
    """
    sortie = []
    titres = titres_des_fichiers(textes)
    for rel, texte in textes.items():
        for m in RE_RENVOI_FICHIER.finditer(texte):
            cite = '.claude/rules/' + m.group(1)
            cite = cite if cite in textes else None
            sortie.append((rel, cite, m.group(2), m.group(0)))
            sortie += [(rel, cite, y, t) for y, t in suites(texte, m.end(), m.start())]
        for m in RE_RENVOI_TITRE.finditer(texte):
            titre = m.group(1)
            if titre in titres:
                sortie.append((rel, titres[titre], m.group(2), m.group(0)))
                sortie += [(rel, titres[titre], y, t) for y, t in suites(texte, m.end(), m.start())]
        for m in RE_RENVOI_INVERSE.finditer(texte):
            cite = '.claude/rules/' + m.group(2)
            sortie.append((rel, cite if cite in textes else None, m.group(1), m.group(0)))
    return sortie


def famille(rel, textes):
    """Le fichier et ceux de sa famille : x.md et x-suite.md."""
    base = rel[:-3]
    if base.endswith('-suite'):
        base = base[:-len('-suite')]
    return [t for t in (base + '.md', base + '-suite.md') if t in textes]


def sans_renvois(texte):
    """Le texte sans ses zones de renvoi, pour qu'un renvoi ne se lise pas lui-même."""
    for motif in (RE_RENVOI_SEUL, RE_RENVOI_FICHIER, RE_RENVOI_TITRE, RE_RENVOI_INVERSE, RE_ET_SUITE):
        texte = motif.sub(' ', texte)
    return texte


def renvois_seuls(textes):
    """Chaque renvoi à un seul « X » : (fichier qui cite, X, position, lu ?).

    X se lit s'il est le titre d'un fichier de règles, ou s'il se lit dans le fichier qui cite ou sa famille, hors des zones de renvoi.
    """
    titres = titres_des_fichiers(textes)
    sortie = []
    for rel, texte in textes.items():
        for m in RE_RENVOI_SEUL.finditer(texte):
            for x, t in [(m.group(1), m.group(0))] + suites(texte, m.end(), m.start()):
                lu = x in titres or any(x in sans_renvois(textes[q]) for q in famille(rel, textes))
                sortie.append((rel, x, t, lu))
    return sortie


def se_lit(phrase, cite, textes):
    return cite is not None and any(phrase in textes[t] for t in cibles(cite, textes))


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
    questions1 = lire_questions(QUESTIONS_LOT1)
    questions2 = lire_questions(QUESTIONS_LOT2)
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
    ajouts = []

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
            if not isinstance(qs, list) or not all(isinstance(q, str) and RE_CODE_QUESTION.match(q) for q in qs):
                erreurs.append(f'{ou} : « questions » doit être une liste de QW30-n ou de E1 à E4')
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
            if "décision de l'éditeur" in raison:
                claude_ajoute = apres.count('décision de Claude') - avant.count('décision de Claude')
                if claude_ajoute > 0 and "décision de l'éditeur" not in apres:
                    erreurs.append(f'{ou} : la raison cite une décision de l\'éditeur et le texte ajoute une marque « décision de Claude » sans garder « décision de l\'éditeur » dans la ligne')
            if n in ('fin', 'nouveau') and re.search(r'décision de Claude', raison) \
                    and not re.search(r'décision de Claude|précisée? par Claude', apres):
                erreurs.append(f'{ou} : la raison dit « décision de Claude » et le texte ajouté n\'en porte aucune marque : une règle sans marque se lit comme une décision de l\'éditeur')
            ajouts.append((ou, f, avant, apres))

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
                if f == LOIS:
                    erreurs.append(f'{ou} : aucune entrée ne s\'ajoute à lois-a-relire.md : elle va dans lois-a-relire-suite.md')
                if f == 'CLAUDE.md' and est_ligne_tableau(apres):
                    erreurs.append(f'{ou} : une ligne du tableau ne s\'ajoute pas en fin de CLAUDE.md : elle va dans le tableau, avec la ligne qu\'elle suit')
                fins.setdefault(f, []).append((ou, apres))
                continue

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
            if f == LOIS and len(apres) > len(avant):
                erreurs.append(f'{ou} : lois-a-relire.md ne prend rien de plus (« apres » plus long que « avant ») : l\'ajout va dans lois-a-relire-suite.md')
            nouvelles = apres.split('\n')
            if multi:
                exception = (f == 'CLAUDE.md' and '\r' not in apres and est_ligne_tableau(avant)
                             and all(est_ligne_tableau(x) for x in nouvelles))
                if not exception:
                    erreurs.append(f'{ou} : saut de ligne dans « apres » (permis seulement pour "nouveau" et pour des lignes du tableau de CLAUDE.md)')
                    continue
                if nouvelles[0] != avant:
                    erreurs.append(f'{ou} : une ligne du tableau qui devient plusieurs garde la ligne actuelle en premier, telle quelle')
            if prefixe(avant) != prefixe(nouvelles[0]):
                erreurs.append(f'{ou} : retrait ou puce changés (avant {prefixe(avant)!r}, après {prefixe(nouvelles[0])!r})')
            remplacements[cle] = nouvelles

    # Questions citées
    for q, ou in sorted(cites):
        if q.startswith('QW30-'):
            numero = int(q.split('-')[1])
            source, nomq = (questions1, 'questions-lot1.md') if numero <= 5 else (questions2, 'questions-lot2.md')
            if source is None:
                erreurs.append(f'{ou} : {q} cité, mais {nomq} est absent')
            elif q not in source:
                erreurs.append(f'{ou} : {q} cité, sans sa question dans {nomq}')
            elif not option_a_recommandee(source[q]):
                erreurs.append(f'{ou} : {q} n\'a pas d\'option a) marquée « recommandée » dans {nomq}')
        else:
            if questions2 is None or q not in questions2:
                erreurs.append(f'{ou} : {q} cité, sans sa section dans questions-lot2.md')

    # État avant et état final
    avant_textes = {}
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
            avant_textes[rel] = '\n'.join(lignes) + ('\n' if fin_nl else '')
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
            for motif, quoi in CARTE + RESTES_CABINET + RESTES_LOT2:
                m = motif.search(l)
                if m:
                    debut = max(0, m.start() - 40)
                    reste(rel, f'{rel}:{i} : reste {quoi} : « …{l[debut:m.end() + 40]}… »')
            if re.search(r'neuf\s+fonctions', l, re.IGNORECASE):
                reste(rel, f'{rel}:{i} : « neuf fonctions » reste')

    # Mots gardés
    for rel, phrase in MOTS_GARDES:
        if rel in avant_textes and phrase in avant_textes[rel] and phrase not in final.get(rel, ''):
            reste(rel, f'{rel} : « {phrase} » ne s\'y lit plus (ces mots sont cités ailleurs : ils restent)')

    # Renvois : ce qui se lisait se lit encore ; chaque renvoi ajouté se lit.
    def ajoute_par(r, t):
        return any(t in apres and t not in avant for _, f, avant, apres in ajouts if f == r)

    def manque_ajoute(r, message):
        # En contrôle partiel, une cible absente peut naître d'un autre groupe (fichier nouveau, titre « …, suite »).
        if partiel:
            autre_groupe.append(message + ' (cible absente : peut-être d\'un autre groupe)')
        else:
            erreurs.append(message)

    renvois_avant = {(r, c, p, t) for r, c, p, t in renvois(avant_textes) if se_lit(p, c, avant_textes)}
    for r, c, p, t in renvois(final):
        if se_lit(p, c, final):
            continue
        if (r, c, p, t) in renvois_avant:
            reste(r, f'{r} : le renvoi « {t} » ne se lit plus dans {c} (ces mots y ont changé)')
        elif ajoute_par(r, t):
            if c is None:
                manque_ajoute(r, f'{r} : le renvoi ajouté « {t} » vise un fichier qui n\'existe pas')
            else:
                erreurs.append(f'{r} : le renvoi ajouté « {t} » ne se lit pas dans {c} ni dans sa suite')
    seuls_avant = {(r, x, t) for r, x, t, lu in renvois_seuls(avant_textes) if lu}
    for r, x, t, lu in renvois_seuls(final):
        if lu:
            continue
        if (r, x, t) in seuls_avant:
            reste(r, f'{r} : le renvoi « {t} » ne se lit plus (ni titre d\'un fichier, ni phrase de ce fichier)')
        elif ajoute_par(r, t):
            message = f'{r} : le renvoi ajouté « {t} » ne se lit pas (« {x} » n\'est ni le titre d\'un fichier de règles ni une phrase de ce fichier)'
            if x.endswith(', suite'):
                # titre d'un fichier « suite » qu'un autre groupe crée : seulement en contrôle partiel
                manque_ajoute(r, message)
            else:
                erreurs.append(message)
    # Toute mention `x.md` ajoutée vise un fichier qui existe à la fin.
    for ou, f, avant, apres in ajouts:
        for nomf in sorted(set(RE_MENTION_FICHIER.findall(apres)) - set(RE_MENTION_FICHIER.findall(avant))):
            if nomf == 'CLAUDE.md':
                continue
            if '.claude/rules/' + nomf not in final and not os.path.isfile(os.path.join(depot, '.claude', nomf)):
                manque_ajoute(f, f'{ou} : `{nomf}` est nommé mais n\'existe pas après les propositions')

    # Entrées des lois
    ids_finaux = []
    for rel in (LOIS, LOIS_SUITE):
        if rel in final:
            ids_finaux += [m.group(1) for l in final[rel].split('\n') for m in [RE_ID_LOI.match(l)] if m]
        if rel in avant_textes:
            avant_ids = [m.group(1) for l in avant_textes[rel].split('\n') for m in [RE_ID_LOI.match(l)] if m]
            apres_ids = {m.group(1) for l in final.get(rel, '').split('\n') for m in [RE_ID_LOI.match(l)] if m}
            for ident in avant_ids:
                if ident not in apres_ids:
                    erreurs.append(f'{rel} : l\'entrée {ident} a disparu (une entrée ne se déplace ni ne se perd)')
    ids_avant = []
    for rel in (LOIS, LOIS_SUITE):
        if rel in avant_textes:
            ids_avant += [m.group(1) for l in avant_textes[rel].split('\n') for m in [RE_ID_LOI.match(l)] if m]
    doubles = sorted({i for i in ids_finaux if ids_finaux.count(i) > max(1, ids_avant.count(i))})
    for ident in doubles:
        erreurs.append(f'lois à relire : l\'identifiant {ident} est ajouté en double')
    if LOIS in final and LOIS in avant_textes and len(final[LOIS]) > len(avant_textes[LOIS]):
        erreurs.append('lois-a-relire.md : il a grandi ; ses nouvelles entrées vont dans lois-a-relire-suite.md')

    claude = final.get('CLAUDE.md', '')
    lignes_tableau = bloc_tableau(claude.split('\n'))
    for rel in sorted(nouveaux):
        base = os.path.basename(rel)
        if not any(f'`{base}`' in l for l in lignes_tableau):
            reste('CLAUDE.md', f'{nouveaux[rel][0]} : {base} n\'a pas sa ligne dans le tableau de CLAUDE.md')
    if LOIS_SUITE in final:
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

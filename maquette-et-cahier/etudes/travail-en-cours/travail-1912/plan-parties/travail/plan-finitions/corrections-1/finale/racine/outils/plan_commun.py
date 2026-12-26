"""Fonctions communes de assembler.py et fusionner_propositions.py (plan de PILIQI par partie).

Chargé par les deux outils depuis leur dossier (python3 -I ne met pas ce dossier dans sys.path : chaque outil l'y
ajoute lui-même). Rien ici n'écrit de fichier.
"""
import csv
import difflib
import glob
import json
import os
import re
import subprocess
import unicodedata

PLAN = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
REPO = '/home/user/piliqiediteur'
REGLES = f'{REPO}/.claude/rules'
CAHIER = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/cahier'
CAHIER2 = f'{CAHIER}/2-base-de-donnees'
CAHIER5 = f'{CAHIER}/5-plan-de-construction.md'

ENTETE_NOMS = '# nom\tsorte\tsignature\tpartie\tlot\tetat\tsource'
ENTETE_TABLES_PROPOSEES = '# table\tniveau\tpartie\tetat\tproposee_par\tdemandee_par\tregle\tsource'
ENTETE_INDEX_DEMANDES = '# index\ttable\tpartie\tdemandeur\tcolonnes\tetat\tsource'
SORTES_A_PARAMETRES = {'action', 'lecture', 'fonction de la base', 'garde'}

# Rôles des tableaux de droits (CONSIGNES.md, « Droits ») : liste fermée, une colonne par code
ROLES = {
    'P': 'propriétaire (de la société, ou du cabinet dans l’espace du cabinet)',
    'A': 'administrateur (sa portée, tous les établissements ou une sélection, se dit dans la cellule)',
    'R': 'responsable',
    'V': 'vendeur',
    'O': 'observateur',
    'M': 'membre du cabinet hors d’un dossier (établissement du cabinet, équipe)',
    'SG': 'signataire du dossier',
    'CM': 'chef de mission',
    'CC': 'collaborateur comptable',
    'AST': 'assistant',
    'CO': 'consultation',
    'GP': 'gestionnaire de paie',
    'JU': 'juriste',
    'EC': 'expert-comptable déclaré',
    'OP': 'opérateur de l’éditeur',
    'AE': 'administrateur de l’éditeur',
    'VI': 'visiteur sans compte (lien public, site public)',
}


def racine(argv):
    """Le dossier du plan : --racine DIR, sinon PLAN."""
    for k, a in enumerate(argv):
        if a == '--racine' and k + 1 < len(argv):
            return os.path.abspath(argv[k + 1])
        if a.startswith('--racine='):
            return os.path.abspath(a.split('=', 1)[1])
    return PLAN


def option(argv, nom):
    """Valeur de --nom VALEUR ou --nom=VALEUR, sinon None."""
    for k, a in enumerate(argv):
        if a == nom and k + 1 < len(argv):
            return argv[k + 1]
        if a.startswith(nom + '='):
            return a.split('=', 1)[1]
    return None


def arguments_libres(argv, options_a_valeur):
    """Les arguments qui ne sont ni une option ni la valeur d'une option."""
    out, saute = [], False
    for a in argv:
        if saute:
            saute = False
            continue
        if a in options_a_valeur:
            saute = True
            continue
        if a.startswith('--'):
            continue
        out.append(a)
    return out


def lire_tsv(chemin):
    if not os.path.exists(chemin):
        return []
    with open(chemin, encoding='utf-8') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def lire_registre(chemin, nb):
    """Un registre à en-tête « # col\tcol… » : liste de listes de nb colonnes (lignes vides et en-tête sautées)."""
    lignes = []
    if not os.path.exists(chemin):
        return lignes
    for l in open(chemin, encoding='utf-8'):
        l = l.rstrip('\n')
        if not l.strip() or l.startswith('#'):
            continue
        lignes.append((l.split('\t') + [''] * nb)[:nb])
    return lignes


def ordre_des_lots():
    """{lot: rang} d'après la suite « L01 → L02 → … » de cahier/5, § 3.1."""
    texte = open(CAHIER5, encoding='utf-8').read()
    m = re.search(r'^### 3\.1 .*?$(.*?)^### ', texte, re.M | re.S)
    bloc = m.group(1) if m else texte
    suite = next((l for l in bloc.split('\n') if '→' in l and 'L01' in l), '')
    lots = [x.strip() for x in suite.split('→') if x.strip()]
    return {l: k for k, l in enumerate(lots)}


def fichiers_de_regles():
    """Noms des fichiers de règles (relatifs à .claude/rules), sous-dossiers compris."""
    out = set()
    for d, _, fs in os.walk(REGLES):
        for f in fs:
            if f.endswith('.md'):
                out.add(os.path.relpath(os.path.join(d, f), REGLES))
    return out


def fichiers_du_cahier2():
    return {f for f in os.listdir(CAHIER2) if f.endswith('.md')}


def git(*a):
    r = subprocess.run(['git', '-C', REPO] + list(a), capture_output=True, text=True)
    return r.returncode, r.stdout


_lignes_commit = {}


def lignes_au_commit(sha, fichier):
    """Les lignes d'un fichier de règles à un commit (sha), ou dans la copie de travail (sha None) ; None s'il manque."""
    cle = (sha, fichier)
    if cle not in _lignes_commit:
        if sha is None:
            p = os.path.join(REGLES, fichier)
            _lignes_commit[cle] = open(p, encoding='utf-8').read().split('\n') if os.path.exists(p) else None
        else:
            code, out = git('show', f'{sha}:.claude/rules/{fichier}')
            _lignes_commit[cle] = out.split('\n') if code == 0 else None
    return _lignes_commit[cle]


def lignes_du_cahier2(fichier):
    p = os.path.join(CAHIER2, fichier)
    return open(p, encoding='utf-8').read().split('\n') if os.path.exists(p) else None


def commit_connu(sha):
    code, _ = git('cat-file', '-e', f'{sha}^{{commit}}')
    return code == 0


_correspondances = {}


def correspondance(sha, fichier):
    """Entre le fichier au commit sha et la copie de travail : (ancien→nouveau, nouveau→ancien), chaque ligne
    (numérotée depuis 1) inchangée renvoyant son numéro dans l'autre version ; une ligne changée ou disparue n'y
    est pas. None si le fichier manque d'un côté. Même méthode que outils/lignes.py (difflib)."""
    cle = (sha, fichier)
    if cle not in _correspondances:
        vieux = lignes_au_commit(sha, fichier)
        neuf = lignes_au_commit(None, fichier)
        if vieux is None or neuf is None:
            _correspondances[cle] = None
        else:
            sm = difflib.SequenceMatcher(a=vieux, b=neuf, autojunk=False)
            av, ap = {}, {}
            for tag, i1, i2, j1, j2 in sm.get_opcodes():
                if tag == 'equal':
                    for k in range(i2 - i1):
                        av[i1 + k + 1] = j1 + k + 1
                        ap[j1 + k + 1] = i1 + k + 1
            _correspondances[cle] = (av, ap)
    return _correspondances[cle]


def sans_accents(t):
    return ''.join(c for c in unicodedata.normalize('NFD', t) if unicodedata.category(c) != 'Mn')


def nom_normalise(nom):
    """Forme réduite d'un nom pour trouver deux noms voisins : sans casse, accents, « Action », articles ni pluriels."""
    morceaux = re.findall(r'[A-Z]?[a-z0-9]+|[A-Z]+(?![a-z])', nom.replace('_', ' '))
    out = []
    for m in morceaux:
        m = sans_accents(m.lower())
        if m in ('action', 'les', 'le', 'la', 'l', 'des', 'de', 'du', 'd', 'un', 'une'):
            continue
        if len(m) > 3 and m.endswith('s'):
            m = m[:-1]
        out.append(m)
    return ' '.join(out)


def fichiers_de_la_partie(P, pid):
    """[(suffixe, chemin)] : le fichier principal ('' ) puis ses annexes .ecrans(-N) et .donnees(-N), dans sortie/."""
    esp, nom = pid.split('/', 1)
    base = f'{P}/sortie/{esp}/{nom}'
    out = []
    if os.path.exists(base + '.md'):
        out.append(('', base + '.md'))
    for f in sorted(glob.glob(base + '.*.md')):
        suf = os.path.basename(f)[len(nom) + 1:-3]
        if re.fullmatch(r'(ecrans|donnees)(-\d+)?', suf):
            out.append((suf, f))
    return out


RE_TITRE = re.compile(r'^(#{1,6}) +(.*?)\s*$', re.M)
RE_TITRE_TABLE = re.compile(r'`?([a-z][a-z0-9_]*)`?(?: \(proposée\))?')


def fiches(texte, tables=None):
    """{table: texte} de chaque fiche « ### <table> » du texte (toutes, ou celles de l'ensemble tables)."""
    titres = list(RE_TITRE.finditer(texte))
    res = {}
    for k, m in enumerate(titres):
        mm = RE_TITRE_TABLE.fullmatch(m.group(2))
        if not mm or (tables is not None and mm.group(1) not in tables):
            continue
        niv = len(m.group(1))
        fin = len(texte)
        for m2 in titres[k + 1:]:
            if len(m2.group(1)) <= niv:
                fin = m2.start()
                break
        res.setdefault(mm.group(1), []).append(texte[m.end():fin])
    return res


def colonnes_normalisees(t):
    """« (a, b DESC, c) » → 'a,b desc,c' (espaces et casse des mots-clés réduits)."""
    t = t.strip()
    if t.startswith('('):
        prof, e = 0, 0
        for e, c in enumerate(t):
            if c == '(':
                prof += 1
            elif c == ')':
                prof -= 1
                if prof == 0:
                    break
        t = t[1:e]
    parts = [re.sub(r'\s+', ' ', x.strip()) for x in t.split(',')]
    return ','.join(re.sub(r'\b(DESC|ASC|NULLS FIRST|NULLS LAST)\b', lambda m: m.group(1).lower(), p) for p in parts)


RE_INDEX_FICHE = re.compile(r'`([a-z][a-z0-9_]*)(?: ON [a-z][a-z0-9_]*)?\s*(?:GIN\s*)?(NULLS NOT DISTINCT\s*)?(\([^`]*\))')
RE_INDEX_TABLEAU = re.compile(r'^\|\s*`([a-z][a-z0-9_]*)`\s*\|\s*(\([^|]*\))', re.M)


def index_de_fiche(texte):
    """{nom: colonnes normalisées ou ''} des index et unicités nommés dans le texte d'une fiche."""
    out = {}
    for m in RE_INDEX_FICHE.finditer(texte):
        out[m.group(1)] = colonnes_normalisees(m.group(3))
    for m in RE_INDEX_TABLEAU.finditer(texte):
        out.setdefault(m.group(1), colonnes_normalisees(m.group(2)))
    for m in re.finditer(r'`([a-z][a-z0-9_]*_(?:idx|unique|uniq|cle|key|pkey))`', texte):
        out.setdefault(m.group(1), '')
    return out


def unicites_de_fiche(texte):
    """[(nom, colonnes normalisées)] des unicités d'une fiche (nommées « Unique »/« unique » ou finissant par _unique)."""
    out = []
    for m in re.finditer(r'[Uu]niques?\s*:?\s*`([a-z][a-z0-9_]*)\s*(?:NULLS NOT DISTINCT\s*)?(\([^`]*\))`', texte):
        out.append((m.group(1), colonnes_normalisees(m.group(2))))
    for nom, cols in index_de_fiche(texte).items():
        if ('unique' in nom or nom.endswith('_cle')) and cols and (nom, cols) not in out:
            out.append((nom, cols))
    return out


def colonnes_de_fiche(texte):
    """Noms des colonnes des tableaux d'une fiche (première cellule, noms séparés par des virgules)."""
    out = set()
    for l in texte.split('\n'):
        if not l.startswith('|') or l.startswith('|---') or l.startswith('| ---'):
            continue
        c = l.strip('|').split('|')[0]
        for x in c.split(','):
            x = x.strip().strip('`').strip()
            if re.fullmatch(r'[a-z][a-z0-9_]*', x):
                out.add(x)
    return out


def colonnes_du_cahier2(table):
    lignes = lignes_du_cahier2(f'{table}.md')
    if lignes is None:
        return None
    return {m.group(1) for l in lignes for m in [re.match(r'^\|\s*`([a-z][a-z0-9_]*)`\s*\|', l)] if m}


def tables_proposees_des_sorties(P):
    """{table: [(demandeur, entrée)]} des .tables-proposees.json de sortie/ (hors colonnes seules)."""
    out = {}
    for f in sorted(glob.glob(f'{P}/sortie/*/*.tables-proposees.json')):
        dem = os.path.relpath(f, f'{P}/sortie')[:-len('.tables-proposees.json')]
        try:
            for e in json.load(open(f, encoding='utf-8')):
                if not e.get('colonne_seule'):
                    out.setdefault(e.get('table', ''), []).append((dem, e))
        except (ValueError, OSError):
            continue
    return out


def partie_de_la_table(partie):
    """La partie d'une ligne de tables-par-partie.tsv : « technique (acces/connexion) » donne acces/connexion."""
    m = re.fullmatch(r'technique \(([a-z-]+/[a-z0-9-]+)\)', partie.strip())
    return m.group(1) if m else partie


def proprietaires_des_tables(P, donnees_de=None):
    """{table: (partie, niveau, source)} : découpage (tables-par-partie.tsv), puis registre des tables proposées
    (donnees/tables-proposees.tsv), puis propositions de sortie/ (partie propriétaire annoncée)."""
    out = {}
    for r in lire_tsv(f'{P}/donnees/tables-par-partie.tsv'):
        out[r['table']] = (partie_de_la_table(r['partie']), r.get('niveau', ''), 'découpage')
    reg = chemin_donnee(P, 'tables-proposees.tsv', donnees_de)
    for x in lire_registre(reg, 8):
        out.setdefault(x[0], (x[2], x[1], 'registre des tables proposées'))
    for t, props in tables_proposees_des_sorties(P).items():
        for dem, e in props:
            out.setdefault(t, (e.get('partie_proprietaire', ''), e.get('niveau', ''), f'proposée par {dem}'))
    return out


def chemin_donnee(P, nom, donnees_de=None):
    """Un fichier de données : dans donnees_de s'il y est, sinon dans P/donnees."""
    if donnees_de and os.path.exists(os.path.join(donnees_de, nom)):
        return os.path.join(donnees_de, nom)
    return f'{P}/donnees/{nom}'


def tableaux_markdown(texte):
    """[(n° de ligne de l'en-tête, en-têtes, lignes)] de chaque tableau markdown du texte."""
    out = []
    lignes = texte.split('\n')
    k = 0
    while k < len(lignes):
        l = lignes[k]
        if l.startswith('|') and k + 1 < len(lignes) and re.match(r'^\|\s*:?-{3,}', lignes[k + 1]):
            entetes = [c.strip() for c in l.strip().strip('|').split('|')]
            rangs = []
            j = k + 2
            while j < len(lignes) and lignes[j].startswith('|'):
                rangs.append([c.strip() for c in lignes[j].strip().strip('|').split('|')])
                j += 1
            out.append((k + 1, entetes, rangs))
            k = j
        else:
            k += 1
    return out


def sections(texte):
    """[(niveau, titre, début, fin)] de chaque titre markdown (fin : prochain titre de niveau égal ou moindre)."""
    titres = list(RE_TITRE.finditer(texte))
    out = []
    for k, m in enumerate(titres):
        niv = len(m.group(1))
        fin = len(texte)
        for m2 in titres[k + 1:]:
            if len(m2.group(1)) <= niv:
                fin = m2.start()
                break
        out.append((niv, m.group(2), m.end(), fin))
    return out


def section_principale(texte, numero):
    """Le texte de la section « ## <numero>. » du fichier principal, ou None."""
    m = re.search(rf'^## {numero}\. .*?$(.*?)(?=^## \d+\. |\Z)', texte, re.M | re.S)
    return m.group(1) if m else None


def numero_de_ligne(texte, pos):
    return texte.count('\n', 0, pos) + 1


# ---------------------------------------------------------------- segments de code (accents graves), comme CommonMark
RE_DEBUT_DE_BLOC = re.compile(r'^\s*(?:[-*+]\s|\d+[.)]\s|>|#|\||<!--|---\s*$)')


def segments_de_code(t):
    """[(debut, fin)] de chaque segment de code de t, accents graves d'ouverture et de fermeture compris, comme
    CommonMark : une suite de n accents graves ouvre un segment que ferme la suite suivante d'exactement n accents
    graves ; une suite sans fermeture reste du texte ; un accent grave précédé d'une barre oblique inverse, hors d'un
    segment, est du texte."""
    segs = []
    n = len(t)
    i = 0
    while i < n:
        if t[i] != '`':
            i += 1
            continue
        j = i
        while j < n and t[j] == '`':
            j += 1
        if i > 0 and t[i - 1] == '\\':
            i += 1
            continue
        k = j - i
        m = j
        ferme = None
        while m < n:
            if t[m] != '`':
                m += 1
                continue
            q = m
            while q < n and t[q] == '`':
                q += 1
            if q - m == k:
                ferme = q
                break
            m = q
        if ferme is None:
            i = j
        else:
            segs.append((i, ferme))
            i = ferme
    return segs


def segments_par_ligne(texte):
    """{numéro de ligne (1…) : [(debut, fin)]} : les segments de code de chaque ligne, cherchés comme CommonMark dans
    chaque bloc de texte (lignes qui se suivent sans ligne vide ; un titre, une ligne de tableau, un commentaire HTML,
    une citation ou un nouvel élément de liste ouvre un bloc ; les lignes d'un bloc de code ``` n'en ont aucun), un
    segment pouvant passer d'une ligne à la suivante dans un même bloc."""
    lignes = texte.split('\n')
    blocs, bloc, dans_code = [], [], False
    for k, l in enumerate(lignes, 1):
        if l.lstrip().startswith('```'):
            dans_code = not dans_code
            if bloc:
                blocs.append(bloc)
            bloc = []
            continue
        if dans_code or not l.strip():
            if bloc:
                blocs.append(bloc)
            bloc = []
            continue
        if RE_DEBUT_DE_BLOC.match(l) and bloc:
            blocs.append(bloc)
            bloc = []
        bloc.append(k)
        if l.lstrip().startswith(('|', '#', '<!--')) or re.match(r'^---\s*$', l):
            blocs.append(bloc)
            bloc = []
    if bloc:
        blocs.append(bloc)
    out = {}
    for b in blocs:
        debuts, pos = [], 0
        for k in b:
            debuts.append(pos)
            pos += len(lignes[k - 1]) + 1
        joint = '\n'.join(lignes[k - 1] for k in b)
        for a, z in segments_de_code(joint):
            for idx, k in enumerate(b):
                d0, d1 = debuts[idx], debuts[idx] + len(lignes[k - 1])
                if a < d1 and z > d0:
                    out.setdefault(k, []).append((max(a, d0) - d0, min(z, d1) - d0))
    return out


def dans_un_segment(segs, pos):
    """Vrai si la position pos d'une ligne est dans un de ses segments de code."""
    return any(a <= pos < z for a, z in segs)


RE_CITATION_OU_LIGNE = re.compile(r'(?<![\w/.-])(?:(?:cahier/2/)?[a-z0-9][a-z0-9_/-]*\.md`?)?:\d+')


def citations_touchees_par_un_accent(texte):
    """[(debut, extrait)] de chaque citation d'une ligne de règle ou de cahier/2 (fichier.md:N, `fichier.md`:N, ou :N
    seul) prise dans un segment de code (pc.segments_de_code, comme CommonMark) ou collée à un accent grave : la forme
    refusée par C11 (CONSIGNES.md, « Citations »), cherchée dans un texte d'une ligne (une valeur du découpage)."""
    segs = segments_de_code(texte)
    out = []
    for m in RE_CITATION_OU_LIGNE.finditer(texte):
        a, z = m.start(), m.end()
        if dans_un_segment(segs, a) or texte[a - 1:a] == '`' or texte[z:z + 1] == '`' or '`' in m.group(0):
            out.append((a, texte[max(0, a - 30):z + 10]))
    return out

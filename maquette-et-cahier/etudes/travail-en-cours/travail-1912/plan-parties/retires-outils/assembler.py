"""Assemble le fichier d'une partie et passe sa porte (CONSIGNES.md, « Outils et porte »).

Assemblage : la marque <!-- RÈGLES --> de la section 2 est remplacée par les lignes de règles de la partie,
recopiées telles quelles ; l'en-tête paths de chaque fichier et la ligne « À lire aussi » sont tirés du découpage.

Entrées, pour chaque partie <espace>/<nom> :
- sortie/<espace>/<nom>.md, ses annexes <nom>.ecrans(-N).md et <nom>.donnees(-N).md, <nom>.regles.json, <nom>.noms.tsv ;
- donnees/ : lignes-regles.tsv, regles-par-partie.tsv, parties.json, tables-par-partie.tsv, noms-partages.tsv,
  tables-proposees.tsv et index-demandes.tsv (registres de outils/fusionner_propositions.py), contrats-communs.tsv,
  termes-retires.tsv, decisions-annoncees.tsv ; decoupage/*.json (meres_titres) ;
- les règles (/home/user/piliqiediteur/.claude/rules, et leur historique git), cahier/2 et cahier/5 (§ 3.1, ordre des lots).

Sorties :
- parties/<espace>/<nom>.md et ses annexes (ou le dossier de --vers) ; rien avec --porte-seule ;
- donnees/porte-<espace>-<nom>.txt : la porte de chaque partie ; donnees/porte-assemblage.txt : toutes les parties
  de la course. La porte s'affiche en entier à l'écran.

Usage : python3 -I assembler.py [options] [<espace>/<nom> ...]   (sans partie : toutes les parties de sortie/)
Options :
  --racine DIR            dossier du plan (défaut : plan-parties) ;
  --porte-seule           passe la porte sans écrire les fichiers assemblés ;
  --vers DIR              écrit les fichiers assemblés dans DIR/<espace>/ au lieu de parties/ ;
  --citations-en-blocs    réécrit chaque citation d'une règle (fichier.md:N) en « partie, bloc » dans les fichiers
                          assemblés (pour le jour où le plan remplace les fichiers de thème) ;
  --commit-suppose SHA    commit des règles supposé pour une partie qui n'en note pas (la porte le dit) ;
  --donnees-de DIR        lit les registres (noms-partages.tsv, tables-proposees.tsv, index-demandes.tsv) dans DIR
                          quand ils y sont (essai d'une fusion écrite ailleurs).
Sort en 1 s'il y a un problème.
"""
import csv
import glob
import json
import os
import re
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import plan_commun as pc  # noqa: E402

ARGV = sys.argv[1:]
P = pc.racine(ARGV)
OPTS_VALEUR = {'--racine', '--vers', '--commit-suppose', '--donnees-de'}
PORTE_SEULE = '--porte-seule' in ARGV
EN_BLOCS = '--citations-en-blocs' in ARGV
VERS = os.path.abspath(pc.option(ARGV, '--vers')) if pc.option(ARGV, '--vers') else f'{P}/parties'
COMMIT_SUPPOSE = pc.option(ARGV, '--commit-suppose')
DONNEES_DE = os.path.abspath(pc.option(ARGV, '--donnees-de')) if pc.option(ARGV, '--donnees-de') else None
MARQUE = '<!-- RÈGLES -->'
LIMITE = 40000
VISEE = 36000
MARGE = 1500
CIBLE = VISEE - MARGE

problemes = {}
avis = {}


def pb(pid, code, m):
    problemes.setdefault(pid, []).append(f'[{code}] {m}')


def av(pid, code, m):
    avis.setdefault(pid, []).append(f'[{code}] {m}')


# ---------------------------------------------------------------- données communes
lignes = {r['id']: r for r in pc.lire_tsv(f'{P}/donnees/lignes-regles.tsv')}
partie_de = {r['id']: r['partie'] for r in pc.lire_tsv(f'{P}/donnees/regles-par-partie.tsv')}
_pj = json.load(open(f'{P}/donnees/parties.json', encoding='utf-8'))['parties']
meres_titres = set()
for _f in glob.glob(f'{P}/decoupage/*.json'):
    meres_titres |= set(json.load(open(_f, encoding='utf-8')).get('meres_titres', []))
tables_partie = {}
for _r in pc.lire_tsv(f'{P}/donnees/tables-par-partie.tsv'):
    tables_partie.setdefault(_r['partie'], set()).add(_r['table'])
PROPRIETAIRES = pc.proprietaires_des_tables(P, DONNEES_DE)
ORDRE = pc.ordre_des_lots()
REGISTRE = {x[0]: x for x in pc.lire_registre(pc.chemin_donnee(P, 'noms-partages.tsv', DONNEES_DE), 7)}
CHEMIN_INDEX_DEMANDES = pc.chemin_donnee(P, 'index-demandes.tsv', DONNEES_DE)
INDEX_DEMANDES = pc.lire_registre(CHEMIN_INDEX_DEMANDES, 7)
CONTRATS = pc.lire_registre(f'{P}/donnees/contrats-communs.tsv', 3)
TERMES_RETIRES = pc.lire_registre(f'{P}/donnees/termes-retires.tsv', 3)
DECISIONS = pc.lire_registre(f'{P}/donnees/decisions-annoncees.tsv', 3)
FICHIERS_REGLES = pc.fichiers_de_regles()
FICHIERS_CAHIER2 = pc.fichiers_du_cahier2()
RE_MODELE = re.compile(r'[Mm]odèle\s*:?\s*\(?`([A-Z][A-Za-z0-9]*)`')
RE_COMMIT = re.compile(r'^Règles au commit : `([0-9a-f]{7,40})`\.?\s*$', re.M)
SOUS_TITRES_4 = ['### Tables de la partie', "### Tables d'autres parties", '### Noms partagés', '### Champs des écrans']
SORTES_9 = ('Question', 'Trou', 'Demande de changement', 'Décision annoncée')


def aff(pid, suf):
    """Nom affiché d'un fichier de la partie : <nom>.md ou <nom>.<suf>.md."""
    nom = pid.split('/', 1)[1]
    return f'{nom}.{suf}.md' if suf else f'{nom}.md'


def est_commun(pid):
    return pid.startswith('commun/')


def communs_de(pid):
    return set(_pj.get(pid, {}).get('communs', []))


def lots_de(pid):
    return list(_pj.get(pid, {}).get('lots', []))


def sans_entete(t):
    """Le texte sans son en-tête YAML (---, paths, ---), s'il en a un."""
    if t.startswith('---\n'):
        k = t.find('\n---\n', 4)
        if k >= 0:
            return t[k + 5:].lstrip('\n')
    return t


def entete(chemins):
    return '---\npaths:\n' + ''.join(f'  - "{c}"\n' for c in chemins) + '---\n\n'


def fiches(pid, t):
    return pc.fiches(t, tables_partie.get(pid, set()))


def domaines(chemins):
    return sorted({m.group(1) for c in chemins for m in [re.match(r'app/Domain/([A-Za-z]+)/', c)] if m})


def chemins_annexe(pid, suffixe, chemins_partie, fiches_annexe):
    """Les paths d'une annexe, tirés des paths de la partie et des fiches qu'elle porte (CONSIGNES.md, « Taille »)."""
    out = []
    if suffixe.startswith('ecrans'):
        for c in chemins_partie:
            if c.startswith(('app/Filament/', 'resources/views/', 'tests/Browser/')):
                out.append(c)
            elif c.startswith('tests/**/'):
                out.append('tests/Browser/**/' + c[len('tests/**/'):])
    else:
        doms = domaines(chemins_partie)
        dom = doms[0] if len(doms) == 1 else '*'
        if fiches_annexe:
            for table, textes in fiches_annexe.items():
                out.append(f'database/migrations/*_create_{table}_table.php')
                modeles = []
                for tx in textes:
                    modeles += RE_MODELE.findall(tx)
                if not modeles:
                    pb(pid, 'C06', f'fiche de {table} sans sa ligne « Modèle : `Nom` »')
                for mo in dict.fromkeys(modeles):
                    out += [f'app/Domain/{dom}/Models/{mo}.php', f'tests/Feature/**/{mo}*', f'tests/Unit/**/{mo}*']
        else:
            for c in chemins_partie:
                if c.startswith('database/'):
                    out.append(c)
                elif re.match(r'app/Domain/[A-Za-z]+/\*\*/', c):
                    out.append(re.sub(r'^(app/Domain/[A-Za-z]+)/\*\*/', r'\1/Models/', c))
                elif re.fullmatch(r'app/Domain/[A-Za-z]+/\*\*', c):
                    out.append(c[:-2] + 'Models/**')
                elif c.startswith('tests/**/'):
                    out += ['tests/Feature/**/' + c[len('tests/**/'):], 'tests/Unit/**/' + c[len('tests/**/'):]]
    return list(dict.fromkeys(out))


def lire_aussi(pid, corps):
    """Récrit la ligne « À lire aussi » d'après parties.json : chaque commun de la partie, une fois, avec la
    parenthèse que l'agent lui a mise ; un commun nommé que la partie ne suit pas est un problème."""
    m = re.search(r'^À lire aussi :[^\n]*$', corps, re.M)
    attendus = sorted(communs_de(pid))
    if not attendus and not m:
        return corps
    notes, ordre = {}, []
    reste = ''
    if m:
        ligne = m.group(0)
        dernier = len('À lire aussi :')
        for mm in re.finditer(r'`(commun/[a-z0-9-]+)(?:\.md)?`', ligne):
            c = mm.group(1)
            k = mm.end()
            note = ''
            j = k
            while j < len(ligne) and ligne[j] == ' ':
                j += 1
            e = j
            if j < len(ligne) and ligne[j] == '(':
                prof = 0
                while e < len(ligne):
                    if ligne[e] == '(':
                        prof += 1
                    elif ligne[e] == ')':
                        prof -= 1
                        if prof == 0:
                            break
                    e += 1
                note = ligne[j:e + 1]
            dernier = (e + 1) if note else k
            if c not in ordre:
                ordre.append(c)
                notes[c] = note
        for c in ordre:
            if c not in attendus:
                pb(pid, 'C03', f'« À lire aussi » nomme {c}, que la partie ne suit pas (decoupage, « communs »)')
        reste = ligne[dernier:].strip(' ,.;')
        if reste:
            av(pid, 'C03', 'texte qui suit les communs dans « À lire aussi » gardé à la ligne suivante')
    final = [c for c in ordre if c in attendus] + [c for c in attendus if c not in ordre]
    manquants = [c for c in attendus if c not in ordre]
    if manquants:
        av(pid, 'C03', f'« À lire aussi » complété de {", ".join(manquants)}')
    neuve = 'À lire aussi : ' + ', '.join(f'`{c}.md`' + (f' {notes[c]}' if notes.get(c) else '') for c in final) + '.'
    if reste:
        neuve += '\n\n' + reste + ('' if reste.endswith('.') else '.')
    if m:
        return corps[:m.start()] + neuve + corps[m.end():]
    pb(pid, 'C03', 'ligne « À lire aussi » absente')
    return corps


lecteurs = {}
for _pid, _p in _pj.items():
    for _c in _p.get('communs', []):
        lecteurs.setdefault(_c, set()).add(_pid)


def separation_permise(m, pid):
    """Le cas (a), (b), (c) ou (d) qui permet à une sous-puce d'être dans pid sans sa mère m, ou None."""
    pm = partie_de.get(m, '')
    if m in meres_titres:
        return 'a'
    if est_commun(pm) and pm in communs_de(pid):
        return 'b'
    if est_commun(pm) and est_commun(pid) and lecteurs.get(pid) and all(pm in communs_de(q) for q in lecteurs[pid]):
        return 'c'
    if m in _pj.get(pid, {}).get('meres_en_renvoi', []):
        return 'd'
    return None


def texte_actuel(pid, i):
    fichier, n = i.rsplit(':', 1)
    src = pc.lignes_au_commit(None, fichier) or []
    n = int(n)
    if n < 1 or n > len(src):
        pb(pid, 'C02', f'{i} : la ligne n’existe plus dans {fichier}')
        return ''
    t = src[n - 1]
    rel = lignes.get(i)
    if rel is not None and t.strip() != rel['texte'].strip():
        pb(pid, 'C02', f'{i} : texte changé depuis le relevé ; relancer outils/lignes.py puis relire l’affectation de cette ligne')
    return t


def indentation(t):
    return len(t) - len(t.lstrip(' '))


def parent(i):
    """La ligne mère d'une sous-puce : la ligne non vide précédente moins indentée."""
    fichier, n = i.rsplit(':', 1)
    src = pc.lignes_au_commit(None, fichier) or []
    n = int(n)
    if n < 1 or n > len(src):
        return None
    t = src[n - 1]
    if not t.lstrip().startswith(('- ', '* ')) or indentation(t) == 0:
        return None
    ind = indentation(t)
    for k in range(n - 2, -1, -1):
        if src[k].strip() and indentation(src[k]) < ind:
            return f'{fichier}:{k + 1}'
    return None


# ---------------------------------------------------------------- citations (CONSIGNES.md, « Citations »)
_alt_r = '|'.join(re.escape(f) for f in sorted(FICHIERS_REGLES, key=len, reverse=True))
_alt_c = '|'.join(re.escape(f) for f in sorted(FICHIERS_CAHIER2, key=len, reverse=True))
RE_FICHIER = re.compile(rf'(?<![\w/.-])(?:(?P<c>cahier/2/(?:{_alt_c}))|(?P<r>{_alt_r}))(?![\w-])')
RE_PLAGE = re.compile(r'(`?)\s*[–-]\s*`?:?(\d+)')
# toute forme <nom>.md:N (ou `<nom>.md`:N) : ce qui n'est ni une règle, ni un fichier de cahier/2, ni un fichier du plan
# est une citation de forme refusée (fichier inconnu, ou fichier du cahier sans cahier/2/)
RE_MD_CITE = re.compile(r'(?<![\w/.-])((?:[\w.-]+/)*[\w.-]+\.md)`?:\d')
_plan_connus = {}


def fichier_du_plan(nom):
    """Vrai si nom (tel qu'écrit dans la citation) est un fichier du plan : CONSIGNES.md, un fichier de sortie/,
    parties/ ou travail/ (chemin relatif au plan, ou nom seul d'un fichier de sortie/<espace>/ ou parties/<espace>/), ou
    un fichier du cahier (cahier/N-….md)."""
    if nom in _plan_connus:
        return _plan_connus[nom]
    ok = (nom == 'CONSIGNES.md'
          or (nom.startswith(('sortie/', 'parties/', 'travail/')) and os.path.isfile(f'{P}/{nom}'))
          or ('/' not in nom and bool(glob.glob(f'{P}/sortie/*/{glob.escape(nom)}')
                                      or glob.glob(f'{P}/parties/*/{glob.escape(nom)}')))
          or (nom.startswith('cahier/') and nom.count('/') == 1 and os.path.isfile(f'{pc.CAHIER}/{nom[7:]}')))
    _plan_connus[nom] = ok
    return ok


def citations(texte):
    """[{forme, fichier, cahier, n, fin, ligne, debut, finpos}] de chaque citation d'une règle ou de cahier/2.
    forme : 'id' (fichier.md:N), 'separee' (`fichier.md`:N), 'abregee' (:N sans fichier), 'plage' (N à M),
    'sans_ligne' (fichier nommé sans ligne), 'inconnu' (<nom>.md:N qui n'est ni une règle, ni un fichier de cahier/2,
    ni un fichier du plan). Un identifiant 'id' pris dans un segment de code (entre accents graves, cherché comme
    CommonMark par pc.segments_par_ligne : suites d'accents graves de même longueur, un segment pouvant passer à la
    ligne suivante d'un même bloc), ou collé à un accent grave, porte accents=True : la seule forme admise est
    fichier.md:N sans accents graves (CONSIGNES.md, « Citations »). Un accent grave seul, sans fermeture, n'ouvre aucun
    segment. Dans un bloc de code, seuls les commentaires SQL (après « -- ») sont lus, aux mêmes positions, leurs
    segments cherchés sur la ligne ; la ligne « Règles au commit » est sautée."""
    out = []
    dans_code = False
    segments = pc.segments_par_ligne(texte)
    for k, l in enumerate(texte.split('\n'), 1):
        if l.lstrip().startswith('```'):
            dans_code = not dans_code
            continue
        if RE_COMMIT.match(l):
            continue
        segs = segments.get(k, [])
        if dans_code:
            if '--' not in l:
                continue
            i = l.index('--')
            l = ' ' * i + l[i:]
            segs = pc.segments_de_code(l)
        dernier = None
        pris = set()
        connus = set()
        for m in RE_FICHIER.finditer(l):
            connus.add(m.start())
            cah = m.group('c') is not None
            f = m.group('c')[len('cahier/2/'):] if cah else m.group('r')
            apres = l[m.end():]
            mm = re.match(r':(\d+)', apres)
            ms = re.match(r'`:(\d+)', apres)
            if mm:
                n = int(mm.group(1))
                fin_n = m.end() + mm.end()
                pris.add(m.end())
                mp = RE_PLAGE.match(l[fin_n:])
                if mp:
                    out.append(dict(forme='plage', fichier=f, cahier=cah, n=n, fin=int(mp.group(2)), ligne=k,
                                    debut=m.start(), finpos=fin_n + mp.end()))
                else:
                    out.append(dict(forme='id', fichier=f, cahier=cah, n=n, fin=None, ligne=k, debut=m.start(),
                                    finpos=fin_n, accents=pc.dans_un_segment(segs, m.start())
                                    or l[m.start() - 1:m.start()] == '`' or l[fin_n:fin_n + 1] == '`'))
                dernier = (f, cah)
            elif ms:
                n = int(ms.group(1))
                pris.add(m.end() + 1)
                fin_n = m.end() + ms.end()
                mp = RE_PLAGE.match(l[fin_n:])
                out.append(dict(forme='separee', fichier=f, cahier=cah, n=n, fin=int(mp.group(2)) if mp else None,
                                ligne=k, debut=m.start(), finpos=fin_n))
                dernier = (f, cah)
            else:
                out.append(dict(forme='sans_ligne', fichier=f, cahier=cah, n=None, fin=None, ligne=k, debut=m.start(),
                                finpos=m.end()))
                dernier = (f, cah)
        for m in RE_MD_CITE.finditer(l):
            if m.start(1) in connus or fichier_du_plan(m.group(1)):
                continue
            fin_n = m.end()
            while fin_n < len(l) and l[fin_n].isdigit():
                fin_n += 1
            pris.add(l.index(':', m.end(1)))
            out.append(dict(forme='inconnu', fichier=None, cahier=False, n=int(l[m.end() - 1:fin_n]), fin=None, ligne=k,
                            debut=m.start(1), finpos=fin_n, nom=m.group(1)))
        for m in re.finditer(r':(\d+)', l):
            if m.start() in pris:
                continue
            avant = l[:m.start()]
            a2 = avant[:-1] if avant.endswith('`') else avant
            if a2 and a2[-1] not in ' (,;–-':
                continue
            # le fichier de la ligne citée : le dernier nommé avant elle sur la même ligne
            prec = sorted((c for c in out if c['ligne'] == k and c['debut'] < m.start() and c['fichier']),
                          key=lambda c: c['debut'])
            f, cah = (prec[-1]['fichier'], prec[-1]['cahier']) if prec else (None, False)
            mp = RE_PLAGE.match(l[m.end():])
            out.append(dict(forme='abregee', fichier=f, cahier=cah, n=int(m.group(1)),
                            fin=int(mp.group(2)) if mp else None, ligne=k, debut=m.start(), finpos=m.end()))
    return out


def lignes_citees(c):
    if c['n'] is None:
        return []
    if c['fin'] is not None and c['fin'] >= c['n'] and c['fin'] - c['n'] < 200:
        return [c['n'], c['fin']]
    return [c['n']]


def regrouper(paires):
    """{fichier: [n…]} → « fichier.md:12, :40 ; autre.md:3 »."""
    par = {}
    for f, n in paires:
        par.setdefault(f, [])
        if n not in par[f]:
            par[f].append(n)
    return ' ; '.join(f'{f}:{ns[0]}' + ''.join(f', :{x}' for x in ns[1:]) for f, ns in sorted(par.items()))


def bloc_de_regle(pid_regle, id_regle):
    """Le sous-titre sous lequel la partie pid_regle range la ligne id_regle dans son .regles.json, ou None."""
    esp, nom = pid_regle.split('/', 1) if '/' in pid_regle else ('', pid_regle)
    js = f'{P}/sortie/{esp}/{nom}.regles.json'
    if not os.path.exists(js):
        return None
    for g in json.load(open(js, encoding='utf-8')):
        if id_regle in g.get('ids', []):
            return g.get('sous_titre', '').strip() or None
    return None


def reecrire_citations(pid, texte, commit, non_resolues):
    """Chaque citation fichier.md:N (forme 'id', règle, sans accents graves) devient « `<partie>.md`, « <bloc> » » (ou
    « section 2, … » dans la partie qui porte la ligne). Les autres formes restent (la porte les refuse déjà) ; un
    identifiant entre accents graves, forme refusée (C11), est listé parmi les citations non réécrites."""
    morceaux = []
    pos = 0
    lignes_t = texte.split('\n')
    debuts = [0]
    for l in lignes_t:
        debuts.append(debuts[-1] + len(l) + 1)
    for c in citations(texte):
        if c['forme'] != 'id' or c['cahier']:
            continue
        if c.get('accents'):
            non_resolues.append(f'{c["fichier"]}:{c["n"]} (entre accents graves, forme refusée par C11)')
            continue
        n = c['n']
        if commit:
            corr = pc.correspondance(commit, c['fichier'])
            n = corr[0].get(c['n']) if corr else None
        if n is None:
            non_resolues.append(f'{c["fichier"]}:{c["n"]} (ligne changée depuis {commit})')
            continue
        idr = f'{c["fichier"]}:{n}'
        pr = partie_de.get(idr, '')
        if not pr or '/' not in pr:
            non_resolues.append(f'{idr} (aucune partie : {pr or "ligne hors du relevé"})')
            continue
        bloc = bloc_de_regle(pr, idr)
        if bloc is None:
            non_resolues.append(f'{idr} ({pr} sans .regles.json qui la range)')
            continue
        neuf = f'section 2, « {bloc} »' if pr == pid else f'`{pr}.md`, « {bloc} »'
        a = debuts[c['ligne'] - 1] + c['debut']
        b = debuts[c['ligne'] - 1] + c['finpos']
        morceaux.append((a, b, neuf))
    out = []
    for a, b, neuf in sorted(morceaux):
        if a < pos:
            continue
        out.append(texte[pos:a])
        out.append(neuf)
        pos = b
    out.append(texte[pos:])
    return ''.join(out)


# ---------------------------------------------------------------- contrôles de la porte
def controler_citations(pid, textes, commit, regles_ids):
    """C11 forme unique, C12 ligne existante et non vide, C13 règles changées depuis le commit noté."""
    formes = {}
    mauvaises = {'accents': [], 'separee': [], 'abregee': [], 'plage': [], 'sans_ligne': [], 'inconnu': []}
    vides, inconnus, changees, decalees, disparues = [], [], [], {}, []
    for suf, texte in textes:
        nomf = os.path.basename(suf)
        for c in citations(texte):
            formes[c['forme']] = formes.get(c['forme'], 0) + 1
            if c['forme'] == 'inconnu':
                mauvaises['inconnu'].append(f'{c["nom"]}:{c["n"]} ({nomf}:{c["ligne"]})')
            elif c.get('accents'):
                mauvaises['accents'].append(f'{nomf}:{c["ligne"]}')
            elif c['forme'] in mauvaises:
                mauvaises[c['forme']].append(f'{nomf}:{c["ligne"]}')
            if c['fichier'] is None:
                continue
            for n in lignes_citees(c):
                if c['cahier']:
                    src = pc.lignes_du_cahier2(c['fichier'])
                    f_aff = f'cahier/2/{c["fichier"]}'
                else:
                    src = pc.lignes_au_commit(commit, c['fichier'])
                    f_aff = c['fichier']
                if src is None:
                    inconnus.append((f_aff, n, f'{nomf}:{c["ligne"]}'))
                    continue
                if n < 1 or n > len(src) or not src[n - 1].strip():
                    vides.append((f_aff, n, f'{nomf}:{c["ligne"]}'))
                    continue
                if commit and not c['cahier']:
                    corr = pc.correspondance(commit, c['fichier'])
                    if corr is None:
                        disparues.append((f_aff, n))
                    elif n not in corr[0]:
                        changees.append((f_aff, n))
                    elif corr[0][n] != n:
                        decalees[(f_aff, n)] = corr[0][n]
    for forme, ou in mauvaises.items():
        if ou:
            libelle = {'accents': 'identifiant entre accents graves (`fichier.md:N`) au lieu de fichier.md:N',
                       'separee': 'fichier et ligne séparés (`fichier.md`:N) au lieu de fichier.md:N',
                       'abregee': 'ligne sans son fichier (:N) au lieu de fichier.md:N',
                       'plage': 'plage (N–M) au lieu de deux identifiants fichier.md:N à fichier.md:M',
                       'sans_ligne': 'fichier de thème nommé sans ligne (renvoi qui ne mènera plus nulle part)',
                       'inconnu': 'fichier inconnu, ou fichier du cahier sans cahier/2/'}[forme]
            pb(pid, 'C11', f'{len(ou)} citation(s) de forme refusée, {libelle} : {", ".join(ou[:12])}'
               + (f' … (+{len(ou) - 12})' if len(ou) > 12 else ''))
    for f, n, ou in vides:
        pb(pid, 'C12', f'citation vers une ligne vide ou inexistante : {f}:{n} ({ou})')
    for f, n, ou in inconnus:
        pb(pid, 'C12', f'citation vers un fichier inconnu{" au commit " + commit if commit else ""} : {f}:{n} ({ou})')
    if changees:
        pb(pid, 'C13', f'{len(set(changees))} règle(s) citée(s) changée(s) ou retirée(s) depuis {commit}, à relire : '
           + regrouper(changees))
    if disparues:
        pb(pid, 'C13', f'fichier(s) cité(s) disparu(s) depuis {commit} : ' + regrouper(disparues))
    if decalees:
        av(pid, 'C13', f'{len(decalees)} citation(s) décalée(s) depuis {commit} (texte inchangé) : '
           + ' ; '.join(f'{f}:{n} → :{n2}' for (f, n), n2 in sorted(decalees.items())[:20])
           + (' …' if len(decalees) > 20 else ''))
    if commit:
        changees_partie = []
        for i in regles_ids:
            f, n = i.rsplit(':', 1)
            corr = pc.correspondance(commit, f)
            if corr is None or int(n) not in corr[1]:
                changees_partie.append((f, int(n)))
        if changees_partie:
            pb(pid, 'C13', f'{len(changees_partie)} règle(s) de la partie changée(s) depuis {commit} : relire les '
               f'sections qui les appliquent : ' + regrouper(changees_partie))
    return formes


def etapes_numerotees(main, annexes):
    """Lignes d'étapes numérotées (« 1. … ») hors de la section 9 et des sections de points ouverts."""
    out = []
    s9 = re.search(r'^## 9\. ', main, re.M)
    corps = main[:s9.start()] if s9 else main
    for l in corps.split('\n'):
        if re.match(r'^\s*\d+\.\s', l):
            out.append(l)
    for _, t in annexes:
        exclu = []
        for niv, titre, d, f in pc.sections(t):
            if re.search(r'(?i)points ouverts|questions|trous', titre):
                exclu.append((d, f))
        pos = 0
        for l in t.split('\n'):
            if re.match(r'^\s*\d+\.\s', l) and not any(d <= pos < f for d, f in exclu):
                out.append(l)
            pos += len(l) + 1
    return out


def noms_de_la_section(pid, main):
    """{nom: (sorte, propriétaire)} de « ### Noms partagés » (section 4) et les lignes mal formées."""
    out, mal = {}, []
    m = re.search(r'^### Noms partagés\n(.*?)(?=^#{2,3} )', main, re.M | re.S)
    if not m:
        return None, mal
    for l in m.group(1).split('\n'):
        mm = re.match(r'^- `([^`]+)` · ([^·]+?) · (fourni|pris à ([a-z-]+/[a-z0-9-]+))\s*$', l.strip())
        if l.strip().startswith('- ') and not mm:
            mal.append(l.strip()[:120])
        elif mm:
            out[mm.group(1)] = (mm.group(2).strip(), pid if mm.group(3) == 'fourni' else mm.group(4))
    return out, mal


def lire_noms_tsv(pid):
    esp, nom = pid.split('/', 1)
    f = f'{P}/sortie/{esp}/{nom}.noms.tsv'
    if not os.path.exists(f):
        return None, []
    brut = open(f, encoding='utf-8').read().split('\n')
    return brut, [l for l in brut if l.strip()]


def controler_noms(pid, main, sec9):
    """C07 section « Noms partagés », registre et .noms.tsv ; C08 signature d'un nom pris."""
    noms, mal = noms_de_la_section(pid, main)
    for l in mal:
        pb(pid, 'C07', f'ligne de « Noms partagés » mal formée : {l}')
    if noms is None:
        pb(pid, 'C09', 'sous-section « ### Noms partagés » absente de la section 4')
        return {}, {}
    for nom, (sorte, prop) in noms.items():
        if nom not in REGISTRE:
            pb(pid, 'C07', f'nom absent de donnees/noms-partages.tsv : {nom}')
        elif REGISTRE[nom][3] != prop:
            pb(pid, 'C07', f'{nom} est à {REGISTRE[nom][3]} au registre, pas à {prop}')
    brut, lignes_tsv = lire_noms_tsv(pid)
    tsv = {}
    if brut is None:
        if noms:
            pb(pid, 'C07', f'{pid.split("/", 1)[1]}.noms.tsv absent alors que « Noms partagés » nomme {len(noms)} nom(s)')
        return noms, tsv
    if not lignes_tsv or lignes_tsv[0] != pc.ENTETE_NOMS:
        pb(pid, 'C07', f'en-tête du .noms.tsv différent de « {pc.ENTETE_NOMS.replace(chr(9), "\\t")} » : '
           f'« {(lignes_tsv[0] if lignes_tsv else "").replace(chr(9), "\\t")[:80]} »')
    for l in lignes_tsv:
        if l.startswith('#') or l.lower().startswith('nom\t'):
            continue
        x = l.split('\t')
        if len(x) != 7:
            pb(pid, 'C07', f'.noms.tsv : {len(x)} colonnes au lieu de 7 : {l[:80]}')
            x = (x + [''] * 7)[:7]
        tsv[x[0]] = x
    sans_lot = [n for n, x in tsv.items() if not x[4].strip()]
    if sans_lot:
        pb(pid, 'C07', f'.noms.tsv : {len(sans_lot)} nom(s) sans lot : {", ".join(sans_lot)}')
    for n, x in tsv.items():
        if x[5] not in ('fixé', 'demandé'):
            pb(pid, 'C07', f'.noms.tsv : état « {x[5]} » de {n} (fixé ou demandé)')
        if 'à confirmer' in x[2]:
            pb(pid, 'C07', f'.noms.tsv : signature « nom à confirmer » de {n} : donner la signature, ou la demande en section 9')
        elif x[1] in pc.SORTES_A_PARAMETRES and not x[2].lstrip().startswith('('):
            pb(pid, 'C07', f'.noms.tsv : signature de {n} ({x[1]}) sans ses paramètres « (…) » en tête')
    en_plus = sorted(set(tsv) - set(noms))
    en_moins = sorted(set(noms) - set(tsv))
    if en_plus:
        pb(pid, 'C07', f'.noms.tsv différent de « Noms partagés » : en plus dans le .noms.tsv : {", ".join(en_plus)}')
    if en_moins:
        pb(pid, 'C07', f'.noms.tsv différent de « Noms partagés » : absents du .noms.tsv : {", ".join(en_moins)}')
    for n in sorted(set(tsv) & set(noms)):
        if tsv[n][3] != noms[n][1]:
            pb(pid, 'C07', f'{n} : partie {tsv[n][3]} dans le .noms.tsv, {noms[n][1]} dans « Noms partagés »')
        if tsv[n][1].strip() != noms[n][0]:
            pb(pid, 'C07', f'{n} : sorte « {tsv[n][1]} » dans le .noms.tsv, « {noms[n][0]} » dans « Noms partagés »')
        r = REGISTRE.get(n)
        if r and r[5] == 'conflit':
            pb(pid, 'C08', f'{n} : nom en conflit au registre (outils/fusionner_propositions.py) : le régler avant la porte')
        if r and noms[n][1] != pid and r[5] == 'fixé' and tsv[n][2].strip() != r[2].strip():
            if not re.search(rf'Demande de changement[^\n]*`{re.escape(n)}`', sec9 or ''):
                pb(pid, 'C08', f'{n} : signature différente de celle que fixe {r[3]} au registre, sans « Demande de '
                   f'changement » en section 9')
    return noms, tsv


def lot_presume(nom, prop, tsv):
    if nom in REGISTRE and REGISTRE[nom][4].strip():
        return REGISTRE[nom][4].strip(), 'registre'
    if nom in tsv and tsv[nom][4].strip():
        return tsv[nom][4].strip(), '.noms.tsv'
    lots = lots_de(prop)
    if lots:
        return lots[0], f'premier lot de {prop}'
    return None, ''


def controler_lots(pid, main, noms, tsv):
    """C18 : lot de la partie, une ligne par nom pris avec son lot, « arrive avec Lxx ; d'ici là … »."""
    sec8 = pc.section_principale(main, 8)
    if sec8 is None:
        return
    for l in sorted(set(re.findall(r'\b((?:L|CT)\d+)\b', sec8))):
        if l not in ORDRE:
            pb(pid, 'C18', f'section 8 : lot inconnu de cahier/5 § 3.1 : {l}')
    m = re.search(r'Lot de la partie : ((?:L|CT)\d+)', sec8)
    sans_lot = False
    if m:
        lot = m.group(1)
    elif re.search(r'Lot de la partie : aucun\b', sec8):
        if lots_de(pid):
            pb(pid, 'C18', f'section 8 : « Lot de la partie : aucun », alors que le découpage donne à la partie '
               f'{", ".join(lots_de(pid))}')
            lot = lots_de(pid)[0]
        else:
            sans_lot = True
            lot = None
    else:
        pb(pid, 'C18', 'section 8 : ligne « Lot de la partie : Lxx » absente (« Lot de la partie : aucun » pour une '
           'partie à qui le découpage ne donne aucun lot)')
        lot = (lots_de(pid) or [None])[0]
    if not sans_lot and (lot is None or lot not in ORDRE):
        pb(pid, 'C18', f'section 8 : lot de la partie inconnu ({lot})')
        return
    lignes8 = {}
    m8 = re.search(r'^### Noms pris et leur lot\n(.*?)(?=^#{2,3} |\Z)', sec8, re.M | re.S)
    if not m8 and any(p != pid for _, p in noms.values()):
        pb(pid, 'C18', 'section 8 : sous-section « ### Noms pris et leur lot » absente')
    if m8:
        for l in m8.group(1).split('\n'):
            mm = re.match(r'^- `([^`]+)` · ((?:L|CT)\d+)(?: · pour ((?:L|CT)\d+))? · (.+)$', l.strip())
            if l.strip().startswith('- ') and not mm:
                pb(pid, 'C18', f'section 8 : ligne mal formée : {l.strip()[:120]}')
            elif mm:
                lignes8[mm.group(1)] = (mm.group(2), mm.group(3), mm.group(4))
    tard_sans_ligne = []
    for nom, (sorte, prop) in sorted(noms.items()):
        if prop == pid:
            continue
        if nom not in lignes8:
            lp, src = lot_presume(nom, prop, tsv)
            if not sans_lot and lp in ORDRE and ORDRE[lp] > ORDRE[lot]:
                tard_sans_ligne.append(f'{nom} ({lp}, {src})')
            else:
                pb(pid, 'C18', f'section 8 : nom pris sans sa ligne de lot : {nom} (lot présumé {lp or "inconnu"}'
                   f'{", " + src if src else ""})')
            continue
        lt, pour, txt = lignes8[nom]
        ref = pour or lot
        if pour and pour not in lots_de(pid):
            pb(pid, 'C18', f'section 8 : {nom} « pour {pour} », lot qui n’est pas à la partie ({", ".join(lots_de(pid))})')
        r = REGISTRE.get(nom)
        if r and r[4].strip() and r[4].strip() != lt:
            pb(pid, 'C18', f'section 8 : {nom} au lot {lt}, {r[4]} au registre')
        if lt not in ORDRE or ref not in ORDRE:
            continue
        if ORDRE[lt] > ORDRE[ref]:
            if not re.search(rf'arrive avec {lt}\b', txt) or not re.search(r"d'ici là\s*,?\s*\S", txt):
                pb(pid, 'C18', f'section 8 : {nom} arrive avec {lt}, après {ref}, sans « arrive avec {lt} … ; '
                   f'd\'ici là … »')
        elif 'arrive avec' in txt:
            pb(pid, 'C18', f'section 8 : {nom} est au lot {lt}, avant ou avec {ref}, et dit pourtant « arrive avec »')
    if tard_sans_ligne:
        pb(pid, 'C18', f'{len(tard_sans_ligne)} nom(s) pris d’un lot plus tardif que {lot} (ordre de cahier/5 § 3.1) '
           f'sans « arrive avec Lxx ; d\'ici là … » : ' + ', '.join(tard_sans_ligne))


def controler_tables_ecrites(pid, main, annexes, noms):
    """C14 forme, C15 propriétaire de la table et de l'action, C16 étape numérotée, C17 niveau Cabinet."""
    textes = [('', main)] + annexes
    trouvees = []
    for suf, t in textes:
        for niv, titre, d, f in pc.sections(t):
            if re.match(r"(?i)tables (d'autres parties )?écrites", titre):
                trouvees.append((suf, titre, t[d:f]))
    if not trouvees:
        pb(pid, 'C14', 'section « Tables écrites » absente (« Aucune. » si la partie n’écrit aucune table d’une '
           'autre partie)')
        return
    if len(trouvees) > 1:
        pb(pid, 'C14', f'{len(trouvees)} sections « Tables écrites » : une seule')
    etapes = etapes_numerotees(main, annexes)
    for suf, titre, corps in trouvees:
        ou = aff(pid, suf)
        if titre != 'Tables écrites':
            pb(pid, 'C14', f'{ou} : titre « {titre} » au lieu de « Tables écrites »')
        if re.match(r'\s*Aucune\.', corps):
            continue
        rangs = []
        tabs = pc.tableaux_markdown(corps)
        if tabs:
            ent = tabs[0][1]
            if ent != ['Table', 'Partie propriétaire', 'Action appelée', 'Étapes']:
                pb(pid, 'C14', f'{ou} : tableau « Tables écrites » de colonnes « {" | ".join(ent)} » au lieu de '
                   f'« Table | Partie propriétaire | Action appelée | Étapes »')

            def col(*mots, sauf=()):
                for k, e in enumerate(ent):
                    if any(m in e for m in mots) and not any(x in e for x in sauf):
                        return k
                return None
            it, ip, ia, ie = col('Table'), col('Partie', sauf=('Action',)), col('Action'), col('Étape')
            for r in tabs[0][2]:
                def c(k):
                    return r[k] if k is not None and k < len(r) else ''
                rangs.append((c(it), c(ip), c(ia), c(ie) if ie is not None else None))
        else:
            puces = [l for l in corps.split('\n') if l.startswith('- ')]
            if not puces:
                pb(pid, 'C14', f'{ou} : « Tables écrites » ni tableau ni « Aucune. »')
                continue
            pb(pid, 'C14', f'{ou} : « Tables écrites » en liste à puces au lieu du tableau « Table | Partie '
               f'propriétaire | Action appelée | Étapes »')
            for l in puces:
                tete = l.split(' : ', 1)[0] if ' : ' in l else l
                tables = ' '.join(f'`{x}`' for x in re.findall(r'`([a-z][a-z0-9_]*)(?:\.[a-z0-9_]+)?`', tete))
                prop = (re.findall(r'`([a-z-]+/[a-z0-9-]+)`', l) or [''])[0]
                actions = ' '.join(f'`{x}`' for x in re.findall(r'`([A-Z][A-Za-z0-9]*)`', l))
                rangs.append((tables or tete[2:60], prop, actions, None))
        for t_cell, prop_cell, act_cell, etp_cell in rangs:
            nettoye = re.sub(r'\([^()]*\)', '', t_cell)
            tables = []
            for x in re.findall(r'`?([a-z][a-z0-9_]*)(?:\.[a-z0-9_]+)?`?', nettoye):
                if (x in PROPRIETAIRES or '_' in x) and x not in tables:
                    tables.append(x)
            if not tables:
                pb(pid, 'C15', f'{ou} : ligne sans table nommée : « {t_cell[:70]} »')
            prop_ecrit = (re.findall(r'([a-z-]+/[a-z0-9-]+)', prop_cell) or [''])[0]
            actions = re.findall(r'`([A-Za-z][A-Za-z0-9_]*)`', act_cell)
            if not actions:
                pb(pid, 'C15', f'{ou} : {", ".join(tables) or t_cell[:40]} : aucune action appelée nommée')
            for t in tables:
                if t not in PROPRIETAIRES:
                    pb(pid, 'C15', f'{ou} : table inconnue (ni au découpage, ni proposée) : {t}')
                    continue
                prop_t, niveau, _src = PROPRIETAIRES[t]
                if prop_ecrit and prop_ecrit != prop_t:
                    pb(pid, 'C15', f'{ou} : {t} dite à {prop_ecrit}, à {prop_t} au découpage')
                for a in actions:
                    pa = noms.get(a, (None, None))[1] or (REGISTRE.get(a) or [None] * 4)[3]
                    if pa is None:
                        pb(pid, 'C15', f'{ou} : action {a} absente de « Noms partagés » et du registre')
                    elif pa != prop_t:
                        pb(pid, 'C15', f'{ou} : {t} (à {prop_t}) écrite par {a}, action de {pa} : le propriétaire '
                           f'd’une action d’écriture est celui de la table')
                if niveau.startswith('Cabinet') and not pid.startswith('cabinet/') and 'client_societe_id' not in act_cell + t_cell:
                    pb(pid, 'C17', f'{ou} : {t}, table de niveau « {niveau} », écrite depuis une partie hors du cabinet '
                       f'(tables-de-la-base.md:39 ; seule exception, la ligne du cabinet que le client écrit, '
                       f'tables-de-la-base.md:53)')
            for a in actions:
                avec = [l for l in etapes if re.search(rf'\b{re.escape(a)}\b', l)]
                if not avec:
                    pb(pid, 'C16', f'{ou} : aucune étape numérotée n’appelle {a} ({", ".join(tables) or "?"})')
                elif etp_cell is not None:
                    nums = re.findall(r'\b(\d+)\b', etp_cell)
                    nums_avec = {re.match(r'^\s*(\d+)\.', l).group(1) for l in avec}
                    if nums and not set(nums) & nums_avec:
                        pb(pid, 'C16', f'{ou} : étape(s) {", ".join(nums)} de {a} : aucune ne le nomme')


def controler_droits(pid, main, annexes):
    """C19 : tableaux geste × rôle à colonnes de la liste fermée, sans variante (P+, P−)."""
    tableaux = []
    s5 = pc.section_principale(main, 5) or ''
    tableaux += [(aff(pid, ''), x) for x in pc.tableaux_markdown(s5)]
    for suf, t in annexes:
        for niv, titre, d, f in pc.sections(t):
            if re.search(r'(?i)droits|rôle', titre):
                tableaux += [(aff(pid, suf), x) for x in pc.tableaux_markdown(t[d:f])]
    vus = False
    for ou, (_, ent, _rangs) in tableaux:
        if ent[0] in ('Geste', 'Gestes', 'Bloc', 'Blocs'):
            vus = True
            hors = [c for c in ent[1:] if c not in pc.ROLES]
            if hors:
                pb(pid, 'C19', f'{ou} : tableau des droits « {ent[0]} » : colonne(s) hors de la liste fermée des rôles '
                   f'({", ".join(pc.ROLES)}) : {", ".join(hors)}')
        else:
            pb(pid, 'C19', f'{ou} : tableau de droits hors de la forme geste × rôle (première colonne « {ent[0]} »)')
    if not vus:
        if _pj.get(pid, {}).get('boutons'):
            pb(pid, 'C19', 'aucun tableau des droits geste × rôle (section 5 ou section « Droits » d’une annexe)')
        elif not re.search(r'Aucun geste\b', s5):
            pb(pid, 'C19', 'partie sans bouton au découpage : section 5 sans tableau geste × rôle ni « Aucun geste »')
    variantes = 0
    for _, t in [('', main)] + annexes:
        variantes += len(re.findall(r'(?<![\w])P[+−±](?![\w])', t))
    if variantes:
        pb(pid, 'C19', f'{variantes} variante(s) de rôle du type P+ ou P− : la condition va dans la cellule')


def contrats_attendus(pid, textes, noms):
    out = []
    for c, p, raison in CONTRATS:
        if p == pid:
            out.append((c, raison))
    totaux = sorted(t for t in tables_partie.get(pid, set()) if t.startswith('totaux_'))
    totaux += sorted(n for n, (s, p) in noms.items() if p == pid and s == 'table de totaux' and n not in totaux)
    if totaux:
        out.append(('TableDeTotaux', f'tables de totaux de la partie : {", ".join(totaux)}'))
    nb = sum(len(re.findall(r'(?i)\b(compteurs?|tuiles?)\b', t)) for _, t in textes)
    if nb and not any('Aucune liste à compteurs.' in t for _, t in textes):
        out.append(('CompteursDesListes', f'liste à compteurs (« compteur » ou « tuile » : {nb} fois)'))
    return out


def fournisseur_du_contrat(c):
    if c in REGISTRE:
        return REGISTRE[c][3]
    for f in glob.glob(f'{P}/sortie/*/*.noms.tsv'):
        for l in open(f, encoding='utf-8'):
            x = l.rstrip('\n').split('\t')
            if x[0] == c and len(x) > 3:
                return x[3]
    return None


def controler_contrats(pid, textes, noms):
    """C20 : une partie qui nourrit l'« À faire », une liste à compteurs ou une table de totaux prend le contrat."""
    nb = sum(len(re.findall(r'(?i)\b(compteurs?|tuiles?)\b', t)) for _, t in textes)
    if nb and any('Aucune liste à compteurs.' in t for _, t in textes) and 'CompteursDesListes' not in noms:
        av(pid, 'C20', f'« Aucune liste à compteurs. » écarte CompteursDesListes alors que « compteur » ou « tuile » '
           f'paraît {nb} fois : à vérifier à la relecture')
    for c, raison in contrats_attendus(pid, textes, noms):
        f = fournisseur_du_contrat(c)
        if f == pid:
            continue
        if c not in noms:
            pb(pid, 'C20', f'contrat commun {c} (de {f or "?"}) non pris dans « Noms partagés » : {raison}')
        elif noms[c][1] != f and f:
            pb(pid, 'C20', f'{c} pris à {noms[c][1]}, fourni par {f}')
    if not any(c == 'SourceDeLAFaire' for c, _ in contrats_attendus(pid, textes, noms)):
        n = sum(t.count('« À faire »') for _, t in textes)
        if n and 'SourceDeLAFaire' not in noms and fournisseur_du_contrat('SourceDeLAFaire') != pid:
            av(pid, 'C20', f'« À faire » nommé {n} fois sans que donnees/contrats-communs.tsv fasse de la partie une '
               'source de l’« À faire » : à vérifier dans commun/a-faire')


def controler_section9(pid, main):
    """C21 : chaque point de la section 9 : sorte, règle citée, recommandation, option (a) appliquée en attendant."""
    s9 = pc.section_principale(main, 9)
    if s9 is None:
        return
    corps = s9.strip()
    if re.match(r'Aucun\.', corps):
        return
    points = re.split(r'\n(?=\d+\. |- )', '\n' + corps)
    points = [x.strip() for x in points if re.match(r'(\d+\. |- )', x.strip())]
    if not points:
        pb(pid, 'C21', 'section 9 sans point numéroté ni « Aucun. »')
        return
    manques = {}
    for x in points:
        num = re.match(r'(\d+)\.', x)
        etiquette = num.group(1) if num else x[2:30]
        texte = re.sub(r'^(\d+\. |- )', '', x)
        m = []
        if not texte.startswith(tuple(s + ' :' for s in SORTES_9)):
            m.append('sorte (Question, Trou, Demande de changement, Décision annoncée)')
        if not any(c['forme'] == 'id' for c in citations(texte)):
            m.append('règle citée fichier.md:N')
        if 'Recommandation :' not in texte:
            m.append('« Recommandation : »')
        if '(a)' not in texte or 'appliquée en attendant' not in texte:
            m.append('« Option (a), appliquée en attendant »')
        for k in m:
            manques.setdefault(k, []).append(etiquette)
    for k, ets in manques.items():
        pb(pid, 'C21', f'section 9 : {len(ets)} point(s) sans {k} : {", ".join(ets[:25])}')


def controler_termes(pid, textes):
    """C22 termes retirés des règles ; C23 décision annoncée sans point en section 9 ; C24 conventions de la base."""
    for terme, regle, remplace in TERMES_RETIRES:
        ou = []
        for suf, t in textes:
            for k, l in enumerate(t.split('\n'), 1):
                if terme in l:
                    ou.append(f'{suf}:{k}')
        if ou:
            pb(pid, 'C22', f'« {terme} », retiré des règles ({regle} : {remplace}), écrit {len(ou)} fois : '
               + ', '.join(ou[:15]) + (' …' if len(ou) > 15 else ''))
    main = textes[0][1]
    s9 = pc.section_principale(main, 9) or ''
    for code, effet, declencheurs in DECISIONS:
        rx = re.compile(declencheurs)
        n = sum(len(rx.findall(t)) for _, t in textes)
        if not n:
            continue
        # un point compte pour cet effet s'il nomme la décision (son code, ou « Décision annoncée ») et parle de cet
        # effet-là (ses déclencheurs) : un point sur un autre effet de la même décision ne suffit pas
        points = [p for p in re.split(r'\n(?=\d+\. |- )', s9) if (code in p or 'Décision annoncée' in p) and rx.search(p)]
        if not points:
            pb(pid, 'C23', f'décision annoncée {code} ({effet[:160]}) : la partie en parle ({n} fois) sans point '
               f'« Décision annoncée » en section 9 qui dise ce qui changera')


def controler_base(pid, annexes, main):
    """C24 : conventions de la base réécrites ; instants sans précision dans les fiches de la partie."""
    for suf, t in [('', main)] + annexes:
        if pid in ('commun/tables-de-la-base', 'commun/securite-de-la-base'):
            break
        for niv, titre, d, f in pc.sections(t):
            if re.search(r'(?i)règles communes', titre):
                pb(pid, 'C24', f'{aff(pid, suf)} : section « {titre} » : les conventions de la base sont celles de '
                   'commun/tables-de-la-base et commun/securite-de-la-base, citées, jamais réécrites')
    sans = 0
    for suf, t in [('', main)] + annexes:
        for table, txs in fiches(pid, t).items():
            for tx in txs:
                sans += len(re.findall(r'timestamptz(?!\s*\(\d)', tx))
    if sans:
        pb(pid, 'C24', f'{sans} instant(s) `timestamptz` sans leur précision dans les fiches '
           '(tables-de-la-base.md:78)')


_textes_parties = {}


def texte_de_partie(pid):
    """Le texte de la partie pid et de ses annexes dans sortie/ ('' si elle n'est pas écrite)."""
    if pid not in _textes_parties:
        _textes_parties[pid] = '\n'.join(open(f, encoding='utf-8').read() for _, f in pc.fichiers_de_la_partie(P, pid))
    return _textes_parties[pid]


def colonnes_connues(table):
    """(source, colonnes) de la table : fiche de sa partie si elle est écrite, sinon cahier/2, sinon (None, None)."""
    prop = PROPRIETAIRES.get(table, ('', '', ''))[0]
    t = texte_de_partie(prop) if prop else ''
    if t:
        fi = pc.fiches(t, {table}).get(table)
        if fi:
            return f'fiche de {prop}', pc.colonnes_de_fiche('\n'.join(fi))
    c = pc.colonnes_du_cahier2(table)
    if c:
        return f'cahier/2/{table}.md', c
    return None, None


def controler_colonnes_lues(pid, annexes, main, noms):
    """C26 : colonnes lues d'une table d'une autre partie, entre accents graves, au nom exact de sa fiche. Chaque
    tableau est rangé sous son titre le plus proche : « Tables lues », « Tables d'autres parties lues » ou
    « Tables d'autres parties »."""
    for suf, t in [('', main)] + annexes:
        titres = [(m.start(), m.group(2)) for m in pc.RE_TITRE.finditer(t)]
        lignes_t = t.split('\n')
        debuts = [0]
        for l in lignes_t:
            debuts.append(debuts[-1] + len(l) + 1)
        for k0, ent, rangs in pc.tableaux_markdown(t):
            pos = debuts[k0 - 1]
            titre = next((ti for p0, ti in reversed(titres) if p0 < pos), '')
            if not re.search(r"(?i)^tables (d'autres parties )?lues$|^tables d'autres parties$", titre):
                continue
            if 'Table' not in ent:
                continue
            ic = next((k for k, e in enumerate(ent) if 'Colonnes' in e or 'Ce qui se lit' in e), None)
            if ic is None:
                pb(pid, 'C26', f'{aff(pid, suf)} : tableau « {titre} » sans colonne « Colonnes lues »')
                continue
            for r in rangs:
                if len(r) <= ic:
                    continue
                tables = [x for x in re.findall(r'`?([a-z][a-z0-9_]*)`?', re.sub(r'\([^()]*\)', '', r[ent.index('Table')]))
                          if x in PROPRIETAIRES and PROPRIETAIRES[x][0] != pid]
                if not tables:
                    continue
                cell = re.sub(r'\([^()]*\)', '', r[ic])
                lues = [x for x in re.findall(r'`([a-z][a-z0-9_]*)`', cell)
                        if x not in PROPRIETAIRES and x not in REGISTRE and x not in noms
                        and not x.startswith('piliqi_') and not re.search(r'_(idx|unique|uniq|cle|key|fk|pkey)$', x)]
                if not lues:
                    pb(pid, 'C26', f'{aff(pid, suf)} : {", ".join(tables)} : colonnes lues sans accents graves '
                       f'(« {r[ic][:60]} »)')
                    continue
                connues = {}
                for tb in tables:
                    src, cols = colonnes_connues(tb)
                    if cols:
                        connues[tb] = (src, cols)
                if not connues:
                    continue
                inconnues = [x for x in dict.fromkeys(lues) if not any(x in c for _, c in connues.values())]
                if inconnues:
                    pb(pid, 'C26', f'{aff(pid, suf)} : {", ".join(tables)} : colonne(s) lue(s) absente(s) de '
                       f'{" et ".join(s for s, _ in connues.values())} : {", ".join(inconnues)}')


def controler_gardes(pid, main, annexes, noms):
    """C16 (suite) : chaque garde prise (propriétaire, fonction, lien) a son étape numérotée et son test de
    concurrence."""
    etapes = etapes_numerotees(main, annexes)
    tout = [main] + [t for _, t in annexes]
    for n, (sorte, prop) in sorted(noms.items()):
        if not (sorte == 'garde' or n.startswith(('Garde', 'verrouiller_', 'lien_actif'))):
            continue
        if not any(re.search(rf'\b{re.escape(n)}\b', l) for l in etapes):
            pb(pid, 'C16', f'garde {n} sans étape numérotée qui l’appelle')
        vu = False
        for t in tout:
            for l in t.split('\n'):
                if n in l and 'oncurren' in l:
                    vu = True
            for niv, titre, d, f in pc.sections(t):
                if 'oncurrence' in titre and n in t[d:f]:
                    vu = True
        if not vu:
            pb(pid, 'C16', f'garde {n} sans test de concurrence qui la nomme')


def controler_annexes(pid, annexes, main):
    """C27 plan fixé des annexes ; C28 index de la partie sans EXPLAIN."""
    sufs = [s for s, _ in annexes]
    for suf, t in annexes:
        for niv, titre, d, f in pc.sections(t):
            if niv > 3:
                continue
            if re.search(r'(?i)\btests?\b', titre):
                serveur = re.search(r'(?i)serveur|actions|base|concurrence|totaux|lectures|périodes|montants', titre)
                navigateur = re.search(r'(?i)navigateur|browser', titre)
                if suf.startswith('ecrans') and serveur and not navigateur:
                    pb(pid, 'C27', f'{aff(pid, suf)} : « {titre} » : les tests du serveur vont dans une annexe '
                       '.donnees-N (paths tests/Feature, tests/Unit)')
                if suf.startswith('donnees') and navigateur:
                    pb(pid, 'C27', f'{aff(pid, suf)} : « {titre} » : les tests en navigateur vont dans une annexe .ecrans-N')
                if suf == 'ecrans' and 'ecrans-2' in sufs:
                    pb(pid, 'C27', f'{aff(pid, suf)} : « {titre} » : .ecrans porte les écrans et les droits, les tests '
                       'vont dans .ecrans-N')
                if suf == 'donnees' and 'donnees-2' in sufs:
                    pb(pid, 'C27', f'{aff(pid, suf)} : « {titre} » : .donnees porte les tables, les tests vont dans '
                       '.donnees-N')
            elif suf == 'donnees' and 'donnees-2' in sufs and re.search(r'(?i)^index|index (à demander|demandés)|EXPLAIN', titre):
                pb(pid, 'C27', f'{aff(pid, suf)} : « {titre} » : index et lectures vont dans .donnees-N')
    tout = main + '\n'.join(t for _, t in annexes)
    index_fiches = set()
    for tx in fiches(pid, tout).values():
        index_fiches |= set(re.findall(r'\b([a-z][a-z0-9_]*_idx)\b', '\n'.join(tx)))
    if not index_fiches:
        return
    couverts = set()
    for _, t in [('', main)] + annexes:
        for _k0, ent, rangs in pc.tableaux_markdown(t):
            ie = next((k for k, e in enumerate(ent) if 'EXPLAIN' in e), None)
            if ie is None:
                continue
            for r in rangs:
                if ie < len(r) and r[ie].strip() not in ('', '—', '-'):
                    couverts |= set(re.findall(r'\b([a-z][a-z0-9_]*_idx)\b', ' '.join(r[:ie])))
    manquants = sorted(index_fiches - couverts)
    if manquants:
        pb(pid, 'C28', f'{len(manquants)} index des fiches sans leur ligne remplie dans un tableau à colonne « EXPLAIN » '
           '(EXPLAIN de la lecture d’écran, ou « clé : … », « lecture de la nuit : … ») : '
           + ', '.join(manquants[:20]) + (' …' if len(manquants) > 20 else ''))


def controler_index_demandes(pid):
    """C25 : index et unicités que d'autres parties demandent à celle-ci, non conformes à sa fiche ; pour une
    partie propriétaire d'au moins une table, sans le registre des index demandés, le contrôle ne peut pas se
    faire, ce qui est un problème ; une partie sans table ne reçoit aucune demande d'index."""
    if not any(prop == pid for prop, _niv, _src in PROPRIETAIRES.values()):
        return
    if not os.path.exists(CHEMIN_INDEX_DEMANDES):
        pb(pid, 'C25', f'registre des index demandés absent ({os.path.relpath(CHEMIN_INDEX_DEMANDES, P)}) : C25 non '
           'contrôlé ; passer la fusion (outils/fusionner_propositions.py --ecrire) avant la porte')
        return
    for x in INDEX_DEMANDES:
        if x[2] == pid and x[5] != 'conforme':
            pb(pid, 'C25', f'{x[0]} sur {x[1]}, demandé par {x[3]} : {x[5]}')


def lignes_otees(brut):
    """Autant de fins de ligne que sans_entete en ôte du début de brut (en-tête YAML et lignes vides qui le suivent ;
    '' sans en-tête). Mises devant le texte sans en-tête, elles rendent à chaque ligne son numéro dans le fichier de
    sortie/ : un lieu fichier.md:N que donne la porte (C11, C12, C22) est la ligne N de ce fichier, en-tête compris."""
    return '\n' * brut[:len(brut) - len(sans_entete(brut))].count('\n')


# ---------------------------------------------------------------- assemblage et porte d'une partie
def assembler(pid):
    esp, nom = pid.split('/', 1)
    md = f'{P}/sortie/{esp}/{nom}.md'
    js = f'{P}/sortie/{esp}/{nom}.regles.json'
    if pid not in _pj:
        pb(pid, 'C01', 'partie inconnue du découpage (donnees/parties.json)')
    if not os.path.exists(md):
        pb(pid, 'C01', f'fichier absent ({md})')
        return None, None
    brut = open(md, encoding='utf-8').read()
    if brut.count(MARQUE) != 1:
        pb(pid, 'C01', f'la marque {MARQUE} doit paraître une fois dans la section 2 (trouvée {brut.count(MARQUE)})')
        return None, None
    principal = sans_entete(brut)
    bruts_annexes = [(suf, open(f, encoding='utf-8').read()) for suf, f in pc.fichiers_de_la_partie(P, pid) if suf]
    annexes_sortie = [(suf, sans_entete(b)) for suf, b in bruts_annexes]
    # commit des règles
    mc = RE_COMMIT.search(principal)
    commit = None
    commit_aff = 'non noté'
    if mc:
        commit = mc.group(1)
        commit_aff = commit
        if not pc.commit_connu(commit):
            pb(pid, 'C10', f'commit des règles inconnu de git : {commit}')
            commit = None
    else:
        pb(pid, 'C10', 'commit des règles non noté (ligne « Règles au commit : `<sha>`. » sous le titre)')
        if COMMIT_SUPPOSE:
            commit = COMMIT_SUPPOSE
            commit_aff = f'non noté, supposé {COMMIT_SUPPOSE} pour l’essai'
            av(pid, 'C10', f'commit des règles supposé : {COMMIT_SUPPOSE} (--commit-suppose)')
    # règles de la partie
    attendues = [i for i, p in partie_de.items() if p == pid]
    groupes = json.load(open(js, encoding='utf-8')) if os.path.exists(js) else []
    if attendues and not groupes:
        pb(pid, 'C02', f'{len(attendues)} lignes de règles à placer, mais {js} est absent ou vide')
    vues = []
    for g in groupes:
        vues += g.get('ids', [])
    for i in sorted({i for i in vues if vues.count(i) > 1}):
        pb(pid, 'C02', f'ligne placée deux fois : {i}')
    for i in sorted(set(attendues) - set(vues), key=lambda x: (x.rsplit(':', 1)[0], int(x.rsplit(':', 1)[1]))):
        pb(pid, 'C02', f'ligne de la partie non placée : {i}')
    for i in sorted(set(vues) - set(attendues)):
        pb(pid, 'C02', f'ligne d’une autre partie ({partie_de.get(i, "inconnue")}) placée ici : {i}')
    a_recopier = {}
    for g in groupes:
        ids = g.get('ids', [])
        for k, i in enumerate(ids):
            m = parent(i)
            if m is None:
                continue
            if partie_de.get(m) != pid:
                cas = separation_permise(m, pid)
                if cas is None:
                    pb(pid, 'C02', f'la sous-puce {i} est ici, sa ligne mère {m} est dans {partie_de.get(m, "aucune partie")}, '
                       'que la partie ne lit pas (ni mère-titre, ni commun nommé, ni renvoi)')
                elif cas == 'd':
                    a_recopier.setdefault(m, i)
                continue
            if m not in ids[:k]:
                pb(pid, 'C02', f'la sous-puce {i} n’est pas placée après sa ligne mère {m} dans « {g.get("sous_titre", "")} »')
    for m in _pj.get(pid, {}).get('meres_en_renvoi', []):
        if m not in a_recopier:
            pb(pid, 'C02', f'mère en renvoi {m} sans sous-puce séparée dans la partie')
    bloc = []
    recopiees = set()
    for g in groupes:
        st = g.get('sous_titre', '').strip()
        if st:
            bloc.append(f'### {st}\n')
        for i in g.get('ids', []):
            m = parent(i)
            if m in a_recopier and m not in recopiees:
                bloc.append(texte_actuel(pid, m))
                recopiees.add(m)
                av(pid, 'C02', f'mère {m} ({partie_de.get(m, "")}) recopiée en tête de sa sous-puce {i}')
            bloc.append(texte_actuel(pid, i))
        bloc.append('')
    # contrôles du texte écrit par l'agent (avant le remplacement de la marque) ; chaque texte reprend en tête, en
    # lignes vides, les lignes de son en-tête (lignes_otees) : les lieux de C11, C12 et C22 sont ceux de sortie/
    textes = ([(f'{nom}.md', lignes_otees(brut) + principal)]
              + [(f'{nom}.{suf}.md', lignes_otees(b) + sans_entete(b)) for suf, b in bruts_annexes])
    formes = controler_citations(pid, textes, commit, vues)
    sec9 = pc.section_principale(principal, 9)
    noms, tsv = controler_noms(pid, principal, sec9)
    for n in ('## 1.', '## 2.', '## 3.', '## 4.', '## 5.', '## 6.', '## 7.', '## 8.', '## 9.'):
        if not re.search('^' + re.escape(n), principal, re.M):
            pb(pid, 'C09', f'section « {n} » absente')
    s4 = pc.section_principale(principal, 4) or ''
    for st in SOUS_TITRES_4:
        if not re.search('^' + re.escape(st) + r'\s*$', s4, re.M):
            pb(pid, 'C09', f'section 4 : sous-titre « {st} » absent')
    controler_lots(pid, principal, noms, tsv)
    controler_tables_ecrites(pid, principal, annexes_sortie, noms)
    controler_droits(pid, principal, annexes_sortie)
    controler_contrats(pid, textes, noms)
    controler_section9(pid, principal)
    controler_termes(pid, textes)
    controler_base(pid, annexes_sortie, principal)
    controler_index_demandes(pid)
    controler_colonnes_lues(pid, annexes_sortie, principal, noms)
    controler_gardes(pid, principal, annexes_sortie, noms)
    controler_annexes(pid, annexes_sortie, principal)
    # assemblage
    non_resolues = []
    corps = principal
    if EN_BLOCS:
        corps = reecrire_citations(pid, corps, commit, non_resolues)
    chemins_partie = list(_pj.get(pid, {}).get('paths', []))
    if not chemins_partie:
        pb(pid, 'C03', 'aucun path dans le découpage')
    ecrits = re.findall(r'^\s+-\s+"([^"]+)"', brut.split('\n---', 1)[0], re.M) if brut.startswith('---') else []
    if set(ecrits) != set(chemins_partie):
        av(pid, 'C03', 'paths du fichier remplacés par ceux du découpage')
    corps = entete(chemins_partie) + lire_aussi(pid, corps)
    texte = corps.replace(MARQUE, '\n'.join(bloc).rstrip('\n'))
    sortie_fichiers = {f'{nom}.md': texte}
    if len(texte) >= LIMITE:
        pb(pid, 'C04', f'{len(texte)} caractères assemblés, limite {LIMITE} (mettre écrans ou données en annexe)')
    elif len(texte) > CIBLE:
        taille_regles = len('\n'.join(bloc))
        remede = (f' ; les règles seules font {taille_regles} caractères, au-dessus de la cible, et ne vont pas en '
                  'annexe : partager la partie en deux dans le découpage' if taille_regles > CIBLE else '')
        pb(pid, 'C04', f'{len(texte)} caractères assemblés, cible {CIBLE} ({VISEE} moins une marge de {MARGE})'
           + remede)
    annexes = [suf for suf, _ in annexes_sortie]
    vues_tables = {}
    for t_, tx in fiches(pid, sans_entete(texte)).items():
        vues_tables.setdefault(t_, []).extend(['principal'] * len(tx))
    for suf, corps_a in annexes_sortie:
        if '-' in suf and suf.split('-')[0] not in annexes:
            pb(pid, 'C05', f'annexe {suf} sans sa première annexe {suf.split("-")[0]}')
        fa = fiches(pid, corps_a) if suf.startswith('donnees') else {}
        if not suf.startswith('donnees') and fiches(pid, corps_a):
            pb(pid, 'C05', f'annexe {suf} : une fiche de table va dans une annexe donnees')
        for t_, tx in fa.items():
            vues_tables.setdefault(t_, []).extend([suf] * len(tx))
        chemins = chemins_annexe(pid, suf, chemins_partie, fa)
        if not chemins:
            pb(pid, 'C05', f'annexe {suf} sans chemin tiré de la partie')
        for ch in chemins:
            bon = ((ch.startswith(('database/', 'app/Models/', 'tests/Feature/', 'tests/Unit/'))
                    or re.match(r'app/Domain/[^/]+/Models/', ch)) if suf.startswith('donnees')
                   else ch.startswith(('app/Filament/', 'resources/views/', 'tests/Browser/')))
            if not bon:
                pb(pid, 'C05', f'annexe {suf}, chemin hors de son domaine : {ch}')
        ca = reecrire_citations(pid, corps_a, commit, non_resolues) if EN_BLOCS else corps_a
        t = entete(chemins) + ca
        sortie_fichiers[f'{nom}.{suf}.md'] = t
        if len(t) >= LIMITE:
            pb(pid, 'C04', f'annexe {suf} de {len(t)} caractères, limite {LIMITE}')
        elif len(t) > CIBLE:
            pb(pid, 'C04', f'annexe {suf} de {len(t)} caractères, cible {CIBLE} ({VISEE} moins une marge de {MARGE})')
        if f'{nom}.{suf}.md' not in texte:
            pb(pid, 'C05', f'l’annexe {nom}.{suf}.md n’est pas nommée dans le fichier principal')
    for t_, textes_f in fiches(pid, sans_entete(texte)).items():
        if not any(RE_MODELE.search(tx) for tx in textes_f):
            pb(pid, 'C06', f'fiche de {t_} sans sa ligne « Modèle : `Nom` »')
    for t_ in sorted(tables_partie.get(pid, set())):
        if t_ not in vues_tables:
            pb(pid, 'C06', f'table {t_} sans sa fiche (titre « ### {t_} »)')
        elif len(vues_tables[t_]) > 1:
            pb(pid, 'C06', f'table {t_} décrite {len(vues_tables[t_])} fois ({", ".join(vues_tables[t_])})')
    if EN_BLOCS:
        if non_resolues:
            uniques = list(dict.fromkeys(non_resolues))
            av(pid, 'C11', f'{len(non_resolues)} citation(s) non réécrite(s) en « partie, bloc » ({len(uniques)} '
               'règle(s) distincte(s)) : ' + ' ; '.join(uniques[:20]) + (' …' if len(uniques) > 20 else ''))
    if not PORTE_SEULE:
        os.makedirs(f'{VERS}/{esp}', exist_ok=True)
        for nf, t in sortie_fichiers.items():
            open(f'{VERS}/{esp}/{nf}', 'w', encoding='utf-8').write(t)
    return {'taille': len(texte), 'commit': commit_aff, 'formes': formes,
            'annexes': {k: len(v) for k, v in sortie_fichiers.items() if k != f'{nom}.md'}}, sortie_fichiers


# ---------------------------------------------------------------- course
cibles = pc.arguments_libres(ARGV, OPTS_VALEUR)
if not cibles:
    cibles = []
    for f in sorted(glob.glob(f'{P}/sortie/*/*.md')):
        base = os.path.basename(f)[:-3]
        if re.search(r'\.(ecrans|donnees)(-\d+)?$|\.(relecture|corrections)(-\d+)?$', base):
            continue
        if '.' in base:
            print(f'AVIS\tfichier de travail ignoré (ni partie ni annexe) : {os.path.relpath(f, P)}')
            continue
        cibles.append(os.path.relpath(f, f'{P}/sortie')[:-3])
infos = {}
for pid in cibles:
    infos[pid], _ = assembler(pid)


def ecrire_porte(pid):
    i = infos.get(pid) or {}
    pbs, avs = problemes.get(pid, []), avis.get(pid, [])
    lignes_p = [f'{pid} : {len(pbs)} problème(s) ; {len(avs)} avis ; règles au commit : {i.get("commit", "?")} ; '
                f'taille assemblée : {i.get("taille", "?")} (cible {CIBLE}, limite {LIMITE})']
    if i.get('annexes'):
        lignes_p.append('annexes : ' + ', '.join(f'{k} {v}' for k, v in i['annexes'].items()))
    if i.get('formes'):
        lignes_p.append('citations : ' + ', '.join(f'{k} {v}' for k, v in sorted(i['formes'].items())))
    par_code = {}
    for m in pbs:
        c = m[1:4]
        par_code[c] = par_code.get(c, 0) + 1
    if par_code:
        lignes_p.append('problèmes par contrôle : ' + ', '.join(f'{k} {v}' for k, v in sorted(par_code.items())))
    lignes_p += ['PROBLÈME\t' + m for m in pbs] + ['AVIS\t' + m for m in avs]
    esp, nom = pid.split('/', 1)
    t = '\n'.join(lignes_p) + '\n'
    open(f'{P}/donnees/porte-{esp}-{nom}.txt', 'w', encoding='utf-8').write(t)
    return t


total_pb = sum(len(problemes.get(p, [])) for p in cibles)
total_av = sum(len(avis.get(p, [])) for p in cibles)
morceaux = [f'{len(cibles)} partie(s) ; {total_pb} problème(s) ; {total_av} avis'
            + (' ; porte seule, rien d’assemblé' if PORTE_SEULE else f' ; assemblées dans {VERS}')]
for pid in cibles:
    morceaux.append(ecrire_porte(pid))
for pid in sorted(set(problemes) - set(cibles)):
    morceaux.append('\n'.join(['PROBLÈME\t' + m for m in problemes[pid]]))
porte = '\n'.join(morceaux)
open(f'{P}/donnees/porte-assemblage.txt', 'w', encoding='utf-8').write(porte + '\n')
print(porte)
sys.exit(1 if total_pb else 0)

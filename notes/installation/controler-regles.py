#!/usr/bin/env python3
"""python3 -I controler-regles.py [dossier du dépôt] [dossier du cahier]
Contrôle les fichiers des parties (.claude/rules/<espace>/<partie>.md) : 0 défaut attendu avant chaque commit des règles.
- chaque règle porte un numéro, une seule fois dans tout .claude/rules ; aucune puce de « ## Règles » n'en est privée, hors une ligne mère citée ;
- chaque numéro cité (règles, CLAUDE.md, feuille de route, index, cahier) existe ; chaque code est dans .claude/parties.md ;
- chaque partie, chaque table et chaque suite citée existe ; chaque fichier de règles cité par son nom existe, et aucune règle n'est citée par son numéro de ligne ;
- chaque réponse de l'aide (cahier/9-site-public/questions-de-l-aide.json) porte les numéros des règles qui la prouvent, et ils existent ;
- chaque réponse de l'aide du logiciel (cahier/10-aide-du-logiciel/questions.json) de même, et chaque bouton qui enregistre a sa réponse ou la raison de son absence (ECR114, ECR117) ;
- chaque fichier a ses `paths`, un seul titre, et reste sous 40 000 caractères ; chaque partie est dans l'index (.claude/parties.md), chaque commun dans CLAUDE.md."""
import glob, os, re, sys
D = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else '.') + '/'; C = os.path.abspath(sys.argv[2]) + '/' if len(sys.argv) > 2 else None
R = D + '.claude/rules/'; ESP = 'acces|etablissement|societe|cabinet|editeur|site-public|commun'; F = {}; d = []
lire = lambda f: open(f, encoding='utf-8').read()
for f in sorted(glob.glob(R + '*/*.md')):
    q = os.path.relpath(f, R)[:-3]
    if not q.startswith('laravel-boost/'): F[q] = lire(f)
index = lire(D + '.claude/parties.md'); sommaire = lire(D + 'CLAUDE.md'); codes = set(re.findall(r'^\| ([A-Z]{3}) \|', index, re.M)); ids = {}; ID = r'[A-Z]{3}\d+'
REGLE = re.compile(r'^ *(?:- |\d+\. )?\[(' + ID + r')\] |^### .*?\[(' + ID + r')\]')
for q, s in F.items():
    if not re.match(r'---\npaths:\n(  - "[^"]+"\n)+---\n', s): d.append(f'{q} : `paths` absents')
    if len(s) >= 40000: d.append(f'{q} : {len(s)} caractères')
    if len(re.findall(r'^# ', s, re.M)) != 1: d.append(f'{q} : un seul titre attendu')
    if '.' not in q and f'`{q}`' not in index + sommaire: d.append(f'{q} : absent de l’index')
    regles = s.split('\n## Règles\n', 1)[1] if '\n## Règles\n' in s else ''
    for l in regles.split('\n'):
        for m in re.finditer(r'\[(' + ID + r')\]', l) if l.startswith('### ') else filter(None, [REGLE.match(l)]):
            k = m[1] or m[2]; ids.setdefault(k, []).append(q)
        if re.match(r' *(- |\d+\. )', l) and not REGLE.match(l) and not re.search(r'(\(' + ID + r'\)|»|[\w)]) :$', l): d.append(f'{q} : puce sans numéro « {l.strip()[:80]} »')
for k, v in ids.items():
    if len(v) > 1: d.append(f'{k} : écrit {len(v)} fois ({", ".join(v)})')
    if k[:3] not in codes: d.append(f'{k} : code absent de .claude/parties.md')
tables = set(os.path.basename(f)[:-3] for f in glob.glob(C + '2-base-de-donnees/**/*.md', recursive=True)) if C else set()
textes = {'.claude/rules/' + q: s for q, s in F.items()}
for f in ['CLAUDE.md', '.claude/feuille-de-route.md', '.claude/parties.md']: textes[f] = lire(D + f)
if C:
    for f in glob.glob(C + '**/*.md', recursive=True):
        r = os.path.relpath(f, C)
        if not r.startswith(('6-', '7-')): textes['cahier/' + r] = lire(f)
CIT = re.compile(r'(?<![\w-])(' + '|'.join(sorted(codes)) + r')(\d+)((?:-\d+)?(?:(?:, ?| et |/|; ?)\d+(?:-\d+)?(?![\w%€]| [%€a-zé]))*)(?![\w])')
FICHIER = re.compile(r'(?<![\w<>*/.-])((?:\.claude/rules/)?(?:(?:' + ESP + r')/)?[a-z][a-z0-9-]*[a-z0-9](?:\.(?:ecrans|regles-\d))?)\.md\b'); LIGNE = re.compile(r'[a-z]\.md`?(?: l\. |:)\d+')
connus = {q.rsplit('/', 1)[-1] for q in F} | {os.path.basename(f)[:-3] for f in glob.glob(D + '.claude/**/*.md', recursive=True)} | {os.path.basename(f)[:-3] for f in glob.glob(os.path.join(C or D + '.claude/', '**/*.md'), recursive=True) if '2-base' not in f}
for t, s in textes.items():
    corps = s.split('\n---\n', 1)[-1] if t.startswith('.claude/rules/') else s
    for m in CIT.finditer(corps):
        for a, b in re.findall(r'(\d+)(?:-(\d+))?', m[2] + m[3]):
            for n in filter(None, (a, b)):
                if m[1] + n not in ids: d.append(f'{t} : {m[1]}{n} n’existe pas')
    for m in re.finditer(r'(?<![\w/.-])((?:' + ESP + r')/[a-z][a-z0-9-]+(?:\.(?:ecrans|regles-\d))?)(?![\w/-])', corps):
        if m[1] not in F and not re.match(r'(cabinet|societe|editeur)/(expert|clients?|établ)', m[1]) and corps[m.start() - 1:m.start()] == '`': d.append(f'{t} : partie inconnue {m[1]}')
    if not re.match(r'cahier/([28]|9-site-public/idees)', t):
        for m in FICHIER.finditer(corps):
            n = m[1].rsplit('/', 1)[-1]
            if n not in connus: d.append(f'{t} : fichier de règles inconnu {m[1]}.md')
        for m in LIGNE.finditer(corps): d.append(f'{t} : règle citée par sa ligne « {corps[max(0, m.start() - 40):m.end()]} »'.replace('\n', ' '))
    if t.startswith('.claude/rules/') and C and '\n## Tables\n' in corps:
        for x in re.findall(r'^- `([a-z0-9_]+)`', corps.split('\n## Tables\n')[1].split('\n## ')[0], re.M):
            if x not in tables: d.append(f'{t} : table sans fiche {x}')
AIDE = (C or '') + '9-site-public/questions-de-l-aide.json'
if C and os.path.exists(AIDE):
    import json
    for x in json.load(open(AIDE, encoding='utf-8'))['questions']:
        for k in x['regles']:
            if k not in ids: d.append(f'réponse de l’aide « {x["id"]} » : {k} n’existe pas')
        if not x['regles']: d.append(f'réponse de l’aide « {x["id"]} » : aucune règle')
LOGICIEL = (C or '') + '10-aide-du-logiciel/questions.json'
if C and os.path.exists(LOGICIEL):
    import json
    A = json.load(open(LOGICIEL, encoding='utf-8')); net = lambda x: re.sub(r'\s+', ' ', re.sub('[«»\u00a0\u202f]', ' ', x).replace('’', "'")).strip().lower(); dits = {}; vus = set()
    for p, m in A['boutons_sans_reponse'].items(): dits.setdefault(p, set()).update(net(b) for b, r in m.items() if r)
    SOCIETE = set(map(net, ('Abonnement', 'Achats et dépenses', 'Associés et dividendes', 'Balance', 'Banque', 'Clôture de l’exercice', 'Comptes', 'Contrôles', 'Écritures', 'Établissements', 'Facture électronique', 'Fichier des écritures', 'Grand livre', 'Identité', 'Immobilisations', 'Impôts et taxes', 'Intégrations', 'Journal d’audit', 'Lettrage', 'Livre des recettes', 'Mon expert-comptable', 'Paramètres fiscaux', 'Recettes', 'Registre des achats', 'Rémunérations', 'Stock et occasions', 'Tenue de l’exercice', 'Trésorerie', 'TVA', 'Vérification', 'Échanges')))
    for x in A['questions']:
        n = f'aide du logiciel « {x["id"]} »'; t = ' '.join([x['question'], *x['reponse'], *x['etapes']]); dits.setdefault(x['partie'], set()).update(map(net, x['boutons']))
        if x['id'] in vus: d.append(f'{n} : identifiant écrit deux fois')
        vus.add(x['id'])
        if not x['regles']: d.append(f'{n} : aucune règle')
        d += [f'{n} : {k} n’existe pas' for k in x['regles'] if k not in ids]
        if x['partie'] not in F: d.append(f'{n} : partie inconnue {x["partie"]}')
        if x['espace'] in ('etablissement', 'tous'):
            if re.search(r'autres? établissements?|(?:vos|chaque|plusieurs) établissements?|espace de la société', t, re.I): d.append(f'{n} : parle d’un autre établissement ou de la société (ECR114)')
            d += [f'{n} : mène à « {k} », une page de la société (ECR114)' for k in re.findall(r'«\s*(.+?)\s*»', t) if net(k) in SOCIETE]
    for q, s in F.items():
        m = re.search(r'\n## Boutons qui enregistrent\n(.*?)(?=\n##|\Z)', s, re.S)
        if m and '.' not in q and q.startswith(('acces/', 'etablissement/', 'societe/')) and q != 'acces/demonstration':
            for b, fond in re.findall(r'^\| (.+?) \| [^|]*\|( (?:Bouton|Carte) de la page du fond)?', m[1], re.M):
                if b not in ('Bouton', '---') and not fond and net(b) not in dits.get(q, ()): d.append(f'aide du logiciel : {q}, bouton « {b} » sans réponse (ECR117)')
d = sorted(set(d)); print('\n'.join(d[:60])); print(f'{len(F)} fichiers, {len(ids)} règles numérotées, {len(textes)} textes lus, {len(d)} défaut(s)'); sys.exit(bool(d))

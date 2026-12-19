# Vérifie la passe de consolidation des règles.
# usage : python3 -I verifier.py [fichier.md ...]   (sans argument : tous les journaux rendus)
import json, os, re, sys, unicodedata

DEPOT = '/tmp/claude-0/s/776445562285/scratchpad/consolidation/anciens-23c780f5/'
R = '/tmp/claude-0/s/776445562285/scratchpad/'
NOUV = R + 'consolidation/nouveau/'
JOUR = R + 'consolidation/journal/'
SYN = json.load(open(R + 'audit-regles/synthese.json', encoding='utf-8'))
APPLIQUEES = {'option-a', 'loi-fausse', 'editeur'}
CIBLES = {}
for s in SYN:
    for o in s['ou']:
        CIBLES.setdefault(s['id'], {}).setdefault(o['fichier'], set()).add(o.get('ligne'))
CLASSE = {s['id']: s['classe'] for s in SYN}
HORS = {'H1': 'charges-et-tva.md', 'H2': 'documents-de-vente.md'}


def ancien_chemin(f):
    if f == 'CLAUDE.md':
        return DEPOT + 'CLAUDE.md'
    if f == 'feuille-de-route.md':
        return DEPOT + '.claude/feuille-de-route.md'
    return DEPOT + '.claude/rules/' + f


def lignes(p):
    with open(p, encoding='utf-8') as fh:
        t = fh.read()
    return t.split('\n')[:-1] if t.endswith('\n') else t.split('\n')


def norm(t):
    t = unicodedata.normalize('NFC', t).replace('\u2019', "'").replace('\u202f', ' ').replace('\u00a0', ' ')
    return re.sub(r'\s+', ' ', t).strip().lower()


def taille(p):
    with open(p, encoding='utf-8') as fh:
        return len(fh.read())


erreurs, alertes = [], []
journaux = sorted(f[:-5] for f in os.listdir(JOUR) if f.endswith('.json')) if os.path.isdir(JOUR) else []
if sys.argv[1:]:
    journaux = [f for f in journaux if f in sys.argv[1:]]
nouveaux_lus = {}


def nouveau(f):
    if f not in nouveaux_lus:
        p = NOUV + f
        nouveaux_lus[f] = lignes(p) if os.path.exists(p) else None
    return nouveaux_lus[f]


appliques = {}
for f in journaux:
    j = json.load(open(JOUR + f + '.json', encoding='utf-8'))
    if os.path.exists(ancien_chemin(f)):
        vieux = lignes(ancien_chemin(f))
    else:
        vieux = []
        if j.get('anciennes'):
            erreurs.append(f'{f} : fichier neuf (sans original) dont le journal cite des anciennes lignes')
    vus = {}
    reclames = {}
    for e in j.get('anciennes', []):
        n = e['ligne']
        if n in vus:
            erreurs.append(f'{f} : ancienne l. {n} deux fois dans le journal')
        vus[n] = e
        et = e['etat']
        dest = e.get('nouvelle')
        for s in e.get('S', []) or []:
            appliques.setdefault(s, set()).add(f)
        if et in ('inchangée', 'déplacée'):
            if not dest:
                erreurs.append(f'{f} l. {n} : {et} sans « nouvelle »'); continue
            df, dl = dest.rsplit(':', 1); dl = int(dl)
            nv = nouveau(df)
            if nv is None:
                erreurs.append(f'{f} l. {n} : fichier nouveau absent {df}'); continue
            if dl < 1 or dl > len(nv) or nv[dl - 1] != vieux[n - 1]:
                erreurs.append(f'{f} l. {n} : dite {et}, texte différent en {dest}')
            reclames.setdefault((df, dl), []).append(f'{f}:{n}')
        elif et in ('réécrite', 'supprimée'):
            S = e.get('S') or []
            if not S and not (et == 'supprimée' and dest):
                erreurs.append(f'{f} l. {n} : {et} sans élément S')
            for s in S:
                if s in ('citation', 'partage') or s in HORS:
                    continue
                if s not in CLASSE:
                    erreurs.append(f'{f} l. {n} : élément inconnu {s}')
                elif CLASSE[s] not in APPLIQUEES:
                    erreurs.append(f'{f} l. {n} : {s} est de classe {CLASSE[s]}, à ne pas appliquer')
                elif f not in CIBLES.get(s, {}) and not (f in ('abonnements.md', 'abonnements-formules.md') and ({'abonnements.md', 'abonnements-formules.md'} & set(CIBLES.get(s, {})))):
                    alertes.append(f'{f} l. {n} : {s} ne vise pas ce fichier dans la synthèse')
            if et == 'réécrite':
                if not dest:
                    erreurs.append(f'{f} l. {n} : réécrite sans « nouvelle »'); continue
                df, dl = dest.rsplit(':', 1); dl = int(dl)
                reclames.setdefault((df, dl), []).append(f'{f}:{n}')
        else:
            erreurs.append(f'{f} l. {n} : état inconnu « {et} »')
    manque = [n for n in range(1, len(vieux) + 1) if n not in vus]
    if manque:
        erreurs.append(f'{f} : {len(manque)} anciennes lignes absentes du journal (ex. {manque[:5]})')
    for e in j.get('nouvelles_sans_ancienne', []):
        df, dl = e['nouvelle'].rsplit(':', 1)
        reclames.setdefault((df, int(dl)), []).append('ajout ' + ','.join(e.get('S', [])))
        for s in e.get('S', []) or []:
            appliques.setdefault(s, set()).add(f)
    j['_reclames'] = reclames
    appliques.setdefault('_journaux', set()).add(f)
    globals().setdefault('TOUT_RECLAME', {}).update(reclames)

# chaque ligne de chaque nouveau fichier est réclamée une fois
RECL = globals().get('TOUT_RECLAME', {})
for df in sorted({k[0] for k in RECL}):
    nv = nouveau(df)
    if nv is None:
        continue
    for i in range(1, len(nv) + 1):
        r = RECL.get((df, i))
        if not r:
            erreurs.append(f'{df} l. {i} (nouvelle) : sans origine dans les journaux')

# chaque nouveau fichier a un journal qui le réclame (hors lois-a-relire.md, neuf)
for df in sorted(os.listdir(NOUV)) if os.path.isdir(NOUV) else []:
    if df.endswith('.md') and df != 'lois-a-relire.md' and df not in {k[0] for k in RECL}:
        alertes.append(f'{df} : aucun journal ne le réclame (encore en cours ?)')

# tailles, citations de lignes, ancres
CIT_LIGNE = re.compile(r'[a-z0-9\-]+\.md`?,? (?:l\.|lignes?) ?\d+|\bl\. ?\d+')
ANCRE = re.compile(r'`?([a-z0-9\-]+\.md)`?, « ([^»]{3,120}) »')
for df in sorted(os.listdir(NOUV)) if os.path.isdir(NOUV) else []:
    if not df.endswith('.md'):
        continue
    p = NOUV + df
    t = taille(p)
    if df != 'CLAUDE.md' and t >= 40000:
        erreurs.append(f'{df} : {t} caractères (40 000 au plus)')
    texte = open(p, encoding='utf-8').read()
    for m in CIT_LIGNE.finditer(texte):
        alertes.append(f'{df} : numéro de ligne encore cité « {m.group(0)} »')
    for m in ANCRE.finditer(texte):
        cible, ancre = m.group(1), m.group(2)
        src = NOUV + cible if os.path.exists(NOUV + cible) else ancien_chemin(cible)
        if not os.path.exists(src):
            erreurs.append(f'{df} : renvoi vers un fichier absent {cible}'); continue
        if norm(ancre) not in norm(open(src, encoding='utf-8').read()):
            alertes.append(f'{df} : ancre introuvable dans {cible} : « {ancre} »')
    ancien = ancien_chemin(df)
    if os.path.exists(ancien) and df != 'CLAUDE.md' and df != 'feuille-de-route.md':
        fa, fn = lignes(ancien), lignes(p)
        if fa and fa[0] == '---':
            k = fa.index('---', 1)
            if fn[:k + 1] != fa[:k + 1]:
                erreurs.append(f'{df} : front matter changé')

# éléments à appliquer et non appliqués, pour les fichiers dont le journal est rendu
faits = appliques.get('_journaux', set())
for s in SYN:
    if s['classe'] not in APPLIQUEES:
        continue
    for fic in sorted({o['fichier'] for o in s['ou']}):
        if fic in faits and fic not in appliques.get(s['id'], set()):
            alertes.append(f'{s["id"]} ({s["classe"]}) vise {fic} : appliqué nulle part dans son journal')
for h, fic in HORS.items():
    if fic in faits and fic not in appliques.get(h, set()):
        alertes.append(f'{h} vise {fic} : appliqué nulle part dans son journal')

print(f'journaux {len(faits)} ; erreurs {len(erreurs)} ; alertes {len(alertes)}')
for e in erreurs:
    print('ERREUR', e)
for a in alertes:
    print('ALERTE', a)

# Applique un fichier d'éditions aux copies d'avant d'une étape et écrit nouveau/ et journal/.
# usage : python3 -I appliquer.py <module d'éditions> <dossier d'avant> <dossier d'après> [--ecrire]
#   ex. : python3 -I appliquer.py editions1 avant apres1 --ecrire   (dossiers relatifs à reponses-19-12/travail/)
# Sans --ecrire : contrôle seulement. N'écrit que si chaque fichier courant est celui d'avant ou celui que ce script a écrit.
# Une édition ne change jamais le nombre de lignes, hors les entrées LOIS (lois-a-relire.md, sans journal).
import json, os, sys, importlib

R = '/tmp/claude-0/s/776445562285/scratchpad/consolidation/'
TRAV = R + 'reponses-19-12/travail/'
mod, avant, apres = sys.argv[1], sys.argv[2], sys.argv[3]
AV_N, AV_J = TRAV + avant + '/nouveau/', TRAV + avant + '/journal/'
AP_N, AP_J = TRAV + apres + '/nouveau/', TRAV + apres + '/journal/'
NOUV, JOUR = R + 'nouveau/', R + 'journal/'
sys.path.insert(0, TRAV + 'scripts')
editions = importlib.import_module(mod)

ecrire = '--ecrire' in sys.argv
lire = lambda p: open(p, encoding='utf-8').read()


def sur(p_cur, p_av, p_ap):
    cur = lire(p_cur)
    if cur == lire(p_av):
        return True
    if os.path.exists(p_ap) and cur == lire(p_ap):
        return True
    print('ARRÊT : changé par un autre depuis la sauvegarde :', p_cur)
    return False


# 1. textes
textes, touches = {}, {}
for e in editions.E:
    f = e['f']
    if f not in textes:
        textes[f] = lire(AV_N + f)
    t = textes[f]
    n = t.count(e['old'])
    if n != 1:
        print('ARRÊT : ancien texte trouvé', n, 'fois dans', f, ':', e['old'][:100]); sys.exit(1)
    if '\n' in e['new'] or '\n' in e['old']:
        print('ARRÊT : saut de ligne dans une édition', f); sys.exit(1)
    i = t.index(e['old'])
    textes[f] = t[:i] + e['new'] + t[i + len(e['old']):]
    ligne = textes[f][:i].count('\n') + 1
    touches.setdefault(f, {}).setdefault(ligne, []).append(e)


# lignes ajoutées à la fin d'un fichier : (fichier, [(texte, S, parent)]) ; journal du même nom, « nouvelles_sans_ancienne »
ajouts = []
for f, lignes_aj in getattr(editions, 'AJOUTS', []):
    if f not in textes:
        textes[f] = lire(AV_N + f)
    t = textes[f]
    if not t.endswith('\n'):
        print('ARRÊT : fichier sans fin de ligne', f); sys.exit(1)
    base = t.count('\n')
    for i, (txt, S, parent) in enumerate(lignes_aj):
        if '\n' in txt:
            print('ARRÊT : saut de ligne dans un ajout', f); sys.exit(1)
        if parent:
            for s in S:
                if s not in txt or '19/12/2026' not in txt:
                    print('ARRÊT : ajout sans mention', f, txt[:60]); sys.exit(1)
        t += txt + '\n'
        ajouts.append((f, base + i + 1, S))
    textes[f] = t

# entrées de lois-a-relire.md : (début de la ligne après laquelle insérer, texte), sans journal
for apres_debut, entree in getattr(editions, 'LOIS', []):
    if 'lois-a-relire.md' not in textes:
        textes['lois-a-relire.md'] = lire(AV_N + 'lois-a-relire.md')
    L = textes['lois-a-relire.md'].split('\n')
    k = [i for i, l in enumerate(L) if l.startswith(apres_debut)]
    if len(k) != 1:
        print('ARRÊT : lois-a-relire, début trouvé', len(k), 'fois :', apres_debut[:80]); sys.exit(1)
    if entree in L:
        print('ARRÊT : entrée déjà là :', entree[:80]); sys.exit(1)
    L.insert(k[0] + 1, entree)
    textes['lois-a-relire.md'] = '\n'.join(L)

aj_par_f = {}
for f, n, S in ajouts:
    aj_par_f[f] = aj_par_f.get(f, 0) + 1
for f, t2 in textes.items():
    if f == 'lois-a-relire.md':
        continue
    if t2.count('\n') != lire(AV_N + f).count('\n') + aj_par_f.get(f, 0):
        print('ARRÊT : nombre de lignes changé', f); sys.exit(1)

# 2. journaux
journaux = {}
for jf in sorted(os.listdir(AV_J)):
    t = lire(AV_J + jf)
    journaux[jf] = {'j': json.loads(t), 'nl': t.endswith('\n')}
index = {}
for jf, d in journaux.items():
    for e in d['j'].get('anciennes', []):
        if e.get('nouvelle') and e['etat'] != 'supprimée':
            index.setdefault(e['nouvelle'], []).append((jf, e, 'anc'))
    for e in d['j'].get('nouvelles_sans_ancienne', []):
        index.setdefault(e['nouvelle'], []).append((jf, e, 'aj'))

journaux_touches, rapport = set(), []
for f, n, S in ajouts:
    jf = f + '.json'
    cle = f'{f}:{n}'
    if cle in index:
        print('ARRÊT : ligne ajoutée déjà réclamée', cle); sys.exit(1)
    journaux[jf]['j'].setdefault('nouvelles_sans_ancienne', []).append({'nouvelle': cle, 'S': list(S)})
    journaux_touches.add(jf)
    rapport.append(f'{cle} ({jf}, ajout) : {", ".join(S)}')
for f, par_ligne in sorted(touches.items()):
    for ligne, eds in sorted(par_ligne.items()):
        cle = f'{f}:{ligne}'
        cibles = index.get(cle, [])
        if len(cibles) != 1 and not (cibles and all(c[2] == 'anc' and c[1]['etat'] == 'réécrite' for c in cibles)):
            print('ARRÊT : entrée de journal pour', cle, ':', len(cibles)); sys.exit(1)
        for jf, e, sorte in cibles:
            S = []
            for x in eds:
                for s in x['S']:
                    if s not in S:
                        S.append(s)
            avant_etat = e.get('etat', 'ajout')
            if sorte == 'anc':
                if e['etat'] in ('inchangée', 'déplacée'):
                    garde = [s for s in (e.get('S') or []) if s == 'partage']
                    e['etat'] = 'réécrite'
                    e['S'] = garde + [s for s in S if s not in garde]
                    e.setdefault('disparait', '')
                elif e['etat'] == 'réécrite':
                    for s in S:
                        if s not in e['S']:
                            e['S'].append(s)
                else:
                    print('ARRÊT : état inattendu', e['etat'], cle); sys.exit(1)
            else:
                for s in S:
                    if s not in e.setdefault('S', []):
                        e['S'].append(s)
            for x in eds:
                if x.get('disparait'):
                    e['disparait'] = (e.get('disparait') + ' ; ' if e.get('disparait') else '') + x['disparait']
            journaux_touches.add(jf)
            rapport.append(f'{cle} ({jf}, {avant_etat} -> {e.get("etat", "ajout")}) : {", ".join(S)}')

# 3. chaque ligne changée en sorte 'S' porte chacun de ses S et « 19/12/2026 »
for f, par_ligne in touches.items():
    L = textes[f].split('\n')
    for ligne, eds in par_ligne.items():
        txt = L[ligne - 1]
        for x in eds:
            if x['sorte'] == 'S':
                for s in x['S']:
                    if s not in txt:
                        print('ARRÊT : mention sans', s, 'en', f, ligne); sys.exit(1)
                if '19/12/2026' not in txt:
                    print('ARRÊT : mention sans date en', f, ligne); sys.exit(1)

print('\n'.join(rapport))
for f, t in sorted(textes.items()):
    print(f'{f} : {len(lire(AV_N + f))} -> {len(t)} caractères')
    if len(t) >= 40000:
        print('ARRÊT : 40 000 caractères ou plus :', f); sys.exit(1)

if not ecrire:
    print('contrôle seulement : rien écrit')
    sys.exit(0)

ok = True
for f in textes:
    ok &= sur(NOUV + f, AV_N + f, AP_N + f)
for jf in journaux_touches:
    ok &= sur(JOUR + jf, AV_J + jf, AP_J + jf)
if not ok:
    sys.exit(1)
os.makedirs(AP_N, exist_ok=True)
os.makedirs(AP_J, exist_ok=True)
for f, t in textes.items():
    for p in (NOUV + f, AP_N + f):
        with open(p, 'w', encoding='utf-8') as fh:
            fh.write(t)
for jf in journaux_touches:
    d = journaux[jf]
    t = json.dumps(d['j'], ensure_ascii=False, indent=1) + ('\n' if d['nl'] else '')
    json.loads(t)
    for p in (JOUR + jf, AP_J + jf):
        with open(p, 'w', encoding='utf-8') as fh:
            fh.write(t)
print('écrit :', len(textes), 'fichiers,', len(journaux_touches), 'journaux')

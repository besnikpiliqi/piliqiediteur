# Applique editions.py aux copies d'avant (relecture/finale/avant/) et écrit nouveau/ et journal/.
# usage : python3 -I appliquer.py [--ecrire]   (sans --ecrire : contrôle seulement)
import json, os, sys

R = '/tmp/claude-0/s/776445562285/scratchpad/consolidation/'
FIN = R + 'relecture/finale/'
AV_N, AV_J = FIN + 'avant/nouveau/', FIN + 'avant/journal/'
AP_N, AP_J = FIN + 'apres/nouveau/', FIN + 'apres/journal/'
NOUV, JOUR = R + 'nouveau/', R + 'journal/'
sys.path.insert(0, FIN + 'scripts')
import editions  # noqa: E402

ecrire = '--ecrire' in sys.argv
lire = lambda p: open(p, encoding='utf-8').read()


def sur(p_cur, p_av, p_ap):
    """Le fichier courant doit être celui d'avant ou celui que ce script a déjà écrit."""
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
        print('ARRÊT : ancien texte trouvé', n, 'fois dans', f, ':', e['old'][:90]); sys.exit(1)
    i = t.index(e['old'])
    textes[f] = t[:i] + e['new'] + t[i + len(e['old']):]
    ligne = textes[f][:i].count('\n') + 1
    if '\n' in e['new'] or '\n' in e['old']:
        print('ARRÊT : saut de ligne dans une édition', f); sys.exit(1)
    touches.setdefault(f, {}).setdefault(ligne, []).append(e)

for f, t in textes.items():
    if t.count('\n') != lire(AV_N + f).count('\n'):
        print('ARRÊT : nombre de lignes changé', f); sys.exit(1)

# lois-a-relire.md
lois = lire(AV_N + 'lois-a-relire.md')
lignes_lois = lois.split('\n')
k = [i for i, l in enumerate(lignes_lois) if l.startswith(editions.LOIS_APRES)]
assert len(k) == 1 and '**S161**' not in lois
lignes_lois.insert(k[0] + 1, editions.LOIS_ENTREE)
textes['lois-a-relire.md'] = '\n'.join(lignes_lois)

# 2. journaux : index (fichier, ligne) -> entrée
journaux = {}
for jf in sorted(os.listdir(AV_J)):
    t = lire(AV_J + jf)
    journaux[jf] = {'j': json.loads(t), 'nl': t.endswith('\n'), 'brut': t}
index = {}
for jf, d in journaux.items():
    for e in d['j'].get('anciennes', []):
        if e.get('nouvelle') and e['etat'] != 'supprimée':
            index.setdefault(e['nouvelle'], []).append((jf, e, 'anc'))
    for e in d['j'].get('nouvelles_sans_ancienne', []):
        index.setdefault(e['nouvelle'], []).append((jf, e, 'aj'))

journaux_touches = set()
rapport = []
for f, par_ligne in sorted(touches.items()):
    for ligne, eds in sorted(par_ligne.items()):
        cle = f'{f}:{ligne}'
        cibles = index.get(cle, [])
        if len(cibles) != 1:
            print('ARRÊT : entrée de journal pour', cle, ':', len(cibles)); sys.exit(1)
        jf, e, sorte = cibles[0]
        S = []
        for x in eds:
            for s in x['S']:
                if s not in S:
                    S.append(s)
        avant_etat = e.get('etat', 'ajout')
        if sorte == 'anc':
            if e['etat'] in ('inchangée', 'déplacée'):
                e['etat'] = 'réécrite'
                e['S'] = list(S)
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

# 3. contrôles d'écriture : chaque ligne changée en sorte 'S' porte « 19/12/2026 » et chaque S dans sa mention
for f, par_ligne in touches.items():
    L = textes[f].split('\n')
    for ligne, eds in par_ligne.items():
        txt = L[ligne - 1]
        for x in eds:
            if x['sorte'] == 'S':
                for s in x['S']:
                    if s not in txt:
                        print('ARRÊT : mention sans', s, 'en', f, ligne); sys.exit(1)

print('\n'.join(rapport))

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

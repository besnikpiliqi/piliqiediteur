"""Passe C : bilan de la mesure d'après (outils/apres.py) : alertes « contraste » de toutes les pages telles que la passe les laisse
(pages changées : mesure d'après ; autres pages : mesure du commit de la liste ; écrans qui reçoivent une page à part : comptés par
elle), rangées par style (outils/classer.py) ; textes dont la couleur change (famille gardée ou non, alerte avant ou non) ; fenêtres
qui recouvrent la bande.

Usage : python3 -I bilan.py <mesure-apres.json> <préfixe de sortie>   (écrit <préfixe>-styles.json, -styles.txt, -changements.txt)
"""
import collections
import json
import os
import subprocess
import sys

PC = '/tmp/claude-0/s/776445562285/scratchpad/etude-v/passe-c/'
sys.path.insert(0, PC)
sys.path.insert(0, PC + 'outils')
import couleurs as K  # noqa: E402
import palette_c as C  # noqa: E402

GRIS = {'slate', 'gray', 'zinc', 'neutral', 'stone'}
TOUTES = [(f, t, K.rgb(c)) for f, cs in K.TW.items() for t, c in zip(K.TEINTES, cs)]


def famille(h):
    """Famille de Tailwind la plus proche (les gris ensemble), blanc et noir à part."""
    r = K.rgb(h)
    if min(r) >= 250:
        return 'blanc'
    if max(r) <= 8:
        return 'noir'
    f = min(TOUTES, key=lambda x: sum((a - b) ** 2 for a, b in zip(r, x[2])))[0]
    return 'gris' if f in GRIS else f


def main():
    apres = json.load(open(sys.argv[1], encoding='utf-8'))
    pref = sys.argv[2]
    base = json.load(open(PC + 'mesure/mesure-%s.json' % C.COMMIT_BASE, encoding='utf-8'))
    L = C.liste()
    origines = {x['origine'] for x in L['a_part']}
    mes = dict(base['mesures'])
    groupes = dict(base['groupes'])
    for rel, m in apres['mesures'].items():
        mes[rel] = {k: v for k, v in m.items() if ':' not in k}
        groupes.setdefault(rel, 'suivie')
    for o in origines:
        mes.pop(o, None)
    tot = PC + 'tmp/total-apres.json'
    json.dump({'commit': 'après la passe C', 'groupes': groupes, 'mesures': mes}, open(tot, 'w', encoding='utf-8'))
    subprocess.run([sys.executable, '-I', PC + 'outils/classer.py', tot, pref + '-styles.json', pref + '-styles.txt'], check=True)
    os.remove(tot)
    # textes dont la couleur change
    ch = collections.OrderedDict()
    meme_ordre = collections.Counter()
    for rel, m in sorted(apres['mesures'].items()):
        for v, d in m.items():
            if not v.endswith(':diff'):
                continue
            meme_ordre[d.get('meme_ordre')] += 1
            for x in d.get('d', []):
                if x.get('desactive'):
                    continue
                mode = v.split('-')[0]
                seuil = 3 if x.get('grand') else 4.5
                cle = (mode, x['el'].split(' < ')[0], x['fg_av'], x['bg_av'], x['fg_ap'], x['bg_ap'])
                c = ch.setdefault(cle, {'pages': set(), 'n': 0, 'r_av': x['r_av'], 'r_ap': x['r_ap'], 'seuil': seuil,
                                        'ex': (rel, v, x['texte'], x['el'])})
                c['pages'].add(rel)
                c['n'] += 1
    lignes = ['variantes comparées dans le même ordre : %s' % dict(meme_ordre), '']
    fam, sous, sans_alerte = 0, 0, 0
    for (mode, el, fa, ba, fp, bp), c in sorted(ch.items(), key=lambda kv: (-len(kv[1]['pages']), kv[0])):
        ff = (famille(fa), famille(fp))
        fb = (famille(ba), famille(bp))
        drap = []
        if fa != fp and ff[0] != ff[1]:
            drap.append('FAMILLE DU TEXTE %s → %s' % ff)
            fam += 1
        if ba != bp and fb[0] != fb[1]:
            drap.append('FAMILLE DU FOND %s → %s' % fb)
            fam += 1
        if c['r_ap'] < c['seuil']:
            drap.append('SOUS LE SEUIL APRÈS')
            sous += 1
        if c['r_av'] >= c['seuil']:
            drap.append('sans alerte avant')
            sans_alerte += 1
        lignes.append('%-6s %-40s texte %s → %s, fond %s → %s : %s → %s | %d pages, %d textes | %s | ex. %s [%s] « %s »' % (
            mode, el[:40], fa, fp, ba, bp, K.nb(c['r_av']), K.nb(c['r_ap']), len(c['pages']), c['n'], ' ; '.join(drap) or 'ok',
            c['ex'][0], c['ex'][1], c['ex'][2][:30]))
    lignes.insert(1, 'changements : %d sortes ; famille changée : %d ; sous le seuil après : %d ; sans alerte avant : %d' % (
        len(ch), fam, sous, sans_alerte))
    # fenêtres
    lignes.append('')
    for rel, m in sorted(apres['mesures'].items()):
        for w, f in (m.get('fenetre') or {}).items():
            if f.get('recouvre') or rel in C.FENETRES_C:
                lignes.append('fenêtre %s à %s px : bas de la bande %s, haut de la fenêtre %s, recouvre %s, dessus %s' % (
                    rel, w, f['bas_bande'], f['haut_fenetre'], f['recouvre'], f['dessus']))
    open(pref + '-changements.txt', 'w', encoding='utf-8').write('\n'.join(lignes) + '\n')
    print('\n'.join(lignes[:2]))


if __name__ == '__main__':
    main()

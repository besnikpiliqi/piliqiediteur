"""Applique une proposition sur une copie des règles (jamais sur le dépôt lu), sans rien effacer.

Usage : python3 -I appliquer.py --depot DEPOT proposition.json [autre.json ...] SORTIE

Même logique que w30-fusion/appliquer.py, qui ne lit que le dépôt principal, avec trois différences :
  - le dépôt lu se donne par --depot (une copie, comme regles-w30) ;
  - rien ne s'efface : SORTIE est créé s'il n'existe pas ; s'il existe, seuls les fichiers copiés s'y réécrivent ;
  - chaque « avant » est vérifié contre la ligne lue, et chaque fichier garde son nombre de lignes, plus ses « fin » et les
    lignes en plus d'une entrée qui en porte plusieurs (seules les lignes du tableau de CLAUDE.md le peuvent, au lot 2).
Copie CLAUDE.md, .claude/feuille-de-route.md et .claude/rules/*.md, remplace les lignes par numéro, ajoute les « fin »
dans l'ordre des fichiers puis des entrées, écrit les « nouveau ». Affiche, pour chaque fichier touché, ses lignes avant
et après et ses caractères après.
"""

import json
import os
import shutil
import sys


def main(argv):
    if len(argv) < 4 or argv[0] != '--depot':
        print(__doc__)
        return 2
    depot = argv[1]
    props = argv[2:-1]
    sortie = argv[-1]
    entrees = []
    for p in props:
        with open(p, encoding='utf-8') as fh:
            entrees.extend(json.load(fh))
    os.makedirs(os.path.join(sortie, '.claude', 'rules'), exist_ok=True)
    a_copier = ['CLAUDE.md', os.path.join('.claude', 'feuille-de-route.md')]
    for n in sorted(os.listdir(os.path.join(depot, '.claude', 'rules'))):
        if n.endswith('.md'):
            a_copier.append(os.path.join('.claude', 'rules', n))
    for rel in a_copier:
        shutil.copyfile(os.path.join(depot, rel), os.path.join(sortie, rel))
    par = {}
    for e in entrees:
        par.setdefault(e['fichier'], []).append(e)
    for f in sorted(par):
        es = par[f]
        chemin = os.path.join(sortie, f)
        nouveau = [e for e in es if e['ligne'] == 'nouveau']
        if nouveau:
            assert not os.path.exists(os.path.join(depot, f)), f
            with open(chemin, 'w', encoding='utf-8') as fh:
                fh.write(nouveau[0]['apres'])
            print(f'{f} : nouveau, {len(nouveau[0]["apres"])} caractères')
            continue
        with open(chemin, encoding='utf-8') as fh:
            texte = fh.read()
        fin_nl = texte.endswith('\n')
        lignes = texte.split('\n')
        if fin_nl:
            lignes = lignes[:-1]
        rempl = {}
        for e in es:
            if isinstance(e['ligne'], int):
                assert e['ligne'] not in rempl, (f, e['ligne'])
                rempl[e['ligne']] = e
        out = []
        for i, l in enumerate(lignes, 1):
            if i in rempl:
                assert rempl[i]['avant'] == l, (f, i)
                out.extend(rempl[i]['apres'].split('\n'))
            else:
                out.append(l)
        assert all(n <= len(lignes) for n in rempl), f
        fins = [e for e in es if e['ligne'] == 'fin']
        for e in fins:
            out.append(e['apres'])
        attendu = len(lignes) + sum(len(e['apres'].split('\n')) - 1 for e in rempl.values()) + len(fins)
        assert len(out) == attendu, (f, len(lignes), len(out), attendu)
        resultat = '\n'.join(out) + ('\n' if fin_nl else '')
        with open(chemin, 'w', encoding='utf-8') as fh:
            fh.write(resultat)
        print(f'{f} : {len(lignes)} lignes avant, {len(out)} après, {len(resultat)} caractères')
    print('appliqué', len(entrees), 'entrées sur', len(par), 'fichiers')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))

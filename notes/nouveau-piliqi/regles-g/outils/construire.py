"""Construit textes.md et la simulation des fichiers de règles.

Lit outils/textes.src.md, où chaque ajout ou réécriture est un bloc
```regle fichier=<nom>.md après=<n>``` ou ```regle fichier=<nom>.md remplace=<n>[-<m>]```.
Les numéros de ligne sont ceux des fichiers de règles tels qu'ils sont aujourd'hui.
Le script :
- copie chaque fichier touché dans simulation/, applique tous les blocs, mesure wc -m ;
- écrit textes.md, où chaque bloc est précédé de la puce citée (après) ou du texte actuel mot pour mot (remplace) ;
- écrit simulation/diff.txt, le diff unifié de chaque fichier.
"""
import difflib
import os
import re
import sys

REGLES = '/home/user/piliqiediteur/.claude/rules'
BASE = '/tmp/claude-0/s/776445562285/scratchpad/regles-g'
SRC = os.path.join(BASE, 'outils', 'textes.src.md')
SORTIE = os.path.join(BASE, 'textes.md')
SIMU = os.path.join(BASE, 'simulation')
LIMITE = 40000

CITE = re.compile(r'^<!-- CITE (\S+):(\d+) -->$')
ENTETE = re.compile(r'^```regle fichier=(\S+) (après|remplace)=(\d+)(?:-(\d+))?\s*$')


def lire(chemin):
    with open(chemin, encoding='utf-8') as f:
        return f.read()


def debut(ligne):
    t = ligne.strip()
    if t.startswith('- '):
        t = t[2:]
    return t if len(t) <= 90 else t[:90].rstrip() + '…'


def main():
    src = lire(SRC).split('\n')
    blocs = []
    sortie = []
    i = 0
    while i < len(src):
        m = ENTETE.match(src[i])
        if not m:
            sortie.append(('texte', src[i]))
            i += 1
            continue
        fichier, sorte, a, b = m.group(1), m.group(2), int(m.group(3)), int(m.group(4) or m.group(3))
        j = i + 1
        contenu = []
        while src[j] != '```':
            contenu.append(src[j])
            j += 1
        bloc = {'fichier': fichier, 'sorte': sorte, 'a': a, 'b': b, 'contenu': contenu, 'ordre': len(blocs)}
        blocs.append(bloc)
        sortie.append(('bloc', bloc))
        i = j + 1

    originaux = {}
    for bloc in blocs:
        if bloc['fichier'] not in originaux:
            originaux[bloc['fichier']] = lire(os.path.join(REGLES, bloc['fichier'])).split('\n')

    erreurs = []
    for nom, lignes in originaux.items():
        remplaces = sorted([x for x in blocs if x['fichier'] == nom and x['sorte'] == 'remplace'], key=lambda x: x['a'])
        for x, y in zip(remplaces, remplaces[1:]):
            if y['a'] <= x['b']:
                erreurs.append(f"{nom} : deux réécritures se chevauchent ({x['a']}-{x['b']} et {y['a']}-{y['b']})")
        for x in blocs:
            if x['fichier'] != nom:
                continue
            if x['b'] > len(lignes) or x['a'] < 1:
                erreurs.append(f"{nom} : ligne {x['a']} hors du fichier")
            if x['sorte'] == 'après':
                for r in remplaces:
                    if r['a'] <= x['a'] < r['b']:
                        erreurs.append(f"{nom} : ajout après {x['a']}, au milieu de la réécriture {r['a']}-{r['b']}")
    if erreurs:
        print('\n'.join(erreurs))
        sys.exit(1)

    os.makedirs(SIMU, exist_ok=True)
    tailles = []
    diffs = []
    for nom, lignes in sorted(originaux.items()):
        ops = [x for x in blocs if x['fichier'] == nom]
        rempl = {x['a']: x for x in ops if x['sorte'] == 'remplace'}
        ajouts = {}
        for x in sorted([x for x in ops if x['sorte'] == 'après'], key=lambda x: x['ordre']):
            ajouts.setdefault(x['a'], []).append(x)
        nouveau = []
        n = 1
        while n <= len(lignes):
            if n in rempl:
                r = rempl[n]
                nouveau.extend(r['contenu'])
                fin = r['b']
            else:
                nouveau.append(lignes[n - 1])
                fin = n
            for k in range(n, fin + 1):
                for x in ajouts.get(k, []):
                    nouveau.extend(x['contenu'])
            n = fin + 1
        texte_avant = '\n'.join(lignes)
        texte_apres = '\n'.join(nouveau)
        with open(os.path.join(SIMU, nom), 'w', encoding='utf-8') as f:
            f.write(texte_apres)
        tailles.append((nom, len(texte_avant), len(texte_apres), len(texte_avant.encode('utf-8')), len(texte_apres.encode('utf-8'))))
        diffs.extend(difflib.unified_diff(lignes, nouveau, fromfile='rules/' + nom, tofile='simulation/' + nom, lineterm=''))

    with open(os.path.join(SIMU, 'diff.txt'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(diffs) + '\n')

    tableau = ['| Fichier | Caractères aujourd\'hui | Caractères après | Octets aujourd\'hui | Octets après | Reste sous 40 000 (octets) |', '|---|---:|---:|---:|---:|---:|']
    for nom, avant, apres, oavant, oapres in tailles:
        tableau.append(f'| `{nom}` | {avant:,} | {apres:,} | {oavant:,} | {oapres:,} | {LIMITE - oapres:,} |'.replace(',', ' '))

    rendu = []
    for sorte, v in sortie:
        if sorte == 'texte':
            c = CITE.match(v.strip())
            if v.strip() == '<!-- TAILLES -->':
                rendu.extend(tableau)
            elif c:
                nom, n = c.group(1), int(c.group(2))
                lignes_cite = lire(os.path.join(REGLES, nom)).split('\n')
                if not 1 <= n <= len(lignes_cite):
                    raise SystemExit(f'CITE hors du fichier : {nom}:{n}')
                marge = v[:len(v) - len(v.lstrip())]
                rendu.append(f'{marge}`{nom}:{n}`, mot pour mot :')
                rendu.append('')
                rendu.append(f'{marge}```text')
                rendu.append(f'{marge}{lignes_cite[n - 1]}')
                rendu.append(f'{marge}```')
            else:
                rendu.append(v)
            continue
        lignes = originaux[v['fichier']]
        if v['sorte'] == 'après':
            rendu.append(f"Après `{v['fichier']}:{v['a']}`, la puce « {debut(lignes[v['a'] - 1])} » :")
            rendu.append('')
        else:
            plage = f"{v['a']}" if v['a'] == v['b'] else f"{v['a']}-{v['b']}"
            rendu.append(f"Réécrire `{v['fichier']}:{plage}`. Texte actuel, mot pour mot :")
            rendu.append('')
            rendu.append('```text')
            rendu.extend(lignes[v['a'] - 1:v['b']])
            rendu.append('```')
            rendu.append('')
            rendu.append('Nouveau texte :')
            rendu.append('')
        rendu.append('```md')
        rendu.extend(v['contenu'])
        rendu.append('```')

    with open(SORTIE, 'w', encoding='utf-8') as f:
        f.write('\n'.join(rendu))

    for nom, avant, apres, oavant, oapres in tailles:
        etat = 'DÉPASSE' if oapres >= LIMITE else 'ok'
        print(f'{nom}: {avant} -> {apres} caractères ; {oavant} -> {oapres} octets ({etat})')


main()

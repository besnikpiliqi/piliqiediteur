"""Construit l'état complet des règles, toutes les entrées de proposition.json appliquées.

Usage : python3 -I appliquer.py [proposition.json]
  Sans argument, lit proposition.json du dossier propositions-lot2bis.

1. Copie la copie des règles au commit du lot 1 (regles-w30), hors .git, dans etat-complet/ (vidé d'abord).
2. Contrôle chaque entrée : six clés ; « avant » égal, mot pour mot, à la ligne actuelle à son numéro ; « avant » vide
   pour « fin » et « nouveau » ; un « nouveau » n'existe pas encore ; aucun doublon (fichier, numéro) ; aucune ligne
   vidée ; retrait et puce gardés ; « apres » différent de « avant » ; aucun saut de ligne dans « apres » hors d'un
   « nouveau » et d'une ligne du tableau de CLAUDE.md.
3. Applique les remplacements en place, puis les « fin » dans l'ordre de la liste, puis les « nouveau ».
4. Affiche les erreurs et la taille (nombre de caractères, comme LC_ALL=C.UTF-8 wc -m) de chaque fichier de
   .claude/rules/ et de CLAUDE.md, avec une marque au-delà de 39 999.
Code de sortie : 0 sans erreur, 1 sinon. N'écrit que dans etat-complet/.
"""
import json
import os
import re
import shutil
import sys

DEPOT = '/tmp/claude-0/s/776445562285/scratchpad/regles-w30'
BASE = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W30-cabinet-gratuit-commission/propositions-lot2bis'
SORTIE = os.path.join(BASE, 'etat-complet')
LIMITE = 40000
CLES = ('fichier', 'ligne', 'avant', 'apres', 'raison', 'questions')
RE_PREFIXE = re.compile(r'^\s*(?:[-*]|\d+\.|\||#{1,6})?\s*')


def lire(chemin):
    with open(chemin, encoding='utf-8') as fh:
        return fh.read()


def main():
    proposition = sys.argv[1] if len(sys.argv) > 1 else os.path.join(BASE, 'proposition.json')
    entrees = json.loads(lire(proposition))
    if os.path.realpath(SORTIE).startswith(os.path.realpath(DEPOT)):
        sys.exit('la sortie ne peut pas être dans le dépôt')
    if os.path.exists(SORTIE):
        shutil.rmtree(SORTIE)
    shutil.copytree(DEPOT, SORTIE, ignore=lambda dossier, noms: ['.git'] if os.path.samefile(dossier, DEPOT) else [])

    erreurs = []
    fichiers = {}
    vus = {}
    fins = {}
    nouveaux = {}
    for i, e in enumerate(entrees):
        manque = [k for k in CLES if k not in e]
        if manque:
            erreurs.append(f'{i}: clé(s) manquante(s) {manque}')
            continue
        f, n, avant, apres = e['fichier'], e['ligne'], e['avant'], e['apres']
        if n != 'fin':
            cle = (f, n)
            if cle in vus:
                erreurs.append(f'{i}: doublon {f}:{n} avec l’entrée {vus[cle]}')
            vus[cle] = i
        if n == 'nouveau':
            if os.path.exists(os.path.join(DEPOT, f)):
                erreurs.append(f'{i}: « nouveau » mais {f} existe')
            if avant != '':
                erreurs.append(f'{i}: « avant » non vide pour un « nouveau » ({f})')
            nouveaux[f] = apres
            continue
        chemin = os.path.join(DEPOT, f)
        if not os.path.exists(chemin):
            erreurs.append(f'{i}: fichier absent {f}')
            continue
        if f not in fichiers:
            fichiers[f] = lire(chemin).split('\n')
        lignes = fichiers[f]
        if n == 'fin':
            if avant != '':
                erreurs.append(f'{i}: « avant » non vide pour une « fin » ({f})')
            if '\n' in apres:
                erreurs.append(f'{i}: saut de ligne dans une « fin » ({f})')
            fins.setdefault(f, []).append(apres)
            continue
        if not isinstance(n, int) or isinstance(n, bool):
            erreurs.append(f'{i}: numéro de ligne invalide {n!r} ({f})')
            continue
        if n < 1 or n > len(lignes):
            erreurs.append(f'{i}: ligne hors du fichier {f}:{n}')
            continue
        if lignes[n - 1] != avant:
            erreurs.append(f'{i}: « avant » différent de la ligne actuelle {f}:{n}')
        if '\n' in apres and not (f == 'CLAUDE.md' and avant.startswith('|')):
            erreurs.append(f'{i}: saut de ligne dans « apres » {f}:{n}')
        if apres.strip() == '' and avant.strip() != '':
            erreurs.append(f'{i}: ligne vidée {f}:{n}')
        if apres.strip() != '' and avant.strip() == '':
            erreurs.append(f'{i}: ligne vide remplie {f}:{n}')
        if RE_PREFIXE.match(avant).group(0) != RE_PREFIXE.match(apres).group(0):
            erreurs.append(f'{i}: retrait ou puce changé {f}:{n}')
        if avant == apres:
            erreurs.append(f'{i}: « apres » égal à « avant » {f}:{n}')

    touches = {}
    for f, lignes in fichiers.items():
        nouvelles = list(lignes)
        for e in entrees:
            if e.get('fichier') == f and isinstance(e.get('ligne'), int) and not isinstance(e.get('ligne'), bool):
                if 1 <= e['ligne'] <= len(nouvelles):
                    nouvelles[e['ligne'] - 1] = e['apres']
        texte = '\n'.join(nouvelles)
        if f in fins:
            fin_ligne = texte.endswith('\n')
            corps = texte[:-1] if fin_ligne else texte
            for ajout in fins[f]:
                corps += '\n' + ajout
            texte = corps + ('\n' if fin_ligne else '')
        touches[f] = texte
    for f, texte in nouveaux.items():
        touches[f] = texte
    for f, texte in touches.items():
        chemin = os.path.join(SORTIE, f)
        os.makedirs(os.path.dirname(chemin), exist_ok=True)
        with open(chemin, 'w', encoding='utf-8') as fh:
            fh.write(texte)

    print(f'{len(entrees)} entrées, {len(touches)} fichiers touchés')
    print('ERREURS :', len(erreurs))
    for x in erreurs:
        print('  ', x)
    print('--- tailles (caractères) de .claude/rules/*.md et CLAUDE.md dans etat-complet')
    regles = os.path.join(SORTIE, '.claude', 'rules')
    noms = ['CLAUDE.md'] + sorted('.claude/rules/' + n for n in os.listdir(regles) if n.endswith('.md'))
    trop = 0
    for rel in noms:
        taille = len(lire(os.path.join(SORTIE, rel)))
        avant = len(lire(os.path.join(DEPOT, rel))) if os.path.exists(os.path.join(DEPOT, rel)) else 0
        marque = ''
        if taille >= LIMITE:
            marque = '  <-- 40 000 ou plus'
            trop += 1
        if rel in touches or marque:
            print(f'  {rel}: {avant} -> {taille}{marque}')
    print('fichiers à 40 000 ou plus :', trop)
    sys.exit(1 if erreurs or trop else 0)


if __name__ == '__main__':
    main()

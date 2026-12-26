"""Dates des empreintes « avant dessin » de W27 et de W28 : chaque empreinte notée (sha256 du fichier brut, comme
dans porte-lot-w27.py et porte-lot-w28.py) se compare au fichier du commit 5de4a098 (avant W26) et à celui du
commit 9e5a6807 (W26). Les fichiers d'empreintes ne sont pas réécrits.

Lancer : python3 -I ecrans-vagues/outils/empreintes.py
Écrit : ecrans-vagues/empreintes.tsv et ecrans-vagues/empreintes.md
"""
import csv
import datetime
import collections
import hashlib
import json
import os
import subprocess

TRAVAIL = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/'
EV = TRAVAIL + 'ecrans-vagues/'
MAQ = '/tmp/claude-0/s/776445562285/scratchpad/maquette'
PREFIXE = 'maquette-et-cahier/en-cours/'
AVANT, APRES = '5de4a098', '9e5a6807'
SOURCES = {'W27': TRAVAIL + 'W27/empreintes-avant-dessin.json', 'W28': TRAVAIL + 'W28/empreintes-avant-dessin.json'}


def sha_git(rev, chemin):
    r = subprocess.run(['git', '-C', MAQ, 'show', '%s:%s%s' % (rev, PREFIXE, chemin)], capture_output=True,
                       timeout=120)
    if r.returncode != 0:
        return None
    return hashlib.sha256(r.stdout).hexdigest()


def main():
    lignes = []
    resume = {}
    for lot, f in SOURCES.items():
        with open(f, encoding='utf-8') as fh:
            notees = json.load(fh)
        mtime = os.path.getmtime(f)
        c = collections.Counter()
        for chemin, sha in notees.items():
            a = sha_git(AVANT, chemin)
            b = sha_git(APRES, chemin)
            if a is None and b is None:
                etat = 'absente des deux commits'
            elif sha == a and sha == b:
                etat = 'égale aux deux (page que W26 n\'a pas changée)'
            elif sha == a:
                etat = 'égale à 5de4a098 seulement (page changée par W26 depuis)'
            elif sha == b:
                etat = 'égale à 9e5a6807 seulement (notée après le dessin de W26)'
            else:
                etat = 'égale à aucun des deux (état intermédiaire de l\'arbre de travail)'
            c[etat] += 1
            lignes.append([lot, chemin, sha, a or '', b or '', etat])
        resume[lot] = (len(notees), mtime, c)
    with open(EV + 'empreintes.tsv', 'w', encoding='utf-8', newline='') as fh:
        w = csv.writer(fh, delimiter='\t', lineterminator='\n')
        w.writerow(['lot', 'chemin', 'empreinte_notee', 'sha256_5de4a098', 'sha256_9e5a6807', 'etat'])
        w.writerows(lignes)
    with open(EV + 'empreintes.md', 'w', encoding='utf-8') as fh:
        fh.write('# Empreintes « avant dessin » de W27 et de W28 face à W26\n\n')
        fh.write('Script : `ecrans-vagues/outils/empreintes.py`. Chaque empreinte (sha256 du fichier brut) se compare '
                 'au fichier de 5de4a098 (dernier commit avant W26, 21/12/2026 à 10:42) et de 9e5a6807 (commit de W26, '
                 '24/12/2026 à 01:52). La date du fichier seule ne prouve rien : seule la comparaison compte. Les '
                 'fichiers d\'empreintes ne sont pas réécrits. Détail : `empreintes.tsv`.\n\n')
        for lot, (n, mtime, c) in resume.items():
            d = datetime.datetime.fromtimestamp(mtime, datetime.timezone.utc).strftime('%d/%m/%Y à %H:%M UTC')
            fh.write('## %s : %d empreintes (fichier écrit le %s)\n\n' % (lot, n, d))
            for k, v in sorted(c.items()):
                fh.write('- %s : %d\n' % (k, v))
            changees = [l for l in lignes if l[0] == lot and 'changée par W26' in l[5]]
            inter = [l for l in lignes if l[0] == lot and 'aucun des deux' in l[5]]
            apres = [l for l in lignes if l[0] == lot and 'notée après' in l[5]]
            fh.write('\nPages changées par W26 depuis l\'empreinte (%d) :\n\n' % len(changees))
            for l in changees:
                fh.write('- `%s`\n' % l[1])
            if not changees:
                fh.write('Aucune.\n')
            fh.write('\nEmpreintes d\'un état intermédiaire (%d) :\n\n' % len(inter))
            for l in inter:
                fh.write('- `%s`\n' % l[1])
            if not inter:
                fh.write('Aucune.\n')
            fh.write('\nEmpreintes égales au seul commit de W26 (%d) :\n\n' % len(apres))
            for l in apres:
                fh.write('- `%s`\n' % l[1])
            if not apres:
                fh.write('Aucune.\n')
            fh.write('\n')
        fh.write('## Conclusion\n\n')
        avant = sum(v for lot in resume for k, v in resume[lot][2].items() if 'seulement (page changée' in k)
        fh.write('Une empreinte égale à 5de4a098 et différente de 9e5a6807 date d\'avant W26 : la porte du lot la '
                 'comparera à une page que W26 a changée et la signalera comme figée touchée alors que le '
                 'dessinateur n\'y est pour rien. Pages concernées, tous lots : %d. Elles se renotent sur 9e5a6807 '
                 'avant que le lot se dessine (par la porte du lot, qui réécrit son fichier d\'empreintes à chaque '
                 'passage), jamais à la main ici.\n' % avant)
    print({lot: (n, dict(c)) for lot, (n, _, c) in resume.items()})


main()

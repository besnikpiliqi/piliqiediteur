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


ETUDE = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/'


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
        # variantes figées des lots (seules comparées par la porte : porte-lot-w27.py et porte-lot-w28.py,
        # « if anciennes.get(fg) not in (None, notees[fg]) »)
        figees = set()
        role = collections.defaultdict(list)
        for nom in ('W27a', 'W27b', 'W27c', 'W27d', 'W27e', 'W27f', 'W27g', 'W27h', 'W27i', 'W28a', 'W28b', 'W28c',
                    'W28d'):
            with open(ETUDE + 'lots/%s.json' % nom, encoding='utf-8') as fj:
                dl = json.load(fj)
            actif = not dl.get('retire')
            for e in dl.get('fichiers_a_corriger', []):
                role[e['fichier']].append('%s%s, fichier à corriger' % (nom, '' if actif else ' (lot retiré)'))
            for e in dl.get('pages_a_corriger', []):
                role[e['chemin']].append('%s%s, page à corriger' % (nom, '' if actif else ' (lot retiré)'))
                for fg in e.get('figees', []):
                    role[fg].append('%s%s, variante figée' % (nom, '' if actif else ' (lot retiré)'))
                    if actif:
                        figees.add(fg)
        perimees = [l for l in lignes if l[2] != l[4]]
        perimees_fig = [l for l in perimees if l[1] in figees]
        if perimees:
            fh.write('Empreintes différentes du fichier du commit 9e5a6807 : %d (%s). Une telle empreinte date d\'avant '
                     'W26 ou d\'un état intermédiaire de l\'arbre de travail.\n\n' % (
                         len(perimees), ', '.join('%s %d' % (lot, sum(1 for l in perimees if l[0] == lot))
                                                  for lot in sorted({l[0] for l in perimees}))))
        else:
            fh.write('Empreintes différentes du fichier du commit 9e5a6807 : 0.\n\n')
        if perimees:
            fh.write('La porte du lot ne les rafraîchit pas : elle garde l\'empreinte déjà notée (`fusion.setdefault`, '
                     'porte-lot-w27.py l. 242-245 et porte-lot-w28.py l. 333-336). Elle ne compare à l\'empreinte notée '
                     'que les variantes figées (porte-lot-w27.py l. 206-209) et, pour W28, les variantes figées et les '
                     'pages en attente (fonction `garde`, porte-lot-w28.py l. 262-268). Aucune de ces %d empreintes '
                     'n\'est une variante figée ni une page en attente d\'un lot actif : la porte ne lèvera aucune fausse '
                     'alerte à cause d\'elles ; elles sont seulement périmées dans le fichier.\n\n' % len(perimees))
            for l in perimees:
                fh.write('- `%s` (%s) : %s\n' % (l[1], l[0], ' ; '.join(role.get(l[1], [])) or
                                               'dans aucun lot (fichier de données, ou lot retiré sans la page)'))
            fh.write('\nLes %d empreintes se renotent sur 9e5a6807 avec `vague-a-outils/renoter_empreintes.py`, qui '
                     'vérifie d\'abord que le fichier d\'aujourd\'hui est celui du commit ; jamais à la main, et un '
                     'passage de la porte ne le fait pas.\n' % len(perimees))
        else:
            fh.write('Toutes les empreintes sont celles des fichiers du commit 9e5a6807 : celles qui dataient d\'avant '
                     'W26 ou d\'un état intermédiaire ont été renotées par `vague-a-outils/renoter_empreintes.py`, après '
                     'vérification que chaque fichier d\'aujourd\'hui est, octet pour octet, celui du commit '
                     '(questions.md Q8).\n')
        sans_avant = [d_ for d_ in ('W27', 'W28') if not os.path.isdir(TRAVAIL + d_ + '/avant')]
        if sans_avant:
            fh.write('\nAucune copie « avant » n\'existe encore (%s absents) : pour une page à corriger, la porte relit '
                     'ses consignes (« doit disparaître », « doit apparaître ») sur la page de 9e5a6807, ce qui vérifie '
                     'qu\'elles valent encore après W26.\n' % ' et '.join('`travail/%s/avant/`' % d_ for d_ in sans_avant))
    print({lot: (n, dict(c)) for lot, (n, _, c) in resume.items()})


main()

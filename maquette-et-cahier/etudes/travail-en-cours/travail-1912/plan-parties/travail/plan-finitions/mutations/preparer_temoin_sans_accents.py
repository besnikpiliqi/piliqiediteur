"""Copie de travail/plan-socle/racine-essai (témoin site-public/mentions-legales et partie d'essai de forme
etablissement/postes-reconnus) où chaque identifiant d'une règle ou de cahier/2 est écrit sans accents graves, la
seule forme que la porte admet (CONSIGNES.md, « Citations », C11). Seuls les fichiers .md de sortie/ changent ; les
.regles.json gardent leurs identifiants entre guillemets. Écrit dans travail/plan-finitions/mutations/temoin-sans-accents/
et nulle part ailleurs ; racine-essai n'est que lue.

Usage : python3 -I preparer_temoin_sans_accents.py
"""
import glob
import os
import re
import shutil

PLAN = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
SOURCE = f'{PLAN}/travail/plan-socle/racine-essai'
CIBLE = f'{PLAN}/travail/plan-finitions/mutations/temoin-sans-accents'
RE_ID = re.compile(r'`((?:cahier/2/)?[a-z0-9][a-z0-9_-]*\.md:\d+)`')


def sans_accents(texte):
    """Ôte les accents graves autour d'un identifiant fichier.md:N ou cahier/2/<table>.md:N, et de lui seul."""
    return RE_ID.sub(r'\1', texte)


if __name__ == '__main__':
    shutil.copytree(SOURCE, CIBLE, ignore=shutil.ignore_patterns('parties', 'parties-en-blocs', 'retires-fusion'),
                    dirs_exist_ok=True)
    total = 0
    for f in sorted(glob.glob(f'{CIBLE}/sortie/**/*.md', recursive=True)):
        t = open(f, encoding='utf-8').read()
        n = len(RE_ID.findall(t))
        if n:
            open(f, 'w', encoding='utf-8').write(sans_accents(t))
            print(f'{os.path.relpath(f, CIBLE)} : {n} identifiant(s) sans accents graves')
            total += n
    print(f'{total} identifiant(s) en tout')

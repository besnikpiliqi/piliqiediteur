import os, shutil, sys
R = '/tmp/claude-0/s/776445562285/scratchpad/'
D = R + 'maquette/maquette-et-cahier/etudes/travail-en-cours/'
SOURCES = {'etude-v/passe-c': 'etude-v-passe-c', 'etude-caisses': 'etude-caisses', 'etude-w': 'etude-w', 'controles': 'controles', 'etude-abonnements': 'etude-abonnements', 'audit-regles': 'audit-regles', 'consolidation': 'consolidation', 'commits': 'commits', 'releve-lots-9ada': 'travail-1912/releve-lots-9ada', 'reponses-1912b': 'travail-1912/reponses-1912b', 'reponses-1912c': 'travail-1912/reponses-1912c', 'reponses-1912d': 'travail-1912/reponses-1912d', 'reponses-1912e': 'travail-1912/reponses-1912e', 'page-q1912': 'travail-1912/page-q1912', 'page-w7': 'travail-1912/page-w7', 'w9': 'travail-1912/w9', 'recherche-stripejs': 'travail-1912/recherche-stripejs', 'maquette-cliquable': 'maquette-cliquable', 'marques-1912': 'travail-1912/marques-1912', 'audit-attend-ecran': 'travail-1912/audit-attend-ecran', 'etude-w13': 'travail-1912/etude-w13', 'page-w13': 'travail-1912/page-w13', 'marques-2012': 'travail-1912/marques-2012', 'page-abo': 'travail-1912/page-abo', 'maquette-cliquable/comparaison': 'travail-1912/mc-comparaison'}
EXCL_DIRS = {'essai', 'tmp', '__pycache__', 'cache', 'resultats', 'essai-dessin', 'essai-k', 'depot', 'publie-23'}
EXCL_EXT = ('.png', '.webp', '.jpg')
n = taille = 0
for src, dst in SOURCES.items():
    for racine, dossiers, fichiers in os.walk(R + src):
        dossiers[:] = [d for d in dossiers if d not in EXCL_DIRS]
        for f in fichiers:
            p = os.path.join(racine, f)
            if f.endswith(EXCL_EXT) or os.path.getsize(p) > 5 * 1024 * 1024:
                continue
            cible = D + dst + '/' + os.path.relpath(p, R + src)
            os.makedirs(os.path.dirname(cible), exist_ok=True)
            shutil.copy2(p, cible)
            n += 1; taille += os.path.getsize(p)
print(n, 'fichiers,', round(taille / 1e6, 1), 'Mo')

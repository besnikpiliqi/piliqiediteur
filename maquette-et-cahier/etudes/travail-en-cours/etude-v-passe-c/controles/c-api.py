"""Contrôle venu de l'étude V (branché dans controles/ le 15/12/2026) : API publique, jeton ou webhook encore à l'écran.

L'éditeur ne retient pas l'API publique ni ses webhooks (décision du 15/12/2026, Q22.1 close ; api-et-webhooks.md l. 21,
outillage.md l. 30). Aucune page suivie ne montre plus, sur l'écran (bande ôtée, titre de la page compris), le mot « API »,
un jeton (« Jeton « … » », « jeton de l'API », « Ouvrir le jeton », « Vos jetons ») ni un webhook. Une page retirée par le
plan U (version remplacée) n'est pas lue. Ne comptent pas : « Récupérée par API » cité comme texte d'avant dans une galerie
(les galeries ne sont pas lues ici).

Lancer : python3 -I c-api.py [--commit <sha>] [--sortie fichier.json]
"""
import html
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import commun as c
import outils_v as o

SRC = 'api-et-webhooks.md l. 21 ; outillage.md l. 30 (API non retenue, décision du 15/12/2026)'
MOT = re.compile(r'(?<![\w-])(API|[Ww]ebhooks?|[Jj]etons? de l.API|[Jj]eton «|Ouvrir le jeton|Vos jetons|Créer un jeton)(?![\w-])')


def main():
    commit = c.commit_demande()
    erreurs = []
    lues = 0
    for p in sorted(x['page'] for x in c.pages_suivies()['suivies']):
        if p.endswith('/index.html'):
            continue
        t = o.sans_bande(o.brut(p))
        t = re.sub(r'<script\b.*?</script>|<style\b.*?</style>|<!--.*?-->', ' ', t, flags=re.S)
        s = c.ns(html.unescape(re.sub(r'<[^>]+>', ' ', t)))
        lues += 1
        for m in MOT.finditer(s):
            erreurs.append({'page': p, 'ecran': s[max(0, m.start() - 60):m.end() + 60], 'mot': m.group(1),
                            'attendu': 'aucun mot de l’API, des jetons ou des webhooks', 'source': SRC})
    c.finir('api', erreurs, ['%d pages suivies lues' % lues], commit)


if __name__ == '__main__':
    main()

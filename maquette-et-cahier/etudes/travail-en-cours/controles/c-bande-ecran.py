"""Contrôle venu de l'étude V (branché dans controles/ le 15/12/2026) : ligne de bande qui contredit l'écran (suites-apres-u.md l. 22, N18.6 ; l. 9 et l. 26).

La bande d'une page (« <aside class="annotation"> ») dit ce que l'écran montre et ce qui y a changé. Une ligne
« Changé », « Données fixes », « Ajout » ou « Corrigé » qui écrit « « X » → « Y » » annonce que l'écran montre Y à la
place de X. Le contrôle lit chaque page suivie et, pour chaque paire de sa bande :

 - après manquant : Y ne se lit nulle part sur l'écran (texte, titre de la page, textes de remplacement, aria-label,
   title, valeurs des champs) ;
 - avant resté : X se lit encore sur l'écran alors que Y ne le contient pas.

Ne comptent pas : une paire dont un côté a moins de 4 caractères (« 3 » → « 4 ») ; une paire qui vise une autre page
(la ligne nomme un fichier .html, une galerie, une copie, une image ou un e-mail d'une autre page : « sur la copie »,
« dans la galerie », « (copie) », « index.html ») ; un côté fait de points de suspension ou d'une description entre
crochets (« […] ») ; une ligne qui annonce un retrait (« → « » » ou « retiré ») ; une paire remplacée par une ligne
plus bas dans la même bande (son « après » est l'« avant » d'une paire suivante, ou une ligne plus bas, « Changé »,
« Retiré » ou autre, le cite encore : la bande garde l'historique) ; un modèle de numéro (« FAC-ATM-2027-000NNN ») ; pour
« avant resté », un « avant » de moins de 10 caractères (« Paie » se lit aussi dans « Paie et DSN ») ou contenu dans
l'« après » d'une autre paire ; une paire de code (style ou balise : un côté qui contient « { », « } », « < », « > »,
« var( », « class= », un modificateur de classe comme « chiffre--attention », ou commence par un point), qui ne se lit pas à
l'écran (les lignes de style du plan V, X15 et X24 à X35).
Chaque erreur porte, comme celles des autres contrôles, « ecran » (la paire de la bande, « « X » → « Y » », que les
exceptions de exceptions.json visent) et « attendu ».
La comparaison se fait sans les balises, sur des textes aux espaces et aux apostrophes ramenés à une seule forme, sans
les séparateurs « · » (la bande les écrit entre deux éléments de l'écran), mot entier contre mot entier.

Source : nouveau-piliqi.md l. 35 (zéro erreur) ; ecrans.md l. 17 (la bande dit ce que montre l'écran).

Lancer : python3 -I c-bande-ecran.py [--commit <sha>] [--sortie fichier.json]
"""
import html
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import commun as c
import outils_v as o

SRC = 'nouveau-piliqi.md l. 35 ; ecrans.md l. 17'
PAIRE = re.compile(r'«\s*([^«»]{1,400}?)\s*»\s*→\s*«\s*([^«»]{0,400}?)\s*»')
AUTRE_PAGE = re.compile(r'\.html|galerie|\bcopie\b|\bcopies\b|index|e-mail envoyé|courriel|PDF|images? |capture|bande', re.I)


def norm(s):
    s = html.unescape(s).replace('·', ' ').replace('•', ' ')
    s = s.replace('’', "'").replace('ʼ', "'").replace(' ', ' ').replace(' ', ' ')
    s = re.sub(r'\s+', ' ', s)
    return s.strip()


def textes_ecran(page):
    t = o.sans_bande(o.brut(page))
    morceaux = []
    for m in re.finditer(r'<title>(.*?)</title>', t, flags=re.S):
        morceaux.append(m.group(1))
    for m in re.finditer(r'\b(?:alt|aria-label|title|value|placeholder|data-tip|content)="([^"]*)"', t):
        morceaux.append(m.group(1))
    corps = re.sub(r'<script\b.*?</script>|<style\b.*?</style>|<!--.*?-->', ' ', t, flags=re.S)
    corps = re.sub(r'<[^>]+>', '', corps)
    morceaux.append(corps)
    a = norm(' '.join(morceaux))
    b = norm(' '.join(morceaux[:-1]) + ' ' + re.sub(r'<[^>]+>', ' ', re.sub(r'<script\b.*?</script>|<style\b.*?</style>', ' ', t, flags=re.S)))
    return a, b


def lignes_bande(page):
    t = o.brut(page)
    out = []
    for a in o.ASIDE.findall(t):
        for li in re.findall(r'<li\b.*?</li>', a, flags=re.S):
            out.append(norm(re.sub(r'<[^>]+>', '', li)))
    return out


def main():
    commit, suivies, V, reg = c.charger()
    erreurs = []
    lues = 0
    vues = 0
    for page in sorted(x['page'] for x in c.pages_suivies()['suivies']):
        if page.endswith('/index.html'):
            continue
        try:
            lignes = lignes_bande(page)
        except OSError:
            continue
        lues += 1
        ecran_colle, ecran_espace = None, None
        paires = []
        for rang, ligne in enumerate(lignes):
            if not re.match(r'(Changé|Données fixes|Ajout|Corrigé|Complété)\b', ligne):
                continue
            for m in PAIRE.finditer(ligne):
                x, y = norm(m.group(1)), norm(m.group(2))
                contexte = ligne[max(0, m.start() - 160):m.start()] + ligne[m.end():m.end() + 60]
                if len(x) < 4 or len(y) < 4 or '…' in x or '…' in y or '[' in x or '[' in y:
                    continue
                if any(re.search(r'[{}<>]|var\(|class=|^\.|\w--\w', s) for s in (m.group(1).strip(), m.group(2).strip())):
                    continue
                if AUTRE_PAGE.search(contexte) or 'retir' in contexte.lower():
                    continue
                paires.append((ligne, x, y, rang))
        paires_xy = [(l, x, y) for l, x, y, _ in paires]
        for i, (ligne, x, y, rang) in enumerate(paires):
            suite = paires_xy[i + 1:]
            if any(x2 == y or x2 in y or (len(y) >= 4 and y in x2) or c.ns(x2)[:12] == c.ns(y)[:12] for _, x2, _ in suite):
                continue
            if any(y in l for k, l in enumerate(lignes) if k != rang and re.match(r'(Changé|Retiré|Données fixes|Corrigé)\b', l)):
                continue
            if 'NNN' in y:
                continue
            if True:
                if ecran_colle is None:
                    ecran_colle, ecran_espace = textes_ecran(page)
                vues += 1
                dans = lambda s: bool(re.search(r'(?<!\w)' + re.escape(s) + r'(?!\w)', ecran_colle)
                                      or re.search(r'(?<!\w)' + re.escape(s) + r'(?!\w)', ecran_espace))
                if not dans(y):
                    erreurs.append({'page': page, 'genre': 'après manquant', 'ecran': '« %s » → « %s »' % (x, y),
                                    'attendu': 'l’écran montre « %s »' % y, 'bande': ligne[:300], 'avant': x, 'apres': y,
                                    'source': SRC})
                elif len(x) >= 10 and x not in y and dans(x) and not any(x in y2 for _, _, y2 in paires_xy):
                    erreurs.append({'page': page, 'genre': 'avant resté', 'ecran': '« %s » → « %s »' % (x, y),
                                    'attendu': 'l’écran ne montre plus « %s »' % x, 'bande': ligne[:300], 'avant': x, 'apres': y,
                                    'source': SRC})
    c.finir('bande-ecran', erreurs, ['%d pages lues, %d paires « avant » → « après » comparées' % (lues, vues)], commit)


if __name__ == '__main__':
    main()

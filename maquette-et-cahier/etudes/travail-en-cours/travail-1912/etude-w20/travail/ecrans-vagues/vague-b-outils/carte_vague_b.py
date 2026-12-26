"""Consigne de la carte de chaque page (carte/consignes-ecrans.md), corrigée pour la vague B (règles a38cd995 : huit fonctions,
« Paiement par lien » dans le forfait, place des documents déposés). Une consigne qui garde un texte périmé après les
corrections n'est pas reprise : la page suit alors la seule consigne de la vague B."""
import re

CARTE = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/carte/consignes-ecrans.md'
CORRECTIONS = [
    ("les neuf fonctions (89,00 €)", "les huit fonctions (69,00 €)"),
    ("Forfait + 9 fonctions", "Forfait + 8 fonctions"),
    ("cases des neuf fonctions", "cases des huit fonctions"),
    ("les neuf fonctions", "les huit fonctions"),
    ("neuf fonctions", "huit fonctions"),
    ("102,00 € ramenés à 79,00 €", "82,00 € ramenés à 79,00 €"),
    ("Plafond de 79 € HT par mois : −23,00 €", "Plafond de 79 € HT par mois : −3,00 €"),
    ("« Ajouter des fonctions »", "« Changer vos fonctions et vos options »"),
    ("place « 37 Mo sur 1 Go »", "place « 37 Mo utilisés sur 1 Go compris »"),
    ("Place des fichiers déposés", "Place des documents déposés"),
    ("place des fichiers", "place des documents déposés"),
    ("« demande la fonction « Paiement par lien » »", "le paiement par lien est dans le forfait et demande un compte Stripe connecté"),
    ("« dans la Complète » devient « avec « Paiement par lien » »", "« dans la Complète » s'ôte : le paiement par lien est dans le forfait"),
]
PERIMES = re.compile(r"neuf|−23,00|102,00|89,00 €|812 Mo|fichiers déposés|Votre place de fichiers|Paiement par lien » \)|"
                     r"« Paiement par lien » »|fonction « Paiement par lien »|Studio Marchal|Stock et fidélité|ni « Paiement en ligne »|"
                     r"84,00 €, total")


def consignes():
    out = {}
    for i, ligne in enumerate(open(CARTE, encoding='utf-8'), 1):
        m = re.match(r'- `([^`]+\.html)` : (.*)$', ligne.rstrip('\n'))
        if not m:
            continue
        t = m.group(2)
        faites = []
        for a, b in CORRECTIONS:
            if a in t:
                faites.append('« %s » devient « %s »' % (a, b))
                t = t.replace(a, b)
        out[m.group(1)] = {'ligne': i, 'texte': t, 'texte_de_la_carte': m.group(2), 'corrections': faites,
                           'perime': sorted(set(PERIMES.findall(t)))}
    return out


def segments(t):
    """Textes entre guillemets français, imbrication comprise : liste de (début, fin, texte intérieur)."""
    out, pile = [], []
    for i, ch in enumerate(t):
        if ch == '«':
            pile.append(i)
        elif ch == '»' and pile:
            d = pile.pop()
            if not pile:
                out.append((d, i + 1, t[d + 1:i].strip()))
    return out


def paires(t):
    """Paires (ancien, nouveau) que dit une consigne : « A » devient « B », « A » deviennent « B », « B » au lieu de « A »."""
    seg = segments(t)
    out = []
    for (d1, f1, a), (d2, f2, b) in zip(seg, seg[1:]):
        entre = t[f1:d2].strip()
        if entre in ('devient', 'deviennent', 'devient :'):
            out.append((a, b))
        elif entre == 'au lieu de':
            out.append((b, a))
    return out


if __name__ == '__main__':
    c = consignes()
    print(len(c), 'consignes ;', sum(1 for v in c.values() if v['perime']), 'restent périmées')
    for k, v in c.items():
        if v['perime']:
            print(k, v['perime'], v['texte'][:200])

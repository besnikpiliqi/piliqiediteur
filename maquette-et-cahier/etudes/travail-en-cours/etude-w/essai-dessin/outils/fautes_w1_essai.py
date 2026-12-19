"""Essai inverse de la porte des lots W : sept fautes posées sur la copie depot-negatif (jamais dans la maquette)."""
import os
import re
import sys
import time

EC = sys.argv[1].rstrip('/') + '/'
if '/etude-w/essai-dessin/depot-negatif/' not in os.path.abspath(EC) + '/':
    raise SystemExit('essai inverse : seulement dans etude-w/essai-dessin/depot-negatif/')
FICHE = EC + 'images-module-1d/images-module-05-E5.6-fiche-achat.html'
N510 = EC + 'images-module-05/N5.10-noter-le-paiement-vide.html'
ORIG = EC + 'images-module-05/E5.6-fiche-achat.html'


def une_fois(t, a, b):
    assert t.count(a) == 1, a[:60]
    return t.replace(a, b)


t = open(FICHE, encoding='utf-8').read()
# faute 1 : la ligne de bande du plan de Z011 (« Noter le paiement ») manque
t = re.sub(r'<li><b>Ajout</b> · bouton « Noter le paiement »[^<]*</li>', '', t, count=1)
# faute 2 : une ligne d'avant de la bande est réécrite
t = une_fois(t, 'Correction proposée</b> · <b>E', 'Correction proposée</b> · <b>Écran E')
open(FICHE, 'w', encoding='utf-8').write(t)
n = open(N510, encoding='utf-8').read()
# faute 3 : un texte de cet état (« Prélèvement ») manque à l'écran
n = une_fois(n, '<label style="display:block;margin:4px 0"><input type="radio" name="np-mode"> Prélèvement</label>', '')
# faute 4 : la première ligne de la bande n'est pas « Nouvel écran · … »
n = une_fois(n, '<b class="marque marque--nouveau">Nouvel écran</b> · ', '<b>Écran</b> · ')
open(N510, 'w', encoding='utf-8').write(n)
# faute 5 : la page d'origine de la page à part change
o = open(ORIG, encoding='utf-8').read()
open(ORIG, 'w', encoding='utf-8').write(o.replace('</body>', '<!-- changée -->\n</body>', 1))
# faute 6 : une page hors de tout plan s'ajoute
open(EC + 'images-module-05/E5.6-fiche-achat-essai-hors-plan.html', 'w', encoding='utf-8').write('<!doctype html><title>x</title>\n</html>\n')
# faute 7 : la page à part change après sa capture (ses images deviennent plus vieilles qu'elle)
time.sleep(1.1)
os.utime(FICHE)
print('sept fautes posées')

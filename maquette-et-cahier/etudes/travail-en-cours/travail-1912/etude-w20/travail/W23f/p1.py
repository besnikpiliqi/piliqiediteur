import re, sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W23c')
from lib import *
F = R + 'etude-w20/travail/W23f/'
PAGE = EC + 'images-module-14/R14.2-charges-collaboratrice.html'
av = open(F + 'avant/R14.2-charges-collaboratrice.html', encoding='utf-8').read()
tete, queue = decouper(av, '<div class="fi-stack">')
# la tête du W23c contient déjà les <style> sombre + mobile avant le fi-stack : on garde tout ce qui précède fi-stack
c = contenu_modele('modele-charges-cabinet.html', '<div class="fi-stack">')
mois = [('Janv.', 'J'), ('Févr.', 'F'), ('Mars', 'M'), ('Avr.', 'A'), ('Mai', 'M'), ('Juin', 'J'), ('Juil.', 'J'), ('Août', 'A'), ('Sept.', 'S'), ('Oct.', 'O'), ('Nov.', 'N'), ('Déc.', 'D')]
for long, court in mois:
    c = sub(c, '<th>%s</th>' % long, '<th><span class="m4">%s</span><span class="m1" aria-hidden="true">%s</span></th>' % (long, court))
# ordre : on reprend la tête telle quelle (menu, haut du dossier, onglets, rôle, styles), puis l'origine mot pour mot
nouveau = tete + c + queue
# bande
m = re.search(r'(<aside class="annotation"[^>]*>.*?<ul class="annotation__liste">)(.*?)(</ul></aside>)', nouveau, re.S)
print(m.group(2).count('<li>'))
open(F + 'bande-avant.txt', 'w', encoding='utf-8').write(m.group(2))
open(F + 'nouveau-sans-bande.html', 'w', encoding='utf-8').write(nouveau)
print(len(av), len(nouveau))

# ---- bande
lis = re.findall(r'<li>.*?</li>', m.group(2), re.S)
def garde(l):
    cles = ['Corrigé le 20/12/2026', 'Retiré</b> · « Types de charge »', '<b>F14.9</b>', '<b>F14.10</b>', 'telle que votre tableau de bord', 'les gestes de l’ancienne image',
            'devient « N° FAC-CAB', 'TVA de SAS Lebrun Mobile, 4e trimestre 2027', 'honoraires de novembre de SAS Lebrun Mobile', 'le bandeau « Écran proposé par le cabinet »']
    return not any(k in l for k in cles)
rest = [l for l in lis if garde(l)]
assert len(rest) == len(lis) - 10, (len(rest), len(lis))
tete_li = ['<li><b>Corrigé le 21/12/2026</b> · refusé par l’éditeur, refait à l’identique de l’écran d’origine, avec « Types de charge » et « Ajouter un type » (charges-et-tva.md l. 12 et l. 31).</li>',
           '<li><b>Changé</b> · le bandeau « Écran proposé par le cabinet » n’est pas montré (F14.1) ; sous les onglets, la page est l’écran de la maquette unique, tel quel : tuiles, filtres « Période », « Vue » et « Établissement », « Télécharger », « Ajouter une charge », « Types de charge », « Ajouter un type », « Ce qui est déjà saisi », « Charges de novembre 2027 » et « La TVA du mois ».</li>']
# la ligne « Modernisé » vient juste après la ligne de tête
idx = [i for i, l in enumerate(rest) if 'Modernisé' in l]
nouveau_li = tete_li[:1] + rest[:idx[0] + 1] + tete_li[1:] + rest[idx[0] + 1:]
nouveau = nouveau[:m.start(2)] + ''.join(nouveau_li) + nouveau[m.end(2):]
nouveau = sub(nouveau, '</head>', '<style>.chx-t thead,.rt>table>thead{overflow:visible}</style></head>')
assert 'FAC-CAB' not in nouveau[nouveau.index('<div class="fi-stack">'):]
assert 'Corrigé le 20/12' not in nouveau
open(PAGE, 'w', encoding='utf-8').write(nouveau)
print('page écrite', len(nouveau))

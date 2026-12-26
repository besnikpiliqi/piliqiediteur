import re
EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
p = EC + 'images-module-1/index.html'
s = open(p, encoding='utf-8').read()

def remplacer(avant, apres, n=1):
    global s
    c = s.count(avant)
    assert c == n, (avant, c, n)
    s = s.replace(avant, apres)

for ancre in ['A-creation-etape-3', 'B-cocher-je-vends', 'C1-refus-caisse-ouverte', 'C2-refus-mot-de-passe']:
    s, c = re.subn(r'[ \t]*<li><a href="#' + ancre + r'">[^\n]*</a></li>\n', '', s)
    assert c == 1, (ancre, c)
    s, c = re.subn(r'[ \t]*<section class="ecran" id="' + ancre + r'">(?:(?!<section ).)*?\n  </section>\n', '', s, flags=re.S)
    assert c == 1, (ancre, c)
remplacer('Temps 2 · création, étapes 3 et 4, et territoires', 'Temps 2 · création, étape 3, et territoires', 2)
# titre du sommaire, titre de la fiche et quatre textes de remplacement d'image
remplacer('étape 4, Récapitulatif', 'étape 3, Récapitulatif', 6)
remplacer('sa carte et «\xa0Je vends moi-même ici\xa0» (décochée), puis', 'sa carte, puis')
remplacer(', et «\xa0Votre vente\xa0» en lecture, avec le lien vers l’équipe', '')
remplacer('sans «\xa0Établissement principal\xa0» ni «\xa0Votre vente\xa0».', 'sans «\xa0Établissement principal\xa0».')
open(p, 'w', encoding='utf-8').write(s)

p = EC + 'images-module-1b/index.html'
s = open(p, encoding='utf-8').read()
s, c = re.subn(r'[ \t]*<li><a href="\.\./images-remises-p1-p2/A-creation-etape-3\.html"><code>A-creation-etape-3</code></a></li>\n', '', s)
assert c == 1, c
open(p, 'w', encoding='utf-8').write(s)
print('ok')

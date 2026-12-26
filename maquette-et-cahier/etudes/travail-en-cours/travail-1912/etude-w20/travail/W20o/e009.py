import sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20o')
from lib import *

p = Page('images-module-09/N9.8-a-rattraper.html')
p.titre('À rattraper · facture transmise')
p.nettoyer().css_marque()
css_ok(p)
m = re.search(r'<tr class=""><td class="" data-l="Établissement">Montreuil · Croix-de-Chavaux</td><td class="" data-l="Facture"><span class="apercu__cell"><b>FAC-MTR-2027-000384</b>.*?</tr>', p.s, re.S)
assert m
ligne = m.group(0)
neuf = ligne.replace('<span class="pastille pastille--attention pastille--petite"><span class="pastille__point"></span>Non transmise</span>',
                     '<span class="pastille pastille--ok pastille--petite"><span class="pastille__point"></span>Transmise</span>')
neuf = re.sub(r'<td class="" data-l=""><div class="barre-boutons">.*?</div></td></tr>$', '<td class="" data-l=""></td></tr>', neuf, flags=re.S)
assert neuf != ligne and 'Transmise' in neuf and 'Transmettre' not in neuf
p.rem(ligne, neuf)
p.rem('<span class="lecture__libelle">Factures à transmettre</span><span class="lecture__valeur">5</span>', '<span class="lecture__libelle">Factures à transmettre</span><span class="lecture__valeur">4</span>')
p.rem('<span class="lecture__libelle">TTC de ces factures</span><span class="lecture__valeur">7 379,00 €</span>', '<span class="lecture__libelle">TTC de ces factures</span><span class="lecture__valeur">6 194,60 €</span>')
p.rem('<span class="lecture__libelle">Émises du</span><span class="lecture__valeur">08/09/2027 au 27/09/2027</span>', '<span class="lecture__libelle">Émises du</span><span class="lecture__valeur">14/09/2027 au 27/09/2027</span>')
p.rem('<div class="fi-stack"><div class="pile-m5"><div class="fi-stack"><div class="pile-m5">', '<div class="fi-stack"><div class="pile-m5"><div class="fi-stack"><div class="pile-m5">' + alerte_ok('La facture FAC-MTR-2027-000384 est transmise à la plateforme : sa ligne passe à « Transmise ».'))
p.bande([
    li_nouveau('À rattraper · une facture transmise', 'la ligne de FAC-MTR-2027-000384 passe de « Non transmise » à « Transmise » ; les factures à transmettre passent de 5 à 4 (6 194,60 € TTC, émises du 14/09/2027 au 27/09/2027)', 'facture-electronique.md l. 100'),
    li_ajout('bandeau de réussite ; la ligne reste dans la liste, sans bouton « Transmettre »', 'facture-electronique.md l. 100'),
])
print(p.ecrire('images-module-09', 'N9.8-facture-ou-periode-rattrapee-ligne-passe-transmi'))

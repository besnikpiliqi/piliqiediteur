import sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20o')
from lib import *

p = Page('images-module-1d/images-module-08-E8.1-caisse-restauration-sur-place.html')
p.titre('Caisse · vente abandonnée')
p.nettoyer().css_marque()
css_ok(p)
p.rem_re(r'<ul class="pv-rep" data-repeteur="caisse">.*?</ul>',
         '<p class="ca-vide">%s<span>Aucun article. Scannez un code-barres, ou cliquez sur « Ajouter un produit » ou « Ajouter un service ».</span></p>' % icone('M3 3h2l.4 2M7 13h10l4-8H5.4M7 13 5.4 5M7 13l-2.293 2.293c-.63.63-.184 1.707.707 1.707H17m0 0a2 2 0 1 0 0 4 2 2 0 0 0 0-4Zm-8 2a2 2 0 1 1-4 0 2 2 0 0 1 4 0Z', 18))
p.rem_re(r'<div class="fi-fld full"><span class="lb">Totaux</span><div class="fi-ro">Total HT [^<]*</div></div>', '')
p.rem('<p class="pg-total">Total à payer <b>47,50 €</b></p>', '<p class="pg-total">Total à payer <b>0,00 €</b></p>')
p.rem_re(r'<input data-c="capv" data-j="0" inputmode="decimal" placeholder="[^"]*" value="47,50"/>', '<input data-c="capv" data-j="0" inputmode="decimal" placeholder="0,00" value=""/>')
p.rem('<button class="fi-btn lg" data-a="caenc" type="button">Encaisser</button>', '<button class="fi-btn lg" data-a="caenc" disabled="" type="button">Encaisser</button>')
p.rem_re(r'<button class="fi-btn danger" data-a="caab" type="button">.*?</button>', '')
p.rem('<div class="fi-stack">', '<div class="fi-stack">' + alerte_ok('Vente abandonnée : le panier est vidé, rien n’est encaissé. L’abandon est inscrit au journal des événements.'))
p.bande([
    li_nouveau('Caisse · après l’abandon d’une vente', 'le panier du restaurant est vidé (plus aucune ligne, total à payer 0,00 €, « Encaisser » éteint) et un bandeau dit que l’abandon est inscrit au journal des événements', 'caisse-et-clotures.md l. 87'),
    li_ajout('bandeau de réussite : « Vente abandonnée » ; l’abandon d’une vente s’inscrit au journal des événements, jamais un simple geste d’écran', 'caisse-et-clotures.md l. 87'),
])
print(p.ecrire('images-module-08', 'N8.1-caisse-apres-abandon-vente'))

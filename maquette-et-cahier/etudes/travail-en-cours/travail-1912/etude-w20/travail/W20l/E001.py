import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20l')
from lib import *
DEP='images-module-1d/images-module-10-E10.1-ajouter-une-charge-service-hors-de-france.html'
NOM='N10.1-fenetre-piece-charge-apercu-piece-detail-charge'
s=lire(DEP)
s=titre(s,'La pièce d’une charge · PILIQI')
s=strip_marques(s)
s=marque_css(s)
s=css_en_plus(s,CSS_LECTURE)
corps=('<p class="w20-meta">Pièce 1 sur 1 · facture-casque-audio.pdf</p><div class="w20-lec">'
 '<div class="w20-feuille" role="document" aria-label="Aperçu de la pièce"><div class="w20-entete"><div><h3>Boutique en ligne</h3><small>Vente à distance</small></div>'
 '<div style="text-align:right"><p><b>Facture N° BL-77120</b></p><p>du 23/11/2027</p></div></div>'
 '<p><small>Facturé à</small></p><p><b>L. Fontaine</b> · particulier</p>'
 '<table><thead><tr><th>Désignation</th><th class="r">Qté</th><th class="r">HT</th><th class="r">TVA 20 %</th><th class="r">TTC</th></tr></thead>'
 '<tbody><tr><td>Casque audio sans fil</td><td class="r">1</td><td class="r">108,25 €</td><td class="r">21,65 €</td><td class="r">129,90 €</td></tr></tbody>'
 '<tfoot><tr><td colspan="4">Total TTC</td><td class="r">129,90 €</td></tr></tfoot></table>'
 '<p class="w20-pied">Réglé le 23/11/2027 par carte bancaire.</p></div>'
 '<div class="w20-det"><h3>La charge</h3><p class="w20-note">Renvoyée au client · Mot du comptable : La facture est au nom d’un particulier et non de SAS Mobile Express : demandez au vendeur une facture au nom de la société (avec son numéro SIREN), puis déposez-la ici. Sans elle, la TVA ne peut pas être récupérée.</p>'
 '<dl><dt>Type</dt><dd>Fournitures</dd><dt>Fournisseur</dt><dd>Boutique en ligne</dd><dt>N° de la pièce</dt><dd>BL-77120</dd><dt>Date de la pièce</dt><dd>23/11/2027</dd>'
 '<dt>Établissement</dt><dd>Vincennes · Château</dd><dt>Mois de TVA</dt><dd>Novembre 2027</dd><dt>Saisie</dt><dd>du client · L. Fontaine</dd>'
 '<dt>HT</dt><dd>108,25 €</dd><dt>TVA</dt><dd>21,65 € (20 %)</dd><dt>TTC</dt><dd>129,90 €</dd><dt>TVA déductible</dt><dd>21,65 €</dd></dl></div></div>')
pied='<button class="fi-btn gray" data-a="mclose" type="button">Fermer</button>'
s=poser_voile(s,fenetre('La pièce',corps,pied,'w4'))
s=bande(s,[nouveau('Charges · la pièce d’une charge','fenêtre « La pièce » ouverte par « Voir la pièce » : la pièce déposée, lue à côté du détail de la charge','charges-et-tva.md l. 29–30'),
 ajout('la pièce d’une charge se lit avant sa validation : pièce facultative au dépôt, obligatoire pour valider, jusqu’à dix fichiers dans leur ordre (charges-et-tva.md l. 29–30).'),
 ajout('le mot du comptable d’une charge renvoyée au client, avec son état (charges-et-tva.md l. 45).')])
ecrire('images-module-10',NOM,s)
lien(NOM,'Fermer','depart')
lien(NOM,'×','depart') if False else None
sauver_liens()
print('ok',len(s))

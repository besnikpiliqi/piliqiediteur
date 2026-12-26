import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20l')
from lib import *
I='E110'
s=titre(lire(dep(I)),'Aperçu du PDF d’un avoir · PILIQI'); s=strip_marques(s); s=marque_css(s); s=css_en_plus(s,CSS_LECTURE)
feuille=('<div class="w20-feuille" role="document" aria-label="Aperçu de l’avoir"><div class="w20-entete"><div><h3>Mobile Express · Montreuil · Croix-de-Chavaux</h3>'
 '<p><small>4 place de la Croix-de-Chavaux, 93100 Montreuil<br>SIRET 005 569 900 00029 · montreuil@mobile-express.example</small></p></div>'
 '<div style="text-align:right"><p><b>AVOIR N° AV-MTR-2027-000038</b></p><p>du 02/12/2027</p></div></div>'
 '<p><small>Client</small></p><p><b>SAS Nettoyage Pro Est</b><br>34 rue du Commerce, 93100 Montreuil</p>'
 '<p style="margin-top:8px"><small>Document rectifié : facture FAC-MTR-2027-000408 du 01/12/2027</small></p>'
 '<table><thead><tr><th>Réf.</th><th>Article</th><th class="r">Qté</th><th class="r">PU HT</th><th class="r">Remise</th><th class="r">TVA</th><th class="r">Total HT</th></tr></thead>'
 '<tbody><tr><td>ECR-A15</td><td>Retour : écran de remplacement Galaxy A15</td><td class="r">1</td><td class="r">49,17 €</td><td class="r">—</td><td class="r">20 %</td><td class="r">49,17 €</td></tr></tbody></table>'
 '<div style="display:grid;grid-template-columns:1fr 1fr;gap:16px;align-items:start"><div><p><small>Crédit laissé au client : 59,00 €, imputable sur ses prochaines factures.</small></p></div>'
 '<table style="margin:0"><tbody><tr><td>Total HT</td><td class="r">49,17 €</td></tr><tr><td>TVA 20 %</td><td class="r">9,83 €</td></tr><tr><td><b>Total TTC</b></td><td class="r"><b>59,00 €</b></td></tr></tbody></table></div>'
 '<p class="w20-pied">Catégorie de l’opération : livraison de biens. Pénalités de retard : trois fois le taux d’intérêt légal ; indemnité forfaitaire pour frais de recouvrement : 40 € ; pas d’escompte.<br>'
 'SAS Mobile Express · SAS au capital de 30 000 € · siège : 112 rue Oberkampf, 75011 Paris · SIREN 005 569 900 · RCS Paris · n° de TVA FR07005569900 · Page 1 sur 1</p></div>')
corps='<p class="w20-meta">AV-MTR-2027-000038.pdf · 61 Ko · envoyé le 02/12/2027 à 11:02 à compta@sasnettoyagepr.example</p>'+feuille
a=poser_voile(s,fenetre_nouveau('Aperçu du PDF envoyé','Avoir AV-MTR-2027-000038',corps,'<a class="bouton bouton--secondaire" href="#">Fermer</a>'))
a=bande(a,[nouveau('Envois · aperçu du PDF d’un avoir','le PDF de l’avoir AV-MTR-2027-000038 tel qu’il est parti, lu dans une fenêtre : en-tête de l’établissement, client, document rectifié, lignes et totaux, pied de mentions','documents-de-vente.md l. 60–62'),
 ajout('un avoir, qui modifie la facture, en porte les mentions (art. 264, I, 5) et imprime à gauche des totaux le crédit qu’il laisse au client (documents-de-vente.md l. 99 et l. 107).'),
 ajout('un avoir à un professionnel montre par ligne la référence, l’article, la quantité, le PU HT, la remise, le taux de TVA et le total HT, sans total TTC par ligne (documents-de-vente.md l. 66).'),
 ajout('pied : identité de la société, mentions réglables (pénalités, indemnité forfaitaire de 40 €, pas d’escompte) et « Page x sur y » (documents-de-vente.md l. 45–46 et l. 62).')])
ecrire(dos(I),nom(I),a)
lien(nom(I),'Fermer','depart'); sauver_liens(); print('ok')

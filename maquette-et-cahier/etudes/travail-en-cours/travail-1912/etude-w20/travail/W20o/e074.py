import sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20o')
from lib import *

papier = ('<article class="w20-papier" aria-label="Note provisoire du séjour">'
          '<div class="ent"><div><b>Mobile Express · Vannes · Hôtel du Golfe</b>14 quai de l’Exemple, 56000 Vannes</div>'
          '<div style="text-align:right"><b>Mme Sophie Le Goff</b>Hôtel du Golfe · Chambre 12</div></div>'
          '<h2>Note provisoire</h2>'
          '<p><span class="filigrane">Sans valeur de ticket ni de facture</span></p>'
          '<p><small>Séjour du 01/12/2027 au 04/12/2027 (départ prévu) · 2 personnes · imprimée le 03/12/2027</small></p>'
          '<table class="resp"><thead><tr><th>Ligne</th><th>Origine</th><th>Ajoutée le</th><th class="num">TTC</th></tr></thead><tbody>'
          '<tr><td data-l="Ligne"><b>3 nuitées · Chambre 12</b><br><small>110,00 € par nuit</small></td><td data-l="Origine">Ouverture du séjour</td><td data-l="Ajoutée le">01/12/2027 15:30</td><td class="num" data-l="TTC">330,00 €</td></tr>'
          '<tr><td data-l="Ligne"><b>Dîner · Sur place</b></td><td data-l="Origine">Caisse du restaurant · C. Roux</td><td data-l="Ajoutée le">02/12/2027 20:42</td><td class="num" data-l="TTC">58,00 €</td></tr>'
          '<tr><td data-l="Ligne"><b>Bar · 2 verres de vin</b></td><td data-l="Origine">Caisse du bar · M. Berthier</td><td data-l="Ajoutée le">02/12/2027 21:05</td><td class="num" data-l="TTC">14,00 €</td></tr>'
          '<tr><td data-l="Ligne"><s><b>Bar · 1 bière</b></s><br><small>Annulée par S. Haddad le 02/12/2027 à 21:31 · motif : Erreur de saisie</small></td><td data-l="Origine">Caisse du bar · M. Berthier</td><td data-l="Ajoutée le">02/12/2027 21:14</td><td class="num" data-l="TTC"><s>6,00 €</s></td></tr>'
          '<tr><td data-l="Ligne"><b>Taxe de séjour</b><br><small>2 personne(s) × 3 nuit(s) × 0,99 €</small></td><td data-l="Origine">Calculée à la facturation</td><td data-l="Ajoutée le">—</td><td class="num" data-l="TTC">5,94 €</td></tr>'
          '</tbody></table>'
          '<div style="margin-top:12px"><div class="tot"><span>Nuitées</span><span>330,00 €</span></div><div class="tot"><span>Consommations</span><span>72,00 €</span></div><div class="tot"><span>Taxe de séjour</span><span>5,94 €</span></div>'
          '<div class="tot tot--fort"><span>Total provisoire</span><span>407,94 €</span></div></div>'
          '<div class="pied">Cette note n’est ni un ticket ni une facture : le séjour est en cours, sans valeur fiscale. Le ticket ou la facture est émis au départ, avec « Facturer le séjour ».</div></article>')

apercu('images-module-08/N8.11-sejour-en-cours.html', 'images-module-08', 'N8.11-apercu-pdf-note-provisoire-sejour',
       'Aperçu du PDF · note provisoire du séjour', 'Aperçu du PDF · Note provisoire', 'Mme Sophie Le Goff · Hôtel du Golfe · Chambre 12', papier,
       [li_nouveau('Aperçu du PDF · note provisoire d’un séjour', 'la note imprimée du séjour de Mme Le Goff, avec les lignes de la fiche (la ligne annulée reste tracée), sans valeur de ticket ni de facture', 'hebergement-chantiers-location.md l. 56'),
        li_ajout('mention « Sans valeur de ticket ni de facture » : aucun ticket, aucune facture, aucune TVA tant que le séjour est en cours', 'hebergement-chantiers-location.md l. 54 et l. 56')])

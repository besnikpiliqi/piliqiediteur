import sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20o')
from lib import *

papier = ('<article class="w20-papier" aria-label="Attestation d’assurance décennale">'
          '<div class="ent"><div><b>Mutuelle du Bâtiment de l’Ouest</b>Assureur</div><div style="text-align:right"><b>Contrat DEC-2027-48120</b>Assurance de responsabilité décennale</div></div>'
          '<h2>Attestation d’assurance décennale</h2>'
          '<p><small>Fichier déposé : attestation-DEC-2027-48120.pdf</small></p>'
          '<p>La Mutuelle du Bâtiment de l’Ouest atteste que l’entreprise <b>SAS Mobile Express</b> est titulaire du contrat <b>DEC-2027-48120</b>, qui garantit sa responsabilité décennale (code des assurances, L. 243-1 et L. 243-2).</p>'
          '<table><tbody>'
          '<tr><th>Période de validité</th><td>du 01/01/2027 au 31/12/2027</td></tr>'
          '<tr><th>Activités couvertes</th><td>Plomberie, électricité, carrelage, peinture, plâtrerie, maçonnerie</td></tr>'
          '<tr><th>Couverture géographique</th><td>France métropolitaine</td></tr>'
          '</tbody></table>'
          '<p style="margin-top:12px">La garantie couvre les chantiers ouverts pendant sa période de validité (code des assurances, A. 243-3).</p>'
          '<div class="pied">Attestation à joindre à tout devis ou à toute facture de travaux soumis à l’assurance décennale (code des assurances, L. 243-2).</div></article>')

apercu('images-module-08/N8.10-attestations-d-assurance.html', 'images-module-08', 'N8.10-apercu-pdf-attestation-assurance-deposee',
       'Aperçu du PDF · attestation d’assurance décennale', 'Aperçu du PDF · Attestation d’assurance décennale',
       'Mutuelle du Bâtiment de l’Ouest · contrat DEC-2027-48120', papier,
       [li_nouveau('Aperçu du PDF · attestation d’assurance déposée', 'le fichier déposé par la société pour le contrat DEC-2027-48120, ouvert par « Voir » : assureur, numéro du contrat, période de validité, activités couvertes, couverture géographique', 'hebergement-chantiers-location.md l. 92'),
        li_ajout('mention de la pièce à joindre à tout devis ou toute facture de travaux soumis à l’assurance décennale', 'hebergement-chantiers-location.md l. 93')])

import sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20o')
from lib import *

papier = ('<article class="w20-papier" aria-label="Contrat de location CTR-LOR-2027-000014">'
          '<div class="ent"><div><b>Mobile Express · Lorient · Location</b>Loueur</div><div style="text-align:right"><b>Atelier Menuiserie Le Gall</b>Locataire</div></div>'
          '<h2>Contrat de location CTR-LOR-2027-000014</h2>'
          '<p><small>Signé sur papier le 28/10/2027</small></p>'
          '<table><tbody>'
          '<tr><th>Objet loué</th><td>Mini-pelle 1,8 t</td></tr>'
          '<tr><th>Durée</th><td>du 01/11/2027 au 31/01/2028</td></tr>'
          '<tr><th>Prix</th><td>480,00 € TTC par mois</td></tr>'
          '<tr><th>Périodicité des loyers</th><td>Mensuelle, le 1er de chaque mois</td></tr>'
          '<tr><th>Dépôt de garantie</th><td>500,00 €</td></tr>'
          '<tr><th>Moyen de transport</th><td>Non</td></tr>'
          '</tbody></table>'
          '<h3>Conditions de restitution</h3>'
          '<p>Le bien est restitué à la fin du contrat. Le dépôt de garantie, qui n’est ni une vente ni le paiement d’une facture, est rendu à la restitution, déduction faite d’un loyer resté dû ou de l’indemnité d’un dommage au bien loué.</p>'
          '<div class="sig"><div>Le loueur<br><span class="trait"></span></div><div>Le locataire<br><span class="trait"></span></div></div>'
          '<div class="pied">Contrat numéroté à sa signature dans la série CTR de l’établissement.</div></article>')

apercu('images-module-08/N8.8-contrat-de-location.html', 'images-module-08', 'N8.8-apercu-pdf-contrat-location',
       'Aperçu du PDF · contrat de location', 'Aperçu du PDF · Contrat de location', 'CTR-LOR-2027-000014 · Atelier Menuiserie Le Gall', papier,
       [li_nouveau('Aperçu du PDF · contrat de location', 'le contrat CTR-LOR-2027-000014 imprimé en PDF, ouvert par « Contrat (PDF) » : objet loué, durée, prix, périodicité des loyers, dépôt et conditions de restitution, signatures', 'hebergement-chantiers-location.md l. 113 et l. 114'),
        li_ajout('numéro de la série « CTR », donné à la signature, par établissement et par année', 'hebergement-chantiers-location.md l. 113'),
        li_ajout('conditions de restitution : le dépôt est rendu déduction faite d’un loyer dû ou d’une indemnité pour dommage', 'hebergement-chantiers-location.md l. 102 à l. 106')])

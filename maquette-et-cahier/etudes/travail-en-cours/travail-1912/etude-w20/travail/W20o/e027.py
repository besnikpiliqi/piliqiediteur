import sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20o')
from lib import *

p = Page('images-module-08/N8.1-taxe-de-sejour-etats-et-reversements.html')
p.titre('Aperçu du PDF · état de la taxe de séjour')
p.nettoyer().css_marque().css_papier()

lignes = [
    ('01/09 au 03/09', 'perçue le 01/09/2027 · FAC-VGO-2027-000171', 'Hôtel du Golfe', '14 quai de l’Exemple, 56000 Vannes', '4', '2 exonérés (mineurs)', '2', '', '3,60 €', '0,36 €', '3,96 €'),
    ('02/09 au 07/09', 'perçue le 02/09/2027 · FAC-VGO-2027-000172', 'Meublé Les Remparts', '6 rue de l’Exemple, 56000 Vannes · déclaration M5600417', '4', '', '5', '150,30 € HT la nuitée', '37,58 €', '3,76 €', '41,34 €'),
    ('03/09 au 06/09', 'perçue le 03/09/2027 · TK-VGO-2027-004531', 'Chambre d’hôtes La Vigie', '3 impasse de l’Exemple, 56000 Vannes', '2', '', '3', '', '4,20 €', '0,42 €', '4,62 €'),
    ('04/09 au 10/09', 'perçue le 04/09/2027 · FAC-VGO-2027-000174', 'Hôtel du Golfe', '14 quai de l’Exemple, 56000 Vannes', '2', '', '6', '', '10,80 €', '1,08 €', '11,88 €'),
    ('05/09 au 12/09', 'perçue le 05/09/2027 · FAC-VGO-2027-000175', 'Meublé Les Remparts', '6 rue de l’Exemple, 56000 Vannes · déclaration M5600417', '3', '', '7', '130,00 € HT la nuitée', '45,57 €', '4,56 €', '50,13 €'),
    ('06/09 au 08/09', 'perçue le 06/09/2027 · TK-VGO-2027-004540', 'Hôtel du Golfe', '14 quai de l’Exemple, 56000 Vannes', '3', '', '2', '', '5,40 €', '0,54 €', '5,94 €'),
]
tr = ''
for (dates, perc, nom, adr, pers, exo, nuits, prix, comm, dep, tot) in lignes:
    tr += ('<tr><td data-l="Séjour">Du %s<br><small>%s</small></td>'
           '<td data-l="Hébergement"><b>%s</b><br><small>%s</small></td>'
           '<td class="num" data-l="Personnes">%s%s</td>'
           '<td class="num" data-l="Nuitées">%s%s</td>'
           '<td class="num" data-l="Communale">%s</td><td class="num" data-l="Dép. 10 %%">%s</td><td class="num" data-l="Total">%s</td></tr>'
           % (dates, perc, nom, adr, pers, ('<br><small>%s</small>' % exo) if exo else '', nuits, ('<br><small>%s</small>' % prix) if prix else '', comm, dep, tot))

papier = ('<article class="w20-papier" aria-label="État de la taxe de séjour · septembre 2027">'
          '<div class="ent"><div><b>Mobile Express · Vannes · Hôtel du Golfe</b>14 quai de l’Exemple, 56000 Vannes</div>'
          '<div style="text-align:right"><b>Commune de Vannes</b>Taxe de séjour au réel</div></div>'
          '<h2>État de la taxe de séjour · septembre 2027</h2>'
          '<p><small>Période du 01/09/2027 au 30/09/2027 · état établi le 01/10/2027 · à reverser avant le 10/10/2027 · 64 séjours · total de la période : 701,34 €</small></p>'
          '<table class="resp"><colgroup><col style="width:15%"><col style="width:27%"><col style="width:15%"><col style="width:14%"><col style="width:10%"><col style="width:9%"><col style="width:10%"></colgroup><thead><tr><th>Séjour</th><th>Hébergement</th><th class="num">Personnes</th><th class="num">Nuitées</th><th class="num">Communale</th><th class="num">Dép. 10 %</th><th class="num">Total</th></tr></thead>'
          '<tbody>' + tr + '</tbody>'
          '<tfoot><tr><td colspan="4" data-l="Page 1">Total de la page 1 · à reporter</td><td class="num" data-l="Communale">107,15 €</td><td class="num" data-l="Dép. 10 %">10,72 €</td><td class="num" data-l="Total">117,87 €</td></tr></tfoot></table>'
          '<div class="pied">État de la période arrêté le 01/10/2027 : il ne change plus. Il se garde dix ans. Page 1 sur 5.</div></article>')

p.voile(fenetre_lecture('Aperçu du PDF · État de la taxe de séjour', 'Vannes · Hôtel du Golfe · septembre 2027', papier))

p.bande([
    li_nouveau('Aperçu du PDF · état de la taxe de séjour', 'la première page de l’état de septembre 2027, établi le 01/10/2027, ouverte par « Télécharger » sur la ligne « Reversé » de septembre', 'hebergement-chantiers-location.md l. 45 ; emails-audit-fichiers.md l. 58'),
    li_ajout('colonnes du PDF : date du début du séjour, date de la perception, hébergement et adresse, personnes et exonérés avec leur motif, nuitées, prix de la nuitée d’un hébergement non classé, montant collecté et part départementale, numéro de déclaration du meublé', 'hebergement-chantiers-location.md l. 45'),
    li_ajout('« Un état établi ne change plus » ; l’état se garde dix ans', 'hebergement-chantiers-location.md l. 45 et l. 46'),
])
f = p.ecrire('images-module-08', 'N8.1-apercu-pdf-etat-taxe-sejour')
print(f)

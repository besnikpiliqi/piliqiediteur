import sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20o')
from lib import *

papier = ('<article class="w20-papier" aria-label="Aperçu de la facture de situation n° 2">'
          '<div class="ent"><div><b>Mobile Express · Rennes · Rénovation</b>Entreprise de travaux</div>'
          '<div style="text-align:right"><b>M. et Mme Le Bihan</b>8 rue de l’Exemple, 35000 Rennes</div></div>'
          '<h2>Facture de situation n° 2</h2>'
          '<p><span class="filigrane">Aperçu</span> <small>Sans numéro : la facture est numérotée à son émission, dans la série FAC · date de la situation 03/12/2027 · devis DEV-RRN-2027-000058</small></p>'
          '<table class="resp"><thead><tr><th>Ligne du devis</th><th class="num">TTC au devis</th><th class="num">Avancement cumulé</th><th class="num">TTC de la situation</th></tr></thead><tbody>'
          '<tr><td data-l="Ligne du devis"><b>Salle de bains</b></td><td class="num" data-l="TTC au devis">12 000,00 €</td><td class="num" data-l="Avancement cumulé">60 % → 85 %</td><td class="num" data-l="TTC de la situation">3 000,00 €</td></tr>'
          '<tr><td data-l="Ligne du devis"><b>Cuisine</b></td><td class="num" data-l="TTC au devis">6 000,00 €</td><td class="num" data-l="Avancement cumulé">60 % → 85 %</td><td class="num" data-l="TTC de la situation">1 500,00 €</td></tr>'
          '<tr><td data-l="Ligne du devis"><b>Peinture des pièces</b></td><td class="num" data-l="TTC au devis">2 000,00 €</td><td class="num" data-l="Avancement cumulé">60 % → 85 %</td><td class="num" data-l="TTC de la situation">500,00 €</td></tr>'
          '</tbody></table>'
          '<div style="margin-top:12px">'
          '<div class="tot"><span>Total TTC de la situation</span><b>5 000,00 €</b></div>'
          '<div class="tot"><span>Montant HT</span><span>4 545,45 €</span></div>'
          '<div class="tot"><span>TVA à 10 %</span><span>454,55 €</span></div>'
          '<div class="tot"><span>Retenue de garantie (5 % du TTC)</span><span>− 250,00 €</span></div>'
          '<div class="tot"><span>Acomptes imputés</span><span>− 0,00 € (3 000,00 € déjà imputés sur la situation n° 1)</span></div>'
          '<div class="tot tot--fort"><span>Net à payer</span><span>4 750,00 €</span></div></div>'
          '<h3>Mentions</h3><ul>'
          '<li>Certification du client portée sur le devis n° DEV-RRN-2027-000058 accepté le 12/07/2027.</li>'
          '<li>Pénalités de retard : 3 fois le taux d’intérêt légal ; indemnité forfaitaire de recouvrement : 40 € ; pas d’escompte.</li></ul>'
          '<h3>Pièce jointe</h3>'
          '<div class="cadre">Attestation d’assurance décennale : Mutuelle du Bâtiment de l’Ouest · DEC-2027-48120, en vigueur au 03/12/2027. Le PDF s’achève par elle.</div>'
          '<div class="pied">Page 1 sur 2</div></article>')

apercu('images-module-08/N8.5-nouvelle-situation.html', 'images-module-08', 'N8.5-apercu-avant-emission-situation-travaux-ou-factu',
       'Aperçu avant émission · situation n° 2', 'Aperçu avant émission · Situation n° 2', 'M. et Mme Le Bihan · rien n’est émis tant que vous n’avez pas émis la situation', papier,
       [li_nouveau('Aperçu avant émission · situation de travaux', 'la facture de situation n° 2 du chantier Le Bihan telle qu’elle s’imprimera, sans numéro (le brouillon est numéroté à son émission) et marquée « Aperçu », ouverte par « Aperçu »', 'hebergement-chantiers-location.md l. 67 ; documents-de-vente.md l. 25'),
        li_ajout('numéro de situation, avancement de chacune des lignes, acomptes déduits, retenue de garantie, net à payer', 'hebergement-chantiers-location.md l. 67 et l. 75'),
        li_ajout('mentions de la facture (pénalités, indemnité forfaitaire, pas d’escompte) et attestation d’assurance décennale en pièce jointe, le PDF s’achevant par elle', 'documents-de-vente.md l. 46 et l. 62 ; hebergement-chantiers-location.md l. 93')])

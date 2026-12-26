import sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20o')
from lib import *

papier = ('<article class="w20-papier" aria-label="Extrait Kbis du 12/11/2027">'
          '<div class="ent"><div><b>Extrait Kbis</b>Registre du commerce et des sociétés</div><div style="text-align:right"><b>Délivré le 12/11/2027</b>Moins de trois mois</div></div>'
          '<h2>SAS Mobile Express</h2>'
          '<table><tbody>'
          '<tr><th>SIREN</th><td>005 569 900</td></tr>'
          '<tr><th>Forme juridique</th><td>Société par actions simplifiée</td></tr>'
          '<tr><th>Siège</th><td>112 rue Oberkampf, 75011 Paris</td></tr>'
          '<tr><th>Représentant légal</th><td>S. Haddad</td></tr>'
          '</tbody></table>'
          '<div class="pied">Pièce chiffrée, ouverte dans la page et jamais téléchargée ; elle s’efface 30 jours après la décision.</div></article>')

apercu('images-module-25/N25.9-recuperation-recue.html', 'images-module-25', 'N25.9-piece-demandeur-ouverte-dans-page-kbis-piece-ide',
       'Pièce du demandeur · extrait Kbis', 'Pièce du demandeur · Extrait Kbis du 12/11/2027', 'Récupération de l’accès du propriétaire · SAS Mobile Express', papier,
       [li_nouveau('Pièce du demandeur ouverte dans la page', 'l’extrait Kbis du demandeur (S. Haddad), lu dans une fenêtre de la page sans téléchargement ; la pièce d’identité et le mandat s’ouvrent de la même façon', 'administration-de-l-editeur.md l. 48'),
        li_ajout('pièce chiffrée, jamais téléchargée, effacée 30 jours après la décision ; aucun bouton de téléchargement', 'administration-de-l-editeur.md l. 48 ; emails-audit-fichiers.md l. 114')])

import sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20o')
from lib import *

papier = ('<article class="w20-papier" aria-label="Accusé de réception de la période du 21/11/2027 au 30/11/2027">'
          '<div class="ent"><div><b>SUPER PDP</b>Plateforme agréée</div><div style="text-align:right"><b>SAS Mobile Express</b>SIREN 005 569 900</div></div>'
          '<h2>Accusé de réception · e-reporting</h2>'
          '<table><tbody>'
          '<tr><th>Période</th><td>du 21/11/2027 au 30/11/2027</td></tr>'
          '<tr><th>Numéro de transmission</th><td>TR-005569900-20271130-T1</td></tr>'
          '<tr><th>État</th><td>Déposée</td></tr>'
          '<tr><th>Base HT déclarée</th><td>32 484,81 €</td></tr>'
          '<tr><th>TVA déclarée</th><td>4 815,00 €</td></tr>'
          '</tbody></table>'
          '<div class="pied">Fichier reçu de la plateforme, gardé tel quel pendant dix ans, même après la déconnexion.</div></article>')

apercu('images-module-09/N9.6-e-reporting-detail-de-la-periode.html', 'images-module-09', 'N9.6-accuse-reception-periode-e-reporting-fichier',
       'Accusé de réception · période d’e-reporting', 'Accusé de réception · Période du 21/11/2027 au 30/11/2027', 'Fichier reçu de la plateforme SUPER PDP', papier,
       [li_nouveau('Accusé de réception d’une période d’e-reporting', 'le fichier reçu de la plateforme pour la période du 21/11/2027 au 30/11/2027 : numéro de transmission, état « Déposée », totaux déclarés', 'emails-audit-fichiers.md l. 48 ; facture-electronique.md l. 26 et l. 100'),
        li_ajout('le fichier se garde tel quel dix ans, même après la déconnexion de la plateforme', 'emails-audit-fichiers.md l. 48 ; facture-electronique.md l. 26')])

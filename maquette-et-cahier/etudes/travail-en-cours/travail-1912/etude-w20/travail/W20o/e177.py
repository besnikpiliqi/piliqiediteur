import sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20o')
from lib import *

papier = ('<article class="w20-papier" aria-label="Attestation individuelle de l’éditeur">'
          '<div class="ent"><div><b>PILIQI</b>Éditeur du logiciel<br><span class="a-completer">[Dénomination de l’éditeur]</span></div>'
          '<div style="text-align:right"><b>Montreuil · Croix-de-Chavaux</b>SAS Mobile Express<br>SIRET 005 569 900 00029</div></div>'
          '<h2>Attestation individuelle de l’éditeur</h2>'
          '<p><small>Caisse sécurisée · version majeure 1 (versions 1.x)</small></p>'
          '<p>Je soussigné <span class="a-completer">[nom]</span>, représentant légal de <span class="a-completer">[Dénomination de l’éditeur]</span>, atteste que le logiciel PILIQI, en sa version 1.4.0, utilisé par l’établissement Montreuil · Croix-de-Chavaux de la société SAS Mobile Express, satisfait aux conditions d’inaltérabilité, de sécurisation, de conservation et d’archivage des données exigées pour les logiciels de caisse (CGI, art. 286, I, 3° bis).</p>'
          '<table><tbody>'
          '<tr><th>Établissement</th><td>Montreuil · Croix-de-Chavaux</td></tr>'
          '<tr><th>SIRET</th><td>005 569 900 00029</td></tr>'
          '<tr><th>Version de PILIQI</th><td>1.4.0</td></tr>'
          '<tr><th>Version majeure</th><td>1 (versions 1.x)</td></tr>'
          '<tr><th>Date d’acquisition</th><td>12/03/2027</td></tr>'
          '<tr><th>Établie le</th><td>15/01/2027</td></tr>'
          '</tbody></table>'
          '<div class="sig"><div>Fait à <span class="a-completer">[lieu]</span>, le 15/01/2027<br><span class="a-completer">[nom]</span>, représentant légal de <span class="a-completer">[Dénomination de l’éditeur]</span></div><div><span class="trait"></span><br><small>Signature</small></div></div>'
          '<div class="pied">Attestation individuelle, conforme au modèle de l’administration (BOI-TVA-DECLA-30-10-30, § 370 à 390). L’ancienne version reste téléchargeable.</div></article>')

apercu('images-module-1d/images-module-25-E25.9-attestation-version-majeure-et-signataire.html', 'images-module-25', 'N25.9-pdf-attestation-individuelle-editeur-version-maj',
       'Aperçu du PDF · attestation individuelle de l’éditeur', 'Aperçu du PDF · Attestation individuelle de l’éditeur', 'Montreuil · Croix-de-Chavaux · version majeure 1', papier,
       [li_nouveau('PDF · attestation individuelle de l’éditeur', 'l’attestation de la version majeure 1 pour Montreuil · Croix-de-Chavaux, au nom du représentant légal de l’éditeur, avec la date d’acquisition', 'caisse-et-clotures.md l. 114 et l. 115'),
        li_ajout('établissement, SIRET, version de PILIQI, version majeure, date d’acquisition (validation de la société ou création de l’établissement), date d’établissement, signature du représentant légal', 'caisse-et-clotures.md l. 114'),
        li_ajout('attestation individuelle conforme au modèle de l’administration ; l’ancienne version reste téléchargeable', 'caisse-et-clotures.md l. 114 et l. 115')])

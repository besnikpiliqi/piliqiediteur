import sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20o')
from lib import *

papier = ('<article class="w20-papier" aria-label="Modèle d’attestation de l’éditeur, version majeure 1">'
          '<div class="ent"><div><b>PILIQI</b>Éditeur du logiciel<br><span class="a-completer">[Dénomination de l’éditeur]</span></div>'
          '<div style="text-align:right"><b>Modèle · version majeure 1</b>versions 1.x</div></div>'
          '<h2>Attestation individuelle de l’éditeur</h2>'
          '<p><small>Caisse sécurisée · modèle à signer par le représentant légal de l’éditeur</small></p>'
          '<p>Je soussigné <span class="a-completer">[nom du représentant légal]</span>, représentant légal de <span class="a-completer">[Dénomination de l’éditeur]</span>, atteste que le logiciel PILIQI, en ses versions 1.x, utilisé par l’établissement désigné ci-dessous, satisfait aux conditions d’inaltérabilité, de sécurisation, de conservation et d’archivage des données exigées pour les logiciels de caisse (CGI, art. 286, I, 3° bis).</p>'
          '<table><tbody>'
          '<tr><th>Établissement</th><td><span class="a-completer">[établissement]</span></td></tr>'
          '<tr><th>Société</th><td><span class="a-completer">[société]</span></td></tr>'
          '<tr><th>SIRET</th><td><span class="a-completer">[SIRET]</span></td></tr>'
          '<tr><th>Version de PILIQI</th><td><span class="a-completer">[version]</span></td></tr>'
          '<tr><th>Date d’acquisition</th><td><span class="a-completer">[date de la validation de la société, ou de la création de l’établissement]</span></td></tr>'
          '</tbody></table>'
          '<div class="sig"><div>Fait à <span class="a-completer">[lieu]</span>, le <span class="a-completer">[date]</span><br><span class="a-completer">[nom du représentant légal]</span></div><div><span class="trait"></span><br><small>Signature</small></div></div>'
          '<div class="pied">Modèle signé une fois par version majeure ; chaque attestation se délivre ensuite d’elle-même, établissement par établissement (BOI-TVA-DECLA-30-10-30, § 370 à 390).</div></article>')

apercu('images-module-25/N25.15-attestations-liste.html', 'images-module-25', 'N25.15-pdf-modele-attestation-editeur-version-majeure-1',
       'Aperçu du PDF · modèle d’attestation de l’éditeur', 'Aperçu du PDF · Modèle d’attestation de l’éditeur', 'Version majeure 1.x · modèle à signer', papier,
       [li_nouveau('PDF · modèle d’attestation de l’éditeur', 'le modèle de la version majeure 1, que le représentant légal de l’éditeur signe une fois ; les champs de l’établissement se remplissent à la délivrance de chaque attestation', 'caisse-et-clotures.md l. 114 ; administration-de-l-editeur.md l. 67'),
        li_ajout('champs entre crochets : établissement, société, SIRET, version, date d’acquisition, lieu, date et nom du signataire', 'caisse-et-clotures.md l. 114')])

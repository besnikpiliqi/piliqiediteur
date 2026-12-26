import sys; sys.path.insert(0,"/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W21")
from h import *
p='images-module-16/N16.7-plan-standard-du-cabinet'
s=lire(p)
s=rep(s,'La comptabilité d’une société tenue dans PILIQI garde le plan de PILIQI.','La comptabilité d’une société tenue dans PILIQI suit son propre plan : la liste de PILIQI et ses subdivisions.')
fin='</header><section class="carte"><p class="plan-chapeau">'
s=rep(s,fin,'</header><div class="bloc-onglets13"><div class="filtres"><button type="button" class="filtre filtre--actif">Plan standard</button><button type="button" class="filtre">Modèle de la plaquette</button></div></div><section class="carte"><p class="plan-chapeau">')
s=repl_li(s,'ne se personnalise pas','<li><b>Ajout</b> · le plan d’un dossier tenu par le cabinet est ce plan standard ; la comptabilité d’une société tenue dans PILIQI suit son propre plan, la liste de PILIQI et ses subdivisions (production-comptable-du-cabinet.md l. 18 ; comptabilite-cloture-banque-et-tresorerie.md l. 55).</li>')
s=li_en_tete(s,'<li><b>Corrigé le 20/12/2026</b> · la phrase sur la comptabilité d’une société dit qu’elle suit son propre plan, la liste de PILIQI et ses subdivisions ; la rangée d’onglets « Plan standard » et « Modèle de la plaquette » s’ajoute en tête du contenu, pour le propriétaire seul (production-comptable-du-cabinet.md l. 18 ; comptabilite-cloture-banque-et-tresorerie.md l. 55 ; equipe-du-cabinet.md l. 52).</li>')
ecrire(p,s)
# B9
p='images-module-17/N17.3-livrables-composer-et-attestation'
s=lire(p)
s=rep(s,'<small>Modèle du cabinet · empreinte 41be…77c0</small></span><span class="liste13__gestes"><span class="pastille pastille--ok"><span class="pastille__point"></span>Composée</span>','<small>Modèle du cabinet · Projet jusqu’à l’attestation signée</small></span><span class="liste13__gestes"><span class="pastille pastille--ok"><span class="pastille__point"></span>Composée · projet</span>')
s=li_en_tete(s,'<li><b>Corrigé le 20/12/2026</b> · sur la ligne « Plaquette », « Modèle du cabinet · Projet jusqu’à l’attestation signée » et la pastille « Composée · projet » remplacent l’empreinte et « Composée » : chaque page de la plaquette porte « Projet » tant que l’attestation n’est pas signée (production-comptable-du-cabinet.md l. 37).</li>')
ecrire(p,s)

import sys; sys.path.insert(0,"/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W21")
from h import *
p='images-module-11/N11.3-saisie-compte-hors-plan'
s=lire(p)
s=rep(s,'champ__saisie--erreur" value="6999"','champ__saisie--erreur" value="9010"')
s=rep(s,'<p>Ce compte n’est pas dans le plan de comptes.</p>','<p>Ce numéro ne prolonge aucun compte du plan comptable : une subdivision commence par le numéro d’un compte d’au moins trois chiffres.</p>')
s=sans_marques(s)
s=repl_li(s,'<b>Q11.3</b>, recommandation appliquée (a)','<li><b>Q11.3</b>, décision de l’éditeur du 20/12/2026 : le plan de comptes de la société se complète de ses subdivisions : la liste datée des comptes de PILIQI, gardée entière, que complètent les subdivisions de la société, et les comptes auxiliaires des clients et des fournisseurs (comptabilite-cloture-banque-et-tresorerie.md l. 56).</li>')
s=repl_li(s,'Un compte que le plan de comptes de PILIQI ne connaît pas','<li><b class="marque marque--nouveau">Nouveau</b> · <b>N11.3</b> · Un numéro (« 9010 ») qui ne prolonge aucun compte du plan, d’au moins trois chiffres : le champ est marqué, le message de la règle le dit ; aucun compte ne s’ouvre (comptabilite-cloture-banque-et-tresorerie.md l. 56).</li>')
s=li_en_tete(s,'<li><b>Corrigé le 20/12/2026</b> · le compte refusé devient « 9010 » et son message dit qu’une subdivision commence par le numéro d’un compte d’au moins trois chiffres ; la ligne Q11.3 dit que le plan de la société se complète de ses subdivisions ; le liseré « Ajout » du menu part (comptabilite-cloture-banque-et-tresorerie.md l. 56).</li>')
ecrire(p,s)

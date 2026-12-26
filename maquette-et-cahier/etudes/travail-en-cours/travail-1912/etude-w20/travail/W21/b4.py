import sys; sys.path.insert(0,"/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W21")
from h import *
p='images-module-11/N11.14-bilan-d-ouverture-compte-inconnu'
s=lire(p)
s=rep(s,'<p>Le compte 4011002 n’est pas dans le plan : choisissez son compte.</p>','<p>Le compte 9010 ne prolonge aucun compte du plan : choisissez son compte.</p>')
# ligne 4011002
d=s.index('<tr class=""><td class="" data-l="Compte"><span class="nombre-fixe">4011002</span>')
f=s.index('</tr>',d)+5
old=s[d:f]
print(re.sub(r'<svg.*?</svg>','',old))
new=('<tr class=""><td class="" data-l="Compte"><span class="nombre-fixe">4011002</span> <span class="pastille pastille--info pastille--petite"><span class="pastille__point"></span>Nouvelle subdivision</span></td>'
 '<td class="" data-l="Libellé">S’ouvrira comme subdivision de <b>4011</b> « Fournisseurs, comptes de passage »<span class="apercu__raison">Intitulé importé : Fournisseurs de reconditionnement</span></td>'
 '<td class="" data-l="Auxiliaire">Reconditionneur Atlantique</td><td class="num" data-l="Débit"><span class="gris">–</span></td><td class="num" data-l="Crédit"><span class="nombre-fixe">1 643,20</span></td></tr>'
 '<tr class=""><td class="" data-l="Compte"><span class="nombre-fixe">9010</span> <span class="pastille pastille--danger pastille--petite"><span class="pastille__point"></span>Hors plan</span></td>'
 '<td class="" data-l="Libellé"><div class="champ"><label class="champ__libelle" for="corresp">Ranger sur</label><select class="champ__saisie champ__saisie--liste" id="corresp" name="corresp"><option selected>Choisir un compte</option><option>401 · Fournisseurs</option><option>467 · Divers comptes débiteurs et produits à recevoir</option></select></div></td>'
 '<td class="" data-l="Auxiliaire"><span class="gris">–</span></td><td class="num" data-l="Débit"><span class="gris">–</span></td><td class="num" data-l="Crédit"><span class="nombre-fixe">500,00</span></td></tr>')
s=s[:d]+new+s[f:]
s=sans_marques(s)
s=repl_li(s,'<b>Q11.3</b>, recommandation appliquée (a)','<li><b>Q11.3</b>, décision de l’éditeur du 20/12/2026 : le plan de comptes de la société se complète de ses subdivisions : la liste datée des comptes de PILIQI, gardée entière, que complètent les subdivisions de la société, et les comptes auxiliaires des clients et des fournisseurs (comptabilite-cloture-banque-et-tresorerie.md l. 56).</li>')
s=repl_li(s,'Un compte du fichier, 4011002, n’est pas dans le plan','<li><b class="marque marque--nouveau">Nouveau</b> · <b>N11.14</b> · Deux comptes du fichier ne sont pas au plan : 4011002 prolonge 4011, compte d’au moins trois chiffres, et s’ouvrira à la validation comme subdivision avec son intitulé importé ; 9010 ne prolonge aucun compte, et la ligne propose « Ranger sur », la liste du plan où qui importe choisit ; « Valider » reste fermé tant que ce compte n’est pas rangé (comptabilite-cloture-banque-et-tresorerie.md l. 60).</li>')
s=li_en_tete(s,'<li><b>Corrigé le 20/12/2026</b> · le compte importé 4011002, qui prolonge 4011, se montre « S’ouvrira comme subdivision de 4011 » avec son intitulé importé, et un compte qui ne prolonge aucun compte (9010) garde la liste « Ranger sur » ; la ligne 4011002 passe de 2 143,20 à 1 643,20 pour que les totaux restent égaux ; le liseré « Ajout » du menu part (comptabilite-cloture-banque-et-tresorerie.md l. 60).</li>')
# donnée fixe
a,b=bande_span(s)
s=s[:b]+''  +s[b:]
fin=s.index('</li>',s.index('<li><b>Corrigé le 20/12/2026'))+5
s=s[:fin]+'<li><b>Données fixes</b> · l’intitulé importé « Fournisseurs de reconditionnement », le compte 9010 et sa ligne de 500,00 sont inventés ; ils sont pris sur l’ancienne ligne de 2 143,20, pour que les totaux restent égaux (comptabilite-cloture-banque-et-tresorerie.md l. 60).</li>'+s[fin:]
ecrire(p,s)

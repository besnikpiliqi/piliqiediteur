import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20d')
from lib import *
DEP='images-module-11/N11.12-fec-exercice-clos.html'
DOS='images-module-11'
P='N11.12-production-nouveau-fec-confirmation-avec-double'
CPT='SH S. Haddad Propriétaire · SAS Mobile Express'
base=verifier_marque(nettoyer(lire(DEP)))

s=titre(base,'Produire à nouveau le FEC')
corps=('<div class="alerte alerte--info" role="status">'+ICO_OK+'<div class="alerte__texte"><p>Un nouveau fichier du FEC de l’exercice 2027 sera produit et gardé à côté du précédent, avec sa date, son empreinte et son auteur. Seuls EcritureLet et DateLet peuvent différer : le lettrage est celui en vigueur ce jour-là.</p></div></div>'
 '<div class="confirmation">'+ICO_CLE+'<div class="confirmation__corps"><div class="champ"><label class="champ__libelle" for="confirmation-fec">Code de votre application d’authentification</label>'
 '<input class="champ__saisie champ__saisie--chiffres" id="confirmation-fec" name="confirmation-fec" type="text" value="" inputmode="numeric" placeholder="000 000" aria-describedby="confirmation-fec-aide">'
 '<p class="champ__aide" id="confirmation-fec-aide">La double authentification est exigée pour produire le FEC : tapez le code à 6 chiffres.</p></div></div></div>'
 '<p class="phrase-grise">Chaque production s’inscrit au journal d’audit avec son auteur. Chaque geste de ce formulaire porte un jeton unique, lié à son contenu : un envoi répété ne produit jamais deux fois le même fichier.</p>')
pied='<a class="bouton bouton--secondaire" href="#">Annuler</a><a class="bouton bouton--principal" href="#">'+ICO_DL+'Produire à nouveau le FEC</a>'
s=inserer_fenetre(s,fenetre('Produire à nouveau le FEC','Exercice 2027 · clos le 15/04/2028 · 005569900FEC20271231.txt',corps,pied,icone=ICO_CLE))
s=bande(s,[
 li_nouveau('Fichier des écritures · produire à nouveau le FEC','la confirmation avec le code à 6 chiffres de la double authentification ; le nouveau fichier se garde à côté du précédent','comptabilite.md l. 76'),
 li_ajout('la double authentification est exigée du propriétaire comme de l’expert-comptable de la société pour produire le FEC (connexion-et-securite.md l. 45 ; comptabilite.md l. 76).'),
 li_ajout('la production porte son jeton unique et s’inscrit au journal d’audit avec son auteur (demandes-repetees.md l. 20).'),
])
ecrire(DOS,P,s)
enreg('E191',DOS,P,'Fichier des écritures · produire à nouveau le FEC',CPT,'fenêtre','Confirmation de la production à nouveau du FEC 2027 : code à 6 chiffres, « Annuler » ou « Produire à nouveau le FEC ».','comptabilite.md l. 76 ; connexion-et-securite.md l. 45 ; demandes-repetees.md l. 20')
lien(P,'Fermer','depart'); lien(P,'Annuler','depart'); lien(P,'Code de votre application d’authentification','affichage')
lien(P,'Produire à nouveau le FEC','11:'+P+'-apres')

# après
a=titre(base,'FEC produit à nouveau')
emp='3f9a1c7e5b2d84606c1e9f73a2d5b8014e6c7a90d3b1f2584a6e0c97d1b3a5e2'
a=un(a,'<p>FEC de l’exercice 2027 produit : tous les contrôles ont réussi.</p>','<p>FEC de l’exercice 2027 produit à nouveau : tous les contrôles ont réussi.</p>')
a=un(a,'15/04/2028 · S. Haddad</span>','12/05/2028 · S. Haddad</span>')
a=un(a,'b577607bddedc77524c1ad8b5a39bc53b989894d0db1baa132cc5f001bd159ce',emp)
ligne=('<tr><td data-l="Produit le">12/05/2028</td><td data-l="Par">S. Haddad · propriétaire</td><td data-l="Fichier"><span class="nombre-fixe">005569900FEC20271231.txt</span></td>'
 '<td data-l="Empreinte"><span class="nombre-fixe empreinte">'+emp[:16]+'…</span></td><td data-l="Contrôle"><span class="pastille pastille--ok pastille--petite"><span class="pastille__point"></span>Contrôlé</span></td></tr>')
k='</tr></tbody></table></div><p class="phrase-grise">Une nouvelle production'
a=un(a,k,'</tr>'+ligne+'</tbody></table></div><p class="phrase-grise">Une nouvelle production')
a=un(a,'Une nouvelle production du même exercice donne le même fichier, de même empreinte.','Chaque production est gardée à côté de la précédente : seuls EcritureLet et DateLet peuvent différer d’un fichier à l’autre.')
a=bande(a,[
 li_nouveau('Fichier des écritures · FEC produit à nouveau','la page après la confirmation : un nouveau fichier du FEC 2027 est gardé à côté des précédents, sa ligne s’ajoute à « Productions de ce FEC »','comptabilite.md l. 76'),
 li_ajout('la nouvelle production garde sa date, son empreinte et son auteur ; seuls EcritureLet et DateLet peuvent différer du fichier précédent (comptabilite.md l. 76).'),
])
ecrire(DOS,P+'-apres',a)
enreg('E191',DOS,P+'-apres','Fichier des écritures · FEC produit à nouveau',CPT,'après','Le FEC 2027 produit à nouveau : une troisième ligne dans « Productions de ce FEC », bandeau de réussite.','comptabilite.md l. 76')
enregistrer_liens(); enregistrer_crees()

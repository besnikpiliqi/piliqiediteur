import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20d')
from lib import *
DEP='images-module-11/N11.2-brouillards-a-valider.html'
DOS='images-module-11'
P='N11.2-confirmation-suppression-brouillard'
CPT='SH S. Haddad Propriétaire · SAS Mobile Express'
base=nettoyer(lire(DEP))
base=verifier_marque(base)

# ---- fenêtre
s=titre(base,'Supprimer un brouillard')
corps=('<div class="alerte alerte--attention" role="status">'
 '<svg class="i" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 9v3.75m-9.303 3.376c-.866 1.5.217 3.374 1.948 3.374h14.71c1.73 0 2.813-1.874 1.948-3.374L13.949 3.378c-.866-1.5-3.032-1.5-3.898 0L2.697 16.126ZM12 15.75h.007v.008H12v-.008Z"/></svg>'
 '<div class="alerte__texte"><p>Le brouillard BRO-2027-011 sera supprimé : il disparaît de la liste et n’entre dans aucun état.</p></div></div>'
 '<div class="lectures">'
 '<div class="lecture"><span class="lecture__libelle">Pièce</span><span class="lecture__valeur">BRO-2027-011</span></div>'
 '<div class="lecture"><span class="lecture__libelle">Date</span><span class="lecture__valeur">24/11/2027</span></div>'
 '<div class="lecture"><span class="lecture__libelle">Libellé</span><span class="lecture__valeur">Prorata de l’assurance du quatrième trimestre</span></div>'
 '<div class="lecture"><span class="lecture__libelle">Montant</span><span class="lecture__valeur">253,33 €</span></div></div>'
 '<p class="phrase-grise">La suppression s’inscrit au journal d’audit de la société. Une écriture validée, elle, ne se supprime jamais : elle se corrige par une extourne.</p>')
pied='<a class="bouton bouton--secondaire" href="#">Annuler</a><a class="bouton bouton--danger" href="#">'+ICO_CORBEILLE+'Supprimer le brouillard</a>'
fen=fenetre('Supprimer le brouillard','BRO-2027-011 · journal OD · novembre 2027',corps,pied,icone=ICO_CORBEILLE)
s=inserer_fenetre(s,fen)
s=bande(s,[
 li_nouveau('Écritures · supprimer un brouillard','la confirmation ouverte par « Supprimer » sur un brouillard : sa pièce, sa date, son libellé et son montant, « Annuler » et « Supprimer le brouillard »','comptabilite.md l. 27'),
 li_ajout('un brouillard se supprime par son auteur ; la suppression s’inscrit au journal d’audit de la société (comptabilite.md l. 27).'),
 li_ajout('aucun code ni jeton : un brouillard se modifie ou se supprime sans jeton, protégé par son état ; une écriture validée ne se supprime jamais (demandes-repetees.md l. 20 ; comptabilite.md l. 24).'),
])
ecrire(DOS,P,s)
enreg('E159',DOS,P,'Écritures · supprimer un brouillard',CPT,'fenêtre','La confirmation de la suppression d’un brouillard : pièce, date, libellé, montant ; « Annuler » ou « Supprimer le brouillard ».','comptabilite.md l. 27 ; demandes-repetees.md l. 20')
lien(P,'Fermer','depart'); lien(P,'Annuler','depart')
lien(P,'Supprimer le brouillard','11:'+P+'-apres')

# ---- page d'après
a=nettoyer(lire(DEP)); a=verifier_marque(a)
a=titre(a,'Brouillard supprimé')
a=retirer_ligne(a,'data-l="Pièce">BRO-2027-011')
a=un(a,'<p>3 brouillards en novembre : validez-les ou supprimez-les avant de figer le mois.</p>','<p>2 brouillards en novembre : validez-les ou supprimez-les avant de figer le mois.</p>')
a=apres_pile(a,alerte_ok('Le brouillard BRO-2027-011 est supprimé.'))
a=bande(a,[
 li_nouveau('Écritures · brouillard supprimé','la liste des brouillards de novembre après « Supprimer le brouillard » : BRO-2027-011 n’y est plus, l’alerte dit « 2 brouillards »','comptabilite.md l. 27'),
 li_ajout('le brouillard supprimé quitte la liste ; la suppression est inscrite au journal d’audit de la société (comptabilite.md l. 27).'),
])
ecrire(DOS,P+'-apres',a)
enreg('E159',DOS,P+'-apres','Écritures · brouillard supprimé',CPT,'après','La liste des brouillards sans BRO-2027-011 : deux lignes, alerte « 2 brouillards », bandeau « Le brouillard BRO-2027-011 est supprimé. ».','comptabilite.md l. 27')
enregistrer_liens(); enregistrer_crees()

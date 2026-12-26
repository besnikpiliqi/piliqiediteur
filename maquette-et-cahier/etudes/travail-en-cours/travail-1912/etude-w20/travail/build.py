import json
d=json.load(open('reste-104.json'))
R={}
def P(i,cible,raison): R[i]=dict(decision='page',cible=cible,raison=raison)
def H(i,cible,raison): R[i]=dict(decision='hors',cible_hors=cible,raison=raison)
def D(i,ecran,raison): R[i]=dict(decision='a_dessiner',ecran_manquant=ecran,raison=raison)
# 0
P(0,'N4.13-transmission-propriete-societe-administrateur-fo',"« Transmettre la propriété » ouvre la fenêtre que montre cette page (même compte, même fiche de L. Fontaine) ; le bouton est celui de la fiche, sous la fenêtre")
for i in (1,2,3,4):
    P(i,'N8.10-apercu-pdf-attestation-assurance-deposee',"« Voir » une attestation ouvre la fenêtre d'aperçu du PDF, qui est cette page (même compte) ; même choix que pour « Voir » sur les autres pages de la liste des attestations")
H(5,'08:N8.10-attestation-de-l-etablissement',"carte « L'attestation d'assurance de l'établissement finit le 31/12 » : l'attestation de l'établissement, comme la carte équivalente de E8.10-tableau-de-bord-chantiers ; même côté société (propriétaire au lieu du responsable, même établissement Rennes)")
H(6,'08:N8.6-retenues-a-encaisser',"carte « Retenues à encaisser » : la liste des retenues à encaisser de l'établissement ; même côté société (propriétaire au lieu du responsable)")
P(7,'N11.12-fichier-fec-ou-ecritures-telecharge-apercu-son-d',"« Télécharger le FEC » : le début du fichier 005569900FEC20271231.txt de SAS Mobile Express, même société et mêmes droits (C11.1) ; seul le compte diffère (propriétaire au lieu de l'expert-comptable déclaré)")
P(8,'N11.12-production-nouveau-fec-confirmation-avec-double',"« Produire à nouveau le FEC » : la confirmation avec le code de double authentification, mêmes droits pour l'expert-comptable déclaré (Q11.2) ; seul le compte diffère")
for i in (9,10,15,16,17,63,65):
    H(i,'26b:N16.10-refus-demande-lien-dr-k',"« Refuser » la demande de lien reçue du Dr A. K. : la confirmation ouverte par « Refuser » (même compte, Claire D. propriétaire du cabinet)")
for i in (11,12):
    P(i,'N13.2-reactivation-personne-expert-comptable-declare-c',"« Réactiver » une personne suspendue de l'expert-comptable déclaré : la confirmation de la réactivation avec le code du propriétaire (même compte, J. Masson)")
for i in (13,14):
    P(i,'N13.2-suspension-personne-expert-comptable-declare-con',"« Suspendre » une personne de l'expert-comptable déclaré : la confirmation de la suspension avec le code du propriétaire (même compte, J. Masson)")
for i in (18,19,20,21,22):
    P(i,'N17.4-retrait-saisie-temps-confirmation',"« Retirer » une saisie de temps : la confirmation du retrait, qui est cette page (même compte, Inès B.)")
for i in range(23,34):
    D(i,"Aperçu du compte rendu de DSN (PDF) vu par J. Morel, propriétaire de SAS Atelier Morel : la fenêtre de lecture qui s'ouvre au-dessus de « Mon cabinet › Paie » depuis « Ouvrir le compte rendu » (DSN de novembre ou d'un mois passé), avec la date de dépôt, la mention « Notée par Sarah V., au titre du mandat de Claire D. », le compte rendu en pièce et aucun numéro de sécurité sociale",
      "la seule page de l'aperçu du compte rendu d'une DSN (N18.2-apercu-compte-rendu-dsn-pdf) est vue par Sarah V., membre du cabinet : autre côté (cabinet ↔ société), refusé ; aucune page équivalente côté société")
for i in range(34,42):
    D(i,"Aperçu d'un document juridique déposé vu par J. Morel, propriétaire de SAS Atelier Morel : la fenêtre de lecture qui s'ouvre au-dessus de « Mon cabinet › Juridique » depuis « Ouvrir la décision » ou « Ouvrir » (décision signée des associés du 24/06/2027, récépissé de dépôt des comptes au greffe), en PDF, sans registre légal",
      "la seule page d'aperçu d'un document juridique déposé (N18.3-apercu-document-juridique-depose-recepisse-depot) est vue par Marc L., juriste du cabinet : autre côté, refusé ; aucune page équivalente côté société")
for i in (42,43):
    D(i,"Fenêtre « Modifier les réglages juridiques » vue par Jean P., expert-comptable déclaré (Cabinet Voisin), au-dessus de « Associés et dividendes » de Troc Multimédia : associé unique, dirigeant associé unique, délai des statuts, consultation écrite prévue, avec le bouton « Enregistrer les réglages » ; mêmes champs que N18.4-reglages-juridiques-societe-modification-associe",
      "la fenêtre dessinée (N18.4-reglages-juridiques-societe-modification-associe) est vue par J. Morel, propriétaire d'une société ; l'expert-comptable déclaré a ses propres fenêtres (N18.6-fenetre-…-vue-expert-comptable) : aucune pour la modification des réglages")
for i in (44,45):
    D(i,"Aperçu d'une pièce du foyer fiscal vu par J. Masson, propriétaire de SARL Troc Multimédia : la fenêtre de lecture qui s'ouvre au-dessus de « Ma déclaration de revenus » depuis « Ouvrir » (IFU 2026 remis par la société, avis d'impôt sur le revenu déposé par le cabinet), en PDF, sans calcul d'impôt",
      "la seule page d'aperçu d'une pièce du foyer fiscal (N18.7-apercu-piece-foyer-fiscal-avis-declaration-ifu) est vue par Inès B., membre du cabinet : autre côté, refusé ; aucune page équivalente côté société")
P(46,'N18.2-apercu-compte-rendu-dsn-pdf',"« Ouvrir le compte rendu » : la fenêtre d'aperçu du compte rendu d'une DSN, qui est cette page (même compte, Sarah V.)") 
for i in range(47,56): P(i,'N18.2-apercu-compte-rendu-dsn-pdf',"« Ouvrir le compte rendu » d'une DSN passée : la fenêtre d'aperçu du compte rendu, qui est cette page (même compte, Sarah V.)")
P(56,'N18.3-apercu-document-juridique-depose-recepisse-depot',"« Ouvrir le récépissé » : la fenêtre d'aperçu d'un document juridique déposé (décision, récépissé de dépôt), qui est cette page (même compte, Marc L.)")
for i in (57,58,59):
    P(i,'N18.7-apercu-piece-foyer-fiscal-avis-declaration-ifu',"« Ouvrir » une pièce du foyer fiscal (avis, déclaration, IFU) : la fenêtre d'aperçu, qui est cette page (même compte, Inès B.) ; même choix que pour les pièces des autres pages N18.7")
for i in (60,61,62):
    P(i,'N18.1-apercu-piece-paie-deposee-bulletins-journal-paie',"« Ouvrir » une pièce de paie déposée (bulletins, journal de paie, fichier DSN) : la fenêtre d'aperçu, qui est cette page (même compte, J. Morel)")
P(64,'N18.2-revue-annuelle-vigilance-dossier',"« Ouvrir » sur « 1 vigilance à revoir » : la fenêtre de revue de la vigilance du dossier 0427, qui est cette page (même compte, Claire D.)")
H(66,'16:R16.1-synthese-tenue-par-mon-cabinet',"« Ouvrir » sur la ligne du dossier 0427 Atelier Morel : la synthèse du dossier 0427 (même cible que « Ouvrir » de cette ligne dans la liste des dossiers, partie 13) ; vue d'un autre membre du cabinet, même côté")
H(67,None,"") 
R[67]=dict(decision='page',cible='N18.4-relance-demande-variables-envoyee-echange-paie',raison="« Relancer » : la relance est notée (une par jour et par échange), c'est l'écran que montre cette page (même compte, Jean P.)")
for i in (68,70,72):
    H(i,'1:N1-suspendre-compte-etablissement-confirmation',"« Suspendre » le compte d'un membre de l'équipe : la confirmation de la suspension (même compte, C. Ferrand propriétaire)")
for i in (69,71):
    H(i,'1:N1-nommer-responsable-vendeur-ou-observateur-confir',"« Nommer responsable » un vendeur ou un observateur : la confirmation (même compte, C. Ferrand propriétaire)")
for i in range(73,77):
    P(i,'N20.1-liste-fichiers-piece-brouillon-apres-retrait-fic',"« Retirer » un fichier ou une pièce d'un brouillon : la liste après le retrait, fichier gardé et marqué « Retiré » (même compte, H. Perrin)")
P(77,'N20.1-liste-fichiers-piece-brouillon-apres-retrait-fic',"« Retirer » sur une ligne du brouillon d'achat : le brouillon est montré après un retrait par cette page (même compte, H. Perrin) ; ce n'est pas un fichier mais aucune page ne montre le retrait d'une ligne")
for i in (78,79):
    P(i,'N20.1-relance-envoyee-demande-comptable',"« Relancer » une demande du comptable : la relance notée, geste grisé jusqu'au lendemain, c'est cette page (même compte, Claire D.)")
for i in (80,81):
    H(i,'15:R15.1-echanges-question-close-et-fil-clos',"« Clore » une question ou une demande du dossier : elle passe dans « Déjà traité » avec l'état « Close » (même compte, Claire D.) ; même choix que « Clore » en partie 15")
H(82,'20b:N20.6-fenetre-ecrire-chiffres-charge-deposee-sans-chif',"« Écrire les chiffres » d'une charge déposée sans chiffres : la fenêtre dessinée en 20b (même compte, H. Perrin)")
H(84,'20b:N20.6-fenetre-ecrire-chiffres-charge-deposee-sans-chif',"« Écrire les chiffres » d'une charge déposée sans chiffres : la fenêtre dessinée en 20b (même compte, H. Perrin)")
for i in (83,85):
    H(i,'20b:N20.6-confirmation-suppression-charge-valider',"« Supprimer » une charge à valider : la confirmation de suppression dessinée en 20b (même compte, H. Perrin) ; même choix que les autres pages de charges")
P(86,'N20.6-confirmation-suppression-charge-valider',"« Supprimer » une charge à valider : la confirmation, qui est cette page (même compte, H. Perrin)")
P(87,'N24.1-fenetre-changer-votre-formule-vos-options-cabine',"« Changer votre formule et vos options » : la fenêtre « Changer la formule du cabinet », qui est cette page (même compte, Claire D.)")
P(88,'N24.2-fenetre-changer-moyen-paiement-cabinet-exemple',"« Changer » le moyen de paiement : la fenêtre « Changer le moyen de paiement du cabinet » (même compte, Claire D.)")
P(89,'N24.1-fenetre-resilier-abonnement-cabinet-exemple',"« Résilier l'abonnement » : la fenêtre de résiliation du cabinet, qui est cette page (même compte, Claire D.)")
P(90,'N26.1-revue-annuelle-vigilance-dossier-cabinet',"« Ouvrir » sur « 1 vigilance à revoir » : la fenêtre de revue de la vigilance, qui est cette page (même compte, Claire D.)")
P(91,'N26.2-menu-compte-ouvert-vu-paul-r-membre-cabinet',"le nom du compte en en-tête ouvre le menu du compte : page dessinée pour le même compte (Paul R.)")
P(92,'N26.2-menu-compte-ouvert-vu-paul-r-membre-cabinet',"le nom du compte en en-tête ouvre le menu du compte : c'est cette page (même compte, Paul R.)")
P(93,'N26.2-menu-compte-ouvert-vu-ines-b-membre-cabinet',"le nom du compte en en-tête ouvre le menu du compte : page dessinée pour le même compte (Inès B.)")
P(94,'N26.2-menu-compte-ouvert-vu-paul-r-membre-cabinet',"le nom du compte en en-tête ouvre le menu du compte : page dessinée pour le même compte (Paul R.)")
P(95,'N26.2-menu-compte-ouvert-vu-ines-b-membre-cabinet',"le nom du compte en en-tête ouvre le menu du compte : page dessinée pour le même compte (Inès B.)")
P(96,'N26.2-menu-compte-ouvert-vu-ines-b-membre-cabinet',"le nom du compte en en-tête ouvre le menu du compte : c'est cette page (même compte, Inès B.)")
H(97,'26:N25.2-administration-societe-cabinet-vue-proprietaire',"« Ouvrir l'administration de la société » : le tableau de bord de la société du cabinet, vue par Claire D. (cette page est dessinée en partie 26)")
P(98,'N26.22-administration-societe-cabinet-page-comptes',"lien vers la page « Comptes » de l'administration de la société du cabinet (même compte, Claire D.)")
P(99,'N26.22-administration-societe-cabinet-page-comptes',"lien vers la page « Comptes » de l'administration de la société du cabinet (même compte, Claire D.)")
P(100,'N26.22-revue-annuelle-vigilance-dossier',"« Ouvrir » sur « 1 vigilance à revoir » : la fenêtre de revue de la vigilance du dossier 0427 (même compte, Claire D.)")
P(101,'N26.22-revue-annuelle-vigilance-dossier',"« Ouvrir » sur « 1 vigilance à revoir » : la fenêtre de revue de la vigilance du dossier 0427 (même compte, Claire D.)")
P(102,'N26.22-revue-annuelle-vigilance-dossier',"« Ouvrir » sur « 1 vigilance à revoir » : la fenêtre de revue de la vigilance, qui est cette page (même compte, Claire D.)")
H(103,'16:R16.1-synthese-tenue-par-mon-cabinet',"« Ouvrir » sur la ligne du dossier 0427 Atelier Morel : la synthèse du dossier 0427 (même cible que « Ouvrir » de cette ligne dans la liste des dossiers) ; vue d'un autre membre du cabinet, même côté")
out=[]
for i,x in enumerate(d):
    r=R[i]
    o=dict(partie=x['partie'],page=x['page'],index=x['index'],libelle=x['libelle'])
    o.update(r)
    out.append(o)
json.dump(out,open('reste-104-decisions.json','w'),ensure_ascii=False,indent=1)
print(len(out))

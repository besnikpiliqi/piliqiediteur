COMMENCER = 'E21.1-075-tableau-de-bord-a-faire-donnees-personnelles'
DASH = 'E21.1-075-tableau-de-bord-a-faire-donnees-personnelles'
DEM = 'N21.1-donnees-personnelles-demandes'
COMPTES = 'E21.2-101-comptes-colonne-paie'
F_DEM_OUV = 'N21.3-demande-ouverte'
CP0 = 'E21.4-fiche-client-demandes-de-cette-personne'
CL1_PAGES = ['E21.4-fiche-client-entrepreneur-*']
CP0_PAGES = ['E21.4-fiche-client-demandes-*', 'E21.4-fiche-client-limiter-*', 'E21.4-fiche-client-menu-*',
             'E21.4-fiche-client-noter-*', 'E21.4-fiche-client-utilisation-*', 'E21.4-donnees-*']

# ───────────── Tableau de bord de S. Haddad (cartes « À faire ») ─────────────
R('contenu|voir la liste|', 'hors', 'carte « Achats à vérifier » : la liste des paires, écran de la partie 05', hors='05:N5.9-achats-a-verifier-liste')
R('contenu|confirmer|', 'hors', 'carte « Compte bancaire à confirmer » : écran du propriétaire, partie 20', hors='20:N20.3-compte-bancaire-a-confirmer-proprietaire')
R('contenu|vérifié après appel|', 'a_dessiner', 'aucune page d’aucune partie ne montre ce résultat (même décision qu’en parties 20, 23, 24 et 25)', ecran='Confirmation « vérifié après appel » d’une alerte')
R('contenu|lire l’avis|', 'page', 'carte « Violation de données signalée » (même société, S. Haddad) : l’avis non lu', cible='N21.7-avis-de-violation-non-lu')
R('contenu|lire l’annonce|', 'page', 'carte « Nouveau sous-traitant » (même société) : l’onglet avec le changement annoncé', cible='N21.1-sous-traitants-de-piliqi-nouveau-sous-traitant-annonce')
R('contenu|annuler la nomination|m1nomannuler', 'a_dessiner', 'aucune page d’aucune partie ne montre l’état après l’annulation (même décision qu’en parties 23, 24 et 25)', ecran='Annulation de la nomination d’un administrateur')
R('contenu|garder|m1nomgarder', 'a_dessiner', 'aucune page d’aucune partie ne montre l’état après « Garder » (même décision qu’en parties 23, 24 et 25)', ecran='Nomination d’un administrateur gardée')
R('contenu|créer ma démonstration|demcree', 'hors', 'la carte « Ma démonstration » se retire du tableau de bord : la page de la partie 26 qui la montre retirée', hors='26:F26.17-tableau-de-bord-societe-ma-demonstration')
R('contenu|modifier|chcredgo', 'hors', 'crédit de TVA : écran « Crédit de TVA » du même compte, partie 10', hors='10:N10.2-aucune-demande')
R('contenu|indiquer ou voir le crédit de tva|chcredgo', 'hors', 'crédit de TVA : écran « Crédit de TVA » du même compte, partie 10', hors='10:N10.2-aucune-demande')
R('contenu|voir les chiffres|grvoir', 'affichage', '« Voir les chiffres » d’un graphique : ouvre ou ferme le tableau des chiffres, ne change que l’affichage (ecrans.md)')
R('contenu||go', 'hors', 'carte d’un établissement : ses ventes, partie 06 (candidat à relire)', hors='06:E6.12-ventes-de-la-societe-par-etablissement')
R('contenu|brouillons de facture · devis qui expire · achat à valider · pièce du fournisseur manquante · produit en stock bas · avoirs non utilisés ()|go', 'hors', 'carte d’un établissement : son tableau de bord, partie 11', hors='11:E11.1-tableau-de-bord-du-proprietaire')
R('contenu|déconnexion|umout', 'hors', 'Déconnexion : la page de connexion avec « session terminée », partie 2b', hors='2b:C1-connexion-session-terminee')
R('contenu|voir|afgo', 'page', 'carte « Équipe » : la liste des comptes du même propriétaire (S. Haddad)', cible=COMPTES)
R('contenu|voir|', 'page', 'carte « Exercice 2016 clos depuis dix ans » : l’onglet « Conservation » avec l’exercice 2016, même société', cible='N21.6-conservation', pages=['E21.1-*'])
R('contenu|ouvrir|', 'page', 'carte « Données personnelles · 3 demandes ouvertes » : le filtre « Ouvertes » (trois demandes dont une échue), même société', cible='N21.1-donnees-personnelles-demandes-ouvertes', pages=['E21.1-*'])
R('menu|SH S. Haddad Propriétaire · SAS Mobile Express|mo mobile express siren', 'page', 'tuile de la société : son tableau de bord, la page même (même compte, S. Haddad)', cible=DASH)
R('menu|SH S. Haddad Propriétaire · SAS Mobile Express|comptes', 'page', 'Comptes : la liste des comptes de S. Haddad avec la colonne « Paie » (deux états de la liste, on prend la liste complète)', cible=COMPTES)
R('menu|SH S. Haddad Propriétaire · SAS Mobile Express|données personnelles', 'page', 'Données personnelles : la page de l’espace de la société, onglet « Demandes » (page d’arrivée de l’entrée)', cible=DEM)

# ───────────── Comptes (S. Haddad) ─────────────
R('contenu|créer un administrateur n|m1adminnew', 'a_dessiner', 'aucune page d’aucune partie ne montre cette fenêtre (même décision qu’en partie 09)', ecran='Fenêtre « Créer un administrateur »')
R('contenu|fiche|go', 'hors', 'fiche d’un compte : « Comptes et rôles », partie 09 (les autorisations du compte)', hors='09:E9.10-comptes-autorisations-facture-electronique')
R('contenu|fiche|', 'hors', 'fiche d’un compte : « Comptes et rôles », partie 09 (les autorisations du compte)', hors='09:E9.10-comptes-autorisations-facture-electronique')

# ───────────── Onglets de « Données personnelles » ─────────────
R('contenu|demandes|', 'page', 'onglet « Demandes » : la liste des demandes de la société (S. Haddad)', cible=DEM)
R('contenu|toutes|', 'page', 'filtre « Toutes » : la liste complète des demandes', cible=DEM)
R('contenu|registre des traitements|', 'page', 'onglet « Registre des traitements »', cible='N21.1-registre-des-traitements')
R('contenu|conservation|', 'page', 'onglet « Conservation » avec l’exercice 2016 (le même exercice que la carte du tableau de bord)', cible='N21.6-conservation')
R('contenu|violations signalées|', 'page', 'onglet « Violations signalées » : la liste des avis (un avis non lu, comme la carte du tableau de bord)', cible='N21.7-violations-signalees-liste')
R('contenu|sous-traitants de piliqi|', 'page', 'onglet « Sous-traitants de PILIQI » (sans changement annoncé)', cible='N21.1-sous-traitants-de-piliqi')
R('contenu|retour aux demandes|', 'page', 'retour à la liste des demandes, d’où l’on vient', cible=DEM)
R('contenu|aperçu|', 'page', 'aperçu du PDF du registre des traitements', cible='N21.5-pdf-registre-des-traitements')
R('contenu|télécharger le registre (pdf)|', 'affichage', 'télécharge le fichier PDF du registre : aucun écran ne s’ouvre (l’aperçu est le bouton « Aperçu »)')
R('contenu|télécharger le contrat (pdf)|', 'affichage', 'télécharge le fichier PDF du contrat de sous-traitance : aucun écran ne s’ouvre')
R('contenu|lire la page publique|', 'page', 'page publique du contrat de sous-traitance', cible='N21.10-contrat-de-sous-traitance-page-publique')
R('contenu|voir la liste publique|', 'page', 'liste publique des sous-traitants : avec le changement annoncé quand l’onglet l’annonce', cible='N21.10-sous-traitants-de-piliqi-page-publique', pages=['N21.1-sous-traitants-de-piliqi'])
R('contenu|voir la liste publique|', 'page', 'liste publique des sous-traitants avec le nouveau sous-traitant annoncé', cible='N21.10-sous-traitants-de-piliqi-page-publique-changement-annonce', pages=['N21.1-sous-traitants-de-piliqi-nouveau-*'])
R('contenu|effacer|', 'page', 'bouton « Effacer » de l’exercice clos depuis dix ans : la fenêtre « Effacer l’exercice 2016 »', cible='N21.6-effacer-un-exercice')
R('fenetre|effacer l’exercice|', 'page', 'année et code exacts : l’exercice est effacé, il n’en reste aucun à effacer', cible='N21.6-conservation-aucun-exercice', pages=['N21.6-effacer-un-exercice'])
E('N21.6-effacer-un-exercice-annee-fausse', pend('N21.6-effacer-un-exercice-annee-fausse', 'effacer l’exercice')[0], 'page', 'année retapée fausse : la page montre déjà le refus, elle reste affichée', cible='N21.6-effacer-un-exercice-annee-fausse')
E('N21.6-effacer-un-exercice-code-faux', pend('N21.6-effacer-un-exercice-code-faux', 'effacer l’exercice')[0], 'page', 'code faux : la page montre déjà le refus, elle reste affichée', cible='N21.6-effacer-un-exercice-code-faux')
R('contenu|marquer comme lu|', 'page', 'avis marqué comme lu : la fiche de l’avis lu, avec son lecteur et l’instant', cible='N21.7-avis-de-violation-lu')

# ───────────── Noter une demande (société) ─────────────
R('contenu|noter une demande|', 'a_dessiner', 'la page « Données personnelles » du cabinet n’a que la liste ; la fenêtre « Noter une demande » du cabinet n’est dessinée que pour une société (règle 7 : pas de lien d’un cabinet vers une société)', ecran='Fenêtre « Noter une demande » de l’espace du cabinet', pages=['N21.1-donnees-personnelles-cabinet'])
R('contenu|noter une demande|', 'page', 'bouton « Noter une demande » : la fenêtre vide, avec la date du jour proposée', cible='N21.2-noter-une-demande-vide', pages=['N21.*'])
R('contenu|noter une demande|', 'page', 'depuis la fiche d’un client : la fenêtre « Noter une demande » de la fiche (même compte)', cible='E21.4-fiche-client-noter-une-demande', pages=CP0_PAGES)
R('contenu|noter une demande|', 'page', 'depuis la fiche d’un entrepreneur individuel : la fenêtre « Noter une demande » dessinée sur la fiche d’un autre client du même établissement', cible='E21.4-fiche-client-noter-une-demande', pages=CL1_PAGES, plus=True)
for pg in ('N21.2-noter-une-demande-aucune-nature', 'N21.2-noter-une-demande-reception-a-venir', 'N21.2-noter-une-demande-reception-le-31-janvier-2028', 'N21.2-noter-une-demande-remplie', 'N21.2-noter-une-demande-transmise-par-piliqi', 'N21.2-noter-une-demande-vide'):
    for i in pend(pg, 'contenu|noter une demande|'):
        E(pg, i, 'page', 'le bouton est sous la fenêtre déjà ouverte : la même page', cible=pg)
E('N21.2-noter-une-demande-vide', pend('N21.2-noter-une-demande-vide', 'fenetre|noter la demande|')[0], 'page', 'fenêtre envoyée vide : le refus « aucune nature cochée »', cible='N21.2-noter-une-demande-aucune-nature')
for pg in ('N21.2-noter-une-demande-remplie', 'N21.2-noter-une-demande-transmise-par-piliqi', 'N21.2-noter-une-demande-reception-le-31-janvier-2028'):
    E(pg, pend(pg, 'fenetre|noter la demande|')[0], 'page', 'demande notée : la fiche d’une demande reçue (dessinée pour Camille Roux, autres données)', cible=F_DEM_OUV, plus=True)
E('E21.4-fiche-client-noter-une-demande', pend('E21.4-fiche-client-noter-une-demande', 'fenetre|noter la demande|')[0], 'page', 'demande notée depuis la fiche : la carte « Demandes de cette personne » de la même fiche', cible=CP0)
R('fenetre|noter une demande|', 'page', 'lien de la fenêtre « Données personnelles du client » : la fenêtre « Noter une demande » de la même fiche', cible='E21.4-fiche-client-noter-une-demande')

# ───────────── Fiche d’une demande ─────────────
for pg in PAGES:
    if pg.startswith('N21.3-'):
        for i in pend(pg, 'contenu|rechercher|'):
            E(pg, i, 'page', 'recherche de la personne : la page montre déjà les fiches trouvées, elle reste affichée', cible=pg)
R('contenu|préparer l’export|', 'page', 'bouton « Préparer l’export » : la fenêtre, fiches cochées établissement par établissement', cible='N21.3-preparer-l-export')
R('contenu|anonymiser|', 'page', 'bouton « Anonymiser » : la fenêtre avec le refus pour facture due', cible='N21.3-anonymiser-refus-facture-due')
R('contenu|limiter|', 'page', 'bouton « Limiter » : la fenêtre « Limiter l’utilisation » dessinée sur la fiche d’un client d’un établissement de la société (autre compte du même côté)', cible='E21.4-fiche-client-limiter-l-utilisation')
R('contenu|prolonger de deux mois|', 'page', 'bouton « Prolonger de deux mois » : sa fenêtre', cible='N21.3-prolonger-de-deux-mois')
R('contenu|préparer la réponse|', 'page', 'bouton « Préparer la réponse » : l’aperçu du PDF « Réponse à votre demande » d’une demande d’accès avec l’export joint', cible='N21.4-pdf-reponse-a-votre-demande-acces-avec-export')
R('contenu|prévenir mon cabinet|', 'page', 'bouton « Prévenir mon cabinet » : sa fenêtre', cible='N21.3-prevenir-mon-cabinet')
R('contenu|préparer la lettre de prolongation|', 'a_dessiner', 'aucune page ne montre l’aperçu de la lettre qui annonce la prolongation (les seuls PDF dessinés sont la réponse, le registre et l’attestation)', ecran='Aperçu du PDF « Lettre de prolongation du délai de réponse »')
R('contenu|voir la réponse|', 'page', 'demande faite : l’aperçu du PDF de la réponse, avec l’export joint', cible='N21.4-pdf-reponse-a-votre-demande-acces-avec-export', pages=['N21.3-demande-faite', 'N21.3-prevenir-mon-cabinet'])
R('contenu|voir la réponse|', 'page', 'demande faite en partie : l’aperçu du PDF de la réponse qui garde des données', cible='N21.4-pdf-reponse-a-votre-demande-faite-en-partie', pages=['N21.3-demande-faite-en-partie'])
R('contenu|voir la réponse|', 'page', 'demande refusée : la réponse avec ses motifs ; seul le PDF « faite en partie » (données gardées, motif, terme) est dessiné, c’est le plus proche', cible='N21.4-pdf-reponse-a-votre-demande-faite-en-partie', pages=['N21.3-demande-refusee'], plus=True)
E('N21.4-pdf-reponse-a-votre-demande-faite-en-partie', pend('N21.4-pdf-reponse-a-votre-demande-faite-en-partie', 'voir la réponse')[0], 'page', 'l’aperçu du PDF de la réponse est déjà ouvert : la même page', cible='N21.4-pdf-reponse-a-votre-demande-faite-en-partie')
# fenêtres des fiches de demande
R('fenetre|anonymiser les fiches cochées|', 'page', 'fiche à facture due : le refus reste affiché, aucune fiche ne s’anonymise', cible='N21.3-anonymiser-refus-facture-due')
R('fenetre|préparer le zip|', 'page', 'export lancé : la page « Export en préparation »', cible='N21.3-export-en-preparation', pages=['N21.3-*'])
R('fenetre|préparer le zip|', 'page', 'pièces de paie d’un salarié lancées (société) : la fenêtre « en préparation »', cible='N21.11-pieces-d-un-salarie-preparation-societe', pages=['E21.3-*'])
R('fenetre|préparer le zip|', 'page', 'pièces de paie d’un salarié lancées (cabinet) : la fenêtre « en préparation »', cible='N21.11-pieces-d-un-salarie-preparation-cabinet', pages=['N21.11-*-cabinet'])
R('fenetre|préparer de nouveau|', 'page', 'export expiré relancé : « Export en préparation »', cible='N21.3-export-en-preparation', pages=['N21.3-*'])
R('fenetre|préparer de nouveau|', 'page', 'pièces de paie expirées relancées (société) : la fenêtre « en préparation »', cible='N21.11-pieces-d-un-salarie-preparation-societe', pages=['N21.11-*-societe'])
R('fenetre|préparer de nouveau|', 'page', 'pièces de paie expirées relancées (cabinet) : la fenêtre « en préparation »', cible='N21.11-pieces-d-un-salarie-preparation-cabinet', pages=['N21.11-*-cabinet'])
R('fenetre|télécharger le zip|', 'affichage', 'télécharge le fichier ZIP : aucun écran ne s’ouvre')
R('fenetre|prolonger|', 'page', 'prolongation de deux mois notée : la fiche de la demande prolongée', cible='N21.3-demande-prolongee')
R('fenetre|envoyer au cabinet|', 'page', 'demande transmise au cabinet : la fiche de la demande sous la fenêtre (demande faite, avec « Voir la réponse »)', cible='N21.3-demande-faite', plus=True)
R('fenetre|télécharger le pdf|', 'affichage', 'télécharge le fichier PDF affiché dans la fenêtre : aucun écran ne s’ouvre')
R('fenetre|exporter ses données|', 'affichage', 'télécharge l’export des données de la personne : un fichier, aucun écran ne s’ouvre')
# « Fermer » et « Annuler » : la page sous la fenêtre
R('fenetre|fermer|', 'page', 'fermer : la fiche sous la fenêtre de la demande faite', cible='N21.3-demande-faite', pages=['N21.3-prevenir-mon-cabinet'], plus=True)
R('fenetre|fermer|', 'page', 'fermer le refus : la fiche d’une demande dont l’échéance est passée', cible='N21.3-demande-echeance-passee', pages=['N21.3-prolonger-refuse-*'], plus=True)
R('fenetre|fermer|', 'page', 'fermer l’aperçu du PDF : la fiche de la demande sous l’aperçu', cible=F_DEM_OUV, pages=['N21.4-pdf-reponse-a-votre-demande-acces-*'], plus=True)
R('fenetre|fermer|', 'page', 'fermer l’aperçu du PDF : la fiche de la demande faite en partie', cible='N21.3-demande-faite-en-partie', pages=['N21.4-pdf-reponse-a-votre-demande-faite-*'], plus=True)
R('fenetre|fermer|', 'page', 'fermer la fenêtre : la fiche du client sous la fenêtre (même client, sans fenêtre)', cible=CP0, pages=['E21.4-*'], plus=True)
R('fenetre|annuler|', 'page', 'annuler : la fiche du client sous la fenêtre (même client, sans fenêtre)', cible=CP0, pages=['E21.4-*'], plus=True)
R('fenetre|annuler|', 'page', 'annuler : la fiche de la demande faite sous la fenêtre', cible='N21.3-demande-faite', pages=['N21.3-prevenir-mon-cabinet'], plus=True)

# ───────────── Fiches client (E21.4) ─────────────
R('contenu|clients|go', 'hors', 'fil d’Ariane « Clients » : la liste des clients de l’établissement, partie 04', hors='04:E4.1-clients-exporter-importer-et-statut')
R('menu|HP H. Perrin Responsable de l’établissement Montreuil · Croi|clients', 'hors', 'entrée « Clients » : la liste des clients du même compte (H. Perrin), partie 04', hors='04:E4.1-clients-exporter-importer-et-statut')
R('contenu|modifier|go', 'hors', '« Modifier » la fiche d’un client : le formulaire de modification, partie 07 (même compte)', hors='07:E7.9-fiche-client-prefere-le-papier')
R('contenu|nouvelle facture|clvente', 'hors', 'nouvelle facture depuis la fiche : le formulaire « Créer Facture » du client, partie 04', hors='04:E4.10-creer-facture-adresse-et-reference')
R('contenu|nouveau devis|clvente', 'hors', 'nouveau devis depuis la fiche : le formulaire « Créer Devis », partie 07', hors='07:F7.1-creer-devis-natures-et-mentions')
R('contenu|archiver|', 'hors', 'archiver la fiche d’un client : la fiche archivée en lecture seule, partie 04', hors='04:E4.3-fiche-client-archivee')
R('contenu|⋯|clmenu2', 'affichage', 'menu « ⋯ » de la fiche : ne change que l’affichage, n’appelle pas le serveur')
R('contenu|données personnelles|', 'page', 'menu « ⋯ » : la fenêtre « Données personnelles du client » (anonymisation refusée : facture due)', cible='E21.4-donnees-personnelles-du-client-anonymisation-refusee', pages=CP0_PAGES)
R('contenu|données personnelles|', 'page', 'menu « ⋯ » d’un entrepreneur individuel : la fenêtre « Données personnelles du client » avec la confirmation d’anonymisation', cible='E21.4-fiche-client-entrepreneur-individuel-anonymiser', pages=CL1_PAGES)
R('contenu|limiter l’utilisation|', 'page', 'menu « ⋯ » : la fenêtre « Limiter l’utilisation » (dessinée sur la fiche de Camille Roux)', cible='E21.4-fiche-client-limiter-l-utilisation', pages=CL1_PAGES, plus=True)
R('contenu|limiter l’utilisation|', 'page', 'menu « ⋯ » : la fenêtre « Limiter l’utilisation »', cible='E21.4-fiche-client-limiter-l-utilisation', pages=CP0_PAGES)
R('fenetre|limiter l’utilisation|', 'page', 'utilisation limitée : la fiche avec le bandeau, la pastille et « Lever la limitation »', cible='E21.4-fiche-client-utilisation-limitee')
R('contenu|lever la limitation|', 'page', 'limitation levée : la fiche du client sans bandeau', cible=CP0)
R('fenetre|anonymiser la fiche|', 'page', 'fiche à facture due : le refus reste affiché dans la fenêtre', cible='E21.4-donnees-personnelles-du-client-anonymisation-refusee', pages=['E21.4-donnees-*'])
R('fenetre|anonymiser la fiche|', 'hors', 'fiche anonymisée : « Client anonymisé » qui garde ses documents, partie 04', hors='04:E4.3-fiche-client-anonymisee', pages=CL1_PAGES)
R('contenu|facture fac-mtr--|go', 'hors', 'une facture de la fiche : sa fiche de facture, partie 06 (même compte)', hors='06:E6.3-fiche-facture-acomptes-deduits')
R('contenu|fac-mtr--|go', 'hors', 'une facture de la fiche : sa fiche de facture, partie 06 (même compte)', hors='06:E6.3-fiche-facture-acomptes-deduits')
R('contenu|paiement virement|go', 'hors', 'un paiement de la fiche : sa fiche de paiement, partie 06 (même compte)', hors='06:E6.3-contre-passer-motif')
R('contenu|devis dev-mtr--|go', 'hors', 'un devis de la fiche : sa fiche de devis, partie 07 (même compte)', hors='07:E7.2-fiche-devis-envoye-envois')
# Créer Facture sans fiche nominative
R('contenu|vente sans fiche nominative|pvclpick', 'affichage', 'choix du client « Vente sans fiche nominative » : change l’écran de la facture seulement')
R('contenu|ajouter un produit|pvprod', 'affichage', 'ajoute une ligne produit au formulaire : geste d’affichage')
R('contenu|ajouter un service|pvserv', 'affichage', 'ajoute une ligne de service au formulaire : geste d’affichage')
R('contenu|créer|', 'hors', 'facture créée : sa fiche de facture, partie 06 (même compte)', hors='06:E6.3-fiche-facture-acomptes-deduits')
R('contenu|créer & ajouter un autre|pvautre', 'page', 'facture créée, formulaire vide pour la suivante : le même écran « Créer Facture »', cible='E21.4-creer-facture-soins-sans-fiche-nominative')
R('contenu|annuler|go', 'hors', 'annuler la création : la liste des factures, partie 06 (même compte)', hors='06:E6.2-factures-nature-et-recherche')

# ───────────── Rémunérations, paie (sociétés) ─────────────
R('contenu|noter le dépôt de la dsn|', 'hors', 'noter le dépôt de la DSN (société) : la fenêtre « Noter le dépôt de la DSN », partie 18', hors='18:N18.2-societe-noter-le-depot-de-la-dsn', pages=['E21.3-*', 'F21.3-*', 'N21.11-*-societe'])
R('contenu|noter le dépôt de la dsn|', 'hors', 'noter le dépôt de la DSN (cabinet) : la fenêtre « DSN · noter le dépôt », partie 18', hors='18:N18.2-cabinet-noter-le-depot-de-la-dsn', pages=['R21.2-*', 'N21.11-*-cabinet'])
R('contenu|préparer les pièces d’un salarié|', 'page', 'la fenêtre « Pièces d’un salarié » de Troc Multimédia (autre société d’exemple du même côté : même écran)', cible='E21.3-084-remunerations-pieces-d-un-salarie-fenetre', pages=['E21.3-084-remunerations-administrateur-*'])
R('contenu|préparer les pièces d’un salarié|', 'page', 'la fenêtre « Pièces d’un salarié » (société)', cible='E21.3-084-remunerations-pieces-d-un-salarie-fenetre', pages=['E21.3-084-remunerations-pieces-d-un-salarie', 'E21.3-084-remunerations-pieces-d-un-salarie-fenetre', 'N21.11-*-societe'])
R('contenu|préparer les pièces d’un salarié|', 'page', 'la fenêtre « Pièces d’un salarié » à saisir (cabinet)', cible='N21.11-pieces-d-un-salarie-saisie-cabinet', pages=['R21.2-*', 'N21.11-*-cabinet'])
R('contenu|déposer les pièces de paie|', 'hors', 'déposer les pièces de paie du mois : la fenêtre du cabinet, partie 18', hors='18:N18.1-cabinet-deposer-les-pieces-de-paie')
R('contenu|dossiers|', 'hors', 'fil d’Ariane « Dossiers » : la liste des dossiers du cabinet, partie 13', hors='13:R13.3-dossiers-proprietaire')
R('contenu|ouvrir la paie|go', 'hors', '« Ouvrir la paie » d’Atelier Morel (même compte, J. Morel) : la paie, partie 18', hors='18:E18.1-paie-pieces-deposees-et-dsn-a-deposer')
R('contenu|enregistrer mon choix|', 'page', 'choix « Effacer maintenant » enregistré : la fenêtre de confirmation', cible='N21.8-effacer-maintenant', pages=['N21.8-apres-votre-depart-export-pret'])
R('contenu|enregistrer mon choix|', 'page', 'bouton sous la fenêtre ouverte : la même page', cible='N21.8-effacer-maintenant', pages=['N21.8-effacer-maintenant'])
R('contenu|enregistrer mon choix|', 'page', 'choix enregistré : l’écran d’une société résiliée avec l’export prêt (la page sous l’aperçu)', cible='N21.8-apres-votre-depart-export-pret', pages=['N21.9-*'], plus=True)
R('contenu|télécharger l’export complet|', 'affichage', 'télécharge le fichier de l’export complet : aucun écran ne s’ouvre')
R('fenetre|effacer maintenant|', 'a_dessiner', 'aucune page ne montre l’état d’une société dont les données de l’activité viennent d’être effacées', ecran='Après votre départ : les données de l’activité effacées (il ne reste que la ligne de la société)')
R('contenu|télécharger l’attestation|', 'page', 'e-mail : l’aperçu du PDF « Attestation de départ »', cible='N21.9-pdf-attestation-de-depart')
R('contenu|voir les sous-traitants|', 'page', 'e-mail : l’onglet « Sous-traitants de PILIQI » avec le nouveau sous-traitant annoncé', cible='N21.1-sous-traitants-de-piliqi-nouveau-sous-traitant-annonce')
E('EM21.1-email-demande-qui-echoit', 0, 'page', 'e-mail « une demande échoit » : la fiche d’une demande reçue (échéance dans 8 jours)', cible=F_DEM_OUV)
E('EM21.3-email-demande-transmise-par-piliqi', 0, 'page', 'e-mail « demande transmise par PILIQI » : la fenêtre qui la note avec le canal « Transmise par PILIQI »', cible='N21.2-noter-une-demande-transmise-par-piliqi')

# ───────────── Pages publiques et pied de page ─────────────
R('contenu|p piliqi|', 'hors', 'logo d’une page publique : la page de connexion du logiciel, partie 2b', hors='2b:C1-connexion-v2')
R('contenu|se connecter|', 'hors', '« Se connecter » : la page de connexion du logiciel, partie 2b', hors='2b:C1-connexion-v2')
R('contenu|mentions légales|', 'hors', 'pied de page public : les mentions légales, partie 2b', hors='2b:N9-mentions-legales')
R('contenu|conditions générales d’utilisation|', 'hors', 'pied de page public : les conditions générales, partie 2b', hors='2b:N11-conditions-generales')
R('contenu|politique de confidentialité|', 'page', 'pied de page public : la politique de confidentialité de la partie (phrases PC21.1 à PC21.10)', cible='E21.6-n10-politique-de-confidentialite-donnees-personnelles')
R('contenu|aide|', 'page', 'pied de page public : la page « Aide et contact » de la partie (carte « Exercer mes droits »)', cible='E21.5-n13-aide-et-contact-exercer-mes-droits')
R('contenu|lire le contrat de sous-traitance|', 'page', 'politique de confidentialité : la page publique du contrat de sous-traitance', cible='N21.10-contrat-de-sous-traitance-page-publique')
R('contenu|les sous-traitants de piliqi|', 'page', 'politique de confidentialité : la liste publique des sous-traitants', cible='N21.10-sous-traitants-de-piliqi-page-publique')
R('contenu|liste publiée|', 'page', 'contrat de sous-traitance public : la liste publique des sous-traitants', cible='N21.10-sous-traitants-de-piliqi-page-publique')
R('contenu|télécharger mes données|', 'affichage', 'télécharge le fichier des données de la personne : aucun écran ne s’ouvre')

# ───────────── Livre de police (pages F21.1) ─────────────
R('contenu|bon signé|lpbon', 'hors', 'bon de rachat signé : le bon dessiné pour une ligne du livre, partie 12', hors='12:E12.1-bon-de-rachat')
for k in ('contenu|-|lpfiche', 'contenu|fiche du rachat n° -|lpfiche', 'contenu|par-|lpfiche', 'contenu|fiche du rachat n° par-|lpfiche', ):
    R(k, 'hors', 'fiche d’un rachat : dessinée pour une ligne du livre, partie 12', hors='12:E12.1-fiche-rachat')
R('contenu|compléter|lpid', 'page', 'bouton « Compléter » : la fenêtre « Compléter la pièce d’identité » (la page même, fenêtre ouverte)', cible='F21.1-077-livre-de-police-completer-la-piece-d-identite')
R('contenu|présenter le livre|lppres', 'hors', 'présenter le livre : la fenêtre, partie 12', hors='12:E12.1-presenter-le-livre')
R('contenu|nouveau rachat|lpnew', 'hors', 'nouveau rachat : le formulaire, partie 12', hors='12:E12.1-nouveau-rachat-achat')
R('contenu|voir le récépissé|lpdeclvoir', 'hors', 'récépissé de la déclaration préalable : partie 12', hors='12:E12.2-avant-recepisse')
R('contenu|changer|lpdecl', 'hors', 'changer le récépissé : la fenêtre qui saisit son numéro, partie 12', hors='12:E12.2-avant-recepisse')
R('contenu|modifier|lppap', 'hors', 'ancien livre papier : la fenêtre de sa date de clôture et de son lieu de rangement, partie 12', hors='12:E12.2-ouvrir-un-livre')
R('contenu|clore|lpclore', 'a_dessiner', 'aucune page ne montre la clôture d’un livre de police (même décision qu’en partie 12)', ecran='Clôture du livre de police d’un établissement')
R('contenu|marquer contrôlé|lpchk', 'hors', 'marquer contrôlé : la fiche du rachat sans « Contrôle » du cabinet, partie 12 (F12.1) ; contradiction signalée', hors='12:F12.1-fiche-controle')
for k in ('contenu|tous|lpfilt', 'contenu|particuliers|lpfilt', 'contenu|professionnels|lpfilt', 'contenu|à contrôler|lpfilt', 'contenu|pièce manquante|lpfilt'):
    R(k, 'affichage', 'filtre de la liste du livre : change l’affichage seulement')
for k in ('contenu|lyon e · guillotière lignes|lpsel', 'contenu|nantes · talensac lignes|lpsel'):
    R(k, 'affichage', 'établissement du livre déjà affiché : change l’affichage seulement')
R('fenetre|fermer|mclose', 'hors', 'fermer la fenêtre : le livre de police de l’espace de la société, sous la fenêtre, partie 12', hors='12:E12.2-livre-societe', pages=['F21.1-077-*'])
R('fenetre|annuler|mclose', 'hors', 'annuler : le livre de police de l’espace de la société, sous la fenêtre, partie 12', hors='12:E12.2-livre-societe', pages=['F21.1-077-*'])
R('fenetre|enregistrer|', 'hors', 'pièce complétée : le livre de police de l’espace de la société, partie 12', hors='12:E12.2-livre-societe', pages=['F21.1-077-*'])
for pg in ('F21.1-198-livre-de-police-completer-la-piece-d-identite', 'F21.1-202-livre-de-police-completer-la-piece-d-identite', 'F21.1-206-livre-de-police-completer-la-piece-d-identite'):
    for k, lab in (('fenetre|fermer|mclose', 'fermer'), ('fenetre|annuler|mclose', 'annuler'), ('fenetre|enregistrer|', 'enregistrer')):
        for i in pend(pg, k):
            E(pg, i, 'page', '%s : la page sous la fenêtre (le livre du dossier) n’est dessinée qu’avec la fenêtre ouverte, c’est l’état le plus proche' % lab, cible=pg, plus=True)

# ───────────── Menus des comptes sans page de leur compte dans la partie ─────────────
R('menu|CL C. Lemoine Administrateur · SAS Mobile Express|comptes', 'a_dessiner', 'règle 7 : l’écran « Comptes » n’est dessiné que pour S. Haddad ; aucune page du compte de C. Lemoine', ecran='« Comptes » de la société, vu par C. Lemoine (administrateur de tous les établissements)')
R('menu|CL C. Lemoine Administrateur · SAS Mobile Express|mo mobile express siren', 'hors', 'tuile de la société : le tableau de bord d’un administrateur, partie 11 (même compte)', hors='11:F11.4-graphiques-et-tva-d-un-administrateur')
R('menu|JM J. Masson Propriétaire · SARL Troc Multimédia|comptes', 'a_dessiner', 'règle 7 : l’écran « Comptes » n’est dessiné que pour S. Haddad ; aucune page du compte de J. Masson', ecran='« Comptes » de Troc Multimédia, vu par J. Masson')
R('menu|JM J. Masson Propriétaire · SARL Troc Multimédia|tableau de bord', 'hors', 'tableau de bord de Troc Multimédia (J. Masson, même compte) : l’« À faire » des dépôts, partie 12', hors='12:E12.6-a-faire-depots')
R('menu|JM J. Masson Propriétaire · SARL Troc Multimédia|tr troc multimédia siren', 'hors', 'tuile de la société : le tableau de bord de J. Masson, partie 12 (même compte)', hors='12:E12.6-a-faire-depots')
R('menu|NL N. Lebrun Propriétaire · SAS Lebrun Mobile|comptes', 'a_dessiner', 'règle 7 : l’écran « Comptes » n’est dessiné que pour S. Haddad ; aucune page du compte de N. Lebrun', ecran='« Comptes » de Lebrun Mobile, vu par N. Lebrun')
R('menu|NL N. Lebrun Propriétaire · SAS Lebrun Mobile|tableau de bord', 'hors', 'tableau de bord de Lebrun Mobile (N. Lebrun, même compte), partie 03', hors='03:E3.8-a-faire-regimes-et-exercice')
R('menu|NL N. Lebrun Propriétaire · SAS Lebrun Mobile|le lebrun mobile siren', 'hors', 'tuile de la société : le tableau de bord de N. Lebrun, partie 03 (même compte)', hors='03:E3.8-a-faire-regimes-et-exercice')
R('menu|JM J. Morel Propriétaire · SAS Atelier Morel|comptes', 'a_dessiner', 'règle 7 : l’écran « Comptes » n’est dessiné que pour S. Haddad ; aucune page du compte de J. Morel', ecran='« Comptes » d’Atelier Morel, vu par J. Morel')
R('menu|JM J. Morel Propriétaire · SAS Atelier Morel|données personnelles', 'a_dessiner', 'règle 7 : la page « Données personnelles » n’est dessinée que pour S. Haddad ; aucune page du compte de J. Morel', ecran='« Données personnelles » d’Atelier Morel, vu par J. Morel')
R('menu|JM J. Morel Propriétaire · SAS Atelier Morel|tableau de bord', 'hors', 'tableau de bord d’Atelier Morel (J. Morel, même compte) : « Bonjour J. Morel », partie 15', hors='15:E15.7-075-mon-cabinet')
R('menu|JM J. Morel Propriétaire · SAS Atelier Morel|at atelier morel siren', 'hors', 'tuile de la société : le tableau de bord de J. Morel, partie 15 (même compte)', hors='15:E15.7-075-mon-cabinet')
R('menu|NB N. Bernard Administrateur · SAS Atelier Morel|comptes', 'a_dessiner', 'règle 7 : l’écran « Comptes » n’est dessiné que pour S. Haddad ; aucune page du compte de N. Bernard', ecran='« Comptes » d’Atelier Morel, vu par N. Bernard (administrateur)')
R('menu|NB N. Bernard Administrateur · SAS Atelier Morel|données personnelles', 'a_dessiner', 'règle 7 : la page « Données personnelles » n’est dessinée que pour S. Haddad ; aucune page du compte de N. Bernard', ecran='« Données personnelles » d’Atelier Morel, vu par N. Bernard (administrateur)')
R('menu|NB N. Bernard Administrateur · SAS Atelier Morel|tableau de bord', 'hors', 'tableau de bord d’Atelier Morel vu par N. Bernard (même compte), partie 24', hors='24:E24.2-societe-suspendue-pour-impaye-administrateur')
R('menu|NB N. Bernard Administrateur · SAS Atelier Morel|at atelier morel siren', 'hors', 'tuile de la société : le tableau de bord de N. Bernard, partie 24 (même compte)', hors='24:E24.2-societe-suspendue-pour-impaye-administrateur')
# cabinet
R('menu|CD Claire D. Propriétaire du cabinet|ca cabinet exemple siren', 'page', 'tuile du cabinet : son accueil, même compte (Claire D.)', cible='R21.1-menu-du-cabinet-donnees-personnelles')
R('menu|CD Claire D. Propriétaire du cabinet|portefeuille', 'hors', '« Portefeuille » du cabinet : la liste des dossiers, partie 13', hors='13:R13.3-dossiers-proprietaire')
R('menu|CD Claire D. Propriétaire du cabinet|nouveau dossier', 'hors', '« Nouveau dossier » du cabinet : la fenêtre, partie 13', hors='13:R13.3-nouveau-dossier')
R('menu|CD Claire D. Propriétaire du cabinet|nouveau client', 'hors', '« Nouveau client » du cabinet : la fenêtre « Nouveau dossier », partie 13', hors='13:R13.3-nouveau-dossier')
R('menu|CD Claire D. Propriétaire du cabinet|règles fiscales veille et mises à jour', 'hors', 'veille et mises à jour du cabinet : partie 03', hors='03:E3.4-veille-du-cabinet-versions')
R('menu|CD Claire D. Propriétaire du cabinet|mobile express', 'page', 'dossier 0641 Mobile Express : sa page « Stock et occasions » (même compte, Claire D.)', cible='F21.1-198-livre-de-police-completer-la-piece-d-identite')
R('menu|SV Sarah V. Membre du cabinet|accueil', 'hors', 'accueil du cabinet vu par Sarah V. (même compte), partie 18', hors='18:F18.2-R13.2-accueil-assistante-paie')
R('menu|SV Sarah V. Membre du cabinet|ca cabinet exemple siren', 'hors', 'tuile du cabinet : l’accueil de Sarah V., partie 18 (même compte)', hors='18:F18.2-R13.2-accueil-assistante-paie')
R('menu|SV Sarah V. Membre du cabinet|portefeuille', 'hors', '« Portefeuille » du cabinet : la liste des dossiers, partie 13 (dessinée pour la propriétaire)', hors='13:R13.3-dossiers-proprietaire')
R('menu|SV Sarah V. Membre du cabinet|règles fiscales veille et mises à jour', 'hors', 'veille et mises à jour du cabinet : partie 03', hors='03:E3.4-veille-du-cabinet-versions')

# ───────────── Accueil du cabinet (R21.1) ─────────────
R('contenu|ouvrir les échanges|', 'hors', 'échanges du dossier : le fil filtré, partie 15 (dossier 0427 ; les autres dossiers ont le même écran)', hors='15:R15.1-echanges-du-dossier')
R('contenu|composer l’équipe|', 'hors', 'dossier sans signataire (Maison Ferrand) : « Composer l’équipe », partie 13', hors='13:N13.2-dossier-sans-signataire-proprietaire')
R('contenu|accepter|', 'hors', 'accepter la demande de lien du Dr A. K. : le dossier avec l’équipe proposée, partie 13', hors='13:R13.3-dossier-equipe-proposee')
R('contenu|refuser|', 'hors', 'refuser la demande de lien : retour à la liste des dossiers, partie 13', hors='13:R13.3-dossiers-proprietaire')
R('contenu|voir la fiche|', 'hors', 'la qualité déclarée par Sarah V. : la fiche d’un membre, partie 13', hors='13:N13.1-fiche-d-un-membre')
R('contenu|noter la date|', 'hors', 'fin du lien avec Café Rivoli : le dossier au lien terminé, partie 13', hors='13:R13.3-dossier-lien-termine')
R('contenu|nouveau dossier|', 'hors', '« Nouveau dossier » : la fenêtre, partie 13', hors='13:R13.3-nouveau-dossier')
R('contenu|ouvrir l’administration de la société|', 'hors', 'administration de la société du cabinet : « Espace du cabinet », partie 24', hors='24:R24.2-accueil-du-cabinet-espace-du-cabinet')
R('contenu|échéancier|', 'hors', 'échéancier du cabinet : partie 03', hors='03:E3.13-echeancier-sans-jour-de-depot')
O = 'R21.1-menu-du-cabinet-donnees-personnelles'
E(O, 41, 'page', 'DSN de novembre à déposer (dossier 0427) : l’onglet « Paie et DSN » d’un dossier, dessiné pour Sarah V. (même côté, autre compte et autre dossier)', cible='R21.2-222-paie-et-dsn-pieces-d-un-salarie', plus=True)
E(O, 42, 'hors', 'inviter le Dr A. K. à relier son espace : la fenêtre « Inviter sur PILIQI », partie 13', hors='13:R13.3-inviter-sur-piliqi')
E(O, 43, 'hors', 'crédit de TVA de départ à vérifier (dossier 0655) : l’écran de la TVA, partie 14', hors='14:E14.2-tva-credit-a-verifier')
for i in range(48, 54):
    E(O, i, 'hors', 'pièces à traiter d’un dossier : le suivi des pièces, partie 14', hors='14:R14.1-suivi-des-pieces')
for i in range(54, 59):
    E(O, i, 'hors', 'opérations bancaires à affecter d’un dossier : sa banque, partie 16', hors='16:R16.4-banque-tenue-par-mon-cabinet')
for i in range(59, 63):
    E(O, i, 'hors', 'charges à valider d’un dossier : ses charges, partie 14', hors='14:R14.2-charges-collaboratrice')
for i in (65, 66, 97):
    E(O, i, 'hors', 'invitation envoyée par le cabinet : « Dossiers : invitations envoyées », partie 24', hors='24:R24.1-dossiers-invitations-envoyees-qui-paie')
for i in range(68, 72):
    E(O, i, 'hors', 'préparer la TVA d’un dossier : l’onglet « TVA », partie 17', hors='17:R17.1-tva-noter-le-depot')
E(O, 72, 'hors', 'proposer le partage de la banque (dossier 0512) : « Banque · non partagée », partie 16', hors='16:R16.4-banque-non-partagee')
for i in range(73, 79):
    E(O, i, 'hors', 'programmer l’approbation des comptes : l’onglet « Juridique » du portefeuille, partie 18', hors='18:R18.4-juridique-portefeuille-signataire')
E(O, 80, 'hors', 'inventaire de fin d’exercice (dossier 0655) : « Clôture · étape 3 », partie 17', hors='17:N17.1-cloture-etape-3-inventaire-et-extournes')
E(O, 81, 'hors', 'lettres de mission à signer : « Lettre de mission · signer pour le cabinet », partie 17', hors='17:N17.6-lettre-de-mission-signer-pour-le-cabinet')
E(O, 82, 'hors', 'clôture définitive à faire (dossier 0655) : « Clôture · étape 6 », partie 17', hors='17:N17.1-cloture-etape-6-cloture-definitive')
E(O, 83, 'hors', 'vigilance à revoir (dossier 0427) : la liste des dossiers, partie 13 (aucun écran de la vigilance dessiné ailleurs)', hors='13:R13.3-dossiers-proprietaire')
for i in (90, 91, 93, 94, 95, 96):
    E(O, i, 'hors', 'ouvrir un dossier lié : sa fiche de dossier (même compte, Claire D.), partie 03', hors='03:E3.11-dossier-fiche-fiscalite-reglages-de-la-societe')
E(O, 92, 'hors', 'demande de lien reçue du Dr A. K. : le dossier avec l’équipe proposée, partie 13', hors='13:R13.3-dossier-equipe-proposee')
E(O, 98, 'hors', 'lien terminé avec Café Rivoli : le dossier au lien terminé, partie 13', hors='13:R13.3-dossier-lien-termine')

# ───────────── Menu ancien du cabinet (pages F21.1-198/202/206) : entrées que le moteur avait posées « à dessiner » ─────────────
M = 'menu|CD Claire D. Propriétaire du cabinet|'
R(M + 'tableau de bord', 'hors', 'entrée « Tableau de bord » de l’ancien menu du cabinet : l’accueil du cabinet de Claire D. (même compte), partie 13', hors='13:R13.1-accueil-proprietaire', remplace=True)
R(M + 'collaborateurs', 'hors', 'entrée « Collaborateurs » de l’ancien menu : « Membres et équipes » (même compte), partie 13', hors='13:R13.4-membres', remplace=True)
R(M + 'collaborateurs et droits', 'hors', 'entrée « Collaborateurs et droits » de l’ancien menu : « Membres et équipes » (même compte), partie 13', hors='13:R13.4-membres', remplace=True)
R(M + 'identité', 'hors', 'entrée « Identité » de l’ancien menu : « Identité du cabinet » (même compte), partie 13', hors='13:R13.5-identite-du-cabinet', remplace=True)
R(M + 'clients', 'hors', 'entrée « Clients » de l’ancien menu : la liste des dossiers (même compte), partie 13', hors='13:R13.3-dossiers-proprietaire', remplace=True)
R(M + 'portefeuille', 'hors', '« Portefeuille » du cabinet : la liste des dossiers, partie 13', hors='13:R13.3-dossiers-proprietaire', remplace=True)
R(M + 'à traiter', 'hors', 'entrée « À traiter » de l’ancien menu : l’« À faire » de l’accueil du cabinet (même compte), partie 15', hors='15:R15.2-a-faire-du-cabinet', remplace=True)
R(M + 'ca cabinet exemple siren', 'hors', 'tuile du cabinet : l’accueil de Claire D. (même compte), partie 13', hors='13:R13.1-accueil-proprietaire', pages=['F21.1-*'], remplace=True)

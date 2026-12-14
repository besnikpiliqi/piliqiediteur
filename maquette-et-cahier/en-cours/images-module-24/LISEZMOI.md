# Partie 24 · abonnements et facturation des sociétés par l’éditeur

Images (pas de code) des écrans de la partie 24 de la maquette de PILIQI : l’abonnement de la société (page « Abonnement », moyen de paiement, factures et avoirs de PILIQI, résiliation, réactivation), les retours de la page du prestataire d’encaissement, les bandeaux et les lignes de l’« À faire » qui préviennent d’un moyen manquant, d’un prélèvement rejeté, d’une suspension ou d’un changement de prix, la suspension et la résiliation vues par la société, les établissements comptés, les conditions générales, l’abonnement dans l’espace du cabinet, le journal d’audit, les e-mails. Ouvrir `index.html` : 90 pages, chacune en clair et en sombre, à 1 280 px et à 390 px (360 images WebP sans perte, facteur 2, aucune de plus de 16 383 px de haut), plus 60 images « Tel qu’il est » (clair seulement, 1 280 et 390 px) : 25 ajouts aux écrans existants, 1 correction proposée, 4 écrans modernisés, 60 écrans nouveaux (dont les e-mails). Chaque page existe aussi en HTML autonome (`<nom>.html`), sans script ni appel extérieur. Rien n’est commité ni poussé ; seuls ce dossier et `dessin-p24/` ont été écrits ; les pages des parties précédentes sont lues, jamais modifiées.

## Notes qui valent pour toutes les pages (dites ici une seule fois)

- **Q24.1, Q24.4 et Q24.5, en attente de l’éditeur** : le prix (49,00 € HT par établissement et par mois, « Prix fictif »), le prestataire d’encaissement (« Prestataire d’encaissement (fictif) ») et la plateforme agréée (« plateforme fictive ») montrés dans ces images sont des exemples ; le code attend l’accord de l’éditeur. La phrase est la première de la bande de chaque page qui montre l’un d’eux.
- **Q24.2, Q24.3 et Q24.6 à Q24.13** : l’option recommandée (a) est appliquée dans les images, dite « Q24.n, recommandation appliquée (a) » dans la bande des pages concernées. Les règles déjà installées (`abonnements.md` et les autres fichiers du thème) priment sur l’étude.
- **D1 à D7** : décisions de Claude déjà installées dans `.claude/rules/abonnements.md` et dans le cahier 4 (R400 à R406). Les bandes les citent avec la ligne de la règle.
- **Données fixes** : SAS Mobile Express (Montreuil, Vincennes, Paris 11e, Lyon fermé le 30/11/2027 ; pour la facture à deux territoires, Fort-de-France en Martinique à 8,5 % et Cayenne en Guyane sans TVA, avec la mention « TVA non applicable, art. L. 211-92 du CIBS », empruntés aux parties 1 et 2), S. Haddad propriétaire, L. Fontaine administrateur de tous les établissements ; Cabinet Exemple, Claire D. ; l’éditeur est écrit entre crochets ([Dénomination de l’éditeur], [SIREN]…) ; IBAN, ICS et RUM visiblement fictifs ; adresses sur le domaine `.example` ; dates ancrées au vendredi 03/12/2027 ; montants exacts au centime (par exemple novembre 2027 : 274,40 € HT, 41,84 € de TVA, 316,24 € TTC ; octobre : 294,00 € TTC, avoir de 58,80 €, reste dû 235,20 €). Les écrans qui viennent avec leur société d’origine la gardent (Atelier Morel, Brasserie du Quai avec ses établissements inventés « BRA » et « PQU », Troc Multimédia, Maison Ferrand) ; les numéros de facture de PILIQI sont inventés (séries `K7Q2XD9M4PTH8WRC-…`, `H3M8WQ5R2NXV7D4P-…`, `T5N9XW2K7QDV4M8R-…`). Une ligne « Données fixes » de la bande ne dit que ce qui est propre à la page.
- **Isolation** : aucun écran d’un établissement ne montre l’abonnement d’un autre ni ne le désigne ; l’abonnement est celui de la société, vu dans l’espace de la société ; une facture, un moyen, une demande se désignent par leur uuid, jamais par un `id` ; « Page introuvable. » et « Cette page n’est pas ouverte à votre compte. » ne révèlent rien d’ailleurs.
- **Pas dessinés** : **N24.7** (page publique « Abonnements » : à rédiger depuis `cahier/9-site-public/`, idée par idée, quand l’éditeur le demande) ; **F24.2** (la ligne « coque simple » du LISEZMOI de la partie 2 à aligner sur les écrans de suspension et de résiliation) et **F24.3** (le plan, le module 24) ne sont pas des écrans : ils se règlent dans les fichiers de travail, pas en image.
- **Écran déjà dessiné par Claude et corrigé** : la carte « Société suspendue » de la partie 2 (S1) promettait de préparer, faire valider et déposer les déclarations de TVA pendant la suspension, contre `societe-et-etablissements.md` ; elle est reprise dans **F24.1** (« Correction proposée », la règle citée, la phrase « Correction exigée par la règle citée : elle s’applique, sauf si vous dites non. Si vous dites non, l’écran reste tel qu’il est et la règle se revoit. »).
- **Fenêtres sans image d’origine** : « Fermer l’établissement » et « Rouvrir l’établissement » (E24.5) sont dessinées d’après la règle, avec leur Doute ; la saisie d’une charge préremplie par l’import en charge de toute la société (E24.7) n’est pas redessinée.
- **Pages coupées** : les quatre pages E24.6 qui reprennent l’« À faire » de la partie 23 s’arrêtent sous l’« À faire » (les éléments suivants de la page sont retirés de l’image) pour rester sous 16 383 px de haut à 390 px ; chacune le dit dans une ligne « Écran touché ».
- **Menu** : l’entrée « Abonnement » du menu n’est dessinée (avec son liseré « Ajout ») que dans E24.4 et R24.2 ; les autres pages gardent le menu de leur écran d’origine.
- **Journal d’audit** (E24.11) : un exemple de chaque sorte d’entrée, pas un scénario suivi.
- **Contrôles faits** à chaque image : rien de coupé, pas de défilement de côté à 390 px (hors tableaux qui défilent dans leur cadre, comme dans les pages d’origine), contrastes lisibles en sombre, aucun « magasin », aucun script ni appel extérieur. Une image de chaque sorte a été regardée (ajout, correction, modernisé, nouvel écran, e-mail, page de retour, fenêtre, clair et sombre, 1 280 et 390 px) et chaque écran existant comparé à son « Tel qu’il est ». Les alertes de contraste ou de texte coupé qui restent viennent des pages d’origine (badges « proposé », « Urgent », « Opérations », « Corriger », « Garder », « En attente », liens « Afficher », en-têtes de tableaux défilant à 390 px, filtres de la liste des établissements) : elles ne sont pas corrigées ici.
- **Textes à relire** (écrits par Claude, signalés « Doute » dans les bandes) : les conditions générales CG24.1 à CG24.10 (E24.9) ; les textes des pages de retour du prestataire (N24.9 : « Enregistrement en cours… », « Merci. … traite votre paiement », bouton « Revenir à l’abonnement ») ; plusieurs phrases des e-mails (dont le délai de résolution de 14 jours de EM24.5) ; les fenêtres « Fermer » et « Rouvrir un établissement » ; la catégorie « Opérations » du journal d’audit ; le mot « déclarations » du bandeau de suspension de F24.1.
- **À regarder en premier** : E24.1 (début de l’abonnement après la vérification), E24.2 (suspension pour impayé), F24.1 (la correction), N24.1 (page Abonnement, actif et en retard), N24.3 (moyen de paiement), N24.6 (facture et avoir de PILIQI en PDF), EM24.5 (e-mail de résolution), R24.2 (abonnement dans l’espace du cabinet).

## Ce qui change, page par page

Les lignes ci-dessous sont celles de la bande d’annotation de chaque page.

### E24.1 (2 pages)

- `E24.1-verification-validee-abonnement-administrateur`
  - Ajout : Même page vue par M. Bailly, administrateur de tous les établissements : la carte est la même, sans le bouton du moyen de paiement.
  - Ajout : carte « Votre abonnement commence » sous « Ce que la validation ouvre » : « Depuis le 06/12/2027, PILIQI compte vos établissements ouverts : 49,00 € HT (58,80 € TTC) par établissement et par mois, au jour près. » (abonnements.md l. 29).
  - Ajout : « Établissements comptés aujourd’hui : 2 » avec leur nom et leur code, et « Première facture le 01/01/2028, pour les jours du 06/12 au 31/12 » (abonnements.md l. 25).
  - Ajout : « Ajoutez un moyen de paiement avant le 15/01/2028. » ; le bouton « Ajouter un moyen de paiement » ouvre la fenêtre de N24.3 et n’est montré qu’au propriétaire, jamais depuis un poste reconnu (abonnements.md l. 32).
  - Ajout : liens « Voir votre abonnement » (N24.1) et « Lire les conditions de l’abonnement » (le PDF de la version acceptée) (abonnements.md l. 29).
- `E24.1-verification-validee-abonnement-proprietaire`
  - Ajout : Page « Vérification » de la société validée le 06/12/2027, vue par É. Garnier, propriétaire : la carte « Votre abonnement commence ».
  - Ajout : carte « Votre abonnement commence » sous « Ce que la validation ouvre » : « Depuis le 06/12/2027, PILIQI compte vos établissements ouverts : 49,00 € HT (58,80 € TTC) par établissement et par mois, au jour près. » (abonnements.md l. 29).
  - Ajout : « Établissements comptés aujourd’hui : 2 » avec leur nom et leur code, et « Première facture le 01/01/2028, pour les jours du 06/12 au 31/12 » (abonnements.md l. 25).
  - Ajout : « Ajoutez un moyen de paiement avant le 15/01/2028. » ; le bouton « Ajouter un moyen de paiement » ouvre la fenêtre de N24.3 et n’est montré qu’au propriétaire, jamais depuis un poste reconnu (abonnements.md l. 32).
  - Ajout : liens « Voir votre abonnement » (N24.1) et « Lire les conditions de l’abonnement » (le PDF de la version acceptée) (abonnements.md l. 29).

### F24.1 (1 page)

- `F24.1-societe-suspendue-declaration-de-tva`
  - Changé : « Clôturer vos caisses, déposer et faire valider vos déclarations de TVA. » devient « Clôturer vos caisses ; vos déclarations de TVA se déposent hors de PILIQI pendant la suspension. » (societe-et-etablissements.md l. 19).
  - Ajout : dans « Ce qui est arrêté », une ligne : « Préparer, faire valider ou déposer une déclaration de TVA, déposer une charge. » (societe-et-etablissements.md l. 19).

### N24.1 (16 pages)

- `N24.1-abonnement-actif`
  - Ajout : onglet « Abonnement » : le prix (Prix fictif), la liste des établissements comptés du mois avec leurs jours, leur montant HT prévu et leur taux, le total HT et TTC prévu, le moyen de paiement, la prochaine facture et le contrat (abonnements.md l. 25 ; abonnements.md l. 39).
  - Ajout : boutons « Changer » (moyen de paiement) et « Résilier l’abonnement », pour le propriétaire seul, la double authentification redemandée (abonnements.md l. 32 ; abonnements.md l. 57).
- `N24.1-abonnement-cabinet`
  - Ajout : onglet « Abonnement » : le prix (Prix fictif), la liste des établissements comptés du mois avec leurs jours, leur montant HT prévu et leur taux, le total HT et TTC prévu, le moyen de paiement, la prochaine facture et le contrat (abonnements.md l. 25 ; abonnements.md l. 39).
  - Ajout : l’entrée « Abonnement » du menu du cabinet (R24.2) mène à cette page, la même que celle d’une société : le cabinet paie ses établissements, et chacun de ses clients paie le sien (abonnements.md l. 28 ; cabinets.md l. 120).
- `N24.1-abonnement-cabinet-espace-du-cabinet`
  - Ajout : onglet « Abonnement » : le prix (Prix fictif), la liste des établissements comptés du mois avec leurs jours, leur montant HT prévu et leur taux, le total HT et TTC prévu, le moyen de paiement, la prochaine facture et le contrat (abonnements.md l. 25 ; abonnements.md l. 39).
  - Ajout : l’entrée « Abonnement » du menu du cabinet (R24.2) mène à cette page, la même que celle d’une société : le cabinet paie ses établissements, et chacun de ses clients paie le sien (abonnements.md l. 28 ; cabinets.md l. 120).
  - Ajout : ligne « Espace du cabinet » au prix d’un établissement, parce qu’aucun établissement du cabinet n’est ouvert et que six liens clients sont actifs (abonnements.md l. 27).
- `N24.1-abonnement-carte-expire`
  - Ajout : onglet « Abonnement » : le prix (Prix fictif), la liste des établissements comptés du mois avec leurs jours, leur montant HT prévu et leur taux, le total HT et TTC prévu, le moyen de paiement, la prochaine facture et le contrat (abonnements.md l. 25 ; abonnements.md l. 39).
  - Ajout : bandeau « Votre carte •••• 4242 expire à la fin du mois : changez-la avant le 15/12/2027 » avec « Changer la carte » (abonnements.md l. 56).
- `N24.1-abonnement-compte-sans-acces`
  - Ajout : alerte « Cette page n’est pas ouverte à votre compte. » : le menu de ce compte n’a pas l’entrée « Abonnement » et le serveur refuse l’adresse (abonnements.md l. 33 ; ecrans.md l. 59).
- `N24.1-abonnement-en-retard`
  - Ajout : onglet « Abonnement » : le prix (Prix fictif), la liste des établissements comptés du mois avec leurs jours, leur montant HT prévu et leur taux, le total HT et TTC prévu, le moyen de paiement, la prochaine facture et le contrat (abonnements.md l. 25 ; abonnements.md l. 39).
  - Ajout : bandeau « 235,20 € TTC dus depuis le 15/11/2027 » avec « Régler maintenant » : le reste dû tient compte de l’avoir du 22/11/2027 (abonnements.md l. 61 ; abonnements.md l. 43).
- `N24.1-abonnement-mandat-revoque`
  - Ajout : onglet « Abonnement » : le prix (Prix fictif), la liste des établissements comptés du mois avec leurs jours, leur montant HT prévu et leur taux, le total HT et TTC prévu, le moyen de paiement, la prochaine facture et le contrat (abonnements.md l. 25 ; abonnements.md l. 39).
  - Ajout : bandeau « Votre mandat de prélèvement a été révoqué le 02/12/2027 : ajoutez un moyen de paiement avant le 15/12/2027 » avec « Ajouter un moyen de paiement » ; le bloc « Moyen de paiement » dit qu’il n’y en a plus (abonnements.md l. 56).
- `N24.1-abonnement-paiement-echoue`
  - Ajout : onglet « Abonnement » : le prix (Prix fictif), la liste des établissements comptés du mois avec leurs jours, leur montant HT prévu et leur taux, le total HT et TTC prévu, le moyen de paiement, la prochaine facture et le contrat (abonnements.md l. 25 ; abonnements.md l. 39).
  - Ajout : bandeau « Le prélèvement de votre facture … a été rejeté le 15/11/2027 : provision insuffisante » avec « Régler maintenant » (propriétaire) ; aucun nouveau prélèvement SEPA ne part d’office (abonnements.md l. 55).
- `N24.1-abonnement-poste-reconnu`
  - Ajout : onglet « Abonnement » : le prix (Prix fictif), la liste des établissements comptés du mois avec leurs jours, leur montant HT prévu et leur taux, le total HT et TTC prévu, le moyen de paiement, la prochaine facture et le contrat (abonnements.md l. 25 ; abonnements.md l. 39).
  - Ajout : alerte « L’abonnement ne se gère pas depuis un poste reconnu. » : les boutons ne se montrent pas (abonnements.md l. 57 ; connexion-et-securite.md l. 44).
- `N24.1-abonnement-prix-annonce`
  - Ajout : onglet « Abonnement » : le prix (Prix fictif), la liste des établissements comptés du mois avec leurs jours, leur montant HT prévu et leur taux, le total HT et TTC prévu, le moyen de paiement, la prochaine facture et le contrat (abonnements.md l. 25 ; abonnements.md l. 39).
  - Ajout : bandeau « Le prix de l’abonnement passe à 54,00 € HT … le 01/04/2028. Vous pouvez résilier sans frais jusque-là. » (abonnements.md l. 74).
- `N24.1-abonnement-resiliation-a-venir`
  - Ajout : onglet « Abonnement » : le prix (Prix fictif), la liste des établissements comptés du mois avec leurs jours, leur montant HT prévu et leur taux, le total HT et TTC prévu, le moyen de paiement, la prochaine facture et le contrat (abonnements.md l. 25 ; abonnements.md l. 39).
  - Ajout : bandeau « Votre abonnement prend fin le 31/12/2027 » avec « Annuler la résiliation » (propriétaire seul) ; le bloc « Votre contrat » dit « Fin le 31/12/2027 » (abonnements.md l. 70).
- `N24.1-abonnement-resiliee`
  - Ajout : onglet « Abonnement » : le prix (Prix fictif), la liste des établissements comptés du mois avec leurs jours, leur montant HT prévu et leur taux, le total HT et TTC prévu, le moyen de paiement, la prochaine facture et le contrat (abonnements.md l. 25 ; abonnements.md l. 39).
  - Ajout : bandeau « Votre abonnement est résilié depuis le 30/11/2027 » et « Réactiver l’abonnement » (propriétaire, tant que la société n’est pas effacée) ; la pastille « Résiliée · conservation légale » (abonnements.md l. 73).
- `N24.1-abonnement-suspendue-par-l-editeur`
  - Ajout : onglet « Abonnement » : le prix (Prix fictif), la liste des établissements comptés du mois avec leurs jours, leur montant HT prévu et leur taux, le total HT et TTC prévu, le moyen de paiement, la prochaine facture et le contrat (abonnements.md l. 25 ; abonnements.md l. 39).
  - Ajout : bandeau « Suspendue par l’éditeur le 22/11/2027. » sans bouton de paiement ; « Contacter l’éditeur » reste (abonnements.md l. 63).
- `N24.1-abonnement-suspendue-pour-impaye`
  - Ajout : onglet « Abonnement » : le prix (Prix fictif), la liste des établissements comptés du mois avec leurs jours, leur montant HT prévu et leur taux, le total HT et TTC prévu, le moyen de paiement, la prochaine facture et le contrat (abonnements.md l. 25 ; abonnements.md l. 39).
  - Ajout : bandeau « Société suspendue pour impayé depuis le 14/11/2027 : 143,08 € TTC restent dus depuis le 15/10/2027 » avec « Régler maintenant » ; aucun jour n’est compté pendant la suspension (abonnements.md l. 63 ; abonnements.md l. 25).
- `N24.1-abonnement-suspension-annoncee`
  - Ajout : onglet « Abonnement » : le prix (Prix fictif), la liste des établissements comptés du mois avec leurs jours, leur montant HT prévu et leur taux, le total HT et TTC prévu, le moyen de paiement, la prochaine facture et le contrat (abonnements.md l. 25 ; abonnements.md l. 39).
  - Ajout : bandeau « Votre société sera suspendue le 15/12/2027 faute de paiement de 235,20 € TTC » avec « Régler maintenant » (abonnements.md l. 61).
- `N24.1-abonnement-vue-de-l-administrateur`
  - Ajout : onglet « Abonnement » : le prix (Prix fictif), la liste des établissements comptés du mois avec leurs jours, leur montant HT prévu et leur taux, le total HT et TTC prévu, le moyen de paiement, la prochaine facture et le contrat (abonnements.md l. 25 ; abonnements.md l. 39).
  - Ajout : aucun bouton : ni « Changer », ni « Résilier l’abonnement », ni « Régler maintenant » (abonnements.md l. 32).

### R24.1 (2 pages)

- `R24.1-dossiers-invitations-envoyees-qui-paie`
  - Ajout : « Votre client paie son propre abonnement à PILIQI, dès la validation de sa société. » sous « Invitations envoyées » (cabinets.md l. 120).
- `R24.1-inviter-sur-piliqi-qui-paie`
  - Ajout : « Votre client paie son propre abonnement à PILIQI, dès la validation de sa société. » (cabinets.md l. 120).

### E24.2 (3 pages)

- `E24.2-societe-suspendue-par-l-editeur`
  - Ajout : Page d’une société suspendue par l’éditeur, vue par H. Morel, propriétaire : la date, aucun bouton de paiement, « Contacter l’éditeur ».
  - Changé : la pastille « Suspendue » devient « Suspendue par l’éditeur » (abonnements.md l. 63).
  - Ajout : « Suspendue par l’éditeur le 22/11/2027. » sans bouton de paiement : « Contacter l’éditeur » reste (abonnements.md l. 63).
  - Ajout : dans « Ce qui reste possible », deux lignes : « Payer votre abonnement et télécharger vos factures de PILIQI. » et « Recevoir vos factures d’achat. » : ni un impayé ni une suspension ne bloquent jamais ces deux gestes (abonnements.md l. 66).
  - Écran touché : la ligne « Clôturer vos caisses, déposer et faire valider vos déclarations de TVA. » reste ici telle que dessinée : elle est corrigée par F24.1, avec sa règle, dans une page à part.
- `E24.2-societe-suspendue-pour-impaye-administrateur`
  - Ajout : Même page vue par N. Bernard, administrateur de tous les établissements : le montant dû se lit, mais aucun bouton ne paie.
  - Changé : la pastille « Suspendue » devient « Suspendue pour impayé » (abonnements.md l. 63).
  - Ajout : « Seul le propriétaire peut régler. » à la place de « Régler maintenant » : l’administrateur de tous les établissements lit la page, sans aucun bouton (abonnements.md l. 32).
  - Ajout : dans « Ce qui reste possible », deux lignes : « Payer votre abonnement et télécharger vos factures de PILIQI. » et « Recevoir vos factures d’achat. » : ni un impayé ni une suspension ne bloquent jamais ces deux gestes (abonnements.md l. 66).
  - Écran touché : la ligne « Clôturer vos caisses, déposer et faire valider vos déclarations de TVA. » reste ici telle que dessinée : elle est corrigée par F24.1, avec sa règle, dans une page à part.
- `E24.2-societe-suspendue-pour-impaye-proprietaire`
  - Ajout : Page d’une société suspendue pour impayé, vue par H. Morel, propriétaire : la cause, le montant dû, « Régler maintenant ».
  - Changé : la pastille « Suspendue » devient « Suspendue pour impayé » (abonnements.md l. 63).
  - Ajout : sous le bandeau, « 143,08 € TTC restent dus depuis le 15/10/2027 (factures …) » et « Votre société reprend dès que le paiement est confirmé. » ; « Régler maintenant » (propriétaire seul, N24.3) et « Voir les factures de PILIQI » (abonnements.md l. 63).
  - Ajout : dans « Ce qui reste possible », deux lignes : « Payer votre abonnement et télécharger vos factures de PILIQI. » et « Recevoir vos factures d’achat. » : ni un impayé ni une suspension ne bloquent jamais ces deux gestes (abonnements.md l. 66).
  - Écran touché : la ligne « Clôturer vos caisses, déposer et faire valider vos déclarations de TVA. » reste ici telle que dessinée : elle est corrigée par F24.1, avec sa règle, dans une page à part.

### N24.2 (2 pages)

- `N24.2-factures-de-piliqi-avec-factures-avoir-et-reste-du`
  - Ajout : liste de 25 par page : numéro, période, date d’émission, HT et TTC, échéance, état (« Prélèvement prévu le 15/12/2027 », « Payée le … », « En retard », « Avoir »), transmission (« Déposée sur la plateforme le … ») et « Télécharger le PDF » (abonnements.md l. 87 ; abonnements.md l. 46).
  - Ajout : filtres « Toutes », « À payer », « Avoirs » : ils filtrent les lignes déjà chargées, sans appel au serveur (ecrans.md).
  - Ajout : bandeau « Reste dû : 235,20 € TTC » avec « Régler maintenant » (propriétaire seul) ; le reste dû est une colonne de la facture, jamais recompté (developpement.md l. 115).
  - Ajout : l’avoir K7Q2XD9M4PTH8WRC-000011 corrige la facture K7Q2XD9M4PTH8WRC-000010 (Lyon compté deux fois) : il diminue le reste dû (abonnements.md l. 43).
- `N24.2-factures-de-piliqi-vide`
  - Ajout : « Votre première facture arrivera le 01/01/2028. » (abonnements.md l. 38).

### R24.2 (2 pages)

- `R24.2-accueil-du-cabinet-espace-du-cabinet`
  - Ajout : dans l’« À faire », la ligne qui dit que l’« Espace du cabinet » est comptée au prix d’un établissement tant que le cabinet a au moins un lien actif (abonnements.md l. 27).
- `R24.2-accueil-du-cabinet-menu-et-a-faire`
  - Ajout : lien « Abonnement » dans le menu du cabinet, après « Journal d’audit » : il ouvre les écrans N24.1 et N24.2 pour le cabinet (abonnements.md l. 34).
  - Ajout : dans l’« À faire », la ligne « Ajoutez un moyen de paiement à votre abonnement avant le 15/12/2027. » (tableau-de-bord.md l. 59).

### E24.3 (1 page)

- `E24.3-societe-resiliee-factures-et-reactivation`
  - Ajout : Page d’une société résiliée, vue par H. Morel, propriétaire : « Résiliée · conservation légale », ses factures de PILIQI, la réception de ses factures d’achat et la réactivation.
  - Ajout : pastille « Résiliée · conservation légale » à côté de la date (abonnements.md l. 70).
  - Ajout : carte « Vos factures de PILIQI » : le reste dû, « votre départ et vos téléchargements n’en dépendent pas », le lien vers la liste (abonnements.md l. 75 ; abonnements.md l. 70).
  - Ajout : carte « Vos factures d’achat » : « Désignez une autre plateforme agréée : jusqu’au 30/11/2028 au plus tard, PILIQI continue de recevoir vos factures, en lecture seule. » et le lien vers « Après votre départ » (abonnements.md l. 72).
  - Ajout : « Réactiver l’abonnement » (N24.5), pour le propriétaire seul, tant que la société n’est pas effacée (abonnements.md l. 73).

### N24.3 (6 pages)

- `N24.3-fenetre-carte`
  - Ajout : fenêtre « Comment voulez-vous payer ? » : « Prélèvement SEPA » (mandat signé sur la page du prestataire) ou « Carte » (enregistrée sur cette page), le code de double authentification redemandé même sur un appareil de confiance, puis « Continuer sur la page de Prestataire d’encaissement (fictif) », un simple lien, sans formulaire ni script du prestataire dans PILIQI (abonnements.md l. 52 ; connexion-et-securite.md l. 44).
- `N24.3-fenetre-code-incorrect`
  - Ajout : fenêtre « Comment voulez-vous payer ? » : « Prélèvement SEPA » (mandat signé sur la page du prestataire) ou « Carte » (enregistrée sur cette page), le code de double authentification redemandé même sur un appareil de confiance, puis « Continuer sur la page de Prestataire d’encaissement (fictif) », un simple lien, sans formulaire ni script du prestataire dans PILIQI (abonnements.md l. 52 ; connexion-et-securite.md l. 44).
  - Ajout : alerte « Code de double authentification incorrect. » sous le champ : rien ne change (connexion-et-securite.md l. 44).
- `N24.3-fenetre-prelevement-sepa`
  - Ajout : fenêtre « Comment voulez-vous payer ? » : « Prélèvement SEPA » (mandat signé sur la page du prestataire) ou « Carte » (enregistrée sur cette page), le code de double authentification redemandé même sur un appareil de confiance, puis « Continuer sur la page de Prestataire d’encaissement (fictif) », un simple lien, sans formulaire ni script du prestataire dans PILIQI (abonnements.md l. 52 ; connexion-et-securite.md l. 44).
- `N24.3-regler-maintenant-choix`
  - Ajout : fenêtre « Régler maintenant » : le reste dû, puis la même page du prestataire, ou « Payer par virement » ; le code de double authentification redemandé (abonnements.md l. 57).
- `N24.3-regler-maintenant-rien-a-payer`
  - Ajout : alerte « Cette facture n’a plus rien à payer. » : le serveur relit la facture avant de payer ; la fenêtre reste ouverte (abonnements.md l. 57).
- `N24.3-regler-maintenant-virement`
  - Ajout : « Payer par virement » : l’IBAN de l’éditeur, son BIC et la référence de la facture ; l’IBAN de l’éditeur est celui de l’éditeur, jamais celui de la société (abonnements.md l. 51).

### E24.4 (1 page)

- `E24.4-menu-societe-abonnement`
  - Ajout : Menu de l’espace de la société, vu par S. Haddad, propriétaire : l’entrée « Abonnement » après « Journal d’audit ».
  - Ajout : entrée « Abonnement » après « Journal d’audit » : elle ouvre la page « Abonnement » (N24.1), qui a deux onglets, « Abonnement » et « Factures de PILIQI » (N24.2) ; pour le propriétaire et l’administrateur de tous les établissements (abonnements.md l. 33).
  - Écran touché : le menu garde « API et webhooks » (E22.1, partie 22) et « Intégrations » (E23.10, partie 23), réunis dans l’image « Tel qu’il est » : chacune des deux parties n’en montrait qu’une.

### N24.4 (5 pages)

- `N24.4-resilier-date-future`
  - Ajout : fenêtre « Résilier l’abonnement » : la date (aujourd’hui par défaut), la phrase sur la réception des factures électroniques, « Votre dernière facture arrivera le 01/01/2028. », le nom de la société à retaper, le code de double authentification (abonnements.md l. 70 ; abonnements.md l. 72).
  - Ajout : à une date future, la résiliation s’annule jusqu’à cette date (« Annuler la résiliation », N24.1) (abonnements.md l. 70).
- `N24.4-resilier-fenetre`
  - Ajout : fenêtre « Résilier l’abonnement » : la date (aujourd’hui par défaut), la phrase sur la réception des factures électroniques, « Votre dernière facture arrivera le 01/01/2028. », le nom de la société à retaper, le code de double authentification (abonnements.md l. 70 ; abonnements.md l. 72).
- `N24.4-resilier-refus-code`
  - Ajout : fenêtre « Résilier l’abonnement » : la date (aujourd’hui par défaut), la phrase sur la réception des factures électroniques, « Votre dernière facture arrivera le 01/01/2028. », le nom de la société à retaper, le code de double authentification (abonnements.md l. 70 ; abonnements.md l. 72).
  - Ajout : alerte « Code de double authentification incorrect. » : rien ne se résilie.
- `N24.4-resilier-refus-nom`
  - Ajout : fenêtre « Résilier l’abonnement » : la date (aujourd’hui par défaut), la phrase sur la réception des factures électroniques, « Votre dernière facture arrivera le 01/01/2028. », le nom de la société à retaper, le code de double authentification (abonnements.md l. 70 ; abonnements.md l. 72).
  - Ajout : alerte « Le nom saisi n’est pas celui de la société. » : rien ne se résilie.
- `N24.4-resilier-refus-poste-reconnu`
  - Ajout : alerte « L’abonnement ne se gère pas depuis un poste reconnu. » : le serveur refuse (abonnements.md l. 57).

### E24.5 (5 pages)

- `E24.5-creation-derniere-etape-apres-la-validation`
  - Ajout : Dernière étape de la création d’un établissement : ce qu’il coûtera, société validée.
  - Ajout : à la dernière étape, sous le récapitulatif : « Dès son ouverture, cet établissement est compté dans votre abonnement : 49,00 € HT par mois, au jour près. » (abonnements.md l. 25).
- `E24.5-creation-derniere-etape-avant-la-validation`
  - Ajout : Dernière étape de la création d’un établissement : ce qu’il coûtera, société qui attend encore son courrier.
  - Ajout : à la dernière étape, sous le récapitulatif : « Rien n’est facturé avant la validation de votre société. » (abonnements.md l. 30).
- `E24.5-etablissements-compte-ce-mois`
  - Ajout : Liste des établissements, vue par C. Ferrand, propriétaire : la ligne « Compté ce mois » de chaque établissement.
  - Ajout : « Compté ce mois : 31 jours » sur chaque établissement ouvert toute l’année, « — » sur celui qui est fermé (Gustavia · Hôtel, fermé le 24/10/2027) : les jours se comptent au calendrier du territoire (abonnements.md l. 25 ; abonnements.md l. 28).
  - Ajout : la ligne ne se montre qu’au propriétaire et à l’administrateur de tous les établissements ; aucun montant ni aucun jour d’un autre établissement ne paraît dans un établissement (abonnements.md l. 33).
- `E24.5-fermer-un-etablissement-fenetre`
  - Ajout : Fenêtre « Fermer l’établissement » ouverte depuis le menu « Autres gestes » de Marigot : la phrase sur son abonnement.
  - Ajout : « Son abonnement s’arrête ce jour : le 03/12/2027 est le dernier jour compté. » ; un établissement fermé n’est plus compté dès le lendemain (abonnements.md l. 25).
- `E24.5-rouvrir-un-etablissement-fenetre`
  - Ajout : Fenêtre « Rouvrir l’établissement » ouverte depuis le menu « Autres gestes » de Gustavia : la phrase sur son abonnement.
  - Ajout : « Son abonnement reprend aujourd’hui. » ; un établissement rouvert est compté de nouveau dès le jour de sa réouverture (abonnements.md l. 25).

### N24.5 (3 pages)

- `N24.5-reactiver-fenetre`
  - Ajout : fenêtre « Réactiver l’abonnement » : « Votre abonnement reprend aujourd’hui : vos établissements ouverts sont comptés dès ce jour. », le moyen de paiement à confirmer, le code de double authentification (abonnements.md l. 73).
- `N24.5-reactiver-refus-societe-effacee`
  - Ajout : alerte « Une société effacée ne se réactive pas : inscrivez-la de nouveau. » : le serveur refuse (abonnements.md l. 73).
- `N24.5-reactiver-refus-societe-revoquee`
  - Ajout : alerte « Une société révoquée ne se réactive pas. » : le serveur refuse (abonnements.md l. 73).

### E24.6 (5 pages)

- `E24.6-a-faire-changement-de-prix`
  - Ajout : Tableau de bord de la société, vu par S. Haddad, propriétaire : le prix annoncé trois mois avant.
  - Ajout : « Le prix de l’abonnement change le 01/04/2028. » : il est annoncé par e-mail, par bandeau et dans l’« À faire » trois mois avant sa date (abonnements.md l. 74).
  - Écran touché : l’image s’arrête sous l’« À faire », pour tenir sous la hauteur d’image permise à 390 px : ce qui suit (graphiques, vérification, cabinet comptable, établissements) est celui de « Tel qu’il est », qu’aucun ajout ne touche.
- `E24.6-a-faire-moyen-de-paiement`
  - Ajout : Tableau de bord de la société, vu par S. Haddad, propriétaire : les trois lignes de l’« À faire » sur le moyen de paiement, montrées ensemble pour les lire ; une société n’en voit qu’une à la fois.
  - Ajout : « Ajoutez un moyen de paiement à votre abonnement avant le 15/12/2027. » (tableau-de-bord.md l. 59 ; abonnements.md l. 35).
  - Ajout : « Votre carte expire à la fin du mois : changez-la avant le 15/12/2027. » (abonnements.md l. 56).
  - Ajout : « Votre mandat de prélèvement a été révoqué : ajoutez un moyen de paiement. » (abonnements.md l. 56).
  - Écran touché : l’image s’arrête sous l’« À faire », pour tenir sous la hauteur d’image permise à 390 px : ce qui suit (graphiques, vérification, cabinet comptable, établissements) est celui de « Tel qu’il est », qu’aucun ajout ne touche.
- `E24.6-a-faire-plateforme-a-designer`
  - Ajout : Page d’une société résiliée, vue par H. Morel, propriétaire : la ligne qui demande de désigner une autre plateforme agréée.
  - Ajout : « Désignez une autre plateforme agréée : PILIQI reçoit vos factures jusqu’au 30/11/2028 au plus tard. » (abonnements.md l. 72).
- `E24.6-a-faire-retard-et-suspension`
  - Ajout : Tableau de bord de la société, vu par S. Haddad, propriétaire : la facture en retard et la suspension annoncée.
  - Ajout : « Facture de PILIQI K7Q2XD9M4PTH8WRC-000010 : 235,20 € dus depuis le 15/11/2027. » avec « Régler maintenant » (abonnements.md l. 61).
  - Ajout : « Votre société sera suspendue le 15/12/2027 faute de paiement. » (abonnements.md l. 61).
  - Écran touché : l’image s’arrête sous l’« À faire », pour tenir sous la hauteur d’image permise à 390 px : ce qui suit (graphiques, vérification, cabinet comptable, établissements) est celui de « Tel qu’il est », qu’aucun ajout ne touche.
- `E24.6-a-faire-vue-de-l-administrateur`
  - Ajout : Tableau de bord de la société, vu par L. Fontaine, administrateur de tous les établissements : les mêmes lignes, sans aucun bouton.
  - Ajout : les mêmes lignes que pour le propriétaire, sans « Régler maintenant » ; sous la première, « Seul le propriétaire peut régler. » (abonnements.md l. 32).
  - Écran touché : l’image s’arrête sous l’« À faire », pour tenir sous la hauteur d’image permise à 390 px : ce qui suit (graphiques, vérification, cabinet comptable, établissements) est celui de « Tel qu’il est », qu’aucun ajout ne touche.

### N24.6 (2 pages)

- `N24.6-avoir-de-piliqi`
  - Ajout : « Avoir n° … » : il cite la facture qu’il corrige, porte ses lignes négatives au même taux et dit l’effet sur le reste dû : de 294,00 € à 235,20 € TTC (abonnements.md l. 43).
  - Ajout : Lyon, compté deux fois sur la facture d’octobre : −49,00 € HT, TVA −9,80 €, −58,80 € TTC ; le crédit d’un avoir sur une facture payée s’impute sur la facture suivante ou se rembourse à la demande de la société (abonnements.md l. 43).
- `N24.6-facture-de-piliqi-deux-territoires`
  - Ajout : l’éditeur (dénomination, forme, capital, siège, SIREN, RCS, n° de TVA, entre crochets : rien n’est choisi), « Facture n° K7Q2XD9M4PTH8WRC-000012 », les dates d’émission et d’échéance, la société facturée avec son SIREN, son n° de TVA et son siège (abonnements.md l. 41).
  - Ajout : « Prestations de services · Abonnement PILIQI du 01/11/2027 au 30/11/2027 » ; une ligne par établissement : nom, code, territoire, du … au …, « n jours sur 30 », prix mensuel HT, montant HT, taux ou mention (abonnements.md l. 39).
  - Ajout : trois taux dans une facture : 20 % pour les établissements de la métropole, 8,5 % pour Fort-de-France (Martinique), et « TVA non applicable, art. L. 211-92 du CIBS » pour Cayenne (Guyane) ; totaux par taux, TVA, total HT et TTC (abonnements.md l. 44 ; documents-de-vente.md l. 80).
  - Ajout : échéance du 15/12/2027, prélèvement SEPA avec la RUM et l’ICS de l’éditeur ; « Cette facture vaut notification du prélèvement. » ; l’IBAN de l’éditeur pour un virement ; pénalités, indemnité de 40 € et absence d’escompte (abonnements.md l. 42 ; abonnements.md l. 53).
  - Ajout : pied « Page 1 sur 1 » et empreinte SHA-256 ; dépôt sur la plateforme de l’éditeur le jour de l’émission (abonnements.md l. 46).

### E24.7 (3 pages)

- `E24.7-a-attribuer-facture-de-piliqi`
  - Ajout : Page « À attribuer » vue par S. Haddad, propriétaire : la facture de PILIQI du 01/12/2027, adressée au seul SIREN de la société, arrive ici.
  - Ajout : la facture de PILIQI K7Q2XD9M4PTH8WRC-000012 (316,24 € TTC) arrive par la plateforme de l’éditeur, adressée au seul SIREN de la société, et se range ici comme toute facture reçue : elle ne se montre qu’au propriétaire et à l’administrateur de tous les établissements (facture-electronique.md l. 51 ; abonnements.md l. 47).
  - Changé : le bandeau « 3 factures reçues attendent leur établissement. » devient « … attendent leur établissement ou la société. » (facture-electronique.md l. 51).
  - Données fixes : « 3 factures » devient « 4 factures » : la facture de PILIQI en plus.
- `E24.7-a-attribuer-importer-en-charge-de-toute-la-societe`
  - Ajout : Page « À attribuer » de la facture électronique, vue par S. Haddad, propriétaire : le bouton « Importer en charge de toute la société » sur la ligne adressée au seul SIREN.
  - Ajout : sur toute ligne « Adressée au seul SIREN de la société », un troisième bouton « Importer en charge de toute la société » : il ouvre la saisie de la charge préremplie, de type « Abonnements et logiciels » quand le fournisseur est l’éditeur (facture-electronique.md l. 51 ; charges-et-tva.md l. 21).
  - Changé : le bandeau « 3 factures reçues attendent leur établissement. » devient « 3 factures reçues attendent leur établissement ou la société. » (facture-electronique.md l. 51).
- `E24.7-a-attribuer-sans-le-bouton`
  - Ajout : Même page vue par C. Lemoine, administrateur d’une sélection d’établissements : aucun bouton « Importer en charge de toute la société » et aucune facture de PILIQI.
  - Ajout : le bouton « Importer en charge de toute la société » ne se montre qu’à qui peut ajouter une charge « Toute la société » ; la facture de PILIQI n’apparaît qu’au propriétaire et à l’administrateur de tous les établissements (facture-electronique.md l. 51 ; ecrans.md l. 62).

### E24.8 (1 page)

- `E24.8-premieres-etapes-rien-n-est-facture`
  - Ajout : Premières étapes de la société qui attend son courrier, vue par É. Garnier, propriétaire : la ligne sur ce qui est facturé, et quand.
  - Ajout : ligne grise sous les étapes : « Configurez votre société gratuitement pendant que la lettre arrive : rien n’est facturé avant la validation. Ensuite, 49,00 € HT par établissement ouvert et par mois. » (abonnements.md l. 30).

### N24.8 (5 pages)

- `N24.8-changement-de-prix`
  - Ajout : bandeau « Le prix de l’abonnement passe à 54,00 € HT le 01/04/2028. Prix fictif » : pour le propriétaire et l’administrateur de tous les établissements, sur chaque page de l’espace de la société, jamais dans un établissement ; le bouton, que le propriétaire seul voit, suit la garde de son geste (abonnements.md l. 35 ; ecrans.md l. 62).
- `N24.8-plateforme-a-designer`
  - Ajout : bandeau « Désignez une autre plateforme agréée : PILIQI reçoit vos factures jusqu’au 30/11/2028 au plus tard. » : pour le propriétaire et l’administrateur de tous les établissements, sur chaque page de l’espace de la société, jamais dans un établissement ; le bouton, que le propriétaire seul voit, suit la garde de son geste (abonnements.md l. 35 ; ecrans.md l. 62).
- `N24.8-prelevement-rejete`
  - Ajout : bandeau « Le prélèvement de votre facture K7Q2XD9M4PTH8WRC-000010 a été rejeté. » : pour le propriétaire et l’administrateur de tous les établissements, sur chaque page de l’espace de la société, jamais dans un établissement ; le bouton, que le propriétaire seul voit, suit la garde de son geste (abonnements.md l. 35 ; ecrans.md l. 62).
- `N24.8-sans-moyen`
  - Ajout : bandeau « Ajoutez un moyen de paiement avant le 15/12/2027. » : pour le propriétaire et l’administrateur de tous les établissements, sur chaque page de l’espace de la société, jamais dans un établissement ; le bouton, que le propriétaire seul voit, suit la garde de son geste (abonnements.md l. 35 ; ecrans.md l. 62).
- `N24.8-suspension-annoncee`
  - Ajout : bandeau « Votre société sera suspendue le 15/12/2027 faute de paiement de 235,20 € TTC. » : pour le propriétaire et l’administrateur de tous les établissements, sur chaque page de l’espace de la société, jamais dans un établissement ; le bouton, que le propriétaire seul voit, suit la garde de son geste (abonnements.md l. 35 ; ecrans.md l. 62).

### E24.9 (2 pages)

- `E24.9-conditions-changent-prix`
  - Ajout : Écran « Les conditions générales changent » présenté au propriétaire à sa connexion, quand la nouvelle version change le prix.
  - Ajout : « Le prix de l’abonnement passe à 54,00 € HT par établissement et par mois le 01/04/2028. Vous pouvez résilier sans frais jusque-là. » et le lien « Résilier l’abonnement » (N24.4) (abonnements.md l. 74).
- `E24.9-conditions-generales-abonnement`
  - Ajout : Page publique des conditions générales d’utilisation : la nouvelle partie « Abonnement ».
  - Ajout : partie « L’abonnement », dix paragraphes numérotés (le prix, le début et la durée, les jours comptés, la facture et le paiement, le retard et la suspension, votre résiliation, notre résiliation, le changement de prix, après la fin de l’abonnement, vos mentions), et son entrée « Abonnement » dans le sommaire (abonnements.md l. 71).

### N24.9 (5 pages)

- `N24.9-enregistrement-en-cours`
  - Ajout : « Enregistrement en cours… » tant que la notification du prestataire n’est pas arrivée : rien ne s’enregistre par ce retour (abonnements.md l. 58).
- `N24.9-moyen-enregistre`
  - Ajout : « Moyen de paiement enregistré : prélèvement SEPA, IBAN ••••1234, RUM … » : seules les références reçues par la notification signée s’affichent (abonnements.md l. 52).
- `N24.9-moyen-refuse`
  - Ajout : « Prestataire d’encaissement (fictif) n’a pas accepté ce moyen de paiement. Essayez-en un autre. » (abonnements.md l. 54).
- `N24.9-paiement-en-cours-de-confirmation`
  - Ajout : retour de « Régler maintenant » : le paiement ne s’enregistre qu’à la notification signée de sa réussite ; la facture reste due jusque-là (abonnements.md l. 54).
- `N24.9-rien-enregistre`
  - Ajout : « Vous n’avez rien enregistré : votre moyen de paiement n’a pas changé. » : le client a quitté la page du prestataire sans finir (abonnements.md l. 54).

### E24.10 (1 page)

- `E24.10-apres-votre-depart-factures-de-piliqi`
  - Ajout : Page « Après votre départ » de la société résiliée, vue par J. Masson, propriétaire : les factures de PILIQI et ce qui retarde « Effacer maintenant ».
  - Ajout : section « Factures de PILIQI » : « Vos factures d’abonnement restent téléchargeables ici ; l’éditeur les garde dix ans. » (abonnements.md l. 48).
  - Ajout : si un reste est dû : « Votre export et votre attestation ne dépendent pas de ce paiement. » (abonnements.md l. 75).
  - Ajout : sous « Effacer maintenant », tant que la réception continue : « Possible quand votre nouvelle plateforme agréée reçoit vos factures, ou à partir du 15/11/2028. » (donnees-personnelles.md l. 51 ; caisse-et-clotures.md l. 145).

### E24.11 (1 page)

- `E24.11-journal-d-audit-abonnement`
  - Ajout : Journal d’audit de la société, vu par S. Haddad, propriétaire : les entrées de l’abonnement.
  - Ajout : entrées « Moyen de paiement de l’abonnement ajouté », « … changé », « … retiré », « Facture de PILIQI réglée », « Abonnement résilié (fin le …) », « Résiliation à venir annulée », « Abonnement réactivé », « Société suspendue pour impayé » et « Suspension levée (paiement reçu) » (emails-audit-fichiers.md l. 45).
  - Données fixes : « 23 entrées » devient « 32 entrées » : les neuf entrées d’exemple ajoutées.

### EM24.1 (2 pages)

- `EM24.1-email-votre-facture-carte`
  - Ajout : variante carte : « Débit de votre carte •••• 4242 le 15/12/2027 » au lieu du prélèvement SEPA (abonnements.md l. 53).
- `EM24.1-email-votre-facture-prelevement`
  - Ajout : objet « Votre facture PILIQI K7Q2XD9M4PTH8WRC-000012 » ; le corps dit la période, le montant TTC et « Prélèvement le 15/12/2027 sur le compte ••••1234 (RUM …, ICS …) » ; le bouton « Vos factures » ouvre « Factures de PILIQI » (abonnements.md l. 53 ; abonnements.md l. 87).

### EM24.2 (1 page)

- `EM24.2-email-paiement-refuse`
  - Ajout : objet « Paiement refusé : facture PILIQI K7Q2XD9M4PTH8WRC-000010 » ; la cause donnée par le prestataire et « Régler maintenant » ; aucun nouveau prélèvement SEPA d’office (abonnements.md l. 55).

### EM24.3 (1 page)

- `EM24.3-email-facture-en-retard`
  - Ajout : objet « Facture PILIQI K7Q2XD9M4PTH8WRC-000010 en retard » ; le montant, l’échéance et « Régler maintenant » (abonnements.md l. 61).

### EM24.4 (2 pages)

- `EM24.4-email-rappel-facture`
  - Ajout : objet « Rappel : facture PILIQI K7Q2XD9M4PTH8WRC-000010 » ; le reste dû après l’avoir (abonnements.md l. 61).
- `EM24.4-email-rappel-facture-carte`
  - Ajout : variante carte : « Une nouvelle tentative sur votre carte a échoué » ; seule une carte refusée se présente de nouveau, une fois, sept jours après l’échéance (abonnements.md l. 55).

### EM24.5 (2 pages)

- `EM24.5-email-mise-en-demeure`
  - Ajout : objet « Mise en demeure : facture PILIQI K7Q2XD9M4PTH8WRC-000010 » ; le montant et « À défaut de paiement avant le 15/12/2027, votre société sera suspendue : ses établissements passeront en lecture seule. » (abonnements.md l. 61).
- `EM24.5-email-mise-en-demeure-resolution`
  - Ajout : variante après trois mois : « À défaut de paiement avant le 29/02/2028, l’éditeur résoudra votre abonnement le 01/03/2028. » (abonnements.md l. 64).

### EM24.6 (1 page)

- `EM24.6-email-societe-suspendue-pour-impaye`
  - Ajout : objet « Votre société est suspendue pour impayé » ; ce qui reste possible, la TVA hors de PILIQI et « Régler maintenant » (abonnements.md l. 63 ; abonnements.md l. 66).

### EM24.7 (1 page)

- `EM24.7-email-societe-de-nouveau-active`
  - Ajout : objet « Votre société est de nouveau active » ; « Paiement reçu le 06/12/2027. » (abonnements.md l. 63).

### EM24.8 (1 page)

- `EM24.8-email-carte-expire-bientot`
  - Ajout : objet « Votre carte expire bientôt » ; la carte masquée, sa fin de validité et « Changer la carte » (abonnements.md l. 56).

### EM24.9 (1 page)

- `EM24.9-email-mandat-n-est-plus-valable`
  - Ajout : objet « Votre mandat de prélèvement n’est plus valable » : révoqué ou caduc (abonnements.md l. 56).

### EM24.10 (2 pages)

- `EM24.10-email-rappel-designer-plateforme`
  - Ajout : rappel mensuel tant que la réception continue (abonnements.md l. 72).
- `EM24.10-email-resiliation-de-votre-abonnement`
  - Ajout : objet « Résiliation de votre abonnement PILIQI » ; date de fin, effets, export, réception des factures jusqu’au 30/11/2028 (abonnements.md l. 70 ; abonnements.md l. 72).

### EM24.11 (1 page)

- `EM24.11-email-le-prix-change`
  - Ajout : objet « Le prix de votre abonnement PILIQI change le 01/04/2028 » ; ancien et nouveau prix HT et TTC, « Vous pouvez résilier sans frais jusqu’au 31/03/2028. » (abonnements.md l. 74).

### EM24.12 (1 page)

- `EM24.12-email-alerte-moyen-de-paiement-change`
  - Ajout : objet « Le moyen de paiement de votre abonnement a changé » ; quoi, quand, depuis quel appareil et « Ce n’est pas vous ? Changez votre mot de passe et contactez l’éditeur. » (connexion-et-securite.md l. 51).

## Relecture du coordinateur

- « 23 entrées » devenu « 32 entrées » (E24.11) et « 3 factures » devenu « 4 factures » (E24.7, facture de PILIQI) sont passés en « Données fixes » : ils ne changent que des exemples.
- La pastille « Suspendue pour impayé » ou « Suspendue par l’éditeur » (E24.2) s’appuie sur `abonnements.md` l. 63 (l. 62 au commit e76f4c61, où elle a été complétée) : « la pastille et la page de la société disent laquelle ».
- Les numéros de ligne cités ont été remis à jour sur les règles du commit df946a83 (règles de la partie 25 installées), par le texte de chaque ligne ; les pages `depart-*` restent telles qu’elles étaient.

## Balayage des données du 14/12/2026

- Données fixes · SIREN 498 … 53 (numéro réel, masqué) → 004 981 270 (8 pages, dont 4 « tel qu’il est »).
- Données fixes · SIRET 498 … 19 (numéro réel, masqué) → 004 981 270 00012, clé de Luhn recalculée (2 pages, dont 1 « tel qu’il est »).
- Données fixes · SIRET 498 … 27 (numéro réel, masqué) → 004 981 270 00020, clé de Luhn recalculée (2 pages, dont 1 « tel qu’il est »).
- Données fixes · code d’activité 10.71C → 10.71H (1 page).
- Données fixes · code d’activité 47.19B (NAF rév. 2) → 47.78H (NAF 2025) (3 pages).
- Données fixes · code d’activité 47.25Z (NAF rév. 2) → 47.25Y (NAF 2025) (2 pages).
- Données fixes · code d’activité 47.29Z (NAF rév. 2) → 47.27H (NAF 2025) (3 pages).
- Données fixes · code d’activité 55.10Z (NAF rév. 2) → 55.10Y (NAF 2025) (3 pages).
- Données fixes · code d’activité 55.20Z (NAF rév. 2) → 55.20Y (NAF 2025) (3 pages).
- Bande · une ligne « Données fixes » ajoutée dans la liste des changements de 6 pages dont les numéros ou les codes diffèrent maintenant de ceux de leur page « tel qu’il est » : E24.5-creation-derniere-etape-apres-la-validation, E24.5-creation-derniere-etape-avant-la-validation, E24.5-etablissements-compte-ce-mois, E24.5-fermer-un-etablissement-fenetre, E24.5-rouvrir-un-etablissement-fenetre, R24.1-inviter-sur-piliqi-qui-paie.
- Images · 13 pages recapturées sur 13 modifiées (44 images, mêmes variantes qu’avant : clair et sombre à 1 280 et à 390 px, clair seul pour les pages « tel qu’il est », WebP sans perte, mêmes noms) : E24.5-creation-derniere-etape-apres-la-validation, E24.5-creation-derniere-etape-avant-la-validation, E24.5-etablissements-compte-ce-mois, E24.5-fermer-un-etablissement-fenetre, E24.5-rouvrir-un-etablissement-fenetre, R24.1-dossiers-invitations-envoyees-qui-paie, R24.1-inviter-sur-piliqi-qui-paie, R24.2-accueil-du-cabinet-espace-du-cabinet, R24.2-accueil-du-cabinet-menu-et-a-faire, depart-R24.1-dossiers-invitations-envoyees-qui-paie, depart-R24.1-inviter-sur-piliqi-qui-paie, depart-R24.2-accueil-du-cabinet-espace-du-cabinet, depart-R24.2-accueil-du-cabinet-menu-et-a-faire.

- Complément du 14/12/2026 : le SIREN du Garage Lemoine (R24.1-dossiers-invitations-envoyees-qui-paie), 527 340 910 à clé fausse, devient 005 273 404, le numéro déjà donné à cette société ; ligne « Données fixes » ajoutée, page recapturée ; le départ garde l’ancien numéro.

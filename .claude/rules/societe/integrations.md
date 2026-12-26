---
paths:
  - "app/Domain/Facturation/**/ConnexionStripe*"
  - "app/Domain/Facturation/**/CompteStripeSociete*"
  - "app/Filament/Societe/**/Integrations*"
  - "tests/**/Integrations*"
  - "database/migrations/*_create_comptes_paiement_en_ligne_table.php"
  - "database/migrations/*_create_connexions_stripe_en_cours_table.php"
---

# Intégrations

Compte Stripe de la société connecté par Stripe Connect et son état, au niveau de la société ; le lien de paiement, le passage, les contestations et les remboursements signalés sont dans commun/lien-de-paiement.

## Boutons qui l’ouvrent

- « Intégrations » (entrée de menu) : Propriétaire ; administrateur de tous les établissements en lecture

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Continuer vers Stripe | N23.8 | Inscrit l’acceptation de la commission au journal d’audit de la société, puis demande la double authentification. | `traces_evenements` | IPL24, IPL31 |
| Confirmer (compte Stripe) | E23.10, N23.11, N23.8 | Le propriétaire confirme que le compte Stripe lu est celui de sa société. | `comptes_paiement_en_ligne` | IPL25 |
| Confirmer (double authentification) | E23.10, N23.11, N23.8 | Le code juste, PILIQI envoie le propriétaire chez Stripe choisir le compte. | `connexions_stripe_en_cours` | IPL23, IPL24 |
| Confirmer (compte bancaire d’un fournisseur) | E23.10, N23.11, N23.8 | Carte de la page du fond : le propriétaire confirme le compte à confirmer, qui devient le compte en cours, avec la double authentification. | `rib_fournisseurs` | CAT105, CEQ100 |
| Annuler la nomination | E23.10 | Bouton de la page du fond : annule la nomination d’un responsable, qui retrouve son rôle et ses cases d’avant (action de `societe/comptes`). | `affectations`, `autorisations_affectations` | CEQ43, CEQ44 |
| Garder | E23.10 | Bouton de la page du fond : garde la nomination d’un responsable (action de `societe/comptes`). | `affectations` | CEQ43, CEQ44 |
| Descendre | E23.10 | Bouton de la page du fond : descend une carte de graphique et garde l’ordre (action du tableau de bord). | `users` | TDB79 |
| Retirer | E23.10 | Bouton de la page du fond : retire une carte de graphique et garde le choix (action du tableau de bord). | `users` | TDB79 |
| Monter | E23.10 | Bouton de la page du fond : monte une carte de graphique et garde l’ordre (action du tableau de bord). | `users` | TDB79 |
| Couper | N23.12, N23.8 | Confirmé avec la double authentification, coupe le compte et ferme les liens ouverts qui s’en servent. | `comptes_paiement_en_ligne`, `liens_paiement` | IPL28 |
| Reconnecter le compte | N23.12, N23.8 | Après la double authentification, envoie le propriétaire chez Stripe reconnecter le compte. | `connexions_stripe_en_cours` | IPL24, IPL27 |
| Ce n’est pas le bon compte | N23.11 | Abandonne le compte qui attendait sa confirmation. | `comptes_paiement_en_ligne` | IPL25 |

### Sans effet

- Corriger
- Connecter votre compte Stripe
- Couper le compte
- Connecter un autre compte

## Tâches

- `comptes_paiement_en_ligne` : la ligne naît au retour de Stripe ; les notifications de Stripe et la tâche quotidienne changent son état. (IPL27)
- `connexions_stripe_en_cours` : le retour de Stripe marque la connexion utilisée. (IPL24)

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| E23.10 | `images-module-1d/images-module-23-E23.10-menu-societe-integrations` | MOBILE EXPRESS ; Bonjour S. Haddad ; À faire ; À confirmer ; Factures avec un autre compte ; Chiffre d’affaires HT par mois ; TVA à payer par mois (estimation) ; Chiffre d’affaires par établissement |
| N23.11 | `images-module-23/N23.11-compte-stripe-refuse`, `images-module-23/N23.11-confirmer-le-compte-stripe`, `images-module-23/N23.11-confirmer-le-compte-stripe-nom-different`, `images-module-23/N23.11-connexion-n-a-pas-abouti` | Compte Stripe de la société ; Établissements ; Confirmer votre compte Stripe ; Compte Stripe revenu de Stripe |
| N23.12 | `images-module-23/N23.12-compte-d-un-etablissement`, `images-module-23/N23.12-fenetre-couper-compte-compte-propre-etablissemen`, `images-module-23/N23.12-fenetre-couper-compte-compte-propre-etablissemen-apres` | Compte Stripe de Mobile Express · Montreuil · Croix-de-Chavaux |
| N23.5 | `images-module-23/N23.5-integrations-administrateur`, `images-module-23/N23.5-integrations-proprietaire`, `images-module-1c/images-module-23-N23.5-integrations-administrateur` | Intégrations ; Paiement en ligne ; Plateforme agréée ; Banque |
| N23.8 | `images-module-23/N23.8-compte-de-la-societe-branche`, `images-module-23/N23.8-compte-de-la-societe-non-branche`, `images-module-23/N23.8-compte-de-la-societe-poste-reconnu`, `images-module-23/N23.8-compte-stripe-propre-creteil-soleil-etat-coupe-m`, `images-module-23/N23.8-compte-stripe-societe-etat-coupe-page-n23-8-apre`, `images-module-23/N23.8-fenetre-brancher-le-compte-de-la-societe`, `images-module-23/N23.8-fenetre-couper-le-compte-de-la-societe`, `images-module-23/N23.8-fenetre-double-authentification` | Compte Stripe de la société ; Établissements ; Compte Stripe de Mobile Express · Créteil · Soleil |

## Boutons qui ouvrent

- « i » (E23.10)
- « Ce n’est pas le bon compte » (N23.11) : N23.8 · Compte Stripe de la société : non branché

## Mène à

- `acces/connexion` : « Déconnexion »
- `etablissement/tableau-de-bord` : « 2 brouillons de facture · 1 devis qui expire · 1 achat à valider · 1 pièce du fournisseur… »
- `societe/banque` : « Ouvrir »
- `societe/cabinet-comptable` : « Cabinet Exemple »
- `societe/charges` : « Corriger »
- `societe/comptes` : « Annuler la nomination », « Garder », « Voir »
- `societe/donnees-personnelles` : « Lire l’annonce », « Lire l’avis », « Ouvrir », « Voir »
- `societe/facture-electronique` : « Ouvrir »
- `societe/fournisseurs` : « Confirmer »
- `societe/tableau-de-bord` : « Voir la liste », « Voir les chiffres », « Vérifié après appel »
- `societe/ventes` : « 10 »

## Tables

- `comptes_paiement_en_ligne` : compte Stripe que la société connecte à PILIQI ; celui de la société, dont se servent ses établissements, ou celui d'un seul établissement quand la ligne en porte un.
- `connexions_stripe_en_cours` : connexion d'un compte Stripe commencée par le propriétaire et attendue au retour de Stripe, pour la société ou, quand la ligne en porte un, pour un seul établissement ; elle sert une seule fois.

## Lot

- L82

## Fichiers communs

- `commun/isolation`, `commun/isolation-espace-de-la-societe`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/vitesse-et-tables-de-totaux`, `commun/outillage`, `commun/demandes-repetees`, `commun/lien-de-paiement`, `commun/double-authentification`, `commun/organisation`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`, `commun/commission-du-paiement-en-ligne`

## Règles

### Intégrations et paiement en ligne

- [IPL23] Le compte Stripe (décision de Claude, option recommandée) : la société a un compte Stripe, à son nom et sous son contrat, que le propriétaire seul connecte, coupe et reconnecte dans « Intégrations » de l'espace de la société, jamais depuis un poste reconnu, la double authentification redemandée, la société validée et son régime de TVA choisi ; ni un administrateur, ni un responsable, ni le cabinet lié, ni l'expert-comptable déclaré : « Le compte de paiement en ligne ne se connecte pas depuis un poste reconnu. » (décision de Claude, option recommandée). Chaque établissement s'en sert, sauf celui pour lequel le propriétaire connecte un autre compte Stripe au nom de la société, qui est alors le compte de cet établissement (décision de Claude, option recommandée) ; un même compte Stripe ne sert qu'une fois, dans une seule société, tant qu'il est connecté à PILIQI ; la reconnexion du même compte dans la même société reprend sa ligne, un autre compte fait une ligne nouvelle ; un compte déjà connecté à PILIQI pour une autre société, ou que Stripe refuse parce qu'une autre plateforme le contrôle, se refuse par un seul message, « Ce compte Stripe ne peut pas être connecté à votre société. Choisissez ou créez un autre compte chez Stripe. », qui ne dit jamais pourquoi ; PILIQI ne garde rien de ce refus et ne débranche jamais chez Stripe un compte connecté pour une autre société.
  - [IPL24] Connexion (Stripe Connect ; un seul bouton, PILIQI ne créant aucun compte) : le bouton « Connecter votre compte Stripe » ouvre une fenêtre où le propriétaire coche d'abord la case d'acceptation de la commission de PILIQI, à son prix TTC lu au moment de l'affichage, le même pour chaque établissement (texte : voir « Commission du paiement en ligne », « Annonce »), sans laquelle « Continuer vers Stripe » reste grisé, la case n'existant pas à 0 € ; puis, par « Continuer vers Stripe », le propriétaire, après sa double authentification, va sur la page d'autorisation de Stripe (Stripe Connect, OAuth des comptes Standard), y choisit le compte de la société ou en crée un, puis revient dans PILIQI ; PILIQI ne crée aucun compte chez Stripe, n'y préremplit rien et ne voit jamais le mot de passe Stripe. Le compte reste celui de la société, avec son tableau de bord Stripe complet : elle y paie ses frais et répond de ses pertes, et PILIQI n'en contrôle rien. Chaque paiement est une session de paiement que PILIQI crée sur ce compte (en-tête `Stripe-Account`), avec la commission de PILIQI dans `payment_intent_data[application_fee_amount]`, absente à 0 € (voir « Commission du paiement en ligne »), sans `transfer_data` ni `on_behalf_of`. Le retour de Stripe : le `state` envoyé à Stripe porte l'uuid public d'une connexion en cours et un secret de 32 octets tirés au hasard, dont seule l'empreinte se garde, comparée en temps constant ; il est lié à la société, au compte visé (celui de la société ou celui d'un établissement), au propriétaire et à sa session ; il vaut dix minutes et sert une fois ; il se marque utilisé dans la transaction qui le lit, avant l'échange du code. Le code ne s'échange qu'une fois, sans jamais de nouvel essai, car Stripe coupe la connexion d'un code échangé deux fois. Un `state` faux, expiré, déjà servi ou d'une autre session, un refus chez Stripe (`access_denied`) ou un échange en échec rendent « La connexion à Stripe n'a pas abouti. Recommencez depuis « Intégrations ». », sans rien enregistrer. Le retour, qui porte le code, renvoie aussitôt (303) à la page de confirmation, sans le code ni le `state` dans l'adresse ; son adresse complète ne s'écrit dans aucun journal, ni dans celui du serveur web. La connexion en cours est une ligne de `connexions_stripe_en_cours` (table : voir « Vitesse et tables de totaux », « Paiement en ligne ») ; elle s'efface un jour après son expiration ou son usage (commission retenue sur chaque paiement : décision de l'éditeur ; le reste : décision de Claude, option recommandée).
  - [IPL25] À la connexion, PILIQI lit chez Stripe le nom légal du titulaire (`company.name`, à défaut le nom public du profil, `business_profile.name`) et le montre au propriétaire : « Ce compte Stripe est au nom de [nom lu chez Stripe]. » ; Stripe ne donne pas le SIREN, et aucun écran ne dit que PILIQI l'a lu. Le propriétaire confirme par la case « Ce compte Stripe est celui de [dénomination], SIREN [SIREN] », gardée avec la connexion, le nom lu et l'instant, et inscrite au journal d'audit ; le compte attend cette confirmation dans l'état « à confirmer ». Un nom lu qui ne contient pas la dénomination de la société, comparée sans casse, accents, ponctuation ni forme juridique, ou l'absence de nom, avertit en rouge sans bloquer : « Le nom de ce compte Stripe ne ressemble pas à celui de [dénomination] : vérifiez que c'est bien le compte de votre entreprise. » ; le nom ne se compare qu'à la dénomination de la société, sans aucune recherche dans les autres sociétés. Sans confirmation dans les trente minutes, ou sur « Ce n'est pas le bon compte », un compte nouveau passe « abandonné » et PILIQI le débranche chez Stripe ; une reconnexion abandonnée rend au compte son état d'avant, et PILIQI le débranche chez Stripe, sauf si cet état est « coupé », qui garde sa date de coupure ; le contrôle de l'unicité ne lit que l'identifiant du compte (voir « Lectures permises hors portée ») (décision de Claude, option recommandée).
  - [IPL26] PILIQI ne garde d'un compte connecté que son identifiant chez Stripe (`acct_…`), son état, le nom lu, la confirmation et leurs dates, jamais une clé, un jeton ni un secret propre à la société ; la réponse de Stripe à l'échange du code, avec ses jetons dépréciés (`access_token`, `refresh_token`, clé publiable), ne s'écrit ni en base, ni dans un journal, ni dans le journal des interfaces. Les clés de la plateforme, son identifiant OAuth (`client_id`) et le secret de signature des notifications sont des secrets de l'éditeur, dans la configuration de production, jamais en base, dans le dépôt ni dans un journal (voir « Administration de l'éditeur », « Compte Stripe de la plateforme ») ; aucun écran d'une société n'a de geste sur un secret. En production, seul le mode réel de Stripe sert : un compte connecté, un appel ou une notification en mode test (`livemode` faux) y est refusé ou ignoré ; le mode test ne sert qu'hors de la production, avec ses propres réglages (décision de Claude, option recommandée).
  - [IPL27] États, chacun lu chez Stripe : « à confirmer », au retour de Stripe, en attente de la case ; « à compléter chez Stripe », `details_submitted` ou `charges_enabled` faux, lu à la connexion puis par `account.updated` ; « connecté », `charges_enabled` vrai ; « à reconnecter », par `account.application.deauthorized`, quand la société retire l'accès chez Stripe ou que son compte se ferme ; « en erreur », quand Stripe refuse les appels sur ce compte, constaté à l'appel et par une tâche quotidienne ; « coupé » et « débranché », ci-dessous ; « abandonné », ci-dessus. Seul un compte connecté ouvre un lien ou un passage. « À compléter », « à reconnecter » et « en erreur » vont à l'« À faire » du propriétaire, « à reconnecter » aussi par e-mail. Un compte que la société débranche chez Stripe, ou que Stripe ferme, ne reçoit plus rien : il passe « à reconnecter », ou « débranché » s'il était coupé, et l'« À faire » du propriétaire dit : « Votre compte Stripe n'est plus connecté à PILIQI : les contestations et les remboursements de ses paiements n'arriveront plus. Reconnectez-le, ou notez-les vous-même. » ; la contre-passation à la main de ses paiements suit « Après le paiement ». Une panne du point d'arrivée des notifications est un incident de l'éditeur, qui en alerte ses administrateurs, jamais un état du compte d'une société (décision de Claude, option recommandée).
  - [IPL28] « Couper le compte » (propriétaire, double authentification) ferme ses liens ouverts (« Fermé ») et n'ouvre plus aucun passage : couper le compte de la société ferme les liens ouverts des établissements qui s'en servent, couper le compte d'un établissement ses seuls liens. La fermeture ou la cession d'un établissement, à sa date, ferme ses liens et coupe le compte propre à cet établissement, jamais celui de la société ; la société qui reprend l'établissement connecte son propre compte. Un compte coupé reste connecté chez Stripe, et les contestations, les remboursements et les versements de ses paiements passés se lisent encore quinze mois (code monétaire et financier, L. 133-24 ; CNIL, délibération n° 2018-303, art. 4.2) ; à leur terme, PILIQI le débranche chez Stripe (`/oauth/deauthorize`), il passe « débranché » et sa ligne reste (décision de Claude, option recommandée).
  - [IPL29] Le paiement s'enregistre dans l'établissement de la facture ; PILIQI n'envoie à Stripe que le nom de cet établissement, jamais celui d'un autre, et aucun écran d'un établissement ne dit que le compte sert à d'autres ; un écran d'un établissement ne lit que ses propres paiements pas encore versés et l'état du compte (branché ou non), jamais l'identifiant Stripe ni les autres établissements (tables : voir « Vitesse et tables de totaux », « Paiement en ligne ») (décision de Claude, option recommandée).
  - [IPL30] Une notification est protégée par l'identifiant de son événement, unique pour son compte Stripe (`compte_paiement_en_ligne`, `evenement`) ; chaque écriture qu'elle fait est en plus unique, dans l'établissement, par l'objet de Stripe qu'elle traite et le type de l'événement, car Stripe peut envoyer deux événements pour un même objet (voir « Paiements et avoirs, demandes répétées ») (décision de Claude, option recommandée).
  - [IPL31] Connexion, acceptation de la commission de PILIQI qui la précède, confirmation, abandon, coupure, débranchement chez Stripe (par la société, par Stripe ou par PILIQI au terme des quinze mois), reconnexion, création et retrait d'un lien s'inscrivent au journal d'audit de la société ; la connexion, la coupure et le débranchement envoient une alerte de sécurité au propriétaire (voir « Connexion et sécurité des comptes ») (décision de Claude, option recommandée). Tests du compte Stripe (décision de Claude, option recommandée) : Stripe est simulé dans la CI, qui ne l'appelle jamais, et chaque cas a son test : connexion acceptée ou refusée chez Stripe, `state` faux, expiré, déjà servi, d'une autre session, d'une autre société ou d'un autre établissement, code refusé ou échangé deux fois ; compte refusé, déjà connecté pour une autre société (même message, rien sur elle, aucun débranchement), contrôlé par une autre plateforme ou en mode test ; nom lu différent ou absent ; confirmation faite, abandonnée, délai de trente minutes passé ; droits : propriétaire seul, double authentification, poste reconnu refusé ; notification à la signature fausse ou trop ancienne, d'un autre mode, d'un compte inconnu, débranché ou coupé, en double, en désordre, deux événements pour un même objet ; débranchement chez Stripe et reconnexion ; coupure, puis débranchement au terme ; isolation de chaque lecture et de chaque écriture (sociétés, établissements, compte de la société et compte d'un établissement) ; concurrence (groupe `concurrence`) : deux retours du même `state`, deux sociétés qui connectent le même compte, deux notifications du même événement ; chaque geste de chaque écran en navigateur, sous Chromium, dont l'aller vers Stripe et le retour, simulés ; les tests de la commission : voir « Commission du paiement en ligne », « Tests ».
- [IPL54] Cabinet lié et expert-comptable déclaré (décision de Claude) : ils ne branchent, ne coupent ni ne voient aucun compte et ne créent ni ne retirent aucun lien ; ils lisent le paiement en ligne, sa contre-passation et le versement affecté comme toute pièce de leur lecture, jamais le compte, le lien ni les passages, qui ne sont pas des pièces (voir « Cabinets d'expertise comptable », « Comptabilité de la société »).
- [IPL55] Les connecteurs d'outils comptables, la lecture automatique des pièces et l'API publique ne se font pas ; les autres services extérieurs de « Outillage » (agrégateur bancaire, signature électronique, réception d'e-mails, authentification unique, autres plateformes agréées) restent hors de PILIQI tant que l'éditeur ne les a pas acceptés, un par un, simulés seulement dans la maquette (voir « Outillage ») ; aucun écran de PILIQI ne les annonce, ni « bientôt », ni bouton grisé (décision de Claude, option recommandée).

### Intégrations et paiement en ligne · Lectures permises hors portée

- [IPL67] À la page « Intégrations » de l'espace de la société, pour le propriétaire et l'administrateur qui a accès à tous les établissements : l'état du compte Stripe de la société et de chaque compte propre d'un établissement, et les paiements pas encore versés de chaque établissement (nombre, total), jamais leurs secrets (décision de Claude, option recommandée).
- [IPL69] La connexion d'un compte Stripe, au retour de Stripe : d'abord la connexion en cours que désigne l'uuid public du `state`, dans la société active, son secret comparé à l'empreinte ; puis, dans tout le logiciel, sur la seule colonne de l'identifiant Stripe des comptes encore connectés, le fait que ce compte sert déjà ; PILIQI n'en tire que le refus de « Le compte Stripe », jamais la société ni l'établissement de l'autre ligne.

# Partie 4 : images des écrans, à faire accepter par l’éditeur

73 pages dessinées pour la partie 4 (catalogue : clients, fournisseurs de la société, services, VIES) : 32 pages d’écrans nouveaux, 32 pages d’ajouts à des écrans existants et 9 pages de corrections proposées, soit 292 images. Ce sont des images : aucun code n’est écrit. Rien ne remplace les règles de `.claude/rules/` ni l’étude de la partie 4 ; en cas d’écart, elles priment.

## Comment lire ce dossier

- `index.html` montre les images, en trois groupes : écrans nouveaux, ajouts aux écrans existants, corrections proposées. Chaque image est dans un simple `<div class="cadre">`, sans chargement différé et sans défilement de côté.
- Chaque page HTML est autonome, du même nom que ses images, sans script ni appel extérieur ; la police Inter est intégrée et les icônes sont en SVG dans la page. Les fenêtres sont dessinées ouvertes, la page derrière elles est `inert`.
- Chaque page existe en mode clair et sombre, à 1 280 et à 390 px, en WebP sans perte au facteur 2 : `<page>-<clair|sombre>-<1280|390>.webp`.
- Les écrans nouveaux sont dessinés dans le style des modules 1 à 3 (`module-4.css` n’ajoute que ce qui manquait). Les ajouts et les corrections gardent la page existante figée telle que la maquette la rend : aucun écran existant n’est redessiné. L’ajout est entouré d’un liseré en tirets avec l’étiquette « Ajout » ; la correction est encadrée avec l’étiquette « Correction proposée », et une phrase dit ce qui change (« Aujourd’hui : … Proposé : … »).
- Chaque page porte en tête une bande « Annotation de maquette · ne se code pas » qui dit ce que montre l’écran et rappelle la décision de l’étude qui s’y applique. Cette bande n’est pas un écran.
- Aucun écran n’appelle le serveur pour un geste qui ne change que l’affichage ; le mot « magasin » n’apparaît nulle part : PILIQI parle d’établissements. Rien dans le panneau d’un établissement ne laisse deviner un autre établissement ni une autre société.

## Données fictives

Dates à partir du 03/12/2027. Chaque SIREN et chaque SIRET dessiné passe la clé de Luhn (vérifié par script sur toutes les pages), la clé des numéros de TVA français est vérifiée aussi ; les numéros de TVA étrangers ont le bon format et sont d’exemple (DE812345674, BE0412345678, TGCA 0201 2345). Adresses e-mail en `@exemple.fr`. Aucune vraie entreprise ni vraie personne. La société est « Mobile Express » (SIREN 005 569 900), les établissements ceux de la maquette (Montreuil · Croix-de-Chavaux, Vincennes · Château, Paris 11e · Oberkampf) ; l’établissement de Saint-Martin « Marigot · Rue de la République » est fictif. Les SIREN et SIRET des fournisseurs et des clients professionnels de la maquette actuelle ne passaient pas la clé de Luhn : ils sont remplacés, dans toutes les pages, par des numéros valides qui commencent par « 00 » (préfixe jamais attribué), avec leur n° de TVA français recalculé par la clé officielle. Un script contrôle qu’aucun SIREN ou SIRET de 9 ou 14 chiffres ne commence autrement (hors les numéros de TVA allemand et grec d’exemple, qui ne sont pas des SIREN).

## Les pages

### Écrans nouveaux

| Repère | Page (nom du fichier) | Ce qu’elle montre | Nature |
|---|---|---|---|
| N4.1 | `N4.1-fournisseurs-de-la-societe.html` | La page « Fournisseurs » de l’espace de la société : trois tuiles (fournisseurs, achats de l’année, archivés), filtres Actifs, Archivés, Tous, pays ou territoire, recherche, colonnes SIREN, SIRET, n° de TVA, « Créée dans », achats de l’année et dernière facture, menu « ⋯ » de la ligne ouvert, boutons « Exporter » et « Nouveau fournisseur ». | Nouveau |
| N4.1 | `N4.1-fournisseurs-de-la-societe-archives.html` | Le filtre « Archivés » : les fournisseurs retirés de tous les établissements, la puce « Archivé » sur chaque ligne, « Restaurer » dans le menu « ⋯ ». | Nouveau |
| N4.1 | `N4.1-fournisseurs-de-la-societe-vide.html` | La page avant toute fiche : trois tuiles à zéro et la phrase de la règle, avec « Nouveau fournisseur ». | Nouveau |
| N4.1 | `N4.1-fournisseurs-de-la-societe-sans-revente.html` | La page d’une société dont aucun établissement n’a coché « Revente d’articles » : aucune fiche de fournisseur, la phrase de la règle. | Nouveau |
| N4.1 | `N4.1-fournisseurs-de-la-societe-administrateur.html` | La page d’un administrateur dont la portée est une sélection d’établissements : « Créée dans » écrit « — » pour une fiche créée dans un établissement hors de sa portée, que rien ne nomme ; les achats de l’année sont ceux de sa portée. | Nouveau |
| N4.1 | `N4.1-nouveau-fournisseur.html` | La fenêtre de création d’une fiche de fournisseur dans l’espace de la société : pays ou territoire en liste, nom, SIREN exigé pour un fournisseur établi en France, SIRET facultatif, n° de TVA, adresse, téléphone, e-mail. | Nouveau |
| N4.1 | `N4.1-nouveau-fournisseur-siret-deja-pris.html` | Le refus d’un SIRET déjà porté par un autre fournisseur de la société, dans l’espace de la société : le message dit d’afficher les fournisseurs archivés pour le restaurer. | Nouveau |
| N4.1 | `N4.1-nouveau-fournisseur-siren-de-la-societe.html` | Le refus du SIREN de la société sur une fiche de fournisseur : le message ne nomme aucun établissement. | Nouveau |
| N4.1 | `N4.1-nouveau-fournisseur-doublon-de-siren.html` | L’alerte de doublon : plusieurs fiches d’un même SIREN (plusieurs SIRET) sont permises, l’alerte demande seulement de vérifier que ce n’est pas un doublon. | Nouveau |
| N4.2 | `N4.2-fiche-fournisseur-de-la-societe.html` | La fiche d’un fournisseur dans l’espace de la société : identité (SIREN, SIRET, n° de TVA, adresse, téléphone, e-mail), phrase grise « Créée le … dans … par … · modifiée le … », tableau « Achats par établissement », boutons « Modifier » et « Archiver ». | Nouveau |
| N4.2 | `N4.2-fiche-fournisseur-de-la-societe-archive.html` | La fiche d’un fournisseur archivé : puce « Archivé », bandeau « Ce fournisseur n’est plus proposé dans vos établissements. », bouton « Restaurer » à la place de « Archiver ». | Nouveau |
| N4.2 | `N4.2-archiver-un-fournisseur.html` | La fenêtre « Archiver ce fournisseur » : la phrase de la règle (il n’est plus proposé, un achat en brouillon chez lui ne peut plus se valider), rien n’est supprimé. | Nouveau |
| N4.2 | `N4.2-fiche-fournisseur-administrateur.html` | La fiche vue par un administrateur d’une sélection d’établissements : le tableau « Achats par établissement » ne montre que les établissements de sa portée, et la phrase grise ne dit rien d’une écriture faite hors de sa portée. | Nouveau |
| N4.3 | `N4.3-vies-avant.html` | La fenêtre ouverte depuis le menu « ⋯ » de la fiche : le n° à vérifier et son pays, la phrase qui dit à quoi sert la vérification, « Vérifier » et « Fermer ». | Nouveau |
| N4.3 | `N4.3-vies-valide.html` | La fenêtre « Vérifier sur VIES » après une réponse « Valide » : le n° et son pays, la puce de l’état, le n° de consultation, le n° de TVA de la société envoyé comme demandeur, le nom et l’adresse renvoyés. | Nouveau |
| N4.3 | `N4.3-vies-non-valide.html` | La réponse « Non valide » : la vente ne peut pas être exonérée ; le message de la règle propose de vérifier le n° avec le client ou d’émettre avec la TVA française. | Nouveau |
| N4.3 | `N4.3-vies-indisponible.html` | L’état « VIES indisponible » : aucune réponse du pays, rien de gardé comme preuve, la phrase de la règle. | Nouveau |
| N4.3 | `N4.3-vies-sans-numero-de-consultation.html` | Une société sans n° de TVA vérifie sans être demandeur : « Sans n° de consultation », la réponse « Valide » garde sa valeur de preuve. | Nouveau |
| N4.3 | `N4.3-vies-nom-different.html` | Le nom renvoyé par VIES est très différent de celui de la fiche : un avertissement qui ne bloque rien. | Nouveau |
| N4.4 | `N4.4-tgca-et-engagement-stock.html` | La fenêtre de la fiche d’un client professionnel d’un établissement de Saint-Martin : « N° d’identification TGCA », la liste des engagements « Comptabiliser en stock les biens achetés » (date, qui l’a noté, puce), « Enregistrer le n° » et « Noter un engagement ». | Nouveau |
| N4.4 | `N4.4-tgca-sans-numero.html` | Un client qui n’a ni n° TGCA ni engagement : une ligne « stock » ne lui est pas vendue ; la fenêtre le dit. | Nouveau |
| N4.4 | `N4.4-tgca-annuler-un-engagement.html` | Un engagement noté par erreur s’annule avec son motif : la ligne reste, avec la puce « Annulé » et le motif ; rien ne s’efface. | Nouveau |
| N4.5 | `N4.5-donnees-personnelles-du-client.html` | La fenêtre du menu « ⋯ » de la fiche d’un particulier : ce que PILIQI garde (fiche, nombre de documents, dernière activité), la durée de garde des documents, ce que l’anonymisation efface, « Exporter ses données » et « Anonymiser la fiche ». | Nouveau |
| N4.5 | `N4.5-anonymiser-la-fiche.html` | Le geste « Anonymiser la fiche » demande une confirmation : la phrase dit que cela ne se défait pas. | Nouveau |
| N4.6 | `N4.6-fiches-a-anonymiser.html` | La fenêtre ouverte depuis la carte « Fiches à anonymiser » de l’« À faire » : les fiches de particuliers inactives depuis 3 ans (nom, dernière activité, nombre de documents), cases à cocher, « Tout cocher », « Anonymiser les fiches cochées », « Garder » et « Fermer ». | Nouveau |
| N4.6 | `N4.6-fiches-a-anonymiser-vide.html` | La fenêtre quand aucune fiche n’est inactive depuis 3 ans. | Nouveau |
| N4.7 | `N4.7-importer-des-clients-fichier.html` | Étape 1 de l’import : « Télécharger le modèle » et le dépôt du fichier. | Nouveau |
| N4.7 | `N4.7-importer-des-clients-fichier-refuse.html` | Un fichier qui n’est pas au format du modèle est refusé avant tout aperçu. | Nouveau |
| N4.7 | `N4.7-importer-des-clients-apercu.html` | Étape 2 : l’aperçu ligne par ligne, lignes prêtes, à vérifier (doublon possible) et refusées avec leur raison (« SIREN de 8 chiffres », « Pays inconnu »), « Importer 3 fiches ». | Nouveau |
| N4.7 | `N4.7-importer-des-clients-resultat.html` | Étape 3 : ce qui est créé, ignoré et refusé, avec le rapport à télécharger. | Nouveau |
| N4.7 | `N4.7-importer-des-services-apercu.html` | L’import des services d’un établissement : même fenêtre, colonnes propres aux services (catégorie, prix TTC). | Nouveau |
| N4.7 | `N4.7-importer-des-fournisseurs-apercu.html` | L’import des fournisseurs, qui se fait seulement dans l’espace de la société : SIREN et doublons de SIREN. | Nouveau |

### Ajouts aux écrans existants

| Repère | Page (nom du fichier) | Ce qu’elle montre | Nature |
|---|---|---|---|
| E4.1 | `E4.1-clients-exporter-importer-et-statut.html` | La liste des clients : le bouton « Exporter », « Importer des clients » dans le menu « ⋯ » de la page, et le statut d’un professionnel dans la puce de type (« Pro · Entité publique », « Pro · Non assujetti »). | Ajout |
| E4.1 | `E4.1-clients-societe-non-validee.html` | La liste des clients avant la validation de la société : le bandeau de la règle dit que les fiches se créent dès maintenant et que les ventes attendent la validation. | Ajout |
| E4.1 | `E4.1-a-faire-fiches-a-anonymiser.html` | La carte « Fiches à anonymiser » dans l’« À faire » de l’établissement, pour le propriétaire et le responsable : le nombre de fiches de particuliers inactives depuis 3 ans et le bouton « Voir » qui ouvre N4.6. | Ajout |
| E4.2 | `E4.2-creer-client-particulier.html` | Le formulaire d’un particulier : « Pays ou territoire » en liste, l’adresse de livraison et l’adresse de facturation quand elles diffèrent, le mode préféré parmi tous les modes acceptés, la bulle et la limite de 1 000 caractères des notes, « Ce que PILIQI contrôle » complété. | Ajout |
| E4.2 | `E4.2-creer-client-entite-publique.html` | Le formulaire d’un professionnel établi en France : « Statut » à choisir, SIRET exigé et « Code service » pour une entité publique, « Nom du contact », délai de 0 à 60 jours avec la case « Fin de mois ». | Ajout |
| E4.2 | `E4.2-creer-client-refus.html` | Les refus du formulaire : le SIREN de la société elle-même (qui ne nomme aucun établissement) et un délai de paiement de plus de 60 jours entre professionnels. | Ajout |
| E4.2 | `E4.2-creer-client-siren-inexistant.html` | Le refus d’un SIREN dont la clé de contrôle est fausse : « Ce SIREN n’existe pas : vérifiez ses 9 chiffres. ». | Ajout |
| E4.2 | `E4.2-creer-client-union-europeenne.html` | Un client établi dans l’Union : « Pays ou territoire » en liste, n° de TVA vérifié sur VIES à l’émission, sans SIREN. | Ajout |
| E4.2 | `E4.2-creer-client-saint-martin.html` | Dans un établissement de Saint-Martin : « N° d’identification TGCA » d’un professionnel. | Ajout |
| E4.3 | `E4.3-fiche-client-professionnel.html` | La fiche d’un professionnel : la phrase grise « Créée le … par … · modifiée le … par … », le statut et le code service dans « Identifiants », les adresses de livraison et de facturation et le contact dans « Coordonnées ». | Ajout |
| E4.3 | `E4.3-fiche-client-particulier-menu.html` | Le menu « ⋯ » de la fiche d’un particulier reçoit « Données personnelles », qui ouvre la fenêtre N4.5, pour le propriétaire et le responsable de l’établissement. | Ajout |
| E4.3 | `E4.3-fiche-client-archivee.html` | La fiche d’un client archivé, ouverte depuis un document : lecture seule, bandeau « Ce client est archivé : il n’est plus proposé. », « Restaurer » pour qui le peut. | Ajout |
| E4.3 | `E4.3-fiche-client-doublon-archive.html` | La fiche gardée après l’archivage d’un doublon : « Doublon archivé : <nom> » avec un lien vers la fiche archivée, dont les documents restent sous elle. | Ajout |
| E4.3 | `E4.3-fiche-client-anonymisee.html` | La fiche d’un particulier anonymisée : « Client anonymisé », nom, adresses, téléphone, e-mail et notes effacés ; ses documents restent. | Ajout |
| E4.3 | `E4.3-fiche-client-verifications-vies.html` | L’onglet « VIES » de la fiche d’un client de l’Union : les colonnes « État », « Demandeur » et « Document », les puces « Indisponible » et « Non communiqué », et le bouton « Vérifier sur VIES » ouvert à qui émet une facture. | Ajout |
| E4.4 | `E4.4-creation-rapide-d-un-client.html` | La fenêtre « Nouveau client » ouverte par « + » dans la vente : le statut et le SIRET d’une entité publique, « Pays ou territoire » en liste, la phrase sur la vérification VIES et l’adresse facultative avec sa bulle. | Ajout |
| E4.5 | `E4.5-services-exporter-importer-et-categories.html` | La liste des services : « Exporter », « Importer des services » dans le menu « ⋯ », et une puce de catégorie du lieu quand elle n’est pas « Règle générale » (« Électronique », « Prestation immatérielle »). | Ajout |
| E4.6 | `E4.6-nouveau-service-ou-taxe.html` | Le formulaire d’un service : la liste « Où ce service est-il taxé ? » à la place de l’interrupteur « Lieu fixé par la loi », les cases du service électronique et de la prestation immatérielle, le champ « Unité ». | Ajout |
| E4.6 | `E4.6-nouveau-service-prix-en-lecture-seule.html` | Le formulaire d’un service vu par un compte qui n’a pas « Accorder des remises et fixer le prix d’un service » : le prix de référence se lit sans se changer ; l’aide des frais accessoires dit les plusieurs taux. | Ajout |
| E4.7 | `E4.7-fournisseurs-colonne-siren-et-pays.html` | La liste des fournisseurs d’un établissement : la colonne « SIREN » (ou « Sans SIREN » pour un fournisseur établi hors de France), le pays ou territoire écrit en clair, « Exporter » et le menu « ⋯ » sans importer (l’import des fournisseurs se fait dans l’espace de la société). | Ajout |
| E4.8 | `E4.8-nouveau-fournisseur-siren-et-pays.html` | Le formulaire d’un fournisseur d’un établissement : le SIREN, exigé pour un fournisseur établi en France, le SIRET facultatif, « Pays ou territoire » en liste. | Ajout |
| E4.8 | `E4.8-nouveau-fournisseur-siret-deja-pris.html` | Le refus d’un SIRET déjà porté par un autre fournisseur de la société, vu d’un établissement : le message demande à la société de le restaurer et ne nomme rien d’autre. | Ajout |
| E4.8 | `E4.8-nouveau-fournisseur-siren-de-la-societe.html` | Le refus du SIREN de la société sur une fiche de fournisseur : le message ne nomme aucun établissement. | Ajout |
| E4.8 | `E4.8-fiche-fournisseur-de-l-etablissement.html` | La fiche d’un fournisseur vue dans un établissement : le SIREN dans l’identité, les seuls achats et avoirs fournisseur de cet établissement, aucune phrase « Créée dans … par … » : rien ne dit qu’un autre établissement achète chez lui. | Ajout |
| E4.10 | `E4.10-creer-facture-adresse-et-reference.html` | Sous le client, son adresse ; « Adresse de livraison » reprise de la fiche et modifiable ; « Votre référence (n° de commande) » ; l’échéance « fin de mois » de la fiche. | Ajout |
| E4.10 | `E4.10-creer-facture-adresse-manquante.html` | Un client sans adresse est refusé à l’émission : le message renvoie à sa fiche, le brouillon reste. | Ajout |
| E4.10 | `E4.10-creer-facture-entite-publique.html` | Pour une entité publique : « N° d’engagement… » et « Code service » repris de la fiche, l’avertissement sans blocage et le message qui dit de déposer le PDF sur Chorus Pro. | Ajout |
| E4.10 | `E4.10-creer-facture-vies-non-valide.html` | Une vente exonérée à un client de l’Union dont VIES refuse le n° : le message de la règle, sans exonération possible. | Ajout |
| E4.10 | `E4.10-creer-facture-vies-indisponible.html` | Quand VIES ne répond pas pour le pays du client : le message de la règle propose de réessayer ou d’émettre avec la TVA française. | Ajout |
| E4.11 | `E4.11-nouvelle-facture-d-achat-fournisseur.html` | Le choix du fournisseur d’un achat : le bouton « + » qui crée une fiche dans une fenêtre sans quitter l’achat, la recherche par nom, SIREN ou SIRET à la place d’une longue liste, aucun fournisseur archivé proposé. | Ajout |
| E4.11 | `E4.11-nouvelle-facture-d-achat-fournisseur-archive.html` | Un achat en brouillon chez un fournisseur que la société a archivé ne se valide plus avant sa restauration : l’alerte claire ne nomme personne. | Ajout |
| E4.12 | `E4.12-charges-fournisseur-de-la-societe.html` | Le champ « Fournisseur » d’une charge : les fiches de fournisseurs non archivés de la société, à part des noms déjà tapés dans les charges que le compte voit ; l’aide dit « Texte libre, ou un fournisseur de la société ». | Ajout |

### Corrections proposées

| Repère | Page (nom du fichier) | Ce qu’elle montre | Nature |
|---|---|---|---|
| F4.2 | `F4.2-fiche-fournisseur-sans-archiver.html` | Aujourd’hui : un responsable d’établissement archive et restaure un fournisseur depuis la fiche de son établissement. Proposé : ce bouton disparaît ; archiver et restaurer un fournisseur ne se font que dans la page « Fournisseurs » de l’espace de la société (N4.2), et la case « Fournisseurs : archiver et restaurer » n’existe plus. | Correction proposée |
| F4.3 | `F4.3-fournisseurs-sans-tuile-archives.html` | Aujourd’hui : la liste d’un établissement montre la tuile « Archivés » et son filtre. Proposé : la tuile et le filtre disparaissent, la tuile « Hors de France » reste seule à côté de « Fournisseurs » ; l’établissement ne voit jamais un fournisseur archivé. | Correction proposée |
| F4.4 | `F4.4-fournisseurs-hors-de-france-et-de-monaco.html` | Aujourd’hui : « Hors de France · Leurs factures n’ont pas de TVA française », faux pour un fournisseur de Monaco, qui facture la TVA française ; la page 056 dit « Tous en France ». Proposé : « Établis hors de France et de Monaco » compte les fournisseurs qui ne sont ni en France, outre-mer compris, ni à Monaco ; la page 056 dit « Aucun fournisseur hors de France et de Monaco ». | Correction proposée |
| F4.5 | `F4.5-fournisseur-allemand-donnees-coherentes.html` | Aujourd’hui : « Mobilteile Großhandel GmbH » a pour pays DE mais pour ville Vincennes, un SIRET français et un n° de TVA FR. Proposé : ville Munich, aucun SIRET (un fournisseur établi hors de France n’en a pas), n° de TVA DE812345674. | Correction proposée |
| F4.6 | `F4.6-fournisseurs-bouton-selon-l-autorisation.html` | Aujourd’hui : un observateur, qui n’a que « Fournisseurs : voir », reçoit le bouton « Nouveau fournisseur » (les pages 017 et 056). Proposé : le bouton n’est montré qu’avec « Fournisseurs : modifier » ; sans elle, la page ne propose aucune création. | Correction proposée |
| F4.7 | `F4.7-client-modifier-selon-l-autorisation.html` | Aujourd’hui : un vendeur n’a jamais « Modifier » sur la fiche d’un client, même avec « Clients : modifier » cochée, que le modèle du vendeur précoche. Proposé : le bouton « Modifier » (et le crayon de la liste) est montré à tout compte qui a « Clients : modifier », et à lui seul. | Correction proposée |
| F4.8 | `F4.8-services-bouton-selon-l-autorisation.html` | Aujourd’hui : créer et modifier un service est gardé par le droit des achats, sans rapport avec le catalogue de vente (les pages 016, 038, 055 et 071). Proposé : « Nouveau service » et le crayon n’apparaissent qu’avec « Services : modifier » ; le prix de référence se règle par « Remises et prix ». | Correction proposée |
| F4.11 | `F4.11-client-numero-xi-et-grece.html` | Aujourd’hui : un n° XI d’Irlande du Nord est vérifiable et utilisable pour toute nature, et un préfixe GR n’est pas refusé. Proposé : un n° XI ne vaut que pour des biens (« Un n° XI ne vaut que pour des biens : pour un service, ce client est établi au Royaume-Uni. ») et un préfixe GR est refusé : « Pour la Grèce, le n° de TVA commence par EL. ». | Correction proposée |
| F4.12 | `F4.12-charges-aide-du-fournisseur.html` | Aujourd’hui : « Texte libre, ou un fournisseur de vos établissements ou de vos charges ; aucune fiche de fournisseur n’est créée. », avec une liste de noms tirés de toutes les charges. Proposé : « Texte libre, ou un fournisseur de la société ; aucune fiche n’est créée. », la liste limitée aux fiches non archivées et aux charges que le compte voit. | Correction proposée |

## Choix par défaut pour les questions ouvertes

Chaque question est dessinée avec la réponse « a » de l’étude, sans que l’éditeur ait encore tranché. Si l’éditeur choisit une autre réponse, les écrans concernés sont à refaire. Chaque page concernée le dit dans sa bande d’annotation (« Q4.x, choix par défaut a : … »).

| Question | Choix dessiné (a) | Où il se voit |
|---|---|---|
| Q4.1 | Import par fichier CSV, avec un aperçu avant l’import, pour les clients, les services et les fournisseurs. | N4.7 ; boutons « Exporter » / « Importer » de E4.1 et E4.5 |
| Q4.2 | Pas de fusion : le doublon s’archive. Une ligne « Doublon archivé : <nom> » se voit sur la fiche archivée. N4.9 n’est donc pas dessiné. | E4.3 (doublon archivé) |
| Q4.3 | Une adresse de livraison, une adresse de facturation quand elle diffère, et un nom de contact sur la fiche. | E4.2, E4.3, E4.10 |
| Q4.4 | Rien ne se copie d’un établissement à l’autre : on recrée ou on importe. N4.8 n’est donc pas dessiné. | aucun écran |
| Q4.5 | Autorisation nouvelle « Clients : exporter la liste », jamais précochée ; le bouton « Exporter » en dépend. | E4.1 |
| Q4.6 | PILIQI propose dans l’« À faire » d’anonymiser une fiche de particulier inactive depuis 3 ans ; la société confirme. N4.5 et N4.6 sont donc dessinés. | N4.5, N4.6, E4.1 (« À faire »), E4.3 (fiche anonymisée) |
| Q4.7 | Quantité entière ; un champ « Unité » choisi sur le service (quart d’heure, heure…). | E4.6 |
| Q4.8 | Le cabinet reprend à la demande l’identité du dossier : bouton « Reprendre l’identité du dossier » de la fiche client d’un établissement de cabinet. Dessiné dans `E4.3-fiche-client-reprendre-l-identite` (réponse a appliquée, décision de l’éditeur du 13/12/2026). | E4.3 |

Autres choix de Claude, à confirmer : « Fournisseurs » prend place dans le menu de l’espace de la société, après « Les caisses » (la maquette actuelle n’a aucun menu ni page de fournisseurs côté société) ; le message de refus de Chorus Pro quand une entité publique n’a ni n° d’engagement ni code service est un simple avertissement, la règle disant seulement « avec un message ».

## Ce qui n’est pas dessiné, et pourquoi

- **N4.8** (copier vers un autre établissement) : Q4.4, choix a, rien ne se copie, donc aucun écran.
- **N4.9** (fusionner) : Q4.2, choix a, pas de fusion, donc aucun écran ; la ligne « Doublon archivé » est dessinée dans E4.3.
- **Q4.8** (« Reprendre l’identité du dossier ») : dessiné (voir « Remise et redessins du 13/12/2026 »).
- **F4.1** (mot « magasin ») : déjà corrigé dans la maquette actuelle, rien à proposer. **F4.9** (encadrés « Proposé » de la démonstration) : retirés de toutes les pages figées, aucune page ne leur est consacrée. **F4.10** (chiffres lus dans tous les documents) : sans effet visible sur l’image, aucune page.
- **E4.9** (recherche du client dans la caisse : SIREN et ville sous le nom, puce « Archivé ») : non dessiné ; la caisse est de la partie 6, et son état « recherche ouverte » n’est pas dans les écrans que j’ai figés. À dessiner avec la partie 6.
- **E4.1, E4.5** : les états « compte sans droit de création » et « lecture seule » ne sont pas dessinés ; seule la garde du bouton est dessinée, dans F4.6, F4.7 et F4.8. **N4.1** : l’état « page non ouverte à votre compte » n’est pas dessiné (la page n’apparaît simplement pas dans le menu).
- F4.11 : seule la partie du formulaire avec le préfixe GR refusé est dessinée ; la phrase du XI d’Irlande du Nord est dans la bande d’annotation, avec la même correction.

## Contrôles faits

- Chaque page, à 1 280 et à 390 px, clair et sombre : Inter chargée, aucun appel extérieur, aucun défilement de côté, aucune classe CSS sans règle, contraste du texte d’au moins 4,5 et des bordures d’au moins 3 dans les parties que je dessine, aucune étiquette « Ajout » ni « Correction proposée » qui recouvre un texte (par script, puis à l’œil sur les pages les plus chargées). Le script signale encore F4.5 à 390 px : l’étiquette y touche, sans le couvrir, le haut du nom du fournisseur.
- Tous les SIREN et SIRET des pages passent la clé de Luhn ; aucune page ne contient « magasin ».
- À 390 px, la page qui reste derrière une fenêtre très longue (E4.12, F4.12) est coupée à 3 600 px, pour que l’image reste sous la limite de taille du WebP (16 383 px) ; la fenêtre, elle, est entière.
- Les textes copiés d’une règle le sont mot pour mot ; les textes que je propose sont recensés plus bas.
- Défauts de contraste de la maquette actuelle laissés tels quels, car aucun écran existant n’est redessiné : le bouton d’avertissement « Archiver » (2,15) et le raccourci « N » du bouton principal (4,37).

## Textes proposés par Claude (nouveaux, à faire accepter)

Les textes ci-dessous ne sont pas écrits mot pour mot dans une règle ; ils sont de moi. Chacun est suivi du nombre de pages où il figure.

| Texte | Pages |
|---|---|
| Distrimobile France | N4.1-fournisseurs-de-la-societe et 10 autre(s) |
| Paris | N4.1-fournisseurs-de-la-societe et 7 autre(s) |
| La société | N4.1-fournisseurs-de-la-societe et 7 autre(s) |
| Accessoires Pro Distribution | N4.1-fournisseurs-de-la-societe et 6 autre(s) |
| Montreuil | N4.1-fournisseurs-de-la-societe et 7 autre(s) |
| Montreuil · Croix-de-Chavaux | N4.1-fournisseurs-de-la-societe et 11 autre(s) |
| Mobilteile Großhandel GmbH | N4.1-fournisseurs-de-la-societe et 6 autre(s) |
| Munich | N4.1-fournisseurs-de-la-societe et 6 autre(s) |
| Reconditionneur Atlantique | N4.1-fournisseurs-de-la-societe et 6 autre(s) |
| Lyon | N4.1-fournisseurs-de-la-societe et 8 autre(s) |
| Vincennes · Château | N4.1-fournisseurs-de-la-societe et 10 autre(s) |
| Télécom Pro | N4.1-fournisseurs-de-la-societe et 6 autre(s) |
| Paris 11e · Oberkampf | N4.1-fournisseurs-de-la-societe et 8 autre(s) |
| Caisse Pro Solutions | N4.1-fournisseurs-de-la-societe et 6 autre(s) |
| Imprimerie Rapide | N4.1-fournisseurs-de-la-societe et 6 autre(s) |
| Énergie Locale | N4.1-fournisseurs-de-la-societe-archives |
| Station du Canal | N4.1-fournisseurs-de-la-societe-archives |
| Vincennes | N4.1-fournisseurs-de-la-societe-archives et 1 autre(s) |
| Un fournisseur établi en France a son SIREN ; hors de France ou à Monaco, son n° de TVA ou un autre identifiant, sans SIREN. | N4.1-nouveau-fournisseur et 3 autre(s) |
| 9 chiffres. | N4.1-nouveau-fournisseur et 3 autre(s) |
| 14 chiffres, qui commencent par le SIREN. | N4.1-nouveau-fournisseur et 3 autre(s) |
| Pour un fournisseur français : « FR » puis 11 chiffres. | N4.1-nouveau-fournisseur et 3 autre(s) |
| La fiche sert à toute la société : chaque établissement la propose à ses achats. | N4.1-nouveau-fournisseur et 3 autre(s) |
| 009 307 554 | N4.2-archiver-un-fournisseur et 3 autre(s) |
| 009 307 554 87459 | N4.2-archiver-un-fournisseur et 3 autre(s) |
| FR60009307554 | N4.2-archiver-un-fournisseur et 3 autre(s) |
| 12 rue de la Réunion, 75020 Paris | N4.2-archiver-un-fournisseur et 3 autre(s) |
| France métropolitaine | N4.2-archiver-un-fournisseur et 3 autre(s) |
| 01 55 00 12 34 | N4.2-archiver-un-fournisseur et 3 autre(s) |
| factures@distrimobilefr.example | N4.2-archiver-un-fournisseur et 3 autre(s) |
| Créée le 12/03/2027 dans La société par N. Lebrun · modifiée le 04/11/2027 dans Vincennes · Château par T. Girard. | N4.2-archiver-un-fournisseur et 2 autre(s) |
| Ce fournisseur n’est plus proposé dans vos établissements. | N4.2-fiche-fournisseur-de-la-societe-archive |
| Il ne sera plus proposé dans vos établissements. Un achat en brouillon chez lui ne pourra plus se valider. | N4.2-archiver-un-fournisseur |
| Rien n’est supprimé : les factures d’achat déjà validées restent, et la fiche se restaure à tout moment dans la page « Fournisseurs ». | N4.2-archiver-un-fournisseur |
| Modifiée le 04/11/2027 dans Montreuil · Croix-de-Chavaux par H. Perrin. | N4.2-fiche-fournisseur-administrateur |
| Belgique | N4.3-vies-avant et 5 autre(s) |
| Une vérification sert de preuve pour une facture émise le même jour. Elle interroge le service VIES de la Commission européenne avec le n° de TVA de votre société. | N4.3-vies-avant |
| Vérifier | N4.3-vies-avant |
| fiche du client | N4.3-vies-avant et 5 autre(s) |
| Valide | N4.3-vies-nom-different et 2 autre(s) |
| Vérifié le 03/12/2027 à 09:14, heure de Paris. | N4.3-vies-nom-different et 3 autre(s) |
| WAPIAAAAZ3nK8vQe | N4.3-vies-nom-different et 1 autre(s) |
| N° de consultation | N4.3-vies-indisponible et 4 autre(s) |
| Votre n° de TVA envoyé | N4.3-vies-nom-different et 3 autre(s) |
| Nom renvoyé | N4.3-vies-nom-different et 3 autre(s) |
| ATELIER MOBILE BRUXELLES SRL | N4.3-vies-sans-numero-de-consultation et 1 autre(s) |
| Adresse renvoyée | N4.3-vies-nom-different et 3 autre(s) |
| RUE HAUTE 120, 1000 BRUXELLES | N4.3-vies-nom-different et 2 autre(s) |
| Vérifier de nouveau | N4.3-vies-indisponible et 4 autre(s) |
| Une vérification sert de preuve pour une facture émise le même jour. | N4.3-vies-indisponible et 4 autre(s) |
| Non valide | N4.3-vies-non-valide |
| — | N4.3-vies-non-valide et 1 autre(s) |
| WAPIAAAAZ3nK9rTd | N4.3-vies-non-valide |
| Non communiqué par ce pays | N4.3-vies-non-valide |
| Non communiquée par ce pays | N4.3-vies-non-valide |
| VIES indisponible | N4.3-vies-indisponible |
| Tentative du 03/12/2027 à 09:14, heure de Paris. | N4.3-vies-indisponible |
| Réponse | N4.3-vies-indisponible |
| Aucune : le service ne répond pas pour la Belgique | N4.3-vies-indisponible |
| Sans n° de consultation | N4.3-vies-sans-numero-de-consultation |
| Aucun : votre société n’a pas de n° de TVA | N4.3-vies-sans-numero-de-consultation |
| Sans n° de consultation : votre société n’a pas de n° de TVA à donner comme demandeur. La réponse « valide » garde sa valeur de preuve. | N4.3-vies-sans-numero-de-consultation |
| ATELIER TELECOM BRABANT SPRL | N4.3-vies-nom-different |
| Le nom renvoyé est très différent de celui de la fiche (« Atelier Mobile Bruxelles SRL »). Vérifiez le client avant d’émettre : cet avertissement ne bloque rien. | N4.3-vies-nom-different |
| Il prouve que ce client est un assujetti de Saint-Martin. | N4.4-tgca-annuler-un-engagement et 2 autre(s) |
| Noté par H. Perrin le 14/09/2027 | N4.4-tgca-annuler-un-engagement et 1 autre(s) |
| Sans n° TGCA, une ligne « stock » ne se vend pas à ce client : ajoutez son n° puis notez son engagement. | N4.4-tgca-sans-numero |
| Aucun engagement noté. | N4.4-tgca-sans-numero |
| Noté par H. Perrin le 02/03/2027 | N4.4-tgca-annuler-un-engagement |
| Annulé : Noté par erreur : le client n’achète pas ces biens pour son stock. | N4.4-tgca-annuler-un-engagement |
| Fiche | N4.5-anonymiser-la-fiche et 1 autre(s) |
| Camille Roux · adresse, téléphone, e-mail | N4.5-anonymiser-la-fiche et 1 autre(s) |
| Documents émis | N4.5-anonymiser-la-fiche et 1 autre(s) |
| 6 (4 factures, 2 tickets) | N4.5-anonymiser-la-fiche et 1 autre(s) |
| Dernière activité | N4.5-anonymiser-la-fiche et 1 autre(s) |
| 19/11/2027 | N4.5-anonymiser-la-fiche et 1 autre(s) |
| Les documents émis se gardent dix ans, avec son nom et son adresse. | N4.5-anonymiser-la-fiche et 1 autre(s) |
| Anonymiser la fiche | N4.5-anonymiser-la-fiche et 1 autre(s) |
| L’anonymisation ne touche que la fiche : les documents déjà émis ne changent jamais. | N4.5-anonymiser-la-fiche et 1 autre(s) |
| Le nom, les adresses, le téléphone, l’e-mail et les notes s’effacent ; la fiche devient « Client anonymisé » et garde ses documents. Cela ne se défait pas. | N4.5-anonymiser-la-fiche et 1 autre(s) |
| Camille Roux · fiche du client | N4.5-anonymiser-la-fiche et 1 autre(s) |
| Anonymiser la fiche de Camille Roux ? Ce geste ne se défait pas. | N4.5-anonymiser-la-fiche |
| <p class="phrase-grise">Ces fiches de particuliers sont restées sans document, paiement ni modification depuis 3 ans. Cochez celles à anonymiser : leurs documents restent.</p> | N4.6-fiches-a-anonymiser |
| Ces fiches de particuliers sont restées sans document, paiement ni modification depuis 3 ans. Cochez celles à anonymiser : leurs documents restent. | N4.6-fiches-a-anonymiser |
| Tout cocher | N4.6-fiches-a-anonymiser |
| 3 fiches cochées sur 4 | N4.6-fiches-a-anonymiser |
| Inès Marchand | N4.6-fiches-a-anonymiser |
| Dernière activité 14/02/2024 | N4.6-fiches-a-anonymiser |
| 3 documents | N4.6-fiches-a-anonymiser |
| Rémi Dupuy | N4.6-fiches-a-anonymiser |
| Dernière activité 03/05/2024 | N4.6-fiches-a-anonymiser |
| 1 document | N4.6-fiches-a-anonymiser |
| Sonia Lefort | N4.6-fiches-a-anonymiser |
| Dernière activité 21/09/2024 | N4.6-fiches-a-anonymiser |
| 2 documents | N4.6-fiches-a-anonymiser |
| Bastien Roche | N4.6-fiches-a-anonymiser |
| Dernière activité 30/11/2024 | N4.6-fiches-a-anonymiser |
| Aucun document | N4.6-fiches-a-anonymiser |
| 4 fiches | N4.6-fiches-a-anonymiser |
| Aucune fiche à anonymiser : aucune fiche de particulier n’est restée sans document, paiement ni modification depuis 3 ans. | N4.6-fiches-a-anonymiser-vide |
| Fichier | N4.7-importer-des-clients-apercu et 5 autre(s) |
| Aperçu | N4.7-importer-des-clients-apercu et 5 autre(s) |
| Résultat | N4.7-importer-des-clients-apercu et 5 autre(s) |
| Télécharger le modèle | N4.7-importer-des-clients-fichier et 1 autre(s) |
| Un fichier CSV avec les colonnes et un exemple de ligne. | N4.7-importer-des-clients-fichier et 1 autre(s) |
| Déposez votre fichier ici | N4.7-importer-des-clients-fichier et 1 autre(s) |
| ou choisissez-le sur votre appareil · CSV, 1 000 lignes au plus | N4.7-importer-des-clients-fichier et 1 autre(s) |
| Ce fichier n’est pas au format du modèle : il manque la colonne « Nom ». Téléchargez le modèle et recopiez-y vos lignes. | N4.7-importer-des-clients-fichier-refuse |
| lignes lues | N4.7-importer-des-clients-apercu et 2 autre(s) |
| prêtes | N4.7-importer-des-clients-apercu et 2 autre(s) |
| à vérifier | N4.7-importer-des-clients-apercu et 2 autre(s) |
| refusées | N4.7-importer-des-clients-apercu et 2 autre(s) |
| 1 | N4.7-importer-des-clients-apercu et 2 autre(s) |
| Hélène Marchetti | N4.7-importer-des-clients-apercu |
| Particulier | N4.7-importer-des-clients-apercu |
| 2 | N4.7-importer-des-clients-apercu et 2 autre(s) |
| Julien Perrot | N4.7-importer-des-clients-apercu |
| 3 | N4.7-importer-des-clients-apercu et 2 autre(s) |
| Atelier du Quai SAS | N4.7-importer-des-clients-apercu |
| Professionnel | N4.7-importer-des-clients-apercu |
| Doublon possible : « Ateliers du Quai » a le même SIREN | N4.7-importer-des-clients-apercu |
| 4 | N4.7-importer-des-clients-apercu et 2 autre(s) |
| Garage des Lilas | N4.7-importer-des-clients-apercu |
| Les Lilas | N4.7-importer-des-clients-apercu |
| SIREN de 8 chiffres | N4.7-importer-des-clients-apercu et 1 autre(s) |
| 5 | N4.7-importer-des-clients-apercu |
| Lucas Berthier | N4.7-importer-des-clients-apercu |
| Atlantis | N4.7-importer-des-clients-apercu |
| Pays inconnu | N4.7-importer-des-clients-apercu |
| 6 | N4.7-importer-des-clients-apercu |
| Marion Colas | N4.7-importer-des-clients-apercu |
| Les lignes refusées sont écartées avec leur raison, les lignes à vérifier restent à cocher : rien n’est créé avant « Importer ». | N4.7-importer-des-clients-apercu et 2 autre(s) |
| Import terminé : 3 fiches créées, 1 ligne à vérifier ignorée, 2 lignes refusées. | N4.7-importer-des-clients-resultat |
| Créées | N4.7-importer-des-clients-resultat |
| 3 fiches | N4.7-importer-des-clients-resultat |
| Ignorées | N4.7-importer-des-clients-resultat |
| 1 doublon possible, laissé de côté | N4.7-importer-des-clients-resultat |
| Refusées | N4.7-importer-des-clients-resultat |
| 2 lignes, avec leur raison dans le rapport | N4.7-importer-des-clients-resultat |
| Remplacement de batterie | N4.7-importer-des-services-apercu |
| Réparation | N4.7-importer-des-services-apercu |
| 49,00 € | N4.7-importer-des-services-apercu |
| Diagnostic à domicile | N4.7-importer-des-services-apercu |
| Déplacement | N4.7-importer-des-services-apercu |
| 35,00 € | N4.7-importer-des-services-apercu |
| Remplacement d’écran | N4.7-importer-des-services-apercu |
| 89,00 € | N4.7-importer-des-services-apercu |
| Doublon possible : ce nom existe déjà | N4.7-importer-des-services-apercu |
| Mise à jour du logiciel | N4.7-importer-des-services-apercu |
| 12,5 | N4.7-importer-des-services-apercu |
| Prix : deux décimales au plus, avec une virgule | N4.7-importer-des-services-apercu |
| Papeterie du Marais SARL | N4.7-importer-des-fournisseurs-apercu |
| France | N4.7-importer-des-fournisseurs-apercu |
| 001116979 | N4.7-importer-des-fournisseurs-apercu |
| Ateliers du Quai SAS | N4.7-importer-des-fournisseurs-apercu |
| 002717387 | N4.7-importer-des-fournisseurs-apercu |
| Distrimobile France Sud | N4.7-importer-des-fournisseurs-apercu |
| 009307554 | N4.7-importer-des-fournisseurs-apercu |
| Doublon possible : « Distrimobile France » a le même SIREN | N4.7-importer-des-fournisseurs-apercu |
| Garage du Parc SARL | N4.7-importer-des-fournisseurs-apercu |
| 12345678 | N4.7-importer-des-fournisseurs-apercu |
| Créée le 13/01/2027 par H. Perrin · modifiée le 02/11/2027 par H. Perrin. | E4.3-fiche-client-doublon-archive et 1 autre(s) |
| Ce client est archivé : il n’est plus proposé. | E4.3-fiche-client-archivee |
| Doublon archivé :  | E4.3-fiche-client-doublon-archive |
| Anonymisée le 03/12/2027 par H. Perrin : nom, adresses, téléphone, e-mail et notes effacés. | E4.3-fiche-client-anonymisee |
| Exigé pour une entité publique. | E4.4-creation-rapide-d-un-client |
| Exigée pour émettre une facture. | E4.4-creation-rapide-d-un-client |
| Le n° de TVA sera vérifié sur VIES à l’émission. | E4.4-creation-rapide-d-un-client |
| Création rapide depuis la vente | E4.4-creation-rapide-d-un-client |
| 34 rue du Commerce, 93100 Montreuil · SIREN 003 046 893 | E4.10-creer-facture-adresse-et-reference et 2 autre(s) |
| 12 place de la Mairie, 94000 Val-des-Roches · SIRET 001 116 979 06894 | E4.10-creer-facture-entite-publique |
| Cette facture va à une entité publique : elle ne part pas par la plateforme. Déposez son PDF sur Chorus Pro. | E4.10-creer-facture-entite-publique |
| SIREN 007 731 730 · Lyon · recherche par nom, SIREN ou SIRET | E4.11-nouvelle-facture-d-achat-fournisseur et 1 autre(s) |

## Remise et redessins du 13/12/2026

Décisions de l’éditeur du 13/12/2026 appliquées à ce dossier.

- **Q4.8, recommandation appliquée (a)** : nouvelle page `E4.3-fiche-client-reprendre-l-identite` : sur la fiche d’un client lié de l’établissement du cabinet, le bouton « Reprendre l’identité du dossier » ouvre une fenêtre qui montre ce qui change (dénomination, SIREN, adresse, lus au moment du geste) avant de recopier ; les documents déjà émis ne changent pas. Règle : `cabinets.md`.
- **E4.10 (entité publique)** : le message ne promet plus l’envoi vers Chorus Pro ; il dit « Cette facture va à une entité publique. Tant que SUPER PDP n’a pas confirmé l’envoi vers Chorus Pro, elle reste hors plateforme : déposez son PDF sur Chorus Pro. » (Q9.2, décision de Claude du 13/12/2026, `facture-electronique.md`). Seule `E4.10-creer-facture-entite-publique` est refaite.
- **Avant et après** : chaque écran de la page de revue qui touche un écran existant montre « Tel qu’il est » à côté de « Ce que je vais faire » ; chaque ligne « Changé » ou « Refait » cite sa règle, et une différence sans règle est remise comme dans la maquette (« Remis comme dans la maquette »).
- Les lignes « Vocabulaire » (« Magasin » devient « Établissement ») gardent leur règle, `societe-et-etablissements.md`.

## Reprise des règles

Les textes écrits mot pour mot dans les règles :

| Règle | Texte | Page |
|---|---|---|
| catalogue.md | Vos fournisseurs naissent avec vos achats. Créez le premier ici ou en saisissant une facture d’achat. | N4.1-fournisseurs-de-la-societe-vide |
| catalogue.md | Vos établissements ne revendent pas d’articles : vous n’avez pas de fiche de fournisseur. | N4.1-fournisseurs-de-la-societe-sans-revente |
| territoires-et-ventes-hors-de-france | VIES dit que ce n° de TVA n’est pas valide aujourd’hui : la vente ne peut pas être exonérée. Vérifiez le n° avec votre client, ou émettez avec la TVA française. | N4.3-vies-non-valide |
| territoires-et-ventes-hors-de-france | VIES ne répond pas pour ce pays. Réessayez dans quelques minutes, ou émettez avec la TVA française. | N4.3-vies-indisponible |
| catalogue.md | Une ligne « stock » sans TGCA ne se vend qu’à un client qui a les deux. | N4.4-tgca-et-engagement-stock |
| catalogue.md | Vos fiches se créent dès maintenant ; vos ventes attendent la validation de la société. | E4.1-clients-societe-non-validee |
| catalogue.md | Notez ce qui sert à la vente. N’écrivez ni santé, ni opinion, ni jugement sur la personne. | E4.2-creer-client-particulier |
| documents-de-vente.md | Ajoutez l’adresse du client sur sa fiche : une facture la porte toujours. | E4.10-creer-facture-adresse-manquante |
| documents-de-vente.md | L’acheteur public vous a-t-il donné un n° d’engagement ou un code service ? Sa plateforme peut refuser une facture qui ne les porte pas. | E4.10-creer-facture-entite-publique |
| catalogue.md | Ce fournisseur n’est plus proposé : demandez à la société de le restaurer avant de valider cet achat. | E4.11-nouvelle-facture-d-achat-fournisseur-archive |


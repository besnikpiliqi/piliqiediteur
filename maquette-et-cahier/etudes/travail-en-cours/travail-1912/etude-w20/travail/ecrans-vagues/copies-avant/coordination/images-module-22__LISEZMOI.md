# Partie 22 · API publique v1 et webhooks

Images (pas de code) des écrans de la partie 22 de la maquette de PILIQI : la page « API et webhooks » de la société et d'un établissement, la création et la révocation d'un jeton, la fiche d'un jeton, l'ajout d'une adresse de webhook et son secret, la fiche d'une adresse, la documentation publique de l'API, la console de la démonstration publique, les quatre e-mails, les ajouts aux écrans existants, la page de l'espace du cabinet, et les compléments et corrections laissés par la partie 21. Ouvrir `index.html` : 86 pages, chacune en clair et en sombre, à 1 280 px et à 390 px (344 images WebP sans perte, facteur 2, aucune de plus de 16 383 px de haut), plus 62 images « Tel qu'il est » (clair seulement, 1 280 et 390 px). Chaque page existe aussi en HTML autonome (`<nom>.html`), sans script ni appel extérieur. Rien n'est commité ni poussé ; seuls ce dossier et `dessin-p22/` ont été écrits ; les pages des parties précédentes sont lues, jamais modifiées.

## Q22.1, en attente de l'éditeur

Q22.1, en attente de l'éditeur : cet écran n'existera que s'il accepte l'API.

Toute la partie 22 se dessine avec l'option a de Q22.1 (une v1 sans OAuth 2.0), dans la maquette seulement. Cette phrase est la première ligne de la bande de chaque page E22, F22, R22, N22 et EM22 ; elle n'est pas répétée sur les pages F21b et C21b, qui corrigent ou complètent la partie 21 et ne dépendent pas de l'API. Aucun code de l'API ne s'écrit avant l'accord écrit de l'éditeur (`outillage.md`, l. 28).

Les règles installées dans `.claude/rules/` (commit 32bc84a4) priment sur l'étude `partie-22.md` ; chaque ligne « Ajout », « Changé » ou « Retiré » de la bande dit sa règle (fichier et ligne, lus dans le texte installé au moment de la fabrication) ou son défaut. Les numéros de ligne ont été remis à jour sur les règles du commit 891848cd (parties 22 et 23 installées), chaque ligne retrouvée par son texte exact.

## Les groupes

| Groupe | Pages |
|---|---|
| Ajouts aux écrans existants (E22.1 à E22.9), liseré « Ajout » | 13 |
| Corrections proposées (F22.1, F22.2, F21b.1 à F21b.4), cadre « Correction proposée » | 13 |
| Écrans modernisés (R22.1), marque « Modernisé » | 2 |
| Écrans nouveaux (N22.1 à N22.10, e-mails EM22.1 à EM22.4), marque « Nouvel écran » | 54 |
| Compléments de la partie 21 (C21b.1 à C21b.4) | 4 |

Aucune page « Question ouverte » : Q22.2 à Q22.7 appliquent la recommandation (a) partout, et la bande le dit « Q22.n, recommandation appliquée (a) · ».

## Notes qui valent pour toutes les pages (dites ici une seule fois)

- D1 à D6 : décisions de droit de l'étude, à numéroter dans `cahier/4` (renvoi : R360 à R367). D1 : un jeton agit au nom du compte qui le crée, dans une seule portée, avec les cases qu'il coche parmi les droits de ce compte, 30, 90, 180 ou 365 jours, montré une seule fois, PILIQI n'en gardant que l'uuid public et l'empreinte du secret. D2 : aucune écriture de caisse par l'API (ni ticket, ni espèces, ni clôture) ; un site de vente en ligne crée, émet, envoie des factures et note des paiements hors espèces ; PILIQI ne garantit rien de l'outil. D3 : une facture ou un achat de l'API suit les règles de l'écran ; l'API ne remplace jamais la plateforme agréée ; origine « Saisie par l'API ». D4 : l'API ne rend que les champs de l'écran, un webhook ne porte que des uuid, le journal des appels est gardé un an, les envois trente jours. D5 : une adresse de webhook en https, aucune adresse interne, aucune redirection, signature HMAC-SHA256, double signature 24 heures au changement du secret. D6 : la société répond de l'outil qu'elle branche ; une version se retire après douze mois de préavis.
- Q22.2 à Q22.7, option a appliquée : Q22.2 le propriétaire et l'administrateur dans sa portée créent un jeton ou une adresse, jamais depuis un poste reconnu, jamais un responsable. Q22.3 le créateur lit les appels de ses jetons et les envois de ses adresses, le propriétaire ceux de tous, rien dans le journal d'audit. Q22.4 une société suspendue : jetons « Suspendus avec la société », adresses en pause, tout reprend à la levée. Q22.5 ni le cabinet lié ni l'expert-comptable déclaré n'ont de jeton sur la société cliente ; un cabinet n'a de jetons que pour sa propre société. Q22.6 la description OpenAPI publique au site public et l'essai dans la démonstration publique, sur ses données fictives fixes. Q22.7 douze événements et l'essai.
- Méthode : chaque page part d'une page déjà publiée (« hôte ») ou d'un écran figé de la maquette vivante, lu puis complété ; la bande d'annotation d'origine est remplacée par la nôtre ; les liserés « Ajout » ou « Correction proposée » des parties précédentes sont neutralisés, pour que seul ce que la partie 22 ajoute ou corrige soit encadré. L'hôte, sans aucun changement, est l'image « Tel qu'il est » (`depart-<page>-clair-<1280|390>.webp`, avec `depart-<page>.html`). Les pages « Nouvel écran » qui n'ont pas d'écran existant derrière elles n'ont pas de « Tel qu'il est ».
- Un jeton a la forme `pq1_<uuid>_<secret>` ; tous les jetons, secrets et adresses des images sont visiblement faux (« EXEMPLE_FICTIF_NE_PAS_UTILISER_… ») et les adresses sont sur le domaine `.example`.
- Données fictives, ancrées au vendredi 03/12/2027 : SAS Mobile Express (SIREN 005 569 900 ; S. Haddad propriétaire, L. Fontaine administrateur de tous les établissements, H. Perrin responsable de Montreuil, C. Lemoine administrateur d'une sélection, état illustratif), Paris 11e · Oberkampf, Montreuil · Croix-de-Chavaux, Vincennes · Château ; cabinet Exemple (SIREN 009 900 119, Claire D.) ; jetons « Boutique en ligne », « Export comptable », « Tableau de stock » (expire dans 14 jours), « Ancien site » (révoqué), « Test d'import » (expiré) ; adresses boutique.example (active), compta.example (en échec depuis le 02/12/2027 à 22:14), stock.example (désactivée le 27/11/2027 à 17:18 après sept essais).
- Aucun écran d'un établissement ne nomme un autre établissement ni une autre société ; une ligne ne se désigne que par son uuid ; un jeton introuvable ou d'une autre portée répond « Page introuvable. ».
- Contrôles faits sur chaque page, aux 4 variantes : aucun appel extérieur, aucun script, Inter chargée, pas de défilement latéral de la page à 390 px, aucune image de plus de 16 383 px de haut, aucun mot « magasin ». Alertes restantes, toutes héritées des pages hôtes et de la maquette vivante (contrastes des pastilles et boutons déjà publiés à 3,58 et 3,77, en-têtes de tableau cachés à 390 px, étiquettes « SMALL », « B » et `db-pill` signalées « texte coupé » dans l'en-tête d'un établissement, `lpfl-b` du livre de police à 390 px) ; le contraste des éléments propres à la partie 22 est vérifié.
- Isolation : chaque geste qui écrit porte son jeton de demande, relit sa fiche dans sa portée avant d'écrire et s'inscrit au journal d'audit ; les gestes qui ne changent que l'affichage (onglets, filtres, « Copier », contrôle en direct de l'adresse, cases) n'appellent pas le serveur.

## Défauts trouvés (corrections proposées)

- F22.1 : l'origine « Récupérée automatiquement (API) » (liste des achats) et « Récupérée par API » (fiche) désigne en fait une facture reçue par la plateforme agréée. L'écran touché est E9.6 « Factures d'achat » de la partie 9, dessiné par Claude, et l'écran vivant de la maquette unique (`app-etab2.js` l. 304 et 346, `app-listes.js` l. 428). Les trois pages montrent « Reçue par la plateforme agréée ».
- F22.2 : les phrases de « Votre profil » (P1) et de « Télécharger mes données » (P16) disent ce que contient le fichier ; elles s'allongent des jetons de l'API et des adresses de webhook (jamais le jeton, le secret, l'empreinte ni le journal des appels).
- F21b.1 : la bande de `images-module-18/N18.4-societe-compte-paie-en-lecture-seule` ; l'écran est exact, seule la ligne « Ajout » était trop large (seul un administrateur de tous les établissements qui a « Paie » lit « Mon cabinet »). Page de bande seule.
- F21b.2 : cinq pages F15.7 (088, 089, 090, 098 administrateur, 098 échanges en lecture seule) : bande précisée pour l'administrateur d'une sélection qui a « Paie ». Pages de bande seule.
- F21b.3 et F21b.4 : les textes vivants « Le cabinet rapproche chaque mois le livre du registre des objets et des achats comptabilisés. » (`app-livre.js`, l. 124) et « Le cabinet contrôle ces registres chaque mois. » (`app-fin3.js`, l. 583) contredisent `cabinets.md` : le cabinet ne voit ni le livre ni le registre, il lit chaque rachat sous « Factures d'achat ». À 390 px les deux pages feraient plus de 16 383 px : leur plus long tableau est abrégé à sept lignes, dans l'image corrigée comme dans « Tel qu'il est ». Les versions du livre dans l'espace du cabinet (198, 202, 206) sont retirées par la décision R14.3 et ne sont pas redessinées.

## Ce qui n'est pas dessiné, et pourquoi

- Le profil d'un responsable (P9) : il ne change pas, la carte « Vos jetons de l'API » n'existe pas pour lui.
- Le filtre « Origine : Écran / API / PILIQI » du journal d'audit que propose l'étude : aucune règle installée ne le demande et le journal vivant a déjà un filtre « Origine » ; laissé à l'éditeur.
- Un jeton « Saisie des achats » : n'est pas dans la liste des jetons de N22.1.
- Le menu de C. Lemoine : seules les entrées que les règles nomment sont dessinées (Tableau de bord, Établissements, Fournisseurs, Charges, Rémunérations) ; « Comptes », « Vérification », « Identité », « Les caisses » et « Télécharger les documents » ne sont pas nommées par les règles pour lui : à trancher par l'éditeur.
- Aucun écran de la société cliente pour un jeton du cabinet lié ou de l'expert-comptable déclaré (Q22.5 a).
- Aucune route d'écriture de caisse, aucun écran d'OAuth 2.0 (partie 23).

## Textes écrits par Claude, à relire

Les textes vides (états sans jeton, sans adresse, sans appel) ; « Ce nom est déjà celui d'un jeton actif de cette portée. » ; « Choisissez au moins une case. » ; la question « Le jeton ne s'affichera plus. Fermer quand même ? » ; « Cette adresse mène à un réseau interne : PILIQI ne peut pas y envoyer. » ; les textes des fenêtres de révocation ; « Cette adresse répond 410 … » ; la note « Un jeton ne se crée pas depuis un poste reconnu. » et sa place ; le bandeau et le pseudo-code de la console et de la documentation ; les corps des quatre e-mails ; les lignes de journal de E22.6 ; les motifs « Pourquoi » de C21b.3 ; les dates d'attestation de C21b.4 (15/11/2037, 15/11/2030, 15/11/2028, 15/11/2032, 03/12/2037) ; les phrases corrigées de F21b.3 et F21b.4 ; la place de la carte « À faire » d'un établissement (E22.9).

## Ce qui change, page par page

Les lignes ci-dessous sont celles de la bande d’annotation de chaque page.

### C21b.1 (1 page)

- `C21b.1-tableau-de-bord-d-un-etablissement-demandes-et-fiches-a-anonymiser`
  - Ajout : Complément de la partie 21 (C21b.1) : le tableau de bord de Montreuil · Croix-de-Chavaux vu par H. Perrin, responsable : les demandes nées d’une fiche client de son établissement et les fiches à anonymiser s’y rappellent.
  - Ajout : cartes « Demande sur des données personnelles » et « Fiche client à anonymiser », pour les demandes nées d’une fiche de l’établissement du responsable seulement (tableau-de-bord.md l. 57 ; isolation-et-lectures.md l. 66).
  - Ajout : aucune carte de jeton : un responsable ne crée jamais un jeton (comptes-et-equipe.md l. 53).

### F21b.1 (1 page)

- `F21b.1-N18.4-societe-compte-paie-en-lecture-seule-bande`
  - Changé : la ligne « un compte de la société qui a l’autorisation « Paie » lit l’échange « Paie » sans y écrire » devient « un administrateur de tous les établissements qui a l’autorisation « Paie » lit l’échange « Paie » de « Mon cabinet » sans y écrire » : « Mon cabinet » ne s’ouvre qu’au propriétaire et à cet administrateur (comptes-et-equipe.md l. 65 ; comptes-et-equipe.md l. 69).
  - Ajout : le cas de l’administrateur d’une sélection d’établissements qui a l’autorisation « Paie » : il n’ouvre ni « Mon cabinet » ni « Mon expert-comptable » ; la seule page des finances qu’il ouvre est « Rémunérations », pour ses établissements employeurs (comptes-et-equipe.md l. 65 ; comptes-et-equipe.md l. 66 ; comptes-et-equipe.md l. 72).

### C21b.2 (1 page)

- `C21b.2-menu-de-l-administrateur-d-une-selection`
  - Ajout : ouvert : « Tableau de bord » ; « Établissements », pour modifier le nom de ceux de sa portée (comptes-et-equipe.md l. 45) ; « Fournisseurs », avec « Gérer les fournisseurs de la société » ; « Charges », avec « Charges : ajouter » ; « Rémunérations », avec « Paie », pour ses seuls établissements employeurs (comptes-et-equipe.md l. 66 ; comptes-et-equipe.md l. 72).
  - Retiré : fermé : « Cabinet comptable » (« Mon cabinet » et « Mon expert-comptable »), « TVA » et les finances, « Paramètres fiscaux » : règle comptes-et-equipe.md l. 65 ; fermés aussi « Journal d’audit », réservé au propriétaire (comptes-et-equipe.md l. 91), et « Données personnelles » et « API et webhooks » de la société, réservés au propriétaire et à l’administrateur de tous les établissements (donnees-personnelles.md l. 20 ; api-et-webhooks.md l. 22).

### F21b.2 (5 pages)

- `F21b.2-F15.7-088-administrateur-bande`
  - Changé : la bande dit « administrateur de tous les établissements » : c’est exact pour ce compte ; elle précise que ce cas ne vaut pas pour l’administrateur d’une sélection d’établissements (comptes-et-equipe.md l. 65 ; comptes-et-equipe.md l. 69).
  - Ajout : le cas de l’administrateur d’une sélection d’établissements qui a l’autorisation « Paie » : il n’ouvre ni « Mon cabinet » ni « Mon expert-comptable » ; la seule page des finances qu’il ouvre est « Rémunérations », pour ses établissements employeurs (comptes-et-equipe.md l. 65 ; comptes-et-equipe.md l. 66 ; comptes-et-equipe.md l. 72).
- `F21b.2-F15.7-089-administrateur-bande`
  - Changé : la bande dit « administrateur de tous les établissements » : c’est exact pour ce compte ; elle précise que ce cas ne vaut pas pour l’administrateur d’une sélection d’établissements (comptes-et-equipe.md l. 65 ; comptes-et-equipe.md l. 69).
  - Ajout : le cas de l’administrateur d’une sélection d’établissements qui a l’autorisation « Paie » : il n’ouvre ni « Mon cabinet » ni « Mon expert-comptable » ; la seule page des finances qu’il ouvre est « Rémunérations », pour ses établissements employeurs (comptes-et-equipe.md l. 65 ; comptes-et-equipe.md l. 66 ; comptes-et-equipe.md l. 72).
- `F21b.2-F15.7-090-administrateur-bande`
  - Changé : la bande dit « administrateur de tous les établissements » : c’est exact pour ce compte ; elle précise que ce cas ne vaut pas pour l’administrateur d’une sélection d’établissements (comptes-et-equipe.md l. 65 ; comptes-et-equipe.md l. 69).
  - Ajout : le cas de l’administrateur d’une sélection d’établissements qui a l’autorisation « Paie » : il n’ouvre ni « Mon cabinet » ni « Mon expert-comptable » ; la seule page des finances qu’il ouvre est « Rémunérations », pour ses établissements employeurs (comptes-et-equipe.md l. 65 ; comptes-et-equipe.md l. 66 ; comptes-et-equipe.md l. 72).
- `F21b.2-F15.7-098-administrateur-bande`
  - Changé : la bande dit « administrateur de tous les établissements » : c’est exact pour ce compte ; elle précise que ce cas ne vaut pas pour l’administrateur d’une sélection d’établissements (comptes-et-equipe.md l. 65 ; comptes-et-equipe.md l. 69).
  - Ajout : le cas de l’administrateur d’une sélection d’établissements qui a l’autorisation « Paie » : il n’ouvre ni « Mon cabinet » ni « Mon expert-comptable » ; la seule page des finances qu’il ouvre est « Rémunérations », pour ses établissements employeurs (comptes-et-equipe.md l. 65 ; comptes-et-equipe.md l. 66 ; comptes-et-equipe.md l. 72).
- `F21b.2-F15.7-098-echanges-lecture-seule-bande`
  - Changé : la bande dit « administrateur de tous les établissements » : c’est exact pour ce compte ; elle précise que ce cas ne vaut pas pour l’administrateur d’une sélection d’établissements (comptes-et-equipe.md l. 65 ; comptes-et-equipe.md l. 69).
  - Ajout : le cas de l’administrateur d’une sélection d’établissements qui a l’autorisation « Paie » : il n’ouvre ni « Mon cabinet » ni « Mon expert-comptable » ; la seule page des finances qu’il ouvre est « Rémunérations », pour ses établissements employeurs (comptes-et-equipe.md l. 65 ; comptes-et-equipe.md l. 66 ; comptes-et-equipe.md l. 72).

### C21b.3 (1 page)

- `C21b.3-donnees-personnelles-du-cabinet-conservation`
  - Ajout : C21b.3 · l’onglet « Conservation » de la page « Données personnelles » de l’espace du cabinet (Claire D., propriétaire), que la partie 21 n’a pas dessiné : la vigilance anti-blanchiment se garde cinq ans après la fin de la relation.
  - Ajout : onglet « Conservation » du cabinet : chaque donnée du cabinet avec sa durée et son motif, dont la ligne « Vigilance anti-blanchiment d’un dossier : cinq ans après la fin de la relation » (caisse-et-clotures.md l. 125 ; donnees-personnelles.md l. 26).
  - Ajout : « Vigilance anti-blanchiment : fin de relation » : la date notée dans le dossier et le jour où la vigilance s’efface ; le reste du dossier garde ses dix ans (equipe-du-cabinet.md l. 70).
  - Ajout : l’onglet ne parle que des données du cabinet : aucune demande ni donnée d’une société cliente (donnees-personnelles.md l. 20).

### F21b.3 (1 page)

- `F21b.3-livre-de-police-phrase-du-cabinet`
  - Changé : « Le cabinet rapproche chaque mois le livre du registre des objets et des achats comptabilisés. » (app-livre.js, ligne 124) devient « Le cabinet ne lit pas le livre : il lit chaque rachat sous « Factures d’achat », avec son bon de rachat signé. » (cabinets.md l. 21).

### C21b.4 (1 page)

- `C21b.4-pdf-attestation-de-depart-garder-jusqu-aux-delais-legaux`
  - Ajout : par catégorie, « Effacé le » (— : rien n’est effacé) et « Gardé jusqu’au » avec son terme et son motif ; la ligne de la société et de ses établissements et les pièces propres de PILIQI gardées ; la signature de l’éditeur et l’uuid de l’attestation (donnees-personnelles.md l. 50 ; caisse-et-clotures.md l. 142).
  - Ajout : phrase « … a choisi, le 03/12/2027, de garder ses données jusqu’aux délais légaux : chacune reste, en lecture seule, jusqu’au terme que la loi lui donne, puis s’efface. » (caisse-et-clotures.md l. 142).

### F21b.4 (1 page)

- `F21b.4-stock-et-occasions-phrase-du-cabinet`
  - Changé : « Le cabinet contrôle ces registres chaque mois. » (app-fin3.js, ligne 583) devient « Le cabinet ne voit pas ces registres : il lit chaque rachat sous « Factures d’achat », avec son bon de rachat signé. » (cabinets.md l. 21).

### E22.1 (1 page)

- `E22.1-075-tableau-de-bord-menu-api-et-webhooks`
  - Ajout : 075 « Tableau de bord » de l’espace de la société, vu par le propriétaire (déjà complété par la partie 21) : une entrée « API et webhooks » s’ajoute au menu.
  - Ajout : entrée « API et webhooks » au menu, après « Données personnelles » (elle-même après « Journal d’audit »), pour le propriétaire et l’administrateur de tous les établissements ; elle ouvre N22.1 (api-et-webhooks.md l. 22 ; api-et-webhooks.md l. 21).

### F22.1 (3 pages)

- `F22.1-E9.6-factures-d-achat-recue-par-la-plateforme-agreee`
  - Changé : étiquette de la ligne ACH-MTR-2027-000087 : « Récupérée par API » devient « Reçue par la plateforme agréée » (api-et-webhooks.md l. 32).
  - Changé : valeur du filtre « Source » : « Récupérée automatiquement (API) » devient « Reçue par la plateforme agréée » (api-et-webhooks.md l. 32).
- `F22.1-fiche-d-une-facture-d-achat-origine`
  - Changé : ligne « Source » : « Récupérée automatiquement (API) » (app-etab2.js, ligne 304, affichée à la ligne 346) devient « Reçue par la plateforme agréée » (api-et-webhooks.md l. 32).
- `F22.1-liste-d-achats-de-l-etablissement-origine`
  - Changé : étiquette « Récupérée par API » (app-listes.js, ligne 428) devient « Reçue par la plateforme agréée » (api-et-webhooks.md l. 32).
  - Changé : valeur du filtre « Source » « Récupérée automatiquement (API) » (app-etab2.js, ligne 304) devient « Reçue par la plateforme agréée » (api-et-webhooks.md l. 32).

### N22.1 (8 pages)

- `N22.1-api-et-webhooks-aucun-jeton`
  - Ajout : page « API et webhooks » au menu de l’espace de la société : en-tête et lien « Documentation de l’API » (api-et-webhooks.md l. 55).
  - Ajout : onglets « Jetons », « Webhooks » et « Conditions d’utilisation » (api-et-webhooks.md l. 21 ; api-et-webhooks.md l. 45 ; api-et-webhooks.md l. 54).
  - Ajout : rappel de la caisse en bas de l’onglet « Jetons » : « La caisse ne passe pas par l’API. Un logiciel qui enregistre lui-même les paiements de vos clients particuliers doit avoir sa propre attestation ou son certificat. » (api-et-webhooks.md l. 32).
  - Ajout : état vide : « Aucun jeton ni webhook. » et le texte de l’en-tête, avec « Créer un jeton » ; « Révoquer tous les jetons » ne se montre pas sans jeton (api-et-webhooks.md l. 21).
- `N22.1-api-et-webhooks-compte-sans-acces`
  - Ajout : message « Cette page n’est pas ouverte à votre compte. » : il ne dit ni qu’un jeton existe, ni combien, ni où ; ce compte gère ses jetons dans l’établissement de sa portée (N22.2) (api-et-webhooks.md l. 22 ; isolation-et-lectures.md l. 66).
- `N22.1-api-et-webhooks-conditions`
  - Ajout : version acceptée, date et heure, compte qui l’a acceptée, et la phrase « La société choisit l’outil, lui remet le jeton et répond de ce qu’il en fait. » (api-et-webhooks.md l. 23 ; api-et-webhooks.md l. 54).
- `N22.1-api-et-webhooks-jetons`
  - Ajout : page « API et webhooks » au menu de l’espace de la société : en-tête et lien « Documentation de l’API » (api-et-webhooks.md l. 55).
  - Ajout : onglets « Jetons », « Webhooks » et « Conditions d’utilisation » (api-et-webhooks.md l. 21 ; api-et-webhooks.md l. 45 ; api-et-webhooks.md l. 54).
  - Ajout : rappel de la caisse en bas de l’onglet « Jetons » : « La caisse ne passe pas par l’API. Un logiciel qui enregistre lui-même les paiements de vos clients particuliers doit avoir sa propre attestation ou son certificat. » (api-et-webhooks.md l. 32).
  - Ajout : liste des jetons : nom, préfixe (« pq1_3f9c… ») et cases en résumé, portée, créé par, expire le, dernière utilisation, pastille d’état « Actif », « Expire le … », « Expiré le … », « Révoqué le … » (api-et-webhooks.md l. 24 ; api-et-webhooks.md l. 26).
  - Ajout : trois chiffres clés et filtres « Actifs », « Près d’expirer », « Expirés », « Révoqués » : ils ne changent que l’affichage d’une liste déjà lue et n’appellent pas le serveur (api-et-webhooks.md l. 39).
  - Ajout : « Révoquer tous les jetons » : pour le propriétaire seulement (api-et-webhooks.md l. 27).
- `N22.1-api-et-webhooks-poste-reconnu`
  - Ajout : phrase « Un jeton ne se crée pas depuis un poste reconnu. » ; les boutons de création ne se montrent pas, et le serveur refuse le geste si l’adresse est appelée (api-et-webhooks.md l. 22 ; api-et-webhooks.md l. 22).
- `N22.1-api-et-webhooks-societe-suspendue`
  - Ajout : bandeau « La société est suspendue : l’API et les webhooks sont arrêtés jusqu’à la levée. » (api-et-webhooks.md l. 29).
  - Ajout : « Créer un jeton » et « Ajouter une adresse » ne se montrent pas ; « Révoquer » et « Désactiver » restent permis (api-et-webhooks.md l. 29).
  - Changé : aucun état écrit sur les jetons : « Suspendu avec la société » se lit d’après l’état de la société, et tout reprend à la levée (api-et-webhooks.md l. 29).
- `N22.1-api-et-webhooks-vue-de-l-administrateur`
  - Ajout : la liste ne montre que les jetons créés par ce compte ; ni « Révoquer tous les jetons », ni les jetons du propriétaire (api-et-webhooks.md l. 44 ; api-et-webhooks.md l. 27).
  - Ajout : « Créer un jeton » reste, avec la double authentification redemandée (api-et-webhooks.md l. 22).
- `N22.1-api-et-webhooks-webhooks`
  - Ajout : liste des adresses : domaine et événements, portée, créée par, dernier envoi réussi, pastille « Actif », « En échec », « Désactivée » (api-et-webhooks.md l. 45 ; api-et-webhooks.md l. 51).
  - Ajout : « Ajouter une adresse » (api-et-webhooks.md l. 48).

### R22.1 (2 pages)

- `R22.1-menu-du-cabinet-api-et-webhooks`
  - Ajout : entrée « API et webhooks » au menu, pour le propriétaire du cabinet seul : jetons et adresses de la société du cabinet et de ses établissements (api-et-webhooks.md l. 36).
- `R22.1-page-api-et-webhooks-du-cabinet`
  - Ajout : phrase « Les dossiers de vos clients ne sont pas ouverts à l’API. » en tête de la page (api-et-webhooks.md l. 36).
  - Ajout : la même page que celle de la société (N22.1), limitée aux jetons et adresses du cabinet : aucun dossier, aucune production, aucun lien, rien d’un client (api-et-webhooks.md l. 36).
  - Ajout : rappel de la caisse en bas de l’onglet « Jetons » (api-et-webhooks.md l. 32).

### E22.2 (1 page)

- `E22.2-menu-d-un-etablissement-api-et-webhooks`
  - Ajout : Menu d’un établissement (Montreuil · Croix-de-Chavaux) vu par L. Fontaine, administrateur de tous les établissements : une entrée « API et webhooks » s’ajoute au groupe « Paramètres », après « Relances ».
  - Ajout : entrée « API et webhooks » au menu de l’établissement, pour le propriétaire et pour l’administrateur qui a cet établissement dans sa portée ; jamais pour un responsable, un vendeur ni un observateur ; elle ouvre N22.2 (api-et-webhooks.md l. 22).

### F22.2 (2 pages)

- `F22.2-P1-profil-vos-donnees-phrase`
  - Changé : « … appareils de confiance, acceptations des conditions » devient « … appareils de confiance, jetons de l’API et adresses de webhook, acceptations des conditions » (connexion-et-securite.md l. 57).
- `F22.2-P16-telecharger-mes-donnees-phrase`
  - Changé : « … dernières connexions, acceptations des conditions » devient « … dernières connexions, jetons de l’API et adresses de webhook, acceptations des conditions » (connexion-et-securite.md l. 57).

### N22.2 (4 pages)

- `N22.2-api-et-webhooks-etablissement-aucun-jeton`
  - Ajout : état vide : « Aucun jeton ni webhook dans cet établissement. » et le rappel de la caisse (api-et-webhooks.md l. 32).
- `N22.2-api-et-webhooks-etablissement-jetons`
  - Ajout : entrée « API et webhooks » au menu de l’établissement, après « Relances » : propriétaire, et administrateur qui a cet établissement dans sa portée (api-et-webhooks.md l. 22).
  - Ajout : la même page que celle de la société, bornée aux jetons et aux adresses de cet établissement ; un jeton de la société ne s’y montre pas (il se gère dans l’espace de la société) ; aucun nombre ni nom d’un autre établissement (isolation-et-lectures.md l. 66).
- `N22.2-api-et-webhooks-etablissement-responsable`
  - Ajout : message « Cette page n’est pas ouverte à votre compte. » : un responsable ne crée jamais un jeton ni une adresse, et le message ne dit pas qu’il en existe (api-et-webhooks.md l. 22 ; comptes-et-equipe.md l. 53).
- `N22.2-api-et-webhooks-etablissement-webhooks`
  - Ajout : la même page que celle de la société, bornée aux jetons et aux adresses de cet établissement ; un jeton de la société ne s’y montre pas (il se gère dans l’espace de la société) ; aucun nombre ni nom d’un autre établissement (isolation-et-lectures.md l. 66).

### E22.3 (2 pages)

- `E22.3-profil-aucun-jeton`
  - Ajout : P1 « Votre profil » du propriétaire (module 2b) : la carte « Vos jetons de l’API » s’ajoute après « Vos données ». La carte est dans la colonne unique du profil : la maquette actuelle n’a pas de colonne de droite.
  - Ajout : état vide « Aucun jeton à votre nom. » avec le lien « Gérer dans API et webhooks » (connexion-et-securite.md l. 55).
- `E22.3-profil-vos-jetons-de-l-api`
  - Ajout : P1 « Votre profil » du propriétaire (module 2b) : la carte « Vos jetons de l’API » s’ajoute après « Vos données ». La carte est dans la colonne unique du profil : la maquette actuelle n’a pas de colonne de droite.
  - Ajout : carte « Vos jetons de l’API » après « Vos données » : chaque jeton du compte (nom, portée, « Expire le JJ/MM/AAAA », « Dernière utilisation le … », pastille d’état) avec « Révoquer », et le lien « Gérer dans API et webhooks » (connexion-et-securite.md l. 55).
  - Ajout : la carte ne se montre qu’à un compte qui peut créer un jeton (propriétaire, administrateur) ou qui en a un ; le profil d’un responsable (P9) reste tel qu’il est (connexion-et-securite.md l. 55 ; api-et-webhooks.md l. 22).

### N22.3 (6 pages)

- `N22.3-creer-un-jeton-administrateur-365-jours`
  - Ajout : fenêtre « Créer un jeton » : nom (100 caractères au plus), portée, durée de 30, 90 (par défaut), 180 ou 365 jours avec la date d’expiration calculée en direct sans appel au serveur (api-et-webhooks.md l. 24).
  - Ajout : tableau des cases : « Lire » et « Écrire » par ressource ; « Écrire » absent des ressources en lecture seule (tickets, clôtures, charges, stock, établissements) (api-et-webhooks.md l. 25 ; api-et-webhooks.md l. 31).
  - Changé : la date d’expiration suit la durée choisie : 30 jours le 02/01/2028, 90 jours le 02/03/2028, 180 jours le 31/05/2028, 365 jours le 02/12/2028 (api-et-webhooks.md l. 24).
- `N22.3-creer-un-jeton-aucune-case`
  - Ajout : refus « Choisissez au moins une case. » sous le tableau ; « Créer le jeton » reste grisé (étude 22, messages ; api-et-webhooks.md l. 25).
- `N22.3-creer-un-jeton-cases-grisees`
  - Ajout : fenêtre « Créer un jeton » : nom (100 caractères au plus), portée, durée de 30, 90 (par défaut), 180 ou 365 jours avec la date d’expiration calculée en direct sans appel au serveur (api-et-webhooks.md l. 24).
  - Ajout : tableau des cases : « Lire » et « Écrire » par ressource ; « Écrire » absent des ressources en lecture seule (tickets, clôtures, charges, stock, établissements) (api-et-webhooks.md l. 25 ; api-et-webhooks.md l. 31).
  - Ajout : « Votre compte n’a pas ce droit » sous chaque ressource dont le compte n’a pas le droit, ses deux cases grisées (devis, factures, avoirs, paiements : aucune autorisation de vente ; fournisseurs : pas de « Gérer les fournisseurs de la société ») (api-et-webhooks.md l. 25).
  - Changé : dans l’établissement, la portée ne se choisit pas (« Ce jeton ne vaut que dans cet établissement ») et la ressource « Établissements » ne se montre pas (api-et-webhooks.md l. 37).
- `N22.3-creer-un-jeton-premier-jeton`
  - Ajout : fenêtre « Créer un jeton » : nom (100 caractères au plus), portée, durée de 30, 90 (par défaut), 180 ou 365 jours avec la date d’expiration calculée en direct sans appel au serveur (api-et-webhooks.md l. 24).
  - Ajout : tableau des cases : « Lire » et « Écrire » par ressource ; « Écrire » absent des ressources en lecture seule (tickets, clôtures, charges, stock, établissements) (api-et-webhooks.md l. 25 ; api-et-webhooks.md l. 31).
  - Ajout : phrase « Les paiements en espèces et les tickets ne passent pas par l’API. » sous les cases de vente (api-et-webhooks.md l. 32).
  - Ajout : double authentification redemandée au geste, même sur un appareil de confiance (api-et-webhooks.md l. 22 ; connexion-et-securite.md l. 41).
  - Ajout : case « J’ai lu les conditions d’utilisation de l’API » : obligatoire pour le premier jeton, gardée avec lui et au journal d’audit (api-et-webhooks.md l. 23).
- `N22.3-creer-un-jeton-proprietaire-sans-vente`
  - Ajout : fenêtre « Créer un jeton » : nom (100 caractères au plus), portée, durée de 30, 90 (par défaut), 180 ou 365 jours avec la date d’expiration calculée en direct sans appel au serveur (api-et-webhooks.md l. 24).
  - Ajout : phrase « Vous ne vendez pas dans cet établissement : ce jeton ne pourra ni émettre ni noter un paiement. » : le propriétaire ne vend que là où il a coché « Je vends moi-même ici » (api-et-webhooks.md l. 32).
- `N22.3-creer-un-jeton-refus-du-nom`
  - Ajout : refus « Ce nom est déjà celui d’un jeton actif de cette portée. », en rouge sous le champ ; le bouton « Créer le jeton » reste grisé tant que le nom ne change pas (étude 22, messages ; api-et-webhooks.md l. 24).

### E22.4 (1 page)

- `E22.4-profil-deconnecter-tous-revoquer-les-jetons`
  - Ajout : P15 « Déconnecter tous les autres appareils » (module 2b), fenêtre de confirmation : une case « Révoquer aussi mes jetons de l’API », cochée, s’ajoute.
  - Ajout : case « Révoquer aussi mes jetons de l’API » (cochée) et phrase « Vos jetons de l’API ne sont pas des connexions : décochée, cette case les laisse actifs. » (connexion-et-securite.md l. 55).
  - Ajout : la case ne se montre qu’à un compte qui a au moins un jeton ; cocher ou décocher ne change que l’affichage, le serveur n’est appelé qu’à « Déconnecter ».

### N22.4 (3 pages)

- `N22.4-jeton-perdu`
  - Ajout : alerte « Ce jeton a été créé, mais il ne se montre qu’une fois : révoquez-le et créez-en un autre. » (api-et-webhooks.md l. 24).
- `N22.4-votre-jeton`
  - Ajout : fenêtre « Votre jeton » : le jeton en entier, en police à chasse fixe, avec « Copier » ; il se montre une seule fois, jamais par e-mail (api-et-webhooks.md l. 24).
  - Ajout : phrase « Copiez-le maintenant : il ne s’affichera plus. Gardez-le comme un mot de passe ; PILIQI ne vous l’enverra jamais par e-mail. Si vous le perdez, révoquez-le et créez-en un autre. » (api-et-webhooks.md l. 24).
  - Ajout : bouton « J’ai copié le jeton » ; « Copier » ne change que l’affichage et n’appelle pas le serveur (étude 22, section « Ce qui vaut pour tous les écrans »).
- `N22.4-votre-jeton-fermer-sans-copier`
  - Ajout : question « Le jeton ne s’affichera plus. Fermer quand même ? » avec « Revenir au jeton » et « Fermer quand même » (étude 22, N22.4).
  - Ajout : message de rattrapage, si l’on ferme quand même : « Ce jeton a été créé, mais il ne se montre qu’une fois : révoquez-le et créez-en un autre. » (api-et-webhooks.md l. 24).

### E22.5 (1 page)

- `E22.5-profil-telecharger-mes-donnees-jetons`
  - Ajout : P16 « Télécharger mes données » (module 2b), fenêtre : une phrase dit que le JSON et le PDF listent aussi les jetons et les adresses du compte.
  - Ajout : phrase « Le fichier liste aussi vos jetons de l’API et vos adresses de webhook : nom, portée, cases, événements, dates et état. Il ne contient jamais un jeton, un secret, une empreinte ni le journal des appels. » (connexion-et-securite.md l. 57).

### N22.5 (6 pages)

- `N22.5-fiche-d-un-jeton-actif`
  - Ajout : fiche d’un jeton : nom, préfixe (« pq1_3f9c… »), portée, créé par et le, durée choisie, expire le, dernière utilisation, pastille d’état (api-et-webhooks.md l. 24 ; api-et-webhooks.md l. 26).
  - Ajout : tableau des cases en lecture seule, avec « Les cases ne changent pas : pour d’autres droits, créez un autre jeton. » (api-et-webhooks.md l. 25).
  - Ajout : journal « Appels » : les 50 derniers (instant, méthode, route, ressource, code, durée), filtres par code, « Limite atteinte [n] fois aujourd’hui » ; jamais le corps ni la réponse, gardés un an (api-et-webhooks.md l. 43 ; api-et-webhooks.md l. 44).
- `N22.5-fiche-d-un-jeton-expire`
  - Ajout : fiche d’un jeton : nom, préfixe (« pq1_3f9c… »), portée, créé par et le, durée choisie, expire le, dernière utilisation, pastille d’état (api-et-webhooks.md l. 24 ; api-et-webhooks.md l. 26).
  - Ajout : tableau des cases en lecture seule, avec « Les cases ne changent pas : pour d’autres droits, créez un autre jeton. » (api-et-webhooks.md l. 25).
  - Ajout : journal « Appels » : les 50 derniers (instant, méthode, route, ressource, code, durée), filtres par code, « Limite atteinte [n] fois aujourd’hui » ; jamais le corps ni la réponse, gardés un an (api-et-webhooks.md l. 43 ; api-et-webhooks.md l. 44).
- `N22.5-fiche-d-un-jeton-pres-d-expirer`
  - Ajout : fiche d’un jeton : nom, préfixe (« pq1_3f9c… »), portée, créé par et le, durée choisie, expire le, dernière utilisation, pastille d’état (api-et-webhooks.md l. 24 ; api-et-webhooks.md l. 26).
  - Ajout : tableau des cases en lecture seule, avec « Les cases ne changent pas : pour d’autres droits, créez un autre jeton. » (api-et-webhooks.md l. 25).
  - Ajout : journal « Appels » : les 50 derniers (instant, méthode, route, ressource, code, durée), filtres par code, « Limite atteinte [n] fois aujourd’hui » ; jamais le corps ni la réponse, gardés un an (api-et-webhooks.md l. 43 ; api-et-webhooks.md l. 44).
  - Ajout : « Créer un jeton pour le remplacer », quand il est près d’expirer, ouvre N22.3 avec ses cases (api-et-webhooks.md l. 26).
- `N22.5-fiche-d-un-jeton-revoque`
  - Ajout : fiche d’un jeton : nom, préfixe (« pq1_3f9c… »), portée, créé par et le, durée choisie, expire le, dernière utilisation, pastille d’état (api-et-webhooks.md l. 24 ; api-et-webhooks.md l. 26).
  - Ajout : tableau des cases en lecture seule, avec « Les cases ne changent pas : pour d’autres droits, créez un autre jeton. » (api-et-webhooks.md l. 25).
  - Ajout : journal « Appels » : les 50 derniers (instant, méthode, route, ressource, code, durée), filtres par code, « Limite atteinte [n] fois aujourd’hui » ; jamais le corps ni la réponse, gardés un an (api-et-webhooks.md l. 43 ; api-et-webhooks.md l. 44).
  - Ajout : « Révoqué le 21/11/2027 par S. Haddad » ou « Révoqué le … : [motif] » (compte retiré, établissement fermé, procédure de l’éditeur) ; ses appels restent lisibles un an (api-et-webhooks.md l. 27).
- `N22.5-fiche-d-un-jeton-societe-suspendue`
  - Ajout : fiche d’un jeton : nom, préfixe (« pq1_3f9c… »), portée, créé par et le, durée choisie, expire le, dernière utilisation, pastille d’état (api-et-webhooks.md l. 24 ; api-et-webhooks.md l. 26).
  - Ajout : tableau des cases en lecture seule, avec « Les cases ne changent pas : pour d’autres droits, créez un autre jeton. » (api-et-webhooks.md l. 25).
  - Ajout : journal « Appels » : les 50 derniers (instant, méthode, route, ressource, code, durée), filtres par code, « Limite atteinte [n] fois aujourd’hui » ; jamais le corps ni la réponse, gardés un an (api-et-webhooks.md l. 43 ; api-et-webhooks.md l. 44).
  - Ajout : « Suspendu avec la société » : état lu d’après la société, rien n’est écrit sur le jeton (api-et-webhooks.md l. 29).
- `N22.5-jeton-introuvable`
  - Ajout : message « Page introuvable. », identique pour un uuid inconnu et pour un uuid d’ailleurs ; la même chose pour une adresse de webhook et un envoi (isolation-et-lectures.md l. 66).

### E22.6 (1 page)

- `E22.6-102-journal-d-audit-jetons-et-api`
  - Ajout : 102 « Journal d’audit » de l’espace de la société, vu par le propriétaire (déjà complété par la partie 9) : les gestes de l’API et la gestion des jetons et des adresses s’y inscrivent.
  - Ajout : lignes de gestion : « Jeton de l’API « … » créé : … », « … révoqué », « Adresse de webhook … créée », « … désactivée : échecs répétés », « Secret de l’adresse … changé », « Conditions d’utilisation de l’API acceptées » (api-et-webhooks.md l. 43).
  - Ajout : auteur d’un geste fait par l’API : « L. Fontaine, par l’API (jeton « Boutique en ligne ») » dans l’espace de la société (api-et-webhooks.md l. 43).
  - Ajout : les appels et les envois n’entrent pas dans ce journal : chacun a le sien, lu sur la page « API et webhooks » (emails-audit-fichiers.md l. 41 ; api-et-webhooks.md l. 44).

### N22.6 (3 pages)

- `N22.6-revoquer-tous-les-jetons`
  - Ajout : « Révoquer tous les jetons de la société ? 3 jetons, dans 3 portées. Tous les outils branchés s’arrêtent aussitôt. », le nom de la société retapé, le mot de passe redemandé (api-et-webhooks.md l. 27 ; api-et-webhooks.md l. 28).
- `N22.6-revoquer-tous-les-jetons-rempli`
  - Changé : le bouton ne s’active que quand le nom de la société est retapé exactement (api-et-webhooks.md l. 27 ; api-et-webhooks.md l. 28).
- `N22.6-revoquer-un-jeton`
  - Ajout : « Révoquer « Boutique en ligne » ? L’outil qui s’en sert recevra aussitôt un refus. Cela ne se défait pas. » avec « Annuler » et « Révoquer » (étude 22, N22.6 ; api-et-webhooks.md l. 27).
  - Ajout : un jeton révoqué ne revit jamais ; son créateur et le propriétaire peuvent le révoquer (api-et-webhooks.md l. 27).

### E22.7 (2 pages)

- `E22.7-E9.6-factures-d-achat-saisie-par-l-api`
  - Ajout : E9.6 « Factures d’achat » de l’établissement (écran du module 9, dessiné par Claude sur la maquette actuelle) : une origine « Saisie par l’API » s’ajoute au filtre « Source » et aux étiquettes.
  - Ajout : valeur « Saisie par l’API » du filtre « Source », et étiquette du même nom sur un achat saisi par un outil ; distincte de « Reçue par la plateforme agréée » et de la saisie à l’écran (api-et-webhooks.md l. 32).
  - Ajout : aucune marque « pièce du fournisseur manquante » sur un achat saisi par l’API (achats-et-stock.md l. 25).
- `E22.7-fiche-d-une-facture-d-achat-saisie-par-l-api`
  - Ajout : Fiche d’une facture d’achat de l’établissement (maquette actuelle) saisie par un outil : la ligne « Source » dit « Saisie par l’API (jeton « [nom] ») le JJ/MM/AAAA par [nom] ».
  - Ajout : ligne « Source » : « Saisie par l’API (jeton « Saisie des achats ») le 02/12/2027 par L. Fontaine » (api-et-webhooks.md l. 32 ; api-et-webhooks.md l. 43).
  - Ajout : pas de bandeau « Pièce du fournisseur manquante » : la pièce suit la règle d’un achat reçu par l’API (achats-et-stock.md l. 25).

### N22.7 (8 pages)

- `N22.7-adresse-avec-identifiant`
  - Ajout : contrôle en direct « Pas d’identifiant ni de mot de passe dans l’adresse. » (api-et-webhooks.md l. 48).
- `N22.7-adresse-reseau-interne`
  - Ajout : refus « Cette adresse mène à un réseau interne : PILIQI ne peut pas y envoyer. » : toute adresse privée, locale, de bouclage, de lien local ou de métadonnées est refusée, sans dire laquelle (api-et-webhooks.md l. 48).
- `N22.7-adresse-sans-https`
  - Ajout : contrôle en direct « L’adresse doit commencer par https:// » ; « Ajouter l’adresse » reste grisé (api-et-webhooks.md l. 48).
- `N22.7-ajouter-une-adresse`
  - Ajout : fenêtre « Ajouter une adresse de webhook » : adresse, portée, événements (les douze et l’essai, seuls ceux que le compte voit), description (api-et-webhooks.md l. 48 ; api-et-webhooks.md l. 46).
  - Ajout : double authentification redemandée au geste (connexion-et-securite.md l. 41).
- `N22.7-changer-le-secret`
  - Ajout : « Un nouveau secret va remplacer l’ancien. Pendant 24 heures, chaque envoi portera les deux signatures : mettez à jour votre outil avant le 04/12/2027 à 09:30. », double authentification redemandée (api-et-webhooks.md l. 49).
- `N22.7-le-secret-de-l-adresse`
  - Ajout : secret « whsec_… » en police à chasse fixe avec « Copier » et « Il sert à vérifier que chaque envoi vient de PILIQI. Il ne s’affichera plus. » (api-et-webhooks.md l. 49).
  - Ajout : message de rattrapage, si l’on ferme sans copier : « Ce secret ne se montre qu’une fois : changez-le. », montré sur la page suivante (api-et-webhooks.md l. 49).
- `N22.7-nouveau-secret`
  - Ajout : phrase « L’ancien secret signe encore chaque envoi pendant 24 heures, jusqu’au 04/12/2027 à 09:30 : mettez à jour votre outil avant. » (api-et-webhooks.md l. 49).
- `N22.7-secret-non-copie`
  - Ajout : alerte « Ce secret ne se montre qu’une fois : changez-le. » ; « Changer le secret » reste proposé sur la fiche de l’adresse (api-et-webhooks.md l. 49).

### E22.8 (2 pages)

- `E22.8-101-comptes-retirer-un-compte-jetons`
  - Ajout : 101 « Comptes et rôles » : la fenêtre « Retirer » de H. Perrin s’enrichit d’une phrase quand le compte a des jetons de l’API ou des adresses de webhook.
  - Ajout : phrase « Ses [n] jetons de l’API seront révoqués et ses [n] adresses de webhook désactivées. Les outils qui s’en servent s’arrêteront. », quand le compte a des jetons ou des adresses (api-et-webhooks.md l. 27 ; api-et-webhooks.md l. 51).
- `E22.8-101-comptes-suspendre-un-compte-jetons`
  - Ajout : 101 « Comptes et rôles » : la fenêtre « Suspendre » de L. Fontaine s’enrichit d’une phrase quand le compte a des jetons de l’API ou des adresses de webhook.
  - Ajout : phrase « Ses [n] jetons de l’API seront révoqués et ses [n] adresses de webhook désactivées. Les outils qui s’en servent s’arrêteront. », quand le compte a des jetons ou des adresses (api-et-webhooks.md l. 27 ; api-et-webhooks.md l. 51).

### N22.8 (4 pages)

- `N22.8-fiche-d-une-adresse-active`
  - Ajout : fiche d’une adresse : domaine, adresse complète, portée, événements, créée par et le, état avec son motif, dernier envoi réussi (api-et-webhooks.md l. 45 ; api-et-webhooks.md l. 51).
  - Ajout : journal « Envois » (30 jours) : événement, objet (type et uuid), instant, état « Réussi », « Nouvel essai à HH:MM (essai [n] sur 7) » ou « Abandonné », code de réponse, durée ; jamais la réponse reçue (api-et-webhooks.md l. 50 ; api-et-webhooks.md l. 53).
  - Ajout : gestes « Essayer », « Modifier » (événements et description ; l’adresse elle-même ne change pas), « Changer le secret » (api-et-webhooks.md l. 52 ; api-et-webhooks.md l. 49).
  - Ajout : « Renvoyer » sur un envoi de moins de 30 jours : un seul essai, avec le même webhook-id (api-et-webhooks.md l. 52).
- `N22.8-fiche-d-une-adresse-desactivee`
  - Ajout : fiche d’une adresse : domaine, adresse complète, portée, événements, créée par et le, état avec son motif, dernier envoi réussi (api-et-webhooks.md l. 45 ; api-et-webhooks.md l. 51).
  - Ajout : journal « Envois » (30 jours) : événement, objet (type et uuid), instant, état « Réussi », « Nouvel essai à HH:MM (essai [n] sur 7) » ou « Abandonné », code de réponse, durée ; jamais la réponse reçue (api-et-webhooks.md l. 50 ; api-et-webhooks.md l. 53).
  - Ajout : gestes « Essayer », « Modifier » (événements et description ; l’adresse elle-même ne change pas), « Changer le secret » (api-et-webhooks.md l. 52 ; api-et-webhooks.md l. 49).
  - Ajout : « Réactiver » remet les échecs à zéro sans renvoyer les envois abandonnés ; un événement survenu pendant la désactivation ne s’envoie pas (api-et-webhooks.md l. 52 ; api-et-webhooks.md l. 51).
- `N22.8-fiche-d-une-adresse-desactivee-410`
  - Ajout : fiche d’une adresse : domaine, adresse complète, portée, événements, créée par et le, état avec son motif, dernier envoi réussi (api-et-webhooks.md l. 45 ; api-et-webhooks.md l. 51).
  - Ajout : journal « Envois » (30 jours) : événement, objet (type et uuid), instant, état « Réussi », « Nouvel essai à HH:MM (essai [n] sur 7) » ou « Abandonné », code de réponse, durée ; jamais la réponse reçue (api-et-webhooks.md l. 50 ; api-et-webhooks.md l. 53).
  - Ajout : gestes « Essayer », « Modifier » (événements et description ; l’adresse elle-même ne change pas), « Changer le secret » (api-et-webhooks.md l. 52 ; api-et-webhooks.md l. 49).
  - Ajout : « Réactiver » grisé : il se refuse tant que la cause d’une désactivation d’office demeure (api-et-webhooks.md l. 52).
- `N22.8-fiche-d-une-adresse-en-echec`
  - Ajout : fiche d’une adresse : domaine, adresse complète, portée, événements, créée par et le, état avec son motif, dernier envoi réussi (api-et-webhooks.md l. 45 ; api-et-webhooks.md l. 51).
  - Ajout : journal « Envois » (30 jours) : événement, objet (type et uuid), instant, état « Réussi », « Nouvel essai à HH:MM (essai [n] sur 7) » ou « Abandonné », code de réponse, durée ; jamais la réponse reçue (api-et-webhooks.md l. 50 ; api-et-webhooks.md l. 53).
  - Ajout : gestes « Essayer », « Modifier » (événements et description ; l’adresse elle-même ne change pas), « Changer le secret » (api-et-webhooks.md l. 52 ; api-et-webhooks.md l. 49).
  - Ajout : « En échec depuis le 02/12/2027 à 22:14 : 6 essais manqués de suite. » ; au septième essai manqué, si le premier date d’au moins 24 heures, l’adresse se désactive et son créateur et le propriétaire sont prévenus (api-et-webhooks.md l. 51).

### E22.9 (2 pages)

- `E22.9-075-tableau-de-bord-a-faire-jeton-et-webhook`
  - Ajout : 075 « Tableau de bord » de l’espace de la société (partie 21), vu par le propriétaire : deux cartes « À faire » s’ajoutent, pour un jeton qui expire et une adresse désactivée.
  - Ajout : carte « Jeton « [nom] » : expire le JJ/MM/AAAA », 14 jours avant l’expiration, pour le créateur et le propriétaire (api-et-webhooks.md l. 26 ; tableau-de-bord.md l. 57).
  - Ajout : carte « Webhook désactivé : [domaine] », pour le créateur et le propriétaire ; « Ouvrir l’adresse » et « Réactiver » (api-et-webhooks.md l. 51 ; tableau-de-bord.md l. 57).
- `E22.9-tableau-de-bord-d-un-etablissement-a-faire`
  - Ajout : Tableau de bord de Montreuil · Croix-de-Chavaux, vu par L. Fontaine : le « À faire » de l’établissement montre les jetons et adresses de sa portée, et recopie ce que la partie 21 y a demandé (demandes nées d’une fiche, fiches à anonymiser).
  - Ajout : carte « Jeton « [nom] » : expire le JJ/MM/AAAA » : seulement les jetons de cet établissement (api-et-webhooks.md l. 26 ; tableau-de-bord.md l. 57).
  - Ajout : rappel des demandes nées d’une fiche client de l’établissement et des fiches à anonymiser (partie 21, compléments C21b.1) : ni nom ni nombre d’un autre établissement (isolation-et-lectures.md l. 66).

### N22.9 (2 pages)

- `N22.9-documentation-de-l-api-v1`
  - Ajout : page publique « Documentation de l’API v1 » au site public de PILIQI, sans connexion ni témoin : présentation, jeton et cases, ressources, listes, limites, écritures (api-et-webhooks.md l. 55).
  - Ajout : « La caisse ne passe pas par l’API » et « L’API n’est pas une plateforme agréée » en tête (api-et-webhooks.md l. 32 ; api-et-webhooks.md l. 32).
  - Ajout : lien « Télécharger la description OpenAPI (openapi.json) » : la description est publique, sans donnée d’une société (api-et-webhooks.md l. 55).
- `N22.9-documentation-de-l-api-v1-erreurs-et-webhooks`
  - Ajout : tableau des erreurs : 400, 401, 403 (deux textes), 404, 409, 422 (deux textes), 429, avec le texte exact de chacune (api-et-webhooks.md l. 38).
  - Ajout : webhooks : événements, corps (uuid seulement), signature, sept essais et leurs délais, désactivation (api-et-webhooks.md l. 46 ; api-et-webhooks.md l. 47 ; api-et-webhooks.md l. 49 ; api-et-webhooks.md l. 50).
  - Ajout : versions : préavis de douze mois, en-têtes Deprecation et Sunset (api-et-webhooks.md l. 42).

### N22.10 (5 pages)

- `N22.10-console-creer-un-client`
  - Ajout : console de l’API dans la démonstration publique : un jeton fictif, une requête (méthode, adresse), des exemples à un clic, la réponse en JSON avec ses en-têtes (api-et-webhooks.md l. 55 ; api-et-webhooks.md l. 39).
  - Ajout : « Essayer » et « Réinitialiser » : aucun appel à un serveur, rien d’enregistré ; la réponse est fixe (api-et-webhooks.md l. 55).
- `N22.10-console-limite-atteinte`
  - Ajout : console de l’API dans la démonstration publique : un jeton fictif, une requête (méthode, adresse), des exemples à un clic, la réponse en JSON avec ses en-têtes (api-et-webhooks.md l. 55 ; api-et-webhooks.md l. 39).
  - Ajout : « Essayer » et « Réinitialiser » : aucun appel à un serveur, rien d’enregistré ; la réponse est fixe (api-et-webhooks.md l. 55).
- `N22.10-console-lister-les-factures`
  - Ajout : console de l’API dans la démonstration publique : un jeton fictif, une requête (méthode, adresse), des exemples à un clic, la réponse en JSON avec ses en-têtes (api-et-webhooks.md l. 55 ; api-et-webhooks.md l. 39).
  - Ajout : « Essayer » et « Réinitialiser » : aucun appel à un serveur, rien d’enregistré ; la réponse est fixe (api-et-webhooks.md l. 55).
- `N22.10-console-paiement-en-especes-refuse`
  - Ajout : console de l’API dans la démonstration publique : un jeton fictif, une requête (méthode, adresse), des exemples à un clic, la réponse en JSON avec ses en-têtes (api-et-webhooks.md l. 55 ; api-et-webhooks.md l. 39).
  - Ajout : « Essayer » et « Réinitialiser » : aucun appel à un serveur, rien d’enregistré ; la réponse est fixe (api-et-webhooks.md l. 55).
- `N22.10-console-simuler-un-webhook`
  - Ajout : console de l’API dans la démonstration publique : un jeton fictif, une requête (méthode, adresse), des exemples à un clic, la réponse en JSON avec ses en-têtes (api-et-webhooks.md l. 55 ; api-et-webhooks.md l. 39).
  - Ajout : « Essayer » et « Réinitialiser » : aucun appel à un serveur, rien d’enregistré ; la réponse est fixe (api-et-webhooks.md l. 55).

### EM22.1 (2 pages)

- `EM22.1-email-jeton-qui-expire-14-jours`
  - Ajout : objet « Votre jeton de l’API « Tableau de stock » expire le 17/12/2027 » ; le corps dit la portée, « Créez un jeton pour le remplacer avant cette date : votre outil s’arrêtera sinon. » et « Ouvrir API et webhooks » (api-et-webhooks.md l. 26).
  - Ajout : l’e-mail part à 14 jours et à 3 jours de l’expiration, au créateur, ou au propriétaire si le créateur n’a pas d’adresse (api-et-webhooks.md l. 26).
- `EM22.1-email-jeton-qui-expire-3-jours`
  - Ajout : objet « Votre jeton de l’API « Tableau de stock » expire le 17/12/2027 » ; le corps dit la portée, « Créez un jeton pour le remplacer avant cette date : votre outil s’arrêtera sinon. » et « Ouvrir API et webhooks » (api-et-webhooks.md l. 26).
  - Ajout : l’e-mail part à 14 jours et à 3 jours de l’expiration, au créateur, ou au propriétaire si le créateur n’a pas d’adresse (api-et-webhooks.md l. 26).

### EM22.2 (1 page)

- `EM22.2-email-webhook-desactive`
  - Ajout : objet « Webhook désactivé : stock.example » ; le corps dit le motif (échecs répétés depuis le JJ/MM/AAAA à HH:MM, ou réponse 410), « Les événements ne lui sont plus envoyés. » et « Réactiver » (api-et-webhooks.md l. 51).

### EM22.3 (1 page)

- `EM22.3-email-alerte-un-jeton-a-ete-cree`
  - Ajout : objet « Un jeton de l’API a été créé à votre nom » ; le corps dit quoi, quand, depuis quel appareil, la portée et les cases, et « Si ce n’est pas vous, révoquez-le et changez votre mot de passe. » (connexion-et-securite.md l. 47 ; api-et-webhooks.md l. 21).
  - Ajout : le pied reprend la phrase de toute alerte de sécurité : « Ce n’est pas vous ? Changez votre mot de passe dans votre profil, ou écrivez à l’éditeur. » ; l’e-mail ne contient jamais le jeton (connexion-et-securite.md l. 47 ; api-et-webhooks.md l. 24).

### EM22.4 (1 page)

- `EM22.4-email-jeton-revoque`
  - Ajout : objet « Votre jeton de l’API « Ancien site » a été révoqué » ; le corps dit par qui ou pourquoi (« par le propriétaire », « compte retiré », « établissement fermé », « procédure de l’éditeur ») (api-et-webhooks.md l. 27).


## Balayage des données du 14/12/2026

- Données fixes · SIREN 498 … 53 (numéro réel, masqué) → 004 981 270 (3 pages, dont 2 « tel qu’il est »).
- Images · 3 pages recapturées sur 3 modifiées (8 images, mêmes variantes qu’avant : clair et sombre à 1 280 et à 390 px, clair seul pour les pages « tel qu’il est », WebP sans perte, mêmes noms) : R22.1-menu-du-cabinet-api-et-webhooks, depart-R22.1-menu-du-cabinet-api-et-webhooks, depart-R22.1-page-api-et-webhooks-du-cabinet.
- Pages retirées (api-et-webhooks.md l. 21 ; outillage.md l. 30) : `E22.1-075-tableau-de-bord-menu-api-et-webhooks.html`, `E22.2-menu-d-un-etablissement-api-et-webhooks.html`, `E22.6-102-journal-d-audit-jetons-et-api.html`, `E22.8-101-comptes-retirer-un-compte-jetons.html`, `E22.8-101-comptes-suspendre-un-compte-jetons.html`, `E22.9-075-tableau-de-bord-a-faire-jeton-et-webhook.html` : l’éditeur ne retient pas l’API publique ni ses webhooks (décision du 15/12/2026) ; ces pages restent dans le dossier, ne se suivent plus et ne se codent pas.
- Pages retirées (api-et-webhooks.md l. 21 ; outillage.md l. 30) : `E22.3-profil-aucun-jeton.html`, `E22.3-profil-vos-jetons-de-l-api.html`, `E22.4-profil-deconnecter-tous-revoquer-les-jetons.html`, `E22.5-profil-telecharger-mes-donnees-jetons.html`, `E22.7-E9.6-factures-d-achat-saisie-par-l-api.html`, `E22.7-fiche-d-une-facture-d-achat-saisie-par-l-api.html`, `EM22.1-email-jeton-qui-expire-14-jours.html`, `EM22.1-email-jeton-qui-expire-3-jours.html`, `EM22.2-email-webhook-desactive.html`, `EM22.3-email-alerte-un-jeton-a-ete-cree.html`, `EM22.4-email-jeton-revoque.html`, `N22.1-api-et-webhooks-aucun-jeton.html`, `N22.1-api-et-webhooks-compte-sans-acces.html`, `N22.1-api-et-webhooks-conditions.html`, `N22.1-api-et-webhooks-jetons.html`, `N22.1-api-et-webhooks-poste-reconnu.html`, `N22.1-api-et-webhooks-societe-suspendue.html`, `N22.1-api-et-webhooks-vue-de-l-administrateur.html`, `N22.1-api-et-webhooks-webhooks.html`, `N22.10-console-creer-un-client.html`, `N22.10-console-limite-atteinte.html` : l’éditeur ne retient pas l’API publique ni ses webhooks (décision du 15/12/2026) ; ces pages restent dans le dossier, ne se suivent plus et ne se codent pas.
- Pages retirées (api-et-webhooks.md l. 21 ; outillage.md l. 30) : `N22.10-console-lister-les-factures.html`, `N22.10-console-paiement-en-especes-refuse.html`, `N22.10-console-simuler-un-webhook.html`, `N22.2-api-et-webhooks-etablissement-aucun-jeton.html`, `N22.2-api-et-webhooks-etablissement-jetons.html`, `N22.2-api-et-webhooks-etablissement-responsable.html`, `N22.2-api-et-webhooks-etablissement-webhooks.html`, `N22.3-creer-un-jeton-administrateur-365-jours.html`, `N22.3-creer-un-jeton-aucune-case.html`, `N22.3-creer-un-jeton-cases-grisees.html`, `N22.3-creer-un-jeton-premier-jeton.html`, `N22.3-creer-un-jeton-proprietaire-sans-vente.html`, `N22.3-creer-un-jeton-refus-du-nom.html`, `N22.4-jeton-perdu.html`, `N22.4-votre-jeton-fermer-sans-copier.html`, `N22.4-votre-jeton.html`, `N22.5-fiche-d-un-jeton-actif.html`, `N22.5-fiche-d-un-jeton-expire.html`, `N22.5-fiche-d-un-jeton-pres-d-expirer.html`, `N22.5-fiche-d-un-jeton-revoque.html`, `N22.5-fiche-d-un-jeton-societe-suspendue.html`, `N22.5-jeton-introuvable.html`, `N22.6-revoquer-tous-les-jetons-rempli.html`, `N22.6-revoquer-tous-les-jetons.html`, `N22.6-revoquer-un-jeton.html`, `N22.7-adresse-avec-identifiant.html`, `N22.7-adresse-reseau-interne.html`, `N22.7-adresse-sans-https.html`, `N22.7-ajouter-une-adresse.html`, `N22.7-changer-le-secret.html`, `N22.7-le-secret-de-l-adresse.html`, `N22.7-nouveau-secret.html`, `N22.7-secret-non-copie.html` : l’éditeur ne retient pas l’API publique ni ses webhooks (décision du 15/12/2026) ; ces pages restent dans le dossier, ne se suivent plus et ne se codent pas.
- Pages retirées (api-et-webhooks.md l. 21 ; outillage.md l. 30) : `N22.8-fiche-d-une-adresse-active.html`, `N22.8-fiche-d-une-adresse-desactivee-410.html`, `N22.8-fiche-d-une-adresse-desactivee.html`, `N22.8-fiche-d-une-adresse-en-echec.html`, `N22.9-documentation-de-l-api-v1-erreurs-et-webhooks.html`, `N22.9-documentation-de-l-api-v1.html`, `R22.1-menu-du-cabinet-api-et-webhooks.html`, `R22.1-page-api-et-webhooks-du-cabinet.html` : l’éditeur ne retient pas l’API publique ni ses webhooks (décision du 15/12/2026) ; ces pages restent dans le dossier, ne se suivent plus et ne se codent pas.

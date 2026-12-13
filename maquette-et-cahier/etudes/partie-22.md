# Étude de complétude · Partie 22 · API v1 et webhooks

Faite le 13/12/2026, sans rien modifier, sur :
- la maquette de la branche `claude/sauvegarde-maquette-cahier` (commit d2f5c065, qui porte l'étude de la partie 21) ;
- les règles du dépôt au commit 8ae6d321 (parties 2 à 19 installées). Pendant l'étude est arrivé le commit 824acc6d, qui installe les règles de la partie 20 :
  - il ne change aucune décision de cette étude ;
  - il décale des lignes citées ; les numéros de lignes de l'étude sont ceux de 824acc6d, vérifiés sur chaque ancre citée ;
  - les tailles de la section 6 sont mesurées à 824acc6d.
- Les règles de la partie 21 s'écrivent encore : son étude fait foi là où les règles se taisent (option a de ses questions), dont le fichier nouveau `donnees-personnelles.md` (LR21.1), le renvoi LR21.2 et la liste fermée de LR21.3. Q16.1, Q16.2, Q17.7, Q18.2 et Q18.4 restent ouvertes : rien n'est bâti ici sur leur option a.

Le plan à 26 modules (module 22, « API v1 et webhooks », phase 3.11, lot L81) est lu sur la branche `claude/sauvegarde-modules-etapes` (commit 4b7c5f4d), qui seule le porte. C'est le cas aussi :
- de ses tables `jetons_api`, `autorisations_jetons_api`, `adresses_webhooks`, `envois_webhooks` et, pour le module 23, `connexions_integrations` ;
- de ses questions à l'éditeur QE3 (l. 3892, API v1 et webhooks), QE5 (aucun outil nommé) et QE9 (l. 3898, événements) ;
- de son nettoyage du `cahier/2` (`echanges_interfaces` reçoit `api_v1` et `webhooks`, S111) ;
- de DP1 (RGPD, art. 28, § 3, a), qui n'est pas dans le `cahier/4` courant, comme l'étude 21 l'a noté.

Le `cahier/2` courant (249 fichiers au commit 4fe54df5 de la maquette) n'a aucune des quatre tables du module, ni table des appels de l'API. Sa table `echanges_interfaces` ne connaît pas `api_v1` ni `webhooks`.

Lu pour l'étude :

- `CLAUDE.md`.
- Les règles :
  - en entier : `isolation-et-lectures.md`, `isolation-cabinets.md`, `cabinets.md`, `equipe-du-cabinet.md`, `developpement.md`, `connexion-et-securite.md`, `comptes-et-equipe.md`, `nouveau-piliqi.md` (l. 1 à 60) ;
  - par passages : `paiements-et-avoirs.md` (l. 16, 30, 35, 38, 88 à 105), `caisse-et-clotures.md` (l. 14 à 66, 107 à 138), `societe-et-etablissements.md` (l. 18 à 26), `emails-audit-fichiers.md` (l. 34 à 73, 88 à 108), `ecrans.md` (l. 12 à 67), `outillage.md` (l. 20 à 40), `organisation-du-travail.md` (l. 28 à 32), `facture-electronique.md` (l. 17 à 26, 54 à 68) ;
  - par recherche de « API », « webhook » et « OAuth » dans tout `.claude/rules/` : `achats-et-stock.md` (l. 25, 46, 48), `catalogue.md` (l. 68 et 69), `documents-de-vente.md` (l. 131), `emails-audit-fichiers.md` (l. 73), `inscription-et-verification.md` (l. 25), `organisation-du-travail.md` (l. 30), `outillage.md` (l. 28) ; `devis.md`, `charges-et-tva.md`, `comptabilite.md` et `tableau-de-bord.md` ne nomment ni l'API ni les webhooks et n'ont pas été lus plus loin ;
  - `laravel-boost/laravel-boost.md` : « Eloquent API Resources and API versioning ».
- La feuille de route : étape 10 (« API v1 (jetons, ressources, Form Requests, limitation de débit, pagination) et webhooks »), étape 15 (ASVS 5.0.0, niveau 2), « Factures d'achat (saisie, API) », cochée.
- Le plan à 26 modules : le module 22 en entier (l. 3436 à 3503 : objet, étape 0, tables, nettoyage, déclencheurs, gestes, services simulés, données fictives, « Écrans à créer », corrections, règles à réécrire, tests) ; QE3, QE5, QE9 ; le module 23 pour ce que le 22 lui doit (`connexions_integrations`, `Services.outilComptable.recevoir`).
- Le `cahier/2` de la branche : `jetons_api`, `autorisations_jetons_api`, `adresses_webhooks`, `envois_webhooks`, `connexions_integrations`. Le `cahier/2` courant : `echanges_interfaces`, `actions_traitees`, `actions_traitees_de_la_societe`, et la liste des 249 fichiers.
- `cahier/1` : § 30 (l. 1329 et 1331, « API publique de Piliqi | Intégrations de partenaires | REST, webhooks, OAuth 2.0 | Entrant et sortant | P2 »), « Chaque interface journalise ses échanges », ENF-08 à ENF-16.
- `cahier/4` : aucune entrée ne nomme l'API ni les webhooks ; lues pour leurs liens : S17 (l. 397, attestation), D1 (l. 853, caisse sécurisée), R8 (l. 2286, double authentification), R17 (l. 2632, paiement en ligne), R27 (l. 2938, violation), R40 (l. 3423, tolérance de l'établissement de crédit).
- `cahier/5` : L81 (l. 2445 à 2463), L82, la liste des services (l. 3226).
- `PARTIES-ET-ECRANS.md` : la partie 22 n'a aucun écran rangé.
- `cahier/9-site-public/pages-legales.md` : CG1 à CG13 ; `pages-de-presentation.md` (aucune mention de l'API publique).
- Les études :
  - 19, 20 et 21 : comme modèles, 21 presque en entier (sauf les corps de D2 à D9) ;
  - 2 : l'audit de l'étape 15 selon l'ASVS 5.0.0, niveau 2 ;
  - 4 : Q4, option c (« L'import, et une API qui crée les fiches ») ;
  - 9 : E9.6, l'origine « Récupérée automatiquement (API) » d'un achat ;
  - 20 : l. 81 (aucune pièce jointe pour un achat reçu par l'API ou la plateforme) ;
  - 6, 11, 13, 14 et 15 : aucune mention de l'API ni des webhooks.
- Le code existant (`/home/user/piliqiediteur`, commit 8ae6d321) :
  - `routes/` : `web.php` et `demonstration.php`, aucune `api.php` ; aucun contrôleur ni ressource d'API ; Sanctum retiré (`OutillageTest::test_aucune_route_d_un_paquet_retire_n_est_exposee`) ;
  - `app/Domain/Achats/Enums/SourceFactureAchat.php` (`Api`, « Récupérée automatiquement (API) »), `SourceAvoirFournisseur::Api`, `app/Domain/Facturation/Enums/OrigineDesAchats.php` (`ReceptionAutomatique`, « par l'API, puis par la plateforme agréée ») ;
  - `tests/Feature/Achats/AchatsRecusParLApiChezLesFournisseursDeLaSocieteTest.php` ;
  - l'usage de `RateLimiter` (`CreerMagasin`, `InscriptionSociete`, `throttle:10,1`).
- Le code de la maquette : `app-fin2.js` (l. 140 à 166, menu de l'espace de la société), `app-etab.js` (l. 130 à 132, l. 272 à 300, menu d'un établissement), `app-etab2.js` (l. 211, 304, 346), `app-listes.js` (l. 428), `app-compta.js` (l. 143, 225, 321), `app-zip.js` (l. 305 à 365) ; aucun geste de jeton, d'adresse ni d'envoi dans `maquette/demo/*.js`.
- Les images :
  - vues : `modeles/ecrans/societe/100-identite-et-parametres-fiscaux.webp`, `102-journal-d-audit.webp` ; `modeles/ecrans/etablissement/022-coordonnees-etablissement-mtr.webp` ; `en-cours/images-module-2b/P1-profil-proprietaire-v2-clair-1280.webp` ; `en-cours/images-module-09/E9.6-factures-d-achat-origine-clair-1280.webp` ; `modeles/ecrans/cabinet/212-identite-du-cabinet.webp` ;
  - par leur LISEZMOI seulement : P9, P15, P16 et EM10 à EM10e du module 2b.
  - non ouvertes, citées seulement comme image « Tel qu'il est » : `modeles/ecrans/etablissement/001-tableau-de-bord-etablissement-mtr.webp`, `024-postes-reconnus-etablissement-mtr.webp` ; `modeles/ecrans/societe/075-bonjour-j-morel.webp` (vue par l'étude 21), `101-comptes-et-roles.webp`.
- Les textes de droit et les normes de la section 8, lus le 13/12/2026, chacun avec ce qui n'en est lu qu'en résumé.

Décisions de l'éditeur appliquées :

- Écrans :
  - les écrans de la société et des établissements tirés de la maquette unique se gardent tels quels, complétés seulement de ce qu'une règle exige, à leur style, sans rien retirer ni changer d'autre (13/12/2026) ;
  - les écrans de l'espace du cabinet se modernisent (10/12/2026, confirmée le 13/12/2026) ;
  - les écrans nouveaux se dessinent au style nouveau de `ecrans.md` (09/12/2026) ; chaque image est acceptée sauf refus de l'éditeur (13/12/2026) ;
  - un écran existant complété donne son image « Tel qu'il est » et la liste précise de ce qui change (13/12/2026).
- PILIQI ne fait aucune opération de banque (12/12/2026) : ni l'API ni un webhook ne déclenchent un paiement, un remboursement ni un virement.
- Le cabinet lié et l'expert-comptable déclaré ont les mêmes droits ; seule la place change (12/12/2026). La section 2.1 le dit geste par geste.
- On dit « établissement », jamais « magasin » (07/12/2026), y compris dans les noms des ressources, des événements et de la documentation de l'API.
- L'isolation des établissements est stricte.
- L'éditeur n'a jamais à répondre : chaque question porte une option a recommandée, la plus sûre, qui s'applique sans réponse. Elle ne remplace jamais une décision écrite : Q22.1, qui touche `outillage.md`, l. 28, reste ouverte (13/12/2026).

Repères utilisés :

- M22.1 à M22.35 : manques.
- D1 à D6 : décisions de droit de cette étude, à numéroter dans `cahier/4` par le coordinateur.
- Q22.1 à Q22.7 : questions à l'éditeur.
- Écrans :
  - E22.1 à E22.9 : écrans existants de la société, des établissements ou d'une étude acceptée, complétés ;
  - R22.1 : écran du cabinet, à moderniser ;
  - N22.1 à N22.10 : écrans nouveaux ;
  - F22.1 à F22.3 : défauts ;
  - EM22.1 à EM22.4 : e-mails.
- IL22.1 à IL22.5 : lignes d'isolation à écrire ; LR22.1 à LR22.8 : lignes de règle à écrire.
- C22.1 à C22.8 : contradictions.
- [S1] à [S18] : sources (section 8).
- PC22.n, CG22.n et CT22.n : phrases pour les pages légales (section 9).
- Repères d'autres textes : « cahier/4 · R40 » est une entrée existante ; « D4 de l'étude de la partie 21 » est un repère d'une autre étude ; « QE3 du plan » est une question de la branche, qui n'est pas dans le `cahier/4` courant.

Vocabulaire :

- Le « jeton » est le jeton de l'API : une chaîne secrète, montrée une fois, qui fait agir un outil au nom d'un compte. Il ne se confond pas avec le « jeton de la demande » des demandes répétées (`paiements-et-avoirs.md`, l. 88), que l'API reçoit dans l'en-tête `Idempotency-Key`.
- L'« uuid public » du jeton est la partie du jeton qui désigne sa ligne ; le « secret » est l'autre partie, dont PILIQI ne garde que l'empreinte. Forme proposée : `pq1_<uuid public>_<secret>`.
- La « portée » d'un jeton ou d'une adresse est la société entière ou un seul établissement.
- Les « cases » d'un jeton sont, par ressource, « Lire » et « Écrire ».
- L'« outil » est le logiciel tiers que la société branche par l'API : site de vente en ligne, logiciel de gestion, tableur, outil d'un prestataire.
- Une « adresse » est l'adresse de webhook où PILIQI envoie les événements ; un « envoi » est la livraison d'un événement à une adresse, avec ses essais.
- Le « journal des appels » est la liste des appels d'un jeton ; le « journal des envois », celle des envois d'une adresse.

Ce que couvre la partie 22, et où c'est défini :

| Sujet | Définition lue | Ce qu'elle en dit |
|---|---|---|
| Accord de l'éditeur | `outillage.md`, l. 28 ; plan, QE3 ; `cahier/5`, L81 (« Entrée ») ; feuille de route, étape 10 | L'API publique, ses webhooks et OAuth 2.0 se soumettent à l'éditeur avant le code ; l'étape 10 les met au plan |
| Jetons | Plan, module 22 (objet, `jetons_api`, `autorisations_jetons_api`, déclencheurs) | Un jeton agit au nom de son compte, dans une portée, avec ses cases, un an au plus ; rien dans les règles |
| Ressources | Plan, QE3 ; consigne de l'étude | Lecture des ressources du module ; écriture par les gestes de l'écran ; rien sur la caisse ni sur les autres ressources |
| Forme de l'API | Plan, geste `api.appeler` ; feuille de route, étape 10 ; `laravel-boost.md` | `/api/v1`, curseur de 100 lignes, 60 appels par minute, `Idempotency-Key` ; ni erreurs, ni filtres, ni versions |
| Demandes répétées | `paiements-et-avoirs.md`, l. 88 à 105 ; plan, nettoyage de `actions_traitees` | Le jeton de la demande est l'en-tête `Idempotency-Key`, `user_id` le compte du jeton |
| Webhooks | Plan, `adresses_webhooks`, `envois_webhooks`, service simulé ; QE9 | Adresse `https://`, secret chiffré, essais, désactivation après dix échecs ; rien sur la rotation ni sur les adresses internes |
| Journaux | `emails-audit-fichiers.md`, l. 35 à 43 ; `cahier/1`, § 30 ; plan, S111 | Journal d'audit au propriétaire ; journal à part des interfaces ; aucune table des appels |
| Écrans à créer | Plan, « Écrans à créer » ; `PARTIES-ET-ECRANS.md` (aucun écran rangé) | « API et webhooks » dans l'espace de la société et dans les paramètres d'un établissement ; la documentation de l'API v1 |

## 1. En bref

- **Rien n'existe encore de l'API publique ; l'accord de l'éditeur manque.**
  - Ce qui existe :
    - le code n'a ni `routes/api.php`, ni contrôleur d'API ; Sanctum est retiré ;
    - l'origine « API » d'un achat n'est qu'une étiquette, qui désigne en fait la plateforme agréée (F22.1, F22.2) ;
    - les règles tiennent déjà tout ce que l'API doit reprendre : l'uuid seul, les demandes répétées liées au contenu, la caisse sécurisée, la plateforme agréée, le journal d'audit, les alertes de sécurité.
  - Ce qui manque :
    - l'accord de l'éditeur, que `outillage.md`, l. 28, exige avant le code (Q22.1, ouverte) ;
    - une règle du jeton, de l'API, des webhooks et de leurs journaux : un fichier nouveau `api-et-webhooks.md` (LR22.1) ;
    - tous les écrans de la partie.
  - Le plan (module 22) est repris, corrigé sur sept points : l'unicité de l'empreinte (C22.2), le responsable (C22.6), la limite de toute la société (C22.7), les essais (C22.5), `echanges_interfaces` (C22.3), la table des appels qui manque, le secret précédent d'une adresse.
- **Manques : 35** (section 3) :
  - 21 de droit ;
  - 10 besoins des professionnels ;
  - 1 d'écrans et d'états, avec le tableau des treize états ;
  - 1 d'isolation, qui couvre cinq lectures nouvelles ;
  - 1 de vitesse, avec son tableau ;
  - 1 pour le lot du code : cinq tables, dont `appels_api`, nouvelle.
- **Six décisions de droit (section 4)** :
  - D1 : un jeton agit au nom de son compte, dans une portée, avec ses cases, relues à chaque appel ; 30 à 365 jours ; montré une fois ; uuid public et empreinte, sans unicité nouvelle. Sources : RGPD, art. 28 et 32 [S1] ; CNIL [S7] ; OWASP [S9].
  - D2 : la caisse ne passe pas par l'API (aucun ticket, aucune espèce, aucune clôture) ; un site de vente en ligne crée des factures et note leurs paiements hors espèces ; PILIQI ne garantit pas ses obligations propres. Sources : CGI, art. 286, I, 3° bis [S2] ; BOI-TVA-DECLA-30-10-30, § 35, 37, 40 et 280 [S4].
  - D3 : une facture ou un achat de l'API suit les règles de l'écran ; la facture part par la plateforme agréée ; l'achat se lit « Saisie par l'API ». Sources : CGI, art. 289 [S2] ; ann. II, art. 242 nonies A [S3].
  - D4 : l'API ne rend que les champs de l'écran ; le webhook ne porte que des uuid ; appels gardés un an, sans corps ; envois, trente jours. Sources : RGPD, art. 5 et 25 [S1] ; CNIL [S6], [S7].
  - D5 : webhook en HTTPS, aucune adresse interne, aucune redirection, HMAC-SHA256, double signature 24 heures au changement du secret. Sources : RGPD, art. 32 [S1] ; OWASP API7 [S9] ; ANSSI, R9 [S11] ; Standard Webhooks [S16].
  - D6 : la société répond de l'outil qu'elle branche ; une version se retire après douze mois de préavis. Sources : RGPD, art. 28 [S1] ; [S8] ; [S18].
- **Sept questions (section 5), option a par défaut** :
  - Q22.1 : l'API v1 et ses webhooks, sans OAuth 2.0 ; **reste ouverte** (décision écrite de `outillage.md`) : l'option a vaut pour les images, le code attend l'accord.
  - Q22.2 : créent un jeton ou une adresse le propriétaire et l'administrateur dans sa portée, jamais le responsable.
  - Q22.3 : le journal des appels et celui des envois se lisent par leur créateur et par le propriétaire.
  - Q22.4 : une société suspendue ou résiliée arrête son API et ses webhooks jusqu'à la levée.
  - Q22.5 : ni le cabinet lié ni l'expert-comptable déclaré n'ont de jeton sur la société cliente.
  - Q22.6 : documentation OpenAPI publique, essai dans la démonstration publique.
  - Q22.7 : les douze événements de QE9, et l'essai.
- **Écrans (section 6)** :
  - à compléter : E22.1 à E22.9 (menus de la société et d'un établissement, profil P1 et P9, P15, P16, journal d'audit 102, E9.6, comptes et rôles 101, « À faire ») ; images vues : 102, 100, 022, P1, E9.6 ;
  - à moderniser : R22.1 (menu de l'espace du cabinet) ;
  - nouveaux : N22.1 à N22.10 (page « API et webhooks » de la société et d'un établissement, création, jeton montré une fois, fiche d'un jeton, révocation, adresse, fiche d'une adresse, documentation publique, console de la démonstration) ;
  - e-mails : EM22.1 à EM22.4 ;
  - défauts : F22.1 (« Récupérée par API » pour une facture reçue par la plateforme), F22.2 (le même dans le code), F22.3 (plan).
- **Contradictions : 8** (section 7), dont C22.1 (`outillage.md` contre l'étape 10 de la feuille de route) et C22.2 (l'unicité de l'empreinte contre le protocole, point 2).
- **Parité** : le cabinet lié et l'expert-comptable déclaré n'ont, l'un comme l'autre, aucun accès par jeton à la société cliente ; un cabinet a des jetons sur sa propre société (2.1).
- **Isolation** : cinq lectures hors portée nouvelles (IL22.1 à IL22.5), toutes dans `api-et-webhooks.md` ; un jeton de la société agit dans un établissement à la fois ; 403 avant toute recherche, 404 identique ; aucune limite ne montre l'activité d'un autre établissement.
- **Vitesse** : listes par curseur, 100 lignes au plus, sur des index (etablissement_id, cree_le, uuid) et (etablissement_id, modifie_le, uuid) à ajouter ; journal des appels partitionné par mois ; webhooks en file d'attente.
- **Taille des règles** : le fichier nouveau fait 10 152 caractères ; `isolation-et-lectures.md` passe à 39 433 avec LR21.2 et LR22.2 ; aucun fichier ne dépasse 40 000.
- **Incertain** :
  - l'art. L. 216-40 du CIBS n'est lu qu'à travers `caisse-et-clotures.md` ;
  - l'ASVS 5.0.0 n'est lu qu'au chapitre V4 ; les chapitres V6, V8, V9 et V16 sont à relire à l'étape 15 ;
  - les en-têtes `RateLimit` et `Idempotency-Key` viennent d'Internet-Drafts, pas de RFC : leur forme peut changer avant le lot ;
  - le passage de la caisse au CIBS au 01/01/2027 et l'acceptation par un professionnel des points de D2.

## 2. Ce qui est complet

### 2.1 Où chacun lit et agit : le cabinet lié et l'expert-comptable déclaré, geste par geste

Les deux ont les mêmes droits ; seule leur place change (décision de l'éditeur du 12/12/2026). Pour l'API, la règle commune est la même des deux côtés : aucun accès par jeton à la société cliente (Q22.5 a).

| Geste | Cabinet lié : où | Expert-comptable déclaré : où | Condition | Règle | Maquette | Écart |
|---|---|---|---|---|---|---|
| Créer un jeton ou une adresse sur la société cliente | Nulle part | Nulle part | Q22.5 a | `cabinets.md`, l. 23, 62 et 84 ; `comptes-et-equipe.md`, l. 48 ; plan, déclencheur `jetons_api_compte_qui_ouvre_sa_portee` | Rien | Aucun, une fois LR22.1 écrite |
| Lire par l'API ce que ses huit cases ouvrent | Nulle part en v1 ; il lit dans « Ventes et achats » du dossier | Nulle part en v1 ; il lit dans « Ventes et achats » de l'espace de la société | Q22.5 a | `isolation-cabinets.md`, l. 23 à 26 : ces lectures ne s'ouvrent qu'à l'écran | Rien | M22.20, Q22.5 |
| Voir les jetons, les adresses et leurs journaux de la société cliente | Nulle part | Nulle part | Ils ne voient pas le journal d'audit | `cabinets.md`, l. 19 et 101 | Rien | Aucun |
| Voir qu'une pièce vient de l'API | « Ventes et achats » du dossier : l'origine « Saisie par l'API » d'une facture d'achat, comme « Reçue par la plateforme agréée » | « Ventes et achats » de l'espace de la société, de même | Case « Factures d'achat : voir » | `cabinets.md`, l. 25 et 31 | E9.6 n'a que l'origine de la plateforme (F22.1) | E22.7 |
| Voir l'auteur d'une pièce faite par l'API | Le nom tel qu'il est écrit sur la pièce ; jamais le nom du jeton | De même | — | `cabinets.md`, l. 19 | Rien | Aucun : « par l'API (jeton « … ») » reste au journal de la société |
| Avoir des jetons sur son propre cabinet | Espace du cabinet, pour sa société et ses établissements, sans ses dossiers (R22.1) | Sans objet : son cabinet n'a pas d'espace dans PILIQI | Le cabinet est une société (`cabinets.md`, l. 45) | LR22.1 | Rien | R22.1 |
| Recevoir un webhook d'un client | Jamais | Jamais | Q22.5 a | LR22.1 | Rien | Aucun |

### 2.2 Ce que les règles tiennent déjà, et ce que la maquette en montre

| Point | Règle | Maquette | Ce qui manque |
|---|---|---|---|
| Aucun `id` ne sort ; tout se désigne par uuid ; les colonnes secrètes et les jetons ne sortent jamais | `isolation-et-lectures.md`, l. 22 | Sans objet | Le dire de l'API, des en-têtes, des curseurs et des corps des webhooks (D4, LR22.1) |
| « Introuvable » identique, qu'une donnée manque ou soit ailleurs | `ecrans.md` (« Page introuvable. ») ; CLAUDE.md, « Produit » | Sans objet | La forme pour l'API : 404 « Introuvable. », 403 contrôlé avant la recherche (D1, M22.17) |
| Demandes répétées, jeton lié au contenu, rejeu soumis aux mêmes contrôles | `paiements-et-avoirs.md`, l. 88 à 105 | Sans objet | L'en-tête `Idempotency-Key`, sa forme et ses codes (LR22.4) ; la création d'une fiche, sans jeton à l'écran, en reçoit un par l'API |
| Deux lignes du même produit refusées « quel que soit l'écran ou l'API » | `achats-et-stock.md`, l. 46 ; `documents-de-vente.md`, l. 131 | Sans objet | Rien : l'API passe par le même geste |
| Une référence produit « reçue par l'API » | `catalogue.md`, l. 68 et 69 | Sans objet | Rien : la règle vaut aussi pour l'API v1 |
| Une pièce reçue est contrôlée « à l'écran ou par l'API » | `emails-audit-fichiers.md`, l. 73 | Sans objet | Rien : la pièce du fournisseur envoyée par l'API passe par les mêmes contrôles (D3) |
| Une facture d'achat saisie porte la pièce du fournisseur | `achats-et-stock.md`, l. 25 | E9.6 | L'origine « Saisie par l'API » (D3, C22.4, F22.1) |
| Caisse sécurisée partout, pas de vente hors ligne, vendeur autorisé | `caisse-et-clotures.md`, l. 17, 28 ; `comptes-et-equipe.md`, l. 85 et 86 | Sans objet | Que la caisse ne passe pas par l'API (D2) |
| Émission par la plateforme agréée | `facture-electronique.md`, l. 17 à 26 | Sans objet | Qu'une facture émise par l'API part par la même plateforme (D3) |
| Journal d'audit, au propriétaire seul | `emails-audit-fichiers.md`, l. 35 et 36 ; `comptes-et-equipe.md`, l. 89 | 102 | Ce que l'API y inscrit, et où se lisent les journaux des appels et des envois (D4, Q22.3) |
| Journal à part des interfaces | `emails-audit-fichiers.md`, l. 40 | Sans objet | Que l'API et les webhooks ont leurs journaux (C22.3, LR22.7) |
| Lecture seule d'une société suspendue, fermée, résiliée, révoquée | `societe-et-etablissements.md`, l. 18 à 20 | Bandeaux | Le sort des jetons et des adresses (D1, Q22.4) |
| La suspension ou le retrait d'un compte ferme ses sessions | `comptes-et-equipe.md`, l. 79 | 101 | Qu'il révoque ses jetons (LR22.6) |
| Double authentification obligatoire au propriétaire et aux administrateurs, redemandée pour certains gestes | `connexion-et-securite.md`, l. 32 à 41 | P1 | La redemander pour créer un jeton ou une adresse (D1) |
| Alertes de sécurité par e-mail | `connexion-et-securite.md`, l. 43 | EM10 à EM10e | L'alerte d'un jeton créé (LR22.5, EM22.3) |
| Aucun secret dans le code ni dans les journaux ; cache dans sa société | `developpement.md`, l. 104 à 106 | Sans objet | Le jeton, le secret d'une adresse et les en-têtes `Authorization` jamais journalisés (D4) |
| Procédure d'une violation de données | `developpement.md`, l. 118 | EM11 (module 2b) | La révocation des jetons et la désactivation des adresses par l'éditeur (IL22.5) |
| Un service extérieur se soumet à l'éditeur avant le code | `outillage.md`, l. 26 et 28 | Sans objet | L'accord sur l'API v1 (Q22.1, C22.1) |
| Treize questions avant de finir une fonctionnalité, dont « faut-il une API ? » | `organisation-du-travail.md`, l. 30 | Sans objet | Rien : la partie 22 y répond pour la v1 |

## 3. Ce qui manque

### 3.1 Le droit

**L'accord et le périmètre**

- **M22.1 · L'accord de l'éditeur manque.** `outillage.md`, l. 28, soumet « API publique REST avec webhooks et OAuth 2.0 » à l'éditeur avant le code, et laisse un service non accepté « simulé seulement dans la maquette ». La feuille de route met pourtant l'API v1 et les webhooks à l'étape 10, et `cahier/5` (L81) attend cet accord en « Entrée ». → Q22.1 (reste ouverte), C22.1.
- **M22.2 · Aucune règle ne dit ce qu'est un jeton** : au nom de qui il agit, dans quelle portée, avec quelles cases, combien de temps, ce que PILIQI en garde. Le plan le dit dans ses tables, pas dans une règle. → D1, LR22.1.
- **M22.3 · L'unicité de l'empreinte dans tout le logiciel** que pose le plan (`jetons_api`, unique sur `empreinte_du_jeton_api`) ajoute une unicité voulue dans tout le logiciel, hors de la liste fermée du point 2 du protocole (SIREN, SIRET réservé, identifiant de connexion, adresse e-mail de connexion d'un propriétaire). → D1 (uuid public et secret), C22.2.
- **M22.4 · Rien ne dit qui crée un jeton ni une adresse.** Le plan les ouvre au propriétaire, à l'administrateur de la portée et au responsable de l'établissement ; la double authentification n'est obligatoire qu'aux deux premiers (`connexion-et-securite.md`, l. 32). → Q22.2, D1, C22.6.
- **M22.5 · La double authentification n'est pas redemandée pour créer un jeton**, geste qui ouvre un accès durable, ni le poste reconnu exclu. → D1.
- **M22.6 · Le sort des jetons et des adresses aux états de la société, de l'établissement et du compte n'est dit nulle part** : suspension, résiliation, révocation, départ de la société ; fermeture et cession d'un établissement ; suspension, retrait, perte de portée et transmission de la propriété d'un compte. → D1, Q22.4, LR22.6.

**La caisse et les ventes**

- **M22.7 · Une vente de caisse par l'API n'est pas tranchée.** Un ticket est fait à une caisse ouverte, par un compte autorisé à vendre (`comptes-et-equipe.md`, l. 85 et 86), sans vente hors ligne (`caisse-et-clotures.md`, l. 28) ; un logiciel qui enregistre lui-même des règlements de particuliers doit avoir sa propre attestation ou son certificat [S4, § 280]. → D2.
- **M22.8 · Le cas d'un site de vente en ligne n'est pas dit** : ses ventes ne passent par aucune caisse ; il peut relever de la tolérance de l'établissement de crédit [S4, § 35 et 37 ; cahier/4 · R40], que PILIQI ne peut ni vérifier ni garantir. → D2.
- **M22.9 · Les espèces par l'API ne sont pas exclues.** Une somme en espèces se compte dans une caisse ouverte et sa clôture (`caisse-et-clotures.md`). → D2.

**Les factures et les achats**

- **M22.10 · Rien ne dit qu'une facture créée par l'API suit les mêmes règles** que celle de l'écran : mentions [S3], numérotation de l'établissement, émission par la plateforme agréée [S2, art. 289 ; `facture-electronique.md`, l. 17], aucun changement après l'émission. → D3.
- **M22.11 · L'origine « API » d'un achat a deux sens.** Dans la maquette, `src:'api'` est une facture électronique reçue par la plateforme (`app-compta.js`, l. 143 et 321 ; `app-zip.js`, l. 305) ; l'écran l'appelle pourtant « Récupérée automatiquement (API) » (`app-etab2.js`, l. 304) ou « Récupérée par API » (`app-listes.js`, l. 428 ; image E9.6). Le code existant dit « par l'API, puis par la plateforme agréée » (`OrigineDesAchats`). Un achat saisi par l'API v1 est une saisie du compte, qui doit la pièce du fournisseur (`achats-et-stock.md`, l. 25). → D3, C22.4, F22.1.

**Les données des personnes et les journaux**

- **M22.12 · Ce que l'API rend des personnes n'est pas borné** : identité du vendeur du livre de police, pièce d'identité, adresses IP, données de paie, données des comptes. → D4.
- **M22.13 · Le contenu des webhooks n'est pas réduit** : le plan garde un corps `jsonb` sans en dire le contenu. → D4.
- **M22.14 · Le journal des appels manque** (aucune table au plan ni au cahier 2), avec son contenu, sa durée et ses lecteurs ; le journal d'audit est au propriétaire seul (`emails-audit-fichiers.md`, l. 36). → D4, Q22.3.
- **M22.15 · Les envois des webhooks, gardés trente jours au plan (RP3 de l'étude 21), manquent à la liste fermée des effacements** (`caisse-et-clotures.md`, l. 114 à 134), comme le journal des appels. → D4, LR22.3.

**La sécurité**

- **M22.16 · Rien ne protège contre les requêtes vers des adresses internes** (OWASP API7 [S9]) : la contrainte `substr(url,1,8)='https://'` du plan ne suffit pas ; ni les redirections ni la résolution du nom ne sont dites. → D5.
- **M22.17 · La signature et le changement du secret d'une adresse ne sont pas dits** : le plan chiffre un secret, sans secret précédent ni double signature [S16]. → D5.
- **M22.18 · Les réponses de l'API ne sont pas dites** : 401 unique, 403 avant la recherche, 404 identique [S12, § 15.5.4], 429 et `Retry-After` [S13], limites qui ne révèlent pas les autres établissements. → D1, LR22.1, C22.7.
- **M22.19 · La documentation publique, le bac à sable, les versions et leur retrait** ne sont pas dits [S7, § 5.1 et 5.2 ; S8 ; S9, API9]. → Q22.6, D6.
- **M22.20 · Le cabinet lié et l'expert-comptable déclaré** : un jeton sur la société cliente n'est ni permis ni refusé par une règle ; `isolation-cabinets.md` n'ouvre leurs lectures qu'à l'écran. → Q22.5.

**Le contrat**

- **M22.21 · Les conditions d'utilisation de l'API manquent** : qui répond de l'outil branché, ce que PILIQI fait sur l'instruction de la société [S1, art. 28, § 3, a], la garde du jeton, les limites, la suspension pour abus, le préavis d'une version retirée. → D6, section 9.

### 3.2 Les besoins des professionnels

- **Le propriétaire**
  - **M22.22** · Voir sur une page tous les jetons et toutes les adresses de sa société, de toutes les portées, et les révoquer ou les désactiver, un par un ou d'un geste après une fuite (« Révoquer tous les jetons »). → N22.1, N22.6.
  - **M22.23** · Être prévenu d'un jeton qui expire, d'une adresse désactivée, d'un jeton créé sur son compte. → EM22.1 à EM22.3.
- **Le gérant (administrateur d'un établissement)**
  - **M22.24** · Créer, pour son établissement, le jeton de son site ou de son outil, et lire ses appels quand quelque chose ne marche pas. → N22.2, N22.5, Q22.2, Q22.3.
- **Le développeur ou le prestataire de la société**
  - **M22.25** · Une documentation complète et publique : ressources, champs, erreurs en français avec leur code, en-têtes de limite, pagination, clé d'idempotence, signature des webhooks, exemples. → N22.9, Q22.6.
  - **M22.26** · Se resynchroniser après une panne : un filtre « modifié depuis » sur chaque liste, et un ordre stable, les événements perdus pendant une désactivation ne revenant pas. → LR22.1, 3.5.
  - **M22.27** · Essayer une adresse, renvoyer un envoi, changer le secret sans coupure. → N22.8.
  - **M22.28** · Ne jamais recevoir le jeton par un autre chemin que l'écran : PILIQI le montre une fois au compte qui le crée, qui le remet lui-même au prestataire ; PILIQI n'envoie jamais un jeton par e-mail. → D1, CG22.2.
- **Le comptable, l'expert-comptable déclaré, le cabinet lié**
  - **M22.29** · Distinguer, dans « Ventes et achats », un achat saisi par l'API d'un achat reçu par la plateforme agréée. → D3, E22.7.
  - **M22.30** · Un cabinet, société comme une autre, peut vouloir brancher son propre outil sur ses factures d'honoraires. → R22.1.
- **L'éditeur**
  - **M22.31** · Arrêter un abus sans montrer qu'un plafond existe pour tout le logiciel, et révoquer les jetons d'une société touchée par une violation. → LR22.1, IL22.4, IL22.5.

### 3.3 Les écrans et leurs états

- **M22.32 · Aucun écran de la partie n'existe** (`PARTIES-ET-ECRANS.md`, partie 22 : zéro). Les états à dessiner :

| État | Où | Ce qui manque |
|---|---|---|
| Aucune intégration | N22.1, N22.2 | État vide : « Aucun jeton ni webhook. Un jeton permet à un outil (site de vente, logiciel de gestion) de lire ou d'écrire dans PILIQI à votre nom. » |
| Jeton actif | N22.1, N22.5 | Pastille « Actif », expiration, dernière utilisation |
| Jeton près d'expirer | N22.1, N22.5, « À faire », EM22.1 | Pastille « Expire le JJ/MM/AAAA », à 14 jours ; « Créer un jeton pour le remplacer » |
| Jeton expiré | N22.5 | « Expiré le JJ/MM/AAAA » ; plus aucun appel ; lecture du journal des appels |
| Jeton révoqué | N22.5 | « Révoqué le JJ/MM/AAAA par [nom] » ou « Révoqué : [motif] » (compte retiré, établissement fermé, procédure de l'éditeur) |
| Jeton suspendu avec la société | N22.1, N22.5 | Bandeau « La société est suspendue : l'API et les webhooks sont arrêtés jusqu'à la levée. » (Q22.4 a) |
| Limite atteinte | N22.5 | « Limite atteinte [n] fois aujourd'hui », avec la dernière heure ; l'outil reçoit 429 |
| Webhook actif | N22.1, N22.8 | Pastille « Actif », dernier envoi réussi |
| Webhook en échec | N22.8 | « En échec depuis HH:MM : [n] essais manqués de suite » |
| Webhook désactivé | N22.8, « À faire », EM22.2 | « Désactivé le JJ/MM/AAAA : échecs répétés » ou « … : l'adresse a répondu 410 » ou « … par [nom] » ; « Réactiver » |
| Envoi réussi | N22.8 | « Réussi », code, durée |
| Envoi en nouvel essai | N22.8 | « Nouvel essai à HH:MM (essai [n] sur 7) » |
| Envoi abandonné | N22.8 | « Abandonné après 7 essais » ; « Renvoyer » tant qu'il a moins de 30 jours |

### 3.4 L'isolation

- **M22.33 · Cinq lectures hors portée nouvelles, et des choix qui ne révèlent rien des autres :**
  - l'authentification par jeton lit sa ligne avant toute portée (IL22.1), sur le modèle du lien d'un devis et du lien du compte de l'expert-comptable (`isolation-et-lectures.md`, l. 62 et 63) ;
  - la file des envois et les échéances des jetons lisent dans tout le logiciel (IL22.2, IL22.3) ;
  - le plafond contre les abus ne lit aucune société (IL22.4) ;
  - la procédure d'une violation désactive les accès d'une seule société (IL22.5) ;
  - les effacements passent par la fonction unique de l'étude 21 (IL21.4), une portée à la fois : aucune ligne nouvelle.
- Choix qui ne révèlent rien :
  - un jeton de la société agit dans un établissement de sa portée à la fois, désigné dans l'adresse (`/api/v1/etablissements/{uuid}/factures`) : aucune liste ne mêle deux établissements, et la liste des établissements de la portée est celle de l'espace d'administration (`isolation-et-lectures.md`, l. 48) ;
  - la limite d'un jeton d'un établissement ne compte que les jetons de cet établissement ; celle de la société, que les jetons de la société ; aucun en-tête ne montre un compte de toute la société à un jeton d'un établissement (C22.7) ;
  - 403 se décide sur la case, avant toute recherche : il ne dit jamais qu'une ligne existe ailleurs ; une ligne d'un autre établissement ou d'une autre société rend 404 « Introuvable. » ;
  - une même adresse saisie par deux sociétés fait deux adresses sans lien, deux secrets ; aucune unicité d'adresse hors de la portée ;
  - un événement ne part que vers les adresses de son établissement et celles de la société dont le compte voit cet établissement ;
  - la documentation publique ne porte que des données fictives de la démonstration.

### 3.5 La vitesse

- **M22.34 · Les index et les tables de la vitesse** :

| Ce que l'écran ou l'API montre | Où | Table ou index lu | Écrit quand | Au cahier 2 |
|---|---|---|---|---|
| Authentification d'un appel | Chaque appel | `jetons_api`, unique (uuid) | À la création | Branche seulement |
| Liste des jetons | N22.1, N22.2 | `jetons_api`, index (societe_id, etablissement_id, revoque_le, expire_le) | Création, révocation | Branche, sans cet index |
| Dernière utilisation | N22.1, N22.5 | Colonne `derniere_utilisation_le`, écrite au plus une fois par minute et par jeton | Appel | Branche |
| Journal des appels d'un jeton | N22.5 | `appels_api`, index (societe_id, jeton_api_id, instant), partitionnée par mois | Après chaque réponse, hors de la requête | Manque (table nouvelle) |
| Compteurs des limites | Chaque appel | Cache, clés préfixées par la société, l'établissement ou le jeton | Appel | Sans objet |
| Listes de l'API (curseur) | Chaque ressource | Index (etablissement_id, cree_le, uuid) et (etablissement_id, modifie_le, uuid) de chaque table lue | — | À ajouter, table par table, au lot de chaque ressource |
| Envois d'une adresse | N22.8 | `envois_webhooks`, index (societe_id, adresse_webhook_id, cree_le) | Événement, essai | Branche, sans cet index |
| File des envois dus | Tâche | `envois_webhooks`, index partiel (prochaine_tentative_le) où statut est « en_attente » ou « en_echec » | Essai | Manque |
| Jetons qui expirent | Tâche quotidienne | `jetons_api`, index partiel (expire_le) où `revoque_le` est nul | — | Manque |
| Pastilles « À faire » | 075, tableau de bord d'un établissement | `jetons_api` et `adresses_webhooks`, mêmes index | — | Branche |

- Les webhooks partent en file d'attente, après la validation de la transaction du geste : un geste de l'écran n'attend jamais un outil.
- Une liste rend 100 lignes au plus ; un appel lit les seules colonnes qu'il rend.

### 3.6 Le lot du code

- **M22.35 · Ce que L81 écrit, l'accord de l'éditeur reçu (Q22.1)** :
  - Tables :
    - `jetons_api` du plan, sans l'unicité de l'empreinte (C22.2) ; l'uuid public est la colonne `uuid` ; avec `prefixe` gardé pour l'affichage (« pq1_3f9c… ») ;
    - `autorisations_jetons_api` du plan, ses lignes écrites à la création seulement ;
    - `adresses_webhooks` du plan, plus `secret_precedent_chiffre` et `secret_precedent_jusqu_au`, et le motif « reponse_410 » ;
    - `envois_webhooks` du plan, son nombre d'essais borné à 7 (C22.5), plus `renvoye_par` et `renvoye_le` ;
    - `appels_api`, nouvelle : societe_id, etablissement_id (nul pour la société), jeton_api_id par (societe_id, jeton_api_id), instant, méthode, route nommée, uuid de la ressource, code, durée en millisecondes, adresse IP rangée à part ; partitionnée par mois ; effacée après un an ;
    - aucune ligne dans `echanges_interfaces` (C22.3) ;
    - `actions_traitees` et `actions_traitees_de_la_societe` gardent leur `jeton` en uuid : l'en-tête doit être un uuid (LR22.4).
  - Isolation : chaque table nouvelle a `BelongsToSociete`, ses clés composées (societe_id, …) vers les unicités (societe_id, id), et entre dans `app:verifier-isolation` (protocole, point 6).
  - Code : `routes/api.php` sous `/api/v1` ; un garde propre sur `jetons_api` (pas Sanctum, retiré, dont la table `personal_access_tokens` n'a ni société ni clé composée) ; Eloquent API Resources (`laravel-boost.md`) ; une Form Request par écriture ; un rendu `application/problem+json` des erreurs ; le limiteur de Laravel avec des clés par jeton, par établissement et par société ; un client HTTP des webhooks qui résout le nom, contrôle l'adresse IP et s'y connecte sans suivre de redirection.
  - Services simulés : `Services.webhooks.recevoir` du plan (200 pour `https://outil.example/…`, 500 pour `https://panne.example/…`), plus un résolveur de noms simulé qui rend une adresse privée pour `https://interne.example/…`.
  - Données fictives `fictif/m22.js` : un jeton de la société du propriétaire, un jeton d'établissement d'un administrateur (pas d'un responsable, Q22.2 a), un jeton révoqué, un jeton près d'expirer ; une adresse qui marche, une en échec, une désactivée.
  - Tests (CI) : ceux du plan, plus 401 identique pour un jeton inconnu, faux, expiré, révoqué ou suspendu ; 403 rendu avant toute recherche (même réponse qu'une ligne existe ou non) ; 404 identique pour une ligne d'un autre établissement et d'une autre société ; aucun en-tête de limite ne change quand un autre établissement appelle ; clé absente (400), réutilisée avec un autre contenu (422), en cours (409) ; refus d'une adresse qui se résout en 10.0.0.1, 127.0.0.1, 169.254.169.254, `::1` ou `fd00::1`, et d'une redirection ; double signature pendant 24 heures après « Changer le secret » ; aucune réponse d'API ne contient `"id"` ni le jeton ; chaque geste de chaque écran en navigateur (`tests/Browser`) ; concurrence API contre écran sur l'émission d'une même facture (groupe `concurrence`).

## 4. Décisions de droit

Seulement là où aucune règle ne tranche. Chaque texte est à copier dans `cahier/4`, où le coordinateur lui donne son numéro. Les sources sont celles de la section 8, lues le 13/12/2026.

### Texte de D1

```markdown
## D1 · Le jeton de l'API : un accès d'un compte, borné, montré une seule fois

**Question.** Un outil branché par l'API agit-il en son propre nom, ou au nom d'une personne de la société ? Que garde PILIQI du jeton, et combien de temps vaut-il ?

**Décision de Claude.** Un jeton agit au nom du compte qui le crée, dans une seule portée (la société ou un établissement), avec les seules cases qu'il coche parmi les droits de ce compte, relus à chaque appel. Il vaut 30, 90, 180 ou 365 jours, jamais plus et jamais prolongé. Il se montre une seule fois ; PILIQI n'en garde que l'uuid public qu'il porte et l'empreinte de son secret.

**Pourquoi**
- La société répond des données de son activité et PILIQI ne les traite que sur ses instructions documentées [S1, art. 28, § 3, a] : un jeton est une instruction d'un compte identifié, dans les droits que la société lui a donnés.
- La sécurité doit être adaptée au risque [S1, art. 32, § 1] : un accès durable, utilisable sans la personne, se borne dans sa portée, ses droits et sa durée, et se révoque. La CNIL recommande des habilitations par niveaux, limitées aux données nécessaires, des accès pour une durée déterminée, un avis avant l'expiration du secret, et la révocation par le réutilisateur lui-même [S7, § 3.7].
- Garder le secret en clair ferait d'une fuite de la base une fuite de tous les accès [S9, API2:2023]. Une empreinte suffit à le vérifier ; l'uuid public désigne la ligne sans aucune unicité nouvelle dans tout le logiciel (protocole, point 2).
- Un jeton qui aurait plus de droits que son compte contournerait les autorisations [S9, API5:2023].

**Ce que PILIQI fait**
1. Le propriétaire, et l'administrateur dans sa portée, créent un jeton (Q22.2 a), la double authentification redemandée au geste, jamais depuis un poste reconnu.
2. Le jeton a la forme `pq1_<uuid public>_<secret>` ; le secret est fait de 32 octets tirés au hasard ; PILIQI garde son empreinte SHA-256 et la compare en temps constant.
3. L'écran le montre une seule fois, avec « Copier » ; PILIQI ne l'envoie jamais par e-mail.
4. Chaque appel relit le compte : suspendu, retiré ou sans sa portée, le jeton est révoqué d'office ; une case que le compte n'a plus est refusée (403).
5. Un jeton est révoqué par son créateur, par le propriétaire (un, ou tous d'un geste), par l'éditeur dans sa procédure d'une violation de données, d'office à la fermeture ou à la cession de son établissement, à la révocation ou au départ de la société ; suspendu avec la société (Q22.4 a).
6. Toute erreur d'authentification rend la même réponse, 401 « Jeton absent, expiré ou révoqué. », avec l'en-tête `WWW-Authenticate` [S12, § 15.5.2] ; dix refus en une minute depuis une même adresse IP la font attendre une minute.
7. La création et la révocation s'inscrivent au journal d'audit ; la personne reçoit l'alerte « Un jeton de l'API a été créé à votre nom » (EM22.3).

**Ce sur quoi repose la décision (à confirmer)**
- RGPD, art. 28, § 3, a, et 32, § 1 [S1].
- CNIL, recommandation technique sur les API, § 3.7 [S7] ; fiche « Sécurité : API » [S8].
- OWASP API Security Top 10, API2:2023 et API5:2023 [S9].

**Questions au professionnel**
- Un an au plus vous paraît-il juste pour un site de vente en ligne, qui devra changer de jeton chaque année ?
- Faut-il, en plus, permettre de limiter un jeton à des adresses IP ?

**État.** Décision de Claude du 13/12/2026, à confirmer ; s'applique dès l'accord de Q22.1.
```

### Texte de D2

```markdown
## D2 · La caisse ne passe pas par l'API ; ce qu'un site de vente en ligne peut y envoyer

**Question.** Un outil peut-il enregistrer par l'API une vente de caisse (un ticket) ou un encaissement en espèces ? Que peut envoyer un site de vente en ligne ?

**Décision de Claude.** Non pour la caisse : l'API ne crée ni ticket, ni encaissement en espèces, ni fond, ni comptage, ni fermeture de caisse, ni clôture ; elle lit les tickets et les clôtures. Un site de vente en ligne peut créer, émettre et envoyer des factures et noter leurs paiements par un autre mode que les espèces, au nom d'un compte autorisé à vendre dans l'établissement ; PILIQI ne vérifie ni ne garantit les obligations propres du site.

**Pourquoi**
- Un assujetti qui enregistre les règlements de clients particuliers dans un logiciel doit utiliser un logiciel qui satisfait aux conditions d'inaltérabilité, de sécurisation, de conservation et d'archivage, prouvées par un certificat ou une attestation individuelle de l'éditeur [S2, art. 286, I, 3° bis ; S5]. Un logiciel de facturation ou de gestion qui suit des encaissements de particuliers est un logiciel de caisse [S4, § 40].
- Quand l'entreprise enregistre ses règlements dans plusieurs logiciels, il lui faut un certificat ou une attestation pour chacun [S4, § 280]. Un outil qui encaisse puis envoie ses ventes à PILIQI a donc ses propres obligations ; l'attestation de PILIQI ne couvre que PILIQI (`caisse-et-clotures.md`, l. 138).
- La caisse de PILIQI suppose une caisse ouverte, un compte autorisé à vendre, son journal des événements et ses clôtures (`comptes-et-equipe.md`, l. 85 et 86 ; `caisse-et-clotures.md`, l. 28) : un ticket venu d'un autre logiciel n'aurait ni l'un ni l'autre, et ferait de PILIQI le « centralisateur » d'une caisse qu'il ne tient pas [S4, conservation au logiciel centralisateur].
- Le site de vente en ligne qui n'accepte que des paiements par carte ou virement par un établissement de crédit peut être dispensé de sécuriser son propre système [S4, § 35 et 37 ; cahier/4 · R40] ; c'est une tolérance du BOFiP, que PILIQI ne peut pas vérifier.

**Ce que PILIQI fait**
1. Les ressources « tickets » et « clôtures » sont en lecture seule ; aucune route n'écrit dans une caisse.
2. Un paiement par l'API refuse le mode « espèces » : « Les espèces s'encaissent à la caisse de l'établissement. »
3. Le compte du jeton doit être autorisé à vendre dans l'établissement au moment de l'appel ; le propriétaire seulement là où il a coché « Je vends moi-même ici » (`comptes-et-equipe.md`, l. 85).
4. Une facture créée par l'API pour un particulier est une facture de PILIQI : numérotée, émise, envoyée, payée comme à l'écran, et entrée dans l'e-reporting ; son paiement est enregistré dans le logiciel sécurisé de PILIQI.
5. La page « API et webhooks », la documentation et les conditions d'utilisation disent : « Un logiciel qui enregistre lui-même les paiements de vos clients particuliers doit avoir sa propre attestation ou son certificat (BOI-TVA-DECLA-30-10-30, § 280). PILIQI ne couvre que ce qui est enregistré dans PILIQI. »
6. PILIQI n'écrit jamais qu'un site est « dispensé » ni « conforme ».

**Ce sur quoi repose la décision (à confirmer)**
- CGI, art. 286, I, 3° bis, rédaction de la loi n° 2026-534 [S2] ; CIBS, art. L. 216-40, à partir du 01/01/2027 [S5].
- BOI-TVA-DECLA-30-10-30 du 25/03/2026, § 1, 10, 30, 35, 37, 40, 280 et 290 [S4].
- `caisse-et-clotures.md`, l. 17, 28, 65 et 136 à 139.

**Questions au professionnel**
- Un logiciel de caisse attesté d'un autre éditeur, qui enverrait ses tickets à PILIQI pour la comptabilité, peut-il être accepté plus tard, et sous quelles preuves (numéro de son attestation, ses clôtures) ?
- Une facture créée par un site de vente en ligne pour un particulier, payée par carte sur le site, doit-elle porter une mention particulière ?

**État.** Décision de Claude du 13/12/2026, à confirmer.
```

### Texte de D3

```markdown
## D3 · Une facture ou un achat de l'API suit les règles de l'écran ; l'API ne remplace jamais la plateforme agréée

**Question.** Une facture créée par l'API, ou une facture d'achat saisie par l'API, a-t-elle des règles à part ?

**Décision de Claude.** Non. Une facture créée par l'API porte les mêmes mentions, la même numérotation, part par la même plateforme agréée et ne change plus après son émission. Une facture d'achat saisie par l'API est une saisie du compte, avec la pièce du fournisseur, dont l'origine se lit « Saisie par l'API » ; une facture électronique reçue se lit « Reçue par la plateforme agréée ».

**Pourquoi**
- Les obligations de facturation et les mentions obligatoires ne dépendent pas du chemin d'entrée [S2, art. 289, I ; S3, art. 242 nonies A, I].
- L'émission et la réception des factures entre assujettis passent par une plateforme agréée aux dates de `facture-electronique.md` (l. 17) ; l'API de PILIQI n'est pas une plateforme agréée et ne remplace pas celle de la société.
- Une facture d'achat saisie à la main porte la pièce du fournisseur (`achats-et-stock.md`, l. 25), contrôlée comme toute pièce reçue (`emails-audit-fichiers.md`, l. 73) ; l'API n'est qu'un autre clavier.
- L'origine d'une pièce doit dire vrai au comptable qui la contrôle (`cabinets.md`, l. 25).

**Ce que PILIQI fait**
1. Créer, émettre et envoyer une facture ou un avoir par l'API appelle les gestes de l'écran, avec leurs contrôles (mentions, client, date de la livraison ou de la prestation, taux), leur jeton de demande et leur verrou.
2. L'émission part par SUPER PDP quand elle y est due, avec les mêmes messages ; un refus de la plateforme se lit comme à l'écran.
3. Rien ne modifie un document émis ; une correction passe par un avoir.
4. Une facture d'achat saisie par l'API porte l'origine `api_v1` (« Saisie par l'API »), distincte de `plateforme` (« Reçue par la plateforme agréée ») et de `manuelle` ; sans pièce, elle se valide marquée « pièce du fournisseur manquante », comme à l'écran.
5. L'API ne reçoit jamais une facture électronique d'un fournisseur à la place de la plateforme agréée.

**Ce sur quoi repose la décision (à confirmer)**
- CGI, art. 289, I [S2] ; CGI, annexe II, art. 242 nonies A, I [S3].
- `facture-electronique.md`, l. 17 à 26 ; `achats-et-stock.md`, l. 25 ; `emails-audit-fichiers.md`, l. 73.

**Questions au professionnel**
- Une facture d'achat papier ou PDF saisie par l'API, après la date où la société doit recevoir par une plateforme agréée, doit-elle porter un avertissement ?

**État.** Décision de Claude du 13/12/2026, à confirmer.
```

### Texte de D4

```markdown
## D4 · Les données des personnes dans l'API, les webhooks et leurs journaux

**Question.** Que rend l'API des personnes, que porte un webhook, que gardent les journaux des appels et des envois, et combien de temps ?

**Décision de Claude.** L'API ne rend des personnes que ce que l'écran montre au compte, jamais l'identité d'un vendeur du livre de police, une pièce d'identité, une adresse IP, la paie ni les données des comptes. Un webhook ne porte que des uuid, un type et un instant. Le journal des appels garde, sans aucun corps, l'instant, la route, la ressource, le code, la durée et l'adresse IP, un an ; les envois des webhooks, trente jours après leur événement.

**Pourquoi**
- Les données sont limitées à ce qui est nécessaire [S1, art. 5, § 1, c] et la minimisation se règle dès la conception et par défaut [S1, art. 25].
- La CNIL recommande de limiter le partage aux données strictement nécessaires et de journaliser l'auteur, l'horodatage, la nature de l'opération et la référence des données [S7, § 3.5 et 4.3] ; elle recommande de garder les traces de six mois à un an [S6].
- Un webhook « mince », qui ne porte que des identifiants, oblige l'outil à relire par l'API, sous ses droits du moment [S16, « thin payloads »] : un événement envoyé à une adresse qui n'a plus le droit ne livre rien.
- L'adresse IP des journaux s'efface après un an (`emails-audit-fichiers.md`, l. 43) ; les jetons des demandes répétées, après trente jours (`caisse-et-clotures.md`, l. 117).

**Ce que PILIQI fait**
1. Chaque ressource de l'API a la liste fermée de ses champs, celle de son écran ; aucun `id`, aucune colonne secrète.
2. Le corps d'un webhook : `id` (uuid de l'événement), `type`, `instant`, `etablissement` (uuid), `objet` (`type` et `uuid`), rien d'autre.
3. Le journal des appels n'a jamais le corps, la réponse, l'en-tête `Authorization` ni le jeton ; l'adresse IP y est rangée à part.
4. Les appels s'effacent un an après chacun ; les envois, trente jours après leur événement, par la fonction unique des effacements (étude 21, IL21.4), inscrits à la liste fermée (LR22.3).
5. Chaque geste de l'API s'inscrit au journal d'audit et au journal de sa ressource comme à l'écran, au nom du compte suivi de « par l'API (jeton « [nom] ») ».

**Ce sur quoi repose la décision (à confirmer)**
- RGPD, art. 5, § 1, c et e, 25 et 32 [S1].
- CNIL, délibération n° 2021-122 du 14/10/2021 (journalisation) [S6] ; recommandation technique sur les API [S7] ; fiche « Sécurité : API » [S8].

**Questions au professionnel**
- Un an pour le journal des appels vous paraît-il suffisant pour enquêter sur un incident signalé tard ?

**État.** Décision de Claude du 13/12/2026, à confirmer.
```

### Texte de D5

```markdown
## D5 · L'adresse d'un webhook : HTTPS, aucune adresse interne, une signature, un secret qui change sans coupure

**Question.** Vers quelles adresses PILIQI peut-il envoyer un événement, et comment l'outil sait-il qu'il vient de PILIQI ?

**Décision de Claude.** Vers une adresse `https://` publique seulement : à chaque envoi, PILIQI résout son nom, refuse toute adresse privée, locale, de bouclage, de lien local ou de métadonnées, se connecte à l'adresse contrôlée et ne suit aucune redirection. Chaque envoi est signé par HMAC-SHA256 avec le secret de l'adresse ; « Changer le secret » fait signer avec l'ancien et le nouveau pendant 24 heures.

**Pourquoi**
- Une adresse fournie par un tiers, appelée par le serveur, permet d'atteindre ses services internes si rien ne la contrôle [S9, API7:2023] ; la seule protection sûre est d'interdire les réseaux internes, au moment de la connexion [S16, « SSRF »].
- Les données transmises doivent être protégées en confidentialité et en intégrité [S1, art. 32, § 1, b] : HTTPS chiffre, la signature prouve l'origine et l'intégrité.
- L'ANSSI recommande HMAC avec une fonction de hachage recommandée et une clé d'au moins 128 bits [S11, R9] ; le secret de 32 octets dépasse ce seuil.
- Un secret qui change sans période de double signature casse l'outil au moment du changement [S16, « secret rotation »].

**Ce que PILIQI fait**
1. L'adresse doit commencer par `https://`, sans identifiant ni mot de passe, sur le port 443 ou un port supérieur à 1023.
2. À chaque essai, le nom se résout ; toute adresse IPv4 ou IPv6 privée, locale, de bouclage, de lien local, partagée ou de métadonnées est refusée, l'essai noté « Adresse refusée » ; la connexion se fait à l'adresse contrôlée.
3. Une réponse 3xx est un échec, jamais suivie.
4. Les en-têtes `webhook-id`, `webhook-timestamp` et `webhook-signature` (`v1,` puis la signature en base64 de « identifiant.instant.corps ») suivent Standard Webhooks [S16].
5. Le secret se montre une fois, à la création et à chaque changement ; PILIQI le garde chiffré.
6. TLS 1.2 au moins, certificat valide ; dix secondes au plus par essai.

**Ce sur quoi repose la décision (à confirmer)**
- RGPD, art. 32 [S1] ; OWASP API7:2023 [S9] ; ANSSI-PA-079, R9 [S11] ; Standard Webhooks [S16].

**Questions au professionnel**
- Faut-il permettre une adresse sur le port 80 pour un outil en essai ? (Réponse de Claude : non.)

**État.** Décision de Claude du 13/12/2026, à confirmer.
```

### Texte de D6

```markdown
## D6 · Les conditions d'utilisation de l'API : la société répond de l'outil qu'elle branche ; versions et préavis

**Question.** Qui répond de ce que fait un outil branché par l'API, et que PILIQI promet-il de son API ?

**Décision de Claude.** La société choisit l'outil, lui remet le jeton et répond de ce qu'il fait avec ; l'outil est un destinataire qu'elle choisit, jamais un sous-traitant de PILIQI. PILIQI traite ce que l'API reçoit comme une instruction de la société. Une version de l'API se retire après un préavis de douze mois.

**Pourquoi**
- PILIQI est le sous-traitant de la société (`comptes-et-equipe.md`, l. 26 ; étude 21, D4) ; il ne traite que sur instruction documentée [S1, art. 28, § 3, a], et un appel signé par un jeton de la société en est une. L'outil que la société branche est, pour elle, un destinataire ou son propre sous-traitant [S1, art. 28, § 1], comme SUPER PDP l'est dans l'étude 21 (D4).
- La CNIL déconseille de garder actives d'anciennes versions d'une API qui ne tiennent plus le niveau de sécurité [S8] ; un préavis laisse à l'outil le temps de changer [S18].

**Ce que PILIQI fait**
1. Les conditions générales reçoivent une partie « API et webhooks » (section 9, CG22.1 à CG22.7), acceptée avec elles.
2. Le premier jeton d'une société ne se crée qu'après une case « J'ai lu les conditions d'utilisation de l'API », une fois par société, gardée au journal d'audit.
3. Une version qui se retire envoie les en-têtes `Deprecation` [S18, RFC 9745] et `Sunset` [S18, RFC 8594] douze mois avant, et un e-mail au propriétaire de chaque société dont un jeton l'a appelée dans les 90 jours.
4. L'éditeur peut suspendre un jeton qui abuse (volumes, essais d'accès), par sa procédure, au journal d'audit, le propriétaire prévenu.

**Ce sur quoi repose la décision (à confirmer)**
- RGPD, art. 28 [S1] ; CNIL, fiche « Sécurité : API » [S8] ; RFC 9745 et RFC 8594 [S18].

**Questions au professionnel**
- Les conditions d'utilisation de l'API doivent-elles être un document à part, signé, pour les intégrateurs professionnels ?

**État.** Décision de Claude du 13/12/2026, à confirmer.
```

### Compléments d'entrées existantes de `cahier/4`

| Entrée | Complément |
|---|---|
| S17 (l. 397, attestation de l'éditeur) | L'attestation ne couvre que ce qui est enregistré dans PILIQI ; un outil branché par l'API qui encaisse des particuliers a ses propres obligations (D2) |
| D1 (l. 853, caisse sécurisée) | Aucune écriture de caisse par l'API ; lecture des tickets et des clôtures seulement (D2) |
| R8 (l. 2286, double authentification) | Redemandée pour créer un jeton ou une adresse de webhook, et pour en changer le secret (D1, D5) |
| R17 (l. 2632, paiement en ligne) | Le paiement en ligne de PILIQI reste « sans vendeur » ; un paiement noté par l'API l'est au nom du compte du jeton, jamais en espèces (D2) |
| R27 (l. 2938, violation) | La procédure révoque les jetons et désactive les adresses de la société touchée (D1, IL22.5) |
| R40 (l. 3423, tolérance de l'établissement de crédit) | Un site de vente en ligne peut en relever ; PILIQI ne le vérifie ni ne l'écrit (D2) |

### Lignes du tableau récapitulatif

| Repère | Sujet | Décision | Règles | Maquette |
|---|---|---|---|---|
| D1 | Jeton de l'API | Au nom d'un compte, une portée, ses cases, un an au plus, montré une fois, empreinte | LR22.1, LR22.5, LR22.6 | N22.1 à N22.6, E22.3, E22.4, EM22.1, EM22.3 |
| D2 | Caisse et API | Aucune écriture de caisse ; factures et paiements hors espèces pour un site ; aucune garantie sur l'outil | LR22.1 | N22.1, N22.3, N22.9 |
| D3 | Factures et achats par l'API | Mêmes règles que l'écran ; la plateforme agréée reste la voie ; origine « Saisie par l'API » | LR22.1 | E22.7, F22.1 |
| D4 | Données personnelles et journaux | Champs de l'écran ; webhook mince ; appels un an, envois 30 jours | LR22.1, LR22.3, LR22.7 | N22.5, N22.8 |
| D5 | Adresse d'un webhook | HTTPS, aucune adresse interne, aucune redirection, HMAC-SHA256, double signature 24 heures | LR22.1 | N22.7, N22.8 |
| D6 | Conditions d'utilisation | La société répond de l'outil ; préavis de douze mois | LR22.1 | N22.3, N22.9 |

## 5. Questions à l'éditeur

Chaque question porte une option a recommandée, la plus sûre, qui s'applique sans réponse, sauf Q22.1 : elle touche une décision écrite (`outillage.md`, l. 28), et reste ouverte tant que l'éditeur n'a pas répondu.

### Q22.1 · Acceptez-vous l'API publique v1 et ses webhooks, sans OAuth 2.0 ?

**Écrans.** Tous ceux de la partie (N22.1 à N22.10, E22.1 à E22.9, R22.1).

**Le contexte.** `outillage.md`, l. 28, soumet « API publique REST avec webhooks et OAuth 2.0 » à l'éditeur avant le code ; un service non accepté reste simulé dans la maquette. La feuille de route met l'API v1 et les webhooks à l'étape 10 ; le plan (QE3) et `cahier/5` (L81) attendent l'accord. OAuth 2.0 sert à un outil d'un éditeur tiers, connecté par plusieurs sociétés : il relève des intégrations de la partie 23.

**Les options.**
- **a. Recommandée : oui pour une v1 sans OAuth 2.0.** Jetons d'un compte (D1), ressources et gestes de LR22.1, webhooks signés (D5) ; OAuth 2.0 renvoyé à la partie 23, s'il y est demandé. Les écrans se dessinent maintenant dans la maquette ; le code de L81 attend la réponse écrite de l'éditeur, comme le veut `outillage.md`.
  - Conséquences : aucune ligne de code avant l'accord ; LR22.1 s'écrit, avec sa phrase « Rien de ce fichier ne se code avant l'accord » ; l'étape 10 reste ouverte.
- **b. Oui, avec OAuth 2.0 dès la v1.**
  - Conséquences : écrans de consentement, enregistrement des applications tierces, jetons d'accès et de renouvellement, une étude de plus (ASVS V10, ANSSI sur OpenID Connect) ; le lot double.
- **c. Non à la mise en production : seulement les webhooks, sans API.**
  - Conséquences : un outil ne peut rien relire ni écrire ; le webhook mince (D4) ne sert plus à rien, et devrait porter des données de personnes.

**État.** Ouverte : l'option a ne s'applique qu'aux images ; le code attend la réponse.

### Q22.2 · Qui crée un jeton ou une adresse de webhook ?

**Écrans.** N22.1, N22.2, N22.3, N22.7, E22.1, E22.2.

**Le contexte.** Le plan ouvre la création au propriétaire, à l'administrateur de la portée et au responsable de l'établissement. Un responsable a tous les droits dans son établissement, dont ses paramètres (`comptes-et-equipe.md`, l. 50), mais la double authentification ne lui est que proposée (`connexion-et-securite.md`, l. 32), et il se connecte souvent sur un poste reconnu, partagé.

**Les options.**
- **a. Recommandée : le propriétaire et l'administrateur dans sa portée**, la double authentification redemandée, jamais depuis un poste reconnu ; un jeton de la société demande l'accès à tous les établissements.
  - Conséquences : le responsable demande un jeton à son administrateur ou au propriétaire ; les données fictives du plan changent (C22.6).
- **b. Aussi le responsable, pour son seul établissement**, sa double authentification mise en service avant le geste.
  - Conséquences : plus d'autonomie dans l'établissement ; un compte souvent sans adresse e-mail (`connexion-et-securite.md`, l. 43) reçoit mal les alertes d'expiration, qui vont alors au propriétaire.
- **c. Le propriétaire seul.**
  - Conséquences : le plus sûr, mais le propriétaire de dix établissements crée et suit tous les jetons.

### Q22.3 · Qui lit le journal des appels d'un jeton et celui des envois d'une adresse ?

**Écrans.** N22.5, N22.8.

**Le contexte.** Le journal d'audit est au propriétaire seul (`emails-audit-fichiers.md`, l. 36 ; `comptes-et-equipe.md`, l. 89). Le journal des appels n'est pas le journal d'audit : il ne dit que les appels d'un jeton, sans corps. Un administrateur qui a créé le jeton de son site doit pouvoir voir pourquoi il échoue.

**Les options.**
- **a. Recommandée : le créateur, pour ses jetons et ses adresses, et le propriétaire, pour tous**, sur la page « API et webhooks » ; rien de l'API ne s'ouvre au-delà dans le journal d'audit.
  - Conséquences : l'administrateur voit les appels de ses jetons, jamais ceux d'un autre ; le journal d'audit ne change pas de lecteur.
- **b. Le propriétaire seul.**
  - Conséquences : l'administrateur ne peut pas chercher la panne de son outil.
- **c. Aussi tout administrateur de la portée, pour tous ses jetons.**
  - Conséquences : un administrateur voit les appels d'un jeton du propriétaire dans son établissement.

### Q22.4 · Une société suspendue ou résiliée : son API et ses webhooks ?

**Écrans.** N22.1, N22.5, N22.8.

**Le contexte.** Une société suspendue ou résiliée est en lecture seule, ses consultations et ses téléchargements continuant (`societe-et-etablissements.md`, l. 18 et 20) ; ses clôtures continuent, et donc l'événement « clôture du jour faite ». Une suspension peut venir d'un impayé ou d'une décision de l'éditeur, après un abus.

**Les options.**
- **a. Recommandée : tout s'arrête jusqu'à la levée.** Les jetons sont « Suspendus avec la société » (401 identique) ; les adresses sont en pause, sans aucun envoi créé ; à la levée, tout reprend, sauf ce qui a expiré entre-temps ; les événements de la suspension ne s'envoient pas, l'outil les relit par « modifié depuis ».
  - Conséquences : l'outil s'arrête ; l'écran reste lisible.
- **b. La lecture et les webhooks continuent, les écritures refusées**, comme à l'écran.
  - Conséquences : un outil continue de lire chez une société suspendue pour abus.
- **c. Tout est révoqué à la suspension.**
  - Conséquences : la société refait ses jetons et ses adresses à la levée.

### Q22.5 · Le cabinet lié et l'expert-comptable déclaré ont-ils un jeton sur la société cliente ?

**Écrans.** R22.1 ; aucun écran de la société.

**Le contexte.** Ils lisent les pièces de leur client à l'écran, sous les huit cases (`isolation-cabinets.md`, l. 23 à 26) ; ils n'écrivent rien dans un établissement (`cabinets.md`, l. 23). Un cabinet pourrait vouloir verser ces pièces dans son propre logiciel. Les mêmes droits valent pour l'un et l'autre, à leur place (décision du 12/12/2026).

**Les options.**
- **a. Recommandée : non en v1, ni l'un ni l'autre.** Un cabinet a des jetons sur sa propre société, sans ses dossiers (R22.1).
  - Conséquences : ils gardent l'export CSV ou XLSX des journaux et le ZIP du mois (`cabinets.md`, l. 26 et 29).
- **b. Un jeton en lecture, sous les huit cases et les établissements ouverts**, créé par le propriétaire du cabinet (dans l'espace du cabinet) ou par l'expert-comptable déclaré (dans l'espace de la société).
  - Conséquences : des lectures hors portée nouvelles dans `isolation-cabinets.md`, déjà à 24 028 caractères ; un jeton qui suit le lien et s'arrête à sa fin.
- **c. Par OAuth 2.0, en partie 23.**
  - Conséquences : renvoyé avec Q22.1, b.

### Q22.6 · La documentation et le bac à sable

**Écrans.** N22.9, N22.10.

**Le contexte.** La CNIL recommande une documentation à jour, publique, qui dit les limites, et une « version jumelle » de l'API sur des données fictives [S7, § 5.1 et 5.2]. La démonstration publique est une page à part, hors de PILIQI, qui n'enregistre rien (`caisse-et-clotures.md`, l. 135).

**Les options.**
- **a. Recommandée : la description OpenAPI publique au site public, et l'essai dans la démonstration publique**, sur ses données fictives fixes, qui ne garde rien.
  - Conséquences : aucun environnement de plus à héberger ; un outil ne peut pas faire un essai de bout en bout (webhooks compris) sur une vraie API.
- **b. Un environnement d'essai à part**, données fictives remises à zéro chaque nuit, jetons d'essai.
  - Conséquences : un hébergement et une base de plus, à isoler et à surveiller.
- **c. Des jetons « d'essai » dans une vraie société.**
  - Conséquences : des documents d'essai mêlés aux vrais, numérotés et déclarés ; refusée par Claude.

### Q22.7 · Les événements des webhooks

**Écrans.** N22.7, N22.8, N22.9.

**Le contexte.** QE9 du plan propose : création, émission, envoi et paiement d'une facture ou d'un avoir ; acceptation d'un devis ; validation d'un achat ; clôture du jour.

**Les options.**
- **a. Recommandée : la liste de QE9, et l'essai** : facture créée, émise, envoyée, soldée ; avoir créé, émis, envoyé, soldé ; paiement noté ; devis accepté ; facture d'achat validée ; clôture du jour faite.
  - Conséquences : douze événements ; ni client ni produit, qu'un outil relit par « modifié depuis ».
- **b. Aussi la création et la modification d'un client, d'un produit et d'un fournisseur.**
  - Conséquences : plus d'envois, un outil de fiches mieux servi.
- **c. Aussi les mouvements de stock.**
  - Conséquences : un envoi par ligne vendue ; volume élevé.

## 6. Écrans

### Ce qui vaut pour tous les écrans de la partie (dit ici une seule fois)

- Les écrans nouveaux suivent le style nouveau de `ecrans.md` (modules 1 et 2), en clair et en sombre, à 1 280 et à 390 px ; les écrans existants gardent leur aspect.
- Un jeton, une adresse et un envoi se désignent par leur uuid dans chaque adresse de page et chaque geste ; une ligne d'ailleurs rend « Page introuvable. ».
- Chaque geste qui ne change que l'affichage (onglet, filtre, « Afficher le secret » d'un champ masqué avant l'enregistrement, copie dans le presse-papiers) n'appelle jamais le serveur (protocole, point 8).
- Créer un jeton, ajouter une adresse et changer un secret redemandent la double authentification, même sur un appareil de confiance ; depuis un poste reconnu, les boutons ne se montrent pas et le serveur refuse : « Un jeton ne se crée pas depuis un poste reconnu. »
- Un bouton suit la garde de son geste : il ne se montre qu'à qui peut le faire (Q22.2 a, Q22.3 a).
- Un nom de jeton ou d'adresse s'affiche tel qu'il est tapé, échappé ; le jeton et le secret ne se montrent qu'une fois, dans leur fenêtre, avec « Copier » ; ensuite, seul le préfixe se lit (« pq1_3f9c… »).
- Les instants s'affichent à l'heure du territoire de l'établissement, ou de Paris pour la société ; l'API, elle, rend tout en UTC.
- Un auteur fait par l'API se lit partout « [nom], par l'API (jeton « [nom du jeton] ») » dans l'espace de la société et dans l'établissement ; dans « Ventes et achats » d'un cabinet, seul le nom tel qu'il est écrit sur la pièce.
- Toute la partie vient sous Q22.1 : ses images se dessinent avec l'option a, et le code attend l'accord.

### Écrans existants complétés

#### E22.1 · Menu de l'espace de la société : « API et webhooks »

- **Image « Tel qu'il est »** : `modeles/ecrans/societe/102-journal-d-audit.webp` (vue ; menu coupé en bas) ; le menu entier se voit sur `en-cours/images-module-2b/P1-profil-proprietaire-v2-clair-1280.webp` (vue).
- **Tel qu'il est** : Tableau de bord, Cabinet comptable, Comptes, Vérification, Identité, Établissements, Paramètres fiscaux, Les caisses, Charges, TVA, Télécharger les documents, Journal d'audit (`app-fin2.js`, l. 140 à 166).
- **Ajout** : une entrée « API et webhooks », après « Journal d'audit » et après « Données personnelles » de l'étude 21 (N21.1), pour le propriétaire et l'administrateur de tous les établissements (Q22.2 a) ; elle ouvre N22.1.
- **Changé** : rien. **Retiré** : rien.
- **Vitesse** : aucune lecture de plus.

#### E22.2 · Menu d'un établissement, groupe « Paramètres » : « API et webhooks »

- **Image « Tel qu'il est »** : `modeles/ecrans/etablissement/024-postes-reconnus-etablissement-mtr.webp` (non ouverte) ; le groupe « Paramètres » se voit entier sur `en-cours/images-module-09/E9.6-factures-d-achat-origine-clair-1280.webp` (vue).
- **Tel qu'il est** : Coordonnées, Équipe de l'établissement, Postes reconnus, Factures et devis, Prix de vente, Relances (`app-etab.js`, l. 272 à 300).
- **Ajout** : « API et webhooks », après « Relances », pour le propriétaire et l'administrateur qui a cet établissement dans sa portée (Q22.2 a) ; jamais sur un poste reconnu ; elle ouvre N22.2.
- **Changé** : rien. **Retiré** : rien.
- **Vitesse** : aucune lecture de plus.

#### E22.3 · « Votre profil » (P1 et P9 du module 2b) : carte « Vos jetons de l'API »

- **Image « Tel qu'il est »** : `en-cours/images-module-2b/P1-profil-proprietaire-v2-clair-1280.webp` (vue) ; P9 (profil d'un membre) par son LISEZMOI seulement.
- **Tel qu'il est** : cartes « Votre compte », « Votre nom », « Adresse e-mail de connexion », « Mot de passe », « Double authentification », « Vos données », « Conditions générales acceptées », « Postes reconnus ».
- **Ajout** : une carte « Vos jetons de l'API », dans la colonne de droite, après « Vos données » : chaque jeton du compte (nom, portée, « Expire le JJ/MM/AAAA », « Dernière utilisation le … », pastille d'état) avec « Révoquer » ; le lien « Gérer dans API et webhooks » ; « Aucun jeton à votre nom. » quand il n'y en a pas. La carte ne se montre qu'à un compte qui peut créer un jeton ou en a un.
- **Changé** : dans « Vos données », la phrase « identité, adresses, connexions, appareils de confiance, acceptations des conditions » devient « identité, adresses, connexions, appareils de confiance, jetons de l'API, acceptations des conditions » (E22.5).
- **Retiré** : rien.
- **Vitesse** : `jetons_api`, index (societe_id, user_id, revoque_le), à ajouter.

#### E22.4 · « Vos appareils et connexions » (P15 du module 2b)

- **Image « Tel qu'il est »** : `en-cours/images-module-2b/P15-profil-appareils-connexions-clair-1280.webp` et `P15-profil-deconnecter-tous-clair-1280.webp` (non ouvertes ; jugées par le LISEZMOI du module 2b).
- **Ajout** : dans la fenêtre « Déconnecter tous les appareils », une case « Révoquer aussi mes jetons de l'API » (cochée), et la phrase « Vos jetons de l'API ne sont pas des connexions : décochée, cette case les laisse actifs. »
- **Changé** : rien. **Retiré** : rien.
- **Vitesse** : même index que E22.3.

#### E22.5 · « Télécharger mes données » (P16 du module 2b)

- **Image « Tel qu'il est »** : `en-cours/images-module-2b/P16-profil-telecharger-mes-donnees-clair-1280.webp` (non ouverte).
- **Ajout** : le JSON et le PDF listent les jetons du compte (nom, portée, cases, création, expiration, révocation et son motif, dernière utilisation) et ses adresses de webhook (domaine, événements, état) ; jamais un jeton, un secret ni une empreinte ; jamais le journal des appels.
- **Changé** : rien d'autre que la phrase de E22.3. **Retiré** : rien.

#### E22.6 · 102 « Journal d'audit »

- **Image « Tel qu'il est »** : `modeles/ecrans/societe/102-journal-d-audit.webp` (vue).
- **Tel qu'il est** : « Journal d'audit · Toutes les actions sur la société et son dossier comptable, y compris celles du cabinet. », liste « Dernières actions », encart « EN CLAIR ».
- **Ajout** :
  - des lignes « Jeton de l'API « Boutique » créé par C. Ferrand : établissement Montreuil, factures (lire, écrire), paiements (écrire), expire le 13/03/2028 », « … révoqué par … », « … révoqué : compte retiré », « Adresse de webhook outil.example créée … », « … désactivée : échecs répétés », « Secret de l'adresse outil.example changé par … », « Conditions d'utilisation de l'API acceptées par … » ;
  - l'auteur d'un geste fait par l'API : « H. Perrin, par l'API (jeton « Boutique ») » ;
  - un filtre « Origine » : « Écran », « API », « PILIQI ».
- **Changé** : rien. **Retiré** : rien.
- **Vitesse** : le filtre lit une colonne d'origine du journal, index (societe_id, origine, instant), à ajouter au lot qui écrit le journal.

#### E22.7 · E9.6 « Factures d'achat » (étude 9) : l'origine « Saisie par l'API »

- **Image « Tel qu'il est »** : `en-cours/images-module-09/E9.6-factures-d-achat-origine-clair-1280.webp` (vue).
- **Tel qu'il est** : filtre « Source » ; étiquettes « Reçue par la plateforme agréée » (brouillons importés et ACH-MTR-2027-000089) et « Récupérée par API » (ACH-MTR-2027-000087, n° EI-92276).
- **Ajout** : une valeur « Saisie par l'API » au filtre « Source » et l'étiquette du même nom, pour un achat saisi par un outil ; la fiche de l'achat dit « Saisie par l'API (jeton « [nom] ») le JJ/MM/AAAA par [nom] ».
- **Changé** : l'étiquette « Récupérée par API » de ACH-MTR-2027-000087 sous F22.1 seulement.
- **Retiré** : rien.
- **Vitesse** : le filtre lit `factures_achat.source`, index (etablissement_id, source, date), à vérifier au lot.

#### E22.8 · 101 « Comptes et rôles » : la suspension et le retrait d'un compte

- **Image « Tel qu'il est »** : `modeles/ecrans/societe/101-comptes-et-roles.webp` (non ouverte pour cette étude).
- **Ajout** : dans la confirmation de la suspension et du retrait, quand le compte a des jetons ou des adresses : « Ses [n] jetons de l'API seront révoqués et ses [n] adresses de webhook désactivées. Les outils qui s'en servent s'arrêteront. »
- **Changé** : rien. **Retiré** : rien.
- **Vitesse** : deux comptes sur les index de E22.3.

#### E22.9 · « À faire » : 075 « Tableau de bord » de l'espace de la société et tableau de bord d'un établissement

- **Image « Tel qu'il est »** : `modeles/ecrans/societe/075-bonjour-j-morel.webp` (non ouverte pour cette étude ; vue par l'étude 21) ; `modeles/ecrans/etablissement/001-tableau-de-bord-etablissement-mtr.webp` (non ouverte).
- **Ajout** : « Jeton « [nom] » : expire le JJ/MM/AAAA » (à 14 jours) et « Webhook désactivé : [domaine] », pour le créateur et le propriétaire ; dans un établissement, seulement ceux de sa portée.
- **Changé** : rien. **Retiré** : rien.
- **Vitesse** : index partiels de 3.5.

### Écrans du cabinet à moderniser

#### R22.1 · Menu de l'espace du cabinet : « API et webhooks » du cabinet

- **Image « Tel qu'il est »** : `modeles/ecrans/cabinet/212-identite-du-cabinet.webp` (vue : menu du cabinet « Tableau de bord », « Collaborateurs », « Vérification », « Identité », « Clients », « Télécharger les documents », « Journal d'audit », puis le groupe « Proposé · cahier des charges » et la liste des clients ; aucune entrée pour l'API ni les webhooks).
- **Ce que je vais faire** : une entrée « API et webhooks » au menu du cabinet, après « Journal d'audit », pour son propriétaire, au style nouveau. Elle ouvre N22.1 pour la société du cabinet et ses établissements (factures d'honoraires, fiches de ses clients dans ses établissements) ; jamais ses dossiers, sa production, ses liens ni rien d'un client (Q22.5 a). La page dit : « Les dossiers de vos clients ne sont pas ouverts à l'API. »

### Écrans nouveaux

**N22.1 · Page « API et webhooks » (espace de la société ; la même dans l'espace d'un cabinet, R22.1)**

- Où : menu de l'espace de la société (E22.1). « Image à faire accepter. »
- En tête : « Un jeton permet à un outil (site de vente, logiciel de gestion) de lire ou d'écrire dans PILIQI à votre nom. Un webhook prévient cet outil quand un document change. » ; lien « Documentation de l'API » (N22.9).
- Onglets :
  - « Jetons » : la liste (nom, portée, créé par, cases en résumé, expire le, dernière utilisation, état) ; filtres « Actifs », « Près d'expirer », « Expirés », « Révoqués » ; « Créer un jeton » ; pour le propriétaire, « Révoquer tous les jetons » ;
  - « Webhooks » : la liste (domaine, portée, événements, créé par, dernier envoi, état) ; « Ajouter une adresse » ;
  - « Conditions d'utilisation » : la version acceptée, sa date, qui l'a acceptée (D6).
- Ce que voit chacun : le propriétaire, tous les jetons et toutes les adresses de la société, de toutes les portées ; l'administrateur, les siens seulement (Q22.3 a).
- Bandeaux :
  - société suspendue ou résiliée : « La société est suspendue : l'API et les webhooks sont arrêtés jusqu'à la levée. » (Q22.4 a) ;
  - rappel de la caisse, toujours en bas de l'onglet « Jetons » : « La caisse ne passe pas par l'API. Un logiciel qui enregistre lui-même les paiements de vos clients particuliers doit avoir sa propre attestation ou son certificat. » (D2).
- État vide : « Aucun jeton ni webhook. » et le texte de l'en-tête, avec « Créer un jeton ».

**N22.2 · Page « API et webhooks » d'un établissement**

- Où : groupe « Paramètres » de l'établissement (E22.2). « Image à faire accepter. »
- La même que N22.1, bornée aux jetons et aux adresses de cet établissement ; un jeton de la société ne s'y montre pas (il se gère dans l'espace de la société) ; aucun nombre ni nom d'un autre établissement.

**N22.3 · Fenêtre « Créer un jeton »**

- Champs : nom (« Boutique en ligne ») ; portée (« Toute la société » pour qui a tous les établissements, ou un établissement de la portée ; dans N22.2, l'établissement seul, sans choix) ; durée (30, 90, 180 ou 365 jours, 90 cochée ; la date d'expiration s'affiche en direct, sans appel au serveur) ; cases par ressource, en tableau « Lire » / « Écrire », seules les cases que le compte a, les autres grisées avec « Votre compte n'a pas ce droit » ; « Écrire » absent des ressources en lecture seule (tickets et clôtures, stock, charges, établissements).
- Sous les cases de vente : « Les paiements en espèces et les tickets ne passent pas par l'API. » ; et, au propriétaire sans « Je vends moi-même ici » dans l'établissement choisi : « Vous ne vendez pas dans cet établissement : ce jeton ne pourra ni émettre ni noter un paiement. »
- Premier jeton de la société : case « J'ai lu les conditions d'utilisation de l'API » (lien), obligatoire (D6).
- Bouton « Créer le jeton », puis le code de la double authentification.
- Refus : « Ce nom est déjà celui d'un jeton actif de cette portée. » ; « Choisissez au moins une case. ».

**N22.4 · Fenêtre « Votre jeton »**

- Le jeton en entier, en police à chasse fixe, avec « Copier ».
- « Copiez-le maintenant : il ne s'affichera plus. Gardez-le comme un mot de passe ; PILIQI ne vous l'enverra jamais par e-mail. Si vous le perdez, révoquez-le et créez-en un autre. »
- Bouton « J'ai copié le jeton » ; fermer la fenêtre sans ce bouton demande « Le jeton ne s'affichera plus. Fermer quand même ? ».

**N22.5 · Fiche d'un jeton**

- En tête : nom, préfixe (« pq1_3f9c… »), portée, créé par et le, expire le, dernière utilisation, état (une pastille par état de 3.3).
- « Cases » : le tableau en lecture seule, avec « Les cases ne changent pas : pour d'autres droits, créez un autre jeton. »
- « Appels » (Q22.3 a) : les 50 derniers (instant, méthode, route, ressource, code, durée), filtres par code (« Réussis », « Refusés », « Limite atteinte ») et par jour ; « Limite atteinte [n] fois aujourd'hui » ; l'adresse IP de chaque appel, sur un clic qui n'appelle pas le serveur une seconde fois.
- Actions : « Révoquer » (N22.6) ; « Créer un jeton pour le remplacer », quand il est près d'expirer, qui ouvre N22.3 avec ses cases.
- Révoqué : « Révoqué le JJ/MM/AAAA par [nom] » ou « Révoqué le JJ/MM/AAAA : [motif] » ; ses appels restent lisibles un an.

**N22.6 · Fenêtres « Révoquer ce jeton » et « Révoquer tous les jetons »**

- « Révoquer « Boutique en ligne » ? L'outil qui s'en sert recevra aussitôt un refus. Cela ne se défait pas. » ; boutons « Révoquer » et « Annuler ».
- Pour le propriétaire : « Révoquer tous les jetons de la société ? [n] jetons, dans [n] portées. Tous les outils branchés s'arrêtent aussitôt. » ; le nom de la société retapé ; le mot de passe redemandé.

**N22.7 · Fenêtre « Ajouter une adresse de webhook » et « Changer le secret »**

- Champs : adresse (« https://outil.example/piliqi ») ; portée ; événements (cases, les douze de Q22.7 a, seuls ceux que le compte voit) ; description.
- Contrôles en direct, sans appel au serveur : « L'adresse doit commencer par https:// » ; « Pas d'identifiant ni de mot de passe dans l'adresse. »
- Au serveur : « Cette adresse mène à un réseau interne : PILIQI ne peut pas y envoyer. » (D5).
- Après le code de la double authentification : le secret (« whsec_… ») montré une seule fois, avec « Copier » et « Il sert à vérifier que chaque envoi vient de PILIQI. Il ne s'affichera plus. »
- « Changer le secret » : « Un nouveau secret va remplacer l'ancien. Pendant 24 heures, chaque envoi portera les deux signatures : mettez à jour votre outil avant le JJ/MM/AAAA à HH:MM. »

**N22.8 · Fiche d'une adresse**

- En tête : domaine, adresse complète, portée, événements, créée par et le, état (actif, en échec, désactivé, avec son motif), dernier envoi réussi.
- « Envois » (Q22.3 a), trente jours : événement, objet (type et uuid), instant, état (« Réussi », « Nouvel essai à HH:MM (essai [n] sur 7) », « Abandonné »), code de la dernière réponse, durée ; le corps envoyé, sur un clic ; jamais la réponse reçue.
- Actions : « Essayer » (envoie l'essai) ; « Renvoyer » sur un envoi de moins de 30 jours ; « Désactiver » ; « Réactiver » (« Les envois abandonnés ne se renvoient pas d'eux-mêmes : renvoyez ceux dont vous avez besoin. ») ; « Changer le secret » ; « Modifier » (événements, description ; l'adresse elle-même ne change pas : on en ajoute une autre).
- En échec : « En échec depuis HH:MM : [n] essais manqués de suite. Après dix, l'adresse se désactivera. »

**N22.9 · Page publique « Documentation de l'API v1 »**

- Où : site public de PILIQI, sans connexion, sans témoin. « Image à faire accepter. »
- Contenu : présentation, jeton et en-tête `Authorization: Bearer`, portée et cases, liste des ressources et de leurs champs (depuis la description OpenAPI), adresses par établissement, curseur, filtres « modifié depuis », erreurs (`application/problem+json`, messages en français, codes 400, 401, 403, 404, 409, 422, 429), en-têtes de limite, `Idempotency-Key`, webhooks (événements, corps, signature, essais, vérification en exemple), versions et préavis ; « La caisse ne passe pas par l'API » (D2) ; « L'API ne remplace pas votre plateforme agréée » (D3) ; le fichier OpenAPI à télécharger.
- Données des exemples : celles de la démonstration publique, fictives.

**N22.10 · Console de l'API dans la démonstration publique (Q22.6 a)**

- Où : la démonstration publique, page à part, qui n'enregistre rien. « Image à faire accepter. »
- Un jeton fictif affiché ; un champ de requête (méthode, adresse) ; la réponse en JSON, avec ses en-têtes ; des exemples à un clic (lister les factures, lire une facture, créer un client) ; une écriture répond comme PILIQI, puis la page se remet comme avant ; « Simuler un webhook » montre le corps et sa signature.

### Défauts

Chaque défaut se propose à l'éditeur avec son image corrigée, dessinée à part, comme une question dont la correction est la recommandation, qui s'applique sans réponse (`nouveau-piliqi.md`).

| Repère | Où | Ce qui ne va pas | Correction |
|---|---|---|---|
| F22.1 | `app-etab2.js`, l. 304 (`SRC_ACHAT.api`, « Récupérée automatiquement (API) ») ; `app-listes.js`, l. 428 (« Récupérée par API ») ; image E9.6 (ACH-MTR-2027-000087) | La même pièce, `src:'api'` à n° « EI-… », se lit « Facture électronique reçue par la plateforme » dans la comptabilité (`app-compta.js`, l. 143 et 321) et « Récupérée par API » dans l'établissement : deux noms pour une même origine, dont l'un laisse croire qu'un outil l'a envoyée | `src:'api'` des données fictives devient « Reçue par la plateforme agréée » ; « Saisie par l'API » désigne seulement un achat saisi par l'API v1 (E22.7, D3) ; image corrigée de E9.6 à dessiner, ligne ACH-MTR-2027-000087 |
| F22.2 | Code existant : `SourceFactureAchat::Api` (« Récupérée automatiquement (API) »), `OrigineDesAchats::ReceptionAutomatique` (« par l'API, puis par la plateforme agréée ») ; `cahier/8` (L01) | Même confusion dans le code repris | Au lot qui reprend ces fichiers : une valeur `plateforme` et une valeur `api_v1`, chacune avec son libellé ; le test `AchatsRecusParLApiChezLesFournisseursDeLaSocieteTest` repris avec toutes ses assertions, sur `plateforme` |
| F22.3 | Plan, `jetons_api` (unicité de l'empreinte dans tout le logiciel), `envois_webhooks` (`tentatives` de 0 à 10 contre six délais) | Voir C22.2 et C22.5 | Corrigé dans M22.35 |

### Messages et « À faire » de la partie

| Où | Texte | Repère |
|---|---|---|
| Réponse 401 de l'API | « Jeton absent, expiré ou révoqué. » | D1 |
| Réponse 403 de l'API | « Ce jeton n'a pas la case « [ressource] : [lire ou écrire] ». » ; « La société est en lecture seule. » | D1 |
| Réponse 404 de l'API | « Introuvable. » | Isolation |
| Réponse 400 de l'API | « L'en-tête Idempotency-Key est obligatoire et doit être un uuid. » | LR22.4 |
| Réponse 409 de l'API | « Une demande avec cette clé est en cours. Réessayez dans un instant. » | LR22.4 |
| Réponse 422 de l'API | « Cette clé a déjà servi pour une autre demande. » ; et les erreurs des champs, celles de l'écran | LR22.4 |
| Réponse 429 de l'API | « Trop d'appels. Réessayez dans [n] secondes. » | D1 |
| Paiement en espèces par l'API | « Les espèces s'encaissent à la caisse de l'établissement. » | D2 |
| « À faire » | « Jeton « [nom] » : expire le JJ/MM/AAAA » ; « Webhook désactivé : [domaine] » | E22.9 |
| E-mail EM22.1 au créateur, ou au propriétaire si le créateur n'a pas d'adresse | Objet « Votre jeton de l'API « [nom] » expire le JJ/MM/AAAA » ; à 14 et à 3 jours ; corps : la portée, « Créez un jeton pour le remplacer avant cette date : votre outil s'arrêtera sinon. », « Ouvrir API et webhooks » | D1 |
| E-mail EM22.2 au créateur et au propriétaire | Objet « Webhook désactivé : [domaine] » ; corps : le motif (échecs répétés depuis le JJ/MM/AAAA à HH:MM, ou réponse 410), « Les événements ne lui sont plus envoyés. », « Réactiver » | D5 |
| E-mail EM22.3 à la personne (alerte de sécurité) | Objet « Un jeton de l'API a été créé à votre nom » ; corps : quoi, quand, depuis quel appareil, la portée et les cases, « Si ce n'est pas vous, révoquez-le et changez votre mot de passe. » | D1, LR22.5 |
| E-mail EM22.4 au créateur | Objet « Votre jeton de l'API « [nom] » a été révoqué » ; corps : par qui ou pourquoi (« par le propriétaire », « compte retiré », « établissement fermé », « procédure de l'éditeur ») | D1 |

### Lignes d'isolation à écrire

Toutes vont dans le fichier nouveau `api-et-webhooks.md`, section « Lectures permises hors portée » (LR22.1). `isolation-et-lectures.md` ne reçoit que le renvoi LR22.2.

| Repère | Lecture | Filtre | Texte |
|---|---|---|---|
| IL22.1 | Authentification d'un appel, avant toute portée | La seule ligne de l'uuid public ; même réponse pour tout refus | Premier point de la section |
| IL22.2 | File des envois | Identifiant, société, établissement, échéance ; puis le contexte de la société | Deuxième point |
| IL22.3 | Échéances des jetons | Identifiant, société ; puis le contexte de la société | Troisième point |
| IL22.4 | Plafond contre les abus | Adresse IP, dans le cache ; aucune donnée d'une société | Quatrième point |
| IL22.5 | Procédure d'une violation ou d'un abus | La seule société touchée | Cinquième point |

Les effacements des appels et des envois passent par la fonction unique des effacements de l'étude 21 (IL21.4), une portée à la fois : aucune ligne de plus.

### Lignes de règle à écrire

Tailles mesurées par `LC_ALL=C.UTF-8 wc -m` au commit 824acc6d (règles de la partie 20 installées), puis avec les lignes de l'étude 21, encore à écrire :
- `isolation-et-lectures.md` : 38 982 mesurés ; 39 222 avec LR21.2 (240) ;
- `caisse-et-clotures.md` : 30 697 mesurés ; 31 583 avec LR21.3 (886) ;
- `comptes-et-equipe.md` : 27 172 mesurés ; 27 370 avec LR21.5 (198) ;
- `paiements-et-avoirs.md` : 35 463 ; `connexion-et-securite.md` : 22 488 ; `emails-audit-fichiers.md` : 26 162 ; `outillage.md` : 14 501 ; l'étude 21 n'y ajoute rien.

Les textes exacts sont dans `etude-p22/lr/` du dossier de travail, recopiés ci-dessous.

| Repère | Fichier et place | Texte | Taille après |
|---|---|---|---|
| LR22.1 | Fichier nouveau `.claude/rules/api-et-webhooks.md`, avec ses `paths` | Le texte entier ci-dessous (D1 à D6, Q22.2 à Q22.7 a, IL22.1 à IL22.5) | 10 152 |
| LR22.2 | `isolation-et-lectures.md`, juste après la ligne de LR21.2 (deux espaces) | « - API et webhooks (connexion par un jeton, file des envois, échéances des jetons, plafond contre les abus, procédure d'une violation) : voir `api-et-webhooks.md`, dont chaque lecture fait partie de celles-ci. » | 39 433 (211 de plus, sous les 778 de marge) |
| LR22.3 | `caisse-et-clotures.md`, après l. 117 (« les jetons des demandes répétées (après 30 jours) ; », six espaces) | « - les appels de l'API, un an après chacun, et les envois des webhooks, trente jours après leur événement (voir « API et webhooks ») (décision de Claude du 13/12/2026) ; » | 31 758 (175 de plus) |
| LR22.4 | `paiements-et-avoirs.md`, après l. 103, avant « Une demande répétée après une réponse perdue » (deux espaces) | Texte ci-dessous | 35 798 (335 de plus) |
| LR22.5 | `connexion-et-securite.md`, l. 43, mots remplacés | « et quand de nouveaux codes de secours sont générés ; » devient « , quand de nouveaux codes de secours sont générés et quand un jeton de l'API est créé à son nom (voir « API et webhooks ») ; » | 22 559 (71 de plus) |
| LR22.6 | `comptes-et-equipe.md`, l. 79, mots ajoutés | « ferme aussitôt toutes ses sessions, » devient « ferme aussitôt toutes ses sessions et révoque ses jetons de l'API, » | 27 401 (31 de plus) |
| LR22.7 | `emails-audit-fichiers.md`, sous l. 40 (« Les échanges de chaque interface extérieure… », quatre espaces) | « - Les appels de l'API et les envois des webhooks ont leurs propres journaux, sans la réponse reçue, hors de ce journal et de celui des interfaces (voir « API et webhooks ») (décision de Claude du 13/12/2026). » | 26 375 (213 de plus) |
| LR22.8 | `CLAUDE.md`, tableau « Où sont les règles », après la ligne « Écrans », que le coordinateur écrit | « \| API et webhooks : jetons, ressources et forme de l'API v1, limites, journaux, webhooks et leurs envois \| `api-et-webhooks.md` \| » | — |

Aucun fichier ne dépasse 40 000 caractères ; aucun ne se partage. `outillage.md`, l. 28, ne change pas tant que Q22.1 est ouverte. Un fichier nouveau « API et webhooks » se justifie :
- ses règles ne vont dans aucun thème existant : elles touchent les comptes, la connexion, la caisse, les factures, les achats, les journaux et l'isolation à la fois ;
- `isolation-et-lectures.md` n'a plus que 567 caractères de marge après LR22.2 : les cinq lectures nouvelles n'y tiennent pas ;
- ses `paths` le chargent pour le seul code de l'API (`routes/api.php`, `app/Http/Controllers/Api/**`, …), sans alourdir les autres fichiers.

Le fichier nouveau ne recopie aucune règle existante : il renvoie aux règles de la caisse, des demandes répétées, de la connexion et des journaux.

**Texte de LR22.1** (`api-et-webhooks.md`) :

```markdown
---
paths:
  - "routes/api.php"
  - "app/Domain/Api/**"
  - "app/Http/Controllers/Api/**"
  - "app/Http/Requests/Api/**"
  - "app/Http/Resources/**"
  - "tests/Feature/Api/**"
  - "tests/Browser/Api/**"
  - "**/*{JetonApi,AdresseWebhook,EnvoiWebhook,AppelApi,Webhook}*"
---
# API et webhooks

Décisions de l'éditeur : elles s'appliquent à tout le code ; une nouvelle décision de ce thème s'ajoute ici, courte et claire, sans la discussion qui l'a amenée. Rien de ce fichier ne se code avant l'accord de l'éditeur sur l'API publique et ses webhooks (voir « Outillage ») : d'ici là, ses écrans se dessinent seulement dans la maquette.

## Décisions de l'éditeur

- Jeton de l'API (décision de Claude du 13/12/2026) : il agit au nom du compte qui le crée, dans une seule portée, la société ou un établissement, avec les seules cases qu'il coche parmi les droits de ce compte ; chaque appel relit les droits du compte à cet instant : un jeton n'a jamais plus que son compte.
  - Le créent le propriétaire et l'administrateur dans sa portée (un jeton de la société demande l'accès à tous les établissements), la double authentification redemandée au geste, jamais depuis un poste reconnu ; ni responsable, ni vendeur, ni observateur, ni compte d'un cabinet chez un client, ni expert-comptable déclaré ; aucun jeton ne crée un jeton ni une adresse ; le premier jeton d'une société demande la case « J'ai lu les conditions d'utilisation de l'API », gardée au journal d'audit (décision de Claude, option recommandée, 13/12/2026).
  - Il porte un nom (100 caractères au plus) et une durée choisie, 30, 90 (par défaut), 180 ou 365 jours, jamais prolongée ; il se montre une seule fois, à sa création ; PILIQI n'en garde que l'uuid public qu'il contient et l'empreinte SHA-256 de son secret, comparée en temps constant, sans aucune unicité dans tout le logiciel ; ni le jeton ni son empreinte ne sortent.
  - Ses cases se choisissent à sa création et ne changent plus : par ressource, « Lire » et, là où l'écran le permet à son compte, « Écrire ».
  - États : actif ; près d'expirer, 14 jours avant ; expiré ; révoqué ; suspendu avec la société.
  - Le révoquent son créateur, le propriétaire (un jeton, ou tous d'un geste) et l'éditeur par sa procédure d'une violation de données ou d'un abus, le propriétaire prévenu ; il l'est d'office quand son compte est suspendu ou retiré, ou n'a plus sa portée, quand son établissement est fermé ou cédé, et à la révocation ou au départ de la société.
  - Une société suspendue ou résiliée suspend ses jetons et met ses adresses de webhook en pause, sans rien créer, jusqu'à la levée (décision de Claude, option recommandée, 13/12/2026).
- Ce que fait l'API v1 (décision de Claude du 13/12/2026) : chaque écriture passe par le geste de l'écran, ses contrôles, ses verrous et son journal.
  - Lecture : clients, produits et services, fournisseurs de la société, devis, factures, avoirs, paiements, tickets et clôtures de caisse, factures d'achat et avoirs fournisseur, charges, stock (quantités et valeur), établissements de la portée et téléchargements des documents par période.
  - Écriture : créer et modifier un client, un service, un produit non suivi en stock ou un fournisseur ; créer et envoyer un devis ; créer, émettre et envoyer une facture ou un avoir ; noter un paiement par un autre mode que les espèces ; saisir et valider une facture d'achat ou un avoir fournisseur, avec la pièce du fournisseur, dont l'origine se lit « Saisie par l'API » ; préparer un téléchargement des documents par période.
  - Jamais : un ticket, une vente à la caisse, des espèces, une caisse ou sa clôture, le livre de police, le registre des objets, la paie, la comptabilité, la TVA, les liens avec un cabinet, les comptes, les autorisations, les réglages, les jetons et les adresses, les données personnelles d'une personne au-delà de sa fiche, la plateforme agréée ; rien ne s'y supprime et un document émis n'y change jamais.
  - Ni le cabinet lié ni l'expert-comptable déclaré n'ont de jeton ni d'adresse sur la société cliente ; un cabinet en a sur sa propre société, sans ses dossiers (décision de Claude, option recommandée, 13/12/2026).
- Forme (décision de Claude du 13/12/2026) : `/api/v1`, JSON ; un jeton de la société agit dans un établissement de sa portée à la fois, désigné dans l'adresse, ou sur les données de la société ; chaque ligne se désigne par son uuid ; instants en UTC, ISO 8601 ; montants en centimes entiers ; chaque écriture passe par une Form Request qui refuse tout champ qu'elle ne déclare pas.
  - Erreurs en `application/problem+json`, en français, jamais une erreur technique : 401 « Jeton absent, expiré ou révoqué. », la même pour toute cause ; 403 quand la case manque, contrôlée avant toute recherche de la ligne ; 404 « Introuvable. », la même qu'une ligne n'existe pas ou soit à un autre établissement ou une autre société.
  - Listes par curseur opaque, 25 lignes par défaut, 100 au plus, filtres et tris sur des colonnes indexées seulement, dont « modifié depuis ».
  - Limite : 60 appels par minute par jeton ; 120 pour tous les jetons d'un établissement ; 300 pour tous les jetons de la société ; au-delà, 429 avec `Retry-After` ; ses en-têtes ne disent que la limite du jeton et de sa portée ; le plafond de PILIQI contre les abus, compté par adresse IP, répond le même 429 sans se montrer ; dix jetons refusés en une minute depuis une adresse IP la font attendre une minute.
  - Chaque écriture porte l'en-tête `Idempotency-Key`, un uuid, qui est le jeton unique de sa demande (voir « Paiements et avoirs ») : absent ou autre qu'un uuid, 400 ; le même avec un autre contenu, 422 ; le même pendant que la première demande s'exécute, 409.
  - Une version de l'API se retire après un préavis de douze mois, annoncé par les en-têtes `Deprecation` et `Sunset` et par e-mail au propriétaire de chaque société dont un jeton l'a appelée dans les 90 jours.
- Journaux (décision de Claude du 13/12/2026) : chaque appel s'inscrit au journal de son jeton (instant, méthode, route, uuid de la ressource, code de réponse, durée, adresse IP), jamais son corps, sa réponse ni le jeton, gardé un an ; chaque geste de l'API s'inscrit, comme à l'écran, au nom du compte suivi de « par l'API (jeton « [nom] ») » ; la création et la révocation d'un jeton, et la création, la modification, la désactivation, la réactivation et le changement du secret d'une adresse s'inscrivent au journal d'audit de la société.
  - Le journal des appels d'un jeton et celui des envois d'une adresse se lisent, sur la page « API et webhooks », par leur créateur et par le propriétaire (décision de Claude, option recommandée, 13/12/2026).
- Webhooks (décision de Claude du 13/12/2026) : une adresse se crée comme un jeton, par les mêmes comptes, dans une portée, pour les événements cochés que son compte voit ; à chaque envoi, les droits du compte se relisent, et une adresse dont le compte n'a plus sa portée se désactive.
  - Événements : facture créée, émise, envoyée, soldée ; avoir créé, émis, envoyé, soldé ; paiement noté ; devis accepté ; facture d'achat validée ; clôture du jour faite ; et l'essai (décision de Claude, option recommandée, 13/12/2026).
  - Le corps ne porte que l'uuid de l'événement, son type, son instant, l'uuid de l'établissement et l'uuid et le type de l'objet : ni nom, ni montant, ni donnée d'une personne ; l'outil lit le reste par l'API.
  - Adresse en `https://` seulement, sans identifiant ni mot de passe ; à chaque envoi, son nom se résout et toute adresse privée, locale, de bouclage, de lien local ou de métadonnées est refusée, la connexion se faisant à l'adresse contrôlée ; aucune redirection suivie ; TLS 1.2 au moins ; dix secondes au plus. Une même adresse saisie par deux sociétés fait deux adresses sans lien.
  - Signature : en-têtes `webhook-id`, `webhook-timestamp` et `webhook-signature` (HMAC-SHA256 de l'identifiant, de l'instant et du corps, en base64), secret de 32 octets tirés au hasard, montré une seule fois, gardé chiffré ; « Changer le secret » en montre un nouveau, l'ancien signant aussi 24 heures.
  - Envoi : en file d'attente, après la validation du geste ; réussi sur une réponse 2xx ; nouveaux essais à 1 minute, 5 minutes, 30 minutes, 2 heures, 6 heures et 24 heures, puis « Abandonné » ; une réponse 410, ou dix essais manqués de suite dont le premier date d'au moins 24 heures, désactivent l'adresse, son créateur et le propriétaire prévenus ; un événement survenu pendant la désactivation ne s'envoie pas.
  - « Renvoyer » refait un envoi de moins de 30 jours avec le même `webhook-id` ; « Essayer » envoie l'essai ; « Réactiver » remet ses échecs à zéro sans renvoyer les envois abandonnés.
  - Chaque envoi garde son corps, ses essais, leurs codes de réponse et leurs durées, jamais la réponse, trente jours après l'événement.
- Documentation (décision de Claude, option recommandée, 13/12/2026) : la description OpenAPI de l'API v1 est publique, au site public de PILIQI, sans aucune donnée d'une société ; l'essai se fait dans la démonstration publique, sur ses données fictives, sans rien enregistrer.

## Lectures permises hors portée

- Avant toute portée, la ligne du jeton que désigne l'uuid public qu'il porte (société, établissement, compte, empreinte, expiration, révocation, état), comparée à son empreinte ; tout refus rend la même réponse, et la portée de l'appel est celle de cette ligne.
- Pour la file des envois, une tâche planifiée qui lit dans tout le logiciel les envois dont l'essai est dû (identifiant, société, établissement, échéance), puis fait chacun depuis le contexte de sa société, filtré par elle.
- Pour les échéances, une tâche quotidienne qui lit dans tout le logiciel les jetons qui expirent dans 14 ou 3 jours (identifiant, société), puis écrit l'avis et l'e-mail depuis le contexte de chaque société.
- Le plafond contre les abus, compté dans le cache par adresse IP, sans lire ni montrer aucune donnée d'une société.
- Pour l'éditeur, dans sa procédure d'une violation de données ou d'un abus, les jetons et les adresses de la seule société touchée (identifiant, état), pour les révoquer et les désactiver.
```

**Texte de LR22.4** (`paiements-et-avoirs.md`, après l. 103) :

```markdown
  - Par l'API, chaque écriture porte l'en-tête `Idempotency-Key`, un uuid, qui est le jeton de sa demande, lié au compte du jeton et au contenu, la création d'une fiche comprise (client, produit, service, fournisseur) ; la demande répétée suit les deux points qui suivent (voir « API et webhooks ») (décision de Claude du 13/12/2026).
```

## 7. Contradictions

| Repère | Entre | Ce qui se contredit | Ce que propose l'étude |
|---|---|---|---|
| C22.1 | `outillage.md`, l. 28, et la feuille de route, étape 10 (et `cahier/5`, L81) | La règle soumet l'API publique, ses webhooks et OAuth 2.0 à l'éditeur avant le code ; la feuille de route les met au plan comme une étape à coder | La règle prime : l'étape 10 attend la réponse à Q22.1, qui reste ouverte ; les images se dessinent maintenant (option a), le code après l'accord |
| C22.2 | Plan, `jetons_api` (unicité de `empreinte_du_jeton_api`), et le protocole, point 2 | Une unicité de plus dans tout le logiciel, hors de la liste fermée du protocole, que les numéros 1 à 9 ne changent jamais | Un uuid public dans le jeton désigne sa ligne ; le secret se compare à son empreinte ; aucune unicité nouvelle (D1, LR22.1) |
| C22.3 | Plan, nettoyage (`echanges_interfaces` reçoit `api_v1` et `webhooks`, S111), et ses propres tables | `echanges_interfaces` garde le contenu envoyé et la réponse de chaque interface de PILIQI ; les envois des webhooks, eux, se gardent trente jours, et les appels de l'API n'ont pas de corps à garder | Les appels ont `appels_api`, les envois `envois_webhooks` ; rien dans `echanges_interfaces` (LR22.7) |
| C22.4 | La maquette (`app-compta.js`, l. 143 et 321 ; `app-zip.js`, l. 305), l'étude 20 (l. 81), `OrigineDesAchats` du code existant ; et `app-etab2.js`, l. 304, `app-listes.js`, l. 428, E9.6 | « API » y désigne tantôt la plateforme agréée, tantôt une récupération automatique ; avec l'API v1, il désignerait aussi une saisie par un outil | Trois origines distinctes : « Saisie manuelle », « Reçue par la plateforme agréée », « Saisie par l'API » (D3, F22.1, F22.2) ; `achats-et-stock.md`, l. 48 (« reçus par la plateforme agréée ou par l'API ») se lit alors avec le sens de l'API v1 |
| C22.5 | Plan, service simulé (six délais d'essai) ; `envois_webhooks` (`tentatives` de 0 à 10) ; « après dix échecs à la suite, l'adresse se désactive » | Un envoi s'arrête après sept essais, la colonne en permet dix, et dix échecs à la suite peuvent venir en quelques minutes d'une salve d'événements | Sept essais par envoi ; l'adresse se désactive à dix essais manqués de suite dont le premier date d'au moins 24 heures, ou à une réponse 410 (LR22.1) |
| C22.6 | Plan, déclencheur `jetons_api_compte_qui_ouvre_sa_portee` et données fictives (« un jeton d'établissement d'un responsable »), et Q22.2 a | Le plan ouvre le jeton au responsable ; l'option a ne l'ouvre qu'au propriétaire et à l'administrateur | Q22.2 a : le déclencheur refuse le responsable ; les données fictives prennent un administrateur |
| C22.7 | La consigne (« limitation de débit par jeton et par société ») et l'isolation stricte | Une limite de toute la société, comptée et montrée à un jeton d'un établissement, révélerait l'activité des autres établissements | Limites par jeton, par établissement pour ses jetons, par société pour les jetons de la société ; le plafond contre les abus ne se montre jamais (LR22.1) |
| C22.8 | `cahier/1`, § 30, l. 1331 (« REST, webhooks, OAuth 2.0 \| Entrant et sortant \| P2 »), et Q22.1 a | Le cahier met OAuth 2.0 dans l'API publique | OAuth 2.0 renvoyé à la partie 23 (Q22.1 a) ; le cahier n'est plus tenu à jour et ne prime sur aucune règle (`nouveau-piliqi.md`) |

## 8. Sources lues

Toutes lues le 13/12/2026. Ce qui n'est lu qu'en résumé est dit.

| Repère | Source | Ce qui en est lu |
|---|---|---|
| [S1] | Règlement (UE) 2016/679 (RGPD), JO L 119 du 04/05/2016, texte d'EUR-Lex (copie de l'étude 20) | Art. 5, § 1, c et e ; 25, § 1 ; 28, § 1, 2, 3 (a à e) et 4 (début) ; 32, § 1 et 2 (début), lus |
| [S2] | Code général des impôts, édition Légifrance du 21/11/2026 (copie de l'étude 20) | Art. 286, I, 3° bis (rédaction de la loi n° 2026-534 du 25/06/2026) et art. 289, I, 1 et 2, lus en entier |
| [S3] | CGI, annexe II, art. 242 nonies A, édition du 29/07/2026 (copie de l'étude 20) | I, 1° à 4°, lus ; le reste par son titre |
| [S4] | BOI-TVA-DECLA-30-10-30, publié le 25/03/2026, bofip.impots.gouv.fr | § 1, 10, 20, 25, 30, 35, 37, 40, 45, 280, 290 et 300 lus en entier ; le passage sur le logiciel centralisateur lu ; le reste parcouru |
| [S5] | Code des impositions sur les biens et services, art. L. 216-40 | Non lu : cité seulement par `caisse-et-clotures.md`, l. 65 et 139 |
| [S6] | CNIL, recommandation sur la journalisation, délibération n° 2021-122 du 14/10/2021, page de présentation de cnil.fr | Lue en résumé (durée de six mois à un an, contenu des traces) ; le texte de la délibération non lu |
| [S7] | CNIL, recommandation technique sur l'utilisation des API pour le partage sécurisé de données personnelles (adoptée en séance du 25/05/2023, publiée le 07/07/2023), PDF de cnil.fr | § 3.4, 3.5, 3.6, 3.7 et 3.8, 4.3 (journalisation), 5.1, 5.2 (bac à sable, limitations) et 6.3 lus ; § 5.4 parcouru ; numéro de la délibération non trouvé |
| [S8] | CNIL, fiche « Sécurité : API - Interfaces de programmation applicative », guide de la sécurité des données personnelles, 14/03/2024 | Lue en résumé : précautions élémentaires et « ce qu'il ne faut pas faire » |
| [S9] | OWASP API Security Top 10, édition 2023 | Les noms des dix risques cités exactement ; leurs descriptions en résumé |
| [S10] | OWASP ASVS 5.0.0 | La liste de ses chapitres et le chapitre V4 (« API and Web Service »), en résumé ; V6, V8, V9 et V16, qui touchent aussi l'API, non lus : à lire à l'étape 15 |
| [S11] | ANSSI, « Guide de sélection d'algorithmes cryptographiques », ANSSI-PA-079, v1.0 du 08/03/2021 | R9 (HMAC recommandé, clé d'au moins 128 bits) lue ; le reste non lu ; le document de mars 2026 sur le dimensionnement non lu |
| [S12] | RFC 9110, « HTTP Semantics » (juin 2022) | § 15.5.2 (401, `WWW-Authenticate`) et § 15.5.4 (404 pour cacher une ressource interdite), lus en résumé ; § 10.2.3 (`Retry-After`) non lu |
| [S13] | RFC 6585 (avril 2012), § 4 | Lu : 429, `Retry-After` possible, réponse jamais mise en cache |
| [S14] | draft-ietf-httpapi-ratelimit-headers-12 (20/11/2026) | Internet-Draft actif du groupe httpapi, pas une RFC ; en-têtes `RateLimit-Policy`, `RateLimit`, `RateLimit-Partition`, lus en résumé |
| [S15] | draft-ietf-httpapi-idempotency-key-header-09 (21/11/2026) | Internet-Draft actif, pas une RFC, expirant le 25/05/2027 ; 400 sans clé, 409 pendant la première demande, 422 pour une clé reprise avec un autre contenu, lus en résumé |
| [S16] | Standard Webhooks, spécification (`spec/standard-webhooks.md`, dépôt GitHub, branche principale) | Lue en résumé : en-têtes, signature `v1`, secret de 24 à 64 octets, double signature, essais, SSRF, corps mince ou complet |
| [S17] | RFC 9457, « Problem Details for HTTP APIs » (juillet 2023) | Titre, statut et membres (`type`, `title`, `status`, `detail`, `instance`), en résumé |
| [S18] | RFC 9745, « The Deprecation HTTP Response Header Field » (mars 2025) ; RFC 8594, « The Sunset HTTP Header Field » (mai 2019, informative) | Titre, statut et forme de l'en-tête, en résumé |

## 9. Pour les pages légales du site public

À copier dans `cahier/9-site-public/pages-legales.md`, sous un titre « Partie 22 · API v1 et webhooks ». Mêmes conventions que les parties 2 à 21 : **Page**, **Phrase**, **Source**, **Vient de**. Les crochets sont ce que l'éditeur remplit. Tout ce qui suit attend Q22.1 : rien ne se publie avant l'accord.

### 9.1 Politique de confidentialité

**PC22.1 · Les outils que vous branchez**
- Page : politique de confidentialité, partie « Les données que nous traitons pour les entreprises » (PC21.2).
- Phrase : « Si votre entreprise branche un outil sur PILIQI par l'API, cet outil reçoit les données que votre jeton lui ouvre. Votre entreprise le choisit et en répond : il n'est pas un sous-traitant de PILIQI. »
- Source : RGPD, art. 28, § 3, a [S1].
- Vient de : D6.

**PC22.2 · Le journal des appels**
- Page : politique de confidentialité, « Durées de conservation ».
- Phrase : « Chaque appel à l'API est noté (date et heure, adresse appelée, réponse, adresse IP), sans son contenu, et effacé au bout d'un an. Les envois des webhooks sont gardés trente jours. »
- Source : RGPD, art. 5, § 1, e [S1] ; [S6].
- Vient de : D4.

**PC22.3 · L'alerte d'un jeton créé**
- Page : politique de confidentialité, « Sécurité de votre compte ».
- Phrase : « Quand un jeton de l'API est créé à votre nom, nous vous prévenons par e-mail. »
- Source : RGPD, art. 32 [S1].
- Vient de : D1, EM22.3.

### 9.2 Conditions générales : partie « API et webhooks »

**CG22.1 · Objet** : « PILIQI met à votre disposition une interface de programmation (API) et des webhooks pour brancher vos outils. Leur usage est réservé aux comptes que ces conditions désignent, aux conditions ci-dessous. » Source : D6. Vient de : Q22.1 a.

**CG22.2 · Vos jetons** : « Un jeton agit à votre nom, avec les droits que vous lui donnez, jamais plus que les vôtres. Il s'affiche une seule fois : gardez-le comme un mot de passe. Nous ne vous l'envoyons jamais par e-mail. Si vous craignez qu'il ait fuité, révoquez-le aussitôt. » Source : RGPD, art. 32 [S1] ; [S7], § 3.7. Vient de : D1.

**CG22.3 · Vos outils** : « Vous choisissez les outils que vous branchez et vous répondez de ce qu'ils font avec vos jetons. Nous traitons ce que l'API reçoit comme une instruction de votre entreprise. » Source : RGPD, art. 28, § 3, a [S1]. Vient de : D6.

**CG22.4 · La caisse** : « La caisse ne passe pas par l'API. Un logiciel qui enregistre lui-même les paiements de vos clients particuliers doit avoir sa propre attestation ou son certificat ; l'attestation de PILIQI ne couvre que ce qui est enregistré dans PILIQI. » Source : CGI, art. 286, I, 3° bis [S2] ; [S4], § 280. Vient de : D2.

**CG22.5 · La facture électronique** : « Une facture créée par l'API part par votre plateforme agréée, comme à l'écran. L'API ne remplace pas votre plateforme agréée. » Source : CGI, art. 289 [S2] ; `facture-electronique.md`. Vient de : D3.

**CG22.6 · Limites et abus** : « Chaque jeton a des limites d'appels, décrites dans la documentation. Nous pouvons suspendre un jeton qui en abuse ou qui menace la sécurité de PILIQI ; nous vous en prévenons. » Source : [S7], § 5.2 ; [S9], API4:2023. Vient de : D1, D6.

**CG22.7 · Versions** : « Une version de l'API se retire après un préavis de douze mois, annoncé par e-mail et dans les réponses de l'API. » Source : [S8] ; [S18]. Vient de : D6.

### 9.3 Mentions légales et cookies

- **CT22.1** : aucun témoin nouveau. L'API n'utilise aucun témoin : elle reçoit le jeton dans l'en-tête `Authorization`, jamais dans un témoin ; la page de documentation (N22.9) n'en pose aucun.
- Mentions légales : rien de nouveau.

## 10. Pour les pages de présentation du site public

À écrire, dans `cahier/9-site-public/pages-de-presentation.md`, sous « Partie 22 », une page « API et intégrations », une fois Q22.1 acceptée :
- « Branchez votre site de vente ou votre logiciel de gestion : PILIQI ouvre une API documentée et publique, et vous prévient par webhook quand une facture est émise, payée ou un devis accepté. » (Q22.1 a, Q22.7 a).
- « Chaque jeton agit à votre nom, dans un seul établissement si vous le voulez, avec les seuls droits que vous cochez. Vous le révoquez d'un clic. » (D1).
- « Une facture créée par votre site est une vraie facture de PILIQI : numérotée, émise par votre plateforme agréée, déclarée. » (D3).
- « Les webhooks sont signés, envoyés seulement en HTTPS, et ne portent aucune donnée personnelle : votre outil relit ce dont il a besoin. » (D4, D5).
- « Essayez l'API sur les données fictives de la démonstration, sans compte. » (Q22.6 a).

À ne pas écrire :
- « certifié », « caisse certifiée », « conforme au RGPD », « sécurité garantie » ;
- toute phrase qui dirait que l'API remplace la plateforme agréée, ou qu'un logiciel branché devient une caisse sécurisée ;
- « compatible avec tous les logiciels », « temps réel garanti », ou le nom d'un outil précis (QE5 du plan : aucun outil nommé) ;
- « connexion en un clic » ou « OAuth » tant que Q22.1 b n'est pas choisie.


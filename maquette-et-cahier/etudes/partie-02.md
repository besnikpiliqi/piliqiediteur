# Étude de complétude · module 2 : inscription, vérification, connexion et double authentification

Faite le 09/12/2026 sur la maquette du commit 3804615f (branche `claude/sauvegarde-maquette-cahier`, lue sans rien modifier), ses 97 écrans acceptés le 09/12/2026 (`en-cours/images-module-2/`), le plan (`PLAN-BASE-DANS-LE-NAVIGATEUR.md`, module 2), le cahier (`cahier/1`, `cahier/2`, `cahier/4`, `cahier/5`) et les règles `comptes-et-equipe.md`, `inscription-et-verification.md`, `societe-et-etablissements.md`, `isolation-et-lectures.md`, `cabinets.md`, `emails-audit-fichiers.md`, `ecrans.md`, `outillage.md`, `developpement.md`, lues le 09/12/2026.

Repères utilisés dans tout le texte : M1 à M48 pour les manques, R10 à R15 pour les nouvelles entrées de `cahier/4` (et des compléments de R6 à R9), Q1 à Q11 pour les questions, N1 à N14 pour les écrans nouveaux, E1 à E22 pour les écrans à modifier, C1 à C17 pour les contradictions, [S1] à [S17] pour les sources.

## 1. En bref

- Le module 2 est solide sur son cœur : le courrier recommandé, la réponse unique, le régime des essais manqués, les liens à usage unique, la double authentification par application et les codes de secours hachés sont décidés et dessinés.
- **48 manques** :
  - droit : 15 ;
  - besoins des professionnels : 11 ;
  - écrans et états : 9 ;
  - tables et gestes : 13.
- Les plus lourds :
  - l'information du représentant légal, qui reçoit un courrier sans avoir rien demandé (RGPD, art. 14) ;
  - le rôle de PILIQI pour les données du module (responsable du traitement, pas sous-traitant) ;
  - les conditions générales, ni lisibles depuis la case ni conservables, sans règle pour une nouvelle version ;
  - aucune durée de conservation pour les données du module ;
  - aucune liste des témoins ;
  - aucune procédure en cas de violation de données ;
  - la double authentification se désactive sans second facteur ;
  - quand on a perdu l'application et les codes, aucun écran ne prend le relais ;
  - six tables ou colonnes et une vingtaine de gestes manquent au plan.
- **6 décisions de droit nouvelles** (R10 à R15) et **4 compléments** (R6, R7, R8, R9), rédigés pour `cahier/4` avec leurs lignes du tableau récapitulatif.
- **11 questions pour l'éditeur** :
  - double authentification obligatoire et sa gestion ;
  - appareils connectés et journal des connexions ;
  - alertes de sécurité ;
  - durée des sessions ;
  - écarts à l'ASVS ;
  - anti-robot ;
  - clés d'accès ;
  - délai après un changement d'adresse ;
  - export des données ;
  - adresse du courrier.
- **14 écrans nouveaux à dessiner**, dont un seulement si l'éditeur répond « oui » à Q3, et **22 modifications d'écrans acceptés**, qui touchent 38 images.
- **17 contradictions**, chacune avec ses deux textes cités :
  - avec l'étape 15 de la feuille de route (double authentification et ASVS 5.0.0 niveau 2) ;
  - avec la recommandation de la CNIL sur l'authentification multifacteur ;
  - entre règles de conservation ;
  - sur l'adresse du courrier ;
  - erreurs de texte dans six images acceptées.
- **Deux parties en plus**, demandées par le coordinateur :
  - les textes des pages légales du site public (partie 9, pour `cahier/9-site-public/pages-legales.md`) ;
  - les phrases des pages de présentation (partie 10).

## 2. Ce qui est complet

Ces points sont décidés dans les règles, dessinés dans les images acceptées et conformes aux sources lues. Ils ne demandent rien.

| Point | Où c'est décidé | Où c'est dessiné | Conformité |
|---|---|---|---|
| Vérification par courrier recommandé, code de 30 jours, un seul nouveau courrier au plus tôt 15 jours après, puis pièces pour l'éditeur | `inscription-et-verification.md` | V1 à V8, K1 à K6, X1 | La Poste remet la lettre recommandée contre signature, avec un avis de réception numérique [S16] |
| SIREN pris, fermé, inconnu, invalide, catégories refusées (7, 2800), répertoire indisponible | `inscription-et-verification.md` | A1, A2 (8 états) | Un refus fondé sur la catégorie juridique ne vise jamais une personne physique (les catégories 7 et 2800 ne sont jamais celles d'un entrepreneur individuel) : pas de décision automatisée au sens du RGPD, art. 22 [S1] |
| Diffusion partielle : seules la commune et le code d'activité s'affichent, l'adresse se tape | `societe-et-etablissements.md`, R5 | A2-diffusion-partielle, L1-lien-diffusion-partielle | INSEE : les données d'une unité au statut « P » ne se rediffusent pas en entier [S10] |
| Réponse unique (connexion, code, lien, mot de passe oublié, demande d'inscription) | `comptes-et-equipe.md`, R9 | C2, C4, K2, L4, M1-lien-envoye, M2-lien-invalide | CNIL 2022-100, § 56 [S2] ; ASVS 6.3.8 [S15] |
| Essais manqués : 2 minutes après 5 essais, doublées à chaque série, au plus 25 par 24 heures, jamais de blocage définitif | `comptes-et-equipe.md`, R7 | C3 | CNIL 2022-100, § 43 et 44 [S2] |
| Mot de passe oublié : lien de 60 minutes, usage unique, sessions fermées, pas de connexion automatique | `comptes-et-equipe.md`, R9 | M1, M2 | CNIL 2022-100, § 55 et 58 (au plus 24 heures, usage unique) [S2] ; ASVS 6.4.3 (le mot de passe oublié ne contourne pas la double authentification : la personne se reconnecte ensuite normalement) [S15] |
| Changement d'adresse : mot de passe actuel, lien à la nouvelle adresse suivi connecté, ancienne adresse prévenue | `comptes-et-equipe.md` | P2, P3, P11, P12 | CNIL 2022-100, § 55 (notification sur tous les canaux) [S2] ; ASVS 7.5.1 pour l'adresse [S15] |
| Changement de mot de passe : mot de passe actuel, autres sessions fermées | `comptes-et-equipe.md` | P4 | ASVS 6.2.3 et 7.4.3 [S15] |
| Double authentification : codes à six chiffres de 30 secondes, dix codes de secours montrés une fois, clé à saisir à la main, obligatoire au cabinet | `comptes-et-equipe.md`, R8 | D1 à D5, P5, P6 | CNIL 2025-019, § 3.10 (preuves dynamiques) [S3] ; ASVS 6.5.1 et 6.5.5 [S15] |
| Collage du mot de passe permis (aucun écran ne l'interdit) | — | tous | CNIL 2022-100, § 32 [S2] ; ASVS 6.2.7 [S15] |
| Premier mot de passe jamais envoyé par e-mail | `comptes-et-equipe.md` | M3, M4 | CNIL 2022-100, § 33 [S2] |
| Date de la connexion précédente montrée | `comptes-et-equipe.md` | P1, P9, P10 | — |
| Transmission de la propriété, avec refus | `comptes-et-equipe.md` | T1 à T9 | — |
| Langue : tout en français | `ecrans.md` | tous | Loi n° 94-665, art. 2 [S13] (décision à écrire : M15, R13) |

## 3. Ce qui manque

Chaque manque dit ce qui manque, pourquoi, et où il se règle (décision R, question Q, écran N ou E, contradiction C). Sauf mention contraire, il appartient au module 2. Ceux qui relèvent d'un autre module portent son numéro dans le plan, qui compte 19 modules.

### 3.1 Droit

- **M1 · Information du représentant légal (RGPD, art. 14).**
  - PILIQI lit son nom au registre national des entreprises et lui écrit, alors qu'il n'a rien demandé.
  - L'art. 14 § 3 b) demande de l'informer « au plus tard au moment de la première communication à ladite personne » [S1] : c'est le courrier.
  - Aucune règle ne prévoit cette information et le courrier n'est pas dessiné.
  - → R10, N8.
- **M2 · Information des comptes créés par d'autres et du nouveau propriétaire.**
  - Le nom d'un membre est saisi par le propriétaire ou un responsable, et l'adresse d'un expert-comptable par le propriétaire : leurs données ne viennent pas d'eux (art. 14).
  - La personne qui saisit le code du courrier sans avoir inscrit la société (K1) donne son adresse sans aucune information (art. 13).
  - Ni M3, ni M4, ni K1, ni l'e-mail à l'expert-comptable ne renvoient à la politique de confidentialité.
  - → R10, E3, E7, E8.
- **M3 · Rôle de PILIQI pour ces données.**
  - Le cahier des charges fait de PILIQI le sous-traitant de la société (art. 28) pour les données de son activité.
  - Rien ne dit qui répond des comptes, de la connexion, de la vérification et de la preuve d'acceptation des conditions, qui servent des fins propres à l'éditeur (art. 4, 7) [S1].
  - → R10.
- **M4 · Première couche d'information incomplète sur A3.**
  - La règle demande « responsable du traitement, finalités, base légale, durées, droits, contact ». A3 ne nomme ni le responsable ni la base légale, et ne cite que trois droits.
  - A3 ne dit pas non plus que l'adresse IP sert à limiter les inscriptions.
  - → R10, C14, E1.
- **M5 · Conditions générales.**
  - La case d'A3 ne permet ni de les lire ni de les télécharger : seul le pied de page y mène.
  - PILIQI ne garde pas le texte de la version acceptée sous une forme que la société peut retrouver.
  - Aucune règle ne prévoit une nouvelle version.
  - La personne qui devient propriétaire par le code (K1) ne les accepte jamais.
  - Or le Code civil, art. 1127-1, al. 1, demande de mettre les stipulations contractuelles à disposition « d'une manière qui permette leur conservation et leur reproduction ». Entre professionnels, l'art. 1127-3 ne permet de déroger qu'aux 1° à 5° de cet article et à l'art. 1127-2 [S8].
  - → R11, N6, M37.
- **M6 · Durées de conservation.**
  - Aucune durée pour :
    - les demandes d'inscription non suivies ;
    - les inscriptions closes et leurs comptes ;
    - les codes du courrier ;
    - les échanges avec l'INSEE, l'INPI et La Poste ;
    - les sessions, les postes reconnus et les appareils retenus ;
    - la preuve d'acceptation des conditions ;
    - les avis de réception.
  - Trois règles se contredisent (C4, C5). RGPD, art. 5-1-e [S1].
  - → R12.
- **M7 · Témoins.**
  - Aucune liste des témoins posés : session, protection des formulaires, « Rester connecté », postes connus, poste reconnu, appareil retenu.
  - Aucune page « Cookies et traceurs ». D4 ne dit pas ce que fait le témoin de l'appareil retenu, alors que la règle dit « la page le dit ».
  - La CNIL recommande d'informer des traceurs exemptés, par exemple dans la politique relative aux cookies [S4].
  - → R13, E14, partie 9.
- **M8 · Mentions légales.**
  - La page n'est pas dessinée.
  - R6 cite l'art. 6 de la loi n° 2004-575, alors que l'identification de l'éditeur est à l'art. 1-1 depuis la loi n° 2024-449, et les mentions d'un site professionnel à l'art. 19 [S6].
  - → complément de R6, R13, N9, partie 9.
- **M9 · Violation de données.**
  - Aucune procédure pour la notification à la CNIL en 72 heures (art. 33) et l'information des personnes en cas de risque élevé (art. 34) [S1].
  - Aucune procédure non plus pour prévenir la société quand PILIQI agit pour elle (art. 33 § 2), ni pour imposer un nouveau mot de passe à la connexion suivante en cas de soupçon (CNIL 2022-100, § 59 à 61) [S2].
  - → R14, M42.
- **M10 · Mots de passe courants.**
  - La CNIL demande de refuser les mots de passe couramment utilisés et d'en informer la personne (2022-100, § 37) [S2].
  - Aucune règle ni aucun écran ne le prévoit.
  - → complément de R7, E5.
- **M11 · Changement de canal.**
  - La CNIL demande de ne pas envoyer le renouvellement sur un canal « récemment modifié », avec un délai d'attente proportionné (2022-100, § 55) [S2].
  - Aucune règle.
  - → R15, Q9.
- **M12 · Gestion de la double authentification sans second facteur.**
  - La CNIL recommande que « toute opération d'administration ou de gestion » d'un dispositif multifacteur soit conditionnée à une authentification multifacteur (2025-019, § 3.10) [S3].
  - P8 désactive avec le seul mot de passe, et P5 met en service sans rien redemander.
  - → C3, Q2.
- **M13 · Liens renvoyés.**
  - « Renvoyer le lien » (P2, T9) ne dit pas que l'ancien lien cesse de valoir.
  - La CNIL : « Tout nouveau lien généré devrait révoquer les liens précédents » (2022-100, § 58) [S2].
  - → complément de R9.
- **M14 · Droits des personnes.**
  - Aucun chemin ni délai pour l'accès, la rectification, l'effacement, la limitation, l'opposition et la portabilité (art. 15 à 21), à traiter dans le mois (art. 12 § 3) [S1].
  - Aucune règle ne dit non plus ce que l'effacement devient face à la conservation de 10 ans des documents.
  - → R10, Q10.
- **M15 · Langue du contrat et accessibilité.**
  - Aucune décision écrite.
  - Le français est obligatoire pour l'offre et le mode d'emploi d'un service (loi n° 94-665, art. 2) [S13].
  - La directive (UE) 2019/882 vise les services fournis aux consommateurs [S14].
  - → R13.

### 3.2 Besoins des professionnels

Comparé aux logiciels de gestion du marché, sans rien copier :

- **M16 · Appareils connectés et « Déconnecter les autres appareils ».**
  - Absents. La réponse 7 de l'éditeur les écarte de ce module.
  - Fait nouveau : l'étape 15 audite PILIQI selon l'ASVS 5.0.0 niveau 2, dont l'exigence 7.5.2 (niveau 2) demande de voir ses sessions actives et d'y mettre fin [S15].
  - Aucune règle ne dit non plus que changer soi-même son mot de passe dans le profil ferme ses autres sessions : les règles le disent pour un renouvellement, une suspension, un retrait et le mot de passe oublié (R9), et le code le fait déjà (`app/Domain/Tenancy/Actions/ChangerSonMotDePasseAction.php`). Une ligne de `comptes-et-equipe.md` suffit (ASVS 7.4.3 [S15]).
  - → C2, Q3.
- **M17 · Journal des connexions visible par la personne.**
  - Absent ; seule la date de la connexion précédente s'affiche.
  - → Q3.
- **M18 · Alertes de sécurité par e-mail.**
  - Absentes pour une connexion depuis un nouvel appareil, un mot de passe changé, une double authentification désactivée ou des codes de secours régénérés.
  - Le code existant alerte déjà le propriétaire au-delà de 20 échecs par heure (`AlerterDuSeuilDEchecsJob`), sans règle ni écran.
  - → Q4.
- **M19 · Durée des sessions.**
  - Aucune règle pour :
    - la durée d'inactivité ;
    - la durée maximale d'une session ;
    - la durée de « Rester connecté », et si ce choix dispense du code.
  - ASVS 7.3.1 et 7.3.2, niveau 2 [S15].
  - → Q5, E13.
- **M20 · Plus d'application ni de code de secours.**
  - D3 offre « Je n'ai plus de code » sans écran derrière.
  - La règle renvoie à l'accès redonné, mais personne ne redonne l'accès du propriétaire.
  - ASVS 6.4.4 : vérifier l'identité au même niveau qu'à l'inscription [S15].
  - → complément de R8, N1.
- **M21 · Changer d'application et régénérer les codes de secours.**
  - D3 dit « ajoutez de nouveau votre application depuis votre profil », mais aucun écran ni aucun geste ne le permet.
  - « Voir mes codes de secours » ne peut pas marcher, puisque les codes sont hachés (C9).
  - → N3, N4, E15 à E17.
- **M22 · Anti-robot à l'inscription et à « Mot de passe oublié ».**
  - Chaque inscription confirmée déclenche un courrier recommandé payant.
  - Les seules barrières sont la limite par adresse IP, le lien e-mail et un courrier par SIREN.
  - → Q7.
- **M23 · Mots de passe compromis.**
  - Au-delà des mots de passe courants (M10), l'ASVS 6.2.12 (niveau 2) demande de refuser les mots de passe connus des fuites [S15].
  - → Q6.
- **M24 · Clés d'accès (passkeys).**
  - Non prévues ; d'autres logiciels du marché les proposent.
  - → Q8.
- **M25 · Contacter l'éditeur.**
  - Plusieurs textes renvoient à l'éditeur sans dire comment le joindre :
    - M1 : « il s'adresse à l'éditeur » ;
    - K5 : « l'éditeur vous contactera » ;
    - D3 : « Je n'ai plus de code » ;
    - la récupération du compte du propriétaire.
  - La page « Aide » du pied n'est pas dessinée.
  - → N9 (page « Aide et contact »).
- **M26 · Export des données personnelles.**
  - La réponse 7 le renvoie à « l'étape 9 (module 21) », mais le plan s'arrête au module 19 (C6).
  - → Q10.

### 3.3 Écrans et états

- **M27 · Attente après des codes faux.** La règle soumet le code de l'application au régime des essais manqués, mais aucun état ne montre l'attente en D1, D2 ou D3. → N2.
- **M28 · Courrier impossible.**
  - Aucun état ne prévoit le cas où aucune adresse n'est lisible pour le courrier :
    - une association au statut « P » que le registre national des entreprises ne connaît pas ;
    - un registre qui ne donne pas d'adresse.
  - → N7.
- **M29 · Le courrier recommandé lui-même.** Il n'est pas dessiné (code, QR code, objet, information de l'art. 14). → N8.
- **M30 · Nouvelle version des conditions.** Aucun écran ne la fait accepter. → N6.
- **M31 · Pages publiques.**
  - Ni les mentions légales, ni la politique de confidentialité, ni les conditions générales, ni la page « Cookies et traceurs », ni l'aide ne sont dessinées.
  - → N9 à N13 et partie 9.
- **M32 · La règle des trois sortes de caractères.**
  - Décidée le 09/12/2026, elle n'apparaît dans aucun écran de mot de passe. Les mots de passe courants n'y apparaissent pas non plus.
  - → E1, E2, E4 à E11.
- **M33 · Erreurs de texte dans six images acceptées.** V5, L1-lien-avertissement, T8, M2-mot-de-passe-enregistre, P6, et le nom donné aux appareils (D4, P7). → C9 à C16.
- **M34 · E-mails du module 2.**
  - Aucun texte arrêté pour :
    - le lien d'inscription ;
    - l'accusé de réception ;
    - la nouvelle adresse, à la nouvelle et à l'ancienne ;
    - le mot de passe oublié ;
    - le lien de l'expert-comptable ;
    - la transmission (proposition, refus, acceptation) ;
    - la clôture de l'inscription ;
    - la première connexion d'un compte ;
    - l'accès redonné.
  - Plusieurs portent une obligation : l'information de l'art. 14 pour l'expert-comptable, l'accusé de réception de l'art. 1127-2.
  - → liste en partie 6.
- **M35 · États d'arrivée non dessinés.**
  - D4 ne montre que la case « Ne plus demander le code… » cochée, alors que la règle la veut non cochée à l'arrivée.
  - C1 ne dit ni la durée de « Rester connecté » ni son effet sur le code.
  - → E13, E14.

### 3.4 Tables et gestes

Pour chaque table : sa portée, son isolation, ses unicités et la protection des demandes répétées (jeton unique lié au contenu, comme dans `paiements-et-avoirs.md`).

| Repère | Table ou colonne | Ce qui manque | Isolation | Unicités | Jeton |
|---|---|---|---|---|---|
| M36 | `appareils_retenus` (nouvelle) | Colonnes : id, uuid, `societe_id`, `user_id`, `jeton_hache` (SHA-256 d'un secret de 256 bits posé dans le témoin), `libelle` (« Ordinateur personnel · Firefox », tiré du navigateur), `cree_le`, `expire_le` (30 jours), `derniere_utilisation_le`, `retire_le`. P7 en affiche une ligne sans que le plan ait de table. | `BelongsToSociete` ; clé composée (`societe_id`, `user_id`) vers `users` ; lu à la connexion avant toute société ouverte : nouvelle lecture permise (M45) | `jeton_hache` unique dans tout PILIQI : empreinte d'un secret aléatoire, jamais montrée ni révélée | `appareil.retenir` se fait dans `connexion.deux_facteurs`, qui porte déjà son jeton ; `appareil.retirer` : jeton |
| M37 | `versions_conditions` et `acceptations_conditions` (nouvelles) | Versions : id, `type` (conditions générales ou politique de confidentialité), `version`, `publiee_le`, `en_vigueur_le`, `fichier` (PDF), `empreinte` SHA-256 ; en ajout seul. Acceptations : id, `societe_id`, `user_id`, `version_id`, `acceptee_le` (UTC), `origine` (inscription, code du courrier, nouvelle version, transmission) ; en ajout seul. | Versions : table de l'éditeur, lue par tous (texte public) ; acceptations : `BelongsToSociete`, clé composée vers `users` | (`societe_id`, `user_id`, `version_id`) unique | `conditions.accepter` : jeton |
| M38 | `demandes_inscription` | Colonnes : `version_conditions_id` et `conditions_acceptees_le`, `declaration_le` (« Je déclare agir pour cette entreprise »), `mot_de_passe_hache` (le mot de passe ne doit jamais être dans `donnees`, même chiffré), `adresse_ip` rangée à part (limite par adresse IP, effacée avec la demande) ; purge (R12) ; pas d'uuid alors que le lien la désigne. | Table d'avant toute société, lue seulement par son lien (M45) | `jeton_hache` unique | `inscription.demander` : la réponse est la même ; une demande répétée ne renvoie pas un second e-mail dans la minute |
| M39 | `transmissions_propriete` | Colonne `refusee_le` (refus décidé le 09/12/2026) ; une seule proposition en attente par société (index unique partiel sur `societe_id` où `acceptee_le`, `annulee_le` et `refusee_le` sont vides, une proposition expirée étant close par la tâche qui la constate) ; `jeton_hache` remplacé à chaque renvoi. | `BelongsToSociete` | une en attente par société | `transmission.refuser`, `transmission.renvoyer_lien` : jeton |
| M40 | `codes_de_secours`, `codes_confirmation` | `codes_de_secours.empreinte char(64)` avec unicité (`user_id`, `empreinte`) laisse croire à un SHA-256 sans sel. Un code « T4KD-9WQ2 » (8 caractères parmi 32) vaut 40 bits : en dessous de 112 bits, l'ASVS 6.5.2 demande un hachage de mot de passe salé [S15]. Il faut un hachage salé (argon2id), retirer l'unicité, et ajouter `lot` (pour invalider l'ancien lot) et `utilise_le`. Même chose pour le code du courrier (XXXX-XXXX-XXXX, 60 bits) : lu par SIREN, au plus deux codes actifs, comparés un à un. | `BelongsToSociete` (codes de secours) ; codes du courrier : par SIREN, lecture permise existante | aucune sur l'empreinte | `codes_de_secours.regenerer` : jeton ; la réponse rejouée montre le même lot tant que « Terminer » n'est pas fait (voir R8) |
| M41 | `doubles_authentifications` | Un état « en préparation » (secret tiré, pas encore confirmé), distinct d'« en service » ; `derniere_utilisation_le` ; `reinitialisee_le` et `reinitialisee_par` (accès redonné) ; le remplacement du secret au changement d'application. | `BelongsToSociete` | `user_id` unique (existante) | `deux_facteurs.preparer`, `activer`, `desactiver`, `changer_application`, `reinitialiser` : jeton |
| M42 | `users` | Le déclencheur `users_sessions_fermees_sans_retour` ne fait monter `numero_des_sessions` qu'à la suspension, au retrait et à l'accès redonné, alors que le code ferme toutes les sessions à chaque écriture du mot de passe (`SessionsDesComptes`) : la base doit l'imposer aussi au changement de mot de passe, au mot de passe oublié, au changement d'application, à la désactivation de la double authentification et à la transmission (la session courante reprend le nouveau numéro, ASVS 7.2.4). `jeton_acces_redonne` (uuid en clair) doit être haché comme tout jeton de lien. Une colonne `doit_changer_mot_de_passe_le` sert R14. | `BelongsToSociete` | inchangées | — |
| M43 | `connexions` (nouvelle, seulement si Q3 reçoit la réponse a ou b) | id, `societe_id`, `user_id`, `instant`, `resultat` (réussie, refusée au code), `appareil` (libellé), `poste_reconnu_id` ou `appareil_retenu_id`, `session_id` ; adresse IP rangée à part selon `TraceDuVisiteur`, effacée après 1 an. Les échecs sur un identifiant inconnu ne s'y écrivent pas (la limitation les compte ailleurs). | `BelongsToSociete` ; clé composée vers `users` | — | écrite par le geste de connexion |
| M44 | Gestes absents du plan | Voir la liste ci-dessous. | — | — | — |
| M45 | Lectures permises avant toute société ouverte (`isolation-et-lectures.md`) | À ajouter : l'appareil retenu que désigne le témoin, pour le seul compte qui se connecte ; le compte que désigne le lien de « Mot de passe oublié » ; la demande d'inscription que désigne son lien ; au code du courrier, le compte de la personne inscrite pour ce SIREN, comparé à l'adresse et au mot de passe saisis (K4 révèle qu'une inscription a été faite avec cette adresse, mais seulement à qui tient un code valable) ; la version en vigueur des conditions et de la politique (texte public). | — | — | — |
| M46 | `pieces_verification` | Aucune colonne ne dit comment la pièce est chiffrée (clé de l'enveloppe, algorithme) ; aucune tâche ne l'efface à 30 jours ; la note « S26 à revoir » reste ouverte (C5). | `BelongsToSociete` | — | `verification.deposer_piece` : jeton (existant au plan) |
| M47 | `echanges_interfaces` | Les réponses de l'INSEE, de l'INPI et de La Poste contiennent le nom du représentant légal et des adresses. Aucune durée ni aucune minimisation (R12). | `BelongsToSociete` | — | — |
| M48 | Jeton des gestes existants | Il manque aux gestes du plan dont la réponse perdue trompe la personne ou coûte un courrier. | — | — | voir la liste ci-dessous |

**M44 · Gestes à ajouter au plan** (bouton d'une image acceptée, ou règle, sans geste) :

| Geste | Écran | Jeton | Note |
|---|---|---|---|
| `transmission.refuser` | T2 | oui | Prévient le propriétaire ; la proposition tombe. |
| `transmission.renvoyer_lien` | T9 | oui | Nouveau jeton ; l'ancien lien ne vaut plus. |
| `adresse.renvoyer_lien` | P2 | oui | Idem ; une demande par minute au plus. |
| `adresse.annuler_changement` | P2 | oui | Le lien envoyé ne vaut plus. |
| `verification.reverifier_etablissements` | V2 « Revérifier auprès de l'INSEE » | oui | Appel à l'INSEE ; une fois par heure au plus par société. |
| `verification.demander_nouveau_courrier` (ou `verification.envoyer_courrier` rendu explicite) | V5 | **oui, indispensable** | Une réponse perdue suivie d'un nouvel essai ne doit jamais payer deux courriers. |
| `deux_facteurs.preparer`, `deux_facteurs.activer` | P5, D5 | oui | Voir R8 pour la réponse rejouée. |
| `deux_facteurs.desactiver` | P8 | oui | Selon Q2. |
| `deux_facteurs.changer_application` | N3 | oui | — |
| `codes_de_secours.regenerer` | N4 | oui | — |
| `deux_facteurs.verifier_pour_geste` | N14 | non (n'écrit rien d'autre que l'instant de la preuve) | Signature, accord sur une déclaration de TVA, lien avec un cabinet, gestion de la double authentification. |
| `deux_facteurs.reinitialiser` | accès redonné | oui | Voir R8. |
| `appareil.retirer` | P7 « Retirer » | oui | — |
| `connexion.annuler` | D1 « Annuler la connexion » | non | Oublie l'étape du mot de passe, rien d'autre. |
| `connexion.deconnecter` | D5, M4, X1 « Me déconnecter » | non | — |
| `conditions.accepter` | N6 | oui | — |
| `sessions.fermer_les_autres` | N5 | oui | Seulement selon Q3. |

**M48 · Gestes du plan qui doivent porter un jeton** (la réponse rejouée est la première réponse) :

- `inscription.confirmer_lien` (L3), qui crée la société et paie le courrier ;
- `verification.envoyer_courrier` ;
- `verification.saisir_code`, sans quoi un code déjà servi afficherait « code refusé » à la personne qui vient de valider ;
- `transmission.accepter` ;
- `mot_de_passe.choisir` par un lien ;
- `poste.reconnaitre`.

## 4. Décisions de droit, avec le texte de chaque entrée de `cahier/4`

> Écrites le 09/12/2026 dans `cahier/4` sous les numéros R23 à R28 (R10 devient R23, R11 R24, R12 R25, R13 R26, R14 R27, R15 R28), les compléments de R6 à R9 ajoutés à leurs entrées, et dans les règles (`comptes-et-equipe.md`, `inscription-et-verification.md`, `emails-audit-fichiers.md`, `developpement.md`, `ecrans.md`). Les questions Q1 à Q11 restent à l'éditeur.

Les entrées suivent le format de R6 à R9. Les textes sont prêts à copier dans `cahier/4-a-faire-verifier-par-un-professionnel.md`, à la suite de R9, avec leurs lignes du tableau récapitulatif à la fin de cette partie. Les compléments de R6 à R9 s'ajoutent à ces entrées sous leur numéro.

### Texte de R10

```markdown
## R10 · Données personnelles de l'inscription et de la connexion : qui en répond, ce que chacun apprend

**Question.** Pour les comptes, la connexion, la double authentification, la vérification de la société et la preuve des conditions acceptées, PILIQI est-il responsable du traitement ou sous-traitant de la société ? Que doit apprendre chaque personne, y compris celle dont PILIQI reçoit les données d'un autre ?

**Décision de Claude.**
- Le partage des rôles :
  - l'éditeur de PILIQI est responsable du traitement de ces données, qu'il traite pour ses propres fins ;
  - il reste sous-traitant de la société pour les données de son activité, comme le dit le cahier des charges.
- L'information des personnes :
  - chaque personne reçoit une information courte là où PILIQI obtient ses données, avec un renvoi à la politique de confidentialité ;
  - la personne dont les données viennent d'un autre la reçoit au premier contact : le représentant légal par le courrier recommandé, un membre à sa première connexion, un expert-comptable dans l'e-mail de son lien.

**Pourquoi**

- Les deux rôles et leur application ici :
  - le responsable du traitement détermine « les finalités et les moyens du traitement », et le sous-traitant traite « pour le compte du responsable du traitement » (RGPD, art. 4, 7 et 8) ;
  - protéger les comptes, vérifier qu'une société s'inscrit elle-même et prouver le contrat sont des fins de l'éditeur, pas de la société.
- Le moment de l'information :
  - données collectées auprès de la personne : au moment où elles sont obtenues (RGPD, art. 13, § 1 et 2) ;
  - données reçues d'un autre (le nom du représentant légal lu au registre national des entreprises, le nom d'un membre saisi par la société, l'adresse d'un expert-comptable saisie par le propriétaire) : « au plus tard au moment de la première communication à ladite personne » (art. 14, § 3, b) ;
  - dans ce second cas, l'information dit aussi les catégories de données et leur source (art. 14, § 1, d, et § 2, f).
- Les bases légales :
  - le contrat avec la société (art. 6, § 1, b), pour le compte du propriétaire ;
  - l'intérêt légitime de l'éditeur (art. 6, § 1, f), pour la sécurité des comptes, la vérification de la société et la preuve. Pour la CNIL, c'est la base légale « la plus commune » des opérations de sécurité informatique (délibération n° 2025-019 du 20 mars 2025, § 3.2).
- Le délai de réponse : une demande d'exercice des droits reçoit sa réponse « dans un délai d'un mois à compter de la réception de la demande » (art. 12, § 3).
- La forme de l'information : la CNIL admet de la donner à plusieurs étapes, dont l'inscription et la mise en service d'un facteur d'authentification, par un lien vers une notice complète (délibération n° 2025-019, § 3.9).

**Ce que PILIQI fait**

1. La politique de confidentialité partage les rôles :
   - l'éditeur est responsable du traitement pour les comptes, la connexion, la double authentification, la vérification de la société, la preuve des conditions acceptées et le journal d'audit de ces gestes ;
   - pour les données de l'activité de la société, il agit pour elle, en sous-traitant.
2. Une information courte, qui renvoie à la politique, figure :
   - sur la page du propriétaire à l'inscription (responsable, finalités, bases légales, durées, droits, réclamation à la CNIL) ;
   - sur la page du code du courrier, pour la personne qui y choisit son adresse ;
   - sur la page et dans l'e-mail du lien de l'expert-comptable ;
   - à la première connexion d'un membre ;
   - à la mise en service de la double authentification.
3. Le courrier recommandé porte l'information au représentant légal :
   - qui écrit et pourquoi ;
   - quelles données (nom, qualité, adresse du siège) et d'où elles viennent (registre national des entreprises, ou répertoire Sirene pour une association) ;
   - combien de temps elles sont gardées et quels sont ses droits ;
   - comment signaler une inscription qu'il n'a pas demandée.
4. Les droits s'exercent :
   - par la page « Aide et contact » ou par courrier à l'éditeur ;
   - avec une réponse dans le mois.

   L'effacement ne touche ni ce que la loi oblige à garder ni la preuve d'un contrat en cours.
5. Règles : `comptes-et-equipe.md` (« Inscription d'une société », « Premier mot de passe »), `inscription-et-verification.md` (« Courrier recommandé »), `ecrans.md` (« Chaque page publique… »).

**Ce sur quoi repose la décision (à confirmer)**

- Le partage des rôles (responsable pour les comptes, la sécurité et la vérification ; sous-traitant pour l'activité de la société) est une analyse de Claude. Le contrat de sous-traitance (RGPD, art. 28, § 3, a à h) reste à écrire dans les conditions générales (cahier des charges, ENF-16).
- Pour un membre, la société qui l'emploie reste tenue de l'informer en tant qu'employeur.

**Questions au professionnel**

- Ce partage des rôles convient-il ?
- L'information de l'art. 14 imprimée sur le courrier recommandé suffit-elle, sans envoi séparé ?

**État.** Décision prise le 09/12/2026 (étude de complétude du module 2). Maquette à mettre à jour : inscription, code du courrier, lien de l'expert-comptable, première connexion, mise en service de la double authentification, courrier recommandé, politique de confidentialité. Réponse en attente.
```

### Texte de R11

```markdown
## R11 · Conditions générales : lecture, conservation, version acceptée, nouvelle version

**Question.** Comment PILIQI met-il ses conditions générales à disposition, garde-t-il la version acceptée et fait-il accepter une nouvelle version ?

**Décision de Claude.**
- Les conditions se lisent et se téléchargent en PDF depuis la case qui les fait accepter.
- PILIQI garde chaque version avec son empreinte, et chaque acceptation.
- La société retrouve à tout moment la version qu'elle a acceptée.
- Une nouvelle version s'accepte par le propriétaire à sa connexion suivante.
- La personne qui devient propriétaire par le code du courrier les accepte à son tour.

**Pourquoi**

- Qui propose à titre professionnel un service par voie électronique « met à disposition les stipulations contractuelles applicables d'une manière qui permette leur conservation et leur reproduction » (Code civil, art. 1127-1, al. 1).
- Entre professionnels, l'art. 1127-3 permet seulement de déroger aux 1° à 5° de l'art. 1127-1 et à l'art. 1127-2. Le premier alinéa de l'art. 1127-1 s'applique donc.
- Entre professionnels, les conditions générales doivent pouvoir être communiquées sur demande (entreprendre.service-public.gouv.fr, fiche F37351, qui cite le Code de commerce, art. L441-1).
- Une modification des conditions n'engage la société que si elle l'a acceptée : PILIQI doit pouvoir prouver quelle version elle a acceptée, quand, et par qui.

**Ce que PILIQI fait**

1. Sur la page du propriétaire à l'inscription et sur celle du code du courrier :
   - « conditions générales d'utilisation » est un lien qui ouvre le texte, avec « Télécharger (PDF) » ;
   - la version et sa date sont écrites sous la case.
2. Chaque version est enregistrée en ajout seul, avec son PDF et son empreinte SHA-256 ; une version publiée ne change plus.
3. Chaque acceptation garde la version, l'instant (UTC), la société et la personne. L'espace de la société montre la version acceptée et son PDF.
4. Une nouvelle version :
   - le propriétaire la voit à sa première connexion après son entrée en vigueur, puis à chaque connexion jusqu'à ce qu'il l'accepte ;
   - d'ici là, la version précédente continue de s'appliquer ;
   - les conditions elles-mêmes disent ce que devient un refus.
5. La personne qui saisit le code du courrier sans avoir inscrit la société coche les deux cases de l'inscription avant « Valider ».
6. Règles : `comptes-et-equipe.md` (« Inscription d'une société »), `inscription-et-verification.md` (« Propriétaire »).

**Ce sur quoi repose la décision (à confirmer)**

- Le texte des art. 1127-1 et 1127-3 est cité d'après un extrait de Légifrance lu dans un résultat de recherche : la page elle-même a refusé la lecture le 09/12/2026.

**Questions au professionnel**

- Entre professionnels, une nouvelle version doit-elle être acceptée par un clic, ou suffit-il de la notifier avec un délai ?

**État.** Décision prise le 09/12/2026 (étude de complétude du module 2). Maquette à mettre à jour : inscription, code du courrier, nouvelle version, espace de la société. Réponse en attente.
```

### Texte de R12

```markdown
## R12 · Durées de conservation de l'inscription, de la vérification et de la connexion

**Question.** Combien de temps PILIQI garde-t-il chaque donnée de l'inscription, de la vérification et de la connexion ?

**Décision de Claude.** Chaque donnée a sa durée, fixée par sa finalité ; au bout de cette durée, elle s'efface, ou s'anonymise quand un document gardé par la loi la cite.

| Donnée | Gardée | Ensuite |
|---|---|---|
| Demande d'inscription non suivie : adresse, données saisies, empreinte du mot de passe, adresse IP | 30 jours après la fin de validité de son lien | effacée |
| Demande d'inscription suivie | 30 jours après la création de la société | effacée ; ce qu'elle portait vit dans la société |
| Inscription close sans validation : compte, adresse, empreinte du mot de passe, acceptation des conditions, courriers, avis de réception, réponses retenues des registres | 5 ans après la clôture | effacée, l'identifiant restant réservé |
| Société validée : preuves de la vérification (courrier, avis de réception, code saisi, par qui et quand), acceptations des conditions | toute la relation, puis 5 ans après sa fin | effacées |
| Empreinte d'un code du courrier | jusqu'à ce que le code serve, soit remplacé ou expire, puis 30 jours | effacée ; le journal d'audit garde l'événement |
| Pièces déposées pour l'éditeur | jusqu'à sa décision, 30 jours au plus après le dépôt | effacées |
| Réponses brutes de l'INSEE, de l'INPI et de La Poste | 1 an | effacées ; les données retenues restent avec la vérification |
| Adresse IP et navigateur (journal d'audit, connexions) | 1 an | effacés |
| Liens envoyés par e-mail | jusqu'à leur usage ou leur fin, puis 30 jours | effacés |
| Secret de la double authentification | tant qu'elle est en service | effacé à la désactivation ou au remplacement |
| Codes de secours | jusqu'au lot suivant ou à la désactivation | effacés |
| Appareil retenu | jusqu'à son expiration (30 jours) ou son retrait | effacé ; le journal d'audit garde les gestes |
| Session | jusqu'à sa fin ou son expiration | effacée |
| Compte retiré : adresse de contact et empreinte du mot de passe | 5 ans après le retrait | effacées ; le nom reste dans l'historique tant que les documents qui le portent sont gardés |

**Pourquoi**

- Les données sont gardées « pendant une durée n'excédant pas » celle nécessaire à leur finalité (RGPD, art. 5, § 1, e).
- Les traces de journalisation se gardent de 6 à 12 mois dans le cas général, et ni un secret ni un code ne s'y écrit : seul le résultat « succès » ou « échec » (CNIL, délibération n° 2025-019, § 3.7, qui renvoie à la recommandation « journalisation », délibération n° 2021-122 du 14 octobre 2021). PILIQI garde un an, la borne haute, comme `emails-audit-fichiers.md` le fixe déjà.
- Les données d'authentification ne se gardent pas au-delà de la vie du compte (délibération n° 2025-019, § 3.7).
- Les 5 ans répondent au délai pendant lequel une société évincée ou l'éditeur peut agir en justice sur une inscription faite à tort.
- La réintégration d'un compte retiré suit les règles de sa création, avec l'identifiant pour premier mot de passe (`comptes-et-equipe.md`). Elle n'a donc pas besoin de l'ancienne empreinte du mot de passe.
- Le Conseil d'État a jugé légal le décret n° 2021-1362 du 20 octobre 2021, qui oblige les hébergeurs à garder un an les données techniques de connexion (CE, 30 juin 2023, n° 459724). Si PILIQI entrait dans son champ, l'année de conservation de l'adresse IP y répondrait déjà.

**Ce que PILIQI fait**

1. Une tâche planifiée quotidienne efface ou anonymise ce qui a atteint sa durée. Elle filtre chaque requête par société, sauf pour les demandes d'avant toute société, et chaque passage s'inscrit au journal des tâches.
2. La politique de confidentialité reprend ce tableau.
3. Les pièces de la vérification sortent de la conservation de 10 ans des fichiers reçus.
4. Règles : `emails-audit-fichiers.md` (« Fichiers reçus », adresse IP), `inscription-et-verification.md` (« Clôture de l'inscription »), `comptes-et-equipe.md` (« Suspension et retrait »).

**Ce sur quoi repose la décision (à confirmer)**

- Les 5 ans reposent sur la prescription des actions personnelles et des actions entre commerçants (Code civil, art. 2224 ; Code de commerce, art. L110-4), à relire sur Légifrance, qui a refusé la lecture le 09/12/2026.
- Le champ du décret n° 2021-1362 depuis la loi n° 2024-449 (« fournisseurs de services d'hébergement ») n'a pas pu être lu sur Légifrance.

**Questions au professionnel**

- PILIQI, qui garde les documents de ses clients sans les mettre à disposition du public, entre-t-il dans le champ du décret n° 2021-1362 ?
- Cinq ans après la clôture d'une inscription sans validation, est-ce trop long ?

**État.** Décision prise le 09/12/2026 (étude de complétude du module 2). Règles à mettre à jour (`emails-audit-fichiers.md`, correction S161 du plan). Réponse en attente.
```

### Texte de R13

```markdown
## R13 · Pages publiques : mentions légales, témoins, langue, accessibilité

**Question.** Que doivent dire les pages publiques de PILIQI, faut-il un bandeau de consentement aux témoins, en quelle langue, et avec quelle accessibilité ?

**Décision de Claude.**
- Quatre pages, reliées depuis le pied ou depuis la politique : mentions légales complètes, politique de confidentialité, conditions générales, page « Cookies et traceurs » qui liste chaque témoin.
- Aucun bandeau : tous les témoins de PILIQI servent la connexion ou sa sécurité.
- Tout est en français.
- Les pages publiques visent le niveau AA des WCAG 2.1, sans déclaration d'accessibilité obligatoire.

**Pourquoi**

- L'éditeur d'un service en ligne s'identifie sur son site (loi n° 2004-575 du 21 juin 2004, art. 1-1, issu de la loi n° 2024-449 du 21 mai 2024 ; sanctions : art. 1-2). Le site d'un professionnel porte aussi les mentions de l'art. 19 de la même loi. D'après la fiche F37351 d'entreprendre.service-public.gouv.fr (vérifiée le 13/10/2026), ces mentions sont :
  - la dénomination, la forme juridique et le capital ;
  - l'adresse du siège, l'e-mail et le téléphone ;
  - le numéro au RCS ou au RNE ;
  - le numéro de TVA ;
  - le directeur de la publication ;
  - le nom, l'adresse et le téléphone de l'hébergeur.
- Les témoins :
  - un traceur strictement nécessaire au service demandé est exempté de consentement, dont les traceurs d'authentification et « ceux visant à assurer la sécurité du mécanisme d'authentification » (loi n° 78-17, art. 82 ; CNIL, lignes directrices, délibération n° 2020-091 du 17 septembre 2020) ;
  - la CNIL recommande d'informer de leur existence, par exemple dans la politique relative aux cookies (questions-réponses de la CNIL, n° 18).
- La langue : le français est obligatoire dans l'offre, la présentation et le mode d'emploi d'un service (loi n° 94-665 du 4 août 1994, art. 2).
- L'accessibilité : la directive (UE) 2019/882, appliquée depuis le 28 juin 2025, vise les services fournis aux consommateurs. PILIQI ne vend qu'à des professionnels.

**Ce que PILIQI fait**

1. Les pages publiques :
   - le pied garde ses quatre liens (Mentions légales, Politique de confidentialité, Conditions générales d'utilisation, Aide) ;
   - la politique de confidentialité mène à « Cookies et traceurs » ;
   - la case « Ne plus demander le code sur cet appareil » dit, en une phrase, le témoin qu'elle pose.
2. Les témoins : la page « Cookies et traceurs » liste chaque témoin, avec son nom, sa finalité et sa durée. Tout nouveau traceur qui ne sert ni la connexion ni sa sécurité (mesure d'audience, par exemple) se soumet d'abord à l'éditeur, avec son consentement et son bandeau.
3. Les textes et le contrat sont en français.
4. Les pages publiques suivent les WCAG 2.1 niveau AA (`ecrans.md`).
5. Règles : `ecrans.md` (« Chaque page publique… »), `comptes-et-equipe.md` (« Ne plus demander le code… »).

**Ce sur quoi repose la décision (à confirmer)**

- L'art. 1-1 de la loi de 2004 est cité d'après la fiche F37351 : Légifrance a refusé la lecture le 09/12/2026.
- Que la directive (UE) 2019/882 ne touche pas un service vendu seulement à des professionnels est une lecture de son champ, « services fournis aux consommateurs » ; sa transposition française n'a pas pu être lue.

**Questions au professionnel**

- Un logiciel vendu seulement à des professionnels doit-il publier une déclaration d'accessibilité ?

**État.** Décision prise le 09/12/2026 (étude de complétude du module 2). Maquette à mettre à jour : pages publiques, « Ne plus demander le code ». Réponse en attente.
```

### Texte de R14

```markdown
## R14 · Violation de données et mots de passe compromis

**Question.** Que fait PILIQI quand des données sont perdues, volées ou consultées sans droit, ou quand des mots de passe sont peut-être compromis ?

**Décision de Claude.** Une procédure de l'éditeur, écrite et testée avant la mise en production :
- un registre de chaque violation ;
- la notification à la CNIL en 72 heures pour les données dont l'éditeur est responsable ;
- l'alerte de chaque société touchée pour les données qu'il traite pour elle ;
- l'information des personnes en cas de risque élevé ;
- un nouveau mot de passe imposé à la connexion suivante.

**Pourquoi**

- Une violation de données est une violation de la sécurité qui entraîne, de manière accidentelle ou illicite, la destruction, la perte, l'altération, la divulgation ou l'accès non autorisé (RGPD, art. 4, 12).
- Les obligations de l'éditeur :
  - le responsable notifie la violation à l'autorité de contrôle dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance, sauf si elle n'engendre pas de risque (art. 33, § 1) ;
  - il documente toute violation (art. 33, § 5) ;
  - il la communique aux personnes concernées en cas de risque élevé (art. 34, § 1), sauf dans les cas de l'art. 34, § 3 ;
  - pour les données qu'il traite pour la société, le sous-traitant la notifie à celle-ci dans les meilleurs délais (art. 33, § 2).
- Pour les mots de passe, la CNIL demande (délibération n° 2022-100, § 59 à 61) :
  - d'informer sans délai la personne et de lui permettre de renouveler son mot de passe ;
  - de lui imposer de le modifier à sa prochaine connexion ;
  - de lui conseiller de changer ce mot de passe sur les autres services où elle l'utilise.

**Ce que PILIQI fait**

1. La procédure de l'éditeur « Violation de données » tient le registre. Elle prévient :
   - la CNIL en 72 heures ;
   - chaque société touchée, par un e-mail à son propriétaire et dans son « À faire » ;
   - les personnes, en cas de risque élevé.
2. Sur les comptes désignés par l'éditeur, en cas de soupçon de compromission :
   - les sessions se ferment ;
   - la personne choisit un nouveau mot de passe à sa connexion suivante, avant toute autre page (`doit_changer_mot_de_passe_le`) ;
   - un message lui dit pourquoi et lui conseille de changer ce mot de passe ailleurs.
3. Si les secrets de la double authentification sont touchés, elle est remise à zéro et la personne la met de nouveau en service.
4. Chaque geste de la procédure s'inscrit au journal d'audit.
5. Règles : `comptes-et-equipe.md` (« Connexion »), `developpement.md` (sécurité), `emails-audit-fichiers.md` (journal d'audit).

**Ce sur quoi repose la décision (à confirmer)**

- Le délai de 72 heures et les exceptions de l'art. 34, § 3, sont lus sur cnil.fr (texte du RGPD).

**Questions au professionnel**

- La société doit-elle être prévenue de toute violation qui touche ses données, ou seulement de celles qui l'obligent elle-même à notifier ?

**État.** Décision prise le 09/12/2026 (étude de complétude du module 2). Procédure de l'éditeur, écran du nouveau mot de passe imposé et colonne `doit_changer_mot_de_passe_le` à ajouter. Réponse en attente.
```

### Texte de R15

```markdown
## R15 · Changement de l'adresse de connexion : prévenir l'ancienne, attendre avant un renouvellement

**Question.** Après un changement de l'adresse de connexion du propriétaire, PILIQI peut-il aussitôt envoyer un lien de « Mot de passe oublié » à la nouvelle adresse ?

**Décision de Claude.**
- Non, pas aussitôt : pendant un délai après la confirmation de la nouvelle adresse, « Mot de passe oublié » n'envoie rien à cette adresse, avec la même réponse que d'habitude.
- L'ancienne adresse est prévenue, avec un moyen de signaler un changement que la personne n'a pas fait.
- La durée du délai se décide en Q9.

**Pourquoi**

- La CNIL demande trois choses (délibération n° 2022-100, § 55) :
  - « il ne doit pas être possible d'envoyer le nouveau mot de passe sur un canal de communication récemment modifié », avec un délai d'attente proportionné aux risques d'usurpation ;
  - toute modification du canal est notifiée sur tous les canaux validés, y compris celui qui a été modifié ;
  - un lien de renouvellement vaut ici le nouveau mot de passe : il permet d'en choisir un.

**Ce que PILIQI fait**

1. L'e-mail à l'ancienne adresse annonce le changement (déjà prévu). Il ajoute : « Ce n'est pas vous ? Écrivez à l'éditeur depuis la page Aide et contact : votre compte sera protégé. »
2. Pendant le délai :
   - « Mot de passe oublié » ne part pas vers la nouvelle adresse, et la page affiche la même réponse que d'habitude ;
   - le propriétaire qui a perdu son mot de passe passe par la procédure de récupération de l'éditeur.
3. Règles : `comptes-et-equipe.md` (« Profil », « Liens envoyés par e-mail »).

**Ce sur quoi repose la décision (à confirmer)**

- PILIQI demande déjà le mot de passe actuel pour changer l'adresse, et le lien se suit connecté. Le délai n'est donc qu'une défense de plus, que la CNIL recommande.

**Questions au professionnel**

- Aucune.

**État.** Décision prise le 09/12/2026 (étude de complétude du module 2). Durée à fixer par l'éditeur (Q9). Maquette à mettre à jour (M1). Réponse en attente.
```

### Complément de R6 (à ajouter à l'entrée existante)

- **Pourquoi, troisième point, à remplacer par :**
  - « L'éditeur d'un service en ligne s'identifie sur le site (loi n° 2004-575 du 21 juin 2004, art. 1-1, issu de la loi n° 2024-449 du 21 mai 2024 ; sanctions : art. 1-2). Le site d'un professionnel porte aussi les mentions de l'art. 19 (fiche F37351 d'entreprendre.service-public.gouv.fr, vérifiée le 13/10/2026). »
  - L'ancien renvoi à l'art. 6 est périmé : cet article ne vise plus que les fournisseurs de services intermédiaires.
- **Ce sur quoi repose la décision, à compléter par :**
  - « L'art. 1127-1, al. 1 (conditions générales conservables et reproductibles), s'applique même entre professionnels, l'art. 1127-3 ne permettant d'y déroger que pour les 1° à 5° (extrait de Légifrance lu dans un résultat de recherche le 09/12/2026). Voir R11. »
  - « L'information courte d'A3 doit encore nommer le responsable du traitement et la base légale, citer tous les droits et la réclamation à la CNIL : voir R10. »
- **État, à compléter par :** « Complétée le 09/12/2026 (étude de complétude du module 2). »

### Complément de R7 (à ajouter à l'entrée existante)

- **Décision de Claude, à compléter par :** « Les mots de passe courants sont refusés, d'après une liste gardée dans PILIQI, sans appel à aucun service extérieur. »
- **Pourquoi, à compléter par :** « Les mots de passe connus comme couramment utilisés ne devraient pas être acceptés, et la personne doit être informée que les plus courants sont refusés (délibération n° 2022-100, § 37). Un refus explique sa raison et rappelle la règle (§ 36). »
- **Ce que PILIQI fait, nouveau point avant « Règle » :**
  - « Une liste versionnée dans le dépôt réunit les mots de passe les plus courants : au moins les 10 000 premiers des listes publiques, plus les mots propres au service (piliqi, le nom de la société, son SIREN, l'identifiant).
  - Un mot de passe qui y figure, sans tenir compte des majuscules, est refusé par le message « Ce mot de passe est trop courant : choisissez-en un autre. »
  - Chaque écran de mot de passe porte la ligne « Pas un mot de passe courant ». »
- **État, à compléter par :** « Complétée le 09/12/2026 ; le refus des mots de passe connus des fuites dépend de Q6. »

### Complément de R8 (à ajouter à l'entrée existante)

- **Pourquoi, à compléter par :**
  - « La délibération n° 2025-019 du 20 mars 2025 est confirmée (PDF de la CNIL, « Version adoptée le 20 mars 2025 », lu le 09/12/2026).
  - Les lignes directrices sur les traceurs restent celles de la délibération n° 2020-091 du 17 septembre 2020. La recommandation n° 2020-092 a été modifiée par la délibération n° 2025-131 du 18 décembre 2025 (consentement sur plusieurs terminaux), sans toucher aux traceurs d'authentification.
  - Les codes de secours de moins de 112 bits se hachent avec un algorithme de hachage de mots de passe salé (OWASP ASVS 5.0.0, 6.5.2 ; référentiel technique, non une loi).
  - Quand un facteur est perdu, l'identité se vérifie au même niveau qu'à l'inscription (ASVS 6.4.4). »
- **Ce que PILIQI fait, nouveaux points avant « Règle » :**
  - « Plus d'application ni de code :
    - un membre de la société obtient de qui lui redonne l'accès la remise à zéro de sa double authentification, inscrite au journal d'audit ;
    - un membre du cabinet l'obtient de la même façon, en présence de qui la redonne ;
    - le propriétaire passe par la procédure de récupération de l'éditeur, par courrier recommandé au siège ;
    - après une remise à zéro, les appareils retenus du compte sont retirés et ses sessions fermées. »
  - « Mise en service :
    - si la réponse qui montre les dix codes se perd, la page rejouée tire un nouveau lot et invalide le précédent, tant que « Terminer » n'est pas fait ;
    - un lot n'est en service qu'après « Terminer ». »
  - « Les codes de secours et le code du courrier sont hachés un à un avec un sel (argon2id). »
- **Ce sur quoi repose la décision, à remplacer par :** « Les numéros des délibérations sont confirmés. La désactivation avec le seul mot de passe s'écarte de la délibération n° 2025-019, § 3.10 : voir la contradiction C3 et la question Q2. »
- **État, à compléter par :** « Complétée le 09/12/2026 (étude de complétude du module 2). »

### Complément de R9 (à ajouter à l'entrée existante)

- **Ce que PILIQI fait, point 2, à compléter par :** « Un lien renvoyé (nouvelle adresse, transmission de la propriété, mot de passe oublié) remplace le précédent, qui ne vaut plus. »
- **Pourquoi, à compléter par :** « La session de l'interface de renouvellement ne dépasse pas 24 heures. Les liens sont à usage unique, et tout nouveau lien généré devrait révoquer les précédents (délibération n° 2022-100, § 35 et 58). »
- **État, à compléter par :** « Complétée le 09/12/2026. »

### Lignes du tableau récapitulatif

```markdown
| R10 | Données personnelles de l'inscription et de la connexion | L'éditeur est responsable du traitement des comptes, de la connexion, de la vérification et de la preuve des conditions, et sous-traitant pour l'activité de la société ; information courte là où les données sont obtenues ; art. 14 sur le courrier recommandé ; droits traités dans le mois | `comptes-et-equipe.md`, `inscription-et-verification.md`, `ecrans.md` | Décision prise le 09/12/2026 ; maquette à mettre à jour ; réponse en attente |
| R11 | Conditions générales : lecture, conservation, nouvelle version | Lien et PDF depuis la case ; versions et acceptations gardées ; nouvelle version acceptée par le propriétaire à sa connexion ; acceptation au code du courrier | `comptes-et-equipe.md`, `inscription-et-verification.md` | Décision prise le 09/12/2026 ; maquette à mettre à jour ; réponse en attente |
| R12 | Durées de conservation du module 2 | Tableau des durées ; adresse IP 1 an ; preuves de la vérification 5 ans après la fin de la relation ; pièces 30 jours au plus, hors des 10 ans des fichiers reçus | `emails-audit-fichiers.md`, `inscription-et-verification.md`, `comptes-et-equipe.md` | Décision prise le 09/12/2026 ; règles à mettre à jour ; réponse en attente |
| R13 | Pages publiques : mentions, témoins, langue, accessibilité | Mentions de la loi de 2004 (art. 1-1 et 19) ; page « Cookies et traceurs », aucun bandeau ; tout en français ; WCAG 2.1 AA sans déclaration obligatoire | `ecrans.md`, `comptes-et-equipe.md` | Décision prise le 09/12/2026 ; maquette à mettre à jour ; réponse en attente |
| R14 | Violation de données et mots de passe compromis | Registre ; CNIL en 72 heures ; société prévenue ; personnes informées en cas de risque élevé ; nouveau mot de passe imposé | `comptes-et-equipe.md`, `developpement.md`, `emails-audit-fichiers.md` | Décision prise le 09/12/2026 ; procédure à écrire ; réponse en attente |
| R15 | Changement de l'adresse de connexion | Ancienne adresse prévenue avec un recours ; délai avant tout lien de renouvellement vers la nouvelle adresse (durée en Q9) | `comptes-et-equipe.md` | Décision prise le 09/12/2026 ; durée à fixer ; réponse en attente |
```

## 5. Questions pour l'éditeur

Chaque question se lit seule. L'option recommandée vient en premier. Aucune ne bloque le travail : en attendant la réponse, le module suit l'option recommandée, sauf mention contraire.

### Q1 · Double authentification obligatoire : pour qui ?

**Le contexte.**
- Aujourd'hui, la double authentification est « proposée à tout compte d'une société », obligatoire pour tout compte d'un cabinet d'expertise comptable, et se désactive avec le mot de passe (`comptes-et-equipe.md`).
- L'étape 15 de la feuille de route prévoit pourtant la « double authentification des propriétaires et administrateurs » (contradiction C1).
- L'audit de l'étape 15 suit l'ASVS 5.0.0 niveau 2, dont l'exigence 6.3.3 demande un second facteur, sauf écart documenté.
- La CNIL recommande le second facteur pour les opérations à risque, et de le « permettre sans l'imposer » pour les opérations à faible risque (délibération n° 2025-019, § 3.1).
- Le propriétaire et les administrateurs voient et règlent toute la société : ventes, TVA, équipe.

**Les options.**
- **a. Recommandée :** obligatoire pour le propriétaire et pour tout administrateur, proposée aux autres comptes.
  - Elle se met en service à la première connexion après l'inscription ou la nomination, avec l'écran D5, dont le texte s'adapte : « Votre rôle exige la double authentification. »
  - Ces comptes ne peuvent pas la désactiver.
  - Conséquences :
    - l'étape 15 et l'ASVS sont tenus ;
    - une étape de plus dans les premières étapes (V1) ;
    - P8 est caché pour ces rôles ;
    - un propriétaire qui perd son téléphone et ses codes passe par la procédure de récupération de l'éditeur (N1).
- **b. Obligatoire pour le propriétaire seulement**, proposée aux autres.
  - Conséquences : un administrateur, qui peut presque tout, reste protégé par son seul mot de passe ; l'écart à l'ASVS 6.3.3 s'écrit dans le rapport d'audit pour ce rôle.
- **c. La règle actuelle reste**, et l'étape 15 se corrige.
  - Conséquences : rien à redessiner ; l'écart à l'ASVS 6.3.3 s'écrit dans le rapport d'audit pour tous les comptes d'une société.

### Q2 · Gérer la double authentification : avec le mot de passe seul, ou aussi avec un code ?

**Le contexte.**
- Aujourd'hui, la mise en service (P5) ne redemande rien, et la désactivation (P8) demande le seul mot de passe.
- La CNIL recommande que « toute opération d'administration ou de gestion » de la double authentification soit conditionnée à une double authentification au moins aussi robuste (délibération n° 2025-019, § 3.10, contradiction C3).
- L'ASVS 7.5.1 (niveau 2) demande une authentification complète avant de changer un réglage du second facteur.

**Les options.**
- **a. Recommandée :** chaque geste demande le mot de passe actuel, plus un code quand la double authentification est déjà en service.
  - Désactiver, changer d'application et générer de nouveaux codes de secours : mot de passe actuel et code de l'application (ou un code de secours).
  - Mettre en service : mot de passe actuel et premier code.
  - Conséquences :
    - P5 et P8 changent ;
    - N3 et N4 suivent cette règle ;
    - une personne qui n'a plus son application passe par N1 ;
    - la recommandation de la CNIL et l'ASVS sont tenus.
- **b. La règle actuelle reste** (mot de passe seul pour désactiver, rien pour mettre en service).
  - Conséquences :
    - qui apprend le mot de passe peut retirer le second facteur, ce qui lui ôte son sens ;
    - qui prend une session ouverte peut mettre en service sa propre application et empêcher le titulaire de se reconnecter ;
    - l'écart s'écrit dans R8 et dans le rapport d'audit.

### Q3 · Appareils connectés et journal des connexions

**Le contexte.**
- Le 09/12/2026, l'éditeur a écarté « Se déconnecter partout » de ce module (réponse 7).
- Fait nouveau : l'audit de l'étape 15 suit l'ASVS 5.0.0 niveau 2, dont l'exigence 7.5.2 (niveau 2) demande que chacun voie ses sessions actives et puisse mettre fin à l'une ou à toutes, après avoir redonné un facteur.
- Les logiciels de gestion du marché montrent souvent ces deux listes.

**Les options.**
- **a. Recommandée :** une section « Vos appareils et connexions » dans le profil (N5, module 2).
  - Elle montre les appareils connectés, chacun avec « Déconnecter », plus « Déconnecter tous les autres appareils », qui demande le mot de passe.
  - Elle montre aussi les 20 dernières connexions : date, appareil, poste reconnu ou appareil de confiance, réussie ou non.
  - Conséquences :
    - une table `connexions` (M43), dont l'adresse IP s'efface après un an ;
    - le libellé de l'appareil gardé avec la session ;
    - l'ASVS est tenu ;
    - les phrases correspondantes des pages publiques peuvent s'écrire (parties 9 et 10).
- **b. Le seul bouton « Déconnecter tous les autres appareils »**, avec le mot de passe, sans liste ni journal.
  - Conséquences : moins à construire ; l'écart à l'ASVS 7.5.2 (voir ses sessions) s'écrit dans le rapport d'audit ; aucune phrase sur le journal dans les pages publiques.
- **c. La réponse du 09/12/2026 reste** : rien maintenant, le tout placé au module 19 (« Écrans communs et finition »).
  - Conséquences : l'écart s'écrit dans le rapport d'audit jusque-là ; aucune phrase sur ces points dans les pages publiques.

### Q4 · Alertes de sécurité par e-mail

**Le contexte.**
- Aujourd'hui, seuls ces avis sont décidés : l'ancienne adresse est prévenue d'un changement d'adresse, et le propriétaire est prévenu de la première connexion de chaque compte et des accès redonnés.
- Le code existant prévient aussi le propriétaire au-delà de 20 échecs par heure sur un compte, sans que cet avis soit écrit dans une règle.
- Un membre n'a pas d'adresse de connexion, mais peut donner une adresse de contact facultative.

**Les options.**
- **a. Recommandée :** un e-mail à la personne, à son adresse si elle en a une, à chacun de ces gestes :
  - connexion depuis un appareil jamais vu (hors postes reconnus) ;
  - mot de passe changé ;
  - double authentification désactivée ou remise à zéro ;
  - nouveaux codes de secours ;
  - adresse changée (déjà prévu).

  Le propriétaire reçoit en plus l'alerte du seuil d'échecs, écrite dans les règles. Chaque e-mail dit quoi, quand et depuis quel appareil, sans l'identifiant, et finit par « Ce n'est pas vous ? Changez votre mot de passe dans votre profil, ou écrivez à l'éditeur. »
  - Conséquences : six textes d'e-mail, et la mémoire des appareils déjà vus (le témoin `postes_connus` existe déjà, un an).
- **b. Seulement** le mot de passe changé et la double authentification désactivée.
  - Conséquences : moins d'e-mails ; une connexion depuis un appareil volé passe inaperçue.
- **c. Rien de plus** que les avis déjà décidés.

### Q5 · Durée des sessions et « Rester connecté »

**Le contexte.**
- Aucune règle ne fixe la durée d'une session, ni la durée de « Rester connecté », ni si ce choix dispense du code de la double authentification.
- L'ASVS 7.3.1 et 7.3.2 (niveau 2) demandent une fin de session après une inactivité et une durée maximale, décidées et documentées.
- Une caisse reste ouverte toute une journée de travail.

**Les options.**
- **a. Recommandée :**
  - sur un poste reconnu : fin après 12 heures d'inactivité, et au plus 16 heures après la connexion ;
  - ailleurs : fin après 2 heures d'inactivité, et au plus 12 heures après la connexion ;
  - « Rester connecté » (le propriétaire, sur un appareil personnel) : 30 jours. Le code de la double authentification se redemande à la fin des 30 jours de l'appareil de confiance, ou à chaque connexion si l'appareil n'est pas de confiance.

  Après la fin d'une session, la page dit « Votre session a pris fin : reconnectez-vous. » et la saisie en cours d'un formulaire non envoyé reste dans le navigateur.
  - Conséquences : texte de C1 (E13), réglages par type de poste, ASVS tenu.
- **b. Une seule règle partout** : 8 heures d'inactivité, 24 heures au plus ; « Rester connecté » 30 jours.
  - Conséquences : plus simple ; une session oubliée sur un ordinateur partagé reste ouverte plus longtemps.
- **c. Les réglages actuels de Laravel restent** (fin après 120 minutes d'inactivité, sans durée maximale).
  - Conséquences : une caisse se déconnecte pendant une pause ; l'écart à l'ASVS 7.3.2 s'écrit dans le rapport d'audit.

### Q6 · Règles du mot de passe et écarts à l'ASVS niveau 2

**Le contexte.**
- Le 09/12/2026, l'éditeur a décidé « au moins 8 caractères, dont trois au moins des quatre sortes », d'après le premier exemple du cas n° 2 de la CNIL (délibération n° 2022-100, § 42).
- Le premier mot de passe d'un compte est son identifiant, utilisable seulement depuis un poste reconnu.
- L'audit de l'étape 15 suit l'ASVS 5.0.0 niveau 2, qui pose trois exigences contraires à ces règles :
  - 6.2.5 (niveau 1) refuse toute règle de composition ;
  - 6.4.1 (niveau 1) veut un premier mot de passe tiré au hasard et vite expiré ;
  - 6.2.12 (niveau 2) veut refuser les mots de passe connus des fuites.
- La CNIL admet d'autres exemples de 50 bits, comme une phrase de passe de cinq mots.

**Les options.**
- **a. Recommandée :** les règles décidées restent, avec deux ajouts.
  - Premier ajout, une seconde voie : « au moins 15 caractères, sans autre règle » (au-delà de 50 bits).
  - Second ajout : les 100 000 mots de passe les plus fréquents des fuites publiques sont refusés, d'après une liste gardée dans le dépôt, sans appel à aucun service extérieur.
  - Deux écarts s'écrivent dans le rapport d'audit, justifiés : 6.2.5 (la règle de la CNIL est gardée pour les mots de passe courts) et 6.4.1 (l'identifiant comme premier mot de passe, limité aux postes reconnus).
  - Au moins 64 caractères sont acceptés, sans troncature (ASVS 6.2.8 et 6.2.9).
  - Conséquences : chaque écran de mot de passe montre les deux voies.
- **b. Passage aux règles de l'ASVS** : au moins 15 caractères sans règle de composition, mots de passe des fuites refusés, premier mot de passe tiré au hasard et valable 7 jours.
  - Conséquences : les règles décidées le 08/12 et le 09/12 changent ; des mots de passe plus longs à taper à la caisse ; la remise du premier mot de passe change.
- **c. Les règles restent telles quelles**, avec seulement la liste des mots de passe courants (R7).
  - Conséquences : trois écarts à l'ASVS s'écrivent dans le rapport d'audit.

### Q7 · Anti-robot à l'inscription, au mot de passe oublié et au code du courrier

**Le contexte.**
- Chaque inscription confirmée paie un courrier recommandé.
- Les barrières décidées :
  - une limite d'inscriptions par adresse IP ;
  - le lien envoyé à l'adresse e-mail ;
  - un courrier par SIREN tant qu'une inscription attend.
- Les règles refusent tout site tiers dans les pages (`ecrans.md`) et soumettent à l'éditeur tout service extérieur qui reçoit des données (`outillage.md`).

**Les options.**
- **a. Recommandée :** un test anti-robot calculé par le navigateur (preuve de travail de quelques secondes), servi par PILIQI lui-même, sans site tiers ni image à reconnaître, sur la demande d'inscription (A3), « Mot de passe oublié » (M1) et la page du code (K1).
  - Conséquences : une bibliothèque libre ajoutée selon la règle des paquets ; rien n'est envoyé à un tiers ; rien n'est à lire, ce qui est accessible.
- **b. Les seules barrières décidées.**
  - Conséquences : rien à construire ; un robot qui change d'adresse IP et d'adresse e-mail peut encore faire partir des courriers payants pour des SIREN réels.
- **c. Un test d'un service extérieur** (images à reconnaître).
  - Conséquences : il faut lever pour lui la règle des sites tiers ; des données partent à ce service ; il est moins accessible.

### Q8 · Clés d'accès (passkeys)

**Le contexte.**
- Les clés d'accès (norme WebAuthn) remplacent ou complètent le code de l'application ; plusieurs logiciels du marché les proposent.
- Les règles ne les prévoient pas, et n'admettent pas de SSO tant que l'éditeur ne le demande pas.

**Les options.**
- **a. Recommandée :** après la mise en production, d'abord comme second facteur à côté de l'application, puis comme connexion sans mot de passe pour le propriétaire.
  - Conséquences : rien dans ce module ; une table et des écrans plus tard.
- **b. Dans ce module, comme second facteur.**
  - Conséquences : une table `cles_d_acces`, deux écrans du profil et un écran de connexion de plus.
- **c. Jamais.**

### Q9 · Délai après un changement de l'adresse de connexion

**Le contexte.**
- La CNIL demande de ne pas envoyer de quoi renouveler le mot de passe vers un canal « récemment modifié », avec un délai proportionné (délibération n° 2022-100, § 55 ; décision R15).
- PILIQI demande déjà le mot de passe actuel pour changer l'adresse, et le lien de confirmation se suit connecté.

**Les options.**
- **a. Recommandée : 72 heures** après la confirmation de la nouvelle adresse.
  - Conséquences : un propriétaire qui oublie son mot de passe dans ces trois jours passe par la procédure de récupération de l'éditeur.
- **b. 7 jours.**
  - Conséquences : plus sûr, plus de cas pour l'éditeur.
- **c. Aucun délai.**
  - Conséquences : l'écart à la recommandation s'écrit dans R15.

### Q10 · Export des données personnelles : où ?

**Le contexte.**
- Le 09/12/2026, l'éditeur a répondu que l'export se conçoit « avec l'étape 9 (module 21) ». Le plan lu (commit 3804615f) s'arrête au module 19 (contradiction C6).
- L'étape 9 de la feuille de route couvre « export et anonymisation des clients, durées de conservation… sort des sociétés jamais validées ».
- La portabilité vaut pour les données qu'une personne a fournies, traitées pour un contrat par des procédés automatisés (RGPD, art. 20, § 1).
- La réversibilité de la société (export complet en 30 jours) est déjà décidée (`outillage.md`).

**Les options.**
- **a. Recommandée :** « Télécharger mes données » dans le profil (module 2), pour les données du compte de la personne (identité, adresses, connexions, appareils de confiance, acceptations des conditions), en JSON et en PDF.
  - L'export de la société (clients, documents) reste au module 11 (« téléchargements par période ») avec la réversibilité.
  - Conséquences : un geste et une ligne dans le profil ; les demandes faites à l'éditeur se raréfient.
- **b. Sur demande à l'éditeur, sans écran**, avec une réponse dans le mois.
  - Conséquences : rien à construire ; chaque demande se traite à la main.
- **c. Tout au module 19.**

### Q11 · Adresse du courrier recommandé, et courrier impossible

**Le contexte.**
- Les textes ne disent pas la même chose (contradiction C7) :
  - la règle et les écrans A4, V1, V2 et V5 disent « à l'adresse officielle du siège » ;
  - les écrans A2-diffusion-partielle et L1-lien-diffusion-partielle, ainsi que R5, disent « à l'adresse que le registre national des entreprises donne au représentant légal ».
- Pour un entrepreneur individuel, l'adresse du représentant peut être son domicile, que la diffusion partielle cache au public.
- Aucun état ne prévoit le cas où aucune adresse n'est lisible.

**Les options.**
- **a. Recommandée :** toujours l'adresse officielle du siège.
  - Elle est lue au registre national des entreprises, ou au répertoire Sirene pour une association que le registre ne connaît pas, entrepreneur individuel compris.
  - Pour une unité en diffusion partielle, V2 et V5 ne montrent avant la validation que le nom du destinataire et sa commune, jamais la voie.
  - Si aucune adresse n'est lisible : la société est créée, aucun courrier ne part, l'éditeur est prévenu et le dépôt de pièces s'ouvre aussitôt (N7).
  - Conséquences : les textes A2 et L1 changent (E12), V2 et V5 aussi (E18), et R5 se précise.
- **b. L'adresse du représentant légal** lue au registre pour un entrepreneur individuel, le siège pour toute autre société.
  - Conséquences : la règle change ; le courrier peut aller au domicile alors que l'entreprise exerce ailleurs ; le reste comme en a.

## 6. Écrans nouveaux à dessiner

Chaque écran suit la maquette du nouveau PILIQI. Les messages entre guillemets entrent au catalogue. Un geste qui ne change que l'affichage n'appelle pas le serveur.

### N1 · D6 « Vous n'avez plus de code » (module 2)

- **Accès.** Depuis le lien « Je n'ai plus de code » de D3, après le mot de passe : la personne est donc déjà identifiée.
- **En-tête.** Comme D1 : initiales, nom, rôle et société.
- **Titre.** « Vous n'avez plus de code ».
- **Texte, selon le compte :**
  - **Propriétaire :** « Personne d'autre que vous ne peut redonner l'accès au compte du propriétaire. Demandez à l'éditeur la récupération de votre accès : il enverra un courrier recommandé au représentant légal de votre société, à l'adresse officielle de son siège. Le code de ce courrier vous rendra l'accès et remettra à zéro votre double authentification. »
  - **Administrateur, responsable, vendeur ou observateur :** « Demandez à la personne qui gère votre compte de vous redonner l'accès : votre double authentification sera remise à zéro, puis vous la mettrez de nouveau en service. »
  - **Membre d'un cabinet :** « Demandez au propriétaire du cabinet de vous redonner l'accès, en sa présence : votre double authentification sera remise à zéro, puis vous la mettrez de nouveau en service. »
  - **Expert-comptable de la société :** « Demandez au propriétaire de la société de vous redonner l'accès : il vous enverra un nouveau lien, puis vous mettrez de nouveau en service la double authentification. »
- **Boutons.**
  - Propriétaire : « Écrire à l'éditeur », qui ouvre N13 avec l'objet « Récupération de l'accès du propriétaire » (affichage seul).
  - Tous : « Revenir au code de l'application » (affichage seul) et « Annuler la connexion » (`connexion.annuler`).

### N2 · D7 « Double authentification · attente » (module 2)

- **Mise en page.** Celle de D1, ou de D3 pour un code de secours.
- **Alerte.** « Trop d'essais manqués : patientez 2 minutes avant de réessayer. Votre compte n'est pas bloqué. » La durée suit le régime décidé : 2 minutes après 5 essais, doublée à chaque série.
- **Pendant l'attente.**
  - Le champ et « Vérifier » sont inactifs.
  - Le décompte tourne dans le navigateur, sans appel au serveur.
  - « Utiliser un code de secours » et « Annuler la connexion » restent actifs.

### N3 · P13 « Changer d'application d'authentification » (module 2)

- **Accès.** Bouton « Changer d'application » de P7. Le panneau s'ouvre dans le profil, comme P5.
- **Titre.** « Changer d'application d'authentification ».
- **Texte.** « Votre nouvelle application remplacera l'ancienne, qui ne donnera plus de code valable. Vos codes de secours restent valables. »
- **Étapes.**
  - 1 « Confirmez votre identité » : « Mot de passe actuel » et « Code de votre application actuelle ou code de secours » (selon Q2).
  - 2 « Scannez ce QR code », avec la clé à saisir à la main.
  - 3 « Saisissez le code à six chiffres » de la nouvelle application.
- **Boutons.** « Annuler », « Remplacer l'application » (`deux_facteurs.changer_application`).
- **Réussite.** « Votre nouvelle application est réglée. Vos appareils de confiance ont été retirés et vos autres sessions fermées. »
- **Refus.** « Le mot de passe est incorrect. » ; « Ce code n'est pas valable. Il change toutes les 30 secondes : vérifiez que l'heure de votre téléphone est réglée automatiquement, puis saisissez le code affiché. » ; état d'attente de N2.

### N4 · P14 « Nouveaux codes de secours » (module 2)

- **Accès.** Bouton « Générer de nouveaux codes » de P7, qui remplace « Voir mes codes de secours ».
- **Étape 1.**
  - Texte : « Dix nouveaux codes remplaceront les anciens, qui ne vaudront plus. »
  - Champs : « Mot de passe actuel » et « Code de votre application ».
  - Boutons : « Annuler », « Générer de nouveaux codes » (`codes_de_secours.regenerer`).
- **Étape 2.**
  - Écran de P6 : « Vos codes de secours », les dix codes, « Copier », « Imprimer », « Télécharger », la case « J'ai gardé ces codes en lieu sûr. » et « Terminer », inactif tant que la case n'est pas cochée.
  - Le texte d'aide suit le rôle (voir E15).
- **Avertissement dans P7 quand il reste 3 codes ou moins.** « Il vous reste 3 codes de secours : générez-en de nouveaux. »

### N5 · P15 « Vos appareils et connexions » (module 2, seulement si Q3 reçoit la réponse a)

- **Section du profil**, sous « Appareils de confiance ».
- **Tableau « Connectés maintenant ».**
  - Colonnes : appareil (« Ordinateur · Firefox · Windows »), dernière activité, mention « Cet appareil », bouton « Déconnecter » (`sessions.fermer_les_autres` pour une seule session).
  - Bouton sous le tableau : « Déconnecter tous les autres appareils », qui ouvre « Confirmez avec votre mot de passe », avec « Annuler » et « Déconnecter ».
- **Tableau « Vos 20 dernières connexions ».** Date et heure, appareil, « Poste reconnu · Lyon · Les Halles » ou « Appareil de confiance », résultat (« Réussie », « Code refusé »).
- **Texte.** « Une connexion que vous ne reconnaissez pas ? Changez votre mot de passe, puis déconnectez les autres appareils. »
- **État vide.** « Aucun autre appareil n'est connecté. »

### N6 · C6 « Les conditions générales changent » (module 2)

- **Accès.** Après la connexion du propriétaire, avant toute autre page, à chaque connexion jusqu'à son choix.
- **Titre.** « Les conditions générales changent ».
- **Texte.** « La version du [date] remplace celle du [date], que votre société a acceptée le [date]. Tant que vous ne l'avez pas acceptée, la version précédente s'applique. »
- **Contenu.**
  - La liste des changements, écrite par l'éditeur.
  - Les liens « Lire la nouvelle version », « Télécharger (PDF) » et « Version acceptée (PDF) ».
  - La case non cochée « J'accepte les conditions générales d'utilisation de PILIQI, version du [date]. »
- **Boutons.** « Accepter et continuer » (`conditions.accepter`, inactif tant que la case n'est pas cochée) ; « Plus tard » (affichage seul, continue vers l'espace).

### N7 · L3-lien-adresse-introuvable « Courrier impossible » (module 2)

- **Mise en page.** Celle de L3-lien-confirmation.
- **Alerte, avant « Confirmer ».** « Aucune adresse n'est lisible pour envoyer le courrier recommandé : le registre ne donne pas l'adresse du siège de votre entreprise. Vous pouvez créer votre société : aucun courrier ne partira, l'éditeur sera prévenu, et vous pourrez lui déposer des pièces depuis la page « Vérification ». »
- **Boutons.** « Retour » et « Confirmer » (`inscription.confirmer_lien`).
- **Ensuite.** V2 montre « Des pièces pour l'éditeur : possible » dès la création.

### N8 · Le courrier recommandé (module 2, document PDF de format A4)

- **En-tête.** Identité de l'éditeur (mentions de la partie 9).
- **Destinataire.** « [Nom du représentant légal], [qualité] de [dénomination] », puis l'adresse officielle du siège.
- **Objet.** « Vérification de l'inscription de [dénomination] dans PILIQI ».
- **Texte.** « Le [date], une personne a demandé l'inscription de votre entreprise, SIREN [SIREN], dans PILIQI, logiciel de facturation et de caisse. Pour la valider, saisissez le code ci-dessous sur [adresse de la page du code], ou scannez le QR code. Ce code vaut 30 jours, jusqu'au [date], et ne sert qu'une fois. La personne qui le saisit devient propriétaire de l'inscription. Si vous n'avez pas demandé cette inscription, ne saisissez pas ce code : sans lui, l'inscription sera close le [date] et votre SIREN libéré. Vous pouvez aussi le signaler à l'éditeur : [contact]. »
- **Encadré.** Le code au format XXXX-XXXX-XXXX et le QR code.
- **Bas de page.** L'information de l'art. 14 (partie 9, PC17).
- **Variante.** Pour une procédure de l'éditeur (K6), l'objet et le texte changent, par exemple « Récupération de l'accès du propriétaire ».

### N9 à N13 · Pages publiques (module 2)

- **Les cinq pages.**
  - N9 « Mentions légales » ;
  - N10 « Politique de confidentialité » ;
  - N11 « Conditions générales d'utilisation » ;
  - N12 « Cookies et traceurs » ;
  - N13 « Aide et contact ».
- **Mise en page.** Celle des pages publiques du module : en-tête PILIQI, « Déjà inscrit ? Se connecter », pied à quatre liens.
- **En haut de chaque page.** Son titre et « Version du [date] ».
- **Textes.** Ceux de la partie 9.
- **N11.**
  - Boutons « Télécharger (PDF) » et « Versions précédentes ».
  - La liste des versions, chacune avec sa date et son PDF.
- **N12.** Le tableau des témoins : nom, à quoi il sert, durée, posé quand.
- **N13.**
  - Sans formulaire, donc sans table.
  - L'adresse e-mail et l'adresse postale de l'éditeur.
  - Les cas les plus fréquents, chacun en une phrase : « Je n'ai plus accès au compte du propriétaire » ; « Mon entreprise a été inscrite sans moi » ; « Le courrier recommandé n'arrive pas » ; « Exercer mes droits sur mes données ».

### N14 · « Confirmez avec la double authentification » (module 2, fenêtre commune)

- **Usage.** Pour chaque geste qui exige la double authentification, même sur un appareil de confiance :
  - accord sur une déclaration de TVA (module 10) ;
  - lien avec un cabinet (module 13) ;
  - signature (modules 16 et 17) ;
  - gestion de la double authentification (module 2).
- **Titre.** « Confirmez avec la double authentification ».
- **Texte.** « Ce geste demande le code de votre application, même sur un appareil de confiance. »
- **Contenu.** Six cases du code, lien « Utiliser un code de secours ».
- **Boutons.** « Annuler », « Confirmer » (`deux_facteurs.verifier_pour_geste`).
- **États.** Code refusé (texte de D2) et attente (N2).

### Écrans acceptés à modifier (22 modifications, 38 images)

| Repère | Images | Ce qui change |
|---|---|---|
| E1 | A3-inscription-proprietaire | « conditions générales d'utilisation » devient un lien vers N11, avec « Télécharger (PDF) » ; l'information courte devient le texte PC0 de la partie 9 ; deux lignes s'ajoutent aux règles : « Au moins trois sortes : majuscules, minuscules, chiffres, caractères spéciaux » et « Pas un mot de passe courant » (avec la voie des 15 caractères si Q6 reçoit la réponse a). |
| E2 | A3-mot-de-passe-refus | Deux refus de plus : « Le mot de passe doit mêler au moins trois sortes de caractères : majuscules, minuscules, chiffres, caractères spéciaux. » et « Ce mot de passe est trop courant : choisissez-en un autre. » |
| E3 | K1, K2, K3, K5 | Sous « Votre compte », pour la personne qui choisit son adresse : les deux cases non cochées (conditions avec leur lien ; « Je déclare agir pour cette entreprise. »), les lignes des règles du mot de passe et l'information courte PC0b. |
| E4 | K4 | Lignes des règles sous « Confirmation du mot de passe ». |
| E5 | M2-nouveau-mot-de-passe, M2-nouveau-mot-de-passe-refus | Lignes et refus d'E1 et E2. |
| E6 | M2-mot-de-passe-enregistre | « Votre mot de passe est enregistré : vous pouvez vous connecter. Toutes vos sessions ouvertes ont été fermées. » Pour le lien d'un expert-comptable après un accès redonné, s'ajoute : « Le propriétaire de la société en est prévenu. » (C11) |
| E7 | M3-expert-comptable-lien | Lignes des règles ; information courte PC0c. |
| E8 | M4-premier-mot-de-passe, M4-mot-de-passe-refus | Lignes des règles ; information courte PC0d. |
| E9 | P1, P9, P10 | Aide du mot de passe : « Au moins 8 caractères, dont trois sortes ; ni votre identifiant, ni un seul caractère répété, ni une suite de chiffres, ni un mot de passe courant. » |
| E10 | P4 | Lignes des règles ; dans le profil du propriétaire, la phrase devient « Vos autres sessions se ferment à l'enregistrement. » (le propriétaire n'a pas à être prévenu de son propre changement). |
| E11 | P5 | « Mot de passe actuel » avant le premier code (Q2) ; information courte PC0e. |
| E12 | A2-diffusion-partielle, L1-lien-diffusion-partielle | « … le courrier recommandé partira au représentant légal, à l'adresse officielle du siège lue au registre national des entreprises. » (Q11) |
| E13 | C1-connexion, C1-connexion-proprietaire, C2-connexion-erreur, C2-connexion-forme, C3-connexion-attente, C4-connexion-poste-non-reconnu, C5-connexion-compte-ferme | Aide de « Rester connecté » : « Compte du propriétaire seulement, sur un appareil personnel, pendant 30 jours. Jamais sur un poste reconnu d'un établissement. » (durée selon Q5). |
| E14 | D1-2fa-code, D4-2fa-appareil | D1 montre la case quand l'appareil est personnel ; D4 est dessiné case non cochée, avec l'aide « Appareil personnel seulement. Un témoin, posé seulement si vous cochez, retient cet appareil 30 jours ; il ne sert qu'à cela. Vous le retirez à tout moment dans votre profil, sous « Appareils de confiance ». » (C10) |
| E15 | P6-profil-codes-de-secours | Aide selon le rôle : propriétaire, « Sans application ni code, l'accès se retrouve par la procédure de récupération de l'éditeur. » ; autres comptes, « Sans application ni code, demandez à qui gère votre compte de vous redonner l'accès. » (C17) ; le bouton du bloc devient « Générer de nouveaux codes » (C9). |
| E16 | P7-profil-2fa-en-service | « Voir mes codes de secours » devient « Générer de nouveaux codes » ; ajout de « Changer d'application » ; avertissement de N4 quand il reste 3 codes ou moins. |
| E17 | P8-profil-2fa-desactiver | « Code de votre application ou code de secours » sous « Mot de passe actuel » (Q2) ; la section est cachée pour un rôle où la double authentification est obligatoire (Q1). |
| E18 | V2-verification-attente, V5-nouveau-courrier | V5 : le destinataire est celui du Garage Lambert, pas celui de la Brasserie du Quai (C15) ; pour une unité en diffusion partielle, V2 et V5 ne montrent que le nom du destinataire et sa commune (Q11). |
| E19 | V7-depot-de-pieces | « Formats acceptés : PDF, JPG, PNG, HEIC (photo d'iPhone, convertie en JPEG), 10 Mo au plus. » (C12) |
| E20 | T8-transmission-proposer-refus | « … ou, dans un cabinet d'expertise comptable, à un membre du cabinet actif. » (C13) |
| E21 | L1-lien-avertissement | SIRET de l'établissement du Dr A. K. pris sur son SIREN 003 344 553 (C16). |
| E22 | D3-2fa-secours | « Je n'ai plus de code » mène à N1 ; « ajoutez de nouveau votre application depuis votre profil » devient « changez d'application depuis votre profil, ou générez de nouveaux codes » ; le nombre de codes restants est lu, pas fixé à 6. |

### E-mails du module 2 à écrire (textes absents des images)

Chacun part sans l'identifiant de connexion et porte le pied « PILIQI · [éditeur] · Politique de confidentialité ».

1. **Lien d'inscription** (24 heures).
2. **Accusé de réception** après la création de la société :
   - société créée, courrier parti, lien de la page « Vérification » (Code civil, art. 1127-2, R6) ;
   - PDF de la version des conditions acceptée, joint (R11).
3. **Nouvelle adresse :**
   - à la nouvelle, le lien de 24 heures ;
   - à l'ancienne, l'avis, avec « Ce n'est pas vous ? » (R15).
4. **Mot de passe oublié** (60 minutes).
5. **Lien de l'expert-comptable** (7 jours), avec l'information courte PC0c.
6. **Transmission de la propriété :**
   - la proposition (24 heures) ;
   - au propriétaire, le refus et l'acceptation.
7. **Clôture de l'inscription**, sans l'identifiant.
8. **Première connexion d'un compte**, au propriétaire.
9. **Accès redonné et premier mot de passe choisi ensuite**, au propriétaire.
10. **Alertes de sécurité** (selon Q4).
11. **Violation de données** (R14).

## 7. Contradictions

Pour chacune, les deux textes, puis ce que l'étude propose. Le protocole veut qu'une contradiction entre la maquette, le cahier et les règles se soumette à l'éditeur : chaque proposition attend son accord.

**C1 · Qui doit avoir la double authentification**

- Feuille de route, étape 15 : « … et export des archives signées indépendant du moteur, double authentification des propriétaires et administrateurs ; audit de sécurité interne selon l'OWASP ASVS 5.0.0, niveau 2… »
- `cahier/5-plan-de-construction.md`, ligne 2487 : « la double authentification des propriétaires et des administrateurs que demande l'étape 15, dans la forme de S79 codée en L07. »
- `comptes-et-equipe.md` : « obligatoire pour tout compte d'un cabinet, redemandée à chaque signature d'un signataire, proposée à tout compte d'une société » ; et « là où elle n'est pas obligatoire, se désactive avec le mot de passe (décision du 09/12/2026) ». Image P8 : « Désactiver la double authentification ».
- Proposition : Q1, option a.

**C2 · L'audit de l'étape 15 (ASVS 5.0.0 niveau 2) et les règles du module**

- Étape 15 : « audit de sécurité interne selon l'OWASP ASVS 5.0.0, niveau 2 ».
- Les exigences touchées, chacune avec la règle ou l'écran qu'elle contredit :
  - ASVS 7.5.2 (niveau 2), voir ses sessions et y mettre fin : réponse 7 du 09/12/2026, « « Se déconnecter partout » et l'export des données personnelles : pas dans ce module » ;
  - ASVS 7.3.1 et 7.3.2 (niveau 2), fin de session après une inactivité et une durée maximale : aucune règle ;
  - ASVS 6.2.5 (niveau 1), aucune règle de composition : `comptes-et-equipe.md`, « dont trois au moins des quatre sortes » ;
  - ASVS 6.4.1 (niveau 1), premier mot de passe aléatoire et vite expiré : « un compte créé par la société a pour premier mot de passe son identifiant » et « Pour un vendeur ou un observateur, ce mot de passe n'expire pas » ;
  - ASVS 6.2.12 (niveau 2), mots de passe des fuites refusés : aucune règle ;
  - ASVS 7.5.1 (niveau 2), authentification complète avant de changer un réglage du second facteur : P5 ne redemande rien.
- Proposition : Q3, Q5, Q6 et Q2. Chaque écart retenu s'écrit dans le rapport d'audit, avec sa justification.

**C3 · Gérer la double authentification avec le seul mot de passe**

- CNIL, délibération n° 2025-019, § 3.10 : « La CNIL recommande que toute opération d'administration ou de gestion d'une solution d'authentification multifacteur soit conditionnée à une authentification multifacteur ayant elle-même au moins la même robustesse. »
- `comptes-et-equipe.md` : « là où elle n'est pas obligatoire, se désactive avec le mot de passe (décision du 09/12/2026) ».
- Proposition : Q2, option a.

**C4 · Durée du journal des accès**

- Plan, module 2, correction S161 : « durées de conservation affichées : opérations 10 ans, journal des accès 5 ans, données de vérification 5 ans après la fin de la relation ».
- `emails-audit-fichiers.md` : « L'adresse IP et le navigateur, du journal d'audit comme du journal des événements de la caisse, sont rangés à part, jamais dans un contenu signé, et effacés après 1 an. »
- Proposition (R12) :
  - le journal des accès garde ses lignes sans adresse IP ni navigateur aussi longtemps que le journal d'audit ;
  - l'adresse IP et le navigateur s'effacent après un an, borne haute de la CNIL (6 à 12 mois) ;
  - S161 se corrige en « journal des accès : adresse IP et navigateur 1 an ».

**C5 · Pièces de la vérification : 10 ans ou 30 jours**

- `emails-audit-fichiers.md` : « toute pièce reçue, d'où qu'elle vienne, est contrôlée avant d'être enregistrée : … pièce de la vérification de la société… » ; puis « Le fichier reçu se garde tel quel, octet pour octet, avec son empreinte SHA-256 et l'instant de sa réception (UTC), pendant 10 ans ».
- `inscription-et-verification.md` : « (un extrait Kbis ou du registre national des entreprises de moins de trois mois et une pièce d'identité du représentant légal, chiffrés), effacées dès sa décision et au plus tard 30 jours après leur dépôt ».
- `cahier/2-base-de-donnees/pieces_verification.md` : « S26 : garder l'original tel qu'il est reçu, à côté de la copie nettoyée, est à revoir après l'étude des points de loi. »
- Proposition (R12) :
  - les pièces de la vérification sortent de la règle des 10 ans, qui sert l'original d'une facture (S26, CIBS L. 216-38) ;
  - l'antivirus les contrôle toujours ;
  - elles restent chiffrées et s'effacent dès la décision, au plus tard 30 jours après le dépôt ;
  - la note S26 de `pieces_verification` se clôt.

**C6 · Le module de l'export des données**

- `en-cours/images-module-2/LISEZMOI.md`, réponse 7 : « l'export se conçoit avec l'étape 9 (module 21). »
- `PLAN-BASE-DANS-LE-NAVIGATEUR.md` (commit 3804615f) : le dernier module est « ### Module 19 · Écrans communs et finition ».
- Proposition : Q10. Si un plan plus récent compte des modules 20 et 21, la contradiction tombe ; il faut alors le lier dans la réponse 7.

**C7 · Adresse du courrier recommandé**

- `inscription-et-verification.md` : « envoie aussitôt, par l'API de La Poste, une lettre recommandée avec avis de réception au nom du représentant légal …, à l'adresse officielle du siège ». A4 : « Au représentant légal, à l'adresse officielle du siège ». V2 : « Nom lu au registre national des entreprises (INPI) ; adresse officielle du siège. »
- A2-diffusion-partielle : « le courrier recommandé partira à l'adresse que le registre national des entreprises donne au représentant légal ». L1-lien-diffusion-partielle : « Le courrier recommandé part toujours à l'adresse que le registre national des entreprises (INPI) donne au représentant légal ».
- Proposition : Q11, option a.

**C8 · « Ce compte ne peut pas se connecter. » et la réponse unique**

- Image C5-connexion-compte-ferme : « Ce compte ne peut pas se connecter. »
- `comptes-et-equipe.md` : « Une seule réponse, qui ne révèle rien, pour toute erreur de connexion (identifiant ou adresse inconnus, mot de passe faux) ». `app/Filament/App/Pages/Auth/Connexion.php` : « la même réponse, au même délai, pour un identifiant inconnu, … un compte suspendu ou retiré ».
- Proposition, règle à écrire :
  - C5 ne s'affiche qu'après un mot de passe juste, à qui le connaît donc déjà ;
  - avec un mot de passe faux, un compte suspendu ou retiré reçoit la réponse unique ;
  - le code existant change en conséquence ;
  - un test vérifie les deux cas.

**C9 · « Voir mes codes de secours »**

- `comptes-et-equipe.md` : « dix codes de secours à usage unique, montrés une seule fois et enregistrés hachés ». P6 : « ils ne s'afficheront plus ».
- P6, P7, P8 : bouton « Voir mes codes de secours ».
- Proposition : E15, E16, N4. Le bouton devient « Générer de nouveaux codes ».

**C10 · Trois noms pour les appareils**

- D4 : « Vous le retirez à tout moment dans votre profil, sous « Appareils reconnus ». »
- P7 : section « Appareils de confiance ».
- Règles et P1 : « Postes reconnus » (ordinateurs de l'établissement).
- Proposition :
  - « Appareils de confiance » pour les appareils où le code n'est pas redemandé ;
  - « Postes reconnus » pour les ordinateurs d'un établissement ;
  - « Appareils reconnus » disparaît (E14).

**C11 · « Le propriétaire est prévenu du changement »**

- M2-mot-de-passe-enregistre : « Toutes vos sessions ouvertes ont été fermées. Le propriétaire est prévenu du changement. »
- M1-mot-de-passe-oublie : « Le propriétaire reçoit un lien pour choisir un nouveau mot de passe. » ; `comptes-et-equipe.md` : « le propriétaire est prévenu de chaque renouvellement qu'il n'a pas fait lui-même ».
- Proposition : E6.

**C12 · Formats des pièces déposées**

- V7 : « Formats acceptés : PDF, JPG, PNG, 10 Mo au plus. »
- `emails-audit-fichiers.md` : « Un HEIC (photo d'iPhone) s'accepte et se convertit en JPEG à la réception ».
- Proposition : E19.

**C13 · « Collaborateur » ou « membre du cabinet »**

- T8-transmission-proposer-refus : « ou, dans un cabinet d'expertise comptable, à un collaborateur actif. »
- `comptes-et-equipe.md` : « dans un cabinet d'expertise comptable, à un membre du cabinet actif, aux mêmes conditions ».
- Proposition : E20.

**C14 · L'information courte d'A3**

- `comptes-et-equipe.md` : « au-dessus du bouton, une information courte sur les données personnelles (responsable du traitement, finalités, base légale, durées, droits, contact) renvoie à la politique de confidentialité ».
- A3 : « PILIQI traite votre adresse e-mail et votre mot de passe (haché) pour créer votre compte. Vos droits d'accès, de rectification et d'effacement, la durée de conservation et le contact de l'éditeur sont dans la politique de confidentialité. »
- Proposition : E1, avec le texte PC0 de la partie 9.

**C15 · Le destinataire du courrier du Garage Lambert**

- V5 (Garage Lambert, SIREN 009 324 625) : « Destinataire du courrier : Étienne Garnier, Président de la SAS Brasserie du Quai, 8 quai des Tonneliers, 33000 Bordeaux ».
- V2 (Brasserie du Quai, SIREN 006 371 298) : le même destinataire, à juste titre.
- Proposition : E18.

**C16 · Le SIRET du cabinet du Dr A. K.**

- L1-lien-avertissement : « DR A. K. · SIREN 003 344 553 » ; puis « 006 371 298 00015 · 86.21Z Activité des médecins généralistes ».
- Un SIRET commence par le SIREN de son entreprise (9 premiers chiffres).
- Proposition : E21.

**C17 · Les codes de secours du propriétaire perdus**

- P6 : « Sans application ni code, l'accès se redonne selon les règles de l'accès redonné. »
- `comptes-et-equipe.md` : « Personne ne redonne l'accès du propriétaire : il le retrouve par « Mot de passe oublié », un lien envoyé à son adresse de connexion, ou, à défaut, par la procédure de récupération de l'éditeur. »
- Proposition : E15, N1, complément de R8.

## 7 bis. Analyse des écrans existants de la maquette unique

> Faite le 09/12/2026, sans rien modifier, sur :
> - les trois écrans dans la maquette : code de `maquette/demo/app-etab.js`, `app-etab2.js`, `app-cabr.js` et `app-real3.js`, captures prises pour chaque compte qui les ouvre ;
> - leurs images acceptées de `modeles/ecrans/` (ordinateur et téléphone) ;
> - les images du module 2 (`en-cours/images-module-2/`) et celles du module 2b en cours de dessin (`en-cours/images-module-2b/`), qui ne touchent aucun des trois écrans ;
> - le code existant de PILIQI : `app/Domain/Tenancy/Services/PostesReconnus.php`, la migration `2026_10_02_200007_create_postes_reconnus_table.php`, `app/Filament/App/Resources/PosteReconnuResource.php` et sa page `ListPostesReconnus.php` ;
> - les règles `comptes-et-equipe.md`, `cabinets.md`, `inscription-et-verification.md`, `societe-et-etablissements.md`, `isolation-et-lectures.md`, `emails-audit-fichiers.md` et `ecrans.md`.
>
> Repères de cette partie : A5 et suivants pour les ajouts, F1 et suivants pour les défauts, D8 et suivants pour les décisions de droit, Q12 et suivantes pour les questions, [S18] et suivantes pour les sources. A1 à A4 et D1 à D7 désignent déjà des images du module 2 : la numérotation commence après elles.

Pour chaque écran :
- ses numéros, sa route et ses images ;
- ce qu'il montre ;
- son verdict ;
- les ajouts, chacun avec sa source et la façon de l'ajouter sans changer le reste de l'écran ;
- puis, à part, les défauts à proposer à l'éditeur.

Un écran déjà dans la maquette ne se redessine pas : il reçoit seulement ce qui lui manque, dans son aspect, et l'image de chaque ajout passe à l'éditeur (`ecrans.md`).

**En bref**

| Écran | Verdict | Ajouts | Défauts |
|---|---|---|---|
| Postes reconnus | Incomplet | A5 à A13 | F1 à F3 |
| Vérification du cabinet | Incomplet | A14 à A19 | F4 à F9 |
| Vérification de la société | Incomplet : V2 à V8 couvrent l'ancien écran pour le propriétaire, mais trois cas manquent | A20 à A22 | — (F1 vaut pour toutes les images de `modeles/ecrans/`) |

Deux décisions de droit (D8, D9) et six questions (Q12 à Q17) en découlent.

### 7 bis.1 Postes reconnus

- **Numéros** : 024 (établissement MTR, compte hperrin) et 062 (établissement LYO, compte mjoseph) des 229 ; 022 des 86.
- **Route** : `{"v":"m","g":"…","t":"postes"}`, dans le panneau d'un établissement.
- **Images acceptées** :
  - `modeles/ecrans/etablissement/024-postes-reconnus-etablissement-mtr.webp` ;
  - `modeles/ecrans/etablissement/062-postes-reconnus-etablissement-lyo.webp` ;
  - les deux images du même nom dans `modeles/ecrans/telephone/`.
- **Qui l'ouvre** : le propriétaire et les responsables de l'établissement. Tout autre compte reçoit « Cette page n'est pas ouverte à votre compte. » (`app-etab.js`, `D.equipe`).
- **Ce qu'il montre** (`app-etab2.js`, `pgPostes`) :
  - le sous-titre « Un compte dont le mot de passe est encore son identifiant ne s'ouvre que sur un poste reconnu de l'établissement. » ;
  - un tableau : Poste, pastille « Ce navigateur », Reconnu par, Le, Retiré, et le lien « Retirer » ;
  - l'état vide « Aucun poste reconnu » ;
  - le bouton « Reconnaître ce navigateur », caché quand ce navigateur est déjà un poste actif ;
  - la fenêtre « Reconnaître ce navigateur », avec un seul champ, « Nom du poste », de 60 caractères au plus ;
  - la fenêtre « Retirer » : « Ce poste n'ouvrira plus aucun compte dont le mot de passe est encore son identifiant. », puis « Confirmer » et « Annuler ».

**Verdict : incomplet.** L'écran fait bien ses deux gestes. Mais il ne dit pas tout ce qu'un poste change, ni quels comptes attendent un poste, ni qui a retiré un poste. Aucun de ses gestes ne s'inscrit au journal d'audit, et son témoin n'a pas de durée.

#### Ajouts

**A5 · La fenêtre « Reconnaître ce navigateur » dit ce que le geste engage**

- Sources :
  - `comptes-et-equipe.md` : « Premier mot de passe » ; « Se souvenir de moi » « ne se propose jamais sur un poste reconnu d'un établissement » ; « Ne plus demander le code sur cet appareil pendant 30 jours » se propose « jamais sur un poste reconnu d'un établissement » ;
  - le code existant (`ListPostesReconnus.php`), dont la fenêtre prévient déjà : « Ne reconnaissez qu'un poste du magasin, jamais un appareil personnel. » ;
  - `ecrans.md` : bulle « i » ; erreur métier en alerte claire ;
  - D8, pour le témoin.
- Comment, sans toucher au titre, au champ ni aux boutons. Sous le champ « Nom du poste », s'ajoutent :
  - une alerte d'avertissement d'une ligne : « Ne reconnaissez qu'un ordinateur de l'établissement, jamais un appareil personnel ni un ordinateur ouvert au public. » ;
  - une bulle « i » :
    - « Sur ce navigateur, un compte de l'établissement dont le mot de passe est encore son identifiant peut s'ouvrir. « Rester connecté » et « Ne plus demander le code » n'y sont jamais proposés. » ;
    - « Un témoin, postes_reconnus, retient ce navigateur 13 mois après sa dernière connexion. Effacer les données du navigateur l'efface : il faut alors le reconnaître de nouveau. » (D8).
- Les refus s'affichent sous le champ, en alerte claire, et la fenêtre reste ouverte :
  - « Saisissez le nom du poste. » ;
  - « Le nom du poste tient en 60 caractères au plus. » ;
  - « Un poste de l'établissement porte déjà ce nom : choisissez-en un autre. »
- Le troisième refus est nouveau. Il vient d'A9 : la fenêtre de retrait nomme le poste, et deux postes actifs du même nom ne s'y distingueraient pas.
  - L'unicité ne vaut que parmi les postes actifs de l'établissement (protocole, point 2).
- Dans la maquette, `fiRefuse` montre tout refus en message bref : c'est une limite de la maquette, pas un défaut de l'écran.

**A6 · Une bulle « i » à la suite du sous-titre**

- Sources : `ecrans.md` (bulle « i ») ; `comptes-et-equipe.md` (« Postes reconnus » reste celui des ordinateurs d'un établissement ; le profil montre en lecture les postes qui concernent le compte).
- Comment : le sous-titre ne change pas. Une bulle « i » à sa suite dit :
  - les trois effets d'un poste (A5) ;
  - que seuls le propriétaire et les responsables de l'établissement reconnaissent et retirent un poste ;
  - que chacun voit dans son profil les postes qui le concernent.

**A7 · Les comptes qui attendent un poste**

- Sources, `comptes-et-equipe.md` :
  - « Tant que le mot de passe d'un compte est son identifiant, il n'ouvre ce compte que depuis un poste de l'établissement reconnu par le propriétaire ou un responsable » ;
  - « tant qu'elle ne l'a pas changé, […] la liste de l'équipe l'indique au propriétaire et, pour un vendeur ou un observateur, au responsable de son établissement ».
- Comment : au-dessus du tableau, une carte d'information. Elle ne s'affiche que si le nombre n'est pas nul :
  - « 2 comptes de l'établissement ont encore leur identifiant pour mot de passe : ils ne s'ouvrent que sur un poste reconnu. » ;
  - un lien « Voir l'équipe » mène à « Équipe de l'établissement ».
- Qui est compté :
  - pour le propriétaire : les responsables, les vendeurs et les observateurs de l'établissement ;
  - pour un responsable : seulement les vendeurs et les observateurs ;
  - jamais un administrateur, compte de la société (son cas est dans Q14).
- Quand aucun poste n'est actif, l'état vide devient : « Aucun poste reconnu : ces comptes ne peuvent pas se connecter. »
- Le nombre se lit par un compte fait en base, avec l'index de l'établissement, jamais en chargeant les comptes (`developpement.md`, « Vitesse »).

**A8 · Les colonnes : l'état, le retrait, la dernière connexion**

- Sources :
  - `ecrans.md` : « chaque état a une couleur et un mot » ;
  - `comptes-et-equipe.md` : « L'historique garde le nom de chaque personne tel qu'il était au moment de chaque opération » ;
  - le code existant (`PosteReconnuResource.php`), dont la colonne dit déjà « Le … à … par <nom> » ;
  - D8.
- Comment, en gardant le tableau et ses colonnes :
  - une pastille d'état après le nom du poste : « Actif » (vert), « Retiré » (gris), et « Retiré d'office » (gris) pour un poste retiré par PILIQI après 13 mois sans connexion (D8). La pastille « Ce navigateur » reste à part ;
  - la colonne « Retiré » dit « Le JJ/MM/AAAA par <nom> » et garde « — » pour un poste actif ;
  - une colonne « Dernière connexion » : la date de la dernière connexion réussie depuis ce poste, ou « — » ;
  - « Reconnu par » et « Retiré par » gardent le nom de la personne tel qu'il était au moment du geste.
- Ordre des lignes : les postes actifs d'abord, puis les retirés, chacun du plus récent au plus ancien.

**A9 · La fenêtre « Retirer » nomme le poste**

- Sources : `ecrans.md` (« tout geste irréversible se confirme » ; un écran relit la fiche avant d'ouvrir une fenêtre sur elle) ; Q12.
- Comment : le texte et les boutons restent.
  - Le titre devient « Retirer le poste « Caisse 1 » ? ».
  - Quand le poste est ce navigateur, une ligne s'ajoute : « C'est ce navigateur : un compte dont le mot de passe est encore son identifiant ne pourra plus s'y connecter. »
  - Une ligne dit ce que deviennent les sessions, selon Q12 (option a : « Les sessions ouvertes depuis ce poste se ferment, sauf la vôtre. »).
- Les refus :
  - un poste déjà retiré, dans un autre onglet, donne « Ce poste est déjà retiré. », sans rien écrire ;
  - un poste qui n'est pas de l'établissement donne « Page introuvable. ».

**A10 · L'établissement en lecture seule**

- Sources :
  - `societe-et-etablissements.md` : un établissement suspendu, fermé, résilié ou révoqué est en lecture seule, et une société suspendue ou résiliée garde « son équipe gérable » ;
  - `ecrans.md` : « Un bouton suit la garde de son geste » ;
  - Q13.
- Comment : le panneau montre déjà son bandeau de lecture seule. Sur cette page, selon Q13 (option a) :
  - « Retirer » reste toujours ;
  - « Reconnaître ce navigateur » ne se montre que là où l'équipe se gère encore ;
  - le geste forcé est refusé : « Cet établissement est cédé : aucun poste ne s'y reconnaît plus. »

**A11 · Chaque geste s'inscrit au journal d'audit**

- Sources :
  - `emails-audit-fichiers.md` : « les opérations importantes (… autorisations, … paramètres des établissements …) s'inscrivent au journal d'audit de la société » ;
  - le code existant (`PostesReconnus.php`) n'y écrit rien.
- Comment : rien ne change à l'écran. Reconnaître un poste, le retirer et le retrait d'office s'inscrivent au journal d'audit de la société :
  - ce qui s'inscrit : l'établissement, le nom du poste et l'auteur (PILIQI pour un retrait d'office) ;
  - ce qui ne s'inscrit jamais : le jeton ni son empreinte ;
  - l'adresse IP et le navigateur sont rangés à part, 1 an.

**A12 · L'isolation, à tenir et à tester**

- Sources :
  - protocole, point 2 ;
  - `CLAUDE.md` (« Produit » : rien ne laisse deviner un autre établissement ; une ligne se désigne par son uuid) ;
  - `isolation-et-lectures.md` : à la connexion, seule lecture des « postes reconnus des établissements de ce compte que désigne le témoin du navigateur ».
- Comment : rien de visible.
  - La pastille « Ce navigateur » et le bouton « Reconnaître » ne regardent que les postes de cet établissement.
  - Un navigateur déjà reconnu par un autre établissement de la société (un ordinateur partagé) se reconnaît ici comme s'il ne l'était nulle part, sans rien en dire. Le témoin garde pour cela jusqu'à 10 jetons ; au-delà, le plus ancien sort (`MAXIMUM_PAR_NAVIGATEUR`).
  - Chaque poste se désigne par son uuid, dans les adresses comme dans les formulaires.
- Tests :
  - un responsable de l'établissement A ne voit ni ne retire un poste de B : il reçoit « Page introuvable. » ;
  - le refus d'un nom déjà pris ne compte que les postes de l'établissement ;
  - le poste de A n'ouvre jamais un compte de B.

**A13 · L'établissement d'un cabinet d'expertise comptable**

- Sources :
  - `comptes-et-equipe.md` : « Un membre du cabinet n'ouvre jamais son compte avec son identifiant, même sur un poste reconnu d'un établissement du cabinet » ; un cabinet n'a pas de compte de membre ;
  - le code existant (`PostesReconnus::ouvreLeCompte`) refuse les comptes d'un cabinet.
- Comment : dans l'établissement d'un cabinet, seul le propriétaire du cabinet ouvre la page, faute de responsable.
  - Le sous-titre devient « Sur un poste reconnu, « Rester connecté » et « Ne plus demander le code » ne sont jamais proposés. »
  - A7 ne s'affiche jamais.

#### Pour le lot du code (sans effet sur l'image)

- Table `postes_reconnus` :
  - un uuid ;
  - `etablissement_id` au lieu de `magasin_id` ;
  - des clés composées : (etablissement_id, …) vers l'établissement, (societe_id, …) vers les comptes qui reconnaissent et retirent ;
  - les noms figés de ces deux personnes ;
  - `derniere_connexion_le` et la marque du retrait d'office ;
  - une unicité (etablissement_id, nom) limitée aux postes actifs ;
  - un index (etablissement_id, retire_le).
- Un jeton pour `poste.reconnaitre`, déjà dans M48, et pour `poste.retirer`.
- Le témoin passe de `Cookie::forever` (5 ans) à 13 mois renouvelés (D8).
- `php artisan app:verifier-isolation` se tient à jour pour cette table.

#### Défauts à proposer à l'éditeur

**F1 · « Magasin » dans les images acceptées**

- Où :
  - 024 : sous-titre « … poste reconnu du magasin », menu « Charges du magasin » et « Équipe du magasin », rôle « Responsable du magasin de … » ;
  - 062 : de même ;
  - 104 : menu « Magasins ».
- Contraire à : `societe-et-etablissements.md` (« PILIQI parle d'établissements, jamais de magasins, partout », décision du 07/12/2026).
- Proposition : le code de la maquette dit déjà « établissement ». Il suffit de refaire les captures de `modeles/ecrans/`, sans rien redessiner. Les autres images de ce dossier ont le même défaut : à traiter une seule fois, pour toutes.

**F2 · Sur un téléphone, un tableau au lieu de cartes**

- Où : `modeles/ecrans/telephone/024-…` et `062-…` montrent un tableau coupé. La capture actuelle à 390 px montre un tableau qui défile de côté, alors que la liste des factures du même panneau est déjà en cartes.
- Contraire à : `ecrans.md` (« Sur un téléphone, les listes de l'établissement s'affichent en cartes »).
- Proposition : une carte par poste.
  - En tête : le nom et ses pastilles.
  - Dessous : « Reconnu par », « Le », « Dernière connexion » et « Retiré », le libellé à gauche, la valeur à droite.
  - Au pied : « Retirer ».

**F3 · Deux versions des postes de Lyon · Les Halles**

- 062 : « Caisse 1 » et « Comptoir arrière », reconnus par M. Joseph les 08/01/2027 et 28/01/2027, et « Ancienne tablette », retirée le 30/06/2027. La pastille dit « Ce navigateur ».
- P1 et P9 (module 2, et leurs v2 du module 2b) : « Poste de la caisse », reconnu le 02/11/2027 par M. Joseph, avec la pastille « Ce poste », et « Poste du bureau », reconnu le 14/09/2027 par C. Ferrand.
- La règle et P1 disent qu'un poste est un « ordinateur » de l'établissement ; 024 et 062 montrent une « Ancienne tablette ».
- Proposition :
  - un seul jeu de données pour la démonstration : celui de 062, que produit le code de la maquette ;
  - un seul mot pour la pastille, « Ce navigateur ». Le témoin est propre au navigateur : un autre navigateur du même ordinateur n'est pas reconnu. Le bouton dit déjà « Reconnaître ce navigateur » ;
  - dans les textes, « ordinateur ou tablette de l'établissement », ou un autre nom pour la tablette.

### 7 bis.2 Vérification du cabinet

- **Numéros** : 211 des 229 ; 061 des 86.
- **Route** : `{"v":"c","t":"verif"}`, dans l'espace du cabinet.
- **Image acceptée** : `modeles/ecrans/cabinet/211-verification-du-cabinet.webp`, vue par Claire D., expert-comptable associée, membre du cabinet.
- **Ce qu'il montre** (`app-cabr.js`, `pgVerifCab` et `VERIF_CAB`) : trois cartes, toujours à l'état où tout est fait, et aucun geste.
  - « Où en est votre cabinet » :
    - « Votre cabinet est validé depuis le 14/12/2026. » ;
    - « Votre cabinet invitera et liera ses clients une fois validé, son code d'activité contrôlé et son inscription au tableau de l'Ordre vérifiée. »
  - « Code d'activité » : « Code lu au répertoire Sirene : 69.20Z (NAFRev2). Contrôlé le 15/12/2026. »
  - « Inscription au tableau de l'Ordre des experts-comptables » : « N° d'inscription : 14-0042871 · conseil régional : Auvergne-Rhône-Alpes. Vérifiée le 15/12/2026 par l'annuaire de l'Ordre. »

**Verdict : incomplet.** L'écran ne montre que la fin du parcours. Un cabinet passe pourtant par le courrier, le contrôle de son code d'activité et la vérification à l'Ordre, chacun avec ses attentes et ses refus. Rien ne se déclare ni ne se dépose depuis cette page.

#### Ajouts

**A14 · Avant la validation : le courrier, comme pour toute société**

- Sources :
  - `cabinets.md` : un cabinet est une société PILIQI ; la liste d'étapes de son propriétaire commence par « saisir le code du courrier, faire vérifier l'inscription à l'Ordre » ;
  - `inscription-et-verification.md` ;
  - les images V2 à V8 du module 2, acceptées.
- Comment :
  - avant la validation, la carte « Où en est votre cabinet » reprend telles quelles les parties de V2 à V8 : chronologie, « Saisir le code », destinataire, « Demander un nouveau courrier », « Déposer des pièces », courrier épuisé, pièce déposée ;
  - une fois validée, elle reprend la chronologie de V3 ;
  - les deux autres cartes restent dessous, sans changement.

**A15 · Les quatre conditions, cochées une à une**

- Sources :
  - `cabinets.md` : « tant qu'il n'est pas validé, contrôlé 69.20Y ou 69.20Z, vérifié à l'Ordre et actif, il n'invite, ne lie ni ne lit aucun client » ; « Un cabinet validé crée et travaille ses dossiers non liés avant sa vérification » ;
  - `ecrans.md` : « chaque état a une couleur et un mot ».
- Comment : la seconde phrase de la première carte devient une liste de quatre lignes.
  - Les lignes : « Société validée », « Code d'activité contrôlé (69.20Y ou 69.20Z) », « Inscription au tableau de l'Ordre vérifiée » et « Cabinet actif ».
  - Chaque ligne porte sa pastille : « Fait » (vert), « En attente » (orange), « À faire » (gris) ou « Refusé » (rouge).
  - Sous la liste, une ligne dit ce que le cabinet peut faire :
    - tant qu'une condition manque : « En attendant, vous créez et travaillez vos dossiers non liés. » ;
    - quand les quatre sont faites : « Votre cabinet est vérifié : il invite et lie ses clients. »
  - Cet ajout corrige F5.

**A16 · Le code d'activité et ses états**

- Sources, `cabinets.md` :
  - « 69.20Y (NAF 2025, que le répertoire donne dès le 01/01/2027) ou 69.20Z (NAF rév. 2, tant que le répertoire en donne encore), contrôlé avant tout courrier ; un code absent ou d'une autre nomenclature est contrôlé par l'éditeur » ;
  - « Une correction de son SIREN par la procédure de l'éditeur remet à faire le contrôle du code d'activité et la vérification à l'Ordre ».
- Comment : la carte garde ses deux lignes et dit l'état réel.
  - Contrôlé : « Code lu au répertoire Sirene : 69.20Y (NAF 2025). Contrôlé le … », ou « 69.20Z (NAF rév. 2) ».
  - En attente : « Le répertoire ne donne pas de code utilisable : l'éditeur le contrôle. »
  - À faire : « Votre SIREN a été corrigé : le code d'activité est à contrôler de nouveau. »
  - Avec Q16 (option a), s'ajoute « Relu le … ».

**A17 · L'inscription au tableau : la déclarer, et chacun de ses états**

- Sources :
  - `cabinets.md` : l'inscription est « vérifiée par l'annuaire de l'Ordre quand il offre un accès automatique utilisable […], sinon une fois par l'éditeur (procédure de l'éditeur, inscrite au journal d'audit) » ; « sa radiation de l'Ordre constatée par l'éditeur, met fin à tous ses liens, clients et cabinet prévenus » ; la correction du SIREN remet la vérification à faire ;
  - D9 ;
  - l'image 211, qui montre déjà le n° d'inscription et le conseil régional.
- Comment : vérifiée, la carte garde ses deux lignes. Sinon, elle montre l'un de ces états :
  - « À déclarer » :
    - le bouton « Déclarer l'inscription », au propriétaire seul (Q17) ;
    - il ouvre une fenêtre au milieu de l'écran : « N° d'inscription », « Conseil régional » (la liste des conseils régionaux de l'Ordre) et, facultative, l'attestation d'inscription (formats de V7) ;
  - « En attente de l'éditeur » : « Déclarée le … par … », et « Modifier » tant que l'éditeur n'a pas décidé ;
  - « Vérifiée » : « Vérifiée le … par l'éditeur, sur l'annuaire de l'Ordre », ou « … sur l'attestation du conseil régional » (D9). C'est la voie réelle, et cela corrige F9 ;
  - « Introuvable » : le motif de l'éditeur, puis « Corriger » et « Déposer l'attestation » ;
  - « Radiée » (rouge) : « Radiation constatée le … : vos liens avec vos clients ont pris fin. » ;
  - « À vérifier de nouveau » : « Votre SIREN a été corrigé. »

**A18 · Le cabinet suspendu, résilié ou révoqué**

- Sources :
  - `cabinets.md` : « Suspendu ou fermé, il suit aussi les règles de la suspension et de la fermeture d'une société » ; « Sa révocation […] met fin à tous ses liens […] ; sa suspension ou sa résiliation suspend seulement l'accès » ;
  - `societe-et-etablissements.md` : bandeau de la lecture seule.
- Comment : la ligne « Cabinet actif » d'A15 passe en rouge, « Suspendu le … », « Résilié le … » ou « Révoqué le … », avec ce que cela change :
  - suspension ou résiliation : « Vos liens restent, sans aucun accès. » ;
  - révocation : « Vos liens ont pris fin. »

**A19 · La vue d'un membre du cabinet**

- Sources : l'image 211, vue par un membre ; `cabinets.md` (la liste d'étapes est celle du propriétaire) ; Q17.
- Comment : un membre lit les trois cartes, sans aucun geste, ni « Saisir le code », ni « Déclarer l'inscription », ni pièces. Une ligne grise le dit : « Seul le propriétaire du cabinet mène la vérification. »

#### Pour le lot du code (sans effet sur l'image)

- Une table de la vérification à l'Ordre, propre à la société du cabinet (`BelongsToSociete`). Elle garde :
  - le n° d'inscription et le conseil régional ;
  - la voie, la décision et son motif ;
  - la copie de la preuve (D9) ;
  - la date de la dernière vérification (Q16).
- Les qualités des membres suivent la même procédure (`cabinets.md`).

#### Défauts à proposer à l'éditeur

**F4 · Le code d'activité est contrôlé après la validation**

- Où : `VERIF_CAB` et l'image 211 donnent une validation le 14/12/2026 et un contrôle du code le 15/12/2026.
- Contraire à : `cabinets.md` (« contrôlé avant tout courrier »).
- Proposition : dans les données de la démonstration, dater le contrôle du jour de l'inscription, avant l'envoi du courrier.

**F5 · La condition pour inviter oublie « actif », et parle au futur**

- Où : « Votre cabinet invitera et liera ses clients une fois validé, son code d'activité contrôlé et son inscription au tableau de l'Ordre vérifiée. »
- Contraire à : `cabinets.md` (« validé, contrôlé 69.20Y ou 69.20Z, vérifié à l'Ordre et actif »). La phrase reste au futur alors que les trois conditions sont faites.
- Proposition : A15.
- Hors de cet écran, à signaler à l'étude de la partie 13 : `ETAPES_CAB.activite` (« Faire contrôler votre code d'activité 69.20Z ») et `TEXTE_NON_VERIFIE` (`app-cabr.js`) ne citent que 69.20Z, sans 69.20Y ni « actif ».

**F6 · Le SIREN de l'image ne passe pas la clé de Luhn**

- Où : 211 porte « SIREN 812345678 », qui ne passe pas la clé de Luhn.
- Proposition :
  - le code de la maquette porte déjà 009 900 119, qui la passe : refaire la capture ;
  - écrire le SIREN par groupes de trois chiffres, comme V3 (« SIREN 006 371 298 »). Le code l'écrit aujourd'hui sans espaces (`SIREN ${SIREN_CAB}`).

**F7 · « NAFRev2 »**

- Où : « 69.20Z (NAFRev2) ».
- Contraire à : `cabinets.md`, qui écrit « NAF rév. 2 » et « NAF 2025 ». « NAFRev2 » est le nom technique que donne le répertoire.
- Proposition : « 69.20Z (NAF rév. 2) » et « 69.20Y (NAF 2025) ».

**F8 · Le menu dit « Collaborateurs »**

- Où : le menu de l'espace du cabinet, sur 211.
- Contraire à : `comptes-et-equipe.md` et `cabinets.md`, qui disent « membres du cabinet » (C13, E20). « Collaborateur comptable » est en plus un rôle du dossier (`cabinets.md`) : le même mot désignerait deux choses.
- Proposition : « Membres du cabinet », à décider avec l'étude de la partie 13, qui porte cet écran.

**F9 · « Vérifiée … par l'annuaire de l'Ordre »**

- Où : la troisième carte de 211, « Vérifiée le 15/12/2026 par l'annuaire de l'Ordre. » (`VERIF_CAB.voie`).
- Contraire à : `cabinets.md`, qui ne prévoit la vérification par l'annuaire que « quand il offre un accès automatique utilisable », et sinon par la procédure de l'éditeur. Aucun accès automatique n'a été trouvé ([S21]). La phrase laisse croire à un contrôle automatique qui n'existe pas.
- Proposition : dire la voie réelle, « Vérifiée le … par l'éditeur, sur l'annuaire de l'Ordre » ou « … sur l'attestation du conseil régional » (A17, D9).

### 7 bis.3 Vérification de la société

- **Numéros** : 104 des 229 ; 054 des 86.
- **Route** : `{"v":"s","t":"verif"}`, dans l'espace de la société.
- **Image acceptée** : `modeles/ecrans/societe/104-verification-de-la-societe.webp` (Lebrun Mobile).
- **Ce que l'ancien écran montrait** (`app-real3.js`, ligne 302) : une seule phrase, « Votre société est validée depuis le JJ/MM/AAAA. ».
  - Il la montrait au propriétaire (captures de nlebrun, shaddad, jmasson et cferrand) ;
  - et aux administrateurs (captures de lfontaine et lferrand ; lfontaine lit « Votre société est validée depuis le 08/01/2027. »).

**Réponse : oui pour le propriétaire.**
- V3 dit la même chose (« Validée le … ») et davantage : la chronologie du courrier et ce que la validation ouvre.
- V2 et V4 à V8 montrent les états d'avant la validation, que l'ancien écran n'avait pas.

**Verdict : incomplet.** V2 à V8 ne sont dessinées que pour le propriétaire qui a inscrit la société et saisi le code. Trois cas que la phrase de l'ancien écran couvrait n'ont pas d'image.

**A20 · La vue d'un administrateur**

- Sources : les captures de l'ancien écran, ouvert aux administrateurs ; Q17.
- Comment : V2 à V8 en lecture.
  - La chronologie et l'état restent.
  - « Saisir le code », « Demander un nouveau courrier » et « Déposer des pièces » disparaissent.
  - Dans V3, « réservée à vous » devient « réservée au propriétaire qui a saisi le code ».
  - Une ligne grise : « Seul le propriétaire mène la vérification. »

**A21 · Une société validée par l'invitation d'un cabinet**

- Sources, `comptes-et-equipe.md` :
  - « Une société invitée par un cabinet d'expertise comptable s'inscrit par le lien de son invitation, valable 7 jours, et naît validée, sans courrier » ;
  - « Attestations » : le propriétaire « dont la société a été validée par l'invitation d'un cabinet d'expertise comptable, signe à la main ».
- Comment : V3, avec une autre chronologie, sans courrier ni code :
  - « Invitation de <cabinet> reçue le … » ;
  - « Société inscrite et validée le … par l'invitation » ;
  - la ligne des attestations devient « Les attestations se signent à la main : votre société a été validée par l'invitation de votre cabinet. »

**A22 · Un propriétaire devenu propriétaire par transmission**

- Sources : `comptes-et-equipe.md` (« Attestations » ; « Transmission de la propriété »).
- Comment : V3 garde sa chronologie, où le code reste saisi par l'ancien propriétaire, sous le nom qu'il avait alors.
  - Elle y ajoute « Propriété transmise à <nom> le … ».
  - La ligne des attestations devient « Les attestations se signent à la main : vous êtes devenu propriétaire par transmission. »

**Note.** L'image 104 porte « SIREN 512 846 391 », qui ne passe pas la clé de Luhn, et le menu « Magasins » (F1). Elle ne sert plus, puisque V2 à V8 la remplacent : rien n'est à y corriger.

### 7 bis.4 Décisions de droit, avec le texte de chaque entrée de `cahier/4`

Elles suivent le format de R23 à R28. Leurs numéros définitifs se donnent à leur report dans `cahier/4-a-faire-verifier-par-un-professionnel.md`.

> Écrites le 10/12/2026 dans `cahier/4` sous les numéros R38 (D8) et R39 (D9), et dans les règles (`comptes-et-equipe.md`, `emails-audit-fichiers.md`, `cabinets.md`). Les questions Q12 à Q17 restent à l'éditeur.

#### Texte de D8

```markdown
## D8 · Témoin du poste reconnu : consentement, durée, conservation

**Question.** Le témoin `postes_reconnus` désigne un ordinateur de l'établissement reconnu par le propriétaire ou un responsable. Demande-t-il le consentement de la personne ? Combien de temps dure-t-il, et combien de temps garder la ligne d'un poste ?

**Décision de Claude.**
- Le témoin est exempté de consentement : il ne sert que la connexion et sa sécurité. La page « Cookies et traceurs » le liste, sans bandeau.
- Il dure 13 mois, et se renouvelle à chaque connexion réussie depuis ce poste.
- Un poste sans connexion depuis 13 mois est retiré d'office ; la liste le montre « Retiré d'office ».
- La ligne d'un poste retiré se garde 1 an après son retrait, puis s'efface. Le journal d'audit garde les gestes.

**Pourquoi**

- L'exemption :
  - pas de consentement pour un traceur qui est « strictement nécessaire à la fourniture d'un service de communication en ligne à la demande expresse de l'utilisateur » (loi n° 78-17, art. 82) ;
  - la CNIL tient pour exemptés « les traceurs destinés à l'authentification auprès d'un service, y compris ceux visant à assurer la sécurité du mécanisme d'authentification » (délibération n° 2020-091, § 49) ;
  - un traceur qui sert aussi une autre fin demande le consentement (§ 48) : ce témoin ne sert à rien d'autre ;
  - il ne contient que des jetons tirés au hasard, dont la base ne garde que l'empreinte SHA-256, et il ne suit pas la navigation.
- La durée :
  - aucun texte ne fixe la durée d'un traceur d'authentification ; elle doit rester proportionnée à sa fin (RGPD, art. 5, § 1, e) ;
  - le code actuel le pose pour toujours (`Cookie::forever`, 5 ans), ce qui ne l'est pas ;
  - renouvelée à chaque connexion, une durée bornée ne gêne jamais un poste qui sert.
- Le retrait d'office : un poste dont le témoin a expiré ne désigne plus rien. Le garder « Actif » tromperait la liste.
- La ligne gardée 1 an permet de répondre à une question sur un accès (qui a reconnu ce poste, quand il a été retiré), comme l'adresse IP du journal d'audit, gardée 1 an.

**Ce que PILIQI fait**

1. Le témoin `postes_reconnus` dure 13 mois. Il se repose à chaque connexion réussie d'un compte de l'établissement depuis ce poste, et garde au plus 10 jetons.
2. Chaque poste retient sa dernière connexion, montrée dans la liste.
3. Une tâche planifiée quotidienne, filtrée par établissement :
   - retire d'office chaque poste sans connexion depuis 13 mois, au nom de PILIQI, et l'inscrit au journal d'audit ;
   - efface la ligne d'un poste retiré depuis 1 an.
4. La page « Cookies et traceurs » et le registre de la politique de confidentialité disent ces durées.
5. Règles : `comptes-et-equipe.md` (« Premier mot de passe », postes reconnus), `emails-audit-fichiers.md` (« Durées de conservation… »), `ecrans.md` (« Chaque page publique… », témoins).

**Ce sur quoi repose la décision (à confirmer)**

- 13 mois et 1 an sont des choix de Claude, proportionnés, qu'aucun texte n'impose.
- 13 mois reprennent la durée que la CNIL retient pour d'autres traceurs exemptés, ceux de la mesure d'audience. Cette durée n'est pas dans la délibération n° 2020-091 et n'a pas été relue pour cette décision.
- L'exemption suppose que le témoin ne sert qu'à la connexion. Une autre fin, statistique ou suivi, le ferait sortir de l'exemption.

**Questions au professionnel**

- Ce témoin est posé à la demande du propriétaire ou d'un responsable, sur un ordinateur de la société, et il permet à d'autres personnes de se connecter avec un mot de passe plus faible. Entre-t-il bien dans l'exemption « authentification et sécurité du mécanisme d'authentification » ?
- Les durées de 13 mois et d'1 an conviennent-elles ?

**État.** Décision prise le 09/12/2026 (analyse des écrans existants du module 2). Maquette à mettre à jour : « Postes reconnus » (024, 062) et page « Cookies et traceurs ». Réponse en attente.
```

#### Texte de D9

```markdown
## D9 · Inscription d'un cabinet au tableau de l'Ordre : la vérifier sans accès automatique

**Question.** L'annuaire de l'Ordre des experts-comptables n'offre ni interface ni export. Comment l'éditeur vérifie-t-il qu'un cabinet est inscrit au tableau, et que garde-t-il comme preuve ?

**Décision de Claude.**
- Le propriétaire du cabinet déclare le n° d'inscription et le conseil régional de l'Ordre. Il peut joindre l'attestation d'inscription.
- L'éditeur cherche le cabinet dans l'annuaire officiel de l'Ordre. Il vérifie que la dénomination, le SIREN et l'adresse du siège correspondent à ceux que PILIQI a lus au répertoire Sirene ; un nom semblable ne suffit pas.
- Sans correspondance certaine, il demande l'attestation d'inscription délivrée par le conseil régional, que le cabinet dépose, et la contrôle.
- Il garde une copie (PDF) de la page de l'annuaire, ou l'attestation, avec la date, la voie et sa décision, au journal d'audit. L'écran dit la voie réelle.
- Une association de gestion et de comptabilité, inscrite au tableau sans être membre de l'Ordre, se vérifie de même.

**Pourquoi**

- L'ordonnance n° 45-2138 du 19 septembre 1945 :
  - art. 3, I : « Nul ne peut porter le titre d'expert-comptable ni en exercer la profession s'il n'est inscrit au tableau de l'ordre. » ;
  - art. 7, I : les sociétés d'expertise comptable « sont inscrites au tableau de l'ordre » ; III : celle qui ne remplit plus les conditions est radiée ;
  - art. 7 ter, I : les associations de gestion et de comptabilité « ne sont pas membres de l'ordre », mais s'inscrivent au tableau, avec au moins trois cents adhérents ;
  - art. 20 : l'exercice illégal, et « l'usage abusif de ce titre ou de l'appellation de société d'expertise comptable […] ou de titres quelconques tendant à créer une similitude ou une confusion avec ceux-ci », sont un délit.
- PILIQI montre aux clients un cabinet « vérifié » : un « vérifié » donné à tort prêterait l'apparence du titre.
- L'annuaire :
  - aucune interface ni aucun export n'a été trouvé ;
  - `cabinets.md` prévoit déjà, à défaut, la procédure de l'éditeur, inscrite au journal d'audit : il reste à dire comment l'éditeur vérifie ;
  - une homonymie ne vaut pas inscription : d'où la comparaison du SIREN et du siège, pas du nom seul.
- La preuve se garde comme les autres preuves de la vérification : toute la relation, puis 5 ans après sa fin (`emails-audit-fichiers.md`).

**Ce que PILIQI fait**

1. La carte « Inscription au tableau » de la page « Vérification du cabinet » porte « Déclarer l'inscription », au propriétaire seul : n° d'inscription, conseil régional et, facultative, l'attestation.
2. La demande arrive dans la file de l'éditeur. Sa décision (vérifiée, ou introuvable avec un motif) s'inscrit au journal d'audit du cabinet, avec la voie et la copie gardée.
3. L'écran dit « Vérifiée le … par l'éditeur, sur l'annuaire de l'Ordre » ou « … sur l'attestation du conseil régional » ; jamais « par l'annuaire » seul tant qu'aucun accès automatique n'existe.
4. Le jour où l'annuaire offre un accès automatique utilisable, il passe derrière l'interface que prévoit `inscription-et-verification.md` ; la procédure de l'éditeur ne sert plus qu'à défaut.
5. Les qualités des membres (expert-comptable inscrit, salarié autorisé) suivent la même procédure (`cabinets.md`).
6. Règles : `cabinets.md` (« Son inscription au tableau… »), `emails-audit-fichiers.md` (durées), `inscription-et-verification.md` (fournisseurs externes).

**Ce sur quoi repose la décision (à confirmer)**

- L'absence d'interface de l'annuaire est constatée le 09/12/2026 : à revoir avant le lot qui code la vérification.
- L'ordonnance est lue dans sa version en vigueur au 10/01/2022, dernière mise à jour du 06/11/2020, Légifrance ayant refusé la lecture : les modifications plus récentes sont à vérifier.
- Les conditions d'utilisation du site de l'annuaire n'ont pas été lues : garder une copie d'une de ses pages est à confirmer.

**Questions au professionnel**

- La consultation de l'annuaire par l'éditeur, avec la comparaison du SIREN et du siège, suffit-elle ? Ou faut-il toujours l'attestation du conseil régional ?
- Le mot « vérifié » montré aux clients engage-t-il l'éditeur ? Faut-il plutôt écrire « inscription vérifiée par PILIQI le … » ?

**État.** Décision prise le 09/12/2026 (analyse des écrans existants du module 2). Maquette à mettre à jour : « Vérification du cabinet » (211). Réponse en attente.
```

#### Lignes du tableau récapitulatif

```markdown
| D8 | Témoin du poste reconnu | Exempté de consentement, listé dans « Cookies et traceurs » ; 13 mois renouvelés à chaque connexion ; poste sans connexion depuis 13 mois retiré d'office ; ligne d'un poste retiré gardée 1 an | `comptes-et-equipe.md`, `emails-audit-fichiers.md`, `ecrans.md` | Décision prise le 09/12/2026 ; maquette et pages légales à mettre à jour ; réponse en attente |
| D9 | Inscription d'un cabinet au tableau de l'Ordre | N° et conseil régional déclarés ; l'éditeur compare dénomination, SIREN et siège sur l'annuaire, sinon attestation du conseil régional ; copie, date, voie et décision gardées au journal d'audit ; la voie réelle à l'écran | `cabinets.md`, `emails-audit-fichiers.md`, `inscription-et-verification.md` | Décision prise le 09/12/2026 ; maquette à mettre à jour ; réponse en attente |
```

### 7 bis.5 Questions pour l'éditeur

Chaque question se lit seule. L'option recommandée vient en premier. En attendant la réponse, les ajouts suivent l'option recommandée.

#### Q12 · Retirer un poste : que deviennent les sessions ouvertes sur lui ?

**Le contexte.**
- Retirer un poste empêche qu'un compte dont le mot de passe est encore son identifiant s'y connecte (`comptes-et-equipe.md`). Aucune règle ne dit ce que deviennent les sessions déjà ouvertes depuis ce poste.
- On retire un poste quand l'ordinateur est remplacé, vendu, volé ou sorti de l'établissement.
- La suspension, le retrait d'un compte et chaque accès redonné ferment déjà toutes les sessions de ce compte (`comptes-et-equipe.md`).
- Sur un poste reconnu, une session finit après 12 heures d'inactivité, et au plus 16 heures après la connexion, si Q5 reçoit la réponse a.

**Les options.**
- **a. Recommandée :** le retrait ferme, dans la même transaction, toutes les sessions ouvertes depuis ce poste, quel que soit le compte, sauf celle de qui retire.
  - Conséquences :
    - chaque session retient le poste par lequel elle s'est ouverte : son uuid, jamais le jeton ;
    - la fenêtre « Retirer » le dit (A9) ;
    - un ordinateur volé n'ouvre plus rien.
- **b. Seulement les sessions des comptes dont le mot de passe est encore l'identifiant**, que le poste seul laissait entrer.
  - Conséquences : moins de sessions fermées ; un compte qui a choisi son mot de passe reste ouvert sur l'ordinateur volé jusqu'à la fin de sa session.
- **c. Rien :** les sessions finissent d'elles-mêmes.
  - Conséquences : rien à coder ; jusqu'à 16 heures d'accès sur un ordinateur retiré.

#### Q13 · Reconnaître et retirer un poste dans un établissement en lecture seule

**Le contexte.**
- Un établissement suspendu, fermé, résilié ou révoqué est en lecture seule. Dans une société suspendue ou résiliée, l'équipe reste gérable (`societe-et-etablissements.md`).
- Aucune règle ne dit si ses postes se reconnaissent et se retirent encore.
- Un établissement cédé ne se rouvre jamais.
- Retirer un poste ferme une porte ; en reconnaître un en ouvre une.

**Les options.**
- **a. Recommandée :** « Retirer » est toujours permis. « Reconnaître ce navigateur » est permis tant que l'équipe de l'établissement se gère (suspension, fermeture temporaire, résiliation), et refusé dans un établissement cédé ou fermé pour cessation.
  - Conséquences : A10 ; un refus de plus au catalogue des messages.
- **b. Tout est refusé en lecture seule.**
  - Conséquences : un ordinateur volé pendant une suspension reste un poste reconnu jusqu'à la réouverture.
- **c. Tout est permis**, même dans un établissement cédé.
  - Conséquences : un établissement qui ne se rouvrira jamais garde une porte qu'on peut ouvrir.

#### Q14 · Un administrateur et les postes reconnus

**Le contexte.**
- Seuls le propriétaire et les responsables de l'établissement reconnaissent et retirent un poste (`comptes-et-equipe.md`, et le code existant).
- Un administrateur autorisé à « nommer et retirer les responsables » peut pourtant créer le compte d'un responsable, « dont il connaît alors le premier mot de passe », et lui redonner l'accès. Ce mot de passe, l'identifiant, n'ouvre le compte que sur un poste reconnu.
- Dans un établissement neuf, sans responsable, seul le propriétaire peut donc reconnaître le poste où le nouveau responsable se connectera la première fois.
- La règle ne dit pas non plus sur quels postes s'ouvre le compte d'un administrateur dont le mot de passe est encore son identifiant. Il choisit le sien à sa première connexion. Le code existant l'ouvre sur tout poste d'un établissement de sa portée (`PostesReconnus::ouvreLeCompte`).

**Les options.**
- **a. Recommandée :**
  - l'administrateur autorisé à nommer et retirer les responsables reconnaît et retire les postes des établissements de sa portée ;
  - le compte d'un administrateur dont le mot de passe est encore son identifiant s'ouvre sur tout poste d'un établissement de sa portée, comme dans le code existant.
  - Conséquences :
    - « Postes reconnus » s'ouvre à cet administrateur ;
    - A7 ne lui compte que les responsables ;
    - chaque geste s'inscrit au journal d'audit (A11).
- **b. Non.** Seul le propriétaire reconnaît un poste dans un établissement sans responsable. Sinon, l'administrateur redonne l'accès en présence de la personne, qui tape son mot de passe sur son écran.
  - Conséquences : les droits ne changent pas, mais un responsable créé par un administrateur ne se connecte seul qu'après le propriétaire.
- **c. Le responsable choisit son mot de passe sur l'écran de l'administrateur** qui crée son compte, comme un membre du cabinet. L'identifiant ne lui sert jamais de mot de passe.
  - Conséquences : la règle « Premier mot de passe » change pour ce cas ; aucun poste n'est nécessaire.

#### Q15 · Le premier mot de passe égal à l'identifiant, face à la recommandation de la CNIL

**Le contexte.**
- Les règles (`comptes-et-equipe.md`) :
  - « un compte créé par la société a pour premier mot de passe son identifiant » ;
  - pour un vendeur ou un observateur, « ce mot de passe n'expire pas » ;
  - un responsable ou un administrateur choisit le sien à sa première connexion ;
  - l'identifiant n'ouvre le compte que sur un poste reconnu.
- La CNIL (délibération n° 2022-100, § 29) : « Tout dispositif mettant en œuvre des mots de passe par défaut (qu'ils soient générés automatiquement ou par une personne initialisant le compte pour l'utilisateur) ne doit fournir que des mots de passe à usage temporaire et/ou doit imposer leur modification à la première connexion. Idéalement, le système devrait contraindre l'utilisateur à effectuer cette modification avant de lui permettre de réaliser d'autres actions. »
- La même délibération, § 42 : avec une restriction de l'accès, au moins 50 bits ; son exemple 3 demande au moins 16 chiffres.
  - Un identifiant de 8 chiffres vaut environ 27 bits.
  - Il n'est pas secret : le propriétaire et le responsable le lisent.
- Le § 43 liste les restrictions admises : temporisation, plafond d'essais, captcha, blocage. Un poste reconnu n'y figure pas, même s'il réduit beaucoup le risque.
- Q6 traite l'écart de ce premier mot de passe à l'ASVS (6.4.1, C2) ; celle-ci traite l'écart à la CNIL. Les deux se tranchent ensemble : l'option c reprend l'option b de Q6, et l'option a va avec l'option a de Q6.
- C'est une contradiction entre une décision de l'éditeur et une recommandation de la CNIL : le protocole veut qu'elle lui soit soumise.

**Les options.**
- **a. Recommandée :** l'identifiant reste le premier mot de passe, sur un poste reconnu seulement, mais il ne sert qu'une fois, pour tout compte. À sa première connexion, la personne choisit son mot de passe avant toute autre page, comme le responsable et l'administrateur aujourd'hui.
  - Conséquences :
    - la remise en main propre ne change pas ;
    - un vendeur tape un mot de passe d'au moins 8 caractères dès son premier jour ;
    - « n'expire pas » et l'alerte qui conseille de le changer disparaissent ;
    - A7 et la case « Mot de passe encore l'identifiant » ne comptent plus que les comptes jamais connectés ;
    - le § 29 est tenu. L'écart au § 42 se réduit à une seule connexion, sur un poste reconnu, et s'écrit dans `cahier/4`.
- **b. La règle reste.** L'écart aux § 29 et 42 s'écrit dans `cahier/4`, le poste reconnu tenant lieu de mesure compensatoire.
  - Conséquences : rien à redessiner ; un vendeur peut garder son identifiant pour mot de passe sans limite de temps ; le risque est à faire valider par le professionnel.
- **c. Un premier mot de passe tiré au hasard**, valable 7 jours et remis en main propre, comme l'option b de Q6.
  - Conséquences : la remise change ; un mot de passe de plus à taper à la caisse.

#### Q16 · Revérifier un cabinet déjà vérifié

**Le contexte.**
- Faute d'accès automatique, l'inscription au tableau se vérifie « une fois par l'éditeur ». Sa radiation, « constatée par l'éditeur », met fin à tous les liens du cabinet (`cabinets.md`).
- Aucune règle ne dit quand l'éditeur regarde de nouveau. Une radiation ou une suspension prononcée par l'Ordre n'arrive pas d'elle-même dans PILIQI (ordonnance n° 45-2138, art. 7, III, et art. 20).
- Le code d'activité est contrôlé avant le courrier. Pour les établissements, des revérifications au répertoire Sirene existent déjà : « une revérification négative après la validation alerte le propriétaire et l'éditeur sans rien bloquer » (`inscription-et-verification.md`).
- Un client ne lie qu'un cabinet vérifié, et le voit comme tel.

**Les options.**
- **a. Recommandée :** une fois par an, l'éditeur revérifie l'inscription de chaque cabinet (D9), et PILIQI relit son code d'activité et son état au répertoire Sirene.
  - Un écart alerte le propriétaire et l'éditeur, sans rien bloquer jusqu'à la décision de l'éditeur.
  - La carte montre « Revérifiée le … ».
  - Conséquences : une tâche annuelle dans la file de l'éditeur, une ligne par cabinet ; la règle « une fois » devient « une fois, puis chaque année ».
- **b. Jamais, sauf sur signalement** d'un client, de l'Ordre ou d'un tiers.
  - Conséquences : rien à faire ; un cabinet radié peut rester « vérifié » longtemps.
- **c. Chaque mois.**
  - Conséquences : sans accès automatique, une charge lourde pour l'éditeur.

#### Q17 · Les gestes de la vérification : au propriétaire seul ?

**Le contexte.**
- V2 à V8 montrent « Saisir le code », « Demander un nouveau courrier » et « Déposer des pièces » au propriétaire.
- L'ancien écran 104 s'ouvrait aussi aux administrateurs, et l'image 211 montre la vérification du cabinet à un membre du cabinet.
- Aucune règle ne dit si un administrateur, ou un membre du cabinet, fait ces gestes. La liste des gestes réservés au propriétaire ne les cite pas.
- Le courrier part au représentant légal. Le code prouve que la société s'inscrit elle-même.

**Les options.**
- **a. Recommandée :** la page s'ouvre en lecture à tout administrateur, et à tout membre du cabinet. Ses gestes sont au propriétaire seul : saisir le code, demander un nouveau courrier, déposer des pièces, déclarer l'inscription à l'Ordre. Le représentant légal garde la page publique du code du courrier.
  - Conséquences : A19 et A20.
- **b. Les gestes aussi à l'administrateur de tous les établissements.**
  - Conséquences : il dépose des pièces sur le représentant légal ; plus de personnes voient ces pièces.
- **c. La page au propriétaire seul :** les autres comptes reçoivent « Cette page n'est pas ouverte à votre compte. »
  - Conséquences : contraire aux images acceptées 104 (administrateurs) et 211 (membre du cabinet).

### 7 bis.6 À reporter par le coordinateur

Cette partie n'a rien changé ailleurs. Une fois D8 acceptée, il faut :
- dans 9.4 de cette étude et dans `cahier/9-site-public/pages-legales.md` (CT5, ligne 307), écrire la durée de `postes_reconnus` : « 13 mois après la dernière connexion sur ce poste ; renouvelé à chaque connexion » ;
- dans le registre de 9.2 et dans `cahier/9-site-public/pages-legales.md` (ligne 115), remplacer « Jusqu'à leur retrait » par « Jusqu'à leur retrait, d'office après 13 mois sans connexion ; la ligne d'un poste retiré, 1 an » ;
- ajouter cette durée à « Durées de conservation… » de `emails-audit-fichiers.md`.

Il faut aussi :
- transmettre à l'étude de la partie 13 F5 (`ETAPES_CAB`, `TEXTE_NON_VERIFIE`), F8 (« Collaborateurs ») et F9 ;
- ajouter à la liste des repères du début de cette étude A5 à A22, F1 à F9, D8 et D9, Q12 à Q17 et [S18] à [S22].

### 7 bis.7 Sources nouvelles

Toutes lues le 09/12/2026.

- **[S18] CNIL, délibération n° 2022-100 du 21 juillet 2022**, § 29, 42 et 43 : relus sur le PDF de [S2], dont [S2] ne citait pas le § 29.
- **[S19] CNIL, délibération n° 2020-091 du 17 septembre 2020** (lignes directrices « cookies et autres traceurs »), § 46 à 49 :
  - lus sur le PDF https://www.cnil.fr/sites/cnil/files/atoms/files/lignes_directrices_de_la_cnil_sur_les_cookies_et_autres_traceurs.pdf ;
  - ce texte ne fixe aucune durée : les 13 mois de D8 n'en viennent pas.
- **[S20] Ordonnance n° 45-2138 du 19 septembre 1945**, art. 3, 7, 7 ter et 20 :
  - lus sur la copie de Légifrance publiée par le ministère de l'Enseignement supérieur, version en vigueur au 10 janvier 2022 : https://www.enseignementsup-recherche.gouv.fr/sites/default/files/2022-01/ordonnance-n-45-2138-du-19-septembre-1945-portant-institution-de-l-ordre-des-experts-comptables-et-r-glementant-le-titre-et-la-profession-d-expert-com-16253.pdf ;
  - Légifrance a refusé la lecture (réponse 403).
- **[S21] Annuaire de l'Ordre des experts-comptables** (https://annuaire.experts-comptables.org) :
  - aucune interface (API) ni aucun export trouvé ;
  - ce qu'on y contrôle (dénomination, siège, SIREN) et « une homonymie ne vaut pas inscription » sont lus dans un guide non officiel : https://les-experts-comptables.fr/ressources/annuaire-ordre-experts-comptables.
- **[S22] Maquette et code de PILIQI** :
  - code de la maquette : `app-etab.js`, `app-etab2.js`, `app-cabr.js`, `app-real3.js` ;
  - images de `modeles/ecrans/`, `en-cours/images-module-2/` et `en-cours/images-module-2b/` ;
  - captures des trois écrans pour chaque compte qui les ouvre, à 1280 et 390 px ;
  - code de PILIQI : `PostesReconnus.php`, sa migration, `PosteReconnuResource.php` et `ListPostesReconnus.php` ;
  - SIREN contrôlés par la clé de Luhn : 812 345 678 (faux), 512 846 391 (faux), 009 900 119 (juste), 006 371 298 (juste).

## 8. Sources lues

Toutes lues le 09/12/2026. Légifrance a refusé la lecture de chaque page demandée (réponse 403) ; les textes de loi sont donc lus sur des sites officiels de repli (cnil.fr, entreprendre.service-public.gouv.fr, conseil-etat.fr, data.gouv.fr), ou, quand c'est dit, dans un extrait de Légifrance montré par un moteur de recherche. Chacun reste à relire sur Légifrance.

- **[S1] RGPD**, règlement (UE) 2016/679, texte publié par la CNIL :
  - articles lus : art. 4 (7, 8, 12), 5 (§ 1, c et e), 6 (§ 1, b, c et f), 12 (§ 3), 13, 14 (§ 1, d ; § 2, f ; § 3 ; § 5), titres des art. 15 à 22, art. 20 (§ 1), 21 (§ 1), 28 (§ 3), 32 (§ 1), 33 (§ 1, 2 et 5), 34 (§ 1 et 3) ;
  - pages : https://www.cnil.fr/fr/reglement-europeen-protection-donnees/chapitre1, `/chapitre2`, `/chapitre3`, `/chapitre4` ;
  - EUR-Lex (CELEX 32016R0679) a renvoyé une page vide.
- **[S2] CNIL, délibération n° 2022-100 du 21 juillet 2022**, recommandation relative aux mots de passe et autres secrets partagés :
  - lue en entier sur le PDF https://cnil.fr/sites/cnil/files/atoms/files/deliberation-2022-100-du-21-juillet-2022_recommandation-aux-mots-de-passe.pdf ;
  - paragraphes utilisés : § 32 à 37, 41 à 44, 52 à 61.
- **[S3] CNIL, délibération n° 2025-019 du 20 mars 2025**, recommandation relative à l'authentification multifacteur :
  - PDF « Version adoptée le 20 mars 2025 », https://cnil.fr/sites/cnil/files/2025-05/recommandation_relative_a_l_authentification_multifacteur.pdf ;
  - § 3.1, 3.2, 3.7, 3.9, 3.10 ;
  - page de présentation : https://www.cnil.fr/fr/recommandation-mfa.
- **[S4] CNIL, traceurs** :
  - « Cookies et traceurs : que dit la loi ? » (https://www.cnil.fr/fr/cookies-traceurs-que-dit-la-loi) ;
  - questions-réponses sur les lignes directrices et la recommandation (https://cnil.fr/questions-reponses-lignes-directrices-modificatives-et-recommandation-cookies-traceurs, questions 16 à 18) ;
  - lignes directrices : délibération n° 2020-091 du 17 septembre 2020 ; recommandation : n° 2020-092. La délibération n° 2025-131 du 18 décembre 2025 (plusieurs terminaux) est lue dans un résultat de recherche qui cite la recommandation consolidée publiée en janvier 2026 ; PDF non ouvert.
- **[S5] CNIL, recommandation « journalisation »**, délibération n° 2021-122 du 14 octobre 2021 :
  - sa durée de 6 à 12 mois est lue dans [S3], § 3.7 ;
  - le numéro et la date viennent de la page https://www.cnil.fr/fr/la-cnil-publie-une-recommandation-relative-aux-mesures-de-journalisation, vue dans un résultat de recherche.
- **[S6] Loi n° 2004-575 du 21 juin 2004 (LCEN)**, art. 1-1, 1-2, 6 et 19, et loi n° 78-17, art. 82 :
  - lues dans la fiche « Mentions obligatoires sur le site internet d'une entreprise », https://entreprendre.service-public.gouv.fr/vosdroits/F37351 (vérifiée le 13/10/2026) ;
  - et dans la fiche F31228 (vérifiée le 13/10/2026).
- **[S7] Loi n° 2024-449 du 21 mai 2024 (SREN)** : le transfert des mentions de l'art. 6 à l'art. 1-1 de la LCEN, d'après [S6] et des résultats de recherche ; le texte de la loi n'a pas été lu.
- **[S8] Code civil, art. 1127-1 à 1127-3** :
  - Légifrance a refusé la page ;
  - l'obligation de l'art. 1127-1, al. 1, et la dérogation de l'art. 1127-3 entre professionnels sont lues dans un extrait de Légifrance montré par un résultat de recherche (section LEGISCTA000032007249) ;
  - les art. 1127-4 à 1127-6 (remise d'un écrit électronique, formulaire détachable, lettre par courrier électronique) n'ont pas été lus : ils ne touchent pas ce module.
- **[S9] Décret n° 2021-1362 du 20 octobre 2021** :
  - lu à travers la décision du Conseil d'État du 30 juin 2023, n° 459724 (https://www.conseil-etat.fr/fr/arianeweb/CE/decision/2023-06-30/459724), qui rejette les recours et rappelle les durées du CPCE, art. L. 34-1, II bis ;
  - le texte du décret n'a pas été lu (Dalloz et Légifrance ont refusé la lecture).
- **[S10] INSEE, API Sirene et diffusion partielle** :
  - https://www.data.gouv.fr/dataservices/api-sirene-dont-unites-a-diffusion-partielle ;
  - points lus : statut « P », licence ouverte 2.0, prise en compte du dernier statut de diffusion, code de commerce, art. A123-96.
- **[S11] INPI, registre national des entreprises** :
  - seuls des résultats de recherche ont été vus (licence des données du RNE de 2024, accès aux API, page https://www.inpi.fr/ressources/propriete-intellectuelle/acces-aux-api-et-ftp) ;
  - les conditions de l'API sont à relire avant le code (module 2, `services-simules.js`).
- **[S12] CNIL, copie de pièce d'identité** : référentiel « gestion des impayés » (filigrane, qualité réduite), vu dans un résultat de recherche. Il n'est pas utilisé ici, car les pièces de la vérification sont chiffrées et effacées en 30 jours au plus.
- **[S13] Loi n° 94-665 du 4 août 1994, art. 2** : lu dans la page du ministère de la Culture https://www.culture.gouv.fr/thematiques/langue-francaise-et-langues-de-france/agir-pour-les-langues/garantir-l-emploi-du-francais, vue dans un résultat de recherche.
- **[S14] Directive (UE) 2019/882 (accessibilité)** :
  - application au 28 juin 2025 et champ des « services fournis aux consommateurs », vus dans des résultats de recherche ;
  - les pages de la DGCCRF ont refusé la lecture.
- **[S15] OWASP ASVS 5.0.0**, chapitres V6 (Authentication) et V7 (Session Management) : https://github.com/OWASP/ASVS/tree/master/5.0/en. C'est un référentiel technique, pas une loi : la feuille de route le prend pour l'audit de l'étape 15.
- **[S16] La Poste, lettre recommandée en ligne et API** : remise contre signature, avis de réception numérique ; pages d'aide https://aide.laposte.fr/professionnel/contenu/qu-est-ce-que-l-avis-de-reception-d-une-lettre-recommandee-en-ligne, vues dans un résultat de recherche.
- **[S17] CPCE, art. L. 100, et règlement eIDAS, art. 44 (envoi recommandé électronique)**, vus dans des résultats de recherche (guide de la DGE de 2021, ANSSI).
  - Le recommandé électronique vaut lettre recommandée s'il respecte eIDAS, et un destinataire professionnel n'a pas à y consentir.
  - La règle retient la lettre papier remise contre signature : rien ne change.

## 9. Pour les pages légales du site public

À copier dans `cahier/9-site-public/pages-legales.md`.

- **Ce que cette partie couvre.** Ce que la loi oblige PILIQI à dire sur ce module (RGPD, recommandations de la CNIL, mentions légales, contrat conclu en ligne).
- **Ce que donne chaque point :**
  - **Page** : la page où il va ;
  - **Phrase** : le texte à copier ;
  - **Source** : son fondement ;
  - **Vient de** : le fichier de règles, l'entrée de `cahier/4` ou la table qui porte la donnée.
- **Conventions.**
  - Les crochets [ ] marquent ce que l'éditeur remplit (son identité, ses prestataires) ou une durée qui attend sa réponse.
  - Un point marqué « Conditionnel » ne s'écrit que si l'éditeur retient l'option dite. Sans elle, la phrase promettrait ce que les règles ne tiennent pas.

### 9.0 Textes courts sur les écrans, qui renvoient à la politique de confidentialité

**PC0 · A3, au-dessus de « Recevoir le lien d'inscription »**
- Phrase : « Vos données. L'éditeur de PILIQI, [dénomination de l'éditeur], est responsable de leur traitement. Il utilise votre adresse e-mail, votre mot de passe (gardé haché), votre SIREN et l'adresse IP de votre demande pour créer votre compte, vérifier votre entreprise par courrier recommandé, prouver votre acceptation des conditions et protéger le service. Ses bases : le contrat et son intérêt légitime. Ces données sont gardées le temps de la relation puis 5 ans ; l'adresse IP, un an ; une demande non suivie, 30 jours. Vous pouvez y accéder, les faire rectifier ou effacer, en limiter l'usage, vous y opposer, les recevoir, et adresser une réclamation à la CNIL : voir la politique de confidentialité. Contact : [adresse e-mail]. »
- Source : RGPD, art. 13, § 1, a et c, § 2, a, b et d [S1] ; information par étapes admise par la CNIL (délibération n° 2025-019, § 3.9) [S3].
- Vient de : `comptes-et-equipe.md` (« Inscription d'une société »), R10, R12 ; tables `demandes_inscription`, `acceptations_conditions`.

**PC0b · K1 et K4, pour la personne qui choisit son adresse avec le code du courrier**
- Phrase : « Vos données. L'éditeur de PILIQI, [dénomination de l'éditeur], est responsable de leur traitement. Il utilise votre adresse e-mail et votre mot de passe (gardé haché) pour créer votre compte de propriétaire et vous connecter. Il garde la preuve de la saisie du code et de votre acceptation des conditions. Ses bases : le contrat et son intérêt légitime. Durées, droits et réclamation à la CNIL : voir la politique de confidentialité. »
- Source : RGPD, art. 13 [S1].
- Vient de : `inscription-et-verification.md` (« Propriétaire »), R10, R11.

**PC0c · M3 et e-mail du lien de l'expert-comptable**
- Phrase : « Vos données. Le propriétaire de [dénomination de la société] a donné à PILIQI votre nom et votre adresse professionnelle pour vous ouvrir un compte d'expert-comptable de la société. L'éditeur de PILIQI, [dénomination de l'éditeur], les utilise pour gérer votre accès et sa sécurité, sur la base de son intérêt légitime, le temps de votre compte puis 5 ans après son retrait. Vos droits et la réclamation à la CNIL : voir la politique de confidentialité. »
- Source : RGPD, art. 14, § 1, d, § 2, f, et § 3, b [S1].
- Vient de : `comptes-et-equipe.md` (« Premier mot de passe »), `cabinets.md`, R10, R12.

**PC0d · M4, première connexion d'un membre**
- Phrase : « Vos données. [Dénomination de la société] a donné à PILIQI votre nom pour vous ouvrir ce compte. L'éditeur de PILIQI, [dénomination de l'éditeur], l'utilise avec votre identifiant, votre mot de passe (gardé haché) et l'adresse IP de vos connexions (gardée un an), pour gérer votre accès et sa sécurité. Votre nom reste attaché aux documents que vous faites, aussi longtemps que la loi oblige à les garder. Vos droits : voir la politique de confidentialité. »
- Source : RGPD, art. 14, § 3, b [S1].
- Vient de : `comptes-et-equipe.md` (« Premier mot de passe », « L'historique garde le nom… »), `emails-audit-fichiers.md` (adresse IP), R10.

**PC0e · P5, mise en service de la double authentification**
- Phrase : « PILIQI garde le secret de votre application, chiffré, tant que la double authentification est en service, et vos codes de secours hachés. Seul le résultat de chaque vérification, réussie ou non, est noté, jamais le code. »
- Source : CNIL, délibération n° 2025-019, § 3.7 et 3.9 [S3].
- Vient de : `comptes-et-equipe.md` (« Double authentification »), R8, R12 ; tables `doubles_authentifications`, `codes_de_secours`.

### 9.1 Mentions légales

**ML1 · L'éditeur**
- Phrase : « PILIQI est édité par [dénomination, ou nom et prénom suivis de « entrepreneur individuel »], [forme juridique], au capital de [montant] €, dont le siège est [adresse], immatriculé au [registre du commerce et des sociétés de (ville), ou registre national des entreprises] sous le numéro [SIREN], numéro individuel d'identification à la TVA [numéro]. »
- Source : loi n° 2004-575, art. 1-1 et 19 [S6].
- Vient de : `CLAUDE.md` (« son créateur en est l'éditeur ») ; identité à fournir par l'éditeur.

**ML2 · Le contact**
- Phrase : « Pour nous joindre : [adresse e-mail], [numéro de téléphone]. »
- Source : loi n° 2004-575, art. 1-1 et 19 [S6].
- Vient de : `ecrans.md` (« l'éditeur du service s'y identifie avant toute inscription »).

**ML3 · Le directeur de la publication**
- Phrase : « Directeur de la publication : [nom et prénom]. »
- Source : loi n° 2004-575, art. 1-1 [S6].
- Vient de : identité à fournir par l'éditeur.

**ML4 · L'hébergeur**
- Phrase : « PILIQI est hébergé par [dénomination de l'hébergeur], [adresse], [numéro de téléphone], en [France, ou pays de l'Union européenne]. »
- Source : loi n° 2004-575, art. 1-1 [S6].
- Vient de : `outillage.md` (« hébergement en France ou dans l'Union européenne… le choix de l'hébergeur, payant, se soumet à l'éditeur »).

**ML5 · Les autres pages**
- Phrase : « Les conditions générales d'utilisation, la politique de confidentialité et la page « Cookies et traceurs » s'ouvrent depuis le pied de chaque page. »
- Source : loi n° 78-17, art. 82, et information sur les données personnelles (fiche F37351) [S6].
- Vient de : `ecrans.md` (« Chaque page publique… »), R13.

**ML6 · La langue**
- Phrase : « PILIQI, ses pages et ses conditions sont en français. »
- Source : loi n° 94-665, art. 2 [S13].
- Vient de : R13.

### 9.2 Politique de confidentialité

**PC1 · Le responsable du traitement**
- Phrase : « Le responsable du traitement des données décrites ici est [dénomination de l'éditeur], [adresse du siège], éditeur de PILIQI. Pour toute question sur vos données, écrivez à [adresse e-mail], ou par courrier à cette adresse. »
- Source : RGPD, art. 13, § 1, a [S1].
- Vient de : R10.

**PC2 · Le délégué (Conditionnel : seulement si l'éditeur en désigne un)**
- Phrase : « Délégué à la protection des données : [nom ou service], [coordonnées]. »
- Source : RGPD, art. 13, § 1, b (« le cas échéant ») [S1].
- Vient de : décision de l'éditeur.

**PC3 · Les deux rôles de PILIQI**
- Phrase : « Pour les comptes, la connexion, la double authentification, la vérification de votre société et la preuve des conditions acceptées, l'éditeur de PILIQI décide de l'usage de vos données : il en est responsable. Pour les données de l'activité de votre société (clients, ventes, documents), PILIQI agit pour votre société, qui en est responsable, selon le contrat de sous-traitance des conditions générales. »
- Source : RGPD, art. 4, 7 et 8, et art. 28, § 3 [S1].
- Vient de : R10 ; `cahier/1-cahier-des-charges.md` (« Données personnelles »).

**PC4 · Les données, leurs usages, leurs bases et leurs durées**
- Phrase, en tableau :

| Données | Pour quoi | Base | Gardées |
|---|---|---|---|
| Adresse e-mail et mot de passe du propriétaire (le mot de passe est gardé haché) | Créer le compte, se connecter, recevoir les liens | Contrat | Le temps du compte, puis 5 ans après son retrait ; une inscription close sans validation, 5 ans après la clôture ; une demande d'inscription non suivie, 30 jours après la fin de son lien |
| Identifiant de connexion de 8 chiffres | Se connecter | Contrat | Le temps du compte |
| Nom de chaque personne qui a un compte | Montrer qui fait quoi : documents, journal d'audit | Intérêt légitime | Aussi longtemps que les documents qui le portent sont gardés |
| SIREN, dénomination, catégorie juridique, code d'activité, établissements lus au répertoire Sirene | Vérifier que l'entreprise existe et est active, préparer ses établissements | Intérêt légitime | Le temps de la relation, puis 5 ans |
| Nom et qualité du représentant légal, adresse officielle du siège | Envoyer le courrier recommandé qui vérifie que l'entreprise s'inscrit elle-même | Intérêt légitime | Le temps de la relation, puis 5 ans ; 5 ans après la clôture d'une inscription non validée |
| Code du courrier (gardé haché), dates d'envoi et de remise, avis de réception | Valider la société et le prouver | Intérêt légitime | Le code, 30 jours après sa fin ; la preuve, le temps de la relation puis 5 ans |
| Pièces déposées : extrait Kbis ou du registre national des entreprises, pièce d'identité du représentant légal (chiffrées) | Vérifier la société à la main quand le courrier n'a pas abouti | Intérêt légitime | Jusqu'à la décision de l'éditeur, 30 jours au plus après le dépôt |
| Version des conditions acceptée, instant, société, personne | Prouver le contrat | Contrat | Le temps de la relation, puis 5 ans |
| Adresse IP et navigateur | Sécurité des connexions, limite des inscriptions et des essais, journal d'audit | Intérêt légitime | 1 an |
| Réponses du répertoire Sirene, du registre national des entreprises et de La Poste | Prouver ce que chacun a répondu | Intérêt légitime | 1 an ; les données retenues restent avec la vérification |
| Liens envoyés par e-mail | Confirmer une adresse, choisir un mot de passe, transmettre la propriété | Contrat | Jusqu'à leur usage ou leur fin, puis 30 jours |
| Secret de l'application d'authentification (chiffré) et codes de secours (hachés) | Double authentification | Contrat | Tant qu'elle est en service |
| Appareil de confiance (témoin et nom du navigateur) | Ne pas redemander le code sur l'appareil personnel choisi | Contrat | 30 jours, ou jusqu'au retrait |
| Postes reconnus d'un établissement | Permettre la connexion avec l'identifiant pour premier mot de passe | Intérêt légitime | Jusqu'à leur retrait, d'office après 13 mois sans connexion ; la ligne d'un poste retiré, 1 an |
| Date de la dernière connexion | Vous montrer votre connexion précédente | Intérêt légitime | Le temps du compte |
| Adresse professionnelle d'un expert-comptable de la société | Lui envoyer les liens de son mot de passe | Intérêt légitime | Le temps du compte, puis 5 ans après son retrait |
| Adresse de contact facultative d'un membre | Le joindre | Intérêt légitime | Jusqu'à ce qu'il l'efface, ou 5 ans après le retrait du compte |

- Source : RGPD, art. 5, § 1, c et e ; art. 6, § 1, b et f ; art. 13, § 1, c, et § 2, a [S1] ; CNIL, délibération n° 2025-019, § 3.2 et 3.7 [S3].
- Vient de : R10, R12 ; `comptes-et-equipe.md`, `inscription-et-verification.md`, `emails-audit-fichiers.md` ; tables `users`, `demandes_inscription`, `verifications_societe`, `codes_confirmation`, `pieces_verification`, `echanges_interfaces`, `acceptations_conditions`, `doubles_authentifications`, `codes_de_secours`, `appareils_retenus`, `postes_reconnus`.

**PC5 · D'où viennent les données**
- Phrase : « Certaines données ne viennent pas de vous :
  - le répertoire Sirene de l'INSEE et le registre national des entreprises de l'INPI, deux sources publiques, donnent l'identité de l'entreprise, le nom et la qualité de son représentant légal et l'adresse de son siège ;
  - votre société nous donne votre nom quand elle vous ouvre un compte, et le nom et l'adresse professionnelle de son expert-comptable quand elle lui en ouvre un. »
- Source : RGPD, art. 14, § 1, d, et § 2, f [S1].
- Vient de : `inscription-et-verification.md` (« Courrier recommandé »), `comptes-et-equipe.md`.

**PC6 · Qui reçoit les données**
- Phrase : « Vos données ne sont ni vendues ni louées. Les reçoivent, chacun pour sa part :
  - l'hébergeur de PILIQI, [dénomination] ;
  - [dénomination du prestataire d'envoi des e-mails], qui achemine les e-mails de PILIQI ;
  - La Poste, qui imprime, achemine et remet le courrier recommandé (nom et adresse du destinataire, contenu du courrier) ;
  - l'INSEE et l'INPI, que PILIQI interroge avec le SIREN saisi. »
- Source : RGPD, art. 13, § 1, e [S1].
- Vient de : `inscription-et-verification.md` (« Chaque fournisseur externe… est derrière une interface »), `outillage.md` (hébergeur et services extérieurs soumis à l'éditeur).

**PC7 · Où sont les données**
- Phrase : « PILIQI et ses sauvegardes sont hébergés en France ou dans un autre pays de l'Union européenne. [Prestataire d'envoi des e-mails : son pays ; s'il est hors de l'Union européenne, les garanties qui encadrent le transfert et le moyen d'en obtenir une copie.] »
- Source : RGPD, art. 13, § 1, f [S1].
- Vient de : `outillage.md` (« hébergement en France ou dans l'Union européenne, pour les données comme pour les sauvegardes »).

**PC8 · Ce qui est obligatoire**
- Phrase : « Pour inscrire votre société, il faut :
  - l'adresse e-mail et le mot de passe du propriétaire ;
  - le SIREN ;
  - l'acceptation des conditions.

  Sans eux, l'inscription n'est pas possible. L'adresse de contact d'un membre est facultative. »
- Source : RGPD, art. 13, § 2, e [S1].
- Vient de : `inscription-et-verification.md` (« Une société s'inscrit avec son SIREN… rien de plus »), `comptes-et-equipe.md`.

**PC9 · Aucune décision automatisée sur une personne**
- Phrase : « PILIQI refuse l'inscription de deux catégories d'entreprises, d'après leur catégorie juridique lue au répertoire Sirene : les personnes morales de droit public soumises au droit administratif, et les assujettis uniques à la TVA. Ce refus vise l'entreprise, jamais une personne : aucune décision fondée sur un traitement automatisé ne vous vise au sens de l'article 22 du RGPD. »
- Source : RGPD, art. 13, § 2, f, et art. 22 [S1].
- Vient de : `inscription-et-verification.md` (« Refus à l'inscription… »).

**PC10 · Vos droits**
- Phrase : « Vous pouvez demander l'accès à vos données, leur rectification et leur effacement. Vous pouvez aussi demander la limitation de leur traitement, et vous opposer, pour des raisons tenant à votre situation, à un traitement fondé sur notre intérêt légitime. Vous pouvez enfin recevoir, dans un format lisible par une machine, les données que vous nous avez fournies pour le contrat. Écrivez à [adresse e-mail] ou à [adresse postale]. Nous répondons dans le mois ; si la demande est complexe ou si les demandes sont nombreuses, ce délai peut être prolongé de deux mois, et nous vous le disons dans le premier mois. »
- Source : RGPD, art. 12, § 3 ; art. 13, § 2, b ; art. 15 à 21 ; art. 20, § 1 ; art. 21, § 1 [S1].
- Vient de : R10 ; Q10 (si l'éditeur retient l'option a, ajouter : « Vous pouvez aussi télécharger vos données depuis votre profil. »).

**PC11 · Ce que l'effacement ne touche pas**
- Phrase : « Certaines données ne peuvent pas être effacées tant que la loi oblige à les garder, par exemple les documents de vente et le journal de la caisse sécurisée, ni la preuve d'un contrat en cours. »
- Source : RGPD, art. 6, § 1, c, et art. 17 (dont les exceptions de son § 3, à relire) [S1].
- Vient de : R10 ; `caisse-et-clotures.md` (conservation de 10 ans).

**PC12 · La réclamation**
- Phrase : « Vous pouvez adresser une réclamation à la CNIL, sur www.cnil.fr. »
- Source : RGPD, art. 13, § 2, d [S1].
- Vient de : R10.

**PC13 · La sécurité de votre compte**
- Phrase : « Votre mot de passe est gardé haché, jamais en clair. Il compte au moins 8 caractères, dont trois au moins des quatre sortes (majuscules, minuscules, chiffres, caractères spéciaux), et n'est jamais votre identifiant ni ne le contient.
  Après cinq essais manqués, la connexion fait attendre deux minutes, puis le double à chaque nouvelle série de cinq, au plus 25 essais par 24 heures, sans jamais bloquer votre compte pour de bon. Chaque connexion vous montre la date de la précédente.
  La double authentification, par une application d'authentification, est proposée à chaque compte et obligatoire pour les comptes d'un cabinet d'expertise comptable ; ses codes de secours sont gardés hachés.
  Les liens envoyés par e-mail ne servent qu'une fois et expirent : une heure pour le mot de passe oublié, 24 heures pour l'inscription, une nouvelle adresse ou la transmission de la propriété, 7 jours pour le premier mot de passe d'un expert-comptable de la société.
  La suspension ou le retrait d'un compte ferme toutes ses sessions.
  Les échanges avec PILIQI sont chiffrés, les données le sont aussi sur ses serveurs, et les pièces déposées pour la vérification le sont à part. »
- Source : RGPD, art. 32, § 1 [S1] ; CNIL, délibération n° 2022-100, § 37, 42 et 43 [S2] ; délibération n° 2025-019 [S3].
- Vient de :
  - `comptes-et-equipe.md` (« Les essais de connexion manqués… », « À chaque connexion… », « Double authentification », « Liens envoyés par e-mail », « Mot de passe choisi… ») ;
  - R7 et son complément, R8, R9 ;
  - `outillage.md` (« TLS 1.2 au moins en transit, AES-256 au repos ») ;
  - `inscription-et-verification.md` (pièces chiffrées).
- Si l'éditeur répond Q1 par a, remplacer « proposée à chaque compte » par « obligatoire pour le propriétaire et les administrateurs, proposée aux autres comptes ».
- Si l'éditeur répond Q6 par a, ajouter après la première phrase : « Un mot de passe trop courant ou connu des fuites de données est refusé. »
- Une fois la règle écrite dans `comptes-et-equipe.md`, ajouter : « Changer votre mot de passe ferme vos autres sessions. » Le code le fait déjà (`app/Domain/Tenancy/Actions/ChangerSonMotDePasseAction.php`), mais aucune règle ne le dit encore : rattacher à M16.

**PC14 · Appareils connectés et journal des connexions (Conditionnel : Q3, option a)**
- Phrase : « Votre profil montre les appareils connectés à votre compte et vos 20 dernières connexions. Vous pouvez déconnecter un appareil, ou tous les autres. »
- Source : RGPD, art. 32 [S1] ; ASVS 7.5.2 [S15].
- Vient de : Q3 ; table `connexions` (M43).

**PC15 · Alertes de sécurité (Conditionnel : Q4, option a)**
- Phrase : « Un e-mail vous prévient d'une connexion depuis un appareil jamais vu, d'un mot de passe changé, d'une double authentification désactivée ou de nouveaux codes de secours. »
- Source : RGPD, art. 32 [S1] ; CNIL, délibération n° 2022-100, § 55 (notification d'un changement de canal, déjà décidée) [S2].
- Vient de : Q4 ; `comptes-et-equipe.md` (« l'ancienne est prévenue »).

**PC16 · Violation de données**
- Phrase : « Si une violation de vos données présente un risque élevé pour vous, nous vous en informons dans les meilleurs délais. »
- Source : RGPD, art. 34, § 1 [S1].
- Vient de : R14.

**PC17 · Le représentant légal**
- Ce texte figure aussi en bas du courrier recommandé (N8).
- Phrase : « Vous recevez ce courrier parce que vous êtes le représentant légal de [dénomination] et que quelqu'un a demandé l'inscription de cette entreprise dans PILIQI.
  L'éditeur de PILIQI, [dénomination de l'éditeur], responsable du traitement, a lu votre nom, votre qualité et l'adresse officielle du siège au registre national des entreprises (pour une association, au répertoire Sirene de l'INSEE), deux sources publiques. Il s'en sert pour vérifier que l'entreprise s'inscrit elle-même, ce qui est son intérêt légitime : empêcher qu'une entreprise soit inscrite par un autre.
  Ces données sont transmises à La Poste pour acheminer ce courrier. Elles sont gardées le temps de la relation puis 5 ans, ou 5 ans après la clôture d'une inscription non validée.
  Vous pouvez y accéder, les faire rectifier ou effacer, en limiter l'usage, vous y opposer, et adresser une réclamation à la CNIL. Écrivez à [adresse e-mail] ; la politique de confidentialité est sur [adresse du site]. »
- Source : RGPD, art. 14, § 1, § 2 et § 3, b [S1].
- Vient de : `inscription-et-verification.md` (« Courrier recommandé »), R10, R12 ; tables `verifications_societe`, `echanges_interfaces`.

**PC18 · Les comptes ouverts par la société**
- Phrase : « Si votre société vous a ouvert un compte, elle nous a donné votre nom ; pour un expert-comptable de la société, aussi son adresse professionnelle. Nous les utilisons pour gérer votre accès et sa sécurité, et votre nom reste attaché aux documents que vous faites. »
- Source : RGPD, art. 14, § 1, d, et § 2, f [S1].
- Vient de : `comptes-et-equipe.md` (« Premier mot de passe », « L'historique garde le nom… »).

### 9.3 Conditions générales d'utilisation

**CG1 · Les étapes du contrat**
- Phrase : « Pour inscrire votre société :
  1. vous choisissez son type d'activité, saisissez son SIREN, votre adresse e-mail et votre mot de passe, et acceptez ces conditions ;
  2. un lien, valable 24 heures, arrive à votre adresse ;
  3. sur la page de ce lien, vous choisissez vos établissements, puis revoyez chaque donnée sur un récapitulatif où vous pouvez la corriger ;
  4. vous confirmez : la société est créée, un e-mail en accuse réception, et un courrier recommandé part à son représentant légal, à l'adresse officielle du siège ;
  5. la saisie du code de ce courrier, valable 30 jours, valide la société. »
- Source : Code civil, art. 1127-1, 1° (dérogeable entre professionnels, appliqué quand même), et art. 1127-2 [S8].
- Vient de : `comptes-et-equipe.md` (« Inscription d'une société »), `inscription-et-verification.md`, R6.

**CG2 · Corriger avant de confirmer**
- Phrase : « Avant la création de la société, le récapitulatif vous permet de revoir et de corriger chaque donnée. »
- Source : Code civil, art. 1127-1, 2°, et art. 1127-2 [S8].
- Vient de : `comptes-et-equipe.md` (« Avant le bouton qui crée la société, un récapitulatif… »), R6.

**CG3 · Langue du contrat**
- Phrase : « Le contrat est conclu en français. »
- Source : Code civil, art. 1127-1, 3° [S8] ; loi n° 94-665, art. 2 [S13].
- Vient de : R13.

**CG4 · Archivage du contrat**
- Phrase : « PILIQI garde la version de ces conditions que votre société a acceptée, avec la date, l'heure et la personne qui l'a acceptée. L'espace de votre société la montre et permet de la télécharger. »
- Source : Code civil, art. 1127-1, 4° [S8].
- Vient de : R11 ; tables `versions_conditions`, `acceptations_conditions`.

**CG5 · Conserver et reproduire les conditions**
- Phrase : « Ces conditions se lisent et se téléchargent en PDF, depuis la case qui les fait accepter et depuis le pied de chaque page. »
- Source : Code civil, art. 1127-1, al. 1 [S8].
- Vient de : R11.

**CG6 · L'accusé de réception**
- Phrase : « Aussitôt la société créée, un e-mail en accuse réception : société créée, courrier parti, lien de la page « Vérification », avec la version des conditions acceptée. »
- Source : Code civil, art. 1127-2 [S8].
- Vient de : `comptes-et-equipe.md` (« aussitôt après, un e-mail en accuse réception »), R6, R11.

**CG7 · La déclaration**
- Phrase : « En cochant « Je déclare agir pour cette entreprise », vous déclarez agir pour elle ; seule la saisie du code du courrier recommandé en fait la preuve. »
- Source : —.
- Vient de : `comptes-et-equipe.md` (« simple déclaration dont la preuve reste le courrier recommandé »).

**CG8 · Avant la validation**
- Phrase : « Avant la validation par le code du courrier, aucune opération commerciale réelle n'est possible : ni ticket, ni facture, ni avoir, ni paiement, ni devis numéroté, ni PDF d'un document, ni e-mail à un client, ni transmission. Votre société se configure. »
- Source : —.
- Vient de : `inscription-et-verification.md` (« Avant la validation… »).

**CG9 · Le code saisi par une autre personne**
- Phrase : « La personne qui saisit le code devient propriétaire. Si ce n'est pas la personne inscrite, tous les comptes créés avant sont retirés de la société. »
- Source : —.
- Vient de : `inscription-et-verification.md` (« Propriétaire »).

**CG10 · La clôture sans code**
- Phrase : « Sans saisie du code dans les 30 jours qui suivent le dernier courrier, l'inscription est close et le SIREN libéré. L'adresse du propriétaire cesse alors d'être une adresse de connexion. »
- Source : —.
- Vient de : `inscription-et-verification.md` (« Clôture de l'inscription »).

**CG11 · Une nouvelle version**
- Phrase : « Une nouvelle version de ces conditions est présentée au propriétaire à sa connexion ; tant qu'il ne l'a pas acceptée, la version précédente s'applique. [Ce que devient un refus : à écrire par l'éditeur.] »
- Source : Code civil, art. 1127-1, al. 1 [S8].
- Vient de : R11.

**CG12 · La sous-traitance**
- Phrase : « Pour les données de l'activité de votre société, PILIQI agit pour elle, en sous-traitant : [clauses de l'article 28, § 3, a à h, du RGPD : instructions documentées, confidentialité, sécurité, sous-traitants ultérieurs, aide pour les droits des personnes, aide pour la sécurité et les violations, sort des données à la fin du contrat, audits]. »
- Source : RGPD, art. 28, § 3 [S1].
- Vient de : `cahier/1-cahier-des-charges.md` (« Données personnelles », ENF-16), R10 ; S11 de `cahier/4` (départ d'une société).

**CG13 · Les comptes de l'équipe**
- Phrase : « Chaque personne a son propre compte et garde son mot de passe pour elle. Le premier mot de passe d'un compte créé par la société est son identifiant, remis en main propre : il ne sert que depuis un poste reconnu de l'établissement, jusqu'à ce que la personne choisisse le sien. L'expert-comptable de la société choisit le sien par un lien envoyé à son adresse professionnelle. »
- Source : CNIL, délibération n° 2022-100, § 33 et 34 [S2].
- Vient de : `comptes-et-equipe.md` (« Premier mot de passe »).

### 9.4 Cookies et traceurs

**CT0 · Le principe**
- Phrase : « PILIQI ne pose que des témoins nécessaires à la connexion et à sa sécurité. La loi les dispense de votre consentement : PILIQI n'affiche donc pas de bandeau. Il ne pose aucun témoin de mesure d'audience ni de publicité, et aucune de ses pages ne charge de contenu d'un autre site. »
- Source : loi n° 78-17, art. 82 [S6] ; CNIL, lignes directrices (délibération n° 2020-091) et questions-réponses n° 16 à 18 [S4].
- Vient de : R13 ; `ecrans.md` (pas de site tiers) ; `demonstration.md` (sans traceur).

**CT1 à CT6 · Les témoins, en tableau** (nom, à quoi il sert, durée, quand il est posé)

| Repère | Nom | À quoi il sert | Durée | Posé |
|---|---|---|---|---|
| CT1 | __Host-piliqi-session | Garde votre connexion ouverte pendant votre visite | Jusqu'à la fin de la session ([durée selon Q5] ; aujourd'hui 2 heures d'inactivité) | À la première page |
| CT2 | XSRF-TOKEN | Empêche un autre site d'envoyer un formulaire à votre place | Celle de la session | À la première page |
| CT3 | remember_web_[suite de caractères] | Vous garde connecté sur votre appareil personnel, si vous, propriétaire, cochez « Rester connecté » | [30 jours selon Q5] | Seulement si vous cochez |
| CT4 | postes_connus | Retient, chiffrés, les comptes déjà connectés depuis ce navigateur, pour ne pas les faire attendre après des essais manqués | 1 an | À chaque connexion réussie |
| CT5 | postes_reconnus | Désigne un ordinateur de l'établissement reconnu par le propriétaire ou un responsable | 13 mois après la dernière connexion sur ce poste ; renouvelé à chaque connexion | Quand le poste est reconnu |
| CT6 | [nom du témoin de l'appareil de confiance] | Retient votre choix de ne plus saisir le code de la double authentification sur cet appareil | 30 jours | Seulement si vous cochez « Ne plus demander le code sur cet appareil pendant 30 jours » |

- Source : loi n° 78-17, art. 82 [S6] ; CNIL, traceurs d'authentification et de sécurité de l'authentification exemptés, avec une information recommandée (questions-réponses n° 16 à 18) [S4].
- Vient de : `comptes-et-equipe.md` (« Se souvenir de moi », « Ne plus demander le code… », postes reconnus) ; `app/Domain/Tenancy/Services/PostesConnus.php` (témoin `postes_connus`, un an) ; R8, R13 ; table `appareils_retenus`.
- À noter :
  - le témoin « Rester connecté » de Laravel dure par défaut bien plus de 30 jours ; sa durée doit être fixée à celle que Q5 retient ;
  - `postes_reconnus` est posé par `Cookie::forever` (`app/Domain/Tenancy/Services/PostesReconnus.php`), soit 5 ans : une durée bornée, par exemple 13 mois renouvelés à chaque connexion, se dit mieux sur la page ;
  - les noms en `__Host-` sont ceux de la production (`config/session.php`) ;
  - l'écran accepté dit « Rester connecté », la règle « Se souvenir de moi » (`comptes-et-equipe.md`) : c'est la même case, et la page reprend le mot de l'écran ;
  - la démonstration pose ses propres témoins, `__Host-piliqi-demo` (l'accès à une copie, jusqu'à sa fin, `app/Domain/Demonstration/Visites/TemoinsDesVisites.php`) et `__Host-piliqi-demo-session` : ce sont aussi des témoins d'authentification, sans mesure d'audience ; ils se listent sur la page « Cookies et traceurs » depuis le module de la démonstration, hors module 2.

## 10. Pour les pages de présentation du site public

Chaque phrase est prête pour la page. Elle ne dit que ce que les règles tiennent, et chacune porte sa règle d'origine. Les phrases conditionnelles ne s'écrivent que si l'éditeur retient l'option dite.

**Inscription**

- « Pour inscrire votre entreprise, il suffit de son SIREN, de votre adresse e-mail et d'un mot de passe. »
  - Règle : `inscription-et-verification.md` (« Une société s'inscrit avec son SIREN, son type d'activité et l'adresse e-mail et le mot de passe de son propriétaire, rien de plus »).
- « PILIQI lit votre entreprise au répertoire Sirene de l'INSEE et vous propose ses établissements actifs. »
  - Règle : `inscription-et-verification.md` (« PILIQI contrôle par API que l'entreprise existe et est active au répertoire Sirene ») et `societe-et-etablissements.md` (liste des établissements actifs).

**Vérification par courrier**

- « Votre SIREN n'appartient qu'à votre société dans PILIQI. »
  - Règle : `inscription-et-verification.md` (« un SIREN n'appartient qu'à une seule société dans tout PILIQI »).
- « Quand vous inscrivez vous-même votre société, seul le code d'un courrier recommandé, envoyé à son représentant légal à l'adresse officielle du siège et remis contre signature, la valide. »
  - Règle : `inscription-et-verification.md` (« Courrier recommandé », « Validation » ; l'autre voie, l'invitation d'un cabinet d'expertise comptable vérifié, valide sans courrier, d'où « vous-même »).
- « Pendant que le courrier arrive, vous configurez déjà votre société : établissements, équipe, catalogue. »
  - Règle : `inscription-et-verification.md` (« La société se configure… »).
- « Rien de réel ne part avant la validation : ni facture, ni e-mail à un client. »
  - Règle : `inscription-et-verification.md` (« Avant la validation, aucune opération commerciale réelle… »).
- « Le courrier n'arrive pas ? Un nouveau courrier se demande 15 jours après le premier, puis l'éditeur traite votre cas à la main. »
  - Règle : `inscription-et-verification.md` (« Un seul nouveau courrier peut être demandé, au plus tôt 15 jours après le premier… »).

**Comptes et connexion**

- « Chaque personne de votre équipe a son propre compte, avec ses droits, et se connecte avec son identifiant de 8 chiffres. »
  - Règle : `comptes-et-equipe.md` (rôles, identifiant).
- « Vos vendeurs n'ont pas besoin d'adresse e-mail : leur premier mot de passe, remis en main propre, ne sert que depuis un poste reconnu de l'établissement, jusqu'à ce qu'ils choisissent le leur. »
  - Règle : `comptes-et-equipe.md` (« Premier mot de passe », postes reconnus).
- « Après des essais manqués, PILIQI fait patienter, sans jamais bloquer votre compte pour de bon. »
  - Règle : `comptes-et-equipe.md` (« Les essais de connexion manqués font attendre, jamais bloquer pour de bon »).
- « Chaque connexion vous montre la date de la précédente. »
  - Règle : `comptes-et-equipe.md` (« À chaque connexion, la personne voit la date de sa connexion précédente »).
- « Un compte suspendu ou retiré est aussitôt déconnecté partout. »
  - Règle : `comptes-et-equipe.md` (« la suspension ou le retrait d'un compte ferme aussitôt toutes ses sessions »).
- À n'écrire qu'une fois la règle inscrite (M16) : « Changer votre mot de passe ferme vos autres sessions. »
  - Code : `app/Domain/Tenancy/Actions/ChangerSonMotDePasseAction.php` ; aucune règle ne le dit encore.
- « Propriétaire, vous retrouvez un mot de passe oublié par un lien envoyé à votre adresse, valable une heure, qui ne sert qu'une fois. »
  - Règle : `comptes-et-equipe.md` (« Liens envoyés par e-mail » ; l'adresse d'un autre compte « ne sert jamais à se connecter ni à retrouver un accès »).

**Double authentification**

- « La double authentification se met en service avec l'application de votre choix (FreeOTP, Aegis, Google Authenticator, Microsoft Authenticator…), et vous donne dix codes de secours. »
  - Règle : `comptes-et-equipe.md` (« Double authentification ») ; noms des applications : images acceptées de la double authentification (P5).
- « Elle est obligatoire pour tout compte d'un cabinet d'expertise comptable. »
  - Règle : `comptes-et-equipe.md` (« obligatoire pour tout compte d'un cabinet »).
- « Sur votre appareil personnel, si vous le demandez, PILIQI ne vous demande plus le code pendant 30 jours ; il le redemande toujours pour une signature, l'accord sur une déclaration de TVA ou le lien avec un cabinet. »
  - Règle : `comptes-et-equipe.md` (« Ne plus demander le code sur cet appareil pendant 30 jours »).

**Propriété et hébergement**

- « La propriété de votre société se transmet à un administrateur, qui l'accepte ou la refuse ; si elle est refusée, rien ne change et vous en êtes prévenu. »
  - Règle : `comptes-et-equipe.md` (« Transmission de la propriété »).
- « PILIQI et ses sauvegardes sont hébergés en France ou dans l'Union européenne. »
  - Règle : `outillage.md` (« hébergement en France ou dans l'Union européenne, pour les données comme pour les sauvegardes »).

**Conditionnelles**

- Si l'éditeur répond Q1 par a : « La double authentification est obligatoire pour le propriétaire et les administrateurs. »
  - Règle : Q1.
- Si l'éditeur répond Q3 par a : « Votre profil montre les appareils connectés à votre compte et vos dernières connexions ; un clic déconnecte tous les autres appareils. »
  - Règle : Q3 ; table `connexions`.
- Si l'éditeur répond Q4 par a : « Une connexion depuis un appareil jamais vu ? PILIQI vous prévient par e-mail. »
  - Règle : Q4.
- Si l'éditeur répond Q10 par a : « Vos données se téléchargent depuis votre profil. »
  - Règle : Q10.

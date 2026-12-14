# Étude de complétude · Partie 1 · Socle : moteur, session, sociétés, établissements, comptes, autorisations

Faite le 14/12/2026, sans rien modifier, sur :
- la maquette de la branche `claude/sauvegarde-maquette-cahier`, au commit fe566f38 (« Questions qui attendent l'éditeur : liste unique, avec les lots qui les attendent ») ;
- les règles du dépôt, au commit 2d8c2f7e (« Règles de la partie 26 : écrans communs et finition ») ; les numéros de ligne et les tailles cités sont ceux de ce commit, mesurés le 14/12/2026 (`LC_ALL=C.UTF-8 wc -m`).
- Q16.1, Q16.2, Q17.7, Q18.2, Q18.4, C19.12, Q22.1, Q23.1, Q23.6 à Q23.12, Q25.10, Q26.6, Q26.9 et Q26.10 restent ouvertes, et, pour le code, Q24.1, Q24.4, Q24.5 et Q25.7 : rien n'est bâti ici sur leur option a.

La partie 1 est la seule sans étude : ses écrans ont été redessinés au module 1 et acceptés le 08/12/2026, puis remis comme dans la maquette unique (décision de l'éditeur du 13/12/2026, dossier `en-cours/images-remises-p1-p2/`). Les études 2 à 26 ont déjà complété la plupart de ses écrans : cette étude part de leur inventaire (étude 26) et ne refait rien de ce qu'elles ont traité.

La base dans le navigateur, ses tests, `S`, `verifier.py`, les contrôles C0 à C18 et les cahiers 6 et 7, que le plan du module 1 décrit longuement, sont arrêtés (décision de l'éditeur du 09/12/2026, `nouveau-piliqi.md`, `demonstration.md`) : ils ne sont pas des manques ici.

Lu pour l'étude :

- `CLAUDE.md` ; `.claude/feuille-de-route.md` (étapes 1, 2 et 4).
- Les règles :
  - en entier : `comptes-et-equipe.md`, `connexion-et-securite.md`, `societe-et-etablissements.md`, `inscription-et-verification.md`, `isolation-et-lectures.md`, `isolation-espace-de-la-societe.md`, `emails-audit-fichiers.md`, `ecrans.md`, `nouveau-piliqi.md`, `organisation-du-travail.md`, `developpement.md`, `outillage.md`, `donnees-personnelles.md`, `administration-de-l-editeur.md` ;
  - par passages : `abonnements.md` (l. 20, 29 à 35, 57, 63, 66 et 67), `caisse-et-clotures.md` (l. 108 à 140, effacements), `documents-de-vente.md` (l. 40 à 56, mentions et identité imprimée), `echanges-cabinet-client.md` (l. 16).
- Le plan à 26 modules, module 1 (`plan-26-modules.md`, l. 1026 à 1231).
- La maquette :
  - `PARTIES-ET-ECRANS.md` (écrans de la partie 1 des 229 et des 86 ; section 5, D2 et D14), `CONTRADICTIONS.md` (S138, l. 646 à 657 ; S139), `en-cours/MODULE-1.md` ;
  - `en-cours/images-module-1/LISEZMOI.md` et `en-cours/images-remises-p1-p2/LISEZMOI.md` avec `remise.json` (les 20 écrans de la partie 1 et chaque différence gardée ou remise) ;
  - le code : `app-m1.js` (l. 60 à 120, liste et fiche d'un établissement ; l. 641, fenêtre de statut d'un compte ; l. 762, `etablissementsDuCompte` ; l. 806 à 837, `pgComptes` ; l. 914 à 920, portée d'un administrateur ; l. 978 à 1006, établissement principal ; l. 1059 à 1112, `pgAudit`), `app-real.js` (l. 206, l. 300 à 312, routes et gardes), `app-real3.js` (l. 306, `pgSocId`), `app-fin2.js` (l. 120 à 165, menus de l'espace de la société ; l. 427), `base/lectures-permises.js` (LP-01, l. 25 à 90).
- Les études 2 à 26, par chaque mention de « partie 1 », « module 1 », des écrans 003, 022, 023, 029, 042, 060, 061, 100, 101, 102, 105, de « Comptes », « Établissements », « Équipe de l'établissement », « Journal d'audit », « Identité » (grep) ; en entier les études 24, 25 et 26, comme modèles ; l'étude 2 pour la connexion, la transmission (T1 à T9) et PC0d.
- `cahier/1` (§ 30, ENF-14) ; `cahier/2` : `journal_audit.md`, `users.md`, `affectations.md`, `etablissements.md`, `periodes_activite.md`, `societes.md` ; `cahier/4` : R5 (l. 2235), R23 (l. 2806), R25 (l. 2931 à 2965) ; `cahier/5` : L01 à L06 (l. 354 à 558), L08 (l. 589), L11 (l. 688), L12 (l. 720) ; `cahier/9-site-public/pages-legales.md` (PC0d, l. 38 ; PC4, l. 97 à 122) et `pages-de-presentation.md` (75 lignes, « Module 2 »).
- Les images :
  - vues : `modeles/ecrans/societe/100-identite-et-parametres-fiscaux.webp`, `101-comptes-et-roles.webp`, `102-journal-d-audit.webp` ; `en-cours/images-module-26/E26.6-journal-d-audit-heure-repetee-clair-1280.webp` ; `en-cours/images-module-07/E7.9-identite-de-la-societe-mediateur-clair-1280.webp` ; `en-cours/images-module-26b/F14.11b-identite-type-d-activite-clair-1280.webp` ; `en-cours/images-module-21/E21.2-101-comptes-colonne-paie-clair-1280.webp` et sa variante `…-administrateur-d-une-selection-…` ; `en-cours/images-remises-p1-p2/A-modification-clair-1280.webp` ;
  - lues par leur `LISEZMOI.md` ou `remise.json` seulement : les autres images de `images-module-1/` et de `images-remises-p1-p2/`.

Décisions de l'éditeur appliquées : les écrans venus avec la maquette unique et les images acceptées du module 1 se gardent tels quels et se complètent seulement de ce qu'une règle exige (13/12/2026) ; chaque question a une option a qui s'applique sans réponse et ne remplace jamais une décision écrite (13/12/2026) ; aucune opération de banque, rien ne se supprime (12/12/2026) ; un geste d'affichage n'appelle jamais le serveur, aucun écran ne lit plus que ce qu'il montre (09/12/2026) ; « établissement », jamais « magasin » (07/12/2026).

Repères : M1.n (manques), D1.n (décisions de droit), Q1.n (questions), E1.n (écrans existants complétés), F1.n (défauts), LR1.n (lignes de règle), C1.n (contradictions), [S1] à [S7] (sources).

Vocabulaire : « journal des connexions » (la liste des connexions d'un compte, `connexion-et-securite.md`, l. 58) ; « entrée « Connexion » » (la ligne que la maquette inscrit au journal d'audit, catégorie « Accès ») ; « gestion des accès » (créer, suspendre, retirer, réintégrer un compte, changer son rôle, ses cases ou sa portée).

### Ce que couvre la partie

| Sujet | Écrans | Règles | Traité par |
|---|---|---|---|
| La société : identité, mentions, historique | 100 (052), 003, 029, 042 | `societe-et-etablissements.md`, l. 64 à 67 ; `documents-de-vente.md`, l. 44, 51 à 54 ; `inscription-et-verification.md`, l. 70 | E3.2, E3.5, E7.9, E8.7, E9.9, E14.4, F14.11b ; E3.3, E26.8 ; ici D1.1, E1.2 |
| Les établissements : liste, création, fiche, activités, fermeture, cession | 105 (030), fiche, création ; 022, 060 (020) | `societe-et-etablissements.md` ; `comptes-et-equipe.md`, l. 45 | Module 1 et remise ; E9.12, E19.9, E24.4, E24.5, E25.7 ; E26.3 ; cession : étude 19 ; ici D1.1, E1.3 |
| Comptes, rôles, autorisations, « Je vends moi-même ici » | 101 (029), 023, 061 (021) | `comptes-et-equipe.md` ; `connexion-et-securite.md`, l. 15 à 19, 68 à 70 | Module 1 et remise ; E9.10, E21.2, E22.8 ; transmission : étude 2, T1 à T9 ; ici Q1.1, C1.4 |
| Journal d'audit de la société | 102 (031) | `emails-audit-fichiers.md`, l. 35 à 48, 73, 75, 101 à 115 ; `caisse-et-clotures.md`, l. 110, 124, 125 | E9.11, E14.5, E20.12, E22.1, E22.6, E23.10, E24.11, E25.1, E26.6 ; ici D1.2, Q1.2, E1.1 |
| Session, changement d'établissement ou d'espace, menus | Barre du haut, menu du compte, « Mes établissements » | `ecrans.md`, l. 70 à 77, 90 | Étude 2 (connexion) ; E26.1 à E26.4, Q26.6 (ouverte) ; ici F1.1, F1.2 |

## 1. En bref

- La partie 1 est presque complète : chaque écran a été redessiné au module 1 ou complété par une autre étude ; les règles du socle (comptes, autorisations, isolation, session) sont écrites et suivies par la maquette. L'isolation de chaque écran est vérifiée : rien à ajouter.
- Ce qui manque, en peu de points :
  - le droit : deux mentions du code de commerce que PILIQI n'imprime jamais (société en liquidation, location-gérance ou gérance-mandat ; D1.1) ; l'information des personnes sur le journal d'audit (D1.2) ; l'empreinte du mot de passe d'un compte retiré, gardée cinq ans sans usage (Q1.1) ; la durée des lignes de connexion, que les règles ne fixent pas (Q1.2) ;
  - le journal d'audit (102) n'a ni période ni export, que deux règles exigent (E1.1) ;
  - trois index manquent au `cahier/2` ;
  - des défauts : le menu « Espace client (proposé) » montre « Journal d'audit » à un administrateur et compte les établissements (F1.1, F1.2) ; les images remises portent un SIREN dont la clé est fausse (F1.4) ; le `cahier/5` garde des renvois et des marques dépassés (F1.3, F1.5).
- Deux décisions de droit, deux questions (option a par défaut), trois écrans à compléter, aucun écran nouveau, aucun e-mail nouveau, cinq lignes de règle.
- `societe-et-etablissements.md` (39 962 caractères) ne reçoit aucune ligne : chaque ligne proposée va dans un fichier qui a la place.

## 2. Ce qui est complet

### 2.1 Les écrans, et qui les a traités

| Écran | Image la plus récente | Traité par | Ce qui reste ici |
|---|---|---|---|
| 003, 029, 042 « La société » d'un établissement | `en-cours/images-module-03/` (E3.3) ; `en-cours/images-module-26/` (E26.8) | E3.3, F3.4, F3.6 à F3.8, C11 ; E26.8 | Rien |
| 022, 060 « Coordonnées » (020) | `modeles/ecrans/etablissement/022-coordonnees-etablissement-mtr.webp` | E26.3 (rien à dessiner) ; écran discutable D2 | Rien |
| 023, 061 « Équipe de l'établissement » (021) | `en-cours/images-remises-p1-p2/B-equipe-*` ; fenêtres `B-autorisations-*`, `B-cocher-je-vends`, refus `C1`, `C2` | Module 1, remise du 13/12/2026 | Rien ; la fenêtre de suspension et de retrait est celle de 101 (E22.8, sous Q22.1 ouverte) |
| 100 « Identité » (052) | `en-cours/images-module-26b/F14.11b-identite-type-d-activite-*` | E3.2, E3.5, E7.9, E8.7, E9.9, E14.4, F14.11b ; écran discutable D14 | E1.2 (D1.1) |
| 101 « Comptes » (029) | `en-cours/images-module-21/E21.2-101-comptes-colonne-paie-*` | E9.10, E21.2, E22.8 ; « Magasins » déjà devenu « Établissements » (F26.1) | Rien (C1.4) |
| 102 « Journal d'audit » (031) | `en-cours/images-module-26/E26.6-journal-d-audit-heure-repetee-*` | E9.11, E14.5, E20.12, E22.1, E22.6, E23.10, E24.11, E25.1, E26.6 | E1.1 |
| 105 « Établissements » (030), création, fiche | `en-cours/images-remises-p1-p2/A-etablissements-*`, `A-creation*`, `A-modification*`, refus `C3` à `C5` | Module 1, remise ; E9.12, E19.9, E24.4, E24.5, E25.7 | E1.3 (D1.1) |
| Menus de l'espace de la société et du compte | `modeles/ecrans/societe/075-bonjour-j-morel.webp`, `105` | E3.5, E22.1, E23.10, E24.4, E26.1, E26.2, E26.4 ; Q26.6 (ouverte), F26.20 | F1.1, F1.2 |

### 2.2 Les points de règle déjà tenus

- Diffusion partielle au répertoire Sirene : R5 (`cahier/4`, l. 2235) et `societe-et-etablissements.md` suivent la page de l'INSEE mise à jour le 01/12/2026 [S4] : pour un entrepreneur individuel, le nom, l'enseigne et l'adresse précise sont masqués ; pour une personne morale, l'adresse précise et la géolocalisation seulement. Rien à changer.
- Mentions de l'identité : SIREN, « RCS » suivi de la ville du greffe (l'aide du champ « Immatriculation » le dit, image F14.11b), siège, forme, capital, capital variable, « EI » (`documents-de-vente.md`, l. 44, 53, 54) : conformes à R. 123-237, 1° et 2° [S2]. Il manque seulement les mentions « le cas échéant » (D1.1).
- Secret des correspondances et accès d'un administrateur aux données des comptes (RGPD, art. 5 et 32 [S5]) :
  - PILIQI n'a pas de messagerie entre les personnes d'une société : les fils sont ceux de la société avec son cabinet, lus selon les droits sur « Mon cabinet » (`echanges-cabinet-client.md`, l. 16) ; l'éditeur ne les lit jamais (`administration-de-l-editeur.md`, l. 41) ;
  - un administrateur ne voit ni mot de passe, ni secret, ni connexion d'un autre compte ; il ne voit l'identifiant d'un membre de sa portée que par un geste inscrit au journal d'audit (`connexion-et-securite.md`, l. 16 et 17) ; chaque personne voit ses connexions dans son profil (l. 58) ; le journal d'audit, où la maquette inscrit aussi les connexions (ci-dessous), n'est lu que par le propriétaire (`emails-audit-fichiers.md`, l. 36 ; `comptes-et-equipe.md`, l. 91).
- Les connexions au journal d'audit : aucune règle ne le dit en toutes lettres, mais `comptes-et-equipe.md`, l. 26, fait de l'éditeur le responsable « du journal d'audit de ces gestes », la connexion comprise ; `emails-audit-fichiers.md`, l. 48, range à part l'adresse IP « du journal d'audit » ; le test de L05 efface ses traces au bout d'un an (`cahier/5`, l. 510) ; le `cahier/2` n'a pas d'autre table des connexions (seulement `sessions`, et `users.premiere_connexion_le`) ; la maquette inscrit « Première connexion », « Déconnexion » et les connexions au journal (`app-m1.js`, l. 1062 à 1066). Cette étude les tient donc pour des entrées du journal d'audit, catégorie « Accès » ; si l'éditeur en décide autrement, D1.2 et Q1.2 ne parlent plus que du journal des connexions du profil.
- Accès de l'éditeur aux données d'une société : `administration-de-l-editeur.md`, l. 37 à 44 (étude 25).
- Session, changement d'établissement ou d'espace, menu du compte, « Mes établissements », pages de refus : `ecrans.md`, l. 70 à 77 ; étude 2 (connexion, profil, appareils) ; étude 26 (menus, cartes, pages d'erreur).
- Transmission de la propriété : `comptes-et-equipe.md`, l. 97 à 103 ; étude 2, T1 à T9 (dessinés).
- Cession d'un établissement : étude 19.
- Isolation des comptes : LP-01 (`base/lectures-permises.js`) ne rend à un administrateur que les comptes qu'il gère et les établissements de sa portée, et rend vide « établissement principal » à qui n'a pas accès à tous (l. 85), comme le veulent `isolation-et-lectures.md`, l. 24 et 53, et `connexion-et-securite.md`, l. 16.

## 3. Ce qui manque

### 3.1 Le droit

| Repère | Point | Source | Où |
|---|---|---|---|
| M1.1 | « Société en liquidation » et « Locataire-gérant » ou « Gérant-mandataire » ne s'impriment nulle part ; aucune règle ne les cite | Code de commerce, R. 123-237, 3° et 4° [S2] ; service-public.fr [S3] | D1.1, LR1.1, E1.2, E1.3 |
| M1.2 | L'information donnée à la première connexion d'un compte (PC0d) ne dit pas que ses gestes et ses connexions vont au journal d'audit, que le propriétaire les lit, ni combien de temps | CNIL, délibération n° 2021-122, § 13 [S1] ; code du travail, L. 1222-4 [S6] | D1.2, LR1.2 |
| M1.3 | L'empreinte du mot de passe d'un compte retiré se garde 5 ans (`emails-audit-fichiers.md`, l. 114), alors que la réintégration repart de l'identifiant (`comptes-et-equipe.md`, l. 82 ; `connexion-et-securite.md`, l. 68 et 70) et que R25 dit qu'elle n'en a pas besoin | RGPD, art. 5, § 1, c et e ; art. 17, § 1 [S5] | Q1.1, LR1.3, C1.1 |
| M1.4 | La durée des lignes de connexion n'est fixée nulle part : « aussi longtemps que le journal d'audit » (`emails-audit-fichiers.md`, l. 48) vaut 5 ou 10 ans selon la catégorie (`caisse-et-clotures.md`, l. 110 et 124) | CNIL, délibération n° 2021-122, § 8, 19 et 20 [S1] | Q1.2, LR1.4, LR1.5, C1.3 |

### 3.2 Les besoins des professionnels

| Repère | Rôle | Téléphone ou ordinateur | Besoin | Manque |
|---|---|---|---|---|
| — | Propriétaire | Les deux | Créer et régler les établissements, les comptes, les cases, transmettre la propriété | Rien (module 1, étude 2) |
| M1.5 | Propriétaire | Ordinateur | Relire le journal d'audit d'un mois ou d'une année passés, pour un litige avec un salarié ou un contrôle | 102 ne lit que ce qu'il a, sans période (E1.1) |
| M1.6 | Propriétaire | Ordinateur | Remettre le journal d'audit d'une période à son avocat, à un contrôleur, à son expert-comptable | Aucun export (E1.1) |
| M1.7 | Propriétaire d'une société en liquidation, ou qui exploite un fonds en location-gérance | Les deux | Des documents aux mentions exactes | Aucun champ (D1.1) |
| — | Administrateur de tous les établissements | Les deux | Gérer les comptes et les établissements de sa portée | Rien (LP-01, module 1) |
| — | Administrateur d'une sélection | Les deux | Gérer ses établissements sans rien apprendre des autres | Rien ; F1.2 dans le menu proposé |
| — | Responsable | Téléphone surtout | L'équipe de son établissement, en cartes sur le téléphone (`ecrans.md`, l. 36) | Rien (remise, `B-equipe-*-390`) |
| — | Vendeur, observateur | Téléphone surtout | Savoir ce que PILIQI garde de lui | M1.2 (D1.2) |
| — | Expert-comptable de la société | Ordinateur | Lire l'identité de la société | Rien (E14.4) |

Sur un téléphone, 101, 102 et 105 sont des tableaux de la société, qui défilent de côté (`ecrans.md`, l. 36) : rien à dessiner.

### 3.3 Les écrans et leurs états

| Repère | Écran | Ce qui manque | Où |
|---|---|---|---|
| M1.8 | 102 | Période et export | E1.1 |
| M1.9 | 100 | « Société en liquidation » | E1.2 (D1.1) |
| M1.10 | Fiche d'un établissement | Exploitation du fonds | E1.3 (D1.1) |
| M1.11 | Menu « Espace client (proposé) » | Deux entrées fausses | F1.1, F1.2 |
| M1.12 | Images remises de la partie 1 | SIREN et SIRET à clé fausse | F1.4 |

### 3.4 L'isolation

Chaque écran de la partie est vérifié ; il ne laisse deviner ni un autre établissement ni une autre société, et désigne chaque ligne par son uuid :

| Écran | Ce qui est lu | Vérifié |
|---|---|---|
| 003, 029, 042 | La société et le seul établissement ouvert | E26.8 ; rien des autres établissements |
| 023, 061 | Les comptes de l'établissement ; l'identifiant selon `connexion-et-securite.md`, l. 16 | Remise ; refus C1 à C5 sans nom d'un autre établissement |
| 100 | La société | Rien d'un établissement |
| 101 | Les comptes que gère le compte connecté (LP-01) ; ses établissements dans la portée (`etablissementsDuCompte`, `app-m1.js`, l. 762) | Le compteur « 9 comptes » compte les seules lignes lues |
| 102 | Le journal de la société, pour le propriétaire seul (`app-real.js`, l. 300 à 312) | Une adresse forgée reçoit la page de refus |
| 105, fiche, création | Les établissements de la portée ; « Principal » vide pour un administrateur d'une sélection (LP-01, l. 85) | `isolation-et-lectures.md`, l. 24 |
| Menu proposé | Le nombre d'établissements de la société | F1.2 |

| Repère | Manque |
|---|---|
| M1.13 | Le libellé « Établissement » ou « Établissements » du menu proposé dit à tout compte si la société en a plusieurs (F1.2) |

Aucune ligne d'isolation nouvelle : l'export de E1.1 lit le journal de la seule société du propriétaire, sous `SocieteScope`.

### 3.5 La vitesse

| Repère | Écran | Lecture | Index qui manque au `cahier/2` |
|---|---|---|---|
| M1.14 | 102 | Les entrées de la seule période choisie (`developpement.md`, l. 36) | `journal_audit` (societe_id, created_at), que `developpement.md`, l. 62, exige déjà pour le journal du cabinet, même table ; `journal_audit.md` n'a aucun index en dehors de ses unicités |
| M1.15 | 101 | Les comptes de la société, par pages, triés par la base (l. 36) | `users` (societe_id, statut, name), comme les membres d'un cabinet (l. 62) |
| M1.16 | 023, 061 | Les affectations de l'établissement | `affectations` (societe_id, etablissement_id) : ses unicités commencent par user_id |

L'index (societe_id, origine, instant) de E22.6 n'est pas refait ici : les filtres de 102 travaillent sans le serveur sur la période chargée (`ecrans.md`, l. 33) ; il ne sert que l'export ou une recherche hors période.

### 3.6 Les lots du code

| Repère | Lot | Ce qui manque |
|---|---|---|
| M1.17 | L03 (l. 418) | Colonnes de D1.1 : `societes.en_liquidation boolean` non nulle, défaut `false` ; `etablissements.exploitation varchar(20)` non nulle, défaut `propre`, contrôle `exploitation IN ('propre', 'location_gerance', 'gerance_mandat')` ; tests : impression sur chaque document, figement à l'émission, isolation |
| M1.18 | L04 (l. 456) | Q1.1 a : effacement au retrait (empreinte, secret, codes de secours, appareils de confiance, sessions), test de la réintégration avec l'identifiant pour premier mot de passe ; index M1.15 et M1.16 |
| M1.19 | L05 (l. 490) | Période et export de 102, index M1.14, `expire_le` d'un an des entrées « Connexion » (Q1.2 a) ; le test de la l. 511 est à corriger (C1.2) |
| M1.20 | L11 (l. 688) | Route de 105 et marque levée (F1.3) |
| M1.21 | L12 (l. 720) | Titre de 101, marques levées, colonnes de droits (F1.5, C1.4) |
| — | L01, L02, L06, L08 | Rien de nouveau : les menus de L06 attendent Q26.6 (F1.1, F1.2) ; la carte de L08 est N26.5 de l'étude 26 |

## 4. Décisions de droit

Deux décisions, prises là où aucune règle ne décide. Chacune est écrite comme une entrée du `cahier/4`, à numéroter par le coordinateur. Aucune ne fait appel à un service extérieur.

### Texte de D1.1

```markdown
## D1.1 · Les mentions « Société en liquidation », « Locataire-gérant » et « Gérant-mandataire »

**Question.** PILIQI imprime l'identité légale de la société (raison sociale, forme, capital, SIREN, immatriculation, siège). Doit-il aussi imprimer l'état de liquidation de la société et la qualité de locataire-gérant ou de gérant-mandataire d'un établissement ?

**Décision de Claude.** Oui. La société porte une case « Société en liquidation » ; chaque établissement porte la façon dont son fonds est exploité : « En propre » (au départ), « Location-gérance » ou « Gérance-mandat ». Chaque mention s'imprime avec l'identité légale, partout où celle-ci s'imprime (devis, factures, tickets, avoirs), et se fige à l'émission.

**Pourquoi**
- Toute personne immatriculée indique, sur ses factures, notes de commande, tarifs, documents publicitaires et correspondances, le cas échéant, sa qualité de société en état de liquidation, et sa qualité de locataire-gérant ou de gérant-mandataire [S2, R. 123-237, 3° et 4°].
- Les mentions de la facture renvoient à ces articles [S3].
- Aucune règle de PILIQI ne les prévoit : `documents-de-vente.md`, l. 44 et 51 à 54, et `societe-et-etablissements.md`, l. 64 et 65, n'en disent rien.
- Le fonds donné en location-gérance est celui d'un établissement : la mention se règle donc par établissement, et ne s'imprime que sur ses documents.

**Ce que PILIQI fait**
1. Identité de la société (100) : une case « Société en liquidation », que règle qui règle l'identité ; décochée au départ.
2. Fiche d'un établissement : « Exploitation du fonds », trois choix, réglés par qui modifie la fiche (`comptes-et-equipe.md`, l. 45).
3. Impression : « Société en liquidation » après la raison sociale et la forme ; « Locataire-gérant » ou « Gérant-mandataire » après l'adresse de l'établissement ; chaque document les fige à son émission, comme le reste de l'identité.
4. Chaque changement s'inscrit au journal d'audit (`emails-audit-fichiers.md`, l. 35 : réglages de la société, paramètres des établissements).
5. Rien d'autre ne change : une société en liquidation continue d'émettre ses documents ; PILIQI ne déduit l'état de liquidation d'aucun registre.
6. Règles : `documents-de-vente.md`, « Identité imprimée » (LR1.1) ; `cahier/2` : `societes.en_liquidation`, `etablissements.exploitation` (L03).

**Ce sur quoi repose la décision (à confirmer)**
- Code de commerce, R. 123-237 [S2], lu dans la fiche du greffe du tribunal de commerce de Paris, Légifrance ayant refusé la lecture.
- La mention du contrat d'appui au projet d'entreprise, que le même article prévoit « le cas échéant », n'est pas couverte : elle vise un entrepreneur accompagné par une structure, que PILIQI ne sait pas nommer.

**Questions au professionnel**
- La date d'ouverture de la liquidation et le nom du liquidateur doivent-ils figurer sur les documents ?
- Le contrat d'appui au projet d'entreprise est-il un cas que PILIQI doit couvrir ?
- Un ticket de caisse est-il un « papier d'affaires » au sens de R. 123-237 ?

**État.** Décision de Claude du 14/12/2026, à confirmer.
```

### Texte de D1.2

```markdown
## D1.2 · Dire à chaque personne que ses gestes et ses connexions vont au journal d'audit

**Question.** Un compte créé par la société (administrateur, responsable, vendeur, observateur) voit, à sa première connexion, une information courte sur ses données (PC0d). Doit-elle parler du journal d'audit ?

**Décision de Claude.** Oui. L'information courte de la première connexion dit aussi que les gestes et les connexions du compte s'inscrivent au journal d'audit de la société, que lit le propriétaire, et combien de temps ils s'y gardent.

**Pourquoi**
- Les personnes dont l'activité est journalisée doivent en être informées, avec la durée de conservation des traces [S1, § 13].
- Aucune information concernant personnellement un salarié ne peut être collectée par un dispositif qui n'a pas été porté préalablement à sa connaissance [S6].
- Le journal d'audit nomme l'auteur de chaque geste (`emails-audit-fichiers.md`, l. 35 à 37), que le propriétaire lit seul (l. 36) ; PC0d parle du nom, de l'identifiant, du mot de passe et de l'adresse IP, pas du journal.

**Ce que PILIQI fait**
1. PC0d, à la page du premier mot de passe (image `en-cours/images-module-2/M4-premier-mot-de-passe-*`), reçoit une phrase : « Vos gestes dans PILIQI et vos connexions s'inscrivent au journal d'audit de [dénomination de la société], que lit son propriétaire : vos gestes y restent jusqu'à dix ans, vos connexions un an. »
2. Les durées citées suivent la règle en vigueur (Q1.2) ; si elle change, la phrase change avec elle.
3. La politique de confidentialité porte les mêmes durées (section 9).
4. Règles : `comptes-et-equipe.md`, l. 27 (LR1.2).

**Ce sur quoi repose la décision (à confirmer)**
- CNIL, délibération n° 2021-122 du 14/10/2021, § 13 [S1].
- Code du travail, L. 1222-4 [S6].

**Questions au professionnel**
- La société, comme employeur, doit-elle informer ou consulter ses représentants du personnel avant d'utiliser le journal d'audit pour suivre l'activité de ses salariés ?
- La première connexion s'inscrit au journal avant que la personne lise la phrase : l'information donnée par celui qui crée le compte, en lui remettant son identifiant, suffit-elle pour cette première ligne ?

**État.** Décision de Claude du 14/12/2026, à confirmer.
```

### Compléments d'entrées existantes de `cahier/4`

| Entrée | Complément |
|---|---|
| R5 (l. 2235, diffusion partielle) | Relue le 14/12/2026 sur la page de l'INSEE mise à jour le 01/12/2026 [S4] : aucun changement |
| R23 (l. 2806, données de l'inscription et de la connexion) | L'information de la première connexion parle du journal d'audit et de ses durées (D1.2) |
| R25 (l. 2931, durées de conservation) | Compte retiré : empreinte du mot de passe, secret et codes de la double authentification effacés au retrait (Q1.1 a), ce qui accorde le tableau avec ses l. 2959 et 2962 (C1.1) ; lignes de connexion, au journal des connexions comme au journal d'audit : 1 an (Q1.2 a) ; gestion des accès : 5 ans ; opérations : 10 ans |

### Lignes du tableau récapitulatif

| Repère | Sujet | Décision | Règles | Maquette |
|---|---|---|---|---|
| D1.1 | Liquidation, location-gérance, gérance-mandat | Case de la société, choix de chaque établissement ; imprimés avec l'identité légale, figés à l'émission | LR1.1 | E1.2, E1.3 |
| D1.2 | Information sur le journal d'audit | Une phrase de plus dans PC0d : gestes et connexions au journal, lu par le propriétaire, durées | LR1.2 | PC0d (image M4) |

## 5. Questions à l'éditeur

Chaque question porte une option a recommandée, la plus sûre, qui s'applique sans réponse. Aucune ne touche une décision de l'éditeur : `emails-audit-fichiers.md`, l. 48 (fin) et l. 114, sont des décisions de Claude du 09/12/2026 ; l'adresse IP gardée un an (décision de l'éditeur du 10/12/2026, `connexion-et-securite.md`, l. 58 ; `emails-audit-fichiers.md`, l. 108) ne change pas.

### Q1.1 · Le mot de passe d'un compte retiré

**Écrans.** Aucun (101, 023 et 061 ne changent pas).

**Le contexte.** Quand la société retire un compte, PILIQI garde son empreinte de mot de passe cinq ans (`emails-audit-fichiers.md`, l. 114). Elle ne sert plus à rien : un compte réintégré repart de son identifiant comme premier mot de passe, pour une seule connexion (`comptes-et-equipe.md`, l. 82 ; `connexion-et-securite.md`, l. 68 et 70), et R25 dit que les données d'authentification ne se gardent pas au-delà de la vie du compte (`cahier/4`, l. 2959 et 2962). Le RGPD ne laisse garder que ce qui sert [S5, art. 5, § 1, c et e].

**Les options.**
- **a. Recommandée : au retrait, PILIQI efface l'empreinte du mot de passe, le secret et les codes de secours de la double authentification, les appareils de confiance et les sessions ; l'adresse de contact reste cinq ans ; le nom reste dans l'historique.**
  - Conséquences : une donnée sensible de moins à protéger ; la réintégration ne change pas ; R25 et la règle s'accordent (LR1.3, C1.1).
- **b. Garder l'empreinte cinq ans, comme aujourd'hui.**
  - Conséquences : R25 est à corriger ; une empreinte gardée sans usage, qui fuirait avec la base.
- **c. Tout effacer au retrait, l'adresse de contact comprise.**
  - Conséquences : la société ne peut plus joindre l'ancien membre par PILIQI, par exemple pour un document qu'il a fait.

**État.** Option a par défaut.

### Q1.2 · Combien de temps garder les lignes de connexion

**Écrans.** E1.1 (102, entrées « Connexion ») ; « Vos appareils et connexions » du profil (étude 2), qui ne change pas.

**Le contexte.** Chaque connexion laisse une ligne au journal des connexions du compte et, dans la maquette, une entrée « Connexion » au journal d'audit. Son adresse IP s'efface après un an (décision de l'éditeur du 10/12/2026). La ligne elle-même se garde « aussi longtemps que le journal d'audit » (`emails-audit-fichiers.md`, l. 48), qui a plusieurs durées : 10 ans pour les opérations, 5 ans pour la gestion des accès (`caisse-et-clotures.md`, l. 110 et 124). La CNIL recommande de six mois à un an pour ces traces, et jusqu'à trois ans dans les cas les plus courants quand c'est justifié [S1, § 8 et 19]. Les gestes eux-mêmes gardent leur auteur et leur heure avec leur durée.

**Les options.**
- **a. Recommandée : un an, comme l'adresse IP ; la gestion des accès reste 5 ans, les opérations 10 ans.**
  - Conséquences : un seul effacement pour la ligne et son adresse ; la preuve d'un geste reste avec le geste ; LR1.4 et LR1.5 ; la phrase de D1.2 dit « un an ».
- **b. Trois ans.**
  - Conséquences : une justification à écrire [S1, § 19] ; deux effacements, l'adresse à un an, la ligne à trois.
- **c. Cinq ans, comme la gestion des accès.**
  - Conséquences : au-delà de la recommandation de la CNIL, sans obligation légale qui le demande.

**État.** Option a par défaut.

## 6. Écrans

### Ce qui vaut pour tous les écrans

- Les écrans de la partie gardent leur aspect : ceux de la maquette unique et ceux remis le 13/12/2026 (`images-remises-p1-p2/`) ; chaque ajout se cerne d'un liseré pointillé « Ajout », à son aspect.
- Sur un téléphone, les listes d'un établissement passent en cartes, les tableaux de la société défilent de côté (`ecrans.md`, l. 36) ; chaque image se fait à 1 280 et 390 pixels, en clair et en sombre.
- Chaque ligne se désigne par son uuid ; aucun ajout ne montre un autre établissement ni une autre société.

### Écrans existants complétés

#### E1.1 · 102 « Journal d'audit » : la période et l'export

- **Image « Tel qu'il est »** : `en-cours/images-module-26/E26.6-journal-d-audit-heure-repetee-clair-1280.webp` (vue) ; filtre « Exports de mon expert-comptable » de E14.5, `en-cours/images-module-14/E14.5-journal-d-audit-exports-de-mon-expert-comptable-clair-1280.webp` (non ouverte pour cette étude).
- **Tel qu'il est** : « Journal d'audit · 34 entrées. Une entrée ne change jamais ; vous ne voyez que ce que votre portée montre. » ; filtres Catégorie, Établissement, Origine ; recherche ; colonnes Date (heure de Paris), Catégorie, Action, Établissement, Auteur, Afficher ; ni période ni export.
- **Ajout** : « Période », à gauche des filtres : « Ce mois-ci » au départ, puis un mois, une année ou deux dates ; changer de période ouvre une nouvelle page, comme un lien, sans rien enregistrer (`ecrans.md`, l. 33 ; `developpement.md`, l. 36).
- **Ajout** : « Exporter », à droite de la recherche, menu « CSV » et « XLSX » : les entrées de la période et des filtres affichés, avec l'outil de l'état des charges (`emails-audit-fichiers.md`, l. 73) ; l'export s'inscrit lui-même au journal (l. 75).
- **Changé** : rien. **Retiré** : rien.
- **Données fixes** : « Connexion depuis « Qui regarde » » devient « Connexion » (le sélecteur « Qui regarde » est un outil de la démonstration) ; le pied « Affichage de 1 à 9 sur 9 résultats » et l'en-tête « 34 entrées » donnent le nombre des lignes montrées (écart déjà noté dans l'annotation de l'image E26.6).
- **Vitesse** : une requête, les entrées de la période sur l'index (societe_id, created_at) (M1.14) ; filtrer, chercher, trier, compter et déplier une entrée sans appel au serveur ; l'export, un travail en file.

#### E1.2 · 100 « Identité » : « Société en liquidation »

- **Image « Tel qu'il est »** : `en-cours/images-module-26b/F14.11b-identite-type-d-activite-clair-1280.webp` (vue, lue par l'expert-comptable déclaré) ; vue du propriétaire : `en-cours/images-module-09/E9.9-identite-taille-de-l-entreprise-clair-1280.webp` (non ouverte pour cette étude).
- **Tel qu'il est** : carte « Identité légale » (SIREN, type d'activité, raison sociale, forme juridique, libellé exact de la forme, capital social, « Capital variable », immatriculation, n° TVA), puis « Siège social », « Assurance professionnelle », « Enregistrer » ; aucune mention de liquidation.
- **Ajout** (D1.1, LR1.1) : sous « Capital variable », un interrupteur « Société en liquidation », avec l'aide « Imprimée sur vos devis, factures, tickets et avoirs tant que la case est cochée (code de commerce, R. 123-237). » ; en lecture seule pour l'expert-comptable déclaré, comme le reste de la carte (E14.4).
- **Changé** : rien. **Retiré** : rien.
- **Vitesse** : une colonne de la même ligne de `societes`.

#### E1.3 · Fiche d'un établissement : « Exploitation du fonds »

- **Image « Tel qu'il est »** : `en-cours/images-remises-p1-p2/A-modification-clair-1280.webp` (vue).
- **Tel qu'il est** : boutons « Changer de SIRET », « Ne plus l'indiquer comme établissement principal », « Fermer l'établissement », « Céder l'établissement » ; cartes « Répertoire Sirene » (SIRET, territoire, NIC, adresse en lecture seule), « Établissement » (nom, code, adresse e-mail), « Activités de l'établissement » ; « Sauvegarder les modifications », « Annuler » ; rien sur l'exploitation du fonds.
- **Ajout** (D1.1, LR1.1) : dans la carte « Établissement », sous l'adresse e-mail, « Exploitation du fonds » : « En propre », « Location-gérance », « Gérance-mandat », avec l'aide « En location-gérance ou en gérance-mandat, la mention « Locataire-gérant » ou « Gérant-mandataire » s'imprime sur les documents de cet établissement. » ; en lecture seule pour qui ne modifie pas la fiche, comme le nom.
- **Changé** : rien. **Retiré** : rien.
- **Vitesse** : une colonne de la même ligne d'`etablissements`.

### Écrans du cabinet à moderniser

Aucun : la partie 1 n'a pas d'écran de l'espace du cabinet.

### Écrans nouveaux

Aucun. Aucun e-mail nouveau : Q1.1 et Q1.2 n'envoient rien ; D1.2 change une phrase d'une page déjà dessinée (étude 2, PC0d).

### Défauts

Chaque défaut se propose à l'éditeur avec son image corrigée, dessinée à part sur une page « Correction proposée », qui s'applique sauf s'il dit non (`nouveau-piliqi.md`).

| Repère | Où | Ce qui ne va pas | Correction |
|---|---|---|---|
| F1.1 | Menu « Espace client (proposé) », `app-fin2.js`, l. 163 | « Journal d'audit » s'offre à un administrateur, que la route refuse ensuite | Entrée réservée au propriétaire (`ecrans.md`, l. 90 ; `comptes-et-equipe.md`, l. 91), quel que soit le choix de Q26.6 (ouverte) tant que ce menu reste |
| F1.2 | Même menu, `app-fin2.js`, l. 161 | « Établissement » ou « Établissements » selon le nombre d'établissements de la société, montré à tout compte | Libellé fixe « Établissements », comme l'autre menu (`app-fin2.js`, l. 127) ; l'entrée suit la garde de 105 (`isolation-et-lectures.md`, l. 24 ; `ecrans.md`, l. 90) |
| F1.3 | `cahier/5`, L11, l. 700 et 717 | Route de 105 `{"v":"soc","t":"mags"}`, alors que le code dit `etabs` ; marque « Attend l'écran de la maquette : activités … dans 105 … territoire », alors que la création et la fiche les montrent (module 1, remise) | Route `{"v":"soc","t":"etabs"}` ; marque levée, avec le renvoi aux images `A-creation*` et `A-modification*` |
| F1.4 | `en-cours/images-remises-p1-p2/` (12 pages) | SIREN 753 118 902 et SIRET 753 118 902 00012 : leur clé de Luhn est fausse, alors que la maquette montre des données « aux formats réels » (`nouveau-piliqi.md`, l. 14) et que le module 1 a pris 007 788 995 | Données fixes : SIREN 007 788 995 de Maison Ferrand et ses SIRET (`images-module-1/LISEZMOI.md`, l. 29 et 37) ; la maquette vivante (`maquette/demo/`) ne porte pas ce SIREN : la correction ne touche que ces 12 pages et leurs images |
| F1.5 | `cahier/5`, L12, l. 732, 746 et 747 | Titre « Comptes et rôles », alors que la page dit « Comptes » ; marques « acceptation de la transmission de la propriété (S139) » et « case « Je vends moi-même ici » dans 023 et 061 », alors que ces écrans sont dessinés (étude 2, T1 à T9 ; `B-cocher-je-vends`) | Titre « Comptes » ; marques levées, avec leurs renvois ; colonnes de droits : C1.4 |

### Messages et textes de la partie

| Fichier et place | Texte | Taille |
|---|---|---|
| `cahier/9-site-public/pages-legales.md`, PC0d, l. 39, après « … pour gérer votre accès et sa sécurité. » | « Vos gestes dans PILIQI et vos connexions s'inscrivent au journal d'audit de [dénomination de la société], que lit son propriétaire : vos gestes y restent jusqu'à dix ans, vos connexions un an. » | Une phrase |
| Documents (devis, factures, tickets, avoirs), après la raison sociale et la forme | « Société en liquidation » | 23 caractères |
| Documents d'un établissement, après son adresse | « Locataire-gérant » ou « Gérant-mandataire » | 16 ou 18 caractères |
| 100, aide de l'interrupteur | « Imprimée sur vos devis, factures, tickets et avoirs tant que la case est cochée (code de commerce, R. 123-237). » | Une ligne |
| Fiche d'un établissement, aide du choix | « En location-gérance ou en gérance-mandat, la mention « Locataire-gérant » ou « Gérant-mandataire » s'imprime sur les documents de cet établissement. » | Une ligne |
| 102, libellés | « Période », « Ce mois-ci », « Exporter », « CSV », « XLSX » | — |

### Lignes d'isolation à écrire

Aucune : chaque lecture de la partie reste sous `SocieteScope` ou `EtablissementScope`, et les lectures permises qu'elle utilise sont déjà écrites (`isolation-et-lectures.md`, l. 24 et 50 à 55 ; LP-01).

### Lignes de règle à écrire

Tailles mesurées le 14/12/2026 par `LC_ALL=C.UTF-8 wc -m` au commit 2d8c2f7e, sur des copies modifiées dans le dossier de travail, effacées ensuite. `societe-et-etablissements.md` ne reçoit rien : D1.1 va dans « Identité imprimée » de `documents-de-vente.md`. S'il fallait un jour y écrire, il se partagerait en « Société : identité, réglages communs, régime de TVA » et « Établissements : création, activités, fermeture, cession », avec le tableau de `CLAUDE.md` et les `paths` mis à jour.

| Repère | Fichier et place | Texte | Taille après |
|---|---|---|---|
| LR1.1 | `documents-de-vente.md`, après la l. 54 (« La dénomination d'un entrepreneur individuel… »), quatre espaces | « - Une société en liquidation porte la mention « Société en liquidation », et un établissement dont le fonds est exploité en location-gérance ou en gérance-mandat la mention « Locataire-gérant » ou « Gérant-mandataire » : chacune s'imprime avec l'identité légale, partout où celle-ci s'imprime, et se fige à l'émission (code de commerce, R. 123-237) (décision de Claude du 14/12/2026). » | 25 634 (389 de plus) |
| LR1.2 | `comptes-et-equipe.md`, l. 27, mots ajoutés | « à la première connexion d'un compte créé par la société et à la mise en service » devient « à la première connexion d'un compte créé par la société, où elle dit aussi que ses gestes et ses connexions s'inscrivent au journal d'audit de la société, que lit le propriétaire, et combien de temps ils s'y gardent (décision de Claude du 14/12/2026), et à la mise en service » | 29 562 (196 de plus) |
| LR1.3 | `emails-audit-fichiers.md`, l. 114, ligne remplacée (deux espaces), sous Q1.1 a | « - Compte retiré : empreinte du mot de passe, secret et codes de secours de la double authentification, appareils de confiance et sessions, effacés au retrait (décision de Claude, option recommandée, 14/12/2026) ; adresse de contact, 5 ans après le retrait ; le nom reste dans l'historique tant que les documents qui le portent sont gardés. » | 28 817 (166 de plus) |
| LR1.4 | `emails-audit-fichiers.md`, l. 48, fin remplacée, sous Q1.2 a | « le journal des accès garde ses lignes, sans adresse IP ni navigateur, aussi longtemps que le journal d'audit (décision de Claude du 09/12/2026). » devient « les lignes de connexion (journal des connexions de chaque compte, entrées « Connexion » du journal d'audit) s'effacent aussi après 1 an, les autres entrées du journal d'audit gardant leur durée (décision de Claude, option recommandée, 14/12/2026). » | 28 920 avec LR1.3 (103 de plus) |
| LR1.5 | `caisse-et-clotures.md`, après la l. 124 (« les entrées d'audit de gestion des accès (après 5 ans) ; »), six espaces, sous Q1.2 a | « - les entrées d'audit de connexion (après 1 an) ; » | 36 050 (56 de plus) |

## 7. Contradictions

| Repère | Entre | Ce qui se contredit | Ce que propose l'étude |
|---|---|---|---|
| C1.1 | `cahier/4`, R25, l. 2959 et 2962 (données d'authentification pas au-delà de la vie du compte ; la réintégration n'a pas besoin de l'ancienne empreinte), et son propre tableau, avec `emails-audit-fichiers.md`, l. 114 (empreinte gardée 5 ans après le retrait) | Une entrée qui dit deux choses | Q1.1 a ; LR1.3 |
| C1.2 | `cahier/5`, L05, l. 511 (« filtres et période (gestes qui changent ce que la page contient : appel au serveur, qui retient le choix du compte…) ») et `ecrans.md`, l. 33 (filtrer n'appelle jamais le serveur ; une autre période ouvre une nouvelle page sans rien enregistrer) | Le test demande ce que la règle interdit | Le test devient : « filtres sans appel au serveur ; une autre période ouvre une nouvelle page, sans rien enregistrer » |
| C1.3 | `emails-audit-fichiers.md`, l. 48 (lignes de connexion « aussi longtemps que le journal d'audit ») et `caisse-et-clotures.md`, l. 110, 124 et 125 (10 ans, 5 ans, 5 ans après la relation) | Une durée qui renvoie à trois durées | Q1.2 a ; LR1.4, LR1.5 |
| C1.4 | `cahier/5`, L12, l. 732 (« une seule page Comptes, avec les colonnes de droits lues dans les cases (S138) »), avec `CONTRADICTIONS.md`, S138 (l. 652), et la décision de l'éditeur du 13/12/2026 (écrans gardés tels quels, complétés seulement de ce qu'une règle exige), avec l'image E21.2 | L'ancienne page 101 montrait Charges, TVA, Mon cabinet et Accord sur la TVA ; la page acceptée ne les montre plus, et aucune règle n'exige ces colonnes : les cases se lisent dans la fenêtre « Modifier la portée et les autorisations de société » (`app-m1.js`, l. 914 à 916) | L12 suit l'image E21.2 : « une seule page Comptes, comme l'image E21.2 ; les cases de chaque compte se lisent dans sa fenêtre » (F1.5) ; rien n'est ajouté à 101 |

## 8. Sources lues

Toutes lues le 14/12/2026. Légifrance a refusé la lecture (403) et l'édition PDF de codes.droit.org dépassait la taille lisible ; EUR-Lex a rendu une page vide : chaque texte est lu dans une autre source, dite ici.

| Repère | Source | Ce qui en est lu |
|---|---|---|
| [S1] | CNIL, délibération n° 2021-122 du 14/10/2021, recommandation sur la journalisation (PDF de cnil.fr) | § 8 (six mois à un an), § 13 (information des personnes et durée), § 19 (jusqu'à trois ans dans les cas les plus courants, jamais justifiés par la seule prescription pénale), § 20 (obligation légale ou finalité particulière), mot à mot |
| [S2] | Code de commerce, R. 123-237, lu dans la fiche « Mentions obligatoires » du greffe du tribunal de commerce de Paris (PDF, non daté) | 1° à 6° : numéro unique, « RCS » et ville du greffe, siège, liquidation, location-gérance ou gérance-mandat, contrat d'appui ; la version en vigueur depuis le 15/05/2022 (décret n° 2022-725) n'est connue que par un extrait de recherche de Légifrance : lu en résumé |
| [S3] | entreprendre.service-public.fr, fiche F37371 sur les mentions d'une facture (« Vérifié le 08 décembre 2025 ») | Mentions obligatoires, renvois à R. 123-237 et R. 123-238 |
| [S4] | insee.fr, page 7456564, diffusion partielle (mise à jour le 01/12/2026) | Données masquées d'un entrepreneur individuel et d'une personne morale ; renvois à R. 123-232 et R. 123-232-1, lus seulement par cette page |
| [S5] | RGPD, articles publiés par la CNIL (cnil.fr) | Art. 5, § 1, c et e ; art. 17, § 1 et § 3, b ; art. 32, § 1, b, et § 4, mot à mot |
| [S6] | Code du travail, L. 1222-4, sur code.travail.gouv.fr (« Mis à jour le 01/05/2008 ») | L'article entier |
| [S7] | CNIL, délibération n° 2025-019, § 3.7, citée par R25 | Non relue : citée seulement par R25 |

## 9. Pour les pages légales du site public (`cahier/9-site-public/pages-legales.md`)

- 9.0, PC0d (l. 38) : ajouter la phrase de D1.2 ; « Vient de » : `comptes-et-equipe.md`, l. 27 (LR1.2), `emails-audit-fichiers.md` ; source : CNIL, délibération n° 2021-122, § 13 [S1] ; code du travail, L. 1222-4 [S6].
- 9.2, PC4 (l. 97 à 122), lignes à ajouter au tableau :

| Données | Pour quoi | Base | Gardées |
|---|---|---|---|
| Entrées du journal d'audit : gestes sur les ventes, les paiements, les écritures et les réglages, avec leur auteur | Prouver qui a fait quoi, et quand | Obligation légale et intérêt légitime | 10 ans |
| Entrées du journal d'audit de la gestion des accès (création, rôle, cases, portée, suspension, retrait) | Prouver qui a donné quel accès | Intérêt légitime | 5 ans |
| Connexions de chaque compte (date, appareil, réussie ou non) | Sécurité des connexions ; vous montrer vos connexions | Intérêt légitime | 1 an (Q1.2 a) |
| Rôle, établissement et cases d'autorisation de chaque compte | Ouvrir à chacun ce que la société lui confie | Contrat | Le temps du compte, puis avec les entrées de la gestion des accès |

- 9.2, PC4 : la ligne « Adresse e-mail et mot de passe du propriétaire » devient, sous Q1.1 a : « Le temps du compte ; après son retrait, l'adresse 5 ans, le mot de passe haché effacé aussitôt » (un ancien propriétaire devient administrateur, `comptes-et-equipe.md`, l. 102, et peut ensuite être retiré) ; la ligne « Adresse de contact facultative d'un membre » reste.
- 9.1, mentions légales : rien de la partie 1.

## 10. La page « Comptes et établissements » du site public, en idées numérotées

Des idées seulement, à prendre ou à laisser par l'éditeur ; rien n'est décidé.

1. Une société, plusieurs établissements, chacun à part : ce qu'un établissement fait ne se voit pas d'un autre, sauf pour le propriétaire et qui il en charge.
2. Chaque personne a son identifiant de huit chiffres, son rôle et ses cases : on donne à chacun ce qu'il fait, rien de plus.
3. Un administrateur pour tous les établissements, ou pour quelques-uns seulement.
4. Le propriétaire ne vend que là où il a coché « Je vends moi-même ici ».
5. Créer un établissement, c'est choisir son SIRET dans le répertoire Sirene : l'adresse et le territoire viennent de l'INSEE.
6. Le journal d'audit : chaque geste important, avec son auteur et son heure, que le propriétaire seul lit, et qu'il exporte pour une période.
7. Suspendre, retirer, réintégrer un compte, sans perdre l'historique de ce qu'il a fait.
8. La propriété se transmet à un administrateur, qui l'accepte.
9. Vos documents portent les mentions légales de votre société, liquidation ou location-gérance comprises.

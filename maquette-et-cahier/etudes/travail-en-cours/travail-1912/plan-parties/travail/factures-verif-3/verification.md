# Vérification indépendante de etablissement/factures (après le tour 4 du correcteur)

Vérificateur indépendant : rien n'est corrigé ; seul ce dossier est écrit. Règles lues au commit 84734c3d (W29, 2026-12-24 01:06:21 UTC), toujours le dernier sur `.claude/rules` à la fin de la vérification. Fichiers de travail : `travail/factures-verif-3/`.

## Verdict

Non conforme : un défaut bloquant (B1), dû au changement des règles W29, postérieur au travail du correcteur ; quatre défauts non bloquants (N1 à N4). Les huit contrôles demandés passent par ailleurs.

## 1. Assemblage

`python3 -I outils/assembler.py etablissement/factures`, lancé deux fois (début et fin de la vérification) : code 1, « 1 partie(s) assemblée(s) ; 47 problème(s) ; 1 avis ». La sortie à l'écran s'arrête à 4 000 caractères ; une copie locale de l'assembleur, qui n'écrit que dans ce dossier (`assembler_local.py`, `assemblage-complet.txt`), rend le même début et la liste entière : les 47 problèmes sont tous « nom absent de donnees/noms-partages.tsv », chacun dans `factures.noms.tsv` (48 noms, le 48ᵉ, `factures_chercher_par_nom`, déjà au registre). Avis : « paths du fichier remplacés par ceux du découpage ». Aucun « texte changé » ni « non placée » : W29 ne touche aucune ligne de `factures.regles.json`, et ses seules lignes ajoutées sont en fin de `lois-a-relire.md` et de `production-comptable-du-cabinet.md`, sans décaler les citations de la partie.

Tailles assemblées : factures.md 35 828 ; ecrans 22 905 ; ecrans-2 29 926 ; donnees 35 099 ; donnees-2 35 200 ; donnees-3 33 844 ; donnees-4 28 786. Toutes sous 36 000.

## 2. Rien de perdu (copies `factures-correction-2/avant-origine/`)

- Écrans : 47 à l'origine, 47 maintenant ; lignes « Vu par », « Pages », « Boutons » identiques ; 607 boutons des deux côtés. Seuls ajouts : les lignes « Écart de la maquette » (E12.6, E4.10, E8.3, E9.5, F6.7 reformulée, F7.7, N26.5, N6.13, N6.14, N7.4, N7.5, N7.7).
- Familles de boutons : 59 des deux côtés ; G3, C6, W1, M1, P1, X1 à X4, H1, E2 enrichies (X3 : `note_par` devenu `annulee_par`, conforme à la fiche).
- Colonnes : identiques pour les 13 tables ; `factures` gagne `retenue_creditee`. `factures_retenue_payee_bornee` renommée `factures_retenue_bornee`.
- Visas de détaxe : l'origine passait par un avoir ; maintenant `regularisations_detaxe` au visa et `RembourserLaDetaxe` à part, conforme à `territoires-et-ventes-hors-de-france.md:106` et `paiements-et-avoirs.md:66`.
- Points ouverts : section 9 d'origine (1 à 14) et liste de donnees-3 d'origine (1 à 17), chacun retrouvé (point actuel, écart de la maquette, règle tranchée ou colonne). Le détail « À attribuer » est tenu par `tables-par-partie.tsv:290` (societe/fonctions-et-options).
- Droits (section 5) : `diff` direct de la section d'origine (`avant-origine/factures.md:94` à `:110`) et de la section actuelle (`factures.md:116` à `:132`) : identiques octet pour octet (`s5-diff.txt` vide). Aucune cellule changée.
- Tests (section 7) : la section d'origine (8 464 octets) est déplacée vers `factures.donnees-4.md` et `factures.ecrans-2.md`, « Tests en navigateur ». Ses 121 éléments ont été comparés mot pour mot : 111 sont retrouvés tels quels, et les 10 autres reformulés, chacun relu (`s7-elements.txt`) :
  - les fichiers de tests sont à `factures.donnees-4.md:7` ;
  - les cas des factures répétées et des tables de totaux, à `:14` et `:24` ;
  - les cas du cabinet, à `factures.donnees-3.md:28` ;
  - les tests en navigateur, à `factures.ecrans-2.md:258` à `:262` ;
  - le seuil de 1 000,01 € devient 1 000,00 €, tranché par `hebergement-chantiers-location.md:88`, et 999,99 € reste.
- Lignes « Tests » des fiches et autres éléments : 216 éléments d'origine ; chaque mot de chacun est dans les fichiers actuels.
- Aucun fait perdu.

## 3. Section 9

24 points, chacun commence par « Trou : » ou « Question : » ; aucune liste de points ouverts dans les annexes ; chaque écart de la maquette est sous son écran dans `factures.ecrans-2.md`. Aucune décision réelle cachée parmi les trous. Seul le point 19 n'a ni recommandation ni option appliquée en attendant (CONSIGNES, lignes 89 et 112) : voir N4. Il cite aussi encore « Je vends moi-même ici » (voir B1).

## 4. Tables proposées

16 entrées ; chaque extrait est mot pour mot dans sa ligne de règle ; chaque partie propriétaire existe dans `donnees/parties.json` ; aucun doublon avec `donnees/tables-par-partie.tsv`. Quatre entrées « colonne seule » sur `factures` et `lignes_facture`, voulues. `preparations_modele_repete` et `attestations_assurance(_etablissements)` sont aussi proposées par etablissement/tableau-de-bord, avec les mêmes propriétaires : pas de conflit.

## 5. Noms partagés

Section « Noms partagés » : 54 noms (22 fournis, 32 pris) ; `factures.noms.tsv` : 48 noms, tous dans la section avec la même sorte et le même propriétaire ; les 6 noms de la section absents du tsv (`CompterFacture`, `RegistreAEncaisser`, `CompterPiece`, `RegistreDesTotaux`, `verrouiller_lien_du_cabinet`, `compte_dans_la_place`) sont au registre avec le même propriétaire. Chaque propriétaire existe ; chaque nom fourni est décrit dans la partie ; etablissement/tableau-de-bord prend bien à cette partie `LireLesTotauxDesVentes`, `DernieresVentes`, `FacturesAEncaisser`, `PreuvesEtVisasASuivre` et les tables `totaux_*`. Aucun nom inventé.

## 6. Essai SQL (grappe à moi, `/dev/shm/pg-factures-verif3-55122`, port 55122)

- Passage 1, script du correcteur inchangé (md5 `cdcc34aa7fdee4662ddc1970503d5385`) : psql 0, arrêt de la grappe 0, code de l'essai 0, effacement 0, dossier encore présent : non. Dernière ligne « === Essais : tous passés === ». Sortie normalisée (uuid, durées, coûts, chemins, port) identique à celle du correcteur (0 ligne de différence) : 101 « REFUS ATTENDU », 144 « OK », un seul « ÉCHEC », le contre-essai voulu.
- Passage 2, copie qui imprime chaque plan contrôlé par `essai.plan` et `essai.plan_sans_parcours` : mêmes codes (0, 0, 0, 0, dossier effacé). 18 plans ; dans chacun, l'index dit est lu par un vrai nœud de parcours (`Index Scan`, `Index Only Scan`, `Backward` compris, ou `Bitmap Index Scan`), sans tri : `factures_client_idx` (honoraires de la mission) ; les 7 index de tri du vendeur et la page suivante par curseur ; `factures_tri_ttc_idx` ; `factures_liste_idx` (2) ; `factures_vendeur_idx` (2) ; `factures_brouillons_vendeur_idx` ; `factures_a_encaisser_idx` ; `factures_a_encaisser_vendeur_idx` ; `bordereaux_detaxe_a_viser_idx` avec `visas_detaxe_un_par_bordereau` et `annulations_bordereau_detaxe_une_par_bordereau`. Seuls parcours de table : les petites tables du cabinet (`dossiers_cabinet`, `users`, `equipes_dossier`) du plan des honoraires, que la fiche ne dit pas lues par un index.
- Les plans affichés par `EXPLAIN` montrent aussi `factures_jour_idx`, `factures_recherche_trgm_idx` (Bitmap Index Scan), `factures_brouillons_idx`, `factures_statut_idx`, `factures_nature_idx`, `factures_tri_client_idx`, `factures_numero_unique` et un index de chacune des quatre tables de totaux (30 index vus dans un nœud de parcours). Chaque index que la partie nomme comme essayé ou relevé est dans un de ces plans, sauf deux réserves :
  - `totaux_ventes_jour` : la fiche dit l'unique `(etablissement_id, jour, vendeur_id)` lu pour la période (graphiques, chiffres clés, tuile « Ventes ») ; le plan de l'essai pour cette lecture (passage 1, vers la ligne 1210) lit `totaux_ventes_jour_statistiques_idx (jour)`, l'index de l'éditeur, `etablissement_id` en simple `Filter` : il parcourt la période de tous les établissements (N3) ;
  - `lignes_facture_ordre_unique` : la fiche dit que les lignes d'un document se lisent par lui ; aucun plan relevé ne le montre (le journal gardé du serveur est coupé à ses 4 000 dernières lignes) : non vu (N3).
- Le journal du serveur (635 Mo, dans `/dev/shm`) est effacé avec la grappe ; `/dev/shm` ne garde que les dossiers des autres agents, non touchés.
- Réserve : « tous passés » vaut pour l'ancienne règle du propriétaire (`proprietaire_vend` dans `factures_garde_emission`) ; l'essai est à refaire après B1.

## 7. Fiches (plus de trois tables, colonne par colonne)

- Colonnes des fiches et du SQL essayé : identiques pour les 13 tables (`fiche-sql.txt`).
- cahier/2 et SQL essayé (`cahier2-colonnes.txt`) : `sequences_documents`, `factures`, `lignes_facture`, `preuves_operation`, `annulations_preuve_operation`, `bordereaux_detaxe`, `annulations_bordereau_detaxe`, `visas_detaxe` : chaque colonne retirée, renommée, ajoutée ou dont la nullité change est dans « Écarts avec cahier/2 », avec sa règle.
- `bordereaux_detaxe`, `tickets_bordereau_detaxe`, `annulations_bordereau_detaxe`, `visas_detaxe` : clés composées vers l'établissement et le bordereau ; unicités limitées à l'établissement (numéro, une annulation et un visa par bordereau) ; RLS lecture et ajout, ajout seul ; index de l'« À faire » ; ligne « Modèle » ; conformes à `territoires-et-ventes-hors-de-france.md:101` à `:107` (trois jours calendaires, TTC figé, numéro unique, avertissement à 100 €, délai du visa, régularisation au visa).
- `lignes_facture` : clés composées, unique `(etablissement_id, facture_id, ordre)`, RLS avec suppression d'un brouillon seulement, ligne « Modèle » avec `$fillable` sans aucun montant ; conforme.
- Contrôles de la nuit de cahier/2 : chacun est repris, ou son changement est dans les écarts (requête datée de l'auteur, « Ventes et encaissements » non reprise, « Clé de sa portée » et « Visa d'un bordereau annulé » repris). Requête datée : cahier/2 `affectations` a l'unicité `affectations_un_etablissement_par_membre (user_id) WHERE role IS NOT NULL` ; un membre n'a donc qu'une affectation avec un rôle, et la requête ne signale pas à tort.
- Aucune décision changée en silence par le correcteur.

## 8. Relecture précédente (F01 à F18)

Toutes corrigées ou rangées, relues sur les fichiers actuels : F01 (annexes acceptées par l'assembleur), F02 (fonctions `SECURITY DEFINER` après `verrouiller_lien_du_cabinet`), F03 (`facture_remplacee_id`, compte à societe/fonctions-et-options), F04 (`CompterFacture`, aucun déclencheur de compte), F05 (`factures_chercher_par_nom`), F06 (`lettre_mission_id`, `factures_acompte_d_un_devis_ou_d_une_lettre`), F07 (« Facturer » au cabinet, mais voir B1 pour « Je facture moi-même ici »), F08 (section 9 seule), F09 (`totaux_a_encaisser`, `totaux_pieces_jour` dans « Tables écrites »), F10 (tableaux des tables de totaux), F11 (écart N6.14), F12 (`factures_brouillons_idx` et sa variante du vendeur), F13 (jeton de E1 : référence de dépôt), F14 (écart F6.7), F15 (prix de l'abonnement non recopiés), F16 (tableau geste × rôle complété), F17 (`getRouteKeyName`, `$hidden`), F18 (index des tris du vendeur, vus à l'étape 6).

## Défauts

### B1 · bloquant · règles W29 (84734c3d) non suivies

Cause : changement des règles après le tour 4 du correcteur, non sa faute.

Ce que veulent les règles (`comptes-et-equipe.md:32` à `:35`, `:54`, `:92`, `:103` ; `cabinets.md:24`, `:25` ; `tableau-de-bord.md:13` ; `paiements-et-avoirs.md:31`) :
- le propriétaire vend d'office dans chaque établissement de sa société, et facture d'office dans l'établissement d'un cabinet ;
- « Je vends moi-même ici » et « Je facture moi-même ici » n'existent plus ;
- la base refuse toute vente qui n'est pas d'un compte autorisé à vendre là à ce moment, « comme au nom d'un ancien propriétaire à qui la vente n'est pas cochée » ;
- chaque vente (ticket ou facture), encaissement ou ouverture de caisse du compte du propriétaire relit d'abord qu'il est encore le propriétaire, sous un verrou partagé de la ligne de la société posé par une fonction de la base faite pour cela (« Tables de la base », « Verrous ») ; la transmission de la propriété verrouille cette ligne en premier ; chaque paire a son test du groupe `concurrence`.

La partie suit encore l'ancienne règle :
- `factures.md:12`, `:33`, `:123`, `:124`, `:125`, `:127`, `:131`, `:170` ;
- `factures.ecrans.md:7` ;
- `factures.donnees.md:18`, `:110`, `:132` ;
- `factures.donnees-2.md:69` ;
- `factures.donnees-3.md:55` ;
- `factures.donnees-4.md:9`, `:25`, `:27`, `:53`, `:65` ;
- `factures.donnees-4.md:60` (« Requêtes de la nuit sur l'auteur ») justifie l'abandon de « Ventes et encaissements » par `:32`, `:107` et par « `factures_garde_emission` pour la vente du propriétaire ».

Deux manques s'y ajoutent :
- l'étape 2 de l'émission (`factures.md:33`) ne relit pas, sous le verrou partagé de la ligne de la société, que le propriétaire l'est encore, et aucun test de concurrence ne croise une vente du propriétaire avec la transmission de la propriété ;
- l'essai ne lit aucune autorisation de vente : ni `garde_auteur_de_l_etablissement` (propriétaire, membre affecté, administrateur de la portée, membre du cabinet affecté) ni `factures_garde_emission` (`role_societe`, `proprietaire_vend`, territoire). Un ancien propriétaire devenu administrateur de la portée, sans les autorisations de vente (`:107`), passerait donc aujourd'hui l'émission en base, ce que `:92` interdit.

Correction attendue :
- retirer « Je vends moi-même ici », « Je facture moi-même ici », « avec la case vente » et `etablissements.proprietaire_vend` à chaque endroit ci-dessus : le propriétaire vend d'office, et dans un cabinet facture d'office ;
- récrire l'écart `factures.donnees-4.md:60` sur la règle nouvelle ;
- `factures_garde_emission` ne lit plus `proprietaire_vend` ;
- faire refuser par la base la vente d'un compte à qui la vente n'est pas cochée, dont l'ancien propriétaire, et l'essayer ;
- prendre la fonction de la base du verrou partagé de la ligne de la société (propriétaire à nommer, au registre des noms partagés), l'appeler avant toute autre écriture d'une vente du propriétaire, et ajouter les tests de concurrence (vente et transmission en même temps ; ancien propriétaire refusé) ;
- pour l'encaissement (`EnregistrerPaiementAction`, `RembourserLaDetaxe`, à etablissement/paiements), signaler le même verrou à cette partie, sans l'écrire ici ;
- relire les citations changées par W29 : `cabinets.md:25` ; `comptes-et-equipe.md:32` à `:35`, `:54` ; `tableau-de-bord.md:13` ; `emails-audit-fichiers.md:38` (la case n'y est plus nommée ; la citation du journal d'audit reste juste) ; `paiements-et-avoirs.md:31`, cité par l'écart E12.6 (reste juste) ;
- refaire l'essai SQL.

### N1 · non bloquant · `factures.corrections-4.md:84`

Il dit que la section 9, point 21, porte déjà « le propriétaire vend par défaut ». Le point 21 ne parle que du lien de paiement Stripe. Les « effets prévus » qu'il annonce oublient en plus le verrou partagé de la société et le refus de l'ancien propriétaire. Correction attendue : corriger cette ligne en traitant B1.

### N2 · non bloquant · à rapprocher avec cabinet/honoraires-a-facturer

`production-comptable-du-cabinet.md:29` (W29, ligne de cabinet/honoraires-a-facturer) veut que chaque facture d'honoraires cite la date de la version de la lettre de mission qu'elle suit. Or `factures_lettre_sur_un_acompte` n'admet `lettre_mission_id` que sur un acompte. Correction attendue : quand cette partie s'écrira, elle propose où se fige cette date (mention figée, ou colonne proposée à `factures`), sans que cette partie-ci ne change seule.

### N3 · non bloquant · deux lectures d'index non prouvées par l'essai

`totaux_ventes_jour` : la fiche (`factures.donnees-2.md`, « Index ») sert la lecture d'une période d'un établissement par l'unique `totaux_ventes_jour_cle_unique (etablissement_id, jour, vendeur_id)`. Le plan de l'essai pour cette lecture (sortie du passage 1, vers la ligne 1210) prend `totaux_ventes_jour_statistiques_idx (jour)`, `etablissement_id` en simple `Filter`. Il parcourt donc la période de tous les établissements, avec quatre couples établissement-vendeur seulement.

`lignes_facture_ordre_unique` : la fiche dit que les lignes d'un document se lisent par lui, mais aucun plan ne le montre.

Correction attendue :
- essayer la lecture d'une période avec beaucoup d'établissements, sous `essai.plan` ou `essai.plan_sans_parcours`, sur l'unique de la fiche ;
- au besoin, nommer l'index de la lecture d'une période ;
- relever le plan de la lecture des lignes d'un document.

### N4 · non bloquant · section 9, point 19, sans recommandation

`factures.md:170` ne donne ni recommandation ni option appliquée en attendant, alors que CONSIGNES (lignes 89 et 112) les veut pour chaque point ouvert. La fiche de `lignes_facture` emploie pourtant déjà `soins_therapeutiques` comme « proposé ». Correction attendue : écrire « Proposition : `soins_therapeutiques`, appliquée en attendant » ; retirer la phrase sur `proprietaire_vend` (B1).

## Fichiers de cette vérification

`assemblage.txt`, `assemblage-2.txt`, `assemblage-complet.txt`, `structure-ecrans.txt`, `colonnes.txt`, `segments-*.txt`, `tests-origine.txt`, `citations-w29.txt`, `case-vente-occurrences.txt`, `fiche-sql.txt`, `cahier2-colonnes.txt`, `s5-origine.txt`, `s5-actuel.txt`, `s5-diff.txt` (vide), `s7-origine.txt`, `s7-actuel.txt`, `s7-elements.txt`, `essai/sortie-passage-1.txt`, `essai/sortie-passage-2.txt`, `essai/plans-verifies.txt`, `essai/diff-passage-1.txt` (vide), scripts dans `scripts/` et `essai/`.

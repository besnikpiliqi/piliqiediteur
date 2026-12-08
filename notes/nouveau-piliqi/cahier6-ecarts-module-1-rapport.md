# Rapport : écarts de cahier/6 corrigés (module 1)

Copie de travail : `/tmp/claude-0/s/776445562285/scratchpad/cahier6/copie` (worktree, branche `travail-cahier6-module-1`, tête `3ff8c981`). Rien n'est commité ni poussé, et aucun autre worktree n'a été touché.

## En bref

- Tests Node : 2461 à la tête, 2700 après (+239), tous verts (`node --test 'tests/base/*.test.js'`).
- `python3 -B maquette/demo/build.py` et `--publique` passent ; ils incluent `verifier.py`, C1 à C15, sans échec.
- `bash maquette/run-all.sh` finit par « TOUT EST VERT ».
- Aucun `maquette/outils/__pycache__/` ne reste.
- La page est reconstruite (`piliqi-demo.html`, `piliqi-demo-publique.html`) mais **pas republiée** : la republication au même lien est laissée au coordinateur.
- Fichiers partagés avec l'autre agent :
  - aucun `app-*.js` et aucun test en navigateur n'a changé ;
  - `demo/messages-fr.json` n'a pas changé ;
  - `demo/fictif/m01.js` a **une ligne** de plus : `societe_id: societeId[etablissement.soc],` dans la période d'activité de chaque établissement. `periodes_activite` porte maintenant `societe_id` (décision 3).
- Fichiers changés : `cahier/2`, `cahier/6`, `PLAN-BASE-DANS-LE-NAVIGATEUR.md`, `en-cours/MODULE-1.md` (section « Écarts corrigés » sous « ### Fin du module »), le moteur et les déclencheurs (`moteur.js`, `declencheurs.js`, `declencheurs/p01.js`, `p02.js`, `sql.js`, `gestes/m01.js`, `serveur.js`, `schema.js` régénéré), `generer_schema.py`, `introspection.js`, `verifier.py`, les cas et les tests de `tests/base/`, et `tests/base/cles-de-la-societe.test.js` (nouveau).

## 1. Les 17 règles nouvelles (décision 1)

Chacune a :
- sa phrase dans `cahier/2` ;
- ses cas refusés et permis dans `tests/base/cas/<table>.js`, avec les limites de part et d'autre ;
- sa ligne de `cahier/6`, avec son test de PILIQI ;
- une preuve par mutation : la règle neutralisée (prédicat `TRUE` pour un contrôle, `return` en tête de `verifier` pour un déclencheur), puis `regles.test.js` relancé.

| Règle | Nature (lue dans cahier/6) | Message | Mutation |
| --- | --- | --- | --- |
| `etablissements_nom_non_vide` | contrôle · précontrôle | `refus.etablissements.nom_obligatoire` | tuée (3 échecs) |
| `etablissements_code_forme` | contrôle · précontrôle | `refus.etablissements.code_invalide` | tuée (6) |
| `etablissements_siret_forme` | contrôle · précontrôle | `refus.etablissements.siret_invalide` | tuée (3) |
| `etablissements_code_postal_forme` | contrôle · précontrôle | `refus.etablissements.code_postal_invalide` | tuée (4) |
| `etablissements_code_commune_forme` | contrôle · précontrôle | `refus.etablissements.commune_invalide` | tuée (4) |
| `etablissements_ville_non_vide` | contrôle · précontrôle | `refus.etablissements.ville_obligatoire` | tuée (2) |
| `etablissements_mentions_non_vides` | contrôle · précontrôle | `refus.etablissements.mention_obligatoire` | tuée (4) |
| `users_nom_non_vide` | contrôle · précontrôle | `refus.comptes.nom_obligatoire` | tuée (3) |
| `etablissements_siret_du_siren` | déclencheur · précontrôle | `refus.etablissements.siret_hors_du_siren` | tuée (3) |
| `etablissements_delais_relance_forme` | déclencheur · précontrôle | `refus.etablissements.delais_de_relance` | tuée (10) |
| `etablissements_ferme_en_lecture_seule` | déclencheur · précontrôle | `refus.etablissements.ferme` | tuée (7) |
| `etablissements_cede_ne_se_rouvre_pas` | déclencheur · précontrôle | `refus.etablissements.ne_se_rouvre_pas` | tuée (3) |
| `etablissements_adresse_du_repertoire` | déclencheur · précontrôle | `refus.etablissements.adresse_du_repertoire` | tuée (7) |
| `users_administrateur_avec_une_portee` (différé) | déclencheur · précontrôle | `refus.administrateurs.portee_vide` | tuée (4) |
| `affectations_dans_un_etablissement_ouvert` | déclencheur · précontrôle | `refus.comptes.etablissement_ferme` | tuée (6) |
| `affectations_portee_de_l_administrateur` (différé) | déclencheur · précontrôle | `refus.administrateurs.portee_vide` | tuée (3) |
| `autorisations_societe_parametres_avec_tous` | déclencheur · précontrôle | `refus.administrateurs.parametres_avec_tous` | tuée (2) |

Les 17 sont « précontrôle » : chaque geste refuse avant l'écriture, avec son message ; aucune n'est « métier », aucun geste ne les atteint. Les décisions sont suivies :
- « métier » quand un geste atteint la règle, « précontrôle » sinon ;
- `refus.societe.pas_active` est reporté au module 2 ;
- `adresse_invalide` est tenue par `varchar(255)`, dans la section « Tenues par le type de leur colonne ».

Trois autres mutations, toutes tuées :
- R18 : le délai de paiement sans plafond (`>= 0` au lieu de `BETWEEN 0 AND 60`) ;
- R19 : `journal_audit_auteur_de_la_societe_ou_de_son_cabinet` neutralisé (déclencheur · référence lue, `refus.base.structure`) ;
- R20 : les déclencheurs différés lancés tout de suite. Elle fait échouer les 3 tests du différé dans `declencheurs.test.js` et 9 cas de `regles.test.js`.

**Moteur.** Les déclencheurs différés (`differe: true`) sont nouveaux.
- Chacun est inscrit une fois par écriture.
- Ils passent à la fin de la transaction, avant la validation, sur l'état final.
- Un refus annule toute la transaction.
- `charger` les fait passer avec les déclencheurs, et pas sans eux.

**`sql.js`.**
- `\S` est permis hors des crochets.
- `\S` est refusé entre crochets, comme PostgreSQL le refuse.

## 2. Classement des 27 refus sans règle de la base (décision 2)

`cahier/6` a deux sections nouvelles :
- « Contrôles hors de la base » : 29 lignes, les 27 plus `refus.base.quota` et `refus.societe.pas_active`, de colonnes « Clé | Ce qui le tient | Test de la maquette | Test de PILIQI » ;
- « Tenues par le type de leur colonne » : 1 ligne, `refus.etablissements.adresse_invalide`.

C6 (`verifier.py`, `classement_des_cles`) vérifie que chaque clé `refus.*` et `page.*` du catalogue est classée **exactement une fois** :
- soit dans la colonne Message d'une ou de plusieurs règles ;
- soit sur une seule ligne de ces deux sections.

C11 lit ces sections, les exige, et refuse une ligne illisible.

Le plan (1.16, 1.19) l'écrit.

## 3. Les 4 clés simples vers `users`, et l'ajout du coordinateur (A, B, C)

**Les 4 clés deviennent composées.** Ce sont `periodes_activite.ouverte_par`, `periodes_activite.fermee_par`, `actions_traitees.user_id` et `actions_traitees_de_la_societe.user_id`.
- `periodes_activite` et `actions_traitees` portent `societe_id`, et leurs clés vers `etablissements` deviennent aussi (societe_id, etablissement_id).
- Chacune a :
  - ses cas ;
  - son test de `cles-de-la-societe.test.js` ;
  - sa ligne de `cahier/6` ;
  - son contrôle SQL dans `app:verifier-isolation` (`cahier/2`, partie « verifier-isolation »).

**A. Contrôle général dans `generer_schema.py`.**
- Toute clé d'une table d'un établissement, d'une société, d'un cabinet ou d'un lien vers une table d'une société doit porter la société de la ligne. Une paire de ses colonnes va de `societe_id`, `cabinet_id` ou `client_societe_id` vers la colonne de la société de la cible.
- Une clé vers une table d'un établissement doit porter `etablissement_id`.
- Seules deux clés passent :
  - l'ancre : `etablissement_id → etablissements (id)` dans une table d'un établissement sans `societe_id` ;
  - la clé simple vers `users (id)` que `cahier/2` déclare par « ; clé simple : <raison> ; gardée par `<déclencheur>` ». Le déclencheur doit être un déclencheur nommé de la table, jamais d'une famille.
- Tests dans `isolation.test.js` :
  - les 14 exceptions de SCHEMA, exactement ;
  - 12 mutations de `cahier/2`, chacune arrête la génération ;
  - le texte tel quel passe ;
  - **nouveau** : le contrôle de nuit SQL de `cahier/2` excepte exactement ces 14 clés (mutations : un nom retiré, un nom ajouté ; les deux tuées).
- Mutations du générateur, toutes tuées :
  - A1 : refus final neutralisé ;
  - A2 : déclencheur non vérifié ;
  - A3 : famille acceptée ;
  - A4 : clé de société vers un établissement sans `etablissement_id` acceptée ;
  - A5 : ancre acceptée même avec `societe_id` ;
  - A6 : déclaration « sans objet » acceptée ;
  - A7 : exception acceptée sur une autre clé ;
  - A8 : déclencheur facultatif.

**B. `tests/base/cles-de-la-societe.test.js`** (31 tests), généré depuis `SCHEMA` et `tables-en-service.json`.
- Les 21 clés en service avec une portée sont éprouvées : une ligne valide pointe vers la ligne d'une autre société, et le refus vient de cette clé. Pour une clé simple déclarée, il vient de son déclencheur, et la clé seule laisse passer.
- La portée « établissement » (autre établissement, puis autre société) est éprouvée sur une clé ajoutée en mémoire. Elle est prête pour les 78 clés des modules à venir.
- Le test échoue, sous son nom, si une clé ne peut pas être éprouvée. Pour une table visée sans ligne d'ailleurs, il crée la ligne par sa fabrique.
- Mutations, toutes détectées :
  - une clé de `users` rendue simple ;
  - une clé de `etablissements` rendue simple ;
  - une clé d'établissement sans `etablissement_id` ;
  - une clé d'établissement portée par `societe_id` seul ;
  - une clé déclarée dont le refus vient d'une autre règle ;
  - une table sans fabrique.

**C. `cahier/6`.**
- Chaque clé éprouvée a, sur sa ligne :
  - son test B : `cles-de-la-societe.test.js` · « <table>.<clé> : la ligne d'une autre société est refusée par la base » ;
  - son test de PILIQI : `tests/Feature/Tenancy/ClesDeLaSocieteTest` · `test_<clé>`.
- C11 exige ces citations.
- « Ce que la maquette ne prouve pas » a une ligne nouvelle sur PILIQI :
  - `tests/Feature/Tenancy/SchemaDesClesTest` · `test_aucune_cle_simple_entre_tables_d_une_societe_hors_des_exceptions_declarees` lit le schéma réel de PostgreSQL ;
  - `ClesDeLaSocieteTest` a un test par clé ;
  - `app:verifier-isolation` (`VerifierIsolationTest` · `test_compte_d_une_autre_societe_dans_une_cle_simple_declaree_trouve`) tourne chaque nuit.
- Le plan (1.19) le dit aussi.

**Clés des tables des modules suivants, corrigées dans `cahier/2`.** Toutes étaient simples et sûres à corriger : aucune n'est laissée pour plus tard. La génération passe, donc aucune clé simple non déclarée ne reste dans tout `cahier/2`. Les déclencheurs nouveaux sont nommés et écrits dans `cahier/2` ; le module qui met leur table en service les code, et C4 l'exige.

| Module | Tables (clés devenues composées, ou déclencheur nouveau d'une clé simple déclarée) |
| --- | --- |
| 2 | `codes_confirmation` (demande_par), `ecarts_sirene` (verifie_par), `pieces_verification` (deposee_par), `verifications_societe` (auteur_id), `postes_reconnus` (etablissement_id, reconnu_par, retire_par) |
| 4 | `consultations_vies` (etablissement_id, consultee_par), `fournisseurs` (cree_par, modifie_par) |
| 5 | `avoirs_fournisseur`, `factures_achat`, `inventaires_ouverture`, `mouvements_stock`, `pieces_fournisseur`, `taux_avoirs_fournisseur`, `taux_factures_achat` (etablissement_id et le compte auteur) |
| 6 | `avoirs`, `clotures_caisse`, `clotures_caisse_personnelles`, `enregistrements_fiscaux`, `factures`, `paiements`, `paniers_caisse`, `recus_paiement` (etablissement_id et le compte) |
| 7 | `bordereaux_detaxe`, `envois_documents`, `liens_des_devis`, `preuves_operation`, `visas_detaxe` (etablissement_id et le compte) |
| 10 | `credits_de_tva` (saisi_par, verifie_par), `pieces_de_charge` (ajoutee_par), `types_de_charge_de_la_societe` (cree_par), `charges` (deposee_par ; déclencheur `charges_comptes_de_la_societe_ou_de_son_cabinet` pour validee_par_compte et renvoyee_par), `remboursements_credit_tva` (clé simple déclarée, déclencheur `remboursements_credit_tva_compte_de_la_societe_ou_de_son_cabinet`) |
| 11 | `telechargements_documents` (déclencheur `telechargements_documents_demandeur_de_la_societe_ou_de_son_cabinet`) |
| 12 | `livres_police` (ouvert_par, clos_par), `mentions_rachat`, `pieces_rachat`, `presentations_livre` (etablissement_id et le compte), `rachats` (inscrit_par) |
| 13 | `equipes_dossier` (confie_par), `liens_cabinet` (déclencheur `liens_cabinet_comptes_des_deux_societes`) |
| 15 | `fils_messages`, `messages`, `questions_dossier` (déclencheurs du cabinet ou du client lié) |
| 16, 17 | `lettres_mission`, `signatures_electroniques` (déclencheurs du signataire) |

`declarations_fiscales.accord_par` était déjà gardée ; elle est maintenant déclarée.

Le plan (1.3) remplace le suffixe ad hoc de `remboursements_credit_tva`, et le module 10 du plan est mis en accord.

## 4. Reclassements (décision 4)

- `users_expert_comptable_de_sa_declaration` devient précontrôle (`refus.comptes.role_fixe`).
- `affectations_un_etablissement_par_membre` devient « préparée par le geste ».
- `affectations_coherentes_avec_le_role` devient précontrôle, avec 4 clés dans sa cellule Message.
- Le délai de paiement va de 0 à 60 jours.
- Les 3 règles de `traces_audit` sont « hors du module » : aucun geste du module 1 n'y écrit.
- `sirets_etablissements_siret_reserve` est noté pour le module 2, dans « Écarts à corriger · Reportés au module 2 ».
- Autres classements :
  - `users_role_coherent_avec_les_droits` devient précontrôle (3 clés) ;
  - `autorisations_affectations_sans_responsable` devient précontrôle (3 clés) ;
  - `journal_audit_auteur_de_la_societe_ou_de_son_cabinet` est « référence lue ».
  - `deja_ferme` reste hors de la base, avec la note sur `ferme_en_lecture_seule`.

`cahier/6` compte 158 lignes : partie 1, 124 ; partie 2, 25 ; partie 6, 4 ; partie 12, 5. Par nature :

| Nature | Lignes |
| --- | --- |
| métier | 3 |
| précontrôle | 31 |
| désignation | 22 |
| référence lue | 30 |
| valeur du code | 15 |
| préparée par le geste | 6 |
| figée | 3 |
| jamais supprimée | 20 |
| hors du module | 25 |
| référentiel | 3 |

## 5. Les 14 réactions sans test du geste (décision 5)

`gestes.test.js` a 14 scénarios nouveaux :
- rôle dans un établissement fermé (3) ;
- nomination annulée dans un établissement fermé, et nomination écrite au nom de l'administrateur qui nomme (2) ;
- portée de l'administrateur vidée, vendeur devenu administrateur sans établissement, paramètres de la société cochés à un administrateur d'une sélection (3) ;
- « écrit : … » : établissement créé, fermeture, réouverture, compte créé, administrateur créé, accès redonné (6). Chacun vérifie la société et l'auteur écrits.

S'y ajoutent 3 tests de saisie forgée : un motif de fermeture, une case et une autorisation de société hors du référentiel. Chacun rend `refus.base.structure`, n'écrit rien et met le détail à la console.

Mutations, toutes tuées :
1. contrôle « fermé » retiré de vendeur→observateur ;
2. de `annuler_nomination` ;
3. de membre→administrateur ;
4. contrôle du motif retiré de `fermer` ;
5. case inconnue acceptée ;
6. case de société inconnue acceptée ;
7. `portee_vide` retiré ;
8. `parametres_avec_tous` retiré ;
9. à 12. `cree_par`, `fermee_par`, `acces_redonne_par` et `ouverte_par` mis à nul.

## 6. C11 : chaque test cité existe (décision 6)

C11 relit statiquement chaque citation « `fichier.test.js` · « nom » » de `cahier/6`. Aucun générateur n'est dans le dépôt.
- Il accepte les titres écrits en toutes lettres.
- Il recompose les noms :
  - des cas de `regles.test.js` ;
  - des clés de `cles-de-la-societe.test.js` ;
  - de `SCENARIOS` de `gestes.test.js`.
- Il signale un gabarit recomposé absent de son fichier.
- Il signale la ligne d'une clé éprouvée sans son test.

**Faille trouvée et corrigée dans `verifier.py`.** Les gabarits « scénario : ${nom} » et « ${type} : ${attendu} » de `gestes.test.js` valaient motif, et acceptaient donc **n'importe quel** nom cité de ce fichier.
- Le test au nom inventé l'a révélé.
- Correctif : le gabarit des scénarios ne vaut plus motif, puisque ses noms sont recomposés. Un gabarit qui n'écrit aucune lettre hors de ses `${…}` ne vaut plus motif non plus (`_gabarit_qui_nomme`).
- Les 231 + 21 citations de `gestes.test.js` passent toujours.

`verifier.test.js` a :
- un nom inventé dans `regles.test.js`, un scénario inventé, un fichier inconnu ;
- le titre d'une clé cité avec l'autre portée (2 échecs attendus) ;
- une ligne de clé sans son test B, une ligne hors de la base illisible ;
- un test nouveau : les deux gabarits recomposés retirés d'une copie de `tests/base` (2 échecs).

Mutations de C6 et C11, 13, toutes tuées :
- classement retiré ;
- citation non vérifiée ;
- fichier inconnu accepté ;
- ligne de clé sans son test B acceptée ;
- gabarit des scénarios redevenu motif ;
- gabarit sans lettre redevenu motif ;
- gabarit absent non signalé ;
- deux lignes hors de la base acceptées ;
- clé hors de la base inconnue acceptée ;
- seule la première clé d'un précontrôle vérifiée ;
- ligne hors de la base illisible acceptée ;
- clé classée deux fois acceptée ;
- clé non classée acceptée.

Limite qui reste : dans un titre composé par un gabarit, le `${…}` accepte tout texte non vide. Une citation fausse dans ce seul morceau passe, par exemple `résiliée` au lieu de `resiliee` ; deux citations ainsi fausses ont été corrigées à la main. Les familles encore permissives, avec le nombre de citations de `cahier/6` qui en dépendent :
- les scénarios composés de `gestes.test.js` : « paramètres : ${champ} du répertoire Sirene, par ${session} » (15) et « société ${statut} : … » (4) ;
- `isolation.test.js`, « gestes hors de la portée : ${type} » (9) ;
- `referentiels.test.js`, « ${table} : les lignes de cahier/2, dans le même ordre » (2) ;
- `gestes.test.js`, « matrice : ${geste} » (2).

Recomposer ces noms depuis leurs données, comme pour les scénarios écrits, fermerait la limite ; je ne l'ai pas fait.

## 7. Plan, point 1.9 (décision 7), et le reste du plan

- **1.9** : « Rien après la validation » est remplacé par les 6 vrais noms de la section de `serveur.test.js` qui tient la règle. Le 7e test de la section (« les outils de l'action… ») ne la tient pas ; il n'est pas cité.
- **1.3** : la règle générale des clés et le suffixe « clé simple » (A).
- **1.4** : les déclencheurs différés. L'ancienne phrase « Toutes les règles sont immédiates » était contredite. Ordre d'écriture, étape 8.
- **1.5** : `differe`.
- **1.16** : C6 et C11.
- **1.17** : `cles-de-la-societe.test.js`, et `isolation.test.js`.
- **1.19** : Message à plusieurs clés, sections hors de la base, ligne du contrôle général des clés.
- **Module 1** : bloc « Écarts de `cahier/6` corrigés », 23 déclencheurs nommés, `cahier/6` à 158 lignes.
- **Module 10** : `remboursements_credit_tva`.
- **Modules 10, 11, 13, 15, 16 et 17** : leurs listes « Déclencheurs nommés à écrire » nomment les 9 déclencheurs nouveaux des clés simples déclarées, chacun « nommé dans `cahier/2` au module 1, codé ici » (et la garde de `declarations_fiscales.accord_par`, au module 17).
- Non changé : le tableau de comptes 6.1, qui donne les comptes d'avant le nettoyage.

## 8. Tests existants changés, et pourquoi

Aucun test n'a été affaibli. Chaque changement suit une règle nouvelle, ou un attendu plus strict.

**`verifier.test.js`**
- C6, cas `metier_autre_message` et `raison_autre_message` : ils attendent maintenant **2** échecs au lieu de 1. Le second est le classement nouveau : la clé retirée de la colonne Message n'est plus classée, ou `refus.comptes.pas_actif` est classé deux fois. Chaque échec est vérifié par son motif.
- Faux `cahier/6` de C11 : il reçoit les deux titres de section nouveaux, sans lesquels il aurait deux échecs de plus que ce que le test compte.

**`controles.test.js`**
- Le compte passe de 22 à 24.
- Le test « un compte d'une autre société dans la clé simple de actions_traitees_de_la_societe : la base l'accepte, son contrôle le trouve » est remplacé par deux tests : la base refuse elle-même ; le contrôle le trouve quand la ligne est écrite hors de la base. La clé est devenue composée.

**`moteur.test.js`** : la clé qui refuse le vidage de `users` s'appelle maintenant `actions_traitees_de_la_societe_societe_id_user_id_foreign`. Le refus et le motif sont les mêmes.

**`serveur.test.js` et `jetons.test.js`** : les gestes d'essai écrivent `nom` au lieu de `ville`. `ville` ne change plus sans changer de SIRET, à cause de `etablissements_adresse_du_repertoire`. Les attendus sont les mêmes.

**`declencheurs.test.js`** : l'en-tête et l'import sont complétés, sans aucun test retiré.

**Cas de `regles.test.js`**
- `cas/users.js` :
  - `valide` devient un membre, car un administrateur seul est refusé à la fin de la transaction ;
  - « un administrateur sans droits encore » et « un membre sans affectation qui devient administrateur » sont remplacés par leur forme avec affectation dans la même transaction ;
  - le compte de la clé primaire est chargé en membre.
- `cas/etablissements.js` :
  - « le même code en minuscules » est refusé désormais par `etablissements_code_forme` ; il est remplacé ;
  - « le même SIRET dans une autre société » est refusé par `etablissements_siret_du_siren` ; il est remplacé par une société reprise au même SIREN ;
  - `delai_..._au_moins_0` devient `de_0_a_60`.
- `cas/identifiants.js`, `cas/affectations.js` et `cas/autorisations_societe.js` : l'administrateur créé avant le cas reçoit son affectation dans la même transaction. Le cas permis « pour un administrateur sans affectation » devient « pour un administrateur encore sans affectation, affecté plus loin dans la même transaction » : seul, il est maintenant refusé par le déclencheur différé.
- `cas/users.js` encore : « un administrateur sans affectation ni autorisation qui devient propriétaire, la place libre » garde son geste ; son titre précise « (l'ancien propriétaire devient administrateur affecté) ».
- `cas/journal_audit.js` : le cas permis « un auteur d'un cabinet » est refusé par le déclencheur, car aucun lien n'existe dans le monde du module 1. La branche du cabinet lié est éprouvée dans `declencheurs.test.js`.
- `cas/periodes_activite.js`, `cas/actions_traitees*.js` et `contexte.js` : `societe_id` est dans la ligne, et les clés sont renommées.

**Chaque titre retiré de `regles.test.js` et son successeur** (vérifié par `comm` entre la tête et la copie : aucun titre retiré sans successeur) :

| Retiré | Successeur |
| --- | --- |
| `actions_traitees_etablissement_id_foreign` permet « un établissement qui existe », refuse « … qui n'existe pas » | `actions_traitees_societe_id_etablissement_id_foreign` permet « un établissement de la société », refuse « un établissement qui n'existe pas » ; en plus : permet « un autre établissement de la société », refuse « l'établissement d'une autre société », « une société qui n'existe pas » |
| `actions_traitees_user_id_foreign` permet « un compte qui existe », refuse « … qui n'existe pas » | `actions_traitees_societe_id_user_id_foreign` permet « un compte de la société », refuse « un compte qui n'existe pas » ; en plus : refuse « le compte d'une autre société », « un membre d'un cabinet » ; permet « le compte d'une autre société dans son établissement » |
| `actions_traitees_de_la_societe_user_id_foreign` (mêmes deux cas) | `actions_traitees_de_la_societe_societe_id_user_id_foreign` : mêmes deux cas, plus « le compte d'une autre société » (à l'insertion et posé ensuite), « un membre d'un cabinet », « le compte d'une autre société dans sa société » |
| `periodes_activite_etablissement_id_foreign` (existe / n'existe pas) | `periodes_activite_societe_id_etablissement_id_foreign` : « un établissement de la société », « un établissement qui n'existe pas », plus « l'établissement d'une autre société », « la société changée après coup », « une société qui n'existe pas », « un établissement d'une autre société, avec sa société et son compte » |
| `periodes_activite_ouverte_par_foreign` : « ouverte par le propriétaire », « ouverte sans compte (une ouverture automatique) », « ouverte par un compte qui n'existe pas » | `periodes_activite_societe_id_ouverte_par_foreign` : les trois mêmes (la limite NULL, MATCH SIMPLE, est gardée), plus « ouverte par le propriétaire d'une autre société », « ouverte par un membre d'un cabinet » |
| `periodes_activite_fermee_par_foreign` : « fermée par le propriétaire », « fermée par un compte qui n'existe pas » | `periodes_activite_societe_id_fermee_par_foreign` : les deux mêmes, plus « fermée par le propriétaire d'une autre société » |
| `etablissements_delai_paiement_jours_au_moins_0` : permet « un délai de 0 jour », refuse « un délai de -1 jour » | `etablissements_delai_paiement_jours_de_0_a_60` : les deux mêmes, plus permet « un délai de 60 jours », « le délai par défaut (30 jours) », refuse « un délai de 61 jours » et « … posé ensuite » |
| `etablissements_siret_par_societe` permet « le même SIRET dans une autre société » (refusé maintenant par `siret_du_siren`) | permet « le même SIRET dans une nouvelle société du même SIREN, l'ancienne révoquée (la réservation est dans sirets_etablissements) » |
| `etablissements_societe_id_code_unique` permet « le même code en minuscules » (refusé maintenant par `code_forme`) | permet « le code qu'un autre établissement de la société vient de quitter » |
| `journal_audit_auteur_id_foreign` permet « un auteur d'un cabinet (un membre du cabinet qui suit la société) » (refusé maintenant par le déclencheur, aucun lien au module 1) | permet « un auteur d'une autre société, chargé sans déclencheurs (la clé reste simple : …) » ; la branche du cabinet lié est éprouvée dans `declencheurs.test.js` |
| `users_role_coherent_avec_les_droits` permet « un administrateur sans droits encore » | permet « un administrateur affecté à tous les établissements, sans autorisation de société » |
| `users_role_coherent_avec_les_droits` permet « un membre sans affectation qui devient administrateur » | permet « … qui devient administrateur avec son affectation » |
| `users_role_coherent_avec_les_droits` permet « un administrateur sans affectation ni autorisation qui devient propriétaire, la place libre » | même cas, titre complété « (l'ancien propriétaire devient administrateur affecté) » |
| `autorisations_societe_administrateur_seul` permet « pour un administrateur sans affectation » | permet « pour un administrateur encore sans affectation, affecté plus loin dans la même transaction » |

**`gestes.test.js`** : uniquement des ajouts. Un espace retiré par erreur dans « statut : soi-même » a été remis.

## 9. Questions à trancher (avec ma recommandation)

1. **Déclencheurs différés dans PILIQI.** Ils sont écrits `CONSTRAINT TRIGGER … DEFERRABLE INITIALLY DEFERRED`. Le plan 1.4 disait « aucune contrainte différée ».
   - Recommandation : garder. Sans eux, un administrateur ne peut pas recevoir ses affectations dans la transaction qui le crée.
2. **Équipe d'un établissement fermé.** `affectations_dans_un_etablissement_ouvert` ne garde que les affectations **avec rôle**. La portée d'un administrateur (sans rôle) peut donc encore changer dans un établissement fermé.
   - Recommandation : laisser ainsi. La portée d'un administrateur n'est pas l'équipe de l'établissement.
3. **Vendeur devenu administrateur dans un établissement fermé.** C'est maintenant refusé (`refus.comptes.etablissement_ferme`), parce que son affectation de membre ne peut plus partir.
   - Recommandation : garder le refus, puisque l'équipe d'un établissement fermé ne change plus. L'éditeur peut préférer l'autoriser.
4. **`fermer` sur un établissement suspendu** donne `refus.etablissements.deja_ferme`, ce qui est inexact.
   - Recommandation : au module 2, quand la suspension arrive, un message propre (« L'établissement est suspendu »).
5. **SIREN modifiable.** `etablissements_siret_du_siren` ne vérifie qu'à l'écriture d'un établissement. Aucune règle ne fige `societes.siren`.
   - Recommandation : un déclencheur `societes_siren_fige` au module 2.
6. **`etablissements.ville` nulle.** La colonne reste nullable ; le contrôle permet NULL.
   - Recommandation : NOT NULL si toute adresse du répertoire Sirene a une ville ; sinon, garder.
7. **`\S` et l'espace insécable.** En JavaScript, `\S` traite U+00A0 comme un espace. Dans PostgreSQL, cela dépend de la locale.
   - Recommandation : un test de PILIQI avec un nom fait seulement d'espaces insécables, et une base en locale UTF-8 fixée (`outillage.md`).
8. **`attestations_signee_figee`** (cahier/2, partie cabinet) nomme une colonne `signee` qui n'existe pas : seules `signee_le`, `signee_par` et `signee_par_nom` existent. La famille `figee` échouera quand la table sera mise en service.
   - Recommandation : la renommer (`attestations_signee_le_figee`), ou en faire un déclencheur nommé, au module qui met `attestations` en service. Cet écart existait avant ce travail.
9. **Modification d'une ligne de `autorisations_societe`.** Aucun geste ne modifie une ligne ; les gestes insèrent et suppriment. Le moment « modification » de `autorisations_societe_parametres_avec_tous` n'est donc éprouvé que par ses cas de `regles.test.js`, pas par un geste.
   - Recommandation : le garder, en défense, comme dans PostgreSQL ; `cahier/6` ne le dit pas encore dans la réaction de la règle, une phrase à ajouter si le coordinateur le veut.
10. **Liste des 14 clés simples en dur dans le SQL de nuit.** Elle est maintenant tenue par un test (section 3, A).
    - Recommandation : PILIQI lit la même liste depuis un seul endroit (`config/`) pour `SchemaDesClesTest` et `app:verifier-isolation`.

Points 5 et 6 sont des règles de la société (`societe-et-etablissements.md`), et le point 7 relève d'`outillage.md`. Je n'ai rien écrit dans `.claude/rules/`, qui n'est pas modifiable ici.

## 10. Fichiers de travail (hors dépôt)

Dossier `/tmp/claude-0/s/776445562285/scratchpad/cahier6/` :
- `outils/mutation.py` et `outils/mutations_regles.py`, les preuves par mutation ;
- `suite.txt`, la dernière course Node ;
- `run-all.txt`, la dernière course de `run-all.sh` ;
- `cles_hors_service.txt`, les clés corrigées par partie.

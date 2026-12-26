# Vérification indépendante de societe/charges, après la passe 4 du correcteur

Fichiers vérifiés : `sortie/societe/charges.md`, `charges.ecrans.md`, `charges.ecrans-2.md`, `charges.donnees.md` à `charges.donnees-4.md`, `charges.noms.tsv`, `charges.tables-proposees.json`, rapport `charges.corrections-4.md`. La comparaison s'est faite avec `travail/charges-correction-2/avant-origine/` seulement.

Résultat : un défaut bloquant (B1, déjà dans `avant-origine/`), deux défauts non bloquants (N1, N2) et quatre observations. Rien n'a été changé hors de ce dossier.

## 1. Assembleur

`python3 -I outils/assembler.py societe/charges` a été lancé, et sa sortie lue à l'écran (`assembleur.txt`) :
- Code 1 : « 1 partie(s) assemblée(s) ; 14 problème(s) ; 0 avis ».
- Les 14 problèmes sont tous « nom absent de donnees/noms-partages.tsv ». Ce sont exactement les 14 noms de `charges.noms.tsv` (`noms-absents.txt`, `noms-tsv.txt`).

Tailles assemblées, toutes sous 36 000 :

| Fichier | Caractères |
|---|---|
| principal | 35 957 |
| `ecrans` | 23 155 |
| `ecrans-2` | 24 288 |
| `donnees` | 34 158 |
| `donnees-2` | 33 632 |
| `donnees-3` | 33 326 |
| `donnees-4` | 30 981 |

Conforme.

## 2. Rien de perdu

**Jetons (`jetons.py`).** De `avant-origine/` à aujourd'hui, 11 jetons ont disparu, tous expliqués :
- les deux anciennes listes `$fillable` (B2) ;
- `commun/ecritures-comptables`, devenu `societe/ecritures` ;
- `outillage.md:53`, devenu `:60` ;
- les anciens noms de l'essai ;
- « régler les types habituels », devenu `ReglerLesTypesHabituelsAction` ;
- une phrase reformulée ;
- `abonnements-formules.md:32`, écrit `:32`.

Depuis le tour 3, aucun jeton n'a disparu.

**Clauses (`clauses.py`).** Les 128 clauses de `avant-origine/` qu'on ne retrouve pas mot pour mot ont toutes été relues. Chacune a sa place. Ce sont des restructurations déjà vues par la vérification 2, ou des faits déplacés :
- « Taxe de la pièce » ;
- `place_documents` ;
- « Comptent… / Ne comptent jamais » (`ecrans.md:24`) ;
- le refus faute de place, sans ligne de `fichiers_en_controle_societe` et avec la seule ligne d'audit (`ecrans.md`, `donnees-3.md`) ;
- `effacer_envois_de_charges_echus` et `a_effacer` (`donnees-2.md`, `-3`, `-4`) ;
- « La TVA du mois » seulement avec « TVA en temps réel » (`donnees-3.md:11`) ;
- « ligne de tête » ;
- `vehicules_personnels_compte_idx (…, remplace_le, id)` ;
- « dernier publié » ;
- `*_fn_lecture` ;
- le verrou du lien ;
- « Refuser la facture » ;
- la somme de `total_ht` ;
- les fiches non archivées.

**Écrans et gestes (`ecrans.py`, `ecrans.sortie.txt`).** Il y a 41 écrans et 43 gestes avant comme après, sans manque. Les comptes de boutons ne changent pas, sauf N10.9, où « Remplacer » s'ajoute hors du relevé (E12). Les mots disparus viennent de trois changements :
- reformulation des écarts : pour O11, L3 et F14.9, « n'est pas suivi » devient « Écart de la maquette… image à refaire accepter » ;
- renumérotation des points ouverts (A2, L5, H1) ;
- `commun/ecritures-comptables` devenu `societe/ecritures` (E2, E4).

**Tests et droits (`tests.py`, `tests.sortie.txt`).** Sur 118 éléments de tests, 2 sont absents mot pour mot. Ils sont reformulés dans `ecrans-2.md:62-63` (« dans les deux ordres », « Tests du serveur »). Il y a 9 lignes de droits avant comme après.

**Petite perte de détail.** Le trou 12 de `charges.md` a perdu « (option a) » et « avant le code ». Le détail reste dans `donnees-3.md:147` et dans le geste H1 (`ecrans.md:92`).

Rien n'a été perdu par les passes de correction. B1 était déjà absent de `avant-origine/`.

## 3. Section 9

La section compte 21 points : 9 « Question : » et 12 « Trou : », chaque ligne bien commencée. La question 9 est nouvelle : société d'un cabinet, notes de frais et trajets seulement, option a appliquée. Son détail est dans `donnees-3.md`, avec les options a et b.

Les écarts de la maquette sont à côté de leur bouton ou de leur écran :
- O11 (`ecrans.md:66`) ;
- L3 (`ecrans.md:73`) ;
- E10.1 et F14.9 (`ecrans-2.md`).

Aucune décision n'est cachée parmi les écarts. Conforme.

## 4. Tables proposées

`charges.tables-proposees.json` n'a pas changé à cette passe (`tables_proposees.py`) :
- chacune des 8 entrées a une ligne de règle réelle et un extrait mot pour mot ;
- les parties propriétaires existent ;
- il n'y a aucun doublon avec `donnees/tables-par-partie.tsv`.

Conforme.

## 5. Noms

La section « ### Noms partagés » compte 17 lignes (3 fournis, 14 pris). `charges.noms.tsv` en compte 14 (3 fournis, 11 demandés). Les 3 noms en plus sont déjà au registre, avec le bon propriétaire :
- `verrouiller_lien_du_cabinet` et `lien_actif_du_cabinet_pour_les_charges` : `societe/cabinet-comptable` ;
- `compte_dans_la_place` : `societe/abonnement`.

Les propriétaires existent. Les lots sont justes : `TvaDeLaPeriode` en L35, `GardeDesFonctions` en L90. Aucun nom n'est inventé. Conforme.

## 6. Essai SQL

**Ce qui a été relancé.** Le script `travail/charges-correction-2/essai-charges-2.sql` (md5 837c9b8449e81c8aed9ee1653039e940), puis les compléments 1 à 4 du vérificateur. Conditions :
- grappe jetable `/dev/shm/charges-verif-3-pg`, port 55121, utilisateur postgres ;
- binaires `/usr/lib/postgresql/18/bin` ;
- lanceur `lancer-essai.sh`.

**Codes de sortie du dernier lancement :** `initdb=0 demarrage=0 psql=0 complement-2=0 complement-3=0 complement-4=0 complement=0 arret=0 efface=0`. Le dossier est effacé (« dossier /dev/shm/charges-verif-3-pg absent »). Aucun autre dossier de `/dev/shm` n'a été touché.

**Résultat de l'essai :**
- 115 « NOTICE: OK », 0 ERROR, 0 ÉCHEC ;
- 0 ligne au contrôle de l'isolation ;
- sortie normalisée identique à `essai-charges-2.sortie.txt`, hors les 3 lignes de codes que le correcteur ajoute à la fin (diff refait après ce dernier lancement).

**Index lus par EXPLAIN.** La fiche annonce « X1 à X14 » (`donnees.md:3`), et tous sont montrés :

| Essai | Index lu |
|---|---|
| X1 | `charges_du_mois_idx` |
| X2, X3 | `charges_etablissement_mois_idx` |
| X4, X5 | `charges_a_valider_idx` |
| X6 | `charges_deposant_idx` |
| X7 | `charges_fournisseur_numero_idx` |
| X8 | `charges_fournisseur_mois_ttc_idx` |
| X9 | `charges_fournisseur_cle_idx`, sur `societe_id` seul (LIKE), comme la fiche le dit |
| X10 | `charges_fournisseur_cle_idx`, en entier |
| X11 | `pieces_de_charge_charge_ordre_idx` |
| X12 | `trajets_cumul_idx` |
| X13 | `trajets_compte_idx` |
| X14 | `vehicules_personnels_compte_idx` |

Le vérificateur a ajouté des essais :

| Essai | Index lu |
|---|---|
| W2 | `fichiers_en_controle_societe_attente_idx` |
| W3 | `pieces_de_charge_place_idx` |
| X15 | `charges_renvoyees_idx` (filtre « Renvoyées ») |
| X16 | `charges_origine_idx` (« Corrigée », avoirs) |
| X17 | `pieces_de_charge_empreinte_idx` (même fichier) |
| X18 | `lignes_de_charge_cadeaux_idx` (cumul des cadeaux) |

Les fiches nomment 50 index ; 33 n'ont pas d'EXPLAIN, et la fiche ne dit pas qu'ils en ont un (O1). Ce sont :
- les index des clés vers les comptes, les liens, le fournisseur, le type, le véhicule et la pièce remplacée ;
- les index du contrôle de nuit (`fichiers_en_controle_societe_envoye_le_idx`, `fichiers_en_controle_societe_place_idx`) ;
- `lignes_de_charge_immobilisations_idx` et `lignes_de_charge_mixtes_idx`, lus par d'autres parties.

**Compléments du vérificateur (fichiers `complement*.sortie.txt`) :**
- Les déclencheurs et la contrainte nouveaux sont définis comme la fiche le dit.
- Les fonctions de garde sont exécutables seulement par `piliqi_migrations`, avec `search_path` fixé.
- Les deux gardes du cabinet refusent même `piliqi_migrations`.
- Une entreprise est permise. La correction, dans un cabinet, d'une note qui porte un type de la société ou l'origine plateforme est refusée.
- 8 tables ont la RLS forcée, et aucune clé étrangère n'est autre que RESTRICT.
- Les colonnes sont conformes aux fiches.

**Catalogue comparé dans les deux sens (`catalogue.py`, `catalogue.sortie.txt`) :**
- Dans la base mais pas dans les fiches : seulement les contraintes NOT NULL automatiques de PostgreSQL 18, et les déclencheurs `vehicules_personnels_garde`, `kilometres_hors_piliqi_garde`, `trajets_garde` (O2).
- Dans les fiches mais pas dans la base : seulement les anciens noms du `cahier/2` cités dans les écarts, et des fonctions qui existent dans l'essai ou au registre.

**Essais W1, W5 à W7 :** voir N1.

## 7. Fiches de tables

Quatre tables ont été vérifiées colonne par colonne : `charges`, `types_de_charge_de_la_societe`, `pieces_de_charge` et `fichiers_en_controle_societe`. Elles ont été comparées aux lignes de règles (`charges-et-tva.md:10-93`, `catalogue.md:102`, `cabinets.md:74`, `:99-102`, `abonnements-formules.md:27-32`) et au `cahier/2`. Chacune a :
- des clés composées ;
- des unicités limitées à la société (par exemple `types_de_charge_de_la_societe_nom_unique (societe_id, nom_cle)`, sans casse ni accents) ;
- la RLS ENABLE et FORCE, avec ses politiques ;
- les index de ses écrans ;
- sa ligne « Modèle » avec `BelongsToSociete` et `$fillable`.

Les noms et colonnes du `cahier/2` de ces tables figurent dans les fiches ou dans leurs lignes « Écarts ». Écarts annoncés :
- les types ouverts au comptable qui valide (`charges-et-tva.md:31`, contre S154), annoncés au geste O11 (`ecrans.md:66`) ; la fiche des types cite le `cahier/2` « à refaire » et décrit ses déclencheurs ajoutés ;
- `meme_fichier_unique` ;
- `ordre_borne` ;
- `jamais_supprimees` ;
- `auteur_permis` remplacé.

La question 9 (option a) est appliquée et essayée (KC1 à KC8, FC1 à FC3). Le message relayé de l'éditeur sur le cabinet gratuit porte sur le prix : il ne tranche pas la question 9.

Une décision du `cahier/2` a été abandonnée en silence : c'est B1. Il y a aussi deux défauts non bloquants, N1 et N2.

## 8. Relecture précédente

| Point | Sujet | État |
|---|---|---|
| CH-R01 | annexes numérotées | corrigé |
| CH-R02 | colonnes des gestes | corrigé, anciennes colonnes seulement dans D8 et les écarts |
| CH-R03 | contexte du cabinet et de l'expert | corrigé |
| CH-R04 | verrou du lien | corrigé, `donnees-4.md` ; politiques renvoyées à `cabinet/dossiers` et `cabinet/membres-et-equipes` |
| CH-R05 | tables des indemnités | corrigé, trois fiches |
| CH-R06 | place des documents | corrigé, `ecrans.md:24` |
| CH-R07 | société d'un cabinet | corrigé, `abonnements-formules.md:31`, question 9, essais KC |
| CH-R08 | documents de fournisseur | corrigé, `EnvoyerDesFichiersEnControleAction` |
| CH-R09 | citations des lectures | corrigé |
| CH-R10 | phrase après la marque | corrigé |
| CH-R11 | noms de formules | corrigé |
| CH-R12 | points ouverts périmés | corrigé |
| CH-R13 | renvoi aux points D | corrigé |
| V2-0 | bloquant, société d'un cabinet | corrigé, deux déclencheurs, essais KC1 à KC8, V4 à V6 |
| V2-1 | — | corrigé |
| V2-2 | — | corrigé |
| V2-3 | — | corrigé |
| V2-4 | `TvaDeLaPeriode` | corrigé, L35 |
| V2-5 | `trajets_lecture` | corrigé, point D6 |
| V2-6 | — | corrigé en partie : voir N1 |

## Défauts

### B1 (bloquant, déjà dans `avant-origine/`). L'avoir d'un fournisseur n'est pas limité à ce qui reste de la charge

Ce que disent les sources :
- La règle `charges-et-tva.md:47` dit que l'avoir d'un fournisseur « ne rend jamais plus que ce qui reste de la charge ».
- Le `cahier/2` (`charges.md:101`) le met dans la base : « dans les deux cas `charges_montants_positifs` reste, et la base refuse un avoir qui rendrait plus que ce qui reste de la charge ».

Ce que fait la partie :
- Elle a fait le choix que le `cahier/2` laissait ouvert : une nature `avoir` dans `charges`.
- Mais aucun fichier ne porte la limite : ni fiche, ni contrainte, ni déclencheur, ni geste O9 ou E1, ni essai, ni test (`ecrans-2.md:68` ne teste que la TVA cumulée, la note « nette de taxe » et le mois de la note).
- Rien n'est annoncé en écart. Un refus voulu par la règle et par le `cahier/2` a disparu sans être dit.

Correction attendue :
1. Ajouter le refus dans la base. Un déclencheur de cohérence, à la validation d'un avoir, sous le verrou de la charge, compare la somme des avoirs validés (moins leurs extournes) au reste de la charge, en HT, en TVA et en TTC.
2. Écrire l'essai :
   - un avoir égal au reste est permis ;
   - un centime de plus est refusé ;
   - deux avoirs validés en même temps sont un cas du groupe `concurrence`.
3. Écrire les tests et le contrôle de nuit.
4. Dire aussi, au geste et dans les tests, l'avoir « au mois en cours quand celui-ci est déjà déclaré » (`charges-et-tva.md:47`). Il n'est écrit nulle part. Seul « Corriger » (E6) le porte.

### N1 (non bloquant). Le compte de l'expert-comptable déclaré écrit sans sa déclaration

Ce que montrent les essais :
- W1 : un document de fournisseur envoyé par le compte de l'expert (`ajoute_par_id` = 5) sans `ajoute_lien_id` est accepté. Pourtant la fiche de `fichiers_en_controle_societe` (`donnees-2.md`, colonne des auteurs et ligne « Écarts ») dit que `fichiers_en_controle_societe_fournisseur_sans_comptable` refuse l'expert.
- W5 et W6 : même résultat pour une pièce de charge et pour un type de la société. Le compte y est permis tant que sa déclaration est en cours.
- W7 : une fois la déclaration terminée (`liens_cabinet.etat = 'termine'`), avec le lien, la pièce et le type sont refusés (W7a, W7c). Sans le lien, les deux sont acceptés (W7b, W7d).

Cause : `charges_garde_lien_actif` renvoie vrai quand le lien est vide (`p_lien IS NULL OR …`, ligne 351 de l'essai). La phrase « elle double, dans la base, le verrou du lien » ne tient donc pas pour l'expert. Le `cahier/2` refusait l'expert « sans déclaration en cours » par son compte (`fichiers_en_controle_societe_auteur_permis`). `garde_vehicules_personnels` le fait déjà, par `comptes_expert_comptable`.

Pourquoi non bloquant : aucune règle n'exige ce refus dans la base. `cabinets.md:74` ne vise que la création de la déclaration ; `catalogue.md:102` ne parle pas de la base.

Correction attendue :
1. Dans la base, refuser un auteur `X_par_id` qui figure dans `comptes_expert_comptable` de la société et n'a pas de `X_lien_id`. Faire de même pour un document de fournisseur, quel que soit le lien. Cela vaut pour les gardes d'ajout de `fichiers_en_controle_societe`, `pieces_de_charge`, `charges` et `types_de_charge_de_la_societe`.
2. Ajouter les essais, les tests et la requête de nuit.
3. À défaut, corriger la phrase de la fiche : seul le lien posé est contrôlé, et l'action fait le reste.

### N2 (non bloquant). 33 index sans EXPLAIN

Ils sont justifiés, mais aucun EXPLAIN ne les montre (voir la section 6). L'action attendue est de les montrer au lot du code, ou de dire dans la fiche lesquels ne servent qu'aux clés ou à la nuit.

## Observations

- O1. Voir N2 : la fiche ne prétend pas montrer ces index.
- O2. Pour les trois tables des indemnités, la fiche nomme la fonction (`garde_trajets`…), alors que la base a le déclencheur `trajets_garde`. Ailleurs, la fiche nomme le déclencheur.
- O3. Les règles communes (`donnees.md`) disent que chaque fonction de déclencheur laisse passer `piliqi_migrations`. Ce n'est pas le cas des deux gardes du cabinet, ni d'autres (`garde_charges_coherente`, `garde_trajets`…). La fiche le dit pour les deux nouvelles ; la phrase commune est à nuancer.
- O4. Le principal n'a que 43 caractères de marge. `GenererLesEcritures` (`societe/ecritures`) et `GenererEcriture` (`cabinet/ecritures`) sont des noms voisins au registre, hors de cette partie.

## Fichiers de ce dossier

- `verification.md` ;
- `assembleur.txt`, `noms-tsv.txt`, `noms-absents.txt` ;
- `lancer-essai.sh`, `codes.txt`, `essai.md5`, `essai.sortie.txt`, `initdb.log` ;
- `complement.sql`, `complement-2.sql`, `complement-3.sql`, `complement-4.sql` et leurs sorties ;
- `sortie-correcteur.norm`, `sortie-verif.norm` ;
- `jetons.py`, `clauses.py`, `tables_proposees.py`, `ecrans.py`, `tests.py`, `catalogue.py` et leurs sorties.

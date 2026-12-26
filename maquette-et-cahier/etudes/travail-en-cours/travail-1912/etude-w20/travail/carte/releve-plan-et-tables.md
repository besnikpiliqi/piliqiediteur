# Passage à la carte : relevé « plan et tables »

Ce que la carte change dans la base et dans le plan de construction, partie par partie. Lecture seule partout ailleurs : rien n'a été modifié dans le dépôt ni dans la maquette.

Lettres des identifiants : D décision appliquée, F fonction, T table, L lot, P partie, E écart ou texte à corriger, Q question, X écarté.

« (Claude) » veut dire : (décision de Claude, option recommandée). Les noms de tables, de colonnes et de codes proposés ici sont tous des choix de Claude.

Reprise de données : aucune. Aucun code de PILIQI et aucun abonné n'existent, on écrit directement les tables de la carte.

## 1. Décisions appliquées

- **D-01** La carte v8 remplace les quatre formules (« oui » de l'éditeur).
- **D-02** Forfait : 13 € HT par mois pour la société, avec 1 établissement, 1 compte et 20 factures par mois ; les devis, les acomptes et les chantiers y sont.
- **D-03** Neuf fonctions à prix fixe : TVA en temps réel 8 €, Charges 8 €, Chiffres clés 5 €, Trésorerie 5 €, Stock et fidélité 5 €, Devis en ligne 8 €, Comptabilité 15 €, Votre comptable 15 €, Paiement par lien 20 €.
- **D-04** Forfait et fonctions : jamais plus de 79 € HT par mois. Établissements, comptes, factures en plus et caisses s'ajoutent au-dessus.
- **D-05** « Charges » s'ajoute d'elle-même avec « TVA en temps réel » ou « Comptabilité », à son prix ; elle ne se décoche pas tant que l'une est prise ; elle part ensuite, sauf si elle avait été cochée avant. Aucune autre fonction n'en ajoute une.
- **D-06** Options : établissement en plus 20 €, compte en plus 5 €, factures en plus par 10 à 0,20 € chacune, au-delà du nombre choisi 0,30 €.
- **D-07** Caisse au comptoir : hors forfait et hors fonctions, 20 € HT par mois et par établissement dont la caisse est ouverte, hors plafond, une caisse par établissement, jamais pour un cabinet. Chacun y vend comme aujourd'hui.
- **D-08** Jusqu'à 500 factures par mois au tarif ; au-delà de 500, sur devis.
- **D-09** Les avoirs et les factures d'acompte ne comptent pas (note datée de la page).
- **D-10** Fonction ajoutée : tout de suite. Fonction retirée : au mois suivant (à l'année : à la fin de l'année payée, comme toute baisse).
- **D-11** Chaque mois, ou à l'année avec 15 % de moins sur tout ; rien n'est remboursé.
- **D-12** « Comptabilité » est grisée, avec sa raison, pour une entreprise individuelle au régime micro, sauf si un régime réel est enregistré.
- **D-13** Sans « Votre comptable », aucun lien avec un cabinet ni expert-comptable déclaré.
- **D-14** L'abonnement d'un cabinet est à part, sur une page dédiée (étude W28, pas encore de résultat).

## 2. Fonctions : parties et lots gardés

Ce qu'aucune ligne de la page ne range reste dans le forfait.

| Id | Fonction (code proposé) | Parties | Lots | Demande aussi |
| --- | --- | --- | --- | --- |
| **F-01** | TVA en temps réel (`tva_temps_reel`) | societe/tva, societe/declaration-ca3, societe/credit-de-tva-et-prorata | L35, L60 | Charges (ajoutée d'office). Dépôt de la CA3 par le cabinet : aussi Votre comptable |
| **F-02** | Charges (`charges`) | societe/charges, « Importer en charge » des factures reçues | L34, L100, L40 | Validation par le comptable : aussi Votre comptable |
| **F-03** | Chiffres clés (`chiffres_cles`) | societe/tableau-de-bord, etablissement/tableau-de-bord (graphiques, marge, meilleurs produits) | L29, L36 | rien ; « À faire » reste dans le forfait |
| **F-04** | Trésorerie (`tresorerie`) | societe/tresorerie | L36, L103 | TVA estimée : aussi TVA en temps réel |
| **F-05** | Stock et fidélité (`stock_fidelite`) | etablissement/commandes-aux-fournisseurs (« Proposer depuis le stock bas »), etablissement/caisse et factures (remise de fidélité) | L93, L96 | rien ; la commande, le stock et les déclinaisons restent dans le forfait |
| **F-06** | Devis en ligne (`devis_en_ligne`) | etablissement/devis, etablissement/lien-du-devis, etablissement/contrats-de-location | L25, L27, L33, L97 | rien ; le devis lui-même reste dans le forfait |
| **F-07** | Comptabilité (`comptabilite`) | societe/tenue-de-l-exercice, ecritures (saisie), grand-livre-et-balance, lettrage, banque (rapprochement), immobilisations, cloture-de-l-exercice, fichier-des-ecritures (FEC légal), controles, comptabilite | L102, L103, L104 | Charges (ajoutée d'office). Écritures et révision par le cabinet : aussi Votre comptable |
| **F-08** | Votre comptable (`comptable`) | societe/cabinet-comptable, vue-d-ensemble, bonjour, comptabilite (« Mon cabinet »), commun/cabinets-et-liens | L48, L49, L50, L52, L56, L70 | rien |
| **F-09** | Paiement par lien (`paiement_par_lien`) | etablissement/paiement-en-ligne, lien-de-paiement, societe/integrations | L82, L27 | versements à affecter : la page « Banque » |
| **F-10** | Caisse au comptoir (option datée, pas une fonction) | etablissement/caisse, les-caisses, reglages-de-la-caisse, societe/etablissements | L24 et lots de la section 4 | société « Entreprise » seulement |

Restent dans le forfait, à vérifier à l'écriture des règles : écritures faites d'elles-mêmes et leur export au format du FEC (L37), livres du micro-entrepreneur (L105), caisse sécurisée, registre et clôtures (L20, L21, L26), facture électronique et e-reporting (L38 à L41), et les points de la question Q-10.

## 3. Tables

### 3.1 Tables à remplacer

- **T-01 `formules_abonnement`** (niveau Site, partie 16, L90). Ses colonnes `code`, `nom`, `type_de_societe`, `prix_mensuel_ht`, `limites`, `fonctionnalites` supposent des formules. La table ne se crée pas : remplacée par T-03 et T-04. Ses gardes (`figee`, `sans_suppression`, `sans_chevauchement`, annonce de trois mois d'un prix changé) passent à T-03. Fichier `cahier/2`, `0-index.md`, `0-controle-verifier-isolation.md` (lignes « formules GLOBALE ») et `partie-16-referentiels-du-site.md` à refaire.
- **T-02 `formules_societe`** (nommée par le relevé des lots, L90 ; aucun fichier dans `cahier/2`). Ses colonnes prévues (formule, paiement, factures choisies, options) sont remplacées par T-05, T-06 et T-07. Une seule table ne suffit plus : la société prend plusieurs fonctions, chacune à ses dates.

### 3.2 Tables à créer

Toutes : `id bigint GENERATED ALWAYS AS IDENTITY`, `uuid` par `uuidv7()` unique, `created_at` et `updated_at` en `timestamptz`, montants en centimes `bigint`, listes fermées en `text` avec contrainte nommée, clés étrangères `ON DELETE RESTRICT` et indexées, noms d'au plus 63 octets, champs remplissables listés, requêtes dans `app:verifier-isolation`, tests de chaque contrainte, déclencheur et politique.

Toute table Société ou Établissement (T-05 à T-11) : sécurité au niveau des lignes activée et forcée, une politique nommée par geste permis (lecture, ajout, modification, suppression) ; rôle des migrations : tout ; rôle de PILIQI : lecture, ajout et la seule modification dite à la table, jamais de suppression ; rôle de la vérification de l'isolation : lecture. Modèle avec le trait de son niveau.

- **T-03 `tarifs_abonnement`** (niveau Site ; référentiel de l'éditeur, sans donnée d'une société).
  - Colonnes : `forfait_ht_centimes` (1300), `etablissements_compris` (1), `comptes_compris` (1), `factures_comprises` (20), `plafond_ht_centimes` (7900), `prix_etablissement_ht_centimes` (2000), `prix_compte_ht_centimes` (500), `pas_de_factures` (10), `prix_facture_en_plus_ht_centimes` (20), `factures_en_plus_max` (480), `prix_facture_au_dela_ht_centimes` (30), `prix_caisse_ht_centimes` (2000), `remise_annuelle_centiemes` (1500), `annonce_le`, `valable_du`, `valable_au`.
  - Unicités : (uuid), (valable_du). Contraintes : prix et nombres positifs, `valable_au >= valable_du`.
  - Déclencheurs : `tarifs_abonnement_figee` (seul `valable_au` se pose une fois), `_sans_suppression_delete`, `_sans_suppression_truncate`, `_sans_chevauchement` (avec l'annonce de trois mois).
  - Droits : PILIQI lit seulement ; écrit par migration de données ou commande de l'éditeur, comme les autres référentiels. Pas de RLS. Modèle `TarifAbonnement`, sans trait.
- **T-04 `tarifs_fonctions`** (niveau Site).
  - Colonnes : `tarif_id`, `fonction` (liste fermée des neuf codes), `prix_ht_centimes`.
  - Unicités : (tarif_id, fonction). Clé : `tarif_id` → `tarifs_abonnement (id)`. Contrainte : `tarifs_fonctions_fonction_connue`, prix positif.
  - Figée et sans suppression ; droits comme T-03. La dépendance « TVA ou Comptabilité demande Charges » s'écrit une fois dans l'enum `FonctionDeFormule` et se garde en base par T-06.
- **T-05 `reglages_abonnement`** (niveau Société, `BelongsToSociete`) : deux suites datées, une par réglage, le paiement et le nombre de factures en plus n'ayant pas les mêmes dates d'effet.
  - Colonnes : `societe_id`, `sorte` (`paiement` ou `factures_en_plus`), `paiement` (`mensuel` ou `annuel`), `factures_en_plus` (30 à 480, multiple de 10, ou 0), `de` et `a` (instants `timestamptz` ; `a` nul tant qu'en cours), `annulee_le`, `decide_par`, `decide_par_nom`. Contrainte : la colonne de la `sorte` est remplie, l'autre est nulle.
  - Unicités : (uuid), (societe_id, id), (societe_id, sorte) où `a IS NULL AND annulee_le IS NULL`. Clés : `societe_id` → `societes (id)` ; (societe_id, decide_par) → `users (societe_id, id)`.
  - Index : (societe_id, sorte, de), (societe_id, decide_par). Déclencheurs : sans chevauchement par société et par sorte, les lignes annulées ignorées ; tout figé sauf `a` et `annulee_le` ; sans suppression.
  - Des instants permettent deux hausses le même jour ; la facture prend le plus haut nombre du mois.
  - Avant la validation de la société, les choix se changent librement : `de` reste nul, la ligne se modifie ou se marque annulée, et la validation pose `de` (Claude). Même règle pour T-06.
  - PILIQI : lecture, ajout, modification de `de` (à la validation), `a` et `annulee_le`.
- **T-06 `fonctions_societe`** (niveau Société, `BelongsToSociete`) : les fonctions prises, datées.
  - Colonnes : `societe_id`, `fonction` (mêmes neuf codes), `origine` (`choisie` ou `ajoutee_d_office`), `du`, `au` (dernier jour ; nul tant que prise), `retrait_demande_le`, `retrait_demande_par`, `retrait_demande_par_nom`, `prise_par`, `prise_par_nom`, `annulee_le` (choix retiré avant la validation). Jours au calendrier du siège ; `du` nul jusqu'à la validation.
  - `origine` sert à D-05 : « Charges » ajoutée d'office repart avec la dernière fonction qui la demande, « Charges » choisie reste.
  - Unicités : (uuid), (societe_id, id), (societe_id, fonction) où `au IS NULL AND annulee_le IS NULL`. Clés : société ; (societe_id, prise_par) et (societe_id, retrait_demande_par) → `users (societe_id, id)`.
  - Index : (societe_id, fonction, du) ; index des deux clés vers `users`.
  - Déclencheurs : `fonctions_societe_sans_chevauchement` (par société et fonction, les lignes annulées ignorées ; déclencheur nommé, `btree_gist` n'étant prévu nulle part) ; `fonctions_societe_charges_requises`, contrainte différée en fin de transaction (aucun jour avec `tva_temps_reel` ou `comptabilite` sans `charges`) ; tout figé sauf `au`, `annulee_le`, les trois colonnes de retrait et, à la validation, `du` ; sans suppression. La table n'est donc pas en ajout seul : un retrait à venir et son annulation changent `au`.
  - La garde du régime micro (D-12) se vérifie dans l'action (E-12).
  - RLS de sa société. Lecture nécessaire aussi depuis un établissement (menus et garde) et par la tâche de facturation : lectures à écrire dans `isolation-et-lectures.md` et `abonnements.md`. Le cabinet lié doit aussi savoir quelles fonctions son client a (section 2, F-01, F-02, F-07, F-08) : sous la sécurité au niveau des lignes, une requête dans le contexte du cabinet ne voit rien sans une lecture permise par le lien actif, limitée aux fonctions en vigueur du client, à nommer dans `isolation-cabinets.md` (Claude).
  - Tests : chaque fonction prise et retirée ; dépendance ; chevauchement ; une autre société introuvable ; concurrence (retrait et geste de la fonction, deux prises).
- **T-07 `tarifs_propres`** (niveau Société, `BelongsToSociete`) : la formule propre à une société, sur devis. Elle ne peut pas vivre dans T-03 : une table Site n'a pas de société.
  - Colonnes : `societe_id`, `tarif_id` (tarif dont elle part), `prix_mensuel_ht_centimes` et `factures_par_mois` du devis, prix au-delà et prix des options du devis, `devis_accepte_le`, `du`, `au`, `retrait_annonce_le`, `geste_uuid` (geste à deux).
  - Unicités : (uuid), (societe_id, id), (societe_id) où `au IS NULL`. Clés : société ; `tarif_id`. Pas de clé vers `gestes_a_deux` : un geste s'efface à son terme, et une clé bloquerait cet effacement ; seul son uuid est gardé.
  - Écrite seulement par les deux opérateurs ; figée sauf `au` et `retrait_annonce_le` ; jamais lue pour une autre société ni par la page publique (test). Contenu exact : Q-12.
- **T-08 `annees_payees`** (niveau Société) : ce que l'année a payé. Le besoin existait déjà (L83), la fiche `abonnements` ne le porte pas.
  - Unicité (societe_id, id) visée par la facture de l'année. Colonnes : `societe_id`, `abonnement_id`, `du`, `au`, `tarif_id`, `factures_de_l_annee`, `comptes_en_plus_payes`, `etablissements_en_plus_payes`, `caisses_payees`.
  - Unicités : (uuid), (societe_id, id), (abonnement_id, du). Clés : (societe_id, abonnement_id) → `abonnements (societe_id, id)` ; `tarif_id`. Sans chevauchement. Les plus hauts nombres ne font que monter (déclencheur). Les fonctions payées se lisent dans T-06, dont `au` ne peut pas tomber avant la fin de l'année payée.
- **T-09 `periodes_caisse`** (niveau Établissement, `BelongsToEtablissement`) : reprise de la proposition W27.
  - Colonnes : `societe_id`, `etablissement_id`, `debut_le`, `fin_le` (fin du jour, au calendrier de l'établissement), `active_par`, `active_par_nom`, `desactivation_demandee_le`, `desactive_par`, `desactive_par_nom`.
  - Unicités : (uuid), (etablissement_id, id), (etablissement_id) où `fin_le IS NULL`. Clés composées : (societe_id, etablissement_id) → `etablissements (societe_id, id)` ; (societe_id, active_par) et (societe_id, desactive_par) → `users (societe_id, id)`.
  - Index : (societe_id, etablissement_id, debut_le), (etablissement_id, debut_le), les clés vers `users`.
  - Déclencheurs : sans chevauchement ; `periodes_caisse_jamais_en_cabinet` (refus pour un établissement d'un cabinet) ; refus avant la validation et dans un établissement cédé ; début figé ; sans suppression.
  - W27 écrit « en ajout seul » avec une date de fin : la règle des tables en ajout seul interdit de la poser. Table ordinaire dont seuls la fin et le désactivateur se posent et s'annulent jusqu'à la fin du jour (Claude).
  - RLS de l'établissement ; lecture par l'espace de la société et la facturation, filtrée par société et établissements (lecture à nommer).
  - Tests : une seule ouverte ; activation et désactivation en même temps ; vente en cours pendant la désactivation ; cabinet refusé ; isolation.
- **T-10 `totaux_factures_comptees_jour`** (niveau Établissement) : factures émises et reçues comptées, par jour. Le plan la prévoit (« le compte des factures par jour », L21), aucune fiche ne la décrit.
  - Colonnes : `societe_id`, `etablissement_id`, `jour`, `emises`, `recues`. Unicités : (etablissement_id, jour), (etablissement_id, id). Clé composée (societe_id, etablissement_id). Index (societe_id, jour). Nombres positifs, jamais diminués.
  - Écrite dans la transaction de l'émission (L21, sous le verrou de la série) ou de la réception (L40) ; contrôle de chaque nuit (L91). Ne comptent pas, à l'écriture comme au contrôle : les avoirs émis ou reçus, les factures d'acompte, la facture qui remplace une facture annulée par un avoir, les tickets, les devis, les reçus, les factures de PILIQI, et toute facture d'un jour où la société est suspendue ou résiliée ou qui ne compte pas ; sans ces exclusions, le contrôle signalerait de faux écarts.
- **T-11 `totaux_factures_comptees_societe_jour`** (niveau Société) : factures reçues « À attribuer ». Colonnes : `societe_id`, `jour`, `recues`. Unicités : (societe_id, jour), (societe_id, id). Une facture attribuée plus tard ne change pas de ligne.

### 3.3 Tables à modifier

- **T-12 `abonnements`** : retirer `formule_code` et le déclencheur `abonnements_formule_connue` (L83 le dit déjà pour la colonne). Revoir la liste des colonnes figées. `version_conditions` : les conditions générales changent de texte.
- **T-13 `lignes_facture_editeur`** :
  - `formule_id` (obligatoire, vers `formules_abonnement`) remplacé par `tarif_id` (→ `tarifs_abonnement`) et `tarif_propre_id` (composé avec `societe_id`, nul sauf devis) ;
  - `objet` : `forfait`, `fonction`, `plafond`, `etablissement`, `compte`, `factures_en_plus`, `factures_au_dela`, `caisse` ; `espace_cabinet` attend W28 ;
  - nouvelles colonnes : `fonction` (obligatoire si l'objet est `fonction`), `quantite`, `prix_unitaire_ht_centimes`, `remise_centiemes`, `jours_base` (jours du mois ou de l'année payée), `sorte` de la facture (copiée, clé composée (societe_id, facture_id, sorte) vers la facture) ;
  - `etablissement_id` obligatoire pour `etablissement` et `caisse`, nul sinon ; TVA au territoire de l'établissement pour ces deux objets, du siège pour les autres ;
  - les contraintes de prix et de montant positifs admettent un montant négatif pour le seul objet `plafond` ;
  - un même objet peut avoir plusieurs lignes dans le mois (périodes différentes) ;
  - la contrainte actuelle `jours_comptes BETWEEN 1 AND jours_du_mois` est à remplacer : elle refuse la facture de l'année et celle d'une hausse (jours restants sur jours de l'année payée), et les factures au-delà n'ont pas de jours ; la base du calcul dépend de l'objet et de la sorte : `jours_comptes` et `jours_base` nuls pour `factures_au_dela`, sinon `jours_comptes` entre 1 et `jours_base` ;
  - index de `tarif_id`, de (societe_id, tarif_propre_id) et de (societe_id, etablissement_id).
- **T-14 `factures_editeur`** : l'unicité `factures_editeur_une_par_mois` (societe_id, mois) empêche la facture de l'année et celle d'une hausse le même mois. Ajouter `sorte` (`mensuelle`, `annuelle`, `hausse`), `annee_payee_id` (composée avec `societe_id`) et `jeton` ; unicités : (societe_id, mois) pour la seule `mensuelle`, (societe_id, annee_payee_id) pour `annuelle`, sans quoi la tâche pourrait en créer deux, et le jeton du geste pour `hausse` ; unicité (societe_id, id, sorte) visée par les lignes (Claude).
- **T-15 `invitations_cabinet`** : `etat` n'a pas « en attente », que les règles demandent ; l'ajouter à la liste contrainte. L'attente porte sur « Votre comptable » et non plus sur la Complète.
- **T-16 `liens_cabinet`** : `etat` et `motif_fin` sans liste contrainte ; les écrire, avec un motif `fonction_retiree` (Claude). `comptes_expert_comptable` : même fin de déclaration par le retrait de « Votre comptable ».
- **T-17 `etablissements`** : la réponse « Pas de caisse ici » de W27 demande une colonne datée (`caisse_refusee_le`) (Claude), à aligner sur W27.
- **T-18 `gestes_a_deux`** : le contenu du geste « formule propre » devient celui de T-07.
- **T-19 Journaux et jetons** (`journal_audit`, `journal_evenements_etablissement`, `actions_traitees_de_la_societe`) : nouveaux gestes à inscrire, chacun avec son jeton (prendre et retirer une fonction, annuler un retrait, factures en plus, paiement, activer, désactiver et annuler la caisse, « Pas de caisse ici »). Liste des gestes à compléter dans `demandes-repetees.md`.

### 3.4 Tables vérifiées, rien à changer

`moyens_paiement_abonnement`, `paiements_factures_editeur`, `relances_factures_editeur`, `series_factures_editeur`, `suspensions_societe` (un jour suspendu ne compte pas, caisse et fonctions comprises), `periodes_activite` (établissement compris et établissements en plus), `echanges_interfaces`, `charges` (son type `abonnements_logiciels` reste ; la garde est dans le code), `societes`, `users`, `preferences_tableau_de_bord`, `comptes_paiement_en_ligne` et `liens_paiement` (un lien déjà envoyé reste payable après le retrait), `regimes_tva_societe`.

## 4. Lots (dans l'ordre du plan)

- **L-01 L03, L05, L08 (socle).** Ajouter les nouvelles tables aux règles d'isolation, les gestes au journal d'audit et aux jetons, et les e-mails d'ajout, de retrait et de caisse.
- **L-02 L90, à réécrire en entier.** But : tarif daté (T-03, T-04), réglages et fonctions de la société (T-05, T-06), enum `FonctionDeFormule` à neuf valeurs avec la dépendance, service « fonctions en vigueur (société, jour) » au lieu de `FormuleEnVigueur` et `FormuleProposee`. La garde accepte des combinaisons (deux fonctions à la fois, section 2). Elle couvre routes, actions, tâches en file, menus et palette. Message hors abonnement : Q-08. La caisse se garde à part, par T-09. Ses tests « formules » deviennent des tests par fonction, permise et refusée.
- **L-03 L09 (inscription).** N24.11 ne choisit plus une formule : forfait, fonctions à cocher, factures en plus, paiement ; écrit T-05 et T-06. Défaut : forfait seul, chaque mois ; société invitée : Q-09. Prix de la caisse dit sans case (W27).
- **L-04 L10 (paramètres fiscaux).** Fournir le régime des bénéfices daté de la société, dont dépend D-12 (E-12).
- **L-05 L11 (établissements).** Fermeture et cession d'un établissement : sa caisse s'arrête d'être comptée ; cession : période de caisse close. Activer la caisse depuis la liste et la fiche. L'établissement compris reste le siège, sinon le plus ancien.
- **L-06 L04 et L12 (comptes).** Alerte « compte de plus » sans nom de formule ; un seul compte compris au tarif (Q-01). « Je vends moi-même ici » : caisse personnelle seulement où la caisse est active.
- **L-07 L91 (tables de totaux).** T-10 et T-11 au registre et au contrôle de nuit.
- **L-08 L20, L21, L26 (registre, factures, clôtures).** Caisse sécurisée et clôtures restent partout, avec ou sans caisse au comptoir. L21 écrit T-10 (factures d'acompte exclues, au contraire de la règle actuelle) ; bouton de clôture de l'écran « Caisse » sous la garde.
- **L-09 L22, L23 (paiements, avoirs).** Encaissement à la caisse et bon d'avoir sur un ticket : sous la garde de la caisse ; hors caisse, rien ne change.
- **L-10 L24, L94, L95 (caisse au comptoir).** Chaque écran, route et action sous la garde T-09 (tickets, caisses personnelles, « Les caisses », tables, ventes en attente, détaxe). Éco-contribution et garantie légale : inchangées sur facture. Tests : caisse inactive refusée, désactivation en fin de journée, cabinet refusé.
- **L-11 L15, L30, L31, L42, L43.** Leurs chemins par l'écran « Caisse » (« Sur place », « Mettre sur la chambre », rachat, vente d'occasion) sous la même garde ; le chemin par facture reste ouvert.
- **L-12 L96.** Remise de fidélité : « Stock et fidélité » au lieu de « Étendue et Complète » ; test « hors Étendue et Complète » à remplacer ; déclinaisons dans le forfait.
- **L-13 L25, L27, L33, L97.** Envoi par lien, acceptation et signature en ligne, contrat de location par lien : « Devis en ligne ». Un lien déjà envoyé reste acceptable. Relances et envois ordinaires dans le forfait.
- **L-14 L93.** « Proposer depuis le stock bas » : « Stock et fidélité ».
- **L-15 L98.** Factures répétées et bon de livraison : forfait ; remplacer le renvoi aux formules.
- **L-16 L28, L32, L37, L39, L41, L45.** Aucune garde nouvelle (forfait). L41 : e-reporting par journée avec ou sans caisse (W27). L37 : écritures et export toujours faits.
- **L-17 L29 (tableau de bord de l'établissement).** Graphiques, marge et meilleurs produits : « Chiffres clés ».
- **L-18 L34, L100, L40.** « Charges » au lieu de « Étendue et Complète » (test L100) ; « Importer en charge » et le texte « sans charges dans votre formule » ; L40 écrit T-10 et T-11.
- **L-19 L35, L60.** « TVA en temps réel » ; dépôt de la CA3 par le cabinet : avec « Votre comptable » et « Charges ». Sans la fonction, la société n'a ni page TVA ni CA3 notée ; les calculs enregistrés continuent.
- **L-20 L36.** « Chiffres clés » et « Trésorerie » séparés ; TVA estimée avec les deux fonctions ; listes « Ventes », « Recettes », « Achats et dépenses » : Q-10.
- **L-21 L46, L47 (cabinet : vérification, membres).** Aucun tarif de cabinet à coder avant W28 ; pas de caisse.
- **L-22 L48.** « Complète » devient « Votre comptable » : invitation, « En attente », demande de rattachement (« Ajouter « Votre comptable » et accepter » au lieu de « Passer à la Complète et accepter »), N13.5, N24.14.
- **L-23 L49, L50, L52, L56, L70.** Espace du cabinet chez le client et expert-comptable déclaré : sous « Votre comptable ».
- **L-24 L102.** « Comptabilité » au lieu de « Complète » ; grisée au régime micro ; « Tenue par mon cabinet » : avec « Votre comptable » ; sans « Comptabilité », exercice « Tenue hors de PILIQI ».
- **L-25 L103.** « Banque » et « Semaines à venir » : partage Q-07 ; rapprochement et lettrage : « Comptabilité ».
- **L-26 L104 (et L61, immobilisations du dossier).** « Comptabilité » au lieu de « Complète » chez la société ; côté cabinet, inchangé avant W28.
- **L-27 L105.** Livres du micro : forfait. Message « Important » du passage au réel : montré sans la fonction « Comptabilité », retiré quand elle est prise ; écran N11.15 à retoucher.
- **L-28 L82.** « Paiement par lien » au lieu de « Complète seule » ; nouveau message de refus ; liens déjà envoyés payables.
- **L-29 L83, à réécrire.** Forfait de chaque jour : forfait, fonctions, établissements, comptes, factures, caisses. Calculs :
  - plafond jugé jour par jour : total plafonné = somme des jours de min(forfait + fonctions du jour, 79 €) ÷ jours du mois, arrondi une fois (Claude). Exemple sur 30 jours, 15 jours à 28 € puis 15 jours à 102 € : 53,50 € ; jugé sur le total du mois ce serait 65 €, trop facturé ;
  - ligne négative « Plafond : 79 € HT » = total plafonné − somme des lignes arrondies (Claude, Q-02) ;
  - à l'année : ligne × 12 × 0,85, la ligne « Plafond » comprise ; hausse : (prix plafonné après − prix plafonné avant), sur les jours qui restent ; sous le plafond déjà atteint, une fonction ajoutée coûte 0 ;
  - caisse : comptée par jour comme un établissement ; à l'année, le plus grand nombre de caisses actives ;
  - retraits : le 1er du mois suivant, ou à la fin de l'année payée ; annulables avant ;
  - devis au-delà de 500 factures par mois (480 en plus permis) ;
  - écrans N24.1 à N24.14, E24, EM24 à redessiner ou retoucher ; « Changer votre formule » devient « Changer votre abonnement » (Claude) ; « Prendre la Complète » devient « Ajouter « Votre comptable » » ;
  - exemples chiffrés du lot (Étendue à 459 €, Complète) à remplacer ; à l'année pour le forfait seul : 13 × 12 × 0,85 = 132,60 € ; au plafond : 79 × 12 × 0,85 = 805,80 € ;
  - tests : chaque fonction, plafond à 79 € juste, sous et au-dessus, changement en cours de mois, caisse, 500 et 510 factures.
- **L-30 L84.** Formule propre : écrit T-07 ; fiche de la société (N25.4) avec forfait, fonctions, caisses ; N25.21 à redessiner.
- **L-31 L87, L107, CT4.** Données de démonstration, procédures et campagnes : « formules » devient forfait, fonctions, caisse.
- **L-32 L108, L110.** Aide et site public : page « Abonnements » (SP8) devient la carte, lit T-03 et T-04 seulement, jamais T-07 ; accueil sans les quatre prix ; conditions générales, partie « Abonnement », réécrite.
- **L-33 L53 à L66 (production comptable du cabinet).** Le dossier du cabinet reste sa propre comptabilité. Chez un client lié, tout geste sur la comptabilité, la CA3 ou les charges de la société demande en plus la fonction du client (« Comptabilité », « TVA en temps réel », « Charges ») : avant, un lien voulait dire Complète, donc tout ; ce n'est plus vrai (Q-06).
- **L-34 Plan lui-même.** Sections à corriger : §3.2 Partie 16 (L90), tables non décrites (l. 342-343), tableau des tables (l. 3163), répartition des sections de règles (l. 3170-3273), listes de règles par lot (l. 4790-4897), écart 1 et questions (l. 4940-5017), étape 12 (l. 5051 et 5344-5353).

## 5. Parties, boutons et chemins

- **P-01 societe/formules-et-fonctions** (L90, L83, L09, L48, L84) : titre et boutons « Changer votre formule », « Prendre la Complète » à renommer ; tables remplacées ; chemins `Formule*`, `ChangementDeFormule*`, `Formules*`, `*_create_formules_abonnement_table.php` à renommer (`Tarif*`, `Fonctions*`, `ChangementDAbonnement*`) (Claude). 33 lignes de règles viennent de `abonnements-formules.md`.
- **P-02 societe/abonnement** (L83, L11, L90) : page « Abonnement » (forfait, fonctions, plafond, caisses, options), « Changer le moyen de paiement » inchangé ; chemins `app/Domain/Abonnements/**` et migrations ; 79 écrans liés.
- **P-03 editeur/abonnements** (L83, L84) : nouvelles lignes de facture ; description « Q24.4 ouverte » périmée.
- **P-04 editeur/societes** (L84, L83) : « Écrire une formule propre à une société » sur T-07.
- **P-05 editeur/a-traiter** : N25.21.
- **P-06 commun/espace-de-l-editeur et commun/ouvertures-de-l-editeur** : fiche de la société (fonctions et caisses au lieu de formule), geste à deux.
- **P-07 site-public/accueil** : prix des quatre formules sur SP1.
- **P-08 site-public/abonnements** : SP8, calculateur « Quelle formule pour vous ? » remplacé par la carte.
- **P-09 site-public/conditions-generales**.
- **P-10 cabinet/accueil** : moyen de paiement vers l'abonnement : attend W28.
- **P-11 cabinet/dossiers, cabinet/inviter-le-client** : « En attente » liée à « Votre comptable ».
- **P-33 cabinet/ecritures, cabinet/banque, cabinet/comptes, cabinet/controles, cabinet/declaration et les autres onglets d'un dossier** : chez un client lié, gestes selon les fonctions du client (L-33).
- **P-12 commun/cabinets-et-liens** : lien sous « Votre comptable » ; abonnement du cabinet : W28.
- **P-13 commun/a-faire** : entrées d'abonnement, de caisse (« vend-il au comptoir ? »), de cabinet en attente.
- **P-14 commun/double-authentification** : changement d'abonnement et de caisse.
- **P-15 commun/lecture-seule-et-fermeture** : une société suspendue ou résiliée.
- **P-16 commun/demandes-repetees et commun/emails-audit-et-fichiers** : gestes et e-mails nouveaux.
- **P-17 commun/isolation et commun/isolation-espace-de-la-societe** : lectures de T-06, T-09, T-07.
- **P-18 commun/vitesse-et-tables-de-totaux** : « la formule en vigueur, une ligne » devient « les fonctions et réglages en vigueur » ; T-10, T-11.
- **P-19 societe/tableau-de-bord et etablissement/tableau-de-bord** : « Chiffres clés ».
- **P-20 societe/tresorerie et societe/banque** : « Trésorerie », « Semaines à venir ».
- **P-21 societe/tva, declaration-ca3, credit-de-tva-et-prorata** : « TVA en temps réel ».
- **P-22 societe/charges et etablissement/factures-d-achat** : « Charges », « Importer en charge ».
- **P-23 societe/tenue-de-l-exercice, ecritures, grand-livre-et-balance, lettrage, immobilisations, cloture-de-l-exercice, fichier-des-ecritures, controles, comptabilite** : « Comptabilité ».
- **P-24 societe/livres-du-micro-entrepreneur et parametres-fiscaux** : message du passage au réel ; régime des bénéfices.
- **P-25 societe/cabinet-comptable, vue-d-ensemble, bonjour** : « Votre comptable » ; « Passer à la Complète » à remplacer.
- **P-26 societe/integrations, etablissement/paiement-en-ligne, lien-de-paiement** : « Paiement par lien ».
- **P-27 etablissement/devis, lien-du-devis, contrats-de-location** : « Devis en ligne ».
- **P-28 etablissement/commandes-aux-fournisseurs, clients** : « Stock et fidélité ».
- **P-29 etablissement/caisse, les-caisses, reglages-de-la-caisse** : option caisse.
- **P-30 societe/etablissements** : « Activer la caisse », « Pas de caisse ici », désactiver (W27).
- **P-31 societe/comptes, societe/verification, societe/journal-d-audit, societe/donnees-personnelles, societe/facture-electronique** : textes qui nomment une formule, nouveaux événements, export des nouvelles tables, facture de PILIQI importée.
- **P-32 etablissement/clotures-de-caisse, caisse-securisee, e-reporting** : restent sans caisse au comptoir (texte à vérifier).
- **P-34 acces/inscription** (L09) : N24.11, forfait, fonctions, factures en plus et paiement au lieu d'une formule.
- **P-35 commun/isolation-cabinets et commun/cabinet-hors-des-etablissements** : lecture des fonctions du client par le lien.
- **P-36 commun/ecrans-et-gestes** : menus et palette filtrés par les fonctions prises et la caisse.
- **P-37 commun/calcul-des-ventes et commun/tresorerie-et-impots** : « dans les formules qui l'ont » devient « Stock et fidélité » et « Trésorerie ».
- **P-38 commun/conservation** : les nouvelles tables de l'abonnement à la liste de conservation et d'effacement.
- **P-39 commun/organisation** : `nouveau-piliqi.md` décrit L83 par les quatre formules.
- **P-40 societe/guichet-unique-oss** : forfait (règle : dans chaque formule) ; son lien depuis la page « TVA » seulement avec « TVA en temps réel ».

## 6. Écarts et textes à corriger

- **E-01** La page garde « Caisse sécurisée », « Autant de caisses que vous voulez » et l'e-reporting de la caisse dans le forfait ; elle n'a pas la rangée des caisses à 20 €.
- **E-02** Page : « 500 factures ou plus » et script qui passe au devis dès 500 ; décision : plus de 500.
- **E-03** Plan, L83 : « 30 à 490 », « devis à partir de 500 », « plus de 510 », « au plus 490 ».
- **E-04** `administration-de-l-editeur.md`, formule propre : « 480 » et « 490 » sur la même règle.
- **E-05** `abonnements-formules.md` compte les factures d'acompte ; la page dit qu'elles ne comptent pas et croit que les règles le disent déjà.
- **E-06** Page : date d'effet d'une fonction « à confirmer » ; D-10.
- **E-07** La page ne dit rien du cabinet ; `cabinets.md` et `abonnements-formules.md` disent qu'il choisit une des quatre formules.
- **E-08** `factures_editeur` : une seule facture par mois (T-14).
- **E-09** `invitations_cabinet` sans « en attente » (T-15).
- **E-10** `liens_cabinet` sans liste des motifs de fin (T-16).
- **E-11** Aucune fiche pour `formules_societe` ni pour le compte des factures (T-02, T-10, T-11) ; `abonnements` sans les années payées (T-08).
- **E-12** Aucune table du régime des bénéfices d'une société dans `cahier/2` (seul `parametres_fiscaux_dossier` en a un, côté cabinet) : sans elle, « Comptabilité » ne peut pas être grisée.
- **E-13** `formules_abonnement.md` et `0-index.md` : « prix par établissement », Q24.1 « ouverte », périmés.
- **E-14** Une table Site ne peut pas porter la formule propre d'une société (T-07).
- **E-15** `lignes_facture_editeur` refuse une ligne négative (T-13).
- **E-16** `btree_gist` n'est prévu nulle part : déclencheurs « sans chevauchement » (T-06).
- **E-17** Page : « Vos comptes, en tout » et « 1 compte compris » ne disent pas si le propriétaire compte (Q-01).
- **E-18** Règles des deux fichiers d'abonnement et renvois aux formules dans les autres thèmes (comptabilité, cabinets, paiement en ligne, charges, TVA, stock, devis, écrans, isolation, vitesse, administration, `facture-electronique.md` pour « Importer en charge », `activites-et-limites.md` pour les devis, les charges et le paiement par lien, `guichet-unique-oss.md` pour « dans chaque formule ») : à réécrire avec les règles ; le plan les reprend ensuite.

- **E-19** Page : on peut choisir 30 factures en tout, soit 10 en plus ; réponse de l'éditeur du 19/12 (S097-30) : le nombre choisi s'ajoute aux 20, et les règles gardent 30 en plus au minimum, soit 50 en tout. La règle reste ; la page est à corriger.

## 7. Questions à l'éditeur

Aucun prix nouveau n'est proposé.

- **Q-01** « 1 compte compris » : en plus du propriétaire ? Option : oui, le propriétaire ne compte jamais, comme aujourd'hui (Claude).
- **Q-02** Comment montrer le plafond sur la facture ? Option : une ligne négative « Plafond : 79 € HT » (Claude).
- **Q-03** Plafond quand les fonctions changent en cours de mois ? Option : jugé jour par jour (Claude).
- **Q-04** À l'année, la remise de 15 % se calcule-t-elle ligne par ligne ou sur le total comme la page ? Option : ligne par ligne, à cause de la TVA de chaque ligne ; l'écart n'est que de quelques centimes (Claude).
- **Q-05** Les factures d'acompte reçues comptent-elles ? Option : non, comme les émises (Claude).
- **Q-06** Chez un client lié qui n'a pas « Comptabilité », « TVA en temps réel » ou « Charges », que peut faire son cabinet ? Option : il tient son propre dossier comme pour tout client ; seuls les gestes sur la comptabilité, la CA3 ou les charges de la société demandent la fonction du client (Claude).
- **Q-07** La page « Banque » (import des relevés) : avec « Trésorerie » ou « Comptabilité » ? Option : avec l'une ou l'autre ; rapprochement et lettrage avec « Comptabilité » (Claude).
- **Q-08** Message d'une fonction non prise ? Option : « [Fonction] n'est pas dans votre abonnement. », et pour le propriétaire « Ajouter « [Fonction] » : [prix] HT par mois » (Claude).
- **Q-09** Que cocher d'office pour une société invitée par son cabinet (avant : la Complète) ? Option : « Votre comptable » seule, qu'elle peut décocher, l'invitation restant alors « En attente » (Claude).
- **Q-10** « Impôts et taxes », « Associés et dividendes », listes « Ventes », « Recettes », « Achats et dépenses » : la page ne les nomme pas. Option : forfait (Claude).
- **Q-11** Les prix gardés douze mois : lesquels ? Option : tout le tarif en vigueur à la validation, fonctions ajoutées plus tard comprises, puis celui du début de chaque année payée (Claude).
- **Q-12** Formule propre sur devis avec la carte : que contient-elle ? Option : un prix mensuel pour le forfait et les fonctions prises, son nombre de factures, et les prix des options ; une fonction ajoutée ensuite au prix de la carte (Claude).
- **Q-13** Retrait d'une fonction : mêmes effets que la baisse d'avant ? Option : oui, fonction par fonction : « TVA », « Trésorerie », « Chiffres clés » se cachent ; charges et CA3 faites restent lisibles ; comptabilité en lecture seule ; lien et déclaration finis avec « Votre comptable » ; liens déjà envoyés toujours acceptables et payables (Claude).
- **Q-14** Cabinet : prix, fonctions et accès gratuit selon les clients (étude W28). Option : ne coder aucune facturation de cabinet avant la réponse (Claude).

## 8. Vérifiés et écartés

Gardes déjà dites par les règles pour les lots sans garde nouvelle (L-11, L-16) : devis en ligne (L-13), « Importer en charge » (L-18), paiement par lien (L-28) et guichet unique dans chaque formule (P-40). Le reste des lignes lues (mentions des factures, prix et TVA, hébergement, livre de police, ventes hors de France) emploie « formule » ou « forfait » dans un autre sens, ou n'en parle pas.


- **X-01** L19 et etablissement/prix-de-vente : « formules » veut dire les trois calculs d'arrondi.
- **X-02** L28, L36 (export), L78 : « formule » veut dire une formule de tableur dans un fichier.
- **X-03** L55 : « abonnements d'écritures », sans rapport.
- **X-04** L69, `honoraires_dossier`, `honoraires_a_facturer`, `lettres_mission` : l'abonnement est un mode d'honoraires du cabinet.
- **X-05** etablissement/taxe-de-sejour : « taxe au forfait ».
- **X-06** `charges.abonnements_logiciels` : un type de charge.
- **X-07** L81 : retiré (API refusée).
- **X-08** L01, L89, L44, L79, L80, L86, L99, L106 : « caisse » y désigne la caisse sécurisée, le code repris, un test ou un effacement ; aucune garde d'abonnement. L80 exporte et efface les nouvelles tables avec la société.
- **X-09** `declarations_fiscales`, `preuves_operation`, `regimes_tva_societe`, `remboursements_credit_tva`, `signatures_electroniques`, `telechargements_documents`, `vigilances_lcbft` : le mot trouvé n'a pas de lien avec l'abonnement de PILIQI.
- **X-10** acces/connexion (e-mail au changement du moyen de paiement), commun/developpement-et-securite (effacement des factures de PILIQI), commun/outillage (compte Stripe de l'éditeur) : rien ne change.
- **X-11** commun/hebergement (chambre et petit-déjeuner à prix unique), commun/methodes-du-cabinet (écritures d'abonnement) : autre sens du mot.

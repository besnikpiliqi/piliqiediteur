# `societes`

- Partie : [1 · Socle : sociétés, établissements, comptes](partie-01-socle.md)
- Niveau : Racine
- Nom dans le code existant : `societes`
- Migration existante : `database/migrations/0001_01_00_000000_create_societes_table.php`
- État : à changer
- Ce qui change : capital_social en centimes ; regime_tva et option_debits_tva passent dans regimes_tva_societe, datés (S101) ; type_activite prend deux valeurs, entreprise et cabinet ; code d'activité et sa nomenclature, lus au répertoire Sirene ; étude de la partie 21 : état des données après le départ, instruction de départ (D9, M21.22, M21.44) ; étude de la partie 24 : `statut` passe à `suspendue` et revient à `active` par `suspensions_societe` ; « Effacer maintenant » attend la fin de la réception des factures qui suit la résiliation (D3, D5, Q24.12 a) ; étude de la partie 1 (D1.1) : `en_liquidation` et `liquidateurs`, imprimés avec l'identité légale et figés à l'émission

## Description

- Ancien nom : `societes`
- Niveau : Racine · portée `RACINE`
- Modèle et scope : Societe, sans scope (racine)
- État : à changer : capital_social en centimes ; regime_tva et option_debits_tva passent dans regimes_tva_societe, datés (S101) ; type_activite prend deux valeurs, entreprise et cabinet ; code d'activité et sa nomenclature, lus au répertoire Sirene ; étude de la partie 21 (D9, M21.22, M21.44) ; étude de la partie 24 (D3, D5, Q24.12 a) ; étude de la partie 1 (D1.1) : `en_liquidation` et `liquidateurs`, imprimés avec l'identité légale et figés à l'émission

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique |
| `siren` | varchar(9) | non | — |  |
| `type_activite` | varchar(20) | non | — | entreprise ou cabinet (cabinet d'expertise comptable), choisi à l'inscription, définitif |
| `code_activite` | varchar(6) | oui | — | code d'activité de la société, tel que le répertoire Sirene le donne |
| `nomenclature_activite` | varchar(10) | oui | — | nomenclature du code : naf_rev2 (NAF rév. 2) ou naf_2025 (NAF 2025) |
| `raison_sociale` | varchar(200) | oui | — |  |
| `forme_juridique` | varchar(30) | oui | — |  |
| `forme_juridique_autre` | varchar(100) | oui | — |  |
| `societe_commerciale` | boolean | oui | — |  |
| `categorie_juridique_insee` | varchar(4) | oui | — |  |
| `capital_social` | bigint | oui | — | centimes ; était decimal(14,2) |
| `capital_variable` | boolean | non | false |  |
| `en_liquidation` | boolean | non | false | « Société en liquidation » (« En liquidation judiciaire » pour un entrepreneur individuel), cochée par qui règle l'identité ; imprimée juste après la raison sociale, figée à l'émission (`documents-de-vente.md`, « Identité imprimée ») |
| `liquidateurs` | varchar(300) | oui | — | nom du ou des liquidateurs, exigé par le geste pour une société en liquidation (code de commerce, R. 237-1), facultatif pour un entrepreneur individuel ; imprimé après la mention, figé à l'émission |
| `immatriculation` | varchar(100) | oui | — |  |
| `numero_tva` | varchar(20) | oui | — |  |
| `siege_adresse` | varchar(255) | oui | — |  |
| `siege_complement_adresse` | varchar(255) | oui | — |  |
| `siege_code_postal` | varchar(10) | oui | — |  |
| `siege_ville` | varchar(100) | oui | — |  |
| `representant_legal` | varchar(255) | oui | — |  |
| `assurance_assureur` | varchar(200) | oui | — |  |
| `assurance_adresse` | varchar(300) | oui | — |  |
| `assurance_contrat` | varchar(100) | oui | — |  |
| `assurance_couverture` | varchar(200) | oui | — |  |
| `mois_fin_exercice` | smallint | non | 12 |  |
| `types_de_charge_habituels` | jsonb | non | ["loyer","electricite"] |  |
| `membre_assujetti_unique` | boolean | non | false |  |
| `statut` | varchar(20) | non | active |  |
| `validee_le` | timestamptz | oui | — |  |
| `close_le` | timestamptz | oui | — |  |
| `motif_cloture` | varchar(30) | oui | — |  |
| `verification_conservee_jusqu_au` | timestamptz | oui | — |  |
| `etat_donnees` | varchar(25) | non | active | active, conservation_legale (résiliée, export complet livré, données gardées jusqu'à leurs délais), effacee ; étude de la partie 21 (D9) |
| `export_complet_livre_le` | timestamptz | oui | — | instant de la livraison de l'export complet de la société qui part |
| `instruction_depart` | varchar(25) | oui | — | effacer_maintenant (instruction écrite) ou garder_jusqu_aux_delais, choisie par le propriétaire après l'export complet ; nulle vaut la garde jusqu'aux délais |
| `instruction_depart_le` | timestamptz | oui | — | instant du choix |
| `instruction_depart_par` | bigint | oui | — | propriétaire qui a choisi, par la double authentification et le nom de la société retapé |
| `instruction_depart_par_nom` | varchar(255) | oui | — | nom du compte, figé |
| `effacee_le` | timestamptz | oui | — | instant où les données de la société sont effacées ; restent sa ligne et celles de ses établissements (SIREN, SIRET, codes d'établissement, dates) |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités :
  - (uuid)
  - societes_siren_unique : (siren) où close_le IS NULL AND statut <> 'revoquee'
- Clés étrangères : 
  - (id, instruction_depart_par) → users (societe_id, id)
- Contraintes :
  - `societes_types_de_charge_habituels_liste` : `jsonb_typeof(types_de_charge_habituels) = 'array'`
  - `societes_code_activite_et_nomenclature` : `num_nonnulls(code_activite, nomenclature_activite) <> 1 AND (nomenclature_activite IS NULL OR nomenclature_activite IN ('naf_rev2', 'naf_2025'))`
  - `societes_statut_connu` : `statut IN ('active', 'suspendue', 'resiliee', 'revoquee')`
  - `societes_liquidateurs_en_liquidation` : `liquidateurs IS NULL OR (en_liquidation AND liquidateurs ~ '\S')`
  - `societes_etat_donnees_connu` : `etat_donnees IN ('active', 'conservation_legale', 'effacee') AND (etat_donnees = 'active' OR statut IN ('resiliee', 'revoquee')) AND (etat_donnees = 'active') = (export_complet_livre_le IS NULL OR statut NOT IN ('resiliee', 'revoquee')) AND (etat_donnees = 'effacee') = (effacee_le IS NOT NULL)`
  - `societes_instruction_depart_complete` : `(instruction_depart IS NULL OR instruction_depart IN ('effacer_maintenant', 'garder_jusqu_aux_delais')) AND (instruction_depart IS NULL) = (instruction_depart_le IS NULL) AND (instruction_depart IS NULL) = (instruction_depart_par IS NULL) AND (instruction_depart_par IS NULL) = (instruction_depart_par_nom IS NULL) AND (instruction_depart IS NULL OR export_complet_livre_le IS NOT NULL)`
- Déclencheurs :
  - `societes_sans_suppression_delete`
  - `societes_sans_suppression_truncate`
  - `societes_type_d_activite_connu_et_fixe`
  - `societes_verification_conservee_jusqu_au_figee`
  - `societes_etat_donnees_dans_l_ordre`
  - `societes_effacement_apres_reception`
- Ce que font ses déclencheurs :
  - `societes_type_d_activite_connu_et_fixe` : refuse un type hors de cette liste (entreprise, cabinet) et tout changement du type, d'aucun type vers aucun autre.
  - `societes_verification_conservee_jusqu_au_figee` : la date ne se pose que sur une société révoquée ou résiliée (statut revoquee ou resiliee), puis ne change ni ne s'efface plus.
  - `societes_etat_donnees_dans_l_ordre` : refuse tout retour en arrière (active, puis conservation_legale, puis effacee) ; refuse un second choix de l'instruction de départ une fois « effacer_maintenant » choisi, et tout changement de `export_complet_livre_le` et de `effacee_le` une fois posés ; une société effacée garde sa ligne, vidée de tout sauf le SIREN, `type_activite`, `statut` et ses dates.
  - `societes_effacement_apres_reception` : refuse de poser `effacee_le` sur l'instruction « effacer_maintenant » tant que le dernier abonnement de la société, fini par résiliation ou résolution, n'a ni `autre_plateforme_le` posée ni `reception_jusqu_au` passée (`abonnements`) ; la connexion à la plateforme agréée se coupe d'abord (étude de la partie 24, Q24.12 a).
- societes_siren_unique est l'unicité « SIREN » de la liste fermée (RG-BD-06) : une inscription close ou une société révoquée libère son SIREN.
- Le code d'activité ne bloque que le cabinet d'expertise comptable (69.20Y ou 69.20Z), que l'inscription contrôle avant tout courrier (module 2), jamais la base : une revérification au répertoire Sirene le met à jour sans rien bloquer.
- Les gardes garde_regime_tva_* lisent le régime en vigueur à la date de l'opération dans regimes_tva_societe, plus dans societes.
- Étude de la partie 21 : l'état `conservation_legale` se lit dans le bandeau « Résiliée · conservation légale » ; « Effacer maintenant » pose l'instruction et fait effacer les données par la fonction unique des effacements, une portée à la fois ; sans choix, chaque donnée s'efface au terme de son délai (`caisse-et-clotures.md`, « Seules s'effacent » ; `donnees-personnelles.md`, « Départ »). La ligne de la société et celles de ses établissements ne se suppriment jamais, pour qu'aucun SIRET ni code d'établissement ne soit redonné (`isolation-et-lectures.md`).
- Étude de la partie 24 : `statut` passe de `active` à `suspendue` au début d'une suspension et revient à `active` à la levée de la dernière, par le déclencheur `suspensions_societe_statut_de_la_societe`, jamais par un autre geste ; la ligne effacée garde son SIREN, auquel restent attachées les factures et avoirs de PILIQI, que l'éditeur garde dix ans (`factures_editeur`).
- Étude de la partie 1 (D1.1) : `en_liquidation` et `liquidateurs` se règlent avec l'identité, par le propriétaire ou un administrateur qui a la case « Paramètres de la société », chaque changement au journal d'audit ; décocher la case efface les liquidateurs dans la même écriture ; le geste exige les liquidateurs pour toute forme autre qu'entrepreneur individuel, la base ne connaissant pas les valeurs de `forme_juridique`. La mention entre dans l'identité figée de chaque document, comme le reste de l'identité (pour un devis, `emetteur_fige`), et n'est jamais relue après l'émission ; PILIQI ne la déduit d'aucun registre.

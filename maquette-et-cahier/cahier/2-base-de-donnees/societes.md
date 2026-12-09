# `societes`

- Partie : [1 · Socle : sociétés, établissements, comptes](partie-01-socle.md)
- Niveau : Racine
- Nom dans le code existant : `societes`
- Migration existante : `database/migrations/0001_01_00_000000_create_societes_table.php`
- État : à changer
- Ce qui change : capital_social en centimes ; regime_tva et option_debits_tva passent dans regimes_tva_societe, datés (S101) ; type_activite prend deux valeurs, entreprise et cabinet ; code d'activité et sa nomenclature, lus au répertoire Sirene ; date de création lue au répertoire Sirene (correction 4b du plan comptable)

## Description

- Ancien nom : `societes`
- Niveau : Racine · portée `RACINE`
- Modèle et scope : Societe, sans scope (racine)
- État : à changer : capital_social en centimes ; regime_tva et option_debits_tva passent dans regimes_tva_societe, datés (S101) ; type_activite prend deux valeurs, entreprise et cabinet ; code d'activité et sa nomenclature, lus au répertoire Sirene ; date de création lue au répertoire Sirene (correction 4b du plan comptable)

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
| `date_creation` | date | oui | — | date de création de l'entreprise, telle que le répertoire Sirene la donne (`dateCreationUniteLegale`) ; nulle quand le répertoire n'en donne pas ; écrite seulement par l'inscription et par chaque revérification de la société au répertoire (module 2), relue sans rien changer d'enregistré ; elle borne la dernière CA12 (`ca3_societe_declaration_de_son_regime`) |
| `capital_social` | bigint | oui | — | centimes ; était decimal(14,2) |
| `capital_variable` | boolean | non | false |  |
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
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités :
  - (uuid)
  - societes_siren_unique : (siren) où close_le IS NULL AND statut <> 'revoquee'
- Clés étrangères : aucune
- Contraintes :
  - `societes_types_de_charge_habituels_liste` : `jsonb_typeof(types_de_charge_habituels) = 'array'`
  - `societes_code_activite_et_nomenclature` : `num_nonnulls(code_activite, nomenclature_activite) <> 1 AND (nomenclature_activite IS NULL OR nomenclature_activite IN ('naf_rev2', 'naf_2025'))`
  - `societes_statut_connu` : `statut IN ('active', 'suspendue', 'resiliee', 'revoquee')`
- Déclencheurs :
  - `societes_sans_suppression_delete`
  - `societes_sans_suppression_truncate`
  - `societes_type_d_activite_connu_et_fixe`
  - `societes_verification_conservee_jusqu_au_figee`
- Ce que font ses déclencheurs :
  - `societes_type_d_activite_connu_et_fixe` : refuse un type hors de cette liste (entreprise, cabinet) et tout changement du type, d'aucun type vers aucun autre.
  - `societes_verification_conservee_jusqu_au_figee` : la date ne se pose que sur une société révoquée ou résiliée (statut revoquee ou resiliee), puis ne change ni ne s'efface plus.
- societes_siren_unique est l'unicité « SIREN » de la liste fermée (RG-BD-06) : une inscription close ou une société révoquée libère son SIREN.
- Le code d'activité ne bloque que le cabinet d'expertise comptable (69.20Y ou 69.20Z), que l'inscription contrôle avant tout courrier (module 2), jamais la base : une revérification au répertoire Sirene le met à jour sans rien bloquer.
- Les gardes garde_regime_tva_* lisent le régime en vigueur à la date de l'opération dans regimes_tva_societe, plus dans societes.

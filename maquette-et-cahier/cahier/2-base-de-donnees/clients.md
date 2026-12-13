# `clients`

- Partie : [5 · Clients, produits, services, fournisseurs](partie-05-clients-produits-fournisseurs.md)
- Niveau : Établissement
- Nom dans le code existant : `clients`
- Migration existante : `database/migrations/2026_10_02_200001_create_clients_table.php`
- État : à changer
- Ce qui change : étude de la partie 19 : un client créé par un import garde son origine (D5) ; étude de la partie 21 : uuid, nom de contact et son effacement à trois ans, dernière activité, anonymisation (particulier ou entrepreneur individuel), limitation et sa levée (D2, Q21.2 a, M21.44)

## Description

- Ancien nom : `clients`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : Client · BelongsToEtablissement
- État : à changer : étude de la partie 19 : un client créé par un import garde son origine (D5) ; étude de la partie 21 (D2, Q21.2 a, M21.44)

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `nom` | varchar(150) | non | — |  |
| `type_client` | varchar(20) | non | particulier |  |
| `siren` | varchar(9) | oui | — |  |
| `siret` | varchar(14) | oui | — |  |
| `numero_tva` | varchar(20) | oui | — |  |
| `etabli_en_france` | boolean | non | true |  |
| `identifiant_etranger` | varchar(50) | oui | — |  |
| `adresse` | varchar(255) | oui | — |  |
| `complement_adresse` | varchar(255) | oui | — |  |
| `code_postal` | varchar(10) | oui | — |  |
| `ville` | varchar(100) | oui | — |  |
| `pays` | varchar(2) | non | FR |  |
| `telephone` | varchar(30) | oui | — |  |
| `email` | varchar(150) | oui | — |  |
| `delai_paiement_jours` | smallint | oui | — |  |
| `mode_paiement_prefere` | varchar(20) | oui | — |  |
| `notes` | text | oui | — |  |
| `est_comptoir` | boolean | oui | — |  |
| `import_fichier_id` | bigint | oui | — | import qui a créé la fiche (date, fichier, source déclarée : `imports_fichiers`) ; vide pour une fiche saisie |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |
| `deleted_at` | timestamptz | oui | — | archivage |
| `uuid` | uuid | non | — | unique : désigne la fiche hors de la base, dans la recherche d'une personne comme partout (`isolation-et-lectures.md`) ; étude de la partie 21 |
| `nom_contact` | varchar(100) | oui | — | nom de contact d'un client professionnel (`catalogue.md`, « Fiche d'un client ») ; effacé trois ans après la dernière activité de la fiche ; étude de la partie 21 |
| `contact_efface_le` | timestamptz | oui | — | instant de l'effacement du nom de contact par la fonction unique des effacements, filtrée par établissement |
| `derniere_activite_le` | timestamptz | non | — | instant du dernier document, paiement ou changement de la fiche, écrit dans la transaction de chacun ; sert au nom de contact et à « Fiches à anonymiser » |
| `anonymise_le` | timestamptz | oui | — | instant de l'anonymisation : nom « Client anonymisé », adresses, nom de contact, téléphone, e-mail et notes vidés, le SIREN d'un entrepreneur individuel restant |
| `limitee_le` | timestamptz | oui | — | instant de la mise en « Utilisation limitée » en cours ou la dernière |
| `limitee_motif` | varchar(30) | oui | — | exactitude_contestee, traitement_illicite, droit_en_justice, opposition_en_examen (RGPD, art. 18, § 1, a à d) |
| `limitation_levee_le` | timestamptz | oui | — | instant de la levée notée ; la fiche est limitée quand `limitee_le` est posé et `limitation_levee_le` nul ou antérieur |

- Unicités : 
  - (etablissement_id, est_comptoir)
  - (etablissement_id, id)
  - (uuid)
- Clés étrangères : 
  - etablissement_id → etablissements (id)
  - (etablissement_id, import_fichier_id) → imports_fichiers (etablissement_id, id)
- Contraintes : 
  - `clients_delai_paiement_jours_au_moins_0` : `delai_paiement_jours >= 0`
  - `clients_anonymisee_videe` : `anonymise_le IS NULL OR (adresse IS NULL AND complement_adresse IS NULL AND code_postal IS NULL AND ville IS NULL AND telephone IS NULL AND email IS NULL AND notes IS NULL AND nom_contact IS NULL)`
  - `clients_limitation_complete` : `(limitee_le IS NULL) = (limitee_motif IS NULL) AND (limitee_motif IS NULL OR limitee_motif IN ('exactitude_contestee', 'traitement_illicite', 'droit_en_justice', 'opposition_en_examen')) AND (limitation_levee_le IS NULL OR limitee_le IS NOT NULL)`
  - `clients_contact_efface` : `contact_efface_le IS NULL OR nom_contact IS NULL`
- Déclencheurs : 
  - `clients_anonymisation_definitive`
- Ce que font ses déclencheurs : 
  - `clients_anonymisation_definitive` : refuse de retirer ou de changer `anonymise_le`, de remettre une donnée effacée dans une fiche anonymisée, et d'anonymiser une fiche de professionnel sans SIREN ; refuse l'anonymisation d'une fiche qui a une facture due, un devis envoyé sans réponse ou un document en brouillon (Q21.2 a).
- Index : (etablissement_id, nom) et sur `lower(email)`, pour la recherche d'une personne, vingt par page ; partiel (derniere_activite_le) sur les fiches de professionnel qui ont un nom de contact, pour son effacement à trois ans ; partiel (etablissement_id, derniere_activite_le) sur les fiches de particulier non anonymisées, pour « Fiches à anonymiser » (`developpement.md`, « Vitesse », « Données personnelles »).
- Étude de la partie 21 : une fiche limitée ne se choisit plus sur un document nouveau, hors l'avoir d'un de ses documents, ce que l'action contrôle dans la transaction qui relit la fiche ; l'entrepreneur individuel n'a aucune colonne : la société le confirme dans la fenêtre de l'anonymisation, confirmation inscrite au journal d'audit (`catalogue.md`, « Fiche d'un client », ligne fermée des champs de l'éditeur) ; l'auteur de l'anonymisation, de la limitation et de sa levée est au journal d'audit de la société, sans colonne ni clé simple vers `users` ; l'effacement du nom de contact et l'anonymisation ne suppriment jamais la ligne, et les documents émis gardent leur identité figée dix ans.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'clients' where not exists (select 1 from pg_constraint c where c.conrelid = 'clients'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from clients t join imports_fichiers r on r.id = t.import_fichier_id where r.etablissement_id <> t.etablissement_id;
```

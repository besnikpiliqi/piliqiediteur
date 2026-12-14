# `etablissements`

- Partie : [1 · Socle : sociétés, établissements, comptes](partie-01-socle.md)
- Niveau : Société
- Nom dans le code existant : `magasins`
- Migration existante : `database/migrations/0001_01_01_000000_create_magasins_table.php`
- État : à changer
- Ce qui change : prix_du_devis_de_depannage en centimes ; six activités cochées et « Je vends moi-même ici » ; code d'activité et sa nomenclature ; liste des territoires ; numéro d'enregistrement d'un hébergement ; la garde etablissements_jamais_dans_un_cabinet disparaît (un cabinet a ses établissements) ; étude de la partie 1 (D1.1) : `exploitation` (en propre, location-gérance, gérance-mandat), imprimée sur les documents de l'établissement et figée à l'émission

## Description

- Ancien nom : `magasins`
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : Etablissement · BelongsToSociete (sans scope dans le panneau de l'établissement, qui le choisit par son uuid)
- État : à changer : prix_du_devis_de_depannage en centimes ; six activités cochées et « Je vends moi-même ici » ; code d'activité et sa nomenclature ; liste des territoires ; numéro d'enregistrement d'un hébergement ; la garde etablissements_jamais_dans_un_cabinet disparaît (un cabinet a ses établissements) ; étude de la partie 1 (D1.1) : `exploitation` (en propre, location-gérance, gérance-mandat), imprimée sur les documents de l'établissement et figée à l'émission

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique |
| `societe_id` | bigint | non | — |  |
| `nom` | varchar(150) | non | — |  |
| `code` | varchar(10) | non | — |  |
| `siret` | varchar(14) | non | — |  |
| `etablissement_verifie_le` | timestamptz | oui | — | instant de la dernière lecture du SIRET, actif, au répertoire Sirene, posé à la création et à chaque réouverture |
| `adresse` | varchar(255) | oui | — |  |
| `complement_adresse` | varchar(255) | oui | — |  |
| `code_postal` | varchar(10) | oui | — |  |
| `ville` | varchar(100) | oui | — |  |
| `code_commune` | varchar(5) | oui | — | code officiel géographique de la commune, tel que le répertoire Sirene le donne (2A et 2B pour la Corse) ; il fixe le territoire |
| `diffusion_partielle` | boolean | non | false | établissement en diffusion partielle au répertoire Sirene, tel que le répertoire le donne : le répertoire n'en diffuse ni la voie, ni le complément, ni le code postal, ni, pour un entrepreneur individuel (catégorie juridique 1000), l'enseigne, seulement la commune et le code d'activité ; sa voie, son complément et son code postal se tapent à la création et se modifient ensuite, le code postal dans le territoire de la commune du répertoire ; sa commune et sa ville viennent du répertoire et ne changent qu'avec son SIRET |
| `pays` | varchar(2) | non | FR |  |
| `territoire` | varchar(30) | oui | — | fixé par le premier contrôle concluant au répertoire Sirene, lu à la commune ; territoires de la TVA : metropole, corse, guadeloupe, martinique, reunion ; hors des territoires de la TVA : guyane, mayotte, saint_martin, saint_barthelemy, saint_pierre_et_miquelon |
| `code_activite` | varchar(6) | oui | — | code d'activité de l'établissement, tel que le répertoire Sirene le donne ; il propose les activités à la création |
| `nomenclature_activite` | varchar(10) | oui | — | naf_rev2 ou naf_2025 |
| `revente_articles` | boolean | non | false | activité « Revente d'articles » |
| `objets_occasion` | boolean | non | false | activité « Objets d'occasion », qui exige « Revente d'articles » |
| `restauration` | boolean | non | false | activité « Restauration » |
| `hebergement` | boolean | non | false | activité « Hébergement » |
| `chantiers` | boolean | non | false | activité « Chantiers » |
| `location` | boolean | non | false | activité « Location » |
| `proprietaire_vend` | boolean | non | false | « Je vends moi-même ici », cochée par le propriétaire seul : elle lui donne dans cet établissement les autorisations de vente et une caisse personnelle |
| `numero_enregistrement_hebergeur` | char(13) | oui | — | numéro d'enregistrement à 13 chiffres d'un meublé de tourisme ou d'une chambre d'hôtes (Saint-Barthélemy, Saint-Pierre-et-Miquelon) |
| `email` | varchar(150) | oui | — |  |
| `telephone` | varchar(30) | oui | — |  |
| `exploitation` | varchar(20) | non | propre | « Exploitation du fonds » : propre (« En propre »), location_gerance (« Location-gérance », mention « Locataire-gérant ») ou gerance_mandat (« Gérance-mandat », mention « Gérant-mandataire ») ; imprimée après l'adresse, sur les seuls documents de l'établissement, figée à l'émission (`documents-de-vente.md`, « Identité imprimée ») |
| `references_acheteur` | json | oui | — |  |
| `est_etablissement_principal` | boolean | non | false | vue de la société : dit quel est l'établissement principal, donc qu'il en existe d'autres ; ne sort qu'au propriétaire et à l'administrateur de tous les établissements, vide pour tout autre compte |
| `statut` | varchar(20) | non | actif |  |
| `motif_fermeture` | varchar(30) | oui | — |  |
| `suspendu_le` | timestamptz | oui | — |  |
| `siret_libere_le` | timestamptz | oui | — |  |
| `prix_vente_automatique` | boolean | non | false |  |
| `bareme_prix_vente` | json | non | — |  |
| `relances_automatiques` | boolean | non | false |  |
| `delais_relance` | json | non | — |  |
| `relancer_aussi_les_particuliers` | boolean | non | false |  |
| `delai_paiement_jours` | smallint | non | 30 |  |
| `mention_penalites_retard` | varchar(500) | non | — |  |
| `mention_indemnite_recouvrement` | varchar(500) | non | — |  |
| `mention_escompte` | varchar(500) | non | — |  |
| `depannage_a_domicile` | boolean | non | false |  |
| `prix_du_devis_de_depannage` | bigint | oui | — | centimes ; était decimal(10,2) |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités :
  - (uuid)
  - (societe_id, code)
  - (societe_id, id)
  - etablissements_un_principal_par_societe : (societe_id) où est_etablissement_principal
  - etablissements_siret_par_societe : (societe_id, siret) où siret_libere_le IS NULL
- Clés étrangères :
  - societe_id → societes (id)
- Contraintes :
  - `etablissements_prix_du_devis_de_depannage` : `prix_du_devis_de_depannage IS NULL OR prix_du_devis_de_depannage > 0`
  - `etablissements_delai_paiement_jours_de_0_a_60` : `delai_paiement_jours BETWEEN 0 AND 60`
  - `etablissements_nom_non_vide` : `nom ~ '\S'`
  - `etablissements_code_forme` : `code ~ '^[A-Z0-9]{2,10}$'`
  - `etablissements_siret_forme` : `siret ~ '^[0-9]{14}$'`
  - `etablissements_code_postal_forme` : `code_postal IS NULL OR code_postal ~ '^[0-9]{5}$'`
  - `etablissements_code_commune_forme` : `code_commune IS NULL OR code_commune ~ '^([0-9]{5}|2[AB][0-9]{3})$'`
  - `etablissements_ville_non_vide` : `ville IS NULL OR ville ~ '\S'`
  - `etablissements_mentions_non_vides` : `mention_penalites_retard ~ '\S' AND mention_indemnite_recouvrement ~ '\S' AND mention_escompte ~ '\S'`
  - `etablissements_territoire_connu` : `territoire IN ('metropole', 'corse', 'guadeloupe', 'martinique', 'reunion', 'guyane', 'mayotte', 'saint_martin', 'saint_barthelemy', 'saint_pierre_et_miquelon')`
  - `etablissements_code_activite_et_nomenclature` : `num_nonnulls(code_activite, nomenclature_activite) <> 1 AND (nomenclature_activite IS NULL OR nomenclature_activite IN ('naf_rev2', 'naf_2025'))`
  - `etablissements_occasion_avec_articles` : `NOT objets_occasion OR revente_articles`
  - `etablissements_numero_enregistrement_a_13_chiffres` : `numero_enregistrement_hebergeur IS NULL OR numero_enregistrement_hebergeur ~ '^[0-9]{13}$'`
  - `etablissements_statut_connu` : `statut IN ('actif', 'suspendu', 'ferme')`
  - `etablissements_motif_fermeture_connu` : `motif_fermeture IS NULL OR motif_fermeture IN ('temporaire', 'cessation', 'cession')`
  - `etablissements_adresse_en_diffusion_partielle` : `NOT diffusion_partielle OR (adresse IS NOT NULL AND adresse ~ '\S' AND code_postal IS NOT NULL)`
  - `etablissements_exploitation_connue` : `exploitation IN ('propre', 'location_gerance', 'gerance_mandat')`
- Déclencheurs :
  - `etablissements_sans_suppression_delete`
  - `etablissements_sans_suppression_truncate`
  - `etablissements_siret_libere_le_figee`
  - `etablissements_territoire_figee`
  - `etablissements_activite_gardee_par_ses_documents`
  - `etablissements_activites_gardees_par_les_autorisations`
  - `etablissements_siret_du_siren`
  - `etablissements_delais_relance_forme`
  - `etablissements_ferme_en_lecture_seule`
  - `etablissements_cede_ne_se_rouvre_pas`
  - `etablissements_adresse_du_repertoire`
- Ce que font ses déclencheurs :
  - `etablissements_territoire_figee` : une fois posé, le territoire se remplace par un autre, jamais par vide, tant que l'établissement n'a aucune ligne de sequences_documents d'un autre type que produit (aucun document numéroté : procédure de l'éditeur), puis ne change plus.
  - `etablissements_activite_gardee_par_ses_documents` : refuse de décocher une activité dont dépend un document de l'établissement ; il ne lit encore aucune table, chaque module lui ajoutant celles qu'il met en service (« Revente d'articles » au module 5, « Restauration » au module 6, « Hébergement », « Chantiers » et « Location » au module 8, « Objets d'occasion » au module 12).
  - `etablissements_activites_gardees_par_les_autorisations` : refuse de décocher « Revente d'articles » tant qu'une affectation à cet établissement porte une autorisation de la famille articles, ou qu'une affectation à tous les établissements en porte une sans qu'un autre établissement de la société coche « Revente d'articles », et refuse de même de décocher « Objets d'occasion » tant que livre_police.inscrire est ainsi cochée.
  - `etablissements_siret_du_siren` : refuse, à l'insertion comme à la modification, un SIRET qui ne commence pas par le SIREN de la société de l'établissement ; une société absente est refusée par la clé societe_id.
  - `etablissements_delais_relance_forme` : refuse des délais de relance (delais_relance) qui ne sont pas une liste de 1 à 5 nombres entiers de jours, chacun de 1 à 365 et plus grand que le précédent.
  - `etablissements_ferme_en_lecture_seule` : refuse toute modification d'un établissement fermé (statut ferme avant l'écriture), hors sa réouverture, qui ne change que statut (vers actif), motif_fermeture, etablissement_verifie_le (la réouverture relit l'établissement au répertoire Sirene) et updated_at ; resté fermé, il ne change que pour passer motif_fermeture à cession, poser siret_libere_le, décocher « Je vends moi-même ici » (proprietaire_vend, de vrai à faux) et écrire updated_at.
  - `etablissements_cede_ne_se_rouvre_pas` : refuse qu'un établissement fermé pour une cession (motif_fermeture cession avant l'écriture) change de statut ou de motif : il ne se rouvre jamais.
  - `etablissements_adresse_du_repertoire` : refuse tout changement de l'adresse, du complément, du code postal, de la commune (code_commune) et de la ville, sauf dans l'écriture qui change son SIRET (déménagement, contrôlé au répertoire Sirene) ; pour un établissement en diffusion partielle (diffusion_partielle avant l'écriture), dont le répertoire ne diffuse que la commune, l'adresse, le complément et le code postal se changent aussi sans changer de SIRET, jamais la commune ni la ville.
- Un établissement en diffusion partielle a toujours sa voie (adresse, non vide) et son code postal, tapés à la création et gardés sur sa fiche, que le répertoire Sirene ne diffuse pas ; son complément reste facultatif (etablissements_adresse_en_diffusion_partielle, décision R5 de cahier/4).
- Les formes du nom, du code, du SIRET, du code postal, de la commune, de la ville et des mentions sont celles que les gestes contrôlent avant d'écrire (le code en majuscules, la commune de cinq chiffres ou 2A, 2B suivi de trois chiffres) : la base les tient aussi, un texte fait seulement d'espaces étant vide. La ville reste facultative en base, pour les établissements que charge la procédure de l'éditeur ; le geste de création l'exige. La longueur de l'adresse et du complément est celle de leur type varchar(255).
- Le délai de paiement est de 0 à 60 jours après la date d'émission de la facture (plafond de l'article L441-10 du code de commerce), 30 jours par défaut.
- Le territoire fixe le calendrier, la taxe et les taux de l'établissement, la Corse à part de la métropole pour ses taux ; un déménagement qui change de territoire passe par un nouvel établissement.
- L'adresse, le complément, le code postal, la commune, la ville, le code d'activité et sa nomenclature, et la diffusion partielle sont ceux que le répertoire Sirene donne au SIRET saisi, lus par le serveur avant l'écriture, une fois passés les contrôles de PILIQI (autorisation, forme du SIRET, SIREN de la société, SIRET pris ou réservé, société, nom, code, mot de passe), et montrés en lecture seule à la création comme sur la fiche (décision du 8 décembre 2026) : aucun ne se reçoit de l'écran, pas même une entrée du répertoire, refusée comme une saisie forgée, et aucun geste ne les change, hors la voie, le complément et le code postal d'un établissement en diffusion partielle (diffusion_partielle), que le répertoire ne diffuse pas : ils se tapent à la création et se modifient ensuite, le code postal dans le territoire de la commune du répertoire ; sa commune et sa ville viennent du répertoire et ne changent qu'avec son SIRET. Un SIRET inconnu ou fermé au répertoire ne se crée pas et ne se rouvre pas : la réouverture relit le répertoire, après les mêmes contrôles (autorisation, mot de passe, établissement, société) ; etablissement_verifie_le garde l'instant de la dernière lecture. À la création, le territoire se lit à la commune du répertoire, à défaut à son code postal, la commune et le code postal sont du même territoire, et la commune se garde (code_commune). Un déménagement passe par un changement de SIRET, contrôlé au répertoire.
- Le code se choisit et se change seulement par le propriétaire ou un administrateur autorisé ayant accès à tous les établissements : l'unicité (societe_id, code) ne se révèle jamais à qui ne les voit pas tous.
- Les activités se cochent à la création de l'établissement, puis par le propriétaire ou un administrateur autorisé à créer les établissements ; l'action qui décoche une activité retire d'abord, dans la même transaction, les autorisations qui n'y ont plus de sens.
- proprietaire_vend : la base refuse toute vente et tout encaissement du propriétaire dans un établissement où elle n'est pas cochée au moment de la vente (garde_vente_*, module 6) ; elle se décoche quand la caisse du propriétaire y est fermée, et la transmission de la propriété la décoche partout.
- Un cabinet d'expertise comptable a ses établissements, comme toute société, et y facture ses honoraires (`honoraires_a_facturer`, module 17) : la garde etablissements_jamais_dans_un_cabinet disparaît (écart 1).
- Étude de la partie 1 (D1.1) : `exploitation` se règle sur la fiche de l'établissement, par le propriétaire ou un administrateur autorisé à gérer les établissements, pour ceux de sa portée, jamais par un responsable, chaque changement au journal d'audit ; un établissement fermé ne la change plus (etablissements_ferme_en_lecture_seule). La mention entre dans l'identité figée de chaque document de cet établissement seul (pour un devis, `emetteur_fige`), jamais relue après l'émission ; elle ne dit rien des autres établissements.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'etablissements' where not exists (select 1 from pg_constraint c where c.conrelid = 'etablissements'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
```

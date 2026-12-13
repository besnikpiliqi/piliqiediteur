# `factures_editeur`

- Partie : [1 · Socle : sociétés, établissements, comptes](partie-01-socle.md)
- Niveau : Société
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : étude de la partie 24 : les factures et avoirs que l'éditeur adresse à une société, émis le 1er du mois pour le mois écoulé, numérotés dans sa série, leur client figé, leur échéance, leur reste dû et leur transmission par la plateforme de l'éditeur ; gardés dix ans, même après « Effacer maintenant » ; ne se crée qu'avec l'accord de l'éditeur sur Q24.1, Q24.4 et Q24.5, ouvertes (D1, D2, D3, D7, Q24.13 a, M24.41, M24.42 ; `factures_editeur` du plan, corrigée : taux et territoire ligne par ligne, pénalités à trois fois le taux d'intérêt légal)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : FactureEditeur · BelongsToSociete
- État : nouvelle
- Source : `abonnements.md`, « Factures de PILIQI », « Paiement », « Impayé » ; `caisse-et-clotures.md`, « Seules s'effacent » ; `cahier/4`, R400 à R402 et R406 ; étude de la partie 24 (D1, D2, D3, D7, Q24.13 a, M24.41, M24.42)
- Rôle : Chaque facture et chaque avoir de PILIQI adressés à une société : pièces de l'éditeur, faites une seule fois et jamais recalculées ; la société les lit dans « Factures de PILIQI ».

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique : désigne la pièce dans « Factures de PILIQI », son PDF, « Régler maintenant » et chaque notification du prestataire |
| `societe_id` | bigint | non | — | société destinataire |
| `nature` | varchar(10) | non | — | facture ou avoir |
| `facture_corrigee_id` | bigint | oui | — | pour un avoir : la facture qu'il corrige |
| `numero_dans_la_serie` | integer | non | — | numéro continu dans la série de la société |
| `numero` | varchar(30) | non | — | numéro imprimé : code de la série, tiret, numéro sur six chiffres au moins (« K7Q2XD9M4PTH8WRC-000012 ») |
| `mois` | date | non | — | premier jour du mois civil facturé ; pour un avoir, celui de la facture corrigée |
| `emise_le` | timestamptz | non | — | instant de l'émission |
| `client_denomination` | varchar(255) | non | — | dénomination de la société, figée à l'émission |
| `client_siren` | char(9) | non | — | SIREN de la société, figé |
| `client_adresse` | text | non | — | adresse de facturation (siège), figée |
| `client_numero_tva` | varchar(20) | oui | — | numéro de TVA intracommunautaire de la société, figé, s'il existe |
| `total_ht` | bigint | non | — | centimes : somme des lignes, négative pour un avoir |
| `total_tva` | bigint | non | — | centimes : somme de la TVA des lignes |
| `total_ttc` | bigint | non | — | centimes : total HT plus TVA |
| `echeance_le` | date | oui | — | pour une facture : le 15 du mois de l'émission, reporté pour garder quatorze jours calendaires après l'envoi |
| `moyen_prevu` | varchar(20) | oui | — | pour une facture : prelevement_sepa, carte ou virement, d'après le moyen actif à l'émission |
| `moyen_paiement_id` | bigint | oui | — | le moyen actif à l'émission, imprimé masqué |
| `envoyee_le` | timestamptz | oui | — | instant de l'envoi de l'e-mail qui porte la facture et vaut notification préalable |
| `reste_du` | bigint | non | — | centimes : pour une facture, ce qui reste à payer ; pour un avoir, le crédit non encore imputé ni remboursé ; écrit dans la transaction de chaque paiement, retour, avoir ou imputation, jamais recompté |
| `pdf_chemin` | varchar(255) | non | — | chemin du PDF dans le stockage de l'éditeur |
| `pdf_empreinte` | char(64) | non | — | empreinte SHA-256 du PDF |
| `transmission` | varchar(20) | non | 'a_deposer' | a_deposer, deposee, rejetee ou pdf_seul (société dont aucun établissement n'est dans un territoire de la TVA) |
| `reference_plateforme` | varchar(100) | oui | — | référence du dépôt sur la plateforme agréée de l'éditeur |
| `deposee_le` | timestamptz | oui | — | instant du dépôt |
| `statut_plateforme` | varchar(30) | oui | — | dernier statut du cycle de vie reçu de la plateforme |
| `statut_plateforme_le` | timestamptz | oui | — | instant de ce statut |
| `conservee_jusqu_au` | date | non | — | dix ans après la fin de l'exercice de l'éditeur où la pièce est née |
| `created_at` | timestamptz | non | — | instant de l'inscription |
| `updated_at` | timestamptz | oui | — | instant de la dernière modification |

- Unicités : 
  - (uuid)
  - (societe_id, id)
  - (societe_id, numero_dans_la_serie)
  - factures_editeur_une_par_mois : (societe_id, mois) où nature = 'facture'
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, facture_corrigee_id) → factures_editeur (societe_id, id)
  - (societe_id, moyen_paiement_id) → moyens_paiement_abonnement (societe_id, id)
- Contraintes : 
  - `factures_editeur_nature_connue` : `nature IN ('facture', 'avoir')`
  - `factures_editeur_avoir_cite_sa_facture` : `(nature = 'avoir') = (facture_corrigee_id IS NOT NULL)`
  - `factures_editeur_totaux_justes` : `total_ttc = total_ht + total_tva AND ((nature = 'facture' AND total_ht > 0 AND total_tva >= 0) OR (nature = 'avoir' AND total_ht < 0 AND total_tva <= 0))`
  - `factures_editeur_reste_du_borne` : `reste_du >= 0 AND reste_du <= abs(total_ttc)`
  - `factures_editeur_echeance_d_une_facture` : `(nature = 'facture') = (echeance_le IS NOT NULL) AND (nature = 'facture') = (moyen_prevu IS NOT NULL) AND (echeance_le IS NULL OR echeance_le <= (emise_le AT TIME ZONE 'Europe/Paris')::date + 60)`
  - `factures_editeur_moyen_connu` : `moyen_prevu IS NULL OR moyen_prevu IN ('prelevement_sepa', 'carte', 'virement')`
  - `factures_editeur_mois_premier_jour` : `extract(day from mois) = 1`
  - `factures_editeur_numero_lisible` : `numero ~ '^[2-9A-HJ-NP-Z]{16}-[0-9]{6,}$' AND numero_dans_la_serie > 0`
  - `factures_editeur_siren_lisible` : `client_siren ~ '^[0-9]{9}$'`
  - `factures_editeur_transmission_connue` : `transmission IN ('a_deposer', 'deposee', 'rejetee', 'pdf_seul') AND (transmission = 'deposee') = (deposee_le IS NOT NULL AND reference_plateforme IS NOT NULL)`
  - `factures_editeur_empreinte_lisible` : `pdf_empreinte ~ '^[0-9a-f]{64}$'`
- Déclencheurs : 
  - `factures_editeur_effacement_apres_expiration_delete`
  - `factures_editeur_effacement_apres_expiration_truncate`
  - `factures_editeur_emise_figee`
  - `factures_editeur_numero_continu`
  - `factures_editeur_reste_du_par_ses_mouvements`
  - `factures_editeur_totaux_par_ses_lignes`
  - `factures_editeur_societe_validee`
- Ce que font ses déclencheurs : 
  - `factures_editeur_effacement_apres_expiration_delete` : laisse effacer une pièce dont `conservee_jusqu_au` est passée, avec ses lignes, ses paiements et ses relances, par la fonction unique des effacements, une société à la fois ; refuse toute autre suppression, même après « Effacer maintenant ».
  - `factures_editeur_effacement_apres_expiration_truncate` : refuse tout `TRUNCATE`.
  - `factures_editeur_emise_figee` : après l'insertion, refuse toute modification, sauf `reste_du`, `envoyee_le` (posée une fois), les colonnes de la transmission et `updated_at` ; une facture émise ne change jamais, elle se corrige par un avoir.
  - `factures_editeur_numero_continu` : à l'insertion, verrouille la série de la société, refuse un `numero_dans_la_serie` qui n'est pas son `dernier_numero + 1` ou un `numero` qui n'est pas son code suivi de ce numéro, et écrit le nouveau dernier numéro dans la même transaction.
  - `factures_editeur_reste_du_par_ses_mouvements` : différé à la fin de la transaction, refuse un `reste_du` qui n'est pas, pour une facture, le total TTC moins ses paiements et ses imputations, plus ses retours, moins les avoirs qui la corrigent, et, pour un avoir, son montant moins ce qui en est imputé ou remboursé.
  - `factures_editeur_totaux_par_ses_lignes` : différé à la fin de la transaction qui l'émet, refuse une pièce sans ligne ou dont les totaux ne sont pas la somme de ses lignes.
  - `factures_editeur_societe_validee` : refuse une facture d'une société jamais validée, un avoir dont la facture corrigée n'est pas une facture de la même société, et un avoir qui porterait le reste dû de sa facture sous zéro sans laisser son excédent en crédit.
- Index : (societe_id, emise_le) pour « Factures de PILIQI », 25 par page ; partiel (societe_id) des seules pièces dont `reste_du` n'est pas nul, pour le reste dû, le bandeau et l'« À faire » ; partiel (echeance_le) des seules factures dont `reste_du` n'est pas nul, pour la tâche quotidienne des relances (`developpement.md`, « Abonnements »).
- La pièce n'est ni un document de vente de la société ni une pièce de sa caisse : aucune séquence d'un établissement, aucun journal d'un établissement ne la voit ; la société la reçoit aussi dans « À attribuer » par la plateforme et l'importe en charge de « Toute la société » (`facture-electronique.md`).
- Dans « À attribuer », la facture de PILIQI reçue par la plateforme ne se montre et ne s'importe que par le propriétaire et l'administrateur qui a accès à tous les établissements ; importée en charge de « Toute la société », sa pièce ne se lit que par qui voit tous les établissements, le cabinet lié et l'expert-comptable déclaré compris (`abonnements.md`, « Qui voit quoi »).
- Les mentions qui ne sont pas des colonnes (identité et numéro de TVA de l'éditeur, catégorie « Prestations de services », pénalités à trois fois le taux d'intérêt légal, indemnité de 40 €, absence d'escompte, RUM et identifiant créancier SEPA) s'impriment au PDF d'après les réglages de l'éditeur en vigueur à l'émission, et le PDF est gardé avec son empreinte.
- Chaque paiement fait transmettre, par la plateforme de l'éditeur, le statut « Encaissée » de la facture (`paiements_factures_editeur`, `encaissee_transmise_le`) ; le dépôt et chaque statut reçu s'inscrivent au journal des interfaces de la société (interface `pdp_editeur`).
- Pièces de l'éditeur : elles survivent à « Effacer maintenant » et à l'effacement de la société, qui garde sa ligne et son SIREN ; le client figé suffit au PDF (`caisse-et-clotures.md`, « Seules s'effacent » ; `donnees-personnelles.md`, « Départ »).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'factures_editeur' where not exists (select 1 from pg_constraint c where c.conrelid = 'factures_editeur'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Facture corrigée dans la société de la ligne
select t.id from factures_editeur t join factures_editeur r on r.id = t.facture_corrigee_id where r.societe_id <> t.societe_id or r.nature <> 'facture';
-- Moyen de paiement dans la société de la ligne
select t.id from factures_editeur t join moyens_paiement_abonnement r on r.id = t.moyen_paiement_id where r.societe_id <> t.societe_id;
-- SIREN figé d'une autre entreprise
select t.id from factures_editeur t join societes s on s.id = t.societe_id where t.client_siren <> s.siren;
-- Facture d'une société jamais validée
select t.id from factures_editeur t join societes s on s.id = t.societe_id where s.validee_le is null;
```

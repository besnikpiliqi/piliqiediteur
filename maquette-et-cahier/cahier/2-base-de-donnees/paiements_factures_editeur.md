# `paiements_factures_editeur`

- Partie : [1 · Socle : sociétés, établissements, comptes](partie-01-socle.md)
- Niveau : Société
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : étude de la partie 24 : chaque paiement, retour, imputation d'un avoir et remboursement d'un crédit d'une facture ou d'un avoir de PILIQI ; un retour ne supprime jamais le paiement ; l'identifiant de l'événement du prestataire sert de jeton ; ne se crée qu'avec l'accord de l'éditeur sur Q24.1, Q24.4 et Q24.5, ouvertes (D4, Q24.13 a, M24.42 ; `paiements_factures_editeur` du plan)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : PaiementFactureEditeur · BelongsToSociete
- État : nouvelle
- Source : `abonnements.md`, « Paiement », « Factures de PILIQI » (avoir, exigibilité) ; `paiements-et-avoirs.md`, « Demandes répétées » ; `cahier/4`, R401 et R403 ; étude de la partie 24 (D4, Q24.13 a, M24.42)
- Rôle : Les mouvements qui font le reste dû d'une pièce de PILIQI, en ajout seul.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique : désigne le mouvement dans « Factures de PILIQI » |
| `societe_id` | bigint | non | — | société de la pièce |
| `facture_editeur_id` | bigint | non | — | la facture payée, ou l'avoir remboursé |
| `sens` | varchar(20) | non | — | paiement, retour, imputation (crédit d'un avoir imputé sur la facture) ou remboursement (crédit d'un avoir remboursé par l'éditeur) |
| `moyen` | varchar(20) | non | — | prelevement_sepa, carte, virement ou avoir |
| `moyen_paiement_id` | bigint | oui | — | le mandat ou la carte du paiement |
| `avoir_id` | bigint | oui | — | pour une imputation : l'avoir dont le crédit est imputé |
| `paiement_retourne_id` | bigint | oui | — | pour un retour : le paiement qui revient |
| `motif_retour` | varchar(30) | oui | — | rejet, refus_carte, remboursement_huit_semaines ou contestation |
| `montant` | bigint | non | — | centimes, toujours positif |
| `fonds_disponibles_le` | date | non | — | date où les fonds sont à la disposition de l'éditeur, ou date du retour, de l'imputation ou du remboursement |
| `evenement_prestataire` | varchar(100) | oui | — | identifiant de l'événement de la notification du prestataire : le jeton du mouvement |
| `reference_prestataire` | varchar(100) | oui | — | référence du paiement chez le prestataire, ou du virement reçu |
| `encaissee_transmise_le` | timestamptz | oui | — | instant où la plateforme de l'éditeur a reçu le statut « Encaissée » de ce paiement |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (uuid)
  - (societe_id, id)
  - paiements_factures_editeur_un_par_evenement : (societe_id, evenement_prestataire) où evenement_prestataire IS NOT NULL
  - paiements_factures_editeur_un_retour : (paiement_retourne_id) où paiement_retourne_id IS NOT NULL
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, facture_editeur_id) → factures_editeur (societe_id, id)
  - (societe_id, moyen_paiement_id) → moyens_paiement_abonnement (societe_id, id)
  - (societe_id, avoir_id) → factures_editeur (societe_id, id)
  - (societe_id, paiement_retourne_id) → paiements_factures_editeur (societe_id, id)
- Contraintes : 
  - `paiements_factures_editeur_sens_connu` : `sens IN ('paiement', 'retour', 'imputation', 'remboursement')`
  - `paiements_factures_editeur_moyen_connu` : `moyen IN ('prelevement_sepa', 'carte', 'virement', 'avoir') AND (moyen = 'avoir') = (sens = 'imputation') AND (sens = 'imputation') = (avoir_id IS NOT NULL)`
  - `paiements_factures_editeur_retour_complet` : `(sens = 'retour') = (paiement_retourne_id IS NOT NULL) AND (sens = 'retour') = (motif_retour IS NOT NULL) AND (motif_retour IS NULL OR motif_retour IN ('rejet', 'refus_carte', 'remboursement_huit_semaines', 'contestation'))`
  - `paiements_factures_editeur_montant_positif` : `montant > 0`
  - `paiements_factures_editeur_encaissee_d_un_paiement` : `encaissee_transmise_le IS NULL OR sens = 'paiement'`
- Déclencheurs : 
  - `paiements_factures_editeur_effacement_avec_sa_piece_delete`
  - `paiements_factures_editeur_effacement_avec_sa_piece_truncate`
  - `paiements_factures_editeur_figes`
  - `paiements_factures_editeur_reste_du`
- Ce que font ses déclencheurs : 
  - `paiements_factures_editeur_effacement_avec_sa_piece_delete` : laisse effacer un mouvement seulement avec sa pièce, quand la `conservee_jusqu_au` de sa pièce est passée ; refuse toute autre suppression.
  - `paiements_factures_editeur_effacement_avec_sa_piece_truncate` : refuse tout `TRUNCATE`.
  - `paiements_factures_editeur_figes` : refuse toute modification, sauf la pose unique de `encaissee_transmise_le`.
  - `paiements_factures_editeur_reste_du` : dans la même transaction, écrit le `reste_du` de la pièce et, pour une imputation, celui de l'avoir ; refuse un paiement ou une imputation au-delà du reste dû d'une facture, un retour d'un autre mouvement qu'un paiement de la même pièce ou d'un montant plus grand, une imputation d'un avoir d'une autre facture que la suivante de la société ou au-delà de son crédit, un remboursement ailleurs que sur un avoir ; un retour d'une facture dont la société a été suspendue pour impayé puis levée la laisse due, sans rien lever ni suspendre.
- Index : (societe_id, facture_editeur_id) pour le détail d'une pièce.
- Le paiement s'enregistre à la notification signée de sa réussite, reçue, vérifiée et rangée sans attendre, puis traitée en tâche de fond dans le contexte de la société de la pièce désignée par son uuid ; une notification rejouée retrouve son mouvement par paiements_factures_editeur_un_par_evenement et ne l'écrit pas deux fois (`abonnements.md`, « Lectures permises hors portée »).
- Un virement reçu s'enregistre par l'éditeur, avec la référence du virement comme jeton ; la société ne déclare jamais elle-même un paiement.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'paiements_factures_editeur' where not exists (select 1 from pg_constraint c where c.conrelid = 'paiements_factures_editeur'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Pièce dans la société de la ligne
select t.id from paiements_factures_editeur t join factures_editeur r on r.id = t.facture_editeur_id where r.societe_id <> t.societe_id;
-- Avoir dans la société de la ligne
select t.id from paiements_factures_editeur t join factures_editeur r on r.id = t.avoir_id where r.societe_id <> t.societe_id or r.nature <> 'avoir';
-- Moyen de paiement dans la société de la ligne
select t.id from paiements_factures_editeur t join moyens_paiement_abonnement r on r.id = t.moyen_paiement_id where r.societe_id <> t.societe_id;
-- Paiement retourné dans la même pièce
select t.id from paiements_factures_editeur t join paiements_factures_editeur r on r.id = t.paiement_retourne_id where r.societe_id <> t.societe_id or r.facture_editeur_id <> t.facture_editeur_id or r.sens <> 'paiement';
```

# `ca3_societe`

- Partie : [10 · Charges et TVA](partie-10-charges-et-tva.md)
- Niveau : Société
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : `charges-et-tva.md` (CA3 notée) ; troisième contrôle du plan comptable, B1

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : Ca3Societe · BelongsToSociete
- État : nouvelle
- Source : `charges-et-tva.md` (CA3 notée) ; troisième contrôle du plan comptable, B1 ; voir aussi `charges-et-tva.md`, « Report du crédit de TVA », `tva-exigible-et-regimes.md`, « TVA d'une période », « Régime simplifié agricole » et « Fin du régime simplifié », et le plan, module 10 (LP-64) et module 11, seconde partie (écriture de liquidation)
- Rôle : Une déclaration de TVA que la société a déposée hors de PILIQI et qu'elle note : une CA3, la déclaration annuelle du régime simplifié agricole (CA12A), la dernière CA12 (2026) ou la dernière CA12E ; en ajout seul, une erreur se corrigeant par une nouvelle note de la même période, avec un motif, la note que nulle autre ne remplace valant. Elle déclare la période (`TvaDeLaPeriode`), ancre la chaîne du crédit par sa ligne 27 et génère l'écriture de liquidation du journal `TV`.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | désigne la ligne hors de la base (jamais son id) |
| `societe_id` | bigint | non | — | société de la ligne |
| `formulaire` | varchar(10) | non | — | ca3 (3310-CA3), ca12a (3517-AGR-SD, régime simplifié agricole), ca12 (dernière CA12, celle de 2026) ou ca12e (dernière CA12E, exercice ouvert en 2026 et clos entre janvier et novembre 2027) |
| `cadence` | varchar(15) | non | — | mensuelle ou trimestrielle pour une CA3, selon le rythme de la société pour la période ; annuelle pour les trois autres formulaires |
| `periode_debut` | date | non | — | premier jour de la période déclarée (mois, trimestre civil, année ou exercice) |
| `periode_fin` | date | non | — | dernier jour de la période déclarée |
| `ligne_27` | bigint | non | 0 | centimes, en euros entiers : crédit à reporter (ligne 27 de la CA3 ; excédent de la déclaration annuelle), qui ancre la chaîne du crédit |
| `tva_nette_due` | bigint | non | 0 | centimes, en euros entiers : TVA nette due (ligne 28 de la CA3 ; solde à payer de la déclaration annuelle) |
| `acomptes_imputes` | bigint | non | 0 | centimes, en euros entiers : acomptes imputés sur une déclaration annuelle (`44581` crédit dans son écriture de liquidation) ; 0 pour une CA3 |
| `depose_le` | date | non | — | date du dépôt, celle de l'accusé de la DGFiP ; `EcritureDate` de l'écriture de liquidation |
| `accuse_chemin` | varchar(255) | non | — | accusé de réception de la DGFiP, en pièce jointe, gardé dans la société |
| `accuse_taille` | bigint | non | — | octets |
| `accuse_empreinte` | char(64) | non | — | SHA-256 du fichier |
| `remplace_id` | bigint | oui | — | note de la même période que celle-ci corrige ; vide pour la première note d'une période |
| `motif` | text | oui | — | motif de la correction, exigé quand `remplace_id` est posé |
| `saisi_par` | bigint | non | — | compte qui note : le propriétaire ou l'expert-comptable déclaré qui voit la TVA de la société |
| `saisi_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `saisi_comme` | varchar(20) | non | — | proprietaire ou expert_comptable |
| `created_at` | timestamptz | non | — | instant de la note ; `ValidDate` de l'écriture de liquidation |

- Unicités : 
  - (uuid)
  - (societe_id, id)
  - ca3_societe_une_correction : (societe_id, remplace_id) où remplace_id IS NOT NULL
  - ca3_societe_une_premiere_note : (societe_id, formulaire, periode_debut) où remplace_id IS NULL
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, remplace_id) → ca3_societe (societe_id, id)
  - (societe_id, saisi_par) → users (societe_id, id)
- Contraintes : 
  - `ca3_societe_formulaire_connu` : `formulaire IN ('ca3', 'ca12a', 'ca12', 'ca12e')`
  - `ca3_societe_cadence_de_son_formulaire` : `cadence IN ('mensuelle', 'trimestrielle', 'annuelle') AND (formulaire = 'ca3') = (cadence <> 'annuelle')`
  - `ca3_societe_periode_dans_l_ordre` : `periode_debut < periode_fin AND depose_le > periode_fin`
  - `ca3_societe_derniere_ca12` : `(formulaire <> 'ca12' OR (periode_debut = '2026-01-01' AND periode_fin = '2026-12-31')) AND (formulaire <> 'ca12e' OR (periode_debut BETWEEN '2026-01-02' AND '2026-12-31' AND periode_fin BETWEEN '2027-01-01' AND '2027-11-30'))`
  - `ca3_societe_montants` : `ligne_27 >= 0 AND tva_nette_due >= 0 AND acomptes_imputes >= 0 AND (ligne_27 = 0 OR tva_nette_due = 0) AND (acomptes_imputes = 0 OR formulaire <> 'ca3')`
  - `ca3_societe_accuse_joint` : `accuse_taille > 0 AND accuse_empreinte ~ '^[0-9a-f]{64}$' AND accuse_chemin ~ '\S'`
  - `ca3_societe_correction_motivee` : `(remplace_id IS NULL) = (motif IS NULL) AND (motif IS NULL OR motif ~ '\S')`
  - `ca3_societe_auteur_connu` : `saisi_comme IN ('proprietaire', 'expert_comptable')`
- Déclencheurs : 
  - `ca3_societe_ajout_seul_delete`
  - `ca3_societe_ajout_seul_update`
  - `ca3_societe_ajout_seul_truncate`
  - `ca3_societe_declaration_de_son_regime`
  - `ca3_societe_note_valable`
  - `ca3_societe_societe_active`
  - `ca3_societe_compte_qui_note`
- Ce que font ses déclencheurs : 
  - `ca3_societe_declaration_de_son_regime` : refuse une note d'une société sans établissement dans un territoire de la TVA ; refuse un formulaire que le régime de la société en vigueur pour la période (`regimes_tva_societe`) ne prévoit pas : une CA3 au réel normal seulement, mensuelle sur un mois civil au rythme mensuel, trimestrielle sur un trimestre civil au rythme trimestriel ; une CA12A au régime simplifié agricole seulement, sur l'année que fixe la règle (`tva-exigible-et-regimes.md`, relue au lot L35) ; une CA12 ou une CA12E pour la seule société que la fin du régime simplifié y soumet, la CA12E sur les dates de son exercice ouvert en 2026 (`exercices_comptables`, ou la date de clôture que PILIQI lui demande).
  - `ca3_societe_note_valable` : refuse `ligne_27`, `tva_nette_due` ou `acomptes_imputes` qui ne sont pas des euros entiers (multiples de 100 centimes) ; refuse une `depose_le` postérieure au jour de la note, au calendrier du siège ; refuse une correction dont la note remplacée n'est pas de la même société, du même formulaire et de la même période (`periode_debut` et `periode_fin`).
  - `ca3_societe_societe_active` : refuse toute note d'une société suspendue, résiliée, révoquée ou close (`societes.statut` autre que active, ou `close_le` posé), même pour une période antérieure à la suspension (`charges-et-tva.md`, « Société suspendue, résiliée, révoquée ou close »).
  - `ca3_societe_compte_qui_note` : refuse `saisi_par` qui n'est ni le propriétaire de la société (`saisi_comme` proprietaire), ni son expert-comptable déclaré non retiré qui voit la TVA de la société (`saisi_comme` expert_comptable) ; jamais un administrateur, un comptable, un vendeur, un observateur ni un compte d'un cabinet ; refuse toute note d'une société qui a un lien actif avec un cabinet, dont le cabinet prépare et télétransmet la CA3 (`charges-et-tva.md`, « Déclaration de TVA (CA3) »).
- Seules la ligne 27, la TVA nette due et, pour une déclaration annuelle, les acomptes imputés se notent, comme la règle les nomme : la borne de l'écart de la liquidation (0,50 € par ligne arrondie plus l'excédent de la taxe portée à la base × le taux) se calcule depuis `TvaDeLaPeriode` de la période, qui donne les lignes que la déclaration remplit et leurs bases.
- La dernière note d'une période est celle que nulle autre ne remplace ; deux corrections de la même note se refusent l'une l'autre (`ca3_societe_une_correction`), et une seconde première note de la même période aussi (`ca3_societe_une_premiere_note`).
- Chaque note garde son écriture de liquidation, générée et jamais recalculée (plan, module 11, seconde partie) ; une correction génère, à sa propre date, l'extourne de l'écriture de la note qu'elle remplace et sa propre écriture : un mois figé ne change jamais.
- La CA3 que le cabinet lié télétransmet n'est pas notée ici : son accusé et la déclaration reviennent dans la société en fichiers (`documents_remis`, natures declaration et accuse) ; sa copie dans cette table, avec ses montants, attend la réponse de l'éditeur (plan, partie 5, QE18).
- Chaque note porte son jeton de demande répétée, se fait avec la double authentification et s'inscrit au journal d'audit de la société, catégorie « opérations » ; LP-64 la lit dans l'espace de la société, par qui y voit la TVA de la société.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'ca3_societe' where not exists (select 1 from pg_constraint c where c.conrelid = 'ca3_societe'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from ca3_societe t join ca3_societe r on r.id = t.remplace_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from ca3_societe t join users u on u.id = t.saisi_par where u.societe_id <> t.societe_id;
-- Chaînes
-- ca3_societe : une correction est de la même période et du même formulaire que la note qu'elle remplace
select t.id from ca3_societe t join ca3_societe r on r.id = t.remplace_id where r.formulaire <> t.formulaire or r.periode_debut <> t.periode_debut or r.periode_fin <> t.periode_fin;
```

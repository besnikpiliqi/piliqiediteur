# `remboursements_signales`

- Partie : [6 · Caisse et ventes](partie-06-caisse-et-ventes.md)
- Niveau : Établissement
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : étude de la partie 23 : un remboursement que l'établissement a fait chez son prestataire, signalé par une notification ; il n'enregistre rien et prépare la note du remboursement de l'avoir ; ne se crée qu'avec l'accord de l'éditeur sur le prestataire (Q23.1, ouverte) (D3, M23.43)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : RemboursementSignale · BelongsToEtablissement
- État : nouvelle
- Source : `integrations-et-paiement-en-ligne.md`, « Après le paiement » ; `cahier/4`, R382 ; étude de la partie 23 (D3, M23.43)
- Rôle : Le remboursement d'un paiement en ligne fait par l'établissement chez son prestataire, que PILIQI ne déclenche jamais : il attend qu'un compte autorisé le note sur l'avoir de la facture.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique : désigne le remboursement dans la fiche de la facture et l'« À faire » |
| `etablissement_id` | bigint | non | — | établissement du paiement |
| `societe_id` | bigint | non | — | société de son établissement, que tient la clé (societe_id, etablissement_id) : elle lie chaque compte cité à cette société |
| `paiement_en_ligne_id` | bigint | non | — | passage reçu que le remboursement rend en tout ou en partie |
| `reference_chez_le_prestataire` | varchar(255) | non | — | référence du remboursement chez le prestataire ; unique dans l'établissement |
| `montant` | bigint | non | — | centimes remboursés |
| `rembourse_le` | timestamptz | non | — | instant du remboursement chez le prestataire |
| `signale_le` | timestamptz | non | — | instant de la notification |
| `avoir_id` | bigint | oui | — | avoir sur lequel le remboursement est noté |
| `note_le` | timestamptz | oui | — | instant de la note |
| `note_par` | bigint | oui | — | compte qui note le remboursement |
| `note_par_nom` | varchar(255) | oui | — | nom du compte, figé au moment de l'acte |
| `created_at` | timestamptz | non | — | instant de l'inscription |
| `updated_at` | timestamptz | oui | — | instant de la note |

- Unicités : 
  - (uuid)
  - (etablissement_id, id)
  - (etablissement_id, reference_chez_le_prestataire)
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (etablissement_id, paiement_en_ligne_id) → paiements_en_ligne (etablissement_id, id)
  - (etablissement_id, avoir_id) → avoirs (etablissement_id, id)
  - (societe_id, note_par) → users (societe_id, id)
- Contraintes : 
  - `remboursements_signales_montant_positif` : `montant > 0`
  - `remboursements_signales_note_complete` : `(note_le IS NULL) = (note_par IS NULL) AND (note_le IS NULL) = (avoir_id IS NULL) AND (note_par IS NULL) = (note_par_nom IS NULL)`
- Déclencheurs : 
  - `remboursements_signales_sans_suppression_delete`
  - `remboursements_signales_sans_suppression_truncate`
  - `remboursements_signales_champs_figes`
  - `remboursements_signales_avoir_de_la_facture`
- Ce que font ses déclencheurs : 
  - `remboursements_signales_sans_suppression_delete` et `remboursements_signales_sans_suppression_truncate` : refusent toute suppression et tout `TRUNCATE`.
  - `remboursements_signales_champs_figes` : refuse toute modification hors la note, posée une seule fois.
  - `remboursements_signales_avoir_de_la_facture` : refuse un avoir qui n'est pas un avoir émis de la facture du passage, et un `note_par` qui n'est pas autorisé à noter un remboursement dans cet établissement, ou qui est un membre d'un cabinet ou un expert-comptable déclaré.
- Index : partiel (etablissement_id, signale_le) des seuls remboursements non notés, pour la fiche de la facture et l'« À faire » (`developpement.md`, « Vitesse »).
- La note elle-même est le remboursement de l'avoir, opération de la caisse sécurisée avec son jeton (`paiements-et-avoirs.md`, « Retours et remboursements ») ; la table qui garde les remboursements notés d'un avoir n'est pas encore décrite dans ce dossier : la clé vers elle s'ajoute avec elle.
- La table ne se crée qu'avec l'accord de l'éditeur sur le prestataire (Q23.1, ouverte).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'remboursements_signales' where not exists (select 1 from pg_constraint c where c.conrelid = 'remboursements_signales'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Compte cité
select t.id from remboursements_signales t join users u on u.id = t.note_par where u.societe_id <> t.societe_id or u.role_societe in ('expert_comptable', 'membre_cabinet');
-- Compte cité : un membre l'est de cet établissement
select t.id from remboursements_signales t join affectations a on a.user_id = t.note_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from remboursements_signales t join paiements_en_ligne r on r.id = t.paiement_en_ligne_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from remboursements_signales t join avoirs r on r.id = t.avoir_id where r.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from remboursements_signales t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```

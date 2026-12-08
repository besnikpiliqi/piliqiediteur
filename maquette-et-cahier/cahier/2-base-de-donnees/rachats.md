# `rachats`

- Partie : [8 · Livre de police](partie-08-livre-de-police.md)
- Niveau : Établissement
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : Cahier, section 4.7 et partie 4 du 6 décembre 2026 ; S48, S85, S86, S123, S151 ; Q4 A

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : Rachat · BelongsToEtablissement
- État : nouvelle
- Source : Cahier, section 4.7 et partie 4 du 6 décembre 2026 ; S48, S85, S86, S123, S151 ; Q4 A
- Étude : à revoir après l'étude des points de loi S10 à S26
- Rôle : Une ligne du livre : le rachat d'un ou plusieurs objets à un vendeur, numéroté sans trou par établissement.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — | établissement de la ligne |
| `societe_id` | bigint | non | — | société de l'établissement, pour viser un fournisseur (S123) |
| `livre_id` | bigint | non | — | livre de l'établissement |
| `numero` | varchar(30) | non | — | numéro d'ordre, de la suite de l'établissement |
| `rachete_le` | timestamptz | non | — | date et heure du rachat |
| `vendeur_qualite` | varchar(20) | non | — | particulier ou professionnel |
| `vendeur_nom` | varchar(150) | oui | — | particulier : nom |
| `vendeur_prenoms` | varchar(150) | oui | — | particulier : prénoms |
| `vendeur_adresse` | varchar(255) | oui | — | particulier : domicile |
| `vendeur_code_postal` | varchar(10) | oui | — |  |
| `vendeur_ville` | varchar(100) | oui | — |  |
| `piece_nature` | varchar(30) | oui | — | nature de la pièce d'identité |
| `piece_numero` | varchar(50) | oui | — | son numéro |
| `piece_delivree_le` | date | oui | — | sa date de délivrance |
| `piece_autorite` | varchar(150) | oui | — | autorité qui l'a établie |
| `identite_effacee_le` | timestamptz | oui | — | effacement de l'identité au bout de dix ans (S22) |
| `fournisseur_id` | bigint | oui | — | professionnel : sa fiche dans la société |
| `ligne_achat_id` | bigint | oui | — | professionnel : la ligne « Lot d'occasion » de sa facture, saisie avant |
| `representant` | varchar(150) | oui | — | représentant présent, facultatif |
| `prix` | bigint | non | — | centimes (S151) |
| `mode_paiement` | varchar(20) | non | — | especes, virement, cheque |
| `inscrit_par` | bigint | non | — | compte qui a la case « Livre de police : inscrire un rachat » |
| `inscrit_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (etablissement_id, id)
  - (etablissement_id, numero)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (etablissement_id, livre_id) → livres_police (etablissement_id, id)
  - (societe_id, fournisseur_id) → fournisseurs (societe_id, id)
  - (etablissement_id, ligne_achat_id) → lignes_achat (etablissement_id, id)
  - (societe_id, inscrit_par) → users (societe_id, id)
- Contraintes : 
  - `rachats_qualite_connue` : `vendeur_qualite IN ('particulier', 'professionnel')`
  - `rachats_professionnel_par_sa_facture` : `(vendeur_qualite = 'professionnel') = (fournisseur_id IS NOT NULL AND ligne_achat_id IS NOT NULL)`
  - `rachats_vendeur_identifie` : `vendeur_qualite = 'professionnel' OR identite_effacee_le IS NOT NULL OR (vendeur_nom IS NOT NULL AND vendeur_prenoms IS NOT NULL AND vendeur_adresse IS NOT NULL AND piece_nature IS NOT NULL AND piece_numero IS NOT NULL AND piece_delivree_le IS NOT NULL AND piece_autorite IS NOT NULL)`
  - `rachats_mode_connu` : `mode_paiement IN ('especes', 'virement', 'cheque')`
  - `rachats_prix_positif` : `prix > 0`
  - `rachats_especes_plafond` : `mode_paiement <> 'especes' OR prix <= 100000`
- Déclencheurs : 
  - `rachats_ajout_seul_delete`
  - `rachats_ajout_seul_truncate`
  - `rachats_ajout_seul_update`
  - `rachats_lot_dans_son_total`
  - `rachats_especes_d_un_lot`
  - `rachats_livre_ouvert`
  - `rachats_vendeur_autorise`
  - `rachats_auteur_de_l_etablissement`
- rachats_lot_dans_son_total : la somme des prix des rachats d'une ligne de lot ne dépasse pas son total, en entiers (RG-OCC-02, S151).
- rachats_especes_d_un_lot : un lot de plus de 1 000 € ne se paie pas en espèces, même en partie, quel que soit le nombre de ses inscriptions (S25).
- rachats_ajout_seul_update laisse passer le seul effacement de l'identité au bout de dix ans (S22), qui s'ajoute à la liste fermée des effacements.
- Pièce d'identité exigée à chaque rachat (S21) ; seule la copie peut se compléter après, par une mention datée.
- S21, S22, S24 et S25 sont à revoir après l'étude des points de loi.
- Le rachat payé en espèces sort de la caisse de la personne qui l'inscrit (clotures_caisse_personnelles_rachats, Q4 A).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'rachats' where not exists (select 1 from pg_constraint c where c.conrelid = 'rachats'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Établissement dans la société de la ligne
select t.id from rachats t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from rachats t join livres_police r on r.id = t.livre_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from rachats t join fournisseurs r on r.id = t.fournisseur_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from rachats t join lignes_achat r on r.id = t.ligne_achat_id where r.etablissement_id <> t.etablissement_id;
-- Compte cité
select t.id from rachats t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.inscrit_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from rachats t join affectations a on a.user_id = t.inscrit_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
```

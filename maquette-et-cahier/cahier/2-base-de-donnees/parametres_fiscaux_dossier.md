# `parametres_fiscaux_dossier`

- Partie : [13 · Production comptable du cabinet (M01 à M17)](partie-13-production-comptable-du-cabinet.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M01-02, EF-M01-03, EF-M01-04, EF-M01-12 ; valeurs du régime de TVA, celles d'une société (correction 4b du plan comptable) ; rythme de la CA3, daté avec le régime comme celui d'une société (correction 4d du plan comptable)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : ParametreFiscalDossier · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M01-02, EF-M01-03, EF-M01-04, EF-M01-12 ; correction 4b du plan comptable (valeurs du régime de TVA) ; `tva-exigible-et-regimes.md`, « Régime de TVA daté » et « Rythme de la CA3 » ; correction 4d du plan comptable (rythme de la CA3)
- Rôle : Un paramètre fiscal du dossier avec sa date d'effet, historisé.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `parametre` | varchar(40) | non | — | regime_benefices, imposition, regime_tva, exigibilite_tva, categorie_comptable, option |
| `valeur` | varchar(100) | non | — | pour `regime_tva`, une des cinq valeurs de `regimes_tva_societe.regime` (`parametres_fiscaux_dossier_regime_tva_connu`) |
| `rythme_ca3` | varchar(12) | oui | — | rythme de la CA3 du dossier, mensuel ou trimestriel, sur la ligne `regime_tva` du réel normal seulement, choisi sans valeur par défaut, comme `regimes_tva_societe.rythme_ca3` ; nul sur toute autre ligne |
| `date_effet` | date | non | — | premier jour où il s'applique |
| `saisi_par` | bigint | non | — | compte auteur |
| `saisi_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (societe_id, id)
  - (dossier_id, parametre, date_effet)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, saisi_par) → users (societe_id, id)
- Contraintes : 
  - `parametres_fiscaux_dossier_regime_tva_connu` : `parametre <> 'regime_tva' OR valeur IN ('reel_normal', 'franchise_en_base', 'simplifie_agricole', 'remboursement_forfaitaire_agricole', 'activite_exoneree')`
  - `parametres_fiscaux_dossier_rythme_du_reel` : `(parametre = 'regime_tva' AND valeur = 'reel_normal') = (rythme_ca3 IS NOT NULL) AND (rythme_ca3 IS NULL OR rythme_ca3 IN ('mensuel', 'trimestriel'))`
- Déclencheurs : 
  - `parametres_fiscaux_dossier_ajout_seul_delete`
  - `parametres_fiscaux_dossier_ajout_seul_truncate`
  - `parametres_fiscaux_dossier_ajout_seul_update`
- Le rythme de la CA3 d'un dossier sans client lié se règle comme celui d'une société (`tva-exigible-et-regimes.md`, « Régime de TVA daté » et « Rythme de la CA3 » ; correction 4d du plan comptable) : daté et en ajout seul, sur la ligne `regime_tva` du réel normal ; chaque changement du rythme ajoute une ligne `regime_tva` datée qui recopie le régime ; la CA3 du dossier se prépare au rythme en vigueur pour sa période. Le rythme d'un client lié se lit dans les réglages fiscaux communs de la société (`regimes_tva_societe`, par LP-37), jamais dans ce paramètre.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'parametres_fiscaux_dossier' where not exists (select 1 from pg_constraint c where c.conrelid = 'parametres_fiscaux_dossier'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from parametres_fiscaux_dossier t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from parametres_fiscaux_dossier t join users r on r.id = t.saisi_par where r.societe_id <> t.societe_id;
```

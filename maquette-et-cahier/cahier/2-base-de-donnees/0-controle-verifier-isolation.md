# Contrôle : `app:verifier-isolation`

La commande vérifie chaque nuit, en production comme en développement, toute la base, par Laravel et par SQL, et prévient l'éditeur au moindre problème. Chaque contrôle SQL ci-dessous doit rendre zéro ligne. Ils suivent la forme des contrôles d'aujourd'hui : « Établissements dans leur société », « Références entre lignes », « Comptes cités », « Références polymorphes », « Ventes et encaissements », « Chaînes », « Clés composées », « Déclencheurs ». Les contrôles Laravel « Portée des modèles » et « Ce que chaque compte voit » couvrent les mêmes tables.

## Tables connues

Toute table de la base a sa portée dans `ReglesDIsolation::PORTEES` ; une table sans portée est signalée. Les tables supprimées en sortent, avec `TABLES_DE_LA_DEMONSTRATION`.

| Table | Portée | Déclencheurs attendus |
| --- | --- | --- |
| `societes` | RACINE | 4 |
| `regimes_tva_societe` | SOCIETE | 3 |
| `etablissements` | SOCIETE | 11 |
| `users` | SOCIETE | 4 |
| `doubles_authentifications` | SOCIETE | 0 |
| `codes_de_secours` | SOCIETE | 1 |
| `identifiants` | SOCIETE | 2 |
| `sirets_etablissements` | SOCIETE | 2 |
| `periodes_activite` | ETABLISSEMENT | 2 |
| `affectations` | SOCIETE | 4 |
| `autorisations_affectations` | DERIVEE | 2 |
| `autorisations_societe` | SOCIETE | 2 |
| `referentiel_autorisations_etablissement` | GLOBALE | 0 |
| `referentiel_autorisations_societe` | GLOBALE | 0 |
| `demandes_inscription` | GLOBALE | 0 |
| `transmissions_propriete` | SOCIETE | 0 |
| `sequences_documents` | ETABLISSEMENT | 0 |
| `journal_audit` | SOCIETE | 4 |
| `tetes_journal_audit` | SOCIETE | 2 |
| `traces_audit` | SOCIETE | 3 |
| `verifications_societe` | SOCIETE | 3 |
| `codes_confirmation` | SOCIETE | 2 |
| `pieces_verification` | SOCIETE | 2 |
| `ecarts_sirene` | SOCIETE | 0 |
| `changements_fin_exercice` | SOCIETE | 3 |
| `echanges_interfaces` | SOCIETE | 3 |
| `cabinets` | SOCIETE | 3 |
| `dossiers_cabinet` | SOCIETE | 3 |
| `equipes_dossier` | SOCIETE | 1 |
| `invitations_cabinet` | SOCIETE | 1 |
| `liens_cabinet` | SOCIETE | 6 |
| `autorisations_cabinet` | SOCIETE | 0 |
| `referentiel_autorisations_cabinet` | GLOBALE | 0 |
| `partages_dossier` | SOCIETE | 1 |
| `referentiel_partages_dossier` | GLOBALE | 0 |
| `etablissements_cabinet` | SOCIETE | 2 |
| `comptes_expert_comptable` | SOCIETE | 3 |
| `suivis_pieces_cabinet` | SOCIETE | 1 |
| `questions_pieces` | SOCIETE | 2 |
| `clients` | ETABLISSEMENT | 0 |
| `fournisseurs` | SOCIETE | 10 |
| `produits` | ETABLISSEMENT | 4 |
| `services` | ETABLISSEMENT | 0 |
| `consultations_vies` | ETABLISSEMENT | 3 |
| `postes_reconnus` | ETABLISSEMENT | 0 |
| `clotures_caisse` | ETABLISSEMENT | 4 |
| `clotures_caisse_personnelles` | ETABLISSEMENT | 3 |
| `clotures_caisse_personnelles_factures` | ETABLISSEMENT | 3 |
| `clotures_caisse_personnelles_paiements` | ETABLISSEMENT | 3 |
| `clotures_caisse_personnelles_rachats` | ETABLISSEMENT | 4 |
| `clotures_periodes` | ETABLISSEMENT | 4 |
| `archives_fiscales` | ETABLISSEMENT | 3 |
| `devis` | ETABLISSEMENT | 1 |
| `lignes_devis` | ETABLISSEMENT | 0 |
| `factures` | ETABLISSEMENT | 3 |
| `lignes_facture` | ETABLISSEMENT | 1 |
| `preuves_operation` | ETABLISSEMENT | 3 |
| `bordereaux_detaxe` | ETABLISSEMENT | 3 |
| `visas_detaxe` | ETABLISSEMENT | 3 |
| `recus_paiement` | ETABLISSEMENT | 3 |
| `paiements` | ETABLISSEMENT | 4 |
| `paiement_allocations` | ETABLISSEMENT | 3 |
| `lignes_recu_paiement` | ETABLISSEMENT | 3 |
| `avoirs` | ETABLISSEMENT | 2 |
| `lignes_avoir` | ETABLISSEMENT | 1 |
| `avoir_allocations` | ETABLISSEMENT | 3 |
| `paniers_caisse` | ETABLISSEMENT | 0 |
| `envois_documents` | ETABLISSEMENT | 0 |
| `tetes_registre_fiscal` | ETABLISSEMENT | 0 |
| `enregistrements_fiscaux` | ETABLISSEMENT | 5 |
| `traces_evenements` | ETABLISSEMENT | 3 |
| `actions_traitees` | ETABLISSEMENT | 0 |
| `liens_des_devis` | ETABLISSEMENT | 0 |
| `reponses_des_devis` | ETABLISSEMENT | 3 |
| `factures_achat` | ETABLISSEMENT | 4 |
| `lignes_achat` | ETABLISSEMENT | 1 |
| `avoirs_fournisseur` | ETABLISSEMENT | 2 |
| `lignes_avoir_fournisseur` | ETABLISSEMENT | 0 |
| `taux_factures_achat` | ETABLISSEMENT | 0 |
| `taux_avoirs_fournisseur` | ETABLISSEMENT | 0 |
| `pieces_fournisseur` | ETABLISSEMENT | 4 |
| `inventaires_ouverture` | ETABLISSEMENT | 2 |
| `lignes_inventaire_ouverture` | ETABLISSEMENT | 0 |
| `mouvements_stock` | ETABLISSEMENT | 8 |
| `declarations_prealables` | SOCIETE | 3 |
| `pieces_declaration_prealable` | SOCIETE | 3 |
| `livres_police` | ETABLISSEMENT | 6 |
| `rachats` | ETABLISSEMENT | 8 |
| `objets_rachetes` | ETABLISSEMENT | 6 |
| `mentions_rachat` | ETABLISSEMENT | 4 |
| `pieces_rachat` | ETABLISSEMENT | 3 |
| `presentations_livre` | ETABLISSEMENT | 4 |
| `connexions_pdp` | SOCIETE | 1 |
| `adresses_reception_pdp` | ETABLISSEMENT | 0 |
| `transmissions_pdp` | ETABLISSEMENT | 0 |
| `evenements_transmission_pdp` | DERIVEE | 0 |
| `types_de_charge_de_la_societe` | SOCIETE | 0 |
| `charges` | SOCIETE | 6 |
| `lignes_de_charge` | SOCIETE | 2 |
| `pieces_de_charge` | SOCIETE | 3 |
| `credits_de_tva` | SOCIETE | 4 |
| `remboursements_credit_tva` | SOCIETE | 4 |
| `connexions_bancaires` | SOCIETE | 1 |
| `comptes_bancaires_societe` | SOCIETE | 0 |
| `operations_bancaires` | SOCIETE | 3 |
| `preferences_tableau_de_bord` | SOCIETE | 0 |
| `actions_traitees_de_la_societe` | SOCIETE | 0 |
| `telechargements_documents` | SOCIETE | 2 |
| `notifications` | DERIVEE | 0 |
| `password_reset_tokens` | TECHNIQUE | 0 |
| `sessions` | TECHNIQUE | 0 |
| `cache` | TECHNIQUE | 0 |
| `cache_locks` | TECHNIQUE | 0 |
| `jobs` | TECHNIQUE | 0 |
| `job_batches` | TECHNIQUE | 0 |
| `failed_jobs` | TECHNIQUE | 0 |
| `exercices_dossier` | SOCIETE | 1 |
| `parametres_fiscaux_dossier` | SOCIETE | 3 |
| `lettres_mission` | SOCIETE | 2 |
| `missions_dossier` | SOCIETE | 0 |
| `vigilances_lcbft` | SOCIETE | 3 |
| `beneficiaires_effectifs` | SOCIETE | 0 |
| `comptes_bancaires_dossier` | SOCIETE | 0 |
| `comptes_dossier` | SOCIETE | 1 |
| `tiers_dossier` | SOCIETE | 0 |
| `journaux_dossier` | SOCIETE | 0 |
| `periodes_comptables` | SOCIETE | 1 |
| `ecritures` | SOCIETE | 4 |
| `lignes_ecriture` | SOCIETE | 1 |
| `lettrages` | SOCIETE | 0 |
| `lignes_lettrage` | SOCIETE | 0 |
| `pieces_dossier` | SOCIETE | 1 |
| `propositions_ecriture` | SOCIETE | 0 |
| `regles_affectation` | SOCIETE | 0 |
| `modeles_ecriture` | SOCIETE | 0 |
| `imports_ecritures` | SOCIETE | 0 |
| `releves_bancaires` | SOCIETE | 0 |
| `operations_bancaires_dossier` | SOCIETE | 0 |
| `rapprochements_bancaires` | SOCIETE | 0 |
| `declarations_fiscales` | SOCIETE | 2 |
| `valeurs_declaration` | SOCIETE | 1 |
| `transmissions_edi` | SOCIETE | 2 |
| `echeances_dossier` | SOCIETE | 0 |
| `immobilisations` | SOCIETE | 0 |
| `annuites_amortissement` | SOCIETE | 0 |
| `travaux_inventaire` | SOCIETE | 0 |
| `cycles_revision` | SOCIETE | 0 |
| `revisions_cycle` | SOCIETE | 0 |
| `controles_revision` | SOCIETE | 0 |
| `visas_revision` | SOCIETE | 3 |
| `feuilles_travail` | SOCIETE | 0 |
| `points_en_suspens` | SOCIETE | 0 |
| `clotures_exercice_dossier` | SOCIETE | 1 |
| `fec_generes` | SOCIETE | 3 |
| `correspondances_liasse_cabinet` | SOCIETE | 3 |
| `plaquettes` | SOCIETE | 0 |
| `attestations` | SOCIETE | 1 |
| `temps_passes` | SOCIETE | 0 |
| `honoraires_dossier` | SOCIETE | 0 |
| `taches_dossier` | SOCIETE | 0 |
| `signatures_electroniques` | SOCIETE | 1 |
| `pieces_deposees` | SOCIETE | 2 |
| `documents_remis` | SOCIETE | 3 |
| `questions_dossier` | SOCIETE | 1 |
| `demandes_documents` | SOCIETE | 0 |
| `fils_messages` | SOCIETE | 1 |
| `messages` | SOCIETE | 4 |
| `salaries` | SOCIETE | 0 |
| `contrats_travail` | SOCIETE | 0 |
| `variables_paie` | SOCIETE | 4 |
| `bulletins_paie` | SOCIETE | 1 |
| `lignes_bulletin` | SOCIETE | 0 |
| `declarations_sociales` | SOCIETE | 0 |
| `associes` | SOCIETE | 0 |
| `operations_juridiques` | SOCIETE | 0 |
| `registres_juridiques` | SOCIETE | 3 |
| `mouvements_titres` | SOCIETE | 3 |
| `formalites` | SOCIETE | 0 |
| `travaux_conseil` | SOCIETE | 0 |
| `foyers_fiscaux` | SOCIETE | 1 |
| `membres_foyer` | SOCIETE | 0 |
| `revenus_foyer` | SOCIETE | 0 |
| `chronologies_controle` | SOCIETE | 0 |
| `biens_immobiliers` | SOCIETE | 0 |
| `quotes_parts` | SOCIETE | 0 |
| `fonds_dedies` | SOCIETE | 0 |
| `perimetres_consolidation` | SOCIETE | 0 |
| `pcg_comptes` | GLOBALE | 0 |
| `formulaires_fiscaux` | GLOBALE | 0 |
| `cases_formulaires` | GLOBALE | 0 |
| `correspondances_liasse` | GLOBALE | 0 |
| `parametres_paie` | GLOBALE | 0 |
| `conventions_collectives` | GLOBALE | 0 |
| `versions_des_regles` | GLOBALE | 0 |
| `taux_tva_territoires` | GLOBALE | 0 |
| `migrations` | TECHNIQUE | 0 |

## Contrôles par table

Pour chaque table d'un établissement, d'une société, d'un lien ou du cabinet : la clé de sa portée, puis chaque référence. Une table d'un établissement qui cite un compte refuse aussi un expert-comptable déclaré, compte de la société sans établissement (décision du 7 décembre 2026), sauf la colonne qui inscrit sa lecture au journal des événements (S12) ; un compte d'un cabinet n'est d'aucune société cliente, et le contrôle de la société le refuse dans les établissements d'un client, un membre du cabinet n'agissant que dans les établissements de son cabinet.

### `regimes_tva_societe`

```sql
-- Clé de sa portée
select 'regimes_tva_societe' where not exists (select 1 from pg_constraint c where c.conrelid = 'regimes_tva_societe'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from regimes_tva_societe t join users r on r.id = t.saisi_par where r.societe_id <> t.societe_id;
```

### `etablissements`

```sql
-- Clé de sa portée
select 'etablissements' where not exists (select 1 from pg_constraint c where c.conrelid = 'etablissements'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
```

### `users`

```sql
-- Clé de sa portée
select 'users' where not exists (select 1 from pg_constraint c where c.conrelid = 'users'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from users t join users u on u.id = t.cree_par where u.societe_id <> t.societe_id;
-- Compte cité
select t.id from users t join users u on u.id = t.acces_redonne_par where u.societe_id <> t.societe_id;
-- Compte cité
select t.id from users t join users u on u.id = t.statut_change_par where u.societe_id <> t.societe_id;
```

### `doubles_authentifications`

```sql
-- Clé de sa portée
select 'doubles_authentifications' where not exists (select 1 from pg_constraint c where c.conrelid = 'doubles_authentifications'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from doubles_authentifications t join users r on r.id = t.user_id where r.societe_id <> t.societe_id;
```

### `codes_de_secours`

```sql
-- Clé de sa portée
select 'codes_de_secours' where not exists (select 1 from pg_constraint c where c.conrelid = 'codes_de_secours'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from codes_de_secours t join users r on r.id = t.user_id where r.societe_id <> t.societe_id;
```

### `identifiants`

```sql
-- Clé de sa portée
select 'identifiants' where not exists (select 1 from pg_constraint c where c.conrelid = 'identifiants'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from identifiants t join users r on r.id = t.user_id where r.societe_id <> t.societe_id;
-- Établissement dans la société de la ligne
select t.id from identifiants t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```

### `sirets_etablissements`

```sql
-- Clé de sa portée
select 'sirets_etablissements' where not exists (select 1 from pg_constraint c where c.conrelid = 'sirets_etablissements'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Établissement dans la société de la ligne
select t.id from sirets_etablissements t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```

### `periodes_activite`

```sql
-- Clé de sa portée
select 'periodes_activite' where not exists (select 1 from pg_constraint c where c.conrelid = 'periodes_activite'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Compte cité
select t.id from periodes_activite t join users u on u.id = t.ouverte_par where u.societe_id <> t.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from periodes_activite t join affectations a on a.user_id = t.ouverte_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Compte cité
select t.id from periodes_activite t join users u on u.id = t.fermee_par where u.societe_id <> t.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from periodes_activite t join affectations a on a.user_id = t.fermee_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from periodes_activite t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```

### `affectations`

```sql
-- Clé de sa portée
select 'affectations' where not exists (select 1 from pg_constraint c where c.conrelid = 'affectations'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from affectations t join users u on u.id = t.nomme_par where u.societe_id <> t.societe_id;
-- Compte cité
select t.id from affectations t join users r on r.id = t.user_id where r.societe_id <> t.societe_id;
-- Établissement dans la société de la ligne
select t.id from affectations t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```

### `autorisations_societe`

```sql
-- Clé de sa portée
select 'autorisations_societe' where not exists (select 1 from pg_constraint c where c.conrelid = 'autorisations_societe'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.user_id, t.autorisation from autorisations_societe t join users r on r.id = t.user_id where r.societe_id <> t.societe_id;
```

### `transmissions_propriete`

```sql
-- Clé de sa portée
select 'transmissions_propriete' where not exists (select 1 from pg_constraint c where c.conrelid = 'transmissions_propriete'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from transmissions_propriete t join users r on r.id = t.demandee_par where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from transmissions_propriete t join users r on r.id = t.destinataire_id where r.societe_id <> t.societe_id;
```

### `sequences_documents`

```sql
-- Clé de sa portée
select 'sequences_documents' where not exists (select 1 from pg_constraint c where c.conrelid = 'sequences_documents'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
```

### `journal_audit`

```sql
-- Clé de sa portée
select 'journal_audit' where not exists (select 1 from pg_constraint c where c.conrelid = 'journal_audit'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from journal_audit t join users u on u.id = t.auteur_id where u.societe_id <> t.societe_id and not exists (select 1 from liens_cabinet l where l.societe_id = t.societe_id and l.cabinet_id = u.societe_id);
-- Établissement dans la société de la ligne
select t.id from journal_audit t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```

### `tetes_journal_audit`

```sql
-- Clé de sa portée
select 'tetes_journal_audit' where not exists (select 1 from pg_constraint c where c.conrelid = 'tetes_journal_audit'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Établissement dans la société de la ligne
select t.id from tetes_journal_audit t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```

### `traces_audit`

```sql
-- Clé de sa portée
select 'traces_audit' where not exists (select 1 from pg_constraint c where c.conrelid = 'traces_audit'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.entree_audit_id from traces_audit t join journal_audit r on r.id = t.entree_audit_id where r.societe_id <> t.societe_id;
```

### `verifications_societe`

```sql
-- Clé de sa portée
select 'verifications_societe' where not exists (select 1 from pg_constraint c where c.conrelid = 'verifications_societe'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from verifications_societe t join users u on u.id = t.auteur_id where u.societe_id <> t.societe_id;
-- Établissement dans la société de la ligne
select t.id from verifications_societe t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```

### `codes_confirmation`

```sql
-- Clé de sa portée
select 'codes_confirmation' where not exists (select 1 from pg_constraint c where c.conrelid = 'codes_confirmation'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from codes_confirmation t join users u on u.id = t.demande_par where u.societe_id <> t.societe_id;
```

### `pieces_verification`

```sql
-- Clé de sa portée
select 'pieces_verification' where not exists (select 1 from pg_constraint c where c.conrelid = 'pieces_verification'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from pieces_verification t join users u on u.id = t.deposee_par where u.societe_id <> t.societe_id;
```

### `ecarts_sirene`

```sql
-- Clé de sa portée
select 'ecarts_sirene' where not exists (select 1 from pg_constraint c where c.conrelid = 'ecarts_sirene'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from ecarts_sirene t join users u on u.id = t.verifie_par where u.societe_id <> t.societe_id;
-- Établissement dans la société de la ligne
select t.id from ecarts_sirene t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```

### `changements_fin_exercice`

```sql
-- Clé de sa portée
select 'changements_fin_exercice' where not exists (select 1 from pg_constraint c where c.conrelid = 'changements_fin_exercice'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
```

### `echanges_interfaces`

```sql
-- Clé de sa portée
select 'echanges_interfaces' where not exists (select 1 from pg_constraint c where c.conrelid = 'echanges_interfaces'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Établissement dans la société de la ligne
select t.id from echanges_interfaces t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```

### `cabinets`

```sql
-- Clé de sa portée
select 'cabinets' where not exists (select 1 from pg_constraint c where c.conrelid = 'cabinets'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
```

### `dossiers_cabinet`

```sql
-- Clé de sa portée
select 'dossiers_cabinet' where not exists (select 1 from pg_constraint c where c.conrelid = 'dossiers_cabinet'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from dossiers_cabinet t join liens_cabinet r on r.id = t.lien_id where r.cabinet_id <> t.societe_id;
-- Référence entre lignes
select t.id from dossiers_cabinet t join dossiers_cabinet r on r.id = t.dossier_entreprise_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from dossiers_cabinet t join users r on r.id = t.cree_par where r.societe_id <> t.societe_id;
```

### `equipes_dossier`

```sql
-- Clé de sa portée
select 'equipes_dossier' where not exists (select 1 from pg_constraint c where c.conrelid = 'equipes_dossier'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from equipes_dossier t join users u on u.id = t.confie_par where u.societe_id <> t.societe_id;
-- Compte cité
select t.id from equipes_dossier t join users r on r.id = t.user_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from equipes_dossier t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
```

### `invitations_cabinet`

```sql
-- Clé de sa portée
select 'invitations_cabinet' where not exists (select 1 from pg_constraint c where c.conrelid = 'invitations_cabinet'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from invitations_cabinet t join users r on r.id = t.invitee_par where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from invitations_cabinet t join users r on r.id = t.retiree_par where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from invitations_cabinet t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
```

### `liens_cabinet`

```sql
-- Clé de sa portée
select 'liens_cabinet' where not exists (select 1 from pg_constraint c where c.conrelid = 'liens_cabinet'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Société visée
select t.id from liens_cabinet t join societes r on r.id = t.cabinet_id where r.type_activite <> 'cabinet';
-- Compte cité
select t.id from liens_cabinet t join users u on u.id = t.demande_par where u.societe_id <> t.societe_id;
-- Compte cité
select t.id from liens_cabinet t join users u on u.id = t.repondu_par where u.societe_id <> t.societe_id;
-- Compte cité
select t.id from liens_cabinet t join users u on u.id = t.termine_par where u.societe_id <> t.societe_id;
```

### `autorisations_cabinet`

```sql
-- Clé de sa portée
select 'autorisations_cabinet' where not exists (select 1 from pg_constraint c where c.conrelid = 'autorisations_cabinet'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.lien_id, t.autorisation from autorisations_cabinet t join liens_cabinet r on r.id = t.lien_id where r.societe_id <> t.societe_id;
```

### `partages_dossier`

```sql
-- Clé de sa portée
select 'partages_dossier' where not exists (select 1 from pg_constraint c where c.conrelid = 'partages_dossier'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.lien_id, t.partage from partages_dossier t join liens_cabinet r on r.id = t.lien_id where r.societe_id <> t.societe_id;
```

### `etablissements_cabinet`

```sql
-- Clé de sa portée
select 'etablissements_cabinet' where not exists (select 1 from pg_constraint c where c.conrelid = 'etablissements_cabinet'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.lien_id, t.etablissement_id from etablissements_cabinet t join liens_cabinet r on r.id = t.lien_id where r.societe_id <> t.societe_id;
-- Établissement dans la société de la ligne
select t.lien_id, t.etablissement_id from etablissements_cabinet t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```

### `comptes_expert_comptable`

```sql
-- Clé de sa portée
select 'comptes_expert_comptable' where not exists (select 1 from pg_constraint c where c.conrelid = 'comptes_expert_comptable'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from comptes_expert_comptable t join liens_cabinet r on r.id = t.lien_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from comptes_expert_comptable t join users r on r.id = t.user_id where r.societe_id <> t.societe_id;
```

### `suivis_pieces_cabinet`

```sql
-- Clé de sa portée
select 'suivis_pieces_cabinet' where not exists (select 1 from pg_constraint c where c.conrelid = 'suivis_pieces_cabinet'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from suivis_pieces_cabinet t join liens_cabinet r on r.id = t.lien_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from suivis_pieces_cabinet t join liens_cabinet r on r.id = t.lien_id where r.cabinet_id <> t.cabinet_id;
-- Établissement dans la société de la ligne
select t.id from suivis_pieces_cabinet t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from suivis_pieces_cabinet t join factures r on r.id = t.facture_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from suivis_pieces_cabinet t join avoirs r on r.id = t.avoir_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from suivis_pieces_cabinet t join paiements r on r.id = t.paiement_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from suivis_pieces_cabinet t join clotures_caisse r on r.id = t.cloture_caisse_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from suivis_pieces_cabinet t join factures_achat r on r.id = t.facture_achat_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from suivis_pieces_cabinet t join avoirs_fournisseur r on r.id = t.avoir_fournisseur_id where r.etablissement_id <> t.etablissement_id;
-- Compte cité
select t.id from suivis_pieces_cabinet t join users r on r.id = t.traitee_par where r.societe_id <> t.cabinet_id;
-- Société visée
select t.id from suivis_pieces_cabinet t join societes r on r.id = t.cabinet_id where r.type_activite <> 'cabinet';
```

### `questions_pieces`

```sql
-- Clé de sa portée
select 'questions_pieces' where not exists (select 1 from pg_constraint c where c.conrelid = 'questions_pieces'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from questions_pieces t join liens_cabinet r on r.id = t.lien_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from questions_pieces t join liens_cabinet r on r.id = t.lien_id where r.cabinet_id <> t.cabinet_id;
-- Référence entre lignes
select t.id from questions_pieces t join suivis_pieces_cabinet r on r.id = t.suivi_piece_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from questions_pieces t join users r on r.id = t.posee_par where r.societe_id <> t.cabinet_id;
-- Compte cité
select t.id from questions_pieces t join users r on r.id = t.repondue_par where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from questions_pieces t join pieces_deposees r on r.id = t.piece_deposee_id where r.societe_id <> t.societe_id;
-- Société visée
select t.id from questions_pieces t join societes r on r.id = t.cabinet_id where r.type_activite <> 'cabinet';
```

### `clients`

```sql
-- Clé de sa portée
select 'clients' where not exists (select 1 from pg_constraint c where c.conrelid = 'clients'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
```

### `fournisseurs`

```sql
-- Clé de sa portée
select 'fournisseurs' where not exists (select 1 from pg_constraint c where c.conrelid = 'fournisseurs'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from fournisseurs t join users u on u.id = t.cree_par where (u.societe_id <> t.societe_id or u.role_societe = 'expert_comptable');
-- Compte cité
select t.id from fournisseurs t join users u on u.id = t.modifie_par where (u.societe_id <> t.societe_id or u.role_societe = 'expert_comptable');
-- Établissement dans la société de la ligne
select t.id from fournisseurs t join etablissements r on r.id = t.cree_dans_etablissement_id where r.societe_id <> t.societe_id;
-- Établissement dans la société de la ligne
select t.id from fournisseurs t join etablissements r on r.id = t.modifie_dans_etablissement_id where r.societe_id <> t.societe_id;
```

### `produits`

```sql
-- Clé de sa portée
select 'produits' where not exists (select 1 from pg_constraint c where c.conrelid = 'produits'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Établissement dans la société de la ligne
select t.id from produits t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from produits t join fournisseurs r on r.id = t.fournisseur_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from produits t join objets_rachetes r on r.id = t.objet_rachete_id where r.etablissement_id <> t.etablissement_id;
```

### `services`

```sql
-- Clé de sa portée
select 'services' where not exists (select 1 from pg_constraint c where c.conrelid = 'services'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
```

### `consultations_vies`

```sql
-- Clé de sa portée
select 'consultations_vies' where not exists (select 1 from pg_constraint c where c.conrelid = 'consultations_vies'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Compte cité
select t.id from consultations_vies t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.consultee_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from consultations_vies t join affectations a on a.user_id = t.consultee_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from consultations_vies t join clients r on r.id = t.client_id where r.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from consultations_vies t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```

### `postes_reconnus`

```sql
-- Clé de sa portée
select 'postes_reconnus' where not exists (select 1 from pg_constraint c where c.conrelid = 'postes_reconnus'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Compte cité
select t.id from postes_reconnus t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.reconnu_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from postes_reconnus t join affectations a on a.user_id = t.reconnu_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Compte cité
select t.id from postes_reconnus t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.retire_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from postes_reconnus t join affectations a on a.user_id = t.retire_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from postes_reconnus t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```

### `clotures_caisse`

```sql
-- Clé de sa portée
select 'clotures_caisse' where not exists (select 1 from pg_constraint c where c.conrelid = 'clotures_caisse'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Compte cité
select t.id from clotures_caisse t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.cree_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from clotures_caisse t join affectations a on a.user_id = t.cree_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from clotures_caisse t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```

### `clotures_caisse_personnelles`

```sql
-- Clé de sa portée
select 'clotures_caisse_personnelles' where not exists (select 1 from pg_constraint c where c.conrelid = 'clotures_caisse_personnelles'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Compte cité
select t.id from clotures_caisse_personnelles t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.vendeur_id where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from clotures_caisse_personnelles t join affectations a on a.user_id = t.vendeur_id and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Compte cité
select t.id from clotures_caisse_personnelles t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.fermee_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from clotures_caisse_personnelles t join affectations a on a.user_id = t.fermee_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from clotures_caisse_personnelles t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```

### `clotures_caisse_personnelles_factures`

```sql
-- Clé de sa portée
select 'clotures_caisse_personnelles_factures' where not exists (select 1 from pg_constraint c where c.conrelid = 'clotures_caisse_personnelles_factures'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Référence entre lignes
select t.facture_id from clotures_caisse_personnelles_factures t join factures r on r.id = t.facture_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.facture_id from clotures_caisse_personnelles_factures t join clotures_caisse_personnelles r on r.id = t.cloture_caisse_personnelle_id where r.etablissement_id <> t.etablissement_id;
```

### `clotures_caisse_personnelles_paiements`

```sql
-- Clé de sa portée
select 'clotures_caisse_personnelles_paiements' where not exists (select 1 from pg_constraint c where c.conrelid = 'clotures_caisse_personnelles_paiements'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Référence entre lignes
select t.paiement_id from clotures_caisse_personnelles_paiements t join paiements r on r.id = t.paiement_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.paiement_id from clotures_caisse_personnelles_paiements t join clotures_caisse_personnelles r on r.id = t.cloture_caisse_personnelle_id where r.etablissement_id <> t.etablissement_id;
```

### `clotures_caisse_personnelles_rachats`

```sql
-- Clé de sa portée
select 'clotures_caisse_personnelles_rachats' where not exists (select 1 from pg_constraint c where c.conrelid = 'clotures_caisse_personnelles_rachats'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Référence entre lignes
select t.rachat_id from clotures_caisse_personnelles_rachats t join rachats r on r.id = t.rachat_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.rachat_id from clotures_caisse_personnelles_rachats t join clotures_caisse_personnelles r on r.id = t.cloture_caisse_personnelle_id where r.etablissement_id <> t.etablissement_id;
```

### `clotures_periodes`

```sql
-- Clé de sa portée
select 'clotures_periodes' where not exists (select 1 from pg_constraint c where c.conrelid = 'clotures_periodes'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from clotures_periodes t join clotures_caisse r on r.id = t.premiere_cloture_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from clotures_periodes t join clotures_caisse r on r.id = t.derniere_cloture_id where r.etablissement_id <> t.etablissement_id;
```

### `archives_fiscales`

```sql
-- Clé de sa portée
select 'archives_fiscales' where not exists (select 1 from pg_constraint c where c.conrelid = 'archives_fiscales'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from archives_fiscales t join clotures_periodes r on r.id = t.cloture_periode_id where r.etablissement_id <> t.etablissement_id;
```

### `devis`

```sql
-- Clé de sa portée
select 'devis' where not exists (select 1 from pg_constraint c where c.conrelid = 'devis'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from devis t join clients r on r.id = t.client_id where r.etablissement_id <> t.etablissement_id;
```

### `lignes_devis`

```sql
-- Clé de sa portée
select 'lignes_devis' where not exists (select 1 from pg_constraint c where c.conrelid = 'lignes_devis'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from lignes_devis t join devis r on r.id = t.devis_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from lignes_devis t join produits r on r.id = t.produit_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from lignes_devis t join services r on r.id = t.service_id where r.etablissement_id <> t.etablissement_id;
```

### `factures`

```sql
-- Clé de sa portée
select 'factures' where not exists (select 1 from pg_constraint c where c.conrelid = 'factures'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Compte cité
select t.id from factures t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.cree_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from factures t join affectations a on a.user_id = t.cree_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from factures t join factures r on r.id = t.facture_rectifiee_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from factures t join clients r on r.id = t.client_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from factures t join devis r on r.id = t.devis_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from factures t join consultations_vies r on r.id = t.consultation_vies_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from factures t join clotures_caisse r on r.id = t.cloture_caisse_id where r.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from factures t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```

### `lignes_facture`

```sql
-- Clé de sa portée
select 'lignes_facture' where not exists (select 1 from pg_constraint c where c.conrelid = 'lignes_facture'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from lignes_facture t join factures r on r.id = t.facture_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from lignes_facture t join produits r on r.id = t.produit_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from lignes_facture t join services r on r.id = t.service_id where r.etablissement_id <> t.etablissement_id;
```

### `preuves_operation`

```sql
-- Clé de sa portée
select 'preuves_operation' where not exists (select 1 from pg_constraint c where c.conrelid = 'preuves_operation'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Compte cité
select t.id from preuves_operation t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.note_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from preuves_operation t join affectations a on a.user_id = t.note_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from preuves_operation t join factures r on r.id = t.facture_id where r.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from preuves_operation t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```

### `bordereaux_detaxe`

```sql
-- Clé de sa portée
select 'bordereaux_detaxe' where not exists (select 1 from pg_constraint c where c.conrelid = 'bordereaux_detaxe'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Compte cité
select t.id from bordereaux_detaxe t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.note_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from bordereaux_detaxe t join affectations a on a.user_id = t.note_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from bordereaux_detaxe t join factures r on r.id = t.facture_id where r.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from bordereaux_detaxe t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```

### `visas_detaxe`

```sql
-- Clé de sa portée
select 'visas_detaxe' where not exists (select 1 from pg_constraint c where c.conrelid = 'visas_detaxe'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Compte cité
select t.id from visas_detaxe t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.note_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from visas_detaxe t join affectations a on a.user_id = t.note_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from visas_detaxe t join bordereaux_detaxe r on r.id = t.bordereau_detaxe_id where r.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from visas_detaxe t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```

### `recus_paiement`

```sql
-- Clé de sa portée
select 'recus_paiement' where not exists (select 1 from pg_constraint c where c.conrelid = 'recus_paiement'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Compte cité
select t.id from recus_paiement t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.cree_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from recus_paiement t join affectations a on a.user_id = t.cree_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from recus_paiement t join clients r on r.id = t.client_id where r.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from recus_paiement t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```

### `paiements`

```sql
-- Clé de sa portée
select 'paiements' where not exists (select 1 from pg_constraint c where c.conrelid = 'paiements'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Compte cité
select t.id from paiements t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.cree_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from paiements t join affectations a on a.user_id = t.cree_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from paiements t join clients r on r.id = t.client_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from paiements t join paiements r on r.id = t.contre_passe_paiement_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from paiements t join recus_paiement r on r.id = t.recu_paiement_id where r.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from paiements t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```

### `paiement_allocations`

```sql
-- Clé de sa portée
select 'paiement_allocations' where not exists (select 1 from pg_constraint c where c.conrelid = 'paiement_allocations'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from paiement_allocations t join paiements r on r.id = t.paiement_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from paiement_allocations t join factures r on r.id = t.facture_id where r.etablissement_id <> t.etablissement_id;
```

### `lignes_recu_paiement`

```sql
-- Clé de sa portée
select 'lignes_recu_paiement' where not exists (select 1 from pg_constraint c where c.conrelid = 'lignes_recu_paiement'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from lignes_recu_paiement t join recus_paiement r on r.id = t.recu_paiement_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from lignes_recu_paiement t join factures r on r.id = t.facture_id where r.etablissement_id <> t.etablissement_id;
```

### `avoirs`

```sql
-- Clé de sa portée
select 'avoirs' where not exists (select 1 from pg_constraint c where c.conrelid = 'avoirs'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Compte cité
select t.id from avoirs t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.cree_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from avoirs t join affectations a on a.user_id = t.cree_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from avoirs t join clients r on r.id = t.client_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from avoirs t join clotures_caisse r on r.id = t.cloture_caisse_id where r.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from avoirs t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```

### `lignes_avoir`

```sql
-- Clé de sa portée
select 'lignes_avoir' where not exists (select 1 from pg_constraint c where c.conrelid = 'lignes_avoir'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from lignes_avoir t join avoirs r on r.id = t.avoir_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from lignes_avoir t join lignes_facture r on r.id = t.ligne_facture_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from lignes_avoir t join produits r on r.id = t.produit_id where r.etablissement_id <> t.etablissement_id;
```

### `avoir_allocations`

```sql
-- Clé de sa portée
select 'avoir_allocations' where not exists (select 1 from pg_constraint c where c.conrelid = 'avoir_allocations'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from avoir_allocations t join avoirs r on r.id = t.avoir_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from avoir_allocations t join factures r on r.id = t.facture_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from avoir_allocations t join paiements r on r.id = t.paiement_id where r.etablissement_id <> t.etablissement_id;
```

### `paniers_caisse`

```sql
-- Clé de sa portée
select 'paniers_caisse' where not exists (select 1 from pg_constraint c where c.conrelid = 'paniers_caisse'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Compte cité
select t.id from paniers_caisse t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.user_id where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from paniers_caisse t join affectations a on a.user_id = t.user_id and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from paniers_caisse t join clients r on r.id = t.client_id where r.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from paniers_caisse t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```

### `envois_documents`

```sql
-- Clé de sa portée
select 'envois_documents' where not exists (select 1 from pg_constraint c where c.conrelid = 'envois_documents'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Compte cité
select t.id from envois_documents t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.envoye_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from envois_documents t join affectations a on a.user_id = t.envoye_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from envois_documents t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```

### `tetes_registre_fiscal`

```sql
-- Clé de sa portée
select 'tetes_registre_fiscal' where not exists (select 1 from pg_constraint c where c.conrelid = 'tetes_registre_fiscal'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
```

### `enregistrements_fiscaux`

```sql
-- Clé de sa portée
select 'enregistrements_fiscaux' where not exists (select 1 from pg_constraint c where c.conrelid = 'enregistrements_fiscaux'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Compte cité
select t.id from enregistrements_fiscaux t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.operateur_id where u.societe_id <> e.societe_id and not exists (select 1 from liens_cabinet l where l.societe_id = e.societe_id and l.cabinet_id = u.societe_id);
-- Compte cité : un membre l'est de cet établissement
select t.id from enregistrements_fiscaux t join affectations a on a.user_id = t.operateur_id and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from enregistrements_fiscaux t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```

### `traces_evenements`

```sql
-- Clé de sa portée
select 'traces_evenements' where not exists (select 1 from pg_constraint c where c.conrelid = 'traces_evenements'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Référence entre lignes
select t.enregistrement_fiscal_id from traces_evenements t join enregistrements_fiscaux r on r.id = t.enregistrement_fiscal_id where r.etablissement_id <> t.etablissement_id;
```

### `actions_traitees`

```sql
-- Clé de sa portée
select 'actions_traitees' where not exists (select 1 from pg_constraint c where c.conrelid = 'actions_traitees'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Compte cité
select t.id from actions_traitees t join users u on u.id = t.user_id where u.societe_id <> t.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from actions_traitees t join affectations a on a.user_id = t.user_id and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from actions_traitees t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```

### `liens_des_devis`

```sql
-- Clé de sa portée
select 'liens_des_devis' where not exists (select 1 from pg_constraint c where c.conrelid = 'liens_des_devis'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Compte cité
select t.id from liens_des_devis t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.retire_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from liens_des_devis t join affectations a on a.user_id = t.retire_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from liens_des_devis t join devis r on r.id = t.devis_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from liens_des_devis t join envois_documents r on r.id = t.envoi_document_id where r.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from liens_des_devis t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```

### `reponses_des_devis`

```sql
-- Clé de sa portée
select 'reponses_des_devis' where not exists (select 1 from pg_constraint c where c.conrelid = 'reponses_des_devis'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from reponses_des_devis t join devis r on r.id = t.devis_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from reponses_des_devis t join liens_des_devis r on r.id = t.lien_du_devis_id where r.etablissement_id <> t.etablissement_id;
```

### `factures_achat`

```sql
-- Clé de sa portée
select 'factures_achat' where not exists (select 1 from pg_constraint c where c.conrelid = 'factures_achat'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Compte cité
select t.id from factures_achat t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.cree_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from factures_achat t join affectations a on a.user_id = t.cree_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from factures_achat t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from factures_achat t join fournisseurs r on r.id = t.fournisseur_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from factures_achat t join rachats r on r.id = t.rachat_id where r.etablissement_id <> t.etablissement_id;
```

### `lignes_achat`

```sql
-- Clé de sa portée
select 'lignes_achat' where not exists (select 1 from pg_constraint c where c.conrelid = 'lignes_achat'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from lignes_achat t join factures_achat r on r.id = t.facture_achat_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from lignes_achat t join produits r on r.id = t.produit_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from lignes_achat t join objets_rachetes r on r.id = t.objet_rachete_id where r.etablissement_id <> t.etablissement_id;
```

### `avoirs_fournisseur`

```sql
-- Clé de sa portée
select 'avoirs_fournisseur' where not exists (select 1 from pg_constraint c where c.conrelid = 'avoirs_fournisseur'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Compte cité
select t.id from avoirs_fournisseur t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.cree_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from avoirs_fournisseur t join affectations a on a.user_id = t.cree_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from avoirs_fournisseur t join factures_achat r on r.id = t.facture_achat_id where r.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from avoirs_fournisseur t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```

### `lignes_avoir_fournisseur`

```sql
-- Clé de sa portée
select 'lignes_avoir_fournisseur' where not exists (select 1 from pg_constraint c where c.conrelid = 'lignes_avoir_fournisseur'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from lignes_avoir_fournisseur t join avoirs_fournisseur r on r.id = t.avoir_fournisseur_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from lignes_avoir_fournisseur t join lignes_achat r on r.id = t.ligne_achat_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from lignes_avoir_fournisseur t join produits r on r.id = t.produit_id where r.etablissement_id <> t.etablissement_id;
```

### `taux_factures_achat`

```sql
-- Clé de sa portée
select 'taux_factures_achat' where not exists (select 1 from pg_constraint c where c.conrelid = 'taux_factures_achat'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Compte cité
select t.id from taux_factures_achat t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.ecart_confirme_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from taux_factures_achat t join affectations a on a.user_id = t.ecart_confirme_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from taux_factures_achat t join factures_achat r on r.id = t.facture_achat_id where r.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from taux_factures_achat t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```

### `taux_avoirs_fournisseur`

```sql
-- Clé de sa portée
select 'taux_avoirs_fournisseur' where not exists (select 1 from pg_constraint c where c.conrelid = 'taux_avoirs_fournisseur'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Compte cité
select t.id from taux_avoirs_fournisseur t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.ecart_confirme_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from taux_avoirs_fournisseur t join affectations a on a.user_id = t.ecart_confirme_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from taux_avoirs_fournisseur t join avoirs_fournisseur r on r.id = t.avoir_fournisseur_id where r.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from taux_avoirs_fournisseur t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```

### `pieces_fournisseur`

```sql
-- Clé de sa portée
select 'pieces_fournisseur' where not exists (select 1 from pg_constraint c where c.conrelid = 'pieces_fournisseur'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Compte cité
select t.id from pieces_fournisseur t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.ajoutee_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from pieces_fournisseur t join affectations a on a.user_id = t.ajoutee_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from pieces_fournisseur t join factures_achat r on r.id = t.facture_achat_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from pieces_fournisseur t join avoirs_fournisseur r on r.id = t.avoir_fournisseur_id where r.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from pieces_fournisseur t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```

### `inventaires_ouverture`

```sql
-- Clé de sa portée
select 'inventaires_ouverture' where not exists (select 1 from pg_constraint c where c.conrelid = 'inventaires_ouverture'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Compte cité
select t.id from inventaires_ouverture t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.cree_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from inventaires_ouverture t join affectations a on a.user_id = t.cree_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Compte cité
select t.id from inventaires_ouverture t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.valide_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from inventaires_ouverture t join affectations a on a.user_id = t.valide_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from inventaires_ouverture t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```

### `lignes_inventaire_ouverture`

```sql
-- Clé de sa portée
select 'lignes_inventaire_ouverture' where not exists (select 1 from pg_constraint c where c.conrelid = 'lignes_inventaire_ouverture'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from lignes_inventaire_ouverture t join inventaires_ouverture r on r.id = t.inventaire_ouverture_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from lignes_inventaire_ouverture t join produits r on r.id = t.produit_id where r.etablissement_id <> t.etablissement_id;
```

### `mouvements_stock`

```sql
-- Clé de sa portée
select 'mouvements_stock' where not exists (select 1 from pg_constraint c where c.conrelid = 'mouvements_stock'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Compte cité
select t.id from mouvements_stock t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.cree_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from mouvements_stock t join affectations a on a.user_id = t.cree_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from mouvements_stock t join produits r on r.id = t.produit_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from mouvements_stock t join objets_rachetes r on r.id = t.objet_rachete_id where r.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from mouvements_stock t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```

### `declarations_prealables`

```sql
-- Clé de sa portée
select 'declarations_prealables' where not exists (select 1 from pg_constraint c where c.conrelid = 'declarations_prealables'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from declarations_prealables t join declarations_prealables r on r.id = t.remplacee_par where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from declarations_prealables t join users r on r.id = t.saisie_par where r.societe_id <> t.societe_id;
```

### `pieces_declaration_prealable`

```sql
-- Clé de sa portée
select 'pieces_declaration_prealable' where not exists (select 1 from pg_constraint c where c.conrelid = 'pieces_declaration_prealable'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from pieces_declaration_prealable t join declarations_prealables r on r.id = t.declaration_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from pieces_declaration_prealable t join users r on r.id = t.deposee_par where r.societe_id <> t.societe_id;
```

### `livres_police`

```sql
-- Clé de sa portée
select 'livres_police' where not exists (select 1 from pg_constraint c where c.conrelid = 'livres_police'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Établissement dans la société de la ligne
select t.id from livres_police t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from livres_police t join declarations_prealables r on r.id = t.declaration_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from livres_police t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.ouvert_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from livres_police t join affectations a on a.user_id = t.ouvert_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Compte cité
select t.id from livres_police t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.clos_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from livres_police t join affectations a on a.user_id = t.clos_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
```

### `rachats`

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

### `objets_rachetes`

```sql
-- Clé de sa portée
select 'objets_rachetes' where not exists (select 1 from pg_constraint c where c.conrelid = 'objets_rachetes'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from objets_rachetes t join rachats r on r.id = t.rachat_id where r.etablissement_id <> t.etablissement_id;
```

### `mentions_rachat`

```sql
-- Clé de sa portée
select 'mentions_rachat' where not exists (select 1 from pg_constraint c where c.conrelid = 'mentions_rachat'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from mentions_rachat t join rachats r on r.id = t.rachat_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from mentions_rachat t join objets_rachetes r on r.id = t.objet_rachete_id where r.etablissement_id <> t.etablissement_id;
-- Compte cité
select t.id from mentions_rachat t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.ecrite_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from mentions_rachat t join affectations a on a.user_id = t.ecrite_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from mentions_rachat t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```

### `pieces_rachat`

```sql
-- Clé de sa portée
select 'pieces_rachat' where not exists (select 1 from pg_constraint c where c.conrelid = 'pieces_rachat'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from pieces_rachat t join rachats r on r.id = t.rachat_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from pieces_rachat t join mentions_rachat r on r.id = t.mention_id where r.etablissement_id <> t.etablissement_id;
-- Compte cité
select t.id from pieces_rachat t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.ajoutee_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from pieces_rachat t join affectations a on a.user_id = t.ajoutee_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from pieces_rachat t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```

### `presentations_livre`

```sql
-- Clé de sa portée
select 'presentations_livre' where not exists (select 1 from pg_constraint c where c.conrelid = 'presentations_livre'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from presentations_livre t join livres_police r on r.id = t.livre_id where r.etablissement_id <> t.etablissement_id;
-- Compte cité
select t.id from presentations_livre t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.presente_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from presentations_livre t join affectations a on a.user_id = t.presente_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from presentations_livre t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```

### `connexions_pdp`

```sql
-- Clé de sa portée
select 'connexions_pdp' where not exists (select 1 from pg_constraint c where c.conrelid = 'connexions_pdp'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from connexions_pdp t join users r on r.id = t.accorde_par where r.societe_id <> t.societe_id;
```

### `adresses_reception_pdp`

```sql
-- Clé de sa portée
select 'adresses_reception_pdp' where not exists (select 1 from pg_constraint c where c.conrelid = 'adresses_reception_pdp'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Établissement dans la société de la ligne
select t.id from adresses_reception_pdp t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from adresses_reception_pdp t join connexions_pdp r on r.id = t.connexion_id where r.societe_id <> t.societe_id;
```

### `transmissions_pdp`

```sql
-- Clé de sa portée
select 'transmissions_pdp' where not exists (select 1 from pg_constraint c where c.conrelid = 'transmissions_pdp'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
```

### `types_de_charge_de_la_societe`

```sql
-- Clé de sa portée
select 'types_de_charge_de_la_societe' where not exists (select 1 from pg_constraint c where c.conrelid = 'types_de_charge_de_la_societe'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from types_de_charge_de_la_societe t join users u on u.id = t.cree_par where u.societe_id <> t.societe_id;
```

### `charges`

```sql
-- Clé de sa portée
select 'charges' where not exists (select 1 from pg_constraint c where c.conrelid = 'charges'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from charges t join users u on u.id = t.deposee_par where u.societe_id <> t.societe_id and not exists (select 1 from liens_cabinet l where l.societe_id = t.societe_id and l.cabinet_id = u.societe_id);
-- Compte cité
select t.id from charges t join users u on u.id = t.validee_par_compte where u.societe_id <> t.societe_id and not exists (select 1 from liens_cabinet l where l.societe_id = t.societe_id and l.cabinet_id = u.societe_id);
-- Compte cité
select t.id from charges t join users u on u.id = t.renvoyee_par where u.societe_id <> t.societe_id and not exists (select 1 from liens_cabinet l where l.societe_id = t.societe_id and l.cabinet_id = u.societe_id);
-- Établissement dans la société de la ligne
select t.id from charges t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from charges t join types_de_charge_de_la_societe r on r.id = t.type_de_la_societe_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from charges t join charges r on r.id = t.charge_corrigee_id where r.societe_id <> t.societe_id;
```

### `lignes_de_charge`

```sql
-- Clé de sa portée
select 'lignes_de_charge' where not exists (select 1 from pg_constraint c where c.conrelid = 'lignes_de_charge'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from lignes_de_charge t join charges r on r.id = t.charge_id where r.societe_id <> t.societe_id;
```

### `pieces_de_charge`

```sql
-- Clé de sa portée
select 'pieces_de_charge' where not exists (select 1 from pg_constraint c where c.conrelid = 'pieces_de_charge'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from pieces_de_charge t join users u on u.id = t.ajoutee_par where u.societe_id <> t.societe_id and not exists (select 1 from liens_cabinet l where l.societe_id = t.societe_id and l.cabinet_id = u.societe_id);
-- Référence entre lignes
select t.id from pieces_de_charge t join charges r on r.id = t.charge_id where r.societe_id <> t.societe_id;
```

### `credits_de_tva`

```sql
-- Clé de sa portée
select 'credits_de_tva' where not exists (select 1 from pg_constraint c where c.conrelid = 'credits_de_tva'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from credits_de_tva t join users u on u.id = t.saisi_par where u.societe_id <> t.societe_id and not exists (select 1 from liens_cabinet l where l.societe_id = t.societe_id and l.cabinet_id = u.societe_id);
-- Compte cité
select t.id from credits_de_tva t join users u on u.id = t.verifie_par where u.societe_id <> t.societe_id and not exists (select 1 from liens_cabinet l where l.societe_id = t.societe_id and l.cabinet_id = u.societe_id);
```

### `remboursements_credit_tva`

```sql
-- Clé de sa portée
select 'remboursements_credit_tva' where not exists (select 1 from pg_constraint c where c.conrelid = 'remboursements_credit_tva'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from remboursements_credit_tva t join users r on r.id = t.saisi_par where r.societe_id <> t.societe_id;
```

### `connexions_bancaires`

```sql
-- Clé de sa portée
select 'connexions_bancaires' where not exists (select 1 from pg_constraint c where c.conrelid = 'connexions_bancaires'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from connexions_bancaires t join users r on r.id = t.accordee_par where r.societe_id <> t.societe_id;
```

### `comptes_bancaires_societe`

```sql
-- Clé de sa portée
select 'comptes_bancaires_societe' where not exists (select 1 from pg_constraint c where c.conrelid = 'comptes_bancaires_societe'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from comptes_bancaires_societe t join connexions_bancaires r on r.id = t.connexion_id where r.societe_id <> t.societe_id;
```

### `operations_bancaires`

```sql
-- Clé de sa portée
select 'operations_bancaires' where not exists (select 1 from pg_constraint c where c.conrelid = 'operations_bancaires'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from operations_bancaires t join comptes_bancaires_societe r on r.id = t.compte_bancaire_id where r.societe_id <> t.societe_id;
```

### `preferences_tableau_de_bord`

```sql
-- Clé de sa portée
select 'preferences_tableau_de_bord' where not exists (select 1 from pg_constraint c where c.conrelid = 'preferences_tableau_de_bord'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from preferences_tableau_de_bord t join users r on r.id = t.user_id where r.societe_id <> t.societe_id;
```

### `actions_traitees_de_la_societe`

```sql
-- Clé de sa portée
select 'actions_traitees_de_la_societe' where not exists (select 1 from pg_constraint c where c.conrelid = 'actions_traitees_de_la_societe'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from actions_traitees_de_la_societe t join users u on u.id = t.user_id where u.societe_id <> t.societe_id;
```

### `telechargements_documents`

```sql
-- Clé de sa portée
select 'telechargements_documents' where not exists (select 1 from pg_constraint c where c.conrelid = 'telechargements_documents'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from telechargements_documents t join users u on u.id = t.demande_par where u.societe_id <> t.societe_id and not exists (select 1 from liens_cabinet l where l.societe_id = t.societe_id and l.cabinet_id = u.societe_id);
-- Référence entre lignes
select t.id from telechargements_documents t join liens_cabinet r on r.id = t.lien_id where r.societe_id <> t.societe_id;
```

### `exercices_dossier`

```sql
-- Clé de sa portée
select 'exercices_dossier' where not exists (select 1 from pg_constraint c where c.conrelid = 'exercices_dossier'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from exercices_dossier t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from exercices_dossier t join users r on r.id = t.clos_par where r.societe_id <> t.societe_id;
```

### `parametres_fiscaux_dossier`

```sql
-- Clé de sa portée
select 'parametres_fiscaux_dossier' where not exists (select 1 from pg_constraint c where c.conrelid = 'parametres_fiscaux_dossier'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from parametres_fiscaux_dossier t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from parametres_fiscaux_dossier t join users r on r.id = t.saisi_par where r.societe_id <> t.societe_id;
```

### `lettres_mission`

```sql
-- Clé de sa portée
select 'lettres_mission' where not exists (select 1 from pg_constraint c where c.conrelid = 'lettres_mission'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from lettres_mission t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from lettres_mission t join users r on r.id = t.signee_cabinet_par where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from lettres_mission t join users u on u.id = t.signee_client_par where u.societe_id <> t.societe_id and not exists (select 1 from liens_cabinet l where l.cabinet_id = t.societe_id and l.societe_id = u.societe_id);
-- Référence entre lignes
select t.id from lettres_mission t join lettres_mission r on r.id = t.remplacee_par_id where r.societe_id <> t.societe_id;
```

### `missions_dossier`

```sql
-- Clé de sa portée
select 'missions_dossier' where not exists (select 1 from pg_constraint c where c.conrelid = 'missions_dossier'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from missions_dossier t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from missions_dossier t join lettres_mission r on r.id = t.lettre_mission_id where r.societe_id <> t.societe_id;
```

### `vigilances_lcbft`

```sql
-- Clé de sa portée
select 'vigilances_lcbft' where not exists (select 1 from pg_constraint c where c.conrelid = 'vigilances_lcbft'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from vigilances_lcbft t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from vigilances_lcbft t join users r on r.id = t.revue_par where r.societe_id <> t.societe_id;
```

### `beneficiaires_effectifs`

```sql
-- Clé de sa portée
select 'beneficiaires_effectifs' where not exists (select 1 from pg_constraint c where c.conrelid = 'beneficiaires_effectifs'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from beneficiaires_effectifs t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
```

### `comptes_bancaires_dossier`

```sql
-- Clé de sa portée
select 'comptes_bancaires_dossier' where not exists (select 1 from pg_constraint c where c.conrelid = 'comptes_bancaires_dossier'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from comptes_bancaires_dossier t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from comptes_bancaires_dossier t join journaux_dossier r on r.id = t.journal_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from comptes_bancaires_dossier t join liens_cabinet r on r.id = t.lien_id where r.societe_id <> t.client_societe_id;
-- Référence entre lignes
select t.id from comptes_bancaires_dossier t join liens_cabinet r on r.id = t.lien_id where r.cabinet_id <> t.societe_id;
-- Référence entre lignes
select t.id from comptes_bancaires_dossier t join comptes_bancaires_societe r on r.id = t.compte_bancaire_id where r.societe_id <> t.client_societe_id;
```

### `comptes_dossier`

```sql
-- Clé de sa portée
select 'comptes_dossier' where not exists (select 1 from pg_constraint c where c.conrelid = 'comptes_dossier'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from comptes_dossier t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
```

### `tiers_dossier`

```sql
-- Clé de sa portée
select 'tiers_dossier' where not exists (select 1 from pg_constraint c where c.conrelid = 'tiers_dossier'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from tiers_dossier t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
```

### `journaux_dossier`

```sql
-- Clé de sa portée
select 'journaux_dossier' where not exists (select 1 from pg_constraint c where c.conrelid = 'journaux_dossier'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from journaux_dossier t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
```

### `periodes_comptables`

```sql
-- Clé de sa portée
select 'periodes_comptables' where not exists (select 1 from pg_constraint c where c.conrelid = 'periodes_comptables'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from periodes_comptables t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from periodes_comptables t join users r on r.id = t.cloturee_par where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from periodes_comptables t join exercices_dossier r on r.id = t.exercice_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from periodes_comptables t join journaux_dossier r on r.id = t.journal_id where r.societe_id <> t.societe_id;
```

### `ecritures`

```sql
-- Clé de sa portée
select 'ecritures' where not exists (select 1 from pg_constraint c where c.conrelid = 'ecritures'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from ecritures t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from ecritures t join users r on r.id = t.validee_par where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from ecritures t join users r on r.id = t.saisie_par where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from ecritures t join exercices_dossier r on r.id = t.exercice_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from ecritures t join journaux_dossier r on r.id = t.journal_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from ecritures t join pieces_dossier r on r.id = t.piece_dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from ecritures t join ecritures r on r.id = t.contre_passe_ecriture_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from ecritures t join ecritures r on r.id = t.extourne_de_id where r.societe_id <> t.societe_id;
```

### `lignes_ecriture`

```sql
-- Clé de sa portée
select 'lignes_ecriture' where not exists (select 1 from pg_constraint c where c.conrelid = 'lignes_ecriture'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from lignes_ecriture t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from lignes_ecriture t join ecritures r on r.id = t.ecriture_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from lignes_ecriture t join comptes_dossier r on r.id = t.compte_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from lignes_ecriture t join tiers_dossier r on r.id = t.tiers_id where r.societe_id <> t.societe_id;
```

### `lettrages`

```sql
-- Clé de sa portée
select 'lettrages' where not exists (select 1 from pg_constraint c where c.conrelid = 'lettrages'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from lettrages t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from lettrages t join users r on r.id = t.lettre_par where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from lettrages t join users r on r.id = t.delettre_par where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from lettrages t join comptes_dossier r on r.id = t.compte_id where r.societe_id <> t.societe_id;
```

### `lignes_lettrage`

```sql
-- Clé de sa portée
select 'lignes_lettrage' where not exists (select 1 from pg_constraint c where c.conrelid = 'lignes_lettrage'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from lignes_lettrage t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from lignes_lettrage t join lettrages r on r.id = t.lettrage_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from lignes_lettrage t join lignes_ecriture r on r.id = t.ligne_ecriture_id where r.societe_id <> t.societe_id;
```

### `pieces_dossier`

```sql
-- Clé de sa portée
select 'pieces_dossier' where not exists (select 1 from pg_constraint c where c.conrelid = 'pieces_dossier'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from pieces_dossier t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from pieces_dossier t join users r on r.id = t.deposee_par where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from pieces_dossier t join liens_cabinet r on r.id = t.lien_id where r.societe_id <> t.client_societe_id;
-- Référence entre lignes
select t.id from pieces_dossier t join liens_cabinet r on r.id = t.lien_id where r.cabinet_id <> t.societe_id;
-- Référence entre lignes
select t.id from pieces_dossier t join pieces_deposees r on r.id = t.piece_deposee_id where r.societe_id <> t.client_societe_id;
-- Référence entre lignes
select t.id from pieces_dossier t join suivis_pieces_cabinet r on r.id = t.suivi_piece_id where r.cabinet_id <> t.societe_id;
-- Référence entre lignes
select t.id from pieces_dossier t join charges r on r.id = t.charge_id where r.societe_id <> t.client_societe_id;
```

### `propositions_ecriture`

```sql
-- Clé de sa portée
select 'propositions_ecriture' where not exists (select 1 from pg_constraint c where c.conrelid = 'propositions_ecriture'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from propositions_ecriture t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from propositions_ecriture t join pieces_dossier r on r.id = t.piece_dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from propositions_ecriture t join journaux_dossier r on r.id = t.journal_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from propositions_ecriture t join tiers_dossier r on r.id = t.tiers_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from propositions_ecriture t join ecritures r on r.id = t.ecriture_id where r.societe_id <> t.societe_id;
```

### `regles_affectation`

```sql
-- Clé de sa portée
select 'regles_affectation' where not exists (select 1 from pg_constraint c where c.conrelid = 'regles_affectation'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from regles_affectation t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from regles_affectation t join users r on r.id = t.cree_par where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from regles_affectation t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
```

### `modeles_ecriture`

```sql
-- Clé de sa portée
select 'modeles_ecriture' where not exists (select 1 from pg_constraint c where c.conrelid = 'modeles_ecriture'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from modeles_ecriture t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from modeles_ecriture t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
```

### `imports_ecritures`

```sql
-- Clé de sa portée
select 'imports_ecritures' where not exists (select 1 from pg_constraint c where c.conrelid = 'imports_ecritures'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from imports_ecritures t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from imports_ecritures t join users r on r.id = t.importe_par where r.societe_id <> t.societe_id;
```

### `releves_bancaires`

```sql
-- Clé de sa portée
select 'releves_bancaires' where not exists (select 1 from pg_constraint c where c.conrelid = 'releves_bancaires'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from releves_bancaires t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from releves_bancaires t join users r on r.id = t.importe_par where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from releves_bancaires t join comptes_bancaires_dossier r on r.id = t.compte_bancaire_dossier_id where r.societe_id <> t.societe_id;
```

### `operations_bancaires_dossier`

```sql
-- Clé de sa portée
select 'operations_bancaires_dossier' where not exists (select 1 from pg_constraint c where c.conrelid = 'operations_bancaires_dossier'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from operations_bancaires_dossier t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from operations_bancaires_dossier t join comptes_bancaires_dossier r on r.id = t.compte_bancaire_dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from operations_bancaires_dossier t join releves_bancaires r on r.id = t.releve_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from operations_bancaires_dossier t join liens_cabinet r on r.id = t.lien_id where r.societe_id <> t.client_societe_id;
-- Référence entre lignes
select t.id from operations_bancaires_dossier t join liens_cabinet r on r.id = t.lien_id where r.cabinet_id <> t.societe_id;
-- Référence entre lignes
select t.id from operations_bancaires_dossier t join operations_bancaires r on r.id = t.operation_bancaire_id where r.societe_id <> t.client_societe_id;
-- Référence entre lignes
select t.id from operations_bancaires_dossier t join ecritures r on r.id = t.ecriture_id where r.societe_id <> t.societe_id;
```

### `rapprochements_bancaires`

```sql
-- Clé de sa portée
select 'rapprochements_bancaires' where not exists (select 1 from pg_constraint c where c.conrelid = 'rapprochements_bancaires'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from rapprochements_bancaires t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from rapprochements_bancaires t join users r on r.id = t.etabli_par where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from rapprochements_bancaires t join comptes_bancaires_dossier r on r.id = t.compte_bancaire_dossier_id where r.societe_id <> t.societe_id;
```

### `declarations_fiscales`

```sql
-- Clé de sa portée
select 'declarations_fiscales' where not exists (select 1 from pg_constraint c where c.conrelid = 'declarations_fiscales'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from declarations_fiscales t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from declarations_fiscales t join users u on u.id = t.accord_par where u.societe_id <> t.societe_id and not exists (select 1 from liens_cabinet l where l.cabinet_id = t.societe_id and l.societe_id = u.societe_id);
-- Compte cité
select t.id from declarations_fiscales t join users r on r.id = t.preparee_par where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from declarations_fiscales t join exercices_dossier r on r.id = t.exercice_id where r.societe_id <> t.societe_id;
```

### `valeurs_declaration`

```sql
-- Clé de sa portée
select 'valeurs_declaration' where not exists (select 1 from pg_constraint c where c.conrelid = 'valeurs_declaration'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from valeurs_declaration t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from valeurs_declaration t join declarations_fiscales r on r.id = t.declaration_id where r.societe_id <> t.societe_id;
```

### `transmissions_edi`

```sql
-- Clé de sa portée
select 'transmissions_edi' where not exists (select 1 from pg_constraint c where c.conrelid = 'transmissions_edi'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from transmissions_edi t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from transmissions_edi t join users r on r.id = t.transmise_par where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from transmissions_edi t join declarations_fiscales r on r.id = t.declaration_id where r.societe_id <> t.societe_id;
```

### `echeances_dossier`

```sql
-- Clé de sa portée
select 'echeances_dossier' where not exists (select 1 from pg_constraint c where c.conrelid = 'echeances_dossier'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from echeances_dossier t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from echeances_dossier t join declarations_fiscales r on r.id = t.declaration_id where r.societe_id <> t.societe_id;
```

### `immobilisations`

```sql
-- Clé de sa portée
select 'immobilisations' where not exists (select 1 from pg_constraint c where c.conrelid = 'immobilisations'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from immobilisations t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from immobilisations t join comptes_dossier r on r.id = t.compte_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from immobilisations t join pieces_dossier r on r.id = t.piece_dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from immobilisations t join immobilisations r on r.id = t.composant_de_id where r.societe_id <> t.societe_id;
```

### `annuites_amortissement`

```sql
-- Clé de sa portée
select 'annuites_amortissement' where not exists (select 1 from pg_constraint c where c.conrelid = 'annuites_amortissement'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from annuites_amortissement t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from annuites_amortissement t join immobilisations r on r.id = t.immobilisation_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from annuites_amortissement t join exercices_dossier r on r.id = t.exercice_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from annuites_amortissement t join ecritures r on r.id = t.ecriture_id where r.societe_id <> t.societe_id;
```

### `travaux_inventaire`

```sql
-- Clé de sa portée
select 'travaux_inventaire' where not exists (select 1 from pg_constraint c where c.conrelid = 'travaux_inventaire'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from travaux_inventaire t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from travaux_inventaire t join exercices_dossier r on r.id = t.exercice_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from travaux_inventaire t join pieces_dossier r on r.id = t.piece_dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from travaux_inventaire t join ecritures r on r.id = t.ecriture_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from travaux_inventaire t join ecritures r on r.id = t.extourne_ecriture_id where r.societe_id <> t.societe_id;
```

### `cycles_revision`

```sql
-- Clé de sa portée
select 'cycles_revision' where not exists (select 1 from pg_constraint c where c.conrelid = 'cycles_revision'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
```

### `revisions_cycle`

```sql
-- Clé de sa portée
select 'revisions_cycle' where not exists (select 1 from pg_constraint c where c.conrelid = 'revisions_cycle'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from revisions_cycle t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from revisions_cycle t join exercices_dossier r on r.id = t.exercice_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from revisions_cycle t join cycles_revision r on r.id = t.cycle_id where r.societe_id <> t.societe_id;
```

### `controles_revision`

```sql
-- Clé de sa portée
select 'controles_revision' where not exists (select 1 from pg_constraint c where c.conrelid = 'controles_revision'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from controles_revision t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from controles_revision t join revisions_cycle r on r.id = t.revision_cycle_id where r.societe_id <> t.societe_id;
```

### `visas_revision`

```sql
-- Clé de sa portée
select 'visas_revision' where not exists (select 1 from pg_constraint c where c.conrelid = 'visas_revision'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from visas_revision t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from visas_revision t join users r on r.id = t.vise_par where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from visas_revision t join revisions_cycle r on r.id = t.revision_cycle_id where r.societe_id <> t.societe_id;
```

### `feuilles_travail`

```sql
-- Clé de sa portée
select 'feuilles_travail' where not exists (select 1 from pg_constraint c where c.conrelid = 'feuilles_travail'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from feuilles_travail t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from feuilles_travail t join users r on r.id = t.redigee_par where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from feuilles_travail t join revisions_cycle r on r.id = t.revision_cycle_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from feuilles_travail t join pieces_dossier r on r.id = t.piece_dossier_id where r.societe_id <> t.societe_id;
```

### `points_en_suspens`

```sql
-- Clé de sa portée
select 'points_en_suspens' where not exists (select 1 from pg_constraint c where c.conrelid = 'points_en_suspens'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from points_en_suspens t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from points_en_suspens t join exercices_dossier r on r.id = t.exercice_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from points_en_suspens t join revisions_cycle r on r.id = t.revision_cycle_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from points_en_suspens t join exercices_dossier r on r.id = t.reporte_vers_exercice_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from points_en_suspens t join questions_dossier r on r.id = t.question_id where r.societe_id <> t.societe_id;
```

### `clotures_exercice_dossier`

```sql
-- Clé de sa portée
select 'clotures_exercice_dossier' where not exists (select 1 from pg_constraint c where c.conrelid = 'clotures_exercice_dossier'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from clotures_exercice_dossier t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from clotures_exercice_dossier t join users r on r.id = t.close_par where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from clotures_exercice_dossier t join exercices_dossier r on r.id = t.exercice_id where r.societe_id <> t.societe_id;
```

### `fec_generes`

```sql
-- Clé de sa portée
select 'fec_generes' where not exists (select 1 from pg_constraint c where c.conrelid = 'fec_generes'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from fec_generes t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from fec_generes t join users r on r.id = t.genere_par where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from fec_generes t join exercices_dossier r on r.id = t.exercice_id where r.societe_id <> t.societe_id;
```

### `correspondances_liasse_cabinet`

```sql
-- Clé de sa portée
select 'correspondances_liasse_cabinet' where not exists (select 1 from pg_constraint c where c.conrelid = 'correspondances_liasse_cabinet'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from correspondances_liasse_cabinet t join users r on r.id = t.adaptee_par where r.societe_id <> t.societe_id;
```

### `plaquettes`

```sql
-- Clé de sa portée
select 'plaquettes' where not exists (select 1 from pg_constraint c where c.conrelid = 'plaquettes'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from plaquettes t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from plaquettes t join users r on r.id = t.publiee_par where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from plaquettes t join exercices_dossier r on r.id = t.exercice_id where r.societe_id <> t.societe_id;
```

### `attestations`

```sql
-- Clé de sa portée
select 'attestations' where not exists (select 1 from pg_constraint c where c.conrelid = 'attestations'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from attestations t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from attestations t join users r on r.id = t.signee_par where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from attestations t join missions_dossier r on r.id = t.mission_id where r.societe_id <> t.societe_id;
```

### `temps_passes`

```sql
-- Clé de sa portée
select 'temps_passes' where not exists (select 1 from pg_constraint c where c.conrelid = 'temps_passes'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from temps_passes t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from temps_passes t join missions_dossier r on r.id = t.mission_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from temps_passes t join users r on r.id = t.user_id where r.societe_id <> t.societe_id;
```

### `honoraires_dossier`

```sql
-- Clé de sa portée
select 'honoraires_dossier' where not exists (select 1 from pg_constraint c where c.conrelid = 'honoraires_dossier'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from honoraires_dossier t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from honoraires_dossier t join missions_dossier r on r.id = t.mission_id where r.societe_id <> t.societe_id;
```

### `taches_dossier`

```sql
-- Clé de sa portée
select 'taches_dossier' where not exists (select 1 from pg_constraint c where c.conrelid = 'taches_dossier'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from taches_dossier t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from taches_dossier t join users r on r.id = t.assignee_a where r.societe_id <> t.societe_id;
```

### `signatures_electroniques`

```sql
-- Clé de sa portée
select 'signatures_electroniques' where not exists (select 1 from pg_constraint c where c.conrelid = 'signatures_electroniques'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from signatures_electroniques t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from signatures_electroniques t join users u on u.id = t.signataire_id where u.societe_id <> t.societe_id and not exists (select 1 from liens_cabinet l where l.cabinet_id = t.societe_id and l.societe_id = u.societe_id);
```

### `pieces_deposees`

```sql
-- Clé de sa portée
select 'pieces_deposees' where not exists (select 1 from pg_constraint c where c.conrelid = 'pieces_deposees'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from pieces_deposees t join liens_cabinet r on r.id = t.lien_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from pieces_deposees t join users r on r.id = t.deposee_par where r.societe_id <> t.societe_id;
```

### `documents_remis`

```sql
-- Clé de sa portée
select 'documents_remis' where not exists (select 1 from pg_constraint c where c.conrelid = 'documents_remis'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from documents_remis t join liens_cabinet r on r.id = t.lien_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from documents_remis t join liens_cabinet r on r.id = t.lien_id where r.cabinet_id <> t.cabinet_id;
-- Compte cité
select t.id from documents_remis t join users r on r.id = t.remis_par where r.societe_id <> t.cabinet_id;
-- Compte cité
select t.id from documents_remis t join users r on r.id = t.lu_par where r.societe_id <> t.societe_id;
-- Société visée
select t.id from documents_remis t join societes r on r.id = t.cabinet_id where r.type_activite <> 'cabinet';
```

### `questions_dossier`

```sql
-- Clé de sa portée
select 'questions_dossier' where not exists (select 1 from pg_constraint c where c.conrelid = 'questions_dossier'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from questions_dossier t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from questions_dossier t join users r on r.id = t.posee_par where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from questions_dossier t join users u on u.id = t.repondue_par where u.societe_id <> t.societe_id and not exists (select 1 from liens_cabinet l where l.cabinet_id = t.societe_id and l.societe_id = u.societe_id);
-- Référence entre lignes
select t.id from questions_dossier t join liens_cabinet r on r.id = t.lien_id where r.societe_id <> t.client_societe_id;
-- Référence entre lignes
select t.id from questions_dossier t join liens_cabinet r on r.id = t.lien_id where r.cabinet_id <> t.societe_id;
-- Référence entre lignes
select t.id from questions_dossier t join pieces_deposees r on r.id = t.piece_deposee_id where r.societe_id <> t.client_societe_id;
```

### `demandes_documents`

```sql
-- Clé de sa portée
select 'demandes_documents' where not exists (select 1 from pg_constraint c where c.conrelid = 'demandes_documents'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from demandes_documents t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from demandes_documents t join users r on r.id = t.demandee_par where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from demandes_documents t join liens_cabinet r on r.id = t.lien_id where r.societe_id <> t.client_societe_id;
-- Référence entre lignes
select t.id from demandes_documents t join liens_cabinet r on r.id = t.lien_id where r.cabinet_id <> t.societe_id;
-- Référence entre lignes
select t.id from demandes_documents t join pieces_deposees r on r.id = t.piece_deposee_id where r.societe_id <> t.client_societe_id;
```

### `fils_messages`

```sql
-- Clé de sa portée
select 'fils_messages' where not exists (select 1 from pg_constraint c where c.conrelid = 'fils_messages'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from fils_messages t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from fils_messages t join users u on u.id = t.ouvert_par where u.societe_id <> t.societe_id and not exists (select 1 from liens_cabinet l where l.cabinet_id = t.societe_id and l.societe_id = u.societe_id);
```

### `messages`

```sql
-- Clé de sa portée
select 'messages' where not exists (select 1 from pg_constraint c where c.conrelid = 'messages'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from messages t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from messages t join users u on u.id = t.auteur_id where u.societe_id <> t.societe_id and not exists (select 1 from liens_cabinet l where l.cabinet_id = t.societe_id and l.societe_id = u.societe_id);
-- Référence entre lignes
select t.id from messages t join fils_messages r on r.id = t.fil_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from messages t join liens_cabinet r on r.id = t.lien_id where r.societe_id <> t.client_societe_id;
-- Référence entre lignes
select t.id from messages t join liens_cabinet r on r.id = t.lien_id where r.cabinet_id <> t.societe_id;
-- Référence entre lignes
select t.id from messages t join pieces_deposees r on r.id = t.piece_deposee_id where r.societe_id <> t.client_societe_id;
```

### `salaries`

```sql
-- Clé de sa portée
select 'salaries' where not exists (select 1 from pg_constraint c where c.conrelid = 'salaries'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from salaries t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
```

### `contrats_travail`

```sql
-- Clé de sa portée
select 'contrats_travail' where not exists (select 1 from pg_constraint c where c.conrelid = 'contrats_travail'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from contrats_travail t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from contrats_travail t join salaries r on r.id = t.salarie_id where r.societe_id <> t.societe_id;
```

### `variables_paie`

```sql
-- Clé de sa portée
select 'variables_paie' where not exists (select 1 from pg_constraint c where c.conrelid = 'variables_paie'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from variables_paie t join liens_cabinet r on r.id = t.lien_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from variables_paie t join liens_cabinet r on r.id = t.lien_id where r.cabinet_id <> t.cabinet_id;
-- Référence entre lignes
select t.id from variables_paie t join salaries r on r.id = t.salarie_id where r.societe_id <> t.cabinet_id;
-- Référence entre lignes
select t.id from variables_paie t join pieces_deposees r on r.id = t.piece_deposee_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from variables_paie t join users r on r.id = t.saisie_par where r.societe_id <> t.societe_id;
-- Société visée
select t.id from variables_paie t join societes r on r.id = t.cabinet_id where r.type_activite <> 'cabinet';
```

### `bulletins_paie`

```sql
-- Clé de sa portée
select 'bulletins_paie' where not exists (select 1 from pg_constraint c where c.conrelid = 'bulletins_paie'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from bulletins_paie t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from bulletins_paie t join salaries r on r.id = t.salarie_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from bulletins_paie t join ecritures r on r.id = t.ecriture_id where r.societe_id <> t.societe_id;
```

### `lignes_bulletin`

```sql
-- Clé de sa portée
select 'lignes_bulletin' where not exists (select 1 from pg_constraint c where c.conrelid = 'lignes_bulletin'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from lignes_bulletin t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from lignes_bulletin t join bulletins_paie r on r.id = t.bulletin_id where r.societe_id <> t.societe_id;
```

### `declarations_sociales`

```sql
-- Clé de sa portée
select 'declarations_sociales' where not exists (select 1 from pg_constraint c where c.conrelid = 'declarations_sociales'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from declarations_sociales t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from declarations_sociales t join users r on r.id = t.deposee_par where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from declarations_sociales t join salaries r on r.id = t.salarie_id where r.societe_id <> t.societe_id;
```

### `associes`

```sql
-- Clé de sa portée
select 'associes' where not exists (select 1 from pg_constraint c where c.conrelid = 'associes'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from associes t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
```

### `operations_juridiques`

```sql
-- Clé de sa portée
select 'operations_juridiques' where not exists (select 1 from pg_constraint c where c.conrelid = 'operations_juridiques'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from operations_juridiques t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from operations_juridiques t join users r on r.id = t.preparee_par where r.societe_id <> t.societe_id;
```

### `registres_juridiques`

```sql
-- Clé de sa portée
select 'registres_juridiques' where not exists (select 1 from pg_constraint c where c.conrelid = 'registres_juridiques'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from registres_juridiques t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from registres_juridiques t join operations_juridiques r on r.id = t.operation_id where r.societe_id <> t.societe_id;
```

### `mouvements_titres`

```sql
-- Clé de sa portée
select 'mouvements_titres' where not exists (select 1 from pg_constraint c where c.conrelid = 'mouvements_titres'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from mouvements_titres t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from mouvements_titres t join operations_juridiques r on r.id = t.operation_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from mouvements_titres t join associes r on r.id = t.cedant_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from mouvements_titres t join associes r on r.id = t.cessionnaire_id where r.societe_id <> t.societe_id;
```

### `formalites`

```sql
-- Clé de sa portée
select 'formalites' where not exists (select 1 from pg_constraint c where c.conrelid = 'formalites'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from formalites t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from formalites t join operations_juridiques r on r.id = t.operation_id where r.societe_id <> t.societe_id;
```

### `travaux_conseil`

```sql
-- Clé de sa portée
select 'travaux_conseil' where not exists (select 1 from pg_constraint c where c.conrelid = 'travaux_conseil'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from travaux_conseil t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from travaux_conseil t join users r on r.id = t.redige_par where r.societe_id <> t.societe_id;
```

### `foyers_fiscaux`

```sql
-- Clé de sa portée
select 'foyers_fiscaux' where not exists (select 1 from pg_constraint c where c.conrelid = 'foyers_fiscaux'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from foyers_fiscaux t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from foyers_fiscaux t join liens_cabinet r on r.id = t.lien_id where r.societe_id <> t.client_societe_id;
-- Référence entre lignes
select t.id from foyers_fiscaux t join liens_cabinet r on r.id = t.lien_id where r.cabinet_id <> t.societe_id;
-- Compte cité
select t.id from foyers_fiscaux t join users r on r.id = t.dirigeant_id where r.societe_id <> t.client_societe_id;
```

### `membres_foyer`

```sql
-- Clé de sa portée
select 'membres_foyer' where not exists (select 1 from pg_constraint c where c.conrelid = 'membres_foyer'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from membres_foyer t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from membres_foyer t join foyers_fiscaux r on r.id = t.foyer_id where r.societe_id <> t.societe_id;
```

### `revenus_foyer`

```sql
-- Clé de sa portée
select 'revenus_foyer' where not exists (select 1 from pg_constraint c where c.conrelid = 'revenus_foyer'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from revenus_foyer t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from revenus_foyer t join foyers_fiscaux r on r.id = t.foyer_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from revenus_foyer t join dossiers_cabinet r on r.id = t.dossier_source_id where r.societe_id <> t.societe_id;
```

### `chronologies_controle`

```sql
-- Clé de sa portée
select 'chronologies_controle' where not exists (select 1 from pg_constraint c where c.conrelid = 'chronologies_controle'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from chronologies_controle t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from chronologies_controle t join missions_dossier r on r.id = t.mission_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from chronologies_controle t join pieces_dossier r on r.id = t.piece_dossier_id where r.societe_id <> t.societe_id;
```

### `biens_immobiliers`

```sql
-- Clé de sa portée
select 'biens_immobiliers' where not exists (select 1 from pg_constraint c where c.conrelid = 'biens_immobiliers'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from biens_immobiliers t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
```

### `quotes_parts`

```sql
-- Clé de sa portée
select 'quotes_parts' where not exists (select 1 from pg_constraint c where c.conrelid = 'quotes_parts'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from quotes_parts t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from quotes_parts t join biens_immobiliers r on r.id = t.bien_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from quotes_parts t join associes r on r.id = t.associe_id where r.societe_id <> t.societe_id;
```

### `fonds_dedies`

```sql
-- Clé de sa portée
select 'fonds_dedies' where not exists (select 1 from pg_constraint c where c.conrelid = 'fonds_dedies'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from fonds_dedies t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from fonds_dedies t join exercices_dossier r on r.id = t.exercice_id where r.societe_id <> t.societe_id;
```

### `perimetres_consolidation`

```sql
-- Clé de sa portée
select 'perimetres_consolidation' where not exists (select 1 from pg_constraint c where c.conrelid = 'perimetres_consolidation'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from perimetres_consolidation t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from perimetres_consolidation t join dossiers_cabinet r on r.id = t.dossier_filiale_id where r.societe_id <> t.societe_id;
```

## Tables dérivées et racine

```sql
-- autorisations_affectations : son affectation porte la société
select a.affectation_id from autorisations_affectations a left join affectations f on f.id = a.affectation_id where f.id is null;
-- evenements_transmission_pdp : sa transmission porte l'établissement
select v.id from evenements_transmission_pdp v left join transmissions_pdp t on t.id = v.transmission_pdp_id where t.id is null;
-- notifications : son compte porte la société
select n.id from notifications n left join users u on u.id = n.notifiable_id where n.notifiable_type = 'utilisateur' and u.id is null;
```

## Références polymorphes

Une colonne polymorphe enregistre le nom de `NomsPolymorphes` (l'ancien « magasin » y devient « etablissement », l'utilisateur reste « utilisateur ») ; la liste fermée ci-dessous est la seule source de PILIQI (`NomsPolymorphes`), de la maquette (`generer_schema.py` l'écrit dans `schema.js`, `nomsPolymorphes`) et de ce contrôle. La démonstration de l'ancien site disparaît avec sa table, et « affectation » s'y ajoute (le résultat du geste qui coche les autorisations d'une affectation).

| Nom polymorphe | Table |
| --- | --- |
| affectation | affectations |
| avoir | avoirs |
| avoir_fournisseur | avoirs_fournisseur |
| cabinet | cabinets |
| charge | charges |
| cloture_caisse | clotures_caisse |
| cloture_caisse_personnelle | clotures_caisse_personnelles |
| compte_expert_comptable | comptes_expert_comptable |
| credit_de_tva | credits_de_tva |
| devis | devis |
| envoi_document | envois_documents |
| etablissement | etablissements |
| facture | factures |
| facture_achat | factures_achat |
| fournisseur | fournisseurs |
| inventaire_ouverture | inventaires_ouverture |
| invitation_cabinet | invitations_cabinet |
| lien_cabinet | liens_cabinet |
| ligne_avoir | lignes_avoir |
| paiement | paiements |
| produit | produits |
| recu_paiement | recus_paiement |
| societe | societes |
| type_de_charge | types_de_charge_de_la_societe |
| utilisateur | users |

Pour chaque nom trouvé dans la colonne, la table de son modèle se lit dans cette liste, et la ligne visée doit être de la même société et, quand la table a un établissement, du même établissement. Un nom sans modèle se signale. Le gabarit vaut pour actions\_traitees.resultat, actions\_traitees\_de\_la\_societe.resultat, enregistrements\_fiscaux.document, envois\_documents.document, mouvements\_stock.source, transmissions\_pdp.transmissible et journal\_audit.cible (cette dernière peut viser une ligne d'un cabinet lié).

```sql
-- gabarit, table d'un établissement : {table}, {type}, {id}, et {table_du_nom} pour chaque {nom} trouvé
select t.id from {table} t join {table_du_nom} r on r.id = t.{id} where t.{type} = '{nom}' and r.etablissement_id is distinct from t.etablissement_id;
-- gabarit, table d'une société ; {societe_de_r} vaut r.societe_id, ou (select e.societe_id from etablissements e where e.id = r.etablissement_id) ; seul journal_audit permet un cabinet lié
select t.id from {table} t join {table_du_nom} r on r.id = t.{id} where t.{type} = '{nom}' and {societe_de_r} is distinct from t.societe_id and not exists (select 1 from liens_cabinet l where (l.cabinet_id = {societe_de_r} and l.societe_id = t.societe_id) or (l.societe_id = {societe_de_r} and l.cabinet_id = t.societe_id));
-- nom polymorphe sans modèle (liste fermée de NomsPolymorphes)
select t.id from {table} t where t.{type} is not null and t.{type} not in ({noms de NomsPolymorphes});
-- produits.dernier_mouvement_stock_id
select t.id from produits t left join mouvements_stock m on m.id = t.dernier_mouvement_stock_id where t.dernier_mouvement_stock_id is not null and m.etablissement_id is distinct from t.etablissement_id;
-- notifications : société de son compte, ou client de son cabinet, et établissement de cette société, cités par leur uuid, jamais par leur id
select n.id from notifications n left join users u on u.id = n.notifiable_id and n.notifiable_type = 'utilisateur' left join societes s on s.uuid::text = n.data::jsonb ->> 'societe' left join etablissements m on m.uuid::text = n.data::jsonb ->> 'etablissement' where u.id is null or n.data::jsonb ?| array['societe_id', 'etablissement_id'] or ((n.data::jsonb ->> 'societe') is not null and (s.id is null or (s.id <> u.societe_id and not exists (select 1 from liens_cabinet l where l.cabinet_id = u.societe_id and l.societe_id = s.id)))) or ((n.data::jsonb ->> 'etablissement') is not null and (m.id is null or m.societe_id <> coalesce(s.id, u.societe_id)));
-- telechargements_documents.etablissements
select t.id from telechargements_documents t cross join lateral jsonb_array_elements_text(t.etablissements::jsonb) as e(valeur) left join etablissements m on m.id = e.valeur::bigint where m.societe_id is distinct from t.societe_id;
-- questions_dossier.cible : une ligne du même dossier du cabinet
select t.id from questions_dossier t where not exists (select 1 from pieces_dossier r where t.cible_type = 'piece' and r.id = t.cible_id and r.societe_id = t.societe_id and r.dossier_id = t.dossier_id union all select 1 from operations_bancaires_dossier r where t.cible_type = 'operation_bancaire' and r.id = t.cible_id and r.societe_id = t.societe_id and r.dossier_id = t.dossier_id union all select 1 from ecritures r where t.cible_type = 'ecriture' and r.id = t.cible_id and r.societe_id = t.societe_id and r.dossier_id = t.dossier_id union all select 1 from revisions_cycle r where t.cible_type = 'revision' and r.id = t.cible_id and r.societe_id = t.societe_id and r.dossier_id = t.dossier_id);
-- demandes_documents.cible : une ligne du même dossier du cabinet
select t.id from demandes_documents t where not exists (select 1 from operations_bancaires_dossier r where t.cible_type = 'operation_bancaire' and r.id = t.cible_id and r.societe_id = t.societe_id and r.dossier_id = t.dossier_id union all select 1 from pieces_dossier r where t.cible_type = 'piece_manquante' and r.id = t.cible_id and r.societe_id = t.societe_id and r.dossier_id = t.dossier_id union all select 1 from points_en_suspens r where t.cible_type = 'question_revision' and r.id = t.cible_id and r.societe_id = t.societe_id and r.dossier_id = t.dossier_id union all select 1 from ecritures r where t.cible_type = 'ecriture' and r.id = t.cible_id and r.societe_id = t.societe_id and r.dossier_id = t.dossier_id);
-- signatures_electroniques.document : une ligne du même dossier du cabinet (la lettre d'affirmation est un document de la clôture de l'exercice)
select t.id from signatures_electroniques t where not exists (select 1 from lettres_mission r where t.document_type = 'lettre_mission' and r.id = t.document_id and r.societe_id = t.societe_id and r.dossier_id = t.dossier_id union all select 1 from operations_juridiques r where t.document_type in ('proces_verbal', 'acte') and r.id = t.document_id and r.societe_id = t.societe_id and r.dossier_id = t.dossier_id union all select 1 from clotures_exercice_dossier r where t.document_type = 'lettre_affirmation' and r.id = t.document_id and r.societe_id = t.societe_id and r.dossier_id = t.dossier_id union all select 1 from attestations r where t.document_type = 'attestation' and r.id = t.document_id and r.societe_id = t.societe_id and r.dossier_id = t.dossier_id);
```

## Ventes et encaissements

Chaque vente émise et chaque encaissement qui n'est pas une contre-passation est au nom d'un compte autorisé à vendre dans son établissement : un membre de cet établissement (son affectation, ou l'établissement de son identifiant, que garde un compte retiré) ou un administrateur qui l'a dans sa portée ; jamais le propriétaire, un compte d'un cabinet ni un expert-comptable déclaré. À revoir après l'étude des types d'activité (le propriétaire qui vend).

```sql
-- factures émises (ticket ou facture)
select t.id from factures t join etablissements m on m.id = t.etablissement_id left join users u on u.id = t.cree_par where t.numero is not null and (u.id is null or not (u.societe_id = m.societe_id and ((u.role_societe = 'membre' and (exists (select 1 from affectations a where a.user_id = u.id and a.role is not null and a.etablissement_id = m.id) or exists (select 1 from identifiants i where i.user_id = u.id and i.etablissement_id = m.id))) or (u.role_societe = 'administrateur' and exists (select 1 from affectations a where a.user_id = u.id and a.role is null and (a.etablissement_id is null or a.etablissement_id = m.id))))));
-- paiements (hors contre-passation)
select t.id from paiements t join etablissements m on m.id = t.etablissement_id left join users u on u.id = t.cree_par where t.contre_passe_paiement_id is null and (u.id is null or not (u.societe_id = m.societe_id and ((u.role_societe = 'membre' and (exists (select 1 from affectations a where a.user_id = u.id and a.role is not null and a.etablissement_id = m.id) or exists (select 1 from identifiants i where i.user_id = u.id and i.etablissement_id = m.id))) or (u.role_societe = 'administrateur' and exists (select 1 from affectations a where a.user_id = u.id and a.role is null and (a.etablissement_id is null or a.etablissement_id = m.id))))));
```

## Chaînes

```sql
-- enregistrements_fiscaux : chaque maillon suit le précédent de sa chaîne, dans son établissement
select e.id from enregistrements_fiscaux e where e.sequence > (select min(f.sequence) from enregistrements_fiscaux f where f.etablissement_id = e.etablissement_id and f.chaine = e.chaine) and not exists (select 1 from enregistrements_fiscaux p where p.etablissement_id = e.etablissement_id and p.chaine = e.chaine and p.sequence = e.sequence - 1 and p.signature = e.signature_precedente);
-- tetes_registre_fiscal : la tête de chaque chaîne est son dernier maillon, dans son établissement
select t.id from tetes_registre_fiscal t cross join lateral jsonb_each(coalesce(t.chaines::jsonb, '{}'::jsonb)) as c(key, value) where (c.value ->> 'sequence')::bigint > 0 and not exists (select 1 from enregistrements_fiscaux e where e.etablissement_id = t.etablissement_id and e.chaine = c.key and e.sequence = (c.value ->> 'sequence')::bigint and e.signature = c.value ->> 'signature');
-- tetes_journal_audit : la tête de chaque chaîne est sa dernière entrée, dans sa société et son établissement
select t.id from tetes_journal_audit t where not (t.reprise_sequence is not distinct from t.sequence and t.reprise_empreinte is not distinct from t.empreinte) and not exists (select 1 from journal_audit j where j.societe_id = t.societe_id and j.etablissement_id is not distinct from t.etablissement_id and j.categorie = t.categorie and j.sequence = t.sequence and j.empreinte = t.empreinte);
-- ecritures : numéros sans trou par dossier, journal et exercice (EF-M02-08)
select t.id from ecritures t where t.statut = 'validee' and t.numero > 1 and not exists (select 1 from ecritures p where p.societe_id = t.societe_id and p.dossier_id = t.dossier_id and p.journal_id = t.journal_id and p.exercice_id = t.exercice_id and p.numero = t.numero - 1);
```

## Lien et pont

```sql
-- suivis_pieces_cabinet : l'établissement de la pièce est ouvert au lien
select t.id from suivis_pieces_cabinet t join liens_cabinet l on l.id = t.lien_id where not (l.tous_les_etablissements or exists (select 1 from etablissements_cabinet o where o.lien_id = t.lien_id and o.etablissement_id = t.etablissement_id));
-- dossiers_cabinet : le lien du dossier est un lien de ce cabinet
select t.id from dossiers_cabinet t join liens_cabinet l on l.id = t.lien_id where l.cabinet_id <> t.societe_id;
```

## Clés composées

Toute référence d'une table d'un établissement vers une autre table d'un établissement, et toute référence vers une fiche de la société, est une clé composée validée ; le contrôle liste chaque clé attendue (« Clés étrangères » de chaque table ci-dessus) et refuse son absence :

```sql
select conrelid::regclass, conname from pg_constraint where contype = 'f' and not convalidated;
select c.conrelid::regclass, c.conname from pg_constraint c join pg_attribute a on a.attrelid = c.conrelid and a.attnum = c.conkey[1] where c.contype = 'f' and array_length(c.conkey, 1) = 1 and a.attname <> 'etablissement_id' and a.attname <> 'societe_id' and c.confrelid in (select attrelid from pg_attribute where attname = 'etablissement_id') and c.conrelid in (select attrelid from pg_attribute where attname = 'etablissement_id');
```

Toute clé d'une table d'une société ou d'un établissement vers une table d'une société (users comprise) porte la société de la ligne (« Notation », en tête de `0-index.md`) : le contrôle refuse toute clé simple vers une table qui a societe_id, hors la clé etablissement_id d'une table d'un établissement sans societe_id et les quatorze clés simples déclarées, chacune gardée par son déclencheur :

```sql
select c.conrelid::regclass, c.conname from pg_constraint c join pg_attribute a on a.attrelid = c.conrelid and a.attnum = c.conkey[1] where c.contype = 'f' and array_length(c.conkey, 1) = 1 and a.attname not in ('societe_id', 'cabinet_id', 'client_societe_id') and c.confrelid in (select attrelid from pg_attribute where attname = 'societe_id' and not attisdropped) and c.conrelid in (select attrelid from pg_attribute where attname in ('societe_id', 'etablissement_id') and not attisdropped) and not (a.attname = 'etablissement_id' and c.conrelid not in (select attrelid from pg_attribute where attname = 'societe_id' and not attisdropped)) and c.conname not in ('charges_renvoyee_par_foreign', 'charges_validee_par_compte_foreign', 'declarations_fiscales_accord_par_foreign', 'fils_messages_ouvert_par_foreign', 'journal_audit_auteur_id_foreign', 'lettres_mission_signee_client_par_foreign', 'liens_cabinet_demande_par_foreign', 'liens_cabinet_repondu_par_foreign', 'liens_cabinet_termine_par_foreign', 'messages_auteur_id_foreign', 'questions_dossier_repondue_par_foreign', 'remboursements_credit_tva_saisi_par_foreign', 'signatures_electroniques_signataire_id_foreign', 'telechargements_documents_demande_par_foreign');
```

## Déclencheurs

Chaque garde de la colonne « Déclencheurs » est présente, activée, dans la liste `DECLENCHEURS` de sa table, et sa fonction fixe `search_path=pg_catalog, public, pg_temp` :

```sql
select t.tgrelid::regclass, t.tgname from pg_trigger t where not t.tgisinternal and t.tgenabled = 'D';
select p.proname from pg_proc p join pg_trigger t on t.tgfoid = p.oid where not t.tgisinternal and not coalesce(p.proconfig, '{}') @> array['search_path=pg_catalog, public, pg_temp'];
```

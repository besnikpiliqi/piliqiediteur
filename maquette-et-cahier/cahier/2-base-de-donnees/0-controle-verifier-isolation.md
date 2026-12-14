# Contrôle : `app:verifier-isolation`

La commande vérifie chaque nuit, en production comme en développement, toute la base, par Laravel et par SQL, et prévient l'éditeur au moindre problème. Chaque contrôle SQL ci-dessous doit rendre zéro ligne. Ils suivent la forme des contrôles d'aujourd'hui : « Établissements dans leur société », « Références entre lignes », « Comptes cités », « Références polymorphes », « Ventes et encaissements », « Chaînes », « Clés composées », « Déclencheurs ». Les contrôles Laravel « Portée des modèles » et « Ce que chaque compte voit » couvrent les mêmes tables.

## Tables connues

Toute table de la base a sa portée dans `ReglesDIsolation::PORTEES` ; une table sans portée est signalée. Les tables supprimées en sortent, avec `TABLES_DE_LA_DEMONSTRATION`.

| Table | Portée | Déclencheurs attendus |
| --- | --- | --- |
| `societes` | RACINE | 6 |
| `regimes_tva_societe` | SOCIETE | 3 |
| `etablissements` | SOCIETE | 11 |
| `users` | SOCIETE | 4 |
| `doubles_authentifications` | SOCIETE | 0 |
| `codes_de_secours` | SOCIETE | 1 |
| `identifiants` | SOCIETE | 2 |
| `sirets_etablissements` | SOCIETE | 2 |
| `periodes_activite` | ETABLISSEMENT | 3 |
| `affectations` | SOCIETE | 4 |
| `autorisations_affectations` | DERIVEE | 2 |
| `autorisations_societe` | SOCIETE | 2 |
| `referentiel_autorisations_etablissement` | GLOBALE | 0 |
| `referentiel_autorisations_societe` | GLOBALE | 0 |
| `demandes_inscription` | GLOBALE | 0 |
| `transmissions_propriete` | SOCIETE | 0 |
| `sequences_documents` | ETABLISSEMENT | 0 |
| `jetons_api` | SOCIETE | 6 |
| `autorisations_jetons_api` | SOCIETE | 4 |
| `journal_audit` | SOCIETE | 4 |
| `tetes_journal_audit` | SOCIETE | 2 |
| `traces_audit` | SOCIETE | 3 |
| `verifications_societe` | SOCIETE | 3 |
| `codes_confirmation` | SOCIETE | 2 |
| `pieces_verification` | SOCIETE | 2 |
| `ecarts_sirene` | SOCIETE | 0 |
| `changements_fin_exercice` | SOCIETE | 3 |
| `echanges_interfaces` | SOCIETE | 3 |
| `fichiers_en_controle` | ETABLISSEMENT | 3 |
| `fichiers_en_controle_societe` | SOCIETE | 3 |
| `abonnements` | SOCIETE | 6 |
| `suspensions_societe` | SOCIETE | 6 |
| `moyens_paiement_abonnement` | SOCIETE | 4 |
| `series_factures_editeur` | SOCIETE | 3 |
| `factures_editeur` | SOCIETE | 7 |
| `lignes_facture_editeur` | SOCIETE | 4 |
| `paiements_factures_editeur` | SOCIETE | 4 |
| `relances_factures_editeur` | SOCIETE | 4 |
| `demandes_personnes` | SOCIETE | 3 |
| `exports_personnes` | SOCIETE | 2 |
| `violations_signalees` | SOCIETE | 2 |
| `adresses_webhooks` | SOCIETE | 5 |
| `envois_webhooks` | SOCIETE | 4 |
| `appels_api` | SOCIETE | 3 |
| `cabinets` | SOCIETE | 3 |
| `dossiers_cabinet` | SOCIETE | 3 |
| `equipes_dossier` | SOCIETE | 2 |
| `invitations_cabinet` | SOCIETE | 1 |
| `invitations_cabinet_etablissements` | SOCIETE | 1 |
| `liens_cabinet` | SOCIETE | 6 |
| `autorisations_cabinet` | SOCIETE | 0 |
| `referentiel_autorisations_cabinet` | GLOBALE | 0 |
| `partages_dossier` | SOCIETE | 1 |
| `referentiel_partages_dossier` | GLOBALE | 0 |
| `etablissements_cabinet` | SOCIETE | 2 |
| `comptes_expert_comptable` | SOCIETE | 3 |
| `suivis_pieces_cabinet` | SOCIETE | 1 |
| `questions_pieces` | SOCIETE | 2 |
| `clients` | ETABLISSEMENT | 1 |
| `fournisseurs` | SOCIETE | 10 |
| `rib_fournisseurs` | SOCIETE | 3 |
| `pieces_jointes_fournisseurs` | SOCIETE | 3 |
| `produits` | ETABLISSEMENT | 5 |
| `services` | ETABLISSEMENT | 1 |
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
| `visas_detaxe` | ETABLISSEMENT | 4 |
| `annulations_preuve_operation` | ETABLISSEMENT | 3 |
| `annulations_bordereau_detaxe` | ETABLISSEMENT | 3 |
| `recus_paiement` | ETABLISSEMENT | 3 |
| `paiements` | ETABLISSEMENT | 4 |
| `paiement_allocations` | ETABLISSEMENT | 3 |
| `lignes_recu_paiement` | ETABLISSEMENT | 3 |
| `avoirs` | ETABLISSEMENT | 2 |
| `lignes_avoir` | ETABLISSEMENT | 1 |
| `avoir_allocations` | ETABLISSEMENT | 4 |
| `paniers_caisse` | ETABLISSEMENT | 0 |
| `envois_documents` | ETABLISSEMENT | 0 |
| `tetes_registre_fiscal` | ETABLISSEMENT | 0 |
| `enregistrements_fiscaux` | ETABLISSEMENT | 5 |
| `traces_evenements` | ETABLISSEMENT | 3 |
| `actions_traitees` | ETABLISSEMENT | 0 |
| `liens_des_devis` | ETABLISSEMENT | 0 |
| `reponses_des_devis` | ETABLISSEMENT | 3 |
| `comptes_paiement_en_ligne` | ETABLISSEMENT | 6 |
| `liens_paiement` | ETABLISSEMENT | 6 |
| `paiements_en_ligne` | ETABLISSEMENT | 6 |
| `remboursements_signales` | ETABLISSEMENT | 4 |
| `versements_prestataire` | ETABLISSEMENT | 4 |
| `factures_achat` | ETABLISSEMENT | 5 |
| `lignes_achat` | ETABLISSEMENT | 1 |
| `avoirs_fournisseur` | ETABLISSEMENT | 2 |
| `lignes_avoir_fournisseur` | ETABLISSEMENT | 0 |
| `taux_factures_achat` | ETABLISSEMENT | 0 |
| `taux_avoirs_fournisseur` | ETABLISSEMENT | 0 |
| `pieces_fournisseur` | ETABLISSEMENT | 4 |
| `frais_approche_achat` | ETABLISSEMENT | 4 |
| `inventaires_ouverture` | ETABLISSEMENT | 2 |
| `lignes_inventaire_ouverture` | ETABLISSEMENT | 0 |
| `mouvements_stock` | ETABLISSEMENT | 8 |
| `categories_produits` | ETABLISSEMENT | 2 |
| `unites_produits` | ETABLISSEMENT | 3 |
| `fiches_stock` | ETABLISSEMENT | 11 |
| `lignes_fiche_stock` | ETABLISSEMENT | 6 |
| `pieces_fiche_stock` | ETABLISSEMENT | 4 |
| `totaux_ajustements_stock_jour` | ETABLISSEMENT | 2 |
| `imports_fichiers` | ETABLISSEMENT | 6 |
| `lignes_import_fichier` | ETABLISSEMENT | 3 |
| `imports_fournisseurs` | SOCIETE | 5 |
| `lignes_import_fournisseurs` | SOCIETE | 3 |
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
| `ca3_societe` | SOCIETE | 3 |
| `connexions_bancaires` | SOCIETE | 1 |
| `comptes_bancaires_societe` | SOCIETE | 0 |
| `operations_bancaires` | SOCIETE | 3 |
| `preferences_tableau_de_bord` | SOCIETE | 0 |
| `actions_traitees_de_la_societe` | SOCIETE | 0 |
| `telechargements_documents` | SOCIETE | 2 |
| `notifications` | SOCIETE | 0 |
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
| `ecritures` | SOCIETE | 5 |
| `lignes_ecriture` | SOCIETE | 1 |
| `lettrages` | SOCIETE | 4 |
| `lignes_lettrage` | SOCIETE | 5 |
| `pieces_dossier` | SOCIETE | 1 |
| `propositions_ecriture` | SOCIETE | 0 |
| `regles_affectation` | SOCIETE | 0 |
| `modeles_ecriture` | SOCIETE | 0 |
| `imports_ecritures` | SOCIETE | 0 |
| `releves_bancaires` | SOCIETE | 0 |
| `operations_bancaires_dossier` | SOCIETE | 0 |
| `rapprochements_bancaires` | SOCIETE | 3 |
| `declarations_fiscales` | SOCIETE | 3 |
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
| `honoraires_a_facturer` | SOCIETE | 4 |
| `taches_dossier` | SOCIETE | 0 |
| `signatures_electroniques` | SOCIETE | 1 |
| `pieces_deposees` | SOCIETE | 3 |
| `documents_remis` | SOCIETE | 3 |
| `questions_dossier` | SOCIETE | 1 |
| `demandes_documents` | SOCIETE | 1 |
| `fils_messages` | SOCIETE | 1 |
| `messages` | SOCIETE | 4 |
| `pieces_jointes_cabinet` | SOCIETE | 2 |
| `lectures_fils` | SOCIETE | 1 |
| `fils_declaration` | SOCIETE | 2 |
| `messages_declaration` | SOCIETE | 4 |
| `demandes_declaration` | SOCIETE | 2 |
| `questions_dossier_declaration` | SOCIETE | 2 |
| `salaries` | SOCIETE | 0 |
| `contrats_travail` | SOCIETE | 0 |
| `variables_paie` | SOCIETE | 4 |
| `totaux_paie_mois` | SOCIETE | 5 |
| `lignes_paie_mois` | SOCIETE | 3 |
| `pieces_paie` | SOCIETE | 3 |
| `dsn_societe` | SOCIETE | 4 |
| `reglages_missions_societe` | SOCIETE | 4 |
| `bulletins_paie` | SOCIETE | 1 |
| `lignes_bulletin` | SOCIETE | 0 |
| `declarations_sociales` | SOCIETE | 0 |
| `associes` | SOCIETE | 3 |
| `decisions_associes` | SOCIETE | 4 |
| `distributions` | SOCIETE | 4 |
| `lignes_distribution` | SOCIETE | 4 |
| `operations_juridiques` | SOCIETE | 0 |
| `registres_juridiques` | SOCIETE | 3 |
| `mouvements_titres` | SOCIETE | 3 |
| `formalites` | SOCIETE | 0 |
| `travaux_conseil` | SOCIETE | 0 |
| `estimations_is` | SOCIETE | 3 |
| `estimations_is_societe` | SOCIETE | 3 |
| `paiements_sous_mandat` | SOCIETE | 3 |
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
| `sous_traitants_ulterieurs` | GLOBALE | 0 |
| `formules_abonnement` | GLOBALE | 4 |
| `migrations` | TECHNIQUE | 0 |
| `operateurs_editeur` | GLOBALE | 4 |
| `cles_securite_editeur` | GLOBALE | 0 |
| `gestes_a_deux` | GLOBALE | 4 |
| `actions_traitees_editeur` | GLOBALE | 0 |
| `journal_editeur` | GLOBALE | 4 |
| `tetes_journal_editeur` | GLOBALE | 2 |
| `ouvertures_editeur` | SOCIETE | 4 |
| `lectures_ouverture` | SOCIETE | 4 |
| `demandes_recuperation` | GLOBALE | 3 |
| `pieces_demande_recuperation` | GLOBALE | 2 |
| `recuperations_propriete` | SOCIETE | 4 |
| `journaux_systeme` | GLOBALE | 3 |
| `violations_editeur` | GLOBALE | 2 |
| `modeles_attestation_editeur` | GLOBALE | 3 |
| `attestations_editeur` | ETABLISSEMENT | 3 |
| `sessions_editeur` | TECHNIQUE | 0 |
| `maintenances` | GLOBALE | 3 |

Tables de l'éditeur (étude de la partie 25) : `operateurs_editeur`, `cles_securite_editeur`, `gestes_a_deux`, `actions_traitees_editeur`, `journal_editeur`, `tetes_journal_editeur`, `demandes_recuperation`, `pieces_demande_recuperation`, `journaux_systeme`, `violations_editeur` et `modeles_attestation_editeur` sont de portée `GLOBALE` : elles appartiennent à l'éditeur, à aucune société, et aucun écran ni aucune requête d'une société ne les lit ; `sessions_editeur` est technique. `journal_editeur` seule cite une société, par `societe_id` → societes (id), et un établissement, par la clé composée (societe_id, etablissement_id) → etablissements (societe_id, id) ; sa ligne n'en devient pas une ligne de la société, son « Contrôle de la nuit » vérifie l'établissement dans la société de la ligne, et « Clés composées » la couvre, comme toute table qui a `societe_id`. `gestes_a_deux` ne cite la société et l'établissement visés que par leur uuid, dans son contenu, pour que les tables qui citent un geste le fassent par une clé simple. `ouvertures_editeur`, `lectures_ouverture` et `recuperations_propriete` sont des tables de la société qu'elles visent, `attestations_editeur` une table d'un établissement, contrôlées comme les autres.

Table de l'éditeur (étude de la partie 26) : `maintenances` est de portée `GLOBALE` : elle appartient à l'éditeur, à aucune société ; elle n'a ni `societe_id` ni `etablissement_id`, ne porte aucune donnée d'une société ni donnée personnelle, et tout espace la lit pour le bandeau et la page de maintenance sans que ce soit une lecture hors portée ; « Tables connues » vérifie qu'elle n'a aucune de ces deux colonnes, comme pour toute table du site.

## Contrôles par table

Pour chaque table d'un établissement, d'une société, d'un lien ou du cabinet : la clé de sa portée, puis chaque référence. Une table d'un établissement qui cite un compte refuse aussi un expert-comptable déclaré, compte de la société sans établissement (décision du 7 décembre 2026), sauf la colonne qui inscrit sa lecture au journal des événements (S12) ; un compte d'un cabinet n'est d'aucune société cliente, et le contrôle de la société le refuse dans les établissements d'un client, un membre du cabinet n'agissant que dans les établissements de son cabinet.

Les contrôles de chaque table sont dans le fichier de sa table, sous « ## Contrôle de la nuit » ; le fichier commun ne garde que ce qui n'est propre à aucune table.

## Tables dérivées et racine

Les contrôles de cette section sont dans « ## Contrôle de la nuit » du fichier de chaque table, sous le commentaire `-- Tables dérivées et racine` : `autorisations_affectations`, `evenements_transmission_pdp` ; `notifications` est de portée `SOCIETE` depuis l'étude de la partie 26, et ses contrôles sont ceux d'une table d'une société.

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
| demande_declaration | demandes_declaration |
| demande_document | demandes_documents |
| devis | devis |
| envoi_document | envois_documents |
| etablissement | etablissements |
| facture | factures |
| facture_achat | factures_achat |
| fiche_stock | fiches_stock |
| fil_declaration | fils_declaration |
| fil_messages | fils_messages |
| fournisseur | fournisseurs |
| frais_approche_achat | frais_approche_achat |
| inventaire_ouverture | inventaires_ouverture |
| invitation_cabinet | invitations_cabinet |
| lien_cabinet | liens_cabinet |
| ligne_avoir | lignes_avoir |
| message | messages |
| message_declaration | messages_declaration |
| ouverture_editeur | ouvertures_editeur |
| paiement | paiements |
| periode_activite | periodes_activite |
| piece_deposee | pieces_deposees |
| piece_jointe_cabinet | pieces_jointes_cabinet |
| produit | produits |
| question_dossier | questions_dossier |
| question_dossier_declaration | questions_dossier_declaration |
| question_piece | questions_pieces |
| recu_paiement | recus_paiement |
| recuperation_propriete | recuperations_propriete |
| societe | societes |
| type_de_charge | types_de_charge_de_la_societe |
| utilisateur | users |

Pour chaque nom trouvé dans la colonne, la table de son modèle se lit dans cette liste, et la ligne visée doit être de la même société et, quand la table a un établissement, du même établissement. Un nom sans modèle se signale. Le gabarit vaut pour actions\_traitees.resultat, actions\_traitees\_de\_la\_societe.resultat, enregistrements\_fiscaux.document, envois\_documents.document, mouvements\_stock.source, transmissions\_pdp.transmissible et journal\_audit.cible (cette dernière peut viser une ligne d'un cabinet lié, comme actions\_traitees\_de\_la\_societe.resultat pour le geste d'un compte de la société cliente dans les échanges de son dossier : étude de la partie 15, M15.40).

```sql
-- gabarit, table d'un établissement : {table}, {type}, {id}, et {table_du_nom} pour chaque {nom} trouvé
select t.id from {table} t join {table_du_nom} r on r.id = t.{id} where t.{type} = '{nom}' and r.etablissement_id is distinct from t.etablissement_id;
-- gabarit, table d'une société ; {societe_de_r} vaut r.societe_id, ou (select e.societe_id from etablissements e where e.id = r.etablissement_id) ; seuls journal_audit et actions_traitees_de_la_societe permettent un cabinet lié
select t.id from {table} t join {table_du_nom} r on r.id = t.{id} where t.{type} = '{nom}' and {societe_de_r} is distinct from t.societe_id and not exists (select 1 from liens_cabinet l where (l.cabinet_id = {societe_de_r} and l.societe_id = t.societe_id) or (l.societe_id = {societe_de_r} and l.cabinet_id = t.societe_id));
-- nom polymorphe sans modèle (liste fermée de NomsPolymorphes)
select t.id from {table} t where t.{type} is not null and t.{type} not in ({noms de NomsPolymorphes});
```

Les contrôles de cette section qui ne visent qu'une table sont dans « ## Contrôle de la nuit » du fichier de la table, sous le commentaire `-- Références polymorphes` : `produits`, `notifications`, `telechargements_documents`, `questions_dossier`, `demandes_documents`, `signatures_electroniques`, `demandes_declaration`, `questions_dossier_declaration`.

## Ventes et encaissements

Chaque vente émise et chaque encaissement qui n'est pas une contre-passation est au nom d'un compte autorisé à vendre dans son établissement : un membre de cet établissement (son affectation, ou l'établissement de son identifiant, que garde un compte retiré) ou un administrateur qui l'a dans sa portée ; jamais le propriétaire, un compte d'un cabinet ni un expert-comptable déclaré. À revoir après l'étude des types d'activité (le propriétaire qui vend).

Les contrôles de cette section sont dans « ## Contrôle de la nuit » du fichier de chaque table, sous le commentaire `-- Ventes et encaissements` : `factures`, `paiements`.

## Chaînes

Les contrôles de cette section sont dans « ## Contrôle de la nuit » du fichier de chaque table, sous le commentaire `-- Chaînes` : `enregistrements_fiscaux`, `tetes_registre_fiscal`, `tetes_journal_audit`, `ecritures`, `tetes_journal_editeur`.

## Lien et pont

Les contrôles de cette section sont dans « ## Contrôle de la nuit » du fichier de chaque table, sous le commentaire `-- Lien et pont` : `suivis_pieces_cabinet`, `dossiers_cabinet`, `lectures_fils`.

## Clés composées

Toute référence d'une table d'un établissement vers une autre table d'un établissement, et toute référence vers une fiche de la société, est une clé composée validée ; le contrôle liste chaque clé attendue (« Clés étrangères » de chaque table ci-dessus) et refuse son absence :

```sql
select conrelid::regclass, conname from pg_constraint where contype = 'f' and not convalidated;
select c.conrelid::regclass, c.conname from pg_constraint c join pg_attribute a on a.attrelid = c.conrelid and a.attnum = c.conkey[1] where c.contype = 'f' and array_length(c.conkey, 1) = 1 and a.attname <> 'etablissement_id' and a.attname <> 'societe_id' and c.confrelid in (select attrelid from pg_attribute where attname = 'etablissement_id') and c.conrelid in (select attrelid from pg_attribute where attname = 'etablissement_id');
```

Toute clé d'une table d'une société ou d'un établissement vers une table d'une société (users comprise) porte la société de la ligne (« Notation », en tête de `0-index.md`) : le contrôle refuse toute clé simple vers une table qui a societe_id, hors la clé etablissement_id d'une table d'un établissement sans societe_id et les onze clés simples déclarées, chacune gardée par son déclencheur :

```sql
select c.conrelid::regclass, c.conname from pg_constraint c join pg_attribute a on a.attrelid = c.conrelid and a.attnum = c.conkey[1] where c.contype = 'f' and array_length(c.conkey, 1) = 1 and a.attname not in ('societe_id', 'cabinet_id', 'client_societe_id') and c.confrelid in (select attrelid from pg_attribute where attname = 'societe_id' and not attisdropped) and c.conrelid in (select attrelid from pg_attribute where attname in ('societe_id', 'etablissement_id') and not attisdropped) and not (a.attname = 'etablissement_id' and c.conrelid not in (select attrelid from pg_attribute where attname = 'societe_id' and not attisdropped)) and c.conname not in ('charges_renvoyee_par_foreign', 'charges_validee_par_compte_foreign', 'declarations_fiscales_accord_par_foreign', 'journal_audit_auteur_id_foreign', 'lettres_mission_signee_client_par_foreign', 'liens_cabinet_demande_par_foreign', 'liens_cabinet_repondu_par_foreign', 'liens_cabinet_termine_par_foreign', 'remboursements_credit_tva_saisi_par_foreign', 'signatures_electroniques_signataire_id_foreign', 'telechargements_documents_demande_par_foreign');
```

Toute référence d'une table de la comptabilité d'un dossier du cabinet vers une autre table du même dossier (exercices, journaux, comptes, tiers, périodes, écritures et leurs lignes, lettrages, pièces, propositions, relevés, opérations bancaires, états de rapprochement, comptes bancaires) est une clé composée (societe_id, dossier_id, x_id) vers une unicité (societe_id, dossier_id, id), et le contrôle de la nuit de chacune refuse une ligne dont la voisine est d'un autre dossier (étude de la partie 16, M16.44).

## Déclencheurs

Chaque garde de la colonne « Déclencheurs » est présente, activée, dans la liste `DECLENCHEURS` de sa table, et sa fonction fixe `search_path=pg_catalog, public, pg_temp` :

```sql
select t.tgrelid::regclass, t.tgname from pg_trigger t where not t.tgisinternal and t.tgenabled = 'D';
select p.proname from pg_proc p join pg_trigger t on t.tgfoid = p.oid where not t.tgisinternal and not coalesce(p.proconfig, '{}') @> array['search_path=pg_catalog, public, pg_temp'];
```

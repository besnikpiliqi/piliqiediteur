> Ce fichier précède les corrections faites à la main après la vérification : les chiffres et les décisions à jour sont dans tri-detail.md.

# Tri des tables du groupe B (société, commun, technique, accès, site public)

## Compte

- Avant : 97 tables vivantes dans le groupe B (102 lignes de l'inventaire, moins les 5 tables à ajouter).
- Après W31 seul : 95 tables, car `ca3_societe` et `estimations_is_societe` sont fondues. Ces deux départs sont déjà dans les 280 tables de W31 : ils ne se comptent pas deux fois.
- Après ce tri : 84 tables gardées et 13 qui partent.
  - 7 tables sont fondues, dont les 2 de W31.
  - 6 tables deviennent des colonnes.
  - Aucune table n'est retirée.
- Sans les ajouts : 97 → 84 (−13).
- 15 tables à ajouter, que demandent W31 ou une règle :
  - 4 viennent de W31 ;
  - 3 sont nommées par la règle de la commission ;
  - 8 sont absentes du plan alors qu'une règle a besoin d'elles.
- **Total : 99 tables** (84 + 15).
- Une 8e fusion, `liasses_preparees` dans `comptes_annuels`, porte sur une table qui restait à ajouter. Le fichier `tri-B.tsv` a donc 8 lignes « fondre », mais 7 seulement font partir une table existante.

## Tables qui partent

### Fondues dans une autre table (7)

- `ca3_societe` → `declarations_fiscales` : décision W31, une seule CA3 par période.
- `estimations_is_societe` → `estimations_is` : décision W31, une seule estimation.
- `partages_dossier` → `autorisations_cabinet` : c'est la même ligne, une clé que le client coche sur le lien. Une colonne « sorte » les distingue, et la garde « banque seulement avec tous les établissements » reste.
- `referentiel_autorisations_cabinet` → `referentiel_autorisations_etablissement` (groupe A) : c'est la même liste fermée, une clé et son libellé.
  - La table qui reste devient « referentiel_autorisations », avec la clé (espace, cle).
- `referentiel_partages_dossier` → même table, espace « partage ».
- `referentiel_autorisations_societe` → même table, espace « société ».
  - Chaque table d'autorisations ne reçoit que les clés de son espace.
- `kilometres_hors_piliqi` → `trajets` : ces kilomètres deviennent une ligne de sorte « reprise », une seule par véhicule et par année, sans charge.

### Devenues des colonnes (6)

- `identifiants` → `users` : il y a une ligne par compte, et un compte ne se supprime jamais. Restent :
  - l'unicité dans tout le logiciel ;
  - le contrôle « 8 chiffres » ;
  - le jeton de création ;
  - la garde « rien ne change ».
- `doubles_authentifications` → `users` : il y a un seul secret par compte.
- `comptes_expert_comptable` → `users` : il y a une ligne par compte, et aucune table ne la vise. Le lien et le jeton du premier mot de passe vont sur le compte.
- `preferences_tableau_de_bord` → `users` : un compte a deux réglages au plus (société et établissement), qui tiennent en deux colonnes jsonb.
- `password_reset_tokens` → `users` : un compte a un seul lien « Mot de passe oublié » en cours. Il se range comme le lien d'une nouvelle adresse, et l'éditeur n'utilise pas ce lien.
- `pieces_declaration_prealable` → `declarations_prealables` : un récépissé a un seul fichier, et un nouveau récépissé est déjà une nouvelle ligne.

### Retirées

Aucune. Chaque table qui reste tient des lignes qui ont leur propre vie, ou une règle la nomme.

## Tables à ajouter (15)

- **Demandées par W31 :**
  - `comptes_annuels` : elle reçoit aussi la liasse, avec une colonne « sorte ».
  - `bilans_ouverture`.
  - `pieces_internes`.
  - `documentation_comptable` : son niveau est à confirmer (voir les questions).
- **Nommées par la règle de la commission, absentes de l'inventaire :**
  - `commissions_mois`.
  - `remboursements_commissions`.
  - La troisième table de cette règle, `commissions_paiement_en_ligne`, est une table d'établissement : elle revient au groupe A.
- **Jetons des gestes :**
  - `actions_traitees_societe` : elle garde le jeton des gestes de la société et du cabinet, unique par (`societe_id`, `jeton`). `actions_traitees` ne peut pas les garder, parce qu'elle exige un établissement.
- **Comptabilité :**
  - `designations_comptes` : la règle dit « table » (`comptabilite-cloture-banque-et-tresorerie.md` l. 59 et 61). Elle tranche les « désignations de comptes » que W31 laissait sans ligne.
- **Connexion :**
  - `appareils_de_confiance` : un compte peut en avoir plusieurs, chacun nommé, valable 30 jours et retirable.
- **TVA :**
  - `prorata_deduction` : elle garde le prorata définitif de chaque année, confirmé ou corrigé.
    - Les régularisations des lignes mixtes ne demandent pas de table de plus. Elles vont dans `tva_collectee_des_cadeaux`, renommée `regularisations_tva`.
  - `inscriptions_oss` : l'inscription au guichet unique, sa date d'effet et sa fin.
- **Référentiels du site que demande `outillage.md` :**
  - `codes_du_site` : codes d'activité et codes de la facture électronique, qui ont la même forme.
  - `taxe_de_sejour_du_site` : barème, taxes additionnelles et catalogue des tarifs.
  - `modeles_de_mentions`.
  - `calendrier_fiscal`.
  - Les taux de TVA des pays de l'Union ne demandent pas de table de plus : ils vont dans `taux_tva_territoires`.

## Changements dans les tables gardées

- Le `dossier_id` (« dossier non lié ») disparaît de `associes`, `decisions_associes`, `distributions`, `dsn_societe`, `reglages_missions_societe` et `totaux_paie_mois`.
- Deux colonnes perdent leur table cible, qui est retirée :
  - `comptes_bancaires_societe.connexion_id` ;
  - la clé de `abonnements.formule_code`.
- `comptes_paiement_en_ligne` est une table de la société (`vitesse-et-tables-de-totaux.md` l. 84), et non une table d'établissement comme le dit l'inventaire.

## Gardées alors qu'elles semblaient pouvoir partir

- `connexions_pdp` : en colonnes de `societes`, le mandat, l'adresse IP et la réponse brute seraient dans une ligne que le cabinet lié lit par son lien.
- `traces_audit` : l'adresse IP s'efface après un an, alors que le journal d'audit est en ajout seul.
- `tetes_journal_audit` : la règle demande une ligne de tête à part.
- `credits_de_tva` : elle a son propre circuit et se compare à la CA3 notée.
- `reglages_missions_societe` : le comptable lié l'écrit. En colonnes de `societes`, le cabinet écrirait la ligne de la société.
- `tva_collectee_des_cadeaux` : une ligne de charge validée ne change plus.
- `exports_personnes` : ses lecteurs et son délai d'effacement diffèrent de ceux de `telechargements_documents`.
- Les tables de pièces (charges, fournisseurs, paie, vérification) : leurs lecteurs diffèrent.
- Les imports et fichiers en contrôle de la société : leurs sœurs sont des tables d'établissement.

## Règles à changer pour gagner des tables (à décider par l'éditeur)

- `reglages_abonnement` → colonnes de `abonnements` : une table de moins.
  - Obstacle : les choix se font avant la validation, alors que la ligne de l'abonnement naît à la validation.
- `job_batches` retirée si PILIQI ne lance aucun lot de tâches : une table de moins. Aucune règle ne demande de lot.
- `connexions_stripe_en_cours` → une ligne « en cours » de `comptes_paiement_en_ligne` : une table de moins.
  - Obstacle : la ligne en cours s'efface un jour après, alors que les comptes se gardent.

## Questions

1. `commissions_paiement_en_ligne`, table d'établissement que nomme `commission-paiement-en-ligne.md` l. 29, manque à l'inventaire : le groupe A doit l'ajouter.
2. Le groupe A n'a aucune table pour plusieurs modules que les règles décrivent : l'hébergement, les chantiers, la location et les commandes au fournisseur. Est-ce voulu ?
3. `bilans_ouverture` : ne suffit-il pas d'une écriture d'à-nouveaux en brouillard (`ecritures`), importée par `imports_ecritures` ? W31 demande une table : elle est gardée en attendant.
4. `documentation_comptable` : son texte est écrit par PILIQI, une version par changement de règles, le même pour toutes les sociétés. Une table du site suffit-elle, plutôt qu'une table de la société ?
5. `liasses_preparees` fondue dans `comptes_annuels` va au-delà de W31, qui les nommait à part. Est-ce accepté ?
6. Déclaration du guichet unique (OSS) : peut-elle se ranger ainsi, sans table de plus ?
   - dans `declarations_fiscales`, formulaire « OSS » ;
   - ses lignes (pays, type et taux) dans `valeurs_declaration` ;
   - ses paiements notés comme les télérèglements d'une CA3.
7. `taxe_de_sejour_du_site` réunit trois listes en une table, avec une colonne « sorte ». Faut-il le confirmer au lot de l'hébergement ?

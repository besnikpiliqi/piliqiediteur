# `factures_achat`

- Partie : [7 · Achats et stock](partie-07-achats-et-stock.md)
- Niveau : Établissement
- Nom dans le code existant : `factures_achat`
- Migration existante : `database/migrations/2026_10_07_100001_create_factures_achat_table.php`
- État : à changer
- Ce qui change : totaux en centimes, escompte en centièmes de point ; la facture du livre naît validée, sans fournisseur, avec son rachat (S48, S85) ; nouvelle garde d'auteur ; nature de l'achat, date de la livraison, taux de change et sa source, déclaration en douane et coût provisoire, TVA étrangère et sa régularisation (G6) ; étude de la partie 20 : n° du bon de commande de la société, index partiel des achats sans pièce (D1, M20.40)
- Voir aussi : [Du livre au stock : facture d'achat, lot et produit](partie-08-livre-de-police.md) ; [Revue des tables qui ouvraient les établissements au cabinet et à l'expert-comptable](partie-03-cabinet-et-dossiers.md)

## Description

- Ancien nom : `factures_achat`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : FactureAchat · BelongsToEtablissement
- État : à changer : totaux en centimes, escompte en centièmes de point ; la facture du livre naît validée, sans fournisseur, avec son rachat (S48, S85) ; nouvelle garde d'auteur ; nature de l'achat, date de la livraison, taux de change et sa source, déclaration en douane et coût provisoire, TVA étrangère et sa régularisation (G6) ; étude de la partie 20 : n° du bon de commande de la société, index partiel des achats sans pièce (D1, M20.40)
- Étude : à revoir après l'étude des types d'activité

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `societe_id` | bigint | non | — |  |
| `fournisseur_id` | bigint | oui | — | fournisseur de la société ; vide seulement pour une facture née du livre de police |
| `fournisseur_nom` | varchar(150) | oui | — |  |
| `fournisseur_siret` | varchar(14) | oui | — |  |
| `fournisseur_numero_tva` | varchar(20) | oui | — |  |
| `fournisseur_adresse` | varchar(255) | oui | — |  |
| `fournisseur_complement_adresse` | varchar(255) | oui | — |  |
| `fournisseur_code_postal` | varchar(10) | oui | — |  |
| `fournisseur_ville` | varchar(100) | oui | — |  |
| `fournisseur_pays` | varchar(2) | oui | — |  |
| `vendeur_nom` | varchar(150) | oui | — | pour une facture née du livre : le nom du vendeur particulier, écrit sur la pièce |
| `rachat_id` | bigint | oui | — | rachat d'un particulier dont la facture est née |
| `cree_par` | bigint | oui | — |  |
| `cree_par_nom` | varchar(255) | oui | — |  |
| `source` | varchar(20) | non | manuelle |  |
| `numero` | varchar(40) | oui | — |  |
| `numero_fournisseur` | varchar(60) | oui | — |  |
| `numero_bon_commande` | varchar(35) | oui | — | « N° de votre bon de commande », facultatif, quand la société en a établi un (R320) |
| `statut` | varchar(20) | non | brouillon |  |
| `date_facture` | date | oui | — |  |
| `date_validation` | timestamptz | oui | — |  |
| `rang_validation` | bigint | oui | — |  |
| `repere_grand_livre` | bigint | oui | — |  |
| `devise` | varchar(3) | non | EUR | monnaie de la facture, saisie dans sa monnaie (G6) |
| `nature_achat` | varchar(40) | non | france | `france` ; `acquisition_intracommunautaire` (fournisseur d'un autre État membre qui livre des biens transportés vers la France, saisie hors taxe, TVA française calculée par PILIQI et autoliquidée) ; `importation` (TVA et droits recopiés de la déclaration en douane) ; `fournisseur_non_etabli` (service acheté à un fournisseur non établi en France, TVA autoliquidée) (G6, `achats-et-stock.md`, « Achats hors de France ») |
| `date_livraison` | date | oui | — | date de la livraison d'une acquisition intracommunautaire, exigée à la validation : la TVA est exigible à la date de la facture, au plus tard le 15 du mois qui suit la livraison (G6) |
| `taux_change` | bigint | oui | — | unités de la monnaie de la facture pour un euro, en cent-millionièmes (huit décimales, 108 762 500 = 1,08762500) ; jamais libre, il vient de sa source ; vide en euros ; une monnaie sans taux bloque la validation (G6) |
| `source_taux_change` | varchar(20) | oui | — | `bce` (dernier taux publié par la Banque centrale européenne au jour où la TVA devient exigible, jusqu'au 31/12/2026), `arrete_cibs` (taux de l'arrêté prévu par l'art. L. 213-77 du CIBS, dès le 01/01/2027), `douane` (taux de la déclaration en douane d'une importation) (G6) |
| `declaration_douane_numero` | varchar(40) | oui | — | numéro de la déclaration en douane d'une importation, recopié (G6) |
| `declaration_douane_date` | date | oui | — | date de la déclaration : le mois de la TVA d'importation, autoliquidée, due et déductible (G6) |
| `droits_douane` | bigint | oui | — | centimes ; droits de la déclaration, recopiés, jamais recalculés ; ils entrent dans le coût du stock (G6) |
| `tva_importation` | bigint | oui | — | centimes ; TVA de la déclaration, recopiée, jamais recalculée (G6) |
| `cout_provisoire` | boolean | non | false | importation validée avant sa déclaration : son coût est provisoire et l'achat est dans la liste « Dédouanement à compléter » jusqu'à la saisie de la déclaration (G6) |
| `tva_etrangere` | bigint | oui | — | centimes ; TVA d'un autre État membre écrite sur la facture d'une acquisition, recopiée : ni déductible ni dans le coût du stock ; l'achat est dans la liste « TVA étrangère à régulariser » tant que sa régularisation n'est pas notée (`prix-et-tva.md`, décision du 12/10/2026) |
| `regularisation_tva_etrangere` | varchar(30) | oui | — | `facture_rectificative` (reçue), `remboursement` (obtenu) ou `autre` (avec un motif) : la régularisation notée de la TVA étrangère |
| `regularisation_tva_etrangere_motif` | text | oui | — | motif d'une régularisation `autre`, obligatoire pour elle |
| `notes` | text | oui | — |  |
| `total_ht` | bigint | non | 0 | centimes ; était decimal(12,2) |
| `total_tva` | bigint | non | 0 | centimes ; était decimal(12,2) |
| `total_ttc` | bigint | non | 0 | centimes ; était decimal(12,2) |
| `tva_a_verifier` | boolean | non | false |  |
| `piece_manquante` | boolean | non | false |  |
| `escompte_pourcentage` | smallint | non | 0 | centièmes de point (2000 = 20 %) ; était decimal(5,2) |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - (etablissement_id, numero)
  - (etablissement_id, rang_validation)
  - (etablissement_id, id)
  - (rachat_id)
- Clés étrangères : 
  - (societe_id, cree_par) → users (societe_id, id)
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, fournisseur_id) → fournisseurs (societe_id, id)
  - (etablissement_id, rachat_id) → rachats (etablissement_id, id)
- Contraintes : 
  - `factures_achat_identite_du_fournisseur` : `(statut <> 'validee' AND fournisseur_nom IS NULL AND fournisseur_siret IS NULL AND fournisseur_numero_tva IS NULL AND fournisseur_adresse IS NULL AND fournisseur_complement_adresse IS NULL AND fournisseur_code_postal IS NULL AND fournisseur_ville IS NULL AND fournisseur_pays IS NULL) OR (statut = 'validee' AND fournisseur_nom IS NOT NULL AND fournisseur_pays IS NOT NULL)`
  - `factures_achat_bon_de_commande_ecrit` : `numero_bon_commande IS NULL OR numero_bon_commande ~ '\S'`
  - `factures_achat_source_connue` : `source IN ('manuelle', 'api', 'livre_de_police')`
  - `factures_achat_nee_du_livre` : `(source = 'livre_de_police') = (rachat_id IS NOT NULL) AND (source = 'livre_de_police') = (fournisseur_id IS NULL) AND (vendeur_nom IS NULL OR source = 'livre_de_police')`
  - `factures_achat_nature_connue` : `nature_achat IN ('france', 'acquisition_intracommunautaire', 'importation', 'fournisseur_non_etabli') AND (source <> 'livre_de_police' OR nature_achat = 'france')`
  - `factures_achat_date_de_livraison` : `nature_achat <> 'acquisition_intracommunautaire' OR statut <> 'validee' OR date_livraison IS NOT NULL`
  - `factures_achat_taux_de_change` : `(devise = 'EUR' AND taux_change IS NULL AND source_taux_change IS NULL) OR (devise <> 'EUR' AND statut <> 'validee' AND taux_change IS NULL AND source_taux_change IS NULL) OR (devise <> 'EUR' AND taux_change > 0 AND source_taux_change IN ('bce', 'arrete_cibs', 'douane') AND (source_taux_change = 'douane') = (nature_achat = 'importation'))`
  - `factures_achat_declaration_douane` : `(declaration_douane_numero IS NULL AND declaration_douane_date IS NULL AND droits_douane IS NULL AND tva_importation IS NULL) OR (nature_achat = 'importation' AND declaration_douane_numero ~ '\S' AND declaration_douane_date IS NOT NULL AND droits_douane >= 0 AND tva_importation >= 0)`
  - `factures_achat_cout_provisoire` : `cout_provisoire = (statut = 'validee' AND nature_achat = 'importation' AND declaration_douane_numero IS NULL)`
  - `factures_achat_tva_etrangere` : `tva_etrangere IS NULL OR (nature_achat = 'acquisition_intracommunautaire' AND tva_etrangere > 0)`
  - `factures_achat_regularisation_tva_etrangere` : `(regularisation_tva_etrangere IS NULL AND regularisation_tva_etrangere_motif IS NULL) OR (tva_etrangere IS NOT NULL AND statut = 'validee' AND regularisation_tva_etrangere IN ('facture_rectificative', 'remboursement') AND regularisation_tva_etrangere_motif IS NULL) OR (tva_etrangere IS NOT NULL AND statut = 'validee' AND regularisation_tva_etrangere = 'autre' AND regularisation_tva_etrangere_motif ~ '\S')`
- Déclencheurs : 
  - `factures_achat_fournisseur_fige`
  - `factures_achat_repere_grand_livre_figee`
  - `factures_achat_seulement_avec_des_articles`
  - `factures_achat_auteur_de_l_etablissement`
  - `factures_achat_complements_apres_validation`
- Index : index partiel (etablissement_id, date_facture) où piece_manquante, pour l'« À faire » des achats sans pièce du fournisseur, posé à la validation sans pièce et levé dans la transaction qui joint la pièce (`developpement.md`, « Pièces et fournisseurs »).
- Décision du 7 décembre 2026 : factures_achat_auteur_de_l_etablissement refuse un auteur qui n'est pas un compte de la société de l'établissement, ou qui est un collaborateur d'un cabinet ou un expert-comptable déclaré ; elle remplace etablissements_ouverts_a_l_expert_comptable, qui laissait un comptable écrire dans un établissement ouvert.
- factures_achat_complements_apres_validation (G6) : sur une facture validée, seuls s'écrivent, une fois chacun, la déclaration en douane d'une importation (ses quatre colonnes ensemble, qui passent `cout_provisoire` à faux) et la régularisation de sa TVA étrangère (avec son motif pour `autre`) ; toute autre écriture de ces colonnes est refusée. La déclaration saisie corrige le coût du stock par un mouvement qu'elle justifie, sauf après un avoir fournisseur sur cet achat (`mouvements_stock`, L18).
- En franchise en base, une acquisition intracommunautaire de marchandises et une importation sont refusées, avec un message qui dit de les traiter hors de PILIQI ; au remboursement forfaitaire agricole et en activité exonérée, leur TVA n'est ni calculée ni déclarée par PILIQI (G6) ; le geste `achat.valider` le tient selon le régime de TVA de la société (module 5).
- Une facture visée par un rachat ne se modifie plus ; une correction au livre crée une mention de correction qui corrige le coût et justifie le mouvement de stock (S47).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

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

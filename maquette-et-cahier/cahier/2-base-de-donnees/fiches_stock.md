# `fiches_stock`

- Partie : [7 · Achats et stock](partie-07-achats-et-stock.md)
- Niveau : Établissement
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : étude de la partie 19 : la fiche de comptage, de casse ou de transfert, document numéroté qui seul justifie un ajustement du stock, avec son motif, sa TVA à reverser et sa valeur (D1, D2, D3 ; Q19.2 et Q19.3, options recommandées ; M19.50)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : FicheStock · BelongsToEtablissement
- État : nouvelle
- Source : étude de la partie 19 (D1, D2, D3, Q19.2, Q19.3, M19.50) ; `achats-et-stock.md`, « Comptage, casse et don » et « Transfert entre établissements de la société » ; `cahier/4`, R300 à R302, R306 et R308
- Rôle : La fiche de comptage, de casse ou de transfert d'un établissement : un document numéroté de sa série, avec sa nature, son motif et, figées à sa validation, sa valeur HT au coût moyen et sa TVA à reverser, que désigne chaque mouvement d'ajustement du grand livre du stock.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique : désigne la ligne hors de la base |
| `etablissement_id` | bigint | non | — | établissement de la fiche |
| `societe_id` | bigint | non | — | société de son établissement, que tient la clé (societe_id, etablissement_id) : elle lie chaque compte cité à cette société |
| `nature` | varchar(20) | non | — | comptage, casse ou transfert |
| `sens` | varchar(10) | oui | — | pour un transfert : sortie (« Vers un autre établissement de la société ») ou entree (« Reçu d'un autre établissement de la société ») ; vide sinon |
| `numero` | varchar(30) | oui | — | numéro de la série de l'établissement (sequences_documents, type fiche_stock, par année), donné à la validation |
| `date_fiche` | date | non | — | date de la fiche dans le calendrier de l'établissement, jamais à venir : jour de ses totaux, de sa ligne de la CA3 et de son écriture |
| `motif` | text | non | — | motif écrit par l'auteur |
| `motif_casse` | varchar(20) | oui | — | pour une casse : destruction, perte, vol ou don ; vide sinon |
| `raison_destruction` | varchar(20) | oui | — | pour une destruction : accidentelle, perime, invendable (abîmé ou invendable), impropre (impropre à la consommation), rappel (rappel du fabricant) ou recyclage (remis à une filière de recyclage) |
| `reference_plainte` | varchar(100) | oui | — | pour un vol : référence de la plainte pour vol ou abus de confiance, dont le récépissé est une pièce de la fiche |
| `sans_plainte` | boolean | non | false | pour un vol : « Pas de plainte » |
| `demarque_inconnue` | boolean | non | false | pour un comptage : le manquant est noté « Démarque inconnue », sans TVA à reverser (BOI-TVA-DED-60-30, § 50) |
| `complet` | boolean | non | false | pour un comptage : inventaire complet de tous les produits suivis en stock de l'établissement |
| `zone` | varchar(100) | oui | — | pour un comptage partiel : zone écrite (« Réserve », « Vitrine 2 ») |
| `categorie_id` | bigint | oui | — | pour un comptage partiel : catégorie comptée |
| `masquer_livre` | boolean | non | true | pour un comptage : qui compte ne voit pas la quantité du livre ; qui valide voit l'écart de chaque ligne |
| `beneficiaire_nom` | varchar(255) | oui | — | pour un don : nom du bénéficiaire |
| `beneficiaire_type` | varchar(30) | oui | — | pour un don : reconnue_utilite_publique (association ou fondation reconnue d'utilité publique), banque_alimentaire ou autre (qui reverse la TVA comme une perte) |
| `attestation_recue_le` | date | oui | — | pour un don : date où l'attestation du bénéficiaire est jointe, posée une fois avec sa pièce, même après la validation |
| `meme_territoire_confirme` | boolean | non | false | pour un transfert en sortie : « L'établissement qui reçoit est dans le même territoire que celui-ci » |
| `statut` | varchar(20) | non | 'brouillon' | brouillon ou validee |
| `valide_le` | timestamptz | oui | — | instant de la validation |
| `valide_par` | bigint | oui | — | compte qui valide la fiche |
| `valide_par_nom` | varchar(255) | oui | — | nom du compte, figé au moment de l'acte |
| `cree_par` | bigint | non | — | compte qui écrit la fiche |
| `cree_par_nom` | varchar(255) | non | — | nom du compte, figé au moment de l'acte |
| `valeur_ht` | bigint | oui | — | centimes : somme des valeurs HT de ses lignes, figée à la validation, négative pour une sortie ; ne se montre qu'à qui voit la valeur du stock |
| `tva_a_reverser` | bigint | oui | — | centimes : somme des TVA à reverser de ses lignes, figée à la validation, jamais recalculée ; 0 pour un don à un bénéficiaire de l'article 273 septies D, une destruction justifiée, un vol avec plainte, une démarque inconnue et un transfert |
| `created_at` | timestamptz | non | — | instant de l'inscription |
| `updated_at` | timestamptz | oui | — | instant de la dernière modification |

- Unicités : 
  - (uuid)
  - (etablissement_id, id)
  - (etablissement_id, numero)
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, valide_par) → users (societe_id, id)
  - (societe_id, cree_par) → users (societe_id, id)
  - (etablissement_id, categorie_id) → categories_produits (etablissement_id, id)
- Contraintes : 
  - `fiches_stock_nature_connue` : `nature IN ('comptage', 'casse', 'transfert')`
  - `fiches_stock_statut_connu` : `statut IN ('brouillon', 'validee')`
  - `fiches_stock_validation_complete` : `(statut = 'brouillon' AND numero IS NULL AND valide_le IS NULL AND valide_par IS NULL AND valeur_ht IS NULL AND tva_a_reverser IS NULL) OR (statut = 'validee' AND numero IS NOT NULL AND valide_le IS NOT NULL AND valide_par IS NOT NULL AND valeur_ht IS NOT NULL AND tva_a_reverser IS NOT NULL)`
  - `fiches_stock_motif_ecrit` : `motif ~ '\S'`
  - `fiches_stock_sens_d_un_transfert` : `(nature = 'transfert' AND sens IN ('sortie', 'entree')) OR (nature <> 'transfert' AND sens IS NULL)`
  - `fiches_stock_motif_de_casse` : `(nature = 'casse' AND motif_casse IN ('destruction', 'perte', 'vol', 'don')) OR (nature <> 'casse' AND motif_casse IS NULL)`
  - `fiches_stock_raison_d_une_destruction` : `(motif_casse IS NOT DISTINCT FROM 'destruction' AND raison_destruction IN ('accidentelle', 'perime', 'invendable', 'impropre', 'rappel', 'recyclage')) OR (motif_casse IS DISTINCT FROM 'destruction' AND raison_destruction IS NULL)`
  - `fiches_stock_plainte_d_un_vol` : `(reference_plainte IS NULL AND NOT sans_plainte) OR motif_casse IS NOT DISTINCT FROM 'vol'`
  - `fiches_stock_vol_tranche` : `statut = 'brouillon' OR motif_casse IS DISTINCT FROM 'vol' OR (reference_plainte IS NOT NULL) <> sans_plainte`
  - `fiches_stock_beneficiaire_d_un_don` : `motif_casse IS NOT DISTINCT FROM 'don' OR (beneficiaire_nom IS NULL AND beneficiaire_type IS NULL AND attestation_recue_le IS NULL)`
  - `fiches_stock_beneficiaire_connu` : `beneficiaire_type IS NULL OR beneficiaire_type IN ('reconnue_utilite_publique', 'banque_alimentaire', 'autre')`
  - `fiches_stock_don_nomme` : `statut = 'brouillon' OR motif_casse IS DISTINCT FROM 'don' OR (beneficiaire_nom ~ '\S' AND beneficiaire_type IS NOT NULL)`
  - `fiches_stock_attestation_d_un_don_valide` : `attestation_recue_le IS NULL OR statut = 'validee'`
  - `fiches_stock_demarque_d_un_comptage` : `NOT demarque_inconnue OR nature = 'comptage'`
  - `fiches_stock_perimetre_d_un_comptage` : `nature = 'comptage' OR (NOT complet AND zone IS NULL AND categorie_id IS NULL)`
  - `fiches_stock_inventaire_complet` : `NOT complet OR (zone IS NULL AND categorie_id IS NULL)`
  - `fiches_stock_zone_ecrite` : `zone IS NULL OR zone ~ '\S'`
  - `fiches_stock_territoire_d_un_transfert` : `NOT meme_territoire_confirme OR (nature = 'transfert' AND sens = 'sortie')`
  - `fiches_stock_transfert_confirme` : `statut = 'brouillon' OR nature <> 'transfert' OR sens <> 'sortie' OR meme_territoire_confirme`
  - `fiches_stock_tva_positive` : `tva_a_reverser IS NULL OR tva_a_reverser >= 0`
- Déclencheurs : 
  - `fiches_stock_validee_jamais_supprimee`
  - `fiches_stock_numero_figee`
  - `fiches_stock_attestation_recue_le_figee`
  - `fiches_stock_validee_intouchable`
  - `fiches_stock_valideur_autorise`
  - `fiches_stock_auteur_de_l_etablissement`
  - `fiches_stock_d_un_etablissement_qui_revend`
  - `fiches_stock_apres_la_premiere_entree`
  - `fiches_stock_date_passee`
  - `fiches_stock_categorie_choisissable`
  - `fiches_stock_pieces_exigees`
- Ce que font ses déclencheurs : 
  - `fiches_stock_validee_jamais_supprimee` : refuse la suppression d'une fiche validée ; un brouillon se supprime, ses lignes et ses pièces d'abord, dans la transaction de l'action (RG-BD-07).
  - `fiches_stock_validee_intouchable` : refuse toute modification d'une fiche validée (statut validee avant l'écriture), hors attestation_recue_le, posée une fois sur un don avec la pièce de l'attestation, et updated_at : une erreur se corrige par une nouvelle fiche.
  - `fiches_stock_valideur_autorise` : refuse la validation par un compte qui n'est ni le propriétaire, ni un responsable de l'établissement, ni un compte à qui l'autorisation « ajuster le stock » (produit.ajuster_stock) est cochée dans cet établissement ; jamais un compte d'un cabinet ni un expert-comptable déclaré.
  - `fiches_stock_auteur_de_l_etablissement` : refuse un auteur ou un valideur qui n'est pas un compte de la société de l'établissement, ou qui est un compte d'un cabinet ou un expert-comptable déclaré, et un auteur qui n'a pas le droit de valider la fiche.
  - `fiches_stock_d_un_etablissement_qui_revend` : refuse une fiche dans un établissement qui n'a pas coché « Revente d'articles ».
  - `fiches_stock_apres_la_premiere_entree` : refuse une fiche dans un établissement qui n'a encore aucun mouvement d'entrée en stock : avant, l'inventaire d'ouverture tient le stock.
  - `fiches_stock_date_passee` : refuse une date_fiche postérieure au jour de l'écriture dans le calendrier du territoire de l'établissement.
  - `fiches_stock_categorie_choisissable` : refuse une catégorie archivée quand categorie_id change.
  - `fiches_stock_pieces_exigees` : refuse la validation d'une destruction accidentelle sans pièce de nature constat, declaration_sinistre ou photographie, et d'un vol avec plainte sans pièce de nature recepisse_plainte (`pieces_fiche_stock`).
- La validation, dans une seule transaction et sous verrou de la fiche : donne le numéro, lit pour chaque ligne la quantité du livre à son instant (compte_le d'une ligne de comptage, la validation pour une casse ou un transfert), fige chaque ligne, inscrit un mouvement par ligne qui a un écart ou une quantité, dont la source est la fiche (nom polymorphe fiche_stock), pose produits.dernier_comptage_le des produits comptés, écrit valeur_ht et tva_a_reverser et ajoute la fiche à `totaux_ajustements_stock_jour` ; deux validations simultanées de la même fiche n'en font qu'une, la seconde trouvant la fiche validée.
- Un transfert : chaque fiche reste dans son établissement, sans lien en base avec celle de l'autre établissement ; jamais une ligne d'un objet d'occasion ; l'entrée ne vise qu'un produit déjà né dans l'établissement qui reçoit.
- Démarque inconnue : la case s'offre à la validation d'un comptage qui a un manquant, sans plainte, avec l'avertissement qui rappelle que la dispense ne vaut que dans les proportions habituellement constatées dans l'établissement et montre la démarque des douze derniers mois, lue dans `totaux_ajustements_stock_jour`.
- Index : (etablissement_id, statut, date_fiche) pour la liste, cinquante fiches par page ; (etablissement_id, complet, valide_le décroissant) des comptages validés, pour le dernier inventaire complet ; partiel (etablissement_id) où statut = 'brouillon' ; partiel (etablissement_id) où motif_casse = 'don' et attestation_recue_le est vide et statut = 'validee', pour l'« À faire » (`developpement.md`, « Vitesse »).
- Une fiche validée, ses lignes et ses pièces se gardent dix ans (`caisse-et-clotures.md`, « Conservation et effacements ») ; le cabinet lié et l'expert-comptable déclaré lisent les fiches validées des établissements ouverts, jamais un brouillon (`isolation-cabinets.md`).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'fiches_stock' where not exists (select 1 from pg_constraint c where c.conrelid = 'fiches_stock'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Compte cité
select t.id from fiches_stock t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.valide_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité
select t.id from fiches_stock t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.cree_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from fiches_stock t join affectations a on a.user_id = t.valide_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Compte cité : un membre l'est de cet établissement
select t.id from fiches_stock t join affectations a on a.user_id = t.cree_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from fiches_stock t join categories_produits r on r.id = t.categorie_id where r.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from fiches_stock t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```

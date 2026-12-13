# `paiements_en_ligne`

- Partie : [6 · Caisse et ventes](partie-06-caisse-et-ventes.md)
- Niveau : Établissement
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : étude de la partie 23 : une ligne par passage à la page du prestataire, au restant dû de ce moment, pour une heure ; ouvert, en attente, reçu, refusé, abandonné ou contesté ; seul « reçu » enregistre un paiement ; aucune donnée de carte ; ne se crée qu'avec l'accord de l'éditeur sur le prestataire (Q23.1, ouverte) (D2, D3, D5, C23.4, C23.8, M23.43)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : PassageAuPrestataire · BelongsToEtablissement
- État : nouvelle
- Source : `integrations-et-paiement-en-ligne.md`, « Le passage et la confirmation », « Après le paiement » ; `cahier/4`, R381, R382, R384 ; étude de la partie 23 (D2, D3, D5, C23.4, C23.8, M23.43)
- Rôle : Le passage d'un client à la page du prestataire pour payer une facture par son lien, et ce qu'il en advient : attente, refus, abandon, paiement reçu, contestation, litige gagné.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique : désigne le passage dans chaque page |
| `etablissement_id` | bigint | non | — | établissement de la facture |
| `societe_id` | bigint | non | — | société de son établissement, que tient la clé (societe_id, etablissement_id) |
| `lien_paiement_id` | bigint | non | — | lien par lequel le client est passé |
| `reference_de_session` | varchar(255) | non | — | référence de la page de paiement chez le prestataire ; unique dans l'établissement |
| `montant` | bigint | non | — | centimes : restant dû de la facture au passage |
| `expire_le` | timestamptz | non | — | une heure après le passage |
| `statut` | varchar(20) | non | 'ouvert' | ouvert, en_attente, recu, refuse, abandonne ou conteste |
| `famille_du_moyen` | varchar(10) | oui | — | carte, banque ou paypal ; jamais un numéro, un nom de titulaire ni un IBAN |
| `en_attente_depuis` | timestamptz | oui | — | instant où le prestataire a dit le paiement en attente |
| `confirme_le` | timestamptz | oui | — | instant où le prestataire confirme que la somme est à la disposition de l'établissement |
| `evenement_de_confirmation` | varchar(255) | oui | — | identifiant de l'événement du prestataire qui confirme, jeton du paiement |
| `paiement_id` | bigint | oui | — | paiement « Paiement en ligne » enregistré, pour un passage reçu |
| `conteste_le` | timestamptz | oui | — | instant où le prestataire retire la somme |
| `contre_passation_paiement_id` | bigint | oui | — | contre-passation faite par PILIQI |
| `litige_gagne_paiement_id` | bigint | oui | — | nouveau paiement d'un litige gagné |
| `versement_prestataire_id` | bigint | oui | — | versement du prestataire à la banque qui porte ce paiement |
| `created_at` | timestamptz | non | — | instant du passage |
| `updated_at` | timestamptz | oui | — | instant de la dernière modification |

- Unicités : 
  - (uuid)
  - (etablissement_id, id)
  - (etablissement_id, reference_de_session)
  - (etablissement_id, evenement_de_confirmation)
  - (etablissement_id, paiement_id)
  - (etablissement_id, contre_passation_paiement_id)
  - (etablissement_id, litige_gagne_paiement_id)
  - paiements_en_ligne_un_passage_en_cours : (etablissement_id, lien_paiement_id) où statut IN ('ouvert', 'en_attente')
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (etablissement_id, lien_paiement_id) → liens_paiement (etablissement_id, id)
  - (etablissement_id, paiement_id) → paiements (etablissement_id, id)
  - (etablissement_id, contre_passation_paiement_id) → paiements (etablissement_id, id)
  - (etablissement_id, litige_gagne_paiement_id) → paiements (etablissement_id, id)
  - (etablissement_id, versement_prestataire_id) → versements_prestataire (etablissement_id, id)
- Contraintes : 
  - `paiements_en_ligne_montant_positif` : `montant > 0`
  - `paiements_en_ligne_une_heure` : `expire_le = created_at + interval '1 hour'`
  - `paiements_en_ligne_statut_connu` : `statut IN ('ouvert', 'en_attente', 'recu', 'refuse', 'abandonne', 'conteste')`
  - `paiements_en_ligne_famille_connue` : `famille_du_moyen IS NULL OR famille_du_moyen IN ('carte', 'banque', 'paypal')`
  - `paiements_en_ligne_recu_complet` : `(statut IN ('recu', 'conteste')) = (paiement_id IS NOT NULL) AND (paiement_id IS NULL) = (confirme_le IS NULL) AND (paiement_id IS NULL) = (evenement_de_confirmation IS NULL)`
  - `paiements_en_ligne_contestation_complete` : `(statut = 'conteste') = (contre_passation_paiement_id IS NOT NULL) AND (contre_passation_paiement_id IS NULL) = (conteste_le IS NULL)`
  - `paiements_en_ligne_litige_apres_contestation` : `litige_gagne_paiement_id IS NULL OR statut = 'conteste'`
  - `paiements_en_ligne_versement_d_un_recu` : `versement_prestataire_id IS NULL OR paiement_id IS NOT NULL`
- Déclencheurs : 
  - `paiements_en_ligne_sans_suppression_delete`
  - `paiements_en_ligne_sans_suppression_truncate`
  - `paiements_en_ligne_champs_figes`
  - `paiements_en_ligne_transitions`
  - `paiements_en_ligne_montant_au_passage`
  - `paiements_en_ligne_paiements_du_mode`
- Ce que font ses déclencheurs : 
  - `paiements_en_ligne_sans_suppression_delete` et `paiements_en_ligne_sans_suppression_truncate` : refusent toute suppression et tout `TRUNCATE`.
  - `paiements_en_ligne_champs_figes` : refuse toute modification de `uuid`, `etablissement_id`, `societe_id`, `lien_paiement_id`, `reference_de_session`, `montant`, `expire_le` et `created_at`, et de chaque colonne déjà remplie parmi `confirme_le`, `evenement_de_confirmation`, `paiement_id`, `conteste_le`, `contre_passation_paiement_id`, `litige_gagne_paiement_id` et `versement_prestataire_id`.
  - `paiements_en_ligne_transitions` : seuls passent ouvert → en_attente, recu, refuse ou abandonne ; en_attente → recu, refuse ou abandonne ; recu → conteste ; aucun retour.
  - `paiements_en_ligne_montant_au_passage` : à l'insertion, refuse un montant différent du restant dû de la facture du lien à cet instant, un lien qui n'est pas ouvert, un compte qui n'est pas `branche`, une société suspendue, résiliée ou révoquée, un établissement fermé, et un passage quand un autre passage de la même facture est en attente.
  - `paiements_en_ligne_paiements_du_mode` : refuse un `paiement_id` ou un `litige_gagne_paiement_id` qui n'est pas un paiement du mode `paiement_en_ligne`, sans vendeur, de la facture du lien, et une `contre_passation_paiement_id` qui n'est pas la contre-passation de `paiement_id`.
- Index : (etablissement_id, lien_paiement_id), pour la section « Paiement en ligne » d'une facture ; partiel (etablissement_id, confirme_le) des passages reçus sans versement, pour « Paiements en ligne pas encore versés » ; partiel (etablissement_id, conteste_le) des passages contestés, pour l'« À faire » ; partiel (expire_le) des seuls passages ouverts, pour la tâche qui les expire au bout d'une heure ; partiel (etablissement_id, created_at) des seuls passages en attente, pour les montrer (`developpement.md`, « Vitesse »).
- Seul un passage reçu enregistre un paiement, par l'action de paiement de l'établissement, sans vendeur, sous le jeton qu'est `evenement_de_confirmation` (`paiements.evenement_prestataire`) ; « en attente », « refusé » et « abandonné » n'enregistrent rien (C23.8). Un passage reçu au-delà du restant dû suit la règle du trop-perçu (Q23.2 a).
- Le paiement d'un litige gagné et la contre-passation portent chacun l'identifiant de leur événement comme jeton (`paiements.evenement_prestataire`, unique dans l'établissement).
- La table ne se crée qu'avec l'accord de l'éditeur sur le prestataire (Q23.1, ouverte).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'paiements_en_ligne' where not exists (select 1 from pg_constraint c where c.conrelid = 'paiements_en_ligne'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from paiements_en_ligne t join liens_paiement r on r.id = t.lien_paiement_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from paiements_en_ligne t join paiements r on r.id = t.paiement_id where r.etablissement_id <> t.etablissement_id or r.mode_paiement <> 'paiement_en_ligne';
-- Référence entre lignes
select t.id from paiements_en_ligne t join paiements r on r.id = t.contre_passation_paiement_id where r.etablissement_id <> t.etablissement_id or r.contre_passe_paiement_id is distinct from t.paiement_id;
-- Référence entre lignes
select t.id from paiements_en_ligne t join paiements r on r.id = t.litige_gagne_paiement_id where r.etablissement_id <> t.etablissement_id or r.mode_paiement <> 'paiement_en_ligne';
-- Référence entre lignes
select t.id from paiements_en_ligne t join versements_prestataire r on r.id = t.versement_prestataire_id where r.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from paiements_en_ligne t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```

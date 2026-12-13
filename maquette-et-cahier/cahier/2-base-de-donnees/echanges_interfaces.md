# `echanges_interfaces`

- Partie : [2 · Vérification de la société et journal d'audit](partie-02-verification-et-audit.md)
- Niveau : Société
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : S111 (journal des échanges de chaque interface, rejoué sans doublon) ; section 30 du cahier ; étude de la partie 23 : l'interface `paiement_en_ligne`, ses notifications gardées réduites, et l'index des notifications d'un compte, si l'éditeur accepte le prestataire (Q23.1, ouverte) (D5, C23.9, M23.42) ; étude de la partie 24 : les interfaces `encaissement_editeur` et `pdp_editeur`, les notifications du prestataire d'encaissement de l'éditeur gardées réduites et les dépôts des factures de PILIQI, si l'éditeur les accepte (Q24.4, Q24.5, ouvertes) (D3, D4, M24.42)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : EchangeInterface · BelongsToSociete
- État : nouvelle
- Source : S111 (journal des échanges de chaque interface, rejoué sans doublon) ; section 30 du cahier
- Rôle : Le journal à part des échanges avec chaque service extérieur, rejoué sans doublon.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société de la ligne |
| `etablissement_id` | bigint | oui | — | établissement concerné, s'il y en a un |
| `interface` | varchar(30) | non | — | sirene, pdp, agregateur_bancaire, edi, signature, guichet_unique, net_entreprises, paiement_en_ligne (si l'éditeur accepte le prestataire, Q23.1), encaissement_editeur (si l'éditeur accepte son prestataire d'encaissement, Q24.4), pdp_editeur (si l'éditeur accepte sa plateforme agréée, Q24.5) |
| `sens` | varchar(10) | non | — | envoi ou reception |
| `cle_de_rejeu` | char(64) | non | — | empreinte de l'échange : un échange rejoué ne s'inscrit pas deux fois |
| `reference_externe` | varchar(100) | oui | — | numéro donné par le service |
| `statut` | varchar(20) | non | — | reussi, refuse, en_erreur |
| `code_reponse` | varchar(30) | oui | — | code du service |
| `resume` | text | oui | — | ce qui a été échangé, sans donnée personnelle inutile |
| `survenu_le` | timestamptz | non | — | instant de l'échange |
| `expire_le` | timestamptz | non | — | fin de la conservation |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (societe_id, id)
  - (societe_id, interface, cle_de_rejeu)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
- Contraintes : 
  - `echanges_interfaces_sens_connu` : `sens IN ('envoi', 'reception')`
- Déclencheurs : 
  - `echanges_interfaces_effacement_apres_expiration_delete`
  - `echanges_interfaces_effacement_apres_expiration_truncate`
  - `echanges_interfaces_effacement_apres_expiration_update`
- Index : (societe_id, interface, survenu_le), pour l'onglet « Notifications » d'un compte de paiement en ligne et l'effacement par paquets (étude de la partie 23, M23.42).
- Une notification d'un prestataire de paiement en ligne s'y garde réduite : `resume` ne porte que son type, ses références, son montant, son état et ses dates, jamais son corps, qui peut nommer le payeur ou montrer une partie de sa carte ; `expire_le` est dix ans après elle quand elle a fait ou changé un paiement, un an sinon (étude de la partie 23, D5, C23.9 ; `caisse-et-clotures.md`, « Seules s'effacent »).
- Une notification du prestataire d'encaissement de l'éditeur (interface `encaissement_editeur`) s'inscrit dans le journal de la société dont elle nomme la facture ou le moyen de paiement, une fois sa signature vérifiée ; elle se garde réduite comme celle du paiement en ligne, son identifiant d'événement pour `cle_de_rejeu`, dix ans après elle quand elle a fait ou changé un paiement, même après « Effacer maintenant », un an sinon ; le dépôt d'une facture de PILIQI et chaque statut reçu de la plateforme de l'éditeur s'y inscrivent sous `pdp_editeur`, gardés dix ans (étude de la partie 24, D3, D4 ; `caisse-et-clotures.md`, « Seules s'effacent »).
- Ni les appels de l'API ni les envois de ses webhooks n'y entrent : ils ont `appels_api` et `envois_webhooks`, sans la réponse reçue, gardés un an et trente jours, et non comme les échanges de cette table (étude de la partie 22, C22.3, si l'API est acceptée).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'echanges_interfaces' where not exists (select 1 from pg_constraint c where c.conrelid = 'echanges_interfaces'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Établissement dans la société de la ligne
select t.id from echanges_interfaces t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```

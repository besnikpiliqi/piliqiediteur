# `envois_webhooks`

- Partie : [2 · Vérification de la société et journal d'audit](partie-02-verification-et-audit.md)
- Niveau : Société
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : étude de la partie 22 : l'envoi d'un événement à une adresse de webhook, sept essais au plus, sans la réponse reçue, effacé trente jours après l'événement ; aucune ligne dans `echanges_interfaces` ; la table ne se crée qu'avec l'accord de l'éditeur sur l'API (Q22.1, ouverte) (D4, D5, C22.3, C22.5, M22.35)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : EnvoiWebhook · BelongsToSociete
- État : nouvelle
- Source : `api-et-webhooks.md`, « Webhooks » ; `caisse-et-clotures.md`, « Seules s'effacent » ; `cahier/4`, R363 et R364 ; étude de la partie 22 (D4, D5, Q22.4 a, C22.3, C22.5, IL22.2, M22.34, M22.35)
- Rôle : L'envoi d'un événement à une adresse : une ligne par événement et par adresse, essayé jusqu'à sept fois, renvoyé à la main dans ses 30 jours, effacé trente jours après l'événement.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique : `webhook-id` de l'envoi, le même à chaque essai et à « Renvoyer » ; désigne l'envoi dans la fiche de l'adresse |
| `societe_id` | bigint | non | — | société de la ligne |
| `etablissement_id` | bigint | oui | — | établissement de l'événement, ou de l'adresse pour l'essai ; vide pour l'essai d'une adresse de la société |
| `adresse_webhook_id` | bigint | non | — | adresse destinataire |
| `evenement` | varchar(30) | non | — | type de l'événement, dans la liste fermée, ou essai |
| `evenement_uuid` | uuid | non | — | uuid de l'événement, le même pour chaque adresse qui le reçoit ; `id` du corps |
| `evenement_le` | timestamptz | non | — | instant de l'événement |
| `objet_type` | varchar(30) | oui | — | facture, avoir, paiement, devis, achat ou cloture ; vide pour l'essai |
| `objet_uuid` | uuid | oui | — | uuid de l'objet, jamais son id ; vide pour l'essai |
| `corps` | jsonb | non | — | références json : aucune ; corps envoyé, mince : uuid de l'événement, type, instant, uuid de l'établissement, type et uuid de l'objet, rien d'autre |
| `statut` | varchar(20) | non | 'en_attente' | en_attente, en_echec, reussi ou abandonne |
| `tentatives` | smallint | non | 0 | essais de la série, sept au plus |
| `essais` | jsonb | non | '[]' | références json : aucune ; chaque essai, en ajout seul : instant, code de réponse ou cause (adresse refusée, redirection, délai dépassé, TLS), durée en millisecondes, renvoi ou non ; jamais la réponse reçue |
| `prochaine_tentative_le` | timestamptz | oui | — | instant de l'essai dû |
| `reussi_le` | timestamptz | oui | — | instant de l'essai réussi |
| `renvoye_le` | timestamptz | oui | — | dernier « Renvoyer » |
| `renvoye_par` | bigint | oui | — | compte qui a renvoyé |
| `expire_le` | timestamptz | non | — | `evenement_le` plus 30 jours : fin de la conservation |
| `created_at` | timestamptz | non | — | instant de la création |

- Unicités : 
  - (uuid)
  - (societe_id, id)
  - (societe_id, adresse_webhook_id, evenement_uuid)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, adresse_webhook_id) → adresses_webhooks (societe_id, id)
  - (societe_id, renvoye_par) → users (societe_id, id)
- Contraintes : 
  - `envois_webhooks_statut_connu` : `statut IN ('en_attente', 'en_echec', 'reussi', 'abandonne')`
  - `envois_webhooks_evenement_connu` : `evenement IN ('facture.creee', 'facture.emise', 'facture.envoyee', 'facture.soldee', 'avoir.cree', 'avoir.emis', 'avoir.envoye', 'avoir.solde', 'paiement.note', 'devis.accepte', 'achat.valide', 'cloture.faite', 'essai')`
  - `envois_webhooks_objet_complet` : `(objet_type IS NULL) = (objet_uuid IS NULL) AND (evenement = 'essai') = (objet_uuid IS NULL)`
  - `envois_webhooks_tentatives_permises` : `tentatives BETWEEN 0 AND 7`
  - `envois_webhooks_essai_du` : `(prochaine_tentative_le IS NOT NULL) = (statut IN ('en_attente', 'en_echec'))`
  - `envois_webhooks_reussite_datee` : `(statut = 'reussi') = (reussi_le IS NOT NULL)`
  - `envois_webhooks_renvoi_complet` : `(renvoye_le IS NULL) = (renvoye_par IS NULL)`
  - `envois_webhooks_trente_jours` : `expire_le = evenement_le + interval '30 days'`
  - `envois_webhooks_json_lisibles` : `jsonb_typeof(corps) = 'object' AND jsonb_typeof(essais) = 'array'`
- Déclencheurs : 
  - `envois_webhooks_effacement_apres_expiration_delete`
  - `envois_webhooks_effacement_apres_expiration_truncate`
  - `envois_webhooks_seul_l_envoi_avance`
  - `envois_webhooks_adresse_qui_recoit`
- Ce que font ses déclencheurs : 
  - `envois_webhooks_effacement_apres_expiration_delete` et `envois_webhooks_effacement_apres_expiration_truncate` : refusent toute suppression avant `expire_le` et tout `TRUNCATE` ; la fonction unique des effacements efface l'envoi à son terme (`caisse-et-clotures.md`, « Seules s'effacent »).
  - `envois_webhooks_seul_l_envoi_avance` : refuse toute modification hors `statut`, `tentatives`, `essais` (en ajout seul), `prochaine_tentative_le`, `reussi_le`, `renvoye_le` et `renvoye_par` ; `tentatives` ne baisse jamais ; un envoi `reussi` ou `abandonne` ne repasse `en_attente` que par « Renvoyer », un nouveau `renvoye_le` posé, avant `expire_le`, pour un seul essai.
  - `envois_webhooks_adresse_qui_recoit` : refuse un envoi vers une adresse désactivée, une adresse d'une société suspendue, résiliée, révoquée ou effacée, un événement que l'adresse n'a pas coché (hors l'essai), et un événement d'un autre établissement que celui d'une adresse d'établissement.
- Index : (societe_id, adresse_webhook_id, created_at), pour la fiche d'une adresse ; partiel (prochaine_tentative_le) sur les envois en attente ou en échec (`statut IN ('en_attente', 'en_echec')`), pour la file ; (expire_le), pour les effacements (`developpement.md`, « Vitesse », « API et webhooks »).
- Délais : le premier essai aussitôt, puis 1 minute, 5 minutes, 30 minutes, 2 heures, 6 heures et 24 heures après l'essai qui précède ; au septième essai manqué, l'envoi est `abandonne` (C22.5). Pendant la pause d'une société suspendue ou résiliée, aucun essai ne part et aucun ne compte ; à la levée, la file reprend, sauf les envois effacés entre-temps (Q22.4 a).
- Ni les envois ni leurs réponses n'entrent dans `echanges_interfaces` (C22.3).
- La file se lit dans tout le logiciel par l'index partiel (identifiant, société, établissement, échéance), puis chaque envoi se fait depuis le contexte de sa société, filtré par elle et par son établissement (IL22.2).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'envois_webhooks' where not exists (select 1 from pg_constraint c where c.conrelid = 'envois_webhooks'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from envois_webhooks t join adresses_webhooks r on r.id = t.adresse_webhook_id where r.societe_id <> t.societe_id;
-- Établissement dans la société de la ligne
select t.id from envois_webhooks t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from envois_webhooks t join users u on u.id = t.renvoye_par where u.societe_id <> t.societe_id;
-- Événement d'un autre établissement que celui de son adresse
select t.id from envois_webhooks t join adresses_webhooks a on a.id = t.adresse_webhook_id where a.etablissement_id is not null and t.etablissement_id is distinct from a.etablissement_id;
```

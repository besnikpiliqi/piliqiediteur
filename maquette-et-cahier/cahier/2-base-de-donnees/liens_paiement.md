# `liens_paiement`

- Partie : [6 · Caisse et ventes](partie-06-caisse-et-ventes.md)
- Niveau : Établissement
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : étude de la partie 23 : le lien de paiement en ligne d'une facture émise, jamais d'un devis ; uuid public et empreinte du secret, sans unicité dans tout le logiciel ; aucun montant figé : le montant se fixe au passage ; ne se crée qu'avec l'accord de l'éditeur sur le prestataire (Q23.1, ouverte) (D2, Q23.5 a, C23.2, C23.4, M23.43)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : LienDePaiement · BelongsToEtablissement
- État : nouvelle
- Source : `integrations-et-paiement-en-ligne.md`, « Le lien de paiement » ; `cahier/4`, R381 ; étude de la partie 23 (D2, Q23.5 a, C23.2, C23.4, M23.43)
- Rôle : Le lien envoyé au client pour payer en ligne le restant dû d'une facture émise, sur le compte de l'établissement chez son prestataire ; un seul lien ouvert par facture.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique : uuid public que porte le lien (`/payer/<uuid>.<secret>`) ; désigne la ligne dans chaque page et chaque geste |
| `etablissement_id` | bigint | non | — | établissement de la facture |
| `societe_id` | bigint | non | — | société de son établissement, que tient la clé (societe_id, etablissement_id) : elle lie chaque compte cité à cette société |
| `facture_id` | bigint | non | — | facture émise que le lien paie, facture d'acompte comprise |
| `compte_paiement_en_ligne_id` | bigint | non | — | compte de l'établissement qui reçoit le paiement |
| `empreinte_du_secret` | char(64) | non | — | secret : SHA-256 du secret du lien (32 octets tirés au hasard), en hexadécimal, comparée en temps constant ; jamais le lien ; sans unicité (C23.2) |
| `statut` | varchar(20) | non | 'ouvert' | ouvert, paye, reglee_autrement, expire, retire ou ferme |
| `expire_le` | timestamptz | non | — | un an après la création |
| `ferme_le` | timestamptz | oui | — | instant où le lien cesse (payé, réglée autrement, expiré, retiré ou fermé) |
| `envoi_document_id` | bigint | oui | — | envoi par e-mail avec lequel le lien a été créé |
| `cree_par` | bigint | non | — | compte qui crée le lien |
| `cree_par_nom` | varchar(255) | non | — | nom du compte, figé au moment de l'acte |
| `retire_par` | bigint | oui | — | compte qui retire le lien, ou dont « Nouveau lien » le remplace |
| `retire_par_nom` | varchar(255) | oui | — | nom du compte, figé au moment de l'acte |
| `created_at` | timestamptz | non | — | instant de la création |
| `updated_at` | timestamptz | oui | — | instant de la dernière modification |

- Unicités : 
  - (uuid)
  - (etablissement_id, id)
  - liens_paiement_un_ouvert : (etablissement_id, facture_id) où statut = 'ouvert'
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (etablissement_id, facture_id) → factures (etablissement_id, id)
  - (etablissement_id, compte_paiement_en_ligne_id) → comptes_paiement_en_ligne (etablissement_id, id)
  - (etablissement_id, envoi_document_id) → envois_documents (etablissement_id, id)
  - (societe_id, cree_par) → users (societe_id, id)
  - (societe_id, retire_par) → users (societe_id, id)
- Contraintes : 
  - `liens_paiement_statut_connu` : `statut IN ('ouvert', 'paye', 'reglee_autrement', 'expire', 'retire', 'ferme')`
  - `liens_paiement_empreinte_lisible` : `empreinte_du_secret ~ '^[0-9a-f]{64}$'`
  - `liens_paiement_un_an` : `expire_le = created_at + interval '1 year'`
  - `liens_paiement_fermeture_complete` : `(statut = 'ouvert') = (ferme_le IS NULL) AND (statut = 'retire') = (retire_par IS NOT NULL) AND (retire_par IS NULL) = (retire_par_nom IS NULL)`
- Déclencheurs : 
  - `liens_paiement_sans_suppression_delete`
  - `liens_paiement_sans_suppression_truncate`
  - `liens_paiement_champs_figes`
  - `liens_paiement_fermeture_figee`
  - `liens_paiement_d_une_facture_emise`
  - `liens_paiement_auteur_qui_encaisse`
- Ce que font ses déclencheurs : 
  - `liens_paiement_sans_suppression_delete` et `liens_paiement_sans_suppression_truncate` : refusent toute suppression et tout `TRUNCATE` ; un lien se ferme, jamais ne disparaît.
  - `liens_paiement_champs_figes` : refuse toute modification de `uuid`, `etablissement_id`, `societe_id`, `facture_id`, `compte_paiement_en_ligne_id`, `empreinte_du_secret`, `expire_le`, `envoi_document_id`, `cree_par`, `cree_par_nom` et `created_at`.
  - `liens_paiement_fermeture_figee` : un lien fermé ne rouvre jamais et sa fermeture ne change plus.
  - `liens_paiement_d_une_facture_emise` : à la création, refuse une facture qui n'est pas émise ou n'a plus de restant dû, un compte qui n'est pas `branche`, une société non validée, sans régime de TVA choisi, suspendue, résiliée ou révoquée, un établissement fermé, et une facture née d'un devis signé hors de l'établissement avant la fin du septième jour qui suit sa signature.
  - `liens_paiement_auteur_qui_encaisse` : refuse un `cree_par` ou un `retire_par` qui n'est pas autorisé à encaisser dans cet établissement à cet instant (le propriétaire seulement là où il a coché « Je vends moi-même ici »), ou qui est un membre d'un cabinet ou un expert-comptable déclaré (Q23.5 a).
- Index : (etablissement_id, facture_id, created_at), pour la section « Paiement en ligne » d'une facture ; partiel (expire_le) des seuls liens ouverts, pour la tâche qui les fait expirer ; partiel (etablissement_id, created_at) des seuls liens ouverts, pour les liens ouverts d'un établissement et la coupure de son compte (`developpement.md`, « Vitesse »).
- Aucune unicité sur l'empreinte (C23.2) : l'uuid public, tiré au hasard, désigne la ligne comme tout uuid (RG-BD-06) ; le secret se compare à son empreinte ; un lien inconnu, faux, retiré ou d'une autre société rend la même page « Lien introuvable » (IL23.1).
- Aucun montant ne s'y fige (C23.4) : le passage fixe le restant dû de son moment (`paiements_en_ligne`).
- « Société suspendue » ne s'écrit pas sur la ligne : la page et le passage lisent `societes.statut`, et la levée rend le lien utilisable s'il n'a pas expiré (Q23.3 a). La coupure du compte ferme les liens ouverts (`ferme`).
- Créer, « Nouveau lien » et retirer portent leur jeton de demande et s'inscrivent au journal d'audit de la société ; un lien créé avec un envoi l'est sous le jeton de cet envoi.
- La table ne se crée qu'avec l'accord de l'éditeur sur le prestataire (Q23.1, ouverte).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'liens_paiement' where not exists (select 1 from pg_constraint c where c.conrelid = 'liens_paiement'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Compte cité
select t.id from liens_paiement t join users u on u.id = t.cree_par where u.societe_id <> t.societe_id or u.role_societe in ('expert_comptable', 'membre_cabinet');
-- Compte cité
select t.id from liens_paiement t join users u on u.id = t.retire_par where u.societe_id <> t.societe_id or u.role_societe in ('expert_comptable', 'membre_cabinet');
-- Compte cité : un membre l'est de cet établissement
select t.id from liens_paiement t join affectations a on a.user_id = t.cree_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Compte cité : un membre l'est de cet établissement
select t.id from liens_paiement t join affectations a on a.user_id = t.retire_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from liens_paiement t join factures r on r.id = t.facture_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from liens_paiement t join comptes_paiement_en_ligne r on r.id = t.compte_paiement_en_ligne_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from liens_paiement t join envois_documents r on r.id = t.envoi_document_id where r.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from liens_paiement t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```

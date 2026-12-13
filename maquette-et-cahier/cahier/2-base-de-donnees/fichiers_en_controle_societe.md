# `fichiers_en_controle_societe`

- Partie : [2 · Vérification de la société et journal d'audit](partie-02-verification-et-audit.md)
- Niveau : Société
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : étude de la partie 20 : l'envoi d'un fichier de la pièce d'une charge ou d'un document de la fiche d'un fournisseur, de son dépôt à la fin de ses contrôles, le fichier refusé effacé aussitôt, la ligne effacée après 30 jours (D5, M20.43, M20.48)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : FichierEnControleSociete · BelongsToSociete
- État : nouvelle
- Source : étude de la partie 20 (D5, M20.43, M20.48) ; `emails-audit-fichiers.md`, « Fichiers reçus » ; `caisse-et-clotures.md`, « Conservation et effacements » ; `cahier/4`, R324
- Rôle : Un fichier envoyé dans la société, en attente de ses contrôles dans une zone hors de toute pièce, lisible par personne ; accepté, il devient une ligne de `pieces_de_charge` ou de `pieces_jointes_fournisseurs` ; refusé, son fichier s'efface aussitôt.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique : l'écran de dépôt suit son envoi par lui |
| `societe_id` | bigint | non | — | société du document visé |
| `charge_id` | bigint | oui | — | charge visée, relue dans la société à l'acceptation |
| `fournisseur_id` | bigint | oui | — | fiche du fournisseur visée, relue dans la société à l'acceptation |
| `lien_id` | bigint | oui | — | lien actif du cabinet de l'auteur, quand l'auteur est un compte d'un cabinet lié, relu à l'acceptation ; nul pour un compte de la société, expert-comptable déclaré compris |
| `role` | varchar(30) | oui | — | pour un document d'une fiche : releve_identite_bancaire ou document, comme dans `pieces_jointes_fournisseurs` |
| `libelle` | varchar(30) | oui | — | libellé d'un document d'une fiche |
| `envoi` | uuid | non | — | les fichiers d'un même envoi, dix au plus |
| `ordre` | smallint | non | — | rang du fichier dans l'envoi |
| `facture_papier` | boolean | non | false | case « C'est une facture papier » (pièce d'une charge) |
| `nom` | varchar(255) | non | — | nom réécrit, sans caractère invisible |
| `taille` | integer | non | — | taille en octets |
| `empreinte` | char(64) | oui | — | empreinte SHA-256, calculée par le contrôle |
| `chemin_zone` | varchar(255) | oui | — | clé tirée au hasard du fichier dans la zone de contrôle ; vidée à l'acceptation comme au refus |
| `etat` | varchar(20) | non | en_controle | en_controle, accepte ou refuse |
| `raison_refus` | varchar(40) | oui | — | type, taille, nombre, pdf_dangereux, antivirus, controle_indisponible, heic_non_converti ou fichier_en_double |
| `piece_de_charge_id` | bigint | oui | — | fichier de la pièce de la charge né de l'acceptation |
| `piece_jointe_fournisseur_id` | bigint | oui | — | document de la fiche né de l'acceptation |
| `jeton` | char(64) | non | — | secret : empreinte du jeton de la demande, liée à son contenu |
| `ajoutee_par` | bigint | non | — | compte qui a envoyé le fichier : de la société, d'un cabinet lié ou l'expert-comptable déclaré pour une charge ; le propriétaire ou un administrateur coché pour un document d'une fiche |
| `ajoutee_par_nom` | varchar(255) | non | — | nom du compte, figé au moment de l'acte |
| `envoye_le` | timestamptz | non | — | instant de l'arrivée dans la zone de contrôle (UTC) |
| `termine_le` | timestamptz | oui | — | instant de l'acceptation ou du refus |

- Unicités : 
  - (uuid)
  - (societe_id, id)
  - (envoi, ordre)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, charge_id) → charges (societe_id, id)
  - (societe_id, fournisseur_id) → fournisseurs (societe_id, id)
  - (societe_id, lien_id) → liens_cabinet (societe_id, id)
  - (societe_id, piece_de_charge_id) → pieces_de_charge (societe_id, id)
  - (societe_id, piece_jointe_fournisseur_id) → pieces_jointes_fournisseurs (societe_id, id)
  - (societe_id, ajoutee_par) → users (societe_id, id)
- Contraintes : 
  - `fichiers_en_controle_societe_un_seul_document` : `(charge_id IS NULL) <> (fournisseur_id IS NULL) AND (fournisseur_id IS NULL OR (role IN ('releve_identite_bancaire', 'document') AND libelle IS NOT NULL AND lien_id IS NULL)) AND (charge_id IS NULL OR (role IS NULL AND libelle IS NULL))`
  - `fichiers_en_controle_societe_etat_connu` : `etat IN ('en_controle', 'accepte', 'refuse') AND (etat = 'en_controle') = (termine_le IS NULL) AND (etat = 'accepte') = (piece_de_charge_id IS NOT NULL OR piece_jointe_fournisseur_id IS NOT NULL) AND (piece_de_charge_id IS NULL OR piece_jointe_fournisseur_id IS NULL) AND (etat = 'refuse') = (raison_refus IS NOT NULL) AND (etat = 'en_controle' OR chemin_zone IS NULL)`
  - `fichiers_en_controle_societe_ordre_de_l_envoi` : `ordre BETWEEN 1 AND 10`
- Déclencheurs : 
  - `fichiers_en_controle_societe_auteur_permis`
  - `fichiers_en_controle_societe_etat_une_fois`
  - `fichiers_en_controle_societe_effaces_apres_30_jours`
- Ce que font ses déclencheurs : 
  - `fichiers_en_controle_societe_auteur_permis` : pour une charge, refuse un compte qui n'est ni de la société, ni d'un cabinet dont le lien actif est cité, et l'expert-comptable déclaré sans déclaration en cours ; pour un document d'une fiche, refuse tout compte d'un cabinet et l'expert-comptable déclaré, comme `pieces_jointes_fournisseurs_jamais_ecrites_par_un_comptable`.
  - `fichiers_en_controle_societe_etat_une_fois` : seul passe, une fois, « en_controle » à « accepte » ou à « refuse », avec ses colonnes ; rien d'autre ne change.
  - `fichiers_en_controle_societe_effaces_apres_30_jours` : refuse la suppression d'une ligne en contrôle ou terminée depuis moins de 30 jours ; la fonction unique des effacements les efface ensuite.
- Index : partiel (envoye_le) où etat = 'en_controle', pour la vérification de nuit qu'aucun fichier n'attend plus d'une heure ; l'écran de dépôt relit ses seuls envois sur (uuid), pour leur seul auteur, pas plus d'une fois toutes les deux secondes (`developpement.md`, « Pièces et fournisseurs »).
- Le fichier en contrôle n'est lisible par personne, ni téléchargeable ; un antivirus muet deux minutes refuse l'envoi ; le refus s'inscrit au journal d'audit de la société (nom réécrit, taille, empreinte, raison, auteur, instant), jamais le fichier. Une charge ne se valide pas tant qu'un de ses fichiers est en contrôle. Le lien ou la déclaration d'un auteur comptable se relit à l'acceptation : fini entre-temps, l'envoi est refusé.
- Écart repris de `pieces_de_charge` et de `charges` (`deposee_par`) : la clé composée (societe_id, ajoutee_par) → users (societe_id, id) refuse un compte d'un cabinet lié, que les règles laissent ajouter une charge et sa pièce et que le contrôle de la nuit admet ; à trancher avec ces deux tables (clé simple gardée par son déclencheur et déclarée dans `0-controle-verifier-isolation.md`, ou ajout réservé aux comptes de la société), sans rien changer ici avant.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'fichiers_en_controle_societe' where not exists (select 1 from pg_constraint c where c.conrelid = 'fichiers_en_controle_societe'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from fichiers_en_controle_societe t join charges r on r.id = t.charge_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from fichiers_en_controle_societe t join fournisseurs r on r.id = t.fournisseur_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from fichiers_en_controle_societe t join liens_cabinet r on r.id = t.lien_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from fichiers_en_controle_societe t join pieces_de_charge r on r.id = t.piece_de_charge_id where r.societe_id <> t.societe_id or r.charge_id <> t.charge_id;
-- Référence entre lignes
select t.id from fichiers_en_controle_societe t join pieces_jointes_fournisseurs r on r.id = t.piece_jointe_fournisseur_id where r.societe_id <> t.societe_id or r.fournisseur_id <> t.fournisseur_id;
-- Compte cité
select t.id from fichiers_en_controle_societe t join users u on u.id = t.ajoutee_par where u.societe_id <> t.societe_id and not exists (select 1 from liens_cabinet l where l.societe_id = t.societe_id and l.cabinet_id = u.societe_id);
-- Aucun fichier n'attend ses contrôles plus d'une heure
select t.id from fichiers_en_controle_societe t where t.etat = 'en_controle' and t.envoye_le < now() - interval '1 hour';
```

# `violations_signalees`

- Partie : [2 · Vérification de la société et journal d'audit](partie-02-verification-et-audit.md)
- Niveau : Société
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : étude de la partie 21 : l'avis d'une violation de données que PILIQI donne à chaque société touchée, par étapes datées, lu et gardé comme sa documentation (D6, IL21.5, M21.44) ; étude de la partie 25 : chaque avis cite la violation du registre de l'éditeur dont il vient (`violations_editeur`) (D9, F25.6)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : ViolationSignalee · BelongsToSociete
- État : nouvelle
- Source : `donnees-personnelles.md`, « Violation, du côté de la société » ; `developpement.md`, « Violation de données » ; `cahier/4`, R345 et R27 ; étude de la partie 21 (D6, IL21.5, M21.44)
- Rôle : L'avis qu'une violation touche des données que PILIQI traite pour la société, écrit par la procédure de l'éditeur dans les 24 heures de sa connaissance, complété par étapes ; il ne nomme ni ne compte jamais une autre société touchée.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique : désigne l'avis dans « Violations signalées », l'« À faire » et l'e-mail |
| `societe_id` | bigint | non | — | société touchée |
| `reference_editeur` | varchar(40) | non | — | référence de l'avis au registre de l'éditeur, tirée au hasard pour chaque société, jamais commune à deux sociétés |
| `violation_editeur_id` | bigint | non | — | violation du registre de l'éditeur dont l'avis vient ; jamais montrée à la société |
| `connue_le` | timestamptz | non | — | instant où l'éditeur a eu connaissance de la violation |
| `signalee_le` | timestamptz | non | — | instant du premier avis à la société |
| `etapes` | jsonb | non | — | références json : aucune ; étapes datées, en ajout seul : instant, nature de la violation, catégories et nombre approximatif de personnes et d'enregistrements, conséquences probables, mesures prises ou proposées, point de contact (RGPD, art. 33, § 3 et 4) |
| `lu_le` | timestamptz | oui | — | instant où l'avis a été marqué lu |
| `lu_par` | bigint | oui | — | compte qui l'a marqué lu : le propriétaire |
| `lu_par_nom` | varchar(255) | oui | — | nom du compte, figé |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière étape ajoutée ou marque de lecture |

- Unicités : 
  - (uuid)
  - (societe_id, id)
  - (reference_editeur)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, lu_par) → users (societe_id, id)
  - violation_editeur_id → violations_editeur (id)
- Contraintes : 
  - `violations_signalees_etapes_liste` : `jsonb_typeof(etapes) = 'array' AND jsonb_array_length(etapes) >= 1`
  - `violations_signalees_apres_connaissance` : `signalee_le >= connue_le`
  - `violations_signalees_lecture_complete` : `(lu_le IS NULL) = (lu_par IS NULL) AND (lu_par IS NULL) = (lu_par_nom IS NULL)`
- Déclencheurs : 
  - `violations_signalees_etapes_en_ajout_seul`
  - `violations_signalees_jamais_supprimees`
- Ce que font ses déclencheurs : 
  - `violations_signalees_etapes_en_ajout_seul` : refuse toute modification d'une étape déjà écrite, de `connue_le`, de `signalee_le` et de la référence ; une étape ne s'ajoute qu'à la fin, plus tard que la précédente ; la marque de lecture se pose une seule fois.
  - `violations_signalees_jamais_supprimees` : refuse toute suppression d'une ligne et tout `TRUNCATE` ; l'avis se garde comme la documentation de la société (RGPD, art. 33, § 5), jusqu'à son départ.
- Index : (societe_id, signalee_le), pour la liste ; partiel (societe_id) sur les avis non lus (`lu_le IS NULL`), pour l'« À faire » du propriétaire (`developpement.md`, « Vitesse », « Données personnelles »).
- La procédure de l'éditeur écrit l'avis de chaque société touchée, une société à la fois, dans sa transaction avec l'e-mail au propriétaire ; chaque avis et chaque étape portent son jeton et s'inscrivent au journal de l'éditeur ; « Marquer lu » porte le sien et s'inscrit au journal d'audit de la société (`paiements-et-avoirs.md`, « Demandes répétées »).
- Le 24 heures n'est pas une contrainte de la base : un avis tardif s'écrit quand même, avec ses instants, et l'écart se lit au registre de l'éditeur.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'violations_signalees' where not exists (select 1 from pg_constraint c where c.conrelid = 'violations_signalees'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from violations_signalees t join users r on r.id = t.lu_par where r.societe_id <> t.societe_id;
```

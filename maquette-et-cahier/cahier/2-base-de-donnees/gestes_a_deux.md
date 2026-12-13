# `gestes_a_deux`

- Partie : [2 · Vérification de la société et journal d'audit](partie-02-verification-et-audit.md)
- Niveau : Site (globale)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : étude de la partie 25 : chaque geste de l'éditeur à deux personnes, préparé par un opérateur, approuvé ou refusé par un autre dans les 24 heures ; la société et l'établissement visés ne s'y citent que par leur uuid ; ne se crée qu'avec la réponse de l'éditeur sur les outils extérieurs de son espace (Q25.7, ouverte) (D1, Q25.3, M25.41)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Site (globale) · portée `GLOBALE`
- Modèle et scope : GesteADeux, sans scope : table de l'éditeur, d'aucune société ; la société et l'établissement visés ne s'y citent que par leur uuid, relus à l'approbation ; une société n'y lit rien
- État : nouvelle
- Source : `administration-de-l-editeur.md`, « Gestes à deux personnes » ; `cahier/4`, R420 ; étude de la partie 25 (D1, Q25.3, M25.41)
- Rôle : Un geste grave de l'éditeur : son action, ce qu'il vise, le contenu de la demande et son empreinte, sa justification et sa pièce, qui l'a préparé, qui l'a décidé et quand, son état.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique : désigne le geste dans la file « À traiter » et sur l'écran d'approbation |
| `action` | varchar(60) | non | — | action de l'éditeur, de la liste fermée de « Gestes à deux personnes » |
| `contenu` | jsonb | non | — | références json : `societe` → `societes`, `etablissement` → `etablissements`, `compte` → `users` ; le contenu de la demande, la société, l'établissement et chaque ligne visés cités par leur uuid, avec l'aperçu de ce qui change et de ce que verra la société |
| `empreinte_contenu` | char(64) | non | — | secret : SHA-256 du contenu, relue à l'approbation |
| `justification` | text | non | — | justification de l'opérateur qui prépare, 20 caractères au moins |
| `piece_chemin` | varchar(255) | oui | — | clé tirée au hasard de la pièce chiffrée |
| `prepare_par` | bigint | non | — | opérateur qui prépare |
| `prepare_le` | timestamptz | non | — | instant de la préparation |
| `expire_le` | timestamptz | non | — | 24 heures après la préparation |
| `decide_par` | bigint | oui | — | autre opérateur, qui approuve ou refuse depuis sa propre session |
| `decide_le` | timestamptz | oui | — | instant de l'approbation ou du refus |
| `statut` | varchar(20) | non | prepare | prepare, fait (approuvé et fait), refuse (refusé par le second opérateur), echoue (approuvé, refusé par un contrôle de l'action à sa relecture) ou echu (non décidé dans les 24 heures) |
| `motif_refus` | varchar(255) | oui | — | motif du refus ou de l'échec |
| `created_at` | timestamptz | non | — | instant de l'inscription |
| `updated_at` | timestamptz | oui | — | instant de la décision ou de l'échéance |

- Unicités : 
  - (uuid)
- Clés étrangères : 
  - prepare_par → operateurs_editeur (id)
  - decide_par → operateurs_editeur (id)
- Contraintes : 
  - `gestes_a_deux_deux_personnes` : `decide_par IS NULL OR decide_par <> prepare_par`
  - `gestes_a_deux_statut_connu` : `statut IN ('prepare', 'fait', 'refuse', 'echoue', 'echu') AND (statut IN ('prepare', 'echu')) = (decide_par IS NULL) AND (decide_par IS NULL) = (decide_le IS NULL) AND (statut IN ('refuse', 'echoue')) = (motif_refus IS NOT NULL)`
  - `gestes_a_deux_vingt_quatre_heures` : `expire_le = prepare_le + interval '24 hours' AND (decide_le IS NULL OR decide_le <= expire_le)`
- Déclencheurs : 
  - `gestes_a_deux_effacement_apres_expiration_delete`
  - `gestes_a_deux_effacement_apres_expiration_truncate`
  - `gestes_a_deux_demande_figee`
  - `gestes_a_deux_operateurs_permis`
- Ce que font ses déclencheurs : 
  - `gestes_a_deux_effacement_apres_expiration_delete` : laisse effacer un geste avec la ligne du journal de l'éditeur qui inscrit sa fin, à son terme, par la fonction unique des effacements ; refuse toute autre suppression (`caisse-et-clotures.md`, « Seules s'effacent »).
  - `gestes_a_deux_demande_figee` : refuse tout changement de l'action, de la société, de l'établissement, du contenu, de son empreinte, de la justification, de la pièce, de la préparation et du terme ; la décision ou l'échéance se pose une seule fois, et jamais après `expire_le`.
  - `gestes_a_deux_operateurs_permis` : refuse une préparation par un opérateur qui n'est pas actif ou dont le rôle est `approbation`, et une décision par un opérateur qui n'est pas actif ou qui a préparé le geste.
- Index : partiel (expire_le) des seuls gestes préparés, pour la file « À traiter » et la tâche qui les fait échoir (`developpement.md`, « Vitesse », « Espace de l'éditeur »).
- Le geste n'a ni `societe_id` ni `etablissement_id` : `journal_editeur`, `ouvertures_editeur` et `recuperations_propriete` le citent par une clé simple, qu'aucune portée ne doit porter ; à l'approbation, l'action relit par leur uuid la société et l'établissement du contenu, dans la société visée, et refait chacun de ses contrôles.
- Tant qu'un seul opérateur est actif, un geste se prépare puis échoit ; l'écran dit « Un autre opérateur doit approuver ce geste. ». La préparation, l'approbation et le refus portent chacun leur jeton (`actions_traitees_editeur`) et s'inscrivent au journal de l'éditeur.

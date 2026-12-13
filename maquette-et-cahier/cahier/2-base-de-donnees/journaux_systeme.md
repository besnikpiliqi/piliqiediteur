# `journaux_systeme`

- Partie : [2 · Vérification de la société et journal d'audit](partie-02-verification-et-audit.md)
- Niveau : Site (globale)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : étude de la partie 25 : les journaux du système (erreurs, alertes, tâches), sans donnée personnelle, effacés un an après leur écriture (CNIL, délibération n° 2021-122, § 8) ; ne se crée qu'avec la réponse de l'éditeur sur les outils extérieurs de son espace (Q25.7, ouverte) (D6, C25.8, F25.9, M25.41)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Site (globale) · portée `GLOBALE`
- Modèle et scope : JournalSysteme, sans scope : table de l'éditeur, d'aucune société, lue par l'administrateur de l'éditeur seul
- État : nouvelle
- Source : `administration-de-l-editeur.md`, « Statistiques et journaux du système » ; `caisse-et-clotures.md`, « Seules s'effacent » ; `cahier/4`, R425 ; étude de la partie 25 (D6, C25.8, F25.9)
- Rôle : Une erreur, une alerte ou le compte rendu d'une tâche : sa source, sa gravité, son résumé, son détail technique et sa lecture.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique : désigne la ligne dans les journaux du système |
| `source` | varchar(60) | non | — | file, tâche ou service d'où vient la ligne |
| `gravite` | varchar(20) | non | — | info, avertissement, erreur ou critique |
| `resume` | varchar(255) | non | — | résumé, sans donnée personnelle |
| `detail` | text | oui | — | détail technique, sans corps de requête, adresse e-mail, identifiant de connexion, adresse IP ni nom ; une société ou un établissement s'y cite au plus par son uuid |
| `survenu_le` | timestamptz | non | — | instant de l'événement |
| `lu_le` | timestamptz | oui | — | instant où un administrateur de l'éditeur l'a marquée lue |
| `lu_par` | bigint | oui | — | administrateur de l'éditeur qui l'a marquée lue |
| `expire_le` | timestamptz | non | — | un an après l'événement |

- Unicités : 
  - (uuid)
- Clés étrangères : 
  - lu_par → operateurs_editeur (id)
- Contraintes : 
  - `journaux_systeme_gravite_connue` : `gravite IN ('info', 'avertissement', 'erreur', 'critique')`
  - `journaux_systeme_un_an` : `expire_le = survenu_le + interval '1 year'`
  - `journaux_systeme_lecture_complete` : `(lu_le IS NULL) = (lu_par IS NULL)`
- Déclencheurs : 
  - `journaux_systeme_effacement_apres_expiration_delete`
  - `journaux_systeme_effacement_apres_expiration_truncate`
  - `journaux_systeme_evenement_fige`
- Ce que font ses déclencheurs : 
  - `journaux_systeme_evenement_fige` : refuse tout changement d'une ligne écrite, sauf la marque de lecture, posée une seule fois.
- Index : partiel (survenu_le) des seules lignes non lues, puis (survenu_le), pour la page « non lues d'abord » (`developpement.md`, « Vitesse », « Espace de l'éditeur »).
- Le décret n° 2021-1362 ne fonde pas cette durée : il ne vise que les fournisseurs d'accès et les hébergeurs de la LCEN pour leurs services de communication au public en ligne (R425).

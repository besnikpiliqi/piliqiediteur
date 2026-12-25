# archives_fiscales

- Niveau : Établissement
- Partie : etablissement/caisse-securisee
- Reprend : nouvelle
- Rôle : l'archive signée d'un exercice clos de la caisse.
- Règles : caisse-et-clotures.md:66,67,109,110,120, conservation-et-effacements.md:16, outillage.md:76
- Droits : ajout seul
- Formulaire : aucune
- Conservation : dix ans, sans effacement

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| cloture_periode_id | → clotures_periodes | non | — | clôture de l'exercice qu'elle archive |
| format | texte(1,60) | non | — | format de l'archive et sa version |
| chemin | texte(1,255) | non | — | clé du fichier dans le stockage |
| taille | grand(1,9223372036854775807) | non | — | octets |
| empreinte | texte(64,64) | non | — | SHA-256 du fichier |
| signature | texte(1,1000) | non | — | signature de l'empreinte |
| algorithme | texte(1,30) | non | — | algorithme de la signature |
| cle_id | texte(1,64) | non | — | nom de la clé de signature, gardée hors de la base |
| version_module | texte(1,20) | non | — | version du module de caisse |

- Unique : (etablissement_id, cloture_periode_id)
- Contrôle : `archives_fiscales_empreinte_forme` : `empreinte ~ '^[0-9a-f]{64}$'`
- Déclencheur : `archives_fiscales_20_d_un_exercice` : refuse l'archive d'une clôture du mois

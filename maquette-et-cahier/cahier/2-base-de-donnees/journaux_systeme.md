# journaux_systeme

- Niveau : Éditeur
- Partie : editeur/journaux-du-systeme
- Reprend : nouvelle
- Rôle : une ligne des journaux du système (vérification de la nuit, courriers, chaînes, tâches), écrite de partout par la seule fonction de la base faite pour elle, et lue par les administrateurs de l'éditeur.
- Règles : administration-de-l-editeur.md:22,68-71,92, tables-de-la-base.md:31,147, vitesse-et-tables-de-totaux.md:96, conservation-et-effacements.md:51
- Droits : modifier (lu_le, lu_par_id)
- Formulaire : aucune
- Conservation : un an après son écriture, puis supprimée par la fonction des effacements

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| source | texte(1,60) | non | — | tâche, file ou service d'où vient la ligne |
| gravite | liste(information, avertissement, erreur) | non | — | gravité |
| resume | texte(1,255) | non | — | ce qui s'est passé, sans donnée personnelle |
| detail | texte(1,10000) | oui | — | détail technique, sans corps de requête, adresse e-mail, identifiant, adresse IP ni nom ; une société ou un établissement ne s'y cite que par son uuid |
| lu_le | instant | oui | — | « Marquer comme lu » |
| lu_par_id | → operateurs_editeur | oui | — | administrateur de l'éditeur qui l'a marquée |

- Contrôle : `journaux_systeme_lecture_entiere` : `(lu_le IS NULL) = (lu_par_id IS NULL)`
- Index : (created_at DESC, id DESC) où `lu_le IS NULL` — « Non lus d'abord », et leur compteur
- Index : (created_at DESC, id DESC) — « Tous », et fonction des effacements, un an après l'écriture
- Index : (gravite, created_at DESC, id DESC) — filtre « Gravité »
- Figé : toujours : source, gravite, resume, detail — une ligne écrite ne change pas
- Figé : quand `lu_le IS NOT NULL` : lu_le, lu_par_id

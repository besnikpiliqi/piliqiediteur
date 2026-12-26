### postes_reconnus

- Niveau : Établissement
- Partie : etablissement/postes-reconnus
- Reprend : `database/migrations/2026_10_02_200007_create_postes_reconnus_table.php`
- Rôle : un navigateur reconnu d'un établissement, seul endroit où un compte s'ouvre avec son identifiant pour mot de passe.
- Règles : TAB65, CNX30, CNX74, CNX75, CNX76, CNX77, CNX78, EAF118, ISO98
- Droits : ajouter, modifier (derniere_connexion_le, retire_le, retire_par_id, retire_par_nom), supprimer
- Formulaire : nom
- Conservation : un an après son retrait, puis supprimé

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| nom | texte(1,100) | non | — | nom donné au poste |
| jeton_hache | texte(64,64) | non | — | secret : empreinte SHA-256 du témoin gardé par le navigateur, comparée en temps constant, sans unicité |
| derniere_connexion_le | instant | non | — | dernière connexion réussie depuis ce poste ; l'instant de sa reconnaissance au départ |
| reconnu_par_id | → users | non | — | compte qui l'a reconnu |
| reconnu_par_nom | texte(1,255) | non | — | son nom à cet instant |
| retire_le | instant | oui | — | retrait, à la main ou d'office après treize mois sans connexion |
| retire_par_id | → users | oui | — | compte qui l'a retiré ; vide pour un retrait d'office |
| retire_par_nom | texte(1,255) | oui | — | son nom à cet instant |

- Contrôle : `postes_reconnus_nom_ecrit` : `nom ~ '\S'` — jamais des espaces seuls
- Contrôle : `postes_reconnus_retrait_entier` : `(retire_par_id IS NULL) = (retire_par_nom IS NULL) AND (retire_par_id IS NULL OR retire_le IS NOT NULL)` — un auteur va avec son nom et un retrait
- Index : (etablissement_id, created_at DESC, id DESC) — page « Postes reconnus »
- Index : (uuid) — poste désigné par le témoin du navigateur, lu par sa fonction avant tout contexte
- Index : (societe_id, derniere_connexion_le) où `retire_le IS NULL` — tâche qui retire d'office un poste sans connexion depuis treize mois
- Index : (societe_id, retire_le) où `retire_le IS NOT NULL` — tâche qui supprime un poste retiré depuis un an
- Figé : toujours : nom, jeton_hache, reconnu_par_id, reconnu_par_nom — un poste reconnu ne change plus
- Déclencheur : `postes_reconnus_20_retrait_definitif` : refuse de changer un poste retiré
- Déclencheur : `postes_reconnus_20_suppression_au_terme` : refuse la suppression d'un poste qui n'est pas retiré depuis un an

# codes_de_secours

- Niveau : Société
- Partie : acces/connexion
- Reprend : nouvelle
- Rôle : un des dix codes à usage unique qui remplacent l'application d'authentification d'un compte.
- Règles : connexion-et-securite.md:33,36,37,38, emails-audit-fichiers.md:117,122, conservation-et-effacements.md:45
- Droits : ajouter, modifier (en_service, utilise_le), supprimer
- Formulaire : aucune
- Conservation : jusqu'au lot suivant, à la désactivation ou à la remise à zéro de la double authentification, ou au retrait du compte, puis supprimé
- Sans uuid

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| user_id | → users | non | — | compte du code |
| rang | petit(1,10) | non | — | rang du code dans son lot de dix |
| code_hache | texte(1,255) | non | — | secret : empreinte argon2id du code, avec son propre sel |
| en_service | booléen | non | false | le lot sert après « Terminer » ; jusque-là, le lot d'avant reste en service |
| utilise_le | instant | oui | — | usage du code, qui ne sert qu'une fois |

- Unique : `codes_de_secours_dix_par_lot` : (societe_id, user_id, en_service, rang)
- Contrôle : `codes_de_secours_usage_en_service` : `utilise_le IS NULL OR en_service` — un code ne sert qu'une fois son lot en service
- Figé : toujours : user_id, rang, code_hache — un code ne se réécrit pas
- Déclencheur : `codes_de_secours_20_usage_unique` : refuse de changer ou de vider l'instant d'usage d'un code déjà utilisé, et de remettre hors service un lot en service

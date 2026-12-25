# migrations

- Niveau : Technique
- Partie : commun/outillage
- Reprend : nouvelle
- Rôle : les migrations déjà passées sur la base ; Laravel crée la table lui-même.
- Règles : tables-de-la-base.md:32,157
- Droits : lecture seule
- Formulaire : aucune — le rôle des migrations écrit seul la table
- Conservation : sans effacement

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| id | entier(1,2147483647) | non | — | rang, tiré par Laravel |
| migration | texte(1,255) | non | — | nom du fichier de la migration |
| batch | entier(1,2147483647) | non | — | numéro du passage |

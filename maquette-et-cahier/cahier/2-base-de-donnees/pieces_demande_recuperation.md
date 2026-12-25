# pieces_demande_recuperation

- Niveau : Éditeur
- Partie : editeur/recuperations
- Reprend : nouvelle
- Rôle : une pièce chiffrée jointe à une demande de récupération ou de transfert forcé, écrite par la fonction de la base qui range la demande et ouverte dans la page par un opérateur, jamais téléchargée.
- Règles : administration-de-l-editeur.md:48, emails-audit-fichiers.md:83,90,95,114, donnees-personnelles.md:45, tables-de-la-base.md:147, conservation-et-effacements.md:51
- Droits : lecture seule
- Formulaire : nature
- Conservation : 30 jours après le refus de la demande, la décision des deux opérateurs, l'abandon ou la clôture de la procédure, ou après l'examen d'une demande recevable qu'aucune société de ce SIREN ne reçoit, puis supprimée avec son fichier par la fonction des effacements

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| demande_id | → demandes_recuperation | non | — | demande à laquelle elle est jointe |
| nature | liste(kbis, sirene, identite, mandat) | non | — | extrait Kbis ou avis de situation au répertoire Sirene de moins de trois mois, pièce d'identité, ou mandat |
| nom | texte(1,255) | non | — | nom du fichier, réécrit avec l'extension de son type |
| format | liste(pdf, jpeg, png) | non | — | type lu dans le contenu du fichier |
| taille | entier(1,10485760) | non | — | taille en octets, 10 Mo au plus |
| chemin | texte(1,255) | non | — | clé tirée au hasard du fichier chiffré dans le stockage |
| empreinte | texte(64,64) | non | — | empreinte SHA-256 du fichier reçu |

- Index : (demande_id, id) — pièces de la demande, et leur effacement
- Figé : toujours : demande_id, nature, nom, format, taille, chemin, empreinte — une pièce déposée ne change plus

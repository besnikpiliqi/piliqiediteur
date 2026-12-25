# pieces_verification

- Niveau : Société
- Partie : societe/verification
- Reprend : `database/migrations/2026_10_02_100014_create_pieces_verification_table.php`
- Rôle : un fichier déposé pour qu'un opérateur de l'éditeur examine une inscription qui n'a pas reçu son courrier.
- Règles : inscription-et-verification.md:28,33,34,39,41, emails-audit-fichiers.md:83,90,95,101,103,110,113, conservation-et-effacements.md:24,33
- Droits : ajouter, modifier (nom, chemin, effacee_le)
- Formulaire : nature
- Conservation : le fichier et son nom s'effacent dès la décision de l'éditeur, au plus tard trente jours après le dépôt ; la ligne se supprime par la fonction des effacements avec la vérification, au terme de `societes.verification_conservee_jusqu_au`

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| depot | petit(1,2) | non | — | premier dépôt, ou le seul nouveau dépôt permis |
| nature | liste(extrait, piece_identite) | non | — | extrait Kbis ou du registre national de moins de trois mois, ou pièce d'identité du représentant légal |
| nom | texte(1,255) | oui | — | nom du fichier, réécrit avec l'extension de son type ; vidé avec lui |
| format | liste(pdf, jpeg, png) | non | — | type lu dans le contenu du fichier |
| taille | entier(1,10485760) | non | — | taille en octets, 10 Mo au plus |
| chemin | texte(1,255) | oui | — | clé tirée au hasard du fichier chiffré dans le stockage ; vidée avec lui |
| empreinte | texte(64,64) | non | — | empreinte SHA-256 du fichier reçu |
| deposee_par_id | → users | non | — | propriétaire qui l'a déposée |
| deposee_par_nom | texte(1,255) | non | — | son nom à cet instant |
| effacee_le | instant | oui | — | effacement du fichier |

- Contrôle : `pieces_verification_fichier_ou_efface` : `(effacee_le IS NULL AND num_nonnulls(nom, chemin) = 2) OR (effacee_le IS NOT NULL AND num_nonnulls(nom, chemin) = 0)` — un fichier gardé, ou plus rien de lui
- Index : (societe_id, depot, created_at, id) — page « Vérification » : pièces déposées
- Index : (created_at) où `effacee_le IS NULL` — file « À traiter » de l'éditeur, rappel au vingtième jour et effacement au trentième
- Figé : toujours : depot, nature, format, taille, empreinte, deposee_par_id, deposee_par_nom — une pièce déposée ne change plus
- Figé : quand `effacee_le IS NOT NULL` : toute la ligne — un fichier effacé ne revient pas
- Déclencheur : `pieces_verification_20_inscription_en_attente` : refuse une pièce dans une société déjà validée ou une inscription close, et un second dépôt tant qu'un fichier du premier est gardé

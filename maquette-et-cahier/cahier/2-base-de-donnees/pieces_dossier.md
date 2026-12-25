# pieces_dossier

- Niveau : Cabinet
- Partie : cabinet/pieces
- Reprend : nouvelle
- Rôle : un fichier du cabinet dans un dossier ou dans le foyer fiscal qui lui est rattaché : élément de vigilance, ancienne lettre de mission papier, pièce jointe d'une feuille maîtresse, accord d'honoraires, paiement sous mandat, document d'un foyer ; les pièces du client restent des lignes de la société.
- Règles : equipe-du-cabinet.md:49,69,72,74,76, tables-de-la-base-suite.md:16,19, tables-de-la-base.md:47,53, isolation-et-lectures.md:44,49, methodes-du-cabinet.md:44, missions-du-cabinet.md:17,46,47, production-comptable-du-cabinet.md:28, emails-audit-fichiers.md:83,86,95,99-103, conservation-et-effacements.md:34, demandes-repetees.md:26,27
- Droits : ajouter, modifier (lien_id)
- Formulaire : nature, date_piece
- Conservation : une pièce de la vigilance, cinq ans après la fin de la relation ou le refus de la mission, puis supprimée par la fonction des effacements ; toute autre, dix ans, sans purge, même après la fin du lien

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| dossier_id | → dossiers_cabinet | oui | — | dossier ; vide pour une pièce d'un foyer fiscal |
| foyer_id | → foyers_fiscaux | oui | — | foyer fiscal, dont le dossier de rattachement peut changer |
| nature | liste(vigilance, lettre_papier, feuille, accord_honoraires, paiement_sous_mandat, foyer) | non | — | ce qu'est la pièce |
| lien_id | → relations_dossier | oui | — | lien de la relation où se range une pièce de la vigilance ; à la reliaison, elle passe à la nouvelle relation ; vide pour toute autre pièce |
| feuille_travail_id | → feuilles_travail | oui | — | ligne d'une feuille maîtresse que la pièce justifie |
| date_piece | jour | oui | — | date de l'ancienne lettre papier, ou de l'accord écrit du client |
| nom_fichier | texte(1,255) | non | — | nom du fichier reçu, réécrit avec l'extension de son type |
| format | liste(pdf, jpeg, png, heic) | non | — | type lu dans le contenu de l'original |
| taille | entier(1,10485760) | non | — | taille de l'original, en octets |
| empreinte | texte(64,64) | non | — | empreinte SHA-256 de l'original |
| chemin | texte(1,255) | non | — | original gardé octet pour octet dans l'espace du cabinet |
| chemin_affichage | texte(1,255) | oui | — | copie nettoyée d'une photo, en JPEG pour un HEIC ; vide pour un PDF |
| deposee_par_id | → users | non | — | compte du cabinet qui l'a déposée |
| deposee_par_nom | texte(1,255) | non | — | son nom à cet instant |

- Clé : (societe_id, dossier_id, lien_id) → relations_dossier (societe_id, dossier_id, lien_id)
- Clé : (societe_id, dossier_id, feuille_travail_id) → feuilles_travail (societe_id, dossier_id, id)
- Contrôle : `pieces_dossier_dossier_ou_foyer` : `(nature = 'foyer') = (foyer_id IS NOT NULL) AND (nature = 'foyer') = (dossier_id IS NULL)` — un dossier ou un foyer, jamais les deux
- Contrôle : `pieces_dossier_de_sa_nature` : `(nature = 'vigilance') = (lien_id IS NOT NULL) AND (nature = 'feuille') = (feuille_travail_id IS NOT NULL) AND (nature IN ('lettre_papier', 'accord_honoraires')) = (date_piece IS NOT NULL)` — seule une pièce de la vigilance se range par relation
- Contrôle : `pieces_dossier_empreinte_lisible` : `empreinte ~ '^[0-9a-f]{64}$'`
- Contrôle : `pieces_dossier_copie_d_une_image` : `(format = 'pdf') = (chemin_affichage IS NULL)` — une image a sa copie nettoyée
- Index : (societe_id, dossier_id, nature, id DESC) où `dossier_id IS NOT NULL` — pièces d'un dossier, par nature
- Index : (societe_id, foyer_id, id DESC) où `foyer_id IS NOT NULL` — pièces d'un foyer fiscal
- Figé : toujours : dossier_id, foyer_id, nature, feuille_travail_id, date_piece, nom_fichier, format, taille, empreinte, chemin, chemin_affichage, deposee_par_id, deposee_par_nom — un fichier reçu ne change jamais
- Déclencheur : `pieces_dossier_20_relation_reprise` : refuse de changer la relation d'une pièce autrement que de la relation reprise à la nouvelle, dans la transaction du nouveau lien
- Déclencheur : `pieces_dossier_20_equipe_et_dossier_lie` : refuse un dépôt dans un dossier, ou un foyer rattaché à un dossier, au lien terminé, ou d'un compte sans rôle dans l'équipe du dossier ou du foyer, ou à la consultation ; le propriétaire et le responsable du dispositif déposent aussi une pièce de la vigilance

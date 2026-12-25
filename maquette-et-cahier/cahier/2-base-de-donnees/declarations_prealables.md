# declarations_prealables

- Niveau : Société
- Partie : societe/stock-et-occasions
- Reprend : nouvelle
- Rôle : déclaration préalable de la société à la préfecture, avec son récépissé, exigée avant d'ouvrir un premier livre de police ; un nouveau récépissé remplace l'ancien, qui reste dans l'historique.
- Règles : livre-de-police-et-occasion.md:16,19,25, comptes-et-equipe.md:62, place-des-documents.md:14, emails-audit-fichiers.md:93
- Droits : ajouter, modifier (nom_fichier, format, taille, empreinte, chemin, chemin_affichage, remplacee_le)
- Formulaire : numero_recepisse, date_recepisse, prefecture
- Conservation : dix ans, sans effacement

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| numero_recepisse | texte(1,60) | non | — | numéro du récépissé |
| date_recepisse | jour | non | — | date du récépissé, jamais à venir |
| prefecture | texte(1,150) | non | — | préfecture ou sous-préfecture |
| nom_fichier | texte(1,255) | oui | — | nom du fichier reçu, réécrit avec l'extension de son type ; vide tant que le récépissé n'est pas joint |
| format | liste(pdf, jpeg, png, heic) | oui | — | type lu dans le contenu de l'original |
| taille | grand(1,10485760) | oui | — | taille de l'original en octets ; elle ne compte pas dans la place des documents |
| empreinte | texte(64) | oui | — | empreinte SHA-256 de l'original |
| chemin | texte(1,255) | oui | — | original gardé octet pour octet dans le stockage objet |
| chemin_affichage | texte(1,255) | oui | — | copie nettoyée d'une photo ; vide pour un PDF |
| saisie_par_id | → users | non | — | compte qui l'a saisie |
| remplacee_le | instant | oui | — | instant où un nouveau récépissé la remplace ; vide : en vigueur |

- Unique : `declarations_prealables_une_en_vigueur` : (societe_id) où `remplacee_le IS NULL`
- Contrôle : `declarations_prealables_fichier_entier` : `num_nonnulls(nom_fichier, format, taille, empreinte, chemin) IN (0, 5) AND CASE WHEN format IS NULL THEN chemin_affichage IS NULL ELSE (format = 'pdf') = (chemin_affichage IS NULL) END`
- Contrôle : `declarations_prealables_empreinte_forme` : `empreinte IS NULL OR empreinte ~ '^[0-9a-f]{64}$'`
- Index : (societe_id, created_at DESC, id DESC) — historique des récépissés
- Figé : toujours : numero_recepisse, date_recepisse, prefecture, saisie_par_id
- Figé : quand `chemin IS NOT NULL` : nom_fichier, format, taille, empreinte, chemin, chemin_affichage — le fichier se joint une seule fois
- Figé : quand `remplacee_le IS NOT NULL` : remplacee_le
- Déclencheur : `declarations_prealables_20_societe_d_occasion` : refuse une déclaration dans une société dont aucun établissement n'a coché « Objets d'occasion », et une date à venir

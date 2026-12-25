# vehicules_personnels

- Niveau : Société
- Partie : societe/charges
- Reprend : nouvelle
- Rôle : un véhicule personnel d'un compte de la société, avec sa carte grise, pour ses indemnités kilométriques.
- Règles : charges-et-tva.md:50-53, emails-audit-fichiers.md:89, place-des-documents.md:14, demandes-repetees.md:29
- Droits : ajouter, modifier (type, puissance, electrique, immatriculation, carte_grise_nom, carte_grise_format, carte_grise_taille, carte_grise_empreinte, carte_grise_chemin, carte_grise_chemin_affichage, carte_grise_recue_le, retire_le)
- Formulaire : type, puissance, electrique, immatriculation
- Conservation : dix ans, sans effacement

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| user_id | → users | non | — | compte de la société à qui est le véhicule |
| type | liste(automobile, deux_roues, cyclomoteur) | non | — | automobile, deux-roues de plus de 50 cm³, ou cyclomoteur |
| puissance | petit(1,99) | oui | — | puissance administrative ; vide pour un cyclomoteur |
| electrique | booléen | non | false | « 100 % électrique » |
| immatriculation | texte(2,20) | non | — | immatriculation |
| immatriculation_cle | compacte(immatriculation) | non | — | immatriculation, lettres et chiffres seuls |
| carte_grise_nom | texte(1,255) | oui | — | nom du fichier de la carte grise, réécrit avec l'extension de son type ; vide, comme les colonnes qui suivent, tant qu'elle n'est pas déposée |
| carte_grise_format | liste(pdf, jpeg, png, heic) | oui | — | type lu dans le contenu |
| carte_grise_taille | grand(1,10485760) | oui | — | taille de l'original, en octets |
| carte_grise_empreinte | texte(64) | oui | — | empreinte SHA-256 de l'original |
| carte_grise_chemin | texte(1,255) | oui | — | original gardé octet pour octet dans le stockage objet |
| carte_grise_chemin_affichage | texte(1,255) | oui | — | copie nettoyée d'une photo ; vide pour un PDF |
| carte_grise_recue_le | instant | oui | — | instant de la réception |
| retire_le | instant | oui | — | remplacé par un autre véhicule : il ne reçoit plus de trajet |

- Unique : `vehicules_personnels_une_immatriculation_active` : (societe_id, user_id, immatriculation_cle) où `retire_le IS NULL`
- Contrôle : `vehicules_personnels_puissance_du_type` : `(type = 'cyclomoteur') = (puissance IS NULL)`
- Contrôle : `vehicules_personnels_immatriculation_ecrite` : `immatriculation ~ '[[:alnum:]]'`
- Contrôle : `vehicules_personnels_carte_grise_entiere` : `num_nonnulls(carte_grise_nom, carte_grise_format, carte_grise_taille, carte_grise_empreinte, carte_grise_chemin, carte_grise_recue_le) IN (0, 6) AND (carte_grise_format IS NULL OR carte_grise_format = 'pdf') = (carte_grise_chemin_affichage IS NULL)`
- Contrôle : `vehicules_personnels_empreinte_forme` : `carte_grise_empreinte IS NULL OR carte_grise_empreinte ~ '^[0-9a-f]{64}$'`
- Figé : toujours : user_id
- Figé : quand `retire_le IS NOT NULL` : toute la ligne
- Déclencheur : `vehicules_personnels_20_sans_trajet_valide` : refuse de changer, hors son retrait, un véhicule qui porte un trajet validé, et l'immatriculation d'un véhicule dont les kilomètres d'une année sont déjà saisis, dans quelque établissement que ce soit, lus par une fonction de la base
- Déclencheur : `vehicules_personnels_20_compte_permis` : refuse un véhicule d'un compte de l'expert-comptable déclaré, ou du propriétaire d'une entreprise individuelle

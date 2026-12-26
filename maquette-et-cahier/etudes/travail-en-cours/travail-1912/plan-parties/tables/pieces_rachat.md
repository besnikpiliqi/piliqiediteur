### pieces_rachat

- Niveau : Établissement
- Partie : etablissement/livre-de-police
- Reprend : nouvelle
- Rôle : fichier joint à une ligne du livre de police (photo d'un objet, bon de rachat, contrat de dépôt ou restitution signés) ou au livre (récépissé de la déclaration d'un déménagement) ; jamais une copie de pièce d'identité.
- Règles : LDP24,34,40,41,49,82,83,87, ACS26, CSE37, PLD14, EAF93,97
- Droits : ajout seul
- Formulaire : nature, objet_rachete_id, declaree_le, declaration_lieu, declaration_service, declaration_recepisse_numero
- Conservation : dix ans ; le fichier d'un bon de rachat et d'un contrat de dépôt s'efface seul dix ans après la clôture de l'exercice de sa pièce d'achat, la ligne restant

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| nature | liste(photo_objet, bon_signe, contrat_depot, restitution_signee, declaration_demenagement) | non | — | ce qu'est le fichier |
| rachat_id | → rachats | oui | — | ligne du livre ; vide pour une pièce du livre |
| livre_id | → livres_police | oui | — | livre dont le changement de SIRET a été déclaré |
| mention_id | → mentions_rachat | oui | — | mention qui joint le fichier après l'inscription, ou restitution qu'il signe |
| objet_rachete_id | → objets_rachetes | oui | — | objet d'une photo |
| declaree_le | jour | oui | — | « Déclaration faite le … », pour un déménagement |
| declaration_lieu | liste(commissariat, mairie) | oui | — | où un déménagement est déclaré |
| declaration_service | texte(1,150) | oui | — | nom du commissariat ou de la mairie |
| declaration_recepisse_numero | texte(1,60) | oui | — | numéro du récépissé de cette déclaration, quand il en a un |
| nom_fichier | texte(1,255) | non | — | nom du fichier reçu, réécrit avec l'extension de son type |
| format | liste(pdf, jpeg, png, heic) | non | — | type lu dans le contenu de l'original |
| taille | grand(1,10485760) | non | — | taille de l'original en octets ; elle ne compte pas dans la place des documents |
| empreinte | texte(64) | non | — | empreinte SHA-256 de l'original, hors de la chaîne du livre |
| chemin | texte(1,255) | oui | — | original gardé octet pour octet dans le stockage objet ; vide une fois effacé |
| chemin_affichage | texte(1,255) | oui | — | copie nettoyée d'une photo ; vide pour un PDF ou une fois effacée |
| depose_par_id | → users | non | — | compte qui a joint le fichier |
| efface_le | instant | oui | — | effacement du fichier |

- Clé : (etablissement_id, rachat_id, mention_id) → mentions_rachat (etablissement_id, rachat_id, id)
- Clé : (etablissement_id, rachat_id, objet_rachete_id) → objets_rachetes (etablissement_id, rachat_id, id)
- Contrôle : `pieces_rachat_ligne_ou_livre` : `num_nonnulls(rachat_id, livre_id) = 1 AND (nature = 'declaration_demenagement') = (livre_id IS NOT NULL) AND (livre_id IS NULL) = (declaree_le IS NULL)`
- Contrôle : `pieces_rachat_declaration_entiere` : `num_nonnulls(declaration_lieu, declaration_service) = CASE WHEN nature = 'declaration_demenagement' THEN 2 ELSE 0 END AND (declaration_recepisse_numero IS NULL OR nature = 'declaration_demenagement')` — une déclaration dit où elle est faite
- Contrôle : `pieces_rachat_mention_et_objet` : `(nature <> 'restitution_signee' OR mention_id IS NOT NULL) AND (objet_rachete_id IS NULL OR nature = 'photo_objet') AND (livre_id IS NULL OR mention_id IS NULL)`
- Contrôle : `pieces_rachat_empreinte_forme` : `empreinte ~ '^[0-9a-f]{64}$'`
- Contrôle : `pieces_rachat_fichier_garde_ou_efface` : `CASE WHEN efface_le IS NULL THEN chemin IS NOT NULL AND (format = 'pdf') = (chemin_affichage IS NULL) ELSE num_nonnulls(chemin, chemin_affichage) = 0 AND nature IN ('bon_signe', 'contrat_depot') END`
- Index : (etablissement_id, rachat_id, nature, id) où `rachat_id IS NOT NULL` — fichiers d'une ligne du livre, et lignes sans bon signé, « Bon manquant »
- Index : (etablissement_id, created_at) où `efface_le IS NULL AND nature IN ('bon_signe', 'contrat_depot')` — tâche qui efface les bons et les contrats au terme de leur conservation
- Déclencheur : `pieces_rachat_20_piece_de_sa_nature` : refuse un contrat ou une restitution hors d'un dépôt, un bon de rachat sur un dépôt, et un fichier ajouté après l'inscription sans sa mention, hors une photo

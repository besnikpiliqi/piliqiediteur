# journal_editeur

- Niveau : Éditeur
- Partie : editeur/journal-de-l-editeur
- Reprend : nouvelle
- Rôle : une ligne du journal de l'éditeur, chaînée par durée de conservation ; hors de l'espace de l'éditeur (essai de connexion, code saisi, opposition, tâche de la nuit, commande du serveur), la fonction de la base faite pour lui l'écrit.
- Règles : administration-de-l-editeur.md:27,29,35-39,46,69,73,78,81,92,94, tables-de-la-base.md:58,147,163,165,173, demandes-repetees.md:30, vitesse-et-tables-de-totaux.md:96, conservation-et-effacements.md:51
- Droits : ajout seul
- Formulaire : aucune
- Conservation : aucune ligne ne se supprime ; la fonction des effacements vide un acte après dix ans et une connexion après un an, avec le geste, l'ouverture ou la procédure dont elle inscrit la fin ; le rang et les deux empreintes restent

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| nature | liste(acte, connexion) | non | — | acte sur une société, une personne ou un référentiel, gardé dix ans ; connexion, échec ou session d'un opérateur, gardés un an ; chaque nature a sa chaîne |
| sequence | grand(1,9223372036854775807) | non | — | rang de la ligne dans sa chaîne |
| action | texte(1,60) | non | — | ce qui a été fait |
| operateur_id | → operateurs_editeur | oui | — | opérateur qui agit ou qui a préparé ; vide pour une tâche, une commande du serveur ou un identifiant inconnu |
| second_operateur_id | → operateurs_editeur | oui | — | opérateur qui a approuvé ou refusé |
| geste_id | → gestes_a_deux | oui | — | geste à deux dont la ligne inscrit la préparation ou la fin |
| societe_id | → societes | oui | — | société visée ; un acte qui en touche deux a une ligne pour chacune |
| etablissement_id | → etablissements | oui | — | établissement visé, de cette société |
| categorie_motif | liste(demande_societe, erreur, securite, requisition, justice, impaye, fraude) | oui | — | catégorie du motif, seule écrite au journal d'audit de la société |
| justification | texte(1,2000) | oui | — | justification entière, ou motif d'une intervention urgente, jamais envoyés à la société |
| piece_chemin | texte(1,255) | oui | — | clé tirée au hasard de la pièce chiffrée dans le stockage |
| piece_empreinte | texte(64,64) | oui | — | empreinte SHA-256 de cette pièce |
| details | json | oui | — | ce qui change, avant et après ; références json : compte → users, operateur → operateurs_editeur, ouverture → ouvertures_editeur, demande → demandes_recuperation, recuperation → recuperations_propriete, violation → violations_editeur, maintenance → maintenances, facture → factures_editeur, chacune par son uuid ; pour une connexion, le nom de l'appareil |
| resultat | liste(fait, refuse) | non | — | fait, ou refusé avec son motif |
| motif_refus | texte(1,500) | oui | — | motif d'un refus |
| identifiant_saisi | texte(1,60) | oui | — | identifiant saisi à une connexion refusée |
| adresse_ip | texte(2,45) | oui | — | adresse IP d'une connexion, d'un échec ou d'une session, seules lignes qui la gardent |
| cle_id | texte(1,40) | non | — | nom de la clé HMAC qui a calculé les deux empreintes ; la clé reste hors de la base |
| empreinte_contenu | texte(64,64) | non | — | HMAC-SHA256 du contenu de la ligne |
| empreinte | texte(64,64) | non | — | HMAC-SHA256 de l'empreinte de la ligne d'avant et de l'empreinte du contenu |
| videe_le | instant | oui | — | instant où la fonction des effacements a vidé la ligne |

- Unique : `journal_editeur_rang` : (nature, sequence)
- Contrôle : `journal_editeur_entiere_ou_videe` : `videe_le IS NULL OR num_nonnulls(operateur_id, second_operateur_id, geste_id, societe_id, etablissement_id, categorie_motif, justification, piece_chemin, piece_empreinte, details, motif_refus, identifiant_saisi, adresse_ip) = 0` — une ligne entière, ou vidée
- Contrôle : `journal_editeur_connexion_a_part` : `CASE nature WHEN 'connexion' THEN num_nonnulls(second_operateur_id, geste_id, societe_id, etablissement_id, categorie_motif, justification, piece_chemin) = 0 ELSE num_nonnulls(identifiant_saisi, adresse_ip) = 0 END` — seules les connexions gardent une adresse IP
- Contrôle : `journal_editeur_refus_motive` : `videe_le IS NOT NULL OR (resultat = 'refuse') = (motif_refus IS NOT NULL)` — un refus a son motif
- Contrôle : `journal_editeur_deux_personnes` : `second_operateur_id IS NULL OR (operateur_id IS NOT NULL AND second_operateur_id <> operateur_id)`
- Contrôle : `journal_editeur_etablissement_de_sa_societe` : `etablissement_id IS NULL OR societe_id IS NOT NULL`
- Contrôle : `journal_editeur_piece_entiere` : `(piece_chemin IS NULL) = (piece_empreinte IS NULL)`
- Contrôle : `journal_editeur_details_objet` : `details IS NULL OR jsonb_typeof(details) = 'object'` — des clés et des valeurs
- Index : (created_at DESC, id DESC) — page « Journal de l'éditeur », cinquante par page, filtre « Période »
- Index : (operateur_id, created_at DESC, id DESC) où `operateur_id IS NOT NULL` — filtre « Opérateur »
- Index : (second_operateur_id, created_at DESC, id DESC) où `second_operateur_id IS NOT NULL` — filtre « Opérateur », gestes qu'il a décidés
- Index : (operateur_id, created_at DESC) où `nature = 'connexion'` — vingt dernières connexions de son profil
- Index : (action, created_at DESC, id DESC) — filtre « Action »
- Index : (societe_id, created_at DESC, id DESC) où `societe_id IS NOT NULL` — filtre « Société » et fiche d'une société
- Index : (nature, created_at) où `videe_le IS NULL` — fonction des effacements : lignes arrivées à leur terme
- Déclencheur : `journal_editeur_20_suite_de_sa_chaine` : refuse une ligne dont le rang ne suit pas celui de la tête de sa chaîne (`tetes_journal_editeur`), verrouillée par la même transaction

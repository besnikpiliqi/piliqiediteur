# demandes_recuperation

- Niveau : Éditeur
- Partie : editeur/recuperations
- Reprend : nouvelle
- Rôle : une demande de récupération de l'accès du propriétaire ou de transfert forcé, reçue de la page publique ; la fonction de la base qui la range ne lit aucune société et ne rend que son uuid.
- Règles : administration-de-l-editeur.md:48,51,52,92,95,96, comptes-et-equipe.md:108, tables-de-la-base.md:147,173, vitesse-et-tables-de-totaux.md:96, conservation-et-effacements.md:51
- Droits : modifier (statut, decidee_le, motif_refus)
- Formulaire : nature, siren, demandeur_nom, demandeur_email, designe_nom, designe_email
- Conservation : dix ans après la fin de la demande ou de sa procédure, puis vidée par la fonction des effacements, sa nature, sa réponse et ses dates restant

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| nature | liste(recuperation, transfert) | non | — | accès du propriétaire perdu, ou transfert forcé de la propriété |
| siren | texte(9,9) | oui | — | SIREN saisi, inscrit ou non dans PILIQI ; plusieurs demandes peuvent porter le même |
| demandeur_nom | texte(1,255) | oui | — | nom du demandeur, jamais dit à la société |
| demandeur_email | texte(3,255) | oui | — | adresse où lui répondre ; pour une récupération, nouvelle adresse de connexion du propriétaire |
| designe_nom | texte(1,255) | oui | — | pour un transfert : personne que le représentant légal désigne, administrateur actif ou personne à inviter |
| designe_email | texte(3,255) | oui | — | pour un transfert vers un compte nouveau : adresse où part son invitation |
| statut | liste(recue, refusee, recevable) | non | recue | à examiner sous dix jours, refusée avec son motif, ou recevable, que la société existe ou non |
| decidee_le | instant | oui | — | instant de cet examen |
| motif_refus | texte(1,500) | oui | — | motif envoyé au demandeur |
| videe_le | instant | oui | — | instant où la fonction des effacements a vidé la demande |

- Contrôle : `demandes_recuperation_siren_forme` : `siren IS NULL OR siren ~ '^[0-9]{9}$'` — neuf chiffres
- Contrôle : `demandes_recuperation_adresses_en_minuscules` : `(demandeur_email IS NULL OR (demandeur_email = lower(demandeur_email) AND demandeur_email !~ '\s')) AND (designe_email IS NULL OR (designe_email = lower(designe_email) AND designe_email !~ '\s'))` — comme toute adresse
- Contrôle : `demandes_recuperation_examen_entier` : `(statut = 'recue') = (decidee_le IS NULL) AND (videe_le IS NOT NULL OR (statut = 'refusee') = (motif_refus IS NOT NULL))` — un refus a son motif
- Contrôle : `demandes_recuperation_compte_designe` : `videe_le IS NOT NULL OR ((nature = 'transfert') = (designe_nom IS NOT NULL) AND (designe_email IS NULL OR nature = 'transfert'))` — seul un transfert désigne une personne
- Contrôle : `demandes_recuperation_entiere_ou_videe` : `(videe_le IS NULL AND num_nonnulls(siren, demandeur_nom, demandeur_email) = 3) OR (videe_le IS NOT NULL AND decidee_le IS NOT NULL AND num_nonnulls(siren, demandeur_nom, demandeur_email, designe_nom, designe_email, motif_refus) = 0)`
- Index : (created_at, id) où `statut = 'recue'` — « Récupérations » : demandes à examiner sous dix jours, et leur compteur
- Index : (created_at DESC, id DESC) — page « Récupérations et transferts », la dernière d'abord
- Index : (decidee_le) où `decidee_le IS NOT NULL AND videe_le IS NULL` — fonction des effacements : pièces d'une demande sans procédure, trente jours après l'examen, et demande, dix ans après la fin
- Figé : toujours : nature, siren, demandeur_nom, demandeur_email, designe_nom, designe_email — ce que le demandeur a écrit ne change pas
- Figé : quand `statut <> 'recue'` : toute la ligne — un examen est définitif

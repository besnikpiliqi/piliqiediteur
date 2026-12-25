# recuperations_propriete

- Niveau : Société
- Partie : editeur/recuperations
- Reprend : nouvelle
- Rôle : la procédure de l'éditeur, de la demande rapprochée d'une société à l'accès rendu ou à la propriété transférée ; la saisie du code du courrier, sans compte, l'opposition, la confirmation de l'adresse par son lien, l'acceptation de la propriété, l'abandon à son terme et la clôture par une transmission du propriétaire s'écrivent chacun par sa fonction de la base, et la liste de l'éditeur se lit par la sienne.
- Règles : administration-de-l-editeur.md:30,35,48-53,60,94,95, comptes-et-equipe.md:108, tableau-de-bord.md:60, connexion-et-securite.md:39, emails-audit-fichiers.md:114, tables-de-la-base.md:147,173,174, vitesse-et-tables-de-totaux.md:96, conservation-et-effacements.md:51
- Lecture : société où `opposition_jusqu_au IS NOT NULL` — la société n'apprend la procédure que le code du courrier saisi ; elle la lit par sa fonction de la base, pour les seuls comptes qui peuvent s'opposer, sans rien du demandeur
- Droits : ajouter, modifier (statut, opposition_jusqu_au, geste_id, fin_le)
- Formulaire : aucune
- Conservation : dix ans après sa fin, puis vidée par la fonction des effacements avec sa demande, ses courriers et codes (`codes_confirmation`) supprimés, sa nature, son issue et ses dates restant

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| demande_id | → demandes_recuperation | non | — | demande qu'un opérateur a rapprochée de la société |
| nature | liste(recuperation, transfert) | non | — | celle de la demande |
| proprietaire_id | → users | oui | — | propriétaire de la société à ce rapprochement ; la décision refuse une société dont il a changé ; vide une fois la procédure vidée |
| statut | liste(courrier, opposition, decidee, faite, opposee, abandonnee, refusee, close) | non | courrier | code du courrier attendu ; opposition possible, puis décision attendue ; décidée, sa confirmation ou son acceptation attendue ; faite ; arrêtée par une opposition ; abandonnée sans code, sans confirmation ou sans acceptation ; refusée par les deux opérateurs ; close par une transmission du propriétaire |
| opposition_jusqu_au | instant | oui | — | fin des sept jours de 24 heures qui suivent la saisie du code |
| geste_id | → gestes_a_deux | oui | — | geste à deux de la décision |
| fin_le | instant | oui | — | fin de la procédure |
| videe_le | instant | oui | — | instant où la fonction des effacements a vidé la procédure |

- Unique : (demande_id)
- Unique : `recuperations_propriete_une_en_cours` : (societe_id) où `fin_le IS NULL`
- Unique : (societe_id, geste_id)
- Clé : (societe_id, geste_id) → gestes_a_deux (societe_id, id)
- Clé : (demande_id, nature) → demandes_recuperation (id, nature)
- Contrôle : `recuperations_propriete_fin_de_son_statut` : `(statut IN ('courrier', 'opposition', 'decidee')) = (fin_le IS NULL)` — une issue a son instant
- Contrôle : `recuperations_propriete_apres_le_code` : `(statut <> 'courrier' OR opposition_jusqu_au IS NULL) AND (statut NOT IN ('opposition', 'decidee', 'faite', 'opposee', 'refusee') OR opposition_jusqu_au IS NOT NULL)` — rien ne se décide sans le code du courrier
- Contrôle : `recuperations_propriete_opposee_a_temps` : `statut <> 'opposee' OR fin_le <= opposition_jusqu_au` — sept jours pour s'opposer
- Contrôle : `recuperations_propriete_decision_a_deux` : `(statut NOT IN ('decidee', 'faite', 'refusee') OR geste_id IS NOT NULL) AND (statut NOT IN ('courrier', 'opposition', 'opposee') OR geste_id IS NULL)` — une décision a son geste à deux
- Contrôle : `recuperations_propriete_entiere_ou_videe` : `(videe_le IS NULL) = (proprietaire_id IS NOT NULL) AND (videe_le IS NULL OR fin_le IS NOT NULL)`
- Index : (societe_id, created_at DESC, id DESC) — procédures de la fiche d'une société
- Index : (created_at DESC, id DESC) — page « Récupérations et transferts », la dernière d'abord, lue par sa fonction
- Index : (opposition_jusqu_au) où `statut = 'opposition'` — « À traiter » : oppositions qui finissent, décisions à préparer
- Index : (fin_le) où `fin_le IS NOT NULL AND videe_le IS NULL` — fonction des effacements : pièces trente jours et procédure dix ans après la fin
- Figé : toujours : demande_id, nature, proprietaire_id
- Figé : quand `opposition_jusqu_au IS NOT NULL` : opposition_jusqu_au — le délai court une seule fois
- Figé : quand `geste_id IS NOT NULL` : geste_id — une décision est définitive
- Figé : quand `fin_le IS NOT NULL` : toute la ligne — une issue est définitive
- Déclencheur : `recuperations_propriete_20_etapes_dans_l_ordre` : refuse une société dont le SIREN n'est pas celui de la demande ou une demande qui n'est pas recevable, une fin d'opposition qui ne tombe pas 168 heures après la saisie du code, un retour en arrière, et une opposition écrite hors de sa fonction, qui n'admet que le propriétaire et les administrateurs de tous les établissements
- Déclencheur : `recuperations_propriete_20_decision_permise` : au seul passage à « décidée » ou à « refusée », refuse une décision avant la fin de l'opposition, sans opérateur de session, sans un geste à deux approuvé pour cette société, ou quand le propriétaire de la société n'est plus celui du rapprochement

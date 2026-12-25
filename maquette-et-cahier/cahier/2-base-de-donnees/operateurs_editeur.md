# operateurs_editeur

- Niveau : Éditeur
- Partie : editeur/operateurs
- Reprend : nouvelle
- Rôle : le compte d'une personne qui agit pour l'éditeur, à part des comptes des sociétés ; avant tout opérateur de session (connexion, lien d'une invitation, commande du serveur, tâches de la revue et des 90 jours), il se lit et s'écrit par les fonctions de la base faites pour cela.
- Règles : administration-de-l-editeur.md:21-29,34,46, tables-de-la-base.md:31,65,95,143, conservation-et-effacements.md:51
- Droits : ajouter, modifier (nom, email, role, statut, desactive_le, password, mot_de_passe_choisi_le, mot_de_passe_a_changer, double_auth_secret, double_auth_dernier_pas, invitation_hachee, invitation_expire_le, engagement_accepte_le, derniere_connexion_le, revu_le)
- Formulaire : nom, email, role, password
- Conservation : les secrets s'effacent à la désactivation, le nom et l'adresse dix ans après, par la fonction des effacements ; l'identifiant reste

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| identifiant | texte(3,60) | non | — | identifiant de connexion, unique parmi les opérateurs seulement, jamais montré à une société |
| nom | texte(1,255) | oui | — | nom de la personne, vidé dix ans après la désactivation |
| email | texte(3,255) | oui | — | adresse de l'invitation et des alertes ; elle ne sert jamais à se connecter |
| role | liste(operateur, administrateur, approbation) | non | operateur | opérateur, administrateur de l'éditeur, ou compte limité à l'approbation des gestes à deux |
| statut | liste(invite, actif, suspendu, desactive) | non | invite | invité ; actif ; suspendu, faute de revue à temps ; désactivé, pour de bon |
| remplace_id | → operateurs_editeur | oui | — | compte dont le second facteur est perdu et que celui-ci remplace ; il se désactive quand celui-ci est accepté |
| invitation_hachee | texte(64,64) | oui | — | secret : empreinte SHA-256 du lien de l'invitation, comparée en temps constant |
| invitation_expire_le | instant | oui | — | fin de ce lien, 24 heures après son envoi |
| password | texte(1,255) | oui | — | secret : empreinte argon2id du mot de passe ; vide avant l'acceptation et après la désactivation |
| mot_de_passe_choisi_le | instant | oui | — | dernier choix d'un mot de passe, qui se change chaque année |
| mot_de_passe_a_changer | booléen | non | false | mot de passe soupçonné : la personne en choisit un autre à sa connexion suivante |
| double_auth_secret | texte(1,500) | oui | — | secret : secret de l'application d'authentification, chiffré |
| double_auth_dernier_pas | grand | oui | — | dernier pas de 30 secondes accepté : un code ne sert qu'une fois |
| engagement_accepte_le | instant | oui | — | acceptation de l'engagement de confidentialité et de l'avis de journalisation |
| derniere_connexion_le | instant | oui | — | dernière connexion ; 90 jours sans connexion désactivent le compte |
| revu_le | instant | oui | — | dernière revue du compte par un administrateur de l'éditeur, chaque trimestre |
| desactive_le | instant | oui | — | instant de la désactivation |

- Unique : (identifiant)
- Contrôle : `operateurs_editeur_identifiant_forme` : `identifiant = lower(identifiant) AND identifiant !~ '\s'` — en minuscules, sans espaces
- Contrôle : `operateurs_editeur_email_en_minuscules` : `email = lower(email) AND email !~ '\s'` — comme toute adresse
- Contrôle : `operateurs_editeur_nom_ecrit` : `nom ~ '\S'` — jamais des espaces seuls
- Contrôle : `operateurs_editeur_nomme` : `num_nonnulls(nom, email) = 2 OR (statut = 'desactive' AND num_nonnulls(nom, email) = 0)` — seul un compte désactivé se vide
- Contrôle : `operateurs_editeur_ouvert_entier` : `statut NOT IN ('actif', 'suspendu') OR num_nonnulls(password, mot_de_passe_choisi_le, double_auth_secret, engagement_accepte_le) = 4` — un compte ne s'ouvre qu'avec son mot de passe, son second facteur et son engagement
- Contrôle : `operateurs_editeur_invitation_entiere` : `(invitation_hachee IS NULL) = (invitation_expire_le IS NULL) AND (statut = 'invite') = (invitation_hachee IS NOT NULL)` — seul un compte invité a un lien
- Contrôle : `operateurs_editeur_desactive_sans_secret` : `(statut = 'desactive') = (desactive_le IS NOT NULL) AND (statut <> 'desactive' OR num_nonnulls(password, double_auth_secret) = 0)` — un compte désactivé n'a plus aucun secret
- Contrôle : `operateurs_editeur_remplace_un_autre` : `remplace_id IS NULL OR remplace_id <> id` — jamais lui-même
- Index : (nom, id) — page « Opérateurs » et revue des comptes
- Figé : toujours : identifiant, remplace_id — un compte garde son identifiant
- Figé : quand `statut = 'desactive'` : toute la ligne — une personne qui revient reçoit un compte nouveau ; la fonction des effacements vide seule son nom et son adresse
- Déclencheur : `operateurs_editeur_20_dernier_administrateur` : refuse tout changement de rôle ou de statut qui laisserait l'éditeur sans administrateur actif, même d'office
- Déclencheur : `operateurs_editeur_20_statuts_dans_l_ordre` : refuse un retour au statut « invité », et une suspension d'un compte qui n'est pas actif

# Partie 3 · Cabinet, dossiers et lien avec le client

Un cabinet est une société comme les autres. Il tient ses dossiers par SIREN, liés ou non (S71) ; un dossier lié vise une ligne de liens_cabinet, que le client accepte. Décision du 7 décembre 2026 : ni le cabinet ni l'expert-comptable déclaré n'entrent dans les établissements du client ; ils lisent des pièces de son dossier, selon huit cases que le client coche, et ne voient aucun graphique (Q3 B). Les partages du dossier (banque, justificatifs, factures électroniques reçues, paie, juridique) sont un second jeu, à part (S73).

| Table | Niveau | État | Rôle |
| --- | --- | --- | --- |
| [`cabinets`](cabinets.md) | Cabinet (société du cabinet) | existe | Cabinet · BelongsToSociete |
| [`dossiers_cabinet`](dossiers_cabinet.md) | Cabinet (société du cabinet) | nouvelle | Le dossier d'un client dans le cabinet : une entreprise par son SIREN, ou le foyer fiscal d'un dirigeant (M22). |
| [`equipes_dossier`](equipes_dossier.md) | Cabinet (société du cabinet) | à changer | devient l'équipe du dossier : la ligne vise le dossier (lié ou non) et porte le rôle de la personne sur ce dossier, au lieu du lien |
| [`invitations_cabinet`](invitations_cabinet.md) | Cabinet (société du cabinet) | à changer | vise le dossier ; ses établissements choisis dans `invitations_cabinet_etablissements`, plus de type d'activité (C13.4 de l'étude de la partie 13) ; une invitation ouverte au plus par cabinet et par SIREN (S42), déjà en base |
| [`invitations_cabinet_etablissements`](invitations_cabinet_etablissements.md) | Cabinet (société du cabinet) | nouvelle | Les établissements que le cabinet choisit en invitant un SIREN libre, et leurs activités (C13.4) |
| [`liens_cabinet`](liens_cabinet.md) | Lien (société cliente) | à changer | LienCabinet · BelongsToSociete (la société cliente) |
| [`autorisations_cabinet`](autorisations_cabinet.md) | Lien (société cliente) | à changer | la clé autorisation vise referentiel_autorisations_cabinet (huit clés) ; les gardes des paires et des autorisations permises disparaissent, la clé étrangère refuse toute autre valeur |
| [`referentiel_autorisations_cabinet`](referentiel_autorisations_cabinet.md) | Site (globale) | nouvelle | Les huit cases que le client coche pour le cabinet lié ou l'expert-comptable déclaré. |
| [`partages_dossier`](partages_dossier.md) | Lien (société cliente) | nouvelle | Le second jeu du client : ce que son dossier partage avec le cabinet lié, hors des pièces des établissements. |
| [`referentiel_partages_dossier`](referentiel_partages_dossier.md) | Site (globale) | nouvelle | Les cinq partages du dossier. |
| [`etablissements_cabinet`](etablissements_cabinet.md) | Lien (société cliente) | existe | aucun : lue par LienCabinet, société explicite |
| [`comptes_expert_comptable`](comptes_expert_comptable.md) | Lien (société cliente) | à changer | CompteExpertComptable · BelongsToSociete |

## Revue des tables qui ouvraient les établissements au cabinet et à l'expert-comptable

Décision du 7 décembre 2026 : le cabinet lié et l'expert-comptable déclaré n'entrent plus dans les établissements du client ; ils lisent des pièces selon huit cases et ne voient aucun graphique (Q3 B). Chaque table qui leur donnait un accès est revue ici.

| Table (ancien nom) | Ce qu'elle leur ouvrait | Décision | Pourquoi |
| --- | --- | --- | --- |
| `liens_cabinet` | le lien actif ou la déclaration, et tous les établissements ou une sélection | gardée | elle porte le lien et la déclaration ; un lien n'ouvre plus aucun écran d'établissement, seulement la lecture des pièces que cochent les huit cases |
| `etablissements_cabinet` (`magasins_cabinet`) | les établissements ouverts au lien | gardée | elle choisit de quels établissements les pièces entrent sous les huit cases quand le lien ne les ouvre pas tous |
| `autorisations_cabinet` | les cases accordées, prises dans le référentiel des établissements, avec leurs gardes par paires et des autorisations permises | changée | sa clé vise referentiel\_autorisations\_cabinet : huit clés, et la clé étrangère refuse toute autre valeur (la liste des clients, des fournisseurs ou des produits, la saisie d'un achat, un écran d'établissement) |
| `referentiel_autorisations_etablissement` (`referentiel_autorisations_magasin`) | la liste des cases que le client pouvait accorder | changée | elle ne sert plus qu'aux comptes de la société ; le cabinet a son référentiel |
| `referentiel_autorisations_cabinet` | — | nouvelle | les huit cases (S73) |
| `partages_dossier`, `referentiel_partages_dossier` | — | nouvelles | le second jeu du client (banque, justificatifs, factures électroniques reçues, paie, juridique), hors des pièces des établissements (S73) |
| `equipes_dossier` (`clients_confies`) | le client lié confié à un collaborateur | changée | elle devient l'équipe du dossier, lié ou non : un rôle par personne (signataire, chef de mission, collaborateur comptable, assistant, consultation), gestionnaire de paie et juriste en plus, un signataire vérifié et un chef de mission au plus (C13.5 de l'étude de la partie 13) |
| `comptes_expert_comptable` | les comptes de l'expert-comptable attachés à la déclaration | gardée | l'expert-comptable a les droits du cabinet lié (décision de l'éditeur du 12/12/2026) : il lit les pièces sur la page « Ventes et achats » de l'espace de la société, avec le suivi des pièces et les questions, sans graphique (C13.1 de l'étude de la partie 13) |
| `users` | les rôles collaborateur et expert\_comptable | changée | membre\_cabinet remplace collaborateur : un membre du cabinet n'est affecté, sans rôle, qu'aux établissements de son cabinet, sans autorisation de société ; un expert-comptable déclaré n'a ni affectation, ni case d'établissement, ni autorisation de société (users\_role\_coherent\_avec\_les\_droits) |
| `affectations`, `autorisations_affectations`, `autorisations_societe` | — | changées | affectations\_coherentes\_avec\_le\_role refuse toute affectation d'un expert-comptable déclaré, et la clé composée (societe\_id, etablissement\_id) toute affectation d'un membre du cabinet hors des établissements de son cabinet ; autorisations\_affectations ne s'efface plus en cascade |
| `fournisseurs` | la garde magasins\_ouverts\_a\_l\_expert\_comptable, qui laissait l'expert-comptable écrire une fiche | changée | fournisseurs\_jamais\_ecrits\_par\_un\_comptable refuse toute écriture d'un compte d'un cabinet ou d'un expert-comptable déclaré (RG-M18-07) |
| `factures_achat`, `avoirs_fournisseur`, `inventaires_ouverture`, `mouvements_stock`, `pieces_fournisseur` | la même garde, qui laissait l'expert-comptable écrire dans un établissement ouvert | changées | la garde « auteur de l'établissement » la remplace : l'auteur est un compte de la société de l'établissement, jamais un collaborateur d'un cabinet ni un expert-comptable déclaré |
| `telechargements_documents` | la même garde, pour le téléchargement par période | changée | un téléchargement du cabinet ou de l'expert-comptable vise son lien et passe par la case « téléchargement par période » ; il ne reçoit que les pièces des cases cochées |
| `preferences_tableau_de_bord` | les écrans cabinet et expert\_comptable des graphiques | changée | ces écrans disparaissent (Q3 B) |
| `charges`, `pieces_de_charge`, `lignes_de_charge`, `credits_de_tva` | « Charges : voir, ajouter, saisir et valider » | gardées | ce sont des tables de la société, jamais d'un établissement (S131, EF-M18-14) ; charges change pour une autre raison (S94), pieces_de_charge aussi (étude de la partie 20 : plusieurs fichiers, fichier retiré gardé, C20.1) |
| `actions_traitees_de_la_societe` | les jetons des gestes sur les charges, au nom d'un compte du cabinet | gardée | table de la société, liée aux charges |
| `journal_audit` | l'auteur d'une entrée | gardée | l'auteur peut être un compte du cabinet ou de l'expert-comptable : l'export CSV de « Ventes et achats » s'écrit au journal du client |
| `enregistrements_fiscaux` | l'opérateur d'un événement | gardée | chaque lecture d'une pièce par le cabinet ou l'expert-comptable s'inscrit au journal des événements de l'établissement (S12) |
| `suivis_pieces_cabinet`, `questions_pieces` | — | nouvelles | ce que le cabinet écrit lui-même sur une pièce, dans la société cliente (S41) |
| `controles_livre_cabinet` | le contrôle du livre de police par le cabinet | supprimée | le cabinet ne lit plus le livre ; un rachat est une pièce du journal des achats (S130) |

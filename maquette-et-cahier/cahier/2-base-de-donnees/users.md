# users

- Niveau : Société
- Partie : societe/comptes
- Reprend : `database/migrations/0001_01_01_000001_create_users_table.php`
- Rôle : un compte d'une société, avec son identifiant de connexion, son mot de passe, sa double authentification et ses préférences.
- Règles : tables-de-la-base.md:55, tables-de-la-base.md:65, tables-de-la-base.md:66, tables-de-la-base.md:67, tables-de-la-base.md:95, comptes-et-equipe.md:16, comptes-et-equipe.md:21, comptes-et-equipe.md:24, comptes-et-equipe.md:32, comptes-et-equipe.md:72, comptes-et-equipe.md:76, comptes-et-equipe.md:77, comptes-et-equipe.md:86, comptes-et-equipe.md:87, connexion-et-securite.md:15, connexion-et-securite.md:22, connexion-et-securite.md:23, connexion-et-securite.md:24, connexion-et-securite.md:25, connexion-et-securite.md:30, connexion-et-securite.md:33, connexion-et-securite.md:35, connexion-et-securite.md:54, connexion-et-securite.md:55, connexion-et-securite.md:61, connexion-et-securite.md:68, connexion-et-securite.md:69, connexion-et-securite.md:71, connexion-et-securite.md:73, connexion-et-securite.md:80, connexion-et-securite.md:82, connexion-et-securite.md:84, inscription-et-verification.md:45, inscription-et-verification.md:46, inscription-et-verification.md:49, comptabilite.md:49, ecrans.md:51, ecrans.md:77, tableau-de-bord.md:87, emails-audit-fichiers.md:122, donnees-personnelles.md:51, vitesse-et-tables-de-totaux.md:41, vitesse-et-tables-de-totaux.md:96, equipe-du-cabinet.md:79-87, abonnements-formules.md:37, administration-de-l-editeur.md:52
- Droits : ajouter, modifier (role_societe, statut, statut_change_le, statut_change_par_id, statut_decide_par_le_proprietaire, etablissement_du_compte_id, nom, email, email_verified_at, adresse_changee_le, nouvelle_adresse, nouvelle_adresse_jeton_hache, nouvelle_adresse_expire_le, password, mot_de_passe_est_l_identifiant, mot_de_passe_choisi_le, mot_de_passe_a_changer, lien_mot_de_passe_hache, lien_mot_de_passe_expire_le, remember_token, numero_des_sessions, double_auth_secret, double_auth_activee_le, double_auth_dernier_pas, code_du_courrier_saisi_le, conditions_version, conditions_acceptees_le, secret_professionnel_version, secret_professionnel_lu_le, premiere_connexion_le, derniere_connexion_le, acces_redonne_le, acces_redonne_par_id, acces_redonne_mode, signaler_le_prochain_mot_de_passe, cartes_montrees_jusqu_au, theme, graphiques_societe, graphiques_etablissement, dirigeant_non_salarie, retraits_et_retours, role_dossier, gestionnaire_paie, juriste)
- Formulaire : nom, email, nouvelle_adresse, password, theme, role_societe, role_dossier, gestionnaire_paie, juriste, dirigeant_non_salarie
- Conservation : jamais supprimé ; les secrets s'effacent au retrait, l'adresse de contact cinq ans après ; à l'effacement de la société, le compte se vide sous le nom « Compte effacé », son identifiant restant réservé

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| identifiant | texte(8,8) | non | — | identifiant de connexion tiré au hasard, unique dans tout le logiciel, jamais changé ni redonné |
| role_societe | liste(proprietaire, administrateur, membre, membre_cabinet, expert_comptable) | non | membre | rôle dans la société ; un membre est responsable, vendeur ou observateur d'après son affectation |
| statut | liste(actif, suspendu, retire) | non | actif | état du compte |
| statut_change_le | instant | oui | — | instant du dernier changement d'état |
| statut_change_par_id | → users | oui | — | auteur du dernier changement d'état |
| statut_decide_par_le_proprietaire | booléen | non | false | la suspension ou le retrait vient du propriétaire, qui seul la défait |
| retraits_et_retours | liste de grand | non | '{}' | instants de chaque retrait puis de chaque réintégration, dans l'ordre, en secondes depuis 1970, UTC : le compte se paie chaque jour où il existe |
| cree_par_id | → users | oui | — | auteur de la création ; vide pour le propriétaire inscrit par lui-même |
| etablissement_du_compte_id | → etablissements | oui | — | établissement d'un compte de membre, définitif une fois posé |
| lien_id | → liens_cabinet | oui | — | déclaration de l'expert-comptable dont ce compte est une personne |
| role_dossier | liste(chef_de_mission, collaborateur_comptable, assistant, consultation) | oui | — | rôle d'un membre de l'expert-comptable déclaré dans le dossier de la société, gardé au retrait ; vide pour le comptable, qui fait tous les gestes, et pour tout autre compte |
| gestionnaire_paie | booléen | non | false | gestionnaire de paie de ce dossier, en plus ou seul |
| juriste | booléen | non | false | juriste de ce dossier, en plus ou seul |
| nom | texte(1,255) | non | — | nom de la personne |
| email | texte(3,255) | oui | — | adresse de connexion du propriétaire, adresse professionnelle d'un expert-comptable, simple contact pour tout autre compte |
| email_verified_at | instant | oui | — | confirmation de cette adresse par un lien ; sans elle, l'adresse du propriétaire n'est pas une adresse de connexion |
| adresse_changee_le | instant | oui | — | dernière confirmation d'une nouvelle adresse de connexion ; « Mot de passe oublié » n'y envoie rien pendant 72 heures |
| nouvelle_adresse | texte(3,255) | oui | — | adresse qui attend sa confirmation |
| nouvelle_adresse_jeton_hache | texte(64,64) | oui | — | secret : empreinte SHA-256 du lien de confirmation, comparée en temps constant, sans unicité |
| nouvelle_adresse_expire_le | instant | oui | — | fin de ce lien, 24 heures après son envoi |
| password | texte(1,255) | oui | — | secret : empreinte argon2id du mot de passe ; vide tant que l'expert-comptable, ou le compte nouveau d'un transfert forcé, n'a pas choisi le sien, et pour un compte retiré |
| mot_de_passe_est_l_identifiant | booléen | non | false | le mot de passe est encore l'identifiant : il n'ouvre qu'une connexion, depuis un poste reconnu |
| mot_de_passe_choisi_le | instant | oui | — | dernier choix d'un mot de passe par la personne |
| mot_de_passe_a_changer | booléen | non | false | l'éditeur le tient pour compromis : la personne en choisit un autre à sa connexion suivante |
| lien_mot_de_passe_hache | texte(64,64) | oui | — | secret : empreinte SHA-256 du lien qui fait choisir un mot de passe, comparée en temps constant, sans unicité |
| lien_mot_de_passe_expire_le | instant | oui | — | fin de ce lien : 7 jours pour un expert-comptable et pour le compte nouveau d'un transfert forcé, 60 minutes pour « Mot de passe oublié » |
| remember_token | texte(1,100) | oui | — | secret : jeton de « Rester connecté », pour le propriétaire seul |
| numero_des_sessions | entier(0,2147483647) | non | 0 | numéro que porte chaque session du compte ; l'augmenter ferme toutes ses sessions |
| double_auth_secret | texte(1,500) | oui | — | secret : secret TOTP chiffré |
| double_auth_activee_le | instant | oui | — | mise en service de la double authentification |
| double_auth_dernier_pas | grand | oui | — | dernier pas de 30 secondes accepté : un code ne sert qu'une fois |
| code_du_courrier_saisi_le | instant | oui | — | saisie du code du courrier par ce propriétaire, qui l'autorise à signer les attestations |
| conditions_version | texte(1,20) | oui | — | dernière version acceptée des conditions générales ; chaque acceptation est au journal d'audit |
| conditions_acceptees_le | instant | oui | — | instant de cette acceptation |
| secret_professionnel_version | texte(1,20) | oui | — | version lue du rappel du secret professionnel, pour un compte d'un cabinet |
| secret_professionnel_lu_le | instant | oui | — | instant de « J'ai lu » |
| premiere_connexion_le | instant | oui | — | première connexion, annoncée au propriétaire |
| derniere_connexion_le | instant | oui | — | dernière connexion, montrée à la connexion suivante |
| acces_redonne_le | instant | oui | — | accès redonné, montré à la personne à sa connexion suivante, puis vidé |
| acces_redonne_par_id | → users | oui | — | qui l'a redonné ; vide pour la procédure de l'éditeur |
| acces_redonne_mode | liste(presence, absence, lien) | oui | — | en présence de la personne, en son absence, ou par un lien envoyé |
| signaler_le_prochain_mot_de_passe | booléen | non | false | prévenir le propriétaire du prochain mot de passe choisi, après un accès qu'il n'a pas redonné lui-même |
| cartes_montrees_jusqu_au | instant | oui | — | notifications déjà montrées en carte à ce compte |
| theme | liste(comme_l_appareil, clair, sombre) | non | comme_l_appareil | thème des écrans |
| graphiques_societe | json | oui | — | graphiques du tableau de bord de la société : liste, ordre, type et filtres ; vide pour le modèle de départ |
| graphiques_etablissement | json | oui | — | les mêmes réglages dans le panneau des établissements |
| dirigeant_non_salarie | booléen | non | false | dirigeant non salarié : ses notes de frais vont au compte 4682 |

- Unique : (identifiant)
- Unique : `users_un_proprietaire_par_societe` : (societe_id) où `role_societe = 'proprietaire'`
- Unique : `users_adresse_de_connexion` : (email) où `role_societe = 'proprietaire' AND email_verified_at IS NOT NULL`
- Unique : `users_un_chef_de_mission_par_declaration` : (societe_id, lien_id) où `role_dossier = 'chef_de_mission' AND statut <> 'retire'`
- Contrôle : `users_identifiant_forme` : `identifiant ~ '^[1-9][0-9]{7}$'` — huit chiffres
- Contrôle : `users_nom_ecrit` : `nom ~ '\S'` — jamais des espaces seuls
- Contrôle : `users_adresses_en_minuscules` : `(email IS NULL OR (email = lower(email) AND email !~ '\s')) AND (nouvelle_adresse IS NULL OR (nouvelle_adresse = lower(nouvelle_adresse) AND nouvelle_adresse !~ '\s'))` — une adresse s'enregistre en minuscules, sans espaces
- Contrôle : `users_adresse_confirmee_ecrite` : `email_verified_at IS NULL OR email IS NOT NULL` — pas de confirmation sans adresse
- Contrôle : `users_nouvelle_adresse_entiere` : `num_nonnulls(nouvelle_adresse, nouvelle_adresse_jeton_hache, nouvelle_adresse_expire_le) IN (0, 3)` — une adresse en attente a son lien et sa fin
- Contrôle : `users_lien_mot_de_passe_entier` : `(lien_mot_de_passe_hache IS NULL) = (lien_mot_de_passe_expire_le IS NULL)` — un lien a sa fin
- Contrôle : `users_double_auth_entiere` : `double_auth_activee_le IS NULL OR double_auth_secret IS NOT NULL` — pas de mise en service sans secret
- Contrôle : `users_conditions_entieres` : `(conditions_version IS NULL) = (conditions_acceptees_le IS NULL) AND (secret_professionnel_version IS NULL) = (secret_professionnel_lu_le IS NULL)` — une version lue ou acceptée a son instant
- Contrôle : `users_acces_redonne_entier` : `(acces_redonne_le IS NULL) = (acces_redonne_mode IS NULL) AND (acces_redonne_par_id IS NULL OR acces_redonne_le IS NOT NULL)` — un accès redonné a son mode
- Contrôle : `users_etablissement_d_un_membre` : `(role_societe <> 'membre' OR etablissement_du_compte_id IS NOT NULL) AND (role_societe NOT IN ('membre_cabinet', 'expert_comptable') OR etablissement_du_compte_id IS NULL)` — un membre a son établissement
- Contrôle : `users_expert_comptable_declare` : `(role_societe = 'expert_comptable') = (lien_id IS NOT NULL)` — une personne d'un expert-comptable a sa déclaration
- Contrôle : `users_role_du_dossier` : `role_societe = 'expert_comptable' OR (role_dossier IS NULL AND NOT gestionnaire_paie AND NOT juriste)` — seule une personne de l'expert-comptable déclaré a un rôle du dossier
- Contrôle : `users_expert_comptable_a_une_adresse` : `role_societe <> 'expert_comptable' OR statut = 'retire' OR email IS NOT NULL` — son adresse professionnelle est obligatoire
- Contrôle : `users_identifiant_pour_mot_de_passe` : `NOT mot_de_passe_est_l_identifiant OR (role_societe IN ('administrateur', 'membre') AND password IS NOT NULL)` — jamais pour le propriétaire, un expert-comptable ou un membre d'un cabinet
- Contrôle : `users_proprietaire_actif` : `role_societe <> 'proprietaire' OR statut = 'actif'` — le propriétaire ne se suspend ni ne se retire
- Contrôle : `users_secrets_effaces_au_retrait` : `statut <> 'retire' OR num_nonnulls(password, remember_token, double_auth_secret, lien_mot_de_passe_hache, nouvelle_adresse_jeton_hache) = 0` — un compte retiré n'a plus aucun secret
- Contrôle : `users_retraits_dans_l_ordre` : `(statut = 'retire') = (cardinality(retraits_et_retours) % 2 = 1) AND array_position(retraits_et_retours, NULL) IS NULL` — un retrait, puis une réintégration, l'un après l'autre
- Contrôle : `users_graphiques_objets` : `(graphiques_societe IS NULL OR jsonb_typeof(graphiques_societe) = 'object') AND (graphiques_etablissement IS NULL OR jsonb_typeof(graphiques_etablissement) = 'object')` — un réglage est un objet
- Index : (societe_id, statut, nom, id) — page « Comptes » et collaborateurs d'un cabinet, filtre « Statut », triés par nom
- Index : (uuid) — compte désigné par un lien envoyé par e-mail, lu par sa fonction avant tout contexte
- Index : (statut) — nombre de comptes par état, statistiques de l'éditeur
- Index : (societe_id, statut_change_le) où `statut = 'retire' AND email IS NOT NULL` — tâche qui efface l'adresse de contact cinq ans après le retrait
- Figé : toujours : identifiant, cree_par_id, lien_id — un compte garde son identifiant et sa déclaration
- Figé : quand `etablissement_du_compte_id IS NOT NULL` : etablissement_du_compte_id — un compte de membre ne quitte jamais son établissement
- Déclencheur : `users_20_roles_permis` : refuse un membre_cabinet hors d'une société de type cabinet, un administrateur, un membre ou un expert_comptable dans un cabinet, tout passage vers ou depuis expert_comptable, et tout passage de rôle hors de ceux que permettent les règles
- Déclencheur : `users_20_role_coherent_avec_les_droits` : refuse un rôle que contredisent les affectations ou les autorisations du compte : un propriétaire ou un expert-comptable qui en a, un administrateur avec une affectation de membre, un membre avec une affectation sans rôle ou une autorisation de société
- Déclencheur : `users_20_expert_comptable_de_sa_declaration` : refuse un compte d'expert-comptable non retiré dont la déclaration a pris fin
- Déclencheur : `users_20_membre_de_la_declaration` : refuse un membre de l'expert-comptable déclaré sans aucun rôle, un rôle donné au comptable, et, sous le verrou de la déclaration, un compte créé ou réintégré au-delà de `liens_cabinet.membres_ouverts`, le comptable non compté
- Déclencheur : `users_20_retraits_gardes` : refuse d'écrire dans `retraits_et_retours` autre chose que l'instant du retrait ou de la réintégration en cours, à la suite des autres
- Déclencheur : `users_20_adresse_du_proprietaire` : refuse, dans une inscription non close, un propriétaire qui a une adresse sans sa confirmation
- Déclencheur : `users_20_sessions_fermees` : refuse toute baisse de numero_des_sessions, et une suspension, un retrait, un accès redonné ou un mot de passe tenu pour compromis qui ne l'augmente pas
- Déclencheur : `users_90_administrateur_avec_une_portee` : différé à la fin de la transaction, refuse un administrateur sans aucune affectation, ni à tous les établissements ni à une sélection

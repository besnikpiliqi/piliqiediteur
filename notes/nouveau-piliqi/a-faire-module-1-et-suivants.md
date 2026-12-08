# À faire après la fin de l'agent des corrections TVA (il modifie societe-et-etablissements.md)
- societe-et-etablissements.md ligne 40 : « choisir un établissement préremplit son NIC, son nom et son adresse » → l'adresse est reprise du répertoire Sirene, en lecture seule (création et fiche), sauf diffusion partielle (ligne 35) où elle se tape. Le nom reste saisi.
- Corrections de la maquette relevées par l'agent des images (thead sombre, classes bell/fi-desc/aut-diff, SIRET Luhn de fictif/m01.js, équipe en cartes sur téléphone, bulles « i ») → à donner au sous-lot 1d.
- societe-et-etablissements.md, « Activités de l'établissement » : remplacer la puce des deux familles par : « - Les autorisations d'établissement se rangent en deux familles, « articles » et « commune », portées par le référentiel en base, et les services ont les leurs ; la famille « articles » n'existe que dans un établissement qui a coché « Revente d'articles », et « Livre de police : inscrire un rachat » que dans un établissement qui a coché « Objets d'occasion » ; décocher l'une de ces cases retire, dans le même geste, les autorisations qui n'y ont plus d'objet, ce que la base garantit. » (proposition de 1a)
- Relecture du module 1 : vérifier le format du numéro d'enregistrement d'un meublé de tourisme (13 caractères ; le code de commune de la Corse a 2A/2B : le contrôle `^[0-9]{13}$` le refuserait) et pour quels territoires il vaut.
- Données fictives : le SIREN 753 118 902 de SAS Maison Ferrand ne passe pas la clé de Luhn (ni ses SIRET …00012/20/38 dans maquette/demo/app-real3.js) : à remplacer au module 1d par un SIREN valide (et ses SIRET), images à refaire avec lui.
- Coque de la maquette : logo « P » et « MA » blanc sur vert 3,77:1 ; entrée active du menu de la société 3,42:1 en clair ; chiffre de la cloche 2,77:1 en sombre → corrections de 1d.
- Module 7 (devis, hors de France) : maquette/demo/app-vente.js l. 18 (`livraison_dom`) cite l'article 294 du CGI et ne traite que la métropole vers un DOM : suivre la correction « livraison vers un autre territoire français » (L. 112-5, L. 213-12 2°, L. 213-14) du second contrôle.
- Tables nouvelles des corrections de la TVA (compte rendu de la correction du 08/12, partie 5, et du second contrôle) : à écrire dans cahier/2 par les modules qui les mettent en service (M5, M6, M7, M8, M10) ; cahier/6 : lignes listées dans ce compte rendu.
- Revue du module 1 (points de 1b) : clés simples vers users (actions_traitees*.user_id, periodes_activite.ouverte_par/fermee_par, journal_audit.auteur_id) acceptent un compte d'une autre société (voulu pour les auteurs d'un cabinet, contrôle de nuit « Compte cité ») ; `autorisations_d_articles_seulement_avec_des_articles` ne couvre pas un changement de affectations.etablissement_id ; NOT NULL vérifié après les déclencheurs (ordre de PostgreSQL) au lieu d'avant (plan) ; 7 déclencheurs « figée » sans colonne, 45 non codés, 8 clés en cascade dans des modules suivants ; run-all.sh doit lancer `node --test 'tests/base/*.test.js'`.
- Après 1d (compte rendu de l'agent, 08/12) :
  - badges en mode clair sous 4,5:1 (primary 3,58, warning 3,07, success 3,15, danger 4,41) : à corriger (lisibilité clair et sombre) ;
  - SIREN encore non fictifs ou invalides : second cabinet de CABINETS_VERIFIES (794512036, invalide), invitations de app-cabr.js, inscription de app-fin4.js, SIREN calculés dans app-etab.js l. 71 : tous en numéros fictifs « 00… » valides (modules 2 et 13) ;
  - cahier/1 §33 et cahier/5 citent l'ancien SIREN 123 456 789 ; LISEZMOI et images du module 1 citent 753 118 902 : nouveaux numéros (Maison Ferrand 007 788 995) ;
  - comptes du plan à mettre au réel : 563 fonctions de registre (603 définitions) contre 597 ; règle des lectures permises : 53 feuilles contre 61 ;
  - horloge : l'ancrage au jour du visiteur pour la version publique est reporté (plan 1.12) ;
  - classement `ecrit` statique : un `ecrit` qui n'ouvre qu'une fenêtre (A.chadd) se corrige au rebranchement ;
  - C6 (règle sans message), C8 (clés de S migrées) et C11 (cahier/6) sont en attente.

## Après l'accord de l'éditeur sur le style (08/12/2026)
- Les images du temps 1 du module 1 sont acceptées (règle `ecrans.md`, commit d7895bb7). Le temps 2 est en cours de dessin, avec les écrans du temps 1 refaits au SIREN fictif 007 788 995.
- Au rebranchement des écrans du module 1, corriger dans la coque de la maquette (relevé du LISEZMOI des images) :
  - le contraste du « P » du logo et de l'initiale de la société (3,77:1) ;
  - le contraste de l'entrée active du menu de la société en clair (3,42:1) ;
  - le contraste du chiffre de la cloche en sombre (2,77:1) ;
  - l'en-tête des tableaux et la pastille grise restés blancs en mode sombre ;
  - les classes sans définition (`bell`, `fi-desc`, `aut-diff`) ;
  - « Équipe de l'établissement » en cartes sur téléphone.
- Page des images à republier au même lien après le temps 2 : https://claude.ai/artifact/MrtdZxd5VufoxgSTAMd2iA (copie publiable dans `scratchpad/ecrans-module-1/`, sans `loading="lazy"` ni lien autour des images).
- Fait (non commité, part avec le prochain commit de la maquette) : SIREN de la recette SAS Atelier Morel, 123 456 789 (clé de Luhn fausse), remplacé par le SIREN fictif 001 234 566 dans `cahier/1` § 33 et R18, et dans `cahier/5` (recette, FEC `001234566FEC20261231.txt`).
- Décision de l'éditeur (08/12/2026, `ecrans.md`) : les 229 écrans de la maquette de travail (la maquette unique, `ECRANS.md`) gardent leur style, hors « Établissements » et « Équipe de l'établissement », redessinés au module 1 et acceptés ; tout écran nouveau se dessine dans le style moderne accepté. Aucun écran n'a été ajouté à la maquette depuis le 07/12/2026 (git) : rien d'autre à redessiner. L'ancien lien de la maquette unique (9a4vitQER6WXboWcqbcGD3) ne s'ouvre plus.

## Temps 2 des images du module 1 (08/12/2026) : décisions du coordinateur sur les questions de l'agent des images
- Page republiée (72 images) : https://claude.ai/artifact/MrtdZxd5VufoxgSTAMd2iA. Quatre écrans existants redessinés (fiche d'un établissement, rôle et autorisations ×3) y sont marqués « à vous de choisir » : l'éditeur garde l'écran actuel ou prend le dessin.
- C1 (décocher « Je vends moi-même ici », caisse ouverte) et C3 (`etablissements_activite_gardee_par_ses_documents`) : les textes proposés par l'agent entrent au catalogue `messages-fr.json` au rebranchement.
- Décocher « Revente d'articles » ou « Objets d'occasion » avec des autorisations qui en dépendent : pas de contradiction (`cahier/2` l. 494 : le geste retire d'abord ces autorisations, dans la même transaction ; le déclencheur garde la cohérence). À dessiner : la confirmation qui nomme les autorisations retirées et leurs comptes (D. Roux à Lyon).
- C5 : au rebranchement, L. Ferrand reçoit dans `fictif/m01.js` la case de société qui le mène jusqu'au refus « Accès à tous les établissements de la société ».
- Répertoire Sirene simulé : y ajouter Cave Ferrand …00038 et Cayenne …00053.
- Chiffre d'une carte d'établissement : il compte les membres de l'équipe (sans le propriétaire ni les administrateurs) ; son libellé le dit (« N membres de l'équipe »).
- « Votre vente » en lecture sur la fiche, avec le lien vers l'équipe : accepté.

## Après le troisième contrôle du module 1 (08/12/2026)

- Au rebranchement du sélecteur « Qui regarde », il lit `Demonstration.comptes()`, avec un test qu'il n'affiche jamais un identifiant ni l'état d'un mot de passe (N4 ne se vérifie qu'alors).
- `cahier/5`, fin du module 1, implications pour PILIQI : le rejeu suit un chemin où le serveur vérifie que rien n'a été écrit ; la réponse d'un rejeu se limite aux champs que le geste déclare, chaque référence relue dans la portée ; chaque contrôle de l'auteur passe avant l'action ; l'état du mot de passe d'un membre ne sort qu'au propriétaire et au responsable pour un vendeur ou un observateur de son établissement.
- Temps 3 des images (08/12/2026) : confirmation du retrait de « Revente d'articles » (Lyon : D. Roux 1 autorisation, A. Vidal 4) et d'« Objets d'occasion » (Vincennes : T. Girard et L. Fontaine, administrateur de tous les établissements, « Livre de police : inscrire un rachat »), publiées au même lien (80 images). Décisions du coordinateur : bouton de confirmation vert, comme les écrans acceptés (pas de bouton rouge nouveau) ; une fiche sans aucune activité cochée est permise ; les textes proposés de la fenêtre entrent au catalogue `messages-fr.json` au rebranchement ; la grille `AUT` gagne `livre_police.inscrire` au rebranchement.
- Corrections du troisième contrôle (53bc2739) : à chaque module, garder les conventions que C9 lit (le compte de l'auteur nommé `auteur`, `moi` ou `outils.moi`, jamais un alias ; tout contrôle de l'auteur dans la cible) ; préférer `{ reference }` à `'valeur'` dès qu'un champ de la forme d'une réponse désigne une ligne, et relire chaque forme déclarée à la revue du module ; le module de la transmission de la propriété ajoute à `REJEUX_DE_CHAQUE_GESTE_A_JETON` le scénario du droit `proprietaire` et retire son exclusion (`DROITS_QUI_NE_SE_PERDENT_PAS`).
- Contrôle du correctif 53bc2739 (rapport `nouveau-piliqi/revue-module-1-controle-du-correctif.md`, § 9), à reprendre au module où chacun compte :
  - R1 et C9 contournables par un filtre qui observe puis rend faux, par `ou`, ou par une portée lue hors des tables de droits : tout geste à jeton dont l'action lit les droits ou la portée (ventes et caisse, transmission de la propriété) ; envisager que R1 couvre aussi la portée de l'auteur ;
  - R1 refuse une ligne de l'auteur lue parmi d'autres (liste des vendeurs, notifications de l'équipe) : ces lectures passent par la cible ;
  - C7 ne voit pas le texte exécuté par le DOM (élément `script` créé, attribut de gestionnaire, `innerHTML` avec `onerror`, adresse `javascript:`) : au rebranchement des écrans du module 1, avec F4 ;
  - la session d'un geste annulé relue après un rechargement quand le stockage refuse tout : au module de la connexion, ou si la session quitte `sessionStorage`.
- Sauvegarde horaire : pousser aussi le worktree de `cahier/6` (`scratchpad/cahier6/copie`, travail non commité compris) sur `claude/sauvegarde-cahier6-module-1` (« [skip ci] ») tant qu'il existe ; supprimer cette branche après la fusion.
- `cahier/5`, fin du module 1 : la réponse d'un rejeu lit les colonnes de la ligne du résultat sur le modèle relu dans la portée (`{ colonne }`), et la confirmation se construit sur la réponse mise en forme.
- Forme `{ colonne }` (commit du nom d'un compte créé) : une confirmation peut encore garder par fermeture la transaction que la cible a reçue et la lire au rejeu (aucun geste du module 1 ne le fait) : à relire à la revue de chaque module, avec chaque forme déclarée (un texte d'une autre ligne dans un `'valeur'` ne se reconnaît pas à l'exécution).

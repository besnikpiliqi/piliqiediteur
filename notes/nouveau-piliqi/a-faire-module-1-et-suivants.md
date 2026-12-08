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

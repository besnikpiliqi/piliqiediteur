# Base de données · relations et isolation

8 décembre 2026

Ce dossier tient toutes les tables du nouveau PILIQI : celles du code d'aujourd'hui, sous leur nouveau nom, et celles que la maquette et le cahier des charges ajoutent, chacune avec ses colonnes, ses clés, ses contraintes, ses gardes et son isolation. Il applique les décisions de l'éditeur du 7 décembre 2026 : établissement au lieu de magasin partout ; disparition de l'ancien site de démonstration ; le cabinet et l'expert-comptable déclaré hors des établissements du client, qui lisent des pièces de son dossier selon huit cases et ne voient aucun graphique. Celles du 8 décembre 2026 (deux types de société, activités cochées par chaque établissement, « Je vends moi-même ici », territoires, équipe du cabinet, établissement du cabinet) s'y écrivent table par table, au module de la maquette qui met chacune en service.

Le dossier a un fichier de description par table, nommé comme la table (`etablissements.md`), comme une migration de Laravel : son en-tête dit sa partie, son niveau, son nom et sa migration dans le code existant, son état et ce qui change ; vient ensuite sa description, avec ses colonnes, ses clés, ses contraintes, ses déclencheurs et son isolation, et finit par sa section « ## Contrôle de la nuit », les requêtes SQL de `app:verifier-isolation` propres à cette table. Un fichier de partie (`partie-NN-….md`) tient le texte d'une partie qui ne décrit pas une seule table ; `0-tables-supprimees.md` tient les tables supprimées, `0-controle-verifier-isolation.md` les contrôles de la nuit qui ne sont propres à aucune table, et `0-reglages-et-fonctions-de-la-base.md` le fuseau par défaut de la base et la fonction `sans_casse_ni_accents` des recherches.

Ce qui prime (S125) : le protocole de rigueur de `CLAUDE.md` prime sur ce dossier et sur la maquette (une seule migration de création par table, pas de semis, fournisseurs de la société, montants en centimes entiers) ; ce dossier et la maquette priment sur une règle de `.claude/rules/` qu'ils contredisent, et cette règle se réécrit avec le changement ; une contradiction entre la maquette et ce dossier, ou un point qu'aucun des deux ne tranche, se soumet à l'éditeur.

Compte vérifié : les migrations de `database/migrations` créent 93 tables (86 des 88 fichiers de migration en créent ; les deux autres, qui règlent le fuseau de la base et créent la fonction des recherches, sont décrits dans `0-reglages-et-fonctions-de-la-base.md`) ; chacune figure une fois dans l'index, sous son nouveau nom : 44 existent, 46 sont à changer, 3 sont supprimées. La table `migrations`, créée par Laravel, s'y ajoute en portée technique, hors de l'index. Les bases du registre et de la démonstration, supprimées, comptent 13 tables de plus. La maquette et le cahier ajoutent 148 tables nouvelles, dont les 31 des étapes 7 à 13 de la feuille de route (modules 19 à 25 de la maquette, 9 décembre 2026), les 10 de la comptabilité de la société (étape 5, module 11 de la maquette, partie 11, décision de l'éditeur du 9 décembre 2026), `ca3_societe`, les CA3 notées et les CA3 du cabinet lié copiées à l'accusé (partie 10, troisième contrôle du plan comptable), et `suspensions_societe`, les suspensions de la société et leur levée (partie 1, décision du 9 décembre 2026 sur la société suspendue) ; une table du cahier du 6 décembre 2026, `controles_livre_cabinet`, est supprimée avant d'avoir existé. En tout : 255 lignes dans l'index, dont 44 existent, 46 à changer, 148 nouvelles et 17 supprimées.

Base de la maquette (contrôle C1) : ce dossier est la seule déclaration des tables de la maquette. `maquette/outils/generer_schema.py` lit chaque table des parties 1 à 17 et écrit `maquette/demo/base/schema.js` ; la construction de la maquette s'arrête dès que ce schéma n'est plus, octet pour octet, celui que donne ce dossier. Le script lit 255 tables, 239 hors de la partie 18 (celles de « Tables connues ») et en génère 232 : il écarte les six tables techniques de la partie 17 autres que `password_reset_tokens`, et `controles_livre_cabinet`, supprimée avant d'avoir existé, sans colonnes. Il s'arrête sur toute ligne d'une table qu'il ne sait pas lire, avec son fichier et son numéro de ligne.

Notation : « (etablissement\_id, facture\_id) → factures (etablissement\_id, id) » est une clé étrangère composée vers l'unicité (etablissement\_id, id) de la table factures. « a → t (id) » est une clé simple. Toute clé d'une table d'un établissement, d'une société, d'un lien ou du cabinet vers une table d'une société porte la société de la ligne : (societe\_id, …), ou le pont du cabinet (cabinet\_id, client\_societe\_id), vers une unicité (societe\_id, id) ; seules en sont exemptées la clé etablissement\_id → etablissements (id) d'une table d'un établissement sans societe\_id, et la clé simple vers users déclarée « ; clé simple : raison ; gardée par \`déclencheur\` », dont le déclencheur nommé de la table refuse tout compte d'une autre société hors de la raison. Le générateur du schéma de la maquette refuse toute autre clé.

## Les niveaux

Chaque table a un niveau, et un seul. Dans le code, le niveau devient une des six portées que vérifie `ReglesDIsolation` : établissement, société, dérivée, globale, technique, racine. Les niveaux « lien » et « cabinet » sont des tables de portée société : leur `societe_id` est celui du client pour un lien, celui du cabinet pour une table du cabinet.

| Niveau | Portée dans le code | Colonne de la portée | Modèle |
| --- | --- | --- | --- |
| Racine | racine | — | Societe, sans scope |
| Société | société | societe_id, jamais nul | BelongsToSociete + SocieteScope |
| Établissement | établissement | etablissement_id, jamais nul | BelongsToEtablissement + EtablissementScope |
| Lien (société cliente) | société | societe_id du client, lien_id, et cabinet_id quand le cabinet y écrit | BelongsToSociete + SocieteScope |
| Lien et établissement (société cliente) | société | societe_id du client, cabinet_id, lien_id, etablissement_id | BelongsToSociete + SocieteScope, lecture filtrée en plus par les établissements ouverts au lien |
| Cabinet (société du cabinet) | société | societe_id du cabinet | BelongsToSociete + SocieteScope |
| Dérivée | dérivée | aucune : suit sa ligne parente | aucun trait : lue par sa ligne parente |
| Site (globale) | globale | aucune | aucun scope : référentiel commun |
| Technique | technique | aucune | aucun : table du cadre Laravel |

Chaque flèche du schéma est une clé étrangère portée par la table d'où elle part. Aucune ne va du cabinet vers une table d'un établissement : le cabinet vise une pièce par suivis\_pieces\_cabinet, table de lien de la société cliente.

## Règles d'isolation

Chaque table suit ces huit règles ; une table qui en manque une n'entre pas dans la base.

1. RG-BD-01 · Un seul niveau. Une table est du site (référentiel, sans société), technique, d'une société, d'un établissement, d'un lien entre un cabinet et son client, ou du cabinet. Jamais de deux niveaux à la fois. La portée dérivée ne reste que pour les tables existantes qui la portent déjà (autorisations\_affectations, evenements\_transmission\_pdp, notifications) ; toute nouvelle table d'un établissement porte son propre `etablissement_id`, même une table de lignes.
2. RG-BD-02 · Table d'une société. Elle porte `societe_id` non nul vers societes et une unicité (societe\_id, id), qu'une table existante ne porte aujourd'hui que si une autre table la vise, et qu'une table de jonction sans `id`, gardée par sa clé primaire, ne porte pas. Toute référence vers une autre table de la même société est une clé composée (societe\_id, x\_id), dont un fournisseur : (societe\_id, fournisseur\_id) → fournisseurs (societe\_id, id), même depuis une table d'un établissement. Modèle : BelongsToSociete, filtré par SocieteScope. Une table du cabinet est une table de société dont la société est le cabinet.
3. RG-BD-03 · Table d'un établissement. Elle porte `etablissement_id` non nul vers etablissements et une unicité (etablissement\_id, id), qu'une table existante ne porte aujourd'hui que si une autre table la vise, et qu'une table de jonction sans `id`, gardée par sa clé primaire, ne porte pas. Toute référence vers une autre table d'un établissement est une clé composée (etablissement\_id, x\_id) : une facture ne peut pas viser le client d'un autre établissement, même de la même société. Une ligne qui vise aussi une fiche de la société porte `societe_id` et la clé (societe\_id, etablissement\_id) → etablissements (societe\_id, id). Modèle : BelongsToEtablissement, filtré par EtablissementScope.
4. RG-BD-04 · Table d'un lien. Elle est de la société cliente (S41) : `societe_id` du client et `lien_id`, avec (societe\_id, lien\_id) → liens\_cabinet (societe\_id, id). Quand le cabinet y écrit, elle porte aussi `cabinet_id`, avec (cabinet\_id, lien\_id) → liens\_cabinet (cabinet\_id, id), et vise les comptes du cabinet par (cabinet\_id, user\_id) → users (societe\_id, id). Une ligne d'un établissement s'y vise par (societe\_id, etablissement\_id) → etablissements (societe\_id, id), puis (etablissement\_id, x\_id) → sa table ; toute lecture est filtrée en plus par les établissements ouverts au lien.
5. RG-BD-05 · Le cabinet hors des établissements. Aucune table du cabinet ne tient de clé vers une table d'un établissement. Une table du cabinet qui vise une ligne de la société cliente le fait par un pont : `client_societe_id` et `lien_id`, avec (client\_societe\_id, lien\_id) → liens\_cabinet (societe\_id, id) et (societe\_id, lien\_id) → liens\_cabinet (cabinet\_id, id), puis (client\_societe\_id, x\_id) → sa table. Le cabinet lié et l'expert-comptable déclaré lisent une pièce d'un établissement seulement si le lien est actif ou la déclaration en cours, la case accordée et l'établissement ouvert (tous\_les\_etablissements, ou une ligne de etablissements\_cabinet) ; la requête et la politique le vérifient toutes les deux. Ils n'écrivent dans aucune table d'un établissement : les gardes « auteur de l'établissement » le refusent en base.
6. RG-BD-06 · Unicités. Règles `unique`/`exists` : limitées à l'établissement ou à la société, sauf les unicités voulues dans tout le logiciel (SIREN, SIRET réservé, identifiant de connexion, adresse e-mail de connexion d'un propriétaire). En base, ce sont societes\_siren\_unique, sirets\_etablissements\_siret\_reserve, identifiants\_identifiant\_unique et users\_adresse\_de\_connexion ; aucun écran ni aucun message ne les révèle à un tiers, hors les quatre exceptions du protocole de rigueur (point 2, détaillées dans `isolation-et-lectures.md`, « Unicités voulues dans tout le logiciel »). Aucune règle d'unicité ne porte, hors de la société qui le déclare, sur le SIREN qu'une société déclare pour son expert-comptable, ni sur le SIREN d'un dossier de cabinet, unique dans le cabinet seulement (S71). Les uuid tirés au hasard et les jetons hachés sont uniques dans toute la base parce qu'ils servent de clé d'accès : ce ne sont pas des unicités métier et ils ne révèlent rien.
7. RG-BD-07 · Rien ne disparaît. Toutes les clés sont en restrictOnDelete ; une société, un établissement et une pièce émise ne se suppriment jamais, une fiche s'archive. Une erreur se corrige par un avoir, une contre-passation, une extourne ou une mention datée. Seuls s'effacent les éléments de la liste fermée des effacements (traces et codes après leur conservation, fichiers d'un brouillon). Une action qui supprime un brouillon supprime ses lignes, puis le brouillon, dans la même transaction. Aucune clé n'est en cascade : chaque module de la maquette retire « ; en cascade » des tables qu'il met en service (écart 4, tranché).
8. RG-BD-08 · Contrôle. Chaque table entre dans `ReglesDIsolation` et dans `php artisan app:verifier-isolation` (contrôles Laravel et SQL), qui tourne chaque nuit, en production comme en développement, doit trouver zéro problème et prévient l'éditeur au moindre problème. Chaque lot qui crée ou change une table la tient à jour (section « Contrôle »).

## Conventions de ce dossier

- Une table est définie par une seule migration de création, qui contient directement son schéma final ; une table se change en modifiant sa migration de création, puis `php artisan migrate:fresh`. Aucune migration de reprise, aucun semis.
- Montants : `bigint` en centimes entiers ; aucun total ne s'obtient par une somme que la base ferait sur une colonne décimale. Coût moyen et coût unitaire du stock : `bigint` en dix-millièmes d'euro (S149). Taux de TVA, remises et escomptes : `smallint` en centièmes de point (2000 = 20 %), comme lignes\_de\_charge.taux. Les colonnes qui changeaient de type le disent dans leur rôle (« était decimal »).
- Instants : `timestamptz`, enregistrés et comparés en UTC ; un jour du calendrier d'un établissement est une `date`. Les colonnes `timestamp` du code deviennent `timestamptz`.
- États : existe (la table garde son schéma, au renommage près), à changer (ce qui change est dit), nouvelle (sa source dans le cahier, la maquette ou une décision est citée), supprimée (pourquoi). Le renommage « magasin » en « établissement » (tables, colonnes, déclencheurs, contraintes, index, modèles, scopes) et le passage à `timestamptz` valent pour toutes les tables et ne font pas, seuls, une table « à changer ».
- Les trois études (types d'activité et propriétaire qui vend ; équipe et rôles du cabinet ; points de loi S10 à S26) sont closes, leurs décisions écrites dans `.claude/rules/` et `cahier/4`. Une table encore marquée « à revoir après l'étude … » attend le module de la maquette qui la met en service : il l'écrit à jour de ces décisions et retire la marque.
- Sous ses quatre listes, une table écrit une phrase par déclencheur nommé (« - Ce que font ses déclencheurs : », puis « `nom` : ce qu'il refuse ») et, pour un référentiel, ses lignes (« - Lignes : », puis un tableau dont l'en-tête nomme toutes ses colonnes, dans leur ordre). Un déclencheur d'une famille (ajout seul, sans suppression, colonne figée, effacement après expiration ou après conservation, gardes des documents émis, de la vente et du régime de TVA) n'a de phrase que quand une option change sa règle.
- Colonne « Défaut » : « — » quand il n'y en a pas ; `true` ou `false` pour un booléen, un nombre pour un entier, un texte JSON pour une colonne json ; une chaîne entre apostrophes est cette chaîne, '' la chaîne vide, et tout autre texte est la chaîne telle qu'écrite.
- Colonne « Nul » : non (NOT NULL) ou oui. Une colonne `xxx_nom` à côté d'un compte `xxx` garde le nom du compte, figé au moment de l'acte.
- Colonne secrète : son rôle commence par « secret » (mot de passe, jeton, empreinte d'une demande). Elle ne sort jamais de la base, ni vers un écran, ni vers une adresse, un geste, un fichier ou un message : PILIQI la met dans `$hidden` ; `generer_schema.py` la marque `secret: true` dans `schema.js`, et les lectures des écrans de la maquette la retirent. Chaque module marque celles des tables qu'il met en service.
- Désignation d'une ligne (`isolation-et-lectures.md`) : aucun identifiant interne ne sort de la base, car un `id` qui se suit laisserait compter ce que créent les autres établissements et sociétés. Une ligne qu'un écran, une adresse, un geste, un fichier ou un message désigne a une colonne `uuid`, unique, tirée au hasard (`Str::uuid()` dans PILIQI ; dans la maquette, tirée d'une graine secrète du jeu de données, jamais calculée depuis l'`id`) ; une table dont la clé primaire `id` est un uuid (notifications) se désigne par lui. PILIQI route par l'uuid (`getRouteKeyName`), chaque geste reçoit et rend des uuid, et `id` comme chaque colonne `*_id` sont dans `$hidden`. Une lecture d'écran rend chaque référence vers une autre ligne (clé étrangère, référence polymorphe, ou colonne d'un compte comme `cree_par`) sous le nom de la colonne sans `_id`, avec l'uuid de la ligne visée quand le lecteur la voit et vide sinon, l'omet quand la table visée n'a pas d'uuid, et omet toute autre colonne `*_id` (`cle_id` du journal d'audit). Une valeur json (`anciennes_valeurs`, `avant_la_nomination`, `data`) ne cite une ligne que par son uuid, sous une clé que son rôle déclare (« Références json », ci-dessous), et une lecture d'écran la projette comme une colonne.
- Références json : une colonne json qui cite des lignes le déclare au début de son rôle, « références json : `chemin` → `table`, `chemin[]` → `table` ; … » (un chemin de clés séparées par des points ; `[]` pour une liste d'uuid ; la table visée a un uuid). `generer_schema.py` les écrit dans `schema.js` (`references`). Une lecture d'écran les projette comme une référence d'une colonne : l'uuid quand le lecteur voit la ligne visée, vide sinon ; une liste ne garde que les uuid que le lecteur voit, sans dire combien manquent ; une autre valeur à la place d'une liste (« tous ») reste. Aucune autre clé d'une valeur json ne porte un uuid : un test de la maquette parcourt toutes les valeurs json écrites par les gestes et le jeu de données. PILIQI fait de même dans la ressource de l'écran (`JsonResource`), jamais par `$casts` seul.
- Vue de la société : une colonne d'un établissement qui dit quelque chose des autres établissements de la société (`est_etablissement_principal`) commence son rôle par « vue de la société ». `generer_schema.py` la marque `vue_de_la_societe: true` ; une lecture d'écran, et toute lecture permise qui la rend (LP-01), ne la donnent qu'au propriétaire et à l'administrateur de tous les établissements, vide pour tout autre compte, qui ne voit pas si d'autres établissements existent (`CLAUDE.md`, « Produit »).
- Vue de l'équipe : une colonne d'un compte que la liste de l'équipe n'indique qu'à certains lecteurs (`mot_de_passe_est_l_identifiant`, `comptes-et-equipe.md`, « Premier mot de passe ») commence son rôle par « vue de l'équipe », et seulement dans la table `users`. `generer_schema.py` la marque `vue_de_l_equipe: true` ; une lecture d'écran ne la donne qu'au compte lui-même (son profil), au propriétaire et, dans le panneau d'un établissement, au responsable pour un compte qui y est vendeur ou observateur ; LP-01, qui ne liste jamais son lecteur, au propriétaire seul ; vide pour tout autre compte. PILIQI fait de même dans la ressource de l'écran.
- Un fichier par table : son en-tête (partie, niveau, « Nom dans le code existant », « Migration existante », « État » et « Ce qui change », repris de l'index, puis « Voir aussi » quand un texte d'une autre partie la concerne) précède sa description, sous « ## Description », qui garde le texte de sa section : « Ancien nom », « Niveau », « État », colonnes, unicités, clés étrangères, contraintes, déclencheurs, phrases des déclencheurs et notes. `generer_schema.py` lit cette description ; il vérifie que l'en-tête dit ce que dit l'index (partie, niveau, nom dans le code existant, état, ce qui change) et que la description dit le même niveau et le même ancien nom, mais il ne compare pas l'état de la description à celui de l'index.

## Index des tables

| Table | Ancien nom | Partie | Niveau | État | Ce qui change, d'où elle vient, ou pourquoi elle disparaît | Étude |
| --- | --- | --- | --- | --- | --- | --- |
| [`societes`](societes.md) | `societes` | 1 | Racine | à changer | capital_social en centimes ; regime_tva et option_debits_tva passent dans regimes_tva_societe, datés (S101) ; type_activite prend deux valeurs, entreprise et cabinet ; code d'activité et sa nomenclature, lus au répertoire Sirene ; date de création lue au répertoire Sirene (correction 4b du plan comptable) | — |
| [`regimes_tva_societe`](regimes_tva_societe.md) | — | 1 | Société | nouvelle | S101 (régime de TVA daté) ; EF-M01-12 (paramètre fiscal historisé) ; cinq régimes, le rythme de la CA3 à part | — |
| [`etablissements`](etablissements.md) | `magasins` | 1 | Société | à changer | prix_du_devis_de_depannage en centimes ; six activités cochées et « Je vends moi-même ici » ; code d'activité et sa nomenclature ; liste des territoires ; numéro d'enregistrement d'un hébergement ; la garde etablissements_jamais_dans_un_cabinet disparaît (un cabinet a ses établissements) | — |
| [`users`](users.md) | `users` | 1 | Société | à changer | le rôle membre_cabinet remplace collaborateur ; cree_par, acces_redonne_par et statut_change_par deviennent des clés composées vers un compte de la même société ; numero_des_sessions ferme toutes les sessions du compte à sa suspension, à son retrait et à chaque accès redonné | — |
| [`doubles_authentifications`](doubles_authentifications.md) | — | 1 | Société | nouvelle | S79 ; RG-DR-02 ; RG-M18-03 | à revoir après l'étude de l'équipe du cabinet |
| [`codes_de_secours`](codes_de_secours.md) | — | 1 | Société | nouvelle | S79 | — |
| [`identifiants`](identifiants.md) | `identifiants` | 1 | Société | existe | — | — |
| [`sirets_etablissements`](sirets_etablissements.md) | `sirets_magasins` | 1 | Société | existe | Renommage seul. | — |
| [`periodes_activite`](periodes_activite.md) | `periodes_activite` | 1 | Établissement | à changer | societe_id s'ajoute ; ouverte_par et fermee_par deviennent des clés composées vers un compte de la même société | — |
| [`affectations`](affectations.md) | `affectations` | 1 | Société | à changer | nomme_par devient une clé composée vers un compte de la même société ; rôles responsable, vendeur et observateur ; affectation sans rôle d'un membre du cabinet dans un établissement de son cabinet | — |
| [`autorisations_affectations`](autorisations_affectations.md) | `autorisations_affectations` | 1 | Dérivée | à changer | ses lignes ne s'effacent plus en cascade avec leur affectation (écart 4, RG-BD-07) | — |
| [`autorisations_societe`](autorisations_societe.md) | `autorisations_societe` | 1 | Société | existe | — | — |
| [`referentiel_autorisations_etablissement`](referentiel_autorisations_etablissement.md) | `referentiel_autorisations_magasin` | 1 | Site (globale) | à changer | trois clés s'ajoutent : « Livre de police : inscrire un rachat » (S83), « Charges : déposer mes notes de frais » (S82) et « Articles fabriqués : créer et modifier » ; charges.valider en sort ; libellé, famille et modèles du vendeur et de l'observateur en base | — |
| [`referentiel_autorisations_societe`](referentiel_autorisations_societe.md) | `referentiel_autorisations_societe` | 1 | Site (globale) | à changer | une clé s'ajoute : « Paie » (S84), que le propriétaire coche pour un administrateur ; le libellé en base | — |
| [`demandes_inscription`](demandes_inscription.md) | `demandes_inscription` | 1 | Site (globale) | existe | — | — |
| [`transmissions_propriete`](transmissions_propriete.md) | `transmissions_propriete` | 1 | Société | existe | — | — |
| [`sequences_documents`](sequences_documents.md) | `sequences_documents` | 1 | Établissement | existe | — | — |
| [`jetons_api`](jetons_api.md) | — | 1 | Société | nouvelle | Étape 10 (L81) ; module 22 de la maquette : jeton de l'API v1, d'une société ou d'un seul établissement, au nom d'un compte | — |
| [`autorisations_jetons_api`](autorisations_jetons_api.md) | — | 1 | Société | nouvelle | Étape 10 (L81) ; module 22 de la maquette : autorisations cochées d'un jeton de l'API | — |
| [`periodes_abonnement`](periodes_abonnement.md) | — | 1 | Société | nouvelle | Étape 12 (L83) ; module 24 de la maquette : abonnement de la société, une ligne par période d'un même plan, sa suspension, sa résiliation et sa réactivation | — |
| [`suspensions_societe`](suspensions_societe.md) | — | 1 | Société | nouvelle | Étape 12 (L83) ; `charges-et-tva.md`, « Société suspendue, résiliée, révoquée ou close » : chaque suspension de la société et sa levée, gardées pour les CA3 notées après la levée | — |
| [`series_factures_editeur`](series_factures_editeur.md) | — | 1 | Site (globale) | nouvelle | Étape 12 (L83) ; module 24 de la maquette : série de numéros des factures de l'éditeur propre à chaque société facturée (AB1) | — |
| [`factures_editeur`](factures_editeur.md) | — | 1 | Société | nouvelle | Étape 12 (L83) ; module 24 de la maquette : factures et avoirs de l'éditeur à la société, émis une fois, jamais modifiés (AB1) | — |
| [`lignes_facture_editeur`](lignes_facture_editeur.md) | — | 1 | Société | nouvelle | Étape 12 (L83) ; module 24 de la maquette : lignes des factures de l'éditeur | — |
| [`paiements_factures_editeur`](paiements_factures_editeur.md) | — | 1 | Société | nouvelle | Étape 12 (L83) ; module 24 de la maquette : paiements reçus par l'éditeur sur ses factures, et leurs rejets | — |
| [`journal_audit`](journal_audit.md) | `journal_audit` | 2 | Société | à changer | l'unicité (societe_id, id), que vise traces_audit (RG-BD-02) | — |
| [`tetes_journal_audit`](tetes_journal_audit.md) | `tetes_journal_audit` | 2 | Société | existe | — | — |
| [`traces_audit`](traces_audit.md) | `traces_audit` | 2 | Société | à changer | entree_audit_id devient la clé composée (societe_id, entree_audit_id) vers journal_audit (societe_id, id) (RG-BD-02) | — |
| [`verifications_societe`](verifications_societe.md) | `verifications_societe` | 2 | Société | existe | — | — |
| [`codes_confirmation`](codes_confirmation.md) | `codes_confirmation` | 2 | Société | à changer | l'unicité d'un code actif se limite à la société : (societe_id, motif) au lieu de (siren, motif), hors de la liste fermée (protocole, point 2) | — |
| [`pieces_verification`](pieces_verification.md) | `pieces_verification` | 2 | Société | existe | — | à revoir après l'étude des points de loi S10 à S26 |
| [`ecarts_sirene`](ecarts_sirene.md) | `ecarts_sirene` | 2 | Société | existe | — | — |
| [`changements_fin_exercice`](changements_fin_exercice.md) | `changements_fin_exercice` | 2 | Société | existe | — | — |
| [`echanges_interfaces`](echanges_interfaces.md) | — | 2 | Société | nouvelle | S111 (journal des échanges de chaque interface, rejoué sans doublon) ; section 30 du cahier | — |
| [`adresses_webhooks`](adresses_webhooks.md) | — | 2 | Société | nouvelle | Étape 10 (L81) ; module 22 de la maquette : adresse qui reçoit les événements choisis, signés | — |
| [`envois_webhooks`](envois_webhooks.md) | — | 2 | Société | nouvelle | Étape 10 (L81) ; module 22 de la maquette : chaque envoi d'un événement à un abonnement, rejoué sans doublon | — |
| [`connexions_integrations`](connexions_integrations.md) | — | 2 | Société | nouvelle | Étape 11 (L82) ; module 23 de la maquette : outil comptable ou outil du client branché sur les événements de PILIQI | — |
| [`operateurs_editeur`](operateurs_editeur.md) | — | 2 | Site (globale) | nouvelle | Étape 13 (L84) ; module 25 de la maquette : comptes des opérateurs de l'éditeur, distincts de ceux des sociétés (remplacent EDITEUR_OPERATEURS) | — |
| [`journal_editeur`](journal_editeur.md) | — | 2 | Site (globale) | nouvelle | Étape 13 (L84) ; module 25 de la maquette : chaque acte d'un opérateur de l'éditeur, en ajout seul | — |
| [`ouvertures_editeur`](ouvertures_editeur.md) | — | 2 | Établissement | nouvelle | Étape 13 (L84) ; module 25 de la maquette : accès de l'éditeur aux données d'un établissement, explicite, borné et audité (AD1) | — |
| [`recuperations_propriete`](recuperations_propriete.md) | — | 2 | Société | nouvelle | Étape 13 (L84) ; module 25 de la maquette : récupération du compte d'un propriétaire et transfert de propriété forcé (justificatif, code par courrier recommandé, opposition de 7 jours) | — |
| [`journaux_systeme`](journaux_systeme.md) | — | 2 | Site (globale) | nouvelle | Étape 13 (L84) ; module 25 de la maquette : journaux du système lus par l'éditeur (vérifications de la nuit, planificateur, files d'attente) | — |
| [`cabinets`](cabinets.md) | `cabinets` | 3 | Cabinet (société du cabinet) | existe | — | à revoir après l'étude de l'équipe du cabinet |
| [`dossiers_cabinet`](dossiers_cabinet.md) | — | 3 | Cabinet (société du cabinet) | nouvelle | S71 (dossiers par SIREN, liés ou non) ; S126 (états du dossier) ; S74 (coordonnées) ; EF-M01-01, EF-M01-13, EF-M22-01, EF-M24-01 ; date de création lue au répertoire Sirene par `dossier.creer` (correction 4d du plan comptable) | — |
| [`equipes_dossier`](equipes_dossier.md) | `clients_confies` | 3 | Cabinet (société du cabinet) | à changer | devient l'équipe du dossier : la ligne vise le dossier (lié ou non) et porte le rôle de la personne sur ce dossier, au lieu du lien | à revoir après l'étude de l'équipe du cabinet |
| [`invitations_cabinet`](invitations_cabinet.md) | `invitations_cabinet` | 3 | Cabinet (société du cabinet) | à changer | vise le dossier et porte le type d'activité choisi par le cabinet (S72) ; une invitation ouverte au plus par cabinet et par SIREN (S42), déjà en base | à revoir après l'étude des types d'activité |
| [`liens_cabinet`](liens_cabinet.md) | `liens_cabinet` | 3 | Lien (société cliente) | existe | — | — |
| [`autorisations_cabinet`](autorisations_cabinet.md) | `autorisations_cabinet` | 3 | Lien (société cliente) | à changer | la clé autorisation vise referentiel_autorisations_cabinet (huit clés) ; les gardes des paires et des autorisations permises disparaissent, la clé étrangère refuse toute autre valeur | — |
| [`referentiel_autorisations_cabinet`](referentiel_autorisations_cabinet.md) | — | 3 | Site (globale) | nouvelle | Décision du 7 décembre 2026 (huit cases) ; RG-M18-07 ; S70 | — |
| [`partages_dossier`](partages_dossier.md) | — | 3 | Lien (société cliente) | nouvelle | S73 (deux jeux d'autorisations du client) ; EF-M18-02 ; section 4.2 du cahier | — |
| [`referentiel_partages_dossier`](referentiel_partages_dossier.md) | — | 3 | Site (globale) | nouvelle | S73 | — |
| [`etablissements_cabinet`](etablissements_cabinet.md) | `magasins_cabinet` | 3 | Lien (société cliente) | existe | Renommage seul. | — |
| [`comptes_expert_comptable`](comptes_expert_comptable.md) | `comptes_expert_comptable` | 3 | Lien (société cliente) | existe | — | — |
| [`suivis_pieces_cabinet`](suivis_pieces_cabinet.md) | — | 4 | Lien et établissement (société cliente) | nouvelle | EF-M18-18 ; S41 ; S130 ; cahier, partie 3 de la version du 6 décembre 2026 | — |
| [`questions_pieces`](questions_pieces.md) | — | 4 | Lien (société cliente) | nouvelle | EF-M18-04 ; EF-M18-18 ; S78 ; cahier, partie 3 de la version du 6 décembre 2026 | — |
| [`clients`](clients.md) | `clients` | 5 | Établissement | existe | — | — |
| [`fournisseurs`](fournisseurs.md) | `fournisseurs` | 5 | Société | à changer | la garde des établissements ouverts à l'expert-comptable disparaît ; fournisseurs_jamais_ecrits_par_un_comptable refuse toute écriture d'un compte d'un cabinet ou d'un expert-comptable déclaré (RG-M18-07) | — |
| [`produits`](produits.md) | `produits` | 5 | Établissement | à changer | montants en centimes, coût moyen en dix-millièmes d'euro (S149), taux en centièmes de point ; origine, objet racheté et régime de TVA (cahier, partie 4 du 6 décembre 2026 ; S85, S51) | à revoir après l'étude des points de loi S10 à S26 ; à revoir après l'étude des types d'activité |
| [`services`](services.md) | `services` | 5 | Établissement | à changer | prix en centimes, taux en centièmes de point | — |
| [`consultations_vies`](consultations_vies.md) | `consultations_vies` | 5 | Établissement | existe | — | — |
| [`pieces_jointes`](pieces_jointes.md) | — | 5 | Établissement | nouvelle | Étape 8 (L79) ; module 20 de la maquette : pièce jointe d'une fiche ou d'un document, isolée par établissement | — |
| [`pieces_jointes_fournisseurs`](pieces_jointes_fournisseurs.md) | — | 5 | Société | nouvelle | Étape 8 (L79) ; module 20 de la maquette : pièce jointe d'une fiche fournisseur, dans la société | — |
| [`contacts_clients`](contacts_clients.md) | — | 5 | Établissement | nouvelle | Étape 8 (L79) ; module 20 de la maquette : contacts d'un client, dans son établissement | — |
| [`contacts_fournisseurs`](contacts_fournisseurs.md) | — | 5 | Société | nouvelle | Étape 8 (L79) ; module 20 de la maquette : contacts d'un fournisseur, dans la société (S123) | — |
| [`rib_fournisseurs`](rib_fournisseurs.md) | — | 5 | Société | nouvelle | Étape 8 (L79) ; module 20 de la maquette : coordonnées bancaires d'un fournisseur, dans la société, chaque changement gardé | — |
| [`demandes_donnees_personnelles`](demandes_donnees_personnelles.md) | — | 5 | Établissement | nouvelle | Étape 9 (L80) ; module 21 de la maquette : demande d'export ou d'anonymisation d'un client (DP1) | — |
| [`postes_reconnus`](postes_reconnus.md) | `postes_reconnus` | 6 | Établissement | existe | — | — |
| [`clotures_caisse`](clotures_caisse.md) | `clotures_caisse` | 6 | Établissement | à changer | totaux en centimes | — |
| [`clotures_caisse_personnelles`](clotures_caisse_personnelles.md) | `clotures_caisse_personnelles` | 6 | Établissement | à changer | montants en centimes ; les rachats payés en espèces sortent de la caisse et se comptent à la fermeture (Q4 A) | — |
| [`clotures_caisse_personnelles_factures`](clotures_caisse_personnelles_factures.md) | `clotures_caisse_personnelles_factures` | 6 | Établissement | existe | — | — |
| [`clotures_caisse_personnelles_paiements`](clotures_caisse_personnelles_paiements.md) | `clotures_caisse_personnelles_paiements` | 6 | Établissement | existe | — | — |
| [`clotures_caisse_personnelles_rachats`](clotures_caisse_personnelles_rachats.md) | — | 6 | Établissement | nouvelle | Q4 A (réponse de l'éditeur du 7 décembre 2026) | — |
| [`clotures_periodes`](clotures_periodes.md) | — | 6 | Établissement | nouvelle | Règle de la caisse (clôtures mensuelle et de l'exercice) ; S147 ; feuille de route, étape 3 | — |
| [`archives_fiscales`](archives_fiscales.md) | — | 6 | Établissement | nouvelle | Règle de la caisse (archive signée) ; S147 ; feuille de route, étape 3 | — |
| [`devis`](devis.md) | `devis` | 6 | Établissement | à changer | montants en centimes, dont le prix du devis de dépannage | — |
| [`lignes_devis`](lignes_devis.md) | `lignes_devis` | 6 | Établissement | à changer | montants en centimes, taux et remise en centièmes de point | — |
| [`factures`](factures.md) | `factures` | 6 | Établissement | à changer | totaux en centimes | à revoir après l'étude des types d'activité |
| [`lignes_facture`](lignes_facture.md) | `lignes_facture` | 6 | Établissement | à changer | montants en centimes, taux et remise en centièmes de point ; la ligne sur la marge garde sa marge, sa TVA et son taux (cahier, partie 4 du 6 décembre 2026 ; S10) | à revoir après l'étude des points de loi S10 à S26 |
| [`preuves_operation`](preuves_operation.md) | `preuves_operation` | 6 | Établissement | existe | — | — |
| [`bordereaux_detaxe`](bordereaux_detaxe.md) | `bordereaux_detaxe` | 6 | Établissement | existe | — | — |
| [`visas_detaxe`](visas_detaxe.md) | `visas_detaxe` | 6 | Établissement | existe | — | — |
| [`recus_paiement`](recus_paiement.md) | `recus_paiement` | 6 | Établissement | existe | — | — |
| [`paiements`](paiements.md) | `paiements` | 6 | Établissement | à changer | montant en centimes | à revoir après l'étude des points de loi S10 à S26 |
| [`paiement_allocations`](paiement_allocations.md) | `paiement_allocations` | 6 | Établissement | à changer | montant en centimes | — |
| [`lignes_recu_paiement`](lignes_recu_paiement.md) | `lignes_recu_paiement` | 6 | Établissement | à changer | montants en centimes | — |
| [`avoirs`](avoirs.md) | `avoirs` | 6 | Établissement | à changer | totaux en centimes | — |
| [`lignes_avoir`](lignes_avoir.md) | `lignes_avoir` | 6 | Établissement | à changer | montants en centimes, taux et remise en centièmes de point ; un avoir rend la marge de sa ligne (S10) | à revoir après l'étude des points de loi S10 à S26 |
| [`avoir_allocations`](avoir_allocations.md) | `avoir_allocations` | 6 | Établissement | à changer | montant en centimes | — |
| [`paniers_caisse`](paniers_caisse.md) | `paniers_caisse` | 6 | Établissement | existe | — | — |
| [`envois_documents`](envois_documents.md) | `envois_documents` | 6 | Établissement | à changer | l'unicité d'une relance se limite à l'établissement (protocole, point 2) | — |
| [`tetes_registre_fiscal`](tetes_registre_fiscal.md) | `tetes_registre_fiscal` | 6 | Établissement | existe | — | — |
| [`enregistrements_fiscaux`](enregistrements_fiscaux.md) | `enregistrements_fiscaux` | 6 | Établissement | existe | — | à revoir après l'étude des points de loi S10 à S26 |
| [`traces_evenements`](traces_evenements.md) | `traces_evenements` | 6 | Établissement | existe | — | — |
| [`actions_traitees`](actions_traitees.md) | `actions_traitees` | 6 | Établissement | à changer | societe_id s'ajoute ; user_id devient une clé composée vers un compte de la même société | — |
| [`liens_des_devis`](liens_des_devis.md) | `liens_des_devis` | 6 | Établissement | existe | — | — |
| [`reponses_des_devis`](reponses_des_devis.md) | `reponses_des_devis` | 6 | Établissement | existe | — | — |
| [`comptes_paiement_en_ligne`](comptes_paiement_en_ligne.md) | — | 6 | Établissement | nouvelle | Étape 11 (L82) ; module 23 de la maquette : compte de l'établissement chez le prestataire de paiement en ligne (réponses de l'éditeur du 09/12/2026) | — |
| [`liens_paiement`](liens_paiement.md) | — | 6 | Établissement | nouvelle | Étape 11 (L82) ; module 23 de la maquette : lien de paiement en ligne d'une facture émise, jamais d'un devis | — |
| [`paiements_en_ligne`](paiements_en_ligne.md) | — | 6 | Établissement | nouvelle | Étape 11 (L82) ; module 23 de la maquette : paiement confirmé par le prestataire, inscrit seul au nom de l'établissement (PE1) | — |
| [`attestations_editeur`](attestations_editeur.md) | — | 6 | Établissement | nouvelle | Étape 3 (attestation de l'éditeur, S17) et étape 13 (L84) ; module 25 de la maquette | — |
| [`factures_achat`](factures_achat.md) | `factures_achat` | 7 | Établissement | à changer | totaux en centimes, escompte en centièmes de point ; la facture du livre naît validée, sans fournisseur, avec son rachat (S48, S85) ; nouvelle garde d'auteur ; achats hors de France : nature de l'achat, devise et taux de change, déclaration en douane, TVA étrangère (`achats-et-stock.md`) | à revoir après l'étude des types d'activité |
| [`lignes_achat`](lignes_achat.md) | `lignes_achat` | 7 | Établissement | à changer | montants en centimes, taux et remise en centièmes de point ; une ligne est un produit, un lot d'occasion ou un objet du livre (cahier, partie 4 du 6 décembre 2026) | — |
| [`avoirs_fournisseur`](avoirs_fournisseur.md) | `avoirs_fournisseur` | 7 | Établissement | à changer | totaux en centimes ; nouvelle garde d'auteur | — |
| [`lignes_avoir_fournisseur`](lignes_avoir_fournisseur.md) | `lignes_avoir_fournisseur` | 7 | Établissement | à changer | montants en centimes, taux et remise en centièmes de point | — |
| [`taux_factures_achat`](taux_factures_achat.md) | `taux_factures_achat` | 7 | Établissement | à changer | montants en centimes, taux en centièmes de point ; TVA autoliquidée de chaque taux (`achats-et-stock.md`, achats hors de France) | — |
| [`taux_avoirs_fournisseur`](taux_avoirs_fournisseur.md) | `taux_avoirs_fournisseur` | 7 | Établissement | à changer | montants en centimes, taux en centièmes de point | — |
| [`pieces_fournisseur`](pieces_fournisseur.md) | `pieces_fournisseur` | 7 | Établissement | à changer | nouvelle garde d'auteur | à revoir après l'étude des points de loi S10 à S26 |
| [`inventaires_ouverture`](inventaires_ouverture.md) | `inventaires_ouverture` | 7 | Établissement | à changer | valeur en centimes ; nouvelle garde d'auteur | — |
| [`lignes_inventaire_ouverture`](lignes_inventaire_ouverture.md) | `lignes_inventaire_ouverture` | 7 | Établissement | à changer | coût en dix-millièmes d'euro, valeur en centimes ; une ligne peut être un objet d'occasion au régime de la marge (S50) ; le taux de la TVA déduite à l'achat d'un article au régime normal (ST1, module 19) | à revoir après l'étude des points de loi S10 à S26 |
| [`mouvements_stock`](mouvements_stock.md) | `mouvements_stock` | 7 | Établissement | à changer | coût en dix-millièmes d'euro ; une seule entrée par objet du livre (RG-OCC-01) ; nouvelle garde d'auteur | — |
| [`fiches_stock`](fiches_stock.md) | — | 7 | Établissement | nouvelle | Étape 7 (stock avancé, L78) ; module 19 de la maquette : fiche de comptage ou de casse, document numéroté qui seul justifie un ajustement du stock | — |
| [`lignes_fiche_stock`](lignes_fiche_stock.md) | — | 7 | Établissement | nouvelle | Étape 7 (stock avancé, L78) ; module 19 de la maquette : ligne d'une fiche de comptage ou de casse | — |
| [`categories_produits`](categories_produits.md) | — | 7 | Établissement | nouvelle | Étape 7 (stock avancé, L78) ; module 19 de la maquette : catégories des produits et des services, propres à l'établissement | — |
| [`unites_produits`](unites_produits.md) | — | 7 | Établissement | nouvelle | Étape 7 (stock avancé, L78) ; module 19 de la maquette : unités des produits, propres à l'établissement, avec leur code de la facture électronique | — |
| [`imports_catalogue`](imports_catalogue.md) | — | 7 | Établissement | nouvelle | Étape 7 (stock avancé, L78) ; module 19 de la maquette : import d'un catalogue ou d'un inventaire d'ouverture par un fichier (reprise d'un établissement par une autre société) | — |
| [`declarations_prealables`](declarations_prealables.md) | — | 8 | Société | nouvelle | Cahier, section 4.7 et partie 4 du 6 décembre 2026 ; code pénal, art. R. 321-1 | — |
| [`pieces_declaration_prealable`](pieces_declaration_prealable.md) | — | 8 | Société | nouvelle | Cahier, partie 4 du 6 décembre 2026 ; S114 | à revoir après l'étude des points de loi S10 à S26 |
| [`livres_police`](livres_police.md) | — | 8 | Établissement | nouvelle | Cahier, section 4.7 et partie 4 du 6 décembre 2026 ; S83, S87 | à revoir après l'étude des types d'activité |
| [`rachats`](rachats.md) | — | 8 | Établissement | nouvelle | Cahier, section 4.7 et partie 4 du 6 décembre 2026 ; S48, S85, S86, S123, S151 ; Q4 A | à revoir après l'étude des points de loi S10 à S26 |
| [`objets_rachetes`](objets_rachetes.md) | — | 8 | Établissement | nouvelle | Cahier, section 4.7 et partie 4 du 6 décembre 2026 ; S24, S152 | à revoir après l'étude des points de loi S10 à S26 |
| [`mentions_rachat`](mentions_rachat.md) | — | 8 | Établissement | nouvelle | Cahier, section 4.7 et partie 4 du 6 décembre 2026 ; S47 | — |
| [`pieces_rachat`](pieces_rachat.md) | — | 8 | Établissement | nouvelle | Cahier, section 4.7 et partie 4 du 6 décembre 2026 ; S21, S22, S114 | à revoir après l'étude des points de loi S10 à S26 |
| [`presentations_livre`](presentations_livre.md) | — | 8 | Établissement | nouvelle | Cahier, section 4.7 et partie 4 du 6 décembre 2026 | — |
| `controles_livre_cabinet` | — | 8 | Lien et établissement (société cliente) | supprimée | Table du cahier du 6 décembre 2026, jamais créée. Le bouton « Marquer contrôlé » devient l'état « Traitée » de suivis_pieces_cabinet, et le cabinet ne lit plus le livre (S130, décision du 7 décembre 2026). | — |
| [`connexions_pdp`](connexions_pdp.md) | `mandats_pdp` | 9 | Société | à changer | une connexion par société, faite par son propriétaire, au lieu d'un mandat par établissement (règle de la facture électronique) ; les adresses de réception passent dans adresses_reception_pdp | — |
| [`adresses_reception_pdp`](adresses_reception_pdp.md) | — | 9 | Établissement | nouvelle | Règle de la facture électronique (une adresse SIREN_SIRET par établissement) | — |
| [`transmissions_pdp`](transmissions_pdp.md) | `transmissions_pdp` | 9 | Établissement | à changer | l'unicité de l'identifiant donné par la plateforme se limite à l'établissement (protocole, point 2) ; unique (etablissement_id, id) pour ses événements | — |
| [`evenements_transmission_pdp`](evenements_transmission_pdp.md) | `evenements_transmission_pdp` | 9 | Dérivée | existe | — | — |
| [`types_de_charge_de_la_societe`](types_de_charge_de_la_societe.md) | `types_de_charge_de_la_societe` | 10 | Société | existe | — | — |
| [`charges`](charges.md) | `charges` | 10 | Société | à changer | une correction d'une charge validée garde la charge et sa pièce, et crée une extourne et une charge nouvelle liées à elle, avec le motif (S94) | — |
| [`lignes_de_charge`](lignes_de_charge.md) | `lignes_de_charge` | 10 | Société | existe | — | — |
| [`pieces_de_charge`](pieces_de_charge.md) | `pieces_de_charge` | 10 | Société | existe | — | à revoir après l'étude des points de loi S10 à S26 |
| [`credits_de_tva`](credits_de_tva.md) | `credits_de_tva` | 10 | Société | existe | — | — |
| [`remboursements_credit_tva`](remboursements_credit_tva.md) | — | 10 | Société | nouvelle | S100 ; EF-M08-14 ; décision du service des impôts, notée (correction 4b du plan comptable) ; demande née de la ligne 26 de sa déclaration, instant de la note de la décision (correction 4c du plan comptable) ; demande annulée avec sa décision quand la ligne 26 change, période du report de la part refusée en la forme, clé composée vers le compte qui note (correction 4d du plan comptable) | — |
| [`ca3_societe`](ca3_societe.md) | — | 10 | Société | nouvelle | `charges-et-tva.md` (CA3 notée ; copie à l'accusé de la CA3 que télétransmet le cabinet lié ; notes après la levée d'une suspension, pour une période finie avant la levée) ; troisième contrôle du plan comptable, B1 ; quatrième contrôle, D3 (ligne 26), D6 (bornes de la dernière CA12 et de la dernière CA12E) et Q5 ; correction 4b (reprise après la levée ; dernière CA12 bornée par la date de création lue au répertoire Sirene et par le régime qui la suit) ; correction 4c (la demande de remboursement née de la ligne 26 ; la chaîne qui repart après la levée) ; correction 4d (une copie jamais refusée, la ligne 26 qui change annulant la demande ; la liquidation qui attend ce dont elle dépend) | — |
| [`connexions_bancaires`](connexions_bancaires.md) | — | 11 | Société | nouvelle | Section 4.2 du cahier (une seule connexion bancaire) ; EF-M05-01 ; S73, S116 | — |
| [`comptes_bancaires_societe`](comptes_bancaires_societe.md) | — | 11 | Société | nouvelle | Section 4.2 du cahier ; EF-M05-11 | — |
| [`operations_bancaires`](operations_bancaires.md) | — | 11 | Société | nouvelle | Section 4.2 du cahier ; EF-M05-01, EF-M05-02 | — |
| [`exercices_comptables`](exercices_comptables.md) | — | 11 | Société | nouvelle | Plan, module 11, seconde partie (étape 5) ; décision de l'éditeur du 09/12/2026 (toute la comptabilité) ; cahier/4, CS1 | — |
| [`ecritures_societe`](ecritures_societe.md) | — | 11 | Société | nouvelle | Plan, module 11, seconde partie (étape 5) ; décision de l'éditeur du 09/12/2026 (toute la comptabilité) ; cahier/4, CS1 | — |
| [`lignes_ecriture_societe`](lignes_ecriture_societe.md) | — | 11 | Société | nouvelle | Plan, module 11, seconde partie (étape 5) ; décision de l'éditeur du 09/12/2026 (toute la comptabilité) ; cahier/4, CS1 | — |
| [`affectations_operations_bancaires`](affectations_operations_bancaires.md) | — | 11 | Société | nouvelle | Plan, module 11, seconde partie (étape 5) ; décision de l'éditeur du 09/12/2026 (toute la comptabilité) ; cahier/4, CS1 | — |
| [`lettrages_societe`](lettrages_societe.md) | — | 11 | Société | nouvelle | Plan, module 11, seconde partie (étape 5) ; décision de l'éditeur du 09/12/2026 (toute la comptabilité) ; cahier/4, CS1 | — |
| [`lignes_lettrage_societe`](lignes_lettrage_societe.md) | — | 11 | Société | nouvelle | Plan, module 11, seconde partie (étape 5) ; décision de l'éditeur du 09/12/2026 (toute la comptabilité) ; cahier/4, CS1 | — |
| [`immobilisations_societe`](immobilisations_societe.md) | — | 11 | Société | nouvelle | Plan, module 11, seconde partie (étape 5) ; décision de l'éditeur du 09/12/2026 (toute la comptabilité) ; cahier/4, CS1 | — |
| [`travaux_inventaire_societe`](travaux_inventaire_societe.md) | — | 11 | Société | nouvelle | Plan, module 11, seconde partie (étape 5), « Inventaire » ; décision de l'éditeur du 09/12/2026 (toute la comptabilité) ; cahier/1, EF-M10-01 à EF-M10-09, RG-M10-01 à RG-M10-03 ; cahier/4, CS1 ; quatrième contrôle du plan comptable, D2 (aucune TVA en franchise en base, au remboursement forfaitaire agricole ni en activité exonérée ; Q3) et D7 (ligne `37` saisie) | — |
| [`fec_societe`](fec_societe.md) | — | 11 | Société | nouvelle | Plan, module 11, seconde partie (étape 5) ; décision de l'éditeur du 09/12/2026 (toute la comptabilité) ; cahier/4, CS1 | — |
| [`etats_annuels_societe`](etats_annuels_societe.md) | — | 11 | Société | nouvelle | Plan, module 11, seconde partie (étape 5) ; décision de l'éditeur du 09/12/2026 (toute la comptabilité) ; cahier/4, CS1 | — |
| [`preferences_tableau_de_bord`](preferences_tableau_de_bord.md) | `preferences_tableau_de_bord` | 12 | Société | à changer | les écrans cabinet et expert_comptable disparaissent de la liste (Q3 B) | — |
| [`actions_traitees_de_la_societe`](actions_traitees_de_la_societe.md) | `actions_traitees_de_la_societe` | 12 | Société | existe | — | — |
| [`telechargements_documents`](telechargements_documents.md) | `telechargements_documents` | 12 | Société | à changer | un téléchargement demandé par le cabinet lié ou l'expert-comptable déclaré vise son lien et passe par la case « téléchargement par période » ; origine ventes_et_achats pour le ZIP du mois (S59) | — |
| [`notifications`](notifications.md) | `notifications` | 12 | Dérivée | existe | — | — |
| [`password_reset_tokens`](password_reset_tokens.md) | `password_reset_tokens` | 17 | Technique | existe | — | — |
| [`sessions`](sessions.md) | `sessions` | 17 | Technique | existe | — | — |
| [`cache`](cache.md) | `cache` | 17 | Technique | existe | — | — |
| [`cache_locks`](cache_locks.md) | `cache_locks` | 17 | Technique | existe | — | — |
| [`jobs`](jobs.md) | `jobs` | 17 | Technique | existe | — | — |
| [`job_batches`](job_batches.md) | `job_batches` | 17 | Technique | existe | — | — |
| [`failed_jobs`](failed_jobs.md) | `failed_jobs` | 17 | Technique | existe | — | — |
| `site_de_la_base` | `site_de_la_base` | 18 | Site (globale) | supprimée | Elle marquait une base comme site réel ou démonstration. Ancien site de démonstration, remplacé par la maquette (décision du 7 décembre 2026). | — |
| `demonstrations` | `demonstrations` | 18 | Société | supprimée | Les démonstrations demandées par une société. Ancien site de démonstration, remplacé par la maquette (décision du 7 décembre 2026). | — |
| `messages_vers_la_demonstration` | `messages_vers_la_demonstration` | 18 | Société | supprimée | Les ordres envoyés au registre des démonstrations. Ancien site de démonstration, remplacé par la maquette (décision du 7 décembre 2026). | — |
| `registre.modeles` | `modeles` (base registre) | 18 | Autre base | supprimée | Base du registre des démonstrations (database/migrations-registre) : les bases modèles. Ancien site de démonstration, remplacé par la maquette (décision du 7 décembre 2026). | — |
| `registre.copies` | `copies` (base registre) | 18 | Autre base | supprimée | Base du registre des démonstrations (database/migrations-registre) : les copies de démonstration. Ancien site de démonstration, remplacé par la maquette (décision du 7 décembre 2026). | — |
| `registre.liens` | `liens` (base registre) | 18 | Autre base | supprimée | Base du registre des démonstrations (database/migrations-registre) : les liens de démonstration. Ancien site de démonstration, remplacé par la maquette (décision du 7 décembre 2026). | — |
| `registre.temoins` | `temoins` (base registre) | 18 | Autre base | supprimée | Base du registre des démonstrations (database/migrations-registre) : les témoins de démonstration. Ancien site de démonstration, remplacé par la maquette (décision du 7 décembre 2026). | — |
| `registre.messages_recus` | `messages_recus` (base registre) | 18 | Autre base | supprimée | Base du registre des démonstrations (database/migrations-registre) : les ordres reçus des sites. Ancien site de démonstration, remplacé par la maquette (décision du 7 décembre 2026). | — |
| `registre.archives` | `archives` (base registre) | 18 | Autre base | supprimée | Base du registre des démonstrations (database/migrations-registre) : les archives des démonstrations. Ancien site de démonstration, remplacé par la maquette (décision du 7 décembre 2026). | — |
| `registre.jobs` | `jobs` (base registre) | 18 | Autre base | supprimée | Base du registre des démonstrations (database/migrations-registre) : sa file d'attente. Ancien site de démonstration, remplacé par la maquette (décision du 7 décembre 2026). | — |
| `registre.job_batches` | `job_batches` (base registre) | 18 | Autre base | supprimée | Base du registre des démonstrations (database/migrations-registre) : ses lots de tâches. Ancien site de démonstration, remplacé par la maquette (décision du 7 décembre 2026). | — |
| `registre.failed_jobs` | `failed_jobs` (base registre) | 18 | Autre base | supprimée | Base du registre des démonstrations (database/migrations-registre) : ses tâches en échec. Ancien site de démonstration, remplacé par la maquette (décision du 7 décembre 2026). | — |
| `registre.cache` | `cache` (base registre) | 18 | Autre base | supprimée | Base du registre des démonstrations (database/migrations-registre) : son cache. Ancien site de démonstration, remplacé par la maquette (décision du 7 décembre 2026). | — |
| `registre.cache_locks` | `cache_locks` (base registre) | 18 | Autre base | supprimée | Base du registre des démonstrations (database/migrations-registre) : ses verrous. Ancien site de démonstration, remplacé par la maquette (décision du 7 décembre 2026). | — |
| `demonstration.comptes_du_bandeau` | `comptes_du_bandeau` (base démonstration) | 18 | Autre base | supprimée | Base de démonstration (database/migrations-demonstration) : les comptes du bandeau. Ancien site de démonstration, remplacé par la maquette (décision du 7 décembre 2026). | — |
| `demonstration.courriels_de_la_demonstration` | `courriels_de_la_demonstration` (base démonstration) | 18 | Autre base | supprimée | Base de démonstration (database/migrations-demonstration) : les courriels montrés. Ancien site de démonstration, remplacé par la maquette (décision du 7 décembre 2026). | — |
| [`exercices_dossier`](exercices_dossier.md) | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M01-06 ; EF-M12-07 | — |
| [`parametres_fiscaux_dossier`](parametres_fiscaux_dossier.md) | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M01-02, EF-M01-03, EF-M01-04, EF-M01-12 ; valeurs du régime de TVA, celles d'une société (correction 4b du plan comptable) ; rythme de la CA3, daté avec le régime comme celui d'une société (correction 4d du plan comptable) | — |
| [`lettres_mission`](lettres_mission.md) | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M17-01 ; EF-M01-15 ; EF-M01-17 ; EF-M18-09 | — |
| [`missions_dossier`](missions_dossier.md) | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M01-09 ; EF-M23-03 | — |
| [`vigilances_lcbft`](vigilances_lcbft.md) | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M01-10 ; EF-M17-07 ; RG-M18-05 | — |
| [`beneficiaires_effectifs`](beneficiaires_effectifs.md) | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M01-10 ; EF-M20-05 | — |
| [`comptes_bancaires_dossier`](comptes_bancaires_dossier.md) | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M01-11 ; EF-M05-01 ; EF-M05-11 ; section 4.2 | — |
| [`comptes_dossier`](comptes_dossier.md) | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M02-01 ; EF-M02-02 | — |
| [`tiers_dossier`](tiers_dossier.md) | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M02-03 | — |
| [`journaux_dossier`](journaux_dossier.md) | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M02-04 | — |
| [`periodes_comptables`](periodes_comptables.md) | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M02-08 ; EF-M02-10 | — |
| [`ecritures`](ecritures.md) | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M02-05, EF-M02-06, EF-M02-07, EF-M02-09 ; EF-M04 ; EF-M10-06 | — |
| [`lignes_ecriture`](lignes_ecriture.md) | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M04-01 à EF-M04-12 | — |
| [`lettrages`](lettrages.md) | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M06-01 à EF-M06-06 ; EF-M06-10 ; RG-M06-02 | — |
| [`lignes_lettrage`](lignes_lettrage.md) | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M06-01 à EF-M06-03 | — |
| [`pieces_dossier`](pieces_dossier.md) | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M03-01, EF-M03-02, EF-M03-03, EF-M03-10, EF-M03-11 ; S90 ; RG-LI-03, RG-LI-05 | à revoir après l'étude des points de loi S10 à S26 |
| [`propositions_ecriture`](propositions_ecriture.md) | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M03-04 ; EF-M03-06 ; EF-M03-08 | — |
| [`regles_affectation`](regles_affectation.md) | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M03-05 ; EF-M05-03, EF-M05-04, EF-M05-05 | — |
| [`modeles_ecriture`](modeles_ecriture.md) | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M04-07 ; EF-M01-07 | — |
| [`imports_ecritures`](imports_ecritures.md) | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M04-10 ; EF-M13-03 ; section 32 | — |
| [`releves_bancaires`](releves_bancaires.md) | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M05-02 | — |
| [`operations_bancaires_dossier`](operations_bancaires_dossier.md) | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M05-01 à EF-M05-08 ; section 4.2 | — |
| [`rapprochements_bancaires`](rapprochements_bancaires.md) | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M05-09 ; EF-M05-10 | — |
| [`declarations_fiscales`](declarations_fiscales.md) | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M08 ; EF-M14 ; EF-M18-15 ; EF-M25 ; S80, S98 | — |
| [`valeurs_declaration`](valeurs_declaration.md) | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M08-01 ; EF-M14-02 ; EF-M25-02 ; S16 | — |
| [`transmissions_edi`](transmissions_edi.md) | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M08-07 ; EF-M14-06 ; EF-M25-03 | — |
| [`echeances_dossier`](echeances_dossier.md) | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M01-16 ; EF-M08-09 ; EF-M16-01 ; EF-M17-03 | — |
| [`immobilisations`](immobilisations.md) | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M09-01 à EF-M09-12 | — |
| [`annuites_amortissement`](annuites_amortissement.md) | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M09-02 ; EF-M09-04 ; EF-M09-09 | — |
| [`travaux_inventaire`](travaux_inventaire.md) | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M10-01 à EF-M10-10 ; plan, module 17 : mêmes types, mêmes comptes et même calcul que `travaux_inventaire_societe` (module 11, seconde partie), stock du client lu par LP-39 (décision de l'éditeur du 09/12/2026) ; quatrième contrôle du plan comptable, D2 (aucune TVA sous les trois régimes sans TVA, refusée par les gestes du module 17) | — |
| [`cycles_revision`](cycles_revision.md) | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M11-01 | — |
| [`revisions_cycle`](revisions_cycle.md) | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M11-02 ; EF-M11-08 ; EF-M11-09 ; EF-M11-13 | — |
| [`controles_revision`](controles_revision.md) | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M11-03 ; EF-M11-04 ; EF-M11-10 | — |
| [`visas_revision`](visas_revision.md) | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M11-07 | à revoir après l'étude de l'équipe du cabinet |
| [`feuilles_travail`](feuilles_travail.md) | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M11-05 ; EF-M11-11 ; EF-M11-12 ; RG-M18-05 | — |
| [`points_en_suspens`](points_en_suspens.md) | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M11-06 | — |
| [`clotures_exercice_dossier`](clotures_exercice_dossier.md) | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M12-01 à EF-M12-08 | à revoir après l'étude de l'équipe du cabinet |
| [`fec_generes`](fec_generes.md) | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M13-01 à EF-M13-07 | — |
| [`correspondances_liasse_cabinet`](correspondances_liasse_cabinet.md) | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M14-01 | — |
| [`plaquettes`](plaquettes.md) | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M15-01 à EF-M15-08 | — |
| [`attestations`](attestations.md) | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M15-04 ; EF-M23-01 à EF-M23-06 | à revoir après l'étude de l'équipe du cabinet |
| [`temps_passes`](temps_passes.md) | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M17-04 ; section 4.2 | — |
| [`honoraires_dossier`](honoraires_dossier.md) | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M17-05 ; EF-M17-06 | — |
| [`taches_dossier`](taches_dossier.md) | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M17-08 | — |
| [`signatures_electroniques`](signatures_electroniques.md) | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M18-09 ; EF-M20-09 ; S116 | — |
| [`pieces_deposees`](pieces_deposees.md) | — | 14 | Lien (société cliente) | nouvelle | EF-M18-05 ; EF-M18-13 ; RG-M18-06 ; RG-LI-03, RG-LI-05, RG-LI-10 ; S114 | à revoir après l'étude des points de loi S10 à S26 |
| [`documents_remis`](documents_remis.md) | — | 14 | Lien (société cliente) | nouvelle | S40 ; RG-LI-07 ; EF-M15-07 ; EF-M18-06 ; EF-M25-04 | — |
| [`questions_dossier`](questions_dossier.md) | — | 14 | Cabinet (société du cabinet) | nouvelle | EF-M03-09 ; EF-M05-07 ; EF-M11-06 ; EF-M18-04 ; RG-M18-02 | — |
| [`demandes_documents`](demandes_documents.md) | — | 14 | Cabinet (société du cabinet) | nouvelle | RG-M18-06 ; EF-M18-13 ; EF-M03-07 ; S115 | — |
| [`fils_messages`](fils_messages.md) | — | 14 | Cabinet (société du cabinet) | nouvelle | EF-M18-10 ; S163 | — |
| [`messages`](messages.md) | — | 14 | Cabinet (société du cabinet) | nouvelle | EF-M18-10 ; S115 ; S163 | — |
| [`salaries`](salaries.md) | — | 15 | Cabinet (société du cabinet) | nouvelle | EF-M19-01 ; RG-DR-09 ; S84 | à revoir après l'étude de l'équipe du cabinet |
| [`contrats_travail`](contrats_travail.md) | — | 15 | Cabinet (société du cabinet) | nouvelle | EF-M19-01 ; EF-M19-08 ; EF-M19-09 | — |
| [`variables_paie`](variables_paie.md) | — | 15 | Lien (société cliente) | nouvelle | EF-M19-04 ; S84 | — |
| [`bulletins_paie`](bulletins_paie.md) | — | 15 | Cabinet (société du cabinet) | nouvelle | EF-M19-02 ; EF-M19-05 ; EF-M19-10 ; EF-M19-12 | — |
| [`lignes_bulletin`](lignes_bulletin.md) | — | 15 | Cabinet (société du cabinet) | nouvelle | EF-M19-02 ; EF-M19-03 | — |
| [`declarations_sociales`](declarations_sociales.md) | — | 15 | Cabinet (société du cabinet) | nouvelle | EF-M19-06 ; EF-M19-07 ; EF-M19-08 | — |
| [`associes`](associes.md) | — | 15 | Cabinet (société du cabinet) | nouvelle | EF-M20-01 ; EF-M20-04 | — |
| [`operations_juridiques`](operations_juridiques.md) | — | 15 | Cabinet (société du cabinet) | nouvelle | EF-M16 ; EF-M20-01 à EF-M20-11 | — |
| [`registres_juridiques`](registres_juridiques.md) | — | 15 | Cabinet (société du cabinet) | nouvelle | EF-M20-08 ; EF-M19-08 | — |
| [`mouvements_titres`](mouvements_titres.md) | — | 15 | Cabinet (société du cabinet) | nouvelle | EF-M20-04 ; EF-M20-08 | — |
| [`formalites`](formalites.md) | — | 15 | Cabinet (société du cabinet) | nouvelle | EF-M20-07 ; EF-M16-05 | — |
| [`travaux_conseil`](travaux_conseil.md) | — | 15 | Cabinet (société du cabinet) | nouvelle | EF-M21-01 à EF-M21-10 ; EF-M15-09 | — |
| [`foyers_fiscaux`](foyers_fiscaux.md) | — | 15 | Cabinet (société du cabinet) | nouvelle | EF-M22-01 ; S84 ; RG-DR-09 | — |
| [`membres_foyer`](membres_foyer.md) | — | 15 | Cabinet (société du cabinet) | nouvelle | EF-M22-01 | — |
| [`revenus_foyer`](revenus_foyer.md) | — | 15 | Cabinet (société du cabinet) | nouvelle | EF-M22-02 à EF-M22-10 | — |
| [`chronologies_controle`](chronologies_controle.md) | — | 15 | Cabinet (société du cabinet) | nouvelle | EF-M23-02 ; EF-M23-07 | — |
| [`biens_immobiliers`](biens_immobiliers.md) | — | 15 | Cabinet (société du cabinet) | nouvelle | EF-M24-03 ; EF-M22-04 ; EF-M22-05 | — |
| [`quotes_parts`](quotes_parts.md) | — | 15 | Cabinet (société du cabinet) | nouvelle | EF-M24-03 | — |
| [`fonds_dedies`](fonds_dedies.md) | — | 15 | Cabinet (société du cabinet) | nouvelle | EF-M24-04 | — |
| [`perimetres_consolidation`](perimetres_consolidation.md) | — | 15 | Cabinet (société du cabinet) | nouvelle | EF-M24-06 | — |
| [`pcg_comptes`](pcg_comptes.md) | — | 16 | Site (globale) | nouvelle | EF-M02-01 ; EF-M02-02 | — |
| [`formulaires_fiscaux`](formulaires_fiscaux.md) | — | 16 | Site (globale) | nouvelle | EF-M14-09 ; EF-M08 | — |
| [`cases_formulaires`](cases_formulaires.md) | — | 16 | Site (globale) | nouvelle | EF-M14-01 ; EF-M14-09 | — |
| [`correspondances_liasse`](correspondances_liasse.md) | — | 16 | Site (globale) | nouvelle | EF-M14-01 | — |
| [`parametres_paie`](parametres_paie.md) | — | 16 | Site (globale) | nouvelle | EF-M19-03 | — |
| [`conventions_collectives`](conventions_collectives.md) | — | 16 | Site (globale) | nouvelle | EF-M19-03 | — |
| [`versions_des_regles`](versions_des_regles.md) | — | 16 | Site (globale) | nouvelle | S106 | — |
| [`taux_tva_territoires`](taux_tva_territoires.md) | — | 16 | Site (globale) | nouvelle | S13 | à revoir après l'étude des points de loi S10 à S26 |
| [`plans_abonnement`](plans_abonnement.md) | — | 16 | Site (globale) | nouvelle | Étape 12 (L83) ; module 24 de la maquette : plans, limites, fonctionnalités et prix, décidés par l'éditeur | — |

## Écarts sans décision

Points où le schéma réel et le cahier se contredisent sans qu'une décision de l'éditeur, le protocole ou une décision notée ne tranche. Ce dossier écrit ce qui est dit pour chacun, en attendant la décision ; un écart tranché le dit et garde son numéro.

1. Factures d'honoraires du cabinet. Tranché par l'étude des types d'activité (décision du 8 décembre 2026) : un cabinet d'expertise comptable a ses établissements, comme toute société, et y facture ses honoraires avec le moteur de vente de toutes les sociétés (`honoraires_a_facturer`, module 17 de la maquette) ; la garde etablissements\_jamais\_dans\_un\_cabinet disparaît. Les honoraires convenus restent dans honoraires\_dossier.
2. Ce que la société garde à la fin du lien. RG-LI-10 dit que la société garde toutes ses données ; S40 fait de la production du cabinet une donnée du cabinet et ne copie chez le client que les livrables remis. Pour la paie (salariés, bulletins non remis, DSN), les registres légaux de la société (registre des décisions, mouvements de titres, registre unique du personnel) et les bénéficiaires effectifs, rien ne dit s'ils sont des livrables remis ou s'ils restent au seul cabinet. Ce fichier les met dans la société du cabinet, avec une copie dans documents\_remis pour ce qui est remis.
3. Prix unitaires HT à six décimales. Le schéma réel garde prix\_unitaire\_ht en decimal(18,6) (lignes de devis, de facture, d'avoir, d'achat, d'avoir fournisseur) ; le protocole veut des montants en centimes entiers et ne dit rien d'un prix unitaire plus fin que le centime. Ce fichier écrit un bigint en millionièmes d'euro.
4. Suppression en cascade des lignes d'un brouillon. Tranché pour toutes les tables (RG-BD-07) : aucune clé n'est en cascade. Une action qui supprime un brouillon supprime ses lignes, puis le brouillon, dans la même transaction ; une action qui supprime une affectation supprime ses autorisations, puis l'affectation. Le schéma réel supprime en cascade les lignes avec leur document (lignes\_devis, lignes\_facture, lignes\_avoir, lignes\_achat, lignes\_avoir\_fournisseur, lignes\_inventaire\_ouverture, taux\_factures\_achat, taux\_avoirs\_fournisseur) et les événements avec leur transmission (evenements\_transmission\_pdp) : chaque module de la maquette retire « ; en cascade » des tables qu'il met en service, comme le module 1 pour autorisations\_affectations.

## Les autres fichiers du dossier

- [Partie 1 · Socle : sociétés, établissements, comptes](partie-01-socle.md)
- [Partie 2 · Vérification de la société et journal d'audit](partie-02-verification-et-audit.md)
- [Partie 3 · Cabinet, dossiers et lien avec le client](partie-03-cabinet-et-dossiers.md)
- [Partie 4 · Ventes et achats vus par le cabinet](partie-04-ventes-et-achats-vus-par-le-cabinet.md)
- [Partie 5 · Clients, produits, services, fournisseurs](partie-05-clients-produits-fournisseurs.md)
- [Partie 6 · Caisse et ventes](partie-06-caisse-et-ventes.md)
- [Partie 7 · Achats et stock](partie-07-achats-et-stock.md)
- [Partie 8 · Livre de police](partie-08-livre-de-police.md)
- [Partie 9 · Facture électronique](partie-09-facture-electronique.md)
- [Partie 10 · Charges et TVA](partie-10-charges-et-tva.md)
- [Partie 11 · Banque et comptabilité de la société](partie-11-banque-de-la-societe.md)
- [Partie 12 · Tableau de bord, téléchargements, notifications](partie-12-tableau-de-bord-et-notifications.md)
- [Partie 13 · Production comptable du cabinet (M01 à M17)](partie-13-production-comptable-du-cabinet.md)
- [Partie 14 · Échanges entre le cabinet et le client lié (M18)](partie-14-echanges-cabinet-client.md)
- [Partie 15 · Autres missions du cabinet (M19 à M25)](partie-15-autres-missions-du-cabinet.md)
- [Partie 16 · Référentiels du site](partie-16-referentiels-du-site.md)
- [Partie 17 · Tables techniques](partie-17-tables-techniques.md)
- [Partie 18 · Tables supprimées](0-tables-supprimees.md) : les tables supprimées et leur raison, sans fichier par table.
- [Contrôle : `app:verifier-isolation`](0-controle-verifier-isolation.md) : le contrôle de la nuit : ses tables connues et ses contrôles communs (liens du cabinet, références polymorphes, clés composées, déclencheurs) ; les contrôles propres à une table sont dans « ## Contrôle de la nuit » du fichier de sa table.

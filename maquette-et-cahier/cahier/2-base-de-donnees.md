# Base de données · relations et isolation

8 décembre 2026

Ce fichier tient toutes les tables du nouveau PILIQI : celles du code d'aujourd'hui, sous leur nouveau nom, et celles que la maquette et le cahier des charges ajoutent, chacune avec ses colonnes, ses clés, ses contraintes, ses gardes et son isolation. Il applique les décisions de l'éditeur du 7 décembre 2026 : établissement au lieu de magasin partout ; disparition de l'ancien site de démonstration ; le cabinet et l'expert-comptable déclaré hors des établissements du client, qui lisent des pièces de son dossier selon huit cases et ne voient aucun graphique. Celles du 8 décembre 2026 (deux types de société, activités cochées par chaque établissement, « Je vends moi-même ici », territoires, équipe du cabinet, établissement du cabinet) s'y écrivent table par table, au module de la maquette qui met chacune en service.

Ce qui prime (S125) : le protocole de rigueur de `CLAUDE.md` prime sur ce fichier et sur la maquette (une seule migration de création par table, pas de semis, fournisseurs de la société, montants en centimes entiers) ; ce fichier et la maquette priment sur une règle de `.claude/rules/` qu'ils contredisent, et cette règle se réécrit avec le changement ; une contradiction entre la maquette et ce fichier, ou un point qu'aucun des deux ne tranche, se soumet à l'éditeur.

Compte vérifié : les migrations de `database/migrations` créent 93 tables (86 des 88 fichiers de migration en créent) ; chacune figure une fois dans l'index, sous son nouveau nom : 46 existent, 44 sont à changer, 3 sont supprimées. La table `migrations`, créée par Laravel, s'y ajoute en portée technique, hors de l'index. Les bases du registre et de la démonstration, supprimées, comptent 13 tables de plus. La maquette et le cahier ajoutent 105 tables nouvelles ; une table du cahier du 6 décembre 2026, `controles_livre_cabinet`, est supprimée avant d'avoir existé. En tout : 212 lignes dans l'index, dont 46 existent, 44 à changer, 105 nouvelles et 17 supprimées.

Base de la maquette (contrôle C1) : ce fichier est la seule déclaration des tables de la maquette. `maquette/outils/generer_schema.py` lit chaque table des parties 1 à 17 et écrit `maquette/demo/base/schema.js` ; la construction de la maquette s'arrête dès que ce schéma n'est plus, octet pour octet, celui que donne ce fichier. Le script lit 212 tables, 196 hors de la partie 18 (celles de « Tables connues ») et en génère 189 : il écarte les six tables techniques de la partie 17 autres que `password_reset_tokens`, et `controles_livre_cabinet`, supprimée avant d'avoir existé, sans colonnes. Il s'arrête sur toute ligne d'une table qu'il ne sait pas lire, avec son numéro.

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
6. RG-BD-06 · Unicités. Règles `unique`/`exists` : limitées à l'établissement ou à la société, sauf les unicités voulues dans tout le logiciel (SIREN, SIRET réservé, identifiant de connexion, adresse e-mail de connexion d'un propriétaire). En base, ce sont societes\_siren\_unique, sirets\_etablissements\_siret\_reserve, identifiants\_identifiant\_unique et users\_adresse\_de\_connexion ; aucun écran ni aucun message ne les révèle à un tiers, hors les quatre exceptions du protocole de rigueur (`CLAUDE.md`, point 2). Aucune règle d'unicité ne porte, hors de la société qui le déclare, sur le SIREN qu'une société déclare pour son expert-comptable, ni sur le SIREN d'un dossier de cabinet, unique dans le cabinet seulement (S71). Les uuid tirés au hasard et les jetons hachés sont uniques dans toute la base parce qu'ils servent de clé d'accès : ce ne sont pas des unicités métier et ils ne révèlent rien.
7. RG-BD-07 · Rien ne disparaît. Toutes les clés sont en restrictOnDelete ; une société, un établissement et une pièce émise ne se suppriment jamais, une fiche s'archive. Une erreur se corrige par un avoir, une contre-passation, une extourne ou une mention datée. Seuls s'effacent les éléments de la liste fermée des effacements (traces et codes après leur conservation, fichiers d'un brouillon). Une action qui supprime un brouillon supprime ses lignes, puis le brouillon, dans la même transaction. Aucune clé n'est en cascade : chaque module de la maquette retire « ; en cascade » des tables qu'il met en service (écart 4, tranché).
8. RG-BD-08 · Contrôle. Chaque table entre dans `ReglesDIsolation` et dans `php artisan app:verifier-isolation` (contrôles Laravel et SQL), qui tourne chaque nuit, en production comme en développement, doit trouver zéro problème et prévient l'éditeur au moindre problème. Chaque lot qui crée ou change une table la tient à jour (section « Contrôle »).

## Conventions de ce fichier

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

## Index des tables

| Table | Ancien nom | Partie | Niveau | État | Ce qui change, d'où elle vient, ou pourquoi elle disparaît | Étude |
| --- | --- | --- | --- | --- | --- | --- |
| `societes` | `societes` | 1 | Racine | à changer | capital_social en centimes ; regime_tva et option_debits_tva passent dans regimes_tva_societe, datés (S101) ; type_activite prend deux valeurs, entreprise et cabinet ; code d'activité et sa nomenclature, lus au répertoire Sirene | — |
| `regimes_tva_societe` | — | 1 | Société | nouvelle | S101 (régime de TVA daté) ; EF-M01-12 (paramètre fiscal historisé) ; cinq régimes, le rythme de la CA3 à part | — |
| `etablissements` | `magasins` | 1 | Société | à changer | prix_du_devis_de_depannage en centimes ; six activités cochées et « Je vends moi-même ici » ; code d'activité et sa nomenclature ; liste des territoires ; numéro d'enregistrement d'un hébergement ; la garde etablissements_jamais_dans_un_cabinet disparaît (un cabinet a ses établissements) | — |
| `users` | `users` | 1 | Société | à changer | le rôle membre_cabinet remplace collaborateur ; cree_par, acces_redonne_par et statut_change_par deviennent des clés composées vers un compte de la même société ; numero_des_sessions ferme toutes les sessions du compte à sa suspension, à son retrait et à chaque accès redonné | — |
| `doubles_authentifications` | — | 1 | Société | nouvelle | S79 ; RG-DR-02 ; RG-M18-03 | à revoir après l'étude de l'équipe du cabinet |
| `codes_de_secours` | — | 1 | Société | nouvelle | S79 | — |
| `identifiants` | `identifiants` | 1 | Société | existe | — | — |
| `sirets_etablissements` | `sirets_magasins` | 1 | Société | existe | Renommage seul. | — |
| `periodes_activite` | `periodes_activite` | 1 | Établissement | existe | — | — |
| `affectations` | `affectations` | 1 | Société | à changer | nomme_par devient une clé composée vers un compte de la même société ; rôles responsable, vendeur et observateur ; affectation sans rôle d'un membre du cabinet dans un établissement de son cabinet | — |
| `autorisations_affectations` | `autorisations_affectations` | 1 | Dérivée | à changer | ses lignes ne s'effacent plus en cascade avec leur affectation (écart 4, RG-BD-07) | — |
| `autorisations_societe` | `autorisations_societe` | 1 | Société | existe | — | — |
| `referentiel_autorisations_etablissement` | `referentiel_autorisations_magasin` | 1 | Site (globale) | à changer | trois clés s'ajoutent : « Livre de police : inscrire un rachat » (S83), « Charges : déposer mes notes de frais » (S82) et « Articles fabriqués : créer et modifier » ; charges.valider en sort ; libellé, famille et modèles du vendeur et de l'observateur en base | — |
| `referentiel_autorisations_societe` | `referentiel_autorisations_societe` | 1 | Site (globale) | à changer | une clé s'ajoute : « Paie » (S84), que le propriétaire coche pour un administrateur ; le libellé en base | — |
| `demandes_inscription` | `demandes_inscription` | 1 | Site (globale) | existe | — | — |
| `transmissions_propriete` | `transmissions_propriete` | 1 | Société | existe | — | — |
| `sequences_documents` | `sequences_documents` | 1 | Établissement | existe | — | — |
| `journal_audit` | `journal_audit` | 2 | Société | à changer | l'unicité (societe_id, id), que vise traces_audit (RG-BD-02) | — |
| `tetes_journal_audit` | `tetes_journal_audit` | 2 | Société | existe | — | — |
| `traces_audit` | `traces_audit` | 2 | Société | à changer | entree_audit_id devient la clé composée (societe_id, entree_audit_id) vers journal_audit (societe_id, id) (RG-BD-02) | — |
| `verifications_societe` | `verifications_societe` | 2 | Société | existe | — | — |
| `codes_confirmation` | `codes_confirmation` | 2 | Société | à changer | l'unicité d'un code actif se limite à la société : (societe_id, motif) au lieu de (siren, motif), hors de la liste fermée (protocole, point 2) | — |
| `pieces_verification` | `pieces_verification` | 2 | Société | existe | — | à revoir après l'étude des points de loi S10 à S26 |
| `ecarts_sirene` | `ecarts_sirene` | 2 | Société | existe | — | — |
| `changements_fin_exercice` | `changements_fin_exercice` | 2 | Société | existe | — | — |
| `echanges_interfaces` | — | 2 | Société | nouvelle | S111 (journal des échanges de chaque interface, rejoué sans doublon) ; section 30 du cahier | — |
| `cabinets` | `cabinets` | 3 | Cabinet (société du cabinet) | existe | — | à revoir après l'étude de l'équipe du cabinet |
| `dossiers_cabinet` | — | 3 | Cabinet (société du cabinet) | nouvelle | S71 (dossiers par SIREN, liés ou non) ; S126 (états du dossier) ; S74 (coordonnées) ; EF-M01-01, EF-M01-13, EF-M22-01, EF-M24-01 | — |
| `equipes_dossier` | `clients_confies` | 3 | Cabinet (société du cabinet) | à changer | devient l'équipe du dossier : la ligne vise le dossier (lié ou non) et porte le rôle de la personne sur ce dossier, au lieu du lien | à revoir après l'étude de l'équipe du cabinet |
| `invitations_cabinet` | `invitations_cabinet` | 3 | Cabinet (société du cabinet) | à changer | vise le dossier et porte le type d'activité choisi par le cabinet (S72) ; une invitation ouverte au plus par cabinet et par SIREN (S42), déjà en base | à revoir après l'étude des types d'activité |
| `liens_cabinet` | `liens_cabinet` | 3 | Lien (société cliente) | existe | — | — |
| `autorisations_cabinet` | `autorisations_cabinet` | 3 | Lien (société cliente) | à changer | la clé autorisation vise referentiel_autorisations_cabinet (huit clés) ; les gardes des paires et des autorisations permises disparaissent, la clé étrangère refuse toute autre valeur | — |
| `referentiel_autorisations_cabinet` | — | 3 | Site (globale) | nouvelle | Décision du 7 décembre 2026 (huit cases) ; RG-M18-07 ; S70 | — |
| `partages_dossier` | — | 3 | Lien (société cliente) | nouvelle | S73 (deux jeux d'autorisations du client) ; EF-M18-02 ; section 4.2 du cahier | — |
| `referentiel_partages_dossier` | — | 3 | Site (globale) | nouvelle | S73 | — |
| `etablissements_cabinet` | `magasins_cabinet` | 3 | Lien (société cliente) | existe | Renommage seul. | — |
| `comptes_expert_comptable` | `comptes_expert_comptable` | 3 | Lien (société cliente) | existe | — | — |
| `suivis_pieces_cabinet` | — | 4 | Lien et établissement (société cliente) | nouvelle | EF-M18-18 ; S41 ; S130 ; cahier, partie 3 de la version du 6 décembre 2026 | — |
| `questions_pieces` | — | 4 | Lien (société cliente) | nouvelle | EF-M18-04 ; EF-M18-18 ; S78 ; cahier, partie 3 de la version du 6 décembre 2026 | — |
| `clients` | `clients` | 5 | Établissement | existe | — | — |
| `fournisseurs` | `fournisseurs` | 5 | Société | à changer | la garde des établissements ouverts à l'expert-comptable disparaît ; fournisseurs_jamais_ecrits_par_un_comptable refuse toute écriture d'un compte d'un cabinet ou d'un expert-comptable déclaré (RG-M18-07) | — |
| `produits` | `produits` | 5 | Établissement | à changer | montants en centimes, coût moyen en dix-millièmes d'euro (S149), taux en centièmes de point ; origine, objet racheté et régime de TVA (cahier, partie 4 du 6 décembre 2026 ; S85, S51) | à revoir après l'étude des points de loi S10 à S26 ; à revoir après l'étude des types d'activité |
| `services` | `services` | 5 | Établissement | à changer | prix en centimes, taux en centièmes de point | — |
| `consultations_vies` | `consultations_vies` | 5 | Établissement | existe | — | — |
| `postes_reconnus` | `postes_reconnus` | 6 | Établissement | existe | — | — |
| `clotures_caisse` | `clotures_caisse` | 6 | Établissement | à changer | totaux en centimes | — |
| `clotures_caisse_personnelles` | `clotures_caisse_personnelles` | 6 | Établissement | à changer | montants en centimes ; les rachats payés en espèces sortent de la caisse et se comptent à la fermeture (Q4 A) | — |
| `clotures_caisse_personnelles_factures` | `clotures_caisse_personnelles_factures` | 6 | Établissement | existe | — | — |
| `clotures_caisse_personnelles_paiements` | `clotures_caisse_personnelles_paiements` | 6 | Établissement | existe | — | — |
| `clotures_caisse_personnelles_rachats` | — | 6 | Établissement | nouvelle | Q4 A (réponse de l'éditeur du 7 décembre 2026) | — |
| `clotures_periodes` | — | 6 | Établissement | nouvelle | Règle de la caisse (clôtures mensuelle et de l'exercice) ; S147 ; feuille de route, étape 3 | — |
| `archives_fiscales` | — | 6 | Établissement | nouvelle | Règle de la caisse (archive signée) ; S147 ; feuille de route, étape 3 | — |
| `devis` | `devis` | 6 | Établissement | à changer | montants en centimes, dont le prix du devis de dépannage | — |
| `lignes_devis` | `lignes_devis` | 6 | Établissement | à changer | montants en centimes, taux et remise en centièmes de point | — |
| `factures` | `factures` | 6 | Établissement | à changer | totaux en centimes | à revoir après l'étude des types d'activité |
| `lignes_facture` | `lignes_facture` | 6 | Établissement | à changer | montants en centimes, taux et remise en centièmes de point ; la ligne sur la marge garde sa marge, sa TVA et son taux (cahier, partie 4 du 6 décembre 2026 ; S10) | à revoir après l'étude des points de loi S10 à S26 |
| `preuves_operation` | `preuves_operation` | 6 | Établissement | existe | — | — |
| `bordereaux_detaxe` | `bordereaux_detaxe` | 6 | Établissement | existe | — | — |
| `visas_detaxe` | `visas_detaxe` | 6 | Établissement | existe | — | — |
| `recus_paiement` | `recus_paiement` | 6 | Établissement | existe | — | — |
| `paiements` | `paiements` | 6 | Établissement | à changer | montant en centimes | à revoir après l'étude des points de loi S10 à S26 |
| `paiement_allocations` | `paiement_allocations` | 6 | Établissement | à changer | montant en centimes | — |
| `lignes_recu_paiement` | `lignes_recu_paiement` | 6 | Établissement | à changer | montants en centimes | — |
| `avoirs` | `avoirs` | 6 | Établissement | à changer | totaux en centimes | — |
| `lignes_avoir` | `lignes_avoir` | 6 | Établissement | à changer | montants en centimes, taux et remise en centièmes de point ; un avoir rend la marge de sa ligne (S10) | à revoir après l'étude des points de loi S10 à S26 |
| `avoir_allocations` | `avoir_allocations` | 6 | Établissement | à changer | montant en centimes | — |
| `paniers_caisse` | `paniers_caisse` | 6 | Établissement | existe | — | — |
| `envois_documents` | `envois_documents` | 6 | Établissement | à changer | l'unicité d'une relance se limite à l'établissement (protocole, point 2) | — |
| `tetes_registre_fiscal` | `tetes_registre_fiscal` | 6 | Établissement | existe | — | — |
| `enregistrements_fiscaux` | `enregistrements_fiscaux` | 6 | Établissement | existe | — | à revoir après l'étude des points de loi S10 à S26 |
| `traces_evenements` | `traces_evenements` | 6 | Établissement | existe | — | — |
| `actions_traitees` | `actions_traitees` | 6 | Établissement | existe | — | — |
| `liens_des_devis` | `liens_des_devis` | 6 | Établissement | existe | — | — |
| `reponses_des_devis` | `reponses_des_devis` | 6 | Établissement | existe | — | — |
| `factures_achat` | `factures_achat` | 7 | Établissement | à changer | totaux en centimes, escompte en centièmes de point ; la facture du livre naît validée, sans fournisseur, avec son rachat (S48, S85) ; nouvelle garde d'auteur | à revoir après l'étude des types d'activité |
| `lignes_achat` | `lignes_achat` | 7 | Établissement | à changer | montants en centimes, taux et remise en centièmes de point ; une ligne est un produit, un lot d'occasion ou un objet du livre (cahier, partie 4 du 6 décembre 2026) | — |
| `avoirs_fournisseur` | `avoirs_fournisseur` | 7 | Établissement | à changer | totaux en centimes ; nouvelle garde d'auteur | — |
| `lignes_avoir_fournisseur` | `lignes_avoir_fournisseur` | 7 | Établissement | à changer | montants en centimes, taux et remise en centièmes de point | — |
| `taux_factures_achat` | `taux_factures_achat` | 7 | Établissement | à changer | montants en centimes, taux en centièmes de point | — |
| `taux_avoirs_fournisseur` | `taux_avoirs_fournisseur` | 7 | Établissement | à changer | montants en centimes, taux en centièmes de point | — |
| `pieces_fournisseur` | `pieces_fournisseur` | 7 | Établissement | à changer | nouvelle garde d'auteur | à revoir après l'étude des points de loi S10 à S26 |
| `inventaires_ouverture` | `inventaires_ouverture` | 7 | Établissement | à changer | valeur en centimes ; nouvelle garde d'auteur | — |
| `lignes_inventaire_ouverture` | `lignes_inventaire_ouverture` | 7 | Établissement | à changer | coût en dix-millièmes d'euro, valeur en centimes ; une ligne peut être un objet d'occasion au régime de la marge (S50) | à revoir après l'étude des points de loi S10 à S26 |
| `mouvements_stock` | `mouvements_stock` | 7 | Établissement | à changer | coût en dix-millièmes d'euro ; une seule entrée par objet du livre (RG-OCC-01) ; nouvelle garde d'auteur | — |
| `declarations_prealables` | — | 8 | Société | nouvelle | Cahier, section 4.7 et partie 4 du 6 décembre 2026 ; code pénal, art. R. 321-1 | — |
| `pieces_declaration_prealable` | — | 8 | Société | nouvelle | Cahier, partie 4 du 6 décembre 2026 ; S114 | à revoir après l'étude des points de loi S10 à S26 |
| `livres_police` | — | 8 | Établissement | nouvelle | Cahier, section 4.7 et partie 4 du 6 décembre 2026 ; S83, S87 | à revoir après l'étude des types d'activité |
| `rachats` | — | 8 | Établissement | nouvelle | Cahier, section 4.7 et partie 4 du 6 décembre 2026 ; S48, S85, S86, S123, S151 ; Q4 A | à revoir après l'étude des points de loi S10 à S26 |
| `objets_rachetes` | — | 8 | Établissement | nouvelle | Cahier, section 4.7 et partie 4 du 6 décembre 2026 ; S24, S152 | à revoir après l'étude des points de loi S10 à S26 |
| `mentions_rachat` | — | 8 | Établissement | nouvelle | Cahier, section 4.7 et partie 4 du 6 décembre 2026 ; S47 | — |
| `pieces_rachat` | — | 8 | Établissement | nouvelle | Cahier, section 4.7 et partie 4 du 6 décembre 2026 ; S21, S22, S114 | à revoir après l'étude des points de loi S10 à S26 |
| `presentations_livre` | — | 8 | Établissement | nouvelle | Cahier, section 4.7 et partie 4 du 6 décembre 2026 | — |
| `controles_livre_cabinet` | — | 8 | Lien et établissement (société cliente) | supprimée | Table du cahier du 6 décembre 2026, jamais créée. Le bouton « Marquer contrôlé » devient l'état « Traitée » de suivis_pieces_cabinet, et le cabinet ne lit plus le livre (S130, décision du 7 décembre 2026). | — |
| `connexions_pdp` | `mandats_pdp` | 9 | Société | à changer | une connexion par société, faite par son propriétaire, au lieu d'un mandat par établissement (règle de la facture électronique) ; les adresses de réception passent dans adresses_reception_pdp | — |
| `adresses_reception_pdp` | — | 9 | Établissement | nouvelle | Règle de la facture électronique (une adresse SIREN_SIRET par établissement) | — |
| `transmissions_pdp` | `transmissions_pdp` | 9 | Établissement | à changer | l'unicité de l'identifiant donné par la plateforme se limite à l'établissement (protocole, point 2) ; unique (etablissement_id, id) pour ses événements | — |
| `evenements_transmission_pdp` | `evenements_transmission_pdp` | 9 | Dérivée | existe | — | — |
| `types_de_charge_de_la_societe` | `types_de_charge_de_la_societe` | 10 | Société | existe | — | — |
| `charges` | `charges` | 10 | Société | à changer | une correction d'une charge validée garde la charge et sa pièce, et crée une extourne et une charge nouvelle liées à elle, avec le motif (S94) | — |
| `lignes_de_charge` | `lignes_de_charge` | 10 | Société | existe | — | — |
| `pieces_de_charge` | `pieces_de_charge` | 10 | Société | existe | — | à revoir après l'étude des points de loi S10 à S26 |
| `credits_de_tva` | `credits_de_tva` | 10 | Société | existe | — | — |
| `remboursements_credit_tva` | — | 10 | Société | nouvelle | S100 ; EF-M08-14 | — |
| `connexions_bancaires` | — | 11 | Société | nouvelle | Section 4.2 du cahier (une seule connexion bancaire) ; EF-M05-01 ; S73, S116 | — |
| `comptes_bancaires_societe` | — | 11 | Société | nouvelle | Section 4.2 du cahier ; EF-M05-11 | — |
| `operations_bancaires` | — | 11 | Société | nouvelle | Section 4.2 du cahier ; EF-M05-01, EF-M05-02 | — |
| `preferences_tableau_de_bord` | `preferences_tableau_de_bord` | 12 | Société | à changer | les écrans cabinet et expert_comptable disparaissent de la liste (Q3 B) | — |
| `actions_traitees_de_la_societe` | `actions_traitees_de_la_societe` | 12 | Société | existe | — | — |
| `telechargements_documents` | `telechargements_documents` | 12 | Société | à changer | un téléchargement demandé par le cabinet lié ou l'expert-comptable déclaré vise son lien et passe par la case « téléchargement par période » ; origine ventes_et_achats pour le ZIP du mois (S59) | — |
| `notifications` | `notifications` | 12 | Dérivée | existe | — | — |
| `password_reset_tokens` | `password_reset_tokens` | 17 | Technique | existe | — | — |
| `sessions` | `sessions` | 17 | Technique | existe | — | — |
| `cache` | `cache` | 17 | Technique | existe | — | — |
| `cache_locks` | `cache_locks` | 17 | Technique | existe | — | — |
| `jobs` | `jobs` | 17 | Technique | existe | — | — |
| `job_batches` | `job_batches` | 17 | Technique | existe | — | — |
| `failed_jobs` | `failed_jobs` | 17 | Technique | existe | — | — |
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
| `exercices_dossier` | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M01-06 ; EF-M12-07 | — |
| `parametres_fiscaux_dossier` | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M01-02, EF-M01-03, EF-M01-04, EF-M01-12 | — |
| `lettres_mission` | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M17-01 ; EF-M01-15 ; EF-M01-17 ; EF-M18-09 | — |
| `missions_dossier` | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M01-09 ; EF-M23-03 | — |
| `vigilances_lcbft` | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M01-10 ; EF-M17-07 ; RG-M18-05 | — |
| `beneficiaires_effectifs` | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M01-10 ; EF-M20-05 | — |
| `comptes_bancaires_dossier` | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M01-11 ; EF-M05-01 ; EF-M05-11 ; section 4.2 | — |
| `comptes_dossier` | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M02-01 ; EF-M02-02 | — |
| `tiers_dossier` | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M02-03 | — |
| `journaux_dossier` | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M02-04 | — |
| `periodes_comptables` | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M02-08 ; EF-M02-10 | — |
| `ecritures` | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M02-05, EF-M02-06, EF-M02-07, EF-M02-09 ; EF-M04 ; EF-M10-06 | — |
| `lignes_ecriture` | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M04-01 à EF-M04-12 | — |
| `lettrages` | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M06-01 à EF-M06-06 ; EF-M06-10 ; RG-M06-02 | — |
| `lignes_lettrage` | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M06-01 à EF-M06-03 | — |
| `pieces_dossier` | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M03-01, EF-M03-02, EF-M03-03, EF-M03-10, EF-M03-11 ; S90 ; RG-LI-03, RG-LI-05 | à revoir après l'étude des points de loi S10 à S26 |
| `propositions_ecriture` | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M03-04 ; EF-M03-06 ; EF-M03-08 | — |
| `regles_affectation` | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M03-05 ; EF-M05-03, EF-M05-04, EF-M05-05 | — |
| `modeles_ecriture` | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M04-07 ; EF-M01-07 | — |
| `imports_ecritures` | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M04-10 ; EF-M13-03 ; section 32 | — |
| `releves_bancaires` | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M05-02 | — |
| `operations_bancaires_dossier` | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M05-01 à EF-M05-08 ; section 4.2 | — |
| `rapprochements_bancaires` | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M05-09 ; EF-M05-10 | — |
| `declarations_fiscales` | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M08 ; EF-M14 ; EF-M18-15 ; EF-M25 ; S80, S98 | — |
| `valeurs_declaration` | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M08-01 ; EF-M14-02 ; EF-M25-02 ; S16 | — |
| `transmissions_edi` | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M08-07 ; EF-M14-06 ; EF-M25-03 | — |
| `echeances_dossier` | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M01-16 ; EF-M08-09 ; EF-M16-01 ; EF-M17-03 | — |
| `immobilisations` | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M09-01 à EF-M09-12 | — |
| `annuites_amortissement` | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M09-02 ; EF-M09-04 ; EF-M09-09 | — |
| `travaux_inventaire` | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M10-01 à EF-M10-10 | — |
| `cycles_revision` | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M11-01 | — |
| `revisions_cycle` | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M11-02 ; EF-M11-08 ; EF-M11-09 ; EF-M11-13 | — |
| `controles_revision` | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M11-03 ; EF-M11-04 ; EF-M11-10 | — |
| `visas_revision` | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M11-07 | à revoir après l'étude de l'équipe du cabinet |
| `feuilles_travail` | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M11-05 ; EF-M11-11 ; EF-M11-12 ; RG-M18-05 | — |
| `points_en_suspens` | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M11-06 | — |
| `clotures_exercice_dossier` | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M12-01 à EF-M12-08 | à revoir après l'étude de l'équipe du cabinet |
| `fec_generes` | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M13-01 à EF-M13-07 | — |
| `correspondances_liasse_cabinet` | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M14-01 | — |
| `plaquettes` | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M15-01 à EF-M15-08 | — |
| `attestations` | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M15-04 ; EF-M23-01 à EF-M23-06 | à revoir après l'étude de l'équipe du cabinet |
| `temps_passes` | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M17-04 ; section 4.2 | — |
| `honoraires_dossier` | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M17-05 ; EF-M17-06 | — |
| `taches_dossier` | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M17-08 | — |
| `signatures_electroniques` | — | 13 | Cabinet (société du cabinet) | nouvelle | EF-M18-09 ; EF-M20-09 ; S116 | — |
| `pieces_deposees` | — | 14 | Lien (société cliente) | nouvelle | EF-M18-05 ; EF-M18-13 ; RG-M18-06 ; RG-LI-03, RG-LI-05, RG-LI-10 ; S114 | à revoir après l'étude des points de loi S10 à S26 |
| `documents_remis` | — | 14 | Lien (société cliente) | nouvelle | S40 ; RG-LI-07 ; EF-M15-07 ; EF-M18-06 ; EF-M25-04 | — |
| `questions_dossier` | — | 14 | Cabinet (société du cabinet) | nouvelle | EF-M03-09 ; EF-M05-07 ; EF-M11-06 ; EF-M18-04 ; RG-M18-02 | — |
| `demandes_documents` | — | 14 | Cabinet (société du cabinet) | nouvelle | RG-M18-06 ; EF-M18-13 ; EF-M03-07 ; S115 | — |
| `fils_messages` | — | 14 | Cabinet (société du cabinet) | nouvelle | EF-M18-10 ; S163 | — |
| `messages` | — | 14 | Cabinet (société du cabinet) | nouvelle | EF-M18-10 ; S115 ; S163 | — |
| `salaries` | — | 15 | Cabinet (société du cabinet) | nouvelle | EF-M19-01 ; RG-DR-09 ; S84 | à revoir après l'étude de l'équipe du cabinet |
| `contrats_travail` | — | 15 | Cabinet (société du cabinet) | nouvelle | EF-M19-01 ; EF-M19-08 ; EF-M19-09 | — |
| `variables_paie` | — | 15 | Lien (société cliente) | nouvelle | EF-M19-04 ; S84 | — |
| `bulletins_paie` | — | 15 | Cabinet (société du cabinet) | nouvelle | EF-M19-02 ; EF-M19-05 ; EF-M19-10 ; EF-M19-12 | — |
| `lignes_bulletin` | — | 15 | Cabinet (société du cabinet) | nouvelle | EF-M19-02 ; EF-M19-03 | — |
| `declarations_sociales` | — | 15 | Cabinet (société du cabinet) | nouvelle | EF-M19-06 ; EF-M19-07 ; EF-M19-08 | — |
| `associes` | — | 15 | Cabinet (société du cabinet) | nouvelle | EF-M20-01 ; EF-M20-04 | — |
| `operations_juridiques` | — | 15 | Cabinet (société du cabinet) | nouvelle | EF-M16 ; EF-M20-01 à EF-M20-11 | — |
| `registres_juridiques` | — | 15 | Cabinet (société du cabinet) | nouvelle | EF-M20-08 ; EF-M19-08 | — |
| `mouvements_titres` | — | 15 | Cabinet (société du cabinet) | nouvelle | EF-M20-04 ; EF-M20-08 | — |
| `formalites` | — | 15 | Cabinet (société du cabinet) | nouvelle | EF-M20-07 ; EF-M16-05 | — |
| `travaux_conseil` | — | 15 | Cabinet (société du cabinet) | nouvelle | EF-M21-01 à EF-M21-10 ; EF-M15-09 | — |
| `foyers_fiscaux` | — | 15 | Cabinet (société du cabinet) | nouvelle | EF-M22-01 ; S84 ; RG-DR-09 | — |
| `membres_foyer` | — | 15 | Cabinet (société du cabinet) | nouvelle | EF-M22-01 | — |
| `revenus_foyer` | — | 15 | Cabinet (société du cabinet) | nouvelle | EF-M22-02 à EF-M22-10 | — |
| `chronologies_controle` | — | 15 | Cabinet (société du cabinet) | nouvelle | EF-M23-02 ; EF-M23-07 | — |
| `biens_immobiliers` | — | 15 | Cabinet (société du cabinet) | nouvelle | EF-M24-03 ; EF-M22-04 ; EF-M22-05 | — |
| `quotes_parts` | — | 15 | Cabinet (société du cabinet) | nouvelle | EF-M24-03 | — |
| `fonds_dedies` | — | 15 | Cabinet (société du cabinet) | nouvelle | EF-M24-04 | — |
| `perimetres_consolidation` | — | 15 | Cabinet (société du cabinet) | nouvelle | EF-M24-06 | — |
| `pcg_comptes` | — | 16 | Site (globale) | nouvelle | EF-M02-01 ; EF-M02-02 | — |
| `formulaires_fiscaux` | — | 16 | Site (globale) | nouvelle | EF-M14-09 ; EF-M08 | — |
| `cases_formulaires` | — | 16 | Site (globale) | nouvelle | EF-M14-01 ; EF-M14-09 | — |
| `correspondances_liasse` | — | 16 | Site (globale) | nouvelle | EF-M14-01 | — |
| `parametres_paie` | — | 16 | Site (globale) | nouvelle | EF-M19-03 | — |
| `conventions_collectives` | — | 16 | Site (globale) | nouvelle | EF-M19-03 | — |
| `versions_des_regles` | — | 16 | Site (globale) | nouvelle | S106 | — |
| `taux_tva_territoires` | — | 16 | Site (globale) | nouvelle | S13 | à revoir après l'étude des points de loi S10 à S26 |

## Partie 1 · Socle : sociétés, établissements, comptes

La société est la racine, de type entreprise ou cabinet ; ses établissements (un SIRET chacun) portent ses ventes, sa caisse et son stock, chacun avec son territoire et les activités qu'il coche ; chaque compte appartient pour toujours à une seule société. Le régime de TVA devient daté (S101) et la double authentification s'ajoute (S79).

| Table | Niveau | État | Rôle |
| --- | --- | --- | --- |
| `societes` | Racine | à changer | capital_social en centimes ; regime_tva et option_debits_tva passent dans regimes_tva_societe, datés (S101) ; type_activite prend deux valeurs, entreprise et cabinet ; code d'activité et sa nomenclature, lus au répertoire Sirene |
| `regimes_tva_societe` | Société | nouvelle | Le régime de TVA de la société, le rythme de sa CA3 et l'option pour les débits, chaque changement daté, en ajout seul. |
| `etablissements` | Société | à changer | prix_du_devis_de_depannage en centimes ; six activités cochées et « Je vends moi-même ici » ; code d'activité et sa nomenclature ; liste des territoires ; numéro d'enregistrement d'un hébergement ; la garde etablissements_jamais_dans_un_cabinet disparaît (un cabinet a ses établissements) |
| `users` | Société | à changer | le rôle membre_cabinet remplace collaborateur ; cree_par, acces_redonne_par et statut_change_par deviennent des clés composées vers un compte de la même société ; numero_des_sessions ferme toutes les sessions du compte à sa suspension, à son retrait et à chaque accès redonné |
| `doubles_authentifications` | Société | nouvelle | Le secret de l'application d'authentification d'un compte (codes à six chiffres). |
| `codes_de_secours` | Société | nouvelle | Les codes de secours de la double authentification, hachés, chacun utilisable une fois. |
| `identifiants` | Société | existe | Identifiant · BelongsToSociete |
| `sirets_etablissements` | Société | existe | SiretEtablissement, sans scope (lu par la vérification des SIRET) |
| `periodes_activite` | Établissement | existe | PeriodeActivite, sans scope (lue par les clôtures, établissement explicite) |
| `affectations` | Société | à changer | nomme_par devient une clé composée vers un compte de la même société ; rôles responsable, vendeur et observateur ; affectation sans rôle d'un membre du cabinet dans un établissement de son cabinet |
| `autorisations_affectations` | Dérivée | à changer | ses lignes ne s'effacent plus en cascade avec leur affectation (écart 4, RG-BD-07) |
| `autorisations_societe` | Société | existe | aucun : lue par User, société explicite |
| `referentiel_autorisations_etablissement` | Site (globale) | à changer | trois clés s'ajoutent : « Livre de police : inscrire un rachat » (S83), « Charges : déposer mes notes de frais » (S82) et « Articles fabriqués : créer et modifier » ; charges.valider en sort ; libellé, famille et modèles du vendeur et de l'observateur en base |
| `referentiel_autorisations_societe` | Site (globale) | à changer | une clé s'ajoute : « Paie » (S84), que le propriétaire coche pour un administrateur ; le libellé en base |
| `demandes_inscription` | Site (globale) | existe | DemandeInscription, sans scope (avant toute société) |
| `transmissions_propriete` | Société | existe | TransmissionPropriete · BelongsToSociete |
| `sequences_documents` | Établissement | existe | SequenceDocument, sans scope (verrou de numérotation, établissement explicite) |

### `societes`

- Ancien nom : `societes`
- Niveau : Racine · portée `RACINE`
- Modèle et scope : Societe, sans scope (racine)
- État : à changer : capital_social en centimes ; regime_tva et option_debits_tva passent dans regimes_tva_societe, datés (S101) ; type_activite prend deux valeurs, entreprise et cabinet ; code d'activité et sa nomenclature, lus au répertoire Sirene

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique |
| `siren` | varchar(9) | non | — |  |
| `type_activite` | varchar(20) | non | — | entreprise ou cabinet (cabinet d'expertise comptable), choisi à l'inscription, définitif |
| `code_activite` | varchar(6) | oui | — | code d'activité de la société, tel que le répertoire Sirene le donne |
| `nomenclature_activite` | varchar(10) | oui | — | nomenclature du code : naf_rev2 (NAF rév. 2) ou naf_2025 (NAF 2025) |
| `raison_sociale` | varchar(200) | oui | — |  |
| `forme_juridique` | varchar(30) | oui | — |  |
| `forme_juridique_autre` | varchar(100) | oui | — |  |
| `societe_commerciale` | boolean | oui | — |  |
| `categorie_juridique_insee` | varchar(4) | oui | — |  |
| `capital_social` | bigint | oui | — | centimes ; était decimal(14,2) |
| `capital_variable` | boolean | non | false |  |
| `immatriculation` | varchar(100) | oui | — |  |
| `numero_tva` | varchar(20) | oui | — |  |
| `siege_adresse` | varchar(255) | oui | — |  |
| `siege_complement_adresse` | varchar(255) | oui | — |  |
| `siege_code_postal` | varchar(10) | oui | — |  |
| `siege_ville` | varchar(100) | oui | — |  |
| `representant_legal` | varchar(255) | oui | — |  |
| `assurance_assureur` | varchar(200) | oui | — |  |
| `assurance_adresse` | varchar(300) | oui | — |  |
| `assurance_contrat` | varchar(100) | oui | — |  |
| `assurance_couverture` | varchar(200) | oui | — |  |
| `mois_fin_exercice` | smallint | non | 12 |  |
| `types_de_charge_habituels` | jsonb | non | ["loyer","electricite"] |  |
| `membre_assujetti_unique` | boolean | non | false |  |
| `statut` | varchar(20) | non | active |  |
| `validee_le` | timestamptz | oui | — |  |
| `close_le` | timestamptz | oui | — |  |
| `motif_cloture` | varchar(30) | oui | — |  |
| `verification_conservee_jusqu_au` | timestamptz | oui | — |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités :
  - (uuid)
  - societes_siren_unique : (siren) où close_le IS NULL AND statut <> 'revoquee'
- Clés étrangères : aucune
- Contraintes :
  - `societes_types_de_charge_habituels_liste` : `jsonb_typeof(types_de_charge_habituels) = 'array'`
  - `societes_code_activite_et_nomenclature` : `num_nonnulls(code_activite, nomenclature_activite) <> 1 AND (nomenclature_activite IS NULL OR nomenclature_activite IN ('naf_rev2', 'naf_2025'))`
  - `societes_statut_connu` : `statut IN ('active', 'suspendue', 'resiliee', 'revoquee')`
- Déclencheurs :
  - `societes_sans_suppression_delete`
  - `societes_sans_suppression_truncate`
  - `societes_type_d_activite_connu_et_fixe`
  - `societes_verification_conservee_jusqu_au_figee`
- Ce que font ses déclencheurs :
  - `societes_type_d_activite_connu_et_fixe` : refuse un type hors de cette liste (entreprise, cabinet) et tout changement du type, d'aucun type vers aucun autre.
  - `societes_verification_conservee_jusqu_au_figee` : la date ne se pose que sur une société révoquée ou résiliée (statut revoquee ou resiliee), puis ne change ni ne s'efface plus.
- societes_siren_unique est l'unicité « SIREN » de la liste fermée (RG-BD-06) : une inscription close ou une société révoquée libère son SIREN.
- Le code d'activité ne bloque que le cabinet d'expertise comptable (69.20Y ou 69.20Z), que l'inscription contrôle avant tout courrier (module 2), jamais la base : une revérification au répertoire Sirene le met à jour sans rien bloquer.
- Les gardes garde_regime_tva_* lisent le régime en vigueur à la date de l'opération dans regimes_tva_societe, plus dans societes.

### `regimes_tva_societe`

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : RegimeTvaSociete · BelongsToSociete
- État : nouvelle
- Source : S101 (régime de TVA daté) ; EF-M01-12 (paramètre fiscal historisé) ; `societe-et-etablissements.md`, « Identité et réglages communs » (cinq régimes, le rythme de la CA3 à part)
- Rôle : Le régime de TVA de la société, le rythme de sa CA3 et l'option pour les débits, chaque changement daté, en ajout seul.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société de la ligne |
| `regime` | varchar(40) | non | — | reel_normal, franchise_en_base, simplifie_agricole, remboursement_forfaitaire_agricole ou activite_exoneree |
| `rythme_ca3` | varchar(12) | oui | — | mensuel ou trimestriel, au réel normal seulement, choisi sans valeur par défaut |
| `option_debits` | boolean | non | false | option pour les débits (services), au réel normal ou au régime simplifié agricole |
| `date_effet` | date | non | — | premier jour de son calendrier où la ligne s'applique |
| `motif` | varchar(255) | oui | — | pourquoi il change (choix, passage d'office rappelé, seuil) |
| `saisi_par` | bigint | non | — | compte qui l'a saisi : le propriétaire, ou un administrateur autorisé à régler les paramètres de la société |
| `saisi_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités :
  - (societe_id, id)
  - (societe_id, date_effet)
- Clés étrangères :
  - societe_id → societes (id)
  - (societe_id, saisi_par) → users (societe_id, id)
- Contraintes :
  - `regimes_tva_societe_regime_connu` : `regime IN ('reel_normal', 'franchise_en_base', 'simplifie_agricole', 'remboursement_forfaitaire_agricole', 'activite_exoneree')`
  - `regimes_tva_societe_rythme_du_reel` : `(regime = 'reel_normal' AND rythme_ca3 IS NOT NULL AND rythme_ca3 IN ('mensuel', 'trimestriel')) OR (regime <> 'reel_normal' AND rythme_ca3 IS NULL)`
  - `regimes_tva_societe_debits_au_reel` : `NOT option_debits OR regime IN ('reel_normal', 'simplifie_agricole')`
- Déclencheurs :
  - `regimes_tva_societe_ajout_seul_delete`
  - `regimes_tva_societe_ajout_seul_truncate`
  - `regimes_tva_societe_ajout_seul_update`
- Chaque changement du régime, du rythme de la CA3 ou de l'option pour les débits ajoute une ligne datée qui recopie les deux autres réglages ; une fois choisi, le régime ne redevient jamais vide.
- Le remboursement forfaitaire agricole se traite comme la franchise en base, sauf sa page TVA (module 10) ; le régime simplifié d'imposition, supprimé au 01/01/2027, n'a aucune valeur.
- La TVA à payer, la chaîne du report et le crédit de départ lisent le régime en vigueur pour chaque période (S101).
- Aucune opération commerciale réelle d'un établissement d'un territoire de la TVA tant qu'aucune ligne n'existe pour la société : les gardes garde_regime_tva_* le vérifient. Une société dont aucun établissement n'est dans un territoire de la TVA n'en choisit pas.

### `etablissements`

- Ancien nom : `magasins`
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : Etablissement · BelongsToSociete (sans scope dans le panneau de l'établissement, qui le choisit par son uuid)
- État : à changer : prix_du_devis_de_depannage en centimes ; six activités cochées et « Je vends moi-même ici » ; code d'activité et sa nomenclature ; liste des territoires ; numéro d'enregistrement d'un hébergement ; la garde etablissements_jamais_dans_un_cabinet disparaît (un cabinet a ses établissements)

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique |
| `societe_id` | bigint | non | — |  |
| `nom` | varchar(150) | non | — |  |
| `code` | varchar(10) | non | — |  |
| `siret` | varchar(14) | non | — |  |
| `etablissement_verifie_le` | timestamptz | oui | — | instant de la lecture du SIRET, actif, au répertoire Sirene, posé à la création |
| `adresse` | varchar(255) | oui | — |  |
| `complement_adresse` | varchar(255) | oui | — |  |
| `code_postal` | varchar(10) | oui | — |  |
| `ville` | varchar(100) | oui | — |  |
| `code_commune` | varchar(5) | oui | — | code officiel géographique de la commune, tel que le répertoire Sirene le donne (2A et 2B pour la Corse) ; il fixe le territoire |
| `diffusion_partielle` | boolean | non | false | établissement en diffusion partielle au répertoire Sirene, tel que le répertoire le donne : le répertoire n'en diffuse ni l'enseigne, ni la voie, ni le complément, ni le code postal, seulement la commune et le code d'activité ; sa voie et son complément se tapent à la création, sa commune et sa ville venant du répertoire, et son adresse, son complément, son code postal, sa commune et sa ville se modifient ensuite, dans son territoire |
| `pays` | varchar(2) | non | FR |  |
| `territoire` | varchar(30) | oui | — | fixé par le premier contrôle concluant au répertoire Sirene, lu à la commune ; territoires de la TVA : metropole, corse, guadeloupe, martinique, reunion ; hors des territoires de la TVA : guyane, mayotte, saint_martin, saint_barthelemy, saint_pierre_et_miquelon |
| `code_activite` | varchar(6) | oui | — | code d'activité de l'établissement, tel que le répertoire Sirene le donne ; il propose les activités à la création |
| `nomenclature_activite` | varchar(10) | oui | — | naf_rev2 ou naf_2025 |
| `revente_articles` | boolean | non | false | activité « Revente d'articles » |
| `objets_occasion` | boolean | non | false | activité « Objets d'occasion », qui exige « Revente d'articles » |
| `restauration` | boolean | non | false | activité « Restauration » |
| `hebergement` | boolean | non | false | activité « Hébergement » |
| `chantiers` | boolean | non | false | activité « Chantiers » |
| `location` | boolean | non | false | activité « Location » |
| `proprietaire_vend` | boolean | non | false | « Je vends moi-même ici », cochée par le propriétaire seul : elle lui donne dans cet établissement les autorisations de vente et une caisse personnelle |
| `numero_enregistrement_hebergeur` | char(13) | oui | — | numéro d'enregistrement à 13 chiffres d'un meublé de tourisme ou d'une chambre d'hôtes (Saint-Barthélemy, Saint-Pierre-et-Miquelon) |
| `email` | varchar(150) | oui | — |  |
| `telephone` | varchar(30) | oui | — |  |
| `references_acheteur` | json | oui | — |  |
| `est_etablissement_principal` | boolean | non | false | vue de la société : dit quel est l'établissement principal, donc qu'il en existe d'autres ; ne sort qu'au propriétaire et à l'administrateur de tous les établissements, vide pour tout autre compte |
| `statut` | varchar(20) | non | actif |  |
| `motif_fermeture` | varchar(30) | oui | — |  |
| `suspendu_le` | timestamptz | oui | — |  |
| `siret_libere_le` | timestamptz | oui | — |  |
| `prix_vente_automatique` | boolean | non | false |  |
| `bareme_prix_vente` | json | non | — |  |
| `relances_automatiques` | boolean | non | false |  |
| `delais_relance` | json | non | — |  |
| `relancer_aussi_les_particuliers` | boolean | non | false |  |
| `delai_paiement_jours` | smallint | non | 30 |  |
| `mention_penalites_retard` | varchar(500) | non | — |  |
| `mention_indemnite_recouvrement` | varchar(500) | non | — |  |
| `mention_escompte` | varchar(500) | non | — |  |
| `depannage_a_domicile` | boolean | non | false |  |
| `prix_du_devis_de_depannage` | bigint | oui | — | centimes ; était decimal(10,2) |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités :
  - (uuid)
  - (societe_id, code)
  - (societe_id, id)
  - etablissements_un_principal_par_societe : (societe_id) où est_etablissement_principal
  - etablissements_siret_par_societe : (societe_id, siret) où siret_libere_le IS NULL
- Clés étrangères :
  - societe_id → societes (id)
- Contraintes :
  - `etablissements_prix_du_devis_de_depannage` : `prix_du_devis_de_depannage IS NULL OR prix_du_devis_de_depannage > 0`
  - `etablissements_delai_paiement_jours_de_0_a_60` : `delai_paiement_jours BETWEEN 0 AND 60`
  - `etablissements_nom_non_vide` : `nom ~ '\S'`
  - `etablissements_code_forme` : `code ~ '^[A-Z0-9]{2,10}$'`
  - `etablissements_siret_forme` : `siret ~ '^[0-9]{14}$'`
  - `etablissements_code_postal_forme` : `code_postal IS NULL OR code_postal ~ '^[0-9]{5}$'`
  - `etablissements_code_commune_forme` : `code_commune IS NULL OR code_commune ~ '^([0-9]{5}|2[AB][0-9]{3})$'`
  - `etablissements_ville_non_vide` : `ville IS NULL OR ville ~ '\S'`
  - `etablissements_mentions_non_vides` : `mention_penalites_retard ~ '\S' AND mention_indemnite_recouvrement ~ '\S' AND mention_escompte ~ '\S'`
  - `etablissements_territoire_connu` : `territoire IN ('metropole', 'corse', 'guadeloupe', 'martinique', 'reunion', 'guyane', 'mayotte', 'saint_martin', 'saint_barthelemy', 'saint_pierre_et_miquelon')`
  - `etablissements_code_activite_et_nomenclature` : `num_nonnulls(code_activite, nomenclature_activite) <> 1 AND (nomenclature_activite IS NULL OR nomenclature_activite IN ('naf_rev2', 'naf_2025'))`
  - `etablissements_occasion_avec_articles` : `NOT objets_occasion OR revente_articles`
  - `etablissements_numero_enregistrement_a_13_chiffres` : `numero_enregistrement_hebergeur IS NULL OR numero_enregistrement_hebergeur ~ '^[0-9]{13}$'`
  - `etablissements_statut_connu` : `statut IN ('actif', 'suspendu', 'ferme')`
  - `etablissements_motif_fermeture_connu` : `motif_fermeture IS NULL OR motif_fermeture IN ('temporaire', 'cessation', 'cession')`
- Déclencheurs :
  - `etablissements_sans_suppression_delete`
  - `etablissements_sans_suppression_truncate`
  - `etablissements_siret_libere_le_figee`
  - `etablissements_territoire_figee`
  - `etablissements_activite_gardee_par_ses_documents`
  - `etablissements_activites_gardees_par_les_autorisations`
  - `etablissements_siret_du_siren`
  - `etablissements_delais_relance_forme`
  - `etablissements_ferme_en_lecture_seule`
  - `etablissements_cede_ne_se_rouvre_pas`
  - `etablissements_adresse_du_repertoire`
- Ce que font ses déclencheurs :
  - `etablissements_territoire_figee` : une fois posé, le territoire se remplace par un autre, jamais par vide, tant que l'établissement n'a aucune ligne de sequences_documents d'un autre type que produit (aucun document numéroté : procédure de l'éditeur), puis ne change plus.
  - `etablissements_activite_gardee_par_ses_documents` : refuse de décocher une activité dont dépend un document de l'établissement ; il ne lit encore aucune table, chaque module lui ajoutant celles qu'il met en service (« Revente d'articles » au module 5, « Restauration » au module 6, « Hébergement », « Chantiers » et « Location » au module 8, « Objets d'occasion » au module 12).
  - `etablissements_activites_gardees_par_les_autorisations` : refuse de décocher « Revente d'articles » tant qu'une affectation à cet établissement porte une autorisation de la famille articles, ou qu'une affectation à tous les établissements en porte une sans qu'un autre établissement de la société coche « Revente d'articles », et refuse de même de décocher « Objets d'occasion » tant que livre_police.inscrire est ainsi cochée.
  - `etablissements_siret_du_siren` : refuse, à l'insertion comme à la modification, un SIRET qui ne commence pas par le SIREN de la société de l'établissement ; une société absente est refusée par la clé societe_id.
  - `etablissements_delais_relance_forme` : refuse des délais de relance (delais_relance) qui ne sont pas une liste de 1 à 5 nombres entiers de jours, chacun de 1 à 365 et plus grand que le précédent.
  - `etablissements_ferme_en_lecture_seule` : refuse toute modification d'un établissement fermé (statut ferme avant l'écriture), hors sa réouverture, qui ne change que statut (vers actif), motif_fermeture et updated_at ; resté fermé, il ne change que pour passer motif_fermeture à cession, poser siret_libere_le, décocher « Je vends moi-même ici » (proprietaire_vend, de vrai à faux) et écrire updated_at.
  - `etablissements_cede_ne_se_rouvre_pas` : refuse qu'un établissement fermé pour une cession (motif_fermeture cession avant l'écriture) change de statut ou de motif : il ne se rouvre jamais.
  - `etablissements_adresse_du_repertoire` : refuse tout changement de l'adresse, du complément, du code postal, de la commune (code_commune) et de la ville, sauf pour un établissement en diffusion partielle (diffusion_partielle avant l'écriture) et dans l'écriture qui change son SIRET (déménagement, contrôlé au répertoire Sirene).
- Les formes du nom, du code, du SIRET, du code postal, de la commune, de la ville et des mentions sont celles que les gestes contrôlent avant d'écrire (le code en majuscules, la commune de cinq chiffres ou 2A, 2B suivi de trois chiffres) : la base les tient aussi, un texte fait seulement d'espaces étant vide. La ville reste facultative en base, pour les établissements que charge la procédure de l'éditeur ; le geste de création l'exige. La longueur de l'adresse et du complément est celle de leur type varchar(255).
- Le délai de paiement est de 0 à 60 jours après la date d'émission de la facture (plafond de l'article L441-10 du code de commerce), 30 jours par défaut.
- Le territoire fixe le calendrier, la taxe et les taux de l'établissement, la Corse à part de la métropole pour ses taux ; un déménagement qui change de territoire passe par un nouvel établissement.
- L'adresse, le complément, le code postal, la commune, la ville, le code d'activité et sa nomenclature, et la diffusion partielle sont ceux que le répertoire Sirene donne au SIRET saisi, lus par le serveur avant l'écriture et montrés en lecture seule à la création comme sur la fiche (décision du 8 décembre 2026) : aucun ne se reçoit de l'écran, et aucun geste ne les change, hors l'adresse d'un établissement en diffusion partielle (diffusion_partielle), que le répertoire ne diffuse pas : sa voie et son complément se tapent à la création, sa commune et sa ville venant du répertoire, et son adresse se modifie ensuite, sa commune restant dans son territoire. Un SIRET inconnu ou fermé au répertoire ne se crée pas ; etablissement_verifie_le garde l'instant de la lecture. À la création, le territoire se lit à la commune du répertoire, à défaut à son code postal, la commune et le code postal sont du même territoire, et la commune se garde (code_commune). Un déménagement passe par un changement de SIRET, contrôlé au répertoire.
- Le code se choisit et se change seulement par le propriétaire ou un administrateur autorisé ayant accès à tous les établissements : l'unicité (societe_id, code) ne se révèle jamais à qui ne les voit pas tous.
- Les activités se cochent à la création de l'établissement, puis par le propriétaire ou un administrateur autorisé à créer les établissements ; l'action qui décoche une activité retire d'abord, dans la même transaction, les autorisations qui n'y ont plus de sens.
- proprietaire_vend : la base refuse toute vente et tout encaissement du propriétaire dans un établissement où elle n'est pas cochée au moment de la vente (garde_vente_*, module 6) ; elle se décoche quand la caisse du propriétaire y est fermée, et la transmission de la propriété la décoche partout.
- Un cabinet d'expertise comptable a ses établissements, comme toute société, et y facture ses honoraires (`honoraires_a_facturer`, module 17) : la garde etablissements_jamais_dans_un_cabinet disparaît (écart 1).

### `users`

- Ancien nom : `users`
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : User, sans scope (lu par l'authentification), sa société fixée pour toujours
- État : à changer : le rôle membre_cabinet remplace collaborateur ; cree_par, acces_redonne_par et statut_change_par deviennent des clés composées vers un compte de la même société ; numero_des_sessions ferme toutes les sessions du compte à sa suspension, à son retrait et à chaque accès redonné

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique |
| `societe_id` | bigint | non | — |  |
| `role_societe` | varchar(20) | non | membre | proprietaire, administrateur, membre (responsable, vendeur ou observateur d'un établissement, d'après son affectation), membre_cabinet (membre d'un cabinet d'expertise comptable) ou expert_comptable (personne de l'expert-comptable que la société déclare) |
| `statut` | varchar(20) | non | actif |  |
| `statut_change_par` | bigint | oui | — |  |
| `statut_decide_par_le_proprietaire` | boolean | non | false |  |
| `name` | varchar(255) | non | — |  |
| `email` | varchar(255) | oui | — |  |
| `email_verified_at` | timestamptz | oui | — |  |
| `password` | varchar(255) | non | — | secret : mot de passe haché |
| `mot_de_passe_est_l_identifiant` | boolean | non | false | vue de l'équipe : dit que le compte a encore son identifiant pour mot de passe ; ne sort qu'au compte lui-même, au propriétaire et, pour un vendeur ou un observateur, au responsable de son établissement, vide pour tout autre compte |
| `code_du_courrier_saisi_le` | timestamptz | oui | — |  |
| `cree_par` | bigint | oui | — |  |
| `premiere_connexion_le` | timestamptz | oui | — |  |
| `derniere_connexion_le` | timestamptz | oui | — |  |
| `cartes_montrees_jusqu_au` | timestamptz | oui | — |  |
| `acces_redonne_le` | timestamptz | oui | — |  |
| `acces_redonne_par` | bigint | oui | — |  |
| `acces_redonne_mode` | varchar(10) | oui | — |  |
| `signaler_le_prochain_mot_de_passe` | boolean | non | false |  |
| `jeton_acces_redonne` | uuid | oui | — | secret : jeton du lien de l'accès redonné |
| `nouvelle_adresse` | varchar(255) | oui | — |  |
| `nouvelle_adresse_jeton_hache` | char(64) | oui | — | secret : jeton haché du lien de confirmation de la nouvelle adresse ; unique |
| `nouvelle_adresse_expire_le` | timestamptz | oui | — |  |
| `remember_token` | varchar(100) | oui | — | secret : jeton de la connexion gardée |
| `numero_des_sessions` | integer | non | 0 | numéro des sessions du compte : chaque session reçoit celui du compte à sa connexion et ne vaut que tant qu'il est le même ; la suspension, le retrait et chaque accès redonné l'augmentent de un, dans la même écriture que le statut ou l'accès, et ferment ainsi aussitôt toutes les sessions du compte, qui ne reviennent pas à sa réactivation ni à sa réintégration (la personne se reconnecte) |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités :
  - (uuid)
  - (nouvelle_adresse_jeton_hache)
  - (societe_id, id)
  - users_un_proprietaire_par_societe : (societe_id) où role_societe = 'proprietaire'
  - users_adresse_de_connexion : (email) où role_societe = 'proprietaire'
- Clés étrangères :
  - societe_id → societes (id)
  - (societe_id, cree_par) → users (societe_id, id)
  - (societe_id, acces_redonne_par) → users (societe_id, id)
  - (societe_id, statut_change_par) → users (societe_id, id)
- Contraintes :
  - `users_statut_connu` : `statut IN ('actif', 'suspendu', 'retire')`
  - `users_nom_non_vide` : `name ~ '\S'`
- Déclencheurs :
  - `users_expert_comptable_de_sa_declaration`
  - `users_role_coherent_avec_les_droits`
  - `users_sessions_fermees_sans_retour`
  - `users_administrateur_avec_une_portee`
- Ce que font ses déclencheurs :
  - `users_expert_comptable_de_sa_declaration` : refuse un compte expert_comptable non retiré dont la déclaration (comptes_expert_comptable, puis liens_cabinet) n'est plus en attente, ou qui n'a pas d'adresse, et tout compte qui prend ou quitte le rôle expert_comptable ; un compte encore sans ligne de comptes_expert_comptable passe, cette ligne s'écrivant dans la même transaction (module 14).
  - `users_role_coherent_avec_les_droits` : refuse un rôle hors de la liste ; un compte qui devient proprietaire ou expert_comptable avec une affectation ou une autorisation de société ; un membre_cabinet hors d'une société de type cabinet, et un administrateur, un membre ou un expert_comptable dans une société de type cabinet ; un membre_cabinet qui a une autorisation de société, ou une affectation avec un rôle ou à tous les établissements ; un compte qui devient administrateur avec une affectation avec un rôle, ou membre avec une affectation sans rôle ou une autorisation de société ; un propriétaire dont l'adresse est posée sans date de confirmation ; mot_de_passe_est_l_identifiant vrai pour un proprietaire, un expert_comptable ou un membre_cabinet.
  - `users_sessions_fermees_sans_retour` : refuse toute baisse de numero_des_sessions, et toute modification qui passe le statut à suspendu ou retire, ou qui donne à acces_redonne_le une nouvelle valeur non nulle, sans augmenter numero_des_sessions ; l'effacement de acces_redonne_le, la réactivation et la réintégration ne le demandent pas.
  - `users_administrateur_avec_une_portee` : différé à la fin de la transaction (CONSTRAINT TRIGGER … DEFERRABLE INITIALLY DEFERRED) : refuse un compte inséré ou modifié qui est encore administrateur à la fin de la transaction sans aucune affectation, ni à tous les établissements ni à une sélection ; la création d'un administrateur et le passage d'un membre au rôle d'administrateur écrivent le compte, puis ses affectations, dans la même transaction.
- users_adresse_de_connexion est l'unicité « adresse e-mail de connexion d'un propriétaire » de la liste fermée (RG-BD-06) ; la clôture d'une inscription efface l'adresse de son propriétaire.
- Un expert_comptable n'a ni affectation, ni case d'établissement, ni autorisation de société, et n'ouvre aucun panneau d'établissement (décision du 7 décembre 2026).
- Un membre_cabinet n'a d'affectations, sans rôle, que dans les établissements de son cabinet, avec les autorisations d'établissement que le propriétaire du cabinet lui coche, jamais précochées ; il n'a aucune autorisation de société et n'ouvre jamais son compte avec son identifiant (`cabinets.md`, « Équipe du cabinet »).
- La double authentification d'un compte est dans doubles_authentifications, obligatoire pour tout compte d'un cabinet (module 2).
- numero_des_sessions est le seul moyen de fermer les sessions d'un compte (`comptes-et-equipe.md`, « Suspension et retrait » et « Accès perdu ») : PILIQI le garde dans la session à la connexion et le compare à celui du compte à chaque requête, comme la maquette à chaque appel (`base/session.js`) ; une session dont le numéro n'est plus celui du compte est fermée, et la suspension, le retrait et l'accès redonné effacent aussi remember_token. users_sessions_fermees_sans_retour garantit en base qu'aucune de ces écritures n'oublie de l'augmenter et qu'il ne redescend jamais.

### `doubles_authentifications`

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : DoubleAuthentification · BelongsToSociete
- État : nouvelle
- Source : S79 ; RG-DR-02 ; RG-M18-03
- Étude : à revoir après l'étude de l'équipe du cabinet
- Rôle : Le secret de l'application d'authentification d'un compte (codes à six chiffres).

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société de la ligne |
| `user_id` | bigint | non | — | compte protégé |
| `secret_chiffre` | text | non | — | secret chiffré par la clé de l'application, jamais en clair |
| `activee_le` | timestamptz | oui | — | vide tant que le premier code n'est pas confirmé |
| `dernier_pas` | bigint | oui | — | dernier pas de 30 secondes accepté : un code ne sert qu'une fois |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
  - (user_id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, user_id) → users (societe_id, id)
- Contraintes : aucune
- Déclencheurs : aucun
- Obligatoire pour tout compte d'un cabinet, proposée à tout compte d'une société, exigée pour donner l'accord sur une déclaration de TVA et pour gérer le lien avec un cabinet (S79).
- Un accès perdu suit les règles de l'accès redonné (users.acces_redonne_*).

### `codes_de_secours`

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : CodeDeSecours · BelongsToSociete
- État : nouvelle
- Source : S79
- Rôle : Les codes de secours de la double authentification, hachés, chacun utilisable une fois.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société de la ligne |
| `user_id` | bigint | non | — | compte du code |
| `empreinte` | char(64) | non | — | code haché |
| `utilise_le` | timestamptz | oui | — | vide tant qu'il n'a pas servi |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (societe_id, id)
  - (user_id, empreinte)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, user_id) → users (societe_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `codes_de_secours_utilise_le_figee`

### `identifiants`

- Ancien nom : `identifiants`
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : Identifiant · BelongsToSociete
- État : existe

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `identifiant` | char(8) | non | — | unique |
| `societe_id` | bigint | non | — |  |
| `user_id` | bigint | non | — | unique |
| `etablissement_id` | bigint | oui | — | établissement d'un compte de membre, qu'il ne quitte jamais : posé la première fois que le compte devient membre, définitif ensuite |
| `jeton_de_creation` | uuid | oui | — | secret : jeton de la demande de création |
| `empreinte_de_creation` | char(64) | oui | — | secret : empreinte de la demande de création |
| `created_at` | timestamptz | oui | — |  |

- Unicités :
  - (identifiant)
  - (user_id)
  - (societe_id, jeton_de_creation)
- Clés étrangères :
  - societe_id → societes (id)
  - (societe_id, user_id) → users (societe_id, id)
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
- Contraintes :
  - `identifiants_forme` : `identifiant ~ '^[1-9][0-9]{7}$'`
- Déclencheurs :
  - `garde_identifiants`
  - `garde_identifiants_vidage`
- Ce que font ses déclencheurs :
  - `garde_identifiants` : refuse toute suppression, et toute modification autre que la pose de etablissement_id, de vide à un établissement, une seule fois ; id, identifiant, societe_id, user_id, jeton_de_creation, empreinte_de_creation et created_at ne changent jamais.
  - `garde_identifiants_vidage` : refuse le vidage de la table (TRUNCATE).
- identifiant est l'unicité « identifiant de connexion » de la liste fermée (RG-BD-06) : 8 chiffres tirés au hasard, jamais redonnés, même après le retrait du compte.

### `sirets_etablissements`

- Ancien nom : `sirets_magasins`
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : SiretEtablissement, sans scope (lu par la vérification des SIRET)
- État : existe

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — |  |
| `etablissement_id` | bigint | non | — |  |
| `siret` | varchar(14) | non | — |  |
| `reserve_le` | timestamptz | non | — |  |
| `retire_le` | timestamptz | oui | — |  |
| `libere_le` | timestamptz | oui | — |  |
| `motif_liberation` | varchar(200) | oui | — |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - sirets_etablissements_siret_reserve : (siret) où libere_le IS NULL
  - sirets_etablissements_un_actuel : (etablissement_id) où retire_le IS NULL AND libere_le IS NULL
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `sirets_etablissements_sans_suppression_delete`
  - `sirets_etablissements_sans_suppression_truncate`
- sirets_etablissements_siret_reserve est l'unicité « SIRET réservé » de la liste fermée.

### `periodes_activite`

- Ancien nom : `periodes_activite`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : PeriodeActivite, sans scope (lue par les clôtures, établissement explicite)
- État : à changer : societe_id s'ajoute ; ouverte_par et fermee_par deviennent des clés composées vers un compte de la même société

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société de l'établissement |
| `etablissement_id` | bigint | non | — |  |
| `debut` | timestamptz | non | — |  |
| `fin` | timestamptz | oui | — |  |
| `motif_fin` | varchar(30) | oui | — |  |
| `ouverte_par` | bigint | oui | — |  |
| `ouverte_par_nom` | varchar(255) | oui | — |  |
| `fermee_par` | bigint | oui | — |  |
| `fermee_par_nom` | varchar(255) | oui | — |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - periodes_activite_une_ouverte : (etablissement_id) où fin IS NULL
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, ouverte_par) → users (societe_id, id)
  - (societe_id, fermee_par) → users (societe_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `periodes_activite_sans_suppression_delete`
  - `periodes_activite_sans_suppression_truncate`
- ouverte_par et fermee_par sont des clés composées vers un compte de la société de l'établissement : la ligne porte societe_id, celle de son établissement, que tient la clé (societe_id, etablissement_id) ; la base refuse ainsi le compte d'une autre société. Seuls le propriétaire et les administrateurs de la société ouvrent et ferment une période ; « Comptes cités » vérifie chaque nuit que le compte n'est pas un expert-comptable et qu'un compte de membre l'est de cet établissement.

### `affectations`

- Ancien nom : `affectations`
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : Affectation, sans scope (lue par les droits du compte, société explicite)
- État : à changer : nomme_par devient une clé composée vers un compte de la même société ; rôles responsable, vendeur et observateur ; affectation sans rôle d'un membre du cabinet dans un établissement de son cabinet

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique |
| `societe_id` | bigint | non | — |  |
| `user_id` | bigint | non | — |  |
| `etablissement_id` | bigint | oui | — | vide : tous les établissements, présents et futurs (administrateur seulement) ; ne change jamais |
| `role` | varchar(20) | oui | — | responsable, vendeur ou observateur pour un compte de membre ; vide pour un administrateur ou un membre du cabinet |
| `nomme_par` | bigint | oui | — | compte qui a nommé le responsable (le propriétaire, ou un administrateur autorisé) |
| `avant_la_nomination` | json | oui | — | références json : `nomme_par` → `users` ; rôle, cases et auteur de la nomination (l'uuid de son compte) d'un membre qu'un administrateur nomme responsable, tant que le propriétaire peut l'annuler |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités :
  - (uuid)
  - (user_id, etablissement_id)
  - affectations_une_globale : (user_id) où etablissement_id IS NULL
  - affectations_un_etablissement_par_membre : (user_id) où role IS NOT NULL
- Clés étrangères :
  - societe_id → societes (id)
  - (societe_id, nomme_par) → users (societe_id, id)
  - (societe_id, user_id) → users (societe_id, id)
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
- Contraintes : aucune
- Déclencheurs :
  - `affectations_coherentes_avec_le_role`
  - `affectations_etablissement_jamais_change`
  - `affectations_dans_un_etablissement_ouvert`
  - `affectations_portee_de_l_administrateur`
- Ce que font ses déclencheurs :
  - `affectations_etablissement_jamais_change` : refuse toute modification de etablissement_id, de vide à un établissement, d'un établissement à un autre ou d'un établissement à vide : un compte de membre ne quitte jamais son établissement, et un changement de portée d'un administrateur supprime puis insère ses affectations (les gardes des cases d'articles ne lisent ainsi que des affectations posées une fois).
  - `affectations_coherentes_avec_le_role` : refuse un rôle autre que vide, responsable, vendeur ou observateur ; une affectation du propriétaire ou d'un expert_comptable ; une affectation sans rôle hors d'un administrateur ou d'un membre_cabinet, ou avec un rôle pour l'un d'eux ; une affectation à tous les établissements hors d'un administrateur ; un administrateur affecté à la fois à tous les établissements et à une sélection ; une affectation de membre hors de l'établissement de son identifiant ; une affectation qui devient celle d'un responsable avec d'autres cases que documents.telecharger, tableau_de_bord.graphiques et charges.ajouter, celle d'un vendeur ou d'un observateur avec tableau_de_bord.graphiques ou charges.ajouter, ou celle d'un observateur avec charges.notes_de_frais.
  - `affectations_dans_un_etablissement_ouvert` : dans un établissement qui n'est pas actif (fermé ou suspendu), refuse l'insertion et la suppression d'une affectation avec un rôle (responsable, vendeur ou observateur), et tout changement du rôle ou du compte d'une affectation qui en a un : l'équipe d'un établissement fermé ne change plus. Les affectations sans rôle d'un administrateur ou d'un membre du cabinet n'en sont pas.
  - `affectations_portee_de_l_administrateur` : différé à la fin de la transaction (CONSTRAINT TRIGGER … DEFERRABLE INITIALLY DEFERRED) : pour le compte de chaque affectation supprimée, ou dont le compte change, refuse qu'un compte encore administrateur à la fin de la transaction reste sans affectation, ou garde societe.parametres.gerer sans son affectation à tous les établissements ; un changement de portée supprime puis insère les affectations, et retire les paramètres de la société, dans la même transaction.
- Un membre du cabinet n'est affecté qu'à un établissement de son cabinet, ce que garantit la clé composée (societe_id, etablissement_id).
- Toute action qui supprime une affectation (un établissement retiré de la sélection d'un administrateur, un changement de rôle) supprime d'abord ses autorisations, puis l'affectation, dans la même transaction (écart 4, RG-BD-07) ; un compte retiré de la société garde son rôle et son établissement.

### `autorisations_affectations`

- Ancien nom : `autorisations_affectations`
- Niveau : Dérivée · portée `DERIVEE`
- Modèle et scope : aucun : lue par Affectation
- État : à changer : ses lignes ne s'effacent plus en cascade avec leur affectation (écart 4, RG-BD-07)

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `affectation_id` | bigint | non | — |  |
| `autorisation` | varchar(60) | non | — |  |

- Unicités :
  - clé primaire (affectation_id, autorisation)
- Clés étrangères :
  - affectation_id → affectations (id)
  - autorisation → referentiel_autorisations_etablissement (cle)
- Contraintes : aucune
- Déclencheurs :
  - `autorisations_affectations_sans_responsable`
  - `autorisations_d_articles_seulement_avec_des_articles`
- Ce que font ses déclencheurs :
  - `autorisations_affectations_sans_responsable` : refuse sur l'affectation d'un responsable toute case autre que documents.telecharger, tableau_de_bord.graphiques et charges.ajouter, que le propriétaire coche seul ; tableau_de_bord.graphiques et charges.ajouter sur l'affectation d'un vendeur ou d'un observateur ; charges.notes_de_frais sur celle d'un observateur.
  - `autorisations_d_articles_seulement_avec_des_articles` : une autorisation de la famille articles n'existe que dans un établissement qui coche « Revente d'articles » : refusée sur l'affectation d'un établissement qui ne la coche pas, et sur une affectation à tous les établissements quand aucun établissement de la société ne la coche ; livre_police.inscrire de même avec « Objets d'occasion ».
- Toute action qui supprime une affectation supprime d'abord ses autorisations, puis l'affectation, dans la même transaction (écart 4).
- Concurrence : chaque garde prend en partage (FOR SHARE) la ligne de l'affectation qu'elle lit, et celle des articles l'établissement dont l'activité permet la case ; un changement de rôle ou une activité décochée attend donc la fin de l'écriture de la case, puis la voit.

### `autorisations_societe`

- Ancien nom : `autorisations_societe`
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : aucun : lue par User, société explicite
- État : existe

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `societe_id` | bigint | non | — |  |
| `user_id` | bigint | non | — |  |
| `autorisation` | varchar(60) | non | — |  |

- Unicités :
  - clé primaire (user_id, autorisation)
- Clés étrangères :
  - societe_id → societes (id)
  - (societe_id, user_id) → users (societe_id, id)
  - autorisation → referentiel_autorisations_societe (cle)
- Contraintes : aucune
- Déclencheurs :
  - `autorisations_societe_administrateur_seul`
  - `autorisations_societe_parametres_avec_tous`
- Ce que font ses déclencheurs :
  - `autorisations_societe_administrateur_seul` : refuse une autorisation de société pour un compte qui n'est pas administrateur.
  - `autorisations_societe_parametres_avec_tous` : refuse societe.parametres.gerer pour un compte qui n'a pas d'affectation à tous les établissements (affectation sans établissement) ; affectations_portee_de_l_administrateur refuse de retirer cette affectation à qui la garde.

### `referentiel_autorisations_etablissement`

- Ancien nom : `referentiel_autorisations_magasin`
- Niveau : Site (globale) · portée `GLOBALE`
- Modèle et scope : aucun : référentiel
- État : à changer : trois clés s'ajoutent : « Livre de police : inscrire un rachat » (S83), « Charges : déposer mes notes de frais » (S82) et « Articles fabriqués : créer et modifier » ; charges.valider en sort ; libellé, famille et modèles du vendeur et de l'observateur en base

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `cle` | varchar(60) | non | — | clé primaire |
| `libelle` | varchar(200) | non | — | libellé de la case dans la grille des autorisations |
| `famille` | varchar(20) | non | — | articles (seulement dans un établissement qui coche « Revente d'articles ») ou commune |
| `modele_vendeur` | boolean | non | false | précochée par le modèle du vendeur |
| `modele_observateur` | boolean | non | false | précochée par le modèle de l'observateur |

- Unicités :
  - clé primaire (cle)
- Clés étrangères : aucune
- Contraintes :
  - `referentiel_autorisations_etablissement_famille_connue` : `famille IN ('articles', 'commune')`
- Déclencheurs : aucun
- Lignes :

| `cle` | `libelle` | `famille` | `modele_vendeur` | `modele_observateur` |
| --- | --- | --- | --- | --- |
| `client.view` | Clients : voir | commune | true | true |
| `client.create` | Clients : créer | commune | true | false |
| `client.update` | Clients : modifier | commune | true | false |
| `client.archiver` | Clients : archiver et restaurer | commune | false | false |
| `fournisseur.view` | Fournisseurs : voir | articles | false | true |
| `fournisseur.create` | Fournisseurs : créer | articles | false | false |
| `fournisseur.update` | Fournisseurs : modifier | articles | false | false |
| `produit.view` | Produits : voir | articles | true | true |
| `produit.create` | Produits : créer | articles | false | false |
| `produit.update` | Produits : modifier | articles | false | false |
| `produit.archiver` | Produits : archiver et restaurer | articles | false | false |
| `produit.ajuster_stock` | Produits : gérer le stock (alertes de stock bas ou négatif) | articles | false | false |
| `produit.voir_valeur_stock` | Produits : voir la valeur totale du stock | articles | false | false |
| `prix_vente.regler` | Prix de vente : régler le barème automatique | articles | false | false |
| `service.view` | Services : voir | commune | true | true |
| `service.create` | Services : créer | commune | false | false |
| `service.update` | Services : modifier | commune | false | false |
| `stock.vendre_sans_stock` | Stock : vendre sans stock, après un avertissement | articles | false | false |
| `vente.remises_et_prix` | Ventes : accorder des remises et fixer le prix d’un service | commune | false | false |
| `devis.view` | Devis : voir | commune | true | true |
| `devis.create` | Devis : créer | commune | true | false |
| `devis.update` | Devis : modifier, et supprimer un brouillon jamais envoyé | commune | true | false |
| `devis.envoyer` | Devis : envoyer (numéroter, envoyer par e-mail) | commune | true | false |
| `facture.view` | Factures : voir (les siennes) | commune | true | true |
| `facture.view_toutes` | Factures : voir celles de toute l’équipe | commune | false | false |
| `facture.create` | Factures : créer | commune | true | false |
| `facture.emettre` | Factures : émettre | commune | true | false |
| `facture.envoyer` | Factures : envoyer par e-mail et relancer | commune | true | false |
| `facture.justifier` | Factures : noter les preuves d’exonération et les bordereaux de détaxe | commune | true | false |
| `relances.regler` | Relances : régler les relances automatiques | commune | false | false |
| `parametres.gerer` | Paramètres de l’établissement : coordonnées, références d’acheteur, échéance et mentions des factures | commune | false | false |
| `paiement.view` | Paiements : voir | commune | true | false |
| `paiement.creer` | Paiements : enregistrer | commune | true | false |
| `paiement.contre_passer` | Paiements : contre-passer une saisie erronée | commune | false | false |
| `avoir.view` | Avoirs : voir | commune | false | false |
| `avoir.creer` | Avoirs : créer | commune | false | false |
| `avoir.envoyer` | Avoirs : envoyer par e-mail | commune | false | false |
| `cloture_caisse.view` | Clôture de caisse : voir (les siennes) | commune | false | false |
| `cloture_caisse.view_toutes` | Clôture de caisse : voir celles de toute l’équipe | commune | false | false |
| `cloture_caisse.gerer` | Clôture de caisse : clôturer manuellement | commune | false | false |
| `facture_achat.view` | Factures d’achat : voir | articles | false | true |
| `facture_achat.creer` | Factures d’achat : créer | articles | false | false |
| `facture_achat.valider` | Factures d’achat : valider | articles | false | false |
| `avoir_fournisseur.view` | Avoirs fournisseur : voir | articles | false | true |
| `avoir_fournisseur.creer` | Avoirs fournisseur : créer | articles | false | false |
| `caisse_securisee.consulter` | Caisse sécurisée : consulter le registre et exporter le journal des événements | commune | false | false |
| `documents.telecharger` | Documents : télécharger les documents par période (ZIP ou CSV) | commune | false | false |
| `tableau_de_bord.graphiques` | Tableau de bord : voir les graphiques | commune | false | false |
| `charges.ajouter` | Charges : ajouter (déposer leurs pièces et écrire leurs chiffres, sans les valider) | commune | false | false |
| `livre_police.inscrire` | Livre de police : inscrire un rachat | articles | false | false |
| `charges.notes_de_frais` | Charges : déposer mes notes de frais | commune | true | false |
| `articles_fabriques.gerer` | Articles fabriqués : créer et modifier | commune | false | false |

- Ses lignes sont celles-ci, écrites par sa migration de création ; PILIQI et la maquette (`base/referentiels.js`, contrôle C14) n'en connaissent pas d'autres.
- Autorisations de vente : facture.create, facture.emettre, paiement.creer et stock.vendre_sans_stock ; le propriétaire les exerce seulement où il a coché « Je vends moi-même ici », et elles ne sont jamais précochées pour un administrateur.
- Cochées par le propriétaire seul, seules cases possibles d'un responsable, qui a toutes les autres sans case : documents.telecharger, tableau_de_bord.graphiques et charges.ajouter.
- Jamais à un vendeur ni à un observateur : tableau_de_bord.graphiques et charges.ajouter ; jamais à un observateur : charges.notes_de_frais.
- Modèle de l'administrateur : toutes les clés, sauf parametres.gerer, les autorisations de vente et celles que le propriétaire coche seul ; l'ancien propriétaire devenu administrateur reçoit toutes les autorisations d'établissement sauf celles de vente.
- Un modèle ne précoche, dans un établissement qui ne coche pas « Revente d'articles », que ses clés de la famille commune ; livre_police.inscrire et articles_fabriques.gerer ne sont jamais précochées.
- facture.justifier est de la famille commune : tout établissement vend hors de France, des biens dès qu'il vend des articles, achetés ou fabriqués (`societe-et-etablissements.md`, « Activités de l'établissement »).
- charges.valider (« Charges : voir, ajouter, saisir et valider ») n'est pas une autorisation d'établissement : seuls le cabinet lié et l'expert-comptable déclaré la reçoivent, par referentiel_autorisations_cabinet. Un établissement n'archive ni ne restaure une fiche de fournisseur : l'autorisation de société societe.fournisseurs.gerer le fait.

### `referentiel_autorisations_societe`

- Ancien nom : `referentiel_autorisations_societe`
- Niveau : Site (globale) · portée `GLOBALE`
- Modèle et scope : aucun : référentiel
- État : à changer : une clé s'ajoute : « Paie » (S84), que le propriétaire coche pour un administrateur ; le libellé en base

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `cle` | varchar(60) | non | — | clé primaire |
| `libelle` | varchar(200) | non | — | libellé de la case dans la grille des autorisations d'un administrateur |

- Unicités :
  - clé primaire (cle)
- Clés étrangères : aucune
- Contraintes : aucune
- Déclencheurs : aucun
- Lignes :

| `cle` | `libelle` |
| --- | --- |
| `societe.etablissements.gerer` | Établissements : créer (avec tous les établissements), modifier, fermer et rouvrir |
| `societe.responsables.nommer` | Responsables : nommer et retirer les responsables de ses établissements, créer leur compte et leur redonner l’accès (un responsable a tous les droits de son établissement) |
| `societe.parametres.gerer` | Paramètres de la société : identité légale, siège, TVA et fin d’exercice (avec tous les établissements) |
| `societe.acces.redonner` | Accès : redonner l’accès aux vendeurs et aux observateurs de ses établissements (la personne présente choisit son mot de passe ; absente, il redevient son identifiant) |
| `societe.plateforme.suivre` | Plateforme agréée : être prévenu d’une facture de ses établissements que la plateforme n’a pas reçue après toutes les tentatives automatiques, et la relancer |
| `societe.fournisseurs.gerer` | Fournisseurs de la société : créer, modifier, archiver et restaurer leurs fiches |
| `societe.paie` | Paie : lire la paie et le foyer fiscal du dirigeant |

- Ses lignes sont celles-ci, écrites par sa migration de création ; PILIQI et la maquette (`base/referentiels.js`, contrôle C14) n'en connaissent pas d'autres.
- Modèle de l'administrateur : societe.etablissements.gerer, que le propriétaire décoche à son gré ; les autres ne sont jamais précochées.
- societe.parametres.gerer exige l'accès à tous les établissements, comme la création d'un établissement par societe.etablissements.gerer ; les autres valent pour les établissements de la portée de l'administrateur.

### `demandes_inscription`

- Ancien nom : `demandes_inscription`
- Niveau : Site (globale) · portée `GLOBALE`
- Modèle et scope : DemandeInscription, sans scope (avant toute société)
- État : existe

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `email` | varchar(255) | non | — |  |
| `jeton_hache` | char(64) | non | — | unique |
| `donnees` | text | non | — |  |
| `expire_le` | timestamptz | non | — |  |
| `consommee_le` | timestamptz | oui | — |  |
| `created_at` | timestamptz | non | — |  |

- Unicités : 
  - (jeton_hache)
- Clés étrangères : aucune
- Contraintes : aucune
- Déclencheurs : aucun

### `transmissions_propriete`

- Ancien nom : `transmissions_propriete`
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : TransmissionPropriete · BelongsToSociete
- État : existe

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — |  |
| `demandee_par` | bigint | non | — |  |
| `destinataire_id` | bigint | non | — |  |
| `adresse` | varchar(255) | non | — |  |
| `jeton_hache` | char(64) | non | — | unique |
| `expire_le` | timestamptz | non | — |  |
| `annulee_le` | timestamptz | oui | — |  |
| `acceptee_le` | timestamptz | oui | — |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - (jeton_hache)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, demandee_par) → users (societe_id, id)
  - (societe_id, destinataire_id) → users (societe_id, id)
- Contraintes : aucune
- Déclencheurs : aucun

### `sequences_documents`

- Ancien nom : `sequences_documents`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : SequenceDocument, sans scope (verrou de numérotation, établissement explicite)
- État : existe

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `type_document` | varchar(40) | non | — |  |
| `period_key` | varchar(20) | non | '' |  |
| `prefixe` | varchar(30) | non | '' |  |
| `prochain_numero` | bigint | non | 1 |  |
| `rembourrage` | smallint | non | 6 |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - sequences_documents_unique : (etablissement_id, type_document, period_key)
- Clés étrangères : 
  - etablissement_id → etablissements (id)
- Contraintes : aucune
- Déclencheurs : aucun
- Une suite par établissement, par type de document et par période ; le livre de police y prend la suite de ses numéros d'ordre (type livre_de_police).
- sequences_documents_unique porte le nom que lui donne le schéma réel : le nom de Laravel dépasserait les 63 octets d'un nom de PostgreSQL.

## Partie 2 · Vérification de la société et journal d'audit

La vérification par courrier, les écarts avec le répertoire Sirene et le journal d'audit, chaîné par société et par établissement. Le journal inscrit aussi les écritures comptables, le livre de police et les consultations des données des salariés et des foyers fiscaux (S111) ; les échanges des interfaces vont dans un journal à part.

| Table | Niveau | État | Rôle |
| --- | --- | --- | --- |
| `journal_audit` | Société | à changer | EntreeAudit · BelongsToSociete |
| `tetes_journal_audit` | Société | existe | TeteJournalAudit, sans scope (verrou de chaîne, société explicite) |
| `traces_audit` | Société | à changer | TraceAudit · BelongsToSociete |
| `verifications_societe` | Société | existe | VerificationSociete · BelongsToSociete |
| `codes_confirmation` | Société | à changer | l'unicité d'un code actif se limite à la société : (societe_id, motif) au lieu de (siren, motif), hors de la liste fermée (protocole, point 2) |
| `pieces_verification` | Société | existe | PieceVerification · BelongsToSociete |
| `ecarts_sirene` | Société | existe | EcartSirene · BelongsToSociete |
| `changements_fin_exercice` | Société | existe | ChangementFinExercice · BelongsToSociete |
| `echanges_interfaces` | Société | nouvelle | Le journal à part des échanges avec chaque service extérieur, rejoué sans doublon. |

### `journal_audit`

- Ancien nom : `journal_audit`
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : EntreeAudit · BelongsToSociete
- État : à changer : l'unicité (societe_id, id), que vise traces_audit (RG-BD-02)

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique |
| `societe_id` | bigint | non | — |  |
| `etablissement_id` | bigint | oui | — |  |
| `categorie` | varchar(30) | non | — |  |
| `sequence` | bigint | non | — |  |
| `origine` | varchar(20) | non | — |  |
| `auteur_id` | bigint | oui | — |  |
| `auteur_libelle` | varchar(255) | oui | — |  |
| `action` | varchar(60) | non | — |  |
| `cible_type` | varchar(60) | oui | — | nom de NomsPolymorphes |
| `cible_id` | bigint | oui | — |  |
| `anciennes_valeurs` | json | oui | — | références json : `etablissement` → `etablissements`, `portee[]` → `etablissements` ; ne cite une ligne que par son uuid, sous une de ces clés (`portee` : « tous » ou la liste des établissements d'un administrateur) |
| `nouvelles_valeurs` | json | oui | — | références json : `etablissement` → `etablissements`, `portee[]` → `etablissements` ; ne cite une ligne que par son uuid, sous une de ces clés (`portee` : « tous » ou la liste des établissements d'un administrateur) |
| `justification` | text | oui | — |  |
| `operateur` | json | oui | — |  |
| `cle_id` | varchar(40) | non | — |  |
| `empreinte` | char(64) | non | — |  |
| `expire_le` | timestamptz | oui | — |  |
| `created_at` | timestamptz | non | — |  |

- Unicités : 
  - (uuid)
  - (societe_id, id)
  - journal_audit_sequence_etablissement : (etablissement_id, categorie, sequence) où etablissement_id IS NOT NULL
  - journal_audit_sequence_societe : (societe_id, categorie, sequence) où etablissement_id IS NULL
- Clés étrangères : 
  - societe_id → societes (id)
  - auteur_id → users (id) ; clé simple : un compte du cabinet lié écrit au journal du client ; gardée par `journal_audit_auteur_de_la_societe_ou_de_son_cabinet`
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `journal_audit_effacement_apres_expiration_delete`
  - `journal_audit_effacement_apres_expiration_truncate`
  - `journal_audit_effacement_apres_expiration_update`
  - `journal_audit_auteur_de_la_societe_ou_de_son_cabinet`
- Ce que font ses déclencheurs :
  - `journal_audit_effacement_apres_expiration_delete` : laisse effacer une entrée dont expire_le est passée et, sans expire_le, une entrée de la catégorie verification dont la société, révoquée ou résiliée (statut revoquee ou resiliee), a passé sa date verification_conservee_jusqu_au ; refuse toute autre suppression.
  - `journal_audit_auteur_de_la_societe_ou_de_son_cabinet` : à l'insertion, refuse un auteur (auteur_id) qui n'est ni un compte de la société de l'entrée ni un compte d'un cabinet que liens_cabinet lie à cette société ; un auteur vide (l'éditeur, un traitement) passe, un compte absent est refusé par la clé auteur_id. Une entrée ne se modifie jamais (journal_audit_effacement_apres_expiration_update).
- auteur_id peut être un compte du cabinet lié ou de l'expert-comptable déclaré : un export CSV de « Ventes et achats » s'écrit au journal du client (cahier, partie 4). C'est pourquoi sa clé vers users reste simple : une clé composée (societe_id, auteur_id) refuserait le compte du cabinet, d'une autre société. Le déclencheur journal_audit_auteur_de_la_societe_ou_de_son_cabinet refuse à l'écriture tout autre compte, et « Comptes cités » le vérifie chaque nuit.
- S111 ajoute des catégories, pas de colonne : écritures comptables, livre de police, consultations des données des salariés et des foyers fiscaux, valeur avant et après d'un paramètre.

### `tetes_journal_audit`

- Ancien nom : `tetes_journal_audit`
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : TeteJournalAudit, sans scope (verrou de chaîne, société explicite)
- État : existe

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — |  |
| `etablissement_id` | bigint | oui | — |  |
| `categorie` | varchar(30) | non | — |  |
| `sequence` | bigint | non | 0 |  |
| `empreinte` | char(64) | oui | — |  |
| `reprise_sequence` | bigint | oui | — |  |
| `reprise_empreinte` | char(64) | oui | — |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - tetes_journal_audit_etablissement : (etablissement_id, categorie) où etablissement_id IS NOT NULL
  - tetes_journal_audit_societe : (societe_id, categorie) où etablissement_id IS NULL
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `tetes_journal_audit_sans_suppression_delete`
  - `tetes_journal_audit_sans_suppression_truncate`

### `traces_audit`

- Ancien nom : `traces_audit`
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : TraceAudit · BelongsToSociete
- État : à changer : entree_audit_id devient la clé composée (societe_id, entree_audit_id) vers journal_audit (societe_id, id) (RG-BD-02)

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `entree_audit_id` | bigint | non | — | clé primaire |
| `societe_id` | bigint | non | — |  |
| `ip` | varchar(45) | oui | — |  |
| `agent_utilisateur` | varchar(255) | oui | — |  |
| `expire_le` | timestamptz | non | — |  |
| `created_at` | timestamptz | non | — |  |

- Unicités : 
  - clé primaire (entree_audit_id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, entree_audit_id) → journal_audit (societe_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `traces_audit_effacement_apres_expiration_delete`
  - `traces_audit_effacement_apres_expiration_truncate`
  - `traces_audit_effacement_apres_expiration_update`

### `verifications_societe`

- Ancien nom : `verifications_societe`
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : VerificationSociete · BelongsToSociete
- État : existe

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — |  |
| `etablissement_id` | bigint | oui | — |  |
| `type` | varchar(30) | non | — |  |
| `resultat` | varchar(20) | non | — |  |
| `fournisseur` | varchar(30) | oui | — |  |
| `reference` | varchar(100) | oui | — |  |
| `details` | json | oui | — |  |
| `auteur_id` | bigint | oui | — |  |
| `auteur_nom` | varchar(255) | oui | — |  |
| `operateur` | json | oui | — |  |
| `expire_le` | timestamptz | oui | — |  |
| `created_at` | timestamptz | non | — |  |

- Unicités : aucune autre que la clé primaire
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, auteur_id) → users (societe_id, id)
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `verifications_societe_effacement_apres_expiration_delete`
  - `verifications_societe_effacement_apres_expiration_truncate`
  - `verifications_societe_effacement_apres_expiration_update`

### `codes_confirmation`

- Ancien nom : `codes_confirmation`
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : CodeConfirmation · BelongsToSociete
- État : à changer : l'unicité d'un code actif se limite à la société : (societe_id, motif) au lieu de (siren, motif), hors de la liste fermée (protocole, point 2)

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — |  |
| `siren` | varchar(9) | non | — |  |
| `siret` | varchar(14) | oui | — |  |
| `motif` | varchar(30) | non | — |  |
| `destinataire` | json | non | — |  |
| `code_hache` | varchar(255) | non | — |  |
| `reference_envoi` | varchar(100) | oui | — |  |
| `envoye_le` | timestamptz | non | — |  |
| `remis_le` | timestamptz | oui | — |  |
| `retourne_le` | timestamptz | oui | — |  |
| `expire_le` | timestamptz | non | — |  |
| `tentatives` | integer | non | 0 |  |
| `utilise_le` | timestamptz | oui | — |  |
| `procedure_faite_le` | timestamptz | oui | — |  |
| `annule_le` | timestamptz | oui | — |  |
| `demande_par` | bigint | oui | — |  |
| `demande_par_nom` | varchar(255) | oui | — |  |
| `conserver_jusqu_au` | timestamptz | oui | — |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - codes_confirmation_un_actif : (societe_id, motif) où utilise_le IS NULL AND annule_le IS NULL
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, demande_par) → users (societe_id, id)
- Contraintes : 
  - `codes_confirmation_tentatives_au_moins_0` : `tentatives >= 0`
- Déclencheurs : 
  - `codes_confirmation_suppression_apres_conservation_delete`
  - `codes_confirmation_suppression_apres_conservation_truncate`

### `pieces_verification`

- Ancien nom : `pieces_verification`
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : PieceVerification · BelongsToSociete
- État : existe
- Étude : à revoir après l'étude des points de loi S10 à S26

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — |  |
| `type` | varchar(30) | non | — |  |
| `nom` | varchar(255) | non | — |  |
| `type_mime` | varchar(30) | non | — |  |
| `taille` | integer | non | — |  |
| `chemin` | varchar(255) | oui | — |  |
| `empreinte` | char(64) | non | — |  |
| `analysee_le` | timestamptz | non | — |  |
| `bloquee_le` | timestamptz | oui | — |  |
| `menace` | varchar(255) | oui | — |  |
| `deposee_par` | bigint | non | — |  |
| `deposee_par_nom` | varchar(255) | non | — |  |
| `deposee_le` | timestamptz | non | — |  |
| `effacee_le` | timestamptz | oui | — |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : aucune autre que la clé primaire
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, deposee_par) → users (societe_id, id)
- Contraintes : 
  - `pieces_verification_taille_au_moins_0` : `taille >= 0`
- Déclencheurs : 
  - `pieces_verification_sans_suppression_delete`
  - `pieces_verification_sans_suppression_truncate`
- S26 : garder l'original tel qu'il est reçu, à côté de la copie nettoyée, est à revoir après l'étude des points de loi.

### `ecarts_sirene`

- Ancien nom : `ecarts_sirene`
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : EcartSirene · BelongsToSociete
- État : existe

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — |  |
| `etablissement_id` | bigint | oui | — |  |
| `motif` | text | non | — |  |
| `negatif` | boolean | non | — |  |
| `signale_le` | timestamptz | non | — |  |
| `verifie_le` | timestamptz | oui | — |  |
| `verifie_par` | bigint | oui | — |  |
| `verifie_par_nom` | varchar(255) | oui | — |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - ecarts_sirene_motif_unique : (societe_id, md5(motif))
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, verifie_par) → users (societe_id, id)
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
- Contraintes : aucune
- Déclencheurs : aucun

### `changements_fin_exercice`

- Ancien nom : `changements_fin_exercice`
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : ChangementFinExercice · BelongsToSociete
- État : existe

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — |  |
| `ancien_mois` | smallint | non | — |  |
| `nouveau_mois` | smallint | non | — |  |
| `debut_exercice_en_cours` | date | non | — |  |
| `fin_exercice_en_cours_avant` | date | non | — |  |
| `fin_exercice_en_cours_apres` | date | non | — |  |
| `decision_du` | date | non | — |  |
| `organe_de_la_decision` | varchar(40) | non | — |  |
| `piece_reference` | varchar(100) | non | — |  |
| `depot_au_registre` | varchar(100) | oui | — |  |
| `duree_validee_par` | varchar(150) | oui | — |  |
| `justification` | text | non | — |  |
| `operateur` | json | non | — |  |
| `created_at` | timestamptz | non | — |  |

- Unicités : aucune autre que la clé primaire
- Clés étrangères : 
  - societe_id → societes (id)
- Contraintes : aucune
- Déclencheurs : 
  - `changements_fin_exercice_ajout_seul_delete`
  - `changements_fin_exercice_ajout_seul_truncate`
  - `changements_fin_exercice_ajout_seul_update`

### `echanges_interfaces`

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : EchangeInterface · BelongsToSociete
- État : nouvelle
- Source : S111 (journal des échanges de chaque interface, rejoué sans doublon) ; section 30 du cahier
- Rôle : Le journal à part des échanges avec chaque service extérieur, rejoué sans doublon.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société de la ligne |
| `etablissement_id` | bigint | oui | — | établissement concerné, s'il y en a un |
| `interface` | varchar(30) | non | — | sirene, pdp, agregateur_bancaire, edi, signature, guichet_unique, net_entreprises |
| `sens` | varchar(10) | non | — | envoi ou reception |
| `cle_de_rejeu` | char(64) | non | — | empreinte de l'échange : un échange rejoué ne s'inscrit pas deux fois |
| `reference_externe` | varchar(100) | oui | — | numéro donné par le service |
| `statut` | varchar(20) | non | — | reussi, refuse, en_erreur |
| `code_reponse` | varchar(30) | oui | — | code du service |
| `resume` | text | oui | — | ce qui a été échangé, sans donnée personnelle inutile |
| `survenu_le` | timestamptz | non | — | instant de l'échange |
| `expire_le` | timestamptz | non | — | fin de la conservation |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (societe_id, id)
  - (societe_id, interface, cle_de_rejeu)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
- Contraintes : 
  - `echanges_interfaces_sens_connu` : `sens IN ('envoi', 'reception')`
- Déclencheurs : 
  - `echanges_interfaces_effacement_apres_expiration_delete`
  - `echanges_interfaces_effacement_apres_expiration_truncate`
  - `echanges_interfaces_effacement_apres_expiration_update`

## Partie 3 · Cabinet, dossiers et lien avec le client

Un cabinet est une société comme les autres. Il tient ses dossiers par SIREN, liés ou non (S71) ; un dossier lié vise une ligne de liens_cabinet, que le client accepte. Décision du 7 décembre 2026 : ni le cabinet ni l'expert-comptable déclaré n'entrent dans les établissements du client ; ils lisent des pièces de son dossier, selon huit cases que le client coche, et ne voient aucun graphique (Q3 B). Les partages du dossier (banque, justificatifs, factures électroniques reçues, paie, juridique) sont un second jeu, à part (S73).

| Table | Niveau | État | Rôle |
| --- | --- | --- | --- |
| `cabinets` | Cabinet (société du cabinet) | existe | Cabinet · BelongsToSociete |
| `dossiers_cabinet` | Cabinet (société du cabinet) | nouvelle | Le dossier d'un client dans le cabinet : une entreprise par son SIREN, ou le foyer fiscal d'un dirigeant (M22). |
| `equipes_dossier` | Cabinet (société du cabinet) | à changer | devient l'équipe du dossier : la ligne vise le dossier (lié ou non) et porte le rôle de la personne sur ce dossier, au lieu du lien |
| `invitations_cabinet` | Cabinet (société du cabinet) | à changer | vise le dossier et porte le type d'activité choisi par le cabinet (S72) ; une invitation ouverte au plus par cabinet et par SIREN (S42), déjà en base |
| `liens_cabinet` | Lien (société cliente) | existe | LienCabinet · BelongsToSociete (la société cliente) |
| `autorisations_cabinet` | Lien (société cliente) | à changer | la clé autorisation vise referentiel_autorisations_cabinet (huit clés) ; les gardes des paires et des autorisations permises disparaissent, la clé étrangère refuse toute autre valeur |
| `referentiel_autorisations_cabinet` | Site (globale) | nouvelle | Les huit cases que le client coche pour le cabinet lié ou l'expert-comptable déclaré. |
| `partages_dossier` | Lien (société cliente) | nouvelle | Le second jeu du client : ce que son dossier partage avec le cabinet lié, hors des pièces des établissements. |
| `referentiel_partages_dossier` | Site (globale) | nouvelle | Les cinq partages du dossier. |
| `etablissements_cabinet` | Lien (société cliente) | existe | aucun : lue par LienCabinet, société explicite |
| `comptes_expert_comptable` | Lien (société cliente) | existe | CompteExpertComptable · BelongsToSociete |

### Revue des tables qui ouvraient les établissements au cabinet et à l'expert-comptable

Décision du 7 décembre 2026 : le cabinet lié et l'expert-comptable déclaré n'entrent plus dans les établissements du client ; ils lisent des pièces selon huit cases et ne voient aucun graphique (Q3 B). Chaque table qui leur donnait un accès est revue ici.

| Table (ancien nom) | Ce qu'elle leur ouvrait | Décision | Pourquoi |
| --- | --- | --- | --- |
| `liens_cabinet` | le lien actif ou la déclaration, et tous les établissements ou une sélection | gardée | elle porte le lien et la déclaration ; un lien n'ouvre plus aucun écran d'établissement, seulement la lecture des pièces que cochent les huit cases |
| `etablissements_cabinet` (`magasins_cabinet`) | les établissements ouverts au lien | gardée | elle choisit de quels établissements les pièces entrent sous les huit cases quand le lien ne les ouvre pas tous |
| `autorisations_cabinet` | les cases accordées, prises dans le référentiel des établissements, avec leurs gardes par paires et des autorisations permises | changée | sa clé vise referentiel\_autorisations\_cabinet : huit clés, et la clé étrangère refuse toute autre valeur (la liste des clients, des fournisseurs ou des produits, la saisie d'un achat, un écran d'établissement) |
| `referentiel_autorisations_etablissement` (`referentiel_autorisations_magasin`) | la liste des cases que le client pouvait accorder | changée | elle ne sert plus qu'aux comptes de la société ; le cabinet a son référentiel |
| `referentiel_autorisations_cabinet` | — | nouvelle | les huit cases (S73) |
| `partages_dossier`, `referentiel_partages_dossier` | — | nouvelles | le second jeu du client (banque, justificatifs, factures électroniques reçues, paie, juridique), hors des pièces des établissements (S73) |
| `equipes_dossier` (`clients_confies`) | le client lié confié à un collaborateur | changée | elle devient l'équipe du dossier, lié ou non ; à revoir après l'étude de l'équipe du cabinet |
| `comptes_expert_comptable` | les comptes de l'expert-comptable attachés à la déclaration | gardée | l'expert-comptable lit les pièces sur la page « Ventes et achats » de l'espace de la société, sans suivi, sans question et sans graphique |
| `users` | les rôles collaborateur et expert\_comptable | changée | membre\_cabinet remplace collaborateur : un membre du cabinet n'est affecté, sans rôle, qu'aux établissements de son cabinet, sans autorisation de société ; un expert-comptable déclaré n'a ni affectation, ni case d'établissement, ni autorisation de société (users\_role\_coherent\_avec\_les\_droits) |
| `affectations`, `autorisations_affectations`, `autorisations_societe` | — | changées | affectations\_coherentes\_avec\_le\_role refuse toute affectation d'un expert-comptable déclaré, et la clé composée (societe\_id, etablissement\_id) toute affectation d'un membre du cabinet hors des établissements de son cabinet ; autorisations\_affectations ne s'efface plus en cascade |
| `fournisseurs` | la garde magasins\_ouverts\_a\_l\_expert\_comptable, qui laissait l'expert-comptable écrire une fiche | changée | fournisseurs\_jamais\_ecrits\_par\_un\_comptable refuse toute écriture d'un compte d'un cabinet ou d'un expert-comptable déclaré (RG-M18-07) |
| `factures_achat`, `avoirs_fournisseur`, `inventaires_ouverture`, `mouvements_stock`, `pieces_fournisseur` | la même garde, qui laissait l'expert-comptable écrire dans un établissement ouvert | changées | la garde « auteur de l'établissement » la remplace : l'auteur est un compte de la société de l'établissement, jamais un collaborateur d'un cabinet ni un expert-comptable déclaré |
| `telechargements_documents` | la même garde, pour le téléchargement par période | changée | un téléchargement du cabinet ou de l'expert-comptable vise son lien et passe par la case « téléchargement par période » ; il ne reçoit que les pièces des cases cochées |
| `preferences_tableau_de_bord` | les écrans cabinet et expert\_comptable des graphiques | changée | ces écrans disparaissent (Q3 B) |
| `charges`, `pieces_de_charge`, `lignes_de_charge`, `credits_de_tva` | « Charges : voir, ajouter, saisir et valider » | gardées | ce sont des tables de la société, jamais d'un établissement (S131, EF-M18-14) ; charges change pour une autre raison (S94) |
| `actions_traitees_de_la_societe` | les jetons des gestes sur les charges, au nom d'un compte du cabinet | gardée | table de la société, liée aux charges |
| `journal_audit` | l'auteur d'une entrée | gardée | l'auteur peut être un compte du cabinet ou de l'expert-comptable : l'export CSV de « Ventes et achats » s'écrit au journal du client |
| `enregistrements_fiscaux` | l'opérateur d'un événement | gardée | chaque lecture d'une pièce par le cabinet ou l'expert-comptable s'inscrit au journal des événements de l'établissement (S12) |
| `suivis_pieces_cabinet`, `questions_pieces` | — | nouvelles | ce que le cabinet écrit lui-même sur une pièce, dans la société cliente (S41) |
| `controles_livre_cabinet` | le contrôle du livre de police par le cabinet | supprimée | le cabinet ne lit plus le livre ; un rachat est une pièce du journal des achats (S130) |

### `cabinets`

- Ancien nom : `cabinets`
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : Cabinet · BelongsToSociete
- État : existe
- Étude : à revoir après l'étude de l'équipe du cabinet

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | unique |
| `code_activite` | varchar(6) | oui | — |  |
| `nomenclature_activite` | varchar(10) | oui | — |  |
| `activite_controlee_le` | timestamptz | oui | — |  |
| `numero_ordre` | varchar(30) | oui | — |  |
| `conseil_regional_ordre` | varchar(100) | oui | — |  |
| `ordre_demande_le` | timestamptz | oui | — |  |
| `ordre_verifie_le` | timestamptz | oui | — |  |
| `ordre_voie` | varchar(20) | oui | — |  |
| `ordre_refuse_le` | timestamptz | oui | — |  |
| `ordre_motif_refus` | varchar(255) | oui | — |  |
| `ordre_retire_le` | timestamptz | oui | — |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - (societe_id)
- Clés étrangères : 
  - societe_id → societes (id)
- Contraintes : aucune
- Déclencheurs : 
  - `cabinets_de_type_cabinet`
  - `cabinets_sans_suppression_delete`
  - `cabinets_sans_suppression_truncate`
- numero_ordre et conseil_regional_ordre sont ceux du cabinet ; plusieurs signataires inscrits à l'Ordre, chacun avec son numéro, sont à revoir après l'étude de l'équipe du cabinet (Q2).

### `dossiers_cabinet`

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : DossierCabinet · BelongsToSociete
- État : nouvelle
- Source : S71 (dossiers par SIREN, liés ou non) ; S126 (états du dossier) ; S74 (coordonnées) ; EF-M01-01, EF-M01-13, EF-M22-01, EF-M24-01
- Rôle : Le dossier d'un client dans le cabinet : une entreprise par son SIREN, ou le foyer fiscal d'un dirigeant (M22).

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | identifiant des adresses |
| `societe_id` | bigint | non | — | société du cabinet |
| `nature` | varchar(20) | non | — | entreprise ou foyer_fiscal |
| `siren` | char(9) | oui | — | vide pour un foyer fiscal |
| `denomination` | varchar(200) | non | — | raison sociale, ou nom du foyer |
| `forme_juridique` | varchar(30) | oui | — |  |
| `code_ape` | varchar(6) | oui | — |  |
| `date_creation` | date | oui | — |  |
| `adresse` | varchar(255) | oui | — |  |
| `complement_adresse` | varchar(255) | oui | — |  |
| `code_postal` | varchar(10) | oui | — |  |
| `ville` | varchar(100) | oui | — |  |
| `email` | varchar(150) | oui | — | saisi par le cabinet, ce que les registres ne donnent pas (S74) |
| `telephone` | varchar(30) | oui | — | idem |
| `referentiel` | varchar(20) | non | pcg | pcg, bnc, sci, lmnp, associations ou agricole (EF-M24-01) |
| `categorie_comptable` | varchar(10) | oui | — | micro, petite, moyenne ou grande (EF-M01-05) |
| `etat` | varchar(20) | non | non_lie | non_lie, invitation_en_cours, lie ou lien_termine (S126) |
| `lien_id` | bigint | oui | — | lien avec la société cliente, une fois lié |
| `dossier_entreprise_id` | bigint | oui | — | pour un foyer fiscal : le dossier de l'entreprise du dirigeant |
| `archive_le` | timestamptz | oui | — | fin de mission, après l'export complet (EF-M01-13) |
| `cree_par` | bigint | non | — | compte du cabinet qui l'a créé |
| `cree_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
  - dossiers_cabinet_siren : (societe_id, siren) où siren IS NOT NULL
  - (uuid)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, lien_id) → liens_cabinet (cabinet_id, id)
  - (societe_id, dossier_entreprise_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, cree_par) → users (societe_id, id)
- Contraintes : 
  - `dossiers_cabinet_nature_connue` : `nature IN ('entreprise', 'foyer_fiscal')`
  - `dossiers_cabinet_siren_d_une_entreprise` : `(nature = 'foyer_fiscal') = (siren IS NULL)`
  - `dossiers_cabinet_etat_connu` : `etat IN ('non_lie', 'invitation_en_cours', 'lie', 'lien_termine')`
  - `dossiers_cabinet_lien_d_un_dossier_lie` : `(etat IN ('lie', 'lien_termine')) = (lien_id IS NOT NULL)`
  - `dossiers_cabinet_referentiel_connu` : `referentiel IN ('pcg', 'bnc', 'sci', 'lmnp', 'associations', 'agricole')`
- Déclencheurs : 
  - `dossiers_cabinet_d_un_cabinet`
  - `dossiers_cabinet_sans_suppression_delete`
  - `dossiers_cabinet_sans_suppression_truncate`
- Le SIREN d'un dossier est unique dans le cabinet seulement, jamais dans tout le logiciel (S71, S122).
- Créer un dossier ne lit jamais les sociétés inscrites ; seul le geste « Inviter sur PILIQI » apprend que le SIREN est inscrit (S126).
- dossiers_cabinet_d_un_cabinet : la société de la ligne est de type cabinet.

### `equipes_dossier`

- Ancien nom : `clients_confies`
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : EquipeDossier · BelongsToSociete
- État : à changer : devient l'équipe du dossier : la ligne vise le dossier (lié ou non) et porte le rôle de la personne sur ce dossier, au lieu du lien
- Étude : à revoir après l'étude de l'équipe du cabinet

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — |  |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `role` | varchar(30) | non | — | signataire, chef_de_mission, comptable, paie, juriste ou acces |
| `user_id` | bigint | non | — |  |
| `confie_par` | bigint | non | — |  |
| `confie_par_nom` | varchar(255) | non | — |  |
| `created_at` | timestamptz | oui | — |  |

- Unicités : 
  - (dossier_id, user_id)
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, confie_par) → users (societe_id, id)
  - (societe_id, user_id) → users (societe_id, id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
- Contraintes : 
  - `equipes_dossier_role_connu` : `role IN ('signataire', 'chef_de_mission', 'comptable', 'paie', 'juriste', 'acces')`
- Déclencheurs : 
  - `equipes_dossier_d_un_compte_du_cabinet`
- Un rôle par personne et par dossier, comme la maquette ; le cumul des rôles du cahier (RG-DR-01) et plusieurs signataires (Q2) sont à revoir après l'étude de l'équipe du cabinet.
- Le client lié lit les seules personnes de l'équipe de son dossier et leur rôle (S128).

### `invitations_cabinet`

- Ancien nom : `invitations_cabinet`
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : InvitationCabinet · BelongsToSociete
- État : à changer : vise le dossier et porte le type d'activité choisi par le cabinet (S72) ; une invitation ouverte au plus par cabinet et par SIREN (S42), déjà en base
- Étude : à revoir après l'étude des types d'activité

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique |
| `societe_id` | bigint | non | — |  |
| `siren` | char(9) | non | — |  |
| `dossier_id` | bigint | non | — | dossier du cabinet pour lequel il invite |
| `type_activite` | varchar(20) | non | — | commerce ou services, choisi par le cabinet, jamais cabinet (S72) |
| `email` | varchar(255) | non | — |  |
| `jeton_hache` | char(64) | non | — | unique |
| `invitee_par` | bigint | non | — |  |
| `invitee_par_nom` | varchar(255) | non | — |  |
| `etat` | varchar(20) | non | — |  |
| `expire_le` | timestamptz | non | — |  |
| `close_le` | timestamptz | oui | — |  |
| `retiree_par` | bigint | oui | — |  |
| `retiree_par_nom` | varchar(255) | oui | — |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - (uuid)
  - (jeton_hache)
  - invitations_cabinet_une_ouverte_par_siren : (societe_id, siren) où etat = 'ouverte'
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, invitee_par) → users (societe_id, id)
  - (societe_id, retiree_par) → users (societe_id, id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
- Contraintes : 
  - `invitations_cabinet_type_connu` : `type_activite IN ('commerce', 'services')`
- Déclencheurs : 
  - `invitations_d_un_cabinet`
- Le client voit le type en lecture seule à l'activation et ne choisit que son mot de passe ; l'adresse de l'invitation devient son adresse de connexion (S72).

### `liens_cabinet`

- Ancien nom : `liens_cabinet`
- Niveau : Lien (société cliente) · portée `SOCIETE`
- Modèle et scope : LienCabinet · BelongsToSociete (la société cliente)
- État : existe

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique |
| `societe_id` | bigint | non | — |  |
| `cabinet_id` | bigint | oui | — |  |
| `siren_cabinet` | char(9) | oui | — |  |
| `denomination_cabinet` | varchar(255) | oui | — |  |
| `origine` | varchar(30) | non | — |  |
| `etat` | varchar(30) | non | — |  |
| `demande_par` | bigint | oui | — |  |
| `demande_par_nom` | varchar(255) | oui | — |  |
| `demande_le` | timestamptz | non | — |  |
| `expire_le` | timestamptz | oui | — |  |
| `jeton_hache` | char(64) | oui | — | unique |
| `repondu_par` | bigint | oui | — |  |
| `repondu_par_nom` | varchar(255) | oui | — |  |
| `repondu_le` | timestamptz | oui | — |  |
| `actif_depuis` | timestamptz | oui | — |  |
| `tous_les_etablissements` | boolean | non | true |  |
| `termine_par` | bigint | oui | — |  |
| `termine_par_nom` | varchar(255) | oui | — |  |
| `termine_le` | timestamptz | oui | — |  |
| `motif_fin` | varchar(30) | oui | — |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - (uuid)
  - (jeton_hache)
  - (societe_id, id)
  - (cabinet_id, id)
  - liens_cabinet_un_cabinet_par_client : (societe_id) où etat IN ('actif', 'declare')
  - liens_cabinet_une_demande_par_paire : (societe_id, cabinet_id) où etat IN ('demande_par_le_cabinet', 'demande_par_le_client')
- Clés étrangères : 
  - societe_id → societes (id)
  - cabinet_id → societes (id)
  - demande_par → users (id) ; clé simple : le compte de la société cliente ou du cabinet, selon le côté qui agit ; gardée par `liens_cabinet_comptes_des_deux_societes`
  - repondu_par → users (id) ; clé simple : le compte de la société cliente ou du cabinet, selon le côté qui agit ; gardée par `liens_cabinet_comptes_des_deux_societes`
  - termine_par → users (id) ; clé simple : le compte de la société cliente ou du cabinet, selon le côté qui agit ; gardée par `liens_cabinet_comptes_des_deux_societes`
- Contraintes : aucune
- Déclencheurs : 
  - `liens_cabinet_declaration_sans_compte_ouvert`
  - `liens_cabinet_sans_suppression_delete`
  - `liens_cabinet_sans_suppression_truncate`
  - `liens_cabinet_tous_les_etablissements_ou_une_selection_liens`
  - `liens_entre_un_cabinet_et_un_client`
  - `liens_cabinet_comptes_des_deux_societes`
- liens_cabinet_comptes_des_deux_societes : refuse un compte (demande_par, repondu_par, termine_par) qui n'est ni de la société cliente (societe_id) ni du cabinet (cabinet_id) du lien.
- cabinet_id vise la société du cabinet (SOCIETES_VISEES) ; unique (cabinet_id, id) rend possibles les clés (cabinet_id, lien_id) des tables du cabinet.
- Un lien actif ou une déclaration n'ouvre aucun écran d'établissement : il ouvre la lecture des pièces que cochent les huit cases, dans les établissements ouverts (tous_les_etablissements ou etablissements_cabinet).

### `autorisations_cabinet`

- Ancien nom : `autorisations_cabinet`
- Niveau : Lien (société cliente) · portée `SOCIETE`
- Modèle et scope : aucun : lue par LienCabinet, société explicite
- État : à changer : la clé autorisation vise referentiel_autorisations_cabinet (huit clés) ; les gardes des paires et des autorisations permises disparaissent, la clé étrangère refuse toute autre valeur

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `societe_id` | bigint | non | — |  |
| `lien_id` | bigint | non | — |  |
| `autorisation` | varchar(60) | non | — |  |

- Unicités : 
  - clé primaire (lien_id, autorisation)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, lien_id) → liens_cabinet (societe_id, id)
  - autorisation → referentiel_autorisations_cabinet (cle)
- Contraintes : aucune
- Déclencheurs : aucun
- Toutes cochées par défaut sauf le téléchargement par période (S70) ; le propriétaire seul les règle (S129).

### `referentiel_autorisations_cabinet`

- Ancien nom : aucun (nouvelle table)
- Niveau : Site (globale) · portée `GLOBALE`
- Modèle et scope : aucun : référentiel
- État : nouvelle
- Source : Décision du 7 décembre 2026 (huit cases) ; RG-M18-07 ; S70
- Rôle : Les huit cases que le client coche pour le cabinet lié ou l'expert-comptable déclaré.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `cle` | varchar(60) | non | — | clé primaire |
| `libelle` | varchar(150) | non | — | libellé de la case |

- Unicités : 
  - clé primaire (cle)
- Clés étrangères : aucune
- Contraintes : aucune
- Déclencheurs : aucun
- Huit lignes, écrites par sa migration de création : factures (toutes celles de l'établissement), paiements, avoirs, clôtures de caisse (toutes), factures d'achat, avoirs fournisseur, charges (« Charges : voir, ajouter, saisir et valider », S131), téléchargement par période.
- Il rend impossible, en base, d'accorder au cabinet la liste des clients, des fournisseurs ou des produits, la saisie d'un achat ou l'ouverture d'un écran d'établissement.

### `partages_dossier`

- Ancien nom : aucun (nouvelle table)
- Niveau : Lien (société cliente) · portée `SOCIETE`
- Modèle et scope : aucun : lue par LienCabinet, société explicite
- État : nouvelle
- Source : S73 (deux jeux d'autorisations du client) ; EF-M18-02 ; section 4.2 du cahier
- Rôle : Le second jeu du client : ce que son dossier partage avec le cabinet lié, hors des pièces des établissements.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `societe_id` | bigint | non | — | société cliente |
| `lien_id` | bigint | non | — | lien avec le cabinet |
| `partage` | varchar(40) | non | — | clé du partage |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - clé primaire (lien_id, partage)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, lien_id) → liens_cabinet (societe_id, id)
  - partage → referentiel_partages_dossier (cle)
- Contraintes : aucune
- Déclencheurs : 
  - `partages_dossier_d_un_lien_actif`

### `referentiel_partages_dossier`

- Ancien nom : aucun (nouvelle table)
- Niveau : Site (globale) · portée `GLOBALE`
- Modèle et scope : aucun : référentiel
- État : nouvelle
- Source : S73
- Rôle : Les cinq partages du dossier.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `cle` | varchar(40) | non | — | clé primaire |
| `libelle` | varchar(150) | non | — |  |

- Unicités : 
  - clé primaire (cle)
- Clés étrangères : aucune
- Contraintes : aucune
- Déclencheurs : aucun
- Cinq lignes, écrites par sa migration de création : banque en lecture seule, justificatifs déposés, factures électroniques reçues, paie, juridique.

### `etablissements_cabinet`

- Ancien nom : `magasins_cabinet`
- Niveau : Lien (société cliente) · portée `SOCIETE`
- Modèle et scope : aucun : lue par LienCabinet, société explicite
- État : existe

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `societe_id` | bigint | non | — |  |
| `lien_id` | bigint | non | — |  |
| `etablissement_id` | bigint | non | — |  |

- Unicités : 
  - clé primaire (lien_id, etablissement_id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, lien_id) → liens_cabinet (societe_id, id)
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `liens_cabinet_tous_les_etablissements_ou_une_selection_etablissements`
  - `etablissements_cabinet_d_un_lien_actif`
- Gardée : elle choisit de quels établissements les pièces entrent sous les huit cases quand le lien n'ouvre pas tous les établissements ; elle n'ouvre plus aucun écran.

### `comptes_expert_comptable`

- Ancien nom : `comptes_expert_comptable`
- Niveau : Lien (société cliente) · portée `SOCIETE`
- Modèle et scope : CompteExpertComptable · BelongsToSociete
- État : existe

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — |  |
| `lien_id` | bigint | non | — |  |
| `user_id` | bigint | non | — | unique |
| `jeton_hache` | char(64) | oui | — | unique |
| `jeton_expire_le` | timestamptz | oui | — |  |
| `mot_de_passe_choisi_le` | timestamptz | oui | — |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - (user_id)
  - (jeton_hache)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, lien_id) → liens_cabinet (societe_id, id)
  - (societe_id, user_id) → users (societe_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `comptes_expert_comptable_coherents`
  - `comptes_expert_comptable_sans_suppression_delete`
  - `comptes_expert_comptable_sans_suppression_truncate`
- L'expert-comptable déclaré lit les pièces sur une page « Ventes et achats » de l'espace de la société, en lecture seule : ni suivi des pièces, ni questions (S77), ni graphique (Q3 B).

## Partie 4 · Ventes et achats vus par le cabinet

L'onglet « Ventes et achats » ne copie aucune pièce : il lit les tables de l'établissement (factures, avoirs, paiements, clôtures de caisse, factures d'achat, avoirs fournisseur) par le lien, les établissements ouverts et les cases. Il n'ajoute que deux tables de lien, pour ce que le cabinet écrit lui-même ; elles sont de la société cliente (S41). Un rachat au livre de police y est une pièce du journal des achats, « Rachat à un particulier », sous la case « Factures d'achat » (S130). L'export CSV d'un journal n'a pas de table : il s'écrit au journal d'audit du client. Aucune table ne garde le nom d'un client ou d'un fournisseur de l'établissement : le nom affiché est celui écrit sur la pièce.

| Table | Niveau | État | Rôle |
| --- | --- | --- | --- |
| `suivis_pieces_cabinet` | Lien et établissement (société cliente) | nouvelle | Le suivi d'une pièce par le cabinet lié : à traiter, question au client, traitée. |
| `questions_pieces` | Lien (société cliente) | nouvelle | Une question du cabinet sur une pièce suivie, et la réponse du client. |

### `suivis_pieces_cabinet`

- Ancien nom : aucun (nouvelle table)
- Niveau : Lien et établissement (société cliente) · portée `SOCIETE`
- Modèle et scope : SuiviPieceCabinet · BelongsToSociete (société cliente), lecture filtrée par les établissements ouverts au lien
- État : nouvelle
- Source : EF-M18-18 ; S41 ; S130 ; cahier, partie 3 de la version du 6 décembre 2026
- Rôle : Le suivi d'une pièce par le cabinet lié : à traiter, question au client, traitée.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société cliente |
| `cabinet_id` | bigint | non | — | société du cabinet du lien |
| `lien_id` | bigint | non | — | lien entre le cabinet et le client |
| `etablissement_id` | bigint | non | — | établissement de la ligne |
| `facture_id` | bigint | oui | — | facture ou ticket de vente |
| `avoir_id` | bigint | oui | — |  |
| `paiement_id` | bigint | oui | — |  |
| `cloture_caisse_id` | bigint | oui | — |  |
| `facture_achat_id` | bigint | oui | — | dont un rachat au livre de police |
| `avoir_fournisseur_id` | bigint | oui | — |  |
| `statut` | varchar(20) | non | a_traiter | a_traiter, question ou traitee |
| `traitee_par` | bigint | oui | — | compte du cabinet qui l'a marquée traitée |
| `traitee_par_nom` | varchar(255) | oui | — | nom du compte, figé |
| `traitee_le` | timestamptz | oui | — |  |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
  - (cabinet_id, id)
  - suivis_pieces_cabinet_une_par_piece : (lien_id, etablissement_id, facture_id, avoir_id, paiement_id, cloture_caisse_id, facture_achat_id, avoir_fournisseur_id) NULLS NOT DISTINCT
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, lien_id) → liens_cabinet (societe_id, id)
  - (cabinet_id, lien_id) → liens_cabinet (cabinet_id, id)
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (etablissement_id, facture_id) → factures (etablissement_id, id)
  - (etablissement_id, avoir_id) → avoirs (etablissement_id, id)
  - (etablissement_id, paiement_id) → paiements (etablissement_id, id)
  - (etablissement_id, cloture_caisse_id) → clotures_caisse (etablissement_id, id)
  - (etablissement_id, facture_achat_id) → factures_achat (etablissement_id, id)
  - (etablissement_id, avoir_fournisseur_id) → avoirs_fournisseur (etablissement_id, id)
  - (cabinet_id, traitee_par) → users (societe_id, id)
  - cabinet_id → societes (id)
- Contraintes : 
  - `suivis_pieces_cabinet_une_seule_piece` : `num_nonnulls(facture_id, avoir_id, paiement_id, cloture_caisse_id, facture_achat_id, avoir_fournisseur_id) = 1`
  - `suivis_pieces_cabinet_statut_connu` : `statut IN ('a_traiter', 'question', 'traitee')`
  - `suivis_pieces_cabinet_traitee_datee` : `(statut = 'traitee') = (traitee_le IS NOT NULL AND traitee_par IS NOT NULL)`
- Déclencheurs : 
  - `suivis_pieces_cabinet_lien_actif_et_case_cochee`
- suivis_pieces_cabinet_lien_actif_et_case_cochee refuse une ligne quand le lien n'est pas actif, l'établissement pas ouvert au lien ou la case de la pièce pas cochée.
- Les tickets d'une journée et les encaissements d'un jour se suivent pièce par pièce : l'écran les regroupe, la base non.

### `questions_pieces`

- Ancien nom : aucun (nouvelle table)
- Niveau : Lien (société cliente) · portée `SOCIETE`
- Modèle et scope : QuestionPiece · BelongsToSociete (société cliente)
- État : nouvelle
- Source : EF-M18-04 ; EF-M18-18 ; S78 ; cahier, partie 3 de la version du 6 décembre 2026
- Rôle : Une question du cabinet sur une pièce suivie, et la réponse du client.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société cliente |
| `cabinet_id` | bigint | non | — | société du cabinet du lien |
| `lien_id` | bigint | non | — | lien entre le cabinet et le client |
| `suivi_piece_id` | bigint | non | — | pièce suivie |
| `texte` | text | non | — | question du cabinet |
| `posee_par` | bigint | non | — | compte du cabinet |
| `posee_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `posee_le` | timestamptz | non | — |  |
| `reponse` | text | oui | — |  |
| `repondue_par` | bigint | oui | — | compte du client qui voit la pièce (S78) |
| `repondue_par_nom` | varchar(255) | oui | — | nom du compte, figé |
| `repondue_le` | timestamptz | oui | — |  |
| `piece_deposee_id` | bigint | oui | — | pièce jointe à la réponse |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
  - (cabinet_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, lien_id) → liens_cabinet (societe_id, id)
  - (cabinet_id, lien_id) → liens_cabinet (cabinet_id, id)
  - (societe_id, suivi_piece_id) → suivis_pieces_cabinet (societe_id, id)
  - (cabinet_id, posee_par) → users (societe_id, id)
  - (societe_id, repondue_par) → users (societe_id, id)
  - (societe_id, piece_deposee_id) → pieces_deposees (societe_id, id)
  - cabinet_id → societes (id)
- Contraintes : 
  - `questions_pieces_reponse_entiere` : `(reponse IS NULL) = (repondue_le IS NULL) AND (reponse IS NULL) = (repondue_par IS NULL)`
- Déclencheurs : 
  - `questions_pieces_reponse_d_un_compte_qui_voit_la_piece`
  - `questions_pieces_texte_fige`
- Répond tout compte de la société qui voit la pièce visée ; un compte ne voit que les questions des pièces qu'il voit (S78).

## Partie 5 · Clients, produits, services, fournisseurs

Les clients, les produits et les services sont d'un établissement ; les fournisseurs sont de la société, partagés par ses établissements, et toute ligne d'un établissement les vise par (societe_id, fournisseur_id) (S123). Un produit naît de la validation d'une facture d'achat, d'un inventaire d'ouverture ou de l'inscription d'un objet au livre de police (S85).

| Table | Niveau | État | Rôle |
| --- | --- | --- | --- |
| `clients` | Établissement | existe | Client · BelongsToEtablissement |
| `fournisseurs` | Société | à changer | la garde des établissements ouverts à l'expert-comptable disparaît ; fournisseurs_jamais_ecrits_par_un_comptable refuse toute écriture d'un compte d'un cabinet ou d'un expert-comptable déclaré (RG-M18-07) |
| `produits` | Établissement | à changer | montants en centimes, coût moyen en dix-millièmes d'euro (S149), taux en centièmes de point ; origine, objet racheté et régime de TVA (cahier, partie 4 du 6 décembre 2026 ; S85, S51) |
| `services` | Établissement | à changer | prix en centimes, taux en centièmes de point |
| `consultations_vies` | Établissement | existe | ConsultationVies · BelongsToEtablissement |

### `clients`

- Ancien nom : `clients`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : Client · BelongsToEtablissement
- État : existe

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `nom` | varchar(150) | non | — |  |
| `type_client` | varchar(20) | non | particulier |  |
| `siren` | varchar(9) | oui | — |  |
| `siret` | varchar(14) | oui | — |  |
| `numero_tva` | varchar(20) | oui | — |  |
| `etabli_en_france` | boolean | non | true |  |
| `identifiant_etranger` | varchar(50) | oui | — |  |
| `adresse` | varchar(255) | oui | — |  |
| `complement_adresse` | varchar(255) | oui | — |  |
| `code_postal` | varchar(10) | oui | — |  |
| `ville` | varchar(100) | oui | — |  |
| `pays` | varchar(2) | non | FR |  |
| `telephone` | varchar(30) | oui | — |  |
| `email` | varchar(150) | oui | — |  |
| `delai_paiement_jours` | smallint | oui | — |  |
| `mode_paiement_prefere` | varchar(20) | oui | — |  |
| `notes` | text | oui | — |  |
| `est_comptoir` | boolean | oui | — |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |
| `deleted_at` | timestamptz | oui | — | archivage |

- Unicités : 
  - (etablissement_id, est_comptoir)
  - (etablissement_id, id)
- Clés étrangères : 
  - etablissement_id → etablissements (id)
- Contraintes : 
  - `clients_delai_paiement_jours_au_moins_0` : `delai_paiement_jours >= 0`
- Déclencheurs : aucun

### `fournisseurs`

- Ancien nom : `fournisseurs`
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : Fournisseur · BelongsToSociete
- État : à changer : la garde des établissements ouverts à l'expert-comptable disparaît ; fournisseurs_jamais_ecrits_par_un_comptable refuse toute écriture d'un compte d'un cabinet ou d'un expert-comptable déclaré (RG-M18-07)

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — |  |
| `nom` | varchar(150) | non | — |  |
| `siret` | varchar(14) | oui | — |  |
| `numero_tva` | varchar(20) | oui | — |  |
| `adresse` | varchar(255) | oui | — |  |
| `complement_adresse` | varchar(255) | oui | — |  |
| `code_postal` | varchar(10) | oui | — |  |
| `ville` | varchar(100) | oui | — |  |
| `pays` | varchar(2) | non | FR |  |
| `telephone` | varchar(30) | oui | — |  |
| `email` | varchar(150) | oui | — |  |
| `cree_par` | bigint | oui | — |  |
| `cree_par_nom` | varchar(255) | oui | — |  |
| `cree_dans_etablissement_id` | bigint | oui | — |  |
| `modifie_par` | bigint | oui | — |  |
| `modifie_par_nom` | varchar(255) | oui | — |  |
| `modifie_dans_etablissement_id` | bigint | oui | — |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |
| `deleted_at` | timestamptz | oui | — | archivage |

- Unicités : 
  - (societe_id, siret)
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, cree_par) → users (societe_id, id)
  - (societe_id, modifie_par) → users (societe_id, id)
  - (societe_id, cree_dans_etablissement_id) → etablissements (societe_id, id)
  - (societe_id, modifie_dans_etablissement_id) → etablissements (societe_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `fournisseurs_archives_par_la_societe`
  - `fournisseurs_created_at_figee`
  - `fournisseurs_cree_dans_etablissement_id_figee`
  - `fournisseurs_cree_par_figee`
  - `fournisseurs_cree_par_nom_figee`
  - `fournisseurs_ecrits_hors_d_un_etablissement`
  - `fournisseurs_sans_suppression_delete`
  - `fournisseurs_sans_suppression_truncate`
  - `fournisseurs_societe_id_figee`
  - `fournisseurs_jamais_ecrits_par_un_comptable`
- Le cabinet n'ouvre pas la liste des fournisseurs ; un nom n'apparaît que tel qu'il est écrit sur la pièce (RG-M18-07).

### `produits`

- Ancien nom : `produits`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : Produit · BelongsToEtablissement
- État : à changer : montants en centimes, coût moyen en dix-millièmes d'euro (S149), taux en centièmes de point ; origine, objet racheté et régime de TVA (cahier, partie 4 du 6 décembre 2026 ; S85, S51)
- Étude : à revoir après l'étude des points de loi S10 à S26 ; à revoir après l'étude des types d'activité

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `societe_id` | bigint | non | — |  |
| `fournisseur_id` | bigint | oui | — |  |
| `reference` | varchar(60) | non | — |  |
| `reference_normalisee` | varchar(60) | non | — |  |
| `code_barres` | varchar(50) | oui | — |  |
| `nom` | varchar(200) | non | — |  |
| `taille` | varchar(20) | oui | — |  |
| `couleur` | varchar(30) | oui | — |  |
| `cmup_ht` | bigint | non | 0 | dix-millièmes d'euro ; était decimal(14,4) |
| `prix_vente_ttc` | bigint | oui | — | centimes ; vide tant qu'il n'est pas fixé, pour un objet d'occasion (S85) ; était decimal(12,2) |
| `taux_tva` | smallint | non | — | centièmes de point (2000 = 20 %) ; était decimal(5,2) |
| `stock_quantite` | integer | non | 0 |  |
| `dernier_mouvement_stock_id` | bigint | oui | — |  |
| `suivi_stock` | boolean | non | true |  |
| `seuil_alerte` | integer | non | 0 |  |
| `origine` | varchar(20) | non | catalogue | catalogue ou livre_de_police |
| `objet_rachete_id` | bigint | oui | — | objet du livre de police dont le produit est né |
| `regime_tva` | varchar(10) | non | normal | normal ou marge (biens d'occasion) |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |
| `deleted_at` | timestamptz | oui | — | archivage |

- Unicités : 
  - (etablissement_id, reference_normalisee)
  - (etablissement_id, id)
  - (objet_rachete_id)
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, fournisseur_id) → fournisseurs (societe_id, id)
  - (etablissement_id, objet_rachete_id) → objets_rachetes (etablissement_id, id)
- Contraintes : 
  - `produits_seuil_alerte_au_moins_0` : `seuil_alerte >= 0`
  - `produits_origine_connue` : `origine IN ('catalogue', 'livre_de_police')`
  - `produits_objet_du_livre` : `(origine = 'livre_de_police') = (objet_rachete_id IS NOT NULL)`
  - `produits_stock_d_un_objet` : `objet_rachete_id IS NULL OR stock_quantite IN (0, 1)`
  - `produits_prix_du_catalogue` : `origine = 'livre_de_police' OR prix_vente_ttc IS NOT NULL`
  - `produits_regime_connu` : `regime_tva IN ('normal', 'marge')`
- Déclencheurs : 
  - `produits_nes_sans_stock`
  - `produits_seulement_avec_des_articles`
  - `produits_stock_par_le_grand_livre`
  - `produits_reference_d_objet_reservee`
- Le régime de la marge (S10) est à revoir après l'étude des points de loi ; produits_seulement_avec_des_articles, après l'étude des types d'activité.
- produits_reference_d_objet_reservee : la forme de référence d'un objet d'occasion est refusée à la saisie manuelle (S51).
- dernier_mouvement_stock_id est une référence polymorphe contrôlée par « Références polymorphes » (mouvements_stock du même établissement).

### `services`

- Ancien nom : `services`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : Service · BelongsToEtablissement
- État : à changer : prix en centimes, taux en centièmes de point

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `nom` | varchar(150) | non | — |  |
| `nom_normalise` | varchar(255) | non | — |  |
| `prix_ttc` | bigint | oui | — | centimes ; était decimal(12,2) |
| `taux_tva` | smallint | oui | — | centièmes de point (2000 = 20 %) ; était decimal(5,2) |
| `frais_accessoires` | boolean | non | false |  |
| `lieu_specifique` | boolean | non | false |  |
| `actif` | boolean | non | true |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - (etablissement_id, nom_normalise)
  - (etablissement_id, id)
- Clés étrangères : 
  - etablissement_id → etablissements (id)
- Contraintes : aucune
- Déclencheurs : aucun
- Un service ne s'archive pas : actif le retire de la caisse et des ventes (S89).

### `consultations_vies`

- Ancien nom : `consultations_vies`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : ConsultationVies · BelongsToEtablissement
- État : existe

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `societe_id` | bigint | non | — | société de son établissement, que tient la clé (societe_id, etablissement_id) : elle lie chaque compte cité à cette société |
| `client_id` | bigint | non | — |  |
| `numero_tva` | varchar(20) | non | — |  |
| `valide` | boolean | non | — |  |
| `nom` | varchar(255) | oui | — |  |
| `adresse` | text | oui | — |  |
| `identifiant_consultation` | varchar(64) | oui | — |  |
| `consultee_le` | timestamptz | non | — |  |
| `consultee_par` | bigint | oui | — |  |
| `consultee_par_nom` | varchar(255) | oui | — |  |
| `reponse` | text | non | — |  |

- Unicités : 
  - (etablissement_id, id)
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, consultee_par) → users (societe_id, id)
  - (etablissement_id, client_id) → clients (etablissement_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `consultations_vies_ajout_seul_delete`
  - `consultations_vies_ajout_seul_truncate`
  - `consultations_vies_ajout_seul_update`

## Partie 6 · Caisse et ventes

Tickets, factures, devis, avoirs, paiements et clôtures, tous d'un établissement. Toute vente se calcule une fois, à son enregistrement, depuis les prix TTC, ligne par ligne ; les montants sont en centimes et rien ne se recalcule ensuite. Les clôtures mensuelle et d'exercice et leur archive signée s'ajoutent (S147). L'argent d'un rachat payé en espèces sort de la caisse de la personne qui l'inscrit (Q4 A). Les acomptes reçus avant la facture (S20) et le dépôt-vente (S23) n'ont pas de table dans le cahier aujourd'hui : ils attendent l'étude des points de loi.

| Table | Niveau | État | Rôle |
| --- | --- | --- | --- |
| `postes_reconnus` | Établissement | existe | PosteReconnu · BelongsToEtablissement |
| `clotures_caisse` | Établissement | à changer | totaux en centimes |
| `clotures_caisse_personnelles` | Établissement | à changer | montants en centimes ; les rachats payés en espèces sortent de la caisse et se comptent à la fermeture (Q4 A) |
| `clotures_caisse_personnelles_factures` | Établissement | existe | aucun : lue par ClotureCaissePersonnelle |
| `clotures_caisse_personnelles_paiements` | Établissement | existe | aucun : lue par ClotureCaissePersonnelle |
| `clotures_caisse_personnelles_rachats` | Établissement | nouvelle | Le rachat payé en espèces que compte une fermeture de caisse. |
| `clotures_periodes` | Établissement | nouvelle | La clôture mensuelle ou d'exercice d'un établissement, qui additionne ses tickets Z enregistrés. |
| `archives_fiscales` | Établissement | nouvelle | L'archive signée d'une clôture d'exercice ou finale, téléchargeable. |
| `devis` | Établissement | à changer | montants en centimes, dont le prix du devis de dépannage |
| `lignes_devis` | Établissement | à changer | montants en centimes, taux et remise en centièmes de point |
| `factures` | Établissement | à changer | totaux en centimes |
| `lignes_facture` | Établissement | à changer | montants en centimes, taux et remise en centièmes de point ; la ligne sur la marge garde sa marge, sa TVA et son taux (cahier, partie 4 du 6 décembre 2026 ; S10) |
| `preuves_operation` | Établissement | existe | PreuveOperation · BelongsToEtablissement |
| `bordereaux_detaxe` | Établissement | existe | BordereauDetaxe · BelongsToEtablissement |
| `visas_detaxe` | Établissement | existe | VisaDetaxe · BelongsToEtablissement |
| `recus_paiement` | Établissement | existe | RecuPaiement · BelongsToEtablissement |
| `paiements` | Établissement | à changer | montant en centimes |
| `paiement_allocations` | Établissement | à changer | montant en centimes |
| `lignes_recu_paiement` | Établissement | à changer | montants en centimes |
| `avoirs` | Établissement | à changer | totaux en centimes |
| `lignes_avoir` | Établissement | à changer | montants en centimes, taux et remise en centièmes de point ; un avoir rend la marge de sa ligne (S10) |
| `avoir_allocations` | Établissement | à changer | montant en centimes |
| `paniers_caisse` | Établissement | existe | PanierCaisse · BelongsToEtablissement |
| `envois_documents` | Établissement | à changer | l'unicité d'une relance se limite à l'établissement (protocole, point 2) |
| `tetes_registre_fiscal` | Établissement | existe | TeteRegistreFiscal · BelongsToEtablissement |
| `enregistrements_fiscaux` | Établissement | existe | EnregistrementFiscal · BelongsToEtablissement |
| `traces_evenements` | Établissement | existe | TraceEvenement · BelongsToEtablissement |
| `actions_traitees` | Établissement | existe | ActionTraitee · BelongsToEtablissement |
| `liens_des_devis` | Établissement | existe | LienDuDevis · BelongsToEtablissement |
| `reponses_des_devis` | Établissement | existe | ReponseDuDevis · BelongsToEtablissement |

### `postes_reconnus`

- Ancien nom : `postes_reconnus`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : PosteReconnu · BelongsToEtablissement
- État : existe

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `societe_id` | bigint | non | — | société de son établissement, que tient la clé (societe_id, etablissement_id) : elle lie chaque compte cité à cette société |
| `nom` | varchar(100) | non | — |  |
| `jeton_hache` | char(64) | non | — | unique |
| `reconnu_par` | bigint | non | — |  |
| `reconnu_par_nom` | varchar(255) | non | — |  |
| `retire_par` | bigint | oui | — |  |
| `retire_par_nom` | varchar(255) | oui | — |  |
| `retire_le` | timestamptz | oui | — |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - (jeton_hache)
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, reconnu_par) → users (societe_id, id)
  - (societe_id, retire_par) → users (societe_id, id)
- Contraintes : aucune
- Déclencheurs : aucun

### `clotures_caisse`

- Ancien nom : `clotures_caisse`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : ClotureCaisse · BelongsToEtablissement
- État : à changer : totaux en centimes

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `societe_id` | bigint | non | — | société de son établissement, que tient la clé (societe_id, etablissement_id) : elle lie chaque compte cité à cette société |
| `cree_par` | bigint | oui | — |  |
| `cree_par_nom` | varchar(255) | oui | — |  |
| `numero` | varchar(40) | non | — |  |
| `date_cloture` | date | non | — |  |
| `nombre_ventes` | integer | non | 0 |  |
| `nombre_avoirs` | integer | non | 0 |  |
| `total_ht` | bigint | non | 0 | centimes ; était decimal(12,2) |
| `total_tva` | bigint | non | 0 | centimes ; était decimal(12,2) |
| `total_ttc` | bigint | non | 0 | centimes ; était decimal(12,2) |
| `recapitulatif` | json | non | — |  |
| `derniere_sequence_vente` | bigint | oui | — |  |
| `derniere_sequence_encaissement` | bigint | oui | — |  |
| `cloturee_a` | timestamptz | non | — |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - (etablissement_id, date_cloture)
  - (etablissement_id, numero)
  - (etablissement_id, id)
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, cree_par) → users (societe_id, id)
- Contraintes : 
  - `clotures_caisse_nombre_ventes_au_moins_0` : `nombre_ventes >= 0`
  - `clotures_caisse_nombre_avoirs_au_moins_0` : `nombre_avoirs >= 0`
- Déclencheurs : 
  - `clotures_caisse_ajout_seul_delete`
  - `clotures_caisse_ajout_seul_truncate`
  - `clotures_caisse_ajout_seul_update`
  - `clotures_caisse_signee`

### `clotures_caisse_personnelles`

- Ancien nom : `clotures_caisse_personnelles`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : ClotureCaissePersonnelle · BelongsToEtablissement
- État : à changer : montants en centimes ; les rachats payés en espèces sortent de la caisse et se comptent à la fermeture (Q4 A)

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `societe_id` | bigint | non | — | société de son établissement, que tient la clé (societe_id, etablissement_id) : elle lie chaque compte cité à cette société |
| `vendeur_id` | bigint | non | — |  |
| `vendeur_nom` | varchar(255) | non | — |  |
| `mode_fermeture` | varchar(20) | non | — |  |
| `fermee_par` | bigint | oui | — |  |
| `fermee_par_nom` | varchar(255) | oui | — |  |
| `periode_debut` | timestamptz | non | — |  |
| `jusqu_au` | timestamptz | non | — |  |
| `cloturee_a` | timestamptz | non | — |  |
| `nombre_ventes` | integer | non | 0 |  |
| `total_ht` | bigint | non | 0 | centimes ; était decimal(12,2) |
| `total_tva` | bigint | non | 0 | centimes ; était decimal(12,2) |
| `total_ttc` | bigint | non | 0 | centimes ; était decimal(12,2) |
| `encaissements` | json | non | — |  |
| `credit_avoir` | bigint | non | 0 | centimes ; était decimal(12,2) |
| `reste_du` | bigint | non | 0 | centimes ; était decimal(12,2) |
| `total_rachats_especes` | bigint | non | 0 | centimes : rachats payés en espèces sortis de cette caisse (Q4 A) |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - (etablissement_id, id)
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, vendeur_id) → users (societe_id, id)
  - (societe_id, fermee_par) → users (societe_id, id)
- Contraintes : 
  - `ccp_auteur_selon_le_mode` : `(mode_fermeture = 'automatique') = (fermee_par IS NULL)`
  - `clotures_caisse_personnelles_nombre_ventes_au_moins_0` : `nombre_ventes >= 0`
  - `clotures_caisse_personnelles_rachats_especes_positifs` : `total_rachats_especes >= 0`
- Déclencheurs : 
  - `clotures_caisse_personnelles_ajout_seul_delete`
  - `clotures_caisse_personnelles_ajout_seul_truncate`
  - `clotures_caisse_personnelles_ajout_seul_update`

### `clotures_caisse_personnelles_factures`

- Ancien nom : `clotures_caisse_personnelles_factures`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : aucun : lue par ClotureCaissePersonnelle
- État : existe

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `etablissement_id` | bigint | non | — |  |
| `facture_id` | bigint | non | — | clé primaire |
| `cloture_caisse_personnelle_id` | bigint | non | — |  |

- Unicités : 
  - clé primaire (facture_id)
- Clés étrangères : 
  - etablissement_id → etablissements (id)
  - (etablissement_id, facture_id) → factures (etablissement_id, id)
  - (etablissement_id, cloture_caisse_personnelle_id) → clotures_caisse_personnelles (etablissement_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `clotures_caisse_personnelles_factures_ajout_seul_delete`
  - `clotures_caisse_personnelles_factures_ajout_seul_truncate`
  - `clotures_caisse_personnelles_factures_ajout_seul_update`

### `clotures_caisse_personnelles_paiements`

- Ancien nom : `clotures_caisse_personnelles_paiements`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : aucun : lue par ClotureCaissePersonnelle
- État : existe

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `etablissement_id` | bigint | non | — |  |
| `paiement_id` | bigint | non | — | clé primaire |
| `cloture_caisse_personnelle_id` | bigint | non | — |  |

- Unicités : 
  - clé primaire (paiement_id)
- Clés étrangères : 
  - etablissement_id → etablissements (id)
  - (etablissement_id, paiement_id) → paiements (etablissement_id, id)
  - (etablissement_id, cloture_caisse_personnelle_id) → clotures_caisse_personnelles (etablissement_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `clotures_caisse_personnelles_paiements_ajout_seul_delete`
  - `clotures_caisse_personnelles_paiements_ajout_seul_truncate`
  - `clotures_caisse_personnelles_paiements_ajout_seul_update`

### `clotures_caisse_personnelles_rachats`

- Ancien nom : aucun (nouvelle table)
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : aucun : lue par ClotureCaissePersonnelle
- État : nouvelle
- Source : Q4 A (réponse de l'éditeur du 7 décembre 2026)
- Rôle : Le rachat payé en espèces que compte une fermeture de caisse.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `etablissement_id` | bigint | non | — | établissement de la ligne |
| `rachat_id` | bigint | non | — | clé primaire : un rachat sort d'une seule caisse |
| `cloture_caisse_personnelle_id` | bigint | non | — | fermeture qui le compte |

- Unicités : 
  - clé primaire (rachat_id)
- Clés étrangères : 
  - etablissement_id → etablissements (id)
  - (etablissement_id, rachat_id) → rachats (etablissement_id, id)
  - (etablissement_id, cloture_caisse_personnelle_id) → clotures_caisse_personnelles (etablissement_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `clotures_caisse_personnelles_rachats_ajout_seul_delete`
  - `clotures_caisse_personnelles_rachats_ajout_seul_truncate`
  - `clotures_caisse_personnelles_rachats_ajout_seul_update`
  - `clotures_caisse_personnelles_rachats_en_especes`
- clotures_caisse_personnelles_rachats_en_especes : le rachat est payé en espèces et inscrit par le vendeur de la caisse.

### `clotures_periodes`

- Ancien nom : aucun (nouvelle table)
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : CloturePeriode · BelongsToEtablissement
- État : nouvelle
- Source : Règle de la caisse (clôtures mensuelle et de l'exercice) ; S147 ; feuille de route, étape 3
- Rôle : La clôture mensuelle ou d'exercice d'un établissement, qui additionne ses tickets Z enregistrés.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — | établissement de la ligne |
| `nature` | varchar(10) | non | — | mensuelle ou exercice |
| `numero` | varchar(40) | non | — | numéro de la suite de l'établissement |
| `periode_debut` | date | non | — | premier jour de la période, dans le calendrier de l'établissement |
| `periode_fin` | date | non | — | dernier jour |
| `premiere_cloture_id` | bigint | non | — | premier ticket Z de la période |
| `derniere_cloture_id` | bigint | non | — | dernier ticket Z de la période |
| `nombre_ventes` | integer | non | 0 |  |
| `nombre_avoirs` | integer | non | 0 |  |
| `total_ht` | bigint | non | 0 | centimes, somme des montants enregistrés |
| `total_tva` | bigint | non | 0 | centimes |
| `total_ttc` | bigint | non | 0 | centimes |
| `recapitulatif` | jsonb | non | — | totaux par taux et par mode de paiement, en centimes |
| `derniere_sequence_vente` | bigint | oui | — | dernier maillon de la chaîne des ventes couvert |
| `cloturee_a` | timestamptz | non | — | instant de la clôture |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (etablissement_id, id)
  - (etablissement_id, numero)
  - (etablissement_id, nature, periode_debut)
- Clés étrangères : 
  - etablissement_id → etablissements (id)
  - (etablissement_id, premiere_cloture_id) → clotures_caisse (etablissement_id, id)
  - (etablissement_id, derniere_cloture_id) → clotures_caisse (etablissement_id, id)
- Contraintes : 
  - `clotures_periodes_nature_connue` : `nature IN ('mensuelle', 'exercice')`
  - `clotures_periodes_dans_l_ordre` : `periode_debut <= periode_fin`
  - `clotures_periodes_nombres_positifs` : `nombre_ventes >= 0 AND nombre_avoirs >= 0`
- Déclencheurs : 
  - `clotures_periodes_ajout_seul_delete`
  - `clotures_periodes_ajout_seul_truncate`
  - `clotures_periodes_ajout_seul_update`
  - `clotures_periodes_signee`
- clotures_periodes_signee : la clôture est signée dans enregistrements_fiscaux, comme clotures_caisse_signee.
- À la fermeture définitive d'un établissement et à la résiliation de la société, les clôtures finales s'écrivent sans attendre la fin de la période.

### `archives_fiscales`

- Ancien nom : aucun (nouvelle table)
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : ArchiveFiscale · BelongsToEtablissement
- État : nouvelle
- Source : Règle de la caisse (archive signée) ; S147 ; feuille de route, étape 3
- Rôle : L'archive signée d'une clôture d'exercice ou finale, téléchargeable.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — | établissement de la ligne |
| `cloture_periode_id` | bigint | non | — | clôture qu'elle archive |
| `chemin` | varchar(255) | non | — | emplacement privé du fichier |
| `taille` | bigint | non | — | octets |
| `empreinte` | char(64) | non | — | SHA-256 du fichier |
| `signature` | varchar(200) | non | — | signature de l'empreinte |
| `algorithme` | varchar(10) | non | — |  |
| `cle_id` | char(64) | non | — | clé de signature |
| `version_module` | varchar(10) | non | — |  |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (etablissement_id, id)
  - (cloture_periode_id)
- Clés étrangères : 
  - etablissement_id → etablissements (id)
  - (etablissement_id, cloture_periode_id) → clotures_periodes (etablissement_id, id)
- Contraintes : 
  - `archives_fiscales_taille_positive` : `taille >= 0`
- Déclencheurs : 
  - `archives_fiscales_ajout_seul_delete`
  - `archives_fiscales_ajout_seul_truncate`
  - `archives_fiscales_ajout_seul_update`

### `devis`

- Ancien nom : `devis`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : Devis · BelongsToEtablissement
- État : à changer : montants en centimes, dont le prix du devis de dépannage

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `client_id` | bigint | non | — |  |
| `type_client` | varchar(20) | non | — |  |
| `franchise_en_base` | boolean | non | false |  |
| `nature_operation` | varchar(40) | non | vente_france |  |
| `livraison_adresse` | varchar(255) | oui | — |  |
| `livraison_complement` | varchar(255) | oui | — |  |
| `livraison_code_postal` | varchar(10) | oui | — |  |
| `livraison_ville` | varchar(100) | oui | — |  |
| `livraison_pays` | varchar(2) | oui | — |  |
| `transport_par` | varchar(20) | oui | — |  |
| `date_operation_debut` | date | oui | — |  |
| `date_operation_fin` | date | oui | — |  |
| `lieu_d_intervention` | varchar(500) | oui | — |  |
| `signe_chez_le_client` | boolean | non | false |  |
| `depannage_a_domicile` | boolean | oui | — |  |
| `prix_du_devis_de_depannage` | bigint | oui | — | centimes ; était decimal(10,2) |
| `numero` | varchar(40) | oui | — |  |
| `statut` | varchar(20) | non | brouillon |  |
| `date_emission` | timestamptz | oui | — |  |
| `accepte_le` | timestamptz | oui | — |  |
| `emetteur_fige` | json | oui | — |  |
| `date_validite` | date | oui | — |  |
| `devise` | varchar(3) | non | EUR |  |
| `conditions_paiement` | text | oui | — |  |
| `notes` | text | oui | — |  |
| `total_ht` | bigint | non | 0 | centimes ; était decimal(12,2) |
| `total_tva` | bigint | non | 0 | centimes ; était decimal(12,2) |
| `total_ttc` | bigint | non | 0 | centimes ; était decimal(12,2) |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |
| `deleted_at` | timestamptz | oui | — | archivage |

- Unicités : 
  - (etablissement_id, numero)
  - (etablissement_id, id)
- Clés étrangères : 
  - etablissement_id → etablissements (id)
  - (etablissement_id, client_id) → clients (etablissement_id, id)
- Contraintes : 
  - `devis_depannage_d_un_particulier` : `(lieu_d_intervention IS NULL AND NOT signe_chez_le_client) OR type_client = 'particulier'`
  - `devis_prix_du_devis_de_depannage` : `prix_du_devis_de_depannage IS NULL OR (depannage_a_domicile IS NOT DISTINCT FROM TRUE AND prix_du_devis_de_depannage > 0)`
  - `devis_sans_depannage_sans_lieu` : `depannage_a_domicile IS DISTINCT FROM FALSE OR (lieu_d_intervention IS NULL AND NOT signe_chez_le_client)`
  - `devis_periode_de_l_operation` : `date_operation_debut IS NULL OR (date_operation_fin IS NOT NULL AND date_operation_debut < date_operation_fin)`
- Déclencheurs : 
  - `garde_regime_tva_devis`

### `lignes_devis`

- Ancien nom : `lignes_devis`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : LigneDevis · BelongsToEtablissement
- État : à changer : montants en centimes, taux et remise en centièmes de point

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `devis_id` | bigint | non | — |  |
| `produit_id` | bigint | oui | — |  |
| `service_id` | bigint | oui | — |  |
| `nature` | varchar(10) | non | — |  |
| `description` | varchar(255) | non | — |  |
| `reference` | varchar(60) | oui | — |  |
| `quantite` | integer | non | — |  |
| `prix_unitaire_ht` | bigint | non | — | millionièmes d'euro, précision à trancher (voir « Écarts sans décision ») ; était decimal(18,6) |
| `prix_unitaire_ttc` | bigint | non | — | centimes ; était decimal(12,2) |
| `taux_tva` | smallint | non | — | centièmes de point (2000 = 20 %) ; était decimal(5,2) |
| `taux_tva_du_prix` | smallint | non | — | centièmes de point (2000 = 20 %) ; était decimal(5,2) |
| `remise_pourcentage` | smallint | non | 0 | centièmes de point (2000 = 20 %) ; était decimal(5,2) |
| `montant_ht` | bigint | non | — | centimes ; était decimal(12,2) |
| `montant_tva` | bigint | non | — | centimes ; était decimal(12,2) |
| `montant_ttc` | bigint | non | — | centimes ; était decimal(12,2) |
| `ordre` | smallint | non | 0 |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : aucune autre que la clé primaire
- Clés étrangères : 
  - etablissement_id → etablissements (id)
  - (etablissement_id, devis_id) → devis (etablissement_id, id) ; en cascade
  - (etablissement_id, produit_id) → produits (etablissement_id, id)
  - (etablissement_id, service_id) → services (etablissement_id, id)
- Contraintes : 
  - `lignes_devis_quantite_au_moins_1` : `quantite >= 1`
- Déclencheurs : aucun

### `factures`

- Ancien nom : `factures`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : Facture · BelongsToEtablissement
- État : à changer : totaux en centimes
- Étude : à revoir après l'étude des types d'activité

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `societe_id` | bigint | non | — | société de son établissement, que tient la clé (societe_id, etablissement_id) : elle lie chaque compte cité à cette société |
| `client_id` | bigint | non | — |  |
| `devis_id` | bigint | oui | — |  |
| `devis_numero` | varchar(40) | oui | — |  |
| `devis_accepte_le` | date | oui | — |  |
| `facture_rectifiee_id` | bigint | oui | — |  |
| `type_client` | varchar(20) | non | — |  |
| `franchise_en_base` | boolean | non | false |  |
| `nature_operation` | varchar(40) | non | vente_france |  |
| `livraison_adresse` | varchar(255) | oui | — |  |
| `livraison_complement` | varchar(255) | oui | — |  |
| `livraison_code_postal` | varchar(10) | oui | — |  |
| `livraison_ville` | varchar(100) | oui | — |  |
| `livraison_pays` | varchar(2) | oui | — |  |
| `transport_par` | varchar(20) | oui | — |  |
| `date_operation_debut` | date | oui | — |  |
| `date_operation_fin` | date | oui | — |  |
| `consultation_vies_id` | bigint | oui | — |  |
| `client_nom` | varchar(150) | oui | — |  |
| `client_adresse` | varchar(255) | oui | — |  |
| `client_complement_adresse` | varchar(255) | oui | — |  |
| `client_code_postal` | varchar(10) | oui | — |  |
| `client_ville` | varchar(100) | oui | — |  |
| `client_pays` | varchar(2) | oui | — |  |
| `client_siren` | varchar(9) | oui | — |  |
| `client_siret` | varchar(14) | oui | — |  |
| `client_numero_tva` | varchar(20) | oui | — |  |
| `client_identifiant_etranger` | varchar(50) | oui | — |  |
| `client_etabli_en_france` | boolean | oui | — |  |
| `cloture_caisse_id` | bigint | oui | — |  |
| `cree_par` | bigint | oui | — |  |
| `cree_par_nom` | varchar(255) | oui | — |  |
| `numero` | varchar(40) | oui | — |  |
| `statut` | varchar(30) | non | brouillon |  |
| `date_emission` | timestamptz | oui | — |  |
| `date_echeance` | date | oui | — |  |
| `devise` | varchar(3) | non | EUR |  |
| `conditions_paiement` | text | oui | — |  |
| `notes` | text | oui | — |  |
| `total_ht` | bigint | non | 0 | centimes ; était decimal(12,2) |
| `total_tva` | bigint | non | 0 | centimes ; était decimal(12,2) |
| `total_ttc` | bigint | non | 0 | centimes ; était decimal(12,2) |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - (etablissement_id, numero)
  - (etablissement_id, id)
  - (facture_rectifiee_id)
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, cree_par) → users (societe_id, id)
  - (etablissement_id, facture_rectifiee_id) → factures (etablissement_id, id)
  - (etablissement_id, client_id) → clients (etablissement_id, id)
  - (etablissement_id, devis_id) → devis (etablissement_id, id)
  - (etablissement_id, consultation_vies_id) → consultations_vies (etablissement_id, id)
  - (etablissement_id, cloture_caisse_id) → clotures_caisse (etablissement_id, id)
- Contraintes : 
  - `factures_devis_d_origine` : `(devis_id IS NULL AND devis_numero IS NULL AND devis_accepte_le IS NULL) OR (devis_id IS NOT NULL AND devis_numero IS NOT NULL AND devis_accepte_le IS NOT NULL)`
  - `factures_periode_de_l_operation` : `date_operation_debut IS NULL OR (date_operation_fin IS NOT NULL AND date_operation_debut < date_operation_fin)`
- Déclencheurs : 
  - `factures_cloture_caisse_id_figee`
  - `garde_documents_emis_factures`
  - `garde_vente_factures`
- garde_vente_factures refuse une vente au nom du propriétaire, d'un compte d'un cabinet ou d'un expert-comptable déclaré ; le propriétaire qui vend est à revoir après l'étude des types d'activité.

### `lignes_facture`

- Ancien nom : `lignes_facture`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : LigneFacture · BelongsToEtablissement
- État : à changer : montants en centimes, taux et remise en centièmes de point ; la ligne sur la marge garde sa marge, sa TVA et son taux (cahier, partie 4 du 6 décembre 2026 ; S10)
- Étude : à revoir après l'étude des points de loi S10 à S26

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `facture_id` | bigint | non | — |  |
| `produit_id` | bigint | oui | — |  |
| `service_id` | bigint | oui | — |  |
| `nature` | varchar(10) | non | — |  |
| `description` | varchar(255) | non | — |  |
| `reference` | varchar(60) | oui | — |  |
| `quantite` | integer | non | — |  |
| `prix_unitaire_ht` | bigint | non | — | millionièmes d'euro, précision à trancher (voir « Écarts sans décision ») ; était decimal(18,6) |
| `prix_unitaire_ttc` | bigint | non | — | centimes ; était decimal(12,2) |
| `taux_tva` | smallint | non | — | centièmes de point (2000 = 20 %) ; était decimal(5,2) |
| `taux_tva_du_prix` | smallint | non | — | centièmes de point (2000 = 20 %) ; était decimal(5,2) |
| `remise_pourcentage` | smallint | non | 0 | centièmes de point (2000 = 20 %) ; était decimal(5,2) |
| `montant_ht` | bigint | non | — | centimes ; était decimal(12,2) |
| `montant_tva` | bigint | non | — | centimes ; était decimal(12,2) |
| `montant_ttc` | bigint | non | — | centimes ; était decimal(12,2) |
| `regime_tva` | varchar(10) | non | normal | normal ou marge |
| `prix_achat_objet` | bigint | oui | — | centimes : prix d'achat de l'objet d'occasion vendu sur la marge |
| `montant_marge` | bigint | oui | — | centimes : prix de vente TTC moins le prix d'achat, enregistré une fois |
| `ordre` | smallint | non | 0 |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - (etablissement_id, id)
- Clés étrangères : 
  - etablissement_id → etablissements (id)
  - (etablissement_id, facture_id) → factures (etablissement_id, id) ; en cascade
  - (etablissement_id, produit_id) → produits (etablissement_id, id)
  - (etablissement_id, service_id) → services (etablissement_id, id)
- Contraintes : 
  - `lignes_facture_quantite_au_moins_1` : `quantite >= 1`
  - `lignes_facture_regime_connu` : `regime_tva IN ('normal', 'marge')`
  - `lignes_facture_marge_d_un_objet` : `(regime_tva = 'marge') = (prix_achat_objet IS NOT NULL AND montant_marge IS NOT NULL)`
- Déclencheurs : 
  - `garde_documents_emis_lignes_facture`
- Le calcul de la marge (S10 : taux du territoire, base sans les frais de remise en état, marge négative non compensée) est à revoir après l'étude des points de loi.

### `preuves_operation`

- Ancien nom : `preuves_operation`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : PreuveOperation · BelongsToEtablissement
- État : existe

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `societe_id` | bigint | non | — | société de son établissement, que tient la clé (societe_id, etablissement_id) : elle lie chaque compte cité à cette société |
| `facture_id` | bigint | non | — |  |
| `type` | varchar(30) | non | — |  |
| `reference` | varchar(100) | non | — |  |
| `date_document` | date | oui | — |  |
| `emetteur` | varchar(150) | oui | — |  |
| `note_par` | bigint | oui | — |  |
| `note_par_nom` | varchar(255) | oui | — |  |
| `created_at` | timestamptz | non | — |  |

- Unicités : aucune autre que la clé primaire
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, note_par) → users (societe_id, id)
  - (etablissement_id, facture_id) → factures (etablissement_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `preuves_operation_ajout_seul_delete`
  - `preuves_operation_ajout_seul_truncate`
  - `preuves_operation_ajout_seul_update`

### `bordereaux_detaxe`

- Ancien nom : `bordereaux_detaxe`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : BordereauDetaxe · BelongsToEtablissement
- État : existe

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `societe_id` | bigint | non | — | société de son établissement, que tient la clé (societe_id, etablissement_id) : elle lie chaque compte cité à cette société |
| `facture_id` | bigint | non | — |  |
| `numero` | varchar(30) | non | — |  |
| `note_par` | bigint | oui | — |  |
| `note_par_nom` | varchar(255) | oui | — |  |
| `created_at` | timestamptz | non | — |  |

- Unicités : 
  - (etablissement_id, id)
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, note_par) → users (societe_id, id)
  - (etablissement_id, facture_id) → factures (etablissement_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `bordereaux_detaxe_ajout_seul_delete`
  - `bordereaux_detaxe_ajout_seul_truncate`
  - `bordereaux_detaxe_ajout_seul_update`

### `visas_detaxe`

- Ancien nom : `visas_detaxe`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : VisaDetaxe · BelongsToEtablissement
- État : existe

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `societe_id` | bigint | non | — | société de son établissement, que tient la clé (societe_id, etablissement_id) : elle lie chaque compte cité à cette société |
| `bordereau_detaxe_id` | bigint | non | — |  |
| `date_visa` | date | non | — |  |
| `note_par` | bigint | oui | — |  |
| `note_par_nom` | varchar(255) | oui | — |  |
| `created_at` | timestamptz | non | — |  |

- Unicités : 
  - (etablissement_id, bordereau_detaxe_id)
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, note_par) → users (societe_id, id)
  - (etablissement_id, bordereau_detaxe_id) → bordereaux_detaxe (etablissement_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `visas_detaxe_ajout_seul_delete`
  - `visas_detaxe_ajout_seul_truncate`
  - `visas_detaxe_ajout_seul_update`

### `recus_paiement`

- Ancien nom : `recus_paiement`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : RecuPaiement · BelongsToEtablissement
- État : existe

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `societe_id` | bigint | non | — | société de son établissement, que tient la clé (societe_id, etablissement_id) : elle lie chaque compte cité à cette société |
| `client_id` | bigint | non | — |  |
| `numero` | varchar(40) | non | — |  |
| `nature` | varchar(20) | non | — |  |
| `recu_le` | date | non | — |  |
| `emetteur` | json | non | — |  |
| `cree_par` | bigint | oui | — |  |
| `cree_par_nom` | varchar(255) | oui | — |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - (etablissement_id, numero)
  - (etablissement_id, id)
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, cree_par) → users (societe_id, id)
  - (etablissement_id, client_id) → clients (etablissement_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `recus_paiement_ajout_seul_delete`
  - `recus_paiement_ajout_seul_truncate`
  - `recus_paiement_ajout_seul_update`

### `paiements`

- Ancien nom : `paiements`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : Paiement · BelongsToEtablissement
- État : à changer : montant en centimes
- Étude : à revoir après l'étude des points de loi S10 à S26

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `societe_id` | bigint | non | — | société de son établissement, que tient la clé (societe_id, etablissement_id) : elle lie chaque compte cité à cette société |
| `client_id` | bigint | non | — |  |
| `mode_paiement` | varchar(20) | non | — |  |
| `montant` | bigint | non | — | centimes ; était decimal(12,2) |
| `reference` | varchar(100) | oui | — |  |
| `notes` | text | oui | — |  |
| `recu_le` | date | non | — |  |
| `cree_par` | bigint | oui | — |  |
| `cree_par_nom` | varchar(255) | oui | — |  |
| `contre_passe_paiement_id` | bigint | oui | — | unique |
| `recu_paiement_id` | bigint | oui | — |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - (contre_passe_paiement_id)
  - (etablissement_id, id)
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, cree_par) → users (societe_id, id)
  - (etablissement_id, client_id) → clients (etablissement_id, id)
  - (etablissement_id, contre_passe_paiement_id) → paiements (etablissement_id, id)
  - (etablissement_id, recu_paiement_id) → recus_paiement (etablissement_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `garde_vente_paiements`
  - `paiements_ajout_seul_delete`
  - `paiements_ajout_seul_truncate`
  - `paiements_ajout_seul_update`
- Les acomptes reçus avant la facture (S20) sont à revoir après l'étude des points de loi ; aucune table ne les porte aujourd'hui.

### `paiement_allocations`

- Ancien nom : `paiement_allocations`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : PaiementAllocation · BelongsToEtablissement
- État : à changer : montant en centimes

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `paiement_id` | bigint | non | — |  |
| `facture_id` | bigint | non | — |  |
| `montant_alloue` | bigint | non | — | centimes ; était decimal(12,2) |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - (paiement_id, facture_id)
- Clés étrangères : 
  - etablissement_id → etablissements (id)
  - (etablissement_id, paiement_id) → paiements (etablissement_id, id)
  - (etablissement_id, facture_id) → factures (etablissement_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `paiement_allocations_ajout_seul_delete`
  - `paiement_allocations_ajout_seul_truncate`
  - `paiement_allocations_ajout_seul_update`

### `lignes_recu_paiement`

- Ancien nom : `lignes_recu_paiement`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : LigneRecuPaiement · BelongsToEtablissement
- État : à changer : montants en centimes

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `recu_paiement_id` | bigint | non | — |  |
| `facture_id` | bigint | non | — |  |
| `montant` | bigint | non | — | centimes ; était decimal(12,2) |
| `credit` | bigint | non | — | centimes ; était decimal(12,2) |
| `reste_du` | bigint | non | — | centimes ; était decimal(12,2) |
| `ordre` | smallint | non | — |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - (recu_paiement_id, facture_id)
- Clés étrangères : 
  - etablissement_id → etablissements (id)
  - (etablissement_id, recu_paiement_id) → recus_paiement (etablissement_id, id)
  - (etablissement_id, facture_id) → factures (etablissement_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `lignes_recu_paiement_ajout_seul_delete`
  - `lignes_recu_paiement_ajout_seul_truncate`
  - `lignes_recu_paiement_ajout_seul_update`

### `avoirs`

- Ancien nom : `avoirs`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : Avoir · BelongsToEtablissement
- État : à changer : totaux en centimes

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `societe_id` | bigint | non | — | société de son établissement, que tient la clé (societe_id, etablissement_id) : elle lie chaque compte cité à cette société |
| `client_id` | bigint | non | — |  |
| `type_client` | varchar(20) | non | — |  |
| `franchise_en_base` | boolean | non | false |  |
| `nature_operation` | varchar(40) | non | vente_france |  |
| `motif_regularisation` | varchar(30) | oui | — |  |
| `client_nom` | varchar(150) | oui | — |  |
| `client_adresse` | varchar(255) | oui | — |  |
| `client_complement_adresse` | varchar(255) | oui | — |  |
| `client_code_postal` | varchar(10) | oui | — |  |
| `client_ville` | varchar(100) | oui | — |  |
| `client_pays` | varchar(2) | oui | — |  |
| `client_siren` | varchar(9) | oui | — |  |
| `client_siret` | varchar(14) | oui | — |  |
| `client_numero_tva` | varchar(20) | oui | — |  |
| `client_identifiant_etranger` | varchar(50) | oui | — |  |
| `client_etabli_en_france` | boolean | oui | — |  |
| `cloture_caisse_id` | bigint | oui | — |  |
| `cree_par` | bigint | oui | — |  |
| `cree_par_nom` | varchar(255) | oui | — |  |
| `numero` | varchar(40) | oui | — |  |
| `statut` | varchar(20) | non | brouillon |  |
| `date_emission` | timestamptz | oui | — |  |
| `devise` | varchar(3) | non | EUR |  |
| `motif` | text | oui | — |  |
| `total_ht` | bigint | non | 0 | centimes ; était decimal(12,2) |
| `total_tva` | bigint | non | 0 | centimes ; était decimal(12,2) |
| `total_ttc` | bigint | non | 0 | centimes ; était decimal(12,2) |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - (etablissement_id, numero)
  - (etablissement_id, id)
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, cree_par) → users (societe_id, id)
  - (etablissement_id, client_id) → clients (etablissement_id, id)
  - (etablissement_id, cloture_caisse_id) → clotures_caisse (etablissement_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `avoirs_cloture_caisse_id_figee`
  - `garde_documents_emis_avoirs`

### `lignes_avoir`

- Ancien nom : `lignes_avoir`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : LigneAvoir · BelongsToEtablissement
- État : à changer : montants en centimes, taux et remise en centièmes de point ; un avoir rend la marge de sa ligne (S10)
- Étude : à revoir après l'étude des points de loi S10 à S26

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `avoir_id` | bigint | non | — |  |
| `ligne_facture_id` | bigint | oui | — |  |
| `produit_id` | bigint | oui | — |  |
| `nature` | varchar(10) | non | — |  |
| `description` | varchar(255) | non | — |  |
| `reference` | varchar(60) | oui | — |  |
| `quantite` | integer | non | — |  |
| `prix_unitaire_ht` | bigint | non | — | millionièmes d'euro, précision à trancher (voir « Écarts sans décision ») ; était decimal(18,6) |
| `prix_unitaire_ttc` | bigint | non | — | centimes ; était decimal(12,2) |
| `taux_tva` | smallint | non | — | centièmes de point (2000 = 20 %) ; était decimal(5,2) |
| `taux_tva_du_prix` | smallint | non | — | centièmes de point (2000 = 20 %) ; était decimal(5,2) |
| `remise_pourcentage` | smallint | non | 0 | centièmes de point (2000 = 20 %) ; était decimal(5,2) |
| `montant_ht` | bigint | non | — | centimes ; était decimal(12,2) |
| `montant_tva` | bigint | non | — | centimes ; était decimal(12,2) |
| `montant_ttc` | bigint | non | — | centimes ; était decimal(12,2) |
| `regime_tva` | varchar(10) | non | normal | normal ou marge, repris de la ligne de facture |
| `prix_achat_objet` | bigint | oui | — | centimes, repris de la ligne de facture |
| `montant_marge` | bigint | oui | — | centimes : la marge que l'avoir rend |
| `ordre` | smallint | non | 0 |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : aucune autre que la clé primaire
- Clés étrangères : 
  - etablissement_id → etablissements (id)
  - (etablissement_id, avoir_id) → avoirs (etablissement_id, id) ; en cascade
  - (etablissement_id, ligne_facture_id) → lignes_facture (etablissement_id, id)
  - (etablissement_id, produit_id) → produits (etablissement_id, id)
- Contraintes : 
  - `lignes_avoir_quantite_au_moins_1` : `quantite >= 1`
  - `lignes_avoir_regime_connu` : `regime_tva IN ('normal', 'marge')`
  - `lignes_avoir_marge_d_un_objet` : `(regime_tva = 'marge') = (prix_achat_objet IS NOT NULL AND montant_marge IS NOT NULL)`
- Déclencheurs : 
  - `garde_documents_emis_lignes_avoir`

### `avoir_allocations`

- Ancien nom : `avoir_allocations`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : AvoirAllocation · BelongsToEtablissement
- État : à changer : montant en centimes

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `avoir_id` | bigint | non | — |  |
| `facture_id` | bigint | non | — |  |
| `paiement_id` | bigint | oui | — |  |
| `montant_alloue` | bigint | non | — | centimes ; était decimal(12,2) |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - (avoir_id, facture_id, paiement_id)
  - avoir_allocations_emission_unique : (avoir_id, facture_id) où paiement_id IS NULL
- Clés étrangères : 
  - etablissement_id → etablissements (id)
  - (etablissement_id, avoir_id) → avoirs (etablissement_id, id)
  - (etablissement_id, facture_id) → factures (etablissement_id, id)
  - (etablissement_id, paiement_id) → paiements (etablissement_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `avoir_allocations_ajout_seul_delete`
  - `avoir_allocations_ajout_seul_truncate`
  - `avoir_allocations_ajout_seul_update`

### `paniers_caisse`

- Ancien nom : `paniers_caisse`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : PanierCaisse · BelongsToEtablissement
- État : existe

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `societe_id` | bigint | non | — | société de son établissement, que tient la clé (societe_id, etablissement_id) : elle lie chaque compte cité à cette société |
| `user_id` | bigint | non | — |  |
| `client_id` | bigint | oui | — |  |
| `jeton` | uuid | non | — |  |
| `lignes` | json | non | — |  |
| `prix_arretes` | json | non | — |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - (etablissement_id, user_id)
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, user_id) → users (societe_id, id)
  - (etablissement_id, client_id) → clients (etablissement_id, id)
- Contraintes : aucune
- Déclencheurs : aucun

### `envois_documents`

- Ancien nom : `envois_documents`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : EnvoiDocument · BelongsToEtablissement
- État : à changer : l'unicité d'une relance se limite à l'établissement (protocole, point 2)

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `societe_id` | bigint | non | — | société de son établissement, que tient la clé (societe_id, etablissement_id) : elle lie chaque compte cité à cette société |
| `document_type` | varchar(255) | non | — | référence polymorphe |
| `document_id` | bigint | non | — | référence polymorphe |
| `destinataire` | varchar(254) | non | — |  |
| `objet` | varchar(255) | non | — |  |
| `message` | text | oui | — |  |
| `nature` | varchar(20) | non | — |  |
| `niveau_relance` | smallint | oui | — |  |
| `statut` | varchar(20) | non | en_attente |  |
| `erreur` | varchar(500) | oui | — |  |
| `tentatives` | smallint | non | 0 |  |
| `derniere_erreur` | varchar(255) | oui | — |  |
| `prochaine_tentative_le` | timestamptz | oui | — |  |
| `envoye_par` | bigint | oui | — |  |
| `envoye_par_nom` | varchar(255) | oui | — |  |
| `envoye_le` | timestamptz | oui | — |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - (etablissement_id, id)
  - envois_documents_relance_unique : (etablissement_id, document_type, document_id, niveau_relance)
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, envoye_par) → users (societe_id, id)
- Contraintes : 
  - `envois_documents_niveau_relance_au_moins_0` : `niveau_relance >= 0`
  - `envois_documents_tentatives_au_moins_0` : `tentatives >= 0`
- Déclencheurs : aucun

### `tetes_registre_fiscal`

- Ancien nom : `tetes_registre_fiscal`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : TeteRegistreFiscal · BelongsToEtablissement
- État : existe

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — | unique |
| `dernier_horodatage` | timestamptz | oui | — |  |
| `chaines` | json | oui | — |  |
| `version_module` | varchar(10) | oui | — |  |
| `cle_id` | char(64) | oui | — |  |
| `derniere_journee_cloturee` | date | oui | — |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - (etablissement_id)
- Clés étrangères : 
  - etablissement_id → etablissements (id)
- Contraintes : aucune
- Déclencheurs : aucun

### `enregistrements_fiscaux`

- Ancien nom : `enregistrements_fiscaux`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : EnregistrementFiscal · BelongsToEtablissement
- État : existe
- Étude : à revoir après l'étude des points de loi S10 à S26

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `societe_id` | bigint | non | — | société de son établissement, que tient la clé (societe_id, etablissement_id) : elle lie chaque compte cité à cette société |
| `chaine` | varchar(20) | non | — |  |
| `sequence` | bigint | non | — |  |
| `type` | varchar(30) | non | — |  |
| `document_type` | varchar(40) | oui | — |  |
| `document_id` | bigint | oui | — |  |
| `operateur_id` | bigint | oui | — |  |
| `horodatage` | timestamptz | non | — |  |
| `contenu` | text | non | — |  |
| `signature_precedente` | varchar(200) | oui | — |  |
| `signature` | varchar(200) | non | — |  |
| `algorithme` | varchar(10) | non | — |  |
| `cle_id` | char(64) | non | — |  |
| `version_module` | varchar(10) | non | — |  |
| `created_at` | timestamptz | non | — |  |

- Unicités : 
  - (etablissement_id, chaine, sequence)
  - (etablissement_id, id)
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, operateur_id) → users (societe_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `enregistrements_fiscaux_ajout_seul_delete`
  - `enregistrements_fiscaux_ajout_seul_truncate`
  - `enregistrements_fiscaux_ajout_seul_update`
  - `garde_regime_tva_enregistrements_fiscaux`
  - `garde_vente_enregistrements_fiscaux`
- S12 : le journal des événements continue d'inscrire chaque lecture des pièces de l'établissement par le cabinet lié ou l'expert-comptable déclaré (événement 130) ; operateur_id peut donc citer leur compte. À revoir après l'étude des points de loi.

### `traces_evenements`

- Ancien nom : `traces_evenements`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : TraceEvenement · BelongsToEtablissement
- État : existe

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `enregistrement_fiscal_id` | bigint | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `ip` | varchar(45) | oui | — |  |
| `agent_utilisateur` | varchar(255) | oui | — |  |
| `expire_le` | timestamptz | non | — |  |
| `created_at` | timestamptz | non | — |  |

- Unicités : 
  - clé primaire (enregistrement_fiscal_id)
- Clés étrangères : 
  - etablissement_id → etablissements (id)
  - (etablissement_id, enregistrement_fiscal_id) → enregistrements_fiscaux (etablissement_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `traces_evenements_effacement_apres_expiration_delete`
  - `traces_evenements_effacement_apres_expiration_truncate`
  - `traces_evenements_effacement_apres_expiration_update`

### `actions_traitees`

- Ancien nom : `actions_traitees`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : ActionTraitee · BelongsToEtablissement
- État : à changer : societe_id s'ajoute ; user_id devient une clé composée vers un compte de la même société

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société de l'établissement |
| `etablissement_id` | bigint | non | — |  |
| `jeton` | uuid | non | — | secret : jeton de la demande |
| `action` | varchar(40) | non | — |  |
| `user_id` | bigint | non | — |  |
| `empreinte_demande` | char(64) | non | — | secret : empreinte de la demande |
| `resultat_type` | varchar(40) | oui | — | nom de NomsPolymorphes |
| `resultat_id` | bigint | oui | — |  |
| `created_at` | timestamptz | non | — |  |

- Unicités : 
  - (etablissement_id, jeton)
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, user_id) → users (societe_id, id)
- Contraintes : aucune
- Déclencheurs : aucun
- user_id est une clé composée vers un compte de la société de l'établissement : la ligne porte societe_id, celle de son établissement, que tient la clé (societe_id, etablissement_id) ; le serveur n'y écrit que le compte de la session, et la base refuse le compte d'une autre société (un compte d'un cabinet n'ouvre jamais l'établissement d'un client). « Comptes cités » vérifie chaque nuit que le compte n'est pas un expert-comptable et qu'un compte de membre l'est de cet établissement.
- Un jeton déjà traité ne rend son résultat qu'après les mêmes contrôles de portée et d'autorisation qu'une demande neuve (`paiements-et-avoirs.md`) : un compte qui ne voit plus la cible ou n'a plus le droit reçoit exactement la réponse d'une demande neuve.

### `liens_des_devis`

- Ancien nom : `liens_des_devis`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : LienDuDevis · BelongsToEtablissement
- État : existe

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `societe_id` | bigint | non | — | société de son établissement, que tient la clé (societe_id, etablissement_id) : elle lie chaque compte cité à cette société |
| `devis_id` | bigint | non | — |  |
| `envoi_document_id` | bigint | non | — |  |
| `jeton_hache` | char(64) | non | — | unique |
| `retire_le` | timestamptz | oui | — |  |
| `retire_par` | bigint | oui | — |  |
| `retire_par_nom` | varchar(255) | oui | — |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - (jeton_hache)
  - (envoi_document_id)
  - (etablissement_id, id)
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, retire_par) → users (societe_id, id)
  - (etablissement_id, devis_id) → devis (etablissement_id, id)
  - (etablissement_id, envoi_document_id) → envois_documents (etablissement_id, id)
- Contraintes : aucune
- Déclencheurs : aucun

### `reponses_des_devis`

- Ancien nom : `reponses_des_devis`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : ReponseDuDevis · BelongsToEtablissement
- État : existe

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `devis_id` | bigint | non | — |  |
| `lien_du_devis_id` | bigint | non | — | unique |
| `reponse` | varchar(20) | non | — |  |
| `signataire` | varchar(150) | oui | — |  |
| `motif` | varchar(1000) | oui | — |  |
| `reference` | varchar(40) | oui | — |  |
| `debut_avant_la_fin_du_delai` | boolean | oui | — |  |
| `empreinte_du_devis` | char(64) | non | — |  |
| `created_at` | timestamptz | non | — |  |

- Unicités : 
  - (lien_du_devis_id)
  - (etablissement_id, id)
  - (etablissement_id, reference)
- Clés étrangères : 
  - etablissement_id → etablissements (id)
  - (etablissement_id, devis_id) → devis (etablissement_id, id)
  - (etablissement_id, lien_du_devis_id) → liens_des_devis (etablissement_id, id)
- Contraintes : 
  - `reponses_des_devis_reponse` : `(reponse = 'acceptation' AND signataire IS NOT NULL AND motif IS NULL AND reference IS NOT NULL) OR (reponse = 'refus' AND signataire IS NULL AND reference IS NULL AND debut_avant_la_fin_du_delai IS NULL)`
- Déclencheurs : 
  - `reponses_des_devis_ajout_seul_delete`
  - `reponses_des_devis_ajout_seul_truncate`
  - `reponses_des_devis_ajout_seul_update`

## Partie 7 · Achats et stock

Un achat garde les montants qu'écrit la facture du fournisseur (S149). Une facture d'achat a trois sources : la saisie, l'API et le livre de police (S85). Le grand livre du stock est en ajout seul ; chaque mouvement désigne le document de son établissement qui le justifie. Aucun compte d'un cabinet ni de l'expert-comptable déclaré n'y écrit : la société saisit ses factures d'achat, le cabinet les lit (RG-M18-07).

| Table | Niveau | État | Rôle |
| --- | --- | --- | --- |
| `factures_achat` | Établissement | à changer | totaux en centimes, escompte en centièmes de point ; la facture du livre naît validée, sans fournisseur, avec son rachat (S48, S85) ; nouvelle garde d'auteur |
| `lignes_achat` | Établissement | à changer | montants en centimes, taux et remise en centièmes de point ; une ligne est un produit, un lot d'occasion ou un objet du livre (cahier, partie 4 du 6 décembre 2026) |
| `avoirs_fournisseur` | Établissement | à changer | totaux en centimes ; nouvelle garde d'auteur |
| `lignes_avoir_fournisseur` | Établissement | à changer | montants en centimes, taux et remise en centièmes de point |
| `taux_factures_achat` | Établissement | à changer | montants en centimes, taux en centièmes de point |
| `taux_avoirs_fournisseur` | Établissement | à changer | montants en centimes, taux en centièmes de point |
| `pieces_fournisseur` | Établissement | à changer | nouvelle garde d'auteur |
| `inventaires_ouverture` | Établissement | à changer | valeur en centimes ; nouvelle garde d'auteur |
| `lignes_inventaire_ouverture` | Établissement | à changer | coût en dix-millièmes d'euro, valeur en centimes ; une ligne peut être un objet d'occasion au régime de la marge (S50) |
| `mouvements_stock` | Établissement | à changer | coût en dix-millièmes d'euro ; une seule entrée par objet du livre (RG-OCC-01) ; nouvelle garde d'auteur |

### `factures_achat`

- Ancien nom : `factures_achat`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : FactureAchat · BelongsToEtablissement
- État : à changer : totaux en centimes, escompte en centièmes de point ; la facture du livre naît validée, sans fournisseur, avec son rachat (S48, S85) ; nouvelle garde d'auteur
- Étude : à revoir après l'étude des types d'activité

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `societe_id` | bigint | non | — |  |
| `fournisseur_id` | bigint | oui | — | fournisseur de la société ; vide seulement pour une facture née du livre de police |
| `fournisseur_nom` | varchar(150) | oui | — |  |
| `fournisseur_siret` | varchar(14) | oui | — |  |
| `fournisseur_numero_tva` | varchar(20) | oui | — |  |
| `fournisseur_adresse` | varchar(255) | oui | — |  |
| `fournisseur_complement_adresse` | varchar(255) | oui | — |  |
| `fournisseur_code_postal` | varchar(10) | oui | — |  |
| `fournisseur_ville` | varchar(100) | oui | — |  |
| `fournisseur_pays` | varchar(2) | oui | — |  |
| `vendeur_nom` | varchar(150) | oui | — | pour une facture née du livre : le nom du vendeur particulier, écrit sur la pièce |
| `rachat_id` | bigint | oui | — | rachat d'un particulier dont la facture est née |
| `cree_par` | bigint | oui | — |  |
| `cree_par_nom` | varchar(255) | oui | — |  |
| `source` | varchar(20) | non | manuelle |  |
| `numero` | varchar(40) | oui | — |  |
| `numero_fournisseur` | varchar(60) | oui | — |  |
| `statut` | varchar(20) | non | brouillon |  |
| `date_facture` | date | oui | — |  |
| `date_validation` | timestamptz | oui | — |  |
| `rang_validation` | bigint | oui | — |  |
| `repere_grand_livre` | bigint | oui | — |  |
| `devise` | varchar(3) | non | EUR |  |
| `notes` | text | oui | — |  |
| `total_ht` | bigint | non | 0 | centimes ; était decimal(12,2) |
| `total_tva` | bigint | non | 0 | centimes ; était decimal(12,2) |
| `total_ttc` | bigint | non | 0 | centimes ; était decimal(12,2) |
| `tva_a_verifier` | boolean | non | false |  |
| `piece_manquante` | boolean | non | false |  |
| `escompte_pourcentage` | smallint | non | 0 | centièmes de point (2000 = 20 %) ; était decimal(5,2) |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - (etablissement_id, numero)
  - (etablissement_id, rang_validation)
  - (etablissement_id, id)
  - (rachat_id)
- Clés étrangères : 
  - (societe_id, cree_par) → users (societe_id, id)
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, fournisseur_id) → fournisseurs (societe_id, id)
  - (etablissement_id, rachat_id) → rachats (etablissement_id, id)
- Contraintes : 
  - `factures_achat_identite_du_fournisseur` : `(statut <> 'validee' AND fournisseur_nom IS NULL AND fournisseur_siret IS NULL AND fournisseur_numero_tva IS NULL AND fournisseur_adresse IS NULL AND fournisseur_complement_adresse IS NULL AND fournisseur_code_postal IS NULL AND fournisseur_ville IS NULL AND fournisseur_pays IS NULL) OR (statut = 'validee' AND fournisseur_nom IS NOT NULL AND fournisseur_pays IS NOT NULL)`
  - `factures_achat_source_connue` : `source IN ('manuelle', 'api', 'livre_de_police')`
  - `factures_achat_nee_du_livre` : `(source = 'livre_de_police') = (rachat_id IS NOT NULL) AND (source = 'livre_de_police') = (fournisseur_id IS NULL) AND (vendeur_nom IS NULL OR source = 'livre_de_police')`
- Déclencheurs : 
  - `factures_achat_fournisseur_fige`
  - `factures_achat_repere_grand_livre_figee`
  - `factures_achat_seulement_avec_des_articles`
  - `factures_achat_auteur_de_l_etablissement`
- Décision du 7 décembre 2026 : factures_achat_auteur_de_l_etablissement refuse un auteur qui n'est pas un compte de la société de l'établissement, ou qui est un collaborateur d'un cabinet ou un expert-comptable déclaré ; elle remplace etablissements_ouverts_a_l_expert_comptable, qui laissait un comptable écrire dans un établissement ouvert.
- Une facture visée par un rachat ne se modifie plus ; une correction au livre crée une mention de correction qui corrige le coût et justifie le mouvement de stock (S47).

### `lignes_achat`

- Ancien nom : `lignes_achat`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : LigneAchat · BelongsToEtablissement
- État : à changer : montants en centimes, taux et remise en centièmes de point ; une ligne est un produit, un lot d'occasion ou un objet du livre (cahier, partie 4 du 6 décembre 2026)

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `facture_achat_id` | bigint | non | — |  |
| `produit_id` | bigint | oui | — |  |
| `nouveau_produit` | json | oui | — |  |
| `type` | varchar(20) | non | produit | produit, lot_occasion ou objet_occasion |
| `objet_rachete_id` | bigint | oui | — | objet inscrit au livre, pour une ligne objet_occasion |
| `description` | varchar(255) | non | — |  |
| `reference` | varchar(60) | oui | — |  |
| `quantite` | integer | non | — |  |
| `prix_unitaire_ht` | bigint | non | — | millionièmes d'euro, précision à trancher (voir « Écarts sans décision ») ; était decimal(18,6) |
| `taux_tva` | smallint | non | — | centièmes de point (2000 = 20 %) ; était decimal(5,2) |
| `remise_pourcentage` | smallint | non | 0 | centièmes de point (2000 = 20 %) ; était decimal(5,2) |
| `montant_ht_saisi` | bigint | oui | — | centimes ; était decimal(12,2) |
| `montant_ht` | bigint | non | — | centimes ; était decimal(12,2) |
| `montant_tva` | bigint | non | — | centimes ; était decimal(12,2) |
| `montant_ttc` | bigint | non | — | centimes ; était decimal(12,2) |
| `ordre` | smallint | non | 0 |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - (etablissement_id, id)
  - (objet_rachete_id)
- Clés étrangères : 
  - etablissement_id → etablissements (id)
  - (etablissement_id, facture_achat_id) → factures_achat (etablissement_id, id) ; en cascade
  - (etablissement_id, produit_id) → produits (etablissement_id, id)
  - (etablissement_id, objet_rachete_id) → objets_rachetes (etablissement_id, id)
- Contraintes : 
  - `lignes_achat_quantite_au_moins_1` : `quantite >= 1`
  - `lignes_achat_type_connu` : `type IN ('produit', 'lot_occasion', 'objet_occasion')`
  - `lignes_achat_lot` : `type <> 'lot_occasion' OR (quantite = 1 AND produit_id IS NULL AND reference IS NULL AND nouveau_produit IS NULL)`
  - `lignes_achat_objet` : `(type = 'objet_occasion') = (objet_rachete_id IS NOT NULL) AND (type <> 'objet_occasion' OR taux_tva = 0)`
- Déclencheurs : 
  - `lignes_achat_stock_coherent`
- Seule une ligne produit fait entrer du stock à la validation ; l'objet d'occasion entre une fois, par son inscription au livre (RG-OCC-01).

### `avoirs_fournisseur`

- Ancien nom : `avoirs_fournisseur`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : AvoirFournisseur · BelongsToEtablissement
- État : à changer : totaux en centimes ; nouvelle garde d'auteur

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `societe_id` | bigint | non | — | société de son établissement, que tient la clé (societe_id, etablissement_id) : elle lie chaque compte cité à cette société |
| `facture_achat_id` | bigint | non | — |  |
| `cree_par` | bigint | oui | — |  |
| `cree_par_nom` | varchar(255) | oui | — |  |
| `source` | varchar(20) | non | manuelle |  |
| `numero` | varchar(40) | oui | — |  |
| `numero_fournisseur` | varchar(60) | oui | — |  |
| `statut` | varchar(20) | non | brouillon |  |
| `date_emission` | timestamptz | oui | — |  |
| `devise` | varchar(3) | non | EUR |  |
| `motif` | text | oui | — |  |
| `total_ht` | bigint | non | 0 | centimes ; était decimal(12,2) |
| `total_tva` | bigint | non | 0 | centimes ; était decimal(12,2) |
| `total_ttc` | bigint | non | 0 | centimes ; était decimal(12,2) |
| `tva_a_verifier` | boolean | non | false |  |
| `piece_manquante` | boolean | non | false |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - (etablissement_id, numero)
  - (etablissement_id, id)
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, cree_par) → users (societe_id, id)
  - (etablissement_id, facture_achat_id) → factures_achat (etablissement_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `avoirs_fournisseur_seulement_avec_des_articles`
  - `avoirs_fournisseur_auteur_de_l_etablissement`
- Décision du 7 décembre 2026 : avoirs_fournisseur_auteur_de_l_etablissement refuse un auteur qui n'est pas un compte de la société de l'établissement, ou qui est un collaborateur d'un cabinet ou un expert-comptable déclaré ; elle remplace etablissements_ouverts_a_l_expert_comptable, qui laissait un comptable écrire dans un établissement ouvert.
- Un avoir sur une ligne de lot rend la part pas encore inscrite, sans mouvement, ou un objet inscrit désigné, avec une sortie de stock et une mention au livre (S150).

### `lignes_avoir_fournisseur`

- Ancien nom : `lignes_avoir_fournisseur`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : LigneAvoirFournisseur · BelongsToEtablissement
- État : à changer : montants en centimes, taux et remise en centièmes de point

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `avoir_fournisseur_id` | bigint | non | — |  |
| `ligne_achat_id` | bigint | non | — |  |
| `produit_id` | bigint | non | — |  |
| `description` | varchar(255) | non | — |  |
| `reference` | varchar(60) | oui | — |  |
| `quantite` | integer | non | — |  |
| `prix_unitaire_ht` | bigint | non | — | millionièmes d'euro, précision à trancher (voir « Écarts sans décision ») ; était decimal(18,6) |
| `taux_tva` | smallint | non | — | centièmes de point (2000 = 20 %) ; était decimal(5,2) |
| `remise_pourcentage` | smallint | non | 0 | centièmes de point (2000 = 20 %) ; était decimal(5,2) |
| `montant_ht_saisi` | bigint | oui | — | centimes ; était decimal(12,2) |
| `montant_ht` | bigint | non | — | centimes ; était decimal(12,2) |
| `montant_tva` | bigint | non | — | centimes ; était decimal(12,2) |
| `montant_ttc` | bigint | non | — | centimes ; était decimal(12,2) |
| `ordre` | smallint | non | 0 |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : aucune autre que la clé primaire
- Clés étrangères : 
  - etablissement_id → etablissements (id)
  - (etablissement_id, avoir_fournisseur_id) → avoirs_fournisseur (etablissement_id, id) ; en cascade
  - (etablissement_id, ligne_achat_id) → lignes_achat (etablissement_id, id)
  - (etablissement_id, produit_id) → produits (etablissement_id, id)
- Contraintes : 
  - `lignes_avoir_fournisseur_quantite_au_moins_1` : `quantite >= 1`
- Déclencheurs : aucun

### `taux_factures_achat`

- Ancien nom : `taux_factures_achat`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : TauxFactureAchat · BelongsToEtablissement (par EstUnTauxDuFournisseur)
- État : à changer : montants en centimes, taux en centièmes de point

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `societe_id` | bigint | non | — | société de son établissement, que tient la clé (societe_id, etablissement_id) : elle lie chaque compte cité à cette société |
| `facture_achat_id` | bigint | non | — |  |
| `taux_tva` | smallint | non | — | centièmes de point (2000 = 20 %) ; était decimal(5,2) |
| `base_ht` | bigint | non | — | centimes ; était decimal(12,2) |
| `montant_tva` | bigint | non | — | centimes ; était decimal(12,2) |
| `montant_tva_calcule` | bigint | non | — | centimes ; était decimal(12,2) |
| `montant_tva_saisi` | bigint | oui | — | centimes ; était decimal(12,2) |
| `ecart_confirme_par` | bigint | oui | — |  |
| `ecart_confirme_par_nom` | varchar(255) | oui | — |  |
| `ecart_confirme_le` | timestamptz | oui | — |  |
| `ecart_confirme_empreinte` | char(64) | oui | — |  |
| `ordre` | smallint | non | 0 |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - (facture_achat_id, taux_tva)
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, ecart_confirme_par) → users (societe_id, id)
  - (etablissement_id, facture_achat_id) → factures_achat (etablissement_id, id) ; en cascade
- Contraintes : aucune
- Déclencheurs : aucun

### `taux_avoirs_fournisseur`

- Ancien nom : `taux_avoirs_fournisseur`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : TauxAvoirFournisseur · BelongsToEtablissement (par EstUnTauxDuFournisseur)
- État : à changer : montants en centimes, taux en centièmes de point

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `societe_id` | bigint | non | — | société de son établissement, que tient la clé (societe_id, etablissement_id) : elle lie chaque compte cité à cette société |
| `avoir_fournisseur_id` | bigint | non | — |  |
| `taux_tva` | smallint | non | — | centièmes de point (2000 = 20 %) ; était decimal(5,2) |
| `base_ht` | bigint | non | — | centimes ; était decimal(12,2) |
| `montant_tva` | bigint | non | — | centimes ; était decimal(12,2) |
| `montant_tva_calcule` | bigint | non | — | centimes ; était decimal(12,2) |
| `montant_tva_saisi` | bigint | oui | — | centimes ; était decimal(12,2) |
| `ecart_confirme_par` | bigint | oui | — |  |
| `ecart_confirme_par_nom` | varchar(255) | oui | — |  |
| `ecart_confirme_le` | timestamptz | oui | — |  |
| `ecart_confirme_empreinte` | char(64) | oui | — |  |
| `ordre` | smallint | non | 0 |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - (avoir_fournisseur_id, taux_tva)
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, ecart_confirme_par) → users (societe_id, id)
  - (etablissement_id, avoir_fournisseur_id) → avoirs_fournisseur (etablissement_id, id) ; en cascade
- Contraintes : aucune
- Déclencheurs : aucun

### `pieces_fournisseur`

- Ancien nom : `pieces_fournisseur`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : PieceDuFournisseur · BelongsToEtablissement
- État : à changer : nouvelle garde d'auteur
- Étude : à revoir après l'étude des points de loi S10 à S26

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique |
| `etablissement_id` | bigint | non | — |  |
| `societe_id` | bigint | non | — | société de son établissement, que tient la clé (societe_id, etablissement_id) : elle lie chaque compte cité à cette société |
| `facture_achat_id` | bigint | oui | — |  |
| `avoir_fournisseur_id` | bigint | oui | — |  |
| `nom` | varchar(255) | non | — |  |
| `type_mime` | varchar(30) | non | — |  |
| `taille` | integer | non | — |  |
| `empreinte` | varchar(64) | non | — |  |
| `chemin` | varchar(255) | non | — |  |
| `analysee_le` | timestamptz | non | — |  |
| `bloquee_le` | timestamptz | oui | — |  |
| `menace` | varchar(255) | oui | — |  |
| `ajoutee_par` | bigint | oui | — |  |
| `ajoutee_par_nom` | varchar(255) | oui | — |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - (uuid)
  - (facture_achat_id, empreinte)
  - (avoir_fournisseur_id, empreinte)
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, ajoutee_par) → users (societe_id, id)
  - (etablissement_id, facture_achat_id) → factures_achat (etablissement_id, id)
  - (etablissement_id, avoir_fournisseur_id) → avoirs_fournisseur (etablissement_id, id)
- Contraintes : 
  - `pieces_fournisseur_taille_au_moins_0` : `taille >= 0`
- Déclencheurs : 
  - `pieces_fournisseur_effacees_d_un_brouillon_seulement`
  - `pieces_fournisseur_jamais_modifiees`
  - `pieces_fournisseur_un_seul_document`
  - `pieces_fournisseur_auteur_de_l_etablissement`
- Décision du 7 décembre 2026 : pieces_fournisseur_auteur_de_l_etablissement refuse un auteur qui n'est pas un compte de la société de l'établissement, ou qui est un collaborateur d'un cabinet ou un expert-comptable déclaré ; elle remplace etablissements_ouverts_a_l_expert_comptable, qui laissait un comptable écrire dans un établissement ouvert.
- S26 : garder l'original tel qu'il est reçu, à côté de la copie nettoyée, est à revoir après l'étude des points de loi.

### `inventaires_ouverture`

- Ancien nom : `inventaires_ouverture`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : InventaireOuverture · BelongsToEtablissement
- État : à changer : valeur en centimes ; nouvelle garde d'auteur

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `societe_id` | bigint | non | — | société de son établissement, que tient la clé (societe_id, etablissement_id) : elle lie chaque compte cité à cette société |
| `cree_par` | bigint | oui | — |  |
| `cree_par_nom` | varchar(255) | oui | — |  |
| `valide_par` | bigint | oui | — |  |
| `valide_par_nom` | varchar(255) | oui | — |  |
| `numero` | varchar(40) | oui | — |  |
| `statut` | varchar(20) | non | brouillon |  |
| `date_validation` | timestamptz | oui | — |  |
| `notes` | text | oui | — |  |
| `valeur_ht` | bigint | non | 0 | centimes ; était decimal(14,2) |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - (etablissement_id, numero)
  - (etablissement_id, id)
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, cree_par) → users (societe_id, id)
  - (societe_id, valide_par) → users (societe_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `inventaires_ouverture_seulement_avec_des_articles`
  - `inventaires_ouverture_auteur_de_l_etablissement`
- Décision du 7 décembre 2026 : inventaires_ouverture_auteur_de_l_etablissement refuse un auteur qui n'est pas un compte de la société de l'établissement, ou qui est un collaborateur d'un cabinet ou un expert-comptable déclaré ; elle remplace etablissements_ouverts_a_l_expert_comptable, qui laissait un comptable écrire dans un établissement ouvert.

### `lignes_inventaire_ouverture`

- Ancien nom : `lignes_inventaire_ouverture`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : LigneInventaireOuverture · BelongsToEtablissement
- État : à changer : coût en dix-millièmes d'euro, valeur en centimes ; une ligne peut être un objet d'occasion au régime de la marge (S50)
- Étude : à revoir après l'étude des points de loi S10 à S26

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `inventaire_ouverture_id` | bigint | non | — |  |
| `produit_id` | bigint | oui | — |  |
| `nouveau_produit` | json | oui | — |  |
| `description` | varchar(255) | non | — |  |
| `reference` | varchar(60) | oui | — |  |
| `quantite` | integer | non | — |  |
| `cout_unitaire_ht` | bigint | non | — | dix-millièmes d'euro ; était decimal(18,6) |
| `suivi_stock` | boolean | non | — |  |
| `valeur_ht` | bigint | non | — | centimes ; était decimal(14,2) |
| `regime_tva` | varchar(10) | non | normal | normal ou marge : un objet d'occasion déjà en stock (S50) |
| `numero_ancien_livre` | varchar(30) | oui | — | son numéro dans l'ancien livre de police |
| `ordre` | smallint | non | 0 |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : aucune autre que la clé primaire
- Clés étrangères : 
  - etablissement_id → etablissements (id)
  - (etablissement_id, inventaire_ouverture_id) → inventaires_ouverture (etablissement_id, id) ; en cascade
  - (etablissement_id, produit_id) → produits (etablissement_id, id)
- Contraintes : 
  - `lignes_inventaire_ouverture_quantite_au_moins_1` : `quantite >= 1`
  - `lignes_inventaire_ouverture_regime_connu` : `regime_tva IN ('normal', 'marge')`
  - `lignes_inventaire_ouverture_objet_d_occasion` : `regime_tva = 'normal' OR (quantite = 1 AND numero_ancien_livre IS NOT NULL)`
- Déclencheurs : aucun

### `mouvements_stock`

- Ancien nom : `mouvements_stock`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : MouvementStock · BelongsToEtablissement
- État : à changer : coût en dix-millièmes d'euro ; une seule entrée par objet du livre (RG-OCC-01) ; nouvelle garde d'auteur

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `societe_id` | bigint | non | — | société de son établissement, que tient la clé (societe_id, etablissement_id) : elle lie chaque compte cité à cette société |
| `produit_id` | bigint | non | — |  |
| `type` | varchar(30) | non | — |  |
| `quantite` | integer | non | — |  |
| `cout_unitaire_ht` | bigint | oui | — | dix-millièmes d'euro ; était decimal(14,4) |
| `source_type` | varchar(255) | oui | — | référence polymorphe |
| `source_id` | bigint | oui | — | référence polymorphe |
| `objet_rachete_id` | bigint | oui | — | pour l'entrée d'un objet inscrit au livre : son objet |
| `survenu_le` | timestamptz | non | — |  |
| `cree_par` | bigint | oui | — |  |
| `cree_par_nom` | varchar(255) | oui | — |  |
| `note` | text | oui | — |  |
| `created_at` | timestamptz | non | — |  |

- Unicités : 
  - (objet_rachete_id)
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, cree_par) → users (societe_id, id)
  - (etablissement_id, produit_id) → produits (etablissement_id, id)
  - (etablissement_id, objet_rachete_id) → objets_rachetes (etablissement_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `mouvements_stock_achat_coherent`
  - `mouvements_stock_ajout_seul_delete`
  - `mouvements_stock_ajout_seul_truncate`
  - `mouvements_stock_ajout_seul_update`
  - `mouvements_stock_auteur_du_document`
  - `mouvements_stock_compte`
  - `mouvements_stock_justifies`
  - `mouvements_stock_auteur_de_l_etablissement`
- Décision du 7 décembre 2026 : mouvements_stock_auteur_de_l_etablissement refuse un auteur qui n'est pas un compte de la société de l'établissement, ou qui est un collaborateur d'un cabinet ou un expert-comptable déclaré ; elle remplace etablissements_ouverts_a_l_expert_comptable, qui laissait un comptable écrire dans un établissement ouvert.
- source_type et source_id désignent le document de l'établissement qui justifie le mouvement : facture d'achat validée, inventaire d'ouverture, vente, avoir, avoir fournisseur, mention de correction du livre (S47) ; mouvements_stock_justifies le vérifie.

## Partie 8 · Livre de police

La déclaration préalable appartient à la société ; le livre, ses rachats et leurs objets appartiennent à un seul établissement. Le cabinet n'écrit rien au livre et ne le lit pas : chaque rachat est une pièce du journal des achats, lue sous la case « Factures d'achat », avec le bon de rachat signé ; le cabinet ne voit ni la page du livre, ni le registre des objets, ni le numéro ou la copie de la pièce d'identité du vendeur (S130). Les prix sont en centimes entiers (S151). Le registre des objets est une vue des produits d'occasion, pas un second stock (S49).

| Table | Niveau | État | Rôle |
| --- | --- | --- | --- |
| `declarations_prealables` | Société | nouvelle | Le récépissé de la déclaration de l'activité à la préfecture ; l'ancienne reste quand une nouvelle la remplace. |
| `pieces_declaration_prealable` | Société | nouvelle | Le fichier du récépissé ; remplacé sans être effacé. |
| `livres_police` | Établissement | nouvelle | Le livre de police d'un établissement, ouvert par le propriétaire après la déclaration préalable. |
| `rachats` | Établissement | nouvelle | Une ligne du livre : le rachat d'un ou plusieurs objets à un vendeur, numéroté sans trou par établissement. |
| `objets_rachetes` | Établissement | nouvelle | Un objet d'un rachat : un rachat en lot en compte jusqu'à vingt. |
| `mentions_rachat` | Établissement | nouvelle | Une mention datée sous une ligne du livre : un complément, ou une correction qui justifie un mouvement de stock. |
| `pieces_rachat` | Établissement | nouvelle | Une pièce d'un rachat : photo de l'objet, bon signé ou copie de la pièce d'identité. |
| `presentations_livre` | Établissement | nouvelle | Une présentation du livre aux autorités : le PDF daté produit, aussi au journal d'audit. |
| `controles_livre_cabinet` | Lien et établissement (société cliente) | supprimée | Table du cahier du 6 décembre 2026, jamais créée. Le bouton « Marquer contrôlé » devient l'état « Traitée » de suivis_pieces_cabinet, et le cabinet ne lit plus le livre (S130, décision du 7 décembre 2026). |

### `declarations_prealables`

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : DeclarationPrealable · BelongsToSociete
- État : nouvelle
- Source : Cahier, section 4.7 et partie 4 du 6 décembre 2026 ; code pénal, art. R. 321-1
- Rôle : Le récépissé de la déclaration de l'activité à la préfecture ; l'ancienne reste quand une nouvelle la remplace.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société de la ligne |
| `numero_recepisse` | varchar(50) | non | — | numéro du récépissé |
| `date_recepisse` | date | non | — |  |
| `prefecture` | varchar(150) | non | — | préfecture ou sous-préfecture |
| `remplacee_par` | bigint | oui | — | déclaration qui la remplace |
| `saisie_par` | bigint | non | — | propriétaire ou administrateur de toute la société |
| `saisie_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (societe_id, id)
  - declarations_prealables_une_en_cours : (societe_id) où remplacee_par IS NULL
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, remplacee_par) → declarations_prealables (societe_id, id)
  - (societe_id, saisie_par) → users (societe_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `declarations_prealables_sans_suppression_delete`
  - `declarations_prealables_sans_suppression_truncate`
  - `declarations_prealables_seule_la_remplacante`
- declarations_prealables_seule_la_remplacante : seule remplacee_par se pose, une fois ; aucune autre colonne ne change.

### `pieces_declaration_prealable`

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : PieceDeclarationPrealable · BelongsToSociete
- État : nouvelle
- Source : Cahier, partie 4 du 6 décembre 2026 ; S114
- Étude : à revoir après l'étude des points de loi S10 à S26
- Rôle : Le fichier du récépissé ; remplacé sans être effacé.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société de la ligne |
| `declaration_id` | bigint | non | — | déclaration du récépissé |
| `nom` | varchar(255) | non | — | nom du fichier reçu |
| `type_mime` | varchar(30) | non | — | type contrôlé |
| `taille` | integer | non | — | octets |
| `empreinte` | char(64) | non | — | SHA-256 du fichier |
| `chemin` | varchar(255) | oui | — | emplacement privé ; vide une fois effacé |
| `analysee_le` | timestamptz | oui | — | analyse antivirus |
| `bloquee_le` | timestamptz | oui | — | fichier bloqué par l'analyse |
| `menace` | varchar(255) | oui | — | menace trouvée |
| `remplacee_le` | timestamptz | oui | — | un nouveau fichier l'a remplacé |
| `deposee_par` | bigint | non | — | compte auteur |
| `deposee_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, declaration_id) → declarations_prealables (societe_id, id)
  - (societe_id, deposee_par) → users (societe_id, id)
- Contraintes : 
  - `pieces_declaration_prealable_taille_au_moins_0` : `taille >= 0`
- Déclencheurs : 
  - `pieces_declaration_prealable_sans_suppression_delete`
  - `pieces_declaration_prealable_sans_suppression_truncate`
  - `pieces_declaration_prealable_jamais_modifiees`
- S26 : garder l'original tel qu'il est reçu est à revoir après l'étude des points de loi.

### `livres_police`

- Ancien nom : aucun (nouvelle table)
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : LivrePolice · BelongsToEtablissement
- État : nouvelle
- Source : Cahier, section 4.7 et partie 4 du 6 décembre 2026 ; S83, S87
- Étude : à revoir après l'étude des types d'activité
- Rôle : Le livre de police d'un établissement, ouvert par le propriétaire après la déclaration préalable.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — | établissement de la ligne |
| `societe_id` | bigint | non | — | société de l'établissement, pour viser sa déclaration |
| `declaration_id` | bigint | non | — | déclaration préalable en vigueur à l'ouverture |
| `ouvert_le` | timestamptz | non | — |  |
| `ouvert_par` | bigint | non | — | propriétaire ou administrateur de toute la société |
| `ouvert_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `clos_le` | timestamptz | oui | — | clos quand l'établissement ferme ; clore reste au propriétaire (S83) |
| `clos_par` | bigint | oui | — | compte auteur |
| `clos_par_nom` | varchar(255) | oui | — | nom du compte, figé |
| `papier_clos_le` | date | oui | — | ancien livre papier : date de sa clôture |
| `papier_lieu` | varchar(255) | oui | — | ancien livre papier : lieu où il est rangé |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (etablissement_id, id)
  - livres_police_un_ouvert : (etablissement_id) où clos_le IS NULL
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, declaration_id) → declarations_prealables (societe_id, id)
  - (societe_id, ouvert_par) → users (societe_id, id)
  - (societe_id, clos_par) → users (societe_id, id)
- Contraintes : 
  - `livres_police_papier_avec_son_lieu` : `(papier_clos_le IS NULL) = (papier_lieu IS NULL)`
  - `livres_police_clos_entier` : `(clos_le IS NULL) = (clos_par IS NULL)`
- Déclencheurs : 
  - `livres_police_sans_suppression_delete`
  - `livres_police_sans_suppression_truncate`
  - `livres_police_papier_avant_l_ouverture`
  - `livres_police_ouverture_figee`
  - `livres_police_d_une_societe_commerce`
  - `livres_police_auteur_de_l_etablissement`
- livres_police_papier_avant_l_ouverture : la date de clôture du livre papier ne dépasse pas le jour d'ouverture, dans le calendrier de l'établissement.
- livres_police_d_une_societe_commerce : toute société « Commerce ou atelier » peut ouvrir un livre par établissement, jamais une société de services (S87) ; à revoir après l'étude des types d'activité.

### `rachats`

- Ancien nom : aucun (nouvelle table)
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : Rachat · BelongsToEtablissement
- État : nouvelle
- Source : Cahier, section 4.7 et partie 4 du 6 décembre 2026 ; S48, S85, S86, S123, S151 ; Q4 A
- Étude : à revoir après l'étude des points de loi S10 à S26
- Rôle : Une ligne du livre : le rachat d'un ou plusieurs objets à un vendeur, numéroté sans trou par établissement.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — | établissement de la ligne |
| `societe_id` | bigint | non | — | société de l'établissement, pour viser un fournisseur (S123) |
| `livre_id` | bigint | non | — | livre de l'établissement |
| `numero` | varchar(30) | non | — | numéro d'ordre, de la suite de l'établissement |
| `rachete_le` | timestamptz | non | — | date et heure du rachat |
| `vendeur_qualite` | varchar(20) | non | — | particulier ou professionnel |
| `vendeur_nom` | varchar(150) | oui | — | particulier : nom |
| `vendeur_prenoms` | varchar(150) | oui | — | particulier : prénoms |
| `vendeur_adresse` | varchar(255) | oui | — | particulier : domicile |
| `vendeur_code_postal` | varchar(10) | oui | — |  |
| `vendeur_ville` | varchar(100) | oui | — |  |
| `piece_nature` | varchar(30) | oui | — | nature de la pièce d'identité |
| `piece_numero` | varchar(50) | oui | — | son numéro |
| `piece_delivree_le` | date | oui | — | sa date de délivrance |
| `piece_autorite` | varchar(150) | oui | — | autorité qui l'a établie |
| `identite_effacee_le` | timestamptz | oui | — | effacement de l'identité au bout de dix ans (S22) |
| `fournisseur_id` | bigint | oui | — | professionnel : sa fiche dans la société |
| `ligne_achat_id` | bigint | oui | — | professionnel : la ligne « Lot d'occasion » de sa facture, saisie avant |
| `representant` | varchar(150) | oui | — | représentant présent, facultatif |
| `prix` | bigint | non | — | centimes (S151) |
| `mode_paiement` | varchar(20) | non | — | especes, virement, cheque |
| `inscrit_par` | bigint | non | — | compte qui a la case « Livre de police : inscrire un rachat » |
| `inscrit_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (etablissement_id, id)
  - (etablissement_id, numero)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (etablissement_id, livre_id) → livres_police (etablissement_id, id)
  - (societe_id, fournisseur_id) → fournisseurs (societe_id, id)
  - (etablissement_id, ligne_achat_id) → lignes_achat (etablissement_id, id)
  - (societe_id, inscrit_par) → users (societe_id, id)
- Contraintes : 
  - `rachats_qualite_connue` : `vendeur_qualite IN ('particulier', 'professionnel')`
  - `rachats_professionnel_par_sa_facture` : `(vendeur_qualite = 'professionnel') = (fournisseur_id IS NOT NULL AND ligne_achat_id IS NOT NULL)`
  - `rachats_vendeur_identifie` : `vendeur_qualite = 'professionnel' OR identite_effacee_le IS NOT NULL OR (vendeur_nom IS NOT NULL AND vendeur_prenoms IS NOT NULL AND vendeur_adresse IS NOT NULL AND piece_nature IS NOT NULL AND piece_numero IS NOT NULL AND piece_delivree_le IS NOT NULL AND piece_autorite IS NOT NULL)`
  - `rachats_mode_connu` : `mode_paiement IN ('especes', 'virement', 'cheque')`
  - `rachats_prix_positif` : `prix > 0`
  - `rachats_especes_plafond` : `mode_paiement <> 'especes' OR prix <= 100000`
- Déclencheurs : 
  - `rachats_ajout_seul_delete`
  - `rachats_ajout_seul_truncate`
  - `rachats_ajout_seul_update`
  - `rachats_lot_dans_son_total`
  - `rachats_especes_d_un_lot`
  - `rachats_livre_ouvert`
  - `rachats_vendeur_autorise`
  - `rachats_auteur_de_l_etablissement`
- rachats_lot_dans_son_total : la somme des prix des rachats d'une ligne de lot ne dépasse pas son total, en entiers (RG-OCC-02, S151).
- rachats_especes_d_un_lot : un lot de plus de 1 000 € ne se paie pas en espèces, même en partie, quel que soit le nombre de ses inscriptions (S25).
- rachats_ajout_seul_update laisse passer le seul effacement de l'identité au bout de dix ans (S22), qui s'ajoute à la liste fermée des effacements.
- Pièce d'identité exigée à chaque rachat (S21) ; seule la copie peut se compléter après, par une mention datée.
- S21, S22, S24 et S25 sont à revoir après l'étude des points de loi.
- Le rachat payé en espèces sort de la caisse de la personne qui l'inscrit (clotures_caisse_personnelles_rachats, Q4 A).

### `objets_rachetes`

- Ancien nom : aucun (nouvelle table)
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : ObjetRachete · BelongsToEtablissement
- État : nouvelle
- Source : Cahier, section 4.7 et partie 4 du 6 décembre 2026 ; S24, S152
- Étude : à revoir après l'étude des points de loi S10 à S26
- Rôle : Un objet d'un rachat : un rachat en lot en compte jusqu'à vingt.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — | établissement de la ligne |
| `rachat_id` | bigint | non | — | rachat de l'objet |
| `numero` | varchar(30) | non | — | numéro de l'objet, visible sur l'objet |
| `description` | varchar(255) | non | — | description qui permet de le reconnaître |
| `imei` | varchar(15) | oui | — | quinze chiffres, clé de contrôle juste |
| `numero_serie` | varchar(60) | oui | — |  |
| `hors_service` | boolean | non | false | l'IMEI ou le numéro de série peut manquer |
| `etat` | varchar(30) | oui | — | état de l'objet |
| `part_prix` | bigint | non | — | centimes : sa part du prix du rachat (S24) |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (etablissement_id, id)
  - (etablissement_id, numero)
- Clés étrangères : 
  - etablissement_id → etablissements (id)
  - (etablissement_id, rachat_id) → rachats (etablissement_id, id)
- Contraintes : 
  - `objets_rachetes_imei_lisible` : `imei IS NULL OR imei ~ '^[0-9]{15}$'`
  - `objets_rachetes_part_positive` : `part_prix > 0`
- Déclencheurs : 
  - `objets_rachetes_ajout_seul_delete`
  - `objets_rachetes_ajout_seul_truncate`
  - `objets_rachetes_ajout_seul_update`
  - `objets_rachetes_parts_egales_au_prix`
  - `objets_rachetes_imei_unique_en_stock`
  - `objets_rachetes_vingt_au_plus`
- objets_rachetes_parts_egales_au_prix : la somme des parts égale le prix du rachat au centime près (S24).
- objets_rachetes_imei_unique_en_stock : un IMEI est unique parmi les objets encore en stock de l'établissement ; le message ne cite jamais une ligne d'un autre établissement (S152).
- Le produit né de l'objet le vise par produits.objet_rachete_id, unique ; la ligne de la facture du livre, par lignes_achat.objet_rachete_id, unique.

### `mentions_rachat`

- Ancien nom : aucun (nouvelle table)
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : MentionRachat · BelongsToEtablissement
- État : nouvelle
- Source : Cahier, section 4.7 et partie 4 du 6 décembre 2026 ; S47
- Rôle : Une mention datée sous une ligne du livre : un complément, ou une correction qui justifie un mouvement de stock.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — | établissement de la ligne |
| `societe_id` | bigint | non | — | société de son établissement, que tient la clé (societe_id, etablissement_id) : elle lie chaque compte cité à cette société |
| `rachat_id` | bigint | non | — |  |
| `nature` | varchar(20) | non | — | complement ou correction |
| `texte` | text | non | — |  |
| `objet_rachete_id` | bigint | oui | — | correction : l'objet corrigé |
| `ecart_cout` | bigint | oui | — | correction : nouveau coût moins l'ancien, en centimes |
| `ecrite_par` | bigint | non | — | compte auteur |
| `ecrite_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (etablissement_id, id)
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (etablissement_id, rachat_id) → rachats (etablissement_id, id)
  - (etablissement_id, objet_rachete_id) → objets_rachetes (etablissement_id, id)
  - (societe_id, ecrite_par) → users (societe_id, id)
- Contraintes : 
  - `mentions_rachat_nature_connue` : `nature IN ('complement', 'correction')`
  - `mentions_rachat_correction_d_un_objet` : `nature = 'complement' OR objet_rachete_id IS NOT NULL`
- Déclencheurs : 
  - `mentions_rachat_ajout_seul_delete`
  - `mentions_rachat_ajout_seul_truncate`
  - `mentions_rachat_ajout_seul_update`
  - `mentions_rachat_auteur_de_l_etablissement`

### `pieces_rachat`

- Ancien nom : aucun (nouvelle table)
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : PieceRachat · BelongsToEtablissement
- État : nouvelle
- Source : Cahier, section 4.7 et partie 4 du 6 décembre 2026 ; S21, S22, S114
- Étude : à revoir après l'étude des points de loi S10 à S26
- Rôle : Une pièce d'un rachat : photo de l'objet, bon signé ou copie de la pièce d'identité.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — | établissement de la ligne |
| `societe_id` | bigint | non | — | société de son établissement, que tient la clé (societe_id, etablissement_id) : elle lie chaque compte cité à cette société |
| `rachat_id` | bigint | non | — |  |
| `nature` | varchar(20) | non | — | photo_objet, bon_signe ou piece_identite |
| `mention_id` | bigint | oui | — | mention qui l'ajoute après le rachat |
| `nom` | varchar(255) | non | — | nom du fichier reçu |
| `type_mime` | varchar(30) | non | — | type contrôlé |
| `taille` | integer | non | — | octets |
| `empreinte` | char(64) | non | — | SHA-256 du fichier |
| `chemin` | varchar(255) | oui | — | emplacement privé ; vide une fois effacé |
| `analysee_le` | timestamptz | oui | — | analyse antivirus |
| `bloquee_le` | timestamptz | oui | — | fichier bloqué par l'analyse |
| `menace` | varchar(255) | oui | — | menace trouvée |
| `effacee_le` | timestamptz | oui | — | copie de la pièce d'identité effacée au bout de dix ans (S22) |
| `ajoutee_par` | bigint | non | — | compte auteur |
| `ajoutee_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (etablissement_id, id)
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (etablissement_id, rachat_id) → rachats (etablissement_id, id)
  - (etablissement_id, mention_id) → mentions_rachat (etablissement_id, id)
  - (societe_id, ajoutee_par) → users (societe_id, id)
- Contraintes : 
  - `pieces_rachat_nature_connue` : `nature IN ('photo_objet', 'bon_signe', 'piece_identite')`
  - `pieces_rachat_taille_au_moins_0` : `taille >= 0`
- Déclencheurs : 
  - `pieces_rachat_jamais_modifiees`
  - `pieces_rachat_effacement_apres_dix_ans`
  - `pieces_rachat_complement_par_une_mention`
- pieces_rachat_complement_par_une_mention : une copie de la pièce d'identité jointe après coup vise sa mention.
- S22 et S26 sont à revoir après l'étude des points de loi.

### `presentations_livre`

- Ancien nom : aucun (nouvelle table)
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : PresentationLivre · BelongsToEtablissement
- État : nouvelle
- Source : Cahier, section 4.7 et partie 4 du 6 décembre 2026
- Rôle : Une présentation du livre aux autorités : le PDF daté produit, aussi au journal d'audit.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — | établissement de la ligne |
| `societe_id` | bigint | non | — | société de son établissement, que tient la clé (societe_id, etablissement_id) : elle lie chaque compte cité à cette société |
| `livre_id` | bigint | non | — |  |
| `periode_du` | date | non | — | premier jour présenté |
| `periode_au` | date | non | — | dernier jour présenté |
| `empreinte_pdf` | char(64) | non | — | SHA-256 du PDF produit |
| `presente_par` | bigint | non | — | compte auteur |
| `presente_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (etablissement_id, id)
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (etablissement_id, livre_id) → livres_police (etablissement_id, id)
  - (societe_id, presente_par) → users (societe_id, id)
- Contraintes : 
  - `presentations_livre_dans_l_ordre` : `periode_du <= periode_au`
- Déclencheurs : 
  - `presentations_livre_ajout_seul_delete`
  - `presentations_livre_ajout_seul_truncate`
  - `presentations_livre_ajout_seul_update`
  - `presentations_livre_auteur_de_l_etablissement`

### `controles_livre_cabinet`

- Ancien nom : aucun (nouvelle table)
- Niveau : Lien et établissement (société cliente) · portée `SOCIETE`
- État : supprimée : Table du cahier du 6 décembre 2026, jamais créée. Le bouton « Marquer contrôlé » devient l'état « Traitée » de suivis_pieces_cabinet, et le cabinet ne lit plus le livre (S130, décision du 7 décembre 2026).

Colonnes : aucune ; la table disparaît avec sa migration de création, sans reprise.

### Du livre au stock : facture d'achat, lot et produit

Un objet d'occasion entre en stock une seule fois, et toujours par une facture d'achat. Pour un particulier, l'inscription crée cette facture, validée : son numéro est celui de la séquence de l'établissement et le n° de police est son n° d'origine ; chaque ligne est un objet (référence = n° de l'objet, description = l'objet, prix payé sans TVA déductible). Pour un professionnel, sa facture d'achat est saisie d'abord, avec une ligne « Lot d'occasion » : une description et ses montants HT, TVA et TTC de la facture, saisis et jamais recalculés (S149), sans nombre d'objets. Le livre la référence ensuite, en une ou plusieurs fois, par rachats.ligne\_achat\_id ; la facture du livre vise son rachat par factures\_achat.rachat\_id, unique ; rachats n'a pas de colonne facture\_achat\_id (S48).

Cinq règles s'ajoutent aux règles d'isolation :

1. RG-OCC-01 · Une seule entrée en stock par objet. Ni la ligne lot\_occasion ni la ligne objet\_occasion ne font entrer de stock : l'entrée vient de l'objet inscrit, une fois (unicité de mouvements\_stock.objet\_rachete\_id).
2. RG-OCC-02 · Le lot se contrôle au montant, pas au nombre. « Reste à inscrire » = total de la ligne moins la somme des prix des rachats qui la visent, en centimes entiers (S151) ; une inscription au-delà est refusée (rachats\_lot\_dans\_son\_total).
3. RG-OCC-03 · Tout reste dans l'établissement. La facture, sa ligne de lot, le rachat, l'objet et le produit portent le même etablissement\_id, et chaque clé est composée : un livre ne peut pas viser la facture d'un autre établissement, même de la même société. Le fournisseur d'un rachat, fiche de la société, se vise par (societe\_id, fournisseur\_id) (S123).
4. RG-OCC-04 · Rien ne se modifie. La facture créée par le livre suit le rachat (RG-BD-07) ; une erreur se corrige par une mention datée au livre, qui corrige le coût et justifie le mouvement de stock (S47), et, pour la facture d'un professionnel, par un avoir fournisseur (S150).
5. RG-OCC-05 · Un objet vendu ne se revend pas. Sa vente passe stock\_quantite à 0 et le retire des produits à vendre, sans l'archiver ; un avoir de vente le remet à 1 ; entre deux ventes simultanées du même objet, une seule passe (S85).

## Partie 9 · Facture électronique

Chaque société a une seule connexion à SUPER PDP, faite par son propriétaire, et chaque établissement son adresse de réception (SIREN_SIRET). Une société émet et reçoit par SUPER PDP ; le cabinet peut recevoir, pour ses dossiers non liés, les factures d'autres plateformes agréées (S90), dans pieces_dossier. Un brouillon d'achat importé d'une facture électronique prend ses totaux de la facture (S91). L'e-reporting des ventes aux particuliers part par clôture journalière, suivi dans transmissions_pdp.

| Table | Niveau | État | Rôle |
| --- | --- | --- | --- |
| `connexions_pdp` | Société | à changer | une connexion par société, faite par son propriétaire, au lieu d'un mandat par établissement (règle de la facture électronique) ; les adresses de réception passent dans adresses_reception_pdp |
| `adresses_reception_pdp` | Établissement | nouvelle | L'adresse de réception d'un établissement chez SUPER PDP, rattachée à la connexion de la société. |
| `transmissions_pdp` | Établissement | à changer | l'unicité de l'identifiant donné par la plateforme se limite à l'établissement (protocole, point 2) ; unique (etablissement_id, id) pour ses événements |
| `evenements_transmission_pdp` | Dérivée | existe | EvenementTransmissionPdp, sans scope (lu par sa transmission) |

### `connexions_pdp`

- Ancien nom : `mandats_pdp`
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : ConnexionPdp · BelongsToSociete
- État : à changer : une connexion par société, faite par son propriétaire, au lieu d'un mandat par établissement (règle de la facture électronique) ; les adresses de réception passent dans adresses_reception_pdp

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société connectée |
| `prestataire_pdp` | varchar(60) | non | — |  |
| `mandat_externe_id` | varchar(255) | oui | — |  |
| `statut` | varchar(20) | non | pending |  |
| `perimetre` | varchar(20) | non | both |  |
| `accorde_par` | bigint | oui | — |  |
| `consentement_ip` | varchar(45) | oui | — |  |
| `consentement_user_agent` | varchar(255) | oui | — |  |
| `consentement_a` | timestamptz | oui | — |  |
| `active_a` | timestamptz | oui | — |  |
| `revoque_a` | timestamptz | oui | — |  |
| `reponse_brute` | json | oui | — |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - (societe_id)
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, accorde_par) → users (societe_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `connexions_pdp_par_le_proprietaire`
- connexions_pdp_par_le_proprietaire : accorde_par est le propriétaire de la société.

### `adresses_reception_pdp`

- Ancien nom : aucun (nouvelle table)
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : AdresseReceptionPdp · BelongsToEtablissement
- État : nouvelle
- Source : Règle de la facture électronique (une adresse SIREN_SIRET par établissement)
- Rôle : L'adresse de réception d'un établissement chez SUPER PDP, rattachée à la connexion de la société.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — | établissement de la ligne |
| `societe_id` | bigint | non | — | société de l'établissement, pour viser sa connexion |
| `connexion_id` | bigint | non | — | connexion de la société |
| `adresse` | varchar(30) | non | — | SIREN_SIRET |
| `code_routage` | varchar(100) | oui | — | code de routage de l'établissement |
| `statut` | varchar(20) | non | demandee | demandee, active ou retiree |
| `active_le` | timestamptz | oui | — |  |
| `retiree_le` | timestamptz | oui | — |  |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (etablissement_id, id)
  - adresses_reception_pdp_une_en_cours : (etablissement_id) où statut <> 'retiree'
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, connexion_id) → connexions_pdp (societe_id, id)
- Contraintes : 
  - `adresses_reception_pdp_statut_connu` : `statut IN ('demandee', 'active', 'retiree')`
- Déclencheurs : aucun

### `transmissions_pdp`

- Ancien nom : `transmissions_pdp`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : TransmissionPdp · BelongsToEtablissement
- État : à changer : l'unicité de l'identifiant donné par la plateforme se limite à l'établissement (protocole, point 2) ; unique (etablissement_id, id) pour ses événements

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `transmissible_type` | varchar(255) | oui | — | référence polymorphe |
| `transmissible_id` | bigint | oui | — | référence polymorphe |
| `direction` | varchar(10) | non | — |  |
| `prestataire_pdp` | varchar(60) | non | — |  |
| `reference_depot` | uuid | non | — | unique |
| `transmission_externe_id` | varchar(255) | oui | — |  |
| `format` | varchar(10) | oui | — |  |
| `statut` | varchar(20) | non | soumise |  |
| `chemin_fichier_archive` | varchar(255) | oui | — |  |
| `code_erreur` | varchar(60) | oui | — |  |
| `message_erreur` | text | oui | — |  |
| `soumise_le` | timestamptz | oui | — |  |
| `statut_maj_le` | timestamptz | oui | — |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - (reference_depot)
  - transmissions_pdp_externe_unique : (etablissement_id, prestataire_pdp, transmission_externe_id)
  - (etablissement_id, id)
- Clés étrangères : 
  - etablissement_id → etablissements (id)
- Contraintes : aucune
- Déclencheurs : aucun
- Le retour de la plateforme se rattache d'abord par reference_depot (uuid tiré au hasard, sans signification), puis l'identifiant externe se cherche dans l'établissement trouvé.
- transmissible_type et transmissible_id désignent une facture, un avoir ou une clôture journalière du même établissement ; « Références polymorphes » le vérifie.

### `evenements_transmission_pdp`

- Ancien nom : `evenements_transmission_pdp`
- Niveau : Dérivée · portée `DERIVEE`
- Modèle et scope : EvenementTransmissionPdp, sans scope (lu par sa transmission)
- État : existe

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `transmission_pdp_id` | bigint | non | — |  |
| `statut` | varchar(20) | non | — |  |
| `charge_utile` | json | oui | — |  |
| `survenu_le` | timestamptz | non | — |  |

- Unicités : aucune autre que la clé primaire
- Clés étrangères : 
  - transmission_pdp_id → transmissions_pdp (id) ; en cascade
- Contraintes : aucune
- Déclencheurs : aucun

## Partie 10 · Charges et TVA

Les charges sont des pièces de la société, établissement facultatif (S154). Le cabinet lié et l'expert-comptable déclaré ont par défaut « Charges : voir, ajouter, saisir et valider » (S131) : ils écrivent donc dans les charges de la société, jamais dans un établissement. Corriger une charge validée crée une extourne et une charge nouvelle liées à elle (S94). Un crédit de TVA remboursé sort de la chaîne du report (S100).

| Table | Niveau | État | Rôle |
| --- | --- | --- | --- |
| `types_de_charge_de_la_societe` | Société | existe | TypeDeChargeDeLaSociete · BelongsToSociete |
| `charges` | Société | à changer | une correction d'une charge validée garde la charge et sa pièce, et crée une extourne et une charge nouvelle liées à elle, avec le motif (S94) |
| `lignes_de_charge` | Société | existe | LigneDeCharge · BelongsToSociete |
| `pieces_de_charge` | Société | existe | PieceDeCharge · BelongsToSociete |
| `credits_de_tva` | Société | existe | CreditDeTva · BelongsToSociete |
| `remboursements_credit_tva` | Société | nouvelle | Une demande de remboursement d'un crédit de TVA (ligne 26), qui sort son montant de la chaîne du report. |

### `types_de_charge_de_la_societe`

- Ancien nom : `types_de_charge_de_la_societe`
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : TypeDeChargeDeLaSociete · BelongsToSociete
- État : existe

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique |
| `societe_id` | bigint | non | — |  |
| `nom` | varchar(80) | non | — |  |
| `nom_cle` | varchar(80) | non | — |  |
| `nature` | varchar(20) | non | — |  |
| `archive_le` | timestamptz | oui | — |  |
| `cree_par` | bigint | non | — |  |
| `cree_par_nom` | varchar(255) | non | — |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - (uuid)
  - (societe_id, id)
  - (societe_id, nom_cle)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, cree_par) → users (societe_id, id)
- Contraintes : aucune
- Déclencheurs : aucun
- Les types de charge restent à la société : le comptable ne les gère pas (S154).

### `charges`

- Ancien nom : `charges`
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : Charge · BelongsToSociete
- État : à changer : une correction d'une charge validée garde la charge et sa pièce, et crée une extourne et une charge nouvelle liées à elle, avec le motif (S94)

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique |
| `societe_id` | bigint | non | — |  |
| `etablissement_id` | bigint | oui | — |  |
| `type` | varchar(40) | oui | — |  |
| `type_de_la_societe_id` | bigint | oui | — |  |
| `fournisseur` | varchar(120) | oui | — |  |
| `fournisseur_cle` | varchar(120) | oui | — |  |
| `fournisseur_identifiant` | varchar(30) | oui | — |  |
| `numero_piece` | varchar(60) | oui | — |  |
| `numero_piece_cle` | varchar(60) | oui | — |  |
| `date_piece` | date | non | — |  |
| `date_paiement` | date | oui | — |  |
| `mois_tva` | char(7) | non | — |  |
| `mois_tva_fixe` | boolean | non | false |  |
| `fournisseur_hors_france` | boolean | non | false |  |
| `vehicule_utilitaire` | boolean | oui | — |  |
| `note` | text | oui | — |  |
| `etat` | varchar(30) | non | — |  |
| `origine` | varchar(20) | non | — |  |
| `total_ht` | bigint | non | 0 |  |
| `total_tva` | bigint | non | 0 |  |
| `total_ttc` | bigint | non | 0 |  |
| `total_tva_deductible` | bigint | non | 0 |  |
| `tva_a_verifier` | boolean | non | false |  |
| `deposee_par` | bigint | non | — |  |
| `deposee_par_nom` | varchar(255) | non | — |  |
| `validee_par` | varchar(20) | oui | — |  |
| `validee_par_compte` | bigint | oui | — |  |
| `validee_par_nom` | varchar(255) | oui | — |  |
| `validee_le` | timestamptz | oui | — |  |
| `motif_renvoi` | text | oui | — |  |
| `renvoyee_par` | bigint | oui | — |  |
| `renvoyee_par_nom` | varchar(255) | oui | — |  |
| `renvoyee_le` | timestamptz | oui | — |  |
| `corrections` | integer | non | 0 |  |
| `corrigee_le` | timestamptz | oui | — |  |
| `charge_corrigee_id` | bigint | oui | — | charge validée que celle-ci corrige |
| `nature_correction` | varchar(20) | oui | — | extourne ou remplacement |
| `motif_correction` | text | oui | — | motif de la correction |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - (uuid)
  - (societe_id, id)
  - charges_fournisseur_et_numero_uniques : (societe_id, fournisseur_cle, numero_piece_cle) où fournisseur_cle IS NOT NULL AND numero_piece_cle IS NOT NULL
  - charges_identifiant_et_numero_uniques : (societe_id, fournisseur_identifiant, numero_piece_cle) où fournisseur_identifiant IS NOT NULL AND numero_piece_cle IS NOT NULL
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, deposee_par) → users (societe_id, id)
  - validee_par_compte → users (id) ; clé simple : le cabinet lié valide et renvoie les charges du client ; gardée par `charges_comptes_de_la_societe_ou_de_son_cabinet`
  - renvoyee_par → users (id) ; clé simple : le cabinet lié valide et renvoie les charges du client ; gardée par `charges_comptes_de_la_societe_ou_de_son_cabinet`
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, type_de_la_societe_id) → types_de_charge_de_la_societe (societe_id, id)
  - (societe_id, charge_corrigee_id) → charges (societe_id, id)
- Contraintes : 
  - `charges_type_connu` : `type IS NULL OR type IN ('loyer', 'electricite', 'gaz', 'eau', 'telephone_internet', 'assurances', 'honoraires', 'entretien_reparations', 'fournitures', 'carburant', 'vehicule_tourisme', 'hebergement', 'repas_receptions', 'cadeaux', 'transport_personnes', 'frais_bancaires', 'publicite', 'transport_marchandises', 'sous_traitance', 'location_materiel', 'formation', 'abonnements_logiciels', 'autres')`
  - `charges_un_seul_type` : `(type IS NULL) <> (type_de_la_societe_id IS NULL)`
  - `charges_etat_connu` : `etat IN ('piece_sans_chiffres', 'a_valider', 'validee', 'renvoyee')`
  - `charges_origine_connue` : `origine IN ('client', 'comptable', 'plateforme')`
  - `charges_validation_connue` : `validee_par IS NULL OR validee_par IN ('cabinet', 'expert_comptable', 'proprietaire')`
  - `charges_validee_avec_sa_validation` : `(etat = 'validee') = (validee_par IS NOT NULL) AND (validee_par IS NULL) = (validee_le IS NULL) AND (validee_par IS NULL) = (validee_par_compte IS NULL)`
  - `charges_renvoyee_avec_son_mot` : `(etat = 'renvoyee') = (motif_renvoi IS NOT NULL) AND (motif_renvoi IS NULL) = (renvoyee_le IS NULL)`
  - `charges_vehicule_du_carburant` : `(type IS NOT DISTINCT FROM 'carburant') = (vehicule_utilitaire IS NOT NULL)`
  - `charges_mois_tva_lisible` : `mois_tva ~ '^[0-9]{4}-(0[1-9]|1[0-2])$'`
  - `charges_montants_positifs` : `total_ht >= 0 AND total_tva >= 0 AND total_ttc >= 0 AND total_tva_deductible >= 0 AND total_tva_deductible <= total_tva`
  - `charges_fournisseur_et_sa_cle` : `(fournisseur IS NULL) = (fournisseur_cle IS NULL) AND (numero_piece IS NULL) = (numero_piece_cle IS NULL)`
  - `charges_correction_entiere` : `(charge_corrigee_id IS NULL) = (nature_correction IS NULL) AND (charge_corrigee_id IS NULL) = (motif_correction IS NULL)`
  - `charges_nature_de_correction_connue` : `nature_correction IS NULL OR nature_correction IN ('extourne', 'remplacement')`
- Déclencheurs : 
  - `charges_coherente`
  - `charges_d_une_societe_a_etablissements`
  - `charges_validee_figee`
  - `charges_validee_jamais_effacee`
  - `charges_correction_d_une_charge_validee`
  - `charges_comptes_de_la_societe_ou_de_son_cabinet`
- charges_comptes_de_la_societe_ou_de_son_cabinet : refuse un compte (validee_par_compte, renvoyee_par) qui n'est ni un compte de la société de la ligne ni un compte d'un cabinet que liens_cabinet lie à cette société.
- validee_par : cabinet, expert_comptable ou proprietaire ; le propriétaire ne valide que quand aucun comptable ne valide les charges de sa société.
- deposee_par peut être un vendeur, pour ses seules notes de frais (« Charges : déposer mes notes de frais », S82).
- Si le mois de TVA de la charge est déjà déclaré (S98), l'extourne et la charge nouvelle prennent le mois en cours, sinon le mois de la charge (S94).

### `lignes_de_charge`

- Ancien nom : `lignes_de_charge`
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : LigneDeCharge · BelongsToSociete
- État : existe

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — |  |
| `charge_id` | bigint | non | — |  |
| `version` | integer | non | 0 |  |
| `rang` | smallint | non | — |  |
| `taux` | smallint | non | — |  |
| `ht` | bigint | non | — |  |
| `tva` | bigint | non | — |  |
| `ttc` | bigint | non | — |  |
| `tva_deductible` | bigint | non | — |  |
| `tva_a_verifier` | boolean | non | false |  |

- Unicités : 
  - (charge_id, version, taux)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, charge_id) → charges (societe_id, id)
- Contraintes : 
  - `lignes_de_charge_montants` : `ht >= 0 AND tva >= 0 AND ttc >= 0 AND tva_deductible >= 0 AND tva_deductible <= tva`
  - `lignes_de_charge_taux_connu` : `taux IN (2000, 1000, 850, 550, 210, 0)`
- Déclencheurs : 
  - `charges_coherente_lignes`
  - `lignes_de_charge_d_une_charge_validee`

### `pieces_de_charge`

- Ancien nom : `pieces_de_charge`
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : PieceDeCharge · BelongsToSociete
- État : existe
- Étude : à revoir après l'étude des points de loi S10 à S26

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique |
| `societe_id` | bigint | non | — |  |
| `charge_id` | bigint | non | — | unique |
| `nom` | varchar(255) | non | — |  |
| `type_mime` | varchar(30) | non | — |  |
| `taille` | integer | non | — |  |
| `empreinte` | varchar(64) | non | — |  |
| `chemin` | varchar(255) | non | — |  |
| `analysee_le` | timestamptz | non | — |  |
| `bloquee_le` | timestamptz | oui | — |  |
| `menace` | varchar(255) | oui | — |  |
| `ajoutee_par` | bigint | non | — |  |
| `ajoutee_par_nom` | varchar(255) | non | — |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - (uuid)
  - (charge_id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, ajoutee_par) → users (societe_id, id)
  - (societe_id, charge_id) → charges (societe_id, id)
- Contraintes : 
  - `pieces_de_charge_taille_au_moins_0` : `taille >= 0`
- Déclencheurs : 
  - `charges_coherente_pieces`
  - `pieces_de_charge_effacees_avant_la_validation`
  - `pieces_de_charge_jamais_modifiees`
- S26 : garder l'original tel qu'il est reçu est à revoir après l'étude des points de loi.

### `credits_de_tva`

- Ancien nom : `credits_de_tva`
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : CreditDeTva · BelongsToSociete
- État : existe

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique |
| `societe_id` | bigint | non | — |  |
| `cadence` | varchar(15) | non | — |  |
| `periode` | char(7) | non | — |  |
| `solde` | bigint | non | — |  |
| `saisi_par` | bigint | non | — |  |
| `saisi_par_nom` | varchar(255) | non | — |  |
| `saisi_comme` | varchar(20) | non | — |  |
| `saisi_le` | timestamptz | non | — |  |
| `verifie_par` | bigint | oui | — |  |
| `verifie_par_nom` | varchar(255) | oui | — |  |
| `verifie_comme` | varchar(20) | oui | — |  |
| `verifie_le` | timestamptz | oui | — |  |
| `motif` | text | oui | — |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - (uuid)
  - (societe_id, cadence, periode)
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, saisi_par) → users (societe_id, id)
  - (societe_id, verifie_par) → users (societe_id, id)
- Contraintes : 
  - `credits_de_tva_cadence_connue` : `cadence IN ('mensuelle', 'trimestrielle')`
  - `credits_de_tva_periode_lisible` : `periode ~ '^[0-9]{4}-(0[1-9]|1[0-2])$' AND (cadence = 'mensuelle' OR substr(periode, 6, 2) IN ('01', '04', '07', '10'))`
  - `credits_de_tva_solde_jamais_positif` : `solde <= 0`
  - `credits_de_tva_auteur_connu` : `saisi_comme IN ('cabinet', 'expert_comptable', 'proprietaire')`
  - `credits_de_tva_verifie_par_un_comptable` : `verifie_comme IS NULL OR verifie_comme IN ('cabinet', 'expert_comptable')`
  - `credits_de_tva_verification_entiere` : `(verifie_le IS NULL) = (verifie_par IS NULL) AND (verifie_le IS NULL) = (verifie_comme IS NULL) AND (verifie_le IS NULL) = (verifie_par_nom IS NULL)`
  - `credits_de_tva_motif_d_une_verification` : `motif IS NULL OR verifie_le IS NOT NULL`
- Déclencheurs : 
  - `credits_de_tva_d_une_societe_au_reel`
  - `credits_de_tva_figee`
  - `credits_de_tva_sans_suppression_delete`
  - `credits_de_tva_sans_suppression_truncate`

### `remboursements_credit_tva`

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : RemboursementCreditTva · BelongsToSociete
- État : nouvelle
- Source : S100 ; EF-M08-14
- Rôle : Une demande de remboursement d'un crédit de TVA (ligne 26), qui sort son montant de la chaîne du report.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — |  |
| `societe_id` | bigint | non | — | société de la ligne |
| `cadence` | varchar(15) | non | — | mensuelle ou trimestrielle |
| `periode` | char(7) | non | — | période de la déclaration qui la porte, AAAA-MM |
| `montant` | bigint | non | — | centimes demandés |
| `etat` | varchar(15) | non | demandee | demandee, accordee ou refusee |
| `demandee_le` | date | non | — |  |
| `decidee_le` | date | oui | — |  |
| `saisi_par` | bigint | non | — | compte auteur |
| `saisi_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `saisi_comme` | varchar(20) | non | — | proprietaire, cabinet ou expert_comptable |
| `motif` | text | oui | — |  |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
  - (societe_id, cadence, periode)
  - (uuid)
- Clés étrangères : 
  - societe_id → societes (id)
  - saisi_par → users (id) ; clé simple : le compte du cabinet lié saisit la demande ; gardée par `remboursements_credit_tva_compte_de_la_societe_ou_de_son_cabinet`
- Contraintes : 
  - `remboursements_credit_tva_cadence_connue` : `cadence IN ('mensuelle', 'trimestrielle')`
  - `remboursements_credit_tva_periode_lisible` : `periode ~ '^[0-9]{4}-(0[1-9]|1[0-2])$'`
  - `remboursements_credit_tva_montant_positif` : `montant > 0`
  - `remboursements_credit_tva_etat_connu` : `etat IN ('demandee', 'accordee', 'refusee')`
  - `remboursements_credit_tva_decision_datee` : `(etat = 'demandee') = (decidee_le IS NULL)`
- Déclencheurs : 
  - `remboursements_credit_tva_d_une_societe_au_reel`
  - `remboursements_credit_tva_sans_suppression_delete`
  - `remboursements_credit_tva_sans_suppression_truncate`
  - `remboursements_credit_tva_compte_de_la_societe_ou_de_son_cabinet`
- remboursements_credit_tva_compte_de_la_societe_ou_de_son_cabinet : refuse un compte (saisi_par) qui n'est ni un compte de la société de la ligne ni un compte d'un cabinet que liens_cabinet lie à cette société.
- La clé vers users est simple (saisi_par → users (id)) pour admettre le compte du cabinet lié ; le déclencheur remboursements_credit_tva_compte_de_la_societe_ou_de_son_cabinet refuse à l'écriture tout autre compte, et « Comptes cités » vérifie chaque nuit qu'il est de la société ou de son cabinet lié.

## Partie 11 · Banque de la société

Les relevés bancaires viennent d'une seule connexion bancaire, celle de la société (section 4.2 du cahier) ; le cabinet lié les lit quand la société partage sa banque, en lecture seule (S73). Le service d'agrégation se soumet à l'éditeur avant son lot (S116).

| Table | Niveau | État | Rôle |
| --- | --- | --- | --- |
| `connexions_bancaires` | Société | nouvelle | La connexion de la société à un agrégateur bancaire agréé. |
| `comptes_bancaires_societe` | Société | nouvelle | Un compte bancaire de la société. |
| `operations_bancaires` | Société | nouvelle | Une opération d'un relevé de la société, en ajout seul. |

### `connexions_bancaires`

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : ConnexionBancaire · BelongsToSociete
- État : nouvelle
- Source : Section 4.2 du cahier (une seule connexion bancaire) ; EF-M05-01 ; S73, S116
- Rôle : La connexion de la société à un agrégateur bancaire agréé.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société de la ligne |
| `agregateur` | varchar(60) | non | — | service agréé |
| `reference_externe` | varchar(100) | oui | — | identifiant donné par le service |
| `statut` | varchar(20) | non | demandee | demandee, active, expiree ou retiree |
| `consentement_expire_le` | timestamptz | oui | — | fin du consentement DSP2 |
| `accordee_par` | bigint | non | — | propriétaire |
| `accordee_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
  - connexions_bancaires_une_active : (societe_id) où statut = 'active'
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, accordee_par) → users (societe_id, id)
- Contraintes : 
  - `connexions_bancaires_statut_connu` : `statut IN ('demandee', 'active', 'expiree', 'retiree')`
- Déclencheurs : 
  - `connexions_bancaires_par_le_proprietaire`

### `comptes_bancaires_societe`

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : CompteBancaireSociete · BelongsToSociete
- État : nouvelle
- Source : Section 4.2 du cahier ; EF-M05-11
- Rôle : Un compte bancaire de la société.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société de la ligne |
| `connexion_id` | bigint | oui | — | connexion qui le relève |
| `iban_chiffre` | text | non | — | IBAN chiffré par la clé de l'application |
| `iban_fin` | char(4) | non | — | quatre derniers caractères, affichés |
| `bic` | varchar(11) | oui | — |  |
| `libelle` | varchar(150) | non | — |  |
| `ferme_le` | date | oui | — |  |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, connexion_id) → connexions_bancaires (societe_id, id)
- Contraintes : aucune
- Déclencheurs : aucun

### `operations_bancaires`

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : OperationBancaire · BelongsToSociete
- État : nouvelle
- Source : Section 4.2 du cahier ; EF-M05-01, EF-M05-02
- Rôle : Une opération d'un relevé de la société, en ajout seul.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société de la ligne |
| `compte_bancaire_id` | bigint | non | — |  |
| `date_operation` | date | non | — |  |
| `date_valeur` | date | oui | — |  |
| `libelle` | varchar(255) | non | — |  |
| `montant` | bigint | non | — | centimes, négatif pour un débit |
| `reference_externe` | varchar(100) | non | — | identifiant de l'opération chez la banque |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (societe_id, id)
  - (societe_id, compte_bancaire_id, reference_externe)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, compte_bancaire_id) → comptes_bancaires_societe (societe_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `operations_bancaires_ajout_seul_delete`
  - `operations_bancaires_ajout_seul_truncate`
  - `operations_bancaires_ajout_seul_update`

## Partie 12 · Tableau de bord, téléchargements, notifications

Ni le cabinet ni l'expert-comptable déclaré ne voient les graphiques du client (Q3 B) : leurs écrans de tableau de bord disparaissent. Le téléchargement par période est une des huit cases ; le ZIP du mois depuis « Ventes et achats » passe par la même préparation (S59).

| Table | Niveau | État | Rôle |
| --- | --- | --- | --- |
| `preferences_tableau_de_bord` | Société | à changer | les écrans cabinet et expert_comptable disparaissent de la liste (Q3 B) |
| `actions_traitees_de_la_societe` | Société | existe | ActionTraiteeDeLaSociete · BelongsToSociete |
| `telechargements_documents` | Société | à changer | un téléchargement demandé par le cabinet lié ou l'expert-comptable déclaré vise son lien et passe par la case « téléchargement par période » ; origine ventes_et_achats pour le ZIP du mois (S59) |
| `notifications` | Dérivée | existe | Notification de Laravel, lue par son compte |

### `preferences_tableau_de_bord`

- Ancien nom : `preferences_tableau_de_bord`
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : PreferencesDuTableauDeBord · BelongsToSociete
- État : à changer : les écrans cabinet et expert_comptable disparaissent de la liste (Q3 B)

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — |  |
| `user_id` | bigint | non | — |  |
| `ecran` | varchar(20) | non | — |  |
| `reglages` | jsonb | non | — |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - (societe_id, user_id, ecran)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, user_id) → users (societe_id, id)
- Contraintes : 
  - `preferences_tableau_de_bord_reglages_objet` : `jsonb_typeof(reglages) = 'object'`
  - `preferences_tableau_de_bord_ecran_connu` : `ecran IN ('societe', 'etablissement')`
- Déclencheurs : aucun

### `actions_traitees_de_la_societe`

- Ancien nom : `actions_traitees_de_la_societe`
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : ActionTraiteeDeLaSociete · BelongsToSociete
- État : existe

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — |  |
| `jeton` | uuid | non | — | secret : jeton de la demande |
| `action` | varchar(40) | non | — |  |
| `user_id` | bigint | non | — |  |
| `empreinte_demande` | char(64) | non | — | secret : empreinte de la demande |
| `resultat_type` | varchar(40) | oui | — | nom de NomsPolymorphes |
| `resultat_id` | bigint | oui | — |  |
| `created_at` | timestamptz | non | — |  |

- Unicités : 
  - (societe_id, jeton)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, user_id) → users (societe_id, id)
- Contraintes : aucune
- Déclencheurs : aucun
- user_id est une clé composée vers un compte de la société : le serveur n'y écrit que le compte de la session, de la société, et la base refuse le compte d'une autre société. Si le module 14 fait écrire ici les jetons des gestes sur les charges au nom d'un compte du cabinet lié (partie 3, « Revue des tables »), il déclare la clé simple avec sa raison et son déclencheur, comme journal_audit, et le contrôle « Compte cité » de cette table admet alors le cabinet lié.
- Un jeton déjà traité ne rend son résultat qu'après les mêmes contrôles de portée et d'autorisation qu'une demande neuve (`paiements-et-avoirs.md`).

### `telechargements_documents`

- Ancien nom : `telechargements_documents`
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : TelechargementDeDocuments · BelongsToSociete
- État : à changer : un téléchargement demandé par le cabinet lié ou l'expert-comptable déclaré vise son lien et passe par la case « téléchargement par période » ; origine ventes_et_achats pour le ZIP du mois (S59)

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique |
| `societe_id` | bigint | non | — |  |
| `demande_par` | bigint | non | — |  |
| `demande_par_nom` | varchar(255) | non | — |  |
| `lien_id` | bigint | oui | — | lien du cabinet ou déclaration de l'expert-comptable qui le demande |
| `etablissements` | json | non | — |  |
| `charges_de_la_societe` | boolean | non | — |  |
| `toutes_les_charges` | boolean | non | — |  |
| `du` | date | non | — |  |
| `au` | date | non | — |  |
| `types` | json | non | — |  |
| `origine` | varchar(20) | non | — |  |
| `piece_manquante_seulement` | boolean | non | — |  |
| `format` | varchar(10) | non | — |  |
| `selection` | json | non | — |  |
| `pieces` | json | oui | — |  |
| `pieces_de_charge` | json | oui | — |  |
| `statut` | varchar(20) | non | — |  |
| `nombre_documents` | integer | oui | — |  |
| `chemin` | varchar(255) | oui | — |  |
| `taille` | bigint | oui | — |  |
| `motif_echec` | varchar(255) | oui | — |  |
| `prepare_le` | timestamptz | oui | — |  |
| `expire_le` | timestamptz | non | — |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - (uuid)
- Clés étrangères : 
  - societe_id → societes (id)
  - demande_par → users (id) ; clé simple : un compte du cabinet lié demande les pièces des huit cases ; gardée par `telechargements_documents_demandeur_de_la_societe_ou_de_son_cabinet`
  - (societe_id, lien_id) → liens_cabinet (societe_id, id)
- Contraintes : 
  - `telechargements_documents_nombre_documents_au_moins_0` : `nombre_documents >= 0`
  - `telechargements_documents_taille_au_moins_0` : `taille >= 0`
- Déclencheurs : 
  - `telechargements_documents_par_la_case_du_lien`
  - `telechargements_documents_demandeur_de_la_societe_ou_de_son_cabinet`
- telechargements_documents_demandeur_de_la_societe_ou_de_son_cabinet : refuse un compte (demande_par) qui n'est ni un compte de la société de la ligne ni un compte d'un cabinet que liens_cabinet lie à cette société.
- telechargements_documents_par_la_case_du_lien : un compte du cabinet ou un expert-comptable déclaré ne demande qu'avec un lien actif, la case cochée et des établissements ouverts au lien ; il ne reçoit que les pièces des huit cases.
- La liste etablissements (json) est contrôlée par « Références polymorphes » : chaque établissement est de la société de la ligne.

### `notifications`

- Ancien nom : `notifications`
- Niveau : Dérivée · portée `DERIVEE`
- Modèle et scope : Notification de Laravel, lue par son compte
- État : existe

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | uuid | non | — | clé primaire |
| `type` | varchar(255) | non | — |  |
| `notifiable_type` | varchar(255) | non | — | référence polymorphe : nom de NomsPolymorphes (utilisateur) |
| `notifiable_id` | bigint | non | — | référence polymorphe |
| `data` | json | non | — | clé du message et ses paramètres, des textes (noms, dates) ; une ligne n'y serait citée que par son uuid, sous une clé déclarée en « références json » : aucune au module 1 |
| `read_at` | timestamptz | oui | — |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - clé primaire (id)
- Clés étrangères : aucune
- Contraintes : aucune
- Déclencheurs : aucun
- Les données (data) qui citent une ligne sont contrôlées par « Références polymorphes ».
- Destinataires (LP-16, `isolation-et-lectures.md`) : la lecture permise qui dit qui recevra une notification désigne chaque destinataire par son rôle, `{ destinataire: 'proprietaire' }`, jamais par l'uuid de son compte, que le lecteur (un vendeur, un responsable) ne voit pas ; PILIQI fait de même dans la réponse de l'écran.

## Partie 13 · Production comptable du cabinet (M01 à M17)

La production du cabinet (dossiers, exercices, écritures, rapprochements, révision, livrables, équipe du dossier) est une donnée de la société du cabinet (S40) : chaque table porte le societe_id du cabinet et vise son dossier par (societe_id, dossier_id). Le client lié la lit par le lien, comme une vue miroir (RG-M18-01), par une lecture permise filtrée par le lien ; restent privés au cabinet la vigilance anti-blanchiment, la rentabilité et les notes internes (RG-M18-05). Une table du cabinet qui vise une ligne de la société cliente le fait par un pont (RG-BD-05) : client_societe_id et lien_id, avec les clés (client_societe_id, lien_id) → liens_cabinet (societe_id, id) et (societe_id, lien_id) → liens_cabinet (cabinet_id, id), puis (client_societe_id, x_id) vers la ligne. Elle ne vise jamais une table d'un établissement, sauf par suivis_pieces_cabinet. Les comptes cités sont du cabinet, sauf les colonnes marquées comme comptes du client lié.

| Table | Niveau | État | Rôle |
| --- | --- | --- | --- |
| `exercices_dossier` | Cabinet (société du cabinet) | nouvelle | Un exercice du dossier ; un exercice clos ne se rouvre jamais. |
| `parametres_fiscaux_dossier` | Cabinet (société du cabinet) | nouvelle | Un paramètre fiscal du dossier avec sa date d'effet, historisé. |
| `lettres_mission` | Cabinet (société du cabinet) | nouvelle | La lettre de mission, signée des deux côtés. |
| `missions_dossier` | Cabinet (société du cabinet) | nouvelle | Une mission du dossier, reliée à sa lettre de mission. |
| `vigilances_lcbft` | Cabinet (société du cabinet) | nouvelle | Le niveau de vigilance anti-blanchiment et ses revues. |
| `beneficiaires_effectifs` | Cabinet (société du cabinet) | nouvelle | Un bénéficiaire effectif de la société cliente, tenu à jour. |
| `comptes_bancaires_dossier` | Cabinet (société du cabinet) | nouvelle | Un compte bancaire suivi dans le dossier. |
| `comptes_dossier` | Cabinet (société du cabinet) | nouvelle | Le plan comptable du dossier. |
| `tiers_dossier` | Cabinet (société du cabinet) | nouvelle | Un tiers du dossier, sous son compte collectif. |
| `journaux_dossier` | Cabinet (société du cabinet) | nouvelle | Un journal du dossier. |
| `periodes_comptables` | Cabinet (société du cabinet) | nouvelle | La clôture d'une période, provisoire ou définitive. |
| `ecritures` | Cabinet (société du cabinet) | nouvelle | Une écriture comptable du dossier. |
| `lignes_ecriture` | Cabinet (société du cabinet) | nouvelle | Une ligne d'écriture, au débit ou au crédit. |
| `lettrages` | Cabinet (société du cabinet) | nouvelle | Un code de lettrage d'un compte, délettrable et tracé. |
| `lignes_lettrage` | Cabinet (société du cabinet) | nouvelle | Une ligne d'écriture prise dans un lettrage. |
| `pieces_dossier` | Cabinet (société du cabinet) | nouvelle | Une pièce dans la file de pré-comptabilisation du dossier. |
| `propositions_ecriture` | Cabinet (société du cabinet) | nouvelle | L'écriture proposée pour une pièce. |
| `regles_affectation` | Cabinet (société du cabinet) | nouvelle | Une règle d'affectation, du dossier ou du cabinet. |
| `modeles_ecriture` | Cabinet (société du cabinet) | nouvelle | Un modèle d'écriture ou un abonnement, généré en brouillard. |
| `imports_ecritures` | Cabinet (société du cabinet) | nouvelle | Un import d'écritures et son rapport. |
| `releves_bancaires` | Cabinet (société du cabinet) | nouvelle | Un relevé importé pour un compte relevé hors de la connexion de la société. |
| `operations_bancaires_dossier` | Cabinet (société du cabinet) | nouvelle | Le travail du cabinet sur une opération bancaire. |
| `rapprochements_bancaires` | Cabinet (société du cabinet) | nouvelle | L'état de rapprochement d'un compte à une date. |
| `declarations_fiscales` | Cabinet (société du cabinet) | nouvelle | Une déclaration préparée par le cabinet. |
| `valeurs_declaration` | Cabinet (société du cabinet) | nouvelle | La valeur d'une case d'une déclaration. |
| `transmissions_edi` | Cabinet (société du cabinet) | nouvelle | Une télétransmission et son accusé. |
| `echeances_dossier` | Cabinet (société du cabinet) | nouvelle | Une échéance fiscale ou juridique du dossier. |
| `immobilisations` | Cabinet (société du cabinet) | nouvelle | Une fiche d'immobilisation. |
| `annuites_amortissement` | Cabinet (société du cabinet) | nouvelle | L'annuité d'un plan d'amortissement pour un exercice. |
| `travaux_inventaire` | Cabinet (société du cabinet) | nouvelle | Un travail d'inventaire de fin d'exercice. |
| `cycles_revision` | Cabinet (société du cabinet) | nouvelle | Un cycle de révision paramétré par le cabinet. |
| `revisions_cycle` | Cabinet (société du cabinet) | nouvelle | La feuille maîtresse d'un cycle pour un exercice. |
| `controles_revision` | Cabinet (société du cabinet) | nouvelle | Le résultat d'un contrôle automatique. |
| `visas_revision` | Cabinet (société du cabinet) | nouvelle | Un visa daté et commenté. |
| `feuilles_travail` | Cabinet (société du cabinet) | nouvelle | Une feuille de travail de la révision. |
| `points_en_suspens` | Cabinet (société du cabinet) | nouvelle | Un point en suspens, reporté sur l'exercice suivant s'il reste ouvert. |
| `clotures_exercice_dossier` | Cabinet (société du cabinet) | nouvelle | L'assistant de clôture d'un exercice et son résultat. |
| `fec_generes` | Cabinet (société du cabinet) | nouvelle | Un FEC généré, gardé avec sa date, son auteur et son empreinte. |
| `correspondances_liasse_cabinet` | Cabinet (société du cabinet) | nouvelle | L'adaptation par le cabinet d'une correspondance compte vers case, tracée. |
| `plaquettes` | Cabinet (société du cabinet) | nouvelle | La plaquette des comptes ou d'une situation. |
| `attestations` | Cabinet (société du cabinet) | nouvelle | Une attestation ou un rapport de mission. |
| `temps_passes` | Cabinet (société du cabinet) | nouvelle | Le temps passé sur un dossier, lu aussi par le client lié. |
| `honoraires_dossier` | Cabinet (société du cabinet) | nouvelle | Les honoraires convenus d'une mission. |
| `taches_dossier` | Cabinet (société du cabinet) | nouvelle | Une tâche du dossier. |
| `signatures_electroniques` | Cabinet (société du cabinet) | nouvelle | Une signature électronique demandée sur un document du dossier. |

### `exercices_dossier`

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : ExerciceDossier · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M01-06 ; EF-M12-07
- Rôle : Un exercice du dossier ; un exercice clos ne se rouvre jamais.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `debut` | date | non | — | premier jour |
| `fin` | date | non | — | dernier jour |
| `etat` | varchar(20) | non | ouvert | ouvert, cloture_provisoire ou clos |
| `clos_le` | timestamptz | oui | — |  |
| `clos_par` | bigint | oui | — | expert-comptable signataire |
| `clos_par_nom` | varchar(255) | oui | — | nom du compte, figé |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
  - (dossier_id, debut)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, clos_par) → users (societe_id, id)
- Contraintes : 
  - `exercices_dossier_dans_l_ordre` : `debut < fin`
  - `exercices_dossier_etat_connu` : `etat IN ('ouvert', 'cloture_provisoire', 'clos')`
  - `exercices_dossier_clos_date` : `(etat = 'clos') = (clos_le IS NOT NULL)`
- Déclencheurs : 
  - `exercices_dossier_jamais_rouverts`

### `parametres_fiscaux_dossier`

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : ParametreFiscalDossier · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M01-02, EF-M01-03, EF-M01-04, EF-M01-12
- Rôle : Un paramètre fiscal du dossier avec sa date d'effet, historisé.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `parametre` | varchar(40) | non | — | regime_benefices, imposition, regime_tva, exigibilite_tva, categorie_comptable, option |
| `valeur` | varchar(100) | non | — |  |
| `date_effet` | date | non | — | premier jour où il s'applique |
| `saisi_par` | bigint | non | — | compte auteur |
| `saisi_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (societe_id, id)
  - (dossier_id, parametre, date_effet)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, saisi_par) → users (societe_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `parametres_fiscaux_dossier_ajout_seul_delete`
  - `parametres_fiscaux_dossier_ajout_seul_truncate`
  - `parametres_fiscaux_dossier_ajout_seul_update`

### `lettres_mission`

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : LettreMission · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M17-01 ; EF-M01-15 ; EF-M01-17 ; EF-M18-09
- Rôle : La lettre de mission, signée des deux côtés.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `modele` | varchar(60) | non | — | modèle du cabinet |
| `version` | integer | non | 1 |  |
| `honoraires_forfait` | bigint | oui | — | centimes par an |
| `honoraires_mensuels` | bigint | oui | — | centimes par mois |
| `taux_horaire` | bigint | oui | — | centimes par heure |
| `signee_cabinet_le` | timestamptz | oui | — |  |
| `signee_cabinet_par` | bigint | oui | — | expert-comptable signataire |
| `signee_cabinet_par_nom` | varchar(255) | oui | — | nom du compte, figé |
| `signee_client_le` | timestamptz | oui | — |  |
| `signee_client_par` | bigint | oui | — | compte du client lié |
| `signee_client_par_nom` | varchar(255) | oui | — | nom du compte, figé |
| `empreinte_pdf` | char(64) | oui | — |  |
| `remplacee_par_id` | bigint | oui | — | lettre de renouvellement |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, signee_cabinet_par) → users (societe_id, id)
  - signee_client_par → users (id) ; clé simple : le compte du client lié signe la lettre de mission du cabinet ; gardée par `lettres_mission_signataire_du_client_lie`
  - (societe_id, remplacee_par_id) → lettres_mission (societe_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `lettres_mission_signee_figee`
  - `lettres_mission_signataire_du_client_lie`
- lettres_mission_signataire_du_client_lie : refuse un signataire du client (signee_client_par) qui n'est pas un compte de la société cliente du dossier, que désigne son lien (liens_cabinet).

### `missions_dossier`

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : MissionDossier · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M01-09 ; EF-M23-03
- Rôle : Une mission du dossier, reliée à sa lettre de mission.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `type` | varchar(30) | non | — | tenue, presentation, examen_limite, social, juridique, conseil, attestation, audit_contractuel, ecf, assistance_controle, foyer_fiscal |
| `lettre_mission_id` | bigint | oui | — |  |
| `debut` | date | non | — |  |
| `fin` | date | oui | — |  |
| `statut` | varchar(20) | non | en_cours | en_cours, terminee |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, lettre_mission_id) → lettres_mission (societe_id, id)
- Contraintes : 
  - `missions_dossier_statut_connu` : `statut IN ('en_cours', 'terminee')`
- Déclencheurs : aucun

### `vigilances_lcbft`

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : VigilanceLcbft · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M01-10 ; EF-M17-07 ; RG-M18-05
- Rôle : Le niveau de vigilance anti-blanchiment et ses revues.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `niveau` | varchar(10) | non | — | simple, normal ou renforce |
| `questionnaire` | jsonb | non | — | réponses au questionnaire |
| `revue_le` | date | non | — |  |
| `prochaine_revue_le` | date | non | — |  |
| `revue_par` | bigint | non | — | compte auteur |
| `revue_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, revue_par) → users (societe_id, id)
- Contraintes : 
  - `vigilances_lcbft_niveau_connu` : `niveau IN ('simple', 'normal', 'renforce')`
- Déclencheurs : 
  - `vigilances_lcbft_ajout_seul_delete`
  - `vigilances_lcbft_ajout_seul_truncate`
  - `vigilances_lcbft_ajout_seul_update`
- Privée au cabinet : le client lié ne la lit jamais (RG-M18-05).

### `beneficiaires_effectifs`

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : BeneficiaireEffectif · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M01-10 ; EF-M20-05
- Rôle : Un bénéficiaire effectif de la société cliente, tenu à jour.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `nom` | varchar(150) | non | — |  |
| `prenoms` | varchar(150) | non | — |  |
| `date_naissance` | date | oui | — |  |
| `nationalite` | char(2) | oui | — |  |
| `pourcentage_capital` | integer | oui | — | millionièmes (250000 = 25 %) |
| `modalite_controle` | varchar(255) | oui | — |  |
| `debut` | date | non | — |  |
| `fin` | date | oui | — |  |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
- Contraintes : aucune
- Déclencheurs : aucun

### `comptes_bancaires_dossier`

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : CompteBancaireDossier · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M01-11 ; EF-M05-01 ; EF-M05-11 ; section 4.2
- Rôle : Un compte bancaire suivi dans le dossier.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `iban_chiffre` | text | oui | — | IBAN chiffré, pour un compte relevé hors de la connexion de la société |
| `iban_fin` | char(4) | oui | — |  |
| `journal_id` | bigint | non | — | journal de banque |
| `compte_general` | varchar(10) | non | — | compte 512 |
| `mode_releve` | varchar(20) | non | — | connexion_societe, ebics ou import |
| `client_societe_id` | bigint | oui | — | pont vers la société cliente |
| `lien_id` | bigint | oui | — | pont : lien entre le cabinet et le client |
| `compte_bancaire_id` | bigint | oui | — | compte de la société cliente relevé par sa connexion |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, journal_id) → journaux_dossier (societe_id, id)
  - (client_societe_id, lien_id) → liens_cabinet (societe_id, id)
  - (societe_id, lien_id) → liens_cabinet (cabinet_id, id)
  - (client_societe_id, compte_bancaire_id) → comptes_bancaires_societe (societe_id, id)
- Contraintes : 
  - `comptes_bancaires_dossier_mode_connu` : `mode_releve IN ('connexion_societe', 'ebics', 'import')`
  - `comptes_bancaires_dossier_pont` : `(mode_releve = 'connexion_societe') = (compte_bancaire_id IS NOT NULL AND lien_id IS NOT NULL AND client_societe_id IS NOT NULL) AND (mode_releve = 'connexion_societe' OR iban_chiffre IS NOT NULL)`
- Déclencheurs : aucun

### `comptes_dossier`

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : CompteDossier · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M02-01 ; EF-M02-02
- Rôle : Le plan comptable du dossier.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `numero` | varchar(10) | non | — |  |
| `libelle` | varchar(150) | non | — |  |
| `collectif` | boolean | non | false |  |
| `lettrable` | boolean | non | false |  |
| `code_tva` | varchar(10) | oui | — |  |
| `ferme_le` | date | oui | — |  |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
  - (dossier_id, numero)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `comptes_dossier_comptes_supprimes_refuses`
- comptes_dossier_comptes_supprimes_refuses : pour un exercice ouvert depuis le 1er janvier 2025, les comptes supprimés par le règlement ANC 2022-06 sont refusés (EF-M02-02).

### `tiers_dossier`

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : TiersDossier · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M02-03
- Rôle : Un tiers du dossier, sous son compte collectif.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `compte_collectif` | varchar(10) | non | — | 401, 404, 411 |
| `compte_auxiliaire` | varchar(17) | non | — |  |
| `nom` | varchar(150) | non | — |  |
| `siren` | char(9) | oui | — |  |
| `numero_tva` | varchar(20) | oui | — |  |
| `iban_chiffre` | text | oui | — |  |
| `conditions_reglement` | varchar(100) | oui | — |  |
| `compte_defaut` | varchar(10) | oui | — |  |
| `code_tva_defaut` | varchar(10) | oui | — |  |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
  - (dossier_id, compte_auxiliaire)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
- Contraintes : aucune
- Déclencheurs : aucun

### `journaux_dossier`

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : JournalDossier · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M02-04
- Rôle : Un journal du dossier.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `code` | varchar(6) | non | — | AN, HA, VT, BQ1, CA, OD, PA, EXT, SIT |
| `libelle` | varchar(100) | non | — |  |
| `type` | varchar(20) | non | — | achats, ventes, banque, caisse, od, paie, a_nouveaux, extournes, situation |
| `compte_contrepartie` | varchar(10) | oui | — |  |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
  - (dossier_id, code)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
- Contraintes : aucune
- Déclencheurs : aucun

### `periodes_comptables`

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : PeriodeComptable · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M02-08 ; EF-M02-10
- Rôle : La clôture d'une période, provisoire ou définitive.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `exercice_id` | bigint | non | — |  |
| `journal_id` | bigint | oui | — | vide : tous les journaux |
| `mois` | char(7) | non | — | AAAA-MM |
| `etat` | varchar(20) | non | ouverte | ouverte, cloture_provisoire, cloturee |
| `cloturee_le` | timestamptz | oui | — |  |
| `cloturee_par` | bigint | oui | — | chef de mission ou expert-comptable |
| `cloturee_par_nom` | varchar(255) | oui | — | nom du compte, figé |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
  - (dossier_id, exercice_id, journal_id, mois) NULLS NOT DISTINCT
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, cloturee_par) → users (societe_id, id)
  - (societe_id, exercice_id) → exercices_dossier (societe_id, id)
  - (societe_id, journal_id) → journaux_dossier (societe_id, id)
- Contraintes : 
  - `periodes_comptables_etat_connu` : `etat IN ('ouverte', 'cloture_provisoire', 'cloturee')`
- Déclencheurs : 
  - `periodes_comptables_cloture_definitive_figee`

### `ecritures`

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : Ecriture · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M02-05, EF-M02-06, EF-M02-07, EF-M02-09 ; EF-M04 ; EF-M10-06
- Rôle : Une écriture comptable du dossier.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `exercice_id` | bigint | non | — |  |
| `journal_id` | bigint | non | — |  |
| `numero` | bigint | oui | — | définitif, donné à la validation, sans trou par journal et par exercice |
| `date_ecriture` | date | non | — |  |
| `date_survenance` | date | oui | — | opération d'une période close, datée du premier jour ouvert |
| `libelle` | varchar(255) | non | — |  |
| `piece_ref` | varchar(60) | oui | — |  |
| `piece_dossier_id` | bigint | oui | — |  |
| `statut` | varchar(20) | non | brouillard | brouillard ou validee |
| `validee_le` | timestamptz | oui | — |  |
| `validee_par` | bigint | oui | — | compte auteur |
| `validee_par_nom` | varchar(255) | oui | — | nom du compte, figé |
| `contre_passe_ecriture_id` | bigint | oui | — | écriture validée qu'elle contre-passe |
| `extourne_de_id` | bigint | oui | — | écriture qu'elle extourne |
| `origine` | varchar(20) | non | — | saisie, proposition, import, paie, immobilisations, inventaire, cloture, a_nouveaux, modele |
| `saisie_par` | bigint | non | — | compte auteur |
| `saisie_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
  - ecritures_numero : (dossier_id, journal_id, exercice_id, numero) où numero IS NOT NULL
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, validee_par) → users (societe_id, id)
  - (societe_id, saisie_par) → users (societe_id, id)
  - (societe_id, exercice_id) → exercices_dossier (societe_id, id)
  - (societe_id, journal_id) → journaux_dossier (societe_id, id)
  - (societe_id, piece_dossier_id) → pieces_dossier (societe_id, id)
  - (societe_id, contre_passe_ecriture_id) → ecritures (societe_id, id)
  - (societe_id, extourne_de_id) → ecritures (societe_id, id)
- Contraintes : 
  - `ecritures_statut_connu` : `statut IN ('brouillard', 'validee')`
  - `ecritures_validee_numerotee` : `(statut = 'validee') = (numero IS NOT NULL AND validee_le IS NOT NULL)`
- Déclencheurs : 
  - `ecritures_validee_figee`
  - `ecritures_numerotation_sans_trou`
  - `ecritures_periode_ouverte`
  - `ecritures_equilibree_a_la_validation`
- Une écriture validée ne se modifie plus : elle se contre-passe (EF-M02-07). Le journal d'audit inscrit chaque écriture (S111).

### `lignes_ecriture`

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : LigneEcriture · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M04-01 à EF-M04-12
- Rôle : Une ligne d'écriture, au débit ou au crédit.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `ecriture_id` | bigint | non | — |  |
| `compte_id` | bigint | non | — |  |
| `tiers_id` | bigint | oui | — |  |
| `libelle` | varchar(255) | oui | — |  |
| `debit` | bigint | non | 0 | centimes |
| `credit` | bigint | non | 0 | centimes |
| `montant_devise` | bigint | oui | — | centimes de la devise |
| `code_devise` | char(3) | oui | — | ISO 4217 |
| `cours` | bigint | oui | — | millionièmes |
| `code_tva` | varchar(10) | oui | — |  |
| `analytique` | jsonb | oui | — | ventilation par axe et section |
| `echeance` | date | oui | — |  |
| `ordre` | smallint | non | 0 |  |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, ecriture_id) → ecritures (societe_id, id)
  - (societe_id, compte_id) → comptes_dossier (societe_id, id)
  - (societe_id, tiers_id) → tiers_dossier (societe_id, id)
- Contraintes : 
  - `lignes_ecriture_un_sens` : `debit >= 0 AND credit >= 0 AND (debit = 0 OR credit = 0)`
- Déclencheurs : 
  - `lignes_ecriture_d_une_ecriture_en_brouillard`

### `lettrages`

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : Lettrage · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M06-01 à EF-M06-06 ; EF-M06-10 ; RG-M06-02
- Rôle : Un code de lettrage d'un compte, délettrable et tracé.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `compte_id` | bigint | non | — |  |
| `code` | varchar(4) | non | — | A, B, puis AA ; minuscules pour un lettrage partiel |
| `partiel` | boolean | non | false |  |
| `lettre_le` | timestamptz | non | — |  |
| `lettre_par` | bigint | non | — | compte auteur |
| `lettre_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `delettre_le` | timestamptz | oui | — |  |
| `delettre_par` | bigint | oui | — | compte auteur |
| `delettre_par_nom` | varchar(255) | oui | — | nom du compte, figé |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (societe_id, id)
  - lettrages_code_en_cours : (compte_id, code) où delettre_le IS NULL
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, lettre_par) → users (societe_id, id)
  - (societe_id, delettre_par) → users (societe_id, id)
  - (societe_id, compte_id) → comptes_dossier (societe_id, id)
- Contraintes : aucune
- Déclencheurs : aucun

### `lignes_lettrage`

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : LigneLettrage · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M06-01 à EF-M06-03
- Rôle : Une ligne d'écriture prise dans un lettrage.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `lettrage_id` | bigint | non | — |  |
| `ligne_ecriture_id` | bigint | non | — |  |
| `montant` | bigint | non | — | centimes lettrés |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (societe_id, id)
  - (lettrage_id, ligne_ecriture_id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, lettrage_id) → lettrages (societe_id, id)
  - (societe_id, ligne_ecriture_id) → lignes_ecriture (societe_id, id)
- Contraintes : aucune
- Déclencheurs : aucun

### `pieces_dossier`

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : PieceDossier · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M03-01, EF-M03-02, EF-M03-03, EF-M03-10, EF-M03-11 ; S90 ; RG-LI-03, RG-LI-05
- Étude : à revoir après l'étude des points de loi S10 à S26
- Rôle : Une pièce dans la file de pré-comptabilisation du dossier.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `origine` | varchar(20) | non | — | depot_cabinet, espace_societe, application, email, plateforme_agreee, ventes_et_achats, charge |
| `nature` | varchar(20) | non | — | facture_achat, facture_vente, justificatif, releve, contrat, statuts, proces_verbal |
| `nom` | varchar(255) | oui | — | fichier déposé par le cabinet |
| `type_mime` | varchar(30) | oui | — |  |
| `taille` | integer | oui | — |  |
| `empreinte` | char(64) | oui | — |  |
| `chemin` | varchar(255) | oui | — |  |
| `client_societe_id` | bigint | oui | — | pont vers la société cliente |
| `lien_id` | bigint | oui | — |  |
| `piece_deposee_id` | bigint | oui | — | justificatif déposé par le client |
| `suivi_piece_id` | bigint | oui | — | pièce d'un établissement, par son suivi |
| `charge_id` | bigint | oui | — | charge de la société cliente |
| `statut` | varchar(20) | non | a_traiter | a_traiter, proposee, comptabilisee, doublon, classee |
| `lecture` | jsonb | oui | — | lecture automatique : fournisseur, numéro, dates, montants, score |
| `deposee_par` | bigint | oui | — | compte auteur |
| `deposee_par_nom` | varchar(255) | oui | — | nom du compte, figé |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, deposee_par) → users (societe_id, id)
  - (client_societe_id, lien_id) → liens_cabinet (societe_id, id)
  - (societe_id, lien_id) → liens_cabinet (cabinet_id, id)
  - (client_societe_id, piece_deposee_id) → pieces_deposees (societe_id, id)
  - (societe_id, suivi_piece_id) → suivis_pieces_cabinet (cabinet_id, id)
  - (client_societe_id, charge_id) → charges (societe_id, id)
- Contraintes : 
  - `pieces_dossier_une_source` : `num_nonnulls(chemin, piece_deposee_id, suivi_piece_id, charge_id) = 1`
  - `pieces_dossier_pont_entier` : `(piece_deposee_id IS NULL AND charge_id IS NULL) OR (client_societe_id IS NOT NULL AND lien_id IS NOT NULL)`
  - `pieces_dossier_statut_connu` : `statut IN ('a_traiter', 'proposee', 'comptabilisee', 'doublon', 'classee')`
- Déclencheurs : 
  - `pieces_dossier_jamais_effacee_une_fois_comptabilisee`
- Un document n'est enregistré qu'une fois (RG-LI-03) : une pièce du client se vise par le pont, jamais copiée.
- Les factures électroniques d'autres plateformes agréées, pour un dossier non lié (S90), arrivent avec origine plateforme_agreee.
- S26 (original gardé) est à revoir après l'étude des points de loi.

### `propositions_ecriture`

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : PropositionEcriture · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M03-04 ; EF-M03-06 ; EF-M03-08
- Rôle : L'écriture proposée pour une pièce.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `piece_dossier_id` | bigint | non | — |  |
| `journal_id` | bigint | non | — |  |
| `tiers_id` | bigint | oui | — |  |
| `lignes` | jsonb | non | — | écriture proposée |
| `confiance` | smallint | non | — | centièmes de point |
| `raison` | varchar(255) | non | — | pourquoi cette proposition |
| `statut` | varchar(20) | non | proposee | proposee, validee, rejetee |
| `ecriture_id` | bigint | oui | — |  |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, piece_dossier_id) → pieces_dossier (societe_id, id)
  - (societe_id, journal_id) → journaux_dossier (societe_id, id)
  - (societe_id, tiers_id) → tiers_dossier (societe_id, id)
  - (societe_id, ecriture_id) → ecritures (societe_id, id)
- Contraintes : 
  - `propositions_ecriture_confiance` : `confiance BETWEEN 0 AND 10000`
- Déclencheurs : aucun

### `regles_affectation`

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : RegleAffectation · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M03-05 ; EF-M05-03, EF-M05-04, EF-M05-05
- Rôle : Une règle d'affectation, du dossier ou du cabinet.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | oui | — | vide : règle commune du cabinet |
| `conditions` | jsonb | non | — | libellé, montant, tiers, récurrence |
| `actions` | jsonb | non | — | compte, tiers, TVA, libellé |
| `active` | boolean | non | false |  |
| `testee_le` | timestamptz | oui | — |  |
| `cree_par` | bigint | non | — | compte auteur |
| `cree_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, cree_par) → users (societe_id, id)
- Contraintes : aucune
- Déclencheurs : aucun

### `modeles_ecriture`

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : ModeleEcriture · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M04-07 ; EF-M01-07
- Rôle : Un modèle d'écriture ou un abonnement, généré en brouillard.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | oui | — | vide : modèle du cabinet |
| `nom` | varchar(150) | non | — |  |
| `periodicite` | varchar(20) | non | — | aucune, mensuelle, trimestrielle, annuelle |
| `lignes` | jsonb | non | — |  |
| `prochaine_date` | date | oui | — |  |
| `actif` | boolean | non | true |  |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
- Contraintes : aucune
- Déclencheurs : aucun

### `imports_ecritures`

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : ImportEcritures · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M04-10 ; EF-M13-03 ; section 32
- Rôle : Un import d'écritures et son rapport.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `format` | varchar(20) | non | — | csv, fec, autre |
| `nom` | varchar(255) | non | — | nom du fichier reçu |
| `type_mime` | varchar(30) | non | — | type contrôlé |
| `taille` | integer | non | — | octets |
| `empreinte` | char(64) | non | — | SHA-256 du fichier |
| `chemin` | varchar(255) | oui | — | emplacement privé ; vide une fois effacé |
| `analysee_le` | timestamptz | oui | — | analyse antivirus |
| `bloquee_le` | timestamptz | oui | — | fichier bloqué par l'analyse |
| `menace` | varchar(255) | oui | — | menace trouvée |
| `rapport` | jsonb | oui | — |  |
| `statut` | varchar(20) | non | — | controle, integre, refuse |
| `importe_par` | bigint | non | — | compte auteur |
| `importe_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, importe_par) → users (societe_id, id)
- Contraintes : 
  - `imports_ecritures_taille_au_moins_0` : `taille >= 0`
- Déclencheurs : aucun

### `releves_bancaires`

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : ReleveBancaire · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M05-02
- Rôle : Un relevé importé pour un compte relevé hors de la connexion de la société.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `compte_bancaire_dossier_id` | bigint | non | — |  |
| `format` | varchar(10) | non | — | cfonb120, camt053, ofx, csv |
| `periode_du` | date | non | — |  |
| `periode_au` | date | non | — |  |
| `solde_debut` | bigint | non | — | centimes |
| `solde_fin` | bigint | non | — | centimes |
| `nom` | varchar(255) | non | — | nom du fichier reçu |
| `type_mime` | varchar(30) | non | — | type contrôlé |
| `taille` | integer | non | — | octets |
| `empreinte` | char(64) | non | — | SHA-256 du fichier |
| `chemin` | varchar(255) | oui | — | emplacement privé ; vide une fois effacé |
| `analysee_le` | timestamptz | oui | — | analyse antivirus |
| `bloquee_le` | timestamptz | oui | — | fichier bloqué par l'analyse |
| `menace` | varchar(255) | oui | — | menace trouvée |
| `importe_par` | bigint | non | — | compte auteur |
| `importe_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, importe_par) → users (societe_id, id)
  - (societe_id, compte_bancaire_dossier_id) → comptes_bancaires_dossier (societe_id, id)
- Contraintes : 
  - `releves_bancaires_dans_l_ordre` : `periode_du <= periode_au`
  - `releves_bancaires_taille_au_moins_0` : `taille >= 0`
- Déclencheurs : aucun

### `operations_bancaires_dossier`

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : OperationBancaireDossier · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M05-01 à EF-M05-08 ; section 4.2
- Rôle : Le travail du cabinet sur une opération bancaire.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `compte_bancaire_dossier_id` | bigint | non | — |  |
| `releve_id` | bigint | oui | — | relevé importé |
| `client_societe_id` | bigint | oui | — | pont vers la société cliente |
| `lien_id` | bigint | oui | — |  |
| `operation_bancaire_id` | bigint | oui | — | opération de la connexion de la société |
| `date_operation` | date | non | — |  |
| `libelle` | varchar(255) | non | — |  |
| `montant` | bigint | non | — | centimes, négatif pour un débit |
| `statut` | varchar(20) | non | a_affecter | a_affecter, affectee, attente_471, rapprochee |
| `ecriture_id` | bigint | oui | — |  |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
  - (dossier_id, operation_bancaire_id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, compte_bancaire_dossier_id) → comptes_bancaires_dossier (societe_id, id)
  - (societe_id, releve_id) → releves_bancaires (societe_id, id)
  - (client_societe_id, lien_id) → liens_cabinet (societe_id, id)
  - (societe_id, lien_id) → liens_cabinet (cabinet_id, id)
  - (client_societe_id, operation_bancaire_id) → operations_bancaires (societe_id, id)
  - (societe_id, ecriture_id) → ecritures (societe_id, id)
- Contraintes : 
  - `operations_bancaires_dossier_une_source` : `num_nonnulls(releve_id, operation_bancaire_id) = 1`
  - `operations_bancaires_dossier_pont_entier` : `operation_bancaire_id IS NULL OR (client_societe_id IS NOT NULL AND lien_id IS NOT NULL)`
- Déclencheurs : aucun

### `rapprochements_bancaires`

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : RapprochementBancaire · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M05-09 ; EF-M05-10
- Rôle : L'état de rapprochement d'un compte à une date.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `compte_bancaire_dossier_id` | bigint | non | — |  |
| `arrete_au` | date | non | — |  |
| `solde_releve` | bigint | non | — | centimes |
| `solde_comptable` | bigint | non | — | centimes |
| `ecart` | bigint | non | — | centimes |
| `justification` | text | oui | — |  |
| `etabli_par` | bigint | non | — | compte auteur |
| `etabli_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, etabli_par) → users (societe_id, id)
  - (societe_id, compte_bancaire_dossier_id) → comptes_bancaires_dossier (societe_id, id)
- Contraintes : 
  - `rapprochements_bancaires_ecart` : `ecart = solde_releve - solde_comptable`
- Déclencheurs : aucun

### `declarations_fiscales`

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : DeclarationFiscale · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M08 ; EF-M14 ; EF-M18-15 ; EF-M25 ; S80, S98
- Rôle : Une déclaration préparée par le cabinet.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `exercice_id` | bigint | oui | — |  |
| `formulaire` | varchar(20) | non | — | 3310-CA3, 3517-S, 3519, 2571, 2572, 1330-CVAE, 1329, DAS2, 2065, 2031, 2033, 2035, 2050, 2042, 2044, 2561, 2777 et les autres de M25 |
| `millesime` | smallint | non | — |  |
| `periode_du` | date | non | — |  |
| `periode_au` | date | non | — |  |
| `statut` | varchar(25) | non | en_preparation | en_preparation, a_accorder, question, accordee, transmise, acceptee, rejetee, sans_objet |
| `motif_sans_objet` | varchar(255) | oui | — |  |
| `accord_par` | bigint | oui | — | propriétaire de la société cliente (S80) |
| `accord_par_nom` | varchar(255) | oui | — | nom du compte, figé |
| `accord_le` | timestamptz | oui | — |  |
| `montant_du` | bigint | oui | — | centimes |
| `credit` | bigint | oui | — | centimes |
| `publiee_le` | timestamptz | oui | — | publiée dans l'espace société |
| `preparee_par` | bigint | non | — | compte auteur |
| `preparee_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - accord_par → users (id) ; clé simple : le propriétaire de la société cliente donne l'accord ; gardée par `declarations_fiscales_accord_du_proprietaire`
  - (societe_id, preparee_par) → users (societe_id, id)
  - (societe_id, exercice_id) → exercices_dossier (societe_id, id)
- Contraintes : 
  - `declarations_fiscales_dans_l_ordre` : `periode_du <= periode_au`
  - `declarations_fiscales_sans_objet_motive` : `(statut = 'sans_objet') = (motif_sans_objet IS NOT NULL)`
  - `declarations_fiscales_accord_entier` : `(accord_le IS NULL) = (accord_par IS NULL)`
- Déclencheurs : 
  - `declarations_fiscales_accord_du_proprietaire`
  - `declarations_fiscales_transmise_figee`
- declarations_fiscales_accord_du_proprietaire : seul le propriétaire de la société cliente donne l'accord sur une CA3 ; le cabinet télétransmet dès l'accord (S80).
- La liasse fiscale et les déclarations complémentaires sont des déclarations de cette table ; une période est déclarée quand sa déclaration est déposée (S98).

### `valeurs_declaration`

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : ValeurDeclaration · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M08-01 ; EF-M14-02 ; EF-M25-02 ; S16
- Rôle : La valeur d'une case d'une déclaration.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `declaration_id` | bigint | non | — |  |
| `case_code` | varchar(20) | non | — |  |
| `valeur` | bigint | oui | — | centimes, ou nombre |
| `texte` | varchar(255) | oui | — |  |
| `origine` | varchar(255) | oui | — | d'où vient le montant |
| `saisie_manuelle` | boolean | non | false |  |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
  - (declaration_id, case_code)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, declaration_id) → declarations_fiscales (societe_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `valeurs_declaration_d_une_declaration_en_preparation`
- Seules les lignes de la CA3 déposée s'arrondissent à l'euro, une fois, au dépôt (S16).

### `transmissions_edi`

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : TransmissionEdi · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M08-07 ; EF-M14-06 ; EF-M25-03
- Rôle : Une télétransmission et son accusé.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `declaration_id` | bigint | non | — |  |
| `partenaire` | varchar(60) | non | — |  |
| `reference` | varchar(100) | oui | — |  |
| `statut` | varchar(20) | non | — | envoyee, deposee, acceptee, rejetee |
| `accuse` | jsonb | oui | — |  |
| `accuse_le` | timestamptz | oui | — |  |
| `transmise_par` | bigint | non | — | compte auteur |
| `transmise_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, transmise_par) → users (societe_id, id)
  - (societe_id, declaration_id) → declarations_fiscales (societe_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `transmissions_edi_ajout_seul_delete`
  - `transmissions_edi_ajout_seul_truncate`

### `echeances_dossier`

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : EcheanceDossier · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M01-16 ; EF-M08-09 ; EF-M16-01 ; EF-M17-03
- Rôle : Une échéance fiscale ou juridique du dossier.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `nature` | varchar(30) | non | — | ca3, is, cfe, cvae, liasse, das2, dsn, assemblee, depot_comptes |
| `libelle` | varchar(150) | non | — |  |
| `due_le` | date | non | — |  |
| `statut` | varchar(15) | non | a_faire | a_faire, faite, sans_objet |
| `faite_le` | date | oui | — |  |
| `declaration_id` | bigint | oui | — |  |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, declaration_id) → declarations_fiscales (societe_id, id)
- Contraintes : aucune
- Déclencheurs : aucun

### `immobilisations`

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : Immobilisation · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M09-01 à EF-M09-12
- Rôle : Une fiche d'immobilisation.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `compte_id` | bigint | non | — |  |
| `libelle` | varchar(150) | non | — |  |
| `fournisseur` | varchar(150) | oui | — |  |
| `piece_dossier_id` | bigint | oui | — |  |
| `acquise_le` | date | non | — |  |
| `mise_en_service_le` | date | non | — |  |
| `valeur_ht` | bigint | non | — | centimes |
| `quantite` | integer | non | 1 |  |
| `localisation` | varchar(150) | oui | — |  |
| `mode` | varchar(10) | non | — | lineaire ou degressif |
| `duree_mois` | smallint | non | — |  |
| `composant_de_id` | bigint | oui | — |  |
| `vehicule_tourisme` | boolean | non | false |  |
| `sortie_le` | date | oui | — |  |
| `nature_sortie` | varchar(20) | oui | — | cession ou rebut |
| `prix_cession` | bigint | oui | — | centimes |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, compte_id) → comptes_dossier (societe_id, id)
  - (societe_id, piece_dossier_id) → pieces_dossier (societe_id, id)
  - (societe_id, composant_de_id) → immobilisations (societe_id, id)
- Contraintes : 
  - `immobilisations_mode_connu` : `mode IN ('lineaire', 'degressif')`
  - `immobilisations_quantite` : `quantite >= 1`
- Déclencheurs : aucun

### `annuites_amortissement`

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : AnnuiteAmortissement · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M09-02 ; EF-M09-04 ; EF-M09-09
- Rôle : L'annuité d'un plan d'amortissement pour un exercice.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `immobilisation_id` | bigint | non | — |  |
| `exercice_id` | bigint | non | — |  |
| `plan` | varchar(10) | non | — | comptable ou fiscal |
| `dotation` | bigint | non | — | centimes |
| `cumul` | bigint | non | — | centimes |
| `valeur_nette` | bigint | non | — | centimes |
| `ecriture_id` | bigint | oui | — |  |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
  - (immobilisation_id, exercice_id, plan)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, immobilisation_id) → immobilisations (societe_id, id)
  - (societe_id, exercice_id) → exercices_dossier (societe_id, id)
  - (societe_id, ecriture_id) → ecritures (societe_id, id)
- Contraintes : aucune
- Déclencheurs : aucun

### `travaux_inventaire`

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : TravailInventaire · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M10-01 à EF-M10-10
- Rôle : Un travail d'inventaire de fin d'exercice.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `exercice_id` | bigint | non | — |  |
| `type` | varchar(20) | non | — | fnp, fae, cca, pca, stock, creance_douteuse, provision, conges_payes, impot |
| `objet` | varchar(255) | non | — |  |
| `montant` | bigint | non | — | centimes |
| `piece_dossier_id` | bigint | oui | — |  |
| `statut` | varchar(15) | non | propose | propose, valide, a_decider |
| `ecriture_id` | bigint | oui | — |  |
| `extourne_ecriture_id` | bigint | oui | — |  |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, exercice_id) → exercices_dossier (societe_id, id)
  - (societe_id, piece_dossier_id) → pieces_dossier (societe_id, id)
  - (societe_id, ecriture_id) → ecritures (societe_id, id)
  - (societe_id, extourne_ecriture_id) → ecritures (societe_id, id)
- Contraintes : aucune
- Déclencheurs : aucun

### `cycles_revision`

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : CycleRevision · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M11-01
- Rôle : Un cycle de révision paramétré par le cabinet.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `code` | varchar(20) | non | — |  |
| `libelle` | varchar(150) | non | — |  |
| `ordre` | smallint | non | 0 |  |
| `actif` | boolean | non | true |  |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
  - (societe_id, code)
- Clés étrangères : 
  - societe_id → societes (id)
- Contraintes : aucune
- Déclencheurs : aucun

### `revisions_cycle`

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : RevisionCycle · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M11-02 ; EF-M11-08 ; EF-M11-09 ; EF-M11-13
- Rôle : La feuille maîtresse d'un cycle pour un exercice.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `exercice_id` | bigint | non | — |  |
| `cycle_id` | bigint | non | — |  |
| `statut` | varchar(20) | non | a_faire | a_faire, en_cours, a_superviser, vise |
| `seuil_signification` | bigint | oui | — | centimes |
| `justification` | text | oui | — |  |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
  - (exercice_id, cycle_id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, exercice_id) → exercices_dossier (societe_id, id)
  - (societe_id, cycle_id) → cycles_revision (societe_id, id)
- Contraintes : aucune
- Déclencheurs : aucun

### `controles_revision`

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : ControleRevision · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M11-03 ; EF-M11-04 ; EF-M11-10
- Rôle : Le résultat d'un contrôle automatique.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `revision_cycle_id` | bigint | non | — |  |
| `code` | varchar(40) | non | — |  |
| `resultat` | varchar(15) | non | — | ok, anomalie, sans_objet |
| `detail` | text | oui | — |  |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, revision_cycle_id) → revisions_cycle (societe_id, id)
- Contraintes : aucune
- Déclencheurs : aucun

### `visas_revision`

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : VisaRevision · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M11-07
- Étude : à revoir après l'étude de l'équipe du cabinet
- Rôle : Un visa daté et commenté.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `revision_cycle_id` | bigint | non | — |  |
| `niveau` | smallint | non | — | 1 collaborateur, 2 chef de mission, 3 expert-comptable |
| `commentaire` | text | oui | — |  |
| `vise_par` | bigint | non | — | compte auteur |
| `vise_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `vise_le` | timestamptz | non | — |  |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (societe_id, id)
  - (revision_cycle_id, niveau)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, vise_par) → users (societe_id, id)
  - (societe_id, revision_cycle_id) → revisions_cycle (societe_id, id)
- Contraintes : 
  - `visas_revision_niveau` : `niveau BETWEEN 1 AND 3`
- Déclencheurs : 
  - `visas_revision_ajout_seul_delete`
  - `visas_revision_ajout_seul_truncate`
  - `visas_revision_ajout_seul_update`

### `feuilles_travail`

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : FeuilleTravail · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M11-05 ; EF-M11-11 ; EF-M11-12 ; RG-M18-05
- Rôle : Une feuille de travail de la révision.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `revision_cycle_id` | bigint | non | — |  |
| `titre` | varchar(150) | non | — |  |
| `note` | text | oui | — |  |
| `interne` | boolean | non | false | note interne, privée au cabinet (RG-M18-05) |
| `piece_dossier_id` | bigint | oui | — |  |
| `redigee_par` | bigint | non | — | compte auteur |
| `redigee_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, redigee_par) → users (societe_id, id)
  - (societe_id, revision_cycle_id) → revisions_cycle (societe_id, id)
  - (societe_id, piece_dossier_id) → pieces_dossier (societe_id, id)
- Contraintes : aucune
- Déclencheurs : aucun

### `points_en_suspens`

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : PointEnSuspens · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M11-06
- Rôle : Un point en suspens, reporté sur l'exercice suivant s'il reste ouvert.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `exercice_id` | bigint | non | — |  |
| `revision_cycle_id` | bigint | oui | — |  |
| `texte` | text | non | — |  |
| `statut` | varchar(15) | non | ouvert | ouvert, resolu, reporte |
| `reporte_vers_exercice_id` | bigint | oui | — |  |
| `question_id` | bigint | oui | — | question posée au client |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, exercice_id) → exercices_dossier (societe_id, id)
  - (societe_id, revision_cycle_id) → revisions_cycle (societe_id, id)
  - (societe_id, reporte_vers_exercice_id) → exercices_dossier (societe_id, id)
  - (societe_id, question_id) → questions_dossier (societe_id, id)
- Contraintes : aucune
- Déclencheurs : aucun

### `clotures_exercice_dossier`

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : ClotureExerciceDossier · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M12-01 à EF-M12-08
- Étude : à revoir après l'étude de l'équipe du cabinet
- Rôle : L'assistant de clôture d'un exercice et son résultat.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `exercice_id` | bigint | non | — |  |
| `etape` | varchar(30) | non | — | étape où l'assistant s'est arrêté |
| `controles` | jsonb | non | — | contrôles bloquants et leur résultat |
| `resultat` | bigint | oui | — | centimes |
| `affectation` | jsonb | oui | — |  |
| `close_le` | timestamptz | oui | — |  |
| `close_par` | bigint | oui | — | compte auteur |
| `close_par_nom` | varchar(255) | oui | — | nom du compte, figé |
| `archive_empreinte` | char(64) | oui | — | empreinte de l'archive de l'exercice clos |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
  - (exercice_id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, close_par) → users (societe_id, id)
  - (societe_id, exercice_id) → exercices_dossier (societe_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `clotures_exercice_dossier_close_figee`

### `fec_generes`

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : FecGenere · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M13-01 à EF-M13-07
- Rôle : Un FEC généré, gardé avec sa date, son auteur et son empreinte.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `exercice_id` | bigint | non | — |  |
| `motif` | varchar(20) | non | — | remise, examen, verification, archive |
| `nom_fichier` | varchar(60) | non | — | SIRENFECAAAAMMJJ |
| `chemin` | varchar(255) | non | — |  |
| `taille` | bigint | non | — |  |
| `empreinte` | char(64) | non | — |  |
| `controle` | jsonb | non | — | résultat du contrôle avant remise |
| `montant_et_sens` | boolean | non | false |  |
| `genere_par` | bigint | non | — | compte auteur |
| `genere_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, genere_par) → users (societe_id, id)
  - (societe_id, exercice_id) → exercices_dossier (societe_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `fec_generes_ajout_seul_delete`
  - `fec_generes_ajout_seul_truncate`
  - `fec_generes_ajout_seul_update`

### `correspondances_liasse_cabinet`

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : CorrespondanceLiasseCabinet · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M14-01
- Rôle : L'adaptation par le cabinet d'une correspondance compte vers case, tracée.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `millesime` | smallint | non | — |  |
| `formulaire` | varchar(20) | non | — |  |
| `case_code` | varchar(20) | non | — |  |
| `comptes` | varchar(255) | non | — | plages de comptes |
| `date_effet` | timestamptz | non | — | adaptation tracée |
| `adaptee_par` | bigint | non | — | compte auteur |
| `adaptee_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (societe_id, id)
  - (societe_id, millesime, formulaire, case_code, date_effet)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, adaptee_par) → users (societe_id, id)
  - (millesime, formulaire, case_code) → correspondances_liasse (millesime, formulaire, case_code)
- Contraintes : aucune
- Déclencheurs : 
  - `correspondances_liasse_cabinet_ajout_seul_delete`
  - `correspondances_liasse_cabinet_ajout_seul_truncate`
  - `correspondances_liasse_cabinet_ajout_seul_update`

### `plaquettes`

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : Plaquette · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M15-01 à EF-M15-08
- Rôle : La plaquette des comptes ou d'une situation.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `exercice_id` | bigint | oui | — |  |
| `nature` | varchar(20) | non | — | comptes_annuels, situation |
| `systeme` | varchar(10) | non | — | base, abrege |
| `statut` | varchar(15) | non | en_cours | en_cours, publiee |
| `empreinte_pdf` | char(64) | oui | — |  |
| `publiee_le` | timestamptz | oui | — |  |
| `publiee_par` | bigint | oui | — | compte auteur |
| `publiee_par_nom` | varchar(255) | oui | — | nom du compte, figé |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, publiee_par) → users (societe_id, id)
  - (societe_id, exercice_id) → exercices_dossier (societe_id, id)
- Contraintes : aucune
- Déclencheurs : aucun

### `attestations`

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : Attestation · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M15-04 ; EF-M23-01 à EF-M23-06
- Étude : à revoir après l'étude de l'équipe du cabinet
- Rôle : Une attestation ou un rapport de mission.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `mission_id` | bigint | oui | — |  |
| `nature` | varchar(30) | non | — | presentation, examen_limite, particuliere, ecf, procedures_convenues, audit_contractuel |
| `objet` | varchar(255) | non | — |  |
| `donnees` | jsonb | non | — | montants repris des écritures validées |
| `date_extraction` | timestamptz | non | — |  |
| `signee_le` | timestamptz | oui | — |  |
| `signee_par` | bigint | oui | — | expert-comptable signataire |
| `signee_par_nom` | varchar(255) | oui | — | nom du compte, figé |
| `empreinte_pdf` | char(64) | oui | — |  |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, signee_par) → users (societe_id, id)
  - (societe_id, mission_id) → missions_dossier (societe_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `attestations_signee_figee`

### `temps_passes`

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : TempsPasse · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M17-04 ; section 4.2
- Rôle : Le temps passé sur un dossier, lu aussi par le client lié.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `mission_id` | bigint | oui | — |  |
| `user_id` | bigint | non | — | membre du cabinet |
| `jour` | date | non | — |  |
| `minutes` | integer | non | — |  |
| `nature` | varchar(30) | oui | — |  |
| `commentaire` | varchar(255) | oui | — |  |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, mission_id) → missions_dossier (societe_id, id)
  - (societe_id, user_id) → users (societe_id, id)
- Contraintes : 
  - `temps_passes_minutes` : `minutes > 0`
- Déclencheurs : aucun

### `honoraires_dossier`

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : HonorairesDossier · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M17-05 ; EF-M17-06
- Rôle : Les honoraires convenus d'une mission.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `mission_id` | bigint | oui | — |  |
| `mode` | varchar(15) | non | — | forfait, abonnement, temps |
| `montant` | bigint | non | — | centimes |
| `periodicite` | varchar(15) | oui | — |  |
| `debut` | date | non | — |  |
| `fin` | date | oui | — |  |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, mission_id) → missions_dossier (societe_id, id)
- Contraintes : aucune
- Déclencheurs : aucun
- Les factures d'honoraires ne sont pas ici : le cahier les fait émettre par une plateforme agréée (EF-M17-05), mais un cabinet n'a pas d'établissement ; voir « Écarts sans décision ».

### `taches_dossier`

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : TacheDossier · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M17-08
- Rôle : Une tâche du dossier.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `titre` | varchar(150) | non | — |  |
| `statut` | varchar(15) | non | a_faire | a_faire, en_cours, a_superviser, faite |
| `assignee_a` | bigint | oui | — |  |
| `echeance` | date | oui | — |  |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, assignee_a) → users (societe_id, id)
- Contraintes : aucune
- Déclencheurs : aucun

### `signatures_electroniques`

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : SignatureElectronique · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M18-09 ; EF-M20-09 ; S116
- Rôle : Une signature électronique demandée sur un document du dossier.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `document_type` | varchar(30) | non | — | lettre_mission, proces_verbal, lettre_affirmation, acte, attestation |
| `document_id` | bigint | non | — |  |
| `signataire_id` | bigint | non | — | compte du cabinet ou du client lié |
| `signataire_id_nom` | varchar(255) | non | — | nom du compte, figé |
| `prestataire` | varchar(60) | non | — |  |
| `reference_externe` | varchar(100) | oui | — |  |
| `statut` | varchar(15) | non | demandee | demandee, signee, refusee, expiree |
| `signee_le` | timestamptz | oui | — |  |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - signataire_id → users (id) ; clé simple : le signataire est un compte du cabinet ou du client lié ; gardée par `signatures_electroniques_signataire_du_cabinet_ou_du_client_lie`
- Contraintes : aucune
- Déclencheurs : 
  - `signatures_electroniques_signataire_du_cabinet_ou_du_client_lie`
- signatures_electroniques_signataire_du_cabinet_ou_du_client_lie : refuse un signataire (signataire_id) qui n'est ni un compte du cabinet (societe_id) ni un compte de la société cliente du dossier, que désigne son lien (liens_cabinet).
- Le signataire du client a la double authentification (S79).

## Partie 14 · Échanges entre le cabinet et le client lié (M18)

Ce que le client dépose est de sa société et lui reste à la fin du lien (RG-LI-10) ; ce que le cabinet produit est de la société du cabinet (S40). Un livrable remis au client se copie dans la société du client au moment de la remise et lui reste (S40). Questions, demandes de documents et messages sont du dossier du cabinet ; le client y répond par son compte. Un compte du cabinet ne voit que les fils des dossiers qui lui sont ouverts ; côté société, selon ses droits sur « Mon cabinet » (S163).

| Table | Niveau | État | Rôle |
| --- | --- | --- | --- |
| `pieces_deposees` | Lien (société cliente) | nouvelle | Un justificatif déposé par le client pour son cabinet, enregistré une fois, dans sa société. |
| `documents_remis` | Lien (société cliente) | nouvelle | La copie d'un livrable remis au client, figée, qui lui reste à la fin du lien. |
| `questions_dossier` | Cabinet (société du cabinet) | nouvelle | Une question du cabinet sur son dossier et la réponse du client. |
| `demandes_documents` | Cabinet (société du cabinet) | nouvelle | Un document demandé au client, à l'endroit qu'il concerne. |
| `fils_messages` | Cabinet (société du cabinet) | nouvelle | Un fil de messages du dossier, un par sujet. |
| `messages` | Cabinet (société du cabinet) | nouvelle | Un message d'un fil. |

### `pieces_deposees`

- Ancien nom : aucun (nouvelle table)
- Niveau : Lien (société cliente) · portée `SOCIETE`
- Modèle et scope : PieceDeposee · BelongsToSociete (société cliente)
- État : nouvelle
- Source : EF-M18-05 ; EF-M18-13 ; RG-M18-06 ; RG-LI-03, RG-LI-05, RG-LI-10 ; S114
- Étude : à revoir après l'étude des points de loi S10 à S26
- Rôle : Un justificatif déposé par le client pour son cabinet, enregistré une fois, dans sa société.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société cliente |
| `lien_id` | bigint | oui | — | lien au moment du dépôt |
| `nature` | varchar(30) | non | — | justificatif, piece_demandee, variable_paie, reponse |
| `nom` | varchar(255) | non | — | nom du fichier reçu |
| `type_mime` | varchar(30) | non | — | type contrôlé |
| `taille` | integer | non | — | octets |
| `empreinte` | char(64) | non | — | SHA-256 du fichier |
| `chemin` | varchar(255) | oui | — | emplacement privé ; vide une fois effacé |
| `analysee_le` | timestamptz | oui | — | analyse antivirus |
| `bloquee_le` | timestamptz | oui | — | fichier bloqué par l'analyse |
| `menace` | varchar(255) | oui | — | menace trouvée |
| `deposee_par` | bigint | non | — | compte du client |
| `deposee_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, lien_id) → liens_cabinet (societe_id, id)
  - (societe_id, deposee_par) → users (societe_id, id)
- Contraintes : 
  - `pieces_deposees_taille_au_moins_0` : `taille >= 0`
- Déclencheurs : 
  - `pieces_deposees_jamais_modifiees`
  - `pieces_deposees_gardee_une_fois_comptabilisee`
- pieces_deposees_gardee_une_fois_comptabilisee : la société ne supprime pas un document déjà comptabilisé ; sa demande devient une question au cabinet (RG-LI-05).

### `documents_remis`

- Ancien nom : aucun (nouvelle table)
- Niveau : Lien (société cliente) · portée `SOCIETE`
- Modèle et scope : DocumentRemis · BelongsToSociete (société cliente)
- État : nouvelle
- Source : S40 ; RG-LI-07 ; EF-M15-07 ; EF-M18-06 ; EF-M25-04
- Rôle : La copie d'un livrable remis au client, figée, qui lui reste à la fin du lien.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société cliente |
| `cabinet_id` | bigint | non | — | société du cabinet du lien |
| `lien_id` | bigint | non | — | lien entre le cabinet et le client |
| `nature` | varchar(30) | non | — | declaration, accuse, liasse, plaquette, lettre_mission, proces_verbal, attestation, rapport, bulletin_paie, dsn, acte |
| `titre` | varchar(255) | non | — |  |
| `periode` | varchar(20) | oui | — | période ou exercice |
| `source_nature` | varchar(40) | non | — | table du livrable dans la société du cabinet, pour mémoire |
| `source_id` | bigint | non | — | sa ligne, pour mémoire : aucune clé vers la société du cabinet |
| `chemin` | varchar(255) | non | — | copie du fichier dans la société du client |
| `taille` | bigint | non | — |  |
| `empreinte` | char(64) | non | — |  |
| `remis_le` | timestamptz | non | — |  |
| `remis_par` | bigint | non | — | compte du cabinet |
| `remis_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `lu_le` | timestamptz | oui | — | accusé de lecture |
| `lu_par` | bigint | oui | — | compte du client |
| `lu_par_nom` | varchar(255) | oui | — | nom du compte, figé |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (societe_id, id)
  - (lien_id, source_nature, source_id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, lien_id) → liens_cabinet (societe_id, id)
  - (cabinet_id, lien_id) → liens_cabinet (cabinet_id, id)
  - (cabinet_id, remis_par) → users (societe_id, id)
  - (societe_id, lu_par) → users (societe_id, id)
  - cabinet_id → societes (id)
- Contraintes : aucune
- Déclencheurs : 
  - `documents_remis_seule_la_lecture`
  - `documents_remis_sans_suppression_delete`
  - `documents_remis_sans_suppression_truncate`
- documents_remis_seule_la_lecture : seuls lu_le et lu_par se posent, une fois.

### `questions_dossier`

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : QuestionDossier · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M03-09 ; EF-M05-07 ; EF-M11-06 ; EF-M18-04 ; RG-M18-02
- Rôle : Une question du cabinet sur son dossier et la réponse du client.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `cible_type` | varchar(30) | non | — | piece, operation_bancaire, ecriture, revision |
| `cible_id` | bigint | non | — |  |
| `texte` | text | non | — |  |
| `posee_par` | bigint | non | — | compte auteur |
| `posee_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `reponse` | text | oui | — |  |
| `repondue_par` | bigint | oui | — | compte du client lié |
| `repondue_par_nom` | varchar(255) | oui | — | nom du compte, figé |
| `repondue_le` | timestamptz | oui | — |  |
| `client_societe_id` | bigint | oui | — | pont vers la société cliente |
| `lien_id` | bigint | oui | — |  |
| `piece_deposee_id` | bigint | oui | — | pièce jointe à la réponse |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, posee_par) → users (societe_id, id)
  - repondue_par → users (id) ; clé simple : le compte du client lié répond à la question du cabinet ; gardée par `questions_dossier_reponse_du_client_lie`
  - (client_societe_id, lien_id) → liens_cabinet (societe_id, id)
  - (societe_id, lien_id) → liens_cabinet (cabinet_id, id)
  - (client_societe_id, piece_deposee_id) → pieces_deposees (societe_id, id)
- Contraintes : 
  - `questions_dossier_reponse_entiere` : `(reponse IS NULL) = (repondue_le IS NULL) AND (reponse IS NULL) = (repondue_par IS NULL)`
  - `questions_dossier_pont_entier` : `piece_deposee_id IS NULL OR (client_societe_id IS NOT NULL AND lien_id IS NOT NULL)`
- Déclencheurs : 
  - `questions_dossier_reponse_du_client_lie`
- questions_dossier_reponse_du_client_lie : refuse une réponse (repondue_par) d'un compte qui n'est pas de la société cliente du dossier, que désigne son lien (liens_cabinet).

### `demandes_documents`

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : DemandeDocument · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : RG-M18-06 ; EF-M18-13 ; EF-M03-07 ; S115
- Rôle : Un document demandé au client, à l'endroit qu'il concerne.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `cible_type` | varchar(30) | non | — | operation_bancaire, piece_manquante, question_revision, ecriture |
| `cible_id` | bigint | non | — |  |
| `objet` | varchar(255) | non | — |  |
| `statut` | varchar(15) | non | demandee | demandee, recue, traitee |
| `relancee_le` | timestamptz | oui | — | une relance par jour au plus (S115) |
| `client_societe_id` | bigint | oui | — | pont vers la société cliente |
| `lien_id` | bigint | oui | — |  |
| `piece_deposee_id` | bigint | oui | — | document déposé à l'endroit de la demande |
| `demandee_par` | bigint | non | — | compte auteur |
| `demandee_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, demandee_par) → users (societe_id, id)
  - (client_societe_id, lien_id) → liens_cabinet (societe_id, id)
  - (societe_id, lien_id) → liens_cabinet (cabinet_id, id)
  - (client_societe_id, piece_deposee_id) → pieces_deposees (societe_id, id)
- Contraintes : 
  - `demandes_documents_statut_connu` : `statut IN ('demandee', 'recue', 'traitee')`
  - `demandes_documents_recue_avec_sa_piece` : `(statut = 'demandee') = (piece_deposee_id IS NULL)`
- Déclencheurs : aucun

### `fils_messages`

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : FilMessages · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M18-10 ; S163
- Rôle : Un fil de messages du dossier, un par sujet.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `sujet` | varchar(200) | non | — |  |
| `ouvert_par` | bigint | non | — | compte du cabinet ou du client lié |
| `ouvert_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `clos_le` | timestamptz | oui | — |  |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - ouvert_par → users (id) ; clé simple : un compte du cabinet ou du client lié ouvre le fil ; gardée par `fils_messages_ouvert_par_le_cabinet_ou_le_client_lie`
- Contraintes : aucune
- Déclencheurs : 
  - `fils_messages_ouvert_par_le_cabinet_ou_le_client_lie`
- fils_messages_ouvert_par_le_cabinet_ou_le_client_lie : refuse un compte (ouvert_par) qui n'est ni du cabinet (societe_id) ni de la société cliente du dossier, que désigne son lien (liens_cabinet).

### `messages`

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : Message · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M18-10 ; S115 ; S163
- Rôle : Un message d'un fil.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `fil_id` | bigint | non | — |  |
| `texte` | text | non | — |  |
| `auteur_id` | bigint | non | — | compte du cabinet ou du client lié |
| `auteur_id_nom` | varchar(255) | non | — | nom du compte, figé |
| `client_societe_id` | bigint | oui | — | pont, pour une pièce jointe du client |
| `lien_id` | bigint | oui | — |  |
| `piece_deposee_id` | bigint | oui | — |  |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - auteur_id → users (id) ; clé simple : un compte du cabinet ou du client lié écrit le message ; gardée par `messages_auteur_du_cabinet_ou_du_client_lie`
  - (societe_id, fil_id) → fils_messages (societe_id, id)
  - (client_societe_id, lien_id) → liens_cabinet (societe_id, id)
  - (societe_id, lien_id) → liens_cabinet (cabinet_id, id)
  - (client_societe_id, piece_deposee_id) → pieces_deposees (societe_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `messages_ajout_seul_delete`
  - `messages_ajout_seul_truncate`
  - `messages_ajout_seul_update`
  - `messages_auteur_du_cabinet_ou_du_client_lie`
- messages_auteur_du_cabinet_ou_du_client_lie : refuse un auteur (auteur_id) qui n'est ni un compte du cabinet (societe_id) ni un compte de la société cliente du dossier, que désigne son lien (liens_cabinet).

## Partie 15 · Autres missions du cabinet (M19 à M25)

Paie, juridique, conseil, foyer fiscal du dirigeant, missions particulières et secteurs particuliers : des données de la société du cabinet, sur le même modèle. Les données des salariés et le foyer fiscal du dirigeant se lisent, côté cabinet, par les rôles habilités du dossier ; côté société, par le propriétaire, les comptes à qui il coche la case Paie et, pour son seul foyer fiscal, le dirigeant concerné (S84) ; chaque consultation va au journal d'audit (S111).

| Table | Niveau | État | Rôle |
| --- | --- | --- | --- |
| `salaries` | Cabinet (société du cabinet) | nouvelle | La fiche d'un salarié du client. |
| `contrats_travail` | Cabinet (société du cabinet) | nouvelle | Un contrat de travail. |
| `variables_paie` | Lien (société cliente) | nouvelle | Une variable du mois saisie par la société dans « Mon cabinet ». |
| `bulletins_paie` | Cabinet (société du cabinet) | nouvelle | Un bulletin de paie. |
| `lignes_bulletin` | Cabinet (société du cabinet) | nouvelle | Une ligne d'un bulletin. |
| `declarations_sociales` | Cabinet (société du cabinet) | nouvelle | Une DSN ou une DPAE. |
| `associes` | Cabinet (société du cabinet) | nouvelle | Un associé de la société cliente. |
| `operations_juridiques` | Cabinet (société du cabinet) | nouvelle | Un acte de la vie de la société. |
| `registres_juridiques` | Cabinet (société du cabinet) | nouvelle | Une inscription d'un registre légal dématérialisé. |
| `mouvements_titres` | Cabinet (société du cabinet) | nouvelle | Un mouvement de titres. |
| `formalites` | Cabinet (société du cabinet) | nouvelle | Une formalité au guichet unique. |
| `travaux_conseil` | Cabinet (société du cabinet) | nouvelle | Un travail de conseil, publié dans l'espace société. |
| `foyers_fiscaux` | Cabinet (société du cabinet) | nouvelle | Le foyer fiscal d'un dirigeant, dossier à part de la société. |
| `membres_foyer` | Cabinet (société du cabinet) | nouvelle | Un membre du foyer fiscal. |
| `revenus_foyer` | Cabinet (société du cabinet) | nouvelle | Un revenu ou un élément de patrimoine du foyer. |
| `chronologies_controle` | Cabinet (société du cabinet) | nouvelle | Un événement d'un contrôle fiscal ou URSSAF. |
| `biens_immobiliers` | Cabinet (société du cabinet) | nouvelle | Un bien suivi par immeuble. |
| `quotes_parts` | Cabinet (société du cabinet) | nouvelle | La quote-part d'un associé. |
| `fonds_dedies` | Cabinet (société du cabinet) | nouvelle | Les fonds dédiés d'une association. |
| `perimetres_consolidation` | Cabinet (société du cabinet) | nouvelle | Une filiale dans le périmètre de consolidation. |

### `salaries`

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : Salarie · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M19-01 ; RG-DR-09 ; S84
- Étude : à revoir après l'étude de l'équipe du cabinet
- Rôle : La fiche d'un salarié du client.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `nom` | varchar(150) | non | — |  |
| `prenoms` | varchar(150) | non | — |  |
| `nir_chiffre` | text | non | — | numéro de sécurité sociale chiffré |
| `date_naissance` | date | non | — |  |
| `adresse` | varchar(255) | oui | — |  |
| `code_postal` | varchar(10) | oui | — |  |
| `ville` | varchar(100) | oui | — |  |
| `emploi` | varchar(150) | non | — |  |
| `classification` | varchar(60) | oui | — |  |
| `idcc` | varchar(10) | oui | — | convention collective |
| `entree_le` | date | non | — |  |
| `sortie_le` | date | oui | — |  |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - idcc → conventions_collectives (idcc)
- Contraintes : aucune
- Déclencheurs : aucun

### `contrats_travail`

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : ContratTravail · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M19-01 ; EF-M19-08 ; EF-M19-09
- Rôle : Un contrat de travail.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `salarie_id` | bigint | non | — |  |
| `type` | varchar(20) | non | — | cdi, cdd, apprentissage, professionnalisation |
| `debut` | date | non | — |  |
| `fin` | date | oui | — |  |
| `minutes_hebdomadaires` | integer | non | — |  |
| `salaire_base` | bigint | non | — | centimes par mois |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, salarie_id) → salaries (societe_id, id)
- Contraintes : aucune
- Déclencheurs : aucun

### `variables_paie`

- Ancien nom : aucun (nouvelle table)
- Niveau : Lien (société cliente) · portée `SOCIETE`
- Modèle et scope : VariablePaie · BelongsToSociete (société cliente)
- État : nouvelle
- Source : EF-M19-04 ; S84
- Rôle : Une variable du mois saisie par la société dans « Mon cabinet ».

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société cliente |
| `cabinet_id` | bigint | non | — | société du cabinet du lien |
| `lien_id` | bigint | non | — | lien entre le cabinet et le client |
| `salarie_id` | bigint | non | — | salarié du dossier du cabinet |
| `mois` | char(7) | non | — | AAAA-MM |
| `nature` | varchar(20) | non | — | absence, heures, prime, note_de_frais |
| `valeur` | jsonb | non | — | détail saisi |
| `piece_deposee_id` | bigint | oui | — |  |
| `saisie_par` | bigint | non | — | compte du client qui a la case Paie |
| `saisie_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, lien_id) → liens_cabinet (societe_id, id)
  - (cabinet_id, lien_id) → liens_cabinet (cabinet_id, id)
  - (cabinet_id, salarie_id) → salaries (societe_id, id)
  - (societe_id, piece_deposee_id) → pieces_deposees (societe_id, id)
  - (societe_id, saisie_par) → users (societe_id, id)
  - cabinet_id → societes (id)
- Contraintes : aucune
- Déclencheurs : 
  - `variables_paie_ajout_seul_delete`
  - `variables_paie_ajout_seul_truncate`
  - `variables_paie_ajout_seul_update`
  - `variables_paie_d_un_lien_actif`

### `bulletins_paie`

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : BulletinPaie · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M19-02 ; EF-M19-05 ; EF-M19-10 ; EF-M19-12
- Rôle : Un bulletin de paie.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `salarie_id` | bigint | non | — |  |
| `mois` | char(7) | non | — |  |
| `brut` | bigint | non | — | centimes |
| `net_imposable` | bigint | non | — | centimes |
| `net_a_payer` | bigint | non | — | centimes |
| `cotisations_salariales` | bigint | non | — | centimes |
| `cotisations_patronales` | bigint | non | — | centimes |
| `prelevement_a_la_source` | bigint | non | — | centimes |
| `statut` | varchar(15) | non | calcule | calcule, valide, remis |
| `empreinte_pdf` | char(64) | oui | — |  |
| `remis_le` | timestamptz | oui | — |  |
| `ecriture_id` | bigint | oui | — |  |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
  - (salarie_id, mois)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, salarie_id) → salaries (societe_id, id)
  - (societe_id, ecriture_id) → ecritures (societe_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `bulletins_paie_valide_fige`

### `lignes_bulletin`

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : LigneBulletin · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M19-02 ; EF-M19-03
- Rôle : Une ligne d'un bulletin.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `bulletin_id` | bigint | non | — |  |
| `rubrique` | varchar(20) | non | — |  |
| `libelle` | varchar(150) | non | — |  |
| `base` | bigint | oui | — | centimes |
| `taux` | bigint | oui | — | millionièmes (69000 = 6,9 %) |
| `montant_salarial` | bigint | oui | — | centimes |
| `montant_patronal` | bigint | oui | — | centimes |
| `ordre` | smallint | non | 0 |  |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, bulletin_id) → bulletins_paie (societe_id, id)
- Contraintes : aucune
- Déclencheurs : aucun

### `declarations_sociales`

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : DeclarationSociale · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M19-06 ; EF-M19-07 ; EF-M19-08
- Rôle : Une DSN ou une DPAE.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `nature` | varchar(25) | non | — | dsn_mensuelle, dsn_evenementielle, dpae |
| `mois` | char(7) | oui | — |  |
| `salarie_id` | bigint | oui | — |  |
| `evenement` | varchar(30) | oui | — | arret, reprise, fin_de_contrat, embauche |
| `statut` | varchar(15) | non | preparee | preparee, deposee, acceptee, rejetee |
| `reference` | varchar(100) | oui | — |  |
| `deposee_le` | timestamptz | oui | — |  |
| `deposee_par` | bigint | oui | — | compte auteur |
| `deposee_par_nom` | varchar(255) | oui | — | nom du compte, figé |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, deposee_par) → users (societe_id, id)
  - (societe_id, salarie_id) → salaries (societe_id, id)
- Contraintes : aucune
- Déclencheurs : aucun

### `associes`

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : Associe · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M20-01 ; EF-M20-04
- Rôle : Un associé de la société cliente.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `nature` | varchar(20) | non | — | personne_physique ou personne_morale |
| `nom` | varchar(150) | non | — |  |
| `prenoms` | varchar(150) | oui | — |  |
| `siren` | char(9) | oui | — |  |
| `adresse` | varchar(255) | oui | — |  |
| `nombre_titres` | integer | non | — |  |
| `entree_le` | date | non | — |  |
| `sortie_le` | date | oui | — |  |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
- Contraintes : aucune
- Déclencheurs : aucun

### `operations_juridiques`

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : OperationJuridique · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M16 ; EF-M20-01 à EF-M20-11
- Rôle : Un acte de la vie de la société.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `nature` | varchar(30) | non | — | creation, approbation_comptes, transfert_siege, changement_dirigeant, changement_objet, changement_denomination, augmentation_capital, reduction_capital, cession_titres, dissolution, liquidation |
| `statut` | varchar(20) | non | en_preparation | en_preparation, a_signer, signee, formalite_deposee, terminee |
| `decidee_le` | date | oui | — |  |
| `organe` | varchar(40) | oui | — |  |
| `annonce_legale` | varchar(255) | oui | — |  |
| `preparee_par` | bigint | non | — | compte auteur |
| `preparee_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, preparee_par) → users (societe_id, id)
- Contraintes : aucune
- Déclencheurs : aucun

### `registres_juridiques`

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : RegistreJuridique · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M20-08 ; EF-M19-08
- Rôle : Une inscription d'un registre légal dématérialisé.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `registre` | varchar(20) | non | — | decisions, mouvements_titres, personnel |
| `operation_id` | bigint | oui | — |  |
| `numero` | integer | non | — |  |
| `inscrit_le` | date | non | — |  |
| `contenu` | text | non | — |  |
| `empreinte` | char(64) | non | — |  |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (societe_id, id)
  - (dossier_id, registre, numero)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, operation_id) → operations_juridiques (societe_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `registres_juridiques_ajout_seul_delete`
  - `registres_juridiques_ajout_seul_truncate`
  - `registres_juridiques_ajout_seul_update`
- Ce que la société garde de ses registres légaux à la fin du lien n'est pas tranché : voir « Écarts sans décision ».

### `mouvements_titres`

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : MouvementTitres · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M20-04 ; EF-M20-08
- Rôle : Un mouvement de titres.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `operation_id` | bigint | oui | — |  |
| `cedant_id` | bigint | oui | — |  |
| `cessionnaire_id` | bigint | oui | — |  |
| `nombre_titres` | integer | non | — |  |
| `prix` | bigint | oui | — | centimes |
| `date_mouvement` | date | non | — |  |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, operation_id) → operations_juridiques (societe_id, id)
  - (societe_id, cedant_id) → associes (societe_id, id)
  - (societe_id, cessionnaire_id) → associes (societe_id, id)
- Contraintes : 
  - `mouvements_titres_nombre` : `nombre_titres > 0`
- Déclencheurs : 
  - `mouvements_titres_ajout_seul_delete`
  - `mouvements_titres_ajout_seul_truncate`
  - `mouvements_titres_ajout_seul_update`

### `formalites`

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : Formalite · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M20-07 ; EF-M16-05
- Rôle : Une formalité au guichet unique.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `operation_id` | bigint | non | — |  |
| `guichet` | varchar(30) | non | guichet_unique |  |
| `reference` | varchar(100) | oui | — |  |
| `statut` | varchar(15) | non | preparee | preparee, transmise, validee, rejetee, kbis_a_jour |
| `transmise_le` | timestamptz | oui | — |  |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, operation_id) → operations_juridiques (societe_id, id)
- Contraintes : aucune
- Déclencheurs : aucun

### `travaux_conseil`

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : TravailConseil · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M21-01 à EF-M21-10 ; EF-M15-09
- Rôle : Un travail de conseil, publié dans l'espace société.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `nature` | varchar(30) | non | — | previsionnel, budget, simulation_statut, simulation_remuneration, indicateurs, financement, evaluation, transmission, prevention, rapport |
| `titre` | varchar(150) | non | — |  |
| `horizon_mois` | smallint | oui | — |  |
| `donnees` | jsonb | non | — | hypothèses et résultats, montants en centimes |
| `statut` | varchar(15) | non | brouillon | brouillon, publie |
| `publie_le` | timestamptz | oui | — |  |
| `redige_par` | bigint | non | — | compte auteur |
| `redige_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, redige_par) → users (societe_id, id)
- Contraintes : aucune
- Déclencheurs : aucun

### `foyers_fiscaux`

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : FoyerFiscal · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M22-01 ; S84 ; RG-DR-09
- Rôle : Le foyer fiscal d'un dirigeant, dossier à part de la société.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `client_societe_id` | bigint | oui | — | pont vers la société du dirigeant |
| `lien_id` | bigint | oui | — |  |
| `dirigeant_id` | bigint | oui | — | compte du dirigeant, seul à le voir côté société |
| `situation` | varchar(30) | non | — |  |
| `parts` | integer | non | — | centièmes de part |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
  - (dossier_id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (client_societe_id, lien_id) → liens_cabinet (societe_id, id)
  - (societe_id, lien_id) → liens_cabinet (cabinet_id, id)
  - (client_societe_id, dirigeant_id) → users (societe_id, id)
- Contraintes : 
  - `foyers_fiscaux_pont_entier` : `dirigeant_id IS NULL OR (client_societe_id IS NOT NULL AND lien_id IS NOT NULL)`
- Déclencheurs : 
  - `foyers_fiscaux_d_un_dossier_foyer`

### `membres_foyer`

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : MembreFoyer · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M22-01
- Rôle : Un membre du foyer fiscal.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `foyer_id` | bigint | non | — |  |
| `nom` | varchar(150) | non | — |  |
| `prenoms` | varchar(150) | non | — |  |
| `lien_parente` | varchar(20) | non | — |  |
| `date_naissance` | date | non | — |  |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, foyer_id) → foyers_fiscaux (societe_id, id)
- Contraintes : aucune
- Déclencheurs : aucun

### `revenus_foyer`

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : RevenuFoyer · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M22-02 à EF-M22-10
- Rôle : Un revenu ou un élément de patrimoine du foyer.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `foyer_id` | bigint | non | — |  |
| `annee` | smallint | non | — |  |
| `nature` | varchar(20) | non | — | salaires, dividendes, foncier, lmnp, bic, bnc, plus_values, ifi |
| `montant` | bigint | non | — | centimes |
| `origine` | varchar(255) | oui | — |  |
| `dossier_source_id` | bigint | oui | — | dossier du cabinet d'où le montant est repris |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, foyer_id) → foyers_fiscaux (societe_id, id)
  - (societe_id, dossier_source_id) → dossiers_cabinet (societe_id, id)
- Contraintes : aucune
- Déclencheurs : aucun

### `chronologies_controle`

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : ChronologieControle · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M23-02 ; EF-M23-07
- Rôle : Un événement d'un contrôle fiscal ou URSSAF.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `mission_id` | bigint | non | — |  |
| `nature` | varchar(10) | non | — | fiscal ou urssaf |
| `evenement` | varchar(150) | non | — |  |
| `survenu_le` | date | non | — |  |
| `echeance_le` | date | oui | — |  |
| `piece_dossier_id` | bigint | oui | — |  |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, mission_id) → missions_dossier (societe_id, id)
  - (societe_id, piece_dossier_id) → pieces_dossier (societe_id, id)
- Contraintes : aucune
- Déclencheurs : aucun

### `biens_immobiliers`

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : BienImmobilier · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M24-03 ; EF-M22-04 ; EF-M22-05
- Rôle : Un bien suivi par immeuble.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `nature` | varchar(10) | non | — | sci, lmnp, foncier |
| `adresse` | varchar(255) | non | — |  |
| `acquis_le` | date | oui | — |  |
| `valeur` | bigint | oui | — | centimes |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
- Contraintes : aucune
- Déclencheurs : aucun

### `quotes_parts`

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : QuotePart · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M24-03
- Rôle : La quote-part d'un associé.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `bien_id` | bigint | oui | — |  |
| `associe_id` | bigint | non | — |  |
| `pourcentage` | integer | non | — | millionièmes |
| `debut` | date | non | — |  |
| `fin` | date | oui | — |  |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, bien_id) → biens_immobiliers (societe_id, id)
  - (societe_id, associe_id) → associes (societe_id, id)
- Contraintes : aucune
- Déclencheurs : aucun

### `fonds_dedies`

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : FondsDedie · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M24-04
- Rôle : Les fonds dédiés d'une association.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `exercice_id` | bigint | non | — |  |
| `objet` | varchar(255) | non | — |  |
| `report` | bigint | non | — | centimes |
| `utilisation` | bigint | non | — | centimes |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, exercice_id) → exercices_dossier (societe_id, id)
- Contraintes : aucune
- Déclencheurs : aucun

### `perimetres_consolidation`

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : PerimetreConsolidation · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M24-06
- Rôle : Une filiale dans le périmètre de consolidation.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `dossier_filiale_id` | bigint | non | — |  |
| `pourcentage_interet` | integer | non | — | millionièmes |
| `pourcentage_controle` | integer | non | — | millionièmes |
| `methode` | varchar(15) | non | — | globale, proportionnelle, equivalence |
| `debut` | date | non | — |  |
| `fin` | date | oui | — |  |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, dossier_filiale_id) → dossiers_cabinet (societe_id, id)
- Contraintes : aucune
- Déclencheurs : aucun

## Partie 16 · Référentiels du site

Des tables communes à tout PILIQI, sans société, mises à jour par l'éditeur à la date d'effet de chaque loi publiée.

| Table | Niveau | État | Rôle |
| --- | --- | --- | --- |
| `pcg_comptes` | Site (globale) | nouvelle | Le plan comptable général en vigueur, par millésime. |
| `formulaires_fiscaux` | Site (globale) | nouvelle | Les formulaires de chaque millésime. |
| `cases_formulaires` | Site (globale) | nouvelle | Les cases de chaque formulaire. |
| `correspondances_liasse` | Site (globale) | nouvelle | La correspondance compte vers case livrée par PILIQI. |
| `parametres_paie` | Site (globale) | nouvelle | Les taux, plafonds et barèmes de la paie, datés. |
| `conventions_collectives` | Site (globale) | nouvelle | Les conventions collectives tenues à jour. |
| `versions_des_regles` | Site (globale) | nouvelle | La version des règles fiscales affichée en bas du menu. |
| `taux_tva_territoires` | Site (globale) | nouvelle | La liste complète et datée des taux de TVA de chaque territoire. |

### `pcg_comptes`

- Ancien nom : aucun (nouvelle table)
- Niveau : Site (globale) · portée `GLOBALE`
- Modèle et scope : aucun : référentiel
- État : nouvelle
- Source : EF-M02-01 ; EF-M02-02
- Rôle : Le plan comptable général en vigueur, par millésime.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `millesime` | smallint | non | — |  |
| `numero` | varchar(10) | non | — |  |
| `intitule` | varchar(255) | non | — | intitulé officiel |
| `supprime_depuis` | date | oui | — | règlement ANC 2022-06 |

- Unicités : 
  - clé primaire (millesime, numero)
- Clés étrangères : aucune
- Contraintes : aucune
- Déclencheurs : aucun

### `formulaires_fiscaux`

- Ancien nom : aucun (nouvelle table)
- Niveau : Site (globale) · portée `GLOBALE`
- Modèle et scope : aucun : référentiel
- État : nouvelle
- Source : EF-M14-09 ; EF-M08
- Rôle : Les formulaires de chaque millésime.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `millesime` | smallint | non | — |  |
| `code` | varchar(20) | non | — |  |
| `libelle` | varchar(255) | non | — |  |
| `cahier_edi` | varchar(60) | oui | — |  |

- Unicités : 
  - clé primaire (millesime, code)
- Clés étrangères : aucune
- Contraintes : aucune
- Déclencheurs : aucun

### `cases_formulaires`

- Ancien nom : aucun (nouvelle table)
- Niveau : Site (globale) · portée `GLOBALE`
- Modèle et scope : aucun : référentiel
- État : nouvelle
- Source : EF-M14-01 ; EF-M14-09
- Rôle : Les cases de chaque formulaire.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `millesime` | smallint | non | — |  |
| `formulaire` | varchar(20) | non | — |  |
| `case_code` | varchar(20) | non | — |  |
| `libelle` | varchar(255) | non | — |  |
| `nature` | varchar(10) | non | — | montant, nombre, texte |

- Unicités : 
  - clé primaire (millesime, formulaire, case_code)
- Clés étrangères : 
  - (millesime, formulaire) → formulaires_fiscaux (millesime, code)
- Contraintes : aucune
- Déclencheurs : aucun

### `correspondances_liasse`

- Ancien nom : aucun (nouvelle table)
- Niveau : Site (globale) · portée `GLOBALE`
- Modèle et scope : aucun : référentiel
- État : nouvelle
- Source : EF-M14-01
- Rôle : La correspondance compte vers case livrée par PILIQI.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `millesime` | smallint | non | — |  |
| `formulaire` | varchar(20) | non | — |  |
| `case_code` | varchar(20) | non | — |  |
| `comptes` | varchar(255) | non | — | plages de comptes |
| `sens` | varchar(10) | non | — | debit, credit, solde |

- Unicités : 
  - clé primaire (millesime, formulaire, case_code)
- Clés étrangères : 
  - (millesime, formulaire, case_code) → cases_formulaires (millesime, formulaire, case_code)
- Contraintes : aucune
- Déclencheurs : aucun

### `parametres_paie`

- Ancien nom : aucun (nouvelle table)
- Niveau : Site (globale) · portée `GLOBALE`
- Modèle et scope : aucun : référentiel
- État : nouvelle
- Source : EF-M19-03
- Rôle : Les taux, plafonds et barèmes de la paie, datés.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `code` | varchar(40) | non | — |  |
| `valeur` | bigint | non | — | centimes ou millionièmes, selon unite |
| `unite` | varchar(20) | non | — |  |
| `date_effet` | date | non | — |  |

- Unicités : 
  - clé primaire (code, date_effet)
- Clés étrangères : aucune
- Contraintes : aucune
- Déclencheurs : aucun

### `conventions_collectives`

- Ancien nom : aucun (nouvelle table)
- Niveau : Site (globale) · portée `GLOBALE`
- Modèle et scope : aucun : référentiel
- État : nouvelle
- Source : EF-M19-03
- Rôle : Les conventions collectives tenues à jour.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `idcc` | varchar(10) | non | — |  |
| `intitule` | varchar(255) | non | — |  |
| `version` | date | non | — |  |

- Unicités : 
  - clé primaire (idcc)
- Clés étrangères : aucune
- Contraintes : aucune
- Déclencheurs : aucun

### `versions_des_regles`

- Ancien nom : aucun (nouvelle table)
- Niveau : Site (globale) · portée `GLOBALE`
- Modèle et scope : aucun : référentiel
- État : nouvelle
- Source : S106
- Rôle : La version des règles fiscales affichée en bas du menu.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `version` | varchar(20) | non | — |  |
| `publiee_le` | date | non | — |  |
| `resume` | text | non | — |  |

- Unicités : 
  - clé primaire (version)
- Clés étrangères : aucune
- Contraintes : aucune
- Déclencheurs : aucun

### `taux_tva_territoires`

- Ancien nom : aucun (nouvelle table)
- Niveau : Site (globale) · portée `GLOBALE`
- Modèle et scope : aucun : référentiel
- État : nouvelle
- Source : S13
- Étude : à revoir après l'étude des points de loi S10 à S26
- Rôle : La liste complète et datée des taux de TVA de chaque territoire.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `territoire` | varchar(20) | non | — | metropole, corse, guadeloupe, martinique, reunion |
| `taux` | smallint | non | — | centièmes de point |
| `nature` | varchar(15) | non | — | normal, intermediaire, reduit, particulier, zero |
| `debut` | date | non | — |  |
| `fin` | date | oui | — |  |
| `texte` | varchar(100) | non | — | article de loi |

- Unicités : 
  - clé primaire (territoire, taux, debut)
- Clés étrangères : aucune
- Contraintes : aucune
- Déclencheurs : aucun

## Partie 17 · Tables techniques

Les tables du cadre Laravel, sans société ni établissement. La table migrations, créée par Laravel et non par une migration, est aussi de portée technique.

| Table | Niveau | État | Rôle |
| --- | --- | --- | --- |
| `password_reset_tokens` | Technique | existe | aucun |
| `sessions` | Technique | existe | aucun |
| `cache` | Technique | existe | aucun |
| `cache_locks` | Technique | existe | aucun |
| `jobs` | Technique | existe | aucun |
| `job_batches` | Technique | existe | aucun |
| `failed_jobs` | Technique | existe | aucun |

### `password_reset_tokens`

- Ancien nom : `password_reset_tokens`
- Niveau : Technique · portée `TECHNIQUE`
- Modèle et scope : aucun
- État : existe

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `email` | varchar(255) | non | — | clé primaire |
| `token` | varchar(255) | non | — |  |
| `created_at` | timestamptz | oui | — |  |

- Unicités : 
  - clé primaire (email)
- Clés étrangères : aucune
- Contraintes : aucune
- Déclencheurs : aucun

### `sessions`

- Ancien nom : `sessions`
- Niveau : Technique · portée `TECHNIQUE`
- Modèle et scope : aucun
- État : existe

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | varchar(255) | non | — | clé primaire |
| `user_id` | bigint | oui | — |  |
| `ip_address` | varchar(45) | oui | — |  |
| `user_agent` | text | oui | — |  |
| `payload` | text | non | — |  |
| `last_activity` | integer | non | — |  |

- Unicités : 
  - clé primaire (id)
- Clés étrangères : aucune
- Contraintes : aucune
- Déclencheurs : aucun

### `cache`

- Ancien nom : `cache`
- Niveau : Technique · portée `TECHNIQUE`
- Modèle et scope : aucun
- État : existe

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `key` | varchar(255) | non | — | clé primaire |
| `value` | text | non | — |  |
| `expiration` | bigint | non | — |  |

- Unicités : 
  - clé primaire (key)
- Clés étrangères : aucune
- Contraintes : aucune
- Déclencheurs : aucun

### `cache_locks`

- Ancien nom : `cache_locks`
- Niveau : Technique · portée `TECHNIQUE`
- Modèle et scope : aucun
- État : existe

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `key` | varchar(255) | non | — | clé primaire |
| `owner` | varchar(255) | non | — |  |
| `expiration` | bigint | non | — |  |

- Unicités : 
  - clé primaire (key)
- Clés étrangères : aucune
- Contraintes : aucune
- Déclencheurs : aucun

### `jobs`

- Ancien nom : `jobs`
- Niveau : Technique · portée `TECHNIQUE`
- Modèle et scope : aucun
- État : existe

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `queue` | varchar(255) | non | — |  |
| `payload` | text | non | — |  |
| `attempts` | smallint | non | — |  |
| `reserved_at` | integer | oui | — |  |
| `available_at` | integer | non | — |  |
| `created_at` | integer | non | — |  |

- Unicités : aucune autre que la clé primaire
- Clés étrangères : aucune
- Contraintes : aucune
- Déclencheurs : aucun

### `job_batches`

- Ancien nom : `job_batches`
- Niveau : Technique · portée `TECHNIQUE`
- Modèle et scope : aucun
- État : existe

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | varchar(255) | non | — | clé primaire |
| `name` | varchar(255) | non | — |  |
| `total_jobs` | integer | non | — |  |
| `pending_jobs` | integer | non | — |  |
| `failed_jobs` | integer | non | — |  |
| `failed_job_ids` | text | non | — |  |
| `options` | text | oui | — |  |
| `cancelled_at` | integer | oui | — |  |
| `created_at` | integer | non | — |  |
| `finished_at` | integer | oui | — |  |

- Unicités : 
  - clé primaire (id)
- Clés étrangères : aucune
- Contraintes : aucune
- Déclencheurs : aucun

### `failed_jobs`

- Ancien nom : `failed_jobs`
- Niveau : Technique · portée `TECHNIQUE`
- Modèle et scope : aucun
- État : existe

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | varchar(255) | non | — | unique |
| `connection` | varchar(255) | non | — |  |
| `queue` | varchar(255) | non | — |  |
| `payload` | text | non | — |  |
| `exception` | text | non | — |  |
| `failed_at` | timestamptz | non | — |  |

- Unicités : 
  - (uuid)
- Clés étrangères : aucune
- Contraintes : aucune
- Déclencheurs : aucun

## Partie 18 · Tables supprimées

L'ancien site de démonstration disparaît : sa démonstration est désormais la maquette, une page à part qui ne touche à aucune base. Ses tables, celles de la base du registre et celles de la base de démonstration disparaissent avec leurs migrations ; aucune donnée réelle n'existe.

| Table | Niveau | État | Rôle |
| --- | --- | --- | --- |
| `site_de_la_base` | Site (globale) | supprimée | Elle marquait une base comme site réel ou démonstration. Ancien site de démonstration, remplacé par la maquette (décision du 7 décembre 2026). |
| `demonstrations` | Société | supprimée | Les démonstrations demandées par une société. Ancien site de démonstration, remplacé par la maquette (décision du 7 décembre 2026). |
| `messages_vers_la_demonstration` | Société | supprimée | Les ordres envoyés au registre des démonstrations. Ancien site de démonstration, remplacé par la maquette (décision du 7 décembre 2026). |
| `registre.modeles` | Autre base | supprimée | Base du registre des démonstrations (database/migrations-registre) : les bases modèles. Ancien site de démonstration, remplacé par la maquette (décision du 7 décembre 2026). |
| `registre.copies` | Autre base | supprimée | Base du registre des démonstrations (database/migrations-registre) : les copies de démonstration. Ancien site de démonstration, remplacé par la maquette (décision du 7 décembre 2026). |
| `registre.liens` | Autre base | supprimée | Base du registre des démonstrations (database/migrations-registre) : les liens de démonstration. Ancien site de démonstration, remplacé par la maquette (décision du 7 décembre 2026). |
| `registre.temoins` | Autre base | supprimée | Base du registre des démonstrations (database/migrations-registre) : les témoins de démonstration. Ancien site de démonstration, remplacé par la maquette (décision du 7 décembre 2026). |
| `registre.messages_recus` | Autre base | supprimée | Base du registre des démonstrations (database/migrations-registre) : les ordres reçus des sites. Ancien site de démonstration, remplacé par la maquette (décision du 7 décembre 2026). |
| `registre.archives` | Autre base | supprimée | Base du registre des démonstrations (database/migrations-registre) : les archives des démonstrations. Ancien site de démonstration, remplacé par la maquette (décision du 7 décembre 2026). |
| `registre.jobs` | Autre base | supprimée | Base du registre des démonstrations (database/migrations-registre) : sa file d'attente. Ancien site de démonstration, remplacé par la maquette (décision du 7 décembre 2026). |
| `registre.job_batches` | Autre base | supprimée | Base du registre des démonstrations (database/migrations-registre) : ses lots de tâches. Ancien site de démonstration, remplacé par la maquette (décision du 7 décembre 2026). |
| `registre.failed_jobs` | Autre base | supprimée | Base du registre des démonstrations (database/migrations-registre) : ses tâches en échec. Ancien site de démonstration, remplacé par la maquette (décision du 7 décembre 2026). |
| `registre.cache` | Autre base | supprimée | Base du registre des démonstrations (database/migrations-registre) : son cache. Ancien site de démonstration, remplacé par la maquette (décision du 7 décembre 2026). |
| `registre.cache_locks` | Autre base | supprimée | Base du registre des démonstrations (database/migrations-registre) : ses verrous. Ancien site de démonstration, remplacé par la maquette (décision du 7 décembre 2026). |
| `demonstration.comptes_du_bandeau` | Autre base | supprimée | Base de démonstration (database/migrations-demonstration) : les comptes du bandeau. Ancien site de démonstration, remplacé par la maquette (décision du 7 décembre 2026). |
| `demonstration.courriels_de_la_demonstration` | Autre base | supprimée | Base de démonstration (database/migrations-demonstration) : les courriels montrés. Ancien site de démonstration, remplacé par la maquette (décision du 7 décembre 2026). |

### `site_de_la_base`

- Ancien nom : `site_de_la_base`
- Niveau : Site (globale) · portée `GLOBALE`
- État : supprimée : Elle marquait une base comme site réel ou démonstration. L'ancien site de démonstration disparaît (décision du 7 décembre 2026) : la démonstration publique est la maquette, qui ne touche à aucune base.

Colonnes : aucune ; la table disparaît avec sa migration de création, sans reprise.

### `demonstrations`

- Ancien nom : `demonstrations`
- Niveau : Société · portée `SOCIETE`
- État : supprimée : Les démonstrations demandées par une société. L'ancien site de démonstration disparaît (décision du 7 décembre 2026) : la démonstration publique est la maquette, qui ne touche à aucune base.

Colonnes : aucune ; la table disparaît avec sa migration de création, sans reprise.

### `messages_vers_la_demonstration`

- Ancien nom : `messages_vers_la_demonstration`
- Niveau : Société · portée `SOCIETE`
- État : supprimée : Les ordres envoyés au registre des démonstrations. L'ancien site de démonstration disparaît (décision du 7 décembre 2026) : la démonstration publique est la maquette, qui ne touche à aucune base.

Colonnes : aucune ; la table disparaît avec sa migration de création, sans reprise.

### `registre.modeles`

- Ancien nom : `modeles`, base registre
- Niveau : Autre base
- État : supprimée : Base du registre des démonstrations (database/migrations-registre) : les bases modèles. L'ancien site de démonstration disparaît (décision du 7 décembre 2026) : la démonstration publique est la maquette, qui ne touche à aucune base.

Colonnes : aucune ; la table disparaît avec sa migration de création, sans reprise.

### `registre.copies`

- Ancien nom : `copies`, base registre
- Niveau : Autre base
- État : supprimée : Base du registre des démonstrations (database/migrations-registre) : les copies de démonstration. L'ancien site de démonstration disparaît (décision du 7 décembre 2026) : la démonstration publique est la maquette, qui ne touche à aucune base.

Colonnes : aucune ; la table disparaît avec sa migration de création, sans reprise.

### `registre.liens`

- Ancien nom : `liens`, base registre
- Niveau : Autre base
- État : supprimée : Base du registre des démonstrations (database/migrations-registre) : les liens de démonstration. L'ancien site de démonstration disparaît (décision du 7 décembre 2026) : la démonstration publique est la maquette, qui ne touche à aucune base.

Colonnes : aucune ; la table disparaît avec sa migration de création, sans reprise.

### `registre.temoins`

- Ancien nom : `temoins`, base registre
- Niveau : Autre base
- État : supprimée : Base du registre des démonstrations (database/migrations-registre) : les témoins de démonstration. L'ancien site de démonstration disparaît (décision du 7 décembre 2026) : la démonstration publique est la maquette, qui ne touche à aucune base.

Colonnes : aucune ; la table disparaît avec sa migration de création, sans reprise.

### `registre.messages_recus`

- Ancien nom : `messages_recus`, base registre
- Niveau : Autre base
- État : supprimée : Base du registre des démonstrations (database/migrations-registre) : les ordres reçus des sites. L'ancien site de démonstration disparaît (décision du 7 décembre 2026) : la démonstration publique est la maquette, qui ne touche à aucune base.

Colonnes : aucune ; la table disparaît avec sa migration de création, sans reprise.

### `registre.archives`

- Ancien nom : `archives`, base registre
- Niveau : Autre base
- État : supprimée : Base du registre des démonstrations (database/migrations-registre) : les archives des démonstrations. L'ancien site de démonstration disparaît (décision du 7 décembre 2026) : la démonstration publique est la maquette, qui ne touche à aucune base.

Colonnes : aucune ; la table disparaît avec sa migration de création, sans reprise.

### `registre.jobs`

- Ancien nom : `jobs`, base registre
- Niveau : Autre base
- État : supprimée : Base du registre des démonstrations (database/migrations-registre) : sa file d'attente. L'ancien site de démonstration disparaît (décision du 7 décembre 2026) : la démonstration publique est la maquette, qui ne touche à aucune base.

Colonnes : aucune ; la table disparaît avec sa migration de création, sans reprise.

### `registre.job_batches`

- Ancien nom : `job_batches`, base registre
- Niveau : Autre base
- État : supprimée : Base du registre des démonstrations (database/migrations-registre) : ses lots de tâches. L'ancien site de démonstration disparaît (décision du 7 décembre 2026) : la démonstration publique est la maquette, qui ne touche à aucune base.

Colonnes : aucune ; la table disparaît avec sa migration de création, sans reprise.

### `registre.failed_jobs`

- Ancien nom : `failed_jobs`, base registre
- Niveau : Autre base
- État : supprimée : Base du registre des démonstrations (database/migrations-registre) : ses tâches en échec. L'ancien site de démonstration disparaît (décision du 7 décembre 2026) : la démonstration publique est la maquette, qui ne touche à aucune base.

Colonnes : aucune ; la table disparaît avec sa migration de création, sans reprise.

### `registre.cache`

- Ancien nom : `cache`, base registre
- Niveau : Autre base
- État : supprimée : Base du registre des démonstrations (database/migrations-registre) : son cache. L'ancien site de démonstration disparaît (décision du 7 décembre 2026) : la démonstration publique est la maquette, qui ne touche à aucune base.

Colonnes : aucune ; la table disparaît avec sa migration de création, sans reprise.

### `registre.cache_locks`

- Ancien nom : `cache_locks`, base registre
- Niveau : Autre base
- État : supprimée : Base du registre des démonstrations (database/migrations-registre) : ses verrous. L'ancien site de démonstration disparaît (décision du 7 décembre 2026) : la démonstration publique est la maquette, qui ne touche à aucune base.

Colonnes : aucune ; la table disparaît avec sa migration de création, sans reprise.

### `demonstration.comptes_du_bandeau`

- Ancien nom : `comptes_du_bandeau`, base démonstration
- Niveau : Autre base
- État : supprimée : Base de démonstration (database/migrations-demonstration) : les comptes du bandeau. L'ancien site de démonstration disparaît (décision du 7 décembre 2026) : la démonstration publique est la maquette, qui ne touche à aucune base.

Colonnes : aucune ; la table disparaît avec sa migration de création, sans reprise.

### `demonstration.courriels_de_la_demonstration`

- Ancien nom : `courriels_de_la_demonstration`, base démonstration
- Niveau : Autre base
- État : supprimée : Base de démonstration (database/migrations-demonstration) : les courriels montrés. L'ancien site de démonstration disparaît (décision du 7 décembre 2026) : la démonstration publique est la maquette, qui ne touche à aucune base.

Colonnes : aucune ; la table disparaît avec sa migration de création, sans reprise.

## Écarts sans décision

Points où le schéma réel et le cahier se contredisent sans qu'une décision de l'éditeur, le protocole ou une décision notée ne tranche. Ce fichier écrit ce qui est dit pour chacun, en attendant la décision ; un écart tranché le dit et garde son numéro.

1. Factures d'honoraires du cabinet. Tranché par l'étude des types d'activité (décision du 8 décembre 2026) : un cabinet d'expertise comptable a ses établissements, comme toute société, et y facture ses honoraires avec le moteur de vente de toutes les sociétés (`honoraires_a_facturer`, module 17 de la maquette) ; la garde etablissements\_jamais\_dans\_un\_cabinet disparaît. Les honoraires convenus restent dans honoraires\_dossier.
2. Ce que la société garde à la fin du lien. RG-LI-10 dit que la société garde toutes ses données ; S40 fait de la production du cabinet une donnée du cabinet et ne copie chez le client que les livrables remis. Pour la paie (salariés, bulletins non remis, DSN), les registres légaux de la société (registre des décisions, mouvements de titres, registre unique du personnel) et les bénéficiaires effectifs, rien ne dit s'ils sont des livrables remis ou s'ils restent au seul cabinet. Ce fichier les met dans la société du cabinet, avec une copie dans documents\_remis pour ce qui est remis.
3. Prix unitaires HT à six décimales. Le schéma réel garde prix\_unitaire\_ht en decimal(18,6) (lignes de devis, de facture, d'avoir, d'achat, d'avoir fournisseur) ; le protocole veut des montants en centimes entiers et ne dit rien d'un prix unitaire plus fin que le centime. Ce fichier écrit un bigint en millionièmes d'euro.
4. Suppression en cascade des lignes d'un brouillon. Tranché pour toutes les tables (RG-BD-07) : aucune clé n'est en cascade. Une action qui supprime un brouillon supprime ses lignes, puis le brouillon, dans la même transaction ; une action qui supprime une affectation supprime ses autorisations, puis l'affectation. Le schéma réel supprime en cascade les lignes avec leur document (lignes\_devis, lignes\_facture, lignes\_avoir, lignes\_achat, lignes\_avoir\_fournisseur, lignes\_inventaire\_ouverture, taux\_factures\_achat, taux\_avoirs\_fournisseur) et les événements avec leur transmission (evenements\_transmission\_pdp) : chaque module de la maquette retire « ; en cascade » des tables qu'il met en service, comme le module 1 pour autorisations\_affectations.

## Contrôle : `app:verifier-isolation`

La commande vérifie chaque nuit, en production comme en développement, toute la base, par Laravel et par SQL, et prévient l'éditeur au moindre problème. Chaque contrôle SQL ci-dessous doit rendre zéro ligne. Ils suivent la forme des contrôles d'aujourd'hui : « Établissements dans leur société », « Références entre lignes », « Comptes cités », « Références polymorphes », « Ventes et encaissements », « Chaînes », « Clés composées », « Déclencheurs ». Les contrôles Laravel « Portée des modèles » et « Ce que chaque compte voit » couvrent les mêmes tables.

### Tables connues

Toute table de la base a sa portée dans `ReglesDIsolation::PORTEES` ; une table sans portée est signalée. Les tables supprimées en sortent, avec `TABLES_DE_LA_DEMONSTRATION`.

| Table | Portée | Déclencheurs attendus |
| --- | --- | --- |
| `societes` | RACINE | 4 |
| `regimes_tva_societe` | SOCIETE | 3 |
| `etablissements` | SOCIETE | 11 |
| `users` | SOCIETE | 4 |
| `doubles_authentifications` | SOCIETE | 0 |
| `codes_de_secours` | SOCIETE | 1 |
| `identifiants` | SOCIETE | 2 |
| `sirets_etablissements` | SOCIETE | 2 |
| `periodes_activite` | ETABLISSEMENT | 2 |
| `affectations` | SOCIETE | 4 |
| `autorisations_affectations` | DERIVEE | 2 |
| `autorisations_societe` | SOCIETE | 2 |
| `referentiel_autorisations_etablissement` | GLOBALE | 0 |
| `referentiel_autorisations_societe` | GLOBALE | 0 |
| `demandes_inscription` | GLOBALE | 0 |
| `transmissions_propriete` | SOCIETE | 0 |
| `sequences_documents` | ETABLISSEMENT | 0 |
| `journal_audit` | SOCIETE | 4 |
| `tetes_journal_audit` | SOCIETE | 2 |
| `traces_audit` | SOCIETE | 3 |
| `verifications_societe` | SOCIETE | 3 |
| `codes_confirmation` | SOCIETE | 2 |
| `pieces_verification` | SOCIETE | 2 |
| `ecarts_sirene` | SOCIETE | 0 |
| `changements_fin_exercice` | SOCIETE | 3 |
| `echanges_interfaces` | SOCIETE | 3 |
| `cabinets` | SOCIETE | 3 |
| `dossiers_cabinet` | SOCIETE | 3 |
| `equipes_dossier` | SOCIETE | 1 |
| `invitations_cabinet` | SOCIETE | 1 |
| `liens_cabinet` | SOCIETE | 6 |
| `autorisations_cabinet` | SOCIETE | 0 |
| `referentiel_autorisations_cabinet` | GLOBALE | 0 |
| `partages_dossier` | SOCIETE | 1 |
| `referentiel_partages_dossier` | GLOBALE | 0 |
| `etablissements_cabinet` | SOCIETE | 2 |
| `comptes_expert_comptable` | SOCIETE | 3 |
| `suivis_pieces_cabinet` | SOCIETE | 1 |
| `questions_pieces` | SOCIETE | 2 |
| `clients` | ETABLISSEMENT | 0 |
| `fournisseurs` | SOCIETE | 10 |
| `produits` | ETABLISSEMENT | 4 |
| `services` | ETABLISSEMENT | 0 |
| `consultations_vies` | ETABLISSEMENT | 3 |
| `postes_reconnus` | ETABLISSEMENT | 0 |
| `clotures_caisse` | ETABLISSEMENT | 4 |
| `clotures_caisse_personnelles` | ETABLISSEMENT | 3 |
| `clotures_caisse_personnelles_factures` | ETABLISSEMENT | 3 |
| `clotures_caisse_personnelles_paiements` | ETABLISSEMENT | 3 |
| `clotures_caisse_personnelles_rachats` | ETABLISSEMENT | 4 |
| `clotures_periodes` | ETABLISSEMENT | 4 |
| `archives_fiscales` | ETABLISSEMENT | 3 |
| `devis` | ETABLISSEMENT | 1 |
| `lignes_devis` | ETABLISSEMENT | 0 |
| `factures` | ETABLISSEMENT | 3 |
| `lignes_facture` | ETABLISSEMENT | 1 |
| `preuves_operation` | ETABLISSEMENT | 3 |
| `bordereaux_detaxe` | ETABLISSEMENT | 3 |
| `visas_detaxe` | ETABLISSEMENT | 3 |
| `recus_paiement` | ETABLISSEMENT | 3 |
| `paiements` | ETABLISSEMENT | 4 |
| `paiement_allocations` | ETABLISSEMENT | 3 |
| `lignes_recu_paiement` | ETABLISSEMENT | 3 |
| `avoirs` | ETABLISSEMENT | 2 |
| `lignes_avoir` | ETABLISSEMENT | 1 |
| `avoir_allocations` | ETABLISSEMENT | 3 |
| `paniers_caisse` | ETABLISSEMENT | 0 |
| `envois_documents` | ETABLISSEMENT | 0 |
| `tetes_registre_fiscal` | ETABLISSEMENT | 0 |
| `enregistrements_fiscaux` | ETABLISSEMENT | 5 |
| `traces_evenements` | ETABLISSEMENT | 3 |
| `actions_traitees` | ETABLISSEMENT | 0 |
| `liens_des_devis` | ETABLISSEMENT | 0 |
| `reponses_des_devis` | ETABLISSEMENT | 3 |
| `factures_achat` | ETABLISSEMENT | 4 |
| `lignes_achat` | ETABLISSEMENT | 1 |
| `avoirs_fournisseur` | ETABLISSEMENT | 2 |
| `lignes_avoir_fournisseur` | ETABLISSEMENT | 0 |
| `taux_factures_achat` | ETABLISSEMENT | 0 |
| `taux_avoirs_fournisseur` | ETABLISSEMENT | 0 |
| `pieces_fournisseur` | ETABLISSEMENT | 4 |
| `inventaires_ouverture` | ETABLISSEMENT | 2 |
| `lignes_inventaire_ouverture` | ETABLISSEMENT | 0 |
| `mouvements_stock` | ETABLISSEMENT | 8 |
| `declarations_prealables` | SOCIETE | 3 |
| `pieces_declaration_prealable` | SOCIETE | 3 |
| `livres_police` | ETABLISSEMENT | 6 |
| `rachats` | ETABLISSEMENT | 8 |
| `objets_rachetes` | ETABLISSEMENT | 6 |
| `mentions_rachat` | ETABLISSEMENT | 4 |
| `pieces_rachat` | ETABLISSEMENT | 3 |
| `presentations_livre` | ETABLISSEMENT | 4 |
| `connexions_pdp` | SOCIETE | 1 |
| `adresses_reception_pdp` | ETABLISSEMENT | 0 |
| `transmissions_pdp` | ETABLISSEMENT | 0 |
| `evenements_transmission_pdp` | DERIVEE | 0 |
| `types_de_charge_de_la_societe` | SOCIETE | 0 |
| `charges` | SOCIETE | 6 |
| `lignes_de_charge` | SOCIETE | 2 |
| `pieces_de_charge` | SOCIETE | 3 |
| `credits_de_tva` | SOCIETE | 4 |
| `remboursements_credit_tva` | SOCIETE | 4 |
| `connexions_bancaires` | SOCIETE | 1 |
| `comptes_bancaires_societe` | SOCIETE | 0 |
| `operations_bancaires` | SOCIETE | 3 |
| `preferences_tableau_de_bord` | SOCIETE | 0 |
| `actions_traitees_de_la_societe` | SOCIETE | 0 |
| `telechargements_documents` | SOCIETE | 2 |
| `notifications` | DERIVEE | 0 |
| `password_reset_tokens` | TECHNIQUE | 0 |
| `sessions` | TECHNIQUE | 0 |
| `cache` | TECHNIQUE | 0 |
| `cache_locks` | TECHNIQUE | 0 |
| `jobs` | TECHNIQUE | 0 |
| `job_batches` | TECHNIQUE | 0 |
| `failed_jobs` | TECHNIQUE | 0 |
| `exercices_dossier` | SOCIETE | 1 |
| `parametres_fiscaux_dossier` | SOCIETE | 3 |
| `lettres_mission` | SOCIETE | 2 |
| `missions_dossier` | SOCIETE | 0 |
| `vigilances_lcbft` | SOCIETE | 3 |
| `beneficiaires_effectifs` | SOCIETE | 0 |
| `comptes_bancaires_dossier` | SOCIETE | 0 |
| `comptes_dossier` | SOCIETE | 1 |
| `tiers_dossier` | SOCIETE | 0 |
| `journaux_dossier` | SOCIETE | 0 |
| `periodes_comptables` | SOCIETE | 1 |
| `ecritures` | SOCIETE | 4 |
| `lignes_ecriture` | SOCIETE | 1 |
| `lettrages` | SOCIETE | 0 |
| `lignes_lettrage` | SOCIETE | 0 |
| `pieces_dossier` | SOCIETE | 1 |
| `propositions_ecriture` | SOCIETE | 0 |
| `regles_affectation` | SOCIETE | 0 |
| `modeles_ecriture` | SOCIETE | 0 |
| `imports_ecritures` | SOCIETE | 0 |
| `releves_bancaires` | SOCIETE | 0 |
| `operations_bancaires_dossier` | SOCIETE | 0 |
| `rapprochements_bancaires` | SOCIETE | 0 |
| `declarations_fiscales` | SOCIETE | 2 |
| `valeurs_declaration` | SOCIETE | 1 |
| `transmissions_edi` | SOCIETE | 2 |
| `echeances_dossier` | SOCIETE | 0 |
| `immobilisations` | SOCIETE | 0 |
| `annuites_amortissement` | SOCIETE | 0 |
| `travaux_inventaire` | SOCIETE | 0 |
| `cycles_revision` | SOCIETE | 0 |
| `revisions_cycle` | SOCIETE | 0 |
| `controles_revision` | SOCIETE | 0 |
| `visas_revision` | SOCIETE | 3 |
| `feuilles_travail` | SOCIETE | 0 |
| `points_en_suspens` | SOCIETE | 0 |
| `clotures_exercice_dossier` | SOCIETE | 1 |
| `fec_generes` | SOCIETE | 3 |
| `correspondances_liasse_cabinet` | SOCIETE | 3 |
| `plaquettes` | SOCIETE | 0 |
| `attestations` | SOCIETE | 1 |
| `temps_passes` | SOCIETE | 0 |
| `honoraires_dossier` | SOCIETE | 0 |
| `taches_dossier` | SOCIETE | 0 |
| `signatures_electroniques` | SOCIETE | 1 |
| `pieces_deposees` | SOCIETE | 2 |
| `documents_remis` | SOCIETE | 3 |
| `questions_dossier` | SOCIETE | 1 |
| `demandes_documents` | SOCIETE | 0 |
| `fils_messages` | SOCIETE | 1 |
| `messages` | SOCIETE | 4 |
| `salaries` | SOCIETE | 0 |
| `contrats_travail` | SOCIETE | 0 |
| `variables_paie` | SOCIETE | 4 |
| `bulletins_paie` | SOCIETE | 1 |
| `lignes_bulletin` | SOCIETE | 0 |
| `declarations_sociales` | SOCIETE | 0 |
| `associes` | SOCIETE | 0 |
| `operations_juridiques` | SOCIETE | 0 |
| `registres_juridiques` | SOCIETE | 3 |
| `mouvements_titres` | SOCIETE | 3 |
| `formalites` | SOCIETE | 0 |
| `travaux_conseil` | SOCIETE | 0 |
| `foyers_fiscaux` | SOCIETE | 1 |
| `membres_foyer` | SOCIETE | 0 |
| `revenus_foyer` | SOCIETE | 0 |
| `chronologies_controle` | SOCIETE | 0 |
| `biens_immobiliers` | SOCIETE | 0 |
| `quotes_parts` | SOCIETE | 0 |
| `fonds_dedies` | SOCIETE | 0 |
| `perimetres_consolidation` | SOCIETE | 0 |
| `pcg_comptes` | GLOBALE | 0 |
| `formulaires_fiscaux` | GLOBALE | 0 |
| `cases_formulaires` | GLOBALE | 0 |
| `correspondances_liasse` | GLOBALE | 0 |
| `parametres_paie` | GLOBALE | 0 |
| `conventions_collectives` | GLOBALE | 0 |
| `versions_des_regles` | GLOBALE | 0 |
| `taux_tva_territoires` | GLOBALE | 0 |
| `migrations` | TECHNIQUE | 0 |

### Contrôles par table

Pour chaque table d'un établissement, d'une société, d'un lien ou du cabinet : la clé de sa portée, puis chaque référence. Une table d'un établissement qui cite un compte refuse aussi un expert-comptable déclaré, compte de la société sans établissement (décision du 7 décembre 2026), sauf la colonne qui inscrit sa lecture au journal des événements (S12) ; un compte d'un cabinet n'est d'aucune société cliente, et le contrôle de la société le refuse dans les établissements d'un client, un membre du cabinet n'agissant que dans les établissements de son cabinet.

#### `regimes_tva_societe`

```sql
-- Clé de sa portée
select 'regimes_tva_societe' where not exists (select 1 from pg_constraint c where c.conrelid = 'regimes_tva_societe'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from regimes_tva_societe t join users r on r.id = t.saisi_par where r.societe_id <> t.societe_id;
```

#### `etablissements`

```sql
-- Clé de sa portée
select 'etablissements' where not exists (select 1 from pg_constraint c where c.conrelid = 'etablissements'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
```

#### `users`

```sql
-- Clé de sa portée
select 'users' where not exists (select 1 from pg_constraint c where c.conrelid = 'users'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from users t join users u on u.id = t.cree_par where u.societe_id <> t.societe_id;
-- Compte cité
select t.id from users t join users u on u.id = t.acces_redonne_par where u.societe_id <> t.societe_id;
-- Compte cité
select t.id from users t join users u on u.id = t.statut_change_par where u.societe_id <> t.societe_id;
```

#### `doubles_authentifications`

```sql
-- Clé de sa portée
select 'doubles_authentifications' where not exists (select 1 from pg_constraint c where c.conrelid = 'doubles_authentifications'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from doubles_authentifications t join users r on r.id = t.user_id where r.societe_id <> t.societe_id;
```

#### `codes_de_secours`

```sql
-- Clé de sa portée
select 'codes_de_secours' where not exists (select 1 from pg_constraint c where c.conrelid = 'codes_de_secours'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from codes_de_secours t join users r on r.id = t.user_id where r.societe_id <> t.societe_id;
```

#### `identifiants`

```sql
-- Clé de sa portée
select 'identifiants' where not exists (select 1 from pg_constraint c where c.conrelid = 'identifiants'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from identifiants t join users r on r.id = t.user_id where r.societe_id <> t.societe_id;
-- Établissement dans la société de la ligne
select t.id from identifiants t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```

#### `sirets_etablissements`

```sql
-- Clé de sa portée
select 'sirets_etablissements' where not exists (select 1 from pg_constraint c where c.conrelid = 'sirets_etablissements'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Établissement dans la société de la ligne
select t.id from sirets_etablissements t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```

#### `periodes_activite`

```sql
-- Clé de sa portée
select 'periodes_activite' where not exists (select 1 from pg_constraint c where c.conrelid = 'periodes_activite'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Compte cité
select t.id from periodes_activite t join users u on u.id = t.ouverte_par where u.societe_id <> t.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from periodes_activite t join affectations a on a.user_id = t.ouverte_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Compte cité
select t.id from periodes_activite t join users u on u.id = t.fermee_par where u.societe_id <> t.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from periodes_activite t join affectations a on a.user_id = t.fermee_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from periodes_activite t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```

#### `affectations`

```sql
-- Clé de sa portée
select 'affectations' where not exists (select 1 from pg_constraint c where c.conrelid = 'affectations'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from affectations t join users u on u.id = t.nomme_par where u.societe_id <> t.societe_id;
-- Compte cité
select t.id from affectations t join users r on r.id = t.user_id where r.societe_id <> t.societe_id;
-- Établissement dans la société de la ligne
select t.id from affectations t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```

#### `autorisations_societe`

```sql
-- Clé de sa portée
select 'autorisations_societe' where not exists (select 1 from pg_constraint c where c.conrelid = 'autorisations_societe'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.user_id, t.autorisation from autorisations_societe t join users r on r.id = t.user_id where r.societe_id <> t.societe_id;
```

#### `transmissions_propriete`

```sql
-- Clé de sa portée
select 'transmissions_propriete' where not exists (select 1 from pg_constraint c where c.conrelid = 'transmissions_propriete'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from transmissions_propriete t join users r on r.id = t.demandee_par where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from transmissions_propriete t join users r on r.id = t.destinataire_id where r.societe_id <> t.societe_id;
```

#### `sequences_documents`

```sql
-- Clé de sa portée
select 'sequences_documents' where not exists (select 1 from pg_constraint c where c.conrelid = 'sequences_documents'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
```

#### `journal_audit`

```sql
-- Clé de sa portée
select 'journal_audit' where not exists (select 1 from pg_constraint c where c.conrelid = 'journal_audit'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from journal_audit t join users u on u.id = t.auteur_id where u.societe_id <> t.societe_id and not exists (select 1 from liens_cabinet l where l.societe_id = t.societe_id and l.cabinet_id = u.societe_id);
-- Établissement dans la société de la ligne
select t.id from journal_audit t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```

#### `tetes_journal_audit`

```sql
-- Clé de sa portée
select 'tetes_journal_audit' where not exists (select 1 from pg_constraint c where c.conrelid = 'tetes_journal_audit'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Établissement dans la société de la ligne
select t.id from tetes_journal_audit t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```

#### `traces_audit`

```sql
-- Clé de sa portée
select 'traces_audit' where not exists (select 1 from pg_constraint c where c.conrelid = 'traces_audit'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.entree_audit_id from traces_audit t join journal_audit r on r.id = t.entree_audit_id where r.societe_id <> t.societe_id;
```

#### `verifications_societe`

```sql
-- Clé de sa portée
select 'verifications_societe' where not exists (select 1 from pg_constraint c where c.conrelid = 'verifications_societe'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from verifications_societe t join users u on u.id = t.auteur_id where u.societe_id <> t.societe_id;
-- Établissement dans la société de la ligne
select t.id from verifications_societe t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```

#### `codes_confirmation`

```sql
-- Clé de sa portée
select 'codes_confirmation' where not exists (select 1 from pg_constraint c where c.conrelid = 'codes_confirmation'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from codes_confirmation t join users u on u.id = t.demande_par where u.societe_id <> t.societe_id;
```

#### `pieces_verification`

```sql
-- Clé de sa portée
select 'pieces_verification' where not exists (select 1 from pg_constraint c where c.conrelid = 'pieces_verification'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from pieces_verification t join users u on u.id = t.deposee_par where u.societe_id <> t.societe_id;
```

#### `ecarts_sirene`

```sql
-- Clé de sa portée
select 'ecarts_sirene' where not exists (select 1 from pg_constraint c where c.conrelid = 'ecarts_sirene'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from ecarts_sirene t join users u on u.id = t.verifie_par where u.societe_id <> t.societe_id;
-- Établissement dans la société de la ligne
select t.id from ecarts_sirene t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```

#### `changements_fin_exercice`

```sql
-- Clé de sa portée
select 'changements_fin_exercice' where not exists (select 1 from pg_constraint c where c.conrelid = 'changements_fin_exercice'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
```

#### `echanges_interfaces`

```sql
-- Clé de sa portée
select 'echanges_interfaces' where not exists (select 1 from pg_constraint c where c.conrelid = 'echanges_interfaces'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Établissement dans la société de la ligne
select t.id from echanges_interfaces t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```

#### `cabinets`

```sql
-- Clé de sa portée
select 'cabinets' where not exists (select 1 from pg_constraint c where c.conrelid = 'cabinets'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
```

#### `dossiers_cabinet`

```sql
-- Clé de sa portée
select 'dossiers_cabinet' where not exists (select 1 from pg_constraint c where c.conrelid = 'dossiers_cabinet'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from dossiers_cabinet t join liens_cabinet r on r.id = t.lien_id where r.cabinet_id <> t.societe_id;
-- Référence entre lignes
select t.id from dossiers_cabinet t join dossiers_cabinet r on r.id = t.dossier_entreprise_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from dossiers_cabinet t join users r on r.id = t.cree_par where r.societe_id <> t.societe_id;
```

#### `equipes_dossier`

```sql
-- Clé de sa portée
select 'equipes_dossier' where not exists (select 1 from pg_constraint c where c.conrelid = 'equipes_dossier'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from equipes_dossier t join users u on u.id = t.confie_par where u.societe_id <> t.societe_id;
-- Compte cité
select t.id from equipes_dossier t join users r on r.id = t.user_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from equipes_dossier t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
```

#### `invitations_cabinet`

```sql
-- Clé de sa portée
select 'invitations_cabinet' where not exists (select 1 from pg_constraint c where c.conrelid = 'invitations_cabinet'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from invitations_cabinet t join users r on r.id = t.invitee_par where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from invitations_cabinet t join users r on r.id = t.retiree_par where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from invitations_cabinet t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
```

#### `liens_cabinet`

```sql
-- Clé de sa portée
select 'liens_cabinet' where not exists (select 1 from pg_constraint c where c.conrelid = 'liens_cabinet'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Société visée
select t.id from liens_cabinet t join societes r on r.id = t.cabinet_id where r.type_activite <> 'cabinet';
-- Compte cité
select t.id from liens_cabinet t join users u on u.id = t.demande_par where u.societe_id <> t.societe_id;
-- Compte cité
select t.id from liens_cabinet t join users u on u.id = t.repondu_par where u.societe_id <> t.societe_id;
-- Compte cité
select t.id from liens_cabinet t join users u on u.id = t.termine_par where u.societe_id <> t.societe_id;
```

#### `autorisations_cabinet`

```sql
-- Clé de sa portée
select 'autorisations_cabinet' where not exists (select 1 from pg_constraint c where c.conrelid = 'autorisations_cabinet'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.lien_id, t.autorisation from autorisations_cabinet t join liens_cabinet r on r.id = t.lien_id where r.societe_id <> t.societe_id;
```

#### `partages_dossier`

```sql
-- Clé de sa portée
select 'partages_dossier' where not exists (select 1 from pg_constraint c where c.conrelid = 'partages_dossier'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.lien_id, t.partage from partages_dossier t join liens_cabinet r on r.id = t.lien_id where r.societe_id <> t.societe_id;
```

#### `etablissements_cabinet`

```sql
-- Clé de sa portée
select 'etablissements_cabinet' where not exists (select 1 from pg_constraint c where c.conrelid = 'etablissements_cabinet'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.lien_id, t.etablissement_id from etablissements_cabinet t join liens_cabinet r on r.id = t.lien_id where r.societe_id <> t.societe_id;
-- Établissement dans la société de la ligne
select t.lien_id, t.etablissement_id from etablissements_cabinet t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```

#### `comptes_expert_comptable`

```sql
-- Clé de sa portée
select 'comptes_expert_comptable' where not exists (select 1 from pg_constraint c where c.conrelid = 'comptes_expert_comptable'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from comptes_expert_comptable t join liens_cabinet r on r.id = t.lien_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from comptes_expert_comptable t join users r on r.id = t.user_id where r.societe_id <> t.societe_id;
```

#### `suivis_pieces_cabinet`

```sql
-- Clé de sa portée
select 'suivis_pieces_cabinet' where not exists (select 1 from pg_constraint c where c.conrelid = 'suivis_pieces_cabinet'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from suivis_pieces_cabinet t join liens_cabinet r on r.id = t.lien_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from suivis_pieces_cabinet t join liens_cabinet r on r.id = t.lien_id where r.cabinet_id <> t.cabinet_id;
-- Établissement dans la société de la ligne
select t.id from suivis_pieces_cabinet t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from suivis_pieces_cabinet t join factures r on r.id = t.facture_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from suivis_pieces_cabinet t join avoirs r on r.id = t.avoir_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from suivis_pieces_cabinet t join paiements r on r.id = t.paiement_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from suivis_pieces_cabinet t join clotures_caisse r on r.id = t.cloture_caisse_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from suivis_pieces_cabinet t join factures_achat r on r.id = t.facture_achat_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from suivis_pieces_cabinet t join avoirs_fournisseur r on r.id = t.avoir_fournisseur_id where r.etablissement_id <> t.etablissement_id;
-- Compte cité
select t.id from suivis_pieces_cabinet t join users r on r.id = t.traitee_par where r.societe_id <> t.cabinet_id;
-- Société visée
select t.id from suivis_pieces_cabinet t join societes r on r.id = t.cabinet_id where r.type_activite <> 'cabinet';
```

#### `questions_pieces`

```sql
-- Clé de sa portée
select 'questions_pieces' where not exists (select 1 from pg_constraint c where c.conrelid = 'questions_pieces'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from questions_pieces t join liens_cabinet r on r.id = t.lien_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from questions_pieces t join liens_cabinet r on r.id = t.lien_id where r.cabinet_id <> t.cabinet_id;
-- Référence entre lignes
select t.id from questions_pieces t join suivis_pieces_cabinet r on r.id = t.suivi_piece_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from questions_pieces t join users r on r.id = t.posee_par where r.societe_id <> t.cabinet_id;
-- Compte cité
select t.id from questions_pieces t join users r on r.id = t.repondue_par where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from questions_pieces t join pieces_deposees r on r.id = t.piece_deposee_id where r.societe_id <> t.societe_id;
-- Société visée
select t.id from questions_pieces t join societes r on r.id = t.cabinet_id where r.type_activite <> 'cabinet';
```

#### `clients`

```sql
-- Clé de sa portée
select 'clients' where not exists (select 1 from pg_constraint c where c.conrelid = 'clients'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
```

#### `fournisseurs`

```sql
-- Clé de sa portée
select 'fournisseurs' where not exists (select 1 from pg_constraint c where c.conrelid = 'fournisseurs'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from fournisseurs t join users u on u.id = t.cree_par where (u.societe_id <> t.societe_id or u.role_societe = 'expert_comptable');
-- Compte cité
select t.id from fournisseurs t join users u on u.id = t.modifie_par where (u.societe_id <> t.societe_id or u.role_societe = 'expert_comptable');
-- Établissement dans la société de la ligne
select t.id from fournisseurs t join etablissements r on r.id = t.cree_dans_etablissement_id where r.societe_id <> t.societe_id;
-- Établissement dans la société de la ligne
select t.id from fournisseurs t join etablissements r on r.id = t.modifie_dans_etablissement_id where r.societe_id <> t.societe_id;
```

#### `produits`

```sql
-- Clé de sa portée
select 'produits' where not exists (select 1 from pg_constraint c where c.conrelid = 'produits'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Établissement dans la société de la ligne
select t.id from produits t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from produits t join fournisseurs r on r.id = t.fournisseur_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from produits t join objets_rachetes r on r.id = t.objet_rachete_id where r.etablissement_id <> t.etablissement_id;
```

#### `services`

```sql
-- Clé de sa portée
select 'services' where not exists (select 1 from pg_constraint c where c.conrelid = 'services'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
```

#### `consultations_vies`

```sql
-- Clé de sa portée
select 'consultations_vies' where not exists (select 1 from pg_constraint c where c.conrelid = 'consultations_vies'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Compte cité
select t.id from consultations_vies t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.consultee_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from consultations_vies t join affectations a on a.user_id = t.consultee_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from consultations_vies t join clients r on r.id = t.client_id where r.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from consultations_vies t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```

#### `postes_reconnus`

```sql
-- Clé de sa portée
select 'postes_reconnus' where not exists (select 1 from pg_constraint c where c.conrelid = 'postes_reconnus'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Compte cité
select t.id from postes_reconnus t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.reconnu_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from postes_reconnus t join affectations a on a.user_id = t.reconnu_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Compte cité
select t.id from postes_reconnus t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.retire_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from postes_reconnus t join affectations a on a.user_id = t.retire_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from postes_reconnus t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```

#### `clotures_caisse`

```sql
-- Clé de sa portée
select 'clotures_caisse' where not exists (select 1 from pg_constraint c where c.conrelid = 'clotures_caisse'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Compte cité
select t.id from clotures_caisse t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.cree_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from clotures_caisse t join affectations a on a.user_id = t.cree_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from clotures_caisse t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```

#### `clotures_caisse_personnelles`

```sql
-- Clé de sa portée
select 'clotures_caisse_personnelles' where not exists (select 1 from pg_constraint c where c.conrelid = 'clotures_caisse_personnelles'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Compte cité
select t.id from clotures_caisse_personnelles t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.vendeur_id where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from clotures_caisse_personnelles t join affectations a on a.user_id = t.vendeur_id and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Compte cité
select t.id from clotures_caisse_personnelles t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.fermee_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from clotures_caisse_personnelles t join affectations a on a.user_id = t.fermee_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from clotures_caisse_personnelles t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```

#### `clotures_caisse_personnelles_factures`

```sql
-- Clé de sa portée
select 'clotures_caisse_personnelles_factures' where not exists (select 1 from pg_constraint c where c.conrelid = 'clotures_caisse_personnelles_factures'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Référence entre lignes
select t.facture_id from clotures_caisse_personnelles_factures t join factures r on r.id = t.facture_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.facture_id from clotures_caisse_personnelles_factures t join clotures_caisse_personnelles r on r.id = t.cloture_caisse_personnelle_id where r.etablissement_id <> t.etablissement_id;
```

#### `clotures_caisse_personnelles_paiements`

```sql
-- Clé de sa portée
select 'clotures_caisse_personnelles_paiements' where not exists (select 1 from pg_constraint c where c.conrelid = 'clotures_caisse_personnelles_paiements'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Référence entre lignes
select t.paiement_id from clotures_caisse_personnelles_paiements t join paiements r on r.id = t.paiement_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.paiement_id from clotures_caisse_personnelles_paiements t join clotures_caisse_personnelles r on r.id = t.cloture_caisse_personnelle_id where r.etablissement_id <> t.etablissement_id;
```

#### `clotures_caisse_personnelles_rachats`

```sql
-- Clé de sa portée
select 'clotures_caisse_personnelles_rachats' where not exists (select 1 from pg_constraint c where c.conrelid = 'clotures_caisse_personnelles_rachats'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Référence entre lignes
select t.rachat_id from clotures_caisse_personnelles_rachats t join rachats r on r.id = t.rachat_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.rachat_id from clotures_caisse_personnelles_rachats t join clotures_caisse_personnelles r on r.id = t.cloture_caisse_personnelle_id where r.etablissement_id <> t.etablissement_id;
```

#### `clotures_periodes`

```sql
-- Clé de sa portée
select 'clotures_periodes' where not exists (select 1 from pg_constraint c where c.conrelid = 'clotures_periodes'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from clotures_periodes t join clotures_caisse r on r.id = t.premiere_cloture_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from clotures_periodes t join clotures_caisse r on r.id = t.derniere_cloture_id where r.etablissement_id <> t.etablissement_id;
```

#### `archives_fiscales`

```sql
-- Clé de sa portée
select 'archives_fiscales' where not exists (select 1 from pg_constraint c where c.conrelid = 'archives_fiscales'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from archives_fiscales t join clotures_periodes r on r.id = t.cloture_periode_id where r.etablissement_id <> t.etablissement_id;
```

#### `devis`

```sql
-- Clé de sa portée
select 'devis' where not exists (select 1 from pg_constraint c where c.conrelid = 'devis'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from devis t join clients r on r.id = t.client_id where r.etablissement_id <> t.etablissement_id;
```

#### `lignes_devis`

```sql
-- Clé de sa portée
select 'lignes_devis' where not exists (select 1 from pg_constraint c where c.conrelid = 'lignes_devis'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from lignes_devis t join devis r on r.id = t.devis_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from lignes_devis t join produits r on r.id = t.produit_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from lignes_devis t join services r on r.id = t.service_id where r.etablissement_id <> t.etablissement_id;
```

#### `factures`

```sql
-- Clé de sa portée
select 'factures' where not exists (select 1 from pg_constraint c where c.conrelid = 'factures'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Compte cité
select t.id from factures t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.cree_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from factures t join affectations a on a.user_id = t.cree_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from factures t join factures r on r.id = t.facture_rectifiee_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from factures t join clients r on r.id = t.client_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from factures t join devis r on r.id = t.devis_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from factures t join consultations_vies r on r.id = t.consultation_vies_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from factures t join clotures_caisse r on r.id = t.cloture_caisse_id where r.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from factures t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```

#### `lignes_facture`

```sql
-- Clé de sa portée
select 'lignes_facture' where not exists (select 1 from pg_constraint c where c.conrelid = 'lignes_facture'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from lignes_facture t join factures r on r.id = t.facture_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from lignes_facture t join produits r on r.id = t.produit_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from lignes_facture t join services r on r.id = t.service_id where r.etablissement_id <> t.etablissement_id;
```

#### `preuves_operation`

```sql
-- Clé de sa portée
select 'preuves_operation' where not exists (select 1 from pg_constraint c where c.conrelid = 'preuves_operation'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Compte cité
select t.id from preuves_operation t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.note_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from preuves_operation t join affectations a on a.user_id = t.note_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from preuves_operation t join factures r on r.id = t.facture_id where r.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from preuves_operation t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```

#### `bordereaux_detaxe`

```sql
-- Clé de sa portée
select 'bordereaux_detaxe' where not exists (select 1 from pg_constraint c where c.conrelid = 'bordereaux_detaxe'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Compte cité
select t.id from bordereaux_detaxe t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.note_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from bordereaux_detaxe t join affectations a on a.user_id = t.note_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from bordereaux_detaxe t join factures r on r.id = t.facture_id where r.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from bordereaux_detaxe t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```

#### `visas_detaxe`

```sql
-- Clé de sa portée
select 'visas_detaxe' where not exists (select 1 from pg_constraint c where c.conrelid = 'visas_detaxe'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Compte cité
select t.id from visas_detaxe t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.note_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from visas_detaxe t join affectations a on a.user_id = t.note_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from visas_detaxe t join bordereaux_detaxe r on r.id = t.bordereau_detaxe_id where r.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from visas_detaxe t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```

#### `recus_paiement`

```sql
-- Clé de sa portée
select 'recus_paiement' where not exists (select 1 from pg_constraint c where c.conrelid = 'recus_paiement'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Compte cité
select t.id from recus_paiement t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.cree_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from recus_paiement t join affectations a on a.user_id = t.cree_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from recus_paiement t join clients r on r.id = t.client_id where r.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from recus_paiement t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```

#### `paiements`

```sql
-- Clé de sa portée
select 'paiements' where not exists (select 1 from pg_constraint c where c.conrelid = 'paiements'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Compte cité
select t.id from paiements t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.cree_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from paiements t join affectations a on a.user_id = t.cree_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from paiements t join clients r on r.id = t.client_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from paiements t join paiements r on r.id = t.contre_passe_paiement_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from paiements t join recus_paiement r on r.id = t.recu_paiement_id where r.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from paiements t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```

#### `paiement_allocations`

```sql
-- Clé de sa portée
select 'paiement_allocations' where not exists (select 1 from pg_constraint c where c.conrelid = 'paiement_allocations'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from paiement_allocations t join paiements r on r.id = t.paiement_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from paiement_allocations t join factures r on r.id = t.facture_id where r.etablissement_id <> t.etablissement_id;
```

#### `lignes_recu_paiement`

```sql
-- Clé de sa portée
select 'lignes_recu_paiement' where not exists (select 1 from pg_constraint c where c.conrelid = 'lignes_recu_paiement'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from lignes_recu_paiement t join recus_paiement r on r.id = t.recu_paiement_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from lignes_recu_paiement t join factures r on r.id = t.facture_id where r.etablissement_id <> t.etablissement_id;
```

#### `avoirs`

```sql
-- Clé de sa portée
select 'avoirs' where not exists (select 1 from pg_constraint c where c.conrelid = 'avoirs'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Compte cité
select t.id from avoirs t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.cree_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from avoirs t join affectations a on a.user_id = t.cree_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from avoirs t join clients r on r.id = t.client_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from avoirs t join clotures_caisse r on r.id = t.cloture_caisse_id where r.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from avoirs t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```

#### `lignes_avoir`

```sql
-- Clé de sa portée
select 'lignes_avoir' where not exists (select 1 from pg_constraint c where c.conrelid = 'lignes_avoir'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from lignes_avoir t join avoirs r on r.id = t.avoir_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from lignes_avoir t join lignes_facture r on r.id = t.ligne_facture_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from lignes_avoir t join produits r on r.id = t.produit_id where r.etablissement_id <> t.etablissement_id;
```

#### `avoir_allocations`

```sql
-- Clé de sa portée
select 'avoir_allocations' where not exists (select 1 from pg_constraint c where c.conrelid = 'avoir_allocations'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from avoir_allocations t join avoirs r on r.id = t.avoir_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from avoir_allocations t join factures r on r.id = t.facture_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from avoir_allocations t join paiements r on r.id = t.paiement_id where r.etablissement_id <> t.etablissement_id;
```

#### `paniers_caisse`

```sql
-- Clé de sa portée
select 'paniers_caisse' where not exists (select 1 from pg_constraint c where c.conrelid = 'paniers_caisse'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Compte cité
select t.id from paniers_caisse t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.user_id where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from paniers_caisse t join affectations a on a.user_id = t.user_id and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from paniers_caisse t join clients r on r.id = t.client_id where r.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from paniers_caisse t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```

#### `envois_documents`

```sql
-- Clé de sa portée
select 'envois_documents' where not exists (select 1 from pg_constraint c where c.conrelid = 'envois_documents'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Compte cité
select t.id from envois_documents t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.envoye_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from envois_documents t join affectations a on a.user_id = t.envoye_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from envois_documents t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```

#### `tetes_registre_fiscal`

```sql
-- Clé de sa portée
select 'tetes_registre_fiscal' where not exists (select 1 from pg_constraint c where c.conrelid = 'tetes_registre_fiscal'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
```

#### `enregistrements_fiscaux`

```sql
-- Clé de sa portée
select 'enregistrements_fiscaux' where not exists (select 1 from pg_constraint c where c.conrelid = 'enregistrements_fiscaux'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Compte cité
select t.id from enregistrements_fiscaux t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.operateur_id where u.societe_id <> e.societe_id and not exists (select 1 from liens_cabinet l where l.societe_id = e.societe_id and l.cabinet_id = u.societe_id);
-- Compte cité : un membre l'est de cet établissement
select t.id from enregistrements_fiscaux t join affectations a on a.user_id = t.operateur_id and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from enregistrements_fiscaux t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```

#### `traces_evenements`

```sql
-- Clé de sa portée
select 'traces_evenements' where not exists (select 1 from pg_constraint c where c.conrelid = 'traces_evenements'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Référence entre lignes
select t.enregistrement_fiscal_id from traces_evenements t join enregistrements_fiscaux r on r.id = t.enregistrement_fiscal_id where r.etablissement_id <> t.etablissement_id;
```

#### `actions_traitees`

```sql
-- Clé de sa portée
select 'actions_traitees' where not exists (select 1 from pg_constraint c where c.conrelid = 'actions_traitees'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Compte cité
select t.id from actions_traitees t join users u on u.id = t.user_id where u.societe_id <> t.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from actions_traitees t join affectations a on a.user_id = t.user_id and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from actions_traitees t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```

#### `liens_des_devis`

```sql
-- Clé de sa portée
select 'liens_des_devis' where not exists (select 1 from pg_constraint c where c.conrelid = 'liens_des_devis'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Compte cité
select t.id from liens_des_devis t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.retire_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from liens_des_devis t join affectations a on a.user_id = t.retire_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from liens_des_devis t join devis r on r.id = t.devis_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from liens_des_devis t join envois_documents r on r.id = t.envoi_document_id where r.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from liens_des_devis t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```

#### `reponses_des_devis`

```sql
-- Clé de sa portée
select 'reponses_des_devis' where not exists (select 1 from pg_constraint c where c.conrelid = 'reponses_des_devis'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from reponses_des_devis t join devis r on r.id = t.devis_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from reponses_des_devis t join liens_des_devis r on r.id = t.lien_du_devis_id where r.etablissement_id <> t.etablissement_id;
```

#### `factures_achat`

```sql
-- Clé de sa portée
select 'factures_achat' where not exists (select 1 from pg_constraint c where c.conrelid = 'factures_achat'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Compte cité
select t.id from factures_achat t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.cree_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from factures_achat t join affectations a on a.user_id = t.cree_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from factures_achat t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from factures_achat t join fournisseurs r on r.id = t.fournisseur_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from factures_achat t join rachats r on r.id = t.rachat_id where r.etablissement_id <> t.etablissement_id;
```

#### `lignes_achat`

```sql
-- Clé de sa portée
select 'lignes_achat' where not exists (select 1 from pg_constraint c where c.conrelid = 'lignes_achat'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from lignes_achat t join factures_achat r on r.id = t.facture_achat_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from lignes_achat t join produits r on r.id = t.produit_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from lignes_achat t join objets_rachetes r on r.id = t.objet_rachete_id where r.etablissement_id <> t.etablissement_id;
```

#### `avoirs_fournisseur`

```sql
-- Clé de sa portée
select 'avoirs_fournisseur' where not exists (select 1 from pg_constraint c where c.conrelid = 'avoirs_fournisseur'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Compte cité
select t.id from avoirs_fournisseur t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.cree_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from avoirs_fournisseur t join affectations a on a.user_id = t.cree_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from avoirs_fournisseur t join factures_achat r on r.id = t.facture_achat_id where r.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from avoirs_fournisseur t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```

#### `lignes_avoir_fournisseur`

```sql
-- Clé de sa portée
select 'lignes_avoir_fournisseur' where not exists (select 1 from pg_constraint c where c.conrelid = 'lignes_avoir_fournisseur'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from lignes_avoir_fournisseur t join avoirs_fournisseur r on r.id = t.avoir_fournisseur_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from lignes_avoir_fournisseur t join lignes_achat r on r.id = t.ligne_achat_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from lignes_avoir_fournisseur t join produits r on r.id = t.produit_id where r.etablissement_id <> t.etablissement_id;
```

#### `taux_factures_achat`

```sql
-- Clé de sa portée
select 'taux_factures_achat' where not exists (select 1 from pg_constraint c where c.conrelid = 'taux_factures_achat'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Compte cité
select t.id from taux_factures_achat t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.ecart_confirme_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from taux_factures_achat t join affectations a on a.user_id = t.ecart_confirme_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from taux_factures_achat t join factures_achat r on r.id = t.facture_achat_id where r.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from taux_factures_achat t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```

#### `taux_avoirs_fournisseur`

```sql
-- Clé de sa portée
select 'taux_avoirs_fournisseur' where not exists (select 1 from pg_constraint c where c.conrelid = 'taux_avoirs_fournisseur'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Compte cité
select t.id from taux_avoirs_fournisseur t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.ecart_confirme_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from taux_avoirs_fournisseur t join affectations a on a.user_id = t.ecart_confirme_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from taux_avoirs_fournisseur t join avoirs_fournisseur r on r.id = t.avoir_fournisseur_id where r.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from taux_avoirs_fournisseur t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```

#### `pieces_fournisseur`

```sql
-- Clé de sa portée
select 'pieces_fournisseur' where not exists (select 1 from pg_constraint c where c.conrelid = 'pieces_fournisseur'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Compte cité
select t.id from pieces_fournisseur t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.ajoutee_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from pieces_fournisseur t join affectations a on a.user_id = t.ajoutee_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from pieces_fournisseur t join factures_achat r on r.id = t.facture_achat_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from pieces_fournisseur t join avoirs_fournisseur r on r.id = t.avoir_fournisseur_id where r.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from pieces_fournisseur t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```

#### `inventaires_ouverture`

```sql
-- Clé de sa portée
select 'inventaires_ouverture' where not exists (select 1 from pg_constraint c where c.conrelid = 'inventaires_ouverture'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Compte cité
select t.id from inventaires_ouverture t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.cree_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from inventaires_ouverture t join affectations a on a.user_id = t.cree_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Compte cité
select t.id from inventaires_ouverture t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.valide_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from inventaires_ouverture t join affectations a on a.user_id = t.valide_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from inventaires_ouverture t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```

#### `lignes_inventaire_ouverture`

```sql
-- Clé de sa portée
select 'lignes_inventaire_ouverture' where not exists (select 1 from pg_constraint c where c.conrelid = 'lignes_inventaire_ouverture'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from lignes_inventaire_ouverture t join inventaires_ouverture r on r.id = t.inventaire_ouverture_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from lignes_inventaire_ouverture t join produits r on r.id = t.produit_id where r.etablissement_id <> t.etablissement_id;
```

#### `mouvements_stock`

```sql
-- Clé de sa portée
select 'mouvements_stock' where not exists (select 1 from pg_constraint c where c.conrelid = 'mouvements_stock'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Compte cité
select t.id from mouvements_stock t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.cree_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from mouvements_stock t join affectations a on a.user_id = t.cree_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from mouvements_stock t join produits r on r.id = t.produit_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from mouvements_stock t join objets_rachetes r on r.id = t.objet_rachete_id where r.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from mouvements_stock t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```

#### `declarations_prealables`

```sql
-- Clé de sa portée
select 'declarations_prealables' where not exists (select 1 from pg_constraint c where c.conrelid = 'declarations_prealables'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from declarations_prealables t join declarations_prealables r on r.id = t.remplacee_par where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from declarations_prealables t join users r on r.id = t.saisie_par where r.societe_id <> t.societe_id;
```

#### `pieces_declaration_prealable`

```sql
-- Clé de sa portée
select 'pieces_declaration_prealable' where not exists (select 1 from pg_constraint c where c.conrelid = 'pieces_declaration_prealable'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from pieces_declaration_prealable t join declarations_prealables r on r.id = t.declaration_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from pieces_declaration_prealable t join users r on r.id = t.deposee_par where r.societe_id <> t.societe_id;
```

#### `livres_police`

```sql
-- Clé de sa portée
select 'livres_police' where not exists (select 1 from pg_constraint c where c.conrelid = 'livres_police'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Établissement dans la société de la ligne
select t.id from livres_police t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from livres_police t join declarations_prealables r on r.id = t.declaration_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from livres_police t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.ouvert_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from livres_police t join affectations a on a.user_id = t.ouvert_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Compte cité
select t.id from livres_police t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.clos_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from livres_police t join affectations a on a.user_id = t.clos_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
```

#### `rachats`

```sql
-- Clé de sa portée
select 'rachats' where not exists (select 1 from pg_constraint c where c.conrelid = 'rachats'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Établissement dans la société de la ligne
select t.id from rachats t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from rachats t join livres_police r on r.id = t.livre_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from rachats t join fournisseurs r on r.id = t.fournisseur_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from rachats t join lignes_achat r on r.id = t.ligne_achat_id where r.etablissement_id <> t.etablissement_id;
-- Compte cité
select t.id from rachats t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.inscrit_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from rachats t join affectations a on a.user_id = t.inscrit_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
```

#### `objets_rachetes`

```sql
-- Clé de sa portée
select 'objets_rachetes' where not exists (select 1 from pg_constraint c where c.conrelid = 'objets_rachetes'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from objets_rachetes t join rachats r on r.id = t.rachat_id where r.etablissement_id <> t.etablissement_id;
```

#### `mentions_rachat`

```sql
-- Clé de sa portée
select 'mentions_rachat' where not exists (select 1 from pg_constraint c where c.conrelid = 'mentions_rachat'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from mentions_rachat t join rachats r on r.id = t.rachat_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from mentions_rachat t join objets_rachetes r on r.id = t.objet_rachete_id where r.etablissement_id <> t.etablissement_id;
-- Compte cité
select t.id from mentions_rachat t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.ecrite_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from mentions_rachat t join affectations a on a.user_id = t.ecrite_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from mentions_rachat t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```

#### `pieces_rachat`

```sql
-- Clé de sa portée
select 'pieces_rachat' where not exists (select 1 from pg_constraint c where c.conrelid = 'pieces_rachat'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from pieces_rachat t join rachats r on r.id = t.rachat_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from pieces_rachat t join mentions_rachat r on r.id = t.mention_id where r.etablissement_id <> t.etablissement_id;
-- Compte cité
select t.id from pieces_rachat t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.ajoutee_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from pieces_rachat t join affectations a on a.user_id = t.ajoutee_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from pieces_rachat t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```

#### `presentations_livre`

```sql
-- Clé de sa portée
select 'presentations_livre' where not exists (select 1 from pg_constraint c where c.conrelid = 'presentations_livre'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from presentations_livre t join livres_police r on r.id = t.livre_id where r.etablissement_id <> t.etablissement_id;
-- Compte cité
select t.id from presentations_livre t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.presente_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from presentations_livre t join affectations a on a.user_id = t.presente_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from presentations_livre t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```

#### `connexions_pdp`

```sql
-- Clé de sa portée
select 'connexions_pdp' where not exists (select 1 from pg_constraint c where c.conrelid = 'connexions_pdp'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from connexions_pdp t join users r on r.id = t.accorde_par where r.societe_id <> t.societe_id;
```

#### `adresses_reception_pdp`

```sql
-- Clé de sa portée
select 'adresses_reception_pdp' where not exists (select 1 from pg_constraint c where c.conrelid = 'adresses_reception_pdp'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Établissement dans la société de la ligne
select t.id from adresses_reception_pdp t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from adresses_reception_pdp t join connexions_pdp r on r.id = t.connexion_id where r.societe_id <> t.societe_id;
```

#### `transmissions_pdp`

```sql
-- Clé de sa portée
select 'transmissions_pdp' where not exists (select 1 from pg_constraint c where c.conrelid = 'transmissions_pdp'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
```

#### `types_de_charge_de_la_societe`

```sql
-- Clé de sa portée
select 'types_de_charge_de_la_societe' where not exists (select 1 from pg_constraint c where c.conrelid = 'types_de_charge_de_la_societe'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from types_de_charge_de_la_societe t join users u on u.id = t.cree_par where u.societe_id <> t.societe_id;
```

#### `charges`

```sql
-- Clé de sa portée
select 'charges' where not exists (select 1 from pg_constraint c where c.conrelid = 'charges'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from charges t join users u on u.id = t.deposee_par where u.societe_id <> t.societe_id and not exists (select 1 from liens_cabinet l where l.societe_id = t.societe_id and l.cabinet_id = u.societe_id);
-- Compte cité
select t.id from charges t join users u on u.id = t.validee_par_compte where u.societe_id <> t.societe_id and not exists (select 1 from liens_cabinet l where l.societe_id = t.societe_id and l.cabinet_id = u.societe_id);
-- Compte cité
select t.id from charges t join users u on u.id = t.renvoyee_par where u.societe_id <> t.societe_id and not exists (select 1 from liens_cabinet l where l.societe_id = t.societe_id and l.cabinet_id = u.societe_id);
-- Établissement dans la société de la ligne
select t.id from charges t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from charges t join types_de_charge_de_la_societe r on r.id = t.type_de_la_societe_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from charges t join charges r on r.id = t.charge_corrigee_id where r.societe_id <> t.societe_id;
```

#### `lignes_de_charge`

```sql
-- Clé de sa portée
select 'lignes_de_charge' where not exists (select 1 from pg_constraint c where c.conrelid = 'lignes_de_charge'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from lignes_de_charge t join charges r on r.id = t.charge_id where r.societe_id <> t.societe_id;
```

#### `pieces_de_charge`

```sql
-- Clé de sa portée
select 'pieces_de_charge' where not exists (select 1 from pg_constraint c where c.conrelid = 'pieces_de_charge'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from pieces_de_charge t join users u on u.id = t.ajoutee_par where u.societe_id <> t.societe_id and not exists (select 1 from liens_cabinet l where l.societe_id = t.societe_id and l.cabinet_id = u.societe_id);
-- Référence entre lignes
select t.id from pieces_de_charge t join charges r on r.id = t.charge_id where r.societe_id <> t.societe_id;
```

#### `credits_de_tva`

```sql
-- Clé de sa portée
select 'credits_de_tva' where not exists (select 1 from pg_constraint c where c.conrelid = 'credits_de_tva'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from credits_de_tva t join users u on u.id = t.saisi_par where u.societe_id <> t.societe_id and not exists (select 1 from liens_cabinet l where l.societe_id = t.societe_id and l.cabinet_id = u.societe_id);
-- Compte cité
select t.id from credits_de_tva t join users u on u.id = t.verifie_par where u.societe_id <> t.societe_id and not exists (select 1 from liens_cabinet l where l.societe_id = t.societe_id and l.cabinet_id = u.societe_id);
```

#### `remboursements_credit_tva`

```sql
-- Clé de sa portée
select 'remboursements_credit_tva' where not exists (select 1 from pg_constraint c where c.conrelid = 'remboursements_credit_tva'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from remboursements_credit_tva t join users r on r.id = t.saisi_par where r.societe_id <> t.societe_id;
```

#### `connexions_bancaires`

```sql
-- Clé de sa portée
select 'connexions_bancaires' where not exists (select 1 from pg_constraint c where c.conrelid = 'connexions_bancaires'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from connexions_bancaires t join users r on r.id = t.accordee_par where r.societe_id <> t.societe_id;
```

#### `comptes_bancaires_societe`

```sql
-- Clé de sa portée
select 'comptes_bancaires_societe' where not exists (select 1 from pg_constraint c where c.conrelid = 'comptes_bancaires_societe'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from comptes_bancaires_societe t join connexions_bancaires r on r.id = t.connexion_id where r.societe_id <> t.societe_id;
```

#### `operations_bancaires`

```sql
-- Clé de sa portée
select 'operations_bancaires' where not exists (select 1 from pg_constraint c where c.conrelid = 'operations_bancaires'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from operations_bancaires t join comptes_bancaires_societe r on r.id = t.compte_bancaire_id where r.societe_id <> t.societe_id;
```

#### `preferences_tableau_de_bord`

```sql
-- Clé de sa portée
select 'preferences_tableau_de_bord' where not exists (select 1 from pg_constraint c where c.conrelid = 'preferences_tableau_de_bord'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from preferences_tableau_de_bord t join users r on r.id = t.user_id where r.societe_id <> t.societe_id;
```

#### `actions_traitees_de_la_societe`

```sql
-- Clé de sa portée
select 'actions_traitees_de_la_societe' where not exists (select 1 from pg_constraint c where c.conrelid = 'actions_traitees_de_la_societe'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from actions_traitees_de_la_societe t join users u on u.id = t.user_id where u.societe_id <> t.societe_id;
```

#### `telechargements_documents`

```sql
-- Clé de sa portée
select 'telechargements_documents' where not exists (select 1 from pg_constraint c where c.conrelid = 'telechargements_documents'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from telechargements_documents t join users u on u.id = t.demande_par where u.societe_id <> t.societe_id and not exists (select 1 from liens_cabinet l where l.societe_id = t.societe_id and l.cabinet_id = u.societe_id);
-- Référence entre lignes
select t.id from telechargements_documents t join liens_cabinet r on r.id = t.lien_id where r.societe_id <> t.societe_id;
```

#### `exercices_dossier`

```sql
-- Clé de sa portée
select 'exercices_dossier' where not exists (select 1 from pg_constraint c where c.conrelid = 'exercices_dossier'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from exercices_dossier t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from exercices_dossier t join users r on r.id = t.clos_par where r.societe_id <> t.societe_id;
```

#### `parametres_fiscaux_dossier`

```sql
-- Clé de sa portée
select 'parametres_fiscaux_dossier' where not exists (select 1 from pg_constraint c where c.conrelid = 'parametres_fiscaux_dossier'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from parametres_fiscaux_dossier t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from parametres_fiscaux_dossier t join users r on r.id = t.saisi_par where r.societe_id <> t.societe_id;
```

#### `lettres_mission`

```sql
-- Clé de sa portée
select 'lettres_mission' where not exists (select 1 from pg_constraint c where c.conrelid = 'lettres_mission'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from lettres_mission t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from lettres_mission t join users r on r.id = t.signee_cabinet_par where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from lettres_mission t join users u on u.id = t.signee_client_par where u.societe_id <> t.societe_id and not exists (select 1 from liens_cabinet l where l.cabinet_id = t.societe_id and l.societe_id = u.societe_id);
-- Référence entre lignes
select t.id from lettres_mission t join lettres_mission r on r.id = t.remplacee_par_id where r.societe_id <> t.societe_id;
```

#### `missions_dossier`

```sql
-- Clé de sa portée
select 'missions_dossier' where not exists (select 1 from pg_constraint c where c.conrelid = 'missions_dossier'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from missions_dossier t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from missions_dossier t join lettres_mission r on r.id = t.lettre_mission_id where r.societe_id <> t.societe_id;
```

#### `vigilances_lcbft`

```sql
-- Clé de sa portée
select 'vigilances_lcbft' where not exists (select 1 from pg_constraint c where c.conrelid = 'vigilances_lcbft'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from vigilances_lcbft t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from vigilances_lcbft t join users r on r.id = t.revue_par where r.societe_id <> t.societe_id;
```

#### `beneficiaires_effectifs`

```sql
-- Clé de sa portée
select 'beneficiaires_effectifs' where not exists (select 1 from pg_constraint c where c.conrelid = 'beneficiaires_effectifs'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from beneficiaires_effectifs t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
```

#### `comptes_bancaires_dossier`

```sql
-- Clé de sa portée
select 'comptes_bancaires_dossier' where not exists (select 1 from pg_constraint c where c.conrelid = 'comptes_bancaires_dossier'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from comptes_bancaires_dossier t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from comptes_bancaires_dossier t join journaux_dossier r on r.id = t.journal_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from comptes_bancaires_dossier t join liens_cabinet r on r.id = t.lien_id where r.societe_id <> t.client_societe_id;
-- Référence entre lignes
select t.id from comptes_bancaires_dossier t join liens_cabinet r on r.id = t.lien_id where r.cabinet_id <> t.societe_id;
-- Référence entre lignes
select t.id from comptes_bancaires_dossier t join comptes_bancaires_societe r on r.id = t.compte_bancaire_id where r.societe_id <> t.client_societe_id;
```

#### `comptes_dossier`

```sql
-- Clé de sa portée
select 'comptes_dossier' where not exists (select 1 from pg_constraint c where c.conrelid = 'comptes_dossier'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from comptes_dossier t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
```

#### `tiers_dossier`

```sql
-- Clé de sa portée
select 'tiers_dossier' where not exists (select 1 from pg_constraint c where c.conrelid = 'tiers_dossier'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from tiers_dossier t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
```

#### `journaux_dossier`

```sql
-- Clé de sa portée
select 'journaux_dossier' where not exists (select 1 from pg_constraint c where c.conrelid = 'journaux_dossier'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from journaux_dossier t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
```

#### `periodes_comptables`

```sql
-- Clé de sa portée
select 'periodes_comptables' where not exists (select 1 from pg_constraint c where c.conrelid = 'periodes_comptables'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from periodes_comptables t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from periodes_comptables t join users r on r.id = t.cloturee_par where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from periodes_comptables t join exercices_dossier r on r.id = t.exercice_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from periodes_comptables t join journaux_dossier r on r.id = t.journal_id where r.societe_id <> t.societe_id;
```

#### `ecritures`

```sql
-- Clé de sa portée
select 'ecritures' where not exists (select 1 from pg_constraint c where c.conrelid = 'ecritures'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from ecritures t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from ecritures t join users r on r.id = t.validee_par where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from ecritures t join users r on r.id = t.saisie_par where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from ecritures t join exercices_dossier r on r.id = t.exercice_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from ecritures t join journaux_dossier r on r.id = t.journal_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from ecritures t join pieces_dossier r on r.id = t.piece_dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from ecritures t join ecritures r on r.id = t.contre_passe_ecriture_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from ecritures t join ecritures r on r.id = t.extourne_de_id where r.societe_id <> t.societe_id;
```

#### `lignes_ecriture`

```sql
-- Clé de sa portée
select 'lignes_ecriture' where not exists (select 1 from pg_constraint c where c.conrelid = 'lignes_ecriture'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from lignes_ecriture t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from lignes_ecriture t join ecritures r on r.id = t.ecriture_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from lignes_ecriture t join comptes_dossier r on r.id = t.compte_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from lignes_ecriture t join tiers_dossier r on r.id = t.tiers_id where r.societe_id <> t.societe_id;
```

#### `lettrages`

```sql
-- Clé de sa portée
select 'lettrages' where not exists (select 1 from pg_constraint c where c.conrelid = 'lettrages'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from lettrages t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from lettrages t join users r on r.id = t.lettre_par where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from lettrages t join users r on r.id = t.delettre_par where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from lettrages t join comptes_dossier r on r.id = t.compte_id where r.societe_id <> t.societe_id;
```

#### `lignes_lettrage`

```sql
-- Clé de sa portée
select 'lignes_lettrage' where not exists (select 1 from pg_constraint c where c.conrelid = 'lignes_lettrage'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from lignes_lettrage t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from lignes_lettrage t join lettrages r on r.id = t.lettrage_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from lignes_lettrage t join lignes_ecriture r on r.id = t.ligne_ecriture_id where r.societe_id <> t.societe_id;
```

#### `pieces_dossier`

```sql
-- Clé de sa portée
select 'pieces_dossier' where not exists (select 1 from pg_constraint c where c.conrelid = 'pieces_dossier'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from pieces_dossier t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from pieces_dossier t join users r on r.id = t.deposee_par where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from pieces_dossier t join liens_cabinet r on r.id = t.lien_id where r.societe_id <> t.client_societe_id;
-- Référence entre lignes
select t.id from pieces_dossier t join liens_cabinet r on r.id = t.lien_id where r.cabinet_id <> t.societe_id;
-- Référence entre lignes
select t.id from pieces_dossier t join pieces_deposees r on r.id = t.piece_deposee_id where r.societe_id <> t.client_societe_id;
-- Référence entre lignes
select t.id from pieces_dossier t join suivis_pieces_cabinet r on r.id = t.suivi_piece_id where r.cabinet_id <> t.societe_id;
-- Référence entre lignes
select t.id from pieces_dossier t join charges r on r.id = t.charge_id where r.societe_id <> t.client_societe_id;
```

#### `propositions_ecriture`

```sql
-- Clé de sa portée
select 'propositions_ecriture' where not exists (select 1 from pg_constraint c where c.conrelid = 'propositions_ecriture'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from propositions_ecriture t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from propositions_ecriture t join pieces_dossier r on r.id = t.piece_dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from propositions_ecriture t join journaux_dossier r on r.id = t.journal_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from propositions_ecriture t join tiers_dossier r on r.id = t.tiers_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from propositions_ecriture t join ecritures r on r.id = t.ecriture_id where r.societe_id <> t.societe_id;
```

#### `regles_affectation`

```sql
-- Clé de sa portée
select 'regles_affectation' where not exists (select 1 from pg_constraint c where c.conrelid = 'regles_affectation'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from regles_affectation t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from regles_affectation t join users r on r.id = t.cree_par where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from regles_affectation t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
```

#### `modeles_ecriture`

```sql
-- Clé de sa portée
select 'modeles_ecriture' where not exists (select 1 from pg_constraint c where c.conrelid = 'modeles_ecriture'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from modeles_ecriture t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from modeles_ecriture t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
```

#### `imports_ecritures`

```sql
-- Clé de sa portée
select 'imports_ecritures' where not exists (select 1 from pg_constraint c where c.conrelid = 'imports_ecritures'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from imports_ecritures t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from imports_ecritures t join users r on r.id = t.importe_par where r.societe_id <> t.societe_id;
```

#### `releves_bancaires`

```sql
-- Clé de sa portée
select 'releves_bancaires' where not exists (select 1 from pg_constraint c where c.conrelid = 'releves_bancaires'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from releves_bancaires t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from releves_bancaires t join users r on r.id = t.importe_par where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from releves_bancaires t join comptes_bancaires_dossier r on r.id = t.compte_bancaire_dossier_id where r.societe_id <> t.societe_id;
```

#### `operations_bancaires_dossier`

```sql
-- Clé de sa portée
select 'operations_bancaires_dossier' where not exists (select 1 from pg_constraint c where c.conrelid = 'operations_bancaires_dossier'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from operations_bancaires_dossier t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from operations_bancaires_dossier t join comptes_bancaires_dossier r on r.id = t.compte_bancaire_dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from operations_bancaires_dossier t join releves_bancaires r on r.id = t.releve_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from operations_bancaires_dossier t join liens_cabinet r on r.id = t.lien_id where r.societe_id <> t.client_societe_id;
-- Référence entre lignes
select t.id from operations_bancaires_dossier t join liens_cabinet r on r.id = t.lien_id where r.cabinet_id <> t.societe_id;
-- Référence entre lignes
select t.id from operations_bancaires_dossier t join operations_bancaires r on r.id = t.operation_bancaire_id where r.societe_id <> t.client_societe_id;
-- Référence entre lignes
select t.id from operations_bancaires_dossier t join ecritures r on r.id = t.ecriture_id where r.societe_id <> t.societe_id;
```

#### `rapprochements_bancaires`

```sql
-- Clé de sa portée
select 'rapprochements_bancaires' where not exists (select 1 from pg_constraint c where c.conrelid = 'rapprochements_bancaires'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from rapprochements_bancaires t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from rapprochements_bancaires t join users r on r.id = t.etabli_par where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from rapprochements_bancaires t join comptes_bancaires_dossier r on r.id = t.compte_bancaire_dossier_id where r.societe_id <> t.societe_id;
```

#### `declarations_fiscales`

```sql
-- Clé de sa portée
select 'declarations_fiscales' where not exists (select 1 from pg_constraint c where c.conrelid = 'declarations_fiscales'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from declarations_fiscales t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from declarations_fiscales t join users u on u.id = t.accord_par where u.societe_id <> t.societe_id and not exists (select 1 from liens_cabinet l where l.cabinet_id = t.societe_id and l.societe_id = u.societe_id);
-- Compte cité
select t.id from declarations_fiscales t join users r on r.id = t.preparee_par where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from declarations_fiscales t join exercices_dossier r on r.id = t.exercice_id where r.societe_id <> t.societe_id;
```

#### `valeurs_declaration`

```sql
-- Clé de sa portée
select 'valeurs_declaration' where not exists (select 1 from pg_constraint c where c.conrelid = 'valeurs_declaration'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from valeurs_declaration t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from valeurs_declaration t join declarations_fiscales r on r.id = t.declaration_id where r.societe_id <> t.societe_id;
```

#### `transmissions_edi`

```sql
-- Clé de sa portée
select 'transmissions_edi' where not exists (select 1 from pg_constraint c where c.conrelid = 'transmissions_edi'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from transmissions_edi t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from transmissions_edi t join users r on r.id = t.transmise_par where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from transmissions_edi t join declarations_fiscales r on r.id = t.declaration_id where r.societe_id <> t.societe_id;
```

#### `echeances_dossier`

```sql
-- Clé de sa portée
select 'echeances_dossier' where not exists (select 1 from pg_constraint c where c.conrelid = 'echeances_dossier'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from echeances_dossier t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from echeances_dossier t join declarations_fiscales r on r.id = t.declaration_id where r.societe_id <> t.societe_id;
```

#### `immobilisations`

```sql
-- Clé de sa portée
select 'immobilisations' where not exists (select 1 from pg_constraint c where c.conrelid = 'immobilisations'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from immobilisations t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from immobilisations t join comptes_dossier r on r.id = t.compte_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from immobilisations t join pieces_dossier r on r.id = t.piece_dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from immobilisations t join immobilisations r on r.id = t.composant_de_id where r.societe_id <> t.societe_id;
```

#### `annuites_amortissement`

```sql
-- Clé de sa portée
select 'annuites_amortissement' where not exists (select 1 from pg_constraint c where c.conrelid = 'annuites_amortissement'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from annuites_amortissement t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from annuites_amortissement t join immobilisations r on r.id = t.immobilisation_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from annuites_amortissement t join exercices_dossier r on r.id = t.exercice_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from annuites_amortissement t join ecritures r on r.id = t.ecriture_id where r.societe_id <> t.societe_id;
```

#### `travaux_inventaire`

```sql
-- Clé de sa portée
select 'travaux_inventaire' where not exists (select 1 from pg_constraint c where c.conrelid = 'travaux_inventaire'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from travaux_inventaire t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from travaux_inventaire t join exercices_dossier r on r.id = t.exercice_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from travaux_inventaire t join pieces_dossier r on r.id = t.piece_dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from travaux_inventaire t join ecritures r on r.id = t.ecriture_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from travaux_inventaire t join ecritures r on r.id = t.extourne_ecriture_id where r.societe_id <> t.societe_id;
```

#### `cycles_revision`

```sql
-- Clé de sa portée
select 'cycles_revision' where not exists (select 1 from pg_constraint c where c.conrelid = 'cycles_revision'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
```

#### `revisions_cycle`

```sql
-- Clé de sa portée
select 'revisions_cycle' where not exists (select 1 from pg_constraint c where c.conrelid = 'revisions_cycle'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from revisions_cycle t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from revisions_cycle t join exercices_dossier r on r.id = t.exercice_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from revisions_cycle t join cycles_revision r on r.id = t.cycle_id where r.societe_id <> t.societe_id;
```

#### `controles_revision`

```sql
-- Clé de sa portée
select 'controles_revision' where not exists (select 1 from pg_constraint c where c.conrelid = 'controles_revision'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from controles_revision t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from controles_revision t join revisions_cycle r on r.id = t.revision_cycle_id where r.societe_id <> t.societe_id;
```

#### `visas_revision`

```sql
-- Clé de sa portée
select 'visas_revision' where not exists (select 1 from pg_constraint c where c.conrelid = 'visas_revision'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from visas_revision t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from visas_revision t join users r on r.id = t.vise_par where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from visas_revision t join revisions_cycle r on r.id = t.revision_cycle_id where r.societe_id <> t.societe_id;
```

#### `feuilles_travail`

```sql
-- Clé de sa portée
select 'feuilles_travail' where not exists (select 1 from pg_constraint c where c.conrelid = 'feuilles_travail'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from feuilles_travail t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from feuilles_travail t join users r on r.id = t.redigee_par where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from feuilles_travail t join revisions_cycle r on r.id = t.revision_cycle_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from feuilles_travail t join pieces_dossier r on r.id = t.piece_dossier_id where r.societe_id <> t.societe_id;
```

#### `points_en_suspens`

```sql
-- Clé de sa portée
select 'points_en_suspens' where not exists (select 1 from pg_constraint c where c.conrelid = 'points_en_suspens'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from points_en_suspens t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from points_en_suspens t join exercices_dossier r on r.id = t.exercice_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from points_en_suspens t join revisions_cycle r on r.id = t.revision_cycle_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from points_en_suspens t join exercices_dossier r on r.id = t.reporte_vers_exercice_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from points_en_suspens t join questions_dossier r on r.id = t.question_id where r.societe_id <> t.societe_id;
```

#### `clotures_exercice_dossier`

```sql
-- Clé de sa portée
select 'clotures_exercice_dossier' where not exists (select 1 from pg_constraint c where c.conrelid = 'clotures_exercice_dossier'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from clotures_exercice_dossier t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from clotures_exercice_dossier t join users r on r.id = t.close_par where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from clotures_exercice_dossier t join exercices_dossier r on r.id = t.exercice_id where r.societe_id <> t.societe_id;
```

#### `fec_generes`

```sql
-- Clé de sa portée
select 'fec_generes' where not exists (select 1 from pg_constraint c where c.conrelid = 'fec_generes'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from fec_generes t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from fec_generes t join users r on r.id = t.genere_par where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from fec_generes t join exercices_dossier r on r.id = t.exercice_id where r.societe_id <> t.societe_id;
```

#### `correspondances_liasse_cabinet`

```sql
-- Clé de sa portée
select 'correspondances_liasse_cabinet' where not exists (select 1 from pg_constraint c where c.conrelid = 'correspondances_liasse_cabinet'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from correspondances_liasse_cabinet t join users r on r.id = t.adaptee_par where r.societe_id <> t.societe_id;
```

#### `plaquettes`

```sql
-- Clé de sa portée
select 'plaquettes' where not exists (select 1 from pg_constraint c where c.conrelid = 'plaquettes'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from plaquettes t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from plaquettes t join users r on r.id = t.publiee_par where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from plaquettes t join exercices_dossier r on r.id = t.exercice_id where r.societe_id <> t.societe_id;
```

#### `attestations`

```sql
-- Clé de sa portée
select 'attestations' where not exists (select 1 from pg_constraint c where c.conrelid = 'attestations'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from attestations t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from attestations t join users r on r.id = t.signee_par where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from attestations t join missions_dossier r on r.id = t.mission_id where r.societe_id <> t.societe_id;
```

#### `temps_passes`

```sql
-- Clé de sa portée
select 'temps_passes' where not exists (select 1 from pg_constraint c where c.conrelid = 'temps_passes'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from temps_passes t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from temps_passes t join missions_dossier r on r.id = t.mission_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from temps_passes t join users r on r.id = t.user_id where r.societe_id <> t.societe_id;
```

#### `honoraires_dossier`

```sql
-- Clé de sa portée
select 'honoraires_dossier' where not exists (select 1 from pg_constraint c where c.conrelid = 'honoraires_dossier'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from honoraires_dossier t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from honoraires_dossier t join missions_dossier r on r.id = t.mission_id where r.societe_id <> t.societe_id;
```

#### `taches_dossier`

```sql
-- Clé de sa portée
select 'taches_dossier' where not exists (select 1 from pg_constraint c where c.conrelid = 'taches_dossier'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from taches_dossier t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from taches_dossier t join users r on r.id = t.assignee_a where r.societe_id <> t.societe_id;
```

#### `signatures_electroniques`

```sql
-- Clé de sa portée
select 'signatures_electroniques' where not exists (select 1 from pg_constraint c where c.conrelid = 'signatures_electroniques'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from signatures_electroniques t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from signatures_electroniques t join users u on u.id = t.signataire_id where u.societe_id <> t.societe_id and not exists (select 1 from liens_cabinet l where l.cabinet_id = t.societe_id and l.societe_id = u.societe_id);
```

#### `pieces_deposees`

```sql
-- Clé de sa portée
select 'pieces_deposees' where not exists (select 1 from pg_constraint c where c.conrelid = 'pieces_deposees'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from pieces_deposees t join liens_cabinet r on r.id = t.lien_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from pieces_deposees t join users r on r.id = t.deposee_par where r.societe_id <> t.societe_id;
```

#### `documents_remis`

```sql
-- Clé de sa portée
select 'documents_remis' where not exists (select 1 from pg_constraint c where c.conrelid = 'documents_remis'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from documents_remis t join liens_cabinet r on r.id = t.lien_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from documents_remis t join liens_cabinet r on r.id = t.lien_id where r.cabinet_id <> t.cabinet_id;
-- Compte cité
select t.id from documents_remis t join users r on r.id = t.remis_par where r.societe_id <> t.cabinet_id;
-- Compte cité
select t.id from documents_remis t join users r on r.id = t.lu_par where r.societe_id <> t.societe_id;
-- Société visée
select t.id from documents_remis t join societes r on r.id = t.cabinet_id where r.type_activite <> 'cabinet';
```

#### `questions_dossier`

```sql
-- Clé de sa portée
select 'questions_dossier' where not exists (select 1 from pg_constraint c where c.conrelid = 'questions_dossier'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from questions_dossier t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from questions_dossier t join users r on r.id = t.posee_par where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from questions_dossier t join users u on u.id = t.repondue_par where u.societe_id <> t.societe_id and not exists (select 1 from liens_cabinet l where l.cabinet_id = t.societe_id and l.societe_id = u.societe_id);
-- Référence entre lignes
select t.id from questions_dossier t join liens_cabinet r on r.id = t.lien_id where r.societe_id <> t.client_societe_id;
-- Référence entre lignes
select t.id from questions_dossier t join liens_cabinet r on r.id = t.lien_id where r.cabinet_id <> t.societe_id;
-- Référence entre lignes
select t.id from questions_dossier t join pieces_deposees r on r.id = t.piece_deposee_id where r.societe_id <> t.client_societe_id;
```

#### `demandes_documents`

```sql
-- Clé de sa portée
select 'demandes_documents' where not exists (select 1 from pg_constraint c where c.conrelid = 'demandes_documents'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from demandes_documents t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from demandes_documents t join users r on r.id = t.demandee_par where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from demandes_documents t join liens_cabinet r on r.id = t.lien_id where r.societe_id <> t.client_societe_id;
-- Référence entre lignes
select t.id from demandes_documents t join liens_cabinet r on r.id = t.lien_id where r.cabinet_id <> t.societe_id;
-- Référence entre lignes
select t.id from demandes_documents t join pieces_deposees r on r.id = t.piece_deposee_id where r.societe_id <> t.client_societe_id;
```

#### `fils_messages`

```sql
-- Clé de sa portée
select 'fils_messages' where not exists (select 1 from pg_constraint c where c.conrelid = 'fils_messages'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from fils_messages t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from fils_messages t join users u on u.id = t.ouvert_par where u.societe_id <> t.societe_id and not exists (select 1 from liens_cabinet l where l.cabinet_id = t.societe_id and l.societe_id = u.societe_id);
```

#### `messages`

```sql
-- Clé de sa portée
select 'messages' where not exists (select 1 from pg_constraint c where c.conrelid = 'messages'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from messages t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from messages t join users u on u.id = t.auteur_id where u.societe_id <> t.societe_id and not exists (select 1 from liens_cabinet l where l.cabinet_id = t.societe_id and l.societe_id = u.societe_id);
-- Référence entre lignes
select t.id from messages t join fils_messages r on r.id = t.fil_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from messages t join liens_cabinet r on r.id = t.lien_id where r.societe_id <> t.client_societe_id;
-- Référence entre lignes
select t.id from messages t join liens_cabinet r on r.id = t.lien_id where r.cabinet_id <> t.societe_id;
-- Référence entre lignes
select t.id from messages t join pieces_deposees r on r.id = t.piece_deposee_id where r.societe_id <> t.client_societe_id;
```

#### `salaries`

```sql
-- Clé de sa portée
select 'salaries' where not exists (select 1 from pg_constraint c where c.conrelid = 'salaries'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from salaries t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
```

#### `contrats_travail`

```sql
-- Clé de sa portée
select 'contrats_travail' where not exists (select 1 from pg_constraint c where c.conrelid = 'contrats_travail'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from contrats_travail t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from contrats_travail t join salaries r on r.id = t.salarie_id where r.societe_id <> t.societe_id;
```

#### `variables_paie`

```sql
-- Clé de sa portée
select 'variables_paie' where not exists (select 1 from pg_constraint c where c.conrelid = 'variables_paie'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from variables_paie t join liens_cabinet r on r.id = t.lien_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from variables_paie t join liens_cabinet r on r.id = t.lien_id where r.cabinet_id <> t.cabinet_id;
-- Référence entre lignes
select t.id from variables_paie t join salaries r on r.id = t.salarie_id where r.societe_id <> t.cabinet_id;
-- Référence entre lignes
select t.id from variables_paie t join pieces_deposees r on r.id = t.piece_deposee_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from variables_paie t join users r on r.id = t.saisie_par where r.societe_id <> t.societe_id;
-- Société visée
select t.id from variables_paie t join societes r on r.id = t.cabinet_id where r.type_activite <> 'cabinet';
```

#### `bulletins_paie`

```sql
-- Clé de sa portée
select 'bulletins_paie' where not exists (select 1 from pg_constraint c where c.conrelid = 'bulletins_paie'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from bulletins_paie t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from bulletins_paie t join salaries r on r.id = t.salarie_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from bulletins_paie t join ecritures r on r.id = t.ecriture_id where r.societe_id <> t.societe_id;
```

#### `lignes_bulletin`

```sql
-- Clé de sa portée
select 'lignes_bulletin' where not exists (select 1 from pg_constraint c where c.conrelid = 'lignes_bulletin'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from lignes_bulletin t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from lignes_bulletin t join bulletins_paie r on r.id = t.bulletin_id where r.societe_id <> t.societe_id;
```

#### `declarations_sociales`

```sql
-- Clé de sa portée
select 'declarations_sociales' where not exists (select 1 from pg_constraint c where c.conrelid = 'declarations_sociales'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from declarations_sociales t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from declarations_sociales t join users r on r.id = t.deposee_par where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from declarations_sociales t join salaries r on r.id = t.salarie_id where r.societe_id <> t.societe_id;
```

#### `associes`

```sql
-- Clé de sa portée
select 'associes' where not exists (select 1 from pg_constraint c where c.conrelid = 'associes'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from associes t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
```

#### `operations_juridiques`

```sql
-- Clé de sa portée
select 'operations_juridiques' where not exists (select 1 from pg_constraint c where c.conrelid = 'operations_juridiques'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from operations_juridiques t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from operations_juridiques t join users r on r.id = t.preparee_par where r.societe_id <> t.societe_id;
```

#### `registres_juridiques`

```sql
-- Clé de sa portée
select 'registres_juridiques' where not exists (select 1 from pg_constraint c where c.conrelid = 'registres_juridiques'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from registres_juridiques t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from registres_juridiques t join operations_juridiques r on r.id = t.operation_id where r.societe_id <> t.societe_id;
```

#### `mouvements_titres`

```sql
-- Clé de sa portée
select 'mouvements_titres' where not exists (select 1 from pg_constraint c where c.conrelid = 'mouvements_titres'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from mouvements_titres t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from mouvements_titres t join operations_juridiques r on r.id = t.operation_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from mouvements_titres t join associes r on r.id = t.cedant_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from mouvements_titres t join associes r on r.id = t.cessionnaire_id where r.societe_id <> t.societe_id;
```

#### `formalites`

```sql
-- Clé de sa portée
select 'formalites' where not exists (select 1 from pg_constraint c where c.conrelid = 'formalites'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from formalites t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from formalites t join operations_juridiques r on r.id = t.operation_id where r.societe_id <> t.societe_id;
```

#### `travaux_conseil`

```sql
-- Clé de sa portée
select 'travaux_conseil' where not exists (select 1 from pg_constraint c where c.conrelid = 'travaux_conseil'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from travaux_conseil t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from travaux_conseil t join users r on r.id = t.redige_par where r.societe_id <> t.societe_id;
```

#### `foyers_fiscaux`

```sql
-- Clé de sa portée
select 'foyers_fiscaux' where not exists (select 1 from pg_constraint c where c.conrelid = 'foyers_fiscaux'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from foyers_fiscaux t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from foyers_fiscaux t join liens_cabinet r on r.id = t.lien_id where r.societe_id <> t.client_societe_id;
-- Référence entre lignes
select t.id from foyers_fiscaux t join liens_cabinet r on r.id = t.lien_id where r.cabinet_id <> t.societe_id;
-- Compte cité
select t.id from foyers_fiscaux t join users r on r.id = t.dirigeant_id where r.societe_id <> t.client_societe_id;
```

#### `membres_foyer`

```sql
-- Clé de sa portée
select 'membres_foyer' where not exists (select 1 from pg_constraint c where c.conrelid = 'membres_foyer'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from membres_foyer t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from membres_foyer t join foyers_fiscaux r on r.id = t.foyer_id where r.societe_id <> t.societe_id;
```

#### `revenus_foyer`

```sql
-- Clé de sa portée
select 'revenus_foyer' where not exists (select 1 from pg_constraint c where c.conrelid = 'revenus_foyer'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from revenus_foyer t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from revenus_foyer t join foyers_fiscaux r on r.id = t.foyer_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from revenus_foyer t join dossiers_cabinet r on r.id = t.dossier_source_id where r.societe_id <> t.societe_id;
```

#### `chronologies_controle`

```sql
-- Clé de sa portée
select 'chronologies_controle' where not exists (select 1 from pg_constraint c where c.conrelid = 'chronologies_controle'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from chronologies_controle t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from chronologies_controle t join missions_dossier r on r.id = t.mission_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from chronologies_controle t join pieces_dossier r on r.id = t.piece_dossier_id where r.societe_id <> t.societe_id;
```

#### `biens_immobiliers`

```sql
-- Clé de sa portée
select 'biens_immobiliers' where not exists (select 1 from pg_constraint c where c.conrelid = 'biens_immobiliers'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from biens_immobiliers t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
```

#### `quotes_parts`

```sql
-- Clé de sa portée
select 'quotes_parts' where not exists (select 1 from pg_constraint c where c.conrelid = 'quotes_parts'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from quotes_parts t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from quotes_parts t join biens_immobiliers r on r.id = t.bien_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from quotes_parts t join associes r on r.id = t.associe_id where r.societe_id <> t.societe_id;
```

#### `fonds_dedies`

```sql
-- Clé de sa portée
select 'fonds_dedies' where not exists (select 1 from pg_constraint c where c.conrelid = 'fonds_dedies'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from fonds_dedies t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from fonds_dedies t join exercices_dossier r on r.id = t.exercice_id where r.societe_id <> t.societe_id;
```

#### `perimetres_consolidation`

```sql
-- Clé de sa portée
select 'perimetres_consolidation' where not exists (select 1 from pg_constraint c where c.conrelid = 'perimetres_consolidation'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from perimetres_consolidation t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from perimetres_consolidation t join dossiers_cabinet r on r.id = t.dossier_filiale_id where r.societe_id <> t.societe_id;
```

### Tables dérivées et racine

```sql
-- autorisations_affectations : son affectation porte la société
select a.affectation_id from autorisations_affectations a left join affectations f on f.id = a.affectation_id where f.id is null;
-- evenements_transmission_pdp : sa transmission porte l'établissement
select v.id from evenements_transmission_pdp v left join transmissions_pdp t on t.id = v.transmission_pdp_id where t.id is null;
-- notifications : son compte porte la société
select n.id from notifications n left join users u on u.id = n.notifiable_id where n.notifiable_type = 'utilisateur' and u.id is null;
```

### Références polymorphes

Une colonne polymorphe enregistre le nom de `NomsPolymorphes` (l'ancien « magasin » y devient « etablissement », l'utilisateur reste « utilisateur ») ; la liste fermée ci-dessous est la seule source de PILIQI (`NomsPolymorphes`), de la maquette (`generer_schema.py` l'écrit dans `schema.js`, `nomsPolymorphes`) et de ce contrôle. La démonstration de l'ancien site disparaît avec sa table, et « affectation » s'y ajoute (le résultat du geste qui coche les autorisations d'une affectation).

| Nom polymorphe | Table |
| --- | --- |
| affectation | affectations |
| avoir | avoirs |
| avoir_fournisseur | avoirs_fournisseur |
| cabinet | cabinets |
| charge | charges |
| cloture_caisse | clotures_caisse |
| cloture_caisse_personnelle | clotures_caisse_personnelles |
| compte_expert_comptable | comptes_expert_comptable |
| credit_de_tva | credits_de_tva |
| devis | devis |
| envoi_document | envois_documents |
| etablissement | etablissements |
| facture | factures |
| facture_achat | factures_achat |
| fournisseur | fournisseurs |
| inventaire_ouverture | inventaires_ouverture |
| invitation_cabinet | invitations_cabinet |
| lien_cabinet | liens_cabinet |
| ligne_avoir | lignes_avoir |
| paiement | paiements |
| produit | produits |
| recu_paiement | recus_paiement |
| societe | societes |
| type_de_charge | types_de_charge_de_la_societe |
| utilisateur | users |

Pour chaque nom trouvé dans la colonne, la table de son modèle se lit dans cette liste, et la ligne visée doit être de la même société et, quand la table a un établissement, du même établissement. Un nom sans modèle se signale. Le gabarit vaut pour actions\_traitees.resultat, actions\_traitees\_de\_la\_societe.resultat, enregistrements\_fiscaux.document, envois\_documents.document, mouvements\_stock.source, transmissions\_pdp.transmissible et journal\_audit.cible (cette dernière peut viser une ligne d'un cabinet lié).

```sql
-- gabarit, table d'un établissement : {table}, {type}, {id}, et {table_du_nom} pour chaque {nom} trouvé
select t.id from {table} t join {table_du_nom} r on r.id = t.{id} where t.{type} = '{nom}' and r.etablissement_id is distinct from t.etablissement_id;
-- gabarit, table d'une société ; {societe_de_r} vaut r.societe_id, ou (select e.societe_id from etablissements e where e.id = r.etablissement_id) ; seul journal_audit permet un cabinet lié
select t.id from {table} t join {table_du_nom} r on r.id = t.{id} where t.{type} = '{nom}' and {societe_de_r} is distinct from t.societe_id and not exists (select 1 from liens_cabinet l where (l.cabinet_id = {societe_de_r} and l.societe_id = t.societe_id) or (l.societe_id = {societe_de_r} and l.cabinet_id = t.societe_id));
-- nom polymorphe sans modèle (liste fermée de NomsPolymorphes)
select t.id from {table} t where t.{type} is not null and t.{type} not in ({noms de NomsPolymorphes});
-- produits.dernier_mouvement_stock_id
select t.id from produits t left join mouvements_stock m on m.id = t.dernier_mouvement_stock_id where t.dernier_mouvement_stock_id is not null and m.etablissement_id is distinct from t.etablissement_id;
-- notifications : société de son compte, ou client de son cabinet, et établissement de cette société, cités par leur uuid, jamais par leur id
select n.id from notifications n left join users u on u.id = n.notifiable_id and n.notifiable_type = 'utilisateur' left join societes s on s.uuid::text = n.data::jsonb ->> 'societe' left join etablissements m on m.uuid::text = n.data::jsonb ->> 'etablissement' where u.id is null or n.data::jsonb ?| array['societe_id', 'etablissement_id'] or ((n.data::jsonb ->> 'societe') is not null and (s.id is null or (s.id <> u.societe_id and not exists (select 1 from liens_cabinet l where l.cabinet_id = u.societe_id and l.societe_id = s.id)))) or ((n.data::jsonb ->> 'etablissement') is not null and (m.id is null or m.societe_id <> coalesce(s.id, u.societe_id)));
-- telechargements_documents.etablissements
select t.id from telechargements_documents t cross join lateral jsonb_array_elements_text(t.etablissements::jsonb) as e(valeur) left join etablissements m on m.id = e.valeur::bigint where m.societe_id is distinct from t.societe_id;
-- questions_dossier.cible : une ligne du même dossier du cabinet
select t.id from questions_dossier t where not exists (select 1 from pieces_dossier r where t.cible_type = 'piece' and r.id = t.cible_id and r.societe_id = t.societe_id and r.dossier_id = t.dossier_id union all select 1 from operations_bancaires_dossier r where t.cible_type = 'operation_bancaire' and r.id = t.cible_id and r.societe_id = t.societe_id and r.dossier_id = t.dossier_id union all select 1 from ecritures r where t.cible_type = 'ecriture' and r.id = t.cible_id and r.societe_id = t.societe_id and r.dossier_id = t.dossier_id union all select 1 from revisions_cycle r where t.cible_type = 'revision' and r.id = t.cible_id and r.societe_id = t.societe_id and r.dossier_id = t.dossier_id);
-- demandes_documents.cible : une ligne du même dossier du cabinet
select t.id from demandes_documents t where not exists (select 1 from operations_bancaires_dossier r where t.cible_type = 'operation_bancaire' and r.id = t.cible_id and r.societe_id = t.societe_id and r.dossier_id = t.dossier_id union all select 1 from pieces_dossier r where t.cible_type = 'piece_manquante' and r.id = t.cible_id and r.societe_id = t.societe_id and r.dossier_id = t.dossier_id union all select 1 from points_en_suspens r where t.cible_type = 'question_revision' and r.id = t.cible_id and r.societe_id = t.societe_id and r.dossier_id = t.dossier_id union all select 1 from ecritures r where t.cible_type = 'ecriture' and r.id = t.cible_id and r.societe_id = t.societe_id and r.dossier_id = t.dossier_id);
-- signatures_electroniques.document : une ligne du même dossier du cabinet (la lettre d'affirmation est un document de la clôture de l'exercice)
select t.id from signatures_electroniques t where not exists (select 1 from lettres_mission r where t.document_type = 'lettre_mission' and r.id = t.document_id and r.societe_id = t.societe_id and r.dossier_id = t.dossier_id union all select 1 from operations_juridiques r where t.document_type in ('proces_verbal', 'acte') and r.id = t.document_id and r.societe_id = t.societe_id and r.dossier_id = t.dossier_id union all select 1 from clotures_exercice_dossier r where t.document_type = 'lettre_affirmation' and r.id = t.document_id and r.societe_id = t.societe_id and r.dossier_id = t.dossier_id union all select 1 from attestations r where t.document_type = 'attestation' and r.id = t.document_id and r.societe_id = t.societe_id and r.dossier_id = t.dossier_id);
```

### Ventes et encaissements

Chaque vente émise et chaque encaissement qui n'est pas une contre-passation est au nom d'un compte autorisé à vendre dans son établissement : un membre de cet établissement (son affectation, ou l'établissement de son identifiant, que garde un compte retiré) ou un administrateur qui l'a dans sa portée ; jamais le propriétaire, un compte d'un cabinet ni un expert-comptable déclaré. À revoir après l'étude des types d'activité (le propriétaire qui vend).

```sql
-- factures émises (ticket ou facture)
select t.id from factures t join etablissements m on m.id = t.etablissement_id left join users u on u.id = t.cree_par where t.numero is not null and (u.id is null or not (u.societe_id = m.societe_id and ((u.role_societe = 'membre' and (exists (select 1 from affectations a where a.user_id = u.id and a.role is not null and a.etablissement_id = m.id) or exists (select 1 from identifiants i where i.user_id = u.id and i.etablissement_id = m.id))) or (u.role_societe = 'administrateur' and exists (select 1 from affectations a where a.user_id = u.id and a.role is null and (a.etablissement_id is null or a.etablissement_id = m.id))))));
-- paiements (hors contre-passation)
select t.id from paiements t join etablissements m on m.id = t.etablissement_id left join users u on u.id = t.cree_par where t.contre_passe_paiement_id is null and (u.id is null or not (u.societe_id = m.societe_id and ((u.role_societe = 'membre' and (exists (select 1 from affectations a where a.user_id = u.id and a.role is not null and a.etablissement_id = m.id) or exists (select 1 from identifiants i where i.user_id = u.id and i.etablissement_id = m.id))) or (u.role_societe = 'administrateur' and exists (select 1 from affectations a where a.user_id = u.id and a.role is null and (a.etablissement_id is null or a.etablissement_id = m.id))))));
```

### Chaînes

```sql
-- enregistrements_fiscaux : chaque maillon suit le précédent de sa chaîne, dans son établissement
select e.id from enregistrements_fiscaux e where e.sequence > (select min(f.sequence) from enregistrements_fiscaux f where f.etablissement_id = e.etablissement_id and f.chaine = e.chaine) and not exists (select 1 from enregistrements_fiscaux p where p.etablissement_id = e.etablissement_id and p.chaine = e.chaine and p.sequence = e.sequence - 1 and p.signature = e.signature_precedente);
-- tetes_registre_fiscal : la tête de chaque chaîne est son dernier maillon, dans son établissement
select t.id from tetes_registre_fiscal t cross join lateral jsonb_each(coalesce(t.chaines::jsonb, '{}'::jsonb)) as c(key, value) where (c.value ->> 'sequence')::bigint > 0 and not exists (select 1 from enregistrements_fiscaux e where e.etablissement_id = t.etablissement_id and e.chaine = c.key and e.sequence = (c.value ->> 'sequence')::bigint and e.signature = c.value ->> 'signature');
-- tetes_journal_audit : la tête de chaque chaîne est sa dernière entrée, dans sa société et son établissement
select t.id from tetes_journal_audit t where not (t.reprise_sequence is not distinct from t.sequence and t.reprise_empreinte is not distinct from t.empreinte) and not exists (select 1 from journal_audit j where j.societe_id = t.societe_id and j.etablissement_id is not distinct from t.etablissement_id and j.categorie = t.categorie and j.sequence = t.sequence and j.empreinte = t.empreinte);
-- ecritures : numéros sans trou par dossier, journal et exercice (EF-M02-08)
select t.id from ecritures t where t.statut = 'validee' and t.numero > 1 and not exists (select 1 from ecritures p where p.societe_id = t.societe_id and p.dossier_id = t.dossier_id and p.journal_id = t.journal_id and p.exercice_id = t.exercice_id and p.numero = t.numero - 1);
```

### Lien et pont

```sql
-- suivis_pieces_cabinet : l'établissement de la pièce est ouvert au lien
select t.id from suivis_pieces_cabinet t join liens_cabinet l on l.id = t.lien_id where not (l.tous_les_etablissements or exists (select 1 from etablissements_cabinet o where o.lien_id = t.lien_id and o.etablissement_id = t.etablissement_id));
-- dossiers_cabinet : le lien du dossier est un lien de ce cabinet
select t.id from dossiers_cabinet t join liens_cabinet l on l.id = t.lien_id where l.cabinet_id <> t.societe_id;
```

### Clés composées

Toute référence d'une table d'un établissement vers une autre table d'un établissement, et toute référence vers une fiche de la société, est une clé composée validée ; le contrôle liste chaque clé attendue (« Clés étrangères » de chaque table ci-dessus) et refuse son absence :

```sql
select conrelid::regclass, conname from pg_constraint where contype = 'f' and not convalidated;
select c.conrelid::regclass, c.conname from pg_constraint c join pg_attribute a on a.attrelid = c.conrelid and a.attnum = c.conkey[1] where c.contype = 'f' and array_length(c.conkey, 1) = 1 and a.attname <> 'etablissement_id' and a.attname <> 'societe_id' and c.confrelid in (select attrelid from pg_attribute where attname = 'etablissement_id') and c.conrelid in (select attrelid from pg_attribute where attname = 'etablissement_id');
```

Toute clé d'une table d'une société ou d'un établissement vers une table d'une société (users comprise) porte la société de la ligne (« Notation », en tête de ce fichier) : le contrôle refuse toute clé simple vers une table qui a societe_id, hors la clé etablissement_id d'une table d'un établissement sans societe_id et les quatorze clés simples déclarées, chacune gardée par son déclencheur :

```sql
select c.conrelid::regclass, c.conname from pg_constraint c join pg_attribute a on a.attrelid = c.conrelid and a.attnum = c.conkey[1] where c.contype = 'f' and array_length(c.conkey, 1) = 1 and a.attname not in ('societe_id', 'cabinet_id', 'client_societe_id') and c.confrelid in (select attrelid from pg_attribute where attname = 'societe_id' and not attisdropped) and c.conrelid in (select attrelid from pg_attribute where attname in ('societe_id', 'etablissement_id') and not attisdropped) and not (a.attname = 'etablissement_id' and c.conrelid not in (select attrelid from pg_attribute where attname = 'societe_id' and not attisdropped)) and c.conname not in ('charges_renvoyee_par_foreign', 'charges_validee_par_compte_foreign', 'declarations_fiscales_accord_par_foreign', 'fils_messages_ouvert_par_foreign', 'journal_audit_auteur_id_foreign', 'lettres_mission_signee_client_par_foreign', 'liens_cabinet_demande_par_foreign', 'liens_cabinet_repondu_par_foreign', 'liens_cabinet_termine_par_foreign', 'messages_auteur_id_foreign', 'questions_dossier_repondue_par_foreign', 'remboursements_credit_tva_saisi_par_foreign', 'signatures_electroniques_signataire_id_foreign', 'telechargements_documents_demande_par_foreign');
```

### Déclencheurs

Chaque garde de la colonne « Déclencheurs » est présente, activée, dans la liste `DECLENCHEURS` de sa table, et sa fonction fixe `search_path=pg_catalog, public, pg_temp` :

```sql
select t.tgrelid::regclass, t.tgname from pg_trigger t where not t.tgisinternal and t.tgenabled = 'D';
select p.proname from pg_proc p join pg_trigger t on t.tgfoid = p.oid where not t.tgisinternal and not coalesce(p.proconfig, '{}') @> array['search_path=pg_catalog, public, pg_temp'];
```


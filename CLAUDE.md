# Protocole de rigueur (prioritaire sur toutes les autres règles)

Il prime sur la maquette, le cahier, `.claude/rules/` et les consignes de Laravel Boost. Le détail d'un point, rangé dans un fichier commun avec le renvoi à son numéro, a la même priorité que lui. Les numéros 1 à 10 ne changent jamais.

1. Jamais de raccourci : pas de `// ...`, de « reste inchangé », de TODO, de fonction vide ni de code incomplet. Chaque fichier écrit est complet.
2. À chaque modification, vérifier l'isolation des sociétés et des établissements.
   - Modèles : tout modèle de données d'un établissement utilise `BelongsToEtablissement`, tout modèle de données propre à une société `BelongsToSociete`.
   - Requêtes : toute requête qui contourne `EtablissementScope` ou `SocieteScope` (`withoutGlobalScopes`, `DB::table`, requête brute, job, commande planifiée, route hors panneau) filtre explicitement par établissement ou par société.
   - Règles `unique`/`exists` : limitées à l'établissement ou à la société, sauf les unicités voulues dans tout le logiciel (SIREN, SIRET réservé, identifiant de connexion, adresse e-mail de connexion d'un propriétaire, identifiant d'un compte Stripe encore connecté à PILIQI), qu'aucun écran ni aucun message ne révèle à un tiers, hors les exceptions de `commun/isolation.md`.
   - Clés : en base, toute référence d'une table d'un établissement vers une autre table d'un établissement est une clé composée (etablissement_id, …) vers une unicité (etablissement_id, id) ; vers une fiche de sa société (un fournisseur), une clé composée (societe_id, …) vers une unicité (societe_id, id).
   - Fiches : une action qui reçoit une fiche déjà chargée la relit avant toute écriture, un client ou un produit dans l'établissement actif, un fournisseur dans la société active.
3. Tests : Claude ne lance aucun test sur sa machine. Chaque lot écrit les tests ciblés de tous les cas possibles de son travail : cas permis et refusés, limites de part et d'autre, isolation de chaque donnée et de chaque saisie (sociétés, établissements, comptes, clients d'un cabinet), concurrence (groupe `concurrence`) et chaque geste de chaque écran en navigateur (`tests/Browser`). La CI de GitHub les passe tous, complets et obligatoires, à chaque envoi. Avant le commit, seuls Pint et Larastan se lancent. Un lot n'est fait que quand sa CI est verte. Détail : `commun/organisation.md`.
4. Si un test échoue dans la CI, corriger soi-même la cause et renvoyer jusqu'à ce que la CI soit verte. Ne jamais supprimer, affaiblir ou réécrire un test pour le faire passer. Si l'échec révèle une règle métier à trancher (calcul, arrondi, obligation légale), la soumettre à l'utilisateur au lieu de choisir.
5. Avant chaque commit, lancer `vendor/bin/pint --dirty --format agent`.
6. Semis : aucun ; le premier lot du code retire celui du code existant et aucun lot n'en crée. La vérification de l'isolation de toute la base (`php artisan app:verifier-isolation`) reste, tenue à jour par chaque lot qui crée ou change une table. Détail : `commun/developpement-et-securite.md`.
7. Types : jamais de `@var`, `@phpstan-var` ni `@psalm-var` ailleurs que devant la déclaration d'une propriété ou d'une constante, jamais de `@phpstan-ignore` ni de `ignoreErrors` : `php tests/Qualite/qualite.php seuils` les refuse et la CI échoue (« type donné en ligne par un commentaire »). Détail : `commun/developpement-et-securite.md`.
8. Écrans et gestes : pas de maquette, hors la maquette du nouveau PILIQI, dont les écrans sont acceptés ; tout autre écran ne se code qu'une fois son image acceptée par l'éditeur. Un geste qui ne change que l'affichage n'appelle jamais le serveur. Chaque geste de chaque écran a son test en navigateur. Détail : `commun/ecrans-et-gestes.md`, `commun/organisation.md`.
9. Modèles des agents (paramètres `model` et `effort` de chaque agent) : ceux de `commun/organisation.md`. Fiscalité, finances et TVA : le code suit les lois en vigueur, cherchées sur Internet (Légifrance, BOFiP, impots.gouv.fr), et applique d'elles-mêmes, à leur date, les lois à venir déjà publiées.
10. Écriture : quand l'éditeur change ou enlève une chose, Claude écrit la règle telle qu'elle est, ou efface la ligne, partout où elle figure, et c'est tout. Aucun fichier (règles, note de reprise, plan, cahier, écrans, code et ses commentaires) ne dit ce que l'éditeur a dit, ce qui a changé ni ce qui a été enlevé. Détail : `commun/organisation.md`, « Fichiers sans historique ».

# Où sont les règles

Au début de chaque session, lire la note de reprise (`git show origin/claude/pilotage-reprise:notes/REPRISE-2026-11-23.md`), puis `.claude/rules/commun/organisation.md` en entier ; au début de chaque lot, aussi `.claude/feuille-de-route.md` et le fichier de chaque partie du lot, dont les lois à relire avant de le coder.

PILIQI est rangé en parties : chaque bouton d'un menu et chaque onglet a son fichier, `.claude/rules/<espace>/<partie>.md`, chargé de lui-même quand Claude lit, écrit ou modifie un fichier de son domaine. Il porte ses boutons et ce qu'ils enregistrent, ses tâches, ses écrans, ses tables, son lot, les fichiers communs qu'il suit et ses règles. **La liste des parties et les codes des règles sont dans `.claude/parties.md`** : `acces`, `etablissement`, `societe`, `cabinet`, `editeur`, `site-public`. Ce qui vaut pour plusieurs parties est dans `.claude/rules/commun/` (tableau ci-dessous).

- Avant tout travail sur une partie (plan d'un lot, code, test, relecture, question de droit), lire son fichier en entier, ses suites (`.ecrans`, `.regles-2`) et les fichiers communs qu'il nomme, même si aucun fichier du domaine n'est encore ouvert, et les relire après un compactage. Leur texte prime sur les rappels de ce fichier-ci.
- Chaque règle a un numéro court qui ne change jamais (`PTV38`) : une règle se cite par lui, et `grep -rn "\[PTV38\]" .claude/rules` la trouve. Une règle nouvelle prend le numéro qui suit le plus grand de son code.
- Une règle s'écrit courte et claire : la décision seule, sans la discussion qui l'a amenée (ni citation, ni heure, ni explication inutile), sans jamais perdre une règle. Une nouvelle décision de l'éditeur s'écrit dans le fichier de sa partie, ou dans le commun quand elle vaut pour plusieurs parties, à la place de celle qu'elle change, qui s'efface, et dans les rappels ci-dessous si elle vaut partout. Ce fichier-ci reste un sommaire.
- Un fichier de règles reste sous 40 000 caractères (`wc -m`), sinon il se partage, l'index et ses chemins (`paths`) mis à jour. Avant chaque commit des règles, `controler-regles.py` passe à 0 défaut (« Organisation du travail », ORG55).
- Les consignes de Laravel Boost (`laravel-boost/laravel-boost.md`) se chargent pour tout fichier PHP.

| Le lire avant tout travail sur… | `.claude/rules/commun/` |
|---|---|
| **Tout le logiciel** | |
| Organisation, au début de chaque session et de chaque lot : agents, CI, commits, questions, notes, sauvegardes, comptes rendus ; plan par partie, maquette, cahier, relevé des lots | `commun/organisation` |
| Développement et sécurité du code : repartir de zéro, semis, types, secrets, formulaires, textes affichés, témoins de session ; API publique refusée | `commun/developpement-et-securite` |
| Outillage : paquets, versions, PostgreSQL, heures et fuseaux, tests, déploiement | `commun/outillage` |
| Isolation des sociétés et des établissements : lectures permises hors portée, unicités voulues dans tout le logiciel, liens secrets (avant toute requête qui contourne un scope) | `commun/isolation` |
| Isolation, suite : lectures permises aux cabinets et entre cabinets et sociétés | `commun/isolation-cabinets` |
| Isolation, suite : lectures permises dans l'espace de la société | `commun/isolation-espace-de-la-societe` |
| Tables de la base : fiche de création, niveaux, clés composées, unicités, contraintes, index | `commun/tables-de-la-base` |
| Sécurité de la base : sécurité au niveau des lignes (RLS), rôles et droits, déclencheurs, ordre de création, tests de chaque table, modèles | `commun/securite-de-la-base` |
| Vitesse et tables de totaux : lectures de chaque écran, index, tables de totaux et leur contrôle de chaque nuit | `commun/vitesse-et-tables-de-totaux` |
| Écrans et gestes : images, erreurs et alertes, menus, cloche, palette, pages du serveur, en-têtes de sécurité, langue, accessibilité | `commun/ecrans-et-gestes` |
| Coquille des écrans : menu de côté de chaque rôle, pages du serveur, impression | `commun/coquille-des-ecrans` |
| Cloche et cartes de notification | `commun/cloche` |
| Menu du compte | `commun/menu-du-compte` |
| Aide du logiciel : questions et réponses de chaque page, dans l'espace de la société et le panneau d'un établissement ; guide de la comptabilité, aussi dans l'espace comptable | `commun/aide-du-logiciel` |
| Recherche Ctrl K | `commun/recherche` |
| Demandes répétées : jeton unique lié au contenu de la demande, gestes qui le portent | `commun/demandes-repetees` |
| Double authentification : mise en service, gestes qui la redemandent, clés d'accès, appareil de confiance | `commun/double-authentification` |
| E-mails, journal d'audit, exports, téléchargements par période | `commun/emails-audit-et-fichiers` |
| Fichiers reçus (contrôles, antivirus, photos) et place des documents déposés | `commun/fichiers-recus-et-place` |
| Conservation de dix ans sans purge, liste fermée des effacements et leurs échéances | `commun/conservation` |
| Lecture seule, suspension, fermeture et réouverture d'une société ou d'un établissement | `commun/lecture-seule-et-fermeture` |
| Versions datées des règles fiscales et seuils datés | `commun/versions-des-regles-fiscales` |
| Veille et mises à jour : page des versions des règles, documents à vérifier | `commun/veille-et-mises-a-jour` |
| Vendeurs, tableau de bord et « À faire » de chaque espace | `commun/a-faire` |
| **Ventes, caisse et stock** | |
| Calcul des ventes : prix TTC et arrondis, TVA, taux, remises, barème, seuil de revente à perte, éco-contribution, débours, acomptes, autoliquidation | `commun/calcul-des-ventes` |
| Documents de vente : numérotation, mentions, dates, PDF et modèles, client figé, émission | `commun/documents-de-vente` |
| Encaissements : modes, espèces et plafonds, titres-restaurant, acompte, crédit d'avoir | `commun/encaissements` |
| Journée de caisse, clôture du jour, ticket Z, calendrier de l'établissement | `commun/journee-de-caisse` |
| TVA sur la marge : calcul objet par objet, dépôt-vente, globalisation | `commun/tva-sur-la-marge` |
| Territoires (DOM, Guyane, Mayotte, Saint-Martin et sa TGCA, Saint-Barthélemy, Saint-Pierre-et-Miquelon) et ventes hors de France | `commun/ventes-hors-de-france` |
| Hébergement et taxe de séjour | `commun/hebergement` |
| Chantiers : situations, certification du taux, assurance décennale | `commun/chantiers` |
| Lien d'un devis et réponse du client | `commun/lien-du-devis` |
| Paiement d'une facture par un lien Stripe : principes, passage, contestations, remboursements signalés | `commun/lien-de-paiement` |
| Commission de chaque paiement en ligne : somme, retenue, facture du mois, rapprochement | `commun/commission-du-paiement-en-ligne` |
| Facture électronique et e-reporting (SUPER PDP) | `commun/facture-electronique` |
| Stock : mouvements, vente au-delà du stock, ajustement, comptage, état à une date | `commun/stock` |
| Livre de police, registre des objets, dépôt-vente | `commun/livre-de-police` |
| **Comptabilité et cabinets** | |
| Écritures comptables : ajout seul, écritures générées et journaux, comptes de PILIQI, mois figés | `commun/ecritures-comptables` |
| Plan de comptes, grand livre et balance | `commun/plan-de-comptes-et-editions` |
| Fichier des écritures (FEC) | `commun/fichier-des-ecritures` |
| Banque, rapprochement, compte d'attente et lettrage | `commun/banque-et-rapprochement` |
| Clôture, comptes annuels, liasse fiscale, bilan d'ouverture, à-nouveaux, travaux d'inventaire | `commun/cloture-et-comptes-annuels` |
| Contrôles de la comptabilité | `commun/controles-comptables` |
| Trésorerie, impôts et taxes | `commun/tresorerie-et-impots` |
| Cabinets d'expertise comptable et expert-comptable déclaré : gratuité hors la commission, seulement ses clients liés, invitation, liens et leur fin, départ | `commun/cabinets-et-liens` |
| Ce que voit un cabinet dans sa société et ses établissements (jamais de caisse) | `commun/ce-que-voit-un-cabinet` |
| Le cabinet hors des établissements de son client | `commun/cabinet-hors-des-etablissements` |
| Dossiers du cabinet : naissance avec le lien, états, lettre de mission, fin du lien | `commun/dossiers-du-cabinet` |
| Équipe du cabinet : membres, qualités, rôles d'un dossier, signataire, vigilance | `commun/equipe-du-cabinet` |
| Méthodes du cabinet : modèles d'écritures, affectation, cycles de révision, lettres de mission | `commun/methodes-du-cabinet` |
| Comptabilité d'un dossier et livrables de fin d'exercice | `commun/comptabilite-du-dossier` |
| Paie d'un dossier | `commun/paie-du-dossier` |
| Approbation des comptes et décisions des associés | `commun/juridique-du-dossier` |
| **Inscription, abonnement, éditeur et site** | |
| Vérification de la société par courrier | `commun/verification-par-courrier` |
| Fonctions de la société et leur garde | `commun/fonctions-de-la-societe` |
| Conditions générales | `commun/conditions-generales` |
| Espace de l'éditeur : opérateurs, gestes à deux, procédures, statistiques | `commun/espace-de-l-editeur` |
| Accès de l'éditeur aux données d'une société | `commun/ouvertures-de-l-editeur` |
| Site public | `commun/site-public` |

# Règles du projet

## Produit

- Logiciel indépendant (SaaS) vendu à des entreprises — sociétés ou entrepreneurs individuels, un SIREN chacune, appelées « sociétés » dans le logiciel — pour leurs établissements (un SIRET chacun), chacune du type choisi à son inscription, « Entreprise » ou « Cabinet d'expertise comptable », chaque établissement d'une entreprise avec les activités qu'il coche, celui d'un cabinet sans aucune : son créateur en est l'éditeur, il n'a ni société ni établissement. Un cabinet d'expertise comptable y est une société de type « Cabinet d'expertise comptable », qui a, comme toute société, au moins un établissement, où il facture ses honoraires à ses seuls clients liés, et qui ne suit que ses clients liés, sans jamais ouvrir leurs établissements (`commun/cabinets-et-liens`).
- Chaque société est strictement isolée des autres, et dans une société chaque établissement est strictement isolé ; les seules lectures hors de l'établissement ou de la société courants sont celles de `commun/isolation` et de ses deux suites, à relire avant toute requête qui contourne un scope.
- Aucun écran ni aucun message du panneau d'un établissement ne laisse deviner qu'il existe d'autres établissements de la société ni d'autres sociétés : ni nom, ni nombre, ni identifiant, ni refus qui révélerait qu'une donnée appartient à un autre établissement ou à une autre société ; une ligne ne s'y désigne jamais par son `id`, seulement par son uuid (`commun/isolation`).

## Décisions de l'éditeur

Règles métier tranchées par l'éditeur : elles s'appliquent à tout le code.

### Rappels qui valent partout (le texte de la partie ou du commun prime)

- Vocabulaire : PILIQI parle d'établissements, jamais de magasins (SOC31).
- Le propriétaire vend, facture et encaisse d'office dans chaque établissement de sa société, sans rien cocher (dans un cabinet, il y facture, sans caisse personnelle, son registre sécurisé et ses clôtures restant), et coche les autorisations des autres comptes (`societe/comptes`, `commun/ce-que-voit-un-cabinet`) ; un cabinet ne travaille et ne facture dans PILIQI qu'avec ses clients liés par « Votre comptable » : aucun dossier, aucune fiche ni aucune facture ne naît pour un client hors de PILIQI, hors une seule dernière facture après la fin du lien (CBS15, PRO42, `commun/dossiers-du-cabinet`).
- Une facture émise ne change plus jamais et se corrige par un avoir, que le vendeur laisse en crédit ou rembourse dans le mode qu'il choisit, PILIQI notant le remboursement sans faire aucune opération de banque ; ni une société, ni un établissement, ni une fiche ne se suppriment (`commun/documents-de-vente`, `commun/encaissements`, `etablissement/avoirs`, SOC28, CAT31).
- Toute vente (ticket, facture, avoir ou devis) se calcule une seule fois, ligne par ligne (`commun/calcul-des-ventes`, `commun/tva-sur-la-marge`, `commun/hebergement`, `commun/chantiers`, `commun/ventes-hors-de-france`).
- Les montants se calculent en centimes entiers, et rien d'enregistré ne se recalcule, hors les exceptions écrites dans leur partie (`societe/charges`, `societe/tva`, `societe/declaration-ca3`, `societe/parametres-fiscaux`, `etablissement/factures-d-achat`, `commun/calcul-des-ventes`, `commun/tva-sur-la-marge`, `commun/hebergement`, `commun/chantiers`, `commun/ventes-hors-de-france`).
- Une ligne « Sur place » d'un établissement « Restauration » est une prestation de services (CAT40).
- Un produit suivi en stock naît seulement de la validation d'une facture d'achat, d'un inventaire d'ouverture ou du livre de police (ACS22, `commun/stock`, `commun/livre-de-police`).
- Aucune opération commerciale réelle avant la validation de la société, ni avant le choix du régime de TVA là où il se choisit (INS51, `societe/verification`, `societe/parametres-fiscaux`, `commun/ventes-hors-de-france`).
- Le calendrier d'un établissement est celui de son territoire (CAC36) ; ticket Z : `commun/journee-de-caisse`, `etablissement/clotures-de-caisse` ; conservation de 10 ans et effacements : `commun/conservation`.
- Chaque émission, vente à la caisse, émission de devis et autre geste de la liste de `commun/demandes-repetees` porte un jeton unique, lié au contenu de la demande.
- Une erreur métier s'affiche partout en alerte claire, en français, jamais en erreur technique (`commun/ecrans-et-gestes`).
- Les instants s'enregistrent, se comparent et se calculent en UTC ; PHP 8.5 et PostgreSQL 18 seulement (`commun/outillage`).
- Vitesse : aucun écran ne lit plus que ce qu'il montre ; chaque liste, tri, filtre, recherche et compteur de chaque écran se lit par un index ; graphiques et chiffres clés lisent des tables de totaux, jamais tous les documents (`commun/vitesse-et-tables-de-totaux`, `commun/tables-de-la-base`).
- Base : chaque table a ses clés composées, ses unicités, ses contraintes, ses index et sa sécurité au niveau des lignes (RLS), et le rôle de PILIQI n'a que les droits dont il a besoin (`commun/tables-de-la-base`, `commun/securite-de-la-base`).

## Feuille de route

Le développeur (Claude) mène le projet en autonomie jusqu'à un logiciel prêt pour la production. Chaque étape suit le protocole de rigueur, puis : relecture adversariale, commit, push, CI verte. Cocher une étape seulement quand elle est terminée.

- Les étapes dans leur ordre, avec ce qui est fait, sont dans `.claude/feuille-de-route.md` : à lire au début de chaque lot ; c'est là qu'une étape se coche.
- La maquette ne sert qu'aux écrans, avec des données fictives fixes ; sa base dans le navigateur, ses tests et les cahiers 6 et 7 sont arrêtés ; les règles s'écrivent une seule fois, dans `.claude/rules/` ; la maquette se complète avant le code : étude de ce qui manque à chaque partie, écrans manquants dessinés, écrans déjà dans `maquette-et-cahier/` gardés tels quels, chacun analysé et seulement complété d'une fonctionnalité qui manque, hors ceux de l'espace du cabinet, qui se modernisent, chaque image acceptée par l'éditeur. Aucun code de PILIQI ne s'écrit avant que l'éditeur dise « commence à créer le code » ; ensuite le code suit le plan, lot par lot. Le protocole de rigueur prime sur les règles, qui priment sur les documents de travail du cahier ; une contradiction, ou un point qu'aucune règle ne tranche, se soumet à l'éditeur (`commun/organisation`).
- Rien ne reste seulement sur la machine : `notes/installation/sauvegarder.sh` à la fin de chaque tour (`commun/organisation`).

# Protocole de rigueur (prioritaire sur toutes les autres règles)

Il prime sur la maquette, le cahier, `.claude/rules/` et les consignes de Laravel Boost. Le détail d'un point, rangé dans un thème avec le renvoi à son numéro, a la même priorité que lui. Les numéros 1 à 10 ne changent jamais.

1. Jamais de raccourci : pas de `// ...`, de « reste inchangé », de TODO, de fonction vide ni de code incomplet. Chaque fichier écrit est complet.
2. À chaque modification, vérifier l'isolation des sociétés et des établissements.
   - Modèles : tout modèle de données d'un établissement utilise `BelongsToEtablissement`, tout modèle de données propre à une société `BelongsToSociete`.
   - Requêtes : toute requête qui contourne `EtablissementScope` ou `SocieteScope` (`withoutGlobalScopes`, `DB::table`, requête brute, job, commande planifiée, route hors panneau) filtre explicitement par établissement ou par société.
   - Règles `unique`/`exists` : limitées à l'établissement ou à la société, sauf les unicités voulues dans tout le logiciel (SIREN, SIRET réservé, identifiant de connexion, adresse e-mail de connexion d'un propriétaire, identifiant d'un compte Stripe encore connecté à PILIQI), qu'aucun écran ni aucun message ne révèle à un tiers, hors les exceptions de `isolation-et-lectures.md`.
   - Clés : en base, toute référence d'une table d'un établissement vers une autre table d'un établissement est une clé composée (etablissement_id, …) vers une unicité (etablissement_id, id) ; vers une fiche de sa société (un fournisseur), une clé composée (societe_id, …) vers une unicité (societe_id, id).
   - Fiches : une action qui reçoit une fiche déjà chargée la relit avant toute écriture, un client ou un produit dans l'établissement actif, un fournisseur dans la société active.
3. Tests : Claude ne lance aucun test sur sa machine. Chaque lot écrit les tests ciblés de tous les cas possibles de son travail : cas permis et refusés, limites de part et d'autre, isolation de chaque donnée et de chaque saisie (sociétés, établissements, comptes, clients d'un cabinet), concurrence (groupe `concurrence`) et chaque geste de chaque écran en navigateur (`tests/Browser`). La CI de GitHub les passe tous, complets et obligatoires, à chaque envoi. Avant le commit, seuls Pint et Larastan se lancent. Un lot n'est fait que quand sa CI est verte. Détail : `organisation-du-travail.md`.
4. Si un test échoue dans la CI, corriger soi-même la cause et renvoyer jusqu'à ce que la CI soit verte. Ne jamais supprimer, affaiblir ou réécrire un test pour le faire passer. Si l'échec révèle une règle métier à trancher (calcul, arrondi, obligation légale), la soumettre à l'utilisateur au lieu de choisir.
5. Avant chaque commit, lancer `vendor/bin/pint --dirty --format agent`.
6. Semis : aucun ; le premier lot du code retire celui du code existant et aucun lot n'en crée. La vérification de l'isolation de toute la base (`php artisan app:verifier-isolation`) reste, tenue à jour par chaque lot qui crée ou change une table. Détail : `developpement.md`.
7. Types : jamais de `@var`, `@phpstan-var` ni `@psalm-var` ailleurs que devant la déclaration d'une propriété ou d'une constante, jamais de `@phpstan-ignore` ni de `ignoreErrors` : `php tests/Qualite/qualite.php seuils` les refuse et la CI échoue (« type donné en ligne par un commentaire »). Détail : `developpement.md`.
8. Écrans et gestes : pas de maquette, hors la maquette du nouveau PILIQI, dont les écrans sont acceptés ; tout autre écran ne se code qu'une fois son image acceptée par l'éditeur. Un geste qui ne change que l'affichage n'appelle jamais le serveur. Chaque geste de chaque écran a son test en navigateur. Détail : `ecrans.md`, `organisation-du-travail.md`.
9. Modèles des agents (paramètres `model` et `effort` de chaque agent) : ceux de `organisation-du-travail.md`. Fiscalité, finances et TVA : le code suit les lois en vigueur, cherchées sur Internet (Légifrance, BOFiP, impots.gouv.fr), et applique d'elles-mêmes, à leur date, les lois à venir déjà publiées.
10. Écriture : quand l'éditeur change ou enlève une chose, Claude écrit la règle telle qu'elle est, ou efface la ligne, partout où elle figure, et c'est tout. Aucun fichier (règles, note de reprise, plan, cahier, écrans, code et ses commentaires) ne dit ce que l'éditeur a dit, ce qui a changé ni ce qui a été enlevé. Détail : `organisation-du-travail.md`, « Fichiers sans historique ».

# Où sont les règles

Au début de chaque session, lire la note de reprise (`git show origin/claude/pilotage-reprise:notes/REPRISE-2026-11-23.md`), puis `.claude/rules/organisation-du-travail.md` en entier ; au début de chaque lot, aussi `.claude/feuille-de-route.md`, `.claude/rules/nouveau-piliqi.md`, `.claude/rules/lois-a-relire.md` et `.claude/rules/lois-a-relire-suite.md`.

Les décisions de l'éditeur sont dans `.claude/rules/`, un fichier par thème (tableau ci-dessous), chargé de lui-même quand Claude lit, écrit ou modifie un fichier de son domaine.

- Avant tout travail sur un thème (plan d'un lot, code, test, relecture, question de droit), lire aussi son fichier en entier, même si aucun fichier du domaine n'est encore ouvert, et le relire après un compactage. Son texte prime sur les rappels de ce fichier-ci.
- Une règle s'y écrit courte et claire : la décision seule, sans la discussion qui l'a amenée (ni citation, ni heure, ni explication inutile), sans jamais perdre une règle. Une nouvelle décision de l'éditeur s'écrit dans le fichier de son thème, à la place de celle qu'elle change, qui s'efface, et dans les rappels ci-dessous si elle vaut partout. Ce fichier-ci reste un sommaire.
- Un fichier de règles reste sous 40 000 caractères (`wc -m`), sinon il se partage en deux, le tableau et ses chemins (`paths`) mis à jour.
- Les consignes de Laravel Boost (`laravel-boost/laravel-boost.md`) se chargent pour tout fichier PHP.

| Le lire avant tout travail sur… | Fichier |
|---|---|
| Organisation, au début de chaque session et de chaque lot : agents, CI, commits, questions, notes, sauvegardes, comptes rendus | `organisation-du-travail.md` |
| Le nouveau PILIQI : maquette, cahier, plan de construction (`cahier/5`, branche `claude/sauvegarde-maquette-cahier`) et relevé des lots | `nouveau-piliqi.md` |
| Développement : repartir de zéro, semis, isolation de la base, types, sécurité | `developpement.md` |
| Vitesse et tables de totaux, suite de « Développement » : lectures de chaque écran, tables de totaux et leur contrôle de chaque nuit, index et lectures de chaque module (ventes, cabinet, stock, comptabilité, paiement en ligne et sa commission, abonnements, graphiques, espace de l'éditeur) | `vitesse-et-tables-de-totaux.md` |
| Tables de la base, suite de « Développement » : fiche de création de chaque table, niveaux, clés composées, unicités, contraintes de contrôle, index, sécurité au niveau des lignes (RLS), rôles et droits de la base, déclencheurs, ordre de création, tests de chaque table, champs remplissables des modèles | `tables-de-la-base.md` |
| Tables de la base, suite : fiche client d'un cabinet reliée à son dossier, garde « client lié », dossier au lien terminé, dossiers et invitations du cabinet, relations d'un dossier et leur vigilance, foyer fiscal rattaché, répartition d'une provision à la fin du lien, verrous d'un dossier, lectures de la fin du lien et du départ d'un cabinet | `tables-de-la-base-suite.md` |
| Sécurité du code, suite de « Développement » : secrets, protection des formulaires, connexions chiffrées, textes affichés, fichiers dans le stockage objet, témoins de session | `securite-du-code.md` |
| Isolation : lectures permises hors portée (hors l'espace de la société et les cabinets), unicités voulues dans tout le logiciel, liens secrets sans unicité | `isolation-et-lectures.md` |
| Isolation, suite : lectures permises aux cabinets et entre cabinets et sociétés (espace du cabinet, « Mon expert-comptable », liens) | `isolation-cabinets.md` |
| Isolation, suite : lectures permises dans l'espace de la société (« Société », téléchargements par période, chiffres clés, charges, crédit de TVA) | `isolation-espace-de-la-societe.md` |
| Comptes et équipe : rôles, autorisations, inscription du propriétaire, transmission de la propriété | `comptes-et-equipe.md` |
| Connexion et sécurité des comptes : identifiant, connexion, double authentification, sessions et appareils, mots de passe, profil, postes reconnus, accès perdu, alertes de sécurité | `connexion-et-securite.md` |
| Société et établissements : SIREN et SIRET, territoires, régime de TVA, réglages communs, activités, suspension, fermeture, cession | `societe-et-etablissements.md` |
| Activités de l'établissement et limites connues, suite de « Société et établissements » | `activites-et-limites.md` |
| Inscription et vérification de la société : essai gratuit de quatorze jours, courrier recommandé à l'abonnement, validation, propriétaire, contrôle de chaque établissement au répertoire Sirene, type et code d'activité | `inscription-et-verification.md` |
| Cabinets d'expertise comptable et expert-comptable déclaré, PILIQI gratuit, sans condition ni limite, hors la commission de chaque paiement en ligne, ce que voit un cabinet (seules les fonctions qui lui servent, jamais de caisse) | `cabinets.md` |
| Cabinets d'expertise comptable, suite : seulement ses clients liés et leur garde, invitation d'un client et sa page, causes, messages et effets de la fin d'un lien, départ d'un cabinet (« Quitter PILIQI »), tests | `cabinets-suite.md` |
| Le cabinet hors des établissements de son client, suite de « Cabinets d'expertise comptable » | `cabinet-hors-des-etablissements.md` |
| Autres missions du cabinet : paie et DSN, approbation des comptes et décisions des associés, dividendes, estimation de l'impôt sur les sociétés, foyer fiscal, conseil et déclarations complémentaires | `missions-du-cabinet.md` |
| Équipe et dossiers du cabinet : membres, qualités, responsable du dispositif, rôles d'un dossier, signataire, vigilance et sa conservation, dossiers, établissement de facturation, équipe de l'expert-comptable déclaré et prix de ses membres | `equipe-du-cabinet.md` |
| Méthodes du cabinet, suite de « Équipe et dossiers du cabinet » : modèles d'écritures, règles d'affectation du cabinet et des dossiers, réglage des cycles de révision et seuils, seuil de signification, feuille maîtresse et visas, modèles de lettres de mission | `methodes-du-cabinet.md` |
| Échanges entre le comptable et la société : tables communes au cabinet lié et à l'expert-comptable déclaré, messagerie, demandes de documents, questions du dossier, dépôts et leur retrait, échanges « Paie », avis et relances, conservation, lecture après la fin | `echanges-cabinet-client.md` |
| Production comptable du cabinet : comptabilité de la société tenue par son comptable, « Tenue par mon expert-comptable », FEC, recettes et dépenses d'un BNC, honoraires du cabinet, échéances de la société, livrables de fin d'exercice | `production-comptable-du-cabinet.md` |
| Démonstration : la maquette, ouverte aux seules sociétés inscrites, chacune celle de son type | `demonstration.md` |
| Clients, produits, fournisseurs | `catalogue.md` |
| Documents de vente : mentions, PDF, date de la livraison ou de la prestation, acomptes, ticket transformé en facture | `documents-de-vente.md` |
| Devis : états, envoi et lien, réponse du client, rétractation, devis de dépannage, devis signé hors de l'établissement, transformation | `devis.md` |
| Prix et TVA des ventes : calcul, taux, remises, barème et seuil de revente à perte, éco-contribution et copie privée | `prix-et-tva.md` |
| TVA sur la marge, suite de « Prix et TVA des ventes » : base et calcul objet par objet, dépôt-vente, option pour le régime général, globalisation et relevé de la marge globale | `tva-sur-la-marge.md` |
| Prix et TVA des achats : montants de la facture du fournisseur, escompte, TVA non récupérable, TVA de l'avoir fournisseur | `prix-et-tva-des-achats.md` |
| Hébergement (taxe de séjour, son état et son reversement, hébergements), réservation non honorée, chantiers (situations, retenue de garantie, avenants, réception, opposition, mention de certification, attestation d'assurance décennale), location (dépôts de garantie, moyen de transport) | `hebergement-chantiers-location.md` |
| Territoires (DOM, Guyane, Mayotte, Saint-Martin et sa TGCA, Saint-Barthélemy, Saint-Pierre-et-Miquelon) et ventes hors de France | `territoires-et-ventes-hors-de-france.md` |
| Guichet unique OSS : champ, inscription notée et sa fin, taux des pays de l'Union, prix, pays et trimestre d'une ligne, avoirs, déclaration trimestrielle préparée, dépôt et paiement notés, retard, registre, comptes, lectures, CA3 et e-reporting | `guichet-unique-oss.md` |
| Paiements et avoirs, demandes répétées | `paiements-et-avoirs.md` |
| Demandes répétées, suite de « Paiements et avoirs » : jeton unique lié au contenu de la demande, liste des gestes qui le portent, journal d'audit de ces gestes | `demandes-repetees.md` |
| Abonnements : forfait et fonctions de la société, jours et établissements comptés, factures de PILIQI et leur TVA, paiement de l'abonnement, impayé et suspension (dont la suspension par l'éditeur), résiliation, réactivation, changement de prix, lectures permises hors portée ; la commission de chaque paiement en ligne : `commission-paiement-en-ligne.md` | `abonnements.md` |
| Abonnements, suite : le forfait (paiement par lien compris) et les huit fonctions, leurs liens et leur plafond, cabinet gratuit hors la commission de chaque paiement en ligne, menus et contrôle des fonctions, options (établissements, comptes, factures en plus), factures comptées et alertes, « Stockage » (la place des documents déposés : `place-des-documents.md`), ajout et retrait d'une fonction et leurs gardes, ce que cache un retrait, prix gardés, paiement à l'année, conditions générales | `abonnements-formules.md` |
| Vendeurs, « À faire », graphiques du tableau de bord | `tableau-de-bord.md` |
| Achats et stock | `achats-et-stock.md` |
| Livre de police et objets d'occasion : déclaration préalable, rachats, numéro d'ordre, consultations et présentation du livre, dépôt-vente, produit d'occasion | `livre-de-police-et-occasion.md` |
| Comptabilité de la société : tenue selon la fonction « Comptabilité », qui la tient, écritures, écritures générées, journaux, comptes de PILIQI, FEC, documentation | `comptabilite.md` |
| Régime micro et régime réel, suite de « Comptabilité de la société » : livres du micro-entrepreneur, exercice, cumuls et plafonds du régime micro, alertes, passage au régime réel et sa date d'effet, déclaration contrôlée, retour au micro | `regime-micro-et-reel.md` |
| Comptabilité de la société, suite : comptes annuels, liasse fiscale, bilan d'ouverture, clôture et à-nouveaux, travaux d'inventaire, immobilisations, banque (rapprochement, lettrage, compte d'attente), contrôles, trésorerie, impôts et taxes | `comptabilite-cloture-banque-et-tresorerie.md` |
| Charges et TVA : page « Charges », ajout et circuit d'une charge, indemnités kilométriques, propositions, tableau de bord et état des charges | `charges-et-tva.md` |
| Prorata et crédit de TVA, suite de « Charges et TVA » : société mixte et prorata de déduction, report du crédit de TVA et demandes de remboursement, crédit de TVA de départ | `prorata-et-credit-de-tva.md` |
| Déclaration de TVA : message de la TVA, page « TVA », déclaration de TVA (CA3) | `declaration-de-tva.md` |
| TVA d'une période, exigibilité et répartition des encaissements, régimes de TVA, rythme de la CA3, fin du régime simplifié | `tva-exigible-et-regimes.md` |
| Caisse sécurisée et clôtures | `caisse-et-clotures.md` |
| Conservation et effacements, suite de « Caisse et clôtures » : conservation de dix ans sans purge, liste fermée des effacements et leurs échéances | `conservation-et-effacements.md` |
| Facture électronique et e-reporting (SUPER PDP) | `facture-electronique.md` |
| Écrans : maquette et images, gestes, pages de refus et d'erreur du serveur, menu du compte, cloche et cartes, en-têtes de sécurité, langue, accessibilité, traceurs du navigateur | `ecrans.md` |
| API publique : refusée, rien ne se code | `api-et-webhooks.md` |
| Paiement d'une facture par un lien Stripe : compte Stripe de la société connecté par Stripe Connect, compte de plateforme de l'éditeur, lien, passage, notifications, contestations, remboursements signalés, versements | `integrations-et-paiement-en-ligne.md` |
| Commission du paiement en ligne : sa somme TTC par paiement réussi par un lien, la même dans tous les territoires, sauf forfait propre, retenue par Stripe, HT et TVA tirés de cette somme selon le territoire de l'établissement, facture du mois déjà payée, rien à rendre, remboursement et contestation, annonce, tables, rapprochement de chaque nuit, lecture de l'éditeur, comptes de la société, cabinet, tests | `commission-paiement-en-ligne.md` |
| E-mails, journal d'audit, téléchargement des documents par période, fichiers reçus | `emails-audit-fichiers.md` |
| Place des documents déposés : ce qui y compte, place comprise, contrôle à chaque dépôt, refus faute de place, alertes, page « Abonnement », place à la fermeture, à la cession et au départ, dépôts du cabinet chez son client, cabinet sans limite, tests | `place-des-documents.md` |
| Données personnelles : demandes des personnes, ce que fait chaque droit, export d'une personne, limitation, demande reçue par l'éditeur, contrat de sous-traitance et sous-traitants, registres, violation côté société, données protégées, effacement au bout des dix ans, départ, délégué | `donnees-personnelles.md` |
| Administration de l'éditeur : opérateurs, journal de l'éditeur, accès aux données d'une société, récupération et transfert forcé, suspension par l'éditeur, commissions de chaque société, procédures à l'écran, statistiques, journaux du système, sécurité de son espace, maintenances | `administration-de-l-editeur.md` |
| Outillage : paquets, versions, base PostgreSQL, heures et fuseaux, tests, déploiement | `outillage.md` |
| Lois à relire sur leur source officielle avant le lot qui les code | `lois-a-relire.md` |
| Lois à relire, suite : commission du paiement en ligne, cabinet gratuit hors cette commission, et les lots qui suivent | `lois-a-relire-suite.md` |

# Règles du projet

## Produit

- Logiciel indépendant (SaaS) vendu à des entreprises — sociétés ou entrepreneurs individuels, un SIREN chacune, appelées « sociétés » dans le logiciel — pour leurs établissements (un SIRET chacun), chacune du type choisi à son inscription, « Entreprise » ou « Cabinet d'expertise comptable », chaque établissement d'une entreprise avec les activités qu'il coche, celui d'un cabinet sans aucune : son créateur en est l'éditeur, il n'a ni société ni établissement. Un cabinet d'expertise comptable y est une société de type « Cabinet d'expertise comptable », qui a, comme toute société, au moins un établissement, où il facture ses honoraires à ses seuls clients liés, et qui ne suit que ses clients liés, sans jamais ouvrir leurs établissements (voir « Cabinets d'expertise comptable »).
- Chaque société est strictement isolée des autres, et dans une société chaque établissement est strictement isolé ; les seules lectures hors de l'établissement ou de la société courants sont celles de `isolation-et-lectures.md`, à relire avant toute requête qui contourne un scope.
- Aucun écran ni aucun message du panneau d'un établissement ne laisse deviner qu'il existe d'autres établissements de la société ni d'autres sociétés : ni nom, ni nombre, ni identifiant, ni refus qui révélerait qu'une donnée appartient à un autre établissement ou à une autre société ; une ligne ne s'y désigne jamais par son `id`, seulement par son uuid (`isolation-et-lectures.md`).

## Décisions de l'éditeur

Règles métier tranchées par l'éditeur : elles s'appliquent à tout le code.

### Rappels qui valent partout (le texte du thème prime)

- Vocabulaire : PILIQI parle d'établissements, jamais de magasins (`societe-et-etablissements.md`).
- Le propriétaire vend, facture et encaisse d'office dans chaque établissement de sa société, sans rien cocher (dans un cabinet, il y facture, sans caisse personnelle, son registre sécurisé et ses clôtures restant), et coche les autorisations des autres comptes (`comptes-et-equipe.md`, `cabinets.md`) ; un cabinet ne travaille et ne facture dans PILIQI qu'avec ses clients liés par « Votre comptable » : aucun dossier, aucune fiche ni aucune facture ne naît pour un client hors de PILIQI (`cabinets-suite.md`, `equipe-du-cabinet.md`).
- Une facture émise ne change plus jamais et se corrige par un avoir, que le vendeur laisse en crédit ou rembourse dans le mode qu'il choisit, PILIQI notant le remboursement sans faire aucune opération de banque ; ni une société, ni un établissement, ni une fiche ne se suppriment (`documents-de-vente.md`, `paiements-et-avoirs.md`, `societe-et-etablissements.md`, `catalogue.md`).
- Toute vente (ticket, facture, avoir ou devis) se calcule une seule fois, ligne par ligne (`prix-et-tva.md`, `tva-sur-la-marge.md`, `hebergement-chantiers-location.md`, `territoires-et-ventes-hors-de-france.md`).
- Les montants se calculent en centimes entiers, et rien d'enregistré ne se recalcule, hors les exceptions de leur thème (`charges-et-tva.md`, `prorata-et-credit-de-tva.md`, `declaration-de-tva.md`, `tva-exigible-et-regimes.md`, `prix-et-tva.md`, `tva-sur-la-marge.md`, `hebergement-chantiers-location.md`, `prix-et-tva-des-achats.md`, `territoires-et-ventes-hors-de-france.md`).
- Une ligne « Sur place » d'un établissement « Restauration » est une prestation de services (`prix-et-tva.md`, `tva-exigible-et-regimes.md`).
- Un produit suivi en stock naît seulement de la validation d'une facture d'achat, d'un inventaire d'ouverture ou du livre de police (`achats-et-stock.md`, `livre-de-police-et-occasion.md`).
- Aucune opération commerciale réelle avant la validation de la société, ni avant le choix du régime de TVA là où il se choisit (`societe-et-etablissements.md`, `tva-exigible-et-regimes.md`, `territoires-et-ventes-hors-de-france.md`).
- Le calendrier d'un établissement est celui de son territoire ; ticket Z : `caisse-et-clotures.md` ; conservation de 10 ans et effacements : `conservation-et-effacements.md`.
- Chaque émission, vente à la caisse, émission de devis et autre geste de la liste de `paiements-et-avoirs.md` porte un jeton unique, lié au contenu de la demande.
- Une erreur métier s'affiche partout en alerte claire, en français, jamais en erreur technique (`ecrans.md`).
- Les instants s'enregistrent, se comparent et se calculent en UTC ; PHP 8.5 et PostgreSQL 18 seulement (`outillage.md`).
- Vitesse : aucun écran ne lit plus que ce qu'il montre ; chaque liste, tri, filtre, recherche et compteur de chaque écran se lit par un index ; graphiques et chiffres clés lisent des tables de totaux, jamais tous les documents (`vitesse-et-tables-de-totaux.md`, `tables-de-la-base.md`).
- Base : chaque table a ses clés composées, ses unicités, ses contraintes, ses index et sa sécurité au niveau des lignes (RLS), et le rôle de PILIQI n'a que les droits dont il a besoin (`tables-de-la-base.md`).

## Feuille de route

Le développeur (Claude) mène le projet en autonomie jusqu'à un logiciel prêt pour la production. Chaque étape suit le protocole de rigueur, puis : relecture adversariale, commit, push, CI verte. Cocher une étape seulement quand elle est terminée.

- Les étapes dans leur ordre, avec ce qui est fait, sont dans `.claude/feuille-de-route.md` : à lire au début de chaque lot ; c'est là qu'une étape se coche.
- La maquette ne sert qu'aux écrans, avec des données fictives fixes ; sa base dans le navigateur, ses tests et les cahiers 6 et 7 sont arrêtés ; les règles s'écrivent une seule fois, dans `.claude/rules/` ; la maquette se complète avant le code : étude de ce qui manque à chaque partie, écrans manquants dessinés, écrans déjà dans `maquette-et-cahier/` gardés tels quels, chacun analysé et seulement complété d'une fonctionnalité qui manque, hors ceux de l'espace du cabinet, qui se modernisent, chaque image acceptée par l'éditeur. Aucun code de PILIQI ne s'écrit avant que l'éditeur dise « commence à créer le code » ; ensuite le code suit le plan, lot par lot. Le protocole de rigueur prime sur les règles, qui priment sur les documents de travail du cahier ; une contradiction, ou un point qu'aucune règle ne tranche, se soumet à l'éditeur (`nouveau-piliqi.md`).
- Rien ne reste seulement sur la machine : `notes/installation/sauvegarder.sh` à la fin de chaque tour (`organisation-du-travail.md`).

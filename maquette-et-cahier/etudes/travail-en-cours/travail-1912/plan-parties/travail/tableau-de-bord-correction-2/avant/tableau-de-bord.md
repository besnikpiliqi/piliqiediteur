---
paths:
  - "app/Domain/TableauDeBord/**"
  - "app/Filament/App/**/*{TableauDeBord,Widget,AFaire}*"
  - "app/Policies/*{TableauDeBord,Widget,AFaire}*"
  - "tests/**/*{TableauDeBord,Widget,AFaire}*"
  - "app/Filament/App/**/Widgets/**"
  - "app/Domain/Facturation/**/*ChiffreDAffaires*"
  - "**/*{TableDeTotaux,RegistreDesTotaux,VerifierTotaux,CompteursDesListes}*"
---
# Tableau de bord de l'établissement · établissement

Page d'arrivée du panneau d'un établissement (route `/app/{uuid}`) : « Bonjour », raccourcis, « Aujourd'hui », chiffre d'affaires, « À faire » et « À surveiller », dernières ventes, factures et retenues à encaisser, stock à surveiller, avoirs non utilisés, puis, avec « Chiffres clés », quatre chiffres clés et dix-neuf graphiques ; tout chiffre se lit dans une table de totaux, jamais dans les documents. La partie n'a aucune table ; elle tient aussi le socle des tables de totaux (L91) et les compteurs des listes (L92), que le découpage lui donne.

À lire aussi : `commun/a-faire.md` (règles de l'« À faire », des raccourcis et des blocs du haut, `tableau-de-bord.md:13`–`66`), `commun/vitesse-et-tables-de-totaux.md`, `commun/isolation.md`, `commun/isolation-cabinets.md` (questions du comptable), `commun/isolation-espace-de-la-societe.md` (forme agrégée des chiffres, meilleurs clients), `commun/demandes-repetees.md` (jeton de W2), `commun/developpement-et-securite.md`, `commun/ecrans-et-gestes.md`, `commun/emails-audit-et-fichiers.md`, `commun/conservation.md`, `commun/outillage.md`, `commun/organisation.md`. Annexes : `tableau-de-bord.ecrans.md` (écrans, catalogue des gestes, chaque bouton) et `tableau-de-bord.donnees.md` (blocs et leurs sources, fonctions, tables lues, entrées de l'« À faire », champs des écrans).

## 1. Boutons qui ouvrent la partie

| Bouton | Où | Qui le voit | Ce qu'il fait |
|---|---|---|---|
| « Tableau de bord » | menu du panneau de l'établissement | propriétaire, administrateur, responsable, vendeur, observateur de l'établissement ; dans l'établissement d'un cabinet, son propriétaire et le membre du cabinet qui y a une autorisation (`ecrans.md:103`) | ouvre `/app/{uuid}` de l'établissement de la session ; une page sans entrée de menu ouverte de l'« À faire » garde « Tableau de bord » marquée (`ecrans.md:104`) |
| Nom de l'établissement en tête du menu | panneau de l'établissement | tout compte du panneau | mène à son tableau de bord (`ecrans.md:73`) |
| « Mes établissements » | menu du compte de l'espace de la société, et de l'espace du cabinet | chaque compte, pour les établissements de sa portée | ouvre le panneau choisi dans le même onglet, la session y passant ; aucun chemin ne ramène à la société, sauf « Déconnexion » puis une nouvelle connexion (`ecrans.md:78`, `:103`) |
| « Revenir au tableau de bord » | page d'erreur du serveur | tout compte en session | `ecrans.md:83` |

Un compte d'un cabinet lié et l'expert-comptable déclaré n'entrent jamais dans un établissement d'un client : sa route leur rend « Page introuvable. » (`tableau-de-bord.md:33`, `ecrans.md:73`).

## 2. Règles

<!-- RÈGLES -->

Les règles des blocs du haut, de l'« À faire » et de l'« À surveiller » (`tableau-de-bord.md:13`–`66`) sont dans `commun/a-faire.md` ; cette partie les applique telles quelles.

## 3. Écrans

### Écrans de la partie

25 écrans, 41 pages, chacune `en-cours/images-module-NN/<page>.html` avec son image `<page>-clair-1280.webp` à côté (dossier, pages, qui les voit et leurs états, écran par écran : `tableau-de-bord.ecrans.md`) :

- tableau de bord : E11.1 (responsable ; propriétaire sans « Je vends moi-même ici »), E11.2 (vendeur), N6.15 (responsable), N9.8 (`images-module-09-exemples`, propriétaire qui ne vend pas, « Chantiers »), N7.5 (observateur, deux pages), N26.1 (établissement d'un cabinet), F11.1, F11.2, F11.3, F11.10, F12.14 ;
- états de l'« À faire » : C21b.1, E3.8, E4.1, E5.11, E7.9, E8.10 (chantiers, hébergement, location), E9.8, E12.6, E15.6, E19.5 (trois pages), E22.9 (administrateur de tous les établissements), E23.9 (propriétaire, responsable) ;
- pages ouvertes de l'« À faire », sans entrée de menu : N15.5 « Questions de votre comptable », N7.5 « Preuves et visas à suivre » (quatre groupes ; lecture seule d'une société suspendue, où les preuves se notent encore ; rien à suivre) ;
- fenêtre N4.6 « Fiches à anonymiser » (avec des fiches ; vide).

États de toute la page : premier jour sans vente (zéros, « Aucune vente aujourd'hui ») ; vendeur sans encaissement (pas de factures à encaisser) ; totaux refaits cette nuit (message de 30 jours) ; reprise des totaux en échec : « Contrôle échoué : ces totaux sont en cours de correction. Vos documents et vos écritures ne sont pas touchés. », jusqu'à la reprise réussie (`vitesse-et-tables-de-totaux.md:19` ; trace : point ouvert 24) ; société en lecture seule (les liens s'ouvrent, chaque geste suit sa garde) ; sans « Chiffres clés » (aucun chiffre clé ni graphique, hors l'établissement d'un cabinet : point ouvert 6).

### Blocs, fonctions et gestes

- Chaque bloc, qui le voit, sa fonction, sa source et sa lecture : `tableau-de-bord.donnees.md`, « Blocs » ; ce que change chaque fonction prise : même annexe, « Fonction × bloc ». Un bloc soumis à une fonction appelle la garde commune de `societe/fonctions-et-options`, jamais une copie de sa condition (`abonnements-formules.md:55`).
- Gestes (A affichage, L lecture, W écriture, N navigation, X bouton d'une autre partie) : `tableau-de-bord.ecrans.md`, « Catalogue des gestes » (ce que fait chacun, droit, écriture, jeton, journal d'audit), puis chaque bouton de chaque écran sous son geste (552 du relevé, 373 dessinés hors du relevé). Un bouton ne se montre que si le serveur accepterait son geste (`ecrans.md`, « Un bouton suit la garde de son geste »). Seul W2 porte un jeton unique (`demandes-repetees.md:30`) et une ligne au journal d'audit.

## 4. Données

Tables lues, colonnes, lectures, index, sources des entrées de l'« À faire » et champs des écrans : `tableau-de-bord.donnees.md`.

### Tables de la partie

Aucune dans le découpage : la partie, L91 et L92 compris, ne crée ni ne change aucune table, aucune migration, aucun modèle de données (chaque table de totaux naît dans le lot de son premier écrivain) ; aucune fiche, donc aucun SQL à essayer. Seule la trace des reprises des totaux en demanderait une, à ajouter au découpage (point ouvert 24).

### Tables d'autres parties

Lues, chacune dans la portée de la session (`EtablissementScope`, ou `SocieteScope` pour une table de la société), par le lecteur de sa partie, aucune hors portée : les tables de totaux et `TvaDeLaPeriode` (forme agrégée, `vitesse-et-tables-de-totaux.md:94`), `etablissements`, `societes`, `regimes_tva_societe`, `fonctions_societe` (par la garde), `affectations`, `autorisations_affectations`, `preferences_tableau_de_bord`, `factures`, `devis`, `produits`, `fiches_stock`, `clients`, `fournisseurs`, `factures_achat`, `lignes_achat`, `clotures_caisse_personnelles`, `preuves_operation`, `bordereaux_detaxe`, `transmissions_pdp`, `remboursements_signales`, `paiements_en_ligne`, `demandes_personnes` ; `questions_pieces`, table du lien, par la seule lecture de `isolation-cabinets.md:82`–`83`. Écrites : `preferences_tableau_de_bord` par l'action de societe/tableau-de-bord (W1) ; `clients` par l'action d'etablissement/clients (W2).

### Champs des écrans

Chaque donnée affichée, sa source et son index ou son calcul : `tableau-de-bord.donnees.md`, « Champs des écrans ». Les compteurs des filtres d'urgence filtrent dans le navigateur ce qui est chargé (`tableau-de-bord.md:32`).

## 5. Droits

- Route : un compte affecté à l'établissement de la session, ou, dans celui d'un cabinet, le membre qui y a une autorisation ; l'établissement d'un autre, de la portée ou non, ou absent : « Page introuvable. », sans rien de l'établissement demandé (`ecrans.md:73`) ; compte d'un cabinet lié, expert-comptable déclaré : « Page introuvable. ».
- Chaque bloc suit la garde de ce qu'il montre ; chaque bouton, la garde de son geste, décidée par la fonction de l'écran que le test appelle, jamais une copie de la condition. Sans le droit, le bloc ou le bouton est absent, sans message ni place vide.

### Rôle × bloc

| Compte | Raccourcis | Aujourd'hui, CA | À faire / À surveiller | Factures et retenues à encaisser | Stock, avoirs | Chiffres clés, graphiques |
|---|---|---|---|---|---|---|
| Propriétaire avec « Je vends moi-même ici » | selon ses gestes, « Caisse » et « Nouvelle facture » compris | toute l'équipe | les siennes à faire, l'équipe à surveiller (`tableau-de-bord.md:33`) | toutes | oui | oui, TVA comprise |
| Propriétaire sans cette case | ni « Caisse » ni « Nouvelle facture » (`comptes-et-equipe.md:33`) ; « Nouveau devis », « Facture d'achat » selon la garde de leur geste | toute l'équipe | l'équipe à surveiller, aucun geste de vente à faire (point ouvert 21) | toutes | oui | oui, TVA comprise |
| Administrateur de tous les établissements | selon ses cases | toute l'équipe s'il voit tous les documents | selon ses cases | toutes s'il voit toute l'équipe | selon ses cases | si coché et s'il voit tous les documents comptés ; TVA comprise |
| Administrateur d'une sélection | selon ses cases | idem | selon ses cases | idem | selon ses cases | idem, jamais la TVA (`tableau-de-bord.md:85`) |
| Responsable | selon ses gestes | toute l'équipe | à faire et à surveiller | toutes | oui | si coché et s'il voit tous les documents comptés, sans TVA |
| Vendeur | selon ses gestes | « Mes ventes », ses encaissements, « Ma caisse » | ses entrées | les siennes s'il encaisse ou s'il est autorisé à contre-passer ; toutes avec « voir celles de toute l'équipe » (`tableau-de-bord.md:36`) | stock s'il voit les achats ; avoirs s'il les voit | jamais (`comptes-et-equipe.md:54`) |
| Observateur | aucun, sauf autorisations de vente cochées (`tableau-de-bord.md:13`) | s'il voit les factures | aucune, sauf les gestes qui lui sont cochés | les siennes s'il peut encaisser ou s'il est autorisé à contre-passer ; toutes avec « voir celles de toute l'équipe » | s'il les voit | jamais |
| Propriétaire ou membre autorisé d'un cabinet, dans son établissement | « Nouvelle facture » avec « Je facture moi-même ici » ou « Facturer » ; jamais « Caisse », « Nouveau devis », « Facture d'achat », « Les caisses » | « Honoraires » | factures, avoirs, paiements | factures selon ses cases ; jamais de retenue | avoirs ; jamais de stock | factures, avoirs, paiements seuls (`cabinets.md:102`), même sans « Chiffres clés » (`abonnements-formules.md:31`, point ouvert 6) |

Établissement sans « Revente d'articles », celui d'un cabinet compris : ni « Facture d'achat », ni « Stock à surveiller », ni N10, N12d, ni les entrées N12c des brouillons d'achat, d'avoir fournisseur, d'inventaire et des achats sans pièce, ni chiffre clé des achats, ni écart des prix (`activites-et-limites.md:44`, `ecrans.md:101`, `tableau-de-bord.md:71`, `:81` ; graphiques des achats : point ouvert 22) ; l'entrée N12c des factures reçues à traiter reste, « Factures d'achat » gardant son onglet « Reçues » (`ecrans.md:101`, `cabinets.md:101` ; cabinet : point ouvert 28). Sans « Chantiers », ni carte ni entrée des retenues ; sans « Hébergement », « Location », « Objets d'occasion », ni leurs entrées ; un cabinet, ni caisse, ni devis, ni stock (`cabinets.md:99`–`102`).

### Geste × rôle

P+ et P− : propriétaire avec et sans « Je vends moi-même ici » ; AT, AS : administrateur de tous les établissements, d'une sélection ; R : responsable ; V : vendeur ; O : observateur ; C : propriétaire ou membre autorisé d'un cabinet dans son établissement. « case » : selon l'autorisation cochée (`comptes-et-equipe.md` ; noter une preuve : `societe-et-etablissements.md:19`) ; « entrée » : pour qui le tableau des entrées de l'annexe données le dit ; « non » : bouton absent.

| Gestes | P+ | P− | AT | AS | R | V | O | C |
|---|---|---|---|---|---|---|---|---|
| A1, A2, A3, A7, N1 | oui | oui | oui | oui | oui | oui | oui | oui |
| A4, A5, A8, W1 (avec « Chiffres clés ») | oui | oui | case des graphiques | case des graphiques | case des graphiques | non | non | propriétaire ; membre : case (point ouvert 6) |
| A6, A10, L1, W2, W3 | oui | oui | non (point ouvert 20) | non | oui | non | non | propriétaire |
| A9, N12l | oui | oui | case | case | oui | case | case | case |
| N2 « Caisse » | oui | non | case de vente | case de vente | oui | oui | case de vente | non |
| N3 « Nouvelle facture » | oui | non (`comptes-et-equipe.md:33`) | case de vente | case de vente | oui | oui | case de vente | « Facturer » |
| N4 « Nouveau devis » | oui | garde du devis | case | case | oui | case | case | non |
| N5, N10, N12d, N12c des achats (« Revente d'articles ») | oui | oui | case des achats | case des achats | oui | case | case | non |
| N12c des factures reçues | oui | oui | case des achats | case des achats | oui | case | case | case (point ouvert 28) |
| N6 | « Les caisses » | « Les caisses » | case des relevés | case des relevés | « Les caisses » | « Ma caisse » | case | non |
| N7, N8, N9, N12a | oui | oui | case | case | oui | les siennes | case | oui |
| N11, N12e | oui | oui | case | case | oui | case | case | oui |
| N12b, N12f à N12k, N12m, N12n | entrée | entrée | entrée | entrée | entrée | entrée | entrée | N12n seul |
| N13 | garde du geste visé | vente refusée (point ouvert 21) | garde | garde | garde | garde | garde | garde |
| N14 | — | — | — | — | — | — | — | jamais montré |

- Graphiques et chiffres clés : fonction « Chiffres clés » prise (hors cabinet, point ouvert 6), et propriétaire, ou administrateur ou responsable à qui le propriétaire a coché « Tableau de bord : voir les graphiques » (`comptes-et-equipe.md:50`, `:56`), qui voit tous les documents que le graphique compte (`tableau-de-bord.md:84`) ; la base refuse cette case à un vendeur ou un observateur (`comptes-et-equipe.md:54`).
- TVA : propriétaire et administrateur de tous les établissements seulement ; rien hors des territoires de la TVA, en franchise, au remboursement forfaitaire, en activité exonérée, ni avant le choix du régime (`tableau-de-bord.md:72`, `:85`) ; dans une société à plusieurs établissements, l'estimation de ses seuls documents (point ouvert 23).
- Rien ne laisse deviner un autre établissement ou une autre société : ni nom, ni nombre ; une ligne se désigne par son uuid.

## 6. Code existant repris

D'après `cahier/8` (39 fichiers cités par L29 ; aucun par L91 ni L92) :

- garder : `TypeDeGraphique`, `PreferencesDuTableauDeBord`, `PreferencesDesGraphiques`, `CarteDuTableauDeBord`, `DessinDeLEcartDesPrixDAchat`, `EcartDesPrixDAchat`, `SvgDeLEcartDesPrixDAchat`, `TextesDeLEcartDesPrixDAchat`, `UrgenceAFaire`, `Widgets/.gitkeep`, et leurs tests unitaires (`EcartDesPrixDAchat*`, `DessinDeLEcartDesPrixDAchatTest`, `EcritureDesEcartsTest`, `PeriodeDuTableauDeBordTest`, `SvgDeLEcartDesPrixDAchatTest`) ;
- reçus de L01 déjà renommés : `ChosesAFaireDeLEtablissement`, `ChiffreDAffaires`, services `*DuTableauDeBord` (achats, charges, chiffres, factures, paiements, séries, stock, ventes) : à adapter pour lire les tables de totaux par leur lecteur (L91), jamais les documents ;
- adapter : `AFaireApercu`, `BienvenueApercu`, `FacturesApercu`, `GraphiquesDuMagasin` devenu `GraphiquesDeLEtablissement`, `GrilleDesGraphiques`, `EcranDuTableauDeBord` (vues du cabinet et de l'expert-comptable retirées), `PerimetreDesGraphiques` (retire `delExpertComptable` et `voitLesGraphiquesDuClient`), `CalculDesSeries` et `EcritureDesEcarts` (centimes), `QuiVoitLesGraphiquesTest`, tests en navigateur `EcartDesPrixDAchatTest` et `GraphiquesDuTableauDeBordTest`, `graphiques.css`, `bienvenue-apercu.blade.php` ; la migration de `preferences_tableau_de_bord` va à societe/tableau-de-bord ;
- retirer (déplacés dans `retires/`, jamais effacés) : `GraphiquesDuClient.php`, `graphiques-du-client.blade.php` (`cabinets.md`).

## 7. Tests

Aucun test ne se lance sur la machine ; la CI les passe tous (protocole, point 3).

- Blocs, cas permis : chaque bloc pour chaque compte du tableau « Rôle × bloc », sur un établissement avec données ; vendeur : « Mes ventes », ses seules ventes, ses encaissements, « Ma caisse » ; établissement d'un cabinet sans aucune fonction : « Honoraires », factures en retard, chiffres clés et graphiques montrés à son propriétaire, sans ticket, panier, caisse, devis, achat ni stock, avec l'entrée des factures reçues (point ouvert 28).
- Blocs, cas refusés : chiffres clés et graphiques absents sans « Chiffres clés » (société « Entreprise ») ; absents pour un vendeur, un observateur, un administrateur ou un responsable non coché, et pour un administrateur coché sans « voir toute l'équipe » ; la base refuse la case pour un vendeur ou un observateur ; TVA absente pour l'administrateur d'une sélection et le responsable, hors des territoires de la TVA, en franchise, avant le choix du régime, et sans « TVA en temps réel » ; propriétaire sans « Je vends moi-même ici » : ni « Caisse », ni « Nouvelle facture », ni « Émettre » ou « Facturer » à faire ; sans « Revente d'articles » : ni « Facture d'achat », ni stock à surveiller, ni N10, N12d, ni entrée d'achat de N12c, ni chiffre clé des achats, ni écart des prix, mais l'entrée des factures reçues ; sans « Chantiers » : ni retenues ; écart absent pour qui ne voit pas les achats ; meilleurs clients sans nom pour qui ne voit pas les fiches clients.
- Factures à encaisser : observateur qui encaisse sans contre-passer (les siennes), qui contre-passe sans encaisser (les siennes), ni l'un ni l'autre (rien), avec « voir celles de toute l'équipe » (toutes) ; de même pour un vendeur.
- TVA : société à un établissement, période déclarée : montant de la CA3, période et report ; société à deux établissements : l'estimation des documents de l'établissement seul, jamais la CA3, la période ni le report, aucun montant de l'autre établissement.
- Garde commune : chaque bloc avec chaque fonction prise et non prise, et à la limite d'une période (dernier jour pris, premier jour retiré).
- Période des graphiques : 12 derniers mois par défaut ; année civile en cours et précédente ; exercice en cours et précédent bornés par la date de fin d'exercice gardée (exercice finissant le 30/06, exercice raccourci), jamais par le seul mois ; exercice finissant le 31/12 : pas de choix « Exercice », « Année 2026 (exercice en cours) », « Année 2025 (exercice précédent) », légende « (exercice) », préférence d'exercice relue comme l'année.
- Limites des montants : CA de la semaine depuis lundi, mois depuis le 1er, année depuis le 1er janvier ; écart au même jour (le 31 devient le dernier jour d'un mois plus court, le 29/02 le 28/02) ; jour au calendrier du territoire : vente à 23:59 et à 00:00, en métropole et aux Antilles ; avoirs déduits, débours, taxe de séjour et dépôts de garantie exclus ; « Remboursé » à part ; avoir remboursé compté pour ce qui en reste ; retenue non échue à part, jamais en retard ; facture échue la veille en retard, échue le jour non ; panier moyen arrondi une fois ; tout en centimes.
- Totaux : chaque chiffre égal à la somme des documents du jeu de données ; aucune requête sur `factures`, `lignes_facture` ou `paiements` pour un total (compte des requêtes) ; seul l'écart des prix lit des lignes, par son index ; écart corrigé la nuit : message les jours 1 à 30, plus au 31e ; reprise échouée : « Contrôle échoué » jusqu'à la reprise réussie.
- Entrées de l'« À faire » : chaque entrée du tableau des entrées de l'annexe, avec les limites qu'il donne, pour un compte qui la voit et un qui ne la voit pas ; « À faire » et « À surveiller » séparés ; tri par urgence puis date ; gris de ce qui se fera seul ; un clic mène à la fiche pour un document, à la liste filtrée exacte pour plusieurs ; fiche à anonymiser après refus : absente tant que la facture est due, présente après son règlement.
- N15.5 : un compte ne voit que les questions des pièces qu'il voit, d'un cabinet lié comme de l'expert-comptable déclaré ; après la fin du lien, la question reste lisible, sans « Répondre ». N7.5 : société suspendue, les preuves et les visas se notent encore.
- Gestes : chaque geste du catalogue ; A1 à A10 sans aucune requête ; W1 en arrière-plan, l'écran n'attendant pas ; valeur inconnue refusée, défaut repris à la lecture ; aucune route ni bouton d'export d'un graphique (liste des routes) ; W2 avec un jeton : renvoi du même jeton sans double effet, autre contenu sous le même jeton refusé ; W2 refusée pour une facture due, un devis en cours, un brouillon, avec son message ; W2 et L1 refusés à un administrateur ; ligne au journal d'audit sans la donnée effacée ; N8, N9, N12e menant à la liste et non à une création ; N12a, N12d et N12e sur N26.1 et E19.5 montrés.
- Isolation : deux sociétés, deux établissements par société, deux vendeurs : aucun chiffre, nom, nombre ni entrée d'un autre établissement ou d'une autre société ; uuid d'un autre établissement dans la route : « Page introuvable. » ; préférence d'un compte invisible à un autre, et d'un écran à l'autre (`ecran` 'societe' et 'etablissement') ; W2 avec l'uuid d'une fiche d'un autre établissement : refusée sans rien écrire ; compte d'un cabinet lié et expert-comptable déclaré : route refusée ; clients d'un cabinet : le cabinet ne voit rien du client.
- Concurrence (groupe `concurrence`) : deux ventes du même jour et du même vendeur en même temps, le total vaut leur somme ; W1 deux fois en même temps, une seule ligne ; W2 en même temps qu'un document pour la même fiche, refusée ou faite avant, jamais les deux ; W2 deux fois en même temps, une seule anonymisation.
- Navigateur (`tests/Browser`) : chaque bouton de chaque écran de l'annexe, et chaque geste A8 : filtres d'urgence, bulles, type, période, comparaison, ajout, montée, descente, retrait d'une carte, clic sur une barre, « Voir les chiffres », écart par mois ou sur 12 mois, sans appel au serveur ; N4.6 : « Tout cocher », compteur, anonymisation, fenêtre vide ; menu en petit écran ; clavier ; clair et sombre.
- L91 : une table d'essai inscrite au registre : écriture dans la transaction du geste, annulation qui n'écrit rien, deux gestes du même jour additionnés ; vérification : aucun écart, puis un total changé hors de PILIQI trouvé, refait sous verrou et revérifié, l'établissement voisin intact ; reprise qui échoue : « Contrôle échoué », refaite la nuit suivante ; geste à 23:59 et à 00:00, Antilles le soir ; isolation : la vérification d'un établissement ne lit rien d'un autre ni d'une autre société ; concurrence : deux gestes de même clé en même temps, somme des deux.
- L92 : tuile inchangée par une recherche ou un filtre ; onglet, pied et total changés ; période vide ; 25, 26 et 50 lignes ; ligne d'un autre établissement ou d'une autre société jamais comptée ; compte par la base, aucune ligne chargée (compte des requêtes) ; navigateur : chaque geste des listes de L04, L11, L12 et du journal d'audit, aucun appel au serveur pour un geste d'affichage.

## 8. Lot

- L91 (avant L92, après L12) : le contrat `TableDeTotaux` (table d'établissement, ou de la société pour les exceptions de `vitesse-et-tables-de-totaux.md:18`), son écriture `INSERT … ON CONFLICT … DO UPDATE` qui ajoute, dans la transaction du geste, depuis les montants enregistrés ; la lecture d'une période qui additionne les jours ; le registre `RegistreDesTotaux` (documents sources et requête qui recompte, de chaque table) ; `app:verifier-totaux`, chaque nuit hors de 2 h à 3 h (Paris), une portée à la fois, filtrée par établissement (et par société) : recompte, refait sous verrou un total en écart sans recalculer de TVA, revérifie, message de 30 jours, « Contrôle échoué » et reprise chaque nuit, journal du système (`vitesse-et-tables-de-totaux.md:19`, qui l'emporte sur `cahier/5`, point ouvert 16) ; `app:verifier-isolation` reconnaît chaque table du registre. Dépend de L02, L03, L05, L08.
- L92 (après L91) : le composant de liste (tuiles qui suivent la période, onglet actif, pied « de 1 à 25 sur N », total ; une tuile n'est choisie que si rien d'autre ne filtre), le compte par la base sur les index de la liste, une requête par compteur, jamais en chargeant les lignes ; codé sur les listes de L04, L11, L12 et le journal d'audit ; chaque lot suivant le pose sur ses listes (`ecrans.md`, « Compteurs d'une liste »). Dépend de L06, L91.
- L29 (avec societe/tableau-de-bord) : la page, ses blocs, l'assemblage de l'« À faire » et ses filtres, les entrées des lots déjà faits, les chiffres clés et les graphiques sur les tables de totaux déjà là, W1. Dépend de L19, L24, L25, L27, de L90 (garde commune des fonctions), de L91, de L92. Ordre : … L12, L91, L92, L13 … L28, L29, L30 ….
- Arrivent avec le lot de leur source, ses tests compris : chiffre clé et graphique de la TVA avec L35 (`TvaDeLaPeriode`) ; N4.6 et W2 avec L80 ; N15.5 avec L52 ; N7.5 en L29 (point ouvert 13) ; les autres entrées avec le lot que donne le tableau des entrées de l'annexe données.
- Fait : CI verte.

## 9. Points ouverts

Chaque point garde son option a, appliquée en attendant l'éditeur.

1. Maquette E11.1 : une seule carte de graphique, sans les quatre chiffres clés, les filtres, « Ajouter un graphique », « Monter », « Descendre », la croix ni les dix-neuf graphiques (`tableau-de-bord.md:69`–`83`). Option a : coder selon la règle ; image de ce bloc à faire accepter (protocole, point 8).
2. `cahier/5`, L29 : « changer la période ou l'établissement : appel au serveur ». Option a : la règle (`tableau-de-bord.md:87`, `ecrans.md:28`) : tout dans le navigateur ; les tests la suivent.
3. Cibles de la maquette contraires à `tableau-de-bord.md:19` (« Toutes les factures » vers « Créer Facture », « Voir » des avoirs vers « Nouvel avoir », « Voir les chiffres » d'E23.9 vers N9.8 « Chiffres détaillés d'un graphique », `images-module-24/N9.8-chiffres-detailles-graphique-tableau-bord.html`, de societe/tableau-de-bord). Option a : le geste (N8, N9, N12e, A4).
4. E22.9 : carte « Jeton [nom] » d'une API refusée. Option a : ne se code pas (`api-et-webhooks.md`), geste N12o sans effet.
5. TVA dans les graphiques : `abonnements-formules.md:44` la cache sans « TVA en temps réel », `:24` met les graphiques dans « Chiffres clés ». Option a : chiffre clé et graphique de la TVA avec les deux fonctions ; (b) avec « Chiffres clés » seule.
6. Établissement d'un cabinet : `abonnements-formules.md:31` interdit de lui cacher ce qui lui sert tant que la page de son abonnement ne dit pas ce qu'il prend. Option a : chiffres clés et graphiques montrés sans « Chiffres clés », limités à ses factures, avoirs et paiements (`cabinets.md:102`), au propriétaire et au membre coché ; reste à la page de l'abonnement du cabinet de dire ce qu'il prend.
7. N4.6 « Garder » : aucune règle ni colonne de `clients`. Option a : bouton non codé jusqu'à une règle de `catalogue.md` ; proposition : colonne datée tenue par etablissement/clients, avec jeton et journal d'audit.
8. E12.6 : « Voir » d'un dépôt-vente mène à E12.4, page de la société, que le panneau n'ouvre pas (`ecrans.md:73`). Option a : le dépôt dans le livre de police de l'établissement (`livre-de-police-et-occasion.md:87`).
9. « État des caisses », « N caisses encore ouvertes » : aucune table ne dit qu'une caisse personnelle est ouverte. Option a : ouverte quand le vendeur a une vente ou un encaissement du jour après son dernier relevé (`totaux_encaissements_jour`, `clotures_caisse_personnelles`) ; à confirmer avec etablissement/les-caisses.
10. Index à demander : liste et prédicats proposés, non essayés sur une base, dans `tableau-de-bord.donnees.md`, « Index à demander ». Option a : chaque partie propriétaire les crée dans son lot ; jusque-là l'entrée ne se code pas.
11. « Déconnexion » dessinée parmi les raccourcis sur 23 écrans. Option a : dans le menu du compte seulement (`ecrans.md:79`, F11.1).
12. `vitesse-et-tables-de-totaux.md:89` : « aucun écran d'un établissement ne lit l'abonnement ». Option a : la garde commune n'est pas une lecture de l'abonnement ; l'écran n'appelle qu'elle.
13. Lot de « Preuves et visas à suivre » : `cahier/5` ne le nomme pas. Option a : les preuves naissent en L21 (etablissement/factures), avant L29 : N7.5 et son entrée se codent en L29.
14. N26.1 : « Ventes du jour », panier moyen, « Caisses », « Nouveau devis » dans l'établissement d'un cabinet. Option a : « Honoraires », sans caisse ni devis (`tableau-de-bord.md:27`, `cabinets.md:99`).
15. Carte « Cette année » sans comparaison. Option a : comparée à l'année précédente au même jour (`tableau-de-bord.md:29`).
16. `cahier/5`, L91 : « sans jamais corriger le total en silence ». Option a : la règle refait le total la nuit, sous verrou, avec le message de 30 jours (`vitesse-et-tables-de-totaux.md:19`).
17. `paths` qui recoupent : `app/Domain/TableauDeBord/**` ceux de societe/tableau-de-bord ; le composant de L92 sous `app/Filament/Concerns/**`, à commun/coquille-des-ecrans ; `RegistreDesTotaux`, que la fiche d'etablissement/factures donne à son écrivain. Option a : les `paths` actuels restent ; au prochain découpage, ce fichier ne garde que ses noms (`*Etablissement*`, `TableDeTotaux`, `RegistreDesTotaux`, `VerifierTotaux`, `CompteursDesListes`) ; (b) L92 à commun/coquille-des-ecrans.
18. Le relevé omet 373 gestes dessinés, rangés dans l'annexe. Option a : les ajouter au relevé au prochain passage de `outils/donnees_ecrans.py`.
19. Compte Stripe à reconnecter : la règle le met dans l'établissement ou dans l'espace de la société (`tableau-de-bord.md:58`) ; le propriétaire seul reconnecte, dans « Intégrations » de l'espace de la société (`integrations-et-paiement-en-ligne.md:23`, `:27`), que le panneau n'ouvre pas. Option a : à l'« À faire » de l'espace de la société seulement ; « Reconnecter » d'E23.9 ne se code pas.
20. E22.9 montre une demande d'une personne et « Ouvrir la fiche » (anonymisation) à un administrateur ; `tableau-de-bord.md:55` et `catalogue.md:33` les réservent au responsable (et au propriétaire). Option a : la règle.
21. Propriétaire sans « Je vends moi-même ici » : N9.8 (`images-module-09-exemples`) lui montre « Nouvelle facture », la page du propriétaire d'E11.1 « Émettre » et « Facturer » dans « À faire » ; `comptes-et-equipe.md:33` ne lui donne les gestes de vente qu'avec la case. Option a : la règle (et `tableau-de-bord.md:33`) ; ces entrées vont à son « À surveiller », avec « Voir ».
22. Graphiques « Achats » et « Meilleurs fournisseurs » d'un établissement sans « Revente d'articles », où la base refuse tout achat (`activites-et-limites.md:44`) : la règle ne cache que le chiffre clé (`tableau-de-bord.md:71`) et l'écart (`:81`). Option a : proposés, à zéro, comme le dit la règle ; (b) ne pas les proposer.
23. TVA dans le panneau d'une société à plusieurs établissements : la CA3, la période et le report sont de toute la société (`tableau-de-bord.md:72`, `:85`). Option a : estimation des seuls documents de l'établissement, dite « estimation », sans période, report ni CA3 ; société à un seul établissement : la règle entière ; `TvaDeLaPeriode` filtrée par établissement, à demander à societe/tva.
24. Trace d'une reprise des totaux (message de 30 jours, « Contrôle échoué ») : aucune table ne la garde (`etablissement/factures` la laisse ouverte). Option a : une table d'établissement tenue par L91 (établissement, table, jour, écart, refaite le, échec), lue par (etablissement_id, refaite_le), à ajouter au découpage ; message et état ne se codent qu'avec elle.
25. Fin de l'exercice en cours (bornes de la période « Exercice ») : aucune table de `cahier/2` ne garde la date de `caisse-et-clotures.md:95`, `societes.mois_fin_exercice` ne suffisant pas (`tableau-de-bord.md:76`). Option a : lue par la fonction d'etablissement/clotures-de-caisse qui la tient, à créer avec sa table ; sans elle, pas de choix « Exercice ».
26. C21b.1 montre « la fiche s'anonymisera une fois sa facture due réglée » avant le règlement ; la règle ne crée l'entrée qu'« une fois la facture réglée » (`tableau-de-bord.md:57`). Option a : la règle.
27. Sources sans table connue : taxe de séjour (etablissement/taxe-de-sejour), attestations d'assurance (attestations-d-assurance), dépôts de garantie (contrats-de-location), modèles répétés (factures), dépôts-vente échus (livre-de-police), aucune dans `cahier/2` ni dans le découpage. Option a : chaque entrée vient avec la table de sa partie ; jusque-là elle ne se code pas.
28. Factures reçues à traiter dans l'établissement d'un cabinet : `cabinets.md:101` et `ecrans.md:101` lui gardent l'onglet « Reçues », `cabinets.md:102` dit que son tableau de bord ne compte que factures, avoirs et paiements ; N26.1 n'en dessine pas. Option a : l'entrée se montre, à qui voit ses factures reçues, `:102` ne visant que ce qui se compte ; (b) jamais dans son tableau de bord.

---
paths:
  - "app/Domain/TableauDeBord/**"
  - "app/Filament/App/**/*{TableauDeBord,Widget,AFaire}*"
  - "app/Policies/*{TableauDeBord,Widget,AFaire}*"
  - "tests/**/*{TableauDeBord,Widget,AFaire}*"
  - "app/Filament/App/**/Widgets/**"
  - "app/Domain/Facturation/**/*ChiffreDAffaires*"
---
# Tableau de bord de l'établissement · établissement

Page d'arrivée du panneau d'un établissement (route `/app/{uuid}`) : « Bonjour », raccourcis, « Aujourd'hui », chiffre d'affaires, « À faire » et « À surveiller », dernières ventes, factures à encaisser, stock à surveiller, avoirs non utilisés, puis, avec « Chiffres clés », quatre chiffres clés et dix-neuf graphiques ; tout chiffre se lit dans une table de totaux, jamais dans les documents. La partie n'a aucune table.

À lire aussi : `commun/a-faire.md` (règles de l'« À faire », des raccourcis et des blocs du haut, `tableau-de-bord.md:13`–`66`), `commun/vitesse-et-tables-de-totaux.md`, `commun/isolation.md`, `commun/developpement-et-securite.md`, `commun/ecrans-et-gestes.md`, `commun/emails-audit-et-fichiers.md`, `commun/conservation.md`, `commun/outillage.md`, `commun/organisation.md`. Annexes : `tableau-de-bord.ecrans.md` (chaque bouton de chaque écran) et `tableau-de-bord.donnees.md` (section 4).

## 1. Boutons qui ouvrent la partie

| Bouton | Où | Qui le voit | Ce qu'il fait |
|---|---|---|---|
| « Tableau de bord » | menu du panneau de l'établissement | propriétaire, administrateur, responsable, vendeur, observateur de l'établissement ; dans l'établissement d'un cabinet, son propriétaire et le membre du cabinet qui y a une autorisation (`ecrans.md:103`) | ouvre `/app/{uuid}` de l'établissement de la session ; une page sans entrée de menu ouverte de l'« À faire » garde « Tableau de bord » marquée (`ecrans.md:104`) |
| Nom de l'établissement en tête du menu | panneau de l'établissement | tout compte du panneau | mène à son tableau de bord (`ecrans.md:73`) |
| « Mes établissements » | menu du compte de l'espace de la société, et de l'espace du cabinet | chaque compte, pour les établissements de sa portée | ouvre le panneau choisi dans le même onglet, la session y passant ; aucun chemin ne ramène à la société, sauf « Déconnexion » puis une nouvelle connexion (`ecrans.md:78`, `:103`) |
| « Revenir au tableau de bord » | page d'erreur du serveur | tout compte en session | `ecrans.md:83` |

Un compte d'un cabinet lié et l'expert-comptable déclaré n'entrent jamais dans un établissement d'un client : sa route leur rend « Page introuvable. » (`tableau-de-bord.md:33`, `ecrans.md:71`–`73`).

## 2. Règles

<!-- RÈGLES -->

Les règles des blocs du haut, de l'« À faire » et de l'« À surveiller » (`tableau-de-bord.md:13`–`66`) sont dans `commun/a-faire.md` ; cette partie les applique telles quelles.

## 3. Écrans

### Écrans de la partie

25 écrans, 41 pages (détail, qui voit chaque page et ses états : `tableau-de-bord.ecrans.md`) :

- tableau de bord : E11.1 (responsable, propriétaire), E11.2 (vendeur), N6.15 (responsable), N9.8 (propriétaire qui ne vend pas), N7.5 (observateur, deux pages), N26.1 (établissement d'un cabinet), F11.1, F11.2, F11.3, F11.10, F12.14 ;
- états de l'« À faire » : C21b.1, E3.8, E4.1, E5.11, E7.9, E8.10 (chantiers, hébergement, location), E9.8, E12.6, E15.6, E19.5 (trois pages), E22.9 (administrateur de tous les établissements), E23.9 (propriétaire, responsable) ;
- pages ouvertes de l'« À faire », sans entrée de menu : N15.5 « Questions de votre comptable », N7.5 « Preuves et visas à suivre » (quatre groupes ; lecture seule d'une société suspendue, où les preuves se notent encore ; rien à suivre) ;
- fenêtre N4.6 « Fiches à anonymiser » (avec des fiches ; vide).

États de toute la page : premier jour sans vente (zéros, « Aucune vente aujourd'hui ») ; vendeur sans encaissement (pas de factures à encaisser) ; totaux refaits cette nuit (message de 30 jours, `vitesse-et-tables-de-totaux.md:19`) ; société en lecture seule (les liens s'ouvrent, chaque geste suit sa garde) ; sans « Chiffres clés » (aucun chiffre clé ni graphique).

### Blocs, qui les voit et d'où ils se lisent

| Bloc | Montré à | Fonction | Lu dans (partie) | Lecture permise |
|---|---|---|---|---|
| « Bonjour » et rôle | tout compte | forfait | affectation du compte | `tableau-de-bord.md:16` |
| Raccourcis « Caisse », « Nouvelle facture », « Nouveau devis », « Facture d'achat » | chacun selon la garde de son geste | forfait | aucune lecture | `tableau-de-bord.md:26` |
| « Aujourd'hui » | qui voit les factures ; pour qui ne voit que les siennes, ses ventes, ses encaissements et « Ma caisse » | forfait | `totaux_ventes_jour` (factures), `totaux_encaissements_jour` (paiements), relevés (les-caisses) | `tableau-de-bord.md:27`, `:28` ; `vitesse-et-tables-de-totaux.md:94` |
| « Honoraires » (établissement d'un cabinet, à la place) | qui y voit les factures | forfait du cabinet | mêmes tables, sans ticket, panier ni caisse | `tableau-de-bord.md:27` ; `cabinets.md:102` |
| Chiffre d'affaires ou « Mes ventes » : semaine, mois, année | qui voit les factures ; vendeur : les siennes | forfait | `totaux_ventes_jour` (factures) | `tableau-de-bord.md:29` |
| « À faire », « À surveiller » | chacun ce qu'il peut faire ; l'équipe pour propriétaire, responsables, administrateurs qui voient ces documents | forfait ; une entrée d'une fonction suit sa garde | source de chaque entrée (annexe données) | `tableau-de-bord.md:16`–`24` |
| Dernières ventes | qui voit les factures | forfait | `factures` (factures) | `tableau-de-bord.md:30` |
| Factures à encaisser | `tableau-de-bord.md:34`–`36` | forfait | `totaux_a_encaisser` (paiements) ; lignes : `factures` | `vitesse-et-tables-de-totaux.md:34` |
| Stock à surveiller | qui voit les achats | forfait | `produits` (produits) | `tableau-de-bord.md:31` |
| Avoirs non utilisés | qui voit les avoirs | forfait | `totaux_avoirs_ouverts` (avoirs) | `tableau-de-bord.md:65`, `:66` |
| Quatre chiffres clés, filtres, dix-neuf graphiques | propriétaire ; administrateur et responsable cochés « Tableau de bord : voir les graphiques » ; jamais vendeur, observateur, cabinet, expert-comptable déclaré | « Chiffres clés » | annexe données | `tableau-de-bord.md:84`, `:86` ; `isolation-espace-de-la-societe.md:60` |

Source de chaque chiffre clé et de chacun des dix-neuf graphiques, table de totaux et partie qui la tient : `tableau-de-bord.donnees.md`, « Chiffres clés et graphiques ».

### Fonction × bloc

| Fonction prise | Ce qui change sur ce tableau de bord |
|---|---|
| forfait seul | tous les blocs du haut, l'« À faire », le chiffre d'affaires de la semaine, du mois et de l'année (`tableau-de-bord.md:25`) ; aucun chiffre clé ni graphique |
| « Chiffres clés » | quatre chiffres clés, filtres, dix-neuf graphiques, marge brute, meilleurs produits (`abonnements-formules.md:24`) |
| « TVA en temps réel » | sans elle, la TVA du mois se cache (`abonnements-formules.md:44`) : chiffre clé et graphique de la TVA montrés seulement avec « Chiffres clés » et « TVA en temps réel » (point ouvert 5) |
| « Trésorerie », « Charges », « Comptabilité », « Stockage » | rien ici (pages de l'espace de la société) |
| « Votre comptable » | entrée « Questions de votre comptable » quand un cabinet lié pose une question |
| « Paiement par lien » | entrées du paiement par lien (`tableau-de-bord.md:58`) |
| « Devis en ligne » | rien de plus : le raccourci « Nouveau devis » est du forfait |

Chaque bloc soumis à une fonction appelle la garde commune de `societe/fonctions-et-options`, jamais une copie de sa condition (`abonnements-formules.md:55`).

### Rôle × bloc

| Compte | Raccourcis | Aujourd'hui, CA | À faire / À surveiller | Factures à encaisser | Stock, avoirs | Chiffres clés, graphiques |
|---|---|---|---|---|---|---|
| Propriétaire avec « Je vends moi-même ici » | selon ses gestes, « Caisse » compris | toute l'équipe | les siennes à faire, l'équipe à surveiller (`tableau-de-bord.md:33`) | toutes | oui | oui, TVA comprise |
| Propriétaire sans cette case | sans « Caisse » (N9.8) | toute l'équipe | l'équipe à surveiller | toutes | oui | oui, TVA comprise |
| Administrateur de tous les établissements | selon ses cases | toute l'équipe s'il voit tous les documents | selon ses cases | toutes s'il voit toute l'équipe | selon ses cases | si coché et s'il voit tous les documents comptés ; TVA comprise |
| Administrateur d'une sélection | selon ses cases | idem | selon ses cases | idem | selon ses cases | si coché et s'il voit tous les documents comptés ; jamais la TVA (`tableau-de-bord.md:85`) |
| Responsable | selon ses gestes | toute l'équipe | à faire et à surveiller | toutes | oui | si coché et s'il voit tous les documents comptés, sans TVA |
| Vendeur | selon ses gestes | « Mes ventes », ses encaissements, « Ma caisse » | ses entrées | les siennes s'il encaisse ; toutes avec « voir celles de toute l'équipe » | stock s'il voit les achats ; avoirs s'il les voit | jamais (`comptes-et-equipe.md:54`) |
| Observateur | aucun, sauf autorisations de vente cochées (`tableau-de-bord.md:13`) : alors selon ses gestes | oui, s'il voit les factures | aucune, sauf les gestes qui lui sont cochés | seulement s'il est autorisé à contre-passer (`tableau-de-bord.md:36`) | s'il les voit | jamais |
| Propriétaire ou membre autorisé d'un cabinet, dans son établissement | « Nouvelle facture » avec « Je facture moi-même ici » ou l'autorisation ; jamais « Caisse », « Nouveau devis », « Les caisses » | « Honoraires » | factures, avoirs, paiements | selon ses cases | sans stock | factures, avoirs, paiements seuls (`cabinets.md:102`) ; point ouvert 6 |

### Gestes : chaque bouton

Les 552 boutons du relevé et les 373 gestes dessinés hors du relevé sont nommés écran par écran dans `tableau-de-bord.ecrans.md`, sous le code de leur geste. Un bouton ne se montre que si le serveur accepterait son geste (`ecrans.md`, « Un bouton suit la garde de son geste »). Aucun geste de cette partie ne porte de jeton unique sauf W2 : la liste de `demandes-repetees.md` ne nomme ni une navigation ni une préférence.

| Geste | Boutons (relevé + hors relevé) | Ce qu'il fait | Droit | Écrit | Jeton | Journal d'audit |
|---|---|---|---|---|---|---|
| A1 | « (sans libellé) » 24 | voile du menu en petit écran : ferme le menu, sans serveur | aucun | rien | non | non |
| A2 | « En savoir plus : … » 48 | ouvre la bulle « i » au toucher, au clic, au clavier (`ecrans.md:68`), sans serveur | aucun | rien | non | non |
| A3 | « Tout », « Urgent », « En attente », « Pour information » 94 + 20 | filtre d'urgence, « Tout » par défaut, sans serveur ; à 0, désactivé (`tableau-de-bord.md:24`) | aucun | rien | non | non |
| A4 | « Voir les chiffres » 4 | tableau du graphique au centime, sur la page, sans serveur ni export (`tableau-de-bord.md:79`, `:87`, `:89`) ; la cible N9.8 de la maquette ne se code pas | voir les graphiques | rien | non | non |
| A5 | « Type du graphique » 0 + 4 | barres ou lignes, sans serveur, puis W1 | voir les graphiques | W1 | non | non |
| A6 | « Tout cocher » 1 | coche toutes les fiches de N4.6, sans serveur | anonymiser | rien | non | non |
| A7 | « Fermer » 1 | ferme la fenêtre N4.6 | aucun | rien | non | non |
| A9 | filtres de N7.5 0 + 10 | n'affichent qu'un groupe, « Tout » par défaut, sans serveur | voir la page | rien | non | non |
| A10 | case d'une fiche de N4.6 0 + 4 | coche ou décoche ; « N fiches cochées sur M » calculé sans serveur | anonymiser | rien | non | non |
| A8 | non dessinés | période, « Comparer avec l'année précédente », « Ajouter un graphique », « Monter », « Descendre », croix, clic sur une barre, affichage de l'écart des prix (mois ou 12 mois) : dans le navigateur, sur les totaux reçus à l'ouverture (`tableau-de-bord.md:74`–`83`, `:87`), puis W1 | voir les graphiques | W1 | non | non |
| L1 | « Ouvrir la fiche », « Voir » 3 | ouvre N4.6, qui lit les fiches de particuliers inactives depuis 3 ans (lecture seule) | anonymiser : propriétaire ou responsable de l'établissement (`catalogue.md:33`) | rien | non | non |
| W1 | aucun bouton à lui | retient en arrière-plan graphiques affichés, ordre, type, filtres, l'écran n'attendant pas (`tableau-de-bord.md:87`, `:88`) | voir les graphiques | `preferences_tableau_de_bord` (`reglages`, `ecran = 'etablissement'`), action de societe/tableau-de-bord | non | non |
| W2 | « Anonymiser les fiches cochées » 1 | anonymise chaque fiche cochée, relue dans l'établissement actif ; refusée, avec son message, pour une facture due, un devis en cours ou un brouillon (`catalogue.md:34`) | anonymiser | `clients` (`anonymise_le`, colonnes vidées), action de etablissement/clients | oui (`demandes-repetees.md:30`) | oui, sans les données effacées (`catalogue.md:33`) |
| W3 | « Garder » 1 | sortirait la fiche de la liste pour un an (note de la maquette) | anonymiser | aucune colonne : point ouvert 7 | — | — |
| N1 | « Déconnexion » 23 | mène à C1 (acces/connexion), qui ferme la session ; dans le menu du compte, jamais parmi les raccourcis (`ecrans.md:79`, F11.1) | tout compte | session, par acces/connexion | non | celui de acces/connexion |
| N2 | « Caisse » 15 + 6 | mène à E5.10 (etablissement/caisse) | vendre à la caisse ; jamais dans un cabinet (`cabinets.md:99`) | rien | non | non |
| N3 | « Nouvelle facture » 16 + 6 | mène à E6.9 « Créer Facture » (etablissement/factures) | créer une facture | rien | non | non |
| N4 | « Nouveau devis » 14 + 12 | mène à E7.3 « Créer Devis » (etablissement/devis) | créer un devis ; jamais dans un cabinet | rien | non | non |
| N5 | « Facture d'achat » 15 + 8 | mène à E4.11 (etablissement/factures-d-achat) | saisir un achat | rien | non | non |
| N6 | « Les caisses », « Ma caisse », « Fermer ma caisse » 24 + 7 | mène à E6.6 (etablissement/les-caisses), où « Fermer ma caisse » se fait | voir les relevés de l'équipe, ou tenir une caisse (`caisse-et-clotures.md:84`) | rien | non | non |
| N7 | numéro d'un ticket ou d'une facture, ligne de N7.5 33 + 221 | mène à la fiche du document ou du bordereau (etablissement/factures ; fiche d'un ticket N6.3 d'etablissement/caisse) | voir ce document | rien | non | non |
| N8 | « Toutes les factures » 22 + 3 | mène à la liste E6.2 (etablissement/factures), jamais à « Créer Facture » | voir les factures | rien | non | non |
| N9 | « Voir les factures à encaisser » 17 + 6 | mène à E6.2 filtrée sur les factures à encaisser | voir ces factures | rien | non | non |
| N10 | « Produits en stock bas », nom d'un produit 28 + 32 | mène à E5.1 filtrée « stock bas », ou à la fiche E5.2 (etablissement/produits) | voir les achats | rien | non | non |
| N11 | « Voir les avoirs » 1 + 3 | mène à E6.4 filtrée « non utilisés » (etablissement/avoirs) | voir les avoirs | rien | non | non |
| N12a à N12n | « Voir », « Voir les retenues », « Ouvrir la demande » 118 + 17 | la fiche quand il n'y a qu'un document, sinon la liste filtrée exacte (`tableau-de-bord.md:19`) : a factures (E6.2), b devis (E7.1), c factures d'achat (E5.4, onglet « Reçues »), d produits et stock (E5.1, E19.1), e avoirs (E6.4, jamais « Nouvel avoir »), f caisses (E6.6, les-caisses), g retenues (N8.6, retenues-a-encaisser), h taxe de séjour (N8.1, taxe-de-sejour), i attestation (N8.10, attestations-d-assurance), j contrats (N8.7, contrats-de-location), k N15.5 (cette partie), l N7.5 (cette partie), m dépôt-vente (point ouvert 8), n N21.1 (societe/donnees-personnelles) | voir ce que l'entrée montre | rien | non | non |
| N12o | « Ouvrir le jeton » 0 + 1 | carte d'un jeton d'API : ne se code pas (`api-et-webhooks.md`) | — | — | — | — |
| N13 | « Émettre », « Facturer », « Valider », « Compter », « Répondre », et hors relevé « Reprendre », « Relancer », « Noter », « Reconnecter » 12 + 13 | mène à l'écran du geste, qui le fait avec sa garde, son jeton et son journal : brouillon de facture (factures), transformation du devis (factures), facture d'achat ou facture reçue (factures-d-achat), fiche de comptage N19.2 (produits), réponse N15.5 (factures-d-achat), brouillon repris, relance (relances), remboursement à noter (paiement-en-ligne), compte à reconnecter (point ouvert 19) | la garde du geste visé | rien ici | non ici | non ici |
| N14 | « Les caisses », « Nouveau devis », « Voir » en « hors » 4 | dans l'établissement d'un cabinet : jamais montrés (`cabinets.md:99`) | — | — | — | — |
| X | 33 boutons de pages E12.6 d'etablissement/caisse (13), factures (10), factures-d-achat (6), produits (4) | décrits dans leur partie | — | — | — | — |

## 4. Données

Toutes les tables, colonnes, lectures permises, index et sources des entrées de l'« À faire » : `tableau-de-bord.donnees.md`.

### Tables de la partie

Aucune : la partie ne crée ni ne change aucune table, aucune migration, aucun modèle.

### Tables d'autres parties

Lues : neuf tables de totaux et `TvaDeLaPeriode`, puis `factures`, `produits`, `clients`, `fournisseurs`, `lignes_achat`, `clotures_caisse_personnelles`, `preferences_tableau_de_bord`, `fonctions_societe` (par la garde), `affectations`, `questions_pieces`, `preuves_operation`, `bordereaux_detaxe`, `demandes_personnes`, `regimes_tva_societe`, chacune par le lecteur de sa partie. Écrites : `preferences_tableau_de_bord` par l'action de societe/tableau-de-bord (W1) ; `clients` par l'action d'etablissement/clients (W2).

### Champs des écrans

Chaque donnée affichée, sa source et son index ou son calcul : `tableau-de-bord.donnees.md`, « Champs des écrans ». Les compteurs des filtres d'urgence filtrent dans le navigateur ce qui est chargé (`tableau-de-bord.md:32`).

## 5. Droits

- Route : un compte affecté à l'établissement de la session, ou, dans celui d'un cabinet, le membre qui y a une autorisation ; l'établissement d'un autre, de la portée ou non, ou absent : « Page introuvable. », sans rien de l'établissement demandé (`ecrans.md:73`) ; compte d'un cabinet lié, expert-comptable déclaré : « Page introuvable. ».
- Chaque bloc suit la garde de ce qu'il montre (tableau « Rôle × bloc ») ; chaque bouton, la garde de son geste, décidée par la fonction de l'écran que le test appelle, jamais une copie de la condition.
- Graphiques et chiffres clés : fonction « Chiffres clés » prise, et propriétaire, ou administrateur ou responsable à qui le propriétaire a coché « Tableau de bord : voir les graphiques » (`comptes-et-equipe.md:50`, `:56`), qui voit tous les documents que le graphique compte, sinon il ne se montre pas (`tableau-de-bord.md:84`) ; la base refuse cette case à un vendeur ou un observateur (`comptes-et-equipe.md:54`). TVA : propriétaire et administrateur de tous les établissements seulement, rien hors des territoires de la TVA, en franchise ou avant le choix du régime (`tableau-de-bord.md:72`, `:85`).
- Activité : les entrées d'« Hébergement », « Chantiers », « Location », « Objets d'occasion », « Revente d'articles » ne paraissent que si l'établissement l'a cochée ; l'établissement d'un cabinet ne montre ni caisse, ni devis, ni stock (`cabinets.md:99`–`102`).
- Rien ne laisse deviner un autre établissement ou une autre société : ni nom, ni nombre ; une ligne se désigne par son uuid.

## 6. Code existant repris

D'après `cahier/8` (39 fichiers cités par L29) :

- garder : `TypeDeGraphique`, `PreferencesDuTableauDeBord`, `PreferencesDesGraphiques`, `CarteDuTableauDeBord`, `DessinDeLEcartDesPrixDAchat`, `EcartDesPrixDAchat`, `SvgDeLEcartDesPrixDAchat`, `TextesDeLEcartDesPrixDAchat`, `UrgenceAFaire`, `Widgets/.gitkeep`, et leurs tests unitaires (`EcartDesPrixDAchat*`, `DessinDeLEcartDesPrixDAchatTest`, `EcritureDesEcartsTest`, `PeriodeDuTableauDeBordTest`, `SvgDeLEcartDesPrixDAchatTest`) ;
- reçus de L01 déjà renommés : `ChosesAFaireDeLEtablissement`, `ChiffreDAffaires`, services `*DuTableauDeBord` (achats, charges, chiffres, factures, paiements, séries, stock, ventes) : à adapter pour lire les tables de totaux par leur lecteur (L91), jamais les documents ;
- adapter : `AFaireApercu`, `BienvenueApercu`, `FacturesApercu`, `GraphiquesDuMagasin` devenu `GraphiquesDeLEtablissement`, `GrilleDesGraphiques`, `EcranDuTableauDeBord` (vues du cabinet et de l'expert-comptable retirées), `PerimetreDesGraphiques` (retire `delExpertComptable` et `voitLesGraphiquesDuClient`), `CalculDesSeries` et `EcritureDesEcarts` (centimes), `QuiVoitLesGraphiquesTest`, tests en navigateur `EcartDesPrixDAchatTest` et `GraphiquesDuTableauDeBordTest`, `graphiques.css`, `bienvenue-apercu.blade.php` ; la migration de `preferences_tableau_de_bord` va à societe/tableau-de-bord ;
- retirer (déplacés dans `retires/`, jamais effacés) : `GraphiquesDuClient.php`, `graphiques-du-client.blade.php` (`cabinets.md`).

## 7. Tests

Aucun test ne se lance sur la machine ; la CI les passe tous (protocole, point 3).

- Blocs, cas permis : chaque bloc pour chaque compte du tableau « Rôle × bloc », sur un établissement avec données ; vendeur : « Mes ventes » et seulement ses ventes, ses encaissements, « Ma caisse » ; propriétaire sans « Je vends moi-même ici » : ventes à surveiller seulement, pas de « Caisse » ; établissement d'un cabinet : « Honoraires », factures en retard, sans ticket, panier, caisse, devis ni stock.
- Blocs, cas refusés : chiffres clés et graphiques absents sans « Chiffres clés » ; absents pour un vendeur, un observateur, un administrateur ou un responsable non coché, et pour un administrateur coché sans « voir toute l'équipe » ; la base refuse la case pour un vendeur ou un observateur ; TVA absente pour l'administrateur d'une sélection et le responsable, hors des territoires de la TVA, en franchise, avant le choix du régime, et sans « TVA en temps réel » ; achats et écart des prix absents sans « Revente d'articles » ; écart absent pour qui ne voit pas les achats ; meilleurs clients sans nom pour qui ne voit pas les fiches clients.
- Garde commune : chaque bloc avec chaque fonction prise et non prise, et à la limite d'une période (dernier jour pris, premier jour retiré).
- Limites des montants : CA de la semaine depuis lundi, mois depuis le 1er, année depuis le 1er janvier ; écart au même jour (le 31 devient le dernier jour d'un mois plus court, le 29/02 le 28/02) ; jour au calendrier du territoire : vente à 23:59 et à 00:00, en métropole et aux Antilles ; avoirs déduits, débours, taxe de séjour et dépôts de garantie exclus ; « Remboursé » à part, jamais déduit ; avoir remboursé compté pour ce qui en reste ; retenue de garantie non échue à part, jamais en retard ; facture échue la veille en retard, échue le jour non ; panier moyen arrondi une fois ; tout en centimes.
- Totaux : chaque chiffre égal à la somme des documents du jeu de données ; aucune requête sur `factures`, `lignes_facture` ou `paiements` pour un total (compte des requêtes) ; seul l'écart des prix lit des lignes, par son index ; message des totaux refaits montré 30 jours, plus au 31e.
- Entrées de l'« À faire » : chaque entrée de l'annexe pour chaque compte qui la voit et un qui ne la voit pas ; « À faire » et « À surveiller » séparés ; tri par urgence puis date ; gris de ce qui se fera seul ; un clic mène à la fiche pour un document, à la liste filtrée exacte pour plusieurs ; inventaire : 11 mois moins un jour sans entrée, 11 mois en attente, 12 mois urgent ; devis envoyé à 8 jours puis 7 jours de sa fin ; attestation à 31 puis 30 jours ; régime à choisir seulement dans un territoire de la TVA, jamais en lecture seule ; fiche inactive depuis 3 ans moins un jour, puis 3 ans ; preuve d'export au 30e jour en orange, au 31e en rouge ; déclaration de l'acquéreur le 10, en retard le 11 ; visa le dernier jour du troisième mois, puis sortie de l'« À faire » le lendemain ; question du comptable à sa date attendue, « Urgent » le lendemain ; demande d'une personne à son échéance, en rouge le lendemain.
- N15.5 : un compte ne voit que les questions des pièces qu'il voit ; après la fin du lien, la question reste lisible, sans « Répondre ». N7.5 : société suspendue, les preuves et les visas se notent encore.
- Gestes : chaque geste du catalogue ; A1 à A8 sans aucune requête ; W1 en arrière-plan, l'écran n'attendant pas ; valeur inconnue refusée, défaut repris à la lecture ; aucune route ni bouton d'export d'un graphique (liste des routes) ; W2 avec un jeton : renvoi du même jeton sans double effet, autre contenu sous le même jeton refusé ; W2 refusée pour une facture due, un devis en cours, un brouillon, avec son message ; ligne au journal d'audit sans la donnée effacée ; N8, N9, N12e menant à la liste et non à une création.
- Isolation : deux sociétés, deux établissements par société, deux vendeurs : aucun chiffre, nom, nombre ni entrée d'un autre établissement ou d'une autre société ; uuid d'un autre établissement dans la route : « Page introuvable. » ; préférence d'un compte invisible à un autre, et d'un écran à l'autre (`ecran` 'societe' et 'etablissement') ; W2 avec l'uuid d'une fiche d'un autre établissement : refusée sans rien écrire ; compte d'un cabinet lié et expert-comptable déclaré : route refusée ; clients d'un cabinet : le cabinet ne voit rien du client.
- Concurrence (groupe `concurrence`) : deux ventes du même jour et du même vendeur en même temps, le total vaut leur somme ; W1 deux fois en même temps, une seule ligne ; W2 en même temps qu'un document pour la même fiche, refusée ou faite avant, jamais les deux ; W2 deux fois en même temps, une seule anonymisation.
- Navigateur (`tests/Browser`) : chaque bouton de chaque écran de l'annexe, et chaque geste A8 : filtres d'urgence, bulles, type, période, comparaison, ajout, montée, descente, retrait d'une carte, clic sur une barre, « Voir les chiffres », écart par mois ou sur 12 mois, sans appel au serveur ; N4.6 : « Tout cocher », compteur « N fiches cochées sur M », anonymisation, fenêtre vide ; menu en petit écran ; lecture au clavier ; clair et sombre.

## 8. Lot

- L29 (avec societe/tableau-de-bord) : la page, ses blocs, l'assemblage de l'« À faire » et ses filtres, les entrées des lots déjà faits, les chiffres clés et les graphiques sur les tables de totaux déjà là, W1. Dépend de L19, L24, L25, L27, de L90 (garde commune des fonctions), de L91 (contrat `TableDeTotaux`, `RegistreDesTotaux`, `app:verifier-totaux`) et de L92 (compteurs). Ordre : … L12, L91, L92, L13 … L28, L29, L30 ….
- Arrivent avec le lot de leur source, ses tests compris : chiffre clé et graphique de la TVA avec L35 (`TvaDeLaPeriode`) ; N4.6 et W2 avec L80 ; N15.5 avec L52 ; N7.5 avec le lot des preuves (point ouvert 13) ; les autres entrées avec L31, L32, L33, L39, L41, L44, L78, L82, L98 (annexe données).
- Fait : CI verte.

## 9. Points ouverts

1. Maquette E11.1 : une seule carte de graphique, sans les quatre chiffres clés, les filtres, « Ajouter un graphique », « Monter », « Descendre », la croix ni les dix-neuf graphiques que demande `tableau-de-bord.md:69`–`83`. Recommandation : coder selon la règle ; l'image de ce bloc dans un établissement est à faire accepter par l'éditeur (protocole, point 8).
2. `cahier/5`, L29 : « changer la période ou l'établissement : appel au serveur ». La règle l'emporte : tout se fait dans le navigateur, sur les totaux reçus à l'ouverture (`tableau-de-bord.md:87`, `ecrans.md:28`) ; les tests suivent la règle.
3. Cibles de la maquette qui contredisent `tableau-de-bord.md:19` : « Toutes les factures » et « Voir les factures à encaisser » vers « Créer Facture » ou un ticket, « Voir » des avoirs vers « Nouvel avoir », « Voir les chiffres » vers N9.8 de l'espace de la société. Le code suit la règle (geste N8, N9, N12e, A4).
4. E22.9 : carte « Jeton [nom] » d'une API refusée (`api-et-webhooks.md`) : ne se code pas.
5. TVA dans les graphiques : `abonnements-formules.md:44` cache la TVA du mois sans « TVA en temps réel », `:24` met les graphiques dans « Chiffres clés ». Recommandation (a) : chiffre clé et graphique de la TVA seulement avec les deux fonctions ; (b) avec « Chiffres clés » seule. À trancher par l'éditeur.
6. Établissement d'un cabinet : ses graphiques ne comptent que ses factures, avoirs et paiements (`cabinets.md:102`). Recommandation : les montrer selon cette règle, par la garde commune ; reste à décider comment l'abonnement du cabinet porte « Chiffres clés ».
7. N4.6 « Garder » : la maquette dit « sort la fiche de la liste pour un an », aucune règle ni colonne de `clients` ne le porte, et le geste n'est pas dans la liste des jetons. Recommandation : une colonne datée tenue par l'action d'etablissement/clients, avec jeton et journal d'audit ; à faire écrire dans `catalogue.md` par l'éditeur avant le code.
8. E12.6 : « Voir » d'un dépôt-vente mène à E12.4, page de l'espace de la société, que le panneau d'un établissement n'ouvre pas (`ecrans.md:73`). Recommandation : le dépôt dans le livre de police de l'établissement (« Régler le déposant », « Prolonger », « Rendre l'objet », `livre-de-police-et-occasion.md:87`).
9. « État des caisses » (`tableau-de-bord.md:27`, « les caisses ouvertes » de `vitesse-et-tables-de-totaux.md:94`) : aucune table ne dit qu'une caisse personnelle est ouverte. Recommandation : ouverte quand le vendeur a une vente ou un encaissement du jour après son dernier relevé, lu dans `totaux_encaissements_jour` et `clotures_caisse_personnelles` ; à confirmer avec etablissement/les-caisses.
10. Index à demander, absents de `cahier/2` : `produits`, partiel stock ≤ seuil des produits suivis ; `factures`, (etablissement_id, emise_le) avec et sans vendeur, et partiel restant dû par échéance ; `devis`, partiels des envoyés et des acceptés ; `lignes_achat`, par établissement, jour de validation et produit. Les fiches de `totaux_*` (sauf `totaux_ajustements_stock_jour`) manquent aussi à `cahier/2` : leurs unicités ci-dessus sont celles de leur clé dans la règle.
11. « Déconnexion » dessinée parmi les raccourcis sur 23 écrans : elle va au menu du compte (`ecrans.md:79`, F11.1).
12. `vitesse-et-tables-de-totaux.md:89` : « aucun écran d'un établissement ne lit l'abonnement ». Recommandation : la garde commune des fonctions (`abonnements-formules.md:55`) n'est pas une lecture de l'abonnement ; l'écran n'appelle qu'elle.
13. Lot qui ajoute « Preuves et visas à suivre » : `cahier/5` ne le nomme pas.
14. Maquette N26.1 : « Ventes du jour », panier moyen, « Caisses » et « Nouveau devis » dans l'établissement d'un cabinet ; la règle dit « Honoraires », sans caisse ni devis (`tableau-de-bord.md:27`, `cabinets.md:99`).
15. Carte « Cette année » de la maquette sans comparaison ; la règle la compare à l'année précédente au même jour (`tableau-de-bord.md:29`).
16. `cahier/5`, L91 : « sans jamais corriger le total en silence » ; la règle refait le total la nuit, sous verrou, avec le message de 30 jours (`vitesse-et-tables-de-totaux.md:19`). La règle l'emporte.
17. Les `paths` recoupent ceux de societe/tableau-de-bord (même lot L29, mêmes services) : chaque fichier ne doit appartenir qu'à une partie.
18. Le relevé omet 373 gestes dessinés (raccourcis de E11.2, « Reprendre », « Relancer », « Noter », « Reconnecter », filtres de N7.5, cases de N4.6, numéros de documents) : rangés dans l'annexe, à ajouter au relevé.
19. E23.9 : « compte à reconnecter » mène à « Intégrations » de l'espace de la société, où le propriétaire seul reconnecte (`integrations-et-paiement-en-ligne.md:27`) et que le panneau n'ouvre pas (`ecrans.md:73`). Recommandation : cette entrée reste à l'« À faire » de l'espace de la société, jamais dans l'établissement ; de même vérifier que N21.1 s'ouvre dans le panneau.
20. E22.9 montre une demande d'une personne à un administrateur ; `tableau-de-bord.md:55` la réserve, dans un établissement, au responsable. Le code suit la règle.

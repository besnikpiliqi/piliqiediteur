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

Page d'arrivée du panneau d'un établissement (route `/app/{uuid}`) : « Bonjour », raccourcis, « Aujourd'hui », chiffre d'affaires, « À faire » et « À surveiller », dernières ventes, factures et retenues à encaisser, stock à surveiller, avoirs non utilisés, puis, avec « Chiffres clés », quatre chiffres clés et dix-neuf graphiques ; tout chiffre se lit dans une table de totaux, jamais dans les documents. La partie n'a aucune table dans le découpage ; elle tient aussi le socle des tables de totaux (L91) et les compteurs des listes (L92), que le découpage lui donne.

À lire aussi : `commun/a-faire.md` (règles de l'« À faire », des raccourcis et des blocs du haut, `tableau-de-bord.md:13`–`66`), `commun/vitesse-et-tables-de-totaux.md`, `commun/isolation.md`, `commun/isolation-cabinets.md` (questions du comptable), `commun/isolation-espace-de-la-societe.md` (forme agrégée des chiffres, meilleurs clients), `commun/demandes-repetees.md` (jeton de W2), `commun/developpement-et-securite.md`, `commun/ecrans-et-gestes.md`, `commun/emails-audit-et-fichiers.md`, `commun/conservation.md`, `commun/outillage.md`, `commun/organisation.md`, `commun/fichiers-recus-et-place.md` (entrée des factures reçues à traiter), `commun/fonctions-de-la-societe.md` (garde commune des fonctions de chaque bloc), `commun/ce-que-voit-un-cabinet.md` (établissement d'un cabinet : « Honoraires », jamais de caisse).

Annexes : `tableau-de-bord.ecrans.md` (conventions, catalogue des gestes, écarts de la maquette, écrans C21b.1 à E23.9 et leurs boutons), `tableau-de-bord.ecrans-2.md` (écrans E3.8 à N9.8 et leurs boutons), `tableau-de-bord.donnees.md` (portée, blocs et leurs sources, fonction × bloc, rôle × bloc, chiffres clés et graphiques, tables lues), `tableau-de-bord.donnees-2.md` (entrées de l'« À faire », index à demander et essai SQL, champs des écrans) ; à côté, `tableau-de-bord.tables-proposees.json` (tables et colonnes qui manquent) et `tableau-de-bord.noms.tsv` (noms partagés, signature, lot, état).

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

25 écrans, 41 pages, chacune `en-cours/images-module-NN/<page>.html` avec son image `<page>-clair-1280.webp` à côté (dossier, pages, qui les voit, leurs états et leurs écarts de la maquette, écran par écran : `tableau-de-bord.ecrans.md` et `tableau-de-bord.ecrans-2.md`) :

- tableau de bord : E11.1 (responsable ; propriétaire sans « Je vends moi-même ici »), E11.2 (vendeur), N6.15 (responsable), N9.8 (`images-module-09-exemples`, propriétaire qui ne vend pas, « Chantiers »), N7.5 (observateur, deux pages), N26.1 (établissement d'un cabinet), F11.1, F11.2, F11.3, F11.10, F12.14 ;
- états de l'« À faire » : C21b.1, E3.8, E4.1, E5.11, E7.9, E8.10 (chantiers, hébergement, location), E9.8, E12.6, E15.6, E19.5 (trois pages), E22.9 (administrateur de tous les établissements), E23.9 (propriétaire, responsable) ;
- pages ouvertes de l'« À faire », sans entrée de menu : N15.5 « Questions de votre comptable », N7.5 « Preuves et visas à suivre » (quatre groupes ; lecture seule d'une société suspendue, où les preuves se notent encore ; rien à suivre) ;
- fenêtre N4.6 « Fiches à anonymiser » (avec des fiches ; vide).

États de toute la page : premier jour sans vente (zéros, « Aucune vente aujourd'hui ») ; vendeur sans encaissement (pas de factures à encaisser) ; totaux refaits cette nuit (message de 30 jours) ; reprise des totaux en échec : « Contrôle échoué : ces totaux sont en cours de correction. Vos documents et vos écritures ne sont pas touchés. », jusqu'à la reprise réussie (`vitesse-et-tables-de-totaux.md:19` ; trace : point ouvert 12) ; société en lecture seule (les liens s'ouvrent, chaque geste suit sa garde) ; sans « Chiffres clés » (aucun chiffre clé ni graphique, hors l'établissement d'un cabinet : point ouvert 2).

Chaque écart de la maquette (image contraire à une règle) est écrit dans l'annexe des écrans à côté de son geste ou de son écran : le code suit la règle et l'image est à refaire accepter (protocole, point 8).

### Blocs, fonctions et gestes

- Chaque bloc, qui le voit, sa fonction, sa source et sa lecture : `tableau-de-bord.donnees.md`, « Blocs » ; ce que change chaque fonction prise : même annexe, « Fonction × bloc ». Un bloc soumis à une fonction appelle la garde commune de `societe/fonctions-et-options`, jamais une copie de sa condition (`abonnements-formules.md:55`).
- Gestes (A affichage, L lecture, W écriture, N navigation, X bouton d'une autre partie) : `tableau-de-bord.ecrans.md`, « Catalogue des gestes » (ce que fait chacun, droit, écriture, jeton, journal d'audit), puis chaque bouton de chaque écran sous son geste, dans les deux annexes des écrans (552 du relevé, 373 dessinés hors du relevé). Un bouton ne se montre que si le serveur accepterait son geste (`ecrans.md`, « Un bouton suit la garde de son geste »). Seul W2 porte un jeton unique (`demandes-repetees.md:30`) et une ligne au journal d'audit.

## 4. Données

Tables lues, colonnes, lectures, index, sources des entrées de l'« À faire », champs des écrans et essai SQL : `tableau-de-bord.donnees.md` et `tableau-de-bord.donnees-2.md`.

### Tables de la partie

Aucune dans le découpage : la partie, L91 et L92 compris, ne crée ni ne change aucune table du découpage, aucune migration, aucun modèle de données (chaque table de totaux naît dans le lot de son premier écrivain), donc aucune fiche. Ce qui manque est proposé dans `tableau-de-bord.tables-proposees.json`, dix-neuf entrées : `reprises_totaux` (établissement) et `reprises_totaux_societe` (société), trace des reprises que la partie tiendrait en L91 (point ouvert 12) ; `fins_exercice` à etablissement/clotures-de-caisse (point ouvert 13) ; `etats_preuve_facture` à etablissement/factures ; quatre colonnes (`questions_pieces.etablissement_id`, `clients.anonymisation_refusee_le`, `remboursements_signales.echec_le`, `devis.uuid`) (point ouvert 15) ; onze pour les sources sans table (point ouvert 14). Les lectures de la partie, et ces tables avec leurs contraintes, sont essayées sur PostgreSQL 18, hors celles dites « non essayées » : `tableau-de-bord.donnees-2.md`, « Index à demander et essai ».

### Tables d'autres parties

Lues, chacune dans la portée de la session (`EtablissementScope`, ou `SocieteScope` pour une table de la société), par le lecteur de sa partie, aucune hors portée : les tables de totaux et `TvaDeLaPeriode` (forme agrégée, `vitesse-et-tables-de-totaux.md:94`), `etablissements`, `societes`, `regimes_tva_societe`, `fonctions_societe` (par la garde), `affectations`, `autorisations_affectations`, `preferences_tableau_de_bord`, `factures` (dont `etat_transmission`, au lieu de `transmissions_pdp`, qui n'est plus lue), `paiements`, `devis`, `produits`, `fiches_stock`, `clients`, `fournisseurs`, `factures_achat`, `lignes_achat`, `clotures_caisse_personnelles`, `preuves_operation`, `etats_preuve_facture` (proposée), `bordereaux_detaxe`, `visas_detaxe`, `annulations_bordereau_detaxe`, `remboursements_signales`, `paiements_en_ligne`, `demandes_personnes` ; `questions_pieces`, table du lien, par la seule lecture de `isolation-cabinets.md:82`–`83`. Écrites : `preferences_tableau_de_bord` par l'action de societe/tableau-de-bord (W1) ; `clients` par l'action d'etablissement/clients (W2).

### Noms partagés

- `TableDeTotaux` · contrat · fourni
- `RegistreDesTotaux` · registre · fourni
- `EtatDesTotaux` · lecture · fourni
- `CompteursDesListes` · composant · fourni
- `SourceDeLAFaire` · contrat · fourni
- `TvaDeLaPeriode` · lecture · pris à societe/tva
- `totaux_ventes_jour` · table de totaux · pris à etablissement/factures
- `totaux_ventes_taux_jour` · table de totaux · pris à etablissement/factures
- `totaux_produits_jour` · table de totaux · pris à etablissement/factures
- `totaux_clients_jour` · table de totaux · pris à etablissement/factures
- `totaux_encaissements_jour` · table de totaux · pris à etablissement/paiements
- `totaux_a_encaisser` · table de totaux · pris à etablissement/paiements
- `totaux_achats_jour` · table de totaux · pris à etablissement/factures-d-achat
- `totaux_stock_jour` · table de totaux · pris à etablissement/produits
- `totaux_avoirs_ouverts` · table de totaux · pris à etablissement/avoirs
- `PreferencesDuTableauDeBord` · action · pris à societe/tableau-de-bord
- `AnonymiserLesFiches` · action · pris à etablissement/clients
- `FichesAAnonymiser` · lecture · pris à etablissement/clients
- `DernieresVentes` · lecture · pris à etablissement/factures
- `FacturesAEncaisser` · lecture · pris à etablissement/factures
- `PreuvesEtVisasASuivre` · lecture · pris à etablissement/factures
- `StockASurveiller` · lecture · pris à etablissement/produits
- `CaissesOuvertes` · lecture · pris à etablissement/les-caisses
- `LignesDesAchatsValides` · lecture · pris à etablissement/factures-d-achat
- `QuestionsDesPieces` · lecture · pris à cabinet/ventes-et-achats
- `GardeDesFonctions` · garde · pris à societe/fonctions-et-options

Signature, partie, lot et état de chacun : `tableau-de-bord.noms.tsv` ; seul `RegistreDesTotaux` est déjà au registre, les autres y sont demandés (point ouvert 17).

### Champs des écrans

Chaque donnée affichée, sa source et son index ou son calcul : `tableau-de-bord.donnees-2.md`, « Champs des écrans ». Les compteurs des filtres d'urgence filtrent dans le navigateur ce qui est chargé (`tableau-de-bord.md:32`).

## 5. Droits

- Route : un compte affecté à l'établissement de la session, ou, dans celui d'un cabinet, le membre qui y a une autorisation ; l'établissement d'un autre, de la portée ou non, ou absent : « Page introuvable. », sans rien de l'établissement demandé (`ecrans.md:73`) ; compte d'un cabinet lié, expert-comptable déclaré : « Page introuvable. ».
- Chaque bloc suit la garde de ce qu'il montre ; chaque bouton, la garde de son geste, décidée par la fonction de l'écran que le test appelle, jamais une copie de la condition. Sans le droit, le bloc ou le bouton est absent, sans message ni place vide.
- Chaque bloc pour chaque rôle : `tableau-de-bord.donnees.md`, « Rôle × bloc ».

- Chaque geste pour chaque rôle (propriétaire avec et sans « Je vends moi-même ici », administrateurs, responsable, vendeur, observateur, cabinet) : `tableau-de-bord.ecrans.md`, « Geste × rôle », avec les règles des graphiques, de la TVA et de l'isolation qui le suivent.

## 6. Code existant repris

D'après `cahier/8` (39 fichiers cités par L29 ; aucun par L91 ni L92) :

- garder : `TypeDeGraphique`, `PreferencesDuTableauDeBord`, `PreferencesDesGraphiques`, `CarteDuTableauDeBord`, `DessinDeLEcartDesPrixDAchat`, `EcartDesPrixDAchat`, `SvgDeLEcartDesPrixDAchat`, `TextesDeLEcartDesPrixDAchat`, `UrgenceAFaire`, `Widgets/.gitkeep`, et leurs tests unitaires (`EcartDesPrixDAchat*`, `DessinDeLEcartDesPrixDAchatTest`, `EcritureDesEcartsTest`, `PeriodeDuTableauDeBordTest`, `SvgDeLEcartDesPrixDAchatTest`) ;
- reçus de L01 déjà renommés : `ChosesAFaireDeLEtablissement`, `ChiffreDAffaires`, services `*DuTableauDeBord` (achats, charges, chiffres, factures, paiements, séries, stock, ventes) : à adapter pour lire les tables de totaux par leur lecteur (L91), jamais les documents ;
- adapter : `AFaireApercu`, `BienvenueApercu`, `FacturesApercu`, `GraphiquesDuMagasin` devenu `GraphiquesDeLEtablissement`, `GrilleDesGraphiques`, `EcranDuTableauDeBord` (vues du cabinet et de l'expert-comptable retirées), `PerimetreDesGraphiques` (retire `delExpertComptable` et `voitLesGraphiquesDuClient`), `CalculDesSeries` et `EcritureDesEcarts` (centimes), `QuiVoitLesGraphiquesTest`, tests en navigateur `EcartDesPrixDAchatTest` et `GraphiquesDuTableauDeBordTest`, `graphiques.css`, `bienvenue-apercu.blade.php` ; la migration de `preferences_tableau_de_bord` va à societe/tableau-de-bord ;
- retirer (déplacés dans `retires/`, jamais effacés) : `GraphiquesDuClient.php`, `graphiques-du-client.blade.php` (`cabinets.md`).

## 7. Tests

Aucun test ne se lance sur la machine ; la CI les passe tous (protocole, point 3).

- Blocs, cas permis : chaque bloc pour chaque compte du tableau « Rôle × bloc », sur un établissement avec données ; vendeur : « Mes ventes », ses seules ventes, ses encaissements, « Ma caisse » ; établissement d'un cabinet sans aucune fonction : « Honoraires », factures en retard, chiffres clés et graphiques montrés à son propriétaire, sans ticket, panier, caisse, devis, achat ni stock, avec l'entrée des factures reçues (point ouvert 7).
- Blocs, cas refusés : chiffres clés et graphiques absents sans « Chiffres clés » (société « Entreprise ») ; absents pour un vendeur, un observateur, un administrateur ou un responsable non coché, et pour un administrateur coché sans « voir toute l'équipe » ; la base refuse la case pour un vendeur ou un observateur ; TVA absente pour l'administrateur d'une sélection et le responsable, hors des territoires de la TVA, en franchise, avant le choix du régime, et sans « TVA en temps réel » ; propriétaire sans « Je vends moi-même ici » : ni « Caisse », ni « Nouvelle facture », ni « Émettre » ou « Facturer » à faire ; sans « Revente d'articles » : ni « Facture d'achat », ni stock à surveiller, ni N10, N12d, ni entrée d'achat de N12c, ni chiffre clé des achats, ni écart des prix, mais l'entrée des factures reçues ; sans « Chantiers » : ni retenues ; écart absent pour qui ne voit pas les achats ; meilleurs clients sans nom pour qui ne voit pas les fiches clients.
- Factures à encaisser : observateur qui encaisse sans contre-passer (les siennes), qui contre-passe sans encaisser (les siennes), ni l'un ni l'autre (rien), avec « voir celles de toute l'équipe » (toutes) ; de même pour un vendeur.
- TVA : société à un établissement, période déclarée : montant de la CA3, période et report ; société à deux établissements : l'estimation des documents de l'établissement seul, jamais la CA3, la période ni le report, aucun montant de l'autre établissement.
- Garde commune : chaque bloc avec chaque fonction prise et non prise, et à la limite d'une période (dernier jour pris, premier jour retiré).
- Périodes des graphiques, limites des montants, totaux, plan de chaque lecture, socle des totaux (L91) et compteurs des listes (L92) : `tableau-de-bord.donnees-2.md`, « Tests des périodes, des montants, des totaux et des lectures ».
- Entrées de l'« À faire » : chaque entrée du tableau des entrées de l'annexe, avec les limites qu'il donne, pour un compte qui la voit et un qui ne la voit pas ; « À faire » et « À surveiller » séparés ; tri par urgence puis date ; gris de ce qui se fera seul ; un clic mène à la fiche pour un document, à la liste filtrée exacte pour plusieurs ; fiche à anonymiser après refus : absente tant que la facture est due, présente après son règlement.
- N15.5 : un compte ne voit que les questions des pièces qu'il voit, d'un cabinet lié comme de l'expert-comptable déclaré ; après la fin du lien, la question reste lisible, sans « Répondre ». N7.5 : société suspendue, les preuves et les visas se notent encore.
- Gestes : chaque geste du catalogue ; A1 à A10 sans aucune requête ; W1 en arrière-plan, l'écran n'attendant pas ; valeur inconnue refusée, défaut repris à la lecture ; aucune route ni bouton d'export d'un graphique (liste des routes) ; W2 avec un jeton : renvoi du même jeton sans double effet, autre contenu sous le même jeton refusé ; W2 refusée pour une facture due, un devis en cours, un brouillon, avec son message ; W2 et L1 refusés à un administrateur ; ligne au journal d'audit sans la donnée effacée ; N8, N9, N12e menant à la liste et non à une création ; N12a, N12d et N12e sur N26.1 et E19.5 montrés.
- Isolation : deux sociétés, deux établissements par société, deux vendeurs : aucun chiffre, nom, nombre ni entrée d'un autre établissement ou d'une autre société ; uuid d'un autre établissement dans la route : « Page introuvable. » ; préférence d'un compte invisible à un autre, et d'un écran à l'autre (`ecran` 'societe' et 'etablissement') ; W2 avec l'uuid d'une fiche d'un autre établissement : refusée sans rien écrire ; compte d'un cabinet lié et expert-comptable déclaré : route refusée ; clients d'un cabinet : le cabinet ne voit rien du client.
- Concurrence (groupe `concurrence`) : deux ventes du même jour et du même vendeur en même temps, le total vaut leur somme ; W1 deux fois en même temps, une seule ligne ; W2 en même temps qu'un document pour la même fiche, refusée ou faite avant, jamais les deux ; W2 deux fois en même temps, une seule anonymisation.
- Navigateur (`tests/Browser`) : chaque bouton de chaque écran de l'annexe, et chaque geste A8 : filtres d'urgence, bulles, type, période, comparaison, ajout, montée, descente, retrait d'une carte, clic sur une barre, « Voir les chiffres », écart par mois ou sur 12 mois, sans appel au serveur ; N4.6 : « Tout cocher », compteur, anonymisation, fenêtre vide ; menu en petit écran ; clavier ; clair et sombre.

## 8. Lot

- L91 (avant L92, après L12) : le contrat `TableDeTotaux` (table d'établissement, ou de la société pour les exceptions de `vitesse-et-tables-de-totaux.md:18`), son écriture `INSERT … ON CONFLICT … DO UPDATE` qui ajoute, dans la transaction du geste, depuis les montants enregistrés ; la lecture d'une période qui additionne les jours ; le registre `RegistreDesTotaux` (documents sources et requête qui recompte, de chaque table) ; `app:verifier-totaux`, chaque nuit hors de 2 h à 3 h (Paris), une portée à la fois, filtrée par établissement (et par société) : recompte, refait sous verrou un total en écart sans recalculer de TVA, revérifie, message de 30 jours, « Contrôle échoué » et reprise chaque nuit, journal du système, trace dans `reprises_totaux` lue par `EtatDesTotaux` (point ouvert 12) ; `vitesse-et-tables-de-totaux.md:19` l'emporte sur `cahier/5`, L91, « sans jamais corriger le total en silence » : le total se refait la nuit, avec le message de 30 jours ; `app:verifier-isolation` reconnaît chaque table du registre. Dépend de L02, L03, L05, L08.
- L92 (après L91) : le composant de liste (tuiles qui suivent la période, onglet actif, pied « de 1 à 25 sur N », total ; une tuile n'est choisie que si rien d'autre ne filtre), le compte par la base sur les index de la liste, une requête par compteur, jamais en chargeant les lignes ; codé sur les listes de L04, L11, L12 et le journal d'audit ; chaque lot suivant le pose sur ses listes (`ecrans.md`, « Compteurs d'une liste »). Dépend de L06, L91.
- L29 (avec societe/tableau-de-bord) : la page, ses blocs, l'assemblage de l'« À faire » et ses filtres, les entrées des lots déjà faits, les chiffres clés et les graphiques sur les tables de totaux déjà là, W1. `cahier/5`, L29, dit « changer la période ou l'établissement : appel au serveur » : la règle l'emporte (`tableau-de-bord.md:87`, `ecrans.md:28`), tout se fait dans le navigateur et les tests la suivent. Dépend de L19, L24, L25, L27, de L90 (garde commune des fonctions), de L91, de L92. Ordre : … L12, L91, L92, L13 … L28, L29, L30 ….
- Arrivent avec le lot de leur source, ses tests compris : chiffre clé et graphique de la TVA avec L35 (`TvaDeLaPeriode`) ; N4.6 et W2 avec L80 ; N15.5 avec L52 ; N7.5 en L29, que `cahier/5` ne nomme pas, les preuves naissant en L21 (etablissement/factures), avant L29 ; les autres entrées avec le lot que donne le tableau des entrées de `tableau-de-bord.donnees-2.md`.
- Fait : CI verte.

## 9. Points ouverts

Questions à l'éditeur, chacune avec son option a, appliquée en attendant, et trous, chacun avec sa proposition. Les écarts de la maquette sont dans les annexes des écrans, à côté de leur geste ou de leur écran ; ce que la règle tranche contre `cahier/5` est en section 8.

1. Question : TVA dans les graphiques : `abonnements-formules.md:44` la cache sans « TVA en temps réel », `:24` met les graphiques dans « Chiffres clés ». Option a, appliquée : chiffre clé et graphique de la TVA avec les deux fonctions ; (b) avec « Chiffres clés » seule.
2. Question : établissement d'un cabinet : `abonnements-formules.md:27` met le cabinet hors du forfait et des fonctions, son abonnement suivant une page dédiée qui ne dit pas encore ce qu'il prend. Option a, appliquée : chiffres clés et graphiques montrés sans « Chiffres clés », limités à ses factures, avoirs et paiements (`cabinets.md:102`), au propriétaire et au membre coché ; (b) attendre la page de l'abonnement du cabinet.
3. Question : `vitesse-et-tables-de-totaux.md:89` : « aucun écran d'un établissement ne lit l'abonnement ». Option a, appliquée : la garde commune des fonctions n'est pas une lecture de l'abonnement ; l'écran n'appelle qu'elle.
4. Question : compte Stripe à reconnecter : la règle le met dans l'établissement ou dans l'espace de la société (`tableau-de-bord.md:58`) ; le propriétaire seul reconnecte, dans « Intégrations » de l'espace de la société (`integrations-et-paiement-en-ligne.md:23`, `:27`), que le panneau n'ouvre pas. Option a, appliquée : à l'« À faire » de l'espace de la société seulement ; « Reconnecter » d'E23.9 ne se code pas.
5. Question : graphiques « Achats » et « Meilleurs fournisseurs » d'un établissement sans « Revente d'articles », où la base refuse tout achat (`activites-et-limites.md:44`) : la règle ne cache que le chiffre clé (`tableau-de-bord.md:71`) et l'écart (`:81`). Option a, appliquée : proposés, à zéro, comme le dit la règle ; (b) ne pas les proposer.
6. Question : TVA dans le panneau d'une société à plusieurs établissements : la CA3, la période et le report sont de toute la société (`tableau-de-bord.md:72`, `:85`). Option a, appliquée : estimation des seuls documents de l'établissement, dite « estimation », sans période, report ni CA3 ; société à un seul établissement : la règle entière ; `TvaDeLaPeriode` filtrée par établissement, demandée à societe/tva (point 17).
7. Question : factures reçues à traiter dans l'établissement d'un cabinet : `cabinets.md:101` et `ecrans.md:101` lui gardent l'onglet « Reçues », `cabinets.md:102` dit que son tableau de bord ne compte que factures, avoirs et paiements ; N26.1 n'en dessine pas. Option a, appliquée : l'entrée se montre, à qui voit ses factures reçues, `:102` ne visant que ce qui se compte ; (b) jamais dans son tableau de bord.
8. Trou : N4.6 « Garder » : aucune règle ni colonne de `clients`. Proposition : bouton non codé jusqu'à une règle de `catalogue.md` ; puis colonne datée tenue par etablissement/clients, avec jeton et journal d'audit.
9. Trou : « État des caisses », « N caisses encore ouvertes » : aucune table ne dit qu'une caisse personnelle est ouverte, et un total du jour ne dit pas l'heure du relevé. Proposition : ouverte quand le vendeur a une vente ou un encaissement après son dernier relevé, lu pour chaque vendeur affecté sous la forme B05d de l'essai (dernier relevé par `clotures_caisse_personnelles_derniere_idx`, puis une vente par `factures_vendeur_idx` ou un encaissement par `paiements_vendeur_idx`, à demander à etablissement/paiements) ; lecteur `CaissesOuvertes` à confirmer avec etablissement/les-caisses.
10. Trou : index à demander, chacun essayé sur PostgreSQL 18 avec son résultat, hors ceux dits « non essayés », et les formes de lecture à éviter (`tableau-de-bord.donnees-2.md`, « Index à demander et essai »). Proposition : chaque partie propriétaire crée le sien dans son lot ; jusque-là l'entrée qui le lit ne se code pas.
11. Trou : `paths` qui recoupent : `app/Domain/TableauDeBord/**` ceux de societe/tableau-de-bord ; le composant de L92 sous `app/Filament/Concerns/**`, à commun/coquille-des-ecrans. Proposition : les `paths` actuels restent ; au prochain découpage, ce fichier ne garde que ses noms (`*Etablissement*`, `TableDeTotaux`, `RegistreDesTotaux`, `VerifierTotaux`, `CompteursDesListes`, `EtatDesTotaux`) ; (b) L92 à commun/coquille-des-ecrans.
12. Trou : trace d'une reprise des totaux (message de 30 jours, « Contrôle échoué ») : aucune table ne la garde (etablissement/factures la laisse ouverte). Proposition : `reprises_totaux`, table d'établissement tenue par L91 (établissement, table de totaux, jour, issue, écart, date ; ajout seul), lue par (etablissement_id, table_totaux, created_at DESC), et `reprises_totaux_societe` pour les totaux de la société (`vitesse-et-tables-de-totaux.md:18`), à ajouter au découpage (`tableau-de-bord.tables-proposees.json` ; essai B22 et refus de la partie 5) ; message et état ne se codent qu'avec elles.
13. Trou : fin de l'exercice en cours (bornes de la période « Exercice ») : aucune table de `cahier/2` ne garde la date de `caisse-et-clotures.md:95`, `societes.mois_fin_exercice` ne suffisant pas (`tableau-de-bord.md:76`). Proposition : `fins_exercice`, table de la société tenue par etablissement/clotures-de-caisse (ajout seul, dernier jour d'un mois), lue par sa fonction, les deux dernières lignes (essai B21) ; sans elle, pas de choix « Exercice ».
14. Trou : sources sans table connue : taxe de séjour (etablissement/taxe-de-sejour), attestations d'assurance (societe/identite), dépôts de garantie (contrats-de-location), modèles répétés (factures), dépôts-vente échus (livre-de-police), opposition à une retenue (chantiers), réception d'une rétractation (devis), aucune dans `cahier/2` ni dans le découpage. Proposition : tables et index proposés à ces parties (`tableau-de-bord.tables-proposees.json`, essais T1 à T5) ; chaque entrée vient avec eux ; jusque-là elle ne se code pas.
15. Trou : tables et colonnes que lisent des entrées et que ni `cahier/2` ni le découpage ne donnent : `etats_preuve_facture` (etablissement/factures, `territoires-et-ventes-hors-de-france.md:97`), `questions_pieces.etablissement_id` (cabinet/ventes-et-achats, `vitesse-et-tables-de-totaux.md:45`), `clients.anonymisation_refusee_le` (etablissement/clients, `tableau-de-bord.md:57`), `remboursements_signales.echec_le` (etablissement/paiement-en-ligne, `:58`), `devis.uuid` (etablissement/devis, `tables-de-la-base.md:60`). Proposition : chacune demandée à sa partie (`tableau-de-bord.tables-proposees.json`, essais F04, F08b, F09, F12, F15d) ; l'entrée qui la lit ne se code qu'avec elle.
16. Trou : volume des meilleurs produits et des meilleurs clients : à l'ouverture, `totaux_produits_jour` rend 108 700 lignes (G05, 127 à 137 ms) et le classement des dix premiers de chaque période en SQL prend 0,65 à 1,3 s sur un établissement de 20 000 produits vendus rarement (G05b, G05c). Proposition : le lecteur rend les dix premiers de chaque période proposée, pas les lignes du jour ; mesure refaite en L29 ; au-delà, une table de totaux par mois et par produit (et par client) demandée à etablissement/factures.
17. Trou : 25 des 26 noms de « Noms partagés » (section 4) manquent au registre `donnees/noms-partages.tsv` ; chacun y est demandé à sa partie propriétaire, nommée sur sa ligne, avec la signature de `tableau-de-bord.noms.tsv` : les quatre que fournit cette partie, `TvaDeLaPeriode` (societe/tva), les neuf tables de totaux lues, et les lecteurs et actions d'autres parties (« nom à confirmer »). `RegistreDesTotaux` y est, mais etablissement/factures en fait l'écrivain : ici il ne fait que lister et recompter, l'écriture étant `TableDeTotaux::ajouter`, appelée par l'action du geste. Proposition : chaque nom inscrit au registre, « demandé », chaque partie propriétaire fixant le nom des siens.

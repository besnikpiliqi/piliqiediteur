# Écrit proposition.md depuis proposition.json et les parties rédigées ci-dessous.
import json
from pathlib import Path

DOSSIER = Path("/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W29-proprietaire-vend")
entrees = json.loads((DOSSIER / "proposition.json").read_text(encoding="utf-8"))

remplacees = [e for e in entrees if e["ligne"] != "fin"]
ajoutees = [e for e in entrees if e["ligne"] == "fin"]

TETE = """# W29 · Le propriétaire vend par défaut : nouveau texte des règles

Décision de l'éditeur (22/12), mot pour mot : « Nouveaux noms : « Je facture moi-même ici », ca il faut enlever car c est n importe quoi meme pour les autres societes, donc tu enleve pour tout le monde, donc le proprietaire doit pouvoir vendre par defaut et apres lui coche les autorisation pour les autres membres. et un cabinet doit facturer selon comme font tout expert comptable. »

Proposition lue au commit `{commit}`, corrigée après les deux relectures adverses (`relecture-1.md`, `relecture-2.md`), dont la réponse à chacun des 27 défauts est dans `reponses-aux-relectures.md`, puis après les deux vérifications finales (`verifs/verification-finale-1.md`, `verifs/verification-finale-2.md`) et selon les corrections décidées à leur suite, vérifiées dans `verifs/verification-corrections-finales-tour1.md`, dont les trois défauts (N1 à N3) sont corrigés ensuite (`caisse-et-clotures.md` l. 18 et 40, tableau des marques, tests du cahier et ce paragraphe). `reponses-aux-relectures.md`, écrit avant elles, ne les suit pas ; là où il diffère, elles, `proposition.json` et ce texte priment : la l. 47 du foyer fiscal (relecture 2, N6), la rétractation, qui n'est plus écrite (N7), les sources de la facture du début de période, retirées de la l. 28 (N10), et QW29-4 et QW29-5 (N9), closes (ci-dessous, « Questions closes »). Chaque « avant » de `proposition.json` est la ligne lue mot pour mot, chaque « après » la ligne entière, au même numéro. Rien n'est appliqué : Claude applique.

## En bref

- **{n_r} lignes remplacées** et **{n_a} lignes ajoutées à la fin** de leur fichier, dans {n_f} fichiers : {fichiers}.
- Plus aucune « moi-même ici » dans les règles, `CLAUDE.md` et la feuille de route (contrôlé sur la copie en mémoire) ; les autres tournures relues (« s'il y vend », « ne vend que », « ne vend pas », « sans vendre », « Votre vente », « Votre facturation », « étape de vente »…) ne restent que pour un administrateur ou dans le texte nouveau.
- Aucune ligne ajoutée ni retirée au milieu d'un fichier ; indentation et puce gardées ; chaque fichier de règles sous 40 000 caractères, comptés en caractères avec `len()` sur le texte lu en UTF-8 ({tailles}).
- Ordre des ajouts « fin », dans l'ordre du JSON : `production-comptable-du-cabinet.md` en reçoit deux (« Débours et frais d'une facture d'honoraires », puis « Montants hors taxe des honoraires »), `lois-a-relire.md` un (W29-1).
- Hors de ce lot (W30) : aucun prix, ni l'abonnement du cabinet, ni « Paiement par lien » ni ses frais ; dans `integrations-et-paiement-en-ligne.md` l. 34, seule la clause du propriétaire change (contrôlé : le reste de la ligne est identique).
- `.claude/feuille-de-route.md` (l. 15 et 16) n'est pas dans `.claude/rules/` : ses deux lignes sont dans le JSON parce qu'elles décrivent un propriétaire « qui supervise sans vendre » et une campagne de tests avec un propriétaire « qui ne vend pas ». Les deux étapes ne sont pas cochées (« [ ] ») : les changer ne marque rien de fait.
- Phrase de l'éditeur gardée : `comptes-et-equipe.md` l. 93 (« un compte autorisé à vendre n'encaisse que dans un établissement à la fois ») reste mot pour mot, sans marque ; seule change la clause du propriétaire. L'assouplissement de la première version devient la question QW29-6, dont l'option a garde la règle (une recommandation ne remplace jamais une décision de l'éditeur déjà écrite).
- Sources : aucune règle n'est tirée d'un texte lu seulement dans un recueil de l'Ordre ou par un extrait (`lois-a-relire.md`, l. 14) ; ces textes (ordonnance n° 45-2138, art. 18, 20 et 22 ; décret n° 2012-432, art. 151, 151-2, 153, 154, 158 à 163 ; code de la consommation, L. 111-2 et R. 111-2) vont dans W29-1, qui vise les seuls points en attente. Sources officielles lues : BOFiP (BOI-TVA-BASE-10-10-30, version du 11/05/2022, § 200 à 230 ; BOI-TVA-DECLA-30-20-10-40, version du 13/08/2021, § 1, 10 et 70, qui ne se cite pas pour la facture du début de période, ces paragraphes appuyant la période échue ; BOI-TVA-DECLA-30-10-30, version du 25/03/2026, § 50, 130 et 170) ; service-public.gouv.fr (F31808 et F23208 pour la facture ; F10485, vérifiée le 01/01/2026, sur la rétractation, dont rien n'est écrit : voir « Ordre d'application avec W30 »).
- Outil : `proposition-outils/generer.py` relit chaque ligne et refait les contrôles ; `proposition-outils/ecrire_md.py` écrit ce fichier depuis le JSON ; à relancer juste avant d'appliquer, d'autres lots changeant les mêmes fichiers (ci-dessous, « Ordre d'application avec W30 »).

## Marques et questions

Une décision de l'éditeur s'écrit sans marque. Chaque « (décision de Claude, option recommandée) » nouvelle ou déplacée applique l'option a d'une question qui reste à l'éditeur ; ce que Claude tranche sans choix à proposer (verrous, journal, règles tirées du BOFiP ou de service-public.gouv.fr) porte « (décision de Claude) » (`organisation-du-travail.md`, « Règles légales et réglementaires » et « Marques ») ; le nom « Facturer » porte « (décision de Claude) », sans « option recommandée », sa question (QW28-4) étant close par la décision de l'éditeur du 22/12, qui ne rejette que le nom « Je facture moi-même ici » ; une ligne déjà marquée en tête n'en reçoit pas d'autre, et le texte nouveau qui entre dans une ligne déjà marquée relève de la marque de cette ligne ; aucune question nouvelle.

| Ligne | Marque | Question |
|---|---|---|
| `comptes-et-equipe.md` l. 34 | « Facturer » : décision de Claude | aucune : QW28-4, dont la marque était à l'ancienne l. 33, close par la décision de l'éditeur du 22/12 |
| `comptes-et-equipe.md` l. 103 | caisse gardée : décision de Claude, option recommandée ; verrou et journal : décision de Claude | QW29-8 |
| `caisse-et-clotures.md` l. 18 | message : décision de Claude, option recommandée | QW29-7 |
| `caisse-et-clotures.md` l. 40 | décision de Claude, option recommandée (marque de la ligne, qui couvre l'ajout : caisse vide fermée d'elle-même, demande de transmission comprise) ; verrous : décision de Claude | QW29-7 ; verrous : aucune |
| `isolation-et-lectures.md` l. 67 | passage de la propriété et caisse vide : décision de Claude, option recommandée | QW29-7 et QW29-8 |
| `administration-de-l-editeur.md` l. 51 | caisse : décision de Claude, option recommandée | QW29-8 |
| `cabinets.md` l. 25 | « Facturer » : décision de Claude | aucune : QW28-4 (marque « noms »), close par la décision de l'éditeur du 22/12 |
| `equipe-du-cabinet.md` l. 65 | fiche client : décision de Claude, option recommandée ; « Facturer » : décision de Claude | fiche client : celle d'un lot précédent (marque de la ligne) ; « Facturer » : aucune, QW28-4 close par la décision du 22/12 |
| `equipe-du-cabinet.md` l. 67 | marques de la ligne (« décision de Claude » en tête, « décision de Claude, option recommandée » à la fin), qui couvrent l'ajout (montants hors taxe du forfait, de ses périodes et du taux horaire) | celle d'un lot précédent (marque de la ligne) ; passage au TTC : QW29-9 |
| `production-comptable-du-cabinet.md` l. 28 | marque de la ligne (« décision de Claude, option recommandée » en tête), qui couvre l'ajout (mensualités au montant et à la date de la lettre) | celle d'un lot précédent (marque de la ligne) ; passage au TTC : QW29-9 |
| `production-comptable-du-cabinet.md` l. 29 | marque de la ligne (« décision de Claude, option recommandée » à la fin), qui couvre l'ajout (désignation de chaque ligne, date de la version de la lettre) | celle d'un lot précédent (marque de la ligne) |
| `production-comptable-du-cabinet.md`, fin, « Débours et frais… » | décision de Claude ; aide sans refus : décision de Claude, option recommandée | QW29-10 |
| `production-comptable-du-cabinet.md`, fin, « Montants hors taxe… » | décision de Claude, option recommandée | QW29-9 |
| `missions-du-cabinet.md` l. 47 | aucune : application de la décision de l'éditeur du 23/12 (la l. 46 garde « ce que tient son dossier : décision de Claude, option recommandée ») | aucune : QW29-5 close par cette décision |
"""

SENS = """## Sens retenu, conséquence par conséquence

| Conséquence | Ce qui est retenu | Où |
|---|---|---|
| Vente du propriétaire | D'office, sans case ni geste, dans chaque établissement : ticket, facture, encaissement, bon d'avoir, vente sans stock, remises et prix d'un service, lien de paiement, facture rectificative ; « un compte autorisé à vendre » (« à encaisser », « à y facturer ») le comprend toujours | comptes-et-equipe 32, 33, 35, 54 ; achats-et-stock 68 ; prix-et-tva 69 ; paiements-et-avoirs 31 ; integrations 34 ; societe-et-etablissements 103 |
| Cabinet | Le propriétaire a d'office « Facturer » (créer et émettre une facture, enregistrer un encaissement, sans ticket, bon d'avoir, vente sans stock ni caisse personnelle) ; les membres l'ont quand il la leur coche ; le registre sécurisé et ses clôtures restent | comptes-et-equipe 34 ; cabinets 25 ; equipe-du-cabinet 15, 65 ; CLAUDE.md 107 |
| Autorisations des autres | Le propriétaire coche celles des autres comptes ; rien ne change aux délégations (responsable pour ses vendeurs et observateurs, administrateur autorisé) : voir QW29-1 | comptes-et-equipe 32, 54 |
| Caisse personnelle | Une dans chaque établissement d'une entreprise ; la règle de l'éditeur reste : un compte n'encaisse que dans un établissement à la fois et ferme sa caisse d'un établissement avant d'encaisser dans un autre (QW29-6) ; le refus dit « Fermez d'abord votre caisse de [établissement] : vous n'encaissez que dans un établissement à la fois. » ; une caisse ouverte vide se ferme d'elle-même au changement d'établissement, à la demande de transmission ou au passage de la propriété (QW29-7) ; aucune clôture ni aucun ticket Z n'est propre à une caisse personnelle | caisse-et-clotures 18, 40 ; comptes-et-equipe 93 ; isolation-et-lectures 67 |
| « À faire » et « Vendeurs » | Comme un responsable : ses propres ventes et encaissements « À faire », ceux de l'équipe « À surveiller » ; ses ventes comptent dans « Vendeurs » comme celles de tout vendeur, hors d'un établissement d'un cabinet | tableau-de-bord 13, 33 |
| Isolation | Deux cas hors de l'établissement courant écrits dans la liste fermée : au passage de la propriété, les caisses ouvertes du propriétaire, dont qui accepte ne lit que l'existence, sans nom d'établissement ; la caisse vide fermée dans un autre établissement par la seule fonction de la base faite pour cela | isolation-et-lectures 67 |
| Garde de la base | Le propriétaire vend tant qu'il l'est ; un ancien propriétaire n'a la vente que cochée | comptes-et-equipe 92 |
| Transmission | Dans une entreprise, elle attend les caisses fermées, une caisse vide se fermant d'elle-même à la demande comme au passage (QW29-7) ; partout, cabinet compris : le nouveau propriétaire vend (facture) d'office et garde la caisse qu'il avait ouverte (QW29-8), la transmission s'inscrit au journal des événements de chaque établissement, verrouille d'abord la ligne de la société, et seuls les gestes de vente, d'encaissement et d'ouverture de caisse du compte du propriétaire relisent le propriétaire sous un verrou partagé de cette ligne, posé par une fonction de la base ; l'ancien propriétaire d'un cabinet perd « Facturer » | comptes-et-equipe 103, 107 ; equipe-du-cabinet 58 ; caisse-et-clotures 40 |
| Transfert forcé | Comme une transmission : il attend la caisse de l'ancien propriétaire fermée si elle n'est pas vide (par qui ferme la caisse d'un vendeur, la clôture du jour ou son minuit), une caisse vide se fermant d'elle-même, avec un message qui ne nomme aucun établissement, prend le même verrou et s'inscrit au même journal (QW29-8) | administration-de-l-editeur 51 ; caisse-et-clotures 40 |
| Inscription et établissements | Plus d'étape « Votre vente » (entreprise) ni « Votre facturation » (cabinet) sur la page du lien d'inscription ; la case n'est plus une modification d'un établissement ; la création garde son mot de passe (societe-et-etablissements l. 45, inchangée) | inscription-et-verification 71 ; societe-et-etablissements 21 |
| Journal d'audit | Le geste de la case disparaît ; les entrées déjà écrites restent (ajout seul) | emails-audit-fichiers 38 |
| Démonstration | Chaque propriétaire vend (facture, dans un cabinet) | demonstration 26 (l. 25, « une personne seule qui vend elle-même », reste juste) |
| Compte des comptes | Inchangé : le compte du propriétaire ne compte jamais (abonnements-formules l. 37), la caisse personnelle de chaque vendeur est au forfait (l. 20) | aucune ligne |
| Facturer comme les experts-comptables | Principe écrit comme décision de l'éditeur (cabinets l. 24) ; lettre en montants hors taxe, mensualités au montant et à la date fixés par la lettre, sans partage, imprimant leur période, la facture du début de période renvoyant aux factures répétées ; passage du HT au TTC sur une ligne d'une unité (QW29-9) ; désignation de chaque ligne (nature, période, version de la lettre) ; débours aux conditions du BOFiP, aide sans refus (QW29-10), frais refacturés avec TVA ; lettre et honoraires du foyer fiscal d'un dirigeant tenus hors de PILIQI, sans fiche client ni facture (décision de l'éditeur du 23/12) ; provisions déjà réglées (documents-de-vente 109, paiements-et-avoirs 48) | cabinets 24 ; equipe-du-cabinet 67 ; production-comptable-du-cabinet 28, 29, deux lignes à la fin ; missions-du-cabinet 47 ; lois-a-relire fin |
| Laissé à relire avant le lot (W29-1) | Facture d'un cabinet radié ou suspendu, mention d'une association de gestion et de comptabilité, maniement de fonds du client (art. 22) et avance sur les fonds du cabinet, lettre du tiers de confiance, informations dues à un particulier (R. 111-2) | lois-a-relire fin |
"""

APRES = """## Changements de la maquette, du cahier et du plan qui en découlent (à faire après)

Les pages, une par une, sont dans les relevés ; seules les familles sont reprises ici.

### Maquette (`releve-maquette.md`, `releve-maquette.tsv` : 289 pages, 207 écrans ; 12 à retirer)

1. **Équipe de l'établissement** (B-equipe, B-autorisations-*, N1-*, N1.3-*) : la carte du propriétaire garde « Tous les droits » sans interrupteur, sans bulle, sans mot de passe ni « Vous ne vendez pas ici » ; « Caisse » en tête de « Ventes ».
2. **Écrans à retirer** : B-cocher-je-vends, C1-refus-caisse-ouverte (refus du décochage, qui disparaît), C2-refus-mot-de-passe, A-creation-etape-3, L2-lien-vente et L2-lien-vente-mot-de-passe, leurs copies de `images-module-1d`, et N22.3 (API refusée) ; leurs fiches ôtées des index.
3. **Création et fiche d'un établissement** (A-creation*, A-modification*, C3, C4, N9.12, E8.8, F8.2, E12.6, E24.5) : le bloc « Votre vente » s'ôte ; la création passe de 4 à 3 étapes ; le mot de passe de la création reste (societe-et-etablissements l. 45), placé à l'étape du récapitulatif là où il n'était que dans le bloc « Votre vente ».
4. **Page du lien d'inscription** (A1 à A3, L1 à L3, v2 de `images-module-2b`) : l'étape « Votre vente » s'ôte, 6 étapes deviennent 5 ; pour un cabinet, aucune étape « Votre facturation ».
5. **Panneau du propriétaire d'une entreprise** (149 pages) : « Caisse » en tête de « Ventes » ; au tableau de bord, « Caisse » et « Nouvelle facture » ; « Nouveau paiement » aux paiements ; « Avoir » au ticket (F6.10 à récrire pour les membres ou à retirer) ; bandes « Retiré · « Caisse » » supprimées.
6. **Transmission** (T1 à T7 et copies) : ôter « sauf celui de vendre » et « se décoche » ; T3 sans la carte « Cochez « Je vends moi-même ici » » ; l'attente des caisses fermées reste ; ce qui change pour le nouveau propriétaire dit qu'il vend d'office et garde sa caisse.
7. **Cabinet** : le propriétaire facture d'office (N17.5, REF-13, N26.1 avec « Nouvelle facture ») ; « Caisse » ôtée des pages du cabinet (lot W28).
8. **Nouveaux écrans ou états** (à dessiner, image acceptée par l'éditeur avant le code) :
   - caisse : le refus « Fermez d'abord votre caisse de [établissement] : vous n'encaissez que dans un établissement à la fois. », à l'ouverture de la caisse et à un encaissement hors de la caisse, nommant l'établissement de la caisse ouverte du compte ; relevé « fermée automatiquement » d'une caisse vide fermée au changement d'établissement, à la demande de transmission ou au passage de la propriété ;
   - transfert forcé : le message au compte désigné quand la caisse de l'ancien propriétaire est encore ouverte, sans nom d'établissement ;
   - lettre de mission : honoraires en montants hors taxe, montant de chaque période du forfait (mois, trimestre ou année), facture au début ou à la fin de chaque période, taux horaire du temps passé ;
   - « Honoraires à facturer » : lignes d'une unité, datées par période (« Tenue comptable · forfait du 01/03/2027 au 31/03/2027 »), au temps passé avec les heures et le taux dans la désignation, la date de la version de la lettre ; l'aide qui dit l'écart possible d'un centime par paire de lignes ;
   - facture d'honoraires : aide de la ligne « Débours » dans un établissement d'un cabinet (« Un débours est une somme payée au nom et pour le compte de votre client, sous son mandat, sur une pièce à son nom. Sinon, c'est un frais : ajoutez-le en ligne de service, avec la TVA. »).
9. **Hors des pages** : `donnees-fixes-des-images.md` (Claire D., case cochée), `MODULE-1.md`, les `LISEZMOI` des modules 06, 07, 1, 2, 22, 1d, `images-module-2/TEXTES.md`, `remise.json`, la page publique `SP2-ce-que-fait-piliqi.html` ; chaque page changée recapturée (quatre images). La maquette cliquable et la maquette jouable ne sont pas relevées : à relever avec elles.

### Cahier (`releve-cahier-et-plan.md`, parties 2 à 4 : 70 mentions)

- Cahier 5 : 27 lignes (vente du propriétaire, colonne `proprietaire_vend` jamais créée, gardes et tests, démonstration, couverture des règles, étude close Q1 « choix B » remplacé par la décision du 22/12) ; proposition du relevé reprise : lever en un seul lot (L04) le refus du propriétaire dans les droits et en base, avec ses tests.
- Cahier 2 : `etablissements.md` (colonne et exception de la garde retirées), `factures.md:90` (la garde ne refuse plus que l'expert-comptable déclaré et un compte d'un cabinet chez un client ; dans l'établissement d'un cabinet, son propriétaire et ses membres avec « Facturer » passent), `liens_paiement.md:67`, `referentiel_autorisations_etablissement.md:89` (le propriétaire a d'office les quatre clés de vente ; dans un cabinet, celles de « Facturer »), `0-controle-verifier-isolation.md:362` ; la fonction de la base qui pose le verrou partagé de la ligne de la société pour les gestes du propriétaire, et celle qui ferme une caisse vide d'un autre établissement, avec leurs politiques du rôle des migrations.
- Cahier 8 : code existant qui refuse la vente au propriétaire (`PermissionRegistry::duProprietaire()`, `User`, `GardesDeLaVente`, transmission qui doit écrire « tout sauf `deVente()` » pour l'ancien propriétaire, `ClotureCaissePersonnellePolicy`) et 47 tests à inverser, relire ou garder ; tri méthode par méthode de `ProprietaireSansVente*` (relevé, partie 4) ; le message de `VerificateurCaissesPersonnelles` (« magasin » devient « établissement »).
- Cahier 9 : `idees-des-pages.md:216-217` et `.json:521-522`.
- Cahier 4 : l. 9810 et 10257.
- En plus de ce relevé : les règles nouvelles du cabinet et du passage de la propriété entrent au cahier 5 dans les lots qui les codent (L46, L47, L69 pour la facturation du cabinet ; L84 pour le transfert forcé ; L04 et L12 pour la transmission, ses verrous et la caisse), avec leurs tests : mensualité au début et à la fin de période, avec la période imprimée ; passage du HT au TTC (une ligne qui retombe pile, deux forfaits de 20,83 € HT qui font 41,67 € HT, temps passé de 37,5 heures sur une ligne d'une unité) ; ligne « Débours » et son aide, avec et sans lettre ; aucune fiche client ni facture pour le dossier du foyer ; refus d'une seconde caisse avec son message ; caisse vide fermée au changement d'établissement, à la demande de transmission, à la transmission et au transfert forcé, et caisse avec un mouvement jamais fermée par la fonction ; paires du groupe `concurrence` « fermeture d'une caisse vide contre une vente ou un encaissement dans cette même caisse », pour chacun des quatre déclencheurs (ouverture de la caisse ailleurs, encaissement ailleurs, demande de transmission, passage de la propriété par transmission ou transfert forcé) : la vente passée d'abord, la caisse n'est plus vide et reste ouverte ; la fermeture passée d'abord, la vente est refusée en alerte claire et rien ne s'écrit dans la caisse fermée ; lecture des caisses du propriétaire au passage de la propriété, sans nom d'établissement pour qui accepte (isolation) ; transmission et transfert forcé qui attendent une caisse ouverte ; inscription au journal des événements de chaque établissement ; paires vente du propriétaire contre transmission et contre transfert forcé (groupe `concurrence`), et vente d'un autre compte qui ne prend pas le verrou ; navigateur pour chaque geste.

### Plan (`plan-parties`, relevé partie 5)

- 39 mentions du découpage et des parties d'essai (`decoupage/etablissement.json`, `sortie/etablissement/factures*`, `tableau-de-bord*`) : « propriétaire (d'office) » ; colonne P unique (P+ et P− disparaissent) ; point ouvert 21 clos ; écran `B-cocher-je-vends` retiré.
- 111 lignes de données dérivées : corriger la source puis régénérer (`lignes.py`, `appliquer_decoupage.py`, `tables.py`, `donnees_ecrans.py`) ; aucune ligne de règle n'étant ajoutée ni retirée au milieu d'un fichier, les ids `fichier.md:ligne` ne bougent pas ; seuls changent les textes copiés des {n_r} lignes remplacées, et les {n_a} lignes ajoutées à la fin de `production-comptable-du-cabinet.md` (deux) et de `lois-a-relire.md` (une) sont à ranger.
- Tableaux de couverture du cahier 5 (§ 4.1) : titres de `CLAUDE.md` § 20 et de `caisse-et-clotures.md` § 3 à reprendre.

## Ordre d'application avec W30

W30 (cabinet gratuit, commission par paiement Stripe, paiement par lien au forfait, et, par les décisions de l'éditeur du 23/12, cabinet qui ne travaille et ne facture dans PILIQI qu'avec ses clients liés) change aussi des fichiers de W29. L'ordre reste : appliquer W29, puis relancer le générateur de W30 sur les fichiers changés (et `proposition-outils/generer.py` de W29 s'il passe second), pour que chaque « avant » soit la ligne du moment.

- Lignes que W29 change et que W30 récrira après lui : `cabinets.md` l. 24 ; `equipe-du-cabinet.md` l. 65 et 67 ; `inscription-et-verification.md` l. 71 ; `production-comptable-du-cabinet.md` l. 28 ; `missions-du-cabinet.md` l. 47, selon Q10 ; `integrations-et-paiement-en-ligne.md` l. 34 (W29 n'en change que la clause du propriétaire) ; `lois-a-relire.md`, W29-1.
- Lignes que W29 ne change pas et que W30 récrira : `cabinets.md` l. 26 et 31 ; `equipe-du-cabinet.md` l. 59 à 61, 63 et 69 ; `production-comptable-du-cabinet.md` l. 16 ; `missions-du-cabinet.md` l. 46, selon Q10.
- D'après son relevé, W30 touche aussi `cabinets.md` l. 52, 100 et 101, `comptes-et-equipe.md` l. 99, `caisse-et-clotures.md` l. 119, `administration-de-l-editeur.md` l. 18 et 46 et `demonstration.md` l. 40, et laisse `paiements-et-avoirs.md` l. 31 et `cabinets.md` l. 25, que W29 change.
- Rétractation : W29 n'écrit aucun droit de rétractation d'une lettre de mission, aucun client particulier n'ayant de lettre dans PILIQI ; W30 relit sur Légifrance le code de la consommation, L. 221-3 (petit professionnel, contrat hors établissement), avant d'écrire quoi que ce soit sur la rétractation d'une lettre de mission.

Mesurer ensuite `cabinets.md` et `lois-a-relire.md` en caractères (`len()` en UTF-8, ou `LC_ALL=C.UTF-8 wc -m`, jamais `wc -m` sous la locale C, qui compte des octets) : après W29, il leur reste {marge_cabinets} et {marge_lois} caractères sous 40 000.

## Écarts trouvés et laissés (hors de ce lot)

- `comptes-et-equipe.md` l. 38 : la liste des autorisations de vente d'un administrateur ne compte pas « utiliser un bon d'avoir », que compte celle du propriétaire (l. 33) ; écart déjà présent.
- « la caisse » d'un établissement d'un cabinet, qui n'en a pas : `equipe-du-cabinet.md` l. 44 et 63, `isolation-cabinets.md` l. 40 ; « il fait les avoirs et les devis » (`comptes-et-equipe.md` l. 35) dans un cabinet, qui n'a pas de devis : vocabulaire du lot W28.
- Le temps passé « au taux de la lettre de mission » (`production-comptable-du-cabinet.md` l. 28) passait déjà d'un taux hors taxe à une vente calculée depuis le TTC sans règle : la ligne « Montants hors taxe des honoraires » le règle.
- La quantité décimale d'une ligne (heures) n'a pas de règle d'arrondi du TTC de la ligne (`prix-et-tva.md` l. 76) : sans objet pour « Honoraires à facturer », dont les lignes sont d'une unité ; à voir pour toute autre facture d'heures.
- Honoraires du prédécesseur quand un cabinet reprend un client (décret n° 2012-432, art. 163, al. 3 et 4) et conciliation des honoraires contestés (art. 159 et 160) : hors de PILIQI, comme la rétention (cabinets.md l. 71) ; relus avant le lot (W29-1), sans règle nouvelle.
- Code de la consommation, R. 111-2 (numéro de TVA, assureur ou garant, ses coordonnées, couverture géographique, donnés à un particulier avant le contrat) : connu par extrait seulement (Légifrance refuse la lecture automatique, et la recherche sur les sites de l'État n'a rendu que des extraits) ; non écrit dans les règles (`lois-a-relire.md`, l. 14) ; W29-1 le fait relire avant le lot de la lettre de mission, qui soumettra le cas à l'éditeur s'il s'ajoute. La rétractation n'est pas écrite : aucun client particulier n'a de lettre de mission dans PILIQI (décision de l'éditeur du 23/12), et W30 relit L. 221-3 avant d'en écrire quoi que ce soit (voir « Ordre d'application avec W30 »).
- `usages-facturation-cabinets.md` dit la TVA au livre II du CIBS depuis le 01/09/2026 : l'entrée en vigueur est reportée au 01/01/2027 (ordonnance n° 2026-671 ; BOFiP, ACTU-2026-00126, lu par la relecture 2) ; aucune ligne de cette proposition ne cite le CIBS.

## Questions qui restent à l'éditeur (option a appliquée en attendant)

**QW29-1 · Le responsable d'un établissement.** Votre décision dit que le propriétaire coche les autorisations des autres membres. Aujourd'hui, un responsable vend aussi sans case dans son établissement et coche des autorisations à ses vendeurs et observateurs, jamais au-delà des siennes.
- a) (appliquée, rien ne change) Le responsable garde tout cela ; le propriétaire coche celles des administrateurs et peut cocher celles de tout membre.
- b) Seul le propriétaire coche les autorisations des membres ; le responsable ne coche plus rien.

**QW29-2 · Envoyer en une fois les factures d'honoraires du mois.** « Honoraires à facturer » émet plusieurs factures d'un geste, mais chaque facture s'envoie ensuite de sa fiche (`emails-audit-fichiers.md` l. 30, « Aucun envoi groupé »). Les logiciels de cabinets envoient en série.
- a) (appliquée, rien ne change) Chaque facture s'envoie de sa fiche ; une facture à une entreprise passe par la plateforme agréée à sa date d'obligation.
- b) Dans l'espace du cabinet, « Envoyer les [n] factures émises » : un e-mail par facture, dans les plafonds, avec le jeton de chacune.

**QW29-3 · Révision annuelle du forfait.** Beaucoup de lettres de mission prévoient une révision chaque année (souvent indexée).
- a) (appliquée, rien ne change) Un forfait changé est une nouvelle version de la lettre, signée des deux côtés, qui vaut pour les périodes suivantes.
- b) La lettre porte une clause de révision et son calcul ; à sa date, PILIQI propose le montant révisé sans nouvelle signature, avec un rappel dans l'« À faire » du signataire.

**QW29-6 · Un seul établissement à la fois pour encaisser.** Votre règle dit : « un compte autorisé à vendre n'encaisse que dans un établissement à la fois ; [il] ferme sa caisse d'un établissement avant d'encaisser dans un autre ». Le propriétaire, qui vend dans chaque établissement, y entre. Dans un cabinet, sans caisse personnelle, la règle n'a pas de caisse à fermer.
- a) (appliquée, votre règle reste mot pour mot) Dans une entreprise, le propriétaire, comme tout compte, ferme sa caisse d'un établissement avant d'encaisser dans un autre, quel que soit le mode : tant qu'elle est ouverte ailleurs et n'est pas vide, sont refusés un virement noté depuis la fiche d'une facture et l'« Encaisser » du rapprochement bancaire, qui s'ouvre dans l'établissement de la facture (`comptabilite-cloture-banque-et-tresorerie.md` l. 36 ; `caisse-et-clotures.md` l. 119) ; une caisse vide se ferme d'elle-même (QW29-7). Dans un établissement d'un cabinet, qui n'a pas de caisse, il n'y a rien à fermer : aucun refus, le propriétaire et chaque membre à qui il coche « Facturer » encaissent dans chaque établissement du cabinet où ils facturent, la phrase restant sans effet pour eux.
- b) « Un à la fois » ne vise que la caisse personnelle (ventes à la caisse et espèces) : un paiement noté hors des caisses en un autre mode que les espèces, depuis la fiche d'une facture ou par l'« Encaisser » du rapprochement bancaire, se note dans tout établissement où le compte encaisse, même quand sa caisse est ouverte et pas vide dans un autre ; le membre du cabinet, pour qui la phrase est déjà sans effet, en sort.

**QW29-7 · Caisse ouverte dans un autre établissement.** Une caisse ouverte sans vente, encaissement ni mouvement d'espèces ne peut pas se fermer par « Fermer ma caisse », grisé : elle bloquerait jusqu'à minuit l'encaissement ailleurs, la demande de transmission et le passage de la propriété.
- a) (appliquée) Le refus d'une seconde caisse dit « Fermez d'abord votre caisse de [établissement] : vous n'encaissez que dans un établissement à la fois. », en nommant l'établissement de la caisse ouverte du compte lui-même ; une caisse vide se ferme d'elle-même quand son compte ouvre sa caisse ou encaisse ailleurs, quand le propriétaire demande la transmission de la propriété (votre règle, qui exige ses caisses personnelles fermées, reste mot pour mot) ou quand la propriété passe, avec « fermée automatiquement » sur son relevé ; la règle de la caisse et celle de la transmission y renvoient.
- b) « Fermer ma caisse » reste actif sur une caisse ouverte vide, et le refus ne nomme aucun établissement (« Votre caisse est ouverte dans un autre établissement : fermez-la d'abord. »).

**QW29-8 · Caisses au passage de la propriété.** La transmission attend que les caisses du propriétaire soient fermées.
- a) (appliquée) Le transfert forcé attend de même la caisse de l'ancien propriétaire, si elle n'est pas vide (une caisse vide se ferme d'elle-même, QW29-7), fermée par un responsable ou une personne autorisée à clôturer la journée, par la clôture du jour ou à minuit ; le nouveau propriétaire garde la caisse qu'il avait déjà ouverte.
- b) Le transfert forcé ferme d'office la caisse de l'ancien propriétaire (« fermée automatiquement »), sans attendre ; le nouveau propriétaire ferme la sienne avant d'accepter.

**QW29-9 · Honoraires hors taxe et ventes calculées depuis le TTC.** Les cabinets fixent leurs honoraires hors taxe ; PILIQI calcule toute vente depuis son prix TTC. Un point de calcul et d'arrondi vous revient.
- a) (appliquée) Chaque ligne d'honoraires est d'une seule unité ; son prix TTC vaut son montant hors taxe × (1 + taux), arrondi au centime ; au temps passé, le hors taxe de la ligne (heures × taux, arrondi) passe au TTC en une fois. Une ligne seule retombe pile sur le hors taxe de la lettre ; une facture de plusieurs lignes au même taux peut s'en écarter d'un centime par paire de lignes au plus (deux forfaits de 20,83 € HT : 41,67 € HT au lieu de 41,66 €).
- b) La lettre fixe des montants TTC, que la facture reprend sans arrondi.
- c) Les factures d'un cabinet se calculent depuis le hors taxe, à part du calcul de toutes les ventes de PILIQI.

**QW29-10 · Débours d'un cabinet.** PILIQI ne peut pas vérifier qu'un débours a été payé sous le mandat du client, sur une pièce à son nom.
- a) (appliquée) La ligne « Débours » n'est jamais refusée ; son aide rappelle les conditions et que, sinon, la somme est un frais avec TVA, que le client ait ou non une lettre de mission.
- b) La lettre de mission porte un mandat de débours, sans lequel la ligne est refusée ; à n'ouvrir qu'après la relecture de l'ordonnance n° 45-2138, art. 22, sur Légifrance (W29-1), qui interdit à l'expert-comptable de manier les fonds de son client hors de quelques exceptions.

## Questions closes (plus soumises à l'éditeur)

**QW29-4 · Facture d'honoraires avant la vérification à l'Ordre.** Close : par les décisions de l'éditeur du 23/12 (lot W30), le cabinet ne travaille et ne facture dans PILIQI qu'avec ses clients liés, et un cabinet non vérifié n'invite, ne lie ni ne lit aucun client (`cabinets.md` l. 31) ; il ne facture donc personne dans PILIQI avant sa vérification. Aucune ligne de cette proposition ne change pour elle ; le cas d'un cabinet radié ou suspendu reste à relire sur Légifrance avant le lot (W29-1).

**QW29-5 · Lettre et honoraires du foyer fiscal d'un dirigeant.** Close : tranchée par la décision de l'éditeur du 23/12 (le cabinet ne facture dans PILIQI ses honoraires qu'à ses clients liés ; un client hors de PILIQI n'y a ni fiche client ni facture). `missions-du-cabinet.md` l. 47 dit que la lettre et les honoraires du foyer se tiennent hors de PILIQI, sans fiche client ni facture dans un établissement du cabinet ; le sort du dossier du foyer lui-même reste la question Q10 de W30.
"""


def bloc(e):
    lignes = [f"### `{e['fichier']}` · ligne {e['ligne']}", "", f"Raison : {e['raison']}", ""]
    if e["ligne"] != "fin":
        lignes += ["Avant :", "", "> " + e["avant"].strip(), ""]
    lignes += ["Après :" if e["ligne"] != "fin" else "Ajout à la fin du fichier :", "", "> " + e["apres"].strip(), ""]
    return "\n".join(lignes)


def nouveau_texte(depot, f):
    lignes = (depot / f).read_text(encoding="utf-8").split("\n")
    avant_n = len("\n".join(lignes))
    fins = []
    for e in entrees:
        if e["fichier"] != f:
            continue
        if e["ligne"] == "fin":
            fins.append(e["apres"])
        else:
            lignes[e["ligne"] - 1] = e["apres"]
    if fins:
        lignes = lignes[:-1] + fins + [""] if lignes[-1] == "" else lignes + fins
    return avant_n, len("\n".join(lignes))


def main():
    fichiers = []
    for e in entrees:
        if e["fichier"] not in fichiers:
            fichiers.append(e["fichier"])
    import subprocess
    depot = Path("/home/user/piliqiediteur")
    commit = subprocess.run(["git", "-C", str(depot), "rev-parse", "--short=8", "HEAD"], capture_output=True, text=True, check=True).stdout.strip()
    tailles = []
    marges = {}
    for f in fichiers:
        if not f.startswith(".claude/rules/"):
            continue
        avant_n, apres_n = nouveau_texte(depot, f)
        marges[f] = 40000 - apres_n
        if apres_n > 38000:
            tailles.append(f"`{f.replace('.claude/rules/', '')}` passe de {avant_n:,} à {apres_n:,}".replace(",", " "))
    tete = TETE.format(
        commit=commit,
        tailles=" ; ".join(tailles),
        n_r=len(remplacees),
        n_a=len(ajoutees),
        n_f=len(fichiers),
        fichiers=", ".join(f"`{f.replace('.claude/rules/', '')}`" for f in fichiers),
    )
    apres = APRES.format(
        n_r=len(remplacees),
        n_a=len(ajoutees),
        marge_cabinets=f"{marges['.claude/rules/cabinets.md']:,}".replace(",", " ") + " (`cabinets.md`)",
        marge_lois=f"{marges['.claude/rules/lois-a-relire.md']:,}".replace(",", " ") + " (`lois-a-relire.md`)",
    )
    corps = ["## Les lignes, une par une", ""]
    for e in entrees:
        corps.append(bloc(e))
    texte = tete + "\n" + SENS + "\n" + "\n".join(corps) + "\n" + apres
    (DOSSIER / "proposition.md").write_text(texte, encoding="utf-8")
    print(len(texte.split("\n")), "lignes écrites")


main()

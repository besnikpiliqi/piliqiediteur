# W29 · Le propriétaire vend par défaut : nouveau texte des règles

Décision de l'éditeur (22/12), mot pour mot : « Nouveaux noms : « Je facture moi-même ici », ca il faut enlever car c est n importe quoi meme pour les autres societes, donc tu enleve pour tout le monde, donc le proprietaire doit pouvoir vendre par defaut et apres lui coche les autorisation pour les autres membres. et un cabinet doit facturer selon comme font tout expert comptable. »

Proposition lue au commit `3ca2e9b3`, corrigée après les deux relectures adverses (`relecture-1.md`, `relecture-2.md`), dont la réponse à chacun des 27 défauts est dans `reponses-aux-relectures.md`, puis après les deux vérifications finales (`verifs/verification-finale-1.md`, `verifs/verification-finale-2.md`) et selon les corrections décidées à leur suite, vérifiées dans `verifs/verification-corrections-finales-tour1.md`, dont les trois défauts (N1 à N3) sont corrigés ensuite (`caisse-et-clotures.md` l. 18 et 40, tableau des marques, tests du cahier et ce paragraphe). `reponses-aux-relectures.md`, écrit avant elles, ne les suit pas ; là où il diffère, elles, `proposition.json` et ce texte priment : la l. 47 du foyer fiscal (relecture 2, N6), la rétractation, qui n'est plus écrite (N7), les sources de la facture du début de période, retirées de la l. 28 (N10), et QW29-4 et QW29-5 (N9), closes (ci-dessous, « Questions closes »). Chaque « avant » de `proposition.json` est la ligne lue mot pour mot, chaque « après » la ligne entière, au même numéro. Rien n'est appliqué : Claude applique.

## En bref

- **36 lignes remplacées** et **3 lignes ajoutées à la fin** de leur fichier, dans 20 fichiers : `CLAUDE.md`, `comptes-et-equipe.md`, `caisse-et-clotures.md`, `isolation-et-lectures.md`, `achats-et-stock.md`, `prix-et-tva.md`, `paiements-et-avoirs.md`, `integrations-et-paiement-en-ligne.md`, `societe-et-etablissements.md`, `tableau-de-bord.md`, `demonstration.md`, `emails-audit-fichiers.md`, `inscription-et-verification.md`, `administration-de-l-editeur.md`, `cabinets.md`, `equipe-du-cabinet.md`, `production-comptable-du-cabinet.md`, `missions-du-cabinet.md`, `lois-a-relire.md`, `.claude/feuille-de-route.md`.
- Plus aucune « moi-même ici » dans les règles, `CLAUDE.md` et la feuille de route (contrôlé sur la copie en mémoire) ; les autres tournures relues (« s'il y vend », « ne vend que », « ne vend pas », « sans vendre », « Votre vente », « Votre facturation », « étape de vente »…) ne restent que pour un administrateur ou dans le texte nouveau.
- Aucune ligne ajoutée ni retirée au milieu d'un fichier ; indentation et puce gardées ; chaque fichier de règles sous 40 000 caractères, comptés en caractères avec `len()` sur le texte lu en UTF-8 (`cabinets.md` passe de 39 471 à 39 463 ; `lois-a-relire.md` passe de 38 108 à 39 611).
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

## Sens retenu, conséquence par conséquence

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

## Les lignes, une par une

### `CLAUDE.md` · ligne 107

Raison : Rappel qui vaut partout : la case disparaît ; le propriétaire vend d'office et coche les autorisations des autres (décision de l'éditeur) ; dans un cabinet, seule la caisse personnelle manque, le registre sécurisé et ses clôtures restant (caisse-et-clotures.md, l. 16 et 17).

Avant :

> - Le propriétaire ne vend que dans les établissements où il a coché « Je vends moi-même ici » (« Je facture moi-même ici » dans un cabinet) (`comptes-et-equipe.md`, `cabinets.md`).

Après :

> - Le propriétaire vend, facture et encaisse d'office dans chaque établissement de sa société, sans rien cocher (dans un cabinet, il y facture, sans caisse personnelle, son registre sécurisé et ses clôtures restant), et coche les autorisations des autres comptes (`comptes-et-equipe.md`, `cabinets.md`).

### `.claude/rules/comptes-et-equipe.md` · ligne 32

Raison : Définition du propriétaire : la vente rejoint « tous les droits » ; il coche les autorisations des autres (décision de l'éditeur). Les règles disent tantôt « le propriétaire ou un compte autorisé à vendre », tantôt « un compte autorisé à vendre » seul : la phrase finale dit une fois pour toutes que le second le comprend, cabinet compris (relecture 1, N8).

Avant :

> - Propriétaire : une société a un seul propriétaire, même quand elle a plusieurs associés ou cogérants, les autres étant administrateurs ; il supervise et contrôle la société et chacun de ses établissements ; il y a tous les droits sans qu'aucune autorisation ne lui soit demandée, et ne vend que dans les établissements où il a coché « Je vends moi-même ici ».

Après :

> - Propriétaire : une société a un seul propriétaire, même quand elle a plusieurs associés ou cogérants, les autres étant administrateurs ; il supervise et contrôle la société et chacun de ses établissements ; il y a tous les droits sans qu'aucune autorisation ne lui soit demandée, vente comprise, et coche celles des autres comptes ; dans les règles, « un compte autorisé à vendre » (« à encaisser », « à y facturer ») le comprend toujours.

### `.claude/rules/comptes-et-equipe.md` · ligne 33

Raison : La case, son geste, son mot de passe redemandé, ses trois écrans et son décochage disparaissent ; ce qu'elle donnait (autorisations de vente, caisse personnelle, ventes à son nom, « Vendeurs ») devient d'office dans chaque établissement d'une entreprise (décision de l'éditeur). La trace au journal des événements que portait le geste de la case est reprise au passage de la propriété (l. 103), seul moment où le propriétaire qui vend change.

Avant :

> - « Je vends moi-même ici » : il la coche seul, en redonnant son mot de passe, pour chaque établissement qu'il gère sur la page du lien d'inscription, à la création d'un établissement ou dans « Équipe de l'établissement », et la décoche quand sa caisse personnelle, s'il en a une, y est fermée ; chaque geste s'inscrit au journal d'audit et au journal des événements de l'établissement. Cochée, elle lui donne dans cet établissement les autorisations de vente (créer et émettre un ticket ou une facture, enregistrer un encaissement, utiliser un bon d'avoir, vendre sans stock) et une caisse personnelle ; ses ventes sont à son nom, comme celles de tout vendeur, et comptent au tableau de bord « Vendeurs », hors d'un établissement d'un cabinet. Dans un établissement d'un cabinet d'expertise comptable, elle se dit « Je facture moi-même ici » et lui donne l'autorisation « Facturer » (créer et émettre une facture, enregistrer un encaissement), sans ticket, bon d'avoir, vente sans stock ni caisse personnelle (voir « Cabinets d'expertise comptable », « Ce que voit un cabinet ») (décision de Claude, option recommandée).

Après :

> - Vente : dans chaque établissement de sa société, hors d'un établissement d'un cabinet, il a d'office, sans case ni geste, les autorisations de vente (créer et émettre un ticket ou une facture, enregistrer un encaissement, utiliser un bon d'avoir, vendre sans stock) et une caisse personnelle, comme celle de tout vendeur ; ses ventes et ses encaissements sont à son nom et comptent au tableau de bord « Vendeurs ».

### `.claude/rules/comptes-et-equipe.md` · ligne 34

Raison : L'ancienne ligne (le propriétaire qui ne vend pas) n'a plus lieu d'être ; sa place reçoit la règle du cabinet, avec la définition de « Facturer », qui n'était écrite que dans la ligne de la case et doit survivre (décision de l'éditeur ; le nom et le contenu de « Facturer » restent la décision de Claude déjà marquée à l'ancienne l. 33, sans « option recommandée » : sa question, QW28-4, est close par la décision de l'éditeur du 22/12, qui ne rejette que le nom « Je facture moi-même ici » (vérification finale 1, D1)).

Avant :

> - Dans un établissement où elle n'est pas cochée, il n'y crée ni n'y émet aucun ticket ni aucune facture, n'y enregistre aucun encaissement, n'y utilise aucun bon d'avoir, n'y ouvre pas la caisse et n'y a pas de caisse personnelle.

Après :

> - Dans un établissement d'un cabinet d'expertise comptable, il a d'office l'autorisation « Facturer » (créer et émettre une facture, enregistrer un encaissement), sans ticket, bon d'avoir, vente sans stock ni caisse personnelle (voir « Cabinets d'expertise comptable », « Ce que voit un cabinet ») (« Facturer » : décision de Claude).

### `.claude/rules/comptes-et-equipe.md` · ligne 35

Raison : « s'il y vend » supposait un propriétaire qui peut ne pas vendre.

Avant :

> - Il contre-passe un paiement saisi par erreur, le bon paiement étant enregistré, comme tout encaissement, par un compte autorisé à vendre dans cet établissement, lui-même s'il y vend ; il envoie et relance un document émis, clôture la journée et ferme la caisse d'un vendeur, hors d'un établissement d'un cabinet, qui n'a ni caisse ni bouton de clôture (voir « Caisse et clôtures ») ; il fait les avoirs et les devis ; il note les preuves d'exonération et les bordereaux de détaxe.

Après :

> - Il contre-passe un paiement saisi par erreur, le bon paiement étant enregistré, comme tout encaissement, par lui-même ou par un compte autorisé à vendre dans cet établissement ; il envoie et relance un document émis, clôture la journée et ferme la caisse d'un vendeur, hors d'un établissement d'un cabinet, qui n'a ni caisse ni bouton de clôture (voir « Caisse et clôtures ») ; il fait les avoirs et les devis ; il note les preuves d'exonération et les bordereaux de détaxe.

### `.claude/rules/comptes-et-equipe.md` · ligne 54

Raison : Seule la réserve de la case s'efface ; il coche toujours toutes les autorisations des autres (décision de l'éditeur).

Avant :

> - Le propriétaire coche toutes les autorisations, y compris celles de vente, qu'il n'exerce lui-même que là où il a coché « Je vends moi-même ici », hors les graphiques du tableau de bord, qui ne se cochent jamais à un vendeur ni à un observateur (la base le refuse) ; un responsable ne coche jamais au-delà des siennes.

Après :

> - Le propriétaire coche toutes les autorisations, y compris celles de vente, qu'il a lui-même d'office, hors les graphiques du tableau de bord, qui ne se cochent jamais à un vendeur ni à un observateur (la base le refuse) ; un responsable ne coche jamais au-delà des siennes.

### `.claude/rules/comptes-et-equipe.md` · ligne 92

Raison : La garde de la base ne lit plus une case : le propriétaire vend tant qu'il l'est ; l'ancien propriétaire, devenu administrateur, n'a la vente que cochée (comptes-et-equipe.md, l. 38).

Avant :

> - Ventes : chaque vente enregistre l'établissement où elle est faite, avec son SIRET, et le compte qui l'a faite, autorisé à vendre dans cet établissement à ce moment, avec le nom de la personne : le propriétaire seulement dans un établissement où « Je vends moi-même ici » était cochée au moment de la vente, jamais un expert-comptable de la société ni, dans un établissement d'un client, un compte d'un cabinet ; la base refuse toute autre vente et tout autre encaissement en leur nom.

Après :

> - Ventes : chaque vente enregistre l'établissement où elle est faite, avec son SIRET, et le compte qui l'a faite, autorisé à vendre dans cet établissement à ce moment, avec le nom de la personne : le propriétaire dans chaque établissement de sa société tant qu'il en est le propriétaire, jamais un expert-comptable de la société ni, dans un établissement d'un client, un compte d'un cabinet ; la base refuse toute autre vente et tout autre encaissement en leur nom, comme au nom d'un ancien propriétaire à qui la vente n'est pas cochée.

### `.claude/rules/comptes-et-equipe.md` · ligne 93

Raison : Phrase de l'éditeur gardée mot pour mot (sans marque) ; seule change la clause du propriétaire, qui ne « vend lui-même » plus « dans plusieurs » mais dans chaque établissement. L'assouplissement que proposait la première version (« une caisse à la fois » limitée à la caisse personnelle, paiements « Hors des caisses » notés partout, membre du cabinet ôté) devient la question QW29-6, son option a gardant la règle (relectures 1, B3, et 2, B1 ; organisation-du-travail.md : une recommandation ne remplace jamais une décision de l'éditeur déjà écrite).

Avant :

> - Caisse : un compte autorisé à vendre n'encaisse que dans un établissement à la fois ; un administrateur ou un membre du cabinet autorisé à vendre dans plusieurs établissements, comme le propriétaire qui vend lui-même dans plusieurs, ferme sa caisse d'un établissement avant d'encaisser dans un autre ; une personne qui a un compte dans deux établissements peut avoir une caisse ouverte avec chacun.

Après :

> - Caisse : un compte autorisé à vendre n'encaisse que dans un établissement à la fois ; un administrateur ou un membre du cabinet autorisé à vendre dans plusieurs établissements, comme le propriétaire, qui vend dans chaque établissement, ferme sa caisse d'un établissement avant d'encaisser dans un autre ; une personne qui a un compte dans deux établissements peut avoir une caisse ouverte avec chacun.

### `.claude/rules/comptes-et-equipe.md` · ligne 103

Raison : Plus de décochage ni de case à recocher. L'attente des caisses (phrase de l'éditeur, gardée) ne vaut que pour une entreprise ; ce qui vaut pour tous, cabinet compris (equipe-du-cabinet.md, l. 58), est dit à part (relecture 1, N1). Verrou : seuls les gestes du compte du propriétaire en exercice le prennent, par une fonction de la base, puisque verrouiller une ligne demande le droit de la modifier (tables-de-la-base.md, l. 165 à 167), et d'abord, comme cabinets.md, l. 42 (relecture 1, B2 ; relecture 2, N1). Journal des événements : la trace que portait la case revient au seul moment où le propriétaire qui vend change (relecture 2, N2). Une caisse vide ne retient ni la demande ni le passage de la propriété (caisse-et-clotures.md, l. 40) : renvoi court après « soient fermées » (vérification finale 1, D2). Caisse gardée du nouveau propriétaire : QW29-8.

Avant :

> - Elle attend que toutes les caisses personnelles du propriétaire soient fermées ; quand elle passe, chaque « Je vends moi-même ici » (« Je facture moi-même ici » dans un cabinet) se décoche, le nouveau propriétaire la cochant lui-même là où il vend ou facture.

Après :

> - Dans une entreprise, elle attend que toutes les caisses personnelles du propriétaire soient fermées (une caisse vide se fermant d'elle-même : voir « Caisse et clôtures »). Dans toute société, cabinet compris, quand elle passe, le nouveau propriétaire vend d'office dans chaque établissement (dans un cabinet, y facture), sans rien cocher, et garde la caisse qu'il avait déjà ouverte ; elle s'inscrit au journal des événements de chaque établissement, avec le nom de l'ancien et du nouveau propriétaire, sans nommer aucun autre établissement. Elle verrouille d'abord la ligne de la société, avant toute autre écriture ; chaque vente (ticket ou facture), encaissement ou ouverture de caisse du compte du propriétaire relit d'abord, avant toute autre écriture, sous un verrou partagé de cette ligne posé par une fonction de la base faite pour cela (voir « Tables de la base », « Verrous »), qu'il en est encore le propriétaire, et les gestes des autres comptes ne prennent pas ce verrou ; ainsi aucun geste de l'ancien propriétaire ne passe après elle, chaque paire avec son test du groupe `concurrence` (caisse gardée : décision de Claude, option recommandée ; verrou et journal : décision de Claude).

### `.claude/rules/comptes-et-equipe.md` · ligne 107

Raison : Dans un cabinet, l'autorisation de vente s'appelle « Facturer » ; l'ancien propriétaire la perd et le nouveau la lui coche s'il le veut.

Avant :

> - L'ancien propriétaire devient administrateur, avec toutes les autorisations d'établissement sauf celles de vente et toutes celles de la société (dans un cabinet, membre du cabinet, qui garde ses rôles, reçoit la consultation de chaque dossier où il n'en a aucun et, dans les établissements du cabinet, toutes les autorisations d'établissement sauf celles de vente), garde son identifiant et ne se connecte plus qu'avec lui.

Après :

> - L'ancien propriétaire devient administrateur, avec toutes les autorisations d'établissement sauf celles de vente et toutes celles de la société (dans un cabinet, membre du cabinet, qui garde ses rôles, reçoit la consultation de chaque dossier où il n'en a aucun et, dans les établissements du cabinet, toutes les autorisations d'établissement sauf « Facturer »), garde son identifiant et ne se connecte plus qu'avec lui.

### `.claude/rules/caisse-et-clotures.md` · ligne 18

Raison : La caisse personnelle du propriétaire ne naît plus de la case ; aucune clôture ni aucun ticket Z n'est propre à une caisse personnelle (l. 16, 17, 38, 48 inchangées). Le refus d'une seconde caisse n'avait aucun message (relecture 2, N3) : celui du code existant est repris, « magasin » devenant « établissement » ; il ne nomme que l'établissement de la caisse ouverte du compte lui-même, lecture permise (isolation-et-lectures.md, l. 67). Une caisse vide ne retient pas ce refus (l. 40) : renvoi court (vérification finale 1, D2), écrit « voir ci-dessous, « Fermer ma caisse » », la l. 40 étant dans ce fichier même, dont « Caisse et clôtures » est le titre ; le dépôt renvoie ainsi dans un même fichier (place-des-documents.md, l. 20 : « ci-dessus ») (vérification des corrections finales, tour 1, N2). Question QW29-7.

Avant :

> - Le propriétaire qui a coché « Je vends moi-même ici » dans un établissement, hors d'un établissement d'un cabinet, y a une caisse personnelle à son nom, ouverte dans un seul établissement à la fois, comme un administrateur autorisé à vendre ; ses ventes et ses encaissements sont à son nom (voir « Comptes et équipe »).

Après :

> - Le propriétaire a, dans chaque établissement de sa société, hors d'un établissement d'un cabinet, une caisse personnelle à son nom, ouverte dans un seul établissement à la fois, comme un administrateur autorisé à vendre ; ses ventes et ses encaissements sont à son nom (voir « Comptes et équipe »). Pour lui comme pour tout compte autorisé à vendre dans plusieurs établissements, ouvrir sa caisse ou encaisser dans un établissement quand sa caisse est ouverte dans un autre (une caisse vide se fermant d'elle-même : voir ci-dessous, « Fermer ma caisse ») est refusé : « Fermez d'abord votre caisse de [établissement] : vous n'encaissez que dans un établissement à la fois. », le nom étant celui de l'établissement de sa propre caisse, que le compte voit (voir « Isolation des sociétés et des établissements, lectures permises hors portée ») (message : décision de Claude, option recommandée).

### `.claude/rules/caisse-et-clotures.md` · ligne 40

Raison : Une caisse ouverte sans rien dedans ne se ferme pas par le bouton, grisé : elle bloquait jusqu'à son minuit l'encaissement ailleurs et la transmission, cas courant quand le propriétaire vend partout (relecture 2, N3). Le bouton grisé ne change pas ; la caisse vide se ferme d'elle-même au changement d'établissement, à la demande de transmission ou au passage de la propriété : la demande, qui exige les caisses personnelles du propriétaire fermées (comptes-et-equipe.md, l. 106, décision de l'éditeur gardée mot pour mot), n'est plus retenue par une caisse vide (vérification finale 1, D2). Concurrence (protocole, point 3) : la fonction verrouille la ligne de la caisse avant de lire qu'elle est vide, et chaque geste qui écrit dans la caisse relit sous un verrou partagé de cette ligne qu'elle est ouverte ; une vente ou un encaissement concurrent passe donc avant la fermeture, qui voit alors un mouvement et ne ferme rien, ou après elle, et il est refusé : rien ne s'écrit dans une caisse fermée (tables-de-la-base.md, l. 166 pour le geste, dans sa propre portée, et l. 167 pour la fonction, la caisse d'un autre établissement étant d'une autre portée). Le verrou porte « décision de Claude », sans question, comme à comptes-et-equipe.md, l. 103 (vérification des corrections finales, tour 1, N3). Question QW29-7.

Avant :

> - Le bouton « Fermer ma caisse » reste toujours visible ; sans vente, encaissement ni mouvement d'espèces à fermer, il est grisé, avec la bulle « Aucune vente, aucun encaissement ni aucun mouvement d'espèces à fermer. » (décision de Claude, option recommandée).

Après :

> - Le bouton « Fermer ma caisse » reste toujours visible ; sans vente, encaissement ni mouvement d'espèces à fermer, il est grisé, avec la bulle « Aucune vente, aucun encaissement ni aucun mouvement d'espèces à fermer. » ; une caisse ouverte ainsi vide ne retient ni l'ouverture de la caisse de son compte ou un encaissement dans un autre établissement, ni la demande de transmission de la propriété, ni le passage de la propriété : elle se ferme alors d'elle-même, dans la même transaction, avec la mention « fermée automatiquement » sur son relevé, par une fonction de la base faite pour cela, qui verrouille la ligne de la caisse avant de la lire (voir « Tables de la base », « Verrous ») et ne ferme qu'une caisse sans aucun mouvement, de ce compte ou, au passage de la propriété, de l'ancien propriétaire ; chaque geste qui écrit dans une caisse personnelle (vente, encaissement, mouvement d'espèces) relit, sous un verrou partagé de sa ligne, qu'elle est encore ouverte (décision de Claude, option recommandée ; verrous : décision de Claude).

### `.claude/rules/isolation-et-lectures.md` · ligne 67

Raison : Isolation (protocole, point 2) : la caisse vide qui se ferme d'elle-même (caisse-et-clotures.md, l. 40) est une écriture dans un autre établissement, et l'attente du passage de la propriété lit les caisses du propriétaire dans tous les établissements ; la liste des lectures permises hors portée est fermée : les deux cas y sont écrits, filtrés sur le compte et la caisse, sans nom d'établissement pour qui accepte ; le renvoi nomme le thème par son titre, « Caisse et clôtures » (vérification finale 1, D6). Questions QW29-7 et QW29-8.

Avant :

> - Caisses : les caisses encore ouvertes d'un compte autorisé à vendre dans les autres établissements de sa société (une caisse à la fois).

Après :

> - Caisses : les caisses encore ouvertes d'un compte autorisé à vendre dans les autres établissements de sa société (une caisse à la fois) ; au passage de la propriété (transmission ou transfert forcé), les caisses encore ouvertes du propriétaire, dont qui accepte la propriété ne lit que l'existence, sans nom d'établissement ; une caisse ouverte vide de ce compte ou de l'ancien propriétaire se ferme dans un autre établissement par la seule fonction de la base faite pour cela (voir « Caisse et clôtures ») (passage de la propriété et caisse vide : décision de Claude, option recommandée).

### `.claude/rules/achats-et-stock.md` · ligne 68

Raison : « Vendre sans stock » : le propriétaire l'a d'office partout, comme les responsables.

Avant :

> - les responsables de l'établissement le sont toujours ; le propriétaire l'est dans un établissement où il a coché « Je vends moi-même ici », jamais ailleurs ; pour les autres, cette autorisation n'est jamais précochée, et un cabinet lié ne l'a jamais ;

Après :

> - les responsables de l'établissement et le propriétaire le sont toujours ; pour les autres, cette autorisation n'est jamais précochée, et un cabinet lié ne l'a jamais ;

### `.claude/rules/prix-et-tva.md` · ligne 69

Raison : Remises et prix d'un service : la réserve de la case s'efface.

Avant :

> - Les responsables de l'établissement et le propriétaire l'ont toujours (le propriétaire, sur une ligne de ticket ou de facture, seulement dans un établissement où il a coché « Je vends moi-même ici »).

Après :

> - Les responsables de l'établissement et le propriétaire l'ont toujours.

### `.claude/rules/paiements-et-avoirs.md` · ligne 31

Raison : Qui encaisse : le propriétaire encaisse dans chaque établissement ; « leurs paiements étant à leur nom » vise les deux sujets (relecture 1, N8) ; l'exception du paiement en ligne, sans vendeur, reste.

Avant :

> - Un compte autorisé à vendre dans l'établissement, le propriétaire seulement dans un établissement où il a coché « Je vends moi-même ici », ses paiements étant alors à son nom, comme ceux de tout vendeur ; ailleurs, il n'encaisse pas (voir « Comptes et équipe »). Seule exception : un paiement en ligne, et la contre-passation que PILIQI en fait quand le prestataire retire la somme, s'enregistrent au nom de l'établissement, sans vendeur (voir « Paiement en ligne » ; contre-passation : décision de Claude).

Après :

> - Un compte autorisé à vendre dans l'établissement et le propriétaire dans chaque établissement de sa société, leurs paiements étant à leur nom, comme ceux de tout vendeur (voir « Comptes et équipe »). Seule exception : un paiement en ligne, et la contre-passation que PILIQI en fait quand le prestataire retire la somme, s'enregistrent au nom de l'établissement, sans vendeur (voir « Paiement en ligne » ; contre-passation : décision de Claude).

### `.claude/rules/integrations-et-paiement-en-ligne.md` · ligne 34

Raison : Seule la clause du propriétaire change (le reste de la ligne relève du lot W30) : il crée et retire le lien de paiement dans chaque établissement.

Avant :

> - Le créent et le retirent les comptes autorisés à encaisser dans l'établissement, le propriétaire seulement là où il a coché « Je vends moi-même ici » ; il part avec l'e-mail de la facture ou de sa relance, par qui peut l'envoyer, case « Joindre le lien de paiement en ligne » cochée par défaut ; s'il n'y en a pas, il se crée avec l'envoi, sous le jeton de l'envoi, pour qui peut le créer ; il se copie (décision de Claude, option recommandée). Dans la fenêtre du paiement d'une facture (« Nouveau paiement »), le mode « Paiement en ligne », offert à qui peut créer le lien, ouvre la fenêtre du lien, la même que « Lien de paiement » de la facture : elle montre le restant dû, le lien et son QR code, fait par PILIQI sans aucun service extérieur, que le client scanne sur place avec l'appareil photo de son téléphone pour arriver sur la page du lien, avec « Copier le lien » et « Envoyer par e-mail », qui envoie au client le lien et son QR code ; rien ne s'enregistre avant la confirmation de Stripe. L'e-mail, « Payer la facture [numéro] en ligne », part à l'adresse du client de la facture, modifiable, avec le lien et son QR code en image jointe, sous le jeton de l'envoi, se garde dans les envois de la facture et compte dans les plafonds ; il ne joint le PDF de la facture, et ne compte alors comme son envoi, que si elle n'est encore partie au client ni par e-mail ni par la plateforme agréée et que le client n'a pas demandé ses factures sur papier, car la facture se remet dès la vente, jamais après le paiement (code de commerce, L. 441-9, I), et, pour un service de 25,00 € TTC ou plus à un particulier, avant le paiement (arrêté n° 83-50/A du 03/10/1983) ; sans PDF, c'est un envoi de nature `lien_paiement`. Dès que Stripe confirme le paiement d'un lien parti par e-mail, PILIQI envoie de lui-même, à la dernière adresse où ce lien est parti, « Paiement reçu : facture [numéro] », avec le reçu de ce paiement en PDF, au nom de l'établissement, sans membre, sous le jeton du paiement, gardé dans les envois de la facture comme l'envoi d'un document et compté dans le plafond de l'établissement ; un lien payé sur place, sans e-mail, n'envoie rien de lui-même (décision de Claude). Le lien paie toujours tout le restant dû, sans montant saisi, et « Paiement en ligne » se choisit seul : une part d'un autre mode s'enregistre avant ou après, le lien proposant ce qui reste (décision de Claude, option recommandée). Ouverte, la fenêtre suit le paiement : « En attente du paiement », puis « Payé le JJ/MM à HH:MM » dès que Stripe le confirme, en relisant l'état du lien toutes les cinq secondes, au plus quinze minutes. Sans « Paiement par lien », le mode ne se montre pas ; avec elle et sans compte connecté, il se montre grisé : « Le paiement en ligne demande un compte Stripe connecté : le propriétaire le connecte dans « Intégrations ». ».

Après :

> - Le créent et le retirent les comptes autorisés à encaisser dans l'établissement, le propriétaire dans chaque établissement ; il part avec l'e-mail de la facture ou de sa relance, par qui peut l'envoyer, case « Joindre le lien de paiement en ligne » cochée par défaut ; s'il n'y en a pas, il se crée avec l'envoi, sous le jeton de l'envoi, pour qui peut le créer ; il se copie (décision de Claude, option recommandée). Dans la fenêtre du paiement d'une facture (« Nouveau paiement »), le mode « Paiement en ligne », offert à qui peut créer le lien, ouvre la fenêtre du lien, la même que « Lien de paiement » de la facture : elle montre le restant dû, le lien et son QR code, fait par PILIQI sans aucun service extérieur, que le client scanne sur place avec l'appareil photo de son téléphone pour arriver sur la page du lien, avec « Copier le lien » et « Envoyer par e-mail », qui envoie au client le lien et son QR code ; rien ne s'enregistre avant la confirmation de Stripe. L'e-mail, « Payer la facture [numéro] en ligne », part à l'adresse du client de la facture, modifiable, avec le lien et son QR code en image jointe, sous le jeton de l'envoi, se garde dans les envois de la facture et compte dans les plafonds ; il ne joint le PDF de la facture, et ne compte alors comme son envoi, que si elle n'est encore partie au client ni par e-mail ni par la plateforme agréée et que le client n'a pas demandé ses factures sur papier, car la facture se remet dès la vente, jamais après le paiement (code de commerce, L. 441-9, I), et, pour un service de 25,00 € TTC ou plus à un particulier, avant le paiement (arrêté n° 83-50/A du 03/10/1983) ; sans PDF, c'est un envoi de nature `lien_paiement`. Dès que Stripe confirme le paiement d'un lien parti par e-mail, PILIQI envoie de lui-même, à la dernière adresse où ce lien est parti, « Paiement reçu : facture [numéro] », avec le reçu de ce paiement en PDF, au nom de l'établissement, sans membre, sous le jeton du paiement, gardé dans les envois de la facture comme l'envoi d'un document et compté dans le plafond de l'établissement ; un lien payé sur place, sans e-mail, n'envoie rien de lui-même (décision de Claude). Le lien paie toujours tout le restant dû, sans montant saisi, et « Paiement en ligne » se choisit seul : une part d'un autre mode s'enregistre avant ou après, le lien proposant ce qui reste (décision de Claude, option recommandée). Ouverte, la fenêtre suit le paiement : « En attente du paiement », puis « Payé le JJ/MM à HH:MM » dès que Stripe le confirme, en relisant l'état du lien toutes les cinq secondes, au plus quinze minutes. Sans « Paiement par lien », le mode ne se montre pas ; avec elle et sans compte connecté, il se montre grisé : « Le paiement en ligne demande un compte Stripe connecté : le propriétaire le connecte dans « Intégrations ». ».

### `.claude/rules/societe-et-etablissements.md` · ligne 21

Raison : La case n'est plus une modification d'un établissement.

Avant :

> - Dans une société suspendue, résiliée ou révoquée, fermer un établissement reste permis (son statut survit, comme ses clôtures) ; en créer, en rouvrir ou en modifier un (paramètres, activités, « Je vends moi-même ici ») est refusé.

Après :

> - Dans une société suspendue, résiliée ou révoquée, fermer un établissement reste permis (son statut survit, comme ses clôtures) ; en créer, en rouvrir ou en modifier un (paramètres, activités) est refusé.

### `.claude/rules/societe-et-etablissements.md` · ligne 103

Raison : Facture rectificative après correction du SIREN : le propriétaire l'émet dans tout établissement.

Avant :

> - La facture rectificative, émise par un compte autorisé à vendre dans l'établissement (le propriétaire seulement s'il y a coché « Je vends moi-même ici »), porte le nouveau SIREN ; le crédit de l'avoir est réservé à la facture qu'il régularise, puis à sa rectificative, qui ne s'émet qu'après lui, le reçoit dans la transaction signée de son émission et imprime la date de la livraison ou de la prestation d'origine.

Après :

> - La facture rectificative, émise par le propriétaire ou par un compte autorisé à vendre dans l'établissement, porte le nouveau SIREN ; le crédit de l'avoir est réservé à la facture qu'il régularise, puis à sa rectificative, qui ne s'émet qu'après lui, le reçoit dans la transaction signée de son émission et imprime la date de la livraison ou de la prestation d'origine.

### `.claude/rules/tableau-de-bord.md` · ligne 13

Raison : « Vendeurs » : le propriétaire vend dans chaque établissement ; ses ventes comptent comme celles de tout vendeur (il n'y paraît que là où il a vendu) ; un établissement d'un cabinet n'a ni vendeur ni tableau « Vendeurs » (cabinets.md, l. 100 ; relecture 1, N2).

Avant :

> - Vendeurs : les ventes sont faites par les responsables et les vendeurs, par un administrateur ou un observateur seulement si on lui a coché les autorisations de vente, et par le propriétaire seulement dans les établissements où il a coché « Je vends moi-même ici », ses ventes y comptant comme celles de tout vendeur.

Après :

> - Vendeurs : les ventes sont faites par les responsables et les vendeurs, par un administrateur ou un observateur seulement si on lui a coché les autorisations de vente, et par le propriétaire dans chaque établissement de sa société, hors d'un établissement d'un cabinet, ses ventes y comptant comme celles de tout vendeur.

### `.claude/rules/tableau-de-bord.md` · ligne 33

Raison : « À faire » : ses propres ventes et encaissements (à son nom) partout ; ceux de l'équipe restent « À surveiller », comme pour un responsable (suite directe de la décision de l'éditeur, sans marque).

Avant :

> - Le propriétaire y a les ventes et les encaissements de l'équipe à surveiller et, dans un établissement où il a coché « Je vends moi-même ici », les siens à faire, comme tout vendeur ; un compte d'un cabinet lié, qui n'entre jamais dans un établissement d'un client, et un expert-comptable de la société n'en voient rien.

Après :

> - Le propriétaire y a les ventes et les encaissements de l'équipe à surveiller et, dans chaque établissement, les siens à faire, comme tout vendeur ; un compte d'un cabinet lié, qui n'entre jamais dans un établissement d'un client, et un expert-comptable de la société n'en voient rien.

### `.claude/rules/demonstration.md` · ligne 26

Raison : La démonstration suit la règle nouvelle ; ses données fixes suivront (maquette).

Avant :

> - Ce qu'elle montre suit les règles de PILIQI : chaque compte du sélecteur n'y voit que ce que son rôle voit dans le logiciel, le propriétaire ne vendant que dans les établissements où il a coché « Je vends moi-même ici », et ses montants, mentions, numéros et documents, fixes, sont justes ; aucun geste n'y calcule ni n'y enregistre rien.

Après :

> - Ce qu'elle montre suit les règles de PILIQI : chaque compte du sélecteur n'y voit que ce que son rôle voit dans le logiciel, le propriétaire vendant dans chaque établissement de sa société, ou y facturant dans un cabinet, et ses montants, mentions, numéros et documents, fixes, sont justes ; aucun geste n'y calcule ni n'y enregistre rien.

### `.claude/rules/emails-audit-fichiers.md` · ligne 38

Raison : Le geste de la case, qui s'inscrivait au journal d'audit, disparaît ; les entrées déjà écrites restent (ajout seul).

Avant :

> - Journal d'audit : les opérations importantes (factures, paiements, autorisations, liens avec un cabinet, procédures, réglages de la société et paramètres des établissements, leurs activités et la case « Je vends moi-même ici » du propriétaire compris) s'inscrivent au journal d'audit de la société.

Après :

> - Journal d'audit : les opérations importantes (factures, paiements, autorisations, liens avec un cabinet, procédures, réglages de la société et paramètres des établissements, leurs activités comprises) s'inscrivent au journal d'audit de la société.

### `.claude/rules/inscription-et-verification.md` · ligne 71

Raison : L'étape « Votre facturation » ne portait que la case « Je facture moi-même ici » : elle disparaît, comme l'étape « Votre vente » d'une entreprise (relevé de la maquette : L2 se retire, 6 étapes deviennent 5). Plus de « y » qui renverrait à la page du lien d'inscription (relecture 1, N8).

Avant :

> - Un cabinet d'expertise comptable a ses établissements, créés à l'inscription comme ceux de toute société, sans aucune activité, et y facture ses honoraires avec le moteur de vente de toutes les sociétés (numérotation de l'établissement, calcul ligne par ligne, avoirs, paiements, relances, caisse sécurisée et clôtures, facture électronique) ; sa page du lien d'inscription ne montre ni activité ni caisse, son étape de vente s'y appelant « Votre facturation », et qui y facture suit « Cabinets d'expertise comptable » et « Comptes et équipe » (décision de l'éditeur, précisée par Claude, option recommandée).

Après :

> - Un cabinet d'expertise comptable a ses établissements, créés à l'inscription comme ceux de toute société, sans aucune activité, et y facture ses honoraires avec le moteur de vente de toutes les sociétés (numérotation de l'établissement, calcul ligne par ligne, avoirs, paiements, relances, caisse sécurisée et clôtures, facture électronique) ; sa page du lien d'inscription ne montre ni activité, ni caisse, ni étape de vente, son propriétaire facturant d'office dans chaque établissement du cabinet, et qui facture dans ces établissements suit « Cabinets d'expertise comptable » et « Comptes et équipe » (décision de l'éditeur, précisée par Claude, option recommandée).

### `.claude/rules/administration-de-l-editeur.md` · ligne 51

Raison : Le transfert forcé reprend l'attente de la transmission au lieu de fermer d'office : la caisse d'un propriétaire absent se ferme par un responsable ou une personne autorisée à clôturer (caisse-et-clotures.md, l. 39), par la clôture du jour ou à son minuit (l. 38) ; seule une caisse avec un mouvement est attendue ; une caisse vide se ferme d'elle-même, comme à la transmission (caisse-et-clotures.md, l. 40), par la fonction de la base qui ne ferme qu'une caisse sans mouvement, écriture hors de l'établissement courant écrite dans isolation-et-lectures.md, l. 67 ; le message ne nomme aucun établissement. Même verrou et même journal qu'à la transmission (relecture 1, N3 ; relecture 2, N1 et N2). Le renvoi nomme le thème par son titre, « Caisse et clôtures » (vérification finale 1, D6). Question QW29-8.

Avant :

> - Après sept jours, deux opérateurs décident. La récupération change l'adresse de connexion par un lien de confirmation valable 24 heures, remet à zéro la double authentification, retire les appareils de confiance, ferme les sessions. Le transfert forcé propose la propriété au compte que le représentant légal désigne : un administrateur actif, sinon un compte nouveau d'administrateur créé par une invitation pour la personne qu'il nomme (décision de Claude, option recommandée) ; la propriété ne passe, comme à une transmission, que quand ce compte l'accepte avec son propre mot de passe, différent de son identifiant, sa double authentification en service et son adresse contrôlée avec le message unique de « Comptes et équipe » ; l'ancien propriétaire devient administrateur comme à une transmission.

Après :

> - Après sept jours, deux opérateurs décident. La récupération change l'adresse de connexion par un lien de confirmation valable 24 heures, remet à zéro la double authentification, retire les appareils de confiance, ferme les sessions. Le transfert forcé propose la propriété au compte que le représentant légal désigne : un administrateur actif, sinon un compte nouveau d'administrateur créé par une invitation pour la personne qu'il nomme (décision de Claude, option recommandée) ; la propriété ne passe, comme à une transmission, que quand ce compte l'accepte avec son propre mot de passe, différent de son identifiant, sa double authentification en service et son adresse contrôlée avec le message unique de « Comptes et équipe » ; l'ancien propriétaire devient administrateur comme à une transmission, dont le transfert reprend aussi l'attente de la caisse personnelle du propriétaire, s'il en a une ouverte qui n'est pas vide (une caisse vide se ferme d'elle-même : voir « Caisse et clôtures »), jusqu'à sa fermeture par qui ferme la caisse d'un vendeur, par la clôture du jour ou à son minuit (au compte désigné : « La caisse personnelle du propriétaire est encore ouverte : vous accepterez la propriété quand elle sera fermée, au plus tard à la fin de la journée. »), le verrou de la ligne de la société et l'inscription au journal des événements de chaque établissement (voir « Comptes et équipe », « Transmission de la propriété ») (caisse : décision de Claude, option recommandée).

### `.claude/rules/cabinets.md` · ligne 24

Raison : La décision de l'éditeur (« un cabinet doit facturer selon comme font tout expert comptable ») s'écrit comme la sienne, dans la ligne « Établissement et honoraires », déjà « décision de l'éditeur, précisée par Claude » ; le détail est dans production-comptable-du-cabinet.md (relecture 1, N6). Ajout court : cabinets.md est près de 40 000 caractères et le lot W30 le change ensuite.

Avant :

> - Établissement et honoraires : comme toute société, un cabinet naît avec au moins un établissement (son siège, et ses bureaux s'il en a plusieurs), sans aucune activité, et y facture ses honoraires avec le même moteur que toute vente de PILIQI (numérotation de l'établissement, calcul ligne par ligne, avoirs, paiements, relances, caisse sécurisée et clôtures, facture électronique par sa plateforme agréée), sans caisse ni rien de ce que lui retire « Ce que voit un cabinet », ci-dessous (décision de l'éditeur, précisée par Claude, option recommandée).

Après :

> - Établissement et honoraires : comme toute société, un cabinet naît avec au moins un établissement (son siège, et ses bureaux s'il en a plusieurs), sans aucune activité, et y facture ses honoraires comme le font les experts-comptables, avec le même moteur que toute vente de PILIQI (numérotation de l'établissement, calcul ligne par ligne, avoirs, paiements, relances, caisse sécurisée et clôtures, facture électronique par sa plateforme agréée), sans caisse ni rien de ce que lui retire « Ce que voit un cabinet », ci-dessous (décision de l'éditeur, précisée par Claude, option recommandée).

### `.claude/rules/cabinets.md` · ligne 25

Raison : Le propriétaire du cabinet facture d'office dans chaque établissement du cabinet ; la marque de Claude ne vise plus que le nom « Facturer » (le nom « Je facture moi-même ici » disparaît), sans « option recommandée » : sa question, QW28-4, est close par la décision de l'éditeur du 22/12, qui ne rejette que le nom « Je facture moi-même ici » (vérification finale 1, D1).

Avant :

> - Y facturent son propriétaire, là où il coche « Je facture moi-même ici », et les membres du cabinet à qui il y coche l'autorisation « Facturer », sans caisse personnelle (voir « Comptes et équipe ») ; aucun compte d'un cabinet ne vend jamais chez un client (noms : décision de Claude, option recommandée).

Après :

> - Y facturent son propriétaire, d'office, et les membres du cabinet à qui il y coche l'autorisation « Facturer », sans caisse personnelle (voir « Comptes et équipe ») ; aucun compte d'un cabinet ne vend jamais chez un client (« Facturer » : décision de Claude).

### `.claude/rules/equipe-du-cabinet.md` · ligne 15

Raison : « Chacun » comprenait le propriétaire, qui ne se coche rien : il a d'office « Facturer » ; les membres gardent les autorisations cochées par lui.

Avant :

> - Équipe du cabinet : un cabinet n'a ni administrateur, ni responsable, ni vendeur, ni observateur ; il a son propriétaire et les membres du cabinet que celui-ci crée. Chacun travaille dans l'espace du cabinet selon ses rôles, comme dans un vrai cabinet d'expertise comptable, et, dans les établissements du cabinet, avec les autorisations d'établissement que le propriétaire lui y coche, jamais précochées.

Après :

> - Équipe du cabinet : un cabinet n'a ni administrateur, ni responsable, ni vendeur, ni observateur ; il a son propriétaire et les membres du cabinet que celui-ci crée. Chacun travaille dans l'espace du cabinet selon ses rôles, comme dans un vrai cabinet d'expertise comptable ; dans les établissements du cabinet, le propriétaire a d'office tous les droits, « Facturer » compris, et chaque membre les autorisations d'établissement que le propriétaire lui y coche, jamais précochées.

### `.claude/rules/equipe-du-cabinet.md` · ligne 58

Raison : Vocabulaire du cabinet : l'ancien propriétaire perd « Facturer » ; le nouveau la lui coche s'il le veut.

Avant :

> - La propriété d'un cabinet se transmet comme celle d'une société, à un membre du cabinet actif, aux mêmes conditions qu'à un administrateur. L'ancien propriétaire devient membre du cabinet, garde ses rôles, reçoit la consultation de chaque dossier où il n'en a aucun et, dans les établissements du cabinet, toutes les autorisations d'établissement sauf celles de vente.

Après :

> - La propriété d'un cabinet se transmet comme celle d'une société, à un membre du cabinet actif, aux mêmes conditions qu'à un administrateur. L'ancien propriétaire devient membre du cabinet, garde ses rôles, reçoit la consultation de chaque dossier où il n'en a aucun et, dans les établissements du cabinet, toutes les autorisations d'établissement sauf « Facturer ».

### `.claude/rules/equipe-du-cabinet.md` · ligne 65

Raison : Qui émet la facture d'honoraires : le propriétaire d'office (décision de l'éditeur, hors de la marque), les membres avec « Facturer » ; la marque est bornée à ce que Claude a tranché (relecture 1, N6) : la fiche client garde la marque d'origine de la ligne, avec « option recommandée », et « Facturer » la perd, sa question, QW28-4, étant close par la décision de l'éditeur du 22/12, qui ne rejette que le nom « Je facture moi-même ici » (vérification finale 1, D1).

Avant :

> - La fiche client d'un dossier se crée par le propriétaire du cabinet ou par un membre de l'équipe du dossier qui a, dans l'établissement de facturation, l'autorisation de créer un client ; la facture d'honoraires s'émet par un compte autorisé à vendre dans cet établissement, comme toute facture (décision de Claude, option recommandée).

Après :

> - La fiche client d'un dossier se crée par le propriétaire du cabinet ou par un membre de l'équipe du dossier qui a, dans l'établissement de facturation, l'autorisation de créer un client ; la facture d'honoraires s'émet par le propriétaire du cabinet ou par un membre à qui il coche « Facturer » dans cet établissement, comme toute facture (fiche client : décision de Claude, option recommandée ; « Facturer » : décision de Claude).

### `.claude/rules/equipe-du-cabinet.md` · ligne 67

Raison : Facturer comme les experts-comptables : la lettre fixe en hors taxe le montant de chaque période du forfait (mensualités) et le moment de sa facture, et le taux horaire du temps passé, que « Honoraires à facturer » passe au TTC (production-comptable-du-cabinet.md, ligne ajoutée à la fin). Aucun mandat de débours : l'ordonnance n° 45-2138, art. 22, n'est lue que dans le recueil de l'Ordre, donc relue avant le lot (lois-a-relire.md, W29-1) (relecture 2, B2). Aucune rétractation n'est écrite : aucun client particulier n'a de lettre de mission dans PILIQI (décision de l'éditeur du 23/12 ; vérification finale 2, point 1), et W30 relit sur Légifrance le code de la consommation, L. 221-3, avant d'écrire quoi que ce soit sur la rétractation d'une lettre de mission ; le contenu de R. 111-2, connu par extrait seulement, n'est pas écrit (lois-a-relire.md, l. 14) et reste dans W29-1. Le texte nouveau (montants hors taxe) entre sous les marques déjà dans la ligne.

Avant :

> - Lettre de mission (décision de Claude) : au modèle du cabinet, elle porte l'identité du cabinet, son titre suivi de la mention du tableau de l'Ordre de sa circonscription (ordonnance n° 45-2138, art. 18), le client, chaque mission et ce qu'elle comprend, les droits et obligations de chacun (pièces à fournir, délais), le renvoi aux règles professionnelles de l'Ordre, le mandat et son étendue, dont la télétransmission des CA3 par le partenaire EDI de PILIQI, nommé, après l'accord du client, avec leur télérèglement, et les déclarations que le cabinet dépose hors de PILIQI, la durée et son renouvellement, les honoraires (forfait, temps passé, provision, travail en plus, honoraire complémentaire lié à un résultat seulement où l'ordonnance n° 45-2138, art. 24, le permet, périodicité) et le budget de temps, la case de l'article 163, pour un client particulier le médiateur de la consommation du cabinet (code de la consommation, L. 616-1) et, pour la paie, les clauses de l'article 28 du RGPD ; pour une présentation des comptes, aussi la nature et l'objectif de la mission, le référentiel comptable, la répartition des tâches et le fait qu'elle ne vise pas à déceler les fraudes ; un champ vide se signale avant la signature (décret n° 2012-432, art. 151 ; norme professionnelle NP 2300, § 8 et A4) (décision de Claude, option recommandée).

Après :

> - Lettre de mission (décision de Claude) : au modèle du cabinet, elle porte l'identité du cabinet, son titre suivi de la mention du tableau de l'Ordre de sa circonscription (ordonnance n° 45-2138, art. 18), le client, chaque mission et ce qu'elle comprend, les droits et obligations de chacun (pièces à fournir, délais), le renvoi aux règles professionnelles de l'Ordre, le mandat et son étendue, dont la télétransmission des CA3 par le partenaire EDI de PILIQI, nommé, après l'accord du client, avec leur télérèglement, et les déclarations que le cabinet dépose hors de PILIQI, la durée et son renouvellement, les honoraires, en montants hors taxe (forfait, avec le montant de chacune de ses périodes, mois, trimestre ou année, et sa facture au début ou à la fin de chacune, temps passé et son taux horaire, provision, travail en plus, honoraire complémentaire lié à un résultat seulement où l'ordonnance n° 45-2138, art. 24, le permet, périodicité) et le budget de temps, la case de l'article 163, pour un client particulier le médiateur de la consommation du cabinet (code de la consommation, L. 616-1) et, pour la paie, les clauses de l'article 28 du RGPD ; pour une présentation des comptes, aussi la nature et l'objectif de la mission, le référentiel comptable, la répartition des tâches et le fait qu'elle ne vise pas à déceler les fraudes ; un champ vide se signale avant la signature (décret n° 2012-432, art. 151 ; norme professionnelle NP 2300, § 8 et A4) (décision de Claude, option recommandée).

### `.claude/rules/production-comptable-du-cabinet.md` · ligne 28

Raison : Mensualités : chaque période du forfait se propose au montant et à la date de la lettre, sans partage par PILIQI ; la facture du début de période renvoie seulement aux factures répétées (documents-de-vente.md, l. 116 et 117), sans leurs sources, qui appuient la période échue (vérification finale 1, D5) ; la période imprimée et l'exigibilité sous l'option pour les débits (tva-exigible-et-regimes.md, l. 19) (relecture 2, N10). Le texte nouveau entre sous la marque déjà en tête de la ligne. Le montant de la lettre étant hors taxe et toute vente se calculant depuis le TTC, son passage au TTC est réglé par la ligne ajoutée à la fin (« Montants hors taxe des honoraires ») et soumis à l'éditeur (QW29-9) : la première version disait à tort qu'aucune règle d'arrondi n'était nécessaire (relecture 1, B4).

Avant :

> - Honoraires du cabinet (décision de Claude, option recommandée) : la page « Honoraires à facturer » de l'espace du cabinet propose, depuis chaque lettre de mission signée, le forfait de chaque période, la provision que prévoit la lettre, le temps passé d'une mission au temps, le travail en plus convenu par écrit avec le client et l'honoraire complémentaire lié à un résultat fixé d'avance que la lettre prévoit, ces deux derniers saisis par « Ajouter des honoraires » par le propriétaire, le signataire ou le chef de mission du dossier, avec la date et la pièce de l'accord écrit, et inscrits au journal du dossier ; l'honoraire lié à un résultat ne se propose ni ne se saisit jamais sur une mission de tenue, centralisation, ouverture, arrêté, surveillance, redressement ou consolidation des comptabilités, de révision ou d'attestation des comptes, ni sur une mission qui participe à la détermination de l'assiette fiscale ou sociale du client (ordonnance n° 45-2138, art. 2 et 24) ; « Émettre » ouvre la facture préremplie dans l'établissement de facturation du dossier, qu'émet un compte autorisé à y facturer, jamais seule, plusieurs factures prêtes pouvant s'émettre d'un geste, chacune avec son jeton ; « Mettre de côté » demande un motif, et la ligne passe dans l'onglet « Mises de côté », d'où « Remettre à facturer » la rend ; une ligne au temps passé reste « À préciser » jusqu'à ce que « Préciser et émettre » confirme ses heures, lues dans les saisies de temps de la période, au taux de la lettre de mission ; l'onglet « Rentabilité » montre la rentabilité de chaque dossier, à qui peut la lire (voir « Équipe et dossiers du cabinet ») (onglets et noms : décision de Claude, option recommandée).

Après :

> - Honoraires du cabinet (décision de Claude, option recommandée) : la page « Honoraires à facturer » de l'espace du cabinet propose, depuis chaque lettre de mission signée, le forfait de chaque période (au montant et à la date, début ou fin de la période, que fixe la lettre, PILIQI ne le partageant jamais ; chaque mensualité est une facture ordinaire qui imprime sa période « du … au … » (CGI, ann. II, art. 242 nonies A) ; facturée au début de sa période, elle suit la période à échoir d'une facture répétée (voir « Documents de vente », « Factures répétées »), sa TVA, sous l'option pour les débits, étant exigible au mois de sa facture (voir « TVA exigible et régimes de TVA »)), la provision que prévoit la lettre, le temps passé d'une mission au temps, le travail en plus convenu par écrit avec le client et l'honoraire complémentaire lié à un résultat fixé d'avance que la lettre prévoit, ces deux derniers saisis par « Ajouter des honoraires » par le propriétaire, le signataire ou le chef de mission du dossier, avec la date et la pièce de l'accord écrit, et inscrits au journal du dossier ; l'honoraire lié à un résultat ne se propose ni ne se saisit jamais sur une mission de tenue, centralisation, ouverture, arrêté, surveillance, redressement ou consolidation des comptabilités, de révision ou d'attestation des comptes, ni sur une mission qui participe à la détermination de l'assiette fiscale ou sociale du client (ordonnance n° 45-2138, art. 2 et 24) ; « Émettre » ouvre la facture préremplie dans l'établissement de facturation du dossier, qu'émet un compte autorisé à y facturer, jamais seule, plusieurs factures prêtes pouvant s'émettre d'un geste, chacune avec son jeton ; « Mettre de côté » demande un motif, et la ligne passe dans l'onglet « Mises de côté », d'où « Remettre à facturer » la rend ; une ligne au temps passé reste « À préciser » jusqu'à ce que « Préciser et émettre » confirme ses heures, lues dans les saisies de temps de la période, au taux de la lettre de mission ; l'onglet « Rentabilité » montre la rentabilité de chaque dossier, à qui peut la lire (voir « Équipe et dossiers du cabinet ») (onglets et noms : décision de Claude, option recommandée).

### `.claude/rules/production-comptable-du-cabinet.md` · ligne 29

Raison : Désignation précise de chaque prestation (CGI, ann. II, art. 242 nonies A, lu par service-public.gouv.fr, F31808), toutes les natures de la l. 28 comprises (relecture 1, N7). La mention de l'Ordre ne change pas : ce que la première version tirait de l'ordonnance, art. 20 (radiation), et du décret, art. 153 (association de gestion et de comptabilité), lus seulement dans les recueils de l'Ordre, est retiré et relu avant le lot (lois-a-relire.md, W29-1) (relecture 1, B1 ; relecture 2, N4 et N5).

Avant :

> - La facture d'honoraires est une facture ordinaire de cet établissement (voir « Cabinets d'expertise comptable », « Établissement et honoraires ») : sa série « FAC », continue, jamais une série par dossier ni un numéro qui porte celui du dossier (voir « Documents de vente », « Numérotation »), ses mentions obligatoires, son calcul ligne par ligne et sa facture électronique ; le titre du cabinet y est suivi de la mention du tableau de l'Ordre de sa circonscription (ordonnance n° 45-2138, art. 18) et de son n° d'inscription, dès que son inscription est vérifiée, comme sur ses lettres de mission et ses livrables ; l'assureur et le numéro de police, mention permise, n'y figurent que si le cabinet les a saisis dans son identité (décret n° 2012-432, art. 154, 4°) (décision de Claude, option recommandée).

Après :

> - La facture d'honoraires est une facture ordinaire de cet établissement (voir « Cabinets d'expertise comptable », « Établissement et honoraires ») : sa série « FAC », continue, jamais une série par dossier ni un numéro qui porte celui du dossier (voir « Documents de vente », « Numérotation »), ses mentions obligatoires, son calcul ligne par ligne et sa facture électronique ; le titre du cabinet y est suivi de la mention du tableau de l'Ordre de sa circonscription (ordonnance n° 45-2138, art. 18) et de son n° d'inscription, dès que son inscription est vérifiée, comme sur ses lettres de mission et ses livrables ; chaque ligne proposée par « Honoraires à facturer » dit la mission, la nature (forfait, provision, temps passé, travail en plus, honoraire complémentaire lié à un résultat) et la période facturées (CGI, ann. II, art. 242 nonies A), et la facture cite la date de la version de la lettre de mission qu'elle suit ; l'assureur et le numéro de police, mention permise, n'y figurent que si le cabinet les a saisis dans son identité (décret n° 2012-432, art. 154, 4°) (décision de Claude, option recommandée).

### `.claude/rules/production-comptable-du-cabinet.md` · ligne fin

Raison : Débours d'un cabinet : conditions du BOFiP lu (version du 11/05/2022, § 200 à 230 : mandat préalable, tacite admis s'il est vraisemblable, au nom du mandant, reddition de comptes, comptes de passage), sans mandat exigé dans la lettre, que PILIQI ne peut pas contrôler ; aide seule, sans refus, avec ou sans lettre de mission (relecture 1, N4 ; relecture 2, N8) ; l'art. 22 de l'ordonnance, lu dans le recueil de l'Ordre seulement, et la question de l'avance sur les fonds du cabinet vont dans W29-1 (relecture 2, B2). Règle tout à fait nouvelle, ajoutée à la fin. Question QW29-10.

Ajout à la fin du fichier :

> - Débours et frais d'une facture d'honoraires : dans un établissement d'un cabinet, la ligne « Débours » (voir « Prix et TVA des ventes », « Débours ») ne vaut que pour une somme payée au nom et pour le compte du client, sous son mandat, sur une pièce du tiers au nom du client, dont le cabinet lui rend compte au centime près et qui passe au compte de passage des débours (voir « Comptabilité de la société », « Comptes de PILIQI ») ; PILIQI ne refuse pas la ligne, qu'il ne peut contrôler, que le client ait ou non une lettre de mission, et son aide le dit : « Un débours est une somme payée au nom et pour le compte de votre client, sous son mandat, sur une pièce à son nom. Sinon, c'est un frais : ajoutez-le en ligne de service, avec la TVA. » ; une somme que le cabinet paie en son propre nom et refacture (déplacements, logiciels, affranchissement, facture d'un tiers adressée au cabinet) est un frais, ligne de service à la TVA de ses honoraires, jamais un débours (BOI-TVA-BASE-10-10-30, § 200 à 230) ; ce que l'ordonnance n° 45-2138, art. 22, permet au cabinet de payer pour son client se relit avant le lot (voir « Lois à relire avant leur lot », W29-1) (décision de Claude ; aide sans refus : décision de Claude, option recommandée).

### `.claude/rules/production-comptable-du-cabinet.md` · ligne fin

Raison : Les cabinets fixent leurs honoraires hors taxe, alors que toute vente se calcule depuis le TTC (prix-et-tva.md, l. 75, 94 et 99) : passage du HT au TTC comme au guichet unique (guichet-unique-oss.md, l. 39). Vérifié par script sur tous les montants de 0,01 € à 10 000,00 € aux taux de 20 ; 13 ; 10 ; 8,5 ; 5,5 ; 2,1 ; 1,75 ; 1,05 et 0,9 % : une ligne d'une unité redonne toujours son HT ; plusieurs lignes au même taux s'en écartent au plus d'un centime par paire (n lignes : au plus n ÷ 2 centimes, arrondi en dessous). Le temps passé se passe au TTC sur le HT de la ligne entière, jamais sur un PU horaire arrondi, qui s'écarterait jusqu'à 13 centimes pour 37,5 heures. Point de calcul et d'arrondi : soumis à l'éditeur, QW29-9 (relecture 1, B4).

Ajout à la fin du fichier :

> - Montants hors taxe des honoraires : les montants de la lettre de mission et ceux qu'ajoute « Ajouter des honoraires » sont hors taxe ; chaque ligne que propose « Honoraires à facturer » est d'une seule unité, à son montant hors taxe (le forfait de la période, la provision, le travail en plus, l'honoraire complémentaire ou, au temps passé, les heures × le taux horaire de la lettre, arrondis une fois au centime le plus proche, un demi-centime exact au centime supérieur, sa désignation disant les heures et le taux) ; son PU TTC vaut ce montant × (1 + le taux de TVA de la ligne), arrondi une fois de même, puis elle se calcule comme toute vente, depuis son TTC, comme une ligne du guichet unique (voir « Prix et TVA des ventes » ; « Guichet unique OSS ») ; une ligne seule retombe pile sur son montant hors taxe, et le HT d'un document de plusieurs lignes au même taux peut s'écarter de la somme de leurs montants hors taxe d'un centime par paire de lignes au plus (deux forfaits de 20,83 € HT à 20 % : 25,00 € TTC chacun, 41,67 € HT au document au lieu de 41,66 €), ce que dit l'aide de « Honoraires à facturer » (décision de Claude, option recommandée).

### `.claude/rules/missions-du-cabinet.md` · ligne 47

Raison : Décision de l'éditeur du 23/12 : le cabinet ne facture dans PILIQI ses honoraires qu'à ses clients liés, et un client hors de PILIQI n'y a ni fiche client ni facture ; le dirigeant, personne physique, n'est pas une société liée : la lettre et les honoraires du foyer se tiennent hors de PILIQI, ce que dit la seule phrase ajoutée ; QW29-5 est tranchée par cette décision et sort des questions (vérification finale 2, B1). Le reste de la ligne reste mot pour mot, télétransmission comprise (« ce que demanderait une lettre de mission propre (décret n° 2012-432, art. 151-2) ») ; aucun autre article n'est cité. Pas de marque : application d'une décision de l'éditeur, la l. 46 gardant la sienne. Le sort du dossier du foyer lui-même reste la question Q10 de W30.

Avant :

> - Il ne tient que des pièces, des notes et des échéances (déclaration de revenus, impôt sur la fortune immobilière), datées par le calendrier fiscal ; les documents que la société remet au dirigeant (bulletins, IFU, relevés de dividendes) s'y déposent comme pièces. PILIQI n'y calcule ni l'impôt sur le revenu ni l'impôt sur la fortune immobilière, n'y fait aucun inventaire du patrimoine et ne télétransmet aucune déclaration de revenus, ce que demanderait une lettre de mission propre (décret n° 2012-432, art. 151-2).

Après :

> - Il ne tient que des pièces, des notes et des échéances (déclaration de revenus, impôt sur la fortune immobilière), datées par le calendrier fiscal ; les documents que la société remet au dirigeant (bulletins, IFU, relevés de dividendes) s'y déposent comme pièces. Sa lettre de mission et ses honoraires se tiennent hors de PILIQI, sans fiche client ni facture dans un établissement du cabinet. PILIQI n'y calcule ni l'impôt sur le revenu ni l'impôt sur la fortune immobilière, n'y fait aucun inventaire du patrimoine et ne télétransmet aucune déclaration de revenus, ce que demanderait une lettre de mission propre (décret n° 2012-432, art. 151-2).

### `.claude/rules/lois-a-relire.md` · ligne fin

Raison : Ce que la recherche et les relectures n'ont lu que dans le recueil de l'Ordre ou par extrait (pas au Journal officiel) se relit avant le lot, et aucune règle n'en est tirée d'ici là (lois-a-relire.md, l. 14) : radiation et suspension (art. 20), association de gestion et de comptabilité (art. 153), maniement de fonds (art. 22), lettre du tiers de confiance (art. 151-2), informations dues à un particulier (R. 111-2). L'élément vise les points en attente, pas toute la règle de la l. 29 (relecture 1, B1 ; relecture 2, B2 et N11).

Ajout à la fin du fichier :

> - **W29-1** (source non officielle) · Ordonnance n° 45-2138, art. 18, 20 et 22, et décret n° 2012-432, art. 151, 151-2, 153, 154 et 158 à 163, dans leur version d'aujourd'hui sur Légifrance (lus seulement dans les recueils de l'Ordre de 2024), avec les décrets n° 2025-483 et n° 2025-506 (ce dernier non lu, à confirmer), qui les ont peut-être changés ; code de la consommation, L. 111-2 et R. 111-2 (connus par extrait) : titre et mention du tableau d'un cabinet radié ou suspendu, et facture de son travail d'avant ; mention qu'une association de gestion et de comptabilité peut porter (art. 153 : une faculté) ; mandat de recevoir, conserver ou délivrer des fonds et ses exceptions (art. 22), et le point à trancher, lecture d'un relecteur : une avance du cabinet sur ses propres fonds (greffe, annonces légales) se refacture-t-elle en débours ? ; lettre du tiers de confiance (art. 151-2) ; à un client particulier, avant le contrat, numéro de TVA, assureur ou garant, ses coordonnées et la couverture géographique de l'assurance ; honoraires contestés et confrère qui reprend un client. Règles : `production-comptable-du-cabinet.md`, « La facture d'honoraires est une facture ordinaire » (mention de l'Ordre) et « Débours et frais d'une facture d'honoraires » (sommes que le cabinet paie pour son client) ; `equipe-du-cabinet.md`, « Lettre de mission » (informations à donner à un client particulier avant le contrat) ; `missions-du-cabinet.md`, « Foyer fiscal d'un dirigeant » (télétransmission).

### `.claude/feuille-de-route.md` · ligne 15

Raison : L'étape 1 décrivait un propriétaire qui supervise sans vendre.

Avant :

> 1. [ ] Corrections : ventes toujours au prix TTC et achats toujours au prix HT, retours partiels cumulés, défauts de l'audit complet, décisions de l'éditeur qui ne relèvent ni de SUPER PDP ni de la fin de la caisse sécurisée, dont l'architecture société → établissements → membres (inscription par lien, type d'activité choisi à l'inscription, définitif, vérification de la société, espace d'administration de la société, réglages communs de la société, administrateurs créés par le propriétaire, qui ne vendent que si le propriétaire le leur coche, propriétaire qui supervise sans vendre, responsables nommés par lui ou par un administrateur autorisé, vendeurs et observateurs créés par le propriétaire ou le responsable de leur établissement, chaque compte avec son identifiant de connexion et, pour un membre, un seul établissement, double authentification par application, obligatoire pour le propriétaire, l'administrateur et les comptes d'un cabinet dès leur première connexion (`connexion-et-securite.md`), espace des cabinets d'expertise comptable (cabinet vérifié à l'Ordre, collaborateurs et clients confiés, invitation d'un client par son SIREN, validé sans courrier, rattachement d'une société inscrite et autorisations accordées par le client), autorisations propres à PILIQI avec leur référentiel en base, journal d'audit de société, fermeture et réouverture des établissements, procédures de l'éditeur, fournisseurs de la société partagés par ses établissements (lot FOURNISSEURS-SOCIETE, fait)), les règles R1 à R5 (vente sans stock, remises et prix, demandes répétées, répartition par taux, caisses personnelles fermées d'office) et les retours de la série 8 (politique d'arrondi unique des ventes et des achats, PDF des ventes, règlements en plusieurs modes et mode « Avoir », clôtures détaillées et aperçu de l'e-reporting, retours cherchés par numéro, sélecteurs de produits et de clients, avoirs fournisseur à la main, produits nés d'un achat ou d'un inventaire d'ouverture, « Les caisses » de l'établissement et de la société, connexion par identifiant, transmission de la propriété par un lien) (décision de Claude, option recommandée).

Après :

> 1. [ ] Corrections : ventes toujours au prix TTC et achats toujours au prix HT, retours partiels cumulés, défauts de l'audit complet, décisions de l'éditeur qui ne relèvent ni de SUPER PDP ni de la fin de la caisse sécurisée, dont l'architecture société → établissements → membres (inscription par lien, type d'activité choisi à l'inscription, définitif, vérification de la société, espace d'administration de la société, réglages communs de la société, administrateurs créés par le propriétaire, qui ne vendent que si le propriétaire le leur coche, propriétaire qui vend d'office dans chaque établissement et coche les autorisations des autres, responsables nommés par lui ou par un administrateur autorisé, vendeurs et observateurs créés par le propriétaire ou le responsable de leur établissement, chaque compte avec son identifiant de connexion et, pour un membre, un seul établissement, double authentification par application, obligatoire pour le propriétaire, l'administrateur et les comptes d'un cabinet dès leur première connexion (`connexion-et-securite.md`), espace des cabinets d'expertise comptable (cabinet vérifié à l'Ordre, collaborateurs et clients confiés, invitation d'un client par son SIREN, validé sans courrier, rattachement d'une société inscrite et autorisations accordées par le client), autorisations propres à PILIQI avec leur référentiel en base, journal d'audit de société, fermeture et réouverture des établissements, procédures de l'éditeur, fournisseurs de la société partagés par ses établissements (lot FOURNISSEURS-SOCIETE, fait)), les règles R1 à R5 (vente sans stock, remises et prix, demandes répétées, répartition par taux, caisses personnelles fermées d'office) et les retours de la série 8 (politique d'arrondi unique des ventes et des achats, PDF des ventes, règlements en plusieurs modes et mode « Avoir », clôtures détaillées et aperçu de l'e-reporting, retours cherchés par numéro, sélecteurs de produits et de clients, avoirs fournisseur à la main, produits nés d'un achat ou d'un inventaire d'ouverture, « Les caisses » de l'établissement et de la société, connexion par identifiant, transmission de la propriété par un lien) (décision de Claude, option recommandée).

### `.claude/feuille-de-route.md` · ligne 16

Raison : La campagne de tests prévoyait un propriétaire qui ne vend pas, qui n'existe plus ; elle exerce le propriétaire qui vend partout, une caisse à la fois.

Avant :

> 1 bis. [ ] Campagne de tests initiale, après l'architecture société et les lots de décisions 14 à 21 : environnement isolé, sociétés fictives (par société 1 propriétaire, qui ne vend pas, au moins 1 administrateur sans vente et 1 administrateur autorisé à vendre dans deux établissements ; par établissement au moins 1 responsable et 2 vendeurs, dont une même personne avec un compte dans deux établissements ; un cabinet d'expertise comptable vérifié, avec son propriétaire et deux collaborateurs, lié à deux des sociétés, chaque collaborateur avec un client confié), concurrence réelle sur PostgreSQL, lancée par une tâche de la CI déclenchée à la main (`workflow_dispatch`), au plus grand volume qu'elle tient (au-delà, résultats signalés comme extrapolés), d'abord avec la configuration actuelle puis avec Redis ; chaque anomalie classée et corrigée par Claude avec un test qui la reproduit, le rapport montrant chaque classement, que l'éditeur peut contester, l'éditeur ne validant que le déclassement d'une anomalie bloquante ; preuves publiées après chaque palier dans une page privée, avec leur empreinte enregistrée dans le dépôt. La campagne est relancée à la fin des étapes 2, 3, 5, 9 et 13 ; une campagne finale, sur une machine dédiée au volume complet que l'éditeur fournit, précède la mise en production (étape 15). Chaque palier repart d'une base recréée au commit testé et publie son commit, l'état de la copie, le moteur et sa version, la commande, le code de sortie et les nombres de tests réussis, échoués et sautés ; un test n'est sauté que pour une raison permise, aucune limite de temps n'est relevée pour faire passer un test, les anomalies se comptent par cause (jamais en additionnant variantes et campagnes), et chaque résultat dit son niveau de preuve (exécuté avec son journal brut publié et son empreinte, journal d'un tiers, ou simple déclaration) (décision de Claude, option recommandée).

Après :

> 1 bis. [ ] Campagne de tests initiale, après l'architecture société et les lots de décisions 14 à 21 : environnement isolé, sociétés fictives (par société 1 propriétaire, qui vend dans plusieurs établissements, une caisse ouverte à la fois, au moins 1 administrateur sans vente et 1 administrateur autorisé à vendre dans deux établissements ; par établissement au moins 1 responsable et 2 vendeurs, dont une même personne avec un compte dans deux établissements ; un cabinet d'expertise comptable vérifié, avec son propriétaire et deux collaborateurs, lié à deux des sociétés, chaque collaborateur avec un client confié), concurrence réelle sur PostgreSQL, lancée par une tâche de la CI déclenchée à la main (`workflow_dispatch`), au plus grand volume qu'elle tient (au-delà, résultats signalés comme extrapolés), d'abord avec la configuration actuelle puis avec Redis ; chaque anomalie classée et corrigée par Claude avec un test qui la reproduit, le rapport montrant chaque classement, que l'éditeur peut contester, l'éditeur ne validant que le déclassement d'une anomalie bloquante ; preuves publiées après chaque palier dans une page privée, avec leur empreinte enregistrée dans le dépôt. La campagne est relancée à la fin des étapes 2, 3, 5, 9 et 13 ; une campagne finale, sur une machine dédiée au volume complet que l'éditeur fournit, précède la mise en production (étape 15). Chaque palier repart d'une base recréée au commit testé et publie son commit, l'état de la copie, le moteur et sa version, la commande, le code de sortie et les nombres de tests réussis, échoués et sautés ; un test n'est sauté que pour une raison permise, aucune limite de temps n'est relevée pour faire passer un test, les anomalies se comptent par cause (jamais en additionnant variantes et campagnes), et chaque résultat dit son niveau de preuve (exécuté avec son journal brut publié et son empreinte, journal d'un tiers, ou simple déclaration) (décision de Claude, option recommandée).

## Changements de la maquette, du cahier et du plan qui en découlent (à faire après)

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
- 111 lignes de données dérivées : corriger la source puis régénérer (`lignes.py`, `appliquer_decoupage.py`, `tables.py`, `donnees_ecrans.py`) ; aucune ligne de règle n'étant ajoutée ni retirée au milieu d'un fichier, les ids `fichier.md:ligne` ne bougent pas ; seuls changent les textes copiés des 36 lignes remplacées, et les 3 lignes ajoutées à la fin de `production-comptable-du-cabinet.md` (deux) et de `lois-a-relire.md` (une) sont à ranger.
- Tableaux de couverture du cahier 5 (§ 4.1) : titres de `CLAUDE.md` § 20 et de `caisse-et-clotures.md` § 3 à reprendre.

## Ordre d'application avec W30

W30 (cabinet gratuit, commission par paiement Stripe, paiement par lien au forfait, et, par les décisions de l'éditeur du 23/12, cabinet qui ne travaille et ne facture dans PILIQI qu'avec ses clients liés) change aussi des fichiers de W29. L'ordre reste : appliquer W29, puis relancer le générateur de W30 sur les fichiers changés (et `proposition-outils/generer.py` de W29 s'il passe second), pour que chaque « avant » soit la ligne du moment.

- Lignes que W29 change et que W30 récrira après lui : `cabinets.md` l. 24 ; `equipe-du-cabinet.md` l. 65 et 67 ; `inscription-et-verification.md` l. 71 ; `production-comptable-du-cabinet.md` l. 28 ; `missions-du-cabinet.md` l. 47, selon Q10 ; `integrations-et-paiement-en-ligne.md` l. 34 (W29 n'en change que la clause du propriétaire) ; `lois-a-relire.md`, W29-1.
- Lignes que W29 ne change pas et que W30 récrira : `cabinets.md` l. 26 et 31 ; `equipe-du-cabinet.md` l. 59 à 61, 63 et 69 ; `production-comptable-du-cabinet.md` l. 16 ; `missions-du-cabinet.md` l. 46, selon Q10.
- D'après son relevé, W30 touche aussi `cabinets.md` l. 52, 100 et 101, `comptes-et-equipe.md` l. 99, `caisse-et-clotures.md` l. 119, `administration-de-l-editeur.md` l. 18 et 46 et `demonstration.md` l. 40, et laisse `paiements-et-avoirs.md` l. 31 et `cabinets.md` l. 25, que W29 change.
- Rétractation : W29 n'écrit aucun droit de rétractation d'une lettre de mission, aucun client particulier n'ayant de lettre dans PILIQI ; W30 relit sur Légifrance le code de la consommation, L. 221-3 (petit professionnel, contrat hors établissement), avant d'écrire quoi que ce soit sur la rétractation d'une lettre de mission.

Mesurer ensuite `cabinets.md` et `lois-a-relire.md` en caractères (`len()` en UTF-8, ou `LC_ALL=C.UTF-8 wc -m`, jamais `wc -m` sous la locale C, qui compte des octets) : après W29, il leur reste 537 (`cabinets.md`) et 389 (`lois-a-relire.md`) caractères sous 40 000.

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

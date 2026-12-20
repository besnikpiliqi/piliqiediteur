# Règles proposées par l'étude W19 · guichet unique OSS

Trois parties : (a) le nouveau fichier de règles, en entier ; (b) les ajouts en fin de puce de fichiers existants, sans ajouter ni retirer aucune puce, puis, à part, les mots que trois contradictions demandent de remplacer ; (c) la ligne du tableau de `CLAUDE.md`.

Chaque décision de droit porte « (décision de Claude, option recommandée, 20/12/2026, S291) » et les numéros suivants, jusqu'à S307 ; S290 était le dernier pris. Une décision qui répond à une question de `questions-w19.md` porte aussi son numéro (QW19-n) ; elle s'applique sans réponse, par son option a.

## (a) Nouveau fichier `.claude/rules/guichet-unique-oss.md`

Taille : 17918 caractères (`LC_ALL=C.UTF-8 wc -m`), sous 30 000. Le même texte est seul dans `etude-w19/guichet-unique-oss.md` : les numéros de ligne que citent les autres fichiers de l'étude (« guichet-unique-oss.md l. NN ») sont les siens.

````markdown
---
paths:
  - "app/Domain/Facturation/**"
  - "tests/Feature/Facturation/**"
  - "**/*{Oss,GuichetUnique}*"
  - "**/*{Oss,GuichetUnique}*/**"
---
# Guichet unique OSS

Décisions de l'éditeur : elles s'appliquent à tout le code ; une nouvelle décision de ce thème s'ajoute ici, courte et claire, sans la discussion qui l'a amenée. Le seuil des ventes à distance est dans « Territoires et ventes hors de France » ; le calcul de chaque ligne, dans « Prix et TVA des ventes » ; la CA3, dans « Déclaration de TVA ».

## Décisions de l'éditeur

- Champ du guichet unique, régime de l'Union (CIBS L. 216-21 et L. 216-24 ; ancien CGI, art. 298 sexdecies G ; directive 2006/112/CE, art. 369 bis à 369 duodecies) (décision de Claude, option recommandée, 20/12/2026, S291) :
  - Y vont, pour une société inscrite, les lignes d'un établissement de la métropole, Corse comprise : une ligne de nature « Vente à distance dans l'Union », biens expédiés par l'établissement ou pour son compte à un particulier d'un autre pays de l'Union ; une ligne d'un service marqué « Service électronique, de télécommunication ou de radiodiffusion » vendue à un particulier qui réside dans un autre pays de l'Union.
  - N'y vont jamais : une vente d'un établissement de la Guadeloupe, de la Martinique ou de La Réunion (exportation) ; une vente d'un établissement de la Guyane, de Mayotte, de Saint-Martin, de Saint-Barthélemy ou de Saint-Pierre-et-Miquelon ; une vente vers Monaco, vente en France ; une vente vers un territoire hors de l'Union pour la TVA (îles Canaries, Ceuta, Melilla, îles Åland, mont Athos, Heligoland, Büsingen, Livigno, Campione d'Italia, eaux italiennes du lac de Lugano : directive, art. 6), qui est une exportation ; une ligne sur la marge ; une vente à un professionnel ; un bien enlevé par le client, vente en France.
  - PILIQI ne tient ni le régime hors Union ni le régime de l'importation (IOSS), ni une immatriculation de la société dans un autre pays de l'Union.

- Inscription notée (décision de Claude, option recommandée, 20/12/2026, S292) :
  - La société s'inscrit sur impots.gouv.fr, jamais par PILIQI. Le propriétaire note l'inscription sur la page « Ventes à distance dans l'Union » de l'espace de la société : la date de sa demande et sa date d'effet, avec la double authentification ; la note porte son jeton de demande répétée, s'inscrit au journal d'audit de la société et au journal des événements de chaque établissement de la métropole et de la Corse, et ne s'efface jamais.
  - La date d'effet est le premier jour du trimestre civil qui suit la demande, ou le jour de la première vente du guichet quand la demande est faite au plus tard le 10 du mois qui suit cette vente (règlement d'exécution (UE) n° 282/2011, art. 57 quinquies) ; PILIQI refuse toute autre date : « La date d'effet est le premier jour du trimestre qui suit votre demande, ou le jour de votre première vente au guichet si vous avez demandé l'inscription au plus tard le 10 du mois suivant. »
  - L'inscription vaut renonciation à la qualité de petit vendeur à distance (CIBS L. 232-17 ; ancien CGI, art. 259 D, II, 2° ; BOI-TVA-CHAMP-20-20-30, § 30 et 40 ; BOI-TVA-DECLA-20-20-60-10, § 120) : de sa date d'effet, toute ligne du champ se taxe au taux du pays du client, même sous le seuil de 10 000 €. Cette option couvre l'année civile de sa date d'effet et les deux années civiles suivantes, puis se renouvelle par périodes de deux années civiles, sauf dénonciation écrite au service des impôts au plus tard le 31 octobre de la dernière année d'une période, qui prend effet le 1er janvier suivant (BOI-TVA-CHAMP-20-50-40-20, § 250 et 260).
  - De sa date d'effet, la vente à distance n'est plus refusée pour le seuil ; le cumul du seuil reste montré, et la case datée du dépassement ne se demande plus tant que dure l'inscription ; ses cases déjà cochées restent lisibles (QW19-4).
  - Les documents émis à la TVA française avec une ligne du champ datée depuis la date d'effet se listent dans l'« À faire » de l'espace de la société (numéro, date, établissement, client, montant TTC), à qui y voit la TVA de la société, sans rien recalculer ; chacun se corrige au choix de la société avec son comptable.
  - Une note faite par erreur s'annule, avec son motif, tant qu'aucune ligne n'a été taxée au guichet depuis sa date d'effet ; ensuite, seule une note de fin la clôt.

- Fin de l'inscription (décision de Claude, option recommandée, 20/12/2026, S293, QW19-7) :
  - Le propriétaire note de même la fin : « Sortie demandée », déclarée sur impots.gouv.fr au moins 15 jours avant la fin d'un trimestre, ou « Exclusion par l'administration », avec sa date d'effet, toujours le premier jour d'un trimestre civil (règlement 282/2011, art. 57 octies et 58 ; BOI-TVA-DECLA-20-20-60-20, § 50, 80 et 90).
  - Après la fin, une ligne du champ est refusée : « La société n'est plus inscrite au guichet unique (OSS) : cette vente à distance ne peut pas se faire dans PILIQI. » L'option de l'inscription court encore (voir « Inscription notée ») et PILIQI ne note pas sa dénonciation ; une nouvelle inscription notée lève le refus.
  - Une exclusion pour manquements répétés porte la date jusqu'à laquelle la société ne peut se réinscrire, deux ans après son effet ; PILIQI refuse d'ici là toute nouvelle note d'inscription.
  - La déclaration du dernier trimestre inscrit reste due et se prépare comme les autres.

- Taux de TVA des pays de l'Union (décision de Claude, option recommandée, 20/12/2026, S294) :
  - Ils sont un référentiel du site (voir « Outillage », « Référentiels du site ») : par pays, chaque taux avec son libellé, sa date de début, sa date de fin et la date où l'éditeur l'a lu dans la base des taxes en Europe (TEDB) de la Commission européenne, source de chaque ligne ; en ajout seul, rempli par une migration ou une commande de l'éditeur, jamais par un appel au réseau (QW19-1).
  - Une ligne du champ propose la liste des taux du pays du client en vigueur à la date de l'opération, son taux normal choisi d'office, que l'établissement change ; la ligne garde le taux choisi, jamais recalculé.
  - Un pays sans taux en vigueur connu à cette date refuse la vente : « Les taux de TVA de [pays] à cette date ne sont pas encore dans PILIQI : écrivez à l'éditeur. »

- Prix d'une ligne au taux du pays du client (décision de Claude, option recommandée, 20/12/2026, S295, QW19-5) :
  - Elle garde le prix hors taxe de la vente en France : le PU HT d'un article, calculé comme pour une vente exonérée (voir « Prix et TVA des ventes », « Ventes exonérées et franchise »), puis son PU TTC vaut ce PU HT × (1 + le taux du pays), arrondi une fois au centime le plus proche, un demi-centime exact au centime supérieur ; la ligne se calcule ensuite comme toute ligne.
  - Exemple : Écouteurs Bluetooth à 39,90 € TTC en France, PU HT 33,25 € ; vendus en Belgique à 21 % : PU TTC 40,23 €, TVA 6,98 €.
  - Les frais de livraison suivent le taux des biens (voir « Prix et TVA des ventes ») ; une remise se calcule sur le PU TTC de la ligne.

- Pays du client (décision de Claude, option recommandée, 20/12/2026, S296) :
  - Pour un bien : le pays de l'adresse de livraison (« Pays ou territoire »), le transport étant « Expédié par l'établissement ou pour son compte ».
  - Pour un service : le pays où réside le particulier, lu sur sa fiche, que l'établissement confirme sur la vente ; la société garde hors de PILIQI les preuves de ce pays (règlement 282/2011, art. 24 ter à 24 septies).
  - Le pays s'imprime avec l'adresse sur la facture ; ticket et facture suivent les règles françaises (CIBS L. 216-29), sans mention propre au guichet (voir « Documents de vente »).

- Trimestre d'une ligne (décision de Claude, option recommandée, 20/12/2026, S297) :
  - Une ligne entre dans le trimestre où sa TVA devient exigible : un bien, à sa livraison, ou à l'acompte reçu avant ; un service, à l'acompte reçu avant, ou à son exécution, jamais à l'encaissement (CIBS L. 214-8 ; guide de l'OSS révisé au 01/01/2027, « topic 3 ») ; l'option pour les débits n'y change rien.
  - Une ligne dont la TVA devient exigible dans un trimestre dont la déclaration est déjà déposée entre dans la déclaration suivante, en correction de ce trimestre.

- Avoir d'une ligne du guichet (décision de Claude, option recommandée, 20/12/2026, S298) :
  - Il garde le pays et le taux de la ligne qu'il corrige.
  - Dans le trimestre de la ligne, il s'en déduit ; d'un trimestre déjà déclaré, il devient une correction de ce trimestre, pour ce pays, du montant de sa TVA enregistrée, en négatif, dans la déclaration du trimestre de son émission (guide de l'OSS, question 12).
  - Une correction se fait dans les trois ans qui suivent la date limite du trimestre corrigé ; au-delà, l'avoir se liste dans l'« À faire » de l'espace de la société, à régulariser directement auprès du pays du client, hors de PILIQI (BOI-TVA-DECLA-20-20-60-20, § 140).

- Déclaration du guichet unique (décision de Claude, option recommandée, 20/12/2026, S299) :
  - PILIQI la prépare pour chaque trimestre civil d'inscription, sur la page « Guichet unique (OSS) » de l'espace de la société, et ne la transmet jamais : la société la dépose sur impots.gouv.fr.
  - Date limite : le dernier jour du mois qui suit le trimestre, 30 avril, 31 juillet, 31 octobre et 31 janvier (BOI-TVA-DECLA-20-20-60-20, § 110 et 120), lue au calendrier fiscal de l'année (voir « Outillage », « Référentiels du site »).
  - Lignes : une par pays, type (« Biens » ou « Services ») et taux, avec la base hors taxe, la TVA enregistrée des documents et la TVA du portail, base × taux arrondie au centime le plus proche, montrées côte à côte avec une phrase qui dit pourquoi ; bases et TVA en centimes, lues dans les tables de totaux, avoirs du trimestre déduits.
  - Corrections : une par trimestre corrigé et par pays, du montant de TVA, positif ou négatif, sans taux.
  - Totaux : par pays, la TVA du portail plus ses corrections, qui peut être négative et ne se compense jamais avec un autre pays ; le total à payer, somme des pays positifs, jamais négatif ; un pays négatif dit « Remboursé par [pays] après le dépôt. ».
  - Un trimestre sans ligne ni correction a sa déclaration « néant », due comme les autres ; la société sortie ou exclue dépose aussi celle de son dernier trimestre.
  - « Télécharger (CSV) » et « Télécharger (XLSX) » donnent les lignes, les corrections et les totaux, à recopier sur le portail.
  - Avant son dépôt noté, la déclaration se relit à chaque ouverture ; une fois notée déposée, ses lignes et ses totaux se figent.

- Dépôt et paiement notés (décision de Claude, option recommandée, 20/12/2026, S300) :
  - Le dépôt se note : sa date, le numéro de référence unique de la déclaration, et l'attestation de dépôt (PDF) en pièce jointe, avec ses montants figés ; le paiement se note : sa date, son montant et la référence de son virement, qui cite le numéro de référence unique (BOI-TVA-DECLA-20-20-60-20, § 160).
  - Les notent le propriétaire, l'expert-comptable déclaré qui voit la TVA de la société et, dans le dossier de son client, le chef de mission d'un cabinet lié qui voit la TVA de la société, avec la double authentification ; chaque note porte son jeton de demande répétée, s'inscrit au journal d'audit de la société et ne s'efface jamais ; une erreur se corrige par une nouvelle note du même trimestre, avec un motif, la dernière valant.
  - États : « En cours » (trimestre pas fini), « À déposer », « Déposée · reste à payer [montant] », « Payée », « Néant · déposée », « En retard » (date limite passée sans dépôt noté) ; un paiement partiel laisse « reste à payer ».
  - PILIQI ne paie rien, ne lit aucun compte et ne calcule ni pénalité ni intérêt (voir « Déclaration de TVA », « Retard de dépôt »).

- Retard (décision de Claude, option recommandée, 20/12/2026, S301) :
  - Dès le lendemain de la date limite sans dépôt noté, l'« À faire » de l'espace de la société le dit, en rouge, à qui voit la TVA de la société : « Déclaration du guichet unique (OSS) du [n]e trimestre [année] non déposée, date limite le [date] : déposez-la sur impots.gouv.fr, puis notez son dépôt. » ; de même pour un reste à payer.
  - La page rappelle que le service des impôts relance le 10e jour, que les pays du client appliquent ensuite leurs pénalités, et que des retards trois trimestres de suite peuvent exclure la société du guichet.

- Registre (décision de Claude, option recommandée, 20/12/2026, S302) :
  - Chaque trimestre a son registre, téléchargeable (CSV et XLSX) par qui voit la TVA de la société : par ligne, le pays, le type, le numéro et la date du document, l'établissement, la date d'exigibilité, la base, le taux, la TVA, les acomptes et paiements reçus avec leur date, et, pour un bien, la date d'expédition et les pays de départ et d'arrivée ; les avoirs avec le document qu'ils corrigent (règlement 282/2011, art. 63 quater ; CIBS L. 216-44).
  - Il se lit dans les documents des établissements, se garde dix ans comme eux (voir « Conservation et effacements ») et se refait à l'identique à chaque demande.

- Comptes (décision de Claude, option recommandée, 20/12/2026, S303, QW19-3) :
  - La TVA d'une ligne du guichet se crédite au compte `44575` « TVA due au guichet unique (OSS) », sous `4457`, jamais en `44571` ni en `4673` ; le paiement noté la solde contre la banque ; l'écart entre la TVA enregistrée et celle du portail va en `658` ou en `758`, dans l'écriture de la déclaration (voir « Comptabilité de la société », « Écritures générées »).
  - La TVA des achats se déduit toujours sur la CA3 ; rien ne se déduit au guichet (BOI-TVA-DECLA-20-20-60-20, § 170).

- Lectures (décision de Claude, option recommandée, 20/12/2026, S304) :
  - La page « Guichet unique (OSS) », ses déclarations et ses registres ont les lecteurs de la page « TVA » (voir « Déclaration de TVA », « Page TVA ») ; la note de l'inscription et de sa fin se lit sur la page « Ventes à distance dans l'Union », par les mêmes ; un établissement ne voit que ses lignes, leur taux et leur pays, jamais un cumul, une déclaration ni l'inscription.
  - Dans un établissement, une vente refusée faute d'inscription dit, sans montant ni autre établissement : « La société a dépassé le seuil des ventes à distance dans l'Union : cette vente se taxe dans le pays du client, par le guichet unique (OSS). Le propriétaire doit inscrire la société sur impots.gouv.fr, puis le noter dans PILIQI. »
  - Le cabinet lié qui voit la TVA de la société lit la déclaration du guichet dans l'onglet « TVA » du dossier, et ses échéances dans celles du dossier.

- Formule (décision de Claude, option recommandée, 20/12/2026, S305, QW19-2) : l'inscription, la vente au taux du pays du client, la déclaration préparée, ses notes et son registre sont dans chaque formule ; la page « Guichet unique (OSS) » se trouve depuis « Ventes à distance dans l'Union », et aussi depuis la page « TVA » là où la formule l'a.

- Société suspendue, résiliée ou révoquée (décision de Claude, option recommandée, 20/12/2026, S306) : comme la CA3, la déclaration du guichet ne se prépare plus ; les déclarations, notes et registres déjà faits restent lisibles et téléchargeables.

- CA3 et e-reporting (décision de Claude, option recommandée, 20/12/2026, S307) :
  - Sur la CA3, la base des ventes à distance du guichet va en ligne E3, celle des services du guichet en ligne E2, leurs avoirs en ligne F8, sans TVA (notice n° 50449#29 ; voir « Déclaration de TVA », « Lignes que PILIQI remplit »).
  - Les ventes du guichet entrent dans l'e-reporting des ventes aux particuliers (ancien CGI, art. 290, I, 2°, a), dans la catégorie relue dans les spécifications externes (voir « Facture électronique (SUPER PDP) »).

## Lois à relire avant le lot

- **S291** · Directive 2006/112/CE, art. 6 : liste des territoires exclus ; statut de l'Irlande du Nord (XI) pour les biens (protocole Irlande/Irlande du Nord) ; CIBS L. 112-4-2 pour Monaco.
- **S292** · Règlement d'exécution (UE) n° 282/2011, art. 57 quinquies (date d'effet anticipée), sur EUR-Lex ; CIBS L. 232-17 et son décret : durée de l'option, sa reconduction et sa dénonciation, lues au BOFiP pour l'ancien article 259 D (BOI-TVA-CHAMP-20-50-40-20, § 250 et 260, version du 22/12/2021) ; l'inscription au guichet d'une société déjà au-dessus du seuil la lie-t-elle de même ?
- **S293** · Règlement 282/2011, art. 57 octies et 58 (sortie et exclusion, quarantaine de deux ans), sur EUR-Lex.
- **S294** · TEDB : la Commission la donne-t-elle pour source officielle des taux du guichet ? Lire sa page et le guide de l'OSS ; sinon, la source de chaque pays.
- **S296** · Règlement 282/2011, art. 24 ter à 24 septies : preuves du lieu de résidence d'un particulier pour un service électronique, et l'allègement sous 100 000 € par an.
- **S297** · CIBS L. 214-8 et règles d'exigibilité des biens (acompte) ; directive (UE) 2025/516, art. 66 et 167 bis modifiés.
- **S299** · Portail du guichet sur impots.gouv.fr : arrondi de la TVA qu'il calcule (centime, demi-centime) ; date limite un jour non ouvré ; format d'import, s'il en a un.
- **S300** · Fiche focus de la déclaration au guichet (mise à jour du 06/11/2025) : attestation de dépôt, numéro de référence unique, coordonnées du virement.
- **S302** · Règlement 282/2011, art. 63 quater, et ann. IV au CGI, art. 41 quinquies A, ou leur article du CIBS : contenu du registre.
- **S303** · Plan comptable général (règlement ANC n° 2014-03) : compte de la TVA due à un autre État membre.
- **S307** · Notice de la CA3 de 2027 : lignes E2, E3 et F8 ; spécifications externes de l'e-reporting : catégorie d'une vente du guichet (TNT1 ?) ; ancien CGI, art. 290, et son article du CIBS.
- **CIBS L. 216-30, 2°** · Son renvoi à « l'article L. 211-140 » (vente à distance de biens importés) semble viser L. 211-139 (vente à distance intra-européenne) ; à relire au Journal officiel et dans toute correction publiée.
````

## (b) Ajouts en fin de puce

Chaque ajout se colle à la fin exacte de la ligne citée (après son dernier caractère), sans retour à la ligne ; aucune puce ne s'ajoute ni ne se retire. Les tailles sont celles du fichier avant et après tous ses ajouts, mesurées sur des copies (`etude-w19/simulation/`, par `etude-w19/outils/ajouts.py`), toutes sous 40 000.

### `territoires-et-ventes-hors-de-france.md` (32756 → 33706 caractères)

1. Ligne 60. Fin actuelle de la puce : « …une prestation immatérielle reste à la TVA française (décision de Claude du 10/12/2026). »

   Ajout : «  Un service électronique, de télécommunication ou de radiodiffusion à un particulier de l'Union suit la règle des ventes à distance ci-dessous (décision de Claude, option recommandée, 20/12/2026, S291). »

2. Ligne 71. Fin actuelle de la puce : « …celle du dépassement (CIBS L. 232-16), avec un message clair. »

   Ajout : «  Une société inscrite au guichet unique (OSS) n'a ni ce refus ni la case, de la date d'effet de son inscription à sa fin (voir « Guichet unique OSS », « Inscription notée ») (décision de Claude, option recommandée, 20/12/2026, S292, QW19-4). »

3. Ligne 72. Fin actuelle de la puce : « …la case datée ne sert plus qu'aux ventes faites hors de PILIQI (décision de Claude du 10/12/2026). »

   Ajout : «  Au-delà du seuil, ou pour une société inscrite au guichet unique, une telle ligne se taxe dans le pays où réside le particulier (CIBS L. 211-146 ; voir « Guichet unique OSS ») (décision de Claude, option recommandée, 20/12/2026, S291). »

4. Ligne 73. Fin actuelle de la puce : « …déclarée par le guichet unique (OSS), qu'un lot ajouté après l'étape 14 codera. »

   Ajout : «  Ce lot est L45 : une société inscrite au guichet unique vend au taux du pays du client, et le refus ne vaut que pour une société qui n'y est pas inscrite, avec le message de « Guichet unique OSS », « Lectures » (décision de Claude, option recommandée, 20/12/2026, S304). »

### `activites-et-limites.md` (11646 → 11999 caractères)

5. Ligne 54. Fin actuelle de la puce : « …règles propres aux discothèques et à la billetterie, qui utilisent la caisse commune ; »

   Ajout : «  du guichet unique, codé au lot L45, n'y restent que le régime hors Union, le régime de l'importation (IOSS), l'immatriculation dans un autre pays de l'Union et la vente à distance d'une société sortie du guichet, même après la dénonciation de son option (voir « Guichet unique OSS ») (décision de Claude, option recommandée, 20/12/2026, S291, QW19-7) ; »

### `lois-a-relire.md` (34851 → 34941 caractères)

6. Ligne 138. Fin actuelle de la puce : « …« Vente à distance dans l'Union (décision ». »

   Ajout : «  Les autres lois du lot sont dans `guichet-unique-oss.md`, « Lois à relire avant le lot ». »

### `declaration-de-tva.md` (24581 → 25013 caractères)

7. Ligne 25. Fin actuelle de la puce : « …« État récapitulatif des ventes dans l'Union ») (décision de Claude du 10/12/2026). »

   Ajout : «  Elle mène aussi à la page « Guichet unique (OSS) », qui a les mêmes lecteurs (voir « Guichet unique OSS ») (décision de Claude, option recommandée, 20/12/2026, S304). »

8. Ligne 63. Fin actuelle de la puce : « …F2, les livraisons intracommunautaires ; E3 reste vide ; »

   Ajout : «  pour une société inscrite au guichet unique, E3 prend la base des ventes à distance du guichet, E2 celle de ses services et F8 leurs avoirs, sans TVA (voir « Guichet unique OSS », « CA3 et e-reporting ») (décision de Claude, option recommandée, 20/12/2026, S307) ; »

### `comptabilite.md` (39020 → 39184 caractères)

9. Ligne 66. Fin actuelle de la puce : « …`44574` TVA antérieurement déduite à reverser (sous `4457`). »

   Ajout : «  `44575` TVA due au guichet unique (OSS), sous `4457` (voir « Guichet unique OSS », « Comptes ») (décision de Claude, option recommandée, 20/12/2026, S303, QW19-3). »

### `facture-electronique.md` (35835 → 36112 caractères)

10. Ligne 87. Fin actuelle de la puce : « …chaque ligne y va selon sa nature (voir « Caisse et clôtures », « Fiche d'une clôture »). »

   Ajout : «  Une ligne du guichet unique (OSS) va dans la catégorie que les spécifications externes donnent aux opérations taxées dans un autre pays de l'Union, relue avant le lot L45 (TNT1 a priori) (voir « Guichet unique OSS ») (décision de Claude, option recommandée, 20/12/2026, S307). »

### `abonnements-formules.md` (27088 → 27247 caractères)

11. Ligne 20. Fin actuelle de la puce : « …option recommandée, 19/12/2026, S067, question posée à l'éditeur). »

   Ajout : «  Le guichet unique (OSS) est dans chaque formule (voir « Guichet unique OSS », « Formule ») (décision de Claude, option recommandée, 20/12/2026, S305, QW19-2). »

### `isolation-espace-de-la-societe.md` (25305 → 25669 caractères)

12. Ligne 38. Fin actuelle de la puce : « …« État récapitulatif des ventes dans l'Union ») (décision de Claude du 10/12/2026) ; »

   Ajout : «  la page « Guichet unique (OSS) » lit de même ses déclarations dans les tables de totaux, sans établissement ni numéro de document ; seul le registre de chaque trimestre, téléchargé par qui voit la TVA de la société, nomme chaque document et son établissement (voir « Guichet unique OSS », « Registre ») (décision de Claude, option recommandée, 20/12/2026, S302) ; »

### `isolation-cabinets.md` (29009 → 29258 caractères)

13. Ligne 27. Fin actuelle de la puce : « …(décision de Claude, option recommandée, 19/12/2026, S236) ; »

   Ajout : «  la déclaration du guichet unique (OSS) s'y lit de même par le lien actif, et le chef de mission y note son dépôt et son paiement (voir « Guichet unique OSS », « Dépôt et paiement notés ») (décision de Claude, option recommandée, 20/12/2026, S300) ; »

### `production-comptable-du-cabinet.md` (12324 → 12580 caractères)

14. Ligne 31. Fin actuelle de la puce : « …la CA3 garde sa règle (voir « Déclaration de TVA », « Échéance »). »

   Ajout : «  La déclaration du guichet unique (OSS) d'un client inscrit est une échéance du dossier, au dernier jour du mois qui suit chaque trimestre, « faite » à son dépôt noté (voir « Guichet unique OSS ») (décision de Claude, option recommandée, 20/12/2026, S300). »

### `vitesse-et-tables-de-totaux.md` (33029 → 33305 caractères)

15. Ligne 24. Fin actuelle de la puce : « …à l'émission et à chaque événement de la répartition des encaissements ; »

   Ajout : «  une ligne du guichet unique (OSS) y prend la nature `oss`, avec le pays du client, le type (biens ou services) et, pour un avoir d'un trimestre déjà déclaré, le trimestre qu'il corrige (voir « Guichet unique OSS ») (décision de Claude, option recommandée, 20/12/2026, S299) ; »

### `tva-exigible-et-regimes.md` (23293 → 23529 caractères)

16. Ligne 19. Fin actuelle de la puce : « …ou, sous l'option pour les débits, au mois de sa facture ; »

   Ajout : «  un service du guichet unique (OSS) à l'acompte reçu avant ou à son exécution, jamais à l'encaissement (CIBS L. 214-8 ; voir « Guichet unique OSS », « Trimestre d'une ligne ») (décision de Claude, option recommandée, 20/12/2026, S297) ; »

### `outillage.md` (19073 → 19487 caractères)

17. Ligne 55. Fin actuelle de la puce : « …aucun appel au réseau ne les remplit, ni à l'exécution ni dans les tests. »

   Ajout : «  Les taux de TVA des pays de l'Union se lisent dans la base des taxes en Europe (TEDB) de la Commission européenne, chaque taux avec sa date de lecture (voir « Guichet unique OSS ») (décision de Claude, option recommandée, 20/12/2026, S294, QW19-1). »

18. Ligne 59. Fin actuelle de la puce : « …(voir « Production comptable du cabinet », « Échéances d'un dossier ») (décision de Claude du 13/12/2026). »

   Ajout : «  Il porte aussi les dates limites de la déclaration du guichet unique (OSS) (voir « Guichet unique OSS ») (décision de Claude, option recommandée, 20/12/2026, S299). »

### `catalogue.md` (31918 → 32268 caractères)

19. Ligne 22. Fin actuelle de la puce : « …le code de l'outre-mer transmis dans la facture électronique se relit avec SUPER PDP avant d'être codé (décision de Claude du 10/12/2026). »

   Ajout : «  La liste porte à part, comme territoires hors de l'Union pour la TVA, les îles Canaries, Ceuta, Melilla, les îles Åland, le mont Athos, Heligoland, Büsingen, Livigno et Campione d'Italia : une vente vers eux est une exportation (directive 2006/112/CE, art. 6 ; voir « Guichet unique OSS ») (décision de Claude, option recommandée, 20/12/2026, S291). »

### `tableau-de-bord.md` (26393 → 26593 caractères)

20. Ligne 46. Fin actuelle de la puce : « …ni pour une période sans déclaration (décision de Claude du 12/12/2026). »

   Ajout : «  Une déclaration du guichet unique (OSS) non déposée ou non payée à sa date limite y entre de même (voir « Guichet unique OSS », « Retard ») (décision de Claude, option recommandée, 20/12/2026, S301). »

### `societe-et-etablissements.md` (34884 → 35030 caractères)

21. Ligne 19. Fin actuelle de la puce : « …et elle déclare sa TVA elle-même hors de PILIQI (voir « Charges et TVA », décision du 09/12/2026). »

   Ajout : «  La déclaration du guichet unique (OSS) s'arrête de même (voir « Guichet unique OSS ») (décision de Claude, option recommandée, 20/12/2026, S306). »

### Mots à remplacer : trois contradictions

Les ajouts ci-dessus suffisent à appliquer le lot, chacun disant l'exception à la fin de sa puce. Trois puces gardent pourtant des mots que la loi ou le lot démentent ; l'éditeur peut préférer les remplacer (la puce reste une seule puce) :

- `declaration-de-tva.md` l. 63 : « E3 reste vide ; » → « E3, la base des ventes à distance du guichet unique (voir « Guichet unique OSS ») ; » (notice n° 50449#29 : E3 « Ventes à distance taxables dans un autre État membre au profit des personnes non assujetties ») ; l'ajout de la partie (b) devient alors inutile pour E3 et garde E2 et F8.
- `activites-et-limites.md` l. 54 : « guichet unique OSS des ventes à distance dans l'Union (voir « Territoires et ventes hors de France ») ; » → « régime hors Union et régime de l'importation (IOSS) du guichet unique, immatriculation dans un autre pays de l'Union, et vente à distance d'une société sortie du guichet, même après la dénonciation de son option (voir « Guichet unique OSS ») ; » ; l'ajout de la partie (b) devient alors inutile.
- `territoires-et-ventes-hors-de-france.md` l. 73 : « au-delà, la TVA est celle du pays de destination, déclarée par le guichet unique (OSS), qu'un lot ajouté après l'étape 14 codera. » → « au-delà, la TVA est celle du pays de destination, déclarée par le guichet unique (OSS) (voir « Guichet unique OSS ») ; le refus ne vaut que pour une société qui n'y est pas inscrite. » ; l'ajout de la partie (b) devient alors inutile.

Hors des règles, un texte de la maquette ne vaut plus après ce lot, ce que disent les lignes de bande de W19c : la ligne « Retiré » de QM47 dans la bande de `images-module-03/E3.11-dossier-fiche-fiscalite-reglages-de-la-societe.html` et de `images-module-03/E3.13-echeancier-sans-jour-de-depot.html` (« PILIQI ne tient pas le guichet unique OSS »). `donnees-fixes-des-images.md` l. 123 (« les déclarations OSS trimestrielles (déposées hors de PILIQI) ») reste vrai : préparées dans PILIQI, elles se déposent sur impots.gouv.fr ; `donnees-fixes-w19.md` le complète sans le changer.


## (c) Ligne du tableau de `CLAUDE.md`

À placer juste après la ligne de « Territoires (DOM, Guyane, Mayotte, … » :

```
| Guichet unique OSS : champ, inscription notée et sa fin, taux des pays de l'Union, prix, pays et trimestre d'une ligne, avoirs, déclaration trimestrielle préparée, dépôt et paiement notés, retard, registre, comptes, lectures, CA3 et e-reporting | `guichet-unique-oss.md` |
```

## (d) Corrections de la relecture TVA du 20/12/2026

Le relecteur TVA (étude W19) a relevé onze erreurs (A1 à A11) et des doutes (B) ; elles sont appliquées aux règles écrites le 20/12/2026, sans ajouter ni retirer aucune ligne : le nouveau fichier garde ses numéros de ligne, et chaque fichier existant ses puces. Trois points sont des questions nouvelles, QW19-8 à QW19-10, appliquées par leur option a (`questions-w19.md`). La l. 82 cite aussi « TVA exigible et régimes de TVA », « TVA d'une période ». Les textes ci-dessous remplacent, dans la ligne dite, le texte d'avant (après les parties a à c) ; un texte d'après vide retire l'ajout de la partie b.

1. `guichet-unique-oss.md` l. 16 : « une vente à un professionnel ; » → « une vente à un professionnel qui a un n° de TVA de l'Union valide (livraison intracommunautaire), un bien expédié à un professionnel sans n° de TVA de l'Union valide se vendant comme à un particulier (BOI-TVA-CHAMP-10-10-40-60, § 80 ; QW19-9) ; »

2. `guichet-unique-oss.md` l. 16 : « un bien enlevé par le client, vente en France. » → « un bien enlevé par le client, vente en France ; un moyen de transport neuf et un bien monté ou installé par l'établissement ou pour son compte (BOI-TVA-CHAMP-10-10-40-60, § 70), que PILIQI ne tient pas vers un autre pays de l'Union, limite connue (voir « Activités et limites connues ») (QW19-10). »

3. `guichet-unique-oss.md` l. 17 : « dans un autre pays de l'Union. » → « dans un autre pays de l'Union. Une société en franchise en base, au remboursement forfaitaire agricole ou en activité exonérée de TVA ne note pas d'inscription : sa vente à distance au-delà du seuil reste refusée, limite connue (QW19-8). »

4. `guichet-unique-oss.md` l. 22 : « Cette option couvre l'année civile de sa date d'effet et les deux années civiles suivantes » → « Cette option couvre l'année civile de la demande d'inscription et les deux années civiles suivantes »

5. `guichet-unique-oss.md` l. 54 : « Dans le trimestre de la ligne, il s'en déduit ; d'un trimestre déjà déclaré, il devient une correction de ce trimestre, pour ce pays, du montant de sa TVA enregistrée, en négatif, dans la déclaration du trimestre de son émission (guide de l'OSS, question 12). » → « Émis dans le trimestre de sa ligne, il s'en déduit ; émis dans un trimestre suivant, déclaré ou non, il devient une correction du trimestre de la ligne, pour ce pays, du montant de sa TVA enregistrée, en négatif, dans la déclaration du trimestre de son émission (guide de l'OSS, questions 12 et 13). »

6. `guichet-unique-oss.md` l. 55 : « (BOI-TVA-DECLA-20-20-60-20, § 140). » → « (BOI-TVA-DECLA-20-20-60-20, § 140). De même, après la déclaration finale d'une société sortie ou exclue, l'avoir d'une ligne du guichet se liste dans l'« À faire » de l'espace de la société, à régulariser directement auprès du pays du client, hors de PILIQI (BOI-TVA-DECLA-20-20-60-20, § 150 ; règlement 282/2011, art. 61 bis). »

7. `guichet-unique-oss.md` l. 60 : « avoirs du trimestre déduits. » → « avoirs du trimestre sur des lignes du même trimestre déduits. »

8. `guichet-unique-oss.md` l. 75 : « et que des retards trois trimestres de suite peuvent exclure la société du guichet. » → « et que des rappels restés sans dépôt ou sans paiement complet dans les dix jours, trois trimestres de suite, peuvent exclure la société du guichet et de tout régime particulier pendant deux ans (BOI-TVA-DECLA-20-20-60-20, § 80 et 90). »

9. `guichet-unique-oss.md` l. 78 : « par ligne, le pays, le type, le numéro et la date du document, l'établissement, la date d'exigibilité, la base, le taux, la TVA, les acomptes et paiements reçus avec leur date, et, pour un bien, la date d'expédition et les pays de départ et d'arrivée ; » → « par ligne, le pays, le type, la nature du service ou la description et la quantité des biens, le numéro et la date du document et les mentions de la facture s'il y en a une, l'établissement, la date de la livraison ou de la prestation, la date d'exigibilité, la base, le taux, la TVA, les acomptes et paiements reçus avec leur date, pour un bien la date d'expédition et les lieux de départ et d'arrivée, pour un service le pays de résidence confirmé et ce qui l'a fixé ; les retours de biens, avec leur base et leur taux ; »

10. `guichet-unique-oss.md` l. 78 : « (règlement 282/2011, art. 63 quater ; CIBS L. 216-44). » → « (règlement 282/2011, art. 63 quater ; CIBS L. 216-44 ; BOI-TVA-DECLA-30-10-15, § 140). »

11. `guichet-unique-oss.md` l. 82 : « « Écritures générées »). » → « « Écritures générées »). Elle n'entre jamais dans `TvaDeLaPeriode`, la TVA à payer de la CA3, le report du crédit ni une carte de la TVA (voir « TVA exigible et régimes », « TVA d'une période »). »

12. `guichet-unique-oss.md` l. 86 : « « Page TVA ») » → « « Page « TVA » ») »

13. `guichet-unique-oss.md` l. 95 : « leurs avoirs en ligne F8, » → « les avoirs des unes et des autres en ligne F8, »

14. `guichet-unique-oss.md` l. 100 : « CIBS L. 112-4-2 pour Monaco. » → « CIBS L. 112-4-2 pour Monaco ; un bien vendu à un particulier d'Irlande du Nord est-il une vente à distance de l'Union, au taux du Royaume-Uni, déclarée sous XI (guide de HMRC sur les mouvements de biens entre l'Irlande du Nord et l'Union, § 6.16), alors que PILIQI en ferait une exportation et que la TEDB n'a pas de taux XI ? ; services à un particulier situés dans un autre pays de l'Union (immeuble, manifestation, restauration, transport, location de courte durée) : le guichet les couvre tous et ne laisse pas en écarter (BOI-TVA-DECLA-20-20-60-10, § 10 et 110) : PILIQI les refuse-t-il ? ; régime dérogatoire d'un professionnel sans n° de TVA (QW19-9) ; moyen de transport neuf et bien monté ou installé (QW19-10). »

15. `guichet-unique-oss.md` l. 101 : « la lie-t-elle de même ? » → « la lie-t-elle de même ? L'option court-elle de l'année de la demande ou de l'année de la date d'effet (§ 250 et 260 : « deux années civiles en plus de celle au cours de laquelle elle a été exercée ») ; la « durée minimale de deux ans » de BOI-TVA-CHAMP-20-20-30, § 30 ; le seuil n'est ouvert qu'à la société établie dans un seul pays de l'Union (BOI-TVA-CHAMP-20-50-40-20, § 220), ce que la case du seuil ne demande pas ; société en franchise en base qui dépasse le seuil (CIBS L. 233-14 ; QW19-8). »

16. `guichet-unique-oss.md` l. 102 : « sur EUR-Lex. » → « sur EUR-Lex ; corrections après la déclaration finale : note 24 du guide de l'OSS contre BOI-TVA-DECLA-20-20-60-20, § 150 (art. 61 bis) ; exclusion au jour du transfert du lieu d'établissement (guide, tableau 5) ; rappels comptés pour l'exclusion, un impayé de moins de 100 € par période n'y entrant pas (§ 80 et 90). »

17. `guichet-unique-oss.md` l. 105 : « art. 66 et 167 bis modifiés. » → « art. 66 et 167 bis modifiés, et leur date d'effet pour une inscription qui prend effet en 2026 ; service continu (abonnement) exigible à la fin de chaque période (directive, art. 64) ; une vente du guichet compte-t-elle dans le prorata d'une société mixte (directive, art. 169, a) ? »

18. `guichet-unique-oss.md` l. 110 : « ancien CGI, art. 290, et son article du CIBS. » → « ancien CGI, art. 290, et son article du CIBS ; BOI-TVA-DECLA-20-30-50-20 (ventes à distance « non situées en France ») ; un service du guichet n'entre pas dans l'e-reporting des paiements. »

19. `tva-exigible-et-regimes.md` l. 16 : « chacun dans le mois de son établissement : » → « chacun dans le mois de son établissement, jamais la TVA d'une ligne du guichet unique (OSS), due au pays du client, qui n'entre ni dans la TVA collectée, ni dans la TVA à payer, ni dans le report du crédit, ni dans une carte de la TVA, seule sa base allant sur la CA3, en ligne E3 ou E2, au mois où sa TVA devient exigible (voir « Guichet unique OSS », « Trimestre d'une ligne », « CA3 et e-reporting ») (décision de Claude, option recommandée, 20/12/2026, S297, S307) : »

20. `tva-exigible-et-regimes.md` l. 19 : « un service du guichet unique (OSS) à l'acompte reçu avant ou à son exécution, jamais à l'encaissement (CIBS L. 214-8 ; voir « Guichet unique OSS », « Trimestre d'une ligne ») (décision de Claude, option recommandée, 20/12/2026, S297) ; » → «  »

21. `territoires-et-ventes-hors-de-france.md` l. 71 : « Une société inscrite au guichet unique (OSS) n'a ni ce refus ni la case, de la date d'effet de son inscription à sa fin (voir « Guichet unique OSS », « Inscription notée ») (décision de Claude, option recommandée, 20/12/2026, S292, QW19-4). » → « Une société inscrite au guichet unique (OSS) n'a ni ce refus ni la case de la date d'effet de son inscription à sa fin ; après sa fin, toute vente à distance est refusée (voir « Guichet unique OSS », « Fin de l'inscription ») (décision de Claude, option recommandée, 20/12/2026, S292, S293, QW19-4, QW19-7). »

22. `territoires-et-ventes-hors-de-france.md` l. 49 : « Sinon la vente reste à la TVA française. » → « Sinon la vente reste à la TVA française. Un bien expédié à un client d'un autre pays de l'Union qui n'a pas de n° de TVA de l'Union valide se vend comme à un particulier, en vente à distance (voir « Vente à distance dans l'Union » ci-dessous et « Guichet unique OSS ») (BOI-TVA-CHAMP-10-10-40-60, § 80) (décision de Claude, option recommandée, 20/12/2026, S291, QW19-9). »

23. `activites-et-limites.md` l. 54 : « l'immatriculation dans un autre pays de l'Union et la vente à distance d'une société sortie du guichet, même après la dénonciation de son option (décision de Claude, option recommandée, 20/12/2026, S291, QW19-7) ; » → « l'immatriculation dans un autre pays de l'Union, la vente à distance d'une société sortie du guichet, même après la dénonciation de son option, ou d'une société sans TVA en France (franchise en base, remboursement forfaitaire agricole, activité exonérée) au-delà du seuil, et la vente d'un moyen de transport neuf ou d'un bien monté ou installé dans un autre pays de l'Union (décision de Claude, option recommandée, 20/12/2026, S291, QW19-7, QW19-8, QW19-10) ; »

24. `declaration-de-tva.md` l. 63 : « F8 leurs avoirs, » → « F8 les avoirs des unes et des autres, »

25. `vitesse-et-tables-de-totaux.md` l. 24 : « et, pour un avoir d'un trimestre déjà déclaré, le trimestre qu'il corrige (voir « Guichet unique OSS ») » → « et, pour un avoir émis dans un trimestre suivant celui de sa ligne, le trimestre qu'il corrige ; son jour est celui où sa TVA devient exigible, jamais un encaissement (voir « Guichet unique OSS ») »

26. `isolation-espace-de-la-societe.md` l. 38 : « seul le registre de chaque trimestre, téléchargé par qui voit la TVA de la société, nomme chaque document et son établissement (voir « Guichet unique OSS », « Registre ») » → « le registre de chaque trimestre, téléchargé par qui voit la TVA de la société, et les listes de l'« À faire » de l'inscription notée et des avoirs à régulariser hors du guichet, qu'il voit seul, nomment chaque document et son établissement (voir « Guichet unique OSS », « Inscription notée », « Avoir d'une ligne du guichet », « Registre ») »

27. `tableau-de-bord.md` l. 46 : « Une déclaration du guichet unique (OSS) non déposée ou non payée à sa date limite y entre de même » → « Une déclaration du guichet unique (OSS) non déposée ou non payée à sa date limite y entre aussi, quel que soit le régime de TVA de la société »

Seconde relecture TVA du 20/12/2026 : QW19-9 précisé (n° non donné, n° que VIES ne dit pas valide, produits soumis à accise), exclusion de la société en lecture seule gardée dans l'« À faire », base d'un avoir en F8, et `territoires-et-ventes-hors-de-france.md` l. 72 précisé (au-delà du seuil, refus pour une société non inscrite).

28. `guichet-unique-oss.md` l. 15 : « à un particulier d'un autre pays de l'Union ; » → « à un particulier d'un autre pays de l'Union, ou à un professionnel qui ne donne aucun n° de TVA de l'Union, hors produit soumis à accise (BOI-TVA-CHAMP-10-10-40-60, § 80 ; QW19-9) ; »

29. `guichet-unique-oss.md` l. 16 : « une vente à un professionnel qui a un n° de TVA de l'Union valide (livraison intracommunautaire), un bien expédié à un professionnel sans n° de TVA de l'Union valide se vendant comme à un particulier (BOI-TVA-CHAMP-10-10-40-60, § 80 ; QW19-9) ; » → « une vente à un professionnel qui donne un n° de TVA de l'Union : livraison intracommunautaire si VIES le dit valide le jour même, sinon vente à la TVA française (voir « Territoires et ventes hors de France », « VIES ») ; un produit soumis à accise expédié à un professionnel sans n° de TVA de l'Union, vendu à la TVA française, PILIQI ne connaissant pas les accises (BOI-TVA-CHAMP-10-10-40-60, § 80 ; QW19-9) ; »

30. `territoires-et-ventes-hors-de-france.md` l. 49 : « Un bien expédié à un client d'un autre pays de l'Union qui n'a pas de n° de TVA de l'Union valide se vend comme à un particulier, en vente à distance (voir « Vente à distance dans l'Union » ci-dessous et « Guichet unique OSS ») (BOI-TVA-CHAMP-10-10-40-60, § 80) (décision de Claude, option recommandée, 20/12/2026, S291, QW19-9). » → « Un bien expédié à un client d'un autre pays de l'Union qui ne donne aucun n° de TVA de l'Union se vend comme à un particulier, en vente à distance, sauf un produit soumis à accise vendu à un professionnel, qui reste à la TVA française ; un n° donné que VIES ne dit pas valide le jour même laisse la vente à la TVA française (voir « VIES » ci-dessous, « Vente à distance dans l'Union » ci-dessous et « Guichet unique OSS ») (BOI-TVA-CHAMP-10-10-40-60, § 80) (décision de Claude, option recommandée, 20/12/2026, S291, QW19-9). »

31. `tableau-de-bord.md` l. 46 : « y entre aussi, quel que soit le régime de TVA de la société (voir « Guichet unique OSS », « Retard ») » → « y entre aussi, quel que soit le régime de TVA de la société, jamais pour une société en lecture seule (voir « Guichet unique OSS », « Retard », « Société suspendue, résiliée ou révoquée ») »

32. `tva-exigible-et-regimes.md` l. 16 : « seule sa base allant sur la CA3, en ligne E3 ou E2, au mois où sa TVA devient exigible » → « seule sa base allant sur la CA3, en ligne E3 ou E2, celle de son avoir en ligne F8, au mois où sa TVA devient exigible »

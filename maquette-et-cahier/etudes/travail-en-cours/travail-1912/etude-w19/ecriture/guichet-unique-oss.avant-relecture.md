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

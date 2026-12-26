---
paths:
  - "app/Domain/Tva/**/GuichetUnique*"
  - "app/Domain/Tva/**/VentesADistance*"
  - "app/Domain/Tva/**/DeclarationOss*"
  - "app/Filament/Societe/**/GuichetUnique*"
  - "app/Filament/Societe/**/VentesADistance*"
  - "tests/**/GuichetUnique*"
  - "database/migrations/*_create_inscriptions_oss_table.php"
  - "database/migrations/*_create_paiements_oss_table.php"
---

# Guichet unique (OSS)

Ventes à distance dans l'Union et leur seuil, inscription au guichet unique notée et sa fin, déclaration trimestrielle préparée, dépôt et paiement notés, retard, registre.

## Boutons qui l’ouvrent

- « Guichet unique (OSS) et Ventes à distance dans l’Union (depuis « Paramètres fiscaux » et « TVA ») » (page hors menu) : Propriétaire et qui voit la TVA de la société

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Noter le paiement | N7.15 | La fenêtre, avec la double authentification, note un paiement de la déclaration. | `paiements_oss` | GUO67, GUO68, GUO69 |
| Noter le dépôt | N7.15 | La fenêtre, avec la double authentification, note le dépôt avec sa date, sa référence, son attestation et son total, et fige la déclaration. | `declarations_fiscales`, `valeurs_declaration`, `fichiers_en_controle_societe`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer` | GUO67, GUO68, GUO69, CPT39 |
| Noter l’inscription | N7.8 | La fenêtre, avec la double authentification, note l’inscription au guichet unique et sa date d’effet. | `inscriptions_oss`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements` | GUO19, GUO20, GUO28 |
| Noter la fin | N7.8 | Note la fin de l’inscription, avec son dernier jour et sa nature, avec la double authentification. | `inscriptions_oss`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements` | GUO27, GUO20, GUO28 |
| Annuler cette note | N7.8 | La fenêtre, avec son motif et la double authentification, annule la note faite par erreur, tant qu’aucune ligne n’a été taxée au guichet ; la note reste gardée. | `inscriptions_oss`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements` | GUO25, GUO20 |
| Cocher la case | N7.8 | Note que le seuil de 10 000 € HT des ventes à distance est dépassé hors de PILIQI. | `regimes_tva_societe` | TER71 |

### Sans effet

- Modifier
- Télécharger (CSV)
- Télécharger (XLSX)
- Télécharger le registre (CSV)
- Télécharger le registre (XLSX)
- Noter la fin de l’inscription

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| E7.9 | `images-module-1d/images-module-07-E7.9-tva-de-la-societe-guichet-unique` | TVA ; TVA de novembre 2027 · CA3 ; Déclaration CA3 · calculée en direct depuis la comptabilité ; Comment ce montant est calculé ; Règles appliquées ; Ventes dans l’Union ; Votre crédit de TVA ; Décla… |
| N7.15 | `images-module-07/N7.15-declaration-guichet-unique-paiement-note`, `images-module-07/N7.15-declaration-oss-deposee`, `images-module-07/N7.15-declaration-oss-en-retard`, `images-module-07/N7.15-declaration-oss-noter-le-depot`, `images-module-07/N7.15-declaration-oss-noter-le-paiement`, `images-module-07/N7.15-declaration-oss-prete`, `images-module-07/N7.15-guichet-unique-oss` | Guichet unique (OSS) ; Ventes du trimestre ; Corrections des trimestres précédents ; À payer par pays ; Déclarations |
| N7.8 | `images-module-1d/images-module-07-N7.8-fenetre-annuler-cette-note`, `images-module-07/N7.8-ventes-a-distance`, `images-module-07/N7.8-ventes-a-distance-approche-du-seuil`, `images-module-07/N7.8-ventes-a-distance-inscrite-au-guichet-unique`, `images-module-07/N7.8-ventes-a-distance-lecture`, `images-module-07/N7.8-ventes-a-distance-noter-l-inscription`, `images-module-07/N7.8-ventes-a-distance-noter-la-fin-de-l-inscription`, `images-module-07/N7.8-ventes-a-distance-seuil-depasse`, `images-module-07/N7.8-ventes-distance-fin-inscription-notee` | Ventes à distance dans l’Union ; Année 2026 ; Année 2027 ; Seuil dépassé hors de PILIQI ; Guichet unique (OSS) |

## Boutons qui ouvrent

- « Ventes à distance dans l’Union » (E7.9) : N7.8 · Guichet unique · Annuler cette note
- « Guichet unique (OSS) » (E7.9) : N7.15 · Guichet unique (OSS)
- « attestation-depot-OSS-T4-2027.pdf » (N7.15)
- « Déclarations du guichet unique » (N7.8) : N7.15 · Guichet unique (OSS)
- « Cocher la case » (N7.8) : N7.8 · Ventes à distance dans l’Union

## Mène à

- `societe/charges` : « Modifier »
- `societe/tva` : « Ventes dans l’Union »

## Tables

- `inscriptions_oss` : les inscriptions de la société au guichet unique (OSS) qu'elle a notées, avec leur date d'effet et leur fin.
- `paiements_oss` : chaque paiement noté d'une déclaration du guichet unique (OSS) ; une correction est une nouvelle note, qui remplace celle qu'elle désigne.

## Lot

- L45

## Fichiers communs

- `commun/isolation`, `commun/isolation-espace-de-la-societe`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/vitesse-et-tables-de-totaux`, `commun/outillage`, `commun/demandes-repetees`, `commun/ecritures-comptables`, `commun/versions-des-regles-fiscales`, `commun/ventes-hors-de-france`, `commun/organisation`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

### Guichet unique OSS

- [GUO14] Champ du guichet unique, régime de l'Union (CIBS L. 216-21 et L. 216-24 ; ancien CGI, art. 298 sexdecies G ; directive 2006/112/CE, art. 369 bis à 369 duodecies) (décision de Claude, option recommandée) :
  - [GUO15] Y vont, pour une société inscrite, les lignes d'un établissement de la métropole, Corse comprise : une ligne de nature « Vente à distance dans l'Union », biens expédiés par l'établissement ou pour son compte à un particulier d'un autre pays de l'Union, ou à un professionnel qui ne donne aucun n° de TVA de l'Union, hors produit soumis à accise (BOI-TVA-CHAMP-10-10-40-60, § 80) ; une ligne d'un service marqué « Service électronique, de télécommunication ou de radiodiffusion » vendue à un particulier qui réside dans un autre pays de l'Union.
  - [GUO16] N'y vont jamais : une vente d'un établissement de la Guadeloupe, de la Martinique ou de La Réunion (exportation) ; une vente d'un établissement de la Guyane, de Mayotte, de Saint-Martin, de Saint-Barthélemy ou de Saint-Pierre-et-Miquelon ; une vente vers Monaco, vente en France ; une vente vers un territoire hors de l'Union pour la TVA (îles Canaries, Ceuta, Melilla, îles Åland, mont Athos, Heligoland, Büsingen, Livigno, Campione d'Italia, eaux italiennes du lac de Lugano : directive, art. 6), qui est une exportation ; une ligne sur la marge ; une vente à un professionnel qui donne un n° de TVA de l'Union : livraison intracommunautaire si VIES le dit valide le jour même, sinon vente à la TVA française (voir « Territoires et ventes hors de France », « VIES ») ; un produit soumis à accise expédié à un professionnel sans n° de TVA de l'Union, vendu à la TVA française, PILIQI ne connaissant pas les accises (BOI-TVA-CHAMP-10-10-40-60, § 80) ; un bien enlevé par le client, vente en France ; un moyen de transport neuf et un bien monté ou installé par l'établissement ou pour son compte (BOI-TVA-CHAMP-10-10-40-60, § 70), que PILIQI ne tient pas vers un autre pays de l'Union, limite connue (voir « Activités et limites connues »).
  - [GUO17] PILIQI ne tient ni le régime hors Union ni le régime de l'importation (IOSS), ni une immatriculation de la société dans un autre pays de l'Union. Une société en franchise en base, au remboursement forfaitaire agricole ou en activité exonérée de TVA ne note pas d'inscription : sa vente à distance au-delà du seuil reste refusée, limite connue.
- [GUO19] Inscription notée (décision de Claude, option recommandée) :
  - [GUO20] La société s'inscrit sur impots.gouv.fr, jamais par PILIQI. Le propriétaire note l'inscription sur la page « Ventes à distance dans l'Union » de l'espace de la société : la date de sa demande et sa date d'effet, avec la double authentification ; la note porte son jeton de demande répétée, s'inscrit au journal d'audit de la société et au journal des événements de chaque établissement de la métropole et de la Corse, et ne s'efface jamais.
  - [GUO21] La date d'effet est le premier jour du trimestre civil qui suit la demande, ou le jour de la première vente du guichet quand la demande est faite au plus tard le 10 du mois qui suit cette vente (règlement d'exécution (UE) n° 282/2011, art. 57 quinquies) ; PILIQI refuse toute autre date : « La date d'effet est le premier jour du trimestre qui suit votre demande, ou le jour de votre première vente au guichet si vous avez demandé l'inscription au plus tard le 10 du mois suivant. »
  - [GUO22] L'inscription vaut renonciation à la qualité de petit vendeur à distance (CIBS L. 232-17 ; ancien CGI, art. 259 D, II, 2° ; BOI-TVA-CHAMP-20-20-30, § 30 et 40 ; BOI-TVA-DECLA-20-20-60-10, § 120) : de sa date d'effet, toute ligne du champ se taxe au taux du pays du client, même sous le seuil de 10 000 €. Cette option couvre l'année civile de la demande d'inscription et les deux années civiles suivantes, puis se renouvelle par périodes de deux années civiles, sauf dénonciation écrite au service des impôts au plus tard le 31 octobre de la dernière année d'une période, qui prend effet le 1er janvier suivant (BOI-TVA-CHAMP-20-50-40-20, § 250 et 260).
  - [GUO23] De sa date d'effet, la vente à distance n'est plus refusée pour le seuil ; le cumul du seuil reste montré, et la case datée du dépassement ne se demande plus tant que dure l'inscription ; ses cases déjà cochées restent lisibles.
  - [GUO24] Les documents émis à la TVA française avec une ligne du champ datée depuis la date d'effet se listent dans l'« À faire » de l'espace de la société (numéro, date, établissement, client, montant TTC), à qui y voit la TVA de la société, sans rien recalculer ; chacun se corrige au choix de la société avec son comptable.
  - [GUO25] Une note faite par erreur s'annule, avec son motif et la double authentification, tant qu'aucune ligne n'a été taxée au guichet depuis sa date d'effet ; ensuite, seule une note de fin la clôt.
- [GUO27] Fin de l'inscription (décision de Claude, option recommandée) :
  - [GUO28] Le propriétaire note de même la fin : « Sortie demandée », déclarée sur impots.gouv.fr au moins 15 jours avant la fin d'un trimestre, ou « Exclusion par l'administration », avec sa date d'effet, toujours le premier jour d'un trimestre civil (règlement 282/2011, art. 57 octies et 58 ; BOI-TVA-DECLA-20-20-60-20, § 50, 80 et 90).
  - [GUO29] Après la fin, une ligne du champ est refusée : « La société n'est plus inscrite au guichet unique (OSS) : cette vente à distance ne peut pas se faire dans PILIQI. » L'option de l'inscription court encore (voir « Inscription notée ») et PILIQI ne note pas sa dénonciation ; une nouvelle inscription notée lève le refus. Une fin notée après sa date d'effet liste dans l'« À faire » de l'espace de la société, à qui y voit la TVA de la société, les documents dont la TVA d'une ligne du guichet devient exigible depuis cette date (voir « Trimestre d'une ligne »), à régulariser directement auprès du pays du client avec le comptable ; ils n'entrent dans aucune déclaration et leur TVA reste en `44575` jusqu'à une écriture saisie de qui tient la comptabilité ; dans un exercice « Tenue hors de PILIQI », la liste le dit seulement (décision de Claude, option recommandée).
  - [GUO30] Une exclusion pour manquements répétés porte la date jusqu'à laquelle la société ne peut se réinscrire, deux ans après son effet ; PILIQI refuse d'ici là toute nouvelle note d'inscription.
  - [GUO31] La déclaration du dernier trimestre inscrit reste due et se prépare comme les autres.
- [GUO33] Taux de TVA des pays de l'Union (décision de Claude, option recommandée) :
  - [GUO34] Ils sont un référentiel du site (voir « Outillage », « Référentiels du site ») : par pays, chaque taux avec son libellé, sa date de début, sa date de fin et la date où l'éditeur l'a lu dans la base des taxes en Europe (TEDB) de la Commission européenne, source de chaque ligne ; en ajout seul, rempli par une migration ou une commande de l'éditeur, jamais par un appel au réseau.
  - [GUO35] Une ligne du champ propose la liste des taux du pays du client en vigueur à la date de l'opération, son taux normal choisi d'office, que l'établissement change ; la ligne garde le taux choisi, jamais recalculé.
  - [GUO36] Un pays sans taux en vigueur connu à cette date refuse la vente : « Les taux de TVA de [pays] à cette date ne sont pas encore dans PILIQI : écrivez à l'éditeur. »
- [GUO38] Prix d'une ligne au taux du pays du client (décision de Claude, option recommandée) :
  - [GUO39] Elle garde le prix hors taxe de la vente en France : le PU HT d'un article, calculé comme pour une vente exonérée (voir « Prix et TVA des ventes », « Ventes exonérées et franchise »), puis son PU TTC vaut ce PU HT × (1 + le taux du pays), arrondi une fois au centime le plus proche, un demi-centime exact au centime supérieur ; la ligne se calcule ensuite comme toute ligne.
  - [GUO40] Exemple : Écouteurs Bluetooth à 39,90 € TTC en France, PU HT 33,25 € ; vendus en Belgique à 21 % : PU TTC 40,23 €, TVA 6,98 €.
  - [GUO41] Les frais de livraison suivent le taux des biens (voir « Prix et TVA des ventes ») ; une remise se calcule sur le PU TTC de la ligne.
- [GUO43] Pays du client (décision de Claude, option recommandée) :
  - [GUO44] Pour un bien : le pays de l'adresse de livraison (« Pays ou territoire »), le transport étant « Expédié par l'établissement ou pour son compte ».
  - [GUO45] Pour un service : le pays où réside le particulier, lu sur sa fiche, que l'établissement confirme sur la vente ; la société garde hors de PILIQI les preuves de ce pays (règlement 282/2011, art. 24 ter à 24 septies).
  - [GUO46] Le pays s'imprime avec l'adresse sur la facture ; ticket et facture suivent les règles françaises (CIBS L. 216-29), sans mention propre au guichet (voir « Documents de vente »).
- [GUO48] Trimestre d'une ligne (décision de Claude, option recommandée) :
  - [GUO49] Une ligne entre dans le trimestre où sa TVA devient exigible : un bien, à sa livraison, ou à l'acompte reçu avant ; un service, à l'acompte reçu avant, ou à son exécution, jamais à l'encaissement (CIBS L. 214-8 ; guide de l'OSS révisé au 01/01/2027, « topic 3 ») ; l'option pour les débits n'y change rien.
  - [GUO50] Une ligne dont la TVA devient exigible dans un trimestre dont la déclaration est déjà déposée entre dans la déclaration suivante, en correction de ce trimestre.
- [GUO52] Avoir d'une ligne du guichet (décision de Claude, option recommandée) :
  - [GUO53] Il garde le pays et le taux de la ligne qu'il corrige.
  - [GUO54] Émis dans le trimestre de sa ligne, il s'en déduit ; émis dans un trimestre suivant, déclaré ou non, il devient une correction du trimestre de la ligne, pour ce pays, du montant de sa TVA enregistrée, en négatif, dans la déclaration du trimestre de son émission (guide de l'OSS, questions 12 et 13).
  - [GUO55] Une correction se fait dans les trois ans qui suivent la date limite du trimestre corrigé ; au-delà, l'avoir se liste dans l'« À faire » de l'espace de la société, à régulariser directement auprès du pays du client, hors de PILIQI (BOI-TVA-DECLA-20-20-60-20, § 140). Un avoir émis depuis la date d'effet de la fin, avant le dépôt noté de la déclaration finale, y entre dans les trois ans : déduit de ses lignes s'il corrige une ligne de son trimestre, en correction s'il corrige une ligne d'un trimestre précédent (règlement 282/2011, art. 61, § 1, et 61 bis, § 1 ; guide de l'OSS, partie 2, question 11 ; décision de Claude, option recommandée). De même, après le dépôt noté de la déclaration finale d'une société sortie ou exclue, l'avoir d'une ligne du guichet se liste dans l'« À faire » de l'espace de la société, à régulariser directement auprès du pays du client, hors de PILIQI (BOI-TVA-DECLA-20-20-60-20, § 150 ; règlement 282/2011, art. 61 bis).
- [GUO57] Déclaration du guichet unique (décision de Claude, option recommandée) :
  - [GUO58] PILIQI la prépare pour chaque trimestre civil d'inscription, sur la page « Guichet unique (OSS) » de l'espace de la société, et ne la transmet jamais : la société la dépose sur impots.gouv.fr.
  - [GUO59] Date limite : le dernier jour du mois qui suit le trimestre, 30 avril, 31 juillet, 31 octobre et 31 janvier (BOI-TVA-DECLA-20-20-60-20, § 110 et 120), lue au calendrier fiscal de l'année (voir « Outillage », « Référentiels du site »).
  - [GUO60] Lignes : une par pays, type (« Biens » ou « Services ») et taux, avec la base hors taxe, la TVA enregistrée des documents et la TVA du portail, base × taux arrondie au centime le plus proche, montrées côte à côte avec une phrase qui dit pourquoi ; bases et TVA en centimes, lues dans les tables de totaux, avoirs du trimestre sur des lignes du même trimestre déduits.
  - [GUO61] Corrections : une par trimestre corrigé et par pays, du montant de TVA, positif ou négatif, sans taux.
  - [GUO62] Totaux : par pays, la TVA du portail plus ses corrections, qui peut être négative et ne se compense jamais avec un autre pays ; le total à payer, somme des pays positifs, jamais négatif ; un pays négatif dit « Remboursé par [pays] après le dépôt. ».
  - [GUO63] Un trimestre sans ligne ni correction a sa déclaration « néant », due comme les autres ; la société sortie ou exclue dépose aussi celle de son dernier trimestre.
  - [GUO64] « Télécharger (CSV) » et « Télécharger (XLSX) » donnent les lignes, les corrections et les totaux, à recopier sur le portail.
  - [GUO65] Avant son dépôt noté, la déclaration se relit à chaque ouverture ; une fois notée déposée, ses lignes et ses totaux se figent.
- [GUO67] Dépôt et paiement notés (décision de Claude, option recommandée) :
  - [GUO68] Le dépôt se note : sa date, le numéro de référence unique de la déclaration, l'attestation de dépôt (PDF) en pièce jointe, avec ses montants figés, et le total à payer déclaré, prérempli de celui de la déclaration préparée ; dès son dépôt noté, le total à payer de la déclaration est ce total déclaré ; le paiement se note : sa date, son montant et la référence de son virement, qui cite le numéro de référence unique (BOI-TVA-DECLA-20-20-60-20, § 160).
  - [GUO69] Les notent le propriétaire, l'expert-comptable déclaré qui voit la TVA de la société et, dans le dossier de son client, le chef de mission d'un cabinet lié qui voit la TVA de la société, avec la double authentification ; chaque note porte son jeton de demande répétée, s'inscrit au journal d'audit de la société et ne s'efface jamais ; chaque paiement se note à part et s'ajoute aux précédents ; une erreur se corrige par une nouvelle note, avec son motif, qui remplace celle qu'elle désigne ; un paiement ne se note qu'après le dépôt noté ; une note de paiement déjà affectée ne se remplace que par une note du même montant et de la même déclaration, sinon son affectation se défait d'abord (voir « Comptabilité de la société : clôture, banque et trésorerie », « Banque ») ; une note de dépôt déjà écrite qui change la date ou le total déclaré fait supprimer par PILIQI le brouillard de l'écriture du dépôt, ou extourner cette écriture validée par une extourne liée, ses lettrages délettrés, puis la refaire d'après la nouvelle note, comme le dit « Comptes » ; quand le total déclaré change, les affectations des paiements de la déclaration se défont d'abord (voir « Comptabilité de la société : clôture, banque et trésorerie », « Banque ») (décision de Claude).
  - [GUO70] États : « En cours » (trimestre pas fini), « À déposer », « Déposée · reste à payer [montant] », « Payée », « Déposée · rien à payer » (total à payer nul, hors « néant »), « Néant · déposée », « En retard » (date limite passée sans dépôt noté) ; un paiement partiel laisse « reste à payer » ; des paiements au-delà du total à payer déclaré laissent « Payée · trop-payé [montant] ».
  - [GUO71] PILIQI ne paie rien, ne lit aucun compte et ne calcule ni pénalité ni intérêt (voir « Déclaration de TVA », « Retard de dépôt »).
- [GUO73] Retard (décision de Claude, option recommandée) :
  - [GUO74] Dès le lendemain de la date limite sans dépôt noté, l'« À faire » de l'espace de la société le dit, en rouge, à qui voit la TVA de la société : « Déclaration du guichet unique (OSS) du [n]e trimestre [année] non déposée, date limite le [date] : déposez-la sur impots.gouv.fr, puis notez son dépôt. » ; de même pour un reste à payer.
  - [GUO75] La page rappelle que le service des impôts relance le 10e jour, que les pays du client appliquent ensuite leurs pénalités, et que des rappels restés sans dépôt ou sans paiement complet dans les dix jours, trois trimestres de suite, peuvent exclure la société du guichet et de tout régime particulier pendant deux ans (BOI-TVA-DECLA-20-20-60-20, § 80 et 90).
- [GUO77] Registre (décision de Claude, option recommandée) :
  - [GUO78] Chaque trimestre a son registre, téléchargeable (CSV et XLSX) par qui voit la TVA de la société : par ligne, le pays, le type, la nature du service ou la description et la quantité des biens, le numéro et la date du document et les mentions de la facture s'il y en a une, l'établissement, la date de la livraison ou de la prestation, la date d'exigibilité, la base, le taux, la TVA, les acomptes et paiements reçus avec leur date, pour un bien la date d'expédition et les lieux de départ et d'arrivée, pour un service le pays de résidence confirmé et ce qui l'a fixé ; les retours de biens, avec leur base et leur taux ; les avoirs avec le document qu'ils corrigent (règlement 282/2011, art. 63 quater ; CIBS L. 216-44 ; BOI-TVA-DECLA-30-10-15, § 140).
  - [GUO79] Il se lit dans les documents des établissements, se garde dix ans comme eux (voir « Conservation et effacements ») et se refait à l'identique à chaque demande.
- [GUO81] Comptes (un seul compte : décision de l'éditeur ; décision de Claude) :
  - [GUO82] La TVA d'une ligne du guichet se crédite au compte `44575` « TVA due au guichet unique (OSS) », sous `4457`, un seul compte pour tous les pays, PILIQI n'en ouvrant aucune subdivision par pays, jamais en `44571`, `44585` ni `4673` ; le détail par pays est dans la déclaration et le registre ; l'écriture d'un document porte une ligne de `44575` par trimestre où entrent ses lignes du guichet. L'écriture du dépôt noté, au journal `TV`, à la date du dépôt, porte l'écart entre la TVA enregistrée de la déclaration (ses lignes et ses corrections) et la somme des totaux de ses pays (TVA du portail plus ses corrections) : au crédit de `44575` contre `658` quand cette somme est la plus haute, au débit de `44575` contre `758` sinon ; puis le total négatif d'un pays passe au débit de `4674` « Sommes à recevoir au titre du guichet unique (OSS) », sous `467`, au crédit de `44575`, qui garde ainsi le total à payer de la déclaration ; une déclaration sans écart ni pays négatif, « néant » comprise, dont le total déclaré est celui de la déclaration préparée, n'a pas d'écriture (voir « Comptabilité de la société », « Écritures générées »). Si le total à payer déclaré diffère de celui de la déclaration préparée (ventes déclarées au portail hors de PILIQI, erreur), l'écriture du dépôt n'est pas générée : elle naît au brouillard, préremplie, sa pièce l'attestation de dépôt, et entre à l'« À faire » de qui tient la comptabilité, qui la complète ; dans un exercice « Tenue hors de PILIQI », ce brouillard ne naît pas : l'écriture du dépôt se génère d'après la déclaration préparée quand elle a un écart ou un pays négatif, et l'écart entre les deux totaux s'affiche seulement sur la déclaration notée (décision de Claude, option recommandée). Le paiement noté n'a pas d'écriture : une opération de débit du même montant se propose contre lui, et son affectation débite `44575` contre le compte de la banque, ce qui dépasse le total à payer déclaré, diminué des paiements déjà affectés à la déclaration, allant au débit de `4674` ; un paiement ne vaut que pour sa déclaration (règlement d'exécution (UE) n° 282/2011, art. 62 et 63 ; BOI-TVA-DECLA-20-20-60-20, § 160). L'opération de crédit d'un remboursement se propose contre la somme à recevoir du même montant (pays et déclaration, ou trop-payé d'une déclaration), qu'elle solde et avec laquelle elle se lettre ; un remboursement d'un autre montant, partagé entre plusieurs pays ou imputé par un pays sur une autre dette se règle par une écriture saisie de qui tient la comptabilité (règlement 282/2011, art. 63, 2e alinéa ; guide de l'OSS, partie 2, questions 11 et 13, et partie 3, question 5). L'avoir d'une ligne du guichet qu'aucune déclaration ne reprend, à régulariser directement auprès du pays du client (voir « Avoir d'une ligne du guichet »), débite `4674` au lieu de `44575`. PILIQI propose de lettrer ensemble les lignes de `44575` d'une déclaration quand elles se soldent : à l'écriture de son dépôt si son total à payer est nul, sinon par ses paiements affectés. La TVA du guichet n'entre jamais dans `TvaDeLaPeriode`, la TVA à payer de la CA3, le report du crédit ni une carte de la TVA (voir « TVA exigible et régimes de TVA », « TVA d'une période »).
  - [GUO83] La TVA des achats se déduit toujours sur la CA3 ; rien ne se déduit au guichet (BOI-TVA-DECLA-20-20-60-20, § 170).
- [GUO85] Lectures (décision de Claude, option recommandée) :
  - [GUO86] La page « Guichet unique (OSS) », ses déclarations et ses registres ont les lecteurs de la page « TVA » (voir « Déclaration de TVA », « Page « TVA » ») ; la note de l'inscription et de sa fin se lit sur la page « Ventes à distance dans l'Union », par les mêmes ; un établissement ne voit que ses lignes, leur taux et leur pays, jamais un cumul, une déclaration ni l'inscription.
  - [GUO87] Dans un établissement, une vente refusée faute d'inscription dit, sans montant ni autre établissement : « La société a dépassé le seuil des ventes à distance dans l'Union : cette vente se taxe dans le pays du client, par le guichet unique (OSS). Le propriétaire doit inscrire la société sur impots.gouv.fr, puis le noter dans PILIQI. »
  - [GUO88] Le cabinet lié qui voit la TVA de la société lit la déclaration du guichet dans l'onglet « TVA » du dossier, et ses échéances dans celles de la société (décision de Claude).
- [GUO90] Guichet unique dans le forfait (décision de Claude, option recommandée) : l'inscription, la vente au taux du pays du client, la déclaration préparée, ses notes et son registre sont dans le forfait ; la page « Ventes à distance dans l'Union » s'ouvre depuis « Paramètres fiscaux », et aussi depuis la page « TVA » avec « TVA en temps réel » ; elle mène à « Guichet unique (OSS) ».
- [GUO92] Société suspendue, résiliée ou révoquée (décision de Claude, option recommandée) : comme la CA3, la déclaration du guichet ne se prépare plus ; les déclarations, notes et registres déjà faits restent lisibles et téléchargeables.
- [GUO94] CA3 et e-reporting (décision de Claude, option recommandée) :
  - [GUO95] Sur la CA3, la base des ventes à distance du guichet va en ligne E3, celle des services du guichet en ligne E2, les avoirs des unes et des autres en ligne F8, sans TVA (notice n° 50449#29 ; voir « Déclaration de TVA », « Lignes que PILIQI remplit »).
  - [GUO96] Les ventes du guichet entrent dans l'e-reporting des ventes aux particuliers (ancien CGI, art. 290, I, 2°, a), dans la catégorie relue dans les spécifications externes (voir « Facture électronique (SUPER PDP) »).

### Guichet unique OSS · [GUO98] Lois à relire avant le lot

- [GUO100] **S291** · Directive 2006/112/CE, art. 6 : liste des territoires exclus ; statut de l'Irlande du Nord (XI) pour les biens (protocole Irlande/Irlande du Nord) ; CIBS L. 112-4-2 pour Monaco ; un bien vendu à un particulier d'Irlande du Nord est-il une vente à distance de l'Union, au taux du Royaume-Uni, déclarée sous XI (guide de HMRC sur les mouvements de biens entre l'Irlande du Nord et l'Union, § 6.16), alors que PILIQI en ferait une exportation et que la TEDB n'a pas de taux XI ? ; services à un particulier situés dans un autre pays de l'Union (immeuble, manifestation, restauration, transport, location de courte durée) : le guichet les couvre tous et ne laisse pas en écarter (BOI-TVA-DECLA-20-20-60-10, § 10 et 110) : PILIQI les refuse-t-il ? ; régime dérogatoire d'un professionnel sans n° de TVA ; moyen de transport neuf et bien monté ou installé.
- [GUO101] **S292** · Règlement d'exécution (UE) n° 282/2011, art. 57 quinquies (date d'effet anticipée), sur EUR-Lex ; CIBS L. 232-17 et son décret : durée de l'option, sa reconduction et sa dénonciation, lues au BOFiP pour l'ancien article 259 D (BOI-TVA-CHAMP-20-50-40-20, § 250 et 260, version du 22/12/2021) ; l'inscription au guichet d'une société déjà au-dessus du seuil la lie-t-elle de même ? L'option court-elle de l'année de la demande ou de l'année de la date d'effet (§ 250 et 260 : « deux années civiles en plus de celle au cours de laquelle elle a été exercée ») ; la « durée minimale de deux ans » de BOI-TVA-CHAMP-20-20-30, § 30 ; le seuil n'est ouvert qu'à la société établie dans un seul pays de l'Union (BOI-TVA-CHAMP-20-50-40-20, § 220), ce que la case du seuil ne demande pas ; société en franchise en base qui dépasse le seuil (CIBS L. 233-14).
- [GUO102] **S293** · Règlement 282/2011, art. 57 octies et 58 (sortie et exclusion, quarantaine de deux ans), sur EUR-Lex ; corrections après la déclaration finale : note 24 du guide de l'OSS contre BOI-TVA-DECLA-20-20-60-20, § 150 (art. 61 bis) ; exclusion au jour du transfert du lieu d'établissement (guide, tableau 5) ; rappels comptés pour l'exclusion, un impayé de moins de 100 € par période n'y entrant pas (§ 80 et 90) ; avoir émis entre la date d'effet de la fin et le dépôt de la déclaration finale (art. 61, § 1, et 61 bis, § 1).
- [GUO103] **S294** · TEDB : la Commission la donne-t-elle pour source officielle des taux du guichet ? Lire sa page et le guide de l'OSS ; sinon, la source de chaque pays.
- [GUO104] **S296** · Règlement 282/2011, art. 24 ter à 24 septies : preuves du lieu de résidence d'un particulier pour un service électronique, et l'allègement sous 100 000 € par an.
- [GUO105] **S297** · CIBS L. 214-8 et règles d'exigibilité des biens (acompte) ; directive (UE) 2025/516, art. 66 et 167 bis modifiés, et leur date d'effet pour une inscription qui prend effet en 2026 ; service continu (abonnement) exigible à la fin de chaque période (directive, art. 64) ; une vente du guichet compte-t-elle dans le prorata d'une société mixte (directive, art. 169, a) ?
- [GUO106] **S299** · Portail du guichet sur impots.gouv.fr : arrondi de la TVA qu'il calcule (centime, demi-centime) ; date limite un jour non ouvré ; format d'import, s'il en a un.
- [GUO107] **S300** · Fiche focus de la déclaration au guichet (mise à jour du 06/11/2025) : attestation de dépôt, numéro de référence unique, coordonnées du virement.
- [GUO108] **S302** · Règlement 282/2011, art. 63 quater, et ann. IV au CGI, art. 41 quinquies A, ou leur article du CIBS : contenu du registre.
- [GUO109] **S303** · Plan comptable général (règlement ANC n° 2014-03) : compte de la TVA due à un autre État membre, et compte des sommes à recevoir (total négatif d'un pays, trop-payé) ; règlement d'exécution (UE) n° 282/2011, art. 61, § 1 et 2, 61 bis, 62 et 63 (version consolidée du 14/04/2025) ; guide de l'OSS révisé, partie 2, questions 11 et 13.
- [GUO110] **S307** · Notice de la CA3 de 2027 : lignes E2, E3 et F8 ; spécifications externes de l'e-reporting : catégorie d'une vente du guichet (TNT1 ?) ; ancien CGI, art. 290, et son article du CIBS ; BOI-TVA-DECLA-20-30-50-20 (ventes à distance « non situées en France ») ; un service du guichet n'entre pas dans l'e-reporting des paiements.
- [GUO111] **CIBS L. 216-30, 2°** · Son renvoi à « l'article L. 211-140 » (vente à distance de biens importés) semble viser L. 211-139 (vente à distance intra-européenne) ; à relire au Journal officiel et dans toute correction publiée.

### Lois à relire avant leur lot · [LOI136] L45 · Guichet unique OSS

- [LOI138] **S035** · CIBS, L. 232-16 (ancien CGI, art. 258 A) : seuil de 10 000 € HT des ventes à distance dans l'Union et des services électroniques, apprécié sur deux années. Règle : « Territoires et ventes hors de France », « Vente à distance dans l'Union (décision ». Les autres lois du lot sont dans « Guichet unique OSS », « Lois à relire avant le lot ».

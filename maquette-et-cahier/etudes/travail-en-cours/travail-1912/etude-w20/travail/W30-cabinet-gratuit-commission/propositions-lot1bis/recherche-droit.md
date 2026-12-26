# W30 lot 1 bis : facturer chaque mois ce que Stripe a retenu

> **Correction finale (prime sur tout ce qui suit).** La déduction du centime ne départage pas « de la même façon » les deux options : l'option de la règle (HT le plus haut, centime à la charge de l'éditeur) écrit parfois un centime de TVA au-dessus de la TVA contenue arrondie au plus près (à 8,5 %, 4,40 € : 0,35 € au lieu de 0,34 €) ; le doute sur la déduction de ce centime (Genius Holding, point 15 ; Wetherspoon, points 32, 33 et 36) pèse donc sur elle, la société ne payant jamais plus qu'avec l'autre option (4,06 € au pire). Au flux 1, les deux tables publiées cochent la règle stricte BR-CO-17 : un refus y est possible, à établir avant le code. Les phrases « pour les deux options », « de la même façon » et « ne les départage pas » qui portent sur la déduction sont à lire avec cette correction.


Recherche faite le 24/12/2026. Les montants sont en euros. Ce qui n'a pas pu être lu sur une source officielle est marqué « non vérifié ». Les fichiers lus sont dans `sources/`, les calculs dans `outils/centimes.py` puis `calculs.py` (sortie : `calculs.txt`).

**À lire d'abord.** Les sections 1 à 4 et « Références à mettre dans `lois-a-relire-suite.md` » ont été écrites quand seul le prix des départements d'outre-mer était dit TTC (0,20 € HT en métropole, 0,24 € retenus, 24,00 € pour 100 paiements). Elles restent pour leurs citations des sources, mais les compléments de la fin les remplacent partout où ils diffèrent : « Complément : 0,22 € TTC partout », « Complément du tour 2 : lignes, avoirs, BR-CO-16, § 330 et compte 4711 » « Complément du tour 3 : sens du centime, option e, BT-114 et réduction de prix » et « Complément du tour 4 : le centime à la charge de l'éditeur, la déduction et la tolérance des avoirs ». Au tour 4, les lettres a et e de QW30-6 bis sont échangées : avant lui, « option a » désigne la TVA contenue arrondie au plus près et « option e » le centime toujours à la charge de l'éditeur ; depuis, c'est l'inverse (voir le complément du tour 4). La réponse courte ci-dessous est à jour, avec les lettres nouvelles.

## Réponse courte

1. Chaque mois, pour chaque taux : TTC = le total R retenu par Stripe ; HT = le plus grand B, en centimes, tel que B + arrondi(B × taux) ≤ R, l'arrondi au centime le plus proche, un demi-centime exact au centime supérieur ; TVA = R − HT. C'est le HT exact quand il existe ; sinon la TVA est arrondi(HT × taux) + 1 centime, le centime toujours à la charge de l'éditeur (option a de QW30-6 bis, complément du tour 4 ; la TVA contenue dans R arrondie au plus près, écrite jusqu'au tour 3, devient l'option e ; la section 4 arrondissait le HT). La facture est payée, à payer 0 €, sans champ « arrondi », sans remise et sans rien à rendre.
2. Sans TVA, et à 20 % au taux d'aujourd'hui, au prix public de 0,22 € TTC, la TVA du total tombe toujours juste (voir le complément à la fin). Ce n'est vrai qu'à ce prix et à ce taux : à 21 %, 18,18 % des totaux de 0,22 € n'auraient aucun HT exact ; à 20 %, un forfait propre de 0,15 € (ou tout multiple impair de 0,03 €) laisse sans HT exact chaque total d'un nombre impair de paiements. Le montant des lignes, lui, ne tombe pas juste même à 20 % (point 7).
3. À 8,5 %, environ 8 totaux sur 100 (9, 20, 27, 38, 56 paiements…) donnent une TVA qui diffère d'un centime de « HT × 8,5 % arrondi ». Le prix convenu est TTC, et sa base est ce prix diminué de la taxe (BOI-TVA-BASE-10-20-20, § 30), sans sens d'arrondi fixé, pas plus que par le § 330 de BOI-TVA-DECLA-30-20-20-10 ; la TVA écrite reste à moins d'un centime de « HT × taux » et, mentionnée, elle est due (CGI, art. 283, 3). La règle européenne BR-CO-17 n'admet pas ce centime à la lettre. Dans le profil français EXTENDED-CTC-FR, que les plateformes agréées doivent savoir traiter, BR-CO-17 ne s'applique pas (XP Z12-012, annexe A) et la TVA de chaque taux suit une tolérance d'un centime par ligne, qui étend BR-S-9 (BR-FREXT-S-09 ; EXTCTCFR-BR-S-9 de l'annexe 7). La facture de commission s'émet donc dans ce profil, au flux 2. Ce même profil est de toute façon nécessaire quand la facture d'une société réunit des lignes avec TVA et des lignes sans TVA (Guyane, Mayotte…).
   Réserve : pour les données envoyées à l'administration (flux 1), les tables publiées se contredisent (voir 1, « Point non vérifié ») ; que le portail public accepte l'écart d'un centime n'est pas établi.
4. La piste du champ « montant de l'arrondi » (BT-114 = −0,01 €) est à écarter : en cadre « déjà payée » S2, le montant payé doit égaler le TTC (BR-FR-CO-09 de XP Z12-012, annexe A ; XP Z12-014, cas n° 2), et un TTC d'un centime au-dessus dirait payé un centime qui ne l'a pas été. En appui seulement, l'annexe A note pour BT-114, dans sa colonne CIUS, « This mechanism is not applied in France. » (complément du tour 3).
5. La société paie exactement ce que Stripe a retenu. Pour un total sans HT exact, l'option a met toujours le centime à la charge de l'éditeur : 1,98 € = 1,82 € + 0,16 € ; 4,40 € = 4,05 € + 0,35 €. La TVA contenue arrondie au plus près (option e) ferait 4,06 € + 0,34 € et laisserait le centime dans le HT de l'éditeur dans 4 147 cas sur 7 834 à 8,5 % avec 0,22 €, de 1 à 100 000 paiements. Les deux options écrivent souvent un peu plus de TVA que n'en contient le prix (à 8,5 % : a dans 53 917 totaux, d'au plus 0,54 centime ; e dans 49 770, d'au plus 0,50 centime) : la déduction de cet écart par la société (CJCE, Genius Holding, C-342/87) se vérifie avant le code pour les deux (complément du tour 4).
6. Reste à vérifier avant de coder : que SUPER PDP sait émettre ce profil, et ce qu'acceptent le portail public au flux 1, SUPER PDP et la plateforme de réception de la société (SUPER PDP ou une autre après une déconnexion), ainsi que le refus de l'acheteur (statut 210, motif CALCUL_ERR), pour trois écarts : la TVA d'un total sans HT exact, le montant d'une ligne face à quantité × prix unitaire (point 7) et la TVA d'un avoir tirée du cumul (point 8) (non vérifié). S'ils refusent, la facture suit la réponse de l'éditeur à QW30-6 bis, l'avoir celle à QW30-7 bis : l'option a y revient vers l'éditeur ; l'option b de QW30-6 bis, deux factures ces mois-là, s'écarte de « une facture par mois » (voir le complément, « Secours de deux factures ») ; l'option d, un prix unitaire égal au montant de chaque ligne, est vérifiée par le calcul.
7. Le montant de chaque ligne (BT-131), tiré du HT par cumul, s'écarte de quantité × prix unitaire (BT-129 × BT-146) d'au plus 1 + (0,5 + taux) ÷ (1 + taux) centime, moins de 1,6 centime à tout taux sous 25 % (complément du tour 4), même à 20 % : 0,19 € pour 1 × 0,183333 €. R120 de Peppol, que l'annexe A de XP Z12-012 cite dans sa seule colonne CIUS, l'admet avec 0,02 € de tolérance ; aucun schematron FNFE ne la contrôle ; l'annexe 7 donne le motif CALCUL_ERR « pour les lignes, ou arrondi non accepté ». Rien ne permet expressément cet écart (complément du tour 2).
8. Un avoir tiré du cumul rend exactement la facture, mais environ un avoir d'une commission sur trois à 20 % s'écarte d'un centime de BR-CO-17 strict (0,19 € HT + 0,03 €), toujours dans la tolérance BR-FREXT-S-09 telle que la contrôle le schematron de la FNFE (HT × taux arrondi) ; des avoirs stricts un à un rendraient plus de TVA que la facture n'en porte (complément du tour 2). Selon le texte de BR-FREXT-S-09 dans l'annexe A, sans arrondi, un avoir d'une ligne né d'un remboursement partiel peut s'écarter d'un peu plus d'un centime de son HT × taux (jusqu'à 1,07 centime à 8,5 %, environ un avoir sur 1 800 dans les essais) : W30-3 l'ajoute aux écarts à vérifier avant le code (complément du tour 4).

## 1. Facture électronique (écrit avant « 0,22 € TTC partout » : les compléments priment)

Sources :
- Spécifications externes v3.3, annexe 1 (format sémantique) et annexe 7 (règles de gestion) : https://www.impots.gouv.fr/sites/default/files/media/1_metier/2_professionnel/EV/2_gestion/290_facturation_electronique/specification_externes_b2b/specifications-externes-fe_v3.3.zip (page : https://www.impots.gouv.fr/specifications-externes-b2b).
- XP Z12-012 (annexe A, V1.4), XP Z12-014 (cas d'usage, V1.4) et schematrons V1.4.0, pris dans le dépôt de la FNFE-MPE : https://github.com/fnfempe/France_RFE (ce n'est pas un site de l'État ; le texte payant ou sur compte de l'AFNOR n'a pas été consulté).
- Schematrons européens EN 16931 : https://github.com/ConnectingEurope/eInvoicing-EN16931

### BT-114 « montant de l'arrondi »

- Présent et facultatif. XP Z12-012, annexe A : « BT-114 | 0..1 | 0..1 | 0..1 | Montant arrondi | /Invoice / /CreditNote | /cac:LegalMonetaryTotal/cbc:PayableRoundingAmount | […]/ram:RoundingAmount | MONTANT | 19.2 | Montant à ajouter au montant total de la facture pour arrondir le montant à payer. | BR-FR-DEC-01 ».
- Négatif permis : c'est un montant (BR-FR-DEC-01 et G1.14) : « ne peut comporter plus de 2 décimales. […] Le signe « - » devant le montant compte comme un caractère. »
- Le flux 1 (données envoyées à l'administration) : l'annexe 1 ne liste ni BT-113, ni BT-114, ni BT-115 ; le schéma XSD du flux 1 en UBL garde pourtant `cbc:PayableRoundingAmount` (0..1).
- Non appliqué en France, selon une note de l'annexe A V1.4 (`XP_Z12-012_Annexe_A_2026_V1.4_VF.xlsx`, archive France_RFE de la FNFE ; lu au tour 3 par `travail/tour3/colonne_bt114.py` et `travail/tour3/flux1_bt114.py`) :
  - feuille « Flux 2 UBL EXT-CTC-FR », ligne 465, et feuille « Flux 2 UBL EN16931 FR », ligne 269, colonnes AJ (facture) et CD (avoir), titrées « CIUS (CORE INVOICE USAGE SPECIFICATION) » : « This mechanism is not applied in France. » ;
  - feuilles « CII D22B & FX EXT-CTC-FR », ligne 609, et « CII D22B & FX EN16931 FR », ligne 315 : colonne AJ, « Spécification d'usage (CIUS) », « Ce mécanisme n'est pas praiqué [sic] en France. » ; colonne BT, « This case is not applied in France. » ;
  - feuille « Flux 2 UBL EXT-CTC-FR », ligne 465, colonnes « Flux 1 DEMARRAGE » et « FLUX 1 CIBLE » : « - ».

  Aucune source lue ne dit quelle force a la colonne CIUS : c'est aussi celle où l'annexe cite R120 de Peppol (voir le complément du tour 2), hors de ses colonnes de règles. BT-114 reste listé 0..1, et sa règle de format BR-FR-DEC-01 admet le signe « − ». Cette note appuie donc le rejet de la piste −0,01 €, sans le fonder : BR-FR-CO-09 le fonde (voir « La piste… » plus bas).

### BR-CO-15, BR-CO-16, BR-CO-17 (annexe 7)

- BR-CO-15 : « Montant total de la facture TVA comprise (BT-112) = Montant total de la facture hors TVA (BT-109) + Montant total de TVA de la facture (BT-110). »
- BR-CO-16 : « Montant à payer (BT-115) = Montant total de la facture TVA comprise (BT-112) - Montant payé (BT-113) + Montant arrondi (BT-114). »
- BR-CO-17 : « Montant de la TVA pour chaque type de TVA (BT-117) = Base d'imposition du type de TVA (BT-116) x (Taux de type de TVA (BT-119) / 100), arrondi à deux décimales. »
- BR-CO-10 : « Somme des montants nets des lignes de facture (BT-106) = ∑ des Montants nets de lignes de facture (BT-131). » (sans tolérance dans le profil EN 16931).

Extension française (annexe 7, EXTCTCFR-BR-S-9, flux 1 coché) : « Valeur absolue (Montant de la TVA pour chaque type de TVA (BT-117) - Base d'imposition du type de TVA (BT-116) x (Taux de type de TVA (BT-119) / 100)) ≤ 0,01 x (Nombre de Prix net de l'article de ligne de facture (BT-146) + Nombre de Montants de remise au niveau du document (BT-92) […] + Nombre de Montants des charges et frais au niveau du document (BT-99) […] ) ».

Schematrons de la FNFE, profil EXTENDED-CTC-FR (CII et UBL) : BR-CO-17 et BR-S-09 y sont mis en commentaire (« Rule disabled in EXTENDED-CTC-FR / Règle désactivée dans l'EXTENDED-CTC-FR ») ; BR-CO-17 n'y a pas de remplaçant, et BR-S-09 y cède la place à sa version tolérante (BR-FXEXT-S-09 en CII : « Absolute Value of (VAT category tax amount (BT-117) - VAT category taxable amount (BT-116) multiplied by the VAT category rate (BT-119)/100) <= 0,01 * ((Number of line net amounts (BT-131) + […] »).

L'annexe A de XP Z12-012 (feuille « BR EN16931 + EXT FR et FX ») donne les règles de chaque profil, colonnes « MINIMUM, BASIC WL, BASIC, EN 16931, EXTENDED-CTC-FR, EXTENDED (Factur-X), Flux 1 / base, Flux 1 / full » :

| Règle | EN 16931 | EXTENDED-CTC-FR | Flux 1 base | Flux 1 full |
|---|---|---|---|---|
| BR-CO-16 (montant à payer) | X | - | - | - |
| BR-CO-17 | X | - | X | X |
| BR-S-9 | X | - | - | - |
| BR-FREXT-S-09 (tolérance) | - | X | - | X |
| BR-O-2 et BR-O-11 | X | - | - | - |

BR-CO-16 n'est donc qu'une règle du profil EN 16931 : l'annexe A ne l'applique ni au profil EXTENDED-CTC-FR ni au flux 1 (sa note : « Replaced by BR-FXEXT-CO-16 », règle du seul Factur-X EXTENDED). L'annexe 7 V2.0 dit de même : « En profil extended, la règle BR-CO-16 ne s'applique pas », colonne F1 vide. Les schematrons de la FNFE du profil EXTENDED-CTC-FR la gardent pourtant, bloquante (`EXTENDED-CTC-FR-UBL.sch` l. 124, `EXTENDED-CTC-FR-CII.sch` l. 94) ; la méthode la tient de toute façon : BT-115 = BT-112 − BT-113 = 0, sans BT-114 (complément du tour 2).

**Point non vérifié, à lever avant de coder.** Pour le flux 1 (l'extrait envoyé à l'administration), les tables publiées se contredisent :
- annexe 7 V2.0, feuille « RG Norme EN16931 + EXTCTCFR » : BR-CO-17 cochée « Flux applicable au F1 » (extension : sans objet) ; BR-S-9 non cochée au F1, mais son extension EXTCTCFR-BR-S-9, la tolérance, cochée au F1 ; les deux règles, stricte et tolérante, y sont donc cochées ensemble ;
- XP Z12-012, annexe A, feuille « BR EN16931 + EXT FR et FX » : BR-CO-17 cochée au flux 1 base et au flux 1 full ; BR-FREXT-S-09 cochée au flux 1 full seulement.
Au démarrage, l'annexe 7 parle d'une « trajectoire de démarrage (profil BASE) » (G1.31) : selon l'annexe A, seule la règle stricte s'y appliquerait. Le dossier général dit que le portail public fait des « Contrôles des règles de gestion de la norme européenne (EN16931) et celles spécifiques à la réforme française ». Aucun texte lu ne dit laquelle des deux règles il applique à une facture du profil étendu dont la TVA s'écarte d'un centime : le portail public peut la refuser.

Ce profil fait partie du socle. XP Z12-014 : « le profil EXTENDED-CTC-FR faisant partie du Socle Minimal que les assujettis et les Plateformes Agréées DOIVENT être en capacité de traiter ». Son identifiant (BT-24) : `urn:cen.eu:en16931:2017#conformant#urn.cpro.gouv.fr:1p0:extended-ctc-fr` ; celui de Factur-X EXTENDED : `urn:cen.eu:en16931:2017#conformant#urn:factur-x.eu:1p0:extended`.

À savoir : les schematrons européens, et ceux de la FNFE en profil EN16931, contrôlent BR-CO-17 et BR-S-09 avec une marge d'une unité de la devise (`abs(TVA) - 1 < …` et `abs(TVA) + 1 > …`). Un écart d'un centime passerait donc ces contrôles, mais le texte de la règle ne le permet pas : ne pas s'appuyer là-dessus. Le lot 1 (questions-lot1.md) disait qu'une TVA calculée ligne par ligne « donnerait une facture refusée » : la règle l'interdit, mais ces schematrons-là ne la refuseraient pas.

### BT-131 = BT-129 × BT-146 ?

Remplacé par le complément du tour 2, « Lignes : montant et prix unitaire ». Aucun schematron EXTENDED-CTC-FR de la FNFE ne lie le montant de la ligne au prix ; mais l'annexe A de XP Z12-012 cite, pour BT-131, la règle PEPPOL-EN16931-R120 dans sa colonne CIUS, et l'annexe 7 donne le motif de rejet ou de refus CALCUL_ERR « pour les lignes, ou arrondi non accepté ». La plateforme peut avoir ses propres contrôles (non vérifié).

### Décimales

- BT-146 (prix unitaire) : 6 au plus. G1.16 : « ne peut comporter plus de 6 décimales. […] Aucun signe négatif devant le montant (« - ») n'est autorisé. » (BR-27 : le prix net n'est pas négatif.)
- BT-129 (quantité) : 4 au plus (G1.15).
- BT-131 (montant de ligne) : 2 (BR-DEC-23 : « Le nombre maximal de décimales autorisé pour le montant net de ligne de facture (BT-131) est de 2. »).
- BT-114 : 2 (BR-DEC-17).

### Remise au niveau de la facture (BG-20)

Oui, elle porte un code de TVA, et un taux quand ce code est « Taux normal ». BR-32 : « Chaque Remise au niveau du document (BG-20) doit être associée à un Code de type de TVA de la remise au niveau du document (BT-95). » BR-S-6 : « […] le Taux de TVA de la remise au niveau du document (BT-96) doit être supérieur à zéro. » La nouvelle méthode n'a plus besoin de remise.

### Lignes avec TVA et lignes sans TVA sur la même facture

Une société peut avoir des établissements à 20 %, à 8,5 % et sans TVA, et elle reçoit une seule facture. Les lignes sans TVA d'une prestation à un professionnel d'un territoire tiers prennent le code O (« Non soumis à la TVA »), motif VATEX-EU-O, comme `facture-electronique.md` le prévoit pour les ventes (que le même code vaille pour la Guyane et Mayotte se lit dans la mention commune de `commission-paiement-en-ligne.md` ; à écrire en toutes lettres dans la règle).

- En profil EN 16931, le mélange est **interdit**. BR-O-11 : « Une Facture comportant un groupe de ventilation de la TVA (BG-23) avec un Code de type de TVA (BT-118) « Non soumis à la TVA », ne doit pas contenir d'autres groupes de Ventilation de la TVA (BG-23). » BR-O-2 interdit en outre le numéro de TVA du vendeur sur une facture qui a une ligne O, alors que les lignes taxées l'exigent.
- En profil étendu, il est **permis**. Annexe 7, EXTCTCFR-BR-O-11 (et de même O-12, O-13, O-14) : « Dans le cas de l'utilisation d'un profil EXTENDED, la règle de la norme EN16931 BR-O-11 n'est pas appliquée ». Les schematrons EXTENDED-CTC-FR (UBL et CII), commentaires retirés, n'ont ni BR-O-2 ni BR-O-11 à BR-O-14.
- La règle du lot 1 (une seule facture réunissant tous les territoires) demandait donc déjà le profil étendu, ce qui n'y est pas dit.

### Cadre « déjà payée » (S2)

- G1.02 : « S2 : Dépôt d'une facture de prestation de service déjà payée ».
- BR-FR-CO-09 (XP Z12-012, annexe A, feuille « BR-France CTC », ligne 47 ; cette feuille lui donne pour équivalent « G1.33 », règle que l'annexe 7 V2.0 n'a plus : sa feuille « Règles de gestion » passe de G1.32 à G1.36, et G1.33 n'y paraît que dans l'historique des versions ; hors cet historique, « S2 » n'y figure que dans G1.02, la liste des cadres, et BT-113 avec BT-112 que dans BR-CO-16 : aucune règle de l'annexe 7 V2.0 ne reprend cette égalité) : « Si le cadre de facturation (BT-23) est : - B2 […] - S2 […] - M2 […] ALORS - Le montant déjà payé (BT-113) est égal Montant total de la Facture avec la TVA (BT-112) - le Net à payer (BT-115) est égal à 0 - la Date d'échéance (BT-9) DOIT indiquer la date à laquelle la facture a été payée ».
- XP Z12-014 admet aussi le cadre S1 pour une facture déjà payée, avec les mêmes montants : « Cadre de facturation « Dépôt d'une facture déjà payée » (B2/S2/M2) ou cadre de facturation B1/S1/M1 […] Montant payé (BT-113) égal au montant total TTC de la facture (BT-112) ; Montant à payer (BT-115) égal à 0 ».
- Récapitulative : la date de chaque opération peut se donner par une période (BG-26) à la ligne (G1.39, BR-FR-CO-17).

## 2. Mentions obligatoires et prix TTC (écrit avant « 0,22 € TTC partout » : les compléments priment)

### Prix unitaire HT, total HT et TVA par taux

- BOI-TVA-DECLA-30-20-20-10, § 210 : « L'obligation de mentionner le prix unitaire hors taxe pour chaque bien livré ou service rendu est expressément prévue au 8° du I de l'article 242 nonies A de l'annexe II au CGI. » § 220 : « Le prix hors taxe des biens livrés ou services rendus à mentionner sur les factures est celui qui est retenu pour déterminer la base d'imposition à la TVA (BOI-TVA-BASE-10-10). » et « Le prix unitaire hors taxe des biens livrés ou des services rendus doit être déterminé hors rabais, remises ou ristournes consentis, lesquels doivent faire l'objet d'une mention particulière. » https://bofip.impots.gouv.fr/bofip/140-PGP.html/identifiant=BOI-TVA-DECLA-30-20-20-10-20131018
- Même texte, § 300 : « le montant de la taxe à payer, et, par taux d'imposition, le total hors taxe, ainsi que la taxe correspondante, mentionnés distinctement. » § 330 : « il convient d'appliquer les taux légaux de la taxe au prix « hors taxe » des biens livrés ou services rendus. »
- Directive 2006/112/CE, art. 226 : « 8) la base d'imposition pour chaque taux ou exonération, le prix unitaire hors TVA, ainsi que les escomptes, rabais ou ristournes éventuels s'ils ne sont pas compris dans le prix unitaire ; » http://publications.europa.eu/resource/celex/02006L0112-20250101
- Entre professionnels (C. com., art. L. 441-9), Entreprendre Service Public (vérifié le 11/08/2026) cite : « Quantité, dénomination précise, prix unitaire HT, taux de TVA applicable […] » https://entreprendre.service-public.gouv.fr/vosdroits/F31808 . Texte de l'article non lu (Légifrance refuse l'accès) : non vérifié.
- Plusieurs décimales au prix unitaire : aucune limite trouvée dans le BOFiP ; la facture électronique en permet 6. Qu'aucun autre texte ne l'interdise : non vérifié.
- Date de chaque opération sur chaque ligne (facture récapitulative). BOI-TVA-DECLA-30-20-10-40, § 110 : « Les opérations mentionnées sur la facture doivent, y compris lorsqu'elles sont identiques, être reprises ligne par ligne en mentionnant la date de leur réalisation. » § 100 : émise « au plus tard, à la fin du mois civil au cours duquel l'exigibilité […] est intervenue », l'établissement matériel quelques jours après étant admis. https://bofip.impots.gouv.fr/bofip/13245-PGP.html/identifiant=BOI-TVA-DECLA-30-20-10-40-20210813

### Un prix convenu TTC entre professionnels

Il est permis (aucun texte lu ne l'interdit) : la base est alors le prix diminué de la TVA qu'il contient, et la facture mentionne toujours un prix unitaire HT, tiré du prix TTC.

- BOI-TVA-BASE-10-20-20, § 30 (Conseil d'État, 14 décembre 1979) : « l'assiette de la TVA est égale au prix convenu entre les parties diminué notamment de la taxe exigible sur cette opération » ; « le prix convenu au titre d'une opération est présumé toutes taxes comprises dès lors qu'aucune considération de fait ou de droit ne permet d'établir que les parties ont entendu traiter sur la base d'un prix hors taxe. » « il y a donc lieu, en pratique, de rétablir le prix hors taxe ». https://bofip.impots.gouv.fr/bofip/704-PGP.html/identifiant=BOI-TVA-BASE-10-20-20-20120912
- BOI-TVA-BASE-10-10-10, § 10 : « tous frais et taxes compris à l'exclusion de la TVA elle-même. » https://bofip.impots.gouv.fr/bofip/375-PGP.html/identifiant=BOI-TVA-BASE-10-10-10-20121115

Conséquence : le contrat et les écrans disent « 0,22 € TTC » en Guadeloupe, en Martinique et à La Réunion, pour qu'aucune lecture « HT » ne soit possible. La facture porte le prix unitaire HT 0,202765 € et dit, en note, « Prix convenu : 0,22 € TTC par paiement ».

## 3. Un centime que le vendeur ne reçoit pas (écrit avant « 0,22 € TTC partout » : les compléments priment)

(Cas de la piste BT-114 : facture de 1,99 € TTC, 1,98 € encaissés.)

- TVA mentionnée, TVA due. Directive, art. 203 : « La TVA est due par toute personne qui mentionne cette taxe sur une facture. » BOI-TVA-DECLA-30-20-20-10, § 310 : « le 3 de l'article 283 du CGI précise que toute personne qui mentionne la TVA sur une facture est redevable de la taxe du seul fait de sa facturation. » La TVA écrite reste donc due en entier tant que la facture n'est pas rectifiée.
- Le centime abandonné est une réduction de prix. BOI-ANNX-000514 (glossaire du CIBS) : « La réduction de prix s'entend de toute forme de minoration des contreparties obtenues ou à obtenir […], y compris lorsqu'elle est mise en œuvre par une restitution totale ou partielle de contreparties déjà perçues. Toute fraction des contreparties à obtenir devenue définitivement irrécouvrable pour le fournisseur est assimilée à une réduction de prix. » (CIBS, art. L. 213-70). https://bofip.impots.gouv.fr/bofip/15203-PGP.html/identifiant=BOI-ANNX-000514-20261007
- Directive, art. 90, 1 : en cas de « réduction de prix après le moment où s'effectue l'opération, la base d'imposition est réduite à due concurrence dans les conditions déterminées par les États membres. » Art. 79, b : les rabais acquis au moment de l'opération ne sont pas dans la base. CGI, art. 267, II, 1° (BOI-TVA-BASE-10-10-30) : les « remises, rabais, ristournes » consentis directement au client « peuvent être déduites de la base imposable ». https://bofip.impots.gouv.fr/bofip/488-PGP.html/identifiant=BOI-TVA-BASE-10-10-30-20220511
- Déduction par l'acheteur : il lui faut la facture (directive, art. 178, a) et il ne déduit que la taxe réellement due : CJCE, 13 décembre 1989, C-342/87, Genius Holding : le droit à déduction « ne s'étend pas à la taxe qui est due exclusivement parce qu'elle est mentionnée sur la facture ». http://publications.europa.eu/resource/celex/61987CJ0342 . Dans l'exemple (1,99 € facturés, 1,98 € encaissés, 0,16 € de TVA), la TVA contenue dans 1,98 € s'arrondit aussi à 0,16 € : l'effet est nul dans ce cas.
- Texte des articles 266, 267, 271 et 283, 3 du CGI lui-même : non lu (Légifrance refuse l'accès). Leur partie législative passe dans le CIBS au 1er janvier 2027 (ordonnance n° 2025-1247 du 17 décembre 2025, modifiée par l'ordonnance n° 2026-671 du 27 juillet 2026, selon un rescrit du BOFiP gardé dans le dossier du lot 1).

### Arrondi de la TVA : aucune méthode imposée par l'Union

CJUE, C-302/07, Wetherspoon : « le droit communautaire, dans son état actuel, ne comporte pas de prescription spécifique concernant la méthode d'arrondissement des montants de la TVA. En l'absence d'une réglementation communautaire spécifique, il appartient aux États membres de déterminer les règles et les méthodes d'arrondissement », dans le respect de la neutralité fiscale et de la proportionnalité (dans le même sens C-484/06, Ahold). http://publications.europa.eu/resource/celex/62007CJ0302 et http://publications.europa.eu/resource/celex/62006CJ0484 . Aucune règle française d'arrondi propre aux factures n'a été trouvée (non vérifié) ; la contrainte vient du format de la facture électronique.

## 4. Conclusion : la manière permise, simple et juste (écrit avant « 0,22 € TTC partout » : les compléments priment)

Les montants de cette section sont ceux de l'ancien prix (0,20 € HT en métropole, 0,24 € retenus, prix unitaire 0,200000 €). Ceux du prix de 0,22 € TTC partout (22,00 € = 18,33 € HT + 3,67 € pour 100 paiements à 20 %, prix unitaire 0,183333 €) sont dans les compléments.

### Le calcul (chaque mois, par taux)

1. R = somme des sommes retenues par Stripe sur les paiements de ce taux (le taux du jour du paiement).
2. HT = R × 100 / (100 + taux), arrondi au centime le plus proche (demi au-dessus).
3. TVA = R − HT. C'est aussi la TVA contenue dans R, correctement arrondie ; elle est à 0,0054 € au plus de HT × 8,5 % et égale à HT × 20 % au prix normal. Avec un forfait propre, l'écart reste d'au plus 0,006 €, sous la tolérance d'un centime même avec une seule ligne.
4. TTC = R. BT-113 = BT-112, BT-115 = 0, cadre S2, BT-9 = date de la dernière retenue (choix proposé quand il y en a plusieurs). Pas de BT-114, pas de BG-20.

| Cas | Retenu (R) | HT | TVA | HT × taux arrondi |
|---|---|---|---|---|
| 100 paiements à 20 % (ancien prix ; à 0,22 € : 22,00 = 18,33 + 3,67) | 24,00 | 20,00 | 4,00 | 4,00 |
| 100 paiements à 8,5 % | 22,00 | 20,28 | 1,72 | 1,72 |
| 9 paiements à 8,5 % | 1,98 | 1,82 | 0,16 | 0,15 (écart 1 centime) |
| 100 paiements sans TVA (ancien prix ; à 0,22 € : 22,00) | 20,00 | 20,00 | 0,00 | 0,00 |

Vérifié par `outils/centimes.py` : au prix normal, sur 1 à 100 000 paiements, aucun écart à 20 % ni à 0 % ; à 8,5 %, 7 834 totaux sur 100 000 n'ont aucun HT en centimes exact, et l'écart ne dépasse jamais 1 centime.

### La forme des lignes

Une ligne par paiement (décision de l'éditeur du lot 1, et § 110 ci-dessus) :
- date du paiement, désignation, établissement, quantité 1, taux ;
- BT-146 = somme retenue × 100 / (100 + taux), à 6 décimales : 0,200000 à 20 % et sans TVA ; 0,202765 à 8,5 % ;
- BT-131 à 2 décimales, réparti par cumul pour que la somme des lignes soit exactement le HT du taux (BR-CO-10) : à 8,5 %, des lignes à 0,20 et à 0,21 ; chacune à moins d'un centime de son prix unitaire.

Une ligne unique « quantité N » par taux serait plus courte mais retirerait la date de chaque opération et la décision « une ligne par paiement » ; de plus, à 8,5 %, N × 0,202765 ne redonne le HT que jusqu'à 999. Écartée.

### Profil

Toutes les factures de commission (et leurs avoirs) s'émettent en EXTENDED-CTC-FR (ou Factur-X EXTENDED), un seul chemin pour tous les taux et pour les lignes sans TVA. Le statut « Encaissée » porte, pour chaque jour et chaque taux, la somme réellement retenue ce jour-là : le prorata des HT du lot 1 n'est plus utile.

### Solution de secours si SUPER PDP ne sait pas émettre ce profil, ou si le flux 1 refuse l'écart

(Option b de QW30-6 bis, qui s'écarte de « une facture par mois », décision de l'éditeur ; ses limites pour un forfait propre : complément, « Secours de deux factures ».) Faire deux factures ce mois-là pour le taux concerné, chacune avec un total qui a un HT exact : exemple, 9 paiements = 4 paiements (0,88 = 0,81 + 0,07) et 5 paiements (1,10 = 1,01 + 0,09). Vérifié par `outils/centimes.py` pour les retenues de 0,16, 0,21 et 0,22 € à 8,5 % et de 0,17 € à 20 %, de 1 à 20 000 paiements : un partage en deux existe toujours pour ces quatre cas, pas pour tout prix (0,21 € à 20 %, par exemple, n'en a aucun pour un nombre impair de paiements). Aucun centime perdu, rien à rendre, règles EN 16931 à la lettre ; mais deux factures au lieu d'une dans le mois, ce que l'éditeur devrait accepter. Dans ce cas de secours, les lignes sans TVA vont aussi sur leur propre facture (BR-O-11).

### Écartées

- **BT-114 = −0,01 € avec un TTC un centime au-dessus** (piste de la tâche). Le champ existe et admet un montant négatif, mais : en S2, BR-FR-CO-09 (XP Z12-012, annexe A) impose BT-113 = BT-112 et BT-115 = 0, de sorte que BT-113 dirait payé un centime qui ne l'a pas été, ou ne serait plus égal à BT-112 ; en S1, XP Z12-014, cas n° 2, demande quand même BT-113 = BT-112 pour une facture payée ; la facture afficherait un TTC et une TVA calculés sur un centime jamais encaissé, et le statut « Encaissée » ne couvrirait pas le TTC.
- **Remise au niveau de la facture** (lot 1) : elle déplace le HT sans combler les totaux qui n'ont pas de HT exact.
- **Total un centime en dessous** : il faudrait rendre un centime ; l'éditeur a décidé qu'il n'y a rien à rendre.
- **Deux ventilations au même taux** : BR-S-08 veut que la base de chaque taux soit la somme de toutes les lignes de ce taux.
- **Laisser passer l'écart en profil EN16931** grâce à la marge des schematrons : contraire au texte de BR-CO-17.

### Hausse ou baisse légale du taux entre l'ouverture de la page et le paiement

- Hausse : même calcul ; le HT, tiré de la somme retenue au taux du jour du paiement, est un peu inférieur au prix annoncé. PILIQI garde la charge de la différence. Rien à rendre.
- Baisse (métropole et Corse, où le prix est dit HT) : le même calcul donnerait un HT un peu supérieur à 0,20 €. En Guadeloupe, en Martinique et à La Réunion, le prix est déjà dit TTC. Ce point touche à la décision « 0,20 € HT » : question à l'éditeur, « Si le taux de TVA baisse juste entre l'ouverture de la page et le paiement, la somme déjà retenue reste-t-elle le prix de ce paiement ? » (recommandé : oui, et les conditions générales le disent).

### Deux autres points que la recherche fait apparaître

1. **Forfait propre.** Si l'éditeur fixe un prix HT (par exemple 0,14 € à 20 %), Stripe retient 0,17 € (arrondi au centime supérieur) et la facture dirait 0,141667 € HT, plus que le prix convenu. Il faut que le forfait propre soit dit et accepté comme la somme TTC retenue (« 0,17 € TTC »). Question simple à l'éditeur : « Pour un prix particulier, le donnez-vous TTC, c'est-à-dire la somme que Stripe retient ? » (recommandé : oui).
2. **Remboursement de commission fait à la main chez Stripe.** C'est une réduction de prix (L. 213-70, ci-dessus) : la TVA mentionnée reste due tant que PILIQI n'a pas émis d'avoir (directive, art. 203 et 90). Option recommandée : PILIQI émet un avoir du montant remboursé, TVA comprise dans ce montant, calculé comme au 1. à 3. Question simple : « Si vous remboursez une commission à la main chez Stripe, voulez-vous que PILIQI fasse tout seul l'avoir ? »

## Références à mettre dans `lois-a-relire-suite.md` (lot L83) (remplacées par celles des compléments)

À relire avant de coder ; W30-3 perd la « remise au niveau de la facture », W30-4 reste.

- CGI, annexe II, art. 242 nonies A, I, 8°, 10° et 11° ; BOI-TVA-DECLA-30-20-20-10, § 160 à 170, 210 à 220 et 300 à 330.
- BOI-TVA-DECLA-30-20-10-40, § 80 à 110 (facture récapitulative).
- C. com., art. L. 441-9 (non lu sur Légifrance).
- CGI, art. 266, 267 et 283, 3, et leurs articles du CIBS au 1er janvier 2027 (L. 213-70 pour la réduction de prix ; les autres numéros non vérifiés).
- BOI-TVA-BASE-10-20-20, § 30 (prix convenu présumé TTC) ; BOI-ANNX-000514 (glossaire du CIBS, réduction de prix).
- Directive 2006/112/CE, art. 79, 90, 203 et 226 ; CJCE, C-342/87 ; CJUE, C-302/07.
- Spécifications externes de la facturation électronique, dernière version (v3.3), annexe 7 : BR-CO-10, BR-CO-15 à BR-CO-17, BR-DEC-23, BR-O-2, BR-O-11, G1.02, G1.14 à G1.16, G1.39, EXTCTCFR-BR-S-8, S-9 et O-11 à O-14 ; règles appliquées au flux 1 par le portail public (BR-CO-17 ou tolérance).
- XP Z12-012 (BR-FR-CO-09, BR-FR-CO-17, profil EXTENDED-CTC-FR) et XP Z12-014, cas n° 2 (facture déjà payée) ; schematrons de la FNFE, dernière version.
- Contrat et documentation de SUPER PDP : émission du profil EXTENDED-CTC-FR (ou Factur-X EXTENDED) depuis `en_invoice`, valeur de BT-24, contrôles propres à la plateforme (non vérifié).

## Complément : 0,22 € TTC partout

Calcul et lettres d'avant le tour 4 : ici, le HT est R ÷ (1 + taux) arrondi au plus près et la TVA celle que contient R, une manière qui est aujourd'hui l'option e de QW30-6 bis, et « option a » la désigne. La règle applique depuis le tour 4 l'option a, le centime toujours à la charge de l'éditeur, pour la facture et pour la TVA des avoirs tirée du cumul ; la borne des lignes y passe de 1,5 à 1,6 centime, et la déduction se vérifie pour les deux options (complément du tour 4, qui prime).

L'éditeur a décidé que la commission vaut 0,22 € TTC par paiement réussi dans tous les territoires (métropole, Corse, Guadeloupe, Martinique, La Réunion, Guyane, Mayotte), cabinet compris, TVA comprise, sans jamais rien rendre. Cette décision prime sur ce qui précède, écrit quand seul le prix des départements d'outre-mer à 8,5 % était dit TTC. Les chiffres ci-dessous viennent de `calculs.py`, dont la sortie est dans `calculs.txt` : calcul en centimes entiers, de 1 à 100 000 paiements par prix et par taux, 0 erreur.

### Ce qui change

- **Le prix est une somme TTC partout**, et c'est la somme que Stripe retient. Plus de prix HT, plus de taux figé au passage, plus d'arrondi au centime supérieur. Le passage ne garde que cette somme.
- **Le calcul de la facture du mois reste celui du § 4**, appliqué à chaque taux :
  - R est ce que Stripe a retenu sur les lignes de ce taux ;
  - TVA = arrondi(R × taux ÷ (1 + taux)), un demi-centime exact allant au centime supérieur ;
  - HT = R − TVA, et TTC = R.
- **La TVA du total tombe toujours juste en métropole et en Corse (20 %)** à 0,22 €, au taux d'aujourd'hui (le montant des lignes, non : complément du tour 2). À 20 %, B + arrondi(B × 20 %) prend toutes les valeurs entières sauf celles qui valent 3 modulo 6. Or 22 × n ne vaut jamais 3 modulo 6. Résultat : 0 total sans HT exact sur 100 000. Une hausse du taux changerait cela : à 21 %, 18 182 totaux sur 100 000 (18,18 %) n'auraient aucun HT exact (`calculs.txt`). Exemples :
  - 1 paiement : 0,22 € = 0,18 € HT + 0,04 €, prix unitaire HT 0,183333 € ;
  - 100 paiements : 22,00 € = 18,33 € HT + 3,67 €, et 18,33 × 20 % = 3,666, arrondi à 3,67.
- **La Guyane et Mayotte tombent toujours juste** : HT = TTC = R, prix unitaire 0,220000 €.
- **À 8,5 %, 7 834 totaux sur 100 000 (7,83 %) n'ont pas de HT exact.** Les premiers sont à 9, 20, 27, 38, 56, 67, 85 et 103 paiements. Exemple :
  - 9 paiements, 1,98 € ; la facture porte 1,82 € HT + 0,16 € ;
  - BR-CO-17 strict donnerait 0,15 € ; l'écart le plus grand est de 0,54 centime ;
  - la tolérance du profil EXTENDED-CTC-FR (BR-FREXT-S-09 ; EXTCTCFR-BR-S-9 de l'annexe 7) est tenue dans tous les cas.

  Quand un HT exact existe, le calcul le trouve toujours.
- **Cette TVA tient par le prix convenu TTC.** BOI-TVA-BASE-10-20-20, § 30 : le prix convenu est présumé TTC et la base est ce prix moins la taxe qu'il contient ; la TVA retenue est celle que contient R. BOI-TVA-DECLA-30-20-20-10, § 330 : « il convient d'appliquer les taux légaux de la taxe au prix « hors taxe » des biens livrés ou services rendus. » Ce paragraphe ne dit rien de l'arrondi ; y lire le prix hors taxe R ÷ (1 + taux) avant son arrondi au centime est une lecture de Claude, que la proposition ne donne plus pour le texte (complément du tour 2) : 1,98 € ÷ 1,085 = 1,824885 €, × 8,5 % = 0,155115 €, arrondi à 0,16 €. Elle diffère de « HT arrondi × taux » de moins d'un centime : au plus un demi-centime × (1 + taux), soit au plus 0,54 centime à 8,5 % et 0,60 centime à 20 % dans les essais de `calculs.txt`. Mentionnée sur la facture, elle est due (CGI, art. 283, 3).
- **Les deux questions « forfait propre TTC » et « baisse du taux » de la fin du § 4 disparaissent.** L'éditeur a décidé que rien n'est jamais rendu. Claude en tire, en option recommandée, que le forfait propre est lui aussi une somme TTC retenue, 0 € compris, et qu'une hausse comme une baisse du taux se calcule de même, sans rien rendre ni réclamer.
- **La question du remboursement fait à la main chez Stripe reste** : QW30-7 bis. L'option a retenue n'est plus l'avoir automatique, mais l'avoir de PILIQI fait par deux opérateurs, geste qui existe déjà (`abonnements.md`, « Gestes de l'éditeur » ; `administration-de-l-editeur.md`, gestes à deux). L'avoir est déjà remboursé et ne laisse aucun crédit. L'avoir automatique devient l'option b.
- **L'avoir se calcule sur le cumul.** Stripe rend chaque commission à part : un `fr_` par commission, au plus sa somme retenue. Tirer la TVA de chaque `fr_` seul rendrait trop de TVA. Exemple, 100 commissions à 20 % remboursées en entier : 100 × 0,04 € = 4,00 €, alors que la facture porte 3,67 €. À 8,5 %, ce serait 2,00 € contre 1,72 €.
  - Un avoir porte donc un ou plusieurs `fr_` d'une même facture.
  - Sa TVA, par taux, est la TVA contenue dans tout ce qui a été remboursé sur cette facture, cet avoir compris, moins la TVA déjà portée par les avoirs précédents ; son HT est le montant moins cette TVA.
  - Une facture remboursée en entier, en un ou plusieurs avoirs, est rendue exactement. Essai : 65 089 avoirs, 0 erreur (`calculs.txt`).

### La piste « un centime de plus et montant de l'arrondi de −0,01 € » (BT-114)

Elle est écartée.

1. **Le cadre S2 l'exclut.** Une facture déjà payée suit BR-FR-CO-09 (XP Z12-012, annexe A) et le cas n° 2 de XP Z12-014 : montant payé (BT-113) égal au TTC (BT-112), net à payer (BT-115) égal à 0, date d'échéance (BT-9) égale à la date du paiement. Exemple, 1,98 € retenus :
   - avec BT-112 = 1,99 € et BT-113 = 1,99 €, la facture dit payé un centime que la société n'a jamais payé ;
   - avec BT-113 = 1,98 €, ce qui est payé, BT-113 n'est plus égal à BT-112, ce que le cadre S2 refuse.

   BR-CO-16 (BT-115 = BT-112 − BT-113 + BT-114) : l'annexe A et l'annexe 7 ne la cochent ni pour le profil EXTENDED-CTC-FR ni pour le flux 1, mais les schematrons de la FNFE de ce profil la gardent, bloquante (UBL l. 124, CII l. 94). Elle ne départage pas : la méthode retenue la tient (BT-115 = 1,98 − 1,98 = 0) ; la piste du montant de l'arrondi peut la tenir aussi (1,99 − 1,98 − 0,01 = 0), mais alors le montant payé (1,98 €) n'égale plus le TTC (1,99 €), contre BR-FR-CO-09.

   En cadre S1, le cas n° 2 de la norme XP Z12-014 demande lui aussi BT-113 = BT-112 et BT-115 = 0.
2. **Un centime resterait dans les comptes de la société.** Elle a 1,98 € retenus, en `4711`, contre une facture de 1,99 €.
3. **Le statut « Encaissée » ne tomberait pas juste.** La somme des retenues du mois ne serait plus le TTC.
4. **Sa TVA, conséquence et non raison de l'écarter.** La TVA écrite serait celle du total un centime au-dessus, au-dessus de la TVA contenue dans le prix dans 4 147 cas sur 7 834 à 8,5 % (20 paiements, 4,40 € : TVA contenue 0,3447 €, TVA écrite 0,35 €). C'est exactement la TVA de l'option a de QW30-6 bis (« option e » avant le tour 4), qui met ce centime à la charge de l'éditeur en le prenant sur le HT (4,05 € + 0,35 €), sans montant de l'arrondi : mettre ce centime à la charge de l'éditeur reste possible sans cette piste (complément du tour 3). La TVA mentionnée sur une facture est due (CGI, art. 283, 3 ; directive 2006/112/CE, art. 203) ; la société n'en déduit que la taxe due sur l'opération (CJCE, Genius Holding, C-342/87), point à vérifier avant le code pour l'une et l'autre option de QW30-6 bis (complément du tour 4).
5. **En appui** : l'annexe A note, dans sa colonne CIUS, pour BT-114, « This mechanism is not applied in France. » (section « BT-114 » plus haut).

### Secours de deux factures dans le mois, si le flux 1 refuse l'écart d'un centime

- À 0,22 € et à 8,5 %, un partage en deux factures qui tombent juste existe toujours, jusqu'à 3 000 paiements : 235 mois sans HT exact, 0 sans partage possible. Exemple pour 9 paiements :
  - 4 paiements, 0,88 € = 0,81 € HT + 0,07 € ;
  - 5 paiements, 1,10 € = 1,01 € HT + 0,09 €.
- Ce secours est l'option b de QW30-6 bis : il s'écarte de « une facture par mois », décision de l'éditeur, et ne s'applique qu'avec son accord.
- La limite est un forfait propre dont un total n'a ni HT exact ni partage. Calcul de `calculs.py` pour chaque prix de 0,01 € à 0,60 €, de 1 à 3 000 paiements ; l'existence d'un HT exact ne dépend que du total modulo une période (6 centimes à 20 %, 217 à 8,5 %, 121 à 21 %, 109 à 9 %), de sorte que ce calcul vaut pour tout nombre de paiements :
  - à 20 %, les multiples impairs de 0,03 € (0,03, 0,09, 0,15, 0,21, 0,27 €…), avec un nombre impair de paiements : leur total vaut 3 modulo 6, donc sans HT exact, et deux parts d'un nombre impair en ont toujours une impaire ; exemple, 0,15 € n'a aucun HT exact : 0,12 € HT donne 0,02 € de TVA (0,14 €), 0,13 € HT donne 0,03 € (0,16 €) ;
  - à 8,5 %, 0,06 €, 0,19 €, 0,32 €, 0,45 € et 0,57 €, pour quelques petits nombres de paiements ; exemples, un seul paiement de 0,06 € (0,05 € HT donne 0,05 €, 0,06 € HT donne 0,07 €) ou de 0,32 € (0,29 € HT donne 0,31 €, 0,30 € HT donne 0,33 €) ;
  - à 21 %, en cas de hausse : 0,03, 0,09, 0,14, 0,20, 0,26, 0,32, 0,37, 0,43, 0,49, 0,55 et 0,60 € ; à 9 % : 0,06, 0,18, 0,30, 0,42 et 0,54 €.
  - Un prix pair ne suffit donc pas (0,06 € et 0,32 € à 8,5 % ; 0,14, 0,20 et 0,26 € à 21 %). Avec ce secours, le prix d'un forfait propre se vérifierait quand l'éditeur le fixe, au taux de chaque territoire, et se refuserait si un total du mois ne pouvait ni tomber juste ni se partager ; 0 € et 0,22 € passent à chaque taux essayé ; à chaque changement légal du taux, chaque forfait propre se vérifierait de nouveau.

### Hausse ou baisse légale du taux

Le calcul est le même, au taux du jour du paiement, et rien n'est rendu ni réclamé. Exemples d'un mois coupé en deux par une hausse :

- 50 paiements à 20 % (9,17 € HT + 1,83 € = 11,00 €) et 50 à 21 % (9,09 € HT + 1,91 € = 11,00 €) : facture de 22,00 €, égale à ce qui a été retenu ;
- 4 paiements à 8,5 % (0,81 € + 0,07 €) et 5 à 9 % (1,01 € + 0,09 €) : facture de 1,98 €.

Le passage n'expire plus à un nouveau taux : seul un nouveau prix le fait expirer.

### Forme des lignes, comptes de la société et statut « Encaissée »

- **Lignes.** Une ligne par paiement, quantité 1 :
  - prix unitaire HT à six décimales : somme retenue ÷ (1 + taux) ;
  - montant HT à deux décimales, par différence de cumuls tirés du HT du taux.

  La somme des lignes est le HT du taux (BR-CO-10). L'écart entre une ligne et quantité × prix unitaire est prouvé sous 1,5 centime (au plus 2 centimes sur un avoir) ; au prix de 0,22 €, il ne dépasse pas 0,67 centime à 20 % et 0,72 centime à 8,5 % ; dans un mois à deux prix mêlés, les essais vont jusqu'à 1,28 centime (1,18 centime pour 0,05 €, 0,22 €, 0,05 € à 9 %). Ce que les sources en disent, et l'option d qui supprime l'écart : complément du tour 2.
- **Comptes de la société.** `627` reçoit le HT, `44566` la TVA, `401` le TTC, et le TTC est égal à ce qui a été retenu, ce qui solde `4711`. Écart : 0,00 € dans tous les exemples (9 paiements à 8,5 %, 100 à 20 %, 100 sans TVA).
- **Statut « Encaissée ».** Il se fait par jour et par taux : chaque montant est ce qui a été retenu ce jour-là, et leur total est le TTC. Exemple à 8,5 % : 0,66 € + 0,88 € + 0,44 € = 1,98 €.
- **Lignes avec et sans TVA dans la même facture.** Une société qui a un établissement en Martinique et un en Guyane reçoit une seule facture par mois. Elle porte des lignes à 8,5 % et des lignes en catégorie O. Le profil EN 16931 refuse ce mélange (BR-O-11). Le profil EXTENDED-CTC-FR l'admet (EXTCTCFR-BR-O-11 à O-14). Le même profil sert donc aux deux cas.

### Conditions générales et annonce

- Entre professionnels, aucun texte lu n'impose un prix dit hors taxes. Le prix convenu TTC est permis (BOI-TVA-BASE-10-20-20, § 30), à condition qu'il se dise clairement TTC.
- Les conditions générales disent donc tous les prix hors taxes, sauf celui de la commission, dit TTC et le même partout.
- La bulle, la case de la connexion et la page « Paiement en ligne » disent « [prix] TTC », sans TVA dans un territoire qui n'en a pas.
- La facture porte en note le prix convenu TTC par paiement, pour qu'aucune lecture « HT » ne soit possible.

### Ce qui reste à établir avant le code (lot L83)

- **Le flux 1.** Les tables publiées se contredisent : l'annexe 7 V2.0 coche au F1 BR-CO-17 et la tolérance EXTCTCFR-BR-S-9 ensemble ; l'annexe A de XP Z12-012 coche BR-CO-17 au flux 1 base et full, et BR-FREXT-S-09 au flux 1 full seulement ; au démarrage (profil BASE, G1.31 de l'annexe 7), seule la règle stricte s'appliquerait. Le portail public peut donc refuser l'écart d'un centime. Ce qu'il contrôle s'établit avant le code ; s'il refuse, la facture de ces mois-là suit la réponse de l'éditeur à QW30-6 bis, jamais un remboursement ni un montant de l'arrondi.
- **La plateforme de réception de la société et l'acheteur.** Une société peut quitter SUPER PDP pour une autre plateforme agréée (`facture-electronique.md` l. 26). La plateforme de réception rejette une facture en erreur (statut 213, XP Z12-014, § 2.4) ; la société qui reçoit la facture peut la refuser (statut 210, § 2.5) avec le motif CALCUL_ERR. Toute plateforme doit savoir traiter le profil EXTENDED-CTC-FR (XP Z12-014). Ce qu'elle contrôle s'établit avant le code, pour la TVA du total, les lignes et les avoirs.
- **Les lignes et les avoirs.** Le montant d'une ligne face à quantité × prix unitaire (au plus 1,5 centime ; 2 sur un avoir) et la TVA d'un avoir tirée du cumul (un centime d'écart à BR-CO-17 strict dans environ un avoir d'une commission sur trois à 20 %) se vérifient auprès du portail public, de SUPER PDP et de la plateforme de réception ; s'ils sont refusés, la facture suit la réponse à QW30-6 bis, l'avoir celle à QW30-7 bis.
- **SUPER PDP.** Il faut qu'elle sache émettre le profil EXTENDED-CTC-FR (BT-24 = `urn:cen.eu:en16931:2017#conformant#urn.cpro.gouv.fr:1p0:extended-ctc-fr`) depuis `en_invoice`, et connaître ses propres contrôles. Rien n'a été vérifié.

### Références à ajouter à W30-3 (`lois-a-relire-suite.md`)

BOI-TVA-BASE-10-20-20, § 30 ; BOI-TVA-DECLA-30-20-20-10, § 210, 220 et 330 (le § 330 comme lecture de Claude, lequel ne dit rien de l'arrondi) ; CGI, art. 283, 3 ; CGI, annexe II, art. 242 nonies A, I, 8° et 11° ; annexe 7 V2.0 du paquet v3.3 (BR-CO-10, BR-CO-17, BR-O-11, EXTCTCFR-BR-S-9, EXTCTCFR-BR-O-11, colonne F1, motifs CALCUL_ERR et PU_ERR) ; XP Z12-012, annexe A (BR-FREXT-S-09, BR-FR-CO-09, colonnes du flux 1 base et full, R120 dans la colonne CIUS de BT-131, note de la même colonne pour BT-114, mécanisme non appliqué en France, tableau des motifs de statuts) ; CIBS, art. L. 213-70 (réduction de prix ; BOI-ANNX-000514) et directive 2006/112/CE, art. 90 et 203, pour l'avoir d'une commission remboursée et sa TVA tirée du cumul ; XP Z12-014, § 2.4, § 2.5 et cas n° 2 ; schematrons de la FNFE du profil EXTENDED-CTC-FR (BR-CO-16 gardée, BR-CO-17 désactivée, BR-FREXT-S-09) ; règle PEPPOL-EN16931-R120 (Peppol BIS Billing 3.0, schematron 3.1.0). BR-CO-16 se cite comme règle que les annexes ne cochent pas pour ce profil mais que son schematron FNFE garde, et que la méthode tient. La proposition remplace la ligne W30-3 en place, et le lot 2 ajoute ses propres lignes en fin de fichier.

## Complément du tour 2 : lignes, avoirs, BR-CO-16, § 330 et compte 4711

Calcul et lettres d'avant le tour 4 : ici, le HT est R ÷ (1 + taux) arrondi au plus près et la TVA celle que contient R, une manière qui est aujourd'hui l'option e de QW30-6 bis, et « option a » la désigne. La règle applique depuis le tour 4 l'option a, le centime toujours à la charge de l'éditeur, pour la facture et pour la TVA des avoirs tirée du cumul ; la borne des lignes y passe de 1,5 à 1,6 centime, et la déduction se vérifie pour les deux options (complément du tour 4, qui prime).

Ce complément répond à la vérification du tour 2 (`verification-tour2.md`). Il prime sur ce qui précède. Les chiffres viennent de `calculs.py` (sortie : `calculs.txt`, « ERREURS : 0 »), calcul en entiers (centimes, et millionièmes d'euro pour les prix unitaires).

### Lignes : montant et prix unitaire

**Le fait.** Une ligne par paiement : quantité 1 (BT-129), prix unitaire HT (BT-146) = retenue ÷ (1 + taux), à six décimales, montant HT (BT-131) à deux décimales, différence de cumuls tirés du HT du taux, pour que la somme des lignes soit le HT (BR-CO-10). Le montant d'une ligne s'écarte donc de quantité × prix unitaire, même à 20 % :

- 2 paiements à 20 % : 0,44 € = 0,37 € HT + 0,07 € ; lignes 0,19 € et 0,18 €, toutes deux au prix de 0,183333 € ; arrondi(1 × 0,183333) = 0,18 € ; écart de la première : 0,6667 centime ;
- 100 paiements à 20 % : 33 lignes à 0,19 € et 67 à 0,18 €, même prix unitaire ; arrondir chaque ligne seule donnerait 100 × 0,18 € = 18,00 € au lieu de 18,33 €, contre BR-CO-10.

**Borne prouvée.** Avec u(k) = retenue(k) ÷ (1 + taux), le HT du taux = R ÷ (1 + taux) + δ, |δ| ≤ 0,5 centime ; le cumul arrondi des k premières lignes vaut HT × S(k) ÷ R + e(k), e(k) dans ]−0,5 ; 0,5] centime, e(0) = e(n) = 0. Donc ligne(k) − u(k) = δ × retenue(k) ÷ R + e(k) − e(k−1), d'où un écart sous 1,5 centime, plus le demi-millionième d'euro de l'arrondi du prix : au plus 1,5 centime. Pour un avoir, le HT vient de deux arrondis du cumul (TVA = T(C) − T(C − A)), |δ| < 1 centime, d'où au plus 2 centimes.

**Essais** (`calculs.txt`) :

| Cas | Écart le plus grand |
|---|---|
| Prix public de 0,22 € seul, 1 à 2 000 paiements | 0,67 c à 20 % ; 0,72 c à 8,5 % ; 0 sans TVA ; 0,82 c à 21 % ; 0,82 c à 9 % |
| Un prix de 0,01 € à 0,99 €, 1 à 400 paiements | 0,9954 c (0,51 € à 8,5 %, 109 paiements) |
| 0,22 € puis un autre prix, en blocs, 0 à 25 de chacun | 0,9917 c |
| 300 000 mois à deux prix mêlés, 1 à 60 paiements, six taux | 1,2810 c (21 % ; 0,15 €, 0,65 €, 0,15 €) |
| 0,05 €, 0,22 €, 0,05 € à 9 % (cas de la vérification) | 1,1835 c |
| 1 077 757 avoirs de 1 à 6 lignes, `fr_` partiels ou entiers, deux prix mêlés | 1,7273 c |

La borne n'est jamais dépassée, et la tolérance de R120 chez Peppol (0,02 €) est toujours tenue. Le premier complément donnait un seuil de 0,87 centime, tiré de mois à deux prix en blocs ; il est remplacé par ces chiffres.

**Ce que disent les sources.**

- XP Z12-012, annexe A V1.4, feuilles « Flux 2 UBL EXT-CTC-FR » (ligne 476), « Flux 2 UBL EN16931 FR » (ligne 279) et « Flux 1 UBL » (ligne 115), ligne BT-131 : la colonne « CIUS (CORE INVOICE USAGE SPECIFICATION) » cite « PEPPOL-EN16931-R120: Invoice line net amount (BT-131) MUST equal (Invoiced quantity (BT-129) * (Item net price (BT-146) /item price base quantity (BT-149)) + Sum of invoice line charge amount (BT-142) - sum of invoice line allowance amount (BT-136), rounded 2 digits ». Les colonnes de règles de la même ligne ne la citent pas : « Règle Flux 2, 8 sortant, 9 » donne BR-FR-DEC-01 et BR-FR-MV-10, « Règles de la norme 16931 » donne BR-24. La feuille « A LIRE » ne dit pas quelle force a la colonne CIUS.
- Peppol BIS Billing 3.0, `PEPPOL-EN16931-UBL.sch` (« Last update: 2026 November release 3.1.0 », copie dans `sources/peppol/`) : R120 est `flag="fatal"`, avec `u:slack($lineExtensionAmount, ($quantity * ($priceAmount div $baseQuantity)) + $chargesTotal - $allowancesTotal, 0.02)`, où `u:slack` vaut `xs:decimal($exp + $slack) >= $val and xs:decimal($exp - $slack) <= $val` : tolérance de 0,02 €, bornes comprises.
- Schematrons de la FNFE du profil EXTENDED-CTC-FR (UBL et CII) : aucune règle ne lie BT-131 à BT-129 × BT-146.
- Motifs : annexe 7 V2.0 (`annexe7.txt`, l. 324 et 335) et XP Z12-012, annexe A V1.4, feuille « Tableau des motifs de STATUTS ». CALCUL_ERR, « Erreur de calcul de la facture », « Soit détecté au schematron, soit après (pour les lignes, ou arrondi non accepté) », vaut pour les statuts Rejetée à l'émission, Rejetée en réception, Refusée (B2B et B2G) et En litige. PU_ERR, « Prix Unitaires incorrects », « Un prix Unitaire n'est pas celui attendu », ne vaut que pour En litige et Approuvée partiellement.
- XP Z12-014, § 2.4 : la plateforme de réception « DOIT rejeter la facture » en cas d'erreur aux contrôles réglementaires (statut 213). § 2.5 : l'acheteur peut refuser la facture (statut 210) ; « le statut « Refusée » NE DOIT PAS être utilisé en cas de litige ou de désaccord sur le contenu d'une facture ». Le profil EXTENDED-CTC-FR fait partie du « Socle Minimal que les assujettis et les Plateformes Agréées DOIVENT être en capacité de traiter ».
- Aucune source lue ne permet expressément l'écart, ni ne l'interdit. Ce qu'acceptent le portail public, SUPER PDP et la plateforme de réception de la société s'établit avant le code (W30-3).

**Option qui supprime l'écart en gardant une ligne par paiement (option d de QW30-6 bis).** Le prix unitaire de chaque ligne prend son montant, à deux décimales. Vérifié pour des prix de 0,01 € à 0,99 €, 1 à 300 paiements, six taux : quantité × prix unitaire = montant exactement (R120 tenue sans tolérance), somme des lignes = HT, aucun prix négatif, au plus deux prix unitaires pour un mois à un seul prix (0,18 € et 0,19 € à 20 %), chacun à moins d'un centime (au plus 0,9954 c) du prix hors taxe exact ; 26 754 lignes à 0,00 € pour des prix d'un ou deux centimes, comme avec l'option a. Reste non vérifié : qu'une facture qui donne deux prix unitaires HT pour le même service respecte la mention du prix unitaire HT (CGI, ann. II, art. 242 nonies A, I, 8° ; BOI-TVA-DECLA-30-20-20-10, § 220 : « Le prix hors taxe […] à mentionner sur les factures est celui qui est retenu pour déterminer la base d'imposition »). PU_ERR, qui viserait un prix unitaire inattendu, ne sert qu'à un litige ou à une approbation partielle, jamais à un rejet ou à un refus. L'option a reste recommandée : son prix unitaire est exactement celui qui sert à la base, et son écart reste dans la tolérance de R120 chez Peppol.

### Avoirs et BR-CO-17 strict

La TVA d'un avoir se tire du cumul remboursé sur la facture. Elle rend exactement la facture, mais un avoir pris seul peut s'écarter d'un centime de BR-CO-17 strict (TVA = arrondi(HT × taux)). Exemple, facture de 2 commissions à 20 % (0,44 € = 0,37 € HT + 0,07 €), rendues une à une : 0,18 € HT + 0,04 € (strict : 0,04 €), puis 0,19 € HT + 0,03 € (strict : 0,04 €). Des avoirs stricts un à un, chacun le HT exact de 0,22 € (0,18 € + 0,04 €), rendraient 0,08 € de TVA pour 0,07 € facturés : la règle stricte avoir par avoir et un total exact sont incompatibles.

Avoirs d'une commission chacun, factures de 1 à 300 commissions remboursées une à une (`calculs.txt`) : TVA différente de arrondi(HT × taux) dans 33,3 % des avoirs à 20 %, 27,7 % à 8,5 %, 18,2 % à 21 %, 18,3 % à 9 %, 0 sans TVA et à 10 % ; aucun hors de la tolérance BR-FREXT-S-09. Cette tolérance s'écrit, dans le schematron de la FNFE (`EXTENDED-CTC-FR-UBL.sch` l. 832 et 853), |BT-117 − arrondi(BT-116 × taux ÷ 100)| ≤ 0,01 × (nombre de lignes + nombre de remises et charges) ; `calculs.py` la contrôle sous cette forme. BR-CO-17 est désactivée dans les schematrons de la FNFE du profil (UBL l. 411 à 413, « Règle désactivée dans l'EXTENDED-CTC-FR » ; CII l. 938 à 940). Au flux 1, les tables se contredisent comme pour la facture. Le contrôle d'avant le code (W30-3) couvre donc aussi les avoirs, à tout taux ; s'ils sont refusés, l'avoir suit la réponse de l'éditeur à QW30-7 bis, dont l'option d propose ce repli : lignes au prix unitaire égal à leur montant ; un avoir dont la TVA serait refusée n'est pas émis et suit l'option c (TVA de la facture restant due, ce qui ne réduit jamais la TVA de l'éditeur de plus qu'il n'en a facturé) ; avoirs stricts écartés pour la raison dite plus haut.

### BR-CO-16

L'annexe 7 et l'annexe A ne la cochent ni pour le profil EXTENDED-CTC-FR ni pour le flux 1, mais les schematrons de la FNFE du profil la gardent, `flag="fatal"` (`EXTENDED-CTC-FR-UBL.sch` l. 124, `EXTENDED-CTC-FR-CII.sch` l. 94). La facture et l'avoir la tiennent : BT-115 = BT-112 − BT-113 = 0, sans BT-114.

### § 330 de BOI-TVA-DECLA-30-20-20-10

Il dit d'appliquer les taux légaux au prix hors taxe et ne dit rien de l'arrondi. La méthode tient par BOI-TVA-BASE-10-20-20, § 30 (prix présumé TTC, base égale au prix moins la taxe qu'il contient) et par la tolérance du profil. Le lien entre le § 330 et un prix hors taxe pris avant son arrondi est une lecture de Claude, dite comme telle dans W30-3 et QW30-6 bis ; la règle de la commission ne le cite plus.

### Totaux sans HT exact à 20 % : forfait propre

Au prix public de 0,22 €, aucun total n'est sans HT exact à 20 % (22 × n ne vaut jamais 3 modulo 6). Un forfait propre en fait naître : 0,15 € ou tout multiple impair de 0,03 €, avec un nombre impair de paiements, donne un total qui vaut 3 modulo 6. La règle dit donc « au prix public d'aujourd'hui, aucun à 20 % » et « un forfait propre ou un nouveau taux peut en faire naître à 20 % » ; elle n'écrit pas « avec 0,22 € », le montant ne s'écrivant qu'à un seul endroit (décision de l'éditeur, point 10).

### Compte 4711

`comptabilite-cloture-banque-et-tresorerie.md` l. 40 ne laissait entrer en `4711`, hors « Mettre en attente », que les parts d'un versement de Stripe qui attendent leur facture, et les en faisait sortir par son paiement. La commission que l'éditeur rembourse revient dans un versement, entre en `4711` à l'affectation avec le motif « Commission de PILIQI remboursée, avoir attendu » et en sort par son avoir de PILIQI ; la proposition change la l. 40 et la l. 37. Tant qu'elle y attend, elle compte dans le refus de la clôture, comme toute somme en `4711` : avec l'option a de QW30-7 bis, la clôture de la société attend l'avoir des deux opérateurs ; avec l'option c, aucun avoir ne solderait `4711`, et qui tient la comptabilité classerait la somme à la main. À faire vérifier par un expert-comptable (W30-5).

## Complément du tour 3 : sens du centime, option e, BT-114 et réduction de prix

Lettres d'avant le tour 4 : ici, « option a » est la TVA contenue arrondie au plus près (aujourd'hui option e) et « option e » le centime toujours à la charge de l'éditeur (aujourd'hui option a). La conclusion de « Droit » (« a reste recommandée ») est remplacée par le complément du tour 4.

Ce complément répond à la vérification du tour 3 (`verification-tour3.md`). Il prime sur ce qui précède. Les chiffres viennent de `calculs.py`, point 14 (sortie : `calculs.txt`, section « Sens du centime (option a) et option e de QW30-6 bis », « ERREURS : 0 »).

### Sens du centime avec l'option a

Pour un total R sans HT exact, aucune répartition ne tient BR-CO-17 strict : B + arrondi(B × t) saute R, en donnant R − 1 avec un HT B0 et R + 1 avec B0 + 1. Deux répartitions de R ne s'écartent que d'un centime de « HT × taux arrondi » :

- B0 + (R − B0) : TVA un centime au-dessus de arrondi(B0 × t) ;
- (B0 + 1) + (R − B0 − 1) : TVA un centime au-dessous de arrondi((B0 + 1) × t).

L'option a écrit la TVA que contient R, arrondie au plus près (BOI-TVA-BASE-10-20-20, § 30 : base égale au prix moins la taxe qu'il contient) ; selon R, c'est l'une ou l'autre. Comptes de `calculs.txt` :

| Prix, taux | Totaux sans HT exact (1 à 100 000 paiements) | TVA de l'option a au-dessous | au-dessus |
|---|---|---|---|
| 0,22 €, 8,5 % | 7 834 | 4 147 (52,9 %) | 3 687 |
| 0,22 €, 8,5 %, 1 à 20 000 paiements | 1 567 | 829 (52,9 %) | 738 |
| 0,22 €, 21 % (hausse) | 18 182 | 9 091 (50,0 %) | 9 091 |
| 0,22 €, 9 % (hausse) | 8 257 | 4 587 (55,6 %) | 3 670 |
| 0,15 €, 20 % (forfait propre) | 50 000 | 0 | 50 000 |
| 0,22 €, 20 % ; sans TVA | 0 | — | — |

Exemples : 1,98 € (9 paiements à 8,5 %) = 1,82 € + 0,16 €, TVA au-dessus (arrondi(1,82 × 8,5 %) = 0,15 €) ; 4,40 € (20 paiements) = 4,06 € + 0,34 €, TVA au-dessous (arrondi(4,06 × 8,5 %) = 0,35 €). La société paie toujours exactement ce que Stripe a retenu ; l'option a ne fait pas « toujours » prendre le centime par l'éditeur : elle est neutre, au plus près de la TVA contenue. La consigne « l'éditeur prenant toujours le centime à sa charge » venait de ce que Claude tirait de la décision (point 3), non de l'éditeur ; elle est soumise à l'éditeur par l'option e de QW30-6 bis.

### Option e : le centime toujours à la charge de l'éditeur

- Règle : HT = le plus grand B tel que B + arrondi(B × t) ≤ R ; TVA = R − HT. Quand un HT exact existe, c'est lui (même facture que l'option a). Sinon HT = B0 et TVA = arrondi(B0 × t) + 1 centime.
- C'est la TVA de la piste du montant de l'arrondi (TVA du total R + 1), sans BT-114 : le centime est pris sur le HT. BR-FR-CO-09 et le cas n° 2 de XP Z12-014 sont tenus (TTC = R = payé, à payer 0).
- Vérifié (`calculs.txt`), 1 à 100 000 paiements, prix 0,22, 0,15, 0,10 et 0,05 €, taux 20 %, 8,5 %, sans TVA, 21 % et 9 % : HT + TVA = R ; jamais négatifs ; même HT que l'option a quand un HT exact existe ; sinon TVA exactement un centime au-dessus de arrondi(HT × t), différente de l'option a exactement quand celle-ci est au-dessous ; tolérance BR-FREXT-S-09 tenue ; TVA au-dessus de la TVA contenue d'au plus (0,5 + t) ÷ (1 + t) centime, soit 0,5392 c à 8,5 %, 0,5455 c à 21 % pour 0,22 €.
- Lignes par cumul : le HT s'écarte de R ÷ (1 + t) d'au plus (0,5 + t) ÷ (1 + t) centime au lieu de 0,5, d'où une borne de 1 + (0,5 + t) ÷ (1 + t) centime par ligne : 1,5835 c à 20 %, 1,5393 c à 8,5 %, 1,5869 c à 21 %, toujours sous les 0,02 € de R120 chez Peppol. Essais : au plus 0,8678 c dans les mois à un prix où l'option e diffère de l'option a (les autres sont ceux de l'option a), 1,1843 c dans 100 000 mois à deux prix mêlés.
- Avoirs tirés du cumul avec la même règle (TVA du cumul = cumul − HT de l'option e du cumul, moins la TVA déjà portée) : 569 693 avoirs, 0 erreur ; jamais négatifs (le HT de l'option e croît d'au plus un centime quand le cumul croît d'un centime) ; TVA dans la tolérance d'un centime par ligne ; ligne d'un avoir à au plus 1,6364 c de quantité × prix unitaire (borne : sous 2 centimes, les deux écarts du cumul restant dans une plage d'un centime) ; 30 013 factures rendues en entier, chacune exactement.
- Droit : l'option a arrondit au plus près la TVA contenue dans le prix ; elle peut la dépasser, d'un demi-centime au plus (1,98 € : 0,16 € pour 0,1551 €). L'option e prend le centime au-dessus même quand le plus près est au-dessous : sa TVA dépasse la TVA contenue d'au plus 0,54 centime à 8,5 % (4,40 € : 0,35 € pour 0,3447 €, qui s'arrondit à 0,34 €), et elle écrit alors un centime de plus que la TVA arrondie au plus près. Mentionnée, elle est due par l'éditeur (CGI, art. 283, 3 ; directive 2006/112/CE, art. 203). La société la déduit, mais « l'exercice du droit à déduction […] ne s'étend pas à la taxe qui est due exclusivement parce qu'elle est mentionnée sur la facture » (CJCE, 13 décembre 1989, Genius Holding, C-342/87, point 19 et dispositif ; `sources/eu_61987CJ0342.txt`). Que ce centime soit déductible pour la société, la tolérance BR-FREXT-S-09 admettant l'écart, n'est pas établi : point à vérifier avant le code pour l'une et l'autre option de QW30-6 bis (complément du tour 4). L'option a n'a pas ce point : sa TVA est la TVA contenue, arrondie au plus près, jamais un centime au-delà de cet arrondi. C'est la raison pour laquelle a reste recommandée.
- Aucune des deux ne tient BR-CO-17 strict pour un total sans HT exact : le contrôle d'avant le code (W30-3) vaut pour l'une comme pour l'autre.

### BT-114 : la note de l'annexe A

Voir la section « BT-114 » plus haut : colonne CIUS de l'annexe A V1.4, « This mechanism is not applied in France. » (UBL, lignes 465 et 269) ; « Ce mécanisme n'est pas praiqué [sic] en France. » (CII, lignes 609 et 315) ; « - » aux colonnes du flux 1. La note appuie le rejet de la piste −0,01 € ; elle ne le fonde pas, faute de texte sur la force de cette colonne. Elle devient la troisième raison, en appui, de l'option c de QW30-6 bis, après BR-FR-CO-09 et le centime resté dans les comptes de la société ; l'ancienne troisième raison (« un centime de TVA de plus ») n'en est plus une, puisque c'est le centime que l'option e met à la charge de l'éditeur. W30-3 la nomme.

### Réduction de prix : les textes de l'avoir

L'avoir d'une commission remboursée par l'éditeur réduit le prix, donc la base et la TVA. Textes : CIBS, art. L. 213-70 (glossaire BOI-ANNX-000514 : « La réduction de prix s'entend de toute forme de minoration des contreparties […] ») ; directive 2006/112/CE, art. 90 (« En cas […] de réduction de prix après le moment où s'effectue l'opération, la base d'imposition est réduite à due concurrence ») et art. 203 (« La TVA est due par toute personne qui mentionne cette taxe sur une facture »), d'où la TVA de la facture due tant qu'aucun avoir ne la réduit. W30-3 les nomme parmi ses textes, pour « avoir déjà remboursé, sa TVA tirée du cumul ». La directive est citée d'après `sources/eu_directive.txt` ; le CIBS d'après le BOFiP (`sources/bofip/glossaire.txt`), Légifrance refusant l'accès (403).

## Complément du tour 4 : le centime à la charge de l'éditeur, la déduction et la tolérance des avoirs

Ce complément répond à la vérification du tour 4 (`verification-tour4.md`). Il prime sur ce qui précède. Les chiffres viennent de `calculs.py`, point 15 (sortie : `calculs.txt`, section « Tour 4 », « ERREURS : 0 »). Aucune source nouvelle n'a été lue : les textes cités sont dans `sources/`.

### Les lettres

La recommandation de Claude est toujours l'option a (`organisation-du-travail.md`, et le contrôle `outils/controle.py`, qui le vérifie). La manière qui met toujours le centime à la charge de l'éditeur, « option e » au tour 3 et dans la vérification du tour 4, devient donc l'option a de QW30-6 bis, que la règle applique ; la TVA contenue arrondie au plus près, « option a » jusqu'au tour 3, devient l'option e. Les options b, c et d ne changent pas. `calculs.py` et `calculs.txt` suivent les lettres nouvelles ; les noms de ses fonctions (`facture_a`, `ht_e`, `borne_e_micro`) gardent les anciennes, comme le dit son en-tête.

### Pourquoi l'option a est retenue

- La consigne du lot, point 3 (ce que Claude tire de la décision de l'éditeur), veut « l'éditeur prenant toujours le centime à sa charge ». La TVA au plus près ne la tient pas : dans 4 147 des 7 834 totaux sans HT exact à 8,5 % (1 à 100 000 paiements, 0,22 €), elle laisse le centime dans le HT de l'éditeur (4,40 € = 4,06 € + 0,34 €).
- Le § 30 de BOI-TVA-BASE-10-20-20 (base égale au prix convenu diminué de la taxe, principe rappelé sous le titre de la facture qui ne mentionne pas la TVA : remarque R2 de la vérification) ne fixe aucun sens d'arrondi ; le § 330 de BOI-TVA-DECLA-30-20-20-10 non plus. Le droit de l'Union ne prescrit aucune méthode d'arrondi et laisse aux États membres le soin de la fixer, dans le respect de la neutralité fiscale et de la proportionnalité (CJCE, 5 mars 2009, Wetherspoon, C-302/07, dispositif, points 1 et 2 ; `sources/eu_62007CJ0302.txt`). Aucune règle française d'arrondi propre aux factures n'a été trouvée (section 3, non vérifié).
- La raison donnée au tour 3 pour garder la TVA au plus près, la déduction par la société, ne départage pas : les deux options écrivent souvent un peu plus de TVA que n'en contient le prix.

| 0,22 €, 1 à 100 000 paiements | Option a : totaux où la TVA écrite dépasse la TVA contenue | écart le plus grand | Option e : totaux | écart le plus grand |
|---|---|---|---|---|
| 20 % | 33 334 | 0,3333 c | 33 334 | 0,3333 c |
| 8,5 % | 53 917 | 0,5392 c | 49 770 | 0,4977 c |
| 21 % (hausse) | 54 546 | 0,5455 c | 45 455 | 0,4545 c |
| 9 % (hausse) | 54 129 | 0,5413 c | 49 542 | 0,4954 c |

  Le droit à déduction « ne s'étend pas à la taxe qui est due exclusivement parce qu'elle est mentionnée sur la facture » (CJCE, 13 décembre 1989, Genius Holding, C-342/87, point 19 et dispositif ; `sources/eu_61987CJ0342.txt`). La question vaut pour toute TVA écrite au-dessus de celle que contient le prix, donc pour les deux options, à quelques centièmes de centime près. W30-3 la fait vérifier avant le code, pour l'une et l'autre.
- Les deux options font la même facture quand un HT exact existe (tout total de 0,22 € à 20 % et sans TVA), et dans 3 687 des 7 834 totaux sans HT exact à 8,5 %. Exemples : 1,98 € = 1,82 € + 0,16 € avec l'une et l'autre (HT × taux 15,470 c, arrondi 0,15 € ; TVA contenue 15,5115 c) ; 4,40 € = 4,05 € + 0,35 € avec a (HT × taux 34,425 c, arrondi 0,34 € ; TVA contenue 34,4700 c), 4,06 € + 0,34 € avec e.
- L'option a écrit la même TVA que la piste du montant de l'arrondi (total un centime au-dessus), sans BT-114 : 0 cas différent, à chaque prix et chaque taux essayés.

### Factures : la tolérance sous ses deux formes

BR-FREXT-S-09 compare, dans le texte de l'annexe A, la TVA à HT × taux sans arrondi (|TVA − HT × t| ≤ 0,01 × lignes) ; le schematron de la FNFE la compare à HT × taux arrondi au centime (remarque R3 de la vérification). Avec l'option a, chaque facture tient les deux formes : |TVA − HT × t| au plus 0,710 centime (21 %), 0,585 centime à 8,5 % avec 0,22 €, sur 1 à 100 000 paiements, quatre prix et cinq taux.

### Lignes

Avec l'option a, le HT s'écarte de R ÷ (1 + t) d'au plus (0,5 + t) ÷ (1 + t) centime, d'où une borne de 1 + (0,5 + t) ÷ (1 + t) centime par ligne : 1,5835 c à 20 %, 1,5393 c à 8,5 %, 1,5869 c à 21 % ; moins de 1,6 centime à tout taux sous 25 %, sous les 0,02 € de R120 chez Peppol (avec l'option e, la borne est 1,5 centime). Essais : 0,6667 c à 20 % et 0,7235 c à 8,5 % au prix public seul ; 1,2661 c dans 300 000 mois à deux prix mêlés ; 1,7273 c au plus pour une ligne d'avoir (borne : 2 centimes).

### Avoirs : la forme non arrondie (défaut 5)

- Avoirs d'une commission entière (factures de 1 à 300 commissions de 0,22 € remboursées une à une) : jamais hors d'aucune des deux formes. Part dont la TVA diffère de arrondi(HT × t) : 33,3 % à 20 %, 27,6 % à 8,5 %, 18,1 % à 21 %, 18,3 % à 9 % (option e : 33,3 %, 27,7 %, 18,2 %, 18,3 %).
- Avoirs de `fr_` partiels ou entiers (20 000 factures par taux, de 1 à 40 commissions, chaque `fr_` partiel trois fois sur dix, une à quatre commissions par avoir) : hors de la forme non arrondie, aucun à 20 % et à 10 % ; 136 sur 243 645 à 8,5 % (0,056 %, environ un sur 1 800) ; 922 sur 244 250 à 21 % (0,377 %) ; 151 sur 242 896 à 9 % (0,062 %) ; tous d'une ligne ; écart par ligne jusqu'à 1,065 c à 8,5 %, 1,160 c à 21 %, 1,080 c à 9 % ; jamais hors de la forme arrondie. L'option e en donne à peu près autant (131, 980 et 142).
- Plus petit exemple à 8,5 % : une commission de 0,22 € (0,20 € + 0,02 €) remboursée en deux `fr_`, 0,06 € (0,05 € + 0,01 €) puis 0,12 € ; cumul 0,18 €, HT 0,17 €, TVA 0,01 €, d'où un second avoir de 0,12 € HT + 0,00 €, quand 0,12 € × 8,5 % = 1,020 centime : écart de 1,020 c sans arrondi, 1 c arrondi. À 21 % : 0,02 € (0,02 € + 0,00 €) puis 0,12 € (0,09 € + 0,03 €, quand 0,09 € × 21 % = 1,890 c) : écart de 1,110 c.
- L'exemple de la vérification (0,19 € puis 0,13 €, sur deux commissions d'une facture à 8,5 %) donne avec l'option a 0,17 € + 0,02 € puis 0,12 € + 0,01 € (1,020 c au taux) : dans les deux formes.
- Aucun calcul ne tient à la fois l'avoir strict un à un et la facture rendue exactement (complément du tour 2). Le cas s'ajoute aux écarts que W30-3 fait vérifier avant le code ; un refus suit QW30-7 bis (option d : l'avoir dont la TVA serait refusée n'est pas émis et suit l'option c).

### Flux 1 (défaut 2)

Les deux tableaux publiés cochent BR-CO-17 au flux 1 (annexe 7 V2.0 : colonne F1 ; annexe A : flux 1 de base et complet). Si le portail public l'applique, les mois sans HT exact ne passent qu'avec l'option b de QW30-6 bis (deux factures), et un avoir refusé n'est pas émis et suit l'option c de QW30-7 bis (option d). QW30-6 bis le dit.

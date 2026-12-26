# W30 lot 1 bis : facturer chaque mois ce que Stripe a retenu

Recherche faite le 24/12/2026. Les montants sont en euros. Ce qui n'a pas pu être lu sur une source officielle est marqué « non vérifié ». Les fichiers lus sont dans `sources/`, les calculs dans `outils/centimes.py`.

## Réponse courte

1. Chaque mois, pour chaque taux : TTC = le total retenu par Stripe ; HT = ce TTC × 100 / (100 + taux), arrondi au centime ; TVA = TTC − HT. La facture est payée, à payer 0 €, sans champ « arrondi », sans remise et sans rien à rendre.
2. Sans TVA, et à 20 % au taux d'aujourd'hui, au prix public de 0,22 € TTC, le calcul tombe toujours juste (voir le complément à la fin). Ce n'est vrai qu'au taux d'aujourd'hui : à 21 %, 18,18 % des totaux de 0,22 € n'auraient aucun HT exact.
3. À 8,5 %, environ 8 totaux sur 100 (9, 20, 27, 38, 56 paiements…) donnent une TVA qui diffère d'un centime de « HT × 8,5 % arrondi ». Cette TVA est pourtant le taux légal appliqué au prix hors taxe avant son arrondi au centime (BOI-TVA-DECLA-30-20-20-10, § 330), à moins d'un centime de « HT arrondi × taux », et, mentionnée, elle est due (CGI, art. 283, 3). La règle européenne BR-CO-17 n'admet pas ce centime à la lettre. Dans le profil français EXTENDED-CTC-FR, que les plateformes agréées doivent savoir traiter, BR-CO-17 ne s'applique pas (XP Z12-012, annexe A) et la TVA de chaque taux suit une tolérance d'un centime par ligne, qui étend BR-S-9 (BR-FREXT-S-09 ; EXTCTCFR-BR-S-9 de l'annexe 7). La facture de commission s'émet donc dans ce profil, au flux 2. Ce même profil est de toute façon nécessaire quand la facture d'une société réunit des lignes avec TVA et des lignes sans TVA (Guyane, Mayotte…).
   Réserve : pour les données envoyées à l'administration (flux 1), les tables publiées se contredisent (voir 1, « Point non vérifié ») ; que le portail public accepte l'écart d'un centime n'est pas établi.
4. La piste du champ « montant de l'arrondi » (BT-114 = −0,01 €) est à écarter : en cadre « déjà payée » S2, le montant payé doit égaler le TTC (BR-FR-CO-09 de XP Z12-012, annexe A ; XP Z12-014, cas n° 2), et un TTC d'un centime au-dessus dirait payé un centime qui ne l'a pas été.
5. Personne ne perd ni ne gagne un centime : PILIQI déclare la TVA contenue dans ce qu'il a encaissé.
6. Reste à vérifier avant de coder : que SUPER PDP sait émettre ce profil et ce que le portail public accepte au flux 1 (non vérifié). S'ils refusent l'écart, la facture de ces mois-là suit la réponse de l'éditeur à QW30-6 bis : l'option a y revient vers l'éditeur ; l'option b, deux factures ces mois-là, s'écarte de « une facture par mois » (voir le complément, « Secours de deux factures »).

## 1. Facture électronique

Sources :
- Spécifications externes v3.3, annexe 1 (format sémantique) et annexe 7 (règles de gestion) : https://www.impots.gouv.fr/sites/default/files/media/1_metier/2_professionnel/EV/2_gestion/290_facturation_electronique/specification_externes_b2b/specifications-externes-fe_v3.3.zip (page : https://www.impots.gouv.fr/specifications-externes-b2b).
- XP Z12-012 (annexe A, V1.4), XP Z12-014 (cas d'usage, V1.4) et schematrons V1.4.0, pris dans le dépôt de la FNFE-MPE : https://github.com/fnfempe/France_RFE (ce n'est pas un site de l'État ; le texte payant ou sur compte de l'AFNOR n'a pas été consulté).
- Schematrons européens EN 16931 : https://github.com/ConnectingEurope/eInvoicing-EN16931

### BT-114 « montant de l'arrondi »

- Présent et facultatif. XP Z12-012, annexe A : « BT-114 | 0..1 | 0..1 | 0..1 | Montant arrondi | /Invoice / /CreditNote | /cac:LegalMonetaryTotal/cbc:PayableRoundingAmount | […]/ram:RoundingAmount | MONTANT | 19.2 | Montant à ajouter au montant total de la facture pour arrondir le montant à payer. | BR-FR-DEC-01 ».
- Négatif permis : c'est un montant (BR-FR-DEC-01 et G1.14) : « ne peut comporter plus de 2 décimales. […] Le signe « - » devant le montant compte comme un caractère. »
- Le flux 1 (données envoyées à l'administration) : l'annexe 1 ne liste ni BT-113, ni BT-114, ni BT-115 ; le schéma XSD du flux 1 en UBL garde pourtant `cbc:PayableRoundingAmount` (0..1).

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

BR-CO-16 n'est donc qu'une règle du profil EN 16931 : l'annexe A ne l'applique ni au profil EXTENDED-CTC-FR ni au flux 1 (sa note : « Replaced by BR-FXEXT-CO-16 », règle du seul Factur-X EXTENDED). L'annexe 7 V2.0 dit de même : « En profil extended, la règle BR-CO-16 ne s'applique pas », colonne F1 vide.

**Point non vérifié, à lever avant de coder.** Pour le flux 1 (l'extrait envoyé à l'administration), les tables publiées se contredisent :
- annexe 7 V2.0, feuille « RG Norme EN16931 + EXTCTCFR » : BR-CO-17 cochée « Flux applicable au F1 » (extension : sans objet) ; BR-S-9 non cochée au F1, mais son extension EXTCTCFR-BR-S-9, la tolérance, cochée au F1 ; les deux règles, stricte et tolérante, y sont donc cochées ensemble ;
- XP Z12-012, annexe A, feuille « BR EN16931 + EXT FR et FX » : BR-CO-17 cochée au flux 1 base et au flux 1 full ; BR-FREXT-S-09 cochée au flux 1 full seulement.
Au démarrage, l'annexe 7 parle d'une « trajectoire de démarrage (profil BASE) » (G1.31) : selon l'annexe A, seule la règle stricte s'y appliquerait. Le dossier général dit que le portail public fait des « Contrôles des règles de gestion de la norme européenne (EN16931) et celles spécifiques à la réforme française ». Aucun texte lu ne dit laquelle des deux règles il applique à une facture du profil étendu dont la TVA s'écarte d'un centime : le portail public peut la refuser.

Ce profil fait partie du socle. XP Z12-014 : « le profil EXTENDED-CTC-FR faisant partie du Socle Minimal que les assujettis et les Plateformes Agréées DOIVENT être en capacité de traiter ». Son identifiant (BT-24) : `urn:cen.eu:en16931:2017#conformant#urn.cpro.gouv.fr:1p0:extended-ctc-fr` ; celui de Factur-X EXTENDED : `urn:cen.eu:en16931:2017#conformant#urn:factur-x.eu:1p0:extended`.

À savoir : les schematrons européens, et ceux de la FNFE en profil EN16931, contrôlent BR-CO-17 et BR-S-09 avec une marge d'une unité de la devise (`abs(TVA) - 1 < …` et `abs(TVA) + 1 > …`). Un écart d'un centime passerait donc ces contrôles, mais le texte de la règle ne le permet pas : ne pas s'appuyer là-dessus. Le lot 1 (questions-lot1.md) disait qu'une TVA calculée ligne par ligne « donnerait une facture refusée » : la règle l'interdit, mais ces schematrons-là ne la refuseraient pas.

### BT-131 = BT-129 × BT-146 ?

Aucune règle de ce type n'a été trouvée : ni dans l'annexe 7, ni dans XP Z12-012 (annexe A), ni dans les schematrons EXTENDED-CTC-FR de la FNFE (recherche sur les tests qui lient le prix au montant de ligne : aucun résultat). Des règles d'autres réseaux (Peppol) n'ont pas été examinées. La plateforme peut avoir ses propres contrôles (non vérifié).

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

## 2. Mentions obligatoires et prix TTC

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

## 3. Un centime que le vendeur ne reçoit pas

(Cas de la piste BT-114 : facture de 1,99 € TTC, 1,98 € encaissés.)

- TVA mentionnée, TVA due. Directive, art. 203 : « La TVA est due par toute personne qui mentionne cette taxe sur une facture. » BOI-TVA-DECLA-30-20-20-10, § 310 : « le 3 de l'article 283 du CGI précise que toute personne qui mentionne la TVA sur une facture est redevable de la taxe du seul fait de sa facturation. » La TVA écrite reste donc due en entier tant que la facture n'est pas rectifiée.
- Le centime abandonné est une réduction de prix. BOI-ANNX-000514 (glossaire du CIBS) : « La réduction de prix s'entend de toute forme de minoration des contreparties obtenues ou à obtenir […], y compris lorsqu'elle est mise en œuvre par une restitution totale ou partielle de contreparties déjà perçues. Toute fraction des contreparties à obtenir devenue définitivement irrécouvrable pour le fournisseur est assimilée à une réduction de prix. » (CIBS, art. L. 213-70). https://bofip.impots.gouv.fr/bofip/15203-PGP.html/identifiant=BOI-ANNX-000514-20261007
- Directive, art. 90, 1 : en cas de « réduction de prix après le moment où s'effectue l'opération, la base d'imposition est réduite à due concurrence dans les conditions déterminées par les États membres. » Art. 79, b : les rabais acquis au moment de l'opération ne sont pas dans la base. CGI, art. 267, II, 1° (BOI-TVA-BASE-10-10-30) : les « remises, rabais, ristournes » consentis directement au client « peuvent être déduites de la base imposable ». https://bofip.impots.gouv.fr/bofip/488-PGP.html/identifiant=BOI-TVA-BASE-10-10-30-20220511
- Déduction par l'acheteur : il lui faut la facture (directive, art. 178, a) et il ne déduit que la taxe réellement due : CJCE, 13 décembre 1989, C-342/87, Genius Holding : le droit à déduction « ne s'étend pas à la taxe qui est due exclusivement parce qu'elle est mentionnée sur la facture ». http://publications.europa.eu/resource/celex/61987CJ0342 . Dans l'exemple (1,99 € facturés, 1,98 € encaissés, 0,16 € de TVA), la TVA contenue dans 1,98 € s'arrondit aussi à 0,16 € : l'effet est nul dans ce cas.
- Texte des articles 266, 267, 271 et 283, 3 du CGI lui-même : non lu (Légifrance refuse l'accès). Leur partie législative passe dans le CIBS au 1er janvier 2027 (ordonnance n° 2025-1247 du 17 décembre 2025, modifiée par l'ordonnance n° 2026-671 du 27 juillet 2026, selon un rescrit du BOFiP gardé dans le dossier du lot 1).

### Arrondi de la TVA : aucune méthode imposée par l'Union

CJUE, C-302/07, Wetherspoon : « le droit communautaire, dans son état actuel, ne comporte pas de prescription spécifique concernant la méthode d'arrondissement des montants de la TVA. En l'absence d'une réglementation communautaire spécifique, il appartient aux États membres de déterminer les règles et les méthodes d'arrondissement », dans le respect de la neutralité fiscale et de la proportionnalité (dans le même sens C-484/06, Ahold). http://publications.europa.eu/resource/celex/62007CJ0302 et http://publications.europa.eu/resource/celex/62006CJ0484 . Aucune règle française d'arrondi propre aux factures n'a été trouvée (non vérifié) ; la contrainte vient du format de la facture électronique.

## 4. Conclusion : la manière permise, simple et juste

### Le calcul (chaque mois, par taux)

1. R = somme des sommes retenues par Stripe sur les paiements de ce taux (le taux du jour du paiement).
2. HT = R × 100 / (100 + taux), arrondi au centime le plus proche (demi au-dessus).
3. TVA = R − HT. C'est aussi la TVA contenue dans R, correctement arrondie ; elle est à 0,0054 € au plus de HT × 8,5 % et égale à HT × 20 % au prix normal. Avec un forfait propre, l'écart reste d'au plus 0,006 €, sous la tolérance d'un centime même avec une seule ligne.
4. TTC = R. BT-113 = BT-112, BT-115 = 0, cadre S2, BT-9 = date de la dernière retenue (choix proposé quand il y en a plusieurs). Pas de BT-114, pas de BG-20.

| Cas | Retenu (R) | HT | TVA | HT × taux arrondi |
|---|---|---|---|---|
| 100 paiements à 20 % | 24,00 | 20,00 | 4,00 | 4,00 |
| 100 paiements à 8,5 % | 22,00 | 20,28 | 1,72 | 1,72 |
| 9 paiements à 8,5 % | 1,98 | 1,82 | 0,16 | 0,15 (écart 1 centime) |
| 100 paiements sans TVA | 20,00 | 20,00 | 0,00 | 0,00 |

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

## Références à mettre dans `lois-a-relire-suite.md` (lot L83)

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

L'éditeur a décidé que la commission vaut 0,22 € TTC par paiement réussi dans tous les territoires (métropole, Corse, Guadeloupe, Martinique, La Réunion, Guyane, Mayotte), cabinet compris, TVA comprise, sans jamais rien rendre. Cette décision prime sur ce qui précède, écrit quand seul le prix des départements d'outre-mer à 8,5 % était dit TTC. Les chiffres ci-dessous viennent de `calculs.py`, dont la sortie est dans `calculs.txt` : calcul en centimes entiers, de 1 à 100 000 paiements par prix et par taux, 0 erreur.

### Ce qui change

- **Le prix est une somme TTC partout**, et c'est la somme que Stripe retient. Plus de prix HT, plus de taux figé au passage, plus d'arrondi au centime supérieur. Le passage ne garde que cette somme.
- **Le calcul de la facture du mois reste celui du § 4**, appliqué à chaque taux :
  - R est ce que Stripe a retenu sur les lignes de ce taux ;
  - TVA = arrondi(R × taux ÷ (1 + taux)), un demi-centime exact allant au centime supérieur ;
  - HT = R − TVA, et TTC = R.
- **La métropole et la Corse (20 %) tombent toujours juste** à 0,22 €, au taux d'aujourd'hui. À 20 %, B + arrondi(B × 20 %) prend toutes les valeurs entières sauf celles qui valent 3 modulo 6. Or 22 × n ne vaut jamais 3 modulo 6. Résultat : 0 total sans HT exact sur 100 000. Une hausse du taux changerait cela : à 21 %, 18 182 totaux sur 100 000 (18,18 %) n'auraient aucun HT exact (`calculs.txt`). Exemples :
  - 1 paiement : 0,22 € = 0,18 € HT + 0,04 €, prix unitaire HT 0,183333 € ;
  - 100 paiements : 22,00 € = 18,33 € HT + 3,67 €, et 18,33 × 20 % = 3,666, arrondi à 3,67.
- **La Guyane et Mayotte tombent toujours juste** : HT = TTC = R, prix unitaire 0,220000 €.
- **À 8,5 %, 7 834 totaux sur 100 000 (7,83 %) n'ont pas de HT exact.** Les premiers sont à 9, 20, 27, 38, 56, 67, 85 et 103 paiements. Exemple :
  - 9 paiements, 1,98 € ; la facture porte 1,82 € HT + 0,16 € ;
  - BR-CO-17 strict donnerait 0,15 € ; l'écart le plus grand est de 0,54 centime ;
  - la tolérance du profil EXTENDED-CTC-FR (BR-FREXT-S-09 ; EXTCTCFR-BR-S-9 de l'annexe 7) est tenue dans tous les cas.

  Quand un HT exact existe, le calcul le trouve toujours.
- **Cette TVA est celle que veut l'administration.** BOI-TVA-DECLA-30-20-20-10, § 330 : « il convient d'appliquer les taux légaux de la taxe au prix « hors taxe » des biens livrés ou services rendus. » Le prix hors taxe convenu est R ÷ (1 + taux) (§ 30) ; la TVA retenue est ce taux appliqué à ce prix avant son arrondi au centime : 1,98 € ÷ 1,085 = 1,824885 €, × 8,5 % = 0,155115 €, arrondi à 0,16 €. Elle diffère de « HT arrondi × taux » de moins d'un centime : au plus un demi-centime × (1 + taux), soit au plus 0,54 centime à 8,5 % et 0,60 centime à 20 % dans les essais de `calculs.txt`. Mentionnée sur la facture, elle est due (CGI, art. 283, 3).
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

   BR-CO-16 (BT-115 = BT-112 − BT-113 + BT-114) n'est pas en cause : l'annexe A ne l'applique ni au profil EXTENDED-CTC-FR ni au flux 1 ; c'est une règle du profil EN 16931.

   En cadre S1, le cas n° 2 de la norme XP Z12-014 demande lui aussi BT-113 = BT-112 et BT-115 = 0.
2. **Un centime resterait dans les comptes de la société.** Elle a 1,98 € retenus, en `4711`, contre une facture de 1,99 €.
3. **Le statut « Encaissée » ne tomberait pas juste.** La somme des retenues du mois ne serait plus le TTC.
4. **La TVA écrite dépasserait souvent la TVA contenue dans le prix**, dans 4 147 cas sur 7 834 à 8,5 %. Exemple : 20 paiements, 4,40 €, TVA contenue 0,34 €, TVA écrite 0,35 €. La TVA mentionnée sur une facture est due (CGI, art. 283, 3 ; directive 2006/112/CE, art. 203), et la société en déduirait plus que ce qu'elle a payé.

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

  La somme des lignes est le HT du taux (BR-CO-10). L'écart entre une ligne et son prix unitaire reste sous 0,87 centime dans tous les cas essayés, y compris un mois à deux prix (0,22 € puis 0,15 €). Aucune règle de l'annexe 7 ne lie le montant de la ligne (BT-131) au produit quantité × prix (BT-129 × BT-146).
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
- **SUPER PDP.** Il faut qu'elle sache émettre le profil EXTENDED-CTC-FR (BT-24 = `urn:cen.eu:en16931:2017#conformant#urn.cpro.gouv.fr:1p0:extended-ctc-fr`) depuis `en_invoice`, et connaître ses propres contrôles. Rien n'a été vérifié.

### Références à ajouter à W30-3 (`lois-a-relire-suite.md`)

BOI-TVA-BASE-10-20-20, § 30 ; BOI-TVA-DECLA-30-20-20-10, § 330 ; CGI, art. 283, 3 ; CGI, annexe II, art. 242 nonies A, I, 8° et 11° ; annexe 7 V2.0 du paquet v3.3 (BR-CO-10, BR-CO-17, BR-O-11, EXTCTCFR-BR-S-9, EXTCTCFR-BR-O-11, colonne F1) ; XP Z12-012, annexe A (BR-FREXT-S-09, BR-FR-CO-09, colonnes du flux 1 base et full) ; XP Z12-014, cas n° 2. BR-CO-16 ne se cite que comme règle du profil EN 16931, que ni le profil EXTENDED-CTC-FR ni le flux 1 n'appliquent. La proposition remplace la ligne W30-3 en place, et le lot 2 ajoute ses propres lignes en fin de fichier.

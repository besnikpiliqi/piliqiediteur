# Lois des collectivités d'outre-mer : Saint-Martin, Saint-Barthélemy, Saint-Pierre-et-Miquelon

> Proposition de Claude du 08/12/2026. Elle complète D11 de `ETUDE-TYPES-D-ACTIVITE.md`. Elle remplace la phrase qui laissait ces trois collectivités hors de PILIQI. Rien n'est encore écrit dans les règles, la maquette, le cahier ni la base.
>
> Chaque point est tranché comme dans `LOIS-S10-S26.md` : Décision, Textes, Exemple chiffré, Reste incertain. Le CIBS se cite dans sa numérotation de 2026 (ordonnance n° 2026-671 du 27/07/2026). L. 211-7, L. 213-12 et L. 213-14 ont été relus dans le texte du JO de cette ordonnance. L. 112-2, L. 112-4 et L. 112-5 (livre I) ont été relus dans l'édition consolidée du code au 10/10/2026. Les codes locaux se citent dans la version lue : code général des impôts de Saint-Martin (CGIsm) à jour au 05/06/2026, code des contributions de Saint-Barthélemy (version consolidée et révision de 2024), délibérations de Saint-Pierre-et-Miquelon publiées au journal officiel de l'archipel.
>
> Tous les montants des exemples sont en centimes, comme PILIQI les calcule.

## Sommaire

1. Ce qui vaut pour les trois
2. D11-1 · Saint-Martin
3. D11-2 · Saint-Barthélemy
4. D11-3 · Saint-Pierre-et-Miquelon
5. Tableau récapitulatif
6. Règle proposée pour `prix-et-tva.md`
7. Conséquences dans les autres règles, la maquette et la base
8. Sources lues

---

## 1. Ce qui vaut pour les trois

**Décision**

- **Les trois collectivités entrent dans PILIQI.** Leurs entreprises ont un SIREN et leurs établissements un SIRET au répertoire Sirene, comme en métropole. Toute entreprise de France peut donc s'inscrire.
- **La TVA n'y existe pas.**
  - Le CIBS ne connaît que cinq territoires (L. 112-4) : la métropole, la Guadeloupe et la Martinique, la Guyane, La Réunion, Mayotte. Les trois collectivités n'en font pas partie.
  - La TVA ne s'applique que sur trois d'entre eux (L. 211-7).
  - Pour le CIBS, ce sont des territoires tiers (L. 112-2) :
    - Saint-Barthélemy et Saint-Pierre-et-Miquelon au titre du 1°, car ils sont hors du territoire douanier de l'Union ;
    - Saint-Martin au titre du 2°, qui le nomme.
- **Mention.** Chaque document d'un établissement des trois collectivités porte « TVA non applicable, article L. 211-7 du CIBS ».
  - C'est la même mention qu'en Guyane et à Mayotte.
  - L. 211-7 est l'article qui borne la TVA à trois territoires. L. 112-2 ne fait que définir un territoire tiers : il se cite dans les textes, pas sur la facture.
  - À Saint-Martin, la mention s'ajoute aux lignes de la taxe locale (D11-1). Elle évite qu'un client de métropole croie la TVA oubliée.
- **Reconnaître le territoire.**
  - Le territoire de l'établissement se fixe au premier contrôle concluant, d'après le code de la commune lu au répertoire Sirene :
    - 97801 pour Saint-Martin ;
    - 97701 pour Saint-Barthélemy ;
    - 97501 (Miquelon-Langlade) et 97502 (Saint-Pierre) pour Saint-Pierre-et-Miquelon.
  - À défaut de commune, PILIQI lit le code postal entier : 97150 pour Saint-Martin, 97133 pour Saint-Barthélemy, 97500 pour Saint-Pierre-et-Miquelon.
  - Jamais les trois premiers chiffres : 97133 et 97150 commencent par 971, comme la Guadeloupe. Les lire ainsi donnerait de la TVA à 8,5 % à un établissement qui n'en a pas.
  - Dans l'interface Sirene, ces collectivités ont les codes 975 (Saint-Pierre-et-Miquelon), 977 (Saint-Barthélemy) et 978 (Saint-Martin), en tête du code de la commune. PILIQI compare toujours le code entier de la commune, jamais ce seul début.
- **Régime de TVA.** Il n'est demandé que pour vendre dans un établissement d'un territoire de la TVA : métropole, Corse, Guadeloupe, Martinique, La Réunion.
  - Un établissement des trois collectivités vend sans régime de TVA.
  - Une société dont aucun établissement n'est dans un territoire de la TVA n'en choisit pas. Ses réglages fiscaux le disent.
  - La même règle vaut pour la Guyane et Mayotte (voir « Conséquences »).
- **Ce qui ne s'applique pas** à un établissement des trois collectivités :
  - ni CA3, ni `TvaDeLaPeriode`, ni carte de la TVA, ni crédit de TVA pour ses ventes ;
  - ni facture électronique ni e-reporting de ses ventes.
- **Ce qui s'applique comme partout :**
  - la réception des factures électroniques, quand la société en reçoit ;
  - la caisse sécurisée et les clôtures (D1). PILIQI les garde partout : c'est plus simple et sans risque. L'obligation de L. 216-40 du CIBS suit la TVA et ne vaut pas dans ces collectivités, et PILIQI ne prétend pas qu'elle y vaut.
- **Mentions commerciales.** Le code de commerce s'y applique, y compris les mentions de facture de L. 441-9. PILIQI les imprime comme partout. Seules les mentions propres à la TVA changent : pas de numéro de TVA de la société, pas de mention d'exonération de TVA hors de celle ci-dessus.
- **Monnaie.** L'euro, seule monnaie de PILIQI.
  - Saint-Martin est une région ultrapériphérique de l'Union.
  - Saint-Barthélemy et Saint-Pierre-et-Miquelon gardent l'euro par accord monétaire avec l'Union.
  - L'IEDOM y émet l'euro.
- **Heure.**
  - Saint-Martin : `America/Marigot`, UTC−4, sans heure d'été.
  - Saint-Barthélemy : `America/St_Barthelemy`, UTC−4, sans heure d'été.
  - Saint-Pierre-et-Miquelon : `America/Miquelon`, UTC−3 en hiver, UTC−2 en été, aux dates de l'Amérique du Nord :
    - en 2026, le 8 mars à 2 h, l'heure passe à 3 h ;
    - en 2026, le 1er novembre à 2 h, l'heure revient à 1 h ;
    - en 2027, les 14 mars et 7 novembre.
  - C'est le seul territoire d'outre-mer de PILIQI qui change d'heure.
  - L'heure répétée y va de 01:00 à 01:59, le premier dimanche de novembre. L'heure sautée va de 02:00 à 02:59, le deuxième dimanche de mars. Minuit n'est jamais touché : la journée de caisse ne change pas.
- **Courrier de vérification.** La lettre recommandée en ligne de La Poste dessert Saint-Barthélemy et Saint-Martin, pas Saint-Pierre-et-Miquelon.
  - Pour un établissement de Saint-Pierre-et-Miquelon, PILIQI tente l'envoi par l'interface.
  - Si l'interface le refuse, la procédure de l'éditeur envoie la lettre recommandée au guichet, qui dessert l'outre-mer.
- **Ventes d'un autre territoire vers ces collectivités** (métropole, Corse ou un département d'outre-mer) :
  - Un bien expédié par l'établissement vers l'une d'elles est une exportation : « Exonération de TVA, art. L. 213-12 du CIBS ». L. 213-14 vise « la livraison de biens avec transport à destination d'un territoire tiers », et ces trois collectivités en sont.
  - La nature « export hors UE expédié par l'établissement » se renomme « export vers un territoire tiers expédié par l'établissement (hors de l'Union, Saint-Martin, Saint-Barthélemy, Saint-Pierre-et-Miquelon) ». « Hors UE » est faux pour Saint-Martin, qui est dans l'Union.
  - Une prestation à un professionnel établi dans l'une d'elles est hors du champ de la TVA française : « TVA non applicable, art. L. 211-92 du CIBS ». La nature se renomme de même : « prestation à un professionnel établi dans un territoire tiers ».
  - Le client professionnel prouve sa qualité par son SIREN, ou à Saint-Martin par son numéro d'identification de la taxe locale. Il n'a pas de numéro de TVA de l'Union.
  - Une prestation à un particulier reste à la TVA française, selon les règles d'aujourd'hui.
  - Ces ventes entrent dans l'e-reporting de l'établissement qui vend, comme tout export (catégories G et O d'aujourd'hui).
  - Ce qui est dû à l'arrivée n'est pas calculé par PILIQI et ne s'imprime pas :
    - à Saint-Martin, port franc, rien en général (la TGCA ne frappe pas l'importation) ;
    - à Saint-Barthélemy, le droit de quai (5 % en général) ;
    - à Saint-Pierre-et-Miquelon, les droits et taxes de douane.
    - Ils sont dus par l'importateur.
- **Ventes de ces collectivités vers un territoire de la TVA :**
  - Un bien vendu à un client de métropole ou d'un département d'outre-mer sort de la collectivité sans taxe locale : exonéré à Saint-Martin (D11-1), sans taxe ailleurs.
  - L'importateur paie à l'arrivée la TVA à l'importation, et l'octroi de mer dans un département d'outre-mer.
  - Un service taxé là où il se rend reste dans la collectivité : nuitée, repas, location de courte durée d'un véhicule, transport de personnes, entrée à une manifestation, travaux sur un bâtiment de l'île. Il se vend comme à tout client, même à un professionnel de métropole.
  - Seul un service de la règle générale à un professionnel (conseil, informatique, publicité, études…) a son lieu chez le client (L. 211-92), donc en France quand le client est établi dans un territoire de la TVA. Il prend une nature à part, « Prestation à un professionnel établi dans un territoire de la TVA », que l'établissement choisit.
    - Cette nature ne se propose jamais sur une ligne de nuitée, de restauration, de chantier ni de location de courte durée.
    - Si le siège de la société est hors d'un territoire de la TVA, la société n'est pas établie en France : le client autoliquide. Le document porte « Autoliquidation », sans TVA, comme une prestation à un professionnel de l'Union.
    - À Saint-Martin, cette nature pose aussi le motif de l'art. 252 : la ligne n'a pas de TGCA, et le document porte « service non utilisé à Saint-Martin » avec le nom et l'adresse du client (D11-1).
    - Si le siège est dans un territoire de la TVA, la société est établie en France et doit la TVA française sur ce service. L'établissement de la collectivité ne la facture pas. Quand cette nature est choisie, PILIQI refuse la vente avec : « Ce service est soumis à la TVA française, car le siège de la société est en France : il ne se facture pas depuis cet établissement. »
    - Le critère est le siège, imprimé sur chaque document. Il ne révèle donc aucun autre établissement.
- **Achats et charges d'un établissement de ces collectivités.**
  - Une taxe locale ou une TVA étrangère payée à un fournisseur n'est jamais déductible : elle fait partie du coût.
  - Un achat garde les montants que sa pièce écrit, avec le nom de leur taxe. Ils n'entrent jamais dans `TvaDeLaPeriode`.
  - Une charge d'un tel établissement n'a que des lignes « sans TVA », comme en Guyane et à Mayotte (`charges-et-tva.md`) : la TGCA ou la taxe que sa pièce écrit entre dans son montant.
- **Limites connues**, dites à la création de l'établissement :
  - la vente d'un bien livré droits acquittés dans un territoire de la TVA (le vendeur y devient importateur) ;
  - le service électronique, de télécommunication ou de radiodiffusion vendu à un particulier de France ;
  - les droits de douane, droits de quai et taxes d'importation ;
  - les déclarations des collectivités, que PILIQI prépare sans les transmettre.

**Textes**

- CIBS L. 112-2 : « Les territoires tiers s'entendent : 1° Des territoires qui ne sont pas compris dans le territoire douanier européen, y compris lorsqu'ils relèvent du territoire français ; 2° Des territoires, autres que ceux des collectivités régies par l'article 73 de la Constitution, qui sont exclus du champ d'application de la taxe sur la valeur ajoutée […], y compris le territoire de Saint-Martin. »
- CIBS L. 112-4 : les cinq territoires, « 1° Celui de la métropole ; 2° Celui constitué des territoires de la Guadeloupe et de la Martinique ; 3° Celui de la Guyane ; 4° Celui de La Réunion ; 5° Celui de Mayotte. »
- Édition consolidée du CIBS (livre I, 10/10/2026) : https://codes.droit.org/PDF/Code%20des%20impositions%20sur%20les%20biens%20et%20services.pdf
- CIBS L. 211-7 (JO, ordonnance n° 2026-671) : « Les articles L. 211-4 à L. 211-6 sont applicables lorsque l'opération est effectuée sur l'un des trois territoires mentionnés respectivement aux 1°, 2° et 4° de l'article L. 112-4. » https://www.legifrance.gouv.fr/jorf/article_jo/JORFARTI000054497520
- CIBS L. 213-12 : « Est exonérée : […] 2° La livraison de biens à l'exportation ». https://www.legifrance.gouv.fr/jorf/article_jo/JORFARTI000054498801
- CIBS L. 213-14 : l'exonération de la livraison à l'exportation s'applique à « la livraison de biens avec transport à destination d'un territoire tiers ». Quand le fournisseur n'organise pas le transport, il faut notamment que « le destinataire n'est pas établi sur le territoire de taxation ». https://www.legifrance.gouv.fr/jorf/article_jo/JORFARTI000054498803
- CIBS L. 211-92 (lu dans `LOIS-S10-S26.md`) : « Lorsque le destinataire est un assujetti, le lieu de la prestation de services est celui de l'établissement destinataire ».
- BOFiP BOI-TVA-DECLA-20-30-50-10 du 30/09/2026 :
  - § 180 : Guyane, Mayotte et les collectivités de l'article 74 de la Constitution (Saint-Barthélemy, Saint-Martin, Saint-Pierre-et-Miquelon) sont hors du territoire de la TVA. Les entreprises qui y sont établies ne relèvent pas du I de l'article 290 du CGI.
  - § 190 : ces collectivités sont des territoires d'exportation. Les ventes d'une entreprise établie en France vers elles relèvent du e-reporting.
  - https://bofip.impots.gouv.fr/bofip/13898-PGP.html
- FAQ DROM-COM de la DGFiP (version du 21/01/2026) :
  - une entreprise établie dans les COM est « hors champ de la réforme de la facturation électronique car la TVA n'y est pas applicable » ;
  - une entreprise de métropole qui vend à un client des COM fait le e-reporting (290-I) ;
  - le client de métropole d'un prestataire des COM fait le e-reporting d'acquisition.
  - https://www.impots.gouv.fr/sites/default/files/media/1_metier/2_professionnel/EV/2_gestion/290_facturation_electronique/faq_drom.pdf
  - Fiche DOM-COM de la réforme (septembre 2025) : https://www.impots.gouv.fr/sites/default/files/media/1_metier/2_professionnel/EV/2_gestion/290_facturation_electronique/fiches_reforme/fiche-domcom.pdf
- Répertoire Sirene, champ géographique : France métropolitaine, départements d'outre-mer, « Mayotte, Saint-Barthélemy, Saint-Martin et Saint-Pierre-et-Miquelon ». https://www.insee.fr/en/metadonnees/source/serie/s1020
- Avis de situation Sirene du 08/12/2026, deux exemples réels :
  - SIRET 812 635 886 00011, à Gustavia, 97133 Saint-Barthélemy ;
  - SIRET 229 750 013 00018, à 97500 Saint-Pierre.
- Codes des communes (code officiel géographique de l'INSEE) : 97701 et 97801 (https://www.insee.fr/fr/information/7929495) ; 97501 et 97502 (https://www.insee.fr/fr/statistiques/fichier/2119892/dep975.pdf).
- Code de commerce, L. 910-1 : les exclusions propres à Saint-Pierre-et-Miquelon ne touchent pas le livre IV, donc pas L. 441-9. https://french-business-law.com/rench-legislation-art/article-l910-1-of-the-french-commercial-code
- CGCT LO 6213-1 (Saint-Barthélemy) et LO 6313-1 (Saint-Martin) : les lois s'y appliquent de plein droit, hors des matières que la loi organique réserve à la collectivité. https://french-business-law.com/rench-legislation-art/article-lo6313-1-of-the-french-general-code-of-local-authorities
- Heure légale : décret n° 2017-292 du 6 mars 2017. L'heure légale y est le temps de référence moins 4 heures pour Saint-Barthélemy et Saint-Martin, moins 3 heures pour Saint-Pierre-et-Miquelon, avec l'heure d'été dans ce seul territoire. https://observatoiredeparis.psl.eu/l-heure-legale-francaise.html
- Base des fuseaux horaires (tzdata de la machine, contrôlée le 08/12/2026) : `America/Marigot` et `America/St_Barthelemy` à −4 h toute l'année ; `America/Miquelon` à −3 h et −2 h, changements du 08/03/2026 et du 01/11/2026.
- Lettre recommandée en ligne, destinations : https://aide.laposte.fr/kb/fr/la-lettre-recommandee-en-ligne-535074
- Douane, cas de Saint-Martin et de Saint-Barthélemy : https://www.douane.gouv.fr/fiche/cas-particuliers-de-lile-de-saint-martin-et-de-lile-de-saint-barthelemy
- Monnaie : décision 2011/433/UE (Saint-Barthélemy, https://eur-lex.europa.eu/eli/dec/2011/433/oj) ; décision 1999/95/CE (Saint-Pierre-et-Miquelon, https://eur-lex.europa.eu/eli/dec/1999/95/oj) ; rapports annuels de l'IEDOM, cités dans chaque point.

**Exemple chiffré**

- Une boutique de Lyon expédie à un client de Gustavia un article affiché 120,00 € TTC à 20 %.
  - TVA du prix : 12 000 × 20 ÷ 120 = 2 000, soit 20,00 €.
  - Le client paie 100,00 €, sans TVA, avec « Exonération de TVA, art. L. 213-12 du CIBS ».
  - Le droit de quai, 5 % de la valeur déclarée à l'arrivée (environ 5,00 € si elle est de 100,00 €), est payé par l'importateur à Gustavia. Il ne s'imprime pas.
- Une vente à 21:30 à Marigot le 31/12/2026 est à 01:30 UTC le 01/01/2027. Elle est du 31/12/2026 et entre dans la clôture de ce jour.
- À Saint-Pierre, le 01/11/2026, une vente à 01:30 (heure d'été) puis une autre à 01:30 (heure d'hiver) sont à 03:30 et 04:30 UTC. Le journal d'audit les distingue par « (heure d'été) » et « (heure d'hiver) ».

**Reste incertain**

- Les articles LO du CGCT ont été lus sur un site qui les reproduit, pas sur Légifrance.
- Le code de la commune est pris au code officiel géographique de l'INSEE. Les deux avis de situation lus n'impriment que le code postal et le nom de la commune. Le champ de l'interface Sirene se relit au lot du contrôle des établissements.
- Établissement d'une collectivité dans une société dont le siège est en métropole : aucun texte ne dit s'il fait le e-reporting de ses ventes. PILIQI ne les transmet pas, comme en Guyane. À revérifier auprès de la DGFiP ou de SUPER PDP au lot de la facture électronique, avant le premier établissement de ces territoires.
- Prestation d'un établissement d'une collectivité à un professionnel de France :
  - Le critère du siège suit le droit de l'Union : un assujetti dont le siège est dans l'État de la taxe y est établi.
  - Aucun texte français lu ne traite ce cas. PILIQI refuse plutôt que d'imprimer une autoliquidation qui pourrait être fausse.
- Lettre recommandée vers Saint-Pierre-et-Miquelon : l'interface de l'envoi recommandé n'a pas été essayée. La procédure de l'éditeur est la solution de repli.
- Preuve d'un bien expédié de métropole ou d'un département d'outre-mer vers Saint-Martin : l'île est dans le territoire douanier de l'Union, et beaucoup de marchandises arrivent par la partie néerlandaise. PILIQI accepte le MRN, le CN23 ou la référence du document de transport ; la forme exacte se relit avec la douane au lot des ventes hors de France.
- Seuils de la TVA (rythme de la CA3) : PILIQI n'y compte que les ventes des établissements d'un territoire de la TVA, puisque les autres ne sont pas des opérations situées en France. Cette lecture n'a pas été relue dans le texte ; le risque est faible, puisque PILIQI ne fait que prévenir et ne bloque rien.
- Les décisions monétaires de l'Union n'ont pas été relues dans cette session. L'usage de l'euro est attesté par l'IEDOM.

---

## 2. D11-1 · Saint-Martin

**Décision**

- **La taxe.** Saint-Martin a la taxe générale sur le chiffre d'affaires (TGCA). Elle frappe les livraisons de biens et les prestations de services faites à titre onéreux à Saint-Martin par un assujetti (CGIsm art. 250).
  - Il n'y a ni seuil ni franchise. Une entreprise déclare même un mois sans chiffre d'affaires.
  - L'hébergement et la location de véhicules sont des services soumis à la TGCA depuis le 01/04/2020. L'ancienne taxe de séjour et l'ancienne taxe sur les locations de voitures sont abrogées.
- **Taux** (art. 259), dans une liste datée, comme les taux de TVA :
  - 4 %, par défaut ;
  - 2 %, seulement pour les travaux de construction, de démolition, de reconstruction, de réhabilitation lourde, de rénovation ou de transformation qui accroissent le parc de logements abordables. La ligne porte la qualification du logement : LLTS, LLS, PLS, LLI, PSLA ou LES.
- **Calcul.** La TGCA se calcule exactement comme la TVA de PILIQI, sans exception :
  - depuis le TTC, ligne par ligne, une seule fois, à l'enregistrement ;
  - TGCA d'une ligne = TTC × taux ÷ (1 + taux), arrondie une fois au centime le plus proche, un demi-centime exact au centime supérieur ;
  - HT = TTC − TGCA ;
  - la TGCA de chaque taux est celle du TTC de ses lignes, l'écart se corrigeant d'un centime par ligne au plus ;
  - le PU HT enregistré a six décimales.
  - La loi ne fixe aucune méthode de calcul par ligne. La TGCA d'une ligne s'écarte de HT × taux d'un demi-centime au plus, comme la TVA.
- **Lignes sans taxe.** Une ligne ne se vend sans TGCA qu'avec son motif. Chaque motif a ses conditions et sa mention, imprimée sur la ligne :
  - **Expédition hors de Saint-Martin** (art. 254).
    - Le bien est expédié par l'établissement, ou sur son ordre, à un acquéreur établi hors de Saint-Martin.
    - Jamais vers la partie néerlandaise de l'île ni à un acquéreur qui y est établi : cette vente reste à 4 %.
    - Mention : « Exonération de TGCA, article 254 du CGI de Saint-Martin ».
    - Preuves notées sur la facture : le paiement (dans PILIQI), la référence du document de transport, puis celle du document de débarquement ou d'importation à destination.
    - La règle des preuves d'aujourd'hui s'applique : rappel à 30 jours, et sans preuve à 150 jours, avoir et nouvelle facture à 4 % au même prix TTC.
  - **Livraison à un assujetti pour son stock** (art. 251, I, 3°).
    - Facture seulement, jamais un ticket.
    - Le client a son numéro d'identification TGCA. Il s'engage, noté sur sa fiche avec la date, à comptabiliser ces biens dans ses stocks.
    - Jamais pour un bien destiné à ses immobilisations.
    - Mention : « stock », et « Non soumis à la TGCA, article 251, I, 3° du CGI de Saint-Martin ».
  - **Livraison d'un producteur à un assujetti** (art. 251, I, 2°).
    - Facture seulement.
    - Seulement pour un article fabriqué, transformé, extrait, cultivé ou pêché par l'établissement.
    - Le client a son numéro d'identification TGCA.
    - Mention : « producteur », et « Non soumis à la TGCA, article 251, I, 2° du CGI de Saint-Martin ».
  - **Première livraison après importation** (art. 251, I, 1°).
    - Seulement pour un bien que la société a fait entrer à Saint-Martin sans l'avoir acheté hors de Saint-Martin, par exemple son propre stock venu d'un de ses entrepôts.
    - Un bien acheté à un fournisseur hors de l'île a déjà été livré hors de Saint-Martin : sa revente est à 4 %. C'est le cas de presque toute la revente.
    - L'établissement confirme la condition sur la ligne.
    - Mention : « Non soumis à la TGCA, article 251, I, 1° du CGI de Saint-Martin (première livraison après importation) ».
  - **Service non utilisé à Saint-Martin** (art. 252, II).
    - Le preneur est hors de Saint-Martin, et le service n'y est pas utilisé.
    - Le document porte le nom et l'adresse du preneur et la mention « service non utilisé à Saint-Martin » (art. 264, II, 12°).
    - Une nuit d'hôtel, un repas, une location de voiture ou une réparation faite sur l'île sont utilisés à Saint-Martin : jamais ce motif.
    - La nature « Prestation à un professionnel établi dans un territoire de la TVA » (point 1) pose ce motif, et ajoute « Autoliquidation » quand le siège de la société est hors d'un territoire de la TVA.
  - **Exonération de l'article 253.** Le motif est choisi dans la liste de l'article, point par point. Mention : « Exonération de TGCA, article 253, I, 4° du CGI de Saint-Martin », avec le point de la ligne. Exemples :
    - transport par taxi, bus ou car (I, 1°) ;
    - soins remboursés par la sécurité sociale (I, 3°) ;
    - médicaments, hors parapharmacie (I, 4°) ;
    - pain (I, 10°) ;
    - enseignement et formation (I, 9°) ;
    - produits agricoles locaux en circuit court (I, 18°) ;
    - location soumise au droit de bail (II, 2°) ;
    - hébergement d'une personne qui réside à Saint-Martin plus de 90 jours dans l'année (II, 4°) ;
    - opérations bancaires et financières (III) ;
    - association à gestion désintéressée (253 bis).
  - Une ligne sans TGCA se paie au prix hors taxe, calculé depuis son TTC à 4 % de la même façon, comme une vente exonérée de TVA aujourd'hui.
- **Hébergement.**
  - Un établissement « Hébergement » de Saint-Martin n'a pas de taxe de séjour.
  - Ses nuitées sont à la TGCA de 4 %, sauf pour un client qui atteste résider à Saint-Martin plus de 90 jours dans l'année (art. 253, II, 4°).
  - Le mouillage d'un bateau de plaisance reste taxable quelle que soit la durée.
  - L'établissement tient l'état de ses clients et de la taxe (art. 264, VII) : c'est la liste de ses documents.
- **Documents.**
  - Tout document, ticket compris, montre par ligne le PU HT et le taux de TGCA, puis le total HT, la TGCA de chaque taux et le total TTC (modèle M6-b, colonne « TGCA » à la place de « TVA »).
  - Le ticket est la facture simplifiée de l'art. 264, II bis, permise pour un particulier qui paie sur-le-champ.
  - Chaque document porte le numéro d'identification TGCA de la société (art. 264, II, 2°).
  - La facture d'un client assujetti porte aussi son numéro (3°), et celle d'un client assujetti ou personne morale porte son nom et son adresse (1°).
  - Une facture d'acompte porte sa TGCA comme une facture.
  - L'avoir est un document qui modifie la facture : il porte les mêmes mentions (art. 264, I, 5).
  - Le numéro d'identification TGCA s'enregistre dans les réglages fiscaux de la société. Il est exigé avant la première vente d'un établissement de Saint-Martin, avec « Saisissez d'abord le numéro d'identification TGCA de la société dans ses paramètres fiscaux. »
  - La fiche d'un client porte un champ « N° d'identification TGCA ».
- **Facture par e-mail.**
  - Une facture transmise par voie électronique ne tient lieu d'original qu'avec l'accord du client et une signature électronique (art. 264, IV).
  - Tant que PILIQI ne signe pas ses PDF (la signature électronique est un service soumis à l'éditeur), la facture d'un établissement de Saint-Martin s'imprime et se remet, ou s'envoie par courrier, comme original.
  - Son PDF envoyé par e-mail porte « Copie ».
- **Date d'exigibilité.**
  - La TGCA est due à l'encaissement des acomptes et du prix, pour les biens comme pour les services (art. 257, 2).
  - L'assujetti peut opter, par écrit, pour les débits. L'option vaut pour toutes ses opérations, à partir du premier jour du mois qui suit. La renonciation suit la même règle.
  - PILIQI enregistre ce choix dans les réglages fiscaux de la société, avec sa date d'effet, en ajout seul. Les encaissements sont la valeur par défaut, puisque c'est la loi.
  - C'est une différence avec la TVA, où une vente de biens compte au mois de la vente. Au comptoir, rien ne change : le ticket est payé le jour même.
  - Pour une facture, la TGCA de chaque encaissement se calcule une fois, à son enregistrement, comme la TVA exigible d'un encaissement de services (`charges-et-tva.md`), biens compris :
    - pour chaque taux, TGCA de la facture à ce taux × encaissé ÷ TTC de la facture, arrondie une fois au centime le plus proche, un demi-centime au centime supérieur ;
    - l'encaissement qui solde la facture prend le reste ;
    - la base est la part du TTC encaissé à ce taux moins cette TGCA ;
    - un avoir rend la TGCA déjà comptée au prorata de ce qu'il annule de l'encaissé.
  - Sous l'option pour les débits, la TGCA compte au mois de la facture.
- **Rythme.**
  - Mensuel par défaut.
  - Trimestriel au choix de la société quand la TGCA de l'année est inférieure à 2 000 € (art. 263, 2).
  - L'« À faire » prévient le propriétaire quand la TGCA de l'année civile atteint 2 000 € au trimestriel. PILIQI ne change rien de lui-même.
  - Ce réglage est daté, en ajout seul.
- **État de la TGCA.**
  - C'est un état de la société, pour tous ses établissements de Saint-Martin, sur la page TVA, qui devient « TVA et TGCA » quand la société a un établissement de Saint-Martin. Il se montre aux mêmes personnes.
  - Il est fait par mois, ou par trimestre au trimestriel.
  - Il reprend les lignes du formulaire 46460 de la collectivité, depuis les montants enregistrés :
    - 01 : ventes, livraisons vers la partie néerlandaise comprises ;
    - 02 : prestations de services ;
    - 03 : dont hébergement de moins de 90 jours ;
    - 04 : dont location de véhicules ;
    - 05 : TGCA due ;
    - 06 : exportations (art. 254) ;
    - 07 : livraisons à des assujettis pour leur stock ou par un producteur (art. 251, I, 2° et 3°) ;
    - 08 : hébergement de résidents de plus de 90 jours ;
    - 09 : autres opérations exonérées ou non soumises (art. 251, I, 1°, 252 et 253) ;
    - 10 : total des opérations non taxables ;
    - 11 : chiffre d'affaires total.
  - Une ligne à part « Travaux de logements abordables, 2 % » s'ajoute, absente du formulaire de 2024.
  - L'information de l'art. 263, 5, b s'y ajoute aussi : achats et charges auprès de fournisseurs établis hors de Saint-Martin, montant hors taxe et taxe correspondante, tels que leurs pièces les écrivent.
  - Les lignes 03 et 04 viennent d'une case de la ligne vendue : nuitée d'un établissement « Hébergement », location d'un véhicule dans un établissement « Location ».
  - **Arrondi**, exception écrite à la règle de PILIQI :
    - chaque base et chaque taxe s'arrondit à l'euro le plus proche, une fois, depuis la somme en centimes des montants enregistrés (art. 258 : 0,50 € compte pour 1 €), comme la CA3 ;
    - la taxe due d'une ligne est la plus haute de deux sommes : la somme arrondie de la TGCA enregistrée, ou la base arrondie × le taux, arrondie de même ;
    - l'art. 258 liquide la taxe sur la base arrondie, et l'art. 260, 2 rend due toute TGCA écrite sur une facture ;
    - c'est, avec le relevé de la marge globale, la seule taxe que PILIQI calcule sur un total, et seulement dans l'état de la TGCA. L'état montre les deux montants côte à côte, avec une phrase qui dit pourquoi.
  - L'état se télécharge en PDF et en Excel, comme l'état des charges, avec la mention « document de travail ».
  - Son nom de fichier suit la règle de la collectivité : NIF_TGCA_AAAA_MM.
  - PILIQI ne le transmet pas. Depuis le 01/01/2026, la déclaration se dépose en PDF par e-mail au service des impôts de Saint-Martin, et la taxe se paie par virement, avant le 15 du mois suivant. L'aide de l'écran le dit.
- **Ce qui ne s'applique pas** :
  - ni CA3, ni TVA, ni facture électronique, ni e-reporting de ses ventes ;
  - ni la vente à distance dans l'Union ni la livraison intracommunautaire : Saint-Martin est hors du territoire de la TVA de l'Union. Une vente vers un autre pays de l'Union est une expédition hors de Saint-Martin.
- **Achats.**
  - La TGCA d'un achat ou d'une charge n'est jamais déductible : elle fait partie du coût.
  - Un fournisseur établi hors de Saint-Martin qui y rend un service utilisé sur l'île doit lui-même la TGCA. Il n'y a pas d'autoliquidation (art. 252, II, 1°, b).

**Textes**

- CGIsm à jour au 05/06/2026 : https://www.impots-saint-martin.fr/files/file/News/CGI_SM_au_05_06_2026.pdf
  - Art. 250 : opérations soumises ; hébergement et location de véhicules (délibération CT 25-01-2020).
  - Art. 251, I, 1° : « Ne sont soumises à la taxe : ni l'importation du bien à Saint-Martin faisant suite à sa livraison hors de Saint-Martin, ni, lorsque la livraison du bien n'a pas été effectuée hors de Saint-Martin, la première livraison du bien effectuée à Saint-Martin consécutive à son importation. »
  - Art. 251, I, 2° et 3° : livraisons à des assujettis par des producteurs, ou pour leur stock, « dûment justifiées par une facture » ; « Les livraisons de biens destinés à constituer des immobilisations de l'entreprise sont soumises à la taxe ».
  - Art. 252, II : lieu des services ; 3°, preuves d'un service non utilisé à Saint-Martin.
  - Art. 253 et 253 bis : exonérations, dont II, 4° : « Les prestations d'hébergement de personnes physiques qui résident à Saint-Martin plus de 90 jours dans l'année, sauf celles correspondant à l'usage d'un navire de plaisance soumis à redevance d'amarrage ».
  - Art. 254 : exonération des biens expédiés hors de Saint-Martin ; II, sauf vers la partie de l'île qui n'est pas la collectivité ; III, preuves.
  - Art. 255 et 256 : base.
  - Art. 257, 2 : « La taxe est exigible lors de l'encaissement des acomptes, du prix, ou, sur option de l'assujetti, d'après les débits. » 3 : option écrite, effet au premier jour du mois suivant.
  - Art. 258 : « Elle frappe les sommes imposables et l'ensemble des éléments servant à la liquidation de la taxe arrondis à l'euro le plus proche ; la fraction d'euro égale à 0,50 étant comptée pour 1. »
  - Art. 259 : « Le taux de la taxe générale sur le chiffre d'affaires est fixé à 4 %. » 2 % pour les logements abordables (délibération CT 34-02-2025 du 06/10/2025, en vigueur le 20/10/2025).
  - Art. 260, 2 : « Toute personne qui mentionne la taxe générale sur le chiffre d'affaires sur une facture est redevable de la taxe du seul fait de sa facturation. »
  - Art. 262 : déclaration d'existence, livre des opérations, IV, numéro individuel d'identification.
  - Art. 263 : déclaration mensuelle, trimestrielle sous 2 000 € de taxe annuelle, avant le 15 du mois suivant ; 5, ce qu'elle identifie.
  - Art. 264 : facture obligatoire ; II, mentions ; II bis, facture simplifiée ; IV, facture électronique signée.
- BOI TGCA du 30/11/2021 : https://www.impots-saint-martin.fr/files/file/BOI/BOI%20TGCA.pdf
- Formulaire 46460, déclaration de TGCA : https://www.impots-saint-martin.fr/files/file/Formulaires/2024%20-%20revenus%202023/46460%E2%80%A2COM%20SXM%20DGI%E2%80%A2De%CC%81claration%20TGCA.pdf
  - Lignes 01 à 11.
  - Notice : base et taxe arrondies à l'euro ; opérations déclarées au mois de leur paiement.
- Taux et tarifs 2025 (TGCA 4 %) : https://www.impots-saint-martin.fr/files/file/Formulaires/2024%20-%20revenus%202023/Taux%20et%20tarifs%20des%20impositions%20et%20taxes%20pour%202025.pdf
- Livret fiscal du créateur d'entreprise (29/09/2023) : déclaration même sans chiffre d'affaires. https://www.impots-saint-martin.fr/files/file/News/livret%20fiscal%20du%20createur%20d%20entreprise%2029-09-2023.pdf
- Communiqué de la collectivité du 16/12/2025, dépôt par e-mail et paiement par virement depuis le 01/01/2026, nommage NIF_nature_année_mois : https://www.com-saint-martin.fr/en/alertes/modalites-fiscalite-des-entreprises
- CGCT LO 6314-3, compétence fiscale de la collectivité : https://french-business-law.com/rench-legislation-art/article-lo6314-3-of-the-french-general-code-of-local-authorities
- IEDOM, rapport annuel 2024 de Saint-Martin : https://www.iedom.fr/IMG/pdf/ra_iedom_2024_ed._2025_-_saint-martin.pdf

**Exemple chiffré**

- **Ticket simple** : un article à 104,00 € TTC.
  - TGCA : 10 400 × 4 ÷ 104 = 400, soit 4,00 €.
  - HT : 100,00 €.
- **Arrondi** : un article à 9,99 € TTC.
  - TGCA : 999 × 4 ÷ 104 = 38,42, arrondi à 38, soit 0,38 €.
  - HT : 9,61 €.
  - PU HT enregistré : 9,605769 €.
- **Deux lignes** de 25,00 € TTC, deux articles différents.
  - Chaque ligne : 2 500 × 4 ÷ 104 = 96,15, arrondi à 96, soit 0,96 €. HT : 24,04 €.
  - TGCA du taux : 5 000 × 4 ÷ 104 = 192,31, arrondi à 192, soit 1,92 €. La somme des lignes (1,92 €) est égale : pas d'ajustement.
- **Ajustement** : trois articles différents à 0,39 € TTC.
  - Chaque ligne : 39 × 4 ÷ 104 = 1,5, demi-centime exact, arrondi à 2 centimes. Somme : 6 centimes.
  - TGCA du taux : 117 × 4 ÷ 104 = 4,5, arrondi à 5 centimes.
  - Un centime de trop : il se retire de la ligne dont la taxe arrondie dépasse le plus sa taxe exacte. Les trois sont à égalité (+0,5), et leur TTC aussi : c'est la première.
  - Résultat : 0,01 €, 0,02 € et 0,02 €, soit 0,05 € de TGCA, et 1,12 € HT.
- **Taux de 2 %** : travaux d'un logement social qualifié LLS, 10 200,00 € TTC.
  - TGCA : 1 020 000 × 2 ÷ 102 = 20 000, soit 200,00 €.
  - HT : 10 000,00 €.
- **Expédition hors de l'île** : un article affiché 104,00 € TTC, expédié à un client de Pointe-à-Pitre.
  - Le client paie 100,00 €, sans TGCA, avec « Exonération de TGCA, article 254 du CGI de Saint-Martin » et « TVA non applicable, article L. 211-7 du CIBS ».
  - À l'arrivée, l'importateur paie l'octroi de mer et la TVA de 8,5 % de la Guadeloupe.
  - Le même article vendu à un client de Philipsburg, dans la partie néerlandaise, reste à 104,00 €, dont 4,00 € de TGCA.
- **Encaissements** : une facture de travaux de 1 040,00 € TTC, TGCA 40,00 €, HT 1 000,00 €.
  - Acompte de 300,00 € en mars : TGCA 4 000 × 30 000 ÷ 104 000 = 1 153,85, arrondi à 1 154, soit 11,54 €. Base 288,46 €.
  - Solde de 740,00 € en avril : TGCA 40,00 − 11,54 = 28,46 € (le reste). Base 711,54 €.
  - La somme fait bien 40,00 € et 1 000,00 €.
- **État de mars**, avec ce seul encaissement :
  - Ligne 02 : base 288,46 €, arrondie à 288 €.
  - TGCA enregistrée 11,54 €, arrondie à 12 €. Base arrondie × 4 % = 11,52 €, arrondie à 12 €. Taxe due : 12 €.
- **État d'un kiosque** : 1 000 tickets d'un seul article à 0,39 € TTC dans le mois.
  - Chaque ticket : TGCA 0,02 €, HT 0,37 €.
  - TGCA enregistrée : 20,00 €. Base : 370,00 €.
  - Base × 4 % : 14,80 €, arrondie à 15 €.
  - Taxe due : 20 €, la plus haute. La TGCA écrite sur les tickets est due (art. 260, 2).

**Reste incertain**

- Le formulaire 46460 lu est l'édition de 2024. Il n'a pas de ligne à 2 %. PILIQI montre cette ligne à part ; l'aide dit de la reporter comme la collectivité l'indique.
- La ligne 07 du formulaire cite l'art. 251, I, 2° et décrit les livraisons pour la revente, qui relèvent du 3°. PILIQI y range les deux. Les services non utilisés à Saint-Martin et les premières livraisons après importation vont en ligne 09.
- La colonne « Taxe due » du formulaire semble attendre base × taux. Le choix de la plus haute des deux sommes est prudent : il ne déclare jamais moins que la TGCA facturée ni moins que la liquidation de l'art. 258.
- La première livraison après importation (art. 251, I, 1°) se lit ici au mot près. Le BOI ne donne pas d'exemple. PILIQI applique 4 % par défaut, et le motif ne se choisit qu'avec la confirmation de l'établissement. Une TGCA facturée à tort est due (art. 260, 2), mais le client l'a payée ; une TGCA oubliée reste due et se paie sur la marge de la société.
- Les preuves d'une expédition hors de Saint-Martin : Saint-Martin est dans le territoire douanier de l'Union, il n'y a donc pas toujours de déclaration d'export ni de MRN. PILIQI note les références du document de transport et du document de débarquement. Leur forme exacte se relit avec la douane au lot des ventes hors de France.
- La signature électronique de l'art. 264, IV renvoie à l'article 96 F de l'annexe II au CGI de l'État dans sa rédaction de l'entrée en vigueur de la TGCA, non relue. D'ici là, l'original est la facture papier, et PILIQI garde le double en PDF. Que ce double numérique suffise n'est pas écrit.
- La créance irrécouvrable sous l'option pour les débits (art. 257, 3) n'est pas modélisée. Elle se traite hors de PILIQI.
- Le nom du fichier pour un trimestre (mois de fin du trimestre) n'est écrit nulle part.
- Le paiement de la taxe par les intermédiaires de locations saisonnières (art. 260, 1 et 263, 1) n'est pas modélisé. Une conciergerie qui déclare pour ses loueurs le fait hors de PILIQI.

---

## 3. D11-2 · Saint-Barthélemy

**Décision**

- **Aucune taxe sur les ventes.** Le code des contributions de Saint-Barthélemy n'a ni TVA ni taxe sur le chiffre d'affaires.
  - Les documents n'ont aucune ligne de taxe.
  - Ils portent « TVA non applicable, article L. 211-7 du CIBS ».
- **Ce que la collectivité perçoit d'autre**, hors de PILIQI :
  - la contribution forfaitaire annuelle des entreprises (CFAE), due avant le 31 mars : une charge de la société ;
  - le droit de quai sur les importations, à 5 % en général : un coût d'achat, payé par l'importateur ;
  - les taxes sur les carburants, sur l'électricité (10 % de la facture HT, perçue par le fournisseur) et sur les débits de boissons : des charges.
- **Taxe de séjour**, dans un établissement « Hébergement », nouveau mode à côté de celui de D5 :
  - Une ligne « Taxe de séjour (5 %) » à part, hors chiffre d'affaires, comme en D5.
  - Base : le prix des nuitées du document, hors prestations annexes (petit-déjeuner, repas, transfert), quel que soit le nombre de personnes.
  - Calcul : somme en centimes des lignes de nuitées × 5 ÷ 100, arrondie une fois au centime le plus proche, un demi-centime au centime supérieur. Une ligne par document.
  - Exonérés, par une case du document :
    - le locataire titulaire d'un contrat de travail saisonnier sur l'île ;
    - le titulaire d'un contrat de location de plus de six mois.
  - Acompte : avec des arrhes ou des acomptes, la taxe est exigible « lors du paiement de la prestation ». La facture d'acompte n'a donc pas de taxe de séjour. La facture du séjour la porte sur toutes ses nuitées.
  - Le document d'hébergement porte la date d'arrivée et la date de départ.
  - L'état de la taxe de séjour se fait par mois. La taxe d'un document compte au mois de sa date d'arrivée, le plus tôt possible : PILIQI ne déclare jamais en retard.
  - L'état se déclare dans les 15 jours qui suivent le mois du séjour, sur l'outil en ligne de la collectivité, et se paie au plus tard le dernier jour du mois de la déclaration. À la régie, la déclaration et le paiement se font avant la fin du mois qui suit.
  - PILIQI suit le reversement, comme en D5. Il ne transmet rien.
  - Le numéro d'enregistrement à 13 chiffres d'un meublé de tourisme ou d'une chambre d'hôtes se note sur l'établissement et s'imprime sur ses documents.
  - Si une plateforme numérique collecte la taxe pour une réservation, l'établissement coche « Taxe collectée par la plateforme » sur le document : pas de ligne, et la réservation n'entre pas dans l'état.
- **Ce qui ne s'applique pas** : ni CA3, ni facture électronique, ni e-reporting de ses ventes.
- **Mentions.** Celles du code de commerce, comme partout. Le code des contributions n'en ajoute aucune.

**Textes**

- Code des contributions de Saint-Barthélemy, version consolidée : https://www.comstbarth.fr/in/rest/annotationSVC/Attachment/attach_cmsUpload_a687c0be-3095-4dfc-8921-f4a19be57d68
  - Art. 7 à 12 : CFAE.
  - Art. 13 : droit de quai.
  - Art. 119 à 122 : débits de boissons, carburants, électricité.
  - Art. 123 : « Il est institué une taxe de séjour applicable aux personnes hébergées à titre onéreux qui séjournent sur le territoire la collectivité. Sont exonérés de la taxe de séjour les locataires titulaires d'un contrat de travail saisonnier employés sur le territoire de la collectivité ainsi que les personnes titulaires d'un contrat de location d'une durée supérieure à six mois. »
  - Art. 124 : « La taxe est assise sur le prix au réel facturé des nuitées, hors prestations annexes, notamment de restauration, quels que soient le nombre de personnes hébergées, la nature et la catégorie d'hébergement. Le taux de la taxe de séjour est fixé à 5%. Lorsqu'il y a versement d'arrhes ou d'acomptes de la part du client, la taxe est exigible lors du paiement de la prestation par ce dernier. » La plateforme numérique « peut être le collecteur de la taxe ».
  - Art. 124 bis : déclaration préalable et numéro d'enregistrement à 13 chiffres.
- Révision du code par la délibération n° 2024-038 CT du 26/09/2024, art. 125 : déclaration dans les 15 jours suivant le mois du séjour, paiement au plus tard le dernier jour du mois de la déclaration, ou à la régie avant la fin du mois suivant ; conversion des autres monnaies au taux de chancellerie. https://actes.eservices-comstbarth.fr/PJ/Deliberation%20CT/Deliberation%20CT_2024/2024_038ct_annexe.pdf
- IEDOM, rapport annuel 2024 de Saint-Barthélemy (édition 2025) : droit de quai de 5 %, taxe de séjour de 5 %, absence de TVA. https://www.iedom.fr/IMG/pdf/ra_iedom_2024_ed._2025_-_saint-barthelemy.pdf
- CGCT LO 6214-3, compétence fiscale de la collectivité : https://french-business-law.com/rench-legislation-art/article-lo6214-3-of-the-french-general-code-of-local-authorities

**Exemple chiffré**

- **Boutique** : un article à 80,00 €. Total 80,00 €, sans taxe, avec « TVA non applicable, article L. 211-7 du CIBS ».
- **Hôtel** : trois nuits à 450,00 € et trois petits-déjeuners pour deux personnes à 25,00 €.
  - Nuitées : 1 350,00 €.
  - Taxe de séjour : 135 000 × 5 ÷ 100 = 6 750, soit 67,50 €.
  - Petits-déjeuners : 150,00 €, hors de la base.
  - Total : 1 567,50 €, dont 67,50 € collectés pour la collectivité.
- **Arrondi** : deux nuits à 333,33 €, soit 666,66 €.
  - Taxe : 66 666 × 5 ÷ 100 = 3 333,3, arrondi à 3 333, soit 33,33 €.
- **Demi-centime** : nuitées de 100,10 €.
  - Taxe : 10 010 × 5 ÷ 100 = 500,5, arrondi à 501, soit 5,01 €.
- **Acompte** : une villa à 4 000,00 € les huit nuits, du 28/03 au 05/04, avec un acompte de 1 200,00 € en janvier.
  - Facture d'acompte : 1 200,00 €, sans taxe de séjour.
  - Facture du séjour : 4 000,00 € de nuitées et 200,00 € de taxe de séjour, total 4 200,00 €, moins l'acompte : 3 000,00 € à payer.
  - Les 200,00 € entrent dans l'état de mars, mois de l'arrivée.

**Reste incertain**

- Les délibérations postérieures à la révision de 2024 n'ont pas été recherchées. Le taux de 5 % se relit au lot qui code la taxe de séjour.
- La taxe d'un séjour à cheval sur deux mois compte au mois de l'arrivée : la loi parle du « mois du séjour concerné », sans régler ce cas. Ce choix est prudent.
- L'article 124 ne dit pas comment arrondir. PILIQI arrondit une fois par document.
- Le contenu exact du formulaire de déclaration, arrêté par le conseil exécutif, n'a pas été lu. L'état de PILIQI donne le nombre de nuitées, le prix des nuitées et la taxe, par mois.

---

## 4. D11-3 · Saint-Pierre-et-Miquelon

**Décision**

- **Aucune taxe sur les ventes.** L'archipel n'a pas de contribution indirecte comme la TVA. La taxe sur les spectacles est abrogée depuis 2013.
  - Les documents n'ont aucune ligne de taxe.
  - Ils portent « TVA non applicable, article L. 211-7 du CIBS ».
- **Ce que la collectivité perçoit d'autre**, hors de PILIQI :
  - les droits et taxes perçus par la douane à l'importation : droit de douane, taxe spéciale, droit de consommation, droit d'entrée, droit de débarquement, taxes sur les carburants. Ce sont des coûts d'achat, payés par l'importateur ;
  - la patente annuelle : une charge.
- **Factures.** Le code local des impôts oblige l'entreprise au régime micro à tenir un livre des recettes et des achats et à délivrer des factures. Le code de commerce s'applique à toutes. PILIQI fait comme partout.
- **Taxe de séjour**, dans un établissement « Hébergement », même mode qu'à Saint-Barthélemy :
  - Une ligne « Taxe de séjour (5 %) » à part, hors chiffre d'affaires.
  - Base : le prix du séjour, hors prestations annexes, quel que soit le nombre de personnes.
  - Calcul : somme en centimes des lignes de nuitées × 5 ÷ 100, arrondie une fois au centime le plus proche, un demi-centime au centime supérieur. Une ligne par document.
  - Exonérée, par une case du document : la personne domiciliée dans l'archipel. La taxe ne vise que les personnes « sans y être domiciliées ».
  - Acompte : même règle qu'à Saint-Barthélemy. La taxe est exigible au paiement de la prestation, pas sur l'acompte.
  - Plateforme numérique : quand la location passe par une plateforme, c'est elle qui collecte. L'établissement coche « Taxe collectée par la plateforme » : pas de ligne, et le séjour n'entre pas dans l'état.
  - Le numéro d'enregistrement à 13 chiffres d'un meublé de tourisme ou d'une chambre d'hôtes se note sur l'établissement.
  - L'état mensuel donne les nuitées de chaque mois, comptées nuit par nuit, et la taxe de chaque document au mois de son arrivée.
  - Il se déclare avant le 15 du mois suivant, sur le site de la collectivité.
  - Le paiement suit l'état récapitulatif envoyé par la collectivité : avant le 31 mai pour janvier à avril, avant le 30 septembre pour mai à août, avant le 31 janvier pour septembre à décembre.
  - PILIQI suit le reversement par période de quatre mois. Il ne transmet rien.
- **Heure d'été.** L'archipel change d'heure (voir « Ce qui vaut pour les trois »). Les tests sous faketime y passent aux deux changements.
- **Courrier.** La vérification par lettre recommandée passe par la procédure de l'éditeur si l'interface refuse le code postal 97500.
- **Ce qui ne s'applique pas** : ni CA3, ni facture électronique, ni e-reporting de ses ventes.

**Textes**

- Délibération n° 317/2022 du conseil territorial du 20/12/2022, taxe de séjour : https://www.jo-spm.fr/doc_jo/DELIB2022-0317.pdf
  - Art. 1 : taxe « applicable aux personnes hébergées à titre onéreux qui séjournent sur le territoire de la collectivité sans y être domiciliées », depuis le 01/01/2023.
  - Art. 2 : « La taxe est assise sur le prix au réel facturé du séjour, hors prestations annexes, notamment de restauration, quels que soient le nombre de personnes hébergées, la nature et la catégorie d'hébergement. Le taux de la taxe de séjour est fixé à 5%. Lorsqu'il y a versement d'arrhes ou d'acomptes de la part du client, la taxe est exigible lors du paiement de la prestation par ce dernier. » ; « Lorsque la location est effectuée par le biais d'un intermédiaire numérique, celui-ci est le collecteur de la taxe. »
  - Art. 3 : déclaration préalable, numéro à 13 chiffres.
  - Art. 4 : déclaration mensuelle des nuitées « avant le 15 pour les séjours du mois précédent » sur https://spm.taxesejour.fr ; paiement aux 31 mai, 30 septembre et 31 janvier.
- Code local des impôts, republié par la délibération n° 322/2015 : https://jo-spm.fr/doc_jo/DELIB2015-0322.pdf
  - Art. 28 : seuils du régime micro (80 000 € et 38 000 €).
  - Art. 30 : « Les entreprises assujetties au régime micro sont astreintes à tenir un livre de recettes et d'achats et délivrer des factures à leurs clients. »
- IEDOM, rapport annuel 2024 de Saint-Pierre-et-Miquelon : « l'absence de contribution indirecte telle que la TVA » ; territoire hors du territoire douanier de l'Union ; taxes douanières ; taxe de séjour de 5 % ; patente. https://www.iedom.fr/IMG/pdf/ra_spm_2024.pdf
- Code de commerce, livre IX, dispositions propres à Saint-Pierre-et-Miquelon : https://french-business-law.com/french-legislation/legiscta000006113783-legiscta000006133282-title-i-provisions-specific-to-saint-pierre-and-miquelon

**Exemple chiffré**

- **Boutique** : un article à 45,00 €. Total 45,00 €, sans taxe, avec « TVA non applicable, article L. 211-7 du CIBS ».
- **Gîte** : deux nuits à 95,00 €, soit 190,00 €, avec un acompte de 50,00 € versé avant.
  - Facture d'acompte : 50,00 €, sans taxe de séjour.
  - Taxe de séjour : 19 000 × 5 ÷ 100 = 950, soit 9,50 €.
  - Facture du séjour : 199,50 €, moins l'acompte : 149,50 € à payer.
- **Client domicilié à Miquelon** : mêmes nuits, pas de taxe de séjour, 190,00 €.
- **Heure** : un séjour qui se termine le 01/11/2026 avec un paiement à 01:15 (heure d'hiver). Il est du 01/11/2026 et entre dans la clôture de ce jour.

**Reste incertain**

- Les délibérations postérieures à 2022 sur la taxe de séjour n'ont pas été recherchées. Le taux se relit au lot qui la code.
- Le texte ne dit pas comment arrondir. PILIQI arrondit une fois par document.
- La taxe d'un séjour à cheval sur deux mois compte au mois de l'arrivée, par prudence. Les nuitées, elles, se comptent nuit par nuit.
- L'envoi recommandé vers 97500 par l'interface n'a pas été essayé.

---

## 5. Tableau récapitulatif

| Point | Saint-Martin | Saint-Barthélemy | Saint-Pierre-et-Miquelon |
|---|---|---|---|
| Statut pour le CIBS | Territoire tiers (L. 112-2, 2°), dans l'Union | Territoire tiers (L. 112-2, 1°) | Territoire tiers (L. 112-2, 1°) |
| Sirene, SIREN et SIRET | Oui | Oui | Oui |
| Commune, code postal | 97801, 97150 | 97701, 97133 | 97501 et 97502, 97500 |
| Taxe sur les ventes | TGCA, 4 % ; 2 % logements abordables | Aucune | Aucune |
| Calcul | Comme la TVA, depuis le TTC, ligne par ligne, une fois | Sans objet | Sans objet |
| Mention de TVA | « TVA non applicable, article L. 211-7 du CIBS » | La même | La même |
| Mentions locales | NIF TGCA, PU HT et taux, « stock », « producteur », « service non utilisé à Saint-Martin », article du CGIsm de chaque exonération | Aucune | Aucune |
| Exigibilité | À l'encaissement, ou aux débits sur option datée | Sans objet | Sans objet |
| État dans PILIQI | État de la TGCA, lignes du formulaire 46460, mensuel ou trimestriel | État de la taxe de séjour, mensuel | État de la taxe de séjour, mensuel, paiement par quatre mois |
| Transmission | Aucune (dépôt par e-mail par la société) | Aucune (outil en ligne de la collectivité) | Aucune (site de la collectivité) |
| Taxe de séjour | Non (hébergement à la TGCA) | 5 % des nuitées, une ligne par document | 5 % du séjour, une ligne par document |
| CA3, `TvaDeLaPeriode` | Non | Non | Non |
| Facture électronique, e-reporting de ses ventes | Non | Non | Non |
| Réception des factures électroniques | Comme tous, sans inscription obligée à l'annuaire si aucun établissement de la société n'est dans un territoire de la TVA | Pareil | Pareil |
| Caisse sécurisée et clôtures | Oui (D1), sans obligation légale | Oui (D1), sans obligation légale | Oui (D1), sans obligation légale |
| Régime de TVA demandé | Non (NIF TGCA demandé) | Non | Non |
| Monnaie | Euro | Euro | Euro |
| Fuseau | `America/Marigot`, UTC−4, sans heure d'été | `America/St_Barthelemy`, UTC−4, sans heure d'été | `America/Miquelon`, UTC−3, UTC−2 en été |
| Vente depuis la métropole ou un DOM | Bien : export, L. 213-12 ; service B2B : L. 211-92 | Pareil | Pareil |
| Ce qu'on paie à l'arrivée | Rien en général (port franc) | Droit de quai, 5 % en général | Droits et taxes de douane |
| Lettre recommandée en ligne | Oui | Oui | Non : procédure de l'éditeur |

---

## 6. Règle proposée pour `prix-et-tva.md`

Dans la puce « Guyane et Mayotte (décision du 08/12/2026) », supprimer la dernière phrase (« Saint-Martin, Saint-Barthélemy et Saint-Pierre-et-Miquelon restent hors de PILIQI : la création d'un établissement de leurs communes est refusée, avec cette raison. »). Ajouter juste après cette puce, au même niveau :

```markdown
    - Saint-Martin, Saint-Barthélemy et Saint-Pierre-et-Miquelon (décision du 08/12/2026) : la TVA n'y existe pas (CIBS L. 112-2, L. 112-4 et L. 211-7) ; leurs établissements entrent dans PILIQI.
      - Le territoire se lit au code de la commune au répertoire Sirene (97801 Saint-Martin, 97701 Saint-Barthélemy, 97501 et 97502 Saint-Pierre-et-Miquelon), à défaut au code postal entier (97150, 97133, 97500), jamais à ses trois premiers chiffres.
      - Pour les trois : aucune ligne de TVA, la mention « TVA non applicable, article L. 211-7 du CIBS », aucun régime de TVA demandé, ni CA3, ni `TvaDeLaPeriode`, ni facture électronique ni e-reporting de leurs ventes ; caisse sécurisée et clôtures comme partout ; une taxe locale ou étrangère payée à un fournisseur n'est jamais déductible.
      - Saint-Martin : chaque ligne porte la taxe générale sur le chiffre d'affaires (TGCA), calculée comme la TVA : depuis le TTC, ligne par ligne, une fois, en centimes, un demi-centime au centime supérieur, avec le même centime d'ajustement par taux.
        - Taux, dans une liste datée : 4 % par défaut ; 2 % seulement pour des travaux de logements abordables, avec la qualification du logement.
        - Une ligne ne se vend sans TGCA qu'avec son motif et sa mention : expédition hors de Saint-Martin, jamais vers la partie néerlandaise (art. 254) ; livraison à un assujetti pour son stock (« stock ») ou par un producteur (« producteur »), sur facture, avec le numéro d'identification TGCA du client (art. 251, I, 2° et 3°) ; première livraison après importation d'un bien que la société n'a pas acheté hors de Saint-Martin, confirmée (art. 251, I, 1°) ; « service non utilisé à Saint-Martin », avec le nom et l'adresse du preneur (art. 252) ; exonération de l'art. 253, point par point.
        - Tout document, ticket compris, montre le PU HT et le taux de chaque ligne, le total HT et la TGCA de chaque taux, et le numéro d'identification TGCA de la société, exigé avant la première vente.
        - La TGCA est due à l'encaissement, biens compris, sauf option pour les débits, datée, prise le premier jour du mois suivant ; la TGCA de chaque encaissement se calcule une fois, comme la TVA exigible d'un encaissement de services.
        - L'« État de la TGCA » de la société, mensuel, ou trimestriel au choix quand la TGCA de l'année est inférieure à 2 000 €, reprend les lignes du formulaire de la collectivité ; chaque base et chaque taxe s'arrondit une fois à l'euro depuis la somme en centimes, et la taxe due d'une ligne est la plus haute de cette somme arrondie et de sa base arrondie × son taux (art. 258 et 260, 2) ; document de travail en PDF et en Excel, jamais transmis.
        - L'hébergement y est à la TGCA, sans taxe de séjour, sauf pour un client qui réside à Saint-Martin plus de 90 jours dans l'année (art. 253, II, 4°).
      - Saint-Barthélemy et Saint-Pierre-et-Miquelon : aucune taxe sur les ventes ; un établissement « Hébergement » ajoute à la facture du séjour, jamais à un acompte, une ligne « Taxe de séjour (5 %) » hors chiffre d'affaires : le prix des nuitées du document, hors prestations annexes, × 5 %, arrondi une fois au centime, un demi-centime au centime supérieur.
        - Exonérés : à Saint-Barthélemy, le salarié saisonnier employé sur l'île et la location de plus de six mois ; à Saint-Pierre-et-Miquelon, la personne domiciliée dans l'archipel ; rien n'est collecté quand une plateforme numérique collecte.
        - PILIQI établit l'état du mois, la taxe d'un document comptant au mois de l'arrivée, et suit le reversement, sans rien transmettre.
      - Un bien expédié vers ces collectivités par un établissement d'un territoire de la TVA est une exportation (« Exonération de TVA, art. L. 213-12 du CIBS ») ; une prestation à un professionnel qui y est établi est hors du champ (« TVA non applicable, art. L. 211-92 du CIBS »).
      - Un établissement de ces collectivités vend comme à tout client un service taxé là où il se rend (nuitée, repas, location de courte durée, transport de personnes, travaux sur l'île) ; seul un service de la règle générale à un professionnel établi dans un territoire de la TVA prend la nature « Prestation à un professionnel établi dans un territoire de la TVA », jamais proposée sur ces lignes.
        - Elle porte « Autoliquidation », sans TVA, et à Saint-Martin, sans TGCA, « service non utilisé à Saint-Martin » avec le nom et l'adresse du client, quand le siège de la société est hors d'un territoire de la TVA.
        - Quand le siège est dans un territoire de la TVA, elle est refusée, avec « Ce service est soumis à la TVA française, car le siège de la société est en France : il ne se facture pas depuis cet établissement. »
```

---

## 7. Conséquences dans les autres règles, la maquette et la base

Elles s'écrivent avec la décision, dans le même envoi.

- **`CLAUDE.md`, rappels qui valent partout.**
  - Le rappel « ni tant que son régime de TVA n'est pas choisi » devient : « ni, dans un établissement d'un territoire de la TVA, tant que le régime de TVA de la société n'est pas choisi ».
  - Le rappel des montants et de la TVA ligne par ligne vaut aussi pour la TGCA.
- **`societe-et-etablissements.md`.**
  - « Territoires » : remplacer « voir `prix-et-tva.md` » par l'entrée des trois collectivités, et lister leurs codes de commune et leurs codes postaux à la règle qui fixe le territoire au premier contrôle (« à défaut à son code postal » : le code postal entier).
  - « Régime de TVA obligatoire » : il ne bloque que les opérations des établissements d'un territoire de la TVA. La même règle s'étend à la Guyane et à Mayotte, que D11 n'avait pas réglée : une société de Cayenne n'a pas de régime de TVA à choisir. À valider par l'éditeur.
  - Réglages fiscaux : numéro d'identification TGCA, exigibilité (encaissements ou débits, datée), rythme de l'état de la TGCA (daté).
  - Limites connues : ajouter celles du point 1.
  - Un déménagement vers ou depuis une collectivité passe par un nouvel établissement, comme tout changement de territoire.
- **`charges-et-tva.md`.**
  - `TvaDeLaPeriode`, la CA3, le report du crédit et les cartes de la TVA ne comptent jamais un établissement des trois collectivités, ni de Guyane ou de Mayotte.
  - Les seuils du rythme de la CA3 comptent les seules ventes des établissements d'un territoire de la TVA.
  - La page « TVA » devient « TVA et TGCA » quand la société a un établissement de Saint-Martin.
  - La règle déjà écrite pour la Guyane et Mayotte, des lignes seulement « sans TVA », s'étend aux établissements des trois collectivités : la TGCA ou la taxe que la pièce écrit entre dans le montant de la charge, jamais dans une TVA déductible.
- **`documents-de-vente.md`.**
  - Mentions : celles du point 1 et de D11-1.
  - Modèle M6-b pour tout document de Saint-Martin, ticket compris, colonne « TGCA ».
  - Original papier et PDF « Copie » à Saint-Martin.
  - Natures renommées : « export vers un territoire tiers » et « prestation à un professionnel établi dans un territoire tiers ».
  - Les natures propres à la TVA (livraison intracommunautaire, vente à distance dans l'Union, autoliquidation de l'Union, sous-traitance en autoliquidation) ne se proposent pas dans un établissement des collectivités.
- **`prix-et-tva.md`, « Preuves d'export et de livraison ».** Pour Saint-Martin, la preuve de sortie est le MRN, le CN23 ou la référence du document de transport, puisqu'il n'y a pas toujours de déclaration d'export. La règle des 150 jours s'applique de même.
- **`facture-electronique.md`.**
  - Les ventes d'un établissement des trois collectivités ne se transmettent pas, comme celles de Guyane et de Mayotte.
  - Les ventes d'un établissement d'un territoire de la TVA vers elles entrent dans l'e-reporting en G (biens) ou en O (services B2B).
  - Une société dont aucun établissement n'est dans un territoire de la TVA ne s'inscrit pas à l'annuaire comme destinataire obligé.
- **`caisse-et-clotures.md`.**
  - La clôture d'un établissement de Saint-Martin montre ses totaux par taux de TGCA.
  - Celle d'un établissement « Hébergement » de Saint-Barthélemy ou de Saint-Pierre-et-Miquelon montre à part la taxe de séjour.
  - Aucune n'a d'aperçu de l'e-reporting.
- **`outillage.md`.**
  - Territoires acceptés : ajouter les fuseaux `America/Marigot`, `America/St_Barthelemy` et `America/Miquelon`, ainsi que la Guyane (`America/Cayenne`) et Mayotte (`Indian/Mayotte`) si ce n'est pas déjà fait.
  - « Heure répétée » : ajouter Saint-Pierre-et-Miquelon (de 01:00 à 01:59 le premier dimanche de novembre).
  - Tests sous faketime : ajouter les deux changements d'heure de Saint-Pierre-et-Miquelon.
- **`emails-audit-fichiers.md`.** Le téléchargement de l'état de la TGCA et des états de la taxe de séjour s'inscrit au journal d'audit, comme l'état des charges.
- **Base de données** (`cahier/2-base-de-donnees.md`).
  - Territoires : trois de plus, avec leur fuseau et leur taxe.
  - Taux datés de la TGCA.
  - Réglages fiscaux datés de la société : NIF TGCA, exigibilité, rythme ; en ajout seul, `BelongsToSociete`.
  - Clients : numéro d'identification TGCA et engagement « stock » daté (`BelongsToEtablissement`).
  - Lignes de vente : motif de non-taxation et sa référence, qualification du logement à 2 %, cases « hébergement » et « location de véhicule ».
  - TGCA de chaque encaissement, gardée comme la TVA exigible des services (clé composée vers la facture et l'encaissement de l'établissement).
  - Documents d'hébergement : dates d'arrivée et de départ, exonération de la taxe de séjour, « collectée par la plateforme ».
  - Établissement : numéro d'enregistrement d'hébergeur à 13 chiffres.
  - `app:verifier-isolation` couvre chaque table nouvelle.
- **Maquette.**
  - Un établissement de Marigot (boutique et location de voitures), un hôtel de Gustavia et un gîte de Saint-Pierre, avec leurs données fictives.
  - Leur page « TVA et TGCA » et leurs états.
  - Les cas chiffrés de ce document, dans le fichier des cas de référence.
- **Plan de construction.** Le lot des territoires, celui de la taxe de séjour et celui des ventes hors de France reprennent ces points. Le lot de la facture électronique revérifie la transmission des établissements hors du territoire de la TVA.

---

## 8. Sources lues

- CIBS, livre I, édition consolidée au 10/10/2026 (codes.droit.org) : L. 112-2 à L. 112-5.
- Ordonnance n° 2026-671 du 27/07/2026, JO : L. 211-7, L. 213-12, L. 213-14.
- BOFiP BOI-TVA-DECLA-20-30-50-10 du 30/09/2026, § 180 et 190.
- DGFiP, FAQ DROM-COM de la facturation électronique (21/01/2026) et fiche DOM-COM (septembre 2025).
- INSEE : champ du répertoire Sirene (s1020) ; code officiel géographique (97701, 97801, 97501, 97502) ; avis de situation des SIRET 812 635 886 00011 et 229 750 013 00018, lus le 08/12/2026.
- La Poste : destinations de la lettre recommandée en ligne.
- Douane : cas particuliers de Saint-Martin et de Saint-Barthélemy.
- Saint-Martin :
  - CGIsm à jour au 05/06/2026, art. 250 à 265 ;
  - BOI TGCA du 30/11/2021 ;
  - formulaire 46460 et sa notice ;
  - taux et tarifs 2025 ;
  - livret fiscal du créateur d'entreprise ;
  - communiqués de la collectivité du 16/12/2025 et du 29/07/2026 ;
  - IEDOM, rapport annuel 2024.
- Saint-Barthélemy :
  - code des contributions, version consolidée ;
  - annexe de la délibération n° 2024-038 CT ;
  - IEDOM, rapport annuel 2024.
- Saint-Pierre-et-Miquelon :
  - délibération n° 317/2022 ;
  - code local des impôts (délibération n° 322/2015) ;
  - IEDOM, rapport annuel 2024.
- Code de commerce L. 910-1 et livre IX ; CGCT LO 6213-1, LO 6214-3, LO 6313-1, LO 6314-3 (reproduits sur french-business-law.com).
- Heure légale : Observatoire de Paris, décret n° 2017-292 ; tzdata de la machine.

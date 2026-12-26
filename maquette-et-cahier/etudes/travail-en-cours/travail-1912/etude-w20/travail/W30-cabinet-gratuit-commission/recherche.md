# W30 : cabinet gratuit, commission de 0,20 € HT par paiement Stripe, paiement par lien au forfait

Recherche sur les textes et la documentation officielle, faite le 23/12/2026. Les prix (0,20 € HT, gratuité du cabinet) sont ceux de l'éditeur : ils ne sont ni discutés ni changés ici.

Nature de chaque point :

- **[texte]** : texte officiel ou doctrine lu dans la copie citée ;
- **[doc]** : documentation ou contrat publié par l'entreprise citée ;
- **[secondaire]** : source non officielle ;
- **[index]** : repris d'un extrait de moteur de recherche, page non lue, à relire avant de s'y fier ;
- **[analyse]** : mon raisonnement, pas un texte.

Limites : Légifrance refuse l'accès (403). Les articles du CGI, de l'ordonnance de 1945 et du code de déontologie sont lus dans des recueils, des copies ou la doctrine BOFiP, pas sur Légifrance ; à relire avant le lot qui les code (`lois-a-relire.md`).

## Réponse courte

1. Stripe sait prendre la commission : un montant fixe en centimes par paiement (`application_fee_amount`), en plus de ses propres frais, qu'il prélève lui-même sur le compte Standard de la société (S1, S2). Il ne la rend pas de lui-même en cas de remboursement ou de contestation (S5, S6).
2. **À trancher avant tout code** : Stripe retient un montant entier en centimes, taxe comprise ; 0,20 € HT fait 0,24 € à 20 %, 0,217 € à 8,5 % (pas un centime entier), 0,20 € sans TVA (voir § 2.3).
3. TVA : la commission est une prestation de services taxée chez la société qui la paie ; une facture récapitulative par mois est permise (S10 à S16).
4. Agrément : avec des paiements directs sur le compte de la société, PILIQI ne détient jamais les fonds ; aucun texte lu n'impose un agrément, mais aucun avis de l'ACPR ne le confirme pour ce cas (§ 4).
5. Déontologie : **le risque est réel et aucun texte ne le tranche**. Une condition neutre (« au moins un lien actif avec un client », quel que soit l'invitant) le réduit sans l'écarter (§ 5). Question écrite à l'Ordre à envoyer avant le lancement.
6. Un sens à fixer avant de coder : « clients hors PILIQI » du cabinet. Encaisser ses propres honoraires par son lien est possible ; encaisser pour le compte d'un client sur le compte Stripe du cabinet serait interdit (S31, § 5.5).

## 1. Stripe Connect : des frais fixes par paiement

Cas de PILIQI (règles en vigueur) : comptes Standard reliés par OAuth, paiements directs (« direct charges ») par Checkout sur le compte de la société, carte seule (`integrations-et-paiement-en-ligne.md`, l. 24 et 40). Seul ce cas est détaillé.

- **S1 [doc] Le paramètre.** Pour un paiement direct par Checkout, la plateforme met `payment_intent_data[application_fee_amount]`, « a positive value less than the charge amount » ; Stripe plafonne le frais au montant capturé. https://docs.stripe.com/connect/direct-charges?platform=web&ui=stripe-hosted
- **S2 [doc] Qui paie quoi.** Avec un compte Standard, Stripe prélève ses frais directement sur le compte connecté ; aucun frais Connect n'est facturé à la plateforme ni au compte ; le frais de plateforme s'ajoute aux frais de Stripe, il ne doit donc contenir que la part de la plateforme. Le compte connecté reçoit le paiement moins les frais de Stripe et moins le frais de plateforme ; « There are no additional Stripe fees on the application fee itself. » https://docs.stripe.com/connect/direct-charges-fee-payer-behavior et la page de S1
- **S3 [doc] Coût pour la plateforme.** Quand Stripe fixe et encaisse ses frais auprès des comptes : « Aucuns frais pour votre plateforme ». Les 2 € par compte actif et 0,25 % + 0,10 € par virement ne valent que si la plateforme fixe elle-même les tarifs, ce qui n'est pas le cas ici. https://stripe.com/fr/connect/pricing
  - **Comptes Express** (ancien type, non utilisé par PILIQI) : Stripe déconseille les paiements directs avec eux et conseille les paiements indirects. Pour un paiement direct, le tableau de la documentation met les frais de paiement de Stripe à la charge du compte connecté (`application_express`) et plusieurs autres frais à celle de la plateforme ; les 2 € et 0,25 % + 0,10 € s'appliquent quand la plateforme gère les tarifs. https://docs.stripe.com/connect/direct-charges-fee-payer-behavior
- **S4 [doc] Paiements indirects (« destination charges »), écartés.** La plateforme y encaisse, paie les frais de Stripe et supporte remboursements et contestations. Cela ferait passer l'argent par PILIQI, contre la règle « PILIQI ne touche jamais l'argent ». https://docs.stripe.com/connect/charges
- **S5 [doc] Remboursement.** « Application fees aren't automatically refunded when issuing a refund. » La plateforme les rend elle-même, sinon la société perd le montant. Deux moyens : `refund_application_fee=true` au remboursement (tout le frais pour un remboursement total, une part proportionnelle pour un partiel), ou un remboursement du frais seul, total ou partiel, avec la clé de la plateforme (droit `application_fee_write`, sans l'en-tête `Stripe-Account`). Rendre le frais est donc **facultatif** côté Stripe. https://docs.stripe.com/connect/saas/tasks/refunds-disputes et https://docs.stripe.com/api/fee_refunds/create
  - [analyse] Une part proportionnelle de 0,24 € tombe entre deux centimes ; l'arrondi de Stripe n'est pas documenté dans les pages lues.
  - [analyse] Un remboursement fait par la société dans son propre tableau de bord Stripe (PILIQI ne fait que le signaler) : les pages lues ne disent pas si le frais est rendu ; par défaut il est gardé. À essayer en mode test.
- **S6 [doc] Contestation.** « Regardless of a dispute's outcome, Stripe doesn't automatically refund the application fee. » La plateforme peut le rendre ; les frais de contestation sont à la charge du compte Standard. https://docs.stripe.com/connect/direct-charges-fee-payer-behavior
- **S7 [doc] Ce que la plateforme voit.** Page « Collected fees » du tableau de bord ; liste `GET /v1/application_fees` (filtres par paiement et par date, pages de 1 à 100) ; opérations de solde dont `fee_details` distingue `stripe_fee` et `application_fee` ; rapports de solde (colonne du frais de plateforme) et « Connect margin report ». https://docs.stripe.com/api/application_fees/list , https://docs.stripe.com/api/balance_transactions/object , https://docs.stripe.com/reports/balance , https://docs.stripe.com/connect/saas/tasks/app-fees
- **S8 [doc] Événements.** `application_fee.created`, `application_fee.refunded` (remboursement du paiement ou du frais, partiel compris) et `application_fee.refund.updated` ; le frais d'un paiement direct se crée en différé (asynchrone). https://docs.stripe.com/api/events/types
  - [analyse] Ces objets appartiennent au compte de la plateforme : ils arriveraient par une adresse de notifications du compte de la plateforme, pas par celle des comptes connectés que la règle décrit (`connect` faux à la création de l'adresse, https://docs.stripe.com/api/webhook_endpoints/create). À vérifier en mode test.
- **S9 [doc] Ce que la plateforme doit annoncer.** Conditions « Connect Infrastructure » (France), art. 3.1 : « User must clearly and prominently disclose all Platform Fees, if any, and, to the extent charged separately, any Fees. » (User = la plateforme). L'art. 3.4 demande que le contrat de la plateforme explique les données lues et l'activité sur le compte. Le contrat du compte connecté (§ 4.2) dit que Stripe peut déduire du solde ses frais et ceux de la plateforme, à sa demande, et que ces derniers doivent être clairs dans le contrat de la plateforme. https://stripe.com/fr/legal/connect et https://stripe.com/legal/connect-account
  - [analyse] La bulle du forfait ne suffit pas : les 0,20 € HT doivent aussi être dans les conditions générales de PILIQI et sur l'écran « Paiement par lien », distincts des frais de Stripe. Rien à faire signer chez Stripe en plus n'apparaît dans les pages lues.

Règles en vigueur contredites (`integrations-et-paiement-en-ligne.md`) : l. 16 (« un paiement ne porte ni frais de plateforme ni transfert » ; le compte de plateforme ne reçoit que les abonnements) et l. 24 (session créée « sans `application_fee_amount` »). La l. 48 (les frais d'un versement vont tous à la charge du prestataire ou en `4711`) devra séparer les frais de Stripe de la commission.

## 2. TVA de la commission facturée à une société française

### 2.1 Lieu et taux

- **S10 [texte] Règle.** Prestation à un assujetti : taxée au lieu de son siège ou de son établissement stable servi (CGI, art. 259, 1°), « au taux du lieu d'établissement du preneur ». BOI-TVA-GEO-20-40, en vigueur depuis le 24/07/2024, IV. https://bofip.impots.gouv.fr/bofip/792-PGP.html
- **S11 [texte] Guadeloupe, Martinique, La Réunion.** Taux normal de 8,5 % (BOI-TVA-GEO-20-10, depuis le 05/06/2019 ; CGI, art. 296). Entre la métropole et ces collectivités, pas d'autoliquidation pour les services (BOI-TVA-GEO-20-40) : un éditeur établi en métropole doit lui-même la taxe. https://bofip.impots.gouv.fr/bofip/343-PGP.html/identifiant=BOI-TVA-GEO-20-10-20190605
- **S12 [texte] Guyane et Mayotte.** « Lorsque le preneur assujetti est établi en Guyane, à Mayotte ou à l'étranger, la TVA nationale n'est pas applicable. » BOI-TVA-GEO-20-40 (lien de S10). Le même BOFiP écarte les régimes d'autoliquidation pour les services entre la métropole et les collectivités de l'article 73, Guyane et Mayotte comprises : [analyse] la société n'a pas de TVA française à autoliquider sur la commission.
- **S12 bis [texte] Collectivités de l'article 74.** « la TVA n'est pas applicable en Guyane, à Mayotte, dans les collectivités régies par l'article 74 de la Constitution (Saint-Martin, Saint-Barthélémy, Saint-Pierre-et-Miquelon, Polynésie française, Wallis-et-Futuna) » (liste abrégée après ces noms). BOI-TVA-CHAMP-20-10, en vigueur depuis le 18/01/2023. https://bofip.impots.gouv.fr/bofip/1340-PGP.html
- Métropole et Corse : 20 %. [analyse] La règle des factures d'abonnement (`abonnements.md`, l. 51 : ni TVA en Guyane, à Mayotte et dans ces trois collectivités, mention « prestation à un professionnel établi dans un territoire tiers ») vaut pour la commission sans nouveau cas. Les taxes locales de Saint-Martin (TGCA), de Saint-Barthélemy et de Saint-Pierre-et-Miquelon sur un service venu de l'extérieur, et une éventuelle autoliquidation de ces taxes par la société, n'ont pas été recherchées ; la question vaut aussi pour l'abonnement.
- **S13 [texte] La commission n'est pas une opération de paiement exonérée.** La CJUE a jugé qu'un service « de traitement du paiement par carte » n'entre pas dans l'exonération des opérations de paiement et de virement (directive 2006/112, art. 135, § 1, d). CJUE, 26 mai 2016, C-607/14, Bookit. https://eur-lex.europa.eu/legal-content/FR/TXT/HTML/?uri=CELEX:62014CJ0607 . [analyse] À plus forte raison pour un logiciel qui ne déplace pas l'argent : la commission est taxable.

### 2.2 Exigibilité, facture, facture électronique

- **S14 [texte] Exigibilité.** Services : à l'encaissement, sauf option pour les débits (CGI, art. 269, 2, c ; BOI-TVA-BASE-20-20, en vigueur depuis le 07/11/2018). PILIQI ne prend pas l'option (`abonnements.md`, l. 52). https://bofip.impots.gouv.fr/doctrine/BOI-TVA-BASE-20-20
  - [analyse] Retenue par Stripe au paiement, la commission est encaissée à ce moment : la TVA est exigible au mois de chaque paiement, et non au mois de la facture.
- **S15 [texte] Une facture par mois est permise.** Plusieurs prestations distinctes au même client peuvent être réunies si leur taxe devient exigible au cours du même mois civil (CGI, art. 289, I, 3) ; la facture est émise « au plus tard, à la fin du mois civil », avec une tolérance de « quelques jours après la fin du mois » pour la gestion. Elle porte les mentions de toute facture. BOI-TVA-DECLA-30-20-10-40, en vigueur depuis le 13/08/2021, II-C. https://bofip.impots.gouv.fr/doctrine/BOI-TVA-DECLA-30-20-10-40
  - [analyse] Une facture du 1er du mois suivant (comme celle de l'abonnement) repose sur cette tolérance. L'abonnement n'est pas une facture récapitulative (`abonnements.md`, l. 43) : mettre les commissions en lignes sur la même facture, ou faire une facture à part, est un choix à confirmer par l'expert-comptable de l'éditeur.
- **S16 [texte] Mentions.** Dont le prix unitaire HT de chaque service rendu (CGI, ann. II, art. 242 nonies A ; BOI-TVA-DECLA-30-20-20-10, en vigueur depuis le 18/10/2013). Ici : nombre de paiements × 0,20 € HT, taux, taxe, TTC, et la somme déjà retenue par Stripe. https://bofip.impots.gouv.fr/doctrine/BOI-TVA-DECLA-30-20-20-10
- **S17 [texte] Facture électronique.** Réception obligatoire pour toutes les entreprises depuis le 01/09/2026 ; émission au 01/09/2026 (grandes entreprises et ETI) ou au 01/09/2027 (PME et micro-entreprises), avec les nouvelles mentions à la même date (SIREN du client, nature des opérations, option pour les débits le cas échéant). Fiches d'Entreprendre Service Public, l'une vérifiée le 11/08/2026. https://entreprendre.service-public.gouv.fr/vosdroits/F31808 et https://entreprendre.service-public.gouv.fr/actualites/A15683
  - [analyse] L'émission par PILIQI suit la taille de l'éditeur ; la transmission et l'e-reporting hors des territoires concernés suivent `abonnements.md`, l. 53.
- **S18 [texte] CIBS au 01/01/2027.** La TVA passe dans le code des impositions sur les biens et services ; la doctrine reste opposable, les règles de format et de transmission des factures restent au CGI, et les mentions peuvent citer le CGI jusqu'au 30/06/2028. BOI-RES-TVA-000253 du 07/10/2026. https://bofip.impots.gouv.fr/bofip/14901-PGP.html/identifiant=BOI-RES-TVA-000253-20261007
  - [secondaire] Concordance : art. 259, 1° → L. 211-92 ; 269, 2, c → L. 214-6 ; 289, I, 3 → L. 216-34 ; 283, 1 → L. 215-2. Table d'un tiers, non vérifiée sur Légifrance. https://www.cyplom.com/en/concordance-tva-cgi-cibs

### 2.3 Point bloquant : 0,20 € HT et une retenue en centimes

[analyse] `application_fee_amount` est un nombre entier de centimes, retenu toutes taxes comprises.

| Territoire du preneur | 0,20 € HT fait | Retenue possible |
|---|---|---|
| Métropole, Corse (20 %) | 0,24 € | 24 centimes, exact |
| Guadeloupe, Martinique, La Réunion (8,5 %) | 0,217 € | 21 ou 22 centimes |
| Guyane, Mayotte, Saint-Martin, Saint-Barthélemy, Saint-Pierre-et-Miquelon | 0,20 € | 20 centimes, exact |

Pour 100 paiements d'une société de La Réunion, la facture dit 20,00 € HT, 1,70 € de TVA, 21,70 € TTC ; la retenue fait 21,00 € ou 22,00 €. Voies possibles, sans choix de ma part :

- a) retenir l'entier le plus proche et régler l'écart sur la facture du mois (reste dû, ou avoir et report) ;
- b) retenir à 8,5 % un montant qui varie d'un paiement à l'autre pour que le cumul du mois suive le TTC exact ;
- c) ne rien retenir chez Stripe et prélever la facture du mois comme l'abonnement (la commission reste affichée par paiement, et le risque d'impayé apparaît).

Retenir 0,20 € à 20 % ne convient pas : la commission deviendrait 0,20 € TTC, ce qui change le prix de l'éditeur. L'arrondi d'une règle de calcul se soumet à l'éditeur (protocole, numéro 4).

## 3. Comptabilité chez la société qui paie la commission

- **S19 [texte] Comptes du plan comptable général au 01/01/2026.** 627 « Services bancaires et assimilés », dont 6278 « Autres frais et commissions sur prestations de services » ; 622 « Rémunérations d'intermédiaires et honoraires », dont 6222 « Commissions et courtages sur ventes » ; 44566 « TVA sur autres biens et services ». https://www.anc.gouv.fr/files/anc/files/1_Normes_fran%C3%A7aises/Plans%20comptables/2026/PCG--1er-janvier-2026.pdf
  - [analyse] Aucun texte ne nomme le compte d'une commission de logiciel sur un encaissement. 6278 est le plus proche ; la liste des charges de PILIQI a déjà « Frais bancaires » en `627` (`charges-et-tva.md`, l. 32). 6222 vise les intermédiaires de vente, ce que PILIQI n'est pas. À faire confirmer par un expert-comptable.
- **S20 [doc] Rapprochement.** Stripe verse le paiement moins ses frais et moins le frais de plateforme ; chaque opération de solde distingue `stripe_fee` et `application_fee` (liens de S2 et S7).
  - [analyse] Écritures proposées (la commission n'est passée qu'une fois au crédit de `5118`, avec le versement, comme le veut `integrations-et-paiement-en-ligne.md`, l. 48). Exemple : paiement de 100,00 €, frais de Stripe 1,75 €, commission 0,24 € TTC, versement 98,01 €.

    | Moment | Débit | Crédit |
    |---|---|---|
    | Paiement | `5118` 100,00 | `411` 100,00 |
    | Versement | `512` 98,01 ; frais de Stripe (charge) 1,75 ; fournisseur PILIQI `401` 0,24 | `5118` 100,00 |
    | Facture mensuelle de PILIQI | `6278` 0,20 ; `44566` 0,04 | fournisseur PILIQI `401` 0,24 |

    Entre le versement et la facture du mois, le compte du fournisseur PILIQI reste débiteur. La facture des frais de Stripe (société européenne, régime de TVA non recherché ici) reste à part.
  - [analyse] La TVA se déduit quand elle est exigible chez PILIQI (CGI, art. 271, non relu), sur la facture ; rien à déduire sans TVA ni pour une société en franchise ; le prorata d'une société mixte s'applique.
  - [analyse] Une commission entre la retenue et la facture du mois reste en attente à la clôture d'un mois ou d'un exercice : la règle devra dire comment (facture non parvenue).

## 4. Réglementation : faut-il un agrément ?

- **S21 [texte] Prestataires techniques.** La directive (UE) 2015/2366, art. 3, j), exclut les services des prestataires techniques « sans qu'ils entrent, à aucun moment, en possession des fonds à transférer » (traitement des données, technologies de l'information…). https://eur-lex.europa.eu/legal-content/FR/TXT/HTML/?uri=CELEX:32015L2366 . [analyse] En droit français, l'équivalent est l'art. L. 314-1, III, 7° du code monétaire et financier, déjà cité par les règles.
- **S22 [texte] Agent commercial.** Art. 3, b), de la même directive : l'exclusion vise l'agent « habilité par contrat à négocier ou à conclure la vente ou l'achat » pour le payeur seul ou le bénéficiaire seul (même lien). [analyse] PILIQI ne négocie ni ne conclut aucune vente et ne reçoit pas les fonds : cette exclusion n'est ni utile ni à invoquer.
- **S23 [index] L. 521-3 n'est pas l'exclusion de l'agent commercial.** Il vise les instruments de paiement d'un réseau limité d'accepteurs ou d'un éventail limité de biens et services (position ACPR 2022-P-01) : sans rapport avec PILIQI. https://cclrf.banque-france.fr/sites/default/files/media/2023/07/26/20230726_position_2022-p-01.pdf
- **S24 [doc] Le rôle de Stripe.** Stripe Technology Europe, Limited est un établissement de monnaie électronique agréé par la banque centrale d'Irlande (référence C187865), pour l'émission de monnaie électronique, l'exécution de paiements et l'acquisition. Les conditions Connect (dispositions régionales de l'Espace économique européen) en font le seul prestataire de paiement de Stripe responsable de la collecte, de la protection et du règlement des fonds. https://stripe.com/fr/legal/stel et https://stripe.com/fr/legal/connect
- **S25 [doc] Position de Stripe sur les plateformes.** Avec Connect, les fonds dus aux utilisateurs « ne sont jamais perçus ni contrôlés par la plateforme », et Stripe règle « les frais destinés aux plateformes ». C'est l'avis d'un prestataire, pas d'un régulateur. https://stripe.com/fr/guides/frequently-asked-questions-about-stripe-connect-and-psd2
- **S26 [texte] À venir (DSP3 et règlement PSR).** Le texte de compromis du Conseil garde l'exclusion du prestataire technique qui n'entre jamais en possession des fonds et resserre celle de l'agent commercial ; application 21 mois après l'entrée en vigueur. https://data.consilium.europa.eu/doc/document/ST-8221-2026-INIT/en/pdf . [secondaire] Pas encore au Journal officiel de l'Union début décembre 2026. https://gencompl.ai/news/psd3-psr-official-journal-status . Rien à changer aujourd'hui ; à relire avant le lot.
- **S27 [index] Ne pas répercuter les 0,20 € sur le payeur.** « Le bénéficiaire ne peut appliquer de frais pour l'utilisation d'un instrument de paiement donné » (code monétaire et financier, art. L. 112-12, version du 13/01/2018). Extrait rendu par un moteur de recherche, qui renvoie à Légifrance sans que la page ait pu être ouverte ni le numéro d'article vérifié : https://www.legifrance.gouv.fr/codes/id/LEGIARTI000035405951/2018-01-13 . [analyse] La société est le bénéficiaire : ni la bulle, ni les conditions, ni l'écran ne doivent suggérer qu'elle ajoute la commission à la facture de son client parce qu'il paie par le lien.

**Conclusion prudente** [analyse] : avec des paiements directs sur le compte Stripe de la société, PILIQI ne reçoit que sa propre rémunération et ne détient à aucun moment les fonds d'un tiers ; les textes lus n'imposent pas d'agrément. Aucun texte ni avis de l'ACPR lu ne traite d'une plateforme qui prend un frais fixe : à confirmer par un juriste (ou par une question à l'ACPR) avant le lancement. Deux garde-fous : ne jamais passer aux paiements indirects ; ne jamais encaisser sur un compte le paiement dû à un autre.

## 5. Déontologie des experts-comptables

Source de S28 à S32, sauf autre mention : recueil de l'Ordre de mars 2024, https://www.paysdelaloire.experts-comptables.fr/wp-content/uploads/2024/06/2024-reglementation-expert-comptable.pdf

### 5.1 Les textes

- **S28 [texte] Ordonnance n° 45-2138, art. 24.** Les membres de l'Ordre reçoivent « des honoraires qui sont exclusifs de toute autre rémunération indirecte, d'un tiers, à quelque titre que ce soit. »
- **S29 [texte] Décret n° 2012-432, art. 145 et 146.** « 5° A ne jamais se trouver en situation de conflit d'intérêts » ; les personnes visées « doivent être libres de tout lien extérieur d'ordre personnel, professionnel ou financier qui pourrait être interprété comme constituant une entrave à leur intégrité ou à leur objectivité ».
- **S30 [texte] Même décret, art. 162.** « La rémunération versée ou reçue doit correspondre à une prestation effective. La seule indication à un client ou adhérent du nom d'un confrère ou d'un autre professionnel ne peut être considérée comme telle. »
- **S31 [texte] Ordonnance, art. 22.** Incompatibilité « Avec tout mandat de recevoir, conserver ou délivrer des fonds ou valeurs ou de donner quittance » ; à titre accessoire, le recouvrement amiable des créances d'un client se fait « par le compte bancaire de leur client ou adhérent », sur mandat. Le même article limite les activités commerciales et d'intermédiaire à l'accessoire sans péril pour l'indépendance.
- **S32 [texte] Norme « activités commerciales et actes d'intermédiaire », § 17.** Ces activités donnent lieu « à une rémunération par le client ou l'adhérent exclusive de toute autre rémunération ». https://extranet.experts-comptables.org/download/publication/c2854c3d-bee6-46b5-85d8-dd67d62be9c0/pdf
- **S33 [secondaire] FAQ d'un conseil régional de l'Ordre (Bretagne).** Sur un partenariat avec un éditeur : « la rémunération du professionnel sous forme de commission est interdite ». https://www.bretagne.experts-comptables.fr/faq/
- **S34 [secondaire] 81e Congrès (septembre 2026).** L'apport d'affaires sans travail effectif reste interdit ; un tiers pourrait payer une prestation réelle rendue à un client commun, sous conditions. Texte officiel non trouvé. https://comptaverse.fr/posts/81e-congres-ordre-experts-comptables-refondation-2026/

Aucun texte lu ne nomme la gratuité d'un logiciel accordée à un cabinet, et je n'ai trouvé ni décision disciplinaire ni arrêt sur ce point.

### 5.2 Le risque est-il réel ? [analyse] Oui.

La condition « a invité un client qui s'abonne » réunit trois choses : un avantage d'un tiers (l'éditeur), qui a une valeur (le prix du logiciel du cabinet), obtenu parce qu'un client du cabinet paie ce tiers après une démarche du cabinet. Cela peut se lire comme une « rémunération indirecte, d'un tiers, à quelque titre que ce soit » (S28) ou comme la rémunération d'un simple apport (S30, S32). Le cabinet a de plus un intérêt à ce que ce client garde son abonnement (S29).

En sens contraire : aucun argent n'est versé au cabinet ; il s'agit des conditions de vente d'un outil que le cabinet utilise pour son propre travail, et la gestion du dossier du client lié est un travail réel. Aucun de ces arguments n'est confirmé par un texte lu.

L'étude W28 (`recherche-droit-et-deontologie.md`, § 1.7) raisonnait sur la formule « Complète ». Avec la carte, l'intérêt porte sur la fonction « Votre comptable » (15 € HT par mois), la seule dont naît un lien : le raisonnement reste, sur un montant plus petit.

### 5.3 Une condition neutre l'écarte-t-elle ? [analyse] Elle le réduit, sans l'écarter.

| Condition | Ce qu'elle change |
|---|---|
| « A invité un client, et ce client est abonné » | Récompense la démarche du cabinet : la plus proche de l'apport (S30). |
| « A au moins un lien actif avec un client », quel que soit celui qui a invité l'autre | Ne récompense plus la démarche ; décrit l'usage (le cabinet travaille avec au moins un client dans le logiciel). L'avantage dépend toujours d'un client qui paie PILIQI : S28 reste opposable. |
| Aucune condition (formule A de l'étude W28) | La seule formule donnant un avantage au cabinet que l'étude W28 jugeait permise avec une bonne fiabilité ; l'éditeur a choisi une condition. |

Aucun texte lu ne dit qu'une condition neutre suffit. Je ne peux donc pas écrire que le risque est écarté.

- « Lien actif » vaut mieux que « client qui paie » : un lien n'existe qu'avec « Votre comptable » et reste actif jusqu'à sa fin (`cabinets.md`, l. 35 et 52) ; le cabinet le voit déjà. Une gratuité qui dépendrait du paiement lui révélerait un impayé de son client. Reste à dire si un client suspendu compte.
- La condition perdue (lien fini) : retirer l'avantage lie l'intérêt du cabinet au maintien du client (S29). Un délai long et annoncé, sans rien effacer, limite cette pression.
- **S35 [texte] TVA d'une gratuité donnée contre un service.** Une opération gratuite est hors du champ de la TVA, mais « Dans le cas où une relation est établie entre l'octroi d'un « rabais » à un client et un service rendu par le client au fournisseur, ce service entre dans le champ d'application de la TVA » (BOI-TVA-CHAMP-10-10-10, depuis le 14/02/2024). https://bofip.impots.gouv.fr/bofip/162-PGP.html (citation reprise de l'étude W28, page non relue ici). [analyse] « Gratuit parce que tu as invité » invite à y voir un échange, taxable et plus proche de l'apport ; « gratuit pour tout cabinet qui travaille avec au moins un client » l'évite mieux.

### 5.4 Question à envoyer à l'Ordre (proposition de texte) [analyse]

« Un éditeur de logiciel peut-il laisser gratuitement son logiciel à un cabinet qui a au moins un client lié et abonné à ce logiciel, au regard de l'article 24 de l'ordonnance de 1945, de l'article 162 du code de déontologie et du § 17 de la norme de 2021 ? La réponse change-t-elle si le client doit avoir été invité par le cabinet ? Quelle information le client doit-il recevoir ? »

### 5.5 « Clients hors PILIQI » : deux sens, deux réponses

- **Honoraires du cabinet** payés par ces clients par le lien Stripe du cabinet : le cabinet encaisse ses propres factures et supporte la commission de 0,20 € HT. [analyse] Rien dans S31 ne s'y oppose.
- **Factures du client** encaissées sur le compte Stripe du cabinet : le cabinet recevrait des fonds pour autrui. [analyse] S31 l'interdit (le recouvrement passe par le compte du client).
- **Compte Stripe propre au client hors PILIQI**, relié dans le dossier : l'argent ne passe pas par le cabinet, mais aucune règle ne le prévoit (un compte Stripe par société de PILIQI, que le cabinet lié ne branche ni ne voit) et un client non abonné n'est pas une société dans PILIQI.

L'éditeur dit « pour le comptable pour les clients qui sont dehors piliqi » : à lui faire préciser, avec l'option a = les seuls honoraires du cabinet.

## 6. Usages du marché (pour information)

Pages publiques sans date affichée, lues le 23/12/2026 (M5 : copie prise le 22/12 par l'étude W28). Je n'ai pas vérifié ce que chaque prix comprend (frais du prestataire ou non), sauf quand la page le dit.

- **M1 [doc] Abby.** Ligne « Paiement en ligne avec stripe » du tableau des formules : Start 3,4 % + 0,60 €, Plus 1,9 % + 0,50 €, Premium 1,5 % + 0,25 € ; absent de la formule de base. https://abby.fr/tarifs
- **M2 [doc] Henrri.** « 1,2% + 0,15€ / transaction », sous la description du paiement par lien ou QR code, dans le détail des formules. https://www.henrri.com/tarifs
- **M3 [doc] Freebe.** « Paiement en ligne » inclus : « aucune commission sur les paiement par virements, ni de commission en plus de stripe sur les CB » (citation telle quelle). https://www.freebe.me
- **M4 [doc] Evoliz.** « Paiement en ligne des factures (Stripe, Paypal…) » dans les formules, par le compte du client chez le prestataire ; aucun frais par paiement lu pour l'encaissement. https://www.evoliz.com/tarifs/
- **M5 [doc] Tiime.** « Intégration Stripe et GoCardless » dans la grille ; aucun frais par paiement lu sur la page. https://www.tiime.fr/tarifs
- **M6 [doc] Référence Stripe.** 1,5 % + 0,25 € pour une carte standard de l'Espace économique européen. https://stripe.com/fr/pricing

[analyse] Façon d'annoncer : le prix par paiement s'affiche dans la grille, sur la ligne de la fonction. Aucun des cinq éditeurs lus n'affiche un frais fixe seul. Pour PILIQI, la bulle gagne à dire les deux choses : « Chaque paiement réussi : 0,20 € HT pour PILIQI, en plus des frais de Stripe. » (texte à l'éditeur).

## 7. Lignes touchées à la fois par W29 et W30

Numéros du relevé W29 (commit `3ca2e9b3`), à relire au moment d'écrire.

| Ligne | W29 | W30 |
|---|---|---|
| `integrations-et-paiement-en-ligne.md`, l. 34 | A13 : qui crée et retire le lien (case « Je vends moi-même ici ») | Sans « Paiement par lien » payant, la même phrase et ses voisines changent (mode toujours montré) |
| `cabinets.md`, l. 25 | A8 : qui facture dans un établissement de cabinet | Ce qui facture est aussi ce qui crée le lien des honoraires, donc la commission du cabinet |
| `comptes-et-equipe.md`, l. 99 | C2 : liens créés et retirés par les comptes autorisés à encaisser | Ces liens portent désormais la commission |
| `cabinets.md`, l. 100 | Relevée comme inchangée (ni caisse ni « Vendeurs ») | Ses moyens de paiement (« selon son abonnement, paiement en ligne ») changent avec la gratuité |
| `CLAUDE.md`, l. 107 | A1 : rappel sur la vente du propriétaire | Seulement si W30 ajoute un rappel dans le sommaire |
| `administration-de-l-editeur.md`, l. 51 | C28 | W30 y ajoute l'écran des commissions : même thème, lignes à vérifier à l'écriture |

Hors W29, W30 touche aussi `integrations-et-paiement-en-ligne.md` l. 16, 24 et 48, et `abonnements-formules.md` l. 19 et 26 (forfait et « Paiement par lien »), l. 44 (ce que cache un retrait), l. 54 (plafond).

## 8. Points ouverts

Pour l'éditeur (argent, métier) :

1. Retenue en centimes et TVA : voie a, b ou c du § 2.3 (bloquant pour le code).
2. Commission sur un paiement remboursé (total ou partiel) ou contesté : la rendre ou la garder ; aussi quand le remboursement vient du tableau de bord Stripe de la société.
3. « Clients hors PILIQI » du cabinet : honoraires du cabinet seuls (option a) ; l'encaissement pour un client est exclu par S31.
4. Condition de la gratuité : « invité par le cabinet » ou « au moins un lien actif » ; un client suspendu compte-t-il ; que devient le cabinet quand la condition tombe.
5. Commission sur la facture d'abonnement ou sur une facture à part (avec l'expert-comptable de l'éditeur).

À faire confirmer dehors :

6. Ordre des experts-comptables : question du § 5.4 avant le lancement.
7. Juriste ou ACPR : pas d'agrément pour le frais fixe (§ 4).
8. Expert-comptable : compte 6278 et écritures du § 3 ; CGI art. 271 à relire.

À vérifier avant le lot :

9. En mode test Stripe : frais lors d'un remboursement fait hors de PILIQI, arrondi d'un remboursement partiel du frais, adresse qui reçoit les événements `application_fee.*`.
10. Légifrance : art. L. 112-12, L. 314-1 et L. 521-2 du code monétaire et financier, art. 22 et 24 de l'ordonnance, art. 162 du décret, concordance CIBS.
11. Taxes locales de Saint-Martin (TGCA), de Saint-Barthélemy et de Saint-Pierre-et-Miquelon sur les services de PILIQI (commission et abonnement), et leur éventuelle autoliquidation par la société.
12. Conditions générales de PILIQI : annonce de la commission aux sociétés déjà abonnées et délai avant qu'elle s'applique (non recherché).

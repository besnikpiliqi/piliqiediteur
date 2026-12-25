---
paths:
  - "app/Filament/Cabinet/Pages/HonorairesAFacturer*"
  - "app/Domain/Production/**/Honoraire*"
  - "tests/Feature/Production/Honoraire*"
  - "tests/Browser/Cabinet/HonorairesAFacturer*"
  - "database/migrations/*_create_honoraires_a_facturer_table.php"
  - "database/migrations/*_create_repartitions_provisions_table.php"
---

# Honoraires à facturer

Honoraires à facturer : préparation des factures d'honoraires de chaque dossier, émises comme toute facture de l'établissement de facturation du cabinet.

## Boutons qui l’ouvrent

- « Honoraires à facturer » (entrée de menu) : Propriétaire du cabinet pour tout le cabinet ; signataire et chef de mission pour leurs dossiers

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Mettre de côté | N17.5, WC7 | Met la ligne de côté, avec un motif. | `honoraires_a_facturer` | PRO28 |
| Émettre les 5 factures prêtes | N17.5, WC7 | Émet d’un geste les factures prêtes, chacune avec son jeton. | `factures`, `lignes_facture`, `honoraires_a_facturer`, `sequences_documents`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `totaux_ventes_jour`, `totaux_ventes_taux_jour`, `totaux_clients_jour`, `totaux_factures_jour`, `totaux_a_encaisser`, `repartitions_encaissements`, `transmissions_pdp`, `etats_preuve_facture`, `totaux_pieces_jour`, `temps_passes` | PRO28, PRO29 |
| Préciser et émettre | N17.5 | Confirme les heures d’une ligne au temps passé et émet sa facture. | `factures`, `lignes_facture`, `honoraires_a_facturer`, `sequences_documents`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `totaux_ventes_jour`, `totaux_ventes_taux_jour`, `totaux_clients_jour`, `totaux_factures_jour`, `totaux_a_encaisser`, `repartitions_encaissements`, `transmissions_pdp`, `etats_preuve_facture`, `totaux_pieces_jour`, `temps_passes` | PRO28, PRO41, PRO29 |
| Ajouter les honoraires | WC7 | Ajoute un travail en plus ou un honoraire lié à un résultat, avec la date et la pièce de l’accord. | `honoraires_a_facturer`, `pieces_dossier`, `place_documents` | PRO28, PLD25 |
| Noter la répartition | WC9 | Note une seule fois la part rendue et la part gardée d’une provision non imputée. | `repartitions_provisions`, `factures`, `recus_paiement`, `dossiers_cabinet` | PRO42, TBS23 |
| Émettre la facture | N17.5 | Émet la facture d’une ligne prête, avec son jeton. | `factures`, `lignes_facture`, `honoraires_a_facturer`, `sequences_documents`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `totaux_ventes_jour`, `totaux_ventes_taux_jour`, `totaux_clients_jour`, `totaux_factures_jour`, `totaux_a_encaisser`, `repartitions_encaissements`, `transmissions_pdp`, `etats_preuve_facture`, `totaux_pieces_jour`, `temps_passes` | PRO28, PRO29 |
| Envoyer par e-mail | WC9 | Envoie la facture au client. | `envois_documents` | `EAF25`, `EAF26` |
| Remettre à facturer | N17.5 | Remet une ligne mise de côté parmi celles à facturer. | `honoraires_a_facturer` | PRO28 |

### Sans effet

- Émettre
- Ajouter des honoraires
- Télécharger le PDF

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| N17.5 | `images-module-1d/images-module-17-N17.5-honoraires-a-facturer-liste`, `images-module-1d/images-module-17-N17.5-honoraires-emettre-une-facture`, `images-module-17/N17.5-honoraires-facturer-apres-emission-cinq-factures`, `images-module-1d/images-module-17-N17.5-honoraires-lecture-sans-droit-de-vendre`, `images-module-17/N17.5-honoraires-mettre-de-cote`, `images-module-1d/images-module-17-N17.5-honoraires-mises-de-cote` | Honoraires à facturer ; À émettre · 6 lignes ; Émises à l’instant · 5 factures ; À émettre · 1 ligne ; Mises de côté · 1 ligne |
| WC7 | `images-module-1d/images-module-17-WC7-ajouter-des-honoraires` | Honoraires à facturer ; À émettre · 6 lignes |
| WC8 | `images-module-1d/images-module-17-WC8-rentabilite-des-dossiers` | Honoraires à facturer ; Rentabilité par dossier et par mission · exercice 2027 |
| WC9 | `images-module-1d/images-module-17-WC9-repartir-une-provision-non-imputee` | Facture d’acompte FAC-CAB-2027-000190 ; Facture ; Lignes ; TVA par taux ; Totaux et règlement ; Paiements reçus |

## Boutons qui ouvrent

- « À facturer » (N17.5)
- « Mises de côté » (N17.5) : N17.5 · Honoraires à facturer · Mises de côté
- « Rentabilité » (N17.5) : WC8 · Rentabilité des dossiers · PILIQI
- « Préciser et émettre » (N17.5) : N17.5 · Préciser et émettre · honoraires au temps passé
- « Répartir la provision » (WC9)

## Tables

- `honoraires_a_facturer` : une ligne d'« Honoraires à facturer » : ce qu'une lettre signée des deux côtés permet de facturer pour une période, ou ce qu'« Ajouter des honoraires » y met ; la facture ou le reçu d'acompte qui la reprend la vise.
- `repartitions_provisions` : la répartition d'une provision sur honoraires non imputée, notée une fois à la fin du lien entre ce que le cabinet rend et ce qu'il garde.

## Lot

- L69

## Fichiers communs

- `commun/cabinet-hors-des-etablissements`, `commun/cabinets-et-liens`, `commun/calcul-des-ventes`, `commun/conservation`, `commun/demandes-repetees`, `commun/developpement-et-securite`, `commun/dossiers-du-cabinet`, `commun/ecrans-et-gestes`, `commun/emails-audit-et-fichiers`, `commun/equipe-du-cabinet`, `commun/isolation`, `commun/isolation-cabinets`, `commun/organisation`, `commun/outillage`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`

## Règles

### Production comptable du cabinet

- [PRO28] Honoraires du cabinet (décision de Claude, option recommandée) : la page « Honoraires à facturer » de l'espace du cabinet propose, pour un dossier lié seulement, depuis chaque lettre de mission signée des deux côtés dans PILIQI, le forfait de chaque période (au montant et à la date, début ou fin de la période, que fixe la lettre, PILIQI ne le partageant jamais ; chaque mensualité est une facture ordinaire qui imprime sa période « du … au … » (CGI, ann. II, art. 242 nonies A) ; facturée au début de sa période, elle suit la période à échoir d'une facture répétée (voir « Documents de vente », « Factures répétées »), sa TVA, sous l'option pour les débits, étant exigible au mois de sa facture (voir « TVA exigible et régimes de TVA »)), la provision que prévoit la lettre, le temps passé d'une mission au temps, le travail en plus convenu par écrit avec le client et l'honoraire complémentaire lié à un résultat fixé d'avance que la lettre prévoit, ces deux derniers saisis par « Ajouter des honoraires » par le propriétaire, le signataire ou le chef de mission du dossier, avec la date et la pièce de l'accord écrit, et inscrits au journal du dossier ; l'honoraire lié à un résultat ne se propose ni ne se saisit jamais sur une mission de tenue, centralisation, ouverture, arrêté, surveillance, redressement ou consolidation des comptabilités, de révision ou d'attestation des comptes, ni sur une mission qui participe à la détermination de l'assiette fiscale ou sociale du client (ordonnance n° 45-2138, art. 2 et 24) ; « Émettre » ouvre la facture préremplie dans l'établissement de facturation du dossier, qu'émet un compte autorisé à y facturer, jamais seule, plusieurs factures prêtes pouvant s'émettre d'un geste, chacune avec son jeton ; « Mettre de côté » demande un motif, et la ligne passe dans l'onglet « Mises de côté », d'où « Remettre à facturer » la rend ; une ligne au temps passé reste « À préciser » jusqu'à ce que « Préciser et émettre » confirme ses heures, lues dans les saisies de temps de la période, au taux de la lettre de mission ; l'onglet « Rentabilité » montre la rentabilité de chaque dossier, à qui peut la lire (voir « Équipe et dossiers du cabinet ») ; à la fin du lien, voir ci-dessous, « Fin du lien et honoraires » (onglets et noms : décision de Claude, option recommandée).
  - [PRO29] La facture d'honoraires est une facture ordinaire de cet établissement (voir « Cabinets d'expertise comptable », « Établissement et honoraires ») : sa série « FAC », continue, jamais une série par dossier ni un numéro qui porte celui du dossier (voir « Documents de vente », « Numérotation »), ses mentions obligatoires, son calcul ligne par ligne et sa facture électronique ; le titre du cabinet y est suivi de la mention du tableau de l'Ordre de sa circonscription (ordonnance n° 45-2138, art. 18) et de son n° d'inscription, dès que son inscription est vérifiée, comme sur ses lettres de mission et ses livrables ; chaque ligne proposée par « Honoraires à facturer » dit la mission, la nature (forfait, provision, temps passé, travail en plus, honoraire complémentaire lié à un résultat) et la période facturées (CGI, ann. II, art. 242 nonies A), et la facture cite la date de la version de la lettre de mission qu'elle suit ; l'assureur et le numéro de police, mention permise, n'y figurent que si le cabinet les a saisis dans son identité (décret n° 2012-432, art. 154, 4°) (décision de Claude, option recommandée).
  - [PRO30] Un cabinet qui prélève ses honoraires le fait hors de PILIQI, par sa banque : PILIQI note le paiement reçu au mode « prélèvement » (voir « Paiements et avoirs, demandes répétées ») ; une facture impayée se relance comme toute facture de l'établissement, même après la fin du lien (décision de Claude, option recommandée), sans rien bloquer (voir « Cabinets d'expertise comptable ») (décision de Claude).
- [PRO40] Débours et frais d'une facture d'honoraires : dans un établissement d'un cabinet, la ligne « Débours » (voir « Prix et TVA des ventes », « Débours ») ne vaut que pour une somme payée au nom et pour le compte du client, sous son mandat, sur une pièce du tiers au nom du client, dont le cabinet lui rend compte au centime près et qui passe au compte de passage des débours (voir « Comptabilité de la société », « Comptes de PILIQI ») ; PILIQI ne refuse pas la ligne, qu'il ne peut contrôler, que le client ait ou non une lettre de mission, et son aide le dit : « Un débours est une somme payée au nom et pour le compte de votre client, sous son mandat, sur une pièce à son nom. Sinon, c'est un frais : ajoutez-le en ligne de service, avec la TVA. » ; une somme que le cabinet paie en son propre nom et refacture (déplacements, logiciels, affranchissement, facture d'un tiers adressée au cabinet) est un frais, ligne de service à la TVA de ses honoraires, jamais un débours (BOI-TVA-BASE-10-10-30, § 200 à 230) ; ce que l'ordonnance n° 45-2138, art. 22, permet au cabinet de payer pour son client se relit avant le lot (voir « Lois à relire avant leur lot », W29-1) (décision de Claude ; aide sans refus : décision de Claude, option recommandée).
- [PRO41] Montants hors taxe des honoraires : les montants de la lettre de mission et ceux qu'ajoute « Ajouter des honoraires » sont hors taxe ; chaque ligne que propose « Honoraires à facturer » est d'une seule unité, à son montant hors taxe (le forfait de la période, la provision, le travail en plus, l'honoraire complémentaire ou, au temps passé, les heures × le taux horaire de la lettre, arrondis une fois au centime le plus proche, un demi-centime exact au centime supérieur, sa désignation disant les heures et le taux) ; son PU TTC vaut ce montant × (1 + le taux de TVA de la ligne), arrondi une fois de même, puis elle se calcule comme toute vente, depuis son TTC, comme une ligne du guichet unique (voir « Prix et TVA des ventes » ; « Guichet unique OSS ») ; une ligne seule retombe pile sur son montant hors taxe, et le HT d'un document de plusieurs lignes au même taux peut s'écarter de la somme de leurs montants hors taxe d'un centime par paire de lignes au plus (deux forfaits de 20,83 € HT à 20 % : 25,00 € TTC chacun, 41,67 € HT au document au lieu de 41,66 €), ce que dit l'aide de « Honoraires à facturer » (décision de Claude, option recommandée).
- [PRO42] Fin du lien et honoraires (aucune facture après la fin du lien : décision de l'éditeur ; départ ou révocation du cabinet : décision de Claude, option recommandée, QW30-7 ; le reste : décision de Claude, option recommandée) : après la fin du lien, aucune facture d'honoraires, facture ou reçu d'acompte, provision ni ligne d'« Honoraires à facturer » ne naît ni ne s'émet plus pour le dossier, un brouillon se supprimant seulement, et ses lignes à facturer, « À préciser » ou « Mises de côté » passent « Close » ; pour chaque provision non imputée, le propriétaire du cabinet ou un membre qui a « Facturer » dans l'établissement de l'acompte note une seule fois, depuis sa facture ou son reçu d'acompte, avec la date et l'auteur, la part que le cabinet rend et celle qu'il garde, dont la somme est le reste non imputé ; le reste dû d'une facture d'acompte encore impayée ne se répartit pas : il s'annule d'abord par un avoir d'acompte ; la part rendue se constate par un avoir d'acompte (voir « Prix et TVA des ventes », « Acomptes »), dont le crédit, comme tout crédit du client, s'impute sur ses factures encore dues ou se rembourse, le remboursement noté (voir « Paiements et avoirs, demandes répétées ») ; la part gardée, pour des honoraires d'avant la fin facturés hors de PILIQI, reste sur sa facture ou son reçu d'acompte, que la facture tenue hors de PILIQI déduit ; un crédit ne se garde jamais : il s'impute ou se rembourse ; tant qu'une répartition reste à noter, une part rendue à constater, même après une reliaison, une facture d'acompte à annuler ou un crédit à solder, l'« À faire » du propriétaire du cabinet dit « [Client] : [montant] de provision ou de crédit reste à régler depuis la fin du lien. » ; les factures déjà émises restent corrigeables par avoir, payables et relançables ; quand le lien prend fin par le départ ou la révocation du cabinet, sa société est en lecture seule : tant qu'elle l'est, rien ne se note, aucune entrée de l'« À faire » ne se lit et ce qui reste se règle hors de PILIQI (voir « Cabinets d'expertise comptable, suite », « Départ d'un cabinet ») ; de même, tant qu'un établissement du cabinet est fermé, ce qui y reste sort de l'« À faire », sans jamais être noté réglé, et y revient à sa réouverture.

### Lois à relire avant leur lot · Méthodes du cabinet (lots L47, L55, L57, L63 et L69)

- [LOI203] **W28-1** (source non officielle) · Ordonnance n° 45-2138 du 19/09/1945, art. 2 et 24, dans sa version d'aujourd'hui sur Légifrance (lue seulement dans sa version en vigueur au 10/01/2022) ; code de déontologie des experts-comptables (décret n° 2012-432) après les décrets n° 2025-483 et n° 2025-506 ; code de la consommation, L. 616-1 : honoraires exclusifs de toute rémunération indirecte d'un tiers, honoraire lié à un résultat, médiateur de la consommation. Règles : « Production comptable du cabinet », « Honoraires à facturer » ; « Équipe et dossiers du cabinet », lettre de mission ; et la gratuité des cabinets (« Abonnements, forfait et fonctions », aussi W30-8 de « Lois à relire avant leur lot (suite) »).
- [LOI204] **W29-1** (source non officielle) · Ordonnance n° 45-2138, art. 18, 20 et 22, et décret n° 2012-432, art. 151, 151-2, 153, 154 et 158 à 163, dans leur version d'aujourd'hui sur Légifrance (lus seulement dans les recueils de l'Ordre de 2024), avec les décrets n° 2025-483 et n° 2025-506 (ce dernier non lu, à confirmer), qui les ont peut-être changés ; code de la consommation, L. 111-2 et R. 111-2 (connus par extrait) : titre et mention du tableau d'un cabinet radié ou suspendu, et facture de son travail d'avant ; mention qu'une association de gestion et de comptabilité peut porter (art. 153 : une faculté) ; mandat de recevoir, conserver ou délivrer des fonds et ses exceptions (art. 22), et le point à trancher, lecture d'un relecteur : une avance du cabinet sur ses propres fonds (greffe, annonces légales) se refacture-t-elle en débours ? ; lettre du tiers de confiance (art. 151-2) ; à un client particulier, avant le contrat, numéro de TVA, assureur ou garant, ses coordonnées et la couverture géographique de l'assurance ; honoraires contestés et confrère qui reprend un client. Règles : « Production comptable du cabinet », « La facture d'honoraires est une facture ordinaire » (mention de l'Ordre) et « Débours et frais d'une facture d'honoraires » (sommes que le cabinet paie pour son client) ; « Équipe et dossiers du cabinet », « Lettre de mission » (informations à donner à un client particulier avant le contrat) ; « Autres missions du cabinet », « Foyer fiscal d'un dirigeant » (télétransmission).

### Lois à relire avant leur lot (suite) · Cabinet : seulement ses clients liés, fin du lien et départ (lots L47, L48, L69, L70, L80 et L83)

- [LOS26] **W30-10** · Code civil, art. 1302 à 1302-3 et 1352 à 1352-9 (restitution de ce qui a été reçu sans être dû, intérêts d'une somme rendue), et décret n° 2012-432, art. 156, 158, 163, dernier alinéa, et 168 : mission interrompue, honoraires libres, transmission du dossier, rétention des travaux faute de paiement, provision non imputée à la fin du lien dont seule la part non due se rend, et fondement de cette restitution (contrat ou paiement de l'indu). Lots L69 et L70. Règles : « Production comptable du cabinet », « Fin du lien et honoraires » ; « Comptabilité de la société », « avant la remise du FEC et des comptes annuels ».

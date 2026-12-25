---
paths:
  - "app/Domain/Tva/**/PageTva*"
  - "app/Domain/Tva/**/TvaDeLaPeriode*"
  - "app/Domain/Tva/**/Exigibilite*"
  - "app/Domain/Tva/**/EcheanceTva*"
  - "app/Domain/Tva/**/CompteDePaiementDesImpots*"
  - "app/Filament/Societe/**/Tva*"
  - "tests/**/TvaSociete*"
  - "database/migrations/*_create_comptes_paiement_impots_table.php"
  - "database/migrations/*_create_releves_marge_globale_table.php"
  - "database/migrations/*_create_repartitions_encaissements_table.php"
  - "database/migrations/*_create_totaux_ventes_union_mois_table.php"
  - "app/Domain/Charges/**/*{Report,Solde,Trimestriel}*"
---

# TVA

Page « TVA » de la société : TVA de chaque période, exigibilité, échéances, crédit de départ à vérifier, accord du propriétaire sur une déclaration préparée et compte de paiement des impôts, ventes dans l'Union et e-reporting ; elle mène à la déclaration CA3, au crédit de TVA et au guichet unique.

## Boutons qui l’ouvrent

- « TVA » (entrée de menu) : Propriétaire et administrateur de tous les établissements
- « TVA (onglet du dossier, espace du cabinet) » (onglet du dossier) : Équipe du dossier
- « Cadre rouge d’une ouverture : TVA » (page hors menu) : Opérateur de l’éditeur qui a pris l’ouverture, en lecture seule, 24 heures au plus (la page s’ouvre depuis editeur/ouvertures, où sont les écrans N25.11-cadre-rouge-*)

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Modifier (crédit de départ) | C10.3, E10.3, E14.2, E7.9, F10.10, F10.2, F10.3, N14.2 | La fenêtre modifie ou indique le crédit de TVA de départ. | `credits_de_tva` | PRR42, PRR43 |
| Confirmer le crédit | E14.2, N14.2 | Le comptable confirme le crédit de TVA de départ saisi par le propriétaire. | `credits_de_tva` | PRR43, PRR45 |
| Noter une CA3 | E14.2, N14.2 | La fenêtre note la CA3 déposée hors de PILIQI, avec la double authentification, et passe son écriture de liquidation. | `declarations_fiscales`, `valeurs_declaration`, `remboursements_credit_tva`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `fichiers_en_controle_societe` | DTV52, DTV53, DTV54, CPT52 |
| Indiquer mon crédit de TVA | E17.1, E3.10, F17.4, F3.15, N17.8 | La fenêtre enregistre le crédit de TVA de la dernière déclaration. | `credits_de_tva` | PRR42, PRR45 |
| Donner mon accord | E17.1, N17.8 | La fenêtre, avec la double authentification, donne l’accord du propriétaire sur la CA3 préparée, avec le compte et le montant de chaque télérèglement. | `declarations_fiscales` | DTV36, DTV48 |
| Poser une question | E17.1, N17.8 | La fenêtre pose au comptable une question à la place de l’accord, avec la double authentification. | `declarations_fiscales` | DTV36 |
| Enregistrer la correction | N14.2 | Corrige le crédit de TVA de départ, avec un motif. | `credits_de_tva` | PRR43 |
| Indiquer le crédit de TVA | R17.1 | La fenêtre indique le crédit de TVA de départ, depuis le dossier. | `credits_de_tva` | PRR42, PRR43 |
| Valider et envoyer au client | R17.1 | Valide la CA3 préparée et l’envoie au client pour son accord. | `declarations_fiscales` | DTV33, DTV36 |
| Recalculer | R17.1 | Recalcule la CA3 préparée dont un montant a changé ; l’accord donné tombe. | `declarations_fiscales`, `valeurs_declaration` | DTV38 |
| Préparer la déclaration | R17.1 | Prépare la CA3 de la période et fige ses montants. | `declarations_fiscales`, `valeurs_declaration` | DTV27, DTV33, DTV38 |
| Télétransmettre | R17.1 | Télétransmet la CA3 accordée par le partenaire EDI ; à l’accusé de la DGFiP, son écriture de liquidation est passée et la demande de remboursement de la ligne 26 naît. | `declarations_fiscales`, `transmissions_edi`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `remboursements_credit_tva`, `echanges_interfaces` | DTV31, DTV36, CPT52 |
| Relancer le client | R17.1 | Renvoie au propriétaire l’avis d’accord attendu, une fois par jour au plus. | `declarations_fiscales` | DTV36 |
| Enregistrer la note | R17.1 | Note la CA3 déposée hors de PILIQI et passe son écriture de liquidation. | `declarations_fiscales`, `valeurs_declaration`, `remboursements_credit_tva`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `fichiers_en_controle_societe` | DTV52, DTV53, DTV54, CPT52 |
| Reprendre la déclaration | R17.1 | Reprend une CA3 rejetée pour la préparer de nouveau. | `declarations_fiscales` | DTV40 |

### Sans effet

- Ajouter cette fonction
- Modifier (charges)
- Télécharger
- Corriger
- Télécharger (CSV)
- Télécharger (XLSX)
- Répondre à la question
- Noter le dépôt
- Télécharger les deux dépôts
- Télécharger le compte rendu du partenaire EDI

## Tâches

- `comptes_paiement_impots` : écrits par « Enregistrer le compte » et « Retirer le compte » de « Paramètres fiscaux » (societe/parametres-fiscaux). (DTV47)
- `releves_marge_globale` : le relevé de la marge globale, calculé une seule fois à la clôture de la période. (TVM39)
- `repartitions_encaissements` : écrite à chaque paiement, contre-passation, avoir et emploi d’un crédit, avec l’opération elle-même. (TEX36, TEX46)
- `totaux_ventes_union_mois` : tenus à chaque émission d’un document d’une vente dans l’Union. (TER115)

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| C10.3 | `images-module-10/C10.3-tva-ca3-avoirs-en-b5-et-ligne-21` | TVA ; TVA de novembre 2027 · CA3 ; Déclaration CA3 · calculée en direct depuis la comptabilité ; Comment ce montant est calculé ; Règles appliquées ; Votre crédit de TVA ; Déclarations de TVA 2027 |
| C21 | `images-module-1d/images-module-24-C21-tva-apres-retrait` | TVA ; Déclarations de TVA notées en 2027 |
| E10.3 | `images-module-1d/images-module-10-E10.3-tva-ligne-19-immobilisations`, `images-module-1d/images-module-10-E10.3-tva-regularisation-et-retard`, `images-module-1d/images-module-10-E10.3-tva-remboursement-forfaitaire-agricole`, `images-module-1d/images-module-10-E10.3-tva-simplifie-agricole`, `images-module-10/E10.3-tva-societe-suspendue` | TVA ; TVA de novembre 2027 · CA3 ; Déclaration CA3 · calculée en direct depuis la comptabilité ; Comment ce montant est calculé ; Règles appliquées ; Votre crédit de TVA ; Déclarations de TVA 2027 ;… |
| E14.2 | `images-module-1d/images-module-17-F17.4-E14.2-tva-credit-a-verifier` | SARL Troc Multimédia ; Noter une CA3 ; TVA du 4e trimestre 2027 · CA3 ; Déclaration CA3 · estimation de la période en cours ; Comment ce montant est calculé ; Règles appliquées ; Crédit de TVA de dép… |
| E17.1 | `images-module-1d/images-module-17-E17.1-tva-de-la-societe-en-attente-de-votre-accord`, `images-module-1d/images-module-17-E17.1-tva-de-la-societe-rejetee`, `images-module-18/F18.14-E17.1-declarations-accord-donne-et-prelevement-prevu`, `images-module-18/F18.14-E17.1-declarations-depot-qui-remplace-et-rectificative`, `images-module-18/F18.14-E17.1-declarations-teletransmise-par-le-partenaire-edi` | TVA ; TVA de novembre 2027 · CA3 ; Déclaration CA3 · calculée en direct depuis la comptabilité ; Comment ce montant est calculé ; Règles appliquées ; Votre crédit de TVA ; Déclarations de TVA 2027 ;… |
| E3.10 | `images-module-1d/images-module-03-E3.10-tva-societe-jour-de-depot-non-saisi`, `images-module-1d/images-module-03-E3.10-tva-societe-sans-tva`, `images-module-1d/images-module-03-E3.10-tva-societe-simplifie-jusqu-a-la-cloture` | TVA ; Règles appliquées ; TVA du 4e trimestre 2027 · CA3 ; Déclaration CA3 · estimation de la période en cours ; Comment ce montant est calculé ; Votre crédit de TVA ; Déclarations de TVA 2027 |
| E7.9 | `images-module-1d/images-module-07-E7.9-tva-de-la-societe-ventes-dans-l-union` | TVA ; TVA de novembre 2027 · CA3 ; Déclaration CA3 · calculée en direct depuis la comptabilité ; Comment ce montant est calculé ; Règles appliquées ; Ventes dans l’Union ; Votre crédit de TVA ; Décla… |
| F10.10 | `images-module-10/F10.10-tva-regles-appliquees` | TVA ; TVA de novembre 2027 · CA3 ; Déclaration CA3 · calculée en direct depuis la comptabilité ; Comment ce montant est calculé ; Règles appliquées ; Votre crédit de TVA ; Déclarations de TVA 2027 |
| F10.2 | `images-module-10/F10.2-tva-declaration-calculee-depuis-vos-pieces` | TVA ; TVA de novembre 2027 · CA3 ; Déclaration CA3 · calculée depuis vos ventes, vos achats et vos charges enregistrés dans PILIQI ; Comment ce montant est calculé ; Règles appliquées ; Votre crédit… |
| F10.3 | `images-module-10/F10.3-tva-estimation-unique` | TVA ; TVA de novembre 2027 · CA3 ; Déclaration CA3 · calculée en direct depuis la comptabilité ; Comment ce montant est calculé ; Règles appliquées ; Votre crédit de TVA ; Déclarations de TVA 2027 |
| F10.4 | `images-module-10/F10.4-tva-ligne-26-remboursement-demande` | TVA ; Déclaration CA3 · extrait des lignes 16 à 27 |
| F17.4 | `images-module-17/F17.2-F17.3-F17.4-081-tva-du-mois` | TVA ; TVA de novembre 2027 · CA3 ; Déclaration CA3 · montants de la période, calculés par PILIQI ; Comment ce montant est calculé ; Règles appliquées ; Votre crédit de TVA ; Déclarations de TVA 2027 |
| F3.15 | `images-module-03/F3.15-tva-de-la-societe-echeance-vers-le` | TVA ; TVA du 4e trimestre 2027 · CA3 ; Déclaration CA3 · estimation de la période en cours ; Comment ce montant est calculé ; Règles appliquées ; Votre crédit de TVA ; Déclarations de TVA 2027 |
| N14.2 | `images-module-14/N14.2-fenetre-corriger-credit-tva-depart-avec-motif-ob` | SARL Troc Multimédia ; Noter une CA3 ; TVA du 4e trimestre 2027 · CA3 ; Déclaration CA3 · estimation de la période en cours ; Comment ce montant est calculé ; Règles appliquées ; Crédit de TVA de dép… |
| N14.4 | `images-module-14/N14.4-lien-sans-tous-les-etablissements`, `images-module-14/N14.4-tva-sur-la-marge-cabinet`, `images-module-14/N14.4-ventes-dans-l-union-et-e-reporting-cabinet` | SAS Mobile Express ; TVA sur la marge, par mois et par taux ; SAS Lebrun Mobile ; Ventes dans l’Union européenne ; E-reporting du mois |
| N14.5 | `images-module-14/N14.5-guichet-unique-oss-cabinet` | SAS Lebrun Mobile ; Ventes dans l’Union européenne ; Guichet unique (OSS) ; E-reporting du mois |
| N17.8 | `images-module-17/N17.8-accord-sur-une-rectificative-a-la-baisse` | TVA ; TVA de novembre 2027 · CA3 ; Déclaration CA3 · calculée en direct depuis la comptabilité ; Comment ce montant est calculé ; Règles appliquées ; Votre crédit de TVA ; Déclarations de TVA 2027 |
| N7.9 | `images-module-07/N7.9-ventes-dans-l-union`, `images-module-07/N7.9-ventes-dans-l-union-aucune-vente` | Ventes dans l’Union ; Livraisons intracommunautaires ; Services autoliquidés par le client |
| R17.1 | `images-module-26b/F14.11a-R17.1-tva-preparee`, `images-module-17/R17.1-tva-a-preparer`, `images-module-17/R17.1-tva-accord-donne`, `images-module-17/R17.1-tva-collaboratrice-prepare-sans-valider`, `images-module-17/R17.1-tva-envoyee-pour-accord`, `images-module-17/R17.1-tva-lettre-de-mission-non-signee`, `images-module-17/R17.1-tva-lien-partiel`, `images-module-17/R17.1-tva-noter-le-depot`, `images-module-17/R17.1-tva-preparee`, `images-module-17/R17.1-tva-rectificative-a-la-baisse`, `images-module-17/R17.1-tva-rectificative-apres-la-date-limite`, `images-module-17/R17.1-tva-rejetee`, `images-module-17/R17.1-tva-rejetee-apres-l-echeance`, `images-module-17/R17.1-tva-relance-envoyee`, `images-module-17/R17.1-tva-remplace-un-depot`, `images-module-17/R17.1-tva-sans-chef-de-mission`, `images-module-17/R17.1-tva-sans-signataire`, `images-module-17/R17.1-tva-societe-suspendue`, `images-module-17/R17.1-tva-teletransmise`, `images-module-17/R17.1-tva-trimestrielle-marge-et-ventes-dans-l-union` | SAS Atelier Morel ; TVA de novembre 2027 · CA3 ; TVA de la période, calculée par PILIQI sur les ventes et les charges enregistrées ; Comment ce montant est calculé ; Règles appliquées ; Le crédit de… |

## Boutons qui ouvrent

- « Pièces » (E14.2)
- « Comptes » (E14.2)
- « TVA » (E14.2)
- « Ventes dans l’Union » (E7.9) : N7.9 · Ventes dans l’Union
- « Ventes et achats » (N14.2)
- « Charges » (N14.2)
- « i » (N14.4)
- « Fiche » (R17.1)
- « Banque » (R17.1)
- « Écritures » (R17.1)
- « Mission » (R17.1)
- « Échanges » (R17.1)

## Mène à

- `cabinet/banque` : « Banque »
- `cabinet/comptes` : « Comptes »
- `cabinet/conseil-et-is` : « Conseil et IS »
- `cabinet/controles` : « Contrôles »
- `cabinet/declaration` : « Préparer la déclaration », « TVA »
- `cabinet/dossiers` : « Dossiers »
- `cabinet/echanges` : « Poser une question », « Répondre à la question », « Échanges »
- `cabinet/ecritures` : « Écritures »
- `cabinet/fiche` : « Fiche »
- `cabinet/juridique` : « Juridique »
- `cabinet/mission` : « Mission »
- `cabinet/paie-et-dsn` : « Contrôles », « Juridique », « Paie et DSN », « Synthèse »
- `cabinet/pieces` : « Pièces »
- `cabinet/synthese` : « Synthèse », « Valider et envoyer au client »
- `cabinet/ventes-et-achats` : « Ventes et achats »
- `societe/charges` : « Charges », « Modifier »
- `societe/credit-de-tva-et-prorata` : « Indiquer mon crédit de TVA », « Modifier », « Voir la demande et la décision », « voir »
- `societe/declaration-ca3` : « Donner mon accord »
- `societe/guichet-unique-oss` : « Ventes à distance dans l’Union »

## Tables

- `comptes_paiement_impots` : les comptes bancaires de la société que la DGFiP prélève pour la TVA d'une déclaration télétransmise, trois au plus en service ; un changement crée un autre compte et retire l'ancien.
- `releves_marge_globale` : le relevé de la marge globale d'une période, une ligne par taux du bien neuf sous un même numéro, calculé une seule fois à la clôture de la période.
- `repartitions_encaissements` : ce que chaque événement encaisse ou déplace d'une facture, d'un ticket ou d'un acompte, par part et par taux, calculé une fois et gardé.
- `totaux_ventes_union_mois` : totaux d'un mois des ventes dans l'Union, par liste et par numéro de TVA du client, tenus à chaque émission, pour la page « Ventes dans l'Union » de la société.

## Lot

- L35, L22, L23, L60

## Fichiers communs

- `commun/isolation`, `commun/isolation-espace-de-la-societe`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/vitesse-et-tables-de-totaux`, `commun/outillage`, `commun/demandes-repetees`, `commun/isolation-cabinets`, `commun/ecritures-comptables`, `commun/versions-des-regles-fiscales`, `commun/ventes-hors-de-france`, `commun/double-authentification`, `commun/tva-sur-la-marge`, `commun/ouvertures-de-l-editeur`, `commun/lecture-seule-et-fermeture`, `commun/organisation`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

### TVA exigible et régimes de TVA

- [TEX14] TVA d'une période
  - [TEX15] `TvaDeLaPeriode` est la seule fonction qui donne la TVA d'une période à tous les écrans : l'estimation tant que la période n'est pas déclarée, puis le montant de sa CA3 déposée, un écart entre les deux s'affichant. Une période est déclarée quand sa CA3 est déposée (accusé de réception de la DGFiP), ou notée par la société (voir « Charges et TVA »).
  - [TEX16] Elle additionne en centimes, dans le code, les montants enregistrés, chacun dans le mois de son établissement, jamais la TVA d'une ligne du guichet unique (OSS), due au pays du client, qui n'entre ni dans la TVA collectée, ni dans la TVA à payer, ni dans le report du crédit, ni dans une carte de la TVA, seule sa base allant sur la CA3, en ligne E3 ou E2, celle de son avoir en ligne F8, au mois où sa TVA devient exigible (voir « Guichet unique OSS », « Trimestre d'une ligne », « CA3 et e-reporting ») (décision de Claude, option recommandée) :
    - [TEX17] une livraison de biens au mois de sa date de livraison (celle du document quand il n'en porte pas d'autre, voir « Documents de vente ») ;
    - [TEX18] un acompte au mois de son encaissement, la vente ne comptant alors que la TVA qui reste, et la régularisation de ses acomptes au mois de la facture finale (voir « Prix et TVA des ventes », « Acomptes ») ; la minoration d'un avoir d'acompte au mois où son crédit est utilisé ou remboursé, par la répartition du crédit resté au client ;
    - [TEX19] une prestation de services, restauration sur place comprise, au mois de chacun de ses encaissements, retenue de garantie comprise, par la répartition ci-dessous, ou, sous l'option pour les débits, au mois de sa facture ;
    - [TEX20] chaque régularisation de détaxe au mois où le visa est noté (voir « Territoires et ventes hors de France ») ;
    - [TEX21] chaque achat au mois de la date de sa facture, aucun tant qu'il est « Facture à recevoir » (décision de Claude, option recommandée), la TVA autoliquidée d'une acquisition intracommunautaire au mois où elle devient exigible et celle d'une importation au mois de sa déclaration en douane (voir « Achats et stock », « Achats hors de France ») ; chaque charge dans son mois de TVA ; chaque régularisation du prorata sur sa déclaration ;
    - [TEX22] chaque avoir fournisseur sur un achat de marchandises au mois de la date de la note d'avoir du fournisseur, aucun tant qu'il est « Note d'avoir à recevoir » (voir « Prix et TVA des achats ») ; quand ce mois est dans une période déjà déclarée, il compte sur la déclaration en cours, comme tout retard ci-dessous (décision de Claude).
  - [TEX23] Un encaissement compte au mois de sa date de réception, pas de sa saisie (voir « Paiements et avoirs, demandes répétées »).
  - [TEX24] Retard (décision de Claude, comme pour la correction d'une charge, voir « Charges et TVA ») : un montant dont le mois est dans une période déjà déclarée (livraison, encaissement, acompte, régularisation d'acomptes, minoration d'un avoir ou d'un crédit utilisé, achat, charge validée) compte sur la déclaration en cours, jamais dans la période déclarée, qui garde le montant de sa CA3 ; la CA3 en cours le reprend sur la ligne que sa notice donne aux régularisations, relue au lot qui la code.
    - [TEX25] Un message, sur la page TVA, pour qui voit la TVA de la société, jamais dans un établissement, dit le retard et le mois d'origine, et, pour une TVA due, que des intérêts de retard peuvent être dus, ce qui regarde la société ; pour une TVA à déduire ou une minoration, qu'elle se reporte sur la déclaration en cours, son délai relu au lot qui le code.
    - [TEX26] Exemple : un virement de 1 200,00 € TTC pour un service à 20 %, reçu le 28/02 et saisi le 20/03, la CA3 de février déposée le 19/03 : février garde le montant de sa CA3, et les 200,00 € de TVA comptent sur la CA3 de mars, avec le message.
    - [TEX27] Lignes de la CA3 en cours (notice de 2026, n° 50449#29, relues à chaque notice) : une TVA due en retard va en ligne 5B ; une TVA déductible en retard, en ligne 21, sur une déclaration déposée avant le 31 décembre de la deuxième année qui suit celle du dépôt de la déclaration de sa période (CGI, ann. II, art. 208, I), au-delà nulle part, ce que dit le message ; pour chaque montant en ligne 5B, et chaque extourne en ligne 15 d'une charge d'une période déclarée, la page TVA montre le texte à porter au cadre réservé à la correspondance : « Régularisation de [mois] : [nature], [montant] €, déclaration de [période]. » ; le message du retard nomme la ligne (décision de Claude).
    - [TEX28] Pour une TVA due, le message ajoute « Un intérêt de retard de 0,20 % par mois peut être dû (CGI, art. 1727). » ; PILIQI ne calcule ni intérêt ni majoration (décision de Claude).
    - [TEX29] Seuil : une recette omise de bonne foi d'une période déclarée par une CA3 initiale débitrice d'un exercice antérieur ne se régularise ainsi que tant que la TVA rectifiée pour cet exercice ne dépasse pas 4 000 € de droits, et jamais quand la société a obtenu, pour la période qui suit, le remboursement d'un crédit de TVA ; au-delà ou dans ce cas, la page propose la rectificative de la période omise (voir « Déclaration de TVA », « Rejet et correction »), où le montant compte alors, jamais aussi sur la CA3 en cours (BOFiP, BOI-TVA-DECLA-20-20-20-10, § 240 et 245) (décision de Claude).
  - [TEX30] Pour les ventes d'un établissement de PILIQI, la CA3 reprend la répartition des encaissements, la même que celle de l'e-reporting ; le lettrage de la comptabilité ne sert qu'aux ventes faites hors de PILIQI.
  - [TEX31] Hors des territoires de la TVA : les territoires de la TVA sont la métropole, Corse comprise, la Guadeloupe, la Martinique et La Réunion ; un établissement de Guyane, de Mayotte, de Saint-Martin, de Saint-Barthélemy ou de Saint-Pierre-et-Miquelon n'a pas de déclaration de TVA ; ses ventes, sans TVA, et ses charges, saisies « sans TVA » (la TVA, la TGCA ou la taxe qu'écrit leur pièce entrant dans le montant de la charge, jamais dans une TVA déductible, sans autoliquidation), n'entrent ni dans `TvaDeLaPeriode`, ni dans la CA3 de la société, sur aucune ligne, ni dans le report du crédit, ni dans aucune carte de la TVA ; seuls y comptent les établissements de la société situés dans un territoire de la TVA et ses charges de « Toute la société ».
  - [TEX32] Réelle : TVA collectée des ventes nettes des avoirs (la TVA sur la marge telle qu'enregistrée, ou, en globalisation, celle du relevé de la marge globale de la période), de l'autoliquidation des achats de marchandises validés (acquisitions intracommunautaires, importations) et des charges validées, et des cadeaux déjà déduits, moins la TVA déductible des achats de marchandises et des charges validées, nette de leurs avoirs fournisseur, régularisations du prorata comprises.
  - [TEX33] Estimée : avec aussi les charges à valider.
  - [TEX34] Aucune TVA ne s'affiche en franchise en base, au remboursement forfaitaire agricole, en activité exonérée de TVA, ni pour une vue qui ne compte que des établissements hors des territoires de la TVA (ni carte, ni graphique, ni tableau, ni message, pas même zéro), ni avant le choix du régime.
- [TEX36] Répartition des encaissements : une seule, gardée à chaque événement, pour la TVA exigible, sa base HT, la CA3, la TGCA de Saint-Martin, les acomptes et l'e-reporting des paiements.
  - [TEX37] La TVA exigible d'un encaissement se calcule une fois, à son enregistrement, et se garde ; tout se compte en centimes, chaque arrondi au centime le plus proche (un demi-centime exact au centime supérieur).
  - [TEX38] Parts d'un document, dans cet ordre : chaque taux de services au régime général, par taux croissant ; les lignes sur la marge, par taux croissant ; chaque taux de biens au régime général, par taux croissant ; les lignes sans TVA, les services puis les biens, dans chacun ceux qui ouvrent droit à déduction avant les autres, pour le prorata (décision de Claude, option recommandée) ; les débours ; la taxe de séjour.
    - [TEX39] Pour chaque part k : P(k), son TTC, et V(k), sa TVA (pour une ligne sur la marge, la TVA de sa marge), avoirs du document déduits en entier, imputés ou laissés en crédit, et acomptes déduits ; T est la somme des P(k).
    - [TEX40] E est le cumul des paiements du document, contre-passations déduites, et des crédits d'avoirs d'autres documents qui l'ont réglé ; E' est le plus petit de E et de T.
  - [TEX41] Après chaque événement (paiement, contre-passation, avoir, utilisation d'un crédit) :
    - [TEX42] C(0) = 0 et C(k) = arrondi(E' × (P(1) + … + P(k)) ÷ T) ; la part encaissée cumulée de k est C(k) − C(k − 1) ;
    - [TEX43] la TVA cumulée de k est arrondi(V(k) × E' ÷ T), toujours depuis l'encaissé, jamais depuis la part déjà arrondie ;
    - [TEX44] la base HT cumulée de k est sa part cumulée moins sa TVA cumulée ; si T = 0, tout est nul.
  - [TEX45] Chaque événement garde, par part et par taux, la différence entre ce cumul et celui gardé à l'événement précédent ; rien ne se recalcule ensuite. Quand E' = T, le cumul égale P(k) et V(k) : aucun « reste » n'est à prendre. Une part d'un événement peut valoir − 0,01 € sur un paiement positif ; elle se garde et, sur une facture ou un reçu d'acompte, s'imprime telle quelle, une part de 0,00 € ne s'imprimant pas (décision de Claude, option recommandée), sa transmission dans l'e-reporting et dans la facture électronique se relisant dans les spécifications externes.
  - [TEX46] Seule la TVA des parts de services devient exigible ainsi ; celle des biens et des lignes sur la marge l'est à leur livraison ; à Saint-Martin, la TGCA de toutes les parts (voir « Territoires et ventes hors de France »). Les débours, la taxe de séjour et les lignes sans TVA reçoivent leur part, sans TVA.
  - [TEX47] Avoir sur un document de services : la TVA déjà exigible diminue quand la contrepartie est rendue au client (CIBS L. 214-6, deuxième alinéa) : pour la part de l'avoir imputée sur ce qui restait dû du document, le jour de son émission ; pour le crédit qui reste au client, le jour où il règle une autre vente, à proportion de ce qu'il en règle, ou le jour où il lui est remboursé, à proportion de ce qui en est remboursé (décision de Claude) ; sous l'option pour les débits, le jour de l'émission de l'avoir (L. 214-9).
  - [TEX48] Crédit resté au client : R est la part de l'avoir qui n'a pas pu s'imputer sur ce qui restait dû de son document, à son émission, et R' ce qui en reste ; a(k) et w(k) sont le TTC et la TVA de chaque part de l'avoir, α son total.
    - [TEX49] Tant qu'il n'est pas utilisé, il garde sa répartition : sa part cumulée de k suit la même formule, avec R' et a(k) ; sa TVA cumulée de k est arrondi(w(k) × R' ÷ α).
    - [TEX50] La part exigible cumulée d'un document est celle de ses encaissements plus celle de ses crédits non utilisés.
    - [TEX51] À une contre-passation, le crédit disponible du client se réimpute sur le document (voir « Paiements et avoirs, demandes répétées ») : R' diminue de ce qui se réimpute, et les cumuls se recalculent à cet événement.
  - [TEX52] Exemples, en euros :
    - [TEX53] main-d'œuvre de 120,00 € TTC à 20 % (TVA 20,00 €) et débours de 29,76 € ; 100,00 € reçus : TVA exigible 20,00 × 100,00 ÷ 149,76 = 13,3547, soit 13,35 € ; part de la main-d'œuvre 80,13 €, base 66,78 €, débours 19,87 € ;
    - [TEX54] réparation de 60,00 € (TVA 10,00 €) et article de 40,00 €, 30,00 € reçus : réparation 18,00 €, TVA 3,00 € ; l'article rendu, son avoir imputé : T = 60, réparation 30,00 €, TVA 5,00 €, l'avoir déclarant + 12,00 € et + 2,00 € ; la réparation annulée à la place : T = 40, l'avoir déclarant − 18,00 € et − 3,00 € ;
    - [TEX55] la même facture payée 100,00 €, puis la réparation annulée : R = 60,00 €, rien ne change à l'avoir ; le crédit règle 20,00 € d'une autre vente : R' = 40, TVA 10,00 × 40 ÷ 60 = 6,67 €, ce jour-là − 20,00 € et − 3,33 € ; il règle les 40,00 € restants : − 40,00 € et − 6,67 €, en tout − 10,00 € ;
    - [TEX56] la même facture payée 70,00 € (réparation 42,00 €, TVA 7,00 €), puis la réparation annulée : restaient dus 30,00 €, donc R = 30,00 € ; à l'avoir, − 12,00 € et − 2,00 € ; à l'utilisation des 30,00 €, − 30,00 € et − 5,00 € ;
    - [TEX57] Saint-Martin : facture de 1 040,00 € à 4 % (TGCA 40,00 €), 300,00 € reçus : TGCA 40,00 × 300 ÷ 1 040 = 11,54 €.

### Déclaration de TVA

- [DTV12] Déclaration de TVA de la société (partie de « Charges et TVA ») :
  - [DTV13] Message de la TVA
    - [DTV14] États : régime à choisir ; crédit en attente de sa première déclaration possible, à indiquer, à vérifier, non vérifié ou vérifié.
    - [DTV15] Au tableau de bord de la société, il n'est qu'une ligne de l'« À faire », tant qu'aucun crédit n'est indiqué, et ne s'y montre plus une fois indiqué, vérifié ou non : il se lit et se change sur la page TVA ; il se lit aussi, tant qu'il n'est pas vérifié, sur la page du dossier du client et en haut de son onglet « TVA », dans l'espace comptable ; la page des charges n'a plus que son lien vers la page TVA.
    - [DTV16] Il montre le montant du crédit seulement à qui peut l'indiquer ou voit la TVA de toute la société ; à un comptable à qui il manque un établissement ou les charges, il se montre sans le montant ni le bouton.
    - [DTV17] Il parle du côté de la société (« votre ») ou de son comptable (« la société »).
    - [DTV18] Le bloc du crédit, avec ses déclarations, leurs gestes, leurs auteurs et leurs dates, est sur la page TVA, sur toute la largeur, jamais dans un établissement.
    - [DTV19] L'étape « Votre TVA avant PILIQI : avez-vous un crédit de TVA ? » de la liste du propriétaire et les lignes de son « À faire » le rappellent, avec « TVA en temps réel », tant qu'aucun crédit n'est indiqué.
    - [DTV20] Le comptable qui voit la TVA de la société (voir « Page « TVA » ») a « Crédit de TVA de départ à vérifier » dans le sien (tableau de bord du cabinet, colonne du client, et, pour l'expert-comptable déclaré, en haut de l'onglet « TVA » de son dossier et à son « Accueil ») (condition et « Accueil » : décision de Claude).
  - [DTV21] Page « TVA »
    - [DTV22] Elle est dans l'espace de la société avec « TVA en temps réel », en lecture seule après son retrait tant qu'elle a des CA3 à lire (voir « Abonnements, forfait et fonctions », « Retirer une fonction n'efface rien »), et existe même sans cabinet lié ; elle se montre au propriétaire, à l'administrateur de tous les établissements et, dans son dossier, au comptable, jamais à un administrateur d'une sélection d'établissements, à un responsable, à un vendeur ni à un observateur. L'onglet « TVA » du dossier du comptable est le même écran que cette page, celui de la maquette unique, seuls ses gestes suivant les droits de chacun (préparer et envoyer pour accord : le comptable ; donner son accord : la société ; télétransmettre : le cabinet lié ; noter un dépôt fait hors de PILIQI : le comptable ou le propriétaire).
      - [DTV23] Un comptable, cabinet lié ou expert-comptable déclaré, voit dans le dossier la TVA de la société, quand elle a « TVA en temps réel » et que son lien ou sa déclaration couvre tous les établissements de la société et lui accorde « Charges : voir, ajouter, saisir et valider » ; sinon, la page lui montre la TVA des seuls établissements et charges qu'il voit, « sans le report du crédit de TVA », le message du crédit sans le montant ni le bouton, et il ne note aucune CA3 ; partout où une règle dit « qui voit la TVA de la société », un comptable l'est à ces seules conditions (décision de Claude).
    - [DTV24] Elle porte le bloc du crédit de TVA, la CA3 de la période et ses lignes, avec son échéance et ce que veut dire chaque ligne, les étapes de son circuit quand un comptable la prépare, puis les CA3 de l'année, télétransmises ou notées, et le bouton qui en note une, les mêmes avec ou sans comptable.
    - [DTV25] Elle mène à la page « Ventes dans l'Union », qui a les mêmes lecteurs (voir « Territoires et ventes hors de France », « État récapitulatif des ventes dans l'Union ») (décision de Claude). Elle mène aussi à la page « Guichet unique (OSS) », qui a les mêmes lecteurs (voir « Guichet unique OSS ») (décision de Claude, option recommandée).

### E-mails, journal d'audit, téléchargements, fichiers reçus

- Exports (EAF77) :
  - [EAF81] Le téléchargement de l'état de la TGCA (PDF ou Excel, « document de travail », nommé selon la règle de la collectivité de Saint-Martin, NIF_TGCA_AAAA_MM) et celui d'un état de la taxe de séjour s'inscrivent au journal d'audit de la société, comme l'état des charges : période, établissement, format, jamais leur contenu.

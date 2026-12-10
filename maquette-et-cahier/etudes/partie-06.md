# Étude de complétude · partie 6 : ventes, paiements, avoirs, caisse sécurisée et clôtures

Faite le 10/12/2026 sur la maquette de la branche `claude/sauvegarde-maquette-cahier` (lue sans rien modifier) :
- les écrans de la partie 6 selon `PARTIES-ET-ECRANS.md` : 004, 030, 043 (Caisse), 007, 033, 046 (Factures), 008, 034, 047 (Avoirs), 009, 035, 048 (Paiements), 010, 049 (Les caisses), 036 (Ma caisse), 011, 050 (Clôtures de caisse), 013, 052 (Caisse sécurisée), 067 (Créer Facture), 068 (Nouvel avoir), 069 (Nouveau paiement), 086 (Ventes de la société), 107 (Les caisses de la société) ;
- les images 004, 007, 008, 009, 010, 011, 013, 036, 043, 067, 068, 069, 086 et 107, vues ; 030, 033, 034, 035, 046, 047, 048, 049, 050 et 052, lues par leur code, qui est celui des écrans de MTR ;
- les écrans d'autres parties qui montrent une vente, un paiement ou une clôture : 001, 028, 040 (tableau de bord), 012, 051 (e-reporting), 014, 053, 108 (téléchargements), 075, lus par leur code pour cette seule donnée ;
- le code : `maquette/demo/app-etab.js` (`pgCaisse`, `pgFactureForm`, `pgFacture`, `pgAvoirForm`, `pgAvoir`, `pgPaiementForm`, `pgPaiement`, `MODES_PAIEMENT`, `A.fenc`, `A.frel`), `app-etab2.js` (`pgReleves`, `cloturesDe`, `pgCloture`, `A.zclot`, `pgRegistre`, `pgEnreg`), `app-listes.js` (`pgFactures`, `pgAvoirs`, `pgPaiements`, `pgClotures`, `LX_PROP`), `app-soc.js` (`socVentes`), `app-fin2.js` (`socVentesShop`), `app-real3.js` (`pgSocCaisses`), `app-dash.js` (`pgEtabDash`) ;
- le cahier : `cahier/2-base-de-donnees` (`partie-06-caisse-et-ventes.md` et ses tables, `sequences_documents`), `cahier/4` (entrées S17, S19, S20, S25, D1, D2, D4, R1, R3, R10, R15, R17, R40, R41, R42, R44, R46, tableau récapitulatif, textes que personne n'a pu relire), `cahier/5-plan-de-construction.md` (lots L20 à L26) ;
- les règles `caisse-et-clotures.md`, `paiements-et-avoirs.md`, `documents-de-vente.md`, `prix-et-tva.md`, `tva-exigible-et-regimes.md`, `facture-electronique.md`, `catalogue.md`, `comptes-et-equipe.md`, `societe-et-etablissements.md`, `inscription-et-verification.md`, `territoires-et-ventes-hors-de-france.md`, `charges-et-tva.md`, `isolation-et-lectures.md`, `ecrans.md`, `outillage.md`, `emails-audit-fichiers.md` ;
- le modèle de l'étude : `etudes/partie-05.md`.

Numéros des écrans : l'étude suit la numérotation de la galerie, celle de la première table de `PARTIES-ET-ECRANS.md`. `ECRANS.md` en a une autre (004, 007, 008, 009, 010, 011, 013, 086 et 107 y sont 027, 005, 006, 007, 008, 009, 011, 038 et 056) ; l'étude la donne entre parenthèses la première fois. Le point discuté D8 de `PARTIES-ET-ECRANS.md` (067) se cite toujours « point discuté D8 de `PARTIES-ET-ECRANS.md` », jamais « D8 » seul.

Repères utilisés dans tout le texte :
- M6.1 à M6.44 pour les manques ;
- D1 à D6 pour les nouvelles décisions de droit, à numéroter par le coordinateur dans `cahier/4` ; une entrée qui existe déjà dans `cahier/4` se cite toujours avec son fichier : « cahier/4 · R40 », « cahier/4 · D4 », jamais un « D4 » seul ;
- Q6.1 à Q6.8 pour les questions à l'éditeur ;
- N6.1 à N6.12 pour les écrans nouveaux à dessiner (N6.9 à N6.12 seulement selon une question) ;
- E6.1 à E6.14 pour l'analyse des écrans existants, qui ne se redessinent pas (décision de l'éditeur du 09/12/2026) : chaque entrée ne liste que ce qui leur manque ;
- F6.1 à F6.16 pour les défauts à proposer à l'éditeur : ce qui est faux, et non manquant, sur un écran existant ;
- C1 à C3 pour les contradictions entre deux textes ;
- [S1] à [S14] pour les sources.

Les parties 7 (devis, envois, relances, ventes hors de France), 8 (activités des établissements), 9 (facture électronique et e-reporting), 11 (tableaux de bord, téléchargements, comptabilité), 12 (livre de police), 21 (données personnelles et effacements) et 23 (paiement en ligne) restent à part : l'étude dit seulement ce que la partie 6 doit leur préparer (fin de la section 3.4).

## 1. En bref

- **La caisse sécurisée, les clôtures, les avoirs et la répartition des encaissements sont bien décidés ; le paiement lui-même face à la loi, la remise du ticket et les écrans de fin de chaîne ne le sont pas.** Les règles fixent le registre signé, le ticket Z de chaque jour, le contenu d'une clôture, le crédit d'un avoir, la TVA de chaque encaissement et la transformation d'un ticket en facture. Il manque le plafond des espèces d'une vente, la date d'un chèque ou d'une carte, le chèque impayé, le ticket remis à la demande, la mention de la garantie légale, et les remboursements que la loi impose, contraires à la règle de l'éditeur.
- **44 manques** : droit 11 (M6.1 à M6.11), besoins des professionnels 9 (M6.12 à M6.20), écrans et états 10 (M6.21 à M6.30), code 14 (M6.31 à M6.44).
- **Les plus lourds :**
  - la caisse accepte n'importe quel montant en espèces, alors que l'établissement répond de l'amende au-delà de 1 000 € (M6.1, D1) ;
  - « Rien n'est jamais remboursé » contredit les remboursements que la loi impose (M6.7, C1, Q6.1) ;
  - la caisse ne propose pas le ticket à la demande et ne connaît ni la garantie légale ni la note d'une prestation hors restauration et hôtellerie (M6.3 à M6.5, D2, D3) ;
  - la maquette ne produit pas de ticket Z le dimanche (F6.1) et sa fiche de clôture compte les factures aux professionnels dans le total (F6.9) ;
  - 086 émet une facture depuis l'espace de la société, contre la règle (F6.3) ;
  - la transformation d'un ticket, les clôtures du mois et de l'exercice, les archives, l'attestation et l'acompte ne sont pas dessinés (M6.21 à M6.25) ;
  - aucune table de la partie 6 n'a d'uuid, et l'acompte n'a pas de table (C3, M6.31, M6.36).
- **6 décisions de droit** (D1 à D6) et 3 compléments (cahier/4 · S25, cahier/4 · D4, cahier/4 · S20) :
  - D1 : une vente de plus de 1 000 € TTC ne se paie pas en espèces, même en partie, paiements additionnés ; 10 000 € pour un client déclaré non résident ; refus, pas avertissement ; les espèces ne se retirent jamais des moyens acceptés ;
  - D2 : ticket remis à la demande (imprimé, ou par e-mail avec l'accord du client) ; d'office pour un bien sous garantie légale ou des services de 25 € TTC ou plus à un particulier ; « Duplicata » après la première impression ;
  - D3 : case « Garantie légale de conformité à mentionner » sur le produit ; mention dans le pied du ticket ou de la facture d'un particulier ;
  - D4 : chèque reçu le jour de sa remise ou de son arrivée par la poste, carte le jour de l'opération, virement le jour du crédit ; chèque impayé contre-passé à la date du rejet, TVA de services minorée ce jour-là ;
  - D5 : titres-restaurant : avertissement le dimanche et un jour férié ; produits admis dans une aide datée ; réforme non publiée, prise à sa date ;
  - D6 : une série par nature de document, par établissement et par année, sans trou, PRÉFIXE-CODE-ANNÉE-NUMÉRO, les préfixes du code existant gardés (FAC, TK, AV, RP, ACC, Z, DEV) et complétés (RAC, IND, CLM, CLE) ; la série suit la nature du document, jamais le seul type du client.
- **8 questions** (Q6.1 à Q6.8), chacune avec mon choix par défaut :
  - Q6.1 : un geste « Rembourser » limité aux cas de la loi, signé et compté à part ;
  - Q6.2 : une remise sur le total, répartie sur les lignes par cumul, au centime ;
  - Q6.3 : un panier mis en attente, repris d'un clic, abandonné à la clôture du jour ;
  - Q6.4 : un comptage facultatif à la fermeture d'une caisse, écart gardé, aucune vente changée ;
  - Q6.5 : pas d'échéancier ; paiements partiels ;
  - Q6.6 : pas de mode hors ligne ; « Encaisser » se rejoue avec le même jeton ;
  - Q6.7 : un ticket de 80 mm imprimé par le navigateur, en plus du PDF A4 ;
  - Q6.8 : pas de pourboire dans PILIQI.
- **Écrans nouveaux à dessiner :** 8 (N6.1 à N6.8), plus 4 selon les questions (N6.9 à N6.12).
- **Écrans existants :** 14 entrées analysées (14 images vues ; les autres écrans lus par leur code, dont 1 fiche en code seul) : 13 incomplètes, 1 hors de la partie (E6.14), aucune complète. Aucun ne se redessine ; on n'y ajoute que ce qui manque.
- **Défauts à proposer à l'éditeur :** 16 (F6.1 à F6.16) : Z absent le dimanche, « magasin », facture émise depuis la société, numéros sans code, « caisse certifiée », clients professionnels seuls dans 069, phrase fausse sur l'acompte, bouton caché au lieu de grisé, factures aux professionnels dans le total de la clôture, garde de l'avoir réglée sur le rôle, format des dates (à vérifier), encadrés « Proposé », « heure de Paris », libellés et numéro du Z.
- **3 contradictions** (C1 à C3) : les remboursements (C1), le ticket d'un client professionnel face à la facture obligatoire (C2, à confirmer), l'absence d'uuid (C3).

## 2. Ce qui est complet

La partie 6 est bien décidée sur la caisse sécurisée, le ticket Z, le contenu d'une clôture, les avoirs et le crédit qu'ils laissent, la répartition des encaissements et la transformation d'un ticket en facture. Ce qui manque touche surtout les règles de la loi sur le paiement lui-même (plafond des espèces des ventes, refus d'un moyen de paiement, date d'un chèque ou d'une carte, chèque impayé), la remise du ticket depuis la loi AGEC, la mention de la garantie légale, les remboursements que la loi impose, et plusieurs écrans jamais dessinés (transformation d'un ticket, clôtures du mois et de l'exercice, archives, attestation, acompte).

| Point | Où c'est décidé | Où c'est dessiné | Conformité |
|---|---|---|---|
| Caisse rapide : douchette, recherche, tableau des produits, une ligne par produit, plusieurs moyens de paiement pour une vente, monnaie à rendre calculée | `documents-de-vente.md` (« Une ligne par produit »), `paiements-et-avoirs.md` | 004, 030, 043 | Moyens de paiement incomplets (M6.27) |
| Caisse sécurisée dans tout établissement, même quand la loi ne l'exige pas ; caisse personnelle de chaque vendeur et du propriétaire qui vend ; une caisse à la fois par compte | `caisse-et-clotures.md`, `comptes-et-equipe.md` ; cahier/4 · D1, cahier/4 · R40 | 004, 010, 036, 107 | CGI, art. 286, I, 3° bis (lois n° 2026-103 et n° 2026-534) ; CIBS L. 216-40 (cahier/4 · R40, cahier/4 · S17) |
| Ticket Z de chaque jour du calendrier, même à zéro, dès la première vente ; clôture par un bouton ou d'elle-même après minuit, jours manqués rattrapés ; plus aucune vente jusqu'à minuit après la clôture | `caisse-et-clotures.md` | 011, 050 | La maquette saute les dimanches (F6.1) |
| Contenu d'une clôture du jour, calculé une fois et jamais recalculé ; grands totaux | `caisse-et-clotures.md` ; cahier/4 · R3 | Fiche d'une clôture, en code seul, incomplète (E6.7, F6.9) | BOI-TVA-DECLA-30-10-30 (cahier/4 · S17, cahier/4 · R3) |
| Clôtures signées du mois et de l'exercice, archive de l'exercice gardée dix ans, restitution au format de l'administration | `caisse-et-clotures.md` ; cahier/4 · R3, cahier/4 · R40 ; plan L26 | Non (N6.5, N6.6) | Le format de restitution n'est pas publié le 10/12/2026 (cahier/4 · R40) |
| Registre signé et chaîné ; journal des événements (abandons, lignes retirées, baisses de prix avant validation, clôtures) | `caisse-et-clotures.md` ; plan L20 | 013, 052 | — |
| Attestation individuelle de l'éditeur par établissement, volet 2 ; « caisse sécurisée », jamais « certifiée » | `caisse-et-clotures.md` ; cahier/4 · S17 ; plan L26 | Non (N6.7) ; « certifiée » dans le code de `socVentesShop` (F6.5) | Loi n° 2026-103, art. 125 (cahier/4 · S17) |
| Pas de mode formation | `caisse-et-clotures.md` | — | — |
| Une facture émise ne change jamais et se corrige par un avoir ; l'avoir garde une ligne par ligne corrigée et imprime les documents qu'il rectifie | CLAUDE.md (rappels) ; `documents-de-vente.md` (modèle M6-b) | 068, fiche d'un avoir | Document rectificatif qui désigne la facture initiale (annexe II au CGI, art. 242 nonies A, cité par cahier/4 · S20) |
| Facture rectificative après correction de l'identité du vendeur | `societe-et-etablissements.md` (SIREN) | — | Toute autre erreur se corrige par un avoir total puis une nouvelle facture : deux gestes qui existent (068, 067) |
| Mentions d'une facture : identité, client et adresses, référence de commande, date de la livraison ou de la prestation, catégorie, option pour les débits, mentions de TVA au CIBS ; à un professionnel, pénalités de trois fois le taux légal, indemnité de 40 €, « pas d'escompte » | `documents-de-vente.md` ; cahier/4 · R41, cahier/4 · D2 | 067 (incomplet, E6.9), PDF M6-b et P1 | Code de commerce, L. 441-9 et L. 441-10 ; annexe II au CGI, art. 242 nonies A (cahier/4) |
| Échéance et délais (0 à 60 jours, fin de mois jusqu'à 45 jours ; entités publiques) | `documents-de-vente.md` ; cahier/4 · R44 | 067, 025 (partie 7) | Code de commerce, L. 441-10 ; code de la commande publique, R. 2192-10 et R. 2192-11 |
| Paiements : modes, parts égales au total à la caisse, monnaie rendue sur les seules espèces, jamais plus que le restant dû, date de réception bornée, contre-passation, crédit réimputé | `paiements-et-avoirs.md` | 004, 069, fiche d'un paiement | Titres-restaurant et chèques-vacances absents des écrans (M6.27) ; date d'un chèque à fixer (M6.6, D4) |
| Rien n'est remboursé ; le crédit d'un avoir s'impute ; l'avoir au client comptoir vaut bon d'avoir | `paiements-et-avoirs.md`, `catalogue.md` | 008, 068, 004 | Contraire à la loi dans les cas où elle impose un remboursement (M6.7, C1, Q6.1) |
| Acomptes : facture d'acompte ou reçu d'acompte « RAC », TVA à l'encaissement, régularisation sur la facture finale | `documents-de-vente.md`, `prix-et-tva.md`, `facture-electronique.md` ; cahier/4 · S20 | Non (N6.8) ; 067 dit le contraire (F6.7) | Arrhes : complément de cahier/4 · S20 |
| TVA exigible : biens à la livraison, services à chaque encaissement, répartition gardée à chaque événement, retard compté sur la déclaration en cours | `tva-exigible-et-regimes.md` ; cahier/4 · S19 | — (aucun écran) | BOI-TVA-BASE-20-20 [S3, lue] ; date d'un chèque et d'une carte : D4 |
| Remise par ligne, sous l'autorisation « accorder des remises et fixer le prix d'un service » ; une ligne par produit | `prix-et-tva.md`, `documents-de-vente.md` | 004, 067 | Remise sur tout le panier : Q6.2 |
| Transformer un ticket en facture | `documents-de-vente.md` ; cahier/4 · R10 ; plan L24 | Non (N6.1, N6.2 ; marque G1 du plan L24) | Client professionnel : C2 |
| Note du restaurant et de l'hôtel dès 25 € TTC ou sur demande | `documents-de-vente.md` ; cahier/4 · D4 | — | L'arrêté vaut pour toute prestation de services (M6.5, complément de cahier/4 · D4) |
| Paiement en ligne | `paiements-et-avoirs.md` ; cahier/4 · R17 | — | Partie 23 |
| Demandes répétées : un jeton par geste de la liste de la règle | `paiements-et-avoirs.md` | — | Gestes nouveaux à ajouter à la liste (M6.41) |
| Ni carte cadeau ni bon d'achat | `catalogue.md` | — | — |
| Prix affichés TTC, prix de référence d'une réduction | Étude de la partie 5 (Q5.8 ; ses sources [S5] et [S6]) | — | Rien de propre à la partie 6 |
| Arrondi : tout au centime, monnaie rendue au centime | CLAUDE.md (centimes) ; `paiements-et-avoirs.md` (parts égales au total) | 004 (« Monnaie à rendre ») | Aucun arrondi des espèces en France ; la proposition européenne n'est pas adoptée [S12] |
| Vendeur figé sur chaque vente ; le propriétaire ne vend que là où il a coché « Je vends moi-même ici » | `comptes-et-equipe.md`, `cabinets.md` | 004, 010 | Garde de l'avoir réglée sur le rôle (F6.10) |
| Aucune opération commerciale réelle avant la validation de la société, ni avant le choix du régime de TVA, ni sans numéro TGCA à Saint-Martin | `inscription-et-verification.md`, `societe-et-etablissements.md` | Aucun état dessiné (E6.1) | — |
| Établissement fermé, cédé, société suspendue : lecture seule, clôtures et e-reporting qui continuent | `societe-et-etablissements.md`, `caisse-et-clotures.md` | Aucun état dessiné (E6.1, E6.6) | — |
| Calendrier du territoire de l'établissement ; instants en UTC | `outillage.md`, `caisse-et-clotures.md` | 107 dit « l'heure de Paris » (F6.13) | — |

## 3. Ce qui manque

Chaque manque dit ce qui manque, puis où l'étude le traite : décision de droit (D), question à l'éditeur (Q), écran nouveau (N), fonctionnalité à ajouter à un écran existant (E), défaut (F), contradiction (C), tables et gestes (section 3.4).

### 3.1 Droit

- **M6.1 · Le plafond des espèces ne vaut, dans les règles, que pour les rachats.** cahier/4 · S25 fixe le plafond de 1 000 € pour ce que l'établissement paie (rachats, dépôt-vente). Rien ne dit ce que l'établissement peut recevoir en espèces pour une vente. Or le plafond vaut dans les deux sens : 1 000 € quand le client a son domicile fiscal en France ou agit pour son activité professionnelle, 10 000 € pour un client sans domicile fiscal en France qui n'agit pas pour son activité (15 000 € quand celui qui reçoit est une personne de L. 561-2 du code monétaire et financier) [S1, lue]. Le plafond s'apprécie sur le montant global de la dette, paiements partiels additionnés [S5]. Le créancier répond de l'amende avec le débiteur [S5]. Le règlement européen contre le blanchiment plafonne à 10 000 € les paiements en espèces à un commerçant dans toute l'Union à partir du 10/07/2027 [S6]. La caisse de la maquette accepte n'importe quelle part en espèces. → D1, complément de cahier/4 · S25, E6.1, E6.3, E6.11.
- **M6.2 · Rien ne dit que les espèces ne se refusent pas, ni quels moyens un établissement accepte.** Refuser des billets et des pièces qui ont cours légal est une contravention, sauf motifs précis (billets abîmés, plus de cinquante pièces, faux suspecté, devise) ; un commerçant peut refuser le chèque ou la carte s'il l'affiche [S2, lue]. Les règles listent les modes sans dire si un établissement peut en retirer. → D1, N6.4.
- **M6.3 · Rien ne dit quand le ticket se remet.** Depuis le 01/08/2023, le ticket de caisse ne s'imprime plus d'office : il se remet à la demande du client ; le commerçant l'affiche ; le ticket envoyé par e-mail demande l'accord du client [S7]. Le décret garde quatre exceptions, dont les tickets qui doivent porter la garantie légale de conformité, qui « continueront à être imprimés et remis au consommateur systématiquement » [S7]. La caisse de la maquette encaisse sans rien proposer. → D2, N6.3.
- **M6.4 · La garantie légale de conformité ne se mentionne nulle part.** Le ticket ou la facture remis au consommateur pour les biens listés par décret (électroménager, informatique, téléphonie, image et son, entre autres) mentionne l'existence et la durée de la garantie légale de conformité [S8]. Ni le catalogue ni les documents n'en parlent ; un établissement qui vend des téléphones (MTR dans la démonstration) en a besoin. → D3 ; la partie 5 porte la case du produit.
- **M6.5 · La note n'est due, dans les règles, qu'au restaurant et à l'hôtel.** L'arrêté n° 83-50/A impose une note pour toute prestation de services d'au moins 25 € TTC, avant le paiement, et sur demande en dessous, avec le nom du client sauf s'il s'y oppose, la date et le lieu de la prestation et le décompte détaillé [S9]. `documents-de-vente.md` et cahier/4 · D4 ne la disent qu'au restaurant et à l'hôtel. Un réparateur, un coiffeur, un pressing la doivent aussi. → Complément de cahier/4 · D4 ; D2 (remise d'office).
- **M6.6 · La date d'un chèque reste « à relire au lot », celle d'une carte n'est pas dite, et le chèque impayé n'a pas de chemin.** Pour la TVA des services, le jour de la remise d'un chèque fait l'exigibilité (en main propre, la remise ; par la poste, la réception) ; un virement compte au crédit du compte ; un chèque impayé n'a jamais rendu la TVA exigible, et la correction se fait sur la déclaration suivante [S3, lue]. Aucun texte lu ne fixe le jour d'un paiement par carte (cahier/4 le range dans les textes non relus). La contre-passation existe, sans motif « Chèque impayé ». → D4.
- **M6.7 · « Rien n'est jamais remboursé » contre les remboursements que la loi impose.** Quand un bien non conforme ne peut être ni réparé ni remplacé, le consommateur obtient la résolution de la vente et le remboursement du prix, dans les quatorze jours, par le même moyen de paiement que le sien, sauf accord exprès pour un autre ; un avoir ne peut pas lui être imposé ; une affiche « ni repris ni échangé » est sans effet sur les garanties légales [S4, lue]. D'autres cas existent : arrhes rendues au double, rétractation d'une vente à distance ou hors établissement (partie 7), retard de livraison. La règle de l'éditeur interdit tout remboursement. → C1, Q6.1, N6.9.
- **M6.8 · Un versement d'avance à un consommateur est, sauf clause contraire, des arrhes.** Le code de la consommation qualifie d'arrhes les sommes versées d'avance, sauf stipulation contraire : le consommateur peut se dédire en les perdant, le professionnel en rendant le double [S10]. PILIQI ne connaît que l'acompte (cahier/4 · S20), dont la question « arrhes gardées » reste ouverte. Sans clause, l'acompte de PILIQI est juridiquement des arrhes. → Complément de cahier/4 · S20.
- **M6.9 · Titres-restaurant : les jours, les produits et la réforme.** Les titres ne s'utilisent ni le dimanche ni un jour férié, sauf décision de l'employeur pour ses salariés qui travaillent ces jours-là ; la dérogation qui leur fait payer tout produit alimentaire finit le 31/12/2026 ; une proposition de loi qui les dématérialise et les ouvre au dimanche a été votée par l'Assemblée nationale le 12/10/2026, puis modifiée par le Sénat : elle n'est pas définitivement adoptée le 10/12/2026 [S11]. Seul le plafond journalier est une règle (cahier/4 · D4, point 3). → D5.
- **M6.10 · Le ticket d'un client professionnel.** `documents-de-vente.md` dit que « les tickets restent possibles » pour un professionnel. La loi impose une facture pour toute vente à un assujetti ou à une personne morale (CIBS L. 216-30, ancien CGI 289, I, 1, a et b, cité par cahier/4 · S20), et cette facture devient électronique à l'émission pour les PME à partir du 01/09/2027 [S13]. → C2 ; ce que la partie 9 reçoit (section 3.4).
- **M6.11 · Les séries de numérotation ne sont listées nulle part.** Les règles nomment la série des factures (qui porte la facture d'acompte), « RAC », « ACC », celle du reçu d'indemnité et le ticket Z ; elles ne disent ni la série des tickets, ni celle des avoirs, ni celle des reçus de paiement, ni la forme commune d'un numéro. Le code existant (`TypeDocument`, `DocumentNumberingService`) a déjà FAC, TK, AV, Z, RP (reçu de paiement), ACC et DEV, sous la forme « TK-LYON1-2026-000001 », six chiffres, une série par établissement, par type et par année ; il choisit la série d'une vente par le type de son client (`Facture::serie()` : professionnel, FAC ; sinon, TK), alors que les règles connaissent la facture d'un particulier (modèle P1) et le ticket qui devient facture. La maquette montre « TK-MTR-2027-000… », « Z-MTR-2027-0258 », « REC-… » et, dans l'espace de la société, « F2027-0208 » (F6.4, F6.16). La loi veut un numéro unique, d'une séquence chronologique et continue, sur une ou plusieurs séries (annexe II au CGI, art. 242 nonies A, cité par cahier/4 · S20). → D6.

### 3.2 Besoins des professionnels

- **M6.12 · Une remise sur tout le panier.** « 10 % sur tout », « je vous fais 50 € de moins » : la règle ne connaît que la remise d'une ligne, et chaque vente se calcule ligne par ligne. → Q6.2.
- **M6.13 · Mettre une vente de côté.** Le client qui a oublié un article, la file qui attend : rien ne permet de garder un panier pour servir le suivant. `paniers_caisse` existe sans état « en attente ». → Q6.3, N6.11.
- **M6.14 · Fond de caisse, comptage et écarts.** Le relevé d'une caisse personnelle compte ce qui a été encaissé, jamais ce qui est dans le tiroir. Le commerçant veut savoir s'il manque de l'argent, sans que cela change une vente. → Q6.4, N6.10.
- **M6.15 · Un échéancier de paiement.** Une facture payable en trois fois : seule l'échéance unique existe ; les paiements partiels sont permis. → Q6.5.
- **M6.16 · Vendre sans connexion.** Une coupure d'Internet arrête la caisse. → Q6.6.
- **M6.17 · Un ticket imprimé au comptoir.** Les comptoirs impriment sur papier de 80 mm ; la règle veut un PDF en vraie page A4, jamais réduite. → Q6.7, N6.12.
- **M6.18 · Les pourboires.** Au restaurant, le client ajoute un pourboire, souvent par carte. La règle veut des parts égales au total. → Q6.8.
- **M6.19 · Retrouver un ticket au comptoir.** Le client revient avec son ticket pour un échange, une facture ou un duplicata : la caisse n'a qu'un bouton « Retour d'un ticket », qui ouvre « Nouvel avoir ». Le plan L24 attend cette recherche (marque G1). → N6.2.
- **M6.20 · Réimprimer un document.** La règle dit qu'une réimpression porte « Duplicata » ; aucune fiche n'a de bouton « Réimprimer ». → E6.3.

Besoins qui appartiennent à d'autres parties, la partie 6 ne leur fermant rien :

| Besoin | Partie | Ce qui existe déjà |
|---|---|---|
| Relances des factures dues | 7 (« Relances », 027 et 065, geste `relance.envoyer`) | `documents-de-vente.md`, `catalogue.md` (le client comptoir ne se relance jamais) |
| Lettrage | 16 (cabinet) | `facture-electronique.md` : pour les ventes de PILIQI, la répartition des encaissements est la seule base ; le lettrage ne sert qu'aux ventes faites hors de PILIQI |
| Export pour le comptable, journal des ventes | 11 (téléchargements par période, comptabilité de la société) et 14 (lectures du cabinet) | La partie 6 garde des montants figés et des totaux du jour (M6.39) |
| Ventes par vendeur | 11 (`tableau-de-bord.md`, « Vendeurs ») | Le vendeur est figé sur chaque vente et chaque caisse personnelle |
| Paiement en ligne d'une facture | 23 | `paiements-et-avoirs.md`, cahier/4 · R17 |

### 3.3 Écrans et états

- **M6.21 · « Transformer en facture » n'est pas dessiné.** La règle et cahier/4 · R10 sont écrites ; la fiche d'un ticket n'a pas le bouton et la caisse ne retrouve pas un ticket (marque G1 du plan L24). → N6.1, N6.2, E6.3.
- **M6.22 · Les clôtures du mois et de l'exercice ne sont pas dessinées.** Le plan L26 les attend dans 011 et 050. → N6.5.
- **M6.23 · L'archive de l'exercice et sa restitution ne sont pas dessinées.** → N6.6.
- **M6.24 · L'attestation de l'établissement et son volet 2 ne sont pas dessinés.** cahier/4 · S17 et le plan L26 les décrivent. → N6.7.
- **M6.25 · L'acompte n'a ni écran ni table.** cahier/4 · S20 le décide ; 067 dit encore qu'il « ne s'enregistre pas encore » (F6.7) ; `cahier/2` n'a pas de table d'acomptes. → N6.8, M6.36.
- **M6.26 · La fiche d'une clôture ne montre pas ce que la règle y met.** Ni les ventes aux particuliers par taux et leur net, ni les lignes sur la marge, ni les acomptes, ni les factures aux professionnels pour information, ni les débours, la taxe de séjour et les dépôts, ni le crédit d'avoir utilisé, ni la liste des documents, ni l'aperçu de l'e-reporting ; deux grands totaux sur une douzaine. → E6.7, F6.9.
- **M6.27 · Les titres-restaurant et les chèques-vacances manquent à tous les écrans de paiement.** `MODES_PAIEMENT` ne connaît que les espèces, la carte, le chèque, le virement et le prélèvement ; la règle en fait des modes. → E6.1, E6.5, E6.11.
- **M6.28 · La caisse ne montre aucun de ses refus.** Société non validée, régime de TVA à choisir, numéro TGCA à saisir à Saint-Martin, journée clôturée, établissement en lecture seule, compte sans l'autorisation de vendre, propriétaire sans « Je vends moi-même ici », caisse déjà ouverte ailleurs : aucun état n'est dessiné. → E6.1.
- **M6.29 · Le relevé d'une caisse ne sépare pas ce que la règle sépare.** Les espèces payées pour les rachats et les dépôts de garantie se comptent à part ; le paiement en ligne n'entre dans aucune caisse personnelle. → E6.6.
- **M6.30 · Le reçu de paiement n'a ni aperçu ni bouton.** La règle donne un reçu en PDF à chaque encaissement et à chaque contre-passation faits après l'émission ; la fiche d'un paiement montre son numéro sans le PDF. → E6.5.

### 3.4 Pour le lot du code

Ce que le code de PILIQI devra créer, en plus du plan (lots L20 à L26). Rien ne s'ajoute à la base JavaScript de la maquette, qui est arrêtée. Chaque table d'un établissement utilise `BelongsToEtablissement` ; chaque référence vers une table d'un établissement est une clé composée vers l'unicité (`etablissement_id`, `id`) ; chaque table nouvelle ou changée entre dans `php artisan app:verifier-isolation` (protocole, points 2 et 6).

**Principe commun des documents de vente, des paiements et des clôtures.** Chaque ticket, facture, avoir, acompte, paiement, reçu, panier et clôture :
- a un `uuid` tiré au hasard, seule désignation qui sort de la base (`isolation-et-lectures.md`, C3) ;
- se relit dans l'établissement actif, par son uuid, avant toute écriture, et son client avec lui (protocole, point 2) ;
- se calcule en centimes, une seule fois, ligne par ligne, sans jamais recalculer un montant enregistré ;
- s'écrit dans la transaction signée qui le numérote et l'inscrit au registre ;
- inscrit chaque geste au journal des événements de l'établissement et, pour les réglages, au journal d'audit, avec la valeur avant et après, et garde `cree_par` et `cree_par_nom` figés.

| Repère | Table ou colonne | Ce qui manque | Isolation | Unicités | Jeton |
|---|---|---|---|---|---|
| M6.31 | `factures`, `lignes_facture`, `avoirs`, `lignes_avoir`, `paiements`, `recus_paiement`, `clotures_caisse`, `clotures_caisse_personnelles`, `clotures_periodes`, `paniers_caisse`, `devis`, `bordereaux_detaxe` | Colonne `uuid` (C3). | Existante | `uuid` unique dans toute la base | — |
| M6.32 | `factures` | `nature_document` (`ticket`, `facture`, `facture_acompte`, `facture_situation`, `facture_rectificative`), contrainte de base : la table n'a pas cette colonne, et le code existant déduit la série du type du client (D6) ; `facturation_adresse`, `facturation_complement`, `facturation_code_postal`, `facturation_ville`, `facturation_pays` et `reference_commande` figées (cahier/4 · R41) ; `statut_client` figé (cahier/4 · R42) ; émetteur figé (identité de la société, assurance) ; `option_debits` et `categorie_operation` figées ; `remise_ticket` (`imprime`, `envoye`, `aucun`, `d_office`) et `imprime_le` (D2, duplicata) ; `jeton`. | Existante | Nouvelle : (`etablissement_id`, `nature_document`, `numero`) | Celui de l'émission |
| M6.33 | `lignes_facture`, `lignes_avoir` | `garantie_legale` (booléen recopié du produit, figé, D3) ; `eco_contribution_ttc` et `copie_privee_ttc` (M5.50 de l'étude de la partie 5) ; `nature_ligne` (bien, service, débours, taxe de séjour, marge) déjà lue par la répartition. | Existante | — | Ceux de l'émission |
| M6.34 | `paiements` | `uuid` ; `mode_paiement` contraint à la liste fermée (`especes`, `carte_bancaire`, `cheque`, `virement`, `prelevement`, `titre_restaurant`, `cheque_vacances`, `paiement_en_ligne`) ; `cloture_caisse_id` (clé composée), écrit à la clôture du jour qui le compte ; `saisi_le` (instant), à côté de `recu_le` (jour) ; `motif_contre_passation` (liste de D4) et `motif_texte` ; `client_non_resident` (booléen, espèces au-delà de 1 000 €, D1). | Existante | — | Celui du paiement ou de la contre-passation |
| M6.35 | `clotures_caisse` | Une colonne par grand total de la règle (TTC net et absolu ; TTC et TVA par taux, en table fille `clotures_caisse_taux` ; marge ; acomptes ; débours ; taxe de séjour ; dépôts ; indemnités ; encaissements par mode ; crédits d'avoir ; remboursements de détaxe ; selon Q6.1, remboursements), écrites une fois, jamais recalculées ; `cloture_precedente_id` (clé composée) ; `empreinte`. | Existante | (`etablissement_id`, `date_cloture`) existante | Celui de la clôture du jour |
| M6.36 | `acomptes` (nouvelle, S20) | id, uuid, `etablissement_id`, `devis_id`, `paiement_id`, `document_id` (facture d'acompte ou reçu « RAC »), `verse_le`, `montant_ttc` ; table fille `acomptes_taux` (part et TVA de chaque taux, gardées). | `BelongsToEtablissement` ; (`etablissement_id`, `devis_id`) → `devis`, (`etablissement_id`, `paiement_id`) → `paiements` | (`etablissement_id`, `paiement_id`) | Celui de l'émission et du paiement |
| M6.37 | `paniers_caisse` | `etat` (`en_cours`, `en_attente`, `encaisse`, `abandonne`) ; `libelle` (nom donné au panier mis en attente) ; `mis_en_attente_le` ; `abandonne_le` et `motif_abandon` (selon Q6.3). | Existante | (`etablissement_id`, `jeton`) | Le jeton du panier |
| M6.38 | `comptages_caisse` (nouvelle, selon Q6.4) | id, uuid, `etablissement_id`, `cloture_caisse_personnelle_id`, `fond_de_caisse`, `especes_comptees`, `especes_attendues`, `ecart`, `compte_par`, `compte_par_nom`, `compte_le`, `note`. Ajout seul. | `BelongsToEtablissement` ; (`etablissement_id`, `cloture_caisse_personnelle_id`) | (`etablissement_id`, `cloture_caisse_personnelle_id`) | Celui du comptage |
| M6.39 | `totaux_ventes_jour` (nouvelle) | id, `etablissement_id`, `jour` (calendrier du territoire), `vendeur_id` (nul pour l'établissement), TTC et HT nets, nombre de tickets, de factures et d'avoirs, encaissé par mode. Tenue dans la transaction de chaque émission, paiement et avoir. Le tableau de bord (partie 11) et 107 la lisent (`developpement.md`, vitesse). | `BelongsToEtablissement` | (`etablissement_id`, `jour`, `vendeur_id`) | — (écrite par les gestes) |
| M6.40 | `remboursements` (nouvelle, selon Q6.1) | id, uuid, `etablissement_id`, `avoir_id`, `paiement_origine_id`, `mode`, `montant`, `motif` (liste fermée de Q6.1), `rembourse_le`, `cloture_caisse_id`. Ajout seul. | `BelongsToEtablissement` ; clés composées vers `avoirs` et `paiements` | (`etablissement_id`, `id`) | Celui du remboursement |
| M6.41 | Jetons | La liste fermée de `paiements-et-avoirs.md` ne porte ni l'impression d'un ticket (qui marque le duplicata suivant), ni les réglages de la caisse, ni la signature du volet 2, ni, selon les questions, la mise en attente d'un panier, le comptage et le remboursement. Les ajouter est un complément de la règle, à soumettre à l'éditeur avec les questions. | — | — | Voir le tableau ci-dessous |
| M6.42 | Tâches planifiées | Voir la liste ci-dessous. | Chaque tâche filtre par établissement | — | — |
| M6.43 | `app:verifier-isolation` | Voir la liste ci-dessous. | — | — | — |
| M6.44 | Concurrence | Voir la liste ci-dessous. | — | — | — |

**Gestes de la partie 6 : ceux que le plan a déjà et ceux à y ajouter.** Chacun a sa garde, son jeton quand il écrit, et son entrée au journal des événements ou au journal d'audit ; la note dit « déjà au plan » quand un lot de L20 à L26 l'a :

| Geste | Écran | Jeton | Note |
|---|---|---|---|
| `ticket.remettre` (imprimer, envoyer, aucun) | N6.3 | oui (impression : M6.41 ; envoi : « envoi ») | La première impression est l'original, les suivantes portent « Duplicata » ; l'e-mail n'est jamais gardé sur le client comptoir (D2). |
| `ticket.rechercher` | N6.2 | non (lecture) | Dans l'établissement actif seulement ; le refus ne dit jamais qu'un numéro existe ailleurs. |
| `ticket.transformer` | N6.1 | oui (déjà dans la règle) | Déjà au plan L24 (G1) ; il attend son écran. Gardes : créer un avoir et émettre une facture ; refus de la règle. |
| `document.reimprimer` | E6.3 | oui (M6.41) | « Duplicata » déjà au plan L21 ; à ajouter : le bouton et le jeton. |
| `acompte.encaisser` | N6.8 | oui (« émission » et « paiement ») | Au plan L21 et L22, marqué « À revoir » (cahier/4 · S20) ; désigne un devis ; refus au-delà du plafond des espèces (D1). |
| `paiement.contre_passer` avec motif | E6.5 | oui (déjà dans la règle) | Déjà au plan L22 ; à ajouter : les motifs de D4 et la date du rejet. |
| `caisse.reglages.modifier` | N6.4 | oui (M6.41) | Les espèces ne se désactivent jamais (D1). |
| `cloture.archive.telecharger`, `cloture.archive.verifier` | N6.6 | non | Téléchargement déjà au plan L26 ; à ajouter : la vérification. Journal d'audit (période, établissement, format). |
| `attestation.telecharger`, `attestation.volet2.signer` | N6.7 | signature : oui (M6.41) | Déjà au plan L26 ; à ajouter : le jeton de la signature. Volet 2 : le propriétaire qui a validé la société, mot de passe redemandé. |
| `panier.mettre_en_attente`, `panier.reprendre` | N6.11 | oui (M6.41) | Selon Q6.3 ; abandonné à la clôture du jour, inscrit au journal des événements. |
| `caisse.compter` | N6.10 | oui (M6.41) | Selon Q6.4 ; ne change aucune vente. |
| `avoir.rembourser` | N6.9 | oui (M6.41) | Selon Q6.1 ; autorisation nouvelle « Rembourser un client ». |
| Choix « Imprimer / Pas de ticket » avant validation, filtres, onglets, bulles « i », aperçu du ticket | Toutes | non | Affichage seul, sans appel au serveur ; la recherche et la page suivante appellent le serveur. |

**M6.42 · Tâches planifiées** (chacune filtre explicitement par établissement, protocole, point 2) :
- la clôture automatique après minuit (règle existante) abandonne aussi, selon Q6.3, les paniers mis en attente du jour, chacun inscrit au journal des événements ;
- les clôtures du mois et de l'exercice, au lendemain de leur dernière clôture du jour (règle existante) ;
- chaque nuit : `totaux_ventes_jour` comparée aux documents et aux paiements du jour, un écart alertant l'éditeur ; contrôle des séries (D6) : aucun trou, aucun doublon, par établissement, nature et année ;
- chaque nuit : la chaîne du registre de chaque établissement vérifiée (plan L20), un maillon rompu alertant l'éditeur.

**M6.43 · `app:verifier-isolation`** : ajouter `acomptes`, `acomptes_taux`, `totaux_ventes_jour`, `clotures_caisse_taux` et, selon les questions, `comptages_caisse` et `remboursements` ; vérifier les colonnes `uuid` ; vérifier qu'aucun paiement ne vise une clôture, un document ou un client d'un autre établissement ; qu'aucun acompte ne vise un devis d'un autre établissement ; qu'aucune clôture ne désigne une clôture précédente d'un autre établissement ; qu'aucun remboursement ne vise un avoir ou un paiement d'un autre établissement.

**M6.44 · Concurrence** (groupe `concurrence`) :
- deux encaissements du même panier ne font qu'un ticket (jeton du panier) ;
- deux caisses de l'établissement qui encaissent au même instant reçoivent deux numéros qui se suivent, sans trou (verrou de `sequences_documents`) ;
- la clôture du jour pendant une vente : la vente passe avant la clôture et y entre, ou elle est refusée avec « La journée est clôturée : la caisse rouvre demain. » ;
- deux paiements en espèces simultanés sur la même facture de 900,00 € puis 200,00 € de plus : le document se verrouille, le second voit le cumul ;
- deux transformations du même ticket ne font qu'une facture ;
- deux contre-passations du même paiement n'en font qu'une ;
- selon Q6.3, un panier en attente repris sur deux postes ne s'ouvre que sur un ;
- selon Q6.1, deux remboursements du même avoir ne rendent jamais plus que son crédit.

**Tests à ajouter à ceux du plan** (le plan en liste déjà pour L20 à L26) :
- espèces : vente de 1 000,00 € TTC payée en espèces : permise ; vente de 1 000,01 € : la part en espèces refusée, même de 10,00 € ; facture de 1 500,00 € avec un acompte de 500,00 € en espèces : refusé ; client déclaré non résident, vente de 9 999,99 € en espèces : permise, 10 000,01 € : refusée ; client professionnel : la case de non-résident ne s'affiche pas ; un réglage qui désactive les espèces : refusé (D1) ;
- ticket : panier sans service ni bien sous garantie : aucune impression d'office ; téléphone vendu à un particulier : ticket remis d'office avec la mention ; prestation de 24,99 € : à la demande ; prestation de 25,00 € : d'office ; téléphone vendu à un professionnel : pas de mention ; seconde impression : « Duplicata » ; double clic sur « Imprimer » : un seul original (D2, D3) ;
- dates : chèque reçu par la poste le 02/03 pour une réparation, saisi le 03/03 : TVA de mars ; chèque impayé rejeté le 10/04 alors que mars est déclaré : TVA minorée sur la déclaration d'avril, facture de nouveau due ; contre-passation datée avant le paiement : refusée (D4) ;
- titres-restaurant : un dimanche, avertissement sans refus ; 30,00 € en titres sur une vente : avertissement du plafond ; aucune monnaie rendue sur un titre (D5) ;
- séries : premier ticket de 2028 : « TK-MTR-2028-000001 » ; avoir numéroté dans sa propre série ; transaction d'émission annulée : aucun numéro perdu (D6) ;
- acompte : devis de 1 000,00 € TTC à 20 %, acompte de 300,00 € : TVA 50,00 € (cahier/4 · S20) ; reçu « RAC » qui imprime « Les sommes versées d'avance sont des acomptes » (complément de cahier/4 · S20) ;
- clôture : un dimanche sans vente : ticket Z à zéro ; une facture à un professionnel : comptée pour information, hors du net des particuliers ; la fiche liste chaque document et ouvre le sien (E6.7) ;
- isolation : un ticket, une facture, un avoir, un paiement, une clôture, un panier, un acompte d'un autre établissement n'existent pas (« Page introuvable. ») ; la recherche d'un numéro d'un autre établissement répond « Aucun ticket de cet établissement ne porte ce numéro. » ; une fiche désignée par un `id` : introuvable ; 086 et 107 ne montrent que les établissements de la portée de la personne ; un compte d'un cabinet n'ouvre aucun écran de cette partie dans un établissement ;
- concurrence : M6.44 ;
- navigateur : chaque geste de N6.1 à N6.8 (et N6.9 à N6.12 selon les questions), chaque fonctionnalité ajoutée aux écrans existants (E6.1 à E6.14), chaque défaut corrigé (F6.1 à F6.16).

**Ce que la partie 6 prépare pour les autres parties.** Rien de ces parties ne se code ici ; la partie 6 seulement ne leur ferme rien :
- partie 7 : l'acompte désigne toujours un devis (N6.8) ; le devis à un particulier imprime la clause d'acompte (complément de cahier/4 · S20) ; les relances lisent le restant dû et le motif « Chèque impayé » ; l'annulation du bordereau de détaxe se place sur la fiche du ticket (marque G10 du plan L24) ; la rétractation d'une vente à distance passe par le remboursement de Q6.1 ;
- partie 8 : la caisse d'un établissement « Restauration » demande « Sur place » ou « À emporter » ; le relevé et la clôture comptent à part les dépôts de garantie, la taxe de séjour, les débours et la retenue de garantie ; les arrhes d'une réservation restent une question (complément de cahier/4 · S20) ;
- partie 9 : la clôture du jour porte l'aperçu de l'e-reporting ; la nature du document (M6.32) et le statut du client figé décident du circuit ; le ticket d'un client professionnel attend C2 ;
- partie 11 : `totaux_ventes_jour` (M6.39), le vendeur figé et les séries (D6) servent au tableau de bord, aux ventes par vendeur, au journal des ventes et aux téléchargements par période ;
- partie 12 : le relevé compte à part les espèces payées pour les rachats, sous le plafond de cahier/4 · S25 ; les lignes sur la marge ont leur grand total ;
- partie 21 : l'adresse e-mail tapée pour un ticket, la déclaration de non-résident et les traces techniques du journal des événements entrent dans la liste des données et leur durée ;
- partie 23 : le paiement en ligne n'entre dans aucune caisse personnelle et porte l'identifiant de l'événement du prestataire.

## 4. Décisions de droit

Six décisions nouvelles, D1 à D6, prêtes à copier dans `cahier/4-a-faire-verifier-par-un-professionnel.md` sous les numéros que le coordinateur leur donnera (les repères D1 à D6 de cette étude sont locaux). Elles suivent les rubriques demandées : Question, Décision de Claude, Pourquoi, Ce que PILIQI fait, Sources, État. Suivent trois compléments d'entrées existantes (cahier/4 · S25, cahier/4 · D4, cahier/4 · S20) et les lignes du tableau récapitulatif. Les remboursements que la loi impose contredisent une décision de l'éditeur : ils ne sont pas tranchés ici, mais soumis à l'éditeur (C1, Q6.1).

### Texte de D1

```markdown
## D1 · Payer une vente en espèces : plafond, client non résident, espèces jamais refusées

**Question.** Jusqu'à quel montant une vente se paie-t-elle en espèces, et un établissement peut-il retirer un moyen de paiement de sa caisse ?

**Décision de Claude : une vente dont le TTC dépasse 1 000,00 € ne se paie pas en espèces, même en partie, ses acomptes et ses paiements additionnés ; le plafond passe à 10 000,00 € quand le vendeur déclare, à l'encaissement, un client sans domicile fiscal en France qui n'agit pas pour son activité professionnelle ; la caisse refuse, elle n'avertit pas. Les espèces ne se retirent jamais des moyens acceptés ; la carte, le chèque, le virement, les titres-restaurant et les chèques-vacances se retirent dans les réglages de la caisse.**

**Pourquoi**

- Une dette ne se paie pas en espèces au-delà de 1 000 € quand le débiteur a son domicile fiscal en France ou agit pour les besoins d'une activité professionnelle ; au-delà de 10 000 € quand il n'a pas son domicile fiscal en France et n'agit pas pour une activité professionnelle (15 000 € quand celui qui reçoit est une personne de L. 561-2 du code monétaire et financier) (L. 112-6 et D. 112-3).
- Le plafond s'apprécie sur le montant global de la transaction : tous les règlements partiels d'une dette de plus de 1 000 € se font par chèque, virement ou carte. cahier/4 · S25 retient déjà cette lecture pour les rachats.
- L'amende peut atteindre 5 % des sommes payées en espèces, et le débiteur et le créancier sont solidairement responsables de son paiement (L. 112-7) : l'établissement qui encaisse la risque. Un avertissement ne le protège pas ; un refus, si.
- Le règlement (UE) 2024/1624 plafonne à 10 000 € les paiements en espèces reçus par un commerçant dans toute l'Union à partir du 10/07/2027, un État pouvant garder un plafond plus bas. Le plafond de 1 000 € reste ; celui de 15 000 € ne survivrait pas. PILIQI retient 10 000 € pour tout client non résident : il ne sait pas si l'établissement est une personne de L. 561-2, et ce plafond reste valable après le 10/07/2027.
- Refuser des billets et des pièces qui ont cours légal est une contravention (code pénal, R. 642-3), sauf motifs : devise étrangère, billets abîmés, plus de cinquante pièces, faux suspecté, monnaie impossible à rendre. Le chèque et la carte peuvent se refuser si le commerçant l'affiche.

**Ce que PILIQI fait**

1. Deux paramètres datés : 1 000,00 € ; 10 000,00 € pour un client déclaré non résident. 1 000,00 € tout rond reste permis.
2. Le montant comparé est le TTC de la vente : le ticket, la facture, ou le devis et sa facture finale pour leurs acomptes. Un crédit d'avoir qui règle une partie ne baisse pas ce montant.
3. Au-delà, toute part en espèces est refusée : à la caisse dès la saisie, puis par le serveur à l'encaissement ; de même sur « Encaisser » d'une facture, sur « Nouveau paiement » et sur l'acompte d'un devis. Message : « Au-delà de 1 000 € TTC, une vente ne se paie pas en espèces, même en partie (code monétaire et financier, L. 112-6). Choisissez un autre moyen de paiement. »
4. La caisse et l'encaissement d'un document d'un particulier ou du client comptoir portent la case « Client sans domicile fiscal en France, qui n'achète pas pour son activité professionnelle (justificatif vu) ». Cochée, le plafond est de 10 000,00 € ; la case se garde avec le paiement et s'inscrit au journal des événements ; elle ne s'affiche jamais pour un client professionnel. PILIQI ne garde ni copie ni numéro de la pièce.
5. Les espèces sont toujours un moyen accepté ; les réglages de la caisse (N6.4) retirent les autres, avec l'aide « Affichez dans votre établissement les moyens de paiement que vous n'acceptez pas. » La bulle des espèces dit : « Les espèces ont cours légal : elles ne se refusent pas, sauf billets abîmés, plus de cinquante pièces ou faux suspecté. »
6. PILIQI ne compte ni les billets ni les pièces : les motifs de refus restent ceux du vendeur.
7. Règles : à écrire dans `paiements-et-avoirs.md` (nouvelle rubrique « Espèces ») et `caisse-et-clotures.md` (« Réglages de la caisse ») ; renvoi dans `achats-et-stock.md` (« Les espèces », cahier/4 · S25).

**Sources**

- Réponse du ministre à la question écrite n° 11601 de l'Assemblée nationale, JO du 07/05/2024, page 3642 (seuils de D. 112-3) : lue le 10/12/2026.
- justice.fr, moyens de paiement qu'un commerçant peut refuser (L. 112-5 et R. 112-5 du code monétaire et financier, R. 642-3 du code pénal) : lue le 10/12/2026.
- BOI-CF-CPF-30-30 (montant global de la transaction) et L. 112-7 du code monétaire et financier (amende, solidarité du débiteur et du créancier) : résumés (le PDF du BOFiP n'a pas pu être lu ; Légifrance refuse la lecture automatique, 403, le 10/12/2026).
- Règlement (UE) 2024/1624, art. 80 : résumé.
- cahier/4 · S25.

**État.** Décision prise le 10/12/2026 (étude de complétude de la partie 6). Règles à compléter. Maquette à mettre à jour (E6.1, E6.3, E6.11, N6.4). À faire confirmer : que le crédit d'avoir ne baisse pas le montant comparé ; que le plafond de 10 000 € convient à tout client non résident ; que le refus plutôt que l'avertissement convient. Réponse d'un professionnel : en attente.
```

### Texte de D2

```markdown
## D2 · Remettre le ticket : à la demande, sauf la garantie légale et la note d'une prestation

**Question.** La caisse imprime-t-elle le ticket d'elle-même, et quand doit-elle le remettre sans attendre la demande du client ?

**Décision de Claude : la caisse ne remet le ticket que si le client le demande, imprimé ou par e-mail ; elle le remet d'office dans deux cas, à un particulier ou au client comptoir : la vente porte un bien dont le ticket doit mentionner la garantie légale de conformité (D3), ou elle porte des prestations de services pour 25,00 € TTC ou plus, le ticket valant alors la note.**

**Pourquoi**

- Depuis le 01/08/2023, l'impression et la distribution systématiques des tickets de caisse et de carte sont interdites, sauf demande du client (code de l'environnement, L. 541-15-10). Le commerçant affiche cette règle. Il ne peut pas refuser d'imprimer un ticket demandé, même après en avoir envoyé une copie électronique ; l'envoi électronique demande l'accord du client.
- Le décret garde des exceptions, dont les tickets qui doivent mentionner l'existence et la durée de la garantie légale de conformité : ceux-là « continueront à être imprimés et remis au consommateur systématiquement ».
- Toute prestation de services d'au moins 25 € TTC donne lieu à une note, remise avant le paiement ; en dessous, sur demande (arrêté n° 83-50/A du 03/10/1983). Le ticket de PILIQI la vaut (`documents-de-vente.md`, cahier/4 · D4).
- Les cas se combinent ainsi :
  - un panier avec un téléphone, vendu à un particulier : ticket remis d'office, avec la mention de la garantie ;
  - un panier avec une réparation de 60,00 € : ticket remis d'office, qui vaut la note ;
  - un panier avec les deux : un seul ticket, remis d'office, qui porte la mention et vaut la note ;
  - un panier sans l'un ni l'autre : rien d'office ; le ticket sur demande.

**Ce que PILIQI fait**

1. Après « Encaisser », la fenêtre « Ticket » (N6.3) propose « Imprimer », « Envoyer par e-mail » et « Pas de ticket », ce dernier choisi par défaut.
2. Pour une vente à un particulier ou au client comptoir qui porte un bien coché « Garantie légale de conformité » ou des lignes de service pour 25,00 € TTC ou plus en tout, la fenêtre n'a plus « Pas de ticket » : « Imprimer » est choisi par défaut, « Envoyer par e-mail » reste possible si le client le demande ; une phrase dit pourquoi : « Ticket remis d'office : il porte la garantie légale de conformité. » ou « Ticket remis d'office : il vaut la note d'une prestation de 25 € ou plus. »
3. Une vente à un professionnel n'a ni mention de garantie ni note d'office.
4. L'e-mail ne part qu'à l'adresse que le client donne. Pour le client comptoir, elle ne sert qu'à cet envoi, gardée avec l'envoi comme preuve, jamais sur une fiche ni pour une autre communication.
5. La fenêtre garde le choix fait avec le ticket (`imprime`, `envoye`, `aucun`, `d_office`). La première impression est l'original ; toute impression suivante, depuis la fiche du ticket ou la caisse, porte « Duplicata » (`caisse-et-clotures.md`).
6. Une facture faite hors de la caisse ne passe pas par cette fenêtre : son PDF reste sur sa fiche, s'imprime ou s'envoie.
7. L'aide de la caisse rappelle l'affichage : « Affichez dans votre établissement que le ticket est remis à la demande. »
8. Règles : à écrire dans `caisse-et-clotures.md` (« Documents »), `documents-de-vente.md` (note) et `emails-audit-fichiers.md` (envoi d'un ticket).

**Sources**

- Code de l'environnement, L. 541-15-10 ; décret n° 2022-1565 du 14/12/2022, modifié par le décret n° 2023-237 du 31/03/2023 ; fiches de la DGCCRF sur la fin de l'impression systématique des tickets : résumés (economie.gouv.fr refuse la lecture, 403, le 10/12/2026).
- Arrêté n° 83-50/A du 03/10/1983 : résumés (service-public.fr en maintenance le 10/12/2026).
- cahier/4 · D4.

**État.** Décision prise le 10/12/2026 (étude de complétude de la partie 6). Règles à compléter. Maquette à mettre à jour (E6.1, N6.3). À faire confirmer : que la note de l'arrêté n° 83-50/A entre dans les exceptions du décret, ou en dehors de son champ, ce qui permet de l'imprimer d'office ; qu'une note envoyée par e-mail, avec l'accord du client, suffit ; la liste exacte des quatre exceptions du décret, non lue. Réponse d'un professionnel : en attente.
```

### Texte de D3

```markdown
## D3 · Mentionner la garantie légale de conformité sur le ticket et la facture

**Question.** Quand le ticket ou la facture doivent-ils mentionner la garantie légale de conformité, et comment PILIQI le sait-il ?

**Décision de Claude : chaque produit porte la case « Garantie légale de conformité à mentionner », que la société coche pour les biens que liste le décret ; tout ticket, toute facture et tout avoir à un particulier ou au client comptoir qui portent un tel produit impriment la mention, une fois, dans le pied, en marquant les lignes concernées.**

**Pourquoi**

- Le ticket de caisse ou la facture remis au consommateur mentionne l'existence et la durée de la garantie légale de conformité pour les biens listés par décret : électroménager, informatique, téléphonie, image et son, entre autres (code de la consommation, L. 211-2 ; décret n° 2021-609 du 18/05/2021).
- La garantie légale de conformité dure deux ans à compter de la délivrance du bien (L. 217-3 et suivants) ; pour un bien d'occasion, la présomption d'antériorité du défaut est d'un an, et la mention se relit au lot qui la code.
- La mention ne vise que le consommateur ; pour un bien vendu à distance ou hors établissement, le document n'a pas à la rappeler, mais l'imprimer ne nuit pas.
- PILIQI ne sait pas quel produit entre dans la liste : la société le dit.

**Ce que PILIQI fait**

1. La fiche d'un produit suivi en stock et celle d'un article fabriqué portent la case « Garantie légale de conformité à mentionner », décochée par défaut, avec la bulle : « Cochez-la pour un appareil électroménager, un ordinateur, un téléphone, une tablette, un téléviseur, un appareil photo ou de son, et les autres biens que liste le décret. » (partie 5).
2. La ligne recopie la case, figée à l'émission.
3. Le pied d'un ticket, d'une facture ou d'un avoir à un particulier ou au client comptoir qui porte une telle ligne imprime une fois : « Garantie légale de conformité : 2 ans à compter de la délivrance du bien (articles L. 217-3 et suivants du code de la consommation). » ; les lignes concernées portent un repère.
4. Le ticket est alors remis d'office (D2).
5. La mention d'un objet d'occasion (partie 12) attend la relecture de sa durée.
6. Règles : à écrire dans `catalogue.md` (case du produit) et `documents-de-vente.md` (mention).

**Sources**

- Code de la consommation, L. 211-2 et D. 211-7, décret n° 2021-609 du 18/05/2021, L. 217-3 et suivants : résumés (Légifrance refuse la lecture automatique, 403, le 10/12/2026 ; fiches de la DGCCRF refusées) ; date d'entrée en vigueur et mot à mot de la mention non lus.
- inc-conso.fr, garanties légales : lue le 10/12/2026.

**État.** Décision prise le 10/12/2026 (étude de complétude de la partie 6). Règles à compléter. Maquette à mettre à jour (fiche d'un produit de la partie 5, PDF du ticket). À faire confirmer : la liste des biens et le mot à mot de la mention ; la durée pour un objet d'occasion. Réponse d'un professionnel : en attente.
```

### Texte de D4

```markdown
## D4 · Jour de réception d'un paiement selon son mode, et chèque impayé

**Question.** Quel jour un chèque, un paiement par carte ou un virement sont-ils reçus, et que devient un chèque impayé ?

**Décision de Claude : un chèque est reçu le jour où il est remis à l'établissement (en main propre) ou le jour où il arrive par la poste ; un paiement par carte, le jour de l'opération ; un virement, le jour où il arrive au crédit du compte de la société ; des espèces, un titre-restaurant ou un chèque-vacances, le jour où ils sont remis. Un chèque impayé se contre-passe à la date de son rejet, avec le motif « Chèque impayé » : la TVA de services qu'il avait rendue exigible diminue ce jour-là.**

**Pourquoi**

- Pour la TVA des services, exigible à l'encaissement : un chèque remis en main propre est encaissé le jour de sa remise, un chèque envoyé par la poste le jour de sa réception ; un virement, le jour où le compte du prestataire est crédité.
- Un chèque impayé n'a pas rendu la TVA exigible : la taxe déjà déclarée s'impute sur une déclaration suivante.
- Aucun texte lu ne fixe le jour d'un paiement par carte : le jour de l'opération est celui où le client a payé et où le paiement ne se révoque plus. cahier/4 range « le moment de l'encaissement d'un paiement par carte en ligne » parmi les textes non relus.
- La règle dit déjà qu'un encaissement compte au mois de sa date de réception, et qu'un montant d'un mois déclaré compte sur la déclaration en cours (`tva-exigible-et-regimes.md`) : D4 ne fixe que la date.

**Ce que PILIQI fait**

1. « Reçu le » vaut aujourd'hui à la caisse, toujours. Hors de la caisse, il est proposé à aujourd'hui, avec une bulle par mode : « Chèque : le jour où il vous est remis, ou celui où il arrive par la poste. » ; « Virement : le jour où il arrive sur votre compte. » ; « Carte : le jour de l'opération. » Les bornes de la règle restent (au plus tard le jour de la saisie, au plus tôt la date du document).
2. La contre-passation choisit un motif : « Chèque impayé », « Paiement par carte contesté », « Virement rejeté », « Erreur de saisie », « Autre » (texte exigé). Sa date est celle du rejet : jamais après aujourd'hui, jamais avant le paiement.
3. Ses effets sont ceux de la règle : la répartition des encaissements se refait à sa date, la TVA de services diminue ce mois-là, ou sur la déclaration en cours quand ce mois est déclaré ; la clôture du jour de sa saisie la déduit ; le document redevient dû, et le crédit disponible du client s'y réimpute.
4. Les frais de rejet d'un chèque ne se facturent pas d'eux-mêmes : s'ils sont dus, ils se facturent par une vente ordinaire.
5. Règles : à écrire dans `paiements-et-avoirs.md` (« Dates » : remplace « la date à retenir pour un chèque se relit au lot qui le code » ; motifs de la contre-passation).

**Sources**

- BOI-TVA-BASE-20-20-20181107, § 30 à § 60 : lue le 10/12/2026.
- `tva-exigible-et-regimes.md` (« Retard »), cahier/4 · S19.

**État.** Décision prise le 10/12/2026 (étude de complétude de la partie 6). Règles à compléter. Maquette à mettre à jour (E6.3, E6.5, E6.11). À faire confirmer : le jour d'un paiement par carte (opération ou crédit du compte) ; que la date du rejet, et non celle de la saisie, convient pour la contre-passation. Réponse d'un professionnel : en attente.
```

### Texte de D5

```markdown
## D5 · Titres-restaurant : dimanches et jours fériés, produits admis, réforme en cours

**Question.** Que contrôle la caisse quand un client paie en titres-restaurant, et comment PILIQI suit-il les changements annoncés ?

**Décision de Claude : la caisse avertit sans bloquer quand des titres-restaurant paient une vente un dimanche ou un jour férié du territoire, comme au-delà du plafond journalier ; PILIQI ne contrôle pas les produits qu'ils paient, ce que dit son aide, datée ; ces règles sont des paramètres datés, qu'une loi publiée change à sa date sans toucher aux ventes passées.**

**Pourquoi**

- Les titres ne s'utilisent ni le dimanche ni un jour férié, sauf décision de l'employeur au bénéfice des salariés qui travaillent ces jours-là (code du travail, R. 3262-8) : la caisse ne connaît pas cette décision.
- Le plafond journalier est de 25 € (R. 3262-10) ; la caisse avertit déjà sans bloquer (cahier/4 · D4, point 3).
- La dérogation qui permet de payer tout produit alimentaire, directement consommable ou non, finit le 31/12/2026 (loi n° 2025-56). Après, sauf loi nouvelle, ils ne paient que des repas, des préparations alimentaires directement consommables, des fruits et des légumes : le commerçant affilié en répond, et PILIQI ne sait pas classer ses produits.
- Une proposition de loi « moderniser et rééquilibrer le titre-restaurant » a été votée par l'Assemblée nationale le 12/10/2026, puis modifiée par le Sénat en première lecture : elle n'est pas définitivement adoptée le 10/12/2026. Elle prévoirait la fin du papier pour les titres de 2028, l'usage le dimanche et l'usage étendu aux courses.
- Les chèques-vacances n'ont ni plafond journalier ni jour exclu ; comme les titres, ils ne rendent pas de monnaie (`paiements-et-avoirs.md`).

**Ce que PILIQI fait**

1. Paramètres datés, par version des règles : plafond journalier (25,00 €) ; jours exclus (dimanche et jours fériés du calendrier du territoire de l'établissement, jours propres à l'Alsace-Moselle et aux départements d'outre-mer compris) ; texte de l'aide sur les produits admis.
2. Une part en titres-restaurant un jour exclu fait avertir sans refuser : « Les titres-restaurant ne s'utilisent pas le dimanche ni un jour férié, sauf si l'employeur l'a permis à ses salariés qui travaillent ce jour-là. »
3. L'aide du mode, dans les réglages de la caisse (N6.4) : jusqu'au 31/12/2026, « Les titres-restaurant paient tout produit alimentaire. » ; à partir du 01/01/2027, tant qu'aucune loi nouvelle n'est publiée, « Les titres-restaurant ne paient que des repas, des préparations directement consommables, des fruits et des légumes. Vous en répondez. »
4. La loi de réforme, une fois publiée au Journal officiel, entre comme nouvelle version de ces paramètres, à ses dates ; aucune vente passée ne change.
5. Règles : à écrire dans `caisse-et-clotures.md` (« Titres-restaurant et chèques-vacances »).

**Sources**

- Code du travail, R. 3262-8 et R. 3262-10 ; loi n° 2025-56 : résumés (Légifrance refuse la lecture automatique, 403, le 10/12/2026).
- Proposition de loi « moderniser et rééquilibrer le titre-restaurant » : tableau historique du Sénat, lu le 10/12/2026 (le Sénat a modifié le texte ; aucune promulgation trouvée) ; résumés de presse spécialisée pour son contenu.
- cahier/4 · D4.

**État.** Décision prise le 10/12/2026 (étude de complétude de la partie 6). Règles à compléter. Maquette à mettre à jour (E6.1, N6.4). À faire confirmer : la liste des produits admis à partir du 01/01/2027 ; l'adoption, la publication et les dates de la réforme, à relire avant le lot qui code la caisse. Réponse d'un professionnel : en attente.
```

### Texte de D6

```markdown
## D6 · Séries de numérotation des documents de vente et de caisse

**Question.** Combien de séries de numéros PILIQI tient-il pour un établissement, et sous quelle forme ?

**Décision de Claude : chaque nature de document a sa série, par établissement et par année civile du calendrier de l'établissement, continue et sans trou, donnée dans la transaction signée qui l'émet, sous la forme PRÉFIXE-CODE-ANNÉE-NUMÉRO, le numéro sur six chiffres ; les préfixes du code existant se gardent ; la série suit la nature du document (ticket ou facture), jamais le seul type du client.**

**Pourquoi**

- Une facture porte un numéro unique, d'une séquence chronologique et continue ; la numérotation peut se faire sur plusieurs séries quand les conditions d'exercice le justifient (annexe II au CGI, art. 242 nonies A, cité par cahier/4 · S20). Une série par établissement et par nature, l'année dans le numéro, garde chaque numéro unique.
- Un avoir modifie une facture : il se numérote comme elle, dans sa propre série.
- La caisse sécurisée exige que les tickets et les clôtures se suivent sans trou, ce que le registre signé vérifie.
- Les règles nomment déjà la facture d'acompte (série des factures), « RAC », « ACC », le reçu d'indemnité et le ticket Z ; il manque les tickets, les avoirs, les reçus de paiement et la forme commune.
- Le code existant (`TypeDocument`, `DocumentNumberingService`) emploie déjà FAC, TK, AV, Z, RP, ACC et DEV, six chiffres, une suite par établissement, par type et par année du calendrier de l'établissement. Le nouveau code repart de zéro (`developpement.md`) mais reprend les mêmes préfixes et les mêmes six chiffres : une seule convention, que la maquette suit aussi (F6.16).
- Le même code range toute vente à un particulier dans la série TK (`Facture::serie()`). Or les règles font une facture à un particulier (modèle P1), et la transformation d'un ticket en facture doit donner une facture, quel que soit son client : la série se lit sur la nature du document.

**Ce que PILIQI fait**

1. Séries de chaque établissement :
   - FAC : factures, quel que soit le client, factures d'acompte, factures de situation, factures rectificatives ;
   - TK : tickets, à la caisse ou faits hors de la caisse ;
   - AV : avoirs, sur facture comme sur ticket, avoirs d'acompte et avoirs d'annulation compris ;
   - RP : reçus de paiement (préfixe du code existant ; la maquette écrit « REC-… », F6.16) ;
   - RAC : reçus d'acompte (règle existante) ;
   - IND : reçus d'indemnité (série de la règle, préfixe proposé) ;
   - ACC : acceptations en ligne (règle existante) ;
   - Z : tickets Z, numérotés selon l'année de la journée clôturée (règle existante) ;
   - CLM et CLE : clôtures du mois et de l'exercice, préfixes proposés, l'année étant celle de la fin de la période ;
   - DEV : devis (préfixe du code existant), numérotés selon la règle de la partie 7.
2. Forme : « TK-MTR-2027-000123 » ; le code de l'établissement est définitif dès son premier document (règle existante).
3. Le numéro se prend, sous le verrou de `sequences_documents` (établissement explicite), dans la transaction qui émet et signe ; un brouillon n'en a pas ; une transaction annulée ne consomme aucun numéro.
4. L'année est celle du jour d'émission au calendrier de l'établissement : à La Réunion, celle du calendrier de La Réunion, jamais celle de Paris.
5. Chaque nuit, un contrôle vérifie qu'aucune série n'a de trou ni de doublon ; un écart alerte l'éditeur.
6. Toute liste, dans l'établissement comme dans l'espace de la société, montre le vrai numéro (F6.4).
7. Règles : à écrire dans `documents-de-vente.md` (nouvelle rubrique « Numérotation ») et `caisse-et-clotures.md`.

**Sources**

- Annexe II au CGI, art. 242 nonies A, I, 2° et BOI-TVA-DECLA-30-20-20 : résumés, à travers cahier/4 · S20 (Légifrance refuse la lecture automatique, 403, le 10/12/2026).
- `cahier/2`, `sequences_documents` (une suite par établissement, par type et par période) ; code existant : `app/Domain/Facturation/Enums/TypeDocument.php`, `app/Domain/Facturation/Services/DocumentNumberingService.php` (six chiffres), `Facture::serie()`.

**État.** Décision prise le 10/12/2026 (étude de complétude de la partie 6). Règles à compléter. Maquette à mettre à jour (F6.4, F6.16). À faire confirmer : qu'une série par nature et par établissement, remise à un chaque année, convient pour les factures et les avoirs ; qu'une facture à un particulier prend la série FAC. Réponse d'un professionnel : en attente.
```

### Complément de cahier/4 · S25 (à ajouter à l'entrée existante)

- **Ce que PILIQI fait, nouveau point :** « Le plafond vaut aussi pour ce que l'établissement reçoit d'une vente : voir D1 de l'étude de la partie 6. »
- **Questions au professionnel, à compléter par :** « Le règlement (UE) 2024/1624 fait-il tomber, à partir du 10/07/2027, le plafond de 15 000 € de D. 112-3 pour un créancier mentionné à L. 561-2 ? »
- **État, à compléter par :** « Complétée le 10/12/2026 (étude de complétude de la partie 6). »

### Complément de cahier/4 · D4 (à ajouter à l'entrée existante)

- **Ce que PILIQI fait, point 4, à compléter par :** « La note est due pour toute prestation de services à un particulier de 25 € TTC ou plus, pas seulement au restaurant et à l'hôtel (réparation, coiffure, nettoyage, conseil…) : le ticket ou la facture de PILIQI la vaut, et la caisse la remet d'office (D2 de l'étude de la partie 6). Elle porte la date de sa rédaction, le nom et l'adresse de l'établissement, le nom du client s'il le donne (champ facultatif de la fenêtre « Ticket »), la date et le lieu de la prestation (l'établissement, ou le lieu de l'intervention), le décompte détaillé et les totaux HT et TTC ; PILIQI garde le document dix ans. »
- **Questions au professionnel, à compléter par :** « La note de l'arrêté n° 83-50/A s'imprime-t-elle d'office malgré l'interdiction de l'impression systématique des tickets ? Une note envoyée par e-mail, avec l'accord du client, suffit-elle ? »
- **État, à compléter par :** « Complétée le 10/12/2026 (étude de complétude de la partie 6). »

### Complément de cahier/4 · S20 (à ajouter à l'entrée existante)

- **Ce que PILIQI fait, nouveau point :** « Tout versement d'avance d'un particulier est un acompte, jamais des arrhes : le devis à un particulier, le reçu d'acompte et la facture d'acompte impriment « Les sommes versées d'avance sont des acomptes (code de la consommation, L. 214-1). » ; PILIQI n'offre pas les arrhes, qui laissent chaque partie se dédire, le consommateur en les perdant, le professionnel en rendant le double ; un acompte que le professionnel doit rendre suit Q6.1 de l'étude de la partie 6. »
- **Questions au professionnel, à compléter par :** « La clause qui fait des sommes versées d'avance des acomptes suffit-elle sur le devis et le reçu ? Un établissement « Hébergement » ou « Restauration » qui demande des arrhes à la réservation (partie 8) doit-il pouvoir les garder à l'annulation, et avec quelle TVA ? »
- **État, à compléter par :** « Complétée le 10/12/2026 (étude de complétude de la partie 6) ; L. 214-1 et L. 214-2 du code de la consommation lus seulement en résumé. »

### Lignes du tableau récapitulatif

```markdown
| D1 | Payer une vente en espèces | Plus de 1 000 € TTC : aucune espèce, même en partie, paiements additionnés ; 10 000 € pour un client déclaré non résident ; refus, pas avertissement ; espèces jamais retirées des moyens acceptés | `paiements-et-avoirs.md`, `caisse-et-clotures.md`, `achats-et-stock.md` | Décision prise le 10/12/2026 ; règles et maquette à mettre à jour ; réponse en attente |
| D2 | Remettre le ticket | À la demande, imprimé ou par e-mail avec l'accord du client ; d'office pour un bien sous garantie légale ou des services de 25 € TTC ou plus ; « Duplicata » après la première impression | `caisse-et-clotures.md`, `documents-de-vente.md`, `emails-audit-fichiers.md` | Décision prise le 10/12/2026 ; textes lus en résumé ; règles et maquette à mettre à jour ; réponse en attente |
| D3 | Garantie légale de conformité | Case sur le produit ; mention dans le pied du document d'un particulier, lignes marquées | `catalogue.md`, `documents-de-vente.md` | Décision prise le 10/12/2026 ; mot à mot à relire ; réponse en attente |
| D4 | Jour de réception d'un paiement, chèque impayé | Chèque : remise ou arrivée par la poste ; carte : opération ; virement : crédit du compte ; impayé contre-passé à la date du rejet | `paiements-et-avoirs.md` | Décision prise le 10/12/2026 ; jour d'une carte à confirmer ; réponse en attente |
| D5 | Titres-restaurant | Avertissement le dimanche et un jour férié ; produits admis dans l'aide, datée ; réforme non publiée, prise à sa date | `caisse-et-clotures.md` | Décision prise le 10/12/2026 ; réforme à relire ; réponse en attente |
| D6 | Séries de numérotation | Une série par nature, par établissement et par année, sans trou, PRÉFIXE-CODE-ANNÉE-NUMÉRO | `documents-de-vente.md`, `caisse-et-clotures.md` | Décision prise le 10/12/2026 ; règles et maquette à mettre à jour ; réponse en attente |
```

## 5. Questions pour l'éditeur

Huit choix de produit. Le droit est tranché en section 4, sauf les remboursements, qui contredisent une décision de l'éditeur (Q6.1). Chaque question nomme l'écran qu'elle change ; l'option a est mon choix par défaut, qui s'applique si l'éditeur ne répond pas autrement.

### Q6.1 · Rembourser un client quand la loi l'impose ?

**Écran changé.** Avec l'option a, la fiche d'un avoir (E6.4), la fenêtre N6.9, le relevé d'une caisse (E6.6) et la fiche d'une clôture (E6.7).

**Le contexte.**
- La règle de l'éditeur : « Rien n'est jamais remboursé » ; un retour donne un crédit (`paiements-et-avoirs.md`).
- La loi impose un remboursement dans des cas précis : la résolution d'une vente pour défaut de conformité (code de la consommation, L. 217-16 et L. 217-17 : le prix rendu dans les quatorze jours, par le même moyen de paiement, un avoir ne pouvant être imposé) ; les arrhes rendues au double ; la rétractation d'une vente à distance ou hors établissement (partie 7) ; le retard de livraison qui fait résoudre la vente [S4].
- Une affiche « ni repris ni échangé » ne change rien aux garanties légales [S4].
- Aujourd'hui, un commerçant qui rend l'argent le fait hors de PILIQI : sa caisse ne le voit pas, et le crédit reste au client.
- Le mécanisme existe déjà : le remboursement de la détaxe est une opération de caisse à part, signée, chaînée, avec son jeton et son total à part dans la clôture ; le dépôt de garantie rendu sort aussi de la caisse. L'option a l'étend aux seuls cas de la loi.
- L'éditeur a confirmé le 09/12/2026 qu'une facture payée en ligne puis corrigée donne un crédit d'avoir : l'option a ne change rien hors des cas de la loi.

**Les options.**
- **a. Recommandée : un geste « Rembourser » limité aux cas de la loi.** Sur un avoir dont le crédit reste au client, avec un motif d'une liste fermée (« Défaut de conformité », « Rétractation », « Arrhes rendues », « Retard de livraison »), par le moyen du paiement d'origine (espèces de la caisse, carte, chèque, virement), jamais plus que le crédit qui reste ; une autorisation nouvelle « Rembourser un client » ; un jeton ; une ligne du registre signé ; un total à part dans le relevé et la clôture, et un grand total.
  - Conséquences : la règle « Rien n'est jamais remboursé » devient « Rien n'est remboursé, sauf quand la loi l'impose » ; la TVA du crédit diminue au jour du remboursement, comme à son utilisation ; une table `remboursements` (M6.40) ; N6.9 à dessiner.
- **b. Garder la règle.** PILIQI donne un crédit ; un remboursement se fait hors de PILIQI.
  - Conséquences : rien à coder ; le commerçant qui rend l'argent en espèces a un écart de caisse qu'il ne peut pas expliquer, et le crédit reste ouvert ; les conditions générales disent que les remboursements légaux restent les siens.
- **c. Remboursement libre, pour tout avoir.**
  - Conséquences : plus simple pour le commerce, mais ouvre la porte aux remboursements de complaisance que la règle voulait fermer.

### Q6.2 · Une remise sur tout le panier ?

**Écran changé.** Avec l'option a, 004 (une ligne « Remise sur le total » sous les totaux) et 067.

**Le contexte.**
- Seule la remise d'une ligne existe, sous l'autorisation « accorder des remises et fixer le prix d'un service ».
- Toute vente se calcule une fois, ligne par ligne, depuis le TTC (CLAUDE.md, rappels).
- Une remise globale, sans répartition, ferait un document dont la TVA ne se lit plus ligne par ligne.

**Les options.**
- **a. Recommandée : une remise sur le total, en % ou en €, répartie sur les lignes.** La part de chaque ligne se calcule par cumul, au centime, depuis le TTC des lignes, comme les frais d'approche ; chaque ligne garde sa remise, imprimée ; même autorisation que la remise d'une ligne.
  - Conséquences : le calcul reste ligne par ligne ; les lignes sur la marge et les éco-contributions suivent leurs règles (une remise ne réduit pas l'éco-contribution, étude de la partie 5, D7) ; un test par arrondi.
- **b. Pas de remise globale.**
  - Conséquences : rien à coder ; le vendeur remise chaque ligne.

### Q6.3 · Mettre une vente en attente ?

**Écran changé.** Avec l'option a, 004 (bouton « Mettre en attente » et liste « En attente ») et la fenêtre N6.11.

**Le contexte.**
- Le client a oublié un article ; la file attend. `paniers_caisse` existe, avec son jeton.
- Le journal des événements garde déjà les ventes abandonnées.

**Les options.**
- **a. Recommandée : un panier mis en attente, avec un nom libre, repris d'un clic par le même vendeur ou un autre vendeur de l'établissement ;** à la clôture du jour, chaque panier encore en attente est abandonné et inscrit au journal des événements ; un panier en attente ne réserve aucun stock et ne fige aucun prix : repris, il relit les fiches.
  - Conséquences : un état de plus sur `paniers_caisse` (M6.37) ; deux gestes avec jeton (M6.41) ; un test de concurrence.
- **b. Pas de vente en attente.**
  - Conséquences : rien à coder ; le vendeur abandonne la vente et la refait.

### Q6.4 · Fond de caisse, comptage et écarts ?

**Écran changé.** Avec l'option a, 010, 036, 049 (bouton « Compter » à côté de « Fermer ma caisse »), la fenêtre N6.10 et les réglages de la caisse (N6.4).

**Le contexte.**
- Le relevé d'une caisse personnelle compte ce qu'elle a encaissé, jamais ce qui est dans le tiroir.
- Un écart de caisse ne doit jamais changer une vente, un paiement ni une clôture.

**Les options.**
- **a. Recommandée : un comptage facultatif à la fermeture d'une caisse.** Les espèces attendues (fond de caisse de l'établissement + espèces encaissées − espèces payées pour les rachats et les dépôts rendus, et, selon Q6.1, les remboursements) ; les espèces comptées, saisies ; l'écart montré, gardé et inscrit au journal des événements, avec une note ; un fond de caisse fixe dans les réglages de la caisse.
  - Conséquences : une table `comptages_caisse` (M6.38), en ajout seul ; un geste avec jeton (M6.41) ; un écart visible au responsable dans 010.
- **b. Comptage obligatoire avant de fermer.**
  - Conséquences : plus sûr, mais bloque la fermeture automatique à la clôture du jour, qui ne compte rien.
- **c. Pas de comptage.**
  - Conséquences : rien à coder ; le commerçant compte sur papier.

### Q6.5 · Un échéancier de paiement d'une facture ?

**Écran changé.** Aucun avec l'option a ; avec l'option b, 067 et la fiche d'une facture.

**Le contexte.**
- Une facture a une seule échéance ; les paiements partiels sont permis ; le champ « Conditions de paiement » est libre.
- Les relances (partie 7) lisent l'échéance.

**Les options.**
- **a. Recommandée : pas d'échéancier ;** le paiement en plusieurs fois s'écrit dans les conditions de paiement, et chaque paiement partiel s'enregistre.
  - Conséquences : rien à coder ; la relance part à l'échéance unique.
- **b. Un échéancier de dates et de montants sur la facture,** imprimé, chaque date relancée à son tour.
  - Conséquences : une table, la relance par échéance (partie 7), l'e-reporting inchangé.

### Q6.6 · Vendre sans connexion Internet ?

**Écran changé.** Avec l'option a, seulement un état de 004 (« Connexion perdue »).

**Le contexte.**
- La caisse signe chaque ticket au serveur, dans la transaction qui le numérote ; le registre est chaîné.
- Une caisse hors ligne devrait numéroter et signer sur le poste, puis rejoindre la chaîne : un autre logiciel.

**Les options.**
- **a. Recommandée : pas de mode hors ligne.** La caisse dit « Connexion perdue : la vente n'est pas encore enregistrée. Elle le sera dès le retour de la connexion. » ; le panier reste à l'écran (jamais dans le navigateur au-delà de la page) ; « Encaisser » se rejoue avec le même jeton, sans doublon.
  - Conséquences : rien de nouveau à coder ; la page de présentation dit qu'une connexion est nécessaire.
- **b. Un mode hors ligne.**
  - Conséquences : numérotation et signature sur le poste, chaîne à reconstruire, conflits de séries ; très long, et un risque pour la caisse sécurisée.

### Q6.7 · Un ticket de caisse au format 80 mm ?

**Écran changé.** Avec l'option a, la fenêtre « Ticket » (N6.3), les réglages de la caisse (N6.4) et un modèle nouveau (N6.12).

**Le contexte.**
- La règle : le PDF d'un ticket est « une vraie page A4 en portrait, jamais réduite, même pour une seule ligne » (`documents-de-vente.md`).
- Les comptoirs impriment sur des imprimantes thermiques de 80 mm.
- Le choix est de produit, pas de droit : les mentions restent les mêmes.

**Les options.**
- **a. Recommandée : un ticket de 80 mm, imprimé par le navigateur, en plus du PDF A4,** avec les mêmes mentions (en-tête, lignes, récapitulatif par taux, règlements, pied, « Duplicata »), le numéro du ticket en code-barres pour le retrouver (N6.2) ; le PDF A4 reste le document archivé et envoyé.
  - Conséquences : la règle du PDF A4 reste ; un modèle de plus ; aucun pilote d'imprimante (l'impression du navigateur).
- **b. Le PDF A4 seulement.**
  - Conséquences : rien à coder ; le comptoir imprime une page A4.

### Q6.8 · Les pourboires ?

**Écran changé.** Aucun avec l'option a ; avec l'option b, 004 et le relevé (E6.6).

**Le contexte.**
- Au restaurant, le client ajoute souvent un pourboire en payant par carte.
- La règle veut des parts égales au total de la vente ; un pourboire n'est pas une vente.
- Le reversement aux salariés relève de la paie, hors de PILIQI.

**Les options.**
- **a. Recommandée : pas de pourboire dans PILIQI ;** la caisse encaisse le montant de la vente ; un pourboire payé par carte se règle sur le terminal, hors de la vente, ce que l'aide dit.
  - Conséquences : rien à coder ; le pourboire n'apparaît ni dans le relevé ni dans la clôture.
- **b. Une part « Pourboire » hors vente,** gardée à part dans le relevé et la clôture, hors chiffre d'affaires et hors TVA.
  - Conséquences : une règle nouvelle, un grand total de plus, un écart entre l'encaissé et les ventes à expliquer dans la clôture.

## 6. Écrans nouveaux à dessiner, analyse des écrans existants et défauts à proposer

Les écrans nouveaux suivent le style des images acceptées des modules 1 et 2 : cartes à icône, chiffres mis en avant, puces d'état (« Payé », « Dû », « Transformé », « Repris par un avoir », « En attente », « Signée »), filtres en pastilles, menu « ⋯ », peu de texte, explications dans les bulles « i », indigo dans le panneau d'un établissement, vert dans l'espace de la société. Les messages entre guillemets entrent au catalogue. Un geste qui ne change que l'affichage n'appelle jamais le serveur (protocole, point 8).

Accès commun : aucun compte d'un cabinet, aucun expert-comptable déclaré n'ouvre un écran de cette partie dans un établissement d'un client (`cabinets.md`) ; ils lisent les ventes, les paiements et les clôtures depuis le dossier du client (partie 14). Une société non validée, un régime de TVA à choisir, un numéro TGCA à saisir à Saint-Martin refusent toute vente avec le message de leur règle. Une société suspendue, résiliée ou révoquée, un établissement fermé ou cédé lisent ces écrans sans rien écrire, avec le bandeau de leur règle ; les clôtures continuent. Aucun écran ne nomme un autre établissement, sauf 086 et 107 dans l'espace de la société, pour les établissements de la portée de la personne.

### N6.1 · « Transformer en facture » (partie 6, fenêtre depuis la fiche d'un ticket et depuis N6.2)

- **Accès.** Fiche d'un ticket entièrement payé, jamais transformé, jamais repris par un avoir, sans bordereau de détaxe ; pour un compte qui a les autorisations de créer un avoir et d'émettre une facture (le propriétaire seulement s'il a coché « Je vends moi-même ici »). Sinon le bouton ne se montre pas.
- **Contenu.**
  - Le ticket en lecture seule : numéro, date, lignes, total TTC, règlements.
  - « Client » : recherche parmi les clients de l'établissement, ou « Nouveau client » (formulaire de la partie 4) ; l'adresse du client est exigée (cahier/4 · R41).
  - « Votre référence (n° de commande) », facultative.
  - Bulle « i » : « PILIQI émet un avoir d'annulation du ticket, jamais remis au client, puis une facture aux mêmes lignes, payée par cet avoir. La facture porte la date du ticket comme date de la livraison ou de la prestation. »
- **Boutons.** « Transformer en facture » (jeton) ; « Annuler ». Après le geste, la fiche de la facture s'ouvre.
- **États.** « Ce ticket reste dû : encaissez-le d'abord. » ; « Ce ticket est déjà transformé en facture n° <numéro>. » ; « Un avoir reprend déjà ce ticket : il ne se transforme plus. » ; « Ce ticket porte un bordereau de détaxe : il ne se transforme pas. » ; « Ajoutez l'adresse du client sur sa fiche : une facture la porte toujours. » ; client professionnel : la facture suit son circuit (partie 9, C2).

### N6.2 · « Retrouver un ticket » (partie 6, fenêtre de la caisse)

- **Accès.** Caisse (004, 030, 043), bouton « Retrouver un ticket » à la place de « Retour d'un ticket » ; pour qui vend dans l'établissement.
- **Contenu.**
  - « N° du ticket », saisi ou lu à la douchette sur le code-barres du ticket (selon Q6.7) ; ou « Jour » et « Montant TTC » pour un ticket perdu.
  - Le ticket trouvé : numéro, date, vendeur, total TTC, état (« Payé », « Transformé », « Repris par un avoir »), lignes.
- **Boutons.** « Retour d'articles » (ouvre 068 avec le ticket) ; « Transformer en facture » (N6.1) ; « Réimprimer » (« Duplicata ») ; « Envoyer par e-mail » ; « Fermer ».
- **États.** « Aucun ticket de cet établissement ne porte ce numéro. » ; plusieurs tickets du même jour et du même montant : la liste, 10 au plus, la suite au serveur ; boutons grisés selon l'état, avec la bulle qui dit pourquoi.

### N6.3 · « Ticket » (partie 6, fenêtre après « Encaisser », D2)

- **Accès.** Caisse, après chaque encaissement.
- **Contenu.**
  - « Vente encaissée », le total, et la monnaie à rendre en grand.
  - Trois choix : « Imprimer », « Envoyer par e-mail », « Pas de ticket » (par défaut).
  - Remise d'office (bien sous garantie légale ou services de 25 € TTC ou plus, à un particulier ou au client comptoir) : « Pas de ticket » disparaît, « Imprimer » est choisi, et la phrase de D2 dit pourquoi ; pour des services de 25 € TTC ou plus, le champ facultatif « Nom du client sur la note ».
  - « Envoyer par e-mail » : l'adresse, préremplie pour un client qui a une fiche, vide pour le client comptoir.
- **Boutons.** « Valider » ; la fenêtre se ferme et la caisse reprend un panier vide.
- **États.** Adresse invalide ; « L'e-mail n'est pas parti : imprimez le ticket ou réessayez. » ; selon Q6.7, aperçu du ticket de 80 mm.

### N6.4 · « Réglages de la caisse » (partie 6, section des paramètres de l'établissement)

- **Accès.** Paramètres de l'établissement, pour le propriétaire, l'administrateur et le responsable qui modifient les paramètres de l'établissement ; lecture seule pour les autres comptes qui les voient.
- **Contenu.**
  - « Moyens de paiement acceptés » : Espèces (toujours actif, interrupteur grisé, bulle de D1), Carte bancaire, Chèque, Virement, Titres-restaurant, Chèques-vacances.
  - Titres-restaurant : le plafond journalier en vigueur et l'aide sur les produits admis, en lecture seule (D5).
  - Selon Q6.7 : « Ticket imprimé » : « Ticket de caisse (80 mm) » ou « Page A4 ».
  - Selon Q6.4 : « Fond de caisse » (montant) et « Proposer le comptage à la fermeture d'une caisse ».
- **Boutons.** « Enregistrer » (jeton, journal d'audit, journal des événements).
- **États.** Lecture seule ; « Les espèces ne se retirent pas : elles ont cours légal. » si une demande les retire.

### N6.5 · « Clôtures du mois et de l'exercice » (partie 6, onglets de 011 et 050, avec leur fiche)

- **Accès.** Comme 011 : qui voit les clôtures de l'établissement.
- **Contenu.**
  - Onglets « Journées », « Mois », « Exercices ».
  - Liste : numéro (« CLM-MTR-2027-000011 », « CLE-MTR-2027-000001 »), période, première et dernière clôture du jour, nombre de tickets Z, TTC net, puce « Signée ».
  - Fiche : les totaux de la période par taux, les grands totaux à sa fin, la liste de ses tickets Z (chacun ouvre sa fiche), la clôture précédente, l'empreinte et la signature.
- **Boutons.** « Télécharger le PDF » ; « Vérifier la signature » (lecture).
- **États.** Mois en cours : « Ce mois se clôture le lendemain de sa dernière clôture du jour. » ; exercice clos par anticipation (fermeture ou cession de l'établissement) : puce « Fin anticipée ».

### N6.6 · « Archives de la caisse » (partie 6, page depuis 013 et 052)

- **Accès.** Propriétaire, administrateur et responsable de l'établissement qui ont « télécharger les documents par période ».
- **Contenu.** Une ligne par exercice clos : période, archive signée (taille), date de sa production, puce « Intègre » après vérification ; la durée de conservation, dix ans.
- **Boutons.** « Télécharger » (journal d'audit) ; « Vérifier l'archive » ; « Restituer au format de l'administration », grisé tant que le format n'est pas publié, avec la bulle : « Le format de l'administration n'est pas encore publié : PILIQI vous remet son archive signée, dans son format. »
- **États.** Aucun exercice clos : « La première archive se produit à la clôture de votre premier exercice. » ; archive dont la vérification échoue : alerte à l'éditeur, message « Cette archive ne se vérifie pas : l'éditeur est prévenu. »

### N6.7 · « Attestation de la caisse sécurisée » (partie 6, page depuis 013, 052 et « La société » de l'établissement)

- **Accès.** Tout compte qui voit la caisse sécurisée de l'établissement ; la signature du volet 2 au seul propriétaire qui a validé la société par le code du courrier, mot de passe redemandé.
- **Contenu.** L'attestation individuelle de l'éditeur pour cet établissement (SIRET, version de PILIQI, date), conforme au modèle de l'administration ; le volet 2, signé ou à signer ; les articles cités par cahier/4 · S17.
- **Boutons.** « Télécharger l'attestation (PDF) » ; « Signer le volet 2 » (jeton) ; « Télécharger le volet 2 signé ».
- **États.** Volet 2 non signé : puce « À signer » et une ligne de l'« À faire » du propriétaire ; volet 2 signé à la main : « Déposer le volet 2 signé » (fichier reçu, `emails-audit-fichiers.md`).

### N6.8 · « Encaisser un acompte » (partie 6, fenêtre depuis la fiche d'un devis et depuis 069)

- **Accès.** Fiche d'un devis envoyé ou accepté, ou 069 pour un client qui a un devis ; pour qui encaisse dans l'établissement.
- **Contenu.** Le devis (numéro, TTC, acomptes déjà reçus) ; « Montant de l'acompte » ; « Mode » (refus des espèces au-delà du plafond, D1) ; « Reçu le » (D4) ; le document qui naîtra, dit d'avance : « Facture d'acompte » pour un professionnel, « Reçu d'acompte » pour un particulier ; la clause « Les sommes versées d'avance sont des acomptes » (complément de cahier/4 · S20).
- **Boutons.** « Encaisser l'acompte » (jeton) ; « Annuler ».
- **États.** Acompte qui dépasserait le TTC du devis : refus ; devis expiré ou refusé : refus ; paiement reçu avant tout devis : « Créez d'abord le devis qu'il paie, daté d'aujourd'hui. » (cahier/4 · S20, point 6).

### N6.9 · « Rembourser » (partie 6, fenêtre depuis la fiche d'un avoir, seulement si Q6.1 reçoit la réponse a)

- **Accès.** Fiche d'un avoir dont le crédit reste au client, pour qui a « Rembourser un client ».
- **Contenu.** Crédit qui reste ; « Motif » (liste fermée de Q6.1) ; « Montant » (au plus le crédit) ; « Moyen » : celui du paiement d'origine, proposé, un autre seulement avec la case « Le client accepte un autre moyen » ; « Remboursé le ».
- **Boutons.** « Rembourser » (jeton) ; « Annuler ».
- **États.** Espèces sans caisse ouverte : la caisse s'ouvre ; montant au-delà du crédit : refus.

### N6.10 · « Compter la caisse » (partie 6, fenêtre depuis 010, 036 et 049, seulement si Q6.4 reçoit la réponse a)

- **Accès.** Le vendeur pour sa caisse ; le responsable pour la caisse d'un vendeur.
- **Contenu.** Fond de caisse ; espèces encaissées ; espèces payées (rachats, dépôts rendus, remboursements selon Q6.1) ; espèces attendues ; « Espèces comptées » ; écart, en couleur ; « Note ».
- **Boutons.** « Enregistrer le comptage » (jeton), puis « Fermer ma caisse ».
- **États.** Écart nul : puce verte ; écart : puce orange et ligne du relevé marquée.

### N6.11 · « Ventes en attente » (partie 6, panneau de la caisse, seulement si Q6.3 reçoit la réponse a)

- **Accès.** Caisse, bouton « Mettre en attente » et pastille « En attente (n) ».
- **Contenu.** Pour chaque panier : nom donné, vendeur, heure, nombre d'articles, total TTC.
- **Boutons.** « Reprendre » (jeton) ; « Abandonner » (journal des événements).
- **États.** Aucun panier : la pastille disparaît ; panier repris ailleurs : « Ce panier vient d'être repris sur un autre poste. »

### N6.12 · Ticket de caisse de 80 mm (partie 6, modèle d'impression, seulement si Q6.7 reçoit la réponse a)

- **Accès.** Fenêtre « Ticket » (N6.3) et « Réimprimer ».
- **Contenu.** En-tête de l'établissement ; numéro, date et heure, vendeur ; lignes (article, quantité, PU TTC, remise, total TTC, taux) ; récapitulatif par taux ; règlements et monnaie rendue ; mentions du pied (identité, garantie légale, note, option pour les débits, franchise) ; « Duplicata » sur une réimpression ; numéro en code-barres.
- **Boutons.** Ceux de l'impression du navigateur.
- **États.** Saint-Martin : colonne « TGCA » ; Saint-Barthélemy et Saint-Pierre-et-Miquelon : sans taxe, avec la mention de leur règle.

### Analyse des écrans existants (14 entrées : 14 images vues ; les autres écrans lus par leur code, dont 1 fiche en code seul)

Aucun écran existant ne se redessine ; il ne reçoit que la fonctionnalité qui lui manque (décision de l'éditeur du 09/12/2026). Sont analysés : les écrans de la partie 6 selon `PARTIES-ET-ECRANS.md`, tous à l'état (c), « gardés tels quels » ; les fiches en code seul de la partie ; puis les écrans d'autres parties qui montrent une vente, un paiement ou une clôture, pour cette seule donnée. Ce qui est faux est dans les défauts F6.1 à F6.16.

**E6.1 · 004 (ECRANS 027), 030, 043 « Caisse »**

- **Route et partie.** `{"v":"m","g":"MTR","t":"caisse"}` (et VIN, LYO) ; partie 6 ; images 004 et 043 vues, 030 lue par son code.
- **Verdict.** Incomplet.
- **Ce qui manque.**
  - Les titres-restaurant et les chèques-vacances parmi les modes, avec leurs avertissements (D5, M6.27).
  - Le refus de la part en espèces au-delà du plafond, et la case du client non résident (D1).
  - La fenêtre « Ticket » après « Encaisser » (N6.3, D2, D3).
  - « Retrouver un ticket » (N6.2) à la place de « Retour d'un ticket ».
  - Selon les questions : la remise sur le total (Q6.2), « Mettre en attente » (Q6.3, N6.11), l'état « Connexion perdue » (Q6.6).
  - Les états (M6.28) : société non validée, régime de TVA à choisir, numéro TGCA à saisir, journée clôturée (« La journée est clôturée : la caisse rouvre demain. »), établissement en lecture seule, compte sans l'autorisation de vendre, propriétaire sans « Je vends moi-même ici », caisse déjà ouverte ailleurs (« Fermez d'abord votre caisse ouverte sur un autre poste. »).
  - Le repère de la garantie légale sur une ligne (D3) et le « dont » de l'éco-contribution (étude de la partie 5, D7).
  - Pour la partie 8 : « Sur place » ou « À emporter » dans un établissement « Restauration ».
- **Défauts.** F6.2 (« magasin », comme F5.12) ; la vente sans stock gardée par le rôle (F5.15 de l'étude de la partie 5).

**E6.2 · 007 (ECRANS 005), 033, 046 « Factures »**

- **Route et partie.** `{"v":"m","g":"MTR","t":"factures"}` (et VIN, LYO) ; partie 6 ; image 007 vue, 033 et 046 lues par leur code.
- **Verdict.** Incomplet.
- **Ce qui manque.**
  - Un filtre « Nature » : tickets, factures, factures d'acompte, reçus d'acompte (D6, N6.8).
  - La recherche par numéro, pour un ticket.
  - Les puces « Transformé » et « Chèque impayé » (après une contre-passation de ce motif).
  - Les états : liste vide, lecture seule, établissement fermé.
- **Défauts.** F6.12 (encadré « Proposé »).

**E6.3 · Fiche d'une facture ou d'un ticket (code seul, `pgFacture`)**

- **Route et partie.** `{"v":"m","g":"MTR","t":"factures","x":"<id>"}` ; partie 6 ; aucune image.
- **Verdict.** Incomplet.
- **Ce qui manque.**
  - « Transformer en facture » sur un ticket (N6.1).
  - « Réimprimer », qui imprime « Duplicata » (M6.20) ; « Envoyer par e-mail » pour un ticket, à la demande du client.
  - Les acomptes déduits d'une facture finale (cahier/4 · S20).
  - Sur « Encaisser » : les titres-restaurant et chèques-vacances, le refus des espèces au-delà du plafond (D1), la bulle de « Reçu le » par mode (D4).
  - Sur « Contre-passer » : la liste des motifs et la date du rejet (D4).
  - La mention de la garantie légale dans l'aperçu (D3).
  - Pour la partie 7 : « Annuler le bordereau » de détaxe (marque G10 du plan L24).
- **Défauts.** F6.10 (garde de l'avoir).

**E6.4 · 008 (ECRANS 006), 034, 047 « Avoirs », avec la fiche d'un avoir**

- **Route et partie.** `{"v":"m","g":"MTR","t":"avoirs"}` (et VIN, LYO) ; partie 6 ; image 008 vue, 034 et 047 lues par leur code.
- **Verdict.** Incomplet.
- **Ce qui manque.**
  - Un filtre « Nature » : sur ticket, sur facture, avoir d'acompte, avoir d'annulation d'un ticket transformé ; ce dernier ne montre jamais « Reste à utiliser » ni « Bon d'avoir », puisqu'il n'est jamais remis au client.
  - Selon Q6.1 : « Rembourser » sur la fiche (N6.9) et la colonne « Remboursé ».
- **Défauts.** F6.12.

**E6.5 · 009 (ECRANS 007), 035, 048 « Paiements », avec la fiche d'un paiement**

- **Route et partie.** `{"v":"m","g":"MTR","t":"paiements"}` (et VIN, LYO) ; partie 6 ; image 009 vue, 035 et 048 lues par leur code.
- **Verdict.** Incomplet.
- **Ce qui manque.**
  - Les modes titres-restaurant et chèques-vacances dans le filtre et la colonne « Mode » (M6.27).
  - Une colonne « Clôture » (le ticket Z qui compte le paiement) et la caisse personnelle.
  - Le motif de la contre-passation dans la colonne « Correction » (D4).
  - Sur la fiche : « Télécharger le reçu (PDF) » pour un encaissement ou une contre-passation faits après l'émission (M6.30).
  - « Encaisser un acompte » (N6.8).
- **Défauts.** F6.12.

**E6.6 · 010 (ECRANS 008), 049 « Les caisses » ; 036 « Ma caisse »**

- **Route et partie.** `{"v":"m","g":"MTR","t":"releves"}` (et LYO ; VIN pour « Ma caisse ») ; partie 6 ; images 010 et 036 vues, 049 lue par son code.
- **Verdict.** Incomplet.
- **Ce qui manque.**
  - Dans le relevé : les espèces payées pour les rachats et les dépôts de garantie, à part (M6.29) ; la phrase « Les paiements en ligne n'entrent dans aucune caisse. » dans la bulle.
  - Selon Q6.4 : « Compter » (N6.10) et la colonne « Écart ».
  - Les états : journée clôturée, aucune caisse ouverte, lecture seule.
- **Défauts.** F6.8 (bouton caché au lieu de grisé), F6.11 (format des dates, à vérifier), F6.14 (libellé de 036).

**E6.7 · 011 (ECRANS 009), 050 « Clôtures de caisse », avec la fiche d'une clôture (`pgCloture`)**

- **Route et partie.** `{"v":"m","g":"MTR","t":"clotures"}` (et LYO) ; partie 6 ; image 011 vue, 050 et la fiche lues par leur code.
- **Verdict.** Incomplet.
- **Ce qui manque.**
  - Sur la fiche, le contenu de la règle (M6.26) : ventes aux particuliers par taux et leur net, lignes sur la marge à part, acomptes et leur régularisation, factures aux professionnels pour information, débours, taxe de séjour et dépôts à part, encaissements par mode contre-passations déduites, crédit d'avoir utilisé et remboursements de détaxe à part, tous les grands totaux.
  - La liste des documents de la journée, chacun ouvrant sa fiche ; la clôture précédente ; l'empreinte et la signature ; l'aperçu de l'e-reporting (sauf hors des territoires de la TVA, cahier/4 · R40).
  - Les onglets « Mois » et « Exercices » (N6.5) et le lien « Archives » (N6.6).
- **Défauts.** F6.1, F6.9, F6.12, F6.15, F6.16.

**E6.8 · 013 (ECRANS 011), 052 « Caisse sécurisée », avec la fiche d'un enregistrement**

- **Route et partie.** `{"v":"m","g":"MTR","t":"registre"}` (et LYO) ; partie 6 ; image 013 vue, 052 et la fiche lues par leur code.
- **Verdict.** Incomplet.
- **Ce qui manque.**
  - Les liens « Attestation » (N6.7) et « Archives » (N6.6).
  - Les codes d'événements nouveaux : remise du ticket, réimpression, réglages de la caisse, déclaration de non-résident, signature du volet 2 ; selon les questions, panier mis en attente et abandonné, comptage, remboursement.
  - Le résultat de « Vérifier l'intégrité » quand un maillon est rompu : « La chaîne est rompue à l'enregistrement n° <numéro> : l'éditeur est prévenu. »

**E6.9 · 067 « Créer Facture »**

- **Route et partie.** `{"v":"m","g":"MTR","t":"factures","x":"new"}` ; partie 6 (point discuté D8 de `PARTIES-ET-ECRANS.md` : les parties 7 et 8 y ajoutent leurs champs) ; image 067 vue.
- **Verdict.** Incomplet.
- **Ce qui manque.**
  - « Votre référence (n° de commande) », l'adresse de livraison et l'adresse de facturation, modifiables jusqu'à l'émission (cahier/4 · R41).
  - Les acomptes à déduire, quand la facture vient d'un devis (cahier/4 · S20).
  - Selon Q6.2 : la remise sur le total.
- **Défauts.** F6.7 (phrase sur l'acompte).

**E6.10 · 068 « Nouvel avoir »**

- **Route et partie.** `{"v":"m","g":"MTR","t":"avoirs","x":"new"}` ; partie 6 ; image 068 vue.
- **Verdict.** Incomplet.
- **Ce qui manque.**
  - Le motif en liste (« Retour d'articles », « Erreur de prix », « Geste commercial », « Annulation », « Autre » avec texte).
  - Les refus de la règle : ticket déjà transformé, ticket avec un bordereau de détaxe (cahier/4 · R15), document déjà entièrement crédité.
  - L'aperçu de l'imputation du crédit, avant l'émission.
  - L'avoir d'acompte (cahier/4 · S20).

**E6.11 · 069 « Nouveau paiement »**

- **Route et partie.** `{"v":"m","g":"MTR","t":"paiements","x":"new"}` ; partie 6 ; image 069 vue.
- **Verdict.** Incomplet.
- **Ce qui manque.**
  - Les modes titres-restaurant et chèques-vacances (M6.27).
  - La bulle de « Reçu le » par mode (D4) et le refus des espèces au-delà du plafond (D1).
  - Le lien « Encaisser un acompte » (N6.8).
  - Les états : aucun document dû pour ce client ; lecture seule.
- **Défauts.** F6.6 (clients professionnels seulement), F6.11.

**E6.12 · 086 (ECRANS 038) « Ventes » de la société, avec `socVentesShop` (code seul)**

- **Route et partie.** `{"v":"ventes"}` ; partie 6 ; image 086 vue, `socVentesShop` lu par son code.
- **Verdict.** Incomplet.
- **Ce qui manque.**
  - Une colonne « Établissement » et un filtre, limités aux établissements de la portée de la personne.
  - Chaque ligne qui ouvre le document dans son établissement, si la personne y a accès ; sinon la ligne se lit sans lien.
  - Les totaux lus dans `totaux_ventes_jour` (M6.39).
- **Défauts.** F6.3, F6.4, F6.5.

**E6.13 · 107 (ECRANS 056) « Les caisses » de la société**

- **Route et partie.** `{"v":"s","t":"caisses"}` ; partie 6 ; image 107 vue.
- **Verdict.** Incomplet.
- **Ce qui manque.**
  - Pour chaque établissement de la portée : la dernière clôture du jour et sa date, et l'alerte d'un ticket Z manquant.
  - Selon Q6.4 : les écarts de caisse du jour.
- **Défauts.** F6.2, F6.13.

**E6.14 · Écrans d'autres parties qui montrent une vente, un paiement ou une clôture : 001, 028, 040 (tableau de bord), 012, 051 (e-reporting), 014, 053, 108 (téléchargements), 075**

- **Route et partie.** Parties 9 et 11 ; lus par leur code pour cette seule donnée.
- **Verdict.** Hors de la partie 6 ; rien à y ajouter ici.
- **Ce que la partie 6 leur doit.** Les totaux du jour (M6.39), que la tuile « Aujourd'hui » du tableau de bord recalcule aujourd'hui depuis tous les documents du jour (`pgEtabDash`, contraire à `developpement.md`, vitesse : à corriger en partie 11) ; le contenu figé de chaque clôture, que l'e-reporting lit ; la liste des documents d'une période (tickets Z, clôtures du mois, reçus de paiement, reçus d'acompte) pour les téléchargements.

### Défauts à proposer à l'éditeur

Ce qui est faux sur un écran existant, et non manquant. Chaque correction garde l'aspect de l'écran : seuls le texte, la liste ou le comportement en cause changent. Chacune attend l'accord de l'éditeur.

| Repère | Écrans | Ce qui est faux | Source | Proposition |
|---|---|---|---|---|
| F6.1 | 011, 050 (`cloturesDe`, `joursDeVente`, app-etab2.js ; liste vide, app-listes.js) | Aucun ticket Z les dimanches 07, 14, 21 et 28/11/2027 ; la liste vide dit « Chaque journée de vente se clôture ». | `caisse-et-clotures.md` (« chaque jour du calendrier, dimanches et jours de fermeture habituelle compris, […] même à zéro ») | Un ticket Z par jour du calendrier dès la première vente, à zéro un jour sans vente ; « Chaque jour se clôture, même sans vente : par une personne autorisée, ou automatiquement après minuit. » |
| F6.2 | 004, 107 (et tous les panneaux) | « Responsable du magasin de Montreuil », « Charges du magasin » ; 107 : « Magasins », « chaque magasin », « Ouvrir dans le magasin ». | CLAUDE.md, rappels (décision du 07/12/2026) ; F5.12 de l'étude de la partie 5 | « établissement » partout : « Ouvrir dans l'établissement ». |
| F6.3 | 086 (`socVentes`, app-soc.js) | Le bouton « Nouvelle facture » émet une facture depuis l'espace de la société ; le texte dit « Vos factures, émises par la plateforme agréée et comptabilisées automatiquement ». | `societe-et-etablissements.md` (« aucune facture ne s'émet depuis l'espace de la société ») | Retirer le bouton ; « Les ventes de vos établissements. Chaque ligne ouvre son document dans son établissement. » |
| F6.4 | 086 | Les numéros « F2027-0208 » n'ont ni préfixe de série ni code d'établissement. | `societe-et-etablissements.md` (code inséré dans tous les numéros) ; D6 | Le vrai numéro (« FAC-MTR-2027-000208 ») et la colonne « Établissement ». |
| F6.5 | `socVentesShop` (app-fin2.js, code seul) | « Les ventes des caisses certifiées… », « la caisse certifiée envoie son Z » ; bouton « Facture à un professionnel » dans l'espace de la société. | `caisse-et-clotures.md` (« caisse sécurisée », jamais « certifiée ») ; cahier/4 · S17 ; `societe-et-etablissements.md` | « caisse sécurisée » ; retirer le bouton. |
| F6.6 | 069 (`pgPaiementForm`, app-etab.js) | Seuls les clients professionnels se choisissent. | `documents-de-vente.md` (« Émettre et encaisser […] en tout ou en partie » ; « Une vente à un particulier réglée en entier à l'émission n'imprime pas d'échéance ») : une vente à un particulier peut rester due | Tous les clients non archivés qui ont un document dû ; le client comptoir se règle depuis la fiche du document. |
| F6.7 | 067 | « Un acompte reçu avant la facture ne s'enregistre pas encore dans PILIQI. » | `documents-de-vente.md` (« Tout acompte reçu avant la facture s'enregistre ») ; cahier/4 · S20 | Retirer la phrase ; « Encaisser un acompte » sur le devis (N6.8). |
| F6.8 | 010, 049 (`pgReleves`, app-etab2.js) | « Fermer ma caisse » ne se montre que si la caisse est ouverte. | `caisse-et-clotures.md` (toujours visible, grisé avec la bulle « Aucune vente ni encaissement à fermer. ») | Toujours visible, grisé avec la bulle quand rien n'est à fermer. |
| F6.9 | Fiche d'une clôture (`pgCloture`, app-etab2.js) | Les factures aux professionnels entrent dans le total des ventes de la journée. | `caisse-et-clotures.md` (factures aux professionnels « pour information » ; net des particuliers, base de l'e-reporting) | Total des ventes aux particuliers par taux ; factures aux professionnels dans un bloc « Pour information ». |
| F6.10 | Fiche d'une facture ou d'un ticket (`pgFacture`, app-etab.js) | « Avoir » se garde par `D.vente || D.resp || D.prop` : le rôle, pas l'autorisation ; le propriétaire crée un avoir sans avoir coché « Je vends moi-même ici ». | `comptes-et-equipe.md` (autorisations) ; CLAUDE.md, rappels ; F5.15 de l'étude de la partie 5 | Garde par l'autorisation de créer un avoir et, pour le propriétaire, la case. |
| F6.11 | 010 (champ « Journée » en mm/dd/yyyy), 069 (« Reçu le » montré « 12/03/2027 ») | Les dates s'affichent au format américain sur les images. À vérifier : la maquette utilise le champ de date du navigateur (`<input type="date">`), dont le format suit la langue du navigateur qui a fait la capture. | `ecrans.md` (« tout est en français ») | Écrans codés en `lang="fr"`, dates JJ/MM/AAAA ; test en navigateur réglé en français. |
| F6.12 | 007, 008, 009, 011 (`LX_PROP`, app-listes.js) | Encadrés « Proposé : … n'existent pas encore dans PILIQI ». | `nouveau-piliqi.md` ; F5.14 de l'étude de la partie 5 | Les retirer de l'écran codé ; les compteurs, filtres et colonnes restent. |
| F6.13 | 107 | « Les heures sont à l'heure de Paris » : faux pour un établissement d'outre-mer. | `outillage.md` (le calendrier de chaque établissement porte son fuseau) | « Chaque heure est celle de l'établissement. » (faible dans la démonstration, dont les trois établissements sont en métropole). |
| F6.14 | 036 | « Automatique, à la clôture de la journée » pour une caisse fermée par la clôture. | `caisse-et-clotures.md` (« fermée automatiquement ») | « Fermée automatiquement à la clôture de la journée ». |
| F6.15 | 011, 050 (`A.zclot`, app-etab2.js) | La confirmation de « Clôturer la journée » ne compte que les tickets : « N ventes au comptoir pour un total de <montant> ». | `caisse-et-clotures.md` (contenu d'une clôture) | « N ventes à des particuliers, X € TTC ; N factures à des professionnels, pour information. » |
| F6.16 | 011 (image) ; fiche d'un document, tableau « Paiements reçus », colonne « N° du reçu » (`pgFacture`, app-etab.js) | « Z-MTR-2027-0258 » sur quatre chiffres, quand les tickets sont sur six ; le reçu de paiement numéroté « REC-MTR-00012 », sans année et sur cinq chiffres, quand le code existant écrit « RP-… » avec l'année et six chiffres. | D6 ; `DocumentNumberingService` (six chiffres) (faible) | « Z-MTR-2027-000258 » ; « RP-MTR-2027-000001 ». |

### Messages et « À faire » du module

| Texte | Qui le voit | Où | Jamais | Vient de |
|---|---|---|---|---|
| « Au-delà de 1 000 € TTC, une vente ne se paie pas en espèces, même en partie (code monétaire et financier, L. 112-6). Choisissez un autre moyen de paiement. » | Qui encaisse | 004, fiche d'un document, 069, N6.8 | Client déclaré non résident, sous 10 000 € | D1 |
| « Client sans domicile fiscal en France, qui n'achète pas pour son activité professionnelle (justificatif vu) » (case) | Qui encaisse | 004, fiche d'un document | Client professionnel | D1 |
| « Les espèces ont cours légal : elles ne se refusent pas, sauf billets abîmés, plus de cinquante pièces ou faux suspecté. » (bulle) | Qui règle la caisse | N6.4 | — | D1 |
| « Ticket remis d'office : il porte la garantie légale de conformité. » | Qui encaisse | N6.3 | Client professionnel | D2, D3 |
| « Ticket remis d'office : il vaut la note d'une prestation de 25 € ou plus. » | Qui encaisse | N6.3 | Client professionnel | D2, complément de cahier/4 · D4 |
| « L'e-mail n'est pas parti : imprimez le ticket ou réessayez. » | Qui encaisse | N6.3 | — | D2 |
| « Les titres-restaurant ne s'utilisent pas le dimanche ni un jour férié, sauf si l'employeur l'a permis à ses salariés qui travaillent ce jour-là. » | Qui encaisse | 004, fiche d'un document | Autre jour | D5 |
| « Aucun ticket de cet établissement ne porte ce numéro. » | Qui cherche | N6.2 | Aucun autre établissement nommé | `isolation-et-lectures.md` |
| « Ce ticket reste dû : encaissez-le d'abord. » ; « Un avoir reprend déjà ce ticket : il ne se transforme plus. » ; « Ce ticket porte un bordereau de détaxe : il ne se transforme pas. » | Qui transforme | N6.1 | — | `documents-de-vente.md` (texte à valider) |
| « La journée est clôturée : la caisse rouvre demain. » | Qui vend | 004 | — | `caisse-et-clotures.md` (texte à valider) |
| « Fermez d'abord votre caisse ouverte sur un autre poste. » | Qui vend | 004 | Aucun autre établissement nommé | `comptes-et-equipe.md` (texte à valider) |
| « Aucune vente ni encaissement à fermer. » (bulle) | Le vendeur | 010, 036, 049 | — | `caisse-et-clotures.md` |
| « Le format de l'administration n'est pas encore publié : PILIQI vous remet son archive signée, dans son format. » (bulle) | Qui télécharge | N6.6 | Après publication du format | cahier/4 · R40 |
| « Volet 2 de l'attestation à signer » (ligne de l'« À faire ») | Le propriétaire qui a validé la société | « À faire » de l'établissement | Autres comptes ; compte d'un cabinet | cahier/4 · S17 (texte à valider) |
| « La chaîne est rompue à l'enregistrement n° <numéro> : l'éditeur est prévenu. » | Qui vérifie le registre | 013, 052 | — | `caisse-et-clotures.md` (texte à valider) |
| « Créez d'abord le devis qu'il paie, daté d'aujourd'hui. » | Qui encaisse un acompte | N6.8 | — | cahier/4 · S20 (texte à valider) |
| « Connexion perdue : la vente n'est pas encore enregistrée. Elle le sera dès le retour de la connexion. » | Qui encaisse | 004 | — | Q6.6, option a |
| « Ce panier vient d'être repris sur un autre poste. » | Qui reprend | N6.11 | — | Q6.3, option a |

## 7. Contradictions

Seules les contradictions entre deux textes sont ici ; un écran qui contredit une règle est un défaut (F6.3, F6.7). Le protocole veut qu'une contradiction se soumette à l'éditeur : chaque proposition attend son accord.

**C1 · « Rien n'est jamais remboursé » contre les remboursements que la loi impose**

- `paiements-et-avoirs.md` : « Rien n'est jamais remboursé » ; un retour donne un crédit, imputé sur les documents corrigés, puis les plus anciens. CLAUDE.md, rappels : « rien n'est remboursé ».
- Code de la consommation, L. 217-16 et L. 217-17 : en cas de résolution pour défaut de conformité, le professionnel rembourse le prix dans les quatorze jours, par le même moyen de paiement, sauf accord exprès du consommateur pour un autre ; un avoir ne peut pas lui être imposé [S4, lue]. L. 214-1 : les arrhes se rendent au double quand le professionnel se dédit [S10].
- Les règles font déjà sortir de l'argent de la caisse dans deux cas : le remboursement de la TVA au voyageur après le visa d'un bordereau de détaxe, « opération de caisse à part, signée et chaînée », avec son jeton et son total à part dans la clôture (`paiements-et-avoirs.md`, `caisse-et-clotures.md`) ; le dépôt de garantie rendu, compté à part dans le relevé. L'éditeur a confirmé le 09/12/2026 qu'une facture payée en ligne puis corrigée donne un crédit d'avoir, sans remboursement.
- Proposition : Q6.1, option a : un remboursement limité aux cas de la loi, signé, chaîné et compté à part ; la règle et le rappel de CLAUDE.md deviennent « rien n'est remboursé, sauf quand la loi l'impose ».

**C2 · Le ticket d'un client professionnel**

- `documents-de-vente.md`, « Facture à un professionnel » : « Les tickets restent possibles. »
- CIBS L. 216-30 (ancien CGI 289, I, 1, a et b), cité par cahier/4 · S20 : une facture est obligatoire pour une vente à un assujetti ou à une personne morale ; à partir du 01/09/2027, une PME émet ses factures entre assujettis par voie électronique [S13].
- Lecture : la règle veut sans doute dire qu'un établissement dont l'identité légale n'est pas complète vend encore au comptoir ; mais un ticket remis à un client connu comme professionnel, sans facture, ne suit pas la loi. Le client comptoir, anonyme, reste au ticket.
- Proposition : à la caisse, un client dont la fiche est professionnelle (assujetti ou personne morale) reçoit une facture, émise et encaissée d'un seul geste, jamais un ticket ; un ticket du client comptoir se transforme en facture à la demande (N6.1) ; la phrase de la règle devient « Les tickets restent possibles au client comptoir ». À faire confirmer par un professionnel, et à relire avec la partie 9.

**C3 · Les tables de la partie 6 n'ont pas d'uuid**

- `isolation-et-lectures.md` : une ligne ne se désigne jamais par son `id` hors de la base, seulement par son uuid.
- `cahier/2` : `factures`, `lignes_facture`, `avoirs`, `lignes_avoir`, `paiements`, `recus_paiement`, `clotures_caisse` et ses tables filles, `clotures_periodes`, `paniers_caisse`, `devis` n'ont pas de colonne `uuid`, comme les tables de la partie 5 (C4 de l'étude de la partie 5) et de la partie 4 (C7 de son étude).
- Proposition : une colonne `uuid` sur chacune (M6.31).

## 8. Sources lues

Toutes lues ou cherchées le 10/12/2026. Légifrance a refusé la lecture (403) de chaque article demandé ; service-public.fr était en maintenance ; economie.gouv.fr (fiches de la DGCCRF) et info.gouv.fr ont refusé la lecture (403) ; le PDF du BOFiP sur les paiements en espèces n'a pas pu être lu : aucun article de code n'a pu être lu dans son texte. Chaque source dit si son texte a été ouvert (« lue ») ou seulement connu par un résumé (« résumé »). Aucune donnée de personne ni de société réelle n'a servi aux recherches.

- **[S1] Question écrite n° 11601 de l'Assemblée nationale**, réponse du ministre publiée au JO du 07/05/2024, page 3642 — lue (PDF de l'Assemblée nationale) : plafonds de D. 112-3 du code monétaire et financier : 1 000 € pour un débiteur domicilié fiscalement en France ou qui agit pour son activité professionnelle ; 10 000 € pour un débiteur sans domicile fiscal en France qui n'agit pas pour son activité ; 15 000 € quand le créancier est une personne de L. 561-2 ; refus des espèces, contravention de la deuxième classe.
- **[S2] justice.fr, moyens de paiement qu'un commerçant peut refuser** — lue : chèque et carte refusables s'ils sont affichés et dans les conditions générales ; espèces obligatoires, sauf devise, billets abîmés, plus de cinquante pièces, faux suspecté, monnaie impossible à rendre ; L. 112-5, D. 112-3 et R. 112-5 du code monétaire et financier, R. 642-3 du code pénal.
- **[S3] BOI-TVA-BASE-20-20-20181107**, § 30 à § 60 — lue : exigibilité des services à l'encaissement ; chèque : jour de la remise (en main propre) ou de la réception (par la poste) ; chèque impayé : pas d'exigibilité, imputation sur une déclaration suivante ; virement : crédit du compte ; effet de commerce ; rien sur la carte.
- **[S4] inc-conso.fr, garanties légales** — lue : L. 217-15 (réduction du prix), L. 217-16 (résolution et remboursement), L. 217-17 (quatorze jours, même moyen de paiement, avoir jamais imposé) du code de la consommation ; une affiche « ni repris ni échangé » est sans effet sur les garanties légales.
- **[S5] BOI-CF-CPF-30-30 et L. 112-7 du code monétaire et financier** — résumés (articles de presse juridique, arrêt du Conseil d'État sur une version antérieure ; le PDF du BOFiP illisible) : plafond apprécié sur le montant global de la transaction ; amende jusqu'à 5 % des sommes ; débiteur et créancier solidairement responsables.
- **[S6] Règlement (UE) 2024/1624, art. 80** — résumé : plafond de 10 000 € pour les paiements en espèces à un commerçant dans l'Union, à partir du 10/07/2027 ; plafonds nationaux plus bas permis.
- **[S7] Code de l'environnement, L. 541-15-10 ; décret n° 2022-1565 du 14/12/2022, modifié par le décret n° 2023-237 du 31/03/2023** — résumés (fiches de la DGCCRF refusées, sites de consommateurs) : fin de l'impression systématique des tickets au 01/08/2023 ; ticket sur demande ; affichage ; envoi électronique avec l'accord du client ; exceptions limitatives, dont les tickets qui portent la garantie légale de conformité, « imprimés et remis au consommateur systématiquement » ; la liste exacte des quatre exceptions non lue.
- **[S8] Code de la consommation, L. 211-2 et D. 211-7 ; décret n° 2021-609 du 18/05/2021** — résumés : mention de l'existence et de la durée de la garantie légale de conformité sur le ticket ou la facture des biens listés ; pas exigée pour un bien vendu à distance ou hors établissement ; date d'entrée en vigueur et mot à mot non lus.
- **[S9] Arrêté n° 83-50/A du 03/10/1983** — résumés (service-public.fr en maintenance) : note pour toute prestation de services de 25 € TTC ou plus, avant le paiement ; sur demande en dessous ; date de rédaction, nom et adresse du prestataire, nom du client sauf opposition, date et lieu de la prestation, décompte détaillé, totaux HT et TTC ; le double et sa conservation non vérifiés.
- **[S10] Code de la consommation, L. 214-1 à L. 214-3** — résumés : sommes versées d'avance qualifiées d'arrhes sauf stipulation contraire ; dédit du consommateur en les perdant, du professionnel en rendant le double ; intérêts au taux légal après trois mois ; L. 214-3 à relire.
- **[S11] Titres-restaurant : code du travail, R. 3262-8 et R. 3262-10 ; loi n° 2025-56 ; proposition de loi « moderniser et rééquilibrer le titre-restaurant »** — résumés ; tableau historique du Sénat (ppl26-032) lu : le texte voté par l'Assemblée nationale le 12/10/2026 a été modifié par le Sénat en première lecture ; aucune promulgation trouvée le 10/12/2026.
- **[S12] Proposition de règlement européen sur le cours légal des billets et des pièces en euros (procédure 2023/0208(COD))** — résumé : non adoptée le 10/12/2026 ; aucune règle d'arrondi des espèces en France ; les pièces de 1 et 2 centimes gardent cours légal.
- **[S13] FAQ de la DGFiP sur la facturation électronique** — résumé : factures entre assujettis établis en France dans le champ ; émission électronique des PME au 01/09/2027 ; le cas d'un ticket au comptoir à un professionnel non trouvé.
- **[S14] Refus** : Légifrance (articles du code monétaire et financier, du code de la consommation, du code du travail) — 403 le 10/12/2026 ; service-public.fr (fiches F10999 et F18960) — maintenance le 10/12/2026 ; economie.gouv.fr (fiches de la DGCCRF) et info.gouv.fr — 403 le 10/12/2026 ; bofip.impots.gouv.fr (export PDF 13824) — page introuvable puis PDF illisible ; lexisveille.fr — page vide ; une fiche préfectorale en PDF — 404.

## 9. Pour les pages légales du site public

À copier dans `cahier/9-site-public/pages-legales.md`, sous un titre « Partie 6 · Ventes, paiements, avoirs, caisse sécurisée et clôtures ». Mêmes conventions que les parties 2 à 5 : **Page**, **Phrase**, **Source**, **Vient de** ; crochets pour ce que l'éditeur remplit ; « Conditionnel » pour ce qui dépend d'une option.

### 9.1 Mentions légales

Rien de propre à la partie.

### 9.2 Politique de confidentialité

**PC6.1 · Qui a vendu et qui a encaissé**
- Page : politique de confidentialité, partie « Les données que nous traitons sur les membres de votre équipe ».
- Phrase : « Chaque ticket, facture, avoir, paiement et fermeture de caisse garde le nom de la personne qui l'a fait et l'instant, pour prouver qui a vendu et qui a encaissé, aussi longtemps que le document, dix ans. Le registre de la caisse sécurisée garde aussi l'adresse IP et le navigateur de chaque geste, [durée fixée par la partie 21]. »
- Source : RGPD, art. 13, § 1, c et § 2, a ; CGI, art. 286, I, 3° bis (conservation des données de caisse).
- Vient de : `caisse-et-clotures.md` (registre, conservation de dix ans) ; `cahier/2` (`cree_par_nom`).

**PC6.2 · L'adresse e-mail donnée pour un ticket**
- Page : politique de confidentialité, partie « Les données que nous traitons pour votre société sur ses clients ».
- Phrase : « Quand votre client demande son ticket par e-mail, son adresse ne sert qu'à cet envoi ; PILIQI la garde avec la preuve de l'envoi, sans l'ajouter à une fiche ni l'utiliser pour autre chose. »
- Source : RGPD, art. 5, § 1, b et c.
- Vient de : D2.

**PC6.3 · Le client sans domicile fiscal en France**
- Page : politique de confidentialité, partie « Les données que nous traitons pour votre société sur ses clients ».
- Phrase : « Pour un paiement en espèces de plus de 1 000 €, votre vendeur coche que le client n'a pas son domicile fiscal en France. PILIQI garde cette case avec le paiement, jamais la pièce d'identité ni son numéro. »
- Source : RGPD, art. 5, § 1, c ; code monétaire et financier, D. 112-3.
- Vient de : D1.

**PC6.4 · Le comptage de la caisse**
- Page : politique de confidentialité, partie « Les données que nous traitons sur les membres de votre équipe ».
- Phrase : « [Conditionnel Q6.4, option a : Le comptage d'une caisse garde le nom de la personne qui l'a fait, l'écart constaté et sa note, aussi longtemps que la clôture, dix ans.] »
- Source : RGPD, art. 13, § 2, a.
- Vient de : Q6.4.

### 9.3 Conditions générales d'utilisation

**CG6.1 · La caisse sécurisée**
- Page : conditions générales d'utilisation, partie « Caisse et clôtures ».
- Phrase : « Chaque établissement a une caisse sécurisée : ses tickets, ses factures et ses paiements sont signés et chaînés, et chaque jour se clôture par un ticket Z, même sans vente. PILIQI vous remet une attestation individuelle de l'éditeur pour chaque établissement. PILIQI n'est pas certifié par un organisme accrédité. »
- Source : CGI, art. 286, I, 3° bis ; loi n° 2026-103, art. 125.
- Vient de : `caisse-et-clotures.md` ; cahier/4 · S17.

**CG6.2 · Ce qui reste à votre charge en caisse**
- Page : conditions générales d'utilisation, partie « Caisse et clôtures ».
- Phrase : « PILIQI refuse les espèces au-delà du plafond légal et vous rappelle les règles des titres-restaurant. Vous restez responsable de l'affichage dans votre établissement (moyens de paiement refusés, ticket remis à la demande, prix), de la case « client non résident » que vous cochez, et des produits que vous déclarez sous garantie légale de conformité. »
- Source : ce que PILIQI promet.
- Vient de : D1, D2, D3, D5.

**CG6.3 · Une connexion est nécessaire**
- Page : conditions générales d'utilisation, partie « Limites de PILIQI ».
- Phrase : « [Conditionnel Q6.6, option a : La caisse de PILIQI fonctionne en ligne : sans connexion, une vente ne s'enregistre pas avant le retour de la connexion.] »
- Source : ce que PILIQI promet.
- Vient de : Q6.6.

**CG6.4 · Les remboursements**
- Page : conditions générales d'utilisation, partie « Ventes et paiements ».
- Phrase : « [Conditionnel Q6.1, option a : PILIQI enregistre un remboursement seulement quand la loi l'impose (défaut de conformité, rétractation, arrhes, retard de livraison) ; tout autre retour donne un avoir.] [Conditionnel Q6.1, option b : PILIQI n'enregistre aucun remboursement : un retour donne un avoir. Les remboursements que la loi vous impose se font hors de PILIQI et restent sous votre responsabilité.] »
- Source : ce que PILIQI promet ; code de la consommation, L. 217-16 et L. 217-17.
- Vient de : Q6.1, C1.

### 9.4 Cookies et traceurs

Rien de propre à la partie : la caisse ne garde aucun panier dans le navigateur (Q6.6, option a) ; les filtres, onglets et aperçus ne gardent rien.

## 10. Pour les pages de présentation du site public

Chaque phrase est prête pour la page. Elle ne dit que ce que les règles tiennent, et chacune porte sa règle d'origine. Les phrases conditionnelles ne s'écrivent que si l'éditeur retient l'option dite.

**Votre caisse**

- « Une caisse rapide : douchette, recherche, plusieurs moyens de paiement pour une même vente, monnaie à rendre calculée. »
  - Règle : `paiements-et-avoirs.md` (parts égales au total, monnaie sur les seules espèces).
- « Chaque vendeur a sa caisse, qu'il ferme quand il le veut ; vous voyez qui a vendu et qui a encaissé. »
  - Règle : `caisse-et-clotures.md` (caisses personnelles).
- « Le ticket se remet à la demande, imprimé ou par e-mail, comme le veut la loi ; PILIQI le remet d'office quand la loi l'impose. »
  - Règle : D2.
- « Au-delà du plafond légal, PILIQI refuse le paiement en espèces, pour vous éviter l'amende. »
  - Règle : D1.
- « Titres-restaurant et chèques-vacances acceptés, sans jamais rendre de monnaie dessus. »
  - Règle : `paiements-et-avoirs.md`, `caisse-et-clotures.md`.
- Conditionnel (Q6.3, option a) : « Un client a oublié un article ? Mettez sa vente en attente et servez le suivant. »
  - Règle : Q6.3.

**Vos clôtures**

- « Une caisse sécurisée, avec son attestation de l'éditeur pour chaque établissement : chaque vente est signée et chaînée. »
  - Règle : `caisse-et-clotures.md` ; cahier/4 · S17.
- « Un ticket Z chaque jour, clôturé d'un geste ou de lui-même après minuit. »
  - Règle : `caisse-et-clotures.md` (ticket Z).
- « Vos clôtures du mois et de l'exercice, signées, et l'archive de chaque exercice gardée dix ans. »
  - Règle : `caisse-et-clotures.md` (clôtures du mois et de l'exercice).

**Vos factures et vos paiements**

- « Un ticket devient une facture d'un geste, quand le client la demande. »
  - Règle : `documents-de-vente.md` (« Transformer un ticket en facture »).
- « Émettez et encaissez d'un seul geste ; chaque paiement suivant donne son reçu. »
  - Règle : `documents-de-vente.md` (« Émission et règlements »).
- « Un acompte reçu ? Il donne sa facture d'acompte ou son reçu, et la facture finale le déduit. »
  - Règle : `documents-de-vente.md` (« Acomptes ») ; cahier/4 · S20.
- « Un chèque impayé ? Contre-passez-le : la facture redevient due, et votre TVA se corrige d'elle-même. »
  - Règle : D4 ; `tva-exigible-et-regimes.md`.
- « Un avoir laisse un crédit à votre client, qu'il utilise sur ses prochains achats. »
  - Règle : `paiements-et-avoirs.md`.

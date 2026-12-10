# Étude de complétude · partie 9 : facture électronique et e-reporting (SUPER PDP)

Faite le 10/12/2026 sur la maquette de la branche `claude/sauvegarde-maquette-cahier` (lue sans rien modifier) :
- les écrans de la partie 9 selon `PARTIES-ET-ECRANS.md` : 012 et 051 « E-reporting » (MTR, `hperrin` ; LYO, `mjoseph`), « (c) maquette unique, gardé tel quel », images vues ; le point discuté D13 de `PARTIES-ET-ECRANS.md`, qui renvoie 097 « Mission et honoraires » à la partie 17 et ne laisse à la partie 9 que la facture reçue ;
- les écrans d'autres parties qui portent une donnée de la partie 9, lus par leur code pour cette seule donnée : la fiche d'une journée d'e-reporting (`pgEreport`), les fiches d'une facture et d'un avoir émis, 007, 033 et 046 (Factures), 011 et 050 (Clôtures), 067 (Créer Facture), 018, 057 et 073 (factures d'achat), 080 (Charges), 086 (Ventes), 087 (Achats et dépenses), 075 (accueil et « À faire » de la société), 001, 028 et 040 (tableau de bord), 099 (Liaison et partage), 100 (Identité et paramètres fiscaux), 101 (Comptes et rôles), 102 (Journal d'audit), 104 (Vérification), 105 (Établissements), 106 (Paramètres fiscaux), 014, 053 et 108 (téléchargements), l'espace du cabinet ;
- le code : `maquette/demo/app-listes.js` (`pgEreports`), `app-etab2.js` (`ereportsDe`, `pgEreport`), `app-etab.js` (section « Transmission électronique » de la fiche d'une facture), `app-cab.js` (pièces reçues de la plateforme, calendrier de la réforme), `app-fin4.js` (dossier TVA d'un client du cabinet), `app-soc.js` (ventes, achats et partages de la société cliente), `app-cabr2.js` (e-reporting vu par le cabinet), `app-compta.js` ;
- le cahier : `cahier/2-base-de-donnees` (partie 9 : `connexions_pdp`, `adresses_reception_pdp`, `transmissions_pdp`, `evenements_transmission_pdp` ; `echanges_interfaces`, `referentiel_autorisations_societe`, `referentiel_partages_dossier`), `cahier/4` (entrées S19, S20, D2, D11, D13, R10, R13, R42, Q2, textes que personne n'a pu relire, tableau récapitulatif), `cahier/5-plan-de-construction.md` (lots L38 à L41, CT2), `CONTRADICTIONS.md` (S90, S91, S144), la règle G7 (`regles-g/textes.md`) ;
- les règles `facture-electronique.md`, `caisse-et-clotures.md`, `tva-exigible-et-regimes.md`, `societe-et-etablissements.md`, `inscription-et-verification.md`, `territoires-et-ventes-hors-de-france.md`, `prix-et-tva.md`, `prix-et-tva-des-achats.md`, `paiements-et-avoirs.md`, `documents-de-vente.md`, `achats-et-stock.md`, `charges-et-tva.md`, `catalogue.md`, `comptes-et-equipe.md`, `cabinets.md`, `isolation-et-lectures.md`, `emails-audit-fichiers.md`, `ecrans.md`, `outillage.md`, `nouveau-piliqi.md` et la feuille de route (étape 2) ;
- les études des parties 4 à 8, dont les décisions, les questions et les défauts ne se refont pas ici ; le modèle de l'étude : `etudes/partie-08.md` et `etudes/partie-07.md`.

Numéros des écrans : l'étude suit la numérotation de la galerie, celle de la première table de `PARTIES-ET-ECRANS.md`, comme les études des parties 6 à 8. La partie 9 n'a que deux écrans, 012 et 051, la même page dans deux établissements : tout le reste se dessine (N9.1 à N9.8) ou s'ajoute aux écrans d'autres parties (E9.1 à E9.15). Le point discuté D13 de `PARTIES-ET-ECRANS.md` se cite toujours avec ce fichier, jamais « D13 » seul.

Repères utilisés dans tout le texte :
- M9.1 à M9.55 pour les manques ;
- D1 à D7 pour les nouvelles décisions de droit, à numéroter par le coordinateur dans `cahier/4` ; une entrée qui existe déjà dans `cahier/4` se cite toujours avec son fichier : « cahier/4 · S20 », « cahier/4 · R42 », jamais un « S20 » seul ; une décision d'une autre étude se cite avec elle : « D3 de l'étude de la partie 5 » ; les entrées de `CONTRADICTIONS.md` se citent avec lui : « S144 de `CONTRADICTIONS.md` » ;
- Q9.1 à Q9.6 pour les questions à l'éditeur ;
- N9.1 à N9.8 pour les écrans nouveaux à dessiner ;
- E9.1 à E9.15 pour l'analyse des écrans existants, qui ne se redessinent pas (décision de l'éditeur du 09/12/2026) : chaque entrée ne liste que ce qui leur manque ;
- F9.1 à F9.4 pour les défauts à proposer à l'éditeur : ce qui est faux, et non manquant, sur un écran existant ;
- C1 à C4 pour les contradictions entre deux textes ;
- [S1] à [S13] pour les sources.

Vocabulaire : PA, plateforme agréée (anciennement PDP) ; PPF, portail public de facturation, devenu l'annuaire et le concentrateur des données ; « solution compatible », l'outil relié à au moins une plateforme agréée (anciennement opérateur de dématérialisation), ce qu'est PILIQI ; B2C, vente à une personne non assujettie ; b2bint, opération internationale entre professionnels (G7). Les codes (TLB1, B4, 386, VATEX-…) sont ceux des spécifications externes [S5] à [S7].

Les parties 5 (achats), 6 (ventes, clôtures), 7 (devis, factures et leurs mentions), 8 (chantiers), 10 (charges et TVA de la société), 11 (tableaux de bord, téléchargements, comptabilité), 14 et 16 (lectures et production du cabinet), 17 (097, honoraires du cabinet) et 21 (données personnelles) restent à part : l'étude dit seulement ce que la partie 9 attend d'elles ou leur prépare (fin de la section 3.4). Le comportement de l'API de SUPER PDP n'a pas été lu (documentation hors de cette étude, bac à sable de l'éditeur) : chaque point qui en dépend est marqué « à vérifier sur le bac à sable ».

## 1. En bref

**La partie 9 a un circuit bien décidé (une connexion par société, une adresse par établissement, l'attribution et l'import des factures reçues, la conversion en Factur-X, le circuit d'après le statut figé du client, l'e-reporting international, les codes des ventes à 0 %, la répartition des encaissements de services) mais n'a que deux écrans, 012 et 051, qui montrent des journées « non transmises ». Ce qui manque est ce que le décret et l'arrêté du 27/07/2026 et les spécifications externes de 2026 ont fixé : le rythme et les échéances de l'e-reporting selon le régime, sa transmission par SIREN et par période, la date de l'obligation selon la taille, l'accord formel signé par le représentant légal, les statuts obligatoires et le sort d'une facture rejetée ou refusée, les données de paiement par taux, les codes de la marge, de la franchise sans numéro de TVA et des acomptes ; et tous les écrans de la connexion, des factures reçues, de l'« À attribuer », des périodes et du rattrapage.**

- **55 manques :** droit 20 (M9.1 à M9.20), besoins des professionnels 7 (M9.21 à M9.27), écrans et états 8 (M9.28 à M9.35), pour le lot du code 20 (M9.36 à M9.55).
- **Les plus lourds :**
  - le rythme et les échéances de l'e-reporting, que la feuille de route et le plan limitent à la décade et au mois, à partir du 01/09/2027 pour tous (M9.1, M9.3, C2) ;
  - la transmission par SIREN et par période, que la règle « par clôture journalière » ne dit pas (M9.2) ;
  - la facture rejetée ou refusée, que la règle redépose sous le même numéro alors que les spécifications imposent un avoir interne non transmis, sauf erreur de routage (M9.11, C1) ;
  - la connexion après la date de l'obligation, « sans rattrapage des clôtures antérieures » (M9.4, C3) ;
  - l'accord formel, signé par le représentant légal, qui n'est pas toujours le propriétaire (M9.6) ;
  - aucun écran pour la connexion, les factures reçues, l'« À attribuer », les périodes, le rattrapage (M9.28 à M9.34).
- **7 décisions de droit** (texte prêt pour `cahier/4` en section 4) :
  - D1 · E-reporting : la clôture du jour reste la source, déposée chaque jour ; période selon le régime daté (décade, mois, bimestre) ; échéances de 41 septies M et P ; total du SIREN dans l'espace de la société seulement ; rectification de toute la période.
  - D2 · Date de l'obligation : taille déclarée, 01/09/2026 ou 01/09/2027 ; à la connexion, rattrapage des factures et des périodes depuis cette date, rien avant ; sanctions dites.
  - D3 · Connexion : le propriétaire connecte ; l'accord formel se signe chez SUPER PDP par le représentant légal ou un mandataire ; numéro gardé ; adresse SIREN vers « À attribuer » ; adresse retirée à la cession ; déconnexion sans rien effacer.
  - D4 · Cycle de vie : quatre statuts obligatoires suivis ; facture rejetée ou refusée annulée par un avoir interne non transmis puis refaite ; erreur de routage retransmise telle quelle ; refus d'une facture reçue motivé et définitif.
  - D5 · Paiements : date d'encaissement effectif, montant par taux ; statut « Encaissée » sur la facture électronique, agrégé par jour pour les particuliers.
  - D6 · Codes : TLB1, TPS1, TNT1, TMA1 ; franchise en E ou en Z ; VATEX-FR-AE ; VATEX-FR-CGI261… ; types 380, 384, 386, 381, 503 ; identifiant sans SIREN ; table des données de 41 septies D.
  - D7 · Acomptes et situations : 386, B4/S4/M4, 503 ; situation 380 au TTC entier ; retenue et attestation en texte jusqu'au bac à sable et à XP Z12-014.
- **6 questions pour l'éditeur** (section 5), avec mon choix par défaut :
  - Q9.1 · Facture à une entreprise, société obligée et pas connectée : émise avec une alerte, transmise à la connexion (a).
  - Q9.2 · Entité publique : par SUPER PDP vers Chorus Pro dès que le bac à sable le confirme, d'ici là hors plateforme (a).
  - Q9.3 · Ticket d'un professionnel transformé en facture : garder l'avoir d'annulation, en attendant C2 de l'étude de la partie 6 (a).
  - Q9.4 · Statuts facultatifs d'une facture reçue : « Refuser » et « Contester » seulement (a).
  - Q9.5 · Une page « Facture électronique » de l'espace de la société, quatre onglets (a).
  - Q9.6 · Taille : déclarée, la catégorie Sirene proposée sans être prise d'office (a).
- **Écrans nouveaux à dessiner :** 8 (N9.1 à N9.8).
- **Écrans existants :** 15 entrées analysées (images 012 et 051 vues ; les autres lues par leur code) : 15 incomplètes, aucune complète. Aucun ne se redessine ; on n'y ajoute que ce qui manque.
- **Défauts à proposer à l'éditeur :** 4 (F9.1 à F9.4) : circuit à deux valeurs sur la fiche d'une facture, encaissements de services sans taux, professionnels non assujettis et marge mal comptés dans l'e-reporting, date de 2027 sans la taille ; F6.2 et F6.12 de l'étude de la partie 6, F5.12 de l'étude de la partie 5 et S144 de `CONTRADICTIONS.md` valent aussi pour 012, 051, 018, 057 et 073 : repris, non comptés ici.
- **4 contradictions** (C1 à C4) : la facture rejetée redéposée sous le même numéro (C1), le rythme et la date de l'e-reporting dans la feuille de route et le plan (C2), « sans rattrapage des clôtures antérieures » (C3), la table dérivée des événements de transmission gardée en cascade (C4).
- **Ce qui reste incertain :** le comportement de SUPER PDP (qui forme la transmission du SIREN, la rectification, le changement de régime en cours de période, ce qu'elle rend de l'accord formel, un statut 213 sur un rapport de validation en erreur, la contre-passation d'un encaissement, le passage vers Chorus Pro), à vérifier sur le bac à sable ; le codage de la situation, de la retenue de garantie, de l'attestation jointe, des débours et de la taxe de séjour (norme XP Z12-014, non lue) ; VATEX-FR-AE pour 283, 2 nonies ; les numéros du CIBS qui reprennent 289 bis, 290 et 290 A au 01/01/2027 ; les commentaires du BOFiP sur 289 bis, pas encore publiés ; les normes XP Z12-012 et Z12-013 ; le code de la commande publique.

## 2. Ce qui est complet

La partie 9 est bien décidée sur le circuit : une connexion par société, une adresse par établissement, l'attribution des factures reçues, la conversion en Factur-X par SUPER PDP, le circuit d'après le statut figé du client, l'e-reporting international dans les deux sens, les codes des ventes à 0 %, ce qui reste hors du dispositif, la répartition des encaissements de services et l'agrégation par jour des ventes aux particuliers. Ce qui manque touche surtout ce que les textes publiés en juillet 2026 ont fixé depuis : le rythme et les échéances de l'e-reporting selon le régime, sa transmission par SIREN, la date de l'obligation selon la taille, l'accord formel signé par le représentant légal, les statuts obligatoires et le sort d'une facture rejetée ou refusée, les données de paiement par taux, les codes de la marge, de la franchise sans numéro de TVA et des acomptes ; et presque tous les écrans.

| Point | Où c'est décidé | Où c'est dessiné | Conformité |
|---|---|---|---|
| Une seule connexion par société, faite par son propriétaire, à l'entreprise SUPER PDP de son SIREN ; geste réservé au propriétaire ; SUPER PDP derrière une interface, avec une implémentation factice pour les tests, ses clés jamais dans le dépôt | `facture-electronique.md`, `comptes-et-equipe.md` (« Gestes réservés au propriétaire »), `inscription-et-verification.md` ; `cahier/2` (`connexions_pdp`) ; cahier/5 · L38 | Non (N9.1) | CGI, 289 bis et 290 B : plateforme immatriculée, librement choisie [S1] ; FAQ « Je découvre », 2.1 [S9] : conforme ; qui signe l'accord formel n'est pas dit (D3) |
| Une adresse de réception SIREN_SIRET par établissement, un code de routage possible | `facture-electronique.md` ; `cahier/2` (`adresses_reception_pdp`) ; cahier/5 · L38 | Non (N9.1, onglet « Adresses ») | Annexe IV, 41 septies A bis, 4° [S3] et annexe II, 242 nonies H [S2] : conforme ; l'adresse principale SIREN et les suffixes ne sont pas dits (D3) |
| Réception obligatoire depuis le 01/09/2026 pour toute société qui a un établissement dans un territoire de la TVA ; une société sans établissement dans ces territoires n'est pas un destinataire obligé, lecture à revérifier | `facture-electronique.md` ; cahier/4 · D2, cahier/4 · D11 | — | CGI, 289 bis [S1] ; FAQ « Je découvre », 5.1 [S9] ; FAQ « J'approfondis », 2.7 et 2.9 [S10] : conforme (complément de cahier/4 · D11) |
| Attribution d'une facture reçue par SIRET, adresse électronique ou code de routage, sinon liste « À attribuer » de la société ; propriétaire et administrateurs autorisés alertés ; lecture des SIRET, adresses et codes de routage de tous les établissements permise | `facture-electronique.md`, `isolation-et-lectures.md` ; cahier/5 · L40 | Non (N9.3, N9.5) | Annexe IV, 41 septies A bis, 4° : périmètres SIREN, SIREN_SIRET, SIREN_SIRET_CODEROUTAGE, SIREN_SUFFIXE [S3] : une facture adressée au seul SIREN va à « À attribuer » (D3) |
| Import d'une facture reçue en brouillon d'achat (marchandises, établissement « Revente d'articles ») ou en charge à valider ; totaux de la facture gardés ; un brouillon refusé ou contesté ne se valide jamais ; une facture validée ne se refuse plus | `facture-electronique.md`, `achats-et-stock.md` ; S91 de `CONTRADICTIONS.md` ; D3 de l'étude de la partie 5 ; feuille de route, étape 2 | 018, 057, 073, 080, 087 sans origine ni statut (E9.6, E9.7) | Annexe IV, 41 septies G : « Refus » par le destinataire, statut obligatoire [S3] ; FAQ « Je découvre », 3.2 : refus motivé et définitif [S9] : conforme sur le fond ; le statut à envoyer et son motif manquent (D4) |
| Émission : PILIQI envoie la facture en données (en_invoice), SUPER PDP la convertit en Factur-X, PILIQI envoie ce fichier et lit le rapport de validation ; il ne signe rien et ne dépose rien au PPF | `facture-electronique.md` ; G7 ; cahier/5 · L39 | Fiche d'une facture (E9.3) | Annexe IV, 41 septies C : formats CII, UBL, Factur-X [S3] : conforme |
| Circuit d'après le statut figé du client : entreprise assujettie, facture électronique ; professionnel non assujetti, e-reporting du jour ; entité publique, hors plateforme avec un message (Chorus Pro) ; client établi à Monaco, PDF et e-reporting ; ailleurs, la nature de l'opération décide | `facture-electronique.md` ; cahier/4 · R42 | Fiche d'une facture, deux circuits seulement (F9.1) | CGI, 289 bis et 290, I, 4°, a [S1] : conforme ; FAQ « Je découvre », 11.1 : le passage par une plateforme agréée raccordée à Chorus Pro est la cible, le dépôt direct reste permis [S9] (Q9.2) |
| E-reporting des opérations internationales entre professionnels, sens « out » facture par facture, sens « in » limité aux acquisitions intracommunautaires et aux services autoliquidés | `facture-electronique.md` ; G7 ; cahier/4 · R13 | Non | CGI, 290, I, 1° et 3° [S1] : conforme ; annexe II, 242 nonies M, II : données de facture [S2] ; identifiant sans SIREN (D6) |
| Codes des ventes à 0 % : G, K, O, E (VATEX-FR-FRANCHISE), AE, Z ; une nature sans code n'est pas transmise | `facture-electronique.md` ; cahier/4 · Q2 | — | Annexe 7, référentiel VATEX [S7] : conforme ; franchise sans numéro de TVA, AE, marge, catégories TNT1 et TMA1 (D6) |
| Hors du dispositif : lignes exonérées par les anciens articles 261 à 261 E (facture toute exonérée en PDF, facture mixte transmise entière) ; ventes des établissements de Guyane, de Mayotte et des trois collectivités ; débours, taxe de séjour et dépôts | `facture-electronique.md` ; cahier/4 · D2, cahier/4 · D11 | — | CGI, 289 bis et 290, I : « lorsqu'elles ne sont pas exonérées en application des articles 261 à 261 E » [S1] ; annexe 7, G2.32 : données F1 rejetées pour une facture toute exonérée [S7] ; FAQ « J'approfondis », 2.6 à 2.9 [S10] : conforme |
| Encaissement des services : statut « encaissée » à chaque paiement ; ventes aux particuliers agrégées par jour, TTC par taux, par la répartition des encaissements ; option pour les débits : rien | `facture-electronique.md`, `tva-exigible-et-regimes.md` ; cahier/4 · S19 ; S144 de `CONTRADICTIONS.md` | 012, 051 : un seul total, sans taux (F9.2) | CGI, 290 A [S1] ; annexe II, 242 nonies P [S2] ; annexe IV, 41 septies O [S3] ; annexe 6, TT-96 à TT-99 [S6] : conforme ; date d'encaissement effectif et cas limites (D5) |
| Acomptes : facture d'acompte transmise comme toute facture ; acompte d'un bien vendu à un particulier dans les transactions du jour de son encaissement, d'un service dans les paiements ; régularisation au jour de la facture finale, code à relire | `facture-electronique.md`, `prix-et-tva.md` ; cahier/4 · S20 | — | Annexe 7, G1.01, G1.02 et G1.60 [S7] : types 386 et 503, cadres B4, S4, M4 (D7) |
| Marge dans la catégorie « TVA sur la marge », par jour et par taux ; article fabriqué compté comme un bien | `facture-electronique.md` | 012, 051 : toute ligne non « service » en TLB1 (F9.3) | Annexe II, 242 nonies M, I, 4°, d [S2] ; annexe 7, G1.68 : TMA1 [S7] (D6) |
| Code de date d'exigibilité (BT-8) seulement sous l'option pour les débits | `facture-electronique.md` | — | Annexe 7, G1.67 [S7] : conforme |
| Ventes aux particuliers : la clôture du jour est la base de l'e-reporting ; rien pour un jour sans opération ; journées manquées rattrapées ; aperçu sur la fiche d'une clôture | `caisse-et-clotures.md`, `facture-electronique.md` ; cahier/5 · L21, L41 | 011, 050 (E9.4) ; 012, 051 (E9.1, E9.2) | Annexe IV, 41 septies L, II : données globalisées par jour [S3] ; annexe II, 242 nonies O : aucune transmission sans transaction [S2] ; spécifications, § 2.3.3 : pas d'e-reporting à blanc [S5] : conforme ; transmission par SIREN et par période (D1, C2) |
| Panne : reprise sous la même référence de dépôt, jamais deux dépôts ; « non transmise : incident technique » après la dernière tentative ; relance horaire ; alerte du propriétaire et des administrateurs qui suivent la plateforme | `facture-electronique.md` ; cahier/5 · L39 | Fiche d'une facture (E9.3) | — |
| Société ou établissement en lecture seule : clôtures, statuts et e-reporting continuent | `societe-et-etablissements.md` | — | Les obligations de 289 bis, 290 et 290 A survivent à la suspension [S1] : conforme |
| Avant la validation de la société : aucune transmission | `inscription-et-verification.md` | 104 (E9.15) | — |
| Un brouillon d'achat importé garde les totaux de la facture | S91 de `CONTRADICTIONS.md` ; `prix-et-tva-des-achats.md` | — | — |
| Le cabinet reçoit, pour ses dossiers non liés, les factures d'autres plateformes | S90 de `CONTRADICTIONS.md` ; `facture-electronique.md` | Espace du cabinet (parties 14 et 16) | — |
| Un e-mail ne remplace jamais la plateforme | D8 de l'étude de la partie 7 | — | FAQ « Je découvre », 3.1 : un PDF simple n'est pas une facture électronique [S9] : conforme |

## 3. Ce qui manque

Chaque manque dit ce qui manque, puis où l'étude le traite : décision de droit (D), question à l'éditeur (Q), écran nouveau (N), fonctionnalité à ajouter à un écran existant (E), défaut (F), contradiction (C), tables et gestes (section 3.4).

### 3.1 Droit

- **M9.1 · Le rythme et les échéances de l'e-reporting.** Aucune règle ne les donne. Les données de transaction se transmettent trois fois par mois au réel normal mensuel, une fois par mois au réel normal trimestriel et aux régimes simplifiés (régime simplifié agricole, régime simplifié d'imposition jusqu'à sa fin), une fois par bimestre civil en franchise en base et au remboursement forfaitaire agricole (annexe II, 242 nonies O) ; elles doivent parvenir dans les dix jours qui suivent le 10, le 20 et la fin du mois, dans les dix jours qui suivent le mois, ou entre le 25 et le 30 du mois qui suit le mois ou le bimestre (annexe IV, 41 septies M). Les données de paiement se transmettent une fois par mois, ou par bimestre en franchise et au forfait (242 nonies P, III ; 41 septies P). La feuille de route et cahier/5 · L41 ne citent que la décade et le mois. → D1, C2.
- **M9.2 · Une transmission par SIREN et par période.** Les données sont agrégées par déclarant, au SIREN, et par période ; une transmission rectificative (RE) « annule et remplace l'ensemble des données agrégées » de la période ; l'unicité est le numéro de transmission, le SIREN et la période (spécifications, § 3.7). La règle dit « par clôture journalière » ; elle ne dit ni la période, ni qui réunit les établissements d'un même SIREN, ni ce qu'il advient d'une journée close après la transmission de sa période. → D1.
- **M9.3 · La date de l'obligation selon la taille.** L'émission et l'e-reporting sont obligatoires depuis le 01/09/2026 pour les grandes entreprises et les ETI, au 01/09/2027 pour les PME et les microentreprises, la taille s'appréciant au 01/01/2025 sur le dernier exercice clos (spécifications, § 2.3.5 ; FAQ « J'approfondis », 1.1). Aucune donnée de PILIQI ne porte la taille ; cahier/4 · D13 dit seulement qu'elle ne change que la date. → D2, Q9.6, C2.
- **M9.4 · Une connexion faite après la date de l'obligation.** La règle transmet par un bouton les factures émises avant la connexion, « sans rattrapage des clôtures antérieures » : une ETI qui se connecte en mars 2027 laisserait sans transmission les ventes aux particuliers faites depuis le 01/09/2026, que la loi sanctionne de 500 € par transmission manquée (CGI, 1788 D). → D2, C3.
- **M9.5 · Les sanctions ne sont dites nulle part.** 50 € par facture qui n'est pas émise sous forme électronique, plafonnés à 15 000 € par an (CGI, 1737, III) ; 500 € par transmission manquée de données de transaction et de paiement, chacune plafonnée à 15 000 € par an (1788 D) ; pour la réception, mise en demeure puis 500 €, puis 1 000 € tous les trois mois (1737, IV bis) ; première infraction réparée spontanément ou dans les trente jours d'une demande : pas d'amende (1737, V ; 1788 D). L'aide, l'« À faire » et les conditions générales doivent les dire. → D2, section 9.
- **M9.6 · L'accord formel.** La plateforme de réception doit disposer de l'accord formel du destinataire, daté et signé par l'assujetti ou son mandataire (242 nonies E bis), « par le représentant légal de l'assujetti » selon l'arrêté (41 septies A bis, 6°), numéroté SIREN_SIRENplateforme_AAAAMMJJ_numéro d'ordre ; la plateforme vérifie l'identité de l'utilisateur et sa qualité de représentant légal, de mandataire ou de délégataire, avec deux facteurs dont un dynamique (242 nonies F). La règle fait connecter le propriétaire, qui n'est pas toujours le représentant légal. → D3.
- **M9.7 · Le périmètre des adresses.** L'accord formel couvre l'adresse principale SIREN, les adresses SIREN_SIRET, les adresses SIREN_SIRET_CODEROUTAGE et les adresses SIREN_SUFFIXE (41 septies A bis, 4°). La règle ne connaît que SIREN_SIRET et le code de routage : rien ne dit ce que devient une facture adressée au seul SIREN, ni si un suffixe se crée. → D3.
- **M9.8 · Le changement de plateforme.** Il est possible à tout moment ; la plateforme d'arrivée fait les formalités sur un nouvel accord formel ; l'ancienne maintient un an le service des statuts et donne toute information utile (242 nonies E ter et E quater ; FAQ « Je découvre », 2.1). Rien ne dit ce que fait PILIQI quand une société quitte SUPER PDP, ni ce qu'il garde. → D3.
- **M9.9 · L'adresse d'un établissement fermé, cédé ou déménagé.** L'annuaire se met à jour chaque jour depuis le répertoire Sirene (242 nonies H) ; `adresses_reception_pdp` a un statut « retirée » que rien ne déclenche. → D3.
- **M9.10 · Les statuts obligatoires.** « Dépôt », « Rejet » (par la plateforme de l'émetteur ou du destinataire), « Refus » (par le destinataire) et « Encaissée » (par l'émetteur, avec les données de paiement) sont obligatoires ; les autres (émise, reçue, mise à disposition, prise en charge, approuvée, en litige, suspendue, complétée, paiement transmis) sont facultatifs (41 septies G ; spécifications, § 3.6.4). La règle ne parle que de « rejetée » et d'« accusé de réception ». → D4.
- **M9.11 · La facture rejetée ou refusée.** « Dans les cas des statuts « Refusée » ou « Rejetée », le fournisseur doit procéder à une annulation comptable (avoir interne). Cette opération ne doit pas générer de flux de données réglementaires (F1) au PPF » (spécifications, § 3.6.4) ; seule une erreur de routage permet de transmettre à nouveau la même facture « sans aucun changement sur les données de la facture » (annexe 7, motif ROUTAGE_ERR). La règle redépose toute facture rejetée sous le même numéro. → D4, C1.
- **M9.12 · Refuser ou contester une facture reçue.** Le refus est motivé, d'un motif de la liste de l'annexe 7 (montant erroné, taux de TVA erroné, livraison incomplète, transaction inconnue…), et définitif ; le litige est un statut facultatif (FAQ « Je découvre », 3.2 ; annexe 7, « Tableau des motifs de refus »). La règle (D3 de l'étude de la partie 5) garde le brouillon sans dire quel statut part, ni avec quel motif. → D4, Q9.4.
- **M9.13 · Les données de paiement.** Elles portent la date de l'encaissement effectif et le montant par taux (242 nonies P, I, 3° et 4°) ; un statut « Encaissée » sans répartition par taux est rejeté (annexe 7, G7.45) ; faute de statut, les paiements non rattachés à une facture passent agrégés dans le flux (41 septies O, III) ; un paiement reçu avant son rapprochement peut se déclarer puis se rectifier (spécifications, § 3.7). La règle ne dit pas la date ; cahier/4 · R10 la demande. → D5.
- **M9.14 · Les codes.** Catégories des ventes aux particuliers : TLB1, TPS1, TNT1 (opérations non situées en France, dont 258 A, I, 1° et 259 B, articles cités par l'annexe 7, non relus), TMA1 (marge) (annexe 7, G1.68) ; franchise en base sans numéro de TVA : code Z permis (G1.102) ; sous-traitance autoliquidée : VATEX-FR-AE (« 2 of article 283 ») ; ligne exonérée d'une facture mixte : VATEX-FR-CGI261-1 à VATEX-FR-CGI261E-2 ; avoir net de taxe : VATEX-FR-CNWVAT seulement sur un avoir (G6.21) ; facture rectificative : type 384 ; client sans SIREN : identifiants de 41 septies K. La règle laisse plusieurs de ces codes « à relire ». → D6.
- **M9.15 · Les acomptes.** Types 386 (facture d'acompte) et 503 (avoir de facture d'acompte) ; facture définitive après acompte en cadre B4, S4 ou M4, jamais de type 386, 500 ou 503 (G1.01, G1.02, G1.60) ; la règle et cahier/4 · S20 laissent le code de la régularisation à relire. → D7, complément de cahier/4 · S20.
- **M9.16 · La situation, la retenue de garantie, l'autoliquidation et l'attestation jointe.** Aucun type propre à la situation (G1.01 : type 380) ; aucune donnée propre à la retenue de garantie trouvée dans les annexes 1, 6 et 7 ; les pièces jointes ont leurs règles (G4.14 à G4.17, citées par le journal des versions de l'annexe 7, leur texte absent de l'onglet lu) ; la norme XP Z12-014 (cas d'usage) n'a pas été lue. Ce que l'étude de la partie 8 renvoyait ici reste en partie incertain. → D7.
- **M9.17 · Le ticket d'un client professionnel transformé en facture.** Le cadre B7 ou S7 (« facture … ayant fait l'objet d'un e-reporting (TVA déjà collectée) ») existe (G1.02) ; la règle (cahier/4 · R10, G1) annule le ticket par un avoir dans les ventes aux particuliers du jour du geste. Les deux voies évitent de compter deux fois la TVA ; aucun texte lu n'impose B7 ou S7. → Q9.3, complément de cahier/4 · R10.
- **M9.18 · La facture à une entité publique.** Chorus Pro reste la plateforme de réception unique des acheteurs publics ; le fournisseur peut garder son dépôt direct, Chorus Pro assumant alors les obligations de la plateforme d'émission, données réglementaires (F1) comprises (spécifications, § 2.3.7, § 2.3.8) ; passer par une plateforme agréée raccordée à Chorus Pro « est la cible », le dépôt direct ayant « vocation à être provisoire » (FAQ « Je découvre », 11.1). Les données de la facture partent donc en F1 par la plateforme d'émission, jamais dans l'e-reporting ; cahier/4 · R42 posait la question. Le code de la commande publique n'a pas été lu. → Q9.2, complément de cahier/4 · R42.
- **M9.19 · Les territoires.** Un fournisseur de métropole qui vend à un client de Guyane, de Mayotte ou d'une collectivité met ces opérations dans son e-reporting ; une entreprise établie en Guyane, à Mayotte ou dans une collectivité n'est pas concernée, sauf l'e-reporting de 290, II pour une opération située en France dont elle est redevable (FAQ « J'approfondis », 2.6 à 2.9). La règle le dit déjà ; les opérations de 290, II sont celles que les limites connues excluent. → complément de cahier/4 · D11.
- **M9.20 · Les données de facture de 2027.** Aux 26 données exigées depuis le 01/09/2026 s'ajoutent au 01/09/2027 les remises, les charges, la désignation, la quantité, le prix unitaire, l'adresse de livraison, la date de la facture rectifiée, l'escompte et l'éco-participation (41 septies D ; FAQ « Je découvre », 6.3). Aucun tableau ne relie chaque donnée à sa colonne dans PILIQI. → D6, M9.47.

### 3.2 Besoins des professionnels

- **M9.21 · Voir chaque période avant son échéance.** Ce qui sera transmis, la date limite, l'état chez la plateforme et à l'administration (« Déposée », « Rejetée »), et ce qui manque (une journée pas encore close). → N9.6, E9.1, E9.2.
- **M9.22 · Savoir aussitôt qu'une facture n'est pas partie, a été rejetée ou refusée, et quoi faire.** Aujourd'hui, seul le propriétaire est alerté d'un incident technique ; rien pour un refus du client. → N9.7, E9.3, E9.8.
- **M9.23 · Traiter les factures reçues.** Voir le document et ses données, l'importer, le refuser avec son motif, le contester, et retrouver le brouillon ou la charge qui en est né. → N9.3, N9.4, Q9.4.
- **M9.24 · Une vue de la société.** Connexion, adresses de tous les établissements, « À attribuer », périodes du SIREN, transmissions en échec : un propriétaire de plusieurs établissements ne doit pas les ouvrir un par un. → Q9.5, N9.1, N9.5, N9.6.
- **M9.25 · Garder et retrouver les fichiers.** La facture électronique est l'original : le fichier reçu ou émis (Factur-X, données), ses statuts et ses accusés se gardent dix ans et se téléchargent par période. → M9.55, E9.13.
- **M9.26 · Le cabinet.** Il suit les statuts et l'e-reporting de son client lié depuis le dossier, jamais dans l'établissement (`cabinets.md`). → prépare les parties 14 et 16 (fin de la section 3.4).
- **M9.27 · Connaître sa date et sa taille.** Le propriétaire doit savoir s'il est déjà obligé, depuis quand, et ce que coûte un retard. → D2, N9.1, E9.9.

### 3.3 Écrans et états

- **M9.28 · La connexion et l'accord formel n'ont aucun écran.** → N9.1.
- **M9.29 · Les adresses de réception n'ont aucun écran.** → N9.1 (onglet « Adresses »), E9.12.
- **M9.30 · Les factures reçues n'ont aucun écran.** → N9.3, N9.4.
- **M9.31 · La liste « À attribuer » n'a aucun écran.** → N9.5.
- **M9.32 · L'e-reporting n'a que des journées.** Aucune période, aucune échéance, aucun état réel (S144 de `CONTRADICTIONS.md`), aucune donnée de paiement par taux. → N9.6, E9.1, E9.2, F9.2.
- **M9.33 · Le suivi des factures émises tient en une phrase.** « Pas encore transmise » sur la fiche ; ni statut, ni rejet, ni refus, ni correction. → N9.7, E9.3.
- **M9.34 · Le rattrapage n'a pas d'écran.** Ni le bouton des factures émises avant la connexion, ni les périodes à transmettre depuis la date de l'obligation. → N9.8.
- **M9.35 · Les états ne sont pas dits.** Société non validée, société validée non connectée, connexion en attente de l'accord formel, établissement hors des territoires de la TVA, société sans établissement dans ces territoires, lecture seule, plateforme qui ne répond pas, déconnexion : que montre chaque écran ? → accès commun de la section 6, états de N9.1 à N9.8.

### 3.4 Pour le lot du code

Ce que le code de PILIQI devra créer, en plus du plan (lots L38 à L41). Rien ne s'ajoute à la base JavaScript de la maquette, qui est arrêtée. Chaque table d'un établissement utilise `BelongsToEtablissement`, chaque table de la société `BelongsToSociete` ; chaque référence vers une table d'un établissement est une clé composée vers l'unicité (`etablissement_id`, `id`), vers une table de la société une clé composée vers (`societe_id`, `id`) ; chaque table nouvelle ou changée entre dans `php artisan app:verifier-isolation`.

**Principe commun des connexions, des transmissions, des factures reçues et des périodes.** Chaque ligne :
- a un `uuid` tiré au hasard, seule désignation qui sort de la base (`isolation-et-lectures.md` ; C3 de l'étude de la partie 6 vaut aussi pour les quatre tables de `cahier/2`, partie 9, qui n'en ont pas) ;
- se relit dans la société active (connexion, facture reçue, période) ou dans l'établissement actif (transmission d'un document, totaux du jour), par son uuid, avant toute écriture, avec le document qu'elle désigne (protocole, point 2) ;
- s'écrit en ajout seul quand elle prouve quelque chose (dépôt, statut reçu ou envoyé, accord formel, attribution, refus, transmission d'une période) : rien ne s'efface, une erreur se corrige par une ligne qui suit ;
- garde l'identifiant externe de la plateforme à côté de son uuid, jamais à sa place ;
- inscrit chaque geste au journal des événements de l'établissement et, pour la connexion, l'accord, la déconnexion, l'attribution, le refus et la rectification d'une période, au journal d'audit de la société.

| Repère | Table ou colonne | Ce qui manque | Isolation | Unicités | Jeton |
|---|---|---|---|---|---|
| M9.36 | `connexions_pdp` (prévue au plan, ancien nom `mandats_pdp`) | `uuid` ; `accord_formel_numero` (texte rendu par SUPER PDP, D3), `accord_formel_signe_le`, `accord_formel_signataire_nom` et `accord_formel_signataire_qualite` (`representant_legal`, `mandataire`, figés, tels que la plateforme les rend) ; `perimetre_adresses` (liste fermée : `siren`, `siren_siret`, `code_routage`) ; `statut` à contrainte (`en_attente_accord`, `active`, `revoquee`, `remplacee`) ; `fin_services_statuts_le` (révocation + un an, D3) ; `cree_par` et `cree_par_nom` figés. | `BelongsToSociete` (existant) | (`societe_id`) pour une connexion active, contrainte partielle ; (`societe_id`, `uuid`) | — (unicité ; retour OAuth vérifié par son état) |
| M9.37 | `adresses_reception_pdp` (prévue au plan) | `uuid` ; `type` (`siren_siret`, `code_routage`) ; `inscrite_annuaire_le`, `retiree_le`, `motif_retrait` (`cession`, `siret_ferme_au_repertoire`, `demenagement`, `deconnexion`) ; un établissement fermé temporairement garde son adresse (D3). L'adresse principale SIREN est celle de la société : colonne `adresse_siren_active` de `connexions_pdp`, jamais une ligne d'établissement. | `BelongsToEtablissement` (existant), clé composée vers `connexions_pdp` par (`societe_id`, `connexion_id`) | (`etablissement_id`, `adresse`) ; une adresse en cours par (`etablissement_id`, `code_routage`) | — |
| M9.38 | `transmissions_pdp` (prévue au plan) | `uuid` ; `societe_id` (la clé de la connexion) ; `statut` à contrainte (liste fermée : `en_preparation`, `refusee_par_la_conversion`, `deposee`, `rejetee`, `refusee`, `en_litige`, `approuvee`, `encaissee_partiellement`, `encaissee`, `non_transmise_incident`) ; `motif_code` (motif de rejet ou de refus de l'annexe 7) et `motif_texte` ; `type_document` (380, 384, 386, 381, 503, figé, D6) et `cadre_facturation` (B1 à S7, figé, D6, D7) ; `facture_remplacante_id` et `avoir_interne_id` (D4, clés composées). Le flux d'une période d'e-reporting n'y entre pas : il a sa table (M9.43). | `BelongsToEtablissement` (existant) ; clés composées vers `factures`, `avoirs` et, par (`societe_id`, `connexion_id`), vers `connexions_pdp` | Existantes ; une transmission non close par document | « Transmettre » (M9.49) |
| M9.39 | `evenements_transmission_pdp` (prévue au plan, table dérivée) | `etablissement_id` et clé composée (`etablissement_id`, `transmission_id`) au lieu de la clé simple ; ni `on delete cascade`, ni suppression : ajout seul (C4) ; `statut_code` (200 à 213, 250, 251) ; `identifiant_externe` ; `recu_le`. | `BelongsToEtablissement` au lieu de la portée dérivée (C4) | (`etablissement_id`, `identifiant_externe`) : un statut reçu deux fois ne s'écrit qu'une fois | — (unicité) |
| M9.40 | `factures_recues` (nouvelle) | id, uuid, `societe_id`, `etablissement_id` (nul tant qu'elle est « À attribuer »), `identifiant_plateforme`, `adresse_destinataire` telle que reçue, `fournisseur_siren`, `fournisseur_nom` figé, `numero`, `date_facture`, `type_document`, totaux HT, TVA et TTC figés, `fichier_id` (Factur-X ou données, gardé dix ans), `statut` (`a_attribuer`, `a_traiter`, `importee`, `refusee`, `en_litige`), `attribuee_par`, `attribuee_le`, `achat_id` ou `charge_id` (ce qui en est né). Données propres à la société (`isolation-et-lectures.md` : « sa connexion et ses factures reçues SUPER PDP ») ; un établissement ne lit que ses lignes, filtre explicite et testé. | `BelongsToSociete` ; clé composée (`societe_id`, `etablissement_id`) vers `etablissements` ; clés composées vers l'achat (établissement) et la charge | (`societe_id`, `identifiant_plateforme`) ; (`societe_id`, `fournisseur_siren`, `numero`, année de `date_facture`) | « Attribuer », « Refuser », « Contester » (M9.49) |
| M9.41 | `statuts_factures_recues` (nouvelle) | id, uuid, `societe_id`, `facture_recue_id`, `statut_code` (204, 207, 210…), `motif_code`, `motif_texte`, `envoye_le`, `envoye_par` et son nom figé, `reponse_plateforme`. Ajout seul. | `BelongsToSociete` ; clé composée vers `factures_recues` | Un refus par facture reçue (contrainte partielle) | Celui du geste |
| M9.42 | `totaux_ereporting_jour` (nouvelle) | id, `etablissement_id`, `jour`, `cloture_id`, une ligne par (catégorie TLB1, TPS1, TNT1, TMA1 ; taux) : base HT, TVA, nombre de ventes facultatif ; une ligne par taux pour les encaissements de services (10.4) ; `deposee_le`, `reference_depot`, `etat` (`a_deposer`, `deposee`, `transmise`, `a_corriger`). Figés à la clôture ; une journée rattrapée a sa ligne ; un avoir compte au jour de son émission (règle existante). Lue par 012, 051, N9.6 et la partie 11 ; jamais tous les documents. | `BelongsToEtablissement` ; clé composée vers les clôtures | (`etablissement_id`, `jour`, `categorie`, `taux`, `nature` transaction ou paiement) | — (tâche de la clôture) |
| M9.43 | `periodes_ereporting` (nouvelle) | id, uuid, `societe_id`, `nature` (`transactions`, `paiements`), `regime` figé (D1), `debut`, `fin`, `echeance_debut`, `echeance_fin`, `etat` (`ouverte`, `a_transmettre`, `deposee`, `acceptee`, `rejetee`, `rectifiee`), `numero_transmission`, `type` (IN ou RE), `motif_rejet` (REJ_SEMAN, REJ_UNI, REJ_COH, REJ_PER), `transmise_le`. Données de la société : elles réunissent les établissements du SIREN. | `BelongsToSociete` | (`societe_id`, `nature`, `debut`) ; contrainte d'exclusion : deux périodes de même nature ne se chevauchent pas | « Rectifier une période » (M9.49) |
| M9.44 | `transmissions_b2bint` (nouvelle ; `b2bint_invoices` de G7) | Sens `out` : `facture_id` ou `avoir_id` ; sens `in` : `achat_id` ou `charge_id` ; `periode_id`, `etat`, identifiant du client ou du fournisseur sans SIREN (41 septies K : numéro de TVA de l'Union, code pays et nom). | `BelongsToEtablissement` pour la pièce ; clé composée (`societe_id`, `periode_id`) | Une ligne par pièce et par sens | — (tâche) |
| M9.45 | `societes` | `taille_entreprise` (`ge_eti`, `pme_micro`), `taille_declaree_par`, `taille_declaree_le`, `categorie_sirene_lue` (indice seulement, Q9.6), `obligation_emission_le` (calculée : 01/09/2026 ou 01/09/2027), `anticipation_emission_le` (choix daté, facultatif) ; en ajout seul par une table d'historique datée, comme le régime de TVA. | Existante | — | — (réglage, journal d'audit) |
| M9.46 | `factures` et `avoirs` | `circuit` figé à l'émission (`facture_electronique`, `ereporting_b2c`, `ereporting_b2bint`, `chorus_pro`, `pdf_hors_dispositif`), lu du statut figé du client et de la nature (M6.32 de l'étude de la partie 6) ; `type_document` et `cadre_facturation` figés ; sur l'avoir : `annule_facture_rejetee` (booléen) et `non_transmis` (booléen, contrainte : vrai si le précédent l'est), D4. | Existante | (`etablissement_id`, `facture_id`) pour un avoir interne | « Émission » (règle existante) |
| M9.47 | Référentiels du site, sans société ni établissement | `codes_vatex` (code, libellé, motif de PILIQI qui y mène, début, fin) ; `cadres_facturation` ; `types_document` ; `categories_ereporting` ; `motifs_refus` (code, libellé, `permet_retransmission` vrai pour ROUTAGE_ERR seulement) ; `motifs_rejet` ; `echeances_ereporting` (régime, nature, règle de période, règle d'échéance, début, fin) ; `correspondance_donnees_facture` (donnée de 41 septies D, date d'exigence, colonne de PILIQI qui la porte). Règle à écrire dans `outillage.md`, comme le propose M8.41 de l'étude de la partie 8 : un référentiel du site ne porte aucune donnée d'une société et se lit de partout. | Sans société ; aucune table d'un établissement n'y pointe par une clé : la valeur se copie et se fige | (code, début) | — (commande de l'éditeur) |
| M9.48 | Autorisations | Le référentiel a « Suivre la plateforme agréée » (`societe.plateforme.suivre`). À ajouter, à soumettre à l'éditeur avec les questions : « Attribuer les factures reçues » (société) ; « Factures reçues : refuser ou contester » (établissement, famille « commune ») ; « E-reporting : voir les périodes de la société » (qui voit la TVA de la société, règle existante pour les CA3). | Référentiel existant | — | — |
| M9.49 | Jetons | La liste fermée de `paiements-et-avoirs.md` porte l'émission et les paiements. À ajouter, à soumettre à l'éditeur : « Transmettre les factures émises avant la connexion », « Retransmettre après une erreur de routage », « Attribuer une facture reçue », « Refuser une facture reçue », « Contester une facture reçue », « Rectifier une période d'e-reporting ». L'avoir interne et la nouvelle facture de D4 ont le jeton de l'émission. | — | — | — |
| M9.50 | Lectures hors portée | À ajouter à `isolation-et-lectures.md`, « Société » : (a) les totaux du jour de l'e-reporting de tous les établissements du SIREN pour une période, lus dans `totaux_ereporting_jour`, sur la page « E-reporting » de l'espace de la société (N9.6), par qui y voit la TVA de la société, comme les cumuls de la franchise en base, personne d'autre ne voyant cette page ni aucun total du SIREN, et par la tâche qui forme ou suit la transmission de la période, depuis le contexte de la société (D1) ; (b) au tableau de bord et dans l'« À faire » de l'espace de la société, le nombre des factures rejetées, refusées ou non transmises de chaque établissement, sans nom de client ni numéro, chacun seulement dans un établissement où la personne voit ces factures ; (c) sur N9.8, la liste des factures émises et non transmises depuis la date de l'obligation, de chaque établissement de la portée de la personne où elle voit ces factures. Sans ces lignes, chacune de ces lectures est interdite. | — | — | — |
| M9.51 | Tâches planifiées | Voir la liste ci-dessous. | Chaque tâche filtre par établissement ou par société | — | — |
| M9.52 | `app:verifier-isolation` | Voir la liste ci-dessous. | — | — | — |
| M9.53 | Concurrence | Voir la liste ci-dessous. | — | — | — |
| M9.54 | Selon les questions | Q9.2, a : `factures.code_service_acheteur` et `numero_engagement` existent déjà par cahier/4 · R42 ; s'y ajoute le circuit `chorus_pro_par_plateforme`. Q9.5, a : aucune table, une page de société. Q9.6, a : `categorie_sirene_lue` (M9.45). | — | — | — |
| M9.55 | Conservation et téléchargements | Le fichier reçu, le fichier converti par SUPER PDP, le rapport de validation, chaque statut et chaque accusé d'une période se gardent dix ans (`caisse-et-clotures.md`, `emails-audit-fichiers.md`), même après une déconnexion ; les téléchargements par période (partie 11) les proposent. | Comme leur document | — | — |

**Gestes de la partie 9 : ceux que le plan a déjà et ceux à y ajouter.** Chacun a sa garde, son jeton quand il écrit, et son entrée au journal des événements ou au journal d'audit ; la note dit « déjà au plan » quand un lot de L38 à L41 l'a :

| Geste | Écran | Jeton | Note |
|---|---|---|---|
| `plateforme.connecter`, `plateforme.reprendre_accord` | N9.1 | non (unicité, état OAuth) | Déjà au plan L38 ; propriétaire seul ; mot de passe redemandé ; l'accord formel se signe chez SUPER PDP (D3). |
| `plateforme.deconnecter` | N9.1 | non (unicité) | Propriétaire seul ; nom de la société retapé et mot de passe redemandé ; D3. |
| `taille.declarer`, `emission.anticiper` | N9.1, 106 | non (réglage daté) | D2 ; journal d'audit. |
| `adresse.inscrire`, `adresse.ajouter_code_routage`, `adresse.retirer` | N9.1 | non (unicité) | Déjà au plan L38 pour l'inscription ; D3. |
| `facture_recue.attribuer` | N9.5 | oui (M9.49) | Déjà au plan L40 ; la facture se relit dans la société, l'établissement dans la portée de la personne. |
| `facture_recue.importer` | N9.4 | oui (« saisie d'un achat », règle existante) | Déjà au plan L40. |
| `facture_recue.refuser`, `facture_recue.contester` | N9.4 | oui (M9.49) | D4 ; motif de la liste ; refusé après validation de l'achat. |
| `transmission.relancer` | Fiche d'une facture | non (référence de dépôt) | Déjà au plan L39. |
| `transmission.retransmettre_routage` | N9.7 | oui (M9.49) | D4 ; seulement après un refus ROUTAGE_ERR. |
| `facture.annuler_et_refaire` | N9.7 | oui (« émission ») | D4 : avoir interne non transmis, puis nouvelle facture. |
| `factures_avant_connexion.transmettre`, `periodes.rattraper` | N9.8 | oui (M9.49) | Déjà au plan L39 pour le bouton ; D2 pour les périodes. |
| `periode.rectifier` | N9.6 | oui (M9.49) | D1 ; RE de toute la période du SIREN. |
| Onglets, filtres, pastilles d'état, aperçu d'une période, bulles « i » | Toutes | non | Affichage seul, sans appel au serveur ; la recherche, la page suivante et l'enregistrement appellent le serveur. |

**M9.51 · Tâches planifiées** (chacune filtre explicitement par établissement ou par société, protocole, point 2) :
- chaque nuit, après les clôtures, pour chaque établissement : déposer les journées closes qui ont des opérations (règle existante) et les journées rattrapées ; jamais un jour sans opération ;
- chaque jour, pour chaque société connectée, au calendrier de la métropole : former les périodes dont la fin est passée, attendre que tous les jours de la période soient clos dans chaque établissement, puis transmettre ou faire transmettre la période (D1) ; trois jours avant l'échéance d'une période non acceptée, l'« À faire » de la société le dit ; le lendemain de l'échéance, la période passe en rouge avec le rappel de la sanction ;
- chaque heure : relancer une transmission interrompue sous la même référence (règle existante) ; lire les statuts nouveaux des factures émises et reçues, par la connexion de chaque société ;
- chaque heure : recevoir les factures nouvelles de chaque société connectée et les attribuer (règle existante) ;
- chaque nuit : comparer `totaux_ereporting_jour` aux clôtures et aux documents du jour, un écart alertant l'éditeur ;
- chaque nuit : comparer les adresses de réception à l'état de chaque SIRET au répertoire Sirene ; un SIRET fermé fait retirer l'adresse (D3) ;
- le 01/08/2027, puis chaque semaine jusqu'à la connexion : une société PME non connectée voit dans l'« À faire » que l'émission et l'e-reporting deviennent obligatoires au 01/09/2027 (D2).

**M9.52 · `app:verifier-isolation`** : ajouter `factures_recues`, `statuts_factures_recues`, `totaux_ereporting_jour`, `periodes_ereporting`, `transmissions_b2bint` et les colonnes de `connexions_pdp`, `adresses_reception_pdp`, `transmissions_pdp`, `evenements_transmission_pdp` ; vérifier qu'aucune transmission ne désigne un document d'un autre établissement, qu'aucun événement ne désigne une transmission d'un autre établissement, qu'aucune facture reçue attribuée ne désigne un établissement d'une autre société ni un achat ou une charge d'un autre établissement que le sien, qu'aucune adresse ne désigne la connexion d'une autre société, qu'aucune période ne compte un jour d'un établissement d'une autre société, que les référentiels du site ne portent aucune colonne de société ni d'établissement.

**M9.53 · Concurrence** (groupe `concurrence`) :
- deux relances de la même transmission : un seul dépôt (référence de dépôt, règle existante) ;
- le même statut reçu deux fois (lecture horaire et notification) : un seul événement (unicité de l'identifiant externe) ;
- deux attributions de la même facture reçue : une seule ;
- un refus et un import de la même facture reçue au même instant : l'un passe, l'autre est refusé avec sa vraie cause ; un refus pendant la validation du brouillon : la validation tranche, le refus est refusé (D3 de l'étude de la partie 5) ;
- une journée rattrapée pendant la transmission de sa période : elle entre dans cette transmission ou dans la rectification qui suit, jamais dans aucune (verrou de la société et de la période) ;
- deux « Annuler et refaire » de la même facture rejetée : un seul avoir interne ;
- une déconnexion pendant un dépôt : le dépôt finit ou passe « non transmise : incident technique » ; aucun dépôt après la déconnexion ;
- deux retours OAuth de la même société : une seule connexion active.

**Tests à ajouter à ceux du plan** (le plan en liste déjà pour L38 à L41) :
- rythme : réel normal mensuel, ventes aux particuliers les 03/10/2027, 15/10/2027 et 25/10/2027 : trois périodes (01–10, 11–20, 21–31), échéances au 20/10, au 30/10 et au 10/11/2027 ; réel normal trimestriel : octobre entier, échéance au 10/11/2027 ; franchise en base : septembre et octobre 2027, transmission entre le 25 et le 30/11/2027 ; régime simplifié d'imposition jusqu'à la clôture du 30/11/2027 : septembre transmis entre le 25 et le 30/10/2027 ; données de paiement au réel normal : septembre avant le 10/10/2027 (D1) ;
- aucune opération dans une période : aucune transmission ; un jour sans opération : rien (règle existante) ;
- deux établissements du même SIREN, 1 000,00 € HT à 20 % et 500,00 € HT à 20 % le 05/10/2027 : la période porte 1 500,00 € HT et 300,00 € de TVA pour le SIREN ; 012 de chaque établissement ne montre que son jour (D1) ;
- journée du 15/10/2027 close le 05/11/2027, après la transmission de la période du 11 au 20/10 : rectification RE de toute la période, jamais du seul jour (D1) ;
- taille : ETI, première facture à un professionnel le 15/01/2027 sans connexion : alerte de Q9.1 ; connexion le 01/03/2027 : N9.8 liste les factures émises depuis le 15/01/2027 et les périodes des ventes aux particuliers depuis le 01/09/2026 que PILIQI tient ; PME : rien avant le 01/09/2027 (D2) ;
- rejet : FAC-MTR-2027-000120 de 1 200,00 € TTC rejetée par la plateforme : avoir interne AV-MTR-2027-000031 de 1 200,00 € TTC, non transmis, hors e-reporting ; nouvelle facture FAC-MTR-2027-000121 transmise ; la TVA de la période ne compte que la nouvelle facture (D4) ;
- refus ROUTAGE_ERR : la même facture se retransmet sans aucun changement, sans avoir ; refus MONTANT_ERR : « Annuler et refaire » seulement (D4) ;
- facture reçue : refus sans motif : refusé ; refus d'une facture déjà importée et validée : refusé ; refus avec TX_TVA_ERR : statut 210 envoyé avec son motif (D4) ;
- encaissement : facture de service de 1 200,00 € TTC à 20 % payée 600,00 € le 12/10/2027 : statut « Encaissée », 600,00 € au taux de 20 %, date du 12/10/2027 ; facture de 100,00 € TTC (60,00 € de biens, 40,00 € de service à 20 %) payée 50,00 € : 20,00 € au taux de 20 % (S144 de `CONTRADICTIONS.md`) ; services d'un particulier à 20 % et 10 % payés le même jour : deux lignes, une par taux (D5) ;
- codes : franchise avec numéro de TVA : E et VATEX-FR-FRANCHISE ; sans numéro : Z au taux 0 ; ligne sur la marge d'un particulier : TMA1 ; service électronique à un particulier établi hors de l'Union : TNT1 ; exportation à un particulier : TLB1 (S144) ; facture rectificative : type 384 (D6) ;
- acompte : facture d'acompte de 300,00 € TTC : type 386 ; facture finale de 1 000,00 € TTC qui l'impute : type 380, cadre B4 ; avoir de la facture d'acompte : type 503 (D7) ;
- isolation : un établissement ne voit ni la période du SIREN, ni « À attribuer », ni la facture reçue d'un autre établissement (« Page introuvable. ») ; une connexion d'une société ne sert jamais une autre ; une facture reçue désignée par un `id` : introuvable ;
- concurrence : M9.53 ;
- navigateur : chaque geste de N9.1 à N9.8, chaque fonctionnalité ajoutée aux écrans existants (E9.1 à E9.15), chaque défaut corrigé (F9.1 à F9.4).

**Ce que la partie 9 attend des autres parties et leur prépare.** Rien de ces parties ne se code ici :
- partie 5 : le brouillon d'achat importé garde ses totaux (S91) et le lien vers sa facture reçue ; un brouillon refusé ou contesté ne se valide jamais (D3 de l'étude de la partie 5) ;
- partie 6 : la clôture du jour fige les totaux de l'e-reporting (`totaux_ereporting_jour`) ; la nature du document et le statut figé du client (M6.32 de l'étude de la partie 6) décident du circuit ; le ticket d'un client professionnel attend C2 de l'étude de la partie 6 et Q9.3 ;
- partie 7 : les mentions de facture que la facture électronique transporte (cahier/4 · D2, point 3) ; un e-mail ne remplace jamais la plateforme (D8 de l'étude de la partie 7) ;
- partie 8 : la situation (type 380), son numéro, la retenue, l'autoliquidation (VATEX-FR-AE) et l'attestation jointe, leur codage complété après le bac à sable et la norme XP Z12-014 (D7) ; un chantier d'un marché public suit Q9.2 ;
- partie 10 : la CA3 reprend la répartition des encaissements de l'e-reporting (règle existante) ; un avoir interne d'une facture rejetée compte dans la CA3 comme tout avoir ;
- partie 11 : `totaux_ereporting_jour` sert aux tuiles et aux téléchargements ; les fichiers et les statuts se téléchargent par période ;
- parties 14 et 16 : le cabinet lit les statuts, les factures reçues partagées (`referentiel_partages_dossier`) et les périodes depuis le dossier du client, jamais dans l'établissement ; S90 de `CONTRADICTIONS.md` pour les autres plateformes de ses dossiers non liés ;
- partie 17 : 097 ne montre que la facture d'honoraires reçue (point discuté D13 de `PARTIES-ET-ECRANS.md`) ;
- partie 21 : les données des factures émises et reçues et le nom du signataire de l'accord formel entrent dans la liste des données transmises à SUPER PDP et à l'administration.

## 4. Décisions de droit

Chaque texte est prêt à copier dans `cahier/4-a-faire-verifier-par-un-professionnel.md`, au format de ses entrées ; le coordinateur leur donne leur numéro. Les compléments d'entrées existantes suivent, puis les lignes du tableau récapitulatif. Ce qui dépend du comportement de SUPER PDP, que l'étude n'a pas lu, est marqué « à vérifier sur le bac à sable ».

### Texte de D1

```markdown
## D1 · E-reporting : période, rythme et échéances selon le régime, transmission par SIREN

**Question.** À quel rythme, pour quelle période et avant quelle date les ventes aux particuliers et les encaissements de services se transmettent-ils, et que fait PILIQI d'une société qui a plusieurs établissements ?

**Décision de Claude : la clôture du jour reste la source ; PILIQI dépose chaque journée à la plateforme, lui dit le régime de TVA daté de la société, et suit chaque période du SIREN, dont la longueur et l'échéance suivent le régime, jusqu'à son acceptation ; une journée close après la transmission de sa période fait rectifier toute la période.**

**Pourquoi**

- Annexe II, 242 nonies O : les données de transaction se transmettent trois fois par mois au réel normal mensuel, une fois par mois au réel normal trimestriel et aux régimes simplifiés (298 bis, I, 1° et 302 septies A), une fois par bimestre civil en franchise en base et au remboursement forfaitaire agricole ; aucune transmission sans transaction ; « le nombre et la fréquence des transmissions s'apprécient au niveau de chacune des plateformes agréées choisies par l'assujetti ».
- Annexe IV, 41 septies M : échéances des transactions : dans les dix jours qui suivent le 10, le 20 et le dernier jour du mois (mensuel), dans les dix jours qui suivent le mois (trimestriel), entre le 25 et le 30 du mois qui suit le mois (régimes simplifiés) ou les deux mois (franchise, forfait).
- Annexe II, 242 nonies P, III et annexe IV, 41 septies P : les données de paiement se transmettent une fois par mois, dans les dix jours qui suivent le mois au réel normal, entre le 25 et le 30 du mois suivant aux régimes simplifiés ; une fois par bimestre en franchise et au forfait.
- Annexe IV, 41 septies L, II et 41 septies O, II : les ventes et les paiements des particuliers sont globalisés par jour.
- Spécifications externes, § 3.7 : les données sont agrégées par déclarant, au SIREN, et par période ; transactions et paiements se transmettent à part ; une transmission rectificative (RE) « annule et remplace l'ensemble des données agrégées » de la période ; l'unicité est le numéro de transmission, le SIREN et la période ; statuts 300 « Déposée » et 301 « Rejetée ».
- Feuille de route, étape 2 : PILIQI dit à la plateforme le régime de TVA de chaque société, qui règle la cadence.

**Ce que PILIQI fait**

1. La clôture du jour de chaque établissement fige ses totaux : par catégorie (TLB1, TPS1, TNT1, TMA1) et par taux, la base HT et la TVA des ventes aux particuliers et aux professionnels non assujettis, avoirs du jour déduits ; par taux, les encaissements de services. Rien pour un jour sans opération (règle existante).
2. Chaque journée close se dépose à la plateforme le lendemain matin, avec la référence de son dépôt ; une journée manquée se rattrape et se dépose dès sa clôture (règle existante).
3. La période suit le régime de TVA daté de la société au premier jour de la période :
   - réel normal mensuel : du 1er au 10, du 11 au 20, du 21 à la fin du mois, échéance dix jours après la fin ; paiements : le mois, échéance le 10 du mois suivant ;
   - réel normal trimestriel : le mois, échéance le 10 du mois suivant ; paiements : de même ;
   - régime simplifié agricole et régime simplifié d'imposition tant qu'il dure (`tva-exigible-et-regimes.md`, « Fin du régime simplifié ») : le mois, du 25 au 30 du mois suivant, transactions et paiements ;
   - franchise en base et remboursement forfaitaire agricole : le bimestre civil (janvier et février…), du 25 au 30 du mois qui suit, transactions et paiements ;
   - activité exonérée de TVA : aucune période, rien n'étant transmis (cahier/4 · D2).
4. Un changement de régime en cours de période (franchise perdue le 10/11, passage au mensuel validé) clôt la période en cours la veille de sa date d'effet et en ouvre une du nouveau régime ce jour-là : à vérifier sur le bac à sable et auprès d'un professionnel.
5. La période est celle du SIREN : elle réunit tous les établissements de la société. SUPER PDP forme-t-elle la transmission du SIREN depuis les journées déposées par chaque établissement, ou PILIQI doit-il la former lui-même ? À vérifier sur le bac à sable. Dans le second cas, la tâche qui la forme lit les totaux du jour de tous les établissements depuis le contexte de la société, lecture à ajouter à `isolation-et-lectures.md`.
6. Dans un établissement, 012 et 051 ne montrent que ses journées : « Déposée » à la plateforme, puis « Transmise » quand la période est acceptée, ou « À corriger » quand elle est rejetée ; jamais le total du SIREN, ni le motif d'un rejet qui pourrait venir d'un autre établissement. La période, son total, son échéance, son état (300, 301) et son motif se lisent dans l'espace de la société, par qui y voit la TVA de la société, comme les cumuls de la franchise en base ; personne d'autre ne voit un total du SIREN.
7. Une journée close, ou rattrapée, après la transmission de sa période fait transmettre une rectification (RE) de toute la période du SIREN, jamais du seul jour ; de même une régularisation qui change une journée déjà transmise. Rien d'enregistré ne se recalcule : la rectification relit les totaux figés de chaque jour.
8. Trois jours avant l'échéance d'une période non acceptée, l'« À faire » de la société le dit au propriétaire et aux administrateurs qui suivent la plateforme ; le lendemain de l'échéance, la période passe en rouge, avec le rappel de la sanction (D2).
9. Une société en lecture seule continue de transmettre ses périodes (règle existante).

**Sources**

- Code général des impôts, annexe II, art. 242 nonies M, O et P (décret n° 2026-677 du 27/07/2026), lus le 10/12/2026 (codes.droit.org, édition du 29/07/2026).
- Code général des impôts, annexe IV, art. 41 septies L, M, O et P (arrêté du 27/07/2026), lus le 10/12/2026 (codes.droit.org, édition du 01/12/2026).
- Spécifications externes de la facturation électronique, version 3.2 du 30/04/2026, § 3.7, et annexe 6 (format de l'e-reporting), lues le 10/12/2026 (impots.gouv.fr, page modifiée le 04/12/2026).

**État.** Décision prise le 10/12/2026 (étude de complétude de la partie 9). Règles à compléter (`facture-electronique.md`, `tva-exigible-et-regimes.md`) ; plan à corriger (C2). Maquette à compléter (E9.1, E9.2, N9.6). À vérifier sur le bac à sable : qui forme la transmission du SIREN, la rectification, le changement de régime. Réponse d'un professionnel : en attente.
```

### Texte de D2

```markdown
## D2 · Date de l'obligation d'émettre et de transmettre, connexion tardive, sanctions

**Question.** Depuis quand une société doit-elle émettre ses factures par la plateforme et transmettre son e-reporting, et que fait PILIQI d'une société qui se connecte après cette date ?

**Décision de Claude : la société déclare sa taille, qui fixe la date de son obligation (01/09/2026 pour une grande entreprise ou une ETI, 01/09/2027 pour une PME ou une microentreprise) ; à la connexion, PILIQI transmet tout ce qu'il tient depuis cette date et qui n'est pas parti, factures et périodes ; il dit les sanctions sans rien bloquer d'autre que ce que Q9.1 décide.**

**Pourquoi**

- CGI, 289 bis : facture électronique entre assujettis établis en France, par une plateforme agréée ; CGI, 290 et 290 A : transmission des données de transaction et de paiement.
- Spécifications externes, § 2.3.5 : obligation de réception pour tous au 01/09/2026 ; d'émission et d'e-reporting au 01/09/2026 pour toutes les entreprises sauf les PME et microentreprises (hors membres d'un assujetti unique), au 01/09/2027 pour toutes ; FAQ « Je découvre », 5.1.
- FAQ « J'approfondis », 1.1 : la taille suit l'article 51 de la loi n° 2008-776 et le décret n° 2008-1354 (cités d'après [S10], non relus) ; elle s'apprécie au 01/01/2025, sur le dernier exercice clos avant cette date ou, à défaut, sur le premier exercice clos après ; l'entreprise est l'unité légale, le SIREN.
- FAQ « Je découvre », 1.3 et 5.2 : l'émission peut s'anticiper, sans avancer l'e-reporting ; jusqu'à l'obligation, toute forme de facture reste permise, le client devant accepter la facture électronique.
- CGI, 1737, III : 50 € par facture qui n'est pas émise sous forme électronique, plafonnés à 15 000 € par année civile ; 1737, IV bis : défaut de réception, mise en demeure, puis 500 €, puis 1 000 € tous les trois mois ; 1788 D : 500 € par transmission manquée de données de transaction, 500 € de données de paiement, chacune plafonnée à 15 000 € par année civile ; 1737, V et 1788 D : la première infraction de l'année et des trois années précédentes, réparée spontanément ou dans les trente jours d'une demande, n'est pas sanctionnée.

**Ce que PILIQI fait**

1. Paramètres fiscaux de la société : « Taille de l'entreprise au sens de la loi de modernisation de l'économie : grande entreprise ou ETI / PME ou microentreprise », menu sans valeur par défaut, déclaré par le propriétaire ou l'administrateur qui peut modifier les réglages fiscaux, daté, en ajout seul, inscrit au journal d'audit ; l'aide reprend les critères de la FAQ et la date du 01/01/2025. Q9.6 dit si la catégorie lue au répertoire Sirene est proposée.
2. La date de l'obligation d'émettre et de transmettre en découle : 01/09/2026 ou 01/09/2027 ; une société peut anticiper l'émission à une date qu'elle choisit, sans avancer l'e-reporting. À compter du 01/09/2027, la question ne se pose plus : toute société est obligée, et le menu disparaît des sociétés qui ne l'ont pas rempli.
3. Une société validée qui n'est pas connectée à sa date d'obligation voit dans son « À faire », au propriétaire, « Votre société doit émettre ses factures par une plateforme agréée depuis le JJ/MM/AAAA : connectez-la. », et chaque émission d'une facture à une entreprise assujettie suit Q9.1.
4. À la connexion (N9.8), PILIQI liste et propose de transmettre, par un geste du propriétaire :
   - les factures émises depuis la date de l'obligation et qui ne sont pas parties (règle existante pour le bouton, élargie à cette date) ;
   - les périodes d'e-reporting depuis la date de l'obligation, formées des journées que PILIQI tient, dans l'ordre (D1) ;
   - avant la date de l'obligation, rien : les factures et les journées antérieures ne se transmettent pas.
5. L'aide de N9.1 et de N9.8 dit les sanctions et l'exception de la première infraction réparée ; PILIQI ne calcule aucune amende.
6. Une société dont aucun établissement n'est dans un territoire de la TVA n'a ni date d'obligation ni question de taille (règle existante).

**Sources**

- Code général des impôts, art. 289 bis, 290, 290 A, 1737 et 1788 D, lus le 10/12/2026 (codes.droit.org, édition du 21/11/2026).
- Spécifications externes, version 3.2 du 30/04/2026, § 2.3.5, lues le 10/12/2026.
- impots.gouv.fr, FAQ « Je découvre la facturation électronique » (version du 01/09/2026), 1.3, 5.1, 5.2, et FAQ « J'approfondis la facturation électronique » (version du 01/09/2026), 1.1, 2.4, 2.5, lues le 10/12/2026.

**État.** Décision prise le 10/12/2026 (étude de complétude de la partie 9). Règles à corriger (C3) et à compléter (`facture-electronique.md`, `societe-et-etablissements.md`, « Identité et réglages communs ») ; plan et feuille de route à corriger (C2). Maquette à compléter (N9.1, N9.8, E9.9). Réponse d'un professionnel : en attente.
```

### Texte de D3

```markdown
## D3 · Connexion, accord formel, adresses de l'annuaire, changement de plateforme

**Question.** Qui signe l'accord formel qui fait de SUPER PDP la plateforme de réception de la société, quelles adresses l'annuaire reçoit-il, et que devient la société qui quitte SUPER PDP ?

**Décision de Claude : le propriétaire connecte la société ; l'accord formel se signe chez SUPER PDP, par le représentant légal ou un mandataire, ce que PILIQI dit avant la connexion ; PILIQI garde le numéro et la date de l'accord ; l'adresse principale SIREN mène à « À attribuer » ; une déconnexion arrête tout envoi par PILIQI sans effacer aucune trace.**

**Pourquoi**

- Annexe II, 242 nonies E bis : la plateforme du destinataire doit disposer de son accord formel pour actualiser l'annuaire ; l'accord est daté et signé par l'assujetti ou son mandataire, conservé et numéroté par la plateforme, gardé trois ans après sa fin.
- Annexe IV, 41 septies A bis : l'accord porte l'identité du destinataire et des plateformes, la date d'effet, le périmètre des adresses (SIREN ; SIREN_SIRET ; SIREN_SIRET_CODEROUTAGE ; SIREN_SUFFIXE) ; « 6° Le document est daté et signé par le représentant légal de l'assujetti » ; numéro SIREN Entreprise_SIREN Plateforme_AAAAMMJJ_numéro d'ordre.
- Annexe II, 242 nonies F : la plateforme assure un niveau de garantie substantiel de l'identification de l'utilisateur ; jusqu'au 31/12/2029, une vérification fiable de son identité et de sa qualité de représentant légal, mandataire ou délégataire, et deux facteurs dont un dynamique.
- Annexe II, 242 nonies E ter et E quater : changement de plateforme à tout moment, formalités par la plateforme d'arrivée ; l'ancienne maintient un an le service des statuts et fournit, sur demande, dans les cinq jours ouvrés, toute information utile.
- Annexe II, 242 nonies H : l'annuaire se met à jour chaque jour à partir du répertoire Sirene.

**Ce que PILIQI fait**

1. Connexion (N9.1) : geste du propriétaire seul (règle existante), mot de passe redemandé. Avant de partir chez SUPER PDP, PILIQI dit : « SUPER PDP vérifiera votre identité et vous fera signer l'accord qui la désigne pour recevoir vos factures. Cet accord se signe par le représentant légal de la société, ou par une personne qui a son mandat. » Le nom du représentant légal lu au registre national des entreprises à l'inscription s'affiche quand PILIQI le tient (`inscription-et-verification.md`).
2. PILIQI garde de l'accord ce que SUPER PDP lui rend : son numéro, sa date, le nom et la qualité du signataire, le périmètre ; il ne garde ni pièce d'identité ni document signé. Tant que SUPER PDP n'a pas l'accord, la connexion reste « En attente de l'accord formel » : rien ne se reçoit ni ne s'émet par elle. Le format de ce que SUPER PDP rend est à vérifier sur le bac à sable.
3. Périmètre : l'adresse principale SIREN de la société, une adresse SIREN_SIRET par établissement d'un territoire de la TVA (règle existante), ses codes de routage ; une facture adressée au seul SIREN ou à un code inconnu va à « À attribuer » (règle existante). Les adresses à suffixe ne se créent pas dans PILIQI : limite connue, dite dans l'aide de N9.1.
4. Un établissement fermé temporairement garde son adresse et reçoit ses factures ; un établissement cédé, ou dont le SIRET est fermé au répertoire Sirene, voit son adresse retirée le jour de la cession ou de la lecture, inscrit au journal des événements de l'établissement ; un déménagement (nouveau SIRET) retire l'ancienne adresse et inscrit la nouvelle le même jour.
5. Déconnexion : geste du propriétaire seul, nom de la société retapé et mot de passe redemandé ; PILIQI dit : « L'émission et la réception par une plateforme agréée restent obligatoires. Après la déconnexion, PILIQI n'envoie plus rien : choisissez une autre plateforme agréée, qui reprendra vos adresses à l'annuaire. » ; plus aucune émission par PILIQI, les factures à une entreprise assujettie suivant Q9.1 ; les fichiers, statuts et accusés déjà reçus se gardent dix ans ; les statuts que SUPER PDP maintient un an se lisent encore, tant que le jeton d'accès le permet (à vérifier sur le bac à sable).
6. Avant la validation de la société, la connexion se prépare mais rien ne se transmet (règle existante) ; la page le dit.

**Sources**

- Code général des impôts, annexe II, art. 242 nonies E, E bis, E ter, E quater, F et H, lus le 10/12/2026 (codes.droit.org, édition du 29/07/2026).
- Code général des impôts, annexe IV, art. 41 septies A bis, lu le 10/12/2026 (codes.droit.org, édition du 01/12/2026).
- impots.gouv.fr, FAQ « Je découvre la facturation électronique » (version du 01/09/2026), 2.1 et 2.2, lue le 10/12/2026.

**État.** Décision prise le 10/12/2026 (étude de complétude de la partie 9). Règles à compléter (`facture-electronique.md`, `comptes-et-equipe.md`). Maquette à dessiner (N9.1). À vérifier sur le bac à sable : ce que SUPER PDP rend de l'accord formel, la lecture des statuts après déconnexion. Réponse d'un professionnel : en attente.
```

### Texte de D4

```markdown
## D4 · Cycle de vie : statuts, facture rejetée ou refusée, refus d'une facture reçue

**Question.** Quels statuts PILIQI suit-il et envoie-t-il, que fait-il d'une facture émise que la plateforme rejette ou que le client refuse, et comment la société refuse-t-elle une facture reçue ?

**Décision de Claude : PILIQI suit les quatre statuts obligatoires et montre les facultatifs reçus ; une facture rejetée ou refusée s'annule par un avoir interne, non transmis, puis une nouvelle facture, sauf un refus pour erreur de routage, après lequel la même facture se retransmet sans changement ; un refus de facture reçue porte un motif de la liste officielle et ne se reprend pas.**

**Pourquoi**

- Annexe IV, 41 septies G : statuts « Dépôt » (acceptation par la plateforme de l'émetteur), « Rejet » (par la plateforme de l'émetteur ou du destinataire, formats ou contrôles non conformes), « Refus » (par le destinataire), « Encaissée » (par l'émetteur, avec les données de paiement) ; ils vont à l'administration et à la plateforme de l'autre partie.
- Spécifications externes, § 3.6.4 : statuts 200 Déposée, 210 Refusée, 212 Encaissée et 213 Rejetée obligatoires ; 201 à 209 et 211 facultatifs ; « Dans les cas des statuts « Refusée » ou « Rejetée », le fournisseur doit procéder à une annulation comptable (avoir interne). Cette opération ne doit pas générer de flux de données réglementaires (F1) au PPF. »
- Spécifications externes, § 3.6.9 : un rejet des données réglementaires par le PPF (251) dû à leur constitution depuis une facture conforme se corrige par la plateforme, sous le même numéro ; un rejet dû aux données de la facture demande à l'entreprise d'analyser et de corriger, numéro compris.
- Annexe 7, « Tableau des motifs de refus » : ROUTAGE_ERR, « Post correction de l'annuaire par le destinataire de la facture, la facture peut-être transmise à nouveau (Sans aucun changement sur les données de la facture) » ; les autres motifs (MONTANT_ERR, TX_TVA_ERR, LIVR_INCOMP, TRANSAC_INC, CALCUL_ERR, NON_CONFORME…) n'ont pas cette voie.
- FAQ « Je découvre », 3.2 : le refus est motivé et définitif ; le litige et la suspension sont des statuts du dialogue entre les parties.
- Unicité d'une facture : numéro, SIREN du fournisseur, année (spécifications, § 3.6.7) ; une facture rejetée n'est pas intégrée (§ 3.6.8).

**Ce que PILIQI fait**

1. Chaque document transmis porte son état : « En préparation », « Refusée par la conversion » (rapport de validation de SUPER PDP en erreur avant tout dépôt, règle existante), « Déposée » (200), « Rejetée » (213), « Refusée par le client » (210), « En litige » (207), « Approuvée » (205), « Encaissée partiellement » ou « Encaissée » (212), « Non transmise : incident technique » (état de PILIQI, règle existante). Les statuts facultatifs reçus s'affichent ; PILIQI n'en envoie que ceux de Q9.4.
2. Rapport de validation en erreur avant tout dépôt, sans statut de la plateforme : PILIQI corrige les seules données de transmission ajoutées hors du document émis (adresse, code de routage, référence d'acheteur) et redépose sous le même numéro (règle existante, gardée pour ce cas) ; une erreur dans le document lui-même se corrige comme au point 3.
3. Facture « Rejetée » (213), ou « Refusée par le client » (210) pour un autre motif que ROUTAGE_ERR : la fiche propose « Annuler et refaire » (N9.7) : PILIQI émet un avoir interne de toute la facture, numéroté dans la suite des avoirs, avec la mention « Annulation de la facture N rejetée par la plateforme » ou « refusée par le client », jamais transmis ni compté dans l'e-reporting ; puis une nouvelle facture, nouveau numéro, qui reprend ce que l'émetteur corrige. L'avoir et la nouvelle facture entrent dans la TVA de leur période, l'avoir annulant la TVA de la facture rejetée ; un paiement reçu sur la facture rejetée passe sur la nouvelle facture (règle des avoirs).
4. Refus ROUTAGE_ERR : la fiche propose « Retransmettre », une fois l'annuaire corrigé par le client ; la même facture repart sans aucun changement.
5. Rejet des données réglementaires par le PPF (251) : la plateforme régénère et redépose (premier cas de § 3.6.9) ; PILIQI le montre ; un second rejet de même motif suit le point 3.
6. Facture reçue : « Refuser » demande un motif de la liste officielle et un texte facultatif, envoie le statut 210, et ne se reprend pas ; « Contester » envoie le statut 207 « En litige », que le fournisseur peut lever ; une facture importée et validée ne se refuse plus (D3 de l'étude de la partie 5) ; un brouillon né d'une facture refusée ou contestée ne se valide jamais (même décision).
7. Chaque refus, contestation, annulation et retransmission s'inscrit au journal des événements de l'établissement et au journal d'audit de la société ; l'« À faire » de l'établissement montre chaque facture à traiter, celui de la société n'en donne que le nombre par établissement (M9.50).

**Sources**

- Code général des impôts, annexe IV, art. 41 septies G et H, lus le 10/12/2026 (codes.droit.org, édition du 01/12/2026).
- Spécifications externes, version 3.2 du 30/04/2026, § 3.6.4 à 3.6.10, et annexe 7 (version 1.9), onglet « Tableau des motifs de refus », lus le 10/12/2026.
- impots.gouv.fr, FAQ « Je découvre la facturation électronique » (version du 01/09/2026), 3.2, lue le 10/12/2026.
- Norme AFNOR XP Z12-012 (cycle de vie) : non lue (payante) ; les spécifications la citent pour la liste complète des statuts.

**État.** Décision prise le 10/12/2026 (étude de complétude de la partie 9). Règle à corriger (C1). Maquette à dessiner (N9.4, N9.7) et à compléter (E9.3). À vérifier sur le bac à sable : si un rapport de validation en erreur produit un statut 213. Réponse d'un professionnel : en attente.
```

### Texte de D5

```markdown
## D5 · Données de paiement : statut « Encaissée » et paiements des ventes aux particuliers

**Question.** Que portent les données de paiement des services, quelle date, et que fait PILIQI d'un paiement qui ne se rattache pas encore à une facture ?

**Décision de Claude : chaque encaissement de services hors option pour les débits part avec la date de son encaissement effectif et son montant par taux : sur la facture électronique, par le statut « Encaissée » ; pour les ventes aux particuliers, agrégé par jour et par taux dans le flux de la période.**

**Pourquoi**

- CGI, 290 A : données de paiement des opérations dont la TVA est exigible à l'encaissement, hors celles dont le client est redevable ; II : y compris les marchés publics.
- Annexe II, 242 nonies P, I : SIREN, période ou date de la facture, « date d'encaissement effectif », « montant encaissé en euros, par taux d'imposition », numéro de la facture.
- Annexe IV, 41 septies O : paiements des particuliers globalisés par jour ; sur une facture électronique, par le statut « encaissée » ; à défaut de pouvoir le mettre à jour sur la période, les paiements non rattachés à une facture passent agrégés dans le flux.
- Annexe 7, G7.45 : un statut « Encaissée » dont le montant n'est pas réparti par taux est rejeté (REJ_ENCAISSEMENT) ; annexe 6, TT-96 à TT-99 : date, taux et montant de chaque ligne de paiement.
- Spécifications externes, § 3.7 : un paiement reçu avant son rapprochement peut se déclarer dans le flux, puis se rectifier.

**Ce que PILIQI fait**

1. Facture électronique d'un service, hors option pour les débits et hors autoliquidation : à chaque paiement, PILIQI envoie le statut « Encaissée » avec la date d'encaissement effectif (le jour du paiement saisi, ou la date de valeur d'un paiement rapproché de la banque quand elle est notée), son montant par taux, issu de la répartition des encaissements (règle existante, S144 de `CONTRADICTIONS.md`), et le numéro de la facture.
2. Ventes aux particuliers : les encaissements de services du jour, une ligne par taux, dans le flux des paiements de la période (D1).
3. Ticket d'un client professionnel transformé en facture (cahier/4 · R10) : la date d'encaissement est celle du paiement du ticket, jamais celle du geste ; le paiement déjà déclaré dans les ventes aux particuliers suit Q9.3.
4. Acompte d'un service reçu avant la facture : il part dans les paiements du jour de sa réception, comme la règle le dit déjà (cahier/4 · S20).
5. Contre-passation d'un paiement déjà déclaré : son effet dans le statut « Encaissée » (montant négatif, motif ANNUL_ENC ou nouveau statut) est à vérifier sur le bac à sable ; pour les ventes aux particuliers, il se déduit au jour de la contre-passation, par taux.
6. Entité publique : ses encaissements de services entrent dans les paiements (règle existante), par le statut « Encaissée » si sa facture passe par la plateforme (Q9.2), sinon agrégés dans le flux.

**Sources**

- Code général des impôts, art. 290 A, lu le 10/12/2026 (codes.droit.org, édition du 21/11/2026).
- Code général des impôts, annexe II, art. 242 nonies P (édition du 29/07/2026) et annexe IV, art. 41 septies N, O et P (édition du 01/12/2026), lus le 10/12/2026.
- Spécifications externes, version 3.2 du 30/04/2026, § 3.7, annexe 6 (version 1.10) et annexe 7 (version 1.9), G7.45, lues le 10/12/2026.

**État.** Décision prise le 10/12/2026 (étude de complétude de la partie 9). Règle à compléter (`facture-electronique.md`, « Encaissement des services »). Maquette à corriger (F9.2). À vérifier sur le bac à sable : la contre-passation. Réponse d'un professionnel : en attente.
```

### Texte de D6

```markdown
## D6 · Codes de la facture électronique et de l'e-reporting

**Question.** Quels codes PILIQI envoie-t-il pour les cas que la règle laisse « à relire dans les spécifications externes » ?

**Décision de Claude : PILIQI tient une table des codes du site, datée, qui relie chaque nature, motif et document de PILIQI à son code officiel ; les codes ci-dessous y entrent ; un cas sans code reste non transmis, avec son message (règle existante).**

**Pourquoi**

- Annexe 7, G1.68 : catégories de l'e-reporting TLB1 (livraisons de biens soumises à la TVA), TPS1 (prestations soumises), TNT1 (opérations non soumises à la TVA en France, dont 258 A, I, 1° et 259 B), TMA1 (régime de la marge : 266, 1, e ; 268 ; 297 A ; articles cités par l'annexe 7, non relus) ; annexe II, 242 nonies M, I, 4°.
- Annexe 7, G1.102 et G1.47 : code E exige le numéro de TVA du vendeur ; « Les entreprises en franchise en base ne disposant pas systématiquement d'un numéro de TVA pourront utiliser un code Z » ; le journal des versions retire VATEX-FR-CGI293B au profit de VATEX-FR-FRANCHISE.
- Annexe 7, référentiel VATEX : VATEX-FR-AE « Exempt based on 2 of article 283 of the General Tax Code », « Only for domestic invoicing in France » ; VATEX-FR-CGI261-1 à VATEX-FR-CGI261E-2 ; VATEX-FR-CNWVAT, avoir net de taxe, seulement sur un avoir (G6.21).
- Annexe 7, G2.32 : les données d'une facture qui ne porte que des codes O, ou que des codes E d'un motif de 261 à 261 E, sont rejetées : c'est la facture toute exonérée que la règle remet en PDF.
- Annexe 7, G1.01 : types autorisés 380, 384, 386, 381, 503 et leurs variantes auto-facturées ou affacturées ; aucun autre.
- Annexe IV, 41 septies K : identifiant d'un client sans SIREN (numéro de TVA de l'Union, code pays et nom…) ; 41 septies D : données exigées au 01/09/2026 et au 01/09/2027.
- S144 de `CONTRADICTIONS.md` : une exportation à un particulier va en TLB1, une ligne à 0 % porte son motif.

**Ce que PILIQI fait**

1. Catégories des ventes aux particuliers : TLB1 pour les biens, articles fabriqués compris, exportation comprise ; TPS1 pour les services, restauration sur place et repas d'un hébergement compris ; TNT1 pour les ventes à distance de biens dans l'Union au-delà du seuil et les services de 259 B à un particulier établi hors de l'Union (`territoires-et-ventes-hors-de-france.md`, « Prestation à un particulier établi hors de l'Union ») ; TMA1 pour la marge, par jour et par taux (règle existante).
2. Franchise en base : E avec VATEX-FR-FRANCHISE quand la société a un numéro de TVA intracommunautaire dans son identité ; sinon Z au taux 0, avec la mention de la franchise sur le document (règle existante pour la mention).
3. Sous-traitance de travaux de construction autoliquidée : catégorie AE, VATEX-FR-AE ; que ce code couvre le 2 nonies de l'article 283 du CGI (article non relu pour cette étude ; CIBS au 01/01/2027) reste à confirmer par un professionnel.
4. Facture mixte qui porte des lignes exonérées par un motif de 261 à 261 E : ces lignes en E avec le code VATEX-FR-CGI261… de leur motif ; une facture toute exonérée reste en PDF (règle existante, G2.32).
5. Types : facture 380 ; facture de situation 380 (D7) ; facture d'acompte 386 ; facture rectificative 384, avec la référence de la facture rectifiée et, au 01/09/2027, sa date ; avoir 381 ; avoir d'une facture d'acompte 503 ; un avoir d'escompte sans TVA porte VATEX-FR-CNWVAT.
6. Client sans SIREN (e-reporting international, Monaco) : l'identifiant de 41 septies K, lu de sa fiche (numéro de TVA, sinon code pays et nom).
7. La table `correspondance_donnees_facture` relie chacune des données de 41 septies D à sa colonne dans PILIQI, avec sa date d'exigence ; un test vérifie qu'aucune donnée exigée à une date n'est vide dans une facture émise après elle.
8. Débours et taxe de séjour hors de la base de la TVA : leur codage n'a pas été trouvé dans les annexes lues ; il reste à relire (norme XP Z12-014, bac à sable) avant d'être codé (règle existante).

**Sources**

- Spécifications externes, version 3.2 du 30/04/2026, annexe 7 (version 1.9 : G1.01, G1.47, G1.68, G1.102, G2.32, G6.21, référentiel VATEX, journal des versions) et annexe 1 (format sémantique), lues le 10/12/2026.
- Code général des impôts, annexe II, art. 242 nonies M (édition du 29/07/2026) et annexe IV, art. 41 septies D et K (édition du 01/12/2026), lus le 10/12/2026.

**État.** Décision prise le 10/12/2026 (étude de complétude de la partie 9). Règle à compléter (`facture-electronique.md`, « Une vente à 0 % se transmet avec la catégorie de son motif »). Maquette à corriger (F9.3). À confirmer : VATEX-FR-AE pour 283, 2 nonies ; débours et taxe de séjour. Réponse d'un professionnel : en attente.
```

### Texte de D7

```markdown
## D7 · Acomptes, situations, retenue de garantie et autoliquidation dans la facture électronique

**Question.** Comment se codent une facture d'acompte, la facture qui l'impute, une facture de situation, sa retenue de garantie et l'attestation d'assurance jointe ?

**Décision de Claude : facture d'acompte de type 386 ; facture définitive après acompte en cadre B4, S4 ou M4 ; avoir d'acompte de type 503 ; situation de type 380, transmise avec son TTC entier ; le codage du numéro de situation, de la retenue de garantie et de l'attestation jointe se décide après le bac à sable et la norme XP Z12-014, aucun n'étant fixé par les textes lus ; d'ici là, ils s'écrivent en texte dans la note de la facture.**

**Pourquoi**

- Annexe 7, G1.01 : factures d'acompte 386 (et 500 auto-facturée) ; avoir de facture d'acompte 503 ; aucun type de situation.
- Annexe 7, G1.02 : cadres B1, S1, M1 (dépôt d'une facture), B2, S2, M2 (déjà payée), B4, S4, M4 (facture définitive après acompte), S5 (sous-traitant), S6 (cotraitant), B7, S7 (facture ayant fait l'objet d'un e-reporting).
- Annexe 7, G1.60 : en cadre B4, S4 ou M4, le type ne peut être ni 386, ni 500, ni 503.
- Annexe 1 (format sémantique) : remises et charges au niveau du document (BG-20, BG-21) ; aucune donnée propre à une retenue de garantie n'y a été trouvée.
- Annexe 7 : règles des pièces jointes G4.14 à G4.17 citées par le journal des versions, leur texte absent de l'onglet lu.
- Annexe IV, 41 septies D : date de l'acompte parmi les données exigées dès le 01/09/2026.

**Ce que PILIQI fait**

1. Facture d'acompte : type 386, cadre B1, S1 ou M1 selon la nature de ses lignes, avec la date de versement de l'acompte (règle existante).
2. Facture finale qui impute des acomptes : type 380, cadre B4, S4 ou M4 ; les acomptes imputés dans le montant déjà payé (règle existante pour le crédit d'avoir).
3. Avoir d'une facture d'acompte : type 503 ; avoir d'une facture finale : 381.
4. Ventes aux particuliers : l'acompte d'un bien dans les transactions du jour de son encaissement, celui d'un service dans les paiements ; la vente finale ne déclare que le reste (règle existante) : aucun code de régularisation n'est nécessaire dans le flux agrégé, la vente finale étant déjà nette des acomptes.
5. Facture de situation (partie 8) : type 380, cadre S1, B1 ou M1, ou S4, B4, M4 quand elle impute un acompte. La retenue de garantie ne change ni la base ni la TVA : la situation se transmet avec son TTC entier, et la retenue, son taux et son échéance s'écrivent dans la note de la facture et ses conditions de paiement, en texte, avec le numéro de situation, tant que leur codage n'est pas fixé ; l'attestation d'assurance (D6 de l'étude de la partie 8) se joint comme pièce jointe si SUPER PDP l'accepte, sinon son assureur, son contrat et sa période s'écrivent dans la note. Tout ce point est à vérifier sur le bac à sable et dans la norme XP Z12-014 avant les lots L32 et L39 ; une facture de situation ne se remet jamais en PDF à la place de la facture électronique (D8 de l'étude de la partie 7).
6. Sous-traitance de travaux autoliquidée : VATEX-FR-AE (D6) ; le cadre S5 (« dépôt par un sous-traitant ») vise le paiement direct d'un sous-traitant, que PILIQI ne gère pas.

**Sources**

- Spécifications externes, version 3.2 du 30/04/2026, annexe 7 (version 1.9 : G1.01, G1.02, G1.60) et annexe 1, lues le 10/12/2026.
- Code général des impôts, annexe IV, art. 41 septies D, lu le 10/12/2026 (codes.droit.org, édition du 01/12/2026).
- Norme AFNOR XP Z12-014 (cas d'usage) : non lue (payante).

**État.** Décision prise le 10/12/2026 (étude de complétude de la partie 9). Règles à compléter (`facture-electronique.md`, « Acomptes » ; `prix-et-tva.md`, « Chantiers »). À vérifier : situation, retenue, attestation jointe (bac à sable, XP Z12-014). Réponse d'un professionnel : en attente.
```

### Complément de cahier/4 · S20 (à ajouter à l'entrée existante)

- **Ce que PILIQI fait, nouveau point :** « Facture d'acompte de type 386 ; facture finale qui impute un acompte en cadre B4, S4 ou M4, jamais de type 386, 500 ou 503 ; avoir d'une facture d'acompte de type 503. Dans l'e-reporting des ventes aux particuliers, l'acompte d'un bien entre dans les transactions du jour de son encaissement et la vente finale n'en déclare que le reste : aucun code de régularisation n'est nécessaire dans le flux agrégé (D7 de l'étude de la partie 9). »
- **Ce sur quoi repose la décision, à compléter par :** « Spécifications externes, version 3.2 du 30/04/2026, annexe 7 (G1.01, G1.02, G1.60) et § 3.7 (bloc 10.3 : transactions déclarées « qu'elles aient fait l'objet d'une facture ou non »), lues le 10/12/2026. »
- **Questions au professionnel, à compléter par :** « Réponse lue à la question « Où va l'acompte d'un bien vendu à un particulier dans l'e-reporting ? » : dans les transactions du jour de son encaissement, la vente finale nette des acomptes. »
- **État, à compléter par :** « Complétée le 10/12/2026 (étude de complétude de la partie 9). »

### Complément de cahier/4 · D2 (à ajouter à l'entrée existante)

- **Ce que PILIQI fait, nouveaux points :** « Le rythme de l'e-reporting suit le régime de TVA daté (D1 de l'étude de la partie 9) : un franchisé transmet tous les deux mois, entre le 25 et le 30 du mois qui suit le bimestre, ses transactions comme ses paiements ; la date de l'obligation d'émettre et de transmettre suit la taille déclarée (D2 de la même étude). »
- **Ce sur quoi repose la décision, à compléter par :** « Annexe II, art. 242 nonies O et P (décret n° 2026-677 du 27/07/2026) et annexe IV, art. 41 septies M et P (arrêté du 27/07/2026), lus le 10/12/2026. »
- **État, à compléter par :** « Complétée le 10/12/2026 (étude de complétude de la partie 9). »

### Complément de cahier/4 · D11 (à ajouter à l'entrée existante)

- **Ce sur quoi repose la décision, à compléter par :** « impots.gouv.fr, FAQ « J'approfondis la facturation électronique » (version du 01/09/2026), lue le 10/12/2026 : 2.6 et 2.8, les opérations d'un fournisseur de métropole avec un client de Guyane, de Mayotte ou d'une collectivité entrent dans son e-reporting ; 2.7 et 2.9, une entreprise établie en Guyane, à Mayotte ou dans une collectivité n'est pas concernée par la facture électronique, sauf l'e-reporting de CGI, 290, II, pour une opération située en France soumise à la TVA dont elle est redevable, qui lui fait choisir une plateforme agréée. CGI, 290, II, lu le 10/12/2026 : « pour lesquelles ils sont redevables de la taxe ». »
- **Questions au professionnel, à compléter par :** « Réponse lue à la question de la revérification : la lecture de la règle est confirmée ; les opérations de 290, II sont celles que les limites connues de ces territoires excluent déjà (bien livré droits acquittés dans un territoire de la TVA, service électronique à un particulier d'un territoire de la TVA) ; un établissement de ces territoires qui en ferait une devrait transmettre hors de PILIQI. Reste à confirmer auprès de SUPER PDP qu'une société sans établissement dans un territoire de la TVA peut garder une adresse de réception sans être destinataire obligé. »
- **État, à compléter par :** « Complétée le 10/12/2026 (étude de complétude de la partie 9). »

### Complément de cahier/4 · D13 (à ajouter à l'entrée existante)

- **Ce que PILIQI fait, nouveau point :** « La taille se déclare dans les paramètres fiscaux de la société (grande entreprise ou ETI ; PME ou microentreprise), appréciée au 01/01/2025 sur le dernier exercice clos ; elle fixe la date de l'obligation d'émettre et de transmettre, et ne sert plus après le 01/09/2027 (D2 de l'étude de la partie 9). »
- **État, à compléter par :** « Complétée le 10/12/2026 (étude de complétude de la partie 9). »

### Complément de cahier/4 · R10 (à ajouter à l'entrée existante)

- **Questions au professionnel, à compléter par :** « Réponse lue à la question de la date du statut « encaissée » : la date d'encaissement effectif (annexe II, 242 nonies P, I, 3°), donc celle du paiement du ticket, jamais celle du geste (D5 de l'étude de la partie 9). Le cadre de facturation B7 ou S7 (« facture … ayant fait l'objet d'un e-reporting (TVA déjà collectée) », annexe 7, G1.02) offre une autre voie que l'avoir d'annulation du ticket : le choix est soumis à l'éditeur (Q9.3 de la même étude), avec C2 de l'étude de la partie 6. »
- **État, à compléter par :** « Complétée le 10/12/2026 (étude de complétude de la partie 9). »

### Complément de cahier/4 · R13 (à ajouter à l'entrée existante)

- **Ce que PILIQI fait, nouveau point :** « Le client ou le fournisseur sans SIREN est désigné par l'identifiant de 41 septies K (numéro de TVA de l'Union, sinon code pays et nom) ; le rythme des transmissions internationales suit celui des transactions (D1 et D6 de l'étude de la partie 9). »
- **Ce sur quoi repose la décision, à compléter par :** « CGI, 290, I, 1°, 3° et 4°, lu le 10/12/2026 ; annexe II, 242 nonies M, II et annexe IV, 41 septies K, lus le 10/12/2026. Les articles L. 216-36, L. 216-47 et L. 216-48 du CIBS restent cités d'après la lecture du 09/12/2026 : l'édition du CIBS du 10/10/2026 n'a pas encore le livre de la TVA. »
- **État, à compléter par :** « Complétée le 10/12/2026 (étude de complétude de la partie 9). »

### Complément de cahier/4 · R42 (à ajouter à l'entrée existante)

- **Questions au professionnel, à compléter par :** « Réponse lue à la question « Une facture à une entité publique peut-elle partir par la plateforme du vendeur vers Chorus Pro grâce à l'annuaire ? » : oui, c'est même la cible ; le dépôt direct sur Chorus Pro reste permis, à titre provisoire (FAQ « Je découvre », 11.1 ; spécifications externes, § 2.3.7). Réponse lue à la question des données de transaction : la facture à une entité publique est dans la facture électronique ; ses données réglementaires (F1) partent par la plateforme d'émission, SUPER PDP ou Chorus Pro, jamais dans l'e-reporting (spécifications, § 2.3.8). Le choix du circuit est soumis à l'éditeur (Q9.2 de l'étude de la partie 9). Le code de la commande publique n'a pas été relu. »
- **État, à compléter par :** « Complétée le 10/12/2026 (étude de complétude de la partie 9). »

### Lignes du tableau récapitulatif

```markdown
| D1 | E-reporting : période, rythme et échéances, SIREN | Clôture du jour source ; dépôt chaque jour ; période selon le régime daté (décade, mois, bimestre) ; échéances de 41 septies M et P ; total du SIREN dans l'espace de la société seulement ; rectification de toute la période | `facture-electronique.md`, `tva-exigible-et-regimes.md`, `isolation-et-lectures.md` | Décision prise le 10/12/2026 ; plan à corriger (C2) ; bac à sable ; réponse en attente |
| D2 | Date de l'obligation, connexion tardive, sanctions | Taille déclarée ; 01/09/2026 ou 01/09/2027 ; rattrapage des factures et des périodes depuis cette date ; sanctions dites | `facture-electronique.md`, `societe-et-etablissements.md` | Décision prise le 10/12/2026 ; règle à corriger (C3) ; réponse en attente |
| D3 | Connexion, accord formel, annuaire, changement de plateforme | Propriétaire connecte ; accord signé chez SUPER PDP par le représentant légal ou un mandataire ; numéro gardé ; adresse SIREN vers « À attribuer » ; retrait d'adresse ; déconnexion | `facture-electronique.md`, `comptes-et-equipe.md` | Décision prise le 10/12/2026 ; bac à sable ; réponse en attente |
| D4 | Cycle de vie, facture rejetée ou refusée, refus reçu | Quatre statuts obligatoires ; avoir interne non transmis puis nouvelle facture ; ROUTAGE_ERR retransmise ; refus motivé et définitif | `facture-electronique.md`, `achats-et-stock.md`, `paiements-et-avoirs.md` | Décision prise le 10/12/2026 ; règle à corriger (C1) ; réponse en attente |
| D5 | Données de paiement | Date d'encaissement effectif ; montant par taux ; « Encaissée » sur la facture électronique ; agrégé par jour pour les particuliers | `facture-electronique.md`, `tva-exigible-et-regimes.md` | Décision prise le 10/12/2026 ; contre-passation à vérifier ; réponse en attente |
| D6 | Codes | TLB1, TPS1, TNT1, TMA1 ; franchise E ou Z ; VATEX-FR-AE ; VATEX-FR-CGI261… ; types 380, 384, 386, 381, 503 ; identifiant sans SIREN ; table des données de 41 septies D | `facture-electronique.md`, `outillage.md` | Décision prise le 10/12/2026 ; débours et taxe de séjour à relire ; réponse en attente |
| D7 | Acomptes, situations, retenue | 386, B4/S4/M4, 503 ; situation 380 au TTC entier ; retenue et attestation en texte jusqu'au bac à sable | `facture-electronique.md`, `prix-et-tva.md` | Décision prise le 10/12/2026 ; XP Z12-014 non lue ; réponse en attente |
```

## 5. Questions pour l'éditeur

Six choix de produit. Le droit est tranché en section 4. Chaque question nomme l'écran qu'elle change ; l'option a est mon choix par défaut, qui s'applique si l'éditeur ne répond pas autrement.

### Q9.1 · Une facture à une entreprise assujettie, quand la société est obligée et n'est pas connectée ?

**Écran changé.** 067, la fiche d'une facture (E9.3, E9.5), N9.8.

**Le contexte.**
- Une société obligée d'émettre par une plateforme (D2) peut ne pas être connectée : connexion pas encore faite, accord formel en attente, déconnexion.
- Facturer reste obligatoire ; émettre une facture qui n'est pas électronique coûte 50 € par facture, plafonnés à 15 000 € par an, sauf première infraction réparée (CGI, 1737, III et V).
- La règle refuse déjà toute vente tant que le régime de TVA n'est pas choisi ; elle ne bloque rien pour le rythme de la CA3.

**Les options.**
- **a. Recommandée : la facture s'émet, avec une alerte avant l'émission et une ligne dans l'« À faire » ; elle se transmet par le bouton de N9.8 dès la connexion.** L'alerte : « Votre société doit émettre ses factures par une plateforme agréée depuis le JJ/MM/AAAA. Cette facture ne partira qu'après la connexion de la société. »
  - Conséquences : aucun blocage de l'activité ; la sanction possible est dite ; la transmission tardive répare l'infraction si elle intervient vite (1737, V).
- **b. La facture est refusée tant que la société n'est pas connectée.**
  - Conséquences : aucune facture non électronique ; une société dont l'accord formel tarde ne facture plus ses clients professionnels.

### Q9.2 · Comment part une facture à une entité publique ?

**Écran changé.** 067 (message, code service et numéro d'engagement de cahier/4 · R42), la fiche d'une facture (E9.3).

**Le contexte.**
- La règle la garde hors plateforme, avec un message qui dit de la déposer sur Chorus Pro.
- Chorus Pro reste la seule plateforme de réception des acheteurs publics ; une plateforme agréée raccordée à Chorus Pro y transmet la facture, ce qui « est la cible » ; le dépôt direct reste permis, « à vocation à être provisoire » (FAQ « Je découvre », 11.1 ; spécifications, § 2.3.7) ; les données réglementaires partent par la plateforme d'émission.
- Que SUPER PDP transmette à Chorus Pro avec le code service et le numéro d'engagement n'a pas été vérifié ; le code de la commande publique n'a pas été lu.

**Les options.**
- **a. Recommandée : par SUPER PDP vers Chorus Pro, dès que le bac à sable le confirme ; d'ici là, la règle actuelle (hors plateforme, message).**
  - Conséquences : un circuit de plus dans `factures.circuit` ; les statuts et le statut « Encaissée » des services suivent comme pour une entreprise ; un test sur le bac à sable avant L39.
- **b. Toujours hors plateforme, avec le message.**
  - Conséquences : rien à coder ; la société dépose elle-même chaque facture sur Chorus Pro, et le circuit provisoire peut fermer.
- **c. Un raccordement direct de PILIQI à Chorus Pro.**
  - Conséquences : une seconde interface externe, ses comptes techniques et ses tests ; inutile si a fonctionne.

### Q9.3 · Le ticket d'un client professionnel transformé en facture : avoir d'annulation ou cadre B7 ou S7 ?

**Écran changé.** Le geste « Faire une facture » d'un ticket (partie 6) et la fiche de la facture (E9.3).

**Le contexte.**
- La règle (cahier/4 · R10, G1) annule le ticket par un avoir compté dans les ventes aux particuliers du jour du geste, puis émet la facture dans son circuit.
- Le cadre B7 ou S7 dépose « une facture … ayant fait l'objet d'un e-reporting (TVA déjà collectée) » (annexe 7, G1.02) : la facture électronique part sans retirer la vente des transactions déjà déclarées.
- C2 de l'étude de la partie 6 propose qu'un client professionnel reçoive toujours une facture, jamais un ticket ; si l'éditeur la retient, cette question ne vaut plus que pour un ticket fait par erreur.

**Les options.**
- **a. Recommandée : garder la règle (avoir d'annulation, puis facture dans son circuit), en attendant la réponse à C2 de l'étude de la partie 6.**
  - Conséquences : rien de plus à coder ; la TVA n'est comptée qu'une fois ; l'e-reporting du jour du geste porte un montant négatif.
- **b. Facture en cadre B7 ou S7, sans avoir d'annulation dans l'e-reporting.**
  - Conséquences : une colonne `cadre_facturation` qui le porte (M9.38) ; aucun négatif dans le flux ; un cas de plus à vérifier sur le bac à sable.

### Q9.4 · Quels statuts facultatifs PILIQI envoie-t-il pour une facture reçue ?

**Écran changé.** N9.4.

**Le contexte.**
- Seul le refus est obligatoire pour le destinataire (41 septies G) ; prise en charge, approbation, approbation partielle, litige, suspension et paiement transmis sont facultatifs (spécifications, § 3.6.4).
- D3 de l'étude de la partie 5 parle de « refuser ou contester ».

**Les options.**
- **a. Recommandée : « Refuser » (210, motif obligatoire) et « Contester » (207, en litige) ; les autres statuts ne s'envoient pas.**
  - Conséquences : deux gestes, deux jetons ; un fournisseur qui suspend attend une pièce que la société envoie hors de PILIQI.
- **b. Tous les statuts facultatifs, avec un bouton chacun.**
  - Conséquences : six gestes de plus, chacun avec ses tests en navigateur ; plus de dialogue avec le fournisseur dans PILIQI.
- **c. « Refuser » seulement.**
  - Conséquences : un geste ; « contester » disparaît de la règle de la partie 5, qui change.

### Q9.5 · Une page « Facture électronique » dans l'espace de la société ?

**Écran changé.** N9.1, N9.5, N9.6, N9.8 (rangés dans une page ou épars).

**Le contexte.**
- La connexion et l'« À attribuer » sont de la société ; les périodes d'e-reporting sont du SIREN ; les factures rejetées ou refusées sont de chaque établissement.
- Un propriétaire de plusieurs établissements ne doit pas les ouvrir un par un pour savoir ce qui n'est pas parti.

**Les options.**
- **a. Recommandée : une page « Facture électronique » de l'espace de la société, avec quatre onglets : « Plateforme » (N9.1), « À attribuer » (N9.5), « E-reporting » (N9.6), « À rattraper » (N9.8) ; les factures en échec y sont comptées pour chaque établissement de la portée de la personne, chaque ligne menant à l'établissement ; l'onglet « E-reporting » et les totaux du SIREN ne s'ouvrent qu'à qui voit la TVA de la société.**
  - Conséquences : une entrée de menu ; les lectures de M9.50 ; chaque onglet a sa garde (propriétaire, suivre la plateforme, TVA de la société).
- **b. Pas de page : N9.1 dans « Identité et paramètres fiscaux », N9.5 et N9.6 dans l'« À faire », N9.8 dans la connexion.**
  - Conséquences : moins d'écrans ; l'information se disperse.

### Q9.6 · La taille de l'entreprise : déclarée, ou lue au répertoire Sirene ?

**Écran changé.** 106 (paramètres fiscaux) et N9.1.

**Le contexte.**
- La taille légale suit l'article 51 de la loi n° 2008-776, appréciée au 01/01/2025 (FAQ « J'approfondis », 1.1).
- Le répertoire Sirene donne une « catégorie d'entreprise » (PME, ETI, GE) avec son année, calculée par l'INSEE comme une variable statistique, parfois vide (documentation de l'API Sirene, lue en résumé par une recherche le 10/12/2026).
- Elle ne sert que jusqu'au 01/09/2027.

**Les options.**
- **a. Recommandée : le propriétaire déclare la taille ; PILIQI propose la catégorie lue au répertoire Sirene quand il la donne, avec son année, sans la prendre d'office.**
  - Conséquences : une lecture de plus dans l'interface Sirene existante ; la déclaration reste la seule source, inscrite au journal d'audit.
- **b. Déclarée seulement.**
  - Conséquences : rien à lire ; un risque d'erreur sans indice.
- **c. Lue seulement.**
  - Conséquences : aucune saisie ; une catégorie statistique, parfois vide ou ancienne, déciderait d'une obligation légale.

## 6. Écrans nouveaux à dessiner, analyse des écrans existants et défauts à proposer

Les écrans nouveaux suivent le style des images acceptées des modules 1 et 2 : cartes à icône, chiffres mis en avant, puces d'état (« Connectée », « En attente de l'accord », « Déconnectée », « Inscrite », « Retirée », « À attribuer », « À traiter », « Importée », « Refusée », « En litige », « Déposée », « Rejetée », « Refusée par le client », « Encaissée », « Non transmise », « À transmettre », « Acceptée », « En retard »), filtres en pastilles, menu « ⋯ », peu de texte, explications dans les bulles « i », indigo dans le panneau d'un établissement, vert dans l'espace de la société. Les messages entre guillemets entrent au catalogue. Un geste qui ne change que l'affichage n'appelle jamais le serveur ; les chiffres clés lisent `totaux_ereporting_jour` et l'état des transmissions, jamais tous les documents.

Accès commun : un écran d'établissement de la partie 9 ne s'ouvre que dans un établissement d'un territoire de la TVA ; dans un établissement de Guyane, de Mayotte, de Saint-Martin, de Saint-Barthélemy ou de Saint-Pierre-et-Miquelon, 012 et 051 répondent « Page introuvable. », et les factures reçues s'y lisent comme partout (règle existante). Aucun compte d'un cabinet, aucun expert-comptable déclaré n'ouvre un écran de cette partie dans un établissement d'un client (`cabinets.md`). Une société non validée prépare sa connexion, mais rien ne se transmet ; une société validée non connectée voit chaque écran avec le bandeau « La société n'est pas connectée à sa plateforme agréée. » et, pour le propriétaire, « Connecter » ; une société en lecture seule lit tout, et ses transmissions, statuts et périodes continuent. Aucun écran ne désigne une ligne par son `id`, seulement par son uuid. Le mot « établissement » est le seul employé.

### N9.1 · « Plateforme agréée » (partie 9, espace de la société ; onglet de la page de Q9.5, a)

- **Accès.** Lecture : propriétaire et administrateurs qui suivent la plateforme ; gestes : propriétaire seul (règle existante).
- **Contenu.**
  - Carte « Connexion » : SUPER PDP, état (« Connectée depuis le … », « En attente de l'accord formel », « Déconnectée le … »), accord formel (numéro, date, signataire et sa qualité), adresse principale SIREN.
  - Carte « Obligation » : taille déclarée, date de l'obligation d'émettre et de transmettre, anticipation ; la bulle « i » dit les critères de la taille et les sanctions (D2).
  - Onglet « Adresses » : une ligne par établissement de la portée de la personne : nom, SIRET, adresse SIREN_SIRET, codes de routage, puce (« Inscrite », « En cours », « Retirée » et son motif).
  - Rythme : « Votre e-reporting se transmet par décade / chaque mois / tous les deux mois », d'après le régime daté (D1).
- **Boutons.** « Connecter » (puis texte de D3, point 1) ; « Reprendre l'accord formel » ; « Déclarer la taille » ; « Ajouter un code de routage » ; « Déconnecter ».
- **États.** Société non validée : « La connexion se prépare ; rien ne partira avant la validation de la société. » ; aucun établissement dans un territoire de la TVA : carte « Obligation » remplacée par « Votre société n'est pas tenue d'émettre par une plateforme agréée : ses établissements sont hors des territoires de la TVA. » ; plateforme qui ne répond pas : « SUPER PDP ne répond pas pour le moment. Rien n'a été modifié ; réessayez dans quelques minutes. » ; déconnectée : texte de D3, point 5.

### N9.2 · Fenêtre « Déconnecter la plateforme » (partie 9, depuis N9.1)

- **Accès.** Propriétaire seul.
- **Contenu.** Le texte de D3, point 5 ; le nom de la société à retaper ; le mot de passe.
- **Boutons.** « Déconnecter » ; « Annuler ».
- **États.** Nom mal retapé ou mot de passe faux : refus, rien n'est modifié.

### N9.3 · « Factures reçues » (partie 9, page de l'établissement)

- **Accès.** Qui voit les achats ou les charges de l'établissement ; « Refuser » et « Contester » : autorisation de M9.48.
- **Contenu.** Chiffres : à traiter, importées ce mois-ci, refusées ou en litige. Liste : fournisseur, numéro, date, TTC, ce qui en est né (brouillon d'achat, charge à valider), puce. Filtres en pastilles par état et par période.
- **Boutons.** Ouvrir une ligne (N9.4) ; filtres.
- **États.** Aucune facture : « Les factures de vos fournisseurs arrivent ici dès qu'ils les émettent par leur plateforme agréée. » ; société non connectée : bandeau commun.

### N9.4 · Fiche d'une facture reçue (partie 9, avec ses fenêtres « Refuser » et « Contester »)

- **Accès.** Comme N9.3.
- **Contenu.** Le document (aperçu du PDF du Factur-X), ses données (fournisseur, SIREN, numéro, date, lignes, totaux par taux), l'adresse à laquelle il a été envoyé, l'historique des statuts, le brouillon ou la charge qui en est né, avec son lien.
- **Boutons.** « Importer » (brouillon d'achat ou charge, règle existante) ; « Refuser » (fenêtre : motif de la liste officielle, texte facultatif, rappel « Un refus est définitif. ») ; « Contester » (Q9.4) ; « Télécharger ».
- **États.** Achat validé : « Refuser » absent (D3 de l'étude de la partie 5) ; refusée : lecture seule, motif affiché ; en litige : « Lever le litige » si le fournisseur répond (Q9.4, b seulement) ; brouillon refusé ou contesté : « Ce brouillon ne se validera jamais : sa facture a été refusée. ».

### N9.5 · « À attribuer » (partie 9, espace de la société ; onglet de la page de Q9.5, a)

- **Accès.** Propriétaire et administrateurs autorisés (règle existante, autorisation de M9.48).
- **Contenu.** Fournisseur, numéro, date, TTC, adresse reçue (SIREN seul, code inconnu), pourquoi elle n'a pas été attribuée.
- **Boutons.** « Attribuer à » (liste des établissements de la portée de la personne) ; « Ouvrir ».
- **États.** Aucune : « Toutes les factures reçues ont trouvé leur établissement. »

### N9.6 · « E-reporting » de la société (partie 9, espace de la société ; onglet de la page de Q9.5, a)

- **Accès.** Qui voit la TVA de la société (M9.48), comme les cumuls de la franchise en base ; personne d'autre ne voit cette page ni aucun total du SIREN ; « Rectifier » : propriétaire et administrateurs qui suivent la plateforme.
- **Contenu.** Pastilles « Transactions » et « Paiements ». Une ligne par période : début, fin, échéance, base HT et TVA du SIREN (lues dans `totaux_ereporting_jour`), état (« Ouverte », « À transmettre », « Déposée », « Acceptée », « Rejetée » et son motif, « Rectifiée », « En retard »), numéro de transmission. Une période s'ouvre sur ses jours par catégorie et par taux, sans nom de client, avec l'établissement de chaque jour quand la personne voit cet établissement.
- **Boutons.** « Rectifier la période » ; « Télécharger » (accusés et fichiers) ; filtres.
- **États.** Activité exonérée : « Votre société ne fait que des opérations exonérées : rien ne se transmet. » ; période dont un jour n'est pas clos : « En attente de la clôture du JJ/MM dans un établissement. » ; période rejetée : motif en clair, avec ce qu'il faut faire.

### N9.7 · Fenêtres « Annuler et refaire » et « Retransmettre » (partie 9, depuis la fiche d'une facture émise)

- **Accès.** Qui peut émettre une facture dans l'établissement.
- **Contenu.** Le statut reçu et son motif en clair ; pour « Annuler et refaire » : l'avoir interne qui sera émis (numéro à venir, montant, « non transmis »), puis la nouvelle facture préremplie ; pour « Retransmettre » : « Le client a corrigé son adresse : la même facture repart sans changement. »
- **Boutons.** « Émettre l'avoir et refaire la facture » ; « Retransmettre » ; « Annuler ».
- **États.** Motif ROUTAGE_ERR : seul « Retransmettre » ; autre refus ou rejet : seul « Annuler et refaire » ; facture déjà annulée : lecture, avec le lien vers l'avoir et la nouvelle facture.

### N9.8 · « À rattraper » (partie 9, espace de la société ; onglet de la page de Q9.5, a)

- **Accès.** Propriétaire.
- **Contenu.** Depuis la date de l'obligation (D2) : les factures émises non parties, par établissement de la portée, et les périodes d'e-reporting non transmises ; la bulle « i » dit les sanctions et l'exception de la première infraction réparée.
- **Boutons.** « Tout transmettre » ; « Transmettre » par ligne.
- **États.** Rien à rattraper : « Tout ce que PILIQI tient depuis le JJ/MM/AAAA est transmis. » ; société non connectée : « Connectez d'abord la société. ».

### Analyse des écrans existants (15 entrées : images 012 et 051 vues ; les autres lues par leur code pour leur seule donnée)

Chaque entrée ne liste que ce qui manque à l'écran ; il ne se redessine pas (décision de l'éditeur du 09/12/2026).

**E9.1 · 012, 051 « E-reporting »**

- **Route et partie.** `{"v":"m","g":"MTR","t":"ereporting"}` (051 LYO) ; partie 9.
- **Verdict.** Incomplet.
- **Ce qui manque.**
  - L'état réel de chaque journée (« Déposée », « Transmise », « À corriger », D1), au lieu de « Aperçu, non transmis » (S144 de `CONTRADICTIONS.md`).
  - La période de chaque journée et son échéance, en colonne ; les pastilles « Transactions » et « Paiements ».
  - Les ventes aux professionnels non assujettis, que `ereportsDe` laisse de côté (F9.3).
  - Les libellés « Base HT déclarée » et « TVA déclarée » parlent d'une déclaration, alors que la déclaration de TVA est la CA3 : proposition de libellé, « Base HT transmise » et « TVA transmise », sans règle qui l'impose.
- **Défauts.** F9.3 ; F6.2 (« Magasin » dans l'en-tête, le rôle et le menu) et F6.12 (encart « Proposé ») de l'étude de la partie 6 ; bandeau « étape 2 » : S144 de `CONTRADICTIONS.md`.

**E9.2 · Fiche d'une journée d'e-reporting (`pgEreport`, code seul)**

- **Route et partie.** `{"v":"m","g":"MTR","t":"ereporting","x":"er…"}` ; partie 9.
- **Verdict.** Incomplet.
- **Ce qui manque.** Les catégories TNT1 et TMA1 ; le motif de chaque ligne à 0 % (colonne « Motif » toujours « — ») ; les encaissements de services par taux (F9.2) ; la période et son état ; la référence de dépôt.

**E9.3 · Fiches d'une facture et d'un avoir émis, 007, 033, 046 « Factures » et 086 « Ventes » de la société (code seul)**

- **Route et partie.** `{"v":"m","g":"MTR","t":"factures","x":…}` ; partie 6.
- **Verdict.** Incomplet.
- **Ce qui manque.**
  - Le circuit réel (F9.1) et l'état de D4 avec son motif en clair, l'historique des statuts, la référence de dépôt.
  - « Annuler et refaire » et « Retransmettre » (N9.7), « Relancer » (règle existante).
  - Sur un avoir interne : « Annulation de la facture N rejetée … : non transmis ».
  - Dans la liste : une colonne « Transmission » et les pastilles « Rejetée », « Refusée par le client », « Non transmise ».
  - Dans 086 « Ventes » de la société (`socVentes`, déjà analysé en E6.12 de l'étude de la partie 6, dont F6.3 retire « Nouvelle facture » et la phrase « émises par la plateforme agréée ») : la même colonne « Transmission » et ses pastilles, pour les seuls établissements de la portée de la personne, chaque ligne menant à la facture dans son établissement ; aucun total du SIREN.

**E9.4 · 011, 050 « Clôtures de caisse » et fiche d'une clôture (code seul)**

- **Route et partie.** `{"v":"m","g":"MTR","t":"clotures"}` (050 LYO) ; partie 6.
- **Verdict.** Incomplet.
- **Ce qui manque.** Dans l'aperçu de l'e-reporting de la fiche : les quatre catégories, les encaissements de services par taux, l'état du dépôt de la journée et le lien vers sa ligne de 012.

**E9.5 · 067 « Créer Facture » (code seul)**

- **Route et partie.** `{"v":"m","g":"MTR","t":"factures","x":"new"}` ; partie 6.
- **Verdict.** Incomplet.
- **Ce qui manque.** Le circuit que prendra la facture, lu du client choisi (« Partira par la plateforme agréée », « Entrera dans l'e-reporting du jour », « À déposer sur Chorus Pro » selon Q9.2) ; l'alerte de Q9.1 ; pour une entité publique, le code service et le numéro d'engagement (cahier/4 · R42).
- **Défauts.** F6.2 et F6.7 de l'étude de la partie 6.

**E9.6 · 018, 057 « Factures d'achat » et 073 « Nouvelle facture d'achat » (code seul)**

- **Route et partie.** `{"v":"m","g":"MTR","t":"achats"}` ; partie 5.
- **Verdict.** Incomplet.
- **Ce qui manque.** L'origine « Reçue par la plateforme agréée » et le lien vers N9.4 ; la puce d'une facture refusée ou en litige ; le message d'un brouillon qui ne se validera jamais.
- **Défauts.** F5.12 de l'étude de la partie 5 (« magasin »).

**E9.7 · 080 « Charges » et 087 « Achats et dépenses » (code seul)**

- **Route et partie.** `{"v":"fin","t":"charges"}`, `{"v":"achats"}` ; partie 10.
- **Verdict.** Incomplet.
- **Ce qui manque.** La charge « à valider » née d'une facture reçue, avec son origine et sa facture pour pièce (feuille de route, étape 2) ; le lien vers N9.4 ; l'état de la facture reçue.

**E9.8 · 075 accueil et « À faire » de la société, et 001, 028, 040 tableau de bord d'un établissement (code seul)**

- **Route et partie.** `{"v":"acc"}`, `{"v":"m","g":"MTR","t":"dash"}` ; partie 11.
- **Verdict.** Incomplet.
- **Ce qui manque.**
  - Société : « Connectez votre société à sa plateforme agréée » (D2) ; « N factures à attribuer » ; périodes à transmettre et en retard (D1) ; par établissement de la portée, le nombre des factures rejetées, refusées ou non transmises, sans nom ni numéro (M9.50).
  - Établissement : ses factures rejetées ou refusées à traiter, ses factures reçues à traiter ; jamais un total du SIREN.

**E9.9 · 100 « Identité et paramètres fiscaux » et 106 « Paramètres fiscaux de la société » (code seul)**

- **Route et partie.** `{"v":"soc","t":"id"}`, `{"v":"s","t":"fisc"}` ; parties 1 et 3.
- **Verdict.** Incomplet.
- **Ce qui manque.** « Taille de l'entreprise » et sa date (D2, Q9.6) ; la date de l'obligation et l'anticipation ; le rythme de l'e-reporting qui découle du régime (D1) ; le numéro de TVA intracommunautaire relié au code de la franchise (D6, point 2).

**E9.10 · 101 « Comptes et rôles » (code seul)**

- **Route et partie.** `{"v":"soc","t":"roles"}` ; partie 1.
- **Verdict.** Incomplet.
- **Ce qui manque.** Les autorisations de M9.48 (« Attribuer les factures reçues », « Factures reçues : refuser ou contester », « E-reporting : voir les périodes de la société »), à côté de « Suivre la plateforme agréée ».

**E9.11 · 102 « Journal d'audit » (code seul)**

- **Route et partie.** `{"v":"soc","t":"audit"}` ; partie 1.
- **Verdict.** Incomplet.
- **Ce qui manque.** Les événements de la partie 9 : connexion, accord formel, déconnexion, taille déclarée, adresse inscrite ou retirée, attribution, refus, contestation, annulation d'une facture rejetée, rectification d'une période.

**E9.12 · 105 « Établissements » (code seul)**

- **Route et partie.** `{"v":"soc","t":"etabs"}` ; partie 1.
- **Verdict.** Incomplet.
- **Ce qui manque.** Sur chaque carte d'établissement : son adresse de réception et sa puce (D3) ; à la fermeture pour cession, la phrase « Son adresse de réception sera retirée de l'annuaire. ».

**E9.13 · 014, 053, 108 « Télécharger les documents » (code seul)**

- **Route et partie.** `{"v":"m","g":"MTR","t":"dl"}`, `{"v":"s","t":"dl"}` ; partie 11.
- **Verdict.** Incomplet.
- **Ce qui manque.** Les factures reçues (fichiers), les fichiers convertis et les rapports de validation des factures émises, les statuts, les périodes d'e-reporting et leurs accusés (M9.55) ; dans un établissement, seulement les siens.

**E9.14 · 099 « Liaison et partage » et espace du cabinet (code seul)**

- **Route et partie.** `{"v":"mc","t":"liaison"}` ; parties 13 à 17.
- **Verdict.** Incomplet.
- **Ce qui manque.** Le partage « factures électroniques reçues » (`referentiel_partages_dossier`) et, à côté, les statuts des factures émises et les périodes d'e-reporting, que le cabinet lit depuis le dossier (parties 14 et 16) ; les écrans du cabinet se modernisent (décision de l'éditeur du 10/12/2026) : ces données y entrent.
- **Défauts.** F9.4.

**E9.15 · 104 « Vérification de la société » (code seul)**

- **Route et partie.** `{"v":"s","t":"verif"}` ; partie 2.
- **Verdict.** Incomplet.
- **Ce qui manque.** Une ligne qui dit que la connexion à la plateforme se prépare mais que rien ne part avant la validation (`inscription-et-verification.md`).

### Défauts à proposer à l'éditeur

Ce qui est faux sur un écran existant, et non manquant. Chaque correction garde l'aspect de l'écran : seuls le texte, la liste ou le comportement en cause changent. Chacune attend l'accord de l'éditeur. F6.2 et F6.12 de l'étude de la partie 6 valent aussi pour 012 et 051, F5.12 de l'étude de la partie 5 pour 018, 057 et 073, S144 de `CONTRADICTIONS.md` pour « Aperçu, non transmis » et le bandeau « étape 2 » : repris, non comptés ici.

| Repère | Écrans | Ce qui est faux | Source | Proposition |
|---|---|---|---|---|
| F9.1 | Fiche d'une facture émise (app-etab.js, section « Transmission électronique ») | « Circuit réglementaire » n'a que deux valeurs : « Facture électronique, par la plateforme agréée » pour un client professionnel, « E-reporting des ventes aux particuliers » sinon ; un professionnel non assujetti, une entité publique, un client établi hors de France ou à Monaco, une facture toute exonérée et un établissement hors des territoires de la TVA reçoivent un circuit faux. | `facture-electronique.md` (statut figé du client, « Hors du dispositif », G7) | Le circuit figé de M9.46, en clair : « Facture électronique, par la plateforme agréée » ; « E-reporting des ventes aux particuliers » ; « E-reporting des opérations internationales » ; « À déposer sur Chorus Pro » (selon Q9.2) ; « Remise en PDF : hors du dispositif ». |
| F9.2 | Fiche d'une journée d'e-reporting (`pgEreport`, app-etab2.js) | « Encaissements des prestations de services » : un seul total, sans taux. | Annexe II, 242 nonies P, I, 4° ; annexe 6, TT-97 ; D5 | Une ligne par taux : taux, montant encaissé. Le calcul au prorata reste celui de S144 de `CONTRADICTIONS.md`. |
| F9.3 | 012, 051 et leur fiche (`ereportsDe`, app-etab2.js) | Seules les ventes aux clients « particulier » entrent ; toute ligne qui n'est pas un service va en TLB1, marge comprise. | `facture-electronique.md` (« Une vente à un professionnel non assujetti entre dans l'e-reporting du jour » ; marge dans sa catégorie) ; annexe 7, G1.68 ; D6 | Compter aussi les ventes aux professionnels non assujettis ; ranger la marge en TMA1 et les opérations non situées en France en TNT1. |
| F9.4 | Espace du cabinet, dossier TVA d'un client (app-fin4.js) | « Facturation électronique : réception depuis le 01/09/2026, émission et e-reporting depuis le 01/09/2027 », sans la taille. | Spécifications, § 2.3.5 ; FAQ « Je découvre », 5.1 ; D2 | « … émission et e-reporting depuis le 01/09/2026 pour les grandes entreprises et les ETI, depuis le 01/09/2027 pour les PME et les microentreprises », ou la date du client lue de sa taille déclarée. |

### Messages et « À faire » du module

| Texte | Qui le voit | Où | Jamais | Vient de |
|---|---|---|---|---|
| « SUPER PDP vérifiera votre identité et vous fera signer l'accord qui la désigne pour recevoir vos factures. Cet accord se signe par le représentant légal de la société, ou par une personne qui a son mandat. » | Propriétaire | N9.1 | — | D3 |
| « En attente de l'accord formel : rien ne se reçoit ni ne s'émet encore par la plateforme. » | Propriétaire, qui suit la plateforme | N9.1 | Connexion active | D3 |
| « Votre société doit émettre ses factures par une plateforme agréée depuis le JJ/MM/AAAA : connectez-la. » | Propriétaire | « À faire » de la société, N9.1 | Société connectée ; aucun établissement dans un territoire de la TVA | D2 |
| « Votre société doit émettre ses factures par une plateforme agréée depuis le JJ/MM/AAAA. Cette facture ne partira qu'après la connexion de la société. » | Qui émet | 067, émission | Société connectée ; client non assujetti | Q9.1 |
| « Une facture qui n'est pas émise par une plateforme agréée peut coûter 50 € ; une transmission manquée, 500 €. La première erreur réparée vite n'est pas sanctionnée. » | Propriétaire | Bulle « i » de N9.1 et N9.8 | — | D2 |
| « L'émission et la réception par une plateforme agréée restent obligatoires. Après la déconnexion, PILIQI n'envoie plus rien : choisissez une autre plateforme agréée, qui reprendra vos adresses à l'annuaire. » | Propriétaire | N9.2 | — | D3 |
| « Facture rejetée par la plateforme : [motif en clair]. Annulez-la par un avoir et refaites-la. » | Qui émet dans l'établissement | Fiche, « À faire » de l'établissement | Autre établissement | D4 |
| « Facture refusée par le client : [motif en clair]. » | Qui émet dans l'établissement | Fiche, « À faire » de l'établissement | Autre établissement | D4 |
| « Le client a corrigé son adresse : la même facture repart sans changement. » | Qui émet | N9.7 | Motif autre que ROUTAGE_ERR | D4 |
| « Annulation de la facture N rejetée par la plateforme : avoir non transmis. » | Le client n'en reçoit rien ; l'établissement | Avoir interne | — | D4 |
| « Un refus est définitif : le fournisseur devra émettre un avoir. » | Qui refuse | N9.4 | — | D4 |
| « N factures reçues attendent leur établissement. » | Propriétaire, administrateurs autorisés | « À faire » de la société | Établissement | Règle existante ; N9.5 |
| « E-reporting de la période du JJ/MM au JJ/MM à transmettre avant le JJ/MM. » | Propriétaire, qui suit la plateforme | « À faire » de la société | Établissement ; période acceptée | D1 |
| « E-reporting de la période du JJ/MM au JJ/MM en retard : transmettez-le au plus vite. » | Propriétaire, qui suit la plateforme | « À faire » de la société, N9.6 | Établissement | D1, D2 |
| « En attente de la clôture du JJ/MM dans un établissement. » | Qui voit la TVA de la société | N9.6 | Établissement | D1 |
| « SUPER PDP ne répond pas pour le moment. Rien n'a été modifié ; réessayez dans quelques minutes. » | Qui fait le geste | Tous les écrans de la partie | — | D3 ; `ecrans.md` |

## 7. Contradictions

Seules les contradictions entre deux textes sont ici ; un écran qui contredit une règle est un défaut (F9.1 à F9.4). Le protocole veut qu'une contradiction se soumette à l'éditeur : chaque proposition attend son accord.

**C1 · La facture rejetée redéposée sous le même numéro**

- `facture-electronique.md` : « Une facture rejetée est redéposée sous le même numéro en ne corrigeant que les données de transmission ajoutées hors du document signé ; une erreur dans le document lui-même se corrige par un avoir et une nouvelle facture. » ; cahier/5 · L39 le teste : « rejet : redépôt sous le même numéro ».
- Spécifications externes, § 3.6.4 : « Dans les cas des statuts « Refusée » ou « Rejetée », le fournisseur doit procéder à une annulation comptable (avoir interne). Cette opération ne doit pas générer de flux de données réglementaires (F1) au PPF. » ; annexe 7, motif ROUTAGE_ERR : seule l'erreur de routage permet de transmettre de nouveau la même facture, « sans aucun changement sur les données de la facture » [S5], [S7].
- La règle vaut donc pour une erreur de conversion avant tout dépôt et pour l'erreur de routage, non pour un rejet ou un refus d'un autre motif ; sa seconde phrase (« par un avoir et une nouvelle facture ») ne dit pas que l'avoir n'est pas transmis.
- Options pour l'éditeur :
  - **a. Recommandée :** D4 : rapport de validation en erreur avant tout dépôt, ou refus ROUTAGE_ERR, même numéro ; tout autre rejet ou refus, avoir interne non transmis, puis nouvelle facture.
  - **b.** Garder la règle telle qu'elle est ; le risque d'un rejet REJ_UNI ou d'un écart avec la doctrine reste à la société.

**C2 · Le rythme de l'e-reporting et sa date dans la feuille de route et le plan**

- Feuille de route, étape 2 : PILIQI dit à la plateforme le régime de TVA de chaque société, « réel normal mensuel ou trimestriel, ou franchise en base », « qui règle la cadence de son e-reporting à partir du 1er septembre 2027 (au réel normal trimestriel, données de transaction et de paiement une fois par mois ; au réel normal mensuel, transactions par décade et paiements une fois par mois) » ; cahier/5 · L41 : « cadence : mensuelle ou par décade selon le régime, à partir du 1er septembre 2027 ».
- Annexe II, 242 nonies O et P, et annexe IV, 41 septies M et P : une transmission par bimestre civil en franchise en base et au remboursement forfaitaire agricole ; une par mois aux régimes simplifiés, entre le 25 et le 30 du mois suivant [S2], [S3] ; spécifications, § 2.3.5 : l'e-reporting des grandes entreprises et des ETI est dû depuis le 01/09/2026 [S5].
- Un franchisé suivant le plan transmettrait chaque mois au lieu de chaque bimestre ; une ETI ne transmettrait rien avant le 01/09/2027.
- Proposition : D1 et D2 ; la feuille de route et cahier/5 · L41 reprennent les quatre rythmes et la date selon la taille (la feuille de route, dans `.claude/`, se corrige par le coordinateur, jamais par cette étude).

**C3 · « Sans rattrapage des clôtures antérieures »**

- `facture-electronique.md` : « Les factures émises avant la connexion se transmettent par un bouton, sans rattrapage des clôtures antérieures. »
- CGI, 290 et 1788 D : la transmission est due dès la date de l'obligation ; chaque transmission manquée coûte 500 €, sauf première infraction réparée spontanément [S1].
- Pour une société connectée avant sa date d'obligation, la règle est juste ; pour une société connectée après, elle laisse des périodes dues sans transmission.
- Proposition : D2, point 4 : rattrapage des périodes depuis la date de l'obligation, rien avant.

**C4 · La table dérivée des événements de transmission**

- `cahier/2`, `evenements_transmission_pdp` : « Ce qui change : — » ; clé simple `transmission_pdp_id → transmissions_pdp (id) ; en cascade` ; portée dérivée, que RG-BD-01 garde pour cette table existante ; cahier/5 · L39 « garde tels quels » la migration `2026_10_03_100006_create_evenements_transmission_pdp_table.php`.
- `cahier/2`, RG-BD-07 et écart 4 de l'index : « Aucune clé n'est en cascade : chaque module de la maquette retire « ; en cascade » des tables qu'il met en service », les événements de transmission nommés ; protocole de rigueur, point 2 : toute référence d'une table d'un établissement vers une autre table d'un établissement est une clé composée (`etablissement_id`, …) vers l'unicité (`etablissement_id`, `id`).
- Garder la migration telle quelle garde la cascade que RG-BD-07 retire ; garder la portée dérivée garde une clé simple que le protocole refuse. Un statut reçu est une preuve, gardée dix ans.
- Proposition : M9.39 : la migration s'adapte au lieu d'être gardée telle quelle ; `etablissement_id`, clé composée, ni cascade ni suppression ; RG-BD-01 retire `evenements_transmission_pdp` de sa liste des tables dérivées ; le protocole prime (`nouveau-piliqi.md`).

## 8. Sources lues

Toutes lues ou cherchées le 10/12/2026. Les codes se lisent dans les éditions XML de codes.droit.org (Légifrance refuse la lecture automatique) ; les articles de TVA s'y lisent dans le CGI et ses annexes, en vigueur jusqu'au 31/12/2026, l'édition du CIBS du 10/10/2026 n'ayant pas encore son livre de la TVA. Les PDF d'impots.gouv.fr se lisent convertis en texte.

- **[S1] Code général des impôts**, édition du 21/11/2026 (codes.droit.org) — lu : 289 (I), 289 bis (loi n° 2026-103 du 19/02/2026, art. 123), 289 E, 290 (I à IV), 290 A, 290 B, 1737 (II, III, IV, IV bis, V), 1788 D (I à V).
- **[S2] Code général des impôts, annexe II**, édition du 29/07/2026 (codes.droit.org) — lue : 242 nonies A, B, C, D, E, E bis, E ter, E quater, F, G, H, I, J, K, L, M, N, O, P (décret n° 2026-677 du 27/07/2026) ; 242 nonies Q et R : absents.
- **[S3] Code général des impôts, annexe IV**, édition du 01/12/2026 (codes.droit.org) — lue : 41 septies A, A bis, B, C, D, F, G, H, I, K, L, M, N, O, P (arrêté du 27/07/2026 ; arrêté du 07/10/2022 pour N et O).
- **[S4] Code des impositions sur les biens et services**, édition du 10/10/2026 (codes.droit.org) — sans le livre de la TVA ; les articles L. 216-36, L. 216-47 et L. 216-48, qui reprennent 289 bis, 290 et 290 A au 01/01/2027, restent cités d'après cahier/4 · R13 (lecture du 09/12/2026), non relus ; une recherche du 10/12/2026 n'a rien donné de plus.
- **[S5] Spécifications externes de la facturation électronique, dossier général**, version 3.2 du 30/04/2026 (impots.gouv.fr, page « Spécifications externes et normes », modifiée le 04/12/2026, archive .zip) — lu : § 2.3.3 (simplifications et tolérances), § 2.3.4 (acteurs : plateformes agréées, solutions compatibles, PPF, Chorus Pro), § 2.3.5 (calendrier, taille), § 2.3.7 (circuit B2G), § 2.3.8 (rôle des plateformes, flux F1 et F2), § 3.6.4 à 3.6.10 (statuts, délais, contrôles, unicité, rejets), § 3.7 (e-reporting : blocs 10.1 à 10.4, agrégation au SIREN et par période, transmissions IN et RE, statuts 300 et 301, motifs de rejet).
- **[S6] Annexe 6** (format de l'e-reporting, version 1.10) — lue : TT-4, TT-13, TT-15, TT-17, TT-18, TT-77 à TT-85, TG-32, TT-96 à TT-99 ; feuille de correspondance des cadres et des catégories.
- **[S7] Annexe 7** (règles de gestion et référentiels, version 1.9) — lue : G1.01, G1.02, G1.05, G1.07, G1.24, G1.47, G1.60, G1.67, G1.68, G1.102, G2.32, G6.21, G7.45, journal des versions (dont G4.14 à G4.17, citées sans leur texte), référentiel VATEX, « Tableau des motifs de refus ».
- **[S8] Annexe 1** (format sémantique) — lue : BG-20, BG-21, BT-95, BT-102, BT-118 (UNTDID 5305) ; aucune donnée propre à la retenue de garantie ni à la situation.
- **[S9] impots.gouv.fr, FAQ « Je découvre la facturation électronique »**, version du 01/09/2026 (PDF converti) — lue : 1.1, 1.2, 1.3, 2.1, 2.2, 2.3, 3.1, 3.2, 3.4, 3.5, 5.1, 5.2, 5.3, 6.3, 7.1, 9.3, 10.1 à 10.4, 11.1, 11.2.
- **[S10] impots.gouv.fr, FAQ « J'approfondis la facturation électronique »**, version du 01/09/2026 (PDF converti) — lue : 1.1, 1.2, 1.3, 1.5, 1.8, 2.4 à 2.10, 3.3, 4.1.
- **[S11] BOFiP** — résumé (recherche du 10/12/2026) : BOI-TVA-DECLA-20-30-60 (données de paiement, publié le 30/09/2026), dont un rythme mensuel et bimestriel en franchise ; les commentaires de l'article 289 bis, annoncés comme ultérieurs, ne sont pas encore publiés. BOI-TVA-DECLA-20-30-50-10 (publié le 30/09/2026) : cité d'après G7 et cahier/4 · R13 (lecture du 09/12/2026), non relu.
- **[S12] Documentation de l'API Sirene, variables `categorieEntreprise` et `anneeCategorieEntreprise`** (sirene.fr) — résumé (recherche du 10/12/2026) : PME, ETI ou GE, variable statistique calculée par l'INSEE, parfois vide.
- **[S13] Refus et textes non lus** : normes AFNOR XP Z12-012 (cycle de vie), XP Z12-013 (interfaces) et XP Z12-014 (cas d'usage) — payantes, non lues ; documentation de l'API de SUPER PDP — non lue pour cette étude (citée par la feuille de route) ; code de la commande publique (factures aux entités publiques) — non lu ; Légifrance — lecture automatique refusée ; liste publiée des plateformes agréées et page du logo « solution compatible » — non lues.

## 9. Pour les pages légales du site public

À copier dans `cahier/9-site-public/pages-legales.md`, sous un titre « Partie 9 · Facture électronique et e-reporting ». Mêmes conventions que les parties 2 à 8 : **Page**, **Phrase**, **Source**, **Vient de** ; crochets pour ce que l'éditeur remplit ; « Conditionnel » pour ce qui dépend d'une option.

### 9.1 Mentions légales

Rien de propre à la partie.

### 9.2 Politique de confidentialité

**PC9.1 · La plateforme agréée**
- Page : politique de confidentialité, partie « À qui vos données sont transmises ».
- Phrase : « Pour émettre et recevoir vos factures électroniques et transmettre votre e-reporting, PILIQI envoie à la plateforme agréée que vous avez connectée, [SUPER PDP, raison sociale et adresse], les données de vos factures, de vos encaissements et de vos ventes aux particuliers, totalisées par jour. La plateforme les transmet à l'administration fiscale, comme la loi l'impose. PILIQI garde le numéro de votre accord formel et le nom de son signataire, jamais votre pièce d'identité. »
- Source : RGPD, art. 13 et 28 ; CGI, 289 bis, 290, 290 A ; annexe II, 242 nonies E bis.
- Vient de : D3, D5 ; `inscription-et-verification.md` (« Chaque fournisseur externe … derrière une interface »).

**PC9.2 · Les données des clients de nos clients**
- Page : politique de confidentialité, partie « Les données des clients de nos clients ».
- Phrase : « Quand une entreprise vous facture avec PILIQI, votre nom, votre adresse et votre numéro d'entreprise figurent sur sa facture électronique, transmise par sa plateforme agréée à la vôtre et, pour ses données réglementaires, à l'administration fiscale. Si vous êtes un particulier, aucune donnée sur vous n'est transmise : seuls des totaux par jour le sont. »
- Source : RGPD, art. 14 ; annexe IV, 41 septies L.
- Vient de : D1 ; `facture-electronique.md`.

### 9.3 Conditions générales d'utilisation

**CG9.1 · PILIQI et votre plateforme agréée**
- Page : conditions générales d'utilisation, partie « Facture électronique ».
- Phrase : « PILIQI est une solution reliée à la plateforme agréée [SUPER PDP]. Vous contractez avec elle, signez chez elle l'accord qui la désigne pour recevoir vos factures, et pouvez la quitter à tout moment ; PILIQI n'émet et ne transmet que par la plateforme que vous avez connectée. »
- Source : CGI, 289 bis et 290 B ; annexe II, 242 nonies E bis à E quater ; spécifications externes, § 2.3.4.
- Vient de : D3.

**CG9.2 · Vos obligations restent les vôtres**
- Page : conditions générales d'utilisation, partie « Facture électronique ».
- Phrase : « Vous restez tenu d'émettre vos factures par une plateforme agréée à la date de votre obligation et de transmettre votre e-reporting avant chaque échéance. PILIQI vous dit votre date d'après la taille que vous déclarez, prépare chaque transmission et vous prévient d'un retard ; il ne transmet ni les ventes faites hors de PILIQI, ni ce qui précède votre date d'obligation, et ne prend en charge aucune amende. »
- [Conditionnel Q9.1, option b : « PILIQI refuse toute facture à une entreprise tant que votre société, obligée, n'est pas connectée. »]
- Source : CGI, 1737 et 1788 D.
- Vient de : D1, D2 ; Q9.1.

**CG9.3 · Ce que PILIQI ne transmet pas**
- Page : conditions générales d'utilisation, partie « Facture électronique ».
- Phrase : « PILIQI ne transmet ni les ventes des établissements de Guyane, de Mayotte, de Saint-Martin, de Saint-Barthélemy et de Saint-Pierre-et-Miquelon, ni les opérations exonérées de soins, d'enseignement ou de location de logement, ni les factures de paiement direct d'un sous-traitant ; il ne crée pas d'adresse de réception à suffixe. »
- [Conditionnel Q9.2, option b : ajouter « ni vos factures aux entités publiques, que vous déposez vous-même sur Chorus Pro ».]
- Source : `facture-electronique.md` (« Hors du dispositif ») ; D3 ; D7.
- Vient de : D3, D7 ; Q9.2 ; cahier/4 · D11.

### 9.4 Cookies et traceurs

Rien de propre à la partie : le retour de la connexion à SUPER PDP (`/superpdp/retour`) utilise la session de PILIQI, sans traceur d'un tiers.

## 10. Pour les pages de présentation du site public

Chaque phrase est prête pour la page. Elle ne dit que ce que les règles tiennent, et chacune porte sa règle d'origine. Les phrases conditionnelles ne s'écrivent que si l'éditeur retient l'option dite.

**Vos factures électroniques**

- « Connectez votre société à sa plateforme agréée en quelques minutes : vos factures partent et arrivent toutes seules. »
  - Règle : `facture-electronique.md` ; D3.
- « Chaque facture reçue trouve son établissement et devient un brouillon d'achat ou une charge à valider, sans rien ressaisir. »
  - Règle : `facture-electronique.md` (« Attribution d'une facture reçue », « Import d'une facture reçue ») ; `achats-et-stock.md`.
- « Une facture rejetée ou refusée vous est signalée aussitôt, avec ce qu'il faut faire. »
  - Règle : D4.
- [Conditionnel Q9.2, option a] « Vos factures aux administrations partent elles aussi par votre plateforme, jusqu'à Chorus Pro. »
  - Règle : Q9.2.

**Votre e-reporting**

- « Vos ventes aux particuliers et vos encaissements se transmettent au rythme de votre régime de TVA, avant chaque échéance. »
  - Règle : D1 ; `facture-electronique.md`.
- « Chaque clôture de caisse prépare l'e-reporting du jour : rien à recopier. »
  - Règle : `caisse-et-clotures.md` ; `facture-electronique.md`.
- « PILIQI vous dit depuis quand vous êtes obligé, et vous prévient avant chaque échéance. »
  - Règle : D1, D2.
- [Conditionnel Q9.5, option a] « Une seule page pour suivre la facture électronique de tous vos établissements. »
  - Règle : Q9.5.

# Étude de complétude · module 3 : paramètres fiscaux, régime de TVA, taux par territoire, versions des règles

Faite le 09/12/2026 sur la maquette de la branche `claude/sauvegarde-maquette-cahier` (lue sans rien modifier) : écrans 100 et 106 (`modeles/GALERIE-societe.md`), 003 (`modeles/GALERIE-etablissement.md`), 220 (`modeles/GALERIE-cabinet.md`), leur code (`maquette/demo/app-real3.js`, `app-etab2.js`, `app-fin3.js`, `app-core.js`, `app-cab.js`), la liste `ECRANS.md`, les images acceptées des modules 1 et 2 (`en-cours/images-module-1/`, `en-cours/images-module-2/LISEZMOI.md`), le plan (`PLAN-BASE-DANS-LE-NAVIGATEUR.md`, module 3, et les modules 10 et 16 pour ce qui les touche), le cahier (`cahier/2-base-de-donnees`, `cahier/4`, entrées D3, D7, D11, D15, S13 à S16, `cahier/9-site-public`) et les règles `societe-et-etablissements.md`, `tva-exigible-et-regimes.md`, `charges-et-tva.md`, `prix-et-tva.md`, `territoires-et-ventes-hors-de-france.md`, `documents-de-vente.md`, `caisse-et-clotures.md`, `comptes-et-equipe.md`, `cabinets.md`, `isolation-et-lectures.md`, `inscription-et-verification.md`, `emails-audit-fichiers.md`, `tableau-de-bord.md`, `ecrans.md`, `nouveau-piliqi.md`, lues le 09/12/2026. Pour l'analyse des écrans existants : `PARTIES-ET-ECRANS.md`, les images 001, 003, 026, 070, 075, 081, 082, 083, 088, 094, 098, 100 et 106, celles du cabinet 110, 112, 118, 209, 216, 217 et 220, l'image V1 du module 2, et le code qui les produit (`app-cab2.js`, `app-cabr2.js`, `app-fin.js`, `app-fin2.js`, `app-fin4.js`, `app-soc.js`).

Numéros des écrans : l'étude suit la numérotation de la galerie et du plan, celle de la première table de `PARTIES-ET-ECRANS.md` ; `ECRANS.md` en a une autre (100, 106, 003 et 220 y sont 052, 055, 002 et 078). L'étude donne le numéro d'`ECRANS.md` entre parenthèses la première fois, quand il existe.

Repères utilisés dans tout le texte :
- M1 à M56 pour les manques ;
- D1 à D9 pour les nouvelles décisions de droit, à numéroter par le coordinateur dans `cahier/4` ; les entrées qui existent déjà dans `cahier/4` (dont D1 à D15) se citent toujours avec leur fichier : « cahier/4 · D3 », « cahier/4 · S16 », jamais un « D3 » seul ;
- Q3.1 à Q3.9 pour les questions à l'éditeur ;
- N3.1 à N3.12 pour les écrans nouveaux à dessiner (N3.12 seulement selon Q3.8) ;
- E3.1 à E3.14 pour l'analyse des écrans existants, qui ne se redessinent pas (décision de l'éditeur du 09/12/2026) : chaque entrée ne liste que ce qui leur manque (geste, état, mention, règle, exigence légale), à ajouter en gardant leur aspect ;
- F3.1 à F3.15 pour les défauts à proposer à l'éditeur : ce qui est faux, et non manquant, sur un écran existant ;
- C1 à C12 pour les contradictions ;
- [S1] à [S14] pour les sources.

## 1. En bref

- **Le fond est décidé, la forme manque.** Les règles fixent les régimes, le rythme de la CA3, les plafonds de la franchise, la TGCA et les taux ; il manque les dates d'effet, la correction d'une erreur, les versions des règles, et presque tous les écrans qui les montrent.
- **56 manques** : droit 13 (M1 à M13), besoins des professionnels 13 (M14 à M26), écrans et états 11 (M27 à M37), code 19 (M38 à M56).
- **Les plus lourds :**
  - 106 remplace un réglage sur place, sans date d'effet, contre l'ajout seul que la règle exige (M29, F3.5) ; il faut les tables datées, leur lecteur unique et l'annulation d'une saisie erronée (M38, M39, D2) ;
  - la franchise perdue à une date passée, avec les documents déjà émis en franchise (M4, D3) ;
  - la fin du régime simplifié pour un exercice ouvert en 2026 et clos en 2027 (M7, D5) ;
  - les lois qui rétroagissent et les versions des règles (M8, M9, D6) ;
  - le journal des événements de « chacun » des établissements, qui révélerait un établissement d'un autre territoire (C5).
- **9 décisions de droit** (D1 à D9) et 3 compléments (cahier/4 · D3, D7, S16) :
  - D1 : chaque réglage prend la date d'effet que la loi lui donne ; aucune date choisie ne touche un document émis ni une période déclarée ;
  - D2 : une saisie erronée s'annule par une ligne d'annulation avec son motif, tant qu'aucun document ni aucune déclaration ne l'a lue ; ensuite, seul un nouveau réglage daté corrige ;
  - D3 : franchise perdue par deux déclarations datées (jour du dépassement ; 1er janvier) ; les documents émis depuis sont listés, jamais recalculés ;
  - D4 : l'option pour la TVA en franchise prend effet au premier jour du mois de sa déclaration et engage jusqu'au 31 décembre de l'année qui suit ; le retour à la franchise demande ensuite qu'elle ait été dénoncée ;
  - D5 : la date de fin de l'exercice en cours est gardée pour le premier exercice et l'exercice ouvert en 2026 ; régime et rythme se choisissent dès janvier 2027, et la première CA3 suit la clôture ;
  - D6 : chaque version des règles a sa date de publication et sa date d'effet ; une loi qui rétroagit ne recalcule rien et liste les documents à vérifier ;
  - D7 : seuils et montants fixés par les textes, dans une liste datée, jamais en dur dans le code ;
  - D8 : assujetti unique, entrée et sortie datées, en ajout seul, au lieu d'une case sans date ;
  - D9 : l'échéance de la CA3 est le jour de la société, jamais un jour fixe.
- **9 questions** (Q3.1 à Q3.9), chacune avec mon choix par défaut :
  - Q3.1 : le cabinet lié écrit dans le fil du dossier, sans geste nouveau ;
  - Q3.2 : la double authentification si le compte l'a, sinon le mot de passe ;
  - Q3.3 : la lettre du service des impôts en pièce jointe facultative ;
  - Q3.4 : le cabinet lié est prévenu (message et « Pour information ») ;
  - Q3.5 : « Veille et mises à jour » s'ouvre à tout compte de l'espace de la société, filtrée par sa portée ;
  - Q3.6 : un « Pour information » 30 jours avant la date d'effet ;
  - Q3.7 : une seule case datée « Micro-entrepreneur » ;
  - Q3.8 : une nouvelle version des règles arrive par une livraison du code ;
  - Q3.9 : dans une société sans TVA, le champ du taux se cache et la fiche garde le taux par défaut du territoire.
- **Écrans nouveaux à dessiner :** 11 (N3.1 à N3.11), plus N3.12 selon Q3.8.
- **Écrans existants :** 14 entrées analysées (43 images et les menus) : 12 incomplètes, 2 complètes (E3.9, E3.14). Aucun ne se redessine ; on n'y ajoute que ce qui manque.
- **Défauts à proposer à l'éditeur :** 15 (F3.1 à F3.15). Ce sont des mentions fausses ou des comportements contraires aux règles, jamais une refonte : régime mêlé au rythme, CGI au lieu du CIBS, « magasin », enregistrement sur place, isolation dans 003 et 220, échéance à jour fixe.
- **12 contradictions** (C1 à C12), dont deux qui changent une règle : le journal des événements de chaque établissement (C5) ; la case « Plafond dépassé », qui mêle deux dates de fin de la franchise (C9).

## 2. Ce qui est complet

Le module 3 est bien décidé sur le fond : les régimes, le rythme de la CA3, les plafonds de la franchise, la TGCA et les taux sont écrits dans les règles, avec leurs messages. Ce qui manque, c'est le temps (dates d'effet, corrections, versions des règles) et presque tous les écrans.

| Point | Où c'est décidé | Où c'est dessiné | Conformité |
|---|---|---|---|
| Cinq régimes (réel normal, franchise en base, régime simplifié agricole, remboursement forfaitaire agricole, activité exonérée), le rythme de la CA3 réglé à part, aucun régime simplifié d'imposition | `societe-et-etablissements.md` (« Identité et réglages communs »), `tva-exigible-et-regimes.md` (« Régime de TVA daté », « Fin du régime simplifié »), cahier/4 · D3, cahier/4 · S15 ; plan, contrôles de `regimes_tva_societe` | Non : 106 n'offre que trois choix (C1) | Suppression du régime simplifié au 01/01/2027 : actualité d'impots.gouv.fr du 22/09/2026 [S3], lue |
| Régime exigé seulement pour vendre dans un établissement d'un territoire de la TVA ; ses deux messages selon le rôle ; « À faire » jamais dans un établissement hors de ces territoires | `societe-et-etablissements.md` (« Régime de TVA obligatoire ») | Carte d'étape de V1 (module 2, acceptée) ; message non dessiné | CIBS L. 211-7 (cahier/4 · S14) |
| Rythme de la CA3 : seuils de 1 000 000 € et 1 100 000 €, passage d'office au mensuel, option pour le mensuel au trimestre qui suit | `tva-exigible-et-regimes.md` (« Rythme de la CA3 »), `societe-et-etablissements.md`, cahier/4 · S16 | Texte seul dans 100 et dans l'aide de 106 | [S3], lu : seuils, option « le premier jour du trimestre civil suivant », relèvement d'office |
| Option pour les débits, pour tous les services, effet le premier jour du mois qui suit ou à la date fixée par l'administration | `tva-exigible-et-regimes.md` | Interrupteur sans date dans 106 | BOI-TVA-BASE-20-50-10 [S6], résumé |
| Plafonds de la franchise en base : deux cumuls, plafonds de L. 233-9 à L. 233-11, proratisation, avertissement sans montant, refus de la vente qui dépasse, cases datées | `societe-et-etablissements.md` (« Plafonds de la franchise en base »), `isolation-et-lectures.md`, cahier/4 · D3 ; plan, LP-62 | Non | BOI-TVA-DECLA-40-10-10 du 01/07/2026 [S4], § 130, 140, 220, 230, 285, 290, lu en résumé ; seuils maintenus par la loi n° 2025-1044 [S5] |
| TGCA de Saint-Martin : numéro exigé, exigibilité et rythme datés, état | `societe-et-etablissements.md`, `territoires-et-ventes-hors-de-france.md`, `tva-exigible-et-regimes.md` (« Page TVA et TGCA ») ; plan, `taux_tgca`, `reglages_tgca_societe` | Non | CGI de Saint-Martin, art. 251 à 263, cités par les règles ; non relus pour cette étude |
| Taux par territoire, liste datée, mise à jour d'elle-même à la date de chaque loi | `prix-et-tva.md`, cahier/4 · S13 | En partie : `tauxPossibles` (app-etab2.js) sans date, sans 1,75 %, sans la Corse (E3.6, F3.14) | cahier/4 · S13 ; aucun changement de taux publié pour 2027 trouvé [S8] |
| Mentions et aides au CIBS dès le 01/01/2027 | `documents-de-vente.md`, cahier/4 · S14 | Non : 106 cite encore le CGI (C2) | BOI-RES-TVA-000253 [S7], lu en résumé |
| Mois de fin d'exercice, verrouillé dès la première vente ; seule la procédure de l'éditeur le change, pour un exercice raccourci | `caisse-et-clotures.md` (« Exercice ») | 106, liste grisée | — |
| Assujetti unique : la case bloque toute opération commerciale réelle | `societe-et-etablissements.md` ; `inscription-et-verification.md` (catégorie 2800 refusée) | 106, interrupteur ; texte d'inscription accepté (module 2) | CIBS L. 234-2 (cahier/4 · S14) |
| Qui change les réglages : le propriétaire et l'administrateur autorisé « Paramètres de la société » (avec tous les établissements) ; jamais un responsable ; finances et TVA au propriétaire et à l'administrateur de tous les établissements ; l'expert-comptable déclaré lit les réglages fiscaux | `comptes-et-equipe.md`, `cabinets.md` | 106 en lecture seule sans l'autorisation | — |
| Chaque changement au journal d'audit et au journal des événements des établissements | `societe-et-etablissements.md`, `emails-audit-fichiers.md` | `F.socfisc` le fait (maquette) | Voir C5 pour les établissements concernés |
| Version des règles en bas du menu, lien vers « Veille et mises à jour » | `ecrans.md` | Côté cabinet seulement (220) | — |
| Société en activité exonérée qui achète des services à l'étranger ; avertissement de L. 255-16 au remboursement forfaitaire agricole | `societe-et-etablissements.md`, `tva-exigible-et-regimes.md`, cahier/4 · D15 | Non | cahier/4 · D15 |
| Lectures hors portée : cumuls de la franchise, prorata, état de la TGCA, seuils de la CA3 | `isolation-et-lectures.md` ; plan, LP-20, LP-62 | — | — |

## 3. Ce qui manque

Chaque manque dit ce qui manque, puis où l'étude le traite : décision de droit (D), question à l'éditeur (Q), écran nouveau (N), fonctionnalité à ajouter à un écran existant sans le redessiner (E), contradiction (C), tables et gestes (section 3.4).

### 3.1 Droit

- **M1 · Les dates d'effet que la loi fixe à chaque option ne sont ni écrites ni contrôlées.** Les règles fixent l'effet de l'option pour les débits et de l'option pour le mensuel. Rien ne dit :
  - l'option pour la TVA d'une entreprise en franchise (effet le premier jour du mois où elle est déclarée, deux ans au moins [S2]) ;
  - le retour du mensuel au trimestriel, permis sur demande quand le chiffre d'affaires de l'année précédente n'excède pas 1 000 000 € [S3] ;
  - l'entrée dans un assujetti unique (au 1er janvier, option faite avant le 31 octobre [S10]) ;
  - aucun contrôle ne refuse une date d'effet que la loi ne permet pas (un rythme qui commence le 17 d'un mois, par exemple).
  - → D1, D4, D8, complément de cahier/4 · S16.
- **M2 · Rien ne borne une date d'effet face à ce qui est déjà enregistré.** Une option pour les débits datée d'il y a six mois changerait l'exigibilité de factures déjà déclarées ; un régime daté avant une facture émise changerait sa TVA. La règle « rien d'enregistré ne se recalcule » l'interdit, mais aucun contrôle ne le dit. → D1.
- **M3 · Une saisie erronée ne se corrige pas.** `regimes_tva_societe` est en ajout seul, avec l'unicité (`societe_id`, `date_effet`) : une erreur de date ou de régime, faite il y a cinq minutes, reste pour toujours, et la bonne ligne à la même date est refusée. → D2, N3.7.
- **M4 · Une franchise perdue à une date passée laisse des documents émis sans TVA.** La case « Plafond de la franchise dépassé » note un dépassement que PILIQI ne voit pas (ventes faites ailleurs). Quand elle est datée en arrière, des tickets et des factures émis depuis portent la mention de franchise alors que la TVA était due. → D3.
- **M5 · La case « Plafond de la franchise dépassé » a une seule date d'effet pour deux règles.** Le plafond de l'année en cours fait cesser la franchise le jour du dépassement ; le plafond de l'année précédente, seulement le 1er janvier qui suit [S4, § 130 ; cahier/4 · D3]. → C9, D3.
- **M6 · Le retour à la franchise n'est pas encadré.** Après une option pour la TVA, la société reste au réel deux ans au moins, reconduits d'eux-mêmes [S2] ; après une perte par dépassement, elle revient en franchise quand ses ventes repassent sous les plafonds. Rien ne distingue les deux cas. → D4.
- **M7 · PILIQI ne garde que le mois de fin d'exercice.** Deux cas réels demandent la date de fin de l'exercice en cours :
  - l'exercice ouvert en 2026 et clos en 2027, au régime simplifié jusqu'à sa clôture : la règle demande cette date, mais aucune table ne la garde, et `regimes_tva_societe` n'a aucune valeur pour « régime simplifié jusqu'à la clôture », si bien que la garde « régime pas encore choisi » bloquerait ses ventes de janvier à la clôture ;
  - le premier exercice d'une société, qui peut dépasser douze mois (jusqu'à 24 mois selon les sources lues, non confirmé sur un texte [S12]) : les clôtures de la caisse et l'exercice de la comptabilité ne peuvent pas se déduire du seul mois.
  - → D5, N3.8.
- **M8 · Une loi publiée après sa date d'effet n'a pas de règle.** La loi de finances pour 2026 (loi n° 2026-103 du 19/02/2026 [S8], résumé) a changé des taux au 01/01/2026 : des documents émis entre le 1er janvier et sa publication portaient l'ancien taux. Le CLAUDE.md demande d'appliquer les lois « à leur date », sans dire ce que deviennent ces documents. → D6.
- **M9 · Une version programmée peut être annulée avant sa date.** Le seuil unique de franchise de 25 000 € (loi n° 2025-127, art. 31, en vigueur au 01/03/2025) a été suspendu puis supprimé par la loi n° 2025-1044 du 03/11/2025 [S5], qui garde les seuils actuels. `versions_des_regles` n'a ni état « programmée » ni « annulée ». → D6.
- **M10 · Les seuils et montants fixés par la loi n'ont pas de liste datée.** Taux et TGCA ont leur table ; pas les plafonds de la franchise (et ceux de L. 233-10), les seuils de la CA3, les 73 € des cadeaux [S11], les 76 € du livre des recettes, les 8 000 € et 10 000 € des ventes à distance, les 46 000 € de l'agriculture, les 1 000 € des acomptes, les 2 000 € de la TGCA. Ces montants changent par la loi ou par arrêté (les plafonds de la franchise sont actualisés tous les trois ans [S4]) ; écrits dans le code, ils ne suivent pas les versions. → D7.
- **M11 · L'appartenance à un assujetti unique n'a pas de date.** Une case sans date ne dit ni depuis quand la société ne peut plus vendre, ni qu'une sortie du groupe lui rend ses ventes. → D8.
- **M12 · L'échéance de la CA3 est un jour fixe dans la maquette.** 100 dit « échéance le 21 du mois » (`tvaDay: 21`, app-core.js). Le calendrier fiscal donne une fenêtre (« Entre les 15 et 24 avril 2026 », « entre les 15 et 26 mai 2026 ») et renvoie à la date « figurant dans votre espace professionnel » [S9]. → D9.
- **M13 · Des articles du CIBS restent non confirmés.** Les tables de concordance sont sur Légifrance, qui refuse la lecture (403, 09/12/2026). Non confirmés :
  - l'article qui remplace l'art. 293 F du CGI (option pour la TVA en franchise) ;
  - l'article qui remplace l'art. 269, 2, c (option pour les débits) ;
  - la durée de l'option pour l'assujetti unique ;
  - les articles des quatre motifs à ajouter (formation professionnelle continue, organismes sans but lucratif, assurance, opérations bancaires et financières), dont seuls les anciens articles sont sûrs (261, 4, 4°, a ; 261, 7, 1° ; 261 C, 2° ; 261 C, 1°) [S13].
  - → complément de cahier/4 · D7 ; à relire au lot du code, sans rien inventer d'ici là.

### 3.2 Besoins des professionnels

- **M14 · Le commerçant veut voir son régime d'un coup d'œil.** Régime, rythme, option pour les débits, date d'effet de chacun, prochaine échéance, réglage déjà programmé : 106 ne montre qu'une liste et deux interrupteurs. → E3.1.
- **M15 · L'artisan et le prestataire en franchise suivent deux plafonds.** Biens et services ont chacun leur plafond ; dans l'espace de la société, il veut voir où il en est, sans calcul. Dans l'établissement, rien ne doit se montrer (règle). → N3.5 (cumuls et plafonds), lien depuis 106 (E3.1).
- **M16 · Le restaurateur doit savoir que la restauration sur place compte avec les ventes de biens** (plafond de 85 000 €, pas celui des services). La bulle des plafonds doit le dire. → N3.5.
- **M17 · L'hôtelier, de même pour l'hébergement ; et l'hôtel de Saint-Barthélemy ou de Saint-Pierre-et-Miquelon n'a pas de TVA.** La page doit dire qu'aucun régime n'est à choisir et pourquoi. → N3.5, et état « Aucun établissement dans un territoire de la TVA » de 106 (E3.1).
- **M18 · L'agriculteur choisit entre trois régimes qui lui sont propres ou communs.** Le choix du remboursement forfaitaire doit porter l'avertissement de L. 255-16 (règle) ; le régime simplifié agricole, la note « déclaration annuelle et acomptes ». → N3.1.
- **M19 · L'avocat, l'auteur et l'artiste-interprète n'ont aucun endroit pour déclarer leur profession,** qui change leurs plafonds (L. 233-10) et fait apparaître la case « Opération métier » sur leurs fiches. → N3.5, 3.4 (M40).
- **M20 · Le micro-entrepreneur attend son livre des recettes** (`emails-audit-fichiers.md`), mais rien ne dit à PILIQI qu'une entreprise individuelle est au régime micro : le répertoire Sirene ne le donne pas. → Q3.7.
- **M21 · La société de Guyane, de Mayotte ou des collectivités d'outre-mer n'a rien à choisir.** Elle doit le lire, avec la mention de ses factures (L. 211-7) et ses limites (octroi de mer). → E3.1.
- **M22 · La société de Saint-Martin n'a aucun écran pour sa TGCA** : numéro d'identification, exigibilité, rythme de l'état. → N3.6.
- **M23 · Le contrôle fiscal et le cabinet veulent l'historique.** Qui a changé quoi, quand, avec quel effet, sur quelle pièce : aucun écran ne le montre ; le journal d'audit le contient, mais mêlé au reste. → N3.7, Q3.3.
- **M24 · Le dirigeant veut savoir ce qui change au 1er janvier.** Une loi publiée en décembre change des taux ou des seuils au 1er janvier : rien ne l'annonce côté société. → N3.9, Q3.6.
- **M25 · Le cabinet d'expertise comptable suit le régime de ses clients liés.** Il lit leurs réglages (règle), mais n'apprend pas qu'ils changent, et ne peut que les lire. → Q3.1, Q3.4.
- **M26 · La société mixte (un cabinet médical qui vend aussi des produits taxés, un organisme de formation qui loue des salles) doit voir quels motifs elle a déclarés et depuis quand.** Le prorata lui-même appartient au module 10. → N3.4.

### 3.3 Écrans et états

- **M27 · 106 (ECRANS 055) offre trois choix qui mêlent régime et rythme.** « Réel normal, déclaration mensuelle (CA3) », « Réel normal, déclaration trimestrielle (CA3) », « Franchise en base de TVA » (`REGIMES`, app-real3.js) : ni le régime simplifié agricole, ni le remboursement forfaitaire agricole, ni l'activité exonérée. → C1, E3.1, F3.1.
- **M28 · L'aide de 106 cite le CGI, exige le régime partout et parle de magasins.** « TVA non applicable, art. 293 B du CGI », « art. 256 C du CGI », « Obligatoire avant toute vente », menu « Magasins ». → C2, C3, C4, F3.2 à F3.4.
- **M29 · 106 enregistre sur place, sans date d'effet ni historique.** `F.socfisc` remplace la valeur : c'est le contraire de l'ajout seul. → F3.5, E3.1, N3.1 à N3.3, N3.7.
- **M30 · 106 n'a ni motifs d'exonération, ni franchise (cases, profession, cumuls), ni TGCA, ni date de fin d'exercice, ni dates de l'assujetti unique.** → E3.1, N3.4 à N3.6, N3.8, N3.10.
- **M31 · 100 (ECRANS 052) double 106 et porte des affirmations sans source.** « Régime IS », « échéance le 21 du mois », « Règles fiscales 2027.4, mises à jour automatiquement le 01/12/2027 ». → E3.2, F3.15, Q3.7.
- **M32 · 003 (ECRANS 002), « La société » d'un établissement, montre trop ou mal.** Le régime de TVA dans tout établissement, même hors des territoires de la TVA (ce qui révèle un autre établissement) ; « En lecture seule : seul le propriétaire de la société les change » ; « Type d'activité : Vente au détail et réparation de téléphones » au lieu du type et du code d'activité. → E3.3, F3.4, F3.6 à F3.8, C4, C7, C11.
- **M33 · Côté société, ni « Veille et mises à jour » ni la version des règles en bas du menu**, que `ecrans.md` exige. → N3.9, E3.5.
- **M34 · 220 (ECRANS 078), la veille du cabinet, n'est pas prête.** « Écran proposé », « équipe de veille », colonne « Dossiers concernés » montrée à tous les membres, « met à jour les calculs […] de tous les dossiers », taux des départements d'outre-mer incomplets (« 8,5 % et 2,1 % »). → E3.4, F3.9 à F3.13, C6, C10.
- **M35 · Les taux proposés sur une fiche sont faux ou incomplets.** `tauxPossibles` donne [8.5, 2.1, 1.05, 0] outre-mer (sans 1,75 %) et [20, 10, 5.5, 2.1, 0] partout ailleurs : ni la Corse, ni Saint-Martin, ni l'absence de TVA en Guyane, ni la date. → E3.6, F3.14.
- **M36 · Les messages et les « À faire » du module sont épars.** Les règles fixent une dizaine de textes ; aucune image ne les montre ensemble, et ceux qu'ajoutent D3, D5, D6 et Q3.6 n'ont pas de texte. → section 6, « Messages et « À faire » du module ».
- **M37 · Les états de la page ne sont pas dessinés.** Société pas encore validée (les réglages se font, rien ne se vend) ; société suspendue, résiliée ou révoquée (lecture seule, plus de choix du régime) ; administrateur sans l'autorisation (lecture seule) ; expert-comptable déclaré (lecture seule) ; société sans établissement dans un territoire de la TVA. → E3.1.

### 3.4 Pour le lot du code

Ce que le code de PILIQI devra créer, en plus du plan (module 3). Rien ne s'ajoute à la base JavaScript de la maquette, qui est arrêtée. Chaque table d'une société utilise `BelongsToSociete`, chaque référence vers une fiche de la société est une clé composée (`societe_id`, …) vers l'unicité (`societe_id`, `id`), et chaque table nouvelle entre dans `php artisan app:verifier-isolation` (protocole, point 6).

**Principe commun des tables datées (D1, D2).** Toute table de réglage daté de la société (`regimes_tva_societe`, `reglages_tgca_societe`, `declarations_franchise_societe`, `motifs_exoneration_societe`, `assujetti_unique_societe`, `fins_exercice_societe`) :
- est en ajout seul (déclencheur qui refuse `UPDATE` et `DELETE`) ;
- porte `date_effet` (date civile du calendrier de la société, jamais un instant), `saisi_par`, `saisi_par_nom` (figé), `created_at` (UTC) et `jeton` (demande répétée) ;
- porte `annule_id` (clé composée vers une ligne de la même table et de la même société) et `motif_annulation` : une annulation est une ligne de plus, jamais une modification (D2) ;
- est lue par une seule fonction, `ReglagesFiscaux::auJour(Societe, date)`, qui rend tous les réglages en vigueur à ce jour, lignes annulées écartées ; aucun écran ni aucun calcul ne relit les tables lui-même.

| Repère | Table ou colonne | Ce qui manque | Isolation | Unicités | Jeton |
|---|---|---|---|---|---|
| M38 | `regimes_tva_societe` | Colonne `origine` : `choix`, `option_tva_en_franchise`, `fin_franchise_annee_en_cours`, `fin_franchise_annee_precedente`, `passage_d_office_au_mensuel`, `option_mensuel`, `retour_au_trimestriel`, `date_fixee_par_l_administration`, `remplace_une_saisie_annulee`. Colonne `option_jusqu_au` (fin des deux ans de l'option pour la TVA, D4). Colonne `jour_limite_ca3` (D9). Colonne `piece_id`, nulle (Q3.3). Contrôles de la date d'effet selon l'origine (D1) : premier jour d'un mois pour l'option pour les débits ; premier jour d'un trimestre civil pour l'option pour le mensuel et le retour au trimestriel ; 1er janvier pour `fin_franchise_annee_precedente` ; jour libre pour `choix` et `fin_franchise_annee_en_cours`. Déclencheur `regimes_tva_societe_rien_d_enregistre_ne_change` : refuse une date d'effet qui changerait un document déjà émis ou une période déjà déclarée (D1). | `BelongsToSociete` (existant) | (`societe_id`, `id`) ; l'unicité (`societe_id`, `date_effet`) devient « une seule ligne non annulée par date », tenue par un déclencheur, puisqu'une ligne annulée garde sa date (D2) | `societe.regime_tva.changer`, `societe.rythme_ca3.changer`, `societe.option_debits.changer` |
| M39 | Annulation dans chaque table datée | `annule_id`, `motif_annulation` (texte obligatoire), contrôle : une ligne d'annulation ne porte pas de valeur de réglage ; une ligne ne s'annule qu'une fois ; jamais après qu'un document ou une déclaration l'a lue (D2). | Clé composée (`societe_id`, `annule_id`) → (`societe_id`, `id`) de la même table | (`societe_id`, `annule_id`) unique | `societe.reglage_fiscal.annuler` |
| M40 | `declarations_franchise_societe` (nouvelle) | id, uuid, `societe_id`, `nature` (`certification_sous_plafonds`, `depassement_annee_en_cours`, `depassement_annee_precedente`, `profession`), `profession` (`aucune`, `avocat`, `auteur`, `artiste_interprete`, nulle hors de la nature `profession`), `annee` (année civile du dépassement de l'année précédente), `date_effet`, colonnes communes. Remplace les « cases datées » de la règle, qui n'ont pas de table. | `BelongsToSociete` | (`societe_id`, `id`) ; (`societe_id`, `uuid`) | `societe.franchise.certifier`, `societe.franchise.signaler_depassement`, `societe.franchise.profession` |
| M41 | `seuils_fiscaux` (nouvelle, référentiel du site) | `code` (liste fermée : plafonds de la franchise et ceux de L. 233-10, seuils de la CA3, cadeaux, regroupement du livre des recettes, ventes à distance, recettes agricoles, acomptes agricoles, TGCA trimestrielle), `territoire` (nul quand le seuil vaut partout), `montant_centimes` bigint, `debut`, `fin`, `texte` (article et source), `version_id`. Lu au jour de l'opération, comme un taux (D7). | Référentiel sans société | Clé primaire (`code`, `territoire`, `debut`) ; contrôle : deux lignes d'un même code et d'un même territoire ne se chevauchent pas | — (écrit par une version, Q3.8) |
| M42 | `versions_des_regles` et `changements_des_regles` (nouvelle) | Version : `version`, `etat` (`programmee`, `en_vigueur`, `annulee`, lu au jour et non écrit, sauf l'annulation), `publiee_le` (instant de la mise en ligne), `en_vigueur_le` (date d'effet), `textes` (lois, décrets, arrêtés, avec leur date au Journal officiel), `resume`, `validee_par_editeur_le`, `annule_la_version` (une version qui en annule une autre). Changements : `version`, `objet` (`taux_tva`, `taux_tgca`, `seuil`, `motif`, `mention`), `cle`, `debut`, `ancienne_valeur`, `nouvelle_valeur`, `texte`, `retroactif` (vrai quand `debut` précède `publiee_le`, D6). | Référentiel sans société | `version` clé primaire ; (`version`, `objet`, `cle`, `debut`) | — |
| M43 | `taux_tva_territoires` | `version_id` ; la `fin` d'un taux ne se pose que par une version, jamais sur un jour passé hors d'un changement marqué `retroactif` ; contrôle : seuls les territoires de la TVA (métropole continentale, Corse, Guadeloupe et Martinique, La Réunion) ; la note « à revoir » de `cahier/2` se lève avec la liste de cahier/4 · S13. | Référentiel sans société | Clé primaire existante (`territoire`, `taux`, `debut`) | — |
| M44 | `referentiel_motifs_exoneration`, `motifs_exoneration_societe` | Référentiel : `mention` (texte imprimé), `debut`, `fin`, `version_id`. Société : `nature` (`declaration` ou `retrait`), `date_effet`, colonnes communes ; l'unicité (`societe_id`, `motif`) du plan empêche de redéclarer un motif retiré : elle devient « une seule déclaration en vigueur par motif et par jour ». Contrôles : un retrait n'est jamais daté avant le dernier document qui porte ce motif ; le régime `activite_exoneree` ne se choisit qu'avec au moins un motif en vigueur à sa date d'effet ; le dernier motif d'une société en activité exonérée ne se retire pas. | `BelongsToSociete` ; clé simple vers le référentiel du site | (`societe_id`, `id`) | `societe.motif_exoneration.declarer`, `societe.motif_exoneration.retirer` (plan) |
| M45 | `fins_exercice_societe` (nouvelle) | id, uuid, `societe_id`, `exercice_ouvert_le`, `date_fin` (dernier jour d'un mois), `origine` (`premier_exercice`, `exercice_ouvert_en_2026`), colonnes communes. Le mois de fin d'exercice de `societes` reste ; la procédure de l'éditeur (`changements_fin_exercice`) reste seule à le changer. Contrôles de D5. | `BelongsToSociete` | (`societe_id`, `id`) ; une seule ligne non annulée par exercice | `societe.fin_exercice_en_cours.fixer` |
| M46 | `assujetti_unique_societe` (nouvelle) | id, uuid, `societe_id`, `nature` (`entree`, `sortie`), `date_effet` (1er janvier pour une entrée), colonnes communes. Remplace le booléen `societes.membre_assujetti_unique`, qui ne dit pas depuis quand (D8). | `BelongsToSociete` | (`societe_id`, `id`) | `societe.assujetti_unique.entrer`, `societe.assujetti_unique.sortir` |
| M47 | `reglages_tgca_societe` (plan) | Colonnes communes (annulation comprise) ; contrôles : option pour les débits datée du premier jour d'un mois qui suit la saisie ; passage au trimestriel au premier jour d'un trimestre civil ; aucune ligne dans une société sans établissement de Saint-Martin. Le format du numéro d'identification TGCA n'est pas confirmé : seul un numéro non vide se contrôle. | `BelongsToSociete` | (`societe_id`, `id`) (plan) | `societe.tgca.numero`, `societe.tgca.exigibilite`, `societe.tgca.rythme` |
| M48 | `regimes_benefices_societe` (nouvelle, seulement si Q3.7 reçoit la réponse a ou b) | id, uuid, `societe_id`, `regime` (a : `micro_entrepreneur` ou `autre` ; b : la liste de Q3.7), `date_effet`, colonnes communes. | `BelongsToSociete` | (`societe_id`, `id`) | `societe.regime_benefices.changer` |
| M49 | Journal des événements de chaque établissement | La règle l'écrit dans « chacun de ses établissements » ; il faut l'écrire seulement dans ceux que le réglage concerne (C5) : régime, rythme, débits, motifs, franchise dans les établissements des territoires de la TVA ; TGCA dans ceux de Saint-Martin ; fin d'exercice et assujetti unique dans tous. | Requête par société, filtrée par territoire | — | — |
| M50 | Cumuls lus par l'écran | Les cumuls de la franchise (LP-62), des seuils de la CA3 (LP-20), de la TGCA (2 000 €) se lisent dans des tables de totaux tenues à chaque émission, dans la même transaction (module 6, règle de vitesse), jamais en relisant les documents. Le module 3 ne fait que les montrer, à qui voit la TVA de la société. | Totaux par société | — | — |
| M51 | Gestes absents du plan | Voir le tableau ci-dessous. | — | — | — |
| M52 | Jetons | Chaque geste qui écrit un réglage porte un jeton unique lié au contenu de la demande : une réponse perdue suivie d'un nouvel essai ne doit jamais créer deux lignes datées. | — | — | tous les gestes ci-dessous |
| M53 | Tâches planifiées | Voir la liste ci-dessous. | Chaque tâche filtre par société | — | — |
| M54 | `app:verifier-isolation` | Ajouter `declarations_franchise_societe`, `fins_exercice_societe`, `assujetti_unique_societe`, `regimes_benefices_societe` (selon Q3.7), les colonnes `annule_id` de chaque table datée, et vérifier que `seuils_fiscaux`, `versions_des_regles`, `changements_des_regles`, `taux_tva_territoires`, `taux_tgca` et `referentiel_motifs_exoneration` n'ont aucune colonne de société. | — | — | — |
| M55 | Une seule lecture des réglages | `ReglagesFiscaux::auJour()` (voir le principe commun) ; `Societe::estMixte(jour)` du plan s'appuie dessus ; la garde de vente (`garde_regime_tva_*`, module 6) aussi : « régime choisi » veut dire « une ligne non annulée existe, même datée plus tard », pour le cas de D5. | — | — | — |
| M56 | Concurrence | Deux personnes qui changent le même réglage en même temps : verrou sur la ligne de la société, puis contrôle « une seule ligne non annulée par date » ; la seconde reçoit « Ce réglage vient d'être changé par une autre personne : rechargez la page. » Tests du groupe `concurrence`. | — | — | — |

**M51 · Gestes à ajouter au plan.** Le plan a `societe.reglages_fiscaux`, `societe.reglages_tgca`, `societe.regime_tva`, `societe.fin_exercice`, `societe.motif_exoneration.declarer` et `.retirer`. Il faut les découper, un geste par réglage daté, chacun avec sa garde (`societe.parametres.gerer` ou propriétaire), son mot de passe ou sa double authentification (Q3.2) et son jeton :

| Geste | Écran | Jeton | Note |
|---|---|---|---|
| `societe.regime_tva.changer` | N3.1 | oui | Remplace `societe.regime_tva` ; refusé dans une société en lecture seule ou sans établissement d'un territoire de la TVA. |
| `societe.rythme_ca3.changer` | N3.2 | oui | Option pour le mensuel, retour au trimestriel. |
| `societe.rythme_ca3.passer_au_mensuel` | Carte de l'« À faire » (E3.8) | oui | Le passage d'office, effet au mois du dépassement (règle). |
| `societe.option_debits.changer` | N3.3 | oui | Choisir ou renoncer. |
| `societe.echeance_ca3.fixer` | N3.2 | oui | D9. |
| `societe.franchise.certifier` | N3.1, N3.5 | oui | Exigée au choix de la franchise (règle). |
| `societe.franchise.signaler_depassement` | N3.5 | oui | Deux natures (C9, D3). |
| `societe.franchise.profession` | N3.5 | oui | L. 233-10. |
| `societe.reglage_fiscal.annuler` | N3.7 | oui | D2. |
| `societe.fin_exercice_en_cours.fixer` | N3.8 | oui | D5. |
| `societe.assujetti_unique.entrer`, `.sortir` | N3.10 | oui | D8 ; remplace l'interrupteur. |
| `societe.tgca.numero`, `.exigibilite`, `.rythme` | N3.6 | oui | Remplacent `societe.reglages_tgca`. |
| `societe.documents_a_verifier.vu` | Carte de l'« À faire » (E3.8) | oui | « C'est vérifié » sur la liste de D3 et de D6, inscrit au journal d'audit. |
| `societe.regime_benefices.changer` | E3.1 | oui | Seulement selon Q3.7. |
| Filtres de l'historique, onglets de la veille, bulles « i » | N3.7, N3.9 | non | Affichage seul, sans appel au serveur. |

**M53 · Tâches planifiées** (chacune filtre explicitement par société, protocole, point 2) :
- au 1er janvier, au calendrier de chaque territoire : rien à écrire pour la fin de la franchise (le refus se calcule au moment de la vente), mais l'entrée de l'« À faire » « La franchise a pris fin le 1er janvier » apparaît d'elle-même, lue dans les totaux ;
- chaque jour : les versions dont la date d'effet arrive dans 30 jours font naître l'entrée « Pour information » de Q3.6 ;
- chaque jour : les sociétés dont l'exercice ouvert en 2026 n'a pas de date de fin reçoivent l'entrée de D5, jusqu'au 30/11/2027 ;
- à la publication d'une version qui rétroagit (D6) : la liste des documents émis entre sa date d'effet et sa publication, par société, pour l'entrée « Documents à vérifier ».

**Tests à ajouter à ceux du plan** (le plan en liste déjà huit) :
- chaque origine de `regimes_tva_societe` avec sa date permise et une date refusée de part et d'autre (le 1er et le 2 du mois, le 1er d'un trimestre et le 1er du mois suivant) ;
- une date d'effet qui changerait une facture émise, ou une période dont la CA3 est déposée ou notée : refusée ; le lendemain de la dernière émission : permise ;
- annuler une ligne : permis avant toute lecture par un document ; refusé après ; la ligne de remplacement à la même date permise ; une seconde annulation de la même ligne refusée ;
- l'option pour la TVA en franchise : le retour à la franchise refusé avant `option_jusqu_au`, permis le lendemain ;
- la case de dépassement de l'année précédente : effet au 1er janvier qui suit, jamais à sa date ;
- un motif retiré avant son dernier document : refusé ; redéclaré après un retrait : permis ;
- `ReglagesFiscaux::auJour` aux deux bords de chaque changement ; une ligne annulée jamais lue ;
- isolation : un réglage d'une autre société n'existe pas (ni annulable, ni lisible) ; un responsable et un administrateur d'une sélection d'établissements n'ouvrent pas la page ; le journal des événements d'un établissement de métropole ne reçoit aucun réglage de la TGCA ;
- concurrence : deux changements du même réglage à la même date, un seul passe ;
- navigateur : chaque geste de N3.1 à N3.10, chaque geste, chaque bulle « i » et chaque état ajoutés aux écrans existants (E3.1 à E3.14), chaque défaut corrigé (F3.1 à F3.15).

## 4. Décisions de droit

> Écrites le 09/12/2026 dans `cahier/4` sous les numéros R29 à R37 (D1 devient R29, D2 R30, … D9 R37), avec les compléments de D3, D7 et S16, et dans les règles (`tva-exigible-et-regimes.md`, `societe-et-etablissements.md`, `caisse-et-clotures.md`, `charges-et-tva.md`, `prix-et-tva.md`, `developpement.md`) ; contradictions C5 et C9 corrigées dans `societe-et-etablissements.md`. Les questions Q3.1 à Q3.9 restent à l'éditeur.

Neuf décisions nouvelles, D1 à D9, prêtes à copier dans `cahier/4-a-faire-verifier-par-un-professionnel.md` sous les numéros que le coordinateur leur donnera (`cahier/4` a déjà des entrées D1 à D15 : les repères D1 à D9 de cette étude sont locaux). Elles suivent les rubriques demandées : Question, Décision de Claude, Pourquoi, Ce que PILIQI fait, Sources, État. Suivent trois compléments d'entrées existantes (cahier/4 · D3, cahier/4 · D7, cahier/4 · S16) et les lignes du tableau récapitulatif.

### Texte de D1

```markdown
## D1 · Dates d'effet des réglages fiscaux datés : ce que la loi fixe, ce que PILIQI accepte

**Question.** À quelle date un changement de régime de TVA, de rythme de la CA3, d'option pour les débits ou de réglage de la TGCA peut-il prendre effet dans PILIQI, et que fait PILIQI d'une date qui toucherait ce qui est déjà enregistré ?

**Décision de Claude : chaque réglage prend la date que la loi lui donne, contrôlée selon son origine ; aucune date d'effet choisie par la société ne touche un document déjà émis ni une période déjà déclarée.**

**Pourquoi**

- La loi donne sa date à chaque changement :
  - option pour les débits : le premier jour du mois qui suit ;
  - option pour la déclaration mensuelle : le premier jour du trimestre civil qui suit ;
  - option pour la TVA d'une entreprise en franchise : le premier jour du mois où elle est déclarée (D4) ;
  - fin de la franchise : la date du dépassement, ou le 1er janvier pour le plafond de l'année précédente (D3) ;
  - entrée dans un assujetti unique : le 1er janvier (D8).
- Rien d'enregistré ne se recalcule : une facture émise garde sa TVA, une CA3 déposée ses montants.
- Une société qui arrive dans PILIQI a déjà un régime, parfois depuis des années : sa première ligne peut être datée dans le passé, puisque le régime est exigé avant la première vente d'un établissement d'un territoire de la TVA.

**Ce que PILIQI fait**

1. Chaque ligne porte une origine, qui fixe la forme de sa date :
   - `choix` (première ligne, ou nouveau choix sans contrainte légale) : tout jour ;
   - `option_debits` : le premier jour d'un mois, au plus tôt le mois qui suit la saisie ;
   - `option_mensuel` et `retour_au_trimestriel` : le premier jour d'un trimestre civil, au plus tôt celui qui suit la saisie ;
   - `passage_d_office_au_mensuel` : le premier jour du mois du dépassement (règle du rythme) ;
   - `fin_franchise_annee_en_cours` : le jour du dépassement ; `fin_franchise_annee_precedente` : le 1er janvier ;
   - `option_tva_en_franchise` : le premier jour du mois où l'option a été déclarée au service des impôts, ou le jour du début d'activité ;
   - `date_fixee_par_l_administration` : la date que la lettre du service des impôts donne.
2. Borne commune, pour `choix`, les options et `passage_d_office_au_mensuel` : la date d'effet est au plus tôt le lendemain de la dernière émission d'un document d'un établissement concerné (établissements des territoires de la TVA ; de Saint-Martin pour la TGCA), et au plus tôt le premier jour de la première période qui n'a ni CA3 déposée, ni CA3 notée, ni copie d'une CA3 du cabinet lié.
3. Les origines qui constatent un fait légal (`fin_franchise_annee_en_cours`, `fin_franchise_annee_precedente`, `option_tva_en_franchise`, `date_fixee_par_l_administration`) peuvent être datées avant la dernière émission : rien n'est recalculé, et les documents émis depuis la date d'effet sont listés pour vérification (D3). Elles ne passent jamais avant une période déjà déclarée.
4. Une date à venir est permise : la ligne se montre « À venir » et s'annule librement avant sa date (D2).
5. La date d'effet est un jour civil, le même pour toute la société ; chaque établissement l'applique à son minuit local, comme la date de fin d'exercice.
6. Messages de refus, au catalogue :
   - « Cette date toucherait des documents déjà émis : choisissez le JJ/MM/AAAA ou une date plus tardive. »
   - « Cette date toucherait une déclaration déjà déposée : PILIQI ne refait jamais une déclaration déposée. Choisissez le JJ/MM/AAAA ou une date plus tardive. »
   - « L'option pour les débits prend effet le premier jour d'un mois, au plus tôt le JJ/MM/AAAA. »
   - « L'option pour la déclaration mensuelle prend effet le premier jour d'un trimestre civil, au plus tôt le JJ/MM/AAAA. »
7. Règles : à écrire dans `tva-exigible-et-regimes.md` (« Régime de TVA daté ») et `territoires-et-ventes-hors-de-france.md` (TGCA).

**Sources**

- Option pour les débits : BOI-TVA-BASE-20-50-10 (résumé lu le 09/12/2026 : option globale, effet le premier jour du mois suivant, renonciation expresse) ; CGI 269, 2, c, texte non lu ; son article au CIBS non confirmé.
- Option pour le mensuel : actualité d'impots.gouv.fr du 22/09/2026, modifiée le 23/09/2026 : « L'option prend effet le premier jour du trimestre civil suivant celui au cours duquel elle est formulée » (lue le 09/12/2026).
- Option pour la TVA en franchise : BOI-TVA-DECLA-40-10-20 du 01/07/2026, § 230 et § 240 (lu le 09/12/2026, résumé et courts extraits).
- Fin de la franchise : BOI-TVA-DECLA-40-10-10 du 01/07/2026, § 130 ; cahier/4 · D3 (L. 233-3).
- Assujetti unique : BOI-TVA-AU-10-30 (résumé lu le 09/12/2026).
- Les bornes de PILIQI (points 2 et 3) sont des décisions de Claude, tirées de la règle « rien d'enregistré ne se recalcule ».

**État.** Décision prise le 09/12/2026 (étude de complétude du module 3). Règles à compléter. Maquette à mettre à jour (N3.1 à N3.3, N3.6). À faire confirmer : l'article du CIBS de chaque option ; la conduite à tenir quand la lettre du service des impôts fixe une date qui tombe dans une période déjà déclarée. Réponse d'un professionnel : en attente.
```

### Texte de D2

```markdown
## D2 · Corriger une saisie erronée d'un réglage fiscal daté

**Question.** Comment se corrige un réglage daté saisi par erreur (mauvais régime, mauvaise date), dans des tables en ajout seul ?

**Décision de Claude : par une ligne d'annulation, avec son motif, permise tant qu'aucun document ni aucune déclaration n'a lu la ligne ; ensuite, seul un nouveau réglage daté corrige, pour l'avenir.**

**Pourquoi**

- L'ajout seul garde la preuve de ce qui a été réglé, et quand : il ne doit pas empêcher de réparer une faute de frappe.
- Une ligne qui a déjà servi au calcul d'un document émis fait partie de son histoire : l'effacer changerait ce que dit ce document.

**Ce que PILIQI fait**

1. Dans l'historique des réglages (N3.7), « Corriger » se montre sur une ligne qui peut encore l'être, à qui peut changer ce réglage, avec la confirmation de Q3.2 et un motif obligatoire.
2. La correction ajoute une ligne d'annulation qui désigne la ligne fautive. Elle est refusée quand un document émis a été calculé avec la ligne, ou qu'une période déclarée la couvre : « Ce réglage a déjà servi à des documents émis : il ne s'annule plus. Ajoutez un nouveau réglage, avec sa date d'effet. »
3. Une ligne « À venir » s'annule toujours avant sa date.
4. La ligne annulée reste visible, barrée, avec « Annulée le JJ/MM/AAAA par <nom> : <motif> », et n'est plus jamais lue.
5. La bonne ligne peut alors prendre la même date d'effet (origine `remplace_une_saisie_annulee`).
6. L'annulation s'inscrit au journal d'audit, avec la valeur avant et après, et au journal des événements des établissements que le réglage concerne.
7. Règles : à écrire dans `tva-exigible-et-regimes.md` (« Régime de TVA daté »).

**Sources**

- Aucune loi : décision technique de Claude, tirée de « Une facture émise ne change plus jamais » et « rien d'enregistré ne se recalcule » (CLAUDE.md, rappels) et de `emails-audit-fichiers.md` (valeur avant et après d'un paramètre).

**État.** Décision prise le 09/12/2026 (étude de complétude du module 3). Maquette à mettre à jour (N3.7). Réponse d'un professionnel : en attente (sans question de droit).
```

### Texte de D3

```markdown
## D3 · Franchise perdue à une date passée : les deux plafonds et les documents déjà émis

**Question.** Quand la franchise en base cesse pour un dépassement que PILIQI n'a pas vu (ventes faites ailleurs), à quelle date prend effet le nouveau régime, et que deviennent les tickets et factures émis depuis en franchise ?

**Décision de Claude : deux déclarations distinctes, chacune avec la date que la loi lui donne ; aucun document émis ne change, et ceux émis depuis la fin de la franchise sont listés pour vérification.**

**Pourquoi**

- Le plafond de l'année en cours fait cesser la franchise « à compter de la date à laquelle intervient ce dépassement » ; le plafond de l'année précédente, seulement au 1er janvier qui suit l'année finie au-delà.
- Une facture émise ne change jamais et se corrige par un avoir.
- La façon de régulariser (avoir et nouvelle facture avec la TVA, ou TVA reversée sur le prix déjà encaissé) dépend du client et du prix convenu : c'est à la société, avec son comptable, d'en décider.

**Ce que PILIQI fait**

1. N3.5 propose deux déclarations datées, en ajout seul :
   - « Un plafond de l'année en cours a été dépassé le JJ/MM/AAAA » : une date de l'année en cours, au plus tard aujourd'hui ;
   - « L'année AAAA a fini au-delà du plafond de l'année précédente » : l'année qui vient de finir ; effet le 1er janvier de l'année en cours.
2. Dès la déclaration, toute vente en franchise est refusée, avec le message de la règle, et N3.1 s'ouvre avec la date d'effet remplie (origine `fin_franchise_annee_en_cours` ou `fin_franchise_annee_precedente`).
3. Les documents émis en franchise par les établissements des territoires de la TVA entre la date d'effet et la déclaration sont listés dans l'« À faire » de l'espace de la société (numéro, date, établissement, client, montant TTC), pour le propriétaire, l'administrateur qui peut modifier les réglages fiscaux et qui voit la TVA de la société. Rien n'est recalculé. Chaque document se corrige, au choix de la société, par un avoir et une nouvelle facture (module 6) ; « C'est vérifié » ferme l'entrée, inscrit au journal d'audit.
4. Dans un établissement, seul le refus de la vente se montre, sans montant ni liste.
5. Les cumuls de PILIQI restent tels quels ; la déclaration ne les remplace pas.
6. Exemple : un consultant en franchise déclare le 20/06/2027 un dépassement du plafond de 41 250 € au 02/06/2027, dû à des ventes faites ailleurs ; ses quatre factures émises dans PILIQI du 02/06 au 19/06 sont listées ; sa vente du 20/06 se fait avec la TVA, au régime qu'il choisit avec effet le 02/06/2027.
7. Règles : `societe-et-etablissements.md` (« Plafonds de la franchise en base ») à corriger, voir C9.

**Sources**

- BOI-TVA-DECLA-40-10-10 du 01/07/2026, § 130 : la franchise cesse « à compter de la date à laquelle intervient ce dépassement » ; § 290 : l'année de création, la TVA est due dès la date du dépassement (lus le 09/12/2026, résumé et court extrait).
- cahier/4 · D3 : CIBS L. 233-3, dernier alinéa (fin au 1er janvier pour un plafond de l'année précédente, à la date du dépassement pour un plafond de l'année en cours).

**État.** Décision prise le 09/12/2026 (étude de complétude du module 3). Règle à corriger (C9). Maquette à mettre à jour (N3.5, carte de l'« À faire »). À faire confirmer : la régularisation des documents émis en franchise après la fin de la franchise ; l'effet d'une année finie au-delà du plafond de l'année précédente quand la déclaration est faite tard dans l'année suivante. Réponse d'un professionnel : en attente.
```

### Texte de D4

```markdown
## D4 · Option pour la TVA d'une entreprise en franchise, et retour à la franchise

**Question.** Comment PILIQI enregistre-t-il l'option d'une entreprise en franchise pour payer la TVA, et quand la société peut-elle revenir à la franchise ?

**Décision de Claude : l'option est une ligne d'origine `option_tva_en_franchise`, datée du premier jour du mois où elle a été déclarée, qui engage la société jusqu'au 31 décembre de l'année qui suit ; le retour à la franchise est refusé avant, et demande ensuite la certification que l'option a été dénoncée.**

**Pourquoi**

- L'option « prend effet au premier jour du mois au cours duquel elle est déclarée » ; pour une entreprise nouvelle, à la date du début d'activité.
- « L'option couvre obligatoirement une période de deux années incluant celle au cours de laquelle elle est exercée », puis se renouvelle d'elle-même pour deux ans, sauf dénonciation au plus tard à l'échéance.
- Une société qui a perdu la franchise par un dépassement, sans option, n'est pas engagée : elle y revient quand ses ventes repassent sous les plafonds.

**Ce que PILIQI fait**

1. Le choix du réel normal (ou d'un autre régime taxé) depuis la franchise demande pourquoi : « J'ai opté pour payer la TVA » ou « J'ai dépassé un plafond » (D3).
2. L'option porte `option_jusqu_au`, le 31 décembre de l'année qui suit celle de l'option. Exemple : option déclarée le 18/03/2027, effet le 01/03/2027, engagement jusqu'au 31/12/2028.
3. Avant cette date, le retour à la franchise est refusé : « Votre option pour payer la TVA vous engage jusqu'au 31/12/2028. »
4. Après, il est permis au 1er janvier, avec la case « J'ai dénoncé mon option au service des impôts avant son échéance » et la certification des plafonds de la règle. Sans dénonciation, l'option s'est renouvelée pour deux ans : PILIQI le dit dans la bulle et refuse le retour jusqu'à la nouvelle échéance, que la société confirme d'un geste.
5. Après une perte par dépassement, le retour à la franchise est permis au 1er janvier d'une année dont l'année précédente, selon les cumuls de PILIQI, reste sous les plafonds de l'année précédente ; il est refusé quand les cumuls de PILIQI les dépassent : « Les ventes de l'année dernière dépassent le plafond de la franchise : elle ne peut pas reprendre cette année. »
6. La bulle dit aussi que l'option se reconduit pour deux ans quand la société a obtenu un remboursement de crédit de TVA, ce que PILIQI ne calcule pas.
7. Règles : à écrire dans `societe-et-etablissements.md` (« Plafonds de la franchise en base »).

**Sources**

- BOI-TVA-DECLA-40-10-20 du 01/07/2026, § 230 (effet, durée de deux ans, reconduction tacite, reconduction après un remboursement) et § 240 (entreprise nouvelle, dénonciation) : lus le 09/12/2026, résumé et courts extraits.
- impots.gouv.fr, « Les régimes d'imposition à la TVA », modifiée le 21/05/2026 : « prend effet au 1er jour du mois au cours duquel elle est déclarée », « deux années, y compris celle de la déclaration » (lue le 09/12/2026).
- CGI 293 F (texte non lu) ; son article au CIBS non confirmé (Légifrance refuse la lecture).

**État.** Décision prise le 09/12/2026 (étude de complétude du module 3). Règles à compléter. Maquette à mettre à jour (N3.1). À faire confirmer : l'article du CIBS de l'option ; la reconduction après un remboursement. Réponse d'un professionnel : en attente.
```

### Texte de D5

```markdown
## D5 · Date de fin de l'exercice en cours : premier exercice et exercice ouvert en 2026

**Question.** Que garde PILIQI de l'exercice en cours, au-delà du mois de fin d'exercice, et comment s'enregistre la société restée au régime simplifié jusqu'à la clôture de son exercice 2026-2027 ?

**Décision de Claude : PILIQI garde la date de fin de l'exercice en cours dans deux cas, le premier exercice et l'exercice ouvert en 2026 ; la société au régime simplifié jusqu'à sa clôture choisit son régime et son rythme dès janvier 2027, et sa première CA3 suit la date de fin.**

**Pourquoi**

- Le premier exercice d'une société peut être plus court ou plus long que douze mois (jusqu'à 24 mois selon les sources lues) : le mois seul ne dit pas l'année de la première clôture.
- La règle demande la date de clôture à toute société dont l'exercice ouvert en 2026 n'est pas clos, pour savoir quand commence sa première CA3.
- Sans ligne de régime, la garde « régime pas encore choisi » bloquerait ses ventes de janvier à la clôture, alors qu'elle doit vendre.

**Ce que PILIQI fait**

1. Une table datée garde la date de fin de l'exercice en cours, en ajout seul : le dernier jour d'un mois, dont le mois est le mois de fin d'exercice de la société.
2. Premier exercice : la date se saisit avant la première vente, comme le mois ; PILIQI avertit, sans refuser, au-delà du 31 décembre de l'année qui suit la création : « Un premier exercice dépasse rarement cette date : vérifiez vos statuts. »
3. Exercice ouvert en 2026 : PILIQI propose la date tirée du mois de fin d'exercice (mois de janvier à novembre : la fin de ce mois en 2027), que le propriétaire ou l'administrateur autorisé confirme d'un geste ; l'« À faire » le demande jusqu'au 30/11/2027.
4. Cette société choisit dès janvier 2027 le réel normal (ou le régime simplifié agricole) et son rythme, avec effet au 01/01/2027 : ses ventes sont permises. Jusqu'à la date de fin, `TvaDeLaPeriode` montre la TVA de chaque mois à titre d'information, sans déclaration ; la première CA3 couvre le premier mois ou le premier trimestre qui suit la date de fin (règle « Fin du régime simplifié »).
5. Les clôtures de l'exercice de la caisse et de la comptabilité lisent cette date, jamais le seul mois.
6. Seule la procédure de l'éditeur (`changements_fin_exercice`) change ensuite la date, pour un exercice raccourci (règle).
7. Règles : à compléter dans `caisse-et-clotures.md` (« Exercice ») et `tva-exigible-et-regimes.md` (« Fin du régime simplifié »).

**Sources**

- Règles : `tva-exigible-et-regimes.md` (« Fin du régime simplifié »), `caisse-et-clotures.md` (« Exercice »).
- Actualité d'impots.gouv.fr du 22/09/2026 (lue le 09/12/2026).
- Durée du premier exercice : fiche de la CCI Paris Île-de-France et sites privés (résumés lus le 09/12/2026) ; le texte du code de commerce n'a pas été lu : non confirmé.

**État.** Décision prise le 09/12/2026 (étude de complétude du module 3). Règles à compléter. Maquette à mettre à jour (N3.8). À faire confirmer : la durée la plus longue d'un premier exercice ; le cas d'un premier exercice ouvert en 2026 et clos le 31/12/2027, que le message des quatre dates ne couvre pas. Réponse d'un professionnel : en attente.
```

### Texte de D6

```markdown
## D6 · Versions des règles fiscales : publication, effet, loi qui rétroagit, version annulée

**Question.** Qu'est-ce qu'une version des règles fiscales de PILIQI, quand s'applique-t-elle, et que fait PILIQI d'une loi publiée après sa date d'effet, ou annulée avant ?

**Décision de Claude : une version réunit des changements datés (taux, taux de la TGCA, seuils, motifs, mentions), chacun avec son texte ; elle entre dans PILIQI à la publication du texte, après validation par l'éditeur, et chaque changement s'applique de lui-même à sa date ; une version programmée s'annule ou se remplace avant sa date ; rien n'est recalculé, et les documents émis entre la date d'effet d'une loi et sa publication sont listés pour vérification.**

**Pourquoi**

- PILIQI applique d'elles-mêmes, à leur date, les lois à venir déjà publiées (CLAUDE.md, point 9).
- Des lois rétroagissent : la loi de finances pour 2026, du 19/02/2026, a changé des taux au 01/01/2026.
- Des lois sont annulées avant d'avoir servi : le seuil unique de franchise de 25 000 €, prévu au 01/03/2025, a été suspendu puis supprimé par la loi du 03/11/2025.
- Une facture émise ne change jamais.

**Ce que PILIQI fait**

1. Une version porte un numéro (« 2027.1 »), sa date de mise en ligne, sa date d'effet, ses textes (loi, décret ou arrêté, avec leur date au Journal officiel), un résumé, et ses changements, chacun avec sa date de début, son ancienne et sa nouvelle valeur, son article.
2. Le taux, le seuil ou le motif d'une opération se lit au jour de l'opération (fait générateur), dans la liste telle qu'elle est connue au moment de l'émission.
3. Version programmée : elle se montre « À venir » dans la veille ; une version publiée plus tard peut l'annuler ou la changer avant sa date ; une fois en vigueur, elle ne s'annule plus, et seule une nouvelle version la change.
4. Changement qui rétroagit (date de début avant la mise en ligne) : les documents émis avant la mise en ligne gardent l'ancienne valeur ; ceux émis ensuite pour une opération datée d'après la date d'effet prennent la nouvelle. Pour chaque société concernée, les documents émis entre la date d'effet et la mise en ligne, qui portent la valeur changée, sont listés dans l'« À faire » de l'espace de la société (pour qui voit la TVA de la société), avec « C'est vérifié » ; la régularisation se fait au choix de la société.
5. La version en vigueur s'affiche en bas du menu de l'espace de la société et de celui du cabinet (règle), avec un lien vers la veille.
6. Exemples : loi n° 2026-103 du 19/02/2026, taux de 5,5 % de certains services de gestion des déchets dès le 01/01/2026 (mesure connue par un résumé, à relire) : version rétroactive ; seuil de 25 000 € de la loi n° 2025-127, art. 31, supprimé par la loi n° 2025-1044 : version programmée annulée.
7. Règles : à écrire dans `developpement.md` ou `outillage.md` (« Versions des règles »), et dans `ecrans.md` pour la veille.

**Sources**

- CLAUDE.md, protocole, point 9.
- Loi n° 2026-103 du 19/02/2026 de finances pour 2026 : numéro, date et mesures de TVA connus par des résumés de recherche (lus le 09/12/2026), texte non lu : non confirmé.
- Loi n° 2025-1044 du 03/11/2025, art. 1 : actualité du BOFiP du 01/07/2026 (ACTU-2025-00144, lue le 09/12/2026) et résumés d'entreprendre.service-public.gouv.fr et d'economie.gouv.fr ; texte non lu.

**État.** Décision prise le 09/12/2026 (étude de complétude du module 3). Règles à écrire. Maquette à mettre à jour (N3.9, E3.4, E3.5). À faire confirmer : la régularisation des documents émis entre la date d'effet d'une loi et sa publication. Réponse d'un professionnel : en attente.
```

### Texte de D7

```markdown
## D7 · Seuils et montants fixés par les textes : une liste datée

**Question.** Où PILIQI garde-t-il les seuils et montants que la loi fixe, et comment suivent-ils ses changements ?

**Décision de Claude : dans une liste datée du site, comme les taux, chacun avec son texte ; jamais en dur dans le code.**

**Pourquoi**

- Ces montants changent : les plafonds de la franchise s'actualisent tous les trois ans, le montant des cadeaux par arrêté, les seuils de la CA3 par la loi.
- Une version des règles (D6) doit pouvoir les changer à leur date, comme un taux.

**Ce que PILIQI fait**

1. Liste au 01/01/2027, chaque montant avec sa date de début :
   - franchise en base : 85 000 € et 93 500 € (toutes les opérations), 37 500 € et 41 250 € (services) ; 50 000 € et 55 000 €, 35 000 € et 38 500 € (avocat, auteur, artiste-interprète) ;
   - rythme de la CA3 : 1 000 000 € et 1 100 000 € ;
   - cadeaux dont la TVA se déduit : 73 € TTC par bénéficiaire et par an, depuis le 01/01/2021 ;
   - livre des recettes : ventes de moins de 76 € regroupées par jour ;
   - ventes à distance dans l'Union : 10 000 €, avertissement à 8 000 € (décision de PILIQI, cahier/4 · D10) ;
   - agriculture : 46 000 € de recettes ; acomptes du régime simplifié agricole au-delà de 1 000 € ;
   - TGCA : état trimestriel possible sous 2 000 €.
2. Un seuil annuel se lit pour l'année qu'il juge ; la proratisation de l'année du début se fait sur le montant de cette année.
3. Une version qui change un montant ajoute une ligne, avec sa date de début ; l'ancienne reçoit sa date de fin.
4. Règles : à écrire dans `developpement.md` (« Seuils datés »), et la liste dans `cahier/2` (`seuils_fiscaux`).

**Sources**

- Franchise : BOI-TVA-DECLA-40-10-10 du 01/07/2026, § 140, 220, 230 (lu le 09/12/2026) ; loi n° 2025-1044 du 03/11/2025 (voir D6) ; L. 233-9 à L. 233-11 (règles, cahier/4 · D3).
- CA3 : actualité d'impots.gouv.fr du 22/09/2026 (lue).
- Cadeaux : CGI, annexe IV, art. 28-00 A, connu par des résumés (73 € depuis le 01/01/2021, lus le 09/12/2026) ; une revalorisation pour 2026 ou 2027 n'a pas été trouvée : non confirmé.
- 76 € du livre des recettes : règle `emails-audit-fichiers.md` ; texte non relu : non confirmé.
- Les autres montants : règles citées (`territoires-et-ventes-hors-de-france.md`, `societe-et-etablissements.md`, `tva-exigible-et-regimes.md`).

**État.** Décision prise le 09/12/2026 (étude de complétude du module 3). Règles et `cahier/2` à compléter. À faire confirmer : le montant des cadeaux en 2027 ; le texte des 76 € ; la date de la prochaine actualisation des plafonds de la franchise. Réponse d'un professionnel : en attente.
```

### Texte de D8

```markdown
## D8 · Assujetti unique : entrée et sortie datées

**Question.** Depuis quand une société membre d'un assujetti unique ne peut-elle plus vendre dans PILIQI, et que se passe-t-il quand elle en sort ?

**Décision de Claude : l'appartenance s'enregistre par une entrée et une sortie datées, en ajout seul, à la place d'une case sans date.**

**Pourquoi**

- L'option pour l'assujetti unique se formule au plus tard le 31 octobre et prend effet le 1er janvier qui suit.
- Une case sans date ne dit pas depuis quand les ventes sont refusées, ni qu'une sortie les rouvre.

**Ce que PILIQI fait**

1. Entrée : datée du 1er janvier ; d'autres dates seulement avec l'origine `date_fixee_par_l_administration`. À partir de cette date, PILIQI refuse toute opération commerciale réelle (règle).
2. Les documents émis depuis la date d'entrée, quand elle est saisie en retard, sont listés pour vérification, comme en D3.
3. Sortie : datée ; à partir de cette date, les ventes reprennent, avec les autres gardes (régime de TVA exigé dans un territoire de la TVA).
4. La page d'inscription garde son texte ; l'interrupteur de 106 garde son aspect et ouvre N3.10, qui demande la date.
5. Règles : à compléter dans `societe-et-etablissements.md` (« Société et établissements », assujetti unique).

**Sources**

- BOI-TVA-AU-10-30 (résumé lu le 09/12/2026 : option au plus tard le 31 octobre, effet au 1er janvier, accord de chaque membre).
- CIBS L. 234-2 (cahier/4 · S14) ; ancien CGI 256 C, texte non lu.
- La durée minimale de l'option (trois ans selon des sources privées) n'est pas confirmée.

**État.** Décision prise le 09/12/2026 (étude de complétude du module 3). Règle à compléter. Maquette à mettre à jour (N3.10). À faire confirmer : la durée de l'option ; les dates possibles d'une sortie. Réponse d'un professionnel : en attente.
```

### Texte de D9

```markdown
## D9 · Échéance de la CA3 : la date de la société, jamais un jour fixe

**Question.** Quelle date limite de dépôt de la CA3 PILIQI montre-t-il et rappelle-t-il ?

**Décision de Claude : jamais un jour fixe pour tous ; la société saisit le jour que lui donne son espace professionnel, et PILIQI dit toujours de le vérifier.**

**Pourquoi**

- Le calendrier fiscal donne une fenêtre, qui change chaque mois, et renvoie à « la date figurant dans votre espace professionnel ».
- « Échéance le 21 du mois » (maquette, écran 100) n'a pas de source.

**Ce que PILIQI fait**

1. Avec le rythme, la société saisit, si elle le veut, son jour habituel de dépôt, lu dans son espace professionnel sur impots.gouv.fr.
2. Les rappels et la page TVA disent « vers le JJ » avec la bulle « La date exacte change selon les mois : vérifiez-la dans votre espace professionnel sur impots.gouv.fr. »
3. Sans jour saisi, ils disent « à la date de votre espace professionnel sur impots.gouv.fr », sans jour.
4. Règles : à compléter dans `charges-et-tva.md` (« Déclaration de TVA (CA3) »).

**Sources**

- impots.gouv.fr, calendrier fiscal : « Entre les 15 et 24 avril 2026, dépôt et paiement de la déclaration mensuelle ou trimestrielle de TVA à la date figurant dans votre espace professionnel » ; mai 2026, entre le 15 et le 26 ; novembre 2026, entre le 16 et le 24 (pages lues en résumé le 09/12/2026).

**État.** Décision prise le 09/12/2026 (étude de complétude du module 3). Règle à compléter. Maquette à mettre à jour (F3.15, E3.10, E3.13, N3.2). Réponse d'un professionnel : en attente (sans question de droit).
```

### Complément de cahier/4 · D3 (à ajouter à l'entrée existante)

- **Ce sur quoi repose la décision, à compléter par :**
  - « Loi n° 2025-1044 du 03/11/2025, art. 1 : supprime la réforme du seuil unique de 25 000 € et garde les seuils actuels (actualité du BOFiP du 01/07/2026 et résumés officiels, lus le 09/12/2026 ; texte non lu). »
  - « BOI-TVA-DECLA-40-10-10, publié le 01/07/2026 : 85 000 € et 93 500 €, 37 500 € et 41 250 € (§ 140, 220, 230) ; cessation à la date du dépassement (§ 130) ; proratisation l'année de création, non exigée des entreprises saisonnières ou intermittentes (§ 285) ; exemple d'un début le 12 juin, 203 jours, plafonds de 52 001 € et 22 942 € arrondis à l'euro (§ 290), PILIQI arrondissant au centime. »
- **Ce que PILIQI fait, à compléter par :** « Les cases datées de la franchise deviennent quatre déclarations datées (certification, dépassement de l'année en cours, année finie au-delà du plafond de l'année précédente, profession) ; voir D3 et D4 de l'étude du module 3. »
- **État, à compléter par :** « Complétée le 09/12/2026 (étude de complétude du module 3). »

### Complément de cahier/4 · D7 (à ajouter à l'entrée existante)

- **Ce que PILIQI fait, point 2, à compléter par :** « Chaque motif porte sa mention, sa date de début et, le cas échéant, de fin. La société déclare un motif à une date d'effet et le retire à une date qui n'est jamais avant le dernier document qui le porte ; elle peut le redéclarer ensuite. Le régime « activité exonérée » ne se choisit qu'avec au moins un motif déclaré. »
- **Ce sur quoi repose la décision, à compléter par :** « Les quatre motifs à ajouter ont leurs anciens articles sûrs : formation professionnelle continue (CGI 261, 4, 4°, a), organismes sans but lucratif (261, 7, 1°), assurance (261 C, 2°), opérations bancaires et financières (261 C, 1°). Leurs articles du CIBS ne sont pas confirmés : les tables de concordance sont sur Légifrance, qui refuse la lecture (09/12/2026). Ils s'ajoutent au référentiel quand ils sont relus. »
- **État, à compléter par :** « Complétée le 09/12/2026 (étude de complétude du module 3). »

### Complément de cahier/4 · S16 (à ajouter à l'entrée existante)

- **Ce que PILIQI fait, nouveau point après le point 3 :** « Une société au réel normal mensuel dont le chiffre d'affaires de l'année précédente n'excède pas 1 000 000 € peut revenir au trimestriel sur simple demande à son service des impôts : PILIQI l'enregistre avec l'origine `retour_au_trimestriel`, au premier jour d'un trimestre civil, ou à la date fixée par le service. Au 1er janvier, quand les ventes que PILIQI voit de l'année précédente restent sous 1 000 000 €, l'« À faire » le dit, « Pour information », à la société au mensuel. »
- **Ce sur quoi repose la décision, à compléter par :** « Actualité d'impots.gouv.fr du 22/09/2026, lue le 09/12/2026 : « pourront changer de périodicité déclarative sur simple demande adressée à leur service des impôts gestionnaire » ; « En l'absence de déclaration annuelle, le régime réel normal trimestriel sera appliqué d'office », que la bulle du rythme reprend sans que PILIQI choisisse à la place de la société ; fréquences de l'e-reporting confirmées (trimestriel : transactions et paiements une fois par mois ; mensuel : transactions par décade, paiements une fois par mois). »
- **État, à compléter par :** « Complétée le 09/12/2026 (étude de complétude du module 3). »

### Lignes du tableau récapitulatif

```markdown
| D1 | Dates d'effet des réglages fiscaux datés | Chaque réglage prend la date que la loi lui donne, contrôlée selon son origine ; aucune date choisie ne touche un document émis ni une période déclarée ; les faits légaux datés en arrière font lister les documents émis depuis | `tva-exigible-et-regimes.md`, `territoires-et-ventes-hors-de-france.md` | Décision prise le 09/12/2026 ; règles et maquette à mettre à jour ; réponse en attente |
| D2 | Corriger une saisie erronée d'un réglage daté | Ligne d'annulation avec motif, tant qu'aucun document ni aucune déclaration n'a lu la ligne ; sinon un nouveau réglage daté | `tva-exigible-et-regimes.md` | Décision prise le 09/12/2026 ; maquette à mettre à jour ; sans question de droit |
| D3 | Franchise perdue à une date passée | Deux déclarations (année en cours : date du dépassement ; année précédente : 1er janvier) ; documents émis depuis listés, jamais recalculés | `societe-et-etablissements.md` | Décision prise le 09/12/2026 ; règle à corriger ; réponse en attente |
| D4 | Option pour la TVA en franchise, retour à la franchise | Effet le premier jour du mois de la déclaration, engagement jusqu'au 31 décembre de l'année qui suit, retour après dénonciation ; retour après une perte quand l'année précédente est sous les plafonds | `societe-et-etablissements.md` | Décision prise le 09/12/2026 ; règles et maquette à mettre à jour ; réponse en attente |
| D5 | Date de fin de l'exercice en cours | Gardée pour le premier exercice et l'exercice ouvert en 2026 ; régime et rythme choisis dès janvier 2027, première CA3 après la clôture | `caisse-et-clotures.md`, `tva-exigible-et-regimes.md` | Décision prise le 09/12/2026 ; règles et maquette à mettre à jour ; réponse en attente |
| D6 | Versions des règles fiscales | Changements datés avec leurs textes ; application d'elle-même à la date ; version programmée annulable avant sa date ; loi rétroactive sans recalcul, documents listés | `developpement.md` ou `outillage.md`, `ecrans.md` | Décision prise le 09/12/2026 ; règles et maquette à mettre à jour ; réponse en attente |
| D7 | Seuils et montants légaux | Liste datée du site, lue au jour ou à l'année, jamais en dur | `developpement.md`, `cahier/2` | Décision prise le 09/12/2026 ; à compléter ; réponse en attente |
| D8 | Assujetti unique daté | Entrée au 1er janvier et sortie datées, en ajout seul, au lieu d'une case | `societe-et-etablissements.md` | Décision prise le 09/12/2026 ; règle et maquette à mettre à jour ; réponse en attente |
| D9 | Échéance de la CA3 | Jour habituel saisi par la société, toujours « à vérifier dans l'espace professionnel » ; jamais un jour fixe | `charges-et-tva.md` | Décision prise le 09/12/2026 ; règle et maquette à mettre à jour ; sans question de droit |
```

## 5. Questions pour l'éditeur

Neuf choix de produit. Le droit et la technique sont tranchés en section 4. Chaque question nomme l'écran qu'elle change ; l'option a est mon choix par défaut, qui s'applique si l'éditeur ne répond pas autrement.

### Q3.1 · Le cabinet lié propose-t-il un changement de réglage fiscal ?

**Écran changé.** Le dossier d'un client lié dans l'espace du cabinet ; 106 (E3.1) et l'« À faire » de la société (E3.8).

**Le contexte.**
- Le cabinet lié et l'expert-comptable déclaré lisent les réglages fiscaux communs de la société, jamais ne les changent : « il n'accorde jamais au cabinet […] les réglages de la société » (`cabinets.md`).
- C'est souvent le comptable qui conseille l'option pour les débits, le passage au mensuel ou la sortie de la franchise.

**Les options.**
- **a. Recommandée : pas de geste nouveau.** Le cabinet écrit dans le fil du dossier (module 15) ; le propriétaire ou l'administrateur autorisé enregistre le changement dans 106.
  - Conséquences : rien à dessiner ; aucune table nouvelle ; la règle reste entière.
- **b. Le cabinet propose un réglage daté** depuis le dossier ; la proposition, avec ses valeurs, s'affiche dans l'« À faire » du propriétaire, qui l'accepte (le geste d'enregistrement normal, avec sa confirmation) ou la refuse.
  - Conséquences : une table de propositions, deux gestes, une carte de l'« À faire », une fenêtre du cabinet ; la règle `cabinets.md` s'écrit avec cette exception.

### Q3.2 · Quelle confirmation pour enregistrer un réglage fiscal ?

**Écran changé.** N3.1 à N3.8 et N3.10 (pied de chaque fenêtre).

**Le contexte.**
- Un changement de régime, de rythme ou d'option change la TVA de toutes les ventes à venir.
- Les gestes lourds de la société redemandent déjà le mot de passe (fermer ou rouvrir un établissement, « Je vends moi-même ici ») ; l'accord sur une CA3 demande la double authentification (`charges-et-tva.md`).
- L'étude du module 2 propose une fenêtre commune « Confirmez avec la double authentification » (son N14) et, en sa Q1, la double authentification obligatoire pour le propriétaire et les administrateurs.

**Les options.**
- **a. Recommandée : la double authentification quand le compte l'a, sinon le mot de passe.**
  - Conséquences : la fenêtre N14 de la partie 2 se réutilise ; si la Q1 de la partie 2 reçoit sa réponse a, c'est toujours la double authentification.
- **b. Le mot de passe seul**, comme pour fermer un établissement.
  - Conséquences : plus simple ; moins de protection pour un réglage qui touche toute la société.
- **c. Aucune confirmation**, comme dans la maquette.

### Q3.3 · Joindre la lettre du service des impôts à une option ?

**Écran changé.** N3.1, N3.2, N3.3, N3.6, N3.10 (champ « Pièce ») et N3.7 (lien vers la pièce).

**Le contexte.**
- Une option se prouve par la demande faite au service des impôts ou par sa réponse ; un contrôle fiscal peut la demander.
- Les fichiers reçus se gardent dix ans et passent par l'antivirus (`emails-audit-fichiers.md`).

**Les options.**
- **a. Recommandée : pièce facultative**, jointe au réglage daté, lisible dans l'historique par qui voit les réglages.
  - Conséquences : un champ de plus ; la colonne `piece_id` (M38).
- **b. Pièce obligatoire pour une option et pour une date fixée par l'administration.**
  - Conséquences : une société qui n'a pas encore la réponse du service des impôts ne peut rien enregistrer.
- **c. Aucune pièce.**

### Q3.4 · Le cabinet lié et l'expert-comptable déclaré sont-ils prévenus d'un changement ?

**Écran changé.** Le dossier du client et l'« À faire » de l'espace du cabinet ; le fil du dossier.

**Le contexte.**
- Le cabinet lit déjà les réglages fiscaux communs de chaque client lié (`isolation-et-lectures.md`) : le prévenir ne révèle rien de plus.
- Un changement de régime change la CA3 qu'il prépare.

**Les options.**
- **a. Recommandée : oui**, par un message automatique dans le fil du dossier (« Régime de TVA : réel normal, mensuel, à partir du 01/04/2027, enregistré par <nom> le JJ/MM/AAAA ») et une entrée « Pour information » de l'« À faire » du cabinet, pour les membres de l'équipe du dossier qui préparent la TVA, et pour l'expert-comptable déclaré.
  - Conséquences : un message type et une entrée d'« À faire » ; aucune table nouvelle.
- **b. Non** : le cabinet le voit à sa prochaine lecture des réglages.

### Q3.5 · Qui ouvre « Veille et mises à jour » dans l'espace de la société ?

**Écran changé.** N3.9 et le bas du menu de l'espace de la société (E3.5).

**Le contexte.**
- La version des règles s'affiche en bas du menu de l'espace de la société, avec un lien vers la veille (`ecrans.md`).
- La veille ne dit que des règles publiques ; mais montrer à un administrateur d'une sélection d'établissements les règles de Saint-Martin révélerait un établissement qu'il ne voit pas.

**Les options.**
- **a. Recommandée : tout compte qui ouvre l'espace de la société**, la veille ne montrant que les règles des territoires des établissements de sa portée, et celles du régime de TVA à qui voit les réglages fiscaux.
- **b. Le propriétaire et les administrateurs de tous les établissements seulement**, les autres n'ayant ni le lien ni la page ; la version reste affichée en bas du menu, sans lien.

### Q3.6 · Annoncer une version des règles avant sa date ?

**Écran changé.** L'« À faire » de l'espace de la société (E3.8), N3.9.

**Le contexte.**
- Une loi de finances publiée fin décembre change des taux ou des seuils au 1er janvier.
- Le tableau de bord classe ses entrées en « Urgent », « En attente » et « Pour information » (`tableau-de-bord.md`).

**Les options.**
- **a. Recommandée : une entrée « Pour information » trente jours avant la date d'effet**, ou dès la publication si elle est plus proche, pour le propriétaire et qui gère les réglages fiscaux, seulement quand un changement touche la société (son territoire, son régime, ses motifs) : « Le 01/01/2028, les règles fiscales 2028.1 changent le taux de … Voir ce qui change. »
- **b. Seulement la page de la veille**, sans entrée d'« À faire ».

### Q3.7 · Le régime d'imposition des bénéfices dans les réglages fiscaux ?

**Écran changé.** 106 (E3.1), 100 (E3.2), N3.7.

**Le contexte.**
- Pour un micro-entrepreneur, PILIQI doit produire son livre des recettes et son registre des achats (`emails-audit-fichiers.md`) ; le répertoire Sirene ne dit pas si une entreprise individuelle est au régime micro.
- L'écran 100 affiche « Régime IS », qu'aucune règle ne décide. Le cabinet règle de son côté le régime des bénéfices de ses dossiers (module 16).

**Les options.**
- **a. Recommandée : une seule case datée « Micro-entrepreneur »**, proposée à une entreprise individuelle, qui ouvre le livre des recettes et le registre des achats.
  - Conséquences : la table `regimes_benefices_societe` réduite à cette case (M48) ; « Régime IS » disparaît de 100.
- **b. Le régime complet, daté** : micro-entrepreneur, réel simplifié ou réel normal, à l'impôt sur le revenu ou à l'impôt sur les sociétés.
  - Conséquences : une donnée de plus à tenir à jour, qui ne sert aujourd'hui qu'au livre des recettes et à l'affichage.
- **c. Rien** : le livre des recettes se propose à toute entreprise individuelle, qui choisit de le télécharger.

### Q3.8 · Comment une nouvelle version des règles entre-t-elle dans PILIQI ?

**Écran changé.** Aucun écran de société ; un écran de l'éditeur seulement avec l'option b.

**Le contexte.**
- Une version change des taux, des seuils et des motifs (D6) ; une erreur touche toutes les sociétés.
- 220 parle d'une « équipe de veille », que rien ne décide.

**Les options.**
- **a. Recommandée : par une livraison du code.** Chaque version est une migration de données, avec ses tests, relue, passée par la CI, puis validée par l'éditeur avant d'être mise en ligne ; `validee_par_editeur_le` le garde.
  - Conséquences : aucun écran à dessiner ; une version suit le circuit de tout le code.
- **b. Par un écran de l'éditeur**, qui saisit une version et ses changements, avec une relecture à deux.
  - Conséquences : un écran nouveau (N3.12, à dessiner seulement dans ce cas) ; plus rapide, mais une saisie sans tests.

### Q3.9 · Le taux de TVA d'une fiche dans une société sans TVA ?

**Écran changé.** 070, 071 et les formulaires de modification d'un produit et d'un service ; le cadre « Essai » de 026 et 064 (E3.6) ; l'« À faire » de la société (E3.8).

**Le contexte.**
- En franchise en base, au remboursement forfaitaire agricole et en activité exonérée, « aucune TVA ne s'affiche » (`tva-exigible-et-regimes.md`) ; la vente en franchise se fait « à 0 % au même prix TTC » (`prix-et-tva.md`).
- Quand la franchise cesse, la vente se refait « avec sa TVA » (`societe-et-etablissements.md`), et une ligne de produit prend « le taux de sa fiche » (`prix-et-tva.md`).
- Aucune règle ne dit si la fiche d'une société sans TVA garde un taux, lequel, ni ce qui se passe quand le régime change.

**Les options.**
- **a. Recommandée : le champ du taux se cache ; la fiche garde, sans le montrer, le taux par défaut du territoire** (20 %, ou 8,5 % en Guadeloupe, en Martinique et à La Réunion). Au passage à un régime avec TVA, le champ revient, et l'« À faire » de la société dit « Vérifiez le taux de TVA de vos produits et services : ils ont reçu le taux par défaut. », avec « Voir » vers la liste des fiches.
  - Conséquences : la première vente après la franchise ne se bloque pas ; un taux réduit oublié se corrige sur la fiche avant la vente suivante.
- **b. Le champ se cache et la fiche n'a pas de taux** ; au passage à un régime avec TVA, chaque fiche se bloque à la vente jusqu'au choix de son taux.
  - Conséquences : aucun taux faux, mais la vente qui dépasse le plafond attend que chaque fiche vendue ait son taux.

## 6. Écrans nouveaux à dessiner, analyse des écrans existants et défauts à proposer

Les écrans nouveaux suivent le style des images acceptées des modules 1 et 2 : fenêtres au milieu de l'écran (960 px au plus), cartes à icône, chiffres et états mis en avant (puces « En vigueur », « À venir », « Annulée », « À faire »), filtres en pastilles, menu « ⋯ », peu de texte, explications dans les bulles « i », vert dans l'espace de la société, indigo dans le panneau d'un établissement. Les messages entre guillemets entrent au catalogue. Un geste qui ne change que l'affichage n'appelle pas le serveur. Les écrans existants ne se redessinent pas (décision de l'éditeur du 09/12/2026) : la fin de cette partie les analyse un par un, puis liste à part les défauts à proposer à l'éditeur.

Accès commun aux fenêtres N3.1 à N3.8 et N3.10 : le propriétaire et l'administrateur autorisé « Paramètres de la société » (qui a l'accès à tous les établissements) ; jamais un responsable, un administrateur d'une sélection d'établissements, un vendeur, un observateur, un compte du cabinet ni l'expert-comptable déclaré ; jamais dans une société suspendue, résiliée ou révoquée ; permis avant la validation de la société, qui se configure. Chaque bouton suit la garde de son geste. Pied de chaque fenêtre qui enregistre : la confirmation de Q3.2, puis le jeton de la demande.

### N3.1 · « Régime de TVA » (module 3, fenêtre)

- **Accès.** « Changer » à côté du régime dans 106 ; la carte d'étape de V1 ; N3.5 après un dépassement (date et origine remplies). Absente quand la société n'a aucun établissement dans un territoire de la TVA.
- **Titre.** « Régime de TVA ».
- **Contenu.**
  - Cinq cartes à choisir, chacune avec son icône, une ligne et sa bulle « i » : « Réel normal » (« Vous facturez la TVA et la déclarez chaque mois ou chaque trimestre. ») ; « Franchise en base » (« Vous ne facturez pas de TVA, sous des plafonds de ventes. ») ; « Régime simplifié agricole » (« Exploitant agricole : une déclaration par an et des acomptes. ») ; « Remboursement forfaitaire agricole » (« Exploitant agricole sous 46 000 € de recettes : pas de TVA sur vos ventes. ») ; « Activité exonérée » (« Toutes vos ventes sont exonérées : aucune TVA, chaque ligne avec son motif. »).
  - Réel normal : « Rythme de la CA3 », deux pastilles « Mensuel » et « Trimestriel », aucune choisie d'avance ; bulle : « Trimestriel tant que votre chiffre d'affaires ne dépasse pas 1 000 000 € l'année dernière et 1 100 000 € cette année ; mensuel au-delà, ou sur option. Sans démarche, le service des impôts applique le trimestriel. »
  - « Date d'effet », avec la date proposée selon l'origine, et « Pourquoi ce changement ? » : « Premier choix », « J'ai opté pour payer la TVA », « J'ai dépassé un plafond de la franchise », « Date fixée par le service des impôts » (D1, D4).
  - Franchise en base : la case obligatoire « Je certifie que mes ventes de l'année dernière et de cette année, faites dans PILIQI et ailleurs, sont sous les plafonds de la franchise. » ; « Avocat, auteur ou artiste-interprète ? » qui ouvre N3.5 ; la mention de ses ventes : « TVA non applicable, article L. 233-3 du CIBS ».
  - Remboursement forfaitaire agricole : l'avertissement de la règle (L. 255-16), en alerte orange.
  - Activité exonérée sans motif déclaré : « Déclarez d'abord au moins un motif d'exonération. » et le bouton « Motifs d'exonération » (N3.4) ; avec un motif, la bulle des achats de services à l'étranger (règle).
  - « Pièce » (selon Q3.3).
- **Boutons.** « Enregistrer » (`societe.regime_tva.changer`) ; « Annuler » (affichage seul).
- **États.** Refus de D1 et de D4 sous le champ de la date ; ligne « À venir » existante : « Un changement est déjà prévu le JJ/MM/AAAA : corrigez-le dans l'historique. » avec le lien vers N3.7.

### N3.2 · « Rythme de la CA3 » (module 3, fenêtre)

- **Accès.** « Changer » à côté du rythme dans 106, au réel normal ; la carte de l'« À faire » du seuil franchi (origine et mois remplis).
- **Contenu.** Pastilles « Mensuel » et « Trimestriel » ; « Pourquoi ce changement ? » : « Option pour la déclaration mensuelle », « Seuil dépassé en <mois> » (passage d'office), « Retour au trimestriel », « Date fixée par le service des impôts » ; « Date d'effet » ; « Jour habituel de dépôt » (facultatif, D9), bulle : « La date exacte change selon les mois : vérifiez-la dans votre espace professionnel sur impots.gouv.fr. » ; puce de l'e-reporting qui suit le choix : « Transactions par décade, paiements chaque mois » ou « Transactions et paiements chaque mois ».
- **Boutons.** « Enregistrer » (`societe.rythme_ca3.changer`, ou `societe.rythme_ca3.passer_au_mensuel` depuis l'« À faire ») ; « Annuler ».

### N3.3 · « Option pour les débits » (module 3, fenêtre)

- **Accès.** L'interrupteur de 106, qui ouvre la fenêtre au lieu d'écrire sur place ; au réel normal et au régime simplifié agricole seulement.
- **Contenu.** Une ligne : « Pour vos prestations de services, la TVA sera due à la facture, et non plus à l'encaissement. » ; la mention imprimée : « Option pour le paiement de la taxe d'après les débits » ; « Date d'effet » (le premier jour du mois qui suit, proposé) ; « Date fixée par le service des impôts » ; bulle : « L'option vaut pour tous les services de tous vos établissements. »
- **Boutons.** « Opter » ou « Renoncer à l'option » (`societe.option_debits.changer`) ; « Annuler ».

### N3.4 · « Motifs d'exonération » (module 3, fenêtre)

- **Accès.** Lien « Motifs d'exonération » de 106 ; N3.1 (activité exonérée) ; l'avertissement du code d'activité (module 2, « Déclarez son motif dans les paramètres fiscaux. »).
- **Contenu.**
  - « Vos motifs » : une carte par motif déclaré, avec sa mention (« Exonération de TVA, article L. 213-98 du CIBS »), « Depuis le JJ/MM/AAAA », et « Retirer » dans le menu « ⋯ ».
  - « Ajouter un motif » : les motifs du référentiel en vigueur, chacun avec sa bulle (qui y a droit), et « Date d'effet ».
  - Puce « Société mixte » au réel normal ou au régime simplifié agricole avec un motif : « Vos achats seront déduits selon un prorata. » et, pour qui voit la TVA de la société, le lien vers la page TVA (module 10).
- **Boutons.** « Déclarer » (`societe.motif_exoneration.declarer`) ; « Retirer » (`societe.motif_exoneration.retirer`) ; « Fermer ».
- **États.** Refus du retrait : « Ce motif est sur des documents émis jusqu'au JJ/MM/AAAA : retirez-le à partir du lendemain. » ; dernier motif d'une société en activité exonérée : « Votre régime demande au moins un motif : changez d'abord de régime. »

### N3.5 · « Franchise en base » (module 3, page de l'espace de la société)

- **Accès.** Lien de 106 ; menu « ⋯ » de la page TVA. Ouverte au propriétaire et à l'administrateur de tous les établissements (qui voient la TVA de la société) ; l'expert-comptable déclaré la lit. Jamais dans un établissement.
- **Contenu.**
  - Deux cartes à jauge, chiffres en grand : « Toutes vos ventes » et « Vos services », chacune avec « Cette année : 31 240,00 € sur 93 500,00 € » et « L'année dernière : 28 900,00 € sur 85 000,00 € » ; l'année du début, le plafond proratisé avec la puce « Proratisé : 184 jours » ; pour un avocat, un auteur ou un artiste-interprète, les plafonds de L. 233-10.
  - Bulle « i » de chaque carte : ce qui compte (restauration sur place et hébergement avec les biens ; exports et livraisons dans l'Union compris ; services à un professionnel établi hors de France exclus ; débours, taxe de séjour, dépôts exclus) et « PILIQI ne voit pas vos ventes faites ailleurs. »
  - « Vos déclarations » : certifications, dépassements, profession, avec leur date et leur auteur.
- **Boutons.** « Certifier mes ventes faites ailleurs » (`societe.franchise.certifier`) ; « Signaler un dépassement » (`societe.franchise.signaler_depassement`, deux choix, D3) ; « Ma profession » (`societe.franchise.profession`).
- **États.** Société en franchise ; franchise finie (bandeau « La franchise a pris fin le JJ/MM/AAAA. » et « Choisir le régime de TVA », N3.1) ; société jamais en franchise (« Votre société n'est pas en franchise en base. », avec l'historique seul) ; aucun établissement dans un territoire de la TVA (« Vos établissements sont hors des territoires de la TVA : la franchise ne vous concerne pas. »).

### N3.6 · « TGCA de Saint-Martin » (module 3, fenêtre)

- **Accès.** Lien de 106, seulement quand la société a un établissement de Saint-Martin ; la carte d'étape et les « À faire » du numéro (règle).
- **Contenu.** Trois lignes, chacune avec sa valeur, « Depuis le JJ/MM/AAAA » et « Changer » : « Numéro d'identification TGCA » ; « Exigibilité » (« À l'encaissement » ou « D'après les débits, sur option, à partir du premier jour du mois qui suit ») ; « État de la TGCA » (« Mensuel » ou « Trimestriel », bulle : « Permis quand la TGCA de l'année est inférieure à 2 000 €. »).
- **Boutons.** « Enregistrer » de chaque ligne (`societe.tgca.numero`, `societe.tgca.exigibilite`, `societe.tgca.rythme`) ; « Fermer ».

### N3.7 · « Historique des réglages fiscaux » et « Corriger une saisie » (module 3, page et fenêtre)

- **Accès.** Lien « Historique » de 106 ; lu par qui ouvre 106, l'expert-comptable déclaré compris.
- **Contenu.** Filtres en pastilles (« Tout », « Régime », « Rythme », « Débits », « Motifs », « Franchise », « TGCA », « Exercice », « Assujetti unique »), affichage seul ; une frise par réglage : valeur, « Depuis le JJ/MM/AAAA », puce « En vigueur », « À venir » ou « Annulée », origine, « Enregistré le JJ/MM/AAAA par <nom> », pièce (Q3.3), motif d'une annulation.
- **Boutons.** « Corriger » dans le menu « ⋯ » d'une ligne qui peut l'être (D2), qui ouvre la fenêtre : la ligne rappelée, « Motif » obligatoire, « Annuler cette saisie » (`societe.reglage_fiscal.annuler`), « Fermer ».
- **États.** Refus de D2 ; aucune ligne : « Aucun réglage fiscal enregistré pour l'instant. »

### N3.8 · « Fin de l'exercice en cours » (module 3, fenêtre)

- **Accès.** 106, sous le mois de fin d'exercice ; l'« À faire » de D5 ; la liste d'étapes du propriétaire avant la première vente.
- **Contenu.** « Votre exercice en cours finit le » et la date proposée ; pour l'exercice ouvert en 2026 et clos en 2027, après enregistrement, le message des quatre dates de la règle (« Fin du régime simplifié ») ; pour un premier exercice, l'avertissement de D5.
- **Boutons.** « Confirmer » (`societe.fin_exercice_en_cours.fixer`) ; « Annuler ».

### N3.9 · « Veille et mises à jour » de l'espace de la société (module 3, page ; S106)

- **Accès.** Le lien de la version des règles en bas du menu de l'espace de la société (E3.5), pour les comptes que fixe Q3.5.
- **En-tête.** Puce « Règles fiscales 2027.1 · en vigueur depuis le 01/01/2027 ».
- **Contenu.**
  - Carte « À venir » (s'il y en a) : la version programmée, sa date d'effet, ses changements qui touchent la société, chacun avec son ancienne et sa nouvelle valeur.
  - Carte « Ce qui vaut pour votre société » : les taux des territoires des établissements de la portée du compte, les seuils de son régime, ses mentions ; jamais une règle d'un territoire où le compte ne voit aucun établissement ; aucune colonne « Dossiers concernés ».
  - Carte « Journal des versions » : numéro, « Publiée le », « En vigueur le », textes, puce « Annulée » pour une version annulée avant sa date.
  - Bulle « i » : « Chaque changement s'applique de lui-même à sa date. Un document déjà émis ne se recalcule jamais. »
  - Filtres en pastilles par domaine (« TVA », « TGCA », « Seuils », « Mentions »), affichage seul.
- **Boutons.** Aucun qui écrive.

### N3.10 · « Assujetti unique » (module 3, fenêtre)

- **Accès.** L'interrupteur de 106, qui ouvre la fenêtre au lieu d'écrire sur place.
- **Contenu.** « Entrée dans un assujetti unique le » (le 1er janvier proposé) ou « Sortie le » ; la conséquence en alerte : « À partir de cette date, PILIQI refuse toute vente, facture, avoir, encaissement et devis numéroté de la société. » ; « Date fixée par le service des impôts ».
- **Boutons.** « Enregistrer l'entrée » (`societe.assujetti_unique.entrer`) ou « Enregistrer la sortie » (`societe.assujetti_unique.sortir`) ; « Annuler ».

### N3.11 · « Documents à vérifier » (module 3, fenêtre)

- **Accès.** « Voir la liste » des cartes de l'« À faire » de D3, D6 et D8, pour qui voit la TVA de la société.
- **Contenu.** La raison en tête (fin de la franchise le JJ/MM/AAAA ; loi publiée après sa date d'effet ; entrée dans un assujetti unique) ; la liste : numéro, date, établissement, client, montant TTC, chaque ligne menant au document dans son établissement pour qui y a accès ; bulle : « Rien n'a été recalculé. Un avoir et une nouvelle facture corrigent un document, si votre comptable le juge utile. »
- **Boutons.** « C'est vérifié » (`societe.documents_a_verifier.vu`) ; « Fermer ».

### N3.12 · « Versions des règles » de l'éditeur (module 3, seulement si Q3.8 reçoit la réponse b)

- **Accès.** L'espace de l'éditeur seulement.
- **Contenu.** Une version à saisir (numéro, textes, date d'effet) et ses changements ; relecture par une seconde personne avant la mise en ligne ; annulation d'une version programmée.

### Analyse des écrans existants (14 entrées, 43 images et les menus)

Aucun écran existant ne se redessine ni ne change, sauf pour recevoir une fonctionnalité nouvelle (décision de l'éditeur du 09/12/2026). Chacun est analysé ici :
- les deux écrans de la partie 3 selon `PARTIES-ET-ECRANS.md`, 106 et 220, tous deux à l'état (c), « gardés tels quels » ;
- puis chaque écran d'une autre partie qui montre une donnée de la partie 3 (réglages fiscaux, régime de TVA, rythme et échéance de la CA3, taux par territoire, version des règles), trouvé en lisant ses images et le code de la maquette. Pour ces écrans, seule la donnée de la partie 3 est analysée.

Chaque entrée donne le numéro et la route, la partie, un verdict « complet » ou « incomplet » et, pour un écran incomplet, chaque fonctionnalité qui manque (geste, état, mention, règle, exigence légale), avec sa source. Elle s'ajoute en gardant l'aspect de l'écran. Ce qui est faux, et non manquant, est dans la liste « Défauts à proposer à l'éditeur » (F3.1 à F3.15), jamais comme une refonte.

**E3.1 · 106 (ECRANS 055) « Paramètres fiscaux de la société »**

- **Route et partie.** `{"v":"s","t":"fisc"}` ; partie 3 ; image vue par le propriétaire.
- **Verdict.** Incomplet.
- **Ce qui manque.**
  - Dans la liste des régimes : le régime simplifié agricole, le remboursement forfaitaire agricole et l'activité exonérée ; le rythme de la CA3 dans un champ à part, au réel normal seulement, sans valeur par défaut (`societe-et-etablissements.md`, `tva-exigible-et-regimes.md`).
  - Sous le régime, le rythme, l'option pour les débits et l'assujetti unique : « Depuis le JJ/MM/AAAA » et, s'il y en a un, « À venir : … le JJ/MM/AAAA » (`societe-et-etablissements.md` : réglages datés, en ajout seul). Chacun se change par sa fenêtre datée (N3.1, N3.2, N3.3, N3.10), avec la date d'effet que la loi permet (D1).
  - Les liens « Motifs d'exonération » (N3.4, `prix-et-tva.md`), « Franchise en base » (N3.5 : cases datées de la certification et du dépassement, profession de L. 233-10, `societe-et-etablissements.md`), « TGCA de Saint-Martin » (N3.6, seulement pour une société qui a un établissement de Saint-Martin, `territoires-et-ventes-hors-de-france.md`) et « Historique » (N3.7, D2).
  - Pour une société mixte, un lien vers son prorata de déduction, tenu avec les charges (`societe-et-etablissements.md`, `charges-et-tva.md`, « Société mixte »).
  - Sous le mois de fin d'exercice : « Fin de l'exercice en cours : JJ/MM/AAAA » et N3.8 (`tva-exigible-et-regimes.md`, D5) ; une bulle : « Seul un changement légal de la date de clôture, sur procès-verbal, le modifie, par la procédure de l'éditeur. » (`caisse-et-clotures.md`).
  - Deux bulles : celle des achats de services à l'étranger en activité exonérée (`societe-et-etablissements.md`) ; l'avertissement de L. 255-16 au remboursement forfaitaire agricole (`tva-exigible-et-regimes.md`).
  - La case « Micro-entrepreneur », seulement selon Q3.7.
  - Les états, jamais dessinés :
    - société sans établissement dans un territoire de la TVA : « Aucun de vos établissements n'est dans un territoire de la TVA : vous n'avez pas de régime de TVA à choisir. Vos factures portent : TVA non applicable, article L. 211-7 du CIBS. » (`societe-et-etablissements.md`) ;
    - société pas encore validée : « Vos réglages se font dès maintenant ; vos ventes attendent la validation de la société. » (`inscription-et-verification.md`) ;
    - société suspendue, résiliée ou révoquée : lecture seule, aucun « Changer » (`societe-et-etablissements.md`) ;
    - administrateur sans l'autorisation « Paramètres de la société », et expert-comptable déclaré : lecture seule ;
    - responsable, et administrateur d'une sélection d'établissements : « Cette page n'est pas ouverte à votre compte. » (`comptes-et-equipe.md`, `cabinets.md`) ;
    - société dont l'exercice ouvert en 2026 se clôt en 2027 : elle reste au régime simplifié jusqu'à cette clôture, avec le message des quatre dates (`tva-exigible-et-regimes.md`, « Fin du régime simplifié ») ;
    - régime pas encore choisi : la liste vide, avec la carte de l'« À faire » (`societe-et-etablissements.md`).
  - Le pied de chaque fenêtre qui enregistre : la confirmation de Q3.2, puis le jeton de la demande (CLAUDE.md, rappels).
- **Défauts.** F3.1 à F3.5.

**E3.2 · 100 (ECRANS 052) « Identité et paramètres fiscaux »**

- **Route et partie.** `{"v":"soc","t":"id"}` ; partie 1 (`PARTIES-ET-ECRANS.md`, D14). Son cadre « Paramètres fiscaux » montre des données de la partie 3.
- **Verdict.** Incomplet.
- **Ce qui manque.**
  - Le régime dans les mots des cinq régimes, avec « Depuis le JJ/MM/AAAA » (`societe-et-etablissements.md`).
  - Un lien « Modifier » vers 106, seul écran qui change ces réglages, montré seulement à qui peut les changer.
  - La version des règles avec sa date d'effet (« Règles fiscales 2027.4 · en vigueur depuis le JJ/MM/AAAA ») et le lien vers N3.9 (D6, `ecrans.md`). Aujourd'hui, la seule date ne dit pas si c'est celle de la publication ou de l'effet.
  - « IS » ne se garde que si Q3.7 garde le régime des bénéfices ; aucune règle ne le tient aujourd'hui.
- **Défauts.** F3.15.

**E3.3 · 003 (ECRANS 002) « La société » d'un établissement**

- **Route et partie.** `{"v":"m","g":"MTR","t":"societe"}` ; partie 1 ; image vue par un responsable.
- **Verdict.** Incomplet.
- **Ce qui manque.**
  - « Depuis le JJ/MM/AAAA » sous le régime de TVA (`societe-et-etablissements.md`).
  - Dans un établissement d'un territoire de la TVA, l'option pour les débits, dont ses factures impriment la mention (`documents-de-vente.md`).
  - Le numéro d'identification TGCA, dans un établissement de Saint-Martin seulement (`societe-et-etablissements.md`).
  - L'état d'un établissement de Guyane, de Mayotte, de Saint-Barthélemy ou de Saint-Pierre-et-Miquelon : la seule mention « TVA non applicable, article L. 211-7 du CIBS », sans régime (`societe-et-etablissements.md`, cahier/4 · S14).
  - Le type de la société et, à part, le code d'activité de l'établissement, avec son libellé et ses activités cochées (`inscription-et-verification.md` ; ajout de la partie 1).
- **Défauts.** F3.4, F3.6, F3.7, F3.8.

**E3.4 · 220 (ECRANS 078) « Veille et mises à jour » du cabinet**

- **Route et partie.** `{"v":"params"}` ; partie 3 ; vu par les membres du cabinet (image : une expert-comptable associée).
- **Verdict.** Incomplet.
- **Ce qui manque.**
  - Pour chaque version : « Publiée le » et « En vigueur le », avec la puce « À venir » ou « Annulée » (D6).
  - Pour une loi qui rétroagit : la phrase de D6, et le lien vers la liste des documents à vérifier, dans les seuls dossiers où le membre a un rôle (D6, `cabinets.md`).
  - L'annonce d'une version à venir, selon Q3.6.
  - L'état « Aucune version à venir ».
- **Défauts.** F3.9 à F3.13.

**E3.5 · Menus de l'espace de la société et de l'espace du cabinet**

- **Route et partie.** Toutes leurs images (106, 100, 075, 081, 094 côté société ; 220, 112, 118, 217 côté cabinet) ; partie 1 pour les menus, partie 3 pour leur dernière ligne.
- **Verdict.** Incomplet.
- **Ce qui manque.** En bas du menu, la version des règles fiscales (« Règles fiscales 2027.4 »), avec un lien vers « Veille et mises à jour » : N3.9 dans l'espace de la société, pour les comptes que fixe Q3.5 ; 220 dans l'espace du cabinet (`ecrans.md`). Rien dans le panneau d'un établissement. La pastille « Règles à jour · 2027.4 » de la barre noire « Démonstration », en haut des images, n'appartient pas à PILIQI.
- **Défauts.** F3.4.

**E3.6 · Taux proposés sur une fiche : 070 « Nouveau produit », 071 « Nouveau service » et leurs formulaires de modification ; cadre « Essai » de 026 et 064 « Prix de vente »**

- **Route et partie.** `{"v":"m","g":"MTR","t":"produits","x":"new"}` (partie 5) ; `{"v":"m","g":"MTR","t":"services","x":"new"}` (partie 4) ; `{"v":"m","g":"MTR","t":"pprix"}` et `{"v":"m","g":"LYO","t":"pprix"}` (partie 5, D5). La partie 3 n'y fournit que la liste des taux.
- **Verdict.** Incomplet.
- **Ce qui manque.**
  - Les états des autres territoires, jamais dessinés (`prix-et-tva.md`, `territoires-et-ventes-hors-de-france.md`) :
    - établissement de Corse : 20 %, 13 %, 10 %, 5,5 %, 2,1 %, 0,9 % et 0 % ;
    - établissement de Guadeloupe, de Martinique ou de La Réunion : 8,5 %, 2,1 %, 1,75 %, 1,05 % et 0 %, 8,5 % par défaut ;
    - établissement de Saint-Martin : les taux de la TGCA ;
    - établissement de Guyane, de Mayotte, de Saint-Barthélemy ou de Saint-Pierre-et-Miquelon : aucun champ de taux, la mention L. 211-7.
  - Un taux qui change à une date déjà publiée : la puce « 10 % jusqu'au 31/12/AAAA » (`prix-et-tva.md` : « La liste est datée et se met à jour d'elle-même »).
  - 0 % seulement avec son fondement : le taux nul de la liste, ou un motif d'exonération (`prix-et-tva.md`).
  - L'état d'une société sans TVA (franchise en base, remboursement forfaitaire agricole, activité exonérée) : aucun champ de taux, car aucune TVA ne s'affiche (`tva-exigible-et-regimes.md`). Ce que la fiche garde alors : Q3.9.
- **Défauts.** F3.4, F3.14.

**E3.7 · V1 « Premières étapes » (partie 2, image acceptée)**

- **Route et partie.** Tableau de bord de l'espace de la société d'une société qui attend son code ; partie 2.
- **Verdict.** Incomplet.
- **Ce qui manque.**
  - Le geste de la carte « Choisir le régime de TVA de la société » : elle ouvre 106 et N3.1 (`tableau-de-bord.md` : « avec le bouton du geste »).
  - La carte « Saisir le numéro d'identification TGCA de la société », pour une société qui a un établissement de Saint-Martin (`societe-et-etablissements.md`).
  - La carte « Confirmer la date de fin de votre exercice en cours », quand D5 concerne la société (`tva-exigible-et-regimes.md`, D5).
  - L'état d'une société sans établissement dans un territoire de la TVA : pas de carte du régime (`societe-et-etablissements.md`).
- **Défauts.** Aucun : le texte de la carte suit la règle.

**E3.8 · Tableaux de bord : 075 (ECRANS 028) de la société ; 001, 028 et 040 des établissements**

- **Route et partie.** `{"v":"acc"}` (partie 11, D9) ; `{"v":"m","g":"MTR","t":"dash"}`, `{"v":"m","g":"VIN","t":"dash"}`, `{"v":"m","g":"LYO","t":"dash"}` (partie 11).
- **Verdict.** Incomplet.
- **Ce qui manque.**
  - 075 n'a ni « À faire » ni « À surveiller » (`tableau-de-bord.md`) : les cartes de la partie 3 (liste « Messages et « À faire » du module », plus bas) n'y ont pas de place. La partie 11 ajoute ces deux parties ; la partie 3 leur fournit ses cartes.
  - Dans 001, 028 et 040, deux états jamais dessinés : régime de TVA pas encore choisi, avec la carte « Choisir le régime de TVA de la société », dans un établissement d'un territoire de la TVA seulement ; numéro TGCA pas encore saisi, avec sa carte, dans un établissement de Saint-Martin seulement (`societe-et-etablissements.md`).
- **Défauts.** F3.15 (075).

**E3.9 · 025 et 063 « Factures et devis » (paramètres de l'établissement)**

- **Route et partie.** `{"v":"m","g":"MTR","t":"pfact"}`, `{"v":"m","g":"LYO","t":"pfact"}` ; partie 7 (D4).
- **Verdict.** Complet pour la partie 3. L'écran ne montre ni taux ni réglage fiscal : le plan y cite une lecture des taux que l'écran ne fait pas (`pgParamFact`, app-etab2.js, sans taux).
- **Défauts.** Aucun.

**E3.10 · 081 (ECRANS 033) « TVA » de la société, et l'onglet « TVA » des dossiers 118, 130, 150, 164, 178 et 192**

- **Route et partie.** `{"v":"fin","t":"tva"}` (partie 10) ; `{"v":"dos","d":"…","t":"tva"}` (partie 17, D20). Données de la partie 3 : le rythme (« CA3 mensuelle »), l'échéance, les « Règles appliquées » et la version des règles.
- **Verdict.** Incomplet.
- **Ce qui manque.**
  - L'état d'une société sans TVA (franchise en base, remboursement forfaitaire agricole, activité exonérée, aucun établissement dans un territoire de la TVA) : aucune TVA ne s'affiche, ni carte, ni tableau, ni zéro (`tva-exigible-et-regimes.md`).
  - L'état d'une société restée au régime simplifié jusqu'à la clôture de son exercice ouvert en 2026, avec le message des quatre dates (`tva-exigible-et-regimes.md`).
  - L'état « jour de dépôt non saisi » (D9).
  - Dans « Règles appliquées » : le rythme avec « depuis le JJ/MM/AAAA » ; l'option pour les débits, s'il y en a une (`tva-exigible-et-regimes.md`) ; la version des règles avec sa date d'effet (D6).
- **Défauts.** F3.15.

**E3.11 · Onglet « Fiche » des dossiers 112, 124, 136, 143, 157, 171 et 185**

- **Route et partie.** `{"v":"dos","d":"…","t":"fiche"}` ; partie 16 (D17) ; son cadre « Fiscalité ».
- **Verdict.** Incomplet.
- **Ce qui manque.**
  - Pour un dossier lié : le régime de TVA de la société, tel qu'elle le règle, avec « Depuis le JJ/MM/AAAA », son option pour les débits, ses motifs d'exonération et, pour un client qui a un établissement de Saint-Martin, son numéro TGCA. Ces réglages se lisent sur la société, sans copie (`isolation-et-lectures.md`, C8).
  - La date de fin de l'exercice en cours (D5).
- **Défauts.** F3.15.

**E3.12 · 094 (ECRANS 046) « Déclarations » (« Mon cabinet »)**

- **Route et partie.** `{"v":"mc","t":"decl"}` ; partie 17 (D12). Données de la partie 3 : le rythme de la CA3, et le texte « En clair » sur la fin du régime simplifié.
- **Verdict.** Incomplet.
- **Ce qui manque.** L'état d'une société restée au régime simplifié jusqu'à la clôture de son exercice ouvert en 2026. Pour elle, « Depuis le 1er janvier 2027, le régime simplifié de TVA (CA12) n'existe plus » ne suffit pas : elle lit le message des quatre dates (`tva-exigible-et-regimes.md`, « Fin du régime simplifié »). Le texte de l'image est juste pour la société qu'elle montre, dont l'exercice suit l'année civile.
- **Défauts.** Aucun.

**E3.13 · Listes d'échéances et de tâches qui montrent la date de la CA3**

- **Route et partie.**
  - Côté société : 075 « Bonjour » (`{"v":"acc"}`, partie 11), 082 « Trésorerie » (`{"v":"fin","t":"treso"}`, partie 10), 083 « Impôts et taxes » (`{"v":"fin","t":"impots"}`, partie 10), 088 « Vue d'ensemble » (`{"v":"mc","t":"over"}`, partie 15), 098 « SAS Atelier Morel », le dossier vu par le cabinet (`{"v":"mir"}`, partie 15).
  - Côté cabinet : les onglets « Synthèse » 111, 123, 142, 156, 170 et 184 (`{"v":"dos","d":"…","t":"syn"}`, partie 16 ; d'après le code `tSyn`, app-cab.js, et l'image 098, son miroir), 216 « À traiter » (`{"v":"queue"}`, partie 15), 217 « Échéancier » (`{"v":"ech"}`, partie 17).
  - Donnée de la partie 3 : la date de dépôt de la CA3 de chaque société.
- **Verdict.** Incomplet.
- **Ce qui manque.** L'état d'une société sans jour de dépôt saisi : « à la date de votre espace professionnel sur impots.gouv.fr » (D9). L'état d'une société sans TVA, sans ligne de CA3, est déjà dessiné pour l'activité exonérée (135, Dr A. K.).
- **Défauts.** F3.15.
- **Lu, sans donnée de la partie 3 à l'image :** 110 « Bonjour Claire » (`{"v":"home"}`, partie 13). Ses « Échéances à venir » montrent les six premières, aucune CA3 ; si une CA3 y entre, E3.13 et F3.15 s'y appliquent.

**E3.14 · 209 « Cabinet Exemple », tableau de bord du cabinet**

- **Route et partie.** `{"v":"c","t":"dash"}` ; partie 13 (D24). Donnée de la partie 3 : la colonne « Fin d'exercice » de chaque client lié.
- **Verdict.** Complet pour la partie 3. Le mois de fin d'exercice est un réglage fiscal commun que le cabinet lit pour ses clients liés (`isolation-et-lectures.md`).
- **Défauts.** F3.4 (colonne « Magasins »).

### Défauts à proposer à l'éditeur

Ce qui est faux sur un écran existant, et non manquant : une mention fausse, ou une contradiction avec une règle ou une loi. Chaque correction garde l'aspect de l'écran : seuls le texte, la liste ou le comportement en cause changent. Chacune attend l'accord de l'éditeur.

| Repère | Écrans | Ce qui est faux | Source | Proposition |
|---|---|---|---|---|
| F3.1 | 106 ; le résumé du régime dans 100 et 003 ; la fiche d'un client du cabinet (`pgFicheClient`, app-cabr2.js : code seulement, sans image) | La liste « Régime de TVA » offre trois choix, qui mêlent régime et rythme de la CA3 (`REGIMES`, app-real3.js). | `societe-et-etablissements.md` (cinq régimes ; rythme « réglage à part ») ; C1 | La même liste, avec les cinq régimes ; le rythme dans un second champ de même aspect (E3.1). |
| F3.2 | 106 | « En franchise, vos ventes sont à 0 % avec la mention « TVA non applicable, art. 293 B du CGI » » ; « groupe TVA, art. 256 C du CGI ». | cahier/4 · S14 (le CIBS, l'ancien article du CGI entre parenthèses jusqu'au 30/06/2028, puis le CIBS seul) ; `documents-de-vente.md` (texte exact de la mention) ; `societe-et-etablissements.md` (L. 234-2) ; `tva-exigible-et-regimes.md` (« aucune TVA ne s'affiche ») ; [S7] ; C2 | « En franchise, aucune TVA sur vos ventes, qui portent la mention « TVA non applicable, article L. 233-3 du CIBS » (ancien art. 293 B du CGI) » ; « groupe TVA, article L. 234-2 du CIBS (ancien art. 256 C du CGI) » ; le CIBS seul après le 30/06/2028. |
| F3.3 | 106 | « Obligatoire avant toute vente, facture, avoir, encaissement ou devis numéroté ». | `societe-et-etablissements.md` (décision du 08/12/2026) ; C3 | « Exigé avant la première vente d'un établissement en métropole, en Corse, en Guadeloupe, en Martinique ou à La Réunion. » |
| F3.4 | 106 (menu « Magasins » ; « tous vos magasins » ; « l'un de vos magasins ») ; 003, 001, 026, 070 (en-tête « Magasin », menu « Charges du magasin », « Responsable du magasin ») ; 209 (colonne « Magasins ») | Le mot « magasin ». | `societe-et-etablissements.md` (décision du 07/12/2026) ; C4 | « établissement », le reste du texte inchangé. |
| F3.5 | 106 | « Enregistrer » remplace la valeur sur place (`F.socfisc`) ; les interrupteurs de l'option pour les débits et de l'assujetti unique aussi. | `societe-et-etablissements.md` (« il change avec une date d'effet, en ajout seul ») ; `tva-exigible-et-regimes.md` ; D1 | Le bouton garde sa place et son aspect, et ouvre la fenêtre datée de chaque réglage changé (N3.1, N3.2, N3.3, N3.10) : rien ne s'écrit sans date d'effet. |
| F3.6 | 003 | « En lecture seule : seul le propriétaire de la société les change. » | `societe-et-etablissements.md`, `comptes-et-equipe.md` ; C7 | « En lecture seule : le propriétaire de la société, ou un administrateur qu'il y autorise, les change. » |
| F3.7 | 003 | « Type d'activité : Vente au détail et réparation de téléphones », un texte libre. | `inscription-et-verification.md` ; C11 | Le libellé du type (« Entreprise ») ; le code d'activité de l'établissement à part (partie 1). |
| F3.8 | 003 (code `pgLaSociete`, app-etab2.js) | Le régime de TVA s'affiche dans tout établissement, même hors des territoires de la TVA, où il révèle que la société a un établissement dans l'un d'eux. L'image (Montreuil, en métropole) est juste. | `societe-et-etablissements.md` (« un établissement hors des territoires de la TVA n'en parle jamais, ce qui révélerait un autre établissement ») ; CLAUDE.md, « Produit » | Le champ ne s'affiche que dans un établissement d'un territoire de la TVA (E3.3). |
| F3.9 | 220 | L'encadré « Écran proposé par le cahier des charges : il n'existe pas encore dans PILIQI. » | `ecrans.md` (« Veille et mises à jour » existe dans l'espace du cabinet) | Pas d'encadré dans PILIQI : l'écran est un écran du cabinet. |
| F3.10 | 220 | « après validation par l'équipe de veille ». | Aucune règle ne crée d'équipe de veille ; Q3.8 | « après validation par l'éditeur de PILIQI ». |
| F3.11 | 220 | La colonne « Dossiers concernés » nomme des clients (« Lebrun Mobile, Mobile Express, Troc Multimédia », « Maison Ferrand (Fort-de-France) ») à tout membre du cabinet. | `cabinets.md` (« un membre du cabinet seulement dans les dossiers où il a un rôle ») ; C6 | Les seuls dossiers où le membre a un rôle, tous pour le propriétaire du cabinet ; sinon « Aucun de vos dossiers ». |
| F3.12 | 220 | « chaque changement de loi met à jour les calculs […] de tous les dossiers » ; « Ce qui se met à jour tout seul : Les calculs : CA3, TVA sur marge, autoliquidation, IS, acomptes. » | CLAUDE.md, rappels (« rien d'enregistré ne se recalcule ») ; D6 ; C10 | « Chaque changement s'applique de lui-même, à sa date, aux opérations à venir ; rien de ce qui est enregistré ne se recalcule. » |
| F3.13 | 220 | « Taux de Guadeloupe, Martinique et La Réunion : 8,5 % et 2,1 % (CIBS, art. L. 213-151) » : deux taux sur quatre. | `prix-et-tva.md` (8,5 %, 2,1 %, 1,75 %, 1,05 %) ; cahier/4 · S13 ; article non confirmé ici (M13) | « 8,5 %, 2,1 %, 1,75 % et 1,05 % », avec l'article relu au lot qui code la liste. |
| F3.14 | Code de 070, 071, 026 et 064 (`tauxPossibles`, app-etab2.js) | Outre-mer, la liste n'a pas 1,75 % ; en Corse et dans les territoires sans TVA, elle reprend celle de la métropole continentale. Les images, d'établissements de métropole continentale, sont justes. | `prix-et-tva.md` ; `territoires-et-ventes-hors-de-france.md` | La liste datée du territoire de l'établissement (E3.6, M43). |
| F3.15 | 100 (« échéance le 21 du mois ») ; 081 et les onglets 118, 130, 150, 164, 178, 192 (« échéance le mardi 21 décembre 2027 », « Échéance 21/12/2027 ») ; les fiches 112 à 185 (« échéance le 21 du mois », « 21 déc. ») ; les listes d'échéances de E3.13 (075, 082, 083, 088, 098, les synthèses 111 à 184, 217 : « 21 déc. · TVA de novembre (CA3) ») ; 216 (« Préparer la TVA de novembre (échéance 21/12) », app-core.js, ligne 494) | Un jour fixe, donné pour sûr. Or la date limite change chaque mois, dans une fenêtre, et se lit dans l'espace professionnel de la société. | impots.gouv.fr, calendrier fiscal [S9] ; D9 | « vers le 21 », avec la bulle de D9 ; sans jour saisi, « à la date de votre espace professionnel sur impots.gouv.fr ». |

### Messages et « À faire » du module

| Texte | Qui le voit | Où | Jamais | Vient de |
|---|---|---|---|---|
| « Choisissez d'abord le régime de TVA de la société dans ses paramètres fiscaux. » | Propriétaire, administrateur autorisé | Refus de toute opération commerciale réelle d'un établissement d'un territoire de la TVA | Établissement hors de ces territoires | `societe-et-etablissements.md` |
| « Le régime de TVA de la société n'est pas encore choisi : demandez-le au propriétaire. » | Les autres comptes | Idem | Idem | Idem |
| Carte « Choisir le régime de TVA de la société » | Propriétaire, administrateur autorisé | « À faire » de la société, étapes du propriétaire, « À faire » d'un établissement d'un territoire de la TVA | Établissement hors de ces territoires ; société en lecture seule | Idem |
| « Saisissez d'abord le numéro d'identification TGCA de la société dans ses paramètres fiscaux. » et « Le numéro d'identification TGCA de la société n'est pas encore saisi : demandez-le au propriétaire. » ; carte du numéro | Selon le rôle | Établissement de Saint-Martin ; « À faire » de la société, étapes du propriétaire | Tout autre établissement | Idem |
| « La franchise en base de la société a pris fin : la TVA est due dès cette vente. Le propriétaire doit choisir le régime de TVA. » | Tout compte qui vend | Refus de la vente dans un établissement | Aucun montant, aucun autre établissement | Idem |
| « Les ventes de la société ont atteint cette année le plafond de la franchise de l'année précédente. Si l'année finit au-delà, la franchise cessera le 1er janvier : vous choisirez alors votre régime de TVA. » (Pour information) | Propriétaire, administrateur autorisé | « À faire » de la société | Aucun montant ; jamais dans un établissement | Idem (texte à valider) |
| « La franchise en base a pris fin le 01/01/AAAA : les ventes de l'année dernière ont dépassé son plafond. Choisissez le régime de TVA, avec effet à cette date. » (Urgent) | Idem | Idem | Idem | Idem (texte à valider) |
| « Le chiffre d'affaires de la société a dépassé en <mois> le seuil de la déclaration trimestrielle : la TVA se déclare chaque mois dès <mois>. Votre première déclaration mensuelle reprend toutes les opérations depuis le <1er jour du trimestre>. PILIQI ne voit ni vos acquisitions taxables ni vos ventes faites ailleurs. » ; bouton « Passer au mensuel » | Idem | Idem | Aucun montant | `societe-et-etablissements.md`, `tva-exigible-et-regimes.md` (texte à valider) |
| « La TGCA de la société a atteint 2 000 € cette année : l'état trimestriel n'est permis que sous ce montant. » (Pour information) | Propriétaire | Idem | Jamais dans un établissement | `territoires-et-ventes-hors-de-france.md` (texte à valider) |
| « Confirmez la date de fin de votre exercice en cours : elle fixe votre première déclaration de TVA. » | Propriétaire, administrateur autorisé | Idem, jusqu'au 30/11/2027 | — | `tva-exigible-et-regimes.md`, D5 |
| Le message des quatre dates de la fin du régime simplifié | Qui voit la TVA de la société | Page TVA, N3.8 | Établissement | `tva-exigible-et-regimes.md` |
| « Vos achats de services à l'étranger restent soumis à la TVA, que vous déclarez vous-même : PILIQI ne fait pas cette déclaration. » | Qui ouvre 106 | Bulle de N3.1 et de 106 en activité exonérée | — | `societe-et-etablissements.md` |
| L'avertissement de L. 255-16 | Idem | N3.1, remboursement forfaitaire agricole | — | `tva-exigible-et-regimes.md` |
| « <n> documents ont été émis en franchise après la fin de la franchise, le JJ/MM/AAAA. Vérifiez-les avec votre comptable. » ; « Voir la liste », « C'est vérifié » | Qui voit la TVA de la société | « À faire » de la société | Établissement | D3 |
| « La loi du JJ/MM/AAAA a changé <ce qui change> à partir du JJ/MM/AAAA. <n> documents émis avant sa publication portent l'ancienne valeur. Vérifiez-les avec votre comptable. » | Idem | Idem | Idem | D6 |
| « Le JJ/MM/AAAA, les règles fiscales <version> changent <ce qui change>. » (Pour information) | Propriétaire, administrateur autorisé | Idem | Seulement quand la société est touchée | Q3.6 |
| « Vos ventes de l'année dernière sont restées sous 1 000 000 € : vous pouvez demander à revenir à la déclaration trimestrielle. » (Pour information) | Idem | Idem, au 1er janvier, au mensuel | Aucun montant | Complément de cahier/4 · S16 |
| « La société est membre d'un assujetti unique : PILIQI ne permet pas encore ses ventes. » | Tout compte qui vend | Refus de toute opération commerciale réelle | — | `societe-et-etablissements.md`, D8 (texte à valider) |
| Refus de D1, D2, D4, et « Ce réglage vient d'être changé par une autre personne : rechargez la page. » | Qui enregistre | Fenêtres N3.1 à N3.10 | — | D1, D2, D4, M56 |

Aucun e-mail n'est propre au module : les annonces passent par l'« À faire » et, selon Q3.4, par le fil du dossier du cabinet.

## 7. Contradictions

Pour chacune, les deux textes, puis ce que l'étude propose. Le protocole veut qu'une contradiction entre la maquette, le cahier et les règles se soumette à l'éditeur : chaque proposition attend son accord.

**C1 · Trois choix mêlés au rythme, contre cinq régimes et le rythme à part**

- Maquette, `app-real3.js`, ligne 29 : `const REGIMES = [['reel_normal_mensuel', 'Réel normal, déclaration mensuelle (CA3)'], ['reel_normal_trimestriel', 'Réel normal, déclaration trimestrielle (CA3)'], ['franchise_en_base', 'Franchise en base de TVA']];` (écrans 100 et 106).
- `societe-et-etablissements.md` : « réel normal, avec son rythme de CA3, mensuel ou trimestriel, réglage à part […] ; franchise en base […] ; régime simplifié agricole […] ; activité exonérée de TVA […] » et le remboursement forfaitaire agricole ; plan, module 3 : « `regime IN ('reel_normal', 'franchise_en_base', 'simplifie_agricole', 'remboursement_forfaitaire_agricole', 'activite_exoneree')` ».
- Proposition : la règle prime ; F3.1, E3.1 et N3.1.

**C2 · Articles du CGI dans l'aide de 106, contre le CIBS**

- Maquette, `AIDE_DU_REGIME` : « En franchise, vos ventes sont à 0 % avec la mention « TVA non applicable, art. 293 B du CGI » » ; interrupteur : « La société est membre d'un assujetti unique (groupe TVA, art. 256 C du CGI) ».
- `documents-de-vente.md` et cahier/4 · S14 : « franchise « TVA non applicable, article L. 233-3 du CIBS » » ; « Un assujetti unique relève de L. 234-2 » ; cahier/4 · S14, point 3 : « Les aides et messages citent l'article du CIBS suivi de l'ancien article du CGI entre parenthèses jusqu'au 30/06/2028, puis le CIBS seul. » ; `tva-exigible-et-regimes.md` : en franchise, « aucune TVA ne s'affiche ».
- Proposition : le CIBS, suivi de l'ancien article du CGI entre parenthèses jusqu'au 30/06/2028 (cahier/4 · S14) ; F3.2. Et « aucune TVA sur vos ventes » au lieu de « à 0 % » : `prix-et-tva.md` (« vend à 0 % au même prix TTC ») règle le calcul, `tva-exigible-et-regimes.md` règle l'affichage ; les deux règles tiennent ensemble.

**C3 · « Obligatoire avant toute vente », contre un régime exigé seulement dans les territoires de la TVA**

- Maquette, `AIDE_DU_REGIME` : « Obligatoire avant toute vente, facture, avoir, encaissement ou devis numéroté ».
- `societe-et-etablissements.md` : « Il n'est exigé que pour les opérations des établissements d'un territoire de la TVA (décision du 08/12/2026) ».
- Proposition : « Exigé avant la première vente d'un établissement en métropole, en Corse, en Guadeloupe, en Martinique ou à La Réunion. » ; F3.3.

**C4 · « Magasins », contre le vocabulaire**

- Maquette : le menu de 106 dit « Magasins » ; les textes de 003 disent « magasin ».
- `societe-et-etablissements.md` (décision du 07/12/2026) : « PILIQI parle d'établissements, jamais de magasins, partout ».
- Proposition : « établissement » partout ; F3.4.

**C5 · Le journal des événements de « chacun » des établissements, contre l'isolation**

- `societe-et-etablissements.md` : « Chaque changement d'un réglage qui touche la conformité s'inscrit au journal des événements de chacun de ses établissements. »
- CLAUDE.md, « Produit » : « Aucun écran ni aucun message du panneau d'un établissement ne laisse deviner qu'il existe d'autres établissements de la société » ; `societe-et-etablissements.md` : « un établissement hors des territoires de la TVA n'en parle jamais, ce qui révélerait un autre établissement ».
- Un changement du numéro de la TGCA écrit au journal d'un établissement de métropole révèle un établissement de Saint-Martin ; un changement de régime écrit au journal d'un établissement de Guyane révèle un établissement d'un territoire de la TVA. Ce journal suit l'établissement jusque dans ses archives et l'export de réversibilité (`outillage.md`).
- Proposition : « … au journal des événements de chacun des établissements que ce réglage concerne : régime, rythme, option pour les débits, motifs et franchise dans ceux des territoires de la TVA ; TGCA dans ceux de Saint-Martin ; fin d'exercice et assujetti unique dans tous. » (M49).

**C6 · « Dossiers concernés » de la veille du cabinet, contre l'isolation des dossiers**

- Maquette, 220 (ECRANS 078, ouvert à « claire, paul, ines, sarah, marc ») : colonne « Dossiers concernés » (« Lebrun Mobile, Mobile Express, Troc Multimédia », « Maison Ferrand (Fort-de-France) »).
- `cabinets.md` : « un membre du cabinet seulement dans les dossiers où il a un rôle ».
- Proposition : la colonne ne nomme que les dossiers où le membre a un rôle (tous pour le propriétaire du cabinet) ; F3.11.

**C7 · « Seul le propriétaire les change », contre l'administrateur autorisé**

- Maquette, 003 (`pgLaSociete`, app-etab2.js) : « En lecture seule : seul le propriétaire de la société les change. »
- `societe-et-etablissements.md` : messages « pour le propriétaire et l'administrateur qui peut les modifier » ; `comptes-et-equipe.md` : l'autorisation de société « Paramètres de la société » d'un administrateur qui a l'accès à tous les établissements.
- Proposition : « En lecture seule : le propriétaire de la société, ou un administrateur qu'il y autorise, les change. » ; F3.6.

**C8 · Le régime de TVA d'un dossier lié, en double dans le cabinet**

- `cahier/2`, `parametres_fiscaux_dossier` (module 16 du plan) : régime des bénéfices, imposition, `regime_tva`, exigibilité de la TVA…, datés, réglés par le geste `parametres_fiscaux_dossier.regler`.
- `isolation-et-lectures.md` : « L'identité légale et les réglages fiscaux communs n'existent qu'une fois, sur la société. » ; le cabinet lit « les réglages fiscaux communs de chacun » de ses clients liés.
- Pour un client lié, deux régimes de TVA pourraient diverger.
- Proposition, pour le module 16 : un dossier lié lit le régime, le rythme et les options de la société, sans les recopier ; `parametres_fiscaux_dossier` ne garde, pour lui, que ce que la société ne porte pas (régime des bénéfices, selon Q3.7) ; ses propres réglages de TVA ne valent que pour un dossier non lié, ou après la fin du lien.

**C9 · La case « Plafond de la franchise dépassé », contre la loi pour le plafond de l'année précédente**

- `societe-et-etablissements.md` : « il coche de même la case datée « Plafond de la franchise dépassé » dès un dépassement que PILIQI ne voit pas, qui fait cesser la franchise à cette date ».
- cahier/4 · D3 : « CIBS L. 233-3, dernier alinéa (fin au 1er janvier pour un plafond de l'année précédente, à la date du dépassement pour un plafond de l'année en cours) » ; BOI-TVA-DECLA-40-10-10, § 130 [S4] ; la même règle, plus haut : « si l'année finit au-delà, la franchise cesse le 1er janvier suivant ».
- Proposition : deux déclarations datées, selon D3 ; la règle se réécrit ainsi : « il déclare de même, par une déclaration datée, un dépassement que PILIQI ne voit pas : un plafond de l'année en cours dépassé fait cesser la franchise à sa date ; une année finie au-delà du plafond de l'année précédente, au 1er janvier qui suit ».

**C10 · La veille « met à jour les calculs », contre « rien d'enregistré ne se recalcule »**

- Maquette, 220 (`cabVeille`) : « chaque changement de loi met à jour les calculs, les contrôles, les échéances et les explications de tous les dossiers » ; « Ce qui se met à jour tout seul : Les calculs : CA3, TVA sur marge, autoliquidation, IS, acomptes. »
- CLAUDE.md, rappels : « rien d'enregistré ne se recalcule » ; « Une facture émise ne change plus jamais ».
- Proposition : « Chaque changement s'applique de lui-même, à sa date, aux opérations à venir ; rien de ce qui est enregistré ne se recalcule. » ; D6, F3.12.

**C11 · Le type d'activité de 003, contre la règle de la page « La société »**

- Maquette, 003 (`pgLaSociete`) : « Type d'activité » : « Vente au détail et réparation de téléphones » (un texte libre).
- `inscription-et-verification.md` : « La page « La société » d'un établissement montre le libellé du type et, à part, le code d'activité de l'établissement lu au répertoire Sirene, avec son libellé, et ses activités cochées. »
- Proposition : la règle prime ; la correction relève du module 1 ; F3.7, E3.3.

**C12 · Le plan dit « aucune lecture hors portée », mais le module montre des cumuls de toute la société**

- Plan, module 3 : « **Lectures** : aucune hors portée. » ; le même module : « l'écran dit quand les seuils de LP-20 (1 000 000 € et 1 100 000 € HT) sont franchis ».
- `isolation-et-lectures.md` : les cumuls de la franchise et le chiffre d'affaires des seuils de la CA3 sont des lectures permises hors de l'établissement, nommées une à une.
- Proposition : le module 3 liste LP-20 et LP-62 dans ses lectures (« À faire » des seuils, N3.5) ; sinon N3.5 et les cartes des seuils passent au module 10.

## 8. Sources lues

Toutes lues ou cherchées le 09/12/2026. Légifrance a refusé la lecture (403) de la page demandée [S14] : aucun article du CIBS n'a pu être lu dans son texte ; les articles cités viennent des règles, de `cahier/4` ou du BOFiP. Chaque source dit si son texte a été ouvert (« lue ») ou seulement connue par le résumé d'un moteur de recherche (« résumé »). Aucune donnée de personne ni de société réelle n'a servi aux recherches.

- **[S1] impots.gouv.fr, « Les régimes d'imposition à la TVA »**, page modifiée le 21/05/2026 : https://impots.gouv.fr/professionnel/les-regimes-dimposition-la-tva — lue. Utilisée pour l'option pour la TVA en franchise (« prend effet au 1er jour du mois au cours duquel elle est déclarée », deux années). Périmée sur deux points face à [S3] : elle décrit encore le régime simplifié et le trimestriel sous 4 000 € de TVA.
- **[S2] BOI-TVA-DECLA-40-10-20** (franchise en base, conséquences), version publiée le 01/07/2026 : https://bofip.impots.gouv.fr/bofip/1079-PGP.html — lue (résumé et courts extraits) : § 230 (effet, durée de deux ans, reconduction, reconduction après un remboursement), § 240 (entreprise nouvelle, dénonciation).
- **[S3] Actualité d'impots.gouv.fr, « Le régime simplifié d'imposition à la TVA est supprimé à compter du 1er janvier 2027 »**, publiée le 22/09/2026, modifiée le 23/09/2026 : https://www.impots.gouv.fr/actualite/le-regime-simplifie-dimposition-la-tva-est-supprime-compter-du-1er-janvier-2027 — lue : seuils de 1 000 000 € et 1 100 000 €, retour au trimestriel « sur simple demande », option mensuelle au trimestre civil suivant, relèvement d'office, trimestriel appliqué d'office sans déclaration annuelle, fréquences de l'e-reporting, loi n° 2025-127, art. 38.
- **[S4] BOI-TVA-DECLA-40-10-10** (franchise, champ et plafonds), publié le 01/07/2026 : https://bofip.impots.gouv.fr/bofip/849-PGP.html — lue (résumé) : § 130, 140, 220, 230, 285, 290 ; et BOI-TVA-DECLA-40-10, https://bofip.impots.gouv.fr/doctrine/pgp/855-PGP — lue : § 1, 10, 20. L'actualisation triennale des plafonds vient d'un résumé de recherche sur le BOFiP, sans date de la prochaine.
- **[S5] Loi n° 2025-1044 du 03/11/2025** (cadre fiscal des micro-entrepreneurs), art. 1 : actualité du BOFiP ACTU-2025-00144 du 01/07/2026, https://bofip.impots.gouv.fr/bofip/14799-PGP.html — lue (résumé) ; entreprendre.service-public.gouv.fr, actualité A17995 — en maintenance le 09/12/2026, contenu connu par un résumé (« supprime définitivement cette mesure et maintient l'application des seuils actuels ») ; texte de la loi non lu. Rapports et amendements du projet de loi de finances pour 2026 (senat.fr, assemblee-nationale.fr) : résumés.
- **[S6] BOI-TVA-BASE-20-50-10** (exigibilité, option pour les débits) : https://bofip.impots.gouv.fr/doctrine/BOI-TVA-BASE-20-50-10 et https://bofip.impots.gouv.fr/doctrine/pgp/998-PGP — résumé (option globale, effet le premier jour du mois suivant, renonciation expresse, mention facultative avant la facture électronique).
- **[S7] BOI-RES-TVA-000253 du 07/10/2026** : https://bofip.impots.gouv.fr/bofip/14901-PGP.html/identifiant=BOI-RES-TVA-000253-20261007 — lue (résumé) : § 1.3 et 2.2 (annexes du CGI maintenues), 2.1 (tables de concordance sur Légifrance), 2.3, 2.4 (art. 287 maintenu, 302 septies A abrogé), 3.1 et 3.2 (références au CGI tolérées jusqu'au 30/06/2028).
- **[S8] Loi n° 2026-103 du 19/02/2026 de finances pour 2026** : numéro, date et mesures de TVA (5,5 % de certains services de gestion des déchets et du froid fourni par réseau dès le 01/01/2026 ; 10 % des travaux forestiers prorogé jusqu'au 31/12/2028) connus par des résumés (cms.law, sage.com, senat.fr) — non confirmé ; aucun changement de taux de TVA au 01/01/2027 trouvé. Projet de loi de finances pour 2027, déposé le 01/10/2026 (assemblee-nationale.fr) : non examiné.
- **[S9] impots.gouv.fr, calendrier fiscal** (avril, mai et novembre 2026) : https://www.impots.gouv.fr/professionnel/calendrier-fiscal/2026-04 et pages voisines — résumé : fenêtres de dépôt et « date figurant dans votre espace professionnel ».
- **[S10] BOI-TVA-AU-10-30** (assujetti unique, constitution) : https://bofip.impots.gouv.fr/bofip/13461-PGP.html — résumé : option au plus tard le 31 octobre, effet au 1er janvier, accord de chaque membre ; durée de l'option non trouvée.
- **[S11] Cadeaux de faible valeur** : CGI, annexe IV, art. 28-00 A, connu par des résumés (legifiscal.fr, sites d'experts-comptables) : 73 € TTC depuis le 01/01/2021 ; aucune revalorisation trouvée ; texte non lu.
- **[S12] Durée du premier exercice** : fiche de la CCI Paris Île-de-France « Durée de l'exercice social et date de clôture » et sites privés — résumés ; code de commerce non lu : non confirmé.
- **[S13] Exonérations à ajouter** : BOI-TVA-SECT-50-10-10 (opérations bancaires et financières, CGI 261 C) et réponses ministérielles sur la formation professionnelle continue (CGI 261, 4, 4°, a) — résumés ; articles du CIBS non trouvés.
- **[S14] Légifrance** : https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000044604219 — refus (403) le 09/12/2026.

## 9. Pour les pages légales du site public

À copier dans `cahier/9-site-public/pages-legales.md`, sous un titre « Module 3 · Paramètres fiscaux, régime de TVA, taux par territoire, versions des règles ». Mêmes conventions que la partie 2 : **Page**, **Phrase**, **Source**, **Vient de** ; crochets pour ce que l'éditeur remplit ; « Conditionnel » pour ce qui dépend d'une option.

### 9.1 Mentions légales

Rien de propre au module.

### 9.2 Politique de confidentialité

**PC3.1 · Qui a enregistré un réglage fiscal**
- Page : politique de confidentialité, partie « Les données, leurs usages, leurs bases et leurs durées ».
- Phrase : « Quand vous enregistrez un réglage fiscal de votre société (régime de TVA, option, motif d'exonération), PILIQI garde avec lui votre nom et l'instant, pour prouver qui l'a fait. Il le fait pour votre société, qui en décide : PILIQI est alors son sous-traitant. Ces données se gardent aussi longtemps que le journal d'audit de la société, [durée du journal d'audit]. »
- Source : RGPD, art. 28 (sous-traitance) ; art. 13, § 2, a (durée).
- Vient de : `emails-audit-fichiers.md` (journal d'audit, valeur avant et après) ; colonnes `saisi_par_nom` des tables datées ; le partage des rôles de cahier/4 (entrée née de R10 de la partie 2).

**PC3.2 · La lettre du service des impôts (Conditionnel : Q3.3, option a ou b)**
- Phrase : « La lettre du service des impôts que vous joignez à une option se garde dix ans, comme tout fichier que votre société dépose dans PILIQI. »
- Source : RGPD, art. 13, § 2, a.
- Vient de : `emails-audit-fichiers.md` (fichiers reçus) ; colonne `piece_id` (M38).

### 9.3 Conditions générales d'utilisation

**CG3.1 · Les réglages fiscaux de la société**
- Phrase : « Votre société choisit elle-même son régime de TVA, son rythme de déclaration, ses options et ses motifs d'exonération, et en répond. PILIQI les enregistre avec leur date d'effet et les applique à ses ventes. Il ne déclare aucune option au service des impôts à votre place. »
- Source : ce que PILIQI promet ; la société reste redevable de sa TVA.
- Vient de : `societe-et-etablissements.md` (« Identité et réglages communs »), `tva-exigible-et-regimes.md` ; D1.

**CG3.2 · Ce que PILIQI ne voit pas**
- Phrase : « PILIQI compte les plafonds de la franchise en base et les seuils de la déclaration de TVA sur les seules ventes faites dans PILIQI. Il ne voit ni vos ventes faites ailleurs ni vos acquisitions taxables : vous les déclarez vous-même dans vos paramètres fiscaux. »
- Source : ce que PILIQI promet.
- Vient de : `societe-et-etablissements.md` (« PILIQI ne voit pas les ventes faites hors de PILIQI »), `tva-exigible-et-regimes.md` (« Rythme de la CA3 ») ; D3.

**CG3.3 · La mise à jour des règles**
- Phrase : « PILIQI met à jour ses taux, ses seuils et ses mentions d'après les lois publiées, et les applique de lui-même à leur date d'effet. Un document déjà émis ne se recalcule jamais : quand une loi s'applique avant sa publication, PILIQI vous montre les documents à vérifier. »
- Source : ce que PILIQI promet.
- Vient de : CLAUDE.md, protocole, point 9 ; D6 ; `ecrans.md` (version des règles).

**CG3.4 · Les territoires**
- Phrase : « PILIQI applique la TVA en métropole, en Corse, en Guadeloupe, en Martinique et à La Réunion. À Saint-Martin, il calcule la taxe générale sur le chiffre d'affaires. En Guyane, à Mayotte, à Saint-Barthélemy et à Saint-Pierre-et-Miquelon, il n'applique aucune TVA. Il ne calcule pas l'octroi de mer. »
- Source : ce que PILIQI promet.
- Vient de : `societe-et-etablissements.md` (« Territoires », « Limites connues »), `territoires-et-ventes-hors-de-france.md`.

**CG3.5 · L'assujetti unique**
- Phrase : « Une société membre d'un assujetti unique (groupe TVA) peut s'inscrire, mais ne peut pas vendre dans PILIQI, à partir de la date de son entrée dans le groupe. »
- Source : ce que PILIQI promet.
- Vient de : `societe-et-etablissements.md` ; D8.

### 9.4 Cookies et traceurs

Rien de propre au module : les filtres et onglets de N3.7 et N3.9 ne gardent rien dans le navigateur.

## 10. Pour les pages de présentation du site public

Chaque phrase est prête pour la page. Elle ne dit que ce que les règles tiennent, et chacune porte sa règle d'origine. Les phrases conditionnelles ne s'écrivent que si l'éditeur retient l'option dite.

**Votre régime de TVA**

- « Réel normal, franchise en base, régime simplifié agricole, remboursement forfaitaire agricole ou activité exonérée : vous choisissez votre régime de TVA une fois, et PILIQI calcule vos ventes en conséquence. »
  - Règle : `societe-et-etablissements.md` (« Identité et réglages communs »).
- « Chaque changement de régime, de rythme ou d'option garde sa date d'effet : votre historique fiscal reste complet. »
  - Règle : `tva-exigible-et-regimes.md` (« Régime de TVA daté »), en ajout seul.
- « Le régime simplifié n'existe plus depuis le 1er janvier 2027 : PILIQI vous aide à passer à la déclaration mensuelle ou trimestrielle. »
  - Règle : `tva-exigible-et-regimes.md` (« Fin du régime simplifié »).

**Franchise en base**

- « En franchise en base, PILIQI suit vos ventes face aux plafonds et vous prévient avant que vous les atteigniez. »
  - Règle : `societe-et-etablissements.md` (« Plafonds de la franchise en base » : avertissement au plafond de l'année précédente).
- « Vos vendeurs ne voient jamais vos chiffres : en caisse, seule la vente qui dépasserait le plafond est refusée. »
  - Règle : `isolation-et-lectures.md` (cumuls de la franchise) ; `societe-et-etablissements.md` (message du refus).

**Déclaration de TVA**

- « Mensuelle ou trimestrielle : PILIQI vous prévient quand vos ventes franchissent le seuil de la déclaration trimestrielle. »
  - Règle : `tva-exigible-et-regimes.md` (« Rythme de la CA3 »).

**Partout en France**

- « Métropole, Corse, Guadeloupe, Martinique, La Réunion : PILIQI connaît les taux de TVA de chaque territoire. »
  - Règle : `prix-et-tva.md` (« Taux de TVA »), cahier/4 · S13.
- « À Saint-Martin, PILIQI calcule la TGCA et prépare son état. »
  - Règle : `territoires-et-ventes-hors-de-france.md`.

**Toujours à jour**

- « Les taux et les seuils changent ? PILIQI les applique de lui-même à la date de la loi, sans rien à installer. »
  - Règle : CLAUDE.md, protocole, point 9 ; D6.
- « Un document émis ne change jamais : une nouvelle loi ne s'applique qu'aux opérations qu'elle vise, et PILIQI vous montre ce qu'il faut vérifier. »
  - Règle : CLAUDE.md, rappels ; D6.
- « La version des règles fiscales est affichée en bas de votre menu, avec ce qui a changé. »
  - Règle : `ecrans.md` ; N3.9.
- Conditionnel (Q3.6, option a) : « Une loi va changer vos taux ? PILIQI vous l'annonce un mois avant. »
  - Règle : Q3.6.

**Avec votre expert-comptable**

- « Votre cabinet lié lit vos réglages fiscaux ; vous seul, ou un administrateur que vous y autorisez, les changez. »
  - Règle : `cabinets.md`, `comptes-et-equipe.md`, `isolation-et-lectures.md`.
- Conditionnel (Q3.4, option a) : « Votre cabinet est prévenu dès que vous changez de régime. »
  - Règle : Q3.4.

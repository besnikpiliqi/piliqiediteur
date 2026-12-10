# Étude de complétude · partie 5 : produits, achats et stock

Faite le 10/12/2026 sur la maquette de la branche `claude/sauvegarde-maquette-cahier` (lue sans rien modifier) :
- les écrans de la partie 5 selon `PARTIES-ET-ECRANS.md` : 015, 037, 054 (Produits), 018, 057 (Factures d'achat), 019, 058 (Avoirs fournisseur), 020, 059 (Inventaire d'ouverture), 026, 064 (Prix de vente), 070 (Nouveau produit), 073 (Nouvelle facture d'achat) ;
- les images 015, 018, 019, 020, 026, 037, 054, 059, 070 et 073, vues ; 057, 058 et 064, lues par leur code, qui est celui de 018, 019 et 026 ;
- les écrans d'autres parties qui montrent un produit, un achat ou le stock : 004 (Caisse) et 087 (Achats et dépenses), vus ; 001, 028, 040, 014, 108, 109, 030, 043, 066, 067 et 068, lus par leur code ;
- le code : `maquette/demo/app-listes.js` (`pgProduits`, `pgAchats`, `pgAvfs`), `app-etab2.js` (`pgProduitForm`, `pgProduit`, `pgAchatForm`, `pgAchat`, `pgAvf`, `pgInventaires`, `pgInventaire`, `tauxPossibles`, `totAchat`), `app-etab.js` (`droitsEtab`), `seed.json` (données de démonstration) ;
- le cahier : `cahier/2-base-de-donnees` (`produits`, `mouvements_stock`, `factures_achat`, `lignes_achat`, `avoirs_fournisseur`, `lignes_avoir_fournisseur`, `inventaires_ouverture`, `lignes_inventaire_ouverture`, `referentiel_autorisations_etablissement`, `sequences_documents`), `cahier/4` (entrées S13, S26, D12, D15, R12 à R16, Q2, tableau récapitulatif, textes que personne n'a pu relire), `cahier/5` (lots L17, L18, L19) ;
- les règles `achats-et-stock.md`, `catalogue.md`, `prix-et-tva.md`, `facture-electronique.md`, `isolation-et-lectures.md`, `tableau-de-bord.md`, `comptes-et-equipe.md`, `emails-audit-fichiers.md`, `ecrans.md`, `charges-et-tva.md`, `tva-exigible-et-regimes.md`, `societe-et-etablissements.md`, `inscription-et-verification.md`, `territoires-et-ventes-hors-de-france.md` ;
- le modèle de l'étude : `etudes/partie-04.md`.

Numéros des écrans : l'étude suit la numérotation de la galerie, celle de la première table de `PARTIES-ET-ECRANS.md`. `ECRANS.md` en a une autre (015, 018, 019, 020 et 026 y sont 013, 016, 017, 018 et 024) ; l'étude la donne entre parenthèses la première fois, quand elle existe. Les points discutés D1, D5 et D10 de `PARTIES-ET-ECRANS.md` se citent toujours « point discuté D5 de `PARTIES-ET-ECRANS.md` », pour ne pas les confondre avec les décisions D1 à D7 de cette étude.

Repères utilisés dans tout le texte :
- M5.1 à M5.56 pour les manques ;
- D1 à D7 pour les nouvelles décisions de droit, à numéroter par le coordinateur dans `cahier/4` ; une entrée qui existe déjà dans `cahier/4` se cite toujours avec son fichier : « cahier/4 · R12 », « cahier/4 · D12 », jamais un « D12 » seul ;
- Q5.1 à Q5.8 pour les questions à l'éditeur ;
- N5.1 à N5.11 pour les écrans nouveaux à dessiner (N5.10 et N5.11 seulement selon une question) ;
- E5.1 à E5.14 pour l'analyse des écrans existants, qui ne se redessinent pas (décision de l'éditeur du 09/12/2026) : chaque entrée ne liste que ce qui leur manque ;
- F5.1 à F5.20 pour les défauts à proposer à l'éditeur : ce qui est faux, et non manquant, sur un écran existant ;
- C1 à C12 pour les contradictions ;
- [S1] à [S15] pour les sources.

La partie 12 (livre de police et objets d'occasion) et la partie 19 (stock avancé : comptage, casse, catégories, unités, import, cession) restent à part : l'étude dit seulement ce que la partie 5 leur prépare (fin de la section 3.4).

## 1. En bref

- **La naissance des produits et le grand livre sont bien décidés ; le coût exact, l'inventaire de fin d'exercice et les prix face à la loi ne le sont pas.** Les règles fixent qu'un produit suivi en stock naît d'un achat, d'un inventaire d'ouverture ou du livre de police, que le grand livre est en ajout seul, que la facture du fournisseur prime, et comment se traitent les achats hors de France. Il manque l'escompte et la TVA non récupérable dans le coût, l'état du stock à une date, le seuil de revente à perte du barème, les doublons, la date de la note d'avoir, et plusieurs écrans jamais dessinés.
- **56 manques** : droit 16 (M5.1 à M5.16), besoins des professionnels 10 (M5.17 à M5.26), écrans et états 12 (M5.27 à M5.38), code 18 (M5.39 à M5.56).
- **Les plus lourds :**
  - le barème peut proposer un prix sous le prix d'achat, et le plan en fait des cas de test (M5.6, D5, C10) ;
  - aucun état du stock valorisé à une date pour l'inventaire de fin d'exercice, et `mouvements_stock` ne garde ni la quantité ni la valeur après chaque mouvement (M5.4, D2, M5.43) ;
  - une facture d'achat peut se saisir deux fois, et sa TVA se déduire deux fois (M5.12, D6, C9) ;
  - l'avoir d'un fournisseur n'a ni date de note, ni mois de TVA, ni forme sans retour (M5.11, D4, C12) ;
  - 070 crée un produit suivi en stock hors de tout document, contre la règle (F5.1, C1) ;
  - l'article fabriqué, la saisie de l'inventaire d'ouverture et les fenêtres des achats hors de France ne sont pas dessinés (M5.27 à M5.30) ;
  - aucune table de la partie 5 n'a d'uuid, et le mouvement de stock désigne son document par une référence polymorphe, sans clé composée (C4, C11).
- **7 décisions de droit** (D1 à D7) et 3 compléments (cahier/4 · R12, cahier/4 · R14, cahier/4 · D12) :
  - D1 : coût d'entrée = HT net de la facture (remises et escompte déduits) + frais d'approche et droits + TVA non récupérable ; coût moyen pondéré à chaque entrée, seule méthode ; sur un stock négatif, le coût de l'entrée ;
  - D2 : état du stock valorisé à toute date, PDF et Excel ; comptage en partie 19 ; dépréciation par la comptabilité, jamais un mouvement de stock ;
  - D3 : validation exigeant fournisseur, numéro, date, HT et TVA par taux ; aide sur les mentions ; brouillon reçu refusé ou contesté non validable ; facture validée corrigée par un avoir ;
  - D4 : avoir fournisseur : stock au retour, TVA au mois de la date de la note, « Note d'avoir à recevoir », avoir sans retour sur le coût de ce qui reste en stock (ce dernier point soumis à l'éditeur, C12) ;
  - D5 : le barème ne propose jamais un prix arrondi sous le seuil de revente à perte ; avertissement sur la fiche ; denrées × 1,10 ; prix imposé sans barème ;
  - D6 : doublon refusé dans l'établissement par la base (même numéro, sans la casse), averti pour un numéro qui lui ressemble, signalé entre établissements et avec une charge dans l'« À faire » de la société ;
  - D7 : éco-contribution DEEE et copie privée sur la fiche, recopiées sur la ligne, « dont » sous la ligne, jamais réduites par une remise.
- **8 questions** (Q5.1 à Q5.8), chacune avec mon choix par défaut :
  - Q5.1 : quantités entières ; le vrac se vend en conditionnements ; les unités attendent la partie 19 ;
  - Q5.2 : une fiche par variante, comme aujourd'hui ;
  - Q5.3 : étiquettes en partie 19 ; la partie 5 garde la quantité nette et l'unité de mesure ;
  - Q5.4 : un achat « Facture à recevoir » se valide à la réception, sans que sa TVA compte, puis se complète à l'arrivée de la facture (S150) ;
  - Q5.5 : stock à surveiller aussitôt dans PILIQI, un e-mail récapitulatif par jour ;
  - Q5.6 : puce « Prix à revoir » après un achat plus cher, sans rien changer ;
  - Q5.7 : avertissement sans refus pour une remise sous le prix d'achat ;
  - Q5.8 : onglet « Prix » de la fiche, avec le prix le plus bas des 30 derniers jours.
- **Écrans nouveaux à dessiner :** 9 (N5.1 à N5.9), plus N5.10 et N5.11 selon les questions.
- **Écrans existants :** 14 entrées analysées (12 images vues ; les autres écrans lus par leur code, dont 2 fiches en code seul) : 14 incomplètes, aucune complète. Aucun ne se redessine ; on n'y ajoute que ce qui manque.
- **Défauts à proposer à l'éditeur :** 20 (F5.1 à F5.20) : produit créé hors document, fournisseur modifiable, référence en majuscules, code-barres refusé en double, taux incomplets, formules d'arrondi fausses, TVA d'achat par ligne, avoir fournisseur trop strict, un seul inventaire, « magasin », gardes réglées sur le rôle, chiffres lus dans toutes les fiches, escompte hors du coût, données de démonstration.
- **12 contradictions** (C1 à C12), dont quatre qui changent un texte de référence : les cas de test du barème du plan L19 (C10), la référence polymorphe des mouvements de stock face au protocole (C11), l'autorisation « Achats : saisir la TVA à la main » absente du référentiel (C3), et la règle de l'avoir fournisseur, que l'avoir sans retour de D4 élargit (C12).
## 2. Ce qui est complet

La partie 5 est bien décidée sur la naissance des produits, le grand livre du stock, les montants d'une facture d'achat et les achats hors de France. Ce qui manque touche le coût d'entrée exact, l'inventaire de fin d'exercice, le prix de vente face à la revente à perte, les doublons, la note d'avoir du fournisseur, et plusieurs écrans jamais dessinés (article fabriqué, saisie de l'inventaire d'ouverture, fenêtres des achats hors de France).

| Point | Où c'est décidé | Où c'est dessiné | Conformité |
|---|---|---|---|
| Seul un établissement « Revente d'articles » a des produits suivis en stock, des achats de marchandises, des avoirs fournisseur, un inventaire d'ouverture, un barème et la vente sans stock ; la base refuse le reste | `societe-et-etablissements.md` (« Activités »), `achats-et-stock.md` ; `cahier/2`, déclencheurs de `produits` | Menu de l'établissement (015, 018, 019, 020, 026) | — |
| Un produit suivi en stock naît seulement d'une facture d'achat validée, d'un inventaire d'ouverture ou du livre de police ; 070 ne se code pas | `achats-et-stock.md` ; CLAUDE.md (rappels) ; plan L17 (S148) | 073, 020 ; 070 encore dessiné (F5.1, C1) | — |
| Article fabriqué ou préparé : tout établissement, sans stock, sans barème, sans fournisseur ni coût moyen ; autorisation « Articles fabriqués : créer et modifier » | `catalogue.md` ; référentiel (`articles_fabriques.gerer`) | Non (N5.1 ; marque du plan L17) | Vente d'un bien, sauf « Sur place » en restauration (`prix-et-tva.md`) |
| Grand livre du stock en ajout seul ; chaque mouvement désigne son document ; aucun ajustement sans document ; rapprochement chaque nuit | `achats-et-stock.md` ; `cahier/2`, `mouvements_stock` (déclencheurs) ; plan L17 | Fiche d'un produit en code seul (E5.2, F5.9) | Voir C11 pour la référence au document |
| Coût moyen pondéré au dix-millième ; un retour sort au coût de sa ligne et recalcule le coût moyen ; valeur jamais sous 0 € | `achats-et-stock.md` ; plan L17 et L18 (4,5000 € ; 4,3333 €) | Colonne « CMUP HT » de 015 | Méthode admise (BOFiP [S1], lue) ; le calcul n'est écrit que dans le plan (M5.3, D1) |
| Montants d'un achat : la facture du fournisseur prime ; HT de ligne et TVA du taux proposés ; tolérances ; « TVA à vérifier » ; PU HT à six décimales | `prix-et-tva.md` (« Achats ») ; plan L17 (S149) | 073 | Le calcul de la maquette diffère (F5.7) |
| Une ligne par produit ; deux prix d'un même produit au prix moyen | `achats-et-stock.md` ; plan L17 | 073 (en code : quantité ajoutée) | — |
| Pièce du fournisseur gardée octet pour octet dix ans ; marque « pièce du fournisseur manquante » | `achats-et-stock.md`, `emails-audit-fichiers.md` ; cahier/4 · S26 | 073 (dépôt), 018 (filtre) | BOI-CF-COM-10-10-30 [S12], résumé |
| Identité du fournisseur figée à la validation ; une facture validée se modifie avec le droit de valider, plus après un rachat ou un avoir | `achats-et-stock.md` ; plan L18 (S150) | Fiche d'une facture d'achat en code seul (E5.6) | — |
| Avoir fournisseur : depuis le menu ou la fiche de l'achat ; lignes d'une facture validée ; n° manquant = avertissement ; retourné en orange sous la ligne | `achats-et-stock.md`, `prix-et-tva.md` ; plan L18 | 019, 058 (liste) ; création en code seulement depuis la fiche (F5.8, F5.10) | Mois de sa TVA non fixé (M5.11, D4) |
| Achats hors de France : acquisition intracommunautaire, importation, frais d'approche, monnaie, Monaco, TVA étrangère, TVA saisie à la main | `achats-et-stock.md`, `prix-et-tva.md` ; cahier/4 · R12, cahier/4 · R16 ; plan L17 (G6) | Non (N5.4 à N5.6, E5.5) | Arrêté de L. 213-77 non trouvé [S13] |
| Inventaire d'ouverture jusqu'à la première vente, par qui valide les achats et crée les produits ; plusieurs inventaires | `achats-et-stock.md` ; plan L19 | 020, 059 (liste) ; saisie non dessinée (N5.2, F5.11) | — |
| Barème : trois formules (en 9, euro le plus proche, multiple de 5 €), sur le prix exact, le milieu monte ; « Arrondir » décoché au départ ; « Essayer le barème » sans écrire | `prix-et-tva.md` ; plan L19 (S148) | 026, 064 (formules fausses, F5.6) | Revente à perte : voir M5.6, D5, C10 |
| Référence unique sans casse, telle que saisie, générée quand elle manque ; forme réservée aux objets d'occasion | `catalogue.md` ; `cahier/2`, `produits` (`reference_normalisee`) | 070, fiche (majuscules forcées, F5.3) | — |
| Vente sans stock : responsables, propriétaire qui vend lui-même, autres sur case jamais précochée ; jamais un objet d'occasion | `achats-et-stock.md` ; référentiel (`stock.vendre_sans_stock`) | 004 (code), F5.15 | — |
| Alertes de stock bas ou négatif : propriétaire, responsables, personnes autorisées à gérer le stock, jamais un cabinet | `emails-audit-fichiers.md` | Tableau de bord (« stock à surveiller », `tableau-de-bord.md`) | Canal et fréquence non fixés (Q5.5) |
| Lecture du stock et des achats par le cabinet lié (quantités et valeur à toute date, PDF des achats) | `isolation-et-lectures.md`, `cabinets.md` | Parties 14 et 16 | Valeur à une date : à lire au grand livre (M5.43, M5.48) |
| Écart des prix d'achat et marge brute au coût moyen rejoué | `tableau-de-bord.md` | 001, 028, 040 (partie 11) | Chiffres à lire dans des tables de totaux (F5.16) |
| Hors des territoires de la TVA : la taxe payée au fournisseur entre dans le coût, jamais déductible | `territoires-et-ventes-hors-de-france.md` | — | — |
## 3. Ce qui manque

Chaque manque dit ce qui manque, puis où l'étude le traite : décision de droit (D), question à l'éditeur (Q), écran nouveau (N), fonctionnalité à ajouter à un écran existant (E), défaut (F), contradiction (C), tables et gestes (section 3.4).

### 3.1 Droit

- **M5.1 · L'escompte n'entre pas dans le coût, et sa forme n'est pas fixée.** Le coût d'acquisition d'un stock se compte « après déduction des rabais commerciaux, remises, escomptes de règlement » obtenus [S1, lue]. 073 demande un « Escompte obtenu (HT) » en montant ; `factures_achat` le garde en pourcentage ; `tableau-de-bord.md` compte le « coût net de la ligne, remise et escompte déduits » ; `achats-et-stock.md` n'en dit rien ; la validation de la maquette ne le déduit pas du coût (F5.17). Un escompte conditionnel, accordé seulement en cas de paiement rapide, n'est pas acquis à la facture. → D1, C7, E5.5.
- **M5.2 · La TVA que la société ne peut pas déduire n'entre pas dans le coût.** En franchise en base, au remboursement forfaitaire agricole et en activité exonérée de TVA, la TVA d'une facture d'achat n'est pas déductible : elle fait partie du coût d'acquisition (taxes non récupérables [S1]). Les règles le disent pour une charge (« leur TVA restant dans son coût », `charges-et-tva.md`) et pour un établissement hors des territoires de la TVA (`territoires-et-ventes-hors-de-france.md`), pas pour un achat de marchandises. → D1.
- **M5.3 · La méthode d'évaluation n'est écrite que dans le plan.** `achats-et-stock.md` parle du « coût moyen » sans le définir ; le calcul pondéré à chaque entrée et l'arrondi au dix-millième sont dans le plan (L17 : 10 à 4,0000 € et 10 à 5,0000 € donnent 4,5000 €). La loi admet le coût moyen pondéré ou le premier entré, premier sorti, et refuse le dernier entré, premier sorti sans justification [S1]. Rien ne dit ce que devient le coût moyen quand une entrée arrive sur un stock négatif (vente sans stock). → D1.
- **M5.4 · L'inventaire de fin d'exercice n'a pas d'état.** Tout commerçant fait un inventaire au moins une fois tous les douze mois (code de commerce, L. 123-12 [S2], résumé). Le cabinet lit le stock « à toute date » (`isolation-et-lectures.md`), mais aucun écran ne donne à la société l'état de son stock valorisé à la date de clôture, et `mouvements_stock` ne garde ni la quantité ni la valeur après chaque mouvement. → D2, N5.8, M5.43, M5.48.
- **M5.5 · La dépréciation du stock n'a pas de place.** Un stock s'évalue au prix de revient, ou au cours du jour s'il est plus bas (CGI, art. 38, 3 [S2], résumé) ; l'écart se constate par une dépréciation, sur une perte probable, sans forfait [S3]. PILIQI n'a ni le cours du jour ni l'avis du comptable : la dépréciation est une écriture de la comptabilité (étape 5), jamais un mouvement de stock. → D2.
- **M5.6 · Le barème peut proposer un prix sous le prix d'achat.** Revendre un produit en l'état sous son prix d'achat effectif est interdit, sauf exceptions (code de commerce, L. 442-5 [S4], résumé). Sans bénéfice, un coût de 18,7497 € HT à 20 % donne un prix exact de 22,49964 € ; l'euro le plus proche donne 22,00 €, le multiple de 5 € 20,00 €, le prix en 9 19,00 € : trois prix sous 22,50 €. Le plan L19 garde ces résultats comme cas de test. Pour les denrées alimentaires, le seuil est majoré de 10 % [S4]. → D5, C10, E5.9.
- **M5.7 · Rien ne garde l'historique daté du prix de vente.** Une annonce de réduction de prix prend pour prix de référence le prix le plus bas des 30 jours qui la précèdent (code de la consommation, L. 112-1-1 [S5], résumé) ; le professionnel doit le justifier. La fiche d'un produit ne garde que son prix du moment. → Q5.8, E5.2, M5.42.
- **M5.8 · L'affichage des prix en rayon n'est pas couvert.** Le prix TTC s'affiche sur le produit ou à côté ; les produits préemballés vendus en quantité variable ou nominale portent aussi le prix à l'unité de mesure [S6], résumé. PILIQI n'a ni quantité nette ni unité de mesure sur la fiche, et n'imprime aucune étiquette. → Q5.3, Q5.1.
- **M5.9 · L'éco-contribution DEEE n'existe pas.** Le vendeur d'un équipement électrique ou électronique ménager répercute à l'identique le coût de gestion de ses déchets jusqu'au client, qui le voit sur une ligne à part (code de l'environnement, L. 541-10-20 [S7], résumé) ; une remise ne la réduit pas. Pour l'ameublement, l'obligation a pris fin le 31/12/2025, sauf texte plus récent [S8]. → D7.
- **M5.10 · La rémunération pour copie privée n'existe pas.** Le vendeur d'un support d'enregistrement (clé USB, disque, téléphone) informe l'acheteur de son montant ; la facture d'un professionnel le porte, avec la possibilité de remboursement (CPI, L. 311-4-1, décret n° 2013-1141 [S9], résumé). → D7.
- **M5.11 · L'avoir d'un fournisseur sur un achat n'a ni date de note, ni mois de TVA, ni forme sans retour.** La TVA déductible se réduit quand le client détient la note d'avoir (cahier/4 · R14, pour une charge) ; `avoirs_fournisseur` n'a pas la date de la note ; un retour fait avant la note n'a pas d'état ; un rabais, une ristourne ou un escompte obtenus après coup, sans retour de marchandise, ne peuvent pas se saisir : l'avoir « ne porte que des lignes […] dans la limite de ce qui reste retournable et en stock » (`achats-et-stock.md`). → D4, C12, complément de cahier/4 · R14, N5.7, E5.7.
- **M5.12 · Une facture d'achat peut se saisir deux fois.** Une TVA ne se déduit qu'une fois. Les charges refusent un doublon dans la société (`charges-et-tva.md`) ; aucune règle ne le fait pour les achats, `factures_achat` n'a pas d'unicité sur le numéro du fournisseur, et la maquette refuse dans l'établissement seulement. Le plan le marque « anciennes maquettes n° 2 (doublon d'une facture d'achat) ». Un refus entre établissements révélerait l'autre établissement. → D6, C9, N5.9.
- **M5.13 · Les mentions exigées pour valider un achat ne sont pas fixées.** La TVA ne se déduit que sur une facture qui porte les mentions de la loi (CGI, art. 271, II et annexe II, art. 242 nonies A ; au CIBS dès le 01/01/2027, article non trouvé [S13]) ; quatre mentions nouvelles s'y ajoutent depuis le 01/09/2026 [S10]. La règle demande la date et la pièce du fournisseur, pas son numéro ; aucune aide ne dit quelles mentions vérifier. → D3, E5.5.
- **M5.14 · Une facture reçue refusée ou contestée n'a pas de suite dans les achats.** `facture-electronique.md` importe une facture reçue de marchandises en brouillon d'achat et laisse le propriétaire et les administrateurs autorisés la refuser ou la contester ; rien ne dit ce que devient le brouillon, ni qu'une facture déjà validée ne se refuse plus. Les statuts du cycle de vie relèvent de la partie 9 [S11]. → D3.
- **M5.15 · Les limites des ventes réglementées ne sont pas dites aux revendeurs d'articles.** L'alcool à emporter exige une licence, une formation pour la vente de nuit de 22 h à 8 h, et l'interdiction de vente aux mineurs (code de la santé publique, L. 3331-4, L. 3332-1-1 [S14], résumé ; l'article sur les mineurs n'a pas été relu) ; le livre a un prix fixé par l'éditeur (loi n° 81-766, non relue). `societe-et-etablissements.md` liste déjà le tabac, la presse, les timbres et les titres de transport « à étudier », pas l'alcool ni le livre. PILIQI ne contrôle ni licence ni âge : il le dit. → Messages (section 6), D5 (prix imposé).
- **M5.16 · Le prorata de déduction ne dit rien des achats de marchandises.** `charges-et-tva.md` l'applique aux lignes de charges « mixtes » ; une société mixte qui revend des marchandises dont la vente est exonérée n'a pas de règle pour leur TVA d'achat. → À faire confirmer dans D1 (aucune règle nouvelle proposée : PILIQI déduit toute la TVA des marchandises).

### 3.2 Besoins des professionnels

- **M5.17 · La marchandise arrive avant la facture.** Le fournisseur livre avec un bon de livraison ; la facture suit, parfois en fin de mois pour plusieurs livraisons. La règle parle d'une « réception » qui régularise un stock négatif (`achats-et-stock.md`, vente sans stock) sans la définir ; seule la facture fait entrer le stock. → Q5.4.
- **M5.18 · La vente au poids, au volume ou à la longueur est impossible.** Les quantités sont entières (`ecrans.md`) ; une épicerie en vrac, un fromager, une quincaillerie au mètre ne peuvent vendre que des conditionnements. La partie 4 a posé la même question pour les services (Q4.7). → Q5.1.
- **M5.19 · Les variantes (taille, couleur) se gèrent fiche par fiche.** `produits` a `taille` et `couleur` ; rien ne regroupe les tailles d'un même modèle, ni pour l'achat, ni pour la liste. → Q5.2.
- **M5.20 · Aucune étiquette de prix ne s'imprime.** Un commerçant qui reçoit cent produits nouveaux doit les étiqueter (prix, référence, code-barres). → Q5.3.
- **M5.21 · Les alertes de stock n'ont ni canal ni fréquence.** La règle dit à qui elles vont (`emails-audit-fichiers.md`), pas quand : un e-mail à chaque vente qui franchit le seuil inonderait l'équipe d'un établissement actif. → Q5.5, M5.49.
- **M5.22 · Un nouvel achat plus cher ne touche pas le prix de vente.** Le barème ne sert qu'à la naissance du produit (`prix-et-tva.md`) ; quand le coût monte, le prix de vente reste, et la marge fond sans que rien ne le dise. → Q5.6.
- **M5.23 · Le stock qui ne se vend plus n'est pas repéré.** C'est le premier indice d'une dépréciation (M5.5). Le tableau de bord montre le stock bas, pas le stock dormant. → D2 (colonne « Dernière vente » de l'état du stock), N5.8.
- **M5.24 · La liste des produits et l'état du stock ne s'exportent pas.** Le comptable, l'assureur et le banquier demandent l'état du stock ; la page « Télécharger les documents » ne le donne pas. → D2, N5.8, E5.1, E5.12.
- **M5.25 · La saisie d'une facture d'achat ne lit pas le code-barres.** Un produit « se cherche aussi par son code-barres scanné » (`catalogue.md`) ; 073 ne cherche que par nom ou référence. → E5.5.
- **M5.26 · Une remise à la vente peut descendre sous le prix d'achat.** La partie 6 code les remises ; rien ne dit si PILIQI avertit quand une remise fait passer une ligne sous le seuil de revente à perte. → Q5.7.

### 3.3 Écrans et états

- **M5.27 · « Nouvel article fabriqué » n'est pas dessiné.** Le plan L17 le marque « Attend l'écran de la maquette ». → N5.1.
- **M5.28 · La saisie et la validation d'un inventaire d'ouverture ne sont pas dessinées.** 020 et 059 n'ont qu'une liste, et la maquette refuse un second inventaire (F5.11) contre le plan L19 (« plusieurs inventaires jusqu'à la première vente »). → N5.2, E5.8.
- **M5.29 · « Nouvel avoir fournisseur » manque à la liste des avoirs.** La règle permet de le créer depuis le menu « Avoirs fournisseur » ; 019 et 058 n'ont pas de bouton (F5.10). → N5.3, E5.7.
- **M5.30 · Les achats hors de France n'ont pas d'écran.** Nature de l'achat, date de livraison, monnaie et taux, déclaration en douane, facture de frais rattachée, TVA étrangère à régulariser, TVA saisie à la main : le plan L17 les marque (G6). → N5.4, N5.5, N5.6, E5.4, E5.5.
- **M5.31 · Un retour sans note d'avoir n'a pas d'état.** → N5.7, E5.7 (D4).
- **M5.32 · L'état du stock à une date n'a pas d'écran.** → N5.8 (D2).
- **M5.33 · Les doublons entre établissements n'ont pas de place.** → N5.9 (D6).
- **M5.34 · La fiche d'un produit n'existe qu'en code.** Ni image ni onglets : mouvements du grand livre avec leur document, leur auteur, la quantité et la valeur après ; achats ; prix. → E5.2.
- **M5.35 · La fiche d'une facture d'achat n'existe qu'en code.** Retourné en orange sous chaque ligne, pièce, « TVA à vérifier », modification permise ou non (S150), avoirs liés. → E5.6.
- **M5.36 · La liste des produits n'a ni archivés, ni articles fabriqués, ni « Prix à fixer ».** La règle archive et restaure une fiche ; elle range l'article fabriqué à côté des produits et des services ; elle filtre les objets « Prix à fixer » ; la liste vide doit dire d'où naissent les produits (plan L17). → E5.1.
- **M5.37 · Les états de lecture seule et d'avant la validation ne sont dessinés nulle part.** Établissement fermé, société suspendue, résiliée ou révoquée ; société pas encore validée, où les achats se valident (`inscription-et-verification.md`) mais rien ne se vend ; établissement sans « Revente d'articles ». → Accès commun (section 6), E5.1, E5.4.
- **M5.38 · Les deux taux de la restauration et les composants d'un menu n'ont pas de champ.** `catalogue.md` les exige sur la fiche d'un produit et d'un article fabriqué d'un établissement « Restauration » ; ni 070 ni la fiche ne les montrent, et `cahier/2` n'a aucune colonne pour eux. → N5.1, E5.3, M5.40, M5.41.

### 3.4 Pour le lot du code

Ce que le code de PILIQI devra créer, en plus du plan (lots L17, L18, L19). Rien ne s'ajoute à la base JavaScript de la maquette, qui est arrêtée. Chaque table d'un établissement utilise `BelongsToEtablissement` ; chaque référence vers une table d'un établissement est une clé composée vers l'unicité (`etablissement_id`, `id`), vers un fournisseur une clé composée (`societe_id`, `fournisseur_id`) ; chaque table nouvelle ou changée entre dans `php artisan app:verifier-isolation` (protocole, points 2 et 6).

**Principe commun des documents d'achat et de stock.** Chaque produit, achat, ligne, avoir fournisseur, inventaire et mouvement :
- a un `uuid` tiré au hasard, seule désignation qui sort de la base (`isolation-et-lectures.md`, C4) ;
- se relit dans l'établissement actif, par son uuid, avant toute écriture ; un fournisseur se relit dans la société active (protocole, point 2) ;
- se calcule en centimes, ou en dix-millièmes pour un coût, en millionièmes pour un PU HT, sans jamais recalculer un montant enregistré ;
- inscrit chaque création, validation, modification, archivage, restauration et export au journal d'audit, avec la valeur avant et après, et garde `cree_par` et `cree_par_nom` figés.

| Repère | Table ou colonne | Ce qui manque | Isolation | Unicités | Jeton |
|---|---|---|---|---|---|
| M5.39 | `produits`, `mouvements_stock`, `factures_achat`, `lignes_achat`, `avoirs_fournisseur`, `lignes_avoir_fournisseur`, `inventaires_ouverture`, `lignes_inventaire_ouverture`, `frais_approche_achat` | Colonne `uuid` (C4) ; seule `pieces_fournisseur` en a une. | Existante | `uuid` unique dans toute la base | — |
| M5.40 | `produits` | `taux_tva_a_emporter` (Restauration ; `taux_tva` devient le taux sur place, contrôle : nul hors Restauration, exigé en Restauration) ; `operation_metier` (booléen, article fabriqué d'une société dont la profession est déclarée, `societe-et-etablissements.md`) ; `nom_normalise` (recherche sans casse ni accents) ; `eco_contribution_ttc` et `copie_privee_ttc` (centimes, nuls par défaut, D7) ; `denree_alimentaire` (booléen, D5) ; `prix_impose` (booléen, D5) ; `quantite_nette` et `unite_mesure` (prix à l'unité, selon Q5.3) ; `prix_a_revoir` (booléen, selon Q5.6) ; `seuil_revente_perte_ttc` (centimes, tenu à chaque achat validé, D5). Contrôle : `suivi_stock` faux interdit `fournisseur_id`, `cmup_ht` non nul, `seuil_alerte` non nul (article fabriqué). | `BelongsToEtablissement` (existant) | (`etablissement_id`, `reference_normalisee`) existante ; aucune sur `code_barres` (C8) | `produit.modifier`, `article_fabrique.creer`, `.modifier` |
| M5.41 | `composants_menu` (nouvelle) | id, uuid, `etablissement_id`, `menu_id` (produit ou article fabriqué), `composant_id`, `prix_carte_ttc` (centimes), `ordre`. Exigée pour un menu à prix unique qui mêle plusieurs taux (`catalogue.md`) ; la partie 8 la lit à la vente. | `BelongsToEtablissement` ; (`etablissement_id`, `menu_id`) et (`etablissement_id`, `composant_id`) → `produits` | (`etablissement_id`, `menu_id`, `composant_id`) | Celui de la fiche du menu |
| M5.42 | `prix_produits` (nouvelle, selon Q5.8) | id, uuid, `etablissement_id`, `produit_id`, `prix_vente_ttc`, `depuis_le` (instant), `par`, `par_nom`, `origine` (`achat`, `inventaire`, `fiche`, `livre_de_police`). Ajout seul (déclencheur). La fiche lit le plus bas des 30 derniers jours. | `BelongsToEtablissement` ; (`etablissement_id`, `produit_id`) → `produits` | (`etablissement_id`, `id`) | Celui du geste qui change le prix |
| M5.43 | `mouvements_stock` | `uuid` ; `stock_apres` (quantité), `valeur_apres` (centimes), `cout_moyen_apres` (dix-millièmes), écrits dans la transaction du mouvement, pour lire la valeur à une date sans rejouer le grand livre ; contrainte sur `type` (aucune aujourd'hui) avec les types de la partie 5 et ceux réservés aux parties 12 et 19 (voir plus bas) ; la référence polymorphe `source_type`, `source_id` remplacée par une colonne par sorte de document, chacune en clé composée (`etablissement_id`, …), une seule remplie (C11). | `BelongsToEtablissement` (existant) | (`objet_rachete_id`) existante | Celui du document qui le justifie |
| M5.44 | `factures_achat` | `uuid` ; `numero_fournisseur_cle` (minuscules, espaces de tête et de fin ôtés), qui porte l'unicité, et `numero_fournisseur_compact` (sans espace, tiret, point ni barre), qui ne sert qu'à avertir (D6) ; `escompte_montant_ht` (centimes) au lieu de `escompte_pourcentage` (C7) ; `numero_fournisseur` et `date_facture_fournisseur` exigés à la validation, sauf la facture du livre de police (D3) ; `etat_reception` (`refusee`, `contestee`, nul) pour un brouillon importé (D3) ; `facture_a_recevoir` (booléen, selon Q5.4 : sa TVA ne compte pas tant qu'il est vrai). | Existante | Nouvelle : (`etablissement_id`, `fournisseur_id`, `numero_fournisseur_cle`) pour les factures validées, hors livre de police et hors « Facture à recevoir » (D6, Q5.4) | `achat.creer`, `achat.modifier`, `achat.valider` |
| M5.45 | `lignes_achat` | `uuid` ; `prix_unitaire_ht` en millionièmes, sans « précision à trancher », ici et dans `lignes_avoir_fournisseur` (C6) ; `escompte_ht` (part de l'escompte de la facture, centimes, D1) ; `tva_non_deductible` (centimes, D1) ; `cout_entree_unitaire` (dix-millièmes, D1), écrit à la validation. | Existante | Nouvelle : (`etablissement_id`, `facture_achat_id`, `produit_id`), qui tient en base « une ligne par produit » ; de même (`etablissement_id`, `inventaire_ouverture_id`, `produit_id`) sur les lignes d'un inventaire | Ceux de l'achat |
| M5.46 | `avoirs_fournisseur`, `lignes_avoir_fournisseur` | `uuid` ; `date_retour` ; `date_note_fournisseur` ; `etat_note` (`recue`, `a_recevoir`) ; `numero_fournisseur_cle` et `numero_fournisseur_compact` (D6) ; `sans_retour` sur la ligne (montant HT, `quantite` à 0, D4) ; `correction_cout` (centimes, D4). | Existante | Nouvelle : (`etablissement_id`, `facture_achat_id`, `numero_fournisseur_cle`) quand le n° est saisi (D6) | `avoir_fournisseur.creer`, `.emettre`, `.noter_note` |
| M5.47 | `inventaires_ouverture`, `lignes_inventaire_ouverture` | `uuid` ; `date_inventaire` (date du comptage, jamais après la validation, jamais avant la création de l'établissement) ; `suivi_stock` forcé vrai sur la ligne (C5). | Existante | (`etablissement_id`, `numero`) existante | `inventaire.creer`, `.modifier`, `.valider` |
| M5.48 | `totaux_stock` (nouvelle) | id, `etablissement_id`, `jour` (date au calendrier du territoire), `valeur_centimes`, `quantite_produits`, `produits_sous_seuil`, `produits_negatifs`. Tenue dans la transaction de chaque mouvement. Les tuiles de 015, le tableau de bord et l'état du stock la lisent (`developpement.md`, vitesse). | `BelongsToEtablissement` | (`etablissement_id`, `jour`) | — (écrite par les mouvements) |
| M5.49 | `alertes_stock` (nouvelle, selon Q5.5) | id, uuid, `etablissement_id`, `produit_id`, `franchie_le`, `sorte` (`bas`, `negatif`), `envoyee_le` (nul tant que le récapitulatif n'est pas parti). Une ligne par franchissement, jamais deux pour le même produit le même jour. | `BelongsToEtablissement` ; (`etablissement_id`, `produit_id`) → `produits` | (`etablissement_id`, `produit_id`, `sorte`, jour de `franchie_le`) | — (écrite par la vente) |
| M5.50 | Lignes de vente (partie 6) | `eco_contribution_ttc` et `copie_privee_ttc` recopiés de la fiche, × la quantité, figés à l'émission ; contrôle : la remise laisse la ligne au moins égale à leur somme (D7). | Existante | — | Ceux de l'émission |
| M5.51 | Journal d'audit | Chaque validation, modification (S150), avoir, note d'avoir notée, inventaire, changement de prix, archivage, restauration, état du stock téléchargé, doublon vérifié. | Celui de la société, filtré par établissement | — | — |
| M5.52 | Gestes absents du plan | Voir le tableau ci-dessous. | — | — | — |
| M5.53 | Jetons | Chaque geste qui écrit porte un jeton unique lié au contenu de la demande : deux validations répétées après une réponse perdue ne font qu'un achat et qu'une entrée en stock. | — | — | tous les gestes ci-dessous |
| M5.54 | Tâches planifiées | Voir la liste ci-dessous. | Chaque tâche filtre par établissement ou par société | — | — |
| M5.55 | `app:verifier-isolation` | Voir la liste ci-dessous. | — | — | — |
| M5.56 | Concurrence | Voir la liste ci-dessous. | — | — | — |

**M5.52 · Gestes à ajouter au plan.** Chacun a sa garde, son jeton et son entrée au journal d'audit :

| Geste | Écran | Jeton | Note |
|---|---|---|---|
| `achat.creer`, `achat.modifier` | 073, E5.6 | oui | Garde `facture_achat.creer` avec `facture_achat.view` ; après validation, `facture_achat.valider` (S150). |
| `achat.valider` | 073, E5.6 | oui | Garde `facture_achat.valider` ; crée les produits nouveaux seulement avec `produit.create`. |
| `achat.facture.joindre` | E5.6 | oui | Selon Q5.4, option a : garde `facture_achat.valider` ; recopie le numéro, la date, la pièce et les montants de la facture (S150) ; la TVA compte au mois de sa date, ou au mois en cours s'il est déclaré. |
| `achat.tva_a_la_main` | 073 | oui | Garde « Achats : saisir la TVA à la main » (C3), motif obligatoire. |
| `achat.declaration_douane.saisir` | N5.4 | oui | Garde `facture_achat.valider` ; une seule fois par achat. |
| `achat.frais.rattacher` | N5.5 | oui | Garde `facture_achat.valider` ; une facture de frais rattachée une seule fois. |
| `achat.tva_etrangere.regulariser` | N5.6 | oui | Garde `facture_achat.valider` ; motif pour « Autre ». |
| `achat.doublon.verifier` | N5.9 | oui | Espace de la société, qui voit tous les achats (D6). |
| `avoir_fournisseur.creer`, `.emettre` | N5.3, E5.6 | oui | Garde `avoir_fournisseur.creer`. |
| `avoir_fournisseur.noter_note` | N5.7 | oui | Garde `avoir_fournisseur.creer` (D4). |
| `inventaire.creer`, `.modifier`, `.valider` | N5.2 | oui | Garde `facture_achat.valider` et `produit.create` ; refusé après la première vente. |
| `produit.modifier`, `produit.archiver`, `produit.restaurer` | E5.1, E5.2 | oui | Gardes `produit.update`, `produit.archiver` ; le prix de vente, avec `vente.remises_et_prix` si la règle le demande (plan L17). |
| `article_fabrique.creer`, `.modifier`, `.archiver`, `.restaurer` | N5.1, E5.1 | oui | Garde `articles_fabriques.gerer`. |
| `bareme.regler` | 026, 064 | oui | Garde `prix_vente.regler` (F5.15). |
| `stock.etat.telecharger` | N5.8 | oui | Garde `produit.voir_valeur_stock` ; journal d'audit (D2). |
| `produits.exporter` | E5.1 | oui | Garde `produit.view` ; colonnes de valeur seulement avec `produit.voir_valeur_stock`. |
| « Essayer le barème », filtres, tris, onglets, bulles « i » | 026, 064, toutes les listes | non | Affichage seul, sans appel au serveur ; la recherche et la page suivante appellent le serveur. |

**M5.54 · Tâches planifiées** (chacune filtre explicitement par établissement ou par société, protocole, point 2) :
- chaque nuit, le rapprochement existant (stock, coût moyen, fournisseur) compare aussi `stock_apres`, `valeur_apres` et `cout_moyen_apres` de chaque mouvement à la somme du grand livre, et `totaux_stock` à ses mouvements ;
- chaque jour, à l'heure du territoire de l'établissement, selon Q5.5 : un e-mail récapitulatif des `alertes_stock` du jour à chaque destinataire de la règle (`emails-audit-fichiers.md`), puis `envoyee_le` ;
- chaque nuit : recherche des doublons entre établissements d'une même société, et entre un achat et une charge (D6), qui alimente la carte N5.9 ; filtre par `societe_id`.

**M5.55 · `app:verifier-isolation`** : ajouter `composants_menu`, `prix_produits`, `totaux_stock`, `alertes_stock` ; vérifier les colonnes `uuid` ; vérifier qu'aucun mouvement ne vise un document d'un autre établissement (une requête par sorte de document tant que la référence reste polymorphe, C11) ; qu'aucune facture de frais ne vise l'achat d'un autre établissement ; qu'aucun composant de menu ne vise un produit d'un autre établissement.

**M5.56 · Concurrence** (groupe `concurrence`) : deux validations du même achat n'en font qu'une (plan L17) ; deux validations de deux achats du même fournisseur et du même numéro dans l'établissement : une seule passe, l'autre reçoit le refus de D6 (unicité en base) ; deux avoirs simultanés sur la même ligne ne rendent jamais plus que ce qui reste ; deux inventaires validés pendant la première vente : la vente ou l'inventaire passe, jamais les deux après la vente ; deux ventes qui franchissent le seuil d'alerte en même temps ne créent qu'une `alertes_stock` ; deux mouvements simultanés du même produit écrivent des `stock_apres` qui se suivent (verrou sur la ligne du produit).

**Tests à ajouter à ceux du plan** (le plan en liste déjà pour L17, L18 et L19) :
- coût d'entrée : facture de 1 000,00 € HT avec 20,00 € d'escompte sur deux lignes de 600,00 € et 400,00 € : 12,00 € et 8,00 € déduits ; en franchise en base, facture de 100,00 € HT et 20,00 € de TVA : coût d'entrée 120,00 € ; escompte conditionnel : rien à la saisie (D1) ;
- coût moyen sur stock négatif : − 2 en stock à 4,0000 €, entrée de 10 à 5,0000 € : coût moyen 5,0000 €, stock 8 (D1) ;
- état du stock au 31/12 : quantités et valeur lues dans `stock_apres` et `valeur_apres` du dernier mouvement de chaque produit au plus tard ce jour ; produit négatif compté à 0 € et listé à part (D2) ;
- validation sans numéro du fournisseur : refusée ; facture du livre de police : permise ; brouillon importé refusé : ne se valide plus (D3) ;
- avoir : retour du 28/02, note datée du 05/03 notée le 10/03 : stock sorti le 28/02, TVA minorée en mars ; note datée du 25/02 alors que février est déclaré : mars, avec le message de retard ; avoir sans retour de 30,00 € HT sur une ligne de 10 articles dont 4 restent : coût baissé de 12,00 € (D4) ;
- selon Q5.4, option a : achat « Facture à recevoir » validé le 28/02 : stock entré au coût attendu, aucune TVA en février ; facture du 05/03 jointe le 10/03 : TVA en mars, coût corrigé ; facture datée du 25/02 jointe alors que février est déclaré : TVA en mars, avec le message de retard ;
- barème : coût 18,7497 € HT à 20 %, sans bénéfice : 23,00 € à l'euro, 25,00 € au multiple de 5, 29,00 € en 9 ; « Denrée alimentaire » : seuil × 1,10 (D5, C10) ;
- doublon : même fournisseur, « FA-2027-001 » puis « fa-2027-001 » dans le même établissement : refusé ; puis « FA 2027 001 » : avertissement, validation permise ; « 1-23 » puis « 12-3 » : avertissement, jamais de refus ; dans un autre établissement : permis, carte de l'« À faire » de la société ; le refus ne nomme aucun autre établissement (D6) ;
- éco-contribution : 2 × 0,42 € sur une ligne ; remise qui laisserait la ligne sous 0,84 € : refusée (D7) ;
- isolation : un produit, un achat, un mouvement, un inventaire, une alerte d'un autre établissement n'existent pas (« Page introuvable. ») ; une fiche désignée par un `id` : introuvable ; un administrateur d'une sélection ne voit aucun doublon d'un établissement hors de sa portée ; un compte d'un cabinet n'ouvre aucun écran de cette partie dans un établissement ;
- concurrence : M5.56 ;
- navigateur : chaque geste de N5.1 à N5.9 (et N5.10, N5.11 selon les questions), chaque fonctionnalité ajoutée aux écrans existants (E5.1 à E5.14), chaque défaut corrigé (F5.1 à F5.19).

**Ce que la partie 5 prépare pour les parties 12 et 19.** Rien de ces parties ne se code ici ; la partie 5 seulement ne leur ferme rien :
- la contrainte sur `mouvements_stock.type` réserve dès maintenant les types `comptage`, `casse`, `cession` (partie 19) et `livre_police`, `correction_livre`, `depot`, `restitution_depot` (partie 12), refusés tant que leur document n'existe pas ;
- `stock_apres`, `valeur_apres` et `totaux_stock` donnent la valeur à une date dont la cession (sortie au coût moyen, `societe-et-etablissements.md`) et le comptage auront besoin ;
- aucune décision sur les unités ni les catégories : `quantite_nette` et `unite_mesure` ne servent qu'au prix à l'unité de l'étiquette (Q5.3), jamais à la quantité vendue (Q5.1) ;
- la dépréciation est une écriture de la comptabilité (étape 5), jamais un mouvement de stock (D2) ;
- l'import d'un catalogue (partie 19) passera par la même naissance : il prépare un inventaire d'ouverture ou une facture d'achat, jamais un produit seul.

## 4. Décisions de droit

Sept décisions nouvelles, D1 à D7, prêtes à copier dans `cahier/4-a-faire-verifier-par-un-professionnel.md` sous les numéros que le coordinateur leur donnera (les repères D1 à D7 de cette étude sont locaux). Elles suivent les rubriques demandées : Question, Décision de Claude, Pourquoi, Ce que PILIQI fait, Sources, État. Suivent trois compléments d'entrées existantes (cahier/4 · R12, cahier/4 · R14, cahier/4 · D12) et les lignes du tableau récapitulatif. Le contrôle d'une remise à la vente sous le seuil de revente à perte n'est pas décidé ici : c'est un choix de produit (Q5.7).

### Texte de D1

```markdown
## D1 · Coût d'entrée d'un produit dans le stock et méthode d'évaluation

**Question.** Quel coût entre au stock quand un achat se valide, et comment PILIQI valorise-t-il le stock ?

**Décision de Claude : le coût d'entrée d'une ligne d'achat est son HT net de la facture (remises, rabais et escompte qui y figurent déduits), plus sa part des frais d'approche et des droits de douane, plus la TVA que la société ne peut pas déduire ; le stock se valorise au coût moyen pondéré, recalculé à chaque entrée, seule méthode de PILIQI.**

**Pourquoi**

- Le coût d'acquisition d'un stock comprend le prix d'achat, les droits de douane, les taxes non récupérables, le transport et la manutention, « après déduction des rabais commerciaux, remises, escomptes de règlement » obtenus ; la règle est la même en comptabilité et en fiscalité.
- Des biens interchangeables s'évaluent au coût moyen pondéré ou au premier entré, premier sorti ; le dernier entré, premier sorti est refusé sans justification. PILIQI garde une seule méthode, la même chaque année, que le plan applique déjà (10 en stock à 4,0000 € et 10 achetés à 5,0000 € : 4,5000 €).
- Un escompte conditionnel (payé seulement en cas de règlement rapide) n'est pas obtenu à la facture : il ne réduit le coût qu'une fois obtenu, et le fournisseur le constate par une note d'avoir.
- En franchise en base, au remboursement forfaitaire agricole et en activité exonérée de TVA, la TVA d'un achat n'est pas récupérable : elle fait partie du coût, comme pour une charge (`charges-et-tva.md`) et pour un établissement hors des territoires de la TVA (`territoires-et-ventes-hors-de-france.md`).
- La TVA étrangère facturée à tort n'est ni déductible ni dans le coût (cahier/4 · R16) : elle se régularise.

**Ce que PILIQI fait**

1. 073 garde la remise de chaque ligne et un « Escompte déduit sur la facture » en montant HT, seulement quand la facture l'a déjà déduit ; il se répartit entre les lignes selon leur HT, par cumul, au centime, comme les frais d'approche, et baisse leur coût d'entrée ; la TVA reste celle qu'écrit la facture.
2. Un escompte conditionnel ne se saisit pas sur l'achat : obtenu, il arrive par un avoir du fournisseur sans retour (D4).
3. En franchise en base, au remboursement forfaitaire agricole et en activité exonérée de TVA, la TVA de la facture d'un fournisseur établi en France ou à Monaco se répartit sur ses lignes par cumul, au centime, et entre dans leur coût d'entrée ; aucune n'est déductible.
4. Coût d'entrée unitaire d'une ligne : (HT net + part des frais d'approche et des droits + TVA non récupérable) ÷ quantité, au dix-millième le plus proche (un demi au-dessus).
5. Coût moyen après une entrée : (valeur du stock + coût d'entrée de la ligne) ÷ (quantité en stock + quantité entrée), au dix-millième le plus proche ; quand le stock avant l'entrée est nul ou négatif (vente sans stock), le coût moyen devient le coût d'entrée unitaire et la valeur, la quantité après l'entrée × ce coût, jamais sous 0 € (− 2 en stock, 10 entrés à 5,0000 € : 8 en stock à 5,0000 €, valeur 40,00 €).
6. Une vente sort au coût moyen sans le changer ; un retour au fournisseur sort au coût de sa ligne et recalcule le coût moyen (règle existante).
7. Chaque mouvement garde la quantité, la valeur et le coût moyen après lui ; la valeur du stock à une date se lit au dernier mouvement de chaque produit à cette date, jamais en rejouant tout le grand livre.
8. Règles : à écrire dans `achats-et-stock.md` (« Achats et stock », coût d'entrée et coût moyen) et `prix-et-tva.md` (« Achats », escompte et TVA non récupérable).

**Sources**

- BOI-BIC-PDSTK-20-20-10-10, version du 12/09/2012 en vigueur, § 1, § 20, § 30, § 40 et § 140 : lu le 10/12/2026.
- Code de commerce, L. 123-12, et CGI, art. 38, 3 : résumés (Légifrance refuse la lecture automatique, 10/12/2026).
- cahier/4 · R12 et cahier/4 · R16 (frais d'approche, droits de douane, TVA étrangère).

**État.** Décision prise le 10/12/2026 (étude de complétude de la partie 5). Règles à compléter. Maquette à mettre à jour (E5.5, F5.17). À faire confirmer : que l'escompte conditionnel ne se déduit qu'une fois obtenu, par la note d'avoir ; que l'arrondi du coût moyen au dix-millième le plus proche convient ; qu'une société mixte (`charges-et-tva.md`, « Société mixte ») n'applique pas son prorata à la TVA de ses marchandises. Réponse d'un professionnel : en attente.
```

### Texte de D2

```markdown
## D2 · Inventaire de fin d'exercice, état du stock à une date, dépréciation

**Question.** Que PILIQI doit-il donner à la société pour l'inventaire de fin d'exercice, et qui fixe une dépréciation ?

**Décision de Claude : PILIQI donne l'état du stock valorisé au coût moyen à toute date, en PDF et en Excel, établissement par établissement ; le comptage qui corrige les quantités vient de la partie 19 ; une dépréciation est une écriture de la comptabilité (étape 5), jamais un mouvement de stock.**

**Pourquoi**

- Tout commerçant contrôle par inventaire, au moins une fois tous les douze mois, l'existence et la valeur de ses éléments d'actif.
- Les stocks s'évaluent au prix de revient, ou au cours du jour à la clôture s'il est plus bas ; l'écart se constate par une dépréciation, quand la perte est probable et chiffrée, sans forfait.
- PILIQI connaît les quantités et le coût moyen du grand livre ; il ne connaît ni l'état réel des articles ni leur cours du jour : il prépare, le comptable décide.

**Ce que PILIQI fait**

1. La fenêtre « État du stock à une date » (N5.8) s'ouvre depuis « Produits » et depuis « Télécharger les documents » ; la date se choisit, la fin du dernier exercice proposée.
2. Pour chaque produit suivi en stock à cette date : référence, nom, quantité, coût moyen, valeur HT, date de la dernière vente ; total de l'établissement. Un produit à quantité négative compte 0 € et se liste à part ; un objet d'occasion compte à son prix d'achat (partie 12).
3. Les chiffres se lisent dans la quantité et la valeur gardées après chaque mouvement (D1) et dans les totaux du jour, jamais en relisant tous les documents.
4. L'état dit « Quantités du grand livre, sans comptage » tant que l'établissement n'a pas de fiche de comptage validée à cette date (partie 19).
5. L'état se montre au propriétaire et à qui a « Produits : voir la valeur totale du stock » dans l'établissement ; le cabinet lié le lit dans le dossier de son client (`isolation-et-lectures.md`) ; le téléchargement s'inscrit au journal d'audit (date, établissement, format, jamais son contenu).
6. PILIQI ne calcule aucune dépréciation ; l'aide dit que le comptable la fixe, et la colonne « Dernière vente » l'aide à repérer le stock qui ne se vend plus.
7. Règles : à écrire dans `achats-et-stock.md` et `emails-audit-fichiers.md` (« Téléchargement des documents par période »).

**Sources**

- Code de commerce, L. 123-12 ; CGI, art. 38, 3 : résumés (Légifrance, 403).
- BOI-BIC-PDSTK-20-20-10-20 et BOI-BA-BASE-20-30-20-10 (dépréciation) : résumés.
- BOI-BIC-PDSTK-20-20-10-10, § 20 : lu le 10/12/2026.

**État.** Décision prise le 10/12/2026 (étude de complétude de la partie 5). Règles à compléter. Maquette à mettre à jour (N5.8, E5.1, E5.12). À faire confirmer : qu'un état tiré du grand livre, sans comptage, est un document de travail utile à l'inventaire tant que la partie 19 n'est pas codée ; qu'une quantité négative se compte à zéro. Réponse d'un professionnel : en attente.
```

### Texte de D3

```markdown
## D3 · Valider une facture d'achat : ce qui est exigé, ce qui s'aide, la facture reçue refusée

**Question.** Que PILIQI exige-t-il avant de valider un achat, et que devient le brouillon d'une facture reçue que la société refuse ou conteste ?

**Décision de Claude : la validation exige le fournisseur, le numéro et la date de sa facture et, par taux, le HT et la TVA qu'elle écrit ; une aide liste les autres mentions sans que PILIQI les vérifie ; le brouillon d'une facture reçue refusée ou contestée ne se valide plus ; une facture validée ne se refuse plus : elle se corrige par un avoir du fournisseur.**

**Pourquoi**

- La TVA ne se déduit que si elle figure sur une facture qui porte les mentions de la loi ; depuis le 01/09/2026, le SIREN du client, la catégorie de l'opération, l'option pour les débits et l'adresse de livraison quand elle diffère s'y ajoutent.
- Le numéro du fournisseur est le seul moyen de reconnaître une facture et d'éviter de la saisir deux fois (D6).
- Une facture refusée n'est pas due : elle ne doit ni entrer en stock ni ouvrir une déduction ; les statuts du cycle de vie se transmettent par la plateforme (partie 9).

**Ce que PILIQI fait**

1. « Valider » est refusé sans numéro ou sans date de la facture du fournisseur : « Saisissez le numéro et la date de la facture du fournisseur : ils sont sur sa pièce. » La facture que crée le livre de police garde le n° de police (règle existante) ; un achat « Facture à recevoir », si l'éditeur le retient (Q5.4), garde le numéro et la date du bon de livraison jusqu'à l'arrivée de la facture, sans que sa TVA compte.
2. Une bulle « i » de 073 liste les mentions qui conditionnent la déduction (nom, adresse et n° de TVA du fournisseur, SIREN de votre société, date et numéro, désignation, quantité, prix HT, taux et montant de la TVA par taux) et dit : « S'il en manque une, demandez une facture rectificative au fournisseur. » PILIQI ne les vérifie pas.
3. Un brouillon importé d'une facture reçue, refusée ou contestée par le propriétaire ou un administrateur autorisé, porte « Refusée » ou « Contestée », ne se valide plus, n'entre pas en stock, et les produits qu'il proposait de créer ne naissent pas ; une facture rectificative reçue ensuite arrive en nouveau brouillon.
4. Une facture déjà validée ne se refuse plus dans PILIQI : la société demande un avoir au fournisseur (D4).
5. Règles : à écrire dans `achats-et-stock.md` et `facture-electronique.md`.

**Sources**

- CGI, art. 271, II, 1, a, et annexe II, art. 242 nonies A ; au CIBS dès le 01/01/2027 (ordonnance n° 2026-671), article du droit à déduction non trouvé le 10/12/2026.
- Décret n° 2022-1299 et FAQ de la DGFiP sur les mentions nouvelles : résumés.
- Norme XP Z12-012 et statuts du cycle de vie : résumés (partie 9).

**État.** Décision prise le 10/12/2026 (étude de complétude de la partie 5). Règles à compléter. Maquette à mettre à jour (E5.5, E5.6). À faire confirmer : qu'une facture d'achat sans le SIREN du client reste déductible tant que les autres mentions y sont ; que la date exigée est celle de la facture, et non celle de sa réception. Réponse d'un professionnel : en attente.
```

### Texte de D4

```markdown
## D4 · Avoir d'un fournisseur sur un achat : date de la note, retour sans note, avoir sans retour

**Question.** Quand la TVA déductible d'un achat de marchandises diminue-t-elle après un retour ou une réduction de prix, et que fait PILIQI tant que la note d'avoir du fournisseur n'est pas arrivée ?

**Décision de Claude : le stock sort le jour du retour ; la TVA déductible diminue au mois de la date de la note d'avoir du fournisseur, ou au mois en cours quand ce mois est déjà déclaré ; un retour sans note reste « Note d'avoir à recevoir » et ne réduit encore aucune TVA ; un avoir sans retour (rabais, ristourne, escompte obtenu après coup) réduit la TVA déductible et le coût de la part encore en stock.**

**Pourquoi**

- La règle est celle d'un avoir sur une charge (cahier/4 · R14) : le client réduit sa déduction de la TVA que porte la note d'avoir, quand il la détient ; une note « nette de taxe » n'oblige à rien réduire.
- La marchandise retournée n'est plus en stock dès son départ, note ou pas.
- Une réduction de prix obtenue après l'achat baisse le coût d'acquisition (D1) ; elle ne touche que ce qui reste en stock, le reste ayant déjà été vendu.

**Ce que PILIQI fait**

1. Un avoir fournisseur porte la date du retour, qui date son mouvement de stock, et, quand elle est reçue, la date de la note du fournisseur, qui date sa TVA ; sans note, il s'émet « Note d'avoir à recevoir » : le stock sort, aucune TVA ne diminue, ses montants restent ceux que PILIQI propose.
2. « Noter la note d'avoir » (N5.7) recopie le numéro, la date, la pièce et les montants par taux de la note, qui priment, avec les tolérances des achats ; la date ne peut pas être à venir.
3. La TVA de l'avoir compte au mois de la date de la note ; quand ce mois est déjà déclaré, au mois en cours, avec le message de retard de `tva-exigible-et-regimes.md`.
4. Un avoir sans retour porte, sur une ligne de la facture d'achat, un montant HT sans quantité ; il ne rend jamais plus que le HT restant de la ligne ; il baisse la valeur du stock du produit de : HT de l'avoir sur la ligne × (le plus petit du stock du produit et de la quantité de la ligne) ÷ quantité de la ligne, arrondi une fois au centime, jamais sous 0 € ; le reste est un rabais obtenu sur des marchandises vendues, que la comptabilité reprend (étape 5).
5. Tant qu'une note manque, l'avoir est dans le filtre « Note d'avoir à recevoir » de 019 et dans l'« À faire » de qui voit les avoirs fournisseur, après 30 jours.
6. Règles : à écrire dans `achats-et-stock.md` (avoir fournisseur), `prix-et-tva.md` (« Achats ») et `tva-exigible-et-regimes.md` (« Réelle »).

**Sources**

- cahier/4 · R14 et ses sources (BOI-TVA-DECLA-30-20-20-20 ; directive 2006/112/CE, art. 185 ; CIBS L. 224-7, L. 224-2, L. 224-3).
- BOI-BIC-PDSTK-20-20-10-10, § 40 (rabais, remises et escomptes obtenus) : lu le 10/12/2026.

**État.** Décision prise le 10/12/2026 (étude de complétude de la partie 5). Règles à compléter. Maquette à mettre à jour (N5.3, N5.7, E5.7). Le point 4 change une règle de l'éditeur, qui limite l'avoir à ce qui reste retournable et en stock : soumis à l'éditeur (C12 de l'étude). À faire confirmer : les deux questions de cahier/4 · R14 ; que la baisse du coût au prorata de ce qui reste en stock convient ; le délai de 30 jours avant l'« À faire ». Réponse d'un professionnel : en attente.
```

### Texte de D5

```markdown
## D5 · Seuil de revente à perte, barème et prix imposés

**Question.** Le barème et la fiche d'un produit peuvent-ils fixer un prix de vente sous le prix d'achat effectif ?

**Décision de Claude : le barème ne propose jamais un prix arrondi sous le seuil de revente à perte : il prend le cran suivant de sa formule ; la fiche avertit, sans refuser, quand le prix saisi est sous ce seuil ; un produit à prix imposé n'a pas de barème.**

**Pourquoi**

- Il est interdit de revendre ou d'annoncer la revente d'un produit en l'état à un prix inférieur à son prix d'achat effectif : le prix unitaire net de la facture d'achat, moins les autres avantages financiers, plus les taxes sur le chiffre d'affaires, les taxes spécifiques et le prix du transport ; l'amende est de 75 000 €.
- Pour les denrées alimentaires revendues au consommateur, le seuil est majoré de 10 % jusqu'au 15/04/2028, selon un résumé de l'administration à relire.
- La loi admet des exceptions (cessation ou changement d'activité, fin de saison, produits périssables menacés, réapprovisionnement à la baisse, alignement sur un concurrent…) : PILIQI ne peut pas refuser, il avertit.
- Sans bénéfice, un coût de 18,7497 € HT à 20 % donne 22,49964 € ; l'euro le plus proche (22,00 €), le multiple de 5 € (20,00 €) et le prix en 9 (19,00 €) seraient sous le seuil de 22,50 €.

**Ce que PILIQI fait**

1. Le seuil d'un produit est le coût d'entrée unitaire de sa dernière ligne d'achat validée (D1), × (1 + taux de TVA de la vente), arrondi au centime supérieur ; × 1,10 pour un produit coché « Denrée alimentaire revendue en l'état », coefficient daté, pris à sa date d'effet ; pour un produit né d'un inventaire d'ouverture, son coût saisi. Il se tient à chaque achat validé.
2. Le barème calcule comme aujourd'hui ; si le prix arrondi est sous le seuil, il prend le cran suivant de la formule (l'euro suivant, le multiple de 5 € suivant, le prix en 9 de la dizaine suivante) jusqu'à le dépasser : 23,00 €, 25,00 € et 29,00 € dans l'exemple ; sans « Arrondir », le seuil lui-même. « Essayer le barème » le montre avec « Arrondi au-dessus : le prix le plus proche serait sous votre prix d'achat. »
3. Sur la fiche, un prix saisi sous le seuil s'enregistre après l'avertissement « Ce prix est sous votre prix d'achat : la revente à perte est interdite, sauf exceptions (fin de série, cessation d'activité…). », inscrit au journal d'audit.
4. Un produit coché « Prix imposé (livre, presse) » n'est jamais tarifé par le barème : son prix se saisit sur la ligne d'achat qui le crée, puis sur sa fiche ; le livre rejoint les prix fixés par un tiers des « Limites connues » de `societe-et-etablissements.md`.
5. La remise à la vente sous le seuil est Q5.7 (partie 6).
6. Règles : à écrire dans `prix-et-tva.md` (« Arrondi du prix de vente ») et `societe-et-etablissements.md` (« Limites connues »).

**Sources**

- Code de commerce, L. 442-5 : texte non relu (Légifrance, 403, 10/12/2026) ; résumés de la DGCCRF (page refusée, 403) et de guides.
- Coefficient de 1,10 des denrées alimentaires et sa date de fin : résumé, à relire.
- Loi n° 81-766 du 10/08/1981 (prix du livre) : non relue.

**État.** Décision prise le 10/12/2026 (étude de complétude de la partie 5). Règle à compléter. Maquette à mettre à jour (E5.9, E5.2). Plan L19 à corriger (C10). À faire confirmer : le seuil sur la dernière facture, plutôt que sur celle des articles vendus ou sur le coût moyen ; la liste et la date de fin des denrées majorées ; que les droits de douane comptent parmi les taxes spécifiques. Réponse d'un professionnel : en attente.
```

### Texte de D6

```markdown
## D6 · Une facture d'achat saisie deux fois

**Question.** Comment PILIQI empêche-t-il qu'une même facture du fournisseur entre deux fois, et sa TVA se déduise deux fois ?

**Décision de Claude : dans un établissement, une seconde facture d'achat du même fournisseur avec le même numéro (sans la casse) est refusée, par la base, et un numéro qui lui ressemble avertit ; entre deux établissements de la société, et entre un achat et une charge, PILIQI ne refuse rien mais signale le doublon dans l'« À faire » de l'espace de la société.**

**Pourquoi**

- Une TVA ne se déduit qu'une fois, et une marchandise n'entre qu'une fois en stock.
- Un fournisseur numérote ses factures sans doublon : le couple fournisseur et numéro désigne une seule facture.
- Les charges refusent déjà une seconde charge du même fournisseur avec le même numéro dans la société (`charges-et-tva.md`).
- Refuser dans un établissement l'achat déjà saisi dans un autre révélerait cet autre établissement, ce qu'aucun écran d'un établissement ne fait (`isolation-et-lectures.md`).

**Ce que PILIQI fait**

1. Le numéro du fournisseur s'enregistre tel que saisi ; la base refuse deux factures validées du même établissement, du même fournisseur et du même numéro, comparé sans la casse ni les espaces de tête et de fin, hors la facture que crée le livre de police et, si l'éditeur le retient (Q5.4), un achat « Facture à recevoir » tant que sa facture n'est pas notée.
2. Une forme compacte du numéro (minuscules, sans espace, tiret, point ni barre) ne sert qu'à avertir, jamais à refuser, puisque « 1-23 » et « 12-3 » s'y confondent : à l'enregistrement d'un brouillon, PILIQI avertit « Cette facture du fournisseur ressemble à une facture déjà saisie dans cet établissement, sous le n° <numéro PILIQI> : vérifiez avant de valider. » ; le refus de la base dit « Cette facture du fournisseur est déjà saisie dans cet établissement, sous le n° <numéro PILIQI>. »
3. Un avoir fournisseur suit la même règle sur le numéro de la note, pour la même facture d'achat.
4. Chaque nuit, et à chaque validation, PILIQI cherche dans la société le même fournisseur et le même numéro, dans sa forme compacte, entre deux établissements, et entre un achat et une charge qui désigne la fiche de ce fournisseur ; il les montre dans la carte « Achats à vérifier » de l'« À faire » de l'espace de la société (N5.9), au propriétaire et à l'administrateur de tous les établissements, jamais dans un établissement.
5. « C'est vérifié », inscrit au journal d'audit, retire un doublon voulu ; sinon la société corrige par un avoir fournisseur ou par la correction de la charge.
6. Règles : à écrire dans `achats-et-stock.md`, `charges-et-tva.md` et `tableau-de-bord.md` (« À faire »).

**Sources**

- CGI, art. 271 ; au CIBS dès le 01/01/2027, article non trouvé le 10/12/2026.
- `charges-et-tva.md` (« Fenêtre « Ajouter une charge » ») et plan L17 (« anciennes maquettes n° 2 (doublon d'une facture d'achat) »).

**État.** Décision prise le 10/12/2026 (étude de complétude de la partie 5). Règles à compléter. Maquette à mettre à jour (N5.9, E5.5 ; voir C9). Sans question de droit. Réponse d'un professionnel : en attente.
```

### Texte de D7

```markdown
## D7 · Contributions comprises dans le prix : éco-contribution DEEE et rémunération pour copie privée

**Question.** Comment PILIQI montre-t-il sur les ventes l'éco-contribution d'un équipement électrique et la rémunération pour copie privée d'un support d'enregistrement ?

**Décision de Claude : la fiche d'un produit et d'un article fabriqué garde, facultatifs, le montant unitaire TTC de son éco-contribution DEEE et celui de sa copie privée ; chaque ligne de vente les recopie et les fige ; le ticket et la facture les montrent « dont » sous la ligne ; ils restent dans le prix et dans la base de la TVA, et une remise ne les réduit jamais ; la facture d'un professionnel porte en pied le total de la copie privée et la mention de son remboursement possible.**

**Pourquoi**

- Le vendeur d'un équipement électrique ou électronique ménager répercute à l'identique, jusqu'au client, le coût unitaire de la gestion de ses déchets, que le client voit à part du prix.
- Pour l'ameublement, l'obligation d'affichage a pris fin le 31/12/2025, sauf texte plus récent : PILIQI n'en a pas de champ.
- Le vendeur d'un support d'enregistrement informe l'acheteur du montant de la copie privée ; un acheteur professionnel peut en obtenir le remboursement, ce que sa facture rappelle.
- Ces montants font partie du prix : ils portent la TVA du produit.

**Ce que PILIQI fait**

1. La fiche porte « Éco-contribution DEEE (TTC, comprise dans le prix) » et « Copie privée (TTC, comprise dans le prix) », vides par défaut, modifiables à tout moment par qui modifie le produit, chaque changement inscrit au journal d'audit.
2. Chaque ligne de vente recopie ces montants × la quantité, figés à l'émission ; une remise qui laisserait la ligne sous leur somme est refusée : « Une remise ne réduit pas l'éco-contribution ni la copie privée. »
3. Le ticket et la facture écrivent sous la ligne « dont éco-contribution : X € » et « dont copie privée : Y € » ; la facture d'un client professionnel écrit en pied « Dont rémunération pour copie privée : Z €. Un professionnel peut en obtenir le remboursement. »
4. Ces montants restent dans le TTC et le HT de la ligne, au taux du produit, sans ligne de TVA à part.
5. L'aide dit que la notice de la copie privée se remet à l'acheteur, ce que PILIQI ne fait pas.
6. Règles : à écrire dans `catalogue.md`, `prix-et-tva.md` et `documents-de-vente.md` (« Mentions »).

**Sources**

- Code de l'environnement, L. 541-10-20 : non relu (résumés ; page de l'INERIS sans la partie législative).
- Code de l'environnement, L. 541-10-21, et question écrite au Sénat, réponse publiée le 25/03/2025 : lue ; proposition de loi n° 1315 de l'Assemblée nationale, adoption inconnue.
- CPI, L. 311-4-1 (loi n° 2011-1898) et décret n° 2013-1141 : non relus (résumés).

**État.** Décision prise le 10/12/2026 (étude de complétude de la partie 5). Règles à écrire. Maquette à mettre à jour (E5.2, E5.3, N5.1). À faire confirmer : que l'éco-contribution ne vise que les équipements ménagers ; la fin de l'affichage pour l'ameublement ; le texte exact de la mention de copie privée ; si la facture électronique transmet ces montants comme ligne ou comme note (partie 9). Réponse d'un professionnel : en attente.
```

### Complément de cahier/4 · R12 (à ajouter à l'entrée existante)

- **Ce que PILIQI fait, nouveau point :** « Le coût d'entrée d'une ligne d'achat déduit l'escompte déjà déduit sur la facture, et comprend la TVA non récupérable en franchise en base, au remboursement forfaitaire agricole et en activité exonérée de TVA ; le coût moyen se recalcule à chaque entrée (D1 de l'étude de la partie 5). »
- **Questions au professionnel, à compléter par :** « L'arrêté prévu par l'art. L. 213-77 du CIBS (taux de change dès le 01/01/2027) n'a pas été trouvé le 10/12/2026 : est-il publié ? »
- **État, à compléter par :** « Complétée le 10/12/2026 (étude de complétude de la partie 5). »

### Complément de cahier/4 · R14 (à ajouter à l'entrée existante)

- **Ce que PILIQI fait, nouveau point :** « Un avoir fournisseur sur un achat de marchandises suit la même règle : la TVA diminue au mois de la date de la note, ou au mois en cours quand ce mois est déjà déclaré ; un retour sans note reste « Note d'avoir à recevoir » ; un avoir sans retour baisse le coût de ce qui reste en stock (D4 de l'étude de la partie 5). »
- **État, à compléter par :** « Complétée le 10/12/2026 (étude de complétude de la partie 5). »

### Complément de cahier/4 · D12 (à ajouter à l'entrée existante)

- **Ce que PILIQI fait, point 1, à compléter par :** « Le registre des achats se tire des factures d'achat validées, nettes de leurs avoirs fournisseur, avec la date, le fournisseur, le numéro de la pièce et le montant. »
- **Questions au professionnel, à compléter par :** « Le registre des achats d'un micro-entrepreneur qui revend des marchandises doit-il reprendre aussi ses charges, ou seulement ses achats de marchandises ? »
- **État, à compléter par :** « Complétée le 10/12/2026 (étude de complétude de la partie 5). »

### Lignes du tableau récapitulatif

```markdown
| D1 | Coût d'entrée et méthode d'évaluation du stock | HT net (remises et escompte de la facture déduits) + frais d'approche et droits + TVA non récupérable ; coût moyen pondéré à chaque entrée, seule méthode ; stock négatif : coût de l'entrée | `achats-et-stock.md`, `prix-et-tva.md` | Décision prise le 10/12/2026 ; règles et maquette à mettre à jour ; réponse en attente |
| D2 | Inventaire de fin d'exercice | État du stock valorisé à toute date, PDF et Excel ; comptage en partie 19 ; dépréciation par la comptabilité, jamais un mouvement | `achats-et-stock.md`, `emails-audit-fichiers.md` | Décision prise le 10/12/2026 ; règles et maquette à mettre à jour ; réponse en attente |
| D3 | Valider une facture d'achat | Fournisseur, numéro, date, HT et TVA par taux exigés ; aide sur les mentions ; brouillon reçu refusé ou contesté non validable ; facture validée corrigée par un avoir | `achats-et-stock.md`, `facture-electronique.md` | Décision prise le 10/12/2026 ; règles et maquette à mettre à jour ; réponse en attente |
| D4 | Avoir d'un fournisseur sur un achat | Stock au retour ; TVA au mois de la note ; « Note d'avoir à recevoir » ; avoir sans retour sur le coût du stock restant | `achats-et-stock.md`, `prix-et-tva.md`, `tva-exigible-et-regimes.md` | Décision prise le 10/12/2026 ; avoir sans retour soumis à l'éditeur (C12) ; règles et maquette à mettre à jour ; réponse en attente |
| D5 | Revente à perte et barème | Jamais de prix arrondi sous le seuil ; cran suivant ; avertissement sur la fiche ; denrées × 1,10 ; prix imposé sans barème | `prix-et-tva.md`, `societe-et-etablissements.md` | Décision prise le 10/12/2026 ; règle, maquette et plan L19 à mettre à jour ; réponse en attente |
| D6 | Facture d'achat en double | Refus dans l'établissement par la base sur le numéro sans la casse ; avertissement sur un numéro qui lui ressemble ; doublons entre établissements et avec une charge dans l'« À faire » de la société | `achats-et-stock.md`, `charges-et-tva.md`, `tableau-de-bord.md` | Décision prise le 10/12/2026 ; règles et maquette à mettre à jour ; réponse en attente |
| D7 | Éco-contribution DEEE et copie privée | Montants sur la fiche, recopiés et figés sur la ligne, « dont » sous la ligne, jamais réduits par une remise ; copie privée en pied de la facture d'un professionnel | `catalogue.md`, `prix-et-tva.md`, `documents-de-vente.md` | Décision prise le 10/12/2026 ; règles à écrire ; textes non relus ; réponse en attente |
```

## 5. Questions pour l'éditeur

Huit choix de produit. Le droit est tranché en section 4. Chaque question nomme l'écran qu'elle change ; l'option a est mon choix par défaut, qui s'applique si l'éditeur ne répond pas autrement.

### Q5.1 · Vendre au poids, au volume ou à la longueur ?

**Écran changé.** Aucun avec l'option a ; avec l'option b, 073, N5.2, la fiche d'un produit (E5.2) et les écrans de vente de la partie 6.

**Le contexte.**
- Les quantités sont entières (`ecrans.md`) et le stock se compte en unités.
- Une épicerie en vrac, un fromager, un caviste au litre, une quincaillerie au mètre vendent des quantités décimales.
- La partie 4 a posé la même question pour les services (Q4.7) ; une facture reçue en unités de poids passe déjà en saisie manuelle (`facture-electronique.md`).

**Les options.**
- **a. Recommandée : quantités entières, unité « pièce » ;** le vrac se vend en conditionnements (sachet de 250 g, bouteille), un produit par conditionnement ; les unités de mesure attendent la partie 19.
  - Conséquences : rien à coder ; un commerce au poids ne peut pas encore tout vendre dans PILIQI, ce que la page d'inscription dit.
- **b. Quantité à trois décimales pour un produit coché « Vendu au poids, au volume ou à la longueur »,** avec son unité (kg, l, m), saisie à la main.
  - Conséquences : `ecrans.md` change ; le stock, le coût moyen et le grand livre passent en millièmes ; tous les calculs de vente et d'achat changent ; une balance reliée resterait exclue (instrument de mesure contrôlé).
- **c. L'option b avec une balance reliée.**
  - Conséquences : matériel certifié, pilote par poste ; très long.

### Q5.2 · Gérer les tailles et les couleurs d'un même modèle ?

**Écran changé.** Avec l'option a, aucun ; avec l'option b, 015, 073 et la fiche d'un produit.

**Le contexte.**
- `produits` a `taille` et `couleur`, une fiche par variante.
- Une boutique de vêtements reçoit un modèle en six tailles et trois couleurs : dix-huit lignes d'achat.

**Les options.**
- **a. Recommandée : une fiche par variante, comme aujourd'hui ;** la liste se filtre par taille et couleur ; le regroupement par modèle attend la partie 19.
  - Conséquences : rien à coder ; la saisie d'un achat reste longue pour un grand assortiment.
- **b. Un modèle et ses variantes,** saisis en grille sur l'achat (taille × couleur), chaque variante gardant son stock, son code-barres et son coût moyen.
  - Conséquences : une table de modèles, une grille dans 073 et dans la fiche ; les règles « une ligne par produit » restent par variante.

### Q5.3 · Imprimer des étiquettes de prix ?

**Écran changé.** Avec l'option a, la fiche d'un produit (champs) ; avec l'option b, N5.10.

**Le contexte.**
- Le prix TTC s'affiche sur le produit ou à côté ; un produit préemballé vendu au poids ou au volume porte aussi son prix au kilo ou au litre [S6].
- PILIQI n'imprime aucune étiquette.

**Les options.**
- **a. Recommandée : les étiquettes en partie 19 ;** la partie 5 garde dès maintenant, facultatives, la quantité nette et l'unité de mesure sur la fiche, pour le prix à l'unité.
  - Conséquences : deux colonnes ; l'étiquetage reste hors de PILIQI jusqu'à la partie 19.
- **b. Une planche d'étiquettes en PDF dès la partie 5** (prix TTC, nom, référence, code-barres, prix à l'unité de mesure), depuis la liste des produits et depuis une facture d'achat validée (une étiquette par article reçu).
  - Conséquences : une fenêtre (N5.10), un modèle de planche (format A4, 3 × 8 étiquettes), un test par cas.
- **c. Rien.**
  - Conséquences : le commerçant étiquette ailleurs.

### Q5.4 · La marchandise arrive avant la facture ?

**Écran changé.** Avec l'option a, 073 (état « Facture à recevoir ») et 018 (filtre) ; avec l'option b, N5.11 ; avec l'option c, plusieurs écrans nouveaux.

**Le contexte.**
- Le fournisseur livre avec un bon de livraison ; la facture suit, parfois pour plusieurs livraisons.
- La règle parle d'une « réception » (`achats-et-stock.md`) sans la définir ; seule une facture validée fait entrer le stock.
- Une facture d'achat saisie à la main reste modifiable avec le droit de valider, tant qu'aucun rachat ni avoir ne la vise (S150).

**Les options.**
- **a. Recommandée : un achat « Facture à recevoir ».** Il se valide à la réception, sur le numéro et la date du bon de livraison et les prix attendus : le stock entre au coût attendu ; sa TVA ne compte pas, faute de facture. La facture arrivée, on la joint et on recopie son numéro, sa date et ses montants (S150) : sa TVA compte alors au mois de sa date, ou au mois en cours si ce mois est déjà déclaré, et le coût se corrige. L'aide l'explique ; le mot « réception » de la règle désigne cette validation.
  - Conséquences : un état, un filtre de 018 et une carte de l'« À faire » après 30 jours ; D3 admet le numéro du bon de livraison pour ce seul état ; l'unicité de D6 ne vaut qu'une fois la facture notée ; règles à écrire dans `achats-et-stock.md` et `tva-exigible-et-regimes.md` (« chaque achat au mois de la date de sa facture » n'a pas de cas pour un achat sans facture).
- **b. Un bon de réception numéroté** qui entre le stock au coût attendu, puis une facture qui le reprend et corrige le coût.
  - Conséquences : un document de plus (N5.11), un mouvement de plus, des écarts de coût à traiter ; long.
- **c. Commandes au fournisseur, réceptions et factures.**
  - Conséquences : un module d'achats complet ; très long.
- **d. Rien : l'achat attend sa facture.**
  - Conséquences : rien à coder ; la marchandise reçue ne se vend qu'avec le droit de vendre sans stock.

### Q5.5 · Quand partent les alertes de stock ?

**Écran changé.** Aucun ; le texte de l'e-mail.

**Le contexte.**
- La règle dit à qui partent les alertes de stock bas ou négatif (`emails-audit-fichiers.md`), pas quand.
- Une vente qui franchit le seuil d'un produit populaire peut se répéter vingt fois dans une journée.

**Les options.**
- **a. Recommandée : le « stock à surveiller » se met à jour aussitôt dans PILIQI, et un seul e-mail récapitulatif part chaque jour, à l'heure de l'établissement,** à chaque destinataire, avec les produits passés sous leur seuil ou en négatif ce jour-là.
  - Conséquences : une table (M5.49), une tâche planifiée, un modèle d'e-mail.
- **b. Un e-mail à chaque franchissement du seuil.**
  - Conséquences : plus simple ; des dizaines d'e-mails par jour dans un établissement actif.

### Q5.6 · Signaler un prix de vente à revoir après un achat plus cher ?

**Écran changé.** 015 (puce et filtre), fiche d'un produit (E5.2).

**Le contexte.**
- Le barème ne sert qu'à la naissance du produit (`prix-et-tva.md`) ; ensuite le prix de vente ne change qu'à la main.
- Quand le coût d'un produit monte, la marge baisse sans que rien ne le dise ; au-dessus du seuil de revente à perte, D5 avertit déjà.

**Les options.**
- **a. Recommandée : une puce « Prix à revoir »** quand, après un achat validé, le barème de l'établissement donnerait un autre prix ; la liste la filtre ; rien ne change sans geste ; « Appliquer le prix du barème » sur la fiche, inscrit au journal d'audit.
  - Conséquences : une colonne (`prix_a_revoir`), un filtre, un geste.
- **b. Rien.**
  - Conséquences : la société suit ses marges au tableau de bord.

### Q5.7 · Avertir d'une remise qui passe sous le prix d'achat ?

**Écran changé.** Écrans de vente de la partie 6 (004, 066, 067).

**Le contexte.**
- D5 empêche le barème de proposer un prix sous le seuil de revente à perte ; une remise à la vente peut y descendre.
- La loi admet des exceptions que PILIQI ne connaît pas.

**Les options.**
- **a. Recommandée : un avertissement sans refus** quand une remise met une ligne d'un produit suivi en stock sous son seuil, « Ce prix est sous votre prix d'achat. » ; la vente passe ; l'avertissement donné s'inscrit au journal d'audit.
  - Conséquences : la partie 6 lit `seuil_revente_perte_ttc` ; le vendeur sans droit sur la valeur du stock ne voit jamais le coût, seulement l'avertissement.
- **b. Un refus,** sauf pour qui peut accorder des remises, avec un motif obligatoire.
  - Conséquences : une saisie de plus en caisse ; un blocage lors des soldes.
- **c. Rien.**
  - Conséquences : la société en répond seule.

### Q5.8 · Garder l'historique daté du prix de vente ?

**Écran changé.** Fiche d'un produit (E5.2, onglet « Prix »).

**Le contexte.**
- Le prix de référence d'une annonce de réduction est le plus bas des 30 jours qui la précèdent (L. 112-1-1 [S5]) ; le professionnel doit pouvoir le justifier.
- La fiche ne garde que le prix du moment ; le journal d'audit garde les changements, sans écran pour les lire.

**Les options.**
- **a. Recommandée : un onglet « Prix » sur la fiche,** chaque prix avec sa date, son auteur et son origine (achat, inventaire, fiche), et la phrase « Prix le plus bas des 30 derniers jours : X € » ; ajout seul (M5.42).
  - Conséquences : une table, un onglet, aucun geste nouveau.
- **b. Rien.**
  - Conséquences : la société justifie par ses tickets.

## 6. Écrans nouveaux à dessiner, analyse des écrans existants et défauts à proposer

Les écrans nouveaux suivent le style des images acceptées des modules 1 et 2 : cartes à icône, chiffres mis en avant, puces d'état (« Brouillon », « Validé », « Note d'avoir à recevoir », « Prix à fixer », « Archivé »), filtres en pastilles, menu « ⋯ », peu de texte, explications dans les bulles « i », indigo dans le panneau d'un établissement, vert dans l'espace de la société. Les messages entre guillemets entrent au catalogue. Un geste qui ne change que l'affichage n'appelle pas le serveur. Les écrans existants ne se redessinent pas : la fin de cette partie les analyse un par un, puis liste à part les défauts.

Accès commun : aucun compte d'un cabinet, aucun expert-comptable déclaré n'ouvre un écran de cette partie dans un établissement d'un client (`cabinets.md`) ; ils lisent le stock et les achats depuis le dossier du client (parties 14 et 16). Un établissement qui n'a pas coché « Revente d'articles » n'a aucun de ces écrans, sauf l'article fabriqué (N5.1). Une société suspendue, résiliée ou révoquée, un établissement fermé ou cédé, les lisent sans rien écrire, avec le bandeau de lecture seule. Avant la validation de la société, les achats et l'inventaire d'ouverture se saisissent et se valident (`inscription-et-verification.md`) ; rien ne se vend. Chaque bouton suit la garde de son geste (section 3.4).

### N5.1 · « Nouvel article fabriqué » (partie 5, page, avec sa modification)

- **Accès.** « Produits » (015), bouton « Nouvel article fabriqué », et le menu « Catalogue » de tout établissement, pour qui a « Articles fabriqués : créer et modifier » ; « Cette page n'est pas ouverte à votre compte. » pour tout autre compte.
- **Contenu.**
  - Nom, référence (facultative, générée quand elle manque), code-barres (facultatif).
  - Prix TTC et taux de TVA, choisi dans les taux en vigueur du territoire de l'établissement ; dans un établissement « Restauration », deux taux, « Sur place » et « À emporter », proposés puis confirmés (`prix-et-tva.md`).
  - « Menu à prix unique » (Restauration) : ses composants, chacun avec son prix TTC à la carte ; sans eux, le menu ne se vend pas.
  - « Opération métier (CIBS L. 233-11) », cochée d'office, seulement pour une société dont la profession est déclarée dans ses réglages fiscaux.
  - « Éco-contribution DEEE » et « Copie privée », facultatives (D7).
  - Bulle « i » : « Un article que vous fabriquez ou préparez n'a ni stock, ni fournisseur, ni coût d'achat. Pour revendre un article acheté, saisissez sa facture d'achat. »
- **Boutons.** « Enregistrer » ; « Annuler » ; sur une fiche existante, « Archiver » ou « Restaurer ».
- **États.** Référence déjà prise : le message de la règle ; menu sans composant : « Ajoutez les composants du menu et leur prix à la carte : sans eux, il ne se vend pas. » ; taux absent du territoire : refus.

### N5.2 · « Inventaire d'ouverture » : saisie et validation (partie 5, page)

- **Accès.** 020 et 059, bouton « Nouvel inventaire d'ouverture », tant qu'aucun produit suivi en stock de l'établissement n'est vendu ; pour qui peut valider les achats et créer des produits.
- **Contenu.**
  - En-tête : numéro (donné à la validation), « Date du comptage » (exigée, jamais après aujourd'hui), note.
  - Lignes : produit existant ou nouveau (nom, référence, code-barres, taux), quantité entière, coût unitaire HT (six décimales au plus), prix de vente TTC proposé par le barème (D5 : jamais sous le seuil), valeur de la ligne ; une ligne par produit, choisir de nouveau un produit ajoute sa quantité.
  - Dans un établissement « Objets d'occasion » : une ligne « Objet d'occasion » (prix d'achat, n° dans l'ancien livre de police, stock 1), codée en partie 12.
  - Total HT de l'inventaire.
- **Boutons.** « Enregistrer le brouillon » ; « Valider l'inventaire » (fenêtre : « Les produits de cet inventaire entrent en stock au coût saisi. Un inventaire validé ne se modifie plus. ») ; « Supprimer le brouillon ».
- **États.** Après la première vente : « Votre établissement a déjà vendu un produit suivi en stock : un inventaire d'ouverture n'est plus possible. Vos produits entrent désormais par vos factures d'achat. » ; plusieurs inventaires validés : chacun dans la liste (plan L19).

### N5.3 · « Nouvel avoir fournisseur » (partie 5, fenêtre depuis 019 et 058)

- **Accès.** Bouton « Nouvel avoir fournisseur » de 019 et 058, pour qui a « Avoirs fournisseur : créer ».
- **Contenu.** Recherche d'une facture d'achat validée de l'établissement (n° PILIQI, n° du fournisseur, fournisseur, date) ; puis la page de l'avoir déjà codée depuis la fiche de l'achat, avec en plus « Date du retour », « Avoir sans retour (rabais, ristourne, escompte) » qui remplace la quantité par un montant HT (D4), et la note du fournisseur facultative (n°, date, pièce).
- **Boutons.** « Continuer » ; « Émettre l'avoir ».
- **États.** Aucune facture validée : « Un avoir fournisseur se fait sur une facture d'achat validée de cet établissement. » ; facture visée par un rachat (livre de police) : non proposée ; ligne entièrement retournée : grisée, « Déjà retournée ».

### N5.4 · « Déclaration en douane » (partie 5, fenêtre)

- **Accès.** Fiche d'un achat de nature « Importation », et la liste « Dédouanement à compléter » (018) ; pour qui a « Factures d'achat : valider ».
- **Contenu.** N° et date de la déclaration ; taux de change de la déclaration (huit décimales) ; par taux, base et TVA autoliquidée recopiées ; droits de douane ; pièce (PDF) ; rappel « Mois de la TVA : celui de la déclaration ».
- **Boutons.** « Enregistrer la déclaration » (une seule fois par achat).
- **États.** Achat déjà visé par un avoir fournisseur : « Le coût ne se corrige plus : un avoir fournisseur vise déjà cet achat. La TVA de la déclaration s'enregistre quand même. » ; déclaration déjà saisie : lecture seule.

### N5.5 · « Rattacher une facture de frais » (partie 5, fenêtre)

- **Accès.** Fiche d'un achat validé, bouton « Rattacher des frais » ; pour qui a « Factures d'achat : valider ».
- **Contenu.** Facture du transporteur ou du transitaire : fournisseur, n°, date, HT, TVA par taux, pièce ; aperçu de la répartition de son HT entre les lignes de l'achat selon leur valeur, au centime (10,00 € sur trois lignes de même valeur : 3,33, 3,33 et 3,34).
- **Boutons.** « Rattacher ».
- **États.** Facture de frais déjà rattachée : refus ; bulle « i » : « Une facture de transport rattachée à aucun achat se dépose dans les charges. »

### N5.6 · « Régulariser la TVA étrangère » (partie 5, fenêtre)

- **Accès.** Liste « TVA étrangère à régulariser » (018) et fiche de l'achat ; pour qui a « Factures d'achat : valider ».
- **Contenu.** Trois choix : « Facture rectificative reçue » (pièce), « Remboursement obtenu » (date), « Autre » (motif obligatoire) ; rappel du montant de TVA étrangère recopié.
- **Boutons.** « Noter la régularisation ».
- **États.** Après la note : l'achat sort de la liste, la régularisation se lit sur sa fiche.

### N5.7 · « Noter la note d'avoir » (partie 5, fenêtre, D4)

- **Accès.** Fiche d'un avoir fournisseur « Note d'avoir à recevoir », et son filtre dans 019 ; pour qui a « Avoirs fournisseur : créer ».
- **Contenu.** N° de la note, date de la note (jamais à venir), pièce ; par taux, HT et TVA de la note, avec les montants proposés par PILIQI à côté et les tolérances ; case « Note nette de taxe » ; phrase grise « La TVA déductible diminue au mois de la date de la note, ou au mois en cours si ce mois est déjà déclaré. »
- **Boutons.** « Enregistrer la note ».
- **États.** Écart au-delà des tolérances : confirmation, puis « TVA à vérifier » ; même n° de note déjà noté pour cette facture : refus (D6).

### N5.8 · « État du stock à une date » (partie 5, fenêtre, D2)

- **Accès.** « Produits » (015, menu « ⋯ ») et « Télécharger les documents » (014) ; pour le propriétaire et qui a « Produits : voir la valeur totale du stock » ; dans l'espace de la société (108), pour qui voit tous les établissements choisis.
- **Contenu.** Date (la fin du dernier exercice proposée) ; format PDF ou Excel ; case « Seulement les produits en stock » ; aperçu : nombre de produits, valeur HT, nombre de produits en négatif ; phrase grise « Quantités du grand livre, sans comptage. La dépréciation se fixe avec votre comptable. »
- **Boutons.** « Télécharger ».
- **États.** Date avant le premier mouvement : « Aucun stock à cette date. » ; date à venir : refus.

### N5.9 · Carte « Achats à vérifier » de l'« À faire » de la société (partie 5, carte et fenêtre, D6)

- **Accès.** « À faire » de l'espace de la société, pour le propriétaire et l'administrateur de tous les établissements ; jamais dans un établissement.
- **Contenu.** « N factures semblent saisies deux fois » ; la fenêtre liste chaque paire : fournisseur, n° du fournisseur, montant TTC, et pour chaque pièce l'établissement ou « Charge de la société », la date et le lien vers le document.
- **Boutons.** « C'est vérifié » (motif facultatif, journal d'audit) ; « Ouvrir ».
- **États.** Aucun doublon : la carte ne se montre pas.

### N5.10 · « Imprimer des étiquettes » (partie 5, fenêtre, seulement si Q5.3 reçoit la réponse b)

- **Accès.** 015 (sélection de produits) et fiche d'un achat validé ; pour qui a « Produits : voir ».
- **Contenu.** Nombre d'étiquettes par produit (par défaut, la quantité reçue) ; modèle de planche ; aperçu (nom, prix TTC, référence, code-barres, prix à l'unité de mesure).
- **Boutons.** « Télécharger le PDF ».
- **États.** Produit sans prix : « Prix à fixer » ; non imprimé.

### N5.11 · « Bon de réception » (partie 5, page, seulement si Q5.4 reçoit la réponse b)

- **Accès.** 018, bouton « Nouvelle réception » ; pour qui a « Factures d'achat : créer ».
- **Contenu.** Fournisseur, n° et date du bon de livraison, lignes (produit, quantité, coût attendu) ; puis, sur la facture d'achat, « Reprendre une réception ».
- **Boutons.** « Valider la réception » ; « Créer la facture depuis cette réception ».
- **États.** Réception sans facture depuis 30 jours : dans l'« À faire ».

### Analyse des écrans existants (14 entrées : 12 images vues, les autres écrans lus par leur code, dont 2 fiches en code seul)

Aucun écran existant ne se redessine ; il ne reçoit que la fonctionnalité qui lui manque (décision de l'éditeur du 09/12/2026). Sont analysés : les écrans de la partie 5 selon `PARTIES-ET-ECRANS.md`, tous à l'état (c), « gardés tels quels » ; les écrans en code seul de la partie (M5.34, M5.35) ; puis chaque écran d'une autre partie qui montre un produit, un achat ou le stock, pour cette seule donnée. Ce qui est faux est dans les défauts F5.1 à F5.20.

**E5.1 · 015 (ECRANS 013), 037, 054 « Produits »**

- **Route et partie.** `{"v":"m","g":"MTR","t":"produits"}` (et VIN, LYO) ; partie 5 ; images 015, 037 et 054 vues.
- **Verdict.** Incomplet.
- **Ce qui manque.**
  - La tuile et le filtre « Archivés », et les gestes « Archiver » et « Restaurer » du menu « ⋯ » (`produit.archiver`).
  - Le type de chaque ligne : « Article fabriqué » à côté des produits suivis (puce), et un filtre « Type » ; le bouton « Nouvel article fabriqué » (N5.1).
  - Le filtre « Prix à revoir » (Q5.6) et la colonne « Dernière vente » (D2).
  - « Exporter » (CSV, XLSX) et « État du stock à une date » (N5.8) dans le menu « ⋯ ».
  - Les états : liste vide qui dit « Vos produits naissent de vos factures d'achat, de votre inventaire d'ouverture et du livre de police. » (plan L17) ; compte sans « Produits : voir la valeur totale du stock » (ni tuile « Valeur du stock », ni colonnes de valeur et de marge) ; lecture seule ; établissement sans « Revente d'articles » (seulement les articles fabriqués).
  - Les tuiles lues dans `totaux_stock` (M5.48).
- **Défauts.** F5.12, F5.14, F5.15, F5.16, F5.20.

**E5.2 · Fiche d'un produit (code seul, `pgProduit`)**

- **Route et partie.** `{"v":"m","g":"MTR","t":"produits","x":"<id>"}` ; partie 5 ; aucune image.
- **Verdict.** Incomplet.
- **Ce qui manque.**
  - Onglet « Mouvements » : chaque mouvement du grand livre avec son document (lien), son auteur, la quantité, le coût, et la quantité et la valeur après (M5.43) ; page suivante au serveur, 50 par page.
  - Onglet « Achats » : chaque ligne d'achat validée (date, fournisseur, quantité, PU HT net, coût d'entrée) et ce qui en a été retourné.
  - Onglet « Prix » (Q5.8) ; puce « Prix à revoir » et « Appliquer le prix du barème » (Q5.6) ; avertissement du seuil de revente à perte (D5).
  - Cases « Denrée alimentaire revendue en l'état » et « Prix imposé (livre, presse) » (D5) ; éco-contribution et copie privée (D7) ; quantité nette et unité de mesure (Q5.3) ; dans un établissement « Restauration », les deux taux et les composants d'un menu.
  - Le coût moyen, la valeur et le seuil seulement pour qui a « Produits : voir la valeur totale du stock ».
- **Défauts.** F5.2, F5.3, F5.4, F5.9.

**E5.3 · 070 « Nouveau produit »**

- **Route et partie.** `{"v":"m","g":"MTR","t":"produits","x":"new"}` ; partie 5 ; image vue.
- **Verdict.** Incomplet, et ne se code pas comme création (plan L17, S148) : le même formulaire sert à la modification d'un produit né d'un document.
- **Ce qui manque.** En modification : les champs de E5.2 (denrée, prix imposé, contributions, unité, deux taux) ; aucun champ de stock ni de fournisseur.
- **Défauts.** F5.1, F5.2, F5.3, F5.4, F5.5 ; contradiction C1.

**E5.4 · 018 (ECRANS 016), 057 « Factures d'achat »**

- **Route et partie.** `{"v":"m","g":"MTR","t":"achats"}` (et LYO) ; partie 5 ; image 018 vue, 057 lue par son code.
- **Verdict.** Incomplet.
- **Ce qui manque.**
  - Tuiles et filtres « Dédouanement à compléter », « TVA étrangère à régulariser », « TVA à vérifier » (plan L17, G6), à côté de « Pièce manquante ».
  - Une colonne ou une puce de nature (« Acquisition UE », « Importation », « Monaco ») et la monnaie d'origine.
  - Le filtre « Refusée ou contestée » pour les brouillons importés (D3).
  - La tuile et le filtre « Facture à recevoir » (Q5.4, option a).
  - La garde du bouton « Nouvelle facture d'achat » (`facture_achat.creer`).
  - Les états : liste vide (« Saisissez votre première facture d'achat : ses produits entrent en stock à sa validation. »), lecture seule.
- **Défauts.** F5.12, F5.14, F5.15, F5.18.

**E5.5 · 073 « Nouvelle facture d'achat »**

- **Route et partie.** `{"v":"m","g":"MTR","t":"achats","x":"new"}` ; partie 5 ; image vue.
- **Verdict.** Incomplet.
- **Ce qui manque.**
  - Nature de l'achat (France, acquisition intracommunautaire, importation, Monaco), date de livraison exigée pour une acquisition, monnaie et taux de change à huit décimales avec sa source (plan L17, G6).
  - Numéro et date de la facture du fournisseur exigés à la validation, avec la bulle « i » des mentions (D3) ; avertissement de doublon (D6).
  - Totaux par taux recopiés de la facture, à côté de ceux que PILIQI propose, avec les tolérances et la marque « TVA à vérifier » (`prix-et-tva.md`).
  - Création d'un produit depuis une ligne : nom, référence, code-barres, taux, et prix de vente TTC proposé par le barème, jamais sous le seuil (D5), modifiable ; pour un produit à prix imposé, prix saisi.
  - Recherche d'un produit par code-barres scanné (M5.25).
  - « + » pour créer un fournisseur dans une fenêtre (plan L17).
  - « Escompte déduit sur la facture » en montant HT, avec sa bulle « i » (D1) ; la TVA non récupérable dite en phrase grise en franchise (D1).
  - « Saisir la TVA à la main » pour une TVA autoliquidée que PILIQI ne sait pas calculer, seulement avec l'autorisation, motif obligatoire.
  - Selon Q5.4, option a : la case « Facture à recevoir » (numéro et date du bon de livraison, prix attendus, phrase grise « Sa TVA comptera quand la facture sera jointe. »), puis, sur la fiche de l'achat, « Joindre la facture » (numéro, date, pièce et montants de la facture).
- **Défauts.** F5.7, F5.12, F5.17.

**E5.6 · Fiche d'une facture d'achat (code seul, `pgAchat`)**

- **Route et partie.** `{"v":"m","g":"MTR","t":"achats","x":"<id>"}` ; partie 5 ; aucune image.
- **Verdict.** Incomplet.
- **Ce qui manque.** Identité du fournisseur figée ; sous chaque ligne, en orange, ce qui en a été retourné et par quel avoir ; « Modifier » seulement avec `facture_achat.valider` et tant qu'aucun rachat ni avoir ne la vise (S150), sinon grisé avec la raison ; boutons « Déclaration en douane » (N5.4), « Rattacher des frais » (N5.5), « Régulariser la TVA étrangère » (N5.6), « Nouvel avoir fournisseur » ; coût d'entrée de chaque ligne pour qui voit la valeur du stock ; puces « Refusée », « Contestée », « TVA à vérifier », « Pièce manquante ».
- **Défauts.** F5.7.

**E5.7 · 019 (ECRANS 017), 058 « Avoirs fournisseur », et la fiche d'un avoir**

- **Route et partie.** `{"v":"m","g":"MTR","t":"avf"}` (et LYO) ; partie 5 ; image 019 vue, 058 et la fiche lues par leur code.
- **Verdict.** Incomplet.
- **Ce qui manque.** Bouton « Nouvel avoir fournisseur » (N5.3) ; tuile et filtre « Note d'avoir à recevoir » (D4) ; colonnes « Date du retour » et « Date de la note » ; puce « Sans retour » ; sur la fiche, « Noter la note d'avoir » (N5.7).
- **Défauts.** F5.8, F5.10.

**E5.8 · 020 (ECRANS 018), 059 « Inventaire d'ouverture », et la fiche d'un inventaire**

- **Route et partie.** `{"v":"m","g":"MTR","t":"inventaire"}` (et LYO) ; partie 5 (point discuté D1 de `PARTIES-ET-ECRANS.md`) ; images 020 et 059 vues.
- **Verdict.** Incomplet.
- **Ce qui manque.** Le bouton actif tant qu'aucun produit n'est vendu, et la saisie (N5.2) ; colonne « Date du comptage » ; dans la fiche, chaque ligne avec son produit (lien) et son coût.
- **Défauts.** F5.11, F5.12, F5.13.

**E5.9 · 026 (ECRANS 024), 064 « Prix de vente »**

- **Route et partie.** `{"v":"m","g":"MTR","t":"pprix"}` (et LYO) ; partie 5 (point discuté D5 de `PARTIES-ET-ECRANS.md`) ; image 026 vue, 064 lue par son code.
- **Verdict.** Incomplet.
- **Ce qui manque.** Les trois formules de la règle (F5.6) ; dans « Essayer le barème », le seuil de revente à perte et la phrase « Arrondi au-dessus » (D5) ; le coefficient des denrées alimentaires, lu seulement ; la garde `prix_vente.regler`.
- **Défauts.** F5.6, F5.15.

**E5.10 · 004 (ECRANS 027) « Caisse », 030, 043, 066, 067, 068, pour les données des produits**

- **Route et partie.** `{"v":"m","g":"MTR","t":"caisse"}` et suivants ; partie 6 ; image 004 vue, les autres lues par leur code.
- **Verdict.** Incomplet pour la partie 5.
- **Ce qui manque.** « dont éco-contribution » et « dont copie privée » sous la ligne (D7) ; l'avertissement de vente sans stock pour qui en a le droit, renouvelé si le stock a encore baissé (règle) ; l'avertissement de Q5.7 ; dans un établissement « Restauration », le taux de la ligne selon « Sur place » ou « À emporter ».
- **Défauts.** F5.12 (« Responsable du magasin de Montreuil », « Charges du magasin »), F5.15 (`vendSansStock`).

**E5.11 · 001 (ECRANS 001), 028, 040 « Tableau de bord » d'un établissement, pour le stock**

- **Route et partie.** `{"v":"m","g":"MTR","t":"dash"}` (et VIN, LYO) ; partie 11 ; lus par leur code.
- **Verdict.** Incomplet pour la partie 5.
- **Ce qui manque.** « Stock à surveiller » et la valeur du stock lus dans `totaux_stock` ; le récapitulatif des alertes du jour (Q5.5) ; la carte « Note d'avoir à recevoir » après 30 jours (D4).
- **Défauts.** F5.16.

**E5.12 · 014 (ECRANS 012), 108 (ECRANS 057) « Télécharger les documents »**

- **Route et partie.** `{"v":"m","g":"MTR","t":"dl"}` et `{"v":"s","t":"dl"}` ; partie 11 ; lus par leur code.
- **Verdict.** Incomplet pour la partie 5.
- **Ce qui manque.** « État du stock à une date » (N5.8) ; les pièces originales des fournisseurs, pour le propriétaire seul (`achats-et-stock.md`) ; le registre des achats d'un micro-entrepreneur (complément de cahier/4 · D12).
- **Défauts.** Aucun propre à la partie 5.

**E5.13 · 087 (ECRANS 039) « Achats et dépenses » de l'espace de la société**

- **Route et partie.** `{"v":"achats"}` ; partie 10 ; image vue (SAS Atelier Morel, vue par son président).
- **Verdict.** Incomplet pour la partie 5.
- **Ce qui manque.** Pour une société dont un établissement a coché « Revente d'articles » : ses factures d'achat de marchandises validées, avec l'origine « Facture d'achat » et le nom de l'établissement, seulement pour les établissements de la portée du compte, chaque ligne menant à l'achat dans son établissement ; le lien vers la carte « Achats à vérifier » (N5.9) quand elle existe.
- **Défauts.** Aucun propre à la partie 5.

**E5.14 · 109 (ECRANS 058) « Stock et occasions »**

- **Route et partie.** `{"v":"fin","t":"stock"}` ; partie 12 (point discuté D10 de `PARTIES-ET-ECRANS.md`) ; lu par son code.
- **Verdict.** Incomplet pour la partie 5.
- **Ce qui manque.** La valeur du stock de chaque établissement de la portée lue dans `totaux_stock` ; le lien « État du stock à une date » (N5.8) ; rien d'autre : le reste relève de la partie 12.
- **Défauts.** F5.16.

### Défauts à proposer à l'éditeur

Ce qui est faux sur un écran existant, et non manquant. Chaque correction garde l'aspect de l'écran : seuls le texte, la liste ou le comportement en cause changent. Chacune attend l'accord de l'éditeur.

| Repère | Écrans | Ce qui est faux | Source | Proposition |
|---|---|---|---|---|
| F5.1 | 070 ; `F.prsave` (app-etab2.js) | « Nouveau produit » crée un produit suivi en stock hors de tout document, avec l'interrupteur « Suivre le stock » et un « Stock actuel » saisi. | `achats-et-stock.md` (« aucun écran ni aucun autre code ne crée un produit suivi en stock autrement ») ; plan L17 (S148) ; C1 | Le bouton « Nouveau produit » de 015 devient « Nouvel article fabriqué » (N5.1) ; 070 ne sert plus qu'à modifier un produit, sans champ de stock. |
| F5.2 | 070, fiche d'un produit | Le fournisseur du produit se choisit à la main. | `achats-et-stock.md` (« sauf son fournisseur et ses données d'achat […] que seuls les achats […] font évoluer ») | Fournisseur en lecture seule : celui du dernier achat validé. |
| F5.3 | 070, fiche d'un produit (`.toUpperCase()`, app-etab2.js) | La référence est mise en majuscules à l'enregistrement. | `catalogue.md` (« s'enregistre telle que saisie ») | Enregistrer telle que saisie ; comparer sans la casse. |
| F5.4 | 070, fiche d'un produit (app-etab2.js) | Un code-barres déjà pris est refusé : « Ce code-barres est déjà celui d'un autre produit de l'établissement. » | Plan L17 (« code-barres sans unicité, avec un avertissement ») ; C8 | Avertissement sans refus : « Ce code-barres est déjà celui de <produit> : vérifiez avant d'enregistrer. » |
| F5.5 | 070, fiche, services (`tauxPossibles`, app-etab2.js) | Les taux proposés sont [8,5 ; 2,1 ; 1,05 ; 0] en Guadeloupe, Martinique et Réunion, sans 1,75 % ; [20 ; 10 ; 5,5 ; 2,1 ; 0] partout ailleurs, sans 13 % ni 0,9 % en Corse ; jamais deux taux en restauration. | `prix-et-tva.md` (« Taux de TVA ») ; cahier/4 · S13 ; `catalogue.md` (deux taux) | La liste datée des taux du territoire de l'établissement ; deux taux en Restauration. |
| F5.6 | 026, 064 | Les formules d'arrondi sont « Finir par ,90 », « Finir par ,99 », « À l'euro supérieur », calculées vers le haut. | `prix-et-tva.md` (« Arrondi du prix de vente », décision du 07/12/2026) ; plan L19 (S148) | Les trois formules de la règle : prix en 9, euro le plus proche, multiple de 5 € le plus proche, le milieu monte, avec le plancher de D5. |
| F5.7 | 073 (`totAchat`, app-etab2.js) | La TVA se calcule ligne par ligne (`Math.round(q * puHt * t / 100)`) et s'additionne ; les montants de la facture ne se saisissent pas ; aucune tolérance. | `prix-et-tva.md` (« Achats ») ; plan L17 (S149) | TVA proposée par taux (total HT du taux × taux, arrondi une fois), remplacée par celle de la facture, tolérances, « TVA à vérifier ». |
| F5.8 | Avoir fournisseur depuis la fiche d'un achat (`F.avfnew`) | Le n° de l'avoir du fournisseur est obligatoire ; le coût moyen ne se recalcule pas ; les montants de la note ne se saisissent pas. | `achats-et-stock.md` (« avertissement sans refus ») ; `prix-et-tva.md` ; plan L18 (4,3333 €) | N° facultatif avec avertissement ; coût moyen recalculé ; montants de la note recopiés (N5.7). |
| F5.9 | Fiche d'un produit (`pgProduit`) | Les mouvements oublient les avoirs fournisseur, se recomposent depuis les documents sans le grand livre, et s'arrêtent à 15 lignes. | `achats-et-stock.md` (grand livre) ; `developpement.md` (vitesse) | Lecture du grand livre (M5.43), 50 par page, page suivante au serveur. |
| F5.10 | 019, 058 | Aucun bouton « Nouvel avoir fournisseur ». | `achats-et-stock.md` (« depuis le menu « Avoirs fournisseur » ou depuis la fiche ») | Ajouter le bouton (N5.3). |
| F5.11 | 020, 059 (`pgInventaires`) | « Un établissement n'a qu'un inventaire d'ouverture. » : le bouton est grisé dès le premier inventaire validé, et aucune saisie n'existe. | Plan L19 (« plusieurs inventaires jusqu'à la première vente ») ; `achats-et-stock.md` | Bouton actif jusqu'à la première vente ; saisie N5.2. |
| F5.12 | Images 004, 015, 018, 020, 037, 054, 059, 073 (menu, rôle, en-tête, bandeaux) | « Charges du magasin », « Responsable du magasin de Montreuil », « Magasin » à côté du logo, « Plus aucun en magasin », « inventaire d'ouverture du magasin ». Le code de la maquette dit déjà « établissement ». | CLAUDE.md, rappels (décision du 07/12/2026) ; F4.1 de l'étude de la partie 4 | « Charges de l'établissement », « Responsable de l'établissement de Montreuil », « Plus aucun en stock ». |
| F5.13 | 020, 059 (bandeau) | « le stock bouge désormais par les factures d'achat, les ventes et les avoirs » : il oublie les avoirs fournisseur, le livre de police, les déclarations en douane et les factures de frais. | `achats-et-stock.md` (grand livre) | « Le stock bouge désormais par vos achats, vos ventes, vos avoirs, vos avoirs fournisseur et le livre de police. » |
| F5.14 | 015, 018 | Encadrés « Proposé : … n'existent pas encore dans PILIQI ». | `nouveau-piliqi.md` (la maquette décrit le nouveau PILIQI) | Les retirer de l'écran codé ; les compteurs, filtres et colonnes restent. |
| F5.15 | 015, 018, 026, 064, 004 (`droitsEtab`, app-etab.js ; `pgAchats` ; `vendSansStock`) | Les gardes suivent le rôle : `D.achats` garde « Nouveau produit » ; « Nouvelle facture d'achat » n'a aucune garde ; la page des prix n'a pas de garde `prix_vente.regler` ; la valeur du stock et la marge suivent `voitLaMarge` (rôle) et non `produit.voir_valeur_stock` ; seul le responsable vend sans stock (`D.sansStock` jamais défini). | Référentiel (`facture_achat.creer`, `prix_vente.regler`, `produit.voir_valeur_stock`, `stock.vendre_sans_stock`) ; `achats-et-stock.md` (vente sans stock) ; `ecrans.md` | Chaque bouton et chaque colonne lisent l'autorisation du référentiel ; le propriétaire qui vend lui-même vend sans stock. |
| F5.16 | 015, 001, 028, 040, 109 | La valeur du stock, les produits sous le seuil et la marge se calculent en relisant toutes les fiches et tous les documents. | `developpement.md` (vitesse, décision du 09/12/2026) | Lecture de `totaux_stock` (M5.48) et des valeurs gardées après chaque mouvement. |
| F5.17 | 073 (`F.achval`) | L'escompte saisi n'entre pas dans le coût d'entrée. | D1 ; `tableau-de-bord.md` (« remise et escompte déduits ») ; BOFiP [S1] | Escompte déduit du coût d'entrée, réparti entre les lignes. |
| F5.18 | 018 (données de démonstration) | « SCI Oberkampf », bailleur de l'établissement dans les charges de la démonstration, a un brouillon de facture d'achat de marchandises. | `achats-et-stock.md` (« Seules les marchandises revendues s'enregistrent en facture d'achat ») | Un grossiste de téléphonie à sa place ; le loyer reste dans les charges. |
| F5.19 | Image 020 (données de démonstration ; le numéro n'est pas dans le code ni dans `seed.json`) | « INV-MTR-2027-0001 » sur quatre chiffres, quand les achats sont sur six (« ACH-MTR-2027-000089 »). | Harmonie des numéros de l'établissement (faible) | « INV-MTR-2027-000001 ». |
| F5.20 | 015 (liste vide, app-listes.js) | « Créez vos produits : ils seront proposés dans la caisse, les devis et les factures. » | Plan L17 (« la liste vide dit que les produits naissent des factures d'achat, de l'inventaire d'ouverture et du livre de police ») | « Vos produits naissent de vos factures d'achat, de votre inventaire d'ouverture et du livre de police. Vos articles fabriqués se créent ici. » |

### Messages et « À faire » du module

| Texte | Qui le voit | Où | Jamais | Vient de |
|---|---|---|---|---|
| « Saisissez le numéro et la date de la facture du fournisseur : ils sont sur sa pièce. » | Qui valide un achat | 073 | Facture du livre de police | D3 |
| « S'il en manque une, demandez une facture rectificative au fournisseur. » (bulle des mentions) | Qui saisit un achat | 073 | — | D3 |
| « Cette facture du fournisseur est déjà saisie dans cet établissement, sous le n° <numéro PILIQI>. » | Qui valide | 073 | Aucun autre établissement nommé | D6 |
| « Cette facture du fournisseur ressemble à une facture déjà saisie dans cet établissement, sous le n° <numéro PILIQI> : vérifiez avant de valider. » | Qui enregistre ou valide | 073 | Aucun autre établissement nommé | D6 |
| Carte « Achats à vérifier : N factures semblent saisies deux fois » | Propriétaire, administrateur de tous les établissements | « À faire » de l'espace de la société | Établissement ; compte d'un cabinet | D6 |
| « Facture à recevoir » (puce, filtre et carte de l'« À faire » après 30 jours) | Qui voit les achats | 018, 057, « À faire » de l'établissement | Compte d'un cabinet | Q5.4, option a |
| « Note d'avoir à recevoir » (puce, filtre et carte de l'« À faire » après 30 jours) | Qui voit les avoirs fournisseur | 019, 058, « À faire » de l'établissement | Compte d'un cabinet | D4 |
| « La TVA déductible diminue au mois de la date de la note, ou au mois en cours si ce mois est déjà déclaré. » | Qui note la note | N5.7 | — | D4 |
| « Arrondi au-dessus : le prix le plus proche serait sous votre prix d'achat. » | Qui règle le barème ; qui valide un achat | 026, 064, 073 | Compte sans la valeur du stock (seulement le prix) | D5 |
| « Ce prix est sous votre prix d'achat : la revente à perte est interdite, sauf exceptions (fin de série, cessation d'activité…). » | Qui modifie le prix | Fiche d'un produit | — | D5 |
| « Ce prix est sous votre prix d'achat. » | Qui vend | Écrans de vente | — | Q5.7, option a |
| « Une remise ne réduit pas l'éco-contribution ni la copie privée. » | Qui vend | Écrans de vente | — | D7 |
| « Quantités du grand livre, sans comptage. La dépréciation se fixe avec votre comptable. » | Qui télécharge l'état du stock | N5.8 | — | D2 |
| « Votre établissement a déjà vendu un produit suivi en stock : un inventaire d'ouverture n'est plus possible. Vos produits entrent désormais par vos factures d'achat. » | Qui ouvre l'inventaire | 020, 059 | — | `achats-et-stock.md` (texte à valider) |
| « Ajoutez les composants du menu et leur prix à la carte : sans eux, il ne se vend pas. » | Qui crée un menu | N5.1 | Hors Restauration | `catalogue.md` (texte à valider) |
| « Le coût ne se corrige plus : un avoir fournisseur vise déjà cet achat. » | Qui saisit la déclaration | N5.4 | — | `achats-et-stock.md` (texte à valider) |
| « Vendre de l'alcool à emporter demande une licence, et une formation pour la vente de 22 h à 8 h ; la vente aux mineurs est interdite. PILIQI ne les contrôle pas. » | Propriétaire, à la création de l'établissement | Limites connues | Code d'activité sans boisson | M5.15 (texte à valider, textes non relus) |
| E-mail récapitulatif « Stock à surveiller » du jour | Destinataires de `emails-audit-fichiers.md` | E-mail | Compte d'un cabinet | Q5.5, option a |

## 7. Contradictions

Pour chacune, les textes, puis ce que l'étude propose. Le protocole veut qu'une contradiction se soumette à l'éditeur : chaque proposition attend son accord.

**C1 · 070 « Nouveau produit » : écran de la partie 5 ou écran qui ne se code pas**

- `PARTIES-ET-ECRANS.md` : 070, « fiche d'un produit né d'un document, article fabriqué (`pgProduitForm`, module 5) ».
- Plan L17 : « L'écran 070 « Nouveau produit » ne se code pas (S148) » ; plan, fin : « Seul 070 « Nouveau produit » ne se code pas ».
- `achats-et-stock.md` : « aucun écran ni aucun autre code ne crée un produit suivi en stock autrement ».
- Proposition : 070 ne se code pas comme création ; son formulaire sert à modifier un produit né d'un document (E5.3) ; l'article fabriqué a son écran (N5.1) ; `PARTIES-ET-ECRANS.md` le dit.

**C2 · `produit.ajuster_stock` porte deux pouvoirs sous un libellé qui n'en dit qu'un**

- Référentiel : `produit.ajuster_stock`, « Produits : gérer le stock (alertes de stock bas ou négatif) ».
- `achats-et-stock.md` : un ajustement se valide par un compte « à qui l'autorisation « ajuster le stock » est cochée ».
- `emails-audit-fichiers.md` : les alertes vont à qui est « autorisée à gérer le stock ».
- Proposition : une seule clé, libellée « Produits : ajuster le stock (comptage, casse) et recevoir les alertes de stock », ou deux clés si l'éditeur veut séparer recevoir une alerte et corriger un stock ; les deux règles reprennent le même nom.

**C3 · « Achats : saisir la TVA à la main » n'est pas au référentiel**

- `prix-et-tva.md` : l'autorisation « Achats : saisir la TVA à la main », « qu'ont d'office le propriétaire et les responsables […], précochée pour personne d'autre » (décision du 12/10/2026).
- Référentiel : « PILIQI et la maquette […] n'en connaissent pas d'autres » ; la clé n'y est pas.
- Proposition : ajouter `facture_achat.tva_a_la_main`, « Achats : saisir la TVA à la main », famille articles, jamais précochée.

**C4 · Les tables de la partie 5 n'ont pas d'uuid**

- `isolation-et-lectures.md` : une ligne ne se désigne jamais par son `id` hors de la base, seulement par son uuid.
- `cahier/2` : `produits`, `mouvements_stock`, `factures_achat`, `lignes_achat`, `avoirs_fournisseur`, `inventaires_ouverture` et leurs lignes n'ont pas de colonne `uuid` ; seule `pieces_fournisseur` en a une (même constat que C7 de l'étude de la partie 4).
- Proposition : une colonne `uuid` sur chacune (M5.39).

**C5 · Une ligne d'inventaire d'ouverture peut ne pas suivre le stock**

- `cahier/2`, `lignes_inventaire_ouverture` : `suivi_stock` booléen, qui peut être faux.
- `achats-et-stock.md` : la validation de l'inventaire « crée ses produits, entre leur stock au coût saisi » ; un article fabriqué « n'a jamais de stock ».
- Proposition : `suivi_stock` forcé vrai par une contrainte, ou retiré de la ligne.

**C6 · La précision du PU HT d'achat est « à trancher » alors que la règle la fixe**

- `cahier/2`, `lignes_achat` et `lignes_avoir_fournisseur` : `prix_unitaire_ht`, « millionièmes d'euro, précision à trancher ».
- `prix-et-tva.md` : « son PU HT s'enregistre avec au plus six décimales ».
- Proposition : millionièmes, sans réserve.

**C7 · L'escompte a trois formes**

- `cahier/2`, `factures_achat` : `escompte_pourcentage`, en centièmes de point.
- 073 : « Escompte obtenu (HT, s'il figure sur la facture.) », en montant.
- `tableau-de-bord.md` : « le coût net de la ligne, remise et escompte déduits » ; `achats-et-stock.md` : rien.
- Proposition : un montant HT, réparti entre les lignes, déduit du coût (D1).

**C8 · Le code-barres unique ou non**

- Maquette (`F.prsave`) : refus d'un code-barres déjà pris.
- Plan L17 : « code-barres sans unicité, avec un avertissement ».
- Proposition : le plan prime (F5.4) ; deux produits peuvent partager un code-barres (un article et son lot), et le scan propose alors les deux.

**C9 · Le doublon d'une facture d'achat : refus où ?**

- Maquette : refus dans l'établissement.
- `charges-et-tva.md` : refus d'une seconde charge du même fournisseur et du même numéro dans la société.
- `achats-et-stock.md` : rien ; plan L17 : « anciennes maquettes n° 2 (doublon d'une facture d'achat) », à revoir.
- `isolation-et-lectures.md` : aucun refus ne révèle un autre établissement.
- Proposition : D6 (refus dans l'établissement, signalement dans la société).

**C10 · Les cas de test du barème donnent des prix sous le prix d'achat**

- Plan L19 (S148) : coût de 18,7497 € HT à 20 % sans bénéfice, prix exact 22,49964 € → 22,00 € à l'euro, 20,00 € au multiple de 5 €.
- Code de commerce, L. 442-5 [S4] : revente à perte interdite.
- Proposition : D5 ; les cas de test deviennent 23,00 € et 25,00 €, et un cas « en 9 » donne 29,00 € ; les trois formules de la règle (décision du 07/12/2026) ne changent pas, seul le plancher s'ajoute.

**C11 · La référence d'un mouvement de stock à son document n'est pas une clé composée**

- CLAUDE.md, protocole, point 2 : « toute référence d'une table d'un établissement vers une autre table d'un établissement est une clé composée (etablissement_id, …) ».
- `cahier/2`, `mouvements_stock` : `source_type`, `source_id`, « référence polymorphe », vérifiée par le déclencheur `mouvements_stock_justifies`, sans contrôle de l'établissement dans `app:verifier-isolation`.
- Proposition : une colonne par sorte de document, chacune en clé composée vers son unicité (`etablissement_id`, `id`), une seule remplie (M5.43) ; à défaut, une requête de `app:verifier-isolation` par sorte de document.

**C12 · L'avoir fournisseur sans retour face à la règle de l'avoir**

- `achats-et-stock.md` : un avoir fournisseur « ne porte que des lignes d'une facture d'achat validée de l'établissement, chacune liée à sa ligne d'achat, dans la limite de ce qui reste retournable et en stock ».
- D4, point 4 : un avoir sans retour (rabais, ristourne, escompte obtenu après coup) porte un montant HT sans quantité, même quand plus rien de la ligne n'est en stock, et baisse le coût de ce qui en reste.
- BOFiP [S1], § 40 : le coût d'acquisition se compte après déduction des rabais, remises et escomptes obtenus ; une réduction de prix obtenue après l'achat existe sans retour de marchandise.
- Proposition : la règle s'écrit « dans la limite de ce qui reste retournable et en stock pour un retour, et du HT restant de la ligne pour un avoir sans retour » ; d'ici la réponse de l'éditeur, un avoir sans retour ne se code pas.

## 8. Sources lues

Toutes lues ou cherchées le 10/12/2026. Légifrance a refusé la lecture (403) de l'article demandé, et la DGCCRF (economie.gouv.fr) celle de ses fiches [S15] : aucun article de code n'a pu être lu dans son texte. Chaque source dit si son texte a été ouvert (« lue ») ou seulement connu par un résumé (« résumé »). Aucune donnée de personne ni de société réelle n'a servi aux recherches.

- **[S1] BOI-BIC-PDSTK-20-20-10-10**, version du 12/09/2012 en vigueur : https://bofip.impots.gouv.fr/bofip/1497-PGP.html — lue : § 1 et § 20 (biens interchangeables : coût moyen pondéré ou premier entré, premier sorti), § 30 et § 40 (coût d'acquisition : prix d'achat, droits, taxes non récupérables, transport, après déduction des rabais, remises et escomptes obtenus ; pas d'écart entre le comptable et le fiscal), § 140 (dernier entré, premier sorti refusé sans justification).
- **[S2] Code de commerce, L. 123-12, et CGI, art. 38, 3** — résumés : inventaire au moins une fois tous les douze mois ; stocks au prix de revient ou au cours du jour s'il est plus bas.
- **[S3] BOI-BIC-PDSTK-20-20-10-20 et BOI-BA-BASE-20-30-20-10** (2025) — résumés : dépréciation d'après l'écart entre prix de revient et cours du jour, perte probable, pas de forfait.
- **[S4] Code de commerce, L. 442-5 (revente à perte)** — résumés (guides et réponse ministérielle sur les droits d'accise) : prix d'achat effectif, amende de 75 000 €, exceptions, coefficient de 0,9 pour les grossistes ; seuil majoré de 10 % pour les denrées alimentaires jusqu'au 15/04/2028 selon un résumé de la DGCCRF, à relire.
- **[S5] Code de la consommation, L. 112-1-1** (ordonnance n° 2021-1734, en vigueur le 28/05/2022) et arrêt Aldi Süd de la CJUE (2024) — résumés : prix de référence le plus bas des 30 jours, avant la première réduction d'une suite, à justifier.
- **[S6] Affichage des prix** (service-public, version anglaise) — résumé : prix TTC sur le produit ou à côté, prix à l'unité de mesure des préemballés, lots, amendes ; la fiche F34344 d'entreprendre.service-public.gouv.fr était en maintenance.
- **[S7] Code de l'environnement, L. 541-10-20 (DEEE)** — résumés (éco-organismes) ; la page de l'INERIS (aida.ineris.fr) ne donne que la partie réglementaire.
- **[S8] Code de l'environnement, L. 541-10-21 (ameublement)** — question écrite au Sénat, réponse publiée le 25/03/2025 : lue ; proposition de loi n° 1315 de l'Assemblée nationale : adoption inconnue.
- **[S9] CPI, L. 311-4-1 (loi n° 2011-1898) et décret n° 2013-1141 (R. 311-9 et suivants, en vigueur le 01/04/2014)** — résumés : information de l'acheteur, notice, montant en pied de la facture d'un professionnel et remboursement possible.
- **[S10] Décret n° 2022-1299, CGI, annexe II, art. 242 nonies A, et FAQ de la DGFiP** — résumés : mentions nouvelles au 01/09/2026 (SIREN du client, catégorie de l'opération, option pour les débits, adresse de livraison si elle diffère).
- **[S11] Statuts du cycle de vie de la facture électronique et norme XP Z12-012 (AFNOR, juin 2026)** — résumés (sites d'éditeurs) : « Déposée », « Rejetée », « Refusée », « Encaissée ».
- **[S12] BOI-CF-COM-10-10-30** (03/09/2025) et CGI, annexe IV, A. 102 B-2 — résumés : copie fidèle d'une facture papier, sans traitement de l'image, PDF ou PDF/A-3 ; déjà dans cahier/4 · S26.
- **[S13] Ordonnance n° 2026-671 du 27/07/2026 (CIBS) et BOI-RES-TVA-000253** — résumés : la TVA passe au CIBS le 01/01/2027, les références du CGI tolérées jusqu'au 30/06/2028 ; l'article du CIBS sur le droit à déduction et l'arrêté de L. 213-77 n'ont pas été trouvés.
- **[S14] Code de la santé publique, L. 3331-4 et L. 3332-1-1 ; fiches F37486 et F22379 de service-public** — résumés : licences à emporter, formation pour la vente de 22 h à 8 h ; l'article sur la vente aux mineurs (L. 3342-1) n'a pas été trouvé.
- **[S15] Refus** : Légifrance, https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000038414226 (L. 442-5) — 403 le 10/12/2026 ; economie.gouv.fr (fiches de la DGCCRF sur la revente à perte, les annonces de réduction et l'affichage des prix) — 403 le 10/12/2026.

## 9. Pour les pages légales du site public

À copier dans `cahier/9-site-public/pages-legales.md`, sous un titre « Partie 5 · Produits, achats et stock ». Mêmes conventions que les parties 2 à 4 : **Page**, **Phrase**, **Source**, **Vient de** ; crochets pour ce que l'éditeur remplit ; « Conditionnel » pour ce qui dépend d'une option.

### 9.1 Mentions légales

Rien de propre à la partie.

### 9.2 Politique de confidentialité

**PC5.1 · Les pièces de vos fournisseurs**
- Page : politique de confidentialité, partie « Les données que nous traitons pour votre société ».
- Phrase : « Les factures de vos fournisseurs que vous déposez se gardent telles que vous les avez envoyées, pendant dix ans. Pour l'affichage de tous les jours, PILIQI en retire les métadonnées et la position GPS d'une photo ; l'original reste téléchargeable par le propriétaire de votre société. »
- Source : RGPD, art. 5, § 1, c et e ; art. 13, § 2, a.
- Vient de : `achats-et-stock.md` (pièce du fournisseur) ; `emails-audit-fichiers.md` (fichiers reçus).

**PC5.2 · Qui a fait chaque mouvement de stock**
- Page : politique de confidentialité, partie « Les données que nous traitons sur les membres de votre équipe ».
- Phrase : « Chaque entrée et chaque sortie de stock garde le nom de la personne qui a fait le document qui la justifie, et l'instant, pour prouver qui l'a fait, aussi longtemps que le document, dix ans. »
- Source : RGPD, art. 13, § 2, a.
- Vient de : `achats-et-stock.md` (« au nom de qui a fait ce document ») ; `cahier/2`, `mouvements_stock` (`cree_par_nom`).

**PC5.3 · Les alertes de stock**
- Page : politique de confidentialité, partie « Les données que nous traitons sur les membres de votre équipe ».
- Phrase : « Les alertes de stock partent à l'adresse e-mail des membres de votre équipe qui gèrent le stock d'un établissement. [Conditionnel Q5.5, option a : Un seul e-mail par jour récapitule les produits à surveiller.] »
- Source : RGPD, art. 13, § 1, c.
- Vient de : `emails-audit-fichiers.md` ; Q5.5.

### 9.3 Conditions générales d'utilisation

**CG5.1 · Ce que PILIQI calcule pour votre stock**
- Page : conditions générales d'utilisation, partie « Achats et stock ».
- Phrase : « PILIQI valorise votre stock au coût moyen pondéré, à partir des factures d'achat que vous validez, et vous donne son état à toute date. Il ne compte pas vos articles : l'inventaire physique, et la dépréciation d'un stock qui perd de sa valeur, restent les vôtres et ceux de votre comptable. »
- Source : ce que PILIQI promet.
- Vient de : D1, D2.

**CG5.2 · Les prix de vente**
- Page : conditions générales d'utilisation, partie « Achats et stock ».
- Phrase : « Le barème vous propose un prix de vente que vous pouvez toujours changer. PILIQI vous avertit d'un prix sous votre prix d'achat, sans le refuser : vous restez responsable de vos prix, de leur affichage dans vos établissements et de vos annonces de réduction. »
- Source : ce que PILIQI promet.
- Vient de : D5 ; Q5.7, Q5.8.

**CG5.3 · Les ventes réglementées**
- Page : conditions générales d'utilisation, partie « Limites de PILIQI ».
- Phrase : « PILIQI ne vérifie ni vos licences ni l'âge de vos clients : la vente d'alcool, de tabac ou d'autres produits réglementés reste sous votre responsabilité. »
- Source : ce que PILIQI promet.
- Vient de : M5.15 ; `societe-et-etablissements.md` (« Limites connues »).

**CG5.4 · Éco-contribution et copie privée**
- Page : conditions générales d'utilisation, partie « Achats et stock ».
- Phrase : « Vous saisissez vous-même les montants d'éco-contribution et de copie privée de vos produits ; PILIQI les reporte sur vos tickets et vos factures. »
- Source : ce que PILIQI promet.
- Vient de : D7.

### 9.4 Cookies et traceurs

Rien de propre à la partie : « Essayer le barème », les filtres, tris et colonnes ne gardent rien dans le navigateur.

## 10. Pour les pages de présentation du site public

Chaque phrase est prête pour la page. Elle ne dit que ce que les règles tiennent, et chacune porte sa règle d'origine. Les phrases conditionnelles ne s'écrivent que si l'éditeur retient l'option dite.

**Vos achats**

- « Saisissez la facture de votre fournisseur : ses produits entrent en stock, à leur coût exact, dès que vous la validez. »
  - Règle : `achats-et-stock.md` (naissance d'un produit suivi en stock).
- « PILIQI garde les montants de la facture de votre fournisseur, au centime, et vous signale un écart de TVA. »
  - Règle : `prix-et-tva.md` (« Achats »).
- « Achat en Allemagne, importation de Chine : la TVA autoliquidée se calcule ou se reprend de la déclaration en douane, et le transport entre dans votre coût. »
  - Règle : `achats-et-stock.md` (« Achats hors de France »).
- « La même facture saisie deux fois ? PILIQI la refuse dans l'établissement et vous la signale entre vos établissements. »
  - Règle : D6.

**Votre stock**

- « Un grand livre de chaque entrée et de chaque sortie, que personne ne peut effacer. »
  - Règle : `achats-et-stock.md` (grand livre en ajout seul).
- « Votre stock au coût moyen, à n'importe quelle date, pour votre inventaire de fin d'année. »
  - Règle : D1, D2.
- « Vous démarrez avec un stock existant ? Saisissez votre inventaire d'ouverture. »
  - Règle : `achats-et-stock.md` (inventaire d'ouverture).
- « Votre comptable lit votre stock et vos factures d'achat sans entrer dans votre caisse. »
  - Règle : `isolation-et-lectures.md`, `cabinets.md`.

**Vos prix**

- « Un barème calcule votre prix de vente depuis votre prix d'achat, et l'arrondit à un prix rond si vous le voulez. »
  - Règle : `prix-et-tva.md` (« Arrondi du prix de vente »).
- « Jamais de prix proposé sous votre prix d'achat. »
  - Règle : D5.
- Conditionnel (Q5.8, option a) : « L'historique de vos prix, pour justifier une promotion. »
  - Règle : Q5.8.

**Ce que vous fabriquez**

- « Pain, plat, meuble : vos articles fabriqués se vendent sans stock ni fournisseur, à côté de vos produits et de vos services. »
  - Règle : `catalogue.md` (article fabriqué ou préparé).

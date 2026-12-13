# Étude de complétude · partie 12 : livre de police et objets d'occasion

Faite le 12/12/2026 sur la maquette de la branche `claude/sauvegarde-maquette-cahier` (lue sans rien modifier) :

- les écrans de la partie (`PARTIES-ET-ECRANS.md`) : 021 et 039 « Livre de police » d'un établissement (H. Perrin à Montreuil, T. Girard à Vincennes ; 019, sur Lyon, montre le même écran), 076 « Stock et occasions · Registre des objets », 077 « Stock et occasions · Livre de police », 078 « Stock et occasions · Dépôt-vente », 079 « Stock et occasions · TVA sur marge », 109 « Stock et occasions » (= 076, et 058 dans `ECRANS.md`), point discuté D10 ; images 021, 039, 076, 077, 078, 079 et 109 vues ; les écrans 151, 165, 179 et 197 à 208 de l'espace du cabinet (partie 14, point discuté D23) ne sont cités que pour ce que la partie 12 leur impose ;
- leur code, lu en entier : `maquette/demo/app-livre.js` (1 073 lignes : `lpView`, `pgLivreSeul`, `faitsDuLivre`, `reglesDuLivre`, le formulaire « Nouveau rachat » et `F.lpnew`, `blocPro`, `blocRepresentant`, `bonHtml`, `ficheRachat`, `presenterLeLivre`, `livrePresente`, `finConservation`, `A.lpid` et `F.lpid`, les données `DECL_PREALABLE0`, `LIVRES0`, `RACHAT_AUTORISE0`, `livreAuEtablissement`), `app-occasion.js` (197 lignes : `estLot`, `resteDuLot`, `lotsAInscrire`, `estMarge`, `produitDeLObjet`, `coutsDesObjets`, `entrerEnStock`, `blocLotAchat`, `etatDuLot`, `sectionObjet`, `occprix`, `occVendus`, `occRendus`, `refusObjet`, `objetTropVendu`, `pdfDuBonDeRachat`, `objetsDeLAchat`, `sectionLivreDeLAchat`) ; et les fichiers qui les appellent : `app-fin3.js` (l. 566 à 660 : `pgStock`, `regView`, `depView`, `margeView`, et un ancien `lpView` qui n'est plus appelé), `app-fin2.js` (l. 203 et 329, routage de « Stock et occasions »), `app-session.js` (l. 62 à 65), `app-fin.js` (l. 115 à 123), `app-zip.js` (l. 196 à 242), `app-listes.js` (l. 296 à 324), `app-vente.js` (l. 291 à 395), `app-etab.js` (`calcLigne`, `occVendus`, `occRendus`), `app-etab2.js` (fiche d'un produit, facture d'achat) ; les données de `seed.json` (registre `REG`, livre `LPX`, dépôts `DEPV`) ;
- `cahier/2-base-de-donnees` : `partie-08-livre-de-police.md`, `declarations_prealables.md`, `pieces_declaration_prealable.md`, `livres_police.md`, `rachats.md`, `objets_rachetes.md`, `mentions_rachat.md`, `pieces_rachat.md`, `presentations_livre.md`, `clotures_caisse_personnelles_rachats.md` ; aucune table du registre, du dépôt-vente ni de la globalisation ;
- `cahier/4` : LP1, LP2, LP3, S10, S13, S20, S21 à S26, D9, D10, EQ5, R56, R57 ; `cahier/5`, section 3.7, lots L42 à L45 ; `cahier/1`, § 4.7 et EF-M08-15, EF-M08-16 ; `CONTRADICTIONS.md`, S47 à S52, S83, S85 à S88, S130, S151, S152 ;
- les règles, lues en entier : `CLAUDE.md`, `achats-et-stock.md`, `prix-et-tva.md`, `tva-exigible-et-regimes.md`, `charges-et-tva.md`, `societe-et-etablissements.md`, `inscription-et-verification.md`, `hebergement-chantiers-location.md` ; lues par recherche ciblée sur l'occasion, le livre, la marge et leurs lectures : `comptes-et-equipe.md`, `cabinets.md`, `isolation-et-lectures.md`, `caisse-et-clotures.md`, `emails-audit-fichiers.md`, `documents-de-vente.md`, `catalogue.md`, `facture-electronique.md`, `tableau-de-bord.md`, `territoires-et-ventes-hors-de-france.md`, `developpement.md`, `ecrans.md` ;
- les études des parties 5 (M5.42, E5.14, F5.16, l'inventaire d'ouverture et sa ligne « Objet d'occasion »), 6 (M6.1, M6.29, la décision sur la garantie légale), 9 (F9.3, TMA1), 10 (F10.11, ligne 243 sur l'avoir d'une ligne sur la marge) et 11 (M11.31, M11.32, M11.36, M11.37), citées sans les refaire.

Les numéros d'écrans sont ceux de la galerie (`PARTIES-ET-ECRANS.md`, liste des 229), comme dans les études précédentes.

Une précision de l'éditeur du 12/12/2026, transmise par le coordinateur, s'applique à toute l'étude : le livre de police existe déjà dans la maquette unique ; ses écrans (021, 039, 076, 077, 078, 079, 109) se gardent exactement tels quels et ne se complètent que d'une fonctionnalité qui manque vraiment, écrite comme un complément de l'écran existant ; un écran nouveau ne se propose que pour un besoin qu'aucun d'eux ne couvre. Cette étude n'en propose aucun (section 6).

Repères utilisés dans tout le texte :

- M12.1 à M12.56 : manques ;
- D1 à D15 : décisions de droit de cette étude, à numéroter dans `cahier/4` par le coordinateur ; « cahier/4 · S22 » : une entrée existante ; « M11.37 de l'étude de la partie 11 » : un repère d'une autre étude ;
- Q12.1 et Q12.2 : questions pour l'éditeur ;
- aucun nouvel écran ; E12.1 à E12.6 : écrans existants analysés ; F12.1 à F12.15 : défauts ;
- C1 à C6 : contradictions ;
- [S1] à [S14] : sources (section 8).

« Société » désigne l'entreprise cliente de PILIQI, « établissement » chacun de ses SIRET ; les écrans qui disent encore « magasin » sont cités tels quels, et le défaut renvoie à F3.4 de l'étude de la partie 3. « Vendeur » désigne, selon le contexte, la personne qui vend un objet à l'établissement (le livre de police l'appelle ainsi) ou le membre de l'équipe qui vend ; quand il y a doute, l'étude écrit « la personne qui vend l'objet ». La partie couvre le livre de police et la déclaration préalable, les rachats à un particulier et à un professionnel, le registre des objets, le dépôt-vente, la TVA sur la marge (objet par objet, globalisation, option) et ce que la vente d'un objet d'occasion impose aux écrans des autres parties.

## 1. En bref

**La partie est l'une des mieux décidées : le livre, son numéro d'ordre sans trou, le refus d'un rachat sans pièce d'identité, l'IMEI contrôlé, le lot d'un professionnel, le partage du prix, le produit d'occasion unique, la marge objet par objet et sa place dans la CA3 sont tranchés, et 021 et 039 les dessinent presque tous. Il manque surtout ce que le code pénal ajoute aux règles (la personne morale et son représentant, le mineur, l'échange et la reprise, l'objet de faible valeur, le numéro apparent sur l'objet, la mesure de protection, le registre informatique et ses consultations), le dépôt-vente au-delà de son principe (contrat, règlement du déposant, restitution), la globalisation, ce qui n'est pas un bien d'occasion (objet acheté pour sa matière, bien rénové, bien neuf), les ventes hors de France sous la marge, et les tables de totaux de la marge et des dépôts. Les quatre onglets de « Stock et occasions » (076 à 079) sont les plus éloignés des règles : dépôt-vente à la commission au nom du déposant, TVA de la marge « × 20/120 » d'un mois codé en dur, objets neufs dans le registre, cabinet qui « contrôle » le livre.**

- **56 manques :** droit 18, besoins des professionnels 9, écrans et états 11, pour le lot du code 18.
- Les plus lourds :
  - la personne morale qui vend sans représentant identifié, alors que le code pénal exige son nom et sa pièce (M12.1, D1, C1) ;
  - le dépôt-vente sans contrat, sans règlement du déposant, sans restitution, et 078 sans un seul geste (M12.17, M12.24, D13, E12.4) ;
  - les ventes hors de France d'un objet sur la marge : ni vente à distance, ni livraison intracommunautaire exonérée, ce qu'aucune règle ne dit (M12.13, D9) ;
  - le chiffre d'affaires d'une ligne sur la marge, que les totaux, le tableau de bord, les seuils et la comptabilité lisent sans qu'aucune règle ne le définisse (M12.15, D11) ;
  - aucune table de totaux pour la marge, les objets en stock et les dépôts, aucune table pour le dépôt-vente et la globalisation au cahier 2 (M12.44 à M12.50).
- 15 décisions de droit :
  - D1 : une personne morale qui vend inscrit sa dénomination, son siège et son représentant avec sa pièce ; un entrepreneur individuel, sa propre identité ; la mesure de protection du code du patrimoine se note quand elle est connue ;
  - D2 : la case « La personne qui vend est majeure ou mineure émancipée », sinon le consentement exprès du parent ou du tuteur, identifié ;
  - D3 : l'échange, la reprise et l'acquisition gratuite s'inscrivent avec une estimation de la valeur vénale ; la reprise se règle par un mode « Reprise » imputé sur la vente ;
  - D4 : l'étiquette du numéro d'ordre, imprimée depuis la ligne, réimprimable ;
  - D5 : le livre tenu dans PILIQI : intégrité, chaque consultation journalisée et gardée un an, à confirmer sur l'arrêté du 15/05/2020 ;
  - D6 : déménagement et nouvel établissement : rappels de la déclaration au commissariat ou à la mairie ;
  - D7 : un objet acheté pour sa matière (métal) ne se revend jamais sur la marge, ne se paie jamais en espèces, et porte poids et titre ; le registre des métaux précieux reste hors de PILIQI ;
  - D8 : un bien rénové au sens du BOFiP, ou neuf jamais utilisé, n'est pas d'occasion : PILIQI avertit, la vente prend la TVA sur le prix total ;
  - D9 : un objet sur la marge vendu dans l'Union reste à la TVA française sur sa marge, hors du cumul des ventes à distance et hors OSS ; exporté, il suit l'export ;
  - D10 : un lot acheté sur la marge à un revendeur d'un autre pays de l'Union n'est pas une acquisition intracommunautaire, sa facture portant la mention de la marge ;
  - D11 : le chiffre d'affaires d'une ligne sur la marge est son TTC moins la TVA de sa marge ; ses comptes ; son seuil de la CA3 et de la franchise posé au professionnel ;
  - D12 : la copie privée d'un objet d'occasion : champ permis, vide par défaut, compris dans le TTC donc dans la marge ;
  - D13 : le dépôt-vente : contrat de dépôt, somme nette due, règlement du déposant, restitution, invendu ;
  - D14 : la globalisation : périodes, stock au 31 décembre, sortie, à relire au lot ;
  - D15 : les limites connues d'un établissement « Objets d'occasion » (métaux précieux, or, art au-delà de 10 000 €, véhicules, armes, manifestation, fichier des téléphones volés).
- Compléments de `cahier/4` : S10 (ventes hors de France, copie privée, chiffre d'affaires), S21 (personne morale, mineur), S22 (lecture de R. 321-6-1 comme durée maximale), S23 (dépôt-vente complet), S25 (reprise, métaux, chèque barré), D10 (ventes sur la marge hors du cumul), R56 (copie privée sur la marge).
- 2 questions pour l'éditeur, avec mon choix par défaut :
  - Q12.1 : l'objet de faible valeur garde sa ligne et son numéro, sans regroupement (a) ;
  - Q12.2 : le livre entier, avec les identités, au propriétaire, aux administrateurs de sa portée et au responsable de l'établissement ; le vendeur autorisé voit les lignes sans les identités, sauf celles qu'il a inscrites le jour même ; tout compte qui a la case peut présenter le livre (a).
- Aucun nouvel écran : chaque besoin se loge dans un écran existant (section 6).
- Écrans existants : 6 entrées analysées pour 7 écrans (images 021, 039, 076, 077, 078, 079 et 109 vues), plus la place de l'occasion dans la fiche du produit, la facture d'achat, la caisse et le PDF : toutes incomplètes.
- 15 défauts, dont la colonne « Contrôle » du cabinet (F12.1), le complément d'une pièce oubliée et la copie de la pièce (F12.2, F12.3), l'IMEI comparé dans toute la société (F12.4), le produit sur la marge au taux 0 (F12.9), la TVA de la marge au taux normal, frais de remise en état déduits (F12.10), le dépôt-vente à la commission (F12.12) et les images 076 à 079 prises sur une société sans occasion (F12.15).
- 6 contradictions : le rachat à un professionnel sans représentant (C1), le bon de rachat qui porte le numéro de la pièce alors que le cabinet le reçoit sans lui (C2), le cahier 1 (C3), le cahier 5 (C4), le point discuté D23 (C5), le cahier 2 (C6).
- Ce qui reste incertain :
  - l'arrêté du 15/05/2020 (modèle du registre et registre informatique), lu seulement en résumé sur service-public.fr et sur un site privé : le journal des consultations gardé un an et la norme qu'il cite attendent sa lecture (D5) ;
  - le montant de 60 € de l'arrêté du 29/12/1988, lu seulement dans la page de la DGE (Q12.1) ;
  - CGI 537 et l'annexe IV (registre des métaux précieux), CMF L. 112-6, D. 112-3 et L. 561-2, CPI L. 311-4 et L. 311-8 : lus en résumé ou par extraits, jamais mot pour mot (D7, D12, D15) ;
  - les paragraphes du BOFiP (BOI-TVA-SECT-90-10, 90-20-20, 90-60) ne sont lus que par la lecture automatique résumée : ce qu'elle ne dit pas n'est pas une preuve d'absence (D8 à D10, D14) ;
  - l'export d'un objet sur la marge et sa détaxe, vus seulement dans des extraits de recherche du BOI-TVA-SECT-90-70 (D9) ;
  - le chiffre d'affaires d'un assujetti-revendeur pour les seuils de la franchise et du rythme de la CA3 : BOI-TVA-DECLA-40-10-10 non lu (D11) ;
  - la décision n° 22 de la commission de la copie privée est lue en entier, mais ni une décision plus récente ni l'issue du recours contre elle ne sont vérifiées (D12).

## 2. Ce qui est complet

Ce que les règles décident et que la maquette dessine déjà, pour un établissement de téléphonie (Lebrun Mobile, Mobile Express) et un dépôt-vente multimédia (Troc Multimédia).

| Point | Où c'est décidé | Où c'est dessiné | Conformité |
|---|---|---|---|
| Déclaration préalable de la société : récépissé (numéro, date, préfecture) avant le premier livre, fichier joint, ancien récépissé gardé en historique | `achats-et-stock.md` ; code pénal, R. 321-1 [S1] | En-tête du livre (`faitsDuLivre` : « Tenu dans PILIQI », « Déclaration préalable », « Ancien livre papier ») ; gestes `lpdecl`, `lpdeclpj`, `lpdeclvoir`, `lpdeclimp` (021, 039) | Conforme |
| Un livre ouvert par établissement ; l'ancien livre papier noté avec sa date de clôture et son lieu de rangement, obligatoire | `achats-et-stock.md` ; R. 321-6 [S1] | `lpouvrir`, `lppap` | Conforme |
| Ouvrir, saisir le récépissé : propriétaire et administrateurs de tous les établissements ; clore : propriétaire | `comptes-et-equipe.md` | Boutons « Ouvrir un livre », « Clore » (`clotLesLivres`) | Conforme |
| Case « Livre de police : inscrire un rachat », jamais précochée ; le responsable inscrit dans son établissement | `comptes-et-equipe.md` | Cases des vendeurs autorisés (`vendeursAutorisesHtml`, `lpvend`) ; « Le responsable de l'établissement inscrit toujours les rachats de son établissement » | Conforme |
| Inscription d'un rachat à un particulier : nom, prénoms, domicile, nature, numéro, date et autorité de la pièce, objets, état, prix, mode de règlement | `achats-et-stock.md` ; R. 321-3, R. 321-5 [S1] | « Nouveau rachat » (`lpnew`, `F.lpnew`, `PIECES`) | En partie : la qualité se réduit à « particulier » ou « professionnel », copie de la pièce (F12.3), personne morale (M12.1), mineur (M12.3) |
| Numéro d'ordre sans trou, propre à l'établissement ; lot de vingt objets au plus, chacun sur sa ligne | `achats-et-stock.md` ; R. 321-4 [S1] | `F.lpnew`, colonne « N° d'ordre » | Conforme à l'écran ; l'étiquette manque (M12.6) |
| IMEI de quinze chiffres à clé de Luhn ; « Hors service » sans numéro, ajouté plus tard en mention | `achats-et-stock.md` ; `CONTRADICTIONS.md`, S152 | `F.lpnew`, `lpnumadd`, puces « Hors service », « Sans numéro » | En partie : F12.4 |
| Bon de rachat imprimé prérempli, signé, joint ; à défaut « Bon manquant » puis mention datée ; photos facultatives | `achats-et-stock.md` | `bonHtml`, `lpbonimp`, `lpbon`, `lpbonadd`, `lpph`, `lpphadd` (dix photos au plus) | En partie : C2, F12.3 |
| Une ligne ne se modifie jamais ; une mention datée corrige, toujours visible ; la correction du prix ou de l'objet crée une pièce de correction | `achats-et-stock.md` ; `CONTRADICTIONS.md`, S47 | Mentions sous la ligne (`lpnumadd`, `lpbonadd`) | En partie : la mention qui corrige un prix et sa pièce de correction ne sont pas dessinées (M12.29) |
| Présenter le livre aux autorités : période, page de garde, tableau, PDF, trace au journal d'audit | `cahier/1`, § 4.7 ; `presentations_livre` (cahier 2) ; code pénal, 321-8 [S1] ; absente des règles (D5) | `presenterLeLivre`, `livrePresente`, `lppres`, `lppresimp`, `lpprespdf` | Conforme, hors le bouton montré au cabinet (F12.13) |
| Facture d'achat du particulier « Créée par le livre de police », sans TVA, une ligne par objet, jamais retournée | `achats-et-stock.md` | `entrerEnStock`, `objetsDeLAchat`, `sectionLivreDeLAchat` (facture `src: 'livre'`, `numF` = n° de police) | Conforme |
| Lot d'un professionnel : ligne « Lot d'occasion », « Reste à inscrire », facture qui montre ses objets inscrits | `achats-et-stock.md` ; `CONTRADICTIONS.md`, S48 | `blocLotAchat`, `A.achlot`, `etatDuLot`, `lotsAInscrire`, `resteDuLot`, `blocPro` | Conforme ; le partage proposé manque (F12.6) ; le représentant : C1 |
| Produit d'occasion unique, stock 0 ou 1, « Prix à fixer », vente refusée avant le prix, jamais deux fois le même objet | `achats-et-stock.md`, `catalogue.md`, `documents-de-vente.md` | `produitDeLObjet`, `occprix`, `refusObjet`, `objetTropVendu` ; liste des produits (`app-listes.js`, « Prix à fixer », TVA « Marge ») | En partie : taux 0 (F12.9) |
| Le registre des objets est une vue, jamais un second stock ; « En atelier » et « Réservé » ne bougent pas le stock | `achats-et-stock.md` ; `CONTRADICTIONS.md`, S49 | `regView` (076, 109) | En partie : objets neufs et objets sur la marge hors du livre (F12.11) |
| Ligne sur la marge : « Marge » dans la colonne du taux, mention « Régime particulier – Biens d'occasion » au pied, aucune TVA montrée | `documents-de-vente.md` ; cahier/4 · S10 | `app-vente.js` (l. 347), `app-zip.js` (l. 206 à 232) | En partie : F12.9 (totaux HT et TVA du pied) |
| Le cabinet lit un rachat comme une pièce « Rachat à un particulier » sous « Factures d'achat », avec son bon signé ; le ZIP sans le numéro de la pièce | `cabinets.md` ; `CONTRADICTIONS.md`, S130 | `pdfDuBonDeRachat` (« Pièce d'identité relevée au livre de police ») | Conforme pour le ZIP ; l'onglet « Stock et occasions » du cabinet ne l'est pas (F12.13) |
| Espèces payées pour les rachats comptées à part dans le relevé de la caisse | `caisse-et-clotures.md` | Partie 6 (M6.29 de l'étude de la partie 6) | Demandé par l'étude de la partie 6 |
| Lignes sur la marge en TMA1 dans l'e-reporting, marge en A1 et dans la ligne de son taux, part hors marge en E2 dans la CA3 | `facture-electronique.md`, `charges-et-tva.md` | Partie 9 (F9.3), partie 10 (F10.11) | Demandé par les études des parties 9 et 10 |

## 3. Ce qui manque

Chaque manque dit ce qui manque, puis où l'étude le traite.

### 3.1 Droit

- **M12.1 · La personne morale qui vend un objet n'a pas de représentant identifié.** Le registre comporte, « lorsqu'il s'agit d'une personne morale, la dénomination et le siège de celle-ci ainsi que les nom, prénoms, qualité et domicile du représentant de la personne morale qui a effectué l'opération pour son compte, avec les références de la pièce d'identité produite » (code pénal, R. 321-3, 2°) [S1]. La règle dit seulement qu'« un rachat à un professionnel s'inscrit sur sa facture d'achat » (`achats-et-stock.md`) ; la maquette rend le représentant facultatif (« Représentant présent », pièce « Non relevée ») et son aide dit que la facture « remplace la pièce d'identité et le bon de rachat » (`AIDE_PRO`, app-livre.js). → D1, C1.
- **M12.2 · L'entrepreneur individuel qui vend en professionnel.** Il est une personne physique : R. 321-3, 1° demande son nom, ses prénoms, sa qualité, son domicile et sa pièce. La règle le range parmi les professionnels, dont la facture tient lieu de tout. → D1.
- **M12.3 · Le vendeur mineur.** « Le fait […] de recevoir, à titre gratuit ou onéreux, un objet mobilier d'un mineur non émancipé sans le consentement exprès des père, mère ou tuteur est puni de l'amende prévue pour les contraventions de la 5e classe » (R. 635-4) [S1]. Aucune règle, aucun champ. → D2.
- **M12.4 · L'échange, la reprise et l'acquisition gratuite.** Le registre comporte « le prix d'achat et le mode de règlement de chaque objet ou lot d'objets ou, en cas d'échange, d'acquisition à titre gratuit ou de dépôt en vue de la vente, une estimation de la valeur vénale » (R. 321-5, 1°) [S1]. La règle ne connaît que le prix et le mode de règlement (virement, chèque, espèces) ; la reprise d'un ancien téléphone sur la vente d'un autre, courante en téléphonie, n'a ni mode ni écriture. → D3.
- **M12.5 · La mesure de protection du code du patrimoine.** Le registre porte « le cas échéant, l'indication de la mesure de protection de l'objet mobilier en application des dispositions du code du patrimoine, lorsqu'il en est donné connaissance au revendeur » (R. 321-5, 2°) [S1]. Aucun champ. → D1.
- **M12.6 · Le numéro d'ordre apparent sur l'objet.** « Le numéro d'ordre est porté sur le registre et figure de manière apparente sur chaque objet ou lot d'objets » (R. 321-4) ; son absence est une contravention de la 3e classe (R. 633-2) [S1]. La règle dit « reporté sur l'objet » ; rien ne l'imprime. → D4.
- **M12.7 · Le registre tenu dans PILIQI.** « Le traitement automatisé garantit l'intégrité, l'intangibilité et la sécurité des données enregistrées » (R. 321-6-1) ; ses « modalités et obligations techniques » sont fixées par arrêté (R. 321-8), et un registre informatique qui ne les respecte pas est une contravention de la 3e classe (R. 633-3) [S1]. D'après service-public.fr, l'arrêté du 15/05/2020 veut que chaque consultation soit journalisée (identifiant, date, heure, objet) et gardée un an [S3] [S4]. Les règles inscrivent au journal d'audit chaque inscription, mention, ouverture et clôture, jamais une lecture du livre. → D5.
- **M12.8 · La durée de conservation.** « La durée de conservation des données est de dix ans à compter de leur enregistrement dans le traitement » (R. 321-6-1) [S1]. cahier/4 · S22 la lit comme une durée minimale et efface l'identité le lendemain du dixième anniversaire de la clôture de l'exercice ; pour un traitement de données personnelles, la durée qu'un décret fixe peut aussi se lire comme la durée au-delà de laquelle les données s'effacent. → complément de cahier/4 · S22.
- **M12.9 · Le déménagement de l'établissement.** « En cas de changement du lieu de l'établissement principal, [le revendeur fait] une déclaration au commissariat de police, ou, à défaut, à la mairie tant du lieu qu'[il quitte] que de celui où [il va s']établir. Le déplacement d'un établissement secondaire doit également faire l'objet d'une déclaration […] à la mairie du lieu de l'établissement principal » (R. 321-2) [S1]. Le changement de SIRET garde l'établissement et son livre (`societe-et-etablissements.md`), sans rien rappeler. → D6.
- **M12.10 · L'objet de faible valeur.** Les objets « dont la valeur unitaire n'excède pas un montant fixé par arrêté » et sans intérêt artistique ou historique « peuvent être regroupés et faire l'objet d'une mention et d'une description communes », avec un numéro d'ordre commun (R. 321-3, dernier alinéa ; R. 321-4) [S1] ; le montant est de 60 € (arrêté du 29/12/1988, lu seulement dans la page de la DGE) [S2]. La règle veut vingt objets au plus, chacun sur sa ligne avec son numéro, chacun un produit à stock 0 ou 1. → Q12.1.
- **M12.11 · L'objet acheté pour sa matière.** Les métaux précieux et les pierres précieuses ne sont pas des biens d'occasion ; « un bien usagé qui ne remplit plus sa fonction initiale et ne conserve que les propriétés du métal ou de la pierre » non plus (BOI-TVA-SECT-90-10, § 60 à 95) [S6]. Un bijou cassé racheté au poids ne se revend donc pas sur la marge. La règle traite l'achat « au poids ou pour sa matière » pour les espèces seulement. Le registre des achats et ventes de métaux précieux (CGI, art. 537 ; annexe IV, art. 56 J quaterdecies à 56 J octodecies) est un autre registre, que la douane ne soumet à aucun agrément [S10] ; les achats au détail de métaux ferreux et non ferreux se déclarent chaque année (BOI-CF-CPF-30-30, § 65) [S5]. → D7, D15.
- **M12.12 · Le bien rénové et le bien neuf.** La rénovation ou la transformation d'un bien usagé lui fait perdre la qualité de bien d'occasion, la réparation non (BOI-TVA-SECT-90-10, § 20 à 40) ; un bien acheté neuf et revendu sans avoir servi n'est pas d'occasion (§ 15) [S6]. Aucune règle ne le dit ; la maquette range des téléphones neufs dans le registre (F12.11). → D8.
- **M12.13 · La vente hors de France d'un objet sur la marge.** Une livraison vers un autre État membre d'un bien sur la marge n'est pas exonérée : le revendeur « supporte la TVA, au taux applicable en France, sur la marge bénéficiaire », et ses ventes à des particuliers de l'Union « ne sont pas soumises aux dispositions particulières de taxation dans l'État membre d'arrivée » (BOI-TVA-SECT-90-60, § 10 et 30) [S8]. Les règles de la vente à distance (`territoires-et-ventes-hors-de-france.md`, cumul de 10 000 €, OSS) et de la livraison intracommunautaire ne l'excluent pas ; cahier/5 range l'OSS (L45) dans la section de l'occasion (3.7) sans en retirer les ventes sur la marge. L'export d'un bien d'occasion est exonéré, sur la marge ou sur le prix total selon le régime (BOI-TVA-SECT-90-70, vu en extraits) [S9]. → D9, C4.
- **M12.14 · L'achat à un revendeur d'un autre État membre.** Un bien acheté à un assujetti-revendeur d'un autre État membre qui a appliqué la marge « ne constitue pas une acquisition intracommunautaire » ; sans preuve de ce régime, le revendeur français « sera présumé avoir effectué une acquisition intracommunautaire » (BOI-TVA-SECT-90-60, § 50 et 60) [S8]. La règle du lot d'un professionnel ne dit rien du pays du fournisseur. → D10.
- **M12.15 · Le chiffre d'affaires d'une ligne sur la marge.** Les tables de totaux (M11.31 de l'étude de la partie 11), la marge brute du tableau de bord, le compte de produit, les cumuls de la franchise en base, le seuil du rythme de la CA3 et le cumul des ventes à distance comptent un « HT » ; celui d'une ligne sur la marge n'est que le HT de sa marge (`prix-et-tva.md`), et sa part hors marge va en E2 de la CA3 (`charges-et-tva.md`). Aucune règle ne dit quel montant est son chiffre d'affaires. → D11.
- **M12.16 · La copie privée d'un téléphone reconditionné.** Un téléphone reconditionné, « appareil d'occasion au sens de l'article L. 321-1 du code de commerce qui fait l'objet d'une mise en circulation après avoir subi des tests », a son propre barème, de 0,30 € à 8,40 € selon sa capacité (décision n° 22 du 01/06/2021) [S11]. La règle (`catalogue.md`, `prix-et-tva.md`) met la copie privée « dans le TTC et le HT de la ligne, au taux du produit » ; sur une ligne sur la marge, ni HT ni taux propre ne s'y appliquent. → D12.
- **M12.17 · Le dépôt-vente.** Le déposant s'inscrit comme une personne qui « remis en dépôt en vue de la vente », avec une estimation de la valeur vénale (R. 321-3, 1° ; R. 321-5, 1°) [S1] ; l'intermédiaire qui agit en son nom est « réputé avoir personnellement acquis et livré les biens », sa marge étant « la différence entre le montant total facturé à l'acheteur » et le montant versé au commettant (BOI-TVA-SECT-90-20-20, § 20 et 200) [S7]. Les règles posent le principe (vente au nom de l'établissement, somme nette due, document de restitution) ; ni le contrat de dépôt, ni le règlement du déposant, ni le sort de l'invendu, ni leurs comptes ne sont écrits. → D13.
- **M12.18 · La globalisation.** « Le système de la globalisation est purement facultatif ; il s'exerce sans option préalable » ; la période est mensuelle au réel normal, trimestrielle quand la taxe annuelle est inférieure à 4 000 € ; l'excédent d'achats « est ajouté aux achats du mois suivant » ; la régularisation annuelle tient compte de « la valeur du stock existant au 31 décembre » (BOI-TVA-SECT-90-20-20, § 240 à 340, lecture résumée) [S7]. La règle (`prix-et-tva.md`) pose le relevé numéroté et l'excédent reporté ; ni la période, ni le calcul du stock, ni la sortie, ni les objets concernés ne sont écrits. → D14.

### 3.2 Besoins des professionnels

- **M12.19 · Revendeur d'occasion : qui voit l'identité des personnes qui vendent.** La maquette montre à tout compte qui inscrit (vendeur autorisé compris) l'identité, le domicile et la pièce de toutes les personnes qui ont vendu à l'établissement depuis l'ouverture du livre (images 021 et 039) ; ses textes disent « visibles par la société et son cabinet », ce que `cabinets.md` dément. Aucune règle ne dit qui lit le livre. → Q12.2.
- **M12.20 · Téléphonie reconditionnée.** Elle achète surtout à des reconditionneurs, sur la marge, souvent dans un autre pays de l'Union (D10) ; elle vend avec un grade et une garantie (garantie légale : décision de l'étude de la partie 6, qui attend la durée pour l'occasion) ; elle paie la copie privée des appareils qu'elle met en circulation (D12) ; elle voudrait savoir si un IMEI est déclaré volé, ce qu'aucun fichier public ne permet (D15).
- **M12.21 · Bijoutier.** Il rachète de l'or au poids, qui n'est pas un bien d'occasion (M12.11) ; il note poids et titre ; il tient en plus le registre des métaux précieux (CGI, art. 537) ; il ne paie jamais en espèces. → D7, D15.
- **M12.22 · Brocanteur.** Il achète des cartons entiers d'objets de quelques euros (M12.10), vide des caves (lot hétérogène, déjà décidé), vend sur les marchés (ventes de son établissement du répertoire, `societe-et-etablissements.md`). → Q12.1.
- **M12.23 · Antiquaire.** Ses objets d'art, de collection et d'antiquité se vendent aussi sur la marge, jamais au taux réduit des objets d'art (`prix-et-tva.md`) ; ses ventes de 10 000 € et plus, ou les séries liées, le soumettent à la lutte contre le blanchiment (CMF, L. 561-2, d'après la douane) [S12] ; le certificat qu'un acheteur peut demander (décret n° 81-255 du 03/03/1981) n'est pas lu. → D15.
- **M12.24 · Dépôt-vente.** Il signe un contrat de dépôt (durée, prix de vente convenu, somme due ou commission, frais, sort de l'invendu), prévient le déposant de la vente, le règle, lui rend l'invendu ou le relance. Rien de cela n'existe dans 078. → D13, E12.4.
- **M12.25 · Reprise sur une vente.** Le client qui rend son ancien appareil en achetant le nouveau : la reprise s'inscrit au livre et se déduit du prix. → D3.
- **M12.26 · Expert-comptable.** Il lit les rachats comme pièces d'achat (règle), mais n'a ni le compte du produit d'une ligne sur la marge, ni celui des sommes dues aux déposants, ni les objets en dépôt hors bilan, ni le relevé de la marge globale ; la marge brute des articles suivis (M11.31) doit compter une ligne sur la marge sans soustraire deux fois. → D11, D13.
- **M12.27 · Revendeur : le prix de revente prévu.** Le partage au prorata des prix de revente prévus (règle) suppose qu'on les saisisse à l'inscription ; la maquette ne les demande pas (F12.6), et le prix de vente reste « Prix à fixer » jusqu'à la fiche : le prix prévu pourrait préremplir ce prix, à confirmer sur la fiche. → E12.1.

### 3.3 Écrans et états

- **M12.28 · « Nouveau rachat » (021, 039) n'a pas tout ce que la loi demande.** Ni qualité au-delà de « particulier » ou « professionnel », ni personne morale avec son représentant et sa pièce, ni case du mineur, ni nature de l'opération (achat, échange, reprise, don, dépôt) avec son estimation, ni mesure de protection, ni « Achat pour la matière » avec poids et titre, ni prix de revente prévu, ni « Chèque barré ». → E12.1.
- **M12.29 · La mention qui corrige un prix ou un objet n'est pas dessinée.** La règle crée une pièce de correction (S47) ; la maquette n'a de mentions que pour le numéro, le bon et les photos. → E12.1.
- **M12.30 · L'étiquette du numéro d'ordre n'existe nulle part.** → D4, E12.1.
- **M12.31 · Les consultations du livre ne se voient nulle part.** → D5, E12.1.
- **M12.32 · 077, dans l'espace de la société, ne dit pas pour qui il est.** Il montre le livre de chaque établissement par un bouton ; aucune règle de `isolation-et-lectures.md` ne permet cette lecture hors de l'établissement. → E12.2, M12.52.
- **M12.33 · Le registre (076, 109) n'a aucun geste.** Ni « En atelier », ni « Réservé », ni « Prix à fixer », ni durée en stock, ni filtre par établissement, ni lien vers la ligne du livre. → E12.3.
- **M12.34 · Le dépôt-vente (078) n'a aucun geste.** Ni recevoir, ni vendre, ni régler le déposant, ni restituer, ni relancer ; ses dépôts ne sont pas au livre. → E12.4.
- **M12.35 · La TVA sur la marge (079) n'a ni taux, ni établissement, ni globalisation, ni relevé, ni option.** → E12.5.
- **M12.36 · La vente d'un objet n'a pas la case « TVA sur le prix total ».** La règle l'ouvre ligne par ligne (`prix-et-tva.md`) ; ni la caisse ni la facture ne la dessinent. → E12.6.
- **M12.37 · La fiche d'un objet ne montre pas son histoire.** `sectionObjet` (fiche du produit, app-occasion.js) montre l'objet ; ni ses mentions, ni sa pièce de correction, ni son dépôt, ni sa restitution. → E12.6.
- **M12.38 · Les écrans de l'espace du cabinet (partie 14) montrent le livre et le registre.** 151, 165, 179 et 197 à 208 ouvrent « Stock et occasions » d'un client, avec son livre (198, 202, 206) ; `cabinets.md` l'interdit. Ce que la partie 12 leur impose : aucune page du livre, du registre ni des dépôts (la TVA sur la marge, sans objet ni document, se lit dans le bloc de N14.4 : C14.3 de l'étude de la partie 14, 13/12/2026) ; les rachats sous « Factures d'achat ». → F12.13, C5.

### 3.4 Pour le lot du code

Principe commun :

- chaque ligne (livre, rachat, objet, mention, pièce, présentation, dépôt, règlement, restitution, relevé) se désigne par son uuid, jamais par son `id` (`isolation-et-lectures.md`) ;
- une action qui reçoit un rachat, un objet, un dépôt ou un relevé déjà chargés les relit dans l'établissement actif (ou, pour la déclaration préalable et le relevé de la marge globale, dans la société active) avant toute écriture ;
- une ligne du livre, une mention, un règlement du déposant, une restitution et un relevé ne changent plus : on ajoute (mention, pièce de correction, contre-passation) ; seule la fonction d'effacement de l'identité touche une ligne ;
- chaque inscription, mention, ouverture, clôture, présentation, consultation, réception d'un dépôt, règlement, restitution et relevé porte son jeton de demande répétée quand il écrit, et s'inscrit au journal d'audit ;
- les tables de totaux sont écrites par la base dans la transaction de l'opération qui les change, depuis les montants enregistrés, sans recalculer une TVA, et vérifiées chaque nuit (`developpement.md`, « Vitesse ») ; le jour d'un total est celui du calendrier de l'établissement (`caisse-et-clotures.md`).

`cahier/2` décrit le livre (`declarations_prealables`, `livres_police`, `rachats`, `objets_rachetes`, `mentions_rachat`, `pieces_rachat`, `presentations_livre`) ; aucune de ces tables n'a d'`uuid`, et le registre, le dépôt-vente, la globalisation et les colonnes de la marge sur une ligne de vente n'ont aucune table (cahier/5 · L44 les annonce).

| Repère | Table ou colonne | Ce qui manque | Isolation | Unicités | Jeton |
|---|---|---|---|---|---|
| M12.39 | Toutes les tables de la partie 8 du cahier 2 | `uuid` | Inchangée | `uuid` unique | — |
| M12.40 | `rachats` | `nature_operation` (`achat`, `echange`, `reprise`, `gratuit`, `depot`) ; `estimation_valeur` (centimes, obligatoire hors achat) ; `vendeur_denomination`, `vendeur_siege` (personne morale) ; `representant_nom`, `representant_prenoms`, `representant_qualite`, `representant_domicile`, `representant_piece_nature`, `representant_piece_numero`, `representant_piece_date`, `representant_piece_autorite` (D1), qui remplacent `representant` ; `vendeur_majeur` ou `consentement_nom`, `consentement_qualite`, `consentement_piece_*` (D2) ; `mesure_protection` (texte, D1) ; `mode_paiement` étendu (`cheque_barre`, `reprise`) ; `vente_reprise_document_id` (clé composée vers le document de la vente qui reçoit la reprise, D3) | `BelongsToEtablissement` ; clés composées (etablissement_id, …) | (etablissement_id, numero) | Inscription |
| M12.41 | `objets_rachetes` | `pour_la_matiere` (booléen), `matiere` (`or`, `argent`, `platine`, `autre_metal_precieux`, `metal_ferreux_non_ferreux`), `poids_g` (entier, en centigrammes), `titre_millièmes` (D7) ; `estimation_valeur` (lot partagé, D3) ; `prix_revente_prevu` (M12.27) ; `renove` (booléen, D8) | `BelongsToEtablissement` | (etablissement_id, numero) ; IMEI unique parmi les objets en stock (index partiel) | — |
| M12.42 | `pieces_rachat` | Retirer la nature `piece_identite` et la règle `pieces_rachat_complement_par_une_mention` (S21 : aucune copie) | Inchangée | — | — |
| M12.43 | `consultations_livre` (nouvelle) | Qui (compte, nom gardé), quand, quoi (livre, ligne par uuid, présentation, recherche faite), d'où (poste) ; effacée au bout d'un an (D5) | `BelongsToEtablissement` | — | — |
| M12.44 | `depots_vente` (nouvelle, D13) | Rachat de nature `depot` qui l'inscrit (clé composée) ; objet ; prix de vente convenu ; somme nette due au déposant ou taux de sa part ; durée ; frais de garde ; date de fin ; état (`en_depot`, `vendu`, `regle`, `rendu`, `abandonne`) | `BelongsToEtablissement` | (etablissement_id, rachat_id, objet_rachete_id) | Réception |
| M12.45 | `reglements_deposant` et `restitutions_depot` (nouvelles, D13) | Règlement : dépôt, montant, mode, date, référence, contre-passation liée ; restitution : document numéroté sans trou par établissement et par année, objets rendus, date, signature du déposant | `BelongsToEtablissement` | (etablissement_id, annee, numero) pour la restitution | Chacun |
| M12.46 | `lignes_ticket`, `lignes_facture`, `lignes_avoir` | `regime` (`general`, `marge`) ; `option_prix_total` (case « TVA sur le prix total ») ; `prix_achat_objet` ; `marge_base`, `tva_marge`, `ht_marge`, `hors_marge` (`prix-et-tva.md`) ; `somme_due_deposant` et clé composée vers `depots_vente` ; `ca_ht` (D11) | `BelongsToEtablissement` | — | Celui du document |
| M12.47 | `reglages_globalisation_marge` et `releves_marge_globale` (nouvelles, D14) | Réglage daté de la société, en ajout seul ; relevé : numéro, période, par taux : ventes TTC, achats, excédent reporté, stock au 31 décembre, base, TVA ; jamais modifié | `BelongsToSociete` ; le relevé compte les établissements de la société dans un territoire de la TVA | (societe_id, numero) ; (societe_id, periode) | Relevé |
| M12.48 | `totaux_ventes_taux_jour` (M11.32 de l'étude de la partie 11, étendue) | Nature `marge` : TTC des lignes, base de la marge, TVA, HT de la marge, part hors marge, nombre d'objets, avoirs déduits ; aussi le chiffre d'affaires de D11 | `BelongsToEtablissement` | (etablissement_id, jour, territoire, taux, nature) | — |
| M12.49 | `totaux_stock_jour` (M11.37, étendue) et `totaux_achats_jour` (M11.36, étendue) | Stock : nombre d'objets d'occasion en stock et leur valeur au prix d'achat, dépôts exclus ; achats : prix d'achat des objets entrés sur la marge, par taux du bien neuf (base de la globalisation) | `BelongsToEtablissement` | Celles de la partie 11 | — |
| M12.50 | `totaux_depots_jour` (nouvelle) | Par (établissement, jour) : objets reçus, vendus, rendus, en dépôt à la fin du jour, estimation des objets en dépôt, somme due aux déposants, somme réglée | `BelongsToEtablissement` | (etablissement_id, jour) | — |
| M12.51 | `livres_police` | La contrainte `livres_police_d_une_societe_commerce` (« société Commerce ou atelier », S87) remplacée par la case « Objets d'occasion » de l'établissement (cahier/4 · D9) | `BelongsToEtablissement` | Un livre ouvert par établissement (index partiel) | — |
| M12.52 | `isolation-et-lectures.md` | Les lectures de l'espace de la société : livres, registre, dépôts et marge des établissements de la portée de la personne (selon Q12.2), et le relevé de la marge globale, qui compte toute la société | — | — | — |
| M12.53 | `rachats` (effacement) | La tâche planifiée qui efface l'identité filtre explicitement par établissement, lit la date de clôture de l'exercice de la société, efface aussi l'identité du représentant et du consentement (D1, D2), jamais le reste de la ligne | Filtre explicite (protocole, point 2) | — | — |
| M12.54 | `app:verifier-isolation` | Ajouter `consultations_livre`, `depots_vente`, `reglements_deposant`, `restitutions_depot`, `releves_marge_globale`, `reglages_globalisation_marge`, `totaux_depots_jour` | — | — | — |
| M12.55 | Tests | Numéro d'ordre sans trou sous inscriptions simultanées (groupe `concurrence`) ; deux règlements simultanés du même déposant ; vente et restitution simultanées du même objet en dépôt ; reprise imputée deux fois ; IMEI d'un autre établissement accepté sans le citer ; consultation journalisée à chaque lecture ; chaque geste de 021, 039, 076 à 079 en navigateur | — | — | — |
| M12.56 | Lecture du livre | 50 lignes par page, index (etablissement_id, numero) ; recherche par nom, IMEI, numéro de série ou numéro d'ordre servie par le serveur, jamais tout le livre chargé | — | — | — |

**Données personnelles des personnes qui vendent et des déposants.**

- Ce qu'on garde : ce que R. 321-3 et R. 321-5 exigent, rien de plus (nom, prénoms, qualité, domicile, nature, numéro, date et autorité de la pièce ; pour une personne morale, sa dénomination, son siège et son représentant ; pour un mineur, le consentement) ; le bon signé ; les photos de l'objet, jamais de la personne ni de sa pièce ; aucune copie de la pièce (S21).
- Combien de temps : l'identité s'efface de la ligne le lendemain du dixième anniversaire de la clôture de l'exercice de l'inscription (`achats-et-stock.md`, `caisse-et-clotures.md`, liste fermée des effacements ; cahier/4 · S22, avec le complément de la section 4) ; la ligne reste sans elle ; les consultations, un an (D5).
- Qui la voit : selon Q12.2 ; jamais le cabinet lié, qui ne voit ni le livre, ni le registre, ni le numéro de la pièce (`cabinets.md`) ; jamais un autre établissement.
- Comment elle s'efface : par une seule fonction, inscrite au journal d'audit, que la base est seule à permettre sur la ligne (`caisse-et-clotures.md`) ; le bon signé, pièce de la facture d'achat, suit la conservation des pièces comptables.

**Vitesse : chaque chiffre clé et sa table.**

| Chiffre | Écran | Table de totaux | Grain | Mise à jour |
|---|---|---|---|---|
| Objets en stock et leur valeur | 076, 109 (« En stock ») | `totaux_stock_jour` (M12.49) | établissement × jour | entrée par le livre ou l'inventaire d'ouverture ; sortie par une vente, un avoir, une pièce de correction, une restitution |
| Objets vendus et marge du mois | 076, 079 | `totaux_ventes_taux_jour`, nature `marge` (M12.48) | établissement × jour × territoire × taux | vente, avoir, depuis les montants enregistrés de chaque ligne |
| TVA sur la marge du mois | 076, 079 | `totaux_ventes_taux_jour`, nature `marge` ; en globalisation, le relevé (M12.47) | idem ; relevé par période | idem ; le relevé une fois, à la fin de sa période |
| Objets en dépôt, somme due aux déposants | 078 | `totaux_depots_jour` (M12.50) | établissement × jour | réception, vente, avoir, règlement, restitution |
| En stock depuis plus de 90 jours | 076, 109 | Aucune : requête bornée sur l'index (etablissement_id, en_stock, entre_le), 50 lignes par page | — | — |
| Marge brute des articles suivis | Tableau de bord (partie 11) | `totaux_ventes_jour` (M11.31) : le chiffre d'affaires de D11 moins le prix d'achat de l'objet, coût de sortie gardé | établissement × jour × vendeur | vente et avoir |

`cahier/2` n'a aucune de ces tables (la partie 11 l'a déjà relevé pour les siennes) ; `totaux_depots_jour` est la seule table nouvelle.

## 4. Décisions de droit

Quinze décisions, là où aucune règle ne tranche, puis les compléments d'entrées existantes. Chaque texte est prêt à copier dans `cahier/4` ; les numéros définitifs sont ceux que le coordinateur leur donne. Les paragraphes du BOFiP cités ne sont lus que par la lecture automatique de la page, qui les résume : ce qu'elle ne rapporte pas n'est jamais tenu pour absent, et chaque décision qui s'y appuie le dit.

### Texte de D1

```markdown
## D1 · Personne morale, entrepreneur individuel et mesure de protection au livre de police

**Question.** Que porte la ligne du livre quand l'objet est vendu par une société, une association ou un entrepreneur individuel, et quand l'objet est protégé au titre du code du patrimoine ?

**Décision de Claude : toute ligne dit la qualité de la personne qui vend. Une personne morale s'inscrit avec sa dénomination, son siège et son représentant présent, identifié par sa pièce ; sans cette pièce, l'inscription est refusée, même avec la facture. Un entrepreneur individuel s'inscrit avec sa propre identité et sa pièce. La mesure de protection s'inscrit quand le revendeur la connaît.**

**Pourquoi**

- Le registre comporte, pour une personne morale, « la dénomination et le siège de celle-ci ainsi que les nom, prénoms, qualité et domicile du représentant de la personne morale qui a effectué l'opération pour son compte, avec les références de la pièce d'identité produite » (code pénal, R. 321-3, 2°).
- Pour une personne physique, « les nom, prénoms, qualité et domicile » et « la nature, le numéro et la date de délivrance de la pièce d'identité produite […], avec l'indication de l'autorité qui l'a établie » (R. 321-3, 1°) : un entrepreneur individuel est une personne physique.
- Le registre porte aussi, « le cas échéant, l'indication de la mesure de protection de l'objet mobilier en application des dispositions du code du patrimoine, lorsqu'il en est donné connaissance au revendeur » (R. 321-5, 2°).
- Les achats à des entreprises sont visés par le registre (page de la DGE, lue en résumé).
- La règle actuelle (« un rachat à un professionnel s'inscrit sur sa facture d'achat ») ne demande rien de cela, et la maquette dit que la facture « remplace la pièce d'identité et le bon de rachat ».

**Ce que PILIQI fait**

1. « Nouveau rachat » fait choisir la qualité de la personne qui vend : « Particulier », « Entrepreneur individuel » ou « Société, association ou autre personne morale ».
2. Particulier : ce que la règle demande déjà, plus la qualité (texte court, « Particulier » proposé).
3. Entrepreneur individuel : sa facture d'achat et sa ligne « Lot d'occasion » comme pour tout professionnel, et en plus son nom, ses prénoms, son domicile et sa pièce, comme un particulier ; la ligne garde le fournisseur de la facture.
4. Personne morale : la dénomination et le siège se lisent sur la fiche du fournisseur de la facture, en lecture seule ; le représentant présent (nom, prénoms, qualité, domicile) et sa pièce (nature, numéro, date, autorité) sont obligatoires. Sans eux : « Le représentant de la société qui vend doit produire sa pièce d'identité : le livre de police l'exige (code pénal, R. 321-3, 2°). »
5. Un lot inscrit en plusieurs fois porte, à chaque inscription, le représentant présent ce jour-là.
6. La facture du professionnel reste la pièce du prix ; aucun bon de rachat n'est demandé à un professionnel.
7. Un champ facultatif « Mesure de protection (code du patrimoine) » s'ouvre sous « Plus d'informations » ; rempli, il s'imprime sur la ligne, la fiche de l'objet et la présentation du livre.
8. L'identité du représentant et celle de l'entrepreneur individuel s'effacent avec celle de toute personne qui vend (cahier/4 · S22) ; la dénomination et le siège d'une personne morale restent, n'étant pas des données personnelles.
9. Règles : `achats-et-stock.md` (« Le rachat », « Le lot d'un professionnel »), `caisse-et-clotures.md` (liste des effacements).

**Sources**

- Code pénal, édition du 20/11/2026 (codes.droit.org, PDF converti en texte) : R. 321-3, R. 321-5, R. 321-7, lus le 12/12/2026.
- Direction générale des entreprises, « Démarrer la vente de biens d'occasion », publiée le 05/12/2025 : lue en résumé le 12/12/2026.

**Questions au professionnel**

- Un lot expédié par une entreprise, sans représentant présent : la pièce à relever est-elle celle du signataire de la facture, communiquée par l'entreprise, ou l'achat se fait-il seulement en présence d'un représentant ?
- La qualité d'un particulier se réduit-elle à « particulier », ou faut-il sa profession ?

**État.** Décision prise le 12/12/2026 (étude de complétude de la partie 12). Règles à compléter (`achats-et-stock.md`). Maquette à compléter (E12.1) ; C1. Réponse d'un professionnel : en attente.
```

### Texte de D2

```markdown
## D2 · Vendeur mineur

**Question.** Que fait PILIQI quand la personne qui vend un objet est mineure ?

**Décision de Claude : une case obligatoire « La personne qui vend est majeure, ou mineure émancipée » ; décochée, l'inscription demande le consentement exprès du père, de la mère ou du tuteur, présent et identifié par sa pièce, qui signe aussi le bon ; sinon elle est refusée.**

**Pourquoi**

- « Le fait, par une personne mentionnée à l'article R. 321-1, de recevoir, à titre gratuit ou onéreux, un objet mobilier d'un mineur non émancipé sans le consentement exprès des père, mère ou tuteur est puni de l'amende prévue pour les contraventions de la 5e classe » (code pénal, R. 635-4).
- La date de naissance n'est pas une mention du registre (R. 321-3) : la demander ajouterait une donnée personnelle que la loi n'exige pas.

**Ce que PILIQI fait**

1. Pour un particulier, la case est obligatoire et jamais cochée d'avance.
2. Décochée : « Consentement du père, de la mère ou du tuteur » (nom, prénoms, qualité, nature, numéro, date et autorité de la pièce) ; le bon de rachat porte une seconde signature, « Consentement exprès ».
3. Sans consentement : « Un objet ne s'achète à un mineur qu'avec le consentement exprès de son père, de sa mère ou de son tuteur (code pénal, R. 635-4). »
4. L'identité de la personne qui consent s'efface avec celle de la personne qui vend (cahier/4 · S22).
5. Un dépôt (D13) suit la même règle.

**Sources**

- Code pénal, édition du 20/11/2026 : R. 321-3, R. 635-4, lus le 12/12/2026.

**Questions au professionnel**

- Un consentement écrit et signé, sans présence du parent, suffit-il ?

**État.** Décision prise le 12/12/2026 (étude de complétude de la partie 12). Règles à compléter (`achats-et-stock.md`). Réponse d'un professionnel : en attente.
```

### Texte de D3

```markdown
## D3 · Échange, reprise et acquisition gratuite

**Question.** Comment le livre inscrit-il un objet reçu en échange, en reprise sur une vente ou gratuitement, et comment la reprise se règle-t-elle ?

**Décision de Claude : chaque ligne dit la nature de l'opération (achat, reprise, échange, don, dépôt) ; hors achat, une estimation de la valeur vénale, par objet ou par lot, est obligatoire. La reprise s'inscrit au livre le jour même, au prix de reprise convenu, qui est aussi son estimation et le prix d'achat de l'objet ; elle règle la vente par un mode « Reprise » qui désigne sa ligne du livre.**

**Pourquoi**

- Le registre comporte « le prix d'achat et le mode de règlement de chaque objet ou lot d'objets ou, en cas d'échange, d'acquisition à titre gratuit ou de dépôt en vue de la vente, une estimation de la valeur vénale de chaque objet ou lot d'objets » (code pénal, R. 321-5, 1°) ; R. 321-3, 1° vise la personne qui a « apporté à l'échange ».
- La marge se calcule sur le prix d'achat justifié (BOI-TVA-SECT-90-20-20, § 110 et 140, lecture résumée) : le prix de reprise, inscrit au livre et à la facture d'achat créée par le livre, en est la pièce.
- La reprise d'un ancien appareil sur la vente d'un nouveau est courante en téléphonie ; sans mode, l'établissement la saisirait en remise, ce qui changerait la base de la vente.

**Ce que PILIQI fait**

1. « Nouveau rachat » fait choisir la nature : « Achat » (par défaut), « Reprise sur une vente », « Échange », « Don », « Dépôt » (D13).
2. Reprise :
   1. l'objet s'inscrit comme un achat à un particulier (identité, pièce, objet, bon signé), son prix étant le prix de reprise ; la facture d'achat créée par le livre le porte ;
   2. son mode de règlement est « Reprise » ; la ligne donne un numéro de reprise ;
   3. la vente, à la caisse ou en facture, reçoit un paiement de mode « Reprise » qui désigne cette ligne, du montant de la reprise au plus ; une reprise ne règle qu'un seul document, de l'établissement, le jour même ou dans les sept jours ;
   4. une reprise plus forte que la vente : le reste se paie à la personne par un mode ordinaire, sous le plafond des espèces du rachat ;
   5. la vente garde sa base entière : la reprise est un paiement, jamais une remise ;
   6. annuler la vente par un avoir laisse la reprise acquise ; son crédit se rend selon les règles des avoirs.
3. Échange sans vente de PILIQI, ou don : le prix est 0 € et l'estimation obligatoire ; l'objet d'un don a un prix d'achat de 0 €, sa marge étant son prix de vente.
4. Le plafond des espèces s'apprécie sur le prix du rachat, reprise comprise.
5. La caisse, le relevé, la TVA exigible des services et l'e-reporting des paiements traitent la « Reprise » comme un mode de paiement sans espèces (études des parties 6 et 9, citées sans les refaire).

**Sources**

- Code pénal, édition du 20/11/2026 : R. 321-3, R. 321-5, lus le 12/12/2026.
- BOFiP, BOI-TVA-SECT-90-20-20 (version du 14/05/2025, en consultation publique), § 110 et 140 : lus le 12/12/2026 par la lecture automatique résumée.

**Questions au professionnel**

- La reprise est-elle bien un paiement de la vente, sa base restant entière, et non une remise ?
- Le prix de reprise convenu vaut-il prix d'achat pour la marge, ou faut-il l'estimation de la valeur vénale ?
- Comment la reprise se transmet-elle dans l'e-reporting des paiements d'un service ?

**État.** Décision prise le 12/12/2026 (étude de complétude de la partie 12). Règles à compléter (`achats-et-stock.md`, `paiements-et-avoirs.md`, `caisse-et-clotures.md`). Réponse d'un professionnel : en attente.
```

### Texte de D4

```markdown
## D4 · Numéro d'ordre apparent sur l'objet

**Question.** Comment le numéro d'ordre figure-t-il sur l'objet ?

**Décision de Claude : chaque objet inscrit a une étiquette imprimable depuis sa ligne, réimprimable à tout moment, qui ne porte que le numéro d'ordre, l'établissement, la date d'inscription et le code-barres du numéro.**

**Pourquoi**

- « Chaque objet exposé à la vente ou détenu en stock est affecté d'un numéro d'ordre » ; « le numéro d'ordre est porté sur le registre et figure de manière apparente sur chaque objet ou lot d'objets » (code pénal, R. 321-4).
- Un numéro qui n'apparaît pas est une contravention de la 3e classe (R. 633-2).
- La règle dit « reporté sur l'objet » sans dire comment.

**Ce que PILIQI fait**

1. Après l'inscription, la fenêtre propose « Imprimer les étiquettes » ; chaque ligne et la fiche de l'objet ont « Étiquette ».
2. Format : étiquette de 57 × 32 mm, ou planche A4 ; numéro d'ordre en gros, code-barres du numéro, nom de l'établissement, date d'inscription ; ni identité, ni prix d'achat, ni prix de vente.
3. L'impression se fait dans le navigateur depuis ce que l'écran a déjà lu : elle n'appelle pas le serveur et ne s'inscrit nulle part.
4. Le code-barres de l'étiquette retrouve l'objet à la caisse.

**Sources**

- Code pénal, édition du 20/11/2026 : R. 321-4, R. 633-2, lus le 12/12/2026.

**Questions au professionnel**

- Aucune de droit.

**État.** Décision prise le 12/12/2026 (étude de complétude de la partie 12). Règles à compléter (`achats-et-stock.md`). Maquette à compléter (E12.1).
```

### Texte de D5

```markdown
## D5 · Le livre de police tenu dans PILIQI : intégrité et consultations

**Question.** Que doit garantir le livre de police tenu dans PILIQI pour dispenser du registre coté et paraphé ?

**Décision de Claude : chaque ligne et chaque mention s'enregistrent en ajout seul, avec une empreinte chaînée à la précédente du même livre, vérifiée à chaque présentation ; chaque consultation du livre s'inscrit dans un journal des consultations, gardé un an ; à confirmer sur l'arrêté du 15/05/2020.**

**Pourquoi**

- « La tenue du registre au moyen d'un traitement automatisé de données à caractère personnel dispense de la tenue d'un registre physique coté et paraphé » ; « le traitement automatisé garantit l'intégrité, l'intangibilité et la sécurité des données enregistrées » (code pénal, R. 321-6-1).
- Un arrêté fixe « les modalités et obligations techniques » du registre informatique (R. 321-8) ; un registre qui ne les respecte pas est une contravention de la 3e classe (R. 633-3).
- D'après service-public.fr (fiche F39552, vérifiée le 24/04/2026, lue en résumé), chaque consultation se journalise (identifiant, date, heure, objet) et le journal se garde un an ; la fiche cite une norme d'archivage. L'arrêté du 15/05/2020 (NOR MICB1932177A) n'a été lu qu'en résumé, sur un site privé.
- Les règles inscrivent au journal d'audit les inscriptions, mentions, ouvertures et clôtures, jamais une lecture.

**Ce que PILIQI fait**

1. Chaque ligne, objet et mention porte l'empreinte de son contenu et de l'empreinte précédente du même livre ; la base refuse toute modification (règle existante).
2. « Présenter le livre » vérifie la chaîne de la période et l'écrit sur la page de garde : « Chaîne des empreintes vérifiée le JJ/MM/AAAA à HH:MM : intacte. »
3. Chaque ouverture de la page du livre, d'une ligne, de la fiche d'un rachat, chaque recherche et chaque présentation inscrit, dans `consultations_livre`, le compte, la date, l'heure, l'objet (livre, ligne par son uuid, recherche, période présentée) et le poste.
4. Le journal des consultations se lit sous « Consultations du livre », par le propriétaire, les administrateurs de tous les établissements et le responsable de l'établissement ; il se présente avec le livre quand les autorités le demandent.
5. Une consultation s'efface un an après son inscription ; cet effacement entre dans la liste fermée des effacements.
6. Le fichier des pièces (bon signé, photos) se garde selon `emails-audit-fichiers.md`, contrôlé à l'entrée.
7. La présentation du livre, dessinée (`cahier/1`, § 4.7 ; `presentations_livre`) mais absente des règles, s'écrit dans `achats-et-stock.md` : qui présente (tout compte qui a la case, selon Q12.2), la période, la page de garde avec la chaîne vérifiée, le PDF et son empreinte, l'inscription au journal d'audit et aux consultations ; refuser de présenter le livre à l'autorité compétente est un délit (code pénal, 321-8).

**Sources**

- Code pénal, édition du 20/11/2026 : 321-8, R. 321-6, R. 321-6-1, R. 321-8, R. 633-3, lus le 12/12/2026.
- Service-public.fr, fiche F39552 (vérifiée le 24/04/2026) : lue en résumé le 12/12/2026.
- Arrêté du 15/05/2020 (JORF n° 128 du 27/05/2020) : lu en résumé seulement ; Légifrance refuse la lecture automatique.

**Questions au professionnel**

- L'arrêté du 15/05/2020 impose-t-il une norme ou une certification que PILIQI doit obtenir ?
- Le journal des consultations vise-t-il toute lecture par l'équipe, ou seulement les accès extérieurs ?
- Sa durée d'un an est-elle bien celle de l'arrêté ?

**État.** Décision prise le 12/12/2026 (étude de complétude de la partie 12), à confirmer sur le texte de l'arrêté. Règles à compléter (`achats-et-stock.md`, `caisse-et-clotures.md`, `emails-audit-fichiers.md`). Réponse d'un professionnel : en attente.
```

### Texte de D6

```markdown
## D6 · Déménagement d'un établissement qui tient un livre de police

**Question.** Que rappelle PILIQI quand un établissement qui tient un livre change de lieu, ou quand un livre s'ouvre dans un autre établissement ?

**Décision de Claude : au changement de SIRET d'un établissement qui a un livre ouvert, l'« À faire » de l'espace de la société demande la déclaration au commissariat ou à la mairie que fixe R. 321-2, et la case « Déclaration faite le … », avec son récépissé ; à l'ouverture d'un livre dans un autre établissement que le premier, un rappel dit de vérifier la déclaration préalable.**

**Pourquoi**

- « En cas de changement du lieu de l'établissement principal, [le revendeur fait] une déclaration au commissariat de police, ou, à défaut, à la mairie tant du lieu qu'[il quitte] que de celui où [il va s']établir. Le déplacement d'un établissement secondaire doit également faire l'objet d'une déclaration […] à la mairie du lieu de l'établissement principal. Il est remis un récépissé de ces déclarations » (code pénal, R. 321-2).
- La déclaration préalable se fait à la préfecture du lieu de l'établissement principal (R. 321-1) ; un défaut de déclaration est une contravention de la 5e classe (R. 635-3).
- Un changement de SIRET garde l'établissement et son historique (`societe-et-etablissements.md`) : le livre continue.

**Ce que PILIQI fait**

1. Au changement de SIRET d'un établissement « Objets d'occasion » qui a un livre ouvert : « Établissement [nom] déplacé : déclarez ce changement au commissariat de police ou, à défaut, à la mairie (code pénal, R. 321-2). » au propriétaire et aux administrateurs de tous les établissements ; le texte dit les deux lieux pour l'établissement principal indiqué par la société, la mairie de l'établissement principal pour un autre.
2. « Déclaration faite le … » se note avec son récépissé, joint et contrôlé comme une pièce du livre ; elle s'affiche dans l'en-tête du livre et s'inscrit au journal d'audit.
3. L'en-tête du livre et la présentation montrent l'adresse de chaque période.
4. À l'ouverture d'un livre dans un établissement autre que le premier : « Vérifiez que la déclaration préalable de la société couvre aussi cet établissement. »

**Sources**

- Code pénal, édition du 20/11/2026 : R. 321-1, R. 321-2, R. 635-3, lus le 12/12/2026.

**Questions au professionnel**

- Un nouvel établissement secondaire demande-t-il une nouvelle déclaration préalable, ou seulement une déclaration au commissariat ?

**État.** Décision prise le 12/12/2026 (étude de complétude de la partie 12). Règles à compléter (`achats-et-stock.md`, `societe-et-etablissements.md`). Réponse d'un professionnel : en attente.
```

### Texte de D7

```markdown
## D7 · Objet acheté pour sa matière : métaux précieux et métaux ferreux et non ferreux

**Question.** Comment PILIQI inscrit, paie et revend un objet acheté pour son métal ?

**Décision de Claude : une case « Achat pour la matière » sur l'objet, avec la matière, le poids et le titre ; un tel objet se paie seulement par chèque barré ou par virement à un compte au nom de la personne qui vend, ne se revend jamais sur la marge et n'est pas un produit d'occasion ; le registre des métaux précieux du CGI reste hors de PILIQI.**

**Pourquoi**

- Les métaux précieux et les pierres précieuses sont exclus des biens d'occasion ; un bien usagé « qui ne remplit plus sa fonction initiale et ne conserve que les propriétés du métal ou de la pierre » n'en est pas un ; les bijoux et l'orfèvrerie qui gardent leur fonction suivent le régime commun (BOI-TVA-SECT-90-10, § 60 à 95, lecture résumée).
- Les achats au détail de métaux ferreux et non ferreux se paient par chèque barré ou par virement à un compte au nom du vendeur, quel que soit le montant (CMF, L. 112-6, lu à travers BOI-CF-CPF-30-30, § 60, lecture résumée) ; la règle l'a déjà décidé pour les espèces.
- Les achats au détail de ces métaux se déclarent chaque année, avec l'identité des vendeurs et le cumul par vendeur (BOI-CF-CPF-30-30, § 65).
- Qui détient des ouvrages en métaux précieux pour sa profession tient un registre de ses achats, ventes, réceptions et livraisons (CGI, art. 537 ; annexe IV, art. 56 J quaterdecies à 56 J octodecies), sous une forme libre, sans agrément (douane, « Tenir un livre de police », lue en résumé) ; son contenu exact n'est pas lu.

**Ce que PILIQI fait**

1. Sous chaque objet, la case « Achat pour la matière » : matière (or, argent, platine, autre métal précieux, métaux ferreux et non ferreux), poids en grammes à deux décimales (obligatoire), titre en millièmes (facultatif, proposé pour un métal précieux).
2. Cochée, le mode « Espèces » disparaît du rachat entier, et « Chèque barré » ou « Virement » se choisit ; le virement demande le titulaire du compte, qui doit être la personne qui vend.
3. L'objet entre en stock comme un produit ordinaire au régime général, au coût de son prix d'achat, sans régime de la marge : sa vente prend la TVA sur le prix total ; il ne paraît pas dans le registre des objets.
4. Un bijou qui garde sa fonction reste un objet d'occasion ordinaire, sur la marge ; seul le choix « pour la matière » l'en sort.
5. « Achats de métaux de l'année » se télécharge depuis la page du livre (CSV et PDF) : pour chaque personne qui vend, identité, adresse, cumul de l'année, poids et matière ; PILIQI ne dépose rien.
6. La fenêtre et l'aide disent que le registre des métaux précieux (CGI, art. 537) se tient hors de PILIQI (D15).

**Sources**

- BOFiP, BOI-TVA-SECT-90-10 (version du 20/03/2024), § 5 à 95 : lus le 12/12/2026 par la lecture automatique résumée.
- BOFiP, BOI-CF-CPF-30-30 (version du 15/05/2019), § 60, 65 et 80 : lus en résumé.
- Douane, « Tenir un livre de police » (métaux précieux) : lue en résumé le 12/12/2026.
- CMF, L. 112-6, et CGI, art. 537 : non lus mot pour mot (Légifrance refuse la lecture automatique ; le CMF de codes.droit.org dépasse la taille lisible).

**Questions au professionnel**

- La revente d'or « matière » à un affineur relève-t-elle de l'autoliquidation, et à quelles conditions ?
- Le livre de police (code pénal) et le registre des métaux précieux (CGI, art. 537) peuvent-ils être un seul registre tenu dans PILIQI ?
- La déclaration annuelle des achats de métaux s'étend-elle aux métaux précieux ?

**État.** Décision prise le 12/12/2026 (étude de complétude de la partie 12). Règles à compléter (`achats-et-stock.md`, `prix-et-tva.md`). Réponse d'un professionnel : en attente.
```

### Texte de D8

```markdown
## D8 · Bien rénové ou transformé, bien neuf jamais utilisé

**Question.** Un objet remis à neuf, transformé, ou neuf jamais utilisé reste-t-il un bien d'occasion vendu sur la marge ?

**Décision de Claude : non pour un bien rénové ou transformé, que la fiche de l'objet marque d'une case qui le passe au régime général ; un objet dont l'état est « Neuf, jamais utilisé » fait avertir, sans rien changer d'office.**

**Pourquoi**

- La réparation, qui restitue les caractéristiques initiales, laisse au bien sa qualité d'occasion ; la rénovation ou la transformation « font perdre à ce dernier la qualification de bien d'occasion », la rénovation se mesurant à la valeur des éléments utilisés (BOI-TVA-SECT-90-10, § 20 à 40, lecture résumée).
- Un bien « acquis neuf puis revendu sans avoir été utilisé ne peut être considéré comme étant d'occasion » (§ 15).
- Les frais de remise en état restent hors de la base de la marge (règle) ; ils ne disent pas, seuls, si le bien a été rénové.

**Ce que PILIQI fait**

1. La fiche d'un objet d'occasion porte la case « Rénové ou transformé : n'est plus un bien d'occasion », décochée ; cochée, avec un motif, elle passe l'objet au régime général : sa vente prend la TVA sur le prix total ; elle s'inscrit au journal d'audit et ne se décoche plus après une vente.
2. Sa bulle reprend le critère du BOFiP sans le calculer.
3. L'état « Neuf, jamais utilisé » d'un objet inscrit au livre fait dire : « Un bien neuf jamais utilisé n'est pas un bien d'occasion : vérifiez son régime avec votre comptable. »
4. Un produit né d'une facture d'achat de produits neufs n'entre jamais au registre des objets (F12.11).

**Sources**

- BOFiP, BOI-TVA-SECT-90-10 (version du 20/03/2024), § 15 à 40 : lus le 12/12/2026 par la lecture automatique résumée.

**Questions au professionnel**

- Un téléphone reconditionné (écran, batterie et coque changés) est-il réparé ou rénové au sens du § 40 ?
- Un objet neuf jamais utilisé, acheté à un particulier, peut-il se revendre sur la marge ?

**État.** Décision prise le 12/12/2026 (étude de complétude de la partie 12). Règles à compléter (`achats-et-stock.md`, `prix-et-tva.md`). Réponse d'un professionnel : en attente.
```

### Texte de D9

```markdown
## D9 · Vente hors de France d'un objet sur la marge

**Question.** Comment se vend sur la marge un objet expédié dans un autre pays de l'Union, hors de l'Union ou vers un autre territoire français ?

**Décision de Claude : une ligne sur la marge ne prend jamais la nature « Vente à distance dans l'Union » ni « Livraison intracommunautaire » ; vendue à un client de l'Union, particulier ou professionnel, elle reste une vente en France sur sa marge, hors du cumul des 10 000 € et hors OSS. Exportée, ou expédiée vers un autre territoire français, elle suit l'export, avec ses preuves ; la détaxe ne se propose pas sur la marge, à confirmer.**

**Pourquoi**

- Les livraisons de biens d'occasion sur la marge vers un autre État membre « ne sont pas soumises aux dispositions particulières de taxation dans l'État membre d'arrivée » prévues pour la vente à distance ; le revendeur « supporte la TVA, au taux applicable en France, sur la marge bénéficiaire », quel que soit l'acquéreur (BOI-TVA-SECT-90-60, § 10 et 30, lecture résumée).
- La facture ne fait pas apparaître la taxe et porte la mention du régime (§ 30 et 40).
- Les livraisons de biens d'occasion exportés hors de l'Union sont exonérées, sur la marge ou sur le prix total selon le régime (BOI-TVA-SECT-90-70, vu dans des extraits de recherche seulement).
- Les règles de la vente à distance (`territoires-et-ventes-hors-de-france.md`, cahier/4 · D10) et cahier/5 · L45 (OSS, rangé dans la section de l'occasion) ne l'excluent pas.

**Ce que PILIQI fait**

1. Sur une ligne sur la marge, les natures « Vente à distance dans l'Union » et « Livraison intracommunautaire » ne se proposent pas ; un client de l'Union reçoit une vente en France, au taux du territoire de l'établissement, sur sa marge.
2. Ces lignes n'entrent pas dans le cumul des ventes à distance.
3. « Export » et « Livraison vers un autre territoire français » restent possibles sur une ligne sur la marge, avec les mêmes preuves : la TVA de sa marge est nulle ; sa ligne de la CA3 (E1 pour le prix entier, ou la marge en E1 et le reste en E2) attend la réponse du professionnel.
4. Un bordereau de détaxe ne se propose pas sur une ligne sur la marge : « La détaxe ne s'applique pas à une ligne sur la marge dans PILIQI : cochez « TVA sur le prix total » pour la proposer. »
5. Cahier/5 · L45 ne garde de l'OSS que ce que `territoires-et-ventes-hors-de-france.md` en dit ; l'OSS ne vise jamais une ligne sur la marge.

**Sources**

- BOFiP, BOI-TVA-SECT-90-60 (version du 14/05/2025, en consultation publique), § 10 à 70 : lus le 12/12/2026 par la lecture automatique résumée.
- BOFiP, BOI-TVA-SECT-90-70 : vu seulement dans les extraits d'une recherche du 12/12/2026.

**Questions au professionnel**

- Sur quelle ligne de la CA3 va un objet sur la marge exporté ?
- La détaxe d'un voyageur s'applique-t-elle à un bien vendu sur la marge ?
- La vente sur la marge à un professionnel de l'Union, taxée en France, entre-t-elle dans l'e-reporting des opérations internationales ?

**État.** Décision prise le 12/12/2026 (étude de complétude de la partie 12). Règles à compléter (`territoires-et-ventes-hors-de-france.md`, `prix-et-tva.md`). C4. Réponse d'un professionnel : en attente.
```

### Texte de D10

```markdown
## D10 · Lot acheté sur la marge à un revendeur, de France ou d'un autre pays de l'Union

**Question.** Comment PILIQI sait-il qu'un lot facturé sans TVA par un professionnel se revend sur la marge, en particulier quand le fournisseur est établi dans un autre pays de l'Union ?

**Décision de Claude : la ligne « Lot d'occasion » sans TVA dit pourquoi elle n'en a pas : « Le fournisseur a appliqué le régime de la marge (mention sur sa facture) » ou « Le fournisseur n'est pas redevable de la TVA » ; d'un fournisseur d'un autre pays de l'Union sans la mention de la marge, le lot est une acquisition intracommunautaire, autoliquidée, et ses objets se revendent au régime général.**

**Pourquoi**

- Les biens achetés à un assujetti-revendeur identifié dans un autre État membre qui a appliqué la marge sont taxés dans cet État ; leur transport en France « ne donne[nt] pas lieu à des acquisitions intracommunautaires soumises à la taxe » ; sans preuve de ce régime, le revendeur français « sera présumé avoir effectué une acquisition intracommunautaire » (BOI-TVA-SECT-90-60, § 20, 50 et 60, lecture résumée).
- La facture du revendeur porte la référence à la disposition qui fonde la marge, ou une mention non équivoque (§ 40) ; en France, « Régime particulier – Biens d'occasion » (annexe II au CGI, art. 242 nonies A, I, 16°, cité par cahier/4 · S10).
- La téléphonie reconditionnée achète souvent ainsi.

**Ce que PILIQI fait**

1. La ligne « Lot d'occasion » sans TVA demande son motif, obligatoire à la validation : « Régime de la marge du fournisseur » ou « Fournisseur non redevable de la TVA ».
2. « Régime de la marge du fournisseur » demande la case « La facture porte la mention du régime de la marge » ; décochée, la validation est refusée : « Sans la mention du régime de la marge sur sa facture, ce lot n'ouvre pas la marge : demandez une facture rectifiée au fournisseur. »
3. Un fournisseur établi dans un autre pays de l'Union sans ce motif : la facture suit les achats hors de France (`achats-et-stock.md`), TVA autoliquidée, objets au régime général.
4. Le motif et la case s'impriment sur la fiche de la facture et se transmettent au cabinet avec la pièce.

**Sources**

- BOFiP, BOI-TVA-SECT-90-60 (version du 14/05/2025), § 20 à 70 : lus le 12/12/2026 par la lecture automatique résumée.

**Questions au professionnel**

- Un fournisseur d'un autre pays de l'Union en franchise de son pays ouvre-t-il la marge en France ?

**État.** Décision prise le 12/12/2026 (étude de complétude de la partie 12). Règles à compléter (`achats-et-stock.md`, « Le lot d'un professionnel »). Réponse d'un professionnel : en attente.
```

### Texte de D11

```markdown
## D11 · Chiffre d'affaires et comptes d'une ligne sur la marge

**Question.** Quel montant d'une ligne sur la marge est son chiffre d'affaires, pour les totaux, le tableau de bord, la comptabilité et les seuils ?

**Décision de Claude : le chiffre d'affaires hors taxe d'une ligne sur la marge est son TTC moins la TVA de sa marge, soit le HT de sa marge plus sa part hors marge ; il se garde sur la ligne et sert aux totaux, à la marge brute, au compte de produit et, sous réserve du professionnel, aux seuils.**

**Pourquoi**

- La ligne garde sa marge, sa TVA, son HT et sa part hors marge (`prix-et-tva.md`) ; la CA3 met le HT de la marge en A1 et la part hors marge en E2 (`charges-et-tva.md`) : leur somme est le TTC moins la TVA de la marge.
- La liste des produits calcule déjà la marge HT d'un objet sur la marge depuis « prix de vente TTC moins prix d'achat, moins la TVA de cette marge » (`catalogue.md`).
- M11.31 de l'étude de la partie 11 compte un HT et un coût de sortie par jour : pour une ligne sur la marge, le HT de la marge seul retirerait deux fois le prix d'achat.

**Ce que PILIQI fait**

1. Chaque ligne sur la marge garde `ca_ht` = TTC − TVA de la marge, en centimes, à son enregistrement ; un avoir le rend à l'identique.
2. Les totaux des ventes (M11.31, M11.32) comptent `ca_ht` comme le HT d'une ligne au régime général ; la marge brute est `ca_ht` moins le prix d'achat de l'objet, négative quand la marge l'est.
3. En comptabilité (étude de la partie 11, D2) : le chiffre d'affaires au compte de ventes de marchandises, la TVA de la marge à la TVA collectée ; le rachat au compte d'achats de marchandises, sans TVA.
4. Les cumuls de la franchise en base et le seuil du rythme de la CA3 comptent `ca_ht`, jusqu'à la réponse du professionnel.
5. Une ligne sur la marge n'entre jamais dans le cumul des ventes à distance (D9).

**Sources**

- Règles citées, relues le 12/12/2026. BOI-TVA-DECLA-40-10-10 (seuils de la franchise) : non lu.

**Questions au professionnel**

- Pour les seuils de la franchise en base (CIBS L. 233-9) et du rythme de la CA3, le chiffre d'affaires d'un assujetti-revendeur se compte-t-il sur le prix de vente hors TVA de la marge, ou sur la marge seule ?

**État.** Décision prise le 12/12/2026 (étude de complétude de la partie 12). Règles à compléter (`prix-et-tva.md`, `tableau-de-bord.md`, `comptabilite.md`). Réponse d'un professionnel : en attente.
```

### Texte de D12

```markdown
## D12 · Copie privée d'un objet d'occasion

**Question.** La fiche et la vente d'un objet d'occasion portent-elles la rémunération pour copie privée, et comment sur une ligne sur la marge ?

**Décision de Claude : la fiche d'un objet d'occasion porte, comme tout produit, « Copie privée (TTC, comprise dans le prix) », vide par défaut, jamais proposée d'office ; sur une ligne sur la marge, ce montant reste dans le TTC, donc dans la marge, sans HT ni taux propres ; PILIQI ne dit pas qui en est redevable.**

**Pourquoi**

- Un téléphone ou une tablette reconditionnés, « appareil d'occasion au sens de l'article L. 321-1 du code de commerce qui fait l'objet d'une mise en circulation après avoir subi des tests », ont leur barème : de 0,30 € (jusqu'à 135 Mo) à 8,40 € (au-delà de 64 Go) pour un téléphone, contre 0,50 € à 14,00 € neuf (décision n° 22 du 01/06/2021, art. 2 et 3, en vigueur le premier jour du mois suivant sa publication).
- La rémunération est due par le fabricant, l'importateur ou l'acquéreur intracommunautaire, lors de la mise en circulation en France (CPI, L. 311-4, lu en résumé) ; savoir si un revendeur qui rachète en France est l'un d'eux dépasse PILIQI.
- La règle met la copie privée « dans le TTC et le HT de la ligne, au taux du produit » (`prix-et-tva.md`) ; une ligne sur la marge n'a ni HT ni taux affichés, et sa TVA se calcule sur sa marge.

**Ce que PILIQI fait**

1. La fiche d'un objet d'occasion porte « Copie privée (TTC, comprise dans le prix) » ; jamais d'éco-contribution (règle).
2. Sa bulle : « Le barème des téléphones et tablettes reconditionnés est plus bas que celui des appareils neufs. Votre fournisseur ou votre comptable vous dit si vous la devez. »
3. Sur une ligne sur la marge, le montant reste dans le TTC, entre dans la marge, et s'imprime « dont copie privée : 1 × 6,00 € = 6,00 € » (`documents-de-vente.md`), sans HT ni taux ; une remise ne le réduit pas (règle).
4. La facture d'un client professionnel porte au pied le total de la copie privée et les mentions de la règle.

**Sources**

- Décision n° 22 du 01/06/2021 de la commission prévue à l'article L. 311-5 du code de la propriété intellectuelle, Journal officiel n° 130 du 06/06/2021 (texte 17) : lue en entier le 12/12/2026 (PDF converti en texte).
- CPI, L. 311-4 et L. 311-8 : lus en résumé (recherche) le 12/12/2026.

**Questions au professionnel**

- La décision n° 22 est-elle toujours le barème en vigueur, et le recours formé contre elle a-t-il abouti ?
- Le revendeur qui rachète un téléphone en France, le teste et le remet en vente, est-il redevable ?

**État.** Décision prise le 12/12/2026 (étude de complétude de la partie 12). Règles à compléter (`prix-et-tva.md`, `catalogue.md`). Réponse d'un professionnel : en attente.
```

### Texte de D13

```markdown
## D13 · Dépôt-vente : contrat, vente, règlement du déposant, restitution

**Question.** Comment un dépôt se reçoit, se vend, se règle et se rend ?

**Décision de Claude : le dépôt s'inscrit au livre comme un rachat de nature « Dépôt », avec son estimation, et un contrat de dépôt signé ; à la vente, PILIQI crée la facture d'achat « Créée par le dépôt-vente » de la somme nette due, pièce de la marge ; le règlement du déposant et la restitution de l'invendu sont des gestes de la ligne du dépôt, chacun enregistré en ajout seul.**

**Pourquoi**

- Le registre inscrit la personne qui a « remis en dépôt en vue de la vente », avec une estimation de la valeur vénale (code pénal, R. 321-3, 1° ; R. 321-5, 1°).
- L'intermédiaire qui agit en son nom est « réputé avoir personnellement acquis et livré les biens » ; sa marge est la différence entre le montant facturé à l'acheteur et le montant versé au commettant (BOI-TVA-SECT-90-20-20, § 20 et 200, lecture résumée) ; le prix d'achat doit être justifié (§ 140).
- Les règles posent la vente au nom de l'établissement sur la marge, la somme nette due connue à la vente, l'objet hors de la valeur du stock, le document de restitution et le plafond des espèces du règlement ; elles ne disent ni le contrat, ni la pièce d'achat, ni le règlement, ni l'invendu.

**Ce que PILIQI fait**

1. « Nouveau rachat », nature « Dépôt » : identité et pièce du déposant (D1, D2), objets, estimation de la valeur vénale (obligatoire), et le contrat :
   1. prix de vente convenu (TTC), que l'établissement peut baisser seulement jusqu'au « prix minimum » convenu, facultatif ;
   2. somme nette due au déposant : un montant, ou une part du prix de vente en pourcentage, calculée une fois à la vente, arrondie au centime le plus proche ;
   3. durée, avec sa date de fin ;
   4. ce qui se passe à la fin : « Rendre l'objet » (par défaut), « Baisser le prix de [x] % », ou « L'objet revient à l'établissement » (acquisition gratuite, D3, avec son estimation) ;
   5. le contrat se signe comme le bon de rachat, prérempli, imprimé, joint à la ligne.
2. L'objet devient un produit d'occasion « en dépôt », stock 1, hors de la valeur du stock (règle), prix de vente = prix convenu, sans facture d'achat.
3. À la vente : la somme due se fixe ; PILIQI crée la facture d'achat « Créée par le dépôt-vente », validée, au nom du déposant, sans TVA, de la somme due, qui fait entrer et sortir l'objet du stock au même coût ; la ligne de vente garde `somme_due_deposant` et sa marge (règle).
4. Un avoir sur la vente remet l'objet en dépôt ; si le déposant n'est pas réglé, un avoir fournisseur « Créé par le dépôt-vente » annule la somme due ; s'il l'est, l'objet reste à l'établissement, au coût de la somme réglée.
5. « Régler le déposant », sur la ligne de 078 : montant (la somme due par défaut, jamais plus), mode, date, référence ; c'est le paiement de la facture d'achat du dépôt ; les espèces suivent le plafond du rachat (règle) ; une erreur se contre-passe.
6. « Rendre l'objet » : document de restitution numéroté sans trou par établissement et par année, objets rendus, date, signature du déposant ; mention datée sur la ligne du livre ; sortie du stock de type `restitution_depot`.
7. « Prolonger » : mention datée sur la ligne (nouvelle date, nouveau prix), en ajout seul.
8. À la date de fin, l'« À faire » de l'établissement : « Dépôt n° [numéro d'ordre] arrivé à échéance : rendez l'objet, prolongez le dépôt ou appliquez le contrat. »
9. Comptes : la vente comme toute vente sur la marge (D11) ; la somme due à un compte du déposant jusqu'à son règlement ; les objets en dépôt hors du bilan, suivis par `totaux_depots_jour`.
10. Tout se fait dans l'établissement du dépôt ; chaque geste porte son jeton et s'inscrit au journal d'audit.

**Sources**

- Code pénal, édition du 20/11/2026 : R. 321-3, R. 321-5, lus le 12/12/2026.
- BOFiP, BOI-TVA-SECT-90-20-20 (version du 14/05/2025), § 20, 140 et 200 : lus le 12/12/2026 par la lecture automatique résumée.
- CGI, art. 256 V et 266 : non lus (cités par les règles à travers le CIBS).

**Questions au professionnel**

- Des frais de garde retenus sur la somme due sont-ils une prestation taxable au taux normal, à facturer à part au déposant ?
- L'objet qui revient à l'établissement à la fin du contrat est-il une acquisition gratuite (prix d'achat nul) ?

**État.** Décision prise le 12/12/2026 (étude de complétude de la partie 12). Règles à compléter (`achats-et-stock.md`, `prix-et-tva.md`, `paiements-et-avoirs.md`). Cahier 2 à compléter (M12.44, M12.45). Maquette à compléter (E12.1, E12.4). Réponse d'un professionnel : en attente.
```

### Texte de D14

```markdown
## D14 · Globalisation de la marge : période, stock, sortie

**Question.** Comment se fait le relevé de la marge globale décidé par la règle ?

**Décision de Claude : la période du relevé est celle de la CA3 de la société ; le relevé compte, par taux, les ventes sur la marge de tous les établissements de la société situés dans un territoire de la TVA, les prix d'achat des objets entrés dans la période et l'excédent reporté ; le relevé de décembre régularise le stock du 31 décembre ; l'entrée et la sortie se font par un réglage daté, au premier jour d'une période ; le calcul du stock et la sortie se relisent au lot qui les code.**

**Pourquoi**

- « Le système de la globalisation est purement facultatif ; il s'exerce sans option préalable » ; la période est mensuelle au réel normal, trimestrielle quand la taxe annuelle est inférieure à 4 000 € ; l'excédent d'achats « est ajouté aux achats du mois suivant » ; la régularisation annuelle tient compte de « la valeur du stock existant au 31 décembre » ; les opérations se suivent « distinctement, et par taux d'imposition » (BOI-TVA-SECT-90-20-20, § 240 à 340 et 370, lecture résumée). La lecture résumée ne rapporte ni limite de prix des objets, ni règle de sortie : le lot relit ces paragraphes en entier.
- La règle (`prix-et-tva.md`) pose le relevé numéroté, le calcul une fois par taux et l'excédent reporté.

**Ce que PILIQI fait**

1. Le réglage « Globalisation de la marge » est dans les réglages fiscaux de la société, daté, en ajout seul, au premier jour d'une période de la CA3, par le propriétaire ou l'administrateur qui modifie les réglages fiscaux, au journal d'audit.
2. Le relevé de chaque période se calcule une fois, quand la période finit, sur 079 : par taux, ventes TTC sur la marge, prix d'achat des objets entrés sur la marge dans la période (`totaux_achats_jour`, M12.49), excédent reporté, base, TVA ; numéroté pour la société ; jamais modifié.
3. Le relevé de décembre ajoute la régularisation du stock ; son calcul se relit au lot.
4. Les lignes vendues sous la globalisation n'ont ni marge ni TVA propres (règle) ; leur e-reporting en TMA1 se relit dans les spécifications externes au lot qui le code.
5. La CA3 de la période reprend le relevé (A1, ligne du taux, E2).
6. Le relevé ne se voit que par qui voit la TVA de la société.

**Sources**

- BOFiP, BOI-TVA-SECT-90-20-20 (version du 14/05/2025), § 240 à 370 : lus le 12/12/2026 par la lecture automatique résumée.

**Questions au professionnel**

- La globalisation peut-elle se limiter à certains objets, ou vaut-elle pour tous les objets sur la marge de la société ?
- Comment se calcule la régularisation du stock au 31 décembre, et à la sortie de la globalisation ?
- Comment la marge globale se transmet-elle par jour dans l'e-reporting ?

**État.** Décision prise le 12/12/2026 (étude de complétude de la partie 12), à relire au lot qui la code. Règles à compléter (`prix-et-tva.md`). Réponse d'un professionnel : en attente.
```

### Texte de D15

```markdown
## D15 · Limites connues d'un établissement « Objets d'occasion »

**Question.** Que PILIQI ne fait-il pas pour un revendeur d'objets d'occasion, et comment le dit-il ?

**Décision de Claude : à la case « Objets d'occasion » et dans l'aide du livre, PILIQI dit ses limites : registre des métaux précieux, or d'investissement et revente d'or à un affineur, lutte contre le blanchiment, véhicules d'occasion, armes, registre d'une manifestation, fichier des appareils volés, certificat d'une œuvre d'art.**

**Pourquoi**

- Les obligations de l'organisateur d'une manifestation (registre des vendeurs, dépôt en mairie) sont propres à lui (code pénal, 321-7, al. 2 ; R. 321-9 à R. 321-12).
- Qui détient des ouvrages en métaux précieux tient le registre de l'article 537 du CGI (douane, lue en résumé).
- Les négociants d'antiquités et d'œuvres d'art sont soumis à la lutte contre le blanchiment pour une transaction, ou une série liée, de 10 000 € et plus : classification des risques, procédures, connaissance du client, déclaration de soupçon (douane, fiche « Marchands d'art et d'antiquités », publiée le 17/06/2025, lue en résumé ; CMF, L. 561-2, non lu mot pour mot).
- Aucun fichier des IMEI volés n'est ouvert au public.

**Ce que PILIQI fait**

1. La liste s'affiche à la case « Objets d'occasion » (limites connues, `societe-et-etablissements.md`) et dans l'aide du livre :
   - le registre des métaux précieux (CGI, art. 537) et les déclarations au bureau de garantie ;
   - l'or d'investissement, et la revente d'or « matière » à un affineur ;
   - la vigilance contre le blanchiment (identification renforcée, déclaration de soupçon, gel des avoirs) : PILIQI garde l'identité relevée au livre et les documents, sans rien évaluer ni déclarer ;
   - les véhicules d'occasion (certificat de cession, immatriculation, règles propres des moyens de transport) ;
   - les armes et munitions ;
   - le registre de l'organisateur d'une manifestation ;
   - la vérification d'un IMEI déclaré volé ;
   - le certificat qu'un acheteur d'une œuvre d'art ou d'un objet de collection peut demander.
2. Une vente de 10 000 € et plus d'un établissement « Objets d'occasion » fait dire, sans bloquer : « Vente de 10 000 € ou plus : vos obligations contre le blanchiment s'appliquent (code monétaire et financier, L. 561-2). »

**Sources**

- Code pénal, édition du 20/11/2026 : 321-7, R. 321-9 à R. 321-12, lus le 12/12/2026.
- Douane, « Tenir un livre de police » et « Marchands d'art et d'antiquités » (17/06/2025) : lues en résumé le 12/12/2026.
- CMF, L. 561-2 ; CGI, art. 537 ; décret n° 81-255 du 03/03/1981 : non lus.

**Questions au professionnel**

- Le seuil de 10 000 € vaut-il pour tous les revendeurs d'occasion, ou seulement pour l'art, les antiquités et les biens précieux ?

**État.** Décision prise le 12/12/2026 (étude de complétude de la partie 12). Règles à compléter (`societe-et-etablissements.md`, « Limites connues »). Réponse d'un professionnel : en attente.
```

### Complément de cahier/4 · S10 (à ajouter à l'entrée existante)

- **Ce que PILIQI fait, nouveaux points :**
  - « 11. Une ligne sur la marge ne prend jamais la nature « Vente à distance dans l'Union » ni « Livraison intracommunautaire » ; elle reste une vente en France sur sa marge, hors du cumul des ventes à distance ; exportée, elle suit l'export ; la détaxe ne s'y propose pas (D9). »
  - « 12. Son chiffre d'affaires est son TTC moins la TVA de sa marge, gardé sur la ligne (D11). »
  - « 13. La copie privée d'un objet reste dans le TTC, donc dans la marge (D12). »
- **Ce sur quoi repose la décision, à compléter par :** « BOI-TVA-SECT-90-60 (version du 14/05/2025), § 10 à 70, et BOI-TVA-SECT-90-10 (version du 20/03/2024), § 15 à 95, lus le 12/12/2026 par la lecture automatique résumée. »
- **État, à compléter par :** « Complétée le 12/12/2026 (étude de complétude de la partie 12). »

### Complément de cahier/4 · S21 (à ajouter à l'entrée existante)

- **Ce que PILIQI fait, nouveaux points :** « Une personne morale s'inscrit avec son représentant et la pièce de celui-ci ; un entrepreneur individuel avec sa propre pièce ; sans elle, le rachat est refusé, même avec la facture (D1). Un mineur non émancipé ne vend qu'avec le consentement exprès de son parent ou de son tuteur, identifié (D2). »
- **Ce sur quoi repose la décision, à compléter par :** « Code pénal, R. 321-3, 2°, et R. 635-4, relus le 12/12/2026 (édition du 20/11/2026). »
- **État, à compléter par :** « Complétée le 12/12/2026 (étude de complétude de la partie 12). La maquette garde la copie de la pièce et le complément d'une pièce oubliée (F12.2, F12.3). »

### Complément de cahier/4 · S22 (à ajouter à l'entrée existante)

- **Ce sur quoi repose la décision, à compléter par :** « R. 321-6-1 dit, mot pour mot : « La durée de conservation des données est de dix ans à compter de leur enregistrement dans le traitement » (édition du 20/11/2026, relue le 12/12/2026). Pour un traitement de données personnelles, une durée fixée par décret peut se lire comme la durée au-delà de laquelle les données s'effacent (RGPD, art. 5, 1, e) ; le point de départ choisi la dépasse au plus d'un exercice. »
- **Questions au professionnel, nouvelle question :** « R. 321-6-1 fixe-t-il un minimum, ou une durée au-delà de laquelle l'identité doit s'effacer, le bon signé restant pièce comptable de la facture d'achat ? »
- **État, à compléter par :** « Complétée le 12/12/2026 (étude de complétude de la partie 12). La maquette dit « dix ans après son inscription » (F12.8). »

### Complément de cahier/4 · S23 (à ajouter à l'entrée existante)

- **Ce que PILIQI fait, nouveau point :** « Le dépôt se reçoit par « Nouveau rachat », nature « Dépôt », avec son estimation et son contrat ; sa vente crée la facture d'achat « Créée par le dépôt-vente » de la somme due ; le règlement du déposant, la prolongation et la restitution sont des gestes de la ligne du dépôt (D13). »
- **État, à compléter par :** « Complétée le 12/12/2026 (étude de complétude de la partie 12). 078 et 081 vendent encore à la commission (F12.12, F10.11 de l'étude de la partie 10). »

### Complément de cahier/4 · S25 (à ajouter à l'entrée existante)

- **Ce que PILIQI fait, nouveaux points :** « La reprise sur une vente n'est pas un paiement en espèces ; le plafond s'apprécie sur le prix du rachat, reprise comprise (D3). Un objet « Achat pour la matière » fait disparaître les espèces du rachat entier ; le chèque se dit « Chèque barré » (D7). »
- **État, à compléter par :** « Complétée le 12/12/2026 (étude de complétude de la partie 12). La maquette ne cumule pas les inscriptions d'un lot (F12.5). »

### Complément de cahier/4 · D10 (à ajouter à l'entrée existante)

- **Ce que PILIQI fait, nouveau point :** « Une ligne sur la marge n'est jamais une vente à distance et n'entre pas dans le cumul (D9). »
- **État, à compléter par :** « Complétée le 12/12/2026 (étude de complétude de la partie 12). »

### Complément de cahier/4 · R56 (à ajouter à l'entrée existante)

- **Ce que PILIQI fait, nouveau point :** « Sur une ligne sur la marge, la copie privée reste dans le TTC et dans la marge, sans HT ni taux propres ; la fiche d'un objet d'occasion la porte, vide par défaut (D12). »
- **Ce sur quoi repose la décision, à compléter par :** « Décision n° 22 du 01/06/2021 de la commission de la copie privée (JO n° 130 du 06/06/2021), lue en entier le 12/12/2026. »
- **État, à compléter par :** « Complétée le 12/12/2026 (étude de complétude de la partie 12). »

### Lignes du tableau récapitulatif

```markdown
| D1 | Personne morale, entrepreneur individuel, mesure de protection | Qualité de la personne qui vend ; représentant et sa pièce obligatoires ; identité de l'entrepreneur individuel ; mesure de protection facultative | `achats-et-stock.md` | Décision prise le 12/12/2026 ; C1 ; réponse en attente |
| D2 | Vendeur mineur | Case obligatoire ; consentement exprès identifié ; refus sinon | `achats-et-stock.md` | Décision prise le 12/12/2026 ; réponse en attente |
| D3 | Échange, reprise, don | Nature de l'opération ; estimation hors achat ; mode « Reprise » qui règle la vente | `achats-et-stock.md`, `paiements-et-avoirs.md`, `caisse-et-clotures.md` | Décision prise le 12/12/2026 ; réponse en attente |
| D4 | Numéro d'ordre apparent | Étiquette imprimée dans le navigateur, sans donnée personnelle | `achats-et-stock.md` | Décision prise le 12/12/2026 ; sans question de droit |
| D5 | Registre tenu dans PILIQI | Empreintes chaînées vérifiées à la présentation ; consultations journalisées, gardées un an | `achats-et-stock.md`, `caisse-et-clotures.md`, `emails-audit-fichiers.md` | Décision prise le 12/12/2026 ; arrêté du 15/05/2020 à lire ; réponse en attente |
| D6 | Déménagement | « À faire » de la déclaration de R. 321-2 ; récépissé ; rappel à l'ouverture d'un autre livre | `achats-et-stock.md`, `societe-et-etablissements.md` | Décision prise le 12/12/2026 ; réponse en attente |
| D7 | Achat pour la matière | Matière, poids, titre ; jamais d'espèces ; régime général ; liste annuelle des achats de métaux | `achats-et-stock.md`, `prix-et-tva.md` | Décision prise le 12/12/2026 ; réponse en attente |
| D8 | Bien rénové, bien neuf | Case « Rénové ou transformé » ; avertissement sur « Neuf, jamais utilisé » | `achats-et-stock.md`, `prix-et-tva.md` | Décision prise le 12/12/2026 ; réponse en attente |
| D9 | Vente hors de France sur la marge | Ni vente à distance ni livraison intracommunautaire ; hors cumul et hors OSS ; export possible ; pas de détaxe | `territoires-et-ventes-hors-de-france.md`, `prix-et-tva.md` | Décision prise le 12/12/2026 ; C4 ; réponse en attente |
| D10 | Lot sur la marge d'un revendeur | Motif de l'absence de TVA ; mention de la marge exigée ; sinon acquisition intracommunautaire | `achats-et-stock.md` | Décision prise le 12/12/2026 ; réponse en attente |
| D11 | Chiffre d'affaires d'une ligne sur la marge | TTC moins la TVA de la marge, gardé ; totaux, marge brute, comptes, seuils | `prix-et-tva.md`, `tableau-de-bord.md`, `comptabilite.md` | Décision prise le 12/12/2026 ; seuils posés au professionnel |
| D12 | Copie privée d'un objet d'occasion | Champ permis, vide ; dans le TTC et la marge ; redevable non dit | `prix-et-tva.md`, `catalogue.md` | Décision prise le 12/12/2026 ; réponse en attente |
| D13 | Dépôt-vente | Contrat ; facture d'achat de la somme due à la vente ; règlement ; restitution ; prolongation ; échéance | `achats-et-stock.md`, `prix-et-tva.md`, `paiements-et-avoirs.md` | Décision prise le 12/12/2026 ; réponse en attente |
| D14 | Globalisation | Période de la CA3 ; relevé par taux ; stock au 31 décembre et sortie à relire | `prix-et-tva.md` | Décision prise le 12/12/2026 ; à relire au lot ; réponse en attente |
| D15 | Limites connues de l'occasion | Métaux précieux, or, blanchiment, véhicules, armes, manifestation, IMEI volés, certificat d'art ; avertissement à 10 000 € | `societe-et-etablissements.md` | Décision prise le 12/12/2026 ; réponse en attente |
```

## 5. Questions pour l'éditeur

Deux choix de produit restent ; l'option a est mon choix par défaut.

### Q12.1 · L'objet de faible valeur se regroupe-t-il ?

**Écran changé.** « Nouveau rachat » de 021 et 039 ; registre (076, 109) ; étiquettes (D4).

**Le contexte.**

- Les objets d'une valeur unitaire d'au plus 60 € (arrêté du 29/12/1988, montant lu dans la page de la DGE), sans intérêt artistique ou historique, « peuvent être regroupés et faire l'objet d'une mention et d'une description communes », avec un numéro d'ordre commun (code pénal, R. 321-3, dernier alinéa ; R. 321-4) [S1] [S2] : c'est une faculté, pas une obligation.
- La règle veut un rachat en lot de vingt objets au plus, chacun sur sa ligne avec son numéro, chacun un produit à stock 0 ou 1 (`achats-et-stock.md`).
- Un brocanteur qui achète un carton de deux cents livres à 1 € saisit aujourd'hui deux cents lignes en dix inscriptions.

**Les options.**

- **a. Recommandée : garder la règle ; chaque objet a sa ligne et son numéro, et « Inscrire la suite du lot » préremplit la personne qui vend.**
  - Conséquences :
    - le stock, la marge objet par objet, le registre et l'IMEI restent exacts ;
    - un lot de plus de vingt objets s'inscrit en plusieurs fois, la personne, sa pièce et le mode de règlement préremplis, le plafond des espèces cumulé (S25) ;
    - une étiquette par objet ;
    - le brocanteur saisit plus, mais une seule description peut se recopier sur toutes les lignes.
- **b. Un « lot de faible valeur » : une ligne, un numéro commun, une description commune, un nombre d'objets, la case « Chaque objet vaut 60 € ou moins et n'a pas d'intérêt artistique ou historique ».**
  - Conséquences :
    - un seul produit d'occasion à quantité, ce qui change la règle du stock 0 ou 1 et du produit unique ;
    - le prix d'achat de chaque objet vendu est la part égale du prix du lot (plus fort reste), base de sa marge ;
    - une étiquette commune, sur l'objet ou le bac ;
    - un lot de plus, des tests de plus (quantité, marge par unité, avoir partiel).
- **c. Le regroupement à l'inscription seulement : un numéro commun et une description commune, chaque objet restant un produit à stock 1, avec un sous-numéro (« 2027-0412-1 », « 2027-0412-2 »).**
  - Conséquences : le stock 0 ou 1 reste ; les produits se multiplient ; la limite de vingt objets se lève pour ces seuls lots ; le sous-numéro s'imprime sur l'étiquette.

### Q12.2 · Qui voit l'identité des personnes qui vendent ?

**Écran changé.** 021, 039, 077, fiche d'un rachat, présentation du livre, bon de rachat.

**Le contexte.**

- La maquette montre à tout compte qui inscrit, vendeur autorisé compris, le nom, le domicile et la pièce de toutes les personnes qui ont vendu à l'établissement (image 039) ; ses textes disent « visibles par la société et son cabinet ».
- `comptes-et-equipe.md` fait lire au responsable et aux vendeurs le récépissé et l'ancien livre papier ; aucune règle ne dit qui lit les lignes ; `cabinets.md` exclut le cabinet.
- Refuser « de présenter ce registre à l'autorité compétente » est puni de six mois d'emprisonnement et de 30 000 € d'amende (code pénal, 321-8) [S1] ; la présentation est dessinée (`cahier/1`, § 4.7 ; `presentations_livre`) : la personne seule dans l'établissement doit pouvoir la faire.
- Le RGPD veut que chacun ne voie que ce dont il a besoin (art. 5, 1, c).

**Les options.**

- **a. Recommandée : le livre entier, avec les identités, au propriétaire, aux administrateurs des établissements de leur portée et au responsable de l'établissement ; le vendeur autorisé voit les lignes sans l'identité, sauf celles qu'il a inscrites le jour même ; tout compte qui a la case peut « Présenter le livre ».**
  - Conséquences :
    - le vendeur imprime le bon et les étiquettes de ses inscriptions du jour, et voit les objets, les numéros et les prix des autres lignes, la personne qui vend dite seulement « Particulier » ou par sa dénomination ;
    - la présentation montre tout, s'inscrit au journal des consultations (D5) et au journal d'audit ;
    - 077, dans l'espace de la société, pour le propriétaire et les administrateurs de la portée seulement ;
    - jamais l'observateur, jamais le cabinet.
- **b. Tout compte qui a la case voit tout le livre de son établissement (maquette actuelle).**
  - Conséquences : rien à changer à l'écran ; chaque vendeur autorisé lit dix ans d'identités et d'adresses ; chaque lecture se journalise (D5).
- **c. Seuls le propriétaire et le responsable voient le livre ; le vendeur autorisé inscrit sans rien relire.**
  - Conséquences : un vendeur seul ne peut pas présenter le livre aux autorités ; le bon s'imprime à l'inscription seulement.

## 6. Écrans nouveaux à dessiner, analyse des écrans existants et défauts à proposer

Les écrans existants se gardent exactement tels quels et se complètent seulement (précision de l'éditeur du 12/12/2026) ; un complément prend l'aspect de l'écran qui l'accueille : même en-tête, mêmes puces, mêmes boutons, même fenêtre que « Nouveau rachat » et la fiche d'un rachat.

Accès commun :

- Le livre, ses rachats, ses dépôts et ses objets appartiennent à un établissement « Objets d'occasion » ; aucun de ces écrans ne se montre pour un établissement, ni dans le menu d'une société, qui n'a pas coché cette activité (`ecrans.md`, `societe-et-etablissements.md`).
- Dans l'espace de la société, « Stock et occasions » se lit par le propriétaire et les administrateurs, pour les établissements de leur portée (Q12.2 a) ; « TVA sur marge », par qui voit la TVA de la société (`charges-et-tva.md`) ; jamais par un responsable, un vendeur, un observateur ni un compte d'un cabinet.
- Une société suspendue, résiliée, révoquée ou close, un établissement fermé ou cédé, un livre clos : lecture et présentation du livre seulement.
- Aucun écran ne désigne une ligne par son `id`, seulement par son uuid ou son numéro d'ordre ; le mot « établissement » est le seul employé.

### Écrans nouveaux : aucun

Chaque besoin de la partie se loge dans un écran existant, comme un complément :

| Besoin | Écran existant qui l'accueille | Pourquoi ce n'est pas un écran nouveau |
|---|---|---|
| Recevoir un dépôt, avec son contrat (D13) | 021, 039 : « Nouveau rachat », nature « Dépôt » | La règle inscrit le dépôt au livre « comme un rachat » : mêmes champs d'identité, de pièce et d'objets, plus ceux du contrat. |
| Régler le déposant, prolonger, rendre l'invendu, imprimer le contrat et la restitution (D13) | 078 : gestes de chaque ligne, fenêtre de règlement | 078 liste déjà les dépôts, la part du déposant et l'état de chacun ; il lui manque seulement les gestes. |
| Reprise sur une vente (D3) | 021, 039 : « Nouveau rachat », nature « Reprise » ; caisse et facture : mode « Reprise » | La reprise est un rachat et un paiement, deux écrans qui existent. |
| Relevé de la marge globale, réglage de la globalisation (D14) | 079 ; réglages fiscaux de la société | 079 montre déjà la TVA de la marge par période, dans l'espace de la société, à qui voit la TVA. |
| Étiquette du numéro d'ordre (D4) | 021, 039 : fin de l'inscription, chaque ligne ; fiche de l'objet | Une impression depuis la ligne, comme le bon de rachat. |
| Journal des consultations (D5) | 021, 039 : bouton « Consultations du livre », fenêtre de liste | Une liste de quelques colonnes, lue depuis l'en-tête du livre. |
| Déclaration d'un déménagement (D6) | En-tête du livre (`faitsDuLivre`) ; « À faire » de la société | L'en-tête montre déjà la déclaration préalable et l'ancien livre papier. |
| Achats de métaux de l'année (D7) | 021, 039 : bouton « Télécharger » | Un fichier, pas une page. |
| Rénové, copie privée, mention de protection (D1, D8, D12) | Fiche du produit (`sectionObjet`) | La fiche de l'objet existe et porte déjà son régime. |
| Motif de l'absence de TVA d'un lot (D10) | Facture d'achat (`blocLotAchat`, partie 5) | La ligne « Lot d'occasion » existe. |
| Limites connues (D15) | Case « Objets d'occasion » à la création de l'établissement ; aide du livre | Les limites connues ont déjà leur place (`societe-et-etablissements.md`). |

### Analyse des écrans existants (6 entrées pour 7 écrans : images 021, 039, 076, 077, 078, 079 et 109 vues)

Chaque entrée décrit l'écran tel que son code le montre, puis ne liste que ce qui lui manque.

**E12.1 · 021 et 039 « Livre de police » d'un établissement (et 019)**

- **Route et partie.** `{"v":"m","g":"MTR","t":"police"}` (H. Perrin, responsable, Montreuil), `{"v":"m","g":"VIN","t":"police"}` (T. Girard, vendeur autorisé, Vincennes), `{"v":"m","g":"LYN","t":"police"}` (019 de la liste de l'`ECRANS.md` actuel, § 2 de `PARTIES-ET-ECRANS.md`) ; partie 12 ; images 021 et 039 vues ; code `lpView` (app-livre.js), ouvert dans le panneau par « Occasions › Livre de police » (`livreAuEtablissement`).
- **Ce qu'il est.**
  - En-tête « Livre de police · [établissement] » et trois faits (`faitsDuLivre`) : « Tenu dans PILIQI » depuis sa date d'ouverture, « Déclaration préalable » (numéro, préfecture, date, fichier), « Ancien livre papier » (date de clôture, lieu de rangement) ; boutons « Nouveau rachat », « Présenter le livre », « Clore » (propriétaire).
  - Une alerte rouge « [N] rachats sans pièce d'identité » quand une ligne n'en a pas ; les cases des vendeurs autorisés, pour qui ouvre les livres.
  - Filtres par qualité (Tous, Particuliers, Professionnels) et par état (À contrôler, Pièce manquante, Bon manquant, Hors service, Sans numéro), recherche.
  - Tableau : N° d'ordre, Date, Objet (IMEI ou numéro de série, état, puces « Hors service », « Sans numéro »), Prix, Paiement et bon (« Bon manquant » avec « Joindre »), Vendeur (nom, domicile), Pièce ou facture, Contrôle, Fiche ; bloc repliable « Qui fait quoi, selon la loi ».
  - « Nouveau rachat » : particulier ou professionnel ; nom, prénoms, domicile ; pièce (carte nationale d'identité, passeport, titre de séjour, permis de conduire ; numéro, date, autorité) et copie facultative ; objets un par ligne, vingt au plus, chacun avec IMEI ou numéro de série, part du prix, état (cases générales et défauts), dix photos au plus ; provenance déclarée ; prix et mode (virement, chèque, « Espèces (1 000 € au plus) ») ; case « Le vendeur a signé le bon de rachat » et son fichier ; pour un professionnel, choix de la facture d'achat validée qui a un lot à inscrire et « Représentant présent ».
  - Fiche d'un rachat (`ficheRachat`), bon imprimé (`bonHtml`), présentation (`presenterLeLivre`).
- **Verdict.** Incomplet ; se garde tel quel et se complète.
- **Ce qui manque.**
  - « Nouveau rachat » :
    - qualité « Particulier », « Entrepreneur individuel » ou « Société, association ou autre personne morale », le représentant et sa pièce obligatoires pour une personne morale (D1) ;
    - case « La personne qui vend est majeure, ou mineure émancipée » et le consentement (D2) ;
    - nature de l'opération (« Achat », « Reprise sur une vente », « Échange », « Don », « Dépôt ») et l'estimation hors achat (D3) ; pour un dépôt, les champs du contrat (D13) ;
    - sous « Plus d'informations », la mesure de protection (D1) ;
    - par objet, « Achat pour la matière » (matière, poids, titre ; D7) et le prix de revente prévu, qui fait proposer le partage (F12.6, M12.27) ;
    - modes « Virement », « Chèque barré », « Espèces (1 000 € au plus, inscriptions du lot comprises) », « Reprise » (D3, S25) ; aucune copie de la pièce (F12.3).
  - Fin de l'inscription : « Imprimer les étiquettes » (D4) ; « Inscrire la suite du lot » (Q12.1 a).
  - Chaque ligne : « Étiquette » ; « Ajouter une mention » avec la nature « Correction du prix » ou « Correction de l'objet », qui crée la pièce de correction (S47, M12.29) ; pour un dépôt, le lien vers sa ligne de 078.
  - En-tête : « Consultations du livre » (D5), « Déclaration de déménagement » quand le SIRET a changé (D6), « Télécharger » les achats de métaux de l'année (D7).
  - Présentation : la chaîne des empreintes vérifiée (D5), l'adresse de chaque période (D6).
  - La vue du vendeur autorisé selon Q12.2.
  - États : avant la déclaration préalable (« Saisissez d'abord le récépissé de la déclaration préalable de la société. ») ; livre clos ; établissement fermé ou cédé ; société suspendue (lecture et présentation seulement).
- **Défauts.** F12.1 à F12.8 ; C1, C2 ; « magasin » sur les images (« Responsable du magasin », « Charges du magasin », « Au magasin, coffre » : F3.4).

**E12.2 · 077 « Stock et occasions · Livre de police » (espace de la société)**

- **Route et partie.** `{"v":"fin","t":"stock","x":"lp"}` ; partie 12 (point discuté D10) ; image vue, prise sur le compte de J. Morel (« Pas de livre de police pour », nom vide ; « Ouvrir le livre de ce magasin ») ; code `pgStock` (app-fin3.js), qui appelle `lpView` d'app-livre.js en mode société, un bouton par établissement ; l'ancien `lpView` d'app-fin3.js n'est plus appelé et se retire avec le lot.
- **Ce qu'il est.** Le même livre que 021, précédé du choix de l'établissement, avec « Ouvrir un livre » pour un établissement qui n'en a pas.
- **Verdict.** Incomplet.
- **Ce qui manque.**
  - Les seuls établissements de la portée qui ont coché « Objets d'occasion » ; aucun nom d'un autre établissement.
  - La lecture écrite dans `isolation-et-lectures.md` (M12.52), pour les lecteurs de Q12.2.
  - La déclaration préalable de la société, ses récépissés et leur historique, en tête, une fois pour toute la société.
  - Les gestes d'une ligne (mention, bon, étiquette) restent dans l'établissement : « seul l'établissement du rachat complète sa ligne » (`achats-et-stock.md`) ; 077 mène à la ligne dans son établissement.
- **Défauts.** F12.13, F12.14, F12.15.

**E12.3 · 076 et 109 « Stock et occasions · Registre des objets »**

- **Route et partie.** `{"v":"fin","t":"stock","x":"reg"}` et `{"v":"fin","t":"stock"}` (N. Lebrun, Lebrun Mobile ; S. Haddad, Mobile Express ; L. Fontaine ; J. Masson, Troc Multimédia) ; partie 12 (point discuté D10 de la galerie) ; image 109 vue (bandeau « Écran proposé par le cahier des charges de l'espace cabinet », menu « Magasins », tuiles 18 objets, 23 ventes, TVA 391,34 € ; « iPhone 12 mini » vendu 139 €, TVA 0,00 €), 076 vue sur J. Morel (vide) ; code `regView` (app-fin3.js) ; E5.14 de l'étude de la partie 5 y a déjà demandé la valeur du stock lue dans les totaux.
- **Ce qu'il est.** En tête, « Chaque objet d'occasion, du rachat à la vente : registre, livre de police, dépôt-vente et TVA sur marge. Le cabinet contrôle ces registres chaque mois. » ; onglets « Registre des objets », « Livre de police », « Dépôt-vente » (seulement si la société a des dépôts), « TVA sur marge ». Tuiles « En stock » (valeur au prix d'achat, frais compris), « Vendus en novembre (marge) », « TVA sur marge de novembre » (« Marge TTC × 20/120 »), « En stock depuis plus de 90 jours » (« Dépréciation à étudier ») ; tableau Objet et grade, Origine (« Particulier · livre de police n° … », reconditionneur, fournisseur), Acheté, Établissement, Régime, Statut (atelier, réservé, stock, vendu), Prix de vente, TVA sur marge ; filtres Tous, En stock, Vendus.
- **Verdict.** Incomplet.
- **Ce qui manque.**
  - Le mois choisi, jamais un mois écrit dans le code ; les tuiles lues dans `totaux_stock_jour` et `totaux_ventes_taux_jour` (M12.48, M12.49), la valeur au prix d'achat sans les frais de remise en état ; la TVA de la marge telle qu'enregistrée, par taux.
  - Le numéro d'ordre de chaque objet sur la marge, lot d'un professionnel compris (seuls les objets d'un particulier le montrent), et le lien vers sa ligne du livre dans son établissement.
  - Les gestes « Mettre en atelier », « Réserver », « Remettre en vente », qui changent l'état sans bouger le stock (règle), au journal d'audit.
  - L'état « Prix à fixer » et son filtre ; les objets « En dépôt », hors de la valeur du stock ; le filtre par établissement de la portée.
  - « En stock depuis plus de 90 jours » : une liste bornée, 50 par page, jamais un total relu.
  - Ni les objets « Achat pour la matière » (D7), ni les objets « Rénové ou transformé » (D8), qui ne sont plus des biens d'occasion.
- **Défauts.** F12.10, F12.11, F12.14, F12.15 ; « Magasins » (F3.4).

**E12.4 · 078 « Stock et occasions · Dépôt-vente »**

- **Route et partie.** `{"v":"fin","t":"stock","x":"dep"}` ; partie 12 (point discuté D10 de la galerie) ; image vue, prise sur J. Morel, qui montre en fait l'onglet du registre ; code `depView` (app-fin3.js) ; données `DEPV` (huit dépôts de Troc Multimédia, numérotés DV-2027-…, commission de 30 %) ; l'onglet ne paraît que si la société a des dépôts.
- **Ce qu'il est.** Tuiles « Objets en dépôt », « Vendus en novembre : Commissions », « Dû aux déposants : Compte 467500 au 30/11 » ; tableau N° DV, Déposé le, Objet, Déposant, Prix de vente, Commission et taux, Part du déposant, Statut ; le texte « seule la commission […] est du chiffre d'affaires (TVA de 20 % sur la commission) » ; aucun geste.
- **Verdict.** Incomplet et contraire à la règle sur le régime (F12.12) ; se garde dans son aspect, ses colonnes et ses textes changeant.
- **Ce qui manque.**
  - Le numéro d'ordre du livre à la place du « N° DV » (le dépôt s'inscrit au livre) ; colonnes « Estimation », « Prix convenu », « Somme due », « Fin du dépôt », « Réglé le », à la place de « Commission et taux » ; l'état (« En dépôt », « Vendu, à régler », « Réglé », « Rendu », « À l'établissement »).
  - Les tuiles lues dans `totaux_depots_jour` (M12.50).
  - Les gestes de chaque ligne : « Régler le déposant », « Prolonger », « Rendre l'objet », « Imprimer le contrat », « Imprimer la restitution » (D13) ; « Recevoir un dépôt » mène à « Nouveau rachat », nature « Dépôt », dans l'établissement.
  - Les filtres « Arrivés à échéance » et « Vendus, à régler ».
  - L'onglet présent dès qu'un établissement de la portée a coché « Objets d'occasion », même sans dépôt (liste vide : « Aucun dépôt. Un dépôt se reçoit dans le livre de police de l'établissement. »).
- **Défauts.** F12.12, F12.14, F12.15.

**E12.5 · 079 « Stock et occasions · TVA sur marge »**

- **Route et partie.** `{"v":"fin","t":"stock","x":"marge"}` ; partie 12 (point discuté D10 de la galerie) ; image vue, prise sur J. Morel (vide) ; code `margeView` (app-fin3.js).
- **Ce qu'il est.** L'encadré du contrôle du cabinet « TVA sur marge : registre et caisses » (`controls`, app-fin.js, l. 291) ; le tableau « TVA sur marge par mois » : Mois, Objets vendus, Prix de vente TTC, Prix d'achat (frais compris), Marge TTC, TVA sur marge, Marge HT, et sa ligne de total ; l'exemple « TVA = … × 20/120 », qui envoie le prix d'achat en ligne E2 et la marge HT en ligne A1 et dans la base de la « ligne 08 ».
- **Verdict.** Incomplet.
- **Ce qui manque.**
  - Par mois et par taux, avec le filtre des établissements : TTC des lignes sur la marge, base de la marge, TVA, HT de la marge, part hors marge, objets vendus, avoirs déduits, lus dans `totaux_ventes_taux_jour` (M12.48) ; la somme des TVA enregistrées ligne par ligne, jamais une TVA du total du mois.
  - Les lignes de la CA3 de chaque taux : A1 et la ligne du taux de l'objet pour le HT de la marge (la ligne 08 n'est que celle de 20 % en métropole continentale), E2 pour la part hors marge (`charges-et-tva.md`).
  - Le nombre de lignes vendues avec « TVA sur le prix total ».
  - Sous la globalisation (D14) : le réglage daté et son lien vers les réglages fiscaux, la liste des relevés numérotés, l'excédent reporté, la régularisation de décembre.
  - Lecture : qui voit la TVA de la société seulement.
- **Défauts.** F12.10, F12.14, F12.15.

**E12.6 · L'occasion dans les écrans des autres parties (fiche du produit, facture d'achat, liste des produits, caisse, facture, PDF)**

- **Route et partie.** Fiche du produit (`sectionObjet`, app-occasion.js ; app-etab2.js, l. 248 à 258), facture d'achat (`blocLotAchat`, `sectionLivreDeLAchat`), liste des produits (app-listes.js, l. 296 à 324), caisse et facture (app-vente.js, l. 291 à 395), PDF (app-zip.js, l. 196 à 242), tableau de bord (`occVendus`, `occRendus`, app-etab.js) ; parties 5, 6 et 11 ; lus par leur code. Seul ce que la partie 12 leur impose est listé ici.
- **Verdict.** Incomplet.
- **Ce qui manque.**
  - Fiche de l'objet : numéro d'ordre et lien vers sa ligne, régime, taux du bien neuf, prix d'achat, mentions et pièce de correction, dépôt ; cases « Rénové ou transformé » (D8), « Copie privée » (D12) ; « Étiquette » (D4).
  - Facture d'achat : le motif de l'absence de TVA d'un lot et la case de la mention de la marge (D10).
  - Caisse et facture : la case « TVA sur le prix total » sur une ligne sur la marge (M12.36) ; le mode « Reprise » (D3) ; les natures hors de France refusées sur la marge (D9) ; l'avertissement d'une vente de 10 000 € ou plus (D15).
  - PDF : la rangée « Biens d'occasion (régime de la marge) » avec son seul total, le total HT et le total TVA ne comptant que le régime général (`documents-de-vente.md`).
  - Liste des produits : la marge HT d'un objet sur la marge (`catalogue.md`).
- **Défauts.** F12.9, F12.10.

### Défauts à proposer à l'éditeur

Ce qui est faux sur un écran existant, et non manquant. Chaque correction garde l'aspect de l'écran : seuls le texte, la liste, les données ou le comportement en cause changent. Chacune attend l'accord de l'éditeur. F3.4 de l'étude de la partie 3 (« magasin ») et F10.11 de l'étude de la partie 10 (dépôt-vente de 081) valent aussi ici : repris, non comptés.

| Repère | Écrans | Ce qui est faux | Source | Proposition |
|---|---|---|---|---|
| F12.1 | 021, 039 (`lpView`, `ficheRachat`, `reglesDuLivre`, `lpchk`) | Colonne « Contrôle », puce « À contrôler », filtre « À contrôler », bouton « Marquer contrôlé » pour le cabinet, « Contrôle : À contrôler par le cabinet » sur la fiche, « Le cabinet contrôle le livre et demande les corrections », « La société a été sollicitée ». | `cabinets.md` (le cabinet ne voit pas le livre ; alerte seulement si le bon manque ou si une mention arrive sur une ligne traitée) ; `CONTRADICTIONS.md`, S130 ; cahier/4 · LP1 | Retirer la colonne, la puce, le filtre, le bouton et la phrase ; le bloc dit : « Votre cabinet reçoit chaque rachat comme une pièce d'achat, avec le bon signé, sans le numéro de la pièce ; il ne voit pas le livre. » |
| F12.2 | 021, 039 (`sansPieceLp`, `A.lpid`, `F.lpid`) ; données `LPX` (ligne 2027-147 de Lebrun Mobile) | « [N] rachats sans pièce d'identité […] Ajoutez-la en mention datée » ; filtre « Pièce manquante » ; « Compléter » une pièce oubliée, avec une copie obligatoire et un avis au cabinet ; une ligne des données sans pièce. | `achats-et-stock.md` (« sans pièce d'identité produite, il est refusé : une pièce oubliée ne se complète pas après coup ») ; cahier/4 · S21 | Retirer l'alerte, le filtre et le geste ; la ligne des données porte une pièce. |
| F12.3 | 021, 039 (`champCopiePid`, textes du formulaire, `bonHtml`) | Une copie facultative de la pièce ; « Données personnelles : visibles par la société et son cabinet, conservées dix ans après l'inscription, puis effacées. » ; sur le bon : « Données visibles par la société et son cabinet, conservées dix ans, puis effacées. » | `achats-et-stock.md` (« PILIQI ne demande ni ne garde aucune copie ni photo de la pièce d'identité ») ; `cabinets.md` | Retirer le champ ; le texte dit qui voit selon Q12.2 et la durée de la règle : « Données gardées jusqu'au lendemain du dixième anniversaire de la clôture de l'exercice, puis effacées ; votre cabinet ne les voit pas. » |
| F12.4 | « Nouveau rachat » (`F.lpnew`, `deja = S.lpx[d]`) | L'IMEI se compare à toutes les lignes de la société, objets vendus compris, et le refus cite « déjà inscrit au livre (n° … ) ». | `achats-et-stock.md` (unique parmi les objets encore en stock de l'établissement ; le refus ne cite jamais une ligne d'un autre établissement) ; `CONTRADICTIONS.md`, S152 | Comparer aux seuls objets en stock de l'établissement ; « Cet IMEI est déjà celui d'un objet en stock de cet établissement. » |
| F12.5 | « Nouveau rachat » (`F.lpnew`, `PAY`) | Le plafond de 1 000 € ne compte que le rachat en cours, jamais les autres inscriptions du même lot ; un achat de métal se paie en espèces ; le mode dit « Chèque ». | `achats-et-stock.md` (« quel que soit le nombre de ses inscriptions ou de ses règlements, qui s'additionnent » ; métaux par chèque barré ou virement) ; cahier/4 · S25 | Cumuler le lot ; « Achat pour la matière » retire les espèces (D7) ; « Chèque barré ». |
| F12.6 | « Nouveau rachat », lot (`F.lpnew`) | Les parts du prix se saisissent à la main et doivent égaler le prix ; aucun partage proposé, ni au prorata des prix de revente prévus, ni à parts égales, ni le lot hétérogène. | `achats-et-stock.md` (« Le partage du prix d'un lot ») ; cahier/4 · S24 | Proposer le partage au plus fort reste, modifiable avant la validation ; la case « Lot hétérogène ». |
| F12.7 | Livre d'un vendeur autorisé (`pgLivreSeul`, app-livre.js ; `app-fin2.js`, l. 329) | Un vendeur autorisé ouvre le livre depuis l'espace de la société, par « Stock et occasions », en mode société, sur les lignes de toute la société (`S.lpx[d]`), le choix de l'établissement étant laissé à l'écran. | `isolation-et-lectures.md` ; `comptes-et-equipe.md` (le vendeur travaille dans son établissement) ; protocole, point 2 | Le vendeur autorisé n'ouvre le livre que dans le panneau de son établissement (`livreAuEtablissement`), sur les seules lignes de celui-ci. |
| F12.8 | 021, 039 (`finConservation`, `reglesDuLivre`, présentation) | « Chaque ligne est conservée dix ans après son inscription » ; la date de fin se calcule depuis la dernière inscription. | `achats-et-stock.md`, `caisse-et-clotures.md` (le lendemain du dixième anniversaire de la clôture de l'exercice) ; cahier/4 · S22 | Dire et calculer la date de la règle (ou celle que retiendra le complément de S22). |
| F12.9 | Produit d'un objet (`t: reg === 'marge' ? 0 : taux`, app-occasion.js) ; PDF (app-zip.js, l. 221 et 222) ; liste des produits (app-listes.js, l. 324) | Le produit sur la marge porte le taux 0 ; le PDF range le taux 0 sous « Marge » et compte la ligne dans le total HT et la TVA ; la liste calcule la « Marge HT » d'un objet comme TTC moins coût. | `achats-et-stock.md` (le taux du bien neuf) ; `prix-et-tva.md` ; `documents-de-vente.md` (le total HT et le total TVA ne comptent que le régime général) ; `catalogue.md` (marge HT depuis la marge, moins sa TVA) | Le taux du bien neuf sur le produit ; la rangée « Biens d'occasion (régime de la marge) » ; la marge HT de la règle. |
| F12.10 | 076, 079, 109 (`regView`, `margeView`) ; tableau de bord (`occVendus`, app-etab.js) | La TVA de la marge se recalcule au taux normal de l'établissement (`tauxNormalDuEtab`) ou à « × 20/120 », sur une marge diminuée des frais de remise en état (`o.fr`) ; le mois « novembre » (`'2027-11'`) est écrit dans le code ; « ligne 08 ». | `prix-et-tva.md` (taux du bien neuf ; ni frais de remise en état ; calcul une fois à l'enregistrement, jamais recalculé) ; `charges-et-tva.md` (A1, ligne du taux, E2) ; cahier/4 · S10 | Lire les montants enregistrés de chaque ligne dans les totaux (M12.48) ; le mois choisi ; les lignes A1, du taux et E2. |
| F12.11 | 076, 109 ; données `REG` | Le registre de Mobile Express montre des objets « reco » de Reconditionneur Atlantique sur la marge sans numéro du livre, et des téléphones neufs de Distrimobile (« Grade Neuf », TVA normale). | `achats-et-stock.md` (tout objet sur la marge passe par le livre ; le registre est une vue des produits d'occasion) ; `CONTRADICTIONS.md`, S88 ; BOI-TVA-SECT-90-10, § 15 (D8) | Données : les objets du reconditionneur inscrits au livre comme lot d'un professionnel ; les téléphones neufs hors du registre. |
| F12.12 | 078 (`depView`) ; données `DEPV` | Dépôt-vente à la commission, au nom du déposant, « TVA de 20 % sur la commission », numéros « DV- » hors du livre. | `prix-et-tva.md`, `achats-et-stock.md` (« PILIQI ne vend jamais au nom du déposant » ; dépôt inscrit au livre) ; cahier/4 · S23 ; F10.11 de l'étude de la partie 10 | Vente au nom de l'établissement, sur la marge ; dépôt au livre ; colonnes de E12.4. |
| F12.13 | Espace du cabinet : 151, 165, 179, 197 à 208 (`pgStock(d, r, 'cab')`, app-fin2.js, l. 203) ; « Présenter le livre » montré au cabinet (`lpView`) | Le cabinet ouvre « Stock et occasions » d'un client : registre, livre de police avec les identités, dépôts, marge ; il peut présenter le livre ; dans l'espace de la société, la page dit « Le cabinet contrôle ces registres chaque mois. » (`pgStock`) et 079 montre le contrôle du cabinet « TVA sur marge : registre et caisses » (`controls`, app-fin.js, l. 291). | `cabinets.md` (« ils ne voient ni la page du livre, ni le registre des objets, ni le numéro ou la copie de la pièce d'identité du vendeur ») ; `CONTRADICTIONS.md`, S130 ; C5 | Retirer l'onglet de l'espace du cabinet (partie 14) ; les rachats restent sous « Factures d'achat » ; retirer la phrase et l'encadré du contrôle du cabinet. |
| F12.14 | 076 à 079, 109 (`app-session.js`, l. 62 à 65 ; menu de l'espace de la société) | Le responsable (`stock: 'etab'`) voit « Stock et occasions » dans l'espace de la société, « TVA sur marge » comprise ; la page paraît pour une société sans « Objets d'occasion » (images de J. Morel) ; dans le panneau d'un établissement, le livre s'ouvre d'après le genre de la société (`rachete`, `DOS[d].shop`, app-livre.js, l. 49), jamais d'après la case « Objets d'occasion » de l'établissement (`ACTIVITE_DE_L_ECRAN` ne connaît pas `police` : « Le livre de police garde sa garde jusqu'à son module (12) »). | `comptes-et-equipe.md` (le responsable n'a jamais les droits de la société) ; `charges-et-tva.md` (TVA de la société) ; `ecrans.md`, l. 57 (le menu d'un établissement ne montre une activité que s'il l'a cochée) et l. 65 (le menu de l'espace de la société ne montre que ce qu'ouvrent les autorisations) | La page pour le propriétaire et les administrateurs de la portée, seulement quand un établissement de la portée a coché « Objets d'occasion » ; « TVA sur marge » pour qui voit la TVA ; le responsable lit le livre dans son établissement ; le livre, ses rachats et ses dépôts ne paraissent que dans un établissement qui a coché « Objets d'occasion ». |
| F12.15 | Images 076, 077, 078, 079 ; 109 | Les quatre images sont prises sur le compte de J. Morel, dont la société n'a pas d'occasion : pages vides, « Pas de livre de police pour » sans nom, « Ouvrir le livre de ce magasin » ; l'image de 078 montre l'onglet du registre ; 109 porte le bandeau « Écran proposé par le cahier des charges de l'espace cabinet ». | `PARTIES-ET-ECRANS.md` (comptes de chaque écran) ; `ecrans.md` | Reprendre les images sur N. Lebrun (Lebrun Mobile) et J. Masson (Troc Multimédia) ; retirer le bandeau. |

### Messages et « À faire » du module

| Texte | Qui le voit | Où | Jamais | Vient de |
|---|---|---|---|---|
| « Le représentant de la société qui vend doit produire sa pièce d'identité : le livre de police l'exige (code pénal, R. 321-3, 2°). » | Qui inscrit | « Nouveau rachat » | Particulier | D1 |
| « Un objet ne s'achète à un mineur qu'avec le consentement exprès de son père, de sa mère ou de son tuteur (code pénal, R. 635-4). » | Qui inscrit | « Nouveau rachat » | Personne majeure | D2 |
| « Indiquez une estimation de la valeur de l'objet : la loi l'exige pour un échange, un don ou un dépôt. » | Qui inscrit | « Nouveau rachat » | Achat | D3 |
| « Cette reprise a déjà réglé une vente. » | Qui encaisse | Caisse, facture | — | D3 |
| « Chaîne des empreintes vérifiée le JJ/MM/AAAA à HH:MM : intacte. » | Qui présente | Présentation du livre | — | D5 |
| « Établissement [nom] déplacé : déclarez ce changement au commissariat de police ou, à défaut, à la mairie (code pénal, R. 321-2). » | Propriétaire, administrateurs de tous les établissements | « À faire » de la société | Établissement sans livre ouvert | D6 |
| « Vérifiez que la déclaration préalable de la société couvre aussi cet établissement. » | Qui ouvre un livre | 077, « Ouvrir un livre » | Premier livre | D6 |
| « Un achat pour la matière ne se paie jamais en espèces : choisissez le chèque barré ou le virement. » | Qui inscrit | « Nouveau rachat » | — | D7 ; `achats-et-stock.md` |
| « Un bien neuf jamais utilisé n'est pas un bien d'occasion : vérifiez son régime avec votre comptable. » | Qui inscrit, qui fixe le prix | « Nouveau rachat », fiche de l'objet | — | D8 |
| « La détaxe ne s'applique pas à une ligne sur la marge dans PILIQI : cochez « TVA sur le prix total » pour la proposer. » | Qui vend | Caisse, facture | Ligne au régime général | D9 |
| « Sans la mention du régime de la marge sur sa facture, ce lot n'ouvre pas la marge : demandez une facture rectifiée au fournisseur. » | Qui valide les achats | Facture d'achat | Lot facturé avec TVA | D10 |
| « Dépôt n° [numéro d'ordre] arrivé à échéance : rendez l'objet, prolongez le dépôt ou appliquez le contrat. » | Responsable, qui inscrit | « À faire » de l'établissement | Autre établissement | D13 |
| « Dépôt n° [numéro d'ordre] vendu le JJ/MM : [montant] € à régler au déposant. » | Responsable, qui inscrit | « À faire » de l'établissement, 078 | Déposant réglé | D13 |
| « Vente de 10 000 € ou plus : vos obligations contre le blanchiment s'appliquent (code monétaire et financier, L. 561-2). » | Qui vend | Caisse, facture | Établissement sans « Objets d'occasion » | D15 |
| « Cet IMEI est déjà celui d'un objet en stock de cet établissement. » | Qui inscrit | « Nouveau rachat » | — | F12.4 |
| « Saisissez d'abord le récépissé de la déclaration préalable de la société. » | Qui ouvre un livre | 021, 039, 077 | — | `achats-et-stock.md` |

## 7. Contradictions

Seules les contradictions entre deux textes sont ici ; un écran qui contredit une règle est un défaut (F12.1 à F12.15). La contradiction de la marge brute d'une ligne sur la marge est déjà tranchée par M11.31 de l'étude de la partie 11 : elle n'est pas reprise. Le protocole veut qu'une contradiction se soumette à l'éditeur : chaque proposition attend son accord.

**C1 · Le rachat à un professionnel et son représentant**

- `achats-et-stock.md` : l'identité et la pièce ne s'exigent qu'« à un particulier, et pour un dépôt au déposant » ; « un rachat à un professionnel s'inscrit sur sa facture d'achat », et son vendeur est « le fournisseur de cette facture ».
- Code pénal, R. 321-3, 2° : pour une personne morale, le registre porte « la dénomination et le siège de celle-ci ainsi que les nom, prénoms, qualité et domicile du représentant de la personne morale qui a effectué l'opération pour son compte, avec les références de la pièce d'identité produite » ; R. 321-3, 1° : pour une personne physique, entrepreneur individuel compris, son identité et sa pièce [S1].
- La règle laisse donc sans représentant ni pièce une ligne que la loi veut complète ; la maquette va plus loin (« Représentant présent » facultatif ; la facture « remplace la pièce d'identité et le bon de rachat »).
- Proposition : D1 : la qualité de la personne qui vend se choisit ; une personne morale s'inscrit avec son représentant présent et sa pièce, un entrepreneur individuel avec sa propre identité et sa pièce ; la facture reste la pièce du prix.

**C2 · Le bon de rachat et le numéro de la pièce**

- `achats-et-stock.md` : « le bon de rachat, imprimé prérempli depuis la ligne, se fait signer par le vendeur » ; la ligne porte le numéro de la pièce d'identité, et la maquette l'imprime sur le bon (`bonHtml`).
- `cabinets.md` : le cabinet lit le rachat « avec son bon de rachat signé » et ne voit pas « le numéro ou la copie de la pièce d'identité du vendeur ».
- Le bon signé et numérisé, pièce de la facture que lit le cabinet, lui montre le numéro que la règle lui cache.
- Proposition : le bon prérempli n'imprime que la nature de la pièce et « Relevée au livre de police n° [numéro d'ordre] », comme le PDF du bon que porte le ZIP (`pdfDuBonDeRachat`) ; le numéro reste au livre seul.
- **Tranché par l'éditeur le 12/12/2026** : le bon de rachat n'imprime jamais le numéro d'une pièce d'identité, qui reste au seul livre de police (règle écrite dans `livre-de-police-et-occasion.md`).

**C3 · Le cahier 1 et les règles**

- `cahier/1`, § 4.7 : « le cabinet le contrôle sans jamais y écrire » ; le cabinet « contrôle le livre chaque mois », « peut présenter le livre » et lit « Stock, Livre de police » dans le dossier ; le responsable « complète une pièce oubliée par une mention datée ».
- `cabinets.md` : le cabinet ne voit ni la page du livre ni le registre des objets ; `achats-et-stock.md` : « une pièce oubliée ne se complète pas après coup ».
- `cahier/1`, EF-M08-15 : « TVA = marge TTC × 20/120 » et la « ligne 08 » ; `prix-et-tva.md` : le taux du bien neuf dans le territoire de l'établissement, et la base × taux ÷ (1 + taux), « jamais les coefficients arrondis du BOFiP ».
- `cahier/1`, EF-M08-16 : un « dépôt-vente au nom du déposant : TVA sur la seule commission » ; `prix-et-tva.md` : « un objet déposé se vend seulement au nom de l'établissement, sur la marge, jamais au nom du déposant à la commission ».
- Les règles priment sur le cahier (`nouveau-piliqi.md`). Proposition : le § 4.7 et les deux exigences se réécrivent d'après les règles (cabinet hors du livre ; aucune pièce complétée ; taux du bien neuf ; dépôt au nom de l'établissement), au lot du cahier qui les reprend.

**C4 · Le cahier 5 et les règles**

- `cahier/5` · L42 cite LP3 (« copie de la pièce facultative à l'inscription, obligatoire quand la pièce est complétée plus tard ») ; ses marques le signalent déjà « contraire à LP3 », S21 l'ayant tranché : aucune copie, aucune pièce complétée.
- `cahier/5` · L45 range l'OSS dans la section de l'occasion, sans en retirer les ventes sur la marge ; D9 : une vente sur la marge vers un particulier de l'Union reste taxée en France sur sa marge, hors du cumul des ventes à distance et hors de l'OSS [S8].
- `cahier/5` · L44 entre par « les tables du registre des objets, du dépôt-vente, de la globalisation et de son option, que `cahier/2` ne décrit pas encore » ; aucune n'existe.
- Proposition : L42 ne cite plus que S21 pour la pièce ; L45 dit qu'une ligne sur la marge n'entre jamais dans l'OSS ; les tables de M12.44 à M12.50 s'écrivent au cahier 2 avant L44.

**C5 · Le point discuté D23 de la galerie**

- `PARTIES-ET-ECRANS.md`, D23 : l'onglet « Stock et occasions » d'un dossier (151, 165, 179, 197 à 208) est la « lecture par le cabinet des registres d'occasion du client (LP-39) ».
- `cabinets.md` : le cabinet lit un rachat sous « Factures d'achat », avec son bon signé, et « ne voi[t] ni la page du livre, ni le registre des objets ».
- Proposition : D23 se range dans la partie 14 avec la mention « à retirer » ; l'onglet sort de l'espace du cabinet (F12.13).

**C6 · Le cahier 2 et les règles**

- `livres_police` (cahier 2) : la contrainte `livres_police_d_une_societe_commerce` ouvre le livre à « toute société « Commerce ou atelier » […], jamais une société de services (S87) ».
- `inscription-et-verification.md` (décision du 08/12/2026) : il n'y a plus que deux types de société, « Entreprise » et « Cabinet d'expertise comptable » ; `societe-et-etablissements.md` : le livre appartient à l'établissement qui a coché « Objets d'occasion », case qui exige « Revente d'articles » (contrainte en base).
- `pieces_rachat.nature` admet `piece_identite` ; `achats-et-stock.md` : « PILIQI ne demande ni ne garde aucune copie ni photo de la pièce d'identité ».
- Proposition : la contrainte devient « un livre ne s'ouvre que pour un établissement qui a coché « Objets d'occasion » » (M12.51) ; `piece_identite` sort de la liste des natures (M12.42).

## 8. Sources lues

Toutes lues ou cherchées le 12/12/2026, sauf mention. Les codes se lisent dans les éditions de codes.droit.org (Légifrance refuse la lecture automatique) ; le BOFiP, par la lecture automatique de ses pages, qui les résume : ce qu'un résumé ne dit pas n'est pas une preuve d'absence.

- **[S1] Code pénal**, édition du 20/11/2026 (codes.droit.org, PDF converti en texte) — lu : 321-7, 321-8 (mentions inexactes ; refus de présenter le registre à l'autorité compétente) ; R. 321-1 à R. 321-8, dont R. 321-6-1 ; R. 321-9 à R. 321-11 (manifestations, pour comparaison) ; R. 633-2, R. 633-3 ; R. 635-4.
- **[S2] Direction générale des entreprises**, page sur le registre des revendeurs d'objets mobiliers — lue en résumé : le montant de 60 € de l'arrêté du 29/12/1988 pour les objets regroupés ; les achats à des entreprises visés par le registre.
- **[S3] Service-public.fr**, fiche F39552 « Vente de biens d'occasion par des professionnels » (vérifiée le 24/04/2026) et ses pages sur le registre physique et le registre dématérialisé — lues en résumé : journal des consultations, durée d'un an, norme d'archivage citée.
- **[S4] Arrêté du 15/05/2020** (JORF n° 128 du 27/05/2020, NOR MICB1932177A), modèle du registre et registre tenu par traitement automatisé — lu en résumé seulement, sur un site privé ; Légifrance refuse la lecture automatique.
- **[S5] BOFiP, BOI-CF-CPF-30-30** (version du 15/05/2019) — lu en résumé : § 60 (paiement des métaux par chèque barré ou virement), § 65 (déclaration annuelle des achats de métaux), § 80.
- **[S6] BOFiP, BOI-TVA-SECT-90-10** (version du 20/03/2024) — lu en résumé : § 15 (le bien neuf jamais utilisé n'est pas d'occasion), § 20 à 40 (rénovation, transformation, réparation), § 60 à 95 (métaux, pierres, bien qui ne garde que la valeur de sa matière).
- **[S7] BOFiP, BOI-TVA-SECT-90-20-20** (version du 14/05/2025) — lu en résumé : § 20 et 200 (intermédiaire en son nom, base du dépôt-vente), § 110 et 140 (prix d'achat et sa justification), § 170 (lot hétérogène), § 240 à 340 (globalisation, périodes, stock au 31 décembre).
- **[S8] BOFiP, BOI-TVA-SECT-90-60** (version du 14/05/2025) — lu en résumé : § 10 et 30 (vente sur la marge dans l'Union taxée en France), § 40 (mention de la facture), § 50 et 60 (achat sur la marge à un revendeur de l'Union, présomption d'acquisition intracommunautaire).
- **[S9] BOFiP, BOI-TVA-SECT-90-70** — vu seulement dans les extraits d'une recherche : l'export d'un bien d'occasion exonéré.
- **[S10] Douane**, fiche « Tenir un livre de police » des métaux précieux (CGI, art. 537 ; annexe IV, art. 56 J quaterdecies à 56 J octodecies) — lue en résumé ; le CGI non relu mot pour mot.
- **[S11] Décision n° 22 du 01/06/2021 de la commission de la copie privée** (JO n° 130 du 06/06/2021) — lue en entier (PDF converti en texte) : barème des téléphones reconditionnés, de 0,30 € à 8,40 €, contre 0,50 € à 14,00 € neufs ; code de la propriété intellectuelle, L. 311-4 (redevables) lu en résumé, L. 311-8 non lu ; ni une décision plus récente ni l'issue d'un recours ne sont vérifiées.
- **[S12] Douane**, fiche « Marchands d'art et d'antiquités » (publiée le 17/06/2025) — lue en résumé : vigilance contre le blanchiment à partir de 10 000 € par transaction ou série liée (CMF, L. 561-2, non lu mot pour mot).
- **[S13] Code monétaire et financier**, L. 112-6 et D. 112-3 (paiement en espèces, achats de métaux) — non lus : Légifrance refuse la lecture automatique et l'édition de codes.droit.org dépasse la taille lisible ; cités à travers [S5] et `achats-et-stock.md`.
- **[S14] Refus et textes non lus** : Légifrance — lecture automatique refusée ; CGI, art. 256 V et 266 (cités par les règles à travers le CIBS) ; décret n° 81-255 du 03/03/1981 (certificat d'une œuvre d'art) ; arrêté du 29/12/1988 (lu à travers [S2]) ; BOI-TVA-DECLA-40-10-10 (chiffre d'affaires des seuils) ; le texte de l'arrêté prévu par R. 321-8 (lu à travers [S3] et [S4]).

## 9. Pour les pages légales du site public

À copier dans `cahier/9-site-public/pages-legales.md`, sous un titre « Partie 12 · Livre de police et objets d'occasion ». Mêmes conventions que les parties 2 à 11 : **Page**, **Phrase**, **Source**, **Vient de** ; crochets pour ce que l'éditeur remplit ; « Conditionnel » pour ce qui dépend d'une option. Pour les données des personnes qui vendent ou déposent un objet, la société qui tient le livre est responsable du traitement et PILIQI son sous-traitant : les phrases le disent.

### 9.1 Mentions légales

Rien de propre à la partie.

### 9.2 Politique de confidentialité

**PC12.1 · Les personnes qui vendent un objet à un établissement**
- Page : politique de confidentialité, partie « Les données que nos clients nous confient ».
- Phrase : « Quand un établissement qui utilise PILIQI vous achète un objet d'occasion, ou le reçoit en échange, en don ou en dépôt, la loi l'oblige à inscrire à son livre de police votre nom, vos prénoms, votre qualité, votre domicile et la nature, le numéro, la date et l'autorité de votre pièce d'identité. La société qui tient ce livre en est responsable ; PILIQI le tient pour elle. PILIQI ne garde aucune copie ni photo de votre pièce. Ces données ne servent qu'au livre de police, ne se montrent qu'aux personnes de l'établissement que la société désigne et aux autorités qui le demandent ; son cabinet comptable ne voit le rachat que comme une pièce d'achat, avec le bon que vous avez signé, sans le numéro de votre pièce [Conditionnel C2] ; elles s'effacent [durée retenue au cahier/4 · S22 et à son complément]. »
- Source : code pénal, 321-7, R. 321-3 et R. 321-6-1 [S1] ; RGPD, art. 6 (1, c), 14 et 28.
- Vient de : `achats-et-stock.md` ; `cabinets.md` ; D1 ; Q12.2 ; cahier/4 · S21, S22.

**PC12.2 · Les déposants**
- Page : politique de confidentialité, partie « Les données que nos clients nous confient ».
- Phrase : « [Conditionnel D13] Quand vous confiez un objet en dépôt-vente, l'établissement inscrit aussi au livre l'estimation de l'objet et votre contrat de dépôt (prix convenu, somme qui vous revient, durée), puis la vente, votre règlement et la restitution de l'objet invendu ; ces données se gardent et s'effacent comme celles du livre. »
- Source : code pénal, R. 321-3 et R. 321-5 [S1] ; RGPD, art. 5 (1, c et e).
- Vient de : D13 ; `achats-et-stock.md`.

**PC12.3 · Les consultations du livre**
- Page : politique de confidentialité, partie « Ce que nous gardons ».
- Phrase : « [Conditionnel D5 confirmé] Chaque consultation du livre de police s'inscrit avec le compte, la date, l'heure, ce qui a été consulté et le poste, pour que la société puisse montrer qui a lu le livre ; ce journal se garde [un an], puis s'efface. »
- Source : code pénal, R. 321-6-1 et R. 321-8 [S1] ; arrêté du 15/05/2020 [S4] ; RGPD, art. 5 (1, e) et 32.
- Vient de : D5.

**PC12.4 · Le représentant d'une société qui vend, le parent d'un mineur**
- Page : politique de confidentialité, partie « Les données que nos clients nous confient ».
- Phrase : « Quand une société ou une association vend un objet, le livre inscrit aussi son représentant présent et sa pièce d'identité ; quand la personne qui vend est mineure, le parent ou le tuteur qui consent. Ces données se gardent et s'effacent comme celles de toute personne inscrite au livre. »
- Source : code pénal, R. 321-3 (2°) et R. 635-4 [S1].
- Vient de : D1 ; D2.

### 9.3 Conditions générales d'utilisation

**CG12.1 · Le livre de police**
- Page : conditions générales d'utilisation, partie « Objets d'occasion ».
- Phrase : « PILIQI tient le livre de police de chaque établissement sous forme informatique : chaque ligne inscrite ne change plus, et une correction s'ajoute en mention datée. Votre société reste tenue de sa déclaration préalable à la préfecture, de la déclaration de tout déménagement, du numéro d'ordre porté sur chaque objet et de la présentation du livre et de son récépissé aux autorités : PILIQI n'envoie rien à la préfecture, à la police ni à la mairie. »
- Source : code pénal, 321-7, 321-8, R. 321-1, R. 321-2, R. 321-4 et R. 321-6-1 [S1].
- Vient de : `achats-et-stock.md` ; D4 ; D5 ; D6.

**CG12.2 · La TVA sur la marge**
- Page : conditions générales d'utilisation, partie « Objets d'occasion ».
- Phrase : « PILIQI calcule la TVA de chaque objet d'occasion sur sa marge, depuis le prix d'achat inscrit au livre ou porté sur la facture de votre fournisseur. Votre société reste responsable du régime qu'elle applique : un bien neuf, rénové ou acheté pour sa matière ne se vend pas sur la marge, et la mention du régime de la marge doit figurer sur la facture d'un fournisseur qui l'applique. »
- Source : BOI-TVA-SECT-90-10 [S6] ; BOI-TVA-SECT-90-60 [S8] ; `prix-et-tva.md`.
- Vient de : D7 ; D8 ; D10.

**CG12.3 · Le dépôt-vente**
- Page : conditions générales d'utilisation, partie « Objets d'occasion ».
- Phrase : « [Conditionnel D13] PILIQI vend un objet reçu en dépôt au nom de votre établissement, jamais au nom du déposant, et suit la somme que vous lui devez. Il ne paie pas le déposant : vous le réglez vous-même et PILIQI le note. »
- Source : BOI-TVA-SECT-90-20-20 [S7] ; `prix-et-tva.md` ; décision de l'éditeur du 12/12/2026 (PILIQI ne fait aucune opération de banque).
- Vient de : D13.

**CG12.4 · Ce que PILIQI ne fait pas**
- Page : conditions générales d'utilisation, partie « Objets d'occasion ».
- Phrase : « PILIQI ne tient pas le registre des métaux précieux de la douane, ne vérifie pas si un objet est déclaré volé, n'évalue aucun risque de blanchiment et ne fait aucune déclaration de soupçon ; il ne gère ni la vente de véhicules ou d'armes ni le registre d'une manifestation. Ces obligations restent celles de votre société. »
- Source : CGI, art. 537 [S10] ; CMF, L. 561-2 [S12] ; code pénal, 321-7, al. 2 [S1].
- Vient de : D15.

### 9.4 Cookies et traceurs

Rien de propre à la partie.

## 10. Pour les pages de présentation du site public

Chaque phrase est prête pour la page. Elle ne dit que ce que les règles tiennent, et chacune porte sa règle d'origine. Les phrases conditionnelles ne s'écrivent que si l'éditeur retient la décision dite. Aucune ne dit le livre « conforme » à l'arrêté du 15/05/2020, que l'étude n'a pas lu (D5), ni à aucune norme.

**Votre livre de police**

- « Chaque rachat s'inscrit au livre de police de l'établissement au moment où il a lieu, avec un numéro d'ordre qui se suit sans trou. »
  - Règle : `achats-et-stock.md`.
- « Pas de pièce d'identité, pas de rachat : et PILIQI ne garde jamais de copie de la pièce. »
  - Règle : `achats-et-stock.md`.
- « L'IMEI de chaque téléphone se contrôle dès l'inscription. »
  - Règle : `achats-et-stock.md`.
- « Le bon de rachat sort prérempli, prêt à signer. »
  - Règle : `achats-et-stock.md`.
- « Votre comptable reçoit chaque rachat comme une pièce d'achat, avec le bon signé, sans jamais voir le livre. »
  - Règle : `cabinets.md`.
- « [Conditionnel D5, point 7 : la présentation écrite dans `achats-et-stock.md`] Le livre se présente aux autorités en un PDF daté, en quelques secondes. »
  - Règle : `cahier/1`, § 4.7 ; `presentations_livre` ; D5.

**Vos objets d'occasion**

- « Chaque objet racheté devient un produit unique, prêt à vendre dès que vous fixez son prix. »
  - Règle : `achats-et-stock.md`, `catalogue.md`.
- « Un lot acheté à un professionnel s'inscrit objet par objet, son prix partagé pour vous. »
  - Règle : `achats-et-stock.md`.

**La TVA sur la marge**

- « La TVA de chaque objet d'occasion se calcule sur sa seule marge, une fois, à la vente. »
  - Règle : `prix-et-tva.md`.
- « Vos clients ne voient jamais votre marge : la facture porte la mention du régime des biens d'occasion. »
  - Règle : `prix-et-tva.md`, `documents-de-vente.md`.
- « La marge rejoint d'elle-même votre déclaration de TVA et l'e-reporting. »
  - Règle : `charges-et-tva.md` (lignes A1, du taux et E2), `facture-electronique.md`.

**Le dépôt-vente**

- « [Conditionnel D13] Un dépôt s'inscrit au livre avec son contrat ; à la vente, PILIQI calcule la somme due au déposant et vous rappelle de le régler. »
  - Règle : `prix-et-tva.md` (dépôt-vente) ; D13.

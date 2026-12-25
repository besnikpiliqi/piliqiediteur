---
paths:
  - "app/**"
  - "database/**"
  - "tests/**"
  - "resources/**"
  - "routes/**"
  - "config/**"
---
## Lois à relire avant leur lot

- Règle commune (décision de Claude) : chaque élément ci-dessous est une affirmation de loi qu'aucune source officielle n'a confirmée à la relecture des règles du 19/12/2026 ; il se relit au début du premier lot qui code la règle qu'il vise, sur la source officielle qu'il nomme, dans la version en vigueur à la date du lot et dans toute version à venir déjà publiée, et le compte rendu du lot note l'adresse lue et la date de cette version ; si la source confirme la règle, le lot l'applique telle quelle ; si elle la contredit, la précise ou lui ajoute un cas, le lot s'arrête sur ce point et le soumet à l'éditeur (protocole, point 4), avec le texte lu et sa proposition, ne code rien de ce point avant sa réponse et continue ce qui n'en dépend pas.
- Sources officielles : Légifrance (codes, lois, décrets, arrêtés, Journal officiel), le BOFiP, impots.gouv.fr et les autres sites de l'État que nomme l'élément, EUR-Lex pour un texte de l'Union, le site et le journal officiel de la collectivité pour Saint-Martin, Saint-Barthélemy et Saint-Pierre-et-Miquelon.
- Jamais une règle écrite depuis un site privé, la presse, une source secondaire ou l'extrait d'un moteur de recherche : un élément marqué « source non officielle » se lit au Journal officiel (Légifrance, ou EUR-Lex pour un texte de l'Union) avant son lot, et la règle qu'il vise ne change pas d'ici là.
- Une loi à venir déjà publiée s'applique d'elle-même à sa date (protocole, point 9) : le lot qui la lit la code en paramètre daté.
- Lots : ceux du plan de construction (`cahier/5-plan-de-construction.md`), chaque élément rangé sous le premier lot qui en a besoin ; si le plan change, un élément se relit au premier lot qui code la règle qu'il vise ; « aussi » nomme les autres lots qui la codent, qui relisent la version en vigueur à leur date.
- Un élément se retire de ce fichier dans le commit du dernier lot qu'il nomme, la règle visée citant alors la source lue et la date de sa version.

### L02 · Calendrier et instants

- **S288** · Directive 2000/84/CE, art. 2, 3 et 6 (EUR-Lex), et décret n° 2017-292 du 06/03/2017 (Légifrance) : dates et heure du changement d'heure, outre-mer hors de la directive, Saint-Pierre-et-Miquelon aux dates de l'Amérique du Nord. Règles : `outillage.md`, « Heure répétée : le journal des événements » et « Sources : directive 2000/84/CE ».

### L05 · Journal d'audit

- **S171** · CNIL, délibération n° 2021-122, § 8 (Légifrance ou cnil.fr) : journaux du système effacés un an après leur écriture ; décret n° 2019-341, art. 2 : numéro de sécurité sociale ; ordonnance n° 45-2138, art. 21 : secret professionnel du cabinet. Règles : `administration-de-l-editeur.md`, « Les journaux du système ne portent » ; `donnees-personnelles.md`, « le numéro de sécurité sociale des salariés » ; `connexion-et-securite.md`, « le rappel du secret professionnel » ; `echanges-cabinet-client.md`, « se gardent dix ans à compter ». Aussi L47 et L80.

### L10 · Paramètres fiscaux et régime de TVA

- **S014** (source non officielle) · CIBS, parties législative et réglementaire, dans leur version au 01/01/2027, et tables de concordance de l'ordonnance n° 2025-1247 modifiée par l'ordonnance n° 2026-671 (Légifrance ; BOI-ANNX-000514) : chaque article du CIBS imprimé dans une mention ou cité dans une aide, dont L. 112-5, L. 211-7, L. 211-85, L. 211-92, L. 213-12 à L. 213-14, L. 213-87 à L. 213-89, L. 213-98, L. 213-100, L. 213-151 à L. 213-153, L. 213-158, L. 213-165, L. 213-260, L. 213-262 à L. 213-264, L. 214-2, L. 214-3, L. 214-6, L. 231-21, L. 231-35, L. 233-3 et L. 255-10 ; l'entrée en vigueur au 01/01/2027 et la tolérance du CGI jusqu'au 30/06/2028 sont confirmées (BOI-RES-TVA-000253). Règles : `documents-de-vente.md`, « Les mentions qui citent un fondement » et « Les aides et les messages citent » ; `prix-et-tva.md`, « Le taux de TVA se choisit » ; `societe-et-etablissements.md`, « Plafonds : 85 000 € l'année précédente » ; `outillage.md`, « Les mentions des factures citent » ; `abonnements.md`, « Mentions : celles de l'article ». Aussi L16, L21 et L83, pour les factures de PILIQI. Le lot relit de même chaque autre article du CIBS que citent les règles (recherche de `CIBS|L\. ?2[0-9]{2}-[0-9]` dans `.claude/rules/`, hors les articles d'un autre code).
- **S010** · Article du CIBS qui reprend l'art. 297 du CGI (L. 213-152 selon la règle) et BOI-TVA-GEO-10-10, § 10 et 20 : taux d'un bien vendu par un établissement de Corse et expédié hors de Corse ; vente « départ » de la métropole continentale à un acheteur de Corse qui emporte le bien, avec son attestation. Règles : `prix-et-tva.md`, « Ce territoire est celui de l'établissement » et « porte la case « Livraison ou exécution en Corse » ». Aussi L16.
- **S017** · BOI-TVA-CHAMP-20-60-10, BOI-TVA-GEO-10-10 et les articles des taux du CIBS : un taux de 0 % existe-t-il en métropole continentale et en Corse, ou seulement des exonérations, chacune avec son fondement ? Règles : `prix-et-tva.md`, « Métropole continentale : 20 %, 10 % », « Corse : 20 %, 13 % (produits pétroliers) » et « 0 % se choisit seulement avec son fondement ». Aussi L16.
- **S033** · Code général des impôts de Saint-Martin, art. 251 à 254, 253, II, 4°, 257 et 264, et formulaire 46460 (site de la collectivité de Saint-Martin) : taux de 4 % et de 2 %, motifs sans TGCA, hébergement et résidence de plus de 90 jours, exigibilité et option pour les débits, mentions. Règles : `territoires-et-ventes-hors-de-france.md`, « Saint-Martin : chaque ligne porte » et « Une expédition hors de Saint-Martin sans TGCA ». Aussi L16.
- **S072** · Loi n° 2025-127 du 14/02/2025, art. 38 (JO), et CGI, art. 287, dans sa version au 01/01/2027, ou l'article du CIBS qui le reprend : date d'effet du passage d'office au mensuel quand le seuil de l'année en cours est dépassé ; les seuils et la fin du régime simplifié sont confirmés (impots.gouv.fr, actualité du 22/09/2026). Règles : `tva-exigible-et-regimes.md`, « Au réel normal, il se choisit » ; `societe-et-etablissements.md`, « le régime simplifié d'imposition à la TVA n'existe plus ». Aussi L35.
- **S153** · BOI-TVA-DECLA-40-20 et BOI-TVA-DECLA-40-30 : plafonds de la franchise des avocats, des auteurs et des artistes-interprètes (50 000 € et 55 000 €, 35 000 € et 38 500 €) ; les plafonds généraux sont confirmés (BOI-TVA-DECLA-40-10-10, version du 01/07/2026). Règle : `societe-et-etablissements.md`, « Plafonds : 85 000 € l'année précédente ».
- **S154** · BOI-TVA-DECLA-40-10-10, § 290 et 295, et CIBS, L. 233-13 : l'année du début se compte-t-elle sur 365 jours même quand elle est bissextile (la règle dit « sur ceux de l'année ») ? La deuxième année, le plafond de l'année précédente est-il celui de la première, proratisé, ou le plafond entier ? Le prorata aux jours d'activité est confirmé (§ 290). Règles : `societe-et-etablissements.md`, « L'année du début d'activité, chaque plafond » et « Au plafond de l'année précédente ».
- **S168** · CGI, art. 293 F, ou l'article du CIBS qui le reprend : durée de l'option d'une entreprise en franchise pour payer la TVA, sa reconduction et sa dénonciation. Règle : `societe-et-etablissements.md`, « Option d'une entreprise en franchise ».
- **S172** · CGI, art. 256 C et ses articles de l'annexe II, ou l'article du CIBS qui le reprend (L. 234-2 selon la règle) : entrée dans un assujetti unique au 1er janvier. Règle : `societe-et-etablissements.md`, « membre d'un assujetti unique ».
- **S067** · CGI, art. 50-0 (1, 3, 4 et 5), 102 ter (1 et 5), 96, 96 B, 99, 93 A, 155, 302 septies A bis (III et VI), 302 septies A ter et 302 septies A ter A (Légifrance) : régime micro, plafonds, sortie, option et retour, lus sur le BOFiP le 19/12/2026 (BOI-BAREME-000044, BOI-BIC-DECLA-10-10-10, BOI-BIC-DECLA-10-10-20, BOI-BIC-DECLA-10-30, BOI-BNC-DECLA-20-10, BOI-BNC-DECLA-10-10), Légifrance n'ayant pas répondu ; à relire aussi : le délai de l'option d'un micro-entrepreneur, qui ne dépose pas de déclaration de résultats (n° 2042-C-PRO) ; l'entreprise dont le siège est à Saint-Martin, à Saint-Barthélemy ou à Saint-Pierre-et-Miquelon ; l'entreprise saisonnière sans prorata ; la catégorie du micro-BIC des natures d'hébergement autres que l'hôtel, le meublé de tourisme et la chambre d'hôtes ; le mélange d'activités BIC et BNC (CGI, art. 96 B et 155) ; les plafonds de 2029 ; BOI-BAREME-000044, § 60 (« Supérieur à 66 000 € ») ; la page de l'Urssaf sur la sortie du régime micro-social. Règles : `societe-et-etablissements.md`, « Régime d'imposition des bénéfices » ; `regime-micro-et-reel.md`, « Régime micro et régime réel d'une entreprise individuelle », « Régime micro, cumuls du plafond » et « Régime réel, date d'effet ». Aussi L28 et le lot de la comptabilité de la société.

### L14 · Fournisseurs de la société

- **S287** · Règlement (UE) n° 260/2012, art. 5 quater, ajouté par le règlement (UE) 2024/886 (EUR-Lex) : vérification du bénéficiaire d'un virement ; CGI, ann. II, art. 242 nonies A : il porte les mentions des factures et ne semble pas fonder la règle du compte d'un fournisseur. Règle : `catalogue.md`, « Le compte est un IBAN ». Aussi L79.

### L16 · Calcul des ventes

- **S019** · CIBS, L. 213-158 et les autres articles des taux de la Corse, et BOI-TVA-GEO-10-10 : à emporter en Corse, 10 % pour un plat ou une boisson à consommer tout de suite et 20 % pour l'alcool ; les autres taux de la Corse sont confirmés (BOFiP, version du 20/11/2024). Règle : `prix-et-tva.md`, « Corse : sur place, 10 % pour tout ». Aussi L30.
- **S028** · Code de la propriété intellectuelle, L. 311-4, R. 311-9 et R. 311-10, et décision n° 23 de la commission de la copie privée du 12/01/2023 (JO) : rémunération pour copie privée, sa mention sous la ligne, barème des appareils reconditionnés. Règles : `documents-de-vente.md`, « Une ligne qui porte une éco-contribution » ; `catalogue.md`, « Sur la fiche d'un objet d'occasion ».
- **S036** · CGI, art. 262, I, 2°, d, et CIBS, L. 213-12, 2°, et L. 213-15 : détaxe au-delà de 100 € TTC, tickets sur trois jours au plus, visa au plus tard le dernier jour du troisième mois. Règles : `territoires-et-ventes-hors-de-france.md`, « Un bordereau désigne un ou plusieurs tickets » et « la vente devient une exportation exonérée ». Aussi L21.
- **S278** · Code de la consommation, L. 112-1-1 : prix de référence d'une réduction, le plus bas des 30 derniers jours, et l'exception des produits périssables menacés d'altération rapide, que la règle ne dit pas. Règle : `catalogue.md`, « prix de référence d'une annonce de réduction ».
- **S280** · Loi n° 81-766 du 10/08/1981, art. 1 : prix d'un livre entre 95 % et 100 % du prix fixé par l'éditeur. Règle : `catalogue.md`, « Remise de fidélité : dans le forfait ».

### L17 · Factures d'achat, produits et grand livre du stock

- **S015** · Articles du CIBS de l'acquisition intracommunautaire (L. 214-3, 2°, selon la règle) et de l'autoliquidation à l'importation (anciens art. 287 et 293 A du CGI), et L. 213-77 avec l'arrêté qu'il prévoit (JO) : exigibilité au plus tard le 15 du mois qui suit la livraison, TVA à l'importation due et déductible au mois de la déclaration, taux de change d'une acquisition dès le 01/01/2027. Règles : `achats-et-stock.md`, « Acquisition intracommunautaire : la facture », « Importation : l'achat porte » et « Monnaie : une facture en monnaie ». Aussi L35. Tant que l'arrêté n'est pas publié, le taux de change d'une acquisition se soumet à l'éditeur, avec la proposition de la relecture : le dernier taux de la Banque centrale européenne au jour de l'exigibilité (directive 2006/112/CE, art. 91, 2).
- **S037** · CGI, ann. II, art. 207, VI, CGI, art. 273 septies D, et BOI-TVA-DED-60-30, § 20 à 70, ou les articles du CIBS qui les reprennent : reversement de la TVA déduite des unités sorties, dispense des dons, démarque et destruction. Règle : `achats-et-stock.md`, « TVA à reverser : la TVA déduite ». Aussi L78.
- **S279** · Code de la consommation, L. 112-1, et arrêté du 16/11/1999 : prix à l'unité de mesure, dont l'obligation détaillée est dans l'arrêté, à citer avec L. 112-1. Règles : `catalogue.md`, « sa quantité nette et son unité de mesure » et « Étiquettes de prix (décision de Claude ». Aussi L78.

### L19 · Inventaire d'ouverture et prix de vente

- **S022** (source non officielle) · Code de commerce, L. 442-5 (Légifrance), lois n° 2023-221 du 30/03/2023 et n° 2025-337 du 14/04/2025 (JO) : seuil de revente à perte, coefficient de 1,10 des denrées alimentaires et des aliments pour animaux de compagnie jusqu'au 15/04/2028, fruits et légumes frais exclus ; seuil légal minoré des autres avantages financiers, que PILIQI ne voit pas. Règle : `prix-et-tva.md`, « Seuil de revente à perte (Code de commerce ».

### L20 · Registre signé et journal des événements

- **S073** (source non officielle) · CIBS, L. 216-40, et CGI, art. 1770 duodecies, dans leur version au 01/01/2027, loi n° 2026-534 du 25/06/2026 et son décret d'application (JO), BOI-TVA-DECLA-30-10-30 et BOI-LETTRE-000242 : l'attestation individuelle de l'éditeur vaut-elle encore après le 31/12/2026, ou seul le certificat d'un organisme accrédité ? Jusqu'au 31/12/2026, elle est confirmée (loi n° 2026-103, art. 125 ; ACTU-2026-00073), sans date de fin connue au 25/12/2026. L. 216-40 est le numéro de l'ordonnance n° 2026-671 ; l'art. 286 du CGI reste en vigueur (ordonnance n° 2025-1247, art. 15 ; BOI-RES-TVA-000253, § 2.1 et 2.3) ; l'art. 1770 duodecies réécrit et le LPF, L. 80 O, ne nomment que le « certificat ». Règles : `caisse-et-clotures.md`, « Une attestation de l'éditeur par établissement » et « Les données archivées de la caisse ». Aussi L26. Sans attestation dans le texte lu, l'éditeur choisit entre un certificat (NF 525 ou équivalent) et dire aux sociétés que PILIQI ne couvre plus cette preuve.

### L21 · Factures et clôture du jour

- **S026** · Code de la consommation, L. 211-2, L. 217-3, D. 211-6 et D. 211-7 : mention de la garantie légale de conformité et liste des biens qui la portent. Règles : `documents-de-vente.md`, « Garantie légale de conformité (code de la consommation » ; `catalogue.md`, « Garantie légale de conformité à mentionner ». Aussi L24.
- **S027** · Arrêté n° 83-50/A du 03/10/1983, version en vigueur : note due au client, son seuil de 25 € TTC et ses mentions. Règles : `documents-de-vente.md`, « vaut la note due au client » et « Il vaut de même la note ». Aussi L24.
- **S030** · Code de la commande publique, D. 2192-2, R. 2192-10 et R. 2192-11 : mentions d'une facture à une entité publique, délais de paiement de 30, 50 et 60 jours. Règle : `documents-de-vente.md`, « Facture à une entité publique (statut ». Aussi L39.

### L22 · Paiements et crédit

- **S023** (source non officielle) · Code monétaire et financier, L. 112-6 et D. 112-3 (Légifrance), et règlement (UE) 2024/1624, art. 80 (EUR-Lex) : plafonds de 1 000 € et de 10 000 € des espèces ; plafond de l'Union de 10 000 € au 10/07/2027, chaque État gardant un plafond plus bas ; identification dès 3 000 € par les négociants en métaux et pierres précieux, à confronter au livre de police, qui ne garde aucune copie de la pièce. Règles : `paiements-et-avoirs.md`, « Une vente dont le TTC dépasse » ; `livre-de-police-et-occasion.md`, « Un achat de métaux, au poids ». Aussi L24 et L42.
- **S025** · Code de la consommation, L. 214-1 à L. 214-4 : le paiement d'un particulier reçu avant tout devis, sans accord écrit, est-il des arrhes, et son reçu peut-il dire « acomptes » ? Règles : `paiements-et-avoirs.md`, « Paiement reçu avant tout document » ; `documents-de-vente.md`, « Tout versement d'avance d'un particulier ». Aussi L25.
- **S074** (source non officielle) · Code du travail, R. 3262-8 et R. 3262-10, et la loi sur les titres-restaurant adoptée le 14/12/2026, au JO dès sa promulgation : produits payables en 2027, amendes, puis, dès le 01/01/2028, usage le dimanche, plafonds journaliers selon la nature de l'établissement et titre dématérialisé. Règles : `caisse-et-clotures.md`, « Les titres-restaurant et les chèques-vacances », « PILIQI ne contrôle pas les produits » et « Le plafond, les jours exclus ». Aussi L24. Chaque date publiée devient un paramètre daté.

### L24 · Caisse au comptoir

- **S075** · Règlement (CE) n° 974/98, art. 11 (EUR-Lex), et code pénal, R. 642-3 : la limite de cinquante pièces viendrait du règlement, que la règle ne cite pas. Règles : `caisse-et-clotures.md`, « La bulle des espèces dit » ; `paiements-et-avoirs.md`, « Les espèces restent toujours un moyen ».

### L25 · Devis

- **S029** · Code de la consommation, L. 221-1, L. 221-3, L. 221-9, L. 221-10, dont l'exception de l'intervention urgente, L. 221-14, L. 221-18, L. 221-19, L. 221-21, L. 221-25, L. 221-28 et D. 221-5, et arrêté du 24/01/2017 : contrat hors établissement, rétractation et son formulaire, aucun paiement avant sept jours, devis de dépannage à domicile. Règles : `devis.md`, « Devis signé hors de l'établissement (décision » et « Devis de dépannage, réparation ou entretien » ; `integrations-et-paiement-en-ligne.md`, « pas avant le huitième jour ».
- **S032** · Code civil, art. 1359, et décret n° 80-533 : preuve par écrit d'un accord de plus de 1 500 €. Règle : `devis.md`, « au-delà de 1 500,00 € TTC ».

### L28 · Téléchargement des documents par période

- **S286** · BOI-CF-COM-10-10-30, § 260 : ce paragraphe, qui traite du droit de communication de l'administration, fonde-t-il la relecture des droits à chaque téléchargement ? Règle : `developpement.md`, « un fichier reçu se range sous ».
- **S161** (source non officielle) · Code de commerce, L. 123-28 et D. 123-205-1, que citent les règles, quand la page de service-public.gouv.fr (F23266) cite le CGI, art. 286, et le code de commerce, R. 123-203 à D. 123-208-01 : références du livre des recettes et du registre des achats du micro-entrepreneur ; aussi, d'après la même page : regroupement par jour des ventes de moins de 76 € seulement pour les ventes au détail et les services rendus à des particuliers, registre des achats dû en franchise en base. Règles : `emails-audit-fichiers.md`, « Pour une entreprise individuelle au régime micro », « Le livre des recettes distingue » et « Le livre des recettes porte ».
- **S067** · BOI-BNC-DECLA-20-30 (bofip.impots.gouv.fr) : livre des recettes du micro-BNC d'un professionnel tenu au secret, un renvoi à la place du nom du client ; le trimestre, la distinction des ventes et des services et l'identité du client sont lus sur le BOFiP (BOI-BIC-DECLA-30-30, § 20 et 30 ; BOI-CF-CPF-10, § 130 ; BOI-BNC-DECLA-10-20, § 10 à 30). Règle : `emails-audit-fichiers.md`, « Le livre des recettes distingue ».

### L29 · Tableau de bord de l'établissement

- **S086** · CGI, art. 1727 et 1728 : intérêt de retard de 0,20 % par mois et majoration de 10 %. Règles : `tableau-de-bord.md`, « au réel normal, qui y voit » ; `tva-exigible-et-regimes.md`, « Pour une TVA due, le message ». Aussi L35.
- **S281** · Code de commerce, L. 123-12 : inventaire au moins une fois tous les douze mois. Règle : `tableau-de-bord.md`, « l'inventaire onze mois après ».

### L31 · Hébergement et taxe de séjour

- **S024** (source non officielle) · Code général des collectivités territoriales, L. 2333-26 à L. 2333-47 (dont L. 2333-30 et L. 2333-38), R. 2333-43 et R. 2333-44 : tarifs, taux des hébergements non classés et leur plafond, intérêt de 0,20 % par mois du reversement en retard, tarifs transmis à la DGFiP et catalogue annuel ; les taxes additionnelles et le taux de 1 % à 5 % sont confirmés (collectivites-locales.gouv.fr). Règles : `hebergement-chantiers-location.md`, « Taxe de séjour au réel (établissement » ; `tableau-de-bord.md`, « Reversement en retard depuis le » ; `outillage.md`, « Référentiels du site (décision de Claude ».
- **S034** · Codes fiscaux de Saint-Barthélemy et de Saint-Pierre-et-Miquelon (sites des collectivités) : taxe de séjour de 5 % des nuitées. Règle : `territoires-et-ventes-hors-de-france.md`, « Saint-Barthélemy et Saint-Pierre-et-Miquelon : aucune ».

### L32 · Chantiers

- **S020** · BOI-TVA-LIQ-30-20-90-40, § 170 : travaux d'urgence, mention du prestataire au taux de 10 % seulement, ou aussi à 5,5 % ; le reste des travaux dans un logement est confirmé (version du 09/09/2026). Règle : `hebergement-chantiers-location.md`, « des travaux d'urgence, case ».
- **S031** · Code des assurances, L. 243-2 et A. 243-3 : attestation d'assurance décennale jointe au devis et à la facture, garantie des chantiers ouverts pendant sa validité. Règles : `hebergement-chantiers-location.md`, « Un devis ou une facture qui porte » et « L'attestation jointe est celle en vigueur ».

### L34 · Charges

- **S077** · CGI, ann. IV, art. 28-00 A (Légifrance), et BOI-TVA-DED-30-30-50, § 90 et 100 : plafond de 73 € TTC des cadeaux, par objet et par an pour un même bénéficiaire ; ni « par nature d'article » ni une « limite légale (100 €, indexée) » ne sont dans le BOFiP lu. Règles : `charges-et-tva.md`, « Cadeaux : la ligne demande » et « Le seuil est un paramètre daté ».
- **S085** · CGI, ann. II, art. 207 (cinq et vingt ans), 208, I (délai de deux ans), 242-0 E et 242-0 G ; CIBS, L. 223-12 à L. 223-16 et L. 226-7 ; BOI-TVA-DED-30-30-20 (GPL et gaz naturel à 50 %, électricité de recharge à 100 %) ; CGI, art. 991 (taxe sur les conventions d'assurance). Règles : `charges-et-tva.md`, « carburant d'un véhicule exclu » et « Assurances (décision de Claude » ; `prorata-et-credit-de-tva.md`, « Le prorata d'une année civile » et « Chaque immobilisation d'une société mixte » ; `tva-exigible-et-regimes.md`, « Lignes de la CA3 en cours ». Aussi L35.
- **S289** · CGI, ann. IV, art. 6 B, et BOI-BAREME-000001 : barème kilométrique de l'année et majoration de 20 % des véhicules 100 % électriques. Règle : `outillage.md`, « Ils tiennent aussi le barème kilométrique ».

### L35 · TVA de la société

- **S061** · CGI, art. 287, et ses articles de l'annexe II, ou leurs articles du CIBS (Légifrance, impots.gouv.fr) : exercice décalé passé au trimestriel, la première CA3 couvre-t-elle le reste du trimestre civil en cours (juin seul pour une clôture au 31/05) ? Règles : `tva-exigible-et-regimes.md`, « Exercice ouvert en 2026 et clos » et « la première CA3, au titre ».
- **S092** · Notice de la CA3 (formulaire n° 3310-CA3, notice n° 50449, millésime 2027, impots.gouv.fr) et CGI, art. 287, 1 : lignes des quatre cas d'autoliquidation (A2, A3, B2, B4, 17, 19 et 20) ; la CA3 déclare toutes les opérations de sa période. Règles : `charges-et-tva.md`, « L'autoliquidation se choisit parmi quatre » ; `declaration-de-tva.md`, « Ventes faites hors de PILIQI ». Aussi L60.

### L37 · Écritures de la société et export comptable

- **S083** · LPF, A. 47 A-1, dont VI et XII (Légifrance), et BOI-CF-IOR-60-40-20, § 410 : séparateur des champs, codage des caractères, séparateur décimal, code de l'établissement, tableaux d'une comptabilité de trésorerie ; les dix-huit champs, le champ vide, `EcritureLet`, `DateLet` et le nom du fichier sont confirmés (§ 70, 210, 240 et 370). Règles : `comptabilite.md`, « Un FEC par exercice clos » ; `production-comptable-du-cabinet.md`, « FEC de la société, quel que soit ». Aussi L65.

### L38 · Connexion SUPER PDP et annuaire

- **S080** (source non officielle) · CGI, art. 1737, III et IV bis, et 1788 D, décret n° 2022-1299 et les dates de la facture électronique (Légifrance, impots.gouv.fr) : réception au 01/09/2026 pour toutes ; émission au 01/09/2026 pour les grandes entreprises et les ETI, au 01/09/2027 pour les autres ; catégorie de l'entreprise ; amendes de 50 € par facture et de 500 € par transmission, au plus 15 000 € par an. Règles : `facture-electronique.md`, « Émission obligatoire (décision de Claude » et « L'aide de la connexion dit les sanctions ». Aussi L39 à L41.

### L42 · Livre de police et rachats

- **S087** · Code pénal, R. 321-1 à R. 321-12, R. 633-1, R. 633-2 et R. 635-4 : déclaration d'un déménagement, inscription et ses mentions, étiquette de l'objet, récépissé, vente par un mineur. Règles : `livre-de-police-et-occasion.md`, « Chaque inscription dit la nature » et « Le numéro d'ordre s'imprime » ; `societe-et-etablissements.md`, « la déclaration du déménagement au commissariat ».
- **S162** · Code de commerce, L. 834-1 et L. 834-6 (avant le 01/07/2025, CGI, art. 537), et CGI, ann. IV, art. 56 J et suivants : registre des métaux précieux ; une réponse ministérielle (JO) admettrait que le livre de police vaut ce registre. Règle : `activites-et-limites.md`, « qui détient de l'or, de l'argent ».

### L43 · Objets d'occasion et TVA sur la marge

- **S088** · BOI-TVA-SECT-90-20-20 : globalisation de la marge, prix d'achat d'un objet d'un lot hétérogène réputé égal à son prix de vente TTC ÷ (2 + taux). Règle : `livre-de-police-et-occasion.md`, « Un lot hétérogène, dont la nature ». Aussi L44.

### L45 · Guichet unique OSS

- **S035** · CIBS, L. 232-16 (ancien CGI, art. 258 A) : seuil de 10 000 € HT des ventes à distance dans l'Union et des services électroniques, apprécié sur deux années. Règle : `territoires-et-ventes-hors-de-france.md`, « Vente à distance dans l'Union (décision ». Les autres lois du lot sont dans `guichet-unique-oss.md`, « Lois à relire avant le lot ».

### L46 · Inscription et vérification du cabinet

- **S232** · Décret n° 2012-432, art. 147, 148, 151, 151-2, 151-3, 154, 4°, 163 et 168 ; arrêté qui agrée la norme professionnelle NP 2300 de l'Ordre, à citer avec elle ; code du travail, L. 3243-2 ; CGI, art. 99. Règles : `equipe-du-cabinet.md`, « Lettre de mission (décision de Claude » ; `missions-du-cabinet.md`, « Paie (décision de Claude, option » ; `production-comptable-du-cabinet.md`, « d'un dossier au régime de la déclaration contrôlée ». Aussi L47, L71 et L76.

### L47 · Équipe du cabinet

- **S228** (source non officielle) · Code monétaire et financier, L. 561-12 (Légifrance), et règlement (UE) 2024/1624, art. 77 (EUR-Lex), applicable au 10/07/2027 : conservation de cinq ans des pièces de la vigilance, prolongation demandée par l'autorité de contrôle (cinq ans au plus) et procédure pendante, que la règle ne dit pas. Règle : `equipe-du-cabinet.md`, « se garde cinq ans après la fin ». Aussi **S309** (source non officielle) · Code monétaire et financier, L. 561-9, L. 561-10 (modifié par la loi n° 2025-1249 du 22/12/2025), L. 561-10-1, L. 561-10-2 et R. 561-12 (Légifrance), NPLAB (référentiel normatif de l'Ordre) et règlement (UE) 2024/1624, art. 26, § 2, et 90 : niveaux de risque, vigilance renforcée en cas de risque élevé (L. 561-10-1 ou L. 561-10-2 : lequel ?), mesures complémentaires (personne politiquement exposée, pays listé), revue au plus tous les ans ou tous les cinq ans à partir du 10/07/2027 ; la désignation du responsable du dispositif vaut-elle l'habilitation de la NPLAB, § 35 ? Règles : `equipe-du-cabinet.md`, « Le niveau de risque se choisit » et « Un dossier en « Vigilance renforcée » ».

### L54 · Plan comptable, tiers et journaux (M02)

- **S082** · Règlement ANC n° 2014-03 (plan comptable général) à jour (anc.gouv.fr, Légifrance) : chaque article cité, dont 1011-2, 1011-5, 1021-1, 1021-2, 1031-1 à 1031-4, 1032-1, 1032-2, 1213, 1214-46, 1214-47, 1221-60, 1222-70, et 811-7, à la forme de l'ancienne numérotation. Règles : `comptabilite.md`, « Chaque mois de l'exercice se fige » et « Pièce et validation d'une écriture saisie » ; `production-comptable-du-cabinet.md`, « Ses mois sont ceux de la société ». Aussi le lot de la comptabilité de la société, pour chaque « PCG, art. » de `comptabilite.md` et de `comptabilite-cloture-banque-et-tresorerie.md`.

### L68 · Approbation et dépôt au greffe (M16)

- **S229** · Code de commerce, L. 223-26, L. 223-27, L. 223-31, L. 225-100, L. 227-1 et L. 227-9 : délai d'approbation des comptes de six mois, et celui d'une SAS à plusieurs associés. Règle : `missions-du-cabinet.md`, « Approbation des comptes et décisions des associés ».
- **S230** · Code de commerce, R. 221-3 (procès-verbaux d'une SNC ; R. 223-24 pour une SARL, R. 225-106 pour une SA) et L. 123-33 (guichet unique), code monétaire et financier, L. 561-46 (registre des bénéficiaires effectifs) : chaque renvoi fonde-t-il la phrase qui le cite ? Règles : `missions-du-cabinet.md`, « PILIQI ne tient pas les registres légaux » et « Les formalités (dépôt des comptes ». Aussi L72.

### L71 · Social et paie (M19)

- **S220** · Code de la sécurité sociale, R. 133-14 et R. 243-6 (Légifrance), et net-entreprises.fr : la DSN se dépose-t-elle chaque mois, même sans salaire versé (DSN « néant ») ? Les échéances du 5 et du 15 sont confirmées (service-public.gouv.fr, F34059). Règle : `missions-du-cabinet.md`, « DSN (décision de Claude ».

### L72 · Juridique des sociétés (M20)

- **S223** · CGI, art. 117 quater, 242 ter et 1671 C, et ann. III, art. 49 D : IFU au plus tard le 15 février ; le délai de la déclaration 2777 est confirmé (impots.gouv.fr). Règle : `missions-du-cabinet.md`, « la déclaration 2777 et son paiement ». Aussi L74.
- **S224** (source non officielle) · Code de la sécurité sociale, L. 131-6 et L. 136-3 (Légifrance), et notice des revenus des travailleurs indépendants (urssaf.fr) : dividendes soumis aux cotisations au-delà de 10 % du capital, des primes d'émission et des comptes courants d'associé, ceux du conjoint, du partenaire de PACS et des enfants mineurs non émancipés compris, que le message de la règle ne compte pas. Règle : `missions-du-cabinet.md`, « Pour un dirigeant travailleur indépendant ». Aussi L74. Aussi **S308** (source non officielle) · Code de commerce, L. 232-12, L. 232-17 et R. 232-17 (Légifrance), et PCG, art. 1211-12, 1214-44, 1214-45, 821-1 et 822-1 (recueil de l'ANC) : acompte sur un bilan certifié par un commissaire aux comptes, au plus le bénéfice de ce bilan, décidé par le gérant, le conseil d'administration ou le directoire ; répétition seulement si la distribution était irrégulière et que l'associé le savait ou ne pouvait l'ignorer ; la ligne de la liasse qui reprend `1209` est à vérifier. Règles : `missions-du-cabinet.md`, « L'acompte sur dividende, décidé par » ; `comptabilite-cloture-banque-et-tresorerie.md`, « `1209` « Acomptes sur dividendes » gardant ».

### L80 · Données personnelles et conservation

- **S170** · RGPD (règlement (UE) 2016/679), art. 5, 12, 14, 15, 17 à 21, 28, 30, 33, 37 et 87, et décision d'exécution (UE) 2021/915, clauses 7.7 (option 2), 9.2 et 10, d (EUR-Lex). Règles : `donnees-personnelles.md`, « Contrat de sous-traitance (décision de Claude » ; `equipe-du-cabinet.md`, « PILIQI est le sous-traitant de chaque ».

### L82 · Intégrations externes

- **S268** · Code de commerce, L. 441-9, I, et L. 441-10 : un paiement est-il réalisé quand les fonds sont à la disposition du bénéficiaire ? Aucune source lue ne le dit. Règles : `integrations-et-paiement-en-ligne.md`, « Le paiement s'enregistre quand le prestataire » ; `abonnements.md`, « à la date où les fonds ». Aussi L83.
- **S282** · Code monétaire et financier, L. 314-1, III, 7°, et L. 521-2, et directive (UE) 2015/2366, art. 3, j : PILIQI reste hors des services de paiement seulement si l'argent va directement au compte de la société chez son prestataire. Règle : `integrations-et-paiement-en-ligne.md`, « Hors des services de paiement ».
- **S283** · Code monétaire et financier, L. 112-12, et directive (UE) 2015/2366, art. 62, § 4 : aucun frais pour l'usage d'un moyen de paiement. Règle : `integrations-et-paiement-en-ligne.md`, « Le lien ne propose jamais que ».
- **S284** · Code monétaire et financier, L. 133-24, et CNIL, délibération n° 2018-303, art. 4.2 : contestation sous treize mois, données de carte gardées 13 mois, 15 mois en débit différé. Règle : `integrations-et-paiement-en-ligne.md`, « se lisent encore quinze mois ».
- **S257** · Conditions de Stripe Connect, un contrat et non une loi, dont la seule source est Stripe (stripe.com, conditions « Stripe Connect » de la plateforme) : clause « France » 9.1 (stripe.js sur les pages où le client paie) et conditions « Infrastructure », art. 3.3 (la plateforme répond de ce qui se fait avec ses clés), 3.4 (les conditions de PILIQI disent ce qu'il lit et fait sur le compte connecté et l'y autorisent) et 4.2 (la société peut retirer l'accès à tout moment) ; l'éditeur les relit avant la mise en production ; PILIQI charge stripe.js à l'adresse `/v3/` que nomme la clause, sur la seule page publique du lien de paiement, avec l'accord du client ; se relisent aussi, au lot qui le code, l'article 82 de la loi n° 78-17, les lignes directrices et la recommandation de la CNIL du 17/09/2020 (§ 38, 48 et 49), sa FAQ des cookies (questions 16 et 17 : traceurs contre la fraude, CAPTCHA) et, s'il est adopté, l'article 88 a du RGPD que propose le « Digital Omnibus » (COM(2025) 837), qui exempterait de consentement les traceurs nécessaires à la sécurité d'un service demandé. Règles : `integrations-et-paiement-en-ligne.md`, « Stripe.js se charge sur la seule page » ; `integrations-et-paiement-en-ligne.md`, « Les conditions générales de PILIQI disent ». Aussi L84.

### L83 · Abonnements

- **S156** · CGI, art. 259, 1°, 294 et 296, ou leurs articles du CIBS, et BOI-TVA-GEO-20-40 dans sa dernière version : 8,5 % dû par l'éditeur sur ses factures aux sociétés de Guadeloupe, de Martinique et de La Réunion (confirmé par la version du 18/01/2023) ; Guyane et Mayotte hors du champ de la TVA (art. 294). Règle : `abonnements.md`, « TVA : la ligne de chaque ».
- **S158** · CGI, art. 289, I, 1, a et c, ou leurs articles du CIBS, et BOI-TVA-DECLA-30-20-10-10, § 120 : une facture d'acompte qui couvre tout le prix de l'année dispense-t-elle de la facture de la prestation ? Règle : `abonnements.md`, « elle est la facture d'un acompte ». Si la loi exige la facture de la prestation, la question va à l'éditeur, dont la décision dit le contraire.
- **S159** · CGI, ann. II, art. 242 nonies A, ou l'article qui le reprend au 01/01/2027, et code de commerce, L. 441-9 : chaque mention des factures de PILIQI, une par une. Règle : `abonnements.md`, « Mentions : celles de l'article ».
- **S169** · Code civil, art. 1119, 1127-1 à 1127-3, 1165, 1171, 1211, 1219, 1220, 1224 à 1226 et 1229 ; code de commerce, L. 123-22, L. 441-1, L. 441-9 et L. 442-1 ; code monétaire et financier, L. 133-24 et L. 133-25-1 ; LPF, L. 102 B : contrat d'abonnement, prix, fin, paiement et conservation, relus avec le prestataire d'encaissement retenu. Règles : `abonnements.md`, « il dure sans terme fixé » et « Sans faute de la société, l'éditeur » ; `abonnements-formules.md`, « Les conditions générales, acceptées avant ».

### L84 · Administration de l'éditeur

- **S167** · Directive (UE) 2022/2555 (NIS 2), art. 2 et 3 (EUR-Lex), et loi relative à la résilience des infrastructures critiques et au renforcement de la cybersécurité, adoptée le 15/12/2026, au JO dès sa promulgation : entités visées, seuil des petites entreprises, désignation. Règle : `administration-de-l-editeur.md`, « NIS 2 ne s'applique pas ». Aussi L87. La loi se lit dès sa promulgation, comme la règle le dit.

### L88 · Mise en ligne et démonstration publique

- **S276** (source non officielle) · Loi n° 2004-575 du 21/06/2004, art. 1-1 et 19, dans leur version en vigueur (l'art. 1-1 viendrait de la loi n° 2024-449) : mentions légales du site. Règle : `ecrans.md`, « Les mentions légales donnent les mentions ».

### Comptabilité de la société (lot à créer au plan)

- **S089** · Code de commerce, D. 123-200, version en vigueur : seuils de la catégorie de la société pour ses comptes annuels. Règle : `comptabilite-cloture-banque-et-tresorerie.md`, « PILIQI propose la catégorie de la société ».
- **S067** · Code de commerce, L. 123-12, L. 123-19, L. 123-25 à L. 123-28, R. 123-203, R. 123-204 et R. 123-208 (Légifrance) : comptabilité après le régime micro, allègements du régime réel simplifié, annexe ; PCG (règlement ANC n° 2014-03) : compte de l'écart du bilan d'ouverture d'une entreprise individuelle (`101` ou `108`) ; BOI-BIC-AMT-10-30-30-10, § 470, appliqué au passage du micro au réel en BIC. Règles : `comptabilite-cloture-banque-et-tresorerie.md`, « une entreprise individuelle qui quitte le régime micro en a toujours un » et « Il prépare, en PDF et en tableur » ; `regime-micro-et-reel.md`, « Régime réel, ce qui se tient dès cette date ». Aussi : CGI, art. 286, II, 1 (Légifrance), lu par le BOFiP seulement : registre des achats de biens et de services en franchise en base (QW15-20, `emails-audit-fichiers.md`, « Le livre des recettes porte »).

### Méthodes du cabinet (lots L47, L55, L57, L63 et L69)

- **W22-1** (source non officielle) · Arrêté du 30/05/2024 portant agrément de la norme professionnelle de management de la qualité de l'Ordre (Bulletin officiel ou Journal officiel), qui remplace la NPMQ agréée le 01/09/2016 : supervision, revue des dossiers, documentation et délais. Règle : `methodes-du-cabinet.md`, « Visas de la révision ».
- **W22-2** · Décret n° 2012-432, art. 150 (rédaction du décret n° 2022-1732) et 151, sur Légifrance, et arrêté qui agrée la norme professionnelle NP 2300 (§ 8, 11 à 16, A4, A6 à A9) : contenu de la lettre de mission, diligences, dossier de travail. Règles : `methodes-du-cabinet.md`, « Modèles de lettres de mission » et « Feuille maîtresse d'un cycle ».
- **W22-3** · CGI, art. 271, II, 1, a, relu avec le CIBS : déduction de la TVA subordonnée à la facture. Règle : `methodes-du-cabinet.md`, « Une règle ne propose jamais de TVA ».
- **W28-1** (source non officielle) · Ordonnance n° 45-2138 du 19/09/1945, art. 2 et 24, dans sa version d'aujourd'hui sur Légifrance (lue seulement dans sa version en vigueur au 10/01/2022) ; code de déontologie des experts-comptables (décret n° 2012-432) après les décrets n° 2025-483 et n° 2025-506 ; code de la consommation, L. 616-1 : honoraires exclusifs de toute rémunération indirecte d'un tiers, honoraire lié à un résultat, médiateur de la consommation. Règles : `production-comptable-du-cabinet.md`, « Honoraires à facturer » ; `equipe-du-cabinet.md`, lettre de mission ; et la gratuité des cabinets (`abonnements-formules.md`, aussi W30-8 de `lois-a-relire-suite.md`).
- **W29-1** (source non officielle) · Ordonnance n° 45-2138, art. 18, 20 et 22, et décret n° 2012-432, art. 151, 151-2, 153, 154 et 158 à 163, dans leur version d'aujourd'hui sur Légifrance (lus seulement dans les recueils de l'Ordre de 2024), avec les décrets n° 2025-483 et n° 2025-506 (ce dernier non lu, à confirmer), qui les ont peut-être changés ; code de la consommation, L. 111-2 et R. 111-2 (connus par extrait) : titre et mention du tableau d'un cabinet radié ou suspendu, et facture de son travail d'avant ; mention qu'une association de gestion et de comptabilité peut porter (art. 153 : une faculté) ; mandat de recevoir, conserver ou délivrer des fonds et ses exceptions (art. 22), et le point à trancher, lecture d'un relecteur : une avance du cabinet sur ses propres fonds (greffe, annonces légales) se refacture-t-elle en débours ? ; lettre du tiers de confiance (art. 151-2) ; à un client particulier, avant le contrat, numéro de TVA, assureur ou garant, ses coordonnées et la couverture géographique de l'assurance ; honoraires contestés et confrère qui reprend un client. Règles : `production-comptable-du-cabinet.md`, « La facture d'honoraires est une facture ordinaire » (mention de l'Ordre) et « Débours et frais d'une facture d'honoraires » (sommes que le cabinet paie pour son client) ; `equipe-du-cabinet.md`, « Lettre de mission » (informations à donner à un client particulier avant le contrat) ; `missions-du-cabinet.md`, « Foyer fiscal d'un dirigeant » (télétransmission).

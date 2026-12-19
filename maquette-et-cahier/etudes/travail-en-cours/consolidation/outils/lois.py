"""Écrit nouveau/lois-a-relire.md depuis les données ci-dessous et vérifie chaque ancre."""
import json
import os
import re
import sys

RULES = '/home/user/piliqiediteur/.claude/rules'
NOUVEAU = '/tmp/claude-0/s/776445562285/scratchpad/consolidation/nouveau'
SYN = '/tmp/claude-0/s/776445562285/scratchpad/audit-regles/synthese.json'
SORTIE = os.path.join(NOUVEAU, 'lois-a-relire.md')

LOTS = [
    ('L02', 'Calendrier et instants'),
    ('L05', "Journal d'audit"),
    ('L10', 'Paramètres fiscaux et régime de TVA'),
    ('L14', 'Fournisseurs de la société'),
    ('L16', 'Calcul des ventes'),
    ('L17', "Factures d'achat, produits et grand livre du stock"),
    ('L19', "Inventaire d'ouverture et prix de vente"),
    ('L20', 'Registre signé et journal des événements'),
    ('L21', 'Factures et clôture du jour'),
    ('L22', 'Paiements et crédit'),
    ('L24', 'Caisse au comptoir'),
    ('L25', 'Devis'),
    ('L28', 'Téléchargement des documents par période'),
    ('L29', "Tableau de bord de l'établissement"),
    ('L31', 'Hébergement et taxe de séjour'),
    ('L32', 'Chantiers'),
    ('L34', 'Charges'),
    ('L35', 'TVA de la société'),
    ('L37', 'Écritures de la société et export comptable'),
    ('L38', 'Connexion SUPER PDP et annuaire'),
    ('L42', 'Livre de police et rachats'),
    ('L43', "Objets d'occasion et TVA sur la marge"),
    ('L45', 'Guichet unique OSS'),
    ('L46', 'Inscription et vérification du cabinet'),
    ('L47', 'Équipe du cabinet'),
    ('L54', 'Plan comptable, tiers et journaux (M02)'),
    ('L68', 'Approbation et dépôt au greffe (M16)'),
    ('L71', 'Social et paie (M19)'),
    ('L72', 'Juridique des sociétés (M20)'),
    ('L80', 'Données personnelles et conservation'),
    ('L82', 'Intégrations externes'),
    ('L83', 'Abonnements'),
    ('L84', "Administration de l'éditeur"),
    ('L88', 'Mise en ligne et démonstration publique'),
    ('COMPTA', 'Comptabilité de la société (lot à créer au plan)'),
]

# Chaque élément : id, lot, prive, texte (ce qui se relit, la source, le point), regles [(fichier, [ancres])],
# aussi (autres lots), suite (ce que fait le lot, quand ce n'est pas la règle commune seule).
E = []


NONOFF = {'S014', 'S022', 'S023', 'S024', 'S073', 'S074', 'S080', 'S224', 'S228', 'S276'}


def el(sid, lot, texte, regles, aussi='', suite='', prive=False):
    E.append(dict(id=sid, lot=lot, texte=texte, regles=regles, aussi=aussi, suite=suite, prive=sid in NONOFF))


# L02
el('S288', 'L02',
   "Directive 2000/84/CE, art. 2, 3 et 6 (EUR-Lex), et décret n° 2017-292 du 06/03/2017 (Légifrance) : dates et heure du changement d'heure, outre-mer hors de la directive, Saint-Pierre-et-Miquelon aux dates de l'Amérique du Nord.",
   [('outillage.md', ["Heure répétée : le journal des événements", "Sources : directive 2000/84/CE"])])
# L05
el('S171', 'L05',
   "CNIL, délibération n° 2021-122, § 8 (Légifrance ou cnil.fr) : journaux du système effacés un an après leur écriture ; décret n° 2019-341, art. 2 : numéro de sécurité sociale ; ordonnance n° 45-2138, art. 21 : secret professionnel du cabinet.",
   [('administration-de-l-editeur.md', ["Les journaux du système ne portent"]),
    ('donnees-personnelles.md', ["le numéro de sécurité sociale des salariés"]),
    ('connexion-et-securite.md', ["le rappel du secret professionnel"]),
    ('echanges-cabinet-client.md', ["se gardent dix ans à compter"])],
   aussi='L47 et L80')
# L10
el('S014', 'L10',
   "CIBS, parties législative et réglementaire, dans leur version au 01/01/2027, et tables de concordance de l'ordonnance n° 2025-1247 modifiée par l'ordonnance n° 2026-671 (Légifrance ; BOI-ANNX-000514) : chaque article du CIBS imprimé dans une mention ou cité dans une aide, dont L. 112-5, L. 211-7, L. 211-85, L. 211-92, L. 213-12 à L. 213-14, L. 213-87 à L. 213-89, L. 213-98, L. 213-100, L. 213-151 à L. 213-153, L. 213-158, L. 213-165, L. 213-260, L. 213-262 à L. 213-264, L. 214-2, L. 214-3, L. 214-6, L. 231-21, L. 231-35, L. 233-3 et L. 255-10 ; l'entrée en vigueur au 01/01/2027 et la tolérance du CGI jusqu'au 30/06/2028 sont confirmées (BOI-RES-TVA-000253).",
   [('documents-de-vente.md', ["Les mentions qui citent un fondement", "Les aides et les messages citent"]),
    ('prix-et-tva.md', ["Le taux de TVA se choisit"]),
    ('societe-et-etablissements.md', ["Plafonds : 85 000 € l'année précédente"]),
    ('outillage.md', ["Les mentions des factures citent"]),
    ('abonnements.md', ["Mentions : celles de l'article"])],
   aussi='L16, L21 et L83, pour les factures de PILIQI',
   suite="Le lot relit de même chaque autre article du CIBS que citent les règles (recherche de `CIBS|L\\. ?2[0-9]{2}-[0-9]` dans `.claude/rules/`, hors les articles d'un autre code).")
el('S010', 'L10',
   "Article du CIBS qui reprend l'art. 297 du CGI (L. 213-152 selon la règle) et BOI-TVA-GEO-10-10, § 10 et 20 : taux d'un bien vendu par un établissement de Corse et expédié hors de Corse ; vente « départ » de la métropole continentale à un acheteur de Corse qui emporte le bien, avec son attestation.",
   [('prix-et-tva.md', ["Ce territoire est celui de l'établissement", "porte la case « Livraison ou exécution en Corse »"])],
   aussi='L16')
el('S017', 'L10',
   "BOI-TVA-CHAMP-20-60-10, BOI-TVA-GEO-10-10 et les articles des taux du CIBS : un taux de 0 % existe-t-il en métropole continentale et en Corse, ou seulement des exonérations, chacune avec son fondement ?",
   [('prix-et-tva.md', ["Métropole continentale : 20 %, 10 %", "Corse : 20 %, 13 % (produits pétroliers)", "0 % se choisit seulement avec son fondement"])],
   aussi='L16')
el('S033', 'L10',
   "Code général des impôts de Saint-Martin, art. 251 à 254, 253, II, 4°, 257 et 264, et formulaire 46460 (site de la collectivité de Saint-Martin) : taux de 4 % et de 2 %, motifs sans TGCA, hébergement et résidence de plus de 90 jours, exigibilité et option pour les débits, mentions.",
   [('territoires-et-ventes-hors-de-france.md', ["Saint-Martin : chaque ligne porte", "Une expédition hors de Saint-Martin sans TGCA"])],
   aussi='L16')
el('S072', 'L10',
   "Loi n° 2025-127 du 14/02/2025, art. 38 (JO), et CGI, art. 287, dans sa version au 01/01/2027, ou l'article du CIBS qui le reprend : date d'effet du passage d'office au mensuel quand le seuil de l'année en cours est dépassé ; les seuils et la fin du régime simplifié sont confirmés (impots.gouv.fr, actualité du 22/09/2026).",
   [('tva-exigible-et-regimes.md', ["Au réel normal, il se choisit"]),
    ('societe-et-etablissements.md', ["le régime simplifié d'imposition n'existe plus"])],
   aussi='L35')
el('S153', 'L10',
   "BOI-TVA-DECLA-40-20 et BOI-TVA-DECLA-40-30 : plafonds de la franchise des avocats, des auteurs et des artistes-interprètes (50 000 € et 55 000 €, 35 000 € et 38 500 €) ; les plafonds généraux sont confirmés (BOI-TVA-DECLA-40-10-10, version du 01/07/2026).",
   [('societe-et-etablissements.md', ["Plafonds : 85 000 € l'année précédente"])])
el('S154', 'L10',
   "BOI-TVA-DECLA-40-10-10, § 290 et 295, et CIBS, L. 233-13 : l'année du début se compte-t-elle sur 365 jours même quand elle est bissextile (la règle dit « sur ceux de l'année ») ? La deuxième année, le plafond de l'année précédente est-il celui de la première, proratisé, ou le plafond entier ? Le prorata aux jours d'activité est confirmé (§ 290).",
   [('societe-et-etablissements.md', ["L'année du début d'activité, chaque plafond", "Au plafond de l'année précédente"])])
el('S168', 'L10',
   "CGI, art. 293 F, ou l'article du CIBS qui le reprend : durée de l'option d'une entreprise en franchise pour payer la TVA, sa reconduction et sa dénonciation.",
   [('societe-et-etablissements.md', ["Option d'une entreprise en franchise"])])
el('S172', 'L10',
   "CGI, art. 256 C et ses articles de l'annexe II, ou l'article du CIBS qui le reprend (L. 234-2 selon la règle) : entrée dans un assujetti unique au 1er janvier.",
   [('societe-et-etablissements.md', ["membre d'un assujetti unique"])])
# L14
el('S287', 'L14',
   "Règlement (UE) n° 260/2012, art. 5 quater, ajouté par le règlement (UE) 2024/886 (EUR-Lex) : vérification du bénéficiaire d'un virement ; CGI, ann. II, art. 242 nonies A : il porte les mentions des factures et ne semble pas fonder la règle du compte d'un fournisseur.",
   [('catalogue.md', ["Le compte est un IBAN"])],
   aussi='L79')
# L16
el('S019', 'L16',
   "CIBS, L. 213-158 et les autres articles des taux de la Corse, et BOI-TVA-GEO-10-10 : à emporter en Corse, 10 % pour un plat ou une boisson à consommer tout de suite et 20 % pour l'alcool ; les autres taux de la Corse sont confirmés (BOFiP, version du 20/11/2024).",
   [('prix-et-tva.md', ["Corse : sur place, 10 % pour tout"])],
   aussi='L30')
el('S028', 'L16',
   "Code de la propriété intellectuelle, L. 311-4, R. 311-9 et R. 311-10, et décision n° 23 de la commission de la copie privée du 12/01/2023 (JO) : rémunération pour copie privée, sa mention sous la ligne, barème des appareils reconditionnés.",
   [('documents-de-vente.md', ["Une ligne qui porte une éco-contribution"]),
    ('catalogue.md', ["Sur la fiche d'un objet d'occasion"])])
el('S036', 'L16',
   "CGI, art. 262, I, 2°, d, et CIBS, L. 213-12, 2°, et L. 213-15 : détaxe au-delà de 100 € TTC, tickets sur trois jours au plus, visa au plus tard le dernier jour du troisième mois.",
   [('territoires-et-ventes-hors-de-france.md', ["Un bordereau désigne un ou plusieurs tickets", "la vente devient une exportation exonérée"])],
   aussi='L21')
el('S278', 'L16',
   "Code de la consommation, L. 112-1-1 : prix de référence d'une réduction, le plus bas des 30 derniers jours, et l'exception des produits périssables menacés d'altération rapide, que la règle ne dit pas.",
   [('catalogue.md', ["prix de référence d'une annonce de réduction"])])
el('S280', 'L16',
   "Loi n° 81-766 du 10/08/1981, art. 1 : prix d'un livre entre 95 % et 100 % du prix fixé par l'éditeur.",
   [('catalogue.md', ["Remise de fidélité : dans les formules"])])
# L17
el('S015', 'L17',
   "Articles du CIBS de l'acquisition intracommunautaire (L. 214-3, 2°, selon la règle) et de l'autoliquidation à l'importation (anciens art. 287 et 293 A du CGI), et L. 213-77 avec l'arrêté qu'il prévoit (JO) : exigibilité au plus tard le 15 du mois qui suit la livraison, TVA à l'importation due et déductible au mois de la déclaration, taux de change d'une acquisition dès le 01/01/2027.",
   [('achats-et-stock.md', ["Acquisition intracommunautaire : la facture", "Importation : l'achat porte", "Monnaie : une facture en monnaie"])],
   aussi='L35',
   suite="Tant que l'arrêté n'est pas publié, le taux de change d'une acquisition se soumet à l'éditeur, avec la proposition de la relecture : le dernier taux de la Banque centrale européenne au jour de l'exigibilité (directive 2006/112/CE, art. 91, 2).")
el('S037', 'L17',
   "CGI, ann. II, art. 207, VI, CGI, art. 273 septies D, et BOI-TVA-DED-60-30, § 20 à 70, ou les articles du CIBS qui les reprennent : reversement de la TVA déduite des unités sorties, dispense des dons, démarque et destruction.",
   [('achats-et-stock.md', ["TVA à reverser : la TVA déduite"])],
   aussi='L78')
el('S279', 'L17',
   "Code de la consommation, L. 112-1, et arrêté du 16/11/1999 : prix à l'unité de mesure, dont l'obligation détaillée est dans l'arrêté, à citer avec L. 112-1.",
   [('catalogue.md', ["sa quantité nette et son unité de mesure", "Étiquettes de prix (décision de Claude"])],
   aussi='L78')
# L19
el('S022', 'L19',
   "Code de commerce, L. 442-5 (Légifrance), lois n° 2023-221 du 30/03/2023 et n° 2025-337 du 14/04/2025 (JO) : seuil de revente à perte, coefficient de 1,10 des denrées alimentaires et des aliments pour animaux de compagnie jusqu'au 15/04/2028, fruits et légumes frais exclus ; seuil légal minoré des autres avantages financiers, que PILIQI ne voit pas.",
   [('prix-et-tva.md', ["Seuil de revente à perte (Code de commerce"])],
   prive=True)
# L20
el('S073', 'L20',
   "CIBS, L. 216-40, et CGI, art. 1770 duodecies, dans leur version au 01/01/2027, loi n° 2026-534 du 25/06/2026 et son décret d'application (JO), BOI-TVA-DECLA-30-10-30 et BOI-LETTRE-000242 : l'attestation individuelle de l'éditeur vaut-elle encore après le 31/12/2026, ou seul le certificat d'un organisme accrédité ? Jusqu'au 31/12/2026, elle est confirmée (loi n° 2026-103, art. 125 ; ACTU-2026-00073).",
   [('caisse-et-clotures.md', ["Une attestation de l'éditeur par établissement", "Les données archivées de la caisse"])],
   aussi='L26', prive=True,
   suite="Sans attestation dans le texte lu, l'éditeur choisit entre un certificat (NF 525 ou équivalent) et dire aux sociétés que PILIQI ne couvre plus cette preuve.")
# L21
el('S026', 'L21',
   "Code de la consommation, L. 211-2, L. 217-3, D. 211-6 et D. 211-7 : mention de la garantie légale de conformité et liste des biens qui la portent.",
   [('documents-de-vente.md', ["Garantie légale de conformité (code de la consommation"]),
    ('catalogue.md', ["Garantie légale de conformité à mentionner"])],
   aussi='L24')
el('S027', 'L21',
   "Arrêté n° 83-50/A du 03/10/1983, version en vigueur : note due au client, son seuil de 25 € TTC et ses mentions.",
   [('documents-de-vente.md', ["vaut la note due au client", "Il vaut de même la note"])],
   aussi='L24')
el('S030', 'L21',
   "Code de la commande publique, D. 2192-2, R. 2192-10 et R. 2192-11 : mentions d'une facture à une entité publique, délais de paiement de 30, 50 et 60 jours.",
   [('documents-de-vente.md', ["Facture à une entité publique (statut"])],
   aussi='L39')
# L22
el('S023', 'L22',
   "Code monétaire et financier, L. 112-6 et D. 112-3 (Légifrance), et règlement (UE) 2024/1624, art. 80 (EUR-Lex) : plafonds de 1 000 € et de 10 000 € des espèces ; plafond de l'Union de 10 000 € au 10/07/2027, chaque État gardant un plafond plus bas ; identification dès 3 000 € par les négociants en métaux et pierres précieux, à confronter au livre de police, qui ne garde aucune copie de la pièce.",
   [('paiements-et-avoirs.md', ["Une vente dont le TTC dépasse"]),
    ('livre-de-police-et-occasion.md', ["Un achat de métaux, au poids"])],
   aussi='L24 et L42')
el('S025', 'L22',
   "Code de la consommation, L. 214-1 à L. 214-4 : le paiement d'un particulier reçu avant tout devis, sans accord écrit, est-il des arrhes, et son reçu peut-il dire « acomptes » ?",
   [('paiements-et-avoirs.md', ["Paiement reçu avant tout document"]),
    ('documents-de-vente.md', ["Tout versement d'avance d'un particulier"])],
   aussi='L25')
el('S074', 'L22',
   "Code du travail, R. 3262-8 et R. 3262-10, et la loi sur les titres-restaurant adoptée le 14/12/2026, au JO dès sa promulgation : produits payables en 2027, amendes, puis, dès le 01/01/2028, usage le dimanche, plafonds journaliers selon la nature de l'établissement et titre dématérialisé.",
   [('caisse-et-clotures.md', ["Les titres-restaurant et les chèques-vacances", "PILIQI ne contrôle pas les produits", "Le plafond, les jours exclus"])],
   aussi='L24', prive=True,
   suite="Chaque date publiée devient un paramètre daté.")
# L24
el('S075', 'L24',
   "Règlement (CE) n° 974/98, art. 11 (EUR-Lex), et code pénal, R. 642-3 : la limite de cinquante pièces viendrait du règlement, que la règle ne cite pas.",
   [('caisse-et-clotures.md', ["La bulle des espèces dit"]),
    ('paiements-et-avoirs.md', ["Les espèces restent toujours un moyen"])])
# L25
el('S029', 'L25',
   "Code de la consommation, L. 221-1, L. 221-3, L. 221-9, L. 221-10, dont l'exception de l'intervention urgente, L. 221-14, L. 221-18, L. 221-19, L. 221-21, L. 221-25, L. 221-28 et D. 221-5, et arrêté du 24/01/2017 : contrat hors établissement, rétractation et son formulaire, aucun paiement avant sept jours, devis de dépannage à domicile.",
   [('devis.md', ["Devis signé hors de l'établissement (décision", "Devis de dépannage, réparation ou entretien"]),
    ('integrations-et-paiement-en-ligne.md', ["pas avant le huitième jour"])])
el('S032', 'L25',
   "Code civil, art. 1359, et décret n° 80-533 : preuve par écrit d'un accord de plus de 1 500 €.",
   [('devis.md', ["au-delà de 1 500,00 € TTC"])])
# L28
el('S286', 'L28',
   "BOI-CF-COM-10-10-30, § 260 : ce paragraphe, qui traite du droit de communication de l'administration, fonde-t-il la relecture des droits à chaque téléchargement ?",
   [('developpement.md', ["un fichier reçu se range sous"])])
# L29
el('S086', 'L29',
   "CGI, art. 1727 et 1728 : intérêt de retard de 0,20 % par mois et majoration de 10 %.",
   [('tableau-de-bord.md', ["au réel normal, qui y voit"]),
    ('tva-exigible-et-regimes.md', ["Pour une TVA due, le message"])],
   aussi='L35')
el('S281', 'L29',
   "Code de commerce, L. 123-12 : inventaire au moins une fois tous les douze mois.",
   [('tableau-de-bord.md', ["l'inventaire onze mois après"])])
# L31
el('S024', 'L31',
   "Code général des collectivités territoriales, L. 2333-26 à L. 2333-47 (dont L. 2333-30 et L. 2333-38), R. 2333-43 et R. 2333-44 : tarifs, taux des hébergements non classés et leur plafond, intérêt de 0,20 % par mois du reversement en retard, tarifs transmis à la DGFiP et catalogue annuel ; les taxes additionnelles et le taux de 1 % à 5 % sont confirmés (collectivites-locales.gouv.fr).",
   [('hebergement-chantiers-location.md', ["Taxe de séjour au réel (établissement"]),
    ('tableau-de-bord.md', ["Reversement en retard depuis le"]),
    ('outillage.md', ["Référentiels du site (décision de Claude"])],
   prive=True)
el('S034', 'L31',
   "Codes fiscaux de Saint-Barthélemy et de Saint-Pierre-et-Miquelon (sites des collectivités) : taxe de séjour de 5 % des nuitées.",
   [('territoires-et-ventes-hors-de-france.md', ["Saint-Barthélemy et Saint-Pierre-et-Miquelon : aucune"])])
# L32
el('S020', 'L32',
   "BOI-TVA-LIQ-30-20-90-40, § 170 : travaux d'urgence, mention du prestataire au taux de 10 % seulement, ou aussi à 5,5 % ; le reste des travaux dans un logement est confirmé (version du 09/09/2026).",
   [('hebergement-chantiers-location.md', ["des travaux d'urgence, case"])])
el('S031', 'L32',
   "Code des assurances, L. 243-2 et A. 243-3 : attestation d'assurance décennale jointe au devis et à la facture, garantie des chantiers ouverts pendant sa validité.",
   [('hebergement-chantiers-location.md', ["Un devis ou une facture qui porte", "L'attestation jointe est celle en vigueur"])])
# L34
el('S077', 'L34',
   "CGI, ann. IV, art. 28-00 A (Légifrance), et BOI-TVA-DED-30-30-50, § 90 et 100 : plafond de 73 € TTC des cadeaux, par objet et par an pour un même bénéficiaire ; ni « par nature d'article » ni une « limite légale (100 €, indexée) » ne sont dans le BOFiP lu.",
   [('charges-et-tva.md', ["Cadeaux : la ligne demande", "Le seuil est un paramètre daté"])])
el('S085', 'L34',
   "CGI, ann. II, art. 207 (cinq et vingt ans), 208, I (délai de deux ans), 242-0 E et 242-0 G ; CIBS, L. 223-12 à L. 223-16 et L. 226-7 ; BOI-TVA-DED-30-30-20 (GPL et gaz naturel à 50 %, électricité de recharge à 100 %) ; CGI, art. 991 (taxe sur les conventions d'assurance).",
   [('charges-et-tva.md', ["carburant d'un véhicule exclu", "Le prorata d'une année civile", "Chaque immobilisation d'une société mixte", "Assurances (décision de Claude"]),
    ('tva-exigible-et-regimes.md', ["Lignes de la CA3 en cours"])],
   aussi='L35')
el('S289', 'L34',
   "CGI, ann. IV, art. 6 B, et BOI-BAREME-000001 : barème kilométrique de l'année et majoration de 20 % des véhicules 100 % électriques.",
   [('outillage.md', ["Ils tiennent aussi le barème kilométrique"])])
# L35
el('S061', 'L35',
   "CGI, art. 287, et ses articles de l'annexe II, ou leurs articles du CIBS (Légifrance, impots.gouv.fr) : exercice décalé passé au trimestriel, la première CA3 couvre-t-elle le reste du trimestre civil en cours (juin seul pour une clôture au 31/05) ?",
   [('tva-exigible-et-regimes.md', ["Exercice ouvert en 2026 et clos", "la première CA3, au titre"])])
el('S092', 'L35',
   "Notice de la CA3 (formulaire n° 3310-CA3, notice n° 50449, millésime 2027, impots.gouv.fr) et CGI, art. 287, 1 : lignes des quatre cas d'autoliquidation (A2, A3, B2, B4, 17, 19 et 20) ; la CA3 déclare toutes les opérations de sa période.",
   [('charges-et-tva.md', ["L'autoliquidation se choisit parmi quatre"]),
    ('declaration-de-tva.md', ["Ventes faites hors de PILIQI"])],
   aussi='L60')
# L37
el('S083', 'L37',
   "LPF, A. 47 A-1, dont VI et XII (Légifrance), et BOI-CF-IOR-60-40-20, § 410 : séparateur des champs, codage des caractères, séparateur décimal, code de l'établissement, tableaux d'une comptabilité de trésorerie ; les dix-huit champs, le champ vide, `EcritureLet`, `DateLet` et le nom du fichier sont confirmés (§ 70, 210, 240 et 370).",
   [('comptabilite.md', ["Un FEC par exercice clos"]),
    ('production-comptable-du-cabinet.md', ["FEC d'un dossier : il suit"])],
   aussi='L65')
# L38
el('S080', 'L38',
   "CGI, art. 1737, III et IV bis, et 1788 D, décret n° 2022-1299 et les dates de la facture électronique (Légifrance, impots.gouv.fr) : réception au 01/09/2026 pour toutes ; émission au 01/09/2026 pour les grandes entreprises et les ETI, au 01/09/2027 pour les autres ; catégorie de l'entreprise ; amendes de 50 € par facture et de 500 € par transmission, au plus 15 000 € par an.",
   [('facture-electronique.md', ["Émission obligatoire (décision de Claude", "L'aide de la connexion dit les sanctions"])],
   aussi='L39 à L41')
# L42
el('S087', 'L42',
   "Code pénal, R. 321-1 à R. 321-12, R. 633-1, R. 633-2 et R. 635-4 : déclaration d'un déménagement, inscription et ses mentions, étiquette de l'objet, récépissé, vente par un mineur.",
   [('livre-de-police-et-occasion.md', ["Chaque inscription dit la nature", "Le numéro d'ordre s'imprime"]),
    ('societe-et-etablissements.md', ["la déclaration du déménagement au commissariat"])])
el('S162', 'L42',
   "Code de commerce, L. 834-1 et L. 834-6 (avant le 01/07/2025, CGI, art. 537), et CGI, ann. IV, art. 56 J et suivants : registre des métaux précieux ; une réponse ministérielle (JO) admettrait que le livre de police vaut ce registre.",
   [('activites-et-limites.md', ["qui détient de l'or, de l'argent"])])
# L43
el('S088', 'L43',
   "BOI-TVA-SECT-90-20-20 : globalisation de la marge, prix d'achat d'un objet d'un lot hétérogène réputé égal à son prix de vente TTC ÷ (2 + taux).",
   [('livre-de-police-et-occasion.md', ["Un lot hétérogène, dont la nature"])],
   aussi='L44')
# L45
el('S035', 'L45',
   "CIBS, L. 232-16 (ancien CGI, art. 258 A) : seuil de 10 000 € HT des ventes à distance dans l'Union et des services électroniques, apprécié sur deux années.",
   [('territoires-et-ventes-hors-de-france.md', ["Vente à distance dans l'Union (décision"])])
# L46
el('S232', 'L46',
   "Décret n° 2012-432, art. 147, 148, 151, 151-2, 151-3, 154, 4°, 163 et 168 ; arrêté qui agrée la norme professionnelle NP 2300 de l'Ordre, à citer avec elle ; code du travail, L. 3243-2 ; CGI, art. 99.",
   [('equipe-du-cabinet.md', ["Lettre de mission (décision de Claude"]),
    ('missions-du-cabinet.md', ["Paie (décision de Claude, option"]),
    ('production-comptable-du-cabinet.md', ["d'un dossier au régime de la déclaration contrôlée"])],
   aussi='L47, L71 et L76')
# L47
el('S228', 'L47',
   "Code monétaire et financier, L. 561-12 (Légifrance), et règlement (UE) 2024/1624, art. 77 (EUR-Lex), applicable au 10/07/2027 : conservation de cinq ans des pièces de la vigilance, prolongation demandée par l'autorité de contrôle (cinq ans au plus) et procédure pendante, que la règle ne dit pas.",
   [('equipe-du-cabinet.md', ["se garde cinq ans après la fin"])])
# L54
el('S082', 'L54',
   "Règlement ANC n° 2014-03 (plan comptable général) à jour (anc.gouv.fr, Légifrance) : chaque article cité, dont 1011-2, 1011-5, 1021-1, 1021-2, 1031-1 à 1031-4, 1032-1, 1032-2, 1213, 1214-46, 1214-47, 1221-60, 1222-70, et 811-7, à la forme de l'ancienne numérotation.",
   [('comptabilite.md', ["Chaque mois de l'exercice se fige", "Pièce et validation d'une écriture saisie"]),
    ('production-comptable-du-cabinet.md', ["Chacun de ses mois se fige"])],
   aussi="le lot de la comptabilité de la société, pour chaque « PCG, art. » de `comptabilite.md` et de `comptabilite-cloture-banque-et-tresorerie.md`")
# L68
el('S229', 'L68',
   "Code de commerce, L. 223-26, L. 223-27, L. 223-31, L. 225-100, L. 227-1 et L. 227-9 : délai d'approbation des comptes de six mois, et celui d'une SAS à plusieurs associés.",
   [('missions-du-cabinet.md', ["Approbation des comptes et décisions des associés"])])
el('S230', 'L68',
   "Code de commerce, R. 221-3 (procès-verbaux d'une SNC ; R. 223-24 pour une SARL, R. 225-106 pour une SA) et L. 123-33 (guichet unique), code monétaire et financier, L. 561-46 (registre des bénéficiaires effectifs) : chaque renvoi fonde-t-il la phrase qui le cite ?",
   [('missions-du-cabinet.md', ["PILIQI ne tient pas les registres légaux", "Les formalités (dépôt des comptes"])],
   aussi='L72')
# L71
el('S220', 'L71',
   "Code de la sécurité sociale, R. 133-14 et R. 243-6 (Légifrance), et net-entreprises.fr : la DSN se dépose-t-elle chaque mois, même sans salaire versé (DSN « néant ») ? Les échéances du 5 et du 15 sont confirmées (service-public.gouv.fr, F34059).",
   [('missions-du-cabinet.md', ["DSN (décision de Claude"])])
# L72
el('S223', 'L72',
   "CGI, art. 117 quater, 242 ter et 1671 C, et ann. III, art. 49 D : IFU au plus tard le 15 février ; le délai de la déclaration 2777 est confirmé (impots.gouv.fr).",
   [('missions-du-cabinet.md', ["la déclaration 2777 et son paiement"])],
   aussi='L74')
el('S224', 'L72',
   "Code de la sécurité sociale, L. 131-6 et L. 136-3 (Légifrance), et notice des revenus des travailleurs indépendants (urssaf.fr) : dividendes soumis aux cotisations au-delà de 10 % du capital, des primes d'émission et des comptes courants d'associé, ceux du conjoint, du partenaire de PACS et des enfants mineurs non émancipés compris, que le message de la règle ne compte pas.",
   [('missions-du-cabinet.md', ["Pour un dirigeant travailleur indépendant"])],
   aussi='L74')
# L80
el('S170', 'L80',
   "RGPD (règlement (UE) 2016/679), art. 5, 12, 14, 15, 17 à 21, 28, 30, 33, 37 et 87, et décision d'exécution (UE) 2021/915, clauses 7.7 (option 2), 9.2 et 10, d (EUR-Lex).",
   [('donnees-personnelles.md', ["Contrat de sous-traitance (décision de Claude"]),
    ('equipe-du-cabinet.md', ["PILIQI est le sous-traitant de chaque"])])
# L82
el('S268', 'L82',
   "Code de commerce, L. 441-9, I, et L. 441-10 : un paiement est-il réalisé quand les fonds sont à la disposition du bénéficiaire ? Aucune source lue ne le dit.",
   [('integrations-et-paiement-en-ligne.md', ["Le paiement s'enregistre quand le prestataire"]),
    ('abonnements.md', ["à la date où les fonds"])],
   aussi='L83')
el('S282', 'L82',
   "Code monétaire et financier, L. 314-1, III, 7°, et L. 521-2, et directive (UE) 2015/2366, art. 3, j : PILIQI reste hors des services de paiement seulement si l'argent va directement au compte de la société chez son prestataire.",
   [('integrations-et-paiement-en-ligne.md', ["Hors des services de paiement"])])
el('S283', 'L82',
   "Code monétaire et financier, L. 112-12, et directive (UE) 2015/2366, art. 62, § 4 : aucun frais pour l'usage d'un moyen de paiement.",
   [('integrations-et-paiement-en-ligne.md', ["Le lien ne propose jamais que"])])
el('S284', 'L82',
   "Code monétaire et financier, L. 133-24, et CNIL, délibération n° 2018-303, art. 4.2 : contestation sous treize mois, données de carte gardées 13 mois, 15 mois en débit différé.",
   [('integrations-et-paiement-en-ligne.md', ["se lisent encore quinze mois"])])
# L83
el('S156', 'L83',
   "CGI, art. 259, 1°, 294 et 296, ou leurs articles du CIBS, et BOI-TVA-GEO-20-40 dans sa dernière version : 8,5 % dû par l'éditeur sur ses factures aux sociétés de Guadeloupe, de Martinique et de La Réunion (confirmé par la version du 18/01/2023) ; Guyane et Mayotte hors du champ de la TVA (art. 294).",
   [('abonnements.md', ["TVA : la ligne de chaque"])])
el('S158', 'L83',
   "CGI, art. 289, I, 1, a et c, ou leurs articles du CIBS, et BOI-TVA-DECLA-30-20-10-10, § 120 : une facture d'acompte qui couvre tout le prix de l'année dispense-t-elle de la facture de la prestation ?",
   [('abonnements.md', ["elle est la facture d'un acompte"])],
   suite="Si la loi exige la facture de la prestation, la question va à l'éditeur, dont la décision du 17/12/2026 dit le contraire.")
el('S159', 'L83',
   "CGI, ann. II, art. 242 nonies A, ou l'article qui le reprend au 01/01/2027, et code de commerce, L. 441-9 : chaque mention des factures de PILIQI, une par une.",
   [('abonnements.md', ["Mentions : celles de l'article"])])
el('S169', 'L83',
   "Code civil, art. 1119, 1127-1 à 1127-3, 1165, 1171, 1211, 1219, 1220, 1224 à 1226 et 1229 ; code de commerce, L. 123-22, L. 441-1, L. 441-9 et L. 442-1 ; code monétaire et financier, L. 133-24 et L. 133-25-1 ; LPF, L. 102 B : contrat d'abonnement, prix, fin, paiement et conservation, relus avec le prestataire d'encaissement retenu.",
   [('abonnements.md', ["il dure sans terme fixé", "Sans faute de la société, l'éditeur"]),
    ('abonnements-formules.md', ["Les conditions générales, acceptées avant"])])
# L84
el('S167', 'L84',
   "Directive (UE) 2022/2555 (NIS 2), art. 2 et 3 (EUR-Lex), et loi relative à la résilience des infrastructures critiques et au renforcement de la cybersécurité, adoptée le 15/12/2026, au JO dès sa promulgation : entités visées, seuil des petites entreprises, désignation.",
   [('administration-de-l-editeur.md', ["NIS 2 ne s'applique pas"])],
   aussi='L87',
   suite="La loi se lit dès sa promulgation, comme la règle le dit.")
# L88
el('S276', 'L88',
   "Loi n° 2004-575 du 21/06/2004, art. 1-1 et 19, dans leur version en vigueur (l'art. 1-1 viendrait de la loi n° 2024-449) : mentions légales du site.",
   [('ecrans.md', ["Les mentions légales donnent les mentions"])],
   prive=True)
# Comptabilité de la société
el('S089', 'COMPTA',
   "Code de commerce, D. 123-200, version en vigueur : seuils de la catégorie de la société pour ses comptes annuels.",
   [('comptabilite-cloture-banque-et-tresorerie.md', ["PILIQI propose la catégorie de la société"])])


ENTETE = """---
paths:
  - "app/**"
  - "database/**"
  - "tests/**"
  - "resources/**"
  - "routes/**"
  - "config/**"
---
## Lois à relire avant leur lot

- Règle commune (décision de Claude, 19/12/2026) : chaque élément ci-dessous est une affirmation de loi qu'aucune source officielle n'a confirmée à la relecture des règles du 19/12/2026 ; il se relit au début du premier lot qui code la règle qu'il vise, sur la source officielle qu'il nomme, dans la version en vigueur à la date du lot et dans toute version à venir déjà publiée, et le compte rendu du lot note l'adresse lue et la date de cette version ; si la source confirme la règle, le lot l'applique telle quelle ; si elle la contredit, la précise ou lui ajoute un cas, le lot s'arrête sur ce point et le soumet à l'éditeur (protocole, point 4), avec le texte lu et sa proposition, ne code rien de ce point avant sa réponse et continue ce qui n'en dépend pas.
- Sources officielles : Légifrance (codes, lois, décrets, arrêtés, Journal officiel), le BOFiP, impots.gouv.fr et les autres sites de l'État que nomme l'élément, EUR-Lex pour un texte de l'Union, le site et le journal officiel de la collectivité pour Saint-Martin, Saint-Barthélemy et Saint-Pierre-et-Miquelon.
- Jamais une règle écrite depuis un site privé, la presse, une source secondaire ou l'extrait d'un moteur de recherche : un élément marqué « source non officielle » se lit au Journal officiel (Légifrance, ou EUR-Lex pour un texte de l'Union) avant son lot, et la règle qu'il vise ne change pas d'ici là.
- Une loi à venir déjà publiée s'applique d'elle-même à sa date (protocole, point 9) : le lot qui la lit la code en paramètre daté.
- Lots : ceux du plan de construction (`cahier/5-plan-de-construction.md`), chaque élément rangé sous le premier lot qui en a besoin ; si le plan change, un élément se relit au premier lot qui code la règle qu'il vise ; « aussi » nomme les autres lots qui la codent, qui relisent la version en vigueur à leur date.
- Un élément se retire de ce fichier dans le commit du dernier lot qu'il nomme, la règle visée citant alors la source lue et la date de sa version.
"""


def ligne(e):
    parts = []
    for f, ancres in e['regles']:
        q = [f'« {a} »' for a in ancres]
        parts.append(f"`{f}`, " + (', '.join(q[:-1]) + ' et ' + q[-1] if len(q) > 1 else q[0]))
    nb = sum(len(a) for _, a in e['regles'])
    tete = f"- **{e['id']}**" + (' (source non officielle)' if e['prive'] else '') + ' · '
    s = tete + e['texte'] + (' Règles : ' if nb > 1 else ' Règle : ') + ' ; '.join(parts) + '.'
    if e['aussi']:
        s += f" Aussi {e['aussi']}."
    if e['suite']:
        s += ' ' + e['suite']
    return s


def ecrire():
    out = [ENTETE.rstrip('\n')]
    for code, nom in LOTS:
        els = [e for e in E if e['lot'] == code]
        if not els:
            continue
        titre = nom if code == 'COMPTA' else f'{code} · {nom}'
        out.append('')
        out.append(f'### {titre}')
        out.append('')
        for e in els:
            out.append(ligne(e))
    texte = '\n'.join(out) + '\n'
    with open(SORTIE, 'w', encoding='utf-8') as fh:
        fh.write(texte)
    return texte


JOURNAL = '/tmp/claude-0/s/776445562285/scratchpad/consolidation/journal'
REFS = {}


def reference(f):
    nouveau = os.path.join(NOUVEAU, f)
    actuel = os.path.join(RULES, f)
    if os.path.exists(nouveau) and (os.path.exists(os.path.join(JOURNAL, f + '.json')) or not os.path.exists(actuel)):
        return nouveau, 'nouveau'
    if os.path.exists(actuel):
        return actuel, 'actuel'
    return None, 'absent'


def mots(a):
    return len([t for t in a.split() if re.search(r'\w', t)])


def verifier():
    d = json.load(open(SYN))
    attendus = sorted(x['id'] for x in d if x['classe'] == 'loi-a-relire')
    vus = [e['id'] for e in E]
    ok = True
    if sorted(vus) != attendus:
        ok = False
        print('ÉLÉMENTS : manquants', sorted(set(attendus) - set(vus)), 'en trop', sorted(set(vus) - set(attendus)),
              'doublons', sorted({v for v in vus if vus.count(v) > 1}))
    idx = {}
    for x in d:
        if x['classe'] == 'loi-a-relire':
            continue
        for o in x['ou']:
            if o.get('ligne'):
                idx.setdefault((o['fichier'], o['ligne']), []).append((x['id'], x['classe'], o['mode'], (o.get('texte_consolide') or '') + '\n' + x['option_a']))
    lots_connus = {c for c, _ in LOTS}
    for e in E:
        if e['lot'] not in lots_connus:
            ok = False
            print(e['id'], 'lot inconnu', e['lot'])
        for f, ancres in e['regles']:
            path, etat = reference(f)
            REFS[f] = etat
            if path is None:
                ok = False
                print(e['id'], 'fichier absent', f)
                continue
            lignes = open(path, encoding='utf-8').read().split('\n')
            for a in ancres:
                hits = [i + 1 for i, l in enumerate(lignes) if a in l]
                n = mots(a)
                msg = []
                if len(hits) != 1:
                    msg.append(f'{len(hits)} occurrences {hits}')
                if not 3 <= n <= 8:
                    msg.append(f'{n} mots')
                for h in (hits if etat == 'actuel' else []):
                    for sid, cl, mode, txt in idx.get((f, h), []):
                        msg.append(f'l. {h} visée par {sid} ({cl}, {mode}), ancre gardée : {a in txt}')
                if msg:
                    print(e['id'], f, f'« {a} »', ' | '.join(msg))
                    if len(hits) != 1 or not 3 <= n <= 8:
                        ok = False
    return ok


def comparer_nouveau():
    """Cherche chaque ancre dans les copies des autres agents (finies ou en cours) et dit où elle tombe."""
    import glob
    fichiers = {os.path.basename(p): open(p, encoding='utf-8').read()
                for p in glob.glob(os.path.join(NOUVEAU, '*.md'))
                if os.path.basename(p) not in ('lois-a-relire.md', 'CLAUDE.md', 'feuille-de-route.md')}
    sans_journal = set()
    for e in E:
        for f, ancres in e['regles']:
            if not os.path.exists(os.path.join(JOURNAL, f + '.json')) and os.path.exists(os.path.join(RULES, f)):
                sans_journal.add(f)
            copie = fichiers.get(f)
            for a in ancres:
                if copie is None or copie.count(a) != 1:
                    ou = {n: t.count(a) for n, t in fichiers.items() if a in t}
                    print('COPIE', e['id'], f, f'« {a} »', '->', ou or 'introuvable')
    print('Fichiers visés sans journal (pas encore finis) :', ', '.join(sorted(sans_journal)) or 'aucun')


if __name__ == '__main__':
    t = ecrire()
    ok = verifier()
    if '--nouveau' in sys.argv:
        comparer_nouveau()
    print('Ancres lues dans la copie réécrite :', ', '.join(sorted(f for f, t in REFS.items() if t == 'nouveau')))
    print('Ancres lues dans la règle d\'aujourd\'hui :', ', '.join(sorted(f for f, t in REFS.items() if t == 'actuel')))
    print('éléments :', len(E), '| caractères :', len(t), '| vérification :', 'ok' if ok else 'À REVOIR')

"""Corrections de la relecture TVA du 20/12/2026 sur les règles W19 (A1 à A11, doutes B), sans ajouter ni retirer de ligne
aux fichiers existants ; le nouveau fichier garde ses numéros de ligne jusqu'à la fin des « Lois à relire »."""
import subprocess
RG = '/home/user/piliqiediteur/.claude/rules/'
D = "(décision de Claude, option recommandée, 20/12/2026, %s)"
C = [
 # guichet-unique-oss.md
 ('guichet-unique-oss.md', 16, "une vente à un professionnel ;",
  "une vente à un professionnel qui a un n° de TVA de l'Union valide (livraison intracommunautaire), un bien expédié à un professionnel sans n° de TVA de l'Union valide se vendant comme à un particulier (BOI-TVA-CHAMP-10-10-40-60, § 80 ; QW19-9) ;"),
 ('guichet-unique-oss.md', 16, "un bien enlevé par le client, vente en France.",
  "un bien enlevé par le client, vente en France ; un moyen de transport neuf et un bien monté ou installé par l'établissement ou pour son compte (BOI-TVA-CHAMP-10-10-40-60, § 70), que PILIQI ne tient pas vers un autre pays de l'Union, limite connue (voir « Activités et limites connues ») (QW19-10)."),
 ('guichet-unique-oss.md', 17, "dans un autre pays de l'Union.",
  "dans un autre pays de l'Union. Une société en franchise en base, au remboursement forfaitaire agricole ou en activité exonérée de TVA ne note pas d'inscription : sa vente à distance au-delà du seuil reste refusée, limite connue (QW19-8)."),
 ('guichet-unique-oss.md', 22, "Cette option couvre l'année civile de sa date d'effet et les deux années civiles suivantes",
  "Cette option couvre l'année civile de la demande d'inscription et les deux années civiles suivantes"),
 ('guichet-unique-oss.md', 54, "Dans le trimestre de la ligne, il s'en déduit ; d'un trimestre déjà déclaré, il devient une correction de ce trimestre, pour ce pays, du montant de sa TVA enregistrée, en négatif, dans la déclaration du trimestre de son émission (guide de l'OSS, question 12).",
  "Émis dans le trimestre de sa ligne, il s'en déduit ; émis dans un trimestre suivant, déclaré ou non, il devient une correction du trimestre de la ligne, pour ce pays, du montant de sa TVA enregistrée, en négatif, dans la déclaration du trimestre de son émission (guide de l'OSS, questions 12 et 13)."),
 ('guichet-unique-oss.md', 55, "(BOI-TVA-DECLA-20-20-60-20, § 140).",
  "(BOI-TVA-DECLA-20-20-60-20, § 140). De même, après la déclaration finale d'une société sortie ou exclue, l'avoir d'une ligne du guichet se liste dans l'« À faire » de l'espace de la société, à régulariser directement auprès du pays du client, hors de PILIQI (BOI-TVA-DECLA-20-20-60-20, § 150 ; règlement 282/2011, art. 61 bis)."),
 ('guichet-unique-oss.md', 60, "avoirs du trimestre déduits.", "avoirs du trimestre sur des lignes du même trimestre déduits."),
 ('guichet-unique-oss.md', 75, "et que des retards trois trimestres de suite peuvent exclure la société du guichet.",
  "et que des rappels restés sans dépôt ou sans paiement complet dans les dix jours, trois trimestres de suite, peuvent exclure la société du guichet et de tout régime particulier pendant deux ans (BOI-TVA-DECLA-20-20-60-20, § 80 et 90)."),
 ('guichet-unique-oss.md', 78, "par ligne, le pays, le type, le numéro et la date du document, l'établissement, la date d'exigibilité, la base, le taux, la TVA, les acomptes et paiements reçus avec leur date, et, pour un bien, la date d'expédition et les pays de départ et d'arrivée ;",
  "par ligne, le pays, le type, la nature du service ou la description et la quantité des biens, le numéro et la date du document et les mentions de la facture s'il y en a une, l'établissement, la date de la livraison ou de la prestation, la date d'exigibilité, la base, le taux, la TVA, les acomptes et paiements reçus avec leur date, pour un bien la date d'expédition et les lieux de départ et d'arrivée, pour un service le pays de résidence confirmé et ce qui l'a fixé ; les retours de biens, avec leur base et leur taux ;"),
 ('guichet-unique-oss.md', 78, "(règlement 282/2011, art. 63 quater ; CIBS L. 216-44).",
  "(règlement 282/2011, art. 63 quater ; CIBS L. 216-44 ; BOI-TVA-DECLA-30-10-15, § 140)."),
 ('guichet-unique-oss.md', 82, "« Écritures générées »).",
  "« Écritures générées »). Elle n'entre jamais dans `TvaDeLaPeriode`, la TVA à payer de la CA3, le report du crédit ni une carte de la TVA (voir « TVA exigible et régimes », « TVA d'une période »)."),
 ('guichet-unique-oss.md', 86, "« Page TVA »)", "« Page « TVA » »)"),
 ('guichet-unique-oss.md', 95, "leurs avoirs en ligne F8,", "les avoirs des unes et des autres en ligne F8,"),
 ('guichet-unique-oss.md', 100, "CIBS L. 112-4-2 pour Monaco.",
  "CIBS L. 112-4-2 pour Monaco ; un bien vendu à un particulier d'Irlande du Nord est-il une vente à distance de l'Union, au taux du Royaume-Uni, déclarée sous XI (guide de HMRC sur les mouvements de biens entre l'Irlande du Nord et l'Union, § 6.16), alors que PILIQI en ferait une exportation et que la TEDB n'a pas de taux XI ? ; services à un particulier situés dans un autre pays de l'Union (immeuble, manifestation, restauration, transport, location de courte durée) : le guichet les couvre tous et ne laisse pas en écarter (BOI-TVA-DECLA-20-20-60-10, § 10 et 110) : PILIQI les refuse-t-il ? ; régime dérogatoire d'un professionnel sans n° de TVA (QW19-9) ; moyen de transport neuf et bien monté ou installé (QW19-10)."),
 ('guichet-unique-oss.md', 101, "la lie-t-elle de même ?",
  "la lie-t-elle de même ? L'option court-elle de l'année de la demande ou de l'année de la date d'effet (§ 250 et 260 : « deux années civiles en plus de celle au cours de laquelle elle a été exercée ») ; la « durée minimale de deux ans » de BOI-TVA-CHAMP-20-20-30, § 30 ; le seuil n'est ouvert qu'à la société établie dans un seul pays de l'Union (BOI-TVA-CHAMP-20-50-40-20, § 220), ce que la case du seuil ne demande pas ; société en franchise en base qui dépasse le seuil (CIBS L. 233-14 ; QW19-8)."),
 ('guichet-unique-oss.md', 102, "sur EUR-Lex.",
  "sur EUR-Lex ; corrections après la déclaration finale : note 24 du guide de l'OSS contre BOI-TVA-DECLA-20-20-60-20, § 150 (art. 61 bis) ; exclusion au jour du transfert du lieu d'établissement (guide, tableau 5) ; rappels comptés pour l'exclusion, un impayé de moins de 100 € par période n'y entrant pas (§ 80 et 90)."),
 ('guichet-unique-oss.md', 105, "art. 66 et 167 bis modifiés.",
  "art. 66 et 167 bis modifiés, et leur date d'effet pour une inscription qui prend effet en 2026 ; service continu (abonnement) exigible à la fin de chaque période (directive, art. 64) ; une vente du guichet compte-t-elle dans le prorata d'une société mixte (directive, art. 169, a) ?"),
 ('guichet-unique-oss.md', 110, "ancien CGI, art. 290, et son article du CIBS.",
  "ancien CGI, art. 290, et son article du CIBS ; BOI-TVA-DECLA-20-30-50-20 (ventes à distance « non situées en France ») ; un service du guichet n'entre pas dans l'e-reporting des paiements."),
 # autres fichiers
 ('tva-exigible-et-regimes.md', 16, "chacun dans le mois de son établissement :",
  "chacun dans le mois de son établissement, jamais la TVA d'une ligne du guichet unique (OSS), due au pays du client, qui n'entre ni dans la TVA collectée, ni dans la TVA à payer, ni dans le report du crédit, ni dans une carte de la TVA, seule sa base allant sur la CA3, en ligne E3 ou E2, au mois où sa TVA devient exigible (voir « Guichet unique OSS », « Trimestre d'une ligne », « CA3 et e-reporting ») " + D % 'S297, S307' + " :"),
 ('tva-exigible-et-regimes.md', 19, " un service du guichet unique (OSS) à l'acompte reçu avant ou à son exécution, jamais à l'encaissement (CIBS L. 214-8 ; voir « Guichet unique OSS », « Trimestre d'une ligne ») " + D % 'S297' + " ;", ""),
 ('territoires-et-ventes-hors-de-france.md', 71, "Une société inscrite au guichet unique (OSS) n'a ni ce refus ni la case, de la date d'effet de son inscription à sa fin (voir « Guichet unique OSS », « Inscription notée ») " + D % 'S292, QW19-4' + ".",
  "Une société inscrite au guichet unique (OSS) n'a ni ce refus ni la case de la date d'effet de son inscription à sa fin ; après sa fin, toute vente à distance est refusée (voir « Guichet unique OSS », « Fin de l'inscription ») " + D % 'S292, S293, QW19-4, QW19-7' + "."),
 ('territoires-et-ventes-hors-de-france.md', 49, "Sinon la vente reste à la TVA française.",
  "Sinon la vente reste à la TVA française. Un bien expédié à un client d'un autre pays de l'Union qui n'a pas de n° de TVA de l'Union valide se vend comme à un particulier, en vente à distance (voir « Vente à distance dans l'Union » ci-dessous et « Guichet unique OSS ») (BOI-TVA-CHAMP-10-10-40-60, § 80) " + D % 'S291, QW19-9' + "."),
 ('activites-et-limites.md', 54, "l'immatriculation dans un autre pays de l'Union et la vente à distance d'une société sortie du guichet, même après la dénonciation de son option " + D % 'S291, QW19-7' + " ;",
  "l'immatriculation dans un autre pays de l'Union, la vente à distance d'une société sortie du guichet, même après la dénonciation de son option, ou d'une société sans TVA en France (franchise en base, remboursement forfaitaire agricole, activité exonérée) au-delà du seuil, et la vente d'un moyen de transport neuf ou d'un bien monté ou installé dans un autre pays de l'Union " + D % 'S291, QW19-7, QW19-8, QW19-10' + " ;"),
 ('declaration-de-tva.md', 63, "F8 leurs avoirs,", "F8 les avoirs des unes et des autres,"),
 ('vitesse-et-tables-de-totaux.md', 24, "et, pour un avoir d'un trimestre déjà déclaré, le trimestre qu'il corrige (voir « Guichet unique OSS »)",
  "et, pour un avoir émis dans un trimestre suivant celui de sa ligne, le trimestre qu'il corrige ; son jour est celui où sa TVA devient exigible, jamais un encaissement (voir « Guichet unique OSS »)"),
 ('isolation-espace-de-la-societe.md', 38, "seul le registre de chaque trimestre, téléchargé par qui voit la TVA de la société, nomme chaque document et son établissement (voir « Guichet unique OSS », « Registre »)",
  "le registre de chaque trimestre, téléchargé par qui voit la TVA de la société, et les listes de l'« À faire » de l'inscription notée et des avoirs à régulariser hors du guichet, qu'il voit seul, nomment chaque document et son établissement (voir « Guichet unique OSS », « Inscription notée », « Avoir d'une ligne du guichet », « Registre »)"),
 ('tableau-de-bord.md', 46, "Une déclaration du guichet unique (OSS) non déposée ou non payée à sa date limite y entre de même",
  "Une déclaration du guichet unique (OSS) non déposée ou non payée à sa date limite y entre aussi, quel que soit le régime de TVA de la société"),
]
fichiers = {}
for f, n, a, b in C:
    if f not in fichiers:
        fichiers[f] = open(RG + f, encoding='utf-8').read().split('\n')
    L = fichiers[f]
    assert L[n - 1].count(a) == 1, (f, n, a[:60], L[n - 1].count(a))
    L[n - 1] = L[n - 1].replace(a, b)
for f, L in fichiers.items():
    assert len(open(RG + f, encoding='utf-8').read().split('\n')) == len(L)
    open(RG + f, 'w', encoding='utf-8').write('\n'.join(L))
for f in sorted(fichiers):
    t = subprocess.run(['wc', '-m', RG + f], capture_output=True, text=True, env={'LC_ALL': 'C.UTF-8'}).stdout.split()[0]
    print(f, t, 'TROP LONG' if int(t) >= 40000 else '')

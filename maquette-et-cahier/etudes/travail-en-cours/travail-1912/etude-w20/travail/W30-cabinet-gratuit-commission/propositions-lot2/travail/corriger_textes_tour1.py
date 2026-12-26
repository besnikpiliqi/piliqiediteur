"""Tour 1 : met à jour textes_proposition.py depuis sa copie d'avant (avant-correction-tour1/textes_proposition.py).

Usage : python3 -I corriger_textes_tour1.py
Chaque remplacement est exact et unique. La section des corrections du tour 1 est dans textes_tour1.py.
"""
import os
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
D = os.path.dirname(ICI)
t = open(os.path.join(D, 'avant-correction-tour1', 'textes_proposition.py'), encoding='utf-8').read()


def rep(a, b):
    global t
    if t.count(a) != 1:
        sys.exit(f'« {a[:90]} » trouvé {t.count(a)} fois')
    t = t.replace(a, b)


# ---------------------------------------------------------------- SENS
rep("La page de l'invitation dit au client que le cabinet a PILIQI gratuit, hors la commission de ses propres paiements en ligne, et ce que coûte",
    "La page de l'invitation dit au client que le cabinet a PILIQI gratuit, hors la commission de ses propres paiements en ligne, que son abonnement permet au cabinet de suivre son dossier sans frais pour lui, et ce que coûte")
rep("et toute nouvelle facture exige la fiche d'un dossier dont le lien n'a pas pris fin. Le serveur la relit sous verrou, la base la garantit,",
    "et toute facture, à sa naissance comme à son émission, exige la fiche d'un dossier dont le lien n'a pas pris fin ; l'identité de cette fiche ne se saisit jamais. Le serveur la relit sous verrou, avec un cabinet actif et vérifié, la base la garantit,")
rep("et aucune facture ne naît plus (version stricte, question E1).",
    "et aucune facture ne naît ni ne s'émet plus, un brouillon se supprimant seulement (version stricte, question E1).")
rep("La provision non imputée se répartit, notée une fois :",
    "La provision non imputée (la part encaissée d'un acompte) se répartit, notée une fois :")
rep("un « À faire » suit ce qui reste jusqu'au solde.",
    "un « À faire » suit ce qui reste jusqu'au solde. Une facture d'acompte impayée s'annule par un avoir d'acompte.")
rep("la vigilance anti-blanchiment se garde cinq ans après elle ou après le refus de la mission.",
    "la vigilance anti-blanchiment se range par relation, une par lien, et chacune se garde cinq ans après sa fin ou après le refus de la mission ; « La relation continue hors de PILIQI » se redemande chaque année.")
rep("puis finissent tous, chaque client prévenu. Sa société passe en lecture seule,",
    "puis finissent tous ; chaque client est prévenu dès la confirmation, si le départ s'annule et au jour d'effet. Sa société passe en lecture seule, l'encaissement d'une facture encore due se déclarant ensuite hors de PILIQI,")

# ---------------------------------------------------------------- FUSION
rep("`conservation-et-effacements.md` l. 34, qui donne l'échéance de cet effacement (« cinq ans après la fin de la relation avec le client ou le refus de la mission, notée dans le dossier »), renvoie déjà à « Équipe et dossiers du cabinet » : elle reste telle quelle, la date de la fin du lien y tenant lieu de la fin de la relation par la ligne 76.",
    "`conservation-et-effacements.md` l. 34, qui donne l'échéance de cet effacement, restait telle quelle à la fusion ; le tour 1 la met en accord : relation par relation, et la date de la fin du lien faute de fin notée.")
rep("ajoute « et faire sur ses factures les gestes permis le lien fini », avec son renvoi.",
    "ajoute « et faire sur ses factures les gestes permis le lien fini », avec son renvoi ; le tour 1 accorde aussi la l. 31 (« hors ses factures »).")
rep("et ce document par `travail/ecrire_proposition_md.py`.",
    "et ce document par `travail/ecrire_proposition_md.py`. Les corrections du tour 1 se refont ensuite par les scripts `travail/corriger_*tour1.py` (voir `reponses-tour1.md`).")

# ---------------------------------------------------------------- COUVERTURE
rep("`couverture-lot2.tsv` a 986 lignes, chacune avec son point ou sa raison : 676 lignes « laissée », chacune avec sa raison, et 310 lignes qui citent un ou plusieurs points du plan.",
    "`couverture-lot2.tsv` a 987 lignes, chacune avec son point ou sa raison : 672 lignes « laissée », chacune avec sa raison, 310 lignes qui citent un ou plusieurs points du plan et 5 lignes « correction du tour 1 ».")
rep("se lirait dans la section des lectures permises hors portée.",
    "se lirait dans la section des lectures permises hors portée. Le tour 1 ajoute trois entrées hors plan : `conservation-et-effacements.md` l. 34 et `comptabilite.md` l. 17, que la couverture laissait, et `vitesse-et-tables-de-totaux.md` l. 19 ; leurs lignes de couverture citent la correction.")

# ---------------------------------------------------------------- ECARTS
rep("sinon « le plus ancien de ses établissements ouverts » ;",
    "sinon « le plus ancien de ses établissements ouverts » et, sans établissement ouvert, le dernier fermé (tour 1) ;")

# ---------------------------------------------------------------- CODES
rep("hors QW30-6 à QW30-10 et W30-9 à W30-12, qui y sont des renvois.",
    "hors QW30-6 à QW30-13 et W30-9 à W30-12, qui y sont des renvois.")
rep("  - QW30-6 à QW30-10 : questions nouvelles de ce lot,",
    "  - T1-1 à T1-31 : défauts de la relecture du tour 1, dans l'ordre de leur liste (`reponses-tour1.md`).\n  - QW30-6 à QW30-13 : questions nouvelles de ce lot,")

# ---------------------------------------------------------------- SIGNALER
rep("seuls « Honoraires à facturer » et la provision attendent la lettre signée des deux côtés dans PILIQI.",
    "seuls « Honoraires à facturer » et la provision attendent la lettre signée des deux côtés dans PILIQI. Cette option laisse facturer un client lié dont l'identification n'est pas encore notée dans PILIQI ; l'option b l'exige (décret n° 2012-432, art. 151 ; CMF, L. 561-5).")
rep("de même à la révocation du cabinet ; l'échéance de `conservation-et-effacements.md` l. 34 reste telle quelle et y mène par son renvoi.",
    "de même à la révocation du cabinet ; `conservation-et-effacements.md` l. 34 le dit, relation par relation (tour 1). Chaque client est prévenu dès la confirmation, avec la date d'effet ; l'encaissement d'une facture encore due après cette date se déclare hors de PILIQI.")
rep("`cabinets.md` l. 35 le dit par un renvoi (fusion, point 3).",
    "`cabinets.md` l. 31 et 35 le disent (fusion, point 3, et tour 1).")
rep("- **Foyer fiscal (QW30-9).**",
    "- **Invitation d'un SIREN qui s'inscrit lui-même (QW30-11).** Elle devient caduque, « Close » sans la raison, comme le disent déjà les règles. En faire une demande de rattachement apprendrait l'inscription au cabinet sans envoi : c'est l'option b.\n"
    "- **Exercice clos non remis à la fin du lien (QW30-12).** Le cabinet remet hors de PILIQI le FEC et les comptes qu'il n'a pas encore remis ; le message du départ ne promet que ce qui est remis.\n"
    "- **Libellés d'un relevé importé dans un dossier BNC (QW30-13).** Les libellés des crédits se masquent, dès l'import pour un relevé importé et à l'affichage pour le partage de la banque, pour que PILIQI ne montre jamais l'identité d'un patient.\n"
    "- **Foyer fiscal (QW30-9).**")
rep("Code monétaire et financier (L. 561-5, L. 561-8, L. 561-12),",
    "Code monétaire et financier (L. 561-5, L. 561-8, L. 561-12, et L. 561-18, pas encore relu),")
rep("décret n° 2012-432 (art. 156, 157, 158, 163 et 168)",
    "décret n° 2012-432 (art. 151, 156, 157, 158, 163 et 168)")
rep("La recopie du SIREN corrigé dans les dossiers liés s'inscrit dans la lecture déjà permise de `isolation-cabinets.md` l. 77, sans ligne de plus.",
    "La recopie du SIREN corrigé dans le dossier lié et ses fiches s'inscrit dans `isolation-cabinets.md` l. 77, sans ligne de plus.")

# ---------------------------------------------------------------- QUESTIONS_INTRO
rep("Cinq questions nouvelles (QW30-6 à QW30-10) et trois questions",
    "Huit questions nouvelles (QW30-6 à QW30-13) et trois questions")
rep("la date de la fin du lien tient lieu de fin pour l'effacement de la vigilance par PILIQI.",
    "la date de la fin du lien tient lieu de fin pour l'effacement de la vigilance par PILIQI. Le tour 1 ajoute QW30-11 à QW30-13, précise QW30-7, QW30-8 et E4, et ajoute à QW30-10 une option b qui exige l'identification du client.")

# ---------------------------------------------------------------- ÉCRANS
rep("- L'accueil et la liste d'un cabinet sans aucun client lié, état vide qui mène à « Inviter un client ».",
    "- L'accueil et la liste d'un cabinet sans aucun client lié, état vide qui mène à « Inviter un client ».\n"
    "- « Recettes et dépenses » d'un dossier au régime de la déclaration contrôlée : les crédits sans libellé, du relevé importé comme du partage de la banque.")
rep("« Nouveau client » n'offre que « Depuis un dossier » (ni saisie à la main, ni import) ;",
    "« Nouveau client » n'offre que « Depuis un dossier » (ni saisie à la main, ni import) ; la fiche d'un client lié n'a aucun champ d'identité à modifier, seulement « Reprendre l'identité du dossier » ;")
rep("« Seul un client lié à votre cabinet a une fiche et des factures ici. », toujours le même.",
    "« Seul un client lié à votre cabinet a une fiche et des factures ici. », toujours le même pour un motif qui tient au client ; au cabinet qui n'est pas actif ou pas vérifié, son propre état.")
rep("« Nouvelle facture » refusée avec son alerte.",
    "« Nouvelle facture » et l'émission d'un brouillon refusées avec leur alerte, le brouillon se supprimant seulement.")
rep("« [Client] : [montant] de provision ou de crédit reste à régler depuis la fin du lien. »\n",
    "et son rappel de chaque année quand la relation continue hors de PILIQI ; « [Client] : [montant] de provision ou de crédit reste à régler depuis la fin du lien. »\n")
rep("annulation jusqu'à la date d'effet ; l'e-mail qui confirme le départ, avec la même liste.",
    "annulation jusqu'à la date d'effet, l'encaissement d'une facture encore due après cette date à déclarer hors de PILIQI ; l'e-mail qui confirme le départ, avec la même liste.")
rep("- L'avis du départ dans l'« À faire » de chaque client et son e-mail : « Votre cabinet [dénomination] a quitté PILIQI : votre lien avec lui a pris fin le JJ/MM/AAAA. … »",
    "- L'avis du départ dans l'« À faire » de chaque client et son e-mail, à la confirmation (« Votre cabinet [dénomination] quitte PILIQI le JJ/MM/AAAA… »), à l'annulation et au jour d'effet (« Votre cabinet [dénomination] a quitté PILIQI… »).")
rep("(gratuité du cabinet hors la commission de ses paiements en ligne, « Votre comptable » à son prix,",
    "(gratuité du cabinet hors la commission de ses paiements en ligne, abonnement qui permet au cabinet de suivre le dossier sans frais pour lui, « Votre comptable » à son prix,")

# ---------------------------------------------------------------- TABLES
rep("unicité (etablissement_id, dossier_id) ; la référence jamais montrée, uuid seulement à l'écran.",
    "unicité (etablissement_id, dossier_id) ; déclencheur nommé qui refuse tout changement de `dossier_id` et un SIREN différent de celui du dossier ; pas de client comptoir dans un établissement du cabinet ; la référence jamais montrée, uuid seulement à l'écran.")
rep("- **Garde « client lié »** : déclencheur nommé sur les fiches, les factures, les factures d'acompte et les reçus d'acompte d'un établissement du cabinet, qui relit la ligne du lien sous verrou partagé (la fin du lien la verrouille en écriture) ;",
    "- **Garde « client lié »** : déclencheur nommé sur les fiches, les factures, les factures d'acompte et les reçus d'acompte d'un établissement du cabinet, à leur naissance et à leur émission, qui exige la ligne du lien actif, rendue verrouillée en partage par la fonction de verrou du lien `verrouiller_lien_actif` (aucune ligne rendue vaut refus ; la fin du lien la verrouille en écriture) ;")
rep("tenue dans la transaction de chaque geste qui la change, contrôlée chaque nuit, avec l'index partiel (societe_id) de ses seules lignes non nulles ; index partiel (client_societe_id) des dossiers liés, pour la recopie du SIREN corrigé.",
    "nulle tant que le dossier est lié, changée par incrément dans la transaction de chaque geste qui la change, la fin du lien, la reliaison et chaque geste sur une fiche du dossier verrouillant la ligne du dossier en écriture avant d'en lire l'état, contrôlée chaque nuit pour un dossier au lien terminé d'un cabinet qui n'est pas en lecture seule, avec l'index partiel (societe_id) de ses seules lignes non nulles ; index (societe_id, lien_id), qui trouve le dossier du lien actif d'une société, lu sur l'index unique partiel de la table des liens, pour la recopie du SIREN corrigé.")
rep("le rattachement du foyer à un autre dossier lié et les effacements à leur terme.",
    "le rattachement du foyer à un autre dossier lié, l'effacement que demande « Effacer maintenant » et les effacements à leur terme.\n"
    "- **Relations d'un dossier** (table nouvelle, du cabinet) : une ligne par lien, née sans date de fin, unique par (societe_id, lien_id) ; une seule issue : la fin notée, « continue hors de PILIQI » avec la date du choix, le refus de la mission ou « reprise par la nouvelle relation » à la reliaison ; chaque pièce de la vigilance porte sa relation ; index partiels de l'« À faire » de la fin de la relation et de son rappel de chaque année.")
rep("- **Répartition d'une provision non imputée** (table nouvelle, de niveau Établissement du cabinet) :",
    "- **Répartition d'une provision non imputée** (table nouvelle, de niveau Établissement du cabinet, en ajout seul, `SELECT` et `INSERT` seulement, `BelongsToEtablissement`, avec RLS et `app:verifier-isolation`) :")
rep("déclencheur nommé qui la refuse quand le lien n'a pas pris fin, quand la société du cabinet est en lecture seule, ou quand la somme des parts n'est pas le reste non imputé, relu sous verrou.",
    "la note recopie sa date et la part gardée sur l'acompte, colonnes de suivi non figées ; déclencheur nommé qui la refuse quand le lien n'a pas pris fin, quand la société du cabinet ou l'établissement de l'acompte est en lecture seule, quand l'acompte a encore un reste dû, ou quand la somme des parts n'est pas le reste non imputé, relu sous verrou.")
rep("index partiel (etablissement_id, client_id) des acomptes au reste non imputé non nul ;",
    "index partiel (etablissement_id, client_id) des acomptes dont le reste non imputé dépasse la part gardée notée ;")
rep("- **Vigilance** : son effacement, par une seule fonction, filtrée par cabinet, cinq ans après",
    "- **Vigilance** : son effacement, relation par relation, par une seule fonction, filtrée par cabinet, cinq ans après")
rep("- **Journaux et jetons** : la note de la répartition,",
    "- **Journaux et jetons** : la note de la fin de la relation, le choix « continue hors de PILIQI » et la note du refus de la mission, au seul journal du cabinet ; la note de la répartition,")
rep("- **`app:verifier-isolation`** : chaque clé, contrainte et référence nouvelle ci-dessus.",
    "- **Verrous du départ** : la naissance d'un lien verrouille en partage la société du cabinet, après la société cliente ; « Quitter PILIQI », son annulation et la tâche du départ la verrouillent en écriture ; chaque lien finit dans sa propre transaction.\n"
    "- **`app:verifier-isolation`** : chaque clé, contrainte et référence nouvelle ci-dessus.")

# ---------------------------------------------------------------- TESTS
rep("(choisi, siège ouvert, plus ancien établissement ouvert, dossier relié",
    "(choisi, siège ouvert, plus ancien établissement ouvert, dernier fermé quand aucun n'est ouvert, dossier relié")
rep("un SIREN qui s'inscrit avant d'accepter, devenu demande de rattachement ;",
    "un SIREN qui s'inscrit avant d'accepter : invitation caduque, « Close » sans la raison, puis invitation nouvelle devenue demande de rattachement ;")
rep("« Honoraires à facturer » et provision refusés sans lettre signée des deux côtés.",
    "« Honoraires à facturer » et provision refusés sans lettre signée des deux côtés ; émission d'un brouillon refusée après la fin du lien ; facture refusée au cabinet qui n'est pas actif ou pas vérifié ; fiche d'un client lié jamais changée à la main, même par une requête forgée ; garde sans la politique de la fonction de verrou, qui refuse ; création d'un établissement du cabinet, sans client comptoir.")
rep("« À faire » fermé au dernier centime soldé, ouvert tant qu'il en reste un ; contrôle de nuit du montant à régler.",
    "« À faire » fermé au dernier centime soldé, ouvert tant qu'il en reste un, fermé pour ce qui reste dans un établissement fermé ; facture d'acompte impayée annulée par un avoir d'acompte ; part rendue comptée jusqu'à son avoir d'acompte ; table de la répartition sans `UPDATE` ni `DELETE` ; reliaison qui remet le montant à zéro ; contrôle de nuit du montant à régler.")
rep("refus de la mission qui fait partir les cinq ans de sa date ; effacement la veille gardé, le jour même fait.",
    "refus de la mission qui fait partir les cinq ans de sa date, son motif jamais montré à la société ; vigilance rangée par relation, celle de la relation en cours gardée après l'échéance de l'ancienne ; ancienne relation, reprise, sortie de l'« À faire » et de son rappel ; rappel de chaque année ; effacement la veille gardé, le jour même fait.")
rep("liste du départ, annulation avant la date d'effet, chaque lien fini, chaque invitation et demande « Close », chaque client prévenu ;",
    "liste du départ, avec l'encaissement à déclarer hors de PILIQI, annulation avant la date d'effet, chaque lien fini dans sa propre transaction, chaque invitation et demande « Close », chaque client prévenu à la confirmation, à l'annulation et au jour d'effet ; « Effacer maintenant » que le déclencheur du dossier au lien terminé laisse passer ;")
rep("recopie du SIREN corrigé seulement dans les dossiers liés de chaque cabinet, depuis son contexte ;",
    "recopie du SIREN corrigé seulement dans le dossier lié et ses fiches, depuis le contexte du cabinet ;")
rep("fin du lien et émission d'une facture ; fin du lien et note de la répartition ; deux naissances du même SIREN ; départ et facture au jour d'effet.",
    "fin du lien et émission d'un brouillon ; fin du lien et note de la répartition, imputation, avoir, écriture de production ou correction du SIREN ; deux naissances du même SIREN ; départ et naissance d'un lien ; deux « Depuis un dossier » du même dossier ; deux notes de la même répartition ; départ et facture au jour d'effet.")
rep("la répartition d'une provision, l'« À faire » à deux choix,",
    "« Reprendre l'identité du dossier », la répartition d'une provision, notée depuis sa facture ou son reçu d'acompte, l'« À faire » à deux choix et son rappel de chaque année,")

open(os.path.join(ICI, 'textes_proposition.py'), 'w', encoding='utf-8').write(t)
print(f'textes_proposition.py écrit ({len(t)} caractères)')

"""Correction du tour 1, suite : tables, équipe, production, conservation, données personnelles, lois, autres fichiers.

Appelé par corriger_tour1.py ; ne s'utilise pas seul.
"""

from corr_base import trouver, remplacer, raison, question, ligne_contenu, inserer_apres

R = '.claude/rules/'


def suite(entrees, nouvelle_entree):
    # ------------------------------------------------------------------ tables-de-la-base-suite.md
    ts = trouver(entrees, R + 'tables-de-la-base-suite.md', 'nouveau')
    remplacer(ts, "un dossier ayant au plus une fiche par établissement du cabinet ; la référence ne se montre jamais",
              "un dossier ayant au plus une fiche par établissement du cabinet ; un établissement d'un cabinet, sans "
              "caisse, n'a pas de client comptoir, que la contrainte interdit ; un déclencheur nommé refuse tout "
              "changement de `dossier_id` et, à la naissance de la fiche comme à tout changement de sa dénomination, "
              "de son SIREN ou de son adresse, un SIREN qui n'est pas celui de son dossier ; la référence ne se montre "
              "jamais")
    ligne_contenu(ts, '- Garde « client lié »',
        "- Garde « client lié » : dans un établissement d'un cabinet, un déclencheur nommé exige, pour toute nouvelle "
        "fiche client et pour toute facture, facture d'acompte ou reçu d'acompte, à sa naissance comme à son émission "
        "(passage de brouillon à émise et attribution du numéro), que la fonction de verrou du lien, "
        "`verrouiller_lien_actif`, faite comme le dit `tables-de-la-base.md` (« se verrouille par une fonction de la "
        "base faite pour cela »), rende la ligne du lien actif du dossier, verrouillée en partage ; aucune ligne rendue "
        "vaut refus, et la fin du lien verrouille cette ligne en écriture ; à la fin du lien, un brouillon du dossier se "
        "supprime seulement ; restent permis l'avoir, avoir d'acompte de la part rendue compris, le paiement, le lien de "
        "paiement, la relance, l'imputation et le remboursement noté d'un crédit, et la note de la répartition d'une "
        "provision non imputée (décision de Claude, option recommandée).")
    remplacer(ts, "sa reliaison à un nouveau lien, le rattachement de son foyer fiscal à un autre dossier lié par le "
                  "propriétaire du cabinet et les effacements à leur terme",
              "sa reliaison à un nouveau lien, le rattachement de son foyer fiscal à un autre dossier lié par le "
              "propriétaire du cabinet, l'effacement que demande « Effacer maintenant », fait par la fonction du rôle "
              "des migrations, et les effacements à leur terme")
    remplacer(ts, "est exigé dès la naissance (décision de Claude, option recommandée).",
              "est exigé dès la naissance ; l'index (societe_id, lien_id) trouve le dossier d'un lien (décision de "
              "Claude, option recommandée).")
    inserer_apres(ts, '- Dossiers du cabinet :', [
        "- Relations d'un dossier : une table du cabinet (`BelongsToSociete`), une ligne par lien du dossier, née sans "
        "date de fin dans la transaction de ce lien, par les clés composées (societe_id, dossier_id) → dossiers "
        "(societe_id, id) et (societe_id, lien_id, client_societe_id) → liens_cabinet (cabinet_id, id, societe_id), "
        "unique par (societe_id, lien_id) ; elle porte la date où son lien a pris fin et, par une contrainte nommée, une "
        "seule issue : la fin de la relation notée, « continue hors de PILIQI » avec la date du choix, le refus de la "
        "mission ou, quand une reliaison la trouve sans fin notée, « reprise par la nouvelle relation », écrite dans la "
        "transaction du nouveau lien ; chaque pièce de la vigilance (identification, revues, décisions) porte la "
        "référence composée de sa relation, et passe, à la reliaison, de la relation reprise à la nouvelle ; l'« À faire » "
        "de la fin de la relation à noter se lit sur un index partiel (societe_id) des relations au lien fini sans "
        "aucune issue, son rappel de chaque année sur un index partiel (societe_id, date du choix) des seules relations "
        "qui continuent hors de PILIQI, une relation reprise sortant des deux (décision de Claude, option recommandée)."])
    ligne_contenu(ts, "- Le SIREN d'un dossier lié suit celui de sa société",
        "- Le SIREN d'un dossier lié suit celui de sa société : la correction d'un SIREN par la procédure de l'éditeur "
        "le recopie, dans sa transaction et depuis le contexte du cabinet (voir `isolation-cabinets.md`, « à la "
        "correction du SIREN d'une société »), dans le dossier dont le lien avec cette société n'a pas pris fin et dans "
        "les fiches client de ce dossier, filtrées par le cabinet et le dossier ; le lien actif de la société se lit sur "
        "l'index unique partiel de la table des liens, mené par la société (voir `cabinets.md`, « au plus un lien "
        "actif »), le dossier sur l'index (societe_id, lien_id) et "
        "ses fiches par l'historique de ses établissements de facturation, chacune dans son établissement ; l'unicité "
        "(societe_id, siren) refuse une collision, que la procédure dit à l'éditeur ; un dossier au lien terminé garde "
        "son SIREN, sans rien apprendre de la société (décision de Claude, option recommandée).")
    ligne_contenu(ts, "- Répartition d'une provision non imputée",
        "- Répartition d'une provision non imputée à la fin du lien : une table de niveau Établissement du cabinet "
        "(`BelongsToEtablissement`, sécurité au niveau des lignes, contrôlée par `app:verifier-isolation`), en ajout "
        "seul, le rôle de PILIQI n'y ayant que `SELECT` et `INSERT` ; une ligne par acompte, par la clé composée "
        "(etablissement_id, acompte_id) → (etablissement_id, id) de l'acompte et l'unicité (etablissement_id, "
        "acompte_id) ; la part rendue et la part gardée en centimes, chacune positive ou nulle par une contrainte "
        "nommée ; la date et l'auteur ; la provision non imputée est la part encaissée d'un acompte qui ne s'est "
        "imputée sur aucune facture : le reste dû d'une facture d'acompte encore impayée ne se répartit pas et s'annule "
        "d'abord par un avoir d'acompte ; la note recopie sur l'acompte, dans sa transaction, sa date et la part gardée, "
        "colonnes de suivi que le déclencheur d'un document émis ne fige pas, comme son reste non imputé ; un acompte "
        "dont la répartition est notée ne s'impute plus jamais, même après une reliaison, sa part rendue se constatant "
        "par un avoir d'acompte ; un déclencheur nommé refuse la ligne quand le lien du dossier n'a pas pris fin, quand "
        "la société du cabinet ou l'établissement de l'acompte est en lecture seule, quand l'acompte a encore un reste "
        "dû, ou quand la somme des deux parts n'est pas le reste non imputé de l'acompte, relu sous verrou dans la "
        "transaction de la note (décision de Claude, option recommandée).")
    ligne_contenu(ts, '- Lectures de la fin du lien',
        "- Lectures de la fin du lien, chacune sur son index : un index partiel (etablissement_id, client_id) des seuls "
        "acomptes dont le reste non imputé dépasse la part gardée notée, nulle tant que rien n'est noté ; sur le "
        "dossier, la colonne du montant à régler depuis la fin du lien (reste non imputé des acomptes hors la part "
        "gardée notée, part rendue comprise jusqu'à son avoir d'acompte, reste dû des factures d'acompte impayées et "
        "crédits de ses fiches), en centimes, positive ou nulle par une contrainte nommée, nulle tant que le dossier est "
        "lié, changée par incrément dans la transaction de chaque geste qui la change (fin du lien, note de la "
        "répartition, avoir, imputation, remboursement noté, fermeture de l'établissement de l'acompte ou du crédit, qui "
        "en retire ce qui y reste, reliaison, qui la remet à zéro) ; la fin du lien, la reliaison et chacun de ces "
        "gestes sur une fiche du dossier verrouillent en écriture la ligne du dossier, lié ou au lien terminé, avant "
        "d'en lire l'état et de changer la colonne ; laissée à zéro quand la fin du lien vient du départ ou de la "
        "révocation du cabinet ; contrôlée par la vérification d'intégrité de chaque nuit (voir « Vitesse et tables de "
        "totaux », « La vérification d'intégrité de chaque nuit »), qui, pour un dossier au lien terminé d'un cabinet "
        "dont la société n'est pas en lecture seule, la compare à ces acomptes, factures et crédits dans les "
        "établissements ouverts du cabinet, et l'attend nulle pour tout autre dossier ; un index partiel (societe_id) "
        "de ses seules lignes non nulles, que lit l'« À faire » « [Client] : [montant] de provision ou de crédit reste "
        "à régler depuis la fin du lien. » ; les crédits de chaque fiche, lus dans `totaux_avoirs_ouverts` (décision "
        "de Claude, option recommandée).")
    remplacer(ts, "et chaque lecture de la fin du lien et du départ le sien, qui vérifie qu'elle passe par son index "
                  "(décision de Claude, option recommandée).",
              "et chaque lecture de la fin du lien et du départ le sien, qui vérifie qu'elle passe par son index ; s'y "
              "ajoutent : la création d'un établissement d'un cabinet, sans client comptoir ; la garde sans la "
              "politique de la fonction de verrou du lien, qui refuse ; tout changement de `dossier_id` et tout SIREN "
              "d'une fiche différent de celui de son dossier refusés, même par une requête forgée ; la table de la "
              "répartition sans `UPDATE` ni `DELETE` ; « Effacer maintenant » d'un cabinet parti, que le déclencheur du "
              "dossier au lien terminé laisse passer ; la vigilance d'une relation en cours gardée après l'échéance de "
              "l'ancienne, l'ancienne effacée à son terme (décision de Claude, option recommandée).")
    raison(ts, "Tour 1 : (T1-7) la garde vise aussi l'émission (passage de brouillon à émise, attribution du numéro), un "
               "brouillon se supprimant seulement à la fin du lien ; (T1-8) un déclencheur refuse tout changement de "
               "`dossier_id` et un SIREN de fiche différent de celui du dossier, et la correction du SIREN le recopie "
               "dans les fiches du dossier ; (T1-10, T1-21, T1-28) table des relations d'un dossier, une par lien, à laquelle "
               "se rattache la vigilance, une relation sans fin notée à la reliaison devenant « reprise par la nouvelle "
               "relation » et sortant de l'« À faire » et de son rappel, avec l'index de l'« À faire » de la fin de la relation et celui du rappel de "
               "chaque année (CMF, L. 561-12 : cinq ans après la cessation de chaque relation) ; (T1-11) la garde est "
               "écrite en positif, la fonction de verrou du lien nommée (`tables-de-la-base.md` l. 141 et 165 à 167), "
               "aucune ligne rendue valant refus, avec son test sans la politique ; (T1-13) pas de client comptoir dans "
               "un établissement d'un cabinet, que la contrainte interdit, avec le test de sa création ; (T1-14) la "
               "colonne du montant à régler change par incrément ; la fin du lien, la reliaison et chaque geste sur une "
               "fiche du dossier verrouillent le dossier en écriture avant d'en lire l'état, lié ou non, ce qui ferme la "
               "course ; son contrôle de nuit est nommé et ne compare qu'un dossier au lien terminé d'un cabinet qui "
               "n'est pas en lecture seule, la colonne étant attendue nulle ailleurs (« Vitesse et tables de totaux », dont la l. 19 la cite) ; (T1-15) la "
               "table de la répartition est en ajout seul, `BelongsToEtablissement`, avec RLS et "
               "`app:verifier-isolation` ; une facture d'acompte impayée s'annule par un avoir d'acompte, sans se "
               "répartir ; (T1-16) « Effacer maintenant » passe le déclencheur du dossier au lien terminé ; (T1-18) la "
               "reliaison remet la colonne à zéro, nulle tant que le dossier est lié, et une part gardée ne s'impute "
               "jamais ; (T1-19) la correction du SIREN passe par le lien actif de la société (index unique partiel de "
               "la table des liens, mené par la société, que dit `cabinets.md` l. 42), puis (societe_id, lien_id) : l'index (client_societe_id), qui n'était pas mené par la "
               "société (`tables-de-la-base.md` l. 99), disparaît ; (T1-20) l'index des acomptes au reste non imputé "
               "exclut la part gardée notée, la note recopiant sa date et la part gardée sur l'acompte, puisqu'un index "
               "partiel ne lit que les colonnes de sa table, et la part rendue reste comptée jusqu'à son avoir "
               "d'acompte ; ces colonnes de suivi ne sont pas figées, comme le reste non imputé (`tables-de-la-base.md` "
               "l. 178 ne fige que ce que les règles disent figé) ; (T1-5) la fermeture de l'établissement retire de la colonne "
               "ce qui y reste.")

    # ------------------------------------------------------------------ equipe-du-cabinet.md
    eq61 = trouver(entrees, R + 'equipe-du-cabinet.md', 61)
    remplacer(eq61, "son équipe se recomposant, l'identification du client se refaisant et une nouvelle lettre de mission "
                    "se signant dans « Mon cabinet » ;",
              "son équipe se recomposant, l'identification du client se refaisant, la vigilance de l'ancienne relation "
              "gardant son propre délai quand sa fin est notée (plus bas, « La vigilance anti-blanchiment ») et une "
              "nouvelle lettre de mission se signant dans « Mon cabinet » ; à la reliaison, le montant à régler depuis "
              "la fin du lien revient à zéro et son « À faire » se ferme : la provision dont la répartition restait à "
              "noter s'impute sur une facture du nouveau lien ou se constate par un avoir d'acompte, une part rendue déjà "
              "notée se constate par son avoir d'acompte et une part gardée ne s'impute jamais (voir « Tables de la "
              "base, suite ») ;")
    raison(eq61, "Tour 1 : (T1-4) C9, option a, écrite en entier : la vigilance de l'ancienne relation garde son propre "
                 "délai, la règle de la l. 76 disant qu'une relation sans fin notée se poursuit dans la nouvelle ; (T1-18) "
                 "à la reliaison, la note de la répartition étant refusée tant que le lien dure, la provision encore à "
                 "répartir s'impute ou se constate par un avoir d'acompte, le montant à régler revient à zéro et "
                 "l'« À faire » se ferme ; une part gardée ne s'impute jamais, sinon elle serait déduite deux fois.")

    eq63 = trouver(entrees, R + 'equipe-du-cabinet.md', 63)
    remplacer(eq63, "sinon le plus ancien de ses établissements ouverts ;",
              "sinon le plus ancien de ses établissements ouverts et, s'il n'en a aucun d'ouvert, le dernier qu'il a "
              "fermé, aucune fiche ni facture ne s'y faisant jusqu'à ce que le propriétaire en choisisse un ouvert ;")
    raison(eq63, "Tour 1 (T1-17) : un cabinet sans établissement ouvert reste actif (`cabinets.md` l. 35) et "
                 "l'établissement de facturation est exigé dès la naissance (`tables-de-la-base-suite.md`) : le "
                 "rattachement d'une déclaration, automatique, prend le dernier établissement fermé, plutôt que "
                 "d'attendre, ce qui retarderait le lien du client ; son test est dans `cabinets-suite.md`.")

    eq72 = trouver(entrees, R + 'equipe-du-cabinet.md', 72)
    remplacer(eq72, "toute ligne d'« Honoraires à facturer », facture, provision, dépôt, question ou lettre de mission et "
                    "tout changement d'établissement de facturation ; restent permis la note de la fin de la relation, "
                    "sur une facture déjà émise",
              "toute ligne d'« Honoraires à facturer », facture, émission d'un brouillon de facture, qui se supprime "
              "seulement, provision, dépôt, question ou lettre de mission et tout changement d'établissement de "
              "facturation ; restent permis la note de la fin de la relation et, tant que la société du cabinet et "
              "l'établissement de la facture ne sont pas en lecture seule (voir `cabinets-suite.md`, « Restent "
              "permis »), sur une facture déjà émise")
    remplacer(eq72, "hors la fin de la relation à noter et la provision ou le crédit à régler",
              "hors la fin de la relation à noter, son rappel de chaque année et la provision ou le crédit à régler")
    raison(eq72, "Tour 1 : (T1-7) l'émission d'un brouillon est refusée, le brouillon se supprimant seulement ; (T1-5) les "
                 "gestes permis demandent que l'établissement de la facture ne soit pas en lecture seule "
                 "(`societe-et-etablissements.md` l. 18), comme le dit « Restent permis » ; (T1-28) le rappel de chaque "
                 "année de la relation qui continue hors de PILIQI.")

    eq76 = trouver(entrees, R + 'equipe-du-cabinet.md', 76)
    remplacer(eq76, "puis s'efface ; la fin de la relation est la date que le propriétaire ou le signataire note dans le "
                    "dossier, et que",
              "puis s'efface ; elle se range par relation, une par lien du dossier, chaque nouveau lien ouvrant une "
              "relation sans date de fin : seule s'efface la vigilance d'une relation finie depuis cinq ans, et celle "
              "d'une relation sans fin notée au jour d'une reliaison se poursuit dans la nouvelle, l'ancienne, reprise, "
              "sortant de l'« À faire » ; la fin de la "
              "relation est la date que le propriétaire ou le signataire note pour la relation qu'elle termine, et que")
    remplacer(eq76, "les revues s'arrêtent et la note reste possible plus tard sur le dossier au lien terminé ;",
              "les revues s'arrêtent, la note reste possible plus tard sur le dossier au lien terminé et l'« À faire » "
              "la redemande chaque année à la date du choix ;")
    remplacer(eq76, "voir `cabinets-suite.md`, « Départ d'un cabinet » (CMF",
              "voir `cabinets-suite.md`, « Départ d'un cabinet » ; tables et index : voir « Tables de la base, "
              "suite » (CMF")
    raison(eq76, "Tour 1 : (T1-10, bloquant) la vigilance se range par relation et la fin se note pour chaque relation : "
                 "à la reliaison, la date de fin de l'ancienne relation, notée dans le dossier, aurait fait effacer "
                 "l'identification refaite pour la relation en cours cinq ans après l'ancienne fin, contre le CMF, "
                 "L. 561-12 (cinq ans à compter de la cessation de la relation) ; seule s'efface la vigilance d'une "
                 "relation finie depuis cinq ans, un nouveau lien ouvre une relation sans date de fin, et une relation "
                 "sans fin notée au jour de la reliaison se poursuit dans la nouvelle ; (T1-28) avec « La relation "
                 "continue hors de PILIQI », l'« À faire » redemande la fin chaque année (RGPD, art. 5, § 1, e) ; (T1-21) "
                 "les index de ces « À faire » sont nommés dans `tables-de-la-base-suite.md`, « Relations d'un "
                 "dossier ». `conservation-et-effacements.md` l. 34 est mise en accord (entrée du tour 1).")

    # ------------------------------------------------------------------ conservation-et-effacements.md l. 34 (nouvelle)
    nouvelle_entree(entrees, R + 'conservation-et-effacements.md', 34,
        "cinq ans après la fin de la relation avec le client ou le refus de la mission, notée dans le dossier (voir "
        "« Équipe et dossiers du cabinet »)",
        "relation par relation, cinq ans après la fin de la relation avec le client ou le refus de la mission, notés "
        "pour cette relation, ou, au départ ou à la révocation du cabinet, faute de fin notée, après la date où son "
        "lien a pris fin (voir « Équipe et dossiers du cabinet »)",
        "Tour 1 (T1-10, T1-28) : l'échéance de l'effacement de la vigilance suit la règle d'`equipe-du-cabinet.md` l. 76 : "
        "la vigilance se range par relation, une par lien du dossier, et seule s'efface celle d'une relation finie "
        "depuis cinq ans (CMF, L. 561-12) ; « notée dans le dossier » laissait croire à une seule date par dossier, "
        "qui aurait fait effacer trop tôt la vigilance d'un dossier relié ; au départ ou à la révocation du cabinet, "
        "faute de fin notée, la date où le lien a pris fin en tient lieu (`cabinets-suite.md`, « Départ d'un "
        "cabinet », QW30-8, option a). La couverture du lot laissait cette ligne (relevé A51) : le tour 1 la change, "
        "la marque de la ligne, « décision de Claude, option recommandée », couvrant le changement.",
        ['QW30-8'])

    # ------------------------------------------------------------------ comptabilite.md l. 17 (nouvelle)
    nouvelle_entree(entrees, R + 'comptabilite.md', 17,
        "la société reprend tout l'exercice dans PILIQI ;",
        "la société reprend tout l'exercice dans PILIQI ; si le lien prend fin après la clôture, avant la remise du FEC "
        "et des comptes annuels de l'exercice, le cabinet les lui remet hors de PILIQI, le dossier au lien terminé ne "
        "remettant plus rien (décret n° 2012-432, art. 156 et 163) (exercice clos non remis : décision de Claude, "
        "option recommandée, QW30-12) ;",
        "Tour 1 (T1-31) : « Tenue par mon cabinet » ne réglait que la fin du lien avant la clôture ; pour un exercice "
        "clos dont le FEC et les comptes ne sont pas encore remis, le dossier au lien terminé, en lecture seule "
        "(`equipe-du-cabinet.md` l. 72), ne remet plus rien (déclencheur de `tables-de-la-base-suite.md`) : le cabinet "
        "les remet au client hors de PILIQI, ce qui garde le dossier en lecture seule et ne fait travailler le cabinet "
        "dans PILIQI qu'avec ses clients liés ; la remise dans PILIQI après la fin du lien, qui demanderait une écriture "
        "hors portée nouvelle, est l'option b de QW30-12. Le message du départ (`cabinets-suite.md`) ne promet plus que "
        "ce qui est remis. La marque est bornée à la partie nouvelle.",
        ['QW30-12'])

    # ------------------------------------------------------------------ vitesse-et-tables-de-totaux.md l. 19 (nouvelle)
    nouvelle_entree(entrees, R + 'vitesse-et-tables-de-totaux.md', 19,
        "compare chaque total à ses documents et à ses écritures enregistrés",
        "compare chaque total, le montant à régler d'un dossier du cabinet compris (voir « Tables de la base, suite »), "
        "à ses documents et à ses écritures enregistrés",
        "Tour 1 (T1-14) : le contrôle de nuit de la colonne du montant à régler d'un dossier du cabinet "
        "(`tables-de-la-base-suite.md`, « Lectures de la fin du lien ») est nommé là où se dit la vérification "
        "d'intégrité de chaque nuit ; renvoi court, le fichier n'ayant que 183 caractères de marge.")

    # ------------------------------------------------------------------ production-comptable-du-cabinet.md
    pr27 = trouver(entrees, R + 'production-comptable-du-cabinet.md', 27)
    remplacer(pr27, "seul cas où un dossier importe un relevé (source des lignes : décision de Claude, option recommandée) ;",
              "seul cas où un dossier importe un relevé, qui ne compte pas dans la place du client (voir « Place des "
              "documents déposés ») (source des lignes : décision de Claude, option recommandée) ; les libellés des "
              "crédits s'y masquent, dès l'import pour un relevé importé et à l'affichage pour le partage, seuls restant "
              "leur date, leur montant et leur mode (libellés masqués : décision de Claude, option recommandée, "
              "QW30-13) ;")
    raison(pr27, "Tour 1 (T1-30) : les libellés de banque portent le nom de qui paie, souvent un patient ; pour que « PILIQI "
                 "n'y reçoit jamais l'identité d'un patient ni d'un client du professionnel » reste vrai, les libellés "
                 "des crédits se masquent, dès l'import pour un relevé importé et à l'affichage pour le partage de la "
                 "banque, dont les libellés portent les mêmes noms ; retirer la phrase toucherait au "
                 "secret dû aux patients, droit d'un tiers : c'est l'option b de QW30-13 ; le relevé importé ne compte pas "
                 "dans la place, `place-des-documents.md` l. 14 excluant déjà « les relevés bancaires ».")
    question(pr27, 'QW30-13')

    prf = trouver(entrees, R + 'production-comptable-du-cabinet.md', 'fin')
    remplacer(prf, "ne naît plus pour le dossier,", "ne naît ni ne s'émet plus pour le dossier, un brouillon se supprimant "
                                                     "seulement,")
    remplacer(prf, "dont la somme est le reste non imputé ;",
              "dont la somme est le reste non imputé ; le reste dû d'une facture d'acompte encore impayée ne se répartit "
              "pas : il s'annule d'abord par un avoir d'acompte ;")
    remplacer(prf, "tant qu'une répartition reste à noter ou un crédit à solder,",
              "tant qu'une répartition reste à noter, une part rendue à constater, une facture d'acompte à annuler ou un "
              "crédit à solder,")
    remplacer(prf, "(voir `cabinets-suite.md`, « Départ d'un cabinet »).",
              "(voir `cabinets-suite.md`, « Départ d'un cabinet ») ; de même, ce qui reste dans un établissement du "
              "cabinet qui se ferme sort de l'« À faire » et se règle hors de PILIQI.")
    raison(prf, "Tour 1 : (T1-7) aucune facture ne s'émet plus après la fin du lien, un brouillon se supprimant seulement ; "
                "(T1-15) une facture d'acompte impayée ne se répartit pas et s'annule par un avoir d'acompte, l'« À faire » "
                "la suivant jusque-là, comme une part rendue notée jusqu'à son avoir d'acompte ; (T1-5) ce qui reste dans un établissement du cabinet qui se ferme, en lecture seule "
                "(`societe-et-etablissements.md` l. 18), se règle hors de PILIQI, comme au départ (C10, option a).")

    # ------------------------------------------------------------------ demandes-repetees.md l. 23
    dr23 = trouver(entrees, R + 'demandes-repetees.md', 23)
    remplacer(dr23, "le changement de son établissement de facturation, la note de la fin de sa mission ;",
              "le changement de son établissement de facturation, la note de la fin de la relation, le choix « La "
              "relation continue hors de PILIQI » et la note du refus de la mission, ces trois au seul journal du "
              "cabinet, la société ne lisant au sien que la fin du lien, jamais son motif (notes de la relation et du "
              "refus : décision de Claude, option recommandée) ;")
    raison(dr23, "Tour 1 (T1-22) : la note de la fin de la relation, son choix « continue hors de PILIQI » et la note du "
                 "refus de la mission ont leur jeton et leur entrée au journal du cabinet ; la fin du lien qu'entraîne "
                 "le refus s'inscrit au journal des deux sociétés (`cabinets.md` l. 68), mais la société n'en lit "
                 "jamais le motif (CMF, L. 561-18, interdiction de révéler une déclaration de soupçon, à relire : "
                 "W30-9).")

    # ------------------------------------------------------------------ donnees-personnelles.md (fin)
    dpf = [e for e in entrees if e['fichier'] == R + 'donnees-personnelles.md' and e['ligne'] == 'fin'
           and e['apres'].startswith('- Clients d')]
    assert len(dpf) == 1
    dpf = dpf[0]
    remplacer(dpf, "l'e-mail de l'invitation nomme le cabinet, responsable de ces données, avec ses coordonnées, dit à quoi "
                   "sert l'adresse, combien de temps elle se garde et les droits de la personne, et renvoie, pour ce que "
                   "PILIQI traite pour le cabinet, à la politique de confidentialité de PILIQI ;",
              "l'e-mail de l'invitation, ou la page d'information à laquelle il renvoie, donne au nom du cabinet, "
              "responsable de ces données, toutes les informations de l'article 14, § 1 et 2, du RGPD qui "
              "s'appliquent : l'identité et les coordonnées du cabinet et de son délégué à la protection des données "
              "s'il en a un, la finalité et la base juridique, ses intérêts légitimes quand ils en sont la base, les "
              "catégories de données, leurs destinataires, dont PILIQI, son sous-traitant, la durée de leur "
              "conservation, les droits de la personne, dont celui d'introduire une réclamation auprès de la CNIL, et "
              "la source des données (le cabinet et le répertoire Sirene) ; il renvoie, pour ce que PILIQI traite pour "
              "le cabinet, à la politique de confidentialité de PILIQI ;")
    remplacer(dpf, "(RGPD, art. 5, § 1, c et e, et 14, § 1, a et c, § 2, a et c, et § 3, b)",
              "(RGPD, art. 5, § 1, c et e, et 14, § 1 et 2, et § 3, b)")
    raison(dpf, "Tour 1 (T1-24) : l'art. 14 du RGPD demande aussi la base juridique (§ 1, c), les catégories (§ 1, d), "
                "les destinataires, dont PILIQI (§ 1, e), les intérêts légitimes (§ 2, b), la réclamation auprès d'une "
                "autorité de contrôle (§ 2, e) et la source (§ 2, f) ; l'e-mail, ou sa page d'information (second "
                "niveau), les donne toutes au nom du cabinet, responsable ; la citation devient « 14, § 1 et 2, et § 3, "
                "b », comme W30-12 (texte officiel relu par la relecture du lot).")

    dpt = [e for e in entrees if e['fichier'] == R + 'donnees-personnelles.md' and e['ligne'] == 'fin'
           and e['apres'].startswith('## ')]
    assert len(dpt) == 1
    raison(dpt[0], "Tour 1 (T1-6) : une ligne vide avant ce titre se proposerait comme une ligne « fin » vide, que l'outil "
                   "de contrôle refuse (« apres » vide), et un saut de ligne dans « apres » est refusé de même : le titre "
                   "suit donc la ligne de liste ; en Markdown (CommonMark), un titre ATX interrompt la liste et se lit "
                   "comme un titre.")

    # ------------------------------------------------------------------ lois-a-relire-suite.md (fin)
    LS = R + 'lois-a-relire-suite.md'
    fins = [e for e in entrees if e['fichier'] == LS and e['ligne'] == 'fin']
    titre = [e for e in fins if e['apres'].startswith('### ')]
    assert len(titre) == 1
    raison(titre[0], "Tour 1 (T1-6) : une ligne vide avant ce titre se proposerait comme une ligne « fin » vide, que l'outil "
                     "de contrôle refuse (« apres » vide) : le titre suit la ligne de liste W30-8 ; en Markdown "
                     "(CommonMark), un titre ATX interrompt la liste et se lit comme un titre.")
    w9 = [e for e in fins if '**W30-9**' in e['apres']][0]
    remplacer(w9, "Code monétaire et financier, L. 561-5, L. 561-8 et L. 561-12, et décret n° 2012-432, art. 156 et 157 : "
                  "identification avant la relation, refus ou fin",
              "Code monétaire et financier, L. 561-5, L. 561-8, L. 561-12 et L. 561-18 (ce dernier pas encore relu), et "
              "décret n° 2012-432, art. 151, 156 et 157 : identification avant la relation, lettre de mission écrite, "
              "refus ou fin")
    remplacer(w9, "la date du refus servant de départ pour un refus de la mission.",
              "la date du refus servant de départ pour un refus de la mission, ce que le cabinet ne peut révéler au client "
              "d'une déclaration de soupçon (motif d'un refus de la mission jamais montré à la société).")
    remplacer(w9, "`cabinets-suite.md`, « Causes de la fin d'un lien ».",
              "`cabinets-suite.md`, « Causes de la fin d'un lien » et « Seulement ses clients liés » ; "
              "`demandes-repetees.md`, « la note du refus de la mission ».")
    raison(w9, "Tour 1 : (T1-27) le décret n° 2012-432, art. 151 (contrat écrit : la lettre de mission), s'ajoute, cité "
               "par QW30-10 avec le CMF, L. 561-5 ; (T1-22) le CMF, L. 561-18 (interdiction de révéler une déclaration de "
               "soupçon), qui fonde le motif du refus de la mission jamais montré à la société, s'ajoute, pas encore "
               "relu sur sa source officielle (la relecture n'a pu l'ouvrir).")
    w10 = [e for e in fins if '**W30-10**' in e['apres']][0]
    remplacer(w10, "et décret n° 2012-432, art. 156, 158 et 168 : mission interrompue, honoraires libres, rétention",
              "et décret n° 2012-432, art. 156, 158, 163, dernier alinéa, et 168 : mission interrompue, honoraires "
              "libres, transmission du dossier, rétention")
    remplacer(w10, "Règle : `production-comptable-du-cabinet.md`, « Fin du lien et honoraires ».",
              "Règles : `production-comptable-du-cabinet.md`, « Fin du lien et honoraires » ; `comptabilite.md`, "
              "« avant la remise du FEC et des comptes annuels ».")
    raison(w10, "Tour 1 (T1-31) : le FEC et les comptes d'un exercice clos, pas encore remis à la fin du lien, se remettent "
                "hors de PILIQI (`comptabilite.md` l. 17) : décret n° 2012-432, art. 156 (mission interrompue sans "
                "préjudice pour le client) et art. 163, dernier alinéa (transmission du dossier), qui quitte W30-12 "
                "(T1-26).")
    w12 = [e for e in fins if '**W30-12**' in e['apres']][0]
    remplacer(w12, "RGPD, art. 5, § 1, c, 14, § 1, a et c, § 2, a et c, et § 3, b, 17, § 1, a, et 28, § 3, g, et décret "
                   "n° 2012-432, art. 163, dernier alinéa : données des seuls clients liés, adresse de l'invitation et "
                   "information à la première communication (le cabinet, responsable, et ses coordonnées),",
              "RGPD, art. 5, § 1, c, 14, § 1 et 2, et § 3, b, 17, § 1, a, et 28, § 3, g : données des seuls clients "
              "liés, adresse de l'invitation et information à la première communication (toutes les informations de "
              "l'article 14, au nom du cabinet, responsable),")
    remplacer(w12, "(RGPD, art. 5, 14, 17 et 28 ; décret n° 2012-432, art. 163)", "(RGPD, art. 5, 14, 17 et 28)",
              cle='raison')
    raison(w12, "Tour 1 : (T1-24) l'information de l'invitation suit tout l'art. 14, § 1 et 2 ; (T1-26) l'art. 163, dernier "
                "alinéa, ne fonde pas l'attente des copies avant « Effacer maintenant » : il quitte cette entrée, la "
                "règle ne citant plus que le RGPD, art. 28, § 3, g ; il passe à W30-10 pour la transmission des travaux "
                "non remis.")

    # ------------------------------------------------------------------ catalogue.md l. 75
    ca75 = trouver(entrees, R + 'catalogue.md', 75)
    remplacer(ca75, "où une fiche ne naît que du dossier d'un client lié (voir",
              "où une fiche ne naît que du dossier d'un client lié et n'en change l'identité que par « Reprendre "
              "l'identité du dossier » (voir")
    raison(ca75, "Tour 1 (T1-8) : dans un établissement d'un cabinet, l'identité d'une fiche ne se saisit jamais, malgré "
                 "« Clients : modifier » (l. 28) : seul « Reprendre l'identité du dossier » la change (`cabinets-suite.md`, "
                 "« Fiche d'un client lié »).")

    # ------------------------------------------------------------------ isolation-cabinets.md
    ic77 = trouver(entrees, R + 'isolation-cabinets.md', 77)
    remplacer(ic77, "le dossier de chaque cabinet dont le lien avec elle n'a pas pris fin (identifiant et SIREN seulement), "
                    "lu sur l'index partiel (client_societe_id) des dossiers liés et mis au nouveau SIREN depuis le "
                    "contexte de ce cabinet, filtré par lui",
              "le dossier du cabinet dont le lien avec elle n'a pas pris fin (identifiant et SIREN seulement), trouvé "
              "par le lien actif de la société, puis mis au nouveau SIREN, avec les fiches client de ce dossier, depuis "
              "le contexte de ce cabinet, filtré par lui")
    raison(ic77, "Tour 1 : (T1-19) le dossier se trouve par le lien actif de la société, sur un index mené par la société, "
                 "l'index (client_societe_id) disparaissant ; (T1-8) le SIREN corrigé se recopie aussi dans les fiches "
                 "client du dossier, données du cabinet écrites depuis son contexte.")
    ic81 = trouver(entrees, R + 'isolation-cabinets.md', 81)
    remplacer(ic81, "et le propriétaire de chaque client, pour le prévenir, depuis le contexte de sa société",
              "et le propriétaire de chaque client, pour le prévenir, de même dès la confirmation du départ et à son "
              "annulation, depuis le contexte de sa société")
    raison(ic81, "Tour 1 (T1-25) : chaque client est prévenu dès la confirmation du départ et à son annulation, pas "
                 "seulement au jour d'effet (`cabinets-suite.md`, « Départ d'un cabinet » ; décret n° 2012-432, "
                 "art. 156).")

    # ------------------------------------------------------------------ CLAUDE.md, ligne du tableau de tables-de-la-base-suite.md
    cl38 = trouver(entrees, 'CLAUDE.md', 38)
    remplacer(cl38, "dossiers et invitations du cabinet, foyer fiscal rattaché,",
              "dossiers et invitations du cabinet, relations d'un dossier et leur vigilance, foyer fiscal rattaché,")
    raison(cl38, "Tour 1 (T1-10) : la suite nomme aussi les relations d'un dossier, auxquelles se rattache la vigilance.")

    # ------------------------------------------------------------------ nouveau-piliqi.md (fin)
    np = trouver(entrees, R + 'nouveau-piliqi.md', 'fin')
    remplacer(np, "l'« À faire » à deux choix de la fin de la relation et celui de la provision ou du crédit à régler",
              "l'« À faire » à deux choix de la fin de la relation, son rappel de chaque année et celui de la provision "
              "ou du crédit à régler")
    remplacer(np, "l'avis du départ dans l'« À faire » de chaque client,",
              "l'avis du départ dans l'« À faire » de chaque client, à la confirmation, à l'annulation et au jour "
              "d'effet,")
    remplacer(np, "la note du refus de la mission,",
              "la note du refus de la mission, les libellés masqués des crédits de « Recettes et dépenses »,")
    raison(np, "Tour 1 (T1-25, T1-28, T1-30) : l'avis du départ aux clients dès la confirmation et à l'annulation, le rappel "
               "de chaque année de la relation qui continue hors de PILIQI et les libellés masqués des crédits attendent "
               "aussi leur image.")

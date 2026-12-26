# Génère proposition.json (W29) depuis le texte réel des fichiers : chaque « avant » est la ligne lue,
# chaque « apres » la ligne entière, bâtie par des remplacements qui doivent tomber une seule fois,
# ou donnée entière. Contrôle ensuite le résultat sur une copie en mémoire.
import json
import sys
from pathlib import Path

DEPOT = Path("/home/user/piliqiediteur")
SORTIE = Path("/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W29-proprietaire-vend/proposition.json")

R = ".claude/rules/"

# (fichier, ligne, remplacements [(ancien, nouveau)] ou None, ligne entière ou None, raison)
CHANGEMENTS = [
    # --- CLAUDE.md
    ("CLAUDE.md", 107, None,
     "- Le propriétaire vend, facture et encaisse d'office dans chaque établissement de sa société, sans rien cocher (dans un cabinet, il y facture, sans caisse), et coche les autorisations des autres comptes (`comptes-et-equipe.md`, `cabinets.md`).",
     "Rappel qui vaut partout : la case disparaît ; le propriétaire vend d'office et coche les autorisations des autres (décision de l'éditeur)."),

    # --- comptes-et-equipe.md
    (R + "comptes-et-equipe.md", 32,
     [("il y a tous les droits sans qu'aucune autorisation ne lui soit demandée, et ne vend que dans les établissements où il a coché « Je vends moi-même ici ».",
       "il y a tous les droits sans qu'aucune autorisation ne lui soit demandée, vente comprise, et coche celles des autres comptes.")],
     None,
     "Définition du propriétaire : la vente rejoint « tous les droits » ; il coche les autorisations des autres (décision de l'éditeur)."),
    (R + "comptes-et-equipe.md", 33, None,
     "    - Vente : dans chaque établissement de sa société, hors d'un établissement d'un cabinet, il a d'office, sans case ni geste, les autorisations de vente (créer et émettre un ticket ou une facture, enregistrer un encaissement, utiliser un bon d'avoir, vendre sans stock) et une caisse personnelle, comme celle de tout vendeur ; ses ventes et ses encaissements sont à son nom et comptent au tableau de bord « Vendeurs ».",
     "La case, son geste, son mot de passe redemandé, ses trois écrans, son décochage et ses deux journaux disparaissent ; ce qu'elle donnait (autorisations de vente, caisse personnelle, ventes à son nom, « Vendeurs ») devient d'office dans chaque établissement d'une entreprise (décision de l'éditeur)."),
    (R + "comptes-et-equipe.md", 34, None,
     "    - Dans un établissement d'un cabinet d'expertise comptable, il a d'office l'autorisation « Facturer » (créer et émettre une facture, enregistrer un encaissement), sans ticket, bon d'avoir, vente sans stock ni caisse personnelle (voir « Cabinets d'expertise comptable », « Ce que voit un cabinet ») (« Facturer » : décision de Claude, option recommandée).",
     "L'ancienne ligne (le propriétaire qui ne vend pas) n'a plus lieu d'être ; sa place reçoit la règle du cabinet, avec la définition de « Facturer », qui n'était écrite que dans la ligne de la case et doit survivre (décision de l'éditeur ; le nom et le contenu de « Facturer » restent une décision de Claude)."),
    (R + "comptes-et-equipe.md", 35,
     [("par un compte autorisé à vendre dans cet établissement, lui-même s'il y vend ;",
       "par lui-même ou par un compte autorisé à vendre dans cet établissement ;")],
     None,
     "« s'il y vend » supposait un propriétaire qui peut ne pas vendre."),
    (R + "comptes-et-equipe.md", 54,
     [("y compris celles de vente, qu'il n'exerce lui-même que là où il a coché « Je vends moi-même ici », hors",
       "y compris celles de vente, qu'il a lui-même d'office, hors")],
     None,
     "Seule la réserve de la case s'efface ; il coche toujours toutes les autorisations des autres (décision de l'éditeur)."),
    (R + "comptes-et-equipe.md", 92,
     [(": le propriétaire seulement dans un établissement où « Je vends moi-même ici » était cochée au moment de la vente, jamais",
       ": le propriétaire dans chaque établissement de sa société tant qu'il en est le propriétaire, jamais"),
      ("la base refuse toute autre vente et tout autre encaissement en leur nom.",
       "la base refuse toute autre vente et tout autre encaissement en leur nom, comme au nom d'un ancien propriétaire à qui la vente n'est pas cochée.")],
     None,
     "La garde de la base ne lit plus une case : le propriétaire vend tant qu'il l'est ; l'ancien propriétaire, devenu administrateur, n'a la vente que cochée (comptes-et-equipe.md, l. 38)."),
    (R + "comptes-et-equipe.md", 93, None,
     "  - Caisse : un compte autorisé à vendre n'a sa caisse personnelle ouverte que dans un établissement à la fois ; le propriétaire, qui vend dans chaque établissement, et un administrateur autorisé à vendre dans plusieurs ferment leur caisse d'un établissement avant d'en ouvrir une dans un autre ; un paiement noté hors des caisses en un autre mode que les espèces se note dans tout établissement où le compte encaisse (voir « Caisse et clôtures ») ; un établissement d'un cabinet n'a pas de caisse personnelle ; une personne qui a un compte dans deux établissements peut avoir une caisse ouverte avec chacun (paiements hors des caisses : décision de Claude, option recommandée).",
     "Tout propriétaire d'une entreprise de plusieurs établissements entre dans « une caisse à la fois » ; la règle vise la caisse personnelle (ventes à la caisse et espèces), pas un virement ou un chèque noté depuis une fiche, qui va « Hors des caisses » (caisse-et-clotures.md, l. 119) ; le membre du cabinet, qui n'a pas de caisse personnelle (cabinets.md, l. 100), sort de la phrase."),
    (R + "comptes-et-equipe.md", 103, None,
     "    - Dans une entreprise, elle attend que toutes les caisses personnelles du propriétaire soient fermées ; quand elle passe, le nouveau propriétaire vend d'office dans chaque établissement, ou y facture dans un cabinet, sans rien cocher, et garde la caisse qu'il avait déjà ouverte ; la transmission verrouille la ligne de la société avant de relire ces caisses, et toute vente, tout encaissement et toute ouverture de caisse relisent le propriétaire sous un verrou partagé de cette ligne, si bien qu'aucune vente de l'ancien propriétaire ne passe après elle, chaque paire avec son test du groupe `concurrence` (caisse gardée et verrous : décision de Claude, option recommandée).",
     "Plus de décochage ni de case à recocher : le nouveau propriétaire vend d'office ; l'attente des caisses fermées reste pour une entreprise, sans objet dans un cabinet ; la vente et la transmission se sérialisent pour qu'aucune vente de l'ancien propriétaire ne passe après le passage de la propriété."),
    (R + "comptes-et-equipe.md", 107,
     [("toutes les autorisations d'établissement sauf celles de vente)",
       "toutes les autorisations d'établissement sauf « Facturer »)")],
     None,
     "Dans un cabinet, l'autorisation de vente s'appelle « Facturer » ; l'ancien propriétaire la perd et le nouveau la lui coche s'il le veut."),

    # --- caisse-et-clotures.md
    (R + "caisse-et-clotures.md", 18,
     [("Le propriétaire qui a coché « Je vends moi-même ici » dans un établissement, hors d'un établissement d'un cabinet, y a une caisse personnelle à son nom,",
       "Le propriétaire a, dans chaque établissement de sa société, hors d'un établissement d'un cabinet, une caisse personnelle à son nom,")],
     None,
     "La caisse personnelle du propriétaire ne naît plus de la case ; aucune clôture ni aucun ticket Z n'est propre à une caisse personnelle (l. 16, 17, 38, 48 inchangées)."),

    # --- achats-et-stock.md
    (R + "achats-et-stock.md", 68,
     [("les responsables de l'établissement le sont toujours ; le propriétaire l'est dans un établissement où il a coché « Je vends moi-même ici », jamais ailleurs ;",
       "les responsables de l'établissement et le propriétaire le sont toujours ;")],
     None,
     "« Vendre sans stock » : le propriétaire l'a d'office partout, comme les responsables."),

    # --- prix-et-tva.md
    (R + "prix-et-tva.md", 69,
     [("l'ont toujours (le propriétaire, sur une ligne de ticket ou de facture, seulement dans un établissement où il a coché « Je vends moi-même ici »).",
       "l'ont toujours.")],
     None,
     "Remises et prix d'un service : la réserve de la case s'efface."),

    # --- paiements-et-avoirs.md
    (R + "paiements-et-avoirs.md", 31,
     [("dans l'établissement, le propriétaire seulement dans un établissement où il a coché « Je vends moi-même ici », ses paiements étant alors à son nom, comme ceux de tout vendeur ; ailleurs, il n'encaisse pas (voir",
       "dans l'établissement et le propriétaire dans chaque établissement de sa société, ses paiements étant à son nom, comme ceux de tout vendeur (voir")],
     None,
     "Qui encaisse : le propriétaire encaisse dans chaque établissement ; l'exception du paiement en ligne, sans vendeur, reste."),

    # --- integrations-et-paiement-en-ligne.md (seule la clause du propriétaire)
    (R + "integrations-et-paiement-en-ligne.md", 34,
     [(", le propriétaire seulement là où il a coché « Je vends moi-même ici » ;",
       ", le propriétaire dans chaque établissement ;")],
     None,
     "Seule la clause du propriétaire change (le reste de la ligne relève du lot W30) : il crée et retire le lien de paiement dans chaque établissement."),

    # --- societe-et-etablissements.md
    (R + "societe-et-etablissements.md", 21,
     [("(paramètres, activités, « Je vends moi-même ici »)", "(paramètres, activités)")],
     None,
     "La case n'est plus une modification d'un établissement."),
    (R + "societe-et-etablissements.md", 103,
     [("émise par un compte autorisé à vendre dans l'établissement (le propriétaire seulement s'il y a coché « Je vends moi-même ici »), porte",
       "émise par le propriétaire ou par un compte autorisé à vendre dans l'établissement, porte")],
     None,
     "Facture rectificative après correction du SIREN : le propriétaire l'émet dans tout établissement."),

    # --- tableau-de-bord.md
    (R + "tableau-de-bord.md", 13,
     [("et par le propriétaire seulement dans les établissements où il a coché « Je vends moi-même ici », ses ventes",
       "et par le propriétaire dans chaque établissement de sa société, ses ventes")],
     None,
     "« Vendeurs » : le propriétaire vend dans chaque établissement ; ses ventes comptent comme celles de tout vendeur (il n'y paraît que là où il a vendu, comme tout vendeur)."),
    (R + "tableau-de-bord.md", 33,
     [("et, dans un établissement où il a coché « Je vends moi-même ici », les siens à faire",
       "et, dans chaque établissement, les siens à faire")],
     None,
     "« À faire » : ses propres ventes et encaissements (à son nom) partout ; ceux de l'équipe restent « À surveiller », comme pour un responsable (suite directe de la décision de l'éditeur, sans marque)."),

    # --- demonstration.md
    (R + "demonstration.md", 26,
     [("le propriétaire ne vendant que dans les établissements où il a coché « Je vends moi-même ici »,",
       "le propriétaire vendant dans chaque établissement de sa société, ou y facturant dans un cabinet,")],
     None,
     "La démonstration suit la règle nouvelle ; ses données fixes suivront (maquette)."),

    # --- emails-audit-fichiers.md
    (R + "emails-audit-fichiers.md", 38,
     [(", leurs activités et la case « Je vends moi-même ici » du propriétaire compris)", ", leurs activités comprises)")],
     None,
     "Le geste de la case, qui s'inscrivait au journal d'audit, disparaît ; les entrées déjà écrites restent (ajout seul)."),

    # --- inscription-et-verification.md
    (R + "inscription-et-verification.md", 71,
     [("sa page du lien d'inscription ne montre ni activité ni caisse, son étape de vente s'y appelant « Votre facturation », et qui y facture suit",
       "sa page du lien d'inscription ne montre ni activité, ni caisse, ni étape de vente, son propriétaire y facturant d'office dans chaque établissement, et qui y facture suit")],
     None,
     "L'étape « Votre facturation » ne portait que la case « Je facture moi-même ici » : elle disparaît, comme l'étape « Votre vente » d'une entreprise (relevé de la maquette : L2 se retire, 6 étapes deviennent 5)."),

    # --- administration-de-l-editeur.md
    (R + "administration-de-l-editeur.md", 51,
     [("l'ancien propriétaire devient administrateur comme à une transmission.",
       "l'ancien propriétaire devient administrateur comme à une transmission, et ses caisses personnelles encore ouvertes se ferment d'office dans la même transaction, avec la mention « fermée automatiquement » sur leur relevé (caisses : décision de Claude, option recommandée).")],
     None,
     "Le transfert forcé ne peut pas attendre les caisses d'un propriétaire absent ; il les ferme d'office, comme la clôture du jour (caisse-et-clotures.md, l. 38), l'ancien propriétaire perdant la vente."),

    # --- cabinets.md
    (R + "cabinets.md", 25,
     [("Y facturent son propriétaire, là où il coche « Je facture moi-même ici », et les membres",
       "Y facturent son propriétaire, d'office, et les membres"),
      ("(noms : décision de Claude, option recommandée)", "(« Facturer » : décision de Claude, option recommandée)")],
     None,
     "Le propriétaire du cabinet facture d'office dans chaque établissement du cabinet ; la marque de Claude ne vise plus que le nom « Facturer » (le nom « Je facture moi-même ici » disparaît)."),

    # --- equipe-du-cabinet.md
    (R + "equipe-du-cabinet.md", 15,
     [("comme dans un vrai cabinet d'expertise comptable, et, dans les établissements du cabinet, avec les autorisations d'établissement que le propriétaire lui y coche, jamais précochées.",
       "comme dans un vrai cabinet d'expertise comptable ; dans les établissements du cabinet, le propriétaire a d'office tous les droits, « Facturer » compris, et chaque membre les autorisations d'établissement que le propriétaire lui y coche, jamais précochées.")],
     None,
     "« Chacun » comprenait le propriétaire, qui ne se coche rien : il a d'office « Facturer » ; les membres gardent les autorisations cochées par lui."),
    (R + "equipe-du-cabinet.md", 58,
     [("toutes les autorisations d'établissement sauf celles de vente.", "toutes les autorisations d'établissement sauf « Facturer ».")],
     None,
     "Vocabulaire du cabinet : l'ancien propriétaire perd « Facturer » ; le nouveau la lui coche s'il le veut."),
    (R + "equipe-du-cabinet.md", 65,
     [("la facture d'honoraires s'émet par un compte autorisé à vendre dans cet établissement, comme toute facture",
       "la facture d'honoraires s'émet par le propriétaire du cabinet ou par un membre à qui il coche « Facturer » dans cet établissement, comme toute facture")],
     None,
     "Qui émet la facture d'honoraires : le propriétaire d'office, les membres avec « Facturer » (« autorisé à vendre » ne vaut pas dans un cabinet)."),
    (R + "equipe-du-cabinet.md", 67,
     [("les honoraires (forfait, temps passé, provision, travail en plus, honoraire complémentaire lié à un résultat seulement où l'ordonnance n° 45-2138, art. 24, le permet, périodicité) et le budget de temps,",
       "les honoraires (forfait, avec le montant HT de chacune de ses périodes, mois, trimestre ou année, et sa facture au début ou à la fin de chacune, temps passé, provision, travail en plus, honoraire complémentaire lié à un résultat seulement où l'ordonnance n° 45-2138, art. 24, le permet, périodicité) et le budget de temps, le mandat de débours s'il y en a un, explicite et préalable, de payer au nom et pour le compte du client contre compte rendu (BOI-TVA-BASE-10-10-30, § 220),")],
     None,
     "Facturer comme les experts-comptables : la lettre fixe le montant de chaque période du forfait (mensualités) et le moment de sa facture, sans partage par PILIQI ; un débours n'est hors base de la TVA qu'avec un mandat explicite et préalable (BOFiP, § 220)."),

    # --- production-comptable-du-cabinet.md
    (R + "production-comptable-du-cabinet.md", 28,
     [("le forfait de chaque période,",
       "le forfait de chaque période (au montant et à la date, début ou fin de la période, que fixe la lettre, PILIQI ne le partageant jamais ; chaque mensualité est une facture ordinaire de sa période),")],
     None,
     "Mensualités : chaque période du forfait se propose au montant et à la date de la lettre ; une facture peut s'émettre au début de la période qu'elle couvre (service-public.fr, « Facturation ») ; aucune règle d'arrondi n'est nécessaire."),
    (R + "production-comptable-du-cabinet.md", 29,
     [("dès que son inscription est vérifiée, comme sur ses lettres de mission et ses livrables ;",
       "dès que son inscription est vérifiée et jusqu'à sa radiation constatée, comme sur ses lettres de mission et ses livrables, la facture sortant avant et après sans titre ni mention de l'Ordre (ordonnance n° 45-2138, art. 20), le travail fait avant la radiation se facturant toujours ; une association de gestion et de comptabilité y porte l'indication du conseil régional à la suite du tableau duquel elle est inscrite (décret n° 2012-432, art. 153) ; chaque ligne proposée par « Honoraires à facturer » dit la mission, la nature (forfait, provision, temps passé, travail en plus) et la période facturées (CGI, ann. II, art. 242 nonies A), et la facture cite la date de la version de la lettre de mission qu'elle suit ;")],
     None,
     "Mentions d'une facture d'honoraires : après une radiation constatée, plus de titre (usage abusif, art. 20) ; une association de gestion et de comptabilité suit l'art. 153 ; la désignation de chaque prestation est précise (art. 242 nonies A)."),
    (R + "production-comptable-du-cabinet.md", "fin", None,
     "- Débours et frais d'une facture d'honoraires : dans un établissement d'un cabinet, une ligne « Débours » ne vaut que pour une somme payée au nom et pour le compte du client sous le mandat de débours de sa lettre de mission (voir « Équipe et dossiers du cabinet », « Lettre de mission »), avec sa pièce, ce que rappelle l'aide de la ligne : « Un débours demande le mandat du client dans la lettre de mission ; sans lui, la somme est un frais et porte la TVA. » ; les frais du cabinet qu'il refacture (déplacements, logiciels, affranchissement) sont des lignes de service, à la TVA de ses honoraires, jamais des débours (BOI-TVA-BASE-10-10-30, § 200 à 230) (décision de Claude, option recommandée).",
     "Débours d'un cabinet : condition du mandat explicite et frais refacturés soumis à la TVA (BOFiP lu, § 200 à 230) ; règle tout à fait nouvelle, ajoutée à la fin."),

    # --- missions-du-cabinet.md
    (R + "missions-du-cabinet.md", 47, None,
     "  - Il ne tient que des pièces, des notes, des échéances (déclaration de revenus, impôt sur la fortune immobilière), datées par le calendrier fiscal, et, comme tout dossier, sa lettre de mission, passée avec le dirigeant, client particulier, et signée hors de PILIQI, et ses honoraires, facturés à sa fiche client de particulier, sans SIREN, dans l'établissement de facturation du dossier (décret n° 2012-432, art. 151) ; les documents que la société remet au dirigeant (bulletins, IFU, relevés de dividendes) s'y déposent comme pièces. PILIQI n'y calcule ni l'impôt sur le revenu ni l'impôt sur la fortune immobilière, n'y fait aucun inventaire du patrimoine et ne télétransmet aucune déclaration de revenus : ces travaux, quand la lettre du foyer les confie au cabinet, se font hors de PILIQI (décret n° 2012-432, art. 151-2) (lettre et honoraires : décision de Claude, option recommandée).",
     "Un contrat écrit avec chaque client est obligatoire (décret, art. 151) : le dossier du foyer fiscal a sa lettre et ses honoraires ; « Il ne tient que… » et « ce que demanderait une lettre de mission propre » empêchaient de facturer cette mission comme les experts-comptables ; la fin de la ligne dit que ces travaux, confiés par la lettre du foyer, restent hors de PILIQI."),

    # --- lois-a-relire.md
    (R + "lois-a-relire.md", "fin", None,
     "- **W29-1** (source non officielle) · Code de la consommation, L. 111-2, R. 111-2, L. 221-5 et L. 221-18 ; ordonnance n° 45-2138, art. 18 et 20, et décret n° 2012-432, art. 153, 154 et 158 à 163, avec les décrets n° 2025-483 et n° 2025-506, qui les ont peut-être changés : à un client particulier, avant le contrat, numéro de TVA, assureur ou garant, ses coordonnées et la couverture géographique de l'assurance du cabinet, et rétractation d'une lettre de mission signée à distance ou hors du cabinet ; titre et mention du tableau avant la vérification et après une radiation, mention d'une association de gestion et de comptabilité ; honoraires contestés et confrère qui reprend un client. Règles : `equipe-du-cabinet.md`, « Lettre de mission » ; `production-comptable-du-cabinet.md`, « La facture d'honoraires est une facture ordinaire ».",
     "Ce que la recherche n'a lu que par extrait ou dans le recueil de l'Ordre (pas au Journal officiel) se relit avant le lot ; R. 111-2 n'est pas écrit dans les règles tant qu'il n'est pas relu (la règle de la lettre de mission recevra peut-être ce cas, soumis alors à l'éditeur)."),

    # --- feuille-de-route.md
    (".claude/feuille-de-route.md", 15,
     [("propriétaire qui supervise sans vendre,", "propriétaire qui vend d'office dans chaque établissement et coche les autorisations des autres,")],
     None,
     "L'étape 1 décrivait un propriétaire qui supervise sans vendre."),
    (".claude/feuille-de-route.md", 16,
     [("(par société 1 propriétaire, qui ne vend pas, au moins", "(par société 1 propriétaire, qui vend dans plusieurs établissements, une caisse ouverte à la fois, au moins")],
     None,
     "La campagne de tests prévoyait un propriétaire qui ne vend pas, qui n'existe plus ; elle exerce le propriétaire qui vend partout, une caisse à la fois."),
]


def lignes_de(fichier):
    texte = (DEPOT / fichier).read_text(encoding="utf-8")
    return texte, texte.split("\n")


def main():
    erreurs = []
    sortie = []
    copies = {}
    for fichier, ligne, remplacements, entiere, raison in CHANGEMENTS:
        if fichier not in copies:
            texte, lignes = lignes_de(fichier)
            copies[fichier] = {"origine": texte, "lignes": list(lignes), "fins": [], "nb": len(lignes)}
        c = copies[fichier]
        if ligne == "fin":
            avant = ""
            apres = entiere
            c["fins"].append(apres)
        else:
            avant = c["lignes"][ligne - 1]
            if remplacements is not None:
                apres = avant
                for ancien, nouveau in remplacements:
                    n = apres.count(ancien)
                    if n != 1:
                        erreurs.append(f"{fichier}:{ligne} : « {ancien[:60]}… » trouvé {n} fois")
                        continue
                    apres = apres.replace(ancien, nouveau)
            else:
                apres = entiere
            # indentation et puce gardées
            retrait_avant = avant[: len(avant) - len(avant.lstrip(" "))]
            retrait_apres = apres[: len(apres) - len(apres.lstrip(" "))]
            if retrait_avant != retrait_apres:
                erreurs.append(f"{fichier}:{ligne} : indentation changée")
            if avant.lstrip().startswith("- ") != apres.lstrip().startswith("- "):
                erreurs.append(f"{fichier}:{ligne} : puce changée")
            if apres == avant:
                erreurs.append(f"{fichier}:{ligne} : rien ne change")
            c["lignes"][ligne - 1] = apres
        if "\n" in apres:
            erreurs.append(f"{fichier}:{ligne} : retour à la ligne dans « apres »")
        if "désormais" in apres.lower():
            erreurs.append(f"{fichier}:{ligne} : « désormais »")
        if apres.count("décision de Claude") > 1 and ligne != 103:
            pass
        sortie.append({"fichier": fichier, "ligne": ligne, "avant": avant, "apres": apres, "raison": raison})

    # contrôles sur la copie en mémoire
    for fichier, c in copies.items():
        lignes = c["lignes"]
        if c["fins"]:
            # le fichier finit par un saut de ligne : la dernière entrée vide reste en dernier
            if lignes and lignes[-1] == "":
                lignes = lignes[:-1] + c["fins"] + [""]
            else:
                lignes = lignes + c["fins"]
        nouveau = "\n".join(lignes)
        if len(lignes) != c["nb"] + len(c["fins"]):
            erreurs.append(f"{fichier} : nombre de lignes changé")
        if fichier.startswith(".claude/rules/") and len(nouveau) >= 40000:
            erreurs.append(f"{fichier} : {len(nouveau)} caractères (40 000 ou plus)")
        c["nouveau"] = nouveau
        print(f"{fichier}: {len(c['origine'])} -> {len(nouveau)} caractères")

    # aucune « moi-même ici » ne reste
    restes = []
    for f in sorted((DEPOT / ".claude/rules").glob("*.md")) + [DEPOT / "CLAUDE.md", DEPOT / ".claude/feuille-de-route.md"]:
        rel = str(f.relative_to(DEPOT))
        texte = copies[rel]["nouveau"] if rel in copies else f.read_text(encoding="utf-8")
        for i, l in enumerate(texte.split("\n"), 1):
            if "moi-même ici" in l:
                restes.append(f"{rel}:{i}")
    if restes:
        erreurs.append("« moi-même ici » reste : " + ", ".join(restes))
    motifs = ["s'il y vend", "là où il vend", "vend lui-même", "sans vendre", "ne vend pas", "ne vend que", "Votre vente", "Votre facturation", "étape de vente", "qui ne vend", "s'il y facture", "lui-même s'il"]
    for f in sorted((DEPOT / ".claude/rules").glob("*.md")) + [DEPOT / "CLAUDE.md", DEPOT / ".claude/feuille-de-route.md"]:
        rel = str(f.relative_to(DEPOT))
        texte = copies[rel]["nouveau"] if rel in copies else f.read_text(encoding="utf-8")
        for i, l in enumerate(texte.split("\n"), 1):
            for m in motifs:
                k = l.find(m)
                if k >= 0:
                    print(f"RESTE {rel}:{i} « {m} » : …{l[max(0, k - 140):k + 100]}…")

    # integrations l. 34 : seule la clause du propriétaire
    for e in sortie:
        if e["fichier"].endswith("integrations-et-paiement-en-ligne.md"):
            a, b = e["avant"], e["apres"]
            if a.replace(", le propriétaire seulement là où il a coché « Je vends moi-même ici » ;", ", le propriétaire dans chaque établissement ;") != b:
                erreurs.append("integrations l. 34 : autre chose que la clause du propriétaire change")

    SORTIE.write_text(json.dumps(sortie, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"{len(sortie)} entrées écrites ({sum(1 for e in sortie if e['ligne'] != 'fin')} lignes remplacées, {sum(1 for e in sortie if e['ligne'] == 'fin')} ajoutées à la fin)")
    if erreurs:
        print("ERREURS :")
        for e in erreurs:
            print(" -", e)
        sys.exit(1)
    print("Contrôles : aucune erreur")


main()

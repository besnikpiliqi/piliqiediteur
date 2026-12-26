import json, os, sys

R = "/home/user/piliqiediteur/.claude/rules/"
OUT = "/tmp/claude-0/s/776445562285/scratchpad/tri-code/"
SUF = " (décision de Claude, option recommandée, 20/12/2026, {q}, question posée à l'éditeur)."

import subprocess
BASE_COMMIT = "034999391beebbed6493f87659b9c2aa46bf0b90"
_cache = {}
def texte_base(f):
    # les règles lues sont celles du commit 03499939 (lecture seule : git show)
    return subprocess.run(["git", "-C", "/home/user/piliqiediteur", "show", BASE_COMMIT + ":.claude/rules/" + f],
                          capture_output=True, check=True).stdout.decode("utf-8")
def lignes(f):
    if f not in _cache:
        _cache[f] = texte_base(f).split("\n")
    return _cache[f]

erreurs = []
def r(f, n, t):
    ls = lignes(f)
    if n < 1 or n > len(ls) or t not in ls[n - 1]:
        erreurs.append("%s:%d  [%s]" % (f, n, t[:90]))
    return {"fichier": f, "ligne": n, "texte": t}

def q(qid, titre, contexte, a, b):
    return {"id": qid, "titre": titre, "contexte": contexte,
            "options": [{"l": "a", "texte": a}, {"l": "b", "texte": b}]}

def regle_a(f, n, ajout, qid):
    ls = lignes(f)
    old = ls[n - 1].rstrip()
    if not old.endswith("."):
        erreurs.append("fin de ligne sans point : %s:%d" % (f, n))
    return {"fichier": f, "ligne_remplacee": n,
            "nouveau_texte": old + " " + ajout + SUF.format(q=qid)}

T = []
def e(id, parties, ecran, boutons, pages, classe, regles, code, question=None, texte=None):
    T.append({"id": id, "parties": parties, "ecran": ecran, "boutons": boutons,
              "pages_exemple": pages, "classe": classe, "regles": regles,
              "ce_que_fait_le_code": code, "question": question,
              "texte_de_regle_option_a": texte})

# T01 établissement principal
e("T01", ["19", "24", "09", "25", "1"],
  "Indiquer un établissement comme principal (« siège ») : confirmation et effet",
  27, ["images-module-19/E19.9-ceder-etablissement", "images-module-24/E24.5-etablissements-compte-ce-mois",
       "images-module-24/E24.5-fermer-un-etablissement-fenetre", "images-module-09/E9.12-etablissements-adresse-de-reception"],
  "B",
  [r("societe-et-etablissements.md", 96, "aucun n'a de privilège sur les autres, un établissement principal peut seulement être indiqué."),
   r("comptes-et-equipe.md", 45, "seul un administrateur qui a l'accès à tous les établissements, ainsi autorisé, en crée et change leur code, leur SIRET ou l'établissement principal"),
   r("isolation-et-lectures.md", 24, "(être l'établissement principal, un rang, un nombre) ne se montre qu'au propriétaire et à un administrateur qui a accès à tous les établissements"),
   r("achats-et-stock.md", 93, "un établissement cédé ne change plus de SIRET et ne devient pas l'établissement principal"),
   r("societe-et-etablissements.md", 93, "Territoire du siège : il se lit au répertoire Sirene, au code de la commune de l'établissement siège"),
   r("abonnements-formules.md", 36, "c'est le siège s'il a été dans une période d'activité ce jour-là"),
   r("livre-de-police-et-occasion.md", 24, "ceux qu'il quitte et où il va pour l'établissement principal, celui de l'établissement principal pour un autre"),
   r("demandes-repetees.md", 37, "Les autres gestes sont protégés par leur état ou une contrainte d'unicité.")],
  "Décidé : le propriétaire ou l'administrateur de tous les établissements ainsi autorisé change l'établissement principal ; seuls eux le voient ; un établissement cédé ne le devient pas ; le siège, lui, se lit au répertoire Sirene. Reste ouvert : ce que l'indication change (siège, territoire du siège, établissement compris du forfait), un seul principal ou non, et la trace du geste ; les pages l'appellent « siège ».",
  q("QW15-1", "Ce que change l'établissement principal indiqué",
    "Les pages des parties 9, 19, 24 et 25 offrent « Indiquer comme principal » et appellent cet établissement « siège » (27 boutons). Les règles disent qu'il « peut seulement être indiqué » et qui le change, mais pas s'il remplace le siège lu au répertoire Sirene (territoire du siège, établissement compris du forfait), ni s'il n'y en a qu'un, ni comment le geste se trace.",
    "Une simple indication, un seul établissement principal à la fois par société (unicité en base) : il ne change ni le siège lu au répertoire Sirene, ni le territoire du siège, ni l'établissement compris du forfait, et ne sert que là où une règle le nomme (lieux de la déclaration du livre de police, R. 321-2) ; un établissement cédé ne le devient pas ; le changement se confirme et s'inscrit au journal d'audit de la société avec l'ancien et le nouveau ; l'écran dit « établissement principal », jamais « siège ».",
    "L'établissement principal indiqué devient le siège pour PILIQI : il remplace le siège lu au répertoire Sirene pour le territoire du siège et pour l'établissement compris du forfait."),
  regle_a("societe-et-etablissements.md", 96,
    "L'établissement principal est une indication, un seul à la fois par société, ce que la base garantit, que le propriétaire ou l'administrateur autorisé change après une confirmation, l'écran disant « établissement principal », jamais « siège » : il ne change ni le siège lu au répertoire Sirene, ni le territoire du siège, ni l'établissement compris du forfait, et ne sert que là où une règle le nomme (livre de police, R. 321-2) ; un établissement cédé ne le devient pas ; chaque changement s'inscrit au journal d'audit de la société, avec l'ancien et le nouveau", "QW15-1"))

# T02 changement de SIRET
e("T02", ["25", "1", "09", "19", "24"],
  "Changer le SIRET d'un établissement (déménagement)", 9,
  ["images-module-25/E25.7-etablissements", "images-module-1/A-etablissements", "images-module-1/A-modification",
   "images-module-09/E9.12-etablissements-adresse-de-reception"],
  "A",
  [r("societe-et-etablissements.md", 105, "Un changement de SIRET (déménagement) se fait par la société, contrôlé au répertoire Sirene, prend effet le jour même, garde le même établissement et son historique, et l'ancien SIRET reste réservé."),
   r("societe-et-etablissements.md", 105, "Un déménagement qui change le territoire de l'établissement"),
   r("comptes-et-equipe.md", 45, "en crée et change leur code, leur SIRET ou l'établissement principal"),
   r("inscription-et-verification.md", 53, "Chaque nouvel établissement, changement de SIRET ou réouverture est contrôlé au répertoire Sirene avant toute vente."),
   r("inscription-et-verification.md", 54, "Le premier contrôle concluant fixe le territoire de l'établissement, qui ne change plus"),
   r("facture-electronique.md", 25, "un changement de SIRET retire l'ancienne adresse et inscrit la nouvelle le même jour"),
   r("livre-de-police-et-occasion.md", 24, "Au changement de SIRET d'un établissement qui a un livre ouvert"),
   r("achats-et-stock.md", 93, "un établissement cédé ne change plus de SIRET")],
  "Le propriétaire ou l'administrateur de tous les établissements ainsi autorisé saisit le nouveau SIRET ; PILIQI le contrôle au répertoire Sirene avant toute vente ; s'il change le territoire, le geste est refusé et renvoie à un nouvel établissement ; sinon le même établissement garde son historique dès le jour même, l'ancien SIRET reste réservé, l'adresse de facture électronique change le même jour, et l'« À faire » rappelle la déclaration au commissariat quand un livre de police est ouvert ; refusé pour un établissement cédé.")

# T03 vérifié après appel
e("T03", ["1c", "25", "20", "23", "24"],
  "« Vérifié après appel » sur une facture reçue avec un autre compte (carte « Comptes bancaires à vérifier »)", 18,
  ["images-module-1d/images-module-20-N20.4-carte-comptes-bancaires-a-verifier-administrateur", "images-module-25/E25.8", "images-module-24/E24.6"],
  "A",
  [r("tableau-de-bord.md", 44, "pour le propriétaire et l'administrateur coché « Gérer les fournisseurs de la société », la carte « Comptes bancaires à vérifier »"),
   r("tableau-de-bord.md", 44, "dont le compte de paiement diffère du compte enregistré, avec les quatre derniers caractères des deux comptes, jusqu'à « Vérifié »"),
   r("demandes-repetees.md", 29, "marquer « Vérifié » une facture reçue avec un autre compte"),
   r("vitesse-et-tables-de-totaux.md", 64, "marque posée à leur réception par la tâche qui les lit et levée par « Vérifié »"),
   r("facture-electronique.md", 51, "s'ils diffèrent, elle entre dans la carte « Comptes bancaires à vérifier »")],
  "Le propriétaire ou l'administrateur coché « Gérer les fournisseurs de la société », pour une facture d'un établissement de sa portée, marque « Vérifié » : la marque se lève et la facture quitte la carte ; le geste porte son jeton et s'inscrit au journal d'audit avec les quatre derniers caractères seulement ; il ne change pas le compte enregistré du fournisseur, qui ne change que par son propre geste. Les rapports citaient `catalogue.md` l. 105, qui vise l'enregistrement d'un compte, pas ce geste.")

# T04 retrait d'un appareil de confiance
e("T04", ["2", "2b"],
  "Profil après « Retirer » un appareil de confiance", 21,
  ["images-module-2/P6", "images-module-2/P7", "images-module-2/P8"],
  "A",
  [r("connexion-et-securite.md", 47, "l'appareil se retire à tout moment depuis le profil, sous « Appareils de confiance »"),
   r("emails-audit-fichiers.md", 117, "appareil de confiance : jusqu'à son expiration (30 jours) ou son retrait"),
   r("connexion-et-securite.md", 58, "chacun avec « Déconnecter », et « Déconnecter tous les autres appareils », qui demande le mot de passe")],
  "« Retirer » efface l'appareil de confiance du compte sans redemander ni mot de passe ni code (aucune règle ne le demande ; « Déconnecter » un seul appareil ne le demande pas non plus) ; la ligne quitte la liste « Appareils de confiance », et la prochaine connexion depuis cet appareil redemande le code.")

# T05 modèles répétés
e("T05", ["06", "26"],
  "Liste des modèles de factures répétées (« Modèles répétés »)", 6,
  ["images-module-06/E6.2-factures-nature-et-recherche", "images-module-06/F6.12", "images-module-26/E26.5-liste-factures"],
  "A",
  [r("documents-de-vente.md", 116, "un modèle répété prépare, à chaque date prévue, le brouillon d'une facture qui revient"),
   r("documents-de-vente.md", 117, "son rythme (mois, trimestre, semestre, année), son jour"),
   r("documents-de-vente.md", 118, "il se suspend, reprend ou s'arrête, et ne se supprime jamais ; un vendeur ne voit que ses modèles, sauf avec « voir celles de toute l'équipe »"),
   r("documents-de-vente.md", 120, "« Modèle répété à revoir »"),
   r("demandes-repetees.md", 33, "la création, la modification, la suspension, la reprise et l'arrêt d'un modèle répété")],
  "« Modèles répétés » ouvre la liste des modèles de l'établissement que le compte lit (un vendeur, les siens seuls, sauf « voir celles de toute l'équipe ») : client, rythme, prochaine date, fin, état (actif, suspendu, arrêté, à revoir) ; créer, modifier, suspendre, reprendre et arrêter, chacun avec son jeton et son entrée au journal d'audit ; jamais de suppression.")

# T06 vérifier la signature d'une clôture
e("T06", ["06"],
  "Résultat de « Vérifier la signature » d'une clôture du mois, de l'exercice ou d'une fin anticipée", 3,
  ["images-module-06/N6.5-fiche-d-un-mois", "images-module-06/N6.5-fiche-d-un-exercice", "images-module-06/N6.5-fin-anticipee"],
  "C",
  [r("caisse-et-clotures.md", 64, "Chaque mois et chaque exercice de l'établissement ont une clôture signée, écrite une seule fois"),
   r("caisse-et-clotures.md", 120, "chacune numérotée sans trou et chaînée par l'empreinte de sa ligne précédente"),
   r("livre-de-police-et-occasion.md", 23, "« Chaîne des empreintes vérifiée le JJ/MM/AAAA à HH:MM : intacte. » ou la rupture trouvée, qui prévient aussi l'éditeur"),
   r("outillage.md", 76, "de quoi vérifier les signatures")],
  "Aucune règle ne dit ce que fait ni ce que montre « Vérifier la signature » d'une clôture : à demander.",
  q("QW15-2", "Résultat de « Vérifier la signature » d'une clôture",
    "Les fiches d'une clôture du mois, d'un exercice et d'une fin anticipée (partie 6) ont « Vérifier la signature ». Les règles disent que la clôture est signée et chaînée, et comment le livre de police dit sa chaîne vérifiée, pas ce que fait ce bouton.",
    "Pour qui lit la clôture, le serveur recalcule son empreinte, vérifie sa signature et son chaînage à la clôture précédente, sans rien écrire d'autre que l'alerte d'une rupture ; la fiche dit « Signature vérifiée le JJ/MM/AAAA à HH:MM : intacte. » ou la rupture trouvée, qui prévient aussi l'éditeur, comme la chaîne du livre de police.",
    "Pas de bouton : la signature ne se vérifie que par les archives signées remises à la société et par la vérification de chaque nuit."),
  regle_a("caisse-et-clotures.md", 64,
    "« Vérifier la signature », sur la fiche d'une clôture, pour qui la lit, recalcule son empreinte, vérifie sa signature et son chaînage à la clôture précédente, sans rien écrire d'autre que l'alerte d'une rupture, et dit « Signature vérifiée le JJ/MM/AAAA à HH:MM : intacte. » ou la rupture trouvée, qui prévient aussi l'éditeur", "QW15-2"))

# T07 Afficher une ligne du registre
e("T07", ["06"],
  "Détail d'une ligne du registre signé (« Afficher »)", 15,
  ["images-module-06/E6.8-registre-attestation-et-archives"],
  "C",
  [r("caisse-et-clotures.md", 120, "il tient six suites, chacune numérotée sans trou et chaînée par l'empreinte de sa ligne précédente"),
   r("caisse-et-clotures.md", 120, "sa liste les montre ensemble, dans l'ordre de leurs horodatages, et son pied compte la somme des six")],
  "Aucune règle ne dit ce que montre une ligne du registre ouverte : à demander.",
  q("QW15-3", "Ce que montre « Afficher » d'une ligne du registre signé",
    "Chaque ligne du registre signé (E6.8, 15 boutons) a « Afficher ». La règle dit ce que tient le registre et comment sa liste se range, pas ce que montre une ligne.",
    "« Afficher » ouvre la fiche de la ligne, lue par son uuid dans l'établissement actif, sans rien écrire : suite, numéro, horodatage, opérateur, document désigné par son numéro (un lien vers sa fiche seulement pour qui la lit), empreinte entière, empreinte de la ligne précédente et signature entière.",
    "Pas de détail : la liste montre déjà ce qu'une ligne porte, le bouton disparaît, et les empreintes entières ne se lisent que dans les archives signées."),
  regle_a("caisse-et-clotures.md", 120,
    "« Afficher », sur une ligne du registre, ouvre sa fiche, lue par son uuid dans l'établissement actif, sans rien écrire : suite, numéro, horodatage, opérateur, document désigné par son numéro, avec un lien vers sa fiche pour qui la lit, empreinte entière, empreinte de la ligne précédente et signature entière", "QW15-3"))

# T08 export du registre
e("T08", ["26", "06"],
  "Export du journal ou du registre de la caisse (« Exporter le journal (CSV) »)", 4,
  ["images-module-26/E26.5-liste-registre-telephone", "images-module-06/E6.8-registre-attestation-et-archives"],
  "A",
  [r("emails-audit-fichiers.md", 77, "les éditions et les listes s'exportent en CSV et en XLSX"),
   r("emails-audit-fichiers.md", 78, "fait précéder d'une apostrophe un texte qui commence comme une formule"),
   r("emails-audit-fichiers.md", 79, "Chaque export s'inscrit au journal d'audit de la société dont il sort les données"),
   r("tableau-de-bord.md", 89, "les éditions et les listes gardent leurs exports"),
   r("caisse-et-clotures.md", 120, "sa liste les montre ensemble, dans l'ordre de leurs horodatages")],
  "« Exporter » sort en CSV ou en XLSX les lignes de la liste affichée (sa période, ses filtres, ses colonnes), un texte qui commence comme une formule précédé d'une apostrophe, l'export inscrit au journal d'audit de la société ; le bouton offre les deux formats, pas le seul CSV.")

# T09 nomination
e("T09", ["26", "05", "09", "10", "11", "19", "20", "21", "23", "24", "25"],
  "« Annuler la nomination » et « Garder » (nomination d'un responsable par un administrateur)", 60,
  ["images-module-26/E26.2", "images-module-26/F26.17", "images-module-26/F26.20", "images-module-24/E24.4", "images-module-09/E9.8-a-faire-de-la-societe"],
  "A",
  [r("comptes-et-equipe.md", 43, "le propriétaire en est prévenu et peut l'annuler en un clic ou la garder, chaque geste inscrit au journal d'audit"),
   r("comptes-et-equipe.md", 44, "« Gardez-la, ou annulez-la : <compte> redevient <rôle d'avant>, avec ses autorisations d'avant."),
   r("comptes-et-equipe.md", 44, "avec les boutons « Annuler la nomination » et « Garder », chacun suivant la garde de son geste"),
   r("comptes-et-equipe.md", 44, "une nomination déjà décidée, ou refaite depuis, est refusée sans rien écrire")],
  "« Annuler la nomination » rend au compte son rôle et ses autorisations d'avant ; « Garder » confirme la nomination ; l'un ou l'autre retire la carte de l'« À faire » et s'inscrit au journal d'audit ; une carte périmée (nomination déjà décidée ou refaite) est refusée sans rien écrire.")

# T10 démonstration
e("T10", ["10", "11", "09", "20", "23", "24", "1c", "05", "26"],
  "« Créer ma démonstration » (démonstration propre à la société)", 17,
  ["images-module-11/E11.5", "images-module-26/F26.17", "images-module-24/E24.4"],
  "exclu",
  [r("demonstration.md", 18, "elle remplace le site de démonstration (copies, bases modèles, lien de chaque société"),
   r("demonstration.md", 19, "le premier lot du code supprime ce site"),
   r("demonstration.md", 20, "un simple lien y mène, depuis les pages publiques du site de PILIQI comme depuis l'espace d'une société")],
  "Rien ne se code : la démonstration propre à une société n'existe plus ; la carte « Ma démonstration » disparaît (F26.17) ; seul un lien mène à la démonstration publique.")

# T11 supprimer une charge à valider
e("T11", ["20", "20b", "09", "17", "10"],
  "Confirmation « Supprimer » une charge à valider", 115,
  ["images-module-20", "images-module-09/E9.7-charges-a-valider-d-une-facture-recue"],
  "A",
  [r("charges-et-tva.md", 46, "Avant la validation, qui l'a déposée ou qui valide la supprime."),
   r("charges-et-tva.md", 48, "Chaque geste porte son jeton de demande répétée et s'inscrit au journal d'audit de la société (catégorie « opérations »)"),
   r("emails-audit-fichiers.md", 95, "hors les fichiers d'une charge supprimée avant sa validation ou d'un brouillon d'achat ou d'avoir fournisseur supprimé, effacés avec elle ou avec lui")],
  "« Supprimer », sur une charge à valider, par qui l'a déposée ou qui valide, après une confirmation : la charge et ses fichiers s'effacent, le geste porte son jeton et s'inscrit au journal d'audit (catégorie « opérations ») ; une charge validée ne se supprime jamais.")

# T12 ajouter un type de charge
e("T12", ["09", "09-exemples", "20", "20b", "10"],
  "Fenêtre « Ajouter un type de charge »", 25,
  ["images-module-09/E9.7-charges-a-valider-d-une-facture-recue", "images-module-09-exemples"],
  "B",
  [r("charges-et-tva.md", 31, "la liste de PILIQI, que la société complète de ses types, par son propriétaire ou l'administrateur coché, jamais par le comptable"),
   r("comptabilite.md", 49, "charge validée : le compte de son type (table datée des types de charge)"),
   r("charges-et-tva.md", 61, "La nature de chaque ligne, que propose le type de la charge"),
   r("charges-et-tva.md", 75, "Le mois de TVA proposé est celui de la pièce pour des biens"),
   r("emails-audit-fichiers.md", 65, "(types de charge marqués « achat »)")],
  "Décidé : qui ajoute un type (le propriétaire ou l'administrateur coché, jamais le comptable). Reste ouvert : les champs du type, qui portent le compte de l'écriture, la nature proposée (TVA déductible), biens ou services (mois de TVA) et la marque « achat ».",
  q("QW15-4", "Champs d'un type de charge ajouté par la société",
    "La fenêtre « Ajouter un type de charge » (parties 9, 20, 20b) n'est décrite par aucune règle. Un type porte pourtant le compte de l'écriture, la nature proposée de chaque ligne (TVA déductible), biens ou services (mois de TVA) et la marque « achat » du registre des achats.",
    "Le type de la société se crée par son nom, unique dans la société, sous un type de PILIQI qu'il précise et dont il reprend, sans les changer, le compte, la nature, biens ou services et la marque « achat » ; création, archivage et suppression avec jeton et journal d'audit.",
    "Chaque propriété se choisit librement : compte de charge, nature proposée, biens ou services, marque « achat »."),
  regle_a("charges-et-tva.md", 31,
    "Un type de la société se crée par son nom, unique dans la société, sous un type de PILIQI qu'il précise et dont il reprend, sans les changer, le compte, la nature proposée, biens ou services et la marque « achat » ; la création, l'archivage et la suppression d'un type portent leur jeton et s'inscrivent au journal d'audit de la société", "QW15-4"))

# T13 supprimer un type
e("T13", ["09", "09-exemples", "20", "20b"],
  "Confirmation « Supprimer un type » de charge", 25,
  ["images-module-09/E9.7-charges-a-valider-d-une-facture-recue", "images-module-09-exemples"],
  "A",
  [r("charges-et-tva.md", 31, "un type qu'aucune charge ne porte se supprime, un type qui sert s'archive."),
   r("charges-et-tva.md", 31, "par son propriétaire ou l'administrateur coché, jamais par le comptable")],
  "« Supprimer » ne s'offre qu'à un type de la société qu'aucune charge ne porte, ce que la base contrôle ; un type qui sert s'archive ; par le propriétaire ou l'administrateur coché, jamais par le comptable.")

# T14 voir la pièce
e("T14", ["09", "17"],
  "Lecture de la pièce d'une charge (« Voir la pièce »)", 28,
  ["images-module-09/E9.7-charges-a-valider-d-une-facture-recue"],
  "A",
  [r("emails-audit-fichiers.md", 104, "Une pièce reçue se télécharge toujours en pièce jointe, jamais affichée dans une page de PILIQI, sauf la copie nettoyée d'une photo, qui peut s'afficher dans l'écran de lecture des pièces"),
   r("charges-et-tva.md", 21, "La pièce d'une charge née d'une facture de PILIQI, qui nomme chaque établissement compté, ne se lit que par qui voit tous les établissements de la société")],
  "« Voir la pièce » télécharge chaque fichier en pièce jointe ; seule la copie nettoyée d'une photo s'affiche dans l'écran de lecture des pièces ; la pièce d'une facture de PILIQI ne s'ouvre qu'à qui voit tous les établissements, sans message pour les autres.")

# T15 Justificatifs
e("T15", ["16", "2", "2b", "17", "18"],
  "Page « Justificatifs » du menu de l'expert-comptable déclaré", 11,
  ["images-module-16/N16.1-pieces-acces-incomplets", "images-module-2/P10-profil-expert-comptable"],
  "B",
  [r("cabinet-hors-des-etablissements.md", 38, "banque en lecture seule, justificatifs déposés, factures électroniques reçues, paie, juridique ; l'expert-comptable déclaré lit dans l'espace de la société ce que la société y tient de chacun"),
   r("isolation-cabinets.md", 28, "ses justificatifs déposés hors d'une demande et ses factures électroniques reçues, pour les rôles comptables du dossier"),
   r("comptabilite.md", 23, "La page « Pièces » de la comptabilité ne montre, à qui la tient, que les pièces qui attendent un geste : justificatifs déposés"),
   r("echanges-cabinet-client.md", 23, "dépôts à l'endroit d'une demande"),
   r("echanges-cabinet-client.md", 28, "reste dans « Vos dépôts » de la société, « Retiré par [nom] le JJ/MM/AAAA »")],
  "Décidé : ce que l'expert-comptable déclaré lit (dépôts d'une demande, et hors d'une demande sous le partage « justificatifs déposés ») et que « Pièces » ne garde que ce qui attend un geste. Reste ouvert : ce que montre l'entrée « Justificatifs », qu'aucune page ne dessine.",
  q("QW15-5", "Page « Justificatifs » de l'expert-comptable déclaré",
    "Le menu de l'expert-comptable déclaré a « Justificatifs » à côté de « Pièces » ; aucune page ne la montre. Les règles disent ce que l'expert-comptable déclaré lit et que « Pièces » ne garde que ce qui attend un geste, pas ce que montre « Justificatifs ».",
    "« Justificatifs » liste en lecture, par mois, les dépôts de la société que le compte lit (ceux d'une demande que le compte lit et, sous le partage « justificatifs déposés », ceux faits hors d'une demande), avec leur état (nouveau, utilisé, retiré), chaque fichier se téléchargeant en pièce jointe ; leurs gestes se font depuis « Pièces ».",
    "Pas de page : l'entrée quitte le menu ; les dépôts se lisent seulement dans « Pièces » tant qu'ils attendent un geste, et dans « Échanges »."),
  regle_a("cabinet-hors-des-etablissements.md", 38,
    "La page « Justificatifs » de l'expert-comptable déclaré liste en lecture, par mois, les dépôts de la société qui lui sont ouverts, ceux qui répondent à ses demandes et, sous le partage « justificatifs déposés », ceux faits hors d'une demande, avec leur état (nouveau, utilisé, retiré), chaque fichier se téléchargeant en pièce jointe ; leurs gestes se font depuis « Pièces »", "QW15-5"))

# T16 Portefeuille
e("T16", ["16", "1c", "13", "17", "18"],
  "Page « Portefeuille » de l'espace du cabinet", 53,
  ["images-module-13/R13.3-dossiers-proprietaire", "images-module-16"],
  "B",
  [r("ecrans.md", 100, "chaque page, « Portefeuille » et « Télécharger les documents » compris, n'y montre que les dossiers où ses rôles l'ouvrent"),
   r("missions-du-cabinet.md", 50, "Le menu de l'espace du cabinet a, après « Portefeuille », une entrée « Juridique »"),
   r("isolation-cabinets.md", 33, "dans l'espace du cabinet (accueil, liste des dossiers, dossier et sa comptabilité)"),
   r("isolation-cabinets.md", 34, "à l'accueil et dans la liste des dossiers, pour le propriétaire et les membres dont le rôle lit les pièces")],
  "Décidé : « Portefeuille » est une page du menu du cabinet qui ne montre que les dossiers où les rôles du membre l'ouvrent ; la liste des dossiers a ses lectures. Reste ouvert : si « Portefeuille » est cette liste ou une autre page (certaines pages ont aussi « Dossiers »), et ce qu'elle montre.",
  q("QW15-6", "Contenu de la page « Portefeuille » du cabinet",
    "Le menu du cabinet montre « Portefeuille » (53 boutons, partie 16) et, sur certaines pages, aussi « Dossiers ». Les règles nomment la page « Portefeuille » et la liste des dossiers sans dire si c'est la même page ni ce que montre « Portefeuille ».",
    "« Portefeuille » est la liste des dossiers du membre, seule entrée de menu de cette liste (« Dossiers » s'y fond) : les seuls dossiers où ses rôles l'ouvrent, chacun avec ce que la liste des dossiers lit (état de la société d'un client lié, pièces du mois par case, « Question » et « Traitée »), sans autre chiffre.",
    "« Portefeuille » est une page de synthèse à part (honoraires, budgets, échéances par dossier), à côté de la liste « Dossiers »."),
  regle_a("ecrans.md", 100,
    "« Portefeuille » est la liste des dossiers du membre, seule entrée de menu de cette liste : chaque dossier y montre ce que la liste des dossiers lit (voir « Isolation des cabinets »), sans autre chiffre", "QW15-6"))

# T17 à T20 gestes d'une pièce
e("T17", ["16"],
  "Frais importés en charge depuis une pièce, côté cabinet", 3,
  ["images-module-16"],
  "A",
  [r("comptabilite.md", 23, "chacune devient une charge, la pièce d'une écriture saisie ou d'une opération de banque, ou se classe avec un motif écrit, ou fait une question"),
   r("facture-electronique.md", 45, "crée dans « Charges » une charge « à valider » de l'établissement auquel la facture est attribuée"),
   r("charges-et-tva.md", 19, "Le cabinet lié et l'expert-comptable déclaré ont par défaut « Charges : voir, ajouter, saisir et valider »"),
   r("charges-et-tva.md", 19, "une charge qu'ajoute, avec ses chiffres et sa pièce, qui peut la valider naît validée")],
  "Depuis « Pièces » du dossier, le comptable qui peut ajouter une charge en fait une charge de l'établissement de la pièce, la pièce jointe : « à valider », ou validée quand qui peut la valider l'ajoute avec ses chiffres ; une facture reçue passe « Importée en charge » ; jeton ; la pièce quitte « Pièces ».")
e("T18", ["16"],
  "Choisir l'écriture à laquelle joindre une pièce", 2, ["images-module-16"], "A",
  [r("comptabilite.md", 23, "la pièce d'une écriture saisie"),
   r("comptabilite.md", 29, "sans pièce, marqué « Pièce à indiquer »"),
   r("comptabilite.md", 30, "sa validation exige sa pièce"),
   r("comptabilite.md", 30, "`PieceRef` et `PieceDate` prennent alors son numéro et sa date"),
   r("demandes-repetees.md", 20, "la pièce jointe à une écriture")],
  "« Joindre à une écriture » propose les brouillards de l'exercice marqués « Pièce à indiquer » que le compte peut modifier ; le choix joint la pièce, l'écriture prenant son numéro et sa date ; jeton et journal d'audit ; la pièce quitte « Pièces ».")
e("T19", ["16"],
  "Choisir l'opération bancaire à laquelle joindre une pièce", 2, ["images-module-16"], "B",
  [r("comptabilite.md", 23, "la pièce d'une écriture saisie ou d'une opération de banque"),
   r("comptabilite.md", 30, "une opération bancaire importée"),
   r("comptabilite-cloture-banque-et-tresorerie.md", 36, "PILIQI propose chaque rapprochement sans rien créer"),
   r("demandes-repetees.md", 20, "la pièce jointe à une écriture")],
  "Décidé : une pièce peut devenir la pièce d'une opération de banque, et une opération importée est une pièce d'écriture ; le geste porte son jeton. Reste ouvert : quelles opérations la fenêtre propose (aucune règle ne les nomme, à la différence des brouillards « Pièce à indiquer » de T18).",
  q("QW15-15", "Opérations proposées pour joindre une pièce à la banque",
    "La page « Pièces » (partie 16) a « Joindre à une opération » ; la fenêtre qui suit n'est pas dessinée. La règle dit qu'une pièce devient la pièce d'une opération de banque, pas quelles opérations se proposent.",
    "La fenêtre propose les opérations sans pièce des comptes de banque que la personne voit, celles du montant de la pièce d'abord, puis celles de son mois, avec une recherche faite dans la page ; le choix joint la pièce à l'opération et à l'écriture de son affectation, sans rien créer d'autre ; jeton et journal d'audit ; la pièce quitte « Pièces ».",
    "Toutes les opérations des comptes que la personne voit, sans tri ni proposition, avec une recherche."),
  regle_a("comptabilite-cloture-banque-et-tresorerie.md", 36,
    "Pour joindre une pièce de la page « Pièces » à une opération, PILIQI propose les opérations sans pièce des comptes que la personne voit, celles du montant de la pièce d'abord, puis celles de son mois ; le choix joint la pièce à l'opération et à l'écriture de son affectation, sans rien créer d'autre", "QW15-15"))
e("T20", ["16"],
  "Classer une pièce sans écriture, motif demandé", 3, ["images-module-16"], "A",
  [r("comptabilite.md", 23, "ou se classe avec un motif écrit"),
   r("demandes-repetees.md", 20, "le classement d'une pièce")],
  "« Classer sans écriture » demande un motif écrit obligatoire ; la pièce quitte « Pièces », classée avec son motif, son auteur et sa date ; jeton et journal d'audit.")

# T21 remboursement à rapprocher
e("T21", ["11"],
  "Fenêtre « Affecter » d'un remboursement à rapprocher", 18,
  ["images-module-11/N11.7"],
  "B",
  [r("comptabilite.md", 62, "`4684` « Remboursements aux clients à rapprocher » par chèque ou par virement"),
   r("comptabilite.md", 62, "l'opération de banque qui le paie solde le compte crédité"),
   r("comptabilite.md", 64, "la liste « Remboursements à rapprocher » montre chaque remboursement hors espèces que la banque n'a pas encore soldé"),
   r("comptabilite-cloture-banque-et-tresorerie.md", 36, "une opération contre une facture et son restant dû, une charge ou une CA3 de la portée de la personne"),
   r("comptabilite-cloture-banque-et-tresorerie.md", 38, "Une opération se propose aussi contre une facture d'achat validée"),
   r("demandes-repetees.md", 20, "l'affectation d'une opération de banque et sa contre-passation")],
  "Décidé : l'opération de banque qui paie un remboursement solde le compte qu'il a crédité ; l'affectation porte son jeton. Reste ouvert : quelles opérations se proposent depuis la liste, la liste des rapprochements proposés ne citant pas les remboursements.",
  q("QW15-7", "Fenêtre « Affecter » d'un remboursement à rapprocher",
    "La liste « Remboursements à rapprocher » (N11.7, 18 boutons) a « Affecter ». La règle dit que l'opération de banque qui paie un remboursement solde le compte crédité, mais les rapprochements proposés ne citent que factures, charges, CA3 et factures d'achat.",
    "« Affecter » propose les opérations de débit non affectées, du même montant, datées du jour du remboursement ou après, d'un compte de banque que la personne voit ; l'affectation écrit au débit le compte que le remboursement a crédité (`4684`, `5115` ou `5118`) contre le compte de la banque, se lettre avec le remboursement, qui quitte la liste ; jeton et journal d'audit, comme toute affectation.",
    "Pas de geste depuis la liste : le remboursement se solde seulement depuis la banque, par une écriture saisie."),
  regle_a("comptabilite-cloture-banque-et-tresorerie.md", 38,
    "Une opération de débit se propose aussi, depuis la liste « Remboursements à rapprocher », contre un remboursement du même montant daté du jour de l'opération ou avant ; son affectation écrit au débit le compte que le remboursement a crédité contre le compte de la banque, se lettre avec lui et le sort de la liste", "QW15-7"))

# T22 sans objet
e("T22", ["11"],
  "Travail d'inventaire marqué « Sans objet »", 12,
  ["images-module-11/N11.9-travaux-d-inventaire"],
  "B",
  [r("comptabilite-cloture-banque-et-tresorerie.md", 30, "que qui tient la comptabilité valide ou corrige d'après le comptage"),
   r("comptabilite-cloture-banque-et-tresorerie.md", 33, "propose à la clôture l'écriture `6811` contre `28…` au journal `IN`, que qui tient la comptabilité valide ou corrige"),
   r("comptabilite-cloture-banque-et-tresorerie.md", 33, "les charges et produits constatés d'avance et les provisions se saisissent en écritures d'inventaire, PILIQI n'en calculant aucun"),
   r("demandes-repetees.md", 20, "la validation d'un travail d'inventaire")],
  "Décidé : le stock et les dotations proposés se valident ou se corrigent ; les charges et produits constatés d'avance et les provisions se saisissent. Reste ouvert : si un travail peut être « Sans objet », lequel, par qui et avec quelle trace.",
  q("QW15-8", "« Sans objet » sur un travail d'inventaire",
    "La page des travaux d'inventaire (N11.9) offre « Sans objet » à côté du stock d'un établissement, d'une charge constatée d'avance et des dotations (12 boutons). Les règles disent que le stock et les dotations proposés se valident ou se corrigent et que les autres travaux se saisissent ; aucune ne parle de « Sans objet ».",
    "« Sans objet », avec un motif écrit, ne se donne qu'aux travaux que PILIQI ne calcule pas (charges et produits constatés d'avance, factures non parvenues ou à établir, dépréciations, provisions), par qui valide les travaux d'inventaire, avec jeton et journal d'audit, et se reprend jusqu'à l'arrêté des comptes ; le stock et les dotations proposés se valident ou se corrigent seulement, un stock nul se validant à zéro.",
    "« Sans objet » s'offre à tout travail, stock et dotations compris, avec un motif écrit."),
  regle_a("comptabilite-cloture-banque-et-tresorerie.md", 30,
    "« Sans objet », avec un motif écrit, ne se donne qu'à un travail d'inventaire que PILIQI ne calcule pas (charges et produits constatés d'avance, factures non parvenues ou à établir, dépréciations, provisions), par qui valide les travaux d'inventaire, et se reprend jusqu'à l'arrêté des comptes ; l'écriture du stock et les dotations proposées se valident ou se corrigent, jamais « Sans objet »", "QW15-8"))

# T23 dotations
e("T23", ["11"],
  "Fenêtre « Valider » des dotations aux amortissements", 4,
  ["images-module-11/N11.9-travaux-d-inventaire"],
  "A",
  [r("comptabilite-cloture-banque-et-tresorerie.md", 33, "propose à la clôture l'écriture `6811` contre `28…` au journal `IN`, que qui tient la comptabilité valide ou corrige"),
   r("comptabilite.md", 21, "le chef de mission fige les mois, valide les travaux d'inventaire et produit le FEC"),
   r("demandes-repetees.md", 20, "la validation d'un travail d'inventaire")],
  "« Valider » montre l'écriture proposée (`6811` contre `28…`, journal `IN`) et la valide telle quelle ou corrigée, par qui tient la comptabilité (dans un cabinet lié, le chef de mission) ; jeton et journal d'audit. Aucune règle ne fait extourner cette écriture : la note de la page (« hors l'écriture du stock, s'extourne d'elle-même ») n'est pas une règle.")

# T24 valider cette équipe
e("T24", ["13"],
  "Dossier après « Valider cette équipe » proposée", 1,
  ["images-module-13/R13.3-dossier-equipe-proposee"],
  "A",
  [r("equipe-du-cabinet.md", 61, "sans équipe ; le propriétaire la compose."),
   r("equipe-du-cabinet.md", 62, "PILIQI peut lui proposer une équipe (lui-même signataire quand sa qualité est vérifiée et en cours, ou l'équipe d'un autre dossier), qui ne vaut qu'une fois validée par lui ; aucun rôle ne se donne d'office"),
   r("demandes-repetees.md", 23, "la composition de son équipe et chaque rôle donné ou retiré")],
  "« Valider cette équipe », par le propriétaire du cabinet, donne d'un geste au dossier les rôles proposés, qui ne valent qu'alors ; jeton et journal d'audit ; le dossier montre son équipe.")

# T25 inviter son expert-comptable
e("T25", ["13"],
  "Fenêtre « Inviter son expert-comptable à créer son espace PILIQI »", 8,
  ["images-module-13/E13.2-cabinet-comptable-expert-comptable-declare"],
  "B",
  [r("cabinets.md", 73, "Une société dont l'expert-comptable n'a pas encore d'espace l'invite par e-mail à en créer un"),
   r("cabinets.md", 74, "Seul le propriétaire de la société déclare, en redonnant son mot de passe"),
   r("cabinets.md", 96, "Au plus 50 invitations et demandes de lien par cabinet sur les 24 heures glissantes qui précèdent"),
   r("emails-audit-fichiers.md", 15, "Comptent dans les plafonds les e-mails qu'un compte fait partir vers un client ou un tiers")],
  "Décidé : la société invite par e-mail son expert-comptable qui n'a pas d'espace. Reste ouvert : qui invite, ce que dit l'e-mail, où il mène et ses limites.",
  q("QW15-9", "Invitation de l'expert-comptable à créer son espace",
    "« L'inviter à créer son espace » (8 pages de la partie 13). La règle dit que la société l'invite par e-mail, pas qui le fait, ce que dit l'e-mail, où il mène ni ses limites.",
    "Le propriétaire seul saisit une adresse ; l'e-mail de PILIQI nomme la société et mène à la page publique d'inscription d'un cabinet, sans aucun lien qui ouvre la société ; une invitation par adresse et par 7 × 24 heures, comptée dans les plafonds d'e-mails, avec jeton et journal d'audit ; le cabinet qui s'inscrit ne se lie pas de lui-même : la société le désigne ensuite.",
    "Pas d'e-mail de PILIQI : la fenêtre donne un texte et le lien de la page publique, que le propriétaire copie et envoie lui-même."),
  regle_a("cabinets.md", 73,
    "L'invitation se fait par le propriétaire seul, à une adresse saisie : l'e-mail de PILIQI nomme la société et mène à la page publique d'inscription d'un cabinet, sans aucun lien qui ouvre la société ; une invitation par adresse et par 7 × 24 heures, comptée dans les plafonds d'e-mails, avec son jeton et son entrée au journal d'audit ; le cabinet qui s'inscrit ne se lie pas de lui-même : la société le désigne", "QW15-9"))

# T26 relancer l'accord CA3
e("T26", ["17"],
  "« Relancer le client » pour son accord sur une CA3", 1,
  ["images-module-17/R17.1-tva-envoyee-pour-accord"],
  "B",
  [r("declaration-de-tva.md", 27, "le chef de mission la valide et l'envoie au client pour accord"),
   r("declaration-de-tva.md", 36, "Seul le propriétaire donne l'accord de la société sur une CA3 préparée par le cabinet lié"),
   r("echanges-cabinet-client.md", 18, "la relance se fait à la main, « Relancer », une fois par jour et par échange au plus, et renvoie le même avis ; aucune relance ne part d'elle-même"),
   r("declaration-de-tva.md", 51, "Chaque geste du circuit porte son jeton de demande répétée et s'inscrit au journal d'audit de la société.")],
  "Décidé : le chef de mission envoie la CA3 pour accord, le propriétaire seul le donne ; chaque geste du circuit a son jeton ; un échange se relance à la main, une fois par jour. Reste ouvert : la relance de l'accord elle-même.",
  q("QW15-10", "« Relancer le client » pour l'accord sur une CA3",
    "Une CA3 envoyée pour accord (R17.1) a « Relancer le client ». Les règles disent qui l'envoie et qui donne l'accord, et comment se relance un échange, pas la relance de l'accord.",
    "Le chef de mission relance à la main, une fois par jour au plus et par CA3 : le même avis part au propriétaire (cloche et e-mail sans contenu) ; aucune relance automatique ; jeton et journal d'audit comme tout geste du circuit.",
    "Pas de relance de l'accord : le cabinet écrit au client par un fil de messages."),
  regle_a("declaration-de-tva.md", 36,
    "Tant que l'accord manque, le chef de mission le relance à la main, une fois par jour au plus et par CA3, ce qui renvoie au propriétaire le même avis, par la cloche et par un e-mail sans contenu ; aucune relance ne part d'elle-même", "QW15-10"))

# T27 feuille maîtresse
e("T27", ["17"],
  "Feuille maîtresse d'un cycle de révision", 1,
  ["images-module-17/R17.2-revision-cycles-et-visas"],
  "C",
  [r("equipe-du-cabinet.md", 52, "le réglage des cycles de révision et les modèles de lettres de mission ne se dessinent ni ne se codent tant que l'éditeur ne les a pas définis"),
   r("equipe-du-cabinet.md", 29, "Il fait seul la clôture définitive de l'exercice et vise la révision au niveau 3."),
   r("comptabilite-cloture-banque-et-tresorerie.md", 47, "sans cycles ni visas, qui restent la révision du cabinet")],
  "Aucune règle ne définit les cycles de révision ni la feuille maîtresse : à demander.",
  q("QW15-11", "Feuille maîtresse d'un cycle de révision",
    "La page de révision (R17.2) a « Ouvrir la feuille maîtresse » sur chaque cycle. Aucune règle ne définit les cycles ni la feuille maîtresse ; le réglage des cycles attend l'éditeur (QW13-2).",
    "La feuille maîtresse ne se dessine ni ne se code tant que l'éditeur n'a pas défini les cycles de révision, comme leur réglage (QW13-2) ; le bouton ne paraît pas d'ici là.",
    "Une page en lecture par cycle, sur une liste de cycles fixée par PILIQI : comptes du cycle aux soldes N et N-1 et leur écart, contrôles du cycle (même code que la page « Contrôles »), questions et visas."),
  regle_a("equipe-du-cabinet.md", 52,
    "La feuille maîtresse d'un cycle de révision attend de même ces définitions : elle ne se dessine ni ne se code d'ici là", "QW15-11"))

# T28 temps passé
e("T28", ["17"],
  "Corriger ou retirer une saisie de temps (« Mon temps »)", 12,
  ["images-module-17/N17.4-mon-temps-saisie-et-semaine"],
  "B",
  [r("equipe-du-cabinet.md", 43, "chacun saisit son temps passé, que le signataire et le chef de mission lisent pour leur dossier"),
   r("demandes-repetees.md", 26, "la saisie, la correction et le retrait d'un temps passé"),
   r("production-comptable-du-cabinet.md", 28, "le temps passé d'une mission au temps"),
   r("equipe-du-cabinet.md", 77, "les temps passés, les échéances")],
  "Décidé : chaque membre saisit son temps ; la correction et le retrait d'un temps existent et portent leur jeton ; le temps se garde dix ans. Reste ouvert : qui corrige ou retire, et jusqu'à quand.",
  q("QW15-12", "Corriger ou retirer une saisie de temps",
    "« Mon temps » (N17.4) a « Corriger » et « Retirer » sur chaque saisie (6 + 6). La règle donne un jeton à ces gestes sans dire qui les fait ni jusqu'à quand.",
    "Chaque membre corrige ou retire ses seules saisies, en ajout seul : la correction garde l'ancienne valeur, le retrait marque la saisie « Retirée le JJ/MM/AAAA » sans l'effacer ; un temps repris dans une facture d'honoraires émise ne se corrige ni ne se retire.",
    "Le chef de mission et le signataire corrigent et retirent aussi les temps des membres de leur dossier."),
  regle_a("equipe-du-cabinet.md", 43,
    "Chaque membre corrige ou retire ses seules saisies de temps, en ajout seul : la correction garde l'ancienne valeur, le retrait marque la saisie « Retirée le JJ/MM/AAAA » sans l'effacer ; un temps repris dans une facture d'honoraires émise ne se corrige ni ne se retire", "QW15-12"))

# T29 retirer un compte de paiement des impôts
e("T29", ["17"],
  "Confirmation « Retirer » un compte de paiement des impôts", 4,
  ["images-module-17/N17.8"],
  "A",
  [r("comptes-et-equipe.md", 98, "l'enregistrement, le changement et le retrait des comptes de paiement des impôts de la société"),
   r("connexion-et-securite.md", 41, "code redemandé même sur un appareil de confiance, pour enregistrer, changer ou retirer un compte de paiement des impôts de la société"),
   r("demandes-repetees.md", 26, "l'enregistrement, le changement et le retrait d'un compte de paiement des impôts"),
   r("isolation-cabinets.md", 75, "l'ancien restant, marqué « Retiré le JJ/MM/AAAA », en ajout seul"),
   r("isolation-cabinets.md", 75, "« Le compte choisi pour le paiement a changé : donnez de nouveau votre accord. »")],
  "« Retirer », par le propriétaire seul, code de la double authentification redemandé même sur un appareil de confiance : le compte reste, marqué « Retiré le JJ/MM/AAAA » ; un accord sur une CA3 qui le choisissait tombe avec son message ; jeton et journal d'audit.")

# T30 Q17.7
e("T30", ["17"],
  "Comptes arrêtés après « Enregistrer l'arrêté » (Q17.7, option a de la page)", 1,
  ["images-module-17/Q17.7-arreter-les-comptes-option-a"],
  "ouverte",
  [r("comptabilite-cloture-banque-et-tresorerie.md", 15, "« Arrêter les comptes », par qui tient la comptabilité, les fige"),
   r("demandes-repetees.md", 20, "l'arrêté des comptes")],
  "Question ouverte de l'éditeur (Q17.7), ne pas trancher : la page elle-même dit qu'elle ne s'applique pas et que la règle en vigueur s'applique en attendant (qui tient la comptabilité arrête les comptes) ; « Enregistrer l'arrêté » ne se code pas tant que l'éditeur n'a pas répondu.")

# T31 Q18.2
e("T31", ["18"],
  "DSN télétransmise par PILIQI (Q18.2)", 0,
  ["images-module-18"],
  "ouverte",
  [r("cabinets.md", 16, "une DSN ne part pas de PILIQI tant que l'éditeur n'en a pas choisi le canal"),
   r("missions-du-cabinet.md", 31, "Le canal par lequel une DSN partirait de PILIQI attend l'éditeur : tant qu'il n'est pas choisi, aucune DSN ne part de PILIQI.")],
  "Question ouverte, ne pas trancher. Le rapport de la partie 18 compte un écran, sans nombre de boutons.")

# T32 clore question ou demande
e("T32", ["20"],
  "« Clore » une question ou une demande du comptable", 2,
  ["images-module-20/F20.1-R15.1-joindre-des-fichiers-trop-lourd", "images-module-15/R15.1"],
  "A",
  [r("echanges-cabinet-client.md", 17, "une question du dossier se lit « Posée », « Répondue » ou « Close »"),
   r("echanges-cabinet-client.md", 17, "« Traitée », « Annulée »"),
   r("echanges-cabinet-client.md", 19, "tout membre de l'équipe du dossier écrit des messages, crée, relance et clôt les demandes et les questions du dossier, sauf la consultation, qui lit"),
   r("demandes-repetees.md", 25, "leur annulation, leur clôture et « Redemander »")],
  "« Clore » passe une question du dossier « Close » et une demande « Traitée », par un membre de l'équipe du dossier hors la consultation, ou par l'expert-comptable déclaré ; jeton et journal d'audit.")

# T33 clore le fil
e("T33", ["20"],
  "« Clore le fil » de messages", 1,
  ["images-module-20/F20.1-R15.1-joindre-des-fichiers-trop-lourd", "images-module-15/R15.1"],
  "B",
  [r("demandes-repetees.md", 25, "l'ouverture d'un fil et sa clôture"),
   r("echanges-cabinet-client.md", 16, "Messagerie : un fil par sujet, rattaché au dossier"),
   r("echanges-cabinet-client.md", 19, "crée, relance et clôt les demandes et les questions du dossier, sauf la consultation")],
  "Décidé : la clôture d'un fil existe et porte son jeton. Reste ouvert : qui clôt un fil et ce que permet un fil clos.",
  q("QW15-13", "Qui clôt un fil de messages, et ce que devient un fil clos",
    "« Clore le fil » (R15.1, partie 20) ; la page montre « Fil clos le 19/11/2027 ». Les règles donnent un jeton à la clôture d'un fil sans dire qui la fait ni ce que permet un fil clos.",
    "Comme les demandes et les questions : du côté du comptable, tout membre de l'équipe du dossier sauf la consultation, ou l'expert-comptable déclaré ; la société ne clôt pas un fil ; un fil clos se lit sans plus recevoir de message, marqué « Fil clos le JJ/MM/AAAA par [nom] », et un nouveau fil reprend le sujet.",
    "Les deux côtés clôturent et rouvrent un fil."),
  regle_a("echanges-cabinet-client.md", 19,
    "Un fil se clôt de même par le comptable, tout membre de l'équipe du dossier sauf la consultation, ou l'expert-comptable déclaré, jamais par la société : clos, il se lit sans plus recevoir de message, marqué « Fil clos le JJ/MM/AAAA par [nom] », et un nouveau fil reprend le sujet", "QW15-13"))

# T34 lettre de prolongation
e("T34", ["21"],
  "Lettre de prolongation du délai de réponse (aperçu du PDF)", 1,
  ["images-module-21/N21.3"],
  "B",
  [r("donnees-personnelles.md", 21, "une prolongation de deux mois au plus se note avant l'échéance, avec son motif, et la lettre qui l'annonce se prépare (RGPD, art. 12, § 3)"),
   r("donnees-personnelles.md", 24, "La réponse est un PDF daté (fait, gardé, pourquoi, jusqu'à quand) que la société télécharge et envoie elle-même"),
   r("demandes-repetees.md", 30, "noter la demande d'une personne, la prolonger, y répondre et la clore")],
  "Décidé : la prolongation se note avant l'échéance avec son motif, et sa lettre se prépare. Reste ouvert : la forme de la lettre, ses mentions et qui l'envoie.",
  q("QW15-14", "Lettre de prolongation du délai de réponse",
    "« Préparer la lettre de prolongation » (N21.3). La règle dit que la lettre se prépare, pas sa forme, ses mentions ni qui l'envoie.",
    "Un PDF daté que la société télécharge et envoie elle-même, comme la réponse : la société, la personne, la date de réception, les droits demandés, l'échéance d'origine, la nouvelle échéance et le motif, avec le renvoi à l'article 12, § 3, du RGPD ; préparé sous le jeton de la prolongation.",
    "PILIQI l'envoie par e-mail à la personne."),
  regle_a("donnees-personnelles.md", 21,
    "La lettre de prolongation est un PDF daté que la société télécharge et envoie elle-même, comme la réponse : la société, la personne, la date de réception, les droits demandés, l'échéance d'origine, la nouvelle échéance et le motif, avec le renvoi à l'article 12, § 3, du RGPD", "QW15-14"))

# T35 voir le message envoyé
e("T35", ["23"],
  "« Voir le message envoyé » d'un envoi « Reçu de paiement »", 12,
  ["images-module-23/E23.1-fiche-facture"],
  "A",
  [r("emails-audit-fichiers.md", 26, "Chaque envoi d'un document garde le destinataire, l'objet, le message, l'instant, le membre, le PDF joint"),
   r("emails-audit-fichiers.md", 25, "un devis et un reçu partent toujours"),
   r("documents-de-vente.md", 106, "donnent un reçu de paiement en PDF, qui n'est pas une facture")],
  "« Voir le message envoyé » ouvre en lecture ce que garde l'envoi : destinataire, objet, message tel qu'envoyé, instant, membre, PDF joint (téléchargeable) et état de remise ; rien ne s'écrit. Le texte proposé par défaut d'un e-mail n'est fixé par aucune règle, mais l'écran montre le texte envoyé, gardé avec l'envoi.")

# T36 traceurs Stripe
e("T36", ["23"],
  "« En savoir plus sur ces traceurs » (page publique du lien de paiement)", 1,
  ["images-module-23/N23.3-page-publique-a-payer"],
  "A",
  [r("integrations-et-paiement-en-ligne.md", 19, "et un lien vers la mention d'information (voir « Données personnelles »)"),
   r("integrations-et-paiement-en-ligne.md", 19, "aucune autre page de PILIQI ne charge un script, une police, un cadre ni une image du prestataire"),
   r("donnees-personnelles.md", 39, "La politique de confidentialité, et la mention que la page d'un lien de paiement lie, disent des traceurs de Stripe : leur finalité"),
   r("ecrans.md", 41, "« Cookies et traceurs », qui liste chaque témoin (nom, finalité, durée)")],
  "Le lien ouvre la mention d'information sur les traceurs de Stripe, page publique de PILIQI : finalité, données lues, noms et durées, destinataire, responsables conjoints, droits ; rien de Stripe ne s'y charge.")

# T37 abandonner la vente pendant la maintenance
e("T37", ["26"],
  "Caisse après « Abandonner la vente » avant ou pendant une maintenance", 2,
  ["images-module-26/N26.2-maintenance-caisse-15-minutes", "images-module-26/N26.2-maintenance-caisse-pendant"],
  "A",
  [r("administration-de-l-editeur.md", 80, "un geste envoyé d'une page déjà ouverte n'enregistre rien, et la caisse le prend comme une perte de la connexion, son panier restant à l'écran"),
   r("caisse-et-clotures.md", 29, "le panier reste à l'écran, jamais gardé dans le navigateur au-delà de la page"),
   r("caisse-et-clotures.md", 87, "S'inscrivent : l'abandon d'une vente")],
  "Avant la maintenance (« Maintenance dans 15 minutes »), « Abandonner la vente » est l'abandon ordinaire, inscrit au journal des événements, le panier vidé ; pendant la maintenance, le geste n'enregistre rien, la caisse le prend comme une perte de la connexion et le panier reste à l'écran ; l'abandon se refait au retour.")

# T38 état du stock à une date
e("T38", ["05"],
  "Fichier de l'état du stock à une date (PDF ou Excel)", 3,
  ["images-module-05/E5.12-telecharger-etat-du-stock", "images-module-05/N5.8-etat-du-stock", "images-module-05/N5.8-etat-du-stock-societe"],
  "A",
  [r("achats-et-stock.md", 83, "donne en PDF et en Excel, à la date choisie (la fin du dernier exercice proposée, jamais une date à venir), chaque produit suivi en stock de l'établissement : référence, nom, quantité, coût moyen, valeur HT et date de sa dernière vente, puis le total de l'établissement"),
   r("achats-et-stock.md", 59, "la valeur du stock à une date se lit au dernier mouvement de chaque produit à cette date, jamais en rejouant le grand livre"),
   r("isolation-espace-de-la-societe.md", 43, "l'état du stock à une date de chaque établissement de la portée de la personne où elle voit la valeur du stock"),
   r("demandes-repetees.md", 24, "celui de l'état du stock à une date")],
  "Le fichier, en PDF ou en Excel à la date choisie (jamais à venir), liste chaque produit suivi en stock de l'établissement : référence, nom, quantité, coût moyen, valeur HT, date de la dernière vente, puis le total ; dans l'espace de la société, chaque établissement de la portée où la personne voit la valeur du stock ; sans jeton, une entrée au journal d'audit. Le rapport de la partie 5 n'avait pas vu cette règle.")

# T39 export de la liste des produits
e("T39", ["05"],
  "Export de la liste des produits (« Exporter (CSV ou Excel) »)", 4,
  ["images-module-05/E5.1-liste-produits"],
  "A",
  [r("emails-audit-fichiers.md", 77, "les éditions et les listes s'exportent en CSV et en XLSX"),
   r("emails-audit-fichiers.md", 78, "fait précéder d'une apostrophe un texte qui commence comme une formule"),
   r("emails-audit-fichiers.md", 79, "Chaque export s'inscrit au journal d'audit de la société dont il sort les données, au nom du compte qui l'a fait"),
   r("tableau-de-bord.md", 89, "les éditions et les listes gardent leurs exports")],
  "« Exporter » sort en CSV ou en XLSX la liste des produits telle qu'elle se montre au compte (ses colonnes, ses filtres, archives ou non), un texte qui commence comme une formule précédé d'une apostrophe ; l'export s'inscrit au journal d'audit de la société.")

# T40 SP14-aide
e("T40", ["06"],
  "Page d'aide ouverte par « En savoir plus » (SP14-aide)", 1,
  ["images-module-06/E6.11-paiement-titres-restaurant-et-bulle"],
  "A",
  [r("ecrans.md", 43, "une bulle « i » d'un écran peut finir par « En savoir plus », qui ouvre sa page d'aide dans un nouvel onglet, sans rien transmettre de la page d'où l'on vient"),
   r("ecrans.md", 43, "ses idées en points numérotés puis son image acceptées par l'éditeur avant sa création")],
  "« En savoir plus » ouvre la page d'aide du geste dans un nouvel onglet, sans rien transmettre ; la page d'aide elle-même attend ses points et son image acceptés par l'éditeur, comme toute page publique.")

# T41 confirmations du menu d'un compte (partie 1)
e("T41", ["1"],
  "Confirmations du menu « ⋯ » d'un compte : Redonner l'accès, Suspendre, Retirer de la société, Nommer responsable, Réactiver", 72,
  ["images-module-1/B-equipe"],
  "A",
  [r("comptes-et-equipe.md", 74, "Un responsable gère (crée, coche, modifie, suspend, réactive, retire, redonne l'accès) les comptes de vendeur et d'observateur de son établissement"),
   r("comptes-et-equipe.md", 41, "Il ne nomme et ne retire les responsables que si le propriétaire lui en a donné l'autorisation"),
   r("comptes-et-equipe.md", 47, "Il ne suspend, ne réactive ni ne rétrograde jamais un responsable"),
   r("connexion-et-securite.md", 80, "Accès perdu : il se redonne par le propriétaire pour tout compte"),
   r("connexion-et-securite.md", 81, "La personne présente tape elle-même son nouveau mot de passe sur l'écran de qui le redonne ; absente, son mot de passe redevient son identifiant"),
   r("comptes-et-equipe.md", 33, "il la coche seul, en redonnant son mot de passe")],
  "Chaque confirmation suit qui peut faire le geste ; aucune ne redemande le mot de passe, les règles ne le demandant que pour les gestes qu'elles nomment (« Je vends moi-même ici », transmission de la propriété, plateforme agréée) ; « Redonner l'accès » suit la présence ou l'absence de la personne. La partie 1 ne l'avait pas classé « pour le code » avec certitude.")

# T42 point à part
e("T42", ["1"],
  "Point à part : « Revente d'articles » verrouillée à Lyon (C3) et décochée à Lyon (A-modification-decocher-revente)", 0,
  ["images-module-1/C3-refus-activite-utilisee", "images-module-1/A-modification-decocher-revente"],
  "A",
  [r("activites-et-limites.md", 19, "une case ne se décoche plus dès qu'un document de l'établissement en dépend, ce que la base garantit"),
   r("activites-et-limites.md", 20, "Une case ne se décoche plus dès que l'établissement a, brouillons compris"),
   r("activites-et-limites.md", 21, "pour « Revente d'articles » : un produit suivi en stock, une facture d'achat, un avoir fournisseur ou un inventaire d'ouverture ;"),
   r("activites-et-limites.md", 43, "décocher l'une de ces cases retire, dans le même geste, les autorisations qui n'y ont plus d'objet, ce que la base garantit")],
  "Le code lit la base : sans produit suivi en stock, facture d'achat, avoir fournisseur ni inventaire d'ouverture, brouillons compris, la case se décoche et retire dans le même geste les autorisations qui n'y ont plus d'objet (A-modification-decocher-revente) ; avec l'un d'eux, elle reste verrouillée (C3). Les deux pages montrent Lyon avec deux états de données différents : c'est une contradiction des données fictives de la maquette, pas des règles.")


# pages d'exemple : fichiers réels, chacun contrôlé (existe, et porte le libellé du bouton quand il est donné)
BASE = "/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/"
PAGES = {
 "T01": [("images-module-19/E19.9-ceder-etablissement", "Indiquer comme principal"), ("images-module-24/E24.5-etablissements-compte-ce-mois", "Indiquer comme principal"), ("images-module-09/E9.12-etablissements-adresse-de-reception", "Indiquer comme principal")],
 "T02": [("images-module-25/E25.7-etablissements-suspendu-par-l-editeur", "Changer de SIRET"), ("images-module-1/A-etablissements", "Changer de SIRET"), ("images-module-09/E9.12-etablissements-adresse-de-reception", "Changer de SIRET")],
 "T03": [("images-module-1d/images-module-20-N20.4-carte-comptes-bancaires-a-verifier-administrateur", "Vérifié après appel"), ("images-module-25/E25.2-societe-mise-en-demeure", "Vérifié après appel"), ("images-module-24/E24.6-a-faire-moyen-de-paiement", "Vérifié après appel")],
 "T04": [("images-module-2/P6-profil-codes-de-secours", "Appareils de confiance"), ("images-module-2/P7-profil-2fa-en-service", "Appareils de confiance"), ("images-module-2b/N14-confirmer-double-authentification-attente", "Appareils de confiance")],
 "T05": [("images-module-06/F6.12-factures-sans-encadre-propose", "Modèles répétés"), ("images-module-26/E26.5-liste-factures-telephone", "Modèles répétés")],
 "T06": [("images-module-06/N6.5-fiche-d-un-mois", "Vérifier la signature"), ("images-module-06/N6.5-fiche-d-un-exercice", "Vérifier la signature"), ("images-module-06/N6.5-fin-anticipee", "Vérifier la signature")],
 "T07": [("images-module-06/E6.8-registre-attestation-et-archives", "Afficher")],
 "T08": [("images-module-26/E26.5-liste-registre-telephone", "Exporter le journal"), ("images-module-06/E6.8-registre-attestation-et-archives", "Exporter le journal")],
 "T09": [("images-module-09/E9.8-a-faire-de-la-societe", "Annuler la nomination"), ("images-module-24/E24.4-menu-societe-abonnement", "Annuler la nomination"), ("images-module-26/E26.1-menu-du-compte-etablissement-ouvert", "Annuler la nomination")],
 "T10": [("images-module-11/E11.5-accueil-de-la-societe", "Créer ma démonstration"), ("images-module-10/E10.3-a-faire-janvier", "Créer ma démonstration"), ("images-module-26/F26.17-tableau-de-bord-societe-ma-demonstration", None)],
 "T11": [("images-module-20/E20.6-charges-lecture-d-une-piece-en-plusieurs-fichiers", "Supprimer"), ("images-module-09/E9.7-charges-a-valider-d-une-facture-recue", "Supprimer")],
 "T12": [("images-module-09/E9.7-charges-a-valider-d-une-facture-recue", "Ajouter un type"), ("images-module-09-exemples/X9.1-charge-loyer", "Ajouter un type"), ("images-module-20b/F20b.1-E10.1-ajouter-une-charge-article-283-pieces", "Ajouter un type")],
 "T13": [("images-module-09/E9.7-charges-a-valider-d-une-facture-recue", "Supprimer un type"), ("images-module-09-exemples/X9.1-charge-loyer", "Supprimer un type"), ("images-module-20b/F20b.1-E10.1-ajouter-une-charge-article-283-pieces", "Supprimer un type")],
 "T14": [("images-module-09/E9.7-charges-a-valider-d-une-facture-recue", "Voir la pièce")],
 "T15": [("images-module-16/N16.1-pieces-acces-incomplets", "Justificatifs"), ("images-module-2/P10-profil-expert-comptable", "Justificatifs")],
 "T16": [("images-module-16/F16.16-comptabilite-tenue-dans-piliqi", "Portefeuille"), ("images-module-13/R13.3-dossiers-proprietaire", "Portefeuille")],
 "T17": [("images-module-16/R16.3-pieces-tenue-dans-piliqi", "Importer en charge")],
 "T18": [("images-module-16/N16.1-pieces-exercice-clos", "Joindre à une écriture")],
 "T19": [("images-module-16/N16.1-pieces-expert-comptable-declare", "Joindre à une opération")],
 "T20": [("images-module-16/N16.1-pieces-exercice-clos", "Classer")],
 "T21": [("images-module-11/N11.7-affecter-une-operation", "Remboursements à rapprocher")],
 "T22": [("images-module-11/N11.9-travaux-d-inventaire", "Sans objet")],
 "T23": [("images-module-11/N11.9-travaux-d-inventaire", "Dotations aux amortissements")],
 "T24": [("images-module-13/R13.3-dossier-equipe-proposee", "Valider cette équipe")],
 "T25": [("images-module-13/E13.2-cabinet-comptable-expert-comptable-declare", "créer son espace")],
 "T26": [("images-module-17/R17.1-tva-envoyee-pour-accord", "Relancer le client")],
 "T27": [("images-module-17/R17.2-revision-cycles-et-visas", "feuille maîtresse")],
 "T28": [("images-module-17/N17.4-mon-temps-saisie-et-semaine", "Corriger")],
 "T29": [("images-module-17/N17.8-reglages-fiscaux-comptes-de-paiement-des-impots", "Retirer")],
 "T30": [("images-module-17/Q17.7-arreter-les-comptes-option-a", "Enregistrer l")],
 "T31": [("images-module-18/Q18.2-dsn-qui-depose-option-a", None)],
 "T32": [("images-module-15/R15.1-echanges-du-dossier", "Clore"), ("images-module-20/F20.1-R15.1-joindre-des-fichiers-trop-lourd", "Clore")],
 "T33": [("images-module-15/R15.1-echanges-du-dossier", "Clore le fil"), ("images-module-20/F20.1-R15.1-joindre-des-fichiers-trop-lourd", "Clore le fil")],
 "T34": [("images-module-21/N21.3-demande-prolongee", "lettre de prolongation")],
 "T35": [("images-module-23/E23.1-fiche-facture-contestation", "Voir le message envoyé")],
 "T36": [("images-module-23/N23.3-page-publique-a-payer", "En savoir plus")],
 "T37": [("images-module-26/N26.2-maintenance-caisse-15-minutes", "Abandonner la vente"), ("images-module-26/N26.2-maintenance-caisse-pendant", "Abandonner la vente")],
 "T38": [("images-module-05/E5.12-telecharger-etat-du-stock", "Télécharger"), ("images-module-05/N5.8-etat-du-stock-societe", "Télécharger")],
 "T39": [("images-module-05/E5.1-liste-produits-archives", "Exporter")],
 "T40": [("images-module-06/E6.11-paiement-titres-restaurant-et-bulle", "En savoir plus")],
 "T41": [("images-module-1/B-autorisations-vendeur", "Redonner l"), ("images-module-1/B-equipe", "Suspendre")],
 "T42": [("images-module-1/C3-refus-activite-utilisee", "Revente d"), ("images-module-1/A-modification-decocher-revente", "Revente d")],
}
def corrigee(page):
    # une page corrigée à part (images-module-1d, puis images-module-1c) remplace l'originale
    d, n = page.split("/", 1)
    for c in ("images-module-1d", "images-module-1c"):
        x = c + "/" + d + "-" + n
        if d not in ("images-module-1d", "images-module-1c") and os.path.isfile(BASE + x + ".html"):
            return x
    return page
for t in T:
    vues = []
    for page, lib in PAGES[t["id"]]:
        page = corrigee(page)
        f = BASE + page + ".html"
        if not os.path.isfile(f):
            erreurs.append("page absente : " + page)
            continue
        if lib and lib not in open(f, encoding="utf-8").read():
            erreurs.append("libellé « %s » absent de %s" % (lib, page))
        vues.append(page)
    t["pages_exemple"] = vues
assert set(PAGES) == {t["id"] for t in T}

for t in T:
    for c in t["regles"]:
        with open(R + c["fichier"], encoding="utf-8") as h:
            cur = h.read().split("\n")
        if c["texte"] not in cur[c["ligne"] - 1]:
            erreurs.append("citation absente des règles actuelles : %s:%d" % (c["fichier"], c["ligne"]))

if erreurs:
    print("CITATIONS FAUSSES :")
    for x in erreurs:
        print(" ", x)
    sys.exit(1)

ids = [t["id"] for t in T]
assert len(ids) == len(set(ids))
qs = [t["question"]["id"] for t in T if t["question"]]
assert len(qs) == len(set(qs)) and set(qs) == {"QW15-%d" % i for i in range(1, len(qs) + 1)}, qs
for t in T:
    if t["classe"] in ("B", "C"):
        assert t["question"] and t["texte_de_regle_option_a"], t["id"]
    else:
        assert t["question"] is None and t["texte_de_regle_option_a"] is None, t["id"]

with open(OUT + "tri.json", "w", encoding="utf-8") as h:
    json.dump(T, h, ensure_ascii=False, indent=2)
    h.write("\n")

# tailles des fichiers de règles après l'option a
ajout = {}
for t in T:
    x = t["texte_de_regle_option_a"]
    if x:
        old = lignes(x["fichier"])[x["ligne_remplacee"] - 1]
        ajout[x["fichier"]] = ajout.get(x["fichier"], 0) + len(x["nouveau_texte"]) - len(old.rstrip())
tailles = {}
for f, a in sorted(ajout.items()):
    n = len(texte_base(f))
    tailles[f] = (n, n + a)

json.dump({"compte": {c: sum(1 for t in T if t["classe"] == c) for c in ["A", "B", "C", "exclu", "ouverte"]},
           "tailles": tailles}, sys.stdout, ensure_ascii=False, indent=1)
print()

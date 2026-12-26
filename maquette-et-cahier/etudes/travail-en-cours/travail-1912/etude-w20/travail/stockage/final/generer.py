"""Construit les propositions finales de la place des documents déposés et de « Stockage ».

Deux versions, qui ne se cumulent jamais :
- propositions-finales.json : sur les règles du dépôt (HEAD), sans la carte ;
- propositions-finales-apres-carte.json : sur les règles une fois les propositions de la carte appliquées
  (copie figée : final/carte-propositions-regles.json), la version à appliquer, la carte étant décidée.

Lancer : python3 -I generer.py (depuis n'importe quel dossier). N'écrit que dans le dossier de l'étude.
"""
import hashlib
import json
import os
import re
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
ETUDE = os.path.dirname(ICI)
DEPOT = "/home/user/piliqiediteur"
CARTE_JSON = os.path.join(ICI, "carte-propositions-regles.json")
CARTE_SHA = "99d7e365f2d85c6a0ab638a82b8d170870d6569eb6591bdf90c172fed0ff5f06"
NOUVEAU_FICHIER = "place-des-documents.md"

erreurs = []


def chemin_depot(nom):
    return os.path.join(DEPOT, "CLAUDE.md") if nom == "CLAUDE.md" else os.path.join(DEPOT, ".claude/rules", nom)


def nom_court(rel):
    return rel[len(".claude/rules/"):] if rel.startswith(".claude/rules/") else rel


def lire_tete():
    textes = {}
    for n in os.listdir(os.path.join(DEPOT, ".claude/rules")):
        if n.endswith(".md"):
            with open(os.path.join(DEPOT, ".claude/rules", n), encoding="utf-8") as fh:
                textes[n] = fh.read().split("\n")
    with open(os.path.join(DEPOT, "CLAUDE.md"), encoding="utf-8") as fh:
        textes["CLAUDE.md"] = fh.read().split("\n")
    return textes


CARTE_PERIMEES = []


def appliquer(base, props, tolerer=False):
    """Même règle que la carte : en place d'abord (ligne exacte), puis les « fin » avant le dernier retour à la ligne.
    tolerer : une ligne de la carte que le dépôt a changée depuis (commits postérieurs) reste celle du dépôt, notée."""
    res = {k: list(v) for k, v in base.items()}
    for p in props:
        f = nom_court(p["fichier"])
        if p["ligne"] == "fin":
            continue
        if f not in res:
            if tolerer:
                continue
            raise SystemExit(f"fichier absent : {f}")
        ls = res[f]
        if ls[p["ligne"] - 1] != p["ancien"]:
            if tolerer:
                CARTE_PERIMEES.append((f, p["ligne"]))
                continue
            raise SystemExit(f"ancien différent : {f} {p['ligne']}")
        ls[p["ligne"] - 1] = p["nouveau"]
    fins = {}
    for p in props:
        if p["ligne"] == "fin":
            fins.setdefault(nom_court(p["fichier"]), []).append(p["nouveau"])
    for f, ajouts in fins.items():
        ls = res.get(f, [""])
        if ls and ls[-1] == "":
            res[f] = ls[:-1] + ajouts + [""]
        else:
            res[f] = ls + ajouts
    return res


with open(CARTE_JSON, "rb") as fh:
    sha = hashlib.sha256(fh.read()).hexdigest()
if sha != CARTE_SHA:
    raise SystemExit("la copie des propositions de la carte a changé : " + sha)
with open(CARTE_JSON, encoding="utf-8") as fh:
    CARTE = json.load(fh)

TETE = lire_tete()
APRES_CARTE = appliquer(TETE, [p for p in CARTE if p["fichier"] != ".claude/feuille-de-route.md"], tolerer=True)
print("lignes de la carte périmées par le dépôt (gardées telles qu'au dépôt) :", CARTE_PERIMEES)
BASES = {"tete": TETE, "carte": APRES_CARTE}

# ------------------------------------------------------------------ vocabulaire de chaque version
VOC = {
    "tete": {
        "@T_ABO_F@": "Abonnements · formules",
        "@MSG_ADMIN@": "« Seul le propriétaire change la formule et les options. »",
        "@ECRAN@": "Changer votre formule et vos options",
        "@ANCRE_RETRAIT@": "Baisser n'efface rien",
        "@FORFAIT_COMPREND@": "chaque formule en comprend 1 Go",
        "@FORFAIT_COMPREND2@": "chaque formule comprend 1 Go de place pour les documents déposés",
        "@SOURCE_PLACE@": "elle se lit dans la formule datée en vigueur ce jour-là, qui la porte (`place_comprise_octets`, 1 Go dans chaque formule ; voir « Abonnements », « Formule »)",
        "@UN_RETRAIT@": "une baisse de formule ou le retrait de « Stockage »",
        "@NI_RETRAIT@": "ni une baisse de formule",
    },
    "carte": {
        "@T_ABO_F@": "Abonnements · forfait et fonctions",
        "@MSG_ADMIN@": "« Seul le propriétaire change les fonctions et les options. »",
        "@ECRAN@": "Changer vos fonctions et vos options",
        "@ANCRE_RETRAIT@": "Retirer une fonction n'efface rien",
        "@FORFAIT_COMPREND@": "le forfait en comprend 1 Go",
        "@FORFAIT_COMPREND2@": "le forfait comprend 1 Go de place pour les documents déposés",
        "@SOURCE_PLACE@": "elle se lit dans la ligne datée des prix de l'abonnement en vigueur ce jour-là (`tarifs_abonnement.place_comprise_octets` ; voir « Abonnements · forfait et fonctions », « Fonctions prises et garde commune »)",
        "@UN_RETRAIT@": "le retrait d'une fonction",
        "@NI_RETRAIT@": "ni le retrait d'une fonction",
    },
}


def voc(texte, v):
    for k, val in VOC[v].items():
        texte = texte.replace(k, val)
    if re.search(r"@[A-Z_0-9]+@", texte):
        erreurs.append("jeton de vocabulaire restant : " + re.search(r"@[A-Z_0-9]+@", texte).group(0))
    return texte


# ------------------------------------------------------------------ le fichier nouveau : place-des-documents.md
TETE_NOUVEAU = """---
paths:
  - "**/*{PlaceDocuments,Stockage,Piece,Fichier,Upload}*"
  - "**/*{PlaceDocuments,Stockage,Piece,Fichier,Upload}*/**"
---
# Place des documents déposés

Décisions de l'éditeur sur la place des documents que la société dépose : ce qui y compte, la place comprise, son contrôle à chaque dépôt, le refus faute de place et ses messages, les alertes, la page « Abonnement », la place à la fermeture, à la cession et au départ, le cabinet et les tests ; elles s'appliquent à tout le code et se lisent avec « E-mails, journal d'audit, téléchargements, fichiers reçus » (emails-audit-fichiers.md), qui garde les fichiers reçus, leurs limites et leurs contrôles, « @T_ABO_F@ » (abonnements-formules.md), qui garde « Stockage », son prix, son ajout et son retrait, et « Vitesse et tables de totaux », qui garde la table `place_documents` et sa vérification de chaque nuit ; une nouvelle décision de ce thème s'écrit ici, courte et claire, à la place de celle qu'elle change (décision de Claude, option recommandée).

## Décisions de l'éditeur

- Place des documents déposés (1 Go compris, place mise à jour à chaque dépôt et comparée à la place comprise : décision de l'éditeur ; le reste : décision de Claude, option recommandée) : une seule place pour toute la société et tous ses établissements, la somme des tailles des fichiers qui y comptent (ci-dessous, « Comptent, seuls ») ; @FORFAIT_COMPREND@ (ci-dessous, « Place comprise ») et « Stockage » en ôte la limite (voir « @T_ABO_F@ », « Stockage ») ; avec ou sans « Stockage », la place utilisée se met à jour à chaque dépôt qui compte, dans la transaction qui l'enregistre, et, sans « Stockage », elle s'y compare à la place comprise avant que rien ne s'enregistre (ci-dessous, « Le contrôle se fait ») ; un fichier que l'on télécharge depuis PILIQI (documents par période, export, PDF) ne compte jamais ; rien ne s'efface jamais pour faire de la place : tout fichier déposé se garde dix ans (voir « Conservation et effacements »)."""

R11 = "  - Comptent, seuls, les fichiers que déposent les comptes de la société et qui se rangent dans ses tables : la pièce, les pages ajoutées et les documents joints d'un achat ou d'un avoir fournisseur, « Joindre la facture » compris ; la pièce d'une charge ou d'une note de frais ; les documents d'une fiche de fournisseur ; les dépôts et les pièces jointes que la société met elle-même dans les échanges qu'elle garde (dépôts, même à l'endroit d'une demande de son cabinet, réponses aux questions sur ses pièces, échanges avec l'expert-comptable déclaré) (décision de Claude, option recommandée)."

R12 = "  - Ne comptent jamais dans la place de la société, et ne s'y refusent donc jamais faute de place : les documents faits par PILIQI et leurs copies (PDF, copie nettoyée d'une photo, JPEG d'un HEIC, PDF des photos d'une facture papier ou d'un envoi « Une seule pièce », état d'un trajet) ; les factures électroniques reçues et les fichiers de la plateforme, même devenus la pièce d'une charge, et les factures de PILIQI ; la pièce d'un avoir sur une charge validée et la pièce lisible que joint « Corriger » (voir « Charges et TVA ») ; la pièce jointe à une charge déjà enregistrée avec l'autoliquidation, lue sur la charge enregistrée à la réception du fichier, jamais sur le formulaire ; ce que déposent chez leur client le cabinet lié et l'expert-comptable déclaré ; la pièce jointe que la société met dans un fil, un message, une demande ou une question du dossier de son cabinet, rangée chez le cabinet (ci-dessous, « Cabinet d'expertise comptable ») ; les fichiers prêts à télécharger (documents par période, exports, export complet du départ) ; les fichiers d'import et les relevés bancaires ; les pièces de la vérification de la société ; tout autre fichier reçu (livre de police, bon de rachat signé compris, même devenu la pièce de l'achat du rachat, contrat de dépôt, casse et don, assurance, chantiers, devis et rétractation, carte grise, logo, preuve d'exportation, pièce d'un réglage fiscal, fichier joint à une écriture, déclarations et accusés, paie, décisions des associés) (décision de Claude, option recommandée)."

R13 = "  - Chaque fichier reçu porte sur sa ligne, dès sa réception et sans jamais changer, sa taille en octets (`bigint`), celle de l'original gardé octet pour octet, mesurée par le serveur, jamais lue dans ce qu'annonce le navigateur, et s'il compte, d'après le geste qui l'a reçu et, pour une charge, d'après la charge enregistrée, jamais d'après la table où il est rangé ; il compte une seule fois, à sa réception, sa reprise dans une charge, un achat ou une écriture ne comptant pas de nouveau ; retiré ou remplacé, il reste gardé dix ans et reste compté (décision de Claude, option recommandée)."

R14 = "  - Le contrôle se fait dans la transaction qui enregistre l'envoi, avant les contrôles de ses fichiers : la ligne de la société dans `place_documents` (voir « Vitesse et tables de totaux », « `place_documents` (table de la société ») se verrouille en dernier, après la ou les lignes de tête du journal d'audit que le geste écrit, refus compris, dans le même ordre que tout geste qui change la place (effacement d'un fichier, fin de « Stockage », vérification de chaque nuit), puis la place utilisée plus la taille de tous les fichiers de l'envoi qui comptent se compare à la place comprise, « Stockage » et la place comprise lus en vigueur ce jour-là dans cette transaction ; sans « Stockage », si elle la dépasse, tout l'envoi se refuse : aucune ligne de fichier ne s'écrit, et la transaction se valide, jamais annulée par une exception, avec la seule ligne du journal d'audit du refus et le seuil de la place pleine, que note la fonction de la base ; le refus s'enregistre sous le jeton de l'envoi comme toute réponse (voir « Demandes répétées »), et l'écran qui le montre donne un jeton neuf : l'envoi refait, après l'ajout de « Stockage » ou un effacement, est une demande neuve ; sinon ses fichiers s'enregistrent en contrôle et leur taille s'ajoute, une place égale à la place comprise passant ; aucun verrou ne se tient pendant l'écriture dans le stockage objet ni pendant l'antivirus ; les objets d'un envoi s'écrivent dans le compartiment sans verrou, où ils restent tant que leur pièce n'est pas définitive (voir « Sécurité du code »), un envoi refusé effaçant aussitôt ses objets déjà écrits, et la tâche de chaque nuit effaçant, une société à la fois, un objet de ce compartiment sans ligne depuis plus d'un jour ; un envoi rejoué sous son jeton ne compte jamais deux fois (refus de tout l'envoi : décision de Claude, option recommandée)."

R15 = "  - La place ne baisse que dans la transaction qui efface un fichier compté : refusé par ses contrôles, comme doublon (même empreinte de l'original, voir « Achats et stock ») ou sans réponse de l'antivirus ; d'une charge supprimée avant sa validation ou d'un brouillon d'achat ou d'avoir supprimé ; accepté quand son document n'existe plus (supprimé pendant ses contrôles) ou jamais joint (formulaire abandonné), effacé avec sa ligne d'envoi au bout des 30 jours (voir « Conservation et effacements ») ; d'un exercice effacé au bout des dix ans ; ou au départ ; un fichier accepté qui rejoint sa pièce ne la change pas (décision de Claude, option recommandée)."

R16 = "  - Refus faute de place (décision de Claude, option recommandée) : le navigateur ne contrôle jamais la place et la page n'en porte aucun chiffre ; dans le panneau d'un établissement, sans aucun chiffre pour personne, le propriétaire et l'administrateur qui a accès à tous les établissements lisent seuls « Ces fichiers n'ont pas été enregistrés : la place des documents déposés de la société est pleine. Rien ne s'efface. », le propriétaire avec « Ajoutez « Stockage » dans l'espace de la société, page « Abonnement ». », sans bouton, l'administrateur avec @MSG_ADMIN@, et tout autre compte lit seulement « Ces fichiers n'ont pas été enregistrés pour le moment. Rien ne s'efface. Demandez au propriétaire. », sans parler de la place ; dans l'espace de la société, le propriétaire et cet administrateur lisent le même message, avec en plus « Il reste [x] Mo ; cet envoi pèse [y] Mo. », la place restante écrite « 0 Mo » dès que la place utilisée atteint ou dépasse la place comprise, et la taille de l'envoi arrondie au dixième du dessus, le propriétaire avec le bouton « Ajouter « Stockage » », qui ouvre « @ECRAN@ » sur elle, et tout autre compte le message sans la place ; pour un seul fichier, « Ce fichier n'a pas été enregistré : … »."

R17 = "  - Quand sa pièce est refusée faute de place, un achat ou un avoir fournisseur se valide quand même, « pièce du fournisseur manquante » (voir « Achats et stock »), la TVA d'un achat « Facture à recevoir » attend sa facture, et une charge reste à valider, sans TVA déduite (voir « Charges et TVA »), jusqu'à ce que sa pièce soit déposée ; une charge enregistrée avec l'autoliquidation, l'avoir sur une charge validée et « Corriger » reçoivent toujours leur pièce (ci-dessus, « Ne comptent jamais ») ; une facture reçue par la plateforme, jamais refusée, sert de pièce (décision de Claude, option recommandée)."

R18 = "- Place comprise (1 Go : décision de l'éditeur ; le reste : décision de Claude, option recommandée) : @FORFAIT_COMPREND2@ (ci-dessus, « Place des documents déposés »), une seule pour toute la société et tous ses établissements ; @SOURCE_PLACE@, jamais écrite dans le code, une place comprise plus petite étant une hausse (voir « Abonnements », « Changement de prix ») ; 1 Go vaut 1 073 741 824 octets et 1 Mo 1 048 576 octets, comme les 10 Mo d'un fichier ; une taille de la place s'écrit en Mo sous 1 Go et en Go au-delà, à une décimale, arrondie au dixième du dessous, sauf la taille d'un envoi refusé, arrondie au dixième du dessus (ci-dessus, « Refus faute de place »), sans décimale quand elle est nulle (« 1 Go », « 614,4 Mo »)."

R20 = "- Alertes de la place, sans « Stockage » (décision de Claude, option recommandée) : à 80 % de la place comprise (place utilisée × 10 ≥ place comprise × 8, en nombres entiers : 858 993 460 octets pour 1 Go) et au premier envoi refusé faute de place, une seule fois par seuil, l'« À faire » de l'espace de la société, la cloche, un bandeau de la page « Abonnement » et un e-mail le disent au propriétaire, avec « Ajouter « Stockage » », et à l'administrateur qui a accès à tous les établissements, sans bouton, avec @MSG_ADMIN@, à eux seuls, sans nommer d'établissement : « Vos documents déposés occupent [819,2 Mo] sur [1 Go] compris. Au-delà, les nouveaux dépôts seront refusés ; rien ne s'efface. », puis « La place de vos documents déposés est pleine : un envoi a été refusé. Rien ne s'efface ; les documents faits par PILIQI et les factures électroniques reçues continuent sans limite. » ; un seuil se réarme quand la place repasse sous 80 % ou quand « Stockage » est ajouté ; à la fin de « Stockage » et après une correction de la nuit, chaque seuil se réévalue aussitôt sur la place utilisée, dans la même transaction : celui de 80 % part s'il est atteint, celui de la place pleine part, avec son message de fin de « Stockage » (ci-dessous, « Place au-delà de la place comprise »), si la place utilisée atteint la place comprise ; l'entrée de l'« À faire » s'arrête quand son fait cesse."

R21 = "- Page « Abonnement », section « Place des documents déposés » (décision de Claude, option recommandée) : une barre et « [614,4 Mo] utilisés sur [1 Go] compris », ou, avec « Stockage », « [1,4 Go] utilisés · sans limite avec « Stockage » », sans barre, chaque taille écrite comme le dit « Place comprise » (ci-dessus), « 0 Mo » à zéro et « moins de 0,1 Mo » au-dessus ; la barre change de couleur à 80 % et pleine ; dessous, « Ne comptent pas : les documents faits par PILIQI, les factures électroniques reçues et les fichiers que la loi demande, comme le livre de police. » ; elle lit la seule ligne de sa société dans `place_documents`, la place comprise en vigueur et « Stockage » ; aucun écran d'un établissement ne montre la place, ni chiffre, ni barre, ni alerte, seulement le refus d'un envoi (ci-dessus, « Refus faute de place ») ; chaque écran attend son image acceptée (voir « Écrans »)."

R22 = "- Place au-delà de la place comprise après le retrait de « Stockage » (décision de Claude, option recommandée) : le retrait n'efface rien, et dès la fin de « Stockage » chaque envoi qui compte se refuse tant que la place utilisée plus l'envoi dépasse la place comprise ; les documents se gardant dix ans, elle ne baisse que par les effacements de la liste fermée (voir « Conservation et effacements ») et, en pratique, les dépôts restent refusés ; la confirmation du retrait le dit dès que la place utilisée atteint 80 % de la place comprise, à la place comprise ou au-delà : « Vos documents déposés occupent [1,4 Go] pour [1 Go] compris. Sans « Stockage », rien ne s'efface, mais aucun nouveau document ne se déposera à partir du JJ/MM/AAAA : vos documents se gardent dix ans, et la place utilisée ne redescendra presque jamais sous [1 Go]. », et entre 80 % et la place comprise : « Vos documents déposés occupent [900 Mo] sur le [1 Go] compris. Sans « Stockage », les nouveaux dépôts seront refusés dès que la place sera pleine ; rien ne s'efface. » ; à la fin de « Stockage », l'alerte de la place pleine part aussitôt, avec « « Stockage » a pris fin : vos documents déposés occupent [1,4 Go] pour [1 Go] compris ; les nouveaux dépôts sont refusés. Rien ne s'efface. »."

R23 = "- La place suit la société (décision de Claude, option recommandée) : les fichiers d'un établissement fermé, cédé ou passé à la cession restent à la société et restent comptés, rien ne passant à l'acquéreur ; une société suspendue ou résiliée, en lecture seule, ne dépose plus rien et reçoit toujours ses factures électroniques ; @UN_RETRAIT@ n'efface jamais rien (voir « @T_ABO_F@ », « @ANCRE_RETRAIT@ ») ; « Effacer maintenant » remet la place à zéro sans supprimer sa ligne, gardée comme celle de la société (voir « Données personnelles », « Départ ») ; avec « Garder jusqu'aux délais légaux », chaque effacement à son terme la baisse."

R24 = {
    "tete": "- Cabinet d'expertise comptable (décision de Claude, option recommandée) : sa place se compte de même, sur sa ligne de `place_documents`, avec les fichiers rangés dans ses tables : ses propres pièces, les pièces jointes de ses échanges, celles que ses clients y mettent comprises, et les fichiers que son équipe dépose dans ses dossiers ; sa formule lui donne la place comprise et l'option « Stockage » comme à toute société, mais la pièce jointe qu'un client met dans un fil, un message, une demande ou une question du dossier ne se refuse jamais faute de place, même place pleine, et compte ; ce que son équipe dépose chez un client se range chez le client et ne compte dans aucune place (ci-dessus, « Ne comptent jamais »).",
    "carte": "- Cabinet d'expertise comptable, dont l'abonnement est à part (décision de Claude, option recommandée) : sa place se compte de même, sur sa ligne de `place_documents`, avec les fichiers rangés dans ses tables : ses propres pièces, les pièces jointes de ses échanges, celles que ses clients y mettent comprises, et les fichiers que son équipe dépose dans ses dossiers ; tant que son abonnement ne fixe pas sa place comprise, aucun de ses envois ne se refuse faute de place et aucune alerte ne part, sa page d'abonnement disant « [x] utilisés », sans barre ; ce que son équipe dépose chez un client se range chez le client et ne compte dans aucune place (ci-dessus, « Ne comptent jamais »).",
}

R25 = "- Tests de la place des documents (décision de Claude, option recommandée) : un envoi permis et un refusé de chaque sorte qui compte, et un envoi de chaque sorte qui ne compte jamais, accepté à place pleine (facture électronique reçue, import en charge, livre de police et bon de rachat, assurance, avoir sur une charge validée, pièce de « Corriger », pièce d'une charge enregistrée avec l'autoliquidation, dépôt du cabinet lié et de l'expert-comptable déclaré chez un client, sans un mot sur la place) ; les copies (JPEG d'un HEIC, photo nettoyée, PDF « Une seule pièce ») jamais comptées, seul l'original comptant, à la taille mesurée par le serveur, jamais celle qu'annonce le navigateur ; place après l'envoi à la place comprise moins un octet, égale et plus un octet ; un envoi de dix fichiers qui dépasse, refusé en entier, sans ligne de fichier ni objet gardé, avec sa ligne d'audit et son seuil gardés ; deux envois simultanés de deux établissements qui ne tiennent pas ensemble, un seul accepté, un dépôt pendant la vérification de la nuit et un dépôt en même temps qu'un effacement, sans interblocage ni écart, un fichier accepté pendant la vérification de la nuit compté une seule fois (groupe `concurrence`) ; un fichier refusé par ses contrôles, comme doublon ou sans réponse qui rend sa place, un fichier accepté qui ne la change pas, un fichier retiré qui reste compté, une charge ou un brouillon supprimé qui la rend, un document supprimé pendant le contrôle de son fichier et un formulaire abandonné, place rendue au bout des 30 jours, objet effacé et aucun écart la nuit, un exercice effacé au bout des dix ans qui la baisse ; un objet du compartiment sans verrou resté sans ligne, effacé par la tâche de la nuit, une société à la fois ; un jeton rejoué qui ne compte pas deux fois, et l'envoi refait sous un jeton neuf après l'ajout de « Stockage », accepté ; « Stockage » ajouté (envoi au-delà accepté le jour même), retiré au-dessus de la place comprise (envoi refusé dès sa fin, rien d'effacé), retiré en paiement à l'année (fin à la fin de l'année payée), retrait annulé, choisi avant la validation (place comprise jusqu'à la validation) ; chaque seuil une seule fois, réarmé sous 80 %, réévalué à la fin de « Stockage » entre 80 % et 100 % et au-delà, et après une correction de la nuit ; chaque message selon l'écran et le compte : dans un établissement, le propriétaire, l'administrateur qui a accès à tous les établissements et le vendeur chacun son texte, aucun chiffre pour personne, aucun mot sur la place pour le vendeur, les chiffres dans l'espace de la société pour le propriétaire et cet administrateur seuls ; un fichier effacé sur une place déjà à zéro qui s'efface quand même ; un refus dans l'espace de la société après le retrait de « Stockage » au-delà de la place comprise, qui dit « Il reste 0 Mo », jamais un nombre négatif, et un envoi refusé qui dépasse de peu la place restante, sa taille écrite au dixième du dessus et toujours plus grande que la place restante écrite (« Il reste 5 Mo ; cet envoi pèse 5,1 Mo. ») ; les messages du retrait et de la fin de « Stockage » à la place comprise exactement, à 1,05 Go et au-delà, qui disent « pour [1 Go] compris » ; la place d'une société jamais lue ni changée depuis une autre ou par l'uuid d'une autre, la fonction de la base ne rendant que oui ou non dans un établissement, la lecture de `place_documents` refusée dans le contexte d'un établissement, `app:verifier-isolation` sur `place_documents` ; la ligne née avec la société, gardée à zéro quand la société est effacée et sautée par la nuit ; un établissement fermé ou cédé dont les fichiers restent dans la somme de la nuit ; la pièce jointe d'un client dans un fil du cabinet, jamais comptée chez le client, comptée dans la place du cabinet ; la vérification de chaque nuit qui corrige un écart sous verrou ; la somme de l'éditeur cachée sous 10 sociétés ; en navigateur, chaque geste : envoi refusé et son message, « Ajouter « Stockage » », la barre, la confirmation du retrait et son annulation, l'alerte de l'« À faire »."

# ------------------------------------------------------------------ lignes ajoutées ailleurs
R10_RENVOI = "- Place des documents déposés : ce qui compte dans la place de la société, la place comprise, son contrôle à chaque dépôt, le refus faute de place et ses messages, et les alertes suivent « Place des documents déposés » (place-des-documents.md) ; les limites de chaque fichier restent celles de ce fichier (ci-dessus, « Pièces jointes d'un échange entre le comptable et la société »)."

R19 = {
    "carte": "- Stockage (place sans limite, une seule pour toute la société : décision de l'éditeur ; le reste : décision de Claude, option recommandée) : la fonction qui ôte la limite de la place des documents déposés (voir « Place des documents déposés ») : pièces en PDF ou en photo, dix fichiers au plus par pièce et par envoi, 10 Mo au plus par fichier, sans limite de place, gardées dix ans ; une seule pour toute la société, à son prix lu dans `tarifs_fonctions`, jamais écrit dans le code (5 € HT par mois à sa création) ; choisie aux premières étapes, elle prend effet à la validation de la société, la place comprise s'appliquant jusque-là ; ensuite, le propriétaire seul l'ajoute ou la retire, avec les dates d'effet, les gardes, la ligne de facture, la TVA et le plafond de toute fonction (ci-dessus, « Le propriétaire choisit aux premières étapes », « Changer les fonctions, les options » et « Plafond ») ; avec ou sans elle, la place utilisée se tient à jour à chaque dépôt ; la retirer n'efface aucun fichier, et au-delà de la place comprise les dépôts suivants se refusent (voir « Place des documents déposés », « Place au-delà de la place comprise »).",
    "tete": "- Stockage (place sans limite, une seule pour toute la société : décision de l'éditeur ; le reste : décision de Claude, option recommandée) : l'option qui ôte la limite de la place des documents déposés (voir « Place des documents déposés ») : pièces en PDF ou en photo, dix fichiers au plus par pièce et par envoi, 10 Mo au plus par fichier, sans limite de place, gardées dix ans ; une seule pour toute la société, au même prix dans chaque formule, à son prix daté avec ceux des options, jamais écrit dans le code (5 € HT par mois à sa création), hors de la formule ; choisie aux premières étapes, elle prend effet à la validation de la société, la place comprise s'appliquant jusque-là ; ensuite, le propriétaire seul l'ajoute ou la retire, avec les gardes de « Changer la formule, les options » (ci-dessus) ; ajoutée, elle vaut le jour même ; retirée, elle finit le dernier jour du mois, au calendrier du siège, à l'année à la fin de l'année payée, le retrait s'annulant jusque-là ; elle se facture sur sa ligne, au territoire du siège, avec la remise du paiement à l'année (voir « Abonnements », « Une ligne par prix ») ; avec ou sans elle, la place utilisée se tient à jour à chaque dépôt ; la retirer n'efface aucun fichier, et au-delà de la place comprise les dépôts suivants se refusent (voir « Place des documents déposés », « Place au-delà de la place comprise »).",
}

R26 = "  - `place_documents` (table de la société, `BelongsToSociete`, une ligne par société, sans établissement ; voir « Place des documents déposés ») (décision de Claude, option recommandée) : la place utilisée en octets (`bigint`, jamais négative, par une contrainte de contrôle) et l'état de ses deux alertes ; unicité (societe_id), que `app:verifier-isolation` contrôle ; la ligne naît dans la fonction qui crée la société et n'est jamais supprimée, une ligne absente étant une erreur, jamais un zéro ; à l'effacement de la société, elle passe à zéro avec ses alertes, et la vérification de chaque nuit saute une société effacée ; sa politique de lecture du rôle de PILIQI exige un contexte sans établissement actif dont les établissements lisibles sont tous ceux de la société (page « Abonnement », vérification de chaque nuit), toute autre lecture passant par ses fonctions ; trois fonctions de la base, `SECURITY DEFINER`, la tiennent, « Stockage » pris ou non : l'une ajoute un envoi, rend oui ou non et note elle-même, sous le même verrou, le seuil qu'il franchit (80 % ou premier refus) ; l'autre retire un fichier effacé sans jamais bloquer l'effacement, une place qui passerait sous zéro s'arrêtant à zéro, l'écart écrit aux journaux du système et repris la nuit ; la troisième réévalue les seuils, appelée par la tâche qui applique la fin de « Stockage » et par la vérification de chaque nuit ; l'alerte d'un seuil noté part après la transaction, dans le contexte de la société ; chacune verrouille en dernier, après la ligne de tête du journal d'audit que le geste écrit, s'il en écrit, la ligne de la société du contexte (`FOR UPDATE`) et lève une erreur si elle ne touche aucune ligne, avec les politiques du rôle des migrations qu'elle demande (voir « Tables de la base ») ; chaque nuit, une société à la fois, sous le même verrou, la vérification, dans un contexte dont les établissements lisibles sont tous ceux de la société, ouverts, fermés ou cédés, compare la place à la somme, lue après le verrou en une seule requête, donc sur un seul instantané, des tailles des fichiers qui comptent (fichiers joints à leur pièce, retirés ou remplacés compris, et fichiers d'un envoi en contrôle ou accepté pas encore joint, jamais la ligne d'envoi d'un fichier déjà joint), sur un index partiel de chaque table de fichiers, corrige l'écart et l'écrit aux journaux du système ; pendant 30 jours, la page « Abonnement » dit « La place utilisée a été recomptée cette nuit depuis vos fichiers : un écart de [taille] a été corrigé. Vos fichiers n'ont pas changé. » ; une correction au-dessus de la place comprise n'efface rien."

R27 = "- La place des documents (voir « Place des documents déposés ») : dans le panneau d'un établissement, et pour tout compte qui ne voit pas tous les établissements, la fonction de la base qui ajoute un envoi ne rend que oui ou non, jamais la place utilisée ni la place comprise ; la page « Abonnement » lit la seule ligne de sa société ; la vérification de chaque nuit lit la liste des sociétés par la fonction qui liste ce qu'une tâche traite, puis travaille une société à la fois, dans son contexte ; les statistiques de l'éditeur n'en lisent, par une fonction de la base, qu'une somme de toutes les sociétés, montrée à partir de 10 sociétés (voir « Administration de l'éditeur ») (décision de Claude, option recommandée)."

R28 = "- Place des documents (décision de Claude, option recommandée) : ni une place pleine, ni le retrait de « Stockage », @NI_RETRAIT@ n'effacent un fichier ; la place ne baisse que par les effacements de la liste fermée ci-dessus, et aucun écran ne propose d'effacer un document pour faire de la place (voir « Place des documents déposés », « La place ne baisse que »)."

# ------------------------------------------------------------------ changements sur place : (fichier, ligne, [(x, y), ...], raison)
EN_PLACE = {
    "tete": [
        ("vitesse-et-tables-de-totaux.md", 18, [("`lignes_a_lettrer` (table de la société »), ", "`lignes_a_lettrer` (table de la société »), `place_documents`, table de la société (`BelongsToSociete`, ci-dessous, « `place_documents` (table de la société »), ")],
         "La place utilisée est une table de totaux de la société : elle entre dans la liste fermée des exceptions."),
        ("vitesse-et-tables-de-totaux.md", 61, [("aucune table de totaux, et aucune", "aucune table de totaux, hors `place_documents`, tenue à chaque dépôt (ci-dessous, « `place_documents` (table de la société »), et aucune")],
         "Sinon la ligne dirait qu'aucune table de totaux ne touche les pièces."),
        ("vitesse-et-tables-de-totaux.md", 89, [("(ci-dessus, « Chaque table de totaux est une table ») ;", "(ci-dessus, « Chaque table de totaux est une table ») et `place_documents` (ci-dessous, « `place_documents` (table de la société ») ;"), ("ne lit l'abonnement ;", "ne lit l'abonnement ni la place utilisée ;")],
         "La page « Abonnement » lit la place ; un établissement ne la lit jamais."),
        ("vitesse-et-tables-de-totaux.md", 96, [("sur l'index de leur état.", "sur l'index de leur état ; la place de toutes les sociétés s'additionne sur `place_documents`, par une fonction de la base, montrée seulement à partir de 10 sociétés.")],
         "Les statistiques de l'éditeur lisent la somme de la place (M3 : cachée sous 10 sociétés)."),
        ("abonnements.md", 37, [("sans montant ni nom d'un autre établissement ;", "sans montant ni nom d'un autre établissement, et, au propriétaire et à l'administrateur qui a accès à tous les établissements, le refus d'un dépôt faute de place, sans chiffre ni bouton (voir « Place des documents déposés », « Refus faute de place ») ;")],
         "G6 : seule exception à « aucun écran d'un établissement ne montre l'abonnement », sans chiffre ni bouton."),
        ("abonnements.md", 45, [("les comptes en plus ; les factures en plus ;", "les comptes en plus ; « Stockage » ; les factures en plus ;")],
         "G2 : « Stockage », option sans la carte, a sa ligne de facture."),
        ("abonnements.md", 51, [("la formule, les comptes en plus, les factures en plus", "la formule, les comptes en plus, « Stockage », les factures en plus")],
         "G2 : la ligne de « Stockage » prend le territoire du siège."),
        ("abonnements.md", 74, [("ni une baisse de formule ne bloque jamais", "ni une baisse de formule, ni une place des documents déposés pleine ne bloque jamais")],
         "La place pleine ne refuse que les dépôts qui comptent ; tout le reste de la liste continue."),
        ("isolation-et-lectures.md", 79, [("page « Abonnement » et factures de PILIQI)", "page « Abonnement » et factures de PILIQI, place des documents et sa vérification de chaque nuit)")],
         "La vérification de chaque nuit et la somme de l'éditeur lisent hors de la portée courante."),
        ("tableau-de-bord.md", 59, [(") et de « Cabinets d'expertise comptable »", "), de « Place des documents déposés » (seuils de la place : « Alertes de la place ») et de « Cabinets d'expertise comptable »")],
         "Les alertes de la place entrent dans l'« À faire » de l'abonnement, liste fermée."),
        ("administration-de-l-editeur.md", 69, [("et comptes sur l'index de leur état ;", "et comptes sur l'index de leur état, et, par une fonction de la base, la place utilisée par toutes les sociétés, additionnée, montrée seulement à partir de 10 sociétés (« moins de 10 sociétés » sinon) ;")],
         "L'éditeur paie le stockage objet : il voit le total, jamais une société, et pas sous 10 sociétés (M3)."),
        ("administration-de-l-editeur.md", 97, [("jamais le nombre de factures d'un mois ni un montant", "jamais le nombre de factures d'un mois, la place utilisée par ses documents ni un montant")],
         "La fiche d'une société ne dit rien de son activité hors d'une ouverture."),
        ("CLAUDE.md", 85, [("| E-mails, journal d'audit, téléchargement des documents par période, fichiers reçus | `emails-audit-fichiers.md` |", "| E-mails, journal d'audit, téléchargement des documents par période, fichiers reçus ; et, à part, place des documents déposés : ce qui y compte, place comprise, contrôle à chaque dépôt, refus faute de place, alertes, page « Abonnement », tests | `emails-audit-fichiers.md` ; à part : `place-des-documents.md` |")],
         "I8 : le sommaire nomme le fichier de la place, sur la même ligne pour garder les numéros."),
        ("abonnements-formules.md", 33, [("chaque compte en plus des comptes compris, 5 € HT par mois ;", "chaque compte en plus des comptes compris, 5 € HT par mois ; « Stockage », 5 € HT par mois, pour toute la société (ci-dessous, « Stockage ») ;")],
         "G2 : sans la carte, « Stockage » est une option, au même prix dans chaque formule."),
        ("abonnements-formules.md", 53, [("les formules et leurs prix HT, le forfait, les factures au-delà,", "les formules et leurs prix HT, le forfait, les factures au-delà, l'option « Stockage » et son prix HT, la place comprise des documents déposés, le refus d'un dépôt qui la dépasserait et que rien ne s'efface,")],
         "I9 : les conditions générales disent la place comprise et le refus, pour qu'ils soient opposables."),
        ("conservation-et-effacements.md", 41, [("après 30 jours (décision de Claude) ;", "après 30 jours, avec le fichier accepté qui n'a rejoint aucune pièce, resté jusque-là dans le compartiment sans verrou (voir « Sécurité du code »), sa place rendue (voir « Place des documents déposés », « La place ne baisse que ») (décision de Claude ; fichier jamais joint : décision de Claude, option recommandée) ;")],
         "G4 : le fichier accepté jamais joint s'efface avec sa ligne d'envoi et rend sa place."),
    ],
    "carte": [
        ("vitesse-et-tables-de-totaux.md", 18, [("la place des fichiers déposés, table de la société (voir « E-mails, journal d'audit, téléchargements, fichiers reçus », « Place des fichiers déposés »)", "`place_documents`, la place des documents déposés, table de la société (`BelongsToSociete`, ci-dessous, « `place_documents` (table de la société »)")],
         "G1 : la ligne de la carte renvoie à la table de la place, décrite ci-dessous."),
        ("vitesse-et-tables-de-totaux.md", 61, [("hors la place des fichiers déposés, tenue à chaque dépôt (voir « E-mails, journal d'audit, téléchargements, fichiers reçus », « Place des fichiers déposés »)", "hors `place_documents`, la place des documents déposés, tenue à chaque dépôt (ci-dessous, « `place_documents` (table de la société »)")],
         "G1 : même renvoi, vers la table."),
        ("vitesse-et-tables-de-totaux.md", 89, [("(ci-dessus, « Chaque table de totaux est une table ») ;", "(ci-dessus, « Chaque table de totaux est une table ») et `place_documents` (ci-dessous, « `place_documents` (table de la société ») ;"), ("ne lit l'abonnement ;", "ne lit l'abonnement ni la place utilisée ;")],
         "La page « Abonnement » lit la place ; un établissement ne la lit jamais."),
        ("vitesse-et-tables-de-totaux.md", 96, [("sur l'index de leur état.", "sur l'index de leur état ; la place de toutes les sociétés s'additionne sur `place_documents`, par une fonction de la base, montrée seulement à partir de 10 sociétés.")],
         "Les statistiques de l'éditeur lisent la somme de la place (M3 : cachée sous 10 sociétés)."),
        ("abonnements.md", 37, [("sans montant ni nom d'un autre établissement ;", "sans montant ni nom d'un autre établissement, et, au propriétaire et à l'administrateur qui a accès à tous les établissements, le refus d'un dépôt faute de place, sans chiffre ni bouton (voir « Place des documents déposés », « Refus faute de place ») ;")],
         "G6 : seule exception à « aucun écran d'un établissement ne montre l'abonnement », sans chiffre ni bouton."),
        ("abonnements.md", 74, [("ni la place des fichiers déposés ne bloque jamais", "ni la place des documents déposés ne bloque jamais")],
         "G1 : un seul nom, celui de l'éditeur : « documents déposés »."),
        ("abonnements.md", 97, [("ce que cache un retrait, la place des fichiers déposés, les prix gardés", "ce que cache un retrait, « Stockage », les prix gardés"), ("`CLAUDE.md`).", "`CLAUDE.md`) ; la place des documents déposés : voir « Place des documents déposés » (place-des-documents.md).")],
         "I8 : la place a son fichier ; « Stockage » reste avec les fonctions."),
        ("isolation-et-lectures.md", 79, [("page « Abonnement » et factures de PILIQI)", "page « Abonnement » et factures de PILIQI, place des documents et sa vérification de chaque nuit)")],
         "La vérification de chaque nuit et la somme de l'éditeur lisent hors de la portée courante."),
        ("tableau-de-bord.md", 59, [(", de « E-mails, journal d'audit, téléchargements, fichiers reçus » (place des fichiers : « Place des fichiers déposés »)", ", de « Place des documents déposés » (seuils de la place : « Alertes de la place »)")],
         "G1 : l'entrée de l'« À faire » renvoie aux alertes du fichier de la place."),
        ("administration-de-l-editeur.md", 69, [("sur l'index de leur état ou de leurs périodes ;", "sur l'index de leur état ou de leurs périodes, et, par une fonction de la base, la place utilisée par toutes les sociétés, additionnée, montrée seulement à partir de 10 sociétés (« moins de 10 sociétés » sinon) ;")],
         "L'éditeur paie le stockage objet : il voit le total, jamais une société, et pas sous 10 sociétés (M3)."),
        ("administration-de-l-editeur.md", 97, [("jamais le nombre de factures d'un mois ni un montant", "jamais le nombre de factures d'un mois, la place utilisée par ses documents ni un montant")],
         "La fiche d'une société ne dit rien de son activité hors d'une ouverture."),
        ("CLAUDE.md", 68, [("place des fichiers déposés,", "« Stockage » (la place des documents déposés : `place-des-documents.md`),")],
         "I8 : la place a son fichier."),
        ("CLAUDE.md", 85, [("| E-mails, journal d'audit, téléchargement des documents par période, fichiers reçus | `emails-audit-fichiers.md` |", "| E-mails, journal d'audit, téléchargement des documents par période, fichiers reçus ; et, à part, place des documents déposés : ce qui y compte, place comprise, contrôle à chaque dépôt, refus faute de place, alertes, page « Abonnement », tests | `emails-audit-fichiers.md` ; à part : `place-des-documents.md` |")],
         "I8 : le sommaire nomme le fichier de la place, sur la même ligne pour garder les numéros."),
        ("abonnements-formules.md", 15, [("le compte des factures, la place des fichiers déposés,", "le compte des factures, « Stockage » (la place des documents déposés : « Place des documents déposés », place-des-documents.md),")],
         "I8 : la place a son fichier."),
        ("abonnements-formules.md", 20, [("1 Go de place pour les fichiers déposés", "1 Go de place pour les documents déposés")],
         "G1 : un seul nom, celui de l'éditeur : « documents déposés »."),
        ("abonnements-formules.md", 24, [("la limite de place des fichiers déposés", "la limite de place des documents déposés")],
         "G1 : un seul nom, celui de l'éditeur : « documents déposés »."),
        ("abonnements-formules.md", 53, [("la place des fichiers déposés,", "la place comprise des documents déposés, le refus d'un dépôt qui la dépasserait et que rien ne s'efface,")],
         "I9 : les conditions générales disent la place comprise et le refus, pour qu'ils soient opposables."),
        ("abonnements-formules.md", 55, [("et la place utilisée dans sa ligne de la société (voir « E-mails, journal d'audit, téléchargements, fichiers reçus », « Place des fichiers déposés »)", "et la place utilisée dans `place_documents` (voir « Place des documents déposés »)")],
         "G1 : renvoi au fichier de la place et nom de la table."),
        ("abonnements-formules.md", 56, None, "G1, G2, I6b, M1 : la ligne « Stockage » de la carte, réécrite : prix lu dans sa table, prise d'effet à la validation, règles communes des fonctions, renvoi au fichier de la place."),
        ("emails-audit-fichiers.md", 124, None, "G1, I8 : la règle de la place de la carte part dans son fichier ; ici, un renvoi."),
        ("nouveau-piliqi.md", 31, [("place des fichiers déposés", "place des documents déposés")],
         "G1 : un seul nom, celui de l'éditeur : « documents déposés »."),
        ("tables-de-la-base.md", 225, [("et la place utilisée, table de la société,", "et `place_documents`, la place utilisée, table de la société (voir « Vitesse et tables de totaux », « `place_documents` (table de la société »),")],
         "Nomme la table de la place, décrite dans « Vitesse et tables de totaux »."),
        ("conservation-et-effacements.md", 41, [("après 30 jours (décision de Claude) ;", "après 30 jours, avec le fichier accepté qui n'a rejoint aucune pièce, resté jusque-là dans le compartiment sans verrou (voir « Sécurité du code »), sa place rendue (voir « Place des documents déposés », « La place ne baisse que ») (décision de Claude ; fichier jamais joint : décision de Claude, option recommandée) ;")],
         "G4 : le fichier accepté jamais joint s'efface avec sa ligne d'envoi et rend sa place."),
    ],
}

LIGNES_ENTIERES = {"carte": {("abonnements-formules.md", 56): R19["carte"], ("emails-audit-fichiers.md", 124): R10_RENVOI}}


def fins(v):
    nf = NOUVEAU_FICHIER
    lst = [
        (nf, voc(TETE_NOUVEAU, v), "Création du fichier de la place (I8) : en-tête, chemins, titre, présentation, et la règle d'entrée (place unique, 1 Go, mise à jour et comparaison à chaque dépôt, rien ne s'efface)."),
        (nf, voc(R11, v), "Liste fermée de ce qui compte (I1 : sans le fichier joint à une écriture ; G7a : sans l'avoir sur une charge ; I4a : les seuls fichiers rangés dans les tables de la société)."),
        (nf, voc(R12, v), "Ce qui ne compte jamais (G7b, I2, I3, I4, autoliquidation) : aucune obligation légale ni aucun flux jamais bloqué ne dépend de la place."),
        (nf, voc(R13, v), "Mesure : la taille de l'original, sur sa ligne ; s'il compte, d'après le geste et la charge enregistrée."),
        (nf, voc(R14, v), "Contrôle sous verrou dans la transaction de l'envoi (G3a ordre des verrous, G3b refus validé et jeton, G4b compartiment sans verrou et objets orphelins)."),
        (nf, voc(R15, v), "Seuls les effacements de la liste fermée rendent de la place (G4a fichier jamais joint, M2 doublon)."),
        (nf, voc(R16, v), "Messages du refus selon l'écran et le compte (G6, I3a, F3) : rien sur la place pour qui ne voit pas tous les établissements."),
        (nf, voc(R17, v), "Ce que devient l'achat ou la charge sans sa pièce (F1), et les pièces jamais refusées (G7)."),
        (nf, voc(R18, v), "1 Go compris (décision de l'éditeur), valeur datée, en unités binaires comme les 10 Mo d'un fichier (G1), hausse si elle baisse (I6a), écriture des tailles (F2)."),
        (nf, voc(R20, v), "Seuils, destinataires, messages exacts (F3), réarmement et réévaluation à la fin de « Stockage » et après la nuit (I5)."),
        (nf, voc(R21, v), "Où se lit la place : la page « Abonnement » seule (M4 : zéro et ce qui ne compte pas)."),
        (nf, voc(R22, v), "Retrait au-dessus de la place comprise : rien d'effacé, dépôts refusés, confirmation dès 80 % (I5)."),
        (nf, voc(R23, v), "Suspension, résiliation, fermeture, cession et départ (G5b : la ligne n'est jamais supprimée)."),
        (nf, voc(R24[v], v), "Le cabinet : ce qu'il dépose chez son client ne compte jamais (I3b), les pièces jointes de ses fils comptent chez lui (I4)."),
        (nf, voc(R25, v), "Tests de chaque cas, protocole de rigueur n° 3 (avec les tests manquants de la relecture)."),
        ("vitesse-et-tables-de-totaux.md", voc(R26, v), "La table de la place, ses trois fonctions, son verrou, sa lecture et sa vérification de chaque nuit (G3c, G4c, G5a, I5, I7)."),
        ("abonnements.md", voc(R27, v), "Lectures de la place hors de la portée courante, explicites et limitées (I3d, M3)."),
        ("conservation-et-effacements.md", voc(R28, v), "La conservation de dix ans prime sur la place."),
    ]
    if v == "tete":
        lst.insert(15, ("emails-audit-fichiers.md", voc(R10_RENVOI, v), "I8 : la place a son fichier ; ici, un renvoi."))
        lst.insert(16, ("abonnements-formules.md", voc(R19["tete"], v), "« Stockage », option sans la carte (G2) : prix daté (I6b), prise d'effet à la validation (M1), dates, facture et TVA."))
    return lst


def construire(v):
    base = BASES[v]
    props = []
    vus = set()
    for fichier, ligne, remplacements, raison in EN_PLACE[v]:
        if (fichier, ligne) in vus:
            erreurs.append(f"deux objets sur {fichier} {ligne}")
        vus.add((fichier, ligne))
        ancien = base[fichier][ligne - 1]
        if remplacements is None:
            nouveau = LIGNES_ENTIERES[v][(fichier, ligne)]
        else:
            nouveau = ancien
            for x, y in remplacements:
                c = nouveau.count(x)
                if c != 1:
                    erreurs.append(f"{v} {fichier}:{ligne} morceau trouvé {c} fois : {x[:80]!r}")
                nouveau = nouveau.replace(x, y, 1)
        nouveau = voc(nouveau, v)
        if nouveau == ancien:
            erreurs.append(f"rien ne change : {v} {fichier} {ligne}")
        if "\n" in nouveau:
            erreurs.append(f"saut de ligne dans une ligne en place : {v} {fichier} {ligne}")
        props.append({"fichier": fichier, "ligne": ligne, "ancien": ancien, "nouveau": nouveau, "raison": raison})
    for fichier, nouveau, raison in fins(v):
        props.append({"fichier": fichier, "ligne": "fin", "ancien": "", "nouveau": nouveau, "raison": raison})
    return props


SORTIES = {"tete": "propositions-finales.json", "carte": "propositions-finales-apres-carte.json"}
for v in ("tete", "carte"):
    props = construire(v)
    with open(os.path.join(ETUDE, SORTIES[v]), "w", encoding="utf-8") as fh:
        json.dump(props, fh, ensure_ascii=False, indent=1)
        fh.write("\n")
    print(v, SORTIES[v], len(props), "objets")

if erreurs:
    print("ERREURS :")
    for e in erreurs:
        print(" ", e)
    sys.exit(1)
print("ERREURS : 0")

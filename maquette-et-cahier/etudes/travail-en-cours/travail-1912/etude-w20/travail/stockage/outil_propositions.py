"""Génère propositions.json et vérifie les propositions sur des copies des règles.

Lit les règles sans les modifier ; écrit seulement dans le dossier de ce script.
Usage : python3 -I outil_propositions.py <dossier des règles> <fichier CLAUDE.md>
"""
import json
import os
import re
import shutil
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
REGLES = sys.argv[1]
CLAUDE_MD = sys.argv[2]

# ---------------------------------------------------------------------------
# Changements en place : (fichier, numéro de ligne, ancien fragment, nouveau fragment, raison)
# ---------------------------------------------------------------------------
EN_PLACE = [
    (
        "vitesse-et-tables-de-totaux.md", 18,
        "), et le compte des factures par jour, table de l'établissement",
        "), `place_documents`, table de la société (`BelongsToSociete`, ci-dessous, « `place_documents` (table de la société »), et le compte des factures par jour, table de l'établissement",
        "La place utilisée est une table de totaux de la société : elle entre dans la liste fermée des exceptions.",
    ),
    (
        "vitesse-et-tables-de-totaux.md", 61,
        "Pièces et fournisseurs (décision de Claude) : aucune table de totaux, et aucune liste",
        "Pièces et fournisseurs (décision de Claude) : aucune table de totaux, hors `place_documents` (ci-dessous, « `place_documents` (table de la société »), et aucune liste",
        "Sinon la ligne dirait qu'aucune table de totaux ne touche les pièces.",
    ),
    (
        "vitesse-et-tables-de-totaux.md", 89,
        "aucune table de totaux, hors le compte des factures (ci-dessus, « Chaque table de totaux est une table ») ; chaque lecture filtre par la société, et aucun écran d'un établissement ne lit l'abonnement ;",
        "aucune table de totaux, hors le compte des factures (ci-dessus, « Chaque table de totaux est une table ») et `place_documents` (ci-dessous, « `place_documents` (table de la société ») ; chaque lecture filtre par la société, et aucun écran d'un établissement ne lit l'abonnement ni la place utilisée ;",
        "La page « Abonnement » lit la place ; un établissement ne la lit jamais.",
    ),
    (
        "abonnements.md", 74,
        "ni une baisse de formule ne bloque jamais :",
        "ni une baisse de formule, ni une place des documents pleine ne bloque jamais :",
        "La place pleine ne refuse que les dépôts qui comptent ; tout le reste de la liste continue.",
    ),
    (
        "isolation-et-lectures.md", 79,
        "page « Abonnement » et factures de PILIQI) : voir `abonnements.md`",
        "page « Abonnement » et factures de PILIQI, place des documents et sa vérification de chaque nuit) : voir `abonnements.md`",
        "La vérification de chaque nuit et la somme de l'éditeur lisent hors de la portée courante.",
    ),
    (
        "tableau-de-bord.md", 59,
        "(seuils des factures : « À 80 % du nombre de factures du mois » ;",
        "(seuils des factures : « À 80 % du nombre de factures du mois » ; seuils de la place des documents : « Alertes de la place » ;",
        "Les alertes de la place entrent dans l'« À faire » de l'abonnement, liste fermée.",
    ),
    (
        "administration-de-l-editeur.md", 69,
        "et les sociétés, cabinets, établissements (par territoire et par activité) et comptes sur l'index de leur état ;",
        "et les sociétés, cabinets, établissements (par territoire et par activité) et comptes sur l'index de leur état, et, par une fonction de la base, la place utilisée par toutes les sociétés, additionnée ;",
        "L'éditeur paie le stockage objet : il voit le total, jamais une société.",
    ),
    (
        "vitesse-et-tables-de-totaux.md", 96,
        "et comptent sociétés, établissements et comptes sur l'index de leur état.",
        "et comptent sociétés, établissements et comptes sur l'index de leur état ; la place de toutes les sociétés s'additionne sur `place_documents`, par une fonction de la base.",
        "Les statistiques de l'éditeur lisent la somme de la place : la ligne qui dit ce qu'elles lisent la nomme.",
    ),
    (
        "administration-de-l-editeur.md", 97,
        "jamais le nombre de factures d'un mois ni un montant ;",
        "jamais le nombre de factures d'un mois, la place utilisée par ses documents ni un montant ;",
        "La fiche d'une société ne dit rien de son activité hors d'une ouverture.",
    ),
]

# CLAUDE.md : une ligne du tableau, changée en place.
EN_PLACE_CLAUDE = [
    (
        "CLAUDE.md", 85,
        "| E-mails, journal d'audit, téléchargement des documents par période, fichiers reçus |",
        "| E-mails, journal d'audit, téléchargement des documents par période, fichiers reçus et place des documents déposés |",
        "Le sommaire nomme la place, pour que son fichier se lise avant le lot qui la code.",
    ),
]

# ---------------------------------------------------------------------------
# Lignes ajoutées à la fin
# ---------------------------------------------------------------------------
FIN = {
    "emails-audit-fichiers.md": [
        (
            "- Place des documents déposés : le forfait comprend une place pour les fichiers que la société dépose (voir « Abonnements · formules », « Place comprise »), sans limite avec la fonction « Stockage » ; une seule place pour toute la société et tous ses établissements, mise à jour à chaque dépôt, qui se compare à la place comprise avant de s'enregistrer.",
            "Règle d'entrée : ce que mesure la place, d'où elle vient, quand elle se compare.",
        ),
        (
            "  - Comptent, seuls : la pièce, les pages ajoutées et les documents joints d'un achat ou d'un avoir fournisseur, « Joindre la facture » compris ; la pièce d'une charge, d'une note de frais ou d'un avoir sur une charge ; le fichier joint à une écriture ; les documents d'une fiche de fournisseur ; les dépôts et les pièces jointes des échanges gardés par la société (dépôts, réponses aux questions sur ses pièces, échanges de l'expert-comptable déclaré) (décision de Claude, option recommandée).",
            "Liste fermée, reprise des quatre lignes de la case « Stockage » ; le fichier joint à une écriture y entre pour qu'une pièce d'achat ne passe pas hors place par une écriture.",
        ),
        (
            "  - Ne comptent jamais, et ne se refusent donc jamais faute de place : les documents faits par PILIQI et leurs copies (PDF, copie nettoyée d'une photo, JPEG d'un HEIC, PDF des photos d'une facture papier, état d'un trajet) ; les factures électroniques reçues et les fichiers de la plateforme, même devenus la pièce d'une charge, et les factures de PILIQI ; les fichiers prêts à télécharger (documents par période, exports, export complet du départ) ; les fichiers d'import et les relevés bancaires ; les pièces de la vérification de la société ; tout autre fichier reçu, que demande la loi ou un geste qui ne se bloque jamais (livre de police, casse et don, assurance, chantiers, devis et rétractation, carte grise, logo, déclarations et accusés, paie, décisions des associés) (décision de Claude, option recommandée).",
            "Tout ce qui n'est pas dans la liste fermée est hors place : aucune obligation légale ni aucun flux jamais bloqué ne dépend de la place.",
        ),
        (
            "  - Chaque fichier reçu porte sur sa ligne, dès sa réception et sans jamais changer, sa taille en octets (`bigint`), celle de l'original gardé octet pour octet, mesurée par le serveur, jamais lue dans ce qu'annonce le navigateur, et s'il compte, d'après le geste qui l'a reçu, jamais d'après la table où il est rangé ; il compte une seule fois, à sa réception, sa reprise dans une charge, un achat ou une écriture ne comptant pas de nouveau ; retiré ou remplacé, il reste gardé dix ans et reste compté (décision de Claude, option recommandée).",
            "Mesure : la taille de l'original, sur sa ligne ; les copies faites par PILIQI ne comptent pas.",
        ),
        (
            "  - Le contrôle se fait dans la transaction qui enregistre l'envoi, avant les contrôles de ses fichiers : la ligne de la société dans `place_documents` (voir « Vitesse et tables de totaux ») se verrouille en dernier, puis la place utilisée plus la taille de tous les fichiers de l'envoi qui comptent se compare à la place comprise, « Stockage » et la place comprise lus en vigueur ce jour-là dans cette transaction ; sans « Stockage », si elle la dépasse, tout l'envoi se refuse et rien ne s'écrit, hors la ligne du journal d'audit du refus et le seuil de la place pleine, que note la fonction de la base ; sinon ses fichiers s'enregistrent en contrôle et leur taille s'ajoute, une place égale à la place comprise passant ; aucun verrou ne se tient pendant l'écriture dans le stockage objet ni pendant l'antivirus, un envoi refusé effaçant aussitôt ses objets déjà écrits ; l'envoi porte son jeton et ne compte jamais deux fois (voir « Demandes répétées ») (refus de tout l'envoi : décision de Claude, option recommandée).",
            "Comparaison et ajout dans la même transaction, sous le verrou de la ligne de la société : deux envois simultanés ne dépassent jamais la place ; un envoi de dix fichiers est accepté ou refusé en entier.",
        ),
        (
            "  - La place ne baisse que dans la transaction qui efface un fichier compté : refusé par ses contrôles ou sans réponse de l'antivirus, d'une charge supprimée avant sa validation ou d'un brouillon d'achat ou d'avoir supprimé, d'un exercice effacé au bout des dix ans, ou au départ ; un fichier accepté qui rejoint sa pièce ne la change pas (décision de Claude, option recommandée).",
            "Seuls les effacements de la liste fermée rendent de la place.",
        ),
        (
            "  - Refus faute de place (décision de Claude, option recommandée) : le navigateur ne contrôle jamais la place et la page n'en porte aucun chiffre ; dans le panneau d'un établissement, sans aucun chiffre pour personne, « Ces fichiers n'ont pas été enregistrés : la place des documents déposés est pleine. Rien ne s'efface. », avec « Prendre « Stockage » » pour le propriétaire, le message des seuils des factures pour l'administrateur qui a accès à tous les établissements (voir « Abonnements · formules », « À 80 % du nombre de factures »), et « Demandez au propriétaire. » pour tout autre compte ; dans l'espace de la société, le propriétaire et cet administrateur lisent en plus « Il reste [x] Mo ; cet envoi pèse [y] Mo. » ; au cabinet lié et à l'expert-comptable déclaré qui déposent chez leur client, « Ces fichiers n'ont pas été enregistrés : [société] ne reçoit plus de document déposé pour le moment. », sans rien dire de son abonnement ; pour un seul fichier, « Ce fichier n'a pas été enregistré : … ».",
            "Messages exacts selon l'écran puis le compte : aucun chiffre dans un établissement, même pour le propriétaire ; les chiffres seulement dans l'espace de la société.",
        ),
        (
            "  - Sans sa pièce refusée, un achat ou un avoir fournisseur se valide quand même, « pièce du fournisseur manquante » (voir « Achats et stock »), la TVA d'un achat « Facture à recevoir » attend sa facture, et une charge reste à valider, sans TVA déduite (voir « Charges et TVA ») ; une facture reçue par la plateforme, jamais refusée, sert de pièce.",
            "Ce que devient l'achat ou la charge sans sa pièce, d'après les règles déjà écrites.",
        ),
    ],
    "abonnements-formules.md": [
        (
            "- Place comprise : le forfait comprend 1 Go de place pour les documents déposés (ce qui compte : voir « E-mails, journal d'audit, téléchargements, fichiers reçus », « Place des documents déposés »), une seule pour toute la société et tous ses établissements ; elle se lit dans la table datée des prix de l'abonnement (`place_comprise_octets`), jamais écrite dans le code ; 1 Go vaut 1 073 741 824 octets et 1 Mo 1 048 576 octets, comme les 10 Mo d'un fichier (octets : décision de Claude, option recommandée).",
            "1 Go compris (décision de l'éditeur), valeur datée du tarif, en unités binaires comme le code des 10 Mo.",
        ),
        (
            "- « Stockage » : une fonction de l'abonnement, une seule pour toute la société, 5 € HT par mois, qui ôte la limite de la place : pièces en PDF ou en photo, dix fichiers au plus par pièce, 10 Mo au plus par fichier, sans limite de place, gardées dix ans ; le propriétaire seul la prend ou la retire, avec les gardes de « Changer la formule, les options » (ci-dessus) ; elle se paie comme toute fonction de l'abonnement, en ligne datée de la société ; prise, elle vaut le jour même, un envoi refusé avant se refaisant ; retirée, elle finit le dernier jour du mois, au calendrier du siège, à l'année à la fin de l'année payée, le retrait s'annulant jusque-là ; avec ou sans elle, la place utilisée se tient à jour à chaque dépôt (prix, prise le jour même, retrait au mois suivant et année payée : décision de Claude, option recommandée).",
            "La case « Stockage » de la carte ; prise tout de suite, retirée au mois suivant (option a de Claude sur la page de la carte), par le propriétaire seul ; le total se tient même quand elle est prise.",
        ),
        (
            "- Alertes de la place, sans « Stockage » (décision de Claude, option recommandée) : à 80 % de la place comprise (place utilisée × 10 ≥ place comprise × 8, en nombres entiers : 858 993 460 octets pour 1 Go) et au premier envoi refusé faute de place, une seule fois par seuil, l'« À faire » de l'espace de la société, la cloche, un bandeau de la page « Abonnement » et un e-mail le disent au propriétaire, avec « Prendre « Stockage » », et à l'administrateur qui a accès à tous les établissements, sans bouton, avec le message des seuils des factures (ci-dessus, « À 80 % du nombre de factures du mois »), à eux seuls, sans nommer d'établissement : « Vos documents déposés occupent [819,2 Mo] sur [1 Go] compris. Au-delà, les nouveaux dépôts seront refusés ; rien ne s'efface. », puis « La place de vos documents déposés est pleine : un envoi a été refusé. Rien ne s'efface ; les documents faits par PILIQI et les factures électroniques reçues continuent sans limite. » ; un seuil se réarme quand la place repasse sous 80 % ou quand « Stockage » est pris ; l'entrée de l'« À faire » s'arrête quand son fait cesse.",
            "Seuils, destinataires, canaux, une alerte par seuil, réarmement ; jamais dans un établissement.",
        ),
        (
            "- Page « Abonnement », section « Place des documents déposés » (décision de Claude, option recommandée) : une barre et « [614,4 Mo] utilisés sur [1 Go] compris », ou, avec « Stockage », « [1,4 Go] utilisés · sans limite avec « Stockage » », sans barre ; en Mo sous 1 Go, en Go au-delà, à une décimale, arrondi au dixième du dessous, « moins de 0,1 Mo » plutôt que zéro ; la barre change de couleur à 80 % et pleine ; dessous, « Ne comptent pas : les documents faits par PILIQI et les factures électroniques reçues. » ; elle lit la seule ligne de sa société dans `place_documents`, la place comprise en vigueur et « Stockage » ; aucun écran d'un établissement ne montre la place, ni chiffre, ni barre, ni alerte, seulement le refus d'un envoi ; chaque écran attend son image acceptée (voir « Écrans »).",
            "Où se lit la place : la page « Abonnement » seule, pour les deux comptes qui la voient.",
        ),
        (
            "- Retirer « Stockage » quand la place utilisée dépasse la place comprise (décision de Claude, option recommandée) : rien ne s'efface, et dès la fin de « Stockage » chaque envoi qui compte se refuse tant que la place utilisée plus l'envoi dépasse la place comprise ; les documents se gardant dix ans, elle ne baisse que par les effacements de la liste fermée (voir « Conservation et effacements ») et, en pratique, les dépôts restent refusés ; la confirmation du retrait le dit : « Vos documents déposés occupent [1,4 Go], plus que le [1 Go] compris. Sans « Stockage », rien ne s'efface, mais aucun nouveau document ne se déposera à partir du JJ/MM/AAAA : vos documents se gardent dix ans, et la place utilisée ne redescendra presque jamais sous [1 Go]. » ; à la fin de « Stockage », l'alerte de la place pleine part aussitôt, avec « « Stockage » a pris fin : vos documents déposés occupent [1,4 Go], plus que le [1 Go] compris ; les nouveaux dépôts sont refusés. Rien ne s'efface. ».",
            "Retrait au-dessus de 1 Go : rien d'effacé, dépôts refusés, et la personne le sait avant de confirmer.",
        ),
        (
            "- La place suit la société (décision de Claude, option recommandée) : les fichiers d'un établissement fermé, cédé ou passé à la cession restent à la société et restent comptés, rien ne passant à l'acquéreur ; une société suspendue ou résiliée, en lecture seule, ne dépose plus rien et reçoit toujours ses factures électroniques ; une baisse ou un retrait n'efface jamais rien (ci-dessus, « Baisser n'efface rien ») ; « Effacer maintenant » efface la ligne de la place avec la société, « Garder jusqu'aux délais légaux » la garde.",
            "Suspension, résiliation, fermeture, cession et départ.",
        ),
        (
            "- Cabinet d'expertise comptable, dont l'abonnement est à part (décision de Claude, option recommandée) : sa place se compte de même, sur sa ligne de `place_documents`, avec en plus les pièces jointes de ses échanges et les fichiers que son équipe dépose dans ses dossiers ; tant que son abonnement ne fixe pas sa place comprise, aucun de ses envois ne se refuse faute de place et aucune alerte ne part, sa page d'abonnement disant « [x] utilisés », sans barre ; ce que son équipe dépose chez un client se range chez le client et compte dans la place du client (voir « E-mails, journal d'audit, téléchargements, fichiers reçus », « Refus faute de place »).",
            "Seulement ce qui vaut pour le cabinet, sans préjuger de son prix ni de sa place comprise.",
        ),
        (
            "- Tests de la place des documents (décision de Claude, option recommandée) : un envoi permis et un refusé de chaque sorte qui compte, et un envoi de chaque sorte qui ne compte jamais, accepté à place pleine (facture électronique reçue, import en charge, livre de police, assurance) ; place après l'envoi à la place comprise moins un octet, égale et plus un octet ; un envoi de dix fichiers qui dépasse, refusé en entier, sans ligne ni objet gardé ; deux envois simultanés de deux établissements qui ne tiennent pas ensemble, un seul accepté (groupe `concurrence`) ; un fichier refusé par ses contrôles ou sans réponse qui rend sa place, un fichier accepté qui ne la change pas, un fichier retiré qui reste compté, une charge ou un brouillon supprimé qui la rend ; un jeton rejoué qui ne compte pas deux fois ; « Stockage » pris (envoi au-delà accepté le jour même), retiré au-dessus de la place comprise (envoi refusé dès sa fin, rien d'effacé) et retrait annulé ; chaque seuil une seule fois, réarmé sous 80 % ; chaque message selon l'écran et le compte, aucun chiffre dans un établissement, propriétaire compris, les chiffres dans l'espace de la société pour le propriétaire et l'administrateur de tous les établissements seuls ; le seuil noté même quand l'envoi est refusé, et un fichier effacé sur une place déjà à zéro qui s'efface quand même ; la place d'une société jamais lue ni changée depuis une autre ou par l'uuid d'une autre, la fonction de la base ne rendant que oui ou non dans un établissement ; la ligne née avec la société ; la vérification de chaque nuit qui corrige un écart sous verrou ; en navigateur, chaque geste : envoi refusé et son message, « Prendre « Stockage » », la barre, la confirmation du retrait et son annulation, l'alerte de l'« À faire ».",
            "Liste des cas à tester, protocole de rigueur n° 3.",
        ),
    ],
    "vitesse-et-tables-de-totaux.md": [
        (
            "  - `place_documents` (table de la société, `BelongsToSociete`, une ligne par société, sans établissement ; voir « E-mails, journal d'audit, téléchargements, fichiers reçus », « Place des documents déposés ») (décision de Claude, option recommandée) : la place utilisée en octets (`bigint`, jamais négative, par une contrainte de contrôle) et l'état de ses deux alertes ; la ligne naît dans la fonction qui crée la société et vit autant qu'elle, une ligne absente étant une erreur, jamais un zéro ; deux fonctions de la base, `SECURITY DEFINER`, la tiennent, « Stockage » pris ou non : l'une ajoute un envoi, rend oui ou non et note elle-même, sous le même verrou, le seuil qu'il franchit (80 % ou premier refus), dont l'alerte part après la transaction, dans le contexte de la société ; l'autre retire un fichier effacé sans jamais bloquer l'effacement, une place qui passerait sous zéro s'arrêtant à zéro, l'écart écrit aux journaux du système et repris la nuit ; chacune verrouille en dernier la ligne de la société du contexte (`FOR UPDATE`) et lève une erreur si elle ne touche aucune ligne, avec les politiques du rôle des migrations qu'elle demande (voir « Tables de la base ») ; chaque nuit, une société à la fois, sous le même verrou, la vérification compare la place à la somme des tailles des fichiers qui comptent, gardés ou encore en contrôle, lue sur un index partiel de chaque table de fichiers, corrige l'écart et l'écrit aux journaux du système ; pendant 30 jours, la page « Abonnement » dit « La place utilisée a été recomptée cette nuit depuis vos fichiers : un écart de [taille] a été corrigé. Vos fichiers n'ont pas changé. » ; une correction au-dessus de la place comprise n'efface rien.",
            "La table de la place, ses deux fonctions, son verrou et sa vérification de chaque nuit.",
        ),
    ],
    "abonnements.md": [
        (
            "- La place des documents (voir « Abonnements · formules », « Place comprise ») : dans le panneau d'un établissement, et pour le cabinet lié et l'expert-comptable déclaré chez leur client, la fonction de la base qui ajoute un envoi ne rend que oui ou non, jamais la place utilisée ni la place comprise ; la page « Abonnement » lit la seule ligne de sa société ; la vérification de chaque nuit lit la liste des sociétés par la fonction qui liste ce qu'une tâche traite, puis travaille une société à la fois, dans son contexte ; les statistiques de l'éditeur n'en lisent, par une fonction de la base, qu'une somme de toutes les sociétés (voir « Administration de l'éditeur ») (décision de Claude, option recommandée).",
            "Lectures de la place hors de la portée courante, explicites et limitées.",
        ),
    ],
    "conservation-et-effacements.md": [
        (
            "- Place des documents (décision de Claude, option recommandée) : ni une place pleine, ni le retrait de « Stockage », ni une baisse n'effacent un fichier ; la place ne baisse que par les effacements de la liste fermée ci-dessus, et aucun écran ne propose d'effacer un document pour faire de la place (voir « E-mails, journal d'audit, téléchargements, fichiers reçus », « Place des documents déposés »).",
            "La conservation de dix ans prime sur la place.",
        ),
    ],
}

INTERDITS = ["(décision de l'éditeur)", "22/12", "2026", "Q24", "W20", "historique"]


def lire(chemin):
    with open(chemin, encoding="utf-8") as f:
        return f.read()


def chemin_de(fichier):
    return CLAUDE_MD if fichier == "CLAUDE.md" else os.path.join(REGLES, fichier)


propositions = []
for fichier, ligne, vieux, neuf, raison in EN_PLACE + EN_PLACE_CLAUDE:
    lignes = lire(chemin_de(fichier)).split("\n")
    ancien = lignes[ligne - 1]
    assert ancien.count(vieux) == 1, (fichier, ligne, "fragment absent ou répété")
    nouveau = ancien.replace(vieux, neuf)
    assert "\n" not in nouveau
    propositions.append({"fichier": fichier, "ligne": ligne, "ancien": ancien, "nouveau": nouveau, "raison": raison})
for fichier, ajouts in FIN.items():
    for texte, raison in ajouts:
        assert "\n" not in texte
        propositions.append({"fichier": fichier, "ligne": "fin", "ancien": "", "nouveau": texte, "raison": raison})

# Textes ajoutés : aucune marque interdite, aucune date, aucun historique.
for p in propositions:
    ajoute = p["nouveau"]
    if p["ligne"] != "fin":
        ajoute = ajoute.replace(p["ancien"], "")
        for vieux, neuf in [(e[2], e[3]) for e in EN_PLACE + EN_PLACE_CLAUDE if e[0] == p["fichier"] and e[1] == p["ligne"]]:
            ajoute = neuf
    for mot in INTERDITS:
        assert mot not in ajoute, (p["fichier"], p["ligne"], mot)

# Application sur des copies et contrôles.
copies = os.path.join(ICI, "copies-verifiees")
if os.path.isdir(copies):
    shutil.rmtree(copies)
os.makedirs(copies)
touches = sorted({p["fichier"] for p in propositions})
rapport = []
for fichier in touches:
    texte = lire(chemin_de(fichier))
    assert texte.endswith("\n")
    lignes = texte.split("\n")[:-1]
    avant = len(lignes)
    for p in propositions:
        if p["fichier"] != fichier or p["ligne"] == "fin":
            continue
        assert lignes[p["ligne"] - 1] == p["ancien"]
        lignes[p["ligne"] - 1] = p["nouveau"]
    for p in propositions:
        if p["fichier"] == fichier and p["ligne"] == "fin":
            lignes.append(p["nouveau"])
    resultat = "\n".join(lignes) + "\n"
    with open(os.path.join(copies, fichier), "w", encoding="utf-8") as f:
        f.write(resultat)
    ajoutees = sum(1 for p in propositions if p["fichier"] == fichier and p["ligne"] == "fin")
    assert len(lignes) == avant + ajoutees
    taille = len(resultat)
    if fichier != "CLAUDE.md":
        assert taille < 40000, (fichier, taille)
    rapport.append(f"{fichier} : {len(texte)} -> {taille} caractères ; {avant} -> {len(lignes)} lignes")

titres = {}
for fichier in os.listdir(REGLES):
    if fichier.endswith(".md"):
        chemin = os.path.join(copies, fichier) if os.path.exists(os.path.join(copies, fichier)) else os.path.join(REGLES, fichier)
        contenu = lire(chemin)
        m = re.search(r"^# (.+)$", contenu, re.M)
        if m:
            titres[m.group(1).strip()] = contenu
renvois = 0
for p in propositions:
    texte = p["nouveau"]
    propre = lire(os.path.join(copies, p["fichier"]))
    for titre, libelle in re.findall(r"voir « ([^«»]+) », « ([^«»]+(?:« [^«»]+ »[^«»]*)?) »", texte):
        assert titre in titres, (p["fichier"], titre)
        assert libelle in titres[titre], (p["fichier"], titre, libelle)
        renvois += 1
    for titre in re.findall(r"voir « ([^«»]+) »\)", texte):
        assert titre in titres, (p["fichier"], titre)
        renvois += 1
    for libelle in re.findall(r"ci-(?:dessus|dessous), « ([^«»]+(?:« [^«»]+ »[^«»]*)?) »", texte):
        assert libelle in propre, (p["fichier"], libelle)
        renvois += 1
print(renvois, "renvois vérifiés")

with open(os.path.join(ICI, "propositions.json"), "w", encoding="utf-8") as f:
    json.dump(propositions, f, ensure_ascii=False, indent=1)
    f.write("\n")

print("\n".join(rapport))
print(len(propositions), "propositions")
for p in propositions:
    if p["ligne"] == "fin":
        print(p["fichier"], "fin", len(p["nouveau"]))

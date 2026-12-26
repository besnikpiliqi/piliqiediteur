"""Écrit propositions-finales.md depuis les deux JSON et les copies appliquées par verifier.py (à lancer après lui)."""
import json
import os

ICI = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VERSIONS = [
    ("carte", "propositions-finales-apres-carte.json", "Version recommandée : après les propositions de la carte"),
    ("tete", "propositions-finales.json", "Version de rechange : sur les règles du dépôt, sans la carte"),
]


def chemin(version, etat, nom):
    base = os.path.join(ICI, "essai", version, etat)
    return os.path.join(base, "CLAUDE.md") if nom == "CLAUDE.md" else os.path.join(base, ".claude", "rules", nom)


def taille(version, etat, nom):
    p = chemin(version, etat, nom)
    if not os.path.exists(p):
        return 0, 0
    with open(p, encoding="utf-8") as fh:
        t = fh.read()
    return len(t), t.count("\n")


def bloc(texte):
    return "~~~~text\n" + texte + "\n~~~~"


L = []
L.append("# Place des documents déposés et « Stockage » : propositions finales")
L.append("")
L.append("Texte exact à écrire dans `.claude/rules/` et dans `CLAUDE.md`, en deux versions qui ne se cumulent jamais :")
L.append("")
L.append("- `propositions-finales-apres-carte.json` (recommandée) : ses lignes « ancien » sont celles des règles du dépôt (HEAD 369ce777) après les propositions de la carte (copie figée `final/carte-propositions-regles.json`, sha256 99d7e365…). Elle s'applique après la carte, puisque le passage à la carte est décidé.")
L.append("- `propositions-finales.json` : ses lignes « ancien » sont celles des règles du dépôt sans la carte. Elle ne sert que si la carte ne s'applique pas. Appliquée avant la carte, elle casserait les lignes « ancien » de la carte sur vitesse-et-tables-de-totaux.md 18 et 61, abonnements.md 74, tableau-de-bord.md 59 et administration-de-l-editeur.md 69 et 97.")
L.append("")
L.append("## Ordre d'application")
L.append("")
L.append("1. Les propositions de la carte, telles quelles. Deux de leurs lignes « ancien » ne sont plus celles du dépôt, que le commit 0e2d87f8 (espace du cabinet) a changées depuis : administration-de-l-editeur.md 32 (480 au lieu de 490 factures en plus) et comptabilite.md 15. Ces deux objets de la carte se refont sur le texte du dépôt ; ils ne touchent aucune ligne de cette étude.")
L.append("2. Puis `propositions-finales-apres-carte.json` : d'abord chaque objet en place (la ligne doit valoir exactement « ancien »), puis les objets « fin », dans l'ordre du fichier, avant le dernier retour à la ligne de chaque fichier.")
L.append("3. Le premier objet « fin » de `place-des-documents.md` crée le fichier : en-tête `paths`, titre, présentation, `## Décisions de l'éditeur` et la première règle ; les quatorze suivants s'écrivent dessous.")
L.append("")
L.append("Aucune proposition n'ajoute de saut de ligne dans une ligne en place ; chaque fichier garde ses lignes au même numéro ; chaque fichier de règles reste sous 40 000 caractères (vérifié par `verifier.py`, résultat dans `verification.txt`).")
L.append("")
L.append("## Ce que décident ces règles, en bref")
L.append("")
for x in [
    "Décidé par l'éditeur : 1 Go compris dans le forfait ; « Stockage » ôte la limite, une seule fois pour toute la société ; la place utilisée se met à jour à chaque dépôt et se compare à la place comprise ; les documents faits par PILIQI et les factures électroniques reçues ne comptent jamais ; rien ne s'efface pour faire de la place.",
    "Le calcul que demande l'éditeur : la table `place_documents`, une ligne par société, tient la place utilisée en octets ; avec ou sans « Stockage », chaque dépôt qui compte y ajoute sa taille dans la transaction qui l'enregistre ; sans « Stockage », la place utilisée plus l'envoi se compare d'abord à la place comprise, et l'envoi se refuse s'il la dépasse ; chaque nuit, la place se recompte depuis les fichiers et un écart se corrige.",
    "Place comprise : 1 Go = 1 073 741 824 octets, en unités binaires comme les 10 Mo d'un fichier, lue dans la ligne datée des prix (`place_comprise_octets`), jamais écrite dans le code ; une place comprise plus petite est une hausse.",
    "Ce qui compte : une liste fermée, celle de la case de l'éditeur, sans le fichier joint à une écriture : pièces et documents joints des achats et des avoirs fournisseurs, pièces des charges et des notes de frais, documents d'une fiche de fournisseur, dépôts et pièces jointes que la société met dans les échanges qu'elle garde. Tout le reste ne compte jamais et ne se refuse jamais : obligations légales (livre de police, assurance, paie…), avoir sur une charge validée, « Corriger », autoliquidation, dépôts du cabinet chez son client.",
    "Place pleine sans « Stockage » : tout l'envoi se refuse, rien ne s'efface ; l'achat se valide sans sa pièce, la charge attend la sienne ; le refus se valide en base avec sa ligne d'audit et son seuil, sous le jeton de l'envoi, et l'écran donne un jeton neuf.",
    "Isolation : dans un établissement, aucun chiffre pour personne ; le vendeur ne lit rien sur la place ; les chiffres se lisent dans l'espace de la société, page « Abonnement », pour le propriétaire et l'administrateur qui a accès à tous les établissements ; la somme de l'éditeur est cachée sous 10 sociétés.",
    "Alertes : 80 % et premier refus, une fois par seuil, au propriétaire (« Ajouter « Stockage » ») et à l'administrateur de tous les établissements (sans bouton) ; réévaluées à la fin de « Stockage » et après une correction de la nuit.",
    "Retrait de « Stockage » au-dessus de la place comprise : rien ne s'efface ; les dépôts qui comptent se refusent ; la confirmation le dit dès 80 %.",
]:
    L.append("- " + x)
L.append("")
L.append("## Nombre de propositions et tailles après application")
L.append("")
for v, fichier, titre in VERSIONS:
    with open(os.path.join(ICI, fichier), encoding="utf-8") as fh:
        props = json.load(fh)
    L.append(f"### {titre}")
    L.append("")
    L.append(f"`{fichier}` : {len(props)} objets.")
    L.append("")
    L.append("| Fichier | En place | À la fin | Caractères avant | Caractères après |")
    L.append("|---|---|---|---|---|")
    noms = sorted(set(p["fichier"] for p in props))
    for n in noms:
        ep = sum(1 for p in props if p["fichier"] == n and p["ligne"] != "fin")
        fi = sum(1 for p in props if p["fichier"] == n and p["ligne"] == "fin")
        av = taille(v, "avant", n)[0]
        ap = taille(v, "apres", n)[0]
        L.append(f"| {n} | {ep} | {fi} | {av} | {ap} |")
    L.append("")
for v, fichier, titre in VERSIONS:
    with open(os.path.join(ICI, fichier), encoding="utf-8") as fh:
        props = json.load(fh)
    L.append(f"## {titre} : chaque objet")
    L.append("")
    for i, p in enumerate(props):
        ou = "à la fin" if p["ligne"] == "fin" else f"ligne {p['ligne']}, en place"
        L.append(f"### {i}. {p['fichier']}, {ou}")
        L.append("")
        L.append(f"Raison : {p['raison']}")
        L.append("")
        if p["ligne"] != "fin":
            L.append("Ancien :")
            L.append("")
            L.append(bloc(p["ancien"]))
            L.append("")
        L.append("Nouveau :")
        L.append("")
        L.append(bloc(p["nouveau"]))
        L.append("")
with open(os.path.join(ICI, "propositions-finales.md"), "w", encoding="utf-8") as fh:
    fh.write("\n".join(L))
print("propositions-finales.md", sum(len(x) + 1 for x in L), "caractères")

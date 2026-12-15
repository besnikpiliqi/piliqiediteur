"""Range dans les formules les onze fonctions nouvelles de l'étude des logiciels (QL1 à QL10 et QL16), hors de l'inventaire des 185.
Chaque place ne vaut que si l'éditeur retient l'option a de sa proposition.
Usage : python3 -I classer_propositions.py ../../logiciels/propositions.json classement-propositions.json classement-propositions.md"""
import json
import sys

src, out_json, out_md = sys.argv[1:4]
propositions = {p['n']: p for p in json.load(open(src, encoding='utf-8'))}

TOUTES = "toutes"
HAUTES = "Étendue et Complète"

# n : (classe, formules, raison)
PLACES = {
    1: ("réservable", TOUTES,
        "Chaque facture préparée compte dans la limite : le prix suit déjà l'usage. Réservée, elle laisserait après une descente "
        "des brouillons déjà préparés, qui devraient rester émissibles, car une facture due ne se retient pas (CGI, art. 289, I, 3)."),
    2: ("réservable", TOUTES,
        "Le catalogue ne dépend pas de la formule : une descente changerait la recherche à la caisse des produits déjà regroupés "
        "et la saisie en grille des factures d'achat, dont la réception ne se gêne jamais (`abonnements.md` l. 67). "
        "Sellsy la réserve à ses formules supérieures : option d de QA10."),
    3: ("réservable", HAUTES,
        "Onglet de la page « Trésorerie » (P10-10), qu'il suit. Après une descente, il se cache avec la page, et sa table de totaux continue."),
    4: ("réservable en partie", "le bon de commande : toutes ; « Proposer depuis le stock bas » : " + HAUTES,
        "Une commande déjà faite reste lisible et se reprend dans une facture d'achat après une descente (`abonnements.md` l. 67 : "
        "réception des factures, consultation de tout document). Seules les quantités proposées, lues dans les totaux de ventes, "
        "se réservent ; Square réserve de même ses commandes automatiques à sa formule supérieure."),
    5: ("règle", TOUTES,
        "Aucune règle ne fige le PDF d'une facture à son émission ; seul le PDF envoyé se garde (`emails-audit-fichiers.md` l. 23). "
        "Un logo réservé changerait donc, après une descente, une facture émise, qui ne change plus jamais (`documents-de-vente.md` l. 16)."),
    6: ("réservable", TOUTES,
        "Le calcul suit le cumul des kilomètres de l'année : une descente en cours d'année le couperait et fausserait les trajets "
        "suivants, alors qu'un montant enregistré ne se recalcule pas."),
    7: ("réservable", TOUTES,
        "Une simple impression d'un document existant, sans donnée gardée : la réserver fâcherait sans rien rapporter."),
    8: ("réservable", HAUTES,
        "Ni `abonnements.md` l. 67 ni `societe-et-etablissements.md` l. 117 ne la protègent. Une descente ne perd rien : aucun point, "
        "aucun champ sur la fiche, les remises faites restent sur leurs documents ; la caisse cesse seulement de la proposer. "
        "Elle donne aux boutiques qui vendent au ticket une raison de monter ; Lightspeed Restaurant ajoute la fidélité d'une formule à l'autre."),
    9: ("pour tous", "pour tous, même sans compte",
        "Pages publiques, sans donnée de société : l'aide est pour tous (demande de Claude, 14/12/2026)."),
    10: ("pour tous", TOUTES,
         "Joindre l'éditeur est pour tous, comme l'aide (demande de Claude, 14/12/2026) ; l'assistance est à la demande du propriétaire "
         "(`administration-de-l-editeur.md` l. 39)."),
    16: ("règle", TOUTES,
         "Une date sur la fiche du devis, née de la première visite de son lien (`devis.md` l. 39) : elle suit le devis par lien (P07-01), "
         "qui reste dans chaque formule."),
}

ATTENDUES = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 16}
if set(PLACES) != ATTENDUES:
    sys.exit("ERREUR : les places ne couvrent pas exactement QL1 à QL10 et QL16")
for n in PLACES:
    if n not in propositions:
        sys.exit(f"ERREUR : QL{n} n'est pas dans {src}")

sortie = []
for n in sorted(PLACES):
    classe, formules, raison = PLACES[n]
    sortie.append({'n': f"QL{n}", 'fonction': propositions[n]['titre'], 'classe': classe, 'formules': formules,
                   'condition': f"si l'éditeur retient QL{n} : a", 'raison': raison})
json.dump(sortie, open(out_json, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

hautes = [s for s in sortie if HAUTES in s['formules']]
with open(out_md, 'w', encoding='utf-8') as m:
    m.write(f"Fonctions proposées : {len(sortie)}. Dans l'Étendue et la Complète seulement, si l'éditeur les retient : "
            + ', '.join(f"{s['n']} ({s['fonction']}{', en partie' if s['formules'] != HAUTES else ''})" for s in hautes)
            + ". Toutes les autres sont dans chaque formule.\n\n")
    m.write("| N° | Fonction | Classe | Formules | Condition | Pourquoi |\n|---|---|---|---|---|---|\n")
    for s in sortie:
        m.write(f"| {s['n']} | {s['fonction']} | {s['classe']} | {s['formules']} | {s['condition']} | {s['raison']} |\n")
print(len(sortie), 'fonctions proposées rangées ; Étendue et Complète :', [s['n'] for s in hautes])

import json, sys

D = "/tmp/claude-0/s/776445562285/scratchpad/tri-code/"
T = json.load(open(D + "tri.json", encoding="utf-8"))
debut, fin = sys.argv[1], sys.argv[2]

noms = {"A": "A (décidé)", "B": "B (décidé en partie)", "C": "C (rien ne décide)",
        "exclu": "exclu", "ouverte": "question ouverte"}
L = []
L.append("# Tri des écrans qui manquent pour le code")
L.append("")
L.append("Début : %s · fin : %s (`date -u`)." % (debut, fin))
L.append("")
L.append("Règles lues : `.claude/rules/*.md` au commit 03499939 (lu par `git show`). Chaque citation de `tri.json` est contrôlée par `gen.py` : le texte cité se trouve mot pour mot à la ligne donnée, au commit 03499939 comme dans les règles actuelles du dépôt. Chaque page d'exemple existe et porte le libellé de son bouton ; une page corrigée à part (`images-module-1d/`, puis `images-module-1c/`) remplace l'originale.")
L.append("")
L.append("## Nombre d'écrans par classe")
L.append("")
L.append("| Classe | Écrans |")
L.append("|---|---|")
for c in ["A", "B", "C", "exclu", "ouverte"]:
    L.append("| %s | %d |" % (noms[c], sum(1 for t in T if t["classe"] == c)))
L.append("| Total | %d |" % len(T))
L.append("")
L.append("« Boutons » : somme des boutons comptés dans les rapports des parties citées ; une partie qui ne donne pas de nombre n'y compte pas.")
L.append("")
L.append("## Les écrans")
L.append("")
L.append("| Id | Écran | Parties | Boutons | Classe | Question |")
L.append("|---|---|---|---|---|---|")
for t in T:
    L.append("| %s | %s | %s | %d | %s | %s |" % (
        t["id"], t["ecran"], ", ".join(t["parties"]), t["boutons"], t["classe"],
        t["question"]["id"] if t["question"] else "—"))
L.append("")
L.append("## Questions à l'éditeur (option a recommandée)")
L.append("")
def num(t):
    return int(t["question"]["id"].split("-")[1])
for t in sorted([t for t in T if t["question"]], key=num):
    q = t["question"]
    x = t["texte_de_regle_option_a"]
    L.append("- **%s · %s** (%s, %s). Option a : %s Option b : %s Texte prêt : `%s`, ligne %d." % (
        q["id"], q["titre"], t["id"], t["classe"], q["options"][0]["texte"], q["options"][1]["texte"],
        x["fichier"], x["ligne_remplacee"]))
L.append("")
L.append("Questions déjà ouvertes, non tranchées : Q17.7 (T30, arrêté des comptes) et Q18.2 (T31, DSN télétransmise par PILIQI).")
L.append("")
L.append("## À savoir")
L.append("")
L.append("- Q17.7 : la consigne ne nommait que Q18.2 comme ouverte. La page `images-module-17/Q17.7-arreter-les-comptes-option-a` dit elle-même « Question ouverte : ne s'applique pas », et l'étude `etudes/partie-17.md` (l. 77) la garde ouverte : classée « ouverte », sans options ; la règle en vigueur (`comptabilite-cloture-banque-et-tresorerie.md` l. 15) s'applique d'ici là.")
L.append("- T23 et N11.9 : la note de la page des travaux d'inventaire dit « hors l'écriture du stock, s'extourne d'elle-même ». Aucune règle ne fait extourner d'elles-mêmes les écritures d'inventaire, et des dotations aux amortissements ne s'extournent pas : à corriger sur la page ou à soumettre, ce n'est pas un écran manquant.")
L.append("- T42 (point à part) : les règles tranchent (`activites-et-limites.md` l. 19 à 21 et 43). C3 et A-modification-decocher-revente montrent Lyon avec deux jeux de données différents : la contradiction est dans les données fictives de la maquette.")
L.append("- La plupart des écrans que les rapports marquaient « pour le code » sont décidés par une règle (%d en classe A). Le rapport" % sum(1 for t in T if t["classe"] == "A") + " de la partie 5 n'avait pas vu `achats-et-stock.md` l. 83 (colonnes et formats de l'état du stock) ni `emails-audit-fichiers.md` l. 77 à 79 (exports des listes) ; ceux des parties 1c, 23, 24 et 25 citaient `catalogue.md` l. 105, qui vise l'enregistrement d'un compte bancaire et non « Vérifié ».")
L.append("- T08 : la page dit « Exporter le journal (CSV) » ; la règle donne CSV et XLSX.")
L.append("- T35 : le texte proposé par défaut d'un e-mail d'envoi n'est fixé par aucune règle ; l'écran montre le texte gardé avec l'envoi.")
L.append("- Taille des fichiers de règles après tous les textes de l'option a, en caractères (UTF-8), depuis le commit 03499939 : tous restent sous 40 000 ; le plus gros, `charges-et-tva.md`, passe de 37 173 à 37 600, `cabinets.md` de 36 722 à 37 223. Attention : `wc -m` sans réglage UTF-8 (locale C) compte des octets ; `comptabilite.md` fait 39 020 caractères, et aucun texte ne le vise.")
L.append("- T15 : « Justificatifs » est bien une entrée du menu (bouton `ni`, comme « Banque »), pas un intitulé de groupe. T09 : la carte de `E9.8-a-faire-de-la-societe` dit « K. Benali a été nommé responsable de Paris 11e · Oberkampf par L. Fontaine », comme la règle.")
L.append("- T19 : classé B (QW15-15) parce qu'aucune règle ne dit quelles opérations se proposent, alors que T18 a sa liste (brouillards « Pièce à indiquer »).")
L.append("- T35 : sur E23.1, le « Reçu de paiement » part à l'adresse du client ; s'il partait de lui-même après un paiement par Stripe, la page contredirait `integrations-et-paiement-en-ligne.md` l. 50 (« Les e-mails de ce fichier vont à des comptes de la société, jamais aux clients ») ; envoyé par un membre, `emails-audit-fichiers.md` l. 25 le couvre.")
L.append("- Le dépôt a bougé pendant le tri : le commit 921ef351 (« Règles : écrans qui manquent pour le code (QW15-1 à QW15-14) ») a déjà écrit dans les règles les textes de la première version de `tri.json`. Sont identiques : QW15-1 à QW15-4, QW15-7 à QW15-11 et QW15-14. Diffèrent : QW15-5 (« qu'il lit » réécrit sans pronom), QW15-12 (« Chacun » devenu « Chaque membre »), QW15-6 et QW15-13 (réécrits dans le commit, autrement que dans `tri.json`), et QW15-15 est nouvelle (cible `comptabilite-cloture-banque-et-tresorerie.md` l. 36). Les citations de `tri.json` se lisent toujours aux mêmes lignes.")
L.append("")
L.append("## Ce qui n'a pas pu être vérifié")
L.append("")
L.append("- Les nombres de boutons viennent des rapports ; ceux de la partie 1 (SIRET, principal), de la partie 5 et de la partie 10 (nomination, démonstration) et de Q18.2 n'y sont pas donnés.")
L.append("- Les pages d'exemple existent et portent le libellé du bouton, mais leur texte n'a été lu en entier que pour quelques-unes (C3, A-modification-decocher-revente, N11.9, N26.2, R15.1 en partie 20, E23.1, E9.8, N16.1).")
L.append("- T01, T41 : le droit du propriétaire se déduit de son droit de gérer tout compte et tout établissement ; aucune ligne ne le redit pour l'établissement principal.")
L.append("- Aucun test lancé, aucun site consulté, rien d'écrit hors de `tri-code/`.")
L.append("")
open(D + "tri.md", "w", encoding="utf-8").write("\n".join(L))
print("ok", len(L))

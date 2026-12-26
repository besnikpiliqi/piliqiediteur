"""Applique la critique aux sources du passage à la carte (données, rédacteurs, relevés, questions).
Chaque remplacement doit trouver son texte exactement une fois, sinon rien n'est écrit.
Lancer une seule fois, sur les sources sauvegardées dans outils/critique/avant/ :
    python3 -I appliquer.py
Puis : calcul_carte.py, construire.py, rediger_md.py, rediger_consignes.py, outils/verifier.py."""
import json
import os
import re
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
CARTE = os.path.dirname(os.path.dirname(ICI))
TP = os.path.join(CARTE, "travail-propositions")

# Une seule phrase pour la place utilisée, la même partout (critique, défaut 11).
PLACE = ("une ligne par société dans `place_documents` (`BelongsToSociete`), mise à jour dans la transaction "
         "de chaque dépôt compté et de chaque effacement qui retire un fichier compté")

fichiers = {}
erreurs = []


def lire(chemin):
    if chemin not in fichiers:
        with open(chemin, encoding="utf-8") as fh:
            fichiers[chemin] = fh.read()
    return fichiers[chemin]


def rep(chemin, ancien, nouveau, fois=1):
    t = lire(chemin)
    n = t.count(ancien)
    if n != fois:
        erreurs.append(f"{os.path.basename(chemin)} : trouvé {n} fois au lieu de {fois} : {ancien[:100]!r}")
        return
    fichiers[chemin] = t.replace(ancien, nouveau)


def ligne(chemin, debut, nouveau):
    """Remplace la seule ligne qui commence par `debut` (le nombre de lignes ne change pas)."""
    t = lire(chemin).split("\n")
    k = [i for i, l in enumerate(t) if l.startswith(debut)]
    if len(k) != 1:
        erreurs.append(f"{os.path.basename(chemin)} : {len(k)} lignes commencent par {debut[:80]!r}")
        return
    t[k[0]] = nouveau(t[k[0]]) if callable(nouveau) else nouveau
    fichiers[chemin] = "\n".join(t)


DA = os.path.join(TP, "donnees_abonnements.py")
DO = os.path.join(TP, "donnees_autres.py")
RM = os.path.join(TP, "rediger_md.py")
RC = os.path.join(TP, "rediger_consignes.py")
CC = os.path.join(TP, "calcul_carte.py")
QU = os.path.join(CARTE, "questions.md")
RRM = os.path.join(CARTE, "releve-regles.md")
RRJ = os.path.join(CARTE, "releve-regles.json")
REM = os.path.join(CARTE, "releve-ecrans.md")
REJ = os.path.join(CARTE, "releve-ecrans.json")
DE = os.path.join(CARTE, "decision-editeur.md")

# =============================================================== 1. Plafond (défaut 1)
rep(DA, "; quand la somme de ces lignes dépasse le montant plafonné, une ligne « Plafond de 79 € HT par mois » l'y ramène, en négatif ;",
    "; une ligne « Plafond de 79 € HT par mois » n'existe que si, au moins un jour compté, le forfait et les fonctions de ce jour "
    "dépassent 79 € : elle ramène alors la somme de ces lignes au montant plafonné, en négatif, quand cette somme le dépasse ; "
    "sinon, le total est la somme des lignes arrondies, sans ligne du plafond ;")
rep(DA, "calcul d'un mois incomplet et d'un ajout en cours de mois (question Q6).",
    "calcul d'un mois incomplet et d'un ajout en cours de mois (question Q6) ; la ligne du plafond n'existe que si un jour dépasse "
    "79 €, pour qu'aucun arrondi ne fasse une fausse ligne d'un centime.")
rep(CC, """    total_jours = 0
    for j in range(1, js + 1):
        p = FORFAIT + sum(FONCTIONS[f] for f in fonctions) + sum(FONCTIONS[f] for f, d in ajouts if j >= d)
        total_jours += min(p, PLAFOND)
    plafonne = arrondi(Decimal(total_jours) / jours_mois)
    if somme > plafonne:""",
    """    total_jours = 0
    depasse = False
    for j in range(1, js + 1):
        p = FORFAIT + sum(FONCTIONS[f] for f in fonctions) + sum(FONCTIONS[f] for f, d in ajouts if j >= d)
        depasse = depasse or p > PLAFOND
        total_jours += min(p, PLAFOND)
    plafonne = arrondi(Decimal(total_jours) / jours_mois)
    # la ligne du plafond n'existe que si au moins un jour compté dépasse 79 € (sinon : somme des lignes arrondies)
    if depasse and somme > plafonne:""")

# =============================================================== 5. Troc Multimédia (défaut 5) : même règle que Maison Ferrand
rep(CC, "# SAS Maison Ferrand : 199,70 € TTC",
    "# SARL Troc Multimédia : la Complète et 1 compte en plus (4 comptes en plus du propriétaire), partie le 15/11/2027 ;\n"
    "# à la carte : les neuf fonctions (plafond atteint) et 3 comptes en plus, du 01 au 15/11/2027 (E24.10)\n"
    "cas.append(mois(\"Troc Multimédia · facture du 01 au 15/11/2027 (E24.10)\", 30, fonctions=TOUTES, comptes_en_plus=3, jours_societe=15))\n"
    "# SAS Maison Ferrand : 199,70 € TTC")

# =============================================================== 10 et 11. Tables et place (défauts 10, 11)
rep(DA, "les prix du forfait, des options et la place comprise vivent, datés, dans `tarifs_abonnement`, ceux des fonctions dans `tarifs_fonctions`, tables de l'éditeur ;",
    "`tarifs_abonnement`, table du site écrite par l'éditeur, tient, datés, le prix du forfait et ce qu'il comprend (1 établissement, "
    "1 compte en plus du propriétaire, 20 factures par mois, la place comprise), le plafond de 79 €, la remise de 15 % à l'année, "
    "le prix d'un établissement, d'un compte et d'une facture en plus, et celui d'une facture au-delà ; `tarifs_fonctions`, table du "
    "site, tient le prix daté de chaque fonction ; le forfait propre d'une société vit dans `tarifs_propres`, table de la société "
    "(`BelongsToSociete`) avec sa sécurité au niveau des lignes, écrite par le seul geste à deux de l'éditeur et lue par un filtre "
    "explicite et testé sur sa société (voir « Administration de l'éditeur », « Un forfait propre à une société ») ;")
rep(DA, "tables de la société (`BelongsToSociete`) et la place utilisée dans sa ligne de la société (voir « E-mails, journal d'audit, téléchargements, fichiers reçus », « Place des fichiers déposés ») ;",
    "tables de la société (`BelongsToSociete`) ; la place utilisée est " + PLACE
    + " (voir « E-mails, journal d'audit, téléchargements, fichiers reçus », « Place des fichiers déposés ») ;")
rep(DA, "(tables du relevé `releve-plan-et-tables.md`, § 3.2) ; périodes datées pour la garde, la facture et le prorata.",
    "(tables du relevé `releve-plan-et-tables.md`, § 3.2) ; périodes datées pour la garde, la facture et le prorata ; "
    "`tarifs_abonnement` tient chaque valeur de la carte (decision-editeur.md l. 43), table du site pour que la page publique et "
    "chaque société la lisent ; le forfait propre a sa table de la société (`releve-plan-et-tables.md`, T-07) ; la place utilisée "
    "prend le nom de table de l'étude du stockage (`place_documents`).")
rep(DO, """E.append(("F", f("tables-de-la-base.md"),
 "- Abonnement (chaque case""",
    """E.append(("F", f("tables-de-la-base.md"), "## Tables de l'abonnement",
 "Une section à part, à la fin du fichier, et non sous « Modèles » : aucune ligne ne s'insère au milieu d'un fichier existant, et le fichier n'a pas de section des fiches, qui s'écrivent dans le fichier de chaque partie (ligne 14)."))
E.append(("F", f("tables-de-la-base.md"),
 "- Abonnement (chaque case""")
rep(DO, "le forfait, chaque fonction, chaque option et la place comprise sont des lignes de tables, jamais des valeurs écrites dans le code : `tarifs_abonnement` et `tarifs_fonctions`, tables de l'éditeur, datées, figées et sans suppression, que PILIQI lit seulement ; `reglages_abonnement` et `fonctions_societe`, tables de la société, et la place utilisée, table de la société, chacune avec ses clés composées, ses unicités, son refus des chevauchements, sa sécurité au niveau des lignes et ses tests ;",
    "le forfait et ce qu'il comprend, le plafond, la remise à l'année, chaque fonction, chaque option et la place comprise sont des "
    "lignes de tables, jamais des valeurs écrites dans le code : `tarifs_abonnement` et `tarifs_fonctions`, tables du site (ci-dessus, "
    "« Niveaux »), datées, figées et sans suppression, où seul l'éditeur ajoute un prix daté et que PILIQI lit seulement ; "
    "`tarifs_propres`, le forfait propre d'une société, `reglages_abonnement` et `fonctions_societe`, tables de la société "
    "(`BelongsToSociete`), et la place utilisée, " + PLACE + ", chacune avec ses clés composées, ses unicités, sa sécurité au "
    "niveau des lignes et ses tests, les tables datées avec leur refus des chevauchements ;")
rep(DO, "pour que le logiciel se conduise selon l'abonnement pris.\"))",
    "pour que le logiciel se conduise selon l'abonnement pris ; `tarifs_abonnement` et `tarifs_fonctions` sont du niveau Site "
    "(decision-editeur.md l. 43 et 44) : une table du niveau Éditeur ne se lit que dans l'espace de l'éditeur, et la page publique "
    "comme chaque société lisent ces prix.\"))")

# =============================================================== 16. Place des fichiers déposés (défauts 11, 16)
rep(DO, "les fichiers que la loi fait garder (pièces du livre de police, de la vérification de la société et d'un chantier, attestation d'assurance), ",
    "les pièces du livre de police, les pièces de la vérification de la société, les pièces d'un chantier, l'attestation d'assurance, ")
rep(DO, "la place est de 1 Go (1 000 000 000 octets) pour toute la société",
    "la place est de 1 Go (1 073 741 824 octets) pour toute la société")
rep(DO, "la place utilisée est une ligne de la société (`BelongsToSociete`), tenue avec comme sans « Stockage » :",
    "la place utilisée est " + PLACE + ", avec comme sans « Stockage » :")
rep(DO, "ce qui compte et la place pleine sont des options a de Claude (questions Q2 et Q3).",
    "ce qui compte et la place pleine sont des options a de Claude (questions Q2 et Q3) ; les fichiers qui ne comptent pas sont "
    "nommés un à un ; 1 Go se compte comme les 10 Mo d'un fichier (1 024 × 1 024 × 1 024 octets), comme le recommande l'étude du "
    "stockage (sa question Q5).")

# =============================================================== 12. Espaces en trop (défaut 12)
rep(DA, "réouverture  ;", "réouverture ;")
rep(DA, "« n jours sur N »)  ;", "« n jours sur N ») ;")
rep(DA, "de ses seuls établissements , leur nom", "de ses seuls établissements, leur nom")

# =============================================================== 13. Cabinet sans « Votre comptable » (défaut 13)
rep(DA, " (décision de l'éditeur ; « Votre comptable » : décision de Claude, option recommandée).", " (décision de l'éditeur).")
rep(DA, "rien n'est inventé ; un cabinet ne déclare pas d'expert-comptable (cabinets.md l. 74).",
    "rien n'est inventé ; un cabinet n'a jamais « Votre comptable » : c'est le cabinet corrigé de la page v8 (« jamais de caisse ni "
    "de « Votre comptable » », `W27/consigne-editeur-formules-inutiles.md` l. 24), que l'éditeur a accepté (« oui ») ; un cabinet "
    "ne déclare pas d'expert-comptable (cabinets.md l. 74).")

# =============================================================== 14. Ce qui ne sert pas (défaut 14)
rep(DA, "« TVA en temps réel » en franchise en base sans sortie enregistrée (« En franchise en base, vous ne déclarez pas de TVA. »), ou quand aucun établissement",
    "« TVA en temps réel » en franchise en base sans sortie enregistrée (« En franchise en base, vous ne déclarez pas de TVA. »), "
    "au remboursement forfaitaire agricole ou en activité exonérée de TVA sans autre régime enregistré (« Votre régime ne vous fait "
    "déclarer aucune TVA. »), ou quand aucun établissement")
rep(DA, "la TVA en franchise suit la même idée (question Q11).",
    "la TVA en franchise en base, au remboursement forfaitaire agricole et en activité exonérée suit la même idée, aucune déclaration "
    "n'y étant due (tva-exigible-et-regimes.md l. 64 ; question Q11).")

# =============================================================== 17. Raison de comptabilite.md l. 17 (défaut 17)
rep(DO, "La tenue par le cabinet demande « Comptabilité » (ligne 15), « Votre comptable » et donc « Charges », ajoutée d'elle-même.",
    "La tenue par le cabinet demande « Comptabilité » (ligne 15), et donc « Charges », ajoutée d'elle-même, et « Votre comptable ».")

# =============================================================== 18. Meilleurs produits (défaut 18)
rep(DA, "« Chiffres clés » ajoute les chiffres clés, les graphiques et la marge brute, par établissement ou pour tous",
    "« Chiffres clés » ajoute les chiffres clés, les graphiques, la marge brute et les meilleurs produits, par établissement ou pour tous")
rep(DA, "Fonctions « Chiffres clés », « Trésorerie » et « Stockage » ; place",
    "Fonctions « Chiffres clés » (marge brute et meilleurs produits, comme la page v8), « Trésorerie » et « Stockage » ; place")
rep(RM, "| Étendue : chiffres clés, graphiques, marge | « Chiffres clés » |",
    "| Étendue : chiffres clés, graphiques, marge, meilleurs produits | « Chiffres clés » |")

# =============================================================== 3. declaration-de-tva.md l. 52 (défaut 3)
rep(DO, "\"une société sans cabinet lié qui a « TVA en temps réel », un cabinet d'expertise comptable pour sa propre TVA compris, note\")]",
    "\"une société sans cabinet lié qui a « TVA en temps réel », ainsi qu'un cabinet d'expertise comptable pour sa propre TVA, note\")]")
rep(DO, "\"La CA3 notée suit « TVA en temps réel » ; ce que fait un cabinet pour sa propre TVA attend sa page dédiée (W28).\"",
    "\"La CA3 notée d'une société « Entreprise » suit « TVA en temps réel » ; un cabinet note la CA3 de sa propre TVA comme aujourd'hui, "
    "sans fonction : son abonnement attend sa page dédiée (W28), rien n'en est décidé ici.\"")

# =============================================================== 2. cabinets.md l. 99 à 102 (défaut 2)
RAISON_W28 = ("Abonnement du cabinet, page dédiée (W28) : seuls les mots des quatre formules s'effacent, « selon son abonnement » "
              "renvoyant à cette page sans rien en décider, comme la ligne 101 le dit déjà des notes de frais ; la ligne attend W28.")
rep(DO, "E.append((\"S\", f(\"catalogue.md\"), 83,",
    "E.append((\"S\", f(\"cabinets.md\"), 99, [(\"et aucun choix de formule ou d'option ne montre\", \"et aucun choix de son abonnement ne montre\")],\n \""
    + RAISON_W28 + "\"))\n"
    "E.append((\"S\", f(\"cabinets.md\"), 100, [(\"prélèvement et, dans la Complète, paiement en ligne ;\", \"prélèvement et, selon son abonnement, paiement en ligne ;\")],\n \""
    + RAISON_W28 + "\"))\n"
    "E.append((\"S\", f(\"cabinets.md\"), 101, [(\"paiement en ligne dans la Complète,\", \"paiement en ligne selon son abonnement,\")],\n \""
    + RAISON_W28 + "\"))\n"
    "E.append((\"K\", f(\"cabinets.md\"), 102, \"Abonnement du cabinet, page dédiée (W28) : la ligne ne cite aucune formule et reste "
    "telle quelle ; ce que montre le choix de l'abonnement d'un cabinet attend W28.\"))\n"
    "E.append((\"S\", f(\"catalogue.md\"), 83,")

# =============================================================== rediger_md.py : base, contrôles, W28, rapprochements, cahier
rep(RM, "- Base : le dépôt au commit e1a783f2, où la caisse est de nouveau dans le forfait, comme au commit 78026949 (l'option « Caisse de l'établissement » du commit fd76b5d0 est retirée). Chaque `ancien` est lu dans ce dépôt",
    "- Base : le dépôt au commit 369ce777, lot W28 compris (commits 0e2d87f8 et 369ce777), où la caisse est dans le forfait, comme au "
    "commit 78026949 (l'option « Caisse de l'établissement » du commit fd76b5d0 est retirée par e1a783f2). Chaque `ancien` est lu dans ce dépôt")
rep(RM, "chaque ligne du relevé a sa proposition ou sa raison ; aucune date de décision dans les textes nouveaux.\")",
    "chaque ligne du relevé a sa proposition ou sa raison ; aucune date de décision dans les textes nouveaux. Une seconde vérification, "
    "indépendante, refait ces contrôles sur le JSON seul : `outils/verifier.py`, résultat dans `verification.txt`.\")")
rep(RM, "    \"cabinets.md l. 35 (cabinet actif sans établissement ouvert) et l. 97\",",
    "    \"cabinets.md l. 35 (cabinet actif sans établissement ouvert), l. 97, et l. 99 à 102 (abonnement du cabinet, page dédiée : "
    "les l. 99 à 101 perdent seulement les mots des formules, « selon son abonnement » ; la l. 102 reste telle quelle)\",\n"
    "    \"comptabilite.md l. 15, partie cabinet (tenue de l'exercice d'un cabinet d'expertise comptable, écrite par le lot W28, gardée telle quelle)\",")
rep(RM, "    \"charges-et-tva.md l. 12 et declaration-de-tva.md l. 52 (charges et TVA propres d'un cabinet)\",",
    "    \"charges-et-tva.md l. 12 et declaration-de-tva.md l. 52, partie cabinet (charges et TVA propres d'un cabinet : la CA3 notée "
    "de sa propre TVA reste comme aujourd'hui, sans fonction)\",")
rep(RM, "w(\"- Place des fichiers déposés : l'étude du stockage (`etude-w20/travail/stockage/`, en cours) relève les tables de fichiers, les effacements qui font baisser la place et le contrôle de chaque nuit ; ses propositions finales se rapprochent de la règle « Place des fichiers déposés » (emails-audit-fichiers.md, fin) et des lignes 18 et 61 de vitesse-et-tables-de-totaux.md avant de les appliquer, comme le demande la décision de l'éditeur.\")",
    "w(\"- Place des fichiers déposés : l'étude du stockage (`etude-w20/travail/stockage/propositions-finales-apres-carte.json`) s'applique "
    "après ce fichier et prend pour « ancien » des lignes que la carte écrit. La critique a changé quatre de ces lignes (abonnements-formules.md "
    "l. 24 et l. 55, emails-audit-fichiers.md l. 124, tables-de-la-base.md l. 225, qui devient la l. 226 après le titre « Tables de "
    "l'abonnement ») : ses objets pour ces lignes se refont avant de l'appliquer (liste exacte dans `verification.txt`). La place y porte "
    "déjà le même nom de table, `place_documents`, et le même octet par Go (1 073 741 824).\")")
rep(RM, "leurs fiches s'écrivent au lot du plan, avec `tarifs_abonnement.place_comprise_octets` (1 000 000 000) et la table de la place utilisée par société.\")",
    "leurs fiches s'écrivent au lot du plan, avec `tarifs_abonnement.place_comprise_octets` (1 073 741 824), `tarifs_propres` (forfait "
    "propre, T-07) et `place_documents` (place utilisée, une ligne par société).\")")
rep(RM, "w(\"- administration-de-l-editeur.md l. 32 disait « au plus 490 en plus » contre « au plus 480 » dans la même ligne et la règle : corrigé à 480.\")",
    "w(\"- administration-de-l-editeur.md l. 32 disait « au plus 490 en plus » contre « au plus 480 » dans la même ligne : le lot W28 l'a "
    "corrigé dans le dépôt (commit 0e2d87f8) ; la proposition garde 480.\")")
# renvois QR du relevé des règles vers questions.md (défaut 9)
rep(RM, "for x in meta[\"cahier\"]:\n    nom = x[\"fichier\"].rsplit(\"cahier/\", 1)[-1]\n    ch = x[\"changement\"].replace(\"|\", \"/\").replace(\"\\n\", \" \")",
    "QR = {\"1\": \"tranchée par l'éditeur\", \"2\": \"tranchée par l'éditeur\", \"3\": \"questions.md, Q6\", \"4\": \"questions.md, Q12\",\n"
    "      \"5\": \"questions.md, Q13\", \"6\": \"questions.md, Q18\", \"7\": \"questions.md, Q8\", \"8\": \"questions.md, Q16\",\n"
    "      \"9\": \"questions.md, Q9\", \"10\": \"questions.md, Q10\", \"11\": \"vocabulaire de la règle\", \"12\": \"tranchée par l'éditeur\"}\n"
    "for x in meta[\"cahier\"]:\n    nom = x[\"fichier\"].rsplit(\"cahier/\", 1)[-1]\n    ch = x[\"changement\"].replace(\"|\", \"/\").replace(\"\\n\", \" \")")
rep(RM, "    w(f\"| {nom} | {x['ligne']} | {ch} |\")",
    "    ch = re.sub(r\"QR(\\d+)\", lambda m: \"QR\" + m.group(1) + \" : \" + QR[m.group(1)], ch)\n    w(f\"| {nom} | {x['ligne']} | {ch} |\")")
rep(RM, "w(\"Le cahier n'est pas une règle : aucune de ses lignes ne change par ce fichier.",
    "w(\"Les renvois « QR » sont les questions du relevé des règles (`releve-regles.md`) ; chacun dit où sa question est maintenant : "
    "une question de `questions.md`, une décision de l'éditeur, ou le vocabulaire de la règle.\")\nw(\"\")\n"
    "w(\"Le cahier n'est pas une règle : aucune de ses lignes ne change par ce fichier.")

# =============================================================== 9 et 7. Relevé des règles : message du refus, plan l. 670, QR
for chemin in (RRM, RRJ):
    rep(chemin, "« Cette fonction n'est pas dans votre forfait. »", "« [Fonction] n'est pas dans votre abonnement. »", 4 if chemin == RRM else 3)
    rep(chemin, "« Ajouter « [fonction] » »", "« Ajouter cette fonction »", 2 if chemin == RRM else 1)
    rep(chemin, "« Ajouter « X » »", "« Ajouter cette fonction »")
    rep(chemin, "« Hors de votre forfait »", "« Hors de votre abonnement »", 2 if chemin == RRM else 1)
    rep(chemin, "lignes grisées avec leur raison, fenêtre avant un ajout inutile", "lignes grisées avec leur raison, qui ne se cochent pas")
OU_QR = {
    "1": "Tranchée par l'éditeur : les factures d'acompte ne comptent pas (page v8).",
    "2": "Tranchée par l'éditeur : oui (page v8).",
    "3": "Voir `questions.md`, Q6.",
    "4": "Voir `questions.md`, Q12.",
    "5": "Voir `questions.md`, Q13.",
    "6": "Voir `questions.md`, Q18.",
    "7": "Voir `questions.md`, Q8.",
    "8": "Voir `questions.md`, Q16.",
    "9": "Voir `questions.md`, Q9.",
    "10": "Voir `questions.md`, Q10.",
    "11": "Vocabulaire de la règle : « forfait » est la base à 13 €, le total payé « l'abonnement du mois » (abonnements-formules.md l. 35).",
    "12": "Tranchée par l'éditeur : la caisse est dans le forfait (decision-editeur.md l. 55).",
}
for n, ou in OU_QR.items():
    ligne(RRM, f"- **QR{n}.** ", lambda l, ou=ou: l + " → " + ou)

# =============================================================== 15. Lignes périmées (défaut 15)
ligne(DE, "- caisse hors du forfait : option à 20 € HT", lambda l: l + " — Remplacée par la l. 55 (caisse dans le forfait, sans option ni prix).")
ligne(DE, "- `tarifs_abonnement` (site, de l'éditeur)", lambda l: l + " — La caisse : remplacée par la l. 55 (caisse dans le forfait, sans prix).")
ligne(DE, "- `periodes_caisse` (établissement)", lambda l: l + " — Remplacée par la l. 55 (caisse dans le forfait : aucune table de périodes de caisse).")
ligne(REM, "### Stock (remplace « Stock et fidélité »)",
      lambda l: "### Stock des produits (dans le forfait ; remplace « Stock et fidélité ») : " + l.rsplit(" : ", 1)[1])
ligne(REM, "Proposition v9 montrée à l’éditeur, à confirmer (consigne du 22/12) : la case « Stock »",
      "Remplacée par decision-editeur.md l. 25 à 33 : la case de l'éditeur est « Stockage », la place des documents déposés (prix à "
      "confirmer, questions.md Q1 et Q15), une autre fonction que le stock ; le stock des produits, ses commandes, les quantités "
      "proposées depuis le stock bas, l'inventaire, la casse et la remise de fidélité sont dans le forfait. Ces pages ne dépendent "
      "d'aucune fonction et ne changent pas pour la carte, sauf `images-module-05/N5.13-proposer-depuis-le-stock-bas-formule-legere`, "
      "état de refus « dans la Simple ou l'Essentielle », qui se retire (consignes-ecrans.md, CARTE-7).")
ligne(REM, "### Caisse au comptoir (étude W27)",
      lambda l: "### Caisse au comptoir (étude W27, remplacée par decision-editeur.md l. 55 : la caisse est dans le forfait, sans option ni prix) : " + l.rsplit(" : ", 1)[1])
ligne(REM, "Changements écran par écran dans `../W27/etude-ecrans.json`",
      lambda l: "Sans objet (decision-editeur.md l. 55) : aucune page ne montre d'option, de prix ni de ligne de caisse ; texte d'avant la décision : " + l)
ligne(REM, "- Modèle : la page v8 de l’éditeur, corrigée (caisse en option hors du plafond,",
      lambda l: l + " La caisse en option est remplacée par decision-editeur.md l. 55 : la caisse est dans le forfait.")
ligne(REM, "- Les caisses (compte, prix, écrans N24.15 à N24.19",
      lambda l: l + " Remplacé par decision-editeur.md l. 55 : la caisse est dans le forfait, sans prix.")

# =============================================================== 5. Montants que le relevé n'avait pas vus (défaut 5)
R = json.loads(lire(REJ))
CORR = {
    "images-module-1d/images-module-24-E24.6-a-faire-retard-et-suspension.html":
        "« 270,00 € dus depuis le 15/11/2027 » devient le reste dû de Mobile Express à la carte (facture d'octobre 000010 moins l'avoir 000011), comme les pages N24.9 ; rien d'autre ne change.",
    "images-module-1d/images-module-24-E24.6-a-faire-vue-de-l-administrateur.html":
        "« 270,00 € dus depuis le 15/11/2027 » devient le reste dû de Mobile Express à la carte, comme les pages N24.9 ; rien d'autre ne change.",
    "images-module-24/N24-confirmation-verifie-apres-appel-alerte.html":
        "« K7Q2XD9M4PTH8WRC-000010 · 270,00 € dus depuis le 15/11/2027 » : le montant devient le reste dû de Mobile Express à la carte, comme les pages N24.9 ; rien d'autre ne change.",
    "images-module-1d/images-module-24-E24.10-apres-votre-depart-factures-de-piliqi.html":
        "« 50,40 € TTC restent dus » devient le montant de Troc Multimédia à la carte (les neuf fonctions au plafond et 3 comptes en plus, du 01 au 15/11/2027) ; l'annotation dit ce calcul, sans « la Complète ».",
}
vus = set()
for x in R["ecrans"]:
    if x["chemin"] in CORR:
        x["changement"] = CORR[x["chemin"]]
        x["action"] = "modifier"
        x["montre"] = x["montre"].replace(", sans montant ni formule", ", avec un montant de facture de PILIQI")
        vus.add(x["chemin"])
if vus != set(CORR):
    erreurs.append(f"relevé des écrans : pages introuvables {set(CORR) - vus}")
R["comptes"]["a_modifier"] += len(CORR)
R["comptes"]["sans_changement_d_image"] -= len(CORR)
for fam in R["familles_par_fonction"]:
    if fam["fonction"].startswith("Stock") and "Stockage" not in fam["fonction"]:
        fam["fonction"] = "Stock des produits (dans le forfait ; remplace « Stock et fidélité »)"
        fam["prix"] = "dans le forfait"
        fam["sans_la_fonction"] = ("Remplacée par decision-editeur.md l. 25 à 33 : le stock des produits est dans le forfait ; « Stockage » est "
                                   "la place des documents déposés. Seule N5.13-proposer-depuis-le-stock-bas-formule-legere se retire (CARTE-7).")
    elif fam["fonction"].startswith("Caisse au comptoir"):
        fam["fonction"] = "Caisse au comptoir (étude W27, remplacée par decision-editeur.md l. 55 : caisse dans le forfait)"
        fam["prix"] = "dans le forfait"
for e in R["ecartees"]:
    if any("E26.6-journal-d-audit-heure-repetee" in c for c in e["chemins"]):
        e["motif"] += " ; corrigé : leur montant de facture de PILIQI (000009, 235,20 €) s'aligne sur la carte (consignes-ecrans.md, CARTE-4)"
fichiers[REJ] = json.dumps(R, ensure_ascii=False, indent=1)
for debut, note in [
    ("- `images-module-1d/images-module-24-E24.6-a-faire-retard-et-suspension.html` (partie", "à modifier : « 270,00 € dus » devient le reste dû de Mobile Express (consignes-ecrans.md, CARTE-6)"),
    ("- `images-module-1d/images-module-24-E24.6-a-faire-vue-de-l-administrateur.html` (partie", "à modifier : « 270,00 € dus » devient le reste dû de Mobile Express (consignes-ecrans.md, CARTE-6)"),
    ("- `images-module-24/N24-confirmation-verifie-apres-appel-alerte.html` (partie", "à modifier : « 270,00 € dus » devient le reste dû de Mobile Express (consignes-ecrans.md, CARTE-4)"),
    ("- `images-module-1d/images-module-24-E24.10-apres-votre-depart-factures-de-piliqi.html` (partie", "à modifier : « 50,40 € TTC restent dus » se recalcule pour Troc Multimédia (consignes-ecrans.md, CARTE-6)"),
    ("`images-module-1d/images-module-26-E26.6-journal-d-audit-heure-repetee.html`, `images-module-26/E26.6-journal-d-audit-heure-repetee.html`",
     "à modifier : « 000009, 235,20 € » devient le montant de la facture de septembre 2027 de Mobile Express à la carte (consignes-ecrans.md, CARTE-4)"),
]:
    ligne(REM, debut, lambda l, note=note: l + " — " + note)
ligne(REM, "- Écrans relevés un par un (version courante) : 232, dont 115 à modifier",
      "- Écrans relevés un par un (version courante) : 232, dont 119 à modifier (115, puis 4 montants de facture de PILIQI vus par la critique), "
      "27 qui attendent la page d’abonnement des cabinets (W28) et 86 sans changement d’image.")

# =============================================================== 6, 4, 5. Consignes des écrans
rep(RC, "CORRIGE = {\n",
    "CORRIGE = {\n"
    "    \"images-module-1d/images-module-24-E24.6-a-faire-retard-et-suspension.html\": \"« 270,00 € dus depuis le 15/11/2027 » devient « \" + ME_RESTE_DU + \" dus depuis le 15/11/2027 », le reste dû de Mobile Express à la carte, comme les pages N24.9 ; rien d'autre ne change.\",\n"
    "    \"images-module-1d/images-module-24-E24.6-a-faire-vue-de-l-administrateur.html\": \"« 270,00 € dus depuis le 15/11/2027 » devient « \" + ME_RESTE_DU + \" dus depuis le 15/11/2027 », comme les pages N24.9 ; rien d'autre ne change.\",\n"
    "    \"images-module-24/N24-confirmation-verifie-apres-appel-alerte.html\": \"« K7Q2XD9M4PTH8WRC-000010 · 270,00 € dus depuis le 15/11/2027 » devient « K7Q2XD9M4PTH8WRC-000010 · \" + ME_RESTE_DU + \" dus depuis le 15/11/2027 », comme les pages N24.9 ; rien d'autre ne change.\",\n"
    "    \"images-module-1d/images-module-24-E24.10-apres-votre-depart-factures-de-piliqi.html\": \"« 50,40 € TTC restent dus » devient « \" + calc(\"Troc Multimédia\")[\"ttc\"] + \" TTC restent dus » (T5N9XW2K7QDV4M8R-000011) ; l'annotation dit « les neuf fonctions, au plafond, et 3 comptes en plus, du 01 au 15/11/2027 : \" + calc(\"Troc Multimédia\")[\"ht\"] + \" HT » au lieu de « la Complète et 1 compte en plus … 42,00 € HT » (données fixes ci-dessous) ; l'image ne change pas autrement.\",\n")
rep(RC, "AJOUTES_TEXTE = {\n",
    "AJOUTES_TEXTE = {\n"
    "    \"images-module-05/N5.13-proposer-depuis-le-stock-bas-formule-legere.html\": \"Page retirée : le stock bas est dans le forfait, ce refus « dans la Simple ou l'Essentielle » n'existe plus. "
    "Retirer aussi les liens qui y mènent : maquette cliquable, `moteur/parties/05/decisions.json` (élément de la page `N5.13-proposer-depuis-le-stock-bas`, lien n° 34 « Proposer depuis le stock bas », qui garde la fenêtre N5.13 ordinaire), "
    "`moteur/parties/05/sortie/N5.13-proposer-depuis-le-stock-bas.html` et `moteur/parties/05/sortie/index.html`, puis relancer l'intégration de la partie 05 ; maquette : sa vignette de `images-module-05/index.html` et sa mention dans `images-module-1d/LISEZMOI-ECH-W2.md`.\",\n"
    "    \"images-module-1d/images-module-26-E26.6-journal-d-audit-heure-repetee.html\": \"« Facture de PILIQI réglée : K7Q2XD9M4PTH8WRC-000009, 235,20 € » : le montant devient \" + calc(\"Mobile Express · factures de juin à septembre 2027, mois de 30\")[\"ttc\"] + \" (facture de septembre 2027 de Mobile Express à la carte, données fixes) ; l'heure répétée et le reste ne changent pas.\",\n"
    "    \"images-module-26/E26.6-journal-d-audit-heure-repetee.html\": \"Même consigne que sa copie `images-module-1d/images-module-26-E26.6-journal-d-audit-heure-repetee.html` : 235,20 € devient \" + calc(\"Mobile Express · factures de juin à septembre 2027, mois de 30\")[\"ttc\"] + \".\",\n")
rep(RC, "     \"images-module-24/N24.9-rien-enregistre.html\"],",
    "     \"images-module-24/N24.9-rien-enregistre.html\", \"images-module-24/N24-confirmation-verifie-apres-appel-alerte.html\",\n"
    "     \"images-module-1d/images-module-26-E26.6-journal-d-audit-heure-repetee.html\", \"images-module-26/E26.6-journal-d-audit-heure-repetee.html\"],")
rep(RC, "montant que reprennent les cinq pages N24.9 (au lieu de 270,00 €).",
    "montant que reprennent les cinq pages N24.9, N24-confirmation et les deux pages E24.6 (au lieu de 270,00 €).")
rep(RC, "(forfait et fonctions au plafond, MTR, VIN, CRS en plus ; elles remplacent 196,00 €).",
    "(forfait et fonctions au plafond, MTR, VIN, CRS en plus ; elles remplacent 196,00 € HT, 235,20 € TTC : la facture de septembre 000009, réglée, prend ce montant TTC dans les deux pages E26.6).")
rep(RC, "la ligne « Plafond de 79 € HT par mois » en négatif quand il joue, puis",
    "la ligne « Plafond de 79 € HT par mois » en négatif, seulement quand un jour compté dépasse 79 €, puis")
rep(RC, "« Plafond de 79 € HT par mois » en négatif quand il joue, puis les options ;",
    "« Plafond de 79 € HT par mois » en négatif, seulement quand un jour compté dépasse 79 €, puis les options ;")
rep(RC, "(\"Q5\", \"Plafond sur la facture\", \"Règle : une ligne par fonction, puis « Plafond de 79 € HT par mois » en négatif ; questions.md, Q6\"),",
    "(\"Q5\", \"Plafond sur la facture\", \"Règle : une ligne par fonction, puis « Plafond de 79 € HT par mois » en négatif, seulement quand un jour compté dépasse 79 € ; questions.md, Q6\"),")
rep(RC, "(\"Q7\", \"Message d'une fonction non prise\", \"Règle : « [Fonction] n'est pas dans votre abonnement. »\"),",
    "(\"Q7\", \"Message d'une fonction non prise\", \"Règle : « [Fonction] n'est pas dans votre abonnement. » ; questions.md, Q18\"),")
# E24.6, E24.10 dans CARTE-6 (états de la société, résiliation), N5.13 dans CARTE-7
t = lire(RC)
m = re.search(r'lot\("CARTE-6", .*?\n    \[(.*?)\],\n', t, re.S)
if not m:
    erreurs.append("CARTE-6 introuvable")
else:
    debut = m.start(1)
    fichiers[RC] = t[:debut] + ("\"images-module-1d/images-module-24-E24.6-a-faire-retard-et-suspension.html\", "
                                "\"images-module-1d/images-module-24-E24.6-a-faire-vue-de-l-administrateur.html\",\n     "
                                "\"images-module-1d/images-module-24-E24.10-apres-votre-depart-factures-de-piliqi.html\",\n     ") + t[debut:]
rep(RC, "     \"images-module-1d/images-module-24-E24.1-verification-validee-abonnement-proprietaire.html\"],",
    "     \"images-module-1d/images-module-24-E24.1-verification-validee-abonnement-proprietaire.html\",\n"
    "     \"images-module-05/N5.13-proposer-depuis-le-stock-bas-formule-legere.html\"],")
# Troc Multimédia dans les données fixes
rep(RC, "    (\"SAS Maison Ferrand\", \"Les neuf fonctions (elle avait la Complète)",
    "    (\"SARL Troc Multimédia\", \"Les neuf fonctions (elle avait la Complète) ; 1 établissement ; 4 comptes en plus du propriétaire (la Complète en comprenait 3, elle en payait 1 en plus ; à la carte, 3 en plus) ; partie le 15/11/2027\", "
    "\"Facture du 01 au 15/11/2027 : \" + tot(\"Troc Multimédia\") + \", qui reste due après le départ (E24.10, au lieu de 42,00 € HT, 50,40 € TTC)\"),\n"
    "    (\"SAS Maison Ferrand\", \"Les neuf fonctions (elle avait la Complète)")
# annotations et index qui citent une formule (défaut 6)
rep(RC, "    \"Chaque montant ci-dessous a été calculé par `travail-propositions/calcul_carte.py`",
    "    \"Les annotations et les index de partie qui citent une formule se réécrivent avec la fonction, sans toucher à l'image : « Paiement par lien » pour E6.11, « Comptabilité » pour N11.14 et N11.15, le forfait pour E5.9, E5.4, N7.15 et E7.9, « Votre comptable » cochée d'office pour N24.11 ; liste dans la section « Annotations et index à réécrire ».\",\n"
    "    \"Chaque montant ci-dessous a été calculé par `travail-propositions/calcul_carte.py`")
rep(RC, "w(\"## Pages qui attendent la page dédiée de l'abonnement du cabinet\")",
    "w(\"## Annotations et index à réécrire\")\n"
    "w(\"\")\n"
    "w(\"L'image de ces pages ne montre aucune formule : seule leur annotation (ou, pour un index, la description d'une page) en cite une. Chacune se réécrit avec la fonction ou le forfait ; l'image ne change pas.\")\n"
    "w(\"\")\n"
    "for p, ch in ANNOTATIONS:\n"
    "    assert os.path.exists(os.path.join(M, p)), p\n"
    "    w(f\"- `{p}` : {ch}\")\n"
    "w(\"\")\n"
    "w(\"## Pages qui attendent la page dédiée de l'abonnement du cabinet\")")
rep(RC, "# Pages que le relevé ne changeait que pour la caisse en option : sans changement.",
    "# Annotations et index qui citent une formule, image inchangée (critique, défaut 6).\n"
    "ANNOTATIONS = [\n"
    "    (\"images-module-1d/images-module-06-E6.11-paiement-en-ligne-choisi.html\", \"« dans la Complète » devient « avec « Paiement par lien » ».\"),\n"
    "    (\"images-module-1d/images-module-06-E6.11-paiement-en-ligne-sans-compte-stripe.html\", \"« dans la Complète » et « hors de la Complète, il ne se montre pas » deviennent « avec « Paiement par lien » » et « sans « Paiement par lien », il ne se montre pas » ; « la société a la Complète » devient « la société a « Paiement par lien » ».\"),\n"
    "    (\"images-module-11/N11.14-bilan-d-ouverture-apres-le-micro.html\", \"« état illustratif dans la Complète » devient « état illustratif avec « Comptabilité » ».\"),\n"
    "    (\"images-module-11/N11.15-faire-r-lemoine-sans-rappel-formules-passage-ree.html\", \"« jusqu'au passage à la Complète » devient « jusqu'à l'ajout de « Comptabilité » ».\"),\n"
    "    (\"images-module-1d/images-module-05-E5.9-prix-de-vente.html\", \"la remise de fidélité « dans les formules qui l'ont » devient « dans le forfait ».\"),\n"
    "    (\"images-module-1d/images-module-05-E5.9-prix-de-vente-lecture-seule.html\", \"« dans les formules qui l'ont » devient « dans le forfait ».\"),\n"
    "    (\"images-module-1d/images-module-05-E5.4-liste-achats.html\", \"« (le bon de commande est dans chaque formule) » devient « (le bon de commande est dans le forfait) ».\"),\n"
    "    (\"images-module-1d/images-module-05-E5.4-liste-achats-lecture-seule.html\", \"même consigne : le bon de commande est dans le forfait.\"),\n"
    "    (\"images-module-1d/images-module-05-E5.4-liste-achats-vide.html\", \"« (le bon de commande est dans chaque formule) » devient « (le bon de commande est dans le forfait) ».\"),\n"
    "    (\"images-module-07/N7.15-guichet-unique-oss.html\", \"le guichet unique est dans le forfait ; « là où la formule l'a, depuis la page « TVA » » devient « avec « TVA en temps réel », depuis la page « TVA » ».\"),\n"
    "    (\"images-module-1d/images-module-07-E7.9-tva-de-la-societe-guichet-unique.html\", \"« là où la formule a la page « TVA » » devient « avec « TVA en temps réel » ».\"),\n"
    "    (\"images-module-24/N24.11-societe-invitee-par-son-cabinet.html\", \"« la Complète choisie d'office » devient « « Votre comptable » cochée d'office » ; le bloc retiré se dit « Vos fonctions » et le renvoi « Changer vos fonctions et vos options ».\"),\n"
    "    (\"images-module-05/index.html\", \"la vignette de N5.13-proposer-depuis-le-stock-bas-formule-legere se retire avec la page (CARTE-7) ; « les trois formules d'arrondi » (F5.6) parle du calcul d'un prix et reste.\"),\n"
    "    (\"images-module-11/index.html\", \"chaque description qui cite une formule se réécrit avec « Comptabilité » ou le forfait, comme les pages qu'elle décrit.\"),\n"
    "    (\"images-module-13/index.html\", \"« le compte et la formule », « avec la Complète ou sans elle », « abonnement sans la Complète » et « une autre formule que la Complète » se disent avec « Votre comptable » (« avec « Votre comptable » ou sans elle »), comme les pages N13.5 (CARTE-8).\"),\n"
    "    (\"images-module-24/index.html\", \"chaque description qui cite une formule ou ses prix (dont « Le prix de la formule Complète passe à 84,00 € » et « 877,20 € HT … au lieu de 1 032,00 € HT ») se réécrit avec le forfait, les fonctions et les montants des pages qu'elle décrit (CARTE-2 à CARTE-6).\"),\n"
    "    (\"images-module-25/index.html\", \"chaque description qui cite une formule ou une « formule propre » se réécrit avec les fonctions et le « forfait propre », comme les pages N25 (CARTE-8).\"),\n"
    "]\n\n\n"
    "# Pages que le relevé ne changeait que pour la caisse en option : sans changement.")

# =============================================================== Questions (défauts 1, 7, 8, 14, 16 ; renvois vers l'étude du stockage)
rep(QU, "Où : abonnements-formules.md l. 24.\n\n## Q2",
    "Où : abonnements-formules.md l. 19 (le prix) et fin (« Stockage »).\n\n## Q2")
rep(QU, "Vous avez décidé : 1 Go compris, et la place comparée au fichier à chaque dépôt. Que se passe-t-il quand le fichier ne tient plus ?",
    "Vous avez décidé : 1 Go compris, et la place comparée au fichier à chaque dépôt. Que se passe-t-il quand le fichier ne tient plus ?\n\n"
    "L'étude du stockage (`etude-w20/travail/stockage/questions-finales.md`, Q1 et Q4) pose la même question en détail, avec la même option recommandée : une seule réponse vaut pour les deux.")
rep(QU, "  - les fichiers que la loi oblige à garder (livre de police, vérification de la société, chantier, attestation d'assurance) ;\n",
    "  - les pièces du livre de police ;\n  - les pièces de la vérification de la société ;\n  - les pièces d'un chantier ;\n  - l'attestation d'assurance ;\n")
rep(QU, "  1 Go vaut 1 000 000 000 octets, chaque fichier compté à sa taille reçue.",
    "  1 Go vaut 1 073 741 824 octets (1 024 × 1 024 × 1 024), comme les 10 Mo d'un fichier que PILIQI contrôle déjà ; chaque fichier compte pour sa taille reçue.\n\n"
    "  L'étude du stockage (`questions-finales.md`, Q3 et Q5) détaille ces points, avec les mêmes options recommandées.")
rep(QU, """  - Une ligne « Plafond de 79 € HT par mois », en négatif, ramène le total au montant plafonné.
""", """  - La ligne « Plafond de 79 € HT par mois » n'existe que si, au moins un jour du mois, le forfait et les fonctions de ce jour dépassent 79 €. Elle ramène alors le total, en négatif, au montant plafonné.
  - Sinon, il n'y a pas de ligne du plafond : le total est la somme des lignes, chacune arrondie une fois. Ainsi, aucun arrondi ne crée une fausse ligne d'un centime.
""")
rep(QU, """  - lignes 77,50 €, plafond − 2,50 €, total 75,00 € HT.
""", """  - lignes 77,50 €, plafond − 2,50 €, total 75,00 € HT.

  Autre exemple, sans ligne du plafond : le forfait tout le mois, puis « Chiffres clés » et « Trésorerie » ajoutées le 24 (7 jours sur 30) : lignes 13,00 + 1,17 + 1,17 = 15,34 € HT. Aucun jour ne dépasse 79 € : pas de ligne du plafond.
""")
rep(QU, "- **a) (recommandée)** Elle se grise, avec sa raison, dans deux cas : en franchise en base sans sortie enregistrée, et quand aucun établissement n'est dans un territoire de la TVA. Une fonction déjà prise ne se retire jamais d'elle-même.",
    "Votre consigne « il faut la bloquer » est appliquée à « Comptabilité » au régime micro : la case se grise avec sa raison et ne se coche pas. Elle tranche aussi la question QW27-6 de l'étude W27 (avertir sans bloquer) : on bloque.\n\n"
    "- **a) (recommandée)** « TVA en temps réel » se grise de même, avec sa raison, dans quatre cas :\n"
    "  - en franchise en base sans sortie enregistrée ;\n"
    "  - au remboursement forfaitaire agricole ;\n"
    "  - quand toute l'activité est exonérée de TVA ;\n"
    "  - quand aucun établissement n'est dans un territoire de la TVA.\n\n"
    "  Dans ces cas, aucune déclaration de TVA n'est due (tva-exigible-et-regimes.md l. 64). Une fonction déjà prise ne se retire jamais d'elle-même.")
rep(QU, "Où : page publique des abonnements (`consignes-ecrans.md`, « Page publique des abonnements ») ; aucune ligne des règles ne change.",
    "Où : page publique des abonnements (`consignes-ecrans.md`, « Page publique des abonnements ») ; aucune ligne des règles ne change.\n\n"
    "## Q18 · Le message d'une fonction non prise\n\n"
    "- **a) (recommandée)** La page dit « [Fonction] n'est pas dans votre abonnement. », par exemple « « Charges » n'est pas dans votre abonnement. ». Le propriétaire y voit aussi « Ajouter cette fonction ». Dans la fenêtre des autorisations, celles d'une fonction non prise sont grisées, avec « Hors de votre abonnement ».\n"
    "- b) Un autre texte, que vous donnez.\n\n"
    "Le mot « forfait » n'y est pas, car le forfait n'est que la base à 13 €.\n\n"
    "Où : abonnements-formules.md l. 31.")

# =============================================================== écriture
if erreurs:
    print("RIEN N'EST ÉCRIT :", len(erreurs), "erreur(s)")
    for e in erreurs:
        print("  -", e)
    sys.exit(1)
for chemin, texte in fichiers.items():
    with open(chemin, "w", encoding="utf-8") as fh:
        fh.write(texte)
print("écrits :", len(fichiers), "fichiers")
for chemin in sorted(fichiers):
    print("  ", os.path.relpath(chemin, CARTE))

"""Rédige propositions-regles.md depuis propositions-regles.json et meta.json (lancer après construire.py)."""
import json
import os
import sys
import re

ICI = os.path.dirname(os.path.abspath(__file__))
CARTE = os.path.dirname(ICI)
props = json.load(open(os.path.join(CARTE, "propositions-regles.json"), encoding="utf-8"))
meta = json.load(open(os.path.join(ICI, "meta.json"), encoding="utf-8"))
controle = json.load(open(os.path.join(ICI, "controle.json"), encoding="utf-8"))

pm = meta["props_meta"]
assert len(pm) == len(props)

def court(rel):
    return rel.replace(".claude/rules/", "")

out = []
w = out.append
w("# Passage à la carte : propositions pour les règles")
w("")
w("Décision de l'éditeur : la carte (sa page version 8) remplace les quatre formules, avec le cabinet à part et plus de 500 factures par mois sur devis ; la caisse reste dans le forfait (décision de l'éditeur, qui a retiré l'option payante de la caisse, commit e1a783f2) ; puis la case « Stockage » remplace « Stock et fidélité » (le stock et la remise de fidélité vont dans le forfait) et le forfait comprend 1 Go de place pour les fichiers déposés.")
w("")
w("## Comment lire et appliquer")
w("")
w("- `propositions-regles.json` est la liste à appliquer : `{fichier, ligne, ancien, nouveau, raison}`. Chaque `ancien` est le texte exact et entier de la ligne d'aujourd'hui ; `nouveau` la remplace en entier, à la même place. `ligne = \"fin\"` ajoute la ligne à la fin du fichier, dans l'ordre de la liste (les sous-lignes suivent leur ligne).")
w("- Aucune ligne n'est insérée ni retirée dans un fichier existant ; aucune ligne n'est remplacée par une ligne vide ; les nouvelles règles vont à la fin.")
w("- Base : le dépôt au commit 369ce777, lot W28 compris (commits 0e2d87f8 et 369ce777), où la caisse est dans le forfait, comme au commit 78026949 (l'option « Caisse de l'établissement » du commit fd76b5d0 est retirée par e1a783f2). Chaque `ancien` est lu dans ce dépôt : si une règle change avant l'application, relancer `travail-propositions/construire.py`, qui refuse tout `ancien` qui ne correspond plus.")
w("- Caisse : aucune proposition ne fait de la caisse une option, ne lui donne un prix, une table de périodes, une proposition à la validation d'un établissement ou un interrupteur, et aucune ne la retire du forfait. Les propositions de l'étude W27 (`W27/propositions-regles.json`, caisse en option) ne doivent pas être appliquées : la décision de l'éditeur qui a suivi les rend sans objet. Les lignes que le relevé ne touchait que pour cette option restent telles quelles (liste plus bas). Il ne faut appliquer que ce fichier-ci.")
w(f"- {len(props)} propositions, dont {sum(1 for p in props if p['ligne'] == 'fin')} lignes nouvelles à la fin d'un fichier ; {len(meta['gardees'])} lignes du relevé gardées telles quelles, chacune avec sa raison.")
w("- Contrôles faits par `travail-propositions/construire.py` sur une copie (`travail-propositions/simulation/`) : chaque `ancien` est exact ; chaque fichier garde ses lignes à leur place ; chaque fichier de règles reste sous 40 000 caractères (`len()` de Python) ; aucun renvoi « Titre », « Début de règle » n'est cassé par les propositions ; plus aucun « Abonnements · formules », ni ancre ancienne ; chaque ligne du relevé a sa proposition ou sa raison ; aucune date de décision dans les textes nouveaux. Une seconde vérification, indépendante, refait ces contrôles sur le JSON seul : `outils/verifier.py`, résultat dans `verification.txt`.")
w("- Les mots « formule » qui restent parlent d'autre chose : nom du fichier `abonnements-formules.md` (gardé), formule de calcul, formule à prix unique d'un hébergement, formule d'un tableur.")
w("")
w("## Vocabulaire de la carte, le même partout")
w("")
w("- « Forfait » : la base de 13 € HT par mois seule (1 établissement, 1 compte en plus du propriétaire, 20 factures par mois). Le total payé est « l'abonnement du mois ».")
w("- Les neuf fonctions : « TVA en temps réel » 8 €, « Charges » 8 €, « Chiffres clés » 5 €, « Trésorerie » 5 €, « Stockage » 5 € (à confirmer), « Devis en ligne » 8 €, « Comptabilité » 15 €, « Votre comptable » 15 €, « Paiement par lien » 20 €, HT par mois ; forfait et fonctions au plus 79 € HT par mois.")
w("- Écran : « Changer vos fonctions et vos options ». Refus : « [Fonction] n'est pas dans votre abonnement. », avec « Ajouter cette fonction » pour le propriétaire ; autorisations grisées : « Hors de votre abonnement ».")
w("- Caisse : dans le forfait, une par établissement, chacun y vendant avec sa caisse personnelle, avec la caisse sécurisée (registre, clôtures, ticket Z, attestation, e-reporting) ; ni option, ni prix à part (décision de l'éditeur).")
w("- Chaque case est une ligne d'une table de la base, et tout le logiciel se conduit d'après les lignes en vigueur ce jour-là, par une seule garde commune (décision de l'éditeur) : abonnements-formules.md, « Fonctions prises et garde commune », et tables-de-la-base.md, fin.")
w("- Ancres nouvelles : « Abonnements · forfait et fonctions » (titre), « Changer les fonctions, les options », « Retirer une fonction n'efface rien », « Un cabinet d'expertise comptable a son abonnement à part », « Un forfait propre à une société », « Tenue de chaque exercice », « Tenue sans la fonction », « Guichet unique dans le forfait », « Plafond », « Liens entre les fonctions », « Fonctions prises et garde commune », « Stockage », « Ce qui ne sert pas à une société », « Place des fichiers déposés ». Toutes les citations des anciennes sont mises à jour.")
w("")
w("## Où va ce que faisaient les formules")
w("")
w("| Avant | Avec la carte |")
w("|---|---|")
w("| Dans chaque formule | Dans le forfait, plus la remise de fidélité, les commandes aux fournisseurs et les quantités proposées depuis le stock bas ; 1 Go de place pour les fichiers déposés |")
w("| Essentielle : devis en ligne | « Devis en ligne » |")
w("| Étendue : TVA en temps réel, CA3 notée | « TVA en temps réel » (« Charges » s'ajoute d'elle-même) |")
w("| Étendue : charges, notes de frais, indemnités kilométriques, « Importer en charge » | « Charges » |")
w("| Étendue : chiffres clés, graphiques, marge, meilleurs produits | « Chiffres clés » |")
w("| Étendue : « Trésorerie » et ses semaines à venir | « Trésorerie » (TVA estimée avec « TVA en temps réel », charges à venir avec « Charges ») |")
w("| Étendue : quantités proposées depuis le stock bas, remise de fidélité | Forfait |")
w("| Complète : comptabilité générale, FEC, comptes annuels, liasse | « Comptabilité » (« Charges » s'ajoute d'elle-même) |")
w("| Complète : cabinet lié ou expert-comptable déclaré, échanges, « Mon cabinet » | « Votre comptable » (écritures et révision de « Mon cabinet » avec « Comptabilité », CA3 du cabinet avec « TVA en temps réel » et « Charges », validation des charges avec « Charges ») |")
w("| Complète : paiement d'une facture par un lien Stripe | « Paiement par lien » |")
w("| Comptes compris : 1, 2 ou 3 | 1 compte compris en plus du propriétaire |")
w("| Caisse, dans chaque formule | Dans le forfait, sans option ni prix à part |")
w("| Formule propre au-delà de 500 factures | Forfait propre |")
w("| Cabinet : une des quatre formules | Abonnement à part, sur sa page dédiée (attend l'étude W28) |")
w("| Formule proposée, « Ce qu'il vous faut » | Disparaissent : chaque fonction se coche, avec ses liens et le total plafonné |")
w("")

# propositions par fichier
w("## Propositions, fichier par fichier")
w("")
par_fichier = {}
for p, m in zip(props, pm):
    par_fichier.setdefault(p["fichier"], []).append((p, m))
ordre = sorted(par_fichier, key=lambda r: (0 if "abonnements" in r else 1, r))
for rel in ordre:
    w(f"### {court(rel)}")
    w("")
    for p, m in par_fichier[rel]:
        orig = m["origine"]
        tag = "" if orig == "carte" else f" — reprise de {orig}"
        if p["ligne"] == "fin":
            w(f"- **Nouvelle ligne à la fin**{tag}. {p['raison']}")
            w(f"  > {p['nouveau'].strip()}")
        elif m["morceaux"]:
            w(f"- **Ligne {p['ligne']}**{tag}. {p['raison']}")
            for a, b in m["morceaux"]:
                if b:
                    w(f"  - « {a.strip()} » devient « {b.strip()} »")
                else:
                    w(f"  - « {a.strip()} » s'enlève")
        else:
            w(f"- **Ligne {p['ligne']}**, réécrite{tag}. {p['raison']}")
            w(f"  > {p['nouveau'].strip()}")
    w("")

w("## Lignes du relevé gardées telles quelles")
w("")
w("| Fichier | Ligne | Raison |")
w("|---|---|---|")
for rel, ligne, raison in meta["gardees"]:
    w(f"| {court(rel)} | {ligne} | {raison} |")
w("")

w("## Lignes qui attendent la page dédiée de l'abonnement du cabinet (étude W28)")
w("")
w("`W28-abonnement/proposition.md` est une proposition à l'éditeur (questions QCAB1 à QCAB10 de `W28-abonnement/questions.md`), sans réponse : rien n'en est repris ici. Ces lignes disent seulement que l'abonnement d'un cabinet suit sa page dédiée, ou restent telles quelles, et se reprendront avec les réponses de l'éditeur. La proposition W28 parle encore de « Stock et fidélité », qui n'existe plus : pour un cabinet, la question devient « Stockage » et la place de 1 Go.")
w("")
for t in [
    "abonnements-formules.md l. 27 (cabinet à part), l. 37 et 38 (comptes d'un cabinet retirés), « Fonctions prises » (aucune période dans un cabinet)",
    "abonnements.md l. 20, 28, 32 et 38 (renvoi à la page dédiée), l. 51 (ligne « Espace du cabinet » retirée), l. 92 (lecture des liens d'un cabinet, gardée)",
    "cabinets.md l. 35 (cabinet actif sans établissement ouvert), l. 97, et l. 99 à 102 (abonnement du cabinet, page dédiée : les l. 99 à 101 perdent seulement les mots des formules, « selon son abonnement » ; la l. 102 reste telle quelle)",
    "comptabilite.md l. 15, partie cabinet (tenue de l'exercice d'un cabinet d'expertise comptable, écrite par le lot W28, gardée telle quelle)",
    "charges-et-tva.md l. 12 et declaration-de-tva.md l. 52, partie cabinet (charges et TVA propres d'un cabinet : la CA3 notée de sa propre TVA reste comme aujourd'hui, sans fonction)",
    "ecrans.md l. 100 et tableau-de-bord.md l. 91 (menu et « À faire » de l'abonnement d'un cabinet, gardées)",
    "societe-et-etablissements.md l. 54 ; emails-audit-fichiers.md, « Place des fichiers déposés » (place d'un cabinet)",
    ".claude/feuille-de-route.md l. 27 (étape 12)",
]:
    w(f"- {t}")
w("")

w("## À rapprocher avant d'appliquer")
w("")
w("- Place des fichiers déposés : l'étude du stockage (`etude-w20/travail/stockage/propositions-finales-apres-carte.json`) s'applique après ce fichier et prend pour « ancien » des lignes que la carte écrit. La critique a changé quatre de ces lignes (abonnements-formules.md l. 24 et l. 55, emails-audit-fichiers.md l. 124, tables-de-la-base.md l. 225, qui devient la l. 226 après le titre « Tables de l'abonnement ») : ses objets pour ces lignes se refont avant de l'appliquer (liste exacte dans `verification.txt`). La place y porte déjà le même nom de table, `place_documents`, et le même octet par Go (1 073 741 824).")
w("- Tables de l'abonnement : les noms `tarifs_abonnement`, `tarifs_fonctions`, `fonctions_societe` et `reglages_abonnement` sont ceux de la décision de l'éditeur et de `releve-plan-et-tables.md` (§ 3.2), sans `periodes_caisse` ni prix de la caisse (décision de l'éditeur : la caisse reste dans le forfait) ; leurs fiches s'écrivent au lot du plan, avec `tarifs_abonnement.place_comprise_octets` (1 073 741 824), `tarifs_propres` (forfait propre, T-07) et `place_documents` (place utilisée, une ligne par société).")
w("")
w("- Abonnements-formules.md l. 42, 51 et 52 (baisse, année payée, remboursement) : la carte les réécrit avec les fonctions (l. 51 gardée), sans rien de la caisse.")
w("")
w("## Défauts trouvés en passant")
w("")
w("- administration-de-l-editeur.md l. 32 disait « au plus 490 en plus » contre « au plus 480 » dans la même ligne : le lot W28 l'a corrigé dans le dépôt (commit 0e2d87f8) ; la proposition garde 480.")
w("- tableau-de-bord.md l. 59 renvoyait à « Les comptes de membre d'un établissement cédé », qu'aucune ligne n'a : renvoi à « Un compte suspendu compte ».")
w(f"- {len(controle['renvois_casses_avant'])} renvois cassés existaient avant les propositions et restent tels quels (hors du sujet) :")
for rel, t, a in controle["renvois_casses_avant"]:
    w(f"  - {court(rel)} : « {t} », « {a} »")
w("- Le plan (`cahier/5`, lignes 2879 à 2906) et la maquette disent 30 à 490 et 510 factures : la règle dit 30 à 480 et 500 ; à corriger avec le plan et les écrans.")
w("")

w("## Lignes du cahier du relevé")
w("")
w("Les renvois « QR » sont les questions du relevé des règles (`releve-regles.md`) ; chacun dit où sa question est maintenant : une question de `questions.md`, une décision de l'éditeur, ou le vocabulaire de la règle.")
w("")
w("Le cahier n'est pas une règle : aucune de ses lignes ne change par ce fichier. Chacune garde la proposition notée dans `releve-regles.json` (colonne « changement »), à reporter au lot du plan et du cahier, avec ces raisons :")
w("")
w("- `cahier/5-plan-de-construction.md` : se refait avec `releve-plan-et-tables.md` (D-01 à D-14, F-01 à F-10, T-01) ; L83 devient la carte ; les renvois par numéro de section de `abonnements-formules.md` restent justes pour les lignes 13 à 53, gardées à leur place, les sections nouvelles prenant les numéros qui suivent.")
w("- `cahier/2-base-de-donnees/*` : les fiches de tables se refont avec le plan (`formules_abonnement` remplacée par les prix datés et les périodes des fonctions, lignes de facture du forfait, des fonctions et du plafond, place des fichiers par société).")
w("- `cahier/9-site-public/*` : la page publique des abonnements se redessine d'après `consignes-ecrans.md` (lot de la page publique) ; les idées qui parlent des formules se lisent pour la carte.")
w("- Partout où le relevé parle de la caisse au comptoir en option (étude W27) : sans objet, la caisse reste dans le forfait (décision de l'éditeur) ; la ligne du cahier le dit.")
w("- Partout où le relevé dit « Stock et fidélité » : cette fonction n'existe plus ; la remise de fidélité, les commandes et les quantités proposées sont dans le forfait, sans fonction ni test de refus ; « Stockage » ne touche que la place des fichiers déposés.")
w("")
w("| Fichier du cahier | Ligne | Proposition du relevé |")
w("|---|---|---|")
# La caisse reste dans le forfait (décision de l'éditeur) : les mots du relevé qui en faisaient une option tombent.
CAHIER_CAISSE = [
    ("(établissement, compte, facture, au-delà, caisse)", "(établissement, compte, facture, au-delà)"),
    ("à ne jamais proposer au cabinet la caisse, « Votre comptable » ni « Stock et fidélité ».", "à ne jamais proposer au cabinet « Votre comptable »."),
    ("les fonctions, options, caisses, factures et paiement", "les fonctions, options, factures et paiement"),
    ("(caisse et « Votre comptable » pour un cabinet)", "(« Votre comptable » pour un cabinet)"),
    (", au-delà, caisses par établissement.", ", au-delà."),
    (", facture_au_dela, caisse.", ", facture_au_dela."),
    ("renseigné pour l'établissement et sa caisse.", "renseigné pour l'établissement."),
    ("plafond, options et caisses ;", "plafond et options ;"),
    ("des neuf fonctions et des options (dont la caisse) ;", "des neuf fonctions et des options ;"),
    ("des fonctions, options, caisses et factures datées", "des fonctions, options et factures datées"),
    ("plafond 79 €, options, caisse 20 € ;", "plafond 79 €, options ;"),
    ("Menus filtrés par les fonctions ; caisse selon l'établissement.", "Menus filtrés par les fonctions."),
    ("Isolation des fonctions et caisses d'une société.", "Isolation des fonctions d'une société."),
    ("neuf fonctions, plafond, caisses, factures comptées", "neuf fonctions, plafond, factures comptées"),
    (", au-delà 0,30 €, caisse 20 € par établissement ouvert, hors plafond.", ", au-delà 0,30 €, hors plafond."),
    ("complétées : fonctions, plafond, caisses ;", "complétées : fonctions, plafond ;"),
    ("à redessiner pour la carte (et caisses).", "à redessiner pour la carte."),
    (" + factures + caisses ouvertes.", " + factures."),
    ("de chaque fonction, option et caisse (QR4).", "de chaque fonction et option (QR4)."),
    ("Aussi les caisses ; fonctions ajoutées", "Fonctions ajoutées"),
    (", comptes, factures, au-delà, caisses.", ", comptes, factures, au-delà."),
    ("« Chaque fonction, chaque option et la caisse ».", "« Chaque fonction et chaque option »."),
    ("des fonctions et caisses par la tâche", "des fonctions par la tâche"),
    ("« la carte et les caisses »", "« la carte »"),
    ("total en direct, caisse).", "total en direct)."),
    ("(par société), la caisse à 20 € par établissement.", "(par société)."),
    ("Page Caisse : dire l'option (20 € HT par mois et par établissement, hors forfait et hors plafond) et ce qui reste compris (caisse sécurisée).", "Page Caisse : sans objet, la caisse reste dans le forfait (décision de l'éditeur)."),
    (", comptes, factures, caisses.", ", comptes, factures."),
    (", comptes, factures, caisses, sans appel", ", comptes, factures, sans appel"),
]
QR = {"1": "tranchée par l'éditeur", "2": "tranchée par l'éditeur", "3": "questions.md, Q6", "4": "questions.md, Q12",
      "5": "questions.md, Q13", "6": "questions.md, Q18", "7": "questions.md, Q8", "8": "questions.md, Q16",
      "9": "questions.md, Q9", "10": "questions.md, Q10", "11": "vocabulaire de la règle", "12": "tranchée par l'éditeur"}
for x in meta["cahier"]:
    nom = x["fichier"].rsplit("cahier/", 1)[-1]
    ch = x["changement"].replace("|", "/").replace("\n", " ")
    if re.search(r"Stock et fid", ch):
        ch += " (« Stock et fidélité » n'existe plus : dans le forfait, sans fonction)"
    ch = ch.replace(" ; la caisse au comptoir est une option.", ".").replace(" ; la caisse au comptoir est à 20 € HT.", ".")
    if re.search(r"caisse au comptoir|caisse ouverte|W27|20 € HT par établissement|caisse est une option", ch, re.I):
        idee = re.match(r"(Idée \d+ : )", ch)
        ch = (idee.group(1) + "sans objet" if idee else "Sans objet") + " : la caisse reste dans le forfait, sans option ni prix à part (décision de l'éditeur, commit e1a783f2) ; le relevé y voyait la caisse au comptoir en option."
    ch = ch.replace(", 20 factures, sans caisse ;", ", 20 factures ;")
    for avant, apres in CAHIER_CAISSE:
        ch = ch.replace(avant, apres)
    reste = re.sub(r"caisse sécurisée|Page Caisse|la caisse reste dans le forfait|le relevé y voyait la caisse au comptoir en option|Caisse sécurisée|caisses? personnelles?|clôturer vos caisses", "", ch)
    assert "caisse" not in reste.lower(), (x["fichier"], x["ligne"], ch)
    ch = re.sub(r"QR(\d+)", lambda m: "QR" + m.group(1) + " : " + QR[m.group(1)], ch)
    w(f"| {nom} | {x['ligne']} | {ch} |")
w("")

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
with open(os.path.join(CARTE, "propositions-regles.md"), "w", encoding="utf-8") as fh:
    fh.write("\n".join(out))
print("écrit", len("\n".join(out)), "caractères")

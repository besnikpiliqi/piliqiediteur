import sys
sys.path.insert(0, "/tmp/claude-0/s/776445562285/scratchpad/consolidation/scripts-B")
from lib import construire, lire, mention, add_mention, sub

NOM = "feuille-de-route.md"
A = lire(NOM)
L = lambda n: A[n - 1]
ops = {}

# S269 : pas de lot CIBS à part
ops[14] = ("repl", [add_mention(sub(L(14), [(
    " Le lot CIBS vient ensuite. ",
    " La TVA s'écrit au CIBS dès les lots qui la calculent (L16, L21), chaque article lu à sa date (`outillage.md`, « Les mentions des factures citent les articles du CIBS ») ; il n'y a pas de lot CIBS à part. ")]),
    mention(["S269"]))], ["S269"], "« Le lot CIBS vient ensuite »")

# S246 et S270 : double authentification dès l'étape 1, lot FOURNISSEURS-SOCIETE fait
ops[15] = ("repl", [add_mention(sub(L(15), [
    ("chaque compte avec son identifiant de connexion et, pour un membre, un seul établissement, ",
     "chaque compte avec son identifiant de connexion et, pour un membre, un seul établissement, double authentification par application, obligatoire pour le propriétaire, l'administrateur et les comptes d'un cabinet dès leur première connexion (`connexion-et-securite.md`), "),
    ("(lot FOURNISSEURS-SOCIETE))", "(lot FOURNISSEURS-SOCIETE, fait))"),
]), mention(["S246", "S270"]))], ["S246", "S270"], "")

# S244 : campagne lancée par la CI, machine finale fournie par l'éditeur
ops[16] = ("repl", [add_mention(sub(L(16), [
    ("concurrence réelle sur PostgreSQL, sur cette machine au plus grand volume qu'elle tient",
     "concurrence réelle sur PostgreSQL, lancée par une tâche de la CI déclenchée à la main (`workflow_dispatch`), au plus grand volume qu'elle tient"),
    ("une campagne finale, sur une machine dédiée au volume complet, précède",
     "une campagne finale, sur une machine dédiée au volume complet que l'éditeur fournit, précède"),
]), mention(["S244"]))], ["S244"], "« sur cette machine » : Claude ne lance aucun test sur sa machine (protocole, point 3)")

# S270 : lot TVA27 fait
ops[17] = ("repl", [add_mention(sub(L(17), [("; lot TVA27)", "; lot TVA27, fait)")]), mention(["S270"]))], ["S270"], "")

# S245 : tests de mutation à l'étape 15
ops[18] = ("repl", [add_mention(sub(L(18), [(
    "avec leur score minimal, reportés du lot QA (décision de l'éditeur du 09/11/2026).",
    "avec leur score minimal, reportés du lot QA (décision de l'éditeur du 09/11/2026), passent avec ceux de tout le code à l'étape 15 (`organisation-du-travail.md`).")]),
    mention(["S245"]))], ["S245"], "")

# S259 : graphiques refaits sur les tables de totaux
ops[21] = ("repl", [add_mention(sub(L(21), [(
    "Fait par le lot GRAPH : les chiffres clés et les dix-neuf graphiques du tableau de bord (",
    "Le lot GRAPH a fait les écrans des chiffres clés et des dix-neuf graphiques du tableau de bord ("),
    ("se retirent) ; reste : les rapports exportables.",
     "se retirent) ; ils se refont pour lire les tables de totaux (`developpement.md`, « Vitesse »). Chaque table de totaux naît dans "
     "le lot qui crée le premier geste qui l'écrit (`totaux_ventes_jour`, `totaux_ventes_taux_jour`, `totaux_produits_jour` et "
     "`totaux_clients_jour` avec les factures, L21 ; `totaux_encaissements_jour`, `totaux_a_encaisser` et `totaux_avoirs_ouverts` "
     "avec les paiements et les avoirs, L22 et L23 ; `totaux_achats_jour` et `totaux_stock_jour` avec les achats, L17 ; "
     "`totaux_ajustements_stock_jour` avec le stock, L78 ; `totaux_depots_jour` avec le livre de police, L44 ; "
     "`soldes_comptes_jour` et `lignes_a_lettrer` avec la comptabilité générale de la société, étape 5), avec son contrôle de "
     "chaque nuit et ses tests ; L29 et L36 refont les graphiques sur ces tables. Reste aussi : les rapports exportables."),
]), mention(["S259"]))], ["S259"], "« Fait par le lot GRAPH » : les graphiques faits relisent tous les documents et se refont")

# S250 : étape 10 sans objet
ops[25] = ("repl", ["10. [x] API v1 et webhooks : sans objet, l'éditeur ne retenant pas l'API publique ni ses webhooks (décision de "
    "l'éditeur du 15/12/2026, `api-et-webhooks.md`) " + mention(["S250"]) + "."],
    ["S250"], "l'API v1 et ses webhooks, et l'attente de l'accord sur Q22.1")

# S251 : étape 11, Stripe sur le compte de la société
ops[26] = ("repl", ["11. [ ] Paiement d'une facture émise par un lien Stripe, sur le compte Stripe de la société, PILIQI ne touchant "
    "jamais l'argent (décision de l'éditeur du 15/12/2026 ; `integrations-et-paiement-en-ligne.md`), dans la formule Complète "
    "seule (`abonnements.md`, QP3). Les connecteurs d'outils comptables ne se font pas ; les autres services extérieurs restent "
    "hors de PILIQI tant que l'éditeur ne les a pas acceptés (`outillage.md`) " + mention(["S251"]) + "."],
    ["S251"], "la couche d'intégrations externes (outils comptables), et l'attente de l'accord sur Q23.1 et Q23.12")

# S253 : étapes 12 et 13, questions closes et renvois
ops[27] = ("repl", [add_mention(sub(L(27), [(
    "Règles : `abonnements.md`. Attend l'accord écrit de l'éditeur sur la formule et son prix (Q24.1), sur son prestataire d'encaissement (Q24.4) et sur la plateforme agréée de ses factures (Q24.5), ouvertes (`outillage.md`) :",
    "Règles : `abonnements.md` et `abonnements-formules.md` (quatre formules, options, prix : décisions de l'éditeur des 16 au 19/12/2026). Attend l'accord écrit de l'éditeur sur son prestataire d'encaissement (Q24.4) et sur la plateforme agréée de ses factures (Q24.5), ouvertes (`abonnements.md`) :")]),
    mention(["S253"]))], ["S253"], "l'attente de l'accord sur la formule et son prix (Q24.1, close le 19/12/2026)")
ops[28] = ("repl", [add_mention(sub(L(28), [(
    "(Q25.7) et sur l'annulation d'une cession (Q25.10), ouvertes (`outillage.md`) :",
    "(Q25.7, ouverte, `outillage.md`) et sur l'annulation d'une cession (Q25.10, ouverte, `administration-de-l-editeur.md`) :")]),
    mention(["S253"]))], ["S253"], "")

# S246 et S270 : étape 15
ops[30] = ("repl", [add_mention(sub(L(30), [
    ("(les règles strictes et de dépréciation de Larastan et ses options qui ne sont pas encore actives : lot TY3 ; Psalm au niveau 1 : lots PS1 et PS2)",
     "(L85 : Larastan au plus strict, ex-TY3, avec ses règles strictes et de dépréciation et ses options qui ne sont pas encore actives, et Psalm au niveau 1, ex-PS1 et PS2)"),
    ("(lots NAV-2 à NAV-5)", "(L86, ex-NAV-2 à NAV-5)"),
    (", double authentification des propriétaires et administrateurs ;", " ;"),
]), mention(["S246", "S270"]))], ["S246", "S270"], "la double authentification à l'étape 15 : elle est à l'étape 1")

construire(NOM, ops, None, [
    "l. 10 (« Factures d'achat (saisie, API) », étape faite) n'est visée par aucun élément ; laissée telle quelle.",
    "S251 : le texte de la synthèse disait « les autres services extérieurs ne se font pas » ; `outillage.md` les tient ouverts, donc « restent hors de PILIQI tant que l'éditeur ne les a pas acceptés ».",
    "S270 : FOURNISSEURS-SOCIETE et TVA27 notés « fait » d'après l'historique du dépôt (commits du lot et fusion de TVA27).",
])

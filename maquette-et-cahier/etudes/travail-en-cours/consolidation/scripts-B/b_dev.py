import sys
sys.path.insert(0, "/tmp/claude-0/s/776445562285/scratchpad/consolidation/scripts-B")
from lib import construire, lire, mention, add_mention, sub

NOM = "developpement.md"
A = lire(NOM)
L = lambda n: A[n - 1]

ops = {}
apres = {}

# S267 : ce que veut dire « prévenir l'éditeur »
apres[30] = [([
    "  - « Prévenir l'éditeur » veut dire : une alerte dans l'espace de l'éditeur, aux opérateurs de garde, et un e-mail à "
    "l'adresse d'alerte de l'éditeur (variable d'environnement), sans aucune donnée d'une personne, seulement la nature du "
    "contrôle, l'identifiant interne de la société touchée et l'instant (voir « Administration de l'éditeur ») "
    + mention(["S267"]) + "."
], ["S267"])]

# S191 : la règle générale des tables de totaux dit l'exception (contradiction, hors du `ou` de la synthèse)
ops[39] = ("repl", [add_mention(sub(L(39), [(
    "est une table d'établissement (`BelongsToEtablissement`, clés composées) ;",
    "est une table d'établissement (`BelongsToEtablissement`, clés composées), sauf `totaux_temps_jour`, table du cabinet (`BelongsToSociete`, ci-dessous, « `totaux_temps_jour` (table du cabinet ») ;")]),
    mention(["S191"]))], ["S191"], "rien : seule l'exception de `totaux_temps_jour` s'ajoute")

# S191 : clés de totaux_temps_jour
ops[60] = ("repl", [add_mention(sub(L(60), [(
    "`totaux_temps_jour` (établissement de facturation du dossier, jour, dossier visé par (societe_id, dossier_id), membre visé par (societe_id, user_id), mission visée par (societe_id, mission_id)) : minutes saisies ; à chaque saisie, correction ou retrait d'un temps passé ; le changement de l'établissement de facturation d'un dossier y déplace ses lignes dans sa transaction ;",
    "`totaux_temps_jour` (table du cabinet, `BelongsToSociete` ; jour, dossier visé par (societe_id, dossier_id), mission visée par (societe_id, dossier_id, mission_id), membre visé par (societe_id, user_id)) : minutes saisies ; à chaque saisie, correction ou retrait d'un temps passé ; sans établissement, aucune ligne ne se déplace ;",
)]), mention(["S191"]))], ["S191"],
    "la colonne de l'établissement de facturation, le déplacement des lignes au changement de cet établissement, et la clé (societe_id, mission_id)")

# S003 : pas de transfert entre établissements
ops[76] = ("repl", [add_mention(sub(L(76), [(
    "comptage, casse, transfert, import et cession", "comptage, casse, import et cession")]), mention(["S003"]))],
    ["S003"], "le mot « transfert » : aucun transfert de marchandises entre établissements")

# S250 : l'API ne se fait pas
for n in range(103, 110):
    ops[n] = ("drop", ["S250"], None,
              "les index et lectures de l'API et des webhooks : l'API publique ne se fait pas (décision de l'éditeur du 15/12/2026)")

# S251 : le paiement en ligne est accepté
ops[110] = ("repl", [add_mention(sub(L(110), [(
    "Paiement en ligne, si le paiement en ligne est accepté (voir", "Paiement en ligne (voir")]), mention(["S251"]))],
    ["S251"], "« si le paiement en ligne est accepté »")

# S252 : compte Stripe de la société, compteur par établissement (texte du rapport, point G5-23)
M252 = mention(["S252"])
ops[111] = ("repl", [
    "    - les paiements en ligne et leurs contre-passations entrent dans `totaux_encaissements_jour`, mode « Paiement en ligne », "
    "vendeur vide, écrits par l'action de paiement et celle de la contre-passation " + M252 + " ;",
    ("    - `comptes_paiement_en_ligne` est une table de la société (`BelongsToSociete`) : un compte par ligne, son `etablissement_id` "
     "vide pour le compte de la société, rempli pour le compte propre d'un établissement, visé par (societe_id, etablissement_id) ; "
     "unicité (societe_id, identifiant Stripe) et unicité partielle (societe_id) du seul compte de la société non coupé " + M252 + " ;",
     [], [111], ["S252"]),
    ("    - `paiements_en_ligne_a_verser` (établissement, compte visé par (societe_id, compte_id)) est une table de l'établissement "
     "(`BelongsToEtablissement`) : nombre et total des paiements reçus pas encore versés, écrits dans la transaction de chaque "
     "paiement reçu, de chaque contestation et de chaque versement notifié, jamais recomptés ; un écran d'un établissement ne lit "
     "que sa ligne et l'état du compte (branché ou non), jamais l'identifiant Stripe ni les autres établissements ; "
     "`app:verifier-isolation` contrôle les deux tables " + M252 + " ;",
     [], [111], ["S252"]),
], ["S252"], "« le nombre et le total des paiements reçus pas encore versés de chaque établissement se tiennent sur la ligne de son compte »")

ops[114] = ("repl", [add_mention(sub(L(114), [(
    "filtrée par elle et par l'établissement de son compte,",
    "filtrée par elle, puis par l'établissement du passage ou du paiement qu'elle nomme,")]), M252)],
    ["S252"], "« par l'établissement de son compte » : le compte est celui de la société")

# S250 : rien à révoquer de l'API après une violation
ops[143] = ("drop", ["S250"], None, "la révocation des jetons de l'API et des adresses de webhook : l'API ne se fait pas")

# S251 : comptes Stripe à reconnecter après une violation
ops[144] = ("repl", [add_mention(sub(L(144), [(
    "  - Si le paiement en ligne est accepté (voir « Intégrations et paiement en ligne »), elle passe aussi « à reconnecter » les comptes de paiement en ligne de chaque société touchée, une société à la fois, pour que le propriétaire en change les secrets (décision de Claude du 13/12/2026).",
    "  - Elle passe aussi « à reconnecter » les comptes de paiement en ligne de chaque société touchée, une société à la fois, pour que le propriétaire en change les secrets (voir « Intégrations et paiement en ligne ») (décision de Claude du 13/12/2026).")]),
    mention(["S251"]))], ["S251"], "« Si le paiement en ligne est accepté »")

notes = [
    "l. 39 (« Chaque table de totaux est une table d'établissement ») n'est visée par aucun élément, mais contredisait S191 (`totaux_temps_jour`, table du cabinet) : l'exception y est ajoutée, avec la mention S191 ; signalé dans le compte rendu.",
    "S250 : l'élément ne visait que l. 103, 107 à 109 et 143 ; ses sous-lignes 104 à 106 tombent avec lui.",
]
construire(NOM, ops, apres, notes)

"""Montants des données fixes de la vague B (règles a38cd995), en centimes entiers, arrondis une fois au centime.

Repris de carte/travail-propositions/calcul_carte.py, sans la fonction « Paiement par lien », passée au forfait
(abonnements-formules.md l. 20 et l. 26) : huit fonctions (l. 19), plafond de 79 € HT (l. 54), options (l. 33),
15 % de moins à l'année hors la commission (l. 48), commission de 0,22 € TTC retenue par Stripe, la même dans tous les territoires
(commission-paiement-en-ligne.md l. 22), HT et TVA tirés de la retenue (l. 24), rien à rendre.
Lancer : python3 -I calcul_vague_b.py ; écrit calculs-vague-b.json à côté.
Chaque cas a un identifiant (champ « cas ») que les lots citent dans « calcul ».
"""
import json
import os
from decimal import Decimal, ROUND_HALF_UP, ROUND_CEILING

FORFAIT = 1300
FONCTIONS = {
    "TVA en temps réel": 800, "Charges": 800, "Chiffres clés": 500, "Trésorerie": 500,
    "Stockage": 500, "Devis en ligne": 800, "Comptabilité": 1500, "Votre comptable": 1500,
}
TOUTES = list(FONCTIONS)
PLAFOND = 7900
ETAB = 2000
COMPTE = 500
FACTURE_EN_PLUS = 20
AU_DELA = 30
COMMISSION_TTC = 22
TAUX = {"20 %": Decimal("0.20"), "8,5 %": Decimal("0.085"), "hors TVA": Decimal("0")}


def arrondi(x):
    return int(Decimal(x).quantize(Decimal("1"), rounding=ROUND_HALF_UP))


def prorata(prix, jours, jours_mois):
    return arrondi(Decimal(prix) * jours / jours_mois)


def mois(cas, nom, jours_mois, fonctions, etabs=(), comptes_en_plus=0, factures_en_plus=0, au_dela=0,
         taux_siege="20 %", ajouts=(), jours_societe=None, plafond=PLAFOND):
    """fonctions : prises tout le mois ; ajouts : [(fonction, premier_jour)] ;
    etabs : [(nom, jours, taux)] ; jours_societe : jours comptés de la société ;
    plafond : plafond du forfait et des fonctions, en centimes (79 € HT, abonnements-formules.md l. 54, ou un prix fictif annoncé)."""
    js = jours_mois if jours_societe is None else jours_societe
    lignes = []
    base = {}

    def ajoute(libelle, montant, taux):
        lignes.append((libelle, montant, taux))
        base[taux] = base.get(taux, 0) + montant

    ajoute("Forfait", prorata(FORFAIT, js, jours_mois), taux_siege)
    for f in fonctions:
        ajoute(f, prorata(FONCTIONS[f], js, jours_mois), taux_siege)
    for f, premier in ajouts:
        ajoute(f + f" (depuis le {premier})", prorata(FONCTIONS[f], js - premier + 1, jours_mois), taux_siege)
    somme = sum(m for _, m, _ in lignes)
    total_jours = 0
    depasse = False
    for j in range(1, js + 1):
        p = FORFAIT + sum(FONCTIONS[f] for f in fonctions) + sum(FONCTIONS[f] for f, d in ajouts if j >= d)
        depasse = depasse or p > plafond
        total_jours += min(p, plafond)
    plafonne = arrondi(Decimal(total_jours) / jours_mois)
    if depasse and somme > plafonne:
        ajoute("Plafond de %d € HT par mois" % (plafond // 100), plafonne - somme, taux_siege)
    for n, j, t in etabs:
        ajoute("Établissement en plus · " + n, prorata(ETAB, j, jours_mois), t)
    if comptes_en_plus:
        ajoute(f"Comptes en plus · {comptes_en_plus}", prorata(COMPTE * comptes_en_plus, js, jours_mois), taux_siege)
    if factures_en_plus:
        ajoute(f"Factures en plus · {factures_en_plus}", prorata(FACTURE_EN_PLUS * factures_en_plus, js, jours_mois), taux_siege)
    if au_dela:
        ajoute(f"Factures au-delà · {au_dela}", AU_DELA * au_dela, taux_siege)
    ht = sum(m for _, m, _ in lignes)
    tva = {t: arrondi(Decimal(b) * TAUX[t]) for t, b in base.items()}
    return {"cas": cas, "nom": nom, "lignes": lignes, "plafonne": plafonne, "somme_forfait_fonctions": somme,
            "bases": base, "tva": tva, "ht": ht, "tva_total": sum(tva.values()), "ttc": ht + sum(tva.values())}


def annee(cas, nom, mensuel_ht_par_taux):
    base = {t: arrondi(Decimal(v) * 12 * Decimal("0.85")) for t, v in mensuel_ht_par_taux.items()}
    tva = {t: arrondi(Decimal(b) * TAUX[t]) for t, b in base.items()}
    ht = sum(base.values())
    sans = sum(v * 12 for v in mensuel_ht_par_taux.values())
    return {"cas": cas, "nom": nom, "bases": base, "tva": tva, "ht": ht, "tva_total": sum(tva.values()),
            "ttc": ht + sum(tva.values()), "sans_remise": sans, "economie": sans - ht, "par_mois": arrondi(Decimal(ht) / 12)}


def simple(cas, nom, ht, taux="20 %"):
    t = arrondi(Decimal(ht) * TAUX[taux])
    return {"cas": cas, "nom": nom, "ht": ht, "tva_total": t, "ttc": ht + t}


def e(c):
    """Centimes écrits en euros ; None (montant que le cas ne calcule pas) reste None (null dans calculs-vague-b.json)."""
    if c is None:
        return None
    s = f"{abs(c) // 100:,}".replace(",", " ") + "," + f"{abs(c) % 100:02d}"
    return ("−" if c < 0 else "") + s + " €"


cas = []
ME = dict(fonctions=TOUTES, comptes_en_plus=12, factures_en_plus=180)
cas.append(mois("ME-DEC", "Mobile Express · décembre 2027 prévu (N24.1)", 31,
                etabs=[("MTR", 31, "20 %"), ("VIN", 31, "20 %"), ("SDE", 31, "8,5 %"), ("CAY", 31, "hors TVA")], **ME))
cas.append(mois("ME-NOV", "Mobile Express · facture de novembre 2027, 000012 (N24.6)", 30,
                etabs=[("MTR", 30, "20 %"), ("VIN", 30, "20 %"), ("CRS", 30, "20 %"), ("SDE", 19, "8,5 %"), ("CAY", 29, "hors TVA")],
                au_dela=14, **ME))
cas.append(mois("ME-OCT", "Mobile Express · facture d'octobre 2027, 000010 (CRS compté deux fois)", 31,
                etabs=[("MTR", 31, "20 %"), ("VIN", 31, "20 %"), ("CRS", 31, "20 %"), ("CRS (en double)", 31, "20 %")], **ME))
cas.append(mois("ME-30J", "Mobile Express · factures de juin à septembre 2027, mois de 30 jours", 30,
                etabs=[("MTR", 30, "20 %"), ("VIN", 30, "20 %"), ("CRS", 30, "20 %")], **ME))
cas.append(mois("ME-31J", "Mobile Express · factures de juin à septembre 2027, mois de 31 jours", 31,
                etabs=[("MTR", 31, "20 %"), ("VIN", 31, "20 %"), ("CRS", 31, "20 %")], **ME))
cas.append(mois("ME-130", "Mobile Express · après le retrait à venir à 130 factures (110 en plus)", 31,
                etabs=[("MTR", 31, "20 %"), ("VIN", 31, "20 %"), ("SDE", 31, "8,5 %"), ("CAY", 31, "hors TVA")],
                **dict(ME, factures_en_plus=110)))
cas.append(mois("ME-SANS-DEVIS", "Mobile Express · après le retrait de « Devis en ligne » (C06), à partir du 01/01/2028", 31,
                etabs=[("MTR", 31, "20 %"), ("VIN", 31, "20 %"), ("SDE", 31, "8,5 %"), ("CAY", 31, "hors TVA")],
                **dict(ME, fonctions=[f for f in TOUTES if f != "Devis en ligne"])))
# Retrait de « Stockage » confirmé le 03/12/2027, effet le 01/01/2028 (abonnements-formules.md l. 43 et l. 56) : sans elle, le forfait
# et les sept autres fonctions font 77,00 €, sous le plafond de 79 € : 2,00 € de moins par mois, la ligne du plafond disparaissant.
cas.append(mois("ME-SANS-STOCKAGE", "Mobile Express · après le retrait de « Stockage », à partir du 01/01/2028 (W30-RETRAIT-STOCKAGE)", 31,
                etabs=[("MTR", 31, "20 %"), ("VIN", 31, "20 %"), ("SDE", 31, "8,5 %"), ("CAY", 31, "hors TVA")],
                **dict(ME, fonctions=[f for f in TOUTES if f != "Stockage"])))
# Retrait de « Votre comptable » confirmé le 03/12/2027, effet le 01/01/2028 (abonnements-formules.md l. 45, W30-RETRAIT-VC) : le forfait
# et les sept autres fonctions font 67,00 €, sous le plafond : 12,00 € de moins par mois.
cas.append(mois("ME-SANS-VC", "Mobile Express · après le retrait de « Votre comptable », à partir du 01/01/2028 (W30-RETRAIT-VC)", 31,
                etabs=[("MTR", 31, "20 %"), ("VIN", 31, "20 %"), ("SDE", 31, "8,5 %"), ("CAY", 31, "hors TVA")],
                **dict(ME, fonctions=[f for f in TOUTES if f != "Votre comptable"])))
# Prix fictif annoncé : le plafond passe de 79 à 84 € HT (« Prix fictif », N24.1-abonnement-prix-annonce, EM24.11, N24.8) ; le forfait et
# les huit fonctions (82 €) passent sous ce plafond : la ligne du plafond disparaît, 3,00 € de plus (calcul complet, abonnements-formules.md l. 54).
cas.append(mois("ME-PRIX-FICTIF", "Mobile Express · décembre 2027 au plafond fictif de 84 € HT (N24.1-abonnement-prix-annonce, EM24.11, N24.8)", 31,
                etabs=[("MTR", 31, "20 %"), ("VIN", 31, "20 %"), ("SDE", 31, "8,5 %"), ("CAY", 31, "hors TVA")], plafond=8400, **ME))
# baisse par mois que dit la confirmation du retrait (« 2,00 € de moins », « 12,00 € de moins ») : décembre 2027 prévu moins le mois sans
# la fonction retirée
for c_ in cas:
    if c_["cas"] in ("ME-SANS-STOCKAGE", "ME-SANS-VC", "ME-SANS-DEVIS"):
        c_["de_moins"] = cas[0]["ht"] - c_["ht"]
cas.append(annee("ME-ANNEE", "Mobile Express · passer à l'année (N24.13)", cas[0]["bases"]))
AM = dict(fonctions=TOUTES, comptes_en_plus=3)
cas.append(mois("AM-SEP", "Atelier Morel · facture de septembre 2027, 000009", 30, **AM))
cas.append(mois("AM-OCT", "Atelier Morel · facture d'octobre 2027, 000010", 31, **AM))
cas.append(mois("AM-NOV", "Atelier Morel · facture de novembre 2027, 000011, 13 jours", 30, jours_societe=13, **AM))
cas.append(mois("BQ-BRASSERIE-MOIS", "Brasserie du Quai · par mois", 31, fonctions=TOUTES,
                etabs=[("2e établissement", 31, "20 %")], comptes_en_plus=2))
cas.append(mois("BQ-BRASSERIE-1RE", "Brasserie du Quai · 1re facture, du 06/12 au 31/12/2027", 31, fonctions=TOUTES,
                etabs=[("2e établissement", 26, "20 %")], comptes_en_plus=2, jours_societe=26))
# Premières étapes de Brasserie du Quai, avant toute case cochée (N24.11, carte C13 : « aucune cochée ») : le forfait seul, l'établissement
# en plus et 2 comptes en plus (3 comptes, dont 1 compris) ; le total montré suit les cases (questions.md Q62).
cas.append(mois("BQ-ETAPES", "Brasserie du Quai · premières étapes, aucune fonction cochée (N24.11)", 31, fonctions=[],
                etabs=[("2e établissement", 31, "20 %")], comptes_en_plus=2))
BQ = ["Devis en ligne", "TVA en temps réel", "Charges", "Chiffres clés", "Trésorerie"]
cas.append(mois("BDQ-SANS-VC-MOIS", "Boulangerie des Quais · sans « Votre comptable », par mois", 31, fonctions=BQ,
                etabs=[("Villeurbanne", 31, "20 %")]))
cas.append(mois("BDQ-SANS-VC-1RE", "Boulangerie des Quais · sans « Votre comptable », 1re facture du 06/12 au 31/12/2027", 31,
                fonctions=BQ, etabs=[("Villeurbanne", 26, "20 %")], jours_societe=26))
cas.append(mois("BDQ-VC-MOIS", "Boulangerie des Quais · avec « Votre comptable », par mois", 31, fonctions=BQ + ["Votre comptable"],
                etabs=[("Villeurbanne", 31, "20 %")]))
cas.append(mois("BDQ-VC-1RE", "Boulangerie des Quais · avec « Votre comptable », 1re facture du 06/12 au 31/12/2027", 31,
                fonctions=BQ + ["Votre comptable"], etabs=[("Villeurbanne", 26, "20 %")], jours_societe=26))
cas.append(mois("BDQ-AJOUT-VC", "Boulangerie des Quais · « Votre comptable » ajoutée le 16/12/2027 (C18, C28)", 31, fonctions=BQ,
                ajouts=[("Votre comptable", 16)], etabs=[("Villeurbanne", 31, "20 %")]))
# EI Studio Marchal : l'exemple de la règle du plafond (abonnements-formules.md l. 54) : toutes les fonctions sauf
# « Trésorerie » (77 €) tout le mois de novembre (30 jours), « Trésorerie » ajoutée le 16/11 ; décembre : les huit (82 €).
SM = [f for f in TOUTES if f != "Trésorerie"]
cas.append(mois("SM-NOV", "Studio Marchal · novembre 2027, « Trésorerie » ajoutée le 16/11 (C02, exemple de la règle)", 30,
                fonctions=SM, ajouts=[("Trésorerie", 16)]))
cas.append(mois("SM-DEC", "Studio Marchal · décembre 2027, les huit fonctions", 31, fonctions=TOUTES))
# Fenêtre C02 : Studio Marchal le 16/11/2027, sept fonctions prises (77 €), « Trésorerie » coûte ce jour-là 2,00 € de plus,
# le forfait et les fonctions passant à 79,00 € HT, plafond atteint (abonnements-formules.md l. 30 et l. 54).
avant_c02 = FORFAIT + sum(FONCTIONS[f] for f in SM)
apres_c02 = min(avant_c02 + FONCTIONS["Trésorerie"], PLAFOND)
c = simple("SM-FENETRE", "Studio Marchal · fenêtre du 16/11/2027 : sept fonctions, puis « Trésorerie » cochée (C02)", apres_c02)
c["avant"] = avant_c02
c["de_plus"] = apres_c02 - avant_c02
cas.append(c)
# SAS Maison Ferrand : 199,70 € TTC dans la maquette (N25.16) ; à la carte, 2 comptes de plus payés (la Complète en comprenait 3, le forfait 1),
# repris du calcul de la carte (carte/travail-propositions/calcul_carte.py) : 2 × 5,00 € HT et leur TVA à 20 %.
mf = 19970 + 2 * COMPTE + arrondi(Decimal(2 * COMPTE) * Decimal("0.2"))
# Seul le TTC se montre (vue du mois de l'éditeur) : le HT et la TVA de cette facture ne se calculent pas ici (null), faute de ses lignes.
cas.append({"cas": "MF-NOV", "nom": "Maison Ferrand · facture de novembre 2027 (vue du mois, TTC seul)", "ht": None, "tva_total": None, "ttc": mf})
cas.append(mois("AL-MOIS", "Atelier Lemoine · forfait seul, par mois", 31, fonctions=[]))
cas.append(annee("HT-ANNEE", "Hôtel des Tilleuls · facture de l'année, du 06/02/2027", {"20 %": PLAFOND}))
# N24.6 : la même facture ligne par ligne : chaque ligne au prix d'un mois × 12, la ligne du plafond ramenant le forfait et les huit
# fonctions à 79 € × 12 (abonnements.md l. 45) ; la remise de 15 % vient ensuite.
lignes_annee = [("Forfait", FORFAIT * 12, "20 %")] + [(f, FONCTIONS[f] * 12, "20 %") for f in TOUTES]
somme_annee = sum(m for _, m, _ in lignes_annee)
lignes_annee.append(("Plafond de 79 € HT par mois", PLAFOND * 12 - somme_annee, "20 %"))
ht_annee = sum(m for _, m, _ in lignes_annee)
assert ht_annee == cas[-1]["sans_remise"] and arrondi(Decimal(ht_annee) * Decimal("0.85")) == cas[-1]["ht"]
cas.append({"cas": "HT-ANNEE-LIGNES", "nom": "Hôtel des Tilleuls · facture de l'année, ligne par ligne, N24.6", "lignes": lignes_annee,
            "bases": {"20 %": cas[-1]["bases"]["20 %"]}, "tva": cas[-1]["tva"], "ht": cas[-1]["ht"], "tva_total": cas[-1]["tva_total"],
            "ttc": cas[-1]["ttc"], "somme_forfait_fonctions": somme_annee, "plafonne": PLAFOND * 12})
h = arrondi(Decimal(FACTURE_EN_PLUS * 30) * 12 * Decimal("0.85") * 65 / 365)
c = simple("HT-HAUSSE", "Hôtel des Tilleuls · hausse du 03/12/2027 à 50 factures (30 en plus), 65 jours sur 365", h)
c["par_an"] = arrondi(Decimal(FACTURE_EN_PLUS * 30) * 12 * Decimal("0.85"))
cas.append(c)
cas.append(annee("HT-ANNEE-APRES", "Hôtel des Tilleuls · à l'année après la hausse", {"20 %": PLAFOND + FACTURE_EN_PLUS * 30}))
# forfait propre : 190,00 € HT, 5 établissements en plus, 9 comptes dont 1 compris (le forfait propre ne fixe pas les comptes compris,
# administration-de-l-editeur.md l. 32 ; le forfait : 1 compte en plus de celui du propriétaire, abonnements-formules.md l. 19 ; questions.md Q53)
cas.append(simple("LR-MOIS", "Logistique Rivage · forfait propre, par mois (9 comptes, dont 1 compris)", 19000 + 5 * ETAB + 8 * COMPTE))
cas.append(mois("TM-NOV", "Troc Multimédia · facture du 01 au 15/11/2027 (E24.10)", 30, fonctions=TOUTES, comptes_en_plus=3, jours_societe=15))


def page(fonctions=(), etabs=1, comptes=1, factures_en_plus=0):
    f = FORFAIT + sum(FONCTIONS[x] for x in fonctions)
    return min(f, PLAFOND) + (etabs - 1) * ETAB + (comptes - 1) * COMPTE + factures_en_plus * FACTURE_EN_PLUS


for ident, nom, kw in [("SP-FORFAIT", "forfait seul", {}), ("SP-3ETAB", "3 établissements", {"etabs": 3}),
                       ("SP-2ETAB", "ramené à 2 établissements", {"etabs": 2}),
                       ("SP-TOUTES", "toutes les fonctions", {"fonctions": TOUTES}),
                       ("SP-TOUTES-30", "toutes les fonctions et 30 factures en plus", {"fonctions": TOUTES, "factures_en_plus": 30})]:
    cas.append(simple(ident, "Page publique · " + nom, page(**kw)))
cas.append(annee("SP-ANNEE", "Page publique · toutes les fonctions à l'année", {"20 %": page(fonctions=TOUTES)}))

# Commission de chaque paiement en ligne (commission-paiement-en-ligne.md l. 22) : 0,22 € TTC retenus par Stripe, la même somme dans
# tous les territoires ; le prix unitaire HT d'une ligne est la somme retenue ÷ (1 + taux), à six décimales (l. 24).
TERR = [("métropole et Corse", Decimal("0.20")), ("Guadeloupe, Martinique et La Réunion", Decimal("0.085")),
        ("Guyane, Mayotte, Saint-Martin, Saint-Barthélemy et Saint-Pierre-et-Miquelon", Decimal("0"))]


def ht_de_la_retenue(retenu, taux):
    """HT et TVA tirés de la retenue (commission-paiement-en-ligne.md l. 24) : le HT est le plus haut B, en centimes, tel que
    B + arrondi(B × taux) ne dépasse pas R ; la TVA est R − B."""
    b = int(Decimal(retenu) / (1 + taux)) + 2
    while b + arrondi(Decimal(b) * taux) > retenu:
        b -= 1
    return b, retenu - b


def prix_unitaire_ht(taux):
    q = (Decimal(COMMISSION_TTC) / 100 / (1 + taux)).quantize(Decimal("0.000001"), rounding=ROUND_HALF_UP)
    return str(q).replace(".", ",") + " €"


commission = []
for nom, t in TERR:
    commission.append({"territoire": nom, "somme_retenue_ttc": e(COMMISSION_TTC), "prix_unitaire_ht_d_une_ligne": prix_unitaire_ht(t)})

# Montants dérivés des cas ci-dessus, que montrent les pages de la vague B (reste dû, avoir, totaux d'un état).
par_cas = {c["cas"]: c for c in cas}
av = simple("ME-AVOIR-11", "Mobile Express · avoir 000011 (CRS compté deux fois en octobre)", -2000)
cas.append(av)
cas.append({"cas": "ME-RESTE", "nom": "Mobile Express · reste dû : octobre 000010 moins l'avoir 000011 (N24.9, N24-confirmation, E24.6)",
            "ht": par_cas["ME-OCT"]["ht"] + av["ht"], "tva_total": par_cas["ME-OCT"]["tva_total"] + av["tva_total"],
            "ttc": par_cas["ME-OCT"]["ttc"] + av["ttc"]})
cas.append({"cas": "AM-TOTAL", "nom": "Atelier Morel · reste dû : septembre + octobre + novembre (13 jours)",
            "ht": sum(par_cas[k]["ht"] for k in ("AM-SEP", "AM-OCT", "AM-NOV")),
            "tva_total": sum(par_cas[k]["tva_total"] for k in ("AM-SEP", "AM-OCT", "AM-NOV")),
            "ttc": sum(par_cas[k]["ttc"] for k in ("AM-SEP", "AM-OCT", "AM-NOV"))})
cas.append({"cas": "HT-ETAT", "nom": "Hôtel des Tilleuls · état de l'année au 03/12/2027 : année payée et hausse (N24.1-abonnement-a-l-annee)",
            "ht": par_cas["HT-ANNEE"]["ht"] + par_cas["HT-HAUSSE"]["ht"],
            "tva_total": par_cas["HT-ANNEE"]["tva_total"] + par_cas["HT-HAUSSE"]["tva_total"],
            "ttc": par_cas["HT-ANNEE"]["ttc"] + par_cas["HT-HAUSSE"]["ttc"]})
assert par_cas["HT-ANNEE-APRES"]["ht"] % 12 == 0 and par_cas["HT-ANNEE"]["ht"] % 12 == 0
cas.append({"cas": "HT-PAR-MOIS", "nom": "Hôtel des Tilleuls · prix par mois payé à l'année, avant et après la hausse",
            "ht": par_cas["HT-ANNEE-APRES"]["ht"] // 12, "tva_total": None, "ttc": None, "avant": par_cas["HT-ANNEE"]["ht"] // 12,
            "de_plus": par_cas["HT-ANNEE-APRES"]["ht"] // 12 - par_cas["HT-ANNEE"]["ht"] // 12})

# Facture des commissions de novembre 2027 de SAS Mobile Express (données fixes de la vague B) : 42 paiements en métropole,
# 10 à Saint-Denis (La Réunion, 8,5 %), 5 à Cayenne (Guyane, sans TVA). Pour chaque taux, R est ce que Stripe a retenu sur ses lignes
# (paiements × 0,22 €) ; HT et TVA tirés de R ; le montant HT de chaque ligne est la différence de deux cumuls, le cumul des k premières
# lignes valant arrondi(HT du taux × retenues de ces k lignes ÷ R) (commission-paiement-en-ligne.md l. 23 et l. 24) ; TTC = retenu.
def lignes_du_taux(ht, nb):
    """Montants HT des lignes d'un taux (toutes à 0,22 € retenus) : {montant : nombre de lignes}."""
    out = {}
    avant = 0
    for k in range(1, nb + 1):
        cumul = arrondi(Decimal(ht) * k / nb)
        out[e(cumul - avant)] = out.get(e(cumul - avant), 0) + 1
        avant = cumul
    assert avant == ht
    return out


def commissions(nom_cas, nom, nombres):
    """Facture des commissions d'un mois : nombres = [(taux affiché, paiements, taux décimal)] ; HT et TVA de chaque taux tirés de ce que
    Stripe a retenu sur ses lignes (l. 24) ; TTC = retenu, rien à rendre."""
    c_ = {"cas": nom_cas, "nom": nom, "taux": []}
    t_ht = t_tva = t_ret = 0
    for t, nb, taux in nombres:
        ret = COMMISSION_TTC * nb
        ht, tva = ht_de_la_retenue(ret, taux)
        c_["taux"].append({"taux": t, "paiements": nb, "prix_unitaire_ht": prix_unitaire_ht(taux), "ht": e(ht), "tva": e(tva),
                           "ttc": e(ret), "retenu": e(ret), "montants_ht_des_lignes": lignes_du_taux(ht, nb)})
        t_ht += ht; t_tva += tva; t_ret += ret
    assert t_ht + t_tva == t_ret
    c_.update({"ht": t_ht, "tva_total": t_tva, "ttc": t_ret, "retenu": t_ret})
    return c_


NB = [("20 %", 42, Decimal("0.20")), ("8,5 %", 10, Decimal("0.085")), ("hors TVA", 5, Decimal("0"))]
cas.append(commissions("ME-COM-NOV", "Mobile Express · facture des commissions de novembre 2027 (42 + 10 + 5 paiements)", NB))
# Une seule commission de Montreuil (métropole, 20 %) : facture complémentaire des commissions de novembre 2027 (commission trouvée après
# l'émission de la facture du mois, l. 23 ; questions.md Q73) ; la même, remboursée par l'éditeur chez Stripe, fait l'avoir ME-AVOIR-COM.
cas.append(commissions("ME-COM-COMPL", "Mobile Express · facture complémentaire des commissions de novembre 2027 (1 paiement à Montreuil)",
                       [("20 %", 1, Decimal("0.20"))]))
# Avoir d'une commission remboursée par l'éditeur chez Stripe (commission-paiement-en-ligne.md l. 30 ; questions.md Q73) : une commission
# de Montreuil de la facture des commissions de novembre 2027, remboursée en entier (0,22 €) ; la TVA de l'avoir est celle que donne le
# calcul de la facture pour tout ce qui a été remboursé sur cette facture à ce taux (0,22 €), moins celle des avoirs précédents (aucun) ;
# son HT est le montant remboursé moins cette TVA ; déjà remboursé par Stripe, sans rien à payer ni crédit laissé.
ht_av, tva_av = ht_de_la_retenue(COMMISSION_TTC, Decimal("0.20"))
cas.append({"cas": "ME-AVOIR-COM", "nom": "Mobile Express · avoir d'une commission remboursée par l'éditeur (Montreuil, 0,22 €)",
            "ht": -ht_av, "tva_total": -tva_av, "ttc": -COMMISSION_TTC})


# Versements de Stripe de Mobile Express (questions.md Q56) : chaque versement porte ses paiements, les frais de Stripe et la commission de
# PILIQI retenue (integrations-et-paiement-en-ligne.md l. 48), soit le nombre de ses paiements × la somme retenue de leur territoire
# (commission-paiement-en-ligne.md l. 22, 0,22 € partout) ; le net versé (ligne du relevé de banque) et les paiements restent ceux de la maquette, le total
# retenu se partage entre les frais de Stripe et la commission. Nombre de paiements : données fixes (questions.md Q56).
def versement(nom_cas, nom, net, retenu_total, nombres, paiements=None):
    """net et retenu_total : le net versé et le total retenu (frais de Stripe et commission) que montre la maquette, en centimes ;
    nombres : [(taux affiché, paiements, taux décimal)] ; paiements : le total des paiements montré, contrôlé (net + retenu)."""
    if paiements is not None:
        assert paiements - retenu_total == net, nom_cas
    com = sum(COMMISSION_TTC * nb for _, nb, _ in nombres)
    com_ht = sum(ht_de_la_retenue(COMMISSION_TTC * nb, taux)[0] for _, nb, taux in nombres)
    frais = retenu_total - com
    assert frais > 0, nom_cas
    return {"cas": nom_cas, "nom": nom, "ht": com_ht, "tva_total": com - com_ht, "ttc": com,
            "versement": {"paiements": e(net + retenu_total), "nombre_de_paiements": sum(nb for _, nb, _ in nombres),
                          "frais_de_stripe": e(frais), "commission_de_piliqi": e(com), "net_verse": e(net),
                          "frais_et_commission": e(retenu_total)}}


M20 = ("20 %", Decimal("0.20"))
cas.append(versement("VERS-7Q2F-1202", "Mobile Express · Montreuil · versement du 02/12/2027 (6 paiements en métropole)", 139146, 2860,
                     [(M20[0], 6, M20[1])], paiements=142006))
cas.append(versement("VERS-9K4D-1130", "Mobile Express · Vincennes · versement du 30/11/2027 (2 paiements en métropole)", 67360, 1540,
                     [(M20[0], 2, M20[1])], paiements=68900))
cas.append(versement("VERS-4K9D-1206", "Mobile Express · compte de la société · versement du 06/12/2027 (Paris 2 paiements, Rennes 1)", 149487, 2353,
                     [(M20[0], 3, M20[1])], paiements=151840))
cas.append(versement("VERS-7Q2F-1125", "Mobile Express · Montreuil · versement du 25/11/2027 (4 paiements en métropole)", 84217, 1930,
                     [(M20[0], 4, M20[1])]))
cas.append(versement("VERS-7Q2F-1118", "Mobile Express · Montreuil · versement du 18/11/2027 (2 paiements en métropole)", 51500, 1180,
                     [(M20[0], 2, M20[1])]))

# Maison Ferrand, novembre 2027 : 25 paiements en métropole (données fixes, questions.md Q39)
cas.append(commissions("MF-COM-NOV", "Maison Ferrand · facture des commissions de novembre 2027 (25 paiements)",
                       [("20 %", 25, Decimal("0.20"))]))
# Totaux de novembre 2027 de l'onglet « Commissions » de l'éditeur : Mobile Express et Maison Ferrand
par_cas = {c["cas"]: c for c in cas}
cas.append({"cas": "COM-NOV-TOUTES", "nom": "Commissions de novembre 2027, toutes les sociétés (Mobile Express et Maison Ferrand) : "
            "somme retenue de `commissions_mois` (commission-paiement-en-ligne.md l. 29), chaque facture gardant son HT et sa TVA",
            "ht": par_cas["ME-COM-NOV"]["ht"] + par_cas["MF-COM-NOV"]["ht"],
            "tva_total": par_cas["ME-COM-NOV"]["tva_total"] + par_cas["MF-COM-NOV"]["tva_total"],
            "ttc": par_cas["ME-COM-NOV"]["ttc"] + par_cas["MF-COM-NOV"]["ttc"], "retenu": par_cas["ME-COM-NOV"]["retenu"] + par_cas["MF-COM-NOV"]["retenu"],
            "taux": [], "paiements": 42 + 10 + 5 + 25})

# Hôtel des Tilleuls, payée à l'année du 06/02/2027 au 05/02/2028 (365 jours) : factures comptées sur l'année payée
# (abonnements-formules.md l. 48 ; questions.md Q65). Nombre de l'année : 12 × 20 sans l'option ; la hausse du 03/12/2027 (de 20 à
# 50 factures par mois) ajoute (50 − 20) × 12 × jours qui restent, le jour de la hausse compris, ÷ jours de l'année payée, arrondi à la
# facture du dessus. Chaque facture au-delà du nombre de l'année : 0,30 € HT, sans remise, comptée à la fin de son mois.
JOURS_ANNEE_HT = 365
JOURS_RESTANT_HT = 29 + 31 + 5          # du 03/12/2027 au 05/02/2028, le jour de la hausse compris
NOMBRE_MOIS_AVANT, NOMBRE_MOIS_APRES = 20, 50
annee_avant = 12 * NOMBRE_MOIS_AVANT
de_plus = -(-(NOMBRE_MOIS_APRES - NOMBRE_MOIS_AVANT) * 12 * JOURS_RESTANT_HT // JOURS_ANNEE_HT)
annee_apres = annee_avant + de_plus
# factures comptées de l'année, données fixes (questions.md Q65)
COMPTEES = {"21/09/2027": 192, "26/10/2027": 241, "31/10/2027": 244, "30/11/2027": 251, "03/12/2027": 255, "07/01/2028": 290}
assert COMPTEES["21/09/2027"] * 10 >= annee_avant * 8 and COMPTEES["26/10/2027"] == annee_avant + 1
au_dela_oct = COMPTEES["31/10/2027"] - annee_avant
au_dela_nov = COMPTEES["30/11/2027"] - annee_avant - au_dela_oct
assert COMPTEES["03/12/2027"] <= annee_apres and COMPTEES["07/01/2028"] <= annee_apres


def facture_au_dela(nombre):
    ht = AU_DELA * nombre
    tva = arrondi(Decimal(ht) * TAUX["20 %"])
    return {"nombre": nombre, "ht": e(ht), "tva": e(tva), "ttc": e(ht + tva)}


cas.append({"cas": "HT-FACTURES-ANNEE", "nom": "Hôtel des Tilleuls · nombre de factures de l'année payée, avant et après la hausse du 03/12/2027",
            "ht": None, "tva_total": None, "ttc": None,
            "donnees": {"nombre_de_l_annee_avant": annee_avant, "de_plus_a_la_hausse": de_plus, "nombre_de_l_annee_apres": annee_apres,
                        "jours_restant": JOURS_RESTANT_HT, "jours_de_l_annee": JOURS_ANNEE_HT, "factures_comptees": COMPTEES,
                        "au_dela_octobre_2027": facture_au_dela(au_dela_oct), "au_dela_novembre_2027": facture_au_dela(au_dela_nov)}})

sortie = []
for c in cas:
    l = {"cas": c["cas"], "nom": c["nom"], "ht": e(c["ht"]), "tva": e(c["tva_total"]), "ttc": e(c["ttc"])}
    if "lignes" in c:
        l["lignes"] = [f"{a} : {e(m)} ({t})" for a, m, t in c["lignes"]]
        l["bases"] = {t: e(b) for t, b in c["bases"].items()}
        l["tva_par_taux"] = {t: e(v) for t, v in c["tva"].items()}
        l["forfait_et_fonctions_avant_plafond"] = e(c["somme_forfait_fonctions"])
        l["forfait_et_fonctions_plafonnes"] = e(min(c["somme_forfait_fonctions"], c["plafonne"]))
    if "economie" in c:
        l["sans_remise"] = e(c["sans_remise"])
        l["economie"] = e(c["economie"])
        l["bases"] = {t: e(b) for t, b in c["bases"].items()}
    if "par_an" in c:
        l["par_an"] = e(c["par_an"])
    if "par_mois" in c:
        l["par_mois"] = e(c["par_mois"])
    if "versement" in c:
        l["versement"] = c["versement"]
    if "retenu" in c:
        l["retenu_par_stripe"] = e(c["retenu"])
        l["par_taux"] = c["taux"]
        if "paiements" in c:
            l["paiements"] = c["paiements"]
    if "avant" in c:
        l["avant"] = e(c["avant"])
        l["de_plus"] = e(c["de_plus"])
    if "de_moins" in c:
        l["de_moins"] = e(c["de_moins"])
    if "donnees" in c:
        l["donnees"] = c["donnees"]
    sortie.append(l)
ici = os.path.dirname(os.path.abspath(__file__))
json.dump({"regles": "a38cd995", "cas": sortie, "commission": commission}, open(os.path.join(ici, "calculs-vague-b.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
for l in sortie:
    print(l["cas"], "|", l["ht"], "HT |", l["tva"], "TVA |", l["ttc"], "TTC |", l.get("economie", ""), l.get("par_an", ""))
for c in commission:
    print(c)

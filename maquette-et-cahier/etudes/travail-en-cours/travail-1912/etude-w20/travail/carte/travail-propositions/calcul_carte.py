"""Calcul des montants des données fixes de la carte (centimes entiers, arrondi une fois au centime).
Lancer : python3 -I calcul_carte.py ; écrit calculs.json à côté."""
import json
import os
from decimal import Decimal, ROUND_HALF_UP

FORFAIT = 1300
FONCTIONS = {
    "TVA en temps réel": 800, "Charges": 800, "Chiffres clés": 500, "Trésorerie": 500,
    "Stockage": 500, "Devis en ligne": 800, "Comptabilité": 1500, "Votre comptable": 1500,
    "Paiement par lien": 2000,
}
TOUTES = list(FONCTIONS)
PLAFOND = 7900
ETAB = 2000
COMPTE = 500
FACTURE_EN_PLUS = 20
AU_DELA = 30
TAUX = {"20 %": Decimal("0.20"), "8,5 %": Decimal("0.085"), "hors TVA": Decimal("0")}


def arrondi(x):
    return int(Decimal(x).quantize(Decimal("1"), rounding=ROUND_HALF_UP))


def prorata(prix, jours, jours_mois):
    return arrondi(Decimal(prix) * jours / jours_mois)


def mois(nom, jours_mois, fonctions, etabs=(), comptes_en_plus=0, factures_en_plus=0, au_dela=0, taux_siege="20 %", ajouts=(), jours_societe=None):
    """fonctions : prises tout le mois ; ajouts : [(fonction, premier_jour)] ;
    etabs : [(nom, jours, taux)] ; jours_societe : jours comptés de la société (suspension)."""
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
    # plafond jour par jour
    total_jours = 0
    depasse = False
    for j in range(1, js + 1):
        p = FORFAIT + sum(FONCTIONS[f] for f in fonctions) + sum(FONCTIONS[f] for f, d in ajouts if j >= d)
        depasse = depasse or p > PLAFOND
        total_jours += min(p, PLAFOND)
    plafonne = arrondi(Decimal(total_jours) / jours_mois)
    # la ligne du plafond n'existe que si au moins un jour compté dépasse 79 € (sinon : somme des lignes arrondies)
    if depasse and somme > plafonne:
        ajoute("Plafond de 79 € HT par mois", plafonne - somme, taux_siege)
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
    return {"nom": nom, "lignes": lignes, "plafonne": plafonne, "bases": base, "tva": tva,
            "ht": ht, "tva_total": sum(tva.values()), "ttc": ht + sum(tva.values())}


def annee(nom, mensuel_ht_par_taux):
    """Paiement à l'année : douze mois, moins 15 %, par taux (lignes du forfait et des options)."""
    base = {t: arrondi(Decimal(v) * 12 * Decimal("0.85")) for t, v in mensuel_ht_par_taux.items()}
    tva = {t: arrondi(Decimal(b) * TAUX[t]) for t, b in base.items()}
    ht = sum(base.values())
    sans = sum(v * 12 for v in mensuel_ht_par_taux.values())
    return {"nom": nom, "bases": base, "tva": tva, "ht": ht, "tva_total": sum(tva.values()),
            "ttc": ht + sum(tva.values()), "sans_remise": sans, "economie": sans - ht}


def e(c):
    s = f"{abs(c) // 100:,}".replace(",", " ") + "," + f"{abs(c) % 100:02d}"
    return ("−" if c < 0 else "") + s + " €"


cas = []
# SAS Mobile Express : les neuf fonctions, 13 comptes (12 en plus), 200 factures (180 en plus)
ME = dict(fonctions=TOUTES, comptes_en_plus=12, factures_en_plus=180)
cas.append(mois("Mobile Express · décembre 2027 prévu (N24.1)", 31, etabs=[("MTR", 31, "20 %"), ("VIN", 31, "20 %"), ("SDE", 31, "8,5 %"), ("CAY", 31, "hors TVA")], **ME))
cas.append(mois("Mobile Express · facture de novembre 2027, 000012 (N24.6)", 30, etabs=[("MTR", 30, "20 %"), ("VIN", 30, "20 %"), ("CRS", 30, "20 %"), ("SDE", 19, "8,5 %"), ("CAY", 29, "hors TVA")],
                au_dela=14, **ME))
cas.append(mois("Mobile Express · facture d'octobre 2027, 000010 (CRS compté deux fois)", 31, etabs=[("MTR", 31, "20 %"), ("VIN", 31, "20 %"), ("CRS", 31, "20 %"), ("CRS (en double)", 31, "20 %")], **ME))
cas.append(mois("Mobile Express · factures de juin à septembre 2027, mois de 30 jours", 30, etabs=[("MTR", 30, "20 %"), ("VIN", 30, "20 %"), ("CRS", 30, "20 %")], **ME))
cas.append(mois("Mobile Express · factures de juin à septembre 2027, mois de 31 jours", 31, etabs=[("MTR", 31, "20 %"), ("VIN", 31, "20 %"), ("CRS", 31, "20 %")], **ME))
ME130 = dict(ME, factures_en_plus=110)
cas.append(mois("Mobile Express · après la baisse à venir à 130 factures (110 en plus)", 31, etabs=[("MTR", 31, "20 %"), ("VIN", 31, "20 %"), ("SDE", 31, "8,5 %"), ("CAY", 31, "hors TVA")], **ME130))
dec = cas[0]
cas.append(annee("Mobile Express · passer à l'année (N24.13)", dec["bases"]))
# SAS Atelier Morel : les neuf fonctions, 4 comptes (3 en plus) ; suspendue le 14/11/2027 (la caisse est dans le forfait)
AM = dict(fonctions=TOUTES, comptes_en_plus=3)
cas.append(mois("Atelier Morel · facture de septembre 2027, 000009", 30, **AM))
cas.append(mois("Atelier Morel · facture d'octobre 2027, 000010", 31, fonctions=TOUTES, comptes_en_plus=3))
cas.append(mois("Atelier Morel · facture de novembre 2027, 000011, 13 jours", 30, fonctions=TOUTES, comptes_en_plus=3, jours_societe=13))
# SAS Brasserie du Quai : les neuf fonctions, 2 établissements (1 en plus), 3 comptes (2 en plus), validée le 06/12/2027 (les caisses sont dans le forfait)
cas.append(mois("Brasserie du Quai · par mois", 31, fonctions=TOUTES, etabs=[("2e établissement", 31, "20 %")], comptes_en_plus=2))
cas.append(mois("Brasserie du Quai · 1re facture, du 06/12 au 31/12/2027", 31, fonctions=TOUTES, etabs=[("2e établissement", 26, "20 %")], comptes_en_plus=2, jours_societe=26))
# SARL Boulangerie des Quais : Devis en ligne, TVA en temps réel, Charges, Chiffres clés, Trésorerie ; Villeurbanne en plus ; 1 compte compris (les caisses sont dans le forfait)
BQ = ["Devis en ligne", "TVA en temps réel", "Charges", "Chiffres clés", "Trésorerie"]
cas.append(mois("Boulangerie des Quais · sans « Votre comptable », par mois", 31, fonctions=BQ, etabs=[("Villeurbanne", 31, "20 %")]))
cas.append(mois("Boulangerie des Quais · sans « Votre comptable », 1re facture du 06/12 au 31/12/2027", 31, fonctions=BQ, etabs=[("Villeurbanne", 26, "20 %")], jours_societe=26))
cas.append(mois("Boulangerie des Quais · avec « Votre comptable », par mois", 31, fonctions=BQ + ["Votre comptable"], etabs=[("Villeurbanne", 31, "20 %")]))
cas.append(mois("Boulangerie des Quais · avec « Votre comptable », 1re facture du 06/12 au 31/12/2027", 31, fonctions=BQ + ["Votre comptable"], etabs=[("Villeurbanne", 26, "20 %")], jours_societe=26))
cas.append(mois("Boulangerie des Quais · « Votre comptable » ajoutée le 16/12/2027 (C18)", 31, fonctions=BQ, ajouts=[("Votre comptable", 16)], etabs=[("Villeurbanne", 31, "20 %")]))
# EI Studio Marchal : plafond atteint en cours de mois (C02, exemple de la règle)
SM = ["Charges", "Comptabilité", "Votre comptable", "Paiement par lien"]
cas.append(mois("Studio Marchal · novembre 2027, « TVA en temps réel » et « Trésorerie » ajoutées le 16/11", 30, fonctions=SM, ajouts=[("TVA en temps réel", 16), ("Trésorerie", 16)]))
cas.append(mois("Studio Marchal · décembre 2027", 31, fonctions=SM + ["TVA en temps réel", "Trésorerie"]))
# EI Atelier Lemoine : forfait seul
cas.append(mois("Atelier Lemoine · forfait seul, par mois", 31, fonctions=[]))
# SARL Hôtel des Tilleuls : les neuf fonctions, à l'année, 1 compte compris
cas.append(annee("Hôtel des Tilleuls · facture de l'année, du 06/02/2027", {"20 %": PLAFOND}))
# hausse en cours d'année : 30 factures en plus le 03/12/2027, 65 jours restants sur 365
h = arrondi(Decimal(FACTURE_EN_PLUS * 30) * 12 * Decimal("0.85") * 65 / 365)
cas.append({"nom": "Hôtel des Tilleuls · hausse du 03/12/2027 à 50 factures (30 en plus), 65 jours sur 365", "ht": h, "tva_total": arrondi(Decimal(h) * Decimal("0.2")), "ttc": h + arrondi(Decimal(h) * Decimal("0.2")),
            "par_an": arrondi(Decimal(FACTURE_EN_PLUS * 30) * 12 * Decimal("0.85"))})
# SARL Hôtel des Tilleuls à l'année après la hausse : forfait et fonctions (79) + 30 factures en plus (6), douze mois moins 15 %
cas.append(annee("Hôtel des Tilleuls · à l'année après la hausse (N24.1-abonnement-a-l-annee)", {"20 %": PLAFOND + FACTURE_EN_PLUS * 30}))
# SAS Logistique Rivage : forfait propre écrit (190 € HT, 1 établissement et 3 comptes compris), 6 établissements, 9 comptes
lr = 19000 + 5 * ETAB + 6 * COMPTE
cas.append({"nom": "Logistique Rivage · forfait propre, par mois", "ht": lr, "tva_total": arrondi(Decimal(lr) * Decimal("0.2")), "ttc": lr + arrondi(Decimal(lr) * Decimal("0.2"))})
# SARL Troc Multimédia : la Complète et 1 compte en plus (4 comptes en plus du propriétaire), partie le 15/11/2027 ;
# à la carte : les neuf fonctions (plafond atteint) et 3 comptes en plus, du 01 au 15/11/2027 (E24.10)
cas.append(mois("Troc Multimédia · facture du 01 au 15/11/2027 (E24.10)", 30, fonctions=TOUTES, comptes_en_plus=3, jours_societe=15))
# SAS Maison Ferrand : 199,70 € TTC dans la maquette (N25.16, caisse dans le forfait) ; à la carte, 2 comptes de plus payés (la Complète en comprenait 3, le forfait 1)
mf = 19970 + 2 * COMPTE + arrondi(Decimal(2 * COMPTE) * Decimal("0.2"))
cas.append({"nom": "Maison Ferrand · facture de novembre 2027 (vue du mois)", "ht": 0, "tva_total": 0, "ttc": mf})
# Calculateur de la page publique (SP8), sans plafond puis avec
def page(fonctions=(), etabs=1, comptes=1, factures_en_plus=0):
    f = FORFAIT + sum(FONCTIONS[x] for x in fonctions)
    return min(f, PLAFOND) + (etabs - 1) * ETAB + (comptes - 1) * COMPTE + factures_en_plus * FACTURE_EN_PLUS
for nom, kw in [("forfait seul", {}), ("3 établissements", {"etabs": 3}), ("ramené à 2 établissements", {"etabs": 2}),
                ("toutes les fonctions", {"fonctions": TOUTES}), ("toutes les fonctions et 30 factures en plus", {"fonctions": TOUTES, "factures_en_plus": 30})]:
    v = page(**kw)
    cas.append({"nom": "Page publique · " + nom, "ht": v, "tva_total": arrondi(Decimal(v) * Decimal("0.2")), "ttc": v + arrondi(Decimal(v) * Decimal("0.2"))})
cas.append(annee("Page publique · toutes les fonctions à l'année", {"20 %": page(fonctions=TOUTES)}))

sortie = []
for c in cas:
    l = {"nom": c["nom"], "ht": e(c["ht"]), "tva": e(c["tva_total"]), "ttc": e(c["ttc"])}
    if "lignes" in c:
        l["lignes"] = [f"{a} : {e(m)} ({t})" for a, m, t in c["lignes"]]
        l["bases"] = {t: e(b) for t, b in c["bases"].items()}
        l["tva_par_taux"] = {t: e(v) for t, v in c["tva"].items()}
    if "economie" in c:
        l["sans_remise"] = e(c["sans_remise"])
        l["economie"] = e(c["economie"])
        l["bases"] = {t: e(b) for t, b in c["bases"].items()}
    if "par_an" in c:
        l["par_an"] = e(c["par_an"])
    sortie.append(l)
json.dump(sortie, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "calculs.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for l in sortie:
    print(l["nom"], "|", l["ht"], "HT |", l["tva"], "TVA |", l["ttc"], "TTC", "|", l.get("economie", ""), l.get("par_an", ""))

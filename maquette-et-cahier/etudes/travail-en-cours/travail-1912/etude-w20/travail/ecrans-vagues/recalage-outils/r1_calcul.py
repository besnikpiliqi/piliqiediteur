"""Recalage a38cd995 : calcul_vague_b.py (commission de 0,22 € TTC, HT et TVA tirés de la retenue, rien à rendre)."""
import sys
F = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/ecrans-vagues/vague-b-outils/calcul_vague_b.py'
s = open(F, encoding='utf-8').read()


def rep(a, b, compte=1):
    global s
    if s.count(a) != compte:
        sys.exit('introuvable ou multiple (%d) : %r' % (s.count(a), a[:90]))
    s = s.replace(a, b)


rep('"""Montants des données fixes de la vague B (règles 348f0bf0)', '"""Montants des données fixes de la vague B (règles a38cd995)')
rep("15 % de moins à l'année hors la commission (l. 48), commission de 0,20 € HT et sommes retenues (commission-paiement-en-ligne.md l. 22).",
    "15 % de moins à l'année hors la commission (l. 48), commission de 0,22 € TTC retenue par Stripe, la même dans tous les territoires\n"
    "(commission-paiement-en-ligne.md l. 22), HT et TVA tirés de la retenue (l. 24), rien à rendre.")
rep("COMMISSION_HT = 20\n", "COMMISSION_TTC = 22\n")

# bloc des territoires
debut = s.index("# Commission de chaque paiement en ligne (commission-paiement-en-ligne.md l. 22)")
fin = s.index("# Montants dérivés des cas ci-dessus")
s = s[:debut] + '''# Commission de chaque paiement en ligne (commission-paiement-en-ligne.md l. 22) : 0,22 € TTC retenus par Stripe, la même somme dans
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

''' + s[fin:]

# facture des commissions de Mobile Express et fonction commissions
debut = s.index("# Facture des commissions de novembre 2027 de SAS Mobile Express")
fin = s.index("# Versements de Stripe de Mobile Express (questions.md Q56)")
s = s[:debut] + '''# Facture des commissions de novembre 2027 de SAS Mobile Express (données fixes de la vague B) : 42 paiements en métropole,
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


''' + s[fin:]

# versements
rep('''def retenue_par_paiement(taux):
    return int((Decimal(COMMISSION_HT) * (1 + taux)).quantize(Decimal("1"), rounding=ROUND_CEILING))


''', '')
rep('''    com_ht = sum(COMMISSION_HT * nb for _, nb, _ in nombres)
    com = sum(retenue_par_paiement(taux) * nb for _, nb, taux in nombres)
    frais = retenu_total - com
    assert frais > 0, nom_cas
    return {"cas": nom_cas, "nom": nom, "ht": com_ht, "tva_total": com - com_ht, "ttc": com,''',
    '''    com = sum(COMMISSION_TTC * nb for _, nb, _ in nombres)
    com_ht = sum(ht_de_la_retenue(COMMISSION_TTC * nb, taux)[0] for _, nb, taux in nombres)
    frais = retenu_total - com
    assert frais > 0, nom_cas
    return {"cas": nom_cas, "nom": nom, "ht": com_ht, "tva_total": com - com_ht, "ttc": com,''')
rep("# (commission-paiement-en-ligne.md l. 22) ; le net versé", "# (commission-paiement-en-ligne.md l. 22, 0,22 € partout) ; le net versé")

# total de toutes les sociétés : somme des deux factures
rep('''cas.append(commissions("COM-NOV-TOUTES", "Commissions de novembre 2027, toutes les sociétés (Mobile Express et Maison Ferrand)",
                       list(NB) + [("20 %", 25, Decimal("0.20"))]))''',
    '''par_cas = {c["cas"]: c for c in cas}
cas.append({"cas": "COM-NOV-TOUTES", "nom": "Commissions de novembre 2027, toutes les sociétés (Mobile Express et Maison Ferrand) : "
            "somme retenue de `commissions_mois` (commission-paiement-en-ligne.md l. 29), chaque facture gardant son HT et sa TVA",
            "ht": par_cas["ME-COM-NOV"]["ht"] + par_cas["MF-COM-NOV"]["ht"],
            "tva_total": par_cas["ME-COM-NOV"]["tva_total"] + par_cas["MF-COM-NOV"]["tva_total"],
            "ttc": par_cas["ME-COM-NOV"]["ttc"] + par_cas["MF-COM-NOV"]["ttc"], "retenu": par_cas["ME-COM-NOV"]["retenu"] + par_cas["MF-COM-NOV"]["retenu"],
            "taux": [], "paiements": 42 + 10 + 5 + 25})''')

# remise d'une hausse du taux : retirée (l. 24 : sans remise)
debut = s.index("# Remise d'une hausse légale du taux")
fin = s.index("sortie = []")
s = s[:debut] + s[fin:]

rep('''        l["retenu_par_stripe"] = e(c["retenu"])
        l["trop_retenu_a_rendre"] = e(c["trop_retenu"])
        l["par_taux"] = c["taux"]''', '''        l["retenu_par_stripe"] = e(c["retenu"])
        l["par_taux"] = c["taux"]
        if "paiements" in c:
            l["paiements"] = c["paiements"]''')
rep('''    if "remise" in c:
        l["remise_d_une_hausse_du_taux"] = e(c["remise"])
''', '')
rep('json.dump({"regles": "348f0bf0", "cas": sortie', 'json.dump({"regles": "a38cd995", "cas": sortie')
import re as _re
print([m.group(0) for m in _re.finditer(r'.{0,40}(?:COMMISSION_HT|[Tt]rop).{0,40}', s)])
open(F, 'w', encoding='utf-8').write(s)
print('ok')

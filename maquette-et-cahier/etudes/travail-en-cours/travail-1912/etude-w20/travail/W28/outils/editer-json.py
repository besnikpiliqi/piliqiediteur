import json, sys
p = sys.argv[1]
j = json.load(open(p, encoding="utf-8"))
vus = set()
for f in j["fonctions"]:
    n = f["fonction"]
    if n == "Acomptes":
        f["decision"] = "adapter"
        f["comment"] = "Un acompte désigne toujours le devis qu'il paie ; sans devis (question Q2), la provision sur honoraires désigne la lettre de mission du dossier, se propose dans « Honoraires à facturer » et donne une facture d'acompte (un reçu d'acompte à un particulier) que la facture de la période déduit."
        f["regles"] = ["documents-de-vente.md:109", "activites-et-limites.md:36"]
        vus.add(n)
    elif n == "Honoraires à facturer et honoraires complémentaires":
        f["comment"] = "Un honoraire de résultat (honoraire complémentaire lié à la réalisation d'un objectif fixé à l'avance) ne se propose ni ne se facture sur une mission de tenue, de révision ou d'attestation des comptes, ni sur une mission qui fixe l'assiette fiscale ou sociale du client ; un travail en plus, convenu par écrit, reste un honoraire de diligence et se facture toujours. Les règles disent « honoraires complémentaires » sans cette différence."
        f["loi"] = "Ordonnance n° 45-2138, art. 24, 4e alinéa (version en vigueur au 10/01/2022, à relire avant le code)."
        vus.add(n)
    elif n == "Rémunérations, associés et dividendes":
        f["loi"] = ""
        vus.add(n)
    elif n.startswith("Caisse au comptoir"):
        f["regles"] = ["caisse-et-clotures.md:17", "caisse-et-clotures.md:18", "activites-et-limites.md:37", "cabinets.md:24", "inscription-et-verification.md:67"]
        f["comment"] += " Ni la case « Caisse au comptoir » du lot W27, ni l'« À faire » « n'a pas de caisse », ni « Activer la caisse » ne se montrent à un cabinet."
        vus.add(n)
    elif n == "Fournisseurs (espace de la société)":
        f["regles"] = ["catalogue.md:89", "activites-et-limites.md:44"]
        vus.add(n)
    elif n.startswith("Tableau de bord de l'établissement"):
        f["regles"] = ["tableau-de-bord.md:17", "tableau-de-bord.md:33"]
        vus.add(n)
    elif n == "« À faire »":
        f["regles"] = ["tableau-de-bord.md:17", "tableau-de-bord.md:90"]
        vus.add(n)
    elif n == "Paiement en espèces":
        f["comment"] = "Aujourd'hui une espèce exige la caisse personnelle ouverte de qui la note. Recommandé : l'espèce se note sur la facture, comme un chèque, dans la limite légale, et entre dans la clôture automatique du jour, comme le propose le lot W27 pour tout établissement sans caisse (« Hors des caisses ») (question Q1)."
        vus.add(n)
    elif n.startswith("Équipe de l'établissement"):
        vus.add(n)
attendu = {"Acomptes", "Honoraires à facturer et honoraires complémentaires", "Rémunérations, associés et dividendes", "Fournisseurs (espace de la société)", "« À faire »", "Paiement en espèces"}
if not attendu <= vus:
    raise SystemExit("MANQUE %s" % (attendu - vus))
json.dump(j, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
open(p, "a", encoding="utf-8").write("\n")
print("json OK")

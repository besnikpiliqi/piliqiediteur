import json, sys
p = sys.argv[1]
j = json.load(open(p, encoding="utf-8"))
fix = {
  "Chantiers": ["activites-et-limites.md:32"],
  "Location": ["activites-et-limites.md:33"],
  "Hébergement": ["activites-et-limites.md:31"],
  "Restauration": ["activites-et-limites.md:30"],
  "Livre de police et objets d'occasion": ["activites-et-limites.md:29"],
}
for f in j["fonctions"]:
    if f["fonction"] in fix:
        f["regles"] = fix[f["fonction"]]
    f["regles"] = ["cabinet-hors-des-etablissements.md:15" if r == "cabinet-hors-des-etablissements.md:12" else r for r in f["regles"]]
    if f["fonction"].startswith("Lecture de la caisse et du stock"):
        f["regles"] = ["cabinet-hors-des-etablissements.md:15", "cabinet-hors-des-etablissements.md:18", "isolation-cabinets.md:23"]
    if f["fonction"].startswith("Équipe de l'établissement"):
        f["regles"] = ["equipe-du-cabinet.md:15", "activites-et-limites.md:43", "equipe-du-cabinet.md:58"]
    if f["fonction"] == "Devis":
        f["regles"] = ["equipe-du-cabinet.md:67", "devis.md:32", "devis.md:36", "abonnements-formules.md:21"]
json.dump(j, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
open(p, "a", encoding="utf-8").write("\n")

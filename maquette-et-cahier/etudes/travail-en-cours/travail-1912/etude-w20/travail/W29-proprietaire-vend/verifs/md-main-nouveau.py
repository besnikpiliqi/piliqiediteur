def nouveau_texte(depot, f):
    lignes = (depot / f).read_text(encoding="utf-8").split("\n")
    avant_n = len("\n".join(lignes))
    fins = []
    for e in entrees:
        if e["fichier"] != f:
            continue
        if e["ligne"] == "fin":
            fins.append(e["apres"])
        else:
            lignes[e["ligne"] - 1] = e["apres"]
    if fins:
        lignes = lignes[:-1] + fins + [""] if lignes[-1] == "" else lignes + fins
    return avant_n, len("\n".join(lignes))


def main():
    fichiers = []
    for e in entrees:
        if e["fichier"] not in fichiers:
            fichiers.append(e["fichier"])
    import subprocess
    depot = Path("/home/user/piliqiediteur")
    commit = subprocess.run(["git", "-C", str(depot), "rev-parse", "--short=8", "HEAD"], capture_output=True, text=True, check=True).stdout.strip()
    tailles = []
    marges = {}
    for f in fichiers:
        if not f.startswith(".claude/rules/"):
            continue
        avant_n, apres_n = nouveau_texte(depot, f)
        marges[f] = 40000 - apres_n
        if apres_n > 38000:
            tailles.append(f"`{f.replace('.claude/rules/', '')}` passe de {avant_n:,} à {apres_n:,}".replace(",", " "))
    tete = TETE.format(
        commit=commit,
        tailles=" ; ".join(tailles),
        n_r=len(remplacees),
        n_a=len(ajoutees),
        n_f=len(fichiers),
        fichiers=", ".join(f"`{f.replace('.claude/rules/', '')}`" for f in fichiers),
    )
    apres = APRES.format(
        n_r=len(remplacees),
        n_a=len(ajoutees),
        marge_cabinets=f"{marges['.claude/rules/cabinets.md']:,}".replace(",", " ") + " (`cabinets.md`)",
        marge_lois=f"{marges['.claude/rules/lois-a-relire.md']:,}".replace(",", " ") + " (`lois-a-relire.md`)",
    )
    corps = ["## Les lignes, une par une", ""]
    for e in entrees:
        corps.append(bloc(e))
    texte = tete + "\n" + SENS + "\n" + "\n".join(corps) + "\n" + apres
    (DOSSIER / "proposition.md").write_text(texte, encoding="utf-8")
    print(len(texte.split("\n")), "lignes écrites")


main()

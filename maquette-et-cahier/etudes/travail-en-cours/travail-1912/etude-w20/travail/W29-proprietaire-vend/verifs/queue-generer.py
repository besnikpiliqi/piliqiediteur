
def lignes_de(fichier):
    texte = (DEPOT / fichier).read_text(encoding="utf-8")
    return texte, texte.split("\n")


def main():
    erreurs = []
    sortie = []
    copies = {}
    for fichier, ligne, remplacements, entiere, raison in CHANGEMENTS:
        if fichier not in copies:
            texte, lignes = lignes_de(fichier)
            copies[fichier] = {"origine": texte, "lignes": list(lignes), "fins": [], "nb": len(lignes)}
        c = copies[fichier]
        if ligne == "fin":
            avant = ""
            apres = entiere
            c["fins"].append(apres)
        else:
            avant = c["lignes"][ligne - 1]
            if remplacements is not None:
                apres = avant
                for ancien, nouveau in remplacements:
                    n = apres.count(ancien)
                    if n != 1:
                        erreurs.append(f"{fichier}:{ligne} : « {ancien[:60]}… » trouvé {n} fois")
                        continue
                    apres = apres.replace(ancien, nouveau)
            else:
                apres = entiere
            # indentation et puce gardées
            retrait_avant = avant[: len(avant) - len(avant.lstrip(" "))]
            retrait_apres = apres[: len(apres) - len(apres.lstrip(" "))]
            if retrait_avant != retrait_apres:
                erreurs.append(f"{fichier}:{ligne} : indentation changée")
            if avant.lstrip().startswith("- ") != apres.lstrip().startswith("- "):
                erreurs.append(f"{fichier}:{ligne} : puce changée")
            if apres == avant:
                erreurs.append(f"{fichier}:{ligne} : rien ne change")
            c["lignes"][ligne - 1] = apres
        if "\n" in apres:
            erreurs.append(f"{fichier}:{ligne} : retour à la ligne dans « apres »")
        if "désormais" in apres.lower():
            erreurs.append(f"{fichier}:{ligne} : « désormais »")
        if apres.count("décision de Claude") > 1 and ligne != 103:
            pass
        sortie.append({"fichier": fichier, "ligne": ligne, "avant": avant, "apres": apres, "raison": raison})

    # contrôles sur la copie en mémoire
    for fichier, c in copies.items():
        lignes = c["lignes"]
        if c["fins"]:
            # le fichier finit par un saut de ligne : la dernière entrée vide reste en dernier
            if lignes and lignes[-1] == "":
                lignes = lignes[:-1] + c["fins"] + [""]
            else:
                lignes = lignes + c["fins"]
        nouveau = "\n".join(lignes)
        if len(lignes) != c["nb"] + len(c["fins"]):
            erreurs.append(f"{fichier} : nombre de lignes changé")
        if fichier.startswith(".claude/rules/") and len(nouveau) >= 40000:
            erreurs.append(f"{fichier} : {len(nouveau)} caractères (40 000 ou plus)")
        c["nouveau"] = nouveau
        print(f"{fichier}: {len(c['origine'])} -> {len(nouveau)} caractères")

    # aucune « moi-même ici » ne reste
    restes = []
    for f in sorted((DEPOT / ".claude/rules").glob("*.md")) + [DEPOT / "CLAUDE.md", DEPOT / ".claude/feuille-de-route.md"]:
        rel = str(f.relative_to(DEPOT))
        texte = copies[rel]["nouveau"] if rel in copies else f.read_text(encoding="utf-8")
        for i, l in enumerate(texte.split("\n"), 1):
            if "moi-même ici" in l:
                restes.append(f"{rel}:{i}")
    if restes:
        erreurs.append("« moi-même ici » reste : " + ", ".join(restes))
    motifs = ["s'il y vend", "là où il vend", "vend lui-même", "sans vendre", "ne vend pas", "ne vend que", "Votre vente", "Votre facturation", "étape de vente", "qui ne vend", "s'il y facture", "lui-même s'il"]
    for f in sorted((DEPOT / ".claude/rules").glob("*.md")) + [DEPOT / "CLAUDE.md", DEPOT / ".claude/feuille-de-route.md"]:
        rel = str(f.relative_to(DEPOT))
        texte = copies[rel]["nouveau"] if rel in copies else f.read_text(encoding="utf-8")
        for i, l in enumerate(texte.split("\n"), 1):
            for m in motifs:
                k = l.find(m)
                if k >= 0:
                    print(f"RESTE {rel}:{i} « {m} » : …{l[max(0, k - 140):k + 100]}…")

    # integrations l. 34 : seule la clause du propriétaire
    for e in sortie:
        if e["fichier"].endswith("integrations-et-paiement-en-ligne.md"):
            a, b = e["avant"], e["apres"]
            if a.replace(", le propriétaire seulement là où il a coché « Je vends moi-même ici » ;", ", le propriétaire dans chaque établissement ;") != b:
                erreurs.append("integrations l. 34 : autre chose que la clause du propriétaire change")

    SORTIE.write_text(json.dumps(sortie, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"{len(sortie)} entrées écrites ({sum(1 for e in sortie if e['ligne'] != 'fin')} lignes remplacées, {sum(1 for e in sortie if e['ligne'] == 'fin')} ajoutées à la fin)")
    if erreurs:
        print("ERREURS :")
        for e in erreurs:
            print(" -", e)
        sys.exit(1)
    print("Contrôles : aucune erreur")


main()

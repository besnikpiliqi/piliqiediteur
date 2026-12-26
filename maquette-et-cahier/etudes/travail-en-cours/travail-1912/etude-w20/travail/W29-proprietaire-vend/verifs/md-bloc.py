def bloc(e):
    lignes = [f"### `{e['fichier']}` · ligne {e['ligne']}", "", f"Raison : {e['raison']}", ""]
    if e["ligne"] != "fin":
        lignes += ["Avant :", "", "> " + e["avant"].strip(), ""]
    lignes += ["Après :" if e["ligne"] != "fin" else "Ajout à la fin du fichier :", "", "> " + e["apres"].strip(), ""]
    return "\n".join(lignes)



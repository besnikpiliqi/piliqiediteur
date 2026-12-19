"""Outil de la passe de consolidation, groupe B.

Chaque fichier se décrit par une table d'opérations sur ses anciennes lignes :
  - absent de la table : ligne gardée telle quelle ;
  - ("repl", [nouvelles lignes], S, disparait) : la ligne est remplacée, à sa place,
    par une ou plusieurs lignes ; chaque nouvelle ligne est un texte, ou un tuple
    (texte, prim, sec) qui dit de quelles anciennes lignes elle vient ;
  - ("drop", S, absorbee_par, disparait) : la ligne disparaît de sa place ; absorbee_par
    est le numéro d'une ancienne ligne dont la ligne nouvelle reprend son texte, ou None ;
  - ("after", [nouvelles lignes], S) dans la table `apres` : lignes ajoutées après
    l'ancienne ligne n (sans ancienne ligne d'origine, sauf tuple prim/sec).
Le script écrit le nouveau fichier et son journal, et vérifie qu'une ligne
« inchangée » est identique octet pour octet.
"""

import json
import os

ORIG = "/tmp/claude-0/s/776445562285/scratchpad/consolidation/orig-B"
NOUV = "/tmp/claude-0/s/776445562285/scratchpad/consolidation/nouveau"
JOUR = "/tmp/claude-0/s/776445562285/scratchpad/consolidation/journal"


def mention(s_list, editeur=False):
    txt = "décision de Claude, option recommandée, 19/12/2026, " + ", ".join(s_list)
    if editeur:
        txt += ", question posée à l'éditeur"
    return "(" + txt + ")"


def add_mention(text, m):
    """Ajoute la mention à la fin de la ligne, avant sa ponctuation finale."""
    t = text.rstrip("\n")
    for fin in (" ;", " :"):
        if t.endswith(fin):
            return t[: -len(fin)] + " " + m + fin
    if t.endswith("."):
        return t[:-1] + " " + m + "."
    return t + " " + m


def sub(text, pairs):
    """Remplace chaque morceau exact, qui doit paraître une seule fois."""
    for old, new in pairs:
        n = text.count(old)
        if n != 1:
            raise SystemExit("morceau trouvé %d fois : %r" % (n, old[:120]))
        text = text.replace(old, new)
    return text


def lire(nom):
    with open(os.path.join(ORIG, nom), encoding="utf-8") as f:
        return f.read().split("\n")


def construire(nom, ops, apres=None, notes=None):
    apres = apres or {}
    anciennes = lire(nom)
    # le fichier se termine par un saut de ligne : la dernière « ligne » vide n'en est pas une
    fin_vide = anciennes and anciennes[-1] == ""
    if fin_vide:
        anciennes = anciennes[:-1]
    nouvelles = []  # (texte, prim, sec, S)

    def emettre(item, defaut_prim, s_list):
        if isinstance(item, tuple) and len(item) == 4:
            texte, prim, sec, s_list = item
        elif isinstance(item, tuple):
            texte, prim, sec = item
        else:
            texte, prim, sec = item, defaut_prim, []
        if "\n" in texte:
            raise SystemExit("saut de ligne dans une ligne : %r" % texte[:80])
        nouvelles.append((texte, list(prim), list(sec), list(s_list)))

    for i, ligne in enumerate(anciennes, start=1):
        op = ops.get(i)
        if op is None:
            nouvelles.append((ligne, [i], [], []))
        elif op[0] == "repl":
            _, lignes, s_list, _disp = op
            for item in lignes:
                emettre(item, [i], s_list)
        elif op[0] == "drop":
            pass
        else:
            raise SystemExit("opération inconnue %r" % (op,))
        for (lignes, s_list) in apres.get(i, []):
            for item in lignes:
                emettre(item, [], s_list)

    for k in ops:
        if k < 1 or k > len(anciennes):
            raise SystemExit("%s : ligne %d hors du fichier" % (nom, k))

    with open(os.path.join(NOUV, nom), "w", encoding="utf-8") as f:
        f.write("\n".join(t for t, _, _, _ in nouvelles) + ("\n" if fin_vide else ""))

    # journal
    prim_de = {}
    sec_de = {}
    for j, (t, prim, sec, s_list) in enumerate(nouvelles, start=1):
        for p in prim:
            prim_de.setdefault(p, []).append((j, s_list))
        for p in sec:
            sec_de.setdefault(p, []).append((j, s_list))

    journal = {"fichier": nom, "anciennes": [], "nouvelles_sans_ancienne": []}
    for i, ligne in enumerate(anciennes, start=1):
        op = ops.get(i)
        if i in prim_de:
            j, s_list = prim_de[i][0]
            texte = nouvelles[j - 1][0]
            if op is None:
                if texte != ligne:
                    raise SystemExit("ligne %d dite inchangée mais changée" % i)
                journal["anciennes"].append(
                    {"ligne": i, "etat": "inchangée", "nouvelle": "%s:%d" % (nom, j), "S": [], "disparait": ""}
                )
            else:
                disp = op[3]
                s_op = op[2] if op[0] == "repl" else op[1]
                etat = "inchangée" if texte == ligne and len(prim_de[i]) == 1 else "réécrite"
                s_all = []
                for s in s_op:
                    if s not in s_all:
                        s_all.append(s)
                for (jj, ss) in prim_de[i]:
                    for s in ss:
                        if s not in s_all:
                            s_all.append(s)
                if etat == "inchangée":
                    s_all = []
                journal["anciennes"].append(
                    {"ligne": i, "etat": etat, "nouvelle": "%s:%d" % (nom, j), "S": s_all, "disparait": disp}
                )
        else:
            if op is None:
                raise SystemExit("ligne %d sans place" % i)
            if op[0] == "drop":
                _, s_list, absorbee, disp = op
            elif i in sec_de:
                s_list, absorbee, disp = op[2], None, op[3]
            else:
                raise SystemExit("ligne %d remplacée sans ligne nouvelle qui en vienne" % i)
            cible = None
            if i in sec_de:
                cible = "%s:%d" % (nom, sec_de[i][0][0])
            elif absorbee is not None:
                if absorbee not in prim_de:
                    raise SystemExit("ligne %d absorbée par %d, qui n'a pas de place" % (i, absorbee))
                cible = "%s:%d" % (nom, prim_de[absorbee][0][0])
            journal["anciennes"].append(
                {"ligne": i, "etat": "supprimée", "nouvelle": cible, "S": s_list, "disparait": disp}
            )
    for j, (t, prim, sec, s_list) in enumerate(nouvelles, start=1):
        if not prim:
            journal["nouvelles_sans_ancienne"].append(
                {"nouvelle": "%s:%d" % (nom, j), "S": s_list, "repris_de": sec}
            )
    if notes:
        journal["notes"] = notes
    with open(os.path.join(JOUR, nom + ".json"), "w", encoding="utf-8") as f:
        json.dump(journal, f, ensure_ascii=False, indent=1)
    return anciennes, nouvelles

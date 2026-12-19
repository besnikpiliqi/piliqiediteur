"""Relevé des lots : le rangement de chaque section des règles dans un lot.

Données seules, lues par `genere.py` (partie 4 du plan) et `controle.py`.

- `NOUVEAUX` : les lots ajoutés par le relevé, numérotés après L88 (un numéro ne dit pas
  la place), chacun avec le lot qu'il suit dans l'ordre de 3.1.
- `RANGEMENT[fichier]` : « * » donne le lot par défaut du fichier ; une clé
  numérique (ou « n.k ») donne celui d'une section. Valeur : « Lxx » ou
  « Lxx | renvois », les renvois étant des lots (« Lyy », « Lyy-Lzz ») et
  « * » pour « vaut dans chaque lot ».
- `NOTES[(fichier, n)]` : ce que la ligne du tableau dit en plus.

Le texte des sections est celui du commit b5f4453d (`sections.py`).
"""

COMMIT = "7ad5b013"

# (numéro, titre, lot qu'il suit dans l'ordre de 3.1)
NOUVEAUX = [
    ("L89", "Passage sous faketime aux changements d'heure et d'année", "L02"),
    ("L90", "Formule de la société et garde des fonctions", "L08"),
    ("L91", "Tables de totaux et vérification de chaque nuit", "L12"),
    ("L92", "Compteurs des listes", "L91"),
    ("L93", "Commandes aux fournisseurs", "L98"),
    ("L94", "Éco-contribution et copie privée", "L24"),
    ("L95", "Garantie légale de conformité sur le ticket", "L94"),
    ("L96", "Déclinaisons par modèle et remise de fidélité", "L95"),
    ("L97", "Devis signé hors de l'établissement et rétractation", "L27"),
    ("L98", "Factures répétées et bon de livraison", "L97"),
    ("L99", "Réservation non honorée", "L31"),
    ("L100", "Barème kilométrique et notes de frais", "L34"),
    ("L101", "Rapports exportables", "L36"),
    ("L102", "Comptabilité générale de la société", "L52"),
    ("L103", "Banque de la société et rapprochement des achats et de la banque", "L102"),
    ("L104", "Clôture, inventaire et comptes annuels de la société", "L103"),
    ("L105", "Régime micro et passage au réel", "L104"),
    ("L106", "Registre des métaux précieux et fiche individuelle de police", "L44"),
    ("L107", "Procédures à l'écran de l'éditeur", "L84"),
    ("L108", "Pages d'aide et « Écrire à l'éditeur »", "L86"),
    ("L109", "État du service, hébergement chez Scaleway et test de restauration trimestriel", "L87"),
    ("L110", "Site public et pages légales", "L109"),
]

REECRITS = {
    "L82": "Paiement d'une facture par un lien Stripe, sur le compte Stripe de la société (étape 11)",
    "L83": "Abonnements : quatre formules, options, factures comptées, paiement à l'année (étape 12)",
}
RETIRE = {"L81": "API v1 et webhooks (étape 10) — retiré (API refusée le 15/12/2026)",
          "L101": "Rapports exportables — retiré (pas d'export des chiffres des graphiques, décision de l'éditeur du 19/12/2026)"}

R = {}

R["CLAUDE.md"] = {
    "*": "L01 | *",
    2: "L03 | *", 6: "L03 | *", 8: "L06 | *", 14: "L03 | *", 15: "L03 | *", 16: "L03 | *",
    17: "L03 | L06 *", 19: "L11 | *", 20: "L04 | L12 L21 L24", 21: "L21 | L23 *", 22: "L16 | *",
    23: "L16 | *", 24: "L30 | L16", 25: "L17 | L19 L42", 26: "L09 | L10 *", 27: "L02 | L21 L80 *",
    28: "L08 | *", 29: "L06 | *", 30: "L02 | *", 31: "L91 | L06 *",
}

R[".claude/feuille-de-route.md"] = {
    1: "L03 | L04 L06", 2: "L13 | L14 L15 L17", 3: "L21 | L22 L23 L25", 4: "L24 | L20 L41",
    5: "L17 | L18 L19", 6: "L27 | L08", 7: "L01 | *", 8: "L03 | L02 L04-L33 L89-L99",
    9: "CT1 | CT2 CT3 CT4 CT5", 10: "L38 | L39 L40 L41", 11: "L20 | L21 L24 L26", 12: "L05 | L51",
    13: "L37 | L102 L103 L104 L105", 14: "L29 | L36 L91", 15: "L78", 16: "L79",
    17: "L80 | CT3 L88 L110", 18: "L01 | L81", 19: "L82 | L90", 20: "L83 | L90",
    21: "L84 | L107 CT4", 22: "L42 | L43 L44 L106", 23: "L88 | L85 L86 L87 L108 L109 L110 CT5",
}

R["abonnements-formules.md"] = {
    "*": "L83",
    1: "L90 | L83", 2: "L90 | *", 3: "L90 | L25 L27", 4: "L90 | L29 L34 L35 L36",
    5: "L90 | L48 L82 L102", 6: "L90 | L36 L93 L96 L98 L100 L108", 7: "L25 | L90", 8: "L90 | L01 L82",
    9: "L90 | L46 L83", 10: "L90 | L48 L50 L83", 11: "L48 | L50 L83", 12: "L90 | L06 *", 13: "L90 | *",
    14: "L90 | L09 L83", 15: "L90 | L83", 16: "L83 | L84 L108", 17: "L83 | L90", 18: "L83 | L11",
    19: "L83 | L04 L12", 20: "L83 | L04 L12", 21: "L21 | L40 L83", 22: "L21 | L40 L91 L83",
    23: "L83 | L21", 24: "L09 | L90 L83", 25: "L83 | L90", 26: "L83 | L90", 27: "L83 | L48 L50",
    28: "L83 | L48", 35: "L83 | L110",
}

R["abonnements.md"] = {
    "*": "L83",
    9: "L83 | L09", 23: "L83 | L40", 50: "L84 | L83", 56: "L110 | L83 L90", 58: "L90 | L83",
}

R["achats-et-stock.md"] = {
    "*": "L17",
    1: "L42 | L24", 2: "L17", 3: "L17 | L19 L42", 4: "L17 | L34", 5: "L17 | L40 L79",
    6: "L17 | L14 L42", 7: "L17 | L04", 8: "L19 | L78", 9: "L17 | L19", 10: "L17 | L19 L40",
    11: "L18 | L40", 12: "L17 | L18 L19", 13: "L18", 14: "L17 | L23 L78", 15: "L17 | L91",
    16: "L21 | L24", 17: "L78", 18: "L78", 19: "L78 | L104", 20: "L78 | L11", 21: "L78", 22: "L78",
    23: "L17 | L35", 24: "L17 | L35", 27: "L40", 28: "L93", 29: "L42", 30: "L78 | L11",
}

R["activites-et-limites.md"] = {
    "*": "L11",
    1: "L11 | L09", 2: "L11 | L04", 4: "L11 | L90", 5: "L11 | L04", 6: "L11 | L17", 7: "L11 | L09 L108",
    11: "L11 | L19", 12: "L106 | L11 L31", 13: "L31 | L11", 14: "L33 | L11", 15: "L11 | L45",
    16: "L11 | L16", 17: "L25 | L11", 18: "L97 | L11", 19: "L11 | L21", 20: "L11 | L21", 21: "L33 | L11",
    22: "L106 | L42", 23: "L11 | L10", 24: "L11 | L17",
}

R["administration-de-l-editeur.md"] = {
    "*": "L84",
    7: "L84 | L83", 9: "L107 | L84", 10: "L84 | L26", 12: "L84 | L87", 13: "L84 | L88",
    15: "L87 | L84", 19: "L107 | L84", 27: "L84 | L83", 28: "L84 | L82",
}

R["api-et-webhooks.md"] = {1: "L01 | L81 L82"}

R["cabinet-hors-des-etablissements.md"] = {
    "*": "L49",
    5: "L49 | L42", 7: "L49 | L29 L36", 10: "L50", 12: "L70 | L53", 13: "L52", 14: "L53",
    15: "L71 | L72 L73 L74", 16: "L102 | L37 L49",
}

R["cabinets.md"] = {
    "*": "L48",
    1: "L48 | L50 L90", 2: "L49", 3: "L46", 4: "L46 | L09", 5: "L46", 6: "L46", 7: "L46 | L47 L69",
    8: "L46", 9: "L46 | L48", 10: "L46", 11: "L46 | L84", 12: "L46 | L48 L84", 13: "L47",
    14: "L48 | L50", 15: "L49", 16: "L46 | L06", 23: "L48 | L90", 26: "L49 | L28",
    28: "L49", 29: "L49", 30: "L49", 31: "L49", 32: "L49", 33: "L51", 34: "L52 | L10",
    36: "L50", 37: "L50", 38: "L50", 39: "L50", 40: "L50", 41: "L50", 42: "L50", 43: "L50",
    44: "L50", 45: "L50", 46: "L50", 47: "L50", 48: "L50", 49: "L50 | L48", 50: "L50 | L48",
    51: "L50", 52: "L50", 54: "L83 | L90", 55: "L47",
}

R["caisse-et-clotures.md"] = {
    "*": "L24",
    2: "L20 | L24 L46", 3: "L24 | L12", 4: "L22 | L24", 7: "L24 | L26", 10: "L30 | L24",
    11: "L02 | L21", 12: "L21 | L24", 13: "L21 | L24", 14: "L26", 15: "L21 | L26",
    16: "L20 | L21 L107", 17: "L21 | L41", 18: "L24 | L36", 19: "L20", 20: "L26 | L10", 21: "L21",
    22: "L26 | L11 L83", 23: "L80", 24: "L20 | L88", 25: "L26 | L84", 26: "L22 | L103", 27: "L20",
}

R["catalogue.md"] = {
    "*": "L13",
    1: "L13 | L14", 2: "L13 | L80", 3: "L13 | L22", 5: "L13 | L14 L17", 6: "L17 | L21", 7: "L30",
    8: "L31", 9: "L32", 10: "L32", 11: "L94", 12: "L17 | L16", 13: "L95", 14: "L17 | L96", 15: "L96",
    16: "L78", 17: "L19 | L17", 18: "L15 | L16", 19: "L22 | L24", 20: "L13 | L24", 21: "L27",
    22: "L06 | *", 23: "L17 | L78", 24: "L17 | L24", 25: "L43 | L17", 26: "L13 | L21 L24 L25",
    27: "L78 | L14", 28: "L13 | L78", 29: "L78", 30: "L78", 31: "L96", 32: "L14 | L17 L79",
}

R["charges-et-tva.md"] = {
    "*": "L34",
    1: "L34 | L90", 4: "L34 | L79", 5: "L34 | L100", 6: "L100", 9: "L35 | L34", 10: "L35",
    11: "L35", 12: "L35", 13: "L34 | L35", 15: "L34 | L90 L100", 16: "L34 | L35",
}

R["comptabilite-cloture-banque-et-tresorerie.md"] = {
    "*": "L104",
    3: "L104 | L105", 5: "L104 | L78", 6: "L104 | L34", 7: "L103 | L57 L82", 8: "L104 | L63",
    9: "L36 | L103 L73", 10: "L36 | L35 L60",
}

R["comptabilite.md"] = {
    1: "L102 | L90", 2: "L37 | L65 L104", 3: "L102 | L48", 4: "L102 | L49", 5: "L37 | L102",
    6: "L37 | *", 7: "L37 | L23 L103", 8: "L37", 9: "L37 | L104", 10: "L37 | L102", 11: "L105 | L28",
    12: "L104", 13: "L105 | L10 L26", 14: "L21 | L22 L91 L105", 15: "L105", 16: "L105", 17: "L105 | L10",
    18: "L105", 19: "L105 | L102 L104", 20: "L105 | L102", 21: "L105 | L104",
}

R["conservation-et-effacements.md"] = {
    1: "L05", 2: "L05 | L80", 3: "L05 | *", 4: "L42", 5: "L102 | L104", 6: "L71", 7: "L78 | L19",
    8: "L79", 9: "L05 | L80 *", 10: "L05", 11: "L09", 12: "L08", 13: "L78", 14: "L28", 15: "L05",
    16: "L09", 17: "L48", 18: "L05", 19: "L07 | L05", 20: "L09 | L80", 21: "L69 | L47 L48",
    22: "L42 | L80", 23: "L80", 24: "L79", 25: "L79", 26: "L79 | L08", 27: "L80", 28: "L80 | L13",
    29: "L80", 30: "L09 | L07 L80", 31: "L79 | L17 L34", 32: "L82", 33: "L83", 34: "L42",
    35: "L107 | L20", 36: "L84", 37: "L80",
}

R["comptes-et-equipe.md"] = {
    "*": "L04",
    2: "L47", 3: "L12", 4: "L09 | L04 L50", 5: "L04 | L12", 6: "L04 | L07 L12", 7: "L50 | L04",
    8: "L04 | L12", 9: "L04 | L12", 10: "L04 | L29", 11: "L04 | L34", 12: "L04 | L100", 13: "L04 | L17",
    14: "L04 | L13", 15: "L04 | L42", 16: "L04 | L17", 17: "L04 | L35 L36", 18: "L04 | L71",
    20: "L04 | L12", 21: "L04 | L07 L12", 22: "L12", 23: "L12 | L11", 24: "L04 | *", 25: "L04 | L21",
    26: "L04 | L24", 27: "L08 | L04 L27", 28: "L12 | L04", 29: "L04 | L12 L38", 30: "L12",
}

R["connexion-et-securite.md"] = {
    "*": "L07",
    1: "L04 | L07", 2: "L04", 3: "L04", 4: "L04", 16: "L07 | L86", 25: "L07 | L80", 26: "L08 | L07",
    31: "L87 | L07", 43: "L07 | L84", 44: "L07 | L84",
}

R["declaration-de-tva.md"] = {
    "*": "L35",
    13: "L35 | L45", 14: "L60 | L35", 15: "L60 | L35", 16: "L60 | L35", 17: "L60 | L35",
    18: "L60 | L35", 19: "L60 | L35", 20: "L60 | L35", 21: "L60 | L35", 22: "L60 | L35",
    23: "L60 | L35", 25: "L35 | L11", 26: "L35 | L60", 27: "L35 | L60", 28: "L35 | L60",
}

R["demandes-repetees.md"] = {
    1: "L08 | *", 2: "L21 | L35", 3: "L25 | L21 L97", 4: "L31 | L32 L99", 5: "L40 | L41", 6: "L35",
    7: "L102 | L103 L104", 8: "L42 | L44", 9: "L24 | L78", 10: "L48 | L47", 11: "L49", 12: "L52",
    13: "L60 | L35", 14: "L71", 15: "L78 | L19", 16: "L79", 17: "L80", 18: "L82", 19: "L83 | L90",
    20: "L98", 21: "L84 | L107", 22: "L08 | *", 23: "L08 | *", 24: "L08 | *",
}

R["demonstration.md"] = {
    "*": "L88",
    3: "L01 | L88", 4: "L01 | L88", 5: "L01", 13: "L80 | L88", 14: "L80 | L88", 15: "L80 | L88",
    16: "L80 | L88",
}

R["developpement.md"] = {
    "*": "L01 | *",
    9: "L01", 10: "L03 | *", 12: "L91 | *", 13: "L91 | *", 18: "L03 | *", 19: "L08 | L79",
    20: "L03 | *", 21: "L84 | L03", 22: "L05 | *", 23: "L06 | L16 *", 24: "L06 | L16 *",
    25: "L06 | L16 *", 26: "L06 | L16 *", 27: "L06 | L16 *", 28: "L06 | L10 L105 *",
    29: "L84 | L80 L82 L87",
}

R["devis.md"] = {
    "*": "L25",
    3: "L25 | L97", 7: "L97 | L25", 8: "L25 | L21", 9: "L25 | L90",
}

R["documents-de-vente.md"] = {
    "*": "L21",
    1: "L21 | L23 *", 3: "L21 | L13 L27", 5: "L21 | L24 L25", 6: "L21 | L24", 8: "L21 | L11",
    10: "L43 | L21", 11: "L21 | L16", 12: "L21 | L16", 13: "L21 | L22", 14: "L22 | L21 L35",
    15: "L25", 16: "L98", 17: "L24 | L21", 18: "L32", 19: "L98", 20: "L21 | L16", 21: "L21 | L23 L24",
}

R["donnees-personnelles.md"] = {
    "*": "L80",
    3: "L80 | L83 L84", 4: "L80 | L84", 5: "L80 | L110", 6: "L80 | L84", 7: "L80 | L84",
    10: "L80 | L83", 11: "L80 | L110", 15: "L80 | L50 L71", 16: "L05 | L80", 18: "L80 | L84",
}

R["echanges-cabinet-client.md"] = {
    "*": "L52",
    6: "L52 | L71", 7: "L52 | L71", 8: "L52 | L50", 9: "L52 | L69", 10: "L52 | L49", 11: "L52 | L80",
    12: "L56 | L52", 13: "L70 | L52",
}

R["ecrans.md"] = {
    "*": "L06 | L86 *",
    7: "L06 | *", 15: "L06 | L86", 23: "L07 | L09 L108 L110", "23.1": "L110 | L07",
    "23.2": "L108 | L07", "23.3": "L108", "23.4": "L06 | L110 *", 27: "L08 | L06",
    29: "L06 | L38 L87", 36: "L06 | L11", 37: "L06 | L04", 38: "L06 | L86", "38.1": "L06 | L07 L108",
    "38.2": "L108", "38.3": "L06", "38.4": "L06 | L11", "38.5": "L06 | L84", 39: "L06 | L04 *",
    40: "L06 | L87", 43: "L06 | L10", 44: "L06 | L12", 45: "L47 | L06", 47: "L46 | L06",
    48: "L29 | L06", 49: "L48 | L06", 50: "L92 | L06",
}

R["emails-audit-fichiers.md"] = {
    1: "L08", 2: "L08", 3: "L08", 4: "L08 | L36", 5: "L27", 6: "L27", 7: "L17 | L08 L78", 8: "L08",
    9: "L27 | L16 L21", 10: "L24 | L27", 11: "L27 | L21", 12: "L27 | L08", 13: "L08", 14: "L25 | L27",
    15: "L27", 16: "L27", 17: "L39 | L27", 18: "L08 | L47", 19: "L56 | L08", 20: "L08 | L87",
    21: "L08 | L87", 22: "L05 | L51 *", 23: "L05 | L51 *", 24: "L05 | L37 L42", 25: "L05 | L07",
    26: "L51", 27: "L05 | L09 L38 L82", 28: "L38 | L05", 29: "L83 | L05", 30: "L84 | L05",
    31: "L05 | L80", 32: "L05 | L20", 33: "L51", 34: "L28", 35: "L28", 36: "L28", 37: "L105 | L28",
    38: "L28 | L34", 39: "L28 | L34", 40: "L28", 41: "L28 | L36", 42: "L28 | L04", 43: "L28 | L05",
    44: "L28 | L40", 45: "L05 | L34 *", 46: "L05 | *", 47: "L05", 48: "L35 | L05",
    49: "L08 | L52 L79", 50: "L08 | L52 L79", 51: "L42 | L08", 52: "L08 | L35 L79", 53: "L08 | L78 L79",
    54: "L11 | L08", 55: "L100 | L08", 56: "L08", 57: "L08", 58: "L08", 59: "L08", 60: "L08 | L17 L52",
    61: "L08", 62: "L08 | L05", 63: "L08 | L87", 64: "L08", 65: "L08", 66: "L08 | L05", 67: "L09 | L05",
    68: "L09", 69: "L09", 70: "L09", 71: "L08", 72: "L09", 73: "L107 | L84", 74: "L09", 75: "L07",
    76: "L07", 77: "L07", 78: "L07", 79: "L46", 80: "L47", 81: "L12 | L07", 82: "L05 | L80",
}

R["equipe-du-cabinet.md"] = {
    "*": "L47",
    11: "L47 | L28", 13: "L47 | L48 L69", 14: "L47 | L54", 15: "L47 | L51", 18: "L47 | L12",
    19: "L48", 20: "L48", 21: "L48", 22: "L48 | L69", 23: "L48 | L69", 24: "L48 | L69", 25: "L48 | *",
    26: "L70 | L48", 27: "L80 | L48", 28: "L48 | L05",
}

R["facture-electronique.md"] = {
    1: "L38 | L39 L40", 2: "L38", 3: "L38", 4: "L38", 5: "L38", 6: "L56 | L38", 7: "L40",
    8: "L40 | L79", 9: "L40 | L34 L90", 10: "L41", 11: "L39 | L22", 12: "L39 | L41", 13: "L39",
    14: "L41", 15: "L39", 16: "L39", 17: "L39", 18: "L39 | L41", 19: "L39", 20: "L39 | L43",
    21: "L39 | L35", 22: "L41", 23: "L39", 24: "L39", 25: "L39 | L40 L41", 26: "L38 | L03",
    27: "L38 | L36", 28: "L40 | L34 L90",
}

R["hebergement-chantiers-location.md"] = {
    1: "L31", 2: "L31", 3: "L31", 4: "L31", 5: "L31", 6: "L31", 7: "L31",
    8: "L99", 9: "L99", 10: "L99", 11: "L99 | L31", 12: "L99 | L22",
    13: "L32", 14: "L32", 15: "L32", 16: "L32", 17: "L32", 18: "L32", 19: "L32", 20: "L32", 21: "L32",
    22: "L32", 23: "L32", 24: "L32", 25: "L32", 26: "L32", 27: "L32 | L39", 28: "L32", 29: "L32",
    30: "L32", 31: "L33", 32: "L33", 33: "L33", 34: "L33", 35: "L33",
}

R["inscription-et-verification.md"] = {
    "*": "L09",
    10: "L11 | L09", 11: "L107 | L09 L84", 12: "L09 | L84", 13: "L09 | L05 *", 18: "L48 | L09",
    19: "L46 | L09 L11", 20: "L46 | L20 L21", 21: "L09 | L03", 22: "L11 | L09", 23: "L09 | L11",
    24: "L09 | L11", 25: "L09 | L11 L46",
}

R["integrations-et-paiement-en-ligne.md"] = {
    "*": "L82",
    7: "L82 | L83 L84", 8: "L82 | L48 L50", 9: "L82 | L01", 14: "L82 | L05", 15: "L82 | L84",
    16: "L82 | L103", 18: "L82 | L103",
}

R["isolation-cabinets.md"] = {
    1: "L48 | L49 L52", 2: "L48", 3: "L48", 4: "L48", 5: "L48", 6: "L52", 7: "L48 | L46", 8: "L49 | L50",
}

R["isolation-espace-de-la-societe.md"] = {
    1: "L36 | L03", 2: "L10 | L21", 3: "L28", 4: "L29 | L36 L91", 5: "L34", 6: "L35", 7: "L48 | L36",
    8: "L36 | L17 L34", 9: "L103 | L36",
}

R["isolation-et-lectures.md"] = {
    "*": "L03 | *",
    6: "L03 | L14 *", 7: "L48 | L03", 8: "L48 | L53 *", 9: "L48 | L49", 10: "L10 | L03",
    11: "L03 | L10 L31", 13: "L03 | L09 L82", 14: "L03 | L09 L82", 15: "L09", 16: "L48 | L09",
    17: "L48 | L09", 18: "L50 | L09", 19: "L03 | L09", 20: "L03 | L13 L14 L50", 21: "L03 | L08 *",
}

R["livre-de-police-et-occasion.md"] = {
    "*": "L42",
    7: "L42 | L22", 8: "L42 | L17", 9: "L42 | L17", 11: "L43 | L42", 12: "L43", 13: "L44", 14: "L44",
    15: "L42 | L43 L44",
}

# lois-a-relire.md : chaque titre `###` va au lot qu'il nomme (calculé dans genere.py) ;
# le titre général et le titre sans lot sont rangés ici.
R["lois-a-relire.md"] = {1: "L01 | *", 36: "L102 | L104 L105"}

R["missions-du-cabinet.md"] = {
    1: "L71 | L72 L73 L74 L75 L77", 2: "L71", 3: "L71", 4: "L71", 5: "L72", 6: "L72", 7: "L73 | L66",
    8: "L74", 9: "L73 | L75 L77", 10: "L72", 11: "L72 | L06",
}

R["nouveau-piliqi.md"] = {
    "*": "L01 | *",
    4: "L01 | L110 *", 6: "L110 | L88", 7: "L88", 8: "L01 | L88", 14: "L06 | *", 16: "L110",
    17: "L110", 18: "L110", 19: "L110",
}

R["organisation-du-travail.md"] = {"*": "L01 | *", 4: "L01 | L87", 5: "L85"}

R["outillage.md"] = {
    "*": "L01 | *",
    10: "L08", 13: "L02", 14: "L02", 17: "L02 | L05 L20", 18: "L02 | *", 19: "L02 | L20",
    20: "L02 | L89 *", "20.1": "L02 | *", "20.2": "L89", 21: "L20", 22: "L01 | L87", 24: "L01 | L87",
    26: "L109 | L87", 27: "L110 | L109", 28: "L87", 29: "L80 | L83 L84", 30: "L21 | L16 *",
    31: "L109", 32: "L109", 33: "L109",
}

R["paiements-et-avoirs.md"] = {
    1: "L22", 2: "L22 | L24 L82", 3: "L22", 4: "L22 | L04", 5: "L22 | L82", 6: "L22 | L21",
    7: "L22 | L23", 8: "L22 | L82", 9: "L23 | L22", 10: "L23", 11: "L22 | L27", 12: "L32", 13: "L33",
    14: "L08 | *",
}

R["prix-et-tva-des-achats.md"] = {
    "*": "L17",
    4: "L40 | L17", 6: "L17 | L05", 9: "L17 | L36 L103", 10: "L17 | L10", 11: "L18", 12: "L17 | L04",
    13: "L17 | L35",
}

R["prix-et-tva.md"] = {
    1: "L01 | *", 2: "L19", 3: "L17 | L16", 4: "L19", 5: "L16 | L21", 6: "L16 | L15",
    7: "L16 | L21 L30 L31 *", 8: "L16 | L39", 9: "L16 | L43", 10: "L23", 11: "L22 | L35", 12: "L32",
    13: "L16 | L21", 14: "L16 | L21", 15: "L16 | L21", 16: "L43", 17: "L16 | L21 *",
}

R["production-comptable-du-cabinet.md"] = {
    1: "L53 | L55", 2: "L53", 3: "L53 | L102", 4: "L54", 5: "L55 | L102", 6: "L54", 7: "L53 | L80",
    8: "L56 | L49", 9: "L56 | L49", 10: "L65 | L104", 11: "L65", 12: "L76", 13: "L69 | L21",
    14: "L69 | L21", 15: "L69 | L22", 16: "L66 | L60", 17: "L66", 18: "L66 | L29", 19: "L66",
    20: "L67 | L66 L68", 21: "L67", 22: "L67 | L49", 23: "L67 | L104", 24: "L68 | L66",
}

R["societe-et-etablissements.md"] = {
    "*": "L11",
    1: "L11 | L83 L84", 2: "L11 | L26", 3: "L11 | L83", 7: "L11 | L107", 8: "L03 | L09 L11",
    12: "L09 | L11", 13: "L11 | L21", 14: "L09 | L11", 15: "L09 | L11", 17: "L11 | L10",
    18: "L11 | L83 L90", 19: "L10 | L09", 20: "L10 | L11", 21: "L10 | L11", 22: "L10 | L35",
    23: "L10 | L11", 25: "L09 | L107", 26: "L11 | L09", 27: "L11 | L107",
}

R["tableau-de-bord.md"] = {
    "*": "L29 | L91",
    1: "L04 | L21 L29", 2: "L21 | L04 L22", 3: "L24", 4: "L29", 5: "L29 | L36 L91", 6: "L29",
    7: "L29 | L24", 8: "L29 | L22", 9: "L29 | L31 L32 L33", 10: "L36", 11: "L36 | L17", 12: "L79 | L36",
    13: "L36 | L21", 14: "L36 | L35", 15: "L36 | L102", 16: "L69 | L53 L66", 17: "L71 | L72 L73 L74",
    18: "L80 | L36", 19: "L82 | L29 L36", 20: "L83 | L36 L90", 21: "L84 | L36", 22: "L38 | L36 L39 L40",
    23: "L29 | L23", 24: "L29 | L36 L91", 30: "L29 | L35", 34: "L29 | L36", 35: "L46 | L36 L48",
}

R["territoires-et-ventes-hors-de-france.md"] = {
    1: "L11 | L10 L16", 2: "L11 | L16", 3: "L16 | L10 L11", 4: "L16 | L10", 5: "L16 | L21",
    6: "L16 | L21 L35", 7: "L16", 8: "L16", 9: "L16 | L21", 10: "L16 | L21", 11: "L45 | L16", 12: "L21",
    13: "L21 | L06 L25 L27", 14: "L21 | L11", 15: "L24", 16: "L35 | L45",
}

R["tva-exigible-et-regimes.md"] = {
    "*": "L35",
    1: "L35 | *", 2: "L35 | L29 L36", 4: "L35 | L22", 5: "L35 | L34", 7: "L35 | L16",
    11: "L22 | L23 L35", 12: "L22 | L35", 13: "L22 | L35", 14: "L22 | L23 L35", 15: "L22 | L35",
    16: "L22 | L35", 17: "L23 | L22 L35", 18: "L23 | L22 L35", 19: "L22 | L35", 20: "L10 | L35",
    21: "L10", 22: "L10 | L11", 23: "L35 | L10", 24: "L10 | L35", 26: "L10", 28: "L10 | L35",
    29: "L10", 30: "L10", 31: "L10", 32: "L10", 33: "L10 | L35", 34: "L10", 35: "L35 | L91",
    37: "L35 | L36", 38: "L10 | L35", 39: "L35 | L10", 46: "L10 | L35",
}

R["tva-sur-la-marge.md"] = {
    "*": "L43",
    10: "L43 | L16 L45", 12: "L43 | L21", 13: "L44", 14: "L44 | L10", 15: "L44 | L43",
}

R["vitesse-et-tables-de-totaux.md"] = {
    1: "L91 | *", 2: "L06 | *", 3: "L06 | *", 4: "L91 | *", 5: "L21 | L26 L91", 6: "L91 | *",
    7: "L91 | *", 8: "L91 | *", 9: "L17 | L21 L22 L23 L24 L29 L91", 10: "L48 | L53 L91", 11: "L52",
    12: "L49 | L36", 13: "L78", 14: "L79", 15: "L37 | L53 L91 L102", 16: "L71", 17: "L80", 18: "L82",
    19: "L83", 20: "L29 | L91", 21: "L43 | L44", 22: "L84",
}

NOTES = {
    ("outillage.md", 20): "la seconde sous-puce (passage sous faketime) : L89, en propre",
    ("ecrans.md", 23): "« Aide et contact » : L108 ; mentions et pages légales : L110",
    ("ecrans.md", 38): "« Écrire à l'éditeur » : L108",
    ("achats-et-stock.md", 30): "aucun transfert entre établissements : L78 ne fait pas de fiche de transfert (incohérence 5)",
    ("activites-et-limites.md", 12): "tenue hors de PILIQI : seule la mention à la case et dans l'aide se code (incohérence 15)",
    ("activites-et-limites.md", 22): "tenu hors de PILIQI : seule la mention à la case et dans l'aide se code (incohérence 15)",
    ("emails-audit-fichiers.md", 19): "« lot à part », service soumis à l'éditeur : rien ne se code avant son accord (incohérence 16)",
    ("emails-audit-fichiers.md", 65): "lecture automatique des pièces écartée (15/12/2026) : rien ne se code",
    ("integrations-et-paiement-en-ligne.md", 1): "S257-Q2 : le lot attend la réponse écrite de Stripe sur la clause « France » 9.1",
    ("api-et-webhooks.md", 1): "L01 écrit le test du dépôt « aucune route /api » ; L81 est retiré",
    (".claude/feuille-de-route.md", 18): "étape 10 cochée « sans objet » : L81 retiré",
    ("lois-a-relire.md", 36): "titre « lot à créer au plan » : le lot est L102 (L104, L105) ; le titre est à renommer (incohérence 11)",
    ("lois-a-relire.md", 32): "titre « L82 · Intégrations externes » : le lot s'appelle maintenant « Paiement d'une facture par un lien Stripe » (incohérence 11)",
    ("abonnements-formules.md", 33): "question ouverte (piste de l'éditeur du 19/12/2026) : à l'année, factures comptées sur l'année payée",
    ("comptabilite-cloture-banque-et-tresorerie.md", 9): "page « Trésorerie » sans le solde de la banque en L36 ; solde de la banque et « Semaines à venir » : L103 (incohérence 17)",
    ("conservation-et-effacements.md", 3): "la fonction unique des effacements naît en L05 (incohérence 4)",
    ("donnees-personnelles.md", 16): "la fonction unique des effacements naît en L05, L80 y ajoute ses lignes (incohérence 4)",
}

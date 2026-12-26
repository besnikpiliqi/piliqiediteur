import os
ICI = os.path.dirname(os.path.abspath(__file__))

def remplacer(nom, paires):
    p = os.path.join(ICI, nom)
    s = open(p, encoding="utf-8").read()
    for a, b in paires:
        n = s.count(a)
        assert n == 1, (nom, n, a[:90])
        s = s.replace(a, b)
    open(p, "w", encoding="utf-8").write(s)

D = []
# Noms repris de W27 (sa question 4)
D.append(("Avoirs · Paiements · Clôtures · ", "Avoirs · Paiements · Clôtures du jour · "))
D.append(("Renommer « Clôtures de caisse » en « Clôtures » et", "Renommer « Clôtures de caisse » en « Clôtures du jour » et"))
D.append(("\"renommer\", \"« Clôtures » : clôtures de la journée", "\"renommer\", \"« Clôtures du jour » (nom proposé par W27, sa question 4) : clôtures de la journée"))
D.append(("\"bouton\": \"Entrée « Clôtures » du menu (ancienne « Clôtures de caisse »)\"", "\"bouton\": \"Entrée « Clôtures du jour » du menu (ancienne « Clôtures de caisse »)\""))
D.append(("l'entrée s'appelle « Clôtures » (Q1 a) ;", "l'entrée s'appelle « Clôtures du jour » (Q1 a) ;"))
D.append(("les entrées s'appellent « Clôtures » et « Registre sécurisé » ;", "les entrées s'appellent « Clôtures du jour » et « Registre sécurisé », les noms que propose W27 ;"))
D.append(("« Clôtures », « Registre sécurisé » et « Factures » y remplacent", "« Clôtures du jour », « Registre sécurisé » et « Factures » y remplacent"))
D.append(("sous les noms « Clôtures » et « Registre sécurisé », sans", "sous les noms « Clôtures du jour » et « Registre sécurisé » (ceux que W27 propose dans sa question 4), sans"))
# E4.3 : menu réel
D.append(("\"Caisse, Fournisseurs, Avoirs fournisseur, Inventaire d'ouverture, Livre de police, Prix de vente, \"\n            \"Réglages absents…).",
          "\"« Caisse », « Devis », « Les caisses », « Produits », « Fournisseurs », « Avoirs fournisseur », \"\n            \"« Inventaire d'ouverture », « Livre de police », « Postes reconnus » et « Prix de vente »)."))
# RC2 : palette
D.append(("aucune entrée, aucun bouton, aucune carte de l'« À faire » ou de la cloche et aucun choix",
          "aucune entrée, aucun bouton, aucune proposition de la palette (Ctrl K), aucune carte de l'« À faire » ou de la cloche et aucun choix"))
# RC10
D.append(("(\"RC10\", \"Les premières étapes du cabinet ont « Choisir votre formule » (décision de Claude, option recommandée).\")",
          "(\"RC10\", \"Avant la validation, l'accueil du cabinet montre sous ses étapes la carte « Votre formule », comme les premières étapes d'une entreprise ; après la validation, la formule ne se change que par « Abonnement » › « Changer votre formule et vos options » (décision de Claude, option recommandée).\")"))
# R13.1 régime après
D.append(("\"changement\": \"Mêmes changements que la page d'avant (régimes proposés, « facturer », menu REF-14 corrigé).\"",
          "\"changement\": \"Page après l'enregistrement : la liste des régimes y est déjà réduite aux trois qui vont au cabinet. Seule l'aide de l'option pour les débits perd « ou si votre activité est principalement de la vente de marchandises ». Menu : REF-14 corrigé.\""))
# N24.1 fenêtre après (c'est la page d'abonnement après le changement)
D.append(("\"changement\": \"Après le changement : mêmes textes des formules pour un cabinet, jamais d'option « Caisses ».\"",
          "\"changement\": \"Page « Abonnement » après le changement : « Formule Étendue · chaque mois · tout de l'Essentielle, plus … » devient « Formule Étendue · chaque mois · facturer vos honoraires, plus la TVA en temps réel, les charges, les chiffres clés et la trésorerie ; l'espace du cabinet est dans chaque formule » (Q4 a). Le tableau du mois n'a jamais de ligne « Caisses ».\""))
# N17.5 liste : temps à préciser + autres pages
D.append(("\"changement\": \"Copie de la liste des honoraires : mêmes ajouts (NC16, NC17, NC18, NC19).\",\n    },",
          "\"changement\": \"Copie de la liste des honoraires : mêmes ajouts (NC16, NC17, NC18, NC19).\",\n    },\n"
          "    {\n        \"page\": \"images-module-17/N17.5-honoraires-emettre-une-facture.html\",\n        \"compte\": CLAIRE,\n"
          "        \"changement\": \"La liste montrée sous la fenêtre reçoit les mêmes ajouts que la liste (bouton « Ajouter des honoraires complémentaires », onglets « Mises de côté » et « Rentabilité », « Préciser et émettre » sur la ligne de 0641). Même changement sur sa copie de images-module-1d.\",\n    },\n"
          "    {\n        \"page\": \"images-module-1d/images-module-17-N17.5-honoraires-emettre-une-facture.html\",\n        \"compte\": CLAIRE,\n"
          "        \"changement\": \"Copie de N17.5 émettre une facture : mêmes ajouts sur la liste du fond.\",\n    },\n"
          "    {\n        \"page\": \"images-module-17/N17.5-honoraires-mettre-de-cote.html\",\n        \"compte\": CLAIRE,\n"
          "        \"changement\": \"La liste du fond reçoit les mêmes ajouts que la liste ; après « Mettre de côté », la ligne passe dans l'onglet « Mises de côté » (NC17).\",\n    },\n"
          "    {\n        \"page\": \"images-module-17/N17.5-honoraires-facturer-apres-emission-cinq-factures.html\",\n        \"compte\": CLAIRE,\n"
          "        \"changement\": \"La ligne restante de 0641 (« À préciser ») porte « Préciser et émettre » (NC18) ; la page reçoit le bouton « Ajouter des honoraires complémentaires » et les onglets « Mises de côté » et « Rentabilité ».\",\n    },"))
# Retirer les deux lignes R13.1 accueil (la formule se choisit avant la validation)
D.append(("""    {
        "page": "images-module-13/R13.1-accueil-proprietaire-etapes-depliees.html",
        "compte": CLAIRE,
        "changement": (
            "Les premières étapes du cabinet n'ont pas « Votre formule », que la règle demande "
            "(abonnements-formules.md l. 42). Ajouter l'étape « Choisir votre formule » après « Saisir le code du "
            "courrier » ; elle ouvre NC14. Aucune étape ne parle de caisse : rien d'autre ne change."
        ),
    },
    {
        "page": "images-module-13/R13.1-accueil-proprietaire.html",
        "compte": CLAIRE,
        "changement": "Le compteur des premières étapes compte l'étape « Choisir votre formule » (une étape de plus). Même changement sur sa copie de images-module-1d.",
    },
""", ""))
# NC5 : départ par le nouveau menu du compte NC22
D.append(("\"nom\": D + \"NC5-menu-membre-autorise-a-facturer-panneau-du-cabinet.html\",\n        \"depart\": \"images-module-26/N26.2-menu-compte-ouvert-vu-paul-r-membre-cabinet.html\",",
          "\"nom\": D + \"NC5-menu-membre-autorise-a-facturer-panneau-du-cabinet.html\",\n        \"depart\": \"images-module-1d/NC22-menu-du-compte-paul-r-autorise-a-facturer.html (nouveau)\","))
D.append(("\"bouton\": \"« Mes établissements » › « Cabinet Exemple · Lyon 2e » du menu du compte (présent dès qu'une autorisation est cochée)\",",
          "\"bouton\": \"« Mes établissements » › « Cabinet Exemple · Lyon 2e » du menu du compte (état dessiné : après que Claire D. lui a coché ses autorisations dans NC7 ; les données fixes n'en donnent à aucun membre)\","))
# NC14
D.append(("\"nom\": D + \"NC14-premieres-etapes-cabinet-votre-formule.html\",\n        \"depart\": \"images-module-13/R13.1-accueil-proprietaire-etapes-depliees.html\",\n        \"compte\": CLAIRE,\n        \"bouton\": \"Étape « Choisir votre formule »\",",
          "\"nom\": D + \"NC14-accueil-cabinet-avant-validation-votre-formule.html\",\n        \"depart\": \"images-module-2d/VC3-courrier-attente.html\",\n        \"compte\": CLAIRE,\n        \"bouton\": \"Entrée « Accueil » du menu de l'espace du cabinet, avant la saisie du code du courrier\","))
D.append(("\"Les premières étapes du cabinet ont « Choisir votre formule » : la Simple, « Chaque mois » et aucune \"\n            \"facture en plus choisis d'office, modifiables jusqu'à la validation ;",
          "\"Avant la validation, l'accueil du cabinet montre ses étapes et, dessous, la carte « Votre formule » : la \"\n            \"Simple, « Chaque mois » et aucune facture en plus choisis d'office, modifiables jusqu'à la saisie du code \"\n            \"du courrier, qui valide la société ; ensuite, « Abonnement » seul ;"))
# NC18 : le temps à préciser
D.append(("\"Une ligne au temps passé est « À préciser » tant que son libellé de prestation n'est pas écrit ; « Préciser \"\n            \"et émettre » fait saisir ce libellé, le temps venant de « Mon temps » et le taux de la lettre de mission, \"\n            \"sans les changer, puis émet comme « Émettre » (décision de Claude, option recommandée).\"",
          "\"Une ligne au temps passé est « À préciser » tant que ses heures à facturer ne sont pas confirmées ; « Préciser \"\n            \"et émettre » liste les saisies de temps de la période du dossier, lues dans « Mon temps » (personne, date, \"\n            \"durée, tâche), fait confirmer les heures facturées et le libellé, au taux de la lettre de mission, puis \"\n            \"émet comme « Émettre » ; une saisie de temps ne se corrige que dans « Mon temps », par la personne qui \"\n            \"l'a faite (equipe-du-cabinet.md l. 43) (décision de Claude, option recommandée).\""))
D.append(("\"bouton\": \"« Préciser et émettre » sur la ligne « À préciser » (0641 Mobile Express, temps passé)\",",
          "\"bouton\": \"« Préciser et émettre » sur la ligne « À préciser » (0641 Mobile Express, temps passé, 6,5 h à 92,00 €)\","))
# NC22 ajouté en fin de NOUVEAUX
D.append(("""            "Claude, option recommandée)."
        ),
    },
]

# ---------------------------------------------------------------------------
# Règles proposées""", """            "Claude, option recommandée)."
        ),
    },
    {
        "nom": D + "NC22-menu-du-compte-paul-r-autorise-a-facturer.html",
        "depart": "images-module-1d/NC7-autorisations-de-facturation-d-un-membre-fenetre.html (nouveau)",
        "compte": PAUL,
        "bouton": "Bouton du compte de l'en-tête, une fois que Claire D. a coché ses autorisations dans NC7 (« Enregistrer »)",
        "modele": "images-module-26/N26.2-menu-compte-ouvert-vu-paul-r-membre-cabinet.html",
        "regle": (
            "Le menu du compte d'un membre du cabinet montre « Mes établissements » dès qu'il a une autorisation de "
            "facturation dans un établissement du cabinet, avec ce seul établissement ; sans autorisation, l'entrée "
            "ne se montre pas (décision de l'éditeur, précisée par Claude, option recommandée)."
        ),
    },
]

# ---------------------------------------------------------------------------
# Règles proposées"""))
# Réécritures
D.append(("(\"cabinets.md\", \"l. 30\", \"Liste des premières étapes du cabinet\", \"Ajouter « choisir sa formule » après « saisir le code du courrier ».\"),",
          "(\"cabinets.md\", \"l. 30\", \"« … sur une liste d'étapes (saisir le code du courrier, …) »\", \"Ajouter après la parenthèse : « ; jusqu'à la saisie du code du courrier, la carte « Votre formule » se montre sous ces étapes (voir « Abonnements · formules ») ».\"),"))
D.append(("(\"production-comptable-du-cabinet.md\", \"l. 28\", \"Honoraires du cabinet\", \"Ajouter les règles de NC16 (honoraires complémentaires), NC17 (mises de côté), NC18 (« À préciser »).\"),",
          "(\"production-comptable-du-cabinet.md\", \"l. 28\", \"« … qu'émet un compte autorisé à y vendre … »\", \"« … qu'émet un compte autorisé à y facturer … » ; ajouter les règles de NC16 (honoraires complémentaires), NC17 (mises de côté), NC18 (« À préciser ») et NC19 (rentabilité).\"),\n"
          "    (\"activites-et-limites.md\", \"l. 34 à 41\", \"« Ce qu'a tout établissement, sans case : … articles fabriqués ou préparés … devis … caisse sécurisée, caisses personnelles, clôtures et ticket Z … postes reconnus … »\", \"Ajouter : « Un établissement d'un cabinet d'expertise comptable n'a ni articles fabriqués ou préparés, ni devis (si Q5 a), ni caisse, caisses personnelles ou ticket Z, ni postes reconnus (si Q6 a) ; il garde ses clôtures du jour et son registre sécurisé, sans caisse (voir « Cabinets d'expertise comptable »). »\"),\n"
          "    (\"isolation-espace-de-la-societe.md\", \"l. 72\", \"« … l'écran « Achats et dépenses » … son entrée de menu suit « Recettes » et ne se montre qu'à qui voit l'une de ces deux parts »\", \"Ajouter : « ; jamais dans la société d'un cabinet d'expertise comptable, qui n'a pas de facture d'achat : ses charges se lisent dans « Charges » ».\"),"))
remplacer("donnees_etude.py", D)

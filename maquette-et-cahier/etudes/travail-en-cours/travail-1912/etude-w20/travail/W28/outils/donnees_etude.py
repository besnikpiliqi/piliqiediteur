"""Données de l'étude W28 : l'espace du cabinet comme il faut (jamais de caisse).

Les chemins de page sont relatifs à
/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/
"""

EC = "/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/"

CLAIRE = "Claire D. (propriétaire de Cabinet Exemple)"
PAUL = "Paul R. (membre du cabinet, chef de mission)"
INES = "Inès B. (membre du cabinet, collaboratrice comptable)"
SARAH = "Sarah V. (membre du cabinet, gestionnaire de paie)"
MARC = "Marc L. (membre du cabinet, juriste)"
GARNIER = "L. Garnier (membre du cabinet, sans rôle dans un dossier)"
DELMAS = "Futur propriétaire de Cabinet Delmas Expertise (inscription, avant son compte)"
VISITEUR = "Visiteur du site public"
TOUS = "Tous les comptes de Cabinet Exemple"

MENU_PANNEAU_CABINET = (
    "Tableau de bord | La société | Ventes : Clients · Factures · Avoirs · Paiements · Clôtures du jour · "
    "E-reporting · Registre sécurisé · Télécharger les documents | Catalogue : Services | Achats : "
    "Factures d'achat | Paramètres : Coordonnées · Équipe de l'établissement · Factures · Relances · "
    "Données personnelles · Paiement en ligne"
)

MENU_ADMIN_CABINET = (
    "Tableau de bord | Comptes | Établissements | Paramètres fiscaux | Ventes | Recettes | "
    "Charges | TVA | Facture électronique | Télécharger les documents | Finances : Banque · Trésorerie · "
    "Impôts et taxes · Rémunérations · Associés et dividendes | Comptabilité : Tenue de l'exercice · Écritures · "
    "Grand livre · Balance · Lettrage · Immobilisations · Clôture de l'exercice · Fichier des écritures | "
    "Intégrations | Règles fiscales · Veille et mises à jour"
)

# ---------------------------------------------------------------------------
# Écrans existants à changer
# ---------------------------------------------------------------------------
EXISTANTS = [
    # --- Panneau d'un établissement du cabinet ---
    {
        "page": "images-module-1d/REF-13-menu-proprietaire-panneau-du-cabinet.html",
        "compte": CLAIRE,
        "changement": (
            "Menu de référence du panneau de Cabinet Exemple · Lyon 2e (et de Lyon 7e). Retirer « Caisse », "
            "« Les caisses », « Réglages de la caisse », « Produits », « Devis » (Q5 a) et « Postes reconnus » (Q6 a). "
            "Renommer « Clôtures de caisse » en « Clôtures du jour » et « Caisse sécurisée » en « Registre sécurisé » (Q1 a), "
            "« Factures et devis » en « Factures » (Q5 a). Le groupe « Catalogue » ne garde que « Services ». "
            "Menu obtenu : " + MENU_PANNEAU_CABINET + "."
        ),
    },
    {
        "page": "images-module-26/N26.1-panneau-etablissement-cabinet-ou-il-facture-ses.html",
        "compte": CLAIRE,
        "changement": (
            "Tableau de bord de Lyon 2e, remplacé par NC4. Retirer le bouton « Nouveau devis » (devient « Nouvelle "
            "facture »), les tuiles « Ventes du jour … 0 ticket, 0 facture », « Panier moyen » et « Caisses · Aucune "
            "caisse ouverte · Les caisses ». À leur place : « Facturé ce mois-ci » (HT, nombre de factures), "
            "« Encaissé ce mois-ci » et « Restant dû » (dont en retard). Garder « Chiffre d'affaires » et l'« À faire » "
            "des factures. Pastille « CE … LY2 » corrigée en « CA … CAB » (données fixes). L'annotation « aucune vente "
            "de comptoir aujourd'hui » disparaît. Menu : celui de REF-13 corrigé."
        ),
    },
    {
        "page": "images-module-1d/NC3-factures-d-achat-recues-cabinet.html",
        "compte": CLAIRE,
        "changement": (
            "La page reste telle quelle (factures d'achat reçues, onglet « Reçues » seul). Seul le menu de gauche "
            "change : celui de REF-13 corrigé (sans « Caisse », « Les caisses », « Réglages de la caisse », "
            "« Produits », « Devis », « Postes reconnus »)."
        ),
    },
    {
        "page": "images-module-04/E4.3-fiche-client-reprendre-l-identite.html",
        "compte": CLAIRE,
        "changement": (
            "Page d'un établissement du cabinet montrée au mauvais compte et au mauvais établissement : « H. Perrin, "
            "Responsable » à « Paris · Siège (SIE) », alors qu'un cabinet n'a pas de responsable (equipe-du-cabinet.md "
            "l. 15) et que son établissement est Cabinet Exemple · Lyon 2e (CAB). À refaire pour Claire D., "
            "« Propriétaire · Cabinet Exemple », sur Lyon 2e, avec le menu de REF-13 corrigé (le menu actuel montre "
            "« Caisse », « Devis », « Les caisses », « Produits », « Fournisseurs », « Avoirs fournisseur », "
            "« Inventaire d'ouverture », « Livre de police », « Postes reconnus » et « Prix de vente »). Le client devient un client lié d'un dossier (SAS Atelier Morel, SIREN 001 122 332), "
            "pas SAS Nettoyage Pro Est. Retirer « Nouveau devis » (Q5 a), garder « Nouvelle facture » et « Reprendre "
            "l'identité du dossier ». Même changement sur sa copie images-module-1d/images-module-04-E4.3-fiche-client-"
            "reprendre-l-identite.html."
        ),
    },
    {
        "page": "images-module-1d/images-module-04-E4.3-fiche-client-reprendre-l-identite.html",
        "compte": CLAIRE,
        "changement": "Copie de E4.3 : mêmes changements que E4.3 (compte, établissement, menu, client, « Nouveau devis » retiré).",
    },
    {
        "page": "images-module-2c/PR6-postes-reconnus-etablissement-cabinet.html",
        "compte": CLAIRE,
        "changement": (
            "Q6 a (recommandé) : la page n'existe plus pour un établissement du cabinet, aucun compte d'un cabinet "
            "n'ouvrant jamais son compte avec son identifiant (connexion-et-securite.md l. 74) ; l'entrée « Postes "
            "reconnus » quitte le menu. Q6 b : la page reste telle quelle, seul son menu suit REF-13 corrigé. "
            "Même décision pour sa copie images-module-1d/images-module-2c-PR6-postes-reconnus-etablissement-cabinet.html."
        ),
    },
    {
        "page": "images-module-1d/images-module-2c-PR6-postes-reconnus-etablissement-cabinet.html",
        "compte": CLAIRE,
        "changement": "Copie de PR6 : même décision que PR6 (retirée si Q6 a, menu corrigé si Q6 b).",
    },
    {
        "page": "images-module-2c/N2c-reconnaitre-ce-navigateur-etablissement-cabinet.html",
        "compte": CLAIRE,
        "changement": "Fenêtre « Reconnaître ce navigateur » d'un établissement du cabinet : retirée si Q6 a ; si Q6 b, seul le menu suit REF-13 corrigé.",
    },
    {
        "page": "images-module-2c/N2c-reconnaitre-ce-navigateur-etablissement-cabinet-apres.html",
        "compte": CLAIRE,
        "changement": "Après « Reconnaître ce navigateur » : retirée si Q6 a ; si Q6 b, seul le menu suit REF-13 corrigé.",
    },
    {
        "page": "images-module-2c/N2c-retirer-poste-etablissement-cabinet-fenetre.html",
        "compte": CLAIRE,
        "changement": "Fenêtre « Retirer ce poste » d'un établissement du cabinet : retirée si Q6 a ; si Q6 b, seul le menu suit REF-13 corrigé.",
    },
    {
        "page": "images-module-2c/N2c-retirer-poste-etablissement-cabinet-fenetre-apres.html",
        "compte": CLAIRE,
        "changement": "Après « Retirer ce poste » : retirée si Q6 a ; si Q6 b, seul le menu suit REF-13 corrigé.",
    },
    {
        "page": "images-module-17/N17.5-honoraires-lecture-sans-droit-de-vendre.html",
        "compte": PAUL,
        "changement": (
            "Le message « Votre rôle ne permet pas d'émettre une facture dans l'établissement de facturation. » est "
            "faux : ce n'est pas un rôle du dossier mais une autorisation d'établissement (equipe-du-cabinet.md l. 15). "
            "Il devient « Vous n'êtes pas autorisé à facturer dans Cabinet Exemple · Lyon 2e : le propriétaire du "
            "cabinet vous le coche dans « Équipe de l'établissement ». ». Même changement sur sa copie de "
            "images-module-1d."
        ),
    },
    {
        "page": "images-module-1d/images-module-17-N17.5-honoraires-lecture-sans-droit-de-vendre.html",
        "compte": PAUL,
        "changement": "Copie de N17.5 lecture sans droit : même message corrigé.",
    },
    {
        "page": "images-module-17/N17.5-honoraires-a-facturer-liste.html",
        "compte": CLAIRE,
        "changement": (
            "Rien ne change pour la caisse. Ajouter au-dessus de la liste un bouton « Ajouter des honoraires "
            "complémentaires » (NC16), un onglet « Mises de côté » (NC17) et un onglet « Rentabilité » (NC19) ; "
            "sur une ligne « À préciser », le bouton « Émettre » devient « Préciser et émettre » (NC18). Même "
            "changement sur sa copie de images-module-1d."
        ),
    },
    {
        "page": "images-module-1d/images-module-17-N17.5-honoraires-a-facturer-liste.html",
        "compte": CLAIRE,
        "changement": "Copie de la liste des honoraires : mêmes ajouts (NC16, NC17, NC18, NC19).",
    },
    {
        "page": "images-module-17/N17.5-honoraires-emettre-une-facture.html",
        "compte": CLAIRE,
        "changement": "La liste montrée sous la fenêtre reçoit les mêmes ajouts que la liste (bouton « Ajouter des honoraires complémentaires », onglets « Mises de côté » et « Rentabilité », « Préciser et émettre » sur la ligne de 0641). Même changement sur sa copie de images-module-1d.",
    },
    {
        "page": "images-module-1d/images-module-17-N17.5-honoraires-emettre-une-facture.html",
        "compte": CLAIRE,
        "changement": "Copie de N17.5 émettre une facture : mêmes ajouts sur la liste du fond.",
    },
    {
        "page": "images-module-17/N17.5-honoraires-mettre-de-cote.html",
        "compte": CLAIRE,
        "changement": "La liste du fond reçoit les mêmes ajouts que la liste ; après « Mettre de côté », la ligne passe dans l'onglet « Mises de côté » (NC17).",
    },
    {
        "page": "images-module-17/N17.5-honoraires-facturer-apres-emission-cinq-factures.html",
        "compte": CLAIRE,
        "changement": "La ligne restante de 0641 (« À préciser ») porte « Préciser et émettre » (NC18) ; la page reçoit le bouton « Ajouter des honoraires complémentaires » et les onglets « Mises de côté » et « Rentabilité ».",
    },
    # --- Administration de la société du cabinet ---
    {
        "page": "images-module-1d/REF-14-menu-proprietaire-administration-du-cabinet.html",
        "compte": CLAIRE,
        "changement": (
            "Menu de référence de l'administration de la société du cabinet. Retirer « Les caisses » (le cabinet n'a "
            "aucune caisse), « Fournisseurs » (une société dont aucun établissement n'a « Revente d'articles » n'a "
            "aucune fiche de fournisseur, catalogue.md l. 98) et « Achats et dépenses » (sans facture d'achat, "
            "activites-et-limites.md l. 44, la page ne répéterait que « Charges »). Le reste ne change pas. Menu obtenu : " + MENU_ADMIN_CABINET + "."
        ),
    },
    {
        "page": "images-module-26/N25.2-administration-societe-cabinet-vue-proprietaire.html",
        "compte": CLAIRE,
        "changement": (
            "Retirer la carte « Pour information · Équipe : 1 compte a encore son identifiant pour mot de passe : il "
            "n'ouvre son compte que depuis un poste reconnu de l'établissement. » : un membre du cabinet n'ouvre "
            "jamais son compte avec son identifiant (connexion-et-securite.md l. 74). Corriger les SIRET "
            "« 00990011900016 » et « 00990011900024 » en « 009 900 119 00018 » (Lyon 2e) et « 009 900 119 26328 » "
            "(Lyon 7e), comme R13.5 et les données fixes. Menu : celui de REF-14 corrigé : retirer « Les caisses » et « Fournisseurs », "
            "remettre « Trésorerie », « Impôts et taxes » et « Associés et dividendes », qui y manquent (« Achats et "
            "dépenses » y manque déjà, comme le veut REF-14 corrigé)."
        ),
    },
    {
        "page": "images-module-1d/NC1-menu-du-compte-administration-du-cabinet.html",
        "compte": CLAIRE,
        "changement": "Le menu du compte reste tel quel. Seul le menu de gauche suit REF-14 corrigé : sans « Les caisses » ni « Fournisseurs », avec « Trésorerie », « Impôts et taxes » et « Associés et dividendes », qui y manquent.",
    },
    {
        "page": "images-module-1d/NC2-comptes-administration-du-cabinet.html",
        "compte": CLAIRE,
        "changement": "La page « Comptes » reste telle quelle. Seul le menu de gauche suit REF-14 corrigé : sans « Les caisses » ni « Fournisseurs », avec « Trésorerie », « Impôts et taxes » et « Associés et dividendes ».",
    },
    {
        "page": "images-module-26b/N26.22-administration-societe-cabinet-page-comptes.html",
        "compte": CLAIRE,
        "changement": "La page « Comptes » reste telle quelle. Seul le menu de gauche suit REF-14 corrigé : sans « Les caisses » ni « Fournisseurs », avec « Trésorerie », « Impôts et taxes » et « Associés et dividendes ».",
    },
    {
        "page": "images-module-13/R13.5-etablissements-societe-du-cabinet.html",
        "compte": CLAIRE,
        "changement": (
            "« Créer un établissement » ouvre le parcours du cabinet NC8 → NC9 → NC10 (sans activités ni caisse), "
            "jamais celui d'une entreprise (A-creation). « Gérer » ouvre la fiche de l'établissement sans aucune "
            "activité. Menu : REF-14 corrigé. Le reste ne change pas."
        ),
    },
    {
        "page": "images-module-13/R13.1-regime-de-tva-societe-du-cabinet.html",
        "compte": CLAIRE,
        "changement": (
            "Ne proposer à un cabinet que les régimes qui lui vont : « Réel normal » (mensuel ou trimestriel) et "
            "« Franchise en base ». Retirer « Régime simplifié agricole », « Remboursement forfaitaire agricole » et "
            "« Activité exonérée » (l'expertise comptable est une prestation taxable). « aucun de vos établissements "
            "… ne peut vendre » devient « … ne peut facturer ». L'aide de l'option pour les débits perd « ou si votre "
            "activité est principalement de la vente de marchandises ». Menu : REF-14 corrigé."
        ),
    },
    {
        "page": "images-module-13/R13.1-regime-de-tva-societe-du-cabinet-apres.html",
        "compte": CLAIRE,
        "changement": "Page après l'enregistrement : la liste des régimes y est déjà réduite aux trois qui vont au cabinet. Seule l'aide de l'option pour les débits perd « ou si votre activité est principalement de la vente de marchandises ». Menu : REF-14 corrigé.",
    },
    {
        "page": "images-module-13/R13.1-credit-de-tva-de-depart-societe-du-cabinet.html",
        "compte": CLAIRE,
        "changement": "Rien ne change dans la page. Seul le menu de gauche suit REF-14 corrigé.",
    },
    {
        "page": "images-module-13/R13.1-credit-de-tva-de-depart-societe-du-cabinet-apres.html",
        "compte": CLAIRE,
        "changement": "Rien ne change dans la page. Seul le menu de gauche suit REF-14 corrigé.",
    },
    # --- Espace du cabinet ---
    {
        "page": "images-module-24/N24.1-fenetre-changer-votre-formule-vos-options-cabine.html",
        "compte": CLAIRE,
        "changement": (
            "Fenêtre « Changer votre formule et vos options » d'un cabinet : chaque formule dit ce qu'elle apporte à un "
            "cabinet. Simple : « Facturer et encaisser vos honoraires, factures d'achat reçues, facture électronique, "
            "l'espace du cabinet » ; Étendue : « + la TVA en temps réel, les charges, les chiffres clés et la "
            "trésorerie » ; Complète : « + la comptabilité générale du cabinet et le paiement de vos factures par un "
            "lien ». Retirer « vendre, encaisser, acheter et stocker », « devis en ligne », le stock bas, la fidélité et "
            "« Votre comptable · Votre déclaration de TVA déposée par votre cabinet » (un cabinet ne peut pas être le "
            "client d'un cabinet). L'Essentielle n'est pas proposée (Q4 a). « Ce qu'il vous faut » ne propose que des "
            "cases qui vont à un cabinet. Les options restent Établissements, Comptes et Factures, jamais « Caisses »."
        ),
    },
    {
        "page": "images-module-24/N24.1-fenetre-changer-votre-formule-vos-options-cabine-apres.html",
        "compte": CLAIRE,
        "changement": "Page « Abonnement » après le changement : « Formule Étendue · chaque mois · tout de l'Essentielle, plus … » devient « Formule Étendue · chaque mois · facturer vos honoraires, plus la TVA en temps réel, les charges, les chiffres clés et la trésorerie ; l'espace du cabinet est dans chaque formule » (Q4 a). Le tableau du mois n'a jamais de ligne « Caisses ».",
    },
    {
        "page": "images-module-24/N24.1-abonnement-cabinet.html",
        "compte": CLAIRE,
        "changement": (
            "La ligne de la formule décrit la formule pour un cabinet (sans « tout de l'Essentielle » si Q4 a). Le "
            "tableau du mois n'a jamais de ligne « Caisses ». Même changement sur sa copie de images-module-1d."
        ),
    },
    {
        "page": "images-module-24/N24.1-abonnement-cabinet-espace-du-cabinet.html",
        "compte": CLAIRE,
        "changement": (
            "« Formule Étendue · tout de l'Essentielle, plus … » devient « Formule Étendue · facturer vos honoraires, "
            "plus la TVA en temps réel, les charges, les chiffres clés et la trésorerie ; l'espace du cabinet est dans "
            "chaque formule » (Q4 a). Jamais de ligne « Caisses ». Même changement sur sa copie de images-module-1d."
        ),
    },
    {
        "page": "images-module-21/N21.1-fenetre-noter-demande-espace-cabinet.html",
        "compte": CLAIRE,
        "changement": "Le canal « Au comptoir » devient « En personne » : un cabinet n'a pas de comptoir.",
    },
    {
        "page": "donnees-fixes-des-images.md",
        "compte": CLAIRE,
        "changement": (
            "Ligne 79 : « Claire D. voit « Caisse » dans le panneau de Cabinet Exemple · Lyon 2e » devient « Claire D. "
            "n'a ni « Caisse », ni « Les caisses », ni « Réglages de la caisse » dans le panneau de Cabinet Exemple · "
            "Lyon 2e, où elle a coché « Je facture moi-même ici » ». Le membre du cabinet de D5 et D6 (L. Garnier) "
            "est de Cabinet Exemple, pas de Cabinet Delmas Expertise."
        ),
    },
    # --- Inscription et connexion ---
    {
        "page": "images-module-2/A1-inscription-type.html",
        "compte": DELMAS,
        "changement": (
            "La carte « Cabinet d'expertise comptable » ajoute : « vos établissements, où vous facturez vos "
            "honoraires, sans caisse ». Le reste ne change pas."
        ),
    },
    {
        "page": "images-module-2/A2-inscription-cabinet.html",
        "compte": DELMAS,
        "changement": "Les étapes d'un cabinet : « 5 Votre vente » devient « 5 Votre facturation » (NC12).",
    },
    {
        "page": "images-module-2/A2-cabinet-code.html",
        "compte": DELMAS,
        "changement": "Les étapes d'un cabinet : « 5 Votre vente » devient « 5 Votre facturation ». Le reste ne change pas.",
    },
    {
        "page": "images-module-2/A3-inscription-proprietaire.html",
        "compte": DELMAS,
        "changement": (
            "Page d'une entreprise : rien ne change pour elle. Pour un cabinet, son ruban d'étapes dit « 5 Votre "
            "facturation » et le lien de l'e-mail mène à NC11 (pas à L1)."
        ),
    },
    {
        "page": "images-module-2/D5-2fa-obligatoire.html",
        "compte": GARNIER,
        "changement": "Rien ne change pour la caisse. Données fixes : « Membre du cabinet · Cabinet Delmas Expertise » devient « Membre du cabinet · Cabinet Exemple ». Même changement sur sa copie de images-module-1d.",
    },
    {
        "page": "images-module-2b/D6-2fa-plus-de-code-cabinet.html",
        "compte": GARNIER,
        "changement": "Rien ne change pour la caisse. Données fixes : « Cabinet Delmas Expertise » devient « Cabinet Exemple ». Même changement sur sa copie de images-module-1d.",
    },
    # --- Site public ---
    {
        "page": "site-public/SP6-cabinets.html",
        "compte": VISITEUR,
        "changement": (
            "Ajouter un bloc « Votre abonnement », pour montrer seulement : le cabinet prend la Simple, l'Étendue ou la "
            "Complète (Q4 a), sans prix par dossier ; l'espace du cabinet est dans chaque formule ; ses établissements "
            "facturent ses honoraires sans caisse ; options : établissements, comptes (chaque membre est un compte) et "
            "factures. Le vrai choix se fait dans l'espace du cabinet."
        ),
    },
    {
        "page": "site-public/SP8-abonnements.html",
        "compte": VISITEUR,
        "changement": (
            "À faire avec le lot W27, qui y ajoute l'option « Caisses » : sous cette option, la phrase « Sans objet "
            "pour un cabinet d'expertise comptable, qui n'a pas de caisse. » et un renvoi à la page des cabinets."
        ),
    },
]

# ---------------------------------------------------------------------------
# Menus : une décision par entrée
# ---------------------------------------------------------------------------
def m(compte, entree, decision, remplacement):
    return {"compte": compte, "entree": entree, "decision": decision, "remplacement": remplacement}

REF11 = "Espace du cabinet (REF-11) · "
REF13 = "Panneau de Cabinet Exemple · Lyon 2e et Lyon 7e (REF-13) · "
REF14 = "Administration de la société du cabinet (REF-14) · "

MENUS = [
    # Espace du cabinet, Claire D.
    m(CLAIRE, REF11 + "Accueil", "garder", "Premières étapes avec « Choisir votre formule » (NC14)."),
    m(CLAIRE, REF11 + "Dossiers", "garder", "Rien à changer."),
    m(CLAIRE, REF11 + "Portefeuille", "garder", "Rien à changer."),
    m(CLAIRE, REF11 + "Juridique", "garder", "Rien à changer."),
    m(CLAIRE, REF11 + "Échéancier", "garder", "Rien à changer."),
    m(CLAIRE, REF11 + "Messagerie", "garder", "Rien à changer."),
    m(CLAIRE, REF11 + "Dossiers 0427 à 0731 (un par client)", "garder", "Rien à changer : la caisse d'un client reste lisible dans son dossier, c'est la sienne."),
    m(CLAIRE, REF11 + "Nouveau dossier", "garder", "Rien à changer (l'établissement de facturation s'y choisit déjà)."),
    m(CLAIRE, REF11 + "Membres et équipes", "garder", "Rien à changer : les autorisations d'établissement se cochent dans « Équipe de l'établissement » (NC6)."),
    m(CLAIRE, REF11 + "Identité du cabinet", "garder", "Rien à changer."),
    m(CLAIRE, REF11 + "Vérification", "garder", "La validation ne propose jamais d'ouvrir une caisse (contraire de W27 pour une entreprise)."),
    m(CLAIRE, REF11 + "Télécharger les documents", "garder", "Rien à changer : ce sont les documents des clients."),
    m(CLAIRE, REF11 + "Honoraires à facturer", "garder", "Ajouts : honoraires complémentaires (NC16), mises de côté (NC17), ligne à préciser (NC18), rentabilité (NC19)."),
    m(CLAIRE, REF11 + "Mon temps", "garder", "Rien à changer."),
    m(CLAIRE, REF11 + "Journal d'audit", "garder", "Rien à changer."),
    m(CLAIRE, REF11 + "Données personnelles", "garder", "Canal « En personne » au lieu de « Au comptoir »."),
    m(CLAIRE, REF11 + "Abonnement", "garder", "Formules décrites pour un cabinet, sans l'Essentielle (Q4 a), jamais l'option « Caisses »."),
    m(CLAIRE, REF11 + "Assistance de PILIQI", "garder", "Rien à changer."),
    m(CLAIRE, REF11 + "Veille et mises à jour", "garder", "Rien à changer."),
    m(CLAIRE, REF11 + "Journal des dossiers", "garder", "Rien à changer."),
    m(CLAIRE, REF11 + "Règles fiscales 2027.4", "garder", "Rien à changer."),
    m(CLAIRE, "Menu du compte (NC1, R26.1) · Espace du cabinet, Mes établissements, Administration de la société", "garder", "Rien à changer."),
    # Membres du cabinet
    m(PAUL, "Espace du cabinet (REF-12) · toutes ses entrées (Accueil, Dossiers, Portefeuille, Juridique, Échéancier, Messagerie, ses dossiers, Membres et équipes, Identité du cabinet, Vérification, Télécharger les documents, Honoraires à facturer, Mon temps, Veille et mises à jour, Journal des dossiers, Règles fiscales)", "garder", "Rien à changer, sauf le message de refus d'émission (N17.5 lecture sans droit)."),
    m(PAUL, "Menu du compte (N26.2) · Mes établissements", "garder", "Rien à changer : l'entrée n'apparaît que si le propriétaire lui coche au moins une autorisation d'établissement (ecrans.md l. 100 et l. 103)."),
    m(PAUL, "Panneau de Cabinet Exemple · Lyon 2e, s'il y est autorisé à facturer", "nouveau", "Menu NC5 : seulement les entrées de ses autorisations de facturation, jamais Caisse, Les caisses, Produits, Devis, Postes reconnus ni Réglages."),
    m(INES, "Espace du cabinet · toutes ses entrées (Accueil, Dossiers, Membres et équipes, Identité du cabinet, Vérification, Télécharger les documents, Portefeuille, Échéancier, Mon temps, Messagerie, ses dossiers, Veille et mises à jour, Journal des dossiers, Règles fiscales)", "garder", "Rien à changer."),
    m(INES, "Menu du compte (N26.2) · sans « Mes établissements »", "garder", "Rien à changer (aucune autorisation d'établissement dans les données fixes)."),
    m(SARAH, "Espace du cabinet · toutes ses entrées (Accueil, Dossiers, Membres et équipes, Identité du cabinet, Vérification, Télécharger les documents, Portefeuille, Échéancier, Messagerie, ses dossiers, Veille et mises à jour, Journal des dossiers, Règles fiscales)", "garder", "Rien à changer."),
    m(MARC, "Espace du cabinet · toutes ses entrées (Accueil, Dossiers, Membres et équipes, Identité du cabinet, Vérification, Télécharger les documents, Portefeuille, Juridique, Échéancier, Messagerie, ses dossiers, Veille et mises à jour, Journal des dossiers, Règles fiscales)", "garder", "Rien à changer."),
    m(GARNIER, "Espace du cabinet · toutes ses entrées (Accueil, Dossiers, Membres et équipes, Identité du cabinet, Vérification, Télécharger les documents, Portefeuille, Échéancier, Messagerie, Veille et mises à jour, Journal des dossiers, Règles fiscales)", "garder", "Rien à changer (D5 et D6 : nom du cabinet à corriger)."),
    # Panneau d'un établissement du cabinet, Claire D.
    m(CLAIRE, REF13 + "Tableau de bord", "garder", "Refait sans caisse ni ticket (NC4)."),
    m(CLAIRE, REF13 + "La société", "garder", "Rien à changer."),
    m(CLAIRE, REF13 + "Caisse", "retirer", "Aucune : les honoraires se facturent par « Factures »."),
    m(CLAIRE, REF13 + "Clients", "garder", "Fiche sans « Nouveau devis » (Q5 a) ; la fiche d'un client lié naît de la lettre de mission."),
    m(CLAIRE, REF13 + "Devis", "retirer", "La lettre de mission du dossier tient lieu de devis (Q5 a). Si Q5 b : garder."),
    m(CLAIRE, REF13 + "Factures", "garder", "Sans « Factures récurrentes » : les honoraires de chaque période viennent de « Honoraires à facturer », depuis la lettre de mission (décision de Claude, option recommandée)."),
    m(CLAIRE, REF13 + "Avoirs", "garder", "Rien à changer."),
    m(CLAIRE, REF13 + "Paiements", "garder", "Modes : virement, chèque, carte bancaire, prélèvement noté, lien de paiement (Complète), espèces selon Q2 ; jamais titres-restaurant ni chèques-vacances."),
    m(CLAIRE, REF13 + "Les caisses", "retirer", "Aucune."),
    m(CLAIRE, REF13 + "Clôtures de caisse", "renommer", "« Clôtures du jour » (nom proposé par W27, sa question 4) : clôtures de la journée, du mois et de l'exercice faites seules par PILIQI, sans ticket Z de caisse ni comptage (Q1 a, NC20)."),
    m(CLAIRE, REF13 + "E-reporting", "garder", "Rien à changer (honoraires facturés à des particuliers et paiements des prestations)."),
    m(CLAIRE, REF13 + "Caisse sécurisée", "renommer", "« Registre sécurisé » : attestation, intégrité, journal des événements, sans événement de caisse (Q1 a, NC21)."),
    m(CLAIRE, REF13 + "Télécharger les documents", "garder", "Types réduits : factures, avoirs, paiements, clôtures, factures d'achat reçues ; ni tickets, ni Z de caisse, ni stock, ni rachats, ni dépôt-vente (NC15)."),
    m(CLAIRE, REF13 + "Produits", "retirer", "Aucune : un cabinet ne facture que des services."),
    m(CLAIRE, REF13 + "Services", "garder", "Seule entrée du groupe « Catalogue »."),
    m(CLAIRE, REF13 + "Factures d'achat", "garder", "Rien à changer (onglet « Reçues » seul, NC3)."),
    m(CLAIRE, REF13 + "Coordonnées", "garder", "Rien à changer."),
    m(CLAIRE, REF13 + "Équipe de l'établissement", "garder", "Refaite pour un cabinet : « Je facture moi-même ici » et autorisations de facturation des membres (NC6, NC7)."),
    m(CLAIRE, REF13 + "Postes reconnus", "retirer", "Aucune (Q6 a). Si Q6 b : garder PR6 tel quel."),
    m(CLAIRE, REF13 + "Factures et devis", "renommer", "« Factures » : réglages des factures et avoirs (mentions, mention de l'Ordre, conditions de paiement) (Q5 a)."),
    m(CLAIRE, REF13 + "Relances", "garder", "Rien à changer."),
    m(CLAIRE, REF13 + "Réglages de la caisse", "retirer", "Aucune : ni moyens de paiement de la caisse, ni fond de caisse."),
    m(CLAIRE, REF13 + "Données personnelles", "garder", "Canal « En personne » au lieu de « Au comptoir »."),
    m(CLAIRE, REF13 + "Paiement en ligne", "garder", "Rien à changer (Complète)."),
    m(CLAIRE, REF13 + "À faire et cloche de l'établissement", "garder", "Jamais de carte de caisse (caisse ouverte, clôture du jour, écart de comptage), de stock, d'inventaire ni de livre de police."),
    # Administration de la société du cabinet, Claire D.
    m(CLAIRE, REF14 + "Tableau de bord", "garder", "N25.2 corrigé (carte d'identifiant retirée, SIRET corrigés)."),
    m(CLAIRE, REF14 + "Comptes", "garder", "Rien à changer (seul geste : « Transmettre la propriété »)."),
    m(CLAIRE, REF14 + "Établissements", "garder", "« Créer un établissement » : parcours du cabinet NC8 à NC10 ; fiche sans activités."),
    m(CLAIRE, REF14 + "Paramètres fiscaux", "garder", "Régimes proposés : réel normal et franchise en base seulement."),
    m(CLAIRE, REF14 + "Les caisses", "retirer", "Aucune."),
    m(CLAIRE, REF14 + "Ventes", "garder", "Factures et avoirs des établissements, sans tickets ni Z de caisse."),
    m(CLAIRE, REF14 + "Recettes", "garder", "Encaissements des factures, sans ticket."),
    m(CLAIRE, REF14 + "Achats et dépenses", "retirer", "Aucune : sans facture d'achat (activites-et-limites.md l. 44), la page ne répéterait que « Charges », où vont les factures reçues importées."),
    m(CLAIRE, REF14 + "Fournisseurs", "retirer", "Aucune : une société dont aucun établissement n'a « Revente d'articles » n'a aucune fiche de fournisseur (catalogue.md l. 98)."),
    m(CLAIRE, REF14 + "Charges", "garder", "Rien à changer."),
    m(CLAIRE, REF14 + "TVA", "garder", "Rien à changer."),
    m(CLAIRE, REF14 + "Facture électronique", "garder", "Rien à changer."),
    m(CLAIRE, REF14 + "Télécharger les documents", "garder", "Mêmes types réduits que NC15, pour toute la société."),
    m(CLAIRE, REF14 + "Banque", "garder", "Rien à changer."),
    m(CLAIRE, REF14 + "Trésorerie", "garder", "Rien à changer."),
    m(CLAIRE, REF14 + "Impôts et taxes", "garder", "Rien à changer."),
    m(CLAIRE, REF14 + "Rémunérations", "garder", "Rien à changer (salaires de l'équipe du cabinet)."),
    m(CLAIRE, REF14 + "Associés et dividendes", "garder", "Rien à changer."),
    m(CLAIRE, REF14 + "Tenue de l'exercice", "garder", "Rien à changer."),
    m(CLAIRE, REF14 + "Écritures", "garder", "Rien à changer."),
    m(CLAIRE, REF14 + "Grand livre", "garder", "Rien à changer."),
    m(CLAIRE, REF14 + "Balance", "garder", "Rien à changer."),
    m(CLAIRE, REF14 + "Lettrage", "garder", "Rien à changer."),
    m(CLAIRE, REF14 + "Immobilisations", "garder", "Rien à changer."),
    m(CLAIRE, REF14 + "Clôture de l'exercice", "garder", "Rien à changer."),
    m(CLAIRE, REF14 + "Fichier des écritures", "garder", "Rien à changer."),
    m(CLAIRE, REF14 + "Intégrations", "garder", "Rien à changer."),
    m(CLAIRE, REF14 + "Règles fiscales 2027.4 · Veille et mises à jour", "garder", "Rien à changer."),
    m(CLAIRE, REF14 + "À faire et cloche de la société", "garder", "Jamais de carte de caisse, de stock ni de compte qui a encore son identifiant pour mot de passe."),
]

# ---------------------------------------------------------------------------
# Écrans à dessiner
# ---------------------------------------------------------------------------
D = "images-module-1d/"
NOUVEAUX = [
    {
        "nom": D + "NC4-tableau-de-bord-etablissement-du-cabinet.html",
        "depart": "images-module-1d/NC1-menu-du-compte-administration-du-cabinet.html",
        "compte": CLAIRE,
        "bouton": "« Mes établissements » › « Cabinet Exemple · Lyon 2e » du menu du compte",
        "modele": "images-module-26/N26.1-panneau-etablissement-cabinet-ou-il-facture-ses.html",
        "regle": (
            "Le tableau de bord d'un établissement du cabinet montre « Nouvelle facture », le facturé et l'encaissé du "
            "mois, le restant dû dont en retard, le chiffre d'affaires et l'« À faire » des factures ; jamais de "
            "ticket, de panier moyen ni de caisse (décision de l'éditeur, précisée par Claude, option recommandée)."
        ),
    },
    {
        "nom": D + "NC5-menu-membre-autorise-a-facturer-panneau-du-cabinet.html",
        "depart": "NC22-menu-du-compte-paul-r-autorise-a-facturer (nouveau)",
        "compte": PAUL,
        "bouton": "« Mes établissements » › « Cabinet Exemple · Lyon 2e » du menu du compte (état dessiné : après que Claire D. lui a coché ses autorisations dans NC7 ; les données fixes n'en donnent à aucun membre)",
        "modele": "images-module-1d/REF-13-menu-proprietaire-panneau-du-cabinet.html",
        "regle": (
            "Le menu d'un membre du cabinet dans un établissement du cabinet ne montre que les entrées de ses "
            "autorisations de facturation : tableau de bord, clients, factures, avoirs, paiements, relances, et, s'il y "
            "est autorisé, clôtures, factures d'achat reçues et téléchargements (décision de l'éditeur, précisée par "
            "Claude, option recommandée)."
        ),
    },
    {
        "nom": D + "NC6-equipe-etablissement-du-cabinet.html",
        "depart": "images-module-1d/REF-13-menu-proprietaire-panneau-du-cabinet.html",
        "compte": CLAIRE,
        "bouton": "Entrée « Équipe de l'établissement » du menu",
        "modele": "images-module-1/B-equipe.html",
        "regle": (
            "« Équipe de l'établissement » d'un établissement du cabinet montre la case « Je facture moi-même ici » du "
            "propriétaire (mot de passe redemandé, décochable à tout moment, sans caisse personnelle) et les membres du "
            "cabinet avec leurs autorisations de facturation, sans rôle d'établissement, sans identifiant de 8 chiffres "
            "et sans « Créer un compte » : les membres se créent dans « Membres et équipes » (décision de l'éditeur, "
            "précisée par Claude, option recommandée)."
        ),
    },
    {
        "nom": D + "NC7-autorisations-de-facturation-d-un-membre-fenetre.html",
        "depart": "NC6-equipe-etablissement-du-cabinet (nouveau)",
        "compte": CLAIRE,
        "bouton": "« Autorisations » sur la ligne de Paul R.",
        "modele": "images-module-1/B-autorisations-vendeur.html",
        "regle": (
            "Les autorisations d'un membre du cabinet dans un établissement du cabinet sont seulement celles de la "
            "facturation (clients, créer et émettre une facture ou un avoir, enregistrer un paiement, utiliser un "
            "avoir, relancer, lire les clôtures, factures d'achat reçues, télécharger les documents), jamais "
            "précochées ; aucune de caisse, de ticket, de vente sans stock, de devis, de produit, de stock ni de "
            "remise de caisse (décision de l'éditeur, précisée par Claude, option recommandée)."
        ),
    },
    {
        "nom": D + "NC8-creer-un-etablissement-du-cabinet-sirene.html",
        "depart": "images-module-13/R13.5-etablissements-societe-du-cabinet.html",
        "compte": CLAIRE,
        "bouton": "« Créer un établissement »",
        "modele": "images-module-1/A-creation-etape-1.html",
        "regle": (
            "Un cabinet crée un établissement en trois étapes : son SIRET lu au répertoire Sirene, « Votre "
            "facturation », puis le récapitulatif ; jamais l'étape des activités (décision de l'éditeur, précisée par "
            "Claude, option recommandée)."
        ),
    },
    {
        "nom": D + "NC9-creer-un-etablissement-du-cabinet-facturation.html",
        "depart": "NC8-creer-un-etablissement-du-cabinet-sirene (nouveau)",
        "compte": CLAIRE,
        "bouton": "« Continuer »",
        "modele": "images-module-1/A-creation-etape-3.html",
        "regle": (
            "L'étape « Votre facturation » propose seulement « Je facture moi-même ici », avec ce qu'elle donne "
            "(émettre factures et avoirs, enregistrer les paiements), sans caisse personnelle, sans ticket et sans "
            "vente sans stock (décision de l'éditeur, précisée par Claude, option recommandée)."
        ),
    },
    {
        "nom": D + "NC10-creer-un-etablissement-du-cabinet-recapitulatif.html",
        "depart": "NC9-creer-un-etablissement-du-cabinet-facturation (nouveau)",
        "compte": CLAIRE,
        "bouton": "« Continuer »",
        "modele": "images-module-1/A-creation-etape-4.html",
        "regle": (
            "Le récapitulatif d'un établissement du cabinet dit son SIRET, son code, « Je facture moi-même ici » et "
            "son prix d'établissement en plus selon la formule, sans activité ni caisse ni option « Caisses » "
            "(décision de l'éditeur, précisée par Claude, option recommandée)."
        ),
    },
    {
        "nom": D + "NC11-inscription-cabinet-vos-etablissements.html",
        "depart": "images-module-2/A3-inscription-proprietaire.html",
        "compte": DELMAS,
        "bouton": "« Continuer », puis le lien de l'e-mail",
        "modele": "images-module-2/L1-lien-etablissements.html",
        "regle": (
            "À l'inscription d'un cabinet, l'étape « Vos établissements » fait cocher les SIRET gérés dans PILIQI, "
            "chacun avec son code, sans « Ce que cet établissement fait » (décision de l'éditeur, précisée par Claude, "
            "option recommandée)."
        ),
    },
    {
        "nom": D + "NC12-inscription-cabinet-votre-facturation.html",
        "depart": "NC11-inscription-cabinet-vos-etablissements (nouveau)",
        "compte": DELMAS,
        "bouton": "« Continuer »",
        "modele": "images-module-2/L2-lien-vente.html",
        "regle": (
            "À l'inscription d'un cabinet, l'étape 5 s'appelle « Votre facturation » : « Je facture moi-même ici » par "
            "établissement, sans caisse personnelle, ticket ni vente sans stock ; aucune facture réelle avant la "
            "validation (décision de l'éditeur, précisée par Claude, option recommandée)."
        ),
    },
    {
        "nom": D + "NC13-inscription-cabinet-confirmation.html",
        "depart": "NC12-inscription-cabinet-votre-facturation (nouveau)",
        "compte": DELMAS,
        "bouton": "« Continuer »",
        "modele": "images-module-2/L3-lien-confirmation.html",
        "regle": (
            "La confirmation de l'inscription d'un cabinet liste ses établissements sans activité et « Votre "
            "facturation » au lieu de « Votre vente » (décision de l'éditeur, précisée par Claude, option recommandée)."
        ),
    },
    {
        "nom": D + "NC14-accueil-cabinet-avant-validation-votre-formule.html",
        "depart": "images-module-2d/VC3-courrier-attente.html",
        "compte": CLAIRE,
        "bouton": "Entrée « Accueil » du menu de l'espace du cabinet, avant la saisie du code du courrier",
        "modele": "images-module-24/N24.11-premieres-etapes-votre-formule.html",
        "regle": (
            "Avant la validation, l'accueil du cabinet montre ses étapes et, dessous, la carte « Votre formule » : la "
            "Simple, « Chaque mois » et aucune facture en plus choisis d'office, modifiables jusqu'à la saisie du code "
            "du courrier, qui valide la société ; ensuite, « Abonnement » seul ; les formules et « Ce qu'il vous "
            "faut » ne disent que ce qui va à un cabinet, jamais l'option « Caisses » (décision de l'éditeur, précisée "
            "par Claude, option recommandée)."
        ),
    },
    {
        "nom": D + "NC15-telecharger-les-documents-etablissement-du-cabinet.html",
        "depart": "images-module-1d/REF-13-menu-proprietaire-panneau-du-cabinet.html",
        "compte": CLAIRE,
        "bouton": "Entrée « Télécharger les documents » du menu",
        "modele": "images-module-11/E11.3-telecharger-les-documents-lyon.html",
        "regle": (
            "Dans un établissement du cabinet, « Télécharger les documents » ne propose que les factures, les avoirs, "
            "le relevé des paiements, les clôtures et les factures d'achat reçues ; ni tickets, ni Z de caisse, ni "
            "état du stock, ni bons de rachat, ni dépôt-vente (décision de l'éditeur, précisée par Claude, option "
            "recommandée)."
        ),
    },
    {
        "nom": D + "NC16-honoraires-ajouter-des-honoraires-complementaires-fenetre.html",
        "depart": "images-module-17/N17.5-honoraires-a-facturer-liste.html",
        "compte": CLAIRE,
        "bouton": "« Ajouter des honoraires complémentaires »",
        "modele": "images-module-17/N17.5-honoraires-mettre-de-cote.html",
        "regle": (
            "« Ajouter des honoraires complémentaires » (propriétaire, signataire et chef de mission du dossier) "
            "saisit dossier, période, libellé, montant HT et taux de TVA ; la ligne arrive « Prête » dans « Honoraires "
            "à facturer », en ajout seul, inscrite au journal du dossier (production-comptable-du-cabinet.md l. 28 : "
            "« honoraires complémentaires saisis ») (décision de Claude, option recommandée)."
        ),
    },
    {
        "nom": D + "NC17-honoraires-mises-de-cote.html",
        "depart": "images-module-17/N17.5-honoraires-mettre-de-cote.html",
        "compte": CLAIRE,
        "bouton": "« Mettre de côté » de la fenêtre, puis l'onglet « Mises de côté »",
        "modele": "images-module-17/N17.5-honoraires-a-facturer-liste.html",
        "regle": (
            "Une ligne mise de côté se lit dans l'onglet « Mises de côté » avec son motif, son auteur et sa date ; "
            "« Remettre à facturer » la rend à la liste, inscrit au journal du dossier ; rien ne s'efface (décision de "
            "Claude, option recommandée)."
        ),
    },
    {
        "nom": D + "NC18-honoraires-preciser-et-emettre-fenetre.html",
        "depart": "images-module-17/N17.5-honoraires-a-facturer-liste.html",
        "compte": CLAIRE,
        "bouton": "« Préciser et émettre » sur la ligne « À préciser » (0641 Mobile Express, temps passé, 6,5 h à 92,00 €)",
        "modele": "images-module-17/N17.5-honoraires-emettre-une-facture.html",
        "regle": (
            "Une ligne au temps passé est « À préciser » tant que ses heures à facturer ne sont pas confirmées ; « Préciser "
            "et émettre » liste les saisies de temps de la période du dossier, lues dans « Mon temps » (personne, date, "
            "durée, tâche), fait confirmer les heures facturées et le libellé, au taux de la lettre de mission, puis "
            "émet comme « Émettre » ; une saisie de temps ne se corrige que dans « Mon temps », par la personne qui "
            "l'a faite (equipe-du-cabinet.md l. 43) (décision de Claude, option recommandée)."
        ),
    },
    {
        "nom": D + "NC19-honoraires-rentabilite-du-cabinet.html",
        "depart": "images-module-17/N17.5-honoraires-a-facturer-liste.html",
        "compte": CLAIRE,
        "bouton": "Onglet « Rentabilité »",
        "modele": "images-module-17/R17.4-mission-chef-de-mission.html",
        "regle": (
            "L'onglet « Rentabilité » des honoraires montre, par dossier et par mois, les honoraires facturés HT, le "
            "temps passé, le budget de la lettre de mission et l'honoraire par heure ; le propriétaire le lit pour "
            "tout le cabinet, le signataire et le chef de mission pour leurs dossiers (equipe-du-cabinet.md l. 43, "
            "règle sans écran) (décision de Claude, option recommandée)."
        ),
    },
    {
        "nom": D + "NC20-clotures-etablissement-du-cabinet.html",
        "depart": "images-module-1d/REF-13-menu-proprietaire-panneau-du-cabinet.html",
        "compte": CLAIRE,
        "bouton": "Entrée « Clôtures du jour » du menu (ancienne « Clôtures de caisse »)",
        "modele": "images-module-06/E6.7-clotures-onglets-et-archives.html",
        "regle": (
            "Dans un établissement du cabinet, les clôtures de la journée, du mois et de l'exercice se font seules et "
            "totalisent factures, avoirs et paiements, sans ticket Z de caisse, sans fond de caisse ni comptage ; "
            "l'entrée s'appelle « Clôtures du jour » (Q1 a) ; si le lot W27 dessine la page de l'établissement sans caisse, "
            "elle se reprend telle quelle (décision de Claude, option recommandée)."
        ),
    },
    {
        "nom": D + "NC21-registre-securise-etablissement-du-cabinet.html",
        "depart": "images-module-1d/REF-13-menu-proprietaire-panneau-du-cabinet.html",
        "compte": CLAIRE,
        "bouton": "Entrée « Registre sécurisé » du menu (ancienne « Caisse sécurisée »)",
        "modele": "images-module-06/E6.8-registre-attestation-et-archives.html",
        "regle": (
            "Le registre sécurisé d'un établissement du cabinet garde l'attestation, l'intégrité et le journal des "
            "événements de ses factures, avoirs et paiements, sans aucun événement de caisse (Q1 a) (décision de "
            "Claude, option recommandée)."
        ),
    },
    {
        "nom": D + "NC22-menu-du-compte-paul-r-autorise-a-facturer.html",
        "depart": "NC7-autorisations-de-facturation-d-un-membre-fenetre (nouveau)",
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
# Règles proposées et règles à réécrire
# ---------------------------------------------------------------------------
REGLES = [
    ("RC1", "Un cabinet d'expertise comptable n'a jamais de caisse : chacun de ses établissements est, pour toujours, un établissement sans caisse ; ni la validation de la société ou d'un établissement, ni ses réglages, ni sa formule ne lui proposent d'en ouvrir une, et l'option « Caisses » n'est jamais dans ses options (décision de l'éditeur, précisée par Claude, option recommandée)."),
    ("RC2", "L'espace du cabinet, l'administration de la société du cabinet et le panneau de chacun de ses établissements ne montrent que ce dont un cabinet a besoin : facturer et encaisser ses honoraires, recevoir ses factures d'achat, tenir sa TVA, ses charges et sa comptabilité, suivre ses dossiers ; aucune entrée, aucun bouton, aucune proposition de la palette (Ctrl K), aucune carte de l'« À faire » ou de la cloche et aucun choix de caisse, de ticket, de produit, de stock, de livre de police, de restauration, d'hébergement, de chantier ou de location (décision de l'éditeur, précisée par Claude, option recommandée)."),
    ("RC3", "Un établissement d'un cabinet n'a aucune activité : le choix des activités ne s'affiche ni à l'inscription, ni à la création d'un établissement, ni dans sa fiche (décision de l'éditeur, précisée par Claude, option recommandée ; Q3)."),
    ("RC4", "Dans un établissement du cabinet, la case du propriétaire s'appelle « Je facture moi-même ici » : cochée, elle lui donne les autorisations de facturation (créer et émettre une facture ou un avoir, enregistrer un paiement, utiliser un avoir), sans caisse personnelle ; elle se coche avec le mot de passe redemandé et se décoche à tout moment (décision de l'éditeur, précisée par Claude, option recommandée)."),
    ("RC5", "Les autorisations d'établissement d'un membre du cabinet sont seulement celles de la facturation, jamais précochées (décision de l'éditeur, précisée par Claude, option recommandée)."),
    ("RC6", "Sans caisse, les factures, avoirs et paiements d'un établissement du cabinet gardent leur enregistrement sécurisé et leurs clôtures de la journée, du mois et de l'exercice, faites seules par PILIQI, sans ticket Z de caisse, fond de caisse ni comptage ; les entrées s'appellent « Clôtures du jour » et « Registre sécurisé », les noms que propose W27 ; c'est la règle de l'établissement sans caisse du lot W27, appliquée au cabinet (décision de Claude, option recommandée ; Q1)."),
    ("RC7", "Les paiements d'un établissement du cabinet se notent par virement, chèque, carte bancaire, prélèvement fait hors de PILIQI, lien de paiement (Complète) et espèces sans caisse ; jamais par titres-restaurant ni chèques-vacances (décision de Claude, option recommandée ; Q2)."),
    ("RC8", "Un établissement du cabinet n'a pas de devis : la lettre de mission du dossier en tient lieu ; « Nouveau devis » et « Factures et devis » deviennent « Nouvelle facture » et « Factures » (décision de Claude, option recommandée ; Q5)."),
    ("RC9", "Un cabinet choisit la Simple, l'Étendue ou la Complète, chacune décrite pour un cabinet, sans « Votre comptable », sans stock ni fidélité ; l'Essentielle, dont le seul ajout (devis en ligne) ne lui sert pas, ne lui est pas proposée (décision de Claude, option recommandée ; Q4)."),
    ("RC10", "Avant la validation, l'accueil du cabinet montre sous ses étapes la carte « Votre formule », comme les premières étapes d'une entreprise ; après la validation, la formule ne se change que par « Abonnement » › « Changer votre formule et vos options » (décision de Claude, option recommandée)."),
    ("RC11", "Un établissement du cabinet n'a pas de « Postes reconnus » : aucun compte d'un cabinet n'ouvre son compte avec son identifiant (décision de Claude, option recommandée ; Q6)."),
    ("RC12", "L'administration de la société du cabinet n'a ni « Les caisses », ni « Fournisseurs », ni « Achats et dépenses » ; ses établissements n'ont pas de « Factures récurrentes », les honoraires de chaque période venant de « Honoraires à facturer » (décision de Claude, option recommandée)."),
    ("RC13", "Les paramètres fiscaux d'un cabinet ne proposent que le réel normal et la franchise en base (décision de Claude, option recommandée)."),
    ("RC14", "Pour un cabinet, le canal d'une demande sur des données personnelles « Au comptoir » s'appelle « En personne » (décision de Claude, option recommandée)."),
]

REECRIRE = [
    ("caisse-et-clotures.md", "l. 17", "« Tout établissement, cabinet d'expertise comptable compris, a la caisse sécurisée, ses clôtures et son ticket Z… »", "« Tout établissement qui a une caisse a la caisse sécurisée, ses clôtures et son ticket Z, même quand la loi ne l'exige pas : [liste inchangée] ; les factures payées par des particuliers y passent comme les tickets. Un établissement d'un cabinet d'expertise comptable n'a jamais de caisse ; ses factures, avoirs et paiements gardent leur enregistrement sécurisé et leurs clôtures (voir « Cabinets d'expertise comptable »). » À fondre avec la réécriture que fait W27 pour l'établissement sans caisse."),
    ("caisse-et-clotures.md", "l. 85", "« Les caisses » de l'administration, pour le propriétaire et chaque administrateur", "Ajouter : « jamais dans l'administration de la société d'un cabinet d'expertise comptable »."),
    ("cabinets.md", "l. 24", "« … avec les activités qu'il y coche (aucune en général), et y facture ses honoraires … caisse sécurisée et clôtures … »", "« … sans activité et sans caisse, jamais proposée, et y facture ses honoraires avec le même moteur que toute facture de PILIQI (numérotation de l'établissement, calcul ligne par ligne, avoirs, paiements, relances, enregistrement sécurisé et clôtures, facture électronique par sa plateforme agréée). »"),
    ("cabinets.md", "l. 25", "« Y vendent son propriétaire, là où il coche « Je vends moi-même ici », et les membres du cabinet à qui il y coche les autorisations de vente … »", "« Y facturent son propriétaire, là où il coche « Je facture moi-même ici », et les membres du cabinet à qui il y coche les autorisations de facturation ; aucun compte d'un cabinet ne vend ni ne facture jamais chez un client. »"),
    ("cabinets.md", "l. 30", "« … sur une liste d'étapes (saisir le code du courrier, …) »", "Ajouter après la parenthèse : « ; jusqu'à la saisie du code du courrier, la carte « Votre formule » se montre sous ces étapes (voir « Abonnements · formules ») »."),
    ("ecrans.md", "l. 101", "« … ils gardent les écrans de tout établissement, caisse sécurisée, clôtures, « Les caisses » et e-reporting compris »", "Pour un cabinet : « Le menu d'un établissement d'un cabinet n'a pas non plus « Caisse », « Les caisses », « Réglages de la caisse », « Produits », « Devis » ni « Postes reconnus » ; « Clôtures du jour », « Registre sécurisé » et « Factures » y remplacent « Clôtures de caisse », « Caisse sécurisée » et « Factures et devis ». »"),
    ("ecrans.md", "l. 102", "Menu de l'espace de la société d'un cabinet", "Ajouter : « ni « Les caisses », ni « Fournisseurs », ni « Achats et dépenses » »."),
    ("inscription-et-verification.md", "l. 71", "« … créés à l'inscription comme ceux de toute société, avec les activités qu'il choisit … caisse sécurisée et clôtures … qui y vend … »", "« … créés à l'inscription comme ceux de toute société, sans activité et sans caisse, et y facture ses honoraires avec le moteur de toutes les sociétés (numérotation, calcul ligne par ligne, avoirs, paiements, relances, enregistrement sécurisé et clôtures, facture électronique) ; qui y facture suit « Cabinets d'expertise comptable » et « Comptes et équipe ». »"),
    ("inscription-et-verification.md", "l. 72", "« Factures et mentions, caisse sécurisée, clôtures, e-reporting et archivage valent pour tout établissement, cabinet compris. »", "« Factures et mentions, clôtures, e-reporting et archivage valent pour tout établissement, cabinet compris ; la caisse sécurisée vaut pour tout établissement qui a une caisse. »"),
    ("comptes-et-equipe.md", "l. 33", "« Je vends moi-même ici » : autorisations de vente et caisse personnelle", "Ajouter : « Dans un établissement d'un cabinet d'expertise comptable, la case s'appelle « Je facture moi-même ici » : elle donne les autorisations de facturation (créer et émettre une facture ou un avoir, enregistrer un paiement, utiliser un avoir), sans caisse personnelle, et se décoche à tout moment. »"),
    ("comptes-et-equipe.md", "l. 93", "« … un administrateur ou un membre du cabinet autorisé à vendre dans plusieurs établissements … ferme sa caisse … »", "Retirer « ou un membre du cabinet » : un membre du cabinet n'a jamais de caisse."),
    ("equipe-du-cabinet.md", "l. 15", "« … avec les autorisations d'établissement que le propriétaire lui y coche, jamais précochées. »", "« … avec les autorisations de facturation que le propriétaire lui y coche, jamais précochées ; aucune de caisse. »"),
    ("abonnements-formules.md", "l. 27", "« Un cabinet d'expertise comptable choisit l'une des quatre formules … »", "« Un cabinet d'expertise comptable choisit la Simple, l'Étendue ou la Complète (Q4 a), décrites pour lui, sans option « Caisses » … » (le reste inchangé)."),
    ("connexion-et-securite.md", "l. 74 et l. 76", "« … même sur un poste reconnu d'un établissement du cabinet … »", "Si Q6 a : « Un membre du cabinet n'ouvre jamais son compte avec son identifiant ; un établissement d'un cabinet n'a pas de poste reconnu. »"),
    ("production-comptable-du-cabinet.md", "l. 28", "« … qu'émet un compte autorisé à y vendre … »", "« … qu'émet un compte autorisé à y facturer … » ; ajouter les règles de NC16 (honoraires complémentaires), NC17 (mises de côté), NC18 (« À préciser ») et NC19 (rentabilité)."),
    ("activites-et-limites.md", "l. 34 à 41", "« Ce qu'a tout établissement, sans case : … articles fabriqués ou préparés … devis … caisse sécurisée, caisses personnelles, clôtures et ticket Z … postes reconnus … »", "Ajouter : « Un établissement d'un cabinet d'expertise comptable n'a ni articles fabriqués ou préparés, ni devis (si Q5 a), ni caisse, caisses personnelles ou ticket Z, ni postes reconnus (si Q6 a) ; il garde ses clôtures du jour et son registre sécurisé, sans caisse (voir « Cabinets d'expertise comptable »). »"),
    ("isolation-espace-de-la-societe.md", "l. 72", "« … l'écran « Achats et dépenses » … son entrée de menu suit « Recettes » et ne se montre qu'à qui voit l'une de ces deux parts »", "Ajouter : « ; jamais dans la société d'un cabinet d'expertise comptable, qui n'a pas de facture d'achat : ses charges se lisent dans « Charges » »."),
]

QUESTIONS = [
    ("Q1", "Clôtures et registre d'un établissement du cabinet, sans caisse",
     "(a) recommandé : garder l'enregistrement sécurisé et les clôtures, faites seules par PILIQI, sous les noms « Clôtures du jour » et « Registre sécurisé » (ceux que W27 propose dans sa question 4), sans ticket Z de caisse ni comptage, comme l'établissement sans caisse de W27 (le BOFiP compte un logiciel de facturation qui garde les paiements de particuliers comme un système de caisse) ; (b) les retirer du menu : les clôtures se font seules et ne se lisent que dans « Télécharger les documents » ; (c) garder les noms « Clôtures de caisse » et « Caisse sécurisée »."),
    ("Q2", "Espèces dans un établissement du cabinet",
     "(a) recommandé : un paiement en espèces se note dans « Paiements », sans caisse, ni fond, ni comptage, avec les limites de paiement de la règle « Espèces » ; (b) pas d'espèces pour un cabinet (refuser les espèces peut tomber sous le code pénal, R. 642-3, d'où la recommandation a)."),
    ("Q3", "Activités d'un établissement du cabinet",
     "(a) recommandé : jamais d'activité, le choix caché partout ; (b) garder la règle actuelle (« les activités qu'il y coche, aucune en général ») : le choix reste, replié derrière « Ajouter une activité », un expert-comptable ne pouvant avoir d'activité commerciale qu'accessoire (ordonnance n° 45-2138, art. 22)."),
    ("Q4", "L'Essentielle pour un cabinet",
     "(a) recommandé : un cabinet ne voit que la Simple, l'Étendue et la Complète, l'Essentielle n'ajoutant pour lui que les devis en ligne ; (b) il voit les quatre, l'Essentielle décrite « un compte de plus » (à 25 € HT, plus chère que la Simple avec un compte en option à 5 €). Si Q5 b, l'Essentielle garde son sens."),
    ("Q5", "Devis dans un établissement du cabinet",
     "(a) recommandé : pas de « Devis » : la lettre de mission, écrite et obligatoire (décret n° 2012-432, art. 151), en tient lieu ; « Nouveau devis » et « Factures et devis » deviennent « Nouvelle facture » et « Factures » ; (b) garder « Devis » pour chiffrer une mission avant sa lettre."),
    ("Q6", "Postes reconnus d'un établissement du cabinet",
     "(a) recommandé : retirer « Postes reconnus » (PR6 et les quatre pages N2c), aucun compte d'un cabinet n'ouvrant son compte avec son identifiant ; (b) garder PR6 tel qu'il est dessiné (sessions plus longues sur un ordinateur partagé du cabinet)."),
]

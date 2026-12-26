"""Écrans nouveaux de la vague B (hors cabinet), chacun avec sa page de départ, son compte, son modèle (écran voisin déjà
dessiné), la règle qui le demande et ses états. Lu par generer_vague_b.py."""
from specs_vague_b import (BULLE, BULLE_ZERO, CASE, FIN_STOCKAGE, LIEN_FIN, PEL_SANS_TVA, PEL_ZERO, PLACE_COMPTABLE, PLACE_NE_COMPTENT,
                           PLACE_STOCKAGE, REFUS_PLACE_AUTRE, RETRAIT_STOCKAGE_80, RETRAIT_STOCKAGE_PLEINE, SEUL_PROPRIO,
                           REFUS_PLACE_UN, REFUS_PLACE_AJOUTEZ, REFUS_PLACE_RESTE, AJOUTER_STOCKAGE)

# Textes de « À traiter » de l'éditeur pour un paiement illisible (administration-de-l-editeur.md l. 91 ; questions.md Q69)
POSSIBLES = "Commissions possibles de ce paiement, déjà nées chez PILIQI :"
VERIFIEZ = "Vérifiez-les à l'onglet « Commissions » avant tout remboursement."
AUCUNE_POSSIBLE = "Aucune commission possible de ce paiement chez PILIQI."
# Données fixes du remboursement d'une commission fait par l'éditeur chez Stripe et de son avoir (commission-paiement-en-ligne.md l. 30 ;
# questions.md Q73) : une commission de Montreuil de la facture des commissions de novembre 2027, remboursée en entier le 02/12/2027
REF_REMB = "PS-7Q2F-0A27"
RETENU_COM_NOV = "Retenu par Stripe : 12,54 €"
# Alerte de la place pleine née d'un envoi refusé (place-des-documents.md l. 21)
PLEINE_REFUS = ("La place de vos documents déposés est pleine : un envoi a été refusé. Rien ne s'efface ; les documents faits par PILIQI "
                "et les factures électroniques reçues continuent sans limite.")
# Ce qu'aucun écran d'un établissement ne montre : la place, ses chiffres, son bouton (place-des-documents.md l. 18 et l. 22)
PLACE_HORS_PANNEAU = [REFUS_PLACE_RESTE, "Il reste", "utilisés sur", "Mo restant", AJOUTER_STOCKAGE, "Vos documents déposés occupent"]

M24 = "images-module-24/"
M23 = "images-module-23/"
M25 = "images-module-25/"

ECRANS = [
    # ------------------------------------------------------------------ WBa : page « Abonnement »
    dict(lot="WBa", id="C17", chemin=M24 + "N24.1-abonnement-forfait-seul.html", nom="Page « Abonnement » au forfait seul",
         depart=M24 + "N24.1-abonnement-actif.html (même page, autre société)", compte="Propriétaire · EI Atelier Lemoine",
         modele=M24 + "N24.1-abonnement-actif.html", regle="abonnements-formules.md l. 19 ; place-des-documents.md l. 22", calcul=["AL-MOIS"],
         etats={"rempli": "13,00 € HT (15,60 € TTC) par mois, aucune fonction, « Changer vos fonctions et vos options » ; place « 37 Mo utilisés sur 1 Go compris », barre",
                "vide": "sans objet : le forfait est toujours là",
                "refus": "un autre compte que le propriétaire et l'administrateur de tous les établissements : « Cette page n'est pas ouverte à votre compte. » (abonnements.md l. 37), page existante du module 24"},
         doit_apparaitre=["Forfait", "Changer vos fonctions et vos options", "37 Mo utilisés sur 1 Go compris", PLACE_NE_COMPTENT]),
    dict(lot="WBa", id="C18", chemin=M24 + "N24.1-abonnement-fonction-ajoutee.html", nom="Page « Abonnement » : fonction ajoutée en cours de mois",
         depart="C28 (fenêtre « Ajouter « Votre comptable » », confirmée)", compte="Propriétaire · SARL Boulangerie des Quais",
         modele=M24 + "N24.1-abonnement-actif.html", regle="abonnements.md l. 46 ; abonnements-formules.md l. 43", calcul=["BDQ-AJOUT-VC"],
         etats={"rempli": "ligne « Votre comptable · du 16/12 au 31/12 · 16 jours sur 31 · 7,74 € » ; décembre prévu 74,74 € HT, TVA 14,95 €, 89,69 € TTC",
                "vide": "sans objet", "refus": "voir C17"},
         doit_apparaitre=["Votre comptable", "7,74 €", "74,74 €", "89,69 €"]),
    dict(lot="WBa", id="C26", chemin=M24 + "N24.1-abonnement-place-a-80.html", nom="Page « Abonnement » : place des documents à 80 %",
         depart=M24 + "N24.1-abonnement-actif.html", compte="Propriétaire · SARL Boulangerie des Quais",
         modele=M24 + "N24.1-abonnement-nombre-de-factures-proche.html", regle="place-des-documents.md l. 21 ; place-des-documents.md l. 22",
         calcul=["BDQ-SANS-VC-MOIS"],
         etats={"rempli": "le 13/12/2027 (questions.md Q66) : bandeau « Vos documents déposés occupent 819,2 Mo sur 1 Go compris. Au-delà, vos nouveaux dépôts seront refusés ; rien ne s'efface. » avec « Ajouter « Stockage » » ; barre de couleur à 80 %",
                "vide": "sous 80 % : la barre seule, sans bandeau (C17)", "refus": "l'administrateur de tous les établissements : sans bouton, « " + SEUL_PROPRIO + " »"},
         doit_apparaitre=["Vos documents déposés occupent 819,2 Mo sur 1 Go compris. Au-delà, vos nouveaux dépôts seront refusés ; rien ne s'efface.",
                          "Ajouter « Stockage »"]),
    dict(lot="WBa", id="W30-PLACE-PLEINE", chemin=M24 + "N24.1-abonnement-place-au-dela.html", nom="Page « Abonnement » : place au-delà de la place comprise",
         depart=M24 + "N24.1-abonnement-actif.html", compte="Propriétaire · SARL Boulangerie des Quais",
         modele=M24 + "N24.1-abonnement-actif.html", regle="place-des-documents.md l. 22 ; place-des-documents.md l. 23 ; place-des-documents.md l. 21",
         calcul=["BDQ-VC-MOIS"],
         etats={"rempli": "le 20/01/2028, après des dépôts de son comptable, jamais refusés : barre pleine, « 1,2 Go utilisés sur 1 Go compris » et "
                          "« 0 Mo restant », jamais un nombre négatif ; la phrase des dépôts du comptable ; en haut, le bandeau de la place pleine "
                          "né du premier envoi refusé le 10/01/2028, avec « Ajouter « Stockage » », qui reste tant que la place est pleine "
                          "(questions.md Q66)",
                "vide": "sans objet", "refus": "voir C17 ; l'administrateur de tous les établissements : le bandeau sans bouton, avec « " + SEUL_PROPRIO + " »"},
         doit_apparaitre=["1,2 Go utilisés sur 1 Go compris", "0 Mo restant", PLACE_COMPTABLE, PLEINE_REFUS, AJOUTER_STOCKAGE]),
    # ------------------------------------------------------------------ WBb : choisir ses fonctions
    dict(lot="WBb", id="C02", chemin=M24 + "N24.10-changer-vos-fonctions-plafond-atteint.html", nom="La fenêtre, plafond de 79 € atteint",
         depart="C01 (" + M24 + "N24.10-changer-votre-formule-fenetre.html), coche de « Trésorerie »", compte="Propriétaire · EI Studio Marchal",
         modele=M24 + "N24.10-changer-votre-formule-fenetre.html", regle="abonnements-formules.md l. 30 ; abonnements-formules.md l. 54", calcul=["SM-FENETRE"],
         etats={"rempli": "sept fonctions prises (77,00 €) ; « Trésorerie » : « 2,00 € de plus » ; cochée : « 79,00 € HT, plafond atteint »",
                "vide": "sans objet (le forfait est toujours là)", "refus": M24 + "N24.10-changer-votre-formule-refus-poste-reconnu.html (corrigée dans ce lot)"},
         doit_apparaitre=["77,00 €", "2,00 € de plus", "79,00 €", "Plafond de 79 € HT par mois"]),
    dict(lot="WBb", id="C03", chemin=M24 + "N24.10-changer-vos-fonctions-charges-ajoutee.html", nom="La fenêtre, « Charges » ajoutée d'elle-même",
         depart="C01, clic sur « TVA en temps réel »", compte="Propriétaire · SARL Boulangerie des Quais", modele=M24 + "N24.10-changer-votre-formule-fenetre.html",
         regle="abonnements-formules.md l. 32", calcul=[],
         etats={"rempli": "« Charges » se coche et se verrouille, « Ajoutée avec « TVA en temps réel » », son prix compté",
                "vide": "sans objet", "refus": "décocher « Charges » seule : la case reste verrouillée"},
         doit_apparaitre=["Ajoutée avec « TVA en temps réel »"]),
    dict(lot="WBb", id="C04", chemin=M24 + "N24.10-changer-vos-fonctions-comptabilite-grisee.html", nom="La fenêtre, « Comptabilité » grisée au micro",
         depart="C01", compte="Propriétaire · EI Atelier Lemoine", modele=M24 + "N24.10-changer-votre-formule-fenetre.html",
         regle="abonnements-formules.md l. 57", calcul=["AL-MOIS"],
         etats={"rempli": "« Comptabilité » grisée, « Au régime micro, la loi vous en dispense : vos livres du micro-entrepreneur sont dans votre forfait. »",
                "vide": "sans objet", "refus": "la case grisée ne se coche pas"},
         doit_apparaitre=["Au régime micro, la loi vous en dispense : vos livres du micro-entrepreneur sont dans votre forfait."]),
    dict(lot="WBb", id="C04b", chemin=M24 + "N24.11-premieres-etapes-micro-entrepreneur.html", nom="Premières étapes d'un micro-entrepreneur",
         depart=M24 + "N24.11-premieres-etapes-votre-formule.html", compte="Propriétaire · EI Atelier Lemoine", modele=M24 + "N24.11-premieres-etapes-votre-formule.html",
         regle="abonnements-formules.md l. 42 ; abonnements-formules.md l. 57", calcul=["AL-MOIS"],
         etats={"rempli": "la ligne « Comptabilité » grisée ; total 13,00 € HT (15,60 € TTC) par mois", "vide": "sans objet", "refus": "la case grisée ne se coche pas"},
         doit_apparaitre=["Au régime micro, la loi vous en dispense : vos livres du micro-entrepreneur sont dans votre forfait.", "15,60 €"]),
    dict(lot="WBb", id="C28", chemin=M24 + "N24.10-ajouter-une-fonction-fenetre.html", nom="Fenêtre « Ajouter [fonction] »",
         depart="C08 ou C15, « Ajouter cette fonction »", compte="Propriétaire · SARL Boulangerie des Quais", modele=M24 + "N24.10-changer-votre-formule-fenetre.html",
         regle="abonnements-formules.md l. 31 ; abonnements-formules.md l. 43", calcul=["BDQ-AJOUT-VC"],
         etats={"rempli": "« Votre comptable » : 15,00 € HT par mois, 7,74 € HT pour décembre (16 jours sur 31), total du mois 74,74 € HT, TVA 14,95 €, 89,69 € TTC ; effet tout de suite ; double authentification",
                "vide": "sans objet", "refus": "depuis un poste reconnu : refus de N24.10-changer-votre-formule-refus-poste-reconnu"},
         doit_apparaitre=["7,74 €", "74,74 €", "89,69 €"]),
    # Confirmation du retrait de « Stockage » au-delà de la place comprise (place-des-documents.md l. 23 ; questions.md Q58) :
    # variante de C06 (N24.10-changer-votre-formule-sous-la-complete), Mobile Express à 1,4 Go.
    dict(lot="WBb", id="W30-RETRAIT-STOCKAGE", chemin=M24 + "N24.10-retirer-stockage-place-au-dela.html",
         nom="Confirmation du retrait de « Stockage », place au-delà de la place comprise",
         depart="C01 (" + M24 + "N24.10-changer-votre-formule-fenetre.html), « Stockage » décochée puis « Enregistrer »",
         compte="Propriétaire · SAS Mobile Express", modele=M24 + "N24.10-changer-votre-formule-sous-la-complete.html",
         regle="place-des-documents.md l. 23 ; abonnements-formules.md l. 56 ; abonnements-formules.md l. 44 ; abonnements-formules.md l. 54",
         calcul=["ME-SANS-STOCKAGE", "ME-DEC"],
         etats={"rempli": "SAS Mobile Express retire « Stockage » le 03/12/2027, effet le 01/01/2028 ; place « " + PLACE_STOCKAGE + " » ; la "
                          "confirmation dit « " + RETRAIT_STOCKAGE_PLEINE + " » ; sans elle, le forfait et les sept autres fonctions font 77,00 €, "
                          "sous le plafond : « 2,00 € de moins » ; prévu à partir du 01/01/2028 : 253,00 € HT, TVA 44,30 €, 297,30 € TTC (cas "
                          "ME-SANS-STOCKAGE) ; double authentification",
                "vide": "entre 80 % et la place comprise (900 Mo) : « " + RETRAIT_STOCKAGE_80 + " » ; sous 80 % : la confirmation ne dit "
                        "rien de la place (C06)",
                "refus": "l'administrateur de tous les établissements : la fenêtre sans case ni bouton, « " + SEUL_PROPRIO + " »"},
         doit_apparaitre=[RETRAIT_STOCKAGE_PLEINE, "2,00 € de moins", "253,00 €", "297,30 €", "01/01/2028"]),
    # Confirmation du retrait de « Votre comptable » (abonnements-formules.md l. 45 ; questions.md Q57) : variante de C06.
    dict(lot="WBb", id="W30-RETRAIT-VC", chemin=M24 + "N24.10-retirer-votre-comptable.html",
         nom="Confirmation du retrait de « Votre comptable » : fin du lien avec le cabinet",
         depart="C01 (" + M24 + "N24.10-changer-votre-formule-fenetre.html), « Votre comptable » décochée puis « Enregistrer »",
         compte="Propriétaire · SAS Mobile Express", modele=M24 + "N24.10-changer-votre-formule-sous-la-complete.html",
         regle="abonnements-formules.md l. 45 ; abonnements-formules.md l. 44 ; abonnements-formules.md l. 54",
         calcul=["ME-SANS-VC", "ME-DEC"],
         etats={"rempli": "SAS Mobile Express retire « Votre comptable » le 03/12/2027, effet le 01/01/2028 ; la confirmation dit « " + LIEN_FIN +
                          " » ; sans elle, le forfait et les sept autres fonctions font 67,00 €, sous le plafond : « 12,00 € de moins » ; prévu à "
                          "partir du 01/01/2028 : 243,00 € HT, TVA 42,30 €, 285,30 € TTC (cas ME-SANS-VC) ; annuler le retrait avant ce jour "
                          "garde le lien ; double authentification",
                "vide": "sans cabinet lié ni expert-comptable déclaré : la confirmation ne dit rien d'un lien (C06)",
                "refus": "l'administrateur de tous les établissements : la fenêtre sans case ni bouton, « " + SEUL_PROPRIO + " »"},
         doit_apparaitre=[LIEN_FIN, "12,00 € de moins", "243,00 €", "285,30 €"]),
    dict(lot="WBb", id="C15", chemin=M24 + "N24.14-designer-un-cabinet-sans-votre-comptable.html", nom="Désigner un cabinet sans « Votre comptable »",
         depart="« Cabinet comptable » de l'espace de la société (adresse ouverte sans la fonction)", compte="Propriétaire · SARL Boulangerie des Quais",
         modele=M24 + "N24.14-mon-cabinet-sarl-boulangerie-quais-avec-lien-ne.html", regle="abonnements-formules.md l. 29 ; abonnements-formules.md l. 31", calcul=[],
         etats={"rempli": "« « Votre comptable » n'est pas dans votre abonnement. » et « Ajouter cette fonction »", "vide": "sans objet",
                "refus": "l'administrateur : le même message, sans bouton"},
         doit_apparaitre=["« Votre comptable » n'est pas dans votre abonnement.", "Ajouter cette fonction"]),
    dict(lot="WBb", id="C15b", chemin=M24 + "N24.14-demande-de-rattachement-sans-votre-comptable.html", nom="Demande de rattachement reçue sans « Votre comptable »",
         depart="« À faire » de l'espace de la société", compte="Propriétaire · SARL Boulangerie des Quais",
         modele=M24 + "N24.14-a-faire-cabinet-attend-votre-lien.html", regle="abonnements-formules.md l. 29", calcul=["BDQ-AJOUT-VC"],
         etats={"rempli": "« Ajouter « Votre comptable » et accepter », un seul geste, avec la double authentification", "vide": "sans objet",
                "refus": "une société résiliée n'accepte plus de demande"},
         doit_apparaitre=["Ajouter « Votre comptable » et accepter"]),
    # ------------------------------------------------------------------ WBc : factures et PDF des commissions
    dict(lot="WBc", id="W30-PDF-COMMISSIONS", chemin=M24 + "N24.6-facture-des-commissions.html", nom="PDF de la facture des commissions du mois",
         depart=M24 + "N24.2-factures-de-piliqi-avec-factures-avoir-et-reste-du.html, ligne « Commissions de novembre 2027 »", compte="Propriétaire · SAS Mobile Express",
         modele=M24 + "N24.6-facture-de-piliqi-deux-territoires.html", regle="commission-paiement-en-ligne.md l. 23 ; commission-paiement-en-ligne.md l. 24 ; commission-paiement-en-ligne.md l. 25", calcul=["ME-COM-NOV", "COMMISSION"],
         etats={"rempli": "facture des commissions de novembre 2027, émise le 01/12/2027 ; une ligne par paiement (date, nom et code de "
                          "l'établissement, référence PILIQI du paiement, jamais une référence Stripe ni un client), quantité 1, prix unitaire HT "
                          "à six décimales (0,183333 € en métropole, 0,202765 € à Saint-Denis, 0,220000 € à Cayenne), montant HT de la ligne par "
                          "la différence de deux cumuls (0,18 € ou 0,19 € à 20 %, 0,20 € ou 0,21 € à 8,5 %, 0,22 € sans TVA), taux du jour du "
                          "paiement ; récapitulatif par taux : 20 % (42 paiements, 7,70 € HT, TVA 1,54 €, 9,24 €), 8,5 % (10 paiements de "
                          "Saint-Denis, 2,03 € HT, TVA 0,17 €, 2,20 €), sans TVA (5 paiements de Cayenne, 1,10 €, « TVA non applicable, "
                          "art. L. 211-92 du CIBS ») ; total 10,83 € HT, TVA 1,71 €, 12,54 € TTC ; « " + RETENU_COM_NOV + " », égal au TTC ; "
                          "« payée » ; jamais un montant de l'arrondi, une remise ni un remboursement (cas ME-COM-NOV)",
                "vide": "un mois sans commission n'a pas de facture", "refus": "un autre compte : « Cette page n'est pas ouverte à votre compte. » (abonnements.md l. 37)"},
         doit_apparaitre=[RETENU_COM_NOV, "10,83 €", "1,71 €", "12,54 €", "0,183333 €", "TVA non applicable, art. L. 211-92 du CIBS"]),
    dict(lot="WBc", id="W30-PDF-COMPLEMENTAIRE", chemin=M24 + "N24.6-facture-complementaire-des-commissions.html", nom="PDF de la facture complémentaire des commissions",
         depart="W30-PDF-COMMISSIONS", compte="Propriétaire · SAS Mobile Express", modele=M24 + "N24.6-facture-de-piliqi-deux-territoires.html",
         regle="commission-paiement-en-ligne.md l. 23 ; commission-paiement-en-ligne.md l. 24", calcul=["ME-COM-COMPL", "COMMISSION"],
         etats={"rempli": "« Facture complémentaire des commissions de novembre 2027 », émise dès la nuit qui a trouvé la commission, au même "
                          "calcul : une seule commission de Montreuil, trouvée par le rapprochement après la facture du mois ; quantité 1, "
                          "0,183333 € HT, montant 0,18 €, TVA 20 % 0,04 €, 0,22 € TTC ; « Retenu par Stripe : 0,22 € » ; « payée » "
                          "(cas ME-COM-COMPL ; questions.md Q73)",
                "vide": "sans objet", "refus": "voir W30-PDF-COMMISSIONS"},
         doit_apparaitre=["Facture complémentaire des commissions de novembre 2027", "Retenu par Stripe : 0,22 €"]),
    # Avoir d'une commission que l'éditeur a remboursée chez Stripe (commission-paiement-en-ligne.md l. 30 et l. 38 ; abonnements.md l. 50)
    dict(lot="WBc", id="W30-PDF-AVOIR-COMMISSION", chemin=M24 + "N24.6-avoir-d-une-commission-remboursee.html",
         nom="PDF de l'avoir d'une commission remboursée par l'éditeur",
         depart=M24 + "N24.2-factures-de-piliqi-avec-factures-avoir-et-reste-du.html, ligne de l'avoir de la commission remboursée",
         compte="Propriétaire · SAS Mobile Express", modele=M24 + "N24.6-avoir-de-piliqi.html",
         regle="commission-paiement-en-ligne.md l. 30 ; commission-paiement-en-ligne.md l. 38 ; abonnements.md l. 50", calcul=["ME-AVOIR-COM", "COMMISSION"],
         etats={"rempli": "avoir de PILIQI du 03/12/2027 qui cite la facture des commissions de novembre 2027 (son numéro) ; une ligne : la "
                          "commission du paiement " + REF_REMB + " de Montreuil, au taux de sa facture (20 %), pour le montant remboursé, TVA "
                          "comprise : −0,18 € HT, TVA −0,04 €, −0,22 € TTC ; « Déjà remboursé par Stripe : 0,22 € », sans rien à payer ni "
                          "crédit laissé ; jamais un `fr_` (cas ME-AVOIR-COM ; questions.md Q73)",
                "vide": "sans objet : un avoir ne naît que d'un remboursement fait par l'éditeur",
                "refus": "un autre compte : « Cette page n'est pas ouverte à votre compte. » (abonnements.md l. 37)"},
         doit_apparaitre=[REF_REMB, "−0,18 €", "−0,04 €", "−0,22 €", "Déjà remboursé par Stripe : 0,22 €"]),
    # ------------------------------------------------------------------ WBd : e-mails de la place des documents déposés
    dict(lot="WBd", id="EM-C1", chemin=M24 + "EM24.17-email-place-des-documents-a-80.html", nom="E-mail : place des documents déposés à 80 %",
         depart="tâche de l'alerte (place utilisée × 10 ≥ place comprise × 8)", compte="Propriétaire · SARL Boulangerie des Quais",
         modele=M24 + "EM24.13-email-nombre-de-factures-proche.html", regle="place-des-documents.md l. 21", calcul=[],
         etats={"rempli": "e-mail du 13/12/2027 (questions.md Q66) : « Vos documents déposés occupent 819,2 Mo sur 1 Go compris. Au-delà, vos nouveaux dépôts seront refusés ; rien ne s'efface. » et « Ajouter « Stockage » » ; aucun nom d'établissement",
                "vide": "sous 80 % : aucun e-mail", "refus": "à l'administrateur de tous les établissements : sans bouton, « " + SEUL_PROPRIO + " »"},
         doit_apparaitre=["Vos documents déposés occupent 819,2 Mo sur 1 Go compris. Au-delà, vos nouveaux dépôts seront refusés ; rien ne s'efface.",
                          "Ajouter « Stockage »"]),
    dict(lot="WBd", id="EM-C2", chemin=M24 + "EM24.18-email-place-des-documents-pleine.html", nom="E-mail : place des documents déposés pleine",
         depart="premier envoi refusé faute de place", compte="Propriétaire · SARL Boulangerie des Quais",
         modele=M24 + "EM24.14-email-premiere-facture-au-dela.html", regle="place-des-documents.md l. 21", calcul=[],
         etats={"rempli": "e-mail du 10/01/2028, né du premier envoi refusé ce jour-là (C23, C23b ; questions.md Q66) : « La place de vos documents déposés est pleine : un envoi a été refusé. Rien ne s'efface ; les documents faits par PILIQI et les factures électroniques reçues continuent sans limite. » et « Ajouter « Stockage » » ; le même texte en bandeau de la page « Abonnement » (W30-PLACE-PLEINE)",
                "vide": "sans objet", "refus": "à l'administrateur : sans bouton, « " + SEUL_PROPRIO + " »"},
         doit_apparaitre=["La place de vos documents déposés est pleine : un envoi a été refusé. Rien ne s'efface ; les documents faits par PILIQI et les factures électroniques reçues continuent sans limite."]),
    # ------------------------------------------------------------------ WBf : « Paiement en ligne » de l'établissement
    dict(lot="WBf", id="W30-PEL-SANS-TVA", chemin=M23 + "N23.1-compte-branche-cayenne.html", nom="« Paiement en ligne » d'un établissement sans TVA (Cayenne)",
         depart="menu de l'établissement Cayenne · Centre, « Paiement en ligne »", compte="Propriétaire · SAS Mobile Express",
         modele="images-module-1d/images-module-23-N23.1-compte-branche.html", regle="commission-paiement-en-ligne.md l. 28 ; ecrans.md l. 96", calcul=["COMMISSION"],
         etats={"rempli": "« " + PEL_SANS_TVA + " »", "vide": "sans objet", "refus": "un administrateur n'a pas l'entrée (ecrans.md l. 96)"},
         doit_apparaitre=[PEL_SANS_TVA]),
    dict(lot="WBf", id="W30-PEL-ZERO", chemin=M23 + "N23.1-compte-branche-sans-commission.html", nom="« Paiement en ligne » sans commission (forfait propre à 0 €)",
         depart="menu d'un établissement de SAS Logistique Rivage, « Paiement en ligne »", compte="Propriétaire · SAS Logistique Rivage",
         modele="images-module-1d/images-module-23-N23.1-compte-branche.html", regle="commission-paiement-en-ligne.md l. 28 ; commission-paiement-en-ligne.md l. 27", calcul=[],
         etats={"rempli": "« " + PEL_ZERO + " »", "vide": "sans objet", "refus": "voir W30-PEL-SANS-TVA"},
         doit_apparaitre=[PEL_ZERO]),
    dict(lot="WBf", id="W30-CASE-COCHEE", chemin=M23 + "N23.6-fenetre-brancher-case-cochee.html", nom="Connexion du compte Stripe : case cochée",
         depart="images-module-1d/images-module-23-N23.6-fenetre-brancher-le-compte.html, la case cochée", compte="Propriétaire · SAS Mobile Express",
         modele="images-module-1d/images-module-23-N23.6-fenetre-brancher-le-compte.html", regle="commission-paiement-en-ligne.md l. 28 ; integrations-et-paiement-en-ligne.md l. 31", calcul=["COMMISSION"],
         etats={"rempli": "la case cochée, le bouton vers Stripe actif", "vide": "case décochée, bouton grisé (page corrigée de WBf)",
                "refus": "à 0 €, pas de case (W30-PEL-ZERO)"},
         doit_apparaitre=[CASE]),
    # ------------------------------------------------------------------ WBh : espace de l'éditeur
    dict(lot="WBh", id="W30-COMMISSIONS-TOTAUX", chemin=M25 + "N25.16-commissions-totaux-du-mois.html", nom="Onglet « Commissions » : totaux de chaque mois",
         depart=M25 + "N25.16-vue-du-mois.html, onglet « Commissions »", compte="Opérateur de l'éditeur",
         modele=M25 + "N25.16-vue-du-mois.html", regle="commission-paiement-en-ligne.md l. 32 ; administration-de-l-editeur.md l. 46", calcul=["COM-NOV-TOUTES", "ME-COM-NOV", "MF-COM-NOV"],
         etats={"rempli": "totaux de chaque mois lus dans `commissions_mois`, nombre de paiements et somme retenue (commission-paiement-en-ligne.md "
                          "l. 29), de toutes les sociétés et par société : novembre 2027, toutes les sociétés 82 paiements, 18,04 € ; SAS Mobile "
                          "Express 57, 12,54 € ; SAS Maison Ferrand 25, 5,50 € ; recherche d'une société par SIREN ou dénomination",
                "vide": "un mois sans commission : « Aucune commission ce mois-ci. »", "refus": "compte limité à l'approbation : W30-COMMISSIONS-REFUS"},
         doit_apparaitre=["Commissions", "18,04 €", "12,54 €", "5,50 €"]),
    dict(lot="WBh", id="W30-COMMISSIONS-LISTE", chemin=M25 + "N25.16-commissions-liste-du-mois.html", nom="Onglet « Commissions » : liste d'un mois, par page",
         depart="W30-COMMISSIONS-TOTAUX, un mois", compte="Opérateur de l'éditeur", modele=M25 + "N25.16-vue-du-mois.html",
         regle="commission-paiement-en-ligne.md l. 32", calcul=["ME-COM-NOV", "MF-COM-NOV", "COMMISSION"],
         etats={"rempli": "date, société (uuid, dénomination, SIREN), établissement (nom et code), référence PILIQI du paiement, taux, somme retenue (0,22 €), état et numéro de sa facture ; jamais un client, un identifiant de Stripe ni le montant du paiement ; page suivante",
                "vide": "recherche sans résultat : « Aucune commission pour cette recherche. »", "refus": "W30-COMMISSIONS-REFUS"},
         doit_apparaitre=["Somme retenue"]),
    dict(lot="WBh", id="W30-COMMISSIONS-REFUS", chemin=M25 + "N25.16-commissions-refus-approbation.html", nom="Onglet « Commissions » refusé à un compte limité à l'approbation",
         depart="W30-COMMISSIONS-TOTAUX", compte="Opérateur limité à l'approbation", modele=M25 + "N25.16-vue-du-mois.html",
         regle="commission-paiement-en-ligne.md l. 32", calcul=[],
         etats={"rempli": "sans objet", "vide": "sans objet", "refus": "« Cette page n'est pas ouverte à votre compte. »"},
         doit_apparaitre=["Cette page n'est pas ouverte à votre compte."]),
    dict(lot="WBh", id="W30-A-TRAITER", chemin=M25 + "N25.7-a-traiter-commissions.html", nom="« À traiter » : entrées de la commission et « Marquer traitée »",
         depart=M25 + "N25.7-a-traiter-gestes-a-approuver.html", compte="Opérateur de l'éditeur", modele=M25 + "N25.7-a-traiter-gestes-a-approuver.html",
         regle="commission-paiement-en-ligne.md l. 30 ; administration-de-l-editeur.md l. 31 ; commission-paiement-en-ligne.md l. 38 ; "
               "administration-de-l-editeur.md l. 91", calcul=["ME-AVOIR-COM", "COMMISSION"],
         etats={"rempli": "remboursement d'une commission fait hors de PILIQI, que l'éditeur a fait à la main chez Stripe : SAS Mobile Express "
                          "(SIREN 005 569 900), référence PILIQI du paiement " + REF_REMB + ", remboursé le 02/12/2027, 0,22 €, jamais le `fr_` ; "
                          "commission sans passage (« Aucun passage ») ; écart du rapprochement ; et deux paiements illisibles (« Paiement "
                          "illisible, compte déconnecté »), chacun avec le `fee_` de la commission de Stripe, la date du paiement, la somme "
                          "retenue (0,22 €) et « compte inconnu » : le premier, du 28/11/2027, dit « " + POSSIBLES + " », puis PS-7Q2F-0B14 et "
                          "PS-7Q2F-0B15, chacune avec sa société, SAS Mobile Express (SIREN 005 569 900), et « " + VERIFIEZ + " » ; le second, "
                          "du 29/11/2027, dit « " + AUCUNE_POSSIBLE + " » ; « Marquer traitée » sur chacune, par un seul opérateur ; l'entrée du "
                          "remboursement se ferme ainsi sans faire ni empêcher son avoir, qui se fait à part (W30-AVOIR-A-DEUX) "
                          "(administration-de-l-editeur.md l. 91 ; questions.md Q69 et Q73)",
                "vide": "la liste vide : aucune entrée de la commission, « À traiter » sans elles, ni paiement illisible ni commission possible",
                "refus": "sans objet : toute entrée de la commission se ferme par « Marquer traitée », un seul opérateur suffit "
                         "(administration-de-l-editeur.md l. 31)"},
         doit_apparaitre=["Marquer traitée", "Aucun passage", "Paiement illisible, compte déconnecté", POSSIBLES, VERIFIEZ, AUCUNE_POSSIBLE,
                          "PS-7Q2F-0B14", "PS-7Q2F-0B15", "compte inconnu", REF_REMB]),
    dict(lot="WBh", id="W30-AVOIR-A-DEUX", chemin=M25 + "N25.16-avoir-d-une-commission-remboursee.html",
         nom="Avoir d'une commission remboursée, par deux opérateurs",
         depart=M25 + "N25.16-avoir-de-piliqi.html, « Avoir d'une commission remboursée »", compte="Opérateur de l'éditeur (premier, puis second)",
         modele=M25 + "N25.16-avoir-de-piliqi.html",
         regle="commission-paiement-en-ligne.md l. 30 ; commission-paiement-en-ligne.md l. 38 ; administration-de-l-editeur.md l. 30", calcul=["ME-AVOIR-COM", "COMMISSION"],
         etats={"rempli": "dans le contexte de la seule SAS Mobile Express (SIREN 005 569 900), les remboursements de commissions sans avoir, "
                          "jamais les entrées de « À traiter » : chacun par la référence PILIQI du paiement de sa commission, le numéro de la "
                          "facture de cette commission, la date et le montant du remboursement, jamais son `fr_` ; le premier opérateur choisit "
                          + REF_REMB + " (facture des commissions de novembre 2027, remboursé le 02/12/2027, 0,22 €) ; récapitulatif de l'avoir : "
                          "−0,18 € HT, TVA −0,04 €, −0,22 € TTC, déjà remboursé par Stripe ; en attente du second opérateur (cas ME-AVOIR-COM ; "
                          "questions.md Q73)",
                "vide": "aucun remboursement sans avoir : « Aucun remboursement de commission sans avoir. »",
                "refus": "le même opérateur ne peut approuver son geste (modèle N25.21-geste-formule-propre-refus-meme-operateur)"},
         doit_apparaitre=[REF_REMB, "0,22 €", "−0,18 €", "−0,04 €", "−0,22 €"]),
    # ------------------------------------------------------------------ WBi : fonctions non prises, retraits, place
    dict(lot="WBi", id="C08", chemin="images-module-1d/images-module-24-C08-fonction-non-prise-proprietaire.html", nom="Page d'une fonction non prise, propriétaire",
         depart="adresse de « Charges » ouverte sans la fonction", compte="Propriétaire · EI Atelier Lemoine", modele="images-module-24/E24.4-menu-societe-abonnement.html",
         regle="abonnements-formules.md l. 31", calcul=[],
         etats={"rempli": "« « Charges » n'est pas dans votre abonnement. » et « Ajouter cette fonction »", "vide": "sans objet", "refus": "C08b"},
         doit_apparaitre=["« Charges » n'est pas dans votre abonnement.", "Ajouter cette fonction"]),
    dict(lot="WBi", id="C08b", chemin="images-module-1d/images-module-24-C08b-fonction-non-prise-autre-compte.html", nom="La même, autre compte",
         depart="adresse de « Comptabilité » ouverte sans la fonction", compte="Administrateur · SARL Boulangerie des Quais",
         modele="images-module-24/E24.4-menu-societe-abonnement.html", regle="abonnements-formules.md l. 31", calcul=[],
         etats={"rempli": "« « Comptabilité » n'est pas dans votre abonnement. », sans bouton", "vide": "sans objet", "refus": "le geste est refusé avec le même message"},
         doit_apparaitre=["« Comptabilité » n'est pas dans votre abonnement."]),
    dict(lot="WBi", id="C10", chemin="images-module-1d/images-module-24-C10-devis-sans-devis-en-ligne.html", nom="Fiche d'un devis sans « Devis en ligne »",
         depart="images-module-1d/images-module-07-E7.2-fiche-devis-envoye-envois.html", compte="Propriétaire · EI Atelier Lemoine", modele="images-module-1d/images-module-07-E7.2-fiche-devis-envoye-envois.html",
         regle="abonnements-formules.md l. 21", calcul=[],
         etats={"rempli": "« Émettre », imprimer, noter l'accord ou le refus ; ni « Envoyer par e-mail » ni lien", "vide": "sans objet",
                "refus": "« Envoyer par e-mail » appelé par son adresse : « « Devis en ligne » n'est pas dans votre abonnement. »"},
         doit_apparaitre=["Noter l'accord"]),
    dict(lot="WBi", id="C11", chemin="images-module-1d/images-module-24-C11-societe-au-forfait-seul.html", nom="Menu et tableau de bord de la société au forfait seul",
         depart="images-module-24/E24.4-menu-societe-abonnement.html", compte="Propriétaire · EI Atelier Lemoine", modele="images-module-24/E24.4-menu-societe-abonnement.html",
         regle="abonnements-formules.md l. 30", calcul=[],
         etats={"rempli": "ni « TVA », ni « Charges », ni « Trésorerie », ni « Cabinet comptable », ni comptabilité, ni chiffres clés", "vide": "sans objet", "refus": "C08"},
         doit_apparaitre=["Abonnement"]),
    dict(lot="WBi", id="C11b", chemin="images-module-1d/images-module-24-C11b-etablissement-au-forfait-seul.html", nom="Menu d'un établissement au forfait seul",
         depart="tableau de bord d'un établissement", compte="Propriétaire · EI Atelier Lemoine", modele="images-module-1d/REF-8-menu-responsable-panneau-de-montreuil.html",
         regle="abonnements-formules.md l. 30 ; ecrans.md l. 96", calcul=[],
         etats={"rempli": "« Caisse » en tête de « Ventes » ; « Paiement en ligne » (au forfait) ; ni « Charges » ni chiffres clés ; stock, commandes, inventaire et stock bas restent",
                "vide": "sans objet", "refus": "C08"},
         doit_apparaitre=["Paiement en ligne", "Caisse"]),
    dict(lot="WBi", id="C12", chemin="images-module-1d/images-module-24-C12-autorisations-hors-abonnement.html", nom="Autorisations d'une fonction non prise",
         depart="images-module-1/B-autorisations-vendeur.html", compte="Propriétaire · SARL Boulangerie des Quais", modele="images-module-1d/images-remises-p1-p2-B-autorisations-vendeur.html",
         regle="abonnements-formules.md l. 31", calcul=[],
         etats={"rempli": "les autorisations de « Comptabilité » grisées, « Hors de votre abonnement »", "vide": "sans objet", "refus": "les cases grisées ne se cochent pas"},
         doit_apparaitre=["Hors de votre abonnement"]),
    dict(lot="WBi", id="C20", chemin="images-module-1d/images-module-24-C20-charges-apres-retrait.html", nom="« Charges » en lecture seule après son retrait",
         depart="images-module-1d/images-module-10-E10.1-charges-entete-et-tva-du-mois.html", compte="Propriétaire · SARL Boulangerie des Quais", modele="images-module-1d/images-module-10-E10.1-charges-entete-et-tva-du-mois.html",
         regle="abonnements-formules.md l. 44", calcul=[],
         etats={"rempli": "charges, notes de frais et indemnités lisibles et téléchargeables, sans ajout ; bandeau et « Ajouter cette fonction »", "vide": "sans objet", "refus": "ajouter une charge : refusé"},
         doit_apparaitre=["Ajouter cette fonction"]),
    dict(lot="WBi", id="C21", chemin="images-module-1d/images-module-24-C21-tva-apres-retrait.html", nom="CA3 notées lisibles après le retrait de « TVA en temps réel »",
         depart="images-module-1d/images-module-03-E3.10-tva-societe-jour-de-depot-non-saisi.html", compte="Propriétaire · SARL Boulangerie des Quais", modele="images-module-1d/images-module-03-E3.10-tva-societe-jour-de-depot-non-saisi.html",
         regle="abonnements-formules.md l. 44", calcul=[], etats={"rempli": "déclarations déjà notées seules, sans TVA du mois", "vide": "aucune CA3 notée : la page se cache", "refus": "noter une CA3 : refusé"},
         doit_apparaitre=["TVA en temps réel"]),
    dict(lot="WBi", id="C22", chemin="images-module-1d/images-module-24-C22-comptabilite-apres-retrait.html", nom="« Comptabilité » en lecture seule après son retrait",
         depart="images-module-1d/images-module-11-E11.6-comptabilite-tenue-dans-piliqi.html", compte="Propriétaire · SARL Boulangerie des Quais", modele="images-module-1d/images-module-11-E11.6-comptabilite-tenue-dans-piliqi.html",
         regle="abonnements-formules.md l. 44", calcul=[], etats={"rempli": "exercices et mois tenus lisibles et téléchargeables, exercice en cours « Tenue hors de PILIQI par mon expert-comptable »",
                                                               "vide": "sans objet", "refus": "saisir une écriture : refusé"},
         doit_apparaitre=["Tenue hors de PILIQI par mon expert-comptable"]),
    dict(lot="WBi", id="C23", chemin="images-module-1d/images-module-24-C23-depot-refuse-place-pleine.html",
         nom="Dépôt d'une pièce refusé, place pleine, dans le panneau d'un établissement", espace="panneau",
         depart="images-module-1d/images-module-05-E5.6-fiche-achat.html",
         compte="Propriétaire · SARL Boulangerie des Quais (panneau de « Boulangerie des Quais · Lyon 2e »)",
         modele="images-module-1d/images-module-05-E5.6-joindre-la-facture.html",
         regle="place-des-documents.md l. 18 ; abonnements.md l. 37", calcul=[],
         etats={"rempli": "le 10/01/2028, propriétaire, panneau de « Boulangerie des Quais · Lyon 2e », pièce d'une facture d'achat de son "
                          "fournisseur : « " + REFUS_PLACE_UN + " » et « " + REFUS_PLACE_AJOUTEZ + " », sans aucun chiffre de la place et "
                          "sans bouton ; l'achat se valide « pièce du fournisseur manquante » (place-des-documents.md l. 19). Le modèle E5.6 "
                          "(Mobile Express, Montreuil) ne donne que la mise en page : société, établissement, compte et fournisseur sont ceux de "
                          "Boulangerie des Quais (questions.md Q70)",
                "vide": "administrateur qui a accès à tous les établissements (état illustratif, questions.md Q70) : « " + REFUS_PLACE_UN
                        + " » et « " + SEUL_PROPRIO + " », sans chiffre ni bouton",
                "refus": "autre compte, deux fichiers déposés (état illustratif) : « " + REFUS_PLACE_AUTRE + " », sans parler de la place"},
         doit_apparaitre=[REFUS_PLACE_UN, REFUS_PLACE_AJOUTEZ], doit_manquer=PLACE_HORS_PANNEAU),
    dict(lot="WBi", id="C23b", chemin="images-module-1d/images-module-24-C23b-depot-refuse-place-pleine-espace-de-la-societe.html",
         nom="Dépôt d'une pièce refusé, place pleine, dans l'espace de la société", espace="societe",
         depart="images-module-1d/images-module-10-E10.1-ajouter-une-charge-carburant.html",
         compte="Propriétaire · SARL Boulangerie des Quais (espace de la société)",
         modele="images-module-1d/images-module-10-E10.1-ajouter-une-charge-carburant.html",
         regle="place-des-documents.md l. 18 ; abonnements.md l. 37", calcul=[],
         etats={"rempli": "le 10/01/2028, propriétaire, espace de la société, « Charges », la pièce d'une charge : « " + REFUS_PLACE_UN + " », "
                          "« " + REFUS_PLACE_RESTE + " » et le bouton « " + AJOUTER_STOCKAGE + " », qui ouvre « Changer vos fonctions et vos "
                          "options » sur « Stockage » ; la charge reste à valider, sans TVA déduite (C27). Le modèle (Mobile Express) ne donne "
                          "que la mise en page : société et compte sont ceux de Boulangerie des Quais (questions.md Q70)",
                "vide": "administrateur qui a accès à tous les établissements (état illustratif) : le même message et la même place, sans "
                        "bouton, avec « " + SEUL_PROPRIO + " »",
                "refus": "autre compte, deux fichiers déposés (état illustratif) : « " + REFUS_PLACE_AUTRE + " », sans la place"},
         doit_apparaitre=[REFUS_PLACE_UN, REFUS_PLACE_RESTE, AJOUTER_STOCKAGE]),
    dict(lot="WBi", id="C24", chemin="images-module-1d/images-module-24-C24-a-faire-place-a-80.html", nom="« À faire » : place des documents à 80 %",
         depart="« À faire » de l'espace de la société", compte="Propriétaire · SARL Boulangerie des Quais", modele="images-module-1d/images-module-24-E24.6-a-faire-retard-et-suspension.html",
         regle="place-des-documents.md l. 21", calcul=[],
         etats={"rempli": "le 13/12/2027 (questions.md Q66) : « Vos documents déposés occupent 819,2 Mo sur 1 Go compris. Au-delà, vos nouveaux dépôts seront refusés ; rien ne s'efface. » avec « Ajouter « Stockage » »",
                "vide": "sous 80 % : pas d'entrée", "refus": "l'administrateur de tous les établissements : sans bouton, « " + SEUL_PROPRIO + " »"},
         doit_apparaitre=["Vos documents déposés occupent 819,2 Mo sur 1 Go compris."]),
    dict(lot="WBi", id="W30-PLACE-COMPTABLE", chemin="images-module-1d/images-module-24-W30-alerte-place-pleine-envoi-du-comptable.html",
         nom="Alerte : place pleine née d'un envoi du comptable", depart="« À faire » et cloche de l'espace de la société", compte="Propriétaire · SARL Boulangerie des Quais",
         modele="images-module-1d/images-module-24-E24.6-a-faire-retard-et-suspension.html", regle="place-des-documents.md l. 21", calcul=[],
         etats={"rempli": "chemin illustratif, le 10/01/2028, si un dépôt du comptable avait porté la place à 1 Go avant tout envoi refusé (questions.md Q66) : « La place de vos documents déposés est pleine : vos prochains dépôts seront refusés ; ceux de votre comptable continuent. Rien ne s'efface ; les documents faits par PILIQI et les factures électroniques reçues continuent sans limite. »",
                "vide": "sans objet", "refus": "l'administrateur : sans bouton"},
         doit_apparaitre=["vos prochains dépôts seront refusés ; ceux de votre comptable continuent."]),
    # Alerte de la fin de « Stockage », place au-delà de la place comprise (place-des-documents.md l. 23 et l. 21 ; questions.md Q58)
    dict(lot="WBi", id="W30-FIN-STOCKAGE", chemin="images-module-1d/images-module-24-W30-alerte-fin-de-stockage.html",
         nom="Alerte : « Stockage » a pris fin, place au-delà de la place comprise",
         depart="« À faire » et cloche de l'espace de la société, le 01/01/2028", compte="Propriétaire · SAS Mobile Express",
         modele="images-module-1d/images-module-24-E24.6-a-faire-retard-et-suspension.html",
         regle="place-des-documents.md l. 23 ; place-des-documents.md l. 21", calcul=[],
         etats={"rempli": "l'« À faire », la cloche et le bandeau de la page « Abonnement » disent « " + FIN_STOCKAGE + " », avec « Ajouter "
                          "« Stockage » » ; l'e-mail dit la même phrase",
                "vide": "à la fin de « Stockage », place sous 80 % : aucune alerte ; entre 80 % et la place comprise : l'alerte de 80 % (C24)",
                "refus": "l'administrateur de tous les établissements : la même alerte, sans bouton, « " + SEUL_PROPRIO + " » ; tout autre "
                         "compte : aucune alerte ; à un dépôt, « " + REFUS_PLACE_AUTRE + " »"},
         doit_apparaitre=[FIN_STOCKAGE, "Ajouter « Stockage »"]),
    dict(lot="WBi", id="C25", chemin="images-module-1d/images-module-24-C25-tresorerie-sans-tva.html", nom="« Trésorerie » sans « TVA en temps réel »",
         depart="images-module-1d/images-module-10-E10.4-tresorerie.html", compte="Propriétaire · EI Studio Marchal (avant le 16/11/2027 : sans « Trésorerie » ; image après)", modele="images-module-1d/images-module-10-E10.4-tresorerie.html",
         regle="abonnements-formules.md l. 32", calcul=[], etats={"rempli": "banque, espèces, factures à encaisser, sans TVA estimée ni échéance de la CA3", "vide": "sans objet", "refus": "sans objet"},
         doit_apparaitre=["Factures à encaisser"]),
    dict(lot="WBi", id="C27", chemin="images-module-1d/images-module-24-C27-charge-en-attente-de-sa-piece.html", nom="Charge en attente de sa pièce, place pleine",
         depart="images-module-1d/images-module-10-E10.1-charges-entete-et-tva-du-mois.html", compte="Propriétaire · SARL Boulangerie des Quais", modele="images-module-1d/images-module-10-E10.1-charges-entete-et-tva-du-mois.html",
         regle="place-des-documents.md l. 19", calcul=[], etats={"rempli": "le 10/01/2028, après le refus de sa pièce (C23b ; questions.md Q66) : la charge reste « À valider », sans TVA déduite, jusqu'au dépôt de sa pièce", "vide": "sans objet", "refus": "valider : refusé sans pièce"},
         doit_apparaitre=["À valider"]),
]

NON_DESSINES = {
    "C10b": "« Paiement par lien » est dans le forfait (abonnements-formules.md l. 20 et l. 26) : aucune facture n'est sans lui",
    "C19": "la caisse est dans le forfait (abonnements-formules.md l. 20) : aucune caisse ne se propose avec un prix",
    "C23 (« Stock »)": "la case « Stock » n'existe plus : le stock est dans le forfait (abonnements-formules.md l. 20) ; dans la vague B, "
                        "l'identifiant C23 nomme un autre écran, le dépôt refusé place pleine (renvoi écrit dans ecrans-nouveaux.tsv, questions.md Q59)",
    "C24 (« Stock »)": "même raison ; dans la vague B, l'identifiant C24 nomme l'« À faire » de la place à 80 % (renvoi écrit dans "
                        "ecrans-nouveaux.tsv, questions.md Q59)",
    "M2": "aucune règle ne demande un détail des commissions dans l'espace de la société : la facture du mois en donne une ligne par paiement (commission-paiement-en-ligne.md l. 23)",
    "M3": "la facture des commissions est déjà payée, retenue par Stripe (commission-paiement-en-ligne.md l. 23) : jamais impayée",
    "M4": "aucune règle ne demande un écran d'acceptation des conditions pour la commission hors la case de la connexion (commission-paiement-en-ligne.md l. 28) et l'annonce d'un prix (l. 27, pages N24.8 et EM24.11 corrigées)",
    "M5": "la fenêtre et l'e-mail du lien ne montrent jamais la commission (commission-paiement-en-ligne.md l. 28)",
    "M6": "la commission reste due sur un paiement remboursé ou contesté, sans avoir (commission-paiement-en-ligne.md l. 26), et rien n'est jamais rendu (l. 24) ; seul l'avoir d'une commission que l'éditeur rembourse lui-même chez Stripe se dessine (W30-PDF-AVOIR-COMMISSION, W30-AVOIR-A-DEUX ; l. 30) ; aucune page d'un établissement ne la montre hors « Paiement en ligne »",
    "M7": "aucune règle ne fait un écran du refus de Stripe de retenir la commission ; un prix de 0 € qui prend fin s'annonce comme toute hausse (commission-paiement-en-ligne.md l. 27)",
    "M17 (export)": "aucune règle ne demande d'export de l'onglet « Commissions » (commission-paiement-en-ligne.md l. 32) ; les totaux et la recherche sont dans W30-COMMISSIONS-TOTAUX",
    "M20": "un nouveau prix de la commission s'annonce comme tout changement de prix (commission-paiement-en-ligne.md l. 27) : pages N24.8, EM24.11 et E24.9 corrigées",
    "C14, C16": "vague C : vus par la société invitée sur la page de l'invitation du cabinet (C14) et par le cabinet (C16)",
    "page « Abonnement » du cabinet, phrase de la place de l'invitation": "vague C (cabinet) : la phrase « Les documents que [Cabinet] "
        "déposera chez vous compteront dans la place de vos documents ; ses dépôts ne sont jamais refusés. » (place-des-documents.md l. 22) "
        "va sur la page de l'invitation elle-même, images-module-13/N13.5-invitation-du-cabinet.html, écran C14, où la personne choisit "
        "ses fonctions (cabinets.md l. 52) ; jamais sur « Votre abonnement commence » (WBb-C20, WBb-C21) (questions.md Q71)",
}

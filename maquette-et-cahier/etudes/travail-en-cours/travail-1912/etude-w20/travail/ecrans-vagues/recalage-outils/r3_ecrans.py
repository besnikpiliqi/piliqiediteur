"""Recalage a38cd995 : ecrans_vague_b.py (écrans de la commission : trop retenu, note à deux et remise retirés ; avoir ajouté)."""
import sys
F = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/ecrans-vagues/vague-b-outils/ecrans_vague_b.py'
s = open(F, encoding='utf-8').read()


def rep(a, b, compte=1):
    global s
    if s.count(a) != compte:
        sys.exit('introuvable ou multiple (%d) : %r' % (s.count(a), a[:90]))
    s = s.replace(a, b)


def coupe(debut, fin, par=''):
    global s
    i = s.index(debut)
    j = s.index(fin, i)
    s = s[:i] + par + s[j:]


rep("PLACE_STOCKAGE, REFUS_PLACE_AUTRE, RETRAIT_STOCKAGE_80, RETRAIT_STOCKAGE_PLEINE, SEUL_PROPRIO, TROP_RETENU,",
    "PLACE_STOCKAGE, REFUS_PLACE_AUTRE, RETRAIT_STOCKAGE_80, RETRAIT_STOCKAGE_PLEINE, SEUL_PROPRIO,")
rep('''# Alerte de la place pleine née d'un envoi refusé''', '''# Données fixes du remboursement d'une commission fait par l'éditeur chez Stripe et de son avoir (commission-paiement-en-ligne.md l. 30 ;
# questions.md Q73) : une commission de Montreuil de la facture des commissions de novembre 2027, remboursée en entier le 14/12/2027
REF_REMB = "PS-7Q2F-0A27"
RETENU_COM_NOV = "Retenu par Stripe : 12,54 €"
# Alerte de la place pleine née d'un envoi refusé''')

# W30-TROP-RETENU retiré (commission-paiement-en-ligne.md l. 22 à l. 24 : rien à rendre)
coupe('    dict(lot="WBa", id="W30-TROP-RETENU"', '    # ------------------------------------------------------------------ WBb : choisir ses fonctions')

# W30-PDF-COMMISSIONS, W30-PDF-HAUSSE-TAUX (retiré), W30-PDF-COMPLEMENTAIRE, et l'avoir d'une commission remboursée
coupe('    dict(lot="WBc", id="W30-PDF-COMMISSIONS"', '    # ------------------------------------------------------------------ WBd : e-mails de la place des documents déposés', '''    dict(lot="WBc", id="W30-PDF-COMMISSIONS", chemin=M24 + "N24.6-facture-des-commissions.html", nom="PDF de la facture des commissions du mois",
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
         etats={"rempli": "avoir de PILIQI du 15/12/2027 qui cite la facture des commissions de novembre 2027 (son numéro) ; une ligne : la "
                          "commission du paiement " + REF_REMB + " de Montreuil, au taux de sa facture (20 %), pour le montant remboursé, TVA "
                          "comprise : −0,18 € HT, TVA −0,04 €, −0,22 € TTC ; « Déjà remboursé par Stripe : 0,22 € », sans rien à payer ni "
                          "crédit laissé ; jamais un `fr_` (cas ME-AVOIR-COM ; questions.md Q73)",
                "vide": "sans objet : un avoir ne naît que d'un remboursement fait par l'éditeur",
                "refus": "un autre compte : « Cette page n'est pas ouverte à votre compte. » (abonnements.md l. 37)"},
         doit_apparaitre=[REF_REMB, "−0,18 €", "−0,04 €", "−0,22 €", "Déjà remboursé par Stripe : 0,22 €"]),
''')

# onglet « Commissions » : colonnes de l. 32, totaux de `commissions_mois` (l. 29)
rep('''         etats={"rempli": "totaux de chaque mois, de toutes les sociétés et par société ; recherche d'une société par SIREN ou dénomination",
                "vide": "un mois sans commission : « Aucune commission ce mois-ci. »", "refus": "compte limité à l'approbation : W30-COMMISSIONS-REFUS"},
         doit_apparaitre=["Commissions"]),''',
    '''         etats={"rempli": "totaux de chaque mois lus dans `commissions_mois`, nombre de paiements et somme retenue (commission-paiement-en-ligne.md "
                          "l. 29), de toutes les sociétés et par société : novembre 2027, toutes les sociétés 82 paiements, 18,04 € ; SAS Mobile "
                          "Express 57, 12,54 € ; SAS Maison Ferrand 25, 5,50 € ; recherche d'une société par SIREN ou dénomination",
                "vide": "un mois sans commission : « Aucune commission ce mois-ci. »", "refus": "compte limité à l'approbation : W30-COMMISSIONS-REFUS"},
         doit_apparaitre=["Commissions", "18,04 €", "12,54 €", "5,50 €"]),''')
rep('''         etats={"rempli": "date, société (dénomination, SIREN), établissement (nom et code), référence PILIQI du paiement, prix HT, taux, somme retenue, somme rendue, état, numéro de sa facture ; jamais un client ni un identifiant de Stripe ; page suivante",''',
    '''         etats={"rempli": "date, société (uuid, dénomination, SIREN), établissement (nom et code), référence PILIQI du paiement, taux, somme retenue (0,22 €), état et numéro de sa facture ; jamais un client, un identifiant de Stripe ni le montant du paiement ; page suivante",''')
rep('''         doit_apparaitre=["Somme retenue", "Somme rendue"]),''', '''         doit_apparaitre=["Somme retenue"]),''')

# « À traiter » : plus de trop retenu ; remboursement fait chez Stripe
coupe('    dict(lot="WBh", id="W30-A-TRAITER"', '    # ------------------------------------------------------------------ WBi : fonctions non prises, retraits, place', '''    dict(lot="WBh", id="W30-A-TRAITER", chemin=M25 + "N25.7-a-traiter-commissions.html", nom="« À traiter » : entrées de la commission et « Marquer traitée »",
         depart=M25 + "N25.7-a-traiter-gestes-a-approuver.html", compte="Opérateur de l'éditeur", modele=M25 + "N25.7-a-traiter-gestes-a-approuver.html",
         regle="commission-paiement-en-ligne.md l. 30 ; administration-de-l-editeur.md l. 31 ; commission-paiement-en-ligne.md l. 38 ; "
               "administration-de-l-editeur.md l. 91", calcul=["ME-AVOIR-COM", "COMMISSION"],
         etats={"rempli": "remboursement d'une commission fait hors de PILIQI, que l'éditeur a fait à la main chez Stripe : SAS Mobile Express "
                          "(SIREN 005 569 900), référence PILIQI du paiement " + REF_REMB + ", remboursé le 14/12/2027, 0,22 €, jamais le `fr_` ; "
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
                          + REF_REMB + " (facture des commissions de novembre 2027, remboursé le 14/12/2027, 0,22 €) ; récapitulatif de l'avoir : "
                          "−0,18 € HT, TVA −0,04 €, −0,22 € TTC, déjà remboursé par Stripe ; en attente du second opérateur (cas ME-AVOIR-COM ; "
                          "questions.md Q73)",
                "vide": "aucun remboursement sans avoir : « Aucun remboursement de commission sans avoir. »",
                "refus": "le même opérateur ne peut approuver son geste (modèle N25.21-geste-formule-propre-refus-meme-operateur)"},
         doit_apparaitre=[REF_REMB, "0,22 €", "−0,18 €", "−0,04 €", "−0,22 €"]),
''')
open(F, 'w', encoding='utf-8').write(s)
print('ok')

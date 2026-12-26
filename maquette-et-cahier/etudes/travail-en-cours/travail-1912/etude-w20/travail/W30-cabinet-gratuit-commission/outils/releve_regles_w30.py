# -*- coding: utf-8 -*-
# W30 : produit releve-regles.md depuis des entrees verifiees (chaque citation doit etre dans sa ligne).
# Lecture seule du depot ; n'ecrit que dans le dossier W30.
import json, os, re, subprocess, sys, collections

R = "/home/user/piliqiediteur/"
W30 = "/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W30-cabinet-gratuit-commission/"
SORTIE = W30 + "releve-regles.md"

def chemin(f):
    if f == "CLAUDE.md":
        return R + "CLAUDE.md"
    if f == "feuille-de-route.md":
        return R + ".claude/feuille-de-route.md"
    return R + ".claude/rules/" + f

def affiche(f):
    if f == "CLAUDE.md":
        return "CLAUDE.md"
    if f == "feuille-de-route.md":
        return ".claude/feuille-de-route.md"
    return ".claude/rules/" + f

cache = {}
def ligne(f, n):
    if f not in cache:
        with open(chemin(f), encoding="utf-8") as h:
            cache[f] = h.read().split("\n")
    l = cache[f]
    if n < 1 or n > len(l):
        return None
    return l[n - 1]

# Lignes du releve W29 (commit 3ca2e9b3).
W29 = {("CLAUDE.md", 107), ("cabinets.md", 25), ("prix-et-tva.md", 69), ("integrations-et-paiement-en-ligne.md", 34),
       ("demonstration.md", 25), ("demonstration.md", 26), ("emails-audit-fichiers.md", 38), ("feuille-de-route.md", 15),
       ("feuille-de-route.md", 16), ("inscription-et-verification.md", 71), ("devis.md", 70), ("documents-de-vente.md", 118),
       ("comptabilite-cloture-banque-et-tresorerie.md", 36), ("livre-de-police-et-occasion.md", 86),
       ("isolation-et-lectures.md", 67), ("ecrans.md", 97), ("production-comptable-du-cabinet.md", 28),
       ("administration-de-l-editeur.md", 51)}
W29 |= {("comptes-et-equipe.md", n) for n in (32, 33, 34, 35, 38, 54, 92, 93, 99, 103, 106, 107)}
W29 |= {("caisse-et-clotures.md", n) for n in (18, 40, 84, 119)}
W29 |= {("achats-et-stock.md", n) for n in (20, 68)}
W29 |= {("paiements-et-avoirs.md", n) for n in (31, 63, 83, 84)}
W29 |= {("societe-et-etablissements.md", n) for n in (21, 38, 43, 103)}
W29 |= {("tableau-de-bord.md", n) for n in (13, 15, 17, 33, 36)}
W29 |= {("equipe-du-cabinet.md", n) for n in (15, 58, 63, 65)}
# Lignes que W29 a verifiees et laissees.
W29_LAISSEES = {("abonnements-formules.md", 20), ("abonnements.md", 34), ("cabinets.md", 100),
                ("abonnements-formules.md", 37), ("cabinets.md", 61)}

THEMES = collections.OrderedDict([
    ("T1", "La carte : « Paiement par lien » entre au forfait, huit fonctions, plafond"),
    ("T2", "Paiement en ligne : la commission prise sur chaque paiement"),
    ("T3", "L'argent de la commission : facture, TVA, charge et écriture de la société, conservation"),
    ("T4", "Espace de l'éditeur : écran des commissions, tables, lectures"),
    ("T5", "Le cabinet gratuit"),
    ("T6", "Données personnelles, journaux, écrans de la société, démonstration"),
    ("T7", "Sommaires, feuille de route, plan, outillage, lois à relire"),
])
GROUPES = collections.OrderedDict([
    ("A", "A. Lignes directes : le texte dit le contraire de la décision ou nomme ce qui change"),
    ("B", "B. Lignes indirectes dont le texte change (listes, renvois, prix datés, lectures, tables)"),
    ("C", "C. Ricochets : le texte peut rester, son effet change ou dépend d'un point ouvert"),
])

E = []
def e(g, t, f, n, cites, p, c):
    E.append(dict(g=g, t=t, f=f, n=n, q=cites, p=p, c=c))

# ---------------------------------------------------------------- T1 : la carte
e("A", "T1", "abonnements-formules.md", 19,
  ["« Votre comptable », 15 € ; « Paiement par lien », 20 € ;",
   "le forfait et les fonctions ne coûtent jamais plus de 79 € HT par mois"],
  "« Paiement par lien » sort de la carte et entre au forfait : il reste huit fonctions. Le plafond reste à 79 € (prix de l'éditeur), mais les huit fonctions et le forfait font 13 + 8 + 8 + 5 + 5 + 5 + 8 + 15 + 15 = 82 € ; s'il en manque une seule, 77 € au plus : le plafond ne joue plus que pour une société qui prend tout, pour 3 € au plus.",
  "Retirer « Paiement par lien », 20 € de la liste ; garder le plafond de 79 € tel que l'éditeur l'a fixé ; aucun autre prix ne change.")
e("A", "T1", "abonnements-formules.md", 20,
  ["- Dans le forfait : tout ce que la page des abonnements range « dans votre forfait » :"],
  "Le paiement d'une facture par un lien Stripe entre « dans votre forfait », avec une bulle à côté qui dit que chaque paiement coûte 0,20 € HT, en plus des frais de Stripe.",
  "Ajouter à la liste du forfait le paiement d'une facture par un lien Stripe et le contenu de sa bulle (0,20 € HT par paiement, en plus des frais de Stripe, payés par la société et jamais ajoutés au montant du client).")
e("A", "T1", "abonnements-formules.md", 26,
  ["« Paiement par lien » ajoute le paiement d'une facture par un lien avec Stripe, par carte, Apple Pay et Google Pay compris, sur le compte Stripe de la société"],
  "La phrase décrit une fonction qui n'existe plus.",
  "Déplacer ce que fait le paiement par lien vers « Dans le forfait » (l. 20) ; garder la phrase sur l'API, qui reste hors du forfait.")
e("A", "T1", "abonnements-formules.md", 44,
  ["sans « Paiement par lien », un lien de paiement déjà envoyé reste payable ;"],
  "On ne peut plus retirer le paiement par lien : ce cas n'existe plus.",
  "Retirer cette proposition de « Retirer une fonction n'efface rien ».")
e("A", "T1", "abonnements-formules.md", 54,
  ["le forfait, « Charges », « Comptabilité », « Votre comptable » et « Paiement par lien » (71 €) tout le mois, puis « TVA en temps réel » et « Trésorerie » ajoutées le 16 : lignes 71,00 + 4,00 + 2,50 = 77,50 €, plafond − 2,50 €, total 75,00 € HT."],
  "Sans « Paiement par lien », la même société fait 51 € + 4,00 + 2,50 = 57,50 € : aucune ligne du plafond. Le calcul du plafond reste juste ; seul l'exemple tombe.",
  "Refaire l'exemple avec la seule configuration où le plafond joue (les huit fonctions, 82 €, ramenées à 79 €, ou une fonction ajoutée en cours de mois à une société qui avait déjà les sept autres).")
e("A", "T1", "abonnements-formules.md", 55,
  ["`tarifs_fonctions`, table du site, tient le prix daté de chaque fonction ;",
   "un cabinet d'expertise comptable suit sa page dédiée."],
  "La commission est un prix de l'éditeur : comme toute case de l'abonnement, elle vit datée dans une table, jamais dans le code. La ligne de « Paiement par lien » se ferme à sa date. Le cabinet ne suit plus une page à venir.",
  "Dire où vit le prix daté de la commission (`tarifs_abonnement` ou une table à part) ; fermer à sa date la ligne de « Paiement par lien » de `tarifs_fonctions` et chaque période en cours de `fonctions_societe`, sans rien supprimer ni facturer de retrait ; remplacer « suit sa page dédiée » par la gratuité du cabinet.")
e("A", "T1", "activites-et-limites.md", 42,
  ["paiement d'une facture par un lien avec Stripe avec la fonction « Paiement par lien »"],
  "Le paiement par lien n'est plus une fonction.",
  "Le ranger avec ce qu'a tout établissement, dans le forfait, avec la commission de 0,20 € HT par paiement (ou un renvoi).")
e("A", "T1", "integrations-et-paiement-en-ligne.md", 34,
  ["Sans « Paiement par lien », le mode ne se montre pas ; avec elle et sans compte connecté, il se montre grisé"],
  "Le mode « Paiement en ligne » ne dépend plus d'une fonction. W29 touche la même ligne (A13 : qui crée et retire le lien).",
  "Le mode se montre toujours ; grisé tant qu'aucun compte n'est connecté. Écrire les deux changements en une seule passe avec W29.")
e("B", "T1", "abonnements-formules.md", 30,
  ["« Changer vos fonctions et vos options » montre chaque fonction avec ce qu'elle ajoute, son prix et ses liens avec les autres"],
  "La bulle demandée par l'éditeur se pose sur la carte, à côté du forfait.",
  "Dire que la carte montre, dans le forfait, le paiement par lien et sa bulle (0,20 € HT par paiement, en plus des frais de Stripe).")
e("B", "T1", "abonnements-formules.md", 47,
  ["la société garde, pour le forfait, chaque fonction, le plafond et chaque option, les prix en vigueur à sa validation"],
  "La commission est un nouveau prix de l'éditeur.",
  "Dire si la commission se garde douze mois comme les autres prix (point ouvert 12).")
e("B", "T1", "abonnements-formules.md", 48,
  ["à l'année, 15 % de moins sur tout, pris sur le forfait et les fonctions une fois ramenés au plafond et sur chaque option"],
  "« 15 % de moins sur tout » : la commission en fait-elle partie ? Elle se compte par paiement, pas par mois.",
  "Dire que la commission n'entre pas dans la remise de 15 % (ou l'inverse) et qu'elle se facture chaque mois même à l'année (point ouvert 12).")
e("B", "T1", "abonnements-formules.md", 53,
  ["disent dans leur partie « Abonnement » le forfait, chaque fonction et son prix HT, le plafond, les options"],
  "Les conditions générales doivent dire la commission avant tout paiement.",
  "Ajouter la commission (montant HT, ce qu'est un paiement, sa TVA, comment elle se prend et se facture, son sort au remboursement et à la contestation) et la gratuité du cabinet avec sa condition.")
e("B", "T1", "abonnements.md", 24,
  ["le forfait, chaque fonction, le plafond et chaque option ont, datés, leur prix mensuel HT"],
  "La commission est un prix daté, mais par paiement, pas mensuel.",
  "Ajouter la commission par paiement, datée, à la liste des prix.")
e("B", "T1", "abonnements.md", 25,
  ["Un nouveau prix du forfait, d'une fonction, du plafond ou d'une option"],
  "Une commission plus haute est une hausse.",
  "Ajouter la commission à ce qui fait une nouvelle ligne de prix datée et une hausse.")
e("B", "T1", "abonnements.md", 82,
  ["Changement de prix : une nouvelle ligne de prix datée (forfait, fonction, plafond ou option)"],
  "Le changement de la commission s'annonce trois mois avant, comme tout prix.",
  "Ajouter la commission à la liste ; dire aussi comment s'annonce sa première mise en place aux sociétés déjà abonnées (point ouvert 12).")
e("B", "T1", "abonnements.md", 95,
  ["La page publique des abonnements ne lit que les prix publics du forfait, des fonctions, du plafond et des options"],
  "La page publique montre la commission dans la bulle du forfait.",
  "Ajouter le prix public de la commission à ce qu'elle lit.")
e("C", "T1", "abonnements-formules.md", 15,
  ["Décisions de l'éditeur sur le forfait, les fonctions, leurs liens et leur plafond, les options"],
  "En-tête du fichier : ce qu'il tient.",
  "Y ajouter la commission par paiement et la gratuité du cabinet si ce fichier les tient.")
e("C", "T1", "abonnements-formules.md", 35,
  ["L'abonnement du mois : le forfait, les fonctions, ramenés au plafond, les établissements, les comptes et le nombre de factures choisis se paient chaque mois"],
  "La commission n'est pas dans cette liste.",
  "Dire si la commission fait partie de la facture du mois ou d'une facture à part (point ouvert 2).")
e("C", "T1", "abonnements-formules.md", 42,
  ["Le propriétaire choisit aux premières étapes les fonctions, le paiement et le nombre de factures"],
  "Les premières étapes montrent la carte : le paiement par lien y est dans le forfait, avec sa bulle.",
  "Vérifier à l'écriture que les premières étapes et la page de l'invitation montrent la bulle comme la carte.")
e("C", "T1", "abonnements-formules.md", 50,
  ["une fonction ajoutée se paie pour la hausse du prix du forfait et des fonctions ramené au plafond, rien quand le plafond est déjà atteint"],
  "Inchangé dans le texte ; « rien quand le plafond est déjà atteint » ne peut plus arriver qu'à la huitième fonction.",
  "Rien, sauf si l'exemple de la l. 54 est refait ici.")
e("C", "T1", "paiements-et-avoirs.md", 16,
  ["Le mode « Paiement en ligne » se choisit aussi dans la fenêtre du paiement d'une facture, sans rien y enregistrer"],
  "Le mode n'est plus soumis à une fonction (voir `integrations-et-paiement-en-ligne.md:34`).",
  "Vérifier qu'aucune condition de fonction n'y reste.")

# ---------------------------------------------------------------- T2 : paiement en ligne et commission
e("A", "T2", "integrations-et-paiement-en-ligne.md", 16,
  ["elle paie elle-même ses commissions à Stripe et reçoit son argent sur son compte Stripe, qu'elle gère dans l'administration de Stripe ; PILIQI ne touche jamais l'argent.",
   "Ce compte de plateforme, au nom de l'éditeur, ne reçoit aucun paiement d'un client d'une société, seulement les abonnements à PILIQI (voir « Abonnements »), et un paiement ne porte ni frais de plateforme ni transfert"],
  "PILIQI prend désormais 0,20 € HT sur chaque paiement par Stripe, en plus des frais de Stripe : si Stripe la retient (frais de plateforme), elle arrive au compte de plateforme de l'éditeur.",
  "Écrire la commission : qui la paie (la société), combien, sur quel paiement, comment elle est prise (retenue par Stripe ou facture de PILIQI : point ouvert 2) ; « ne touche jamais l'argent » et « ni frais de plateforme » à réécrire ; garder « aucun paiement d'un client d'une société » et « ni transfert ».")
e("A", "T2", "integrations-et-paiement-en-ligne.md", 18,
  ["l'argent va du client au compte Stripe qui sert à l'établissement de la facture, toujours au nom de la société, jamais à un compte de l'éditeur"],
  "L'analyse « hors des services de paiement » (CMF, L. 314-1, III, 7°, et L. 521-2 ; directive (UE) 2015/2366, art. 3, j) suppose qu'aucune part du paiement ne va à l'éditeur. Un frais de plateforme retenu sur le compte de la société change les faits.",
  "Refaire l'analyse avec la retenue (point ouvert 2) ; garder ce qui reste vrai (le client paie sur la page du prestataire, PILIQI n'initie aucun paiement et ne voit aucune donnée de carte).")
e("A", "T2", "integrations-et-paiement-en-ligne.md", 20,
  ["et, pour chaque versement à la banque, sa référence, sa date, son net et, par paiement, remboursement ou contestation qu'il porte, sa référence, son montant et les frais retenus"],
  "PILIQI reçoit aussi, pour chaque paiement, le montant de la commission retenue, son identifiant chez Stripe et son remboursement éventuel ; les « frais retenus » d'un versement mêlent ceux de Stripe et ceux de PILIQI.",
  "Ajouter ce que PILIQI reçoit de la commission ; distinguer les frais de Stripe et la commission de PILIQI.")
e("A", "T2", "integrations-et-paiement-en-ligne.md", 21,
  ["Les conditions générales de PILIQI disent ce que PILIQI, plateforme Connect, lit et fait sur le compte Stripe connecté pour la société (créer les sessions de paiement ; lire les paiements, les remboursements, les contestations, les versements et l'état du compte), et l'y autorisent"],
  "PILIQI fait une chose de plus sur le compte connecté : y faire prélever sa commission.",
  "Ajouter à la clause le prélèvement de la commission (montant, TVA, sort au remboursement) ; Claude l'écrit, l'éditeur la valide.")
e("A", "T2", "integrations-et-paiement-en-ligne.md", 24,
  ["elle y paie ses frais et répond de ses pertes, et PILIQI n'en contrôle rien.",
   "Chaque paiement est une session de paiement que PILIQI crée sur ce compte (en-tête `Stripe-Account`), sans `application_fee_amount`, `transfer_data` ni `on_behalf_of`."],
  "Prendre la commission sur le paiement se fait par `application_fee_amount` sur la session (paiement direct gardé).",
  "Si la commission est retenue : la session porte `application_fee_amount` (en centimes entiers, montant TTC ou HT : point ouvert 2), jamais `transfer_data` ni `on_behalf_of` ; dire que le tableau de bord Stripe de la société montre ce frais.")
e("A", "T2", "integrations-et-paiement-en-ligne.md", 48,
  ["les frais vers la charge du prestataire saisie par la société, ou en attente en `4711`, motif « Frais du prestataire, facture attendue »"],
  "Le net versé porte aussi la commission de PILIQI, retenue par Stripe ; l'affectation doit la séparer des frais de Stripe.",
  "Ajouter la part de la commission : vers la facture des commissions de PILIQI importée en charge, ou en attente en `4711` avec son propre motif ; l'écran nomme Stripe et PILIQI à part.")
e("A", "T2", "paiements-et-avoirs.md", 34,
  ["l'argent va directement à la société, jamais à l'éditeur"],
  "Avec la retenue, une part de chaque paiement revient à l'éditeur.",
  "Dire que le paiement du client va entier à la société et que la commission de PILIQI se prend ensuite (retenue par Stripe ou facture), selon le point ouvert 2.")
e("A", "T2", "paiements-et-avoirs.md", 38,
  ["La société paie les frais de Stripe sur son compte Stripe, ou celui que le propriétaire a branché pour l'établissement ; PILIQI ne prend rien sur les paiements. Le paiement s'enregistre pour la somme entière payée par le client ; les frais que retient le prestataire sont une charge de la société, jamais déduits du paiement"],
  "« PILIQI ne prend rien sur les paiements » devient faux.",
  "Écrire la commission de 0,20 € HT par paiement réussi ; garder « le paiement s'enregistre pour la somme entière » ; la commission est une charge de la société, jamais déduite du paiement de la facture ni ajoutée au montant du client.")
e("B", "T2", "integrations-et-paiement-en-ligne.md", 12,
  ["Ce que d'autres thèmes tiennent ne se répète pas ici :"],
  "En-tête : renvois vers les autres thèmes.",
  "Ajouter le renvoi vers le thème qui tiendra la facture et la TVA de la commission et vers l'écran des commissions de l'éditeur.")
e("B", "T2", "integrations-et-paiement-en-ligne.md", 31,
  ["Tests du compte Stripe (décision de Claude, option recommandée) : Stripe est simulé dans la CI, qui ne l'appelle jamais, et chaque cas a son test"],
  "Nouveaux cas à tester.",
  "Ajouter : montant de la commission envoyé à la session, aucune commission sur un passage non payé, une seule ligne de commission par paiement (concurrence de deux notifications), remboursement, contestation, versement net, isolation de la table des commissions.")
e("B", "T2", "paiements-et-avoirs.md", 40,
  ["Le compte Stripe de la société et celui d'un établissement, le lien et sa page, le passage, l'attente, le refus, le trop-perçu, la contestation tardive, le remboursement signalé et le versement : voir « Intégrations et paiement en ligne »"],
  "Liste des renvois.",
  "Y ajouter la commission.")
e("C", "T2", "integrations-et-paiement-en-ligne.md", 22,
  ["Les écrans nomment le prestataire partout où l'argent est en jeu ; PILIQI ne s'y présente jamais comme celui qui encaisse."],
  "Reste vrai ; mais là où le net d'un versement se montre, la commission de PILIQI doit être nommée comme telle, à part des frais de Stripe.",
  "Vérifier à l'écriture.")
e("C", "T2", "integrations-et-paiement-en-ligne.md", 30,
  ["chaque écriture qu'elle fait est en plus unique, dans l'établissement, par l'objet de Stripe qu'elle traite et le type de l'événement"],
  "La ligne de la commission naît avec le paiement : elle doit être unique par paiement.",
  "Dire que la commission s'écrit dans la même transaction que le paiement, une fois, par l'identifiant du paiement (unicité : point ouvert 11).")
e("C", "T2", "integrations-et-paiement-en-ligne.md", 42,
  ["`account.updated` et `account.application.deauthorized`"],
  "Les événements des frais de plateforme (`application_fee.created`, `application_fee.refunded`) arrivent au compte de plateforme, pas aux comptes connectés.",
  "Si la commission se suit par ces événements, dire où ils se reçoivent ; sinon dire qu'elle se lit sur `checkout.session.completed` et sur les remboursements.")
e("C", "T2", "integrations-et-paiement-en-ligne.md", 45,
  ["Une contestation s'enregistre à toute date par la contre-passation que fait PILIQI, sans vendeur, motif « Paiement en ligne contesté »"],
  "Stripe ne rend pas de lui-même un frais de plateforme à une contestation.",
  "Dire le sort de la commission d'un paiement contesté, et d'un litige gagné (point ouvert 7).")
e("C", "T2", "integrations-et-paiement-en-ligne.md", 47,
  ["Un remboursement signalé par le prestataire n'enregistre rien"],
  "La société rembourse dans son tableau de bord Stripe : le frais de plateforme ne revient pas de lui-même (`refund_application_fee`). PILIQI ne rembourse rien lui-même.",
  "Dire si la commission d'un paiement remboursé, en tout ou en partie, se rend (remboursement du frais ou avoir sur la facture des commissions) ou se garde (point ouvert 7).")
e("C", "T2", "integrations-et-paiement-en-ligne.md", 62,
  ["puis le seul passage ou paiement que nomme la notification, par sa référence, dans cette société"],
  "La notification d'un paiement écrit aussi sa commission, dans la société : aucune lecture nouvelle tant que la commission se lit dans l'événement du paiement.",
  "Ajouter une lecture seulement si des événements `application_fee.*` du compte de plateforme sont retenus (ils nomment le compte connecté et le paiement).")
e("C", "T2", "integrations-et-paiement-en-ligne.md", 64,
  ["Les tâches planifiées (liens qui expirent, connexions en cours et comptes « à confirmer » expirés, état des comptes"],
  "Une tâche nouvelle : la facture mensuelle des commissions.",
  "La ranger ici ou dans « Abonnements » (`abonnements.md:91`), une société à la fois, depuis son contexte.")
e("C", "T2", "paiements-et-avoirs.md", 36,
  ["PILIQI enregistre seul le paiement en ligne, dès que le prestataire de paiement le confirme"],
  "La commission naît avec ce paiement.",
  "Rien, si la commission est dite dans `integrations-et-paiement-en-ligne.md`.")
e("C", "T2", "abonnements.md", 65,
  ["Une notification du prestataire d'encaissement s'enregistre une seule fois, l'identifiant de son événement servant de jeton"],
  "Vaut aussi pour un événement de commission reçu au compte de plateforme, s'il est retenu.",
  "Vérifier à l'écriture (point ouvert 2).")
e("C", "T2", "abonnements.md", 93,
  ["La réception des notifications du prestataire d'encaissement, à l'adresse de l'éditeur, vérifie la signature avant toute autre lecture, puis lit la seule facture ou le seul moyen de paiement que nomme la notification"],
  "Un événement `application_fee.*` arriverait à cette adresse et nommerait un paiement, ni une facture ni un moyen de paiement.",
  "Ajouter cette lecture seulement si ces événements sont retenus.")

# ---------------------------------------------------------------- T3 : l'argent de la commission
e("A", "T3", "abonnements.md", 45,
  ["Une ligne par prix : le forfait, avec l'établissement compris du mois nommé, avec ses jours ; chaque fonction, avec ses jours ; la ligne « Plafond de 79 € HT par mois », en négatif, quand elle s'applique"],
  "Lignes de la facture du mois : la commission n'y est pas ; la ligne « Paiement par lien » disparaît.",
  "Ajouter la ligne des commissions du mois (nombre de paiements × 0,20 € HT) ou dire qu'elles ont leur facture à part (point ouvert 2) ; la ligne du plafond ne s'imprime plus qu'avec les huit fonctions.")
e("A", "T3", "abonnements.md", 51,
  ["le forfait, les fonctions, la ligne du plafond, les comptes en plus et les factures en plus et au-delà prennent le territoire du siège : 20 % en métropole et en Corse ; 8,5 % en Guadeloupe, en Martinique et à La Réunion, due par l'éditeur ; aucune TVA en Guyane, à Mayotte, à Saint-Martin, à Saint-Barthélemy et à Saint-Pierre-et-Miquelon"],
  "TVA de la commission : territoire du siège ou de l'établissement du paiement ? 0,20 € HT font 0,24 € TTC à 20 %, 0,217 € à 8,5 % (pas un centime entier), 0,20 € sans TVA : une retenue par paiement en centimes ne tombe pas juste à 8,5 %.",
  "Dire le territoire de la ligne des commissions et comment se fait l'arrondi (TVA sur le total du mois, ou retenue HT et TVA facturée à part) : point ouvert 2.")
e("A", "T3", "abonnements.md", 91,
  ["La tâche de facturation du mois lit les abonnements en cours (société, état)",
   "jamais un document"],
  "La facture des commissions lit les commissions du mois de chaque société.",
  "Ajouter cette lecture (table des commissions de la société, par date), une société à la fois, sans document ni client.")
e("B", "T3", "abonnements.md", 43,
  ["pour son abonnement du mois et ses factures au-delà"],
  "La facture du mois porte aussi les commissions du mois, ou une facture à part part le même jour.",
  "Dire laquelle (point ouvert 2) ; « aucune facture sans jour compté » : une facture des commissions d'un cabinet gratuit n'a pas de jour compté.")
e("B", "T3", "abonnements.md", 54,
  ["le type « Abonnements et logiciels » proposé"],
  "La commission n'est pas un abonnement : son type de charge est à dire.",
  "Proposer pour la commission « Frais bancaires » (`627`) ou un autre type de la liste de PILIQI (voir `charges-et-tva.md:32`) ; dire si une facture qui mêle abonnement et commissions propose deux lignes de types différents.")
e("B", "T3", "abonnements.md", 55,
  ["les factures et avoirs de PILIQI, leurs paiements, leurs relances, l'abonnement, ses suspensions et les références d'un moyen de paiement sont"],
  "Les lignes des commissions sont des pièces de l'éditeur (base de ses factures) : dix ans.",
  "Ajouter les commissions (société, date, montant, identifiant du paiement) à ce que l'éditeur garde dix ans.")
e("B", "T3", "abonnements.md", 58,
  ["Recevoir ce qui lui est dû n'est pas un service de paiement ; il ne touche jamais l'argent d'une société pour un tiers"],
  "Reste vrai, mais l'éditeur encaisse désormais aussi par retenue de Stripe sur le compte connecté, et plus seulement par prélèvement ou carte sur son compte.",
  "Ajouter ce mode d'encaissement de la commission (point ouvert 2).")
e("B", "T3", "charges-et-tva.md", 32,
  ["La liste de PILIQI, datée, donne à chaque type son compte du PCG en vigueur"],
  "Type de charge et compte de la commission.",
  "Dire le type proposé (« Frais bancaires » `627` ou un compte `6278` à ajouter) et la TVA déductible de la commission.")
e("B", "T3", "comptabilite-cloture-banque-et-tresorerie.md", 37,
  ["ses parts remplies (`5118`, frais de Stripe ou `4711`)"],
  "Le versement porte une part de plus : la commission de PILIQI.",
  "Ajouter la part de la commission (vers la facture de PILIQI ou `4711`).")
e("B", "T3", "isolation-et-lectures.md", 42,
  ["son abonnement, ses fonctions prises, datées, ses réglages de l'abonnement (paiement, factures en plus), son forfait propre"],
  "Liste des données propres à une société (`BelongsToSociete`).",
  "Y ajouter ses commissions si la table est de la société (point ouvert 11).")
e("B", "T3", "isolation-et-lectures.md", 79,
  ["Abonnements (tâche de facturation du mois, notifications du prestataire d'encaissement"],
  "Liste des lectures de l'abonnement.",
  "Ajouter la lecture des commissions par la tâche de facturation et la lecture qui établit la gratuité d'un cabinet (voir T5).")
e("B", "T3", "vitesse-et-tables-de-totaux.md", 82,
  ["Paiement en ligne (voir « Intégrations et paiement en ligne ») (décision de Claude) : chaque lecture filtre par l'établissement"],
  "Lectures du module : la table des commissions a ses index (société et date ; identifiant du paiement).",
  "Ajouter ses index et dire qu'aucun écran d'un établissement ne la lit.")
e("B", "T3", "tables-de-la-base.md", 226,
  ["`tarifs_abonnement` et `tarifs_fonctions`, tables du site"],
  "Le prix daté de la commission et la table des commissions (fiche de création, niveau, clés composées, unicités, sécurité au niveau des lignes, droits).",
  "Ajouter le prix daté de la commission et la fiche de la table des commissions ; la ligne de « Paiement par lien » de `tarifs_fonctions` se ferme, jamais supprimée.")
e("B", "T3", "conservation-et-effacements.md", 48,
  ["les factures et avoirs de PILIQI, leurs paiements, leurs relances, l'abonnement, ses suspensions et les références d'un moyen de paiement de l'abonnement, dix ans"],
  "Les commissions sont des pièces de l'éditeur.",
  "Les ajouter, gardées dix ans, même après « Effacer maintenant ».")
e("B", "T3", "conservation-et-effacements.md", 52,
  ["PILIQI ne garde que ses propres pièces"],
  "Au départ d'une société, ses commissions restent à l'éditeur.",
  "Ajouter les commissions à « ses propres pièces » (sans le client ni la facture).")
e("C", "T3", "abonnements.md", 44,
  ["payée à l'année, la facture de l'année part le premier jour de l'année payée"],
  "Une société payée à l'année a des commissions chaque mois.",
  "Dire que les commissions se facturent chaque mois même à l'année (point ouvert 12).")
e("C", "T3", "abonnements.md", 48,
  ["la catégorie « Prestations de services », la période comme date de la prestation"],
  "La commission est une prestation de services ; mentions inchangées, sauf si la facture dit les sommes déjà retenues (« acquittée »).",
  "Vérifier les mentions de la facture des commissions (point ouvert 2).")
e("C", "T3", "abonnements.md", 49,
  ["Échéance de toute facture de PILIQI : le 15 du mois de son émission"],
  "Une facture des commissions déjà retenues par Stripe est payée à son émission.",
  "Dire son échéance et son état « réglée » si la retenue la couvre.")
e("C", "T3", "abonnements.md", 53,
  ["Transmission : chaque facture et chaque avoir de PILIQI se déposent sur la plateforme agréée de l'éditeur"],
  "La facture des commissions est une facture de PILIQI : même plateforme, même e-reporting.",
  "Rien, si elle est une facture de PILIQI.")
e("C", "T3", "abonnements.md", 94,
  ["La tâche des relances et de la suspension pour impayé lit les factures de PILIQI dues par leur échéance"],
  "Une commission non retenue (versement en échec, compte coupé) laisse une somme due, même chez un cabinet gratuit.",
  "Dire si un impayé de commissions se relance et suspend comme l'abonnement (point ouvert 3).")
e("C", "T3", "abonnements.md", 96,
  ["La page « Abonnement » et « Factures de PILIQI » d'une société, et le PDF d'une facture ou d'un avoir, ne lisent que les lignes de cette société"],
  "La société lit ses commissions (liste ou total du mois).",
  "Ajouter ses commissions à ce que lit la page, filtrées par la société.")
e("C", "T3", "abonnements.md", 37,
  ["aucun écran d'un établissement ne montre l'abonnement, une facture de PILIQI ni le moyen de paiement"],
  "La commission est un prix de l'abonnement : elle ne se montre dans aucun écran d'un établissement, la bulle restant sur la carte de l'espace de la société.",
  "Vérifier à l'écriture (voir aussi `ecrans.md:96`).")
e("C", "T3", "charges-et-tva.md", 21,
  ["La pièce d'une charge née d'une facture de PILIQI, qui nomme chaque établissement compté"],
  "Si la facture des commissions nomme les établissements des paiements, la même règle vaut.",
  "Dire si la facture des commissions nomme les établissements (territoire de TVA : point ouvert 2).")
e("C", "T3", "facture-electronique.md", 50,
  ["c'est le cas de chaque facture de PILIQI, que seuls voient et importent le propriétaire et l'administrateur qui a accès à tous les établissements"],
  "La facture des commissions arrive par le même chemin.",
  "Rien, sauf le type proposé (voir `abonnements.md:54`).")
e("C", "T3", "societe-et-etablissements.md", 93,
  ["les lignes de la société d'une facture de PILIQI prennent le territoire du siège en vigueur le dernier jour de la période facturée"],
  "Selon le point ouvert 2, la ligne des commissions prend le territoire du siège ou celui de l'établissement du paiement.",
  "Vérifier à l'écriture.")
e("C", "T3", "vitesse-et-tables-de-totaux.md", 89,
  ["Abonnements (décision de Claude ; voir « Abonnements ») : aucune table de totaux"],
  "La facture des commissions compte les paiements du mois d'une société.",
  "Rien si elle les lit sur l'index (societe_id, date) de la table des commissions ; sinon une table de totaux à ajouter.")

# ---------------------------------------------------------------- T4 : espace de l'editeur
e("A", "T4", "administration-de-l-editeur.md", 46,
  ["Hors d'une ouverture, rien de l'activité d'une société ne se lit, hors ses factures et avoirs de PILIQI",
   "jamais un montant, un nombre de documents, un client ni un produit"],
  "L'écran des commissions montre, par société, des montants et un nombre de paiements (donc de factures payées par lien).",
  "Ajouter l'exception : les commissions de chaque société (date, montant, identifiant du paiement, jamais le client ni la facture), et leurs totaux.")
e("A", "T4", "administration-de-l-editeur.md", 69,
  ["aucun nombre ne se montre ni ne se garde par société"],
  "L'écran des commissions et ses totaux sont par société.",
  "Ranger l'écran des commissions hors des statistiques, ou écrire l'exception.")
e("A", "T4", "administration-de-l-editeur.md", 73,
  ["l'argent d'une vente allant toujours au compte de la société, jamais à celui de l'éditeur ; le même compte reçoit les paiements des abonnements à PILIQI, seul argent qui y entre"],
  "Avec la retenue, les commissions entrent aussi au compte de plateforme.",
  "Ajouter les commissions à ce qui y entre ; dire si son tableau de bord sert à les lire (« jamais à lire ses paiements » reste pour les paiements des sociétés).")
e("A", "T4", "administration-de-l-editeur.md", 97,
  ["c'est la seule donnée de l'activité d'une société que l'éditeur lit hors d'une ouverture"],
  "Les commissions deviennent une deuxième donnée de l'activité d'une société lue hors d'une ouverture.",
  "Écrire l'écran des commissions (qui le lit, colonnes, totaux par société, par mois et en tout) et changer « la seule ».")
e("A", "T4", "vitesse-et-tables-de-totaux.md", 96,
  ["Espace de l'éditeur (décision de Claude ; voir « Administration de l'éditeur ») : aucune table de totaux"],
  "Les totaux de l'écran des commissions (par société, par mois, en tout) ne peuvent pas se compter sur toutes les lignes à chaque lecture.",
  "Ajouter l'index ou la table de totaux des commissions et son contrôle de chaque nuit.")
e("B", "T4", "administration-de-l-editeur.md", 18,
  ["statistiques, journaux système"],
  "Citation de l'étape 13 de la feuille de route.",
  "Y ajouter l'écran des commissions, en même temps que `feuille-de-route.md:28`.")
e("B", "T4", "tables-de-la-base.md", 146,
  ["les lectures de l'espace de l'éditeur hors d'une ouverture (recherche d'une société, sa fiche, statistiques)"],
  "Fonctions de la base des lectures de l'éditeur.",
  "Ajouter la lecture des commissions.")
e("B", "T4", "isolation-et-lectures.md", 81,
  ["Éditeur (examen exceptionnel d'un SIREN, recherche et fiche d'une société, procédures, ouvertures, file « À traiter », journaux, statistiques"],
  "Liste des lectures de l'éditeur.",
  "Ajouter l'écran des commissions.")
e("C", "T4", "administration-de-l-editeur.md", 30,
  ["avoir de PILIQI"],
  "Rendre une commission (avoir ou remboursement du frais) serait un geste de l'éditeur sur l'argent.",
  "Dire s'il est un geste à deux, comme l'avoir de PILIQI (point ouvert 7).")
e("C", "T4", "tables-de-la-base.md", 31,
  ["- Éditeur : table de l'espace de l'éditeur, sans société en propre"],
  "La table des commissions est-elle de la société (lue par l'éditeur par exception) ou de l'éditeur ?",
  "Selon le point ouvert 11.")
e("C", "T4", "vitesse-et-tables-de-totaux.md", 18,
  ["Chaque table de totaux est une table d'établissement (`BelongsToEtablissement`, clés composées), sauf"],
  "Une table de totaux des commissions, si elle est retenue, serait de la société ou de l'éditeur.",
  "L'ajouter aux exceptions si elle naît.")
e("C", "T4", "isolation-et-lectures.md", 78,
  ["Paiement en ligne (page publique d'un lien, notifications d'un prestataire"],
  "Liste des lectures du paiement en ligne.",
  "Ajouter une lecture seulement si les événements `application_fee.*` sont retenus.")
e("C", "T4", "isolation-et-lectures.md", 91,
  ["identifiant d'un compte Stripe encore connecté à PILIQI)"],
  "L'étude W28 propose une unicité de la table des commissions sur l'identifiant du paiement Stripe : dans tout le logiciel, ce serait une nouvelle unicité voulue.",
  "Rien si l'unicité est (societe_id, identifiant) ; sinon l'ajouter ici et à `CLAUDE.md:9` (point ouvert 11).")
e("C", "T4", "CLAUDE.md", 9,
  ["identifiant d'un compte Stripe encore connecté à PILIQI"],
  "Même liste fermée que `isolation-et-lectures.md:91`.",
  "Selon le point ouvert 11.")

# ---------------------------------------------------------------- T5 : le cabinet gratuit
e("A", "T5", "abonnements-formules.md", 27,
  ["Un cabinet d'expertise comptable a son abonnement à part, qui suit sa page dédiée : le forfait, les fonctions, le plafond et les options de ce fichier ne valent que pour une société « Entreprise » ; un cabinet n'a jamais « Votre comptable » ; ce que paie un cabinet et comment son abonnement se compte s'écrivent avec cette page, aux prix que décide l'éditeur"],
  "L'éditeur fixe l'abonnement du cabinet : gratuit pour toujours, s'il a invité au moins un client, société abonnée qui paie « Votre comptable » (15 € HT).",
  "Écrire la gratuité, sa condition, ce que le cabinet a (tout ce qui lui sert, paiement par lien compris, la commission restant due), ce qui arrive sans la condition (points ouverts 3, 4, 5) ; garder « un cabinet n'a jamais « Votre comptable » ».")
e("A", "T5", "abonnements-formules.md", 31,
  ["tant que la page dédiée de l'abonnement d'un cabinet d'expertise comptable ne fixe pas ce qu'il prend, ni cette garde, ni les menus, ni une règle qui dit « avec » ou « sans » une fonction ne refusent ni ne cachent à un cabinet ce qui lui sert"],
  "La page dédiée est fixée.",
  "Dire ce que la garde commune lit pour un cabinet (gratuit : tout ce qui lui sert ; condition perdue : point ouvert 3).")
e("A", "T5", "abonnements.md", 15,
  ["un cabinet d'expertise comptable suivant sa page dédiée (voir « Abonnements · forfait et fonctions », « Un cabinet d'expertise comptable a son abonnement à part », abonnements-formules.md)",
   "Le prestataire d'encaissement de l'éditeur est Stripe, sur son propre compte Stripe, celui de la plateforme"],
  "Le cabinet ne suit plus une page à venir ; le compte de plateforme reçoit aussi les commissions.",
  "Remplacer par la gratuité ; ajouter les commissions à ce que l'éditeur encaisse.")
e("A", "T5", "abonnements.md", 20,
  ["un cabinet d'expertise comptable suivant sa page dédiée (voir « Abonnements · forfait et fonctions », « Un cabinet d'expertise comptable a son abonnement à part »)"],
  "Étape 12 : ce qui se facture.",
  "Dire qu'un cabinet gratuit n'est pas facturé, hors ses commissions.")
e("A", "T5", "abonnements.md", 28,
  ["un cabinet d'expertise comptable suit sa page dédiée"],
  "Jours comptés : un cabinet gratuit n'a pas de jour compté.",
  "Remplacer ; dire ce qui se compte pour un cabinet qui perd sa condition (point ouvert 3).")
e("A", "T5", "abonnements.md", 32,
  ["Chaque société paie son propre abonnement : un cabinet le sien, selon sa page dédiée"],
  "Le cabinet ne paie plus d'abonnement, seulement ses commissions.",
  "Réécrire pour le cabinet ; garder « un client invité par lui, ou venu par la déclaration de son expert-comptable, paie le sien » et « aucune facture ne parle d'une autre société » (la facture du cabinet ne nomme pas le client qui remplit sa condition).")
e("A", "T5", "abonnements.md", 33,
  ["(celui d'un cabinet d'expertise comptable suivant sa page dédiée)"],
  "Écran « Votre abonnement commence » d'un cabinet.",
  "Dire ce qu'il montre à un cabinet nouveau, qui n'a encore invité personne (point ouvert 4).")
e("A", "T5", "abonnements.md", 38,
  ["le cabinet lié et l'expert-comptable déclaré ne voient rien de l'abonnement de leur client",
   "le cabinet a son propre abonnement, dans son espace, selon sa page dédiée."],
  "La gratuité dépend de l'abonnement d'un client : le cabinet en apprend au moins que sa condition est remplie ou non ; avec un seul client invité, il sait lequel.",
  "Dire ce que le cabinet voit de sa condition (jamais un montant ni l'état de paiement d'un client) ; remplacer « selon sa page dédiée ».")
e("A", "T5", "abonnements.md", 92,
  ["d'un cabinet d'expertise comptable, elle ne lit que ce que dira sa page dédiée, jamais une table d'un lien ni rien d'un client"],
  "Établir la condition demande de lire les invitations ou les liens du cabinet et l'état des sociétés clientes.",
  "Écrire cette lecture, limitée (existence d'au moins un client qui remplit la condition), et retirer « jamais une table d'un lien ni rien d'un client » ou la borner.")
e("A", "T5", "cabinets.md", 97,
  ["L'abonnement d'un cabinet suit sa page dédiée (voir « Abonnements · forfait et fonctions », « Un cabinet d'expertise comptable a son abonnement à part ») ; chaque client, invité ou venu par la déclaration de son expert-comptable, paie le sien"],
  "Le cabinet est gratuit sous condition.",
  "Remplacer la première proposition ; garder le reste (chaque client paie le sien, lien et déclaration avec « Votre comptable »).")
e("A", "T5", "cabinets.md", 100,
  ["espèces, carte, chèque, virement, prélèvement et, selon son abonnement, paiement en ligne"],
  "Le paiement en ligne n'est plus « selon son abonnement » : il est au forfait, avec sa commission. W29 a vérifié et laissé cette ligne.",
  "Écrire « paiement en ligne » sans condition d'abonnement (commission due).")
e("A", "T5", "cabinets.md", 101,
  ["notes de frais et indemnités kilométriques selon son abonnement",
   "paiement en ligne selon son abonnement"],
  "« Laisser tout gratuit » : ce qui était « selon son abonnement » est tout ce qui sert à un cabinet.",
  "Retirer « selon son abonnement » des deux endroits, ou dire ce que la gratuité comprend (point ouvert 4).")
e("A", "T5", "charges-et-tva.md", 12,
  ["un cabinet d'expertise comptable suivant sa page dédiée"],
  "Le cabinet gratuit a « Charges » (tout ce qui lui sert).",
  "Remplacer par la gratuité.")
e("A", "T5", "societe-et-etablissements.md", 54,
  ["celui d'un cabinet d'expertise comptable suit sa page dédiée"],
  "Même raison.",
  "Remplacer par la gratuité, ou un renvoi.")
e("A", "T5", "place-des-documents.md", 25,
  ["tant que son abonnement ne fixe pas sa place comprise, aucun de ses envois ne se refuse faute de place et aucune alerte ne part"],
  "L'abonnement du cabinet est fixé, mais la décision ne dit rien de sa place.",
  "Dire la place d'un cabinet gratuit (sans limite, ou 1 Go et « Stockage » : point ouvert 9).")
e("A", "T5", "feuille-de-route.md", 27,
  ["chaque société payant son propre abonnement, un cabinet d'expertise comptable selon sa page dédiée"],
  "Étape 12.",
  "Remplacer par la gratuité du cabinet et ajouter la facture des commissions.")
e("B", "T5", "cabinets.md", 30,
  ["inviter ses clients, composer l'équipe de chaque dossier"],
  "Inviter un client devient la condition de la gratuité.",
  "Dire, à l'étape « inviter ses clients », ce qu'elle ouvre (sans nommer un client).")
e("B", "T5", "cabinets.md", 35,
  ["(voir « Abonnements · forfait et fonctions », « Un cabinet d'expertise comptable a son abonnement à part »)"],
  "Renvoi vers une règle qui change de titre et de sens ; « cabinet actif » : la perte de la condition le rend-elle inactif ?",
  "Mettre à jour le renvoi ; dire si un cabinet sans condition reste actif (point ouvert 3).")
e("B", "T5", "isolation-cabinets.md", 33,
  ["lu dans `fonctions_societe` par le lien actif, jamais ses dates, ses prix, ses options, sa place des documents ni ses autres fonctions"],
  "La condition de la gratuité lit, pour chaque client invité, s'il est abonné et a « Votre comptable » : lecture nouvelle, du côté du cabinet.",
  "Écrire cette lecture (le seul fait qu'au moins un client remplit la condition, jamais lequel ni son état de paiement).")
e("B", "T5", "lois-a-relire.md", 203,
  ["honoraires exclusifs de toute rémunération indirecte d'un tiers"],
  "La gratuité du cabinet dépend de l'abonnement que paient les clients qu'il invite : avantage d'un tiers lié à ses clients (ordonnance n° 45-2138, art. 24 ; code de déontologie).",
  "Ajouter la règle de la gratuité aux « Règles » de W28-1 et la relire avec ces textes ; question écrite à l'Ordre proposée par `recherche.md`, § 5.4.")
e("C", "T5", "abonnements-formules.md", 28,
  ["une société invitée par son cabinet a « Votre comptable » cochée d'office sur la page de son invitation"],
  "Le client invité qui garde « Votre comptable » remplit la condition de son cabinet.",
  "Rien dans le texte ; ne rien dire au client de la gratuité de son cabinet (choix de Claude à confirmer).")
e("C", "T5", "abonnements.md", 34,
  ["celle d'un établissement d'un cabinet d'expertise comptable ne montrant que ce que dit sa page dédiée"],
  "Création d'un établissement d'un cabinet : prix montré. W29 a vérifié et laissé cette ligne.",
  "Dire qu'elle ne montre aucun prix pour un cabinet gratuit (un établissement de plus est-il gratuit aussi ? point ouvert 4).")
e("C", "T5", "cabinets.md", 31,
  ["Un cabinet validé crée et travaille ses dossiers non liés avant sa vérification"],
  "Avant sa vérification, un cabinet ne peut inviter personne, donc pas remplir la condition ; ses clients hors de PILIQI (dossiers non liés) se gèrent déjà dans PILIQI.",
  "Dire ce qu'a un cabinet nouveau, ou sans client invité, avant de remplir la condition (point ouvert 4).")
e("C", "T5", "cabinets.md", 44,
  ["Il invite depuis le dossier du client, uniquement par son SIREN et l'adresse e-mail à laquelle part le lien"],
  "Quelle invitation compte : celle d'un SIREN libre acceptée, la demande de rattachement acceptée, la désignation par la société, la déclaration rattachée ?",
  "Définir « invité » (point ouvert 5).")
e("C", "T5", "cabinets.md", 52,
  ["Sans elle, la société est validée sans lien : l'invitation passe « En attente », sans expiration"],
  "Un client invité sans « Votre comptable » ne paie pas les 15 € HT : il ne remplit pas la condition.",
  "Le dire dans la définition de la condition (point ouvert 5).")
e("C", "T5", "cabinets.md", 99,
  ["aucun choix de son abonnement ne montre une fonction qui ne sert pas à un cabinet"],
  "Un cabinet gratuit a-t-il encore un « choix de son abonnement » ?",
  "Selon le point ouvert 4.")
e("C", "T5", "cabinets.md", 102,
  ["le choix de son abonnement ne lui montre jamais les devis, le stock et la fidélité"],
  "Même raison.",
  "Selon le point ouvert 4.")
e("C", "T5", "place-des-documents.md", 26,
  ["un cabinet d'expertise comptable au-delà de 1 Go dont chaque envoi est accepté"],
  "Test qui suit la l. 25.",
  "Le garder ou le changer selon la place décidée (point ouvert 9).")
e("C", "T5", "tableau-de-bord.md", 91,
  ["Dans un cabinet d'expertise comptable, les entrées de l'« À faire » de l'abonnement"],
  "Un cabinet gratuit n'a d'entrées d'abonnement que pour ses commissions et sa condition.",
  "Dire ses entrées (condition perdue, facture des commissions due).")
e("C", "T5", "ecrans.md", 100,
  ["sans les pages de gestion du propriétaire (nouveau dossier ou client, comptes des membres, journal d'audit du cabinet, abonnement, données personnelles, assistance)"],
  "La page « Abonnement » du cabinet change de contenu.",
  "Rien dans le texte ; la page se dessine (image à faire accepter).")
e("C", "T5", "ecrans.md", 102,
  ["« Données personnelles », « Abonnement » ni « Assistance de PILIQI », qui ne sont que dans l'espace du cabinet"],
  "Même page.",
  "Dire ce qu'elle montre : gratuit, condition remplie ou non, commissions et factures de PILIQI.")
e("C", "T5", "CLAUDE.md", 48,
  ["Cabinets d'expertise comptable et expert-comptable déclaré, ce que voit un cabinet (seules les fonctions qui lui servent, jamais de caisse)"],
  "Sommaire du thème.",
  "Y ajouter la gratuité si `cabinets.md` la tient.")

# ---------------------------------------------------------------- T6 : donnees personnelles, journaux, ecrans, demonstration
e("A", "T6", "donnees-personnelles.md", 39,
  ["le compte Stripe de plateforme de l'éditeur ne sert qu'à connecter le compte de la société et à y agir pour elle"],
  "Avec la retenue, il reçoit aussi les commissions.",
  "Ajouter les commissions ; dire que la ligne de commission ne garde aucune donnée du payeur (ni nom, ni carte, ni client).")
e("A", "T6", "demonstration.md", 40,
  ["une société avec des fonctions dont le forfait et les fonctions dépassent 79 € HT, sa facture de PILIQI avec la ligne du plafond"],
  "La ligne du plafond n'existe plus qu'avec les huit fonctions ; la démonstration doit montrer la bulle de la commission et le cabinet gratuit.",
  "Une société avec les huit fonctions pour la ligne du plafond ; ajouter la bulle, une facture avec des commissions et un cabinet gratuit.")
e("B", "T6", "donnees-personnelles.md", 50,
  ["il n'efface jamais les factures et avoirs de PILIQI, leurs paiements, leurs relances, l'abonnement, ses suspensions ni les références d'un moyen de paiement"],
  "« Effacer maintenant » garde les pièces de l'éditeur.",
  "Ajouter les commissions.")
e("C", "T6", "emails-audit-fichiers.md", 46,
  ["Une notification de Stripe s'y garde réduite (type, références, montant, état, dates)"],
  "Le montant du frais de plateforme fait partie de ce que garde la notification réduite.",
  "Vérifier que « montant » couvre la commission.")
e("C", "T6", "emails-audit-fichiers.md", 47,
  ["Une notification du prestataire d'encaissement de l'éditeur s'y garde de même, réduite, dans le journal de la société qu'elle concerne"],
  "Un événement `application_fee.*`, s'il est retenu, se garde de même.",
  "Selon le point ouvert 2.")
e("C", "T6", "ecrans.md", 96,
  ["« Paiement en ligne » du panneau d'un établissement se montre au propriétaire et au responsable"],
  "La commission ne se montre pas dans un établissement (`abonnements.md:37`).",
  "Vérifier que la page n'y montre ni prix ni bulle.")
e("C", "T6", "tableau-de-bord.md", 59,
  ["moyen de paiement à ajouter avant le 15, carte qui expire, mandat révoqué ou caduc, facture de PILIQI en retard"],
  "Entrées de l'abonnement : une facture des commissions en retard y entre ; un cabinet gratuit sans moyen de paiement n'a pas « moyen de paiement à ajouter ».",
  "Selon les points ouverts 2 et 3.")

# ---------------------------------------------------------------- T7 : sommaires, feuille de route, plan, outillage, lois
e("A", "T7", "CLAUDE.md", 68,
  ["le forfait et les neuf fonctions, leurs liens et leur plafond, cabinet à part"],
  "Huit fonctions ; le cabinet n'a plus un abonnement « à part ».",
  "« huit fonctions » ; « cabinet gratuit » ; la commission si ce fichier la tient. Ce tableau du sommaire suit le fichier de règles.")
e("A", "T7", "feuille-de-route.md", 26,
  ["PILIQI ne touchant jamais l'argent (`integrations-et-paiement-en-ligne.md`), avec la fonction « Paiement par lien » (`abonnements-formules.md`)"],
  "Étape 11 : les deux propositions tombent.",
  "Dans le forfait, avec la commission de 0,20 € HT par paiement prise par Stripe Connect pour l'éditeur.")
e("A", "T7", "lois-a-relire.md", 173,
  ["PILIQI reste hors des services de paiement seulement si l'argent va directement au compte de la société chez son prestataire"],
  "Avec un frais de plateforme, une part va à l'éditeur.",
  "Relire S282 avec la retenue (CMF, L. 314-1 et L. 521-2 ; directive (UE) 2015/2366, art. 3, b et j) ; `recherche.md`, § 4.")
e("B", "T7", "CLAUDE.md", 67,
  ["factures de PILIQI et leur TVA"],
  "Sommaire de `abonnements.md`.",
  "Y ajouter la facture et la TVA de la commission si ce fichier les tient.")
e("B", "T7", "CLAUDE.md", 84,
  ["Paiement d'une facture par un lien Stripe : compte Stripe de la société connecté par Stripe Connect, compte de plateforme de l'éditeur, lien, passage, notifications, contestations, remboursements signalés, versements"],
  "Sommaire de `integrations-et-paiement-en-ligne.md`.",
  "Y ajouter « commission de PILIQI ».")
e("B", "T7", "CLAUDE.md", 88,
  ["statistiques, journaux du système, sécurité de son espace, maintenances"],
  "Sommaire de `administration-de-l-editeur.md`.",
  "Y ajouter l'écran des commissions.")
e("B", "T7", "feuille-de-route.md", 28,
  ["statistiques, journaux système"],
  "Étape 13.",
  "Y ajouter l'écran des commissions (avec `administration-de-l-editeur.md:18`).")
e("B", "T7", "nouveau-piliqi.md", 31,
  ["réécrit L82 (compte Stripe de la société, Stripe seul) et L83 (forfait, fonctions et plafond, options, factures comptées, place des documents déposés, paiement à l'année)"],
  "Relevé des lots.",
  "L82 gagne la commission ; L83 perd « Paiement par lien » ; un lot pour la facture des commissions, l'écran de l'éditeur et la gratuité du cabinet.")
e("B", "T7", "outillage.md", 28,
  ["Stripe (paiement d'une facture par un lien, par Stripe Connect, voir « Intégrations et paiement en ligne »"],
  "Stripe Connect sert désormais aussi à prélever la commission de l'éditeur.",
  "Le dire, avec ce que l'éditeur accepte de Stripe pour cela (frais de plateforme).")
e("B", "T7", "lois-a-relire.md", 176,
  ["**S257** · Conditions de Stripe Connect"],
  "Les conditions de Stripe Connect sur les frais de plateforme (qui les fixe, qui en répond, remboursement) sont à relire.",
  "Ajouter ces clauses à S257.")
e("B", "T7", "lois-a-relire.md", 183,
  ["contrat d'abonnement, prix, fin, paiement et conservation"],
  "La commission est un prix du contrat.",
  "Ajouter la commission et la gratuité du cabinet aux règles relues.")
e("C", "T7", "CLAUDE.md", 37,
  ["lectures de chaque module (ventes, cabinet, stock, comptabilité, paiement en ligne, abonnements, graphiques, espace de l'éditeur)"],
  "Les modules nommés couvrent déjà la commission.",
  "Rien, sauf si une table de totaux des commissions naît.")
e("C", "T7", "lois-a-relire.md", 182,
  ["chaque mention des factures de PILIQI, une par une"],
  "La facture des commissions est une facture de PILIQI.",
  "Rien, si elle l'est ; y ajouter la mention d'une facture déjà acquittée si la retenue la règle.")
e("C", "T7", "nouveau-piliqi.md", 37,
  ["le forfait, les fonctions et leurs prix"],
  "Le site public montre la bulle de la commission.",
  "Y ajouter la commission.")

# ---------------------------------------------------------------- ajouts apres controle de couverture
e("B", "T6", "emails-audit-fichiers.md", 49,
  ["S'inscrivent aussi au journal d'audit de la société chaque geste de l'abonnement (moyen de paiement ajouté, changé ou retiré, facture due réglée, fonctions, options, nombre de factures ou paiement changés"],
  "Le journal d'audit de la société doit garder la gratuité du cabinet acquise ou perdue (un changement sans geste de la société) et, s'il y en a, le remboursement d'une commission ; « fonctions » ne compte plus « Paiement par lien ».",
  "Ajouter l'entrée « gratuité du cabinet acquise » ou « perdue », sans nommer le client qui la remplit, et, selon le point ouvert 7, le remboursement ou l'avoir d'une commission.")
e("B", "T4", "administration-de-l-editeur.md", 91,
  ["ne lisent que les codes saisis, les pièces, les procédures, les gestes et les alertes"],
  "Liste fermée de ce que lisent la file « À traiter », le tableau de bord et les alertes de l'éditeur : les commissions n'y sont pas.",
  "Dire si le tableau de bord ou une alerte de l'éditeur lit les commissions (total du mois, commission non retenue), sinon laisser l'écran des commissions hors de cette liste.")
e("C", "T4", "administration-de-l-editeur.md", 39,
  ["« Impayé »"],
  "Un acte de l'éditeur sur les commissions d'une société (avoir, remboursement du frais, relance d'un impayé de commissions d'un cabinet gratuit) s'inscrit à son journal d'audit avec une catégorie de motif.",
  "Rien si les catégories existantes suffisent (« Erreur à corriger », « À la demande de votre société », « Impayé ») ; selon les points ouverts 3 et 7.")
e("C", "T7", "CLAUDE.md", 86,
  ["cabinet, tests"],
  "Sommaire de `place-des-documents.md` : la place d'un cabinet gratuit y sera dite.",
  "Rien si le mot « cabinet » couvre la règle nouvelle (point ouvert 9).")
e("C", "T2", "integrations-et-paiement-en-ligne.md", 39,
  ["fixe le montant au restant dû de ce moment et crée chez le prestataire une page valable une heure"],
  "C'est à ce passage que la session de paiement porterait la commission (`application_fee_amount`, voir la l. 24) ; le montant payé par le client reste le restant dû.",
  "Rien dans le texte si la l. 24 dit la commission ; sinon y dire que la page créée porte la commission de PILIQI.")
e("C", "T2", "integrations-et-paiement-en-ligne.md", 52,
  ["une notification se garde seulement, sans rien enregistrer"],
  "Un paiement qui arrive dans un établissement fermé ou après les clôtures finales : Stripe aurait déjà retenu la commission, alors que PILIQI n'enregistre rien.",
  "Dire si la commission de ce paiement s'écrit quand même dans la table des commissions (elle a été prise) ou se rend (points ouverts 2 et 7).")
e("C", "T2", "integrations-et-paiement-en-ligne.md", 68,
  ["un versement du compte de la société, avec ses paiements établissement par établissement"],
  "Le versement montre, par paiement, la commission de PILIQI à côté des frais de Stripe.",
  "Vérifier que la commission s'y lit par paiement, aux mêmes personnes, sans nommer de client.")
e("C", "T5", "abonnements.md", 23,
  ["Chaque société a un abonnement, une seule ligne en cours, de sa validation à sa résiliation ou à sa révocation"],
  "Un cabinet gratuit garde-t-il une ligne d'abonnement (à 0 €) qui porte sa condition, ses commissions et sa résiliation ?",
  "Rien si la gratuité est un état de la ligne d'abonnement ; à dire avec les points ouverts 3 et 4.")
e("B", "T3", "abonnements.md", 52,
  ["sa TVA est exigible à l'encaissement, et chaque paiement fait transmettre, par sa plateforme, le statut « Encaissée » de la facture, à sa date"],
  "Avec la retenue par Stripe, l'éditeur encaisse la commission à chaque paiement, avant toute facture : la TVA d'une prestation de services devient exigible à chaque retenue, et le statut « Encaissée » vise une facture qui n'existe pas encore.",
  "Dire l'exigibilité et le statut d'encaissement des commissions retenues (facture du mois portant des sommes déjà encaissées, ou facture à chaque paiement) : point ouvert 2.")
e("C", "T3", "abonnements.md", 50,
  ["une erreur se corrige par un avoir de PILIQI"],
  "Rendre une commission facturée passe par un avoir de PILIQI.",
  "Rien, selon le point ouvert 7.")
e("C", "T3", "abonnements.md", 60,
  ["vaut notification préalable du prélèvement"],
  "Une facture de commissions déjà retenues par Stripe n'annonce aucun prélèvement.",
  "Dire ce que porte cette facture à la place (sommes déjà retenues, dates) selon le point ouvert 2.")
e("C", "T3", "abonnements.md", 61,
  ["Le paiement s'enregistre à la notification signée de sa réussite, à la date où les fonds sont à la disposition de l'éditeur"],
  "Pour une commission retenue, la date de disposition des fonds est celle du frais de plateforme chez Stripe ; une contestation du paiement du client ne rend pas le frais d'elle-même.",
  "Selon les points ouverts 2 et 7.")
e("C", "T5", "abonnements.md", 63,
  ["Un mandat révoqué ou caduc, une carte expirée laissent la société sans moyen de paiement, ce que disent le bandeau, l'« À faire » et un e-mail"],
  "Un cabinet gratuit dont les commissions sont retenues par Stripe n'a pas besoin de moyen de paiement : le bandeau ne doit pas le lui réclamer.",
  "Dire quand un cabinet gratuit doit avoir un moyen de paiement (points ouverts 2 et 3).")
e("C", "T3", "abonnements.md", 68,
  ["Une facture non payée à son échéance est en retard"],
  "Une facture de commissions non retenues peut rester due, même chez un cabinet gratuit.",
  "Dire si l'impayé de commissions suit la même relance et la même suspension (point ouvert 3).")
e("C", "T4", "abonnements.md", 85,
  ["l'avoir de PILIQI, la suspension par l'éditeur, la mise en demeure qui la précède et sa levée se font dans son espace par deux opérateurs"],
  "Rendre une commission (avoir ou remboursement du frais de plateforme) serait un geste de l'éditeur sur l'argent.",
  "Dire s'il se fait à deux opérateurs, comme l'avoir de PILIQI (point ouvert 7).")

# ---------------------------------------------------------------- D : verifiees, laissees
D = collections.OrderedDict()
def d(f, n, motif):
    D[(f, n)] = motif

d("abonnements-formules.md", 13, "titre du fichier.")
d("abonnements-formules.md", 21, "« Devis en ligne » : inchangé.")
d("abonnements-formules.md", 23, "« Comptabilité » : inchangé.")
d("abonnements-formules.md", 24, "« Chiffres clés » et « Trésorerie », ce qui reste dans le forfait : inchangé.")
d("abonnements-formules.md", 25, "« Lien ouvert le … » d'un devis : sans rapport.")
d("abonnements-formules.md", 29, "suspension et résiliation sans retrait de fonction : inchangé.")
d("abonnements-formules.md", 32, "liens entre les fonctions : aucun ne cite « Paiement par lien ».")
d("abonnements-formules.md", 33, "factures en plus à 0,20 € HT chacune : inchangé ; même montant que la commission, à distinguer dans les écrans (point ouvert 16).")
d("abonnements-formules.md", 34, "devis au-delà de 500 factures : inchangé.")
d("abonnements-formules.md", 36, "établissements du forfait : inchangé.")
d("abonnements-formules.md", 37, "comptes du forfait : inchangé (W29 l'a vérifiée et laissée aussi).")
d("abonnements-formules.md", 39, "factures comptées : les factures de PILIQI, donc celle des commissions, n'y comptent pas ; inchangé.")
d("abonnements-formules.md", 45, "fin du lien au retrait de « Votre comptable » : inchangé (la condition du cabinet suit, voir T5).")
d("abonnements-formules.md", 46, "reprise de « Votre comptable » : inchangé.")
d("abonnements-formules.md", 51, "année payée et comptes ou établissements en plus : inchangé.")
d("abonnements-formules.md", 56, "« Stockage » : inchangé.")
d("abonnements-formules.md", 57, "ce qui ne sert pas à une société : aucune règle ne grise le paiement par lien.")
d("abonnements.md", 19, "accord de l'éditeur sur le prestataire d'encaissement (Stripe) : inchangé.")
d("abonnements.md", 29, "mois facturé : inchangé.")
d("abonnements.md", 30, "jours du mois et plafond : inchangé.")
d("abonnements.md", 31, "suspension sans faute : inchangé.")
d("abonnements.md", 36, "lecture de l'abonnement par l'administrateur : inchangé.")
d("abonnements.md", 41, "titre « Factures de PILIQI ».")
d("abonnements.md", 42, "l'éditeur émet les factures de PILIQI en son nom : vaut pour la facture des commissions.")
d("abonnements.md", 46, "arrondi d'une ligne : inchangé.")
d("abonnements.md", 64, "renvois des gestes de l'abonnement : inchangé.")
d("abonnements.md", 74, "résiliation : inchangé.")
d("abonnements.md", 81, "réactivation : inchangé.")
d("abonnements.md", 97, "renvoi vers `abonnements-formules.md` : inchangé.")
d("integrations-et-paiement-en-ligne.md", 10, "titre du fichier.")
d("integrations-et-paiement-en-ligne.md", 17, "moyens de paiement : inchangé.")
d("integrations-et-paiement-en-ligne.md", 19, "Stripe.js : inchangé.")
d("integrations-et-paiement-en-ligne.md", 23, "compte Stripe de la société et unicité de son identifiant : inchangé.")
d("integrations-et-paiement-en-ligne.md", 25, "nom légal lu à la connexion : inchangé.")
d("integrations-et-paiement-en-ligne.md", 26, "ce que PILIQI garde d'un compte connecté : inchangé.")
d("integrations-et-paiement-en-ligne.md", 27, "états du compte : inchangé.")
d("integrations-et-paiement-en-ligne.md", 28, "coupure et quinze mois : inchangé.")
d("integrations-et-paiement-en-ligne.md", 29, "paiement enregistré dans l'établissement : inchangé.")
d("integrations-et-paiement-en-ligne.md", 32, "titre « Le lien de paiement ».")
d("integrations-et-paiement-en-ligne.md", 33, "conditions d'un lien : aucune fonction n'y est nommée ; inchangé.")
d("integrations-et-paiement-en-ligne.md", 37, "page du lien : le client ne voit jamais la commission ; inchangé.")
d("integrations-et-paiement-en-ligne.md", 40, "carte seule : inchangé.")
d("integrations-et-paiement-en-ligne.md", 41, "enregistrement du paiement : inchangé.")
d("integrations-et-paiement-en-ligne.md", 43, "trop-perçu : la commission est fixe par paiement ; inchangé.")
d("integrations-et-paiement-en-ligne.md", 46, "« Contre-passer » : inchangé.")
d("integrations-et-paiement-en-ligne.md", 49, "le lien ne propose que le restant dû, « ni frais de paiement » : la commission ne s'ajoute jamais au client (CMF, L. 112-12) ; inchangé.")
d("integrations-et-paiement-en-ligne.md", 51, "société suspendue : aucun paiement, donc aucune commission ; inchangé.")
d("integrations-et-paiement-en-ligne.md", 54, "cabinet lié et expert-comptable déclaré : ils lisent le versement affecté, commission comprise ; inchangé.")
d("integrations-et-paiement-en-ligne.md", 61, "page publique d'un lien : inchangé.")
d("integrations-et-paiement-en-ligne.md", 65, "procédure d'une violation : inchangé.")
d("integrations-et-paiement-en-ligne.md", 66, "versements à affecter « sans le client ni la facture » : inchangé, et même règle pour la table des commissions.")
d("integrations-et-paiement-en-ligne.md", 67, "page « Intégrations » : inchangé.")
d("integrations-et-paiement-en-ligne.md", 69, "connexion au retour de Stripe : inchangé.")
d("paiements-et-avoirs.md", 20, "paiement en ligne au-delà du restant dû : inchangé.")
d("paiements-et-avoirs.md", 32, "titre « Paiement en ligne (étape 11) ».")
d("paiements-et-avoirs.md", 35, "contestation : le sort de la commission se dit dans `integrations-et-paiement-en-ligne.md:45`.")
d("paiements-et-avoirs.md", 55, "contre-passation d'un paiement en ligne : inchangé.")
d("paiements-et-avoirs.md", 61, "PILIQI ne rembourse rien lui-même : inchangé.")
d("administration-de-l-editeur.md", 32, "forfait propre d'une société : inchangé.")
d("administration-de-l-editeur.md", 58, "suspension par l'éditeur : inchangé.")
d("administration-de-l-editeur.md", 98, "liste des sociétés à prévenir d'une violation : inchangé.")
d("cabinets.md", 15, "« Votre comptable » du client : c'est précisément ce que paie le client qui remplit la condition ; inchangé.")
d("cabinets.md", 26, "fiche client tapée pour un client qui n'est pas sur PILIQI : existe déjà.")
d("cabinets.md", 46, "invitation « En attente » : inchangé (voir `cabinets.md:52`).")
d("cabinets.md", 48, "page de l'invitation : le client choisit ses fonctions ; inchangé.")
d("cabinets.md", 54, "demande de rattachement sans « Votre comptable » : inchangé.")
d("cabinets.md", 55, "désignation d'un cabinet : inchangé.")
d("cabinets.md", 63, "partage de la banque : sans rapport.")
d("cabinets.md", 66, "auteur « votre comptable » : sans rapport.")
d("cabinets.md", 74, "déclaration de l'expert-comptable : inchangé.")
d("cabinet-hors-des-etablissements.md", 40, "dossiers non liés : existent déjà.")
d("equipe-du-cabinet.md", 60, "dossier non lié créé sans lire les sociétés : existe déjà.")
d("equipe-du-cabinet.md", 61, "états d'un dossier : inchangé.")
d("equipe-du-cabinet.md", 67, "honoraires de la lettre de mission : sans rapport.")
d("equipe-du-cabinet.md", 69, "lettre signée hors de PILIQI par un client qui n'y est pas : existe déjà.")
d("missions-du-cabinet.md", 18, "paie et juridique d'un dossier non lié : existent déjà.")
d("methodes-du-cabinet.md", 21, "affectation dans un dossier non lié : sans rapport.")
d("production-comptable-du-cabinet.md", 16, "comptabilité d'un client non lié : existe déjà.")
d("production-comptable-du-cabinet.md", 23, "« Tenue par mon cabinet » : sans rapport.")
d("facture-electronique.md", 28, "réception d'autres plateformes pour les dossiers non liés : existe déjà.")
d("facture-electronique.md", 45, "« Importer en charge » : inchangé.")
d("facture-electronique.md", 124, "« Charges » : inchangé.")
d("isolation-cabinets.md", 83, "question du comptable dans un établissement : sans rapport.")
d("isolation-et-lectures.md", 96, "contrôle d'une unicité voulue : inchangé (voir `isolation-et-lectures.md:91`).")
d("isolation-et-lectures.md", 98, "liens secrets : inchangé.")
d("vitesse-et-tables-de-totaux.md", 83, "paiements en ligne dans `totaux_encaissements_jour` : la commission n'est pas un encaissement ; inchangé.")
d("vitesse-et-tables-de-totaux.md", 84, "`comptes_paiement_en_ligne` : inchangé.")
d("vitesse-et-tables-de-totaux.md", 85, "`paiements_en_ligne_a_verser` : inchangé.")
d("vitesse-et-tables-de-totaux.md", 86, "section « Paiement en ligne » d'une facture : inchangé.")
d("vitesse-et-tables-de-totaux.md", 87, "versements à affecter : inchangé.")
d("vitesse-et-tables-de-totaux.md", 88, "notification rangée puis traitée en tâche de fond : inchangé.")
d("vitesse-et-tables-de-totaux.md", 91, "établissements comptés et montant prévu : inchangé.")
d("vitesse-et-tables-de-totaux.md", 92, "`factures_editeur` : la facture des commissions y est une ligne de plus ; inchangé.")
d("vitesse-et-tables-de-totaux.md", 93, "notification du prestataire d'encaissement : inchangé.")
d("tables-de-la-base.md", 94, "corps d'une notification jamais gardé : inchangé.")
d("comptabilite.md", 12, "fonction « Comptabilité » : inchangé.")
d("comptabilite.md", 13, "export du cabinet : inchangé.")
d("comptabilite.md", 17, "« Tenue par mon cabinet » : inchangé.")
d("comptabilite.md", 43, "écriture d'un paiement `5118` : le paiement s'enregistre entier ; inchangé.")
d("comptabilite.md", 62, "remboursement par `5118` : inchangé.")
d("comptabilite.md", 67, "compte `5118` : inchangé.")
d("comptabilite-cloture-banque-et-tresorerie.md", 50, "« Trésorerie » : inchangé.")
d("charges-et-tva.md", 57, "charges renvoyées par le comptable : sans rapport.")
d("charges-et-tva.md", 80, "taxe de séjour au forfait : « forfait » dans un autre sens.")
d("charges-et-tva.md", 94, "fonction « Charges » : inchangé.")
d("conservation-et-effacements.md", 47, "notifications de Stripe gardées un an : inchangé.")
d("donnees-personnelles.md", 42, "avis d'une violation aux sociétés connectées : inchangé.")
d("emails-audit-fichiers.md", 16, "reçu après un paiement en ligne : inchangé.")
d("emails-audit-fichiers.md", 26, "PDF du reçu : inchangé.")
d("securite-du-code.md", 18, "adresses qui reçoivent les avis signés : inchangé.")
d("securite-du-code.md", 41, "pièces de l'éditeur chiffrées : la facture des commissions en est une ; inchangé.")
d("securite-du-code.md", 48, "témoin `Lax` : sans rapport.")
d("connexion-et-securite.md", 31, "témoin de session et retour de Stripe : sans rapport.")
d("connexion-et-securite.md", 43, "double authentification pour le compte Stripe : inchangé.")
d("connexion-et-securite.md", 44, "double authentification des gestes de l'abonnement : inchangé tant qu'un cabinet a une facture à régler.")
d("connexion-et-securite.md", 51, "alerte du compte Stripe : inchangé.")
d("comptes-et-equipe.md", 101, "gestes réservés de l'abonnement : inchangé tant qu'un cabinet a une facture à régler.")
d("demandes-repetees.md", 14, "jeton d'un paiement en ligne : inchangé.")
d("demandes-repetees.md", 31, "gestes du paiement en ligne : inchangé.")
d("demandes-repetees.md", 32, "jetons des gestes de l'abonnement : inchangé.")
d("ecrans.md", 41, "traceurs de Stripe : sans rapport.")
d("ecrans.md", 44, "traceurs de Stripe : sans rapport.")
d("ecrans.md", 55, "Stripe.js : sans rapport.")
d("ecrans.md", 56, "politique de contenu : sans rapport.")
d("ecrans.md", 58, "politique de contenu de la page du lien : sans rapport.")
d("ecrans.md", 66, "pages ouvertes par un lien : sans rapport.")
d("ecrans.md", 104, "« Questions de votre comptable » : sans rapport.")
d("tableau-de-bord.md", 58, "entrées du paiement par lien de l'« À faire » : inchangé.")
d("tableau-de-bord.md", 84, "fonction « Chiffres clés » : inchangé.")
d("place-des-documents.md", 8, "renvoi vers `abonnements-formules.md` : inchangé.")
d("place-des-documents.md", 12, "place comprise et « Stockage » : inchangé.")
d("place-des-documents.md", 14, "factures de PILIQI hors de la place : inchangé.")
d("place-des-documents.md", 20, "1 Go du forfait : inchangé.")
d("place-des-documents.md", 24, "retrait d'une fonction : inchangé.")
d("societe-et-etablissements.md", 55, "renvoi vers « Abonnements » : inchangé.")
d("societe-et-etablissements.md", 96, "établissement compris du forfait : inchangé.")
d("activites-et-limites.md", 36, "« Devis en ligne » : inchangé.")
d("nouveau-piliqi.md", 41, "fonctions écartées : seul le paiement par lien est retenu ; inchangé.")
d("outillage.md", 55, "« Commission européenne » : sans rapport.")
d("lois-a-relire.md", 29, "S014, articles du CIBS : inchangé.")
d("lois-a-relire.md", 47, "« commission de la copie privée » : sans rapport.")
d("lois-a-relire.md", 50, "« Remise de fidélité : dans le forfait » : sans rapport.")
d("achats-et-stock.md", 113, "commande au fournisseur : sans rapport.")
d("api-et-webhooks.md", 16, "API refusée : sans rapport.")
d("caisse-et-clotures.md", 44, "paiement en ligne hors des caisses : inchangé.")
d("caisse-et-clotures.md", 46, "après la clôture manuelle : sans rapport.")
d("caisse-et-clotures.md", 58, "encaissements par mode : inchangé.")
d("caisse-et-clotures.md", 119, "paiement noté hors de la caisse : sans rapport à W30 (W29 la touche).")
d("catalogue.md", 48, "« forfait » dans un autre sens : sans rapport.")
d("catalogue.md", 83, "« forfait » dans un autre sens : sans rapport.")
d("declaration-de-tva.md", 22, "sans rapport.")
d("declaration-de-tva.md", 32, "sans rapport.")
d("developpement.md", 57, "sans rapport.")
d("devis.md", 51, "sans rapport.")
d("devis.md", 73, "sans rapport.")
d("documents-de-vente.md", 116, "sans rapport.")
d("documents-de-vente.md", 135, "sans rapport.")
d("echanges-cabinet-client.md", 18, "« Votre comptable » côté échanges : inchangé.")
d("echanges-cabinet-client.md", 26, "« Votre comptable » côté échanges : inchangé.")
d("guichet-unique-oss.md", 34, "sans rapport.")
d("guichet-unique-oss.md", 90, "sans rapport.")
d("guichet-unique-oss.md", 103, "sans rapport.")
d("hebergement-chantiers-location.md", 36, "« forfait » dans un autre sens : sans rapport.")
d("livre-de-police-et-occasion.md", 69, "sans rapport.")
d("livre-de-police-et-occasion.md", 75, "sans rapport.")
d("prix-et-tva.md", 142, "sans rapport.")
d("prorata-et-credit-de-tva.md", 22, "sans rapport.")
d("prorata-et-credit-de-tva.md", 45, "sans rapport.")
d("regime-micro-et-reel.md", 12, "sans rapport.")
d("regime-micro-et-reel.md", 29, "sans rapport.")
d("tva-sur-la-marge.md", 22, "sans rapport.")
d("tva-sur-la-marge.md", 35, "sans rapport.")
d("production-comptable-du-cabinet.md", 30, "prélèvement des honoraires hors de PILIQI : inchangé ; le paiement des honoraires par un lien suit `cabinets.md:101`.")
d("connexion-et-securite.md", 52, "alerte au propriétaire quand le moyen de paiement change : inchangé.")
d("inscription-et-verification.md", 38, "invitation acceptée d'un cabinet vérifié pour un SIREN libre : inchangé ; elle sert à définir « invité » (point ouvert 5).")
d("integrations-et-paiement-en-ligne.md", 14, "titre « Décisions de l'éditeur ».")
d("integrations-et-paiement-en-ligne.md", 35, "un lien ouvert par facture, son secret : inchangé.")
d("integrations-et-paiement-en-ligne.md", 36, "durée et fermeture du lien : inchangé.")
d("integrations-et-paiement-en-ligne.md", 38, "titre « Le passage et la confirmation ».")
d("integrations-et-paiement-en-ligne.md", 44, "titre « Après le paiement ».")
d("integrations-et-paiement-en-ligne.md", 50, "e-mails aux comptes de la société : inchangé.")
d("integrations-et-paiement-en-ligne.md", 53, "« Couper le compte » pendant la suspension : inchangé.")
d("integrations-et-paiement-en-ligne.md", 55, "connecteurs et API refusés : inchangé.")
d("integrations-et-paiement-en-ligne.md", 57, "titre « Lectures permises hors portée ».")
d("integrations-et-paiement-en-ligne.md", 59, "phrase d'en-tête des lectures : inchangé.")
d("integrations-et-paiement-en-ligne.md", 63, "passage à la page du prestataire : inchangé.")
d("abonnements.md", 13, "titre du fichier.")
d("abonnements.md", 17, "titre « Décisions de l'éditeur ».")
d("abonnements.md", 22, "titre « Abonnement ».")
d("abonnements.md", 26, "titre « Jour compté ».")
d("abonnements.md", 27, "jour compté d'un établissement en plus : inchangé (établissements d'un cabinet gratuit : point ouvert 4).")
d("abonnements.md", 35, "titre « Qui voit quoi ».")
d("abonnements.md", 39, "« À faire » de l'abonnement : inchangé.")
d("abonnements.md", 47, "numéro des factures de PILIQI : la facture des commissions suit la même série ; inchangé.")
d("abonnements.md", 57, "titre « Paiement ».")
d("abonnements.md", 59, "PILIQI ne garde ni IBAN ni carte : inchangé.")
d("abonnements.md", 62, "après un rejet : inchangé.")
d("abonnements.md", 67, "titre « Impayé ».")
d("abonnements.md", 69, "pénalités et indemnité : inchangé.")
d("abonnements.md", 70, "levée de la suspension pour impayé : inchangé.")
d("abonnements.md", 71, "bandeau de la suspension pour impayé : inchangé.")
d("abonnements.md", 72, "résolution après trois mois : inchangé.")
d("abonnements.md", 73, "fin d'un abonnement par l'éditeur : inchangé.")
d("abonnements.md", 75, "e-mails de l'abonnement : inchangé.")
d("abonnements.md", 77, "titre « Résiliation, réactivation et prix ».")
d("abonnements.md", 78, "résiliation : inchangé.")
d("abonnements.md", 79, "rétractation et reconduction : inchangé.")
d("abonnements.md", 80, "réception après la résiliation : inchangé.")
d("abonnements.md", 83, "export et départ : inchangé.")
d("abonnements.md", 87, "titre « Lectures permises hors portée ».")
d("abonnements.md", 89, "phrase d'en-tête des lectures : inchangé.")
d("abonnements.md", 98, "place des documents : inchangé.")
d("abonnements-formules.md", 17, "titre « Décisions de l'éditeur ».")
d("abonnements-formules.md", 22, "« TVA en temps réel » : inchangé.")
d("abonnements-formules.md", 38, "comptes comptés : inchangé.")
d("abonnements-formules.md", 40, "compte des factures : inchangé.")
d("abonnements-formules.md", 41, "alertes du nombre de factures : inchangé.")
d("abonnements-formules.md", 43, "changer les fonctions et les options : les gestes ne changent pas ; « Paiement par lien » n'est plus un choix.")
d("abonnements-formules.md", 49, "passer à l'année : inchangé.")
d("abonnements-formules.md", 52, "rien remboursé à l'année : inchangé.")
d("comptes-et-equipe.md", 99, "connexion du compte Stripe au propriétaire : inchangé ; W29 la touche (liens créés par qui encaisse).")
d("paiements-et-avoirs.md", 31, "paiement en ligne au nom de l'établissement, sans vendeur : inchangé ; W29 la touche.")
d("production-comptable-du-cabinet.md", 28, "honoraires à facturer : inchangé ; W29 la touche (qui facture).")
d("cabinets.md", 25, "qui facture dans un cabinet : W29 la touche (A8) ; W30 n'y change rien, la commission suivant le paiement par lien et non la personne qui facture.")

# ---------------------------------------------------------------- controles
erreurs = []
vus = set()
for x in E:
    l = ligne(x["f"], x["n"])
    cle = (x["f"], x["n"])
    if cle in vus:
        erreurs.append("double : %s:%d" % cle)
    vus.add(cle)
    if l is None:
        erreurs.append("ligne absente : %s:%d" % cle)
        continue
    for q in x["q"]:
        if q not in l:
            erreurs.append("citation absente de %s:%d : %s" % (cle[0], cle[1], q[:80]))
for cle in D:
    if cle in vus:
        erreurs.append("a la fois touchee et laissee : %s:%d" % cle)
    if ligne(*cle) is None:
        erreurs.append("ligne laissee absente : %s:%d" % cle)

# Couverture ligne par ligne des fichiers lus en entier
for f, debut in (("integrations-et-paiement-en-ligne.md", 10), ("abonnements.md", 13), ("abonnements-formules.md", 13)):
    with open(chemin(f), encoding="utf-8") as h:
        for i, l in enumerate(h.read().split("\n"), 1):
            if i >= debut and l.strip() and (f, i) not in vus and (f, i) not in D:
                erreurs.append("ligne du fichier lu en entier non classee : %s:%d" % (f, i))
# Lignes W29 lues dans son releve
w29_f = "/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W29-proprietaire-vend/releve-regles.md"
if os.path.exists(w29_f):
    lus = set()
    for l in open(w29_f, encoding="utf-8"):
        m = re.match(r"^### [A-Z][0-9]+[a-z]? · `([^`]+):([0-9]+)`", l)
        if m:
            lus.add((m.group(1).split("/")[-1], int(m.group(2))))
    if lus != W29:
        erreurs.append("liste W29 differente du releve W29 : en plus %s, en moins %s" % (sorted(lus - W29), sorted(W29 - lus)))

# Couverture du balayage
b = json.load(open(W30 + "outils/balayage.json"))
def cle_b(o):
    f = o["f"]
    if f == ".claude/feuille-de-route.md":
        return ("feuille-de-route.md", o["n"])
    if f == "CLAUDE.md":
        return ("CLAUDE.md", o["n"])
    return (f.split("/")[-1], o["n"])
non_classees = sorted({cle_b(o) for o in b} - vus - set(D))
for c in non_classees:
    erreurs.append("non classee : %s:%d" % c)

if erreurs:
    print("\n".join(erreurs))
    sys.exit(1)

# ---------------------------------------------------------------- tailles
def taille(f):
    env = dict(os.environ, LC_ALL="C.UTF-8")
    out = subprocess.run(["wc", "-m", chemin(f)], capture_output=True, text=True, env=env).stdout.split()[0]
    return int(out)

fichiers_touches = sorted({x["f"] for x in E}, key=lambda f: (f not in ("CLAUDE.md", "feuille-de-route.md"), f))

# ---------------------------------------------------------------- ecriture
o = []
A = o.append
A("# W30 · cabinet gratuit, commission de 0,20 € HT par paiement Stripe, paiement par lien au forfait : relevé des règles touchées")
A("")
A("Lu au commit `3ca2e9b3` (23/12/2026), dépôt sans changement local dans `.claude/` ni `CLAUDE.md`. Périmètre : `CLAUDE.md`, `.claude/rules/*.md` (hors `laravel-boost/`) et `.claude/feuille-de-route.md`. Les numéros de ligne peuvent bouger si W29 écrit avant : se fier à l'extrait cité, que `outils/releve_regles_w30.py` a vérifié mot pour mot dans sa ligne. Relevé seulement : rien n'est modifié, Claude décidera.")
A("")
A("## Décision et sens retenu")
A("")
A("Texte de l'éditeur, mot pour mot :")
A("")
A("> ecoute pour le comptable je pense laisser tout gratuite pour toujours mais au moins il doit inviter un client et ce client est abonnée, donc il peux avoir d'autres client qui sont hors piliqi et les geres dans piliqi, c'est le client (la societe) qui paye deja 15€ht. Mais peut je doit appliquer une commission de 0.20€ht ( et tous ces comission doit etre afficher dans l'escpace editeur) par transaction avec stripe à part les comission de stripe pour le comptable pour les clients qui sont dehors piliqi. Et je pense enlever les paiments par stripe de la formule dans la carte qui est 20€ht, de mettre dans le forfait inclus mais de mettre une note dans la bulle à cote pour dire que chaque transaction coute 0.20€ht, donc au niveau de paiment pas stripe c 'est 0.20€ht pour tout le monde.")
A("")
A("Sens retenu pour ce relevé (les prix sont ceux de l'éditeur, non discutés) :")
A("")
A("1. **Cabinet gratuit (G)** : un cabinet d'expertise comptable a PILIQI gratuit pour toujours, à condition d'avoir invité au moins un client, société abonnée qui paie « Votre comptable » (15 € HT) ; il gère aussi dans PILIQI ses clients qui n'y sont pas (dossiers non liés, déjà prévus).")
A("2. **Commission (C)** : 0,20 € HT par paiement réussi par Stripe, en plus des frais de Stripe, pour toute société, cabinet compris ; chaque commission se lit dans l'espace de l'éditeur, qui n'en garde que la société, la date, le montant et l'identifiant du paiement, jamais le client ni la facture.")
A("3. **Forfait (F)** : « Paiement par lien » (20 € HT) sort de la carte et entre au forfait ; une bulle à côté dit que chaque paiement coûte 0,20 € HT.")
A("")
A("Fait à savoir sans discuter les prix : la carte compte huit fonctions (TVA en temps réel 8, Charges 8, Chiffres clés 5, Trésorerie 5, Stockage 5, Devis en ligne 8, Comptabilité 15, Votre comptable 15 = 69 €) ; avec le forfait (13 €), 82 € HT ; s'il en manque une seule, 77 € au plus. Le plafond de 79 € ne joue plus que pour une société qui prend tout, pour 3 € au plus ; 805,80 € à l'année ne change pas. Le prix de « Stockage » (5 €) est encore une proposition de Claude.")
A("")
A("## Comptes")
A("")
grp = collections.Counter(x["g"] for x in E)
A("| Groupe | Lignes |")
A("|---|---|")
for g in GROUPES:
    A("| %s | %d |" % (GROUPES[g].split(" :")[0], grp[g]))
A("| **Touchées (A + B + C)** | **%d** |" % len(E))
A("| D. Vérifiées, laissées (balayage, lignes voisines, trois fichiers lus en entier) | %d |" % len(D))
A("")
communes = [x for x in E if (x["f"], x["n"]) in W29]
laissees_w29 = [x for x in E if (x["f"], x["n"]) in W29_LAISSEES]
A("Lignes touchées aussi par W29 : %d. Lignes que W29 a vérifiées et laissées et que W30 touche : %d." % (len(communes), len(laissees_w29)))
A("")
A("Par fichier (lignes touchées) :")
A("")
A("| Fichier | A | B | C | Total | Taille (`wc -m`) |")
A("|---|---|---|---|---|---|")
for f in fichiers_touches:
    c = collections.Counter(x["g"] for x in E if x["f"] == f)
    t = taille(f)
    marque = " (marge %d)" % (40000 - t) if f not in ("CLAUDE.md", "feuille-de-route.md") and t > 36000 else ""
    A("| `%s` | %d | %d | %d | %d | %s%s |" % (affiche(f), c["A"], c["B"], c["C"], sum(c.values()), format(t, ",").replace(",", " "), marque))
A("")
A("Un fichier de règles reste sous 40 000 caractères : la marge est dite pour ceux qui dépassent 36 000. `cabinets.md` ne peut presque rien recevoir : la gratuité du cabinet s'écrira plutôt dans `abonnements-formules.md`, avec un renvoi court.")
A("")
num = 0
for g in GROUPES:
    A("## " + GROUPES[g])
    A("")
    for t in THEMES:
        sel = [x for x in E if x["g"] == g and x["t"] == t]
        if not sel:
            continue
        A("#### %s" % THEMES[t])
        A("")
        for x in sel:
            num += 1
            cle = (x["f"], x["n"])
            A("### %s%d · `%s:%d`" % (g, sum(1 for y in E[:E.index(x) + 1] if y["g"] == g), affiche(x["f"]), x["n"]))
            A("")
            for q in x["q"]:
                A("> %s" % q)
                A("")
            A("- Pourquoi : %s" % x["p"])
            A("- À changer : %s" % x["c"])
            if cle in W29:
                A("- W29 : la même ligne est au relevé W29 ; écrire les deux en une passe.")
            elif cle in W29_LAISSEES:
                A("- W29 : W29 l'a vérifiée et laissée ; W30 la touche.")
            else:
                A("- W29 : non.")
            A("")
A("## D. Lignes vérifiées, laissées")
A("")
A("Chaque ligne trouvée par le balayage (`outils/balayage.json`, 283 couples) et chaque ligne non vide de `integrations-et-paiement-en-ligne.md`, `abonnements.md` et `abonnements-formules.md`, lus en entier, est classée : touchée plus haut ou laissée ici avec sa raison ; le script refuse toute ligne non classée et vérifie la liste W29 contre son relevé.")
A("")
for (f, n), m in D.items():
    w = " (W29 : la touche)" if (f, n) in W29 and "W29" not in m else ""
    A("- `%s:%d` : %s%s" % (affiche(f), n, m, w))
A("")
A("## Lignes communes avec W29")
A("")
for x in communes:
    A("- `%s:%d` (%s) : W30 y retire la condition de la fonction ; W29 y change qui crée le lien." % (affiche(x["f"]), x["n"], x["g"]) if x["f"].startswith("integrations") else "- `%s:%d` (%s)." % (affiche(x["f"]), x["n"], x["g"]))
for x in laissees_w29:
    A("- `%s:%d` (%s) : W29 l'a vérifiée et laissée, W30 la touche." % (affiche(x["f"]), x["n"], x["g"]))
for (f, n), m in D.items():
    if (f, n) in W29:
        A("- `%s:%d` : W29 la touche, W30 la laisse." % (affiche(f), n))
A("- `CLAUDE.md:107` (rappel sur la vente du propriétaire) : W29 seulement ; W30 n'ajoute un rappel au sommaire que si l'éditeur veut que la commission vaille partout.")
A("")
A("## À ajouter, sans ligne existante")
A("")
A("- Une règle de la commission : ce qu'est un paiement (paiement réussi par un lien, payé par carte, Apple Pay ou Google Pay compris), son montant daté, qui la paie, comment elle se prend, son sort au remboursement et à la contestation, sa facture et sa TVA (`integrations-et-paiement-en-ligne.md` et `abonnements.md`).")
A("- La table des commissions : fiche de création (`tables-de-la-base.md`), niveau, clés composées, unicité de l'identifiant du paiement, sécurité au niveau des lignes, droits du rôle de PILIQI, index, contrôle de chaque nuit, `app:verifier-isolation`, tests (isolation, concurrence, navigateur).")
A("- L'écran des commissions de l'éditeur (`administration-de-l-editeur.md`) : liste, filtres, totaux par société, par mois et en tout ; qui le lit ; journal de l'éditeur ; image à faire accepter (point 8 du protocole).")
A("- La gratuité du cabinet : sa condition, ce qu'elle comprend, sa perte et sa reprise, l'écran « Abonnement » du cabinet (image à faire accepter).")
A("- `lois-a-relire.md` : TVA de la commission (CGI, art. 259, 1°, 294 et 296 ; facture récapitulative, art. 289) ; CMF, L. 112-12 (rien n'est ajouté au montant du client) ; ordonnance n° 45-2138, art. 24, et code de déontologie avec la gratuité (W28-1).")
A("")
A("## Hors du périmètre")
A("")
A("- « Paiement par lien » se lit aussi 110 fois dans 60 fichiers du plan (`plan-parties`) et 474 fois dans 122 fichiers de `maquette/maquette-et-cahier` (texte brut, `grep -o`) ; le relevé du cahier, du plan et de l'étude W28 est `releve-cahier-plan-etude.md`, celui des écrans `releve-ecrans.md`, la recherche des textes `recherche.md`, dans ce même dossier.")
A("")
A("## Points ouverts")
A("")
A("Les cinq premiers empêchent d'écrire les règles ; le sixième touche la légalité de la condition ; aucun n'est tranché ici.")
A("")
POINTS = [
    "**Champ de la commission.** « Pour le comptable pour les clients dehors piliqi » et « 0,20 € HT pour tout le monde » se recouvrent sauf sur un cas : les honoraires qu'un client abonné paie à son cabinet par un lien. Sens retenu : tout paiement réussi par Stripe, de toute société, cabinet compris. Un cabinet n'encaisse jamais pour le compte d'un client (`recherche.md`, § 5.5).",
    "**Façon de la prendre et de la facturer.** Retenue par Stripe à chaque paiement (`application_fee_amount`) puis facture mensuelle de PILIQI déjà réglée, ou facture mensuelle prélevée comme l'abonnement. Avec la retenue : montant en centimes entiers, TTC ou HT (0,24 € à 20 %, 0,217 € à 8,5 %, 0,20 € sans TVA), territoire de la TVA (siège ou établissement du paiement), place de PILIQI vis-à-vis des services de paiement (CMF, L. 314-1 et L. 521-2), clause des conditions de Stripe Connect, et suivi par les événements `application_fee.*` du compte de plateforme ou par ceux des paiements des comptes connectés. Ligne de la facture du mois ou facture à part ; facture d'un cabinet gratuit qui n'a pas d'abonnement.",
    "**Perte de la condition.** Que devient un cabinet qui n'a plus aucun client qui la remplit (client résilié, « Votre comptable » retirée, lien fini) : délai, accès réduit ou abonnement payant, rien effacé ; et un impayé de commissions chez un cabinet gratuit.",
    "**Cabinet nouveau.** Avant sa vérification il ne peut inviter personne, et après, tant qu'aucun client invité n'est abonné : ce qu'il a, ce qu'il paie, ce que montre l'écran « Votre abonnement commence ». Ce que comprend « tout gratuit » : notes de frais, établissements, comptes et place sans limite ou non.",
    "**La condition elle-même.** « Invité » : invitation d'un SIREN libre acceptée, demande de rattachement acceptée, désignation par la société, déclaration rattachée ? « Abonné » : lien actif avec « Votre comptable », ou facture payée ; un client suspendu ou résilié compte-t-il ? Ce que le cabinet en voit (jamais lequel, jamais son paiement : `abonnements.md:38`) ; lectures nouvelles (`abonnements.md:92`, `isolation-cabinets.md:33`).",
    "**Déontologie de la condition.** La gratuité liée aux clients qu'un cabinet invite touche les honoraires « exclusifs de toute rémunération indirecte d'un tiers » (ordonnance n° 45-2138, art. 24) ; question à l'Ordre proposée par `recherche.md`, § 5.4.",
    "**Paiement remboursé ou contesté.** La commission se rend-elle (Stripe ne rend pas de lui-même un frais de plateforme, `refund_application_fee`) ? Remboursement total ou partiel, fait par la société dans son tableau de bord Stripe ; litige gagné ; geste à deux de l'éditeur ?",
    "**Plafond.** 79 € gardé : il ne joue plus qu'avec les huit fonctions ; exemples (`abonnements-formules.md:54`, `demonstration.md:40`) à refaire.",
    "**Place d'un cabinet gratuit** (`place-des-documents.md:25`) et ses comptes et établissements.",
    "**Espace de l'éditeur.** L'écran des commissions contredit `administration-de-l-editeur.md:46`, `:69`, `:97` et `vitesse-et-tables-de-totaux.md:96` : exception à écrire, totaux par index ou table de totaux.",
    "**Table des commissions.** Niveau Société (lue par l'éditeur par exception) ou Éditeur ; unicité de l'identifiant du paiement Stripe dans la société, ou dans tout le logiciel (nouvelle unicité voulue : `CLAUDE.md:9`, `isolation-et-lectures.md:91`).",
    "**Prix daté de la commission.** Table où il vit ; douze mois gardés après la validation ou non ; remise de 15 % à l'année ou non ; facturée chaque mois même à l'année ; annonce aux sociétés déjà abonnées et délai avant qu'elle s'applique.",
    "**Conditions générales** et clause Connect (`abonnements-formules.md:53`, `integrations-et-paiement-en-ligne.md:21`).",
    "**Données personnelles.** Le compte de plateforme reçoit de l'argent ; la table des commissions ne garde aucune donnée du payeur (`donnees-personnelles.md:39`).",
    "**Charge et écriture chez la société.** Type et compte (`627` ou `6278`), TVA déductible, part du versement en `4711` en attendant la facture.",
    "**Deux « 0,20 € HT ».** Les factures en plus coûtent aussi 0,20 € HT chacune (`abonnements-formules.md:33`) : les écrans et la bulle doivent les distinguer.",
    "**Tailles.** `cabinets.md` à 529 caractères de la limite ; `lois-a-relire.md`, `vitesse-et-tables-de-totaux.md` et `tables-de-la-base.md` à moins de 2 600 : partage ou écriture ailleurs.",
]
for i, p in enumerate(POINTS, 1):
    A("%d. %s" % (i, p))
A("")
texte = "\n".join(o)
with open(SORTIE, "w", encoding="utf-8") as h:
    h.write(texte)
print("ecrit", SORTIE, "touchees", len(E), "A", grp["A"], "B", grp["B"], "C", grp["C"], "laissees", len(D), "communes W29", len(communes), "laissees par W29", len(laissees_w29))

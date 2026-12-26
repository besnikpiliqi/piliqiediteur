"""Fabrique proposition.json du lot 1 bis (commission de 0,22 € TTC partout).

Usage : python3 -I fabriquer_proposition.py DEPOT SORTIE_JSON

Chaque « avant » est lu dans la copie DEPOT, jamais retapé ; chaque « apres » est soit une ligne
entière, soit l'« avant » changé par des remplacements dont chaque texte cherché se trouve une
seule fois (assert), soit par le remplacement d'un passage borné par deux repères uniques.
"""

import json
import os
import sys

DEPOT, SORTIE = sys.argv[1], sys.argv[2]
C = '.claude/rules/commission-paiement-en-ligne.md'


def lire(fichier, n):
    lignes = open(os.path.join(DEPOT, fichier), encoding='utf-8').read().split('\n')
    return lignes[n - 1]


def remplacer(texte, paires):
    for vieux, neuf in paires:
        assert texte.count(vieux) == 1, (vieux[:80], texte.count(vieux))
        texte = texte.replace(vieux, neuf)
    return texte


def passage(texte, debut, fin, neuf):
    """Remplace le passage qui va du repère « debut » jusqu'au repère « fin » compris."""
    assert texte.count(debut) == 1 and texte.count(fin) == 1, (debut[:60], fin[:60])
    i = texte.index(debut)
    j = texte.index(fin) + len(fin)
    assert i < j
    return texte[:i] + neuf + texte[j:]


ENTREES = []


def entree(fichier, n, raison, questions=(), entier=None, paires=(), passages=()):
    avant = lire(fichier, n)
    if entier is not None:
        apres = entier
    else:
        apres = avant
        for debut, fin, neuf in passages:
            apres = passage(apres, debut, fin, neuf)
        apres = remplacer(apres, paires)
    assert apres != avant, (fichier, n)
    assert '\n' not in apres
    ENTREES.append({'fichier': fichier, 'ligne': n, 'avant': avant, 'apres': apres,
                    'raison': raison, 'questions': list(questions)})


# ---------------------------------------------------------------- CLAUDE.md et feuille de route

entree('CLAUDE.md', 85,
       "Nécessité absolue : la ligne du sommaire écrit « 0,20 € HT par paiement réussi », prix que la décision de l'éditeur remplace, "
       "et « trop retenu à rendre », règle qui disparaît. Le montant ne s'écrit plus que dans `commission-paiement-en-ligne.md` "
       "(décision de l'éditeur : un seul endroit pour le montant) ; la ligne dit seulement ce que le fichier tranche.",
       entier="| Commission du paiement en ligne : sa somme TTC par paiement réussi par un lien, la même dans tous les territoires, "
              "sauf forfait propre, retenue par Stripe, HT et TVA tirés de cette somme selon le territoire de l'établissement, "
              "facture du mois déjà payée, rien à rendre, remboursement et contestation, annonce, tables, rapprochement de chaque nuit, "
              "lecture de l'éditeur, comptes de la société, cabinet, tests | `commission-paiement-en-ligne.md` |")

entree('.claude/feuille-de-route.md', 27,
       "Nécessité absolue : l'étape 12 nomme « le remboursement de son trop retenu », travail à coder qui disparaît (décision de l'éditeur : "
       "rien à rendre). Il est remplacé par ce qui se code à la place : la facture du mois tirée de ce que Stripe retient.",
       paires=[("sa facture du mois, le remboursement de son trop retenu, son rapprochement",
                "sa facture du mois, tirée de ce que Stripe retient, son rapprochement")])

# ---------------------------------------------------------------- commission-paiement-en-ligne.md

entree(C, 21,
       "Point 1 : plus de prix HT ni de taux figés au passage ; le passage ne garde que le prix TTC, qui est la somme retenue. "
       "Le taux du jour du paiement reste celui de la facture.",
       paires=[("elle prend de la session et de son passage l'identifiant du compte connecté, le `payment_intent`, le passage, "
                "le prix HT figé au passage et la somme retenue, et prend le taux en vigueur le jour du paiement au territoire de "
                "l'établissement, celui de sa facture, le taux figé au passage ne servant qu'à la somme retenue ;",
                "elle prend de la session et de son passage l'identifiant du compte connecté, le `payment_intent`, le passage et "
                "la somme retenue, prix TTC figé au passage, et prend le taux en vigueur le jour du paiement au territoire de "
                "l'établissement, celui de sa facture ;")])

entree(C, 22,
       "Décision de l'éditeur : 0,22 € TTC par paiement partout, TVA comprise, rien à rendre ; le montant ne s'écrit que dans ce fichier. "
       "Points 1 et 4 de Claude : prix TTC daté (ou du forfait propre, lui aussi TTC), figé au passage, sans calcul de TVA ni arrondi au "
       "centime supérieur ; un nouveau taux ne change plus la retenue ni les passages ; plus de trop retenu ni de remise. "
       "QW30-1 est tranchée par l'éditeur, QW30-3 n'a plus d'objet : leurs marques s'enlèvent.",
       entier="- Montant et retenue (0,22 € TTC par paiement, la même somme dans tous les territoires, cabinet compris, TVA comprise, "
              "rien à rendre, montant écrit dans ce seul fichier, forfait propre, 0 € compris, et retenue par Stripe : décision de l'éditeur ; "
              "forfait propre dit TTC, prix figé au passage, passages expirés à un nouveau prix et taux qui change : décision de Claude, "
              "option recommandée) : le prix de la commission est une somme TTC, celle que Stripe retient, la même en métropole, en Corse, "
              "en Guadeloupe, en Martinique, à La Réunion, en Guyane, à Mayotte, à Saint-Martin, à Saint-Barthélemy et à "
              "Saint-Pierre-et-Miquelon : 0,22 € TTC par paiement réussi, ligne datée de `tarifs_abonnement`, ou le prix du forfait propre "
              "de la société (`tarifs_propres`), lui aussi une somme TTC retenue, 0 € compris, jamais écrit dans le code ; ce montant ne "
              "s'écrit que dans ce fichier, toute autre règle disant seulement la commission et renvoyant ici ; à la création de la session, "
              "PILIQI lit ce prix et le garde, figé, sur le passage, sans aucun calcul de TVA : il est la somme retenue ; PILIQI la donne à "
              "Stripe en centimes dans `payment_intent_data[application_fee_amount]`, paiement direct sur le compte de la société (en-tête "
              "`Stripe-Account`), sans `transfer_data` ni `on_behalf_of` ; à 0 €, la session n'a pas de commission et aucune ne naît ; "
              "Stripe la retient sur le paiement et la verse au compte de plateforme de l'éditeur : jamais un prélèvement, jamais un "
              "impayé ; à la date d'effet d'un nouveau prix, la tâche fait expirer chez Stripe chaque passage encore ouvert (un passage "
              "dure une heure au plus : voir « Intégrations et paiement en ligne »), le client recommençant sur un nouveau passage, et "
              "un passage payé avant son expiration garde sa somme retenue, sur laquelle il se facture ; un nouveau taux de TVA ne change ni la somme retenue ni aucun passage : le HT et la TVA se tirent de ce que Stripe a retenu, "
              "au taux en vigueur le jour du paiement, que la loi impose (ci-dessous, « HT et TVA tirés de la retenue »), une hausse ou "
              "une baisse du taux restant à la charge ou au profit de l'éditeur, rien n'étant jamais rendu ni réclamé à la société.")

entree(C, 23,
       "Points 2 et 4 : le HT et la TVA de chaque taux se tirent de ce que Stripe a retenu sur ses lignes, le TTC de chaque taux est cette "
       "somme ; la comparaison taux par taux, la remise d'une hausse légale du taux et « ce qui reste se rend » s'enlèvent avec la marque "
       "QW30-3, sans objet. « Une ligne par paiement » garde sa marque de l'éditeur, que prend aussi « rien à rendre » ; « TTC égal à "
       "la retenue », que Claude tire de la décision, prend la marque de Claude. La date d'émission et la facture complémentaire restent.",
       paires=[("(une facture par mois, à part de la facture d'abonnement, une ligne par paiement : décision de l'éditeur ; date, forme "
                "et facture complémentaire : décision de Claude, option recommandée ; remise d'une hausse légale du taux : décision de "
                "Claude, option recommandée, QW30-3)",
                "(une facture par mois, à part de la facture d'abonnement, une ligne par paiement, rien à rendre : décision de "
                "l'éditeur ; TTC égal à ce que Stripe a retenu, date, forme et facture complémentaire : décision de Claude, option "
                "recommandée)"),
               ("quantité 1, prix unitaire HT figé au passage, taux du jour du paiement ; le récapitulatif par taux donne le total HT et "
                "la TVA de chaque taux ; chaque taux se compare à ce que Stripe a retenu sur ses seules lignes, jamais à toute la facture, "
                "le trop retenu d'un taux ne couvrant jamais le manque d'un autre : quand une hausse légale du taux porte le TTC d'un taux "
                "au-delà de ce que Stripe a retenu sur ses lignes, la facture porte, au niveau de la facture et sur ce taux, la plus petite "
                "remise HT en centimes qui ramène le TTC de ce taux à ce total retenu ou en dessous, la TVA de ce taux se calculant sur sa "
                "base remisée, et ce qui reste se rend comme tout trop retenu : le TTC d'aucun taux ne dépasse ce que Stripe a retenu sur "
                "ses lignes ;",
                "quantité 1, prix unitaire HT et montant HT tirés de sa somme retenue, taux du jour du paiement ; le récapitulatif par "
                "taux donne le total HT et la TVA de chaque taux, tirés de ce que Stripe a retenu sur les lignes de ce taux (ci-dessous, "
                "« HT et TVA tirés de la retenue ») : le TTC de chaque taux est ce que Stripe a retenu sur ses lignes, et le TTC de la "
                "facture ce qu'il a retenu sur toutes, sans rien à rendre ni à réclamer ;")])

entree(C, 24,
       "Points 2, 3 et 7, refaits par la recherche (recherche-droit.md, « Complément : 0,22 € TTC partout ») : la ligne « Arrondi et trop "
       "retenu » perd tout son objet (trop retenu, remboursements partiels, essais, trente jours, virement, clés, métadonnées, phrase "
       "« vous seront rendus ») et se remplace en place par le calcul de la facture. TVA = TVA contenue dans la somme retenue, HT = somme "
       "moins TVA : HT + TVA = retenu, toujours ; c'est le HT exact quand il existe (vérifié de 1 à 100 000 paiements, calculs.txt). "
       "Le montant de l'arrondi (BT-114) de −0,01 € est écarté : en cadre S2 « déjà payée », BR-FR-CO-09 et BR-CO-16 l'obligent à zéro, "
       "et il laisserait un centime en 4711 et dans « Encaissée ». Les totaux sans HT exact (7,8 % à 8,5 %) ont une TVA à un centime au "
       "plus de HT × taux, admise par la tolérance du profil EXTENDED-CTC-FR ; ce profil sert aussi aux factures qui mêlent lignes avec "
       "et sans TVA (BR-O-11). Reste à établir le flux 1 et SUPER PDP (W30-3) ; secours : QW30-6 bis. QW30-1 (tranchée) et QW30-5 (sans "
       "objet) s'enlèvent.",
       questions=['QW30-6 bis'],
       entier="- HT et TVA tirés de la retenue (TVA comprise dans la somme retenue, rien à rendre : décision de l'éditeur ; calcul, lignes, "
              "profil et cadre : décision de Claude, option recommandée, QW30-6 bis) : pour chaque taux de la facture, R est ce que Stripe "
              "a retenu sur les lignes de ce taux ; sa TVA est celle que contient R, R × taux ÷ (1 + taux), arrondie une fois au centime "
              "le plus proche, un demi-centime exact au centime supérieur, et son HT est R moins cette TVA : HT + TVA = R, sans remise ni "
              "montant de l'arrondi (BOI-TVA-BASE-10-20-20, § 30 : prix convenu TTC, base égale au prix moins la taxe qu'il contient ; "
              "CGI, ann. II, art. 242 nonies A, I, 8° et 11°, relu avec le CIBS au lot qui le code : prix unitaire HT, total HT et taxe "
              "par taux) ; ce HT est le HT exact B, celui pour lequel B + arrondi(B × taux) = R, quand il existe ; pour un total qui "
              "n'en a aucun (à 8,5 %, environ huit totaux sur cent, comme 1,98 € : 1,82 € HT et 0,16 € de TVA, quand 1,82 € × 8,5 % "
              "arrondi donne 0,15 €), la TVA reste celle que contient R, à moins d'un centime du HT × taux ; chaque ligne porte "
              "quantité 1, son prix unitaire HT, la somme retenue sur son paiement ÷ (1 + taux), à six décimales, et son montant HT, à "
              "deux décimales, différence de deux cumuls, le cumul des k premières lignes du taux valant arrondi(HT du taux × retenues "
              "de ces k lignes ÷ R), de sorte que la somme des lignes de chaque taux est son HT (BR-CO-10) ; la facture s'émet dans le "
              "profil EXTENDED-CTC-FR, que toute plateforme agréée doit savoir traiter, dont la tolérance d'un centime par ligne "
              "(EXTCTCFR-BR-S-9) remplace BR-CO-17 et qui admet sur une même facture des lignes avec TVA et des lignes sans TVA, que le "
              "profil EN 16931 refuse (BR-O-11), cadre S2, « déjà payée », montant payé égal au TTC, montant à payer nul et date "
              "d'échéance celle de la dernière retenue (BR-FR-CO-09) ; elle dit « Retenu par Stripe : [x] € », égal à son TTC, le prix "
              "convenu de ses lignes, TTC par paiement, et qu'elle est payée ; jamais un montant de l'arrondi, que le cadre « déjà payée » interdit (BR-CO-16), ni une remise, ni un "
              "remboursement ; une hausse ou une baisse légale du taux se calcule de même, au taux du jour du paiement ; que le portail "
              "public accepte, au flux 1, où BR-CO-17 reste cochée, l'écart d'un centime d'un total sans HT exact, et que SUPER PDP émette "
              "ce profil, s'établit avant le code (`lois-a-relire-suite.md`, W30-3).")

entree(C, 25,
       "Point 2 : le montant encaissé de chaque jour, par taux, est ce que Stripe a retenu ce jour-là ; le prorata du HT et « jamais la "
       "somme retenue » deviennent faux, le TTC étant la somme retenue. La catégorie O (VATEX-EU-O) des lignes sans TVA s'écrit en toutes "
       "lettres, comme pour les ventes (facture-electronique.md).",
       paires=[("« TVA non applicable, art. L. 211-92 du CIBS » (voir « Documents de vente », « Mentions de TVA ») ;",
                "« TVA non applicable, art. L. 211-92 du CIBS », en catégorie O (VATEX-EU-O) (voir « Documents de vente », « Mentions de "
                "TVA », et « Facture électronique ») ;"),
               ("et le montant encaissé par taux (voir « Facture électronique », statut « Encaissée ») : le TTC de chaque taux se répartit "
                "sur les jours de ses lignes, au prorata de leur montant HT, le dernier jour prenant les centimes qui restent, et ces "
                "montants font ensemble le TTC de la facture, jamais la somme retenue.",
                "et, pour chaque taux, la somme que Stripe a retenue ce jour-là sur les lignes de ce taux (voir « Facture électronique », "
                "statut « Encaissée »), ces montants faisant ensemble le TTC de la facture, qui est la somme retenue.")])

entree(C, 28,
       "Point 6 : chaque texte dit le prix TTC, somme que Stripe retient, lu à l'affichage, le même partout (bulle, case de la connexion, "
       "page « Paiement en ligne », sans TVA dans son territoire), ce que Claude tire de la décision (option recommandée, sous la marque "
       "« le reste » de la ligne). Le prix d'un forfait propre se dit de même ; le texte de 0 € reste. "
       "Plus de « [prix HT] HT » ni de « plus la TVA du territoire ». Aucun montant écrit (décision de l'éditeur : montant dans « Montant "
       "et retenue » seulement).",
       paires=[("chaque texte prend le prix HT, et la somme retenue, lus au moment de l'affichage, jamais écrits dans le code,",
                "chaque texte prend le prix TTC, somme que Stripe retient, lu au moment de l'affichage, jamais écrit dans le code,"),
               ("la bulle « i » de « Paiement par lien » dit « Chaque paiement réussi par un lien : [prix HT] HT pour PILIQI, en plus des "
                "frais de Stripe. »,",
                "la bulle « i » de « Paiement par lien » dit, dans tous les territoires, « Chaque paiement réussi par un lien : "
                "[prix] TTC pour PILIQI, en plus des frais de Stripe. », [prix] étant celui du forfait propre de la société qui en a un,"),
               ("« J'accepte que Stripe retienne pour PILIQI, sur chaque paiement réussi par un lien, [prix HT] HT, plus la TVA du "
                "territoire de chaque établissement, en plus de ses propres frais. »",
                "« J'accepte que Stripe retienne pour PILIQI, sur chaque paiement réussi par un lien, [prix] TTC, en plus de ses propres "
                "frais. »"),
               ("dit « Chaque paiement réussi : [somme retenue] retenus par Stripe pour PILIQI ([prix HT] HT et TVA), en plus des frais "
                "de Stripe. », sans TVA dans son territoire « Chaque paiement réussi : [prix HT] HT retenus par Stripe pour PILIQI, sans "
                "TVA, en plus des frais de Stripe. »,",
                "dit « Chaque paiement réussi : [prix] TTC retenus par Stripe pour PILIQI, en plus des frais de Stripe. », sans TVA dans "
                "son territoire « Chaque paiement réussi : [prix] retenus par Stripe pour PILIQI, sans TVA, en plus des frais de "
                "Stripe. »,")])

entree(C, 29,
       "Points 1, 2 et 5 : le passage garde le prix TTC, plus de prix HT ni de taux figés ; la somme rendue, les états « rendue en "
       "partie » et « rendue », leur contrainte, leur déclencheur et l'unicité (societe_id, id) cible des mouvements du trop retenu "
       "s'enlèvent ; `commissions_mois` perd « total HT » (le HT se tire de chaque facture) et « somme rendue chez Stripe », et n'est plus "
       "tenue par un remboursement de PILIQI.",
       paires=[("son passage, qui garde lui aussi, figés, son prix HT, son taux, sa session et l'identifiant du compte connecté",
                "son passage, qui garde lui aussi, figés, son prix TTC, sa session et l'identifiant du compte connecté"),
               ("prix HT figé au passage, taux du jour du paiement, somme retenue et somme rendue en centimes ; territoire, date, mois ; "
                "état (« retenue », « facturée », « rendue en partie », « rendue ») ; contraintes de contrôle : aucun montant négatif, la "
                "somme rendue au plus la somme retenue, le mois celui de la date,",
                "taux du jour du paiement et somme retenue, prix TTC figé au passage, en centimes ; territoire, date, mois ; état "
                "(« retenue », « facturée ») ; contraintes de contrôle : aucun montant négatif, le mois celui de la date,"),
               ("unicités (etablissement_id, id), (etablissement_id, uuid), (societe_id, id), cible des mouvements du trop retenu, "
                "(societe_id, payment_intent),",
                "unicités (etablissement_id, id), (etablissement_id, uuid), (societe_id, payment_intent),"),
               ("des déclencheurs refusent tout changement du prix HT, du taux, de la somme retenue,",
                "des déclencheurs refusent tout changement du taux, de la somme retenue,"),
               ("qu'une seule fois de nul à une valeur, la somme rendue que croître et l'état qu'avancer",
                "qu'une seule fois de nul à une valeur, et l'état qu'avancer"),
               ("une ligne par société et par mois : nombre, total HT, somme retenue, somme rendue chez Stripe ;",
                "une ligne par société et par mois : nombre et somme retenue ;"),
               ("tenue dans la transaction de chaque commission et de chaque remboursement de PILIQI noté, jamais par un virement ni par "
                "une part rendue hors de PILIQI, verrouillée en dernier,",
                "tenue dans la transaction de chaque commission, verrouillée en dernier,")])

entree(C, 30,
       "Point 5 : les tables du trop retenu disparaissent (colonnes, contraintes, index, déclencheurs, mouvements, clés, `fr_` de PILIQI, "
       "virements notés par deux opérateurs) ; la ligne ne s'enlève pas, elle se remplace en place par ce qui reste : la détection d'un "
       "remboursement fait à la main chez Stripe et sa suite, un avoir de PILIQI déjà remboursé par le geste à deux existant (option a de "
       "QW30-7 bis, appliquée en attendant). Stripe rend chaque commission à part (un `fr_` par commission) : un avoir peut en porter "
       "plusieurs d'une même facture, et sa TVA se tire du cumul remboursé sur cette facture, de sorte qu'une facture remboursée en entier "
       "est rendue exactement (100 commissions à 20 % : la TVA de la facture, jamais 100 fois celle d'une commission, qui la dépasse ; "
       "calculs.txt, 65 089 avoirs essayés, 0 erreur). La commission gardée sur un paiement remboursé ou contesté reste (décision de l'éditeur). "
       "QW30-1 (tranchée) s'enlève.",
       questions=['QW30-7 bis'],
       entier="- Remboursement fait hors de PILIQI (commission gardée sur un paiement remboursé ou contesté, rien rendu par PILIQI : "
              "décision de l'éditeur ; "
              "détection : décision de Claude, option recommandée ; avoir : décision de Claude, option recommandée, QW30-7 bis) : PILIQI "
              "ne rembourse jamais une commission ; seul l'éditeur peut en rembourser une, à la main, depuis le tableau de bord du compte "
              "de la plateforme (voir « Administration de l'éditeur », « Compte Stripe de la plateforme ») ; chaque remboursement d'une "
              "commission (`fr_`), vu par la notification `application_fee.refunded` ou par le rapprochement de chaque nuit, entre une "
              "seule fois dans la file « À traiter » de l'éditeur (voir « Administration de l'éditeur »), sans jamais changer la "
              "commission, `commissions_mois` ni une facture : la facture du mois part toujours de la somme retenue, même quand le "
              "remboursement la précède ; l'éditeur le constate par un avoir de PILIQI, geste à deux opérateurs (voir « Abonnements »), "
              "seulement une fois la commission sur une facture émise ; Stripe rend chaque commission à part (un `fr_` par commission, "
              "au plus sa somme retenue) : un avoir porte un ou plusieurs remboursements des commissions d'une même facture, choisis "
              "parmi les entrées de « À traiter », chaque `fr_` sur un seul avoir, unique pour sa société, de sorte qu'un remboursement "
              "n'est jamais constaté deux fois ; l'avoir cite cette facture et porte une ligne par commission remboursée, au taux de sa "
              "facture, pour le montant remboursé, TVA comprise, ses lignes formées comme celles de la facture ; la TVA de chaque taux "
              "de l'avoir se tire du cumul : celle que contient tout ce qui a été remboursé sur cette facture à ce taux, cet avoir "
              "compris, arrondie comme ci-dessus (« HT et TVA tirés de la retenue »), moins la TVA de ce taux déjà portée par les avoirs "
              "précédents de cette facture, et son HT est le montant remboursé moins cette TVA, de sorte qu'une facture remboursée en "
              "entier, en un ou plusieurs avoirs, est rendue exactement, HT et TVA, jamais la TVA de chaque remboursement additionnée ; "
              "l'avoir se dit déjà remboursé par Stripe, son montant payé égal à son TTC, sans rien à payer ni crédit laissé (XP Z12-014, "
              "cas n° 2) ; une commission gardée sur un paiement que la société a remboursé ou perdu en "
              "contestation n'a jamais d'avoir (ci-dessus, « Remboursement et contestation »).")

entree(C, 31,
       "Point 5 : « les quatre tables » deviennent les deux qui restent ; les droits sur `trop_retenus_commissions` et "
       "`trop_retenus_mouvements` et la fonction qui listait la file du trop retenu s'enlèvent.",
       paires=[("les quatre tables ont leur sécurité au niveau des lignes, activée et forcée ; le rôle de PILIQI n'a que la lecture, "
                "l'ajout et la mise à jour sur `commissions_paiement_en_ligne`, `commissions_mois` et `trop_retenus_commissions`, la "
                "lecture et l'ajout sur `trop_retenus_mouvements`, jamais la suppression ; les fonctions de « Naissance », du "
                "rapprochement et du compte connecté, et celles qui listent les sociétés de la facture du mois et de la file du trop "
                "retenu, sont,",
                "les deux tables ont leur sécurité au niveau des lignes, activée et forcée ; le rôle de PILIQI n'a que la lecture, "
                "l'ajout et la mise à jour sur `commissions_paiement_en_ligne` et `commissions_mois`, jamais la suppression ; les "
                "fonctions de « Naissance », du rapprochement et du compte connecté, et celle qui liste les sociétés de la facture du "
                "mois, sont,")])

entree(C, 32,
       "Points 1, 2 et 5 : le « prix HT » n'existe plus (le prix est la somme retenue, déjà montrée) et la « somme rendue » disparaît ; "
       "les autres colonnes, l'index, la fonction et le journal restent.",
       paires=[("référence PILIQI du paiement, prix HT, taux, somme retenue, somme rendue, état et numéro de sa facture",
                "référence PILIQI du paiement, taux, somme retenue, état et numéro de sa facture")])

entree(C, 33,
       "Point 5 : PILIQI ne rembourse plus ; le rapprochement ne voit que des remboursements faits hors de PILIQI, traités par la ligne "
       "qui remplace « Arrondi et trop retenu ». Point 1 : plus de prix HT figé ; la commission née au rapprochement prend la somme "
       "retenue et le taux du jour du paiement.",
       paires=[("complète `ch_` et `fee_`, note ou traite, comme le dit « Arrondi et trop retenu », les remboursements de PILIQI qu'elle "
                "ne connaît pas encore et ceux faits hors de PILIQI, et compare la somme retenue",
                "complète `ch_` et `fee_`, traite chaque remboursement comme le dit « Remboursement fait hors de PILIQI », et compare la "
                "somme retenue"),
               ("au prix HT figé de ce passage, au taux du jour du paiement et à la somme que Stripe a retenue",
                "au taux du jour du paiement et à la somme que Stripe a retenue")])

entree(C, 34,
       "Points 4 et 5 : les passages n'expirent plus à un nouveau taux ; le remboursement d'un trop retenu et la note de son virement "
       "disparaissent ; l'avoir d'une commission remboursée, geste de l'éditeur dans la seule société visée, prend leur place.",
       questions=['QW30-7 bis'],
       paires=[("l'expiration des passages ouverts à un nouveau prix ou à un nouveau taux,",
                "l'expiration des passages ouverts à un nouveau prix,"),
               ("; le remboursement d'un trop retenu, qui lit les sociétés sur l'index de la file de `trop_retenus_commissions` par la "
                "même fonction, puis travaille une société à la fois ; la note du virement d'un trop retenu, ou de la part qu'un "
                "remboursement fait hors de PILIQI en a déjà rendue, procédure de l'éditeur dans le contexte de la seule société visée ;",
                "; l'avoir d'une commission remboursée, geste de l'éditeur dans le contexte de la seule société visée ;")])

entree(C, 35,
       "Point 8 : la facture vaut ce que Stripe a retenu ; son HT en charge et sa TVA en 44566 font ensemble la somme retenue et soldent "
       "4711 au centime (calculs.txt) ; « le trop retenu, une fois rendu, la diminuant » s'enlève. Une commission remboursée par l'éditeur "
       "revient dans un versement, en 4711, soldée par son avoir (QW30-7 bis). À faire vérifier par un expert-comptable (W30-5).",
       questions=['QW30-7 bis'],
       entier="- Comptes de la société (décision de Claude, option recommandée ; à vérifier par un expert-comptable : `lois-a-relire-suite.md`, "
              "W30-5 ; commission remboursée : décision de Claude, option recommandée, QW30-7 bis) : avec « Comptabilité », à l'affectation "
              "du versement de Stripe, la commission retenue va en `4711`, motif « Commission de PILIQI, facture attendue », comme les "
              "frais du prestataire (voir « Intégrations et paiement en ligne ») ; la facture du mois arrive comme toute facture de PILIQI "
              "(voir « Abonnements », « Réception par la société ») : avec « Charges », elle s'importe en charge de « Toute la société », le "
              "type « Frais bancaires » (`627`) proposé, marquée payée par la retenue, son HT en charge et sa TVA en `44566` faisant "
              "ensemble la somme retenue, son paiement soldant `4711` au centime près ; sans « Charges », elle se lit et se télécharge dans "
              "les factures reçues, comme toute facture de PILIQI ; sa TVA va en `44566` seulement quand la société la déduit, sinon tout "
              "son TTC est une charge (franchise en base, société sans droit à déduction) ; une facture sans TVA (Guyane, Mayotte, "
              "Saint-Martin, Saint-Barthélemy, Saint-Pierre-et-Miquelon) n'a que sa charge ; une commission que l'éditeur rembourse revient "
              "dans un versement de Stripe, au crédit de `4711`, motif « Commission de PILIQI remboursée, avoir attendu », que solde son "
              "avoir de PILIQI, reçu comme toute pièce de PILIQI ; la commission du dernier mois d'un exercice, facturée le 1er du mois "
              "suivant, se rattache à l'exercice de ses paiements par les travaux d'inventaire (voir « Comptabilité de la société : "
              "clôture, banque et trésorerie »).")

entree(C, 37,
       "Points 2 à 6 : s'enlèvent les tests du trop retenu (remise, trop retenu rendu, exemple à deux taux, « Trop retenu à rendre », "
       "remboursements partiels, relectures, tentatives, erreur 500, clés, trente jours, virement et part rendue, contraintes et "
       "concurrence des tables du trop retenu, « quatre tables ») ; s'ajoutent : somme retenue égale au prix TTC partout, nouveau taux "
       "sans expiration, HT et TVA tirés de la retenue (total avec et sans HT exact, forfait propre impair à 20 %, deux taux, lignes sans "
       "TVA, six décimales, profil et cadre), remboursement fait hors de PILIQI et son avoir, 4711 soldé au centime. Aucun montant de "
       "prix écrit : les exemples sont des totaux (1,98 €) ou des prix de test.",
       questions=['QW30-6 bis', 'QW30-7 bis'],
       passages=[("remboursement partiel réparti,", "sans écart de `commissions_mois` ;",
                  "remboursement fait hors de PILIQI, avant et après la facture de sa commission, vu par la notification et par le "
                  "rapprochement, celui-ci par l'événement, notification perdue, d'une commission plus ancienne que sa marge : entré une "
                  "seule fois dans « À traiter », ni la commission, ni `commissions_mois`, ni la facture changées, puis son avoir de "
                  "PILIQI, déjà remboursé, par deux opérateurs, refusé avant la facture de sa commission, un même `fr_` refusé sur un "
                  "second avoir ; avoirs tirés du cumul : un `fr_` partiel, plusieurs `fr_` d'une même facture sur un avoir, une facture "
                  "remboursée en entier en plusieurs avoirs, la somme de leurs HT et de leurs TVA égale à ceux de la facture, à 20 %, à "
                  "8,5 % et sans TVA, jamais la TVA de chaque `fr_` additionnée ;")],
       paires=[("somme retenue par territoire, au prix HT et au taux du jour de la session, et commission au prix HT figé et au taux du "
                "jour du paiement,",
                "somme retenue égale au prix TTC du jour de la session, la même dans chaque territoire, et commission au taux du jour du "
                "paiement,"),
               ("nouveau prix et nouveau taux : passage ouvert expiré à la date d'effet, passage payé juste avant, facturé au prix HT "
                "figé à son passage et au taux du jour du paiement, un taux plus bas laissant un trop retenu rendu, un taux plus haut une "
                "remise, la plus petite en centimes, qui garde le TTC de ce taux au plus ce que Stripe a retenu sur ses lignes ; facture "
                "à deux taux, 100 paiements à 8,5 % retenus 0,22 € et 100 à 21 % retenus 0,24 € : remise de 0,17 € HT sur le seul taux de "
                "21 % et 0,31 € à rendre, jamais une remise nulle et 0,10 € ;",
                "nouveau prix : passage ouvert expiré à la date d'effet, passage payé juste avant, facturé sur sa somme retenue ; nouveau "
                "taux : aucun passage expiré, somme retenue inchangée, ligne au taux du jour du paiement, en hausse et en baisse ;"),
               ("facture du mois par taux, avec et sans trop retenu, « Trop retenu à rendre » écrit, jamais « rendu » ;",
                "facture du mois : HT et TVA de chaque taux tirés de ce que Stripe a retenu sur ses lignes, TTC égal à cette somme, "
                "montant à payer nul, sans montant de l'arrondi ni remise, à 20 %, à 8,5 % et sans TVA, avec un total qui a un HT exact "
                "et un qui n'en a pas (1,98 € à 8,5 % : 1,82 € HT et 0,16 € de TVA), un forfait propre de test de 0,15 € à 20 % et un "
                "nombre impair de paiements, deux taux dans le mois après une hausse légale, des lignes sans TVA et des lignes avec TVA "
                "sur la même facture, prix unitaire à six décimales et somme des lignes égale au HT de chaque taux, profil "
                "EXTENDED-CTC-FR et cadre S2 ;"),
               ("changement refusé du prix HT, du taux, de la somme retenue,",
                "changement refusé du taux, de la somme retenue,"),
               ("état « facturée » sans facture refusé, mouvement changé ou supprimé refusé, virement ou part rendue hors de PILIQI avec "
                "un `fr_` refusés, sommes rendues au-delà du trop retenu refusées, état « à traiter » avec une tentative en cours refusé, "
                "seconde entrée",
                "état « facturée » sans facture refusé, seconde entrée"),
               ("isolation (une commission, un trop retenu ou un mouvement d'un autre établissement ou d'une autre société jamais lu ni "
                "changé), `app:verifier-isolation` sur les quatre tables ;",
                "isolation (une commission ou un avoir d'un autre établissement ou d'une autre société jamais lu ni changé), "
                "`app:verifier-isolation` sur les deux tables ;"),
               ("fonctions de « Naissance », du rapprochement, du compte connecté et des listes des tâches,",
                "fonctions de « Naissance », du rapprochement, du compte connecté et de la liste de la facture du mois,"),
               ("comptes : `4711` soldé, avec et sans « Charges »",
                "comptes : `4711` soldé au centime près, une commission remboursée puis son avoir, avec et sans « Charges »"),
               ("deux tentatives de remboursement du même trop retenu, une seule partant, `application_fee.refunded` pendant une "
                "tentative, deux « Marquer traitée »",
                "`application_fee.refunded` et le rapprochement du même remboursement, une seule entrée, deux avoirs du même "
                "remboursement, un seul émis, deux « Marquer traitée »"),
               ("note du virement ou de la part rendue hors de PILIQI par deux opérateurs).",
                "avoir d'une commission remboursée par deux opérateurs).")])

entree(C, 38,
       "Points 3, 5 et 6 : le PDF de la facture dit la somme retenue et le HT et la TVA tirés d'elle, sans trop retenu ni remise ; la "
       "phrase du trop retenu et la note du virement disparaissent ; s'ajoutent le PDF de l'avoir d'une commission remboursée et son geste "
       "à deux (QW30-7 bis). Les textes de la bulle, de la case et de la page « Paiement en ligne » changent : leurs images restent "
       "attendues.",
       questions=['QW30-7 bis'],
       entier="- Écrans (décision de Claude, option recommandée) : la bulle, la case de la connexion, la page « Paiement en ligne », le PDF de "
              "la facture des commissions (somme retenue, HT et TVA tirés d'elle par taux) et celui de la facture complémentaire, le PDF "
              "de l'avoir d'une commission remboursée, les entrées de la commission dans « À traiter » de l'éditeur, avec « Marquer "
              "traitée », l'avoir d'une commission remboursée par deux opérateurs et l'onglet « Commissions » attendent chacun leur image "
              "acceptée par l'éditeur (voir « Écrans »).")

# ---------------------------------------------------------------- autres fichiers

entree('.claude/rules/abonnements-formules.md', 20,
       "Décision de l'éditeur : le montant de la commission ne s'écrit que dans `commission-paiement-en-ligne.md` ; « 0,20 € HT » "
       "disparaît (point 10). Les « factures en plus, 0,20 € HT chacune » (l. 33), autre prix, restent.",
       paires=[("avec sa commission (0,20 € HT par paiement en ligne réussi, sauf forfait propre ; voir « Commission du paiement en "
                "ligne »), en plus des frais de Stripe",
                "avec sa commission (voir « Commission du paiement en ligne »), en plus des frais de Stripe")])

entree('.claude/rules/abonnements-formules.md', 53,
       "Point 6 : les conditions générales disent le prix TTC de la commission, le même dans tous les territoires, et « tous les prix "
       "s'affichent hors taxes » prend l'exception de ce prix TTC, que Claude tire de la décision de l'éditeur (0,22 € TTC) ; sans "
       "montant écrit (point 10).",
       paires=[("la commission de chaque paiement en ligne, son prix HT, sa retenue par Stripe sur le paiement,",
                "la commission de chaque paiement en ligne, son prix TTC, le même dans tous les territoires, TVA comprise, retenu par "
                "Stripe sur le paiement,"),
               ("tous les prix s'affichent hors taxes, PILIQI ne s'adressant qu'à des professionnels pour leur activité",
                "tous les prix s'affichent hors taxes, hors celui de la commission de chaque paiement en ligne, dit TTC, PILIQI ne "
                "s'adressant qu'à des professionnels pour leur activité"),
               ("(décision de l'éditeur, précisée par Claude, option recommandée).",
                "(décision de l'éditeur, précisée par Claude, option recommandée ; commission dite TTC : décision de Claude, option "
                "recommandée).")])

entree('.claude/rules/abonnements-formules.md', 55,
       "Point 1 : `tarifs_abonnement` tient le prix TTC de la commission, somme que Stripe retient, plus son prix HT.",
       paires=[("et le prix HT de la commission de chaque paiement en ligne ;",
                "et le prix TTC de la commission de chaque paiement en ligne, somme que Stripe retient ;")])

entree('.claude/rules/abonnements.md', 24,
       "Point 1 : la commission a, datée, son prix TTC par paiement, la somme que Stripe retient, plus un prix HT.",
       paires=[("et la commission de chaque paiement en ligne son prix HT par paiement,",
                "et la commission de chaque paiement en ligne son prix TTC par paiement, somme que Stripe retient (voir « Commission du "
                "paiement en ligne »),")])

entree('.claude/rules/abonnements.md', 50,
       "Point 5 et QW30-7 bis : l'avoir qui constate un remboursement de commission fait par l'éditeur chez Stripe est déjà remboursé : "
       "laisser un crédit ou le rembourser rendrait la somme une seconde fois. La commission gardée sur un paiement remboursé ou contesté "
       "reste sans avoir (décision de l'éditeur).",
       questions=['QW30-7 bis'],
       paires=[("ou remboursé par l'éditeur à la demande de la société (décision de Claude) ;",
                "ou remboursé par l'éditeur à la demande de la société (décision de Claude), hors l'avoir d'une commission que l'éditeur "
                "a remboursée chez Stripe, déjà remboursé, qui ne laisse ni crédit ni reste (voir « Commission du paiement en ligne ») "
                "(décision de Claude, option recommandée, QW30-7 bis) ;")])

entree('.claude/rules/abonnements.md', 85,
       "Point 5 : la note du virement d'un trop retenu disparaît avec sa marque et QW30-1 (tranchée par l'éditeur) ; l'avoir de PILIQI, "
       "déjà geste à deux, couvre l'avoir d'une commission remboursée chez Stripe (QW30-7 bis).",
       questions=['QW30-7 bis'],
       entier="- Gestes de l'éditeur sur l'abonnement : l'avoir de PILIQI, dont celui d'une commission remboursée chez Stripe (voir "
              "« Commission du paiement en ligne »), la suspension par l'éditeur, la mise en demeure qui la précède et sa levée se font "
              "dans son espace par deux opérateurs, la note d'un virement reçu par un seul ; la relance, la mise en demeure et la "
              "suspension pour impayé restent l'œuvre de la tâche des relances (voir « Administration de l'éditeur ») (avoir d'une "
              "commission remboursée : décision de Claude, option recommandée, QW30-7 bis ; le reste : décision de Claude).")

entree('.claude/rules/activites-et-limites.md', 42,
       "Décision de l'éditeur : le montant de la commission ne s'écrit que dans `commission-paiement-en-ligne.md` ; « 0,20 € HT » "
       "disparaît (point 10).",
       paires=[("avec la commission de PILIQI (0,20 € HT par paiement en ligne réussi, sauf forfait propre ; voir « Commission du "
                "paiement en ligne »).",
                "avec la commission de PILIQI (voir « Commission du paiement en ligne »).")])

entree('.claude/rules/paiements-et-avoirs.md', 38,
       "Décision de l'éditeur : commission TTC, TVA comprise, sans montant écrit ici (point 10) ; « 0,20 € HT … plus la TVA du "
       "territoire » disparaît.",
       paires=[("que sa commission (0,20 € HT, sauf forfait propre ; voir « Commission du paiement en ligne »), plus la TVA du "
                "territoire de l'établissement, que Stripe retient (décision de l'éditeur).",
                "que sa commission, TVA comprise, que Stripe retient (voir « Commission du paiement en ligne ») (décision de "
                "l'éditeur).")])

A = '.claude/rules/administration-de-l-editeur.md'
entree(A, 30,
       "Point 5 : la note du virement d'un trop retenu disparaît des gestes à deux, avec QW30-1 (tranchée) ; l'avoir de PILIQI, déjà geste "
       "à deux, comprend celui d'une commission remboursée chez Stripe (QW30-7 bis).",
       questions=['QW30-7 bis'],
       paires=[("avoir de PILIQI, liste d'adresses IP,",
                "avoir de PILIQI, dont celui d'une commission remboursée chez Stripe (voir « Commission du paiement en ligne »), liste "
                "d'adresses IP,"),
               ("remboursement d'un crédit, note du virement, fait hors de PILIQI, qui rend à une société un trop retenu de commission, "
                "ou de la part qu'un remboursement fait hors de PILIQI en a déjà rendue (voir « Commission du paiement en ligne », "
                "QW30-1), écriture,",
                "remboursement d'un crédit, écriture,")])

entree(A, 31,
       "Point 5 : plus d'entrée de trop retenu ; toute entrée de la commission se ferme par « Marquer traitée ».",
       paires=[("de la commission d'un paiement en ligne, hors celle d'un trop retenu, qui se ferme avec le passage de son en-tête à "
                "« rendu », le geste portant",
                "de la commission d'un paiement en ligne, le geste portant")])

entree(A, 32,
       "Point 1 : le forfait propre fixe le prix TTC de la commission, somme que Stripe retient, 0 € compris.",
       paires=[("et le prix HT de la commission de chaque paiement en ligne de cette société, 0 € compris ;",
                "et le prix TTC de la commission de chaque paiement en ligne de cette société, somme que Stripe retient, 0 € compris ;")])

entree(A, 46,
       "Points 1, 2 et 5 : colonnes « prix HT » et « somme rendue » enlevées, comme dans `commission-paiement-en-ligne.md` ; le reste à "
       "rendre d'un trop retenu et sa note disparaissent, avec « trop retenu » de la marque.",
       paires=[("référence PILIQI du paiement, prix HT, taux, somme retenue, somme rendue, état et numéro de sa facture",
                "référence PILIQI du paiement, taux, somme retenue, état et numéro de sa facture"),
               ("chaque lecture au journal de l'éditeur, le reste à rendre d'un trop retenu de ses factures des commissions, que dit la "
                "seule note de son virement ou de sa part rendue hors de PILIQI, et ce que disent",
                "chaque lecture au journal de l'éditeur, et ce que disent"),
               ("colonnes, fonction et trop retenu : décision de Claude, option recommandée",
                "colonnes et fonction : décision de Claude, option recommandée")])

entree(A, 73,
       "Point 5 : PILIQI ne rembourse plus de commission : la seconde clé perd « remboursements des commissions de PILIQI en écriture » ; "
       "la lecture des commissions et de leurs remboursements reste (détection). Le remboursement à la main d'une commission, que suppose "
       "la détection, se dit au tableau de bord de la plateforme.",
       paires=[("hors les commissions de PILIQI (`application_fee`) et leurs remboursements :",
                "hors les commissions de PILIQI (`application_fee`), leurs remboursements et le remboursement à la main d'une commission, "
                "que PILIQI constate par un avoir (voir « Commission du paiement en ligne ») :"),
               ("sessions de paiement en écriture, leur expiration comprise ; remboursements des commissions de PILIQI en écriture ; "
                "paiements,",
                "sessions de paiement en écriture, leur expiration comprise ; paiements,")])

entree(A, 91,
       "Point 5 : s'enlèvent les alertes du trop retenu (échec de trente jours, compte déconnecté, remboursement de PILIQI qui dépasse le "
       "reste), les renvois QW30-1 et QW30-5, l'entrée d'un trop retenu, sa fermeture liée à l'en-tête, le refus de « Marquer traitée » sur "
       "elle et leurs tests. Restent les entrées d'un remboursement fait hors de PILIQI (référence `fr_`), d'un écart, d'une commission "
       "sans passage et d'un paiement illisible, toutes closes par « Marquer traitée ».",
       paires=[("dont le remboursement d'un trop retenu de commission en échec depuis trente jours, bloqué par un compte Stripe déconnecté "
                "ou arrêté par un remboursement fait hors de PILIQI, ce remboursement lui-même, un remboursement de PILIQI qui dépasse le "
                "reste, et l'écart du rapprochement des commissions, commission sans passage et paiement illisible compris (voir "
                "« Commission du paiement en ligne », QW30-1, QW30-5 ; décision de Claude, option recommandée)",
                "dont le remboursement d'une commission fait hors de PILIQI et l'écart du rapprochement des commissions, commission sans "
                "passage et paiement illisible compris (voir « Commission du paiement en ligne » ; décision de Claude, option "
                "recommandée)"),
               (" : celle d'un trop retenu, la société de son en-tête et le numéro de la facture, jamais le reste à rendre, que seule lit "
                "la note de son virement ou de sa part rendue hors de PILIQI, dans le contexte de la société ; celle d'un remboursement "
                "fait hors de PILIQI, ou de PILIQI qui dépasse le reste, la société",
                " : celle d'un remboursement fait hors de PILIQI, la société"),
               ("sa nature et sa référence (uuid de l'en-tête du trop retenu, `fr_` ou `fee_`)",
                "sa nature et sa référence (`fr_` ou `fee_`)"),
               (" L'entrée d'un trop retenu se ferme dans la transaction qui fait passer son en-tête à « rendu », note des deux "
                "opérateurs ou remboursement de PILIQI noté, par cette même fonction, juste après l'en-tête et avant la commission et "
                "`commissions_mois` d'un remboursement noté, `commissions_mois` restant verrouillée en dernier, et jamais autrement, "
                "« Marquer traitée » se refusant sur elle ; chacune des autres se ferme par « Marquer traitée »",
                " Chacune se ferme par « Marquer traitée »"),
               (" ; l'entrée d'un trop retenu fermée dans la même transaction que le passage de son en-tête à « rendu », par une note et "
                "par un remboursement de PILIQI noté, jamais sans lui, encore ouverte après une note refusée ou partielle, la note "
                "suivante montrant le reste juste, et « Marquer traitée » refusé sur elle ; un remboursement de PILIQI déjà noté, revu "
                "par la relecture ou la notification, sans entrée ; chaque autre entrée close",
                " ; chaque entrée close")])

entree('.claude/rules/conservation-et-effacements.md', 48,
       "Point 5 : `trop_retenus_commissions` et `trop_retenus_mouvements` disparaissent ; les commissions et leurs totaux du mois restent "
       "gardés dix ans.",
       paires=[("leurs totaux du mois, le trop retenu de chaque facture des commissions et ses mouvements (`trop_retenus_commissions`, "
                "`trop_retenus_mouvements`), dix ans",
                "leurs totaux du mois, dix ans")])

entree('.claude/rules/demandes-repetees.md', 31,
       "Point 5 : les tentatives de remboursement d'un trop retenu, leurs clés d'idempotence, leurs métadonnées et le `fr_` qui dépasse le "
       "reste disparaissent avec QW30-1 et QW30-5 ; reste la protection de la détection (une entrée par `fr_`) et de son avoir (un seul "
       "par `fr_`, QW30-7 bis).",
       questions=['QW30-7 bis'],
       paires=[("; chaque tentative de remboursement d'un trop retenu de commission part, après la relecture chez Stripe de chaque "
                "commission de la facture, sous sa propre clé d'idempotence de Stripe (facture, commission, rang de la tentative), jamais "
                "celle d'une tentative passée, et chaque remboursement que PILIQI a fait chez Stripe, reconnu à l'uuid de l'en-tête du "
                "trop retenu dans ses métadonnées, se note une seule fois, unique par son identifiant, hors celui, pas encore noté, qui "
                "dépasse le reste de son en-tête, jamais noté, un remboursement fait hors de PILIQI ne se notant jamais comme un "
                "remboursement de PILIQI, la part qu'il a rendue se notant par deux opérateurs, sans son `fr_` (voir « Commission du "
                "paiement en ligne », QW30-1, QW30-5) (décision de Claude, option recommandée).",
                "; un remboursement de commission fait hors de PILIQI n'entre qu'une fois dans « À traiter », unique par son identifiant "
                "(`fr_`), et ne figure que sur un seul avoir de PILIQI, qui garde ce `fr_`, un avoir pouvant en porter plusieurs d'une même "
                "facture (voir « Commission du paiement en ligne », QW30-7 bis) "
                "(décision de Claude, option recommandée).")])

entree('.claude/rules/emails-audit-fichiers.md', 49,
       "Point 5 : plus de trop retenu ni de somme rendue au journal de la société ; s'y inscrit l'avoir d'une commission remboursée "
       "(QW30-7 bis).",
       questions=['QW30-7 bis'],
       paires=[("chaque facture des commissions émise, avec son trop retenu à rendre, et chaque somme rendue, chez Stripe, par virement "
                "ou hors de PILIQI (voir",
                "chaque facture des commissions émise et chaque avoir d'une commission remboursée chez Stripe (voir")])

I = '.claude/rules/integrations-et-paiement-en-ligne.md'
entree(I, 20,
       "Point 5 : un versement ne porte plus de trop retenu rendu ; il peut porter une commission que l'éditeur a remboursée à la main, "
       "que PILIQI reçoit pour que le versement tombe juste.",
       paires=[("par paiement, remboursement, contestation ou trop retenu de commission rendu qu'il porte",
                "par paiement, remboursement, contestation ou commission de PILIQI remboursée qu'il porte")])

entree(I, 21,
       "Point 5 : PILIQI ne rembourse plus rien sur le compte connecté ; « rembourser le trop retenu de cette commission » et « et trop "
       "retenu » de la marque s'enlèvent.",
       paires=[("; rembourser le trop retenu de cette commission ;", ";"),
               ("(commission et trop retenu dans la clause : décision de Claude, option recommandée)",
                "(commission dans la clause : décision de Claude, option recommandée)")])

entree(I, 24,
       "Point 6 : la case dit le prix TTC, le même pour chaque établissement ; « au prix HT …, plus la TVA du territoire de chaque "
       "établissement » s'enlève.",
       paires=[("au prix HT lu au moment de l'affichage, plus la TVA du territoire de chaque établissement (texte :",
                "à son prix TTC lu au moment de l'affichage, le même pour chaque établissement (texte :")])

entree(I, 39,
       "Points 1 et 4 : le passage fige le prix TTC, somme retenue, sans taux ; un nouveau taux de TVA ne fait plus expirer les passages.",
       paires=[("et la somme que Stripe retiendra pour la commission au prix HT et au taux de TVA de ce jour, figés sur le passage,",
                "et la somme que Stripe retiendra pour la commission, son prix TTC de ce jour, figé sur le passage,"),
               ("à la date d'effet d'un nouveau prix de la commission ou d'un nouveau taux de TVA, les passages encore ouverts expirent "
                "de même,",
                "à la date d'effet d'un nouveau prix de la commission, les passages encore ouverts expirent de même, un nouveau taux de "
                "TVA n'en changeant aucun,")])

entree(I, 48,
       "Points 5 et 8 : plus de trop retenu rendu dans un versement ni en `4711` ; une commission remboursée par l'éditeur y entre au "
       "crédit de `4711` jusqu'à son avoir (QW30-7 bis).",
       questions=['QW30-7 bis'],
       paires=[("commissions de PILIQI et trop retenus rendus)",
                "commissions de PILIQI et commissions remboursées par l'éditeur)"),
               ("jusqu'à sa facture du mois, le trop retenu, une fois rendu, la diminuant (décision",
                "jusqu'à sa facture du mois, et une commission remboursée par l'éditeur au crédit de `4711`, motif « Commission de "
                "PILIQI remboursée, avoir attendu », jusqu'à son avoir (décision")])

entree(I, 64,
       "Points 4 et 5 : les passages n'expirent plus à un nouveau taux ; les tentatives de remboursement d'un trop retenu disparaissent. "
       "Le rapprochement qui lit les événements `application_fee.refunded` reste.",
       paires=[("passages ouverts qui expirent à la date d'un nouveau prix ou d'un nouveau taux,",
                "passages ouverts qui expirent à la date d'un nouveau prix,"),
               ("la session de ce paiement, et chaque tentative de remboursement d'un trop retenu, première comprise, qui relit chez "
                "Stripe chaque commission de la facture), qui lisent",
                "la session de ce paiement), qui lisent")])

L = '.claude/rules/isolation-et-lectures.md'
entree(L, 79,
       "Point 5 : « et remboursement de leur trop retenu » s'enlève.",
       paires=[("facture des commissions du mois et remboursement de leur trop retenu,", "facture des commissions du mois,")])

entree(L, 81,
       "Points 1, 2 et 5 : colonnes « prix HT » et « somme rendue » enlevées, comme dans `commission-paiement-en-ligne.md` ; la note du "
       "virement d'un trop retenu disparaît ; le renvoi suit le nouveau titre « Remboursement fait hors de PILIQI ».",
       paires=[("référence PILIQI du paiement, prix HT, taux, somme retenue, somme rendue, état et numéro de sa facture",
                "référence PILIQI du paiement, taux, somme retenue, état et numéro de sa facture"),
               ("chaque lecture au journal de l'éditeur ; la note du virement qui rend un trop retenu de commission, ou de la part qu'un "
                "remboursement fait hors de PILIQI en a déjà rendue, procédure de l'éditeur qui pose le contexte de la seule société visée "
                "et n'écrit que ses tables du trop retenu et, par la seule fonction qui écrit une alerte de l'éditeur, la fin de son "
                "entrée de « À traiter », jamais `commissions_mois` ; l'entrée",
                "chaque lecture au journal de l'éditeur ; l'entrée"),
               ("(« Arrondi et trop retenu », « Rapprochement de chaque nuit »)",
                "(« Remboursement fait hors de PILIQI », « Rapprochement de chaque nuit »)")])

S = '.claude/rules/lois-a-relire-suite.md'
entree(S, 16,
       "Point 5 : PILIQI ne rembourse plus : s'enlèvent le remboursement d'une commission par l'API, ses métadonnées et les clés "
       "d'idempotence ; s'ajoute le remboursement à la main depuis le tableau de bord de la plateforme, que la détection suppose ; le renvoi "
       "suit le nouveau titre.",
       paires=[("remboursement d'une commission et ses métadonnées, clés d'idempotence (réponse rejouée, durée de garde), ",
                "remboursement d'une commission depuis le tableau de bord de la plateforme et sa notification, "),
               ("« Arrondi et trop retenu »", "« Remboursement fait hors de PILIQI »")])

entree(S, 18,
       "Points 2, 3, 4 et 7 : la remise d'une hausse du taux disparaît ; s'ajoutent les textes du calcul retenu (prix convenu TTC, prix "
       "unitaire HT à six décimales, BR-CO-10, BR-CO-17 et sa tolérance du profil EXTENDED-CTC-FR, BR-O-11, cadre S2, BR-FR-CO-09 et "
       "BR-CO-16) et la vérification, avant le code, du flux 1 et de SUPER PDP (QW30-6 bis). Changée en place : le lot 2 ajoute ses "
       "entrées en fin de fichier.",
       questions=['QW30-6 bis'],
       entier="- **W30-3** · CGI, ann. II, art. 242 nonies A, I, 8° et 11°, BOI-TVA-DECLA-30-20-20-10, § 210, 220 et 300 à 330, "
              "BOI-TVA-BASE-10-20-20, § 30, spécifications externes de la facturation électronique, paquet v3.3 publié sur impots.gouv.fr, "
              "annexe 7 « Règles de gestion » V2.0, et normes XP Z12-012 et XP Z12-014 (cas n° 2, facture déjà payée), ou les textes qui "
              "les reprennent : HT et TVA de chaque taux de la facture des commissions tirés de la somme TTC retenue, prix unitaire HT à "
              "six décimales, somme des lignes (BR-CO-10), BR-CO-17 et sa tolérance d'un centime par ligne dans le profil EXTENDED-CTC-FR "
              "(EXTCTCFR-BR-S-9), lignes avec et sans TVA sur une même facture (BR-O-11 et EXTCTCFR-BR-O-11), cadre S2 et montant de "
              "l'arrondi interdit sur une facture déjà payée (BR-FR-CO-09 et BR-CO-16), avoir déjà remboursé ; avant le code, établir que "
              "le portail public accepte au flux 1, où BR-CO-17 reste cochée, l'écart d'un centime d'un total sans HT exact, et que "
              "SUPER PDP émet ce profil (QW30-6 bis). Règles : `commission-paiement-en-ligne.md`, « Facture du mois », « HT et TVA tirés "
              "de la retenue » et « Remboursement fait hors de PILIQI ».")

entree(S, 20,
       "Point 8 et QW30-7 bis : l'expert-comptable vérifie aussi le HT et la TVA tirés de la somme retenue et la commission remboursée par "
       "l'éditeur, en `4711` jusqu'à son avoir.",
       questions=['QW30-7 bis'],
       paires=[("imputation de la commission par la société, date de l'écriture de la facture du mois,",
                "imputation de la commission par la société, son HT et sa TVA tirés de la somme retenue, date de l'écriture de la facture "
                "du mois,"),
               ("cas sans TVA déductible, à vérifier",
                "cas sans TVA déductible, commission remboursée par l'éditeur et son avoir, à vérifier")])

N = '.claude/rules/nouveau-piliqi.md'
entree(N, 31,
       "Point 5 : dans L83, « remboursement du trop retenu » devient ce qui se code à la place : la facture tirée de la retenue et l'avoir "
       "d'une commission remboursée.",
       paires=[("facture du mois et facture complémentaire, remboursement du trop retenu, rapprochement de chaque nuit",
                "facture du mois tirée de la retenue et facture complémentaire, avoir d'une commission remboursée, rapprochement de chaque "
                "nuit")])

entree(N, 42,
       "Points 5 et 6 : s'enlèvent la phrase du trop retenu, les entrées du trop retenu et d'un remboursement de PILIQI qui dépasse le "
       "reste, et la note du virement ; s'ajoute l'avoir d'une commission remboursée. Les textes de la bulle, de la case et de la page "
       "« Paiement en ligne » changent : leurs images restent attendues.",
       paires=[("la phrase du trop retenu de commission sur la page « Abonnement », les entrées du trop retenu, d'un remboursement fait "
                "hors de PILIQI, d'un remboursement de PILIQI qui dépasse le reste, d'une commission sans passage, d'un paiement illisible "
                "et d'un écart dans « À traiter » de l'éditeur, avec « Marquer traitée », et la note du virement ou de la part rendue hors "
                "de PILIQI par deux opérateurs :",
                "les entrées d'un remboursement fait hors de PILIQI, d'une commission sans passage, d'un paiement illisible et d'un écart "
                "dans « À traiter » de l'éditeur, avec « Marquer traitée », et l'avoir d'une commission remboursée, avec son PDF :")])

T = '.claude/rules/tables-de-la-base.md'
entree(T, 147,
       "Point 5 : s'enlèvent la fermeture de l'alerte d'un trop retenu liée à son en-tête, ses refus, sa concurrence, le `fr_` de PILIQI "
       "qui dépasse le reste (QW30-5) et leurs tests ; reste l'alerte unique par nature et référence, testée pour un remboursement fait "
       "hors de PILIQI vu deux fois.",
       passages=[(", la même fonction fermant l'alerte d'un trop retenu", "aucune somme changée (voir",
                  ", testé pour un remboursement fait hors de PILIQI vu par la notification puis par le rapprochement : une seule alerte "
                  "(voir")])

entree(T, 226,
       "Points 1 et 5 : le prix de la commission est TTC ; les tables du trop retenu et leur fiche « Tables du trop retenu » "
       "disparaissent.",
       paires=[("la commission HT de chaque paiement en ligne est une ligne datée de `tarifs_abonnement`, ou de `tarifs_propres` pour "
                "une société ; `commissions_paiement_en_ligne` (table de l'établissement), `commissions_mois`, `trop_retenus_commissions` "
                "et `trop_retenus_mouvements` (tables de la société) ont leur fiche de création dans « Commission du paiement en ligne », "
                "« Tables de la commission », « Tables du trop retenu » et « Base des tables de la commission » ;",
                "le prix TTC de la commission de chaque paiement en ligne est une ligne datée de `tarifs_abonnement`, ou de "
                "`tarifs_propres` pour une société ; `commissions_paiement_en_ligne` (table de l'établissement) et `commissions_mois` "
                "(table de la société) ont leur fiche de création dans « Commission du paiement en ligne », « Tables de la commission » "
                "et « Base des tables de la commission » ;")])

cles = [(e['fichier'], e['ligne']) for e in ENTREES]
assert len(cles) == len(set(cles))
with open(SORTIE, 'w', encoding='utf-8') as fh:
    json.dump(ENTREES, fh, ensure_ascii=False, indent=1)
print(len(ENTREES), 'entrées écrites dans', SORTIE)

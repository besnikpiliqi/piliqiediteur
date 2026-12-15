# Prépare et vérifie les lignes de règles proposées (QL1 à QL10, QL16).
# Lecture seule des règles ; écrit seulement regles-proposees.md à côté de ce fichier.
# Lancer : python3 -I preparer.py

import os
import sys

REGLES = "/home/user/piliqiediteur/.claude/rules"
ICI = os.path.dirname(os.path.abspath(__file__))
SORTIE = os.path.join(ICI, "regles-proposees.md")
LIMITE = 40000
D = "décision de Claude, option recommandée, 14/12/2026"


def lab(*qls):
    if len(qls) == 1:
        return "(" + D + ", " + qls[0] + ")"
    return "(" + D + ", " + ", ".join(qls[:-1]) + " et " + qls[-1] + ")"


# Chaque ajout : fichier, début exact de la ligne d'ancrage (sans son retrait), QL, lignes à coller.
AJOUTS = [
    # ---------------- documents-de-vente.md ----------------
    ("documents-de-vente.md",
     "En tête, l'établissement qui vend (nom, adresse, SIRET, coordonnées).",
     "QL5",
     [
         "      - Logo : l'établissement peut déposer un logo, imprimé en tête, à gauche de son nom, sur chaque PDF A4 de ce bloc et montré en tête de la page du lien d'un devis, jamais sur le ticket imprimé en 80 mm ni dans un e-mail ; il se règle dans les paramètres de l'établissement (« Factures et devis »), par qui peut les modifier, et se garde comme fichier reçu (voir « E-mails, journal d'audit, téléchargements, fichiers reçus ») ; donnée de l'établissement (`BelongsToEtablissement`), désignée par son uuid et contrôlée par `app:verifier-isolation` ; le PDF archivé à l'émission fige le logo du jour : un nouveau logo, ou son retrait, ne vaut que pour les documents émis ensuite, et la page du lien d'un devis montre celui du PDF envoyé, jamais le logo actuel " + lab("QL5") + ".",
     ]),
    ("documents-de-vente.md",
     "Devis : états, envoi, réponse du client, devis à un particulier, de dépannage, signé hors de l'établissement, et transformation d'un devis accepté",
     "QL1",
     [
         "  - Factures répétées : un modèle répété prépare, à chaque date prévue, le brouillon d'une facture qui revient (abonnement, entretien, forfait), que l'établissement relit puis émet ; aucune facture ne s'émet d'elle-même, et une période échue se facture au plus tard à sa fin (CGI, art. 289, I, 3) " + lab("QL1") + ".",
         "    - Le modèle est une donnée de l'établissement (`BelongsToEtablissement`), désignée par son uuid et contrôlée par `app:verifier-isolation` : un client identifié de l'établissement, jamais le client comptoir, visé par (etablissement_id, client_id) ; ses lignes, chaque produit, article fabriqué ou service visé par sa clé composée (etablissement_id, …) ; son rythme (mois, trimestre, semestre, année), son jour (du 1 au 28, ou le dernier du mois), sa première date et sa fin (aucune, une date ou un nombre de factures) ; la période de la prestation qu'il propose, à échoir ou échue, imprimée « du … au … » " + lab("QL1") + ".",
         "    - Le crée et le modifie qui peut émettre une facture dans l'établissement ; un prix de ligne différent de sa fiche, ou une remise, ne s'y fixe qu'avec l'autorisation « accorder des remises et fixer le prix d'un service » et garde son auteur ; sans prix fixé, chaque ligne prend le prix de sa fiche le jour du brouillon ; un vendeur ne voit que ses modèles, sauf avec « voir celles de toute l'équipe » " + lab("QL1") + ".",
         "    - Une tâche planifiée, chaque jour hors de 2 h à 3 h, depuis le contexte de chaque établissement et filtrée par lui, lit les modèles actifs sur un index partiel (etablissement_id, prochaine_date) et prépare le brouillon de chaque date prévue venue au calendrier de son territoire, jours manqués compris, la base n'en acceptant qu'un par (etablissement_id, modele_id, date prévue) ; elle relit le client et chaque fiche avant d'écrire, et ne prépare rien dans une société non validée ou en lecture seule, ni dans un établissement fermé " + lab("QL1") + ".",
         "    - Un modèle dont le client est archivé, anonymisé ou en « Utilisation limitée », ou dont une fiche est archivée ou retirée de la vente, ne prépare rien : l'« À faire » de l'établissement dit « Modèle répété à revoir » (voir « Vendeurs et tableau de bord ») " + lab("QL1") + ".",
         "    - Le brouillon, au nom de l'auteur du modèle, se relit, se modifie, se supprime et s'émet comme tout brouillon, calculé une seule fois à son émission ; la liste « À émettre » de l'établissement émet d'un geste un ou plusieurs brouillons choisis, chacun avec son jeton, comme les loyers d'un contrat (voir « Hébergement, chantiers et location », « Contrat de location ») ; un brouillon qui porte un prix fixé sur le modèle ne s'émet que par un compte qui a l'autorisation des remises, ce que la liste dit aux autres ; l'envoi au client se fait comme pour toute facture, jamais de lui-même " + lab("QL1") + ".",
     ]),
    ("documents-de-vente.md",
     "Documents d'un chantier (situations, retenue de garantie, mention de certification, assurance)",
     "QL7",
     [
         "  - Bon de livraison : depuis une facture émise ou un devis accepté qui porte des biens, « Imprimer un bon de livraison » imprime par le navigateur, sans appel au serveur, l'établissement, le client et son adresse, le numéro et la date du document d'origine, ses lignes de produits et d'articles fabriqués avec leurs quantités, sans prix, chaque quantité modifiable à l'écran jusqu'à celle du document, jamais au-delà, et la place de la date de réception, du nom et de la signature du client ; il n'a ni numéro ni valeur de facture, rien ne s'en garde et l'exemplaire signé reste sur papier ; l'aide rappelle que la facture d'une livraison s'émet dès qu'elle est faite (CGI, art. 289, I, 3) et que le stock sort à l'émission de la facture " + lab("QL7") + ".",
     ]),
    # ---------------- tableau-de-bord.md ----------------
    ("tableau-de-bord.md",
     "y entrent aussi, pour le propriétaire, les responsables de l'établissement et les comptes autorisés à ajuster le stock",
     "QL1",
     [
         "    - y entre aussi, dès sa date prévue, chaque modèle répété qui n'a pas pu préparer son brouillon, « Modèle répété à revoir », avec sa raison, pour qui peut le modifier, dans l'« À faire » de l'établissement seulement ; un brouillon préparé par un modèle y entre comme tout brouillon (voir « Documents de vente », « Factures répétées ») " + lab("QL1") + " ;",
     ]),
    # ---------------- catalogue.md ----------------
    ("catalogue.md",
     "Chaque taille et chaque couleur d'un même modèle est une fiche de produit à part",
     "QL2",
     [
         "  - Déclinaisons : un modèle de l'établissement regroupe les fiches de produit qui ne diffèrent que par leur taille et leur couleur ; chaque déclinaison reste une fiche à part entière (référence, code-barres, prix, stock, seuil, mouvements) et vise son modèle par (etablissement_id, modele_id) ; le modèle, donnée de l'établissement (`BelongsToEtablissement`), désignée par son uuid et contrôlée par `app:verifier-isolation`, n'a ni prix, ni stock, ni TVA : il sert seulement à grouper la liste des produits, à chercher, à saisir les quantités en grille (taille × couleur) dans une facture d'achat, un inventaire d'ouverture et une fiche de comptage, à imprimer les étiquettes et à choisir la déclinaison à la caisse ; une déclinaison suivie en stock ne naît que de la validation de la facture d'achat, de l'inventaire d'ouverture ou du livre de police qui la porte, chaque case remplie de la grille y étant une ligne ; une fiche existante se rattache à un modèle ou s'en détache sans rien changer de ses documents ni de son stock " + lab("QL2") + ".",
     ]),
    ("catalogue.md",
     "Étiquettes de prix (décision de Claude, option recommandée, 13/12/2026)",
     "QL8",
     [
         "  - Remise de fidélité : dans les formules qui l'ont (voir « Abonnements »), l'établissement fixe dans ses paramètres « Prix de vente » un seuil en euros HT et un pourcentage, réglage daté, en ajout seul, donnée de l'établissement ; quand le cumul HT des ventes d'un client identifié, net des avoirs, lu dans `totaux_clients_jour` par (etablissement_id, client_id) depuis le lendemain de sa dernière vente qui a porté une remise de fidélité, à défaut depuis la date d'effet du réglage, atteint le seuil, la caisse et la nouvelle facture proposent ce pourcentage en remise sur le total, marquée « Fidélité » sur le document (voir « Prix et TVA des ventes ») ; seul un compte qui a l'autorisation « accorder des remises et fixer le prix d'un service » l'applique, d'un geste, et le seuil de revente à perte avertit sans refuser ; ni points, ni carte, ni bon d'achat, rien sur la fiche du client, et la remise faite ne se recalcule jamais (CGI, art. 267, II, 1° ; BOI-TVA-BASE-10-10-30) " + lab("QL8") + ".",
     ]),
    # ---------------- prix-et-tva-des-achats.md ----------------
    ("prix-et-tva-des-achats.md",
     "« Escompte déduit sur la facture » : un escompte que la facture du fournisseur a déjà déduit",
     "QL3",
     [
         "  - Échéance et paiement d'un achat : une facture d'achat porte, facultative, la date d'échéance qu'écrit la facture du fournisseur ; son restant à payer part de ce que demande la facture du fournisseur (son TTC, ou son HT quand la TVA est autoliquidée), net de ses avoirs fournisseur, et baisse à chaque opération de banque qui lui est affectée (voir « Comptabilité de la société », « Banque ») ; à zéro, elle est « Payée le … » ; « Noter le paiement » (date, mode), par qui peut valider une facture d'achat dans l'établissement, la dit payée sans écriture ni lettrage et se retire tant qu'aucune opération de banque ne l'a confirmée ; ni l'un ni l'autre ne touche à la pièce ni à ses montants " + lab("QL3") + ".",
     ]),
    # ---------------- achats-et-stock.md ----------------
    ("achats-et-stock.md",
     "Une facture d'achat reçue automatiquement ne se modifie jamais",
     "QL4",
     [
         "  - Commande au fournisseur : dans un établissement « Revente d'articles », qui peut créer une facture d'achat prépare une commande, donnée de l'établissement désignée par son uuid : un fournisseur de la société, visé par (societe_id, fournisseur_id), des lignes de produits visés par (etablissement_id, produit_id) ou libres, leurs quantités et un PU HT indicatif ; dans les formules qui l'ont (voir « Abonnements »), « Proposer depuis le stock bas » propose, pour chaque produit de l'établissement qui a ce fournisseur (celui de son dernier achat validé), ses ventes des 28 jours qui finissent la veille, lues dans `totaux_produits_jour`, plus son seuil, moins son stock et ses quantités commandées non reçues, si c'est positif ; l'envoi, refusé pour un fournisseur archivé, lui donne un numéro de la série « BC » de l'établissement et de l'année, garde son PDF dix ans et part par e-mail ; elle est brouillon, envoyée, reçue en partie, reçue ou annulée, selon les quantités que reprennent les achats validés, et ne fait ni stock, ni TVA, ni écriture, ni total ; « Reprendre une commande » remplit une facture d'achat de ses lignes non reçues, chaque ligne d'achat visant la sienne par (etablissement_id, ligne_commande_id), et recopie son numéro dans le champ du bon de commande ; ses tables sont contrôlées par `app:verifier-isolation` " + lab("QL4") + ".",
     ]),
    # ---------------- comptabilite.md ----------------
    ("comptabilite.md",
     "charge validée : le compte de son type (table datée des types de charge)",
     "QL6",
     [
         "  - indemnités kilométriques validées : `6251` au débit, sans TVA déductible faute de facture (CGI, art. 271, II, 1, a), `4216` au crédit, comme toute note de frais (voir « Charges et TVA », « Indemnités kilométriques ») " + lab("QL6") + " ;",
     ]),
    ("comptabilite.md",
     "Si le paiement en ligne est accepté (voir « Intégrations et paiement en ligne »), une opération se propose aussi contre un versement",
     "QL3",
     [
         "    - Une opération se propose aussi contre une facture d'achat validée et son restant à payer, d'un établissement de la portée de la personne où elle voit les achats ; son affectation écrit `401` du fournisseur au débit contre le compte de la banque, se lettre avec la facture et baisse ce restant (voir « Prix et TVA des achats », « Échéance et paiement d'un achat ») " + lab("QL3") + ".",
     ]),
    ("comptabilite.md",
     "La page « Trésorerie », pour qui voit les finances de la société",
     "QL3",
     [
         "  - Son onglet « Semaines à venir », dans les formules qui l'ont (voir « Abonnements »), montre treize semaines du lundi au dimanche, la semaine en cours d'abord, sans aucun montant saisi à la main : au départ, le solde du dernier relevé importé, les espèces des caisses et les remises de carte non créditées, et, sans relevé, aucune courbe ; en entrée, les factures à encaisser à leur échéance, lues dans `totaux_a_encaisser` ; en sortie, les factures d'achat à payer à leur échéance, lues sur l'index partiel (etablissement_id, echeance_le) des achats non payés, celles sans échéance en une ligne à part, les charges à leur date de paiement à venir et les échéances connues de la page ; ce qui est en retard compte dans la semaine en cours ; chaque montant ne vient que des établissements de la portée de la personne où elle voit ces documents " + lab("QL3") + ".",
     ]),
    # ---------------- charges-et-tva.md ----------------
    ("charges-et-tva.md",
     "Une société suspendue, résiliée, révoquée ou close ne fait plus que consulter ses charges",
     "QL6",
     [
         "  - Indemnités kilométriques : un compte de la société qui se déplace pour elle avec un véhicule personnel, ni acheté ni loué par la société, dépose un trajet comme une note de frais, sous « Charges : déposer mes notes de frais » ou « Charges : ajouter » ; sa charge prend le type « Indemnités kilométriques » de la liste de PILIQI, sans TVA, et suit le circuit de toute charge (CGI, annexe IV, art. 6 B ; BOI-BAREME-000001) " + lab("QL6") + ".",
         "    - Véhicule : « Mes véhicules », dans le profil, garde pour le compte le type (automobile, deux-roues de plus de 50 cm³, cyclomoteur), la puissance administrative, « 100 % électrique » ou non, l'immatriculation et la carte grise, exigée pour valider un trajet ; donnée de la société (`BelongsToSociete`), il vise son compte par (societe_id, user_id) et se désigne par son uuid ; un véhicule qui porte un trajet validé ne change plus, un nouveau le remplace ; ni un compte du cabinet ni l'expert-comptable déclaré n'en ont, et le propriétaire d'une entreprise individuelle n'en déclare pas pour lui-même " + lab("QL6") + ".",
         "    - Trajet : date, départ, arrivée, motif, aller et retour ou non, kilomètres entiers et véhicule, visé par (societe_id, vehicule_id), sa charge par (societe_id, charge_id) ; sa pièce est l'état du trajet établi par PILIQI (trajet, kilomètres, barème, calcul) avec la carte grise du véhicule ; avant son premier trajet de l'année, le compte saisit les kilomètres de ce véhicule déjà indemnisés cette année hors de PILIQI, figés ensuite ; un vendeur ne voit que ses véhicules et ses trajets ; les tables sont contrôlées par `app:verifier-isolation` " + lab("QL6") + ".",
         "    - Montant, calculé une seule fois, à la validation : B(cumul après le trajet) − B(cumul avant), au dernier barème publié à la date du trajet, chaque B arrondi au centime le plus proche ; le cumul compte les kilomètres de l'année civile du compte pour ce véhicule, ceux saisis hors de PILIQI compris, dans l'ordre des validations, sous verrou, sans ceux d'un trajet extourné ; pour un véhicule 100 % électrique, B est majoré de 20 % avant l'arrondi ; exemple, 5 CV thermique, 4 800 km déjà indemnisés, trajet de 320 km : 3 222,84 € − 3 052,80 € = 170,04 € " + lab("QL6") + ".",
         "    - « Corriger » un trajet validé l'extourne et crée un trajet nouveau, comme pour toute charge, sans recalculer les trajets validés après lui ; l'état annuel des trajets d'un compte et d'un véhicule montre, sans rien recalculer, l'écart entre leur total et le barème appliqué aux kilomètres de l'année, que la société règle avec son comptable " + lab("QL6") + ".",
     ]),
    # ---------------- connexion-et-securite.md ----------------
    ("connexion-et-securite.md",
     "« Télécharger mes données », dans le profil",
     "QL6",
     [
         "    - « Mes véhicules », dans le profil, et les trajets du compte entrent aussi dans ce téléchargement (voir « Charges et TVA », « Indemnités kilométriques ») " + lab("QL6") + ".",
     ]),
    # ---------------- outillage.md ----------------
    ("outillage.md",
     "Ils tiennent aussi le calendrier fiscal, par millésime",
     "QL6",
     [
         "    - Ils tiennent aussi le barème kilométrique, par date de publication : pour chaque type de véhicule et chaque puissance, les tranches de distance, leurs coefficients et leurs sommes fixes, et la majoration de 20 % des véhicules 100 % électriques, avec la source (CGI, annexe IV, art. 6 B ; BOI-BAREME-000001) ; un barème publié ne change plus, et un trajet prend le dernier publié à sa date, copié dans son calcul " + lab("QL6") + ".",
     ]),
    # ---------------- isolation-et-lectures.md ----------------
    ("isolation-et-lectures.md",
     "Le calendrier fiscal des déclarations est aussi un référentiel du site",
     "QL6",
     [
         "  - Le barème kilométrique est aussi un référentiel du site : celui qu'applique un trajet se copie dans son calcul, sans clé vers lui (voir « Charges et TVA », « Indemnités kilométriques ») " + lab("QL6") + ".",
     ]),
    # ---------------- isolation-espace-de-la-societe.md ----------------
    ("isolation-espace-de-la-societe.md",
     "Dans l'espace de la société, l'écran « Achats et dépenses » ne réunit que ce que la personne voit déjà",
     "QL3",
     [
         "  - Dans l'espace de la société, pour qui y voit la banque (voir plus haut), une opération se propose aussi contre une facture d'achat validée et son restant à payer (numéro, date, établissement, fournisseur tel qu'il est écrit sur la pièce, TTC, échéance), seulement d'un établissement de sa portée où elle voit les achats, et pour le cabinet lié et l'expert-comptable déclaré d'un établissement où la case « Factures d'achat : voir » leur est accordée, lue par une requête filtrée par ces établissements et limitée aux colonnes nommées, chaque proposition menant à l'achat dans son établissement ; l'onglet « Semaines à venir » de la « Trésorerie » ne lit, pour qui voit les finances, que des montants par semaine, sans nom ni numéro, dans `totaux_a_encaisser`, l'index des achats à payer, les charges qu'il voit et les échéances de la page, des seuls établissements de sa portée où il voit ces documents (voir « Comptabilité de la société ») " + lab("QL3") + ".",
     ]),
    # ---------------- ecrans.md ----------------
    ("ecrans.md",
     "Le lien « Aide » du pied ouvre la page publique « Aide et contact »",
     "QL9",
     [
         "    - « Aide et contact » mène à l'aide de PILIQI : une page publique par geste, rangée comme les menus, servie par PILIQI, sans traceur, avec une recherche faite dans le navigateur, sans appel au serveur ; elle ne montre ni droits ni rôles, seulement des textes (voir « Le nouveau PILIQI : la maquette et le cahier »), et chaque page est une idée numérotée que l'éditeur accepte avant sa mise en ligne ; une bulle « i » d'un écran peut finir par « En savoir plus », qui ouvre sa page d'aide dans un nouvel onglet, sans rien transmettre de la page d'où l'on vient " + lab("QL9") + ".",
     ]),
    ("ecrans.md",
     "il reçoit ce qui lui manque : « Votre profil », qui ouvre le profil du compte",
     "QL10",
     [
         "    - Dans les trois espaces, « Écrire à l'éditeur » suit « Aide et contact » : elle ouvre la messagerie de l'appareil vers l'adresse e-mail de la page « Aide et contact », le sujet ne portant que le nom de la société, sans appel au serveur ni aucune donnée d'un établissement, d'un document ou d'un compte ; le menu de l'éditeur ne l'a pas " + lab("QL10") + ".",
     ]),
    # ---------------- devis.md ----------------
    ("devis.md",
     "Il y lit le devis en entier, avec tout ce que son PDF imprime",
     "QL16",
     [
         "    - La première visite d'un lien encore valide écrit, côté serveur, « Lien ouvert le JJ/MM/AAAA à HH:MM » sur la ligne de son envoi, une seule fois, la base n'écrivant que si la date est vide, dans l'établissement que désigne le lien, sans adresse IP, ni navigateur, ni traceur, ni pixel dans l'e-mail (loi n° 78-17 du 06/01/1978, art. 82) ; la fiche du devis le montre à qui la voit, avec une bulle « i » qui dit que la messagerie du client peut ouvrir le lien avant lui, et un lien jamais ouvert dit « Lien pas encore ouvert » " + lab("QL16") + ".",
     ]),
    # ---------------- emails-audit-fichiers.md ----------------
    ("emails-audit-fichiers.md",
     "Sont aussi des fichiers reçus, contrôlés de même, les pièces d'une fiche de stock",
     "QL5",
     [
         "  - Est aussi un fichier reçu, contrôlé de même, le logo d'un établissement : PNG ou JPEG seulement, jamais un SVG, 1 Mo au plus, réenregistré sans ses métadonnées dans une copie nettoyée qui seule s'imprime et s'affiche, servie par PILIQI comme celle d'une photo ; il se garde dix ans dès qu'un document émis le porte (voir « Documents de vente », « Logo ») " + lab("QL5") + ".",
         "  - Est aussi un fichier reçu, contrôlé de même, la carte grise d'un véhicule, pièce de chacun de ses trajets (voir « Charges et TVA », « Indemnités kilométriques ») " + lab("QL6") + ".",
     ]),
    # ---------------- demandes-repetees.md ----------------
    ("demandes-repetees.md",
     "Portent aussi chacun leur jeton unique, lié au contenu de la demande, et s'inscrivent au journal d'audit de la société : ajouter, changer ou retirer le moyen de paiement de l'abonnement",
     "QL1",
     [
         "  - Portent aussi chacun leur jeton unique, lié au contenu de la demande, et s'inscrivent au journal d'audit de la société : la création, la modification, la suspension et l'arrêt d'un modèle répété, la préparation de son brouillon étant protégée par l'unicité de sa date prévue et chaque émission depuis « À émettre » portant celui de son émission ; le rattachement d'une fiche à un modèle de déclinaisons et son détachement, une grille portant celui du document qui la reçoit ; « Noter le paiement » d'une facture d'achat et son retrait ; la création, l'envoi, l'annulation et la reprise d'une commande au fournisseur ; le dépôt et le retrait du logo d'un établissement ; l'ajout et le remplacement d'un véhicule et le dépôt d'un trajet ; le réglage de la remise de fidélité, la remise appliquée portant celui de la vente ; « Lien ouvert le … » est protégé par son état " + lab("QL1", "QL2", "QL3", "QL4", "QL5", "QL6", "QL8", "QL16") + ".",
     ]),
]

MOTS_INTERDITS = ["API", "webhook", "Webhook", "connecteur", "OCR", "reconnaissance de texte"]


def sans_puce(ligne):
    l = ligne.lstrip(" ")
    return l[2:] if l.startswith("- ") else l


def retrait(ligne):
    return len(ligne) - len(ligne.lstrip(" "))


def verifier_et_appliquer():
    erreurs = []
    par_fichier = {}
    for fichier, ancre, ql, lignes in AJOUTS:
        par_fichier.setdefault(fichier, []).append((ancre, ql, lignes))
    resultats = {}
    for fichier, ajouts in par_fichier.items():
        chemin = os.path.join(REGLES, fichier)
        with open(chemin, encoding="utf-8") as f:
            texte = f.read()
        avant = len(texte)
        avant_o = len(texte.encode("utf-8"))
        orig = texte.split("\n")
        inserer = {}
        details = []
        for ancre, ql, lignes in ajouts:
            trouves = [i for i, l in enumerate(orig) if sans_puce(l).startswith(ancre)]
            if len(trouves) != 1:
                erreurs.append("%s : ancre trouvée %d fois : %s" % (fichier, len(trouves), ancre[:60]))
                continue
            i = trouves[0]
            r_ancre = retrait(orig[i])
            r_new = retrait(lignes[0])
            suivante = orig[i + 1] if i + 1 < len(orig) else ""
            r_suiv = retrait(suivante) if suivante.strip() else 0
            if r_new > r_ancre + 2:
                erreurs.append("%s : retrait %d trop grand après une ligne de retrait %d" % (fichier, r_new, r_ancre))
            if suivante.strip() and r_suiv > r_new:
                erreurs.append("%s : la ligne qui suit l'ancre (retrait %d) deviendrait enfant de la nouvelle (retrait %d)" % (fichier, r_suiv, r_new))
            for l in lignes:
                if not (l.endswith(")" + ".") or l.endswith(") ;")):
                    erreurs.append("%s : fin de ligne inattendue : %s" % (fichier, l[-40:]))
                if D not in l[-160:]:
                    erreurs.append("%s : étiquette absente : %s" % (fichier, l[:50]))
                for m in MOTS_INTERDITS:
                    if m in l:
                        erreurs.append("%s : mot écarté « %s » dans : %s" % (fichier, m, l[:60]))
                if "\n" in l:
                    erreurs.append("%s : saut de ligne dans une ligne" % fichier)
            inserer.setdefault(i, []).extend(lignes)
            details.append((i + 1, orig[i], ql, lignes, r_ancre, r_suiv))
        nouv = []
        for i, l in enumerate(orig):
            nouv.append(l)
            if i in inserer:
                nouv.extend(inserer[i])
        apres = len("\n".join(nouv))
        apres_o = len("\n".join(nouv).encode("utf-8"))
        ajoutes = sum(len(x[3]) for x in details)
        resultats[fichier] = (avant, apres, ajoutes, details, avant_o, apres_o)
        if apres_o >= LIMITE:
            erreurs.append("%s : %d octets après ajout, au-delà de %d" % (fichier, apres_o, LIMITE))
    return resultats, erreurs


ORDRE = [
    "documents-de-vente.md", "tableau-de-bord.md", "catalogue.md", "prix-et-tva-des-achats.md",
    "achats-et-stock.md", "comptabilite.md", "charges-et-tva.md", "connexion-et-securite.md",
    "outillage.md", "isolation-et-lectures.md", "isolation-espace-de-la-societe.md", "ecrans.md",
    "devis.md", "emails-audit-fichiers.md", "demandes-repetees.md",
]

INTRO = """# Lignes de règles proposées (QL1 à QL10 et QL16, option a)

Préparé le 15/12/2026 pour Claude, développeur de PILIQI. Rien n'est écrit dans les règles : chaque ligne est prête à coller. Ce fichier est produit par `preparer.py` (même dossier, `python3 -I preparer.py`), qui contrôle chaque ancre, chaque retrait et chaque compte de caractères sur l'état des règles au commit 7fa07931.

## Comment coller

- L'endroit est le début exact de la ligne existante juste après laquelle la ligne se colle (son numéro au commit 7fa07931 est donné en plus ; le texte fait foi). Quand une ancre reçoit plusieurs lignes, elles se collent dans l'ordre donné.
- Le retrait de chaque ligne est celui de ses voisines : une ligne ne coupe jamais une ligne de ses enfants. Le script le vérifie.
- Chaque ligne finit par « (décision de Claude, option recommandée, 14/12/2026, QLn) », suivie du point de la phrase, ou de « ; » dans une liste dont les lignes finissent par « ; » (`tableau-de-bord.md` l. 21, `comptabilite.md` l. 47), comme les lignes voisines.
- Aucune ligne existante ne se réécrit. `societe-et-etablissements.md`, `activites-et-limites.md`, `cabinets.md` et `cabinet-hors-des-etablissements.md` ne reçoivent rien.
- Aucune ligne ne parle des fonctions que l'éditeur a refusées le 15/12/2026. Les questions de Stripe (QP1 à QP3) ne sont pas touchées.
- Les jetons vont dans `demandes-repetees.md`, où vivent depuis le 15/12/2026 toutes les lignes « Portent aussi chacun leur jeton unique ».

## Ce qui n'est pas écrit, et pourquoi

- `developpement.md` (39 482 caractères, reste 518) ne reçoit rien. Les points de chaque donnée nouvelle (ce qu'elle lit et écrit, sa portée, ses clés composées, son uuid, son contrôle par `app:verifier-isolation`, ses index) sont écrits dans la ligne de son thème, comme le font les lignes voisines (`isolation-et-lectures.md`, `achats-et-stock.md`, `hebergement-chantiers-location.md`).
- `prix-et-tva.md` (39 748 caractères, reste 252) ne reçoit rien. Pour QL8, ses règles sont vérifiées : l. 36 (une remise sous le seuil de revente à perte avertit sans refuser), l. 65 (une remise exige l'autorisation « accorder des remises et fixer le prix d'un service », décision de l'éditeur), l. 72 (une vente se calcule une seule fois), l. 74 (remise sur le total répartie ligne par ligne). La ligne de QL8, dans `catalogue.md`, suit ces quatre lignes. Le renvoi prévu dans `prix-et-tva.md` est abandonné, faute de place.
- QL1 : un prix fixé sur le modèle suit `prix-et-tva.md` l. 65 et l. 70 : il ne se fixe et ne s'émet qu'avec l'autorisation des remises.
- QL3 : `comptabilite.md` l. 91 et la ligne de la banque de `isolation-espace-de-la-societe.md` ne se réécrivent pas ; la proposition contre une facture d'achat y est une ligne nouvelle.
- QL6 : `comptabilite.md` l. 47 (`4216` au crédit d'une note de frais) ne se réécrit pas ; le compte du propriétaire non salarié et de l'entrepreneur individuel est soumis à l'éditeur (`a-soumettre.md`).
- QL10 : `ecrans.md` l. 73 (« il garde ses entrées et leur ordre ») et l. 77 (le menu de l'éditeur n'a ni « Aide et contact » ni « Informations légales ») sont suivies : l'entrée s'ajoute après « Aide et contact », hors de l'espace de l'éditeur.
- QL9 : `nouveau-piliqi.md` l. 27 (idées numérotées, rien sans le oui de l'éditeur) et la décision de l'éditeur du 14/12/2026 (« Site public : il n'a ni droits ni rôles à montrer, seulement des textes ») sont suivies.
- Les formules : `abonnements.md` l. 33 met déjà les semaines à venir de la « Trésorerie », les quantités proposées depuis le stock bas et la remise de fidélité dans l'Étendue et la Complète, le reste dans chaque formule ; les lignes renvoient à « Abonnements » sans répéter la liste.

## Lois lues

- QL6 : CGI, annexe IV, art. 6 B (barème, majoration de 20 % des véhicules 100 % électriques) ; BOFiP BOI-BAREME-000001 (version du 20/07/2023) et impots.gouv.fr, « Frais de transport » (barèmes de la voiture, des deux-roues de plus de 50 cm³ et des cyclomoteurs) ; CGI, art. 271, II, 1, a (pas de déduction de TVA sans facture). Légifrance refuse la lecture automatique (403) : les articles sont cités par leur référence.
- QL8 : CGI, art. 267, II, 1° (les remises acquises et chiffrées hors de la base de la TVA) ; BOFiP BOI-TVA-BASE-10-10-30.
- QL1 et QL7 : CGI, art. 289, I, 3 (facture émise dès la livraison ou la prestation ; facture périodique d'un mois civil, au plus tard à sa fin).
- QL16 : loi n° 78-17 du 06/01/1978, art. 82 (aucun traceur sans consentement : pas de pixel ; la date est écrite par le serveur à la visite).
- QL2, QL3, QL4, QL5, QL9, QL10 : aucune obligation de la loi ne les touche ; QL3 ne change aucun montant enregistré.
"""


def ecrire(resultats, erreurs):
    out = [INTRO]
    out.append("## Comptes avant et après les ajouts\n")
    out.append("Dans le shell de PILIQI, sans locale, `wc -m` compte les octets, plus nombreux que les caractères (un « é » vaut deux octets). Les deux comptes sont donnés ; le plus sévère, en octets, reste sous 40 000 pour chaque fichier.\n")
    out.append("| Fichier | Octets avant (`wc -m`) | Octets après | Reste | Caractères avant | Caractères après | Lignes ajoutées |")
    out.append("|---|---|---|---|---|---|---|")
    total = 0
    for f in ORDRE:
        a, b, n, _, ao, bo = resultats[f]
        total += n
        out.append("| `%s` | %d | %d | %d | %d | %d | %d |" % (f, ao, bo, LIMITE - bo, a, b, n))
    out.append("| Total | | | | | | %d |" % total)
    out.append("")
    out.append("Contrôles du script : " + ("aucune erreur." if not erreurs else "ERREURS : " + " / ".join(erreurs)))
    out.append("")
    out.append("## Lignes, fichier par fichier\n")
    for f in ORDRE:
        a, b, n, details, ao, bo = resultats[f]
        out.append("### `%s` (%d → %d octets, %d → %d caractères)\n" % (f, ao, bo, a, b))
        for num, ligne_ancre, ql, lignes, r_ancre, r_suiv in details:
            debut = sans_puce(ligne_ancre)
            debut = debut[:140] + ("…" if len(debut) > 140 else "")
            out.append("**%s** — après la ligne %d, qui commence par :\n" % (ql, num))
            out.append("> " + debut + "\n")
            out.append("Texte exact à coller (%d ligne%s, retrait compris) :\n" % (len(lignes), "s" if len(lignes) > 1 else ""))
            out.append("```text")
            out.extend(lignes)
            out.append("```\n")
    with open(SORTIE, "w", encoding="utf-8") as fo:
        fo.write("\n".join(out) + "\n")


if __name__ == "__main__":
    res, err = verifier_et_appliquer()
    for f in ORDRE:
        a, b, n, d, ao, bo = res[f]
        print("%-36s octets %6d -> %6d  reste %5d | car. %6d -> %6d  (+%d lignes)" % (f, ao, bo, LIMITE - bo, a, b, n))
    if err:
        print("ERREURS :")
        for e in err:
            print(" -", e)
    ecrire(res, err)
    sys.exit(1 if err else 0)

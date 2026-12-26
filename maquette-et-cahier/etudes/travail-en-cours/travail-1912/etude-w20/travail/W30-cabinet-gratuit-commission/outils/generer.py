# -*- coding: utf-8 -*-
# Produit le releve W30 et controle chaque reference (ligne existante, mot attendu). Lecture seule hors du dossier W30.
import os, re, sys

S = "/tmp/claude-0/s/776445562285/scratchpad"
CAH = S + "/maquette/maquette-et-cahier/cahier"
ETU = S + "/etude-w20/travail/W28-abonnement"
SORTIE = S + "/etude-w20/travail/W30-cabinet-gratuit-commission/releve-cahier-plan-etude.md"

cache, erreurs = {}, []
compte = {"cahier (hors 6 et 7)": 0, "cahiers 6 et 7 (geles)": 0, "plan": 0, "etude W28": 0}

def lignes(chemin):
    if chemin not in cache:
        with open(chemin, encoding="utf-8") as f:
            cache[chemin] = f.read().split("\n")
    return cache[chemin]

def verifier(chemin, n, mot):
    l = lignes(chemin)
    if n > len(l) or not re.search(mot, l[n - 1], re.I):
        erreurs.append("%s:%d ne contient pas %r" % (chemin, n, mot))

# Lignes que le lot W29 releve aussi (releve-cahier-et-plan.md et releve-regles.md de W29).
W29 = {("4-a-faire-verifier-par-un-professionnel.md", 10257), ("2-base-de-donnees/liens_paiement.md", 67),
       ("4-a-faire-verifier-par-un-professionnel.md", 9810), ("5-plan-de-construction.md", 28),
       ("5-plan-de-construction.md", 722)}
W29 |= {("5-plan-de-construction.md", n) for n in (345, 461, 476, 615, 820, 823, 1145, 1179, 1180, 1201, 1206, 1213, 1251, 1330, 1563, 1568, 1715, 3088, 3123, 3472, 5342, 5353, 5415, 5420, 5433)}

def tableau(out, fichier, entrees, categorie="cahier (hors 6 et 7)", racine=CAH):
    out.append("### `%s`" % fichier)
    out.append("")
    out.append("| Ligne | Ce que dit le texte | Ce qui change | Lot | W29 |")
    out.append("|---|---|---|---|---|")
    for n, mot, dit, change, lot in entrees:
        verifier(racine + "/" + fichier, n, mot)
        compte[categorie] += 1
        out.append("| %d | %s | %s | %s | %s |" % (n, dit, change, lot, "OUI" if (fichier, n) in W29 else ""))
    out.append("")

o = []
o.append("# W30 : relevé dans le cahier, le plan et l'étude du cabinet (décision de l'éditeur du 23/12)")
o.append("")
o.append("Relevé seulement : rien n'est modifié, Claude décidera. Source de la décision : `etude-w20/travail/W28-abonnement/decision-editeur-23-12-gratuit-et-commission.md`.")
o.append("")
o.append("- **C** : commission de PILIQI de 0,20 € HT par paiement réussi par Stripe ; **F** : « Paiement par lien » sort de la carte et entre au forfait ; **G** : cabinet gratuit pour toujours s'il a invité au moins un client, société abonnée.")
o.append("- « Lot » : lot du plan de construction. « W29 : OUI » : la même ligne figure au relevé du lot W29 (propriétaire qui vend).")
o.append("- Chemins du cahier : sous `maquette/maquette-et-cahier/cahier/` ; chaque numéro de ligne a été contrôlé par `outils/generer.py`.")
o.append("")
o.append("## 0. À savoir avant d'écrire")
o.append("")
o.append("1. **Le cahier n'a pas encore reçu la carte.** Il parle toujours des quatre formules et de `formules_abonnement`. La réécriture attendue est dans `etude-w20/travail/carte/releve-plan-et-tables.md` (F-09, T-03, T-04, T-06, T-07, T-13, T-14, L-02, L-21, L-28, P-26, E-08, E-15, Q-11). W30 s'écrit par-dessus, en une seule passe : F-09 n'est plus une fonction, l'énumération passe de neuf à huit valeurs (T-04, T-06, L-02), L-28 perd son refus « sans la fonction ».")
o.append("2. **C contredit la règle en vigueur « aucun frais de plateforme »** : `integrations-et-paiement-en-ligne.md:16` (« un paiement ne porte ni frais de plateforme ni transfert ») et `:24` (session « sans `application_fee_amount`, `transfer_data` ni `on_behalf_of` »). L'étude W28 l'affirme aussi (`proposition.md`, § 1.3). Dans le cahier : R380 (l. 10065 et 10078, « ne prend rien sur les paiements », « jamais à un compte de l'éditeur ») : l'analyse de droit (PILIQI hors des services de paiement, CMF L. 521-2 et L. 521-3) est à refaire avec la retenue.")
o.append("3. **La commission n'est jamais ajoutée au montant du client** : le lien reste au restant dû (CMF, L. 112-12 ; R383). C'est la société (ou le cabinet) qui la supporte.")
o.append("4. **La retenue par Stripe change aussi la comptabilité et les factures** : le versement net porte deux sortes de frais (ceux de Stripe, ceux de PILIQI) ; si la retenue couvre le montant TTC, la facture mensuelle de PILIQI, importée en charge chez la société, est déjà réglée et ne doit être ni débitée par `EncaissementEditeur` ni relancée ; si la retenue est HT ou si la commission se prélève à part (point ouvert 3), il reste une somme à encaisser, donc un moyen de paiement et un impayé possible, même pour un cabinet gratuit.")
o.append("5. **Unicité de l'identifiant du paiement Stripe** : la liste des unicités de tout le logiciel est fermée (compte Stripe seulement). Prendre `(societe_id, identifiant)`, ou allonger la liste par une décision écrite.")
o.append("6. **Le cabinet est hors du forfait** (`abonnements-formules.md:27`) : mettre « Paiement par lien » au forfait ne le donne pas au cabinet. Il faut l'écrire dans le texte de la gratuité (`cabinets.md:101` dit « paiement en ligne selon son abonnement »).")
o.append("7. **Confidentialité** : la condition G dépend de l'abonnement d'un client, alors que `abonnements.md:38` ne laisse au cabinet rien voir de cet abonnement (hors les fonctions qui lui servent). Un simple « condition remplie » ou « non remplie » ne protège pas avec un seuil de 1 : le cabinet qui n'a qu'un client invité sait de qui il s'agit. La définition d'« abonné » (point ouvert 7) décide : si c'est « lien actif avec « Votre comptable » », le cabinet voit déjà le lien finir (`abonnements-formules.md:28`), la fuite est faible ; si c'est « facture payée » ou « sans impayé », la perte de la condition révélerait un impayé, que `abonnements.md:38` cache. Dans les deux cas, ni nom ni montant à l'écran.")
o.append("8. **Plafond** : sans « Paiement par lien », forfait et fonctions font 13 + 69 = 82 € ; le plafond reste à 79 € tant que l'éditeur ne dit rien (décision, point 7). Aucun chiffre du plafond ne change dans les textes.")
o.append("")
o.append("## 1. Cahier")
o.append("")
o.append("### 1.1 Vue d'ensemble par lot")
o.append("")
o.append("| Lot | Ce qu'il reçoit |")
o.append("|---|---|")
o.append("| L90 | F : « Paiement par lien » quitte l'énumération des fonctions et la garde ; bulle du forfait avec les 0,20 € HT. |")
o.append("| L82 | C : retenue à la session de paiement, ligne de commission écrite avec le paiement, remboursement et contestation, coût annoncé avant de connecter le compte ; F : plus de refus « hors Complète ». |")
o.append("| L83 | C : lignes de commission sur la facture mensuelle, totaux du mois, TVA, facture déjà réglée ; G : abonnement du cabinet (« Espace du cabinet » supprimé), condition de gratuité. |")
o.append("| L84 | C : écran des commissions de l'éditeur (liste, totaux par mois et par société), clause sur le compte Stripe. |")
o.append("| L46, L48 | G : le premier client invité et abonné ; ce que le cabinet neuf peut déjà faire. |")
o.append("| L110 | F et C : page publique des abonnements, page des cabinets, conditions générales (clause de Stripe Connect et commission). |")
o.append("")

tableau(o, "1-cahier-des-charges.md", [
    (1025, "Honoraires", "EF-M17-05 : honoraires du cabinet, factures ordinaires de son établissement de facturation", "C : payés par lien, ils portent la commission (point ouvert 8).", "L82"),
    (1332, "Prestataire de paiement en ligne", "Paiement « sur le compte de l'établissement, jamais sur un compte de l'éditeur »", "C : ajouter la retenue de la commission de PILIQI sur chaque paiement, seule somme qui revient à l'éditeur.", "L82"),
    (1333, "abonnement|encaissement|plateforme", "Prestataire d'encaissement de l'éditeur et plateforme agréée de ses factures", "C : la facture des commissions passe par la plateforme agréée, sans second encaissement si la retenue est choisie.", "L83"),
    (1341, "notification", "Notifications des prestataires gardées réduites", "C : garder l'identifiant du paiement et la commission retenue ; les notifications de frais de plateforme s'ajoutent à la liste.", "L82"),
])

tableau(o, "2-base-de-donnees/abonnements.md", [
    (8, "abonnement", "Une ligne d'abonnement en cours par société, de sa validation à sa fin", "G : le cabinet gratuit garde-t-il une ligne d'abonnement (à 0 €) ou aucune : à trancher avec la carte.", "L90, L83"),
    (24, "formule_code", "`formule_code` suit `formules_abonnement`", "Carte : remplacé par le tarif ; F : aucune fonction « Paiement par lien » à y porter.", "L90"),
])
tableau(o, "2-base-de-donnees/formules_abonnement.md", [
    (8, "formules", "Référentiel des formules datées", "Carte : table retirée ; F et G : le tarif ne porte que huit fonctions, l'offre du cabinet se dit à part.", "L90"),
])
tableau(o, "2-base-de-donnees/lignes_facture_editeur.md", [
    (25, "objet", "`objet` : `etablissement` ou `espace_cabinet`", "C : nouvel objet `commission_paiement` ; G : `espace_cabinet` disparaît avec la gratuité (un cabinet gratuit n'a plus de ligne d'espace).", "L83"),
    (29, "formule_id", "`formule_id` obligatoire", "C : une ligne de commission n'a ni formule ni tarif de fonction : colonne nulle pour cet objet.", "L83"),
    (35, "montant_ht", "`montant_ht` = prix × jours comptés ÷ jours du mois", "C : quantité de paiements × 20 centimes, sans prorata : colonne `quantite` et formule propres à l'objet.", "L83"),
    (51, "objet_connu", "Contrainte `lignes_facture_editeur_objet_connu`", "C : ajouter l'objet et ses colonnes permises.", "L83"),
    (54, "prix_positif", "`prix_mensuel_ht > 0`", "C : le prix d'une commission est un prix par paiement ; la contrainte reste vraie, son nom « mensuel » ne convient plus.", "L83"),
])
tableau(o, "2-base-de-donnees/factures_editeur.md", [
    (57, "une_par_mois", "Une facture par société et par mois", "C : les commissions vont sur la facture du mois (une seule) ; société payée à l'année : la facture mensuelle existe alors pour les seules commissions (carte : colonne `sorte`).", "L83"),
    (65, "totaux_justes", "Une facture a un total HT positif", "C : reste vrai (au moins une commission ou une ligne d'abonnement) ; aucune facture à 0 € pour un cabinet gratuit sans paiement.", "L83"),
    (89, "societe_validee", "Jamais de facture à une société non validée", "Inchangé, à contrôler : un paiement par lien suppose une société validée.", "L83"),
])
tableau(o, "2-base-de-donnees/paiements_factures_editeur.md", [
    (17, "mouvements", "Mouvements du reste dû d'une pièce de PILIQI, en ajout seul", "C : nouveau mouvement « retenue sur les paiements » qui solde la part des commissions déjà prise par Stripe.", "L83"),
])
tableau(o, "2-base-de-donnees/moyens_paiement_abonnement.md", [
    (17, "moyen de paiement", "Un seul moyen de paiement actif de l'abonnement", "G et C : un cabinet gratuit n'en donne aucun tant que rien n'est à payer ; la retenue n'en demande pas.", "L83"),
])
tableau(o, "2-base-de-donnees/paiements_en_ligne.md", [
    (8, "passage", "Une ligne par passage à la page du prestataire ; statut reçu ou contesté quand le paiement est enregistré", "C : garder la référence du paiement Stripe (colonne absente aujourd'hui) et la commission retenue ; la commission naît avec le passage au statut reçu.", "L82"),
    (30, "famille_du_moyen", "Famille du moyen de paiement gardée, rien du titulaire", "C : aucun champ de la commission n'ajoute de donnée du titulaire.", "L82"),
])
tableau(o, "2-base-de-donnees/comptes_paiement_en_ligne.md", [
    (17, "jamais", "« L'argent y va directement, jamais à l'éditeur » ; compte par établissement, clés et secrets", "C : « jamais à l'éditeur, hors sa commission ». Fiche en retard sur la règle (Stripe Connect, table de la société).", "L82"),
])
tableau(o, "2-base-de-donnees/liens_paiement.md", [
    (67, "encaisser", "Le lien se crée par qui encaisse (propriétaire seulement là où il vend)", "C : la création du lien annonce les 0,20 € HT ; aucun changement de la garde par F.", "L82"),
])
tableau(o, "2-base-de-donnees/versements_prestataire.md", [
    (17, "frais", "Versement net de ses frais", "C : séparer les frais de Stripe et la commission de PILIQI, qui se solde contre la facture de PILIQI et non contre le « prestataire ».", "L82"),
    (31, "frais_centimes", "`frais_centimes`", "C : ajouter `commission_centimes`.", "L82"),
    (49, "net_juste", "`montant_net = paiements - remboursements - contestations - frais`", "C : la contrainte retire aussi la commission, et la rend en cas de remboursement de la commission.", "L82"),
])
tableau(o, "2-base-de-donnees/remboursements_signales.md", [
    (17, "remboursement", "Remboursement fait chez le prestataire, noté par un compte autorisé", "C : sort de la commission au remboursement (point ouvert 2) ; si elle est rendue, avoir de PILIQI.", "L82, L83"),
])
tableau(o, "2-base-de-donnees/echanges_interfaces.md", [
    (24, "paiement_en_ligne", "Liste des interfaces, dont `paiement_en_ligne`", "C : les notifications de retenue et de remboursement de la commission passent par la même interface.", "L82"),
])
tableau(o, "2-base-de-donnees/0-index.md", [
    (88, "abonnements", "Table de l'abonnement", "G : note sur le cabinet gratuit.", "L90, L83"),
    (92, "factures_editeur", "Factures de PILIQI", "C : commissions.", "L83"),
    (93, "Espace du c", "Lignes : une par établissement compté ou « Espace du cabinet »", "G : plus de ligne « Espace du cabinet » ; C : une ligne de commissions.", "L83"),
    (182, "passage", "Table des passages", "C : la table des commissions se range après elle.", "L82"),
    (356, "formules", "Référentiel des formules", "Carte : retiré ; F sans objet pour elle.", "L90"),
])
tableau(o, "2-base-de-donnees/0-controle-verifier-isolation.md", [
    (44, "series_factures_editeur", "Niveau de chaque table", "C : ajouter la table des commissions et sa table de totaux (niveau SOCIETE).", "L82, L83"),
    (108, "comptes_paiement_en_ligne", "`comptes_paiement_en_ligne` au niveau ETABLISSEMENT", "Écart avec la règle (table de la société) : à corriger en passant.", "L82"),
])
tableau(o, "2-base-de-donnees/partie-01-socle.md", [
    (26, "abonnement", "Table de l'abonnement", "Carte et G.", "L90, L83"),
])
tableau(o, "2-base-de-donnees/partie-06-caisse-et-ventes.md", [
    (40, "liens_paiement", "Liste des tables de la partie 6", "C : y ajouter la table des commissions (ou dans la partie 1, voir 2.3).", "L82"),
])
tableau(o, "2-base-de-donnees/partie-16-referentiels-du-site.md", [
    (16, "formules", "Référentiel des formules", "Carte : retiré.", "L90"),
])

tableau(o, "4-a-faire-verifier-par-un-professionnel.md", [
    (10065, "services? de paiement|compte", "R380, condition 1 : l'argent va au compte de l'établissement, « jamais à un compte de l'éditeur »", "C : une part (la commission) va à l'éditeur par Stripe ; analyse à refaire.", "L82"),
    (10078, "ne prend rien", "R380 : « ne prend rien sur les paiements »", "C : faux ; réécrire.", "L82"),
    (10188, "L\\. 112-12", "R383 : le bénéficiaire ne peut pas faire payer l'instrument de paiement", "C : reste vrai pour le client ; dire que la commission est à la charge du bénéficiaire.", "L82"),
    (10197, "3,60", "R383 : exemple du versement, 3,60 € de frais", "C : l'exemple montre les frais de Stripe et la commission de PILIQI séparés (3,60 + 0,20 HT par paiement).", "L82"),
    (10209, "commissions du prestataire", "R383 : « Les commissions du prestataire portent-elles de la TVA ? »", "C : ajouter la question de la TVA de la commission de PILIQI (autoliquidation ou non, territoires, arrondi).", "L82, L83"),
    (10257, "autoris", "R385 : qui branche le compte et crée le lien", "C : le coût s'annonce à la connexion et à la création du lien.", "L82"),
    (10270, "Brancher le compte", "R385 : « Brancher le compte » et ses refus", "C : l'écran annonce les 0,20 € HT et l'acceptation par le propriétaire.", "L82"),
    (10355, "accord", "R400 : factures de PILIQI, sous accord sur la formule et le prestataire", "C : la facture des commissions et sa numérotation.", "L83"),
    (10399, "territoire", "R401 : TVA de l'abonnement par territoire de l'établissement compté", "C : chaque ligne de commission au territoire de l'établissement ; « Espace du cabinet » au siège disparaît avec G.", "L83"),
    (10480, "ne touche jamais", "« L'éditeur ne touche jamais l'argent d'une société pour un tiers »", "C : à revoir avec R380 : l'éditeur retient sa propre commission, pour lui-même.", "L82"),
    (10514, "impayé", "R404 : ni impayé, ni suspension ne bloque ce qui survit à la lecture seule", "C : aucun impayé de commission si la retenue est TTC, sinon la TVA ou la commission reste à encaisser ; G : suspension sans objet pour un cabinet gratuit sans rien à payer.", "L83"),
    (10552, "Espace du cabinet", "R405 : « un cabinet dont aucun établissement n'est ouvert paie une ligne « Espace du cabinet » tant qu'il a un lien actif » ; chaque société paie son abonnement", "G : la ligne « Espace du cabinet » tombe ; le client paie toujours (QCAB6 a).", "L83"),
    (10553, "résilie", "R405 : résiliation, changement de prix avec préavis", "C : dire le préavis d'un changement de la commission (nouveau prix daté) et la forme de son annonce.", "L83"),
    (11275, "Q24\\.1", "Q24.1 : une formule unique à prix par établissement (close par la carte)", "G : mention d'un établissement de cabinet à reprendre avec la carte.", "L90"),
    (11856, "services de paiement", "Table des points : R380", "C : ligne à réécrire avec R380.", "L82"),
    (11859, "versement", "Table des points : R383 « Frais et versement du prestataire »", "C : ajouter la commission.", "L82"),
    (11864, "Factures de PILIQI", "Table des points : R400", "C : commissions sur la facture du mois.", "L83"),
    (11865, "TVA de l'abonnement", "Table des points : R401", "G, C : « Espace du cabinet » tombe ; TVA des commissions.", "L83"),
    (11867, "R403", "Table des points : R403, paiement de l'abonnement (prélèvement SEPA ou carte)", "C : la retenue sur les paiements est un troisième mode de règlement.", "L83"),
    (11868, "R404", "Table des points : R404, retard, impayé, suspension", "C : selon le point ouvert 3, pas d'impayé de commission ; G : cabinet gratuit.", "L83"),
    (11869, "Contrat", "Table des points : R405 « Espace du cabinet »", "G : à retirer.", "L83"),
])

tableau(o, "5-plan-de-construction.md", [
    (657, "quatre formules", "L90, But : les quatre formules et leurs fonctions", "Carte, puis F : huit fonctions, « Paiement par lien » au forfait.", "L90"),
    (666, "FonctionDeFormule", "L90 : énumération `FonctionDeFormule`, chaque lot y branche sa garde", "F : pas de valeur pour le paiement par lien, donc pas de garde.", "L90"),
    (671, "cabinet", "L90 : espace du cabinet dans chaque formule", "G : abonnement du cabinet à part, gratuit sous condition.", "L90"),
    (2120, "L46", "L46 : inscription et vérification du cabinet", "G : dire ce qu'un cabinet neuf fait avant son premier client abonné.", "L46"),
    (2190, "Complète", "L48 : invitation acceptée par un client sans la Complète", "G : c'est la prise de « Votre comptable » par l'invité qui remplit la condition.", "L48"),
    (2219, "Complète", "L48 : lien cabinet dans la Complète seule", "G : la condition se relit quand le lien finit ou que la fonction s'arrête.", "L48, L83"),
    (2841, "L82", "L82, titre : paiement d'une facture par un lien Stripe", "C, F : commission dans le lot.", "L82"),
    (2843, "Complète", "L82, But : « PILIQI ne touche jamais l'argent ; dans la Complète seule »", "C : PILIQI reçoit sa commission ; F : « dans le forfait ».", "L82"),
    (2844, "Complète seule", "L82, dépend de L90 (Complète seule)", "F : la dépendance à la garde tombe.", "L82"),
    (2845, "Entrée", "L82, entrées du lot", "C : la décision du 23/12 et la réponse aux points ouverts 2 et 3 s'ajoutent.", "L82"),
    (2849, "Code existant", "L82, aucun code existant", "C : la table des commissions et ses tests sont à créer.", "L82"),
    (2852, "PlateformeStripe", "L82 : interface `PlateformeStripe`", "C : frais de plateforme à la session, lecture du frais retenu, remboursement du frais.", "L82"),
    (2853, "connexion", "L82 : connexion du compte Stripe", "C : annonce du coût et acceptation ; clause des conditions générales.", "L82"),
    (2860, "conditions générales", "L82 : journal, alertes, clause des conditions générales", "C : la clause dit la commission.", "L82"),
    (2863, "Calculs", "L82, calculs : passage au restant dû, versement net de 975,30 €", "C : exemples refaits avec la commission.", "L82"),
    (2867, "lien inconnu", "L82, tests des cas refusés", "C : ajouter remboursement, contestation, notification reçue deux fois (une seule commission), isolation.", "L82"),
    (2869, "hors Complète", "L82, test « hors Complète : tout refusé avec « Cette fonction est dans la formule Complète. » »", "F : test supprimé par la décision, pas affaibli.", "L82"),
    (2872, "isolation", "L82, vérification de l'isolation", "C : la table des commissions, ses clés composées et son unicité.", "L82"),
    (2877, "L83", "L83, titre : quatre formules", "Carte ; C : ajouter la facturation des commissions.", "L83"),
    (2879, "quatre formules", "L83, But", "Carte, G, C.", "L83"),
    (2883, "Espace du cabinet", "L83, écrans : N24.1, dont le cabinet et « Espace du cabinet »", "G : écrans du cabinet gratuit et de la condition non remplie.", "L83"),
    (2885, "membre", "L83 : forfait compté par jour, membres du cabinet compris", "G : membres d'un cabinet gratuit selon le point ouvert 6.", "L83"),
    (2888, "Complète", "L83 : la prise de la Complète transforme l'invitation « En attente » en lien", "Carte : « Votre comptable » ; G : ce geste remplit la condition de gratuité, dans la même transaction.", "L83"),
    (2891, "tâche du 1er", "L83 : facture du 1er du mois, une ligne par prix", "C : une ligne des commissions du mois par territoire et taux ; aucune ligne pour zéro.", "L83"),
    (2892, "EncaissementEditeur", "L83 : encaissement de l'éditeur", "C : jamais de débit pour ce qui est déjà retenu ; avec une retenue HT, débit de la TVA seule.", "L83"),
    (2894, "Abonnement", "L83 : partie « Abonnement » des conditions générales", "C, G : commission et gratuité du cabinet.", "L83, L110"),
    (2895, "suit sa formule", "L83, règles appliquées : « L'abonnement d'un cabinet suit sa formule »", "G : renvoi périmé, à remplacer par la gratuité sous condition.", "L83"),
    (2905, "changement de formule", "L83, tests de changement de formule", "Carte ; G : ajouter les tests de la condition gagnée et perdue.", "L83"),
    (2910, "concurrence", "L83, tests de concurrence", "C : deux notifications du même paiement ; G : lien qui finit pendant la tâche de la condition.", "L83"),
    (2919, "espace de l'éditeur", "L84, But : espace de l'éditeur", "C : écran des commissions.", "L84"),
    (2932, "statistiques", "L84 : statistiques sans table du site ni société", "C : la page des commissions est une page à part : les statistiques ne donnent jamais un montant par société.", "L84"),
    (3055, "conditions générales", "L110 : conditions générales, clause de Stripe Connect que Claude écrit et que l'éditeur valide", "C : la commission, à faire valider.", "L110"),
    (3058, "abonnements", "L110 : page publique des abonnements", "F, C : carte sans la case, bulle avec 0,20 € HT ; G : page des cabinets.", "L110"),
    (3162, "Stripe", "Couverture : étape 19, paiement d'une facture, L82 et L90", "F : L90 n'y est plus.", "L82"),
    (3170, "abonnements-formules", "Couverture d'`abonnements-formules.md` (35 sections)", "À refaire après la réécriture des règles.", "L90"),
    (3178, "Complète", "Couverture : « La Complète ajoute la comptabilité générale » (L90, L48, L102, L82)", "Carte ; F : L82 n'en dépend plus.", "L90"),
    (4930, "L82", "Relevé des lots : L82", "C : nom du lot.", "L82"),
    (4940, "garde", "Écart relevé : la garde des fonctions de formule dans L83", "F : la garde de « Paiement par lien » n'existe plus.", "L90"),
    (4949, "L82", "Écart relevé : L82 dépend de L90, L97, L103 et des lots de vente", "F : la dépendance de L82 à la garde de L90 tombe ; C : L83 lit les commissions que L82 écrit, donc dépend de L82.", "L82, L83"),
    (5050, "Stripe", "Table des étapes : 11, paiement par Stripe, L82", "C : inchangé, à noter.", "L82"),
    (5643, "Stripe", "Services extérieurs : Stripe Connect", "C : frais de plateforme (commission).", "L82"),
    (5645, "encaissement", "Services extérieurs : encaissement des abonnements et plateforme agréée", "C : la facture des commissions part par la plateforme agréée.", "L83"),
])

tableau(o, "9-site-public/idees-des-pages.md", [
    (143, "jamais à l'éditeur", "Page « comment le paiement marche » : « l'argent va directement à l'établissement, jamais à l'éditeur »", "C : ajouter la commission de PILIQI.", "L110"),
    (508, "ne prend rien", "Idée 112 : « PILIQI ne prend rien sur les paiements en ligne de vos clients »", "C : faux ; la retirer ou dire les 0,20 € HT.", "L110"),
    (509, "ne prend rien", "Source de l'idée 112 : citation de la règle « PILIQI ne prend rien sur les paiements »", "C : la règle citée change.", "L110"),
    (540, "cabinet paie", "Idée : le cabinet paie l'abonnement des clients qu'il invite", "G : écartée, le client paie (QCAB6 a).", "L110"),
    (1073, "formules", "Idée ancienne : trois formules au prix par établissement", "Carte : déjà périmé, à retirer.", "L110"),
    (1107, "Cabinets", "Idée 408 : « vous choisissez votre formule comme toute société »", "G : faux ; le cabinet est gratuit sous condition.", "L110"),
])
tableau(o, "9-site-public/etude-des-sites-caisse-et-metiers.md", [
    (547, "sans commission", "Argument : « Le paiement à distance sans commission de PILIQI »", "C : faux ; retirer l'argument.", "L110"),
])
o.append("Les jumeaux `idees-des-pages.json` portent les mêmes idées (lignes 278, 1353, 1354, 1494, 2505, 2606, 2607) : à régénérer avec le `.md`, non comptés. `3-realisation.md` et `8-reprise-du-code-existant/` : aucune mention du sujet.")
o.append("")
o.append("### 1.2 Cahiers 6 et 7 (gelés, relevés à part, rien à y écrire)")
o.append("")
tableau(o, "7-tests-de-piliqi/registre.md", [
    (206, "abonnement d'un cabinet", "Abonnement d'un cabinet compté par ses établissements (module 19)", "G : périmé.", "L83"),
    (259, "paiement en ligne", "Paiement en ligne et sa contre-passation", "C : commission non couverte.", "L82"),
    (1261, "Paiement en ligne", "Paiement en ligne (étape 11)", "C : idem.", "L82"),
    (1264, "contestation", "Contestation d'un paiement en ligne", "C : sort de la commission.", "L82"),
    (1265, "paiement en ligne", "PILIQI enregistre seul le paiement en ligne", "C : et la commission avec lui.", "L82"),
    (1508, "abonnement", "L'abonnement compte les établissements de toute la société", "G : ne vaut pas pour un cabinet gratuit.", "L83"),
], categorie="cahiers 6 et 7 (geles)")
o.append("`6-correspondance-base-maquette.md` : aucune mention pertinente.")
o.append("")

# ---------------- PLAN ----------------
o.append("## 2. Plan (`plan-parties/`)")
o.append("")
o.append("`sortie/` ne couvre que trois parties rédigées : `etablissement/factures`, `etablissement/tableau-de-bord` et `societe/charges`. Les autres parties n'existent que dans `decoupage/` et `donnees/`.")
o.append("")
def rang(out, titre, entrees, tete=("Partie ou fichier", "Ce qu'elle porte", "Ce qui change")):
    out.append("### %s" % titre)
    out.append("")
    out.append("| %s | %s | %s |" % tete)
    out.append("|---|---|---|")
    for a, b, c in entrees:
        compte["plan"] += 1
        out.append("| %s | %s | %s |" % (a, b, c))
    out.append("")

rang(o, "2.1 Parties qui portent la fonction, les tarifs, l'abonnement du cabinet ou l'espace de l'éditeur", [
    ("`societe/fonctions-et-options`", "Forfait et neuf fonctions, plafond ; tables `fonctions_societe`, `reglages_abonnement`, `totaux_factures_jour` (`decoupage/societe.json` l. 2377)", "F : huit fonctions, le forfait porte le paiement par lien et la bulle des 0,20 € HT."),
    ("`commun/fonctions-de-la-societe`", "Garde commune et ce que chaque fonction ajoute (`decoupage/autres.json` l. 1968)", "F : plus de garde pour le paiement par lien."),
    ("`societe/abonnement`", "Abonnement, moyen de paiement, place ; tables `abonnements`, `moyens_paiement_abonnement`, `place_documents`", "G : le cabinet gratuit ; aucune partie « cabinet/abonnement » n'existe dans les 198 parties : en créer une ou la mettre ici."),
    ("`editeur/abonnements`", "Tables `factures_editeur`, `lignes_facture_editeur`, `paiements_factures_editeur`, `series_factures_editeur`, `relances_factures_editeur`, `tarifs_abonnement`, `tarifs_fonctions`", "C : facture des commissions, totaux ; G : offre du cabinet."),
    ("`editeur/societes`", "Fiche d'une société, `suspensions_societe`, `tarifs_propres`", "G : la fiche dit « cabinet gratuit » et sa condition, sans montant ; C : lien vers les commissions de la société."),
    ("`editeur/statistiques` et `editeur/tableau-de-bord`", "Statistiques « jamais par société ni un montant »", "C : ne pas y mettre les commissions."),
    ("`commun/espace-de-l-editeur`", "Menu et accès de l'espace de l'éditeur", "C : entrée « Commissions » et lecture permise hors portée."),
    ("`site-public/abonnements`", "SP8, carte publique « forfait et neuf fonctions » (`decoupage/autres.json` l. 1277)", "F, C : huit fonctions, bulle des 0,20 € HT ; page des cabinets."),
    ("`site-public/conditions-generales`", "Conditions générales", "C, G : commission et gratuité du cabinet."),
    ("`decoupage/autres.json` l. 7385", "Raison : « le forfait et ses neuf fonctions remplacent les quatre formules »", "F : « huit fonctions »."),
    ("`commun/lien-de-paiement`", "Page du lien, passage, confirmation", "C : la retenue à la session ; la page du client ne dit rien de la commission."),
    ("`etablissement/lien-de-paiement`", "Table `liens_paiement`, gestes de création du lien", "C : coût annoncé à la création du lien."),
    ("`etablissement/paiement-en-ligne`", "`paiements_en_ligne`, `paiements_en_ligne_a_verser`, `remboursements_signales`, `versements_prestataire`", "C : commission écrite avec le paiement ; versement net."),
    ("`societe/integrations`", "`comptes_paiement_en_ligne` (dit « Établissement » dans `tables-par-partie.tsv`, à corriger : table de la société), `connexions_stripe_en_cours`", "C : acceptation de la commission à la connexion ; F : plus de garde."),
    ("`etablissement/factures` (`sortie/etablissement/factures.md` l. 56)", "« Lien de paiement » (K1) appelle `GardeDesFonctions` pour « Paiement par lien »", "F : retirer l'appel ; `factures.ecrans.md` : le coût à la création du lien."),
    ("`etablissement/tableau-de-bord` (`sortie/etablissement/`)", "Entrées « À faire » du paiement par lien, rangées sous la fonction (`tableau-de-bord.donnees.md` l. 48, `donnees-2.md` l. 27)", "F : entrées montrées à qui a le paiement en ligne, sans fonction à prendre."),
    ("`cabinet/honoraires-a-facturer`", "Honoraires du cabinet", "C : honoraires payés par lien, commission du cabinet (point ouvert 8)."),
    ("`cabinet/accueil`, `commun/cabinets-et-liens`", "Accueil du cabinet, invitations", "G : état de la condition ; invitation du premier client."),
    ("`commun/a-faire`, `commun/double-authentification`", "« À faire » (abonnement, paiement en ligne) et gestes sous double authentification", "C : aucun nouveau geste ; G : entrée « Invitez un client » ou « condition perdue »."),
    ("`commun/lecture-seule-et-fermeture`", "Lecture seule de l'abonnement", "G : ce que devient un cabinet qui perd sa condition (point ouvert 4)."),
])
rang(o, "2.2 Groupes de tables (`donnees/groupes-des-tables.json`)", [
    ("Groupe « abonnements »", "`societe/abonnement`, `societe/fonctions-et-options`, `editeur/abonnements`, `editeur/societes` (15 tables)", "C : la table de totaux des commissions et la facture y vont."),
    ("Groupe « encaissements »", "paiements, caisses, lien de paiement, paiement en ligne, intégrations (17 tables)", "C : la table des commissions y va."),
    ("Groupe « editeur »", "17 tables de l'espace de l'éditeur", "C : écran des commissions sans table nouvelle de l'éditeur."),
    ("`donnees/tables-citees-sans-fichier.tsv` et `tables-par-partie.tsv`", "`formules_abonnement` « retirée »", "Carte : cohérent avec ce relevé ; aucune table des commissions n'y est."),
])
rang(o, "2.3 Où ranger les trois éléments nouveaux", [
    ("Table des commissions (proposée : `commissions_paiement`, niveau Société) : partie `etablissement/paiement-en-ligne`, lot L82", "Voisine de `paiements_en_ligne` et `versements_prestataire`, écrite dans la même transaction que le paiement confirmé", "Colonnes : uuid, `societe_id`, `etablissement_id` (clé composée `(societe_id, etablissement_id)` comme `lignes_facture_editeur`, précédent pour cette seule clé), `(etablissement_id, paiement_en_ligne_id)` (référence d'une table de niveau Société vers une table d'établissement : aucun précédent relevé, forme à valider avec `tables-de-la-base.md`), référence du paiement Stripe, instant UTC et date au calendrier de l'établissement, montant HT en centimes (20), taux et TVA, `(societe_id, facture_editeur_id)` nul jusqu'à la facture. Unicités `(societe_id, reference_du_paiement)` et `(etablissement_id, paiement_en_ligne_id)` ; index `(date, societe_id)`, `(societe_id, date)` ; RLS ; `app:verifier-isolation` ; lecture de l'éditeur à écrire dans `isolation-et-lectures.md`."),
    ("Totaux par mois (proposée : `totaux_commissions_mois`, niveau Société) : partie `editeur/abonnements`, lot L83", "Voisine des factures de PILIQI ; précédent : `totaux_factures_jour`", "`(societe_id, mois)` unique, nombre et HT, écrite dans la transaction de la commission, contrôlée chaque nuit ; `vitesse-et-tables-de-totaux.md` l. 96 (« aucune table de totaux » pour l'éditeur) reçoit l'exception. Total tous clients d'un mois : somme par index `(mois, societe_id)` ou ligne du mois du site ; une ligne unique du site mettrait tous les paiements en file : à décider au lot."),
    ("Facture mensuelle des commissions : partie `editeur/abonnements`, lot L83 ; écran au lot L84", "`factures_editeur` et `lignes_facture_editeur` (objet `commission_paiement`)", "Une seule facture par société et par mois (T-14) : les commissions y sont des lignes, avec la TVA du territoire, marquée réglée à hauteur de ce qui a été retenu. Société payée à l'année : une facture mensuelle porte alors les seules commissions. Écran « Commissions » : liste paginée, totaux par mois et par société, recherche par société, tout par index."),
], tete=("Élément et partie proposée", "Raison du rangement", "Contenu"))

# ---------------- ETUDE ----------------
o.append("## 3. Étude `W28-abonnement`")
o.append("")
def etude(out, titre, tete, entrees):
    out.append("### %s" % titre)
    out.append("")
    out.append("| %s |" % " | ".join(tete))
    out.append("|" + "---|" * len(tete))
    for e in entrees:
        compte["etude W28"] += 1
        out.append("| %s |" % " | ".join(e))
    out.append("")

etude(o, "3.1 Ce qui tombe, ce qui reste, ce qui change", ["Sort", "Élément"], [
    ("Tombe", "« 0 € pour tout cabinet vérifié, avec ou sans clients, sans condition » : la gratuité dépend d'un client invité et abonné."),
    ("Tombe", "« Paiement par lien » compté comme fonction du cabinet, et son prix de 20 € dans les calculs et le simulateur."),
    ("Tombe", "Le prix par dossier (QCAB9 b et c) et la recommandation « aucun avantage selon les clients » (QCAB2 a)."),
    ("Tombe", "La page « 0 € HT par mois pour tout cabinet inscrit au tableau de l'Ordre » sans la condition."),
    ("Reste", "Le client paie son propre abonnement ; le cabinet ne voit rien de l'abonnement de ses clients ; aucune commission au cabinet (PILIQI ne lui verse rien)."),
    ("Reste", "Les 3 mois offerts au client invité (QCAB5, l'éditeur n'en dit rien), l'annuaire et l'absence de niveaux (QCAB7), la page publique dédiée (QCAB10)."),
    ("Reste", "La vérification à l'Ordre et la radiation (l'éditeur n'en dit rien) ; les écrans de caisse jamais montrés au cabinet (lot W28)."),
    ("Change", "Membres, place, bureaux, factures en plus : « tout gratuit » les couvre-t-il ? Question de prix, à l'éditeur (point ouvert 6) ; les nombres proposés (3 membres, 20 Go, 5 € par 100 Go) restent des propositions."),
    ("Change", "Les factures de PILIQI d'un cabinet : au lieu de l'« Offre cabinet à 0 € » et des options, aussi des commissions ; aucune facture sans rien à payer."),
    ("Change", "La suspension pour impayé d'un cabinet (QCAB8) : ne porte plus que sur ce qui reste payant."),
    ("Change", "La table des clients comptés par jour (n° 14), écartée sans seuil, redevient utile avec un seuil de 1 : un oui ou non, sans nom ni montant."),
])

q = [
    ("QCAB1, ce que paie un cabinet", "**Tombe** (tranchée)", "Gratuit pour toujours, avec la condition d'un client abonné : ni l'option a (sans condition), ni b (seuil de 5, après l'Ordre), ni c, ni d. Proche de b avec un seuil de 1, sans attendre l'Ordre."),
    ("QCAB2, avantage selon les clients", "**Change**", "Tranchée dans les faits : l'avantage dépend d'un client, contre la recommandation a. Reste un point de droit, sans discuter le prix : la question écrite à l'Ordre sur l'article 24 de l'ordonnance de 1945 (rémunération indirecte d'un tiers) ; rien n'est versé au cabinet. À noter au cahier 4 pour un professionnel. Les « trois factures payées » de l'option b ne sont pas dans la décision."),
    ("QCAB3, ce que comprend l'offre", "**Change**", "L'option b (paiement par lien à 20 €) tombe. La liste de l'option a passe de six fonctions à cinq (TVA en temps réel, Charges, Chiffres clés, Trésorerie, Comptabilité) plus le paiement par lien au titre du forfait, à écrire pour le cabinet. Membres et place restent ouverts (point 6) ; « Devis en ligne », « Stockage » et « Votre comptable » ne sont pas tranchés par « tout gratuit »."),
    ("QCAB4, avant la vérification et après une radiation", "**Change**", "Deux conditions maintenant : vérification à l'Ordre et client abonné. Ajouter le cabinet neuf sans client abonné (point 5) et le cabinet qui perd la condition (point 4). L'option a fait payer le cabinet non vérifié comme une entreprise : à revoir avec « pour toujours »."),
    ("QCAB5, avantage du client invité", "**Reste**", "L'éditeur n'en dit rien. À préciser : un client encore dans ses mois offerts « paie »-t-il déjà ? La phrase « l'offre de base est à 0 € HT pour tout cabinet vérifié, que vous vous inscriviez ou non » devient fausse."),
    ("QCAB6, qui paie l'abonnement du client", "**Tombe** (option a confirmée)", "« C'est le client (la société) qui paye déjà 15 € HT » : le client paie."),
    ("QCAB7, niveaux, annuaire, aide", "**Reste**", "La condition de gratuité n'est pas un niveau de partenaire."),
    ("QCAB8, cabinet qui ne paie pas", "**Change**", "Avec une retenue TTC par Stripe, aucun impayé de commission n'existe ; avec une retenue HT ou un prélèvement à part, un impayé reste possible. Ce qui reste payant (selon le point 6) suit l'option a ou b ; si rien n'est payant, la question tombe."),
    ("QCAB9, dossiers et place", "**Change**", "Les options b et c (prix par dossier) tombent devant « tout gratuit » et « gère alors aussi ses clients non abonnés » ; a (tranches de place payantes) ou d (comme une entreprise) restent possibles selon le point 6."),
    ("QCAB10, page publique", "**Reste**, contenu à refaire", "Titre avec la condition ; la réponse « Et si je n'ai encore aucun client sur PILIQI ? » devient fausse ; « Pourquoi pas de commission ? » se confond avec la commission de PILIQI sur les paiements : la renommer (commission versée au cabinet)."),
    ("QCAB11, simulateur et factures en plus", "**Reste** si les factures en plus restent payantes", "Selon le point 6 ; le simulateur côté client perd « Paiement par lien 20 € »."),
]
etude(o, "3.2 Les questions QCAB1 à QCAB11", ["Question", "Sort", "Comment"], q)

def lignes_etude(fichier, entrees):
    o.append("#### `%s`" % fichier)
    o.append("")
    o.append("| Ligne | Ce qui change |")
    o.append("|---|---|")
    for n, mot, change in entrees:
        verifier(ETU + "/" + fichier, n, mot)
        compte["etude W28"] += 1
        o.append("| %d | %s |" % (n, change))
    o.append("")

o.append("### 3.3 La page SP17 et son simulateur (`page/outils/`)")
o.append("")
o.append("La page se reconstruit avec `construire.py` ; `note.html` et `style.css` ne portent rien du sujet.")
o.append("")
lignes_etude("page/outils/corps.html", [
    (6, "0.{0,8}€", "Titre « 0 € HT par mois » : avec la condition."),
    (7, "Ordre", "« Pour tout cabinet inscrit au tableau de l'Ordre » : ajouter « qui a invité un client abonné à PILIQI » ; les quatre suppléments suivent le point 6."),
    (13, "0.{0,8}€.{0,8}HT", "Cartouche « 0 € HT par mois » : condition à côté."),
    (27, "avec ou sans clients", "« avec ou sans clients sur PILIQI » : faux."),
    (33, "Paiement par lien", "« Six fonctions » : cinq, le paiement par lien au forfait avec ses 0,20 € HT par paiement, en plus des frais de Stripe."),
    (56, "tranches de place", "Comptage au jour près des suppléments : selon le point 6."),
    (77, "abonnement", "« Vous ne voyez rien de leur abonnement » : reste ; ajouter que le cabinet voit seulement si la condition est remplie."),
    (79, "ne vous verse rien", "Reste."),
    (149, "Paiement par lien", "Case « Paiement par lien 20 € » du simulateur du client : à retirer, et la bulle des 0,20 € HT."),
    (200, "validation", "Étape 1 « L'offre vaut dès la validation » : faux, elle demande un client abonné."),
    (203, "Invitez", "Étape 4 « Invitez vos clients » : c'est elle qui ouvre la gratuité ; la placer en tête."),
    (219, "aucun client", "« L'offre ne change pas : elle ne dépend pas du nombre de vos clients » : faux."),
    (225, "commission", "« Pourquoi pas de commission ? » : renommer."),
])
lignes_etude("page/outils/script.js", [
    (10, "Paiement par lien", "Tableau `FONCTIONS` du client : retirer `stripe` à 2000 ; le plafond 7900 reste."),
])

o.append("### 3.4 Écrans à dessiner (`ecrans-a-dessiner.md`, numéros 1 à 43)")
o.append("")
etude(o, "Sort de chaque groupe d'écrans", ["Écrans", "Sort", "Comment"], [
    ("1, 2, 6, 7", "Changent", "SP17, SP6, conditions générales, choix du type : condition d'un client abonné ; CG avec la commission."),
    ("3, 4", "Changent", "SP8 et SP13 : la phrase sur l'offre de base à 0 € reçoit la condition ; SP8 perd la case « Paiement par lien »."),
    ("5, 27, 43", "Restent", "Annuaire (seulement s'il est retenu)."),
    ("8, 9, 10, 11", "Changent", "Page et factures d'abonnement du cabinet : « gratuit » avec l'état de la condition ; factures avec les commissions."),
    ("12, 13, 14", "Selon le point 6", "Rien à passer à l'année ni moyen à demander si rien n'est payant."),
    ("15, 16, 17, 18", "Changent", "Accueil, attente, lecture seule, e-mail : ajouter « invitez un client » et « condition perdue »."),
    ("19, 20, 21", "Selon le point 6", "Place pleine et « Ajouter 100 Go » seulement si la place se paie."),
    ("22, 23, 24", "Selon le point 6", "Options arrêtées pour impayé, si une option reste payante."),
    ("25, 26, 30, 31, 32, 33, 37", "Changent", "Phrases « offre de base à 0 € pour tout cabinet vérifié » à reprendre ; 31 : mois offerts sur le forfait (le paiement par lien y est compris)."),
    ("34, 35, 36, 39, 40, 41", "Restent", "Offre de bienvenue (QCAB5)."),
    ("28", "Change", "Devient utile : « condition remplie » ou « pas encore », sans nom ; plus de « trois factures payées »."),
    ("29", "Tombe", "QCAB9 b."),
    ("38, 42", "Changent", "Facture du client invité et fiche de l'éditeur : la fiche montre le cabinet gratuit et sa condition, jamais un montant ; les commissions se lisent sur la page des commissions."),
])
etude(o, "Écrans nouveaux non prévus par l'étude", ["Écran", "Pourquoi"], [
    ("Espace de l'éditeur : « Commissions » (liste, totaux par mois et par société, recherche)", "C."),
    ("Espace du cabinet : condition pas encore remplie, et condition perdue (délai, accès réduit)", "G, points 4 et 5."),
    ("Établissement : connexion du compte Stripe et fenêtre du lien avec le coût de 0,20 € HT", "C, F."),
    ("Page de la carte (v9), pages d'abonnement d'une société : sans la case « Paiement par lien », bulle au forfait", "F."),
    ("Facture mensuelle de PILIQI avec la ligne des commissions, et sa réception en charge « déjà réglée »", "C."),
])

o.append("### 3.5 Propositions de règles, de tables et de tests")
o.append("")
lignes_etude("proposition.md", [
    (128, "frais de plateforme", "Sources : « aucun paiement ne porte de frais de plateforme » : faux avec la commission."),
    (137, "neuf fonctions", "« neuf fonctions » : huit."),
    (195, "commission est interdite", "Base de QCAB2 (mois offerts au cabinet) : reste exact en droit ; la gratuité sous condition d'un client est à soumettre à un professionnel."),
    (17, "avec ou sans clients", "Résumé 1 : l'offre à 0 € reçoit la condition ; « six fonctions » devient cinq plus le paiement par lien au forfait."),
    (51, "sans condition", "Résumé des questions : « gratuite sans condition de clients » est périmé."),
    (143, "sans condition", "Décision a) : option a remplacée par la décision de l'éditeur."),
    (149, "Paiement par lien", "Contenu de l'offre : retirer « Paiement par lien » des fonctions."),
    (165, "Paiement par lien", "Calcul de 74 € avec « Paiement par lien 20 € » : faux (54 € sans lui) ; refaire la comparaison."),
    (226, "que vous vous inscriviez", "Page de l'invitation : phrase à reprendre."),
    (228, "Votre comptable", "Page « Mon cabinet » : phrase à reprendre."),
    (282, "tout cabinet inscrit", "Titre de SP17 : condition."),
    (399, "avec ou sans clients", "Texte de QCAB1 a : périmé."),
    (412, "six fonctions", "QCAB3 a : liste de fonctions."),
    (413, "Paiement par lien", "QCAB3 b : tombe."),
])
lignes_etude("proposition-regles-tables-tests.md", [
    (17, "sans condition", "Règle n° 1 « Offre cabinet » : condition du client abonné, gratuité pour toujours, plus de paiement par lien parmi les fonctions."),
    (26, "Offre de bienvenue", "Règle n° 10 : la phrase « 0 € pour tout cabinet vérifié, que vous vous inscriviez ou non » est fausse."),
    (54, "que vous vous inscriviez", "Règle n° 32 : même phrase."),
    (55, "Offre cabinet", "Règle n° 33 : l'abonnement du cabinet devient la gratuité sous condition."),
    (81, "tarifs_abonnement", "Table n° 1 : l'offre `offre_cabinet` du tarif porte la gratuité ; la commission de 20 centimes est un prix daté de plus (`tarifs_abonnement`)."),
    (87, "tarifs_fonctions", "Table n° 2 : statut des fonctions de l'offre."),
    (90, "neuf codes", "Retirer `paiement_par_lien` de la liste et dire « les huit codes »."),
    (103, "periodes_offre_cabinet", "Table n° 7 : une période commence quand la condition est remplie et finit quand elle se perd (nouveau motif de fin)."),
    (110, "lignes_facture_editeur", "Table n° 8 : objet `commission_paiement` ; `offre_cabinet` selon la condition."),
    (127, "Arrêt pour impayé", "Table n° 13 : selon le point 6."),
    (131, "seuil de clients", "Table n° 14 : utile avec un seuil de 1."),
    (132, "QCAB9 option b", "Table n° 15 : tombe."),
    (143, "six fonctions", "Tests : « six fonctions comprises » devient cinq ; ajouter condition gagnée, perdue, commission (une par paiement, isolation, facture, TVA)."),
    (151, "seuil", "Tests du seuil : 0 et 1 client abonné, au lieu de 4 et 5."),
    (152, "QCAB9 option b", "Tests : tombent."),
])

# ---------------- W29 / points ouverts ----------------
o.append("## 4. Lignes que W29 touche aussi")
o.append("")
o.append("Croisement avec `W29-proprietaire-vend/releve-cahier-et-plan.md` (parties 2 et 5) et `releve-regles.md`.")
o.append("")
o.append("### 4.1 Mêmes lignes")
o.append("")
o.append("| Ligne | W30 | W29 |")
o.append("|---|---|---|")
o.append("| `.claude/rules/integrations-et-paiement-en-ligne.md:34` (qui crée le lien ; « Sans « Paiement par lien », le mode ne se montre pas ») | F : la phrase tombe ; C : le coût s'annonce | A13 : la réserve du propriétaire s'efface |")
o.append("| `plan-parties/donnees/regles-par-partie.tsv` et `lignes-regles.tsv`, l. 2438 (copie de la règle ci-dessus) | données dérivées : se régénèrent | même ligne |")
o.append("| `4-a-faire-verifier-par-un-professionnel.md:10257` (R385) | C : annonce du coût | propriétaire qui vend |")
o.append("| `2-base-de-donnees/liens_paiement.md:67` (garde de l'auteur du lien) | C : annonce du coût | propriétaire qui vend |")
o.append("")
o.append("### 4.2 Mêmes fichiers, autres lignes")
o.append("")
o.append("| Fichier | Lignes W30 | Lignes W29 |")
o.append("|---|---|---|")
o.append("| `plan-parties/sortie/etablissement/factures.md` | 56 | 31, 60, 101, 102, 103, 105, 109, 116, 140 |")
o.append("| `plan-parties/sortie/etablissement/tableau-de-bord.donnees.md` | 48 | 20, 81 |")
o.append("| `plan-parties/sortie/etablissement/tableau-de-bord.donnees-2.md` | 27 | aucune |")
o.append("| `.claude/rules/cabinets.md` | 101 | 25 |")
o.append("| `.claude/rules/production-comptable-du-cabinet.md` | 28 à 30 (point ouvert 8) | 28 (C27, « Émettre ») : la l. 28 est commune si le point 8 la touche |")
o.append("| `.claude/rules/administration-de-l-editeur.md` | écran des commissions | 51 |")
o.append("| `5-plan-de-construction.md` (cahier) | voir le § 1 | 27 lignes, aucune de celles relevées ici |")
o.append("| Autres fichiers du cahier (`0-index.md`, `0-controle-verifier-isolation.md`, `partie-01-socle.md`, `4-a-faire`, `idees-des-pages.md`) | voir le § 1 | autres lignes que celles du 4.1 |")
o.append("")
o.append("W29 ne relève aucune mention dans `decoupage/autres.json`, `societe.json` et `cabinet.json` ; ses lignes de `decoupage/etablissement.json` ne sont pas citées par ce relevé. Ordre proposé : W29 d'abord sur les lignes du 4.1, puis W30.")
o.append("")
po = [
    "Transaction commissionnée : chaque paiement réussi par un lien, ni un lien créé ni un essai refusé (option a). Un paiement de trop-perçu ou de plusieurs factures compte-t-il une fois (une fois par paiement Stripe).",
    "Remboursement ou contestation : la commission est-elle rendue (argent : à l'éditeur). Aussi le remboursement partiel.",
    "Manière de prendre la commission : retenue par Stripe puis facturée chaque mois (option a) ou prélevée à part. Retenue HT ou TTC (0,20 € ou 0,24 € en métropole) ; TVA arrondie par paiement ou sur le total du mois (8,5 % de 20 centimes) ; territoires sans TVA. À vérifier sur la documentation de Stripe et les textes.",
    "Cabinet qui perd la condition (le seul client abonné part, arrête « Votre comptable » ou ne paie plus) : délai, puis accès réduit, sans rien effacer.",
    "Cabinet neuf sans client abonné : ce qu'il peut déjà faire.",
    "« Tout gratuit » : membres, place, bureaux, factures en plus sans limite ou non ; prix et limites sont à l'éditeur.",
    "Condition : le client doit-il avoir été invité (un client déjà sur PILIQI qui relie son cabinet compte-t-il) ; compte-t-il dès qu'il a « Votre comptable », pendant ses mois offerts, avant tout paiement.",
    "« La commission pour le comptable pour les clients qui sont dehors PILIQI » : un dossier non lié n'a aujourd'hui ni facture de vente ni lien de paiement (seules les factures d'un établissement en ont). Option a : il s'agit des honoraires du cabinet payés par lien (tous ses clients, inscrits ou non, puisque « c'est 0,20 € pour tout le monde ») ; option b : permettre au cabinet de facturer et d'encaisser pour le compte d'un dossier non lié, ce qui serait une fonction nouvelle, à étudier avec le droit des services de paiement.",
    "Un cabinet gratuit qui a des commissions : la facture de PILIQI est-elle la seule pièce qu'il reçoit (sans moyen de paiement ni impayé seulement si la retenue est TTC).",
    "R380 : PILIQI reste-t-il hors des services de paiement quand Stripe lui retient sa commission (à vérifier par un professionnel), et les conditions de Stripe Connect pour des frais de plateforme avec des comptes Standard.",
    "Question à l'Ordre sur l'avantage lié à un client (article 24 de l'ordonnance de 1945) : l'envoyer ou non (le prix n'est pas discuté).",
    "Plafond de la carte : sans « Paiement par lien », forfait et fonctions font 82 € ; le plafond reste à 79 € HT tant que l'éditeur ne dit rien d'autre.",
]
o.append("## 5. Points ouverts")
o.append("")
for i, p in enumerate(po, 1):
    o.append("%d. %s" % (i, p))
o.append("")
total = sum(compte.values())
o.append("## 6. Comptage")
o.append("")
o.append("Une mention est une ligne de fichier retenue (cahier, lignes citées de l'étude) ou une entrée de tableau (parties du plan, questions, groupes d'écrans). Les faux positifs (« Complète une pièce », « formules » de calcul, 0,20 € des factures en plus) sont écartés ; les lignes des jumeaux JSON ne sont pas comptées.")
o.append("")
o.append("| Source | Mentions |")
o.append("|---|---|")
for k in ["cahier (hors 6 et 7)", "cahiers 6 et 7 (geles)", "plan", "etude W28"]:
    o.append("| %s | %d |" % (k.replace("geles", "gelés").replace("etude", "étude"), compte[k]))
o.append("| **Total** | **%d** |" % total)
o.append("")

if erreurs:
    print("\n".join(erreurs)); sys.exit(1)
with open(SORTIE, "w", encoding="utf-8") as f:
    f.write("\n".join(o))
print(compte, total, len(po))

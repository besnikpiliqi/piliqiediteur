# Propositions pour les autres fichiers de règles, CLAUDE.md et la feuille de route.
R_ = ".claude/rules/"

def f(nom):
    return R_ + nom

TF = "« Abonnements · forfait et fonctions »"
ANC_TITRE = ("« Abonnements · formules »", TF)
ECRAN = ("« Changer votre formule et vos options »", "« Changer vos fonctions et vos options »")

E = []

# ---------------------------------------------------------------- achats-et-stock.md
E.append(("S", f("achats-et-stock.md"), 113, [("; dans les formules qui l'ont (voir « Abonnements · formules »), « Proposer depuis le stock bas » propose,", "; « Proposer depuis le stock bas », dans le forfait (voir « Abonnements · forfait et fonctions »), propose,")],
 "Consigne de l'éditeur : le stock et ses commandes, quantités proposées comprises, sont dans le forfait."))

# ---------------------------------------------------------------- activites-et-limites.md
E.append(("S", f("activites-et-limites.md"), 36, [("devis (dans la Simple, émis par « Émettre » seulement ; « Envoyer par e-mail » et le lien du devis dans l'Essentielle et au-dessus)", "devis (émis par « Émettre » dans le forfait ; « Envoyer par e-mail » et le lien du devis avec « Devis en ligne »)")],
 "Les devis sont dans le forfait ; leur envoi en ligne est la fonction « Devis en ligne »."))
E.append(("R", f("activites-et-limites.md"), 42,
 "    - charges avec la fonction « Charges » ; paiement d'une facture par un lien avec Stripe avec la fonction « Paiement par lien » (voir « Abonnements · forfait et fonctions »).",
 "Chaque chose suit sa fonction."))

# ---------------------------------------------------------------- administration-de-l-editeur.md
E.append(("S", f("administration-de-l-editeur.md"), 30, [("écriture, changement et retrait d'une formule propre à une société (voir « Abonnements · formules »)", "écriture, changement et retrait d'un forfait propre à une société (voir « Abonnements · forfait et fonctions »)")],
 "La formule propre devient un forfait propre."))
E.append(("R", f("administration-de-l-editeur.md"), 32,
 "  - Un forfait propre à une société (voir « Abonnements · forfait et fonctions ») porte l'identifiant de cette société ; la page publique, l'écran « Changer vos fonctions et vos options » d'une autre société et la facturation des autres sociétés ne le lisent jamais, par un filtre explicite et testé ; il ne se lit que dans l'espace de sa société et dans la fiche de l'éditeur (décision de Claude, option recommandée). Il part du forfait et des fonctions de la société, qu'il garde, et fixe, datés, son prix mensuel HT, son plafond, ses factures comprises par mois, le prix de la facture au-delà et ceux des options ; une fonction s'y ajoute ou s'en retire à son prix public, sous le plafond du devis (décision de Claude, option recommandée) ; il prend effet à la date que dit le devis accepté, sans l'annonce de trois mois d'un changement de prix ; une hausse de ses prix sans nouveau devis accepté, et son retrait par l'éditeur, suivent « Changement de prix » (voir « Abonnements ») ; retiré, la société garde ses fonctions, au forfait public et aux prix du jour, avec ses options et au plus 480 factures en plus ; la fiche de l'éditeur le montre sans ses prix, qui se lisent dans le geste à deux qui l'a écrit et dans « Factures de PILIQI » ; la page « Abonnement » de sa société le montre avec ses prix, et « Changer vos fonctions et vos options » le montre en tête, son nombre de factures et son paiement, chaque mois ou à l'année, que dit le devis, ne changeant que par un nouveau devis, demandé par « Demander un devis » avec le même sujet ; le quitter pour le forfait public, dans « Changer vos fonctions et vos options », est un retrait, qui prend effet le 1er du mois suivant, ou à la fin de l'année payée, la société y choisissant son nombre de factures, au plus 480 en plus (décision de Claude, option recommandée).",
 "Forfait propre (question Q10) ; la ligne du dépôt dit déjà « au plus 480 » aux deux endroits (lot W28, commit 0e2d87f8), la proposition aussi."))
E.append(("S", f("administration-de-l-editeur.md"), 52, [("et compte dans le forfait ;", "et compte dans les comptes de l'abonnement ;")],
 "« Forfait » ne nomme plus que la base de 13 €."))
E.append(("S", f("administration-de-l-editeur.md"), 58, [("et « Abonnements · formules », « Établissements du forfait »", "et « Abonnements · forfait et fonctions », « Établissements du forfait »")],
 "Renvoi au titre nouveau ."))
E.append(("S", f("administration-de-l-editeur.md"), 69, [("et les sociétés, cabinets, établissements (par territoire et par activité) et comptes sur l'index de leur état", "et les sociétés, cabinets, établissements (par territoire et par activité), comptes et fonctions prises sur l'index de leur état ou de leurs périodes")],
 "Les statistiques de l'éditeur comptent les fonctions prises, jamais par société (consigne de la tâche : espace de l'éditeur)."))
E.append(("S", f("administration-de-l-editeur.md"), 97, [("la fiche montre sa formule, son paiement (chaque mois ou à l'année, jusqu'au …), ses établissements, ses comptes et son nombre de factures choisis,", "la fiche montre son forfait, ses fonctions prises avec leurs dates, son forfait propre s'il en a un, son paiement (chaque mois ou à l'année, jusqu'au …), ses établissements, ses comptes et son nombre de factures choisis,")],
 "La fiche montre les fonctions au lieu de la formule."))

# ---------------------------------------------------------------- cabinet-hors-des-etablissements.md
E.append(("K", f("cabinet-hors-des-etablissements.md"), 40, "« Tenue dans PILIQI » n'existe qu'avec « Comptabilité » (comptabilite.md l. 15) et le lien qu'avec « Votre comptable » : rien à ajouter ici."))
E.append(("K", f("cabinet-hors-des-etablissements.md"), 44, "Mêmes raisons ; l'export comptable de l'étape 5 reste au comptable lié sans « Comptabilité » (comptabilite.md l. 13, question Q8)."))

# ---------------------------------------------------------------- cabinets.md
E.append(("S", f("cabinets.md"), 15, [
    ("- Dans la Complète du client (voir `abonnements-formules.md`), l'expert-comptable de la société", "- Avec la fonction « Votre comptable » du client (voir `abonnements-formules.md`), l'expert-comptable de la société"),
    ("comptabilité de la société et FEC compris (`comptabilite.md`)", "la comptabilité de la société et le FEC quand le client a « Comptabilité », ses charges quand il a « Charges » et sa TVA quand il a « TVA en temps réel » (`comptabilite.md`)")],
 "Le comptable n'existe qu'avec « Votre comptable » ; ce qu'il fait suit les autres fonctions (décision de l'éditeur)."))
E.append(("S", f("cabinets.md"), 16, [
    ("la « Tenue par mon cabinet », l'équipe", "la « Tenue par mon cabinet », quand le client a « Comptabilité », l'équipe"),
    ("et la télétransmission de la CA3 au titre du mandat d'un signataire vérifié ;", "et la télétransmission de la CA3 au titre du mandat d'un signataire vérifié, quand le client a « TVA en temps réel » et « Charges » ;"),
    ("l'expert-comptable déclaré note les CA3 qu'il dépose hors de PILIQI", "l'expert-comptable déclaré note, quand le client a « TVA en temps réel », les CA3 qu'il dépose hors de PILIQI")],
 "Liens entre les fonctions de la page de l'éditeur (version 8) ; la CA3 télétransmise par le cabinet lié suit la case « TVA en temps réel » (question Q16)."))
E.append(("S", f("cabinets.md"), 35, [
    ("prise de la Complète par une société dont l'invitation est « En attente »", "ajout de « Votre comptable » par une société dont l'invitation est « En attente »"),
    ("(voir « Abonnements · formules », « Un cabinet d'expertise comptable choisit »)", "(voir « Abonnements · forfait et fonctions », « Un cabinet d'expertise comptable a son abonnement à part »)")],
 "Le lien naît à l'ajout de « Votre comptable » ; renvoi à l'ancre nouvelle ; l'activité d'un cabinet sans établissement ouvert attend sa page dédiée (W28)."))
E.append(("S", f("cabinets.md"), 46, [("une société qui n'a pas pris la Complète", "une société qui n'a pas pris « Votre comptable »")],
 "« En attente » sans « Votre comptable »."))
E.append(("S", f("cabinets.md"), 48, [("ne choisit que son mot de passe et sa formule,", "ne choisit que son mot de passe, ses fonctions, « Votre comptable » cochée d'office, ses options et son paiement,")],
 "La page de l'invitation choisit les fonctions (question Q13)."))
E.append(("S", f("cabinets.md"), 52, [
    ("la personne choisit aussi sa formule, la Complète proposée d'office, puis voit", "la personne choisit aussi ses fonctions, « Votre comptable » cochée d'office, ses options et son paiement, puis voit"),
    ("Avec la Complète, le lien naît dans la même transaction. Avec une autre formule, la société est validée sans lien", "Avec « Votre comptable », le lien naît dans la même transaction. Sans elle, la société est validée sans lien"),
    ("dans la transaction où la société prend la Complète,", "dans la transaction où la société ajoute « Votre comptable »,"),
    ("« [Cabinet] attend votre lien : le lien avec un cabinet est dans la Complète. », rangée « En attente », avec « Changer votre formule et vos options »", "« [Cabinet] attend votre lien : il demande « Votre comptable ». », rangée « En attente », avec « Ajouter « Votre comptable » »"),
    ("La fenêtre où la société prend la Complète envoie", "La fenêtre où la société ajoute « Votre comptable » envoie"),
    ("rien ne s'écrit, ni formule ni lien", "rien ne s'écrit, ni fonction ni lien"),
    ("Complète et retrait, Complète et refus, deux prises de la Complète, Complète et tâche de chaque heure ont leur test", "ajout et retrait, ajout et refus, deux ajouts de « Votre comptable », ajout et tâche de chaque heure ont leur test"),
    ("la Complète se prend sans lien et l'invitation prend fin", "« Votre comptable » s'ajoute sans lien et l'invitation prend fin"),
    ("si vous prenez la Complète maintenant, elle prend fin, sans lien.", "si vous ajoutez « Votre comptable » maintenant, elle prend fin, sans lien.")],
 "La prise de la Complète devient l'ajout de « Votre comptable », avec les mêmes gardes et les mêmes tests de concurrence."))
E.append(("S", f("cabinets.md"), 54, [
    ("par une société hors de la Complète", "par une société sans « Votre comptable »"),
    ("« Passer à la Complète et accepter », un seul geste, avec les gardes d'un changement de formule (voir `abonnements-formules.md`)", "« Ajouter « Votre comptable » et accepter », un seul geste, avec les gardes de l'ajout d'une fonction (voir `abonnements-formules.md`)")],
 "Même geste, pour la fonction « Votre comptable » ; l'ancre « Une demande de rattachement reçue » reste."))
E.append(("S", f("cabinets.md"), 55, [
    ("dans la Complète et non résiliée", "qui a « Votre comptable » et n'est pas résiliée"),
    ("hors de la Complète, la page dit « Le lien avec un cabinet est dans la Complète. », avec « Passer à la Complète »", "sans elle, la page dit « « Votre comptable » n'est pas dans votre abonnement. », le propriétaire y voyant « Ajouter cette fonction »")],
 "Désigner un cabinet demande « Votre comptable » ; message commun des fonctions."))
E.append(("S", f("cabinets.md"), 74, [
    ("dans une société validée, dans la Complète, qui n'est ni un cabinet", "dans une société validée qui a « Votre comptable » et n'est ni un cabinet"),
    ("une société suspendue dans la Complète le peut encore", "une société suspendue qui a « Votre comptable » le peut encore")],
 "Déclarer un expert-comptable demande « Votre comptable »."))
E.append(("S", f("cabinets.md"), 92, [("a fait dans l'espace de la société :", "a fait dans l'espace de la société, ce que les fonctions de la société y ont fait naître :")],
 "Sans « Comptabilité », il n'y a que les écritures générées ; sans « Charges » ou « TVA en temps réel », ni charges ni CA3."))
E.append(("K", f("cabinets.md"), 93, "Ne vaut que là où « Tenue dans PILIQI » existe, c'est-à-dire avec « Comptabilité » (comptabilite.md l. 15) ; la « Tenue par mon cabinet » demande « Votre comptable » (comptabilite.md l. 17)."))
E.append(("R", f("cabinets.md"), 97,
 "  - L'abonnement d'un cabinet suit sa page dédiée (voir « Abonnements · forfait et fonctions », « Un cabinet d'expertise comptable a son abonnement à part ») ; chaque client, invité ou venu par la déclaration de son expert-comptable, paie le sien ; le lien et la déclaration ne valent qu'avec « Votre comptable » du client, et un client qui la retire voit le lien finir le jour où le retrait prend effet (décision de l'éditeur, précisée par Claude, option recommandée).",
 "L'abonnement du cabinet attend sa page dédiée (W28) ; le côté du client suit la carte."))

# ---------------------------------------------------------------- catalogue.md
E.append(("S", f("cabinets.md"), 99, [("et aucun choix de formule ou d'option ne montre", "et aucun choix de son abonnement ne montre")],
 "Abonnement du cabinet, page dédiée (W28) : seuls les mots des quatre formules s'effacent, « selon son abonnement » renvoyant à cette page sans rien en décider, comme la ligne 101 le dit déjà des notes de frais ; la ligne attend W28."))
E.append(("S", f("cabinets.md"), 100, [("prélèvement et, dans la Complète, paiement en ligne ;", "prélèvement et, selon son abonnement, paiement en ligne ;")],
 "Abonnement du cabinet, page dédiée (W28) : seuls les mots des quatre formules s'effacent, « selon son abonnement » renvoyant à cette page sans rien en décider, comme la ligne 101 le dit déjà des notes de frais ; la ligne attend W28."))
E.append(("S", f("cabinets.md"), 101, [("paiement en ligne dans la Complète,", "paiement en ligne selon son abonnement,")],
 "Abonnement du cabinet, page dédiée (W28) : seuls les mots des quatre formules s'effacent, « selon son abonnement » renvoyant à cette page sans rien en décider, comme la ligne 101 le dit déjà des notes de frais ; la ligne attend W28."))
E.append(("K", f("cabinets.md"), 102, "Abonnement du cabinet, page dédiée (W28) : la ligne ne cite aucune formule et reste telle quelle ; ce que montre le choix de l'abonnement d'un cabinet attend W28."))
E.append(("S", f("catalogue.md"), 83, [("  - Remise de fidélité : dans les formules qui l'ont (voir « Abonnements · formules »), l'établissement fixe", "  - Remise de fidélité : dans le forfait (voir « Abonnements · forfait et fonctions »), l'établissement fixe")],
 "Consigne de l'éditeur : la remise de fidélité passe dans le forfait ; lois-a-relire.md l. 50 cite cette phrase et change avec elle."))

# ---------------------------------------------------------------- charges-et-tva.md
E.append(("S", f("charges-et-tva.md"), 12, [("dans toute société de l'Étendue ou de la Complète (voir « Abonnements · formules »), cabinet d'expertise comptable compris, une page « Charges »", "dans toute société qui a la fonction « Charges » (voir « Abonnements · forfait et fonctions »), un cabinet d'expertise comptable suivant sa page dédiée, une page « Charges »")],
 "La page « Charges » suit sa fonction ; le cabinet attend sa page dédiée (W28)."))
E.append(("K", f("charges-et-tva.md"), 17, "La page n'existe qu'avec « Charges » et un comptable qu'avec « Votre comptable » (abonnements-formules.md l. 28 et 32) : la règle tient telle quelle."))
E.append(("K", f("charges-et-tva.md"), 19, "Mêmes raisons qu'à la ligne 17."))
E.append(("R", f("charges-et-tva.md"), 94,
 "- Les charges, leur tableau, leurs exports, les notes de frais, les indemnités kilométriques et « Importer en charge » sont dans la fonction « Charges » (voir « Abonnements · forfait et fonctions ») ; le propriétaire valide tant qu'aucun comptable ne valide les charges de la société (ci-dessus, « Le propriétaire ne valide que quand ») ; avec « Votre comptable », un cabinet lié ou un expert-comptable déclaré qui a « Charges : voir, ajouter, saisir et valider » valide seul, sauf un cabinet lié qui n'est pas actif ou sans signataire valable, qui ne compte pas comme comptable qui valide (décision de Claude, option recommandée).",
 "Les charges suivent leur fonction ; la validation par le comptable demande « Votre comptable » (décision de l'éditeur)."))

# ---------------------------------------------------------------- comptabilite-cloture-banque-et-tresorerie.md
E.append(("S", f("comptabilite-cloture-banque-et-tresorerie.md"), 34, [("- Banque (décision de Claude, option recommandée) :", "- Banque, avec « Trésorerie » ou « Comptabilité », le lettrage, le compte d'attente et l'affectation en écritures avec « Comptabilité » seule (décision de Claude, option recommandée) :")],
 "La page de l'éditeur ne range pas la banque : elle va avec « Trésorerie » ou « Comptabilité » (question Q7) ; l'ancre « Banque » reste."))
E.append(("S", f("comptabilite-cloture-banque-et-tresorerie.md"), 49, [
    ("  - La page « Trésorerie », pour qui voit les finances", "  - La page « Trésorerie », avec cette fonction, pour qui voit les finances"),
    ("la TVA estimée par `TvaDeLaPeriode` et les échéances", "la TVA estimée par `TvaDeLaPeriode`, avec « TVA en temps réel », et les échéances")],
 "La page suit « Trésorerie » ; la TVA estimée demande « TVA en temps réel » (décision de l'éditeur)."))
E.append(("S", f("comptabilite-cloture-banque-et-tresorerie.md"), 50, [
    ("dans les formules qui l'ont (voir « Abonnements · formules »)", "avec la fonction « Trésorerie » (voir « Abonnements · forfait et fonctions »)"),
    ("les charges validées dont la date de paiement", "avec « Charges », les charges validées dont la date de paiement")],
 "Les semaines à venir suivent « Trésorerie », les charges à venir « Charges »."))
E.append(("S", f("comptabilite-cloture-banque-et-tresorerie.md"), 54, [("- Trésorerie et CA3 (décision de Claude, option recommandée) : l'échéance", "- Trésorerie et CA3 (décision de Claude, option recommandée) : avec « TVA en temps réel », l'échéance")],
 "Sans « TVA en temps réel », aucune échéance de TVA dans la « Trésorerie »."))

# ---------------------------------------------------------------- comptabilite.md
E.append(("S", f("comptabilite.md"), 12, [("- Dans la Complète (voir « Abonnements · formules »), PILIQI tient", "- Avec la fonction « Comptabilité » (voir « Abonnements · forfait et fonctions »), PILIQI tient")],
 "La comptabilité générale suit sa fonction ; grisée au régime micro (abonnements-formules.md, « Ce qui ne sert pas à une société »)."))
E.append(("S", f("comptabilite.md"), 13, [
    ("  - Dans les autres formules, chaque exercice est « Tenue hors de PILIQI »", "  - Tenue sans la fonction : sans « Comptabilité », chaque exercice est « Tenue hors de PILIQI »"),
    ("la TVA en temps réel, la CA3 notée, les charges et la « Trésorerie » de l'Étendue marchent sans elle", "« TVA en temps réel », la CA3 notée, « Charges » et « Trésorerie » marchent sans elle, chacune avec sa fonction"),
    ("Hors de la Complète, l'export se télécharge par le propriétaire seul, avec la double authentification,", "Sans « Comptabilité », l'export se télécharge par le propriétaire et, avec « Votre comptable », par le cabinet lié ou l'expert-comptable déclaré, avec la double authentification,")],
 "Nouvelle ancre « Tenue sans la fonction » (citée par regime-micro-et-reel.md l. 29) ; export par le comptable lié (question Q8)."))
E.append(("S", f("comptabilite.md"), 14, [("- Le FEC de la société se produit et se télécharge", "- Avec « Comptabilité », le FEC de la société se produit et se télécharge")],
 "Le FEC, nom légal, demande « Comptabilité » ; le comptable n'existe qu'avec « Votre comptable »."))
E.append(("S", f("comptabilite.md"), 15, [("- Dans la Complète, le propriétaire choisit, depuis l'espace de sa société, la tenue de chaque exercice", "- Tenue de chaque exercice : avec « Comptabilité », le propriétaire choisit, depuis l'espace de sa société, la tenue de chaque exercice")],
 "Nouvelle ancre « Tenue de chaque exercice » (citée par regime-micro-et-reel.md l. 28)."))
E.append(("K", f("comptabilite.md"), 16, "« Par défaut » se lit sous la ligne 15, qui pose déjà la condition « avec « Comptabilité » »."))
E.append(("S", f("comptabilite.md"), 17, [("  - « Tenue par mon cabinet », seulement quand le lien ouvre", "  - « Tenue par mon cabinet », seulement avec « Votre comptable » et quand le lien ouvre")],
 "La tenue par le cabinet demande « Comptabilité » (ligne 15), et donc « Charges », ajoutée d'elle-même, et « Votre comptable »."))
E.append(("S", f("comptabilite.md"), 18, [("dans la Complète comme dans les autres formules, personne", "avec comme sans « Comptabilité », personne")],
 "Plus de formule."))
E.append(("K", f("comptabilite.md"), 19, "Le comptable n'existe qu'avec « Votre comptable » et « Tenue dans PILIQI » qu'avec « Comptabilité » : la règle tient telle quelle."))
E.append(("K", f("comptabilite.md"), 20, "Mêmes raisons qu'à la ligne 19."))
E.append(("K", f("comptabilite.md"), 21, "Mêmes raisons qu'à la ligne 19."))

# ---------------------------------------------------------------- comptes-et-equipe.md
E.append(("S", f("comptes-et-equipe.md"), 101, [("changer la formule, les options, le nombre de factures ou le paiement (chaque mois ou à l'année), annuler une baisse à venir", "changer les fonctions, les options, le nombre de factures ou le paiement (chaque mois ou à l'année), annuler un retrait à venir")],
 "Gestes réservés au propriétaire, nommés pour la carte."))

# ---------------------------------------------------------------- connexion-et-securite.md
E.append(("S", f("connexion-et-securite.md"), 44, [("changer la formule, les options, le nombre de factures ou le paiement (chaque mois ou à l'année), annuler une baisse à venir", "changer les fonctions, les options, le nombre de factures ou le paiement (chaque mois ou à l'année), annuler un retrait à venir")],
 "Double authentification pour les gestes de la carte."))

# ---------------------------------------------------------------- declaration-de-tva.md
E.append(("S", f("declaration-de-tva.md"), 23, [("voit la TVA de la société quand son lien ou sa déclaration", "voit la TVA de la société, quand elle a « TVA en temps réel » et que son lien ou sa déclaration")],
 "Le comptable ne voit la TVA qu'avec « TVA en temps réel » chez la société (décision de Claude, option recommandée ; question Q16)."))
E.append(("K", f("declaration-de-tva.md"), 24, "La page « TVA » n'existe qu'avec « TVA en temps réel », qui ajoute « Charges », et un cabinet lié qu'avec « Votre comptable » : la règle tient telle quelle."))
E.append(("K", f("declaration-de-tva.md"), 27, "Mêmes raisons qu'à la ligne 24 ; la préparation par le cabinet suit abonnements-formules.md, « Liens entre les fonctions »."))
E.append(("S", f("declaration-de-tva.md"), 52, [("une société sans cabinet lié, un cabinet d'expertise comptable pour sa propre TVA compris, note", "une société sans cabinet lié qui a « TVA en temps réel », ainsi qu'un cabinet d'expertise comptable pour sa propre TVA, note")],
 "La CA3 notée d'une société « Entreprise » suit « TVA en temps réel » ; un cabinet note la CA3 de sa propre TVA comme aujourd'hui, sans fonction : son abonnement attend sa page dédiée (W28), rien n'en est décidé ici."))

# ---------------------------------------------------------------- demandes-repetees.md
E.append(("S", f("demandes-repetees.md"), 32, [("changer la formule, les options, le nombre de factures ou le paiement (chaque mois ou à l'année) et annuler une baisse à venir, ces derniers avec l'avant et l'après,", "changer les fonctions, les options, le nombre de factures ou le paiement (chaque mois ou à l'année) et annuler un retrait à venir, ces derniers avec l'avant et l'après, chaque fonction ajoutée ou retirée avec son propre jeton,")],
 "Chaque ajout ou retrait de fonction porte son jeton et son avant et après."))

# ---------------------------------------------------------------- demonstration.md
E.append(("F", f("demonstration.md"),
 "- La démonstration montre la carte : une société au forfait seul, une société avec des fonctions dont le forfait et les fonctions dépassent 79 € HT, sa facture de PILIQI avec la ligne du plafond, une fonction absente avec son message et « Ajouter cette fonction », et la page publique des abonnements (voir « Abonnements · forfait et fonctions ») (décision de Claude, option recommandée).",
 "La démonstration montre la carte (consigne de la tâche : démonstration)."))

# ---------------------------------------------------------------- devis.md
E.append(("R", f("devis.md"), 73,
 "- Sans « Devis en ligne », un devis s'émet par « Émettre » seulement (remis en main propre, imprimé ou envoyé hors de PILIQI) et l'établissement note l'accord ou le refus ; « Envoyer par e-mail », le lien du devis, la réponse du client en ligne et le contrat de location accepté par le même lien viennent avec « Devis en ligne » (voir « Abonnements · forfait et fonctions ») ; un devis déjà envoyé par son lien reste acceptable jusqu'à sa date quand la société retire la fonction (décision de l'éditeur, précisée par Claude, option recommandée).",
 "Les devis sont dans le forfait, leur envoi en ligne est « Devis en ligne »."))

# ---------------------------------------------------------------- documents-de-vente.md

# ---------------------------------------------------------------- ecrans.md
E.append(("K", f("ecrans.md"), 100, "Menu de l'espace du cabinet : attend la page dédiée de l'abonnement du cabinet (W28) ; ne parle pas de formule."))

# ---------------------------------------------------------------- emails-audit-fichiers.md
E.append(("S", f("emails-audit-fichiers.md"), 49, [("formule, options, nombre de factures ou paiement changés, avec l'avant et l'après, baisse à venir annulée", "fonctions, options, nombre de factures ou paiement changés, avec l'avant et l'après, retrait à venir annulé")],
 "Journal d'audit des gestes de la carte."))
E.append(("F", f("emails-audit-fichiers.md"),
 "- Place des fichiers déposés (1 Go et place comparée à chaque dépôt : décision de l'éditeur ; le reste : décision de Claude, option recommandée) : comptent dans la place d'une société « Entreprise » les seuls fichiers que ses comptes déposent comme pièce d'un achat, d'un avoir fournisseur, d'une charge ou d'une note de frais, document joint ou document d'une fiche de fournisseur, ou pièce jointe d'un échange avec son comptable, chacun pour sa taille reçue, jamais sa copie nettoyée ni son PDF ; ne comptent jamais les documents faits par PILIQI, les factures électroniques reçues, jamais bloquées, les pièces du livre de police, les pièces de la vérification de la société, les pièces d'un chantier, l'attestation d'assurance, le logo, le fichier d'un import, les pièces d'une fiche de stock, la carte grise ni ce que dépose le comptable, ni aucun fichier que l'on télécharge depuis PILIQI (fichier d'une période, export, PDF) ; sans « Stockage », la place est de 1 Go (1 073 741 824 octets) pour toute la société ; à 80 %, l'« À faire » de l'espace de la société et un e-mail le disent au propriétaire, avec « Ajouter « Stockage » », et à l'administrateur qui a accès à tous les établissements, sans bouton ; un dépôt qui la dépasserait est refusé par le serveur, sans rien écrire : « Votre place de 1 Go est pleine : ajoutez « Stockage » pour déposer ce fichier. », le propriétaire y voyant « Ajouter cette fonction » ; l'achat se valide alors sans sa pièce, marqué « pièce du fournisseur manquante » (voir « Achats et stock »), et la charge reste à valider jusqu'à sa pièce (voir « Charges et TVA ») ; rien ne s'efface jamais pour faire de la place ; la place utilisée est une ligne par société dans `place_documents` (`BelongsToSociete`), mise à jour dans la transaction de chaque dépôt compté et de chaque effacement qui retire un fichier compté, avec comme sans « Stockage » : dans la transaction de chaque dépôt compté, sous le verrou de cette ligne, elle plus la taille du fichier se compare à la place comprise (`tarifs_abonnement`), puis le fichier s'enregistre et elle monte, avec son test du groupe `concurrence` ; elle ne baisse que dans la transaction d'un effacement de la liste fermée qui retire un fichier compté (voir « Conservation et effacements »), et le contrôle de chaque nuit la refait depuis les fichiers comptés, sous le même verrou (voir « Vitesse et tables de totaux ») ; un cabinet d'expertise comptable suit sa page dédiée.",
 "Décision de l'éditeur : 1 Go compris, « Stockage » pour une place sans limite ; ce qui compte et la place pleine sont des options a de Claude (questions Q2 et Q3) ; les fichiers qui ne comptent pas sont nommés un à un ; 1 Go se compte comme les 10 Mo d'un fichier (1 024 × 1 024 × 1 024 octets), comme le recommande l'étude du stockage (sa question Q5)."))

# ---------------------------------------------------------------- facture-electronique.md
E.append(("S", f("facture-electronique.md"), 43, [("; dans la Simple et l'Essentielle, elle se range, se lit et se télécharge, sans import", "; sans « Charges », elle se range, se lit et se télécharge, sans import")],
 "L'import en charge suit « Charges »."))
E.append(("R", f("facture-electronique.md"), 124,
 "- « Importer en charge » vient avec la fonction « Charges » (voir « Abonnements · forfait et fonctions ») ; sans elle, une facture reçue de frais se range, se lit et se télécharge, sans import.",
 "L'import en charge suit « Charges » ; l'ancre « une facture reçue de frais se range » reste (ligne 43)."))

# ---------------------------------------------------------------- guichet-unique-oss.md
E.append(("R", f("guichet-unique-oss.md"), 90,
 "- Guichet unique dans le forfait (décision de Claude, option recommandée) : l'inscription, la vente au taux du pays du client, la déclaration préparée, ses notes et son registre sont dans le forfait ; la page « Guichet unique (OSS) » se trouve depuis « Ventes à distance dans l'Union », et aussi depuis la page « TVA » avec « TVA en temps réel ».",
 "Nouvelle ancre « Guichet unique dans le forfait » (citée par abonnements-formules.md l. 20)."))

# ---------------------------------------------------------------- hebergement, inscription, livre de police, paiements, société, tableau de bord

# ---------------------------------------------------------------- integrations-et-paiement-en-ligne.md
E.append(("S", f("integrations-et-paiement-en-ligne.md"), 34, [("Hors de la Complète, le mode ne se montre pas ; dans la Complète sans compte connecté, il se montre grisé", "Sans « Paiement par lien », le mode ne se montre pas ; avec elle et sans compte connecté, il se montre grisé")],
 "Le paiement par lien suit sa fonction."))

# ---------------------------------------------------------------- isolation-cabinets.md
E.append(("S", f("isolation-cabinets.md"), 21, [("    - pour préparer la CA3 d'un client lié,", "    - pour préparer la CA3 d'un client lié qui a « TVA en temps réel »,")],
 "La CA3 préparée par le cabinet demande « TVA en temps réel » chez le client (et « Charges », ajoutée d'elle-même) (question Q16)."))

# ---------------------------------------------------------------- isolation-espace-de-la-societe.md
E.append(("S", f("isolation-espace-de-la-societe.md"), 51, [("sur la page « Trésorerie », pour les mêmes personnes,", "sur la page « Trésorerie », avec la fonction « Trésorerie », pour les mêmes personnes,")],
 "La page « Trésorerie » suit sa fonction."))
E.append(("K", f("isolation-espace-de-la-societe.md"), 54, "Les écritures générées s'écrivent avec comme sans « Comptabilité » ; ce qui s'en lit suit comptabilite.md : la règle d'isolation tient telle quelle."))
E.append(("S", f("isolation-espace-de-la-societe.md"), 73, [
    ("l'onglet « Semaines à venir » de la « Trésorerie » ne lit,", "l'onglet « Semaines à venir » de la « Trésorerie », avec cette fonction, ne lit,"),
    ("les charges qu'il voit dont la date de paiement", "les charges qu'il voit, avec « Charges », dont la date de paiement")],
 "Les semaines à venir suivent « Trésorerie », leurs charges « Charges »."))

# ---------------------------------------------------------------- isolation-et-lectures.md
E.append(("S", f("isolation-et-lectures.md"), 42, [("  - son abonnement, ses suspensions,", "  - son abonnement, ses fonctions prises, datées, ses suspensions,")],
 "Ce qu'une société lit d'elle-même comprend ses fonctions."))
E.append(("K", f("isolation-et-lectures.md"), 79, "Renvoie à abonnements.md, dont la ligne 91 nomme désormais la lecture des fonctions."))

# ---------------------------------------------------------------- lois-a-relire.md
E.append(("S", f("lois-a-relire.md"), 50, [("« Remise de fidélité : dans les formules »", "« Remise de fidélité : dans le forfait »")],
 "Citation mise à jour avec catalogue.md l. 83."))
E.append(("K", f("lois-a-relire.md"), 183, "Le fichier garde son nom et la ligne citée garde son début (« Les conditions générales, acceptées avant ») ; les lois relues valent pour la carte."))

# ---------------------------------------------------------------- nouveau-piliqi.md
E.append(("S", f("nouveau-piliqi.md"), 31, [("L83 (quatre formules, options, factures comptées, paiement à l'année)", "L83 (forfait, fonctions et plafond, options, factures comptées, place des fichiers déposés, paiement à l'année)")],
 "Le lot L83 code la carte."))
E.append(("S", f("nouveau-piliqi.md"), 37, [("les formules d'abonnement", "le forfait, les fonctions et leurs prix")],
 "Le site public montre la carte."))

# ---------------------------------------------------------------- paiements-et-avoirs.md

# ---------------------------------------------------------------- production-comptable-du-cabinet.md
E.append(("K", f("production-comptable-du-cabinet.md"), 16, "« Tenue dans PILIQI » et « Tenue par mon cabinet » n'existent qu'avec « Comptabilité » (comptabilite.md l. 15 et 17) : la règle tient telle quelle."))
E.append(("S", f("production-comptable-du-cabinet.md"), 23, [("- « Tenue par mon cabinet » (décision de Claude, option recommandée) :", "- « Tenue par mon cabinet », avec « Comptabilité » et « Votre comptable » chez le client, « Comptabilité » retirée finissant la tenue le jour où le retrait prend effet (décision de Claude, option recommandée) :")],
 "La tenue par le cabinet suit les deux fonctions (question Q9)."))
E.append(("K", f("production-comptable-du-cabinet.md"), 38, "Les comptes annuels de la société n'existent qu'avec « Comptabilité » : la règle tient telle quelle."))

# ---------------------------------------------------------------- prorata-et-credit-de-tva.md
E.append(("S", f("prorata-et-credit-de-tva.md"), 8, [("(formules, comptes et droits)", "(fonction « Charges », comptes et droits)")],
 "Plus de formule."))

# ---------------------------------------------------------------- regime-micro-et-reel.md
E.append(("S", f("regime-micro-et-reel.md"), 12, [
    ("PILIQI ne lui tient, dans chaque formule, que ses livres obligatoires", "PILIQI ne lui tient, dans le forfait, que ses livres obligatoires"),
    ("PILIQI tient ce que la loi demande à ce régime, selon la formule ;", "PILIQI tient ce que la loi demande à ce régime avec « Comptabilité », grisée tant qu'aucun régime réel n'est enregistré (voir « Abonnements · forfait et fonctions », « Ce qui ne sert pas à une société ») ;")],
 "Consigne de l'éditeur : « Comptabilité » grisée au régime micro, sauf un régime réel enregistré."))
E.append(("S", f("regime-micro-et-reel.md"), 26, [
    ("dès son enregistrement, dans la Complète, la tenue du premier exercice se choisit", "dès son enregistrement, avec « Comptabilité », la tenue du premier exercice se choisit"),
    ("et hors de la Complète le message de la ligne suivante s'affiche.", "et sans elle le message de la ligne suivante s'affiche.")],
 "La Complète devient « Comptabilité »."))
E.append(("S", f("regime-micro-et-reel.md"), 28, [
    ("  - dans la Complète, la comptabilité générale de la société", "  - avec « Comptabilité », la comptabilité générale de la société"),
    ("(voir « Comptabilité de la société », « Dans la Complète, le propriétaire choisit »)", "(voir « Comptabilité de la société », « Tenue de chaque exercice »)")],
 "La Complète devient « Comptabilité » ; renvoi à l'ancre nouvelle."))
E.append(("R", f("regime-micro-et-reel.md"), 29,
 "  - sans « Comptabilité », chaque exercice est « Tenue hors de PILIQI » (voir « Comptabilité de la société », « Tenue sans la fonction ») ; la page de la comptabilité dit au propriétaire « Votre entreprise n'est plus au régime micro : la loi lui demande une comptabilité, que PILIQI tient avec « Comptabilité ». », avec « Ajouter cette fonction » (C. com., L. 123-12, allégé au régime réel simplifié par L. 123-25 à L. 123-27 ; à la déclaration contrôlée, CGI, art. 99) ; dès qu'un régime réel est enregistré, même pour une date à venir, un message marqué « Important », en tête de l'« À faire » de l'espace de la société, comme les alertes du régime micro, rappelle au propriétaire les fonctions : « Votre entreprise passe au régime réel : la loi lui demande une comptabilité. Dans PILIQI, « Comptabilité » la tient, et « Votre comptable » la partage avec votre comptable. Ajoutez les fonctions qui vous conviennent. », avec « Changer vos fonctions et vos options » ; il reste jusqu'à l'ajout de « Comptabilité », ou jusqu'à ce que le propriétaire choisisse « J'ai compris », ce choix gardé au journal d'audit de la société ; avec « Comptabilité », il ne s'affiche pas (message : décision de l'éditeur ; place, texte et « J'ai compris » : décision de Claude, option recommandée) ;",
 "Les formules deviennent les fonctions ; renvoi à l'ancre nouvelle ; le message garde sa place et sa forme."))
E.append(("S", f("regime-micro-et-reel.md"), 30, [("ou au propriétaire hors de la Complète", "ou au propriétaire sans « Comptabilité »")], "La Complète devient « Comptabilité »."))
E.append(("S", f("regime-micro-et-reel.md"), 31, [("hors de la Complète, « Recettes » de l'espace de la société dit", "sans « Comptabilité », « Recettes » de l'espace de la société dit")], "La Complète devient « Comptabilité »."))

# ---------------------------------------------------------------- societe-et-etablissements.md
E.append(("R", f("societe-et-etablissements.md"), 54,
 "  - L'abonnement (étape 12) compte les établissements de toute société « Entreprise » ; celui d'un cabinet d'expertise comptable suit sa page dédiée (voir « Abonnements · forfait et fonctions », « Un cabinet d'expertise comptable a son abonnement à part »).",
 "Le cabinet attend sa page dédiée (W28)."))

# ---------------------------------------------------------------- tableau-de-bord.md
E.append(("S", f("tableau-de-bord.md"), 59, [
    ("les entrées de « Abonnements · formules » (seuils des factures : « À 80 % du nombre de factures du mois » ; renouvellement de l'année : « Passer à l'année prend effet » ; compte de plus : « Les comptes de membre d'un établissement cédé »)",
     "les entrées de « Abonnements · forfait et fonctions » (seuils des factures : « À 80 % du nombre de factures du mois » ; renouvellement de l'année : « Passer à l'année prend effet » ; compte de plus : « Un compte suspendu compte »), de « E-mails, journal d'audit, téléchargements, fichiers reçus » (place des fichiers : « Place des fichiers déposés »)"),
    ("demande de rattachement hors de la Complète : « Une demande de rattachement reçue »", "demande de rattachement sans « Votre comptable » : « Une demande de rattachement reçue »")],
 "Renvois au titre et aux ancres nouveaux ; corrige au passage le renvoi « Les comptes de membre d'un établissement cédé », qu'aucune ligne n'a."))
E.append(("K", f("tableau-de-bord.md"), 91, "« À faire » de l'abonnement d'un cabinet : attend sa page dédiée (W28) ; ne parle pas de formule."))

# ---------------------------------------------------------------- vitesse-et-tables-de-totaux.md
E.append(("S", f("vitesse-et-tables-de-totaux.md"), 18, [("`lignes_a_lettrer`, table de la société, ou du cabinet pour un dossier (ci-dessous, « `lignes_a_lettrer` (table de la société »),", "`lignes_a_lettrer`, table de la société, ou du cabinet pour un dossier (ci-dessous, « `lignes_a_lettrer` (table de la société »), la place des fichiers déposés, table de la société (voir « E-mails, journal d'audit, téléchargements, fichiers reçus », « Place des fichiers déposés »),")],
 "La place utilisée est une table de totaux de la société (décision de l'éditeur : place comparée à chaque dépôt) ; le fichier garde son nom et l'ancre « Le compte s'écrit dans la transaction » reste."))
E.append(("S", f("vitesse-et-tables-de-totaux.md"), 61, [("aucune table de totaux, et aucune liste ni aucun compteur ne lit un fichier ;", "aucune table de totaux, hors la place des fichiers déposés, tenue à chaque dépôt (voir « E-mails, journal d'audit, téléchargements, fichiers reçus », « Place des fichiers déposés »), et aucune liste ni aucun compteur ne lit un fichier ;")],
 "La place des fichiers déposés est la seule exception."))
E.append(("S", f("vitesse-et-tables-de-totaux.md"), 91, [("et la formule en vigueur, une ligne ;", "et le forfait et les fonctions prises en vigueur, sur l'index (societe_id, debut) de leurs périodes, quelques lignes ;")],
 "La page « Abonnement » lit les fonctions en vigueur par un index."))

# ---------------------------------------------------------------- CLAUDE.md et feuille de route
E.append(("S", "CLAUDE.md", 67, [("| Abonnements : formule de la société,", "| Abonnements : forfait et fonctions de la société,")], "Le sommaire suit la carte."))
E.append(("R", "CLAUDE.md", 68,
 "| Abonnements, suite : le forfait et les neuf fonctions, leurs liens et leur plafond, cabinet à part, menus et contrôle des fonctions, options (établissements, comptes, factures en plus), factures comptées et alertes, place des fichiers déposés, ajout et retrait d'une fonction et leurs gardes, ce que cache un retrait, prix gardés, paiement à l'année, conditions générales | `abonnements-formules.md` |",
 "Le sommaire suit la carte ; le fichier garde son nom."))
E.append(("S", "CLAUDE.md", 72, [("tenue selon la formule,", "tenue selon la fonction « Comptabilité »,")], "Le sommaire suit la carte."))
E.append(("S", ".claude/feuille-de-route.md", 26, [("dans la formule Complète seule (`abonnements-formules.md`)", "avec la fonction « Paiement par lien » (`abonnements-formules.md`)")], "Étape 11 : la fonction « Paiement par lien »."))
E.append(("S", ".claude/feuille-de-route.md", 27, [
    ("plans, limites, fonctionnalités par plan,", "forfait, fonctions et leur plafond, options (établissements, comptes, factures en plus),"),
    ("un cabinet d'expertise comptable comme les clients qu'il invite ;", "un cabinet d'expertise comptable selon sa page dédiée ;"),
    ("hors la formule de la société et la garde de ses fonctions,", "hors les fonctions de la société et leur garde,")],
 "Étape 12 : la carte ; le cabinet attend sa page dédiée (W28)."))

# ---------------------------------------------------------------- tables-de-la-base.md
E.append(("F", f("tables-de-la-base.md"), "## Tables de l'abonnement",
 "Une section à part, à la fin du fichier, et non sous « Modèles » : aucune ligne ne s'insère au milieu d'un fichier existant, et le fichier n'a pas de section des fiches, qui s'écrivent dans le fichier de chaque partie (ligne 14)."))
E.append(("F", f("tables-de-la-base.md"),
 "- Abonnement (chaque case dans une table : décision de l'éditeur ; le reste : décision de Claude, option recommandée) : le forfait et ce qu'il comprend, le plafond, la remise à l'année, chaque fonction, chaque option et la place comprise sont des lignes de tables, jamais des valeurs écrites dans le code : `tarifs_abonnement` et `tarifs_fonctions`, tables du site (ci-dessus, « Niveaux »), datées, figées et sans suppression, où seul l'éditeur ajoute un prix daté et que PILIQI lit seulement ; `tarifs_propres`, le forfait propre d'une société, `reglages_abonnement` et `fonctions_societe`, tables de la société (`BelongsToSociete`), et la place utilisée, une ligne par société dans `place_documents` (`BelongsToSociete`), mise à jour dans la transaction de chaque dépôt compté et de chaque effacement qui retire un fichier compté, chacune avec ses clés composées, ses unicités, sa sécurité au niveau des lignes et ses tests, les tables datées avec leur refus des chevauchements ; leurs fiches s'écrivent au lot du plan qui les crée (voir « Abonnements · forfait et fonctions », « Fonctions prises et garde commune »).",
 "Décision de l'éditeur : chaque case de l'abonnement est dans une table de la base, pour que le logiciel se conduise selon l'abonnement pris ; `tarifs_abonnement` et `tarifs_fonctions` sont du niveau Site (decision-editeur.md l. 43 et 44) : une table du niveau Éditeur ne se lit que dans l'espace de l'éditeur, et la page publique comme chaque société lisent ces prix."))

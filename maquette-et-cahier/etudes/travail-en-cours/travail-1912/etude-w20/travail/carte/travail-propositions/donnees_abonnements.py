# Propositions pour abonnements-formules.md et abonnements.md (passage à la carte).
# Chaque entrée : ("R", fichier, ligne, nouveau, raison) remplacement entier ;
# ("S", fichier, ligne, [(ancien_morceau, nouveau_morceau), ...], raison) remplacement de morceaux ;
# ("K", fichier, ligne, raison) ligne gardée telle quelle ;
# ("F", fichier, nouveau, raison) nouvelle ligne ajoutée à la fin du fichier.

AF = ".claude/rules/abonnements-formules.md"
AB = ".claude/rules/abonnements.md"

TITRE = "« Abonnements · forfait et fonctions »"

E = []

# ---------------------------------------------------------------- abonnements-formules.md
E.append(("R", AF, 13, "# Abonnements · forfait et fonctions",
          "La carte remplace les quatre formules ; le fichier garde son nom, son titre change (consigne de la tâche)."))

E.append(("R", AF, 15,
 "Décisions de l'éditeur sur le forfait, les fonctions, leurs liens et leur plafond, les options (établissements, comptes, factures en plus), le compte des factures, la place des fichiers déposés, l'ajout et le retrait d'une fonction et le paiement à l'année ; elles s'appliquent à tout le code et se lisent avec « Abonnements » (abonnements.md), qui garde l'abonnement et ses prix datés, les jours comptés, les factures de PILIQI et leur TVA, le paiement, l'impayé et la suspension, la résiliation, la réactivation, le changement de prix et les lectures permises ; chaque règle des abonnements se lit dans un seul des deux fichiers ; une nouvelle décision de ce thème s'écrit ici, courte et claire, à la place de celle qu'elle change (décision de Claude, option recommandée).",
 "Le sommaire du fichier suit le modèle de la carte."))

E.append(("R", AF, 19,
 "- Le forfait et les fonctions (décision de l'éditeur) : PILIQI n'a pas de formule ; chaque société « Entreprise » a le forfait, 13 € HT par mois, avec 1 établissement, 1 compte en plus de celui du propriétaire et 20 factures par mois compris, et tout ce qui est « dans votre forfait », devis compris ; elle y ajoute, une à une, les fonctions qu'il lui faut, chacune à son prix HT par mois : « TVA en temps réel », 8 € ; « Charges », 8 € ; « Chiffres clés », 5 € ; « Trésorerie », 5 € ; « Stockage », 5 € ; « Devis en ligne », 8 € ; « Comptabilité », 15 € ; « Votre comptable », 15 € ; « Paiement par lien », 20 € ; aucune n'est mise en avant ; le forfait et les fonctions ne coûtent jamais plus de 79 € HT par mois (ci-dessous, « Plafond ») (prix de « Stockage » : décision de Claude, option recommandée).",
 "Décision de l'éditeur : la carte (page version 8) remplace les quatre formules ; « Stockage » remplace « Stock et fidélité », à 5 € HT en attendant sa réponse (question Q1)."))

E.append(("R", AF, 20,
 "- Dans le forfait : tout ce que la page des abonnements range « dans votre forfait » : vendre, relances, remise de fidélité, factures répétées, bons de commande et de livraison et logo compris ; devis, acomptes et chantiers ; encaisser, avec la caisse de chaque établissement et sa caisse sécurisée (registre, ticket Z, clôtures, attestation et e-reporting) ; acheter et stocker, avec le stock, les commandes aux fournisseurs, les quantités proposées depuis le stock bas, la marchandise reçue avant sa facture, l'inventaire et la casse ; facture électronique ; équipe et établissements ; votre activité ; garder, avec les documents par période (fichier prêt 7 jours, refait quand on veut), les documents faits par PILIQI sans limite et 1 Go de place pour les fichiers déposés (ci-dessous, « Stockage ») ; une fonction qu'aucune ligne ci-dessous ne range est dans le forfait ; les cumuls de la franchise en base, leurs alertes, la certification et les déclarations de dépassement, la liste des documents émis en franchise après la date de fin, le rythme de la CA3 et son alerte, le régime d'imposition des bénéfices d'une entreprise individuelle, les cumuls du plafond du régime micro et leurs alertes font partie des réglages fiscaux et sont dans le forfait : ils se lisent dans l'espace de la société par le propriétaire et l'administrateur qui peut modifier les réglages fiscaux, même sans la page « TVA » (relances, réglages fiscaux et régime micro : décision de Claude, option recommandée ; remise de fidélité, stock et 1 Go : décision de l'éditeur ; caisse dans le forfait : décision de l'éditeur). Le guichet unique (OSS) est dans le forfait (voir « Guichet unique OSS », « Guichet unique dans le forfait ») (décision de Claude, option recommandée).",
 "Contenu du forfait de la carte ; la remise de fidélité et le stock y vont (consigne de l'éditeur sur la case « Stockage ») ; la caisse reste dans le forfait, sans option ni prix à part (décision de l'éditeur, commit e1a783f2)."))

E.append(("R", AF, 21,
 "- « Devis en ligne » ajoute « Envoyer par e-mail » et le lien du devis, son acceptation et sa signature en ligne, et le contrat de location accepté par le même lien (voir « Devis ») ; dans le forfait, un devis se fait, s'émet remis en main propre, imprimé ou envoyé hors de PILIQI, se suit, se transforme en facture, et l'établissement note l'accord ou le refus ; « Devis en ligne » se prend seule, sans autre fonction (décision de l'éditeur).",
 "Ce qu'ajoutait l'Essentielle devient la fonction « Devis en ligne »."))

E.append(("R", AF, 22,
 "- « TVA en temps réel » ajoute la page « TVA » : la TVA de chaque mois, estimée jusqu'à la déclaration, le crédit de TVA suivi et reporté, la CA3 et ses lignes préparées, déposée par la société hors de PILIQI puis notée (voir « Déclaration de TVA », « CA3 notée »), ou par son cabinet lié (ci-dessous, « Liens entre les fonctions ») ; « Charges » ajoute la page « Charges » : chaque charge avec sa pièce et sa TVA déductible, son tableau, sa liste, ses exports PDF et Excel, la validation par le propriétaire, les notes de frais, les indemnités kilométriques et « Importer en charge » d'une facture reçue de frais (décision de l'éditeur, précisée par Claude, option recommandée).",
 "Ce qu'ajoutait l'Étendue se partage entre quatre fonctions : celle-ci, puis « Chiffres clés » et « Trésorerie » (ligne 24)."))

E.append(("R", AF, 23,
 "- « Comptabilité » ajoute la comptabilité générale (écritures saisies, lettrage, rapprochement bancaire, grand livre, balance, immobilisations, clôture, comptes annuels et liasse fiscale, FEC) et la tenue de chaque exercice, « Tenue dans PILIQI », ou « Tenue par mon cabinet » avec « Votre comptable » ; sans elle, chaque exercice est « Tenue hors de PILIQI par mon expert-comptable », les écritures générées se font toujours et s'exportent au format du FEC, l'entreprise individuelle au régime micro garde ses livres du micro-entrepreneur et le régime de TVA reste dans le forfait ; après le régime micro, sa comptabilité suit cette fonction comme celle de toute société (voir « Comptabilité de la société ») (décision de l'éditeur, précisée par Claude, option recommandée).",
 "La comptabilité générale de la Complète devient la fonction « Comptabilité », 15 € HT."))

E.append(("R", AF, 24,
 "- « Chiffres clés » ajoute les chiffres clés, les graphiques, la marge brute et les meilleurs produits, par établissement ou pour tous, comparés à l'année précédente ; « Trésorerie » ajoute la page « Trésorerie » (banque, espèces, factures à encaisser, échéances connues) et ses semaines à venir ; l'import des relevés de banque et ses propositions viennent avec « Trésorerie » ou « Comptabilité », le lettrage, le compte d'attente et l'affectation en écritures avec « Comptabilité » ; « Stockage » lève la limite de place des fichiers déposés (ci-dessous, « Stockage ») ; les fonctions nées de l'étude des logiciels se rangent ainsi : les semaines à venir dans « Trésorerie », les indemnités kilométriques dans « Charges », les quantités proposées depuis le stock bas, la remise de fidélité, les factures récurrentes, les variantes, le bon de commande, le logo, le bon de livraison et « Écrire à l'éditeur » dans le forfait, l'aide publique pour tous (décision de l'éditeur, précisée par Claude, option recommandée ; banque : décision de Claude, option recommandée).",
 "Fonctions « Chiffres clés » (marge brute et meilleurs produits, comme la page v8), « Trésorerie » et « Stockage » ; place des fonctions nées de l'étude ; la banque n'a pas de case dans la page : elle va avec « Trésorerie » ou « Comptabilité » (question Q7)."))

E.append(("S", AF, 25, [("ne se fait dans aucune formule", "ne se fait ni dans le forfait ni dans une fonction")],
 "Plus de formule : seul le mot change."))

E.append(("R", AF, 26,
 "- L'API n'est ni dans le forfait ni dans une fonction, l'éditeur ne la retenant pas ; « Paiement par lien » ajoute le paiement d'une facture par un lien avec Stripe, par carte, Apple Pay et Google Pay compris, sur le compte Stripe de la société (voir « Intégrations et paiement en ligne ») (décision de l'éditeur, précisée par Claude, option recommandée).",
 "Le paiement par lien de la Complète devient la fonction « Paiement par lien », 20 € HT."))

E.append(("R", AF, 27,
 "- Un cabinet d'expertise comptable a son abonnement à part, qui suit sa page dédiée : le forfait, les fonctions, le plafond et les options de ce fichier ne valent que pour une société « Entreprise » ; un cabinet n'a jamais « Votre comptable » ; ce que paie un cabinet et comment son abonnement se compte s'écrivent avec cette page, aux prix que décide l'éditeur (décision de l'éditeur).",
 "Décision de l'éditeur : l'abonnement du cabinet est à part, sur une page dédiée (étude W28-abonnement : sa proposition attend les réponses de l'éditeur, rien n'en est repris) ; rien n'est inventé ; un cabinet n'a jamais « Votre comptable » : c'est le cabinet corrigé de la page v8 (« jamais de caisse ni de « Votre comptable » », `W27/consigne-editeur-formules-inutiles.md` l. 24), que l'éditeur a accepté (« oui ») ; un cabinet ne déclare pas d'expert-comptable (cabinets.md l. 74)."))

E.append(("R", AF, 28,
 "- « Votre comptable » ajoute le cabinet lié ou l'expert-comptable déclaré, ce qu'il voit, choisi par la société, les échanges (messages, questions sur une pièce, demandes de documents, avis par la cloche et par e-mail, « À faire », copie à la fin du lien) et « Mon cabinet » (livrables, échéances, lettre de mission) ; sans elle, ni lien ni déclaration : la société donne à son comptable ses documents et ses écritures exportés, et déclare sa TVA elle-même ; avec elle, ce que le comptable lit ou fait suit les autres fonctions prises (ci-dessous, « Liens entre les fonctions ») ; une société qui la retire voit son lien ou sa déclaration finir le jour où le retrait prend effet, le cabinet gardant son dossier, sans lien ; une société invitée par son cabinet a « Votre comptable » cochée d'office sur la page de son invitation ; si elle la décoche, elle est validée sans lien, son invitation « En attente », sans expiration, le cabinet la voyant « En attente », sans la raison, jusqu'à ce qu'elle ajoute « Votre comptable », qui fait naître le lien, ou que l'invitation prenne fin (voir « Cabinets d'expertise comptable », « Sur la page de son invitation ») (décision de l'éditeur, précisée par Claude, option recommandée).",
 "Décision de l'éditeur : pas de lien avec un cabinet sans « Votre comptable » ; « Votre comptable » cochée d'office sur la page de l'invitation (question Q13)."))

E.append(("R", AF, 29,
 "- La suspension et la résiliation ne retirent aucune fonction : le lien ou la déclaration qui dure continue en lecture (voir « Le cabinet hors des établissements ») ; une société résiliée ne déclare plus, ne désigne plus et n'accepte plus de demande ; une société sans « Votre comptable » qui veut désigner un cabinet voit « « Votre comptable » n'est pas dans votre abonnement. », le propriétaire y voyant « Ajouter cette fonction » ; une demande de rattachement qu'elle reçoit propose « Ajouter « Votre comptable » et accepter », un seul geste (voir « Cabinets d'expertise comptable », « Une demande de rattachement reçue ») ; la demande reste ouverte pendant son délai (décision de Claude, option recommandée).",
 "« Passer à la Complète » devient l'ajout de « Votre comptable »."))

E.append(("R", AF, 30,
 "- Menus : le menu de l'espace de la société et celui d'un établissement ne montrent que les entrées des fonctions prises ce jour-là, comme ils ne montrent que les activités cochées et les autorisations du compte (voir « Écrans ») ; l'entrée « Cabinet comptable » ne se montre qu'avec « Votre comptable » ; une fonction retirée garde son entrée, en lecture seule, tant qu'elle a quelque chose à lire (charges, CA3, comptabilité, copie des échanges) ; « Changer vos fonctions et vos options » montre chaque fonction avec ce qu'elle ajoute, son prix et ses liens avec les autres, puis le total, plafond compris, chaque fonction disant ce qu'elle coûte de plus ce jour-là, « 0 € de plus » quand le plafond est atteint, et ne coche ni ne propose rien d'office, hors « Charges » (ci-dessous, « Liens entre les fonctions ») (décision de Claude, option recommandée).",
 "Menus par fonction ; l'écran s'appelle « Changer vos fonctions et vos options » ; « Ce qu'il vous faut » et la formule proposée disparaissent (consigne de la tâche)."))

E.append(("R", AF, 31,
 "- Chaque route, chaque action et chaque tâche d'une fonction lit les fonctions de la société prises ce jour-là, dans la transaction de son écriture : sans la fonction, une page rend « [Fonction] n'est pas dans votre abonnement. », [Fonction] étant son nom entre guillemets, le propriétaire y voyant aussi « Ajouter cette fonction », qui ouvre « Changer vos fonctions et vos options » sur elle ; un geste sans la fonction est refusé avec le même message, sans rien écrire ; une tâche en file s'arrête sans rien envoyer ; ce qu'un retrait laisse lisible reste ouvert en lecture ; les autorisations d'une fonction qui n'est pas prise restent enregistrées, sans effet, la fenêtre des autorisations les montrant grisées, « Hors de votre abonnement », et elles reprennent effet à l'ajout de la fonction (décision de Claude, option recommandée) ; les fonctions de la société et cette garde se codent dès le début du code, sans attendre l'accord sur la plateforme des factures de l'éditeur (Q24.5) : chaque fonction naît gardée.",
 "La garde lit les fonctions prises au lieu de la formule ; un message par fonction, avec « Ajouter cette fonction » pour le propriétaire (consigne de la tâche)."))

E.append(("R", AF, 32,
 "- Liens entre les fonctions (décision de l'éditeur, précisée par Claude, option recommandée) : « Charges » s'ajoute d'elle-même, à son prix, avec « TVA en temps réel » ou « Comptabilité », la déclaration et les comptes annuels ne pouvant se passer de ses charges ; elle ne se retire pas tant que l'une d'elles est prise ; quand plus aucune ne l'est, elle part avec la dernière, sauf si elle avait été prise pour elle-même, ce que garde sa période (ci-dessous, « Fonctions prises ») ; aucune autre fonction n'en ajoute une ; le comptable ne valide les charges qu'avec « Charges » ; le cabinet lié ne prépare et ne télétransmet la CA3 qu'avec « Votre comptable », « TVA en temps réel » et « Charges » ; « Mon cabinet » n'a les écritures et leur révision qu'avec « Comptabilité » ; la « Trésorerie » ne montre la TVA estimée et l'échéance de la CA3 qu'avec « TVA en temps réel », et les charges à venir qu'avec « Charges ».",
 "Décisions de l'éditeur du modèle de la carte (« Charges » ajoutée d'elle-même, lignes ajustées ; la CA3 du cabinet lié suit la case « TVA en temps réel », question Q16) ; la formule proposée de l'ancienne ligne n'existe plus."))

E.append(("R", AF, 33,
 "- Options, hors du plafond (décision de l'éditeur, précisée par Claude, option recommandée) : chaque établissement ouvert en plus de celui compris, 20 € HT par mois ; chaque compte en plus de celui compris, 5 € HT par mois ; les factures en plus, par 10, de 30 à 480 par mois, 0,20 € HT chacune, un nombre tapé entre deux dizaines montant à la dizaine du dessus : le nombre choisi s'ajoute aux 20 comprises, et le nombre de factures du mois est 20 plus ce nombre (30 en plus font 50 factures par mois et coûtent 6,00 € HT ; 480 en plus font 500 factures et coûtent 96,00 € HT) ; chaque facture au-delà du nombre de factures du mois, 20 sans l'option, 0,30 € HT, comptée à la fin du mois (à l'année, au-delà du nombre de l'année : ci-dessous, « Paiement chaque mois ou à l'année ») ; au-delà de 480 factures en plus par mois (plus de 500 factures par mois) : sur devis, un nombre tapé au-dessus de 480 ouvrant « Demander un devis ».",
 "Options inchangées, hors du plafond ; la caisse reste dans le forfait (décision de l'éditeur) ; 480 et 500 gardés."))

E.append(("R", AF, 34,
 "- Devis au-delà de 480 factures en plus par mois (plus de 500 factures par mois) : « Demander un devis » ouvre « Écrire à l'éditeur » avec le sujet « Devis pour plus de 500 factures par mois » ; le devis accepté devient un forfait daté propre à cette société, écrit par deux opérateurs ; d'ici là, la société garde son forfait, au plus 480 factures en plus par mois, et chaque facture au-delà à 0,30 € HT ; sur la page publique, le bouton mène à « Aide et contact » ; le forfait propre porte l'identifiant de cette société, et la page publique, l'écran « Changer vos fonctions et vos options » d'une autre société et la facturation des autres sociétés ne le lisent jamais, par un filtre explicite et testé (voir « Administration de l'éditeur », « Un forfait propre à une société ») (décision de Claude, option recommandée).",
 "La formule propre devient un forfait propre (consigne de la tâche ; question Q10)."))

E.append(("R", AF, 35,
 "- L'abonnement du mois : le forfait, les fonctions, ramenés au plafond, les établissements, les comptes et le nombre de factures choisis se paient chaque mois, ou à l'année avec 15 % de moins sur tout, même si la société fait moins de factures ; rien ne s'arrête au-delà du nombre de factures du mois ou de l'année, ni une facture, ni sa réception, ni une vente à la caisse (décision de l'éditeur).",
 "« Forfait » ne nomme plus que la base de 13 € ; le total payé d'avance est l'abonnement du mois."))

E.append(("K", AF, 36, "Ne parle pas de formule ; l'ancre « Établissements du forfait » reste citée (administration-de-l-editeur.md l. 58)."))

E.append(("S", AF, 37, [
    ("(administrateur, responsable, vendeur, observateur, et membre du cabinet pour un cabinet)", "(administrateur, responsable, vendeur, observateur)"),
    ("le nombre ne descend jamais sous les comptes compris", "le nombre ne descend jamais sous le compte compris")],
 "Un compte compris dans le forfait ; les comptes d'un cabinet suivent sa page dédiée (attend W28)."))

E.append(("S", AF, 38, [
    (", et un membre du cabinet compte chaque jour, suspendu ou non, jusqu'à son retrait", ""),
    ("quand elle dépasse les comptes compris", "quand elle dépasse le compte compris"),
    ("dont [m] en plus de ceux compris.", "dont [m] en plus de celui compris."),
    ("compte de plusieurs établissements, membre du cabinet et alerte", "compte de plusieurs établissements et alerte")],
 "Un compte compris ; le membre du cabinet attend la page dédiée (W28) ; l'ancre « Un compte suspendu compte » reste."))

E.append(("S", AF, 39, [
    ("(série « FAC », facture faite d'un ticket payé, facture d'acompte)", "(série « FAC », facture faite d'un ticket payé)"),
    ("ne comptent jamais les avoirs émis ou reçus,", "ne comptent jamais les factures d'acompte, les avoirs émis ou reçus,"),
    ("un jour qui ne compte pas pour la formule", "un jour qui ne compte pas pour le forfait")],
 "Décision de l'éditeur : les factures d'acompte et les avoirs ne comptent pas."))

E.append(("K", AF, 40, "Ne parle pas de formule ; l'ancre « Le compte s'écrit dans la transaction » reste citée (vitesse-et-tables-de-totaux.md l. 18)."))

E.append(("S", AF, 41, [("« Seul le propriétaire change la formule et les options. »", "« Seul le propriétaire change les fonctions et les options. »")],
 "Plus de formule : seul le message change."))

E.append(("R", AF, 42,
 "- Le propriétaire choisit aux premières étapes les fonctions, le paiement et le nombre de factures, le forfait seul, « Chaque mois » et aucune facture en plus choisis d'office (20 factures par mois), aucune fonction cochée, et en change jusqu'à la validation ; une société invitée par son cabinet les choisit sur la page de son invitation, « Votre comptable » cochée d'office, et en change jusqu'à l'acceptation, qui la valide : ses premières étapes n'ont plus ce choix (voir « Cabinets d'expertise comptable », « Sur la page de son invitation ») ; ensuite, le propriétaire les change seul par « Changer vos fonctions et vos options », avec les gardes dites ci-dessous (« Changer les fonctions, les options, le nombre de factures ») : ajouter une fonction ou des factures en plus prend effet le jour même ; retirer une fonction ou des factures en plus prend effet, chaque mois, le 1er du mois suivant, à l'année, à la fin de l'année payée, annulable jusque-là ; un établissement fermé et un compte retiré s'arrêtent comme le disent leurs règles (ci-dessus, « Établissements du forfait » et « Comptes du forfait ») ; le jour d'un ajout compte avec ce qui est ajouté et le compte du mois continue (décision de l'éditeur, précisée par Claude, option recommandée).",
 "Décision de l'éditeur : une fonction ajoutée vaut tout de suite, retirée au mois suivant (à l'année, à la fin de l'année payée)."))

E.append(("S", AF, 43, [("- Changer la formule, les options, le nombre de factures ou le paiement (chaque mois ou à l'année), et annuler une baisse à venir :",
                          "- Changer les fonctions, les options, le nombre de factures ou le paiement (chaque mois ou à l'année), et annuler un retrait à venir :")],
 "Mêmes gardes ; l'ancre devient « Changer les fonctions, les options » (citée dans abonnements.md l. 64)."))

E.append(("R", AF, 44,
 "- Retirer une fonction n'efface rien : ce qu'elle a fait se lit, se télécharge et s'exporte, sans geste nouveau ; sans « Devis en ligne », un devis ou un contrat de location déjà envoyé par son lien reste acceptable jusqu'à sa date ; sans « Charges », les charges, notes de frais et indemnités déjà faites restent lisibles ; sans « TVA en temps réel », les CA3 notées restent lisibles et la TVA du mois se cache ; sans « Chiffres clés » ou « Trésorerie », leurs pages se cachent ; sans « Comptabilité », la comptabilité générale passe en lecture seule : les écritures générées depuis les documents continuent et s'exportent au format du FEC, double authentification redemandée ; sont refusés l'écriture saisie, le lettrage, le rapprochement, les immobilisations, la clôture, les comptes annuels, la liasse et le FEC conforme ; les exercices et les mois tenus avant le retrait se lisent et se téléchargent ; l'exercice en cours devient « Tenue hors de PILIQI par mon expert-comptable » le jour où le retrait prend effet ; sans « Votre comptable », le lien du cabinet finit le jour où le retrait prend effet, avec la copie des échanges (voir « Échanges entre le comptable et la société ») ; sans « Paiement par lien », un lien de paiement déjà envoyé reste payable ; sans « Stockage », aucun fichier ne s'efface (ci-dessous, « Stockage ») (décision de Claude, option recommandée).",
 "Ce que cachait une baisse se dit fonction par fonction ; l'ancre devient « Retirer une fonction n'efface rien » (citée dans abonnements.md l. 74)."))

E.append(("R", AF, 45,
 "- La fin du lien ou de la déclaration par le retrait de « Votre comptable » se fait dans la transaction de la tâche qui applique le retrait, à 00:00 du jour où il prend effet, au calendrier du siège de la société, avec tous les effets d'une fin décidée du côté du client (copie des échanges, téléchargements « Expiré », comptes de la déclaration retirés, événement du journal des établissements, journaux d'audit, message au cabinet) ; la confirmation du retrait le dit : « Le lien avec [cabinet] prendra fin le JJ/MM/AAAA. » ; annuler le retrait avant ce jour garde le lien (décision de Claude, option recommandée).",
 "La baisse qui quittait la Complète devient le retrait de « Votre comptable »."))

E.append(("R", AF, 46,
 "- Reprendre « Votre comptable » ou « Comptabilité » ne fait revivre ni lien, ni déclaration, ni tenue : un nouveau lien naît d'une invitation, d'une demande ou d'une déclaration, relie le dossier existant du cabinet et part de pièces « À traiter », hors celles des exercices clos ; un exercice passé « Tenue hors de PILIQI » par le retrait le reste jusqu'à sa clôture (décision de Claude, option recommandée).",
 "« Revenir à la Complète » devient reprendre la fonction."))

E.append(("R", AF, 47,
 "- Pendant les douze mois qui suivent sa validation, la société garde, pour le forfait, chaque fonction, le plafond et chaque option, les prix en vigueur à sa validation, même pour une fonction ou une option qu'elle prend ensuite ; une année payée garde ses prix jusqu'à sa fin, un nouveau prix s'appliquant à la première année qui commence après sa date (décision de Claude, option recommandée).",
 "Prix gardés ligne par ligne (consigne de la tâche ; question Q12)."))

E.append(("S", AF, 48, [
    ("à l'année, 15 % de moins sur chaque ligne du forfait, 12 mois payés d'avance et jamais remboursés ; baisser ou résilier prend effet à la fin de l'année payée,",
     "à l'année, 15 % de moins sur tout, pris sur le forfait et les fonctions une fois ramenés au plafond et sur chaque option, 12 mois payés d'avance et jamais remboursés ; retirer une fonction ou des factures en plus, ou résilier, prend effet à la fin de l'année payée,"),
    ("; monter prend effet le jour même", "; ajouter prend effet le jour même")],
 "Décision de l'éditeur : à l'année, les 15 % se prennent sur le prix plafonné ; les règles de l'année restent."))

E.append(("K", AF, 49, "Ne parle pas de formule ; l'ancre « Passer à l'année prend effet » reste citée (tableau-de-bord.md l. 59)."))

E.append(("S", AF, 50, [("; une formule montée se paie pour la différence de prix", "; une fonction ajoutée se paie pour la hausse du prix du forfait et des fonctions ramené au plafond, rien quand le plafond est déjà atteint (ci-dessous, « Plafond »)")],
 "La hausse d'une formule devient l'ajout d'une fonction, sous le plafond."))


E.append(("K", AF, 51, "Le plus grand nombre de caisses ouvertes n'a plus d'objet : la caisse reste dans le forfait (décision de l'éditeur, commit e1a783f2) ; qu'une fonction retirée à l'année reste payée jusqu'à la fin de l'année payée est dit à la ligne 42 (retrait à l'année, à la fin de l'année payée) et à la ligne 52 (rien n'est remboursé)."))

E.append(("S", AF, 52, [("quand la société baisse, résilie, ferme un établissement, retire un compte", "quand la société retire une fonction ou des factures en plus, résilie, ferme un établissement, retire un compte")],
 "La baisse devient le retrait d'une fonction."))

E.append(("S", AF, 53, [
    ("les formules et leurs prix HT, le forfait, les factures au-delà,", "le forfait, chaque fonction et son prix HT, le plafond, les options, les factures au-delà, le devis au-delà de 500 factures par mois, la place des fichiers déposés,"),
    ("la date d'effet de chaque hausse, baisse et résiliation", "la date d'effet de chaque ajout, retrait et résiliation")],
 "Les conditions générales disent la carte ; l'ancre « Les conditions générales, acceptées avant » reste (lois-a-relire.md l. 183)."))

# nouvelles lignes à la fin de abonnements-formules.md
E.append(("F", AF,
 "- Plafond (décision de l'éditeur, précisée par Claude, option recommandée) : chaque jour compté, le forfait et les fonctions prises ce jour-là se comptent au plus 79 € HT par mois ; les établissements, les comptes et les factures ne comptent jamais dans le plafond ; le mois, le montant plafonné est la somme, sur ses jours comptés, du plus petit de (forfait + fonctions du jour) et de 79 €, divisée par les jours du mois et arrondie une fois au centime ; le forfait et chaque fonction se facturent sur leur ligne, prix × jours comptés ÷ jours du mois, arrondie une fois ; une ligne « Plafond de 79 € HT par mois » n'existe que si, au moins un jour compté, le forfait et les fonctions de ce jour dépassent 79 € : elle ramène alors la somme de ces lignes au montant plafonné, en négatif, quand cette somme le dépasse ; sinon, le total est la somme des lignes arrondies, sans ligne du plafond ; à l'année, le forfait et les fonctions coûtent au plus 79 € × 12, moins 15 %, soit 805,80 € HT, et un ajout en cours d'année se paie (prix ramené au plafond après l'ajout − prix ramené au plafond avant) × 12, moins 15 %, × jours qui restent, le jour de l'ajout compris, ÷ jours de l'année payée, arrondi une fois ; exemple, mois de 30 jours : le forfait, « Charges », « Comptabilité », « Votre comptable » et « Paiement par lien » (71 €) tout le mois, puis « TVA en temps réel » et « Trésorerie » ajoutées le 16 : lignes 71,00 + 4,00 + 2,50 = 77,50 €, plafond − 2,50 €, total 75,00 € HT.",
 "Décision de l'éditeur : le forfait et les fonctions ne coûtent jamais plus de 79 € HT par mois ; calcul d'un mois incomplet et d'un ajout en cours de mois (question Q6) ; la ligne du plafond n'existe que si un jour dépasse 79 €, pour qu'aucun arrondi ne fasse une fausse ligne d'un centime."))

E.append(("F", AF,
 "- Fonctions prises et garde commune (chaque case dans une table de la base et garde commune : décision de l'éditeur ; le reste : décision de Claude, option recommandée) : `tarifs_abonnement`, table du site écrite par l'éditeur, tient, datés, le prix du forfait et ce qu'il comprend (1 établissement, 1 compte en plus du propriétaire, 20 factures par mois, la place comprise), le plafond de 79 €, la remise de 15 % à l'année, le prix d'un établissement, d'un compte et d'une facture en plus, et celui d'une facture au-delà ; `tarifs_fonctions`, table du site, tient le prix daté de chaque fonction ; le forfait propre d'une société vit dans `tarifs_propres`, table de la société (`BelongsToSociete`) avec sa sécurité au niveau des lignes, écrite par le seul geste à deux de l'éditeur et lue par un filtre explicite et testé sur sa société (voir « Administration de l'éditeur », « Un forfait propre à une société ») ; chaque fonction prise par une société vit en périodes datées dans `fonctions_societe` (début, fin, prise pour elle-même ou ajoutée d'elle-même, qui l'ajoute, qui la retire, retrait à venir), son paiement et ses factures en plus dans `reglages_abonnement`, tables de la société (`BelongsToSociete`) ; la place utilisée est une ligne par société dans `place_documents` (`BelongsToSociete`), mise à jour dans la transaction de chaque dépôt compté et de chaque effacement qui retire un fichier compté (voir « E-mails, journal d'audit, téléchargements, fichiers reçus », « Place des fichiers déposés ») ; avant la validation de la société, les choix se changent librement et aucune période ne commence ; une seule période est ouverte par fonction, figée sauf sa fin et son retrait à venir, jamais supprimée, ce que la base garantit, comme elle refuse une période d'une fonction grisée (ci-dessous, « Ce qui ne sert pas à une société ») ; tout le logiciel (menus, pages, boutons, gestes, tâches en file, limites des factures, des comptes, des établissements et de la place) décide d'après ces lignes en vigueur ce jour-là, lues dans la transaction de l'écriture, jamais d'après une liste ou un prix écrits dans le code, par une seule garde commune que chaque route, action et tâche appelle, avec un test par fonction prise et non prise ; un cabinet d'expertise comptable suit sa page dédiée.",
 "Décision de l'éditeur : chaque case dans une table de la base, et le logiciel se conduit d'après elles (tables du relevé `releve-plan-et-tables.md`, § 3.2) ; périodes datées pour la garde, la facture et le prorata ; `tarifs_abonnement` tient chaque valeur de la carte (decision-editeur.md l. 43), table du site pour que la page publique et chaque société la lisent ; le forfait propre a sa table de la société (`releve-plan-et-tables.md`, T-07) ; la place utilisée prend le nom de table de l'étude du stockage (`place_documents`)."))

E.append(("F", AF,
 "- Stockage (décision de l'éditeur, précisée par Claude, option recommandée) : le forfait comprend 1 Go de place pour les fichiers que la société dépose, et « Stockage », prise une fois pour toute la société, lève cette limite ; la place, ce qui y compte, son alerte et la place pleine suivent « E-mails, journal d'audit, téléchargements, fichiers reçus », « Place des fichiers déposés » ; tout fichier se garde dix ans, avec ou sans « Stockage », et retirer « Stockage » n'en efface aucun : au-delà de 1 Go, les dépôts suivants sont refusés comme à la place pleine.",
 "Décision de l'éditeur : 1 Go compris dans le forfait, case « Stockage » pour une place sans limite ; place pleine et prix à confirmer (questions Q1 à Q3)."))


E.append(("F", AF,
 "- Ce qui ne sert pas à une société (Comptabilité : décision de l'éditeur ; TVA en temps réel : décision de Claude, option recommandée) : sur « Changer vos fonctions et vos options » et aux premières étapes, une fonction qui ne sert pas à la société ce jour-là se grise, avec sa raison, et ne se coche pas : « Comptabilité » pour une entreprise individuelle au régime micro sans régime réel enregistré (« Au régime micro, la loi vous en dispense : vos livres du micro-entrepreneur sont dans votre forfait. ») ; « TVA en temps réel » en franchise en base sans sortie enregistrée (« En franchise en base, vous ne déclarez pas de TVA. »), au remboursement forfaitaire agricole ou en activité exonérée de TVA sans autre régime enregistré (« Votre régime ne vous fait déclarer aucune TVA. »), ou quand aucun établissement n'est dans un territoire de la TVA (« Vos établissements sont hors du territoire de la TVA. ») ; une fonction déjà prise qui cesse de servir ne se retire jamais d'elle-même : sa case dit la raison et le propriétaire la retire s'il le veut ; la page publique, qui ne lit aucune donnée d'une société, ne grise rien.",
 "Consigne de l'éditeur : « Comptabilité » grisée au régime micro, avec sa raison, sauf un régime réel enregistré ; la TVA en franchise en base, au remboursement forfaitaire agricole et en activité exonérée suit la même idée, aucune déclaration n'y étant due (tva-exigible-et-regimes.md l. 64 ; question Q11)."))

# ---------------------------------------------------------------- abonnements.md
E.append(("S", AB, 15, [
    ("Les formules, leurs prix et leurs options sont décidés par l'éditeur (voir « Abonnements · formules », abonnements-formules.md).",
     "Le forfait, les fonctions, leurs prix, le plafond et les options sont décidés par l'éditeur (voir « Abonnements · forfait et fonctions », abonnements-formules.md)."),
    ("; la formule de la société et la garde de ses fonctions n'en font pas partie et se codent dès le début du code (voir « Abonnements · formules »).",
     "; les fonctions de la société et leur garde n'en font pas partie et se codent dès le début du code (voir « Abonnements · forfait et fonctions »).")],
 "Renvois au titre nouveau ; la garde porte sur les fonctions."))

E.append(("R", AB, 20,
 "- Étape 12 de la feuille de route : une société non validée n'est jamais facturée ; chaque mois, un établissement en plus se paie d'après ses périodes d'activité, s'arrêtant à sa fermeture et reprenant à sa réouverture ; à l'année, un établissement fermé reste payé jusqu'à la fin de l'année payée, sans remboursement, et reprend sans nouveau prix s'il rouvre avant ; une société ne paie rien un jour où aucun de ses établissements n'est ouvert, un cabinet d'expertise comptable suivant sa page dédiée (voir « Abonnements · forfait et fonctions », « Un cabinet d'expertise comptable a son abonnement à part ») ; suspension, résiliation et réactivation se font au niveau de la société (à l'année : décision de l'éditeur ; décision de Claude, option recommandée).",
 "Le cas du cabinet renvoie à sa page dédiée (attend W28)."))

E.append(("K", AB, 23, "Vaut pour la carte comme pour les formules : un abonnement par société."))

E.append(("R", AB, 24,
 "  - Prix (décision de Claude) : le forfait, chaque fonction, le plafond et chaque option ont, datés, leur prix mensuel HT, et le forfait son établissement, son compte et ses factures compris, parmi ce que l'éditeur a accepté (voir « Abonnements · forfait et fonctions ») ; un nouveau prix, une nouvelle option, une nouvelle fonction, moins de comptes ou de factures compris, ou un changement de ce que contient le forfait ou une fonction, font une nouvelle ligne de prix datée, jamais un prix modifié ; l'abonnement suit chaque jour les fonctions prises et les prix en vigueur (options : décision de l'éditeur ; décision de Claude, option recommandée).",
 "Les prix se datent ligne par ligne (forfait, fonction, plafond, option) au lieu d'une formule datée."))

E.append(("R", AB, 25,
 "    - Un nouveau prix du forfait, d'une fonction, du plafond ou d'une option, ou moins de comptes ou de factures compris, est une nouvelle ligne de prix datée, annoncée comme un changement de prix (voir « Changement de prix ») ; un prix ou un plafond plus haut, moins de comptes ou de factures compris, ou une chose retirée du forfait ou d'une fonction, est une hausse (décision de Claude, option recommandée).",
 "Changement de prix ligne par ligne (consigne de la tâche)."))

E.append(("K", AB, 26, "Titre de la liste « Jour compté », ancre citée (abonnements-formules.md) ; rien ne change."))


E.append(("R", AB, 28,
 "    - pour le forfait, les fonctions, les comptes et les factures en plus, un jour compte quand la société est validée, ni résiliée ni suspendue, quel que soit le motif, et qu'au moins un de ses établissements, non suspendu par l'éditeur, a été dans une période d'activité à un moment de ce jour, au calendrier de son territoire ; un jour sans établissement ouvert ne coûte rien chaque mois, et à l'année l'année payée reste payée, sans remboursement, hors un jour où ses seuls établissements ouverts sont suspendus par l'éditeur sans faute, dont la part du forfait et des fonctions se rembourse (ci-dessous, « les jours entiers payés et non servis ») ; un cabinet d'expertise comptable suit sa page dédiée (décision de Claude, option recommandée ; suspension : décision de l'éditeur) ;",
 "La formule devient le forfait et les fonctions ; le jour compté d'un cabinet attend sa page dédiée (W28)."))

E.append(("R", AB, 29,
 "    - le mois facturé est celui du calendrier du siège pour le forfait, les fonctions, les comptes et les factures, et celui de l'établissement pour sa ligne ; aucun jour ne compte après la révocation ;",
 "Le forfait et les fonctions prennent la place de la formule ."))

E.append(("R", AB, 30,
 "    - chaque mois, chaque ligne d'un mois incomplet (validation, fonction, établissement ou compte ajouté ou arrêté, suspension, résiliation) se paie prix × jours comptés ÷ jours du mois, arrondi une fois, le forfait et les fonctions ramenés au plafond par sa ligne (voir « Abonnements · forfait et fonctions », « Plafond ») ; les factures en plus se paient pour le mois entier dès qu'un jour du mois compte, au plus haut nombre choisi du mois (décision de Claude, option recommandée) ;",
 "Prorata par jour de chaque fonction, sous le plafond."))

E.append(("S", AB, 31, [("part de la formule un jour où ses seuls établissements ouverts", "part du forfait et des fonctions un jour où ses seuls établissements ouverts")],
 "La part de la formule devient celle du forfait et des fonctions."))

E.append(("R", AB, 32,
 "  - Chaque société paie son propre abonnement : un cabinet le sien, selon sa page dédiée ; un client invité par lui, ou venu par la déclaration de son expert-comptable, paie le sien, comme toute société ; aucune facture ne parle d'une autre société (décision de Claude, option recommandée).",
 "L'abonnement du cabinet est à part (décision de l'éditeur, attend W28)."))

E.append(("S", AB, 33, [("qui en montre la formule, le paiement,", "qui en montre le forfait, les fonctions, la ligne du plafond s'il s'applique, le paiement,")],
 "L'écran montre le forfait et les fonctions."))

E.append(("S", AB, 34, [
    ("« Compris dans votre formule »", "« Compris dans votre forfait »"),
    ("le prix d'un établissement en plus dans la formule en vigueur (« 20 € HT par mois » dans les quatre formules d'aujourd'hui)", "le prix d'un établissement en plus en vigueur (« 20 € HT par mois » aujourd'hui)"),
    ("(voir « Abonnements · formules », « À l'année, l'abonnement paie »)", "(voir « Abonnements · forfait et fonctions », « À l'année, l'abonnement paie »)")],
 "« Formule » devient « forfait »."))

E.append(("K", AB, 36, "Le propriétaire seul : vaut pour la carte ; les gestes sur les fonctions sont à la ligne 64."))
E.append(("K", AB, 37, "Qui voit la page : rien ne change avec la carte."))
E.append(("S", AB, 38, [("; le cabinet a son propre abonnement, dans son espace, aux mêmes règles.", "; le cabinet a son propre abonnement, dans son espace, selon sa page dédiée.")],
 "L'abonnement du cabinet est à part (attend W28)."))
E.append(("K", AB, 39, "L'« À faire » de l'abonnement : rien ne change."))

E.append(("S", AB, 43, [("pour son forfait et ses factures au-delà", "pour son abonnement du mois et ses factures au-delà")],
 "« Forfait » ne nomme plus que la base de 13 € (le total est l'abonnement du mois)."))
E.append(("S", AB, 44, [("(voir « Abonnements · formules », « Paiement chaque mois ou à l'année »)", "(voir « Abonnements · forfait et fonctions », « Paiement chaque mois ou à l'année »)")],
 "Renvoi au titre nouveau."))

E.append(("R", AB, 45,
 "  - Une ligne par prix : le forfait, avec l'établissement compris du mois nommé, avec ses jours ; chaque fonction, avec ses jours ; la ligne « Plafond de 79 € HT par mois », en négatif, quand elle s'applique (voir « Abonnements · forfait et fonctions », « Plafond ») ; chaque établissement en plus (nom et code figés, du … au …, « n jours sur N ») ; les comptes en plus ; les factures en plus ; les factures au-delà ; chaque ligne porte sa quantité et son prix unitaire HT ; un mois incomplet : prix × jours comptés ÷ jours du mois, arrondi une fois au centime ; à l'année, chaque ligne : prix d'un mois × 12, la ligne du plafond ramenant le forfait et les fonctions à 79 € × 12, puis la remise « Paiement à l'année, 15 % » chiffrée ; la facture est faite une seule fois, ligne par ligne, et jamais recalculée ; son PDF garde son empreinte SHA-256 (CGI, ann. II, art. 242 nonies A, I, 8° et 9° ; C. com., L. 441-9, I) (décision de Claude, option recommandée).",
 "Une ligne pour le forfait, une par fonction, la ligne du plafond, une par option, avec leur TVA (consigne de la tâche)."))

E.append(("R", AB, 46,
 "  - Une fonction ajoutée ou retirée dans le mois a sa ligne, avec ses jours (prix × jours ÷ jours du mois), arrondie une fois ; la ligne du plafond se calcule jour par jour (voir « Abonnements · forfait et fonctions », « Plafond ») ; les factures au-delà s'impriment sur leur ligne, avec leur nombre, au territoire du siège (décision de Claude, option recommandée).",
 "Le mois où la formule changeait devient le mois où une fonction change."))

E.append(("S", AB, 51, [("; la formule, les comptes en plus, les factures en plus et au-delà et la ligne « Espace du cabinet » prennent le territoire du siège", "; le forfait, les fonctions, la ligne du plafond, les comptes en plus et les factures en plus et au-delà prennent le territoire du siège")],
 "La ligne « Espace du cabinet » attend la page dédiée du cabinet (W28)."))

E.append(("R", AB, 54,
 "  - Réception par la société : sa facture de PILIQI arrive dans « À attribuer », où seuls le propriétaire et l'administrateur qui a accès à tous les établissements la voient ; avec « Charges », ils l'importent en charge de « Toute la société », le type « Abonnements et logiciels » proposé (voir « Facture électronique (SUPER PDP) ») ; sans « Charges », elle se lit et se télécharge dans les factures reçues, « À attribuer » la montrant « Facture de PILIQI · sans « Charges » dans votre abonnement », sans bouton d'import ; la société lit aussi chaque facture et chaque avoir dans « Factures de PILIQI », qu'elle les ait importés ou non (décision de Claude, option recommandée).",
 "L'import en charge suit la fonction « Charges »."))

E.append(("S", AB, 64, [
    ("changer la formule, les options, le nombre de factures ou le paiement (chaque mois ou à l'année), annuler une baisse à venir", "changer les fonctions, les options, le nombre de factures ou le paiement (chaque mois ou à l'année), annuler un retrait à venir"),
    ("pour la formule, les options et le paiement, voir aussi « Abonnements · formules », « Changer la formule, les options »", "pour les fonctions, les options et le paiement, voir aussi « Abonnements · forfait et fonctions », « Changer les fonctions, les options »"),
    ("formule, options et paiement : décision de Claude, option recommandée", "fonctions, options et paiement : décision de Claude, option recommandée")],
 "Gestes réservés au propriétaire, nommés pour la carte ; renvoi à l'ancre nouvelle."))

E.append(("S", AB, 74, [
    ("ni le nombre de factures choisi, ni une baisse de formule ne bloque jamais", "ni le nombre de factures choisi, ni le retrait d'une fonction, ni la place des fichiers déposés ne bloque jamais"),
    ("et de ce qu'une baisse laisse lisible (voir « Abonnements · formules », « Baisser n'efface rien »)", "et de ce qu'un retrait laisse lisible (voir « Abonnements · forfait et fonctions », « Retirer une fonction n'efface rien »)")],
 "La baisse de formule devient le retrait d'une fonction ; renvoi à l'ancre nouvelle."))

E.append(("S", AB, 81, [
    ("reprend son abonnement le jour même, dans la formule, avec les comptes et le nombre de factures", "reprend son abonnement le jour même, avec le forfait, les fonctions, les comptes et le nombre de factures"),
    ("au prix de la formule datée en vigueur ce jour-là", "aux prix datés en vigueur ce jour-là")],
 "La société reprend ses fonctions."))

E.append(("S", AB, 82, [("  - Changement de prix : une nouvelle formule datée, annoncée", "  - Changement de prix : une nouvelle ligne de prix datée (forfait, fonction, plafond ou option), annoncée")],
 "Changement de prix ligne par ligne (consigne de la tâche)."))

E.append(("R", AB, 91,
 "- La tâche de facturation du mois lit les abonnements en cours (société, état) ; puis, une société à la fois, par l'identifiant de la société, les périodes de ses fonctions, les périodes d'activité de ses seuls établissements, leur nom, leur code, leur territoire, leur date de création dans PILIQI et lequel est le siège, le territoire du siège gardé daté sur la société, et ses suspensions, jamais un document ; elle écrit la facture dans le contexte de cette société (décision de Claude, option recommandée).",
 "La tâche lit les fonctions datées au lieu de la formule (isolation-et-lectures.md l. 79 renvoie ici)."))

E.append(("K", AB, 92, "Ne parle pas de formule ; la lecture des liens d'un cabinet attend sa page dédiée (W28)."))

E.append(("R", AB, 95,
 "- La page publique des abonnements ne lit que les prix publics du forfait, des fonctions, du plafond et des options, en vigueur et à venir, jamais un forfait propre à une société ni aucune donnée d'une société (décision de Claude, option recommandée).",
 "La page publique montre la carte."))

E.append(("R", AB, 97,
 "- Le forfait, les fonctions et leurs liens, le plafond, les options, les établissements, les comptes et les factures comptés, les alertes, l'ajout et le retrait d'une fonction, ce que cache un retrait, la place des fichiers déposés, les prix gardés et le paiement à l'année : voir « Abonnements · forfait et fonctions » (abonnements-formules.md), chaque règle se lisant dans un seul des deux fichiers (un fichier de règles reste sous 40 000 caractères, `CLAUDE.md`).",
 "Renvoi au fichier de la carte."))

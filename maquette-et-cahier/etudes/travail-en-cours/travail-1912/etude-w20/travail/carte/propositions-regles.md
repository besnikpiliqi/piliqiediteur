# Passage à la carte : propositions pour les règles

Décision de l'éditeur : la carte (sa page version 8) remplace les quatre formules, avec le cabinet à part et plus de 500 factures par mois sur devis ; la caisse reste dans le forfait (décision de l'éditeur, qui a retiré l'option payante de la caisse, commit e1a783f2) ; puis la case « Stockage » remplace « Stock et fidélité » (le stock et la remise de fidélité vont dans le forfait) et le forfait comprend 1 Go de place pour les fichiers déposés.

## Comment lire et appliquer

- `propositions-regles.json` est la liste à appliquer : `{fichier, ligne, ancien, nouveau, raison}`. Chaque `ancien` est le texte exact et entier de la ligne d'aujourd'hui ; `nouveau` la remplace en entier, à la même place. `ligne = "fin"` ajoute la ligne à la fin du fichier, dans l'ordre de la liste (les sous-lignes suivent leur ligne).
- Aucune ligne n'est insérée ni retirée dans un fichier existant ; aucune ligne n'est remplacée par une ligne vide ; les nouvelles règles vont à la fin.
- Base : le dépôt au commit 369ce777, lot W28 compris (commits 0e2d87f8 et 369ce777), où la caisse est dans le forfait, comme au commit 78026949 (l'option « Caisse de l'établissement » du commit fd76b5d0 est retirée par e1a783f2). Chaque `ancien` est lu dans ce dépôt : si une règle change avant l'application, relancer `travail-propositions/construire.py`, qui refuse tout `ancien` qui ne correspond plus.
- Caisse : aucune proposition ne fait de la caisse une option, ne lui donne un prix, une table de périodes, une proposition à la validation d'un établissement ou un interrupteur, et aucune ne la retire du forfait. Les propositions de l'étude W27 (`W27/propositions-regles.json`, caisse en option) ne doivent pas être appliquées : la décision de l'éditeur qui a suivi les rend sans objet. Les lignes que le relevé ne touchait que pour cette option restent telles quelles (liste plus bas). Il ne faut appliquer que ce fichier-ci.
- 138 propositions, dont 8 lignes nouvelles à la fin d'un fichier ; 69 lignes du relevé gardées telles quelles, chacune avec sa raison.
- Contrôles faits par `travail-propositions/construire.py` sur une copie (`travail-propositions/simulation/`) : chaque `ancien` est exact ; chaque fichier garde ses lignes à leur place ; chaque fichier de règles reste sous 40 000 caractères (`len()` de Python) ; aucun renvoi « Titre », « Début de règle » n'est cassé par les propositions ; plus aucun « Abonnements · formules », ni ancre ancienne ; chaque ligne du relevé a sa proposition ou sa raison ; aucune date de décision dans les textes nouveaux. Une seconde vérification, indépendante, refait ces contrôles sur le JSON seul : `outils/verifier.py`, résultat dans `verification.txt`.
- Les mots « formule » qui restent parlent d'autre chose : nom du fichier `abonnements-formules.md` (gardé), formule de calcul, formule à prix unique d'un hébergement, formule d'un tableur.

## Vocabulaire de la carte, le même partout

- « Forfait » : la base de 13 € HT par mois seule (1 établissement, 1 compte en plus du propriétaire, 20 factures par mois). Le total payé est « l'abonnement du mois ».
- Les neuf fonctions : « TVA en temps réel » 8 €, « Charges » 8 €, « Chiffres clés » 5 €, « Trésorerie » 5 €, « Stockage » 5 € (à confirmer), « Devis en ligne » 8 €, « Comptabilité » 15 €, « Votre comptable » 15 €, « Paiement par lien » 20 €, HT par mois ; forfait et fonctions au plus 79 € HT par mois.
- Écran : « Changer vos fonctions et vos options ». Refus : « [Fonction] n'est pas dans votre abonnement. », avec « Ajouter cette fonction » pour le propriétaire ; autorisations grisées : « Hors de votre abonnement ».
- Caisse : dans le forfait, une par établissement, chacun y vendant avec sa caisse personnelle, avec la caisse sécurisée (registre, clôtures, ticket Z, attestation, e-reporting) ; ni option, ni prix à part (décision de l'éditeur).
- Chaque case est une ligne d'une table de la base, et tout le logiciel se conduit d'après les lignes en vigueur ce jour-là, par une seule garde commune (décision de l'éditeur) : abonnements-formules.md, « Fonctions prises et garde commune », et tables-de-la-base.md, fin.
- Ancres nouvelles : « Abonnements · forfait et fonctions » (titre), « Changer les fonctions, les options », « Retirer une fonction n'efface rien », « Un cabinet d'expertise comptable a son abonnement à part », « Un forfait propre à une société », « Tenue de chaque exercice », « Tenue sans la fonction », « Guichet unique dans le forfait », « Plafond », « Liens entre les fonctions », « Fonctions prises et garde commune », « Stockage », « Ce qui ne sert pas à une société », « Place des fichiers déposés ». Toutes les citations des anciennes sont mises à jour.

## Où va ce que faisaient les formules

| Avant | Avec la carte |
|---|---|
| Dans chaque formule | Dans le forfait, plus la remise de fidélité, les commandes aux fournisseurs et les quantités proposées depuis le stock bas ; 1 Go de place pour les fichiers déposés |
| Essentielle : devis en ligne | « Devis en ligne » |
| Étendue : TVA en temps réel, CA3 notée | « TVA en temps réel » (« Charges » s'ajoute d'elle-même) |
| Étendue : charges, notes de frais, indemnités kilométriques, « Importer en charge » | « Charges » |
| Étendue : chiffres clés, graphiques, marge, meilleurs produits | « Chiffres clés » |
| Étendue : « Trésorerie » et ses semaines à venir | « Trésorerie » (TVA estimée avec « TVA en temps réel », charges à venir avec « Charges ») |
| Étendue : quantités proposées depuis le stock bas, remise de fidélité | Forfait |
| Complète : comptabilité générale, FEC, comptes annuels, liasse | « Comptabilité » (« Charges » s'ajoute d'elle-même) |
| Complète : cabinet lié ou expert-comptable déclaré, échanges, « Mon cabinet » | « Votre comptable » (écritures et révision de « Mon cabinet » avec « Comptabilité », CA3 du cabinet avec « TVA en temps réel » et « Charges », validation des charges avec « Charges ») |
| Complète : paiement d'une facture par un lien Stripe | « Paiement par lien » |
| Comptes compris : 1, 2 ou 3 | 1 compte compris en plus du propriétaire |
| Caisse, dans chaque formule | Dans le forfait, sans option ni prix à part |
| Formule propre au-delà de 500 factures | Forfait propre |
| Cabinet : une des quatre formules | Abonnement à part, sur sa page dédiée (attend l'étude W28) |
| Formule proposée, « Ce qu'il vous faut » | Disparaissent : chaque fonction se coche, avec ses liens et le total plafonné |

## Propositions, fichier par fichier

### abonnements-formules.md

- **Ligne 13**, réécrite. La carte remplace les quatre formules ; le fichier garde son nom, son titre change (consigne de la tâche).
  > # Abonnements · forfait et fonctions
- **Ligne 15**, réécrite. Le sommaire du fichier suit le modèle de la carte.
  > Décisions de l'éditeur sur le forfait, les fonctions, leurs liens et leur plafond, les options (établissements, comptes, factures en plus), le compte des factures, la place des fichiers déposés, l'ajout et le retrait d'une fonction et le paiement à l'année ; elles s'appliquent à tout le code et se lisent avec « Abonnements » (abonnements.md), qui garde l'abonnement et ses prix datés, les jours comptés, les factures de PILIQI et leur TVA, le paiement, l'impayé et la suspension, la résiliation, la réactivation, le changement de prix et les lectures permises ; chaque règle des abonnements se lit dans un seul des deux fichiers ; une nouvelle décision de ce thème s'écrit ici, courte et claire, à la place de celle qu'elle change (décision de Claude, option recommandée).
- **Ligne 19**, réécrite. Décision de l'éditeur : la carte (page version 8) remplace les quatre formules ; « Stockage » remplace « Stock et fidélité », à 5 € HT en attendant sa réponse (question Q1).
  > - Le forfait et les fonctions (décision de l'éditeur) : PILIQI n'a pas de formule ; chaque société « Entreprise » a le forfait, 13 € HT par mois, avec 1 établissement, 1 compte en plus de celui du propriétaire et 20 factures par mois compris, et tout ce qui est « dans votre forfait », devis compris ; elle y ajoute, une à une, les fonctions qu'il lui faut, chacune à son prix HT par mois : « TVA en temps réel », 8 € ; « Charges », 8 € ; « Chiffres clés », 5 € ; « Trésorerie », 5 € ; « Stockage », 5 € ; « Devis en ligne », 8 € ; « Comptabilité », 15 € ; « Votre comptable », 15 € ; « Paiement par lien », 20 € ; aucune n'est mise en avant ; le forfait et les fonctions ne coûtent jamais plus de 79 € HT par mois (ci-dessous, « Plafond ») (prix de « Stockage » : décision de Claude, option recommandée).
- **Ligne 20**, réécrite. Contenu du forfait de la carte ; la remise de fidélité et le stock y vont (consigne de l'éditeur sur la case « Stockage ») ; la caisse reste dans le forfait, sans option ni prix à part (décision de l'éditeur, commit e1a783f2).
  > - Dans le forfait : tout ce que la page des abonnements range « dans votre forfait » : vendre, relances, remise de fidélité, factures répétées, bons de commande et de livraison et logo compris ; devis, acomptes et chantiers ; encaisser, avec la caisse de chaque établissement et sa caisse sécurisée (registre, ticket Z, clôtures, attestation et e-reporting) ; acheter et stocker, avec le stock, les commandes aux fournisseurs, les quantités proposées depuis le stock bas, la marchandise reçue avant sa facture, l'inventaire et la casse ; facture électronique ; équipe et établissements ; votre activité ; garder, avec les documents par période (fichier prêt 7 jours, refait quand on veut), les documents faits par PILIQI sans limite et 1 Go de place pour les fichiers déposés (ci-dessous, « Stockage ») ; une fonction qu'aucune ligne ci-dessous ne range est dans le forfait ; les cumuls de la franchise en base, leurs alertes, la certification et les déclarations de dépassement, la liste des documents émis en franchise après la date de fin, le rythme de la CA3 et son alerte, le régime d'imposition des bénéfices d'une entreprise individuelle, les cumuls du plafond du régime micro et leurs alertes font partie des réglages fiscaux et sont dans le forfait : ils se lisent dans l'espace de la société par le propriétaire et l'administrateur qui peut modifier les réglages fiscaux, même sans la page « TVA » (relances, réglages fiscaux et régime micro : décision de Claude, option recommandée ; remise de fidélité, stock et 1 Go : décision de l'éditeur ; caisse dans le forfait : décision de l'éditeur). Le guichet unique (OSS) est dans le forfait (voir « Guichet unique OSS », « Guichet unique dans le forfait ») (décision de Claude, option recommandée).
- **Ligne 21**, réécrite. Ce qu'ajoutait l'Essentielle devient la fonction « Devis en ligne ».
  > - « Devis en ligne » ajoute « Envoyer par e-mail » et le lien du devis, son acceptation et sa signature en ligne, et le contrat de location accepté par le même lien (voir « Devis ») ; dans le forfait, un devis se fait, s'émet remis en main propre, imprimé ou envoyé hors de PILIQI, se suit, se transforme en facture, et l'établissement note l'accord ou le refus ; « Devis en ligne » se prend seule, sans autre fonction (décision de l'éditeur).
- **Ligne 22**, réécrite. Ce qu'ajoutait l'Étendue se partage entre quatre fonctions : celle-ci, puis « Chiffres clés » et « Trésorerie » (ligne 24).
  > - « TVA en temps réel » ajoute la page « TVA » : la TVA de chaque mois, estimée jusqu'à la déclaration, le crédit de TVA suivi et reporté, la CA3 et ses lignes préparées, déposée par la société hors de PILIQI puis notée (voir « Déclaration de TVA », « CA3 notée »), ou par son cabinet lié (ci-dessous, « Liens entre les fonctions ») ; « Charges » ajoute la page « Charges » : chaque charge avec sa pièce et sa TVA déductible, son tableau, sa liste, ses exports PDF et Excel, la validation par le propriétaire, les notes de frais, les indemnités kilométriques et « Importer en charge » d'une facture reçue de frais (décision de l'éditeur, précisée par Claude, option recommandée).
- **Ligne 23**, réécrite. La comptabilité générale de la Complète devient la fonction « Comptabilité », 15 € HT.
  > - « Comptabilité » ajoute la comptabilité générale (écritures saisies, lettrage, rapprochement bancaire, grand livre, balance, immobilisations, clôture, comptes annuels et liasse fiscale, FEC) et la tenue de chaque exercice, « Tenue dans PILIQI », ou « Tenue par mon cabinet » avec « Votre comptable » ; sans elle, chaque exercice est « Tenue hors de PILIQI par mon expert-comptable », les écritures générées se font toujours et s'exportent au format du FEC, l'entreprise individuelle au régime micro garde ses livres du micro-entrepreneur et le régime de TVA reste dans le forfait ; après le régime micro, sa comptabilité suit cette fonction comme celle de toute société (voir « Comptabilité de la société ») (décision de l'éditeur, précisée par Claude, option recommandée).
- **Ligne 24**, réécrite. Fonctions « Chiffres clés » (marge brute et meilleurs produits, comme la page v8), « Trésorerie » et « Stockage » ; place des fonctions nées de l'étude ; la banque n'a pas de case dans la page : elle va avec « Trésorerie » ou « Comptabilité » (question Q7).
  > - « Chiffres clés » ajoute les chiffres clés, les graphiques, la marge brute et les meilleurs produits, par établissement ou pour tous, comparés à l'année précédente ; « Trésorerie » ajoute la page « Trésorerie » (banque, espèces, factures à encaisser, échéances connues) et ses semaines à venir ; l'import des relevés de banque et ses propositions viennent avec « Trésorerie » ou « Comptabilité », le lettrage, le compte d'attente et l'affectation en écritures avec « Comptabilité » ; « Stockage » lève la limite de place des fichiers déposés (ci-dessous, « Stockage ») ; les fonctions nées de l'étude des logiciels se rangent ainsi : les semaines à venir dans « Trésorerie », les indemnités kilométriques dans « Charges », les quantités proposées depuis le stock bas, la remise de fidélité, les factures récurrentes, les variantes, le bon de commande, le logo, le bon de livraison et « Écrire à l'éditeur » dans le forfait, l'aide publique pour tous (décision de l'éditeur, précisée par Claude, option recommandée ; banque : décision de Claude, option recommandée).
- **Ligne 25**. Plus de formule : seul le mot change.
  - « ne se fait dans aucune formule » devient « ne se fait ni dans le forfait ni dans une fonction »
- **Ligne 26**, réécrite. Le paiement par lien de la Complète devient la fonction « Paiement par lien », 20 € HT.
  > - L'API n'est ni dans le forfait ni dans une fonction, l'éditeur ne la retenant pas ; « Paiement par lien » ajoute le paiement d'une facture par un lien avec Stripe, par carte, Apple Pay et Google Pay compris, sur le compte Stripe de la société (voir « Intégrations et paiement en ligne ») (décision de l'éditeur, précisée par Claude, option recommandée).
- **Ligne 27**, réécrite. Décision de l'éditeur : l'abonnement du cabinet est à part, sur une page dédiée (étude W28-abonnement : sa proposition attend les réponses de l'éditeur, rien n'en est repris) ; rien n'est inventé ; un cabinet n'a jamais « Votre comptable » : c'est le cabinet corrigé de la page v8 (« jamais de caisse ni de « Votre comptable » », `W27/consigne-editeur-formules-inutiles.md` l. 24), que l'éditeur a accepté (« oui ») ; un cabinet ne déclare pas d'expert-comptable (cabinets.md l. 74).
  > - Un cabinet d'expertise comptable a son abonnement à part, qui suit sa page dédiée : le forfait, les fonctions, le plafond et les options de ce fichier ne valent que pour une société « Entreprise » ; un cabinet n'a jamais « Votre comptable » ; ce que paie un cabinet et comment son abonnement se compte s'écrivent avec cette page, aux prix que décide l'éditeur (décision de l'éditeur).
- **Ligne 28**, réécrite. Décision de l'éditeur : pas de lien avec un cabinet sans « Votre comptable » ; « Votre comptable » cochée d'office sur la page de l'invitation (question Q13).
  > - « Votre comptable » ajoute le cabinet lié ou l'expert-comptable déclaré, ce qu'il voit, choisi par la société, les échanges (messages, questions sur une pièce, demandes de documents, avis par la cloche et par e-mail, « À faire », copie à la fin du lien) et « Mon cabinet » (livrables, échéances, lettre de mission) ; sans elle, ni lien ni déclaration : la société donne à son comptable ses documents et ses écritures exportés, et déclare sa TVA elle-même ; avec elle, ce que le comptable lit ou fait suit les autres fonctions prises (ci-dessous, « Liens entre les fonctions ») ; une société qui la retire voit son lien ou sa déclaration finir le jour où le retrait prend effet, le cabinet gardant son dossier, sans lien ; une société invitée par son cabinet a « Votre comptable » cochée d'office sur la page de son invitation ; si elle la décoche, elle est validée sans lien, son invitation « En attente », sans expiration, le cabinet la voyant « En attente », sans la raison, jusqu'à ce qu'elle ajoute « Votre comptable », qui fait naître le lien, ou que l'invitation prenne fin (voir « Cabinets d'expertise comptable », « Sur la page de son invitation ») (décision de l'éditeur, précisée par Claude, option recommandée).
- **Ligne 29**, réécrite. « Passer à la Complète » devient l'ajout de « Votre comptable ».
  > - La suspension et la résiliation ne retirent aucune fonction : le lien ou la déclaration qui dure continue en lecture (voir « Le cabinet hors des établissements ») ; une société résiliée ne déclare plus, ne désigne plus et n'accepte plus de demande ; une société sans « Votre comptable » qui veut désigner un cabinet voit « « Votre comptable » n'est pas dans votre abonnement. », le propriétaire y voyant « Ajouter cette fonction » ; une demande de rattachement qu'elle reçoit propose « Ajouter « Votre comptable » et accepter », un seul geste (voir « Cabinets d'expertise comptable », « Une demande de rattachement reçue ») ; la demande reste ouverte pendant son délai (décision de Claude, option recommandée).
- **Ligne 30**, réécrite. Menus par fonction ; l'écran s'appelle « Changer vos fonctions et vos options » ; « Ce qu'il vous faut » et la formule proposée disparaissent (consigne de la tâche).
  > - Menus : le menu de l'espace de la société et celui d'un établissement ne montrent que les entrées des fonctions prises ce jour-là, comme ils ne montrent que les activités cochées et les autorisations du compte (voir « Écrans ») ; l'entrée « Cabinet comptable » ne se montre qu'avec « Votre comptable » ; une fonction retirée garde son entrée, en lecture seule, tant qu'elle a quelque chose à lire (charges, CA3, comptabilité, copie des échanges) ; « Changer vos fonctions et vos options » montre chaque fonction avec ce qu'elle ajoute, son prix et ses liens avec les autres, puis le total, plafond compris, chaque fonction disant ce qu'elle coûte de plus ce jour-là, « 0 € de plus » quand le plafond est atteint, et ne coche ni ne propose rien d'office, hors « Charges » (ci-dessous, « Liens entre les fonctions ») (décision de Claude, option recommandée).
- **Ligne 31**, réécrite. La garde lit les fonctions prises au lieu de la formule ; un message par fonction, avec « Ajouter cette fonction » pour le propriétaire (consigne de la tâche).
  > - Chaque route, chaque action et chaque tâche d'une fonction lit les fonctions de la société prises ce jour-là, dans la transaction de son écriture : sans la fonction, une page rend « [Fonction] n'est pas dans votre abonnement. », [Fonction] étant son nom entre guillemets, le propriétaire y voyant aussi « Ajouter cette fonction », qui ouvre « Changer vos fonctions et vos options » sur elle ; un geste sans la fonction est refusé avec le même message, sans rien écrire ; une tâche en file s'arrête sans rien envoyer ; ce qu'un retrait laisse lisible reste ouvert en lecture ; les autorisations d'une fonction qui n'est pas prise restent enregistrées, sans effet, la fenêtre des autorisations les montrant grisées, « Hors de votre abonnement », et elles reprennent effet à l'ajout de la fonction (décision de Claude, option recommandée) ; les fonctions de la société et cette garde se codent dès le début du code, sans attendre l'accord sur la plateforme des factures de l'éditeur (Q24.5) : chaque fonction naît gardée.
- **Ligne 32**, réécrite. Décisions de l'éditeur du modèle de la carte (« Charges » ajoutée d'elle-même, lignes ajustées ; la CA3 du cabinet lié suit la case « TVA en temps réel », question Q16) ; la formule proposée de l'ancienne ligne n'existe plus.
  > - Liens entre les fonctions (décision de l'éditeur, précisée par Claude, option recommandée) : « Charges » s'ajoute d'elle-même, à son prix, avec « TVA en temps réel » ou « Comptabilité », la déclaration et les comptes annuels ne pouvant se passer de ses charges ; elle ne se retire pas tant que l'une d'elles est prise ; quand plus aucune ne l'est, elle part avec la dernière, sauf si elle avait été prise pour elle-même, ce que garde sa période (ci-dessous, « Fonctions prises ») ; aucune autre fonction n'en ajoute une ; le comptable ne valide les charges qu'avec « Charges » ; le cabinet lié ne prépare et ne télétransmet la CA3 qu'avec « Votre comptable », « TVA en temps réel » et « Charges » ; « Mon cabinet » n'a les écritures et leur révision qu'avec « Comptabilité » ; la « Trésorerie » ne montre la TVA estimée et l'échéance de la CA3 qu'avec « TVA en temps réel », et les charges à venir qu'avec « Charges ».
- **Ligne 33**, réécrite. Options inchangées, hors du plafond ; la caisse reste dans le forfait (décision de l'éditeur) ; 480 et 500 gardés.
  > - Options, hors du plafond (décision de l'éditeur, précisée par Claude, option recommandée) : chaque établissement ouvert en plus de celui compris, 20 € HT par mois ; chaque compte en plus de celui compris, 5 € HT par mois ; les factures en plus, par 10, de 30 à 480 par mois, 0,20 € HT chacune, un nombre tapé entre deux dizaines montant à la dizaine du dessus : le nombre choisi s'ajoute aux 20 comprises, et le nombre de factures du mois est 20 plus ce nombre (30 en plus font 50 factures par mois et coûtent 6,00 € HT ; 480 en plus font 500 factures et coûtent 96,00 € HT) ; chaque facture au-delà du nombre de factures du mois, 20 sans l'option, 0,30 € HT, comptée à la fin du mois (à l'année, au-delà du nombre de l'année : ci-dessous, « Paiement chaque mois ou à l'année ») ; au-delà de 480 factures en plus par mois (plus de 500 factures par mois) : sur devis, un nombre tapé au-dessus de 480 ouvrant « Demander un devis ».
- **Ligne 34**, réécrite. La formule propre devient un forfait propre (consigne de la tâche ; question Q10).
  > - Devis au-delà de 480 factures en plus par mois (plus de 500 factures par mois) : « Demander un devis » ouvre « Écrire à l'éditeur » avec le sujet « Devis pour plus de 500 factures par mois » ; le devis accepté devient un forfait daté propre à cette société, écrit par deux opérateurs ; d'ici là, la société garde son forfait, au plus 480 factures en plus par mois, et chaque facture au-delà à 0,30 € HT ; sur la page publique, le bouton mène à « Aide et contact » ; le forfait propre porte l'identifiant de cette société, et la page publique, l'écran « Changer vos fonctions et vos options » d'une autre société et la facturation des autres sociétés ne le lisent jamais, par un filtre explicite et testé (voir « Administration de l'éditeur », « Un forfait propre à une société ») (décision de Claude, option recommandée).
- **Ligne 35**, réécrite. « Forfait » ne nomme plus que la base de 13 € ; le total payé d'avance est l'abonnement du mois.
  > - L'abonnement du mois : le forfait, les fonctions, ramenés au plafond, les établissements, les comptes et le nombre de factures choisis se paient chaque mois, ou à l'année avec 15 % de moins sur tout, même si la société fait moins de factures ; rien ne s'arrête au-delà du nombre de factures du mois ou de l'année, ni une facture, ni sa réception, ni une vente à la caisse (décision de l'éditeur).
- **Ligne 37**. Un compte compris dans le forfait ; les comptes d'un cabinet suivent sa page dédiée (attend W28).
  - « (administrateur, responsable, vendeur, observateur, et membre du cabinet pour un cabinet) » devient « (administrateur, responsable, vendeur, observateur) »
  - « le nombre ne descend jamais sous les comptes compris » devient « le nombre ne descend jamais sous le compte compris »
- **Ligne 38**. Un compte compris ; le membre du cabinet attend la page dédiée (W28) ; l'ancre « Un compte suspendu compte » reste.
  - « , et un membre du cabinet compte chaque jour, suspendu ou non, jusqu'à son retrait » s'enlève
  - « quand elle dépasse les comptes compris » devient « quand elle dépasse le compte compris »
  - « dont [m] en plus de ceux compris. » devient « dont [m] en plus de celui compris. »
  - « compte de plusieurs établissements, membre du cabinet et alerte » devient « compte de plusieurs établissements et alerte »
- **Ligne 39**. Décision de l'éditeur : les factures d'acompte et les avoirs ne comptent pas.
  - « (série « FAC », facture faite d'un ticket payé, facture d'acompte) » devient « (série « FAC », facture faite d'un ticket payé) »
  - « ne comptent jamais les avoirs émis ou reçus, » devient « ne comptent jamais les factures d'acompte, les avoirs émis ou reçus, »
  - « un jour qui ne compte pas pour la formule » devient « un jour qui ne compte pas pour le forfait »
- **Ligne 41**. Plus de formule : seul le message change.
  - « « Seul le propriétaire change la formule et les options. » » devient « « Seul le propriétaire change les fonctions et les options. » »
- **Ligne 42**, réécrite. Décision de l'éditeur : une fonction ajoutée vaut tout de suite, retirée au mois suivant (à l'année, à la fin de l'année payée).
  > - Le propriétaire choisit aux premières étapes les fonctions, le paiement et le nombre de factures, le forfait seul, « Chaque mois » et aucune facture en plus choisis d'office (20 factures par mois), aucune fonction cochée, et en change jusqu'à la validation ; une société invitée par son cabinet les choisit sur la page de son invitation, « Votre comptable » cochée d'office, et en change jusqu'à l'acceptation, qui la valide : ses premières étapes n'ont plus ce choix (voir « Cabinets d'expertise comptable », « Sur la page de son invitation ») ; ensuite, le propriétaire les change seul par « Changer vos fonctions et vos options », avec les gardes dites ci-dessous (« Changer les fonctions, les options, le nombre de factures ») : ajouter une fonction ou des factures en plus prend effet le jour même ; retirer une fonction ou des factures en plus prend effet, chaque mois, le 1er du mois suivant, à l'année, à la fin de l'année payée, annulable jusque-là ; un établissement fermé et un compte retiré s'arrêtent comme le disent leurs règles (ci-dessus, « Établissements du forfait » et « Comptes du forfait ») ; le jour d'un ajout compte avec ce qui est ajouté et le compte du mois continue (décision de l'éditeur, précisée par Claude, option recommandée).
- **Ligne 43**. Mêmes gardes ; l'ancre devient « Changer les fonctions, les options » (citée dans abonnements.md l. 64).
  - « - Changer la formule, les options, le nombre de factures ou le paiement (chaque mois ou à l'année), et annuler une baisse à venir : » devient « - Changer les fonctions, les options, le nombre de factures ou le paiement (chaque mois ou à l'année), et annuler un retrait à venir : »
- **Ligne 44**, réécrite. Ce que cachait une baisse se dit fonction par fonction ; l'ancre devient « Retirer une fonction n'efface rien » (citée dans abonnements.md l. 74).
  > - Retirer une fonction n'efface rien : ce qu'elle a fait se lit, se télécharge et s'exporte, sans geste nouveau ; sans « Devis en ligne », un devis ou un contrat de location déjà envoyé par son lien reste acceptable jusqu'à sa date ; sans « Charges », les charges, notes de frais et indemnités déjà faites restent lisibles ; sans « TVA en temps réel », les CA3 notées restent lisibles et la TVA du mois se cache ; sans « Chiffres clés » ou « Trésorerie », leurs pages se cachent ; sans « Comptabilité », la comptabilité générale passe en lecture seule : les écritures générées depuis les documents continuent et s'exportent au format du FEC, double authentification redemandée ; sont refusés l'écriture saisie, le lettrage, le rapprochement, les immobilisations, la clôture, les comptes annuels, la liasse et le FEC conforme ; les exercices et les mois tenus avant le retrait se lisent et se téléchargent ; l'exercice en cours devient « Tenue hors de PILIQI par mon expert-comptable » le jour où le retrait prend effet ; sans « Votre comptable », le lien du cabinet finit le jour où le retrait prend effet, avec la copie des échanges (voir « Échanges entre le comptable et la société ») ; sans « Paiement par lien », un lien de paiement déjà envoyé reste payable ; sans « Stockage », aucun fichier ne s'efface (ci-dessous, « Stockage ») (décision de Claude, option recommandée).
- **Ligne 45**, réécrite. La baisse qui quittait la Complète devient le retrait de « Votre comptable ».
  > - La fin du lien ou de la déclaration par le retrait de « Votre comptable » se fait dans la transaction de la tâche qui applique le retrait, à 00:00 du jour où il prend effet, au calendrier du siège de la société, avec tous les effets d'une fin décidée du côté du client (copie des échanges, téléchargements « Expiré », comptes de la déclaration retirés, événement du journal des établissements, journaux d'audit, message au cabinet) ; la confirmation du retrait le dit : « Le lien avec [cabinet] prendra fin le JJ/MM/AAAA. » ; annuler le retrait avant ce jour garde le lien (décision de Claude, option recommandée).
- **Ligne 46**, réécrite. « Revenir à la Complète » devient reprendre la fonction.
  > - Reprendre « Votre comptable » ou « Comptabilité » ne fait revivre ni lien, ni déclaration, ni tenue : un nouveau lien naît d'une invitation, d'une demande ou d'une déclaration, relie le dossier existant du cabinet et part de pièces « À traiter », hors celles des exercices clos ; un exercice passé « Tenue hors de PILIQI » par le retrait le reste jusqu'à sa clôture (décision de Claude, option recommandée).
- **Ligne 47**, réécrite. Prix gardés ligne par ligne (consigne de la tâche ; question Q12).
  > - Pendant les douze mois qui suivent sa validation, la société garde, pour le forfait, chaque fonction, le plafond et chaque option, les prix en vigueur à sa validation, même pour une fonction ou une option qu'elle prend ensuite ; une année payée garde ses prix jusqu'à sa fin, un nouveau prix s'appliquant à la première année qui commence après sa date (décision de Claude, option recommandée).
- **Ligne 48**. Décision de l'éditeur : à l'année, les 15 % se prennent sur le prix plafonné ; les règles de l'année restent.
  - « à l'année, 15 % de moins sur chaque ligne du forfait, 12 mois payés d'avance et jamais remboursés ; baisser ou résilier prend effet à la fin de l'année payée, » devient « à l'année, 15 % de moins sur tout, pris sur le forfait et les fonctions une fois ramenés au plafond et sur chaque option, 12 mois payés d'avance et jamais remboursés ; retirer une fonction ou des factures en plus, ou résilier, prend effet à la fin de l'année payée, »
  - « ; monter prend effet le jour même » devient « ; ajouter prend effet le jour même »
- **Ligne 50**. La hausse d'une formule devient l'ajout d'une fonction, sous le plafond.
  - « ; une formule montée se paie pour la différence de prix » devient « ; une fonction ajoutée se paie pour la hausse du prix du forfait et des fonctions ramené au plafond, rien quand le plafond est déjà atteint (ci-dessous, « Plafond ») »
- **Ligne 52**. La baisse devient le retrait d'une fonction.
  - « quand la société baisse, résilie, ferme un établissement, retire un compte » devient « quand la société retire une fonction ou des factures en plus, résilie, ferme un établissement, retire un compte »
- **Ligne 53**. Les conditions générales disent la carte ; l'ancre « Les conditions générales, acceptées avant » reste (lois-a-relire.md l. 183).
  - « les formules et leurs prix HT, le forfait, les factures au-delà, » devient « le forfait, chaque fonction et son prix HT, le plafond, les options, les factures au-delà, le devis au-delà de 500 factures par mois, la place des fichiers déposés, »
  - « la date d'effet de chaque hausse, baisse et résiliation » devient « la date d'effet de chaque ajout, retrait et résiliation »
- **Nouvelle ligne à la fin**. Décision de l'éditeur : le forfait et les fonctions ne coûtent jamais plus de 79 € HT par mois ; calcul d'un mois incomplet et d'un ajout en cours de mois (question Q6) ; la ligne du plafond n'existe que si un jour dépasse 79 €, pour qu'aucun arrondi ne fasse une fausse ligne d'un centime.
  > - Plafond (décision de l'éditeur, précisée par Claude, option recommandée) : chaque jour compté, le forfait et les fonctions prises ce jour-là se comptent au plus 79 € HT par mois ; les établissements, les comptes et les factures ne comptent jamais dans le plafond ; le mois, le montant plafonné est la somme, sur ses jours comptés, du plus petit de (forfait + fonctions du jour) et de 79 €, divisée par les jours du mois et arrondie une fois au centime ; le forfait et chaque fonction se facturent sur leur ligne, prix × jours comptés ÷ jours du mois, arrondie une fois ; une ligne « Plafond de 79 € HT par mois » n'existe que si, au moins un jour compté, le forfait et les fonctions de ce jour dépassent 79 € : elle ramène alors la somme de ces lignes au montant plafonné, en négatif, quand cette somme le dépasse ; sinon, le total est la somme des lignes arrondies, sans ligne du plafond ; à l'année, le forfait et les fonctions coûtent au plus 79 € × 12, moins 15 %, soit 805,80 € HT, et un ajout en cours d'année se paie (prix ramené au plafond après l'ajout − prix ramené au plafond avant) × 12, moins 15 %, × jours qui restent, le jour de l'ajout compris, ÷ jours de l'année payée, arrondi une fois ; exemple, mois de 30 jours : le forfait, « Charges », « Comptabilité », « Votre comptable » et « Paiement par lien » (71 €) tout le mois, puis « TVA en temps réel » et « Trésorerie » ajoutées le 16 : lignes 71,00 + 4,00 + 2,50 = 77,50 €, plafond − 2,50 €, total 75,00 € HT.
- **Nouvelle ligne à la fin**. Décision de l'éditeur : chaque case dans une table de la base, et le logiciel se conduit d'après elles (tables du relevé `releve-plan-et-tables.md`, § 3.2) ; périodes datées pour la garde, la facture et le prorata ; `tarifs_abonnement` tient chaque valeur de la carte (decision-editeur.md l. 43), table du site pour que la page publique et chaque société la lisent ; le forfait propre a sa table de la société (`releve-plan-et-tables.md`, T-07) ; la place utilisée prend le nom de table de l'étude du stockage (`place_documents`).
  > - Fonctions prises et garde commune (chaque case dans une table de la base et garde commune : décision de l'éditeur ; le reste : décision de Claude, option recommandée) : `tarifs_abonnement`, table du site écrite par l'éditeur, tient, datés, le prix du forfait et ce qu'il comprend (1 établissement, 1 compte en plus du propriétaire, 20 factures par mois, la place comprise), le plafond de 79 €, la remise de 15 % à l'année, le prix d'un établissement, d'un compte et d'une facture en plus, et celui d'une facture au-delà ; `tarifs_fonctions`, table du site, tient le prix daté de chaque fonction ; le forfait propre d'une société vit dans `tarifs_propres`, table de la société (`BelongsToSociete`) avec sa sécurité au niveau des lignes, écrite par le seul geste à deux de l'éditeur et lue par un filtre explicite et testé sur sa société (voir « Administration de l'éditeur », « Un forfait propre à une société ») ; chaque fonction prise par une société vit en périodes datées dans `fonctions_societe` (début, fin, prise pour elle-même ou ajoutée d'elle-même, qui l'ajoute, qui la retire, retrait à venir), son paiement et ses factures en plus dans `reglages_abonnement`, tables de la société (`BelongsToSociete`) ; la place utilisée est une ligne par société dans `place_documents` (`BelongsToSociete`), mise à jour dans la transaction de chaque dépôt compté et de chaque effacement qui retire un fichier compté (voir « E-mails, journal d'audit, téléchargements, fichiers reçus », « Place des fichiers déposés ») ; avant la validation de la société, les choix se changent librement et aucune période ne commence ; une seule période est ouverte par fonction, figée sauf sa fin et son retrait à venir, jamais supprimée, ce que la base garantit, comme elle refuse une période d'une fonction grisée (ci-dessous, « Ce qui ne sert pas à une société ») ; tout le logiciel (menus, pages, boutons, gestes, tâches en file, limites des factures, des comptes, des établissements et de la place) décide d'après ces lignes en vigueur ce jour-là, lues dans la transaction de l'écriture, jamais d'après une liste ou un prix écrits dans le code, par une seule garde commune que chaque route, action et tâche appelle, avec un test par fonction prise et non prise ; un cabinet d'expertise comptable suit sa page dédiée.
- **Nouvelle ligne à la fin**. Décision de l'éditeur : 1 Go compris dans le forfait, case « Stockage » pour une place sans limite ; place pleine et prix à confirmer (questions Q1 à Q3).
  > - Stockage (décision de l'éditeur, précisée par Claude, option recommandée) : le forfait comprend 1 Go de place pour les fichiers que la société dépose, et « Stockage », prise une fois pour toute la société, lève cette limite ; la place, ce qui y compte, son alerte et la place pleine suivent « E-mails, journal d'audit, téléchargements, fichiers reçus », « Place des fichiers déposés » ; tout fichier se garde dix ans, avec ou sans « Stockage », et retirer « Stockage » n'en efface aucun : au-delà de 1 Go, les dépôts suivants sont refusés comme à la place pleine.
- **Nouvelle ligne à la fin**. Consigne de l'éditeur : « Comptabilité » grisée au régime micro, avec sa raison, sauf un régime réel enregistré ; la TVA en franchise en base, au remboursement forfaitaire agricole et en activité exonérée suit la même idée, aucune déclaration n'y étant due (tva-exigible-et-regimes.md l. 64 ; question Q11).
  > - Ce qui ne sert pas à une société (Comptabilité : décision de l'éditeur ; TVA en temps réel : décision de Claude, option recommandée) : sur « Changer vos fonctions et vos options » et aux premières étapes, une fonction qui ne sert pas à la société ce jour-là se grise, avec sa raison, et ne se coche pas : « Comptabilité » pour une entreprise individuelle au régime micro sans régime réel enregistré (« Au régime micro, la loi vous en dispense : vos livres du micro-entrepreneur sont dans votre forfait. ») ; « TVA en temps réel » en franchise en base sans sortie enregistrée (« En franchise en base, vous ne déclarez pas de TVA. »), au remboursement forfaitaire agricole ou en activité exonérée de TVA sans autre régime enregistré (« Votre régime ne vous fait déclarer aucune TVA. »), ou quand aucun établissement n'est dans un territoire de la TVA (« Vos établissements sont hors du territoire de la TVA. ») ; une fonction déjà prise qui cesse de servir ne se retire jamais d'elle-même : sa case dit la raison et le propriétaire la retire s'il le veut ; la page publique, qui ne lit aucune donnée d'une société, ne grise rien.

### abonnements.md

- **Ligne 15**. Renvois au titre nouveau ; la garde porte sur les fonctions.
  - « Les formules, leurs prix et leurs options sont décidés par l'éditeur (voir « Abonnements · formules », abonnements-formules.md). » devient « Le forfait, les fonctions, leurs prix, le plafond et les options sont décidés par l'éditeur (voir « Abonnements · forfait et fonctions », abonnements-formules.md). »
  - « ; la formule de la société et la garde de ses fonctions n'en font pas partie et se codent dès le début du code (voir « Abonnements · formules »). » devient « ; les fonctions de la société et leur garde n'en font pas partie et se codent dès le début du code (voir « Abonnements · forfait et fonctions »). »
- **Ligne 20**, réécrite. Le cas du cabinet renvoie à sa page dédiée (attend W28).
  > - Étape 12 de la feuille de route : une société non validée n'est jamais facturée ; chaque mois, un établissement en plus se paie d'après ses périodes d'activité, s'arrêtant à sa fermeture et reprenant à sa réouverture ; à l'année, un établissement fermé reste payé jusqu'à la fin de l'année payée, sans remboursement, et reprend sans nouveau prix s'il rouvre avant ; une société ne paie rien un jour où aucun de ses établissements n'est ouvert, un cabinet d'expertise comptable suivant sa page dédiée (voir « Abonnements · forfait et fonctions », « Un cabinet d'expertise comptable a son abonnement à part ») ; suspension, résiliation et réactivation se font au niveau de la société (à l'année : décision de l'éditeur ; décision de Claude, option recommandée).
- **Ligne 24**, réécrite. Les prix se datent ligne par ligne (forfait, fonction, plafond, option) au lieu d'une formule datée.
  > - Prix (décision de Claude) : le forfait, chaque fonction, le plafond et chaque option ont, datés, leur prix mensuel HT, et le forfait son établissement, son compte et ses factures compris, parmi ce que l'éditeur a accepté (voir « Abonnements · forfait et fonctions ») ; un nouveau prix, une nouvelle option, une nouvelle fonction, moins de comptes ou de factures compris, ou un changement de ce que contient le forfait ou une fonction, font une nouvelle ligne de prix datée, jamais un prix modifié ; l'abonnement suit chaque jour les fonctions prises et les prix en vigueur (options : décision de l'éditeur ; décision de Claude, option recommandée).
- **Ligne 25**, réécrite. Changement de prix ligne par ligne (consigne de la tâche).
  > - Un nouveau prix du forfait, d'une fonction, du plafond ou d'une option, ou moins de comptes ou de factures compris, est une nouvelle ligne de prix datée, annoncée comme un changement de prix (voir « Changement de prix ») ; un prix ou un plafond plus haut, moins de comptes ou de factures compris, ou une chose retirée du forfait ou d'une fonction, est une hausse (décision de Claude, option recommandée).
- **Ligne 28**, réécrite. La formule devient le forfait et les fonctions ; le jour compté d'un cabinet attend sa page dédiée (W28).
  > - pour le forfait, les fonctions, les comptes et les factures en plus, un jour compte quand la société est validée, ni résiliée ni suspendue, quel que soit le motif, et qu'au moins un de ses établissements, non suspendu par l'éditeur, a été dans une période d'activité à un moment de ce jour, au calendrier de son territoire ; un jour sans établissement ouvert ne coûte rien chaque mois, et à l'année l'année payée reste payée, sans remboursement, hors un jour où ses seuls établissements ouverts sont suspendus par l'éditeur sans faute, dont la part du forfait et des fonctions se rembourse (ci-dessous, « les jours entiers payés et non servis ») ; un cabinet d'expertise comptable suit sa page dédiée (décision de Claude, option recommandée ; suspension : décision de l'éditeur) ;
- **Ligne 29**, réécrite. Le forfait et les fonctions prennent la place de la formule .
  > - le mois facturé est celui du calendrier du siège pour le forfait, les fonctions, les comptes et les factures, et celui de l'établissement pour sa ligne ; aucun jour ne compte après la révocation ;
- **Ligne 30**, réécrite. Prorata par jour de chaque fonction, sous le plafond.
  > - chaque mois, chaque ligne d'un mois incomplet (validation, fonction, établissement ou compte ajouté ou arrêté, suspension, résiliation) se paie prix × jours comptés ÷ jours du mois, arrondi une fois, le forfait et les fonctions ramenés au plafond par sa ligne (voir « Abonnements · forfait et fonctions », « Plafond ») ; les factures en plus se paient pour le mois entier dès qu'un jour du mois compte, au plus haut nombre choisi du mois (décision de Claude, option recommandée) ;
- **Ligne 31**. La part de la formule devient celle du forfait et des fonctions.
  - « part de la formule un jour où ses seuls établissements ouverts » devient « part du forfait et des fonctions un jour où ses seuls établissements ouverts »
- **Ligne 32**, réécrite. L'abonnement du cabinet est à part (décision de l'éditeur, attend W28).
  > - Chaque société paie son propre abonnement : un cabinet le sien, selon sa page dédiée ; un client invité par lui, ou venu par la déclaration de son expert-comptable, paie le sien, comme toute société ; aucune facture ne parle d'une autre société (décision de Claude, option recommandée).
- **Ligne 33**. L'écran montre le forfait et les fonctions.
  - « qui en montre la formule, le paiement, » devient « qui en montre le forfait, les fonctions, la ligne du plafond s'il s'applique, le paiement, »
- **Ligne 34**. « Formule » devient « forfait ».
  - « « Compris dans votre formule » » devient « « Compris dans votre forfait » »
  - « le prix d'un établissement en plus dans la formule en vigueur (« 20 € HT par mois » dans les quatre formules d'aujourd'hui) » devient « le prix d'un établissement en plus en vigueur (« 20 € HT par mois » aujourd'hui) »
  - « (voir « Abonnements · formules », « À l'année, l'abonnement paie ») » devient « (voir « Abonnements · forfait et fonctions », « À l'année, l'abonnement paie ») »
- **Ligne 38**. L'abonnement du cabinet est à part (attend W28).
  - « ; le cabinet a son propre abonnement, dans son espace, aux mêmes règles. » devient « ; le cabinet a son propre abonnement, dans son espace, selon sa page dédiée. »
- **Ligne 43**. « Forfait » ne nomme plus que la base de 13 € (le total est l'abonnement du mois).
  - « pour son forfait et ses factures au-delà » devient « pour son abonnement du mois et ses factures au-delà »
- **Ligne 44**. Renvoi au titre nouveau.
  - « (voir « Abonnements · formules », « Paiement chaque mois ou à l'année ») » devient « (voir « Abonnements · forfait et fonctions », « Paiement chaque mois ou à l'année ») »
- **Ligne 45**, réécrite. Une ligne pour le forfait, une par fonction, la ligne du plafond, une par option, avec leur TVA (consigne de la tâche).
  > - Une ligne par prix : le forfait, avec l'établissement compris du mois nommé, avec ses jours ; chaque fonction, avec ses jours ; la ligne « Plafond de 79 € HT par mois », en négatif, quand elle s'applique (voir « Abonnements · forfait et fonctions », « Plafond ») ; chaque établissement en plus (nom et code figés, du … au …, « n jours sur N ») ; les comptes en plus ; les factures en plus ; les factures au-delà ; chaque ligne porte sa quantité et son prix unitaire HT ; un mois incomplet : prix × jours comptés ÷ jours du mois, arrondi une fois au centime ; à l'année, chaque ligne : prix d'un mois × 12, la ligne du plafond ramenant le forfait et les fonctions à 79 € × 12, puis la remise « Paiement à l'année, 15 % » chiffrée ; la facture est faite une seule fois, ligne par ligne, et jamais recalculée ; son PDF garde son empreinte SHA-256 (CGI, ann. II, art. 242 nonies A, I, 8° et 9° ; C. com., L. 441-9, I) (décision de Claude, option recommandée).
- **Ligne 46**, réécrite. Le mois où la formule changeait devient le mois où une fonction change.
  > - Une fonction ajoutée ou retirée dans le mois a sa ligne, avec ses jours (prix × jours ÷ jours du mois), arrondie une fois ; la ligne du plafond se calcule jour par jour (voir « Abonnements · forfait et fonctions », « Plafond ») ; les factures au-delà s'impriment sur leur ligne, avec leur nombre, au territoire du siège (décision de Claude, option recommandée).
- **Ligne 51**. La ligne « Espace du cabinet » attend la page dédiée du cabinet (W28).
  - « ; la formule, les comptes en plus, les factures en plus et au-delà et la ligne « Espace du cabinet » prennent le territoire du siège » devient « ; le forfait, les fonctions, la ligne du plafond, les comptes en plus et les factures en plus et au-delà prennent le territoire du siège »
- **Ligne 54**, réécrite. L'import en charge suit la fonction « Charges ».
  > - Réception par la société : sa facture de PILIQI arrive dans « À attribuer », où seuls le propriétaire et l'administrateur qui a accès à tous les établissements la voient ; avec « Charges », ils l'importent en charge de « Toute la société », le type « Abonnements et logiciels » proposé (voir « Facture électronique (SUPER PDP) ») ; sans « Charges », elle se lit et se télécharge dans les factures reçues, « À attribuer » la montrant « Facture de PILIQI · sans « Charges » dans votre abonnement », sans bouton d'import ; la société lit aussi chaque facture et chaque avoir dans « Factures de PILIQI », qu'elle les ait importés ou non (décision de Claude, option recommandée).
- **Ligne 64**. Gestes réservés au propriétaire, nommés pour la carte ; renvoi à l'ancre nouvelle.
  - « changer la formule, les options, le nombre de factures ou le paiement (chaque mois ou à l'année), annuler une baisse à venir » devient « changer les fonctions, les options, le nombre de factures ou le paiement (chaque mois ou à l'année), annuler un retrait à venir »
  - « pour la formule, les options et le paiement, voir aussi « Abonnements · formules », « Changer la formule, les options » » devient « pour les fonctions, les options et le paiement, voir aussi « Abonnements · forfait et fonctions », « Changer les fonctions, les options » »
  - « formule, options et paiement : décision de Claude, option recommandée » devient « fonctions, options et paiement : décision de Claude, option recommandée »
- **Ligne 74**. La baisse de formule devient le retrait d'une fonction ; renvoi à l'ancre nouvelle.
  - « ni le nombre de factures choisi, ni une baisse de formule ne bloque jamais » devient « ni le nombre de factures choisi, ni le retrait d'une fonction, ni la place des fichiers déposés ne bloque jamais »
  - « et de ce qu'une baisse laisse lisible (voir « Abonnements · formules », « Baisser n'efface rien ») » devient « et de ce qu'un retrait laisse lisible (voir « Abonnements · forfait et fonctions », « Retirer une fonction n'efface rien ») »
- **Ligne 81**. La société reprend ses fonctions.
  - « reprend son abonnement le jour même, dans la formule, avec les comptes et le nombre de factures » devient « reprend son abonnement le jour même, avec le forfait, les fonctions, les comptes et le nombre de factures »
  - « au prix de la formule datée en vigueur ce jour-là » devient « aux prix datés en vigueur ce jour-là »
- **Ligne 82**. Changement de prix ligne par ligne (consigne de la tâche).
  - « - Changement de prix : une nouvelle formule datée, annoncée » devient « - Changement de prix : une nouvelle ligne de prix datée (forfait, fonction, plafond ou option), annoncée »
- **Ligne 91**, réécrite. La tâche lit les fonctions datées au lieu de la formule (isolation-et-lectures.md l. 79 renvoie ici).
  > - La tâche de facturation du mois lit les abonnements en cours (société, état) ; puis, une société à la fois, par l'identifiant de la société, les périodes de ses fonctions, les périodes d'activité de ses seuls établissements, leur nom, leur code, leur territoire, leur date de création dans PILIQI et lequel est le siège, le territoire du siège gardé daté sur la société, et ses suspensions, jamais un document ; elle écrit la facture dans le contexte de cette société (décision de Claude, option recommandée).
- **Ligne 95**, réécrite. La page publique montre la carte.
  > - La page publique des abonnements ne lit que les prix publics du forfait, des fonctions, du plafond et des options, en vigueur et à venir, jamais un forfait propre à une société ni aucune donnée d'une société (décision de Claude, option recommandée).
- **Ligne 97**, réécrite. Renvoi au fichier de la carte.
  > - Le forfait, les fonctions et leurs liens, le plafond, les options, les établissements, les comptes et les factures comptés, les alertes, l'ajout et le retrait d'une fonction, ce que cache un retrait, la place des fichiers déposés, les prix gardés et le paiement à l'année : voir « Abonnements · forfait et fonctions » (abonnements-formules.md), chaque règle se lisant dans un seul des deux fichiers (un fichier de règles reste sous 40 000 caractères, `CLAUDE.md`).

### .claude/feuille-de-route.md

- **Ligne 26**. Étape 11 : la fonction « Paiement par lien ».
  - « dans la formule Complète seule (`abonnements-formules.md`) » devient « avec la fonction « Paiement par lien » (`abonnements-formules.md`) »
- **Ligne 27**. Étape 12 : la carte ; le cabinet attend sa page dédiée (W28).
  - « plans, limites, fonctionnalités par plan, » devient « forfait, fonctions et leur plafond, options (établissements, comptes, factures en plus), »
  - « un cabinet d'expertise comptable comme les clients qu'il invite ; » devient « un cabinet d'expertise comptable selon sa page dédiée ; »
  - « hors la formule de la société et la garde de ses fonctions, » devient « hors les fonctions de la société et leur garde, »

### achats-et-stock.md

- **Ligne 113**. Consigne de l'éditeur : le stock et ses commandes, quantités proposées comprises, sont dans le forfait.
  - « ; dans les formules qui l'ont (voir « Abonnements · formules »), « Proposer depuis le stock bas » propose, » devient « ; « Proposer depuis le stock bas », dans le forfait (voir « Abonnements · forfait et fonctions »), propose, »

### activites-et-limites.md

- **Ligne 36**. Les devis sont dans le forfait ; leur envoi en ligne est la fonction « Devis en ligne ».
  - « devis (dans la Simple, émis par « Émettre » seulement ; « Envoyer par e-mail » et le lien du devis dans l'Essentielle et au-dessus) » devient « devis (émis par « Émettre » dans le forfait ; « Envoyer par e-mail » et le lien du devis avec « Devis en ligne ») »
- **Ligne 42**, réécrite. Chaque chose suit sa fonction.
  > - charges avec la fonction « Charges » ; paiement d'une facture par un lien avec Stripe avec la fonction « Paiement par lien » (voir « Abonnements · forfait et fonctions »).

### administration-de-l-editeur.md

- **Ligne 30**. La formule propre devient un forfait propre.
  - « écriture, changement et retrait d'une formule propre à une société (voir « Abonnements · formules ») » devient « écriture, changement et retrait d'un forfait propre à une société (voir « Abonnements · forfait et fonctions ») »
- **Ligne 32**, réécrite. Forfait propre (question Q10) ; la ligne du dépôt dit déjà « au plus 480 » aux deux endroits (lot W28, commit 0e2d87f8), la proposition aussi.
  > - Un forfait propre à une société (voir « Abonnements · forfait et fonctions ») porte l'identifiant de cette société ; la page publique, l'écran « Changer vos fonctions et vos options » d'une autre société et la facturation des autres sociétés ne le lisent jamais, par un filtre explicite et testé ; il ne se lit que dans l'espace de sa société et dans la fiche de l'éditeur (décision de Claude, option recommandée). Il part du forfait et des fonctions de la société, qu'il garde, et fixe, datés, son prix mensuel HT, son plafond, ses factures comprises par mois, le prix de la facture au-delà et ceux des options ; une fonction s'y ajoute ou s'en retire à son prix public, sous le plafond du devis (décision de Claude, option recommandée) ; il prend effet à la date que dit le devis accepté, sans l'annonce de trois mois d'un changement de prix ; une hausse de ses prix sans nouveau devis accepté, et son retrait par l'éditeur, suivent « Changement de prix » (voir « Abonnements ») ; retiré, la société garde ses fonctions, au forfait public et aux prix du jour, avec ses options et au plus 480 factures en plus ; la fiche de l'éditeur le montre sans ses prix, qui se lisent dans le geste à deux qui l'a écrit et dans « Factures de PILIQI » ; la page « Abonnement » de sa société le montre avec ses prix, et « Changer vos fonctions et vos options » le montre en tête, son nombre de factures et son paiement, chaque mois ou à l'année, que dit le devis, ne changeant que par un nouveau devis, demandé par « Demander un devis » avec le même sujet ; le quitter pour le forfait public, dans « Changer vos fonctions et vos options », est un retrait, qui prend effet le 1er du mois suivant, ou à la fin de l'année payée, la société y choisissant son nombre de factures, au plus 480 en plus (décision de Claude, option recommandée).
- **Ligne 52**. « Forfait » ne nomme plus que la base de 13 €.
  - « et compte dans le forfait ; » devient « et compte dans les comptes de l'abonnement ; »
- **Ligne 58**. Renvoi au titre nouveau .
  - « et « Abonnements · formules », « Établissements du forfait » » devient « et « Abonnements · forfait et fonctions », « Établissements du forfait » »
- **Ligne 69**. Les statistiques de l'éditeur comptent les fonctions prises, jamais par société (consigne de la tâche : espace de l'éditeur).
  - « et les sociétés, cabinets, établissements (par territoire et par activité) et comptes sur l'index de leur état » devient « et les sociétés, cabinets, établissements (par territoire et par activité), comptes et fonctions prises sur l'index de leur état ou de leurs périodes »
- **Ligne 97**. La fiche montre les fonctions au lieu de la formule.
  - « la fiche montre sa formule, son paiement (chaque mois ou à l'année, jusqu'au …), ses établissements, ses comptes et son nombre de factures choisis, » devient « la fiche montre son forfait, ses fonctions prises avec leurs dates, son forfait propre s'il en a un, son paiement (chaque mois ou à l'année, jusqu'au …), ses établissements, ses comptes et son nombre de factures choisis, »

### cabinets.md

- **Ligne 15**. Le comptable n'existe qu'avec « Votre comptable » ; ce qu'il fait suit les autres fonctions (décision de l'éditeur).
  - « - Dans la Complète du client (voir `abonnements-formules.md`), l'expert-comptable de la société » devient « - Avec la fonction « Votre comptable » du client (voir `abonnements-formules.md`), l'expert-comptable de la société »
  - « comptabilité de la société et FEC compris (`comptabilite.md`) » devient « la comptabilité de la société et le FEC quand le client a « Comptabilité », ses charges quand il a « Charges » et sa TVA quand il a « TVA en temps réel » (`comptabilite.md`) »
- **Ligne 16**. Liens entre les fonctions de la page de l'éditeur (version 8) ; la CA3 télétransmise par le cabinet lié suit la case « TVA en temps réel » (question Q16).
  - « la « Tenue par mon cabinet », l'équipe » devient « la « Tenue par mon cabinet », quand le client a « Comptabilité », l'équipe »
  - « et la télétransmission de la CA3 au titre du mandat d'un signataire vérifié ; » devient « et la télétransmission de la CA3 au titre du mandat d'un signataire vérifié, quand le client a « TVA en temps réel » et « Charges » ; »
  - « l'expert-comptable déclaré note les CA3 qu'il dépose hors de PILIQI » devient « l'expert-comptable déclaré note, quand le client a « TVA en temps réel », les CA3 qu'il dépose hors de PILIQI »
- **Ligne 35**. Le lien naît à l'ajout de « Votre comptable » ; renvoi à l'ancre nouvelle ; l'activité d'un cabinet sans établissement ouvert attend sa page dédiée (W28).
  - « prise de la Complète par une société dont l'invitation est « En attente » » devient « ajout de « Votre comptable » par une société dont l'invitation est « En attente » »
  - « (voir « Abonnements · formules », « Un cabinet d'expertise comptable choisit ») » devient « (voir « Abonnements · forfait et fonctions », « Un cabinet d'expertise comptable a son abonnement à part ») »
- **Ligne 46**. « En attente » sans « Votre comptable ».
  - « une société qui n'a pas pris la Complète » devient « une société qui n'a pas pris « Votre comptable » »
- **Ligne 48**. La page de l'invitation choisit les fonctions (question Q13).
  - « ne choisit que son mot de passe et sa formule, » devient « ne choisit que son mot de passe, ses fonctions, « Votre comptable » cochée d'office, ses options et son paiement, »
- **Ligne 52**. La prise de la Complète devient l'ajout de « Votre comptable », avec les mêmes gardes et les mêmes tests de concurrence.
  - « la personne choisit aussi sa formule, la Complète proposée d'office, puis voit » devient « la personne choisit aussi ses fonctions, « Votre comptable » cochée d'office, ses options et son paiement, puis voit »
  - « Avec la Complète, le lien naît dans la même transaction. Avec une autre formule, la société est validée sans lien » devient « Avec « Votre comptable », le lien naît dans la même transaction. Sans elle, la société est validée sans lien »
  - « dans la transaction où la société prend la Complète, » devient « dans la transaction où la société ajoute « Votre comptable », »
  - « « [Cabinet] attend votre lien : le lien avec un cabinet est dans la Complète. », rangée « En attente », avec « Changer votre formule et vos options » » devient « « [Cabinet] attend votre lien : il demande « Votre comptable ». », rangée « En attente », avec « Ajouter « Votre comptable » » »
  - « La fenêtre où la société prend la Complète envoie » devient « La fenêtre où la société ajoute « Votre comptable » envoie »
  - « rien ne s'écrit, ni formule ni lien » devient « rien ne s'écrit, ni fonction ni lien »
  - « Complète et retrait, Complète et refus, deux prises de la Complète, Complète et tâche de chaque heure ont leur test » devient « ajout et retrait, ajout et refus, deux ajouts de « Votre comptable », ajout et tâche de chaque heure ont leur test »
  - « la Complète se prend sans lien et l'invitation prend fin » devient « « Votre comptable » s'ajoute sans lien et l'invitation prend fin »
  - « si vous prenez la Complète maintenant, elle prend fin, sans lien. » devient « si vous ajoutez « Votre comptable » maintenant, elle prend fin, sans lien. »
- **Ligne 54**. Même geste, pour la fonction « Votre comptable » ; l'ancre « Une demande de rattachement reçue » reste.
  - « par une société hors de la Complète » devient « par une société sans « Votre comptable » »
  - « « Passer à la Complète et accepter », un seul geste, avec les gardes d'un changement de formule (voir `abonnements-formules.md`) » devient « « Ajouter « Votre comptable » et accepter », un seul geste, avec les gardes de l'ajout d'une fonction (voir `abonnements-formules.md`) »
- **Ligne 55**. Désigner un cabinet demande « Votre comptable » ; message commun des fonctions.
  - « dans la Complète et non résiliée » devient « qui a « Votre comptable » et n'est pas résiliée »
  - « hors de la Complète, la page dit « Le lien avec un cabinet est dans la Complète. », avec « Passer à la Complète » » devient « sans elle, la page dit « « Votre comptable » n'est pas dans votre abonnement. », le propriétaire y voyant « Ajouter cette fonction » »
- **Ligne 74**. Déclarer un expert-comptable demande « Votre comptable ».
  - « dans une société validée, dans la Complète, qui n'est ni un cabinet » devient « dans une société validée qui a « Votre comptable » et n'est ni un cabinet »
  - « une société suspendue dans la Complète le peut encore » devient « une société suspendue qui a « Votre comptable » le peut encore »
- **Ligne 92**. Sans « Comptabilité », il n'y a que les écritures générées ; sans « Charges » ou « TVA en temps réel », ni charges ni CA3.
  - « a fait dans l'espace de la société : » devient « a fait dans l'espace de la société, ce que les fonctions de la société y ont fait naître : »
- **Ligne 97**, réécrite. L'abonnement du cabinet attend sa page dédiée (W28) ; le côté du client suit la carte.
  > - L'abonnement d'un cabinet suit sa page dédiée (voir « Abonnements · forfait et fonctions », « Un cabinet d'expertise comptable a son abonnement à part ») ; chaque client, invité ou venu par la déclaration de son expert-comptable, paie le sien ; le lien et la déclaration ne valent qu'avec « Votre comptable » du client, et un client qui la retire voit le lien finir le jour où le retrait prend effet (décision de l'éditeur, précisée par Claude, option recommandée).
- **Ligne 99**. Abonnement du cabinet, page dédiée (W28) : seuls les mots des quatre formules s'effacent, « selon son abonnement » renvoyant à cette page sans rien en décider, comme la ligne 101 le dit déjà des notes de frais ; la ligne attend W28.
  - « et aucun choix de formule ou d'option ne montre » devient « et aucun choix de son abonnement ne montre »
- **Ligne 100**. Abonnement du cabinet, page dédiée (W28) : seuls les mots des quatre formules s'effacent, « selon son abonnement » renvoyant à cette page sans rien en décider, comme la ligne 101 le dit déjà des notes de frais ; la ligne attend W28.
  - « prélèvement et, dans la Complète, paiement en ligne ; » devient « prélèvement et, selon son abonnement, paiement en ligne ; »
- **Ligne 101**. Abonnement du cabinet, page dédiée (W28) : seuls les mots des quatre formules s'effacent, « selon son abonnement » renvoyant à cette page sans rien en décider, comme la ligne 101 le dit déjà des notes de frais ; la ligne attend W28.
  - « paiement en ligne dans la Complète, » devient « paiement en ligne selon son abonnement, »

### catalogue.md

- **Ligne 83**. Consigne de l'éditeur : la remise de fidélité passe dans le forfait ; lois-a-relire.md l. 50 cite cette phrase et change avec elle.
  - « - Remise de fidélité : dans les formules qui l'ont (voir « Abonnements · formules »), l'établissement fixe » devient « - Remise de fidélité : dans le forfait (voir « Abonnements · forfait et fonctions »), l'établissement fixe »

### charges-et-tva.md

- **Ligne 12**. La page « Charges » suit sa fonction ; le cabinet attend sa page dédiée (W28).
  - « dans toute société de l'Étendue ou de la Complète (voir « Abonnements · formules »), cabinet d'expertise comptable compris, une page « Charges » » devient « dans toute société qui a la fonction « Charges » (voir « Abonnements · forfait et fonctions »), un cabinet d'expertise comptable suivant sa page dédiée, une page « Charges » »
- **Ligne 94**, réécrite. Les charges suivent leur fonction ; la validation par le comptable demande « Votre comptable » (décision de l'éditeur).
  > - Les charges, leur tableau, leurs exports, les notes de frais, les indemnités kilométriques et « Importer en charge » sont dans la fonction « Charges » (voir « Abonnements · forfait et fonctions ») ; le propriétaire valide tant qu'aucun comptable ne valide les charges de la société (ci-dessus, « Le propriétaire ne valide que quand ») ; avec « Votre comptable », un cabinet lié ou un expert-comptable déclaré qui a « Charges : voir, ajouter, saisir et valider » valide seul, sauf un cabinet lié qui n'est pas actif ou sans signataire valable, qui ne compte pas comme comptable qui valide (décision de Claude, option recommandée).

### comptabilite-cloture-banque-et-tresorerie.md

- **Ligne 34**. La page de l'éditeur ne range pas la banque : elle va avec « Trésorerie » ou « Comptabilité » (question Q7) ; l'ancre « Banque » reste.
  - « - Banque (décision de Claude, option recommandée) : » devient « - Banque, avec « Trésorerie » ou « Comptabilité », le lettrage, le compte d'attente et l'affectation en écritures avec « Comptabilité » seule (décision de Claude, option recommandée) : »
- **Ligne 49**. La page suit « Trésorerie » ; la TVA estimée demande « TVA en temps réel » (décision de l'éditeur).
  - « - La page « Trésorerie », pour qui voit les finances » devient « - La page « Trésorerie », avec cette fonction, pour qui voit les finances »
  - « la TVA estimée par `TvaDeLaPeriode` et les échéances » devient « la TVA estimée par `TvaDeLaPeriode`, avec « TVA en temps réel », et les échéances »
- **Ligne 50**. Les semaines à venir suivent « Trésorerie », les charges à venir « Charges ».
  - « dans les formules qui l'ont (voir « Abonnements · formules ») » devient « avec la fonction « Trésorerie » (voir « Abonnements · forfait et fonctions ») »
  - « les charges validées dont la date de paiement » devient « avec « Charges », les charges validées dont la date de paiement »
- **Ligne 54**. Sans « TVA en temps réel », aucune échéance de TVA dans la « Trésorerie ».
  - « - Trésorerie et CA3 (décision de Claude, option recommandée) : l'échéance » devient « - Trésorerie et CA3 (décision de Claude, option recommandée) : avec « TVA en temps réel », l'échéance »

### comptabilite.md

- **Ligne 12**. La comptabilité générale suit sa fonction ; grisée au régime micro (abonnements-formules.md, « Ce qui ne sert pas à une société »).
  - « - Dans la Complète (voir « Abonnements · formules »), PILIQI tient » devient « - Avec la fonction « Comptabilité » (voir « Abonnements · forfait et fonctions »), PILIQI tient »
- **Ligne 13**. Nouvelle ancre « Tenue sans la fonction » (citée par regime-micro-et-reel.md l. 29) ; export par le comptable lié (question Q8).
  - « - Dans les autres formules, chaque exercice est « Tenue hors de PILIQI » » devient « - Tenue sans la fonction : sans « Comptabilité », chaque exercice est « Tenue hors de PILIQI » »
  - « la TVA en temps réel, la CA3 notée, les charges et la « Trésorerie » de l'Étendue marchent sans elle » devient « « TVA en temps réel », la CA3 notée, « Charges » et « Trésorerie » marchent sans elle, chacune avec sa fonction »
  - « Hors de la Complète, l'export se télécharge par le propriétaire seul, avec la double authentification, » devient « Sans « Comptabilité », l'export se télécharge par le propriétaire et, avec « Votre comptable », par le cabinet lié ou l'expert-comptable déclaré, avec la double authentification, »
- **Ligne 14**. Le FEC, nom légal, demande « Comptabilité » ; le comptable n'existe qu'avec « Votre comptable ».
  - « - Le FEC de la société se produit et se télécharge » devient « - Avec « Comptabilité », le FEC de la société se produit et se télécharge »
- **Ligne 15**. Nouvelle ancre « Tenue de chaque exercice » (citée par regime-micro-et-reel.md l. 28).
  - « - Dans la Complète, le propriétaire choisit, depuis l'espace de sa société, la tenue de chaque exercice » devient « - Tenue de chaque exercice : avec « Comptabilité », le propriétaire choisit, depuis l'espace de sa société, la tenue de chaque exercice »
- **Ligne 17**. La tenue par le cabinet demande « Comptabilité » (ligne 15), et donc « Charges », ajoutée d'elle-même, et « Votre comptable ».
  - « - « Tenue par mon cabinet », seulement quand le lien ouvre » devient « - « Tenue par mon cabinet », seulement avec « Votre comptable » et quand le lien ouvre »
- **Ligne 18**. Plus de formule.
  - « dans la Complète comme dans les autres formules, personne » devient « avec comme sans « Comptabilité », personne »

### comptes-et-equipe.md

- **Ligne 101**. Gestes réservés au propriétaire, nommés pour la carte.
  - « changer la formule, les options, le nombre de factures ou le paiement (chaque mois ou à l'année), annuler une baisse à venir » devient « changer les fonctions, les options, le nombre de factures ou le paiement (chaque mois ou à l'année), annuler un retrait à venir »

### connexion-et-securite.md

- **Ligne 44**. Double authentification pour les gestes de la carte.
  - « changer la formule, les options, le nombre de factures ou le paiement (chaque mois ou à l'année), annuler une baisse à venir » devient « changer les fonctions, les options, le nombre de factures ou le paiement (chaque mois ou à l'année), annuler un retrait à venir »

### declaration-de-tva.md

- **Ligne 23**. Le comptable ne voit la TVA qu'avec « TVA en temps réel » chez la société (décision de Claude, option recommandée ; question Q16).
  - « voit la TVA de la société quand son lien ou sa déclaration » devient « voit la TVA de la société, quand elle a « TVA en temps réel » et que son lien ou sa déclaration »
- **Ligne 52**. La CA3 notée d'une société « Entreprise » suit « TVA en temps réel » ; un cabinet note la CA3 de sa propre TVA comme aujourd'hui, sans fonction : son abonnement attend sa page dédiée (W28), rien n'en est décidé ici.
  - « une société sans cabinet lié, un cabinet d'expertise comptable pour sa propre TVA compris, note » devient « une société sans cabinet lié qui a « TVA en temps réel », ainsi qu'un cabinet d'expertise comptable pour sa propre TVA, note »

### demandes-repetees.md

- **Ligne 32**. Chaque ajout ou retrait de fonction porte son jeton et son avant et après.
  - « changer la formule, les options, le nombre de factures ou le paiement (chaque mois ou à l'année) et annuler une baisse à venir, ces derniers avec l'avant et l'après, » devient « changer les fonctions, les options, le nombre de factures ou le paiement (chaque mois ou à l'année) et annuler un retrait à venir, ces derniers avec l'avant et l'après, chaque fonction ajoutée ou retirée avec son propre jeton, »

### demonstration.md

- **Nouvelle ligne à la fin**. La démonstration montre la carte (consigne de la tâche : démonstration).
  > - La démonstration montre la carte : une société au forfait seul, une société avec des fonctions dont le forfait et les fonctions dépassent 79 € HT, sa facture de PILIQI avec la ligne du plafond, une fonction absente avec son message et « Ajouter cette fonction », et la page publique des abonnements (voir « Abonnements · forfait et fonctions ») (décision de Claude, option recommandée).

### devis.md

- **Ligne 73**, réécrite. Les devis sont dans le forfait, leur envoi en ligne est « Devis en ligne ».
  > - Sans « Devis en ligne », un devis s'émet par « Émettre » seulement (remis en main propre, imprimé ou envoyé hors de PILIQI) et l'établissement note l'accord ou le refus ; « Envoyer par e-mail », le lien du devis, la réponse du client en ligne et le contrat de location accepté par le même lien viennent avec « Devis en ligne » (voir « Abonnements · forfait et fonctions ») ; un devis déjà envoyé par son lien reste acceptable jusqu'à sa date quand la société retire la fonction (décision de l'éditeur, précisée par Claude, option recommandée).

### emails-audit-fichiers.md

- **Ligne 49**. Journal d'audit des gestes de la carte.
  - « formule, options, nombre de factures ou paiement changés, avec l'avant et l'après, baisse à venir annulée » devient « fonctions, options, nombre de factures ou paiement changés, avec l'avant et l'après, retrait à venir annulé »
- **Nouvelle ligne à la fin**. Décision de l'éditeur : 1 Go compris, « Stockage » pour une place sans limite ; ce qui compte et la place pleine sont des options a de Claude (questions Q2 et Q3) ; les fichiers qui ne comptent pas sont nommés un à un ; 1 Go se compte comme les 10 Mo d'un fichier (1 024 × 1 024 × 1 024 octets), comme le recommande l'étude du stockage (sa question Q5).
  > - Place des fichiers déposés (1 Go et place comparée à chaque dépôt : décision de l'éditeur ; le reste : décision de Claude, option recommandée) : comptent dans la place d'une société « Entreprise » les seuls fichiers que ses comptes déposent comme pièce d'un achat, d'un avoir fournisseur, d'une charge ou d'une note de frais, document joint ou document d'une fiche de fournisseur, ou pièce jointe d'un échange avec son comptable, chacun pour sa taille reçue, jamais sa copie nettoyée ni son PDF ; ne comptent jamais les documents faits par PILIQI, les factures électroniques reçues, jamais bloquées, les pièces du livre de police, les pièces de la vérification de la société, les pièces d'un chantier, l'attestation d'assurance, le logo, le fichier d'un import, les pièces d'une fiche de stock, la carte grise ni ce que dépose le comptable, ni aucun fichier que l'on télécharge depuis PILIQI (fichier d'une période, export, PDF) ; sans « Stockage », la place est de 1 Go (1 073 741 824 octets) pour toute la société ; à 80 %, l'« À faire » de l'espace de la société et un e-mail le disent au propriétaire, avec « Ajouter « Stockage » », et à l'administrateur qui a accès à tous les établissements, sans bouton ; un dépôt qui la dépasserait est refusé par le serveur, sans rien écrire : « Votre place de 1 Go est pleine : ajoutez « Stockage » pour déposer ce fichier. », le propriétaire y voyant « Ajouter cette fonction » ; l'achat se valide alors sans sa pièce, marqué « pièce du fournisseur manquante » (voir « Achats et stock »), et la charge reste à valider jusqu'à sa pièce (voir « Charges et TVA ») ; rien ne s'efface jamais pour faire de la place ; la place utilisée est une ligne par société dans `place_documents` (`BelongsToSociete`), mise à jour dans la transaction de chaque dépôt compté et de chaque effacement qui retire un fichier compté, avec comme sans « Stockage » : dans la transaction de chaque dépôt compté, sous le verrou de cette ligne, elle plus la taille du fichier se compare à la place comprise (`tarifs_abonnement`), puis le fichier s'enregistre et elle monte, avec son test du groupe `concurrence` ; elle ne baisse que dans la transaction d'un effacement de la liste fermée qui retire un fichier compté (voir « Conservation et effacements »), et le contrôle de chaque nuit la refait depuis les fichiers comptés, sous le même verrou (voir « Vitesse et tables de totaux ») ; un cabinet d'expertise comptable suit sa page dédiée.

### facture-electronique.md

- **Ligne 43**. L'import en charge suit « Charges ».
  - « ; dans la Simple et l'Essentielle, elle se range, se lit et se télécharge, sans import » devient « ; sans « Charges », elle se range, se lit et se télécharge, sans import »
- **Ligne 124**, réécrite. L'import en charge suit « Charges » ; l'ancre « une facture reçue de frais se range » reste (ligne 43).
  > - « Importer en charge » vient avec la fonction « Charges » (voir « Abonnements · forfait et fonctions ») ; sans elle, une facture reçue de frais se range, se lit et se télécharge, sans import.

### guichet-unique-oss.md

- **Ligne 90**, réécrite. Nouvelle ancre « Guichet unique dans le forfait » (citée par abonnements-formules.md l. 20).
  > - Guichet unique dans le forfait (décision de Claude, option recommandée) : l'inscription, la vente au taux du pays du client, la déclaration préparée, ses notes et son registre sont dans le forfait ; la page « Guichet unique (OSS) » se trouve depuis « Ventes à distance dans l'Union », et aussi depuis la page « TVA » avec « TVA en temps réel ».

### integrations-et-paiement-en-ligne.md

- **Ligne 34**. Le paiement par lien suit sa fonction.
  - « Hors de la Complète, le mode ne se montre pas ; dans la Complète sans compte connecté, il se montre grisé » devient « Sans « Paiement par lien », le mode ne se montre pas ; avec elle et sans compte connecté, il se montre grisé »

### isolation-cabinets.md

- **Ligne 21**. La CA3 préparée par le cabinet demande « TVA en temps réel » chez le client (et « Charges », ajoutée d'elle-même) (question Q16).
  - « - pour préparer la CA3 d'un client lié, » devient « - pour préparer la CA3 d'un client lié qui a « TVA en temps réel », »

### isolation-espace-de-la-societe.md

- **Ligne 51**. La page « Trésorerie » suit sa fonction.
  - « sur la page « Trésorerie », pour les mêmes personnes, » devient « sur la page « Trésorerie », avec la fonction « Trésorerie », pour les mêmes personnes, »
- **Ligne 73**. Les semaines à venir suivent « Trésorerie », leurs charges « Charges ».
  - « l'onglet « Semaines à venir » de la « Trésorerie » ne lit, » devient « l'onglet « Semaines à venir » de la « Trésorerie », avec cette fonction, ne lit, »
  - « les charges qu'il voit dont la date de paiement » devient « les charges qu'il voit, avec « Charges », dont la date de paiement »

### isolation-et-lectures.md

- **Ligne 42**. Ce qu'une société lit d'elle-même comprend ses fonctions.
  - « - son abonnement, ses suspensions, » devient « - son abonnement, ses fonctions prises, datées, ses suspensions, »

### lois-a-relire.md

- **Ligne 50**. Citation mise à jour avec catalogue.md l. 83.
  - « « Remise de fidélité : dans les formules » » devient « « Remise de fidélité : dans le forfait » »

### nouveau-piliqi.md

- **Ligne 31**. Le lot L83 code la carte.
  - « L83 (quatre formules, options, factures comptées, paiement à l'année) » devient « L83 (forfait, fonctions et plafond, options, factures comptées, place des fichiers déposés, paiement à l'année) »
- **Ligne 37**. Le site public montre la carte.
  - « les formules d'abonnement » devient « le forfait, les fonctions et leurs prix »

### production-comptable-du-cabinet.md

- **Ligne 23**. La tenue par le cabinet suit les deux fonctions (question Q9).
  - « - « Tenue par mon cabinet » (décision de Claude, option recommandée) : » devient « - « Tenue par mon cabinet », avec « Comptabilité » et « Votre comptable » chez le client, « Comptabilité » retirée finissant la tenue le jour où le retrait prend effet (décision de Claude, option recommandée) : »

### prorata-et-credit-de-tva.md

- **Ligne 8**. Plus de formule.
  - « (formules, comptes et droits) » devient « (fonction « Charges », comptes et droits) »

### regime-micro-et-reel.md

- **Ligne 12**. Consigne de l'éditeur : « Comptabilité » grisée au régime micro, sauf un régime réel enregistré.
  - « PILIQI ne lui tient, dans chaque formule, que ses livres obligatoires » devient « PILIQI ne lui tient, dans le forfait, que ses livres obligatoires »
  - « PILIQI tient ce que la loi demande à ce régime, selon la formule ; » devient « PILIQI tient ce que la loi demande à ce régime avec « Comptabilité », grisée tant qu'aucun régime réel n'est enregistré (voir « Abonnements · forfait et fonctions », « Ce qui ne sert pas à une société ») ; »
- **Ligne 26**. La Complète devient « Comptabilité ».
  - « dès son enregistrement, dans la Complète, la tenue du premier exercice se choisit » devient « dès son enregistrement, avec « Comptabilité », la tenue du premier exercice se choisit »
  - « et hors de la Complète le message de la ligne suivante s'affiche. » devient « et sans elle le message de la ligne suivante s'affiche. »
- **Ligne 28**. La Complète devient « Comptabilité » ; renvoi à l'ancre nouvelle.
  - « - dans la Complète, la comptabilité générale de la société » devient « - avec « Comptabilité », la comptabilité générale de la société »
  - « (voir « Comptabilité de la société », « Dans la Complète, le propriétaire choisit ») » devient « (voir « Comptabilité de la société », « Tenue de chaque exercice ») »
- **Ligne 29**, réécrite. Les formules deviennent les fonctions ; renvoi à l'ancre nouvelle ; le message garde sa place et sa forme.
  > - sans « Comptabilité », chaque exercice est « Tenue hors de PILIQI » (voir « Comptabilité de la société », « Tenue sans la fonction ») ; la page de la comptabilité dit au propriétaire « Votre entreprise n'est plus au régime micro : la loi lui demande une comptabilité, que PILIQI tient avec « Comptabilité ». », avec « Ajouter cette fonction » (C. com., L. 123-12, allégé au régime réel simplifié par L. 123-25 à L. 123-27 ; à la déclaration contrôlée, CGI, art. 99) ; dès qu'un régime réel est enregistré, même pour une date à venir, un message marqué « Important », en tête de l'« À faire » de l'espace de la société, comme les alertes du régime micro, rappelle au propriétaire les fonctions : « Votre entreprise passe au régime réel : la loi lui demande une comptabilité. Dans PILIQI, « Comptabilité » la tient, et « Votre comptable » la partage avec votre comptable. Ajoutez les fonctions qui vous conviennent. », avec « Changer vos fonctions et vos options » ; il reste jusqu'à l'ajout de « Comptabilité », ou jusqu'à ce que le propriétaire choisisse « J'ai compris », ce choix gardé au journal d'audit de la société ; avec « Comptabilité », il ne s'affiche pas (message : décision de l'éditeur ; place, texte et « J'ai compris » : décision de Claude, option recommandée) ;
- **Ligne 30**. La Complète devient « Comptabilité ».
  - « ou au propriétaire hors de la Complète » devient « ou au propriétaire sans « Comptabilité » »
- **Ligne 31**. La Complète devient « Comptabilité ».
  - « hors de la Complète, « Recettes » de l'espace de la société dit » devient « sans « Comptabilité », « Recettes » de l'espace de la société dit »

### societe-et-etablissements.md

- **Ligne 54**, réécrite. Le cabinet attend sa page dédiée (W28).
  > - L'abonnement (étape 12) compte les établissements de toute société « Entreprise » ; celui d'un cabinet d'expertise comptable suit sa page dédiée (voir « Abonnements · forfait et fonctions », « Un cabinet d'expertise comptable a son abonnement à part »).

### tableau-de-bord.md

- **Ligne 59**. Renvois au titre et aux ancres nouveaux ; corrige au passage le renvoi « Les comptes de membre d'un établissement cédé », qu'aucune ligne n'a.
  - « les entrées de « Abonnements · formules » (seuils des factures : « À 80 % du nombre de factures du mois » ; renouvellement de l'année : « Passer à l'année prend effet » ; compte de plus : « Les comptes de membre d'un établissement cédé ») » devient « les entrées de « Abonnements · forfait et fonctions » (seuils des factures : « À 80 % du nombre de factures du mois » ; renouvellement de l'année : « Passer à l'année prend effet » ; compte de plus : « Un compte suspendu compte »), de « E-mails, journal d'audit, téléchargements, fichiers reçus » (place des fichiers : « Place des fichiers déposés ») »
  - « demande de rattachement hors de la Complète : « Une demande de rattachement reçue » » devient « demande de rattachement sans « Votre comptable » : « Une demande de rattachement reçue » »

### tables-de-la-base.md

- **Nouvelle ligne à la fin**. Une section à part, à la fin du fichier, et non sous « Modèles » : aucune ligne ne s'insère au milieu d'un fichier existant, et le fichier n'a pas de section des fiches, qui s'écrivent dans le fichier de chaque partie (ligne 14).
  > ## Tables de l'abonnement
- **Nouvelle ligne à la fin**. Décision de l'éditeur : chaque case de l'abonnement est dans une table de la base, pour que le logiciel se conduise selon l'abonnement pris ; `tarifs_abonnement` et `tarifs_fonctions` sont du niveau Site (decision-editeur.md l. 43 et 44) : une table du niveau Éditeur ne se lit que dans l'espace de l'éditeur, et la page publique comme chaque société lisent ces prix.
  > - Abonnement (chaque case dans une table : décision de l'éditeur ; le reste : décision de Claude, option recommandée) : le forfait et ce qu'il comprend, le plafond, la remise à l'année, chaque fonction, chaque option et la place comprise sont des lignes de tables, jamais des valeurs écrites dans le code : `tarifs_abonnement` et `tarifs_fonctions`, tables du site (ci-dessus, « Niveaux »), datées, figées et sans suppression, où seul l'éditeur ajoute un prix daté et que PILIQI lit seulement ; `tarifs_propres`, le forfait propre d'une société, `reglages_abonnement` et `fonctions_societe`, tables de la société (`BelongsToSociete`), et la place utilisée, une ligne par société dans `place_documents` (`BelongsToSociete`), mise à jour dans la transaction de chaque dépôt compté et de chaque effacement qui retire un fichier compté, chacune avec ses clés composées, ses unicités, sa sécurité au niveau des lignes et ses tests, les tables datées avec leur refus des chevauchements ; leurs fiches s'écrivent au lot du plan qui les crée (voir « Abonnements · forfait et fonctions », « Fonctions prises et garde commune »).

### vitesse-et-tables-de-totaux.md

- **Ligne 18**. La place utilisée est une table de totaux de la société (décision de l'éditeur : place comparée à chaque dépôt) ; le fichier garde son nom et l'ancre « Le compte s'écrit dans la transaction » reste.
  - « `lignes_a_lettrer`, table de la société, ou du cabinet pour un dossier (ci-dessous, « `lignes_a_lettrer` (table de la société »), » devient « `lignes_a_lettrer`, table de la société, ou du cabinet pour un dossier (ci-dessous, « `lignes_a_lettrer` (table de la société »), la place des fichiers déposés, table de la société (voir « E-mails, journal d'audit, téléchargements, fichiers reçus », « Place des fichiers déposés »), »
- **Ligne 61**. La place des fichiers déposés est la seule exception.
  - « aucune table de totaux, et aucune liste ni aucun compteur ne lit un fichier ; » devient « aucune table de totaux, hors la place des fichiers déposés, tenue à chaque dépôt (voir « E-mails, journal d'audit, téléchargements, fichiers reçus », « Place des fichiers déposés »), et aucune liste ni aucun compteur ne lit un fichier ; »
- **Ligne 91**. La page « Abonnement » lit les fonctions en vigueur par un index.
  - « et la formule en vigueur, une ligne ; » devient « et le forfait et les fonctions prises en vigueur, sur l'index (societe_id, debut) de leurs périodes, quelques lignes ; »

### CLAUDE.md

- **Ligne 67**. Le sommaire suit la carte.
  - « | Abonnements : formule de la société, » devient « | Abonnements : forfait et fonctions de la société, »
- **Ligne 68**, réécrite. Le sommaire suit la carte ; le fichier garde son nom.
  > | Abonnements, suite : le forfait et les neuf fonctions, leurs liens et leur plafond, cabinet à part, menus et contrôle des fonctions, options (établissements, comptes, factures en plus), factures comptées et alertes, place des fichiers déposés, ajout et retrait d'une fonction et leurs gardes, ce que cache un retrait, prix gardés, paiement à l'année, conditions générales | `abonnements-formules.md` |
- **Ligne 72**. Le sommaire suit la carte.
  - « tenue selon la formule, » devient « tenue selon la fonction « Comptabilité », »

## Lignes du relevé gardées telles quelles

| Fichier | Ligne | Raison |
|---|---|---|
| abonnements-formules.md | 36 | Ne parle pas de formule ; l'ancre « Établissements du forfait » reste citée (administration-de-l-editeur.md l. 58). |
| abonnements-formules.md | 40 | Ne parle pas de formule ; l'ancre « Le compte s'écrit dans la transaction » reste citée (vitesse-et-tables-de-totaux.md l. 18). |
| abonnements-formules.md | 49 | Ne parle pas de formule ; l'ancre « Passer à l'année prend effet » reste citée (tableau-de-bord.md l. 59). |
| abonnements-formules.md | 51 | Le plus grand nombre de caisses ouvertes n'a plus d'objet : la caisse reste dans le forfait (décision de l'éditeur, commit e1a783f2) ; qu'une fonction retirée à l'année reste payée jusqu'à la fin de l'année payée est dit à la ligne 42 (retrait à l'année, à la fin de l'année payée) et à la ligne 52 (rien n'est remboursé). |
| abonnements.md | 23 | Vaut pour la carte comme pour les formules : un abonnement par société. |
| abonnements.md | 26 | Titre de la liste « Jour compté », ancre citée (abonnements-formules.md) ; rien ne change. |
| abonnements.md | 36 | Le propriétaire seul : vaut pour la carte ; les gestes sur les fonctions sont à la ligne 64. |
| abonnements.md | 37 | Qui voit la page : rien ne change avec la carte. |
| abonnements.md | 39 | L'« À faire » de l'abonnement : rien ne change. |
| abonnements.md | 92 | Ne parle pas de formule ; la lecture des liens d'un cabinet attend sa page dédiée (W28). |
| cabinet-hors-des-etablissements.md | 40 | « Tenue dans PILIQI » n'existe qu'avec « Comptabilité » (comptabilite.md l. 15) et le lien qu'avec « Votre comptable » : rien à ajouter ici. |
| cabinet-hors-des-etablissements.md | 44 | Mêmes raisons ; l'export comptable de l'étape 5 reste au comptable lié sans « Comptabilité » (comptabilite.md l. 13, question Q8). |
| cabinets.md | 93 | Ne vaut que là où « Tenue dans PILIQI » existe, c'est-à-dire avec « Comptabilité » (comptabilite.md l. 15) ; la « Tenue par mon cabinet » demande « Votre comptable » (comptabilite.md l. 17). |
| cabinets.md | 102 | Abonnement du cabinet, page dédiée (W28) : la ligne ne cite aucune formule et reste telle quelle ; ce que montre le choix de l'abonnement d'un cabinet attend W28. |
| charges-et-tva.md | 17 | La page n'existe qu'avec « Charges » et un comptable qu'avec « Votre comptable » (abonnements-formules.md l. 28 et 32) : la règle tient telle quelle. |
| charges-et-tva.md | 19 | Mêmes raisons qu'à la ligne 17. |
| comptabilite.md | 16 | « Par défaut » se lit sous la ligne 15, qui pose déjà la condition « avec « Comptabilité » ». |
| comptabilite.md | 19 | Le comptable n'existe qu'avec « Votre comptable » et « Tenue dans PILIQI » qu'avec « Comptabilité » : la règle tient telle quelle. |
| comptabilite.md | 20 | Mêmes raisons qu'à la ligne 19. |
| comptabilite.md | 21 | Mêmes raisons qu'à la ligne 19. |
| declaration-de-tva.md | 24 | La page « TVA » n'existe qu'avec « TVA en temps réel », qui ajoute « Charges », et un cabinet lié qu'avec « Votre comptable » : la règle tient telle quelle. |
| declaration-de-tva.md | 27 | Mêmes raisons qu'à la ligne 24 ; la préparation par le cabinet suit abonnements-formules.md, « Liens entre les fonctions ». |
| ecrans.md | 100 | Menu de l'espace du cabinet : attend la page dédiée de l'abonnement du cabinet (W28) ; ne parle pas de formule. |
| isolation-espace-de-la-societe.md | 54 | Les écritures générées s'écrivent avec comme sans « Comptabilité » ; ce qui s'en lit suit comptabilite.md : la règle d'isolation tient telle quelle. |
| isolation-et-lectures.md | 79 | Renvoie à abonnements.md, dont la ligne 91 nomme désormais la lecture des fonctions. |
| lois-a-relire.md | 183 | Le fichier garde son nom et la ligne citée garde son début (« Les conditions générales, acceptées avant ») ; les lois relues valent pour la carte. |
| production-comptable-du-cabinet.md | 16 | « Tenue dans PILIQI » et « Tenue par mon cabinet » n'existent qu'avec « Comptabilité » (comptabilite.md l. 15 et 17) : la règle tient telle quelle. |
| production-comptable-du-cabinet.md | 38 | Les comptes annuels de la société n'existent qu'avec « Comptabilité » : la règle tient telle quelle. |
| tableau-de-bord.md | 91 | « À faire » de l'abonnement d'un cabinet : attend sa page dédiée (W28) ; ne parle pas de formule. |
| abonnements.md | 27 | Le relevé n'y voyait que la caisse au comptoir en option (étude W27) ; l'éditeur a retiré cette option (la caisse reste dans le forfait, commit e1a783f2) : la ligne reste telle quelle. |
| achats-et-stock.md | 20 | Le relevé n'y voyait que la caisse au comptoir en option (étude W27) ; l'éditeur a retiré cette option (la caisse reste dans le forfait, commit e1a783f2) : la ligne reste telle quelle. |
| activites-et-limites.md | 37 | Le relevé n'y voyait que la caisse au comptoir en option (étude W27) ; l'éditeur a retiré cette option (la caisse reste dans le forfait, commit e1a783f2) : la ligne reste telle quelle. |
| administration-de-l-editeur.md | 46 | Le relevé n'y voyait que la caisse au comptoir en option (étude W27) ; l'éditeur a retiré cette option (la caisse reste dans le forfait, commit e1a783f2) : la ligne reste telle quelle. |
| cabinets.md | 24 | Le relevé n'y voyait que la caisse au comptoir en option (étude W27) ; l'éditeur a retiré cette option (la caisse reste dans le forfait, commit e1a783f2) : la ligne reste telle quelle. |
| cabinets.md | 25 | Le relevé n'y voyait que la caisse au comptoir en option (étude W27) ; l'éditeur a retiré cette option (la caisse reste dans le forfait, commit e1a783f2) : la ligne reste telle quelle. |
| caisse-et-clotures.md | 16 | Le relevé n'y voyait que la caisse au comptoir en option (étude W27) ; l'éditeur a retiré cette option (la caisse reste dans le forfait, commit e1a783f2) : la ligne reste telle quelle. |
| caisse-et-clotures.md | 17 | Le relevé n'y voyait que la caisse au comptoir en option (étude W27) ; l'éditeur a retiré cette option (la caisse reste dans le forfait, commit e1a783f2) : la ligne reste telle quelle. |
| caisse-et-clotures.md | 18 | Le relevé n'y voyait que la caisse au comptoir en option (étude W27) ; l'éditeur a retiré cette option (la caisse reste dans le forfait, commit e1a783f2) : la ligne reste telle quelle. |
| caisse-et-clotures.md | 24 | Le relevé n'y voyait que la caisse au comptoir en option (étude W27) ; l'éditeur a retiré cette option (la caisse reste dans le forfait, commit e1a783f2) : la ligne reste telle quelle. |
| caisse-et-clotures.md | 38 | Le relevé n'y voyait que la caisse au comptoir en option (étude W27) ; l'éditeur a retiré cette option (la caisse reste dans le forfait, commit e1a783f2) : la ligne reste telle quelle. |
| caisse-et-clotures.md | 84 | Le relevé n'y voyait que la caisse au comptoir en option (étude W27) ; l'éditeur a retiré cette option (la caisse reste dans le forfait, commit e1a783f2) : la ligne reste telle quelle. |
| caisse-et-clotures.md | 85 | Le relevé n'y voyait que la caisse au comptoir en option (étude W27) ; l'éditeur a retiré cette option (la caisse reste dans le forfait, commit e1a783f2) : la ligne reste telle quelle. |
| caisse-et-clotures.md | 108 | Le relevé n'y voyait que la caisse au comptoir en option (étude W27) ; l'éditeur a retiré cette option (la caisse reste dans le forfait, commit e1a783f2) : la ligne reste telle quelle. |
| caisse-et-clotures.md | 115 | Le relevé n'y voyait que la caisse au comptoir en option (étude W27) ; l'éditeur a retiré cette option (la caisse reste dans le forfait, commit e1a783f2) : la ligne reste telle quelle. |
| caisse-et-clotures.md | 119 | Le relevé n'y voyait que la caisse au comptoir en option (étude W27) ; l'éditeur a retiré cette option (la caisse reste dans le forfait, commit e1a783f2) : la ligne reste telle quelle. |
| comptes-et-equipe.md | 33 | Le relevé n'y voyait que la caisse au comptoir en option (étude W27) ; l'éditeur a retiré cette option (la caisse reste dans le forfait, commit e1a783f2) : la ligne reste telle quelle. |
| comptes-et-equipe.md | 93 | Le relevé n'y voyait que la caisse au comptoir en option (étude W27) ; l'éditeur a retiré cette option (la caisse reste dans le forfait, commit e1a783f2) : la ligne reste telle quelle. |
| demandes-repetees.md | 14 | Le relevé n'y voyait que la caisse au comptoir en option (étude W27) ; l'éditeur a retiré cette option (la caisse reste dans le forfait, commit e1a783f2) : la ligne reste telle quelle. |
| documents-de-vente.md | 30 | Le relevé n'y voyait que la caisse au comptoir en option (étude W27) ; l'éditeur a retiré cette option (la caisse reste dans le forfait, commit e1a783f2) : la ligne reste telle quelle. |
| documents-de-vente.md | 45 | Le relevé n'y voyait que la caisse au comptoir en option (étude W27) ; l'éditeur a retiré cette option (la caisse reste dans le forfait, commit e1a783f2) : la ligne reste telle quelle. |
| documents-de-vente.md | 103 | Le relevé n'y voyait que la caisse au comptoir en option (étude W27) ; l'éditeur a retiré cette option (la caisse reste dans le forfait, commit e1a783f2) : la ligne reste telle quelle. |
| ecrans.md | 101 | Le relevé n'y voyait que la caisse au comptoir en option (étude W27) ; l'éditeur a retiré cette option (la caisse reste dans le forfait, commit e1a783f2) : la ligne reste telle quelle. |
| emails-audit-fichiers.md | 38 | Le relevé n'y voyait que la caisse au comptoir en option (étude W27) ; l'éditeur a retiré cette option (la caisse reste dans le forfait, commit e1a783f2) : la ligne reste telle quelle. |
| hebergement-chantiers-location.md | 55 | Le relevé n'y voyait que la caisse au comptoir en option (étude W27) ; l'éditeur a retiré cette option (la caisse reste dans le forfait, commit e1a783f2) : la ligne reste telle quelle. |
| hebergement-chantiers-location.md | 57 | Le relevé n'y voyait que la caisse au comptoir en option (étude W27) ; l'éditeur a retiré cette option (la caisse reste dans le forfait, commit e1a783f2) : la ligne reste telle quelle. |
| inscription-et-verification.md | 51 | Le relevé n'y voyait que la caisse au comptoir en option (étude W27) ; l'éditeur a retiré cette option (la caisse reste dans le forfait, commit e1a783f2) : la ligne reste telle quelle. |
| inscription-et-verification.md | 71 | Le relevé n'y voyait que la caisse au comptoir en option (étude W27) ; l'éditeur a retiré cette option (la caisse reste dans le forfait, commit e1a783f2) : la ligne reste telle quelle. |
| inscription-et-verification.md | 72 | Le relevé n'y voyait que la caisse au comptoir en option (étude W27) ; l'éditeur a retiré cette option (la caisse reste dans le forfait, commit e1a783f2) : la ligne reste telle quelle. |
| livre-de-police-et-occasion.md | 86 | Le relevé n'y voyait que la caisse au comptoir en option (étude W27) ; l'éditeur a retiré cette option (la caisse reste dans le forfait, commit e1a783f2) : la ligne reste telle quelle. |
| paiements-et-avoirs.md | 17 | Le relevé n'y voyait que la caisse au comptoir en option (étude W27) ; l'éditeur a retiré cette option (la caisse reste dans le forfait, commit e1a783f2) : la ligne reste telle quelle. |
| paiements-et-avoirs.md | 29 | Le relevé n'y voyait que la caisse au comptoir en option (étude W27) ; l'éditeur a retiré cette option (la caisse reste dans le forfait, commit e1a783f2) : la ligne reste telle quelle. |
| paiements-et-avoirs.md | 63 | Le relevé n'y voyait que la caisse au comptoir en option (étude W27) ; l'éditeur a retiré cette option (la caisse reste dans le forfait, commit e1a783f2) : la ligne reste telle quelle. |
| paiements-et-avoirs.md | 66 | Le relevé n'y voyait que la caisse au comptoir en option (étude W27) ; l'éditeur a retiré cette option (la caisse reste dans le forfait, commit e1a783f2) : la ligne reste telle quelle. |
| paiements-et-avoirs.md | 69 | Le relevé n'y voyait que la caisse au comptoir en option (étude W27) ; l'éditeur a retiré cette option (la caisse reste dans le forfait, commit e1a783f2) : la ligne reste telle quelle. |
| paiements-et-avoirs.md | 83 | Le relevé n'y voyait que la caisse au comptoir en option (étude W27) ; l'éditeur a retiré cette option (la caisse reste dans le forfait, commit e1a783f2) : la ligne reste telle quelle. |
| societe-et-etablissements.md | 21 | Le relevé n'y voyait que la caisse au comptoir en option (étude W27) ; l'éditeur a retiré cette option (la caisse reste dans le forfait, commit e1a783f2) : la ligne reste telle quelle. |
| societe-et-etablissements.md | 96 | Le relevé n'y voyait que la caisse au comptoir en option (étude W27) ; l'éditeur a retiré cette option (la caisse reste dans le forfait, commit e1a783f2) : la ligne reste telle quelle. |
| tableau-de-bord.md | 26 | Le relevé n'y voyait que la caisse au comptoir en option (étude W27) ; l'éditeur a retiré cette option (la caisse reste dans le forfait, commit e1a783f2) : la ligne reste telle quelle. |
| tableau-de-bord.md | 27 | Le relevé n'y voyait que la caisse au comptoir en option (étude W27) ; l'éditeur a retiré cette option (la caisse reste dans le forfait, commit e1a783f2) : la ligne reste telle quelle. |

## Lignes qui attendent la page dédiée de l'abonnement du cabinet (étude W28)

`W28-abonnement/proposition.md` est une proposition à l'éditeur (questions QCAB1 à QCAB10 de `W28-abonnement/questions.md`), sans réponse : rien n'en est repris ici. Ces lignes disent seulement que l'abonnement d'un cabinet suit sa page dédiée, ou restent telles quelles, et se reprendront avec les réponses de l'éditeur. La proposition W28 parle encore de « Stock et fidélité », qui n'existe plus : pour un cabinet, la question devient « Stockage » et la place de 1 Go.

- abonnements-formules.md l. 27 (cabinet à part), l. 37 et 38 (comptes d'un cabinet retirés), « Fonctions prises » (aucune période dans un cabinet)
- abonnements.md l. 20, 28, 32 et 38 (renvoi à la page dédiée), l. 51 (ligne « Espace du cabinet » retirée), l. 92 (lecture des liens d'un cabinet, gardée)
- cabinets.md l. 35 (cabinet actif sans établissement ouvert), l. 97, et l. 99 à 102 (abonnement du cabinet, page dédiée : les l. 99 à 101 perdent seulement les mots des formules, « selon son abonnement » ; la l. 102 reste telle quelle)
- comptabilite.md l. 15, partie cabinet (tenue de l'exercice d'un cabinet d'expertise comptable, écrite par le lot W28, gardée telle quelle)
- charges-et-tva.md l. 12 et declaration-de-tva.md l. 52, partie cabinet (charges et TVA propres d'un cabinet : la CA3 notée de sa propre TVA reste comme aujourd'hui, sans fonction)
- ecrans.md l. 100 et tableau-de-bord.md l. 91 (menu et « À faire » de l'abonnement d'un cabinet, gardées)
- societe-et-etablissements.md l. 54 ; emails-audit-fichiers.md, « Place des fichiers déposés » (place d'un cabinet)
- .claude/feuille-de-route.md l. 27 (étape 12)

## À rapprocher avant d'appliquer

- Place des fichiers déposés : l'étude du stockage (`etude-w20/travail/stockage/propositions-finales-apres-carte.json`) s'applique après ce fichier et prend pour « ancien » des lignes que la carte écrit. La critique a changé quatre de ces lignes (abonnements-formules.md l. 24 et l. 55, emails-audit-fichiers.md l. 124, tables-de-la-base.md l. 225, qui devient la l. 226 après le titre « Tables de l'abonnement ») : ses objets pour ces lignes se refont avant de l'appliquer (liste exacte dans `verification.txt`). La place y porte déjà le même nom de table, `place_documents`, et le même octet par Go (1 073 741 824).
- Tables de l'abonnement : les noms `tarifs_abonnement`, `tarifs_fonctions`, `fonctions_societe` et `reglages_abonnement` sont ceux de la décision de l'éditeur et de `releve-plan-et-tables.md` (§ 3.2), sans `periodes_caisse` ni prix de la caisse (décision de l'éditeur : la caisse reste dans le forfait) ; leurs fiches s'écrivent au lot du plan, avec `tarifs_abonnement.place_comprise_octets` (1 073 741 824), `tarifs_propres` (forfait propre, T-07) et `place_documents` (place utilisée, une ligne par société).

- Abonnements-formules.md l. 42, 51 et 52 (baisse, année payée, remboursement) : la carte les réécrit avec les fonctions (l. 51 gardée), sans rien de la caisse.

## Défauts trouvés en passant

- administration-de-l-editeur.md l. 32 disait « au plus 490 en plus » contre « au plus 480 » dans la même ligne : le lot W28 l'a corrigé dans le dépôt (commit 0e2d87f8) ; la proposition garde 480.
- tableau-de-bord.md l. 59 renvoyait à « Les comptes de membre d'un établissement cédé », qu'aucune ligne n'a : renvoi à « Un compte suspendu compte ».
- 8 renvois cassés existaient avant les propositions et restent tels quels (hors du sujet) :
  - abonnements.md : « Paiements et avoirs, demandes répétées », « E-mails, journal d'audit, téléchargements, fichiers reçus »
  - administration-de-l-editeur.md : « Données personnelles », « Paiements et avoirs, demandes répétées »
  - catalogue.md : « Documents de vente », « Devis signé hors de l'établissement »
  - hebergement-chantiers-location.md : « Société et établissements », « Limites connues »
  - paiements-et-avoirs.md : « Documents de vente », « Devis signé hors de l'établissement »
  - prix-et-tva.md : « Société et établissements », « Limites connues »
  - societe-et-etablissements.md : « Documents de vente », « Devis à un particulier »
  - territoires-et-ventes-hors-de-france.md : « Société et établissements », « Limites connues »
- Le plan (`cahier/5`, lignes 2879 à 2906) et la maquette disent 30 à 490 et 510 factures : la règle dit 30 à 480 et 500 ; à corriger avec le plan et les écrans.

## Lignes du cahier du relevé

Les renvois « QR » sont les questions du relevé des règles (`releve-regles.md`) ; chacun dit où sa question est maintenant : une question de `questions.md`, une décision de l'éditeur, ou le vocabulaire de la règle.

Le cahier n'est pas une règle : aucune de ses lignes ne change par ce fichier. Chacune garde la proposition notée dans `releve-regles.json` (colonne « changement »), à reporter au lot du plan et du cahier, avec ces raisons :

- `cahier/5-plan-de-construction.md` : se refait avec `releve-plan-et-tables.md` (D-01 à D-14, F-01 à F-10, T-01) ; L83 devient la carte ; les renvois par numéro de section de `abonnements-formules.md` restent justes pour les lignes 13 à 53, gardées à leur place, les sections nouvelles prenant les numéros qui suivent.
- `cahier/2-base-de-donnees/*` : les fiches de tables se refont avec le plan (`formules_abonnement` remplacée par les prix datés et les périodes des fonctions, lignes de facture du forfait, des fonctions et du plafond, place des fichiers par société).
- `cahier/9-site-public/*` : la page publique des abonnements se redessine d'après `consignes-ecrans.md` (lot de la page publique) ; les idées qui parlent des formules se lisent pour la carte.
- Partout où le relevé parle de la caisse au comptoir en option (étude W27) : sans objet, la caisse reste dans le forfait (décision de l'éditeur) ; la ligne du cahier le dit.
- Partout où le relevé dit « Stock et fidélité » : cette fonction n'existe plus ; la remise de fidélité, les commandes et les quantités proposées sont dans le forfait, sans fonction ni test de refus ; « Stockage » ne touche que la place des fichiers déposés.

| Fichier du cahier | Ligne | Proposition du relevé |
|---|---|---|
| 2-base-de-donnees/formules_abonnement.md | 1 | Table à redessiner pour la carte : référentiel daté du forfait, des fonctions et des options (nom à trancher au lot, L90) au lieu d'une formule à prix par établissement. |
| 2-base-de-donnees/formules_abonnement.md | 8 | Prix par société : forfait, chaque fonction, chaque option (établissement, compte, facture, au-delà), plafond, datés ; Q24.1 close. |
| 2-base-de-donnees/formules_abonnement.md | 14 | Lectures inchangées : forfait, fonctions et options (jamais un forfait propre à une autre société). |
| 2-base-de-donnees/formules_abonnement.md | 17 | Rôle : versions datées du forfait, des fonctions et des options avec leurs prix. |
| 2-base-de-donnees/formules_abonnement.md | 23 | Code : forfait ou code de fonction ou d'option (neuf fonctions), commun à ses versions. |
| 2-base-de-donnees/formules_abonnement.md | 25 | Type de société : sert au cabinet à part (W28) et à ne jamais proposer au cabinet « Votre comptable ». (« Stock et fidélité » n'existe plus : dans le forfait, sans fonction) |
| 2-base-de-donnees/formules_abonnement.md | 26 | Prix : de la société pour le forfait et les fonctions, par unité pour les options ; ajouter comptes et factures compris, établissement compris, plafond (79 € HT). |
| 2-base-de-donnees/formules_abonnement.md | 27 | Limites à écrire : 1 établissement, 1 compte, 20 factures, plafond de 79 €. |
| 2-base-de-donnees/formules_abonnement.md | 28 | Fonctions = l'énumération fermée des neuf fonctions (et le forfait), lue aussi par la garde. |
| 2-base-de-donnees/formules_abonnement.md | 39 | Contraintes à étendre aux options et au plafond (prix positifs). |
| 2-base-de-donnees/formules_abonnement.md | 40 | Toutes les contraintes, déclencheurs et index nommés `formules_abonnement_*` (lignes 40 à 49) : à renommer et adapter avec la table des prix de la carte. |
| 2-base-de-donnees/formules_abonnement.md | 50 | Figée : la version d'un forfait, d'une fonction ou d'une option. |
| 2-base-de-donnees/formules_abonnement.md | 51 | Pas de chevauchement par code (forfait, fonction, option), annonce trois mois avant une hausse. |
| 2-base-de-donnees/formules_abonnement.md | 52 | Accord donné (carte, 22/12) : lignes écrites par une migration de données, sans semis. |
| 2-base-de-donnees/formules_abonnement.md | 54 | La page publique lit une ligne par code (forfait, fonction, option). |
| 2-base-de-donnees/0-controle-verifier-isolation.md | 265 | Suit le nom et les requêtes de la table redessinée ; ajouter la table datée des fonctions de la société (portée SOCIETE). |
| 2-base-de-donnees/0-index.md | 11 | Index : la table des prix porte forfait, fonctions, options ; accord sur la formule (Q24.1) acquis par la carte. |
| 2-base-de-donnees/0-index.md | 356 | Ligne d'index à réécrire : forfait, fonctions et options datés. |
| 2-base-de-donnees/abonnements.md | 8 | « Sur les fonctions et leurs prix » (donnés) ; restent Q24.4 (close) et Q24.5. |
| 2-base-de-donnees/abonnements.md | 17 | Rôle : l'abonnement et ses fonctions datées (table des choix de la société) au lieu d'une formule. |
| 2-base-de-donnees/abonnements.md | 24 | Supprimer `formule_code` : les fonctions, options, factures et paiement choisis se gardent datés dans une table de la société (`formules_societe` du plan, à renommer). |
| 2-base-de-donnees/abonnements.md | 56 | Déclencheur à remplacer (voir ligne 63). |
| 2-base-de-donnees/abonnements.md | 63 | Déclencheur à remplacer : un code de fonction ou d'option inconnu ou interdit au type de société (« Votre comptable » pour un cabinet) refusé. |
| 2-base-de-donnees/etablissements.md | 42 | Sans objet : la caisse reste dans le forfait, sans option ni prix à part (décision de l'éditeur, commit e1a783f2) ; le relevé y voyait la caisse au comptoir en option. |
| 2-base-de-donnees/lignes_facture_editeur.md | 8 | Lignes de la carte : forfait, une par fonction, plafond (montant négatif) (décision de Claude, option recommandée) (QR3 : questions.md, Q6), établissements, comptes, factures, au-delà. |
| 2-base-de-donnees/lignes_facture_editeur.md | 25 | Valeurs d'`objet` à ajouter : forfait, fonction, plafond, compte, facture, facture_au_dela. |
| 2-base-de-donnees/lignes_facture_editeur.md | 26 | `etablissement_id` nul aussi pour les lignes forfait, fonction, plafond, compte, facture et au-delà ; renseigné pour l'établissement. |
| 2-base-de-donnees/lignes_facture_editeur.md | 29 | Référence la version du forfait, de la fonction ou de l'option appliquée. |
| 2-base-de-donnees/lignes_facture_editeur.md | 49 | Clé à renommer avec la table des prix. |
| 2-base-de-donnees/lignes_facture_editeur.md | 51 | Contrainte à refaire : elle refuse tout nouveau type de ligne ; ajouter les objets de la carte et dire pour chacun si l'établissement est nul. |
| 2-base-de-donnees/partie-01-socle.md | 31 | Ajouter les lignes forfait, fonctions, plafond et options ; « Espace du cabinet » : attend W28. |
| 2-base-de-donnees/partie-16-referentiels-du-site.md | 16 | « Le forfait, les fonctions et les options de l'abonnement, datés ». |
| 5-plan-de-construction.md | 333 | « D'après la carte (22/12) : forfait, fonctions, options ». |
| 5-plan-de-construction.md | 343 | Les fonctions datées de la société (table à renommer). |
| 5-plan-de-construction.md | 655 | Titre : « L90 · Fonctions de la société et leur garde ». |
| 5-plan-de-construction.md | 657 | L90 : référentiel du forfait, des neuf fonctions et des options ; fonctions datées de la société ; garde par fonction. |
| 5-plan-de-construction.md | 657 | « Filtrés par les fonctions prises ». |
| 5-plan-de-construction.md | 660 | Entrée : règles réécrites pour la carte. |
| 5-plan-de-construction.md | 661 | Décrire la table des fonctions, options et factures datées ; `formule_code` disparaît. |
| 5-plan-de-construction.md | 663 | Page de refus « [Fonction] n'est pas dans votre abonnement. » + « Ajouter cette fonction » (QR6 : questions.md, Q18) ; « fonction de la formule proposée » (N24.10, N24.11) supprimée. |
| 5-plan-de-construction.md | 665 | Colonnes et migration de la carte : forfait 13 €, neuf fonctions, plafond 79 €, options ; « 500 factures ou plus » devient « plus de 500 ». |
| 5-plan-de-construction.md | 666 | Énumération `FonctionDeFormule` : les neuf fonctions de la carte, chaque lot branche la sienne (renommer au lot). |
| 5-plan-de-construction.md | 667 | D'office : aucune fonction, « Chaque mois », 20 factures ; société invitée : « Votre comptable » (QR5 : questions.md, Q13). |
| 5-plan-de-construction.md | 668 | Lecture des fonctions en vigueur (société, jour), une requête ; refus avec le message de la carte. |
| 5-plan-de-construction.md | 669 | Menus filtrés par les fonctions. |
| 5-plan-de-construction.md | 670 | Supprimer `FormuleProposee` : total en direct, « Charges » ajoutée d'elle-même, lignes grisées avec leur raison, qui ne se cochent pas. |
| 5-plan-de-construction.md | 671 | « Avec « Votre comptable » seulement » ; cabinet : abonnement à part (W28). |
| 5-plan-de-construction.md | 672 | Titre de section à reprendre ; refaire le relevé des lots. |
| 5-plan-de-construction.md | 673 | Calculs à remplacer : ex. forfait + TVA (8) + Charges (8) = 29 € ; toutes les fonctions = 102 €, plafonné à 79 €. |
| 5-plan-de-construction.md | 675 | Test : chaque fonction permise quand elle est prise, refusée sinon (pas d'emboîtement) ; « Charges » avec TVA ou Comptabilité. |
| 5-plan-de-construction.md | 676 | Test : fonction ajoutée le jour même, retirée le 1er du mois suivant. |
| 5-plan-de-construction.md | 677 | Test de la table redessinée. |
| 5-plan-de-construction.md | 678 | Isolation des fonctions d'une société. |
| 5-plan-de-construction.md | 679 | Concurrence : un ajout ou retrait de fonction en même temps. |
| 5-plan-de-construction.md | 680 | Navigateur : menus par combinaison de fonctions (cas utiles, pas toutes les 2^9). |
| 5-plan-de-construction.md | 681 | « Forfait propre » ; table des fonctions de la société avec BelongsToSociete. |
| 5-plan-de-construction.md | 682 | « Les fonctions de la société et leur garde ». |
| 5-plan-de-construction.md | 723 | Premières étapes et invitation : choix des fonctions ; écrans à redessiner. |
| 5-plan-de-construction.md | 723 | « Choisit ses fonctions, « Votre comptable » pré-coché » (QR5 : questions.md, Q13). |
| 5-plan-de-construction.md | 1296 | Sans objet : la caisse reste dans le forfait, sans option ni prix à part (décision de l'éditeur, commit e1a783f2) ; le relevé y voyait la caisse au comptoir en option. |
| 5-plan-de-construction.md | 1364 | Dépendance : « L90 (fonction « Stock et fidélité ») ». (« Stock et fidélité » n'existe plus : dans le forfait, sans fonction) |
| 5-plan-de-construction.md | 1370 | Remise : avec « Stock et fidélité ». (« Stock et fidélité » n'existe plus : dans le forfait, sans fonction) |
| 5-plan-de-construction.md | 1371 | Renvoi aux sections de `abonnements-formules.md` : numéros (et nom du fichier) à refaire après réécriture de la règle. |
| 5-plan-de-construction.md | 1373 | Test : sans « Stock et fidélité », refusée. (« Stock et fidélité » n'existe plus : dans le forfait, sans fonction) |
| 5-plan-de-construction.md | 1494 | Renvoi de section à renuméroter après réécriture. |
| 5-plan-de-construction.md | 1503 | Avec « Stock et fidélité ». (« Stock et fidélité » n'existe plus : dans le forfait, sans fonction) |
| 5-plan-de-construction.md | 1504 | Dépendance : « L90 (fonction « Stock et fidélité ») ». (« Stock et fidélité » n'existe plus : dans le forfait, sans fonction) |
| 5-plan-de-construction.md | 1512 | Avec « Stock et fidélité ». (« Stock et fidélité » n'existe plus : dans le forfait, sans fonction) |
| 5-plan-de-construction.md | 1513 | Renvoi aux sections de `abonnements-formules.md` : numéros (et nom du fichier) à refaire après réécriture de la règle. |
| 5-plan-de-construction.md | 1515 | Test : sans « Stock et fidélité ». (« Stock et fidélité » n'existe plus : dans le forfait, sans fonction) |
| 5-plan-de-construction.md | 1772 | Dépendance : « L90 (fonction « Charges ») ». |
| 5-plan-de-construction.md | 1777 | Renvoi aux sections de `abonnements-formules.md` : numéros (et nom du fichier) à refaire après réécriture de la règle. |
| 5-plan-de-construction.md | 1779 | Indemnités kilométriques : test sans « Charges ». |
| 5-plan-de-construction.md | 2190 | « Sans « Votre comptable » » : invitation « En attente » ; texte « le lien demande « Votre comptable » » (QR6 : questions.md, Q18). |
| 5-plan-de-construction.md | 2190 | Écrans W14 (N13.5, N24.14) à redessiner avec « Votre comptable ». |
| 5-plan-de-construction.md | 2194 | Citation de la page d'invitation : « choisit aussi ses fonctions » ; « Votre comptable » pré-coché (QR5 : questions.md, Q13). |
| 5-plan-de-construction.md | 2209 | « Sans « Votre comptable » » ; « avec la Complète » : « avec « Votre comptable » ». |
| 5-plan-de-construction.md | 2214 | Écrans W14 « sans-la-complete » : renommer « sans Votre comptable » et redessiner. |
| 5-plan-de-construction.md | 2219 | « Avec « Votre comptable » » ; « fin par une baisse de formule » : retrait de la fonction. |
| 5-plan-de-construction.md | 2350 | « Que la fonction « Comptabilité » ouvre ». |
| 5-plan-de-construction.md | 2354 | « Avec « Comptabilité » » ; « Tenue par mon cabinet » avec « Votre comptable ». |
| 5-plan-de-construction.md | 2355 | « L90 (« Comptabilité ») ». |
| 5-plan-de-construction.md | 2360 | Citations de sections de comptabilite.md à mettre à jour (« Avec « Comptabilité » »). |
| 5-plan-de-construction.md | 2362 | Test : sans « Comptabilité ». |
| 5-plan-de-construction.md | 2384 | « Avec « Comptabilité » ». |
| 5-plan-de-construction.md | 2392 | Test : sans « Comptabilité ». |
| 5-plan-de-construction.md | 2399 | « Dans le forfait ». |
| 5-plan-de-construction.md | 2403 | Message et écran N11.15 : « sans « Comptabilité » » (QR6 : questions.md, Q18). |
| 5-plan-de-construction.md | 2404 | Sans « Comptabilité ». |
| 5-plan-de-construction.md | 2407 | Retiré à l'ajout de « Comptabilité » ; « hors de la Complète » : sans « Comptabilité ». |
| 5-plan-de-construction.md | 2612 | Cabinet : abonnement à part (W28) ; chacun paie toujours le sien. |
| 5-plan-de-construction.md | 2837 | Citation à mettre à jour avec la règle. |
| 5-plan-de-construction.md | 2843 | Paiement par lien : avec la fonction « Paiement par lien ». |
| 5-plan-de-construction.md | 2844 | « L90 (« Paiement par lien ») ». |
| 5-plan-de-construction.md | 2855 | Sans « Paiement par lien » : mode absent ; avec et sans compte : grisé. |
| 5-plan-de-construction.md | 2862 | Renvoi aux sections de `abonnements-formules.md` : numéros (et nom du fichier) à refaire après réécriture de la règle. |
| 5-plan-de-construction.md | 2867 | Test : sans « Paiement par lien ». |
| 5-plan-de-construction.md | 2869 | Message de la carte : « [Fonction] n'est pas dans votre abonnement. » (QR6 : questions.md, Q18). |
| 5-plan-de-construction.md | 2877 | Titre : « la carte : forfait, neuf fonctions, plafond, factures comptées, paiement à l'année » ; aussi lignes 4931 et l'index 4906. |
| 5-plan-de-construction.md | 2879 | Forfait 13 € + fonctions (au plus 79 € avec lui), 1 établissement, 1 compte, 20 factures ; établissement 20 €, compte 5 €, facture 0,20 €, au-delà 0,30 €, hors plafond. |
| 5-plan-de-construction.md | 2879 | « De 30 à 480 », devis au-delà de 500 (règle à jour ; le plan dit 490 et « à partir de 500 ») ; acomptes non comptés (QR1 : tranchée par l'éditeur). |
| 5-plan-de-construction.md | 2879 | Ajout et retrait de fonctions, ce que cache un retrait ; « La formule en vigueur et la garde : L90 » devient les fonctions. |
| 5-plan-de-construction.md | 2881 | Q24.1 : close par la carte (22/12) ; tables de la partie 24 complétées : fonctions, plafond ; `formules_societe` renommée. |
| 5-plan-de-construction.md | 2881 | Table des fonctions datées de la société. |
| 5-plan-de-construction.md | 2883 | Écrans N24.1, N24.6, N24.10, N24.11, N24.14, page publique à redessiner pour la carte. |
| 5-plan-de-construction.md | 2885 | Forfait du jour : 13 € + fonctions plafonnées + établissements + comptes + factures. |
| 5-plan-de-construction.md | 2886 | « Plus de 500 factures » (règle actuelle) ; « formule propre » : « forfait propre » ; « Changer votre formule » : « Changer vos fonctions ». |
| 5-plan-de-construction.md | 2887 | « Changer vos fonctions et vos options » ; retirer « Votre comptable » finit le lien ; revenir sans rien faire revivre. |
| 5-plan-de-construction.md | 2887 | Par le retrait de « Votre comptable ». |
| 5-plan-de-construction.md | 2888 | Prise de « Votre comptable » par une société dont l'invitation est « En attente » ; fenêtre et messages renommés. |
| 5-plan-de-construction.md | 2889 | Prix gardés du forfait, de chaque fonction et option (QR4 : questions.md, Q12). |
| 5-plan-de-construction.md | 2890 | Fonctions ajoutées payées jusqu'à la fin de l'année. |
| 5-plan-de-construction.md | 2891 | Lignes : forfait, fonctions, plafond (QR3 : questions.md, Q6), établissements, comptes, factures, au-delà. |
| 5-plan-de-construction.md | 2895 | Sections à renuméroter après réécriture. |
| 5-plan-de-construction.md | 2897 | Ajouter le plafond de 79 € proratisé (QR3 : questions.md, Q6). |
| 5-plan-de-construction.md | 2900 | Exemple à remplacer : forfait 13 € + TVA 8 € + Charges 8 € = 29,00 × 12 × 0,85 = 295,80 € ; plafond 79,00 × 12 × 0,85 = 805,80 €. |
| 5-plan-de-construction.md | 2903 | « Chaque fonction et chaque option ». |
| 5-plan-de-construction.md | 2905 | « Retrait de « Votre comptable » » ; « prendre la Complète » : prendre « Votre comptable ». |
| 5-plan-de-construction.md | 2906 | « Forfait propre » ; le quitter est une baisse ; « au plus 490 factures en plus » devient 480. |
| 5-plan-de-construction.md | 2910 | Concurrence : deux ajouts de fonction ; prise de « Votre comptable » et retrait ou refus. |
| 5-plan-de-construction.md | 2912 | Ajouter la lecture des fonctions par la tâche du mois (nouvelle table). |
| 5-plan-de-construction.md | 2913 | « Les fonctions de la société et leur garde sont en L90 ». |
| 5-plan-de-construction.md | 2914 | « À la prise de « Votre comptable » ». |
| 5-plan-de-construction.md | 2921 | Écran à redessiner : « forfait propre ». |
| 5-plan-de-construction.md | 2929 | « Forfait propre ». |
| 5-plan-de-construction.md | 2935 | « Forfait propre » ; quitter : revenir au forfait et aux fonctions d'avant. |
| 5-plan-de-construction.md | 2937 | Écran N25.21 à redessiner : « forfait propre ». |
| 5-plan-de-construction.md | 2961 | Campagne CT : « la carte ». |
| 5-plan-de-construction.md | 3007 | Renvoi aux sections de `abonnements-formules.md` : numéros (et nom du fichier) à refaire après réécriture de la règle. |
| 5-plan-de-construction.md | 3054 | « L83 (forfait, fonctions et options publics) ». |
| 5-plan-de-construction.md | 3057 | Page SP8 à redessiner pour la carte (forfait, fonctions à cocher, total en direct). |
| 5-plan-de-construction.md | 3058 | Page publique : forfait, fonctions et options publics. |
| 5-plan-de-construction.md | 3059 | Renvoi aux sections de `abonnements-formules.md` : numéros (et nom du fichier) à refaire après réécriture de la règle. |
| 5-plan-de-construction.md | 3060 | « Aucun forfait propre ». |
| 5-plan-de-construction.md | 3061 | Table redessinée. |
| 5-plan-de-construction.md | 3170 | Index du relevé des lots : titre de section de règle à reprendre quand la règle est réécrite (refaire la partie 4 du plan). |
| 5-plan-de-construction.md | 3174 | Index du relevé des lots : titre de section de règle à reprendre quand la règle est réécrite (refaire la partie 4 du plan). |
| 5-plan-de-construction.md | 3175 | Index du relevé des lots : titre de section de règle à reprendre quand la règle est réécrite (refaire la partie 4 du plan). |
| 5-plan-de-construction.md | 3176 | Index du relevé des lots : titre de section de règle à reprendre quand la règle est réécrite (refaire la partie 4 du plan). |
| 5-plan-de-construction.md | 3177 | Index du relevé des lots : titre de section de règle à reprendre quand la règle est réécrite (refaire la partie 4 du plan). |
| 5-plan-de-construction.md | 3178 | Index du relevé des lots : titre de section de règle à reprendre quand la règle est réécrite (refaire la partie 4 du plan). |
| 5-plan-de-construction.md | 3181 | Index du relevé des lots : titre de section de règle à reprendre quand la règle est réécrite (refaire la partie 4 du plan). |
| 5-plan-de-construction.md | 3182 | Index du relevé des lots : titre de section de règle à reprendre quand la règle est réécrite (refaire la partie 4 du plan). |
| 5-plan-de-construction.md | 3190 | Titre de section repris de la règle : « forfait » y change de sens (QR11 : vocabulaire de la règle). |
| 5-plan-de-construction.md | 3197 | Index du relevé des lots : titre de section de règle à reprendre quand la règle est réécrite (refaire la partie 4 du plan). |
| 5-plan-de-construction.md | 3198 | Index du relevé des lots : titre de section de règle à reprendre quand la règle est réécrite (refaire la partie 4 du plan). |
| 5-plan-de-construction.md | 3201 | Index du relevé des lots : titre de section de règle à reprendre quand la règle est réécrite (refaire la partie 4 du plan). |
| 5-plan-de-construction.md | 3220 | Index du relevé des lots : titre de section de règle à reprendre quand la règle est réécrite (refaire la partie 4 du plan). |
| 5-plan-de-construction.md | 3230 | Index du relevé des lots : titre de section de règle à reprendre quand la règle est réécrite (refaire la partie 4 du plan). |
| 5-plan-de-construction.md | 3273 | Index du relevé des lots : titre de section de règle à reprendre quand la règle est réécrite (refaire la partie 4 du plan). |
| 5-plan-de-construction.md | 3410 | Index du relevé des lots : titre de section de règle à reprendre quand la règle est réécrite (refaire la partie 4 du plan). |
| 5-plan-de-construction.md | 3463 | Index du relevé des lots : titre de section de règle à reprendre quand la règle est réécrite (refaire la partie 4 du plan). |
| 5-plan-de-construction.md | 3577 | Index du relevé des lots : titre de section de règle à reprendre quand la règle est réécrite (refaire la partie 4 du plan). |
| 5-plan-de-construction.md | 3579 | Index du relevé des lots : titre de section de règle à reprendre quand la règle est réécrite (refaire la partie 4 du plan). |
| 5-plan-de-construction.md | 3866 | Index du relevé des lots : titre de section de règle à reprendre quand la règle est réécrite (refaire la partie 4 du plan). |
| 5-plan-de-construction.md | 4159 | Index du relevé des lots : titre de section de règle à reprendre quand la règle est réécrite (refaire la partie 4 du plan). |
| 5-plan-de-construction.md | 4790 | Lot L90 : sections de règle à renuméroter après réécriture. |
| 5-plan-de-construction.md | 4791 | Renvoi aux sections de `abonnements-formules.md` : numéros (et nom du fichier) à refaire après réécriture de la règle. |
| 5-plan-de-construction.md | 4805 | Renvoi aux sections de `abonnements-formules.md` : numéros (et nom du fichier) à refaire après réécriture de la règle. |
| 5-plan-de-construction.md | 4811 | Renvoi aux sections de `abonnements-formules.md` : numéros (et nom du fichier) à refaire après réécriture de la règle. |
| 5-plan-de-construction.md | 4812 | Renvoi aux sections de `abonnements-formules.md` : numéros (et nom du fichier) à refaire après réécriture de la règle. |
| 5-plan-de-construction.md | 4814 | Renvoi aux sections de `abonnements-formules.md` : numéros (et nom du fichier) à refaire après réécriture de la règle. |
| 5-plan-de-construction.md | 4816 | Renvoi aux sections de `abonnements-formules.md` : numéros (et nom du fichier) à refaire après réécriture de la règle. |
| 5-plan-de-construction.md | 4817 | Renvoi aux sections de `abonnements-formules.md` : numéros (et nom du fichier) à refaire après réécriture de la règle. |
| 5-plan-de-construction.md | 4819 | Renvoi aux sections de `abonnements-formules.md` : numéros (et nom du fichier) à refaire après réécriture de la règle. |
| 5-plan-de-construction.md | 4826 | Renvoi aux sections de `abonnements-formules.md` : numéros (et nom du fichier) à refaire après réécriture de la règle. |
| 5-plan-de-construction.md | 4827 | Renvoi aux sections de `abonnements-formules.md` : numéros (et nom du fichier) à refaire après réécriture de la règle. |
| 5-plan-de-construction.md | 4828 | Renvoi aux sections de `abonnements-formules.md` : numéros (et nom du fichier) à refaire après réécriture de la règle. |
| 5-plan-de-construction.md | 4829 | Renvoi aux sections de `abonnements-formules.md` : numéros (et nom du fichier) à refaire après réécriture de la règle. |
| 5-plan-de-construction.md | 4834 | Renvoi aux sections de `abonnements-formules.md` : numéros (et nom du fichier) à refaire après réécriture de la règle. |
| 5-plan-de-construction.md | 4842 | Renvoi aux sections de `abonnements-formules.md` : numéros (et nom du fichier) à refaire après réécriture de la règle. |
| 5-plan-de-construction.md | 4844 | Renvoi aux sections de `abonnements-formules.md` : numéros (et nom du fichier) à refaire après réécriture de la règle. |
| 5-plan-de-construction.md | 4846 | Renvoi aux sections de `abonnements-formules.md` : numéros (et nom du fichier) à refaire après réécriture de la règle. |
| 5-plan-de-construction.md | 4849 | Renvoi aux sections de `abonnements-formules.md` : numéros (et nom du fichier) à refaire après réécriture de la règle. |
| 5-plan-de-construction.md | 4883 | Renvoi aux sections de `abonnements-formules.md` : numéros (et nom du fichier) à refaire après réécriture de la règle. |
| 5-plan-de-construction.md | 4884 | Lot L83 : sections à renuméroter après réécriture. |
| 5-plan-de-construction.md | 4885 | Renvoi aux sections de `abonnements-formules.md` : numéros (et nom du fichier) à refaire après réécriture de la règle. |
| 5-plan-de-construction.md | 4890 | Renvoi aux sections de `abonnements-formules.md` : numéros (et nom du fichier) à refaire après réécriture de la règle. |
| 5-plan-de-construction.md | 4893 | Renvoi aux sections de `abonnements-formules.md` : numéros (et nom du fichier) à refaire après réécriture de la règle. |
| 5-plan-de-construction.md | 4897 | Renvoi aux sections de `abonnements-formules.md` : numéros (et nom du fichier) à refaire après réécriture de la règle. |
| 5-plan-de-construction.md | 4906 | Titre du lot : « Fonctions de la société et leur garde ». |
| 5-plan-de-construction.md | 4931 | Titre du lot : la carte. |
| 5-plan-de-construction.md | 4940 | Écart 1 : « la garde des fonctions de la carte » (L90). |
| 5-plan-de-construction.md | 4960 | « Carte du 22/12 » ; L90 et L83. |
| 5-plan-de-construction.md | 4962 | Renvoi au fichier : suivre son renommage. |
| 5-plan-de-construction.md | 4977 | Références de sections à renuméroter. |
| 5-plan-de-construction.md | 5017 | Renvoi aux sections de `abonnements-formules.md` : numéros (et nom du fichier) à refaire après réécriture de la règle. |
| 5-plan-de-construction.md | 5051 | « Fonctions et garde ». |
| 5-plan-de-construction.md | 5338 | « Sans « Votre comptable » ». |
| 5-plan-de-construction.md | 5344 | « Le forfait, les fonctions et leurs prix (carte du 22/12) ». |
| 9-site-public/etude-des-sites-caisse-et-metiers.md | 616 | Périmé : le prix est celui de la carte (par société). |
| 9-site-public/etude-des-sites-caisse-et-metiers.md | 656 | Phrase à remplacer : « forfait 13 € HT par mois, plus les fonctions que vous ajoutez » ; plus « par établissement ». |
| 9-site-public/etude-des-sites-caisse-et-metiers.md | 828 | Périmé : forfait par société, fonctions, options. |
| 9-site-public/etude-des-sites-caisse-et-metiers.md | 870 | Périmé : forfait par société (carte). |
| 9-site-public/etude-des-sites-gestion.md | 592 | Document d'étude : montants décidés par la carte (13 €, fonctions, plafond 79 €). |
| 9-site-public/etude-des-sites-gestion.md | 620 | Prix par société (forfait) et non par établissement. |
| 9-site-public/etude-des-sites-gestion.md | 627 | Décidés : carte, 1 compte compris. |
| 9-site-public/idees-des-pages.json | 126 | Idée 8 : Ne pas présenter TVA et comptabilité comme comprises : « TVA en temps réel » et « Comptabilité » s'ajoutent. |
| 9-site-public/idees-des-pages.json | 359 | Idée 28 : Dire que c'est la fonction « TVA en temps réel » (en plus du forfait) ; le dire. |
| 9-site-public/idees-des-pages.json | 369 | Idée 29 : Fonction « Charges » ; le comptable ne valide qu'avec « Votre comptable » aussi. |
| 9-site-public/idees-des-pages.json | 379 | Idée 30 : CA3 : « TVA en temps réel » (« Charges » ajoutée), et « Votre comptable » pour la préparation par le cabinet. |
| 9-site-public/idees-des-pages.json | 399 | Idée 32 : Fonction « Votre comptable ». |
| 9-site-public/idees-des-pages.json | 409 | Idée 33 : « Comptabilité » (15 € HT) en plus du forfait : retirer « toute … même sans cabinet » comme comprise d'office. |
| 9-site-public/idees-des-pages.json | 419 | Idée 34 : Demande « Comptabilité » ; « par votre cabinet lié » demande aussi « Votre comptable ». |
| 9-site-public/idees-des-pages.json | 501 | Idée 40 : sans objet : la caisse reste dans le forfait, sans option ni prix à part (décision de l'éditeur, commit e1a783f2) ; le relevé y voyait la caisse au comptoir en option. |
| 9-site-public/idees-des-pages.json | 694 | Idée 56 : Page Caisse : sans objet, la caisse reste dans le forfait (décision de l'éditeur). |
| 9-site-public/idees-des-pages.json | 1353 | Idée 112 : « L'abonnement compte vos établissements » : forfait par société, fonctions, plafond de 79 €, établissements, comptes, factures. |
| 9-site-public/idees-des-pages.json | 1363 | Idée 113 : Prix à réécrire : forfait 13 € HT par société, neuf fonctions et leur prix, plafond 79 €, options ; « par établissement » est faux. |
| 9-site-public/idees-des-pages.json | 1373 | Idée 114 : Question close : la carte (13 € + fonctions, plafond 79 €) remplace « un seul prix » et « deux ou trois formules ». |
| 9-site-public/idees-des-pages.json | 1441 | Idée 117 : La plateforme agréée, le courrier, la caisse sécurisée et l'export restent compris dans le forfait. |
| 9-site-public/idees-des-pages.json | 1462 | Idée 118 : question close (au mois sans engagement, ou à l'année −15 %). |
| 9-site-public/idees-des-pages.json | 1483 | Idée 119 : Cabinets : abonnement à part (W28) ; ne rien promettre ici avant. |
| 9-site-public/idees-des-pages.json | 1819 | Idée 160 : « Charges » et « Votre comptable ». |
| 9-site-public/idees-des-pages.json | 1929 | Idée 171 : « Charges » (import d'une facture reçue et notes de frais). |
| 9-site-public/idees-des-pages.json | 1939 | Idée 172 : Fonction « Trésorerie » ; la TVA estimée demande « TVA en temps réel ». |
| 9-site-public/idees-des-pages.json | 1969 | Idée 175 : Les graphiques sont la fonction « Chiffres clés ». |
| 9-site-public/idees-des-pages.json | 2009 | Idée 179 : Comptes annuels et liasse : « Comptabilité ». |
| 9-site-public/idees-des-pages.json | 2135 | Idée 190 : Page « Avec votre comptable » : dire « Votre comptable » (15 € HT). |
| 9-site-public/idees-des-pages.json | 2145 | Idée 191 : « Votre comptable ». |
| 9-site-public/idees-des-pages.json | 2155 | Idée 192 : « Votre comptable ». |
| 9-site-public/idees-des-pages.json | 2165 | Idée 193 : « Votre comptable » ; ce qu'il voit dépend aussi des fonctions prises. |
| 9-site-public/idees-des-pages.json | 2175 | Idée 194 : « Votre comptable » ; chiffres et stock selon les fonctions. |
| 9-site-public/idees-des-pages.json | 2195 | Idée 196 : « Comptabilité » pour la tenue dans PILIQI. |
| 9-site-public/idees-des-pages.json | 2205 | Idée 197 : « Votre comptable » ; écritures et révision avec « Comptabilité ». |
| 9-site-public/idees-des-pages.json | 2215 | Idée 198 : « Charges » et « Votre comptable ». |
| 9-site-public/idees-des-pages.json | 2225 | Idée 199 : « TVA en temps réel » ; charges avec « Charges ». |
| 9-site-public/idees-des-pages.json | 2235 | Idée 200 : « TVA en temps réel » et « Votre comptable ». |
| 9-site-public/idees-des-pages.json | 2245 | Idée 201 : CA3 par le cabinet : « TVA en temps réel », « Charges » et « Votre comptable ». |
| 9-site-public/idees-des-pages.json | 2255 | Idée 202 : « Votre comptable ». |
| 9-site-public/idees-des-pages.json | 2265 | Idée 203 : « Votre comptable ». |
| 9-site-public/idees-des-pages.json | 2285 | Idée 205 : « Votre comptable » ; retirer la fonction finit aussi le lien, au mois suivant. |
| 9-site-public/idees-des-pages.json | 2346 | Idée 210 : Import en charge : « Charges » ; sans elle, la facture se lit et se télécharge. |
| 9-site-public/idees-des-pages.json | 2438 | Idée 303 : Fonction « Chiffres clés ». |
| 9-site-public/idees-des-pages.json | 2489 | Idée 307 : Bilan d'ouverture : « Comptabilité ». |
| 9-site-public/idees-des-pages.json | 2499 | Idée 400 : Idée périmée : remplacée par la carte (22/12). |
| 9-site-public/idees-des-pages.json | 2525 | Idée 401 : Idée périmée (Légère, Étendue, Complète par établissement) : forfait 13 € HT par société et fonctions à la carte. |
| 9-site-public/idees-des-pages.json | 2535 | Idée 402 : mêmes changements (acomptes, QR1 : tranchée par l'éditeur ; « forfait » au lieu de « formule »). |
| 9-site-public/idees-des-pages.json | 2545 | Idée 403 : Au-delà : 0,30 € HT la facture, sans « formule du dessus » ; rien ne s'arrête ; alerte à 80 %. |
| 9-site-public/idees-des-pages.json | 2555 | Idée 404 : Calculateur : forfait, fonctions cochées, plafond, établissements, comptes, factures, sans appel au serveur. |
| 9-site-public/idees-des-pages.json | 2565 | Idée 405 : Bloc « Dans votre forfait » de la v8 (au lieu de « Dans chaque formule ») ; comptabilité et comptes sans limite n'y sont plus ; caisse sécurisée oui. |
| 9-site-public/idees-des-pages.json | 2586 | Idée 406 : « Ajoutez ou retirez une fonction : tout de suite, ou au mois suivant ». |
| 9-site-public/idees-des-pages.json | 2596 | Idée 407 : Pendant douze mois : le prix du forfait, des fonctions et options du jour de la validation (QR4 : questions.md, Q12). |
| 9-site-public/idees-des-pages.json | 2606 | Idée 408 : Cabinets : abonnement à part (W28). |
| 9-site-public/idees-des-pages.json | 2616 | Idée 409 : « Trois prix » : le prix du forfait et des fonctions, HT d'abord. |
| 9-site-public/idees-des-pages.json | 2626 | Idée 410 : Idée périmée : « 13 € HT par mois, puis les fonctions ; sans engagement » (à l'année, 12 mois payés). |
| 9-site-public/idees-des-pages.json | 2799 | Idée 227 : Le prix en très grand : « 13 € HT par mois » (forfait) et ses fonctions ; capture de l'écran « Abonnement » à redessiner. |
| 9-site-public/idees-des-pages.json | 2900 | Idée 236 : Plus de cartes de formules en colonnes : la page de la carte (forfait, fonctions à cocher, total en direct, options). |
| 9-site-public/idees-des-pages.json | 2920 | Idée 238 : Question close : l'accueil dit le prix du forfait de la carte, jamais trois formules ; « 49 € tout compris » est faux. |
| 9-site-public/idees-des-pages.md | 87 | Ne pas présenter TVA et comptabilité comme comprises : « TVA en temps réel » et « Comptabilité » s'ajoutent. |
| 9-site-public/idees-des-pages.md | 166 | Dire que c'est la fonction « TVA en temps réel » (en plus du forfait) ; le dire. |
| 9-site-public/idees-des-pages.md | 169 | Fonction « Charges » ; le comptable ne valide qu'avec « Votre comptable » aussi. |
| 9-site-public/idees-des-pages.md | 172 | CA3 : « TVA en temps réel » (« Charges » ajoutée), et « Votre comptable » pour la préparation par le cabinet. |
| 9-site-public/idees-des-pages.md | 178 | Fonction « Votre comptable ». |
| 9-site-public/idees-des-pages.md | 181 | « Comptabilité » (15 € HT) en plus du forfait : retirer « toute … même sans cabinet » comme comprise d'office. |
| 9-site-public/idees-des-pages.md | 184 | Demande « Comptabilité » ; « par votre cabinet lié » demande aussi « Votre comptable ». |
| 9-site-public/idees-des-pages.md | 210 | Sans objet : la caisse reste dans le forfait, sans option ni prix à part (décision de l'éditeur, commit e1a783f2) ; le relevé y voyait la caisse au comptoir en option. |
| 9-site-public/idees-des-pages.md | 278 | Page Caisse : sans objet, la caisse reste dans le forfait (décision de l'éditeur). |
| 9-site-public/idees-des-pages.md | 508 | « L'abonnement compte vos établissements » : forfait par société, fonctions, plafond de 79 €, établissements, comptes, factures. |
| 9-site-public/idees-des-pages.md | 513 | Prix à réécrire : forfait 13 € HT par société, neuf fonctions et leur prix, plafond 79 €, options ; « par établissement » est faux. |
| 9-site-public/idees-des-pages.md | 517 | Question close : la carte (13 € + fonctions, plafond 79 €) remplace « un seul prix » et « deux ou trois formules ». |
| 9-site-public/idees-des-pages.md | 530 | La plateforme agréée, le courrier, la caisse sécurisée et l'export restent compris dans le forfait. |
| 9-site-public/idees-des-pages.md | 534 | Question close : au mois sans engagement, ou à l'année avec 15 % de moins (12 mois payés d'avance, non remboursés) ; les fonctions se retirent au mois suivant ou à la fin de l'année. |
| 9-site-public/idees-des-pages.md | 538 | Cabinets : abonnement à part (W28) ; ne rien promettre ici avant. |
| 9-site-public/idees-des-pages.md | 754 | « Charges » et « Votre comptable ». |
| 9-site-public/idees-des-pages.md | 794 | « Charges » (import d'une facture reçue et notes de frais). |
| 9-site-public/idees-des-pages.md | 797 | Fonction « Trésorerie » ; la TVA estimée demande « TVA en temps réel ». |
| 9-site-public/idees-des-pages.md | 809 | Les graphiques sont la fonction « Chiffres clés ». |
| 9-site-public/idees-des-pages.md | 826 | Comptes annuels et liasse : « Comptabilité ». |
| 9-site-public/idees-des-pages.md | 880 | Page « Avec votre comptable » : dire « Votre comptable » (15 € HT). |
| 9-site-public/idees-des-pages.md | 884 | « Votre comptable ». |
| 9-site-public/idees-des-pages.md | 889 | « Votre comptable ». |
| 9-site-public/idees-des-pages.md | 892 | « Votre comptable » ; ce qu'il voit dépend aussi des fonctions prises. |
| 9-site-public/idees-des-pages.md | 897 | « Votre comptable » ; chiffres et stock selon les fonctions. |
| 9-site-public/idees-des-pages.md | 905 | « Comptabilité » pour la tenue dans PILIQI. |
| 9-site-public/idees-des-pages.md | 908 | « Votre comptable » ; écritures et révision avec « Comptabilité ». |
| 9-site-public/idees-des-pages.md | 913 | « Charges » et « Votre comptable ». |
| 9-site-public/idees-des-pages.md | 918 | « TVA en temps réel » ; charges avec « Charges ». |
| 9-site-public/idees-des-pages.md | 921 | « TVA en temps réel » et « Votre comptable ». |
| 9-site-public/idees-des-pages.md | 924 | CA3 par le cabinet : « TVA en temps réel », « Charges » et « Votre comptable ». |
| 9-site-public/idees-des-pages.md | 929 | « Votre comptable ». |
| 9-site-public/idees-des-pages.md | 934 | « Votre comptable ». |
| 9-site-public/idees-des-pages.md | 942 | « Votre comptable » ; retirer la fonction finit aussi le lien, au mois suivant. |
| 9-site-public/idees-des-pages.md | 969 | Import en charge : « Charges » ; sans elle, la facture se lit et se télécharge. |
| 9-site-public/idees-des-pages.md | 1014 | Fonction « Chiffres clés ». |
| 9-site-public/idees-des-pages.md | 1044 | Bilan d'ouverture : « Comptabilité ». |
| 9-site-public/idees-des-pages.md | 1066 | Section entière (idées 400 à 410, options et sources) périmée : la carte remplace les trois formules. |
| 9-site-public/idees-des-pages.md | 1072 | Idée périmée : remplacée par la carte (22/12). |
| 9-site-public/idees-des-pages.md | 1078 | Idée périmée (Légère, Étendue, Complète par établissement) : forfait 13 € HT par société et fonctions à la carte. |
| 9-site-public/idees-des-pages.md | 1082 | Ce qui compte : conforme à la carte (tickets, avoirs, acomptes ne comptent pas) mais la règle actuelle compte les acomptes (QR1 : tranchée par l'éditeur) ; « formule » devient « forfait ». |
| 9-site-public/idees-des-pages.md | 1086 | Au-delà : 0,30 € HT la facture, sans « formule du dessus » ; rien ne s'arrête ; alerte à 80 %. |
| 9-site-public/idees-des-pages.md | 1090 | Calculateur : forfait, fonctions cochées, plafond, établissements, comptes, factures, sans appel au serveur. |
| 9-site-public/idees-des-pages.md | 1094 | Bloc « Dans votre forfait » de la v8 (au lieu de « Dans chaque formule ») ; comptabilité et comptes sans limite n'y sont plus ; caisse sécurisée oui. |
| 9-site-public/idees-des-pages.md | 1099 | « Ajoutez ou retirez une fonction : tout de suite, ou au mois suivant ». |
| 9-site-public/idees-des-pages.md | 1103 | Pendant douze mois : le prix du forfait, des fonctions et options du jour de la validation (QR4 : questions.md, Q12). |
| 9-site-public/idees-des-pages.md | 1107 | Cabinets : abonnement à part (W28). |
| 9-site-public/idees-des-pages.md | 1111 | « Trois prix » : le prix du forfait et des fonctions, HT d'abord. |
| 9-site-public/idees-des-pages.md | 1117 | Idée périmée : « 13 € HT par mois, puis les fonctions ; sans engagement » (à l'année, 12 mois payés). |
| 9-site-public/idees-des-pages.md | 1178 | Le prix en très grand : « 13 € HT par mois » (forfait) et ses fonctions ; capture de l'écran « Abonnement » à redessiner. |
| 9-site-public/idees-des-pages.md | 1182 | Question close : l'accueil dit le prix du forfait de la carte, jamais trois formules ; « 49 € tout compris » est faux. |
| 9-site-public/idees-des-pages.md | 1189 | Plus de cartes de formules en colonnes : la page de la carte (forfait, fonctions à cocher, total en direct, options). |

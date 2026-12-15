# Propositions tirées de l'étude des fonctions

Étude des logiciels comparables (décision de l'éditeur du 14/12/2026), pages lues le 14/12/2026 : voir `etude-fonctions.md`. Une proposition par fonction qui manque à PILIQI ou qu'il a moins bien, rangées de la plus utile à la moins utile. Les fonctions écartées par une règle n'ont pas de proposition.

Le rang pèse la valeur de la fonction et ce que l'option a peut faire maintenant : un service soumis à l'éditeur (QL11 à QL14) vient donc après les fonctions que PILIQI peut ajouter seul, même quand plus de logiciels lus l'ont.

Comment répondre : par numéros, par exemple « QL1 : a, QL4 : b ». Sans réponse, l'option a, recommandée, vaut. L'option a n'ajoute une fonction que si elle a une vraie valeur, respecte toutes les règles et qu'aucune décision de l'éditeur ne s'y oppose ; sinon elle dit « pas maintenant ».

### QL1 · Factures récurrentes

Six logiciels de facturation lus proposent un modèle de facture qui revient à date fixe. PILIQI n'en a pas : une société de services, de maintenance ou de location ressaisit chaque mois la même facture.

Aucune règle ne s'y oppose. Le point sensible est l'émission sans geste humain : une facture émise ne change plus jamais, et la fiche du client ou un prix peuvent avoir changé depuis le mois dernier.

Famille : Devis et factures (DF5). Valeur : Haute : six logiciels de facturation lus sur vingt-quatre l'ont ; utile à toute société qui facture chaque mois les mêmes services (DF5 : 6 oui, 0 en partie). Coût : moyen.

Règles : `prix-et-tva.md` l. 72 (« se calcule une seule fois, à son enregistrement »).

Loi : Chaque facture reste complète et prend le numéro suivant de sa série, sans trou (CGI, ann. II, art. 242 nonies A, I, 2°). Une facture périodique, qui réunit plusieurs opérations d'un même mois, est autre chose (CGI, art. 289, I, 3) ; la règle de l'abonnement de PILIQI le rappelle déjà (abonnements.md l. 39).

Isolation : Le modèle appartient à l'établissement (BelongsToEtablissement) et vise son client par une clé composée (etablissement_id, client_id). La tâche planifiée qui prépare les factures du jour filtre par établissement et relit le client et les produits avant d'écrire.

Écrans touchés : « Factures » : onglet « Modèles répétés » (liste, création, prochaine date) ; fiche du client (ses modèles) ; « À faire » (« Factures répétées à émettre »).

- **a (décision de Claude, option recommandée)** : Ajouter des « modèles répétés » qui préparent la facture en brouillon à sa date ; un membre autorisé l'émet d'un geste, seul ou par lot, chaque facture calculée une seule fois à son émission, avec la fiche et les prix du jour. Règle à écrire dans `documents-de-vente.md` : le modèle, son rythme, sa fin, le brouillon du jour, la tâche planifiée filtrée par établissement. Écrans à dessiner : onglet « Modèles répétés » des factures, ligne de la fiche du client, carte « Factures répétées à émettre » de l'« À faire ».
- **b** : Émettre et envoyer la facture d'elle-même à sa date, sans geste humain.
- **c** : Pas maintenant.

### QL2 · Variantes d'un produit (taille, couleur)

Un vêtement en cinq tailles et trois couleurs fait quinze fiches dans PILIQI. Les caisses lues regroupent ces déclinaisons sous un article.

La règle veut une référence unique par produit et un produit suivi en stock qui ne naît que d'un achat, d'un inventaire d'ouverture ou du livre de police. Une déclinaison qui reste un produit à part entière respecte les deux.

Famille : Produits et stock (PS2). Valeur : Haute pour le commerce de mode, de chaussures et de cosmétiques : cinq logiciels lus l'ont, dont trois caisses (PS2 : 5 oui, 0 en partie). Coût : moyen.

Règles : `catalogue.md` l. 69 (« Une référence produit est unique dans l'établissement ») ; `societe-et-etablissements.md` l. 111 (« nés d'une facture d'achat, d'un inventaire d'ouverture ou du livre de police »).

Loi : Aucune loi propre. Chaque déclinaison garde le taux de TVA de son article.

Isolation : L'article et ses déclinaisons sont des produits de l'établissement ; chaque déclinaison vise son article par une clé composée (etablissement_id, article_id).

Écrans touchés : Fiche produit (grille des déclinaisons) ; caisse (choix de la déclinaison après le nom) ; facture d'achat (saisie en grille) ; inventaire et étiquettes.

- **a (décision de Claude, option recommandée)** : Ajouter l'« article à déclinaisons » : chaque déclinaison reste un produit (référence, code-barres, stock, coût moyen), né comme tout produit suivi en stock ; l'article ne sert qu'à regrouper, chercher, saisir en grille et étiqueter. Règle à écrire dans `catalogue.md` et `achats-et-stock.md`. Écrans à dessiner : grille de la fiche produit, choix de la déclinaison à la caisse, saisie en grille de la facture d'achat et de l'inventaire.
- **b** : Pas maintenant : une fiche par déclinaison, nommée par sa taille et sa couleur.

### QL3 · Trésorerie des semaines à venir

La page « Trésorerie » montre le solde de la banque, les espèces, les factures à encaisser, la TVA estimée et les échéances que PILIQI connaît. Elle ne les range pas par semaine à venir.

La règle dit que la page ne montre que ce que PILIQI tient. Une vue par échéance reste dans cette règle : elle ne montre que des montants enregistrés, à leur date d'échéance, sans montant inventé.

Famille : Comptabilité (CO8). Valeur : Haute pour une petite société : quatre logiciels lus ont un prévisionnel, un cinquième en partie (CO8 : 4 oui, 1 en partie). Coût : moyen.

Règles : `comptabilite.md` l. 103 (« ne montre que ce que PILIQI tient ») ; `charges-et-tva.md` l. 34 (« la date de paiement »).

Loi : Aucune loi propre.

Isolation : Page de l'espace de la société, pour qui voit les finances ; elle ne lit que les établissements de sa portée, par une table de totaux par établissement et par jour d'échéance (developpement.md l. 37).

Écrans touchés : Page « Trésorerie » : onglet « Semaines à venir » (encaissements attendus, achats à payer, TVA de la CA3, solde de départ).

- **a (décision de Claude, option recommandée)** : Ajouter à « Trésorerie » un onglet « Semaines à venir » : treize semaines, le solde de départ tiré des relevés, les factures à encaisser à leur échéance, les achats non payés à la date d'échéance de leur facture quand elle est saisie (champ facultatif à ajouter à l'achat, faute de règle qui la garde aujourd'hui), les charges non payées à leur date de paiement saisie, telle quelle (`charges-et-tva.md` l. 34), la TVA de la CA3 à sa date ; aucun montant prévu saisi à la main. Règle à écrire dans `comptabilite.md` et `achats-et-stock.md` (date d'échéance facultative de l'achat), avec sa table de totaux par établissement et par jour d'échéance (`developpement.md`). Écran à dessiner : l'onglet, sa courbe et son tableau.
- **b** : Ajouter aussi des montants prévus saisis à la main (loyer, salaires), marqués « prévu ».
- **c** : Pas maintenant.

### QL4 · Commande au fournisseur, proposée depuis le stock bas

PILIQI garde le numéro du bon de commande sur l'achat, mais ne l'écrit pas. Il prévient du stock bas, sans proposer quoi commander.

Une commande n'est pas une facture : elle ne crée ni produit, ni stock, ni écriture, ni TVA. Le produit suivi en stock continue de naître de la facture d'achat validée.

Famille : Achats et fournisseurs (AF2, AF7). Valeur : Moyenne à haute pour les établissements qui revendent : quatre logiciels lus ont le bon de commande (dont un en partie), deux proposent les quantités (dont un en partie) (AF2 : 3 oui, 1 en partie ; AF7 : 1 oui, 1 en partie). Coût : moyen.

Règles : `achats-et-stock.md` l. 32 (« l'achat porte aussi, facultatif, le numéro du bon de commande de la société ») ; `emails-audit-fichiers.md` l. 17 (« Les alertes de stock bas ou négatif vont au propriétaire de la société »).

Loi : Un bon de commande n'est pas une facture : il ne porte ni TVA à déduire ni écriture ; seule la facture du fournisseur ouvre la déduction (CGI, art. 271, II, 1, a). Aucune loi propre.

Isolation : La commande appartient à l'établissement et vise un fournisseur de la société par une clé composée (societe_id, fournisseur_id) ; ses lignes visent des produits de l'établissement (etablissement_id, produit_id). Lit le stock et les totaux de ventes de l'établissement seul, par ses tables de totaux.

Écrans touchés : « Achats » : « Commandes » (liste, création, PDF, envoi par e-mail, état reçue en partie ou en entier) ; facture d'achat : « Reprendre une commande ». « Commandes » : bouton « Proposer depuis le stock bas » (quantités modifiables avant l'envoi).

- **a (décision de Claude, option recommandée)** : Ajouter la « Commande fournisseur » : lignes de produits de l'établissement ou lignes libres, quantités proposées depuis le stock bas et les ventes des quatre dernières semaines, PDF envoyé par e-mail, état « reçue en partie » ou « reçue » ; la facture d'achat ou la « Facture à recevoir » la reprend. Règle à écrire dans `achats-et-stock.md`. Écrans à dessiner : liste et fiche des commandes, « Proposer depuis le stock bas », « Reprendre une commande » sur la facture d'achat.
- **b** : Le bon de commande seul, sans quantités proposées.
- **c** : Pas maintenant.

### QL5 · Logo sur les documents

Le PDF de PILIQI a une seule forme, sans logo. Les logiciels de facturation lus laissent tous mettre au moins le logo.

Le logo ne remplace aucune mention. Une mise en page libre (couleurs, polices, blocs déplacés) ferait courir le risque d'une mention cachée et d'un contraste trop faible.

Famille : Devis et factures (DF6). Valeur : Moyenne, mais demandée : sept logiciels lus personnalisent leurs documents ; coût petit (DF6 : 7 oui, 0 en partie). Coût : petit.

Règles : `documents-de-vente.md` l. 61 (« En tête, l'établissement qui vend (nom, adresse, SIRET, coordonnées) »).

Loi : Toutes les mentions obligatoires restent (CGI, ann. II, art. 242 nonies A) ; le logo n'en remplace aucune.

Isolation : Le fichier appartient à l'établissement, suit les règles des fichiers reçus (contrôle, taille, format) et n'est lu que par ses documents et la page du lien de ses devis.

Écrans touchés : Réglages de l'établissement : « Logo » (dépôt, aperçu, retrait) ; aperçu du PDF.

- **a (décision de Claude, option recommandée)** : Ajouter le logo de l'établissement en tête de ses PDF, à gauche du bloc de l'établissement, rien d'autre ; le fichier suit les règles des fichiers reçus. Règle à écrire dans `documents-de-vente.md`. Écrans à dessiner : « Logo » dans les réglages de l'établissement, aperçu d'une facture.
- **b** : Logo et couleur d'accent, contrôlée pour le contraste.
- **c** : Pas maintenant.

### QL6 · Indemnités kilométriques dans les notes de frais

Les notes de frais existent, mais un trajet se calcule à la main. Le barème de l'administration change chaque année et a trois tranches de distance.

Calcul proposé, à faire confirmer par l'éditeur parce qu'il touche un montant : chaque trajet vaut la différence entre le barème appliqué au cumul de l'année après le trajet et le barème appliqué au cumul avant, chacun arrondi au centime ; la somme de l'année tombe alors juste sur le barème, sans rien recalculer.

Famille : Charges et notes de frais (CN3). Valeur : Moyenne : deux logiciels lus l'ont ; utile à toute société dont les membres roulent avec leur véhicule (CN3 : 2 oui, 0 en partie). Coût : moyen.

Règles : `comptes-et-equipe.md` l. 60 (« le vendeur dépose ses notes de frais et ne voit que les siennes ») ; `comptabilite.md` l. 47 (« `4216` (note de frais) au crédit »).

Loi : Le barème se publie chaque année, une grille par motorisation (impots.gouv.fr, « Frais de transport », lue le 14/12/2026) ; pour les automobiles, une ligne par puissance administrative et trois tranches de distance annuelle : jusqu'à 5 000 km, de 5 001 à 20 000 km, au-delà (BOFiP BOI-BAREME-000001, version du 26/03/2019 lue pour sa forme ; les montants changent chaque année). Une indemnité n'a pas de facture : aucune TVA à déduire (CGI, art. 271, II, 1, a).

Isolation : La note est dans l'établissement où elle est déposée. Le cumul des kilomètres de l'année se compte par personne et par véhicule dans la société ; il ne s'affiche qu'à la personne et à qui voit tous les établissements où elle a des notes.

Écrans touchés : « Mes notes de frais » : type « Kilomètres » (date, trajet, motif, kilomètres, véhicule) ; profil : « Mes véhicules » (puissance fiscale, motorisation) ; validation des charges.

- **a (décision de Claude, option recommandée)** : Ajouter le type « Kilomètres » aux notes de frais, avec le calcul ci-dessus, le barème en table datée par année de publication, aucune TVA déductible, et le véhicule de la personne (puissance, motorisation). Règle à écrire dans `charges-et-tva.md` et `comptabilite.md` (`4216`). Écrans à dessiner : saisie d'un trajet, « Mes véhicules » dans le profil, ligne de la note dans la validation.
- **b** : Calculer chaque trajet à la première tranche, et régulariser à la main en fin d'année.
- **c** : Pas maintenant.

### QL7 · Bon de livraison imprimé pour le client

Une marchandise livrée part souvent avec un bon que le client signe. PILIQI ne l'imprime pas.

Un vrai bon de livraison émis avant la facture ferait sortir le stock sans facture et demanderait une facture qui réunit les livraisons du mois : un gros chantier. Un bon imprimé depuis un document existant ne change rien au stock ni à la facture.

Famille : Devis et factures (DF9). Valeur : Moyenne pour le négoce et le bâtiment : deux logiciels lus l'ont ; coût petit (DF9 : 2 oui, 0 en partie). Coût : petit.

Règles : `achats-et-stock.md` l. 31 (« un bon de livraison, un procès-verbal de réception ») ; `emails-audit-fichiers.md` l. 95 (« bon de livraison signé, bon de commande annoté »).

Loi : La facture porte la date de la livraison (CGI, ann. II, art. 242 nonies A) ; une facture périodique peut réunir les livraisons d'un même mois (CGI, art. 289, I, 3).

Isolation : Il s'imprime depuis un document de l'établissement ; aucune donnée nouvelle n'est gardée.

Écrans touchés : Facture émise et devis accepté : bouton « Imprimer le bon de livraison ».

- **a (décision de Claude, option recommandée)** : Ajouter « Imprimer le bon de livraison » sur une facture émise ou un devis accepté : mêmes lignes, quantités sans prix, numéro du document d'origine, place pour la date et la signature ; aucune donnée nouvelle gardée. Règle à écrire dans `documents-de-vente.md`. Écran à dessiner : le PDF du bon.
- **b** : Un bon de livraison émis avant la facture, qui fait sortir le stock, et une facture mensuelle qui réunit les bons.
- **c** : Pas maintenant.

### QL8 · Fidélité par une remise

Les caisses lues ont presque toutes un programme de fidélité, souvent en points ou en bons. Un bon d'achat ou une carte est écarté par la règle (« PILIQI ne vend ni carte cadeau ni bon d'achat »).

Reste une forme permise : une remise. Le cumul des achats d'un client se lit déjà dans les totaux par client ; la fiche du client n'a pas à garder de points.

Famille : Clients et fidélité (CF4). Valeur : Moyenne : huit logiciels lus ont un programme de fidélité, surtout les caisses ; une société y voit un argument de choix (CF4 : 8 oui, 0 en partie). Coût : moyen.

Règles : `catalogue.md` l. 59 (« PILIQI ne vend ni carte cadeau ni bon d'achat ») ; `prix-et-tva.md` l. 65 (« Accorder une remise, fixer le prix d'un service ») ; `catalogue.md` l. 26 (« La fiche ne recueille que le nom, les adresses »).

Loi : Une remise consentie directement au client sort de la base de la TVA (CGI, art. 267, II, 1° ; BOI-TVA-BASE-10-10-30).

Isolation : Le cumul des achats se lit dans la table de totaux par client de l'établissement ; un client d'un autre établissement n'est jamais lu.

Écrans touchés : Réglages de l'établissement : « Fidélité » (seuil, remise) ; caisse et facture : « Remise de fidélité » proposée ; fiche du client : cumul et droit ouvert.

- **a (décision de Claude, option recommandée)** : Ajouter la « Remise de fidélité » : l'établissement fixe un seuil d'achats cumulés et un pourcentage ; quand un client identifié l'atteint, la caisse ou la facture propose la remise sur la vente suivante, appliquée comme toute remise ; le cumul se compte depuis la dernière vente du client qui a porté une remise de fidélité, sans aucun champ nouveau sur sa fiche ; ni points, ni bon, ni carte. Règle à écrire dans `catalogue.md` et `prix-et-tva.md` (qui règle la fidélité, et si elle vaut sans l'autorisation « accorder des remises »). Écrans à dessiner : réglage « Fidélité », ligne proposée à la caisse, cumul sur la fiche du client.
- **b** : Pas maintenant.

### QL9 · Centre d'aide public

PILIQI explique chaque champ dans l'écran. Il n'a pas de pages d'aide publiques qu'une société lit avant de s'inscrire ou quand elle cherche un geste.

Rien ne s'y oppose. Chaque page dirait un geste tel que la règle le décrit, avec l'image acceptée de son écran.

Famille : Aide et prise en main (AP6). Valeur : Moyenne : cinq logiciels lus ont un centre d'aide ; il aide à choisir et à démarrer seul (AP6 : 5 oui, 0 en partie). Coût : moyen.

Règles : `ecrans.md` l. 67 (« Une longue explication sous un champ devient une bulle « i » »).

Loi : Aucune loi propre ; les pages publiques visent le niveau AA d'accessibilité (ecrans.md l. 65).

Isolation : Pages publiques, sans aucune donnée de société.

Écrans touchés : Site public : « Aide » (sommaire par geste, recherche, une page par geste) ; lien « En savoir plus » depuis une bulle.

- **a (décision de Claude, option recommandée)** : Ajouter une rubrique « Aide » au site public : une page par geste, rangée comme le menu, avec une recherche dans le site ; chaque bulle de l'application peut y mener. Règle à écrire dans `ecrans.md`. Écrans à dessiner : sommaire de l'aide et une page type.
- **b** : Pas maintenant : les bulles et le parcours de la démonstration suffisent.

### QL10 · Joindre l'éditeur

L'idée 134 du site pose déjà la question : recommandé, une adresse e-mail et l'adresse postale, sans formulaire, avec un délai de réponse tenu. Les logiciels lus offrent souvent le téléphone ou une messagerie, parfois à toute heure.

Cette proposition complète l'idée 134 : elle ne change pas sa recommandation.

Famille : Aide et prise en main (AP5). Valeur : Moyenne : seize logiciels lus disent comment les joindre ; c'est ce qu'une société cherche avant de choisir (AP5 : 12 oui, 4 en partie). Coût : petit.

Règles : `administration-de-l-editeur.md` l. 39 (« à la demande du propriétaire (« Assistance de PILIQI », double authentification »).

Loi : Aucune loi propre.

Isolation : Une demande d'assistance ne montre aucune donnée de la société à l'éditeur, hors l'ouverture que demande le propriétaire.

Écrans touchés : Page publique « Aide et contact » ; menu du compte : « Écrire à l'éditeur ».

- **a (décision de Claude, option recommandée)** : Suivre l'option a de l'idée 134 du site, et ajouter dans le menu du compte « Écrire à l'éditeur », qui ouvre l'e-mail avec le nom de la société, sans aucune donnée de ses établissements. Règle à écrire dans `ecrans.md` (menu du compte). Écran à dessiner : l'entrée du menu.
- **b** : Ajouter une messagerie dans l'application.
- **c** : Ajouter un téléphone avec ses horaires.

### QL11 · Paiement d'une facture par un lien

La règle du lien de paiement est écrite. Le prestataire de paiement est un service extérieur soumis à l'éditeur ; tant qu'il n'est pas accepté, aucun écran ne l'annonce.

Famille : Paiements et relances (PR2). Valeur : Haute pour les factures à distance : huit logiciels lus l'ont ; mais le service attend l'accord de l'éditeur (PR2 : 8 oui, 0 en partie). Coût : moyen.

Règles : `integrations-et-paiement-en-ligne.md` l. 29 (« Le lien de paiement (décision de Claude du 13/12/2026) ») ; `integrations-et-paiement-en-ligne.md` l. 52 (« aucun écran de PILIQI ne les annonce, ni « bientôt », ni bouton grisé »).

Loi : PILIQI reste hors des services de paiement (code monétaire et financier, L. 314-1, III, 7°, et L. 521-2, cités par integrations-et-paiement-en-ligne.md l. 17).

Isolation : Déjà réglée par la règle : compte du prestataire par établissement, lien secret par facture.

Écrans touchés : Déjà décrits par la règle (lien de paiement, page du prestataire, versements).

- **a (décision de Claude, option recommandée)** : Pas maintenant dans cette étude : la décision reste celle de l'éditeur sur le prestataire ; cette étude lui donne seulement le compte des logiciels qui l'ont.
- **b** : Soumettre tout de suite le prestataire à l'éditeur, avec ce chiffre.

### QL12 · Connecteurs vers d'autres outils

Les connecteurs vers une boutique, un outil d'automatisation ou un logiciel comptable sont des services extérieurs. La règle les garde hors de PILIQI tant que l'éditeur ne les a pas acceptés, un par un.

Famille : Imports et exports (IE7). Valeur : Haute pour les logiciels lus (onze l'ont) ; chaque connecteur est un service extérieur soumis à l'éditeur (IE7 : 10 oui, 1 en partie). Coût : grand.

Règles : `integrations-et-paiement-en-ligne.md` l. 52 (« connecteurs d'outils comptables) restent hors de PILIQI tant que l'éditeur ne les a pas acceptés »).

Loi : Aucune loi propre ; un outil qui enregistre des paiements de particuliers a sa propre attestation (api-et-webhooks.md l. 35).

Isolation : À écrire avec le service, s'il est accepté.

Écrans touchés : Aucun tant que le service n'est pas accepté.

- **a (décision de Claude, option recommandée)** : Pas maintenant : chaque connecteur reste soumis à l'éditeur, un par un, comme le veut la règle.
- **b** : Soumettre à l'éditeur un premier connecteur, vers l'outil comptable le plus demandé par les cabinets.

### QL13 · API publique

L'API publique est un service soumis à l'éditeur. Sa règle est déjà écrite pour le jour où il l'accepte.

Famille : Imports et exports (IE6). Valeur : Moyenne : dix logiciels lus ont une API ; la règle `api-et-webhooks.md` est prête si l'éditeur l'accepte (IE6 : 10 oui, 0 en partie). Coût : grand.

Règles : `outillage.md` l. 28 (« API publique REST avec webhooks et OAuth 2.0) se soumet à l'éditeur, un par un »).

Loi : Aucune loi propre ; l'API ne fait ni ticket ni clôture (caisse-et-clotures.md l. 30).

Isolation : Déjà écrite dans `api-et-webhooks.md` (jeton par établissement ou par société).

Écrans touchés : Déjà prévus par la règle si l'éditeur l'accepte.

- **a (décision de Claude, option recommandée)** : Pas maintenant : la décision reste celle de l'éditeur.
- **b** : La lui soumettre maintenant, avec ce chiffre.

### QL14 · Lecture automatique des pièces

La lecture par reconnaissance de texte n'existe qu'une fois son service accepté par l'éditeur. Avec la facture électronique, une part croissante des pièces arrive déjà lisible.

Famille : Achats et fournisseurs (AF3). Valeur : Moyenne : quatre logiciels de gestion et deux outils de cabinet lisent les pièces ; la facture électronique reçue donne déjà ses données sans lecture (AF3 : 3 oui, 1 en partie). Coût : moyen.

Règles : `emails-audit-fichiers.md` l. 100 (« n'existe qu'une fois son service accepté par l'éditeur »).

Loi : La lecture ne remplace pas la pièce : la déduction suit la facture (CGI, art. 271, II, 1, a).

Isolation : À écrire avec le service : la pièce ne quitte l'établissement que vers ce service, s'il est accepté.

Écrans touchés : Aucun tant que le service n'est pas accepté.

- **a (décision de Claude, option recommandée)** : Pas maintenant : le service reste soumis à l'éditeur ; à revoir quand les factures électroniques reçues seront nombreuses.
- **b** : Le soumettre maintenant à l'éditeur.

### QL15 · Plan de salle et envoi en cuisine

PILIQI tient les tables comme des paniers en attente, nommés par leur numéro. L'idée 75 du site recommande de viser d'abord le comptoir, la vente à emporter, le traiteur et le café, et de dire franchement ce que PILIQI ne fait pas.

Famille : Vente et caisse (VC5). Valeur : Moyenne, pour les restaurants à service à table seulement : cinq caisses lues l'ont (VC5 : 4 oui, 1 en partie). Coût : moyen.

Règles : `caisse-et-clotures.md` l. 32 (« Une table est un panier mis en attente, nommé par son numéro »).

Loi : Aucune loi propre : une commande en cuisine n'est pas une vente ; la vente reste le ticket de la caisse sécurisée.

Isolation : Plan et bons de cuisine appartiennent à l'établissement.

Écrans touchés : Caisse : « Plan de salle » ; bon de cuisine imprimé par le navigateur.

- **a (décision de Claude, option recommandée)** : Pas maintenant, comme le recommande l'idée 75 du site.
- **b** : Ajouter un plan de salle (les tables en attente placées sur un dessin de la salle) et un bon de cuisine imprimé par le navigateur, sans écran de cuisine ; règle dans `caisse-et-clotures.md`.

### QL16 · Savoir quand le client a ouvert son devis

Les logiciels lus suivent l'ouverture d'un e-mail ou d'un document. Un pixel caché dans l'e-mail est un traceur et demande l'accord du destinataire ; PILIQI ne pose que des traceurs exemptés.

La page du lien d'un devis est sur PILIQI : sa première visite se sait sans aucun traceur.

Famille : Devis et factures (DF10). Valeur : Petite à moyenne : deux logiciels lus suivent l'ouverture ; coût petit (DF10 : 2 oui, 0 en partie). Coût : petit.

Règles : `emails-audit-fichiers.md` l. 23 (« et l'état de remise ») ; `ecrans.md` l. 43 (« il n'en pose que d'exemptés de consentement ») ; `devis.md` l. 39 (« dès la première visite »).

Loi : Un pixel de suivi dans un e-mail lit le terminal du destinataire : il demande son consentement (loi n° 78-17 du 06/01/1978, art. 82).

Isolation : La date de la première visite du lien se garde sur le devis de l'établissement.

Écrans touchés : Devis : « Lien ouvert le … » sur la fiche du devis.

- **a (décision de Claude, option recommandée)** : Ajouter sur la fiche du devis « Lien ouvert le … », date de la première visite de son lien ; aucun pixel dans les e-mails. Règle à écrire dans `devis.md`. Écran à dessiner : la ligne sur la fiche du devis.
- **b** : Pas maintenant.

### QL17 · Boutique en ligne

PILIQI dit comment s'enregistrent les ventes d'une boutique en ligne, mais n'en fournit pas. Il faudrait un site par établissement, son panier, le paiement en ligne (soumis à l'éditeur), la rétractation et les retours.

Famille : Vente et caisse (VC11). Valeur : Haute pour certains commerces (sept logiciels lus l'ont), mais c'est un autre métier : un site marchand entier (VC11 : 6 oui, 1 en partie). Coût : grand.

Règles : `territoires-et-ventes-hors-de-france.md` l. 76 (« Une boutique en ligne en France vend comme tout établissement »).

Loi : Vente à distance à un particulier : droit de rétractation de quatorze jours et ses informations (code de la consommation, L. 221-18) ; paiement en ligne soumis à l'éditeur.

Isolation : La boutique serait un établissement de la société, isolé comme les autres.

Écrans touchés : Un site public par établissement, son panier, ses commandes, ses retours : un module entier.

- **a (décision de Claude, option recommandée)** : Pas maintenant : coût grand, paiement en ligne non accepté, et la vente à distance a ses propres obligations.
- **b** : Ajouter une boutique en ligne par établissement, fournie par PILIQI, ses ventes enregistrées comme celles de tout établissement, avec le paiement en ligne une fois son prestataire accepté par l'éditeur, la rétractation de quatorze jours et les retours ; règle dans un fichier à part.

### QL18 · Campagnes d'e-mails ou de SMS

Écrire à ses clients pour une promotion demande, pour un particulier, son accord préalable, sauf exceptions, et un refus simple dans chaque message. La fiche du client ne garde aucun accord de ce genre, et elle ne recueille que ce que la règle liste.

Famille : Clients et fidélité (CF5). Valeur : Moyenne pour les commerces : cinq logiciels lus l'ont ; mais elle demande l'accord de chaque client (CF5 : 5 oui, 0 en partie). Coût : grand.

Règles : `catalogue.md` l. 26 (« La fiche ne recueille que le nom, les adresses »).

Loi : La prospection par e-mail ou SMS vers une personne physique demande son accord préalable, sauf pour des produits analogues vendus au même client, avec un refus simple dans chaque message (code des postes et des communications électroniques, L. 34-5). Le Conseil constitutionnel a jugé contraires à la Constitution ses sixième, huitième et avant-dernier alinéas, qui permettent de sanctionner deux fois les mêmes faits, abrogés au 31/10/2027 (décision n° 2026-1210 QPC du 25/06/2026, lue sur conseil-constitutionnel.fr) ; la règle de l'accord préalable n'est pas en cause.

Isolation : La liste d'envoi ne lirait que les clients de l'établissement.

Écrans touchés : Fiche du client (accord de prospection daté) ; « Campagnes » (message, liste, envoi, désinscription).

- **a (décision de Claude, option recommandée)** : Pas maintenant : il faudrait rouvrir la liste de la fiche du client et y garder les accords et les refus.
- **b** : L'ajouter avec un accord daté sur la fiche et un lien de désinscription dans chaque message.

### QL19 · Espace en ligne du client

Le client reçoit déjà son devis par un lien et sa facture par e-mail ou par la plateforme agréée. Un espace qui réunit tous ses documents est un confort, pas un besoin.

Famille : Clients et fidélité (CF8). Valeur : Petite à moyenne : deux logiciels lus l'ont (CF8 : 2 oui, 0 en partie). Coût : moyen.

Règles : `devis.md` l. 38 (« Par un lien secret propre à cet envoi »).

Loi : Aucune loi propre ; la facture envoyée reste celle de l'e-mail ou de la plateforme agréée.

Isolation : Un lien secret par client et par établissement, comme les autres liens secrets (isolation-et-lectures.md l. 94).

Écrans touchés : Page publique du client (liste de ses documents) ; fiche du client : « Envoyer son lien ».

- **a (décision de Claude, option recommandée)** : Pas maintenant.
- **b** : Un lien secret par client qui liste ses devis, factures et reçus de l'établissement.

### QL20 · Suivi des prospects (CRM)

La fiche du client garde un seul contact, sans carnet ni liste (décision de Claude, option recommandée, 13/12/2026). Un suivi d'affaires est un autre logiciel.

Famille : Clients et fidélité (CF6). Valeur : Petite pour le public de PILIQI : deux logiciels de gestion lus l'ont (CF6 : 2 oui, 0 en partie). Coût : grand.

Règles : `catalogue.md` l. 24 (« sans carnet d'adresses ni liste de contacts »).

Loi : Données de prospects : règlement général sur la protection des données ; aucune loi fiscale.

Isolation : Les prospects seraient des fiches de l'établissement.

Écrans touchés : « Affaires » (étapes, montants, relances) ; fiche du prospect.

- **a (décision de Claude, option recommandée)** : Pas maintenant.
- **b** : Ajouter des affaires par étape, liées aux devis.

### QL21 · Planning et pointage

La paie se fait hors de PILIQI. Un planning et un pointage obligent à tenir le décompte du temps de travail selon le code du travail : c'est un module à part.

Famille : Équipe et droits (EQ5). Valeur : Petite à moyenne : un logiciel lu l'a, un autre en partie (EQ5 : 1 oui, 1 en partie). Coût : grand.

Règles : `missions-du-cabinet.md` l. 19 (« PILIQI ne calcule aucun bulletin »).

Loi : Quand les salariés n'ont pas tous le même horaire collectif, l'employeur tient le décompte de leur durée du travail (code du travail, L. 3171-2).

Isolation : Le planning appartiendrait à l'établissement ; un vendeur de deux établissements aurait deux plannings.

Écrans touchés : « Planning » de l'établissement ; pointage à la caisse.

- **a (décision de Claude, option recommandée)** : Pas maintenant.
- **b** : Ajouter un planning par établissement et un pointage à la caisse.

### QL22 · Changement rapide de vendeur

L'idée 39 du site pose déjà la question, avec pour option a de l'étudier avec la caisse et de l'écrire dans une règle. Sur un poste reconnu, chaque compte se connecte à chaque fois ; un code court serait une connexion plus faible.

Famille : Équipe et droits (EQ4). Valeur : Moyenne au comptoir, mais un seul logiciel lu le dit ; il touche à la sécurité de la connexion (EQ4 : 1 oui, 0 en partie). Coût : moyen.

Règles : `connexion-et-securite.md` l. 30 (« où il se connecte à chaque fois (décision du 08/12/2026) »).

Loi : Caisse sécurisée : chaque opération garde qui l'a faite (caisse-et-clotures.md).

Isolation : Le code ne vaudrait que sur un poste reconnu de l'établissement.

Écrans touchés : Caisse : « Changer de vendeur » ; profil : « Mon code de caisse ».

- **a (décision de Claude, option recommandée)** : Pas maintenant dans cette étude : la question reste celle de l'idée 39.
- **b** : Un code de six chiffres, propre au compte, valable seulement sur un poste reconnu de l'établissement, après une connexion complète du jour.

### QL23 · Rapports construits à la demande

Un rapport libre lirait tous les documents, ce que la règle de vitesse refuse : les chiffres viennent des tables de totaux. Le téléchargement des documents par période en CSV couvre déjà l'analyse dans un tableur.

Famille : Tableaux de bord (TB6). Valeur : Petite : un logiciel lu l'a en partie (TB6 : 0 oui, 1 en partie). Coût : grand.

Règles : `developpement.md` l. 35 (« aucun écran ne lit plus que ce qu'il montre ») ; `developpement.md` l. 37 (« Graphiques, chiffres clés et résumés lisent des tables de totaux, jamais tous les documents »).

Loi : Aucune loi propre.

Isolation : Il ne lirait que les établissements de la portée du compte.

Écrans touchés : « Rapports » : choix des colonnes et des filtres.

- **a (décision de Claude, option recommandée)** : Pas maintenant.
- **b** : Ajouter quelques rapports fixes de plus, chacun avec sa table de totaux.

### QL24 · Comptabilité analytique

Les écritures naissent de chaque document de l'établissement ; le grand livre, la balance et les graphiques se lisent déjà par établissement.

Famille : Comptabilité (CO6). Valeur : Petite : un logiciel lu l'a ; chaque établissement sert déjà d'axe (CO6 : 1 oui, 0 en partie). Coût : grand.

Règles : `comptabilite.md` l. 25 (« Une écriture générée naît validée, dans la transaction du document ou de l'événement qui la fait »).

Loi : Aucune obligation légale.

Isolation : Un axe appartiendrait à la société ou à l'établissement.

Écrans touchés : Réglages : « Axes » ; une colonne sur les écritures et les charges.

- **a (décision de Claude, option recommandée)** : Pas maintenant.
- **b** : Ajouter des axes libres sur les charges et les écritures.

### QL25 · Nomenclatures et fabrication

L'article fabriqué se vend sans stock. Suivre le stock de ses composants serait un module de production.

Famille : Produits et stock (PS8). Valeur : Petite : un logiciel lu l'a en partie (PS8 : 0 oui, 1 en partie). Coût : grand.

Règles : `catalogue.md` l. 41 (« il n'a jamais de stock »).

Loi : Aucune loi propre.

Isolation : Les composants seraient des produits de l'établissement.

Écrans touchés : Fiche de l'article fabriqué : « Composants » ; « Fabriquer ».

- **a (décision de Claude, option recommandée)** : Pas maintenant.
- **b** : Ajouter des composants à l'article fabriqué, déduits du stock à chaque vente.

### QL26 · Certification de sécurité

Ce n'est pas une fonction du logiciel : c'est une démarche longue et coûteuse de l'éditeur, contrôlée par un organisme. Le site ne dit jamais « certifié » sans certificat.

Famille : Sécurité (SE6). Valeur : Petite pour une petite société, réelle pour un cabinet : trois logiciels lus la disent (SE6 : 3 oui, 0 en partie). Coût : grand.

Règles : `outillage.md` l. 72 (« hébergement en France, chez Scaleway »).

Loi : Aucune obligation pour PILIQI.

Isolation : Sans objet.

Écrans touchés : Aucun ; une ligne du site si elle est obtenue.

- **a (décision de Claude, option recommandée)** : Pas maintenant.
- **b** : L'éditeur engage la démarche après la mise en production.

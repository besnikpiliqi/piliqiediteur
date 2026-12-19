# Partie 23 · intégrations et paiement en ligne

Images (pas de code) des écrans de la partie 23 de la maquette de PILIQI : le compte de paiement en ligne d'un établissement et ses états, la page publique du lien de paiement et la page du prestataire fictif, les retours du prestataire, les notifications, la page « Intégrations » de la société, la fiche d'une facture avec son lien, les e-mails, la banque (versements du prestataire), le remboursement, l'« À faire », les journaux du cabinet. Ouvrir `index.html` : 70 pages, chacune en clair et en sombre, à 1 280 px et à 390 px (280 images WebP sans perte, facteur 2, aucune de plus de 16 383 px de haut), plus 64 images « Tel qu'il est » (clair seulement, 1 280 et 390 px) : 26 ajouts aux écrans existants, 2 corrections proposées, 4 écrans modernisés, 38 écrans nouveaux. Chaque page existe aussi en HTML autonome (`<nom>.html`), sans script ni appel extérieur. Rien n'est commité ni poussé ; seuls ce dossier et `dessin-p23/` ont été écrits ; les pages des parties précédentes sont lues, jamais modifiées.

Relecture du coordinateur : les numéros de ligne des règles citées sont remis à jour sur les règles du commit 9c33a9ec, chaque ligne retrouvée par son texte exact ; les lignes « Changé » qui ne changeaient qu'un chiffre ou un compte d'exemple sont devenues « Données fixes » ; le pied des modèles d'e-mail, gardé tel quel, est noté « Écran touché » ; les boutons « Couper le compte » et « Changer le secret des notifications » d'une société suspendue s'appuient sur une sous-ligne nouvelle de `integrations-et-paiement-en-ligne.md` (l. 50).

## Notes qui valent pour toutes les pages (dites ici une seule fois)

- **Q23.1, en attente de l'éditeur** : aucun de ces écrans n'existera si l'éditeur n'accepte pas un prestataire de paiement en ligne. La deuxième ligne de chaque bande le rappelle.
- **Le prestataire** s'appelle partout « Prestataire de paiement (fictif) ». Sa page de paiement (N23.3) est dessinée comme la sienne, jamais comme une page de PILIQI, avec une carte d'essai visiblement fausse. PILIQI ne se présente jamais comme celui qui encaisse.
- **D1 à D6 et Q23.2 à Q23.5** : décisions de Claude déjà installées dans `.claude/rules/integrations-et-paiement-en-ligne.md` (cahier 4, R380 à R387). Les options recommandées (a) sont appliquées : « Q23.n, recommandation appliquée (a) » ; pour Q23.4 le lien ne propose jamais le prélèvement SEPA.
- **Q23.6 à Q23.12** restent ouvertes : aucun écran pour un agrégateur bancaire, une signature électronique, une lecture des pièces, une adresse de réception, une authentification unique, une autre plateforme ou un connecteur comptable ; la page « Intégrations » n'a aucune carte pour un service non accepté.
- **Données fixes** : SAS Mobile Express (Montreuil, Vincennes, Lyon), S. Haddad propriétaire, H. Perrin responsable de Montreuil ; Cabinet Exemple, Claire D., Sarah V. ; adresses et liens sur le domaine `.example` ; dates ancrées au vendredi 03/12/2027 ; lien valable un an ; passage fixé pour une heure ; montants exacts au centime ; aucun numéro de carte ni IBAN d'un payeur dans un écran de PILIQI ; un compte, un lien, un passage ou un versement se désigne par son uuid, jamais par un `id`. Une ligne « Données fixes » de la bande ne dit que ce qui est propre à la page.
- **Fil d'un même scénario** : facture FAC-MTR-2027-000394 (295,10 €, payée 118,04 € par virement le 27/11/2027, restant dû 177,06 €) ; compte branché le 15/11/2027 par S. Haddad ; lien créé le 19/11/2027 avec l'envoi, expirant le 19/11/2028 ; passages : 30/11 refusé, 02/12 en attente puis reçu, contestation et contre-passation le 03/12/2027. Le journal du cabinet (R23.1) et la banque du cabinet (R23.2) prennent d'autres dossiers, avec des données propres.
- **Isolation** : « Page introuvable. » dans le panneau et « Lien introuvable » sur la page publique, la même page pour un lien ou une adresse inconnus, faux ou d'ailleurs ; aucun écran d'un établissement ne nomme un autre établissement ou une autre société, hors l'espace de la société.
- **Contrôles faits** à chaque image : rien de coupé, pas de défilement de côté à 390 px (hors tableaux qui défilent dans leur cadre, comme dans les pages d'origine), contrastes lisibles en sombre, aucun « magasin », aucun script ni appel extérieur. Les alertes de contraste ou de texte coupé qui restent viennent des pages d'origine (bouton « Encaisser », badge « Partiellement payée », petits textes de la fiche d'une facture) : elles ne sont pas corrigées ici.
- **Doutes** : les lignes « Doute » de chaque bande signalent un point que les règles ne tranchent pas (texte, placement, couleur ou date écrits par Claude) ; elles sont à relire.

## Ce qui change, page par page

Les lignes ci-dessous sont celles de la bande d’annotation de chaque page.

### E23.1 (10 pages)

- `E23.1-fiche-facture-contestation`
  - Ajout : Fiche de la facture FAC-MTR-2027-000394 : la banque du client a contesté le paiement en ligne du 02/12/2027, PILIQI l’a contre-passé le 03/12/2027 et la facture est de nouveau due.
  - Ajout : ligne « Contre-passation » du 03/12/2027, motif « Paiement en ligne contesté », faite par PILIQI et datée du jour où le prestataire retire la somme (integrations-et-paiement-en-ligne.md l. 42 ; paiements-et-avoirs.md l. 54).
  - Ajout : « Contre-passer » ne se montre sur aucune des deux lignes « Paiement en ligne » ; il reste sur la ligne « Virement » (integrations-et-paiement-en-ligne.md l. 43).
  - Ajout : passage « Contesté » dans la section « Paiement en ligne » ; le lien est resté fermé « Payé » : « Lien de paiement » (ou « Encaisser ») rouvre le paiement, la facture étant de nouveau due (paiements-et-avoirs.md l. 35).
  - Ajout : « Payé » repasse à 118,04 € et « Restant dû » à 177,06 € : la facture est de nouveau « Partiellement payée » (integrations-et-paiement-en-ligne.md l. 42).
- `E23.1-fiche-facture-fenetre-lien-cree`
  - Ajout : Fenêtre ouverte par « Lien de paiement » sur la fiche de la facture FAC-MTR-2027-000394 (H. Perrin).
  - Ajout : fenêtre « Lien de paiement » de la facture : le restant dû, le prestataire nommé, « Aucuns frais ne s’ajoutent » (integrations-et-paiement-en-ligne.md l. 36 ; integrations-et-paiement-en-ligne.md l. 46).
  - Ajout : le lien complet se montre une seule fois, à sa création, avec « Copier le lien » : PILIQI n’en garde que l’uuid public et l’empreinte du secret (integrations-et-paiement-en-ligne.md l. 32).
  - Ajout : le lien vaut un an : jusqu’au 03/12/2028 (integrations-et-paiement-en-ligne.md l. 33) ; sa création s’inscrit au journal d’audit de la société : « Lien de paiement créé » (établissement, facture, auteur) (integrations-et-paiement-en-ligne.md l. 28).
- `E23.1-fiche-facture-fenetre-nouveau-lien`
  - Ajout : Fenêtre ouverte par « Lien de paiement » sur la fiche de la facture FAC-MTR-2027-000394 (H. Perrin).
  - Ajout : fenêtre « Lien de paiement » de la facture : le restant dû, le prestataire nommé, « Aucuns frais ne s’ajoutent » (integrations-et-paiement-en-ligne.md l. 36 ; integrations-et-paiement-en-ligne.md l. 46).
  - Ajout : « Créer un nouveau lien » retire le lien ouvert (un lien ouvert par facture) ; le geste porte un jeton unique et s’inscrit au journal d’audit de la société : « Lien de paiement retiré » pour l’ancien, « Lien de paiement créé » pour le nouveau (integrations-et-paiement-en-ligne.md l. 32 ; paiements-et-avoirs.md l. 108).
- `E23.1-fiche-facture-lien-devis-signe-hors-etablissement`
  - Ajout : Fiche de la facture FAC-MTR-2027-000413, née d’un devis signé hors de l’établissement le 01/12/2027 : le bouton « Lien de paiement » reste visible, comme « Encaisser », et la fenêtre refuse en alerte.
  - Ajout : bouton « Lien de paiement » visible dans le délai des sept jours, comme « Encaisser » (integrations-et-paiement-en-ligne.md l. 30).
  - Ajout : alerte « Ce devis a été signé hors de l’établissement le 01/12 : le lien de paiement s’ouvre le 09/12 (code de la consommation, L. 221-10). » ; rien ne se crée (integrations-et-paiement-en-ligne.md l. 30).
- `E23.1-fiche-facture-paiement-en-attente`
  - Ajout : Fiche de la facture FAC-MTR-2027-000394 vue par H. Perrin, responsable : un paiement en ligne attend la confirmation du prestataire, la facture reste due.
  - Ajout : bouton « Lien de paiement » après « Envoyer par e-mail », pour qui peut encaisser dans l’établissement (integrations-et-paiement-en-ligne.md l. 31).
  - Ajout : bandeau « Paiement en ligne de 177,06 € en attente de confirmation depuis le 02/12/2027. La facture reste due tant que le prestataire ne l’a pas confirmé. » : rien ne s’enregistre en attente, le restant dû ne change pas et aucun autre passage ne s’ouvre (integrations-et-paiement-en-ligne.md l. 38).
  - Ajout : section « Paiement en ligne » après « Paiements reçus » : le lien (état, créé le, expire le, adresse tronquée), « Nouveau lien » qui retire le précédent, « Retirer le lien », puis les passages à la page du prestataire : « Refusé » et « En attente de confirmation » (integrations-et-paiement-en-ligne.md l. 32 ; integrations-et-paiement-en-ligne.md l. 36).
  - Ajout : le lien vaut un an : il expire le 19/11/2028 (integrations-et-paiement-en-ligne.md l. 33).
- `E23.1-fiche-facture-paiement-en-ligne-recu`
  - Ajout : Fiche de la facture FAC-MTR-2027-000394 payée en ligne le 02/12/2027 : la facture est soldée, le lien se ferme « Payé ».
  - Ajout : ligne « Paiement en ligne » dans « Paiements reçus », sa référence étant celle du prestataire (PS-7Q2F-0A91), sans vendeur : seul PILIQI enregistre ce mode (paiements-et-avoirs.md l. 16 ; paiements-et-avoirs.md l. 36).
  - Ajout : sur cette ligne, « Contre-passer » ne se montre pas : sa contre-passation n’est faite que par PILIQI ; la ligne « Virement » du 27/11/2027 garde son bouton (integrations-et-paiement-en-ligne.md l. 43).
  - Ajout : section « Paiement en ligne » : le lien se ferme « Payé » dès que la facture est soldée ; passages « Refusé » puis « Reçu » (integrations-et-paiement-en-ligne.md l. 33).
- `E23.1-fiche-facture-remboursement-a-noter`
  - Ajout : Fiche de la facture FAC-MTR-2027-000394 payée en ligne : le prestataire signale un remboursement fait le 03/12/2027 chez lui ; PILIQI n’enregistre rien.
  - Ajout : ligne « Remboursement de 177,06 € fait chez Prestataire de paiement (fictif) le 03/12/2027 : à noter » avec « Noter le remboursement » : le prestataire l’a signalé, rien n’est enregistré tant qu’un compte autorisé ne l’a pas noté (integrations-et-paiement-en-ligne.md l. 44).
  - Ajout : alerte « Émettez d’abord l’avoir de cette facture, puis notez le remboursement. » : la facture n’a pas d’avoir, la note du remboursement part d’un avoir (integrations-et-paiement-en-ligne.md l. 44 ; paiements-et-avoirs.md l. 60).
- `E23.1-lien-de-paiement-refus-compte-non-branche`
  - Ajout : Fenêtre « Lien de paiement » : le serveur refuse le geste (compte non branché) ; la fenêtre reste ouverte et « Créer le lien » est grisé.
  - Ajout : alerte « Branchez d’abord le compte de paiement en ligne de l’établissement. » : l’établissement n’a pas de compte branché : le lien ne s’ouvre pas (integrations-et-paiement-en-ligne.md l. 23).
- `E23.1-lien-de-paiement-refus-devis`
  - Ajout : Fenêtre « Lien de paiement » : le serveur refuse le geste (devis) ; la fenêtre reste ouverte et « Créer le lien » est grisé.
  - Ajout : alerte « Un devis ne se paie pas en ligne : transformez-le en facture. » : un devis ne reçoit jamais de lien : « jamais sur un devis ni sur le reçu d’acompte d’un devis » (integrations-et-paiement-en-ligne.md l. 30).
- `E23.1-lien-de-paiement-refus-rien-a-payer`
  - Ajout : Fenêtre « Lien de paiement » : le serveur refuse le geste (facture soldée) ; la fenêtre reste ouverte et « Créer le lien » est grisé.
  - Ajout : alerte « Cette facture n’a plus rien à payer. » : la facture est soldée : le restant dû n’est plus positif (integrations-et-paiement-en-ligne.md l. 30).

### F23.1 (2 pages)

- `F23.1-cloture-du-jour-paiement-en-ligne`
  - Changé : tableau « Encaissements » : la ligne « Paiement en ligne » s’ajoute à « Carte bancaire », « Espèces » et « Chèque » (1 paiement, 0 contre-passation, 177,06 €) ; le total passe de 2 657,71 € à 2 834,77 € (caisse-et-clotures.md l. 57).
  - Ajout : bloc « Paiements en ligne de la journée » : chaque paiement avec sa facture, sa référence du prestataire et « Paiement en ligne (sans vendeur) » (caisse-et-clotures.md l. 44).
- `F23.1-paiements-liste-filtre-paiement-en-ligne`
  - Changé : le filtre « Mode » liste aussi « Paiement en ligne », après « Prélèvement » : le mode existe, seul PILIQI l’enregistre (paiements-et-avoirs.md l. 16).
  - Ajout : deux lignes du mode « Paiement en ligne » dans la liste : le paiement du 02/12/2027 (177,06 €, référence du prestataire PS-7Q2F-0A91, « Paiement en ligne (sans vendeur) ») et sa contre-passation du 03/12/2027 (− 177,06 €, motif « Paiement en ligne contesté », faite par PILIQI) (paiements-et-avoirs.md l. 31 ; paiements-et-avoirs.md l. 54).

### N23.1 (13 pages)

- `N23.1-compte-a-reconnecter`
  - Ajout : « L’accès de PILIQI à votre compte chez Prestataire de paiement (fictif) a pris fin. Les liens ne s’ouvrent plus. » et « Reconnecter » ; l’état va à l’« À faire » du propriétaire, et un e-mail l’en prévient (EM23.2) (integrations-et-paiement-en-ligne.md l. 26).
- `N23.1-compte-branche`
  - Ajout : identifiant masqué « acct_…7Q2F », titulaire et SIREN lus chez le prestataire, « Branché le 15/11/2027 à 09:02 par S. Haddad », dernière notification reçue (integrations-et-paiement-en-ligne.md l. 23 ; integrations-et-paiement-en-ligne.md l. 24).
  - Ajout : « Changer le secret des notifications » et « Couper le compte », au propriétaire seul, la double authentification redemandée (connexion-et-securite.md l. 42).
- `N23.1-compte-coupe`
  - Ajout : « Coupé le 20/11/2027 par S. Haddad. Les notifications de vos paiements passés sont lues jusqu’au 20/02/2029. » et « Brancher un compte » (integrations-et-paiement-en-ligne.md l. 27).
- `N23.1-compte-coupe-d-office`
  - Ajout : bandeau « Établissement fermé : le compte est coupé depuis le 30/11/2027. » et état « Coupé d’office » : les liens se ferment, les notifications des paiements passés se lisent encore quinze mois (integrations-et-paiement-en-ligne.md l. 49 ; integrations-et-paiement-en-ligne.md l. 27).
- `N23.1-compte-en-attente-de-verification`
  - Ajout : « Prestataire de paiement (fictif) vérifie votre compte. Les liens de paiement s’ouvriront dès qu’il l’aura validé. » : seul un compte branché ouvre un lien ou un passage (integrations-et-paiement-en-ligne.md l. 26).
- `N23.1-compte-en-erreur`
  - Ajout : « Les notifications de Prestataire de paiement (fictif) n’arrivent plus depuis le 01/12/2027 à 18:05. » et « Réessayer » ; l’état va à l’« À faire » du propriétaire (integrations-et-paiement-en-ligne.md l. 26).
- `N23.1-compte-non-branche`
  - Ajout : carte « Compte chez Prestataire de paiement (fictif) » : « Aucun compte n’est branché. » et « Brancher le compte de Mobile Express · Montreuil · Croix-de-Chavaux » (fenêtre N23.6) (integrations-et-paiement-en-ligne.md l. 23).
- `N23.1-compte-poste-reconnu`
  - Ajout : alerte « Le compte de paiement en ligne ne se branche pas depuis un poste reconnu. » et aucun bouton « Brancher » : jamais depuis un poste reconnu, même par le propriétaire (integrations-et-paiement-en-ligne.md l. 23).
- `N23.1-compte-societe-suspendue`
  - Ajout : bandeau « La société est suspendue : vos liens de paiement n’acceptent plus de paiement jusqu’à la levée. » ; à la levée, les liens rouvrent s’ils n’ont pas expiré (integrations-et-paiement-en-ligne.md l. 48).
  - Changé : les boutons « Changer le secret des notifications » et « Couper le compte » restent ouverts pendant la suspension (integrations-et-paiement-en-ligne.md l. 50).
- `N23.1-compte-vue-du-responsable`
  - Ajout : la carte sans « Changer le secret des notifications » ni « Couper le compte » : un responsable ne branche, ne reconnecte, ne coupe ni ne change aucun secret (integrations-et-paiement-en-ligne.md l. 23 ; comptes-et-equipe.md l. 94).
- `N23.1-versements`
  - Ajout : onglet « Versements » : référence, date, net versé, frais et état de l’affectation à une opération de banque ; ni le client ni la facture (integrations-et-paiement-en-ligne.md l. 45 ; integrations-et-paiement-en-ligne.md l. 63).
- `N23.7-page-introuvable`
  - Ajout : « Page introuvable. » : la même page pour une adresse inconnue ou appartenant à un autre établissement ou une autre société, sans rien en révéler (isolation-et-lectures.md).
- `N23.7-page-non-ouverte-a-votre-compte`
  - Ajout : alerte « Cette page n’est pas ouverte à votre compte. » : le menu de ce compte n’a pas l’entrée, le serveur refuse l’adresse (comptes-et-equipe.md l. 94).

### R23.1 (2 pages)

- `R23.1-ventes-et-achats-clotures-paiement-en-ligne`
  - Ajout : colonne « Paiement en ligne » après « Carte bancaire » : les paiements en ligne enregistrés ce jour-là, contre-passations déduites ; chaque paiement compte dans une seule clôture (caisse-et-clotures.md l. 57).
  - Données fixes : clôture Z-MTR-2027-0288 du 02/11/2027 : 129,00 € en ligne, « Total » 2 048,00 € au lieu de 1 919,00 € ; les trois autres clôtures n’ont pas de paiement en ligne (0,00 €).
- `R23.1-ventes-et-achats-encaissements-paiement-en-ligne`
  - Ajout : puce « Paiement en ligne » dans le filtre des modes, après « Chèque » (integrations-et-paiement-en-ligne.md l. 51 ; paiements-et-avoirs.md l. 16).
  - Ajout : trois lignes du mode « Paiement en ligne » : deux paiements « Paiement en ligne (sans vendeur) » avec la référence du prestataire, et une contre-passation faite par PILIQI (« PILIQI (contestation chez le prestataire) ») (paiements-et-avoirs.md l. 31 ; paiements-et-avoirs.md l. 54).
  - Ajout : phrase de l’export CSV : le mode et l’auteur des lignes ; rien du compte, du lien ni des passages (integrations-et-paiement-en-ligne.md l. 51).
  - Données fixes : total de la page : 161 encaissements, 47 035,10 € (158 et 46 820,10 € avant : 380,00 € + 215,00 € − 380,00 € de plus).

### E23.2 (2 pages)

- `E23.2-modele-envoi-payer-en-ligne`
  - Ajout : Aperçu de l’e-mail d’envoi de la facture quand un lien de paiement est ouvert ou se crée avec l’envoi : un bloc « Payer en ligne » après le montant.
  - Ajout : bloc « Payer en ligne » : le restant dû, le lien « Payer 295,10 € en ligne », « Vous payez Mobile Express · Montreuil · Croix-de-Chavaux sur la page sécurisée de Prestataire de paiement (fictif). Aucuns frais ne s’ajoutent. » (integrations-et-paiement-en-ligne.md l. 31 ; integrations-et-paiement-en-ligne.md l. 21).
  - Ajout : le bloc ne se montre que si la case « Joindre le lien de paiement en ligne » de la fenêtre d’envoi est cochée : sans lien, l’e-mail reste tel que dessiné en N7.3.
  - Écran touché : pied « Cet e-mail est envoyé par PILIQI pour Mobile Express. Il ne contient aucun pixel ni lien de suivi… » : il reste vrai ; le lien de paiement n’est pas un lien de suivi, PILIQI ne compte ni ses ouvertures ni ses clics (integrations-et-paiement-en-ligne.md l. 34 ; emails-audit-fichiers.md l. 24).
- `E23.2-modele-relance-payer-en-ligne`
  - Ajout : Aperçu de l’e-mail de relance quand un lien de paiement est ouvert ou se crée avec l’envoi : un bloc « Payer en ligne » après le montant.
  - Ajout : bloc « Payer en ligne » : le restant dû, le lien « Payer 129,00 € en ligne », « Vous payez Mobile Express · Montreuil · Croix-de-Chavaux sur la page sécurisée de Prestataire de paiement (fictif). Aucuns frais ne s’ajoutent. » (integrations-et-paiement-en-ligne.md l. 31 ; integrations-et-paiement-en-ligne.md l. 21).
  - Ajout : le bloc ne se montre que si la case « Joindre le lien de paiement en ligne » de la fenêtre d’envoi est cochée : sans lien, l’e-mail reste tel que dessiné en N7.3.
  - Écran touché : pied « Cet e-mail est envoyé par PILIQI pour Mobile Express. Il ne contient aucun pixel ni lien de suivi… » : il reste vrai ; le lien de paiement n’est pas un lien de suivi, PILIQI ne compte ni ses ouvertures ni ses clics (integrations-et-paiement-en-ligne.md l. 34 ; emails-audit-fichiers.md l. 24).

### N23.2 (2 pages)

- `N23.2-notifications`
  - Ajout : date et heure, type (« Paiement reçu », « En attente », « Refusé », « Contesté », « Litige gagné », « Remboursement signalé », « Versement »), facture, montant et traitement (« Enregistré », « Déjà reçu », « Ignoré », « Signature refusée ») (integrations-et-paiement-en-ligne.md l. 39).
  - Ajout : filtres par type et par traitement, qui se font dans le navigateur, sans appeler le serveur (ecrans.md).
  - Ajout : jamais le corps reçu : la notification se garde réduite au type, aux références, au montant, à l’état et aux dates ; dix ans si elle a fait ou changé un paiement, un an sinon (emails-audit-fichiers.md l. 42).
- `N23.2-notifications-vide`
  - Ajout : état vide « Aucune notification reçue. » (integrations-et-paiement-en-ligne.md l. 39).

### R23.2 (2 pages)

- `R23.2-banque-versement-du-prestataire-a-affecter`
  - Ajout : opération « VIR SEPA Prestataire de paiement (fictif) · VERS-5N8M-1202 » proposée à « Valider » : « Versement du prestataire de paiement en ligne · SAS Atelier Morel · Nantes · VERS-5N8M-1202 », avec ses parts : 5118 pour 1 420,06 € et les frais de 28,60 € vers la charge du prestataire (integrations-et-paiement-en-ligne.md l. 45).
  - Données fixes : compteurs : « À traiter » 11, « Toutes » 35, « Valider les 5 propositions prêtes », « Affichage de 1 à 11 sur 11 » (10, 34 et 4 avant).
  - Ajout : le cabinet lié affecte lui-même ce versement parce qu’il tient la comptabilité de la société ; sinon il le lit seulement (comptabilite.md l. 92 ; integrations-et-paiement-en-ligne.md l. 51).
- `R23.2-banque-versement-du-prestataire-affecte`
  - Ajout : opération affectée : « Versement du prestataire de paiement en ligne · SAS Atelier Morel · Nantes · VERS-5N8M-1202 », ses parts (5118 1 420,06 € ; frais 28,60 €) et « Contre-passer l’affectation » (integrations-et-paiement-en-ligne.md l. 45).
  - Données fixes : l’onglet « Affectées » est ouvert et ne montre que cette ligne : les autres lignes de la liste restent dans leurs onglets, comme dans R16.4.

### E23.3 (2 pages)

- `E23.3-facture-envoyer-par-e-mail-lien`
  - Ajout : Fenêtre « Envoyer par e-mail » de la facture FAC-MTR-2027-000394 : la case « Joindre le lien de paiement en ligne », cochée par défaut, le compte de l’établissement étant branché.
  - Ajout : case « Joindre le lien de paiement en ligne », après « M’envoyer une copie », cochée par défaut quand le compte est branché et que la facture permet un lien ; s’il n’y a pas de lien ouvert, il se crée avec l’envoi, sous le jeton de l’envoi, pour qui peut le créer (integrations-et-paiement-en-ligne.md l. 31).
  - Ajout : la case ne se montre pas quand le compte n’est pas branché, ou que le restant dû n’est pas positif : le geste serait refusé (integrations-et-paiement-en-ligne.md l. 30).
- `E23.3-facture-relancer-lien`
  - Ajout : Fenêtre « Relancer » d’une facture en retard (FAC-MTR-2027-000391) : la case « Joindre le lien de paiement en ligne ».
  - Ajout : case « Joindre le lien de paiement en ligne », cochée par défaut : le lien ouvert part avec la relance, ou se crée avec elle s’il n’y en a pas (integrations-et-paiement-en-ligne.md l. 31).
  - Ajout : la case ne se montre pas quand le compte n’est pas branché ou que le restant dû n’est pas positif (integrations-et-paiement-en-ligne.md l. 30).

### N23.3 (9 pages)

- `N23.3-page-du-prestataire`
  - Ajout : page hébergée par le prestataire, à son adresse « pay.prestataire-fictif.example », à son aspect, sans le pied ni les couleurs de PILIQI ; bandeau « PAGE D’ESSAI · aucun vrai paiement · carte d’essai » et carte d’essai visiblement fausse (integrations-et-paiement-en-ligne.md l. 21).
  - Ajout : montant 177,06 €, le restant dû fixé au passage ; les moyens : carte bancaire, depuis ma banque, PayPal, jamais le prélèvement SEPA ; page valable une heure (integrations-et-paiement-en-ligne.md l. 36 ; integrations-et-paiement-en-ligne.md l. 37).
- `N23.3-page-publique-a-payer`
  - Ajout : nom et adresse de l’établissement, « Facture n° FAC-MTR-2027-000394 du 19/11/2027 », « À régler avant le 03/01/2028 », « Total : 295,10 € », « Reste à payer : 177,06 € » : ni le client, ni les lignes, ni le PDF, aucun témoin (integrations-et-paiement-en-ligne.md l. 34).
  - Ajout : lien « Payer 177,06 € sur la page de Prestataire de paiement (fictif) » et « Vous payez … sur la page sécurisée de … PILIQI, son logiciel de facturation, ne voit pas votre carte. Aucuns frais ne s’ajoutent. » (integrations-et-paiement-en-ligne.md l. 21 ; integrations-et-paiement-en-ligne.md l. 46).
- `N23.3-page-publique-en-attente`
  - Ajout : « Votre paiement de 177,06 € attend la confirmation de Prestataire de paiement (fictif). » : rien ne s’est enregistré, le restant dû est inchangé ; le bouton « Payer » ne se montre pas tant que le passage est en attente (integrations-et-paiement-en-ligne.md l. 38).
- `N23.3-page-publique-expiree`
  - Ajout : « Ce lien a expiré. Demandez un nouveau lien à Mobile Express · Montreuil · Croix-de-Chavaux. » : le lien vaut un an (integrations-et-paiement-en-ligne.md l. 33).
- `N23.3-page-publique-indisponible`
  - Ajout : « Le paiement en ligne de cette facture est indisponible. Contactez Mobile Express · Montreuil · Croix-de-Chavaux. » : société suspendue, résiliée ou révoquée, établissement fermé, compte coupé : aucun passage ne s’ouvre (integrations-et-paiement-en-ligne.md l. 48 ; integrations-et-paiement-en-ligne.md l. 49).
- `N23.3-page-publique-introuvable`
  - Ajout : « Lien introuvable » : la même page pour un lien inconnu, au secret faux, retiré, ou qui appartient à une autre société ; ni établissement, ni numéro, ni montant (integrations-et-paiement-en-ligne.md l. 58).
- `N23.3-page-publique-payee`
  - Ajout : « Cette facture est payée. Merci. » : le lien est fermé « Payé » (integrations-et-paiement-en-ligne.md l. 33).
- `N23.3-page-publique-reglee-autrement`
  - Ajout : « Cette facture n’a plus rien à payer. » : le lien se ferme « Réglée autrement » (integrations-et-paiement-en-ligne.md l. 33).
- `N23.3-page-publique-sept-jours`
  - Ajout : « Le paiement de cette facture s’ouvre le 09/12. » : pas de bouton avant le huitième jour qui suit la signature (integrations-et-paiement-en-ligne.md l. 30).

### N23.4 (3 pages)

- `N23.4-retour-en-attente`
  - Ajout : « Votre paiement de 177,06 € attend la confirmation de Prestataire de paiement (fictif). » : « en attente » n’enregistre rien ; la facture reste due (integrations-et-paiement-en-ligne.md l. 38).
- `N23.4-retour-refuse`
  - Ajout : « Le paiement n’a pas été fait. Vous pouvez réessayer. » et le lien vers la page du lien de paiement (N23.3) ; le lien reste ouvert, aucun paiement ne s’enregistre (integrations-et-paiement-en-ligne.md l. 38).
- `N23.4-retour-reussi`
  - Ajout : « Merci. Prestataire de paiement (fictif) a reçu votre paiement pour Mobile Express · Montreuil · Croix-de-Chavaux ; la facture se met à jour dès sa confirmation. » : rien ne s’enregistre par ce retour, seule la notification du prestataire enregistre (integrations-et-paiement-en-ligne.md l. 38).

### N23.5 (2 pages)

- `N23.5-integrations-administrateur`
  - Ajout : carte « Paiement en ligne » : chaque établissement, l’état de son compte (« Branché », « En erreur », « Coupé d’office »), les paiements pas encore versés (nombre et total) ; « Ouvrir » mène à la page du compte pour le propriétaire seul (integrations-et-paiement-en-ligne.md l. 64).
  - Ajout : cartes « Plateforme agréée » et « Banque » : l’état de la connexion à SUPER PDP et le dernier relevé importé, chacune menant à sa page existante.
  - Ajout : bandeau « 2 comptes de paiement en ligne à reconnecter ou en erreur. »
  - Changé : compte connecté : A. Bernard, administrateur de tous les établissements, qui lit la page mais n’a aucun « Ouvrir » sur les comptes de paiement en ligne (integrations-et-paiement-en-ligne.md l. 23).
- `N23.5-integrations-proprietaire`
  - Ajout : carte « Paiement en ligne » : chaque établissement, l’état de son compte (« Branché », « En erreur », « Coupé d’office »), les paiements pas encore versés (nombre et total) ; « Ouvrir » mène à la page du compte pour le propriétaire seul (integrations-et-paiement-en-ligne.md l. 64).
  - Ajout : cartes « Plateforme agréée » et « Banque » : l’état de la connexion à SUPER PDP et le dernier relevé importé, chacune menant à sa page existante.
  - Ajout : bandeau « 2 comptes de paiement en ligne à reconnecter ou en erreur. »

### E23.6 (1 page)

- `E23.6-menu-etablissement-paiement-en-ligne`
  - Ajout : Menu d’un établissement, groupe « Paramètres », vu par S. Haddad, propriétaire : l’entrée « Paiement en ligne » après « Relances ».
  - Ajout : entrée « Paiement en ligne » après « Relances » : elle ouvre la page du compte chez le prestataire (N23.1) ; propriétaire seulement, ni responsable ni vendeur ne l’ont dans leur menu (integrations-et-paiement-en-ligne.md l. 23).
  - Données fixes : compte connecté : S. Haddad, propriétaire, au lieu de H. Perrin, responsable, qui n’a pas cette entrée dans son menu.

### N23.6 (5 pages)

- `N23.6-fenetre-brancher-le-compte`
  - Ajout : « Vous allez sur le site de Prestataire de paiement (fictif) pour autoriser PILIQI à créer des pages de paiement sur le compte de Mobile Express · Montreuil · Croix-de-Chavaux. PILIQI ne verra jamais votre mot de passe chez Prestataire de paiement (fictif). » et « Continuer vers Prestataire de paiement (fictif) », un lien (integrations-et-paiement-en-ligne.md l. 23).
- `N23.6-fenetre-brancher-titulaire-refuse`
  - Ajout : alerte « Ce compte n’est pas au nom de SAS MOBILE EXPRESS : branchez le compte de votre entreprise. » : le SIREN du titulaire n’est pas celui de la société ; aucune recherche dans d’autres sociétés (integrations-et-paiement-en-ligne.md l. 24).
- `N23.6-fenetre-changer-le-secret`
  - Ajout : nouveau secret montré une fois, avec « Copier » ; « L’ancien secret reste accepté 24 heures. » ; le changement s’inscrit au journal d’audit (« Secret des notifications changé ») (integrations-et-paiement-en-ligne.md l. 25 ; integrations-et-paiement-en-ligne.md l. 28).
- `N23.6-fenetre-couper-le-compte`
  - Ajout : « Les liens ouverts se ferment et aucun nouveau ne s’ouvre. Les contestations et remboursements de vos paiements passés seront encore lus jusqu’au 03/03/2029. » : les liens ouverts passent « Fermé », la coupure s’inscrit au journal d’audit et envoie une alerte de sécurité (EM23.3) (integrations-et-paiement-en-ligne.md l. 27 ; integrations-et-paiement-en-ligne.md l. 28).
- `N23.6-fenetre-double-authentification`
  - Ajout : fenêtre de confirmation : le code est redemandé même sur un appareil de confiance, et jamais depuis un poste reconnu (connexion-et-securite.md l. 42).

### E23.7 (4 pages)

- `E23.7-affecter-versement-du-prestataire-attente`
  - Ajout : Fenêtre « Affecter une opération » : aucune charge du prestataire n’est saisie, les frais se mettent en attente en 4711.
  - Ajout : part des frais, − 28,60 €, « Mettre en attente » prérempli du motif « Frais du prestataire, facture attendue » : elle reste en 4711 jusqu’à la facture du prestataire (integrations-et-paiement-en-ligne.md l. 45).
- `E23.7-affecter-versement-du-prestataire-charge`
  - Ajout : Fenêtre « Affecter une opération » : le versement est choisi, les parts sont remplies, les frais vont à la charge du prestataire saisie par la société.
  - Ajout : part « 5118 » pour le brut : les paiements du versement, 1 420,06 €, tels qu’ils sont (integrations-et-paiement-en-ligne.md l. 45).
  - Ajout : part des frais, − 28,60 €, vers la charge « Frais du prestataire de paiement » saisie par la société ; le net 1 391,46 € au débit de 512 est celui de l’opération de banque (integrations-et-paiement-en-ligne.md l. 46).
  - Ajout : les remboursements et les contestations du versement iraient au débit de 5118 : ce versement n’en porte aucun (integrations-et-paiement-en-ligne.md l. 45).
- `E23.7-affecter-versement-du-prestataire-choix`
  - Ajout : Fenêtre « Affecter une opération » pour la ligne « VIR SEPA Prestataire de paiement (fictif) · VERS-7Q2F-1202 » : la sorte de part « Versement du prestataire de paiement en ligne ».
  - Ajout : sorte de part « Versement du prestataire de paiement en ligne » dans la liste « Vers » (comptabilite.md l. 92).
  - Ajout : proposition « même montant » en tête : le versement VERS-7Q2F-1202 de Montreuil, net 1 391,46 €, devant celui de Vincennes ; chaque ligne dit l’établissement, la date, la référence, le net et ce qu’il porte (integrations-et-paiement-en-ligne.md l. 45).
- `E23.7-banque-versements-du-prestataire`
  - Ajout : Banque de la société, vue par S. Haddad : les versements du prestataire à affecter et les paiements en ligne pas encore versés.
  - Ajout : alerte « 2 versements du prestataire à affecter. » (integrations-et-paiement-en-ligne.md l. 45).
  - Ajout : carte « Versements du prestataire à affecter » : référence, établissement et date, paiements, remboursements et contestations, frais, net versé, « Affecter » (comptabilite.md l. 92).
  - Ajout : carte « Paiements en ligne pas encore versés » : le nombre, le total et le détail par établissement, sans le client ni la facture (integrations-et-paiement-en-ligne.md l. 63).
  - Ajout : deux opérations « VIR SEPA Prestataire de paiement (fictif) · VERS-… » à affecter, dans la liste des opérations.

### E23.8 (2 pages)

- `E23.8-rembourser-paiement-en-ligne`
  - Ajout : Fenêtre « Rembourser » d’un avoir : le mode « Paiement en ligne » choisi à la main.
  - Ajout : bulle « Le remboursement d’un paiement en ligne se fait dans votre compte chez Prestataire de paiement (fictif), puis se note ici. » sous le mode « Paiement en ligne » (paiements-et-avoirs.md l. 60).
- `E23.8-rembourser-prerempli-depuis-la-facture`
  - Ajout : Fenêtre « Rembourser » ouverte par « Noter le remboursement » sur la facture FAC-MTR-2027-000394, après l’avoir AV-MTR-2027-000036 : tous les champs arrivent préremplis.
  - Ajout : mode « Paiement en ligne », date 03/12/2027, montant 177,06 € et référence du prestataire préremplis ; chaque champ reste modifiable (integrations-et-paiement-en-ligne.md l. 44).
  - Ajout : bandeau qui dit d’où vient la fenêtre, et bulle « Le remboursement d’un paiement en ligne se fait dans votre compte chez Prestataire de paiement (fictif), puis se note ici. »
  - Données fixes : le crédit, le moyen d’origine et la référence sont ceux de l’avoir AV-MTR-2027-000036, pas ceux de l’avoir de N6.9 (paiements-et-avoirs.md l. 60).

### E23.9 (3 pages)

- `E23.9-a-faire-etablissement-proprietaire`
  - Ajout : Tableau de bord de l’établissement vu par S. Haddad, propriétaire : les entrées « À faire » du paiement en ligne.
  - Ajout : entrée « Paiement en ligne de 177,06 € contesté par la banque du client : la facture FAC-MTR-2027-000394 est de nouveau due. » (integrations-et-paiement-en-ligne.md l. 42).
  - Ajout : entrée « Remboursement de 177,06 € fait chez Prestataire de paiement (fictif) le 03/12 : notez-le sur l’avoir de la facture FAC-MTR-2027-000394. » pour qui peut noter un remboursement (integrations-et-paiement-en-ligne.md l. 44).
  - Ajout : entrée « Trop-perçu de 12,00 € sur la facture FAC-MTR-2027-000388 : remboursez-le chez votre prestataire puis notez-le, ou laissez-le en crédit. » (integrations-et-paiement-en-ligne.md l. 40).
  - Ajout : entrée « Compte de paiement en ligne de Mobile Express · Montreuil · Croix-de-Chavaux : à reconnecter. » pour le propriétaire seul (integrations-et-paiement-en-ligne.md l. 26).
  - Données fixes : compteurs du filtre : « Tout » 13, « Urgent » 2, « En attente » 8 ; la contestation est urgente, les autres entrées sont en attente.
- `E23.9-a-faire-etablissement-responsable`
  - Ajout : Tableau de bord de l’établissement vu par H. Perrin, responsable de l’établissement : les entrées « À faire » du paiement en ligne.
  - Ajout : entrée « Paiement en ligne de 177,06 € contesté par la banque du client : la facture FAC-MTR-2027-000394 est de nouveau due. » (integrations-et-paiement-en-ligne.md l. 42).
  - Ajout : entrée « Remboursement de 177,06 € fait chez Prestataire de paiement (fictif) le 03/12 : notez-le sur l’avoir de la facture FAC-MTR-2027-000394. » pour qui peut noter un remboursement (integrations-et-paiement-en-ligne.md l. 44).
  - Ajout : entrée « Trop-perçu de 12,00 € sur la facture FAC-MTR-2027-000388 : remboursez-le chez votre prestataire puis notez-le, ou laissez-le en crédit. » (integrations-et-paiement-en-ligne.md l. 40).
  - Données fixes : compteurs du filtre : « Tout » 12, « Urgent » 2, « En attente » 7 ; la contestation est urgente, les autres entrées sont en attente.
- `E23.9-a-faire-societe`
  - Ajout : Tableau de bord de la société, vu par S. Haddad : les entrées « À faire » du paiement en ligne dans l’espace de la société.
  - Ajout : entrée « 2 versements du prestataire à affecter. » pour qui tient la comptabilité (integrations-et-paiement-en-ligne.md l. 45).
  - Ajout : entrée « Compte de paiement en ligne de Mobile Express · Vincennes : les notifications n’arrivent plus depuis le 01/12. » pour le propriétaire (integrations-et-paiement-en-ligne.md l. 26).
  - Ajout : entrée de la notification gardée sans rien enregistrer d’un établissement fermé (Lyon), pour le propriétaire (integrations-et-paiement-en-ligne.md l. 49).

### E23.10 (1 page)

- `E23.10-menu-societe-integrations`
  - Ajout : Menu de l’espace de la société, vu par le propriétaire : l’entrée « Intégrations » après « Données personnelles ».
  - Ajout : entrée « Intégrations » après « Données personnelles » : elle ouvre la page « Intégrations » de la société (N23.5), pour le propriétaire et l’administrateur de tous les établissements (integrations-et-paiement-en-ligne.md l. 64).

### E23.11 (1 page)

- `E23.11-journal-d-audit-paiement-en-ligne`
  - Ajout : Journal d’audit de la société vu par S. Haddad, propriétaire : cinq entrées du paiement en ligne.
  - Ajout : entrées « Compte de paiement en ligne branché », « Compte de paiement en ligne coupé », « Secret des notifications changé », « Lien de paiement créé » et « Lien de paiement retiré », chacune avec son établissement, la facture pour un lien, et son auteur (integrations-et-paiement-en-ligne.md l. 28 ; paiements-et-avoirs.md l. 108).
  - Données fixes : « 18 entrées » devient « 23 entrées ».

### EM23.1 (1 page)

- `EM23.1-email-paiement-en-ligne-conteste`
  - Ajout : objet « Paiement en ligne contesté : facture FAC-MTR-2027-000394 » ; le corps dit le montant, la date, « La facture est de nouveau due. Votre prestataire vous dit comment répondre à la contestation. » (integrations-et-paiement-en-ligne.md l. 42).
  - Ajout : l’e-mail va au propriétaire et au responsable de l’établissement ; le texte de l’« À faire » est le même : « Paiement en ligne de 177,06 € contesté par la banque du client : la facture … est de nouveau due. »

### EM23.2 (1 page)

- `EM23.2-email-compte-a-reconnecter`
  - Ajout : objet « Le compte de paiement en ligne de Mobile Express · Montreuil · Croix-de-Chavaux est à reconnecter » ; le corps dit depuis quand, « Vos liens de paiement n’acceptent plus de paiement. » et « Reconnecter » (integrations-et-paiement-en-ligne.md l. 26).

### EM23.3 (2 pages)

- `EM23.3-email-alerte-de-securite-branche`
  - Ajout : objet « Un compte de paiement en ligne a été branché pour Mobile Express · Montreuil · Croix-de-Chavaux » ; le corps dit quoi, quand, depuis quel appareil, le titulaire lu, « Ce n’est pas vous ? Coupez-le et changez votre mot de passe. » (connexion-et-securite.md l. 48 ; integrations-et-paiement-en-ligne.md l. 28).
- `EM23.3-email-alerte-de-securite-coupe`
  - Ajout : objet « Un compte de paiement en ligne a été coupé pour Mobile Express · Montreuil · Croix-de-Chavaux » ; le corps dit quoi, quand, depuis quel appareil, le titulaire lu, « Ce n’est pas vous ? Coupez-le et changez votre mot de passe. » (connexion-et-securite.md l. 48 ; integrations-et-paiement-en-ligne.md l. 28).

- Pages retirées (integrations-et-paiement-en-ligne.md, « Le compte Stripe (décision » et « Le paiement s'enregistre dans l'établissement de la facture » ; ecrans.md, « “Paiement en ligne” du panneau d'un établissement » ; lot W7, QM210 à QM212, QM216) : `N23.1-compte-poste-reconnu.html`, `N23.1-compte-societe-suspendue.html`, `N23.1-versements.html`, `N23.2-notifications.html`, `N23.2-notifications-vide.html`, `N23.6-fenetre-brancher-le-compte.html`, `N23.6-fenetre-brancher-titulaire-refuse.html`, `N23.6-fenetre-changer-le-secret.html`, `N23.6-fenetre-couper-le-compte.html`, `N23.6-fenetre-double-authentification.html` : le compte propre d’un établissement se connecte, se coupe et se reconnecte dans « Intégrations » de l’espace de la société, et la page « Paiement en ligne » d’un établissement ne lit que l’état du compte ; ces pages restent dans le dossier, ne se suivent plus et ne se redessinent pas ; leurs écrans de remplacement sont N23.8-fenetre-double-authentification, N23.8-compte-de-la-societe-poste-reconnu, N23.11 et N23.12 (lot W8).

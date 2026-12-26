# Lot W28 · Ce dont un cabinet d'expertise comptable a besoin dans PILIQI

Étude seule : rien n'est changé dans les règles ni dans la maquette. Les règles proposées (partie 5) et les questions (partie 6) attendent l'éditeur.

## 1. En bref

- Un cabinet d'expertise comptable a trois espaces : l'espace du cabinet (dossiers, équipe, honoraires à facturer), l'espace de sa société (propriétaire seul) et le panneau de son ou ses établissements, où il facture ses honoraires.
- Ce que l'éditeur a décidé : un cabinet n'a pas de caisse. Ni à la validation, ni dans ses réglages, ni dans ses options d'abonnement : la caisse ne lui est jamais proposée (décision de l'éditeur).
- Un cabinet vend des services (missions) à ses clients, qui sont presque tous des professionnels. Il n'a ni comptoir, ni stock, ni achat de marchandises, ni activité réglementée de vente. Son panneau d'établissement ne garde que ce qui sert à facturer et à encaisser des honoraires.
- La loi garde une part de la « caisse sécurisée » : le registre signé des factures, avoirs, paiements et événements, et les clôtures automatiques. Un cabinet qui a des clients particuliers (foyer fiscal d'un dirigeant, missions de déclaration de revenus) enregistre dans PILIQI des paiements de non-assujettis, ce qui le fait entrer dans le champ du CGI, art. 286, I, 3° bis, quel que soit le mode de paiement. On retire donc la caisse (comptoir, ticket, caisse personnelle, fond, comptage, ticket Z à la main), jamais le registre ni les clôtures automatiques. Le détail de ce registre sans caisse est celui que le lot W27 écrit pour tout établissement sans caisse.
- Ce lot ne touche que les établissements du cabinet lui-même. Ce que le cabinet lit chez ses clients dans un dossier (clôtures de caisse, journées de caisse, état du stock, comptages et casses, « Ventes et achats », écrans E19.13, N14.2, N19.1) reste tel quel : la caisse et le stock d'un client restent des pièces à lire.
- Il y a 50 fonctions étudiées dans le fichier JSON : 17 « garder », 16 « adapter » et 17 « ne pas proposer ».

## 2. Ce que dit la loi

Sources lues pour ce lot, et comment :

- Ordonnance n° 45-2138 du 19/09/1945, art. 2, 22 et 24 : lus, version en vigueur au 10/01/2022 (dernière mise à jour du texte au 06/11/2020), copie publiée par le ministère de l'Enseignement supérieur ; Légifrance refuse la lecture automatique. Copie : `sources/ord45/ordonnance-45-2138.txt`, lignes 34 à 60 et 632 à 727. Les art. 22 et 24 se relisent dans leur version en vigueur avant le lot du code.
- Norme professionnelle sur les activités commerciales et les actes d'intermédiaire, agréée par l'arrêté du 12/03/2021 (JO du 02/05/2021) : lue par une source seconde seulement (WebLex, 07/05/2021), le texte de la norme n'ayant pas été lu.
- CGI, art. 286, I, 3° bis, et BOFiP BOI-TVA-DECLA-30-10-30, § 10, 25, 30, 35 et 40 : lus, dans la copie déjà téléchargée par le lot W27 (`W27/sources/bofip-10691.txt`, à jour de l'actualité du 25/03/2026).
- Code monétaire et financier, L. 112-6 et D. 112-3 (paiement en espèces jusqu'à 1 000 € pour un débiteur domicilié en France ou qui agit pour son activité) : source seconde (réponses ministérielles, fiches publiques), le texte n'ayant pas été relu sur Légifrance.
- Code pénal, R. 642-3 (refuser des billets ou des pièces qui ont cours légal est une contravention de la 2e classe, sauf motif légitime) : source seconde, non relu sur Légifrance.
- Décret n° 2012-432 du 30/03/2012 (code de déontologie, art. 141 à 169), art. 151, 154, 163 et 168 : repris des règles de PILIQI, non relu (Légifrance et la copie trouvée refusent la lecture automatique).

Ce qui en sort pour les fonctions de PILIQI :

1. Activité commerciale (ord. 45-2138, art. 22, 3e alinéa) : l'expertise comptable est incompatible avec toute activité commerciale ou tout acte d'intermédiaire, sauf s'il est accessoire et ne met en péril ni l'exercice de la profession, ni l'indépendance, ni la déontologie. La norme de 2021 dit « accessoire » : connexe ou complémentaire à la profession, qui la prolonge ou répond à un besoin du client ; elle demande un contrat qui prévoit à l'avance une rémunération propre, une assurance qui couvre ces actes et une analyse des risques pour l'indépendance. L'achat-revente de marchandises, la restauration, l'hébergement, les chantiers, la location de biens ou le rachat d'objets d'occasion ne sont pas interdits mot pour mot, mais n'ont pas de lien avec la profession : ne pas les proposer est un choix du produit, que la loi appuie.
2. Fonds des clients (art. 22, 4e alinéa) : le cabinet ne reçoit, ne garde ni ne remet des fonds pour ses clients, sauf le paiement de leurs dettes ou le recouvrement de leurs créances par le compte bancaire du client, sous mandat. Il n'y a donc chez lui ni dépôt de garantie, ni encaissement pour un tiers. Ses propres honoraires, eux, s'encaissent normalement.
3. Intérêts dans l'entreprise (art. 22, 5e alinéa) : il est interdit de faire des travaux d'expertise comptable, de révision ou de comptabilité pour une entreprise où le cabinet a des intérêts substantiels. Un « dossier » du cabinet à son propre SIREN, avec signataire, visa ou attestation, serait donc trompeur. La comptabilité du cabinet se tient comme celle de toute société, dans l'espace de sa société.
4. Honoraires (art. 24) : ils sont convenus par écrit avec le client, librement et avant la mission. Dans PILIQI, c'est la lettre de mission (décret 2012-432, art. 151), qui joue donc le rôle d'un devis. Les « honoraires complémentaires » de l'art. 24 s'ajoutent aux honoraires de diligence et dépendent de la réalisation d'un objectif fixé à l'avance (honoraires de résultat). Ils sont permis, mais jamais pour la révision, l'attestation ou la tenue des comptes (art. 2, 1er et 2e alinéas), ni pour une mission qui sert à fixer l'assiette fiscale ou sociale du client. Un travail en plus, convenu par écrit, reste un honoraire de diligence et se facture toujours. Les règles de PILIQI ne font pas cette différence : production-comptable-du-cabinet.md:28 et equipe-du-cabinet.md:67 parlent d'« honoraires complémentaires » sans dire s'il s'agit de résultat ou de travail en plus, ni poser cette limite.
5. Caisse sécurisée (CGI, art. 286, I, 3° bis ; BOFiP, § 10 et 40) :
   - Un cabinet dont tous les clients sont des professionnels est hors du champ.
   - Dès qu'il enregistre le paiement d'un particulier (foyer fiscal d'un dirigeant, missions-du-cabinet.md:46), il y entre, quel que soit le mode : virement, prélèvement ou chèque compris.
   - Un logiciel de facturation qui suit ces encaissements doit être sécurisé ; seule sa fonction d'encaissement l'est.
   - La tolérance du § 35 (tout paiement par un établissement de crédit) ne vaut pas avec un autre mode, ni avec un prestataire qui n'est pas un établissement de crédit.
   - Le registre signé et les clôtures automatiques restent donc pour tout établissement du cabinet, comme pour tout établissement (caisse-et-clotures.md:17), sans caisse.
6. Espèces (CMF, L. 112-6 et D. 112-3 ; C. pén., R. 642-3) : un cabinet peut recevoir des espèces pour ses honoraires, jusqu'à 1 000 € par paiement pour un débiteur domicilié en France. Refuser les espèces sans motif légitime est une contravention. PILIQI ne doit donc pas les interdire. Il les note sans caisse (question Q1).

## 3. Les fonctions une par une

« Garder » : la fonction reste telle quelle. « Adapter » : elle reste, changée comme dit. « Ne pas proposer » : ni entrée de menu, ni bouton, ni case, et la base refuse la donnée ; ce que la loi demande encore est dit.

### Vente au comptoir et caisse

- Caisse (comptoir), caisse personnelle, fond de caisse, comptage, vente en attente, tables, impression du ticket, « Les caisses » (relevés), « Réglages de la caisse » : ne pas proposer. Il n'y a ni entrée « Caisse », ni « Les caisses » dans l'établissement et dans l'espace de la société, ni « Réglages de la caisse ». La base refuse une caisse, un relevé ou un ticket dans un établissement d'un cabinet (caisse-et-clotures.md:17 et :18).
- Tickets, et ticket transformé en facture : ne pas proposer. Une mission se facture toujours : la facture d'honoraires est une facture ordinaire de la série FAC (production-comptable-du-cabinet.md:29).
- Registre sécurisé et clôtures (« Caisse sécurisée », « Clôtures de caisse ») : adapter. Le registre signé garde ses séquences des factures, avoirs, paiements et événements. Les clôtures du jour, du mois et de l'année se font d'elles-mêmes à minuit et se lisent, sans comptage, sans clôture à la main et sans ticket Z à imprimer. Les deux pages restent en lecture, sous le nom que le lot W27 donne à un établissement sans caisse, avec l'attestation de l'éditeur. Raison : CGI, art. 286, I, 3° bis, pour les paiements des clients particuliers.
- Paiement en espèces : adapter (question Q1). Aujourd'hui, une espèce exige la caisse personnelle ouverte de qui la note (caisse-et-clotures.md:119), ce qui est impossible sans caisse. Recommandé : l'espèce se note sur la facture, comme un chèque, dans la limite légale, et entre dans la clôture automatique du jour, sans fond ni comptage.

### Documents de vente

- Factures d'honoraires : garder. Elles portent la mention de l'Ordre, le numéro d'inscription et l'assureur (production-comptable-du-cabinet.md:29), partent par la plateforme agréée (cabinets.md:28) et naissent préremplies de « Honoraires à facturer » (production-comptable-du-cabinet.md:28). Le logo et les lignes exonérées avec leur motif restent.
- Devis : ne pas proposer (question Q2). La lettre de mission du dossier fixe les honoraires par écrit avant la mission (ord. 45-2138, art. 24 ; décret 2012-432, art. 151). Un devis serait un second accord, qui ne remplace pas la lettre de mission. Pour un client particulier, le médiateur de la consommation va sur sa lettre de mission, comme il va aujourd'hui au pied d'un devis (devis.md:32).
- Acomptes : adapter (selon Q2). Un acompte désigne toujours le devis qu'il paie (documents-de-vente.md:109). Sans devis, la « provision sur honoraires » d'un cabinet désigne la lettre de mission du dossier, se propose dans « Honoraires à facturer » et donne une facture d'acompte (un reçu d'acompte à un particulier) que la facture de la période déduit.
- Avoirs : garder, sans bon d'avoir de comptoir. L'avoir reste en crédit ou se rembourse (paiements-et-avoirs.md:60).
- Paiements et relances : garder. Une facture impayée se relance comme toute facture. Aucun geste ne lie un accès ou une remise au paiement (cabinets.md:71). Le prélèvement des honoraires se fait hors de PILIQI et se note au mode « prélèvement » (production-comptable-du-cabinet.md:30).
- Factures récurrentes : ne pas proposer. « Honoraires à facturer » propose déjà, depuis chaque lettre de mission signée, le forfait de chaque période : une facture récurrente facturerait deux fois.
- Débours : garder (frais de greffe, d'annonce légale ou de formalité avancés pour le client, refacturés sans TVA).
- Ventes hors de France : garder, pour les services seulement (prestation à un professionnel d'un autre pays de l'Union, autoliquidée par lui) ; jamais de livraison de biens.
- Remise de fidélité, variantes, bon de livraison : ne pas proposer (ventes d'articles au comptoir).

### Activités réglementées

- Les six cases d'activité (« Revente d'articles », « Objets d'occasion », « Restauration », « Hébergement », « Chantiers », « Location ») : ne pas proposer (question Q5). La création d'un établissement du cabinet n'en montre aucune, « La société » dit « Aucune activité », et la base refuse toute activité dans une société de type cabinet. Aucune n'a de lien avec la profession, et la location ferait garder au cabinet des fonds pour un tiers (dépôts de garantie), ce que l'art. 22, 4e alinéa, exclut.
- Avec elles disparaît ce qu'elles ouvrent : chantiers, location, hébergement, restauration, livre de police et objets d'occasion (ne pas proposer).
- Stock et achats de marchandises (produits suivis, factures d'achat de marchandises, avoirs fournisseur, inventaire, fiches de comptage et de casse, bon de commande, alertes de stock, quantités proposées depuis le stock bas) : ne pas proposer. Un établissement sans « Revente d'articles » ne les a déjà pas (activites-et-limites.md:44, achats-et-stock.md:21).

### Catalogue, clients, fournisseurs

- Produits et articles fabriqués : ne pas proposer. Un cabinet ne fabrique ni ne prépare de bien : l'entrée « Produits » et l'autorisation « Articles fabriqués : créer et modifier » (comptes-et-equipe.md:60) ne se montrent pas.
- Services : adapter. Ce sont les missions du cabinet (tenue, révision, présentation des comptes, paie, juridique, conseil, déclaration de revenus). La fiche d'un service d'un établissement du cabinet porte « Prestation immatérielle » cochée d'office (catalogue.md:57 nomme l'expertise comptable), sans unité de stock. « Honoraires à facturer » choisit le service de chaque ligne.
- Clients : adapter. La fiche naît du dossier, depuis sa lettre de mission (cabinets.md:26, equipe-du-cabinet.md:65). « Nouveau client » propose d'abord « Depuis un dossier » ; la saisie à la main reste possible pour un client qui n'est pas sur PILIQI.
- Fournisseurs (espace de la société) : adapter. Les fiches servent aux charges et aux factures reçues. Les colonnes d'achats validés et d'avoirs fournisseur par établissement sont vides pour un cabinet, qui n'a pas de facture d'achat : la page ne les montre pas.
- « Achats et dépenses » (espace de la société) : ne pas proposer. Un cabinet n'a pas de facture d'achat (activites-et-limites.md:44), et cet écran ne serait plus qu'une copie de « Charges ».

### Paiement, facture électronique, charges, TVA, trésorerie

- Paiement en ligne (lien Stripe) : garder, dans la Complète. Ce sont les honoraires du cabinet, pas les fonds d'un client. Le lien se crée par qui peut encaisser (integrations-et-paiement-en-ligne.md:34).
- Facture électronique et factures reçues : garder. Le cabinet émet et reçoit par la plateforme (facture-electronique.md:14). « Factures d'achat » est réduite à son onglet « Reçues » (ecrans.md:101). Une facture de frais s'importe en charge dans l'Étendue et la Complète.
- E-reporting : garder (paiements des clients particuliers, services hors de France).
- Charges, notes de frais et indemnités kilométriques : garder dans l'Étendue et la Complète (charges-et-tva.md:12). Les indemnités kilométriques servent beaucoup aux collaborateurs qui vont chez les clients. Un membre dépose ses notes de frais si le propriétaire lui coche « Charges : déposer mes notes de frais » dans l'établissement (comptes-et-equipe.md:59). Le propriétaire valide, faute de comptable lié (charges-et-tva.md:17).
- TVA : garder (Étendue et Complète). Le cabinet note sa propre CA3, déposée hors de PILIQI.
- Trésorerie et banque : adapter. Sans caisse, la ligne « espèces des caisses » (comptabilite-cloture-banque-et-tresorerie.md:49) devient les espèces notées et pas encore remises en banque, ou disparaît selon Q1.

### Comptabilité, paie, associés

- Comptabilité du cabinet lui-même : adapter (question Q4).
  - Aucun cabinet ne peut être lié à un cabinet ni déclarer d'expert-comptable (cabinets.md:41 et :74). Seul le propriétaire entre dans l'espace de la société (ecrans.md:102). C'est donc lui qui tient la comptabilité, dans la Complète, et personne d'autre aujourd'hui.
  - Le choix de la tenue ne montre pas « Tenue par mon cabinet ». « Tenue hors de PILIQI par mon expert-comptable » se dit « Tenue hors de PILIQI » (comptabilite.md:13 et :15).
  - Un dossier au propre SIREN du cabinet est refusé (art. 22, 5e alinéa).
- Rémunérations, associés et dividendes : garder. Le cabinet a des salariés et des associés comme toute société ; il dépose ses pièces de paie et note ses DSN lui-même.
- Clôture de l'exercice, FEC, immobilisations, lettrage, banque : garder, dans la Complète, par le propriétaire.

### Équipe, comptes, sécurité

- Équipe de l'établissement et autorisations : adapter.
  - Un cabinet n'a que son propriétaire et ses membres (equipe-du-cabinet.md:15).
  - La fenêtre des autorisations d'un établissement du cabinet ne montre que celles qui y ont un objet : clients, factures, avoirs, paiements, relances, services, factures reçues, notes de frais, téléchargements.
  - Elle ne montre jamais les autorisations de caisse (ouvrir, fermer, voir les relevés, fond de caisse), la vente sans stock, le bon d'avoir, la famille « articles », les articles fabriqués ni les postes reconnus.
  - Rien n'est précoché.
- Vendeurs et « Je vends moi-même ici » : adapter (question Q3). Il n'y a pas de vendeur dans un cabinet. La case du propriétaire (comptes-et-equipe.md:33) lui donne les autorisations de facturation, sans caisse personnelle. Le tableau des vendeurs (tableau-de-bord.md:13) ne se montre pas dans un établissement du cabinet.
- Postes reconnus : ne pas proposer.
  - Un poste reconnu ne sert qu'aux comptes dont le mot de passe est encore l'identifiant. Or un membre du cabinet n'ouvre jamais son compte avec son identifiant (connexion-et-securite.md:74), et le propriétaire a toujours son mot de passe.
  - La page « Postes reconnus » d'un établissement du cabinet ne sert donc à personne.
  - L'« À faire » de l'écran N25.2 (« 1 compte a encore son identifiant pour mot de passe : il n'ouvre son compte que depuis un poste reconnu de l'établissement ») contredit cette règle et se retire.
- Journal d'audit : garder (dans l'espace du cabinet, au propriétaire).
- Données personnelles : garder (espace du cabinet ; dans l'établissement, les demandes des clients particuliers ; donnees-personnelles.md:20).

### Abonnement

- Formule et options : adapter.
  - Le cabinet choisit sa formule dans l'espace du cabinet (abonnements-formules.md:27).
  - L'option « Caisses » du lot W27 ne s'y montre jamais : pas de ligne, pas de compteur, et la base refuse une caisse.
  - La fenêtre « Changer votre formule et vos options » d'un cabinet dit ce que chaque formule lui apporte : « facturer vos honoraires, encaisser, facture électronique, équipe et établissements », jamais « vendre, encaisser, acheter et stocker ».
  - L'Essentielle n'ajoute que les devis en ligne et un compte compris (abonnements-formules.md:19 et :21). Sans devis, pour un cabinet, elle coûte 25 € HT quand la Simple avec un compte en plus en coûte 18 € (question Q2).
  - Les autres options restent : établissement en plus, comptes (chaque membre compte, abonnements-formules.md:37) et factures en plus.
- Page publique des abonnements et page « Cabinets d'expertise comptable » (SP6) : adapter.
  - Ces pages ne servent qu'à montrer ; le vrai choix se fait dans l'espace du cabinet.
  - SP6 dit en une phrase qu'un cabinet facture ses honoraires sans caisse.
  - La page des formules dit que l'option « Caisses » ne concerne pas les cabinets.

### Tableau de bord, « À faire », cloche, téléchargements, départ

- Tableau de bord de l'établissement du cabinet (écran N26.1) : adapter.
  - Il retire « Panier moyen », la carte « Caisses », le compte des tickets et le bouton « Nouveau devis ».
  - Il montre « Honoraires facturés » (jour, semaine, mois, année, avoirs déduits), « Encaissé », « À encaisser » et « En retard ».
  - Son bouton est « Nouvelle facture ».
- Chiffres clés et graphiques : adapter. Seuls restent ceux qui comptent les factures : chiffre d'affaires HT par mois, encaissé, à encaisser, meilleurs clients pour qui voit les fiches. Ceux des tickets, des heures, des produits, du stock et de la marge ne se montrent pas. La rentabilité par dossier reste dans l'espace du cabinet (equipe-du-cabinet.md:43).
- « À faire » : adapter. On retire ce qui touche la caisse, le stock et les postes reconnus. On garde les factures en retard, les brouillons, les avoirs non utilisés, la facture électronique et la vérification. Le bloc « Votre société » de l'accueil du cabinet reste (tableau-de-bord.md:90).
- Cloche : garder.
- Téléchargement des documents par période : garder (factures, avoirs, paiements, registre et clôtures ; jamais de tickets).
- Export complet et départ : garder (outillage.md:76 nomme déjà le cabinet).

### Espace du cabinet (REF-11)

- Toutes ses entrées restent : Accueil, Dossiers, Portefeuille, Juridique, Échéancier, Messagerie, la liste des dossiers et « Nouveau dossier », Membres et équipes, Identité du cabinet, Vérification, Télécharger les documents, Honoraires à facturer, Mon temps, Journal d'audit, Données personnelles, Abonnement, Assistance de PILIQI, Veille et mises à jour, Journal des dossiers.
- « Abonnement » s'adapte (ci-dessus). « Honoraires à facturer » s'adapte à l'art. 24 : un honoraire de résultat (lié à un objectif) ne se propose pas sur une mission comptable ou déclarative ; un travail en plus, convenu par écrit, se propose toujours.

### Ce que le cabinet lit chez ses clients

- Garder, sans aucun changement : « Ventes et achats » d'un dossier (clôtures de caisse, journées de caisse, tickets réunis par clôture, état du stock à une date, comptages et casses), l'onglet « TVA » et le reste du dossier (cabinet-hors-des-etablissements.md:15 et :18, isolation-cabinets.md:23). « Jamais de caisse » ne vaut que pour les établissements du cabinet lui-même.

## 4. Les écrans, espace par espace

### Panneau d'un établissement du cabinet (menu de REF-13)

| Entrée d'aujourd'hui | Décision |
|---|---|
| Tableau de bord | adapter (honoraires, encaissé, à encaisser ; ni ticket, ni panier, ni caisse) |
| La société | garder (type « Cabinet d'expertise comptable », code d'activité, « Aucune activité ») |
| Caisse | ne pas proposer |
| Clients | adapter (« Depuis un dossier » d'abord) |
| Devis | ne pas proposer (Q2) |
| Factures | garder |
| Avoirs | garder |
| Paiements | garder (espèces sans caisse, Q1) |
| Les caisses | ne pas proposer |
| Clôtures de caisse | adapter (clôtures automatiques en lecture, nom du lot W27) |
| E-reporting | garder |
| Caisse sécurisée | adapter (registre et attestation, nom du lot W27) |
| Télécharger les documents | garder |
| Produits | ne pas proposer |
| Services | adapter (missions, « Prestation immatérielle » cochée d'office) |
| Factures d'achat (onglet « Reçues ») | garder |
| Coordonnées | garder |
| Équipe de l'établissement | adapter (propriétaire et membres, autorisations sans caisse) |
| Postes reconnus | ne pas proposer |
| Factures et devis (réglages) | adapter : « Factures » (échéance, mentions de l'Ordre, assureur, relances), sans réglage de devis |
| Relances | garder |
| Réglages de la caisse | ne pas proposer |
| Données personnelles | garder |
| Paiement en ligne | garder (Complète) |

Menu cible : Tableau de bord · La société · Ventes (Clients, Factures, Avoirs, Paiements, Clôtures, E-reporting, Registre, Télécharger les documents) · Catalogue (Services) · Achats (Factures d'achat, « Reçues ») · Paramètres (Coordonnées, Équipe de l'établissement, Factures, Relances, Données personnelles, Paiement en ligne).

### Espace de la société du cabinet (menu de REF-14)

| Entrée d'aujourd'hui | Décision |
|---|---|
| Tableau de bord | adapter (sans « Les caisses » ; retirer l'« À faire » du poste reconnu de N25.2) |
| Comptes | garder (membres, « Transmettre la propriété ») |
| Établissements | adapter (création sans case d'activité et sans proposition de caisse) |
| Paramètres fiscaux | garder |
| Les caisses | ne pas proposer |
| Ventes | garder |
| Recettes | garder |
| Achats et dépenses | ne pas proposer (pas de facture d'achat) |
| Fournisseurs | adapter (sans colonnes d'achats) |
| Charges | garder (Étendue, Complète) |
| TVA | garder (Étendue, Complète) |
| Facture électronique | garder |
| Télécharger les documents | garder |
| Banque | garder |
| Trésorerie | adapter (sans « espèces des caisses ») |
| Impôts et taxes | garder |
| Rémunérations | garder |
| Associés et dividendes | garder |
| Tenue de l'exercice | adapter (« Tenue dans PILIQI » ou « Tenue hors de PILIQI », Q4) |
| Écritures, Grand livre, Balance, Lettrage, Immobilisations, Clôture de l'exercice, Fichier des écritures | garder (Complète, propriétaire) |
| Intégrations | garder (Complète) |

Déjà absents et qui le restent : Cabinet comptable, Mon cabinet, le groupe « Avec votre cabinet », Stock et occasions, Livre de police.

### Espace du cabinet (menu de REF-11)

Toutes les entrées restent (partie 3, « Espace du cabinet »).

### Écrans de la maquette touchés (pour le lot de dessin)

- À redessiner, menu ou contenu :
  - REF-13 (`images-module-1d/REF-13-menu-proprietaire-panneau-du-cabinet.html`) ;
  - N26.1 (`images-module-26/N26.1-panneau-etablissement-cabinet-ou-il-facture-ses.html`) ;
  - NC3 (`images-module-1d/NC3-factures-d-achat-recues-cabinet.html`), son menu ;
  - E4.3 (`images-module-1d/images-module-04-E4.3-fiche-client-reprendre-l-identite.html`), son menu ;
  - REF-14, NC1, NC2 (`images-module-1d/`) ;
  - N25.2 (`images-module-26/N25.2-administration-societe-cabinet-vue-proprietaire.html`), son menu et son « À faire » ;
  - N26.22 (`images-module-26b/`) ;
  - R13.5 (`images-module-13/R13.5-etablissements-societe-du-cabinet.html`) : « coche les activités qu'il y veut » devient « sans activité » ;
  - R13.1, quatre écrans (`images-module-13/R13.1-*-societe-du-cabinet*.html`) ;
  - N24.1, la fenêtre « Changer votre formule et vos options » du cabinet et sa suite (`images-module-24/N24.1-fenetre-changer-votre-formule-vos-options-cabine*.html`) ;
  - SP6 (`site-public/SP6-cabinets.html`), une phrase.
- À retirer, les postes reconnus d'un établissement du cabinet : PR6 et ses trois copies (`images-module-2c/PR6-postes-reconnus-etablissement-cabinet.html` ; `images-module-1d/` : `images-module-2c-PR6-…`, `depart-images-module-2c-PR6-…`, `images-remises-p1-p2-PR6-…`) et les quatre écrans N2c du cabinet (`images-module-2c/N2c-*-etablissement-cabinet*.html`).
- À dessiner :
  - création d'un établissement du cabinet, sans case d'activité ni caisse ;
  - validation du cabinet, sans proposition de caisse ;
  - paiement en espèces noté sur une facture sans caisse (selon Q1) ;
  - fiche d'un service du cabinet ;
  - pages des clôtures et du registre d'un établissement du cabinet (avec le lot W27) ;
  - autorisations d'un membre dans « Équipe de l'établissement » du cabinet ;
  - « Nouveau client · Depuis un dossier ».
- Données fixes (`en-cours/donnees-fixes-des-images.md`) : CAB et LY7 sans activité (déjà) ; la case de Claire D. à CAB selon Q3.

## 5. Règles à changer (textes proposés)

Chaque ligne donne l'endroit, puis le texte proposé, court, avec sa marque. « Selon Qn » : le texte suit l'option a de la question n et change avec la réponse.

Caisse et validation
1. `caisse-et-clotures.md:17` : à la fin, ajouter « Un établissement d'un cabinet d'expertise comptable n'a jamais de caisse, ni caisse personnelle, ni ticket, ni comptage, ni ticket Z à imprimer : il garde le registre signé de ses factures, avoirs, paiements et événements et ses clôtures automatiques, comme tout établissement sans caisse ; la base refuse toute caisse dans un établissement d'un cabinet (décision de l'éditeur, précisée par Claude, option recommandée). » Le reste de la ligne suit le lot W27.
2. `caisse-et-clotures.md:18` : « … une caisse personnelle à son nom, jamais dans un établissement d'un cabinet (décision de l'éditeur). »
3. `inscription-et-verification.md:67` : ajouter « À la validation d'un cabinet, à la création ou à la réouverture d'un de ses établissements et dans « Changer votre formule et vos options », la case « Caisse au comptoir » ne se montre pas, ni l'« À faire » « n'a pas de caisse », ni « Activer la caisse » (décision de l'éditeur, précisée par Claude, option recommandée). »
4. `caisse-et-clotures.md:119` (selon Q1) : ajouter « Dans un établissement d'un cabinet, un paiement en espèces se note sur la facture, sans caisse, et entre dans la clôture automatique du jour (décision de Claude, option recommandée). »
5. `comptabilite-cloture-banque-et-tresorerie.md:49` (selon Q1) : ajouter « Dans un cabinet, la ligne des espèces des caisses devient « Espèces notées, non remises en banque » (décision de Claude, option recommandée). »
6. `societe-et-etablissements.md:96` : « Chacun garde sa caisse quand il en a une (jamais dans un cabinet), ses stocks… (décision de l'éditeur). »
7. `inscription-et-verification.md:72` : « Factures et mentions, registre sécurisé, clôtures, e-reporting et archivage valent pour tout établissement, cabinet compris ; un cabinet n'a jamais de caisse (décision de l'éditeur, précisée par Claude, option recommandée). »

Activités et menus
8. `cabinets.md:24` (selon Q5) : « … y facture ses honoraires avec le même moteur que toute vente de PILIQI (numérotation, calcul ligne par ligne, avoirs, paiements, relances, registre sécurisé et clôtures automatiques, facture électronique), sans aucune activité et jamais de caisse (décision de l'éditeur, précisée par Claude, option recommandée). »
9. `inscription-et-verification.md:71` (selon Q5) : même changement (« sans aucune activité et jamais de caisse »).
10. `activites-et-limites.md:18` (selon Q5) : ajouter « Un établissement d'un cabinet d'expertise comptable n'a aucune activité : sa création ne montre aucune case, et la base refuse toute activité dans une société de ce type (décision de Claude, option recommandée). »
11. `activites-et-limites.md:34` (selon Q2 pour les devis) : ajouter « Un établissement d'un cabinet n'a ni caisse, ni ticket, ni article fabriqué, ni devis, ni facture récurrente, ni remise de fidélité, ni poste reconnu (décision de l'éditeur, précisée par Claude, option recommandée). »
12. `ecrans.md:101` (selon Q2 pour « Devis ») : retirer « « Les caisses » » pour un cabinet : « … celui d'un cabinet n'a ni « Caisse », ni « Les caisses », ni « Réglages de la caisse », ni « Devis », ni « Produits », ni « Postes reconnus » (décision de l'éditeur, précisée par Claude, option recommandée). »
13. `ecrans.md:102` : ajouter « … ni « Les caisses », ni « Achats et dépenses » (décision de l'éditeur, précisée par Claude, option recommandée). »

Équipe et clients
14. `cabinets.md:25` (selon Q3) : « Y facturent son propriétaire, là où il coche « J'émets les factures d'honoraires ici », et les membres du cabinet à qui il y coche les autorisations de facturation ; aucun compte d'un cabinet ne vend jamais chez un client (décision de Claude, option recommandée). »
15. `comptes-et-equipe.md:33` (selon Q3) : ajouter « Dans un établissement d'un cabinet, la case se dit « J'émets les factures d'honoraires ici » et ne donne aucune caisse personnelle (décision de Claude, option recommandée). »
16. `equipe-du-cabinet.md:15` : ajouter « Dans un établissement du cabinet, la fenêtre des autorisations ne montre que celles qui y ont un objet (clients, factures, avoirs, paiements, relances, services, factures reçues, notes de frais, téléchargements), jamais celles de la caisse, de la vente sans stock, du bon d'avoir, des articles fabriqués ni des postes reconnus (décision de Claude, option recommandée). »
17. `connexion-et-securite.md:76` : ajouter « Un établissement d'un cabinet n'a pas de postes reconnus (décision de Claude, option recommandée). »
18. `cabinets.md:26` : ajouter « Dans un établissement du cabinet, « Nouveau client » propose d'abord « Depuis un dossier » (décision de Claude, option recommandée). »
19. `catalogue.md:89` : ajouter « Dans la société d'un cabinet, la page « Fournisseurs » ne montre pas les colonnes des achats validés et des avoirs fournisseur (décision de Claude, option recommandée). »
20. `catalogue.md:57` : ajouter « Dans un établissement d'un cabinet, « Prestation immatérielle » est cochée d'office (décision de Claude, option recommandée). »

Documents et honoraires
21. `devis.md:32` (selon Q2) : « Un cabinet n'a pas de devis : le médiateur de la consommation s'imprime sur la lettre de mission d'un client particulier (décision de Claude, option recommandée). »
22. `documents-de-vente.md:109` (selon Q2) : ajouter « Dans un établissement d'un cabinet, un acompte (provision sur honoraires) désigne la lettre de mission du dossier au lieu d'un devis (décision de Claude, option recommandée). »
23. `abonnements-formules.md:24` : « … les factures récurrentes sont dans chaque formule, hors un établissement d'un cabinet, où « Honoraires à facturer » les remplace (décision de Claude, option recommandée). »
24. `production-comptable-du-cabinet.md:28` et `equipe-du-cabinet.md:67` : « Un honoraire de résultat (honoraire complémentaire lié à la réalisation d'un objectif fixé à l'avance) ne se propose ni ne se facture sur une mission de tenue, de révision ou d'attestation des comptes, ni sur une mission qui fixe l'assiette fiscale ou sociale du client ; un travail en plus, convenu par écrit, se facture toujours (ordonnance n° 45-2138, art. 24) (décision de Claude, option recommandée). »

Abonnement
25. `abonnements-formules.md:27` : ajouter « Un cabinet n'a jamais l'option « Caisses » ; sa fenêtre « Changer votre formule et vos options » dit ce que chaque formule apporte à un cabinet (décision de l'éditeur, précisée par Claude, option recommandée). » et, selon Q2, « Un cabinet choisit entre la Simple, l'Étendue et la Complète ; l'Essentielle ne lui est pas proposée (décision de Claude, option recommandée). »
26. `abonnements-formules.md:33` : à l'option « Caisses » écrite par le lot W27, ajouter « jamais pour un cabinet d'expertise comptable (décision de l'éditeur). »

Tableau de bord et comptabilité
27. `tableau-de-bord.md:17` : ajouter « Le tableau de bord d'un établissement du cabinet montre les honoraires facturés, encaissés, à encaisser et en retard, avec « Nouvelle facture » ; ni ticket, ni panier moyen, ni carte « Caisses » ; son « À faire » n'a aucune entrée de caisse, de stock ni de poste reconnu (décision de l'éditeur, précisée par Claude, option recommandée). »
28. `tableau-de-bord.md:84` : ajouter « Dans un établissement d'un cabinet, seuls les chiffres et graphiques des factures se montrent (décision de Claude, option recommandée). »
29. `comptabilite.md:15` (selon Q4) : ajouter « Dans un cabinet, la tenue se choisit entre « Tenue dans PILIQI » et « Tenue hors de PILIQI », par le propriétaire seul ; un dossier au SIREN du cabinet est refusé (ordonnance n° 45-2138, art. 22) (décision de Claude, option recommandée). »

## 6. Questions à l'éditeur

Q1. Paiement en espèces dans un établissement du cabinet, qui n'a pas de caisse.
- a (recommandée) : l'espèce se note sur la facture, comme un chèque, dans la limite légale de 1 000 € pour un client domicilié en France, et entre dans la clôture automatique du jour, sans fond ni comptage.
- b : PILIQI ne propose pas le mode « Espèces » au cabinet.
- c : seul le propriétaire note une espèce, avec un motif écrit.
- Pourquoi a : refuser les espèces sans motif est une contravention (C. pén., R. 642-3), et une espèce notée sur la facture garde le registre et la clôture que demande la loi (CGI, art. 286, I, 3° bis) ; c'est aussi ce que propose le lot W27 pour tout établissement sans caisse (« Sans caisse active » : une espèce se note depuis sa fiche, sous ses plafonds, et va dans « Hors des caisses » de la clôture du jour) ; à aligner sur la version que l'éditeur acceptera.

Q2. Devis du cabinet, et l'Essentielle.
- a (recommandée) : pas de devis dans un établissement du cabinet, car la lettre de mission tient lieu d'accord écrit sur les honoraires ; une provision sur honoraires (acompte) désigne alors la lettre de mission, au lieu d'un devis. L'Essentielle, qui n'ajoute que les devis en ligne, ne se propose pas à un cabinet : il choisit entre la Simple, l'Étendue et la Complète.
- b : le devis reste, comme partout, et les quatre formules aussi.
- c : le devis reste, sous le nom « Proposition d'honoraires », et ne se transforme qu'en lettre de mission ; l'Essentielle reste.
- Pourquoi a : la loi veut les honoraires convenus par écrit avant la mission, ce que fait la lettre de mission (ord. 45-2138, art. 24 ; décret 2012-432, art. 151). Un devis en plus ferait deux accords, et l'Essentielle coûterait 25 € HT pour un compte que la Simple donne à 18 €.

Q3. La case « Je vends moi-même ici » dans un établissement du cabinet.
- a (recommandée) : elle se dit « J'émets les factures d'honoraires ici », avec les mêmes effets, sans caisse personnelle.
- b : elle garde son nom, comme partout.
- c : elle disparaît, et le propriétaire du cabinet facture d'office dans chacun de ses établissements.
- Pourquoi a : un cabinet ne « vend » pas au comptoir. Le nouveau nom dit ce qu'il fait, sans changer la règle qui vaut partout : le propriétaire ne facture que là où il l'a choisi.

Q4. Qui tient la comptabilité du cabinet lui-même.
- a (recommandée) : le propriétaire seul, comme aujourd'hui, dans l'espace de la société. La tenue se choisit entre « Tenue dans PILIQI » et « Tenue hors de PILIQI », et un dossier au SIREN du cabinet est refusé.
- b : le propriétaire peut ouvrir la comptabilité de la société du cabinet à un ou deux membres, par une autorisation « Comptabilité du cabinet : tenir » ; ce serait la seule entrée d'un membre dans l'espace de la société.
- c : un dossier interne au SIREN du cabinet, tenu par son équipe dans l'espace du cabinet.
- Pourquoi a : l'espace de la société d'un cabinet est au propriétaire seul (ecrans.md:102). Un dossier à son propre SIREN, avec signataire et attestation, irait contre l'art. 22, 5e alinéa, de l'ordonnance n° 45-2138 (travaux pour une entreprise où l'on a des intérêts). b est à prendre si l'éditeur veut servir les grands cabinets.

Q5. Les cases d'activité d'un établissement du cabinet.
- a (recommandée) : aucune case. La création n'en montre pas, et la base refuse toute activité dans un cabinet.
- b : seule « Revente d'articles » reste possible, pour une activité accessoire permise par la norme de l'Ordre (logiciels, ouvrages).
- c : les six cases comme aujourd'hui.
- Pourquoi a : aucune des six n'a de lien avec la profession. Une activité commerciale accessoire reste rare et encadrée (ord. 45-2138, art. 22 ; norme agréée par l'arrêté du 12/03/2021). Avec b, un cabinet retrouverait le stock, les achats de marchandises et les fournisseurs, donc une partie de ce que l'éditeur veut lui ôter.

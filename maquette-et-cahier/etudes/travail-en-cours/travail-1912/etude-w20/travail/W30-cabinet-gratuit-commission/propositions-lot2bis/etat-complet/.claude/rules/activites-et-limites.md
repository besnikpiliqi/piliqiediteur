---
paths:
  - "app/Domain/Tenancy/**"
  - "app/Filament/Societe/**"
  - "app/Filament/EspaceDeLaSociete.php"
  - "tests/Feature/Societe/**"
  - "tests/Feature/Tenancy/**"
  - "tests/Feature/Editeur/**"
  - "**/*{Societe,Etablissement,Siren,Siret,Sirene,Inpi,Courrier,Inscription,Verification,Etablissement,Cession,Fermeture,Reouverture,TypeActivite,Regime,Editeur,Activite,Naf,Territoire}*"
  - "**/*{Societe,Etablissement,Siren,Siret,Sirene,Inpi,Courrier,Inscription,Verification,Etablissement,Cession,Fermeture,Reouverture,TypeActivite,Regime,Editeur,Activite,Naf,Territoire}*/**"
---
# Activités et limites connues

Suite de « Société et établissements » (`societe-et-etablissements.md`), partagé le 15/12/2026 pour rester sous 40 000 caractères : les références à ce thème valent pour les deux fichiers. Décisions de l'éditeur : elles s'appliquent à tout le code ; une nouvelle décision de ce thème s'écrit ici, courte et claire, à la place de celle qu'elle change, sans la discussion qui l'a amenée.

## Décisions de l'éditeur

- Activités de l'établissement : six cases, proposées d'après le code d'activité de l'établissement, qui ouvrent ce que la loi demande en plus. Un établissement d'un cabinet d'expertise comptable n'en a aucune : ni l'inscription ni la création d'un établissement ne les montrent, et la base refuse toute activité dans une société de ce type (décision de Claude, option recommandée).
  - Elles se cochent à la création de l'établissement, puis par le propriétaire ou un administrateur autorisé à créer les établissements ; chaque changement s'inscrit au journal des événements de l'établissement et au journal d'audit ; une case ne se décoche plus dès qu'un document de l'établissement en dépend, ce que la base garantit.
    - Une case ne se décoche plus dès que l'établissement a, brouillons compris (décision de Claude, option recommandée) :
      - pour « Revente d'articles » : un produit suivi en stock, une facture d'achat, un avoir fournisseur ou un inventaire d'ouverture ;
      - pour « Objets d'occasion » : un livre de police ouvert ou une ligne du livre ;
      - pour « Restauration » : une ligne de vente « Sur place » ou « À emporter » ;
      - pour « Hébergement » : un séjour ou un état de la taxe de séjour ;
      - pour « Chantiers » : un chantier ;
      - pour « Location » : un contrat de location ou un dépôt de garantie.
  - Les six cases :
    - « Revente d'articles » : produits suivis en stock, nés d'une facture d'achat, d'un inventaire d'ouverture ou du livre de police, stock, achats de marchandises, avoirs fournisseur, inventaire, vente sans stock, barème, écran des fournisseurs (voir « Achats et stock ») ;
    - « Objets d'occasion », qui exige « Revente d'articles » (contrainte en base) : livre de police, rachats, dépôt-vente, TVA sur la marge (voir « Achats et stock ») ;
    - « Restauration » : « Sur place » ou « À emporter » sur chaque vente, deux taux par article (voir « Prix et TVA des ventes ») ;
    - « Hébergement » : nuitées, taxe de séjour, son état et son reversement (voir « Prix et TVA des ventes » et « Hébergement, chantiers et location ») ;
    - « Chantiers » : chantiers, factures de situation, retenue de garantie, autoliquidation de la sous-traitance, certification du client pour les taux de 10 % et 5,5 %, assurance obligatoire (voir « Prix et TVA des ventes » et « Hébergement, chantiers et location ») ;
    - « Location » : contrats de location à durée, dépôts de garantie reçus, rendus ou gardés, hors chiffre d'affaires et hors TVA (voir « Hébergement, chantiers et location » et « Caisse et clôtures »).
  - Ce qu'a tout établissement, sans case, hors ce que n'a jamais un cabinet (voir « Cabinets d'expertise comptable », « Ce que voit un cabinet ») (décision de Claude, option recommandée) :
    - services ; articles fabriqués ou préparés par l'entreprise, sans stock suivi (voir « Clients, produits, fournisseurs ») ;
    - devis (émis par « Émettre » dans le forfait ; « Envoyer par e-mail » et le lien du devis avec « Devis en ligne »), acomptes, factures, avoirs, paiements, relances ;
    - caisse sécurisée, caisses personnelles, clôtures et ticket Z ; débours ;
    - lignes exonérées avec leur motif, si la société en a déclaré ;
    - ventes hors de France, celles qui portent sur des biens dès qu'il vend des articles, achetés ou fabriqués ;
    - facture électronique et e-reporting ;
    - équipe, postes reconnus, téléchargements, archivage dix ans ;
    - charges avec la fonction « Charges » (voir « Abonnements · forfait et fonctions ») ; paiement d'une facture par un lien avec Stripe, dans le forfait, avec la commission de PILIQI (0,20 € HT par paiement en ligne réussi, sauf forfait propre ; voir « Commission du paiement en ligne »).
  - Les autorisations d'établissement se rangent en deux familles, « articles » et « commune », portées par le référentiel en base, et les services ont les leurs ; la famille « articles » n'existe que dans un établissement qui a coché « Revente d'articles », et « Livre de police : inscrire un rachat » que dans un établissement qui a coché « Objets d'occasion » ; décocher l'une de ces cases retire, dans le même geste, les autorisations qui n'y ont plus d'objet, ce que la base garantit.
  - Un établissement qui n'a pas coché « Revente d'articles » n'a ni produits suivis en stock, ni stock, ni achats de marchandises, ni avoirs fournisseur, ni inventaire d'ouverture, ni barème, ni vente sans stock, ni écran des fournisseurs ; la base refuse ses produits suivis en stock, factures d'achat, avoirs fournisseur et inventaires d'ouverture.

- Limites connues, dites à l'inscription ou à la création de l'établissement, d'après son code d'activité, ses activités ou son territoire :
  - feuilles de soins électroniques et tiers payant (santé, pharmacie) : dans le logiciel agréé SESAM-Vitale, que PILIQI ne remplace pas ; les recettes de l'Assurance maladie arrivent par la banque, où PILIQI les rapproche ;
  - taximètre : le taxi garde son taximètre et son imprimante, et enregistre ses courses dans PILIQI s'il le veut ;
  - tabac, jeux d'argent, presse, timbres et titres de transport vendus à un prix fixé par un tiers : à étudier, avec les textes, dans un lot à part ; d'ici là, un débit de tabac utilise PILIQI pour ses autres ventes ;
  - livres : leur prix est fixé par l'éditeur ou l'importateur, et le détaillant les vend entre 95 % et 100 % de ce prix (loi n° 81-766 du 10/08/1981) ; un produit coché « Prix imposé (livre) » n'a pas de barème (voir « Prix et TVA des ventes »), mais PILIQI ne contrôle pas cette fourchette (décision de Claude) ;
  - fiche individuelle de police des clients étrangers d'un établissement « Hébergement » : hors de PILIQI (sur papier ou dans le logiciel de réservation), tenue par les hôteliers, les villages et maisons familiales de vacances, les résidences et villages résidentiels de tourisme, les loueurs de meublés de tourisme et de chambres d'hôtes et les terrains de camping (CESEDA, R. 814-1) (décision de Claude) ;
  - planning des chambres et réservations d'un établissement « Hébergement » : hors de PILIQI (logiciel de gestion hôtelière ou gestionnaire de canaux) ; le séjour se saisit à l'arrivée ou à la facturation, et une réservation payée d'avance est un acompte (voir « Hébergement, chantiers et location », « Séjour en cours ») (décision de Claude, option recommandée) ;
  - location de logements (code d'activité 68.20) : la création d'un établissement de ce code ne propose pas « Location » et dit la limite ; un loueur de logements facture ses loyers en lignes exonérées, avec le motif « location d'un logement, hors hébergement », sans contrat ni dépôt de PILIQI ; le bail d'habitation (dépôt plafonné, restitution dans son délai, quittances, révision du loyer, régularisation des charges) n'est pas géré (décision de Claude, option recommandée) ;
  - octroi de mer en Guyane et à Mayotte ; du guichet unique OSS, codé au lot L45 (voir « Guichet unique OSS »), le régime hors Union, le régime de l'importation (IOSS), l'immatriculation dans un autre pays de l'Union, la vente à distance d'une société sortie du guichet, même après la dénonciation de son option, ou d'une société sans TVA en France (franchise en base, remboursement forfaitaire agricole, activité exonérée) au-delà du seuil, et la vente d'un moyen de transport neuf ou d'un bien monté ou installé dans un autre pays de l'Union (décision de Claude, option recommandée) ; règles propres aux discothèques et à la billetterie, qui utilisent la caisse commune ;
  - à Saint-Martin, à Saint-Barthélemy et à Saint-Pierre-et-Miquelon : la vente d'un bien livré droits acquittés dans un territoire de la TVA (le vendeur y devient importateur) ; le service électronique, de télécommunication ou de radiodiffusion vendu à un particulier d'un territoire de la TVA ; les droits de douane, droits de quai et taxes d'importation, ni calculés ni imprimés ; les déclarations des collectivités, que PILIQI prépare sans les transmettre ;
  - devis réglementés de certains métiers (déménagement, services à la personne, location de voiture, obsèques, perte d'autonomie, audioprothèse, optique, soins dentaires, chirurgie esthétique) : PILIQI n'imprime pas leurs mentions propres, hors celles du dépannage à domicile (voir « Documents de vente »), et le dit d'après le code d'activité : « PILIQI n'imprime pas les mentions propres au devis de votre métier : vérifiez-les avant d'envoyer un devis. » (décision de Claude) ;
  - signature électronique qualifiée d'un devis ; exceptions à l'interdiction de tout paiement avant sept jours d'un devis signé hors de l'établissement autres que l'intervention urgente (code de la consommation, L. 221-10) (décision de Claude) ;
  - document administratif électronique (DAE) des produits soumis à accise (alcools, tabacs, produits énergétiques) expédiés hors de France : il se fait hors de PILIQI, qui n'en note que la référence comme preuve (voir « Territoires et ventes hors de France », « Preuves d'export et de livraison ») (décision de Claude) ;
  - dépôt de l'état récapitulatif des ventes dans l'Union, que PILIQI prépare sans le déposer, déclaration statistique des échanges de biens (EMEBI) et ventes faites hors de PILIQI (voir « Territoires et ventes hors de France ») (décision de Claude) ;
  - location d'un moyen de transport de plus de trente jours, quatre-vingt-dix pour un bateau, à un client établi hors de France, et location avec option d'achat d'un véhicule (tolérance de 15 % du dépôt, BOI-TVA-BASE-10-10-10, § 30) : refusées (voir « Hébergement, chantiers et location », « Location ») (décision de Claude) ;
  - dans un établissement « Objets d'occasion », dits à la case et dans l'aide du livre de police : le registre des achats, ventes, réceptions et livraisons de qui détient de l'or, de l'argent ou du platine pour sa profession, et ses déclarations à la douane (code de commerce, L. 834-1 et L. 834-6) ; l'or d'investissement et la revente d'or ou de débris de métaux précieux à un affineur ; la vigilance contre le blanchiment des professions de l'article L. 561-2 du code monétaire et financier (identification, déclaration de soupçon, gel des avoirs), PILIQI gardant l'identité relevée au livre et les documents sans rien évaluer ni déclarer ; les véhicules d'occasion, les armes et munitions, le registre de l'organisateur d'une manifestation (code pénal, 321-7), la vérification d'un IMEI déclaré volé et le certificat qu'un acheteur d'une œuvre d'art ou d'un objet de collection peut demander ; une vente de 10 000 € ou plus d'un tel établissement fait dire, sans bloquer : « Vente de 10 000 € ou plus : vérifiez vos obligations contre le blanchiment (code monétaire et financier, L. 561-2). » (décision de Claude) ;
  - TVA des services achetés à l'étranger par une société qui ne fait que des opérations exonérées (voir « Identité et réglages communs ») ;
  - vente au poids, au volume ou à la longueur : les quantités restent entières, le vrac se vend en conditionnements (sachet de 250 g, bouteille), un produit par conditionnement ; les étiquettes de prix sont dans « Clients, produits, fournisseurs » (décision de Claude, option recommandée).

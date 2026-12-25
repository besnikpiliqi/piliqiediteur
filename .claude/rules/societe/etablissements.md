---
paths:
  - "app/Domain/Tenancy/**/OuvertureEtablissement*"
  - "app/Domain/Tenancy/**/FermetureEtablissement*"
  - "app/Domain/Tenancy/**/ReouvertureEtablissement*"
  - "app/Domain/Tenancy/**/CessionEtablissement*"
  - "app/Domain/Tenancy/**/PeriodeActivite*"
  - "app/Domain/Tenancy/**/SiretEtablissement*"
  - "app/Domain/Tenancy/**/Coordonnees*"
  - "app/Filament/Societe/**/Etablissements*"
  - "app/Filament/Societe/**/Coordonnees*"
  - "tests/**/EtablissementsSociete*"
  - "tests/**/Coordonnees*"
  - "tests/**/CessionEtablissement*"
  - "database/migrations/*_create_etablissements_table.php"
  - "database/migrations/*_create_periodes_activite_table.php"
  - "database/migrations/*_create_sirets_etablissements_table.php"
  - "app/Policies/SocietePolicy.php"
  - "tests/Feature/Societe/{CreerEtablissement,FermerEtRouvrir,Magasin}*"
---

# Établissements

Se lit avec `societe/etablissements.ecrans`.

Établissements de la société : ouverture par le SIRET, territoire, activités cochées, coordonnées, suspension, fermeture, réouverture et cession (fenêtre de cession et sortie du stock, ACS89-93) ; la lecture seule d'une société ou d'un établissement suspendu, fermé, résilié ou révoqué est dans commun/lecture-seule-et-fermeture ; bandeau « Suspendu par l'éditeur » d'un établissement.

## Boutons qui l’ouvrent

- « Établissements » (entrée de menu) : Propriétaire et chaque administrateur, de tous les établissements ou d’une sélection, sur les établissements de sa portée, chaque geste selon ses autorisations
- « Coordonnées (panneau de l’établissement) » (entrée de menu) : Responsable de l’établissement et comptes qui peuvent modifier ses coordonnées

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Créer l’établissement | A, E24.5 | Crée l’établissement sous le SIREN de la société, après son contrôle au répertoire Sirene ; son SIRET est réservé quand la société est validée. | `etablissements`, `periodes_activite`, `sirets_etablissements`, `verifications_societe`, `echanges_interfaces` | SOC43, SOC44, SOC28, INS53 |
| Changer de SIRET | A, C19.12, C3, E1.3, E19.10, E19.9, E24.5, E25.7, E9.12, F1.4, F19.1, N1.1, N1.2, N1.3, N19.10, N24.5, N9.12, R13.5 | La confirmation enregistre le nouveau SIRET du même établissement, contrôlé au répertoire Sirene ; l’ancien reste réservé et son adresse de réception est retirée, sa nouvelle adresse de réception inscrite le même jour. | `etablissements`, `sirets_etablissements`, `verifications_societe`, `echanges_interfaces`, `adresses_reception_pdp`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements` | SOC105, FEL25 |
| Fermer l’établissement | A, C19.12, C3, C5, E1.3, E19.10, E19.9, E24.5, E25.7, E9.12, F1.4, F19.1, N1.1, N1.2, N1.3, N19.10, N24.5, N9.12, R13.5 | Confirmé avec le mot de passe redemandé, ferme l’établissement, clôt sa période d’activité et ses journées en attente ; pour cessation, fait aussi les clôtures finales et l’archive signée. | `etablissements`, `periodes_activite`, `clotures_caisse`, `lignes_cloture`, `clotures_periodes`, `clotures_caisse_personnelles`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `archives_fiscales` | SOC22, CAC108, CAC109 |
| Céder l’établissement | A, C19.12, C3, E1.3, E19.10, E19.9, E24.5, E25.7, E9.12, F1.4, F19.1, N1.1, N1.2, N1.3, N19.10, N24.5, N9.12, R13.5 | Par le propriétaire seul, le nom de l’établissement retapé et le mot de passe redemandé, une fois la société validée, ferme l’établissement pour cession ; une tâche sort son stock au coût moyen, ses clôtures finales se font et son adresse de réception est retirée. | `etablissements`, `periodes_activite`, `mouvements_stock`, `produits`, `totaux_stock_jour`, `adresses_reception_pdp`, `clotures_caisse`, `lignes_cloture`, `clotures_periodes`, `clotures_caisse_personnelles`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `archives_fiscales`, `traces_evenements` | SOC26, SOC107, ACS93, FEL25 |
| Indiquer comme principal | A, C19.12, E19.10, E19.9, E24.5, E25.7, E9.12, F19.1, N1.1, N1.2, N1.3, N19.10, N24.5, R13.5 | Confirmé, fait de l’établissement le seul établissement principal de la société. | `etablissements` | SOC96 |
| Rouvrir l’établissement | A, E24.5, E25.7, N1.1, N1.2, N24.5 | Confirmé avec le mot de passe redemandé, rouvre l’établissement après son contrôle au répertoire Sirene et ouvre une période d’activité dans une société validée. | `etablissements`, `periodes_activite`, `verifications_societe`, `echanges_interfaces` | SOC22 |
| Enregistrer | A, C3, C5, N26.2, N26.20, N26.8, N9.12 | Enregistre la fiche ou les coordonnées de l’établissement. | `etablissements` | SOC96, SOC97 |
| Enregistrer les activités | A, C3, E1.3, F1.4, N1.3, N9.12 | Enregistre les activités cochées de l’établissement et note le changement au journal des événements ; une activité qui a déjà des données ne se décoche pas. | `etablissements`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements` | ACT19, ACT20 |
| Sauvegarder les modifications | E1.3, F1.4, N1.3 | Enregistre les modifications de la fiche, dont l’exploitation du fonds. | `etablissements` | SOC96 |
| Confirmer | E25.7 | Carte de la page du fond : le propriétaire confirme le compte bancaire du fournisseur, qui devient le compte en cours, avec la double authentification. | `rib_fournisseurs` | CAT105, CEQ100 |
| Annuler la nomination | E25.7 | Bouton de la page du fond : annule la nomination d’un responsable, qui retrouve son rôle et ses cases d’avant (action de `societe/comptes`). | `affectations`, `autorisations_affectations` | CEQ43, CEQ44 |
| Garder | E25.7 | Bouton de la page du fond : garde la nomination d’un responsable (action de `societe/comptes`). | `affectations` | CEQ43, CEQ44 |
| Ne plus l’indiquer comme établissement principal | E1.3 | Confirmé, la société n’a plus d’établissement principal. | `etablissements` | SOC96 |
| Ne plus l’indiquer comme principal | N1.3 | Même geste depuis la liste des établissements. | `etablissements` | SOC96 |

### Sans effet

- Modifier
- Continuer
- Créer un établissement N
- Créer un établissement
- Télécharger l’état du stock (PDF)
- Télécharger l’état du stock (Excel)
- Télécharger les chiffres d’affaires mensuels
- Ajouter un moyen de paiement
- Changer la carte
- Corriger
- Affecter
- Retirer CLI-2473

## Tables

- `etablissements` : un établissement d'une société (un SIRET), avec son adresse, ses activités et ses paramètres locaux ; la ligne naît par `creer_une_societe` ou `creer_un_etablissement`, qui la rendent : son identifiant ne peut figurer d'avance parmi les établissements où écrire du contexte.
- `periodes_activite` : chaque période où un établissement est ouvert, de sa création ou d'une réouverture à sa fermeture ; elle compte les établissements de l'abonnement et suit une cession.
- `sirets_etablissements` : chaque SIRET réservé par un établissement d'une société validée, l'actuel et ceux d'avant un déménagement.

## Lot

- L11, L09, L33, L106, L03

## Fichiers communs

- `commun/isolation`, `commun/isolation-espace-de-la-societe`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/vitesse-et-tables-de-totaux`, `commun/outillage`, `commun/demandes-repetees`, `commun/versions-des-regles-fiscales`, `commun/lecture-seule-et-fermeture`, `commun/stock`, `commun/organisation`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

### Activités et limites connues

- [ACT18] Activités de l'établissement : six cases, proposées d'après le code d'activité de l'établissement, qui ouvrent ce que la loi demande en plus. Un établissement d'un cabinet d'expertise comptable n'en a aucune : ni l'inscription ni la création d'un établissement ne les montrent, et la base refuse toute activité dans une société de ce type (décision de Claude, option recommandée).
  - [ACT19] Elles se cochent à la création de l'établissement, puis par le propriétaire ou un administrateur autorisé à créer les établissements ; chaque changement s'inscrit au journal des événements de l'établissement et au journal d'audit ; une case ne se décoche plus dès qu'un document de l'établissement en dépend, ce que la base garantit.
    - [ACT20] Une case ne se décoche plus dès que l'établissement a, brouillons compris (décision de Claude, option recommandée) :
      - [ACT21] pour « Revente d'articles » : un produit suivi en stock, une facture d'achat, un avoir fournisseur ou un inventaire d'ouverture ;
      - [ACT22] pour « Objets d'occasion » : un livre de police ouvert ou une ligne du livre ;
      - [ACT23] pour « Restauration » : une ligne de vente « Sur place » ou « À emporter » ;
      - [ACT24] pour « Hébergement » : un séjour ou un état de la taxe de séjour ;
      - [ACT25] pour « Chantiers » : un chantier ;
      - [ACT26] pour « Location » : un contrat de location ou un dépôt de garantie.
  - [ACT27] Les six cases :
    - [ACT28] « Revente d'articles » : produits suivis en stock, nés d'une facture d'achat, d'un inventaire d'ouverture ou du livre de police, stock, achats de marchandises, avoirs fournisseur, inventaire, vente sans stock, barème, écran des fournisseurs (voir « Achats et stock ») ;
    - [ACT29] « Objets d'occasion », qui exige « Revente d'articles » (contrainte en base) : livre de police, rachats, dépôt-vente, TVA sur la marge (voir « Achats et stock ») ;
    - [ACT30] « Restauration » : « Sur place » ou « À emporter » sur chaque vente, deux taux par article (voir « Prix et TVA des ventes ») ;
    - [ACT31] « Hébergement » : nuitées, taxe de séjour, son état et son reversement (voir « Prix et TVA des ventes » et « Hébergement, chantiers et location ») ;
    - [ACT32] « Chantiers » : chantiers, factures de situation, retenue de garantie, autoliquidation de la sous-traitance, certification du client pour les taux de 10 % et 5,5 %, assurance obligatoire (voir « Prix et TVA des ventes » et « Hébergement, chantiers et location ») ;
    - [ACT33] « Location » : contrats de location à durée, dépôts de garantie reçus, rendus ou gardés, hors chiffre d'affaires et hors TVA (voir « Hébergement, chantiers et location » et « Caisse et clôtures »).
  - [ACT34] Ce qu'a tout établissement, sans case, hors ce que n'a jamais un cabinet (voir « Cabinets d'expertise comptable », « Ce que voit un cabinet ») (décision de Claude, option recommandée) :
    - [ACT35] services ; articles fabriqués ou préparés par l'entreprise, sans stock suivi (voir « Clients, produits, fournisseurs ») ;
    - [ACT36] devis (émis par « Émettre » dans le forfait ; « Envoyer par e-mail » et le lien du devis avec « Devis en ligne »), acomptes, factures, avoirs, paiements, relances ;
    - [ACT37] caisse sécurisée, caisses personnelles, clôtures et ticket Z ; débours ;
    - [ACT38] lignes exonérées avec leur motif, si la société en a déclaré ;
    - [ACT39] ventes hors de France, celles qui portent sur des biens dès qu'il vend des articles, achetés ou fabriqués ;
    - [ACT40] facture électronique et e-reporting ;
    - [ACT41] équipe, postes reconnus, téléchargements, archivage dix ans ;
    - [ACT42] charges avec la fonction « Charges » (voir « Abonnements, forfait et fonctions ») ; paiement d'une facture par un lien avec Stripe, dans le forfait, avec la commission de PILIQI (voir « Commission du paiement en ligne »).
  - [ACT43] Les autorisations d'établissement se rangent en deux familles, « articles » et « commune », portées par le référentiel en base, et les services ont les leurs ; la famille « articles » n'existe que dans un établissement qui a coché « Revente d'articles », et « Livre de police : inscrire un rachat » que dans un établissement qui a coché « Objets d'occasion » ; décocher l'une de ces cases retire, dans le même geste, les autorisations qui n'y ont plus d'objet, ce que la base garantit.
  - [ACT44] Un établissement qui n'a pas coché « Revente d'articles » n'a ni produits suivis en stock, ni stock, ni achats de marchandises, ni avoirs fournisseur, ni inventaire d'ouverture, ni barème, ni vente sans stock, ni écran des fournisseurs ; la base refuse ses produits suivis en stock, factures d'achat, avoirs fournisseur et inventaires d'ouverture.
- [ACT46] Limites connues, dites à l'inscription ou à la création de l'établissement, d'après son code d'activité, ses activités ou son territoire :
  - [ACT47] feuilles de soins électroniques et tiers payant (santé, pharmacie) : dans le logiciel agréé SESAM-Vitale, que PILIQI ne remplace pas ; les recettes de l'Assurance maladie arrivent par la banque, où PILIQI les rapproche ;
  - [ACT48] taximètre : le taxi garde son taximètre et son imprimante, et enregistre ses courses dans PILIQI s'il le veut ;
  - [ACT49] tabac, jeux d'argent, presse, timbres et titres de transport vendus à un prix fixé par un tiers : à étudier, avec les textes, dans un lot à part ; d'ici là, un débit de tabac utilise PILIQI pour ses autres ventes ;
  - [ACT50] livres : leur prix est fixé par l'éditeur ou l'importateur, et le détaillant les vend entre 95 % et 100 % de ce prix (loi n° 81-766 du 10/08/1981) ; un produit coché « Prix imposé (livre) » n'a pas de barème (voir « Prix et TVA des ventes »), mais PILIQI ne contrôle pas cette fourchette (décision de Claude) ;
  - [ACT51] fiche individuelle de police des clients étrangers d'un établissement « Hébergement » : hors de PILIQI (sur papier ou dans le logiciel de réservation), tenue par les hôteliers, les villages et maisons familiales de vacances, les résidences et villages résidentiels de tourisme, les loueurs de meublés de tourisme et de chambres d'hôtes et les terrains de camping (CESEDA, R. 814-1) (décision de Claude) ;
  - [ACT52] planning des chambres et réservations d'un établissement « Hébergement » : hors de PILIQI (logiciel de gestion hôtelière ou gestionnaire de canaux) ; le séjour se saisit à l'arrivée ou à la facturation, et une réservation payée d'avance est un acompte (voir « Hébergement, chantiers et location », « Séjour en cours ») (décision de Claude, option recommandée) ;
  - [ACT53] location de logements (code d'activité 68.20) : la création d'un établissement de ce code ne propose pas « Location » et dit la limite ; un loueur de logements facture ses loyers en lignes exonérées, avec le motif « location d'un logement, hors hébergement », sans contrat ni dépôt de PILIQI ; le bail d'habitation (dépôt plafonné, restitution dans son délai, quittances, révision du loyer, régularisation des charges) n'est pas géré (décision de Claude, option recommandée) ;
  - [ACT54] octroi de mer en Guyane et à Mayotte ; du guichet unique OSS, codé au lot L45 (voir « Guichet unique OSS »), le régime hors Union, le régime de l'importation (IOSS), l'immatriculation dans un autre pays de l'Union, la vente à distance d'une société sortie du guichet, même après la dénonciation de son option, ou d'une société sans TVA en France (franchise en base, remboursement forfaitaire agricole, activité exonérée) au-delà du seuil, et la vente d'un moyen de transport neuf ou d'un bien monté ou installé dans un autre pays de l'Union (décision de Claude, option recommandée) ; règles propres aux discothèques et à la billetterie, qui utilisent la caisse commune ;
  - [ACT55] à Saint-Martin, à Saint-Barthélemy et à Saint-Pierre-et-Miquelon : la vente d'un bien livré droits acquittés dans un territoire de la TVA (le vendeur y devient importateur) ; le service électronique, de télécommunication ou de radiodiffusion vendu à un particulier d'un territoire de la TVA ; les droits de douane, droits de quai et taxes d'importation, ni calculés ni imprimés ; les déclarations des collectivités, que PILIQI prépare sans les transmettre ;
  - [ACT56] devis réglementés de certains métiers (déménagement, services à la personne, location de voiture, obsèques, perte d'autonomie, audioprothèse, optique, soins dentaires, chirurgie esthétique) : PILIQI n'imprime pas leurs mentions propres, hors celles du dépannage à domicile (voir « Documents de vente »), et le dit d'après le code d'activité : « PILIQI n'imprime pas les mentions propres au devis de votre métier : vérifiez-les avant d'envoyer un devis. » (décision de Claude) ;
  - [ACT57] signature électronique qualifiée d'un devis ; exceptions à l'interdiction de tout paiement avant sept jours d'un devis signé hors de l'établissement autres que l'intervention urgente (code de la consommation, L. 221-10) (décision de Claude) ;
  - [ACT58] document administratif électronique (DAE) des produits soumis à accise (alcools, tabacs, produits énergétiques) expédiés hors de France : il se fait hors de PILIQI, qui n'en note que la référence comme preuve (voir « Territoires et ventes hors de France », « Preuves d'export et de livraison ») (décision de Claude) ;
  - [ACT59] dépôt de l'état récapitulatif des ventes dans l'Union, que PILIQI prépare sans le déposer, déclaration statistique des échanges de biens (EMEBI) et ventes faites hors de PILIQI (voir « Territoires et ventes hors de France ») (décision de Claude) ;
  - [ACT60] location d'un moyen de transport de plus de trente jours, quatre-vingt-dix pour un bateau, à un client établi hors de France, et location avec option d'achat d'un véhicule (tolérance de 15 % du dépôt, BOI-TVA-BASE-10-10-10, § 30) : refusées (voir « Hébergement, chantiers et location », « Location ») (décision de Claude) ;
  - [ACT61] dans un établissement « Objets d'occasion », dits à la case et dans l'aide du livre de police : le registre des achats, ventes, réceptions et livraisons de qui détient de l'or, de l'argent ou du platine pour sa profession, et ses déclarations à la douane (code de commerce, L. 834-1 et L. 834-6) ; l'or d'investissement et la revente d'or ou de débris de métaux précieux à un affineur ; la vigilance contre le blanchiment des professions de l'article L. 561-2 du code monétaire et financier (identification, déclaration de soupçon, gel des avoirs), PILIQI gardant l'identité relevée au livre et les documents sans rien évaluer ni déclarer ; les véhicules d'occasion, les armes et munitions, le registre de l'organisateur d'une manifestation (code pénal, 321-7), la vérification d'un IMEI déclaré volé et le certificat qu'un acheteur d'une œuvre d'art ou d'un objet de collection peut demander ; une vente de 10 000 € ou plus d'un tel établissement fait dire, sans bloquer : « Vente de 10 000 € ou plus : vérifiez vos obligations contre le blanchiment (code monétaire et financier, L. 561-2). » (décision de Claude) ;
  - [ACT62] TVA des services achetés à l'étranger par une société qui ne fait que des opérations exonérées (voir « Identité et réglages communs ») ;
  - [ACT63] vente au poids, au volume ou à la longueur : les quantités restent entières, le vrac se vend en conditionnements (sachet de 250 g, bouteille), un produit par conditionnement ; les étiquettes de prix sont dans « Clients, produits, fournisseurs » (décision de Claude, option recommandée).

### Société et établissements

- [SOC30] Établissements, toutes les entreprises de France :
  - [SOC31] PILIQI parle d'établissements, jamais de magasins, partout : un établissement est un SIRET de la société (boutique, atelier, bureau, cabinet, hôtel, restaurant ou domicile du dirigeant). Partout : écrans, textes, PDF, e-mails, tables, colonnes, classes, tests et titres.
  - [SOC32] Toute société, quel que soit son métier, fait tout dans ses établissements (vendre, facturer, encaisser, acheter, suivre son stock s'il en a), selon les activités que chacun coche.
  - [SOC33] Les deux types de société et les six activités d'un établissement couvrent toutes les entreprises de France (voir « Type d'activité de la société » et « Activités de l'établissement »).
  - [SOC34] Toute vente se fait dans un établissement : aucune facture ne s'émet depuis l'espace de la société, dont les écrans « Ventes » et « Recettes » résument les documents des établissements de la portée de la personne, chaque ligne menant au document dans son établissement ; les recettes arrivées par la banque sans document de PILIQI (Assurance maladie, plateformes de réservation) restent dans « Recettes ».
- [SOC36] Société et établissements : chaque société (un SIREN, un seul compte PILIQI) s'inscrit avec son seul propriétaire et naît avec au moins un établissement.
  - [SOC37] Premier établissement :
    - [SOC38] Sur la page du lien d'inscription, une fois le SIREN contrôlé au répertoire Sirene, PILIQI montre la liste des établissements actifs du SIREN (nom, adresse, code d'activité) ; le propriétaire coche ceux qu'il gère dans PILIQI, au moins un, le siège étant coché d'avance quand il est seul ; pour chacun, PILIQI propose un code et les activités de son code d'activité, que le propriétaire confirme ; la saisie du NIC reste possible.
    - [SOC39] Pour une société invitée par un cabinet d'expertise comptable, le cabinet fait ce choix en invitant ; la personne invitée le voit sur la page de son invitation, sans le changer, et refuse l'invitation s'il ne convient pas (voir « Cabinets d'expertise comptable »).
    - [SOC40] Un établissement en diffusion partielle (adresse exacte cachée au public, la commune restant diffusée ; pour un entrepreneur individuel (catégorie juridique 1000), ou une unité que le répertoire traite comme lui (catégorie juridique commençant par 2), aussi ses nom, prénoms, pseudonyme, enseigne et nom commercial) : son NIC se saisit à la main et son adresse se tape, sa voie et son code postal obligatoires, gardés sur sa fiche, son complément facultatif ; le courrier recommandé part toujours à l'adresse officielle du siège (voir « Inscription et vérification de la société », « Courrier recommandé »).
    - [SOC41] Un commerçant ambulant, un artisan qui travaille chez ses clients ou un consultant à domicile a pour établissement celui du répertoire (souvent son domicile) : ses ventes sur les marchés ou chez le client sont celles de cet établissement.
  - [SOC42] Création des autres établissements :
    - [SOC43] Ils se créent dans l'espace d'administration de la société, par le propriétaire ou un administrateur autorisé ayant accès à tous les établissements, avec le SIREN de la société, que personne ne remplace : on ne saisit que le NIC.
    - [SOC44] Le SIRET, à clé de contrôle valide, actif et rattaché à ce SIREN au répertoire Sirene, n'est jamais celui d'un autre établissement ; un établissement fermé ou inconnu au répertoire est refusé.
    - [SOC45] La création contrôle tout ce qui est propre à PILIQI avant de lire le répertoire Sirene : la forme et l'unicité du code dans la société, le nom, l'e-mail, l'adresse tapée et le mot de passe ; une demande refusée pour un motif de PILIQI ne lit jamais le répertoire.
    - [SOC46] À la création, PILIQI propose la liste des établissements actifs du SIREN lue au répertoire Sirene ; choisir un établissement préremplit son NIC et son nom et propose un code et ses activités ; la saisie du NIC reste possible. Son adresse, sa commune et son territoire sont ceux du répertoire Sirene, montrés en lecture seule à la création comme sur sa fiche, hors un établissement en diffusion partielle : le répertoire n'en diffuse que la commune et le code d'activité, si bien que sa voie, son complément et son code postal se tapent, la voie et le code postal obligatoires (ses factures portent son adresse), le code postal dans le territoire de la commune du répertoire ; ils se modifient ensuite sur sa fiche, et sa commune et sa ville ne changent qu'avec son SIRET. Les contrôles de PILIQI (autorisation, forme du SIRET, SIREN de la société, SIRET déjà pris ou réservé, code déjà pris, forme des champs saisis, mot de passe) passent avant toute lecture du répertoire ; un répertoire qui ne répond pas refuse la création comme la réouverture, sans rien écrire, par un message qui le dit.
    - [SOC47] La liste des établissements du répertoire ne se lit que pour le SIREN de la société du compte, et seulement par un compte qui peut y créer un établissement ; aucune entrée du répertoire ne se reçoit de l'écran : la création, la réouverture et la fermeture refusent un tel champ.
    - [SOC48] Aucun établissement ne rejoint une société par la saisie d'un SIREN.
  - [SOC49] Territoires :
    - [SOC50] Les territoires de la TVA sont la métropole, Corse comprise, la Guadeloupe, la Martinique et La Réunion ; la Guyane, Mayotte, Saint-Martin, Saint-Barthélemy et Saint-Pierre-et-Miquelon sont hors des territoires de la TVA (voir « Territoires et ventes hors de France »).
    - [SOC51] Guyane et Mayotte entrent dans PILIQI : la TVA n'y existe pas (voir « Territoires et ventes hors de France ») ; la création de l'établissement dit que PILIQI ne calcule pas l'octroi de mer.
    - [SOC52] Saint-Martin, Saint-Barthélemy et Saint-Pierre-et-Miquelon entrent dans PILIQI : leurs entreprises ont un SIREN et leurs établissements un SIRET au répertoire Sirene ; la TVA n'y existe pas ; Saint-Martin a sa taxe générale sur le chiffre d'affaires (TGCA), Saint-Barthélemy et Saint-Pierre-et-Miquelon une taxe de séjour de 5 % (voir « Territoires et ventes hors de France ») ; l'euro y est la monnaie, comme partout dans PILIQI ; la création de l'établissement dit ses limites connues.
    - [SOC53] Les entreprises de Nouvelle-Calédonie, de Polynésie française et de Wallis-et-Futuna, qui n'ont pas de SIREN, ne s'inscrivent pas.
  - [SOC54] L'abonnement (étape 12) compte les établissements de toute société « Entreprise » ; un cabinet d'expertise comptable, dont aucun établissement ne se compte, ne paie que la commission de ses paiements en ligne (voir « Abonnements, forfait et fonctions », « Un cabinet d'expertise comptable »).
    - [SOC55] Établissements comptés, factures de PILIQI, impayé, suspension, résiliation et réactivation : voir « Abonnements » (décision de Claude).
  - [SOC95] Établissements :
    - [SOC96] Chacun garde sa caisse, ses stocks, ses ventes, ses factures, ses clients, ses produits, son équipe, ses activités et ses paramètres locaux (coordonnées, références d'acheteur, barème, relances, échéance et mentions des factures) ; les fournisseurs sont ceux de la société (voir « Clients, produits, fournisseurs ») ; aucun n'a de privilège sur les autres, un établissement principal peut seulement être indiqué. L'établissement principal est une indication, un seul à la fois par société, ce que la base garantit, que le propriétaire ou l'administrateur autorisé change après une confirmation, l'écran disant « établissement principal », jamais « siège » : il ne change ni le siège lu au répertoire Sirene, ni le territoire du siège, ni l'établissement compris du forfait, et ne sert que là où une règle le nomme (livre de police, R. 321-2) ; un établissement cédé ne le devient pas ; chaque changement s'inscrit au journal d'audit de la société, avec l'ancien et le nouveau (décision de Claude, option recommandée).
    - [SOC97] Il a un code court, unique dans la société, définitif dès son premier document, inséré dans tous ses numéros (FAC-LYON1-2026-000001) ; il se choisit et se change seulement par le propriétaire ou un administrateur autorisé ayant accès à tous les établissements, pour que l'unicité du code ne se révèle jamais à qui ne les voit pas tous.
    - [SOC98] Un retour ou un paiement se fait dans l'établissement qui a vendu ; aucun transfert de marchandises entre établissements.
  - [SOC105] Un changement de SIRET (déménagement) se fait par la société, contrôlé au répertoire Sirene, prend effet le jour même, garde le même établissement et son historique, et l'ancien SIRET reste réservé. Un déménagement qui change le territoire de l'établissement (métropole, Corse, un département d'outre-mer, Saint-Martin, Saint-Barthélemy ou Saint-Pierre-et-Miquelon), donc sa taxe et ses taux, son heure ou son département, passe par un nouvel établissement.
    - [SOC106] Dans un établissement « Objets d'occasion » qui a un livre de police ouvert, il appelle la déclaration du déménagement au commissariat de police ou à la mairie (code pénal, R. 321-2 ; voir « Livre de police et objets d'occasion », « Le livre ») (décision de Claude).
  - [SOC107] Une activité reprise par une autre société s'ouvre dans le compte de celle-ci, qui saisit ou importe son catalogue et fait un inventaire d'ouverture. L'établissement cédé est fermé pour cession, ou passe à la cession s'il était déjà fermé ; son stock sort au coût moyen, journalisé, et cette valeur hors taxe est remise au propriétaire pour la rapprocher du prix de cession ; rien d'autre ne suit, et ni les factures, ni les paiements, ni les archives de la société d'origine ne bougent.
    - [SOC108] La fenêtre de cession, ce qu'elle dit de la TVA et des obligations de la cession, la sortie du stock par une tâche et l'état « Cession en cours » sont dans « Achats et stock », « Cession d'un établissement » (décision de Claude).

### Achats et stock

- Achats et stock (ACS21) :
  - [ACS89] Cession d'un établissement (décision de Claude ; voir « Société et établissements ») :
    - [ACS90] avant la confirmation, la fenêtre de cession montre la valeur HT du stock qui sortira au coût moyen et le nombre de ses produits, les objets d'occasion et leur valeur au prix d'achat, les quantités négatives, qui sortent à 0 €, les objets en dépôt, qui ne sortent pas et se rendent ou se règlent à leurs déposants, et les brouillons, qui restent tels quels, en lecture seule ;
    - [ACS91] elle dit aussi que le stock transmis avec le fonds à une entreprise redevable de la TVA ne porte pas de TVA et que la transmission se déclare en ligne E2 de la CA3, la société la remplissant elle-même, PILIQI ne demandant ni ne gardant le prix de cession (décision de Claude, option recommandée), et qu'un stock vendu seul, sans le fonds, se facture avec TVA avant de céder (CGI, art. 257 bis) ; que l'acquéreur publie la vente dans la quinzaine (C. com., L. 141-12) ; que les salariés d'une entreprise sans comité social et économique sont informés au plus tard un mois avant la vente (C. com., L. 141-23) ; que le vendeur et l'acquéreur visent au jour de la cession un document des chiffres d'affaires mensuels réalisés depuis la clôture du dernier exercice (C. com., L. 141-2) ; et, pour le dernier établissement ouvert de la société, que la déclaration de TVA se dépose dans les trente jours, soixante au régime simplifié (CGI, art. 287) et, pour un entrepreneur individuel, que l'administration s'avise dans les quarante-cinq jours et que le bénéfice se déclare dans les soixante (CGI, art. 201) ;
    - [ACS92] à la confirmation, l'établissement est fermé pour cession ; son stock sort produit par produit, au coût moyen, par une tâche en file d'attente filtrée explicitement par l'établissement, en une seule transaction, la carte disant « Cession en cours » jusqu'à sa fin ; une erreur annule toute la sortie, que la tâche reprend du début, la cession étant unique par sa période d'activité ;
    - [ACS93] un établissement cédé ne change plus de SIRET et ne devient pas l'établissement principal ; dans l'espace de la société, le menu de sa carte n'offre plus aucun geste, et sa carte garde « Gérer », qui ouvre sa fiche, avec « Documents de la cession » (décision de Claude).

### Inscription et vérification de la société

- [INS76] Code d'activité :
  - [INS77] PILIQI lit et garde le code d'activité de la société et de chaque établissement tel que le répertoire Sirene le donne, avec sa nomenclature (la NAF 2025 y devient la référence le 01/01/2027, la NAF rév. 2 restant lue tant qu'une unité en porte un code), d'après une table versionnée des codes des deux nomenclatures.
  - [INS78] Il ne bloque que le cabinet d'expertise comptable (69.20Y ou 69.20Z exigé). Ailleurs, il propose les activités de chaque établissement, à sa création, et affiche des avertissements (activité exonérée de TVA : « Déclarez son motif dans les paramètres fiscaux. » ; limites connues), sans jouer aucun autre rôle.

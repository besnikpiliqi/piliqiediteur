# Parties de PILIQI

Chaque partie a son fichier, `.claude/rules/<espace>/<partie>.md` : ses boutons et ce qu’ils enregistrent, ses tâches, ses écrans, ses tables, son lot, ses fichiers communs et ses règles. Avant tout travail sur une partie, lire son fichier en entier, ses suites (`.ecrans`, `.regles-2`…) et les fichiers communs qu’il nomme pour ce travail.

## Codes des règles

`PTV38` est une règle de « Prix et TVA des ventes » : `grep -rn "\[PTV38\]" .claude/rules` la trouve. Un renvoi « voir « Titre » » nomme un de ces thèmes : `grep -rln "^### Titre" .claude/rules` en donne les fichiers.

| Code | Thème | Où est l’essentiel de ses règles |
| --- | --- | --- |
| AFO | Abonnements, forfait et fonctions | `societe/fonctions-et-options`, `commun/fonctions-de-la-societe`, `site-public/conditions-generales`, `commun/lien-du-devis` |
| ABO | Abonnements | `societe/abonnement`, `societe/abonnement.regles-2`, `editeur/abonnements`, `site-public/abonnements` |
| ACS | Achats et stock | `etablissement/factures-d-achat`, `commun/stock`, `etablissement/produits`, `etablissement/avoirs-fournisseur` et 6 autres |
| ACT | Activités et limites connues | `societe/etablissements` |
| ADM | Administration de l'éditeur | `commun/espace-de-l-editeur`, `editeur/recuperations`, `editeur/societes`, `commun/ouvertures-de-l-editeur` et 8 autres |
| API | API et webhooks | `commun/developpement-et-securite` |
| CHE | Le cabinet hors des établissements de son client | `commun/cabinet-hors-des-etablissements` |
| CBS | Cabinets d'expertise comptable, suite | `commun/cabinets-et-liens.regles-2`, `cabinet/inviter-le-client`, `commun/dossiers-du-cabinet` |
| CAB | Cabinets d'expertise comptable | `commun/cabinets-et-liens`, `commun/ce-que-voit-un-cabinet`, `societe/cabinet-comptable` |
| CAC | Caisse et clôtures | `etablissement/clotures-de-caisse`, `commun/journee-de-caisse`, `etablissement/caisse-securisee`, `commun/documents-de-vente` et 5 autres |
| CAT | Clients, produits, fournisseurs | `etablissement/clients`, `etablissement/produits`, `societe/fournisseurs`, `etablissement/services` et 5 autres |
| CHT | Charges et TVA | `societe/charges`, `societe/charges.regles-2` |
| COP | Commission du paiement en ligne | `commun/commission-du-paiement-en-ligne`, `commun/commission-du-paiement-en-ligne.regles-2` |
| CCB | Comptabilité de la société : clôture, banque et trésorerie | `commun/cloture-et-comptes-annuels`, `commun/banque-et-rapprochement`, `commun/plan-de-comptes-et-editions`, `commun/tresorerie-et-impots` et 3 autres |
| CPT | Comptabilité de la société | `commun/ecritures-comptables`, `societe/tenue-de-l-exercice`, `commun/fichier-des-ecritures`, `societe/cloture-de-l-exercice` |
| CEQ | Comptes et équipe | `societe/comptes`, `etablissement/equipe-de-l-etablissement`, `acces/inscription`, `commun/conditions-generales` et 5 autres |
| CNX | Connexion et sécurité des comptes | `acces/connexion`, `commun/double-authentification`, `acces/profil`, `etablissement/postes-reconnus` |
| CSE | Conservation et effacements | `commun/conservation` |
| DTV | Déclaration de TVA | `societe/declaration-ca3`, `societe/tva` |
| DRE | Demandes répétées | `commun/demandes-repetees` |
| DEM | Démonstration : la maquette, réservée aux sociétés inscrites | `acces/demonstration`, `commun/organisation` |
| DEV | Développement | `commun/developpement-et-securite`, `commun/versions-des-regles-fiscales`, `editeur/violations-et-demandes`, `commun/isolation` et 1 autre |
| DVS | Devis | `etablissement/devis`, `commun/lien-du-devis` |
| DOC | Documents de vente | `commun/documents-de-vente`, `etablissement/factures`, `etablissement/devis`, `etablissement/chantiers` |
| DPE | Données personnelles | `societe/donnees-personnelles`, `site-public/sous-traitance`, `editeur/violations-et-demandes`, `site-public/politique-de-confidentialite` |
| ECH | Échanges entre le comptable et la société | `cabinet/echanges` |
| ECR | Écrans | `commun/ecrans-et-gestes`, `commun/aide-du-logiciel`, `site-public/aide` |
| EAF | E-mails, journal d'audit, téléchargements, fichiers reçus | `commun/emails-audit-et-fichiers`, `commun/fichiers-recus-et-place`, `etablissement/telecharger-les-documents`, `commun/conservation` et 4 autres |
| EQC | Équipe et dossiers du cabinet | `commun/equipe-du-cabinet`, `commun/dossiers-du-cabinet`, `cabinet/membres-et-equipes` |
| FEL | Facture électronique (SUPER PDP) | `commun/facture-electronique`, `societe/charges.regles-2` |
| GUO | Guichet unique OSS | `societe/guichet-unique-oss` |
| HCL | Hébergement, chantiers et location | `etablissement/chantiers`, `commun/chantiers`, `etablissement/taxe-de-sejour`, `etablissement/contrats-de-location` et 3 autres |
| INS | Inscription et vérification de la société | `acces/inscription`, `commun/verification-par-courrier`, `societe/verification`, `societe/etablissements` et 1 autre |
| IPL | Intégrations et paiement en ligne | `commun/lien-de-paiement`, `societe/integrations`, `etablissement/paiement-en-ligne`, `etablissement/lien-de-paiement` et 2 autres |
| ISC | Isolation : lectures permises aux cabinets et entre cabinets et sociétés | `commun/isolation-cabinets` |
| ISS | Isolation, suite : lectures permises dans l'espace de la société | `commun/isolation-espace-de-la-societe` |
| ISO | Isolation des sociétés et des établissements, lectures permises hors portée | `commun/isolation` |
| LDP | Livre de police et objets d'occasion | `etablissement/livre-de-police`, `commun/livre-de-police`, `commun/tva-sur-la-marge` |
| LOS | Lois à relire avant leur lot (suite) | `commun/commission-du-paiement-en-ligne.regles-2`, `commun/dossiers-du-cabinet`, `commun/cabinets-et-liens.regles-2`, `commun/organisation` et 1 autre |
| LOI | Lois à relire avant leur lot | `societe/parametres-fiscaux.regles-2`, `commun/organisation`, `cabinet/juridique`, `commun/calcul-des-ventes` et 36 autres |
| MET | Méthodes du cabinet | `commun/methodes-du-cabinet`, `cabinet/controles` |
| MIS | Autres missions du cabinet | `commun/paie-du-dossier`, `societe/associes-et-dividendes`, `cabinet/paie-et-dsn`, `commun/juridique-du-dossier` et 4 autres |
| NOU | Le nouveau PILIQI : la maquette et le cahier | `commun/organisation`, `commun/site-public`, `acces/demonstration` |
| ORG | Organisation du travail | `commun/organisation` |
| OUT | Outillage | `commun/outillage`, `commun/documents-de-vente`, `societe/donnees-personnelles` |
| PAI | Paiements et avoirs, demandes répétées | `commun/encaissements`, `etablissement/avoirs`, `etablissement/contrats-de-location`, `commun/lien-de-paiement` et 3 autres |
| PLD | Place des documents déposés | `commun/fichiers-recus-et-place`, `societe/abonnement.regles-2` |
| PTA | Prix et TVA des achats | `etablissement/factures-d-achat`, `etablissement/avoirs-fournisseur` |
| PTV | Prix et TVA des ventes | `commun/calcul-des-ventes`, `etablissement/prix-de-vente`, `etablissement/chantiers` |
| PRO | Production comptable du cabinet | `commun/comptabilite-du-dossier`, `cabinet/honoraires-a-facturer`, `cabinet/echeancier`, `cabinet/recettes-et-depenses` |
| PRR | Prorata et crédit de TVA | `societe/credit-de-tva-et-prorata` |
| RMR | Régime micro et régime réel | `societe/livres-du-micro-entrepreneur`, `societe/ecritures` |
| SEC | Sécurité du code | `commun/developpement-et-securite` |
| SOC | Société et établissements | `societe/etablissements`, `societe/parametres-fiscaux`, `societe/identite`, `commun/lecture-seule-et-fermeture` |
| TDB | Vendeurs et tableau de bord | `commun/a-faire`, `etablissement/tableau-de-bord`, `cabinet/accueil` |
| TBS | Tables de la base, suite | `commun/tables-de-la-base` |
| TAB | Tables de la base | `commun/securite-de-la-base`, `commun/tables-de-la-base` |
| TER | Territoires et ventes hors de France | `commun/ventes-hors-de-france` |
| TEX | TVA exigible et régimes de TVA | `societe/tva`, `societe/parametres-fiscaux` |
| TVM | TVA sur la marge | `commun/tva-sur-la-marge` |
| VIT | Vitesse et tables de totaux | `commun/vitesse-et-tables-de-totaux`, `commun/vitesse-et-tables-de-totaux.regles-2` |

## Accès : site public, inscription, connexion, profil

- `acces/connexion` · Connexion, double authentification et accès perdu
- `acces/demonstration` · Démonstration
- `acces/inscription` · Inscription d’une société
- `acces/profil` · Votre profil

## Panneau d’un établissement

- `etablissement/attestations-d-assurance` · Attestations d’assurance
- `etablissement/avoirs` · Avoirs
- `etablissement/avoirs-fournisseur` · Avoirs fournisseur
- `etablissement/caisse` · Caisse
- `etablissement/caisse-securisee` · Caisse sécurisée
- `etablissement/chantiers` · Chantiers
- `etablissement/clients` · Clients
- `etablissement/clotures-de-caisse` · Clôtures de caisse
- `etablissement/commandes-aux-fournisseurs` · Commandes aux fournisseurs
- `etablissement/contrats-de-location` · Contrats de location
- `etablissement/devis` · Devis
- `etablissement/e-reporting` · E-reporting
- `etablissement/equipe-de-l-etablissement` · Équipe de l’établissement
- `etablissement/factures` · Factures
- `etablissement/factures-d-achat` · Factures d’achat
- `etablissement/factures-et-devis` · Réglages · Factures et devis
- `etablissement/inventaire-d-ouverture` · Inventaire d’ouverture
- `etablissement/la-societe` · La société, vue depuis l’établissement
- `etablissement/les-caisses` · Les caisses et Ma caisse
- `etablissement/lien-de-paiement` · Lien de paiement
- `etablissement/lien-du-devis` · Lien du devis
- `etablissement/livre-de-police` · Livre de police
- `etablissement/paiement-en-ligne` · Paiement en ligne
- `etablissement/paiements` · Paiements
- `etablissement/postes-reconnus` · Postes reconnus
- `etablissement/prix-de-vente` · Réglages · Prix de vente
- `etablissement/produits` · Produits
- `etablissement/reglages-de-la-caisse` · Réglages de la caisse
- `etablissement/relances` · Réglages · Relances
- `etablissement/retenues-a-encaisser` · Retenues à encaisser
- `etablissement/sejours-en-cours` · Séjours en cours
- `etablissement/services` · Services
- `etablissement/tableau-de-bord` · Tableau de bord de l’établissement
- `etablissement/taxe-de-sejour` · Taxe de séjour
- `etablissement/telecharger-les-documents` · Télécharger les documents

## Espace de la société

- `societe/abonnement` · Abonnement
- `societe/achats-et-depenses` · Achats et dépenses
- `societe/assistance` · Assistance de PILIQI
- `societe/associes-et-dividendes` · Associés et dividendes
- `societe/banque` · Banque
- `societe/cabinet-comptable` · Mon expert-comptable
- `societe/charges` · Charges
- `societe/cloture-de-l-exercice` · Clôture de l’exercice
- `societe/comptes` · Comptes
- `societe/controles` · Contrôles
- `societe/credit-de-tva-et-prorata` · Crédit de TVA et prorata
- `societe/declaration-ca3` · Déclaration de TVA (CA3)
- `societe/donnees-personnelles` · Données personnelles
- `societe/ecritures` · Écritures
- `societe/etablissements` · Établissements
- `societe/facture-electronique` · Facture électronique
- `societe/fichier-des-ecritures` · Fichier des écritures
- `societe/fonctions-et-options` · Changer vos fonctions et vos options
- `societe/fournisseurs` · Fournisseurs
- `societe/grand-livre-et-balance` · Grand livre et balance
- `societe/guichet-unique-oss` · Guichet unique (OSS)
- `societe/identite` · Identité
- `societe/immobilisations` · Immobilisations
- `societe/impots-et-taxes` · Impôts et taxes
- `societe/integrations` · Intégrations
- `societe/journal-d-audit` · Journal d’audit
- `societe/lettrage` · Lettrage
- `societe/livres-du-micro-entrepreneur` · Livres du micro-entrepreneur
- `societe/parametres-fiscaux` · Paramètres fiscaux
- `societe/pieces` · Pièces
- `societe/recettes` · Recettes
- `societe/remunerations` · Rémunérations
- `societe/stock-et-occasions` · Stock et occasions
- `societe/tableau-de-bord` · Tableau de bord
- `societe/tenue-de-l-exercice` · Tenue de l’exercice
- `societe/tresorerie` · Trésorerie
- `societe/tva` · TVA
- `societe/ventes` · Ventes
- `societe/verification` · Vérification

## Espace d’un cabinet et de l’expert-comptable déclaré

- `cabinet/accueil` · Accueil
- `cabinet/banque` · Banque
- `cabinet/comptes` · Comptes
- `cabinet/conseil-et-is` · Conseil et IS
- `cabinet/controles` · Contrôles
- `cabinet/declaration` · Déclaration 2035
- `cabinet/dossiers` · Dossiers
- `cabinet/echanges` · Messagerie
- `cabinet/echeancier` · Échéancier
- `cabinet/ecritures` · Écritures
- `cabinet/fiche` · Fiche
- `cabinet/foyer-fiscal` · Foyer fiscal
- `cabinet/honoraires-a-facturer` · Honoraires à facturer
- `cabinet/identification-du-client` · Identification du client
- `cabinet/inviter-le-client` · Inviter un client et mise en place
- `cabinet/journal-des-dossiers` · Journal des dossiers
- `cabinet/juridique` · Juridique
- `cabinet/membres-et-equipes` · Membres et équipes
- `cabinet/methodes-du-cabinet` · Méthodes du cabinet
- `cabinet/mission` · Mission
- `cabinet/mon-temps` · Mon temps
- `cabinet/paie-et-dsn` · Paie et DSN
- `cabinet/pieces` · Pièces
- `cabinet/recettes-et-depenses` · Recettes et dépenses
- `cabinet/synthese` · Synthèse
- `cabinet/ventes-et-achats` · Ventes et achats
- `cabinet/verification` · Vérification

## Espace de l’éditeur

- `editeur/a-traiter` · À traiter : gestes à deux et procédures de l’éditeur
- `editeur/abonnements` · Abonnements et factures de PILIQI
- `editeur/attestations` · Attestations de l’éditeur
- `editeur/connexion` · Connexion de l’opérateur
- `editeur/journal-de-l-editeur` · Journal de l’éditeur
- `editeur/journaux-du-systeme` · Journaux du système
- `editeur/maintenances` · Maintenances
- `editeur/operateurs` · Opérateurs de l’éditeur
- `editeur/ouvertures` · Ouvertures : accès de l’éditeur aux données d’une société
- `editeur/profil` · Votre profil (opérateur de l’éditeur)
- `editeur/recuperations` · Récupération de l’accès du propriétaire et transfert forcé
- `editeur/societes` · Sociétés, fiche d’une société et suspension par l’éditeur
- `editeur/statistiques` · Statistiques de l’éditeur
- `editeur/tableau-de-bord` · Tableau de bord de l’éditeur
- `editeur/violations-et-demandes` · Violations et demandes transmises

## Site public

- `site-public/abonnements` · Abonnements
- `site-public/accueil` · Accueil
- `site-public/aide` · L’aide : questions et réponses
- `site-public/aide-et-contact` · Aide et contact
- `site-public/avec-votre-comptable` · Avec votre comptable
- `site-public/cabinets` · Cabinets d’expertise comptable
- `site-public/caisse-securisee` · Caisse sécurisée
- `site-public/ce-que-fait-piliqi` · Ce que fait PILIQI
- `site-public/commencer` · Commencer
- `site-public/conditions-generales` · Conditions générales d’utilisation
- `site-public/cookies-et-traceurs` · Cookies et traceurs
- `site-public/facture-electronique` · Facture électronique
- `site-public/mentions-legales` · Mentions légales
- `site-public/politique-de-confidentialite` · Politique de confidentialité
- `site-public/pour-votre-activite` · Pour votre activité
- `site-public/securite-et-donnees` · Sécurité et données
- `site-public/sous-traitance` · Contrat de sous-traitance et sous-traitants de PILIQI

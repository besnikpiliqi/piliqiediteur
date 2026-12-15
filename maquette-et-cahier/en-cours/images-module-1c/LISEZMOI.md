# F1.1 · « Journal d’audit » ne s’offre plus qu’au propriétaire (balayage de toutes les pages dessinées)

Images seulement : aucun code de PILIQI n’est écrit. Ce dossier (`images-module-1c/`) garde, pour chaque page corrigée, la page **« Ce que je vais faire »** (`<dossier>-<page>.html`, avec ses quatre images clair et sombre, 1 280 et 390 px, WebP sans perte) et sa page **« Tel qu’il est »** (`depart-<dossier>-<page>.html`, mêmes quatre images). Chaque page est aussi corrigée **à sa place** dans son dossier d’origine (même nom, mêmes quatre images recapturées à la même largeur). `index.html` range les 57 pages corrigées. Les règles sont celles de `.claude/rules/` à la tête 5a9178de ; les numéros de ligne sont ceux de ce commit.

## Ce qui est appliqué

- Règle : consulter le journal d’audit est un geste réservé au propriétaire (`comptes-et-equipe.md` l. 91, décision de l’éditeur du 10/12/2026) ; le menu de l’espace de la société ne montre à un administrateur aucune entrée d’un geste réservé au propriétaire, journal d’audit compris (`ecrans.md` l. 90). Modèle : `images-module-1b/F1.1-menu-espace-client-administrateur`.
- Dans l’espace du cabinet : le journal d’audit du cabinet entier se consulte par le propriétaire du cabinet (`emails-audit-fichiers.md` l. 41) et reste au propriétaire (`equipe-du-cabinet.md` l. 48) ; un membre du cabinet (chef de mission) ne l’ouvre pas, il lit le « Journal des dossiers » (`equipe-du-cabinet.md` l. 49), qui reste au menu.
- Compte d’expert-comptable de la société (déclaré) : il ne voit jamais le journal d’audit (`cabinets.md` l. 102).
- Dans chaque page : le bouton « Journal d’audit » du menu est retiré (avec son icône), rien d’autre ; une ligne « Retiré · l’entrée « Journal d’audit » du menu : … (F1.1). » s’ajoute à la bande. Aucune entrée n’était entourée d’un liseré « Ajout » ; aucun groupe du menu n’est devenu vide, donc aucun titre de groupe n’est retiré.
- Les 8 pages de `images-module-2` (P10 et T1 à T7) n’avaient pas de bande : elle est ajoutée en tête (même balisage et mêmes couleurs clair et sombre que les pages de F1.4 de `images-module-1b`), avec la seule ligne « Retiré ». Les autres pages avaient déjà une bande ; la ligne s’y place après le dernier « Ajout », « Changé » ou « Retiré ».
- Trois pages de `images-module-25` (N25.19, N25.20 ×2) montraient « Journal d’audit » comme entrée active (page « Page introuvable. ») : sans l’entrée, aucune entrée du menu n’est plus active, ce qui est juste pour une page introuvable.

## Les 57 pages corrigées

| Dossier | Page | Compte | Rôle | Règle |
|---|---|---|---|---|
| images-module-2 | `P10-profil-expert-comptable` | S. Marchetti | Expert-comptable · SAS Maison Ferrand | cabinets.md l. 102 ; comptes-et-equipe.md l. 91 |
| images-module-2 | `T1-transmission-proposition` | L. Fontaine | Administrateur · SAS Mobile Express | comptes-et-equipe.md l. 91 ; ecrans.md l. 90 |
| images-module-2 | `T2-transmission-refus` | L. Fontaine | Administrateur · SAS Mobile Express | comptes-et-equipe.md l. 91 ; ecrans.md l. 90 |
| images-module-2 | `T5-transmission-adresse-changee` | L. Fontaine | Administrateur · SAS Mobile Express | comptes-et-equipe.md l. 91 ; ecrans.md l. 90 |
| images-module-2 | `T5-transmission-adresse-prise` | L. Fontaine | Administrateur · SAS Mobile Express | comptes-et-equipe.md l. 91 ; ecrans.md l. 90 |
| images-module-2 | `T5-transmission-mot-de-passe` | L. Fontaine | Administrateur · SAS Mobile Express | comptes-et-equipe.md l. 91 ; ecrans.md l. 90 |
| images-module-2 | `T6-transmission-mot-de-passe-identifiant` | L. Fontaine | Administrateur · SAS Mobile Express | comptes-et-equipe.md l. 91 ; ecrans.md l. 90 |
| images-module-2 | `T7-transmission-caisse-ouverte` | L. Fontaine | Administrateur · SAS Mobile Express | comptes-et-equipe.md l. 91 ; ecrans.md l. 90 |
| images-module-2b | `P10-profil-expert-comptable-v2` | S. Marchetti | Expert-comptable · SAS Maison Ferrand | cabinets.md l. 102 ; comptes-et-equipe.md l. 91 |
| images-module-2c | `VS1-verification-administrateur-attente` | J. Bonnet | Administrateur · Brasserie du Quai | comptes-et-equipe.md l. 91 ; ecrans.md l. 90 |
| images-module-2c | `VS1-verification-administrateur-courrier-epuise` | A. Morel | Administrateur · Librairie Vasseur | comptes-et-equipe.md l. 91 ; ecrans.md l. 90 |
| images-module-2c | `VS1-verification-administrateur-expire-bientot` | C. Roux | Administrateur · Garage Lambert | comptes-et-equipe.md l. 91 ; ecrans.md l. 90 |
| images-module-2c | `VS1-verification-administrateur-piece-deposee` | A. Morel | Administrateur · Librairie Vasseur | comptes-et-equipe.md l. 91 ; ecrans.md l. 90 |
| images-module-2c | `VS1-verification-administrateur-valide` | J. Bonnet | Administrateur · Brasserie du Quai | comptes-et-equipe.md l. 91 ; ecrans.md l. 90 |
| images-module-2d | `VC7-membre-a-declarer` | Paul R. | Chef de mission du cabinet (membre, non propriétaire) | equipe-du-cabinet.md l. 48 ; emails-audit-fichiers.md l. 41 |
| images-module-2d | `VC7-membre-verifiee` | Paul R. | Chef de mission du cabinet (membre, non propriétaire) | equipe-du-cabinet.md l. 48 ; emails-audit-fichiers.md l. 41 |
| images-module-04 | `N4.1-fournisseurs-de-la-societe-administrateur` | A. Morel | Administrateur · SAS Mobile Express | comptes-et-equipe.md l. 91 ; ecrans.md l. 90 |
| images-module-04 | `N4.2-fiche-fournisseur-administrateur` | A. Morel | Administrateur · SAS Mobile Express | comptes-et-equipe.md l. 91 ; ecrans.md l. 90 |
| images-module-09 | `N9.1-plateforme-lecture-seule` | L. Fontaine | Administrateur · SAS Mobile Express | comptes-et-equipe.md l. 91 ; ecrans.md l. 90 |
| images-module-10 | `N10.6-recettes-sans-banque` | A. Morel | Administrateur · SAS Mobile Express | comptes-et-equipe.md l. 91 ; ecrans.md l. 90 |
| images-module-10 | `N10.6-ventes-portee-limitee` | A. Morel | Administrateur · SAS Mobile Express | comptes-et-equipe.md l. 91 ; ecrans.md l. 90 |
| images-module-11 | `F11.4-graphiques-et-tva-d-un-administrateur` | A. Morel | Administrateur · SAS Mobile Express | comptes-et-equipe.md l. 91 ; ecrans.md l. 90 |
| images-module-11 | `N11.1-lecture-seule` | L. Fontaine | Administrateur · SAS Mobile Express | comptes-et-equipe.md l. 91 ; ecrans.md l. 90 |
| images-module-11 | `N11.10-lecture-seule` | L. Fontaine | Administrateur · SAS Mobile Express | comptes-et-equipe.md l. 91 ; ecrans.md l. 90 |
| images-module-11 | `N11.11-lecture-seule` | L. Fontaine | Administrateur · SAS Mobile Express | comptes-et-equipe.md l. 91 ; ecrans.md l. 90 |
| images-module-11 | `N11.12-fec-administrateur` | L. Fontaine | Administrateur · SAS Mobile Express | comptes-et-equipe.md l. 91 ; ecrans.md l. 90 |
| images-module-11 | `N11.2-lecture-seule` | L. Fontaine | Administrateur · SAS Mobile Express | comptes-et-equipe.md l. 91 ; ecrans.md l. 90 |
| images-module-11 | `N11.4-grand-livre-administrateur` | L. Fontaine | Administrateur · SAS Mobile Express | comptes-et-equipe.md l. 91 ; ecrans.md l. 90 |
| images-module-11 | `N11.6-lettrage-lecture-seule` | L. Fontaine | Administrateur · SAS Mobile Express | comptes-et-equipe.md l. 91 ; ecrans.md l. 90 |
| images-module-11 | `N11.7-banque-lecture-seule` | L. Fontaine | Administrateur · SAS Mobile Express | comptes-et-equipe.md l. 91 ; ecrans.md l. 90 |
| images-module-11 | `N11.8-immobilisations-administrateur` | L. Fontaine | Administrateur · SAS Mobile Express | comptes-et-equipe.md l. 91 ; ecrans.md l. 90 |
| images-module-11 | `N11.9-lecture-seule` | L. Fontaine | Administrateur · SAS Mobile Express | comptes-et-equipe.md l. 91 ; ecrans.md l. 90 |
| images-module-15 | `F15.7-098-administrateur` | R. Lambert | Administrateur, tous les établissements · SAS Atelier Morel | comptes-et-equipe.md l. 91 ; ecrans.md l. 90 |
| images-module-17 | `F17.22-F15.7-098-administrateur` | R. Lambert | Administrateur, tous les établissements · SAS Atelier Morel | comptes-et-equipe.md l. 91 ; ecrans.md l. 90 |
| images-module-17 | `N17.7-lettre-de-mission-lecture-par-un-administrateur` | A. Roux | Administrateur · SAS Atelier Morel | comptes-et-equipe.md l. 91 ; ecrans.md l. 90 |
| images-module-18 | `F18.9-F17.22-F15.7-098-administrateur` | R. Lambert | Administrateur, tous les établissements · SAS Atelier Morel | comptes-et-equipe.md l. 91 ; ecrans.md l. 90 |
| images-module-18 | `N18.4-societe-compte-paie-en-lecture-seule` | C. Perrin | Administrateur · SARL Troc Multimédia | comptes-et-equipe.md l. 91 ; ecrans.md l. 90 |
| images-module-20 | `N20.3-compte-bancaire-a-confirmer-administrateur` | A. Morel | Administrateur · SAS Mobile Express | comptes-et-equipe.md l. 91 ; ecrans.md l. 90 |
| images-module-20 | `N20.3-compte-sans-autorisation` | L. Fontaine | Administrateur · SAS Mobile Express | comptes-et-equipe.md l. 91 ; ecrans.md l. 90 |
| images-module-21 | `E21.3-084-remunerations-administrateur-d-une-selection` | C. Lemoine | Administrateur · SAS Mobile Express | comptes-et-equipe.md l. 91 ; ecrans.md l. 90 |
| images-module-21 | `N21.1-donnees-personnelles-compte-sans-acces` | C. Lemoine | Administrateur · SAS Mobile Express | comptes-et-equipe.md l. 91 ; ecrans.md l. 90 |
| images-module-22 | `F21b.1-N18.4-societe-compte-paie-en-lecture-seule-bande` | C. Perrin | Administrateur · SARL Troc Multimédia | comptes-et-equipe.md l. 91 ; ecrans.md l. 90 |
| images-module-22 | `F21b.2-F15.7-098-administrateur-bande` | R. Lambert | Administrateur, tous les établissements · SAS Atelier Morel | comptes-et-equipe.md l. 91 ; ecrans.md l. 90 |
| images-module-22 | `N22.1-api-et-webhooks-compte-sans-acces` | C. Lemoine | Administrateur · SAS Mobile Express | comptes-et-equipe.md l. 91 ; ecrans.md l. 90 |
| images-module-22 | `N22.1-api-et-webhooks-vue-de-l-administrateur` | L. Fontaine | Administrateur · SAS Mobile Express | comptes-et-equipe.md l. 91 ; ecrans.md l. 90 |
| images-module-22 | `N22.3-creer-un-jeton-administrateur-365-jours` | L. Fontaine | Administrateur · SAS Mobile Express | comptes-et-equipe.md l. 91 ; ecrans.md l. 90 |
| images-module-23 | `N23.5-integrations-administrateur` | A. Bernard | Administrateur de tous les établissements | comptes-et-equipe.md l. 91 ; ecrans.md l. 90 |
| images-module-24 | `E24.1-verification-validee-abonnement-administrateur` | M. Bailly | Administrateur de tous les établissements | comptes-et-equipe.md l. 91 ; ecrans.md l. 90 |
| images-module-24 | `E24.2-societe-suspendue-pour-impaye-administrateur` | N. Bernard | Administrateur · Atelier Morel | comptes-et-equipe.md l. 91 ; ecrans.md l. 90 |
| images-module-24 | `E24.6-a-faire-vue-de-l-administrateur` | L. Fontaine | Administrateur · SAS Mobile Express | comptes-et-equipe.md l. 91 ; ecrans.md l. 90 |
| images-module-24 | `E24.7-a-attribuer-sans-le-bouton` | C. Lemoine | Administrateur d’une sélection | comptes-et-equipe.md l. 91 ; ecrans.md l. 90 |
| images-module-24 | `N24.1-abonnement-compte-sans-acces` | C. Lemoine | Administrateur d’une sélection | comptes-et-equipe.md l. 91 ; ecrans.md l. 90 |
| images-module-24 | `N24.1-abonnement-vue-de-l-administrateur` | L. Fontaine | Administrateur de tous les établissements | comptes-et-equipe.md l. 91 ; ecrans.md l. 90 |
| images-module-25 | `E25.8-a-faire-actes-de-l-editeur-administrateur` | L. Fontaine | Administrateur · SAS Mobile Express | comptes-et-equipe.md l. 91 ; ecrans.md l. 90 |
| images-module-25 | `N25.19-assistance-administrateur` | L. Fontaine | Administrateur de tous les établissements | comptes-et-equipe.md l. 91 ; ecrans.md l. 90 |
| images-module-25 | `N25.20-opposition-arretee-par-un-autre-compte` | L. Fontaine | Administrateur de tous les établissements | comptes-et-equipe.md l. 91 ; ecrans.md l. 90 |
| images-module-25 | `N25.20-opposition-en-cours-administrateur` | L. Fontaine | Administrateur de tous les établissements | comptes-et-equipe.md l. 91 ; ecrans.md l. 90 |

Pages corrigées par dossier : 2 : 8, 2b : 1, 2c : 5, 2d : 2, 04 : 2, 09 : 1, 10 : 2, 11 : 11, 15 : 1, 17 : 2, 18 : 2, 20 : 2, 21 : 2, 22 : 5, 23 : 1, 24 : 6, 25 : 4.

## Les pages gardées (56)

Le compte affiché est **Claire D.** (libellé « Expert-comptable associée »), **propriétaire du cabinet Cabinet Exemple** : c’est la même personne que « Claire D. · Propriétaire du cabinet » des 151 autres pages de l’espace du cabinet (page « Bonjour Claire D. · Propriétaire du cabinet Cabinet Exemple », par exemple `images-module-03/E3.5-menu-du-cabinet-version-des-regles`), avec le même menu de propriétaire (Collaborateurs, Vérification, Identité) ; le journal d’audit du cabinet entier lui revient (`emails-audit-fichiers.md` l. 41 ; `equipe-du-cabinet.md` l. 48). Ces pages gardent l’entrée :

- **images-module-2c** (15) : `VC1-verification-cabinet-v2`, `VC2-verification-cabinet-69-20Y-attestation`, `VC2-verification-cabinet-verifiee`, `VC3-courrier-attente`, `VC3-courrier-epuise`, `VC4-declarer`, `VC4-ordre-a-declarer`, `VC4-ordre-a-reverifier`, `VC4-ordre-en-attente`, `VC4-ordre-introuvable`, `VC4-ordre-radiee`, `VC5-code-en-attente`, `VC6-cabinet-resilie`, `VC6-cabinet-revoque`, `VC6-cabinet-suspendu`
- **images-module-2d** (22) : `VC1-verification-cabinet-v2`, `VC2-bulle-inscription`, `VC2-verification-cabinet-69-20Y-attestation`, `VC2-verification-cabinet-verifiee`, `VC3-code-expire-bientot`, `VC3-courrier-attente`, `VC3-courrier-epuise`, `VC3-depot-de-pieces`, `VC3-nouveau-courrier`, `VC3-piece-deposee`, `VC4-attestation`, `VC4-declarer`, `VC4-modifier`, `VC4-ordre-a-declarer`, `VC4-ordre-a-reverifier`, `VC4-ordre-en-attente`, `VC4-ordre-introuvable`, `VC4-ordre-radiee`, `VC5-code-en-attente`, `VC6-cabinet-resilie`, `VC6-cabinet-revoque`, `VC6-cabinet-suspendu`
- **images-module-03** (13) : `E3.11-dossier-fiche-fiscalite-reglages-de-la-societe`, `E3.13-a-traiter-changement-de-reglage-fiscal`, `E3.13-echeancier-sans-jour-de-depot`, `E3.4-veille-du-cabinet-aucune-version-a-venir`, `E3.4-veille-du-cabinet-versions`, `E3.5-menu-du-cabinet-version-des-regles`, `F3.10-veille-du-cabinet-validation-par-l-editeur`, `F3.11-veille-du-cabinet-dossiers-concernes`, `F3.12-veille-du-cabinet-rien-ne-se-recalcule`, `F3.13-veille-du-cabinet-taux-des-dom`, `F3.15-a-traiter-echeance-vers-le`, `F3.15-dossier-fiche-echeance-vers-le`, `F3.15-echeancier-vers-le`
- **images-module-09** (1) : `F9.4-dossier-du-cabinet-date-de-l-obligation`
- **images-module-21** (3) : `F21.1-198-livre-de-police-completer-la-piece-d-identite`, `F21.1-202-livre-de-police-completer-la-piece-d-identite`, `F21.1-206-livre-de-police-completer-la-piece-d-identite`
- **images-module-26** (2) : `F26.2-dossier-fiche-echeance-maison-ferrand`, `F26.2-dossier-fiche-fiscalite-maison-ferrand`

## Pages à trancher (2, hors de la liste de départ, non touchées)

Le compte montré (en-tête, menu) est le **propriétaire**, donc le menu garde « Journal d’audit » ; mais le contenu de la page est dessiné pour un compte qui ne l’est pas. Les retirer du menu sans changer le compte donnerait un propriétaire sans son entrée ; redessiner le compte (nom, rôle, menu) dépasse la consigne. Les règles, elles, sont claires pour un administrateur (`comptes-et-equipe.md` l. 91 ; `ecrans.md` l. 90 : pas d’entrée du journal d’audit) :

- `images-module-20/N20.4-carte-comptes-bancaires-a-verifier-administrateur` : en-tête S. Haddad, propriétaire de SAS Mobile Express ; la carte « Comptes bancaires à vérifier » montre la version de l’administrateur (« Seul le propriétaire le confirme. », sans « Confirmer » ; la bande : « l’administrateur voit les factures de sa portée seulement »).
- `images-module-03/E3.1-parametres-fiscaux-page-fermee` : en-tête N. Lebrun, propriétaire de SAS Lebrun Mobile ; la page dit « Cette page n’est pas ouverte à votre compte. » et la bande : « Un responsable ou un administrateur d’une sélection d’établissements ».
À décider : redessiner l’en-tête en administrateur (alors l’entrée disparaît du menu, comme ailleurs) ou garder le compte propriétaire et reformuler le contenu. Aucune page de `images-module-26` n’est concernée : « à faire après la page 26 » est vide.

## Vu en passant, non touché (hors consigne)

- Les menus à plat des pages d’administrateur (par exemple `N4.1`, `N11.x`, `N22.x`) et celui du compte d’expert-comptable de la société (`P10`) montrent encore d’autres entrées que `ecrans.md` l. 90 et `cabinets.md` l. 102 réservent ou limitent (« Cabinet comptable », « Vérification », « Identité », « Paramètres fiscaux », pour l’expert-comptable de la société : tout le menu du propriétaire). Seule l’entrée « Journal d’audit » est retirée ici, comme demandé.
- Le contrôle de capture signale, sur 27 pages, des contrastes de pastilles et boutons et des tableaux plus larges que l’écran à 390 px : ces alertes ne concernent ni le menu ni la bande.
- Pages dont une ligne de bande existante dit encore que le menu est celui du propriétaire, figé (par exemple `images-module-21/E21.3-084-remunerations-administrateur-d-une-selection`, « Données fixes ») : non touchées, la consigne n’autorisant qu’une ligne de bande de plus ; la ligne « Retiré » s’ajoute sans la corriger.

Lot G3.1 (14/12/2026) : les pages de ce dossier, copies périmées de leur page corrigée, sont recopiées de leur source corrigée (page de Claude, ou page à part de `images-module-1d` pour un écran de la maquette unique ou une image acceptée) ; les comptes de sept lignes ci-dessus suivent leur page (A. Morel, C. Perrin, L. Fontaine). Voir `images-module-1d/LISEZMOI-G31.md`.
- Pages retirées (api-et-webhooks.md l. 21 ; outillage.md l. 30) : `images-module-22-N22.1-api-et-webhooks-compte-sans-acces.html`, `images-module-22-N22.1-api-et-webhooks-vue-de-l-administrateur.html` : l’éditeur ne retient pas l’API publique ni ses webhooks (décision du 15/12/2026) ; ces pages restent dans le dossier, ne se suivent plus et ne se codent pas.
- Pages retirées (api-et-webhooks.md l. 21 ; outillage.md l. 30) : `images-module-22-N22.3-creer-un-jeton-administrateur-365-jours.html` : l’éditeur ne retient pas l’API publique ni ses webhooks (décision du 15/12/2026) ; ces pages restent dans le dossier, ne se suivent plus et ne se codent pas.

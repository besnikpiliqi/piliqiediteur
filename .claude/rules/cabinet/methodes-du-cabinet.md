---
paths:
  - "app/Filament/Cabinet/Pages/MethodesDuCabinet*"
  - "app/Domain/Production/**/Methode*"
  - "app/Domain/Production/**/ModeleDEcriture*"
  - "app/Domain/Production/**/RegleDAffectation*"
  - "app/Domain/Production/**/CycleDeRevision*"
  - "app/Domain/Production/**/PlanStandard*"
  - "tests/Feature/Production/Methode*"
  - "tests/Browser/Cabinet/MethodesDuCabinet*"
  - "database/migrations/*_create_cycles_revision_table.php"
  - "database/migrations/*_create_modeles_ecriture_table.php"
  - "database/migrations/*_create_modeles_lettre_mission_table.php"
  - "database/migrations/*_create_reglages_cabinet_table.php"
  - "database/migrations/*_create_regles_affectation_table.php"
---

# Méthodes du cabinet

Méthodes du cabinet : plan standard, modèle de la plaquette, modèles d'écritures, règles d'affectation, réglage des cycles de révision et seuils, modèles de lettres de mission.

## Boutons qui l’ouvrent

- « Méthodes du cabinet » (entrée de menu) : Propriétaire du cabinet seul pour les gestes

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Désactiver (modèle d’écriture) | N16.7 | Retire le modèle des choix, sans le supprimer. | `modeles_ecriture` | MET18 |
| Désactiver (règle) | N16.7 | Retire la règle des propositions. | `regles_affectation` | MET18 |
| Désactiver (cycle) | N16.7 | Retire le cycle du réglage. | `cycles_revision` | MET18, MET34 |
| Désactiver (modèle de lettre) | N16.7 | Retire le modèle de lettre des choix. | `modeles_lettre_mission` | MET18 |
| Réactiver (modèle d’écriture) | N16.7 | Remet le modèle dans les choix. | `modeles_ecriture` | MET18 |
| Réactiver (règle) | N16.7 | Remet la règle dans les propositions. | `regles_affectation` | MET18 |
| Réactiver (cycle) | N16.7 | Remet le cycle dans le réglage. | `cycles_revision` | MET18 |
| Réactiver (modèle de lettre) | N16.7 | Remet le modèle de lettre dans les choix. | `modeles_lettre_mission` | MET18 |
| Ajouter la subdivision | N16.7 | Ajoute une subdivision au plan standard du cabinet. | `reglages_cabinet` | PRO19, EQC52 |
| Monter (règle) | N16.7 | Fait monter la règle d’un rang. | `regles_affectation` | MET20 |
| Descendre (règle) | N16.7 | Fait descendre la règle d’un rang. | `regles_affectation` | MET20 |
| Enregistrer le cycle | N16.7 | Enregistre le cycle, ses racines et ses diligences. | `cycles_revision` | MET34 |
| Désigner ce compte | N16.7 | Désigne la subdivision du plan standard qu’une proposition prend. | `reglages_cabinet` | PRO19 |
| Enregistrer le modèle (écriture) | N16.7 | Enregistre le modèle d’écriture, dans une nouvelle version. | `modeles_ecriture` | MET23 |
| Enregistrer le modèle (lettre de mission) | N16.7 | Enregistre les textes du modèle de lettre. | `modeles_lettre_mission` | MET57, MET58 |
| Enregistrer le modèle (plaquette) | N16.7 | Enregistre la couverture et les sections cochées d’office de la plaquette. | `reglages_cabinet` | PRO37 |
| Enregistrer la règle | N16.7 | Enregistre la règle d’affectation du cabinet. | `regles_affectation` | MET27 |
| Enregistrer les seuils | N16.7 | Enregistre le pourcentage de la revue analytique et les bases du seuil. | `reglages_cabinet` | MET36 |

### Sans effet

- Changer les seuils
- Changer
- Désigner un autre compte
- Retirer
- Ajouter une diligence
- Ajouter une ligne
- Ajouter une tâche
- Ajouter une subdivision
- Désigner un compte

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| N16.7 | `images-module-16/N16.7-cycles-de-revision`, `images-module-16/N16.7-cycles-de-revision-apres`, `images-module-16/N16.7-cycles-de-revision-avec-caisse`, `images-module-16/N16.7-fenetre-ajouter-subdivision-plan-standard`, `images-module-16/N16.7-fenetre-ajouter-subdivision-plan-standard-apres`, `images-module-16/N16.7-fenetre-cycle-de-revision`, `images-module-16/N16.7-fenetre-cycle-de-revision-apres`, `images-module-16/N16.7-fenetre-cycle-de-revision-refus-racine`, `images-module-16/N16.7-fenetre-cycle-de-revision-refus-version`, `images-module-16/N16.7-fenetre-cycle-de-revision-vide`, `images-module-16/N16.7-fenetre-designer-compte-plan-standard`, `images-module-16/N16.7-fenetre-designer-compte-plan-standard-apres`, `images-module-16/N16.7-fenetre-modele-d-ecriture`, `images-module-16/N16.7-fenetre-modele-d-ecriture-apres`, `images-module-16/N16.7-fenetre-modele-d-ecriture-refus-montants`, `images-module-16/N16.7-fenetre-modele-d-ecriture-refus-version`, `images-module-16/N16.7-fenetre-modele-d-ecriture-vide`, `images-module-16/N16.7-fenetre-regle-d-affectation`, `images-module-16/N16.7-fenetre-regle-d-affectation-apres`, `images-module-16/N16.7-fenetre-regle-d-affectation-refus-tiers`, `images-module-16/N16.7-fenetre-regle-d-affectation-refus-version`, `images-module-16/N16.7-fenetre-regle-d-affectation-vide`, `images-module-16/N16.7-fenetre-seuils-de-revision`, `images-module-16/N16.7-fenetre-seuils-de-revision-apres`, `images-module-16/N16.7-fenetre-seuils-de-revision-refus`, `images-module-16/N16.7-fenetre-seuils-de-revision-vide`, `images-module-16/N16.7-modele-de-la-plaquette`, `images-module-16/N16.7-modele-de-la-plaquette-apres`, `images-module-16/N16.7-modele-de-lettre-de-mission`, `images-module-16/N16.7-modele-de-lettre-de-mission-apres`, `images-module-16/N16.7-modele-de-lettre-de-mission-refus-version`, `images-module-16/N16.7-modele-de-lettre-de-mission-vide`, `images-module-16/N16.7-modeles-d-ecritures`, `images-module-16/N16.7-modeles-d-ecritures-apres`, `images-module-16/N16.7-modeles-d-ecritures-vide`, `images-module-16/N16.7-modeles-de-lettres-de-mission`, `images-module-16/N16.7-modeles-de-lettres-de-mission-apres`, `images-module-16/N16.7-modeles-de-lettres-de-mission-vide`, `images-module-16/N16.7-plan-standard-du-cabinet`, `images-module-16/N16.7-regles-d-affectation`, `images-module-16/N16.7-regles-d-affectation-apres`, `images-module-16/N16.7-regles-d-affectation-vide` | Méthodes du cabinet ; Seuils ; Cycles ; Règles du cabinet ; Règles des dossiers ; Couverture ; Sections ; Modèle |

## Boutons qui ouvrent

- « Plan standard » (N16.7) : N16.7 · Plan standard du cabinet
- « Modèle de la plaquette » (N16.7) : N16.7 · Modèle de la plaquette · PILIQI
- « Modèles d’écritures » (N16.7) : N16.7 · Méthodes · modèles d’écritures · PILIQI
- « Règles d’affectation » (N16.7) : N16.7 · Méthodes · règles d’affectation · PILIQI
- « Cycles de révision » (N16.7)
- « Lettres de mission » (N16.7) : N16.7 · Méthodes · lettres de mission · PILIQI
- « Nouveau cycle » (N16.7) : N16.7 · Cycle de révision · nouveau · PILIQI
- « Nouveau modèle » (N16.7) : N16.7 · Modèle d’écriture · nouveau · PILIQI
- « Nouvelle règle » (N16.7) : N16.7 · Règle d’affectation · nouvelle · PILIQI
- « Méthodes du cabinet » (N16.7)

## Tables

- `cycles_revision` : le réglage des cycles de révision du cabinet, une ligne par cycle et par version ; chaque changement réécrit tous les cycles dans une version de plus, que suit la révision d'un exercice.
- `modeles_ecriture` : les modèles d'écritures du cabinet, une ligne par version ; un modèle appliqué dans un dossier crée un brouillard de la société, qui garde l'uuid de la version suivie.
- `modeles_lettre_mission` : les modèles de lettres de mission du cabinet, une ligne par version ; « Préparer la lettre » en copie les textes dans la lettre, qui garde la version suivie.
- `reglages_cabinet` : les réglages datés du cabinet, une ligne par changement, la dernière valant : pourcentage de la revue analytique, bases du seuil de signification, délais de la revue de vigilance, modèle de la plaquette et plan standard.
- `regles_affectation` : les règles qui proposent le compte d'une opération de banque, celles du cabinet et celles d'un dossier, une ligne par version ; la proposition se calcule à la lecture, sans être gardée.

## Lot

- L47, L54, L55, L57, L63, L69

## Fichiers communs

- `commun/cabinet-hors-des-etablissements`, `commun/cabinets-et-liens`, `commun/comptabilite-du-dossier`, `commun/conservation`, `commun/controles-comptables`, `commun/demandes-repetees`, `commun/developpement-et-securite`, `commun/dossiers-du-cabinet`, `commun/ecrans-et-gestes`, `commun/ecritures-comptables`, `commun/emails-audit-et-fichiers`, `commun/equipe-du-cabinet`, `commun/isolation`, `commun/isolation-cabinets`, `commun/methodes-du-cabinet`, `commun/organisation`, `commun/outillage`, `commun/plan-de-comptes-et-editions`, `commun/versions-des-regles-fiscales`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`

## Règles

### Lois à relire avant leur lot · [LOI198] Méthodes du cabinet (lots L47, L55, L57, L63 et L69)

- [LOI200] **W22-1** (source non officielle) · Arrêté du 30/05/2024 portant agrément de la norme professionnelle de management de la qualité de l'Ordre (Bulletin officiel ou Journal officiel), qui remplace la NPMQ agréée le 01/09/2016 : supervision, revue des dossiers, documentation et délais. Règle : « Méthodes du cabinet », « Visas de la révision ».
- [LOI201] **W22-2** · Décret n° 2012-432, art. 150 (rédaction du décret n° 2022-1732) et 151, sur Légifrance, et arrêté qui agrée la norme professionnelle NP 2300 (§ 8, 11 à 16, A4, A6 à A9) : contenu de la lettre de mission, diligences, dossier de travail. Règles : « Méthodes du cabinet », « Modèles de lettres de mission » et « Feuille maîtresse d'un cycle ».
- [LOI202] **W22-3** · CGI, art. 271, II, 1, a, relu avec le CIBS : déduction de la TVA subordonnée à la facture. Règle : « Méthodes du cabinet », « Une règle ne propose jamais de TVA ».

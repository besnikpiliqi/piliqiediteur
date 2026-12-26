---
paths:
  - "app/Filament/Editeur/Pages/ATraiter*"
  - "app/Console/Commands/Editeur/**"
  - "tests/Feature/Editeur/Procedures/**"
  - "tests/Browser/Editeur/Procedures/**"
  - "**/*{GesteADeux,ProcedureEditeur,ProcedureDeLEditeur,ModeleProcedure}*"
  - "**/*{GesteADeux,ProcedureEditeur,ProcedureDeLEditeur,ModeleProcedure}*/**"
  - "app/Domain/Tenancy/**/ChangementFinExercice*"
  - "database/migrations/*_create_alertes_editeur_table.php"
  - "database/migrations/*_create_changements_fin_exercice_table.php"
  - "database/migrations/*_create_gestes_a_deux_table.php"
---

# À traiter : gestes à deux et procédures de l’éditeur

File « À traiter », gestes à deux personnes (liste, préparation, approbation, refus, échéance de 24 heures), procédures à l’écran reprises des commandes editeur:* (clôture d’une inscription, pièces, courriers, révocation, SIREN, SIRET, Ordre, fin d’exercice, cession, ticket Z, territoire, référentiel) et leurs modèles (N25.6, N25.8, e-mails EM25.10). Tables : gestes_a_deux, changements_fin_exercice ; ses jetons dans actions_traitees_editeur, table de tous de commun/demandes-repetees. Les règles des gestes à deux (l. 30-35) et des procédures à l’écran (l. 61-66), qui valent pour plusieurs parties, sont dans commun/espace-de-l-editeur ; la partie tient la lecture permise de la l. 89.

## Boutons qui l’ouvrent

- « À traiter » (entrée de menu) : administrateur de l’éditeur, opérateur
- « Les procédures de l’éditeur (chaque formulaire de procédure) » (sous-menu) : administrateur de l’éditeur, opérateur
- « Geste à deux : préparer, approuver, refuser » (page hors menu) : administrateur de l’éditeur, opérateur, compte limité à l’approbation

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Approuver | N25.21, N25.7 | Avec la double authentification redemandée, fait le geste préparé par un autre opérateur et le note fait : révocation d’une société, correction d’un SIREN, libération d’un SIRET, retrait d’un ticket Z, changement de fin d’exercice, correction d’un territoire, clôture ou refus d’une inscription ; chaque autre geste à deux s’écrit par l’action de sa partie. | `gestes_a_deux`, `changements_fin_exercice`, `exercices`, `societes`, `etablissements`, `sirets_etablissements`, `clotures_caisse`, `lignes_cloture`, `enregistrements_fiscaux`, `cabinets`, `pieces_verification`, `verifications_societe`, `tetes_registre_fiscal`, `abonnements`, `users`, `transmissions_propriete`, `clients`, `dossiers_cabinet`, `relations_dossier`, `liens_cabinet`, `demandes_documents`, `questions_dossier`, `questions_pieces`, `fils_messages`, `telechargements_documents`, `honoraires_a_facturer` | administration-de-l-editeur.md:26, administration-de-l-editeur.md:30, administration-de-l-editeur.md:33, cabinets.md:34 |
| Retirer ma préparation | N25.21, N25.7 | Retire le geste que l’opérateur a préparé et qui attend : rien ne se fait. | `gestes_a_deux` | administration-de-l-editeur.md:33 |
| Préparer | N25.6, N25.8 | Prépare la procédure avec sa saisie, ce qui change et sa justification ; à l’approbation d’un second opérateur dans les 24 heures, elle s’écrit dans les tables citées. | `gestes_a_deux`, `changements_fin_exercice`, `exercices`, `societes`, `etablissements`, `sirets_etablissements`, `clotures_caisse`, `lignes_cloture`, `enregistrements_fiscaux`, `cabinets`, `pieces_verification`, `verifications_societe`, `tetes_registre_fiscal`, `abonnements`, `users`, `transmissions_propriete`, `clients`, `dossiers_cabinet`, `relations_dossier`, `liens_cabinet`, `demandes_documents`, `questions_dossier`, `questions_pieces`, `fils_messages`, `telechargements_documents`, `honoraires_a_facturer` | administration-de-l-editeur.md:30, administration-de-l-editeur.md:33, administration-de-l-editeur.md:62, cabinets.md:34 |
| Marquer traitée | N25.7 | Ferme l’entrée de « À traiter » avec l’instant du geste. | `alertes_editeur` | administration-de-l-editeur.md:31, administration-de-l-editeur.md:91 |
| Refuser | N25.21, N25.7 | Refuse, avec son motif, le geste préparé par un autre opérateur : rien ne se fait. | `gestes_a_deux` | administration-de-l-editeur.md:33 |
| Faire | N25.8 | Fait la procédure à un seul opérateur, avec sa justification : nouveau courrier, examen des pièces suivi d’un courrier, contrôle du code d’activité, vérification à l’Ordre, examen d’un SIREN, chargement d’un référentiel, transmission d’une demande. | `codes_confirmation`, `pieces_verification`, `verifications_societe`, `cabinets`, `qualites_membres_cabinet`, `codes_du_site`, `taux_tva_territoires`, `demandes_personnes`, `liens_cabinet`, `dossiers_cabinet`, `relations_dossier`, `exercices`, `demandes_documents`, `questions_dossier`, `questions_pieces`, `fils_messages`, `telechargements_documents`, `honoraires_a_facturer`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements` | administration-de-l-editeur.md:31, administration-de-l-editeur.md:61, administration-de-l-editeur.md:62, inscription-et-verification.md:33, cabinets.md:20, cabinets.md:22, outillage.md:55, cabinets.md:34, isolation-cabinets.md:81 |

### Sans effet

- Ouvrir

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| EM25.10 | `images-module-25/EM25.10-email-inscription-close`, `images-module-25/EM25.10-email-siren-corrige`, `images-module-25/EM25.10-email-siret-libere`, `images-module-25/EM25.10-email-societe-revoquee` |  |
| N25.21 | `images-module-25/N25.21-geste-formule-propre-en-attente`, `images-module-25/N25.21-geste-formule-propre-refus-meme-operateur` | Écrire un forfait propre ; Le geste ; Ce que l’opérateur a saisi ; Ce qui va changer ; Avant ; Après ; Ce que verra la société |
| N25.6 | `images-module-25/N25.6-modele-brouillon`, `images-module-25/N25.6-modele-en-attente`, `images-module-25/N25.6-modele-fait`, `images-module-25/N25.6-modele-refuse-par-un-controle` | Révoquer une société ; Société visée ; Ce que vous saisissez ; Ce qui va changer ; Avant ; Après ; Ce que verra la société ; Autres refus de cette procédure |
| N25.7 | `images-module-25/N25.7-a-traiter-commissions`, `images-module-25/N25.7-a-traiter-gestes-a-approuver`, `images-module-25/N25.7-geste-approuve`, `images-module-25/N25.7-geste-en-attente`, `images-module-25/N25.7-geste-expire`, `images-module-25/N25.7-geste-premier-operateur`, `images-module-25/N25.7-geste-refus-premier`, `images-module-25/N25.7-geste-refuse`, `images-module-25/N25.7-geste-situation-changee`, `images-module-25/N25.7-geste-un-seul-operateur` | À traiter ; Remboursement d’une commission fait hors de PILIQI ; Aucun passage ; Paiement illisible, compte déconnecté ; Révoquer une société ; Le geste ; Ce que l’opérateur a saisi ; Ce qui va chang… |
| N25.8 | `images-module-25/N25.8-annuler-une-cession`, `images-module-25/N25.8-annuler-une-cession-refus`, `images-module-25/N25.8-changer-la-fin-d-exercice`, `images-module-25/N25.8-changer-la-fin-d-exercice-refus`, `images-module-25/N25.8-charger-un-referentiel`, `images-module-25/N25.8-charger-un-referentiel-refus`, `images-module-25/N25.8-clore-une-inscription`, `images-module-25/N25.8-clore-une-inscription-refus`, `images-module-25/N25.8-controler-le-code-d-activite`, `images-module-25/N25.8-controler-le-code-d-activite-refus`, `images-module-25/N25.8-corriger-le-territoire`, `images-module-25/N25.8-corriger-le-territoire-refus`, `images-module-25/N25.8-corriger-un-siren`, `images-module-25/N25.8-corriger-un-siren-refus`, `images-module-25/N25.8-envoyer-un-courrier`, `images-module-25/N25.8-envoyer-un-courrier-refus`, `images-module-25/N25.8-examiner-les-pieces`, `images-module-25/N25.8-examiner-les-pieces-refus`, `images-module-25/N25.8-examiner-un-siren`, `images-module-25/N25.8-examiner-un-siren-refus`, `images-module-25/N25.8-liberer-le-siret-d-un-etablissement`, `images-module-25/N25.8-liberer-le-siret-d-un-etablissement-refus`, `images-module-25/N25.8-liberer-un-siret-saisi-par-erreur`, `images-module-25/N25.8-liberer-un-siret-saisi-par-erreur-refus`, `images-module-25/N25.8-liste-des-procedures`, `images-module-25/N25.8-ordre-des-experts-comptables`, `images-module-25/N25.8-ordre-des-experts-comptables-refus`, `images-module-25/N25.8-retirer-un-ticket-z-non-signe`, `images-module-25/N25.8-retirer-un-ticket-z-non-signe-refus`, `images-module-25/N25.8-revoquer-une-societe`, `images-module-25/N25.8-revoquer-une-societe-refus` | Annuler une cession ; Société visée ; Ce que vous saisissez ; Ce qui va changer ; Avant ; Après ; Ce que verra la société ; Autres refus de cette procédure |

## Boutons qui ouvrent

- « Gestes à approuver » (N25.7) : N25.7 · À traiter : gestes à approuver
- « Codes saisis » (N25.7)
- « Pièces » (N25.7)
- « Demandes transmises » (N25.7)
- « Ouvertures demandées » (N25.7)
- « Commissions » (N25.7)

## Mène à

- `editeur/abonnements` : « Ouvrir »
- `editeur/connexion` : « Déconnexion »
- `editeur/ouvertures` : « Ouvrir »
- `editeur/recuperations` : « Ouvrir »
- `editeur/societes` : « Faire », « Ouvrir »
- `editeur/violations-et-demandes` : « Ouvrir »

## Tables

- `alertes_editeur` : une alerte de l'éditeur, une par cas, ouverte jusqu'à « Marquer traitée » ; née hors de son espace, seule la fonction de la base faite pour elle l'écrit, et elle rend l'uuid de l'alerte de même nature et de même référence qui existe déjà, ouverte ou traitée.
- `changements_fin_exercice` : un changement légal de la fin de l'exercice en cours d'une société, sur procès-verbal, par la procédure à deux opérateurs de l'éditeur, dans la transaction qui change `exercices` et `societes`.
- `gestes_a_deux` : un geste grave qu'un opérateur prépare et qu'un autre approuve ou refuse dans les 24 heures ; la tâche qui le fait échoir, sans opérateur, passe par sa fonction de la base.

## Lot

- L84, L107, L26

## Fichiers communs

- `commun/isolation`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/vitesse-et-tables-de-totaux`, `commun/emails-audit-et-fichiers`, `commun/outillage`, `commun/organisation`, `commun/espace-de-l-editeur`, `commun/demandes-repetees`, `commun/conservation`, `commun/calcul-des-ventes`, `commun/ouvertures-de-l-editeur`, `commun/verification-par-courrier`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`, `commun/commission-du-paiement-en-ligne`

## Points ouverts

- N25.8 montre « un seul opérateur » pour clore une inscription, corriger un territoire, libérer le SIRET d’un établissement fermé et refuser après les pièces ; administration-de-l-editeur.md:30 met ces gestes à deux.
- L’annulation d’une cession (Q25.10, administration-de-l-editeur.md:30) a son écran N25.8 sans action à son nom dans `gestes_a_deux`.

## Règles

<!-- RÈGLES -->
administration-de-l-editeur.md:89

---
paths:
  - "app/Filament/Editeur/Resources/Societe*/**"
  - "tests/Feature/Editeur/Societes/**"
  - "tests/Browser/Editeur/Societes/**"
  - "**/*{SuspensionSociete,SuspensionEtablissement,MiseEnDemeure,FormulePropre,InterventionDeLEditeur}*"
  - "**/*{SuspensionSociete,SuspensionEtablissement,MiseEnDemeure,FormulePropre,InterventionDeLEditeur}*/**"
  - "database/migrations/*_create_suspensions_societe_table.php"
  - "database/migrations/*_create_tarifs_propres_table.php"
---

# Sociétés, fiche d’une société et suspension par l’éditeur

Recherche des sociétés (SIREN, SIRET, dénomination, adresse du propriétaire), fiche d’une société, de ses établissements, de ses comptes et de son abonnement (N25.4, N25.21) sans donnée d’activité, mise en demeure, suspension et levée par l’éditeur (e-mails EM25.8 et EM25.9), forfait propre à une société. Table : suspensions_societe ; lectures permises des lignes 87-88. Ce que montre la fiche hors d’une ouverture est dans commun/ouvertures-de-l-editeur (ADM46), ce qu’elle montre de l’abonnement dans commun/espace-de-l-editeur (ADM97) ; les formulaires des procédures ouverts depuis la fiche sont dans editeur/a-traiter. Forfait propre d’une société, fixé dans sa fiche : tarifs_propres (ADM32).

## Boutons qui l’ouvrent

- « Sociétés » (entrée de menu) : administrateur de l’éditeur, opérateur
- « Fiche d’une société (Établissements, Comptes, Abonnement, Ouvertures, Procédures, Vérification) » (sous-menu) : administrateur de l’éditeur, opérateur
- « Suspendre ou lever une suspension (société ou établissement) » (page hors menu) : administrateur de l’éditeur, opérateur (geste à deux)
- « Écrire un forfait propre à une société » (page hors menu) : administrateur de l’éditeur, opérateur (geste à deux)

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Préparer | N25.10, N25.21 | Prépare la mise en demeure, la suspension d’une société ou d’un établissement, sa levée, ou un forfait propre ; à l’approbation d’un second opérateur, le geste s’écrit. | `gestes_a_deux`, `suspensions_societe`, `tarifs_propres`, `societes`, `etablissements` | ADM30, ADM32, ADM55, ADM56, ADM58 |
| Préparer le retrait | N25.21 | La fenêtre prépare le retrait du forfait propre ; à l’approbation d’un second opérateur, la société revient aux prix publics. | `gestes_a_deux`, `tarifs_propres` | ADM30, ADM32 |

### Sans effet

- Répondre à l’éditeur
- Préparer une suspension
- Écrire un forfait propre
- Envoyer un courrier
- Clore l’inscription
- Lever la suspension
- Suspendre cet établissement
- Suspendre maintenant
- Préparer un changement
- Préparer une récupération
- Ouvrir un accès
- Voir le geste approuvé
- Chercher
- Ouvrir dans « Abonnements »

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| EM25.8 | `images-module-25/EM25.8-email-mise-en-demeure-de-l-editeur` |  |
| EM25.9 | `images-module-25/EM25.9-email-l-etablissement-est-suspendu`, `images-module-25/EM25.9-email-la-suspension-est-levee`, `images-module-25/EM25.9-email-votre-societe-est-suspendue-par-l-editeur` |  |
| N25.10 | `images-module-25/N25.10-etat-levee`, `images-module-25/N25.10-etat-mise-en-demeure-envoyee`, `images-module-25/N25.10-etat-prete-a-suspendre`, `images-module-25/N25.10-etat-suspendue`, `images-module-25/N25.10-suspension-etablissement`, `images-module-25/N25.10-suspension-levee`, `images-module-25/N25.10-suspension-refus-procedure-en-cours`, `images-module-25/N25.10-suspension-sans-preavis`, `images-module-25/N25.10-suspension-societe` | Suspension de SARL Atelier Morel ; État de la suspension ; Ce que verra la société ; Suspendre un établissement ; Ce que vous saisissez ; Lever la suspension ; Suspendre une société |
| N25.21 | `images-module-25/N25.21-ecrire-formule-propre`, `images-module-25/N25.21-fiche-abonnement-formule-propre-en-vigueur`, `images-module-25/N25.21-fiche-abonnement-sans-formule-propre` | Écrire un forfait propre ; La société ; Forfait propre ; Ce qui va changer ; Avant ; Après ; Ce que verra la société ; SAS Logistique Rivage |
| N25.3 | `images-module-25/N25.3-societes-aucun-resultat`, `images-module-25/N25.3-societes-liste`, `images-module-25/N25.3-societes-trop-court`, `images-module-25/N25.3-societes-vide` | Sociétés |
| N25.4 | `images-module-25/N25.4-fiche-societe-attente`, `images-module-25/N25.4-fiche-societe-close`, `images-module-1d/images-module-25-N25.4-fiche-societe-essai`, `images-module-25/N25.4-fiche-societe-mise-en-demeure`, `images-module-25/N25.4-fiche-societe-resiliee`, `images-module-25/N25.4-fiche-societe-revoquee`, `images-module-25/N25.4-fiche-societe-suspendue-editeur`, `images-module-25/N25.4-fiche-societe-suspendue-impaye`, `images-module-25/N25.4-fiche-societe-validee`, `images-module-25/N25.4-fiche-societe-validee-abonnement`, `images-module-25/N25.4-fiche-societe-validee-comptes`, `images-module-25/N25.4-fiche-societe-validee-etablissements`, `images-module-25/N25.4-fiche-societe-validee-ouvertures`, `images-module-25/N25.4-fiche-societe-validee-procedures`, `images-module-25/N25.4-fiche-societe-validee-verification` | SARL Atelier Nord ; Identité ; État ; SAS Cobalt Atelier ; SAS Maison Ferrand ; Brasserie du Quai ; SARL Delta Services ; SARL Atelier Morel |
| N25.5 | `images-module-25/N25.5-fiche-compte-administrateur`, `images-module-25/N25.5-fiche-compte-proprietaire` | L. Fontaine ; Dernières connexions ; S. Haddad |

## Boutons qui ouvrent

- « Identité et état » (N25.21) : N25.4 · Fiche d’une société : Validée
- « Établissements » (N25.21) : N25.4 · Fiche d’une société : Validée · Établissements
- « Comptes » (N25.21) : N25.4 · Fiche d’une société : Validée · Comptes
- « Vérification » (N25.21) : N25.4 · Fiche d’une société : Validée · Vérification
- « Abonnement » (N25.21)
- « Procédures » (N25.21) : N25.4 · Fiche d’une société : Validée · Procédures
- « Ouvertures » (N25.21) : N25.4 · Fiche d’une société : Validée · Ouvertures
- « Chercher » (N25.3) : N25.3 · Sociétés : liste

## Mène à

- `editeur/a-traiter` : « Clore l’inscription », « Envoyer un courrier »
- `editeur/abonnements` : « Procédures »
- `editeur/connexion` : « Déconnexion »
- `editeur/ouvertures` : « Ouvrir un accès »

## Tables

- `suspensions_societe` : suspension d'une société, pour impayé ou par l'éditeur, ou d'un seul de ses établissements par l'éditeur, avec la mise en demeure qui la précède ; un jour suspendu ne se facture pas.
- `tarifs_propres` : forfait propre d'une société, que l'éditeur lui accorde par un accord écrit : ses prix datés, à la place des prix publics ; ses fonctions restent au prix public, sous ce plafond.

## Lot

- L84, L83

## Fichiers communs

- `commun/isolation`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/vitesse-et-tables-de-totaux`, `commun/emails-audit-et-fichiers`, `commun/outillage`, `commun/organisation`, `commun/espace-de-l-editeur`, `commun/demandes-repetees`, `commun/conservation`, `commun/ouvertures-de-l-editeur`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`

## Règles

### Administration de l'éditeur

- [ADM54] Suspension par l'éditeur (décision de Claude) :
  - [ADM55] D'une société ou d'un seul établissement, par deux opérateurs, pour un motif d'une liste fermée : sécurité, fraude ou usage contraire aux conditions, décision d'une autorité ou de justice, demande du représentant légal ; avec sa justification et, sauf la demande, sa pièce.
  - [ADM56] Une mise en demeure de huit jours la précède, par e-mail et « À faire », avec le motif et ce qu'il faut faire, sauf pour la sécurité, une décision d'une autorité qui l'ordonne ou une fraude en cours ; la suspension se notifie le jour même, par e-mail et bandeau, au propriétaire et aux administrateurs de tous les établissements, avec la catégorie du motif et « Contacter l'éditeur » ; les autres comptes ne voient que le bandeau (décision de Claude, option recommandée).
  - [ADM57] Un établissement suspendu par l'éditeur est en lecture seule, le reste de la société continuant ; son bandeau dit « Cet établissement est suspendu par l'éditeur depuis le JJ/MM/AAAA. » ; il se ferme encore, ne se rouvre ni ne se modifie.
  - [ADM58] Seul l'éditeur la lève, par deux opérateurs, notifiée de même ; ni une réouverture ni un paiement ne la lèvent. Un jour où elle court ne compte pas dans l'abonnement de la société ou de l'établissement suspendu, quel que soit le motif ; le motif qui fait d'une suspension une faute de la société et le remboursement à l'année d'une suspension sans faute : voir « Abonnements », « suspension par l'éditeur, de la société », et « Abonnements · forfait et fonctions », « Établissements du forfait ».
  - [ADM59] La suspension pour impayé se distingue : motif l'impayé, levée d'elle-même au paiement du reste dû des factures échues, au niveau de la société seulement (voir « Abonnements ») ; les deux peuvent courir ensemble, avec les mêmes effets (décision de Claude, option recommandée).

### Administration de l'éditeur · Lectures permises hors portée

- [ADM87] La recherche des sociétés, et l'examen exceptionnel d'un SIREN, lisent `societes`, `sirets_etablissements` et `users` (SIREN, SIRET, dénomination, adresse de connexion du propriétaire), jamais une donnée d'activité.
- [ADM88] La fiche d'une société, de ses établissements et de ses comptes se lit par l'uuid de la société, avec les seuls champs de « Ouverture », jamais une table d'activité.

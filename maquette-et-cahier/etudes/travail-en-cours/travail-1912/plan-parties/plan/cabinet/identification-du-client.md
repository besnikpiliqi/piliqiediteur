---
paths:
  - "app/Filament/Cabinet/**/Dossier/Vigilance*"
  - "app/Domain/Cabinets/**/Vigilance*"
  - "tests/Feature/Cabinets/Vigilance*"
  - "tests/Browser/Cabinet/Vigilance*"
  - "database/migrations/*_create_beneficiaires_effectifs_table.php"
  - "database/migrations/*_create_relations_dossier_table.php"
  - "database/migrations/*_create_vigilances_lcbft_table.php"
---

# Identification du client

Étape 1 de la mise en place : identification du client et de son bénéficiaire effectif, niveau de risque, vigilance anti-blanchiment du dossier, avant d'accepter la mission.

## Boutons qui l’ouvrent

- « Vérifier l’identité » (étape) : Signataire du dossier, responsable du dispositif anti-blanchiment et propriétaire du cabinet ; le chef de mission et le collaborateur comptable y déposent sans lire

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Accepter | N26.22 | Accepte la demande de lien : le lien naît avec les établissements et les autorisations proposés, et le dossier naît ou se relie, sans équipe. | `invitations_cabinet`, `liens_cabinet`, `autorisations_cabinet`, `etablissements_cabinet`, `dossiers_cabinet`, `relations_dossier`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements`, `users`, `exercices`, `demandes_documents`, `questions_dossier`, `questions_pieces`, `fils_messages`, `telechargements_documents`, `honoraires_a_facturer` | cabinets.md:43, cabinets.md:55, equipe-du-cabinet.md:61, equipe-du-cabinet.md:63, caisse-et-clotures.md:88, cabinets.md:77 |
| Enregistrer la revue | N26.22 | Enregistre la revue annuelle : garder ou ne pas garder la mission, et date la suivante. | `vigilances_lcbft` | equipe-du-cabinet.md:30, equipe-du-cabinet.md:51 |
| Envoyer pour signature | R9.4 | Le signataire signe la lettre de mission et l’envoie au client. | `lettres_mission` | equipe-du-cabinet.md:69 |
| Enregistrer l’identification | R9.4 | Enregistre l’identification du client, son bénéficiaire effectif, le niveau de risque et les pièces. | `vigilances_lcbft`, `beneficiaires_effectifs`, `pieces_dossier`, `place_documents` | equipe-du-cabinet.md:30, equipe-du-cabinet.md:50, place-des-documents.md:25 |
| Enregistrer | N26.22 | Note la date de fin de la relation, ou que la relation continue hors de PILIQI. | `relations_dossier` | equipe-du-cabinet.md:76 |
| Refuser la mission | WC5 | Refuse la mission : le lien prend fin et les cinq ans de la vigilance partent de cette date. | `liens_cabinet`, `dossiers_cabinet`, `relations_dossier`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements`, `exercices`, `demandes_documents`, `questions_dossier`, `questions_pieces`, `fils_messages`, `telechargements_documents`, `honoraires_a_facturer` | cabinets-suite.md:37, equipe-du-cabinet.md:76, caisse-et-clotures.md:88 |
| Refuser | N26.22 | Refuse la demande de lien : aucun lien ni dossier ne naît. | `invitations_cabinet` | cabinets.md:43, cabinets.md:96 |
| Donner mon accord | R9.4 | Le responsable du dispositif ou le propriétaire donne l’accord qu’exige une personne politiquement exposée ou un pays listé. | `vigilances_lcbft` | equipe-du-cabinet.md:30 |
| Désigner | R13.4 | Bouton de la page du fond : désigne le responsable du dispositif anti-blanchiment (action de `cabinet/membres-et-equipes`). | `cabinets` | equipe-du-cabinet.md:24 |
| Enregistrer les délais | R13.4 | Enregistre le délai de revue de chaque niveau de risque. | `reglages_cabinet` | equipe-du-cabinet.md:51 |

### Sans effet

- Reprendre l’identité légale
- Préparer le bilan d’ouverture
- Composer l’équipe
- Noter la date
- Vérifier l’identité
- Inviter le client
- Choisir un fichier
- Inviter un client
- Mettre fin au lien

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| N26.22 | `images-module-26b/N26.22-noter-date-fin-relation-avec-client`, `images-module-26b/N26.22-noter-date-fin-relation-avec-client-apres`, `images-module-26b/N26.22-revue-annuelle-vigilance-dossier`, `images-module-26b/N26.22-revue-annuelle-vigilance-dossier-apres` | Accueil ; Votre société ; À faireiCalculé à l’affichage à partir de l’état des dossiers : une action faite disparaît de la liste.Chaque ligne d’éc ; Mes signatures ; Échéances à venir ; Activité réce… |
| R13.4 | `images-module-1d/images-module-13-R13.4-delai-de-revue-de-la-vigilance` | Membres et équipes ; Responsable du dispositif anti-blanchiment ; Délai de revue de la vigilance |
| R9.4 | `images-module-1d/images-module-09-R9.4-fenetre-donner-mon-accord`, `images-module-09/R9.4-identification-du-client-vigilance`, `images-module-09/R9.4-identification-du-client-vigilance-apres` | SARL Boulangerie des Quais ; Mise en place du dossier ; Étapes ; Paramétré automatiquement ; Prochaines obligations |
| WC5 | `images-module-1d/images-module-13-WC5-noter-le-refus-de-la-mission` | SAS Atelier Morel ; Fiche du dossier ; IdentitéiIdentité légale et réglages fiscaux communs du client : ils se lisent dans la société par le lien, avec « lu le ; Fiscalité ; Mission et équipe ; Socia… |

## Boutons qui ouvrent

- « i » (N26.22)
- « Tout 43 » (N26.22)
- « Urgent 8 » (N26.22)
- « En attente 22 » (N26.22)
- « Pour information 13 » (N26.22)
- « Tous 8 » (N26.22)
- « Liés 7 » (N26.22)
- « Liens terminés 1 » (N26.22)
- « Membres 7 » (R13.4)
- « Tous 7 » (R13.4)
- « Actifs 6 » (R13.4)
- « Retirés 1 » (R13.4)
- « Mise en place » (R9.4)
- « Fiche du dossier » (R9.4)
- « Lettre de mission » (R9.4)
- « Pièces » (WC5)
- « Comptes » (WC5)

## Mène à

- `cabinet/accueil` : « Afficher », « Annuler », « Fermer »
- `cabinet/banque` : « Banque », « Ouvrir »
- `cabinet/conseil-et-is` : « Conseil et IS »
- `cabinet/controles` : « Contrôles », « Ouvrir »
- `cabinet/dossiers` : « Dossiers », « Invitations et demandes »
- `cabinet/echanges` : « Ouvrir », « Ouvrir les échanges », « Échanges »
- `cabinet/echeancier` : « Échéancier »
- `cabinet/ecritures` : « Écritures »
- `cabinet/fiche` : « Mettre fin au lien », « Ouvrir »
- `cabinet/foyer-fiscal` : « Fiche »
- `cabinet/inviter-le-client` : « Annuler », « Fermer », « Inviter un client », « Ouvrir »
- `cabinet/juridique` : « Juridique », « Ouvrir »
- `cabinet/membres-et-equipes` : « Composer l’équipe », « Désigner », « Enregistrer les délais », « Fiche », « Nouveau membre », « Voir la fiche », « Équipes des dossiers 9 »
- `cabinet/mission` : « Envoyer pour signature », « Mission », « Ouvrir », « Relire »
- `cabinet/paie-et-dsn` : « Paie et DSN »
- `cabinet/pieces` : « Ouvrir »
- `cabinet/synthese` : « Ouvrir », « Synthèse »
- `cabinet/ventes-et-achats` : « Ventes et achats »
- `societe/charges` : « 2 charges à valider », « Charges », « Ouvrir »
- `societe/tenue-de-l-exercice` : « Préparer le bilan d’ouverture »
- `societe/tva` : « Crédit de TVA de départ à vérifier », « TVA »

## Tables

- `beneficiaires_effectifs` : un bénéficiaire effectif du client d'un dossier, saisi par le cabinet.
- `relations_dossier` : une relation d'affaires du cabinet avec le client d'un dossier, une par lien, née avec lui ; sa fin date la conservation de la vigilance.
- `vigilances_lcbft` : la vigilance anti-blanchiment d'un dossier : à l'entrée en relation puis à chaque revue, l'identité du client, son niveau de risque, les diligences et la décision ; aucune colonne ne dit qu'une déclaration de soupçon a été faite.

## Lot

- L47, L53, L69

## Fichiers communs

- `commun/cabinet-hors-des-etablissements`, `commun/cabinets-et-liens`, `commun/conservation`, `commun/demandes-repetees`, `commun/developpement-et-securite`, `commun/dossiers-du-cabinet`, `commun/ecrans-et-gestes`, `commun/emails-audit-et-fichiers`, `commun/equipe-du-cabinet`, `commun/isolation`, `commun/isolation-cabinets`, `commun/organisation`, `commun/outillage`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`

## Règles

<!-- RÈGLES -->

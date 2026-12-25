---
paths:
  - "app/Filament/Cabinet/Pages/Accueil*"
  - "app/Domain/Cabinets/**/AFaire*"
  - "app/Domain/TableauDeBord/**/*Cabinet*"
  - "tests/Feature/Cabinets/Accueil*"
  - "tests/Browser/Cabinet/Accueil*"
  - "app/Domain/TableauDeBord/**/BonjourExpertComptable*"
  - "app/Filament/Societe/**/Bonjour*"
  - "tests/**/BonjourExpertComptable*"
---

# Accueil

Page d'arrivée de l'espace comptable : « À faire », les dossiers, les pièces, échéances et réponses reçues ; l'expert-comptable déclaré y voit sa seule société.

## Boutons qui l’ouvrent

- « Accueil » (entrée de menu) : Tout compte du cabinet : le propriétaire et chaque membre, selon ses rôles ; le bloc « Votre société » et les entrées de l’abonnement, des données personnelles et de l’éditeur au propriétaire seul ; l’expert-comptable déclaré et ses membres, avec le seul dossier de leur société
- « Espace du cabinet (menu du compte) » (entrée de menu) : Tout compte du cabinet, depuis le panneau de l'établissement du cabinet ou l'espace de sa société

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Accepter | R13.1, R15.2 | Accepte la demande de lien : le lien naît avec les établissements et les autorisations proposés, et le dossier naît ou se relie, sans équipe. | `invitations_cabinet`, `liens_cabinet`, `autorisations_cabinet`, `etablissements_cabinet`, `dossiers_cabinet`, `relations_dossier`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements`, `users`, `exercices`, `demandes_documents`, `questions_dossier`, `questions_pieces`, `fils_messages`, `telechargements_documents`, `honoraires_a_facturer` | CAB43, CAB55, EQC61, EQC63, CAC88, CAB77 |
| Refuser | R13.1, R15.2 | Refuse la demande de lien : aucun lien ni dossier ne naît, et la société attend 7 jours avant de la renouveler. | `invitations_cabinet` | CAB43, CAB96 |
| Noter la CA3 | N14.3 | Note la CA3 déposée hors de PILIQI, avec la double authentification, et passe son écriture de liquidation. | `declarations_fiscales`, `valeurs_declaration`, `remboursements_credit_tva`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `fichiers_en_controle_societe` | DTV52, DTV53, DTV54, CPT52 |

### Sans effet

- Demander le courrier
- Saisir le code du courrier recommandé
- Faire contrôler votre code d’activité 69.20Z
- Faire vérifier votre inscription au tableau de l’Ordre
- Créer vos membres et déclarer vos experts-comptables
- Inviter vos clients
- Composer l’équipe
- Noter la date
- Faire contrôler votre code d’activité (69.20Y ou 69.20Z)
- Composer l’équipe de chaque dossier
- Choisir le régime de TVA
- Répondre
- Inviter un client
- Faire vérifier votre inscription à l’Ordre

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| E3.5 | `images-module-03/E3.5-menu-du-cabinet-version-des-regles` | Cabinet Exemple ; Bonjour Claire D. ; Vos étapes ; Vérification du cabinet ; Vos clients |
| N13.2 | `images-module-13/N13.2-dossier-sans-role-page-introuvable` | Page introuvable. |
| N13.3 | `images-module-13/N13.3-page-accueil-vue-ib-ines-b` | Accueil ; À faireiCalculé à l’affichage à partir de l’état des dossiers : une action faite disparaît de la liste.Chaque ligne d’éc ; Échéances à venir ; Activité récente de vos dossiers ; Mes dossiers |
| N14.3 | `images-module-1d/images-module-14-N14.3-bonjour-expert-comptable` | Accueil ; À faire ; Factures à encaisser ; Pièces traitées |
| R13.1 | `images-module-1d/images-module-26b-F26.22-R13.1-accueil-proprietaire`, `images-module-1d/images-module-13-R13.1-accueil-cabinet-non-actif`, `images-module-13/R13.1-accueil-cabinet-suspendu`, `images-module-1d/images-module-13-R13.1-accueil-essai`, `images-module-13/R13.1-accueil-proprietaire-etapes-depliees`, `images-module-1d/images-module-13-R13.1-accueil-sans-dossier` | Accueil ; Votre société ; À faireiCalculé à l’affichage à partir de l’état des dossiers : une action faite disparaît de la liste.Chaque ligne d’éc ; Mes signatures ; Échéances à venir ; Activité réce… |
| R13.2 | `images-module-18/F18.2-R13.2-accueil-assistante-paie`, `images-module-26b/F26.22-R13.2-accueil-chef-de-mission`, `images-module-13/R13.2-accueil-membre-sans-role` | Accueil ; À faire ; Activité récente de vos dossiers ; Mes dossiers ; À faireiCalculé à l’affichage à partir de l’état des dossiers : une action faite disparaît de la liste.Chaque ligne d’éc ; Mes si… |
| R15.2 | `images-module-1d/images-module-18-F18.2-R15.2-a-faire-du-cabinet`, `images-module-18/F18.2-R15.2-a-faire-filtre-par-dossier`, `images-module-26b/F26.22-R15.2-a-faire-borne-au-role`, `images-module-15/R15.2-a-faire-borne-au-role`, `images-module-15/R15.2-a-faire-vide` | Accueil ; Votre société ; À faireiCalculé à l’affichage à partir de l’état des dossiers : une action faite disparaît de la liste.Chaque ligne d’éc ; Mes signatures ; Échéances à venir ; Activité réce… |

## Boutons qui ouvrent

- « Retour à l’accueil » (N13.2) : R13.2 · Accueil du cabinet · membre sans rôle
- « i » (N13.3)
- « Tout 29 » (N13.3)
- « Urgent 4 » (N13.3)
- « En attente 19 » (N13.3)
- « Pour information 6 » (N13.3)
- « Afficher » (R13.1) : R13.1 · Accueil du cabinet · étapes dépliées · PILIQI
- « Tout 43 » (R13.1)
- « Urgent 8 » (R13.1)
- « En attente 22 » (R13.1)
- « Pour information 13 » (R13.1)
- « Tous 8 » (R13.1)
- « Liés 7 » (R13.1)
- « Liens terminés 1 » (R13.1)
- « Masquer » (R13.1) : R13.1 · Accueil du cabinet · propriétaire
- « Tout 34 » (R13.2)
- « Pour information 8 » (R13.2)
- « Ouvrir l’administration de la société » (R15.2) : R13.1 · Accueil du cabinet · propriétaire
- « Tout 46 » (R15.2)
- « En attente 25 » (R15.2)

## Mène à

- `acces/connexion` : « Déconnexion »
- `acces/demonstration` : « Voir la démonstration »
- `cabinet/banque` : « Ouvrir »
- `cabinet/comptes` : « Ouvrir »
- `cabinet/controles` : « Ouvrir »
- `cabinet/dossiers` : « Invitations et demandes », « Inviter vos clients », « Ouvrir »
- `cabinet/echanges` : « Ouvrir », « Ouvrir les échanges »
- `cabinet/echeancier` : « Échéancier »
- `cabinet/fiche` : « Ouvrir »
- `cabinet/identification-du-client` : « Noter la date », « Ouvrir »
- `cabinet/inviter-le-client` : « Inviter un client », « Ouvrir »
- `cabinet/juridique` : « Ouvrir »
- `cabinet/membres-et-equipes` : « Composer l’équipe », « Composer l’équipe de chaque dossier », « Créer vos membres et déclarer vos experts-comptables », « Membres et équipes », « Voir la fiche »
- `cabinet/mission` : « Ouvrir »
- `cabinet/paie-et-dsn` : « Noter la date », « Ouvrir »
- `cabinet/pieces` : « Ouvrir »
- `cabinet/synthese` : « Ouvrir », « Ouvrir le dossier »
- `cabinet/ventes-et-achats` : « Ouvrir »
- `cabinet/verification` : « Demander le courrier », « Faire contrôler votre code d’activité 69.20Z », « Faire vérifier votre inscription au tableau de l’Ordre », « Faire vérifier votre inscription à l’Ordre », « Saisir le code du courrier recommandé », « Voir la vérification »
- `societe/charges` : « 2 charges à valider », « 5 charges à valider », « Ouvrir », « Ouvrir les charges »
- `societe/ecritures` : « Ouvrir »
- `societe/tableau-de-bord` : « Ouvrir l’administration de la société »
- `societe/tva` : « Crédit de TVA de départ à vérifier », « Ouvrir », « Ouvrir la TVA »

## Tables

- Aucune à elle.

## Lot

- L46, L48, L63, L69, L71, L50

## Fichiers communs

- `commun/a-faire`, `commun/cabinet-hors-des-etablissements`, `commun/cabinets-et-liens`, `commun/conservation`, `commun/developpement-et-securite`, `commun/dossiers-du-cabinet`, `commun/ecrans-et-gestes`, `commun/emails-audit-et-fichiers`, `commun/equipe-du-cabinet`, `commun/isolation`, `commun/isolation-cabinets`, `commun/organisation`, `commun/outillage`, `commun/versions-des-regles-fiscales`, `commun/vitesse-et-tables-de-totaux`, `commun/fichiers-recus-et-place`, `commun/isolation-espace-de-la-societe`, `commun/demandes-repetees`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

### Vendeurs et tableau de bord

- [TDB90] Accueil de l'espace d'un cabinet d'expertise comptable : un bloc « Votre société », pour le propriétaire seul, dit le nombre des entrées de l'« À faire » de l'espace de la société du cabinet, dont les urgentes, avec « Ouvrir l'administration de la société », qui y mène dans le même onglet ; il ne lit que la société du cabinet (décision de Claude, option recommandée).
  - [TDB91] Dans un cabinet d'expertise comptable, les entrées de l'« À faire » de l'abonnement, des données personnelles du cabinet et de l'éditeur (voir « Vendeurs et tableau de bord ») se montrent à son propriétaire à l'accueil de l'espace du cabinet, où sont ses pages « Abonnement » et « Données personnelles » (voir « Écrans »), et non dans l'espace de sa société ; le bloc « Votre société » ne les compte pas (décision de Claude, option recommandée).

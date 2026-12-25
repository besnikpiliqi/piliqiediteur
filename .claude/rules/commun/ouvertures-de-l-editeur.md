---
paths:
  - "app/Domain/Editeur/**"
  - "app/Filament/Editeur/**"
  - "app/Filament/Societe/**/*Assistance*"
  - "tests/Feature/Editeur/Ouvertures/**"
  - "**/*{OuvertureEditeur,LectureOuverture,CadreRouge,AssistanceDePiliqi}*"
  - "**/*{OuvertureEditeur,LectureOuverture,CadreRouge,AssistanceDePiliqi}*/**"
---

# Accès de l’éditeur aux données d’une société

Ouverture : l’accès de l’éditeur aux données d’une société, côté éditeur et côté propriétaire (« Assistance de PILIQI »), ce que montre la fiche d’une société hors d’une ouverture, et sa lecture permise.

## Règles

### Administration de l'éditeur

- [ADM40] Ouverture : l'accès de l'éditeur aux données d'une société (décision de Claude) :
  - [ADM41] L'éditeur ne lit les données métier d'une société que par une ouverture : à la demande du propriétaire (« Assistance de PILIQI », double authentification ; prise par un opérateur dans les sept jours, sinon échue) ; pour un incident couvert par l'instruction écrite au contrat de sous-traitance (deux opérateurs, propriétaire prévenu au début par e-mail, « À faire » et cloche) ; ou pour une réquisition d'une autorité, demande de l'administration fiscale comprise (deux opérateurs, pièce déposée, réponse par un export limité à ce qu'elle désigne, jamais une navigation).
  - [ADM42] Elle vise l'espace de la société, qui ne montre que les pages de la société (comptabilité, charges, TVA, équipe, réglages), jamais un document d'un établissement, ou un établissement qu'elle nomme ; en lecture seule, dans un cadre rouge, par l'opérateur qui l'a prise, 24 heures au plus, sans prolongation ; ni écriture, ni e-mail, ni téléchargement hors de l'export d'une réquisition ; chaque page lue s'inscrit, l'objet par son uuid.
  - [ADM43] Jamais lus : empreintes de mot de passe, secrets de double authentification, jetons et codes, IBAN entier, pièces d'identité et justificatifs déposés par la société, données des salariés et des foyers fiscaux, messages entre la société et son cabinet, caisse personnelle d'un vendeur hors de ses totaux.
  - [ADM44] Le propriétaire voit dans « Assistance de PILIQI » chaque ouverture, son origine, son motif, son début, sa fin et ses pages lues, et la ferme ; son journal d'audit en porte le début, la fin et le nombre de pages lues.
  - [ADM45] Une réquisition ne se cache au propriétaire que sur l'interdiction expresse et écrite de l'autorité, déposée en pièce, jusqu'à la date qu'elle dit ou, à défaut, un an, puis l'éditeur redemande, l'administrateur de l'éditeur prévenu un mois avant, un seul opérateur notant la prolongation avec sa pièce ; à la fin de l'interdiction, le propriétaire est prévenu et lit l'ouverture (décision de Claude, option recommandée).
  - [ADM46] Hors d'une ouverture, rien de l'activité d'une société ne se lit, hors ses factures et avoirs de PILIQI (ADM97, « De l'abonnement d'une société ») et ses commissions de chaque paiement en ligne, à l'onglet « Commissions » de « Factures de PILIQI », lues par la seule fonction de la base de « Commission du paiement en ligne », qui ne rend que leurs colonnes (date, société (uuid, dénomination, SIREN), établissement tel que la facture des commissions le nomme (nom et code), référence PILIQI du paiement, taux, somme retenue, état et numéro de sa facture) et leurs totaux de chaque mois, jamais un client, un identifiant de Stripe ni le montant du paiement, chaque lecture au journal de l'éditeur, et ce que disent les entrées de « À traiter » de la commission (ADM31, « Lectures permises hors portée » ; voir « Commission du paiement en ligne ») (chaque commission montrée : décision de l'éditeur ; colonnes et fonction : décision de Claude, option recommandée) : la fiche d'une société ne montre que son identité, ses établissements (nom, code, SIRET, territoire, activités, état), ses comptes (nom, rôle, adresse de connexion du propriétaire, double authentification en service ou non, dernière connexion), sa vérification, son abonnement, ses procédures et ses ouvertures, jamais un montant, un nombre de documents, un client ni un produit (décision de Claude, option recommandée) ; seules les statistiques comptent des documents, sans société (décision de Claude, option recommandée).

### Administration de l'éditeur · Lectures permises hors portée

- [ADM90] Une ouverture lit, en lecture seule et le temps de l'ouverture, le seul espace de la société ou le seul établissement qu'elle nomme, jamais les pages de « Jamais lus ».

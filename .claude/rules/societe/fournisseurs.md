---
paths:
  - "app/Domain/Contacts/**/Fournisseur*"
  - "app/Domain/Contacts/**/RibFournisseur*"
  - "app/Domain/Contacts/**/PieceJointeFournisseur*"
  - "app/Domain/Contacts/**/ImportFournisseur*"
  - "app/Filament/Societe/**/Fournisseurs*"
  - "tests/**/Fournisseurs*"
  - "database/migrations/*_create_fournisseurs_table.php"
  - "database/migrations/*_create_imports_fournisseurs_table.php"
  - "database/migrations/*_create_lignes_import_fournisseurs_table.php"
  - "database/migrations/*_create_pieces_jointes_fournisseurs_table.php"
  - "database/migrations/*_create_rib_fournisseurs_table.php"
---

# Fournisseurs

Fiches des fournisseurs, propres à la société et partagées par ses établissements : identité, comptes bancaires et leur confirmation par le propriétaire, pièces jointes, contacts.

## Boutons qui l’ouvrent

- « Fournisseurs » (entrée de menu) : Propriétaire et l’administrateur coché « Gérer les fournisseurs de la société »
- « Fournisseurs (panneau de l’établissement) » (entrée de menu) : Comptes de l’établissement qui peuvent lire ou gérer les fournisseurs

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Archiver | C21b.2, E20.4, E20.5, E20.7, E4.8, N20.1, N20.3, N20.5, N4.1, N4.2, N4.7 | Confirmé, archive la fiche, qui n’est plus proposée dans les établissements. | `fournisseurs` | CAT89, CAT90 |
| Restaurer | E20.5, N20.3, N20.5, N4.1, N4.2 | Restaure la fiche archivée. | `fournisseurs` | CAT89 |
| Retirer | E20.5, N20.1, N20.5 | Retire un document de la fiche, gardé et marqué « Retiré ». | `pieces_jointes_fournisseurs` | CAT102 |
| Créer | E20.4, E4.8 | Crée la fiche du fournisseur pour toute la société. | `fournisseurs` | CAT85, CAT92 |
| Ajouter 3 fichiers | N20.1 | Envoie les fichiers au contrôle, puis les joint aux documents de la fiche. | `fichiers_en_controle_societe`, `pieces_jointes_fournisseurs`, `place_documents` | CAT102 |
| Enregistrer le compte | N20.3 | Avec le code de la double authentification, enregistre le compte, « À confirmer » s’il vient d’un administrateur. | `rib_fournisseurs` | CAT103, CAT105 |
| Confirmer | N20.3 | Le propriétaire confirme le compte à confirmer, qui devient le compte en cours, avec la double authentification. | `rib_fournisseurs` | CAT105, CEQ100 |
| Refuser le compte | N20.3 | Le propriétaire refuse le compte avec son motif et la double authentification ; l’ancien reste en cours. | `rib_fournisseurs` | CAT105, CEQ100 |
| Enregistrer | E20.5, N20.4, N20.5, N4.1, N4.8 | Enregistre la fiche modifiée, contact compris. | `fournisseurs` | CAT85, CAT100 |
| Importer 2 fiches | N4.7 | Applique l’import : crée les fiches des lignes retenues. | `fournisseurs`, `imports_fournisseurs`, `lignes_import_fournisseurs` | CAT76, CAT78 |
| Choisir un fichier | N4.7 | Lit le fichier de fournisseurs déposé et garde ses lignes contrôlées pour l’aperçu. | `imports_fournisseurs`, `lignes_import_fournisseurs` | CAT78 |

### Sans effet

- Exporter
- Modifier
- Écrire
- Télécharger
- Ajouter un document
- Descendre
- Remplacer
- Remonter
- Changer de compte
- Confirmer le compte
- Refuser
- Enregistrer un compte
- Copier l’IBAN
- Importer

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| C21b.2 | `images-module-1d/images-module-22-C21b.2-menu-de-l-administrateur-d-une-selection` | Fournisseurs |
| E20.4 | `images-module-1d/images-module-20-E20.4-072-nouveau-fournisseur-contact`, `images-module-1d/images-module-20-E20.4-fiche-fournisseur-de-l-etablissement-contact` | Nouveau fournisseur ; Mobilteile Großhandel GmbH ; Factures d’achat |
| E20.5 | `images-module-20/E20.5-fiche-fournisseur-archivee-compte-et-documents`, `images-module-20/E20.5-fiche-fournisseur-de-la-societe-contact-compte-et-documents`, `images-module-20/E20.5-nouveau-fournisseur-contact-et-fonction` | Distrimobile France Archivé ; Compte bancaire ; Achats par établissement ; Documents ; Distrimobile France ; Fournisseurs |
| E20.7 | `images-module-20/E20.7-fournisseurs-de-la-societe-aucun-compte-a-confirmer`, `images-module-20/E20.7-fournisseurs-de-la-societe-filtres-compte`, `images-module-20/E20.7-fournisseurs-de-la-societe-sans-revente` | Fournisseurs |
| E26.5 | `images-module-1d/images-module-26-E26.5-liste-fournisseurs-telephone` | Fournisseurs |
| E4.7 | `images-module-1d/images-module-04-E4.7-fournisseurs-colonne-siren-et-pays` | Fournisseurs |
| E4.8 | `images-module-1d/images-module-04-E4.8-fiche-fournisseur-de-l-etablissement`, `images-module-1d/images-module-04-E4.8-nouveau-fournisseur-siren-de-la-societe`, `images-module-1d/images-module-04-E4.8-nouveau-fournisseur-siren-et-pays`, `images-module-1d/images-module-04-E4.8-nouveau-fournisseur-siret-deja-pris` | Mobilteile Großhandel GmbH ; Factures d’achat ; Nouveau fournisseur |
| F4.2 | `images-module-04/F4.2-fiche-fournisseur-sans-archiver` | Mobilteile Großhandel GmbH ; Factures d’achat |
| F4.3 | `images-module-04/F4.3-fournisseurs-sans-tuile-archives` | Fournisseurs |
| F4.4 | `images-module-04/F4.4-fournisseurs-hors-de-france-et-de-monaco` | Fournisseurs |
| F4.5 | `images-module-04/F4.5-fournisseur-allemand-donnees-coherentes` | Fournisseurs |
| F4.6 | `images-module-04/F4.6-fournisseurs-bouton-selon-l-autorisation` | Fournisseurs |
| N20.1 | `images-module-20/N20.1-joindre-un-document-a-la-fiche-du-fournisseur` | Distrimobile France ; Achats par établissement |
| N20.3 | `images-module-20/N20.3-changer-de-compte-case-a-cocher`, `images-module-20/N20.3-comparer-un-iban-c-est-le-compte`, `images-module-20/N20.3-comparer-un-iban-ce-n-est-pas-le-compte`, `images-module-1d/images-module-20-N20.3-compte-bancaire-a-confirmer-administrateur`, `images-module-20/N20.3-compte-bancaire-a-confirmer-proprietaire`, `images-module-20/N20.3-compte-bancaire-aucun-compte`, `images-module-20/N20.3-compte-bancaire-fiche-archivee-compte-a-changer`, `images-module-20/N20.3-compte-bancaire-iban-affiche`, `images-module-20/N20.3-compte-bancaire-lecture-seule-societe-suspendue`, `images-module-20/N20.3-compte-bancaire-refuse`, `images-module-1d/images-module-20-N20.3-compte-sans-autorisation`, `images-module-20/N20.3-confirmer-le-compte`, `images-module-20/N20.3-enregistrer-un-compte`, `images-module-20/N20.3-enregistrer-un-compte-deja-un-autre-fournisseur`, `images-module-20/N20.3-enregistrer-un-compte-iban-invalide`, `images-module-20/N20.3-enregistrer-un-compte-pays-sans-iban`, `images-module-20/N20.3-fournisseur-introuvable`, `images-module-26c/N20.3-fournisseur-introuvable`, `images-module-20/N20.3-refuser-le-compte-motif-obligatoire`, `images-module-1c/images-module-20-N20.3-compte-bancaire-a-confirmer-administrateur`, `images-module-1c/images-module-20-N20.3-compte-sans-autorisation` | Distrimobile France ; Compte bancaire ; Achats par établissement ; Distrimobile France Archivé ; Documents ; Fournisseurs |
| N20.4 | `images-module-20/N20.4-page-modifier-fournisseur-etablissement` | Modifier le fournisseur |
| N20.5 | `images-module-20/N20.5-documents-de-la-fiche-document-retire`, `images-module-20/N20.5-documents-de-la-fiche-du-fournisseur`, `images-module-20/N20.5-fenetre-modifier-fournisseur-societe`, `images-module-20/N20.5-fenetre-modifier-fournisseur-societe-apres` | Distrimobile France ; Achats par établissement ; Documents ; Distrimobile France Archivé ; Compte bancaire |
| N26.20 | `images-module-26/N26.20-fournisseurs-panneau-etablissement-vue-fontaine` | Fournisseurs |
| N4.1 | `images-module-04/N4.1-fournisseurs-de-la-societe`, `images-module-1d/images-module-04-N4.1-fournisseurs-de-la-societe-administrateur`, `images-module-04/N4.1-fournisseurs-de-la-societe-archives`, `images-module-04/N4.1-fournisseurs-de-la-societe-sans-revente`, `images-module-04/N4.1-fournisseurs-de-la-societe-vide`, `images-module-04/N4.1-modification-fournisseur-societe-formulaire-remp`, `images-module-04/N4.1-nouveau-fournisseur`, `images-module-04/N4.1-nouveau-fournisseur-doublon-de-siren`, `images-module-04/N4.1-nouveau-fournisseur-siren-de-la-societe`, `images-module-04/N4.1-nouveau-fournisseur-siret-deja-pris`, `images-module-1c/images-module-04-N4.1-fournisseurs-de-la-societe-administrateur` | Fournisseurs |
| N4.2 | `images-module-04/N4.2-archiver-un-fournisseur`, `images-module-1d/images-module-04-N4.2-fiche-fournisseur-administrateur`, `images-module-04/N4.2-fiche-fournisseur-de-la-societe`, `images-module-04/N4.2-fiche-fournisseur-de-la-societe-archive`, `images-module-1c/images-module-04-N4.2-fiche-fournisseur-administrateur` | Distrimobile France ; Achats par établissement ; Distrimobile France Archivé |
| N4.7 | `images-module-04/N4.7-importer-des-fournisseurs-apercu` | Fournisseurs |
| N4.8 | `images-module-04/N4.8-modification-fournisseur-etablissement-formulair` | Modifier le fournisseur |

## Boutons qui ouvrent

- « Nouveau fournisseur » (C21b.2) : N4.1 · Nouveau fournisseur · fenêtre de la page de la société
- « Fournisseurs 7 Non archivés » (C21b.2)
- « Achats de l’année 4 211,76 € Somme de vos établissements » (C21b.2)
- « Archivés 2 Plus proposés dans vos établissements » (C21b.2) : N4.1 · Fournisseurs de la société · archivés
- « Actifs » (C21b.2)
- « Archivés » (C21b.2) : N4.1 · Fournisseurs de la société · archivés
- « Tous » (C21b.2)
- « Sans compte bancaire » (C21b.2) : E20.7 · Fournisseurs de la société : filtres « Sans compte bancaire » et « Compte à confi…
- « Compte à confirmer » (C21b.2) : E20.7 · Fournisseurs de la société : filtres « Sans compte bancaire » et « Compte à confi…
- « Fournisseur ↕ » (C21b.2)
- « SIREN ↕ » (C21b.2)
- « N° de TVA ↕ » (C21b.2)
- « Créée dans ↕ » (C21b.2)
- « Achats de l’année ↕ » (C21b.2)
- « Gestes de Distrimobile France » (C21b.2)
- « Gestes de Accessoires Pro Distribution » (C21b.2)
- « Gestes de Mobilteile Großhandel GmbH » (C21b.2)
- « Gestes de Reconditionneur Atlantique » (C21b.2)
- « Gestes de Télécom Pro » (C21b.2)
- « Gestes de Caisse Pro Solutions » (C21b.2)
- « Gestes de Imprimerie Rapide » (C21b.2)
- « Fournisseurs » (E20.4) : E20.4 · Fiche d’un fournisseur dans l’établissement : contact
- « Appeler » (E20.4)
- « Afficher l’IBAN » (E20.5) : N20.3 · Compte bancaire d’un fournisseur : IBAN affiché
- « Comparer un IBAN » (E20.5) : N20.3 · Comparer un IBAN : c’est le compte enregistré
- « Historique des comptes » (E20.5)
- « Nouveau fournisseur N » (E26.5) : E4.8 · Nouveau fournisseur · « SIREN » et « Pays ou territoire » en liste
- « Fournisseurs 19 4 211,76 € d’achats en 2027 » (E26.5)
- « Hors de France 1 Leurs factures n’ont pas de TVA française » (E26.5)
- « Archivés 0 Plus proposés sur un nouvel achat » (E26.5)
- « Colonnes » (E26.5)
- « Fournisseur ↑ » (E26.5)
- « SIRET ↕ » (E26.5)
- « N° TVA ↕ » (E26.5)
- « E-mail ↕ » (E26.5)
- « Achats en 2027 ↕ » (E26.5)
- « Dernière facture ↕ » (E26.5)
- « Voir Accessoires Pro Distribution » (E26.5) : E4.8 · Fournisseur
- « Voir Assurance Commerce Plus » (E26.5) : E4.8 · Fournisseur
- « Voir Cabinet Exemple » (E26.5) : E4.8 · Fournisseur
- « Voir Caisse Pro Solutions » (E26.5) : E4.8 · Fournisseur
- « Voir Clim Service » (E26.5) : E4.8 · Fournisseur
- « Voir Distrimobile France » (E26.5) : E4.8 · Fournisseur
- « Voir Énergie Locale » (E26.5) : E4.8 · Fournisseur
- « Voir Fleurs et Coffrets » (E26.5) : E4.8 · Fournisseur
- « Voir Foncière de l’Est » (E4.7) : E4.8 · Fournisseur
- « Voir Hôtel du Parc des Expositions » (E4.7) : E4.8 · Fournisseur
- « Voir Imprimerie Rapide » (E4.7) : E4.8 · Fournisseur
- « Voir Mobilteile Großhandel GmbH » (E4.7) : E4.8 · Fournisseur
- « Voir Parking Saint-Ambroise » (E4.7) : E4.8 · Fournisseur
- « Voir Reconditionneur Atlantique » (E4.7) : E4.8 · Fournisseur
- « Voir Restaurant Le Comptoir » (E4.7) : E4.8 · Fournisseur
- « Voir SCI du Château » (E4.7) : E4.8 · Fournisseur
- « Voir SCI Oberkampf » (E4.7) : E4.8 · Fournisseur
- « Voir Station du Canal » (E4.7) : E4.8 · Fournisseur
- « Voir Télécom Pro » (E4.7) : E4.8 · Fournisseur
- « Établis hors de France et de Monaco 1 Leurs factures n’ont pas de TVA française » (F4.4)
- « Fournisseurs 12 4 064,52 € d’achats en 2027 » (F4.6)
- « Hors de France 0 Tous en France » (F4.6)
- « Comparer » (N20.3) : N20.3 · Comparer un IBAN : c’est le compte enregistré
- « Masquer l’IBAN » (N20.3) : E20.5 · Fiche d’un fournisseur de la société : contact, compte bancaire et documents
- « Achats de l’année 4 211,76 € Somme des établissements de votre portée » (N4.1)
- « Gestes de Énergie Locale » (N4.1)
- « Gestes de Station du Canal » (N4.1)
- « Fournisseurs 0 Aucun fournisseur » (N4.1)
- « Achats de l’année 0,00 € Aucun achat en 2027 » (N4.1)
- « Archivés 0 Aucun fournisseur archivé » (N4.1)

## Mène à

- `etablissement/factures-d-achat` : « Afficher »
- `societe/donnees-personnelles` : « Exporter »

## Tables

- `fournisseurs` : fiche d'un fournisseur de la société, proposée dans chacun de ses établissements, avec son contact.
- `imports_fournisseurs` : import d'un fichier de fournisseurs dans l'espace de la société, avec son état, ses comptes de lignes et son fichier.
- `lignes_import_fournisseurs` : ligne lue dans un fichier de fournisseurs, avec son contrôle et son choix dans l'aperçu.
- `pieces_jointes_fournisseurs` : document de la fiche d'un fournisseur, lu et écrit dans le seul espace de la société : RIB reçu, attestation, conditions générales, catalogue.
- `rib_fournisseurs` : comptes bancaires d'un fournisseur, celui en cours, celui à confirmer et ceux remplacés ou refusés, lus et écrits dans le seul espace de la société.

## Lot

- L14, L79, L78

## Fichiers communs

- `commun/isolation`, `commun/isolation-espace-de-la-societe`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/vitesse-et-tables-de-totaux`, `commun/outillage`, `commun/demandes-repetees`, `commun/double-authentification`, `commun/organisation`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

### Clients, produits, fournisseurs

- Clients, produits, fournisseurs (CAT18) :
  - [CAT84] Fournisseurs : un fournisseur facture la société, qui fait livrer l'achat à l'un de ses établissements ; il appartient donc à la société (`BelongsToSociete`), jamais à un établissement, et se propose de lui-même dans chacun de ses établissements.
    - [CAT85] Toute personne autorisée à gérer les fournisseurs dans un établissement crée la fiche, y compris à la saisie d'un achat, et la modifie, pour toute la société ; elle ne l'archive ni ne la restaure jamais. Chaque création, modification, archivage et restauration s'inscrit au journal d'audit.
    - [CAT86] Dans un établissement, modifier une fiche de fournisseur exige aussi « Fournisseurs : voir ».
      - [CAT87] Cocher « Fournisseurs : créer » ou « Fournisseurs : modifier » coche aussi « Fournisseurs : voir », et l'enregistrement des autorisations refuse la première case sans la seconde.
      - [CAT88] Les autorisations d'établissement des fournisseurs sont « Fournisseurs : voir », « Fournisseurs : créer » et « Fournisseurs : modifier » ; aucune autorisation d'établissement n'archive ni ne restaure une fiche (décision de Claude).
    - [CAT89] La page « Fournisseurs » de l'espace de la société, pour le propriétaire et l'administrateur coché « Gérer les fournisseurs de la société », crée, modifie, archive et restaure les fiches ; elle montre les achats et avoirs de chaque établissement, ceux des seuls établissements de sa portée pour un administrateur. Seule elle archive et restaure.
    - [CAT90] Un fournisseur archivé n'est plus proposé dans aucun établissement ni montré dans leur panneau, et reste modifiable dans l'espace de la société ; un achat en brouillon chez lui ne se valide plus avant sa restauration, avec une alerte claire qui ne nomme personne.
    - [CAT91] Le SIRET d'un fournisseur est unique dans la société.
      - [CAT92] Un fournisseur établi en France a son SIREN, exigé, et son SIRET, facultatif, qui commence par ce SIREN ; un fournisseur établi hors de France ou à Monaco, son n° de TVA ou un autre identifiant, sans SIREN ; plusieurs fiches d'un même SIREN (plusieurs SIRET) sont permises, avec une alerte de doublon (décision de Claude).
    - [CAT93] Un SIRET déjà pris dans la société est refusé dans un établissement avec « Ce SIRET est déjà celui d'un autre fournisseur de la société, peut-être archivé : demandez à la société de le restaurer. »
      - [CAT94] Dans l'espace de la société, le même refus dit « Ce SIRET est déjà celui d'un autre fournisseur de la société, peut-être archivé : affichez les fournisseurs archivés pour le restaurer. »
    - [CAT95] La colonne « Créée dans » de la page de la société écrit « La société » pour une fiche créée dans l'espace de la société et, pour un administrateur, « — » pour une fiche créée dans un établissement hors de sa portée, qu'aucun écran ne nomme ; la phrase grise de la fiche ne dit, pour lui, rien d'une écriture faite dans un établissement hors de sa portée (ni cet établissement, ni son auteur, ni sa date).
    - [CAT96] Dans un établissement, la fiche d'un fournisseur montre son identité et les seuls achats et avoirs fournisseur de cet établissement, sans l'auteur ni l'établissement de sa création ou de sa dernière modification : rien ne dit qu'un autre établissement achète chez lui.
    - [CAT97] Les produits, leur stock, leur coût moyen et leur prix de vente restent ceux de chaque établissement.
    - [CAT98] Une société dont aucun établissement n'a coché « Revente d'articles » n'achète aucune marchandise et n'a aucune fiche de fournisseur ; ses fiches naissent avec les achats de son premier établissement qui la coche.
    - [CAT99] Contact, compte bancaire et documents d'un fournisseur :
      - [CAT100] La fiche porte un contact, son nom et sa fonction, à côté de son téléphone et de son e-mail, lus et modifiés comme son identité ; ni liste de contacts, ni autre donnée de cette personne (décision de Claude, option recommandée).
      - [CAT101] La société traite ce contact pour gérer ses achats, sur la base de son intérêt légitime, l'aide de la fiche lui donnant une phrase d'information à reprendre ; le nom et la fonction, 100 caractères chacun, s'effacent trois ans après l'archivage de la fiche (voir « Conservation et effacements ») ; leur changement s'inscrit au journal d'audit sans leur valeur (RGPD, art. 5, 6 et 14) (décision de Claude).
      - [CAT102] Le compte bancaire et les documents de la fiche (RIB reçu, attestation, conditions générales, catalogue) ne se lisent et ne s'écrivent que dans l'espace de la société, par le propriétaire et l'administrateur coché « Gérer les fournisseurs de la société », jamais dans un établissement ni par un comptable ; un document retiré reste gardé, marqué « Retiré » (décision de Claude, option recommandée).
      - [CAT103] Le compte est un IBAN à la clé contrôlée (reste de la division par 97 égal à 1), un BIC facultatif et son titulaire écrit tel que sur le RIB ; l'IBAN se garde chiffré, avec ses quatre derniers caractères et son empreinte (voir « Développement », « Sécurité »), et ne paraît jamais en entier dans une liste, un export, un e-mail, un journal ni un fichier que PILIQI produit ; un IBAN déjà celui d'un autre fournisseur de la société avertit sans refuser ; « Comparer un IBAN » dit seulement s'il est le compte enregistré ; la fiche dit « PILIQI ne vérifie pas ce compte et ne fait aucun virement : votre banque vérifiera, à chaque virement, que le nom du titulaire correspond à l'IBAN. Écrivez le titulaire exactement comme sur le RIB. » ; un compte ne s'importe jamais par un fichier ; un compte remplacé ou refusé reste dans l'historique de la fiche (CGI, ann. II, art. 242 nonies A ; règlement (UE) n° 260/2012, art. 5 quater) (décision de Claude).
      - [CAT104] L'IBAN entier se lit seulement par « Afficher l'IBAN », à la demande, inscrit au journal d'audit ; « Copier l'IBAN » le copie ensuite sans appeler le serveur ; le téléchargement d'un RIB reçu s'inscrit au journal comme un affichage (décision de Claude, option recommandée).
      - [CAT105] Enregistrer ou changer un compte redemande le code de la double authentification et la case « J'ai confirmé ce compte par un appel au fournisseur, à un numéro que je connaissais avant ce message. » ; saisi par un administrateur, le compte reste « À confirmer » jusqu'à ce que le propriétaire le confirme ou le refuse, motif écrit, l'ancien compte restant en cours ; chaque enregistrement, confirmation ou refus envoie un e-mail au propriétaire et s'inscrit au journal d'audit, avec les quatre derniers caractères seulement (décision de Claude, option recommandée).
      - [CAT106] PILIQI ne prépare aucun fichier de virements : la société paie depuis sa banque (décision de Claude, option recommandée).

### Lois à relire avant leur lot · [LOI40] L14 · Fournisseurs de la société

- [LOI42] **S287** · Règlement (UE) n° 260/2012, art. 5 quater, ajouté par le règlement (UE) 2024/886 (EUR-Lex) : vérification du bénéficiaire d'un virement ; CGI, ann. II, art. 242 nonies A : il porte les mentions des factures et ne semble pas fonder la règle du compte d'un fournisseur. Règle : « Clients, produits, fournisseurs », « Le compte est un IBAN ». Aussi L79.

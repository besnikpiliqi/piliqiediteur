---
paths:
  - "app/Domain/Contacts/**"
  - "app/Domain/Recherche/**"
  - "app/Filament/App/**/*Client*"
  - "app/Policies/*Client*"
  - "tests/**/*Client*"
  - "app/Integrations/Vies/**"
  - "database/migrations/*_create_clients_table.php"
  - "database/migrations/*_create_consultations_vies_table.php"
  - "database/migrations/*_create_engagements_clients_table.php"
  - "tests/Feature/Contacts/**"
---

# Clients

Fiches des clients de l’établissement (route `clients`) : création, recherche, import, crédit d’avoir, anonymisation et limitation, documents du client, mode de paiement préféré.

## Boutons qui l’ouvrent

- « Clients » (entrée de menu) : Menus de la maquette : propriétaire, administrateur, responsable, vendeur, observateur, propriétaire d’un cabinet (établissement du cabinet). Accès : selon les autorisations d’établissement cochées (« Comptes et équipe »).

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Choisir un fichier | E19.11, N4.7 | Contrôle le fichier déposé et en montre l’aperçu ligne par ligne, sans créer aucune fiche. | `imports_fichiers`, `lignes_import_fichier` | `CAT76`, `CAT78` |
| Exporter ses données | E21.4, N4.5 | Prépare la fiche et les documents du client, en CSV et en PDF dans un ZIP, inscrit au journal d’audit. | `exports_personnes` | `CAT27` |
| Anonymiser la fiche | E21.4, N4.5 | La confirmation remplace les données d’identité du client particulier par des valeurs neutres, sans supprimer la fiche. | `clients` | `CAT33`, `CAT34` |
| Archiver | E21.4, E4.3, E7.3, E7.9 | Archive la fiche du client. | `clients` | `CAT31` |
| Limiter l’utilisation | E21.4, E4.3 | Limite l’utilisation des données de la fiche. | `clients` | `CAT34` |
| Noter la demande | E21.4 | Note la demande de la personne sur ses données, avec sa nature, sa date de réception et son canal. | `demandes_personnes` | `DPE18` |
| Lever la limitation | E21.4 | Lève la limitation de la fiche. | `clients` | `CAT34` |
| Créer | E4.2, F4.11 | Crée la fiche du client. | `clients` | `CAT18`, `CAT75` |
| Créer & Ajouter un autre | E4.2, F4.11 | Crée la fiche du client et rouvre un formulaire vide. | `clients` | `CAT18`, `CAT75` |
| Restaurer | E4.3 | Restaure la fiche archivée. | `clients` | `CAT31` |
| Reprendre l’identité du dossier | E4.3 | Recopie sur la fiche l’identité du dossier lié. | `clients` | `CAT75` |
| Sauvegarder les modifications | E7.3, E7.9 | Enregistre les changements de la fiche. | `clients` | `CAT18` |
| Vérifier | N4.3 | Interroge VIES sur le n° de TVA du client et garde la réponse. | `consultations_vies`, `clients` | `TER55` |
| Vérifier de nouveau | N4.3 | Interroge VIES de nouveau et garde la réponse. | `consultations_vies`, `clients` | `TER55` |
| Enregistrer le n° | N4.4 | Enregistre le numéro d’identification TGCA du client. | `clients` | `CAT30` |
| Noter un engagement | N4.4 | Note l’engagement remis par le client professionnel, avec sa pièce. | `engagements_clients`, `pieces_fiche_stock`, `fichiers_en_controle` | `CAT30` |
| Importer 3 fiches | N4.7 | Crée les fiches des lignes retenues et note l’import appliqué. | `clients`, `imports_fichiers`, `lignes_import_fichier` | `CAT78`, `CAT79` |
| Annuler l’engagement | N4.4 | Annule un engagement noté par erreur, par une annulation tracée. | `engagements_clients` | `CAT30` |
| Créer la fiche | WC3 | Crée, dans l’établissement d’un cabinet, la fiche du client d’un dossier au lien en cours, avec son identité légale. | `clients`, `etablissements_facturation_dossier` | CAB26, CBS18 |

### Sans effet

- Modifier
- Modifier Alex Martin
- Modifier Atelier Mobile Bruxelles SRL
- Modifier Camille Roux
- Modifier Éco-organisme (bonus réparation)
- Modifier Eden Faure
- Modifier Lou Garnier
- Modifier Noa Petit
- Modifier Opérateur Mobile Exemple
- Modifier Place de marché en ligne
- Modifier Sacha Bernard
- Modifier SAS Nettoyage Pro Est
- Télécharger le modèle Un fichier CSV avec les colonnes et un exemple de ligne.
- Télécharger le rapport
- Noter une demande
- Importer des clients
- Importer des clients : le modèle
- Exporter
- Vérifier sur VIES
- Garder l’engagement
- Modifier SAS Atelier Morel
- Modifier SARL Café Rivoli
- Modifier SARL Hôtel des Tilleuls
- Modifier SAS Lebrun Mobile
- Modifier SAS Maison Ferrand
- Modifier SAS Mobile Express
- Modifier SARL Troc Multimédia

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| C8.2 | `images-module-08/C8.2-fiche-client-attestation-annuelle` | SAS Nettoyage Pro Est ; À encaisser ; Activité récente ; Coordonnées ; Identifiants ; Paiement ; Attestation annuelle d’opérateur |
| E19.11 | `images-module-1d/images-module-19-E19.11-clients-fichier`, `images-module-1d/images-module-19-E19.11-clients-fichier-autre-entreprise`, `images-module-1d/images-module-19-E19.11-clients-resultat`, `images-module-1d/images-module-19-E19.11-en-cours`, `images-module-1d/images-module-19-E19.11-fichier-refuse-deja-importe`, `images-module-1d/images-module-19-E19.11-fichier-refuse-modele`, `images-module-1d/images-module-19-E19.11-fichier-refuse-trop-gros`, `images-module-1d/images-module-19-E19.11-repris-apres-erreur` | Clients |
| E21.4 | `images-module-1d/images-module-21-E21.4-donnees-personnelles-du-client-anonymisation-refusee`, `images-module-1d/images-module-21-E21.4-fiche-client-demandes-de-cette-personne`, `images-module-1d/images-module-21-E21.4-fiche-client-entrepreneur-individuel-anonymiser`, `images-module-1d/images-module-21-E21.4-fiche-client-entrepreneur-individuel-menu`, `images-module-1d/images-module-21-E21.4-fiche-client-limiter-l-utilisation`, `images-module-1d/images-module-21-E21.4-fiche-client-menu-noter-une-demande-et-limiter`, `images-module-1d/images-module-21-E21.4-fiche-client-noter-une-demande`, `images-module-1d/images-module-21-E21.4-fiche-client-utilisation-limitee` | Camille Roux ; À encaisser ; Activité récente ; Coordonnées ; Paiement ; Demandes de cette personne ; Karim Aubert EI ; Identifiants |
| E26.5 | `images-module-1d/images-module-26-E26.5-liste-clients-telephone` | Clients |
| E4.1 | `images-module-1d/images-module-04-E4.1-clients-exporter-importer-et-statut`, `images-module-1d/images-module-04-E4.1-clients-societe-non-validee` | Clients |
| E4.2 | `images-module-1d/images-module-04-E4.2-creer-client-entite-publique`, `images-module-1d/images-module-04-E4.2-creer-client-particulier`, `images-module-1d/images-module-04-E4.2-creer-client-refus`, `images-module-1d/images-module-04-E4.2-creer-client-saint-martin`, `images-module-1d/images-module-04-E4.2-creer-client-siren-inexistant`, `images-module-1d/images-module-04-E4.2-creer-client-union-europeenne` | Créer Client ; Identité ; Type de client * ; Coordonnées ; Paiement et notes ; Sur vos factures et devis ; Ce que PILIQI contrôle |
| E4.3 | `images-module-1d/images-module-04-E4.3-fiche-client-anonymisee`, `images-module-1d/images-module-04-E4.3-fiche-client-archivee`, `images-module-1d/images-module-04-E4.3-fiche-client-doublon-archive`, `images-module-1d/images-module-04-E4.3-fiche-client-particulier-menu`, `images-module-1d/images-module-04-E4.3-fiche-client-professionnel`, `images-module-04/E4.3-fiche-client-professionnel-menu`, `images-module-1d/images-module-04-E4.3-fiche-client-reprendre-l-identite`, `images-module-1d/images-module-04-E4.3-fiche-client-verifications-vies` | Client anonymisé ; À encaisser ; Activité récente ; Coordonnées ; Paiement ; SAS Nettoyage Pro Est ; Identifiants ; Camille Roux |
| E7.3 | `images-module-1d/images-module-07-E7.3-fiche-client-cinq-salaries` | Modifier SAS Nettoyage Pro Est ; Identité ; Type de client * ; Coordonnées ; Paiement et notes ; Sur vos factures et devis ; Ce que PILIQI contrôle |
| E7.9 | `images-module-1d/images-module-07-E7.9-fiche-client-prefere-le-papier` | Modifier Camille Roux ; Identité ; Type de client * ; Coordonnées ; Paiement et notes ; Sur vos factures et devis ; Ce que PILIQI contrôle |
| F4.11 | `images-module-04/F4.11-client-numero-xi-et-grece` | Créer Client ; Identité ; Type de client * ; Coordonnées ; Paiement et notes ; Sur vos factures et devis ; Ce que PILIQI contrôle |
| F4.7 | `images-module-04/F4.7-client-modifier-selon-l-autorisation` | SAS Nettoyage Pro Est ; À encaisser ; Activité récente ; Coordonnées ; Identifiants ; Paiement |
| N26.20 | `images-module-26/N26.20-clients-panneau-etablissement-vue-fontaine-admin`, `images-module-26/N26.20-clients-panneau-etablissement-vue-s-haddad-propr` | Clients |
| N4.3 | `images-module-04/N4.3-vies-avant`, `images-module-04/N4.3-vies-indisponible`, `images-module-04/N4.3-vies-nom-different`, `images-module-04/N4.3-vies-non-valide`, `images-module-04/N4.3-vies-sans-numero-de-consultation`, `images-module-04/N4.3-vies-valide` | Atelier Mobile Bruxelles SRL ; Vérifications VIES |
| N4.4 | `images-module-1d/images-module-04-N4.4-tgca-annuler-un-engagement`, `images-module-1d/images-module-04-N4.4-tgca-et-engagement-stock`, `images-module-1d/images-module-04-N4.4-tgca-sans-numero` | Les Cayes Marine SARL ; À encaisser ; Activité récente ; Coordonnées ; Identifiants ; Paiement |
| N4.5 | `images-module-04/N4.5-anonymiser-la-fiche`, `images-module-04/N4.5-donnees-personnelles-du-client` | Camille Roux ; À encaisser ; Activité récente ; Coordonnées ; Paiement |
| N4.7 | `images-module-04/N4.7-importer-des-clients-apercu`, `images-module-04/N4.7-importer-des-clients-fichier`, `images-module-04/N4.7-importer-des-clients-fichier-refuse`, `images-module-04/N4.7-importer-des-clients-resultat` | Clients |
| N7.5 | `images-module-07/N7.5-clients-vu-observateur-etablissement-c-morel-lec` | Clients |
| WC3 | `images-module-1d/images-module-26-WC3-nouveau-client-depuis-un-dossier` | Clients |

## Boutons qui ouvrent

- « Clients » (C8.2) : E4.1 · Clients
- « Synthèse » (C8.2)
- « Fiche » (C8.2)
- « Documents 9 » (C8.2)
- « Nouveau client N » (E19.11) : E4.2 · Créer Client · un particulier : adresses, notes
- « Clients 11 5 professionnels · 6 particuliers » (E19.11)
- « À encaisser 7 727,32 € 3 clients ont une facture ouverte » (E19.11)
- « En retard 1 353,20 € 1 facture échue · 1 client » (E19.11)
- « Crédit d’avoir 0,00 € Aucun crédit en attente » (E19.11)
- « Tous 11 » (E19.11)
- « Particuliers 6 » (E19.11)
- « Professionnels 5 » (E19.11)
- « Colonnes » (E19.11)
- « Client ↑ » (E19.11)
- « À encaisser ↕ » (E19.11)
- « Solde créditeur ↕ » (E19.11)
- « Dernier achat ↕ » (E19.11)
- « Alex Martin » (E19.11) : E4.3 · Fiche d’un client
- « Voir Alex Martin » (E19.11) : E4.3 · Fiche d’un client
- « Atelier Mobile Bruxelles SRL » (E19.11) : E4.3 · Fiche d’un client
- « Voir Atelier Mobile Bruxelles SRL » (E19.11) : E4.3 · Fiche d’un client
- « Camille Roux » (E19.11) : E4.3 · Fiche d’un client
- « Voir Camille Roux » (E19.11) : E4.3 · Fiche d’un client
- « Éco-organisme (bonus réparation) » (E19.11) : E4.3 · Fiche d’un client
- « Voir Éco-organisme (bonus réparation) » (E19.11) : E4.3 · Fiche d’un client
- « Eden Faure » (E19.11) : E4.3 · Fiche d’un client
- « Voir Eden Faure » (E19.11) : E4.3 · Fiche d’un client
- « Lou Garnier » (E19.11) : E4.3 · Fiche d’un client
- « Voir Lou Garnier » (E19.11) : E4.3 · Fiche d’un client
- « Noa Petit » (E19.11) : E4.3 · Fiche d’un client
- « Voir Noa Petit » (E19.11) : E4.3 · Fiche d’un client
- « Opérateur Mobile Exemple » (E19.11) : E4.3 · Fiche d’un client
- « Voir Opérateur Mobile Exemple » (E19.11) : E4.3 · Fiche d’un client
- « Place de marché en ligne » (E19.11) : E4.3 · Fiche d’un client
- « Voir Place de marché en ligne » (E19.11) : E4.3 · Fiche d’un client
- « Sacha Bernard » (E19.11) : E4.3 · Fiche d’un client
- « Voir Sacha Bernard » (E19.11) : E4.3 · Fiche d’un client
- « SAS Nettoyage Pro Est » (E19.11) : E4.3 · Fiche d’un client
- « Voir SAS Nettoyage Pro Est » (E19.11) : E4.3 · Fiche d’un client
- « Documents 0 » (E21.4)
- « i » (E21.4)
- « Autres actions » (E21.4)
- « Données personnelles » (E21.4) : E21.4 · Données personnelles du client : anonymisation refusée
- « Autres gestes de la liste » (E4.1)
- « 1Identité » (E4.2)
- « 2Coordonnées » (E4.2)
- « 3Paiement et notes » (E4.2)
- « SAS Nettoyage Pro Est (ancienne fiche) » (E4.3) : E4.3 · Fiche d’un client
- « VIES 4 » (E4.3)
- « Documents 6 » (F4.7)
- « achats@ateliermobile.example » (N26.20)
- « camille.roux@courriel.example » (N26.20)
- « compta@ecoorganismebo.example » (N26.20)
- « lou.garnier@courriel.example » (N26.20)
- « compta@operateurmobil.example » (N26.20)
- « compta@placedemarchee.example » (N26.20)
- « sacha.bernard@courriel.example » (N26.20)
- « compta@sasnettoyagepr.example » (N26.20)
- « VIES 1 » (N4.3)
- « Clients 7 7 professionnels » (WC3)
- « À encaisser 6 516,00 € 5 clients ont une facture ouverte » (WC3)
- « En retard 936,00 € 1 facture échue · 1 client » (WC3)
- « Crédit d’avoir 90,00 € 1 avoir non utilisé » (WC3)
- « Tous 7 » (WC3)
- « Particuliers 0 » (WC3)
- « Professionnels 7 » (WC3)
- « SAS Atelier Morel » (WC3) : E4.3 · Fiche d’un client
- « Voir SAS Atelier Morel » (WC3) : E4.3 · Fiche d’un client
- « SARL Café Rivoli » (WC3) : E4.3 · Fiche d’un client
- « Voir SARL Café Rivoli » (WC3) : E4.3 · Fiche d’un client
- « SARL Hôtel des Tilleuls » (WC3) : E4.3 · Fiche d’un client
- « Voir SARL Hôtel des Tilleuls » (WC3) : E4.3 · Fiche d’un client
- « SAS Lebrun Mobile » (WC3) : E4.3 · Fiche d’un client
- « Voir SAS Lebrun Mobile » (WC3) : E4.3 · Fiche d’un client
- « SAS Maison Ferrand » (WC3) : E4.3 · Fiche d’un client
- « Voir SAS Maison Ferrand » (WC3) : E4.3 · Fiche d’un client
- « SAS Mobile Express » (WC3) : E4.3 · Fiche d’un client
- « Voir SAS Mobile Express » (WC3) : E4.3 · Fiche d’un client
- « SARL Troc Multimédia » (WC3) : E4.3 · Fiche d’un client
- « Voir SARL Troc Multimédia » (WC3) : E4.3 · Fiche d’un client

## Mène à

- `etablissement/devis` : « Devis DEV-MAR-2027-000013 », « Devis DEV-MTR-2027-000074 », « Devis DEV-RRN-2027-000074 », « Nouveau devis »
- `etablissement/factures` : « FAC-MAR-2027-000033 », « FAC-MTR-2027-000394 », « Facture FAC-MAR-2027-000033 », « Facture FAC-MTR-2027-000394 », « Nouvelle facture »
- `etablissement/paiements` : « Paiement virement »

## Tables

- `clients` : fiche d'un client de l'établissement, particulier ou professionnel, ou son client comptoir ; dans un cabinet, fiche née du dossier d'un client lié.
- `consultations_vies` : chaque interrogation de VIES sur le n° de TVA d'un client, preuve d'une facture exonérée émise le même jour.
- `engagements_clients` : engagement qu'un client professionnel remet à l'établissement (comptabiliser en stock les biens achetés à Saint-Martin, ou attestation annuelle d'opérateur de travaux), et l'annulation d'un engagement noté par erreur.

## Lot

- L13, L78, L96, L80

## Fichiers communs

- `commun/isolation`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/vitesse-et-tables-de-totaux`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/outillage`, `commun/organisation`, `commun/demandes-repetees`, `commun/encaissements`, `commun/lecture-seule-et-fermeture`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

### Clients, produits, fournisseurs

- [CAT18] Clients, produits, fournisseurs : un client professionnel établi en France a un SIREN (9 chiffres, ou son SIRET de 14 chiffres) ; un client établi à l'étranger, un n° de TVA ou un autre identifiant.
  - [CAT19] Fiche d'un client (décision de Claude) :
    - [CAT20] La clé de contrôle du SIREN d'un client ou d'un fournisseur se vérifie (algorithme de Luhn), pour un SIRET celle de son SIREN, ses 9 premiers chiffres : « Ce SIREN n'existe pas : vérifiez ses 9 chiffres. » (décision de Claude).
    - [CAT21] Le SIREN de la société elle-même est refusé sur une fiche de client ou de fournisseur : SIREN saisi, 9 premiers chiffres d'un SIRET ou SIREN contenu dans un n° de TVA français. Client : « Ce SIREN est celui de votre propre entreprise : une opération entre établissements d'une même société n'est pas une vente. » ; fournisseur : « Ce SIREN est celui de votre propre entreprise : une opération entre établissements d'une même société n'est pas un achat. » ; le refus compare au seul SIREN de la société et ne nomme aucun établissement ; une autre société du même groupe reste un client ou un fournisseur ordinaire (décision de Claude).
    - [CAT22] « Pays ou territoire », d'un client comme d'un fournisseur, se choisit dans une liste : « France métropolitaine », la Guadeloupe, la Martinique, la Guyane, La Réunion, Mayotte, Saint-Martin, Saint-Barthélemy et Saint-Pierre-et-Miquelon, chacun par son nom, « Monaco », puis les autres pays, chacun avec son code ISO 3166 (FR, GP, MQ, GF, RE, YT, MF, BL, PM, MC…) ; la métropole et l'outre-mer sont « établis en France » ; Monaco suit la TVA française, sans SIREN ; le code de l'outre-mer transmis dans la facture électronique se relit avec SUPER PDP avant d'être codé (décision de Claude). La liste porte à part, comme territoires hors de l'Union pour la TVA, les îles Canaries, Ceuta, Melilla, les îles Åland, le mont Athos, Heligoland, Büsingen, Livigno et Campione d'Italia : une vente vers eux est une exportation (directive 2006/112/CE, art. 6 ; voir « Guichet unique OSS ») (décision de Claude, option recommandée).
    - [CAT23] Un client professionnel établi en France a un « Statut » : « Entreprise assujettie à la TVA », choisi d'office, « Professionnel non assujetti » ou « Entité publique » ; l'entité publique a son SIRET de 14 chiffres exigé et un « Code service » facultatif ; pour un client établi dans un territoire de la TVA, le statut décide du circuit de ses factures ; ailleurs, la nature de l'opération en décide (voir « Facture électronique (SUPER PDP) ») ; changer le statut ne touche aucun document émis (décision de Claude).
    - [CAT24] La fiche porte, facultatives, une adresse de livraison et une adresse de facturation, que ses documents reprennent (voir « Documents de vente ») (décision de Claude), et un nom de contact ; une seule de chaque, sans carnet d'adresses ni liste de contacts (décision de Claude, option recommandée).
    - [CAT25] « Délai de paiement », en jours : de 0 à 60 pour un client professionnel, avec la case « Fin de mois », qui le limite à 45 ; un délai plus long est refusé : « Entre professionnels, le délai de paiement ne dépasse pas 60 jours après la facture, ou 45 jours fin de mois (article L. 441-10 du code de commerce). » ; de 0 à 365 pour un particulier ; une bulle dit que les délais propres à certains secteurs (transport, denrées périssables) ne sont pas gérés (décision de Claude) ; pour une entité publique, le délai proposé est 30 jours ; un délai plus long avertit sans refuser : « Un acheteur public paie en 30 jours au plus (50 jours pour un établissement public de santé) : vérifiez le délai de votre marché (code de la commande publique, R. 2192-10). » (décision de Claude, option recommandée).
    - [CAT26] La fiche ne recueille que le nom, les adresses, le nom de contact, le téléphone, l'e-mail, les identifiants professionnels, le statut, la case « Cinq salariés au plus, achat hors de son activité principale » d'un client professionnel, cochée sur sa déclaration (voir « Documents de vente », « Devis signé hors de l'établissement »), le délai, le mode de paiement préféré et des notes ; « Notes » a 1 000 caractères au plus et la bulle « Notez ce qui sert à la vente. N'écrivez ni santé, ni opinion, ni jugement sur la personne. » (décision de Claude). Elle recueille aussi la case « Préfère recevoir ses factures sur papier », datée et inscrite au journal des événements de l'établissement, qui retire l'accord tacite du client à recevoir ses factures par e-mail (voir « E-mails, journal d'audit, téléchargements, fichiers reçus », « E-mails ») (décision de Claude).
    - [CAT27] « Exporter ses données », sur la fiche, pour le propriétaire et les responsables de l'établissement : la fiche et les documents du client, en CSV et en PDF dans un ZIP (ZIP : décision de Claude), inscrit au journal d'audit comme tout export ; l'aide donne à la société un modèle de phrase d'information pour ses clients, que PILIQI n'imprime jamais d'office (décision de Claude).
    - [CAT28] Pour un vendeur ou un observateur, modifier un client suit la case « Clients : modifier » de l'établissement, jamais son rôle, qui n'est qu'un modèle : un vendeur qui l'a cochée modifie le client (décision de Claude).
  - [CAT30] Dans un établissement de Saint-Martin, la fiche d'un client professionnel garde son numéro d'identification TGCA et, s'il le donne, son engagement daté de comptabiliser en stock les biens qu'il achète, en ajout seul, chaque engagement avec sa date et qui l'a noté ; une ligne « stock » sans TGCA ne se vend qu'à un client qui a les deux (voir « Territoires et ventes hors de France »).
  - [CAT31] Une fiche ne se supprime pas : elle s'archive, n'est plus proposée, reste lisible sur les anciens documents et se restaure.
    - [CAT32] Deux fiches d'un même client ne se fusionnent pas : le doublon s'archive en désignant la fiche gardée et garde ses documents, et la fiche gardée dit « Doublon archivé : <nom> », avec un lien vers lui (décision de Claude, option recommandée).
    - [CAT33] La fiche d'un client particulier s'anonymise, sans se supprimer : son nom, ses adresses, son nom de contact, son téléphone, son e-mail et ses notes s'effacent, elle devient « Client anonymisé » et garde ses documents, qui gardent dix ans l'identité figée ; chaque nuit, une tâche filtrée par établissement met dans « Fiches à anonymiser » de l'« À faire » chaque fiche de particulier sans document, paiement ni modification depuis 3 ans ; « Garder » compte comme une modification de la fiche, qui n'y revient que 3 ans plus tard ; le propriétaire ou un responsable de l'établissement confirme, et le même geste sert à la demande d'un client, inscrit au journal d'audit sans les données effacées (décision de Claude, option recommandée).
      - [CAT34] L'anonymisation est refusée tant que le client a une facture due, un devis envoyé sans réponse ou un document en brouillon : « Ce client a une facture due, un devis en cours ou un brouillon : sa fiche s'anonymisera une fois réglés ou clos. » ; la fiche d'un client professionnel entrepreneur individuel s'anonymise de même, son SIREN restant, quand la société le confirme dans la fenêtre du geste, cette confirmation inscrite au journal d'audit et jamais sur la fiche, et elle n'entre pas dans « Fiches à anonymiser » ; le nom de contact d'un client professionnel s'efface trois ans après le dernier document, paiement ou changement de la fiche ; « Limiter l'utilisation » met une fiche en « Utilisation limitée », avec son motif choisi dans la liste de « Données personnelles », jusqu'à sa levée notée : elle ne se choisit plus sur un document nouveau, hors l'avoir d'un de ses documents ; limiter et lever la limitation se font par les comptes qui anonymisent la fiche ou qui traitent la demande (décision de Claude, option recommandée). Le menu « ⋯ » de la fiche d'un client professionnel personne morale propose « Noter une demande », pour la personne de contact, « Limiter l'utilisation » et « Archiver », jamais « Données personnelles » ni l'anonymisation ; chaque geste garde les comptes que lui donnent ces règles (décision de Claude, option recommandée).
    - [CAT35] Un service ne s'archive pas : « Proposé à la caisse », décoché, le retire de la caisse et des ventes ; il reste sur ses documents et s'y remet en le recochant ; il n'a ni stock ni achat.
    - [CAT36] Un produit d'occasion vendu ne s'archive pas : son stock à 0 le sort des produits à vendre (voir « Achats et stock »).
  - [CAT61] Le client comptoir :
    - [CAT62] ne s'archive jamais ;
    - [CAT63] n'apparaît ni dans la liste des clients ni dans leurs sélecteurs, ne se consulte ni ne se modifie ;
    - [CAT64] reste « Client comptoir » sur ses tickets et ses avoirs, et ses avoirs sont des bons d'avoir, jamais un crédit du client, sauf l'avoir d'annulation d'un ticket transformé en facture, dont le crédit règle cette seule facture (voir « Documents de vente », « Transformer un ticket en facture ») ;
    - [CAT65] anonyme, il ne se relance jamais : « Relancer » ne s'offre sur aucun de ses tickets et la relance est refusée, même par une requête forgée, « Envoyer par e-mail » restant possible pour un ticket donné au client présent.
  - [CAT75] Toute l'équipe qui en a le droit crée un client depuis la vente, dans une fenêtre, sans la quitter, hors un établissement d'un cabinet d'expertise comptable, où une fiche ne naît que du dossier d'un client lié et n'en change l'identité que par « Reprendre l'identité du dossier » ou la recopie du SIREN corrigé de la société (voir « Cabinets d'expertise comptable ») (décision de l'éditeur, précisée par Claude, option recommandée).
  - [CAT76] Import (décision de Claude, option recommandée) : les clients et les services s'importent par un fichier CSV dans un établissement, les fournisseurs dans l'espace de la société, par qui peut les créer, par un bouton « Importer » à côté de « Exporter » sur leur page : un modèle à télécharger, un aperçu ligne par ligne, les doublons signalés comme à la saisie, les lignes en erreur écartées avec leur raison, puis « Importer » ; le fichier suit les règles des fichiers reçus ; dans un établissement d'un cabinet d'expertise comptable, seuls les services s'importent, jamais les clients ; un produit suivi en stock ne s'importe jamais.
    - [CAT77] Les articles fabriqués s'importent comme les services, par qui a « Articles fabriqués : créer et modifier », depuis la page « Produits », à côté de « Nouvel article fabriqué », un menu à prix unique excepté (décision de Claude, option recommandée) ; un inventaire d'ouverture s'importe en brouillon (voir « Achats et stock ») ; aucun import ne crée de produit suivi en stock, ni de ligne hors de l'établissement actif, ou de la société active pour un fournisseur (décision de Claude).
    - [CAT78] Le fichier est un CSV au modèle de PILIQI (voir « E-mails, journal d'audit, téléchargements, fichiers reçus », « Fichiers reçus ») ; un fichier déjà appliqué dans le même établissement, ou la même société pour des fournisseurs, avec la même empreinte et la même nature, se refuse : « Ce fichier a déjà été importé le JJ/MM/AAAA. » ; chaque ligne se contrôle comme la saisie, prête, à vérifier ou refusée avec sa raison ; rien ne se crée avant « Importer », qui applique les lignes prêtes et les lignes à vérifier choisies, les refusées restant écartées avec leur rang et leur raison dans un rapport téléchargeable ; au-delà de 500 lignes, le contrôle et l'application passent par une tâche en file d'attente, par paquets de 500 lignes chacun dans sa transaction, qui reprend au premier paquet non écrit, sa fin s'annonçant à son auteur ; le dépôt, l'application et l'abandon s'inscrivent au journal d'audit, sans le contenu du fichier (décision de Claude).
    - [CAT79] Clients importés (décision de Claude) : l'import demande d'où vient le fichier, l'ancien logiciel de la société ou une autre entreprise, nommée, dont elle reprend l'activité ; venu d'une autre entreprise, il rappelle d'informer ces clients dans le mois en nommant cette source et de n'importer que les clients actifs, sans les données gardées par le cédant pour sa seule comptabilité (RGPD, art. 14), et exige « J'ai lu » ; chaque fiche créée garde son origine (date, fichier, source) ; le fichier s'efface trente jours après l'abandon ou l'application de l'import (voir « Conservation et effacements »).
  - [CAT80] Une fiche de client ne se copie jamais d'un établissement à un autre : le client s'y recrée ou s'y importe, et, dans un établissement d'un cabinet, ne s'y recrée que depuis son dossier lié (décision de Claude, option recommandée).

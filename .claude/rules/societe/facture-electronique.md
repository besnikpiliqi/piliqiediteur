---
paths:
  - "app/Domain/Facturation/**/PlateformeAgreee*"
  - "app/Domain/Facturation/**/AdresseDeReception*"
  - "app/Domain/Facturation/**/TransmissionPdp*"
  - "app/Filament/Societe/**/FactureElectronique*"
  - "app/Integrations/Pdp/**/Connexion*"
  - "app/Integrations/Pdp/**/Annuaire*"
  - "app/Integrations/Pdp/**/Reception*"
  - "tests/**/FactureElectronique*"
  - "database/migrations/*_create_adresses_reception_pdp_table.php"
  - "database/migrations/*_create_connexions_pdp_table.php"
  - "database/migrations/*_create_evenements_transmission_pdp_table.php"
  - "database/migrations/*_create_transmissions_pdp_table.php"
---

# Facture électronique

Plateforme agréée de la société, réception des factures électroniques, annuaire, e-reporting de la société et leurs états ; les règles partagées avec le cabinet sont dans commun/facture-electronique. Ses échanges avec la plateforme agréée s’inscrivent dans echanges_interfaces, table de societe/verification, par l’action de cette partie.

## Boutons qui l’ouvrent

- « Facture électronique » (entrée de menu) : Propriétaire et administrateur de tous les établissements

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Transmettre | C9.3, N9.8 | Transmet à la plateforme agréée la facture choisie dans « À rattraper ». | `transmissions_pdp`, `evenements_transmission_pdp`, `echanges_interfaces` | FEL19, FEL122 |
| Importer en charge | E24.7 | Confirmé, crée la charge « à valider » depuis la facture reçue, jointe comme pièce, qui passe « Importée en charge ». | `charges`, `lignes_de_charge`, `pieces_de_charge`, `transmissions_pdp`, `evenements_transmission_pdp` | FEL45, FEL50 |
| Déconnecter | N9.1, N9.2 | Par le propriétaire seul, le nom de la société retapé et le mot de passe redemandé, déconnecte la société de la plateforme agréée : PILIQI n’envoie plus rien par elle. | `connexions_pdp`, `adresses_reception_pdp`, `echanges_interfaces`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements` | FEL26, FEL25, CEQ97 |
| Ajouter le code | N9.1 | Ajoute un code de routage à l’adresse d’un établissement dans l’annuaire. | `adresses_reception_pdp`, `echanges_interfaces`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements` | FEL24, FEL25 |
| Connecter | N9.1, N9.8 | Avec le mot de passe, ouvre la connexion à SUPER PDP, en attente de l’accord formel, et inscrit les adresses de l’annuaire. | `connexions_pdp`, `adresses_reception_pdp`, `echanges_interfaces`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements` | FEL22, FEL23, FEL24, FEL25 |
| Déclarer | N9.1 | Enregistre la taille de l’entreprise, datée, qui fixe la date de l’obligation d’émettre. | `regimes_tva_societe` | SOC73 |
| Reprendre l’accord formel | N9.1 | Avec le mot de passe, fait signer de nouveau l’accord formel chez SUPER PDP. | `connexions_pdp`, `echanges_interfaces` | CEQ97, FEL23 |
| Attribuer | N9.5 | Confirmé, attribue la facture reçue à l’établissement choisi. | `transmissions_pdp`, `evenements_transmission_pdp`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements` | FEL32, FEL33, FEL35 |
| Transmettre la rectification | N9.6 | Sur une période rejetée par la plateforme (TDB63) : confirmé, transmet la rectification de toute la période d’e-reporting. Les autres rectifications partent d’elles-mêmes. | `transmissions_pdp`, `evenements_transmission_pdp`, `echanges_interfaces` | FEL108 |
| Transmettre 5 factures | N9.8 | Confirmé, transmet les factures émises avant la connexion. | `transmissions_pdp`, `evenements_transmission_pdp`, `echanges_interfaces` | FEL19, FEL122 |
| Tout rattraper (9) | C9.3 | Confirmé, transmet les factures pas encore transmises et les périodes d’e-reporting en retard. | `transmissions_pdp`, `evenements_transmission_pdp`, `echanges_interfaces` | FEL122 |

### Sans effet

- Attribuer à
- Importer en charge de toute la société
- Ajouter un code de routage
- Déclarer la taille
- Télécharger l’accusé

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| C9.3 | `images-module-09/C9.3-a-rattraper-periodes-depuis-l-obligation`, `images-module-09/C9.3-tout-rattraper` | Facture électronique ; Factures émises avant la connexion ; Périodes d’e-reporting dues depuis la date de l’obligation |
| E24.7 | `images-module-1d/images-module-24-E24.7-a-attribuer-facture-de-piliqi`, `images-module-1d/images-module-24-E24.7-a-attribuer-importer-en-charge-de-toute-la-societe`, `images-module-1d/images-module-24-E24.7-a-attribuer-sans-le-bouton`, `images-module-1d/images-module-24-E24.7-importer-en-charge-facture-de-piliqi`, `images-module-1c/images-module-24-E24.7-a-attribuer-sans-le-bouton` | Facture électronique |
| N9.1 | `images-module-09/N9.1-ajouter-un-code-de-routage`, `images-module-09/N9.1-connecter`, `images-module-09/N9.1-connecter-mot-de-passe-incorrect`, `images-module-09/N9.1-declarer-la-taille`, `images-module-09/N9.1-plateforme-adresse-retiree`, `images-module-09/N9.1-plateforme-connectee`, `images-module-09/N9.1-plateforme-deconnectee`, `images-module-09/N9.1-plateforme-en-attente-de-l-accord`, `images-module-09/N9.1-plateforme-hors-territoires-de-la-tva`, `images-module-09/N9.1-plateforme-lecture-seule`, `images-module-09/N9.1-plateforme-ne-repond-pas`, `images-module-09/N9.1-plateforme-non-connectee`, `images-module-09/N9.1-plateforme-societe-non-validee`, `images-module-1c/images-module-09-N9.1-plateforme-lecture-seule` | Facture électronique ; Connexion ; Obligation ; Adresses de l’annuaire |
| N9.2 | `images-module-09/N9.2-deconnecter-la-plateforme`, `images-module-09/N9.2-deconnecter-mot-de-passe-incorrect`, `images-module-09/N9.2-deconnecter-nom-incorrect` | Facture électronique ; Connexion ; Obligation ; Adresses de l’annuaire |
| N9.5 | `images-module-09/N9.5-a-attribuer`, `images-module-09/N9.5-a-attribuer-vide`, `images-module-09/N9.5-attribuer` | Facture électronique |
| N9.6 | `images-module-09/N9.6-accuse-reception-periode-e-reporting-fichier`, `images-module-09/N9.6-e-reporting-activite-exoneree`, `images-module-09/N9.6-e-reporting-attente-de-la-cloture`, `images-module-09/N9.6-e-reporting-detail-de-la-periode`, `images-module-09/N9.6-e-reporting-paiements`, `images-module-09/N9.6-e-reporting-periode-en-retard`, `images-module-09/N9.6-e-reporting-periode-rejetee`, `images-module-09/N9.6-e-reporting-transactions`, `images-module-09/N9.6-rectifier-la-periode` | Facture électronique ; Période du 21/11/2027 au 30/11/2027 ; Par catégorie et par taux ; Par établissement ; Novembre 2027, par taux |
| N9.8 | `images-module-09/N9.8-a-rattraper`, `images-module-09/N9.8-a-rattraper-non-connectee`, `images-module-09/N9.8-a-rattraper-vide`, `images-module-09/N9.8-facture-ou-periode-rattrapee-ligne-passe-transmi`, `images-module-09/N9.8-tout-transmettre` | Facture électronique ; Factures émises avant la connexion ; Périodes d’e-reporting dues depuis la date de l’obligation |

## Boutons qui ouvrent

- « Tout transmettre » (C9.3) : N9.8 · Facture électronique
- « i » (C9.3)
- « Tout rattraper » (C9.3) : C9.3 · Facture électronique
- « Tout rattraper (9) » (C9.3) : N9.8 · Facture électronique
- « Afficher le mot de passe » (N9.1)
- « Aller chez SUPER PDP » (N9.1) : N9.1 · Facture électronique

## Mène à

- `etablissement/factures-d-achat` : « Ouvrir »
- `societe/charges` : « Importer en charge »

## Tables

- `adresses_reception_pdp` : une adresse de l'annuaire de la facture électronique qui mène à un établissement : son adresse SIREN_SIRET ou un de ses codes de routage.
- `connexions_pdp` : une connexion de la société à la plateforme agréée SUPER PDP, avec l'accord formel que celle-ci rend ; une reconnexion est une autre ligne.
- `evenements_transmission_pdp` : un statut reçu de la plateforme agréée ou envoyé par PILIQI, un rapport de validation, un accusé ou un incident d'une transmission.
- `transmissions_pdp` : un dépôt à la plateforme agréée (document, opération internationale, journée ou période d'e-reporting), dont l'uuid est la référence, ou une facture reçue d'elle.

## Lot

- L39, L38, L40

## Fichiers communs

- `commun/isolation`, `commun/isolation-espace-de-la-societe`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/vitesse-et-tables-de-totaux`, `commun/outillage`, `commun/demandes-repetees`, `commun/isolation-cabinets`, `commun/facture-electronique`, `commun/a-faire`, `commun/organisation`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Points ouverts

Aucun.

## Règles

### Lois à relire avant leur lot · [LOI123] L38 · Connexion SUPER PDP et annuaire

- [LOI125] **S080** (source non officielle) · CGI, art. 1737, III et IV bis, et 1788 D, décret n° 2022-1299 et les dates de la facture électronique (Légifrance, impots.gouv.fr) : réception au 01/09/2026 pour toutes ; émission au 01/09/2026 pour les grandes entreprises et les ETI, au 01/09/2027 pour les autres ; catégorie de l'entreprise ; amendes de 50 € par facture et de 500 € par transmission, au plus 15 000 € par an. Règles : « Facture électronique (SUPER PDP) », « Émission obligatoire (décision de Claude » et « L'aide de la connexion dit les sanctions ». Aussi L39 à L41.

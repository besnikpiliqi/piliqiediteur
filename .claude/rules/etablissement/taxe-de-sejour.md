---
paths:
  - "app/Domain/Facturation/**/*{TaxeDeSejour,Hebergement}*"
  - "app/Filament/App/**/*{TaxeDeSejour,Hebergement}*"
  - "app/Policies/*{TaxeDeSejour,Hebergement}*"
  - "tests/**/*{TaxeDeSejour,Hebergement}*"
  - "database/migrations/*_create_hebergements_table.php"
  - "database/migrations/*_create_periodes_taxe_sejour_table.php"
  - "database/migrations/*_create_tarifs_taxe_sejour_table.php"
  - "database/migrations/*_create_taxe_de_sejour_du_site_table.php"
---

# Taxe de séjour

Taxe de séjour d’un établissement « Hébergement » : hébergements et prestations, tarifs, taxes additionnelles, état de chaque période et reversement, régime au forfait. Le calcul de la taxe au réel et les documents d’un hébergement, que font aussi la caisse et les factures, sont dans `commun/hebergement`.

## Boutons qui l’ouvrent

- « Taxe de séjour » (entrée de menu) : Menus de la maquette : responsable. Accès : établissement qui a coché « Hébergement » ; saisir les tarifs et reverser : selon les autorisations (« Comptes et équipe »).

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Noter le reversement | N8.1 | Note le montant reversé, sa date, sa référence et son bénéficiaire. | `periodes_taxe_sejour` | `HCL47` |
| Proposer les tarifs du catalogue | N8.1 | Chaque « Confirmer » de la fenêtre enregistre le tarif du catalogue pour la catégorie de l’hébergement. | `tarifs_taxe_sejour` | `HCL26` |
| Ajouter le tarif | N8.1 | Enregistre le tarif voté saisi à la main. | `tarifs_taxe_sejour` | `HCL25`, `HCL28` |
| Ajouter un hébergement | N8.1 | La fenêtre enregistre l’hébergement, sa nature, sa catégorie, son adresse et ses prestations. | `hebergements` | `HCL38`, `HCL39` |
| Enregistrer | N8.1 | Enregistre le mode de la taxe, la période de perception, la date du reversement, le bénéficiaire et les plateformes utilisées. | `etablissements` | `HCL44` |
| Confirmer (taxe additionnelle) | N8.1 | Enregistre la taxe additionnelle et sa date de début. | `tarifs_taxe_sejour` | `HCL27` |
| Établir l’état | N8.1 | Établit et fige l’état de la période, avec les montants à reverser. | `periodes_taxe_sejour` | `HCL45`, `HCL46` |
| Ajouter | C8.7, N8.1 | Dans la fenêtre, enregistre l’hébergement et ses prestations, ou le tarif voté. | `hebergements`, `tarifs_taxe_sejour` | `HCL25`, `HCL38` |

### Sans effet

- Exporter
- Télécharger
- Ajouter un tarif
- Télécharger (PDF)
- Télécharger (tableur)

## Tâches

- `taxe_de_sejour_du_site` : référentiel du site du barème, des taxes additionnelles et du catalogue de la DGFiP, chargé par l’éditeur (`OUT53`).

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| C8.7 | `images-module-08/C8.7-hebergements-prestations` | Taxe de séjour ; Hôtel du Golfe ; Meublé Les Remparts ; Chambre d’hôtes La Vigie |
| N8.1 | `images-module-08/N8.1-apercu-pdf-etat-taxe-sejour`, `images-module-1d/images-module-08-N8.1-noter-le-reversement-interet-de-retard`, `images-module-08/N8.1-taxe-de-sejour-ajouter-un-hebergement`, `images-module-08/N8.1-taxe-de-sejour-ajouter-un-meuble-sans-numero`, `images-module-08/N8.1-taxe-de-sejour-ajouter-un-tarif-au-dessus-du-plafond`, `images-module-08/N8.1-taxe-de-sejour-ajouter-un-tarif-refuse`, `images-module-08/N8.1-taxe-de-sejour-ajouter-un-tarif-sous-le-plancher`, `images-module-08/N8.1-taxe-de-sejour-ajouter-un-taux-refuse`, `images-module-08/N8.1-taxe-de-sejour-aucun-hebergement`, `images-module-08/N8.1-taxe-de-sejour-catalogue-non-publie`, `images-module-08/N8.1-taxe-de-sejour-etat-a-etablir`, `images-module-08/N8.1-taxe-de-sejour-etat-etabli`, `images-module-08/N8.1-taxe-de-sejour-etats-et-reversements`, `images-module-08/N8.1-taxe-de-sejour-forfait`, `images-module-08/N8.1-taxe-de-sejour-hebergements`, `images-module-08/N8.1-taxe-de-sejour-lecture-seule`, `images-module-08/N8.1-taxe-de-sejour-noter-le-reversement`, `images-module-08/N8.1-taxe-de-sejour-noter-le-reversement-en-retard`, `images-module-08/N8.1-taxe-de-sejour-proposer-les-tarifs-du-catalogue`, `images-module-08/N8.1-taxe-de-sejour-reglages`, `images-module-08/N8.1-taxe-de-sejour-tarif-hors-bareme-confirme`, `images-module-08/N8.1-taxe-de-sejour-tarifs`, `images-module-08/N8.1-taxe-de-sejour-tarifs-2028-a-saisir`, `images-module-08/N8.1-taxe-de-sejour-taxes-additionnelles`, `images-module-08/N8.1-taxe-de-sejour-taxes-additionnelles-a-confirmer` | Taxe de séjour ; Hôtel du Golfe ; Meublé Les Remparts ; Chambre d’hôtes La Vigie ; État · Novembre 2027 ; État de la taxe de séjour · Novembre 2027 ; État · Octobre 2027 ; État de la taxe de séjour ·… |

## Boutons qui ouvrent

- « Autres gestes » (C8.7)
- « Établir l’état » (N8.1) : N8.1 · État de la taxe de séjour · Octobre 2027
- « Taxe de séjour » (N8.1) : N8.1 · Taxe de séjour

## Tables

- `hebergements` : hébergement que loue l'établissement ; sa nature, sa catégorie et sa commune donnent son tarif de taxe de séjour, ses prestations la TVA de sa nuitée.
- `periodes_taxe_sejour` : période de perception de la taxe de séjour au profit d'une commune, avec ses totaux par taxe, son état et son reversement.
- `tarifs_taxe_sejour` : tarif de la taxe de séjour au réel que l'établissement a confirmé pour une commune, une nature, une catégorie et une période, avec ses taxes additionnelles.
- `taxe_de_sejour_du_site` : données publiques de la taxe de séjour : barème de chaque année, taxes additionnelles de chaque département et catalogue des tarifs de la DGFiP.

## Lot

- L31

## Fichiers communs

- `commun/isolation`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/vitesse-et-tables-de-totaux`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/outillage`, `commun/organisation`, `commun/documents-de-vente`, `commun/calcul-des-ventes`, `commun/tva-sur-la-marge`, `commun/ventes-hors-de-france`, `commun/versions-des-regles-fiscales`, `commun/demandes-repetees`, `commun/hebergement`, `commun/lecture-seule-et-fermeture`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

### Hébergement, chantiers et location

- [HCL23] Hébergement (établissement « Hébergement ») :
  - [HCL36] Taxe de séjour au forfait (mêmes établissements) : rien sur la facture ; c'est une charge de l'établissement.
  - [HCL37] Hébergements (décision de Claude) :
    - [HCL38] Un établissement « Hébergement » a au moins un hébergement, avec son adresse, sa nature, dans la liste fermée des dix natures de l'article R. 2333-44 du code général des collectivités territoriales, et sa catégorie (étoiles, « non classé » ou « en attente de classement ») ; le tarif de la taxe de séjour suit sa nature et sa catégorie ; un hébergement qui porte un séjour ne change plus de nature ni de catégorie : un nouvel hébergement le remplace.
    - [HCL39] Chaque hébergement déclare les prestations qu'il offre à tout client : petit-déjeuner, nettoyage régulier des locaux, linge de maison, réception de la clientèle ; au moins trois d'entre elles mettent sa nuitée au taux de l'hébergement, sinon elle est exonérée (voir « Prix et TVA des ventes », « Hébergement ») ; un hébergement qui porte un séjour ne change plus de prestations : un nouvel hébergement le remplace (décision de Claude, option recommandée).
    - [HCL40] Un meublé de tourisme porte son numéro de déclaration (code du tourisme, L. 324-1-1), sans format imposé : sans lui, PILIQI avertit, sans refuser : « Ce meublé n'a pas de numéro de déclaration : la loi l'exige sur toute offre (code du tourisme, L. 324-2). » ; le numéro s'imprime sur le ticket, la facture et l'état, qui signale un meublé sans numéro.
    - [HCL41] La nuitée d'un meublé de tourisme ou d'une chambre d'hôtes porte la taxe de séjour comme toute nuitée ; l'aide rappelle qu'une résidence principale ne se loue en meublé de tourisme que cent vingt jours par an, ou moins, jusqu'à quatre-vingt-dix, si la commune l'a décidé (L. 324-1-1, IV), ce que PILIQI ne suit pas.
    - [HCL42] Une formule à prix unique d'un hébergement dont la nuitée est exonérée se partage comme un menu (voir « Prix et TVA des ventes », « Restauration ») : la part de l'hébergement est une ligne exonérée, avec le motif « Location d'un logement, hors hébergement », les repas des lignes de leur taux ; la taxe de séjour prend le HT de la ligne d'hébergement ; sans ce motif déclaré, la formule ne se vend pas, avec le message de la nuitée (décision de Claude, option recommandée).
  - [HCL43] État de la taxe de séjour et reversement (décision de Claude) :
    - [HCL44] Les périodes de perception et les dates de reversement sont celles de la délibération (L. 2333-34, I), saisies dans les réglages de la taxe de séjour.
    - [HCL45] L'état d'une période porte, pour chaque hébergement et chaque perception, ce que liste L. 2333-34, III : date du début du séjour, date de la perception, adresse de l'hébergement, personnes, nuitées, prix de chaque nuitée d'un hébergement non classé, montant collecté, détail de chaque taxe additionnelle, numéro de déclaration du meublé, motifs d'exonération ; puis ses totaux par taxe ; il se télécharge en PDF et en tableur et se garde dix ans.
    - [HCL46] La taxe d'un séjour compte dans la période de la date du ticket ou de la facture qui la porte, la taxe étant perçue avant le départ même quand le paiement est différé (L. 2333-33) ; un avoir compte dans la sienne, en négatif ; la facture qui remplace un ticket compte avec le séjour de ce ticket ; un état établi ne change plus, et un document émis après lui entre dans l'état suivant.
    - [HCL47] « Noter le reversement » : montant, date, référence et bénéficiaire (commune ou intercommunalité) ; après la date de la délibération, l'aide rappelle l'intérêt de retard de 0,20 % par mois (L. 2333-38), saisi à part dans la même fenêtre.
    - [HCL48] Case du séjour « Taxe collectée par la plateforme », avec le nom de la plateforme : le document n'a pas de ligne « Taxe de séjour », et l'état liste ce séjour à part, hors du montant à reverser ; pour un loueur professionnel, l'aide rappelle que la plateforme ne collecte que si l'établissement l'y a habilitée (L. 2333-34, II) ; les réglages de la taxe gardent les plateformes habilitées, que le séjour propose (décision de Claude).
    - [HCL49] « Signaler un départ sans paiement », sur la fiche du document, prépare l'avis au maire et la demande d'exonération adressée au juge du tribunal judiciaire, à déposer entre les mains du maire sous huit jours, avec la copie du document ; sinon, la taxe reste due par l'établissement (L. 2333-35) ; la fiche dit « Signalez ce départ au maire avant le JJ/MM (CGCT, L. 2333-35). », et l'état garde le séjour avec « Départ sans paiement signalé le … ».

### Lois à relire avant leur lot · [LOI98] L31 · Hébergement et taxe de séjour

- [LOI100] **S024** (source non officielle) · Code général des collectivités territoriales, L. 2333-26 à L. 2333-47 (dont L. 2333-30 et L. 2333-38), R. 2333-43 et R. 2333-44 : tarifs, taux des hébergements non classés et leur plafond, intérêt de 0,20 % par mois du reversement en retard, tarifs transmis à la DGFiP et catalogue annuel ; les taxes additionnelles et le taux de 1 % à 5 % sont confirmés (collectivites-locales.gouv.fr). Règles : « Hébergement, chantiers et location », « Taxe de séjour au réel (établissement » ; « Vendeurs et tableau de bord », « Reversement en retard depuis le » ; « Outillage », « Référentiels du site (décision de Claude ».
- [LOI101] **S034** · Codes fiscaux de Saint-Barthélemy et de Saint-Pierre-et-Miquelon (sites des collectivités) : taxe de séjour de 5 % des nuitées. Règle : « Territoires et ventes hors de France », « Saint-Barthélemy et Saint-Pierre-et-Miquelon : aucune ».

### Clients, produits, fournisseurs

- Clients, produits, fournisseurs (CAT18) :
  - [CAT44] Dans un établissement qui a coché « Hébergement », une formule à prix unique (chambre et petit-déjeuner, demi-pension) garde de même sur sa fiche ses composants et leur prix TTC à la carte, dont l'hébergement, base de la taxe de séjour proportionnelle (voir « Hébergement, chantiers et location ») (décision de Claude).

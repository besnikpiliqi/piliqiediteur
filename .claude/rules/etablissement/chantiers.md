---
paths:
  - "app/Domain/Facturation/**/*{Chantier,Situation,Avenant,Certification}*"
  - "app/Filament/App/**/*{Chantier,Situation,Avenant,Certification}*"
  - "app/Policies/*{Chantier,Situation,Avenant,Certification}*"
  - "tests/**/*{Chantier,Situation,Avenant,Certification}*"
  - "database/migrations/*_create_chantiers_table.php"
  - "database/migrations/*_create_modeles_de_mentions_table.php"
---

# Chantiers

Chantiers de l’établissement « Chantiers » : fiche du chantier, situations et facture de solde, avenant, réception et opposition. L’avoir sur une situation, la mention de certification et l’attestation d’assurance décennale, que suivent aussi les devis, les factures et les avoirs, sont dans `commun/chantiers`.

## Boutons qui l’ouvrent

- « Chantiers » (entrée de menu) : Menus de la maquette : responsable. Accès : établissement qui a coché « Chantiers » ; selon les autorisations d’établissement cochées (« Comptes et équipe »).

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Noter la réception | N8.4 | Note la date de la réception, les réserves et le procès-verbal, et fixe l’échéance des retenues de garantie. | `chantiers`, `pieces_fiche_stock`, `totaux_a_encaisser`, `fichiers_en_controle` | `HCL98` |
| Créer le devis d’avenant | N8.4 | Crée un devis en brouillon rattaché au chantier. | `devis`, `lignes_devis` | `HCL97` |
| Encaisser la retenue | N8.4 | La fenêtre enregistre l’encaissement de la retenue de garantie, imputé sur sa facture de situation. | `paiements`, `paiement_allocations`, `recus_paiement`, `lignes_recu_paiement`, `sequences_documents`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `totaux_encaissements_jour`, `totaux_a_encaisser`, `repartitions_encaissements`, `totaux_micro_jour`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `liens_paiement`, `totaux_pieces_jour`, `clotures_caisse_personnelles_paiements`, `factures`, `totaux_ventes_taux_jour`, `chantiers` | `PAI78`, `PAI79` |
| Noter l’opposition | N8.4 | Note l’opposition à la retenue, avec son motif et la lettre : la retenue sort des montants à encaisser. | `chantiers`, `pieces_fiche_stock`, `totaux_a_encaisser`, `fichiers_en_controle` | `HCL99` |
| Lever l’opposition | N8.4 | Lève l’opposition : la retenue redevient due. | `chantiers`, `totaux_a_encaisser` | `HCL99` |
| Émettre la facture de solde | N8.5 | Émet la facture de solde du chantier. | `factures`, `lignes_facture`, `sequences_documents`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `totaux_ventes_jour`, `totaux_ventes_taux_jour`, `totaux_clients_jour`, `totaux_produits_jour`, `totaux_factures_jour`, `totaux_a_encaisser`, `totaux_micro_jour`, `totaux_ventes_union_mois`, `repartitions_encaissements`, `mouvements_stock`, `produits`, `totaux_stock_jour`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `transmissions_pdp`, `totaux_pieces_jour`, `totaux_depots_jour`, `clotures_caisse_personnelles_paiements`, `recus_paiement` | `HCL67`, `HCL72` |
| Émettre la situation | N8.5 | Émet la facture de situation de l’avancement saisi, avec sa retenue et les acomptes déduits. | `factures`, `lignes_facture`, `sequences_documents`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `totaux_ventes_jour`, `totaux_ventes_taux_jour`, `totaux_clients_jour`, `totaux_produits_jour`, `totaux_factures_jour`, `totaux_a_encaisser`, `totaux_micro_jour`, `totaux_ventes_union_mois`, `repartitions_encaissements`, `mouvements_stock`, `produits`, `totaux_stock_jour`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `transmissions_pdp`, `totaux_pieces_jour`, `totaux_depots_jour`, `clotures_caisse_personnelles_paiements`, `recus_paiement` | `HCL72`, `HCL75`, `HCL77` |
| Ouvrir un chantier | N8.3 | Ouvre le chantier d’un devis accepté, avec son client et son adresse. | `chantiers` | `HCL66` |
| Réserves levées | N8.4 | Note la date de la levée des réserves, sans changer l’échéance de la retenue. | `chantiers` | HCL98, DRE17 |

### Sans effet

- Exporter la liste
- Ajouter un avenant
- Noter une opposition

## Tâches

- `modeles_de_mentions` : référentiel du site des mentions de certification des travaux, chargé par l’éditeur (`OUT53`, `HCL81`).

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| N8.3 | `images-module-08/N8.3-chantiers`, `images-module-08/N8.3-chantiers-lecture-seule`, `images-module-08/N8.3-chantiers-receptionnes`, `images-module-08/N8.3-chantiers-sans-attestation`, `images-module-08/N8.3-chantiers-vide` | Chantiers |
| N8.4 | `images-module-08/N8.4-chantier`, `images-module-08/N8.4-chantier-ajouter-un-avenant`, `images-module-08/N8.4-chantier-caution-bancaire`, `images-module-08/N8.4-chantier-consignation`, `images-module-08/N8.4-chantier-lecture-seule`, `images-module-08/N8.4-chantier-noter-la-reception`, `images-module-08/N8.4-chantier-noter-la-reception-avec-reserves`, `images-module-08/N8.4-chantier-noter-une-opposition`, `images-module-08/N8.4-chantier-noter-une-opposition-apres-l-echeance`, `images-module-08/N8.4-chantier-receptionne`, `images-module-08/N8.4-chantier-retenue-echue`, `images-module-08/N8.4-chantier-sans-attestation`, `images-module-08/N8.4-chantier-solde`, `images-module-08/N8.4-chantier-sous-opposition` | Chantier · M. et Mme Le Bihan ; Chantier ; Lignes du devis et des avenants ; Situations ; Avenants ; Réception et retenue ; Chantier · M. Hamon ; Situations et solde |
| N8.5 | `images-module-08/N8.5-apercu-avant-emission-situation-travaux-ou-factu`, `images-module-08/N8.5-facture-de-solde`, `images-module-08/N8.5-nouvelle-situation`, `images-module-08/N8.5-nouvelle-situation-aucune-ligne-avancee`, `images-module-08/N8.5-nouvelle-situation-certification-manquante`, `images-module-08/N8.5-nouvelle-situation-refus-avancement`, `images-module-08/N8.5-nouvelle-situation-refus-plus-de-100`, `images-module-08/N8.5-nouvelle-situation-sans-attestation`, `images-module-08/N8.5-situation-en-autoliquidation` | Nouvelle situation ; Chantier ; Avancement des lignes ; Calcul ; Mentions et pièces jointes ; Facture de solde |

## Boutons qui ouvrent

- « Autres gestes » (N8.3)
- « Chantiers » (N8.4) : N8.3 · Chantiers
- « Nouvelle situation » (N8.4) : N8.5 · Nouvelle situation
- « Facture de solde » (N8.4) : N8.5 · Facture de solde
- « Réserves levées » (N8.4) : N8.4 · Chantier · M. et Mme Le Bihan
- « Aperçu » (N8.5) : N8.5 · Aperçu avant émission · situation n° 2 · PILIQI

## Mène à

- `etablissement/devis` : « Créer le devis d’avenant », « Voir le devis »
- `etablissement/retenues-a-encaisser` : « Encaisser la retenue »

## Tables

- `chantiers` : chantier d'un client, né d'un devis accepté, avec sa retenue de garantie, sa réception et l'opposition sur la retenue.
- `modeles_de_mentions` : texte, mot pour mot, des mentions du taux réduit des travaux dans un logement ; le document copie le texte et sa référence.

## Lot

- L32

## Fichiers communs

- `commun/isolation`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/vitesse-et-tables-de-totaux`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/outillage`, `commun/organisation`, `commun/documents-de-vente`, `commun/calcul-des-ventes`, `commun/tva-sur-la-marge`, `commun/ventes-hors-de-france`, `commun/versions-des-regles-fiscales`, `commun/demandes-repetees`, `commun/chantiers`, `commun/lecture-seule-et-fermeture`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

### Hébergement, chantiers et location

- [HCL65] Chantiers (établissement « Chantiers ») :
  - [HCL66] Un chantier réunit un client, une adresse et un devis accepté ; ses factures s'y rattachent.
  - [HCL67] Une facture de situation est numérotée comme toute facture, calculée comme le disent les points qui suivent, et porte son numéro de situation et l'avancement de chacune de ses lignes, et les acomptes qu'elle déduit ; la dernière est la facture de solde.
  - [HCL69] Sa retenue de garantie s'imprime avec son taux, son montant et « payable un an après la réception des travaux », ou la caution bancaire ou la consignation qui la remplace ; son échéance se fixe quand la date de réception se note sur le chantier, et elle ne se relance jamais avant.
  - [HCL70] La mention par laquelle le client certifie les conditions du taux intermédiaire ou réduit des travaux dans un logement (logement achevé depuis plus de deux ans, ni immeuble neuf ni travaux qui le reconstruisent ; voir « Prix et TVA des ventes », « Travaux dans un logement ») s'imprime mot pour mot d'après le modèle publié au BOFiP à la date du devis, dont la référence s'imprime en petit sous la mention ; elle s'accepte avec le devis (« Bon pour accord » du lien de réponse) ou se porte sur la facture, et la copie que l'établissement en garde s'archive avec le document.
  - [HCL71] Les mentions d'assurance professionnelle y sont obligatoires (voir « Documents de vente », « Identité imprimée »).
  - [HCL72] Une facture de situation facture l'avancement depuis la précédente, ligne par ligne : le TTC d'une ligne de situation est le TTC de sa ligne du devis × son avancement cumulé, arrondi une fois au centime le plus proche (un demi-centime exact au centime supérieur), moins le TTC déjà facturé de cette ligne par les situations précédentes, avoirs déduits ; la facture de solde prend le reste, et les situations d'une ligne égalent au centime son TTC au devis.
  - [HCL73] La TVA et le HT de chaque ligne de situation se calculent ensuite depuis ce TTC, comme pour toute vente, avec l'ajustement d'un centime par taux de la facture.
  - [HCL75] La retenue de garantie est au plus 5 % du TTC de chaque situation : ce TTC × son taux, arrondi une fois au centime le plus proche (un demi-centime exact au centime supérieur), ou le montant d'un contrat qui la calcule autrement, saisi à la main, sans dépasser 5 % du TTC ; « Factures et devis » en règle le taux et le mode (déduite, caution bancaire ou consignation) proposés à chaque nouveau chantier, qui les change (décision de Claude).
  - [HCL76] Elle ne change ni le TTC, ni la TVA, ni le HT de la facture, seulement son net à payer : c'est la dernière part de son dû, à encaisser un an après la réception des travaux, échéance fixée quand la date de réception se note sur le chantier, sauf caution bancaire ou consignation (voir plus haut) ; sa TVA devient exigible avec cet encaissement, comme celle de tout encaissement de services, ou dès la facture sous l'option pour les débits (voir « TVA exigible et régimes de TVA »).
  - [HCL77] Les acomptes d'un chantier s'imputent sur ses situations dans leur ordre : chacune en déduit ce qui reste des acomptes, jusqu'à son TTC moins sa retenue de garantie, calculée sur son TTC, acomptes non déduits ; leur TVA se répartit sur chaque situation comme sur une facture finale (voir « Prix et TVA des ventes », « Acomptes »).
  - [HCL78] Exemple : un devis de 20 000,00 € TTC à 10 % ; situation n° 1 à 60 % : 12 000,00 € TTC, TVA 1 090,91 €, HT 10 909,09 € ; retenue de 5 % : 600,00 € ; net à payer 11 400,00 € ; avec un acompte de 3 000,00 € reçu avant (TVA 272,73 €), net à payer 8 400,00 €.
  - [HCL79] Facture électronique d'une situation : type 380, cadre B1, S1 ou M1 selon ses lignes, ou B4, S4 ou M4 quand elle impute un acompte, transmise avec son TTC entier (spécifications externes, annexe 7, G1.01, G1.02 et G1.60) ; sa retenue de garantie, son taux, son échéance et son numéro de situation s'écrivent dans sa note et ses conditions de paiement tant que leur codage n'est pas fixé, ce qui se vérifie sur le bac à sable de SUPER PDP et dans la norme XP Z12-014 avant le lot qui la code ; elle ne se remet jamais en PDF à la place de la facture électronique (décision de Claude).
  - [HCL96] Avenant, réception et opposition (décision de Claude) :
    - [HCL97] « Ajouter un avenant » sur la fiche du chantier crée un devis rattaché au chantier ; accepté, ses lignes rejoignent la grille des situations et la retenue de garantie s'applique à ses situations ; le devis initial ne change jamais.
    - [HCL98] « Noter la réception » : date, avec ou sans réserves, réserves en clair, procès-verbal en fichier ; l'échéance de la retenue, un an après la réception (loi n° 71-584 du 16/07/1971, art. 2), est le même jour de l'année suivante, le 28 février pour une réception du 29 février (décompte de l'article 641 du code de procédure civile, suivi par analogie) ; « Réserves levées le … » se note sans changer l'échéance.
    - [HCL99] « Noter une opposition » : date de sa notification, avant l'échéance, motif (inexécution des obligations de l'entreprise), lettre en fichier ; la retenue n'est plus « à encaisser » ; « Lever l'opposition » la rend due le jour même, ou à son échéance si elle n'est pas passée.
    - [HCL100] Une retenue remplacée par une caution bancaire ne se déduit pas : la facture imprime « Retenue de garantie remplacée par une caution bancaire », avec la banque et sa référence ; une retenue consignée imprime « Retenue de garantie consignée auprès de … », et son encaissement se note avec le payeur « Consignataire ».

### Documents de vente

- Documents de vente (DOC16) :
  - [DOC129] Documents d'un chantier (situations, retenue de garantie, mention de certification, assurance) : voir « Hébergement, chantiers et location », « Chantiers ».

### Lois à relire avant leur lot · [LOI103] L32 · Chantiers

- [LOI105] **S020** · BOI-TVA-LIQ-30-20-90-40, § 170 : travaux d'urgence, mention du prestataire au taux de 10 % seulement, ou aussi à 5,5 % ; le reste des travaux dans un logement est confirmé (version du 09/09/2026). Règle : « Hébergement, chantiers et location », « des travaux d'urgence, case ».

### Prix et TVA des ventes

- Prix et TVA des ventes (PTV22) :
  - [PTV123] Factures de situation, retenue de garantie et acomptes d'un chantier : voir « Hébergement, chantiers et location », « Chantiers ».

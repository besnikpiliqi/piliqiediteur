---
paths:
  - "app/Domain/Stock/**/StockSociete*"
  - "app/Domain/Stock/**/ValeurDuStock*"
  - "app/Domain/Occasion/**/RegistresSociete*"
  - "app/Domain/Occasion/**/RecepisseDeclarationPrealable*"
  - "app/Filament/Societe/**/StockEtOccasions*"
  - "app/Filament/Societe/**/RegistresEtOccasions*"
  - "tests/**/StockSociete*"
  - "tests/**/RegistresEtOccasions*"
  - "database/migrations/*_create_declarations_prealables_table.php"
---

# Stock et occasions

Stock de la société lu établissement par établissement : état du stock à une date, comptages, casses et dons (règles dans commun/stock), valeur du stock ; objets d'occasion, récépissé de la déclaration préalable, livres de la société, registre des objets et registre des dépôts, en lecture, chaque geste d’un dépôt se faisant dans son établissement (règles dans commun/livre-de-police). Le cabinet lié et l'expert-comptable déclaré y lisent les mêmes fenêtres (pages jumelles « -cabinet » et « -expert-comptable »).

## Boutons qui l’ouvrent

- « Stock et occasions » (entrée de menu) : Propriétaire et chaque administrateur, de tous les établissements ou d’une sélection, sur les établissements de sa portée
- « Registres et occasions » (entrée de menu) : Propriétaire et administrateur de tous les établissements d’une société qui tient un livre de police
- « État du stock à une date, comptages et casses (depuis « Ventes et achats » de l’expert-comptable déclaré) » (page hors menu) : expert-comptable déclaré, en lecture
- « État du stock à une date, comptages et casses (depuis « Ventes et achats » du dossier, espace du cabinet) » (page hors menu) : Équipe du dossier d’un cabinet lié, en lecture, selon les huit cases

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Mettre en atelier | E12.3, N12.3 | Passe l’objet « En atelier », sans toucher au stock. | `produits` | LDP77 |
| Réserver | E12.3, N12.3 | Passe l’objet « Réservé », sans toucher au stock. | `produits` | LDP77 |
| Remettre en vente | E12.3, N12.3 | Rend l’objet « En atelier » ou « Réservé » à la vente. | `produits` | LDP77 |
| Présenter le livre | E12.2, F21b.3, N12.2, N21.1, N21b.3 | Produit le PDF du livre d’un établissement et inscrit la présentation. | `presentations_livre`, `consultations_livre` | LDP22, LDP23 |
| Clore le livre | N21.1, N21b.3 | Confirmé, clôt le livre d’un établissement. | `livres_police` | LDP17 |
| Enregistrer le récépissé | E12.2 | Enregistre le récépissé de la déclaration préalable, l’ancien restant dans l’historique. | `declarations_prealables`, `fichiers_en_controle_societe` | LDP16 |
| Ouvrir le livre | E12.2 | Ouvre le livre de police d’un établissement et note l’ancien livre papier. | `livres_police` | LDP17 |
| Enregistrer | E12.2 | Note l’ancien livre papier : sa date de clôture et son lieu de rangement. | `livres_police` | LDP17 |

### Sans effet

- Télécharger en PDF
- Changer
- Modifier
- Imprimer le contrat de dépôt
- Imprimer
- Rendre l’objet
- Noter le règlement
- Prolonger le dépôt
- Prolonger
- Régler le déposant
- Imprimer la restitution
- Régler la globalisation dans les réglages fiscaux
- Télécharger
- Télécharger en XLSX
- Télécharger en CSV
- Clore
- Clore le livre de police Le livre de Lyon 3e · Guillotière ne recevra plus de rachat. Il…

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| C12.7 | `images-module-12/C12.7-releve-decembre`, `images-module-12/C12.7-releve-janvier` | Stock et occasions ; TVA sur marge par mois ; Lignes de la CA3 ; Globalisation de la marge |
| E12.2 | `images-module-1d/images-module-12-E12.2-avant-recepisse`, `images-module-1d/images-module-12-E12.2-livre-societe`, `images-module-1d/images-module-12-E12.2-ouvrir-un-livre` | Stock et occasions ; Livre de police · Paris 11e · Oberkampf ; Les rachats · 6 lignes ; Déclaration préalable de la société |
| E12.3 | `images-module-1d/images-module-12-E12.3-registre-des-objets` | Stock et occasions ; Registre des objets ; En stock depuis plus de 90 jours · 1 objet |
| E12.4 | `images-module-1d/images-module-12-E12.4-depot-vente`, `images-module-1d/images-module-12-E12.4-depot-vente-echeance`, `images-module-1d/images-module-12-E12.4-depot-vente-vide` | Stock et occasions ; Registre des dépôts · 6 lignes ; Registre des dépôts · 1 ligne ; Registre des dépôts |
| E12.5 | `images-module-1d/images-module-12-E12.5-globalisation`, `images-module-1d/images-module-12-E12.5-releve-decembre`, `images-module-1d/images-module-12-E12.5-releve-janvier`, `images-module-1d/images-module-12-E12.5-tva-sur-marge` | Stock et occasions ; TVA sur marge par mois ; Novembre 2027, par taux ; Lignes de la CA3 ; Globalisation de la marge |
| E19.12 | `images-module-1d/images-module-19-E19.12-etat-du-stock-societe` | Stock et occasions ; Registre des objets |
| E19.13 | `images-module-19/E19.13-etat-du-stock-cabinet` | SAS Lebrun Mobile |
| E19.8 | `images-module-1d/images-module-19-E19.8-stock-et-occasions-societe` | Stock et occasions ; Valeur du stock des marchandises ; Registre des objets |
| E5.14 | `images-module-1d/images-module-05-E5.14-stock-et-occasions-valeur-du-stock` | Stock et occasions ; Valeur du stock des marchandises ; Registre des objets |
| F12.10 | `images-module-12/F12.10-registre`, `images-module-12/F12.10-tva-sur-marge` | Stock et occasions ; Registre des objets ; Un objet réparé avant sa vente ; TVA sur marge de novembre 2027, par taux ; Lignes de la CA3 |
| F12.11 | `images-module-12/F12.11-registre` | Stock et occasions ; Registre des objets ; Retirés du registre · 3 téléphones neufs de Vincennes |
| F12.12 | `images-module-12/F12.12-depot-vente` | Stock et occasions ; Objets vendus · sur la marge |
| F12.14 | `images-module-12/F12.14-menu-societe` | Stock et occasions ; Registre des objets |
| F21b.3 | `images-module-22/F21b.3-livre-de-police-phrase-du-cabinet` | Stock et occasions ; Livre de police · Lyon 3e · Guillotière ; Les rachats · 24 lignes |
| F21b.4 | `images-module-22/F21b.4-stock-et-occasions-phrase-du-cabinet` | Stock et occasions ; Registre des objets |
| N10.7 | `images-module-10/N10.7-ecran-registres-occasions-menu-sh-s-haddad-propr` | Stock et occasions ; Valeur du stock des marchandises ; Registre des objets |
| N12.2 | `images-module-12/N12.2-historique-recepisses-declaration-prealable` | Stock et occasions ; Déclaration préalable de la société ; Livre de police · Paris 11e · Oberkampf ; Les rachats · 6 lignes |
| N12.3 | `images-module-12/N12.3-registre-objets-objet-mis-atelier`, `images-module-12/N12.3-registre-objets-objet-remis-vente`, `images-module-12/N12.3-registre-objets-objet-reserve` | Stock et occasions ; Registre des objets ; En stock depuis plus de 90 jours · 1 objet |
| N14.2 | `images-module-14/N14.2-etat-du-stock-cabinet` | SAS Lebrun Mobile |
| N19.1 | `images-module-19/N19.1-comptages-et-casses-cabinet`, `images-module-19/N19.1-fiche-comptage-ou-casse-validee-lue-lecture-seul` | SAS Lebrun Mobile |
| N21.1 | `images-module-21/N21.1-cloture-livre-police-etablissement` | Stock et occasions ; Livre de police · Lyon 3e · Guillotière ; Les rachats · 24 lignes |
| N21b.3 | `images-module-22/N21b.3-apercu-recepisse-declaration-prealable-pdf-ou-ph`, `images-module-22/N21b.3-cloture-livre-police-etablissement-confirmation`, `images-module-22/N21b.3-cloture-livre-police-etablissement-confirmation-apres` | Stock et occasions ; Livre de police · Lyon 3e · Guillotière ; Les rachats · 24 lignes |
| N5.8 | `images-module-05/N5.8-etat-du-stock-societe` | Stock et occasions ; Registre des objets |

## Boutons qui ouvrent

- « Registre des objets 15 » (C12.7) : E12.3 · Stock et occasions
- « Livre de police » (C12.7) : E12.2 · Stock et occasions
- « TVA sur marge » (C12.7)
- « Paris 11e · Oberkampf 6 lignes » (E12.2)
- « Montreuil · Croix-de-Chavaux 9 lignes » (E12.2)
- « Vincennes · Château 6 lignes » (E12.2)
- « Créteil · Soleil Pas de livre » (E12.2)
- « D’où viennent ces informations ? » (E12.2)
- « Tous 6 » (E12.2)
- « Particuliers 6 » (E12.2)
- « Professionnels 0 » (E12.2)
- « Qui fait quoi, selon la loi » (E12.2)
- « Voir l’historique » (E12.2) : N12.2 · Historique des récépissés de la déclaration préalable · PILIQI
- « Tous 46 » (E12.3)
- « En stock 18 » (E12.3)
- « Vendus 27 » (E12.3)
- « Prix à fixer 18 » (E12.3)
- « En dépôt 0 » (E12.3)
- « En atelier 0 » (E12.3)
- « PAR-046 » (E12.3) : E12.2 · Stock et occasions
- « Gestes » (E12.3)
- « Registre des objets 5 » (E12.4)
- « Dépôt-vente 3 » (E12.4)
- « Arrivés à échéance 1 » (E12.4) : E12.4 · Stock et occasions
- « Vendus, à régler 1 » (E12.4)
- « Ventes et achats » (E19.13)
- « i » (E19.13)
- « Mois par mois » (E19.13)
- « Suivi des pièces 8 » (E19.13)
- « Voir les fiches de comptage et de casse de l’exercice » (E19.13) : N19.1 · Comptages et casses · cabinet
- « État du stock à une date » (E19.8) : E19.12 · État du stock à une date · société
- « Registre des objets 37 » (F12.11)
- « Tous 37 » (F12.11)
- « En stock 15 » (F12.11)
- « Vendus 21 » (F12.11)
- « Lyon 3e · Guillotière 24 lignes » (F21b.3)
- « Voir le récépissé » (F21b.3) : N21b.3 · Récépissé de la déclaration préalable · PILIQI
- « Tous 24 » (F21b.3)
- « Particuliers 24 » (F21b.3)
- « Vendus 26 » (F21b.4)
- « En atelier 1 » (N12.3)
- « CAS-MTR-2027-000005 » (N19.1) : N19.1 · Casse validée lue par le cabinet · PILIQI
- « CMP-MTR-2027-000002 » (N19.1) : N19.1 · Casse validée lue par le cabinet · PILIQI
- « Récépissé de la déclaration préalable recepisse-declaration-69-2027-00418.pdf Joint le 08… » (N21b.3)

## Mène à

- `cabinet/banque` : « Banque »
- `cabinet/comptes` : « Comptes »
- `cabinet/conseil-et-is` : « Conseil et IS »
- `cabinet/controles` : « Contrôles »
- `cabinet/dossiers` : « Dossiers »
- `cabinet/echanges` : « Échanges »
- `cabinet/ecritures` : « Écritures »
- `cabinet/fiche` : « Fiche »
- `cabinet/mission` : « Mission »
- `cabinet/pieces` : « Pièces »
- `cabinet/synthese` : « Synthèse »
- `cabinet/ventes-et-achats` : « Fermer », « Journaux », « Suivi des pièces 8 »
- `etablissement/livre-de-police` : « 2027-150 », « Bon signé », « Fiche du rachat n° 2027-150 », « Imprimer le contrat de dépôt », « Nouveau rachat », « Présenter le livre »
- `societe/charges` : « Charges »
- `societe/parametres-fiscaux` : « Régler la globalisation dans les réglages fiscaux »
- `societe/tva` : « TVA »

## Tables

- `declarations_prealables` : déclaration préalable de la société à la préfecture, avec son récépissé, exigée avant d'ouvrir un premier livre de police ; un nouveau récépissé remplace l'ancien, qui reste dans l'historique.

## Lot

- L78, L42, L44

## Fichiers communs

- `commun/isolation`, `commun/isolation-espace-de-la-societe`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/vitesse-et-tables-de-totaux`, `commun/outillage`, `commun/demandes-repetees`, `commun/isolation-cabinets`, `commun/ecritures-comptables`, `commun/stock`, `commun/livre-de-police`, `commun/tva-sur-la-marge`, `commun/organisation`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

### Achats et stock

- [ACS115] Transfert entre établissements (décision de Claude, option recommandée) : aucun transfert de marchandises entre établissements (« Société et établissements », « aucun transfert de marchandises entre établissements ») ; les écrans du transfert se retirent de la maquette (décision de Claude, option recommandée).

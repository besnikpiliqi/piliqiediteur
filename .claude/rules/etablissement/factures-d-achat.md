---
paths:
  - "app/Domain/Achats/**/*{Achat,Fournisseur,Piece,Ecart,FicheDeSaisie,FraisDApproche,FichierEnControle}*"
  - "app/Domain/Stock/**/*{Achat,Fournisseur,Piece,Ecart,FicheDeSaisie,FraisDApproche,FichierEnControle}*"
  - "app/Filament/App/**/*{Achat,Fournisseur,Piece,Ecart,FicheDeSaisie,FraisDApproche,FichierEnControle}*"
  - "app/Policies/*{Achat,Fournisseur,Piece,Ecart,FicheDeSaisie,FraisDApproche,FichierEnControle}*"
  - "tests/**/*{Achat,Fournisseur,Piece,Ecart,FicheDeSaisie,FraisDApproche,FichierEnControle}*"
  - "database/migrations/*_create_factures_achat_table.php"
  - "database/migrations/*_create_fichiers_en_controle_table.php"
  - "database/migrations/*_create_lignes_achat_table.php"
  - "database/migrations/*_create_pieces_fournisseur_table.php"
  - "database/migrations/*_create_taux_factures_achat_table.php"
  - "database/migrations/*_create_totaux_a_payer_table.php"
  - "database/migrations/*_create_totaux_achats_jour_table.php"
  - "database/migrations/*_create_totaux_pieces_jour_table.php"
---

# Factures d’achat

Se lit avec `etablissement/factures-d-achat.ecrans`.

Factures d’achat de l’établissement (route `factures-achat`), avec ses sous-onglets (dont « Reçues ») : saisie, validation qui crée les produits suivis en stock, lot d’occasion, frais d’approche, pièces et contrôle de leurs fichiers.

## Boutons qui l’ouvrent

- « Factures d’achat » (entrée de menu) : Menus de la maquette : propriétaire, administrateur, responsable, observateur, propriétaire d’un cabinet (établissement du cabinet). Accès : selon les autorisations d’établissement cochées (« Comptes et équipe »).

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Créer | E12.6, E20.1, E4.11, E5.5, F5.17, F5.7, N19.13, N20.1, N20b.2, N5.5 | Enregistre la facture d’achat saisie en brouillon ; rien n’entre en stock. | `factures_achat`, `lignes_achat`, `taux_factures_achat`, `pieces_fournisseur`, `fichiers_en_controle`, `place_documents` | ACS22, ACS43, ACS106, PTA15, PTA16, EAF102, PLD16 |
| Retirer (fichier d’un brouillon) | E20.1, E5.5, E5.6, F5.17, F5.7, N20.1, N20b.2, N5.5 | Retire du brouillon un fichier de la pièce ou un document joint, gardé et marqué. | `pieces_fournisseur` | ACS30 |
| Remplacer | E20.1, N20.1 | Met un autre fichier à la place d’un fichier du brouillon, l’ancien gardé et marqué. | `fichiers_en_controle`, `pieces_fournisseur`, `place_documents` | ACS30 |
| Importer en brouillon d’achat | E20.8, N9.4 | Crée un brouillon de facture d’achat à partir de la facture reçue. | `factures_achat`, `lignes_achat`, `taux_factures_achat`, `transmissions_pdp` | FEL39, PTA17 |
| Noter le paiement | E5.6, N20.8, N5.10 | Confirmé avec la date et le mode, dit la facture payée, sans écriture. | `factures_achat`, `totaux_a_payer` | PTA22 |
| Joindre la facture | E5.6 | Sur un achat « Facture à recevoir », joint la facture, recopie son numéro, sa date et ses montants et corrige le coût. | `factures_achat`, `lignes_achat`, `taux_factures_achat`, `pieces_fournisseur`, `mouvements_stock`, `produits`, `totaux_stock_jour`, `totaux_achats_jour`, `totaux_a_payer`, `totaux_pieces_jour`, `place_documents`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `fichiers_en_controle` | ACS28, CPT26 |
| Envoyer la réponse | N15.5 | Enregistre la réponse à la question du comptable sur la pièce, avec ses fichiers. | `questions_pieces`, `pieces_deposees`, `fichiers_en_controle_societe`, `place_documents` | ECH26, PLD13 |
| Envoyer (fichiers joints) | N20.1 | Envoie les fichiers au contrôle, puis les joint à la pièce de l’achat ou de l’avoir, ou à ses documents joints. | `fichiers_en_controle`, `pieces_fournisseur`, `totaux_pieces_jour`, `place_documents` | ACS30, ACS31, EAF102 |
| Enregistrer la déclaration | N5.4 | Recopie la déclaration en douane d’une importation validée et corrige le coût du stock. | `factures_achat`, `lignes_achat`, `taux_factures_achat`, `fichiers_en_controle`, `pieces_fournisseur`, `mouvements_stock`, `produits`, `totaux_stock_jour`, `totaux_achats_jour`, `place_documents`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer` | ACS99, CPT26 |
| Rattacher | N5.5 | Enregistre la facture de frais saisie comme achat rattaché à celui-ci et répartit son HT dans le coût de ses lignes. | `factures_achat`, `lignes_achat`, `taux_factures_achat`, `pieces_fournisseur`, `mouvements_stock`, `produits`, `totaux_stock_jour`, `totaux_achats_jour`, `totaux_a_payer`, `totaux_pieces_jour`, `place_documents`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `fichiers_en_controle` | ACS100, ACS101, CPT26 |
| Noter la régularisation | N5.6 | Note la régularisation de la TVA étrangère : facture rectificative, remboursement ou autre motif. | `factures_achat`, `pieces_fournisseur`, `fichiers_en_controle`, `place_documents` | PTA27, PLD16 |
| Contester la facture | N9.4 | Envoie au fournisseur le statut « En litige ». | `transmissions_pdp`, `evenements_transmission_pdp` | FEL34, FEL35 |
| Importer en charge | N9.4, X9.1, X9.10, X9.2, X9.3, X9.4, X9.5, X9.6, X9.7, X9.8, X9.9 | Confirmé avec son type, crée une charge « à valider » de l’établissement, la facture reçue pour pièce. | `charges`, `lignes_de_charge`, `pieces_de_charge`, `transmissions_pdp` | FEL45 |
| Refuser la facture | N9.4, X9.7 | Envoie le statut « Refusée » avec son motif ; la facture ne se valide plus. | `transmissions_pdp`, `evenements_transmission_pdp` | FEL35, FEL42 |
| Rattacher à une facture d’achat | X9.9 | Fait de la facture reçue du transporteur un achat de frais rattaché à la facture proposée et corrige son coût. | `factures_achat`, `lignes_achat`, `taux_factures_achat`, `transmissions_pdp`, `mouvements_stock`, `produits`, `totaux_stock_jour`, `totaux_achats_jour`, `totaux_a_payer`, `totaux_pieces_jour`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer` | ACS101, CPT26 |
| Ajouter une copie lisible | E20.2, E5.6, N20.2 | Ajoute une copie lisible à la pièce d’un achat validé, l’original gardé. | `fichiers_en_controle`, `pieces_fournisseur`, `place_documents` | ACS30, ACS31 |
| Émettre l’avoir | F5.8 | Émet l’avoir sur cet achat ; sans numéro de note, il attend la note du fournisseur. | `avoirs_fournisseur`, `lignes_avoir_fournisseur`, `taux_factures_achat`, `pieces_fournisseur`, `sequences_documents`, `mouvements_stock`, `produits`, `totaux_stock_jour`, `factures_achat`, `totaux_a_payer`, `totaux_achats_jour`, `totaux_pieces_jour`, `mentions_rachat`, `place_documents`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `fichiers_en_controle`, `livres_police` | ACS48, ACS49, ACS51, ACS53, ACS60, PTA24, CPT26 |
| Je n’ai pas ce document | N15.5 | Répond à la question du comptable que le document manque. | `questions_pieces` | ECH26 |
| Envoyer 3 fichiers | N20.1 | Envoie les fichiers au contrôle, puis les joint à la pièce. | `fichiers_en_controle`, `pieces_fournisseur`, `totaux_pieces_jour`, `place_documents` | ACS30, ACS31, EAF102 |
| Envoyer 1 fichier | N20.1 | Envoie le fichier au contrôle, puis le joint à la pièce. | `fichiers_en_controle`, `pieces_fournisseur`, `totaux_pieces_jour`, `place_documents` | ACS30, ACS31, EAF102 |
| Ajouter 1 fichier | N20.1 | Ajoute la page oubliée à la pièce validée. | `fichiers_en_controle`, `pieces_fournisseur`, `totaux_pieces_jour`, `place_documents` | ACS30, ACS31, EAF102 |
| Joindre 3 fichiers | N20.1 | Joint les documents, avec leur libellé, à côté de la pièce. | `fichiers_en_controle`, `pieces_fournisseur`, `totaux_pieces_jour`, `place_documents` | ACS30, ACS31, EAF102 |
| Valider | E5.6 | Valide l’achat : ses produits entrent en stock, sa TVA et son restant à payer se comptent, et il prend son numéro. | `factures_achat`, `lignes_achat`, `taux_factures_achat`, `pieces_fournisseur`, `mouvements_stock`, `produits`, `totaux_stock_jour`, `totaux_achats_jour`, `totaux_a_payer`, `totaux_pieces_jour`, `place_documents`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `fichiers_en_controle`, `sequences_documents` | ACS22, ACS30 |
| Enregistrer (achat validé) | E5.6 | Enregistre les changements permis sur un achat validé, le stock et les totaux suivant dans la même transaction. | `factures_achat`, `lignes_achat`, `taux_factures_achat`, `pieces_fournisseur`, `mouvements_stock`, `produits`, `totaux_stock_jour`, `totaux_achats_jour`, `totaux_a_payer`, `totaux_pieces_jour`, `place_documents`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `fichiers_en_controle` | ACS22, PTA17 |
| Supprimer (brouillon) | E5.6 | Confirmé, supprime la facture d’achat encore en brouillon, ses lignes et ses fichiers. | `factures_achat`, `lignes_achat`, `taux_factures_achat`, `pieces_fournisseur`, `place_documents` | ACS30, PLD13 |
| Retirer ce paiement | N20.8 | Confirmé, retire le paiement noté par erreur tant que la banque ne l’a pas rapproché : l’achat redevient à payer. | `factures_achat`, `totaux_a_payer` | PTA22 |

### Sans effet

- Ajouter le lot
- Ajouter un document
- Rattacher des frais
- Modifier
- Créer un avoir fournisseur
- Joindre la pièce
- Télécharger
- Ajouter une page
- Retourner ce produit
- Refuser
- Contester
- Créer un fournisseur
- Reprendre une commande
- Créer le produit
- Répondre
- Saisir en grille
- Ajouter à la facture
- Descendre
- Remonter
- Reprendre la commande
- Télécharger les fichiers
- Retirer (ligne)

## Tables

- `factures_achat` : facture d'achat de marchandises de l'établissement, saisie, importée d'une facture reçue, ou née du livre de police ou d'un dépôt vendu ; sa validation entre le stock ; la facture d'un transporteur ou d'un transitaire s'y rattache à celle des marchandises.
- `fichiers_en_controle` : fichier envoyé dans un établissement, tenu hors de toute pièce, lisible par personne, jusqu'à la fin de ses contrôles, puis jusqu'à ce qu'il rejoigne sa pièce.
- `lignes_achat` : ligne d'une facture d'achat : produit suivi en stock, connu ou à créer à la validation, objet d'occasion du livre de police, lot d'occasion d'un professionnel, ou frais d'approche.
- `pieces_fournisseur` : fichier de la pièce d'une facture d'achat ou d'un avoir fournisseur, ou document joint à côté d'elle.
- `taux_factures_achat` : base et TVA de chaque taux d'une facture d'achat ou d'un avoir fournisseur, telles que les écrit la pièce.
- `totaux_a_payer` : total des achats à payer d'un établissement par jour d'échéance, tenu dans la transaction de chaque validation, avoir, affectation d'une opération de banque, paiement noté et son retrait, espèces ou reprise qui règlent le lot d'un professionnel et leur contre-passation, et recompté chaque nuit ; un achat payé n'y compte plus.
- `totaux_achats_jour` : achats validés et avoirs fournisseur émis d'un jour par fournisseur, leur TVA déductible par taux, et le prix d'achat des objets entrés sur la marge, ou retirés d'elle, par taux du bien neuf ; tenus dans la transaction qui les change et recomptés chaque nuit.
- `totaux_pieces_jour` : nombre de pièces comptables d'un jour par nature, et de celles sans leur fichier, pour l'indicateur « À vérifier » du comptable ; tenus dans la transaction qui fait la pièce ou joint son fichier, et recomptés chaque nuit.

## Lot

- L17, L40, L79

## Fichiers communs

- `commun/isolation`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/vitesse-et-tables-de-totaux`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/outillage`, `commun/organisation`, `commun/demandes-repetees`, `commun/versions-des-regles-fiscales`, `commun/stock`, `commun/tva-sur-la-marge`, `commun/calcul-des-ventes`, `commun/facture-electronique`, `commun/lecture-seule-et-fermeture`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

### Achats et stock

- Achats et stock (ACS21) :
  - [ACS23] Seules les marchandises revendues s'enregistrent en facture d'achat. Les frais de la société (loyer, énergie, honoraires, fournitures…) entrent par la page des charges (voir « Charges et TVA »), ne deviennent jamais un achat de marchandises, ne créent jamais de produit et ne touchent jamais le stock ; les matières premières attendent les factures reçues de l'étape 2 et la comptabilité de l'étape 5.
    - [ACS24] Une facture reçue de matières premières ou d'autres approvisionnements s'importe en charge (types `601` et `602`, voir « Charges et TVA »), sans produit ni stock ; leur stock de clôture est une écriture d'inventaire (voir « Comptabilité de la société : clôture, banque et trésorerie », « Travaux d'inventaire ») (décision de Claude).
  - [ACS25] Une facture d'achat ou un avoir fournisseur saisi à la main porte la pièce du fournisseur (PDF ou photo), jointe à la saisie, conservée comme un document et jamais retirée après la validation, et la date de la facture du fournisseur ; sans elle, il se valide mais reste marqué « pièce du fournisseur manquante » dans « À faire » jusqu'à ce qu'elle soit jointe. Un achat reçu par la plateforme agréée n'en exige pas (décision de Claude, option recommandée).
    - [ACS26] La facture que crée le livre de police a pour pièce le bon de rachat signé ; tant qu'il manque, son rachat paraît sous le filtre « Bon manquant » du livre, jamais dans « À faire ».
    - [ACS27] Valider une facture d'achat exige le numéro et la date de la facture du fournisseur, sauf pour celle que crée le livre de police et pour un achat « Facture à recevoir » (ci-dessous) (décision de Claude, option recommandée) : « Saisissez le numéro et la date de la facture du fournisseur : ils sont sur sa pièce. » ; une bulle « i » liste les mentions dont dépend la déduction de la TVA (nom, adresse et n° de TVA du fournisseur, SIREN de la société, date et numéro, désignation, quantité, prix HT, taux et montant de la TVA par taux) et dit « S'il en manque une, demandez une facture rectificative au fournisseur. », sans que PILIQI les vérifie (décision de Claude).
    - [ACS28] Facture à recevoir (décision de Claude, option recommandée) : un achat dont la marchandise arrive avant la facture se valide « Facture à recevoir », à sa réception, sur le numéro et la date du bon de livraison et les prix attendus : le stock entre au coût attendu, et sa TVA ne compte pas, faute de facture ; la facture arrivée, « Joindre la facture » joint sa pièce et recopie son numéro, sa date, jamais à venir, et ses montants, et le coût se corrige comme à la déclaration en douane d'une importation ; 30 jours après la réception, l'achat sans facture entre dans l'« À faire » ; la « réception » de ces règles est cette validation.
    - [ACS29] La pièce du fournisseur et le bon de rachat signé se gardent tels qu'ils sont reçus, octet pour octet, avec leur empreinte SHA-256 et l'instant de leur réception, pendant 10 ans, sans jamais changer ; une copie nettoyée (métadonnées et position GPS retirées) sert à l'affichage et au téléchargement de tous les jours ; l'original reste téléchargeable par le propriétaire et entre dans le téléchargement des documents par période ; une photo d'une facture papier se range aussi, sans aucun traitement de l'image, dans un PDF avec son empreinte et son horodatage (voir « E-mails, journal d'audit, téléchargements, fichiers reçus »).
    - [ACS30] Une pièce compte jusqu'à dix fichiers dans leur ordre, contrôlés en arrière-plan, l'achat ne se validant pas tant qu'un fichier est en contrôle (voir « E-mails, journal d'audit, téléchargements, fichiers reçus ») ; dans un brouillon, un fichier se retire ou se remplace, gardé et marqué ; après la validation, rien ne se retire, et une page oubliée ou une copie lisible s'ajoute à un achat ou à un avoir fournisseur, sans rien recalculer ; un PDF signé ou cacheté se garde tel quel, avec sa signature ; une copie d'affichage s'ajoute à l'original, jamais à sa place (LPF, art. A. 102 B-2) (décision de Claude).
    - [ACS31] Documents joints : un bon de commande, un bon de livraison, un procès-verbal de réception ou un échange avec le fournisseur se joignent à un achat ou à un avoir fournisseur, dans son établissement, à côté de sa pièce, jamais à sa place, et nulle part ailleurs (ni à une fiche de client ou de produit, ni à un document de vente) (décision de Claude, option recommandée).
      - [ACS32] Un document joint est un fichier reçu de la piste d'audit : il se garde dix ans comme la pièce, ne se retire plus après la validation, se lit et entre dans le téléchargement des documents par période avec l'achat ; un achat sans pièce reste « pièce du fournisseur manquante » même avec un bon de livraison joint ; l'achat porte aussi, facultatif, le numéro du bon de commande de la société, 35 caractères au plus (CGI, art. 289, VII ; LPF, art. L. 102 B ; C. com., art. L. 441-9) (décision de Claude).
    - [ACS33] Le même fichier (même empreinte de l'original) ne se joint pas deux fois à un document, ni à deux achats ou avoirs fournisseur du même établissement, ni à deux charges que la personne voit (de l'établissement actif dans son panneau, de sa portée dans l'espace de la société, des établissements ouverts au comptable), avec un message qui ne cite qu'une pièce qu'elle voit ; aucune comparaison avec une pièce qu'elle ne voit pas, ni entre une charge et un achat (décision de Claude, option recommandée).
  - [ACS34] Le fournisseur d'un achat est un fournisseur de la société, sauf pour la facture que crée le livre de police pour un particulier, qui n'en a pas ; un fournisseur nouveau créé à la saisie devient celui de la société (voir « Clients, produits, fournisseurs »).
  - [ACS35] Créer une facture d'achat exige aussi « Factures d'achat : voir » ; la facture que crée le livre de police n'exige que la case « Livre de police : inscrire un rachat ».
    - [ACS36] Cocher le droit de créer une facture d'achat coche aussi « Factures d'achat : voir », et l'enregistrement des autorisations refuse le premier sans le second.
  - [ACS43] Une facture d'achat et un inventaire d'ouverture n'ont qu'une ligne par produit :
    - [ACS44] choisir de nouveau un produit ajoute sa quantité à sa ligne ;
    - [ACS45] quand le fournisseur facture le même produit à deux prix (10 câbles à 4,00 € HT et 2 offerts), la ligne compte la quantité totale au prix moyen, ce que l'écran dit, et l'écart d'un centime possible avec la facture du fournisseur est accepté ;
    - [ACS46] PILIQI refuse, quel que soit l'écran, un achat ou un inventaire qui porte deux lignes du même produit (décision de Claude, option recommandée) ;
    - [ACS47] deux lignes du même produit d'une facture reçue, au même taux de TVA, se réunissent d'office en une, à la quantité totale et au prix moyen, comme deux prix d'un même produit (ci-dessus, « le même produit à deux prix »), l'écran le disant (« 2 lignes du fournisseur réunies ») ; deux lignes du même produit à deux taux passent en saisie manuelle (décision de Claude, option recommandée).
  - [ACS96] Un achat auprès d'un fournisseur établi à Monaco suit la TVA française, sans autoliquidation ; il se déclare dans l'e-reporting des achats, quel que soit le canal de la facture, sauf des biens déjà entreposés en France.
  - [ACS97] Achats hors de France (décision de Claude) :
    - [ACS98] Acquisition intracommunautaire : la facture d'un fournisseur établi dans un autre État membre de l'Union, qui livre des biens transportés vers la France et facture la société sous son n° de TVA, se saisit hors taxe, avec la date de la livraison ; PILIQI calcule la TVA française de chaque taux (total HT du taux × taux, arrondi une fois), autoliquidée, due et déductible sur la même déclaration, sans effet sur le coût du stock, exigible à la date de la facture, au plus tard le 15 du mois qui suit la livraison (CGI, art. 269, 2, d, jusqu'au 31/12/2026 ; CIBS, art. L. 214-3, 2°, dès le 01/01/2027).
    - [ACS99] Importation : l'achat porte la TVA et les droits de sa déclaration en douane, recopiés de la déclaration et gardés, jamais recalculés ; la TVA est autoliquidée, due et déductible au mois de la déclaration (CGI, art. 287 et 293 A, jusqu'au 31/12/2026, l'article du CIBS se relisant au lot qui le code ; décision de Claude, option recommandée) ; les droits entrent dans le coût du stock. L'achat se valide avant la déclaration, avec un coût provisoire, et entre dans la liste « Dédouanement à compléter » ; la saisie de la déclaration corrige le coût, sauf après un avoir fournisseur sur cet achat.
    - [ACS100] Frais d'approche : les frais de transport et de douane d'un achat de marchandises ne sont pas des frais de la société ; ils entrent dans le coût du stock, répartis entre ses lignes selon leur valeur, par cumul, au centime ; la facture d'un transporteur ou d'un transitaire rattachée à la facture des marchandises est un achat de l'établissement, dont la TVA se déduit comme celle d'un achat et dont le HT va au coût du stock, jamais saisie aussi en charge ; une facture de transport rattachée à aucun achat de marchandises est une charge.
      - [ACS101] « Rattacher à une facture d'achat », sur la facture reçue d'un transporteur ou d'un transitaire, la rattache à un achat brouillon ou validé de l'établissement ; rattachée à un achat validé, elle en corrige le coût comme la saisie d'une déclaration en douane (voir « Importation ») ; la fiche de l'achat montre « Frais d'approche rattachés » et le coût unitaire avant et après (décision de Claude, option recommandée).
    - [ACS102] Monnaie : une facture en monnaie étrangère se saisit dans sa monnaie, avec un taux de change à huit décimales et sa source, jamais libre : pour une acquisition, jusqu'au 31/12/2026, le dernier taux publié par la Banque centrale européenne au jour où la TVA devient exigible (CGI, art. 266, 1 bis), et dès le 01/01/2027, le taux public que fixe l'arrêté prévu par l'art. L. 213-77 du CIBS, relu avant le lot qui le code ; pour une importation, le taux de la déclaration en douane. Ses montants se convertissent une fois en centimes d'euro à la validation et se gardent ; une monnaie sans taux bloque la validation.
    - [ACS103] En franchise en base, au remboursement forfaitaire agricole et en activité exonérée de TVA, un achat à un fournisseur d'un autre État membre de l'Union et une importation s'enregistrent comme les autres ; la TVA d'un autre pays qu'écrit la facture, saisie comme toute TVA de facture, et celle payée à la douane, saisie avec les droits, jamais déductibles, entrent dans le coût du stock (voir « Prix et TVA des achats »), sans rien à régulariser ; la TVA que la société doit elle-même sur cet achat n'est ni calculée ni déclarée par PILIQI, et une phrase grise dit à la société de la déclarer elle-même, comme pour une charge (voir « Charges et TVA »).
  - [ACS104] Une facture d'achat porte le numéro de la séquence de l'établissement, donné à sa validation, et le numéro d'origine du fournisseur ; celle que crée le livre de police porte en numéro d'origine le n° de police (« premier à dernier » pour un lot).
    - [ACS105] Doublon (décision de Claude) : la base refuse deux factures d'achat validées du même établissement, du même fournisseur et du même numéro du fournisseur, comparé sans la casse ni les espaces de tête et de fin, hors celle que crée le livre de police : « Cette facture du fournisseur est déjà saisie dans cet établissement, sous le n° <numéro PILIQI>. » ; le numéro s'enregistre tel qu'il est saisi ; pour un achat « Facture à recevoir », le refus ne vaut qu'une fois sa facture notée (décision de Claude, option recommandée).
      - [ACS106] Une forme compacte du numéro (minuscules, sans espace, tiret, point ni barre) ne sert qu'à avertir, jamais à refuser : à l'enregistrement d'un brouillon, « Cette facture du fournisseur ressemble à une facture déjà saisie dans cet établissement, sous le n° <numéro PILIQI> : vérifiez avant de valider. »
      - [ACS107] Deux avoirs fournisseur d'une même facture d'achat suivent la même règle sur le numéro de leur note d'avoir ; un numéro vide (note d'avoir à recevoir) n'entre pas dans ce refus.
      - [ACS108] Entre deux établissements de la société, et entre une facture d'achat et une charge du même fournisseur, PILIQI ne refuse rien, puisqu'un refus révélerait un autre établissement : il signale la paire dans la carte « Achats à vérifier » de l'espace de la société (voir « Vendeurs et tableau de bord ») ; la société corrige un doublon par un avoir fournisseur ou par la correction de la charge.
  - [ACS109] Une facture d'achat fige à sa validation l'identité de son fournisseur (nom, SIRET, n° de TVA, adresse et pays) : ses PDF, récapitulatifs, téléchargements et déclarations la lisent là, jamais sur la fiche, qu'une modification ne réécrit donc jamais sur un achat validé ; un avoir fournisseur reprend celle de sa facture d'achat.
    - [ACS110] Elle fige de même le SIREN du fournisseur, quand il en a un (voir « Clients, produits, fournisseurs ») (décision de Claude).
    - [ACS111] Celle que crée le livre de police pour un particulier porte le nom du vendeur, écrit sur la pièce, sans fiche de fournisseur.
  - [ACS112] Une facture d'achat reçue automatiquement ne se modifie jamais ; un produit qui en vient garde ce que son fournisseur en dit, son prix de vente, sa TVA et son suivi du stock restant modifiables.

### Prix et TVA des achats

- [PTA14] Achats
  - [PTA15] Un achat garde les montants qu'écrit la facture du fournisseur, seule TVA facturée déductible : son PU HT s'enregistre avec au plus six décimales et s'affiche tel qu'il est enregistré, comme le coût unitaire d'un inventaire d'ouverture ; la TVA autoliquidée d'une acquisition intracommunautaire, que la facture n'écrit pas, PILIQI la calcule, et celle d'une importation se recopie de la déclaration en douane (voir « Achats et stock », « Achats hors de France »).
  - [PTA16] PILIQI propose le HT de chaque ligne (quantité × PU HT, remise déduite, arrondi une fois) et la TVA de chaque taux (total HT du taux × taux, arrondi une fois) ; la personne les remplace par ceux de la facture.
  - [PTA17] Un achat importé d'une facture électronique prend ses totaux de la facture, sans les proposer ni les laisser changer, même quand ses lignes se saisissent à la main (voir « Facture électronique (SUPER PDP) »).
  - [PTA18] PILIQI accepte ces montants sans rien demander jusqu'à 0,02 € d'écart par ligne pour le HT et 1 centime par ligne du taux pour la TVA.
  - [PTA19] Au-delà, une confirmation, inscrite au journal d'audit, marque le document « TVA à vérifier », marque visible de tous ceux qui voient les achats ; une TVA de la facture à zéro, celle d'un fournisseur en franchise en base, s'accepte sans confirmation ni marque, rien n'étant déduit (décision de Claude, option recommandée).
  - [PTA20] La TVA du taux se répartit sur ses lignes par cumul, l'écart avec le calcul de PILIQI au prorata de leur HT.
  - [PTA21] « Escompte déduit sur la facture » : un escompte que la facture du fournisseur a déjà déduit se saisit sur l'achat en un montant HT ; il se répartit entre les lignes selon leur HT, par cumul, au centime, et baisse leur coût d'entrée (voir « Achats et stock ») ; PILIQI propose la TVA de chaque taux sur le HT net de l'escompte, et la TVA retenue reste celle qu'écrit la facture. Un escompte conditionnel, accordé seulement pour un paiement rapide, ne se saisit pas sur l'achat et ne baisse pas le coût (décision de Claude).
  - [PTA22] Échéance et paiement d'un achat : une facture d'achat porte, facultative, la date d'échéance qu'écrit la facture du fournisseur ; son restant à payer part de ce que demande la facture du fournisseur (son TTC, ou son HT quand la TVA est autoliquidée), net de ses avoirs fournisseur, et baisse à chaque opération de banque qui lui est affectée (voir « Comptabilité de la société : clôture, banque et trésorerie », « Banque ») ; un avoir émis sur un achat déjà payé laisse ce restant à zéro, et PILIQI ne suit pas la somme que le fournisseur doit : il la rembourse ou la déduit d'une autre facture, que « Noter le paiement » solde ; à zéro, elle est « Payée le … » ; celle que crée le livre de police ou le dépôt-vente se paie par ce livre (prix payé au rachat, « Régler le déposant »), hors de « Noter le paiement » et des achats à payer (voir « Livre de police et objets d'occasion ») ; « Noter le paiement » (date ; virement, prélèvement, chèque ou carte, jamais espèces), par qui peut valider une facture d'achat dans l'établissement, la dit payée sans écriture ni lettrage, la sort des achats à payer, la laisse proposée à la banque et se retire tant qu'aucune opération de banque ne l'a confirmée ; ni l'un ni l'autre ne touche à la pièce ni à ses montants ; les achats à payer s'additionnent dans `totaux_a_payer` (établissement, jour d'échéance, vide sans échéance) : nombre et restant à payer, table d'établissement (`BelongsToEtablissement`, clés composées) écrite dans la transaction de la validation, de l'avoir fournisseur, de l'affectation bancaire, de « Noter le paiement », qui en sort la facture, et de son retrait, qui l'y remet avec son restant, l'affectation qui confirme un paiement noté ne la changeant pas, et comparée chaque nuit à ses documents (voir « Vitesse et tables de totaux ») (décision de Claude, option recommandée).
  - [PTA23] En franchise en base, au remboursement forfaitaire agricole et en activité exonérée de TVA, aucune TVA d'un achat n'est déductible : la TVA de chaque ligne, d'un autre pays ou payée à la douane comprise, répartie comme ci-dessus, entre dans son coût d'entrée (voir « Achats et stock ») (décision de Claude).
  - [PTA26] Une TVA autoliquidée que PILIQI ne sait pas calculer se saisit à la main, avec l'autorisation « Achats : saisir la TVA à la main », qu'ont d'office le propriétaire et les responsables de l'établissement, précochée pour personne d'autre et jamais donnée à un compte d'un cabinet ni à l'expert-comptable déclaré, avec un motif obligatoire, inscrite au journal d'audit.
  - [PTA27] Une facture d'un fournisseur d'un autre État membre de l'Union qui porte la TVA de son pays se valide : dans un régime où la TVA se déduit, cette TVA, recopiée de la facture, n'est ni déductible ni dans le coût du stock, et la facture entre dans la liste « TVA étrangère à régulariser », dont elle sort quand la régularisation est notée (facture rectificative reçue, remboursement obtenu, avec sa date, ou autre avec un motif) ; la TVA française de l'acquisition est due et déductible comme pour toute acquisition intracommunautaire.

### Lois à relire avant leur lot · [LOI52] L17 · Factures d'achat, produits et grand livre du stock

- [LOI54] **S015** · Articles du CIBS de l'acquisition intracommunautaire (L. 214-3, 2°, selon la règle) et de l'autoliquidation à l'importation (anciens art. 287 et 293 A du CGI), et L. 213-77 avec l'arrêté qu'il prévoit (JO) : exigibilité au plus tard le 15 du mois qui suit la livraison, TVA à l'importation due et déductible au mois de la déclaration, taux de change d'une acquisition dès le 01/01/2027. Règles : « Achats et stock », « Acquisition intracommunautaire : la facture », « Importation : l'achat porte » et « Monnaie : une facture en monnaie ». Aussi L35. Tant que l'arrêté n'est pas publié, le taux de change d'une acquisition se soumet à l'éditeur, avec la proposition de la relecture : le dernier taux de la Banque centrale européenne au jour de l'exigibilité (directive 2006/112/CE, art. 91, 2).
- [LOI55] **S037** · CGI, ann. II, art. 207, VI, CGI, art. 273 septies D, et BOI-TVA-DED-60-30, § 20 à 70, ou les articles du CIBS qui les reprennent : reversement de la TVA déduite des unités sorties, dispense des dons, démarque et destruction. Règle : « Achats et stock », « TVA à reverser : la TVA déduite ». Aussi L78.
- [LOI56] **S279** · Code de la consommation, L. 112-1, et arrêté du 16/11/1999 : prix à l'unité de mesure, dont l'obligation détaillée est dans l'arrêté, à citer avec L. 112-1. Règles : « Clients, produits, fournisseurs », « sa quantité nette et son unité de mesure » et « Étiquettes de prix (décision de Claude ». Aussi L78.

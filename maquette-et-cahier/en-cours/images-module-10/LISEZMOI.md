# Partie 10 : images des écrans, à faire accepter par l’éditeur

95 pages dessinées pour la partie 10 (charges de la société et de ses établissements, notes de frais, TVA de la société, CA3, report et remboursement du crédit de TVA, prorata de déduction, banque de la société) : 37 pages d’écrans nouveaux, 43 pages d’ajouts à des écrans existants, 13 pages de corrections proposées et 2 pages de contradiction, soit 380 images, plus 11 images de départ en deux tailles (22 images). Ce sont des images : aucun code n’est écrit. Rien ne remplace les règles de `.claude/rules/` ni l’étude de la partie 10 ; en cas d’écart, elles priment.

## Comment lire ce dossier

- `index.html` montre les images, en quatre groupes : « Écrans nouveaux », « Ajouts aux écrans existants », « Corrections proposées » et « Contradictions » ; les images de départ viennent après, dans leur propre section. Chaque image est dans un simple `<div class="cadre">`, sans chargement différé et sans défilement de côté.
- Chaque page HTML est autonome, du même nom que ses images, sans script ni appel extérieur ; la police Inter est intégrée et les icônes sont en SVG dans la page. Les fenêtres sont dessinées ouvertes, la page derrière elles est `inert`.
- Chaque page existe en mode clair et sombre, à 1 280 et à 390 px, en WebP sans perte au facteur 2 : `<page>-<clair|sombre>-<1280|390>.webp`. Noms des pages : `N10.n-…` (nouveau), `E10.n-…` (ajout), `F10.n-…` (correction), `C10.n-…` (contradiction).
- Chaque page porte en tête une bande « Annotation de maquette · ne se code pas » : une ligne par point, qui commence par « Nouveau · », « Ajout · » ou « Correction proposée · » puis le repère, par la décision de l’étude qui s’y applique (« D1 · » à « D4 · »), par « F10.n · », par « C10.n, proposition a : … » (contradiction) ou par « Q10.n, choix par défaut a : … » quand la page dépend d’une question ouverte (cette ligne vient en premier). **D1 à D4 de l’étude sont les entrées R90 à R93 du cahier 4** (D1 = R90 « Lignes de la CA3 que PILIQI remplit », D2 = R91 « Avoirs, contre-passations, avoirs fournisseur et retards sur la CA3 », D3 = R92 « Nature de l’autoliquidation d’une charge », D4 = R93 « Retard de dépôt ou de paiement de la CA3 »). Cette bande n’est pas un écran.
- **Dit une fois ici, pas sur chaque page** : les écrans nouveaux sont dessinés dans le style des modules 1 à 3 (`module-10.css` n’ajoute que ce qui manquait) ; les ajouts et les corrections gardent l’écran existant tel que la maquette le rend, avec son aspect, et seule la partie encadrée est nouvelle : l’ajout est entouré d’un liseré en tirets avec l’étiquette « Ajout », la correction est encadrée avec l’étiquette « Correction proposée » et la bande dit ce qui change. Aucun écran existant n’est redessiné.
- Aucun écran n’appelle le serveur pour un geste qui ne change que l’affichage ; le mot « magasin » n’apparaît nulle part : PILIQI parle d’établissements. Rien dans le panneau d’un établissement ne laisse deviner un autre établissement ni une autre société.
- **La règle installée d’abord.** Les écrans nouveaux, les ajouts et les corrections suivent les règles de `.claude/rules/` telles qu’elles sont aujourd’hui. Ce que l’étude propose contre une règle n’est dessiné que sur les pages `C10.n`, qui le disent en première ligne de leur bande. Exemples : la CA3 s’arrondit à l’euro, la taxe d’une ligne de taux étant la plus haute de la taxe enregistrée et de la base × le taux ; une ligne sans montant ne s’affiche pas ; le refus du remboursement sous le seuil n’existe que dans la CA3 préparée par le cabinet ; le message de l’article 242-0 G n’est que dans la fenêtre du choix d’un régime sans TVA (la page TVA n’en dit rien) ; la banque ne se lit que dans l’espace de la société.

## Deux sociétés fictives, un même dossier

Les pages montrent la société « Mobile Express » (SIREN 005 569 900) dans deux états, pour que chaque état ait ses chiffres propres : **avec un cabinet lié** (la CA3 est préparée par le cabinet : pages E10.1, E10.2, E10.3 « lignes de la CA3 », « régularisation », « copiée du cabinet », « immobilisations », N10.3, E10.7, F10.x) et **sans cabinet lié** (la société déclare sa TVA elle-même et note ses CA3 : N10.1, N10.2, E10.3 « sans cabinet lié », « société suspendue », « écart avec la note », N10.5, E10.4, E10.5, E10.6). Dans ce second état, septembre 2027 a un crédit de 3 906 €, dont 1 800 € demandés en remboursement (1 200 € versés, 200 € imputés, 400 € refusés en la forme et repris en ligne 22 de novembre) : la TVA à payer estimée de novembre y est 10 922,73 €, contre 11 342 € (11 342,57 € en centimes) avec le cabinet. Les chiffres viennent d’un seul jeu de calculs refait par script (`calculs10.py`, assertions sur les exemples des règles). Les écrans existants figés par une page « Correction proposée » (F10.x) et par les images de départ gardent les chiffres figés de la maquette actuelle (par exemple 11 262,57 € pour la TVA de novembre), qui diffèrent donc de ceux des pages « Ajout » : c’est la maquette actuelle, non un oubli. Deux sociétés d’autres noms (« Ferme du Val », « Domaine des Cèdres », SIREN fabriqués qui passent la clé de Luhn) servent aux pages des régimes agricoles. Exemples datés après l’ancre : 10/01/2028 (crédit de l’année, N10.2) et 15/01/2028 (prorata définitif, N10.3 ; « À faire » de janvier, E10.3).

## Images de départ

Pour chaque écran existant touché par un ajout ou une correction, `depart-<repère>-<écran>-clair-<1280|390>.webp` montre l’écran tel que la maquette actuelle le rend, sans bande, sans ajout et sans correction, en mode clair seulement. Chacun a sa page HTML du même nom. La liste des achats est coupée à huit lignes pour que l’image à 390 px reste sous la limite du WebP (la maquette en montre trente et une). « Charges de l’établissement » (002) est aussi l’écran 041 (même écran, autre établissement). Les corrections F10.x portent sur les mêmes écrans que les ajouts : leurs images de départ sont celles-là.

| Image de départ | Écran existant |
|---|---|
| `depart-E10.1-charges-de-la-societe-clair-<1280|390>.webp` | Charges de la société |
| `depart-E10.1-ajouter-une-charge-clair-<1280|390>.webp` | Ajouter une charge |
| `depart-E10.2-charges-de-l-etablissement-clair-<1280|390>.webp` | Charges de l’établissement |
| `depart-E10.2-ajouter-une-charge-clair-<1280|390>.webp` | Ajouter une charge de l’établissement |
| `depart-E10.3-tva-de-la-societe-clair-<1280|390>.webp` | TVA de la société |
| `depart-E10.3-tableau-de-bord-de-la-societe-clair-<1280|390>.webp` | Tableau de bord de la société |
| `depart-E10.3-parametres-fiscaux-clair-<1280|390>.webp` | Paramètres fiscaux de la société |
| `depart-E10.4-tresorerie-clair-<1280|390>.webp` | Trésorerie |
| `depart-E10.5-impots-et-taxes-clair-<1280|390>.webp` | Impôts et taxes |
| `depart-E10.6-achats-et-depenses-clair-<1280|390>.webp` | Achats et dépenses |
| `depart-E10.7-banque-clair-<1280|390>.webp` | Banque |

## Données fictives

Dates ancrées au 03/12/2027 (un vendredi). Établissements de Mobile Express : « Montreuil · Croix-de-Chavaux » (MTR), « Paris 11e · Oberkampf » (PAR), « Vincennes · Château » (VIN). Chaque SIREN et chaque SIRET dessiné passe la clé de Luhn (vérifié par script sur toutes les pages). Les montants sont exacts au centime, ligne par ligne (TTC = HT + TVA) ; les lignes de la CA3 sont des euros entiers refaits par script depuis les montants en centimes. Les ventes, la marge, les achats et les charges de novembre sont ceux de l’écran « TVA » de la maquette (TVA collectée 16 278,00 € plus la marge 341,37 €, TVA récupérée 2 890,00 € et 2 466,80 €), complétés des lignes de D1 (cession, cadeaux, autoliquidations). Le solde de la banque est 198 490,13 € au dernier relevé ; l’IBAN est masqué. Aucune vraie entreprise ni vraie personne.

## Les pages

### Écrans nouveaux

| Repère | Page (nom du fichier) | Ce qu’elle montre | Nature |
|---|---|---|---|
| N10.1 | `N10.1-noter-une-ca3-tva-due.html` | La fenêtre « Noter une CA3 » depuis la page TVA d’une société sans cabinet lié : la période (finie, sans CA3 déposée ni copiée), l’estimation de PILIQI à côté pour comparer, la TVA nette due de la ligne 28 (10 942 € pour novembre 2027), la date de dépôt et l’accusé de réception de la DGFiP en pièce jointe ; la double authentification confirme. | Nouveau |
| N10.1 | `N10.1-noter-une-ca3-credit.html` | Septembre 2027 est un mois de crédit : le crédit (ligne 25, 3 906 €), le remboursement demandé (ligne 26, 1 800 €) et le crédit à reporter (ligne 27, 2 106 €) se saisissent en euros entiers ; la TVA nette due reste vide. | Nouveau |
| N10.1 | `N10.1-noter-une-ca3-sous-le-seuil.html` | Une ligne 26 sous son seuil (500 € pour un mois de janvier à novembre) : la note s’enregistre, avec l’avertissement ; la demande pourra être refusée en la forme. Le refus à la préparation ne concerne que la CA3 que prépare le cabinet lié (non dessiné ici). | Nouveau |
| N10.1 | `N10.1-noter-une-ca3-refus-due-et-credit.html` | Une déclaration a soit une TVA à payer, soit un crédit : le refus se montre sous les deux champs, en alerte claire. | Nouveau |
| N10.1 | `N10.1-noter-une-ca3-refus-26-27.html` | Les lignes 26 et 27 dont la somme n’égale pas la ligne 25 : le refus dit que le remboursement demandé et le crédit à reporter font ensemble le crédit de la déclaration. | Nouveau |
| N10.1 | `N10.1-noter-une-ca3-refus-date.html` | Une date de dépôt avant la fin de la période : « Une CA3 se dépose après la fin de sa période. » | Nouveau |
| N10.1 | `N10.1-noter-une-ca3-nouvelle-note.html` | Une période déjà notée (août 2027) se choisit pour une nouvelle note, avec un motif obligatoire : la dernière note vaut, l’ancienne reste dans l’historique. | Nouveau |
| N10.2 | `N10.2-remboursement-demande.html` | La fiche s’ouvre depuis la ligne 26 de la page TVA : la période, le montant de la ligne 26 (1 800 €), la CA3 qui la porte, le formulaire n° 3519 joint, l’état « Demandé » ; « Noter la décision » quand l’administration a répondu. L’historique montre les demandes annulées, barrées. | Nouveau |
| N10.2 | `N10.2-remboursement-sous-le-seuil.html` | Une demande de 500 € sur une CA3 déjà notée garde sa ligne 26, avec l’avertissement du seuil : elle peut être refusée en la forme, et sa part refusée revient alors au crédit à reporter. | Nouveau |
| N10.2 | `N10.2-aucune-demande.html` | Sans demande, la page le dit : le crédit se reporte de lui-même d’une déclaration à l’autre. | Nouveau |
| N10.2 | `N10.2-decision-notee.html` | La décision de l’administration notée : sa date, sa pièce et ses quatre parts en centimes (versée 1 200 €, imputée sur une dette fiscale 200 €, refusée en la forme 400 €, refusée au fond 0 €) ; la part refusée en la forme revient au crédit, sur la ligne 22 de la CA3 de novembre 2027. | Nouveau |
| N10.2 | `N10.2-fenetre-noter-la-decision.html` | La fenêtre « Noter la décision » : la date, la pièce, les quatre parts en centimes dont la somme égale la demande de 1 800,00 €, et la période qui reprend la part refusée en la forme (novembre 2027, pas encore déclarée) ; la double authentification confirme. | Nouveau |
| N10.2 | `N10.2-fenetre-parts-differentes.html` | Des parts dont la somme (1 700,00 €) n’égale pas la demande (1 800,00 €) : « Les parts de la décision font ensemble le montant demandé. » | Nouveau |
| N10.2 | `N10.2-fenetre-periode-sans-la-part.html` | Une période déjà déclarée (octobre 2027) dont la ligne 27 ne comprend pas la part refusée en la forme : « Cette déclaration ne reprend pas la part refusée : choisissez la période qui la reprend. » | Nouveau |
| N10.2 | `N10.2-societe-suspendue.html` | Une société suspendue lit la fiche et ne note plus rien : ni décision, ni nouvelle note ; la bannière le dit. | Nouveau |
| N10.2 | `N10.2-janvier-credit-de-l-annee.html` | En janvier, une société dont le crédit de l’année est d’au moins 150 € le lit sur la page : elle peut en demander le remboursement sur la déclaration de décembre (ou du quatrième trimestre), déposée en janvier. Exemple daté du 10/01/2028, crédit de 2027 de 4 280 €. | Nouveau |
| N10.3 | `N10.3-prorata-en-cours.html` | Sur la page TVA d’une société mixte (une location de locaux nus exonérée), la carte « Prorata de déduction » : celui de l’année en cours (92 %, le définitif de 2026 confirmé), avec ses deux sommes en euros et son pourcentage arrondi par excès au centième (0,9175 donne 92 %). | Nouveau |
| N10.3 | `N10.3-prorata-definitif-a-confirmer.html` | Du 1er janvier au 25 avril, le prorata définitif de 2027 (93 %, de 1 258 340,00 € sur 1 367 000,00 €) attend sa confirmation ; ses régularisations, une ligne par ligne mixte (TVA déjà déduite à 92 %, TVA au prorata définitif, écart), totalisent 3,29 € à déduire en plus : ligne 21 de la CA3 (3 €). Exemple daté du 15/01/2028, où la carte ne montre que l’année finie. | Nouveau |
| N10.3 | `N10.3-prorata-regularisation-en-baisse.html` | Si le prorata définitif de 2027 était de 91 % (celui en vigueur étant de 92 %), les écarts seraient négatifs : − 3,29 € au total, à rendre en ligne 15 de la CA3 (3 €). | Nouveau |
| N10.3 | `N10.3-prorata-premiere-annee.html` | Une première année sans prévisionnel : aucune ligne mixte ne se valide avant lui ; le message et le bouton « Saisir le prévisionnel » sont sur la carte (exemple d’une société dont c’est la première année). | Nouveau |
| N10.3 | `N10.3-fenetre-previsionnel.html` | La fenêtre « Saisir le prévisionnel » : les deux sommes prévues de l’année (PILIQI propose celles des ventes de l’année en cours), le pourcentage qui en résulte (60 %) et l’effet sur une ligne mixte ; double authentification. | Nouveau |
| N10.3 | `N10.3-fenetre-corriger-avec-un-motif.html` | Corriger le prorata définitif avec un motif obligatoire : une société tenue à l’option de L. 223-15 ou aux secteurs distincts, que PILIQI ne gère pas, ou qui retire une opération exclue du calcul, corrige ici (93 % devient 94 %). | Nouveau |
| N10.3 | `N10.3-immobilisations.html` | Dans une société mixte, chaque charge cochée « Immobilisation » se liste sur la carte du prorata : sa TVA déduite et « Régularisation annuelle à faire par votre comptable jusqu’en [année] » (cinq ans, vingt pour un immeuble) ; PILIQI ne calcule pas cette régularisation. | Nouveau |
| N10.4 | `N10.4-mes-notes-de-frais.html` | À la place des charges de l’établissement (002), le vendeur à qui « Charges : déposer mes notes de frais » est cochée voit ses notes seules : date, objet, montant TTC, pièce et la puce « Déposée » ou « Renvoyée », avec le mot de qui l’a renvoyée ; ni TVA, ni validation, rien des autres. Le menu est celui de ses autorisations. | Nouveau |
| N10.4 | `N10.4-aucune-note.html` | Sans note déposée, la page dit où vont les notes : à la société, pour être remboursées et validées. | Nouveau |
| N10.4 | `N10.4-deposer-une-note.html` | Le dépôt d’une note : la photo ou le PDF de la pièce, la date, l’objet et le montant TTC ; la note naît « à valider » dans les charges de l’établissement. | Nouveau |
| N10.4 | `N10.4-piece-deja-deposee.html` | La même pièce parmi les notes de ce vendeur (même empreinte, comparée à ses seules notes pour ne rien révéler d’autre) : « Cette pièce est déjà déposée. » | Nouveau |
| N10.4 | `N10.4-remplacer-la-piece.html` | Sur une note renvoyée, « Remplacer la pièce » : la note revient « à valider » quand la pièce est remplacée. | Nouveau |
| N10.4 | `N10.4-lecture-seule.html` | Une société suspendue (ou un établissement fermé) : la liste est en lecture seule, sans dépôt ni remplacement. | Nouveau |
| N10.5 | `N10.5-banque-comptes-et-operations.html` | Sous un nouveau groupe « Finances » de l’espace de la société (jamais dans un établissement) : les comptes (banque, IBAN masqué, solde au dernier relevé et sa date, puce « Partagé avec le cabinet · lecture seule »), les relevés importés (période, format, nombre d’opérations, importé par, le) et les opérations (date, libellé, montant, puce « Importée », filtres en pastilles). Le rapprochement d’une opération avec un document est de la partie 11 : il n’est pas dessiné ici. | Nouveau |
| N10.5 | `N10.5-banque-sans-cabinet.html` | Sans cabinet lié, la banque n’a ni puce de partage ni opération « en cours au cabinet » : les comptes, les relevés et les opérations sont ceux de la société, qui importe ses relevés ; « Partager avec mon cabinet » apparaît quand un cabinet est lié et que la banque n’est pas encore partagée. | Nouveau |
| N10.5 | `N10.5-banque-aucun-releve.html` | Sans relevé, la page invite à en importer un : CAMT.053, OFX, CFONB 120 ou CSV. | Nouveau |
| N10.5 | `N10.5-importer-un-releve.html` | La fenêtre « Importer un relevé » : le compte, le fichier (CAMT.053, OFX, CFONB 120 ou CSV), les contrôles (antivirus, empreinte) et la double authentification ; réservée au propriétaire ou à l’administrateur de tous les établissements. | Nouveau |
| N10.5 | `N10.5-releve-deja-importe.html` | Le même relevé déposé deux fois : « Ce relevé est déjà importé. » | Nouveau |
| N10.5 | `N10.5-fichier-illisible.html` | Un fichier qui n’est pas un relevé lisible : « Ce fichier n’est pas un relevé lisible (CAMT.053, OFX, CFONB 120 ou CSV). » | Nouveau |
| N10.5 | `N10.5-operations-ecartees.html` | Un relevé qui en chevauche un autre : les opérations déjà présentes sont écartées par leur référence de la banque, et la page dit combien. | Nouveau |
| N10.5 | `N10.5-partager-avec-mon-cabinet.html` | Le propriétaire partage la banque en lecture seule avec son cabinet lié : le cabinet lit les relevés importés par la société, rien d’autre ; double authentification. | Nouveau |

### Ajouts aux écrans existants

| Repère | Page (nom du fichier) | Ce qu’elle montre | Nature |
|---|---|---|---|
| E10.1 | `E10.1-ajouter-une-charge-service-hors-de-france.html` | La fenêtre « Ajouter une charge » garde son aspect ; la case « Fournisseur établi hors de France » devient la liste « Autoliquidation » à quatre cas (ici « Service d’un prestataire établi hors de France » : un logiciel de 1 000,00 € HT d’un prestataire irlandais, 200,00 € de TVA, ligne A3 de la CA3, 20 € ligne 08 et ligne 20), avec « Fournisseur qui a opté pour les débits », et sur chaque ligne la case « Immobilisation ». | Ajout |
| E10.1 | `E10.1-ajouter-une-charge-bien-union.html` | Le cas « Bien expédié d’un autre pays de l’Union » (acquisition intracommunautaire) demande la date de la livraison, qui fixe le mois de TVA ; la base va en B2 et la taxe en ligne 17 de la CA3. | Ajout |
| E10.1 | `E10.1-ajouter-une-charge-article-283.html` | Le cas « Bien ou service situé en France, fournisseur non établi en France » (article 283, 1, deuxième alinéa) : la base va en B4 et la taxe sur la ligne de son taux ; le mois suit la règle des biens et des services. | Ajout |
| E10.1 | `E10.1-ajouter-une-charge-sous-traitance.html` | Le cas « Sous-traitance de travaux (la pièce porte « Autoliquidation ») » : la base va en ligne A2, la taxe sur la ligne de son taux, la TVA déductible en ligne 20. | Ajout |
| E10.1 | `E10.1-ajouter-une-charge-debits-et-immobilisation.html` | Un service dont la pièce porte « Option pour le paiement de la taxe d’après les débits » : la case « Fournisseur qui a opté pour les débits » est cochée, le mois de TVA est celui de la pièce sans « à confirmer au paiement » ; une imprimante professionnelle de 1 800,00 € HT est cochée « Immobilisation » : sa TVA déductible va en ligne 19. | Ajout |
| E10.1 | `E10.1-ajouter-une-charge-carburant.html` | Le carburant se range par ligne parmi quatre choix : gazole ou essence 80 %, GPL ou gaz naturel 50 %, carburéacteur 0 %, électricité de recharge 100 %. Ici deux lignes d’une même pièce : du gazole (21,00 € TTC, TVA de 3,50 €, 2,80 € déductibles) et une recharge électrique (30,00 € TTC, TVA de 5,00 €, 5,00 € déductibles). | Ajout |
| E10.1 | `E10.1-ajouter-une-charge-cadeau.html` | Un cadeau : le bénéficiaire se saisit, le seuil de 73 € TTC se cumule par bénéficiaire et par année. Le troisième cadeau de 30,00 € TTC à la même cliente porte son cumul à 90,00 € : sa TVA n’est pas déductible, et la TVA déjà déduite des deux premiers est collectée sur leur valeur d’achat HT (ligne A2 de la CA3). | Ajout |
| E10.1 | `E10.1-ajouter-une-charge-ligne-mixte.html` | Dans une société mixte (une location de locaux nus exonérée), une ligne qui sert aux ventes taxées et aux ventes exonérées est « Mixte » : sa TVA déductible est celle de sa nature × le prorata de la société (92 % en 2027, celui de 2026), avec une phrase grise qui le dit. Électricité de 240,00 € TTC à 20 % : TVA de 40,00 €, 36,80 € déduits. | Ajout |
| E10.1 | `E10.1-ajouter-une-charge-hotel-en-deplacement.html` | L’hôtel d’un salarié en déplacement est un logement fourni sans contrepartie : 0 % de TVA déductible. Une facture qui loge aussi un client déduit la part des tiers, au nombre des personnes portées sur la facture (ici 1 salarié et 1 client sur 2 personnes : la moitié de la TVA). | Ajout |
| E10.1 | `E10.1-charges-entete-et-tva-du-mois.html` | En tête de la page « Charges », la part non récupérable de l’année s’ajoute aux totaux (le « dont 1 pièce sans chiffres » y est déjà). Sous « La TVA du mois », un lien mène à la carte « Prorata de déduction » de la société mixte (N10.3) ; les chiffres de novembre sont ceux d’une seule estimation, la même que sur les pages TVA et Trésorerie (acquisitions et charges autoliquidées comprises). | Ajout |
| E10.1 | `E10.1-charges-tva-du-mois-remboursement-demande.html` | Septembre 2027 est un mois de crédit (3 906 €) : la colonne « dont remboursement demandé » s’ajoute au tableau du report (1 800 € demandés sur la ligne 26 de la CA3), le crédit à reporter est de 2 106 €. La phrase « Sans les remboursements… » ne figure plus (F10.5). | Ajout |
| E10.1 | `E10.1-charges-menu-reprendre-et-avoir.html` | Le menu « ⋯ » d’une charge validée : « Ajouter un avoir » (l’avoir d’un fournisseur se dépose comme une charge et se montre sous elle) et « Reprendre ce mois-ci » (une nouvelle charge à valider, avec le type, le fournisseur, l’établissement et les lignes de l’ancienne, sans pièce ni numéro) ; « Corriger » existait déjà. | Ajout |
| E10.1 | `E10.1-charges-avoir-fournisseur.html` | L’avoir d’un fournisseur (ici 60,00 € TTC sur l’électricité de Montreuil, 10,00 € de TVA) se montre sous sa charge, en moins, avec la TVA qu’il rend ; sur la CA3 il va en ligne 15, au mois de la note, jamais en moins sur la ligne 20. | Ajout |
| E10.1 | `E10.1-charges-societe-suspendue.html` | Une société suspendue ne fait plus que consulter ses charges : plus de « Ajouter une charge », ni de gestes sur les lignes ; une bannière le dit, et la page TVA dit que la société déclare sa TVA elle-même hors de PILIQI. | Ajout |
| E10.1 | `E10.1-charges-franchise-ou-forfait-agricole.html` | Au remboursement forfaitaire agricole (comme en franchise en base ou en activité exonérée), aucune charge n’a de TVA déductible : elle garde les montants de sa pièce, leur TVA restant dans son coût ; la page ne montre aucune TVA du mois, et une phrase grise le dit. | Ajout |
| E10.1 | `E10.1-charges-societe-mixte-sans-prorata.html` | Une société mixte (une location de locaux nus exonérée) qui n’a pas encore de prorata prévisionnel ne peut pas valider une ligne mixte ; la page le dit et mène à la carte « Prorata de déduction » (N10.3). | Ajout |
| E10.1 | `E10.1-ajouter-une-charge-saint-martin.html` | Hors des territoires de la TVA (ici Saint-Martin), la ligne ne propose que « Sans TVA » : la taxe qu’écrit la pièce entre dans le montant de la charge, jamais dans une TVA déductible, sans autoliquidation ; les champs d’autoliquidation et des débits ne s’y proposent pas. | Ajout |
| E10.2 | `E10.2-charges-etablissement-ligne-mixte.html` | Pour un compte qui ne voit pas la TVA de la société (ici le responsable de Montreuil), une ligne mixte montre sa TVA sans part déductible : « TVA déductible fixée par la société », et les totaux qui la comptent le disent. Le vendeur à qui « Charges : déposer mes notes de frais » est cochée voit N10.4 à la place de cette page. | Ajout |
| E10.2 | `E10.2-charges-etablissement-ferme.html` | Un établissement fermé ou cédé reste en lecture seule pour ses charges : « Les charges de cet établissement se déposent désormais dans l’espace de la société. » Les lignes n’ont plus de geste. | Ajout |
| E10.2 | `E10.2-ajouter-une-charge-etablissement.html` | Dans l’établissement, la fenêtre « Ajouter une charge » a les champs de E10.1 (autoliquidation en quatre cas, débits, nature de la ligne), sans la part déductible d’une ligne mixte, que seule la société fixe. Ici un service d’un prestataire hors de France. | Ajout |
| E10.3 | `E10.3-tva-lignes-de-la-ca3.html` | Le tableau de la CA3 de novembre 2027 (cabinet lié) porte les lignes de D1 dès qu’elles ont un montant, chacune avec ce qu’elle veut dire : A1, A2 (cession et cadeaux), A3, B2, B4, E2, 08 avec la taxe enregistrée et la base × 20 % côte à côte, 17, 16, 20, 23, TD, 28 et 32, en euros entiers (F10.1) ; une ligne sans montant ne s’affiche pas. La ligne 19 reste vide (Q10.1), la ligne 29 aussi, ce que dit une phrase grise. | Ajout |
| E10.3 | `E10.3-tva-regularisation-et-retard.html` | Un virement de 1 200,00 € TTC reçu le 28/10 et saisi le 20/11, après le dépôt de la CA3 d’octobre, ajoute 200 € de TVA due en ligne 5B de la CA3 de novembre ; l’extourne d’une charge d’octobre corrigée rend 100 € en ligne 15. Sous le tableau, le texte du cadre de correspondance de chaque montant, que le comptable relit, et le message du retard avec l’intérêt de 0,20 % par mois. | Ajout |
| E10.3 | `E10.3-tva-sans-cabinet.html` | Une société sans cabinet lié ne prépare pas la CA3 dans PILIQI : elle voit son estimation, son crédit et la chaîne du report, déclare hors de PILIQI, puis note chaque CA3 avec « Noter une CA3 » (N10.1) à la place du circuit en six étapes ; la liste des déclarations montre la date de dépôt et l’origine (notée). | Ajout |
| E10.3 | `E10.3-tva-copiee-du-cabinet.html` | À l’accusé de la DGFiP, PILIQI copie dans la société la CA3 que le cabinet lié a télétransmise pour elle : la liste des déclarations montre sa date de dépôt et son origine, « Copiée du cabinet » ; ce n’est pas un geste du cabinet, et la copie reste à la fin du lien. | Ajout |
| E10.3 | `E10.3-tva-societe-suspendue.html` | Une société suspendue lit sa page TVA et ne fait plus aucun geste : aucune CA3 ne se prépare, ne s’accepte, ne se télétransmet ni ne se note ; la page dit que la société déclare sa TVA elle-même hors de PILIQI. | Ajout |
| E10.3 | `E10.3-tva-ecart-avec-la-note.html` | La note s’enregistre, et l’écart entre la chaîne calculée et la CA3 notée s’affiche sur la page : ici la CA3 de septembre notée porte un crédit de 3 906 €, l’estimation de PILIQI en calcule 3 900 € (une charge de 6 € de TVA validée depuis). | Ajout |
| E10.3 | `E10.3-tva-ligne-19-immobilisations.html` | Selon Q10.1 a, la TVA déductible des charges cochées « Immobilisation » va en ligne 19 de la CA3 (ici l’imprimante de 360,00 €) et elle sort de la ligne 20 ; le comptable le vérifie à la validation. Sans cette décision, la ligne 19 reste vide et tout va en ligne 20. | Ajout |
| E10.3 | `E10.3-tva-remboursement-forfaitaire-agricole.html` | Au remboursement forfaitaire agricole (exploitant sous 46 000 € de recettes, sans TVA facturée), la page TVA ne montre aucune TVA : elle liste les encaissements des livraisons de biens à des assujettis de tous les établissements, base de la compensation forfaitaire que l’exploitant demande lui-même ; l’exemple est une autre société que Mobile Express. | Ajout |
| E10.3 | `E10.3-tva-simplifie-agricole.html` | Au régime simplifié agricole, la déclaration est annuelle : la page montre la déclaration de l’année (à déposer à la date de votre espace professionnel) et la TVA de chaque mois, que PILIQI estime depuis les documents ; l’exemple est une autre société que Mobile Express. | Ajout |
| E10.3 | `E10.3-a-faire-ca3-non-deposee.html` | Quand la société a saisi son jour habituel de dépôt (le 19) et qu’aucune CA3 d’octobre n’est déposée, notée ni copiée, et que l’estimation est une TVA à payer, l’« À faire » du propriétaire le dit, avec la majoration de 10 % et l’intérêt de 0,20 % par mois (CGI, art. 1727 et 1728) ; PILIQI n’en calcule aucun. Jamais sans jour saisi, ni pour une période déposée, notée ou copiée. | Ajout |
| E10.3 | `E10.3-a-faire-ca3-sans-majoration.html` | Quand l’estimation de la période est un crédit ou nulle (septembre 2027 : crédit de 3 906 €), l’« À faire » ne parle d’aucune majoration : « CA3 de septembre 2027 pas encore déposée. » Même condition d’un jour habituel de dépôt saisi. | Ajout |
| E10.3 | `E10.3-a-faire-janvier.html` | En janvier, l’« À faire » du propriétaire et du comptable dit que le crédit de TVA de l’année (au moins 150 €) peut être demandé en remboursement sur la déclaration de décembre, déposée en janvier ; une société mixte y a aussi le prorata définitif à confirmer avant le 25 avril. Exemple daté du 15/01/2028. | Ajout |
| E10.3 | `E10.3-regime-sans-tva-fenetre.html` | Au choix d’un régime sans TVA (franchise en base, remboursement forfaitaire agricole, activité exonérée), la fenêtre du choix dit, sans montant, que le crédit de TVA qui reste peut être remboursé en entier, sur demande au service des impôts (CGI, ann. II, art. 242-0 G) ; la page TVA, vide sous ces régimes, n’en dit rien. | Ajout |
| E10.4 | `E10.4-tresorerie.html` | Selon Q10.3 a, « Trésorerie » ne garde que ce que PILIQI tient : le solde de la banque au dernier relevé (N10.5), les espèces des caisses, les factures à encaisser et les fournisseurs à payer des établissements de la portée, la TVA estimée (la même estimation que la page TVA) et les échéances connues (CA3) ; plus de salaires ni de recharges, qui venaient de la comptabilité du cabinet. | Ajout |
| E10.4 | `E10.4-tresorerie-sans-releve.html` | Sans cabinet lié ni relevé importé, la tuile « Banque » n’a pas de solde et invite à importer un relevé ; le texte « Les montants viennent de la comptabilité tenue par le cabinet » ne figure plus (il ne vaut qu’avec « Tenue par mon cabinet »). | Ajout |
| E10.5 | `E10.5-impots-et-taxes.html` | Selon Q10.3 a, « Impôts et taxes » ne montre que les échéances que PILIQI tient (la CA3), que la société note (ici la CFE, avec sa pièce) ou que le cabinet lié remet ; l’estimation de l’impôt sur les sociétés quitte la page, et le quatrième acompte n’a plus qu’un seul montant. | Ajout |
| E10.5 | `E10.5-impots-et-taxes-cabinet.html` | Avec un cabinet lié, une échéance remise par lui (acompte d’impôt sur les sociétés n°4, 2 850 €) s’ajoute à la CA3 ; la société n’y voit que titre, date, montant et pièce. | Ajout |
| E10.5 | `E10.5-noter-une-echeance.html` | La société note une échéance qu’elle connaît : le titre, la date, le montant (facultatif) et la pièce ; elle s’ajoute à la liste. | Ajout |
| E10.6 | `E10.6-achats-et-depenses-charges.html` | La liste « Achats et dépenses » montre aussi les charges de la page « Charges » (des établissements de la portée et de « Toute la société » pour qui les voit), avec leur état (« À valider », « Renvoyée », « Validée par … »), l’origine « Note de frais » et les avoirs fournisseur ; chaque ligne mène à sa charge. | Ajout |
| E10.6 | `E10.6-achats-et-depenses-sans-cabinet.html` | Sans cabinet lié, la colonne « Au cabinet », qui lit la comptabilité du cabinet, laisse place à l’état de la charge (« À valider », « Renvoyée », « Validée par … »). | Ajout |
| E10.7 | `E10.7-banque-du-cabinet-plusieurs-comptes.html` | L’écran « Banque » de l’espace du cabinet, tel que la maquette le rend, avec un second compte partagé en lecture seule : chaque compte a sa ligne (nom, IBAN masqué, solde, puce du partage). L’écran est celui du cabinet : la banque de la société est N10.5 ; le rapprochement est de la partie 11. | Ajout |
| E10.7 | `E10.7-banque-du-cabinet-non-partagee.html` | Quand la société n’a pas partagé sa banque, le cabinet n’en lit rien : la page le dit, sans compte ni opération. | Ajout |
| E10.7 | `E10.7-banque-du-cabinet-aucun-releve.html` | Banque partagée, mais aucun relevé importé par la société : pas de solde ni d’opération, et la page le dit. | Ajout |

### Corrections proposées

| Repère | Page (nom du fichier) | Ce qu’elle montre | Nature |
|---|---|---|---|
| F10.1 | `F10.1-tva-lignes-de-la-ca3-en-euros.html` | Les lignes de la CA3 de novembre 2027 sont en centimes (83 096,93 €, 16 619,37 €, 5 356,80 €), alors que la liste « Déclarations de TVA 2027 » est en euros ; la notice de la CA3 est en euros entiers. | Correction proposée |
| F10.2 | `F10.2-tva-declaration-calculee-depuis-vos-pieces.html` | La page dit que la CA3 est « calculée en direct depuis la comptabilité » et que « le cabinet la prépare à partir de la comptabilité », sous une carte « Selon la comptabilité », et pose « chiffre d’affaires déclaré = chiffre d’affaires comptabilisé, à chaque période » ; la CA3 vient d’une seule fonction, qui lit les ventes, les achats et les charges de PILIQI. | Correction proposée |
| F10.3 | `F10.3-tva-estimation-unique.html` | La carte « Avec les pièces en attente » (16 309,03 €, « 12 pièces pas encore validées ») ne dit pas la même chose que la page « Charges », où l’estimation de novembre est de 11 242,73 € (avec 19,84 € de TVA de charges à valider) ; la page « Charges » est la référence (TvaDeLaPeriode, seule fonction pour tous les écrans). | Correction proposée |
| F10.3 | `F10.3-tresorerie-estimation-unique.html` | La carte « À encaisser et à payer » et l’échéance de la CA3 donnent 16 309,03 € et 16 309 € pour la TVA de novembre, et le total des sorties en reprend la somme (30 809 €) ; l’estimation de la page « Charges » est de 11 242,73 €. | Correction proposée |
| F10.4 | `F10.4-tva-ligne-26-remboursement-demande.html` | Quand la CA3 a un crédit, la ligne 27 dit « Reporté sur la déclaration suivante, ou remboursé sur demande » et la ligne 26 n’existe pas : le remboursement est promis sans écran ni seuil. Exemple : le crédit de 3 906 € de septembre 2027, dont 1 800 € demandés en remboursement. | Correction proposée |
| F10.5 | `F10.5-charges-sans-les-remboursements.html` | Sous le tableau du report, la phrase renvoie les remboursements de crédit à « l’état de TVA », alors qu’une demande se fait sur la CA3, à la ligne 26. | Correction proposée |
| F10.6 | `F10.6-banque-releves-importes.html` | La page « Banque » dit « Votre compte professionnel, synchronisé chaque jour. » et « Solde au 03/12/2027 » : aucun service ne synchronise la banque, la société en importe les relevés. L’écran est celui de l’espace du cabinet, dessiné tel qu’il est. | Correction proposée |
| F10.7 | `F10.7-banque-sous-mon-cabinet.html` | La page « Banque » est rangée sous « Mon cabinet » avec « Rapprochée par le cabinet » et « En cours au cabinet » pour toute opération : la banque est à la société, cabinet lié ou non. L’écran est celui de l’espace du cabinet, dessiné tel qu’il est. | Correction proposée |
| F10.8 | `F10.8-ajouter-une-charge-taux.html` | Les taux d’une charge sont ceux de la métropole continentale, avec 8,5 % : ni 13 % ni 0,9 % (Corse), ni 1,75 % ni 1,05 % (Guadeloupe, Martinique, La Réunion), et « 0 % » est confondu avec « sans TVA ». | Correction proposée |
| F10.9 | `F10.9-ajouter-une-charge-nature-de-la-ligne.html` | La nature d’une charge suit le type de toute la pièce : un cadeau n’est jamais déductible (« à corriger par le comptable si c’est le cas »), le carburant est à 80 % ou 100 % seulement, et le véhicule de tourisme, l’hébergement et le transport de personnes sont à 0 € sans leurs exceptions. | Correction proposée |
| F10.10 | `F10.10-tva-regles-appliquees.html` | La carte « Règles appliquées » ne dit du carburant que « Gazole et essence des véhicules de tourisme : 80 % » et range « Logement ou hôtel des dirigeants et du personnel » en non récupérable. | Correction proposée |
| F10.12 | `F10.12-impots-et-taxes-quatrieme-acompte.html` | Selon l’étude, la page « Impôts et taxes » donne au quatrième acompte d’impôt sur les sociétés un montant sur sa carte d’estimation et un autre dans les échéances. Dans la maquette telle qu’elle est dessinée, les deux montants valent 2 850 € ; l’écart de l’étude (800 € et 3 470 €) n’est pas reproduit, mais la carte d’estimation reste une seconde source du même acompte. | Correction proposée |
| F10.13 | `F10.13-ajouter-une-charge-autoliquidation.html` | L’aide dit que la TVA d’une ligne autoliquidée « est à la fois due et déductible, sans effet sur la TVA à payer » ; la règle la déduit selon sa nature, et seule sa part non déductible pèse sur la TVA à payer (un cadeau ou un véhicule de tourisme autoliquidé n’est pas déduit en entier). | Correction proposée |

### Contradictions

| Repère | Page (nom du fichier) | Ce qu’elle montre | Nature |
|---|---|---|---|
| C10.2 | `C10.2-ajouter-une-charge-saint-martin-ht-et-taxe-de-la-piece.html` | La fenêtre « Ajouter une charge » d’un établissement de Saint-Martin garde, avec son montant « sans TVA », le HT et la taxe de sa pièce (500,00 € et 20,00 €), que l’état de la TGCA reprend (achats et charges de fournisseurs établis hors de Saint-Martin, art. 263, 5, b). | Contradiction |
| C10.3 | `C10.3-tva-ca3-avoirs-en-b5-et-ligne-21.html` | La CA3 de novembre 2027 avec un avoir de 600,00 € HT (TVA 120,00 €) sur une vente du mois : les lignes A1 et 08 portent les ventes brutes (83 697 € et 17 643 €), la base de l’avoir est en B5 et sa TVA en ligne 21 ; la TVA à payer reste 11 342 €, comme avec les lignes nettes des avoirs. | Contradiction |

## Choix par défaut pour les questions ouvertes

Chaque question est dessinée avec la réponse « a » de l’étude, sans que l’éditeur ait encore tranché. Si l’éditeur choisit une autre réponse, les écrans concernés sont à refaire. Chaque page concernée le dit en première ligne de sa bande (« Q10.n, choix par défaut a : … »).

| Question | Choix dessiné (a) | Où il se voit |
|---|---|---|
| Q10.1 | Une charge peut être une immobilisation : une case « Immobilisation » sur la ligne de charge, sans calcul de régularisation ; sa TVA déductible va en ligne 19 (à vérifier par le comptable) ; dans une société mixte, chaque immobilisation se liste sur la carte du prorata avec « Régularisation annuelle à faire par votre comptable jusqu’en [année] ». | E10.1 « débits et immobilisation », E10.3 « ligne 19 », N10.3 « immobilisations » |
| Q10.2 | La société importe ses relevés (CAMT.053, OFX, CFONB 120 ou CSV) ; aucun service extérieur ne synchronise la banque ; le partage « banque en lecture seule » ouvre ces relevés au cabinet. | N10.5 (toutes ses pages), E10.4 sans relevé, E10.7, F10.6, F10.7 |
| Q10.3 | « Trésorerie » ne montre que ce que PILIQI tient et « Impôts et taxes » que les échéances notées par la société ou remises par le cabinet lié ; l’impôt sur les sociétés et la CFE passent aux missions du cabinet. | E10.4, E10.5 |
| Q10.4 | « Reprendre ce mois-ci » sur une charge : une nouvelle charge à valider, avec le type, le fournisseur, l’établissement et les lignes de l’ancienne, au mois choisi, sans pièce ni numéro ; un doublon reste refusé. | E10.1 « menu, reprendre et avoir » |

## Ce qui n’est pas dessiné, et pourquoi

- **C1, C4, C5** : pas de page. C1 ne change que la citation d’un article ; C4 et C5 ne changent aucun écran (leur règle installée est suivie). C2 (Saint-Martin) et C3 (avoirs en B5 et en ligne 21) ont leurs pages `C10.2-…` et `C10.3-…`, et la version de la règle installée de Saint-Martin est `E10.1-ajouter-une-charge-saint-martin`.
- **F10.11** : pas de page. Les deux phrases que l’étude cite (« dépôt-vente au nom du déposant » et « ventes à distance portée en ligne E3 ») ne figurent plus dans le rendu actuel de l’écran TVA ; il n’y reste que la phrase sur les recharges vendues au nom de l’opérateur, qu’aucune règle installée ne contredit. À revoir si l’éditeur veut qu’elle disparaisse.
- **F10.12** : dessinée, mais sans l’écart de l’étude. Le rendu actuel de « Impôts et taxes » montre 2 850 € pour le quatrième acompte aux deux endroits (et non 800 € et 3 470 €, comme dit l’étude) ; la page encadre la carte d’estimation qui quitte la page selon Q10.3 a, l’état corrigé est E10.5.
- **Défauts de l’espace du cabinet** : F10.6 et F10.7 portent sur l’écran « Banque » de l’espace du cabinet (route « Mon cabinet · Banque ») ; ils sont dessinés sur cet écran tel qu’il est, sans le redessiner.
- **Refus de la ligne 26 sous le seuil** (« Un remboursement demande au moins 760 € en cours d’année, ou 150 € sur la déclaration de décembre ou du quatrième trimestre. ») dans la CA3 préparée par le cabinet : écran du dossier du cabinet (parties 14, 16 et 17), non dessiné ; N10.1 et N10.2 montrent l’avertissement de la société qui note sa CA3.
- **Rapprochement d’une opération avec un document** et « Remboursements à rapprocher » : partie 11.
- **TGCA de Saint-Martin et « Ventes dans l’Union »** : ces états ne sont pas de la partie 10 ; seule la fenêtre de la charge de Saint-Martin l’est.
- **Carte du prorata d’une société qui n’est pas mixte** : elle n’existe pas, donc rien à dessiner ; N10.3 ne montre que des sociétés mixtes.

## Hypothèses à confirmer

- Les exemples datés du 15/01/2028 (prorata définitif, « À faire » de janvier) et du 10/01/2028 (crédit de l’année, N10.2) sont après l’ancre du 03/12/2027 ; leurs chiffres sont ceux de la fin de 2027.
- Les « À faire » de la société (E10.3) sont posés sur le tableau de bord actuel, dont les autres chiffres sont ceux de la maquette actuelle ; seuls les « À faire » ajoutés sont de la partie 10.
- Le seul état de rapprochement des opérations bancaires dessiné est « Importée » : « Rapprochée » est de la partie 11.
- Pour que les images à 390 px tiennent dans la limite du format WebP, la liste des charges de novembre n’est montrée qu’en 9 lignes sur 15 sur les pages d’ajout et de correction bâties sur « Charges » ; « Achats et dépenses » garde 4 lignes de l’écran existant, auxquelles s’ajoutent les lignes de l’ajout. Les pages « départ » montrent l’écran entier.
- Défaut hors de la liste de l’étude : les écrans existants (TVA, Trésorerie, Impôts et taxes, départs et pages de correction) disent encore une échéance de la CA3 au « lundi 20 décembre 2027 », un jour fixe, alors que `charges-et-tva.md` veut « vers le JJ » avec la date de l’espace professionnel ; les pages d’ajout (E10.3, E10.4, E10.5) disent « vers le 20/12/2027 », les pages de correction et de départ gardent le texte de l’écran figé.
- Les textes des écrans nouveaux et des cartes ajoutées qui ne figurent mot pour mot dans aucune règle (phrases d’aide, titres de cartes, étiquettes, messages de l’« À faire » de janvier, texte « En clair » de la Trésorerie) sont aussi de moi : la table « Textes proposés » les recense avec ceux des corrections, à relire.
- La CFE dessinée (E10.4, E10.5, 2 940 €, comptée dans les sorties connues) n’est qu’une échéance que la société note avec son avis (titre, date, montant, pièce) : PILIQI ne l’estime ni ne la calcule, ce qui reste compatible avec Q10.3 a (« l’estimation de l’impôt sur les sociétés et la CFE passent aux missions du cabinet »). Si l’éditeur veut qu’aucune CFE n’apparaisse, E10.4 et E10.5 sont à refaire sans cette ligne.
- Les images de départ gardent les défauts de contraste des écrans existants tels que la maquette les rend (31 relevés par le script) : ils ne sont pas corrigés, ce sont ces écrans-là.
- Les pages d’autres sociétés (régimes agricoles) ont des SIREN fabriqués pour l’image ; ils passent la clé de Luhn et ne désignent aucune entreprise réelle.

## Contrôles faits

- Chaque page, à 1 280 et à 390 px, clair et sombre : Inter chargée, aucun appel extérieur, aucune classe CSS sans règle, aucun défilement de côté, contraste du texte d’au moins 4,5 et des bordures d’au moins 3 dans les parties dessinées (par script, y compris avec `data-theme="dark"`).
- Tous les SIREN et SIRET des pages passent la clé de Luhn ; aucune page ne contient « magasin », de script ni d’adresse extérieure.
- Les textes copiés d’une règle le sont mot pour mot ; les textes que j’ai écrits sont recensés plus bas.
- Les images de départ et les parties figées des écrans existants montrent la maquette actuelle sans la corriger : leurs défauts de contraste y sont laissés.

## Textes proposés par Claude (nouveaux, à faire accepter)

Les textes ci-dessous ne sont pas écrits mot pour mot dans une règle ; ils sont de moi. Chacun est suivi de la première page où il figure. Sont aussi de moi, sans figurer dans ce tableau : les phrases des bandes (résumé de chaque page, lignes D1 à D4, F10.n, C10.2, C10.3, « Q10.n, choix par défaut a » et « Correction proposée »), les titres de blocs et les libellés ajoutés aux écrans nouveaux.

| Texte | Pages |
|---|---|
| Autoliquidation : la ligne se saisit HT ; sa TVA est due en entier et se déduit selon sa nature : seule sa part non déductible pèse sur la TVA à payer. | E10.1-ajouter-une-charge-article-283 et 10 autre(s) |
| Une déclaration a soit une TVA à payer, soit un crédit : pas les deux. | N10.1-noter-une-ca3-refus-due-et-credit |
| Le remboursement demandé et le crédit à reporter font ensemble le crédit de la déclaration. | N10.1-noter-une-ca3-refus-26-27 |
| Une CA3 se dépose après la fin de sa période. | N10.1-noter-une-ca3-refus-date |
| La dernière note vaut ; l’ancienne reste dans l’historique. | N10.1-noter-une-ca3-nouvelle-note |
| Les parts de la décision font ensemble le montant demandé. | N10.2-fenetre-parts-differentes |
| Cette déclaration ne reprend pas la part refusée : choisissez la période qui la reprend. | N10.2-fenetre-periode-sans-la-part |
| Aucun remboursement demandé. Le crédit se reporte de lui-même d’une déclaration à l’autre. | N10.2-aucune-demande et 1 autre(s) |
| Aucune ligne mixte ne se valide avant le prorata prévisionnel. | E10.1-charges-societe-mixte-sans-prorata et 2 autre(s) |
| Prorata définitif de 2027 à confirmer : ses régularisations se déclarent au plus tard sur la déclaration déposée avant le 25 avril. | E10.3-a-faire-janvier et 1 autre(s) |
| Vos notes de frais déposées ici vont à la société pour être remboursées et validées. | N10.4-aucune-note |
| Ce relevé est déjà importé. | N10.5-releve-deja-importe |
| Ce fichier n’est pas un relevé lisible (CAMT.053, OFX, CFONB 120 ou CSV). | N10.5-fichier-illisible |
| Votre crédit de TVA de 2027 est de 4 280 € : vous pouvez en demander le remboursement sur la déclaration de décembre (ou du quatrième trimestre), déposée en janvier. | E10.3-a-faire-janvier et 1 autre(s) |
| CA3 d’octobre 2027 pas encore déposée : un dépôt tardif entraîne une majoration de 10 % et un intérêt de 0,20 % par mois (CGI, art. 1727 et 1728). | E10.3-a-faire-ca3-non-deposee |
| CA3 de septembre 2027 pas encore déposée. | E10.3-a-faire-ca3-sans-majoration |
| À la date de votre espace professionnel | C10.3-tva-ca3-avoirs-en-b5-et-ligne-21 et 15 autre(s) |
| novembre 2027 · à déposer vers le 20 décembre 2027, à la date de votre espace professionnel | C10.3-tva-ca3-avoirs-en-b5-et-ligne-21 et 4 autre(s) |
| Code de votre application d’authentification | E10.3-regime-sans-tva-fenetre et 17 autre(s) |
| Confirmez l’enregistrement avec le code à 6 chiffres. Sans double authentification, PILIQI demande votre mot de passe. | E10.3-regime-sans-tva-fenetre et 17 autre(s) |
| Les charges de cet établissement se déposent désormais dans l’espace de la société. | E10.2-charges-etablissement-ferme |
| Cet établissement est fermé : ses charges se consultent seulement. | E10.2-charges-etablissement-ferme |
| PILIQI liste ces encaissements ; la compensation forfaitaire, vous la demandez vous-même au service des impôts. | E10.3-tva-remboursement-forfaitaire-agricole |
| En franchise, vos ventes sont à 0 % avec la mention « TVA non applicable, art. 293 B du CGI ». | E10.3-regime-sans-tva-fenetre |
| Espèces des caisses à déposer | E10.4-tresorerie et 1 autre(s) |
| 2 échéances connues | E10.4-tresorerie et 1 autre(s) |
| Sorties connues sous 45 jours | E10.4-tresorerie et 1 autre(s) |
| Les montants viennent des relevés que la société importe et des documents de ses établissements, lus dans leurs tables de totaux. | E10.4-tresorerie et 1 autre(s) |
| Aucun relevé importé | E10.4-tresorerie-sans-releve et 1 autre(s) |
| PILIQI ne montre ici que les échéances qu’il tient : celles que la société note et celles que son cabinet lié remet. | E10.5-impots-et-taxes et 2 autre(s) |
| Les échéances que PILIQI tient. | E10.5-impots-et-taxes et 2 autre(s) |
| Déclaration CA3 · calculée depuis vos ventes, vos achats et vos charges enregistrés dans PILIQI | F10.2-tva-declaration-calculee-depuis-vos-pieces |
|  Le cabinet prépare la déclaration à partir de ce que PILIQI a enregistré. | F10.2-tva-declaration-calculee-depuis-vos-pieces |
| Pièces validées | F10.2-tva-declaration-calculee-depuis-vos-pieces |
| À payer · avec 19,84 € de TVA de charges à valider | E10.3-tva-ecart-avec-la-note et 10 autre(s) |
| Reporté sur la déclaration suivante. | F10.4-tva-ligne-26-remboursement-demande |
| Seul le crédit de la ligne 27 se reporte : le remboursement demandé en ligne 26 ne se reporte pas. | F10.4-tva-ligne-26-remboursement-demande |
| Sans les remboursements de crédit de TVA demandés, que la ligne 26 de la déclaration portera. | F10.5-charges-sans-les-remboursements |
| Relevés importés jusqu’au 02/12/2027. | F10.6-banque-releves-importes |
| Solde au dernier relevé, le 02/12/2027 | E10.4-tresorerie et 2 autre(s) |
| Les taux de la liste du territoire de l’établissement, à la date de la pièce. Corse : 20 %, 13 % (produits pétroliers), 10 %, 5,5 %, 2,1 %, 0,9 % et 0 % ; Guadeloupe, Martinique et La Réunion : 8,5 %, 2,1 %, 1,75 %, 1,05 % et 0 % ; « Sans TVA » seul pour un établissement hors des territoires de la TVA. | F10.8-ajouter-une-charge-taux |
| Cadeau : la TVA se déduit tant que le cumul du bénéficiaire sur l’année ne dépasse pas 73 € TTC. Carburant : gazole ou essence 80 %, GPL ou gaz naturel 50 %, carburéacteur 0 %, électricité de recharge 100 %. | F10.9-ajouter-une-charge-nature-de-la-ligne |
| Cadeaux : TVA récupérable jusqu’à 73 € TTC par objet, par an et par bénéficiaire. Logement fourni sans contrepartie aux dirigeants ou au personnel, véhicules de tourisme et leur entretien : non récupérable. Carburant d’un véhicule de tourisme : gazole et essence 80 %, GPL et gaz naturel 50 %, carburéacteur 0 %, électricité de recharge 100 %. | F10.10-tva-regles-appliquees |
| La société n’a pas partagé sa banque avec le cabinet : elle importe ses relevés dans son espace et peut les partager en lecture seule. | E10.7-banque-du-cabinet-non-partagee |
| La société partage sa banque, mais n’a importé aucun relevé : il n’y a pas encore d’opération à lire. | E10.7-banque-du-cabinet-aucun-releve |
| Le HT et la taxe de la pièce ne servent qu’à l’état de la TGCA, jamais à la TVA du mois. | C10.2-ajouter-une-charge-saint-martin-ht-et-taxe-de-la-piece |
| Un avoir de 600,00 € HT émis sur une vente de novembre : sa base se déclare ici, sa TVA en ligne 21 ; les lignes des ventes restent brutes (C10.3). | C10.3-tva-ca3-avoirs-en-b5-et-ligne-21 |
| La TVA de l’avoir émis, 120,00 € : elle se déduit ici, sans montant négatif sur une autre ligne. | C10.3-tva-ca3-avoirs-en-b5-et-ligne-21 |

## Reprise des règles

Les textes écrits mot pour mot dans les règles :

| Règle | Texte | Page |
|---|---|---|
| charges-et-tva.md | Un remboursement demande au moins 760 € en cours d’année, ou 150 € sur la déclaration de décembre ou du quatrième trimestre. | N10.1-noter-une-ca3-sous-le-seuil et 9 autre(s) |
| tva-exigible-et-regimes.md | Régularisation d’octobre : TVA due d’un virement de 1 200,00 € TTC reçu le 28/10/2027, 200,00 €, déclaration d’octobre 2027. | E10.3-tva-regularisation-et-retard |
| tva-exigible-et-regimes.md | Un montant arrivé après le dépôt de sa période : 200,00 € de TVA due, ligne 5B, mois d’origine octobre 2027. Un intérêt de retard de 0,20 % par mois peut être dû (CGI, art. 1727). PILIQI n’en calcule aucun. | E10.3-tva-regularisation-et-retard |
| charges-et-tva.md | Le crédit de TVA qui reste peut être remboursé en entier, sur demande au service des impôts (CGI, ann. II, art. 242-0 G). | E10.3-regime-sans-tva-fenetre |


# Registre des règles

Ce registre relie chaque règle de l'éditeur au test de PILIQI qui la protège. Il a une ligne par puce, à tous les
niveaux, de chacun des fichiers de `.claude/rules/` et de `CLAUDE.md` sous « Protocole de rigueur », « Produit » et
« Décisions de l'éditeur » (chaque point numéroté du protocole y compte pour une puce de tête). La façon de le lire, de
le tenir à jour et de le contrôler est dans `0-lire-ce-cahier.md`.

Colonnes :

- **Niv.** : 1 pour une puce de tête, 2 pour sa sous-puce, et ainsi de suite.
- **Section** : le titre de la partie du fichier ; pour une sous-puce, suivi du début de sa puce de tête.
- **Extrait** : les premiers mots de la puce, recopiés par `maquette/outils/registre_cahier7.py` (huit mots au moins,
  ou toute la puce, autant qu'il en faut pour ne désigner qu'elle dans son fichier). Il ne se tape jamais à la main.
- **Cahier des tests** : le ou les fichiers de `cahier/7-tests-de-piliqi/` qui décrivent son test :
  `tests-generaux.md` pour un test commun à tout PILIQI, sinon le fichier du module de la maquette qui conçoit la règle.
- **Lots** : les lots de `cahier/5-plan-de-construction.md` qui écrivent ce test ou l'étendent.
- **Sorte** : `base` (la base de données refuse ou garantit), `action` (une action ou une route l'applique),
  `écran ou geste` (un écran ou un geste en navigateur), `calcul` (un montant rejoué au centime près),
  `concurrence` (deux demandes en même temps, groupe `concurrence`), `général` (un contrôle de tout le code ou de
  toute la base) ; ou « aucun test : <raison> » pour une règle qu'aucun code de PILIQI ne porte, avec « — » dans les
  colonnes du cahier et des lots.

Une ligne qui nomme un fichier de `cahier/7` encore à écrire (un module pas encore conçu) attend ce fichier : le module
qui l'écrit cite chacune de ses lignes dans les « Règles protégées » d'au moins une de ses entrées.

Les tests du PILIQI existant ont leur état des lieux dans `tests-existants/` (un fichier par fichier de `tests/` ; méthode
et totaux dans `tests-existants/0-index.md`) : chaque fichier de module reprend, en plus des lignes de ce registre qui le
nomment, les tests existants qui lui reviennent, cite dans `tests-existants/` la clé de l'entrée qui porte chacun, et
cette entrée cite le test en retour dans son champ « Tests existants repris » ; le contrôle C18 de
`maquette/outils/verifier.py` vérifie ce lien dans les deux sens (`0-lire-ce-cahier.md`, « Le contrôle C18 »).

## `achats-et-stock.md`

| Niv. | Section | Extrait | Cahier des tests | Lots | Sorte |
| --- | --- | --- | --- | --- | --- |
| 1 | Décisions de l'éditeur | Rachat à un particulier payé en espèces (livre | `module-12-livre-de-police.md` | L42 | action |
| 1 | Décisions de l'éditeur | Achats et stock : seul un établissement qui | `module-05-produits-achats-et-stock.md` | L17 | action |
| 2 | Décisions de l'éditeur › Achats et stock | Un produit suivi en stock y naît seulement | `module-05-produits-achats-et-stock.md` | L17 | calcul, écran ou geste |
| 2 | Décisions de l'éditeur › Achats et stock | Seules les marchandises revendues s'enregistrent en facture d'achat. | `module-05-produits-achats-et-stock.md` | L17 | action, écran ou geste |
| 2 | Décisions de l'éditeur › Achats et stock | Une facture d'achat ou un avoir fournisseur saisi | `module-05-produits-achats-et-stock.md` | L17 | action |
| 3 | Décisions de l'éditeur › Achats et stock | La facture que crée le livre de police | `module-05-produits-achats-et-stock.md` | L17 | action |
| 3 | Décisions de l'éditeur › Achats et stock | La pièce du fournisseur et le bon de | `module-05-produits-achats-et-stock.md` | L17 | action |
| 2 | Décisions de l'éditeur › Achats et stock | Le fournisseur d'un achat est un fournisseur de | `module-05-produits-achats-et-stock.md` | L17 | action |
| 2 | Décisions de l'éditeur › Achats et stock | Créer une facture d'achat exige aussi « Factures | `module-05-produits-achats-et-stock.md` | L17 | action |
| 3 | Décisions de l'éditeur › Achats et stock | Cocher le droit de créer une facture d'achat | `module-05-produits-achats-et-stock.md` | L17 | action |
| 2 | Décisions de l'éditeur › Achats et stock | Un inventaire d'ouverture se saisit et se valide | `module-05-produits-achats-et-stock.md` | L17 ; L19 | action |
| 3 | Décisions de l'éditeur › Achats et stock | Dans un établissement qui a coché « Objets | `module-05-produits-achats-et-stock.md` | L17 ; L19 | action |
| 2 | Décisions de l'éditeur › Achats et stock | Un produit se modifie ensuite dans « Produits | `module-05-produits-achats-et-stock.md` | L17 ; L18 | action |
| 2 | Décisions de l'éditeur › Achats et stock | Une facture d'achat et un inventaire d'ouverture n'ont | `module-05-produits-achats-et-stock.md` ; `module-09-facture-electronique.md` | L17 ; L19 ; L40 | action |
| 3 | Décisions de l'éditeur › Achats et stock | choisir de nouveau un produit ajoute sa quantité | `module-05-produits-achats-et-stock.md` ; `module-09-facture-electronique.md` | L17 ; L19 ; L40 | action |
| 3 | Décisions de l'éditeur › Achats et stock | quand le fournisseur facture le même produit à | `module-05-produits-achats-et-stock.md` ; `module-09-facture-electronique.md` | L17 ; L19 ; L40 | calcul, écran ou geste |
| 3 | Décisions de l'éditeur › Achats et stock | PILIQI refuse, quel que soit l'écran ou l'API, | `module-05-produits-achats-et-stock.md` ; `module-09-facture-electronique.md` | L17 ; L19 ; L40 | action, écran ou geste |
| 3 | Décisions de l'éditeur › Achats et stock | à l'étape 2, deux lignes du même produit | `module-05-produits-achats-et-stock.md` ; `module-09-facture-electronique.md` | L17 ; L19 ; L40 | action |
| 2 | Décisions de l'éditeur › Achats et stock | Un avoir fournisseur se crée à la main, | `module-05-produits-achats-et-stock.md` | L18 | action, écran ou geste |
| 3 | Décisions de l'éditeur › Achats et stock | il ne porte que des lignes d'une facture | `module-05-produits-achats-et-stock.md` | L18 | action |
| 3 | Décisions de l'éditeur › Achats et stock | il garde le n° de l'avoir du fournisseur, | `module-05-produits-achats-et-stock.md` | L18 | action, écran ou geste |
| 3 | Décisions de l'éditeur › Achats et stock | il ne modifie jamais la facture d'achat et | `module-05-produits-achats-et-stock.md` | L18 | action, écran ou geste |
| 3 | Décisions de l'éditeur › Achats et stock | sur une ligne « Lot d'occasion », il | `module-05-produits-achats-et-stock.md` | L18 | action |
| 2 | Décisions de l'éditeur › Achats et stock | Un retour au fournisseur sort au coût de | `module-05-produits-achats-et-stock.md` | L17 ; L18 | calcul |
| 2 | Décisions de l'éditeur › Achats et stock | Le grand livre du stock est en ajout | `module-05-produits-achats-et-stock.md` ; `module-06-ventes-et-caisse.md` | L17 ; L23 | base |
| 3 | Décisions de l'éditeur › Achats et stock | Seul un produit suivi en stock a des | `module-05-produits-achats-et-stock.md` ; `module-06-ventes-et-caisse.md` | L17 ; L23 | base |
| 3 | Décisions de l'éditeur › Achats et stock | Un objet racheté entre au grand livre une | `module-05-produits-achats-et-stock.md` ; `module-06-ventes-et-caisse.md` | L17 ; L23 | base |
| 3 | Décisions de l'éditeur › Achats et stock | L'avoir d'annulation et la facture d'un ticket transformé | `module-05-produits-achats-et-stock.md` ; `module-06-ventes-et-caisse.md` | L17 ; L23 | base |
| 2 | Décisions de l'éditeur › Achats et stock | La vérification d'intégrité de chaque nuit rapproche le | `module-05-produits-achats-et-stock.md` | L17 | action |
| 2 | Décisions de l'éditeur › Achats et stock | Une vente d'un produit suivi en stock au-delà | `module-06-ventes-et-caisse.md` | L24 | action |
| 3 | Décisions de l'éditeur › Achats et stock | les responsables de l'établissement le sont toujours ; | `module-06-ventes-et-caisse.md` | L24 | action |
| 3 | Décisions de l'éditeur › Achats et stock | cette personne voit un avertissement avant de valider, | `module-06-ventes-et-caisse.md` | L24 | action |
| 3 | Décisions de l'éditeur › Achats et stock | ces ventes sont journalisées, et des ventes simultanées | `module-06-ventes-et-caisse.md` | L24 | concurrence |
| 2 | Décisions de l'éditeur › Achats et stock | Un ajustement du stock à la main (casse, | `module-19-ecrans-communs.md` | L78 | base |
| 2 | Décisions de l'éditeur › Achats et stock | Un achat auprès d'un fournisseur établi à Monaco | `module-05-produits-achats-et-stock.md` | L17 | action |
| 2 | Décisions de l'éditeur › Achats et stock | Achats hors de France (décision de Claude) : | `module-05-produits-achats-et-stock.md` | L17 | action |
| 3 | Décisions de l'éditeur › Achats et stock | Acquisition intracommunautaire : la facture d'un fournisseur établi | `module-05-produits-achats-et-stock.md` ; `module-10-charges-et-tva.md` | L17 ; L35 | calcul |
| 3 | Décisions de l'éditeur › Achats et stock | Importation : l'achat porte la TVA et les | `module-05-produits-achats-et-stock.md` ; `module-10-charges-et-tva.md` | L17 ; L35 | calcul |
| 3 | Décisions de l'éditeur › Achats et stock | Frais d'approche : les frais de transport et | `module-05-produits-achats-et-stock.md` | L17 | calcul |
| 3 | Décisions de l'éditeur › Achats et stock | Monnaie : une facture en monnaie étrangère se | `module-05-produits-achats-et-stock.md` | L17 | calcul |
| 3 | Décisions de l'éditeur › Achats et stock | En franchise en base, un achat de marchandises | `module-05-produits-achats-et-stock.md` | L17 | base, calcul |
| 2 | Décisions de l'éditeur › Achats et stock | Une facture d'achat porte le numéro de la | `module-05-produits-achats-et-stock.md` | L17 | action |
| 2 | Décisions de l'éditeur › Achats et stock | Une facture d'achat fige à sa validation l'identité | `module-05-produits-achats-et-stock.md` | L17 | action |
| 3 | Décisions de l'éditeur › Achats et stock | Celle que crée le livre de police pour | `module-05-produits-achats-et-stock.md` | L17 | action |
| 2 | Décisions de l'éditeur › Achats et stock | Une facture d'achat reçue automatiquement ne se modifie | `module-05-produits-achats-et-stock.md` ; `module-09-facture-electronique.md` | L17 ; L40 | action |
| 1 | Décisions de l'éditeur | Livre de police et objets d'occasion, dans un | `module-12-livre-de-police.md` | L42 | action |
| 2 | Décisions de l'éditeur › Livre de police et objets d'occasion, … | Le livre : | `module-12-livre-de-police.md` | L42 | action |
| 3 | Décisions de l'éditeur › Livre de police et objets d'occasion, … | la déclaration préalable à la préfecture appartient à | `module-12-livre-de-police.md` | L42 | action |
| 3 | Décisions de l'éditeur › Livre de police et objets d'occasion, … | le livre, ses rachats et leurs objets appartiennent | `module-12-livre-de-police.md` | L42 | action |
| 3 | Décisions de l'éditeur › Livre de police et objets d'occasion, … | inscrire un rachat n'exige que la case « | `module-12-livre-de-police.md` | L42 | action |
| 3 | Décisions de l'éditeur › Livre de police et objets d'occasion, … | chaque inscription, mention, ouverture, clôture et saisie du | `module-12-livre-de-police.md` | L42 | action |
| 2 | Décisions de l'éditeur › Livre de police et objets d'occasion, … | Les clés : la facture, sa ligne de | `module-12-livre-de-police.md` | L42 | base |
| 3 | Décisions de l'éditeur › Livre de police et objets d'occasion, … | Le rachat d'un professionnel vise sa ligne de | `module-12-livre-de-police.md` | L42 | base |
| 2 | Décisions de l'éditeur › Livre de police et objets d'occasion, … | Le rachat : | `module-12-livre-de-police.md` | L42 | action |
| 3 | Décisions de l'éditeur › Livre de police et objets d'occasion, … | il s'inscrit le jour même, au moment où | `module-12-livre-de-police.md` | L42 | action |
| 3 | Décisions de l'éditeur › Livre de police et objets d'occasion, … | sans pièce d'identité produite, il est refusé : | `module-12-livre-de-police.md` | L42 | action |
| 3 | Décisions de l'éditeur › Livre de police et objets d'occasion, … | un rachat à un professionnel s'inscrit sur sa | `module-12-livre-de-police.md` | L42 | action |
| 3 | Décisions de l'éditeur › Livre de police et objets d'occasion, … | chaque objet reçoit un numéro d'ordre, reporté sur | `module-12-livre-de-police.md` | L42 | action |
| 3 | Décisions de l'éditeur › Livre de police et objets d'occasion, … | un IMEI compte 15 chiffres avec une clé | `module-12-livre-de-police.md` | L42 | action |
| 3 | Décisions de l'éditeur › Livre de police et objets d'occasion, … | le bon de rachat, imprimé prérempli depuis la | `module-12-livre-de-police.md` | L42 | action |
| 2 | Décisions de l'éditeur › Livre de police et objets d'occasion, … | Une ligne inscrite ne se modifie ni ne | `module-12-livre-de-police.md` | L42 | base |
| 3 | Décisions de l'éditeur › Livre de police et objets d'occasion, … | Une mention qui corrige le prix ou l'objet | `module-12-livre-de-police.md` | L42 | base |
| 2 | Décisions de l'éditeur › Livre de police et objets d'occasion, … | L'identité du vendeur (nom, prénoms, domicile, nature, numéro, | `module-12-livre-de-police.md` | L42 | base |
| 3 | Décisions de l'éditeur › Livre de police et objets d'occasion, … | La ligne reste, avec son numéro d'ordre, sa | `module-12-livre-de-police.md` | L42 | base |
| 3 | Décisions de l'éditeur › Livre de police et objets d'occasion, … | La base ne permet sur la ligne que | `module-12-livre-de-police.md` | L42 | base |
| 2 | Décisions de l'éditeur › Livre de police et objets d'occasion, … | Les espèces : un rachat ou un lot | `tests-generaux.md` ; `module-12-livre-de-police.md` | L42 | action |
| 3 | Décisions de l'éditeur › Livre de police et objets d'occasion, … | Un achat de métaux, au poids ou pour | `tests-generaux.md` ; `module-12-livre-de-police.md` | L42 | action |
| 3 | Décisions de l'éditeur › Livre de police et objets d'occasion, … | Le règlement d'un déposant suit le même plafond. | `module-12-livre-de-police.md` | L42 | action |
| 2 | Décisions de l'éditeur › Livre de police et objets d'occasion, … | La facture d'un particulier : son rachat crée | `module-12-livre-de-police.md` | L42 | action |
| 2 | Décisions de l'éditeur › Livre de police et objets d'occasion, … | Le lot d'un professionnel : | `module-12-livre-de-police.md` | L42 | action |
| 3 | Décisions de l'éditeur › Livre de police et objets d'occasion, … | sa facture d'achat, saisie et validée d'abord, porte | `module-12-livre-de-police.md` | L42 | action |
| 3 | Décisions de l'éditeur › Livre de police et objets d'occasion, … | le livre l'inscrit ensuite, en une ou plusieurs | `module-12-livre-de-police.md` | L42 | action |
| 3 | Décisions de l'éditeur › Livre de police et objets d'occasion, … | la facture montre ses objets inscrits au livre | `module-12-livre-de-police.md` | L42 | action |
| 2 | Décisions de l'éditeur › Livre de police et objets d'occasion, … | Le partage du prix d'un lot : il | `tests-generaux.md` ; `module-12-livre-de-police.md` | L42 ; L43 | calcul |
| 3 | Décisions de l'éditeur › Livre de police et objets d'occasion, … | PILIQI propose un partage au prorata des prix | `tests-generaux.md` ; `module-12-livre-de-police.md` | L42 ; L43 | calcul |
| 3 | Décisions de l'éditeur › Livre de police et objets d'occasion, … | Les parts se changent avant la validation de | `module-12-livre-de-police.md` | L42 ; L43 | calcul |
| 3 | Décisions de l'éditeur › Livre de police et objets d'occasion, … | Pour un lot facturé avec TVA, chaque inscription | `tests-generaux.md` ; `module-12-livre-de-police.md` | L42 ; L43 | calcul |
| 3 | Décisions de l'éditeur › Livre de police et objets d'occasion, … | Un lot hétérogène, dont la nature des objets | `module-12-livre-de-police.md` | L42 ; L43 | calcul |
| 2 | Décisions de l'éditeur › Livre de police et objets d'occasion, … | Le régime de revente : | `module-12-livre-de-police.md` | L43 | calcul |
| 3 | Décisions de l'éditeur › Livre de police et objets d'occasion, … | un objet acheté à un particulier, ou sur | `module-12-livre-de-police.md` | L43 | calcul |
| 3 | Décisions de l'éditeur › Livre de police et objets d'occasion, … | tout objet d'occasion revendu sur la marge passe | `module-12-livre-de-police.md` | L43 | calcul |
| 3 | Décisions de l'éditeur › Livre de police et objets d'occasion, … | le prix d'achat d'un objet, base de sa | `module-12-livre-de-police.md` | L43 | calcul |
| 3 | Décisions de l'éditeur › Livre de police et objets d'occasion, … | un objet dont le prix d'achat n'a aucune | `module-12-livre-de-police.md` | L43 | calcul |
| 2 | Décisions de l'éditeur › Livre de police et objets d'occasion, … | Le produit d'occasion : | `module-12-livre-de-police.md` | L43 | action |
| 3 | Décisions de l'éditeur › Livre de police et objets d'occasion, … | chaque objet racheté devient un produit d'occasion, lié | `module-12-livre-de-police.md` | L43 | action |
| 3 | Décisions de l'éditeur › Livre de police et objets d'occasion, … | un produit d'occasion, de l'inventaire d'ouverture compris, a | `module-12-livre-de-police.md` | L43 | action |
| 3 | Décisions de l'éditeur › Livre de police et objets d'occasion, … | le prix de vente d'un objet inscrit au | `module-12-livre-de-police.md` | L43 | action |
| 2 | Décisions de l'éditeur › Livre de police et objets d'occasion, … | Le registre des objets est une vue des | `module-12-livre-de-police.md` | L44 | action |
| 2 | Décisions de l'éditeur › Livre de police et objets d'occasion, … | Le dépôt-vente, avec la partie 7 de la | `module-12-livre-de-police.md` | L44 | action |
| 3 | Décisions de l'éditeur › Livre de police et objets d'occasion, … | un objet reçu en dépôt s'inscrit au livre | `module-12-livre-de-police.md` | L44 | action |
| 3 | Décisions de l'éditeur › Livre de police et objets d'occasion, … | l'établissement le vend en son propre nom, sur | `module-12-livre-de-police.md` | L44 | action |
| 3 | Décisions de l'éditeur › Livre de police et objets d'occasion, … | un invendu rendu au déposant sort du stock | `module-12-livre-de-police.md` | L44 | action |
| 2 | Décisions de l'éditeur › Livre de police et objets d'occasion, … | L'ordre de construction : le livre de police, | — | — | aucun test : ordre de construction des lots, sans règle propre ; chaque partie a ses lignes |

## `cabinets.md`

| Niv. | Section | Extrait | Cahier des tests | Lots | Sorte |
| --- | --- | --- | --- | --- | --- |
| 1 | Décisions de l'éditeur | Le cabinet hors des établissements de son client | `module-14-lectures-du-cabinet.md` | L49 | base |
| 2 | Décisions de l'éditeur › Le cabinet hors des établissements de … | Les huit cases, clés d'un référentiel fermé : | `module-14-lectures-du-cabinet.md` | L49 | base |
| 2 | Décisions de l'éditeur › Le cabinet hors des établissements de … | Ils ne voient ni les fiches des clients, | `module-14-lectures-du-cabinet.md` | L49 | action |
| 2 | Décisions de l'éditeur › Le cabinet hors des établissements de … | Ils voient dans leur espace tous les documents | `module-14-lectures-du-cabinet.md` | L49 | action |
| 2 | Décisions de l'éditeur › Le cabinet hors des établissements de … | Un rachat au livre de police est une | `module-12-livre-de-police.md` ; `module-14-lectures-du-cabinet.md` | L42 ; L49 | action |
| 2 | Décisions de l'éditeur › Le cabinet hors des établissements de … | Ils ne saisissent rien dans un établissement (ni | `module-14-lectures-du-cabinet.md` | L49 | base |
| 2 | Décisions de l'éditeur › Le cabinet hors des établissements de … | Ni le cabinet lié ni l'expert-comptable déclaré ne | `module-11-tableaux-de-bord.md` ; `module-14-lectures-du-cabinet.md` | L29 ; L49 ; L50 | action |
| 2 | Décisions de l'éditeur › Le cabinet hors des établissements de … | « Ventes et achats » du dossier a | `module-14-lectures-du-cabinet.md` | L49 | action |
| 3 | Décisions de l'éditeur › Le cabinet hors des établissements de … | Le ZIP du mois d'un journal passe par | `module-14-lectures-du-cabinet.md` | L49 | action |
| 3 | Décisions de l'éditeur › Le cabinet hors des établissements de … | Sur un rachat, le cabinet n'est alerté que | `module-14-lectures-du-cabinet.md` | L49 | action |
| 2 | Décisions de l'éditeur › Le cabinet hors des établissements de … | Répond à une question du cabinet, par un | `module-15-echanges-et-mon-cabinet.md` | L52 | action |
| 2 | Décisions de l'éditeur › Le cabinet hors des établissements de … | L'expert-comptable déclaré par une société suit la même | `module-14-lectures-du-cabinet.md` | L50 | action, écran ou geste |
| 2 | Décisions de l'éditeur › Le cabinet hors des établissements de … | Le client règle aussi, à part des huit | `module-14-lectures-du-cabinet.md` ; `module-15-echanges-et-mon-cabinet.md` | L49 ; L52 | action |
| 2 | Décisions de l'éditeur › Le cabinet hors des établissements de … | La production du cabinet (dossiers, exercices, écritures, rapprochements, | `module-15-echanges-et-mon-cabinet.md` ; `module-16-production-comptable-1.md` | L53 ; L70 | action |
| 2 | Décisions de l'éditeur › Le cabinet hors des établissements de … | Messagerie : un fil par sujet, rattaché au | `module-15-echanges-et-mon-cabinet.md` | L52 | action |
| 2 | Décisions de l'éditeur › Le cabinet hors des établissements de … | L'export comptable de l'étape 5 reste au propriétaire | `module-11-tableaux-de-bord.md` ; `module-14-lectures-du-cabinet.md` | L37 ; L49 | action |
| 1 | Décisions de l'éditeur | Cabinets d'expertise comptable : un cabinet est une | `module-13-cabinets.md` | L46 | action, écran ou geste |
| 2 | Décisions de l'éditeur › Cabinets d'expertise comptable | Un cabinet s'inscrit et se valide comme toute | `module-13-cabinets.md` | L46 | action |
| 2 | Décisions de l'éditeur › Cabinets d'expertise comptable | Son code d'activité au répertoire Sirene doit être | `module-13-cabinets.md` | L46 | action |
| 2 | Décisions de l'éditeur › Cabinets d'expertise comptable | Son inscription au tableau de l'Ordre des experts-comptables | `module-13-cabinets.md` | L46 | action |
| 2 | Décisions de l'éditeur › Cabinets d'expertise comptable | Établissement et honoraires (décision du 08/12/2026) : comme | `module-13-cabinets.md` | L46 | calcul |
| 3 | Décisions de l'éditeur › Cabinets d'expertise comptable | Y vendent son propriétaire, là où il coche | `module-13-cabinets.md` | L46 | action |
| 3 | Décisions de l'éditeur › Cabinets d'expertise comptable | La fiche client de son établissement se crée | `module-13-cabinets.md` | L46 | action |
| 3 | Décisions de l'éditeur › Cabinets d'expertise comptable | La facture d'honoraires arrive chez le client comme | `module-13-cabinets.md` | L46 | action |
| 2 | Décisions de l'éditeur › Cabinets d'expertise comptable | Après l'inscription, le propriétaire du cabinet arrive dans | `module-13-cabinets.md` | L46 | action |
| 2 | Décisions de l'éditeur › Cabinets d'expertise comptable | Un cabinet validé crée et travaille ses dossiers | `module-13-cabinets.md` | L46 | action |
| 2 | Décisions de l'éditeur › Cabinets d'expertise comptable | Tant qu'il est suspendu, aucun client n'accepte son | `module-13-cabinets.md` | L46 | action |
| 2 | Décisions de l'éditeur › Cabinets d'expertise comptable | Une correction de son SIREN par la procédure | `module-13-cabinets.md` | L46 | action |
| 2 | Décisions de l'éditeur › Cabinets d'expertise comptable | Sa révocation, ou sa radiation de l'Ordre constatée | `module-13-cabinets.md` | L46 | action |
| 2 | Décisions de l'éditeur › Cabinets d'expertise comptable | Un compte d'un cabinet appartient au cabinet, seule | `module-13-cabinets.md` | L46 | action |
| 2 | Décisions de l'éditeur › Cabinets d'expertise comptable | Un expert-comptable accède à un client par le | `module-13-cabinets.md` | L46 | action |
| 2 | Décisions de l'éditeur › Cabinets d'expertise comptable | Un cabinet ne lit d'une société inscrite que | `module-13-cabinets.md` | L46 | action |
| 2 | Décisions de l'éditeur › Cabinets d'expertise comptable | L'espace du cabinet est un panneau à lui, | `module-13-cabinets.md` | L46 | action |
| 2 | Décisions de l'éditeur › Cabinets d'expertise comptable | Un client est une société PILIQI de type | `module-13-cabinets.md` | L46 ; L48 | action |
| 2 | Décisions de l'éditeur › Cabinets d'expertise comptable | Du côté du cabinet, seul son propriétaire voit | `module-13-cabinets.md` | L46 ; L48 | action |
| 2 | Décisions de l'éditeur › Cabinets d'expertise comptable | Il invite depuis le dossier du client, uniquement | `module-13-cabinets.md` | L48 | action |
| 2 | Décisions de l'éditeur › Cabinets d'expertise comptable | Une invitation ou une demande sans réponse expire | `module-13-cabinets.md` | L46 ; L48 | action |
| 2 | Décisions de l'éditeur › Cabinets d'expertise comptable | (a) Entreprise pas encore inscrite : PILIQI contrôle | `module-13-cabinets.md` | L46 ; L48 | action |
| 3 | Décisions de l'éditeur › Cabinets d'expertise comptable | La société invitée est de type « Entreprise | `module-13-cabinets.md` | L46 ; L48 | action |
| 3 | Décisions de l'éditeur › Cabinets d'expertise comptable | L'adresse de l'invitation devient son adresse de connexion. | `module-13-cabinets.md` | L46 ; L48 | action |
| 3 | Décisions de l'éditeur › Cabinets d'expertise comptable | En acceptant, la personne devient propriétaire de la | `module-13-cabinets.md` | L46 ; L48 | action |
| 3 | Décisions de l'éditeur › Cabinets d'expertise comptable | Les données légales de la société (dénomination, forme | `module-13-cabinets.md` | L46 ; L48 | calcul |
| 2 | Décisions de l'éditeur › Cabinets d'expertise comptable | (b) Société déjà inscrite : quand le SIREN | `module-13-cabinets.md` | L46 ; L48 | action, écran ou geste |
| 2 | Décisions de l'éditeur › Cabinets d'expertise comptable | Le propriétaire d'une société inscrite peut aussi désigner | `module-13-cabinets.md` | L46 ; L48 | action |
| 2 | Décisions de l'éditeur › Cabinets d'expertise comptable | Un rattachement ne valide jamais une société qui | `module-13-cabinets.md` | L46 ; L48 | action |
| 2 | Décisions de l'éditeur › Cabinets d'expertise comptable | Le lien et les demandes d'une société non | `module-13-cabinets.md` | L46 ; L48 | action |
| 2 | Décisions de l'éditeur › Cabinets d'expertise comptable | Le téléchargement des documents par période ne lui | `module-11-tableaux-de-bord.md` ; `module-14-lectures-du-cabinet.md` | L28 ; L49 | action |
| 2 | Décisions de l'éditeur › Cabinets d'expertise comptable | Du côté du client, seul son propriétaire désigne, | `module-13-cabinets.md` | L46 ; L48 | action |
| 2 | Décisions de l'éditeur › Cabinets d'expertise comptable | Le propriétaire du client coche et décoche à | `module-14-lectures-du-cabinet.md` | L49 | base, action |
| 2 | Décisions de l'éditeur › Cabinets d'expertise comptable | La base n'accepte pour un cabinet ou pour | `module-14-lectures-du-cabinet.md` | L49 | base, action |
| 2 | Décisions de l'éditeur › Cabinets d'expertise comptable | Le propriétaire du client choisit aussi les établissements | `module-14-lectures-du-cabinet.md` | L49 | base, action |
| 2 | Décisions de l'éditeur › Cabinets d'expertise comptable | Pour un cabinet comme pour l'expert-comptable déclaré, « | `module-14-lectures-du-cabinet.md` | L49 | base, action |
| 2 | Décisions de l'éditeur › Cabinets d'expertise comptable | Ces autorisations valent pour tout le cabinet ; | `module-14-lectures-du-cabinet.md` | L49 | base, action |
| 2 | Décisions de l'éditeur › Cabinets d'expertise comptable | Chaque action d'un compte du cabinet ou d'un | `module-13-cabinets.md` | L46 ; L51 | action |
| 2 | Décisions de l'éditeur › Cabinets d'expertise comptable | Le propriétaire du client ou celui du cabinet | `module-13-cabinets.md` | L46 ; L48 | action |
| 2 | Décisions de l'éditeur › Cabinets d'expertise comptable | Une société dont l'expert-comptable n'a pas encore d'espace | `module-13-cabinets.md` ; `module-14-lectures-du-cabinet.md` | L46 ; L50 | action |
| 2 | Décisions de l'éditeur › Cabinets d'expertise comptable | Seul le propriétaire de la société déclare, en | `module-13-cabinets.md` ; `module-14-lectures-du-cabinet.md` | L46 ; L50 | base |
| 2 | Décisions de l'éditeur › Cabinets d'expertise comptable | Le SIREN déclaré doit exister, être actif au | `module-13-cabinets.md` ; `module-14-lectures-du-cabinet.md` | L46 ; L50 | action |
| 2 | Décisions de l'éditeur › Cabinets d'expertise comptable | Le SIREN d'un cabinet déjà vérifié dans PILIQI | `module-13-cabinets.md` ; `module-14-lectures-du-cabinet.md` | L46 ; L50 | action |
| 2 | Décisions de l'éditeur › Cabinets d'expertise comptable | Déclarer remplace, après une confirmation qui le nomme, | `module-13-cabinets.md` ; `module-14-lectures-du-cabinet.md` | L46 ; L50 | action |
| 2 | Décisions de l'éditeur › Cabinets d'expertise comptable | Pour chaque personne, le propriétaire crée, par son | `module-13-cabinets.md` ; `module-14-lectures-du-cabinet.md` | L46 ; L50 | action |
| 2 | Décisions de l'éditeur › Cabinets d'expertise comptable | Ce compte n'a jamais son identifiant pour mot | `module-13-cabinets.md` ; `module-14-lectures-du-cabinet.md` | L46 ; L50 | action |
| 2 | Décisions de l'éditeur › Cabinets d'expertise comptable | PILIQI envoie à cette adresse un lien valable | `module-13-cabinets.md` ; `module-14-lectures-du-cabinet.md` | L46 ; L50 | action |
| 2 | Décisions de l'éditeur › Cabinets d'expertise comptable | Tant que la déclaration attend son cabinet, le | `module-13-cabinets.md` ; `module-14-lectures-du-cabinet.md` | L46 ; L50 | action |
| 2 | Décisions de l'éditeur › Cabinets d'expertise comptable | La déclaration naît avec sa première personne et | `module-13-cabinets.md` ; `module-14-lectures-du-cabinet.md` | L46 ; L50 | action |
| 2 | Décisions de l'éditeur › Cabinets d'expertise comptable | Le jour où un cabinet de ce SIREN | `module-13-cabinets.md` ; `module-14-lectures-du-cabinet.md` | L46 ; L50 | action |
| 2 | Décisions de l'éditeur › Cabinets d'expertise comptable | L'expert-comptable entre désormais par l'espace de son cabinet, | `module-13-cabinets.md` ; `module-14-lectures-du-cabinet.md` | L46 ; L50 | action |
| 2 | Décisions de l'éditeur › Cabinets d'expertise comptable | Le propriétaire de la société qui désigne ce | `module-13-cabinets.md` ; `module-14-lectures-du-cabinet.md` | L48 ; L50 | action |
| 2 | Décisions de l'éditeur › Cabinets d'expertise comptable | À ce rattachement, le dossier du client dans | `module-13-cabinets.md` ; `module-14-lectures-du-cabinet.md` ; `module-16-production-comptable-1.md` | L50 ; L53 | action |
| 2 | Décisions de l'éditeur › Cabinets d'expertise comptable | Jusque-là, le cabinet n'apprend rien des sociétés qui | `module-13-cabinets.md` ; `module-14-lectures-du-cabinet.md` | L46 ; L50 | action |
| 2 | Décisions de l'éditeur › Cabinets d'expertise comptable | La déclaration prend fin aussi, ses comptes retirés, | `module-13-cabinets.md` ; `module-14-lectures-du-cabinet.md` | L46 ; L50 | action |
| 2 | Décisions de l'éditeur › Cabinets d'expertise comptable | Au plus 50 invitations et demandes de lien | `module-13-cabinets.md` | L48 | action |
| 2 | Décisions de l'éditeur › Cabinets d'expertise comptable | L'abonnement d'un cabinet, qui compte ses établissements comme | `module-19-ecrans-communs.md` | L83 | action |
| 1 | Décisions de l'éditeur | Équipe du cabinet (décision du 07/12/2026) : un | `module-13-cabinets.md` | L47 | action |
| 2 | Décisions de l'éditeur › Équipe du cabinet (décision du 07/12/2026) | Le propriétaire seul crée, suspend, réactive, retire et | `module-13-cabinets.md` | L47 | action |
| 2 | Décisions de l'éditeur › Équipe du cabinet (décision du 07/12/2026) | La double authentification est obligatoire pour tout compte | `module-02-inscription-et-connexion.md` ; `module-13-cabinets.md` | L07 ; L47 | action |
| 2 | Décisions de l'éditeur › Équipe du cabinet (décision du 07/12/2026) | Qualité d'un membre du cabinet ou du propriétaire | `module-13-cabinets.md` | L47 | action |
| 3 | Décisions de l'éditeur › Équipe du cabinet (décision du 07/12/2026) | Le propriétaire la déclare avec le n° d'inscription | `module-13-cabinets.md` | L47 | action |
| 3 | Décisions de l'éditeur › Équipe du cabinet (décision du 07/12/2026) | Le n° d'inscription est unique dans le cabinet, | `module-13-cabinets.md` | L47 | base |
| 3 | Décisions de l'éditeur › Équipe du cabinet (décision du 07/12/2026) | La radiation ou la suspension constatée par l'annuaire | `module-13-cabinets.md` | L47 | action |
| 3 | Décisions de l'éditeur › Équipe du cabinet (décision du 07/12/2026) | Une qualité déclarée et non vérifiée ne sort | `module-13-cabinets.md` | L47 | action |
| 2 | Décisions de l'éditeur › Équipe du cabinet (décision du 07/12/2026) | Responsable du dispositif anti-blanchiment, seul rôle donné au | `module-13-cabinets.md` ; `module-17-production-comptable-2.md` | L47 ; L69 | action |
| 2 | Décisions de l'éditeur › Équipe du cabinet (décision du 07/12/2026) | Rôles d'un dossier : signataire, chef de mission, | `module-13-cabinets.md` ; `module-16-production-comptable-1.md` | L47 ; L53 | action |
| 2 | Décisions de l'éditeur › Équipe du cabinet (décision du 07/12/2026) | Signataire : un seul par dossier, responsable de | `module-13-cabinets.md` ; `module-16-production-comptable-1.md` | L47 ; L53 | action |
| 3 | Décisions de l'éditeur › Équipe du cabinet (décision du 07/12/2026) | Il signe seul pour le cabinet la lettre | `module-13-cabinets.md` ; `module-16-production-comptable-1.md` | L47 ; L53 | action |
| 3 | Décisions de l'éditeur › Équipe du cabinet (décision du 07/12/2026) | Il fait seul la clôture définitive de l'exercice | `module-13-cabinets.md` ; `module-16-production-comptable-1.md` | L47 ; L53 | action |
| 3 | Décisions de l'éditeur › Équipe du cabinet (décision du 07/12/2026) | Il tient la vigilance anti-blanchiment du dossier : | `module-13-cabinets.md` ; `module-16-production-comptable-1.md` | L47 ; L53 | action |
| 3 | Décisions de l'éditeur › Équipe du cabinet (décision du 07/12/2026) | Chaque télétransmission et chaque dépôt de DSN du | `module-13-cabinets.md` ; `module-16-production-comptable-1.md` | L47 ; L53 | action |
| 2 | Décisions de l'éditeur › Équipe du cabinet (décision du 07/12/2026) | Sans signataire valable, un dossier n'accepte que la | `module-13-cabinets.md` ; `module-16-production-comptable-1.md` | L47 ; L53 | action |
| 2 | Décisions de l'éditeur › Équipe du cabinet (décision du 07/12/2026) | Les autres rôles d'un dossier : | `module-13-cabinets.md` ; `module-16-production-comptable-1.md` | L47 ; L53 | action |
| 3 | Décisions de l'éditeur › Équipe du cabinet (décision du 07/12/2026) | chef de mission (un au plus) : supervise, | `module-13-cabinets.md` ; `module-16-production-comptable-1.md` | L47 ; L53 | action |
| 3 | Décisions de l'éditeur › Équipe du cabinet (décision du 07/12/2026) | collaborateur comptable : traite les pièces (les marque | `module-13-cabinets.md` ; `module-16-production-comptable-1.md` | L47 ; L53 | action |
| 3 | Décisions de l'éditeur › Équipe du cabinet (décision du 07/12/2026) | assistant : collecte et trie les pièces, saisit | `module-13-cabinets.md` ; `module-16-production-comptable-1.md` | L47 ; L53 | action |
| 3 | Décisions de l'éditeur › Équipe du cabinet (décision du 07/12/2026) | consultation : lit le dossier, pièces et charges | `module-13-cabinets.md` ; `module-16-production-comptable-1.md` | L47 ; L53 | action |
| 3 | Décisions de l'éditeur › Équipe du cabinet (décision du 07/12/2026) | gestionnaire de paie : la paie, la DSN | `module-13-cabinets.md` ; `module-16-production-comptable-1.md` | L47 ; L53 | action |
| 2 | Décisions de l'éditeur › Équipe du cabinet (décision du 07/12/2026) | Le téléchargement des documents par période que le | `module-11-tableaux-de-bord.md` ; `module-14-lectures-du-cabinet.md` | L28 ; L49 | action |
| 2 | Décisions de l'éditeur › Équipe du cabinet (décision du 07/12/2026) | Un membre du cabinet ne voit que les | `module-13-cabinets.md` ; `module-16-production-comptable-1.md` | L47 ; L53 | base |
| 2 | Décisions de l'éditeur › Équipe du cabinet (décision du 07/12/2026) | La vigilance anti-blanchiment d'un dossier ne se lit | `module-13-cabinets.md` ; `module-17-production-comptable-2.md` | L47 ; L69 | action |
| 2 | Décisions de l'éditeur › Équipe du cabinet (décision du 07/12/2026) | Le propriétaire règle seul les méthodes du cabinet | `module-17-production-comptable-2.md` | L69 | action |
| 2 | Décisions de l'éditeur › Équipe du cabinet (décision du 07/12/2026) | Chaque geste sur un rôle ou une qualité | `module-13-cabinets.md` | L51 | action |
| 2 | Décisions de l'éditeur › Équipe du cabinet (décision du 07/12/2026) | Un avis, jamais un refus, prévient le propriétaire | `module-13-cabinets.md` | L47 | action |
| 2 | Décisions de l'éditeur › Équipe du cabinet (décision du 07/12/2026) | Un membre du cabinet suspendu garde ses rôles, | `module-13-cabinets.md` | L47 | action |
| 2 | Décisions de l'éditeur › Équipe du cabinet (décision du 07/12/2026) | La propriété d'un cabinet se transmet comme celle | `module-01-socle.md` ; `module-13-cabinets.md` | L12 ; L47 | action |
| 1 | Décisions de l'éditeur | Dossiers du cabinet : un cabinet tient ses | `module-13-cabinets.md` ; `module-16-production-comptable-1.md` | L48 ; L53 | action |
| 2 | Décisions de l'éditeur › Dossiers du cabinet | Créer un dossier ne lit jamais les sociétés | `module-13-cabinets.md` ; `module-16-production-comptable-1.md` | L48 ; L53 | action |
| 2 | Décisions de l'éditeur › Dossiers du cabinet | Un dossier est non lié, en invitation, lié | `module-13-cabinets.md` ; `module-16-production-comptable-1.md` | L48 ; L53 | action |
| 2 | Décisions de l'éditeur › Dossiers du cabinet | À la fin d'un lien, le dossier et | `module-13-cabinets.md` ; `module-16-production-comptable-1.md` | L48 ; L53 | action |
| 2 | Décisions de l'éditeur › Dossiers du cabinet | Le cabinet est responsable du traitement des données | `module-17-production-comptable-2.md` ; `module-19-ecrans-communs.md` | L69 ; L80 | action |

## `caisse-et-clotures.md`

| Niv. | Section | Extrait | Cahier des tests | Lots | Sorte |
| --- | --- | --- | --- | --- | --- |
| 1 | Décisions de l'éditeur | Caisse et clôtures : une seule caisse par | `module-06-ventes-et-caisse.md` | L24 | action |
| 2 | Décisions de l'éditeur › Caisse et clôtures | Tout établissement, cabinet d'expertise comptable compris, a la | `module-06-ventes-et-caisse.md` ; `module-13-cabinets.md` | L24 ; L46 | action |
| 2 | Décisions de l'éditeur › Caisse et clôtures | Le propriétaire qui a coché « Je vends | `module-01-socle.md` ; `module-06-ventes-et-caisse.md` | L04 ; L24 | base |
| 2 | Décisions de l'éditeur › Caisse et clôtures | Les titres-restaurant et les chèques-vacances sont des modes | `module-06-ventes-et-caisse.md` | L22 ; L24 | action |
| 2 | Décisions de l'éditeur › Caisse et clôtures | Calendrier : | `module-01-socle.md` ; `module-06-ventes-et-caisse.md` | L02 ; L21 ; L26 | calcul |
| 3 | Décisions de l'éditeur › Caisse et clôtures | Le calendrier d'un établissement est celui de son | `module-01-socle.md` ; `module-06-ventes-et-caisse.md` | L02 ; L21 ; L26 | calcul |
| 2 | Décisions de l'éditeur › Caisse et clôtures | Clôture du jour : | `module-06-ventes-et-caisse.md` | L21 ; L24 | action |
| 3 | Décisions de l'éditeur › Caisse et clôtures | L'établissement clôture sa journée par un bouton, selon | `module-06-ventes-et-caisse.md` | L21 ; L24 | action, écran ou geste |
| 3 | Décisions de l'éditeur › Caisse et clôtures | Le propriétaire, un responsable ou une personne autorisée | `module-06-ventes-et-caisse.md` | L21 ; L24 | action |
| 3 | Décisions de l'éditeur › Caisse et clôtures | Le bouton « Fermer ma caisse » reste | `module-06-ventes-et-caisse.md` | L21 ; L24 | action, écran ou geste |
| 3 | Décisions de l'éditeur › Caisse et clôtures | Le relevé d'une caisse personnelle compte à part | `module-06-ventes-et-caisse.md` | L21 ; L24 | action |
| 3 | Décisions de l'éditeur › Caisse et clôtures | Il compte de même à part les dépôts | `module-06-ventes-et-caisse.md` | L21 ; L24 | action |
| 3 | Décisions de l'éditeur › Caisse et clôtures | Un paiement en ligne et sa contre-passation, enregistrés | `module-06-ventes-et-caisse.md` | L21 ; L82 | action |
| 3 | Décisions de l'éditeur › Caisse et clôtures | La fenêtre de confirmation prévient qu'ensuite plus aucune | `module-06-ventes-et-caisse.md` | L21 ; L24 | action, écran ou geste |
| 3 | Décisions de l'éditeur › Caisse et clôtures | Sans clôture manuelle, la clôture automatique le fait, | `module-06-ventes-et-caisse.md` | L21 ; L24 | action |
| 3 | Décisions de l'éditeur › Caisse et clôtures | Un ticket Z est produit chaque jour du | `module-06-ventes-et-caisse.md` | L21 ; L24 | action |
| 2 | Décisions de l'éditeur › Caisse et clôtures | Contenu d'une clôture : | `module-06-ventes-et-caisse.md` ; `module-08-activites-des-etablissements.md` | L21 ; L22 ; L31 ; L33 | action |
| 3 | Décisions de l'éditeur › Caisse et clôtures | Toutes les ventes et leurs règlements entrent dans | `module-06-ventes-et-caisse.md` ; `module-08-activites-des-etablissements.md` | L21 ; L22 ; L31 ; L33 | calcul |
| 3 | Décisions de l'éditeur › Caisse et clôtures | Chaque clôture du jour garde, calculés une seule | `tests-generaux.md` ; `module-06-ventes-et-caisse.md` ; `module-08-activites-des-etablissements.md` | L21 ; L22 ; L31 ; L33 | calcul |
| 4 | Décisions de l'éditeur › Caisse et clôtures | ses ventes aux particuliers et leurs avoirs, chacun | `module-06-ventes-et-caisse.md` ; `module-08-activites-des-etablissements.md` | L21 ; L22 ; L31 ; L33 | calcul |
| 4 | Décisions de l'éditeur › Caisse et clôtures | les lignes sur la marge de ses ventes | `module-06-ventes-et-caisse.md` ; `module-08-activites-des-etablissements.md` | L21 ; L22 ; L31 ; L33 | calcul |
| 4 | Décisions de l'éditeur › Caisse et clôtures | les acomptes reçus, avec leur TVA par taux, | `module-06-ventes-et-caisse.md` ; `module-08-activites-des-etablissements.md` | L21 ; L22 ; L31 ; L33 | calcul |
| 4 | Décisions de l'éditeur › Caisse et clôtures | les factures aux professionnels et leurs avoirs, à | `module-06-ventes-et-caisse.md` ; `module-08-activites-des-etablissements.md` | L21 ; L22 ; L31 ; L33 | action |
| 4 | Décisions de l'éditeur › Caisse et clôtures | à part, hors des montants par taux et | `module-06-ventes-et-caisse.md` ; `module-08-activites-des-etablissements.md` | L21 ; L22 ; L31 ; L33 | calcul |
| 4 | Décisions de l'éditeur › Caisse et clôtures | les encaissements par mode de paiement, contre-passations déduites, | `module-06-ventes-et-caisse.md` ; `module-08-activites-des-etablissements.md` | L21 ; L22 ; L31 ; L33 | action |
| 4 | Décisions de l'éditeur › Caisse et clôtures | le crédit d'avoir utilisé et les remboursements de | `module-06-ventes-et-caisse.md` ; `module-08-activites-des-etablissements.md` | L21 ; L22 ; L31 ; L33 | action |
| 4 | Décisions de l'éditeur › Caisse et clôtures | les grands totaux perpétuels de l'établissement (voir ci-dessous) | `module-06-ventes-et-caisse.md` ; `module-08-activites-des-etablissements.md` | L21 ; L22 ; L31 ; L33 | calcul |
| 3 | Décisions de l'éditeur › Caisse et clôtures | Ventes et encaissements diffèrent quand un client garde | `module-06-ventes-et-caisse.md` ; `module-08-activites-des-etablissements.md` | L21 ; L22 ; L31 ; L33 | action |
| 3 | Décisions de l'éditeur › Caisse et clôtures | L'avoir d'annulation et la facture d'un ticket transformé | `module-06-ventes-et-caisse.md` | L21 ; L23 | action |
| 2 | Décisions de l'éditeur › Caisse et clôtures | Clôtures du mois et de l'exercice : | `module-06-ventes-et-caisse.md` | L26 | calcul |
| 3 | Décisions de l'éditeur › Caisse et clôtures | Chaque mois et chaque exercice de l'établissement ont | `module-06-ventes-et-caisse.md` | L26 | calcul |
| 3 | Décisions de l'éditeur › Caisse et clôtures | Elle additionne les montants de leurs clôtures du | `tests-generaux.md` ; `module-06-ventes-et-caisse.md` | L26 | calcul |
| 2 | Décisions de l'éditeur › Caisse et clôtures | Grands totaux perpétuels de l'établissement, en centimes, depuis | `module-06-ventes-et-caisse.md` | L21 ; L26 | calcul |
| 3 | Décisions de l'éditeur › Caisse et clôtures | ventes TTC, avoirs en moins ; ventes en | `module-06-ventes-et-caisse.md` | L21 ; L26 | calcul |
| 3 | Décisions de l'éditeur › Caisse et clôtures | TTC et TVA par taux (à Saint-Martin, par | `module-06-ventes-et-caisse.md` | L21 ; L26 | calcul |
| 3 | Décisions de l'éditeur › Caisse et clôtures | acomptes ; débours ; taxe de séjour ; | `module-06-ventes-et-caisse.md` | L21 ; L26 | calcul |
| 3 | Décisions de l'éditeur › Caisse et clôtures | dépôts de garantie reçus, rendus et gardés ; | `module-06-ventes-et-caisse.md` | L21 ; L26 | calcul |
| 3 | Décisions de l'éditeur › Caisse et clôtures | encaissements par mode, contre-passations déduites ; | `module-06-ventes-et-caisse.md` | L21 ; L26 | calcul |
| 3 | Décisions de l'éditeur › Caisse et clôtures | crédits d'avoir utilisés ; remboursements de détaxe. | `module-06-ventes-et-caisse.md` | L21 ; L26 | calcul |
| 2 | Décisions de l'éditeur › Caisse et clôtures | Ticket Z : | `module-06-ventes-et-caisse.md` | L20 ; L21 ; L26 | action |
| 3 | Décisions de l'éditeur › Caisse et clôtures | Un ticket Z s'écrit en une seule fois, | `module-06-ventes-et-caisse.md` | L21 | action |
| 3 | Décisions de l'éditeur › Caisse et clôtures | Tout son contenu, séquences comprises, est signé au | `module-06-ventes-et-caisse.md` | L20 ; L21 | action |
| 3 | Décisions de l'éditeur › Caisse et clôtures | Un ticket Z qui n'a pas été produit | `module-06-ventes-et-caisse.md` | L21 ; L26 | action |
| 2 | Décisions de l'éditeur › Caisse et clôtures | Fiche d'une clôture : | `module-06-ventes-et-caisse.md` ; `module-09-facture-electronique.md` | L21 ; L41 | action |
| 3 | Décisions de l'éditeur › Caisse et clôtures | Elle ouvre chaque ticket et chaque avoir qu'elle | `module-06-ventes-et-caisse.md` ; `module-09-facture-electronique.md` | L21 ; L41 | calcul |
| 3 | Décisions de l'éditeur › Caisse et clôtures | Elle montre aussi, en français, l'aperçu de ce | `module-06-ventes-et-caisse.md` ; `module-09-facture-electronique.md` | L21 ; L41 | base, calcul, écran ou geste |
| 2 | Décisions de l'éditeur › Caisse et clôtures | Menus : | `module-06-ventes-et-caisse.md` | L24 | écran ou geste |
| 3 | Décisions de l'éditeur › Caisse et clôtures | Le menu des relevés de caisse s'appelle « | `module-06-ventes-et-caisse.md` | L24 | écran ou geste |
| 3 | Décisions de l'éditeur › Caisse et clôtures | Dans l'espace d'administration, la page « Les caisses | `module-06-ventes-et-caisse.md` ; `module-11-tableaux-de-bord.md` | L24 ; L36 | action |
| 2 | Décisions de l'éditeur › Caisse et clôtures | Journal des événements : | `module-06-ventes-et-caisse.md` | L20 | action |
| 3 | Décisions de l'éditeur › Caisse et clôtures | S'inscrivent : l'abandon d'une vente, chaque ligne retirée, | `module-06-ventes-et-caisse.md` | L20 | calcul |
| 3 | Décisions de l'éditeur › Caisse et clôtures | Les simples gestes d'écran (recherches, ajouts de lignes, | `module-06-ventes-et-caisse.md` | L20 | action, écran ou geste |
| 2 | Décisions de l'éditeur › Caisse et clôtures | Exercice : | `module-06-ventes-et-caisse.md` | L21 ; L26 | action |
| 3 | Décisions de l'éditeur › Caisse et clôtures | Le mois de fin d'exercice, réglage de la | `module-06-ventes-et-caisse.md` | L21 ; L26 | action |
| 3 | Décisions de l'éditeur › Caisse et clôtures | La date de fin d'exercice est un même | `module-06-ventes-et-caisse.md` | L21 ; L26 | action |
| 3 | Décisions de l'éditeur › Caisse et clôtures | Seul un changement légal de la date de | `module-06-ventes-et-caisse.md` | L21 ; L26 | action |
| 3 | Décisions de l'éditeur › Caisse et clôtures | La procédure n'accepte qu'un exercice raccourci, terminé le | `module-06-ventes-et-caisse.md` | L21 ; L26 | action |
| 3 | Décisions de l'éditeur › Caisse et clôtures | Une clôture d'exercice dont la date est déjà | `module-06-ventes-et-caisse.md` | L21 ; L26 | action |
| 2 | Décisions de l'éditeur › Caisse et clôtures | Documents : | `module-06-ventes-et-caisse.md` | L21 | action |
| 3 | Décisions de l'éditeur › Caisse et clôtures | Le PDF reproduit le document tel qu'émis ; | `module-06-ventes-et-caisse.md` | L21 | action |
| 3 | Décisions de l'éditeur › Caisse et clôtures | À Saint-Martin, l'original d'une facture est sa première | `module-06-ventes-et-caisse.md` | L21 | action |
| 2 | Décisions de l'éditeur › Caisse et clôtures | Fermeture, réouverture, résiliation : | `module-06-ventes-et-caisse.md` | L26 | action |
| 3 | Décisions de l'éditeur › Caisse et clôtures | À la fermeture d'un établissement, ses journées en | `module-06-ventes-et-caisse.md` | L26 | calcul |
| 3 | Décisions de l'éditeur › Caisse et clôtures | À la fermeture définitive d'un établissement (cessation, cession) | `module-06-ventes-et-caisse.md` | L26 | action |
| 3 | Décisions de l'éditeur › Caisse et clôtures | À la résiliation de la société : clôtures | `module-06-ventes-et-caisse.md` | L26 | action |
| 2 | Décisions de l'éditeur › Caisse et clôtures | Conservation et effacements : | `tests-generaux.md` ; `module-19-ecrans-communs.md` | L80 | base, général |
| 3 | Décisions de l'éditeur › Caisse et clôtures | Les documents, registres, journaux des événements et le | `tests-generaux.md` ; `module-19-ecrans-communs.md` | L80 | base, général |
| 3 | Décisions de l'éditeur › Caisse et clôtures | Seules s'effacent, à leur échéance : | `tests-generaux.md` ; `module-19-ecrans-communs.md` | L80 | base, général |
| 4 | Décisions de l'éditeur › Caisse et clôtures | les traces techniques (adresse IP et navigateur, après | `module-01-socle.md` ; `module-19-ecrans-communs.md` | L05 ; L80 | action |
| 4 | Décisions de l'éditeur › Caisse et clôtures | les copies de pièces de la vérification (dès | `module-02-inscription-et-connexion.md` ; `module-19-ecrans-communs.md` | L09 ; L80 | action |
| 4 | Décisions de l'éditeur › Caisse et clôtures | les jetons des demandes répétées (après 30 jours) | `module-01-socle.md` | L08 | action |
| 4 | Décisions de l'éditeur › Caisse et clôtures | les téléchargements des documents par période et leur | `module-11-tableaux-de-bord.md` | L28 | action |
| 4 | Décisions de l'éditeur › Caisse et clôtures | les demandes d'inscription non confirmées ; | `module-02-inscription-et-connexion.md` | L09 | action |
| 4 | Décisions de l'éditeur › Caisse et clôtures | les invitations d'un cabinet, acceptées ou non, 48 | `module-13-cabinets.md` | L48 | action |
| 4 | Décisions de l'éditeur › Caisse et clôtures | les entrées d'audit de gestion des accès (après | `module-01-socle.md` ; `module-02-inscription-et-connexion.md` ; `module-19-ecrans-communs.md` | L05 ; L09 ; L80 | action |
| 4 | Décisions de l'éditeur › Caisse et clôtures | les vérifications d'une société, ses codes de courrier | `module-01-socle.md` ; `module-02-inscription-et-connexion.md` ; `module-19-ecrans-communs.md` | L05 ; L09 ; L80 | action |
| 4 | Décisions de l'éditeur › Caisse et clôtures | l'identité du vendeur d'une ligne du livre de | `module-12-livre-de-police.md` ; `module-19-ecrans-communs.md` | L42 ; L80 | action |
| 4 | Décisions de l'éditeur › Caisse et clôtures | un ticket Z qui n'a pas été produit | `module-06-ventes-et-caisse.md` ; `module-19-ecrans-communs.md` | L21 ; L80 | action |
| 4 | Décisions de l'éditeur › Caisse et clôtures | après la livraison de l'export complet d'une société | `module-15-echanges-et-mon-cabinet.md` ; `module-19-ecrans-communs.md` | L70 ; L80 | action |
| 2 | Décisions de l'éditeur › Caisse et clôtures | Mode d'entraînement de la caisse : aucun. La | `tests-generaux.md` | L01 | général |
| 2 | Décisions de l'éditeur › Caisse et clôtures | Attestation : | `module-06-ventes-et-caisse.md` | L26 | action |
| 3 | Décisions de l'éditeur › Caisse et clôtures | Une attestation de l'éditeur par établissement, même pour | `module-06-ventes-et-caisse.md` | L26 | action |
| 3 | Décisions de l'éditeur › Caisse et clôtures | C'est une attestation individuelle, conforme au modèle de | `module-06-ventes-et-caisse.md` | L26 | action |
| 3 | Décisions de l'éditeur › Caisse et clôtures | L'attestation et les aides citent, pour l'obligation de | `module-06-ventes-et-caisse.md` | L26 | action |
| 3 | Décisions de l'éditeur › Caisse et clôtures | Le volet 2 de chacune est signé par | `module-06-ventes-et-caisse.md` | L26 | action |

## `catalogue.md`

| Niv. | Section | Extrait | Cahier des tests | Lots | Sorte |
| --- | --- | --- | --- | --- | --- |
| 1 | Décisions de l'éditeur | Clients, produits, fournisseurs : un client professionnel établi | `module-04-catalogue.md` | L13 | action |
| 2 | Décisions de l'éditeur › Clients, produits, fournisseurs | Le mode de paiement préféré d'un client est | `module-04-catalogue.md` | L13 | action |
| 2 | Décisions de l'éditeur › Clients, produits, fournisseurs | Dans un établissement de Saint-Martin, la fiche d'un | `module-04-catalogue.md` ; `module-08-activites-des-etablissements.md` | L13 ; L31 | action |
| 2 | Décisions de l'éditeur › Clients, produits, fournisseurs | Une fiche ne se supprime pas : elle | `module-04-catalogue.md` | L13 | action |
| 3 | Décisions de l'éditeur › Clients, produits, fournisseurs | Un service ne s'archive pas : « Proposé | `module-04-catalogue.md` | L13 | action |
| 3 | Décisions de l'éditeur › Clients, produits, fournisseurs | Un produit d'occasion vendu ne s'archive pas : | `module-04-catalogue.md` | L13 | action |
| 2 | Décisions de l'éditeur › Clients, produits, fournisseurs | Article fabriqué ou préparé par l'entreprise (pain, plat, | `module-04-catalogue.md` ; `module-06-ventes-et-caisse.md` | L15 ; L16 | action |
| 3 | Décisions de l'éditeur › Clients, produits, fournisseurs | tout établissement en crée au catalogue, à côté | `module-04-catalogue.md` ; `module-06-ventes-et-caisse.md` | L15 ; L16 | action |
| 3 | Décisions de l'éditeur › Clients, produits, fournisseurs | il se vend à son prix TTC et | `module-04-catalogue.md` ; `module-06-ventes-et-caisse.md` | L15 ; L16 | action |
| 3 | Décisions de l'éditeur › Clients, produits, fournisseurs | sa vente est une livraison de biens, sauf, | `module-04-catalogue.md` ; `module-06-ventes-et-caisse.md` | L15 ; L16 | action |
| 3 | Décisions de l'éditeur › Clients, produits, fournisseurs | il n'a jamais de stock : la base | `module-04-catalogue.md` ; `module-05-produits-achats-et-stock.md` | L15 ; L17 | base |
| 3 | Décisions de l'éditeur › Clients, produits, fournisseurs | sa référence suit la règle des références des | `module-04-catalogue.md` | L15 | action |
| 2 | Décisions de l'éditeur › Clients, produits, fournisseurs | Dans un établissement qui a coché « Restauration | `module-08-activites-des-etablissements.md` | L30 | action |
| 2 | Décisions de l'éditeur › Clients, produits, fournisseurs | Dans un établissement qui a coché « Chantiers | `module-08-activites-des-etablissements.md` | L32 | action |
| 2 | Décisions de l'éditeur › Clients, produits, fournisseurs | PILIQI ne vend ni carte cadeau ni bon | `module-04-catalogue.md` ; `module-06-ventes-et-caisse.md` | L13 ; L22 | action, écran ou geste |
| 2 | Décisions de l'éditeur › Clients, produits, fournisseurs | Le client comptoir : | `module-04-catalogue.md` ; `module-06-ventes-et-caisse.md` | L13 ; L24 | action |
| 3 | Décisions de l'éditeur › Clients, produits, fournisseurs | ne s'archive jamais ; | `module-04-catalogue.md` ; `module-06-ventes-et-caisse.md` | L13 ; L24 | action |
| 3 | Décisions de l'éditeur › Clients, produits, fournisseurs | n'apparaît ni dans la liste des clients ni | `module-04-catalogue.md` ; `module-06-ventes-et-caisse.md` | L13 ; L24 | action |
| 3 | Décisions de l'éditeur › Clients, produits, fournisseurs | reste « Client comptoir » sur ses tickets | `module-04-catalogue.md` ; `module-06-ventes-et-caisse.md` | L13 ; L24 | action |
| 3 | Décisions de l'éditeur › Clients, produits, fournisseurs | anonyme, il ne se relance jamais : « | `module-04-catalogue.md` ; `module-06-ventes-et-caisse.md` | L13 ; L24 | action |
| 2 | Décisions de l'éditeur › Clients, produits, fournisseurs | Les relances automatiques ne partent qu'aux clients professionnels, | `module-07-devis-et-envois.md` | L27 | action |
| 3 | Décisions de l'éditeur › Clients, produits, fournisseurs | « Relancer », à la main, reste possible | `module-07-devis-et-envois.md` | L27 | action |
| 3 | Décisions de l'éditeur › Clients, produits, fournisseurs | Une relance à un particulier, à la main | `module-07-devis-et-envois.md` | L27 | action |
| 2 | Décisions de l'éditeur › Clients, produits, fournisseurs | Les recherches ignorent la casse et les accents | `module-04-catalogue.md` | L13 ; L15 | action |
| 2 | Décisions de l'éditeur › Clients, produits, fournisseurs | Une référence produit est unique dans l'établissement sans | `module-05-produits-achats-et-stock.md` ; `module-19-ecrans-communs.md` | L17 ; L78 | action |
| 3 | Décisions de l'éditeur › Clients, produits, fournisseurs | Une forme de référence est réservée aux numéros | `module-05-produits-achats-et-stock.md` ; `module-19-ecrans-communs.md` | L17 ; L78 | action |
| 2 | Décisions de l'éditeur › Clients, produits, fournisseurs | Un produit se cherche aussi par son code-barres | `module-05-produits-achats-et-stock.md` ; `module-06-ventes-et-caisse.md` | L17 ; L24 | action |
| 2 | Décisions de l'éditeur › Clients, produits, fournisseurs | Quand la liste des produits montre une marge | `module-12-livre-de-police.md` | L43 | calcul |
| 2 | Décisions de l'éditeur › Clients, produits, fournisseurs | Toute l'équipe qui en a le droit crée | `module-04-catalogue.md` | L13 | action, écran ou geste |
| 2 | Décisions de l'éditeur › Clients, produits, fournisseurs | Fournisseurs : un fournisseur facture la société, qui | `module-04-catalogue.md` | L14 | action |
| 3 | Décisions de l'éditeur › Clients, produits, fournisseurs | Toute personne autorisée à gérer les fournisseurs dans | `module-04-catalogue.md` | L14 | action |
| 3 | Décisions de l'éditeur › Clients, produits, fournisseurs | Dans un établissement, modifier une fiche de fournisseur | `module-04-catalogue.md` | L14 | action |
| 4 | Décisions de l'éditeur › Clients, produits, fournisseurs | Cocher « Fournisseurs : modifier » coche aussi | `module-04-catalogue.md` | L14 | action |
| 3 | Décisions de l'éditeur › Clients, produits, fournisseurs | La page « Fournisseurs » de l'espace de | `module-04-catalogue.md` | L14 | action, écran ou geste |
| 3 | Décisions de l'éditeur › Clients, produits, fournisseurs | Un fournisseur archivé n'est plus proposé dans aucun | `module-04-catalogue.md` | L14 | action, écran ou geste |
| 3 | Décisions de l'éditeur › Clients, produits, fournisseurs | Le SIRET d'un fournisseur est unique dans la | `module-04-catalogue.md` | L14 | action |
| 3 | Décisions de l'éditeur › Clients, produits, fournisseurs | Un SIRET déjà pris dans la société est | `module-04-catalogue.md` | L14 | action |
| 4 | Décisions de l'éditeur › Clients, produits, fournisseurs | Dans l'espace de la société, le même refus | `module-04-catalogue.md` | L14 | action, écran ou geste |
| 3 | Décisions de l'éditeur › Clients, produits, fournisseurs | La colonne « Créée dans » de la | `module-04-catalogue.md` | L14 | action, écran ou geste |
| 3 | Décisions de l'éditeur › Clients, produits, fournisseurs | Dans un établissement, la fiche d'un fournisseur montre | `module-04-catalogue.md` | L14 | action, écran ou geste |
| 3 | Décisions de l'éditeur › Clients, produits, fournisseurs | Les produits, leur stock, leur coût moyen et | `module-04-catalogue.md` | L14 | action |
| 3 | Décisions de l'éditeur › Clients, produits, fournisseurs | Une société dont aucun établissement n'a coché « | `module-04-catalogue.md` | L14 | action |

## `charges-et-tva.md`

| Niv. | Section | Extrait | Cahier des tests | Lots | Sorte |
| --- | --- | --- | --- | --- | --- |
| 1 | Décisions de l'éditeur | Charges et TVA : dans toute société, cabinet | `module-10-charges-et-tva.md` | L34 | action |
| 2 | Décisions de l'éditeur › Charges et TVA | Données et droits | `module-10-charges-et-tva.md` | L34 | action |
| 3 | Décisions de l'éditeur › Charges et TVA | Les charges sont des données de la société | `module-10-charges-et-tva.md` | L34 | action |
| 3 | Décisions de l'éditeur › Charges et TVA | Une charge peut désigner un établissement fermé ou | `module-10-charges-et-tva.md` | L34 | action |
| 3 | Décisions de l'éditeur › Charges et TVA | Le propriétaire voit tout, ajoute, saisit et corrige | `module-10-charges-et-tva.md` | L34 | action |
| 3 | Décisions de l'éditeur › Charges et TVA | Le propriétaire ne valide que quand aucun comptable | `module-10-charges-et-tva.md` | L34 | action |
| 3 | Décisions de l'éditeur › Charges et TVA | L'administrateur et le responsable à qui le propriétaire | `module-10-charges-et-tva.md` | L34 | action |
| 3 | Décisions de l'éditeur › Charges et TVA | Le cabinet lié et l'expert-comptable déclaré ont par | `module-10-charges-et-tva.md` | L34 | action |
| 4 | Décisions de l'éditeur › Charges et TVA | Dans le cabinet lié, les membres de l'équipe | `module-10-charges-et-tva.md` | L34 | action |
| 3 | Décisions de l'éditeur › Charges et TVA | Le vendeur à qui « Charges : déposer | `module-10-charges-et-tva.md` | L34 | action |
| 2 | Décisions de l'éditeur › Charges et TVA | Page des charges | `module-10-charges-et-tva.md` | L34 | action, écran ou geste |
| 3 | Décisions de l'éditeur › Charges et TVA | En tête, les totaux de l'année : charges | `module-10-charges-et-tva.md` | L34 | calcul |
| 3 | Décisions de l'éditeur › Charges et TVA | Puis un tableau « type de charge × | `module-10-charges-et-tva.md` | L34 | action |
| 3 | Décisions de l'éditeur › Charges et TVA | Un type sans charge de l'année n'a pas | `module-10-charges-et-tva.md` | L34 | action |
| 3 | Décisions de l'éditeur › Charges et TVA | Puis la liste des charges du mois choisi, | `module-10-charges-et-tva.md` | L34 | action |
| 2 | Décisions de l'éditeur › Charges et TVA | Fenêtre « Ajouter une charge » | `module-10-charges-et-tva.md` | L34 | action, écran ou geste |
| 3 | Décisions de l'éditeur › Charges et TVA | La pièce (PDF, JPEG, PNG) est contrôlée comme | `module-10-charges-et-tva.md` | L34 | action |
| 3 | Décisions de l'éditeur › Charges et TVA | Le type : la liste de PILIQI, que | `module-10-charges-et-tva.md` | L34 | action |
| 3 | Décisions de l'éditeur › Charges et TVA | Le fournisseur : texte libre ou un fournisseur | `module-10-charges-et-tva.md` | L34 | action |
| 3 | Décisions de l'éditeur › Charges et TVA | Le n° et la date de la pièce, | `module-10-charges-et-tva.md` | L34 | action |
| 3 | Décisions de l'éditeur › Charges et TVA | Le mois de TVA est proposé, et suivi | `module-10-charges-et-tva.md` | L34 | action |
| 3 | Décisions de l'éditeur › Charges et TVA | Une ligne par taux, pris dans la liste | `module-10-charges-et-tva.md` | L34 | calcul |
| 3 | Décisions de l'éditeur › Charges et TVA | La fenêtre dit si une charge du même | `module-10-charges-et-tva.md` | L34 | action, écran ou geste |
| 3 | Décisions de l'éditeur › Charges et TVA | Une seconde charge du même fournisseur avec le | `module-10-charges-et-tva.md` | L34 | calcul |
| 2 | Décisions de l'éditeur › Charges et TVA | Circuit d'une charge | `module-10-charges-et-tva.md` | L34 | action |
| 3 | Décisions de l'éditeur › Charges et TVA | Déposée par le client, une charge est « | `module-10-charges-et-tva.md` | L34 | action |
| 3 | Décisions de l'éditeur › Charges et TVA | Renvoyée au client avec un mot obligatoire, elle | `module-10-charges-et-tva.md` | L34 | action |
| 3 | Décisions de l'éditeur › Charges et TVA | Validée, elle ne se modifie ni ne s'efface | `module-10-charges-et-tva.md` | L34 | base |
| 3 | Décisions de l'éditeur › Charges et TVA | Avoir d'un fournisseur sur une charge validée (décision | `module-10-charges-et-tva.md` | L34 ; L35 | calcul |
| 3 | Décisions de l'éditeur › Charges et TVA | Chaque geste porte son jeton de demande répétée et s'inscrit au journal d'audit de la société (catégorie « opérations ») | `module-10-charges-et-tva.md` | L34 | action |
| 3 | Décisions de l'éditeur › Charges et TVA | Une société suspendue, résiliée, révoquée ou close ne fait plus que consulter | `module-10-charges-et-tva.md` | L34 | action |
| 2 | Décisions de l'éditeur › Charges et TVA | « À faire » | `module-10-charges-et-tva.md` | L34 | action |
| 3 | Décisions de l'éditeur › Charges et TVA | Le comptable qui valide a « N charges | `module-10-charges-et-tva.md` | L34 | action, écran ou geste |
| 3 | Décisions de l'éditeur › Charges et TVA | Le propriétaire et l'administrateur coché, dans l'espace de | `module-10-charges-et-tva.md` | L34 | action |
| 3 | Décisions de l'éditeur › Charges et TVA | Le propriétaire sans comptable a « N charges | `module-10-charges-et-tva.md` | L34 | action |
| 3 | Décisions de l'éditeur › Charges et TVA | Chaque ligne mène à la liste filtrée. | `module-10-charges-et-tva.md` | L34 | action |
| 2 | Décisions de l'éditeur › Charges et TVA | Propositions, que le comptable corrige toujours | `module-10-charges-et-tva.md` | L34 | action |
| 3 | Décisions de l'éditeur › Charges et TVA | La nature de chaque ligne, que propose le | `tests-generaux.md` ; `module-10-charges-et-tva.md` | L34 | action |
| 4 | Décisions de l'éditeur › Charges et TVA | véhicule conçu pour transporter des personnes, ou des | `module-10-charges-et-tva.md` | L34 | calcul |
| 4 | Décisions de l'éditeur › Charges et TVA | véhicule utilitaire (marchandises seulement) et son carburant : | `module-10-charges-et-tva.md` | L34 | calcul |
| 4 | Décisions de l'éditeur › Charges et TVA | carburant d'un véhicule exclu : 80 % pour | `module-10-charges-et-tva.md` | L34 | calcul |
| 4 | Décisions de l'éditeur › Charges et TVA | logement fourni sans contrepartie au dirigeant ou au | `module-10-charges-et-tva.md` | L34 | calcul |
| 4 | Décisions de l'éditeur › Charges et TVA | transport de personnes et ses services accessoires (train, | `module-10-charges-et-tva.md` | L34 | calcul |
| 4 | Décisions de l'éditeur › Charges et TVA | cadeau : voir ci-dessous ; | `module-10-charges-et-tva.md` | L34 | action |
| 4 | Décisions de l'éditeur › Charges et TVA | toute autre nature : toute la TVA de | `module-10-charges-et-tva.md` | L34 | action |
| 3 | Décisions de l'éditeur › Charges et TVA | La TVA déductible d'une ligne est sa TVA, | `tests-generaux.md` ; `module-10-charges-et-tva.md` | L34 | calcul |
| 3 | Décisions de l'éditeur › Charges et TVA | Cadeaux : la ligne demande le bénéficiaire, et | `tests-generaux.md` ; `module-10-charges-et-tva.md` | L34 | calcul |
| 4 | Décisions de l'éditeur › Charges et TVA | Tant que le cumul ne dépasse pas le | `module-10-charges-et-tva.md` | L34 | action |
| 4 | Décisions de l'éditeur › Charges et TVA | Chaque cadeau du même cumul dont la TVA | `module-10-charges-et-tva.md` | L34 | calcul |
| 4 | Décisions de l'éditeur › Charges et TVA | Le seuil est un paramètre daté, pris à | `module-10-charges-et-tva.md` | L34 | calcul |
| 3 | Décisions de l'éditeur › Charges et TVA | Le mois de TVA proposé est celui de | `module-10-charges-et-tva.md` | L34 | action |
| 3 | Décisions de l'éditeur › Charges et TVA | Une ligne autoliquidée (fournisseur établi hors de France, | `module-10-charges-et-tva.md` | L34 | calcul |
| 3 | Décisions de l'éditeur › Charges et TVA | En franchise en base, au remboursement forfaitaire agricole | `module-10-charges-et-tva.md` | L34 | base, calcul |
| 3 | Décisions de l'éditeur › Charges et TVA | Sommes hors vente (voir « Prix et TVA | `module-10-charges-et-tva.md` | L34 | action |
| 2 | Décisions de l'éditeur › Charges et TVA | Société mixte : prorata de déduction (décision du | `module-10-charges-et-tva.md` | L34 ; L35 | calcul |
| 3 | Décisions de l'éditeur › Charges et TVA | Est mixte une société au réel normal ou | `module-10-charges-et-tva.md` | L34 ; L35 | calcul |
| 3 | Décisions de l'éditeur › Charges et TVA | Chaque ligne de ses charges dit à quelles | `module-10-charges-et-tva.md` | L34 ; L35 | calcul |
| 3 | Décisions de l'éditeur › Charges et TVA | Le prorata d'une année civile est le rapport | `tests-generaux.md` ; `module-10-charges-et-tva.md` | L34 ; L35 | calcul |
| 3 | Décisions de l'éditeur › Charges et TVA | Le prorata est le rapport de ses deux | `tests-generaux.md` ; `module-10-charges-et-tva.md` | L34 ; L35 | calcul |
| 3 | Décisions de l'éditeur › Charges et TVA | En cours d'année, une ligne prend le prorata | `module-10-charges-et-tva.md` | L34 ; L35 | calcul |
| 3 | Décisions de l'éditeur › Charges et TVA | L'année finie, le prorata définitif se calcule ; | `module-10-charges-et-tva.md` | L34 ; L35 | calcul |
| 3 | Décisions de l'éditeur › Charges et TVA | L'option de L. 223-15 et les secteurs distincts | `module-10-charges-et-tva.md` | L34 ; L35 | calcul |
| 3 | Décisions de l'éditeur › Charges et TVA | Le prorata, le prévisionnel, la marque « mixte | `module-10-charges-et-tva.md` | L34 ; L35 | calcul |
| 3 | Décisions de l'éditeur › Charges et TVA | Le prorata, son prévisionnel, ses confirmations et ses | `module-10-charges-et-tva.md` | L34 ; L35 | calcul |
| 2 | Décisions de l'éditeur › Charges et TVA | Report du crédit de TVA | `module-10-charges-et-tva.md` | L35 | action |
| 3 | Décisions de l'éditeur › Charges et TVA | Au réel normal, le crédit de TVA se | `module-10-charges-et-tva.md` | L35 | action |
| 3 | Décisions de l'éditeur › Charges et TVA | Pour chaque période (le mois, ou le trimestre | `module-10-charges-et-tva.md` | L35 | action |
| 3 | Décisions de l'éditeur › Charges et TVA | Le crédit reporté d'une période (ligne 22 de | `module-10-charges-et-tva.md` | L35 | calcul, écran ou geste |
| 3 | Décisions de l'éditeur › Charges et TVA | La réelle et l'estimation ont chacune leur chaîne, | `module-10-charges-et-tva.md` | L35 | calcul |
| 3 | Décisions de l'éditeur › Charges et TVA | L'estimation d'une période se montre dès qu'elle change | `module-10-charges-et-tva.md` | L35 | action, écran ou geste |
| 3 | Décisions de l'éditeur › Charges et TVA | La chaîne part de la période de l'arrivée | `module-10-charges-et-tva.md` | L35 | calcul, écran ou geste |
| 3 | Décisions de l'éditeur › Charges et TVA | Au trimestriel, le résultat d'un trimestre compte toujours | `module-10-charges-et-tva.md` | L35 | action, écran ou geste |
| 3 | Décisions de l'éditeur › Charges et TVA | Le report du crédit ne se montre que | `module-10-charges-et-tva.md` | L35 | action, écran ou geste |
| 3 | Décisions de l'éditeur › Charges et TVA | Les remboursements de crédit demandés n'y sont pas, | `module-10-charges-et-tva.md` | L35 | action |
| 3 | Décisions de l'éditeur › Charges et TVA | Avec la page TVA révisée de la maquette, | `module-10-charges-et-tva.md` | L35 | action, écran ou geste |
| 2 | Décisions de l'éditeur › Charges et TVA | Crédit de TVA de départ | `module-10-charges-et-tva.md` | L35 | action |
| 3 | Décisions de l'éditeur › Charges et TVA | La société indique le crédit de TVA de | `module-10-charges-et-tva.md` | L35 | action |
| 3 | Décisions de l'éditeur › Charges et TVA | Un solde positif est refusé : « Une | `module-10-charges-et-tva.md` | L35 | action |
| 3 | Décisions de l'éditeur › Charges et TVA | La déclaration la plus récente de la cadence | `module-10-charges-et-tva.md` | L35 | action |
| 3 | Décisions de l'éditeur › Charges et TVA | Une société à l'exercice décalé (voir « TVA | `module-10-charges-et-tva.md` | L35 | action |
| 3 | Décisions de l'éditeur › Charges et TVA | Tant qu'aucune n'est indiquée, la TVA est une | `module-10-charges-et-tva.md` | L35 | action |
| 3 | Décisions de l'éditeur › Charges et TVA | L'indiquent et le changent le propriétaire et le | `module-10-charges-et-tva.md` | L35 | action |
| 3 | Décisions de l'éditeur › Charges et TVA | Le comptable le confirme ou le corrige avec | `module-10-charges-et-tva.md` | L35 | action |
| 3 | Décisions de l'éditeur › Charges et TVA | Quand la comptabilité du cabinet lié a la | `module-10-charges-et-tva.md` | L35 | action, écran ou geste |
| 3 | Décisions de l'éditeur › Charges et TVA | Saisi par le propriétaire, il est « à | `module-10-charges-et-tva.md` | L35 | action |
| 3 | Décisions de l'éditeur › Charges et TVA | Chaque geste porte son jeton de demande répétée et s'inscrit au journal d'audit de la société (catégorie « opérations », | `module-10-charges-et-tva.md` | L35 | base |
| 3 | Décisions de l'éditeur › Charges et TVA | Une société suspendue, résiliée, révoquée ou close ne fait plus que les | `module-10-charges-et-tva.md` | L35 | action |
| 3 | Décisions de l'éditeur › Charges et TVA | Une société membre d'un assujetti unique n'en a | `module-10-charges-et-tva.md` | L35 | base |
| 3 | Décisions de l'éditeur › Charges et TVA | La période de l'arrivée, commencée avant PILIQI : | `module-10-charges-et-tva.md` | L35 | action, écran ou geste |
| 2 | Décisions de l'éditeur › Charges et TVA | Message de la TVA | `module-10-charges-et-tva.md` | L35 | action |
| 3 | Décisions de l'éditeur › Charges et TVA | États : régime à choisir ; crédit en | `module-10-charges-et-tva.md` | L35 | action |
| 3 | Décisions de l'éditeur › Charges et TVA | Il se lit au tableau de bord de | `module-10-charges-et-tva.md` | L35 | action, écran ou geste |
| 3 | Décisions de l'éditeur › Charges et TVA | Il montre le montant du crédit seulement à | `module-10-charges-et-tva.md` | L35 | action, écran ou geste |
| 3 | Décisions de l'éditeur › Charges et TVA | Il parle du côté de la société (« | `module-10-charges-et-tva.md` | L35 | action |
| 3 | Décisions de l'éditeur › Charges et TVA | Le bloc du crédit, avec ses déclarations, leurs | `module-10-charges-et-tva.md` | L35 | action, écran ou geste |
| 3 | Décisions de l'éditeur › Charges et TVA | L'étape « Votre TVA avant PILIQI : avez-vous | `module-10-charges-et-tva.md` | L35 | action |
| 3 | Décisions de l'éditeur › Charges et TVA | Le comptable a « Crédit de TVA de | `module-10-charges-et-tva.md` | L35 | action, écran ou geste |
| 2 | Décisions de l'éditeur › Charges et TVA | Page « TVA » | `module-10-charges-et-tva.md` | L35 | action |
| 3 | Décisions de l'éditeur › Charges et TVA | Elle est dans l'espace de la société et | `module-10-charges-et-tva.md` | L35 | action |
| 3 | Décisions de l'éditeur › Charges et TVA | Elle porte le bloc du crédit de TVA | `module-10-charges-et-tva.md` | L35 | action |
| 2 | Décisions de l'éditeur › Charges et TVA | Déclaration de TVA (CA3) | `module-10-charges-et-tva.md` ; `module-17-production-comptable-2.md` | L35 ; L60 | action |
| 3 | Décisions de l'éditeur › Charges et TVA | Le cabinet lié prépare la CA3 de la | `module-10-charges-et-tva.md` ; `module-17-production-comptable-2.md` | L35 ; L60 | action |
| 3 | Décisions de l'éditeur › Charges et TVA | Circuit : à préparer, préparée, validée et envoyée | `module-10-charges-et-tva.md` ; `module-17-production-comptable-2.md` | L35 ; L60 | action |
| 3 | Décisions de l'éditeur › Charges et TVA | Seul le propriétaire donne l'accord de la société | `module-10-charges-et-tva.md` ; `module-17-production-comptable-2.md` | L35 ; L60 | action |
| 3 | Décisions de l'éditeur › Charges et TVA | Une CA3 préparée fige ses montants ; si | `module-10-charges-et-tva.md` ; `module-17-production-comptable-2.md` | L35 ; L60 | action |
| 3 | Décisions de l'éditeur › Charges et TVA | Une CA3 qui attend l'accord entre dans l'« | `module-10-charges-et-tva.md` ; `module-17-production-comptable-2.md` | L35 ; L60 | action |
| 3 | Décisions de l'éditeur › Charges et TVA | Chaque geste du circuit porte son jeton de | `module-10-charges-et-tva.md` ; `module-17-production-comptable-2.md` | L35 ; L60 | action |
| 3 | Décisions de l'éditeur › Charges et TVA | CA3 notée : une société sans cabinet lié, | `module-10-charges-et-tva.md` | L35 | action |
| 4 | Décisions de l'éditeur › Charges et TVA | Seuls le propriétaire et l'expert-comptable déclaré qui voit | `module-10-charges-et-tva.md` | L35 | action |
| 4 | Décisions de l'éditeur › Charges et TVA | La période est alors déclarée, et sa ligne | `module-10-charges-et-tva.md` | L35 | action |
| 3 | Décisions de l'éditeur › Charges et TVA | Société suspendue, résiliée, révoquée ou close (décision du | `module-10-charges-et-tva.md` | L35 | action, écran ou geste |
| 3 | Décisions de l'éditeur › Charges et TVA | Elle reprend les montants enregistrés que compte `TvaDeLaPeriode` | `module-10-charges-et-tva.md` ; `module-17-production-comptable-2.md` | L35 ; L60 | calcul |
| 4 | Décisions de l'éditeur › Charges et TVA | chaque base et chaque taxe sur la ligne | `module-10-charges-et-tva.md` ; `module-17-production-comptable-2.md` | L35 ; L60 | calcul |
| 4 | Décisions de l'éditeur › Charges et TVA | une vente sur la marge, dépôt-vente compris : | `module-10-charges-et-tva.md` ; `module-17-production-comptable-2.md` | L35 ; L60 | calcul |
| 4 | Décisions de l'éditeur › Charges et TVA | les débours n'entrent dans aucune ligne ; une | `module-10-charges-et-tva.md` ; `module-17-production-comptable-2.md` | L35 ; L60 | calcul |
| 4 | Décisions de l'éditeur › Charges et TVA | une charge de sous-traitance de travaux autoliquidée : | `module-10-charges-et-tva.md` ; `module-17-production-comptable-2.md` | L35 ; L60 | calcul |
| 3 | Décisions de l'éditeur › Charges et TVA | Arrondi : tout se calcule et s'enregistre en | `module-10-charges-et-tva.md` ; `module-17-production-comptable-2.md` | L35 ; L60 | calcul |
| 4 | Décisions de l'éditeur › Charges et TVA | chaque base et chaque taxe de chaque ligne, | `module-10-charges-et-tva.md` ; `module-17-production-comptable-2.md` | L35 ; L60 | calcul |
| 4 | Décisions de l'éditeur › Charges et TVA | la taxe de chaque ligne de taux est, | `module-10-charges-et-tva.md` ; `module-17-production-comptable-2.md` | L35 ; L60 | calcul |
| 4 | Décisions de l'éditeur › Charges et TVA | ses totaux sont les sommes de ces lignes | `module-10-charges-et-tva.md` ; `module-17-production-comptable-2.md` | L35 ; L60 | calcul |
| 4 | Décisions de l'éditeur › Charges et TVA | la ligne 22 de la déclaration suivante reprend | `module-10-charges-et-tva.md` ; `module-17-production-comptable-2.md` | L35 ; L60 | calcul |
| 4 | Décisions de l'éditeur › Charges et TVA | l'écart entre la TVA nette en centimes et | `module-10-charges-et-tva.md` ; `module-17-production-comptable-2.md` | L35 ; L60 | calcul |
| 2 | Décisions de l'éditeur › Charges et TVA | Tableau de bord et page des charges | `module-10-charges-et-tva.md` | L35 | action, écran ou geste |
| 3 | Décisions de l'éditeur › Charges et TVA | Au tableau de bord, la carte de la | `module-10-charges-et-tva.md` | L35 | calcul, écran ou geste |
| 3 | Décisions de l'éditeur › Charges et TVA | La TVA à payer ne se montre qu'à | `module-10-charges-et-tva.md` | L35 | action, écran ou geste |
| 3 | Décisions de l'éditeur › Charges et TVA | Chaque TVA ne compte que les charges des | `module-10-charges-et-tva.md` | L35 | action |
| 3 | Décisions de l'éditeur › Charges et TVA | La page des charges montre aussi, sous sa | `module-10-charges-et-tva.md` | L35 | action, écran ou geste |
| 2 | Décisions de l'éditeur › Charges et TVA | Téléchargement de l'état des charges | `module-10-charges-et-tva.md` | L34 | action |
| 3 | Décisions de l'éditeur › Charges et TVA | Un bouton « Télécharger », à droite des | `module-10-charges-et-tva.md` | L34 | action, écran ou geste |
| 3 | Décisions de l'éditeur › Charges et TVA | PDF, A4 à l'horizontale : le tableau « | `module-10-charges-et-tva.md` | L34 | calcul, écran ou geste |
| 3 | Décisions de l'éditeur › Charges et TVA | Excel, trois feuilles (tableau, liste des charges, TVA | `module-10-charges-et-tva.md` | L34 | action |
| 3 | Décisions de l'éditeur › Charges et TVA | Il se sert en pièce jointe et s'inscrit | `module-10-charges-et-tva.md` | L34 | action |
| 3 | Décisions de l'éditeur › Charges et TVA | Le droit est celui de voir la page, | `module-10-charges-et-tva.md` | L34 | action |
| 2 | Décisions de l'éditeur › Charges et TVA | L'état de TVA officiel reste à l'étape 5. | — | — | aucun test : renvoi de l'état de TVA officiel à l'étape 5, sans règle propre ; la CA3 a ses lignes |

## `comptabilite.md`

| Niv. | Section | Extrait | Cahier des tests | Lots | Sorte |
| --- | --- | --- | --- | --- | --- |
| 1 | Décisions de l'éditeur | PILIQI tient toute la comptabilité générale de chaque | `module-11-tableaux-de-bord.md` ; `module-16-production-comptable-1.md` ; `module-17-production-comptable-2.md` | L36 ; L37 | action |
| 1 | Décisions de l'éditeur | Le FEC de la société se produit et | `module-11-tableaux-de-bord.md` ; `module-14-lectures-du-cabinet.md` | L37 ; L49 | action |
| 1 | Décisions de l'éditeur | Le propriétaire choisit, depuis l'espace de sa société, | `module-11-tableaux-de-bord.md` ; `module-16-production-comptable-1.md` | L53 | action |
| 2 | Décisions de l'éditeur › Le propriétaire choisit, depuis l'espace de … | « Tenue dans PILIQI », par défaut ; | `module-11-tableaux-de-bord.md` | L53 | action |
| 2 | Décisions de l'éditeur › Le propriétaire choisit, depuis l'espace de … | « Tenue par mon cabinet », seulement quand | `module-11-tableaux-de-bord.md` ; `module-16-production-comptable-1.md` ; `module-17-production-comptable-2.md` | L53 | action |
| 2 | Décisions de l'éditeur › Le propriétaire choisit, depuis l'espace de … | « Tenue hors de PILIQI par mon expert-comptable | `module-11-tableaux-de-bord.md` | L53 | action |

## `comptes-et-equipe.md`

| Niv. | Section | Extrait | Cahier des tests | Lots | Sorte |
| --- | --- | --- | --- | --- | --- |
| 1 | Décisions de l'éditeur | Comptes et équipe : un compte appartient pour | `module-01-socle.md` | L04 | base |
| 2 | Décisions de l'éditeur › Comptes et équipe | Les comptes d'un cabinet d'expertise comptable appartiennent au | `module-13-cabinets.md` ; `module-14-lectures-du-cabinet.md` | L47 ; L49 | base, action |
| 2 | Décisions de l'éditeur › Comptes et équipe | Une personne qui rejoint une autre société y | `module-01-socle.md` | L12 | action |
| 2 | Décisions de l'éditeur › Comptes et équipe | Identifiant de connexion : chaque compte, propriétaire compris, | `module-01-socle.md` ; `module-02-inscription-et-connexion.md` | L04 ; L07 | calcul |
| 3 | Décisions de l'éditeur › Comptes et équipe | Il ne se montre qu'à la personne, au | `module-01-socle.md` ; `module-02-inscription-et-connexion.md` | L04 ; L07 | action, écran ou geste |
| 3 | Décisions de l'éditeur › Comptes et équipe | Un administrateur ne demande à voir que l'identifiant | `module-01-socle.md` | L04 ; L07 | action, écran ou geste |
| 3 | Décisions de l'éditeur › Comptes et équipe | La recherche d'un compte par son identifiant ne | `module-01-socle.md` | L04 ; L07 | écran ou geste |
| 3 | Décisions de l'éditeur › Comptes et équipe | Il se lit dans le profil et ne | `module-01-socle.md` ; `module-02-inscription-et-connexion.md` | L04 ; L07 | action |
| 2 | Décisions de l'éditeur › Comptes et équipe | Connexion : | `module-02-inscription-et-connexion.md` | L07 | action |
| 3 | Décisions de l'éditeur › Comptes et équipe | Le propriétaire se connecte avec son adresse e-mail | `module-02-inscription-et-connexion.md` | L07 | action |
| 3 | Décisions de l'éditeur › Comptes et équipe | L'adresse e-mail du propriétaire est son adresse de | `module-02-inscription-et-connexion.md` | L07 | action |
| 3 | Décisions de l'éditeur › Comptes et équipe | L'adresse e-mail de tout autre compte est facultative, | `module-02-inscription-et-connexion.md` | L07 | action |
| 3 | Décisions de l'éditeur › Comptes et équipe | Exception voulue, l'expert-comptable de la société : son | `module-02-inscription-et-connexion.md` | L07 | action |
| 3 | Décisions de l'éditeur › Comptes et équipe | Une adresse e-mail s'enregistre et se compare en | `module-02-inscription-et-connexion.md` | L07 | action |
| 3 | Décisions de l'éditeur › Comptes et équipe | Les essais de connexion manqués font attendre, jamais | `module-02-inscription-et-connexion.md` | L07 | action |
| 3 | Décisions de l'éditeur › Comptes et équipe | Une seule réponse, qui ne révèle rien, pour | `module-02-inscription-et-connexion.md` | L07 ; L09 | action |
| 3 | Décisions de l'éditeur › Comptes et équipe | À chaque connexion, la personne voit la date | `module-02-inscription-et-connexion.md` | L07 | action |
| 3 | Décisions de l'éditeur › Comptes et équipe | « Se souvenir de moi » ne vaut | `module-02-inscription-et-connexion.md` | L07 | action |
| 3 | Décisions de l'éditeur › Comptes et équipe | Double authentification : par une application d'authentification, codes | `module-02-inscription-et-connexion.md` | L07 | action, écran ou geste |
| 3 | Décisions de l'éditeur › Comptes et équipe | « Ne plus demander le code sur cet | `module-02-inscription-et-connexion.md` | L07 | action, écran ou geste |
| 2 | Décisions de l'éditeur › Comptes et équipe | Profil : chacun change lui-même son nom, son | `module-02-inscription-et-connexion.md` | L07 | action |
| 3 | Décisions de l'éditeur › Comptes et équipe | La nouvelle adresse de connexion du propriétaire, comme | `module-02-inscription-et-connexion.md` | L07 | action |
| 3 | Décisions de l'éditeur › Comptes et équipe | Personne ne change le nom ni l'adresse d'un | `module-02-inscription-et-connexion.md` | L07 | action |
| 3 | Décisions de l'éditeur › Comptes et équipe | Le profil montre en lecture les postes reconnus | `module-02-inscription-et-connexion.md` | L07 | action, écran ou geste |
| 2 | Décisions de l'éditeur › Comptes et équipe | Liens envoyés par e-mail : chacun ne sert | `module-02-inscription-et-connexion.md` | L07 ; L09 | action |
| 2 | Décisions de l'éditeur › Comptes et équipe | Mot de passe choisi par la personne une | `module-02-inscription-et-connexion.md` | L07 | action |
| 2 | Décisions de l'éditeur › Comptes et équipe | Inscription d'une société : par un lien envoyé | `module-02-inscription-et-connexion.md` | L09 | action |
| 3 | Décisions de l'éditeur › Comptes et équipe | La demande du lien porte deux cases non | `module-02-inscription-et-connexion.md` | L09 | action, écran ou geste |
| 3 | Décisions de l'éditeur › Comptes et équipe | Avant le bouton qui crée la société, un | `module-02-inscription-et-connexion.md` | L09 | action, écran ou geste |
| 3 | Décisions de l'éditeur › Comptes et équipe | Une société invitée par un cabinet d'expertise comptable | `module-02-inscription-et-connexion.md` | L09 | action |
| 3 | Décisions de l'éditeur › Comptes et équipe | Après ce lien, le propriétaire arrive dans l'espace | `module-02-inscription-et-connexion.md` | L09 | action, écran ou geste |
| 2 | Décisions de l'éditeur › Comptes et équipe | Propriétaire : une société a un seul propriétaire, | `module-01-socle.md` | L04 | action |
| 3 | Décisions de l'éditeur › Comptes et équipe | « Je vends moi-même ici » : il | `module-01-socle.md` ; `module-06-ventes-et-caisse.md` | L04 ; L11 ; L21 | base, action |
| 3 | Décisions de l'éditeur › Comptes et équipe | Dans un établissement où elle n'est pas cochée, | `module-01-socle.md` ; `module-06-ventes-et-caisse.md` | L04 ; L21 ; L22 | base |
| 3 | Décisions de l'éditeur › Comptes et équipe | Il contre-passe un paiement saisi par erreur, le | `module-01-socle.md` | L04 | action |
| 3 | Décisions de l'éditeur › Comptes et équipe | Les règles qui valent pour tous (lecture seule, | `module-01-socle.md` | L04 | action |
| 2 | Décisions de l'éditeur › Comptes et équipe | Administrateurs : seul le propriétaire les crée et | `module-01-socle.md` | L04 ; L12 | action |
| 3 | Décisions de l'éditeur › Comptes et équipe | Il ne vend pas, sauf si le propriétaire | `module-01-socle.md` | L04 ; L12 | action |
| 3 | Décisions de l'éditeur › Comptes et équipe | S'il y est autorisé, il contre-passe un paiement | `module-01-socle.md` | L04 ; L12 | action |
| 3 | Décisions de l'éditeur › Comptes et équipe | Il ne crée ni ne gère jamais les | `module-01-socle.md` | L04 ; L12 | action |
| 3 | Décisions de l'éditeur › Comptes et équipe | Il ne nomme et ne retire les responsables | `module-01-socle.md` | L04 ; L12 | action |
| 4 | Décisions de l'éditeur › Comptes et équipe | Le propriétaire est prévenu de chaque compte qu'il | `module-01-socle.md` | L04 ; L12 | action |
| 4 | Décisions de l'éditeur › Comptes et équipe | Sa nomination prend effet aussitôt ; le propriétaire | `module-01-socle.md` | L04 ; L12 | action |
| 5 | Décisions de l'éditeur › Comptes et équipe | Dans l'« À faire » de l'espace de | `module-01-socle.md` | L04 ; L12 | action, écran ou geste |
| 3 | Décisions de l'éditeur › Comptes et équipe | Autorisé à gérer les établissements, il modifie le | `module-01-socle.md` | L04 ; L12 | action |
| 3 | Décisions de l'éditeur › Comptes et équipe | Autorisé à créer les établissements (avec l'accès à | `module-01-socle.md` | L04 ; L12 | action |
| 3 | Décisions de l'éditeur › Comptes et équipe | Il ne suspend, ne réactive ni ne rétrograde | `module-01-socle.md` | L04 ; L12 | action |
| 2 | Décisions de l'éditeur › Comptes et équipe | Expert-comptable de la société : seul le propriétaire | `module-14-lectures-du-cabinet.md` | L50 | action |
| 2 | Décisions de l'éditeur › Comptes et équipe | Responsables : un établissement peut en avoir plusieurs, | `module-01-socle.md` | L04 ; L12 | action |
| 3 | Décisions de l'éditeur › Comptes et équipe | Un responsable a tous les droits dans son | `module-01-socle.md` | L04 ; L12 | action |
| 3 | Décisions de l'éditeur › Comptes et équipe | Il n'a jamais les droits de la société | `module-01-socle.md` | L04 ; L12 | action |
| 3 | Décisions de l'éditeur › Comptes et équipe | Il ne crée, ne nomme ni ne retire | `module-01-socle.md` | L04 ; L12 | action |
| 2 | Décisions de l'éditeur › Comptes et équipe | Vendeurs et observateurs : seuls le propriétaire et | `module-01-socle.md` | L04 ; L12 | action |
| 3 | Décisions de l'éditeur › Comptes et équipe | Le propriétaire coche toutes les autorisations, y compris | `module-01-socle.md` | L04 ; L12 | base |
| 3 | Décisions de l'éditeur › Comptes et équipe | Pour eux, le rôle n'est qu'un modèle qui | `module-01-socle.md` | L04 ; L12 | action |
| 2 | Décisions de l'éditeur › Comptes et équipe | « Tableau de bord : voir les graphiques | `module-01-socle.md` ; `module-11-tableaux-de-bord.md` | L04 ; L29 | action |
| 2 | Décisions de l'éditeur › Comptes et équipe | « Charges : ajouter », autorisation de la | `module-01-socle.md` ; `module-10-charges-et-tva.md` | L04 ; L34 | base |
| 3 | Décisions de l'éditeur › Comptes et équipe | Ni l'un ni l'autre ne valide jamais une | `module-01-socle.md` ; `module-10-charges-et-tva.md` | L04 ; L34 | action |
| 2 | Décisions de l'éditeur › Comptes et équipe | « Charges : déposer mes notes de frais | `module-01-socle.md` ; `module-10-charges-et-tva.md` | L04 ; L34 | action |
| 2 | Décisions de l'éditeur › Comptes et équipe | « Articles fabriqués : créer et modifier », | `module-01-socle.md` ; `module-04-catalogue.md` | L04 ; L15 | action |
| 2 | Décisions de l'éditeur › Comptes et équipe | « Livre de police : inscrire un rachat | `module-01-socle.md` ; `module-12-livre-de-police.md` | L04 ; L42 | action |
| 2 | Décisions de l'éditeur › Comptes et équipe | Finances, TVA de la société et « Mon | `module-10-charges-et-tva.md` ; `module-11-tableaux-de-bord.md` ; `module-15-echanges-et-mon-cabinet.md` | L35 ; L36 ; L52 | action |
| 3 | Décisions de l'éditeur › Comptes et équipe | Dans « Mon cabinet », l'administrateur de tous | `module-15-echanges-et-mon-cabinet.md` | L52 | action |
| 3 | Décisions de l'éditeur › Comptes et équipe | Répond à une question du cabinet sur une | `module-15-echanges-et-mon-cabinet.md` | L52 | action |
| 2 | Décisions de l'éditeur › Comptes et équipe | Paie et foyer fiscal du dirigeant : côté | `module-18-autres-missions.md` | L71 ; L74 | action |
| 2 | Décisions de l'éditeur › Comptes et équipe | Compte de membre : un compte de responsable, | `module-01-socle.md` | L04 | action |
| 3 | Décisions de l'éditeur › Comptes et équipe | Une personne qui travaille dans plusieurs établissements de | `module-01-socle.md` | L04 | action |
| 3 | Décisions de l'éditeur › Comptes et équipe | Un responsable gère (crée, coche, modifie, suspend, réactive, | `module-01-socle.md` | L04 | action |
| 3 | Décisions de l'éditeur › Comptes et équipe | Retirer un compte de son établissement le retire | `module-01-socle.md` | L04 | action |
| 2 | Décisions de l'éditeur › Comptes et équipe | Changement de rôle : il garde le compte, | `module-01-socle.md` | L12 | action |
| 3 | Décisions de l'éditeur › Comptes et équipe | Un vendeur devient responsable de son établissement ou | `module-01-socle.md` | L12 | action |
| 3 | Décisions de l'éditeur › Comptes et équipe | Il s'inscrit au journal d'audit avec l'ancien et | `module-01-socle.md` | L12 | action |
| 2 | Décisions de l'éditeur › Comptes et équipe | Suspension et retrait : la suspension ou le | `module-01-socle.md` ; `module-02-inscription-et-connexion.md` | L07 ; L12 | action |
| 3 | Décisions de l'éditeur › Comptes et équipe | Un compte retiré garde son rôle et son | `module-01-socle.md` ; `module-02-inscription-et-connexion.md` | L07 ; L12 | action |
| 3 | Décisions de l'éditeur › Comptes et équipe | Personne ne modifie ses propres droits ni ceux | `module-01-socle.md` ; `module-02-inscription-et-connexion.md` | L07 ; L12 | action |
| 2 | Décisions de l'éditeur › Comptes et équipe | Premier mot de passe : un compte créé | `module-01-socle.md` ; `module-02-inscription-et-connexion.md` | L07 ; L12 | action |
| 3 | Décisions de l'éditeur › Comptes et équipe | Exception voulue, un compte d'expert-comptable de la société | `module-01-socle.md` ; `module-02-inscription-et-connexion.md` | L07 ; L12 | action |
| 3 | Décisions de l'éditeur › Comptes et équipe | Pour un vendeur ou un observateur, ce mot | `module-01-socle.md` ; `module-02-inscription-et-connexion.md` | L07 ; L12 | action |
| 3 | Décisions de l'éditeur › Comptes et équipe | À sa première connexion, une alerte conseille à | `module-01-socle.md` ; `module-02-inscription-et-connexion.md` | L07 ; L12 | action |
| 4 | Décisions de l'éditeur › Comptes et équipe | Dans « Comptes », espace de la société, | `module-01-socle.md` | L12 | action |
| 3 | Décisions de l'éditeur › Comptes et équipe | Le propriétaire est prévenu de la première connexion | `module-01-socle.md` ; `module-02-inscription-et-connexion.md` | L07 ; L12 | action |
| 3 | Décisions de l'éditeur › Comptes et équipe | Tant que le mot de passe d'un compte | `module-01-socle.md` ; `module-02-inscription-et-connexion.md` | L07 ; L12 | action, écran ou geste |
| 2 | Décisions de l'éditeur › Comptes et équipe | Une demande de création répétée après une réponse | `tests-generaux.md` ; `module-01-socle.md` | L12 | concurrence |
| 2 | Décisions de l'éditeur › Comptes et équipe | Accès perdu : il se redonne par le | `module-01-socle.md` ; `module-02-inscription-et-connexion.md` | L07 ; L12 | action |
| 3 | Décisions de l'éditeur › Comptes et équipe | La personne présente tape elle-même son nouveau mot | `module-01-socle.md` ; `module-02-inscription-et-connexion.md` | L07 ; L12 | action, écran ou geste |
| 3 | Décisions de l'éditeur › Comptes et équipe | Chaque renouvellement ferme toutes les sessions du compte, | `module-01-socle.md` ; `module-02-inscription-et-connexion.md` | L07 ; L12 | action, écran ou geste |
| 3 | Décisions de l'éditeur › Comptes et équipe | Personne ne redonne l'accès du propriétaire : il | `module-01-socle.md` ; `module-02-inscription-et-connexion.md` | L07 ; L12 | action |
| 2 | Décisions de l'éditeur › Comptes et équipe | Les comptes d'un établissement cédé ou fermé définitivement | `module-01-socle.md` | L12 | action |
| 2 | Décisions de l'éditeur › Comptes et équipe | L'historique garde le nom de chaque personne tel | `module-01-socle.md` | L04 | action |
| 2 | Décisions de l'éditeur › Comptes et équipe | Ventes : chaque vente enregistre l'établissement où elle | `module-06-ventes-et-caisse.md` | L21 | base |
| 2 | Décisions de l'éditeur › Comptes et équipe | Caisse : un compte autorisé à vendre n'encaisse | `module-06-ventes-et-caisse.md` | L22 ; L24 | action, concurrence |
| 2 | Décisions de l'éditeur › Comptes et équipe | Un e-mail demandé par une personne ne part | `module-01-socle.md` ; `module-07-devis-et-envois.md` | L08 ; L27 | action |
| 2 | Décisions de l'éditeur › Comptes et équipe | « Rôle et autorisations » et « Modifier | `module-01-socle.md` | L12 | action, écran ou geste |
| 2 | Décisions de l'éditeur › Comptes et équipe | Gestes réservés au propriétaire : connecter la plateforme | `module-01-socle.md` ; `module-09-facture-electronique.md` | L05 ; L12 ; L38 | action |
| 2 | Décisions de l'éditeur › Comptes et équipe | Transmission de la propriété : le propriétaire la | `module-01-socle.md` | L12 | action |
| 3 | Décisions de l'éditeur › Comptes et équipe | Elle attend que toutes les caisses personnelles du | `module-01-socle.md` | L12 | action |
| 3 | Décisions de l'éditeur › Comptes et équipe | Un lien part à cette adresse, valable 24 | `module-01-socle.md` | L12 | action |
| 3 | Décisions de l'éditeur › Comptes et équipe | Personne ne devient propriétaire avec un mot de | `module-01-socle.md` | L12 | action |
| 3 | Décisions de l'éditeur › Comptes et équipe | « Transmettre la propriété » ne se montre | `module-01-socle.md` | L12 | action, écran ou geste |
| 3 | Décisions de l'éditeur › Comptes et équipe | L'ancien propriétaire devient administrateur, avec toutes les autorisations | `module-01-socle.md` | L12 | action |
| 2 | Décisions de l'éditeur › Comptes et équipe | Attestations : signer les attestations dans l'application reste | `module-01-socle.md` ; `module-06-ventes-et-caisse.md` | L12 ; L26 | action |

## `demonstration.md`

| Niv. | Section | Extrait | Cahier des tests | Lots | Sorte |
| --- | --- | --- | --- | --- | --- |
| 1 | Façon de travailler | Montrer PILIQI qui tourne : seulement à la | — | — | aucun test : règle d'organisation du travail, que suit Claude ; aucun code de PILIQI ne la porte (qui voit la maquette et quand) |
| 1 | Façon de travailler | La maquette de travail (branche `claude/sauvegarde-maquette-cahier`, publiée à | — | — | aucun test : règle d'organisation du travail, que suit Claude ; aucun code de PILIQI ne la porte (qui voit la maquette et quand) |
| 1 | Décisions de l'éditeur | La démonstration de PILIQI est sa maquette, pour | `module-19-ecrans-communs.md` | L88 | général |
| 2 | Décisions de l'éditeur › La démonstration de PILIQI est sa … | elle remplace le site de démonstration (copies, bases | `tests-generaux.md` | L01 | général |
| 2 | Décisions de l'éditeur › La démonstration de PILIQI est sa … | le premier lot du code supprime ce site | `tests-generaux.md` | L01 | général |
| 1 | Décisions de l'éditeur | Elle est ouverte à tout visiteur, sans inscription, | `module-19-ecrans-communs.md` | L88 | général |
| 1 | Décisions de l'éditeur | Elle ne montre que ce que PILIQI fait | `module-19-ecrans-communs.md` | L88 | général |
| 2 | Décisions de l'éditeur › Elle ne montre que ce que … | elle se construit depuis la version de la | `module-19-ecrans-communs.md` | L88 | général |
| 2 | Décisions de l'éditeur › Elle ne montre que ce que … | la maquette de travail, plus avancée, reste privée | `module-19-ecrans-communs.md` | L88 | général |
| 2 | Décisions de l'éditeur › Elle ne montre que ce que … | elle n'a ni les annotations de travail (menus | `module-19-ecrans-communs.md` | L88 | général |
| 2 | Décisions de l'éditeur › Elle ne montre que ce que … | elle garde ce qui n'existe que pour la | — | — | aucun test : règle de la seule maquette ; ses tests sont ceux de maquette/run-all.sh |
| 1 | Décisions de l'éditeur | Ses règles sont celles de PILIQI : chaque | `tests-generaux.md` ; `module-01-socle.md` | L01 | calcul |
| 1 | Décisions de l'éditeur | Sa base est dans le navigateur (décision du | — | — | aucun test : règle de la seule maquette ; ses tests sont ceux de maquette/run-all.sh |
| 2 | Décisions de l'éditeur › Sa base est dans le navigateur … | Ses tables sont celles de la base de | `tests-generaux.md` ; `module-01-socle.md` | L03 | base |
| 2 | Décisions de l'éditeur › Sa base est dans le navigateur … | Aucun écran ne lit une table directement : | — | — | aucun test : règle de la seule maquette ; ses tests sont ceux de maquette/run-all.sh |
| 2 | Décisions de l'éditeur › Sa base est dans le navigateur … | Les règles de la base (clés composées, unicités | — | — | aucun test : règle de la seule maquette ; ses tests sont ceux de maquette/run-all.sh |
| 2 | Décisions de l'éditeur › Sa base est dans le navigateur … | Les autorisations sont celles de PILIQI, compte par | — | — | aucun test : règle de la seule maquette ; ses tests sont ceux de maquette/run-all.sh |
| 2 | Décisions de l'éditeur › Sa base est dans le navigateur … | Chaque geste qui enregistre passe par une seule | — | — | aucun test : règle de la seule maquette ; ses tests sont ceux de maquette/run-all.sh |
| 2 | Décisions de l'éditeur › Sa base est dans le navigateur … | Les tables vivent en mémoire et s'enregistrent dans | — | — | aucun test : règle de la seule maquette ; ses tests sont ceux de maquette/run-all.sh |
| 2 | Décisions de l'éditeur › Sa base est dans le navigateur … | Ce que la maquette ne prouve pas (le | `tests-generaux.md` | L03 ; L20 ; CT1 | général |
| 1 | Décisions de l'éditeur | Tout se passe dans le navigateur du visiteur | `module-19-ecrans-communs.md` | L88 | général |
| 2 | Décisions de l'éditeur › Tout se passe dans le navigateur … | après le chargement de la page, rien ne | `module-19-ecrans-communs.md` | L88 | général |
| 2 | Décisions de l'éditeur › Tout se passe dans le navigateur … | sa base reste dans le stockage du navigateur | `module-19-ecrans-communs.md` | L88 | général |
| 2 | Décisions de l'éditeur › Tout se passe dans le navigateur … | aucune mesure d'audience, aucun traceur, aucune ressource d'un | `module-19-ecrans-communs.md` | L88 | général |
| 1 | Décisions de l'éditeur | Elle est servie comme un fichier statique, sur | `module-19-ecrans-communs.md` | L88 | général |
| 1 | Décisions de l'éditeur | Données : | — | — | aucun test : règle de la seule maquette ; ses tests sont ceux de maquette/run-all.sh (données fictives de la démonstration) |
| 2 | Décisions de l'éditeur › Données : | sociétés, personnes, clients et fournisseurs entièrement fictifs, aux | — | — | aucun test : règle de la seule maquette ; ses tests sont ceux de maquette/run-all.sh (données fictives de la démonstration) |
| 2 | Décisions de l'éditeur › Données : | aucun numéro n'appartient à une vraie entreprise ni | — | — | aucun test : règle de la seule maquette ; ses tests sont ceux de maquette/run-all.sh (données fictives de la démonstration) |
| 2 | Décisions de l'éditeur › Données : | les données se datent par rapport au jour | — | — | aucun test : règle de la seule maquette ; ses tests sont ceux de maquette/run-all.sh (données fictives de la démonstration) |
| 1 | Décisions de l'éditeur | Chaque document qu'elle produit (PDF, Factur-X, export, archive) | `module-19-ecrans-communs.md` | L88 | général |
| 1 | Décisions de l'éditeur | Ses calculs écrivent les cas de référence que | `tests-generaux.md` ; `module-01-socle.md` | L01 | calcul |

## `developpement.md`

| Niv. | Section | Extrait | Cahier des tests | Lots | Sorte |
| --- | --- | --- | --- | --- | --- |
| 1 | Développement : toujours repartir de zéro | Le logiciel est encore en développement et aucune | — | — | aucun test : règle de méthode de développement, que suit Claude ; aucun code de PILIQI ne la porte (aucune donnée réelle, tout codé comme pour la production) |
| 1 | Développement : toujours repartir de zéro | Chaque table est définie par UNE seule migration | `tests-generaux.md` | L03 | général |
| 1 | Développement : toujours repartir de zéro | Il n'y a qu'une version du logiciel ; | `tests-generaux.md` | L01 | général |
| 1 | Développement : toujours repartir de zéro | Aucun code, cast, règle de validation, commentaire ou | — | — | aucun test : règle de méthode de développement, que suit Claude ; aucun code de PILIQI ne la porte (rien pour des données d'avant un changement) |
| 1 | Développement : toujours repartir de zéro | À chaque modification ou ajout, si le code | — | — | aucun test : règle de méthode de développement, que suit Claude ; aucun code de PILIQI ne la porte (réécrire plus simple) |
| 1 | Développement : toujours repartir de zéro | Seulement une fois le logiciel en production, on | — | — | aucun test : règle de méthode de développement, que suit Claude ; aucun code de PILIQI ne la porte (compatibilité seulement après la mise en production) |
| 1 | Détail des points 6 et 7 du protocole de rigueur | Semis : le premier lot du code retire | `tests-generaux.md` | L01 | général |
| 1 | Détail des points 6 et 7 du protocole de rigueur | La vérification de l'isolation de toute la base | `tests-generaux.md` | L03 ; CT1 | général |
| 1 | Détail des points 6 et 7 du protocole de rigueur | Types : un type se donne par le | `tests-generaux.md` | L01 | général |
| 1 | Sécurité | Principes de sécurité (décision du 02/10/2026), que suivent | — | — | aucun test : principe de sécurité, que suivent chaque lot et chaque relecture ; les règles qui l'appliquent ont leurs tests dans leur thème |
| 2 | Sécurité › Principes de sécurité (décision du 02/10/2026), … | aucune clé, aucun secret, aucun mot de passe | — | — | aucun test : principe de sécurité, que suivent chaque lot et chaque relecture ; les règles qui l'appliquent ont leurs tests dans leur thème |
| 2 | Sécurité › Principes de sécurité (décision du 02/10/2026), … | aucun mot de passe, jeton, secret, donnée bancaire | — | — | aucun test : principe de sécurité, que suivent chaque lot et chaque relecture ; les règles qui l'appliquent ont leurs tests dans leur thème |
| 2 | Sécurité › Principes de sécurité (décision du 02/10/2026), … | le cache respecte toujours la société et l'établissement | — | — | aucun test : principe de sécurité, que suivent chaque lot et chaque relecture ; les règles qui l'appliquent ont leurs tests dans leur thème |
| 2 | Sécurité › Principes de sécurité (décision du 02/10/2026), … | aucun fichier ne s'ouvre au seul fait de | — | — | aucun test : principe de sécurité, que suivent chaque lot et chaque relecture ; les règles qui l'appliquent ont leurs tests dans leur thème |
| 2 | Sécurité › Principes de sécurité (décision du 02/10/2026), … | l'absence de doublon ne repose jamais sur le | — | — | aucun test : principe de sécurité, que suivent chaque lot et chaque relecture ; les règles qui l'appliquent ont leurs tests dans leur thème |
| 2 | Sécurité › Principes de sécurité (décision du 02/10/2026), … | l'éditeur n'accède aux données métier d'une société que | — | — | aucun test : principe de sécurité, que suivent chaque lot et chaque relecture ; les règles qui l'appliquent ont leurs tests dans leur thème |
| 2 | Sécurité › Principes de sécurité (décision du 02/10/2026), … | les documents soumis à une obligation légale de | — | — | aucun test : principe de sécurité, que suivent chaque lot et chaque relecture ; les règles qui l'appliquent ont leurs tests dans leur thème |

## `documents-de-vente.md`

| Niv. | Section | Extrait | Cahier des tests | Lots | Sorte |
| --- | --- | --- | --- | --- | --- |
| 1 | Décisions de l'éditeur | Documents de vente : une facture émise ne | `module-06-ventes-et-caisse.md` | L21 ; L23 | base |
| 2 | Décisions de l'éditeur › Documents de vente | Le client (nom, adresse, identifiants) et son type | `module-06-ventes-et-caisse.md` | L21 | action |
| 2 | Décisions de l'éditeur › Documents de vente | Échéance = date d'émission + délai du client, | `module-06-ventes-et-caisse.md` | L21 | action |
| 2 | Décisions de l'éditeur › Documents de vente | Une facture brouillon n'a pas de numéro : | `module-06-ventes-et-caisse.md` | L21 | action |
| 2 | Décisions de l'éditeur › Documents de vente | Date de la livraison ou de la prestation : | `module-06-ventes-et-caisse.md` | L21 | action |
| 3 | Décisions de l'éditeur › Documents de vente | Une facture ou un ticket fait hors de la caisse la | `module-06-ventes-et-caisse.md` | L21 | action |
| 3 | Décisions de l'éditeur › Documents de vente | Elle est saisie à côté de la nature | `module-06-ventes-et-caisse.md` | L21 | action |
| 3 | Décisions de l'éditeur › Documents de vente | Une facture rectificative imprime toujours celle de la | `module-06-ventes-et-caisse.md` | L21 | action |
| 3 | Décisions de l'éditeur › Documents de vente | Un devis peut noter une date prévue, qu'il | `module-06-ventes-et-caisse.md` ; `module-07-devis-et-envois.md` | L21 ; L25 | action |
| 2 | Décisions de l'éditeur › Documents de vente | Facture à un professionnel : | `module-06-ventes-et-caisse.md` | L21 | action |
| 3 | Décisions de l'éditeur › Documents de vente | Elle exige l'identité légale complète de la société | `module-06-ventes-et-caisse.md` | L21 | action |
| 3 | Décisions de l'éditeur › Documents de vente | Elle porte les mentions réglables : pénalités de | `module-06-ventes-et-caisse.md` | L21 | calcul |
| 2 | Décisions de l'éditeur › Documents de vente | Identité imprimée : | `module-06-ventes-et-caisse.md` | L21 | action |
| 3 | Décisions de l'éditeur › Documents de vente | L'assurance professionnelle de la société (assureur ou garant | `module-06-ventes-et-caisse.md` | L21 | action |
| 3 | Décisions de l'éditeur › Documents de vente | Le capital social est imprimé quand il est | `module-06-ventes-et-caisse.md` | L21 | action |
| 3 | Décisions de l'éditeur › Documents de vente | La dénomination d'un entrepreneur individuel, sans capital, porte | `module-06-ventes-et-caisse.md` | L21 | action |
| 3 | Décisions de l'éditeur › Documents de vente | L'adresse du siège n'est pas répétée quand elle | `module-06-ventes-et-caisse.md` | L21 | action |
| 2 | Décisions de l'éditeur › Documents de vente | PDF d'une facture, d'un ticket, d'un avoir ou | `module-06-ventes-et-caisse.md` | L21 | action |
| 3 | Décisions de l'éditeur › Documents de vente | Une vraie page A4 en portrait, jamais réduite, | `module-06-ventes-et-caisse.md` | L21 | action, écran ou geste |
| 3 | Décisions de l'éditeur › Documents de vente | En tête, l'établissement qui vend (nom, adresse, SIRET, | `module-06-ventes-et-caisse.md` | L21 | action, écran ou geste |
| 3 | Décisions de l'éditeur › Documents de vente | Chaque ligne porte la référence du produit, entière | `module-06-ventes-et-caisse.md` | L21 | action |
| 3 | Décisions de l'éditeur › Documents de vente | Modèle M6-b : sous l'en-tête, le client et | `module-06-ventes-et-caisse.md` | L21 | action |
| 3 | Décisions de l'éditeur › Documents de vente | Toute facture, tout avoir sur facture et tout | `module-06-ventes-et-caisse.md` | L21 | calcul, écran ou geste |
| 3 | Décisions de l'éditeur › Documents de vente | Un ticket, un avoir sur ticket, une facture, | `module-06-ventes-et-caisse.md` | L21 | calcul, écran ou geste |
| 3 | Décisions de l'éditeur › Documents de vente | À Saint-Martin, tout document, ticket compris, suit le | `module-06-ventes-et-caisse.md` ; `module-08-activites-des-etablissements.md` | L21 ; L31 | action |
| 3 | Décisions de l'éditeur › Documents de vente | Tous montrent en bas, à gauche, le récapitulatif | `module-06-ventes-et-caisse.md` | L21 | calcul, écran ou geste |
| 4 | Décisions de l'éditeur › Documents de vente | Les lignes sur la marge y ont leur | `module-06-ventes-et-caisse.md` ; `module-12-livre-de-police.md` | L21 ; L43 | action |
| 4 | Décisions de l'éditeur › Documents de vente | Les débours et la taxe de séjour y | `module-06-ventes-et-caisse.md` ; `module-08-activites-des-etablissements.md` | L21 ; L31 | action |
| 3 | Décisions de l'éditeur › Documents de vente | Le PU HT s'imprime comme partout, celui d'un | `module-06-ventes-et-caisse.md` | L21 | calcul |
| 3 | Décisions de l'éditeur › Documents de vente | La note de calcul imprimée sous les lignes | `module-06-ventes-et-caisse.md` | L21 | base, calcul, écran ou geste |
| 2 | Décisions de l'éditeur › Documents de vente | Ligne vendue sur la marge (voir « Prix | `module-06-ventes-et-caisse.md` ; `module-12-livre-de-police.md` | L21 ; L43 | action |
| 3 | Décisions de l'éditeur › Documents de vente | Aucun document que voit le client (ticket, facture, | `module-06-ventes-et-caisse.md` ; `module-12-livre-de-police.md` | L21 ; L43 | action |
| 3 | Décisions de l'éditeur › Documents de vente | Sur un document qui montre le PU HT | `module-06-ventes-et-caisse.md` ; `module-12-livre-de-police.md` | L21 ; L43 | action |
| 3 | Décisions de l'éditeur › Documents de vente | Tout document qui porte une ligne sur la | `module-06-ventes-et-caisse.md` ; `module-12-livre-de-police.md` | L21 ; L43 | action |
| 2 | Décisions de l'éditeur › Documents de vente | Mentions de TVA : | `module-06-ventes-et-caisse.md` | L21 | action |
| 3 | Décisions de l'éditeur › Documents de vente | Les mentions qui citent un fondement de TVA | `module-06-ventes-et-caisse.md` | L21 | action |
| 4 | Décisions de l'éditeur › Documents de vente | franchise en base : « TVA non applicable, | `module-06-ventes-et-caisse.md` | L21 | base |
| 4 | Décisions de l'éditeur › Documents de vente | remboursement forfaitaire agricole : « TVA non applicable, | `module-06-ventes-et-caisse.md` | L21 | action |
| 4 | Décisions de l'éditeur › Documents de vente | export vers un territoire tiers : « Exonération | `module-06-ventes-et-caisse.md` | L21 | action |
| 4 | Décisions de l'éditeur › Documents de vente | livraison intracommunautaire : « Exonération de TVA, art. | `module-06-ventes-et-caisse.md` | L21 | action |
| 4 | Décisions de l'éditeur › Documents de vente | livraison vers un autre territoire français (métropole, Guadeloupe | `module-06-ventes-et-caisse.md` | L21 | action |
| 4 | Décisions de l'éditeur › Documents de vente | prestation à un professionnel établi dans un territoire tiers | `module-06-ventes-et-caisse.md` | L21 | action |
| 4 | Décisions de l'éditeur › Documents de vente | prestation à un professionnel de l'UE : « | `module-06-ventes-et-caisse.md` | L21 | action |
| 4 | Décisions de l'éditeur › Documents de vente | ligne exonérée par un motif déclaré par la | `module-06-ventes-et-caisse.md` | L21 | action |
| 4 | Décisions de l'éditeur › Documents de vente | établissement hors des territoires de la TVA (Guyane, | `module-06-ventes-et-caisse.md` | L21 | action |
| 4 | Décisions de l'éditeur › Documents de vente | prestation à un professionnel établi dans un territoire de | `module-06-ventes-et-caisse.md` | L21 | action |
| 4 | Décisions de l'éditeur › Documents de vente | sous-traitance de travaux de construction en autoliquidation, dans | `module-06-ventes-et-caisse.md` ; `module-08-activites-des-etablissements.md` | L21 ; L32 | action |
| 3 | Décisions de l'éditeur › Documents de vente | Les règles de forme et de mentions des | `module-06-ventes-et-caisse.md` | L21 | action |
| 3 | Décisions de l'éditeur › Documents de vente | Le code de commerce, mentions de L. 441-9 | `module-06-ventes-et-caisse.md` | L21 | action |
| 3 | Décisions de l'éditeur › Documents de vente | Les aides et les messages citent l'article du | `module-06-ventes-et-caisse.md` | L21 | action |
| 3 | Décisions de l'éditeur › Documents de vente | La catégorie de l'opération (livraisons de biens, prestations | `module-06-ventes-et-caisse.md` | L21 | action |
| 3 | Décisions de l'éditeur › Documents de vente | Une facture, un ticket ou un avoir qui | `module-06-ventes-et-caisse.md` ; `module-10-charges-et-tva.md` | L21 ; L35 | action |
| 2 | Décisions de l'éditeur › Documents de vente | Saint-Martin (décision du 08/12/2026) : | `module-06-ventes-et-caisse.md` | L21 | action |
| 3 | Décisions de l'éditeur › Documents de vente | Chaque document porte le numéro d'identification TGCA de | `module-06-ventes-et-caisse.md` | L21 | action |
| 3 | Décisions de l'éditeur › Documents de vente | Le ticket est la facture simplifiée de l'art. | `module-06-ventes-et-caisse.md` | L21 | action |
| 3 | Décisions de l'éditeur › Documents de vente | Chaque ligne sans TGCA imprime la mention de | `module-06-ventes-et-caisse.md` | L21 | action |
| 3 | Décisions de l'éditeur › Documents de vente | Tant que PILIQI ne signe pas ses PDF, | `module-06-ventes-et-caisse.md` | L21 | action |
| 2 | Décisions de l'éditeur › Documents de vente | Émission et règlements : | `module-06-ventes-et-caisse.md` | L21 ; L22 | action |
| 3 | Décisions de l'éditeur › Documents de vente | Une facture ou un ticket fait hors de la caisse s'émet | `module-06-ventes-et-caisse.md` | L21 ; L22 | action |
| 3 | Décisions de l'éditeur › Documents de vente | Les règlements reçus à l'émission s'impriment par mode | `module-06-ventes-et-caisse.md` | L21 ; L22 | calcul |
| 3 | Décisions de l'éditeur › Documents de vente | Une vente à un particulier réglée en entier | `module-06-ventes-et-caisse.md` | L21 ; L22 | action |
| 3 | Décisions de l'éditeur › Documents de vente | Les paiements reçus ensuite restent sur la fiche. | `module-06-ventes-et-caisse.md` | L21 ; L22 | action |
| 2 | Décisions de l'éditeur › Documents de vente | Acomptes : | `module-06-ventes-et-caisse.md` | L21 ; L22 | action |
| 3 | Décisions de l'éditeur › Documents de vente | Tout acompte reçu avant la facture s'enregistre, dans | `module-06-ventes-et-caisse.md` | L21 ; L22 | action |
| 3 | Décisions de l'éditeur › Documents de vente | Il donne une facture d'acompte à un professionnel | `module-06-ventes-et-caisse.md` | L21 ; L22 | action |
| 3 | Décisions de l'éditeur › Documents de vente | La facture d'acompte prend la série des factures | `module-06-ventes-et-caisse.md` | L21 ; L22 | action |
| 3 | Décisions de l'éditeur › Documents de vente | L'une et l'autre sont datées du jour de | `module-06-ventes-et-caisse.md` | L21 ; L22 | action |
| 3 | Décisions de l'éditeur › Documents de vente | La facture finale porte toutes ses lignes et | `module-06-ventes-et-caisse.md` | L21 ; L22 | action |
| 2 | Décisions de l'éditeur › Documents de vente | Devis, états : | `module-07-devis-et-envois.md` | L25 | action |
| 3 | Décisions de l'éditeur › Documents de vente | Seul un devis brouillon jamais numéroté se supprime. | `module-07-devis-et-envois.md` | L25 | action |
| 3 | Décisions de l'éditeur › Documents de vente | Un devis brouillon dont la validité est déjà | `module-07-devis-et-envois.md` | L25 | action |
| 3 | Décisions de l'éditeur › Documents de vente | Un devis n'accepte ni une date de validité | `module-07-devis-et-envois.md` | L25 | action |
| 3 | Décisions de l'éditeur › Documents de vente | Un devis envoyé dont la validité est dépassée | `module-07-devis-et-envois.md` | L25 | action |
| 3 | Décisions de l'éditeur › Documents de vente | Un devis repassé en brouillon perd sa date | `module-07-devis-et-envois.md` | L25 | action |
| 3 | Décisions de l'éditeur › Documents de vente | Modifier un devis envoyé ou accepté le repasse | `module-07-devis-et-envois.md` | L25 | action |
| 3 | Décisions de l'éditeur › Documents de vente | Un devis refusé ou expiré ne s'envoie plus. | `module-07-devis-et-envois.md` | L25 | action |
| 2 | Décisions de l'éditeur › Documents de vente | Réponse du client à un devis envoyé : | `module-07-devis-et-envois.md` | L25 ; L27 | action |
| 3 | Décisions de l'éditeur › Documents de vente | Par un lien secret propre à cet envoi, | `module-07-devis-et-envois.md` | L25 ; L27 | action |
| 3 | Décisions de l'éditeur › Documents de vente | Il y lit le devis en entier, avec | `module-07-devis-et-envois.md` | L25 ; L27 | action |
| 3 | Décisions de l'éditeur › Documents de vente | Il l'accepte en tapant son nom et en | `module-07-devis-et-envois.md` | L25 ; L27 | action |
| 3 | Décisions de l'éditeur › Documents de vente | Un second envoi du formulaire d'acceptation ou de | `module-07-devis-et-envois.md` | L25 | concurrence |
| 3 | Décisions de l'éditeur › Documents de vente | Après une acceptation, le même lien ne montre | `module-07-devis-et-envois.md` | L25 ; L27 | action |
| 3 | Décisions de l'éditeur › Documents de vente | Le cadre « Bon pour accord » du | `module-07-devis-et-envois.md` | L25 ; L27 | action |
| 3 | Décisions de l'éditeur › Documents de vente | L'e-mail d'un envoi dont le lien ne vaut | `module-07-devis-et-envois.md` | L25 ; L27 | action |
| 3 | Décisions de l'éditeur › Documents de vente | À un particulier, la page du lien et | `module-07-devis-et-envois.md` | L25 ; L27 | action |
| 3 | Décisions de l'éditeur › Documents de vente | La conversion en facture reste un geste de | `module-07-devis-et-envois.md` | L25 ; L27 | action |
| 3 | Décisions de l'éditeur › Documents de vente | Le client ne paie jamais un devis en | `module-07-devis-et-envois.md` | L25 ; L82 | action |
| 2 | Décisions de l'éditeur › Documents de vente | Devis de dépannage, réparation ou entretien à domicile | `module-07-devis-et-envois.md` | L25 | action |
| 3 | Décisions de l'éditeur › Documents de vente | Un établissement peut cocher dans ses paramètres (« | `module-07-devis-et-envois.md` | L25 | action |
| 3 | Décisions de l'éditeur › Documents de vente | Chaque devis à un particulier porte alors : | `module-07-devis-et-envois.md` | L25 | action |
| 3 | Décisions de l'éditeur › Documents de vente | Un devis marqué « signé chez le client | `module-07-devis-et-envois.md` | L25 | action |
| 3 | Décisions de l'éditeur › Documents de vente | Le lieu s'imprime une ligne par ligne saisie. | `module-07-devis-et-envois.md` | L25 | action |
| 3 | Décisions de l'éditeur › Documents de vente | Le réglage et le prix se figent à | `module-07-devis-et-envois.md` | L25 | action |
| 3 | Décisions de l'éditeur › Documents de vente | Rien de tout cela ne vaut pour un | `module-07-devis-et-envois.md` | L25 | action |
| 2 | Décisions de l'éditeur › Documents de vente | Transformation d'un devis accepté : | `module-07-devis-et-envois.md` | L25 | action, concurrence |
| 3 | Décisions de l'éditeur › Documents de vente | Un devis accepté se transforme en facture, une | `module-07-devis-et-envois.md` | L25 | action, concurrence |
| 3 | Décisions de l'éditeur › Documents de vente | Le devis accepté d'un chantier se facture, lui, | `module-07-devis-et-envois.md` ; `module-08-activites-des-etablissements.md` | L25 ; L32 | action |
| 3 | Décisions de l'éditeur › Documents de vente | Un devis ne réserve aucun stock : ses | `module-06-ventes-et-caisse.md` ; `module-07-devis-et-envois.md` | L24 ; L25 | action |
| 2 | Décisions de l'éditeur › Documents de vente | Transformer un ticket en facture (décision de Claude) | `module-06-ventes-et-caisse.md` | L21 ; L23 | action |
| 3 | Décisions de l'éditeur › Documents de vente | Un ticket entièrement payé, retrouvé par son numéro, | `module-06-ventes-et-caisse.md` | L21 ; L23 | calcul |
| 3 | Décisions de l'éditeur › Documents de vente | La facture est émise le jour du geste | `module-06-ventes-et-caisse.md` | L21 | action |
| 3 | Décisions de l'éditeur › Documents de vente | L'avoir d'annulation et la facture comptent pour la | `module-06-ventes-et-caisse.md` ; `module-10-charges-et-tva.md` | L21 ; L35 | action |
| 3 | Décisions de l'éditeur › Documents de vente | Dans l'e-reporting, l'avoir d'annulation entre dans les données | `module-06-ventes-et-caisse.md` ; `module-09-facture-electronique.md` | L21 ; L41 | action |
| 3 | Décisions de l'éditeur › Documents de vente | Le geste est refusé pour un ticket qui | `module-06-ventes-et-caisse.md` | L21 ; L23 | action |
| 3 | Décisions de l'éditeur › Documents de vente | Pour un client professionnel, à qui la société | `module-06-ventes-et-caisse.md` ; `module-09-facture-electronique.md` | L21 ; L39 | action |
| 2 | Décisions de l'éditeur › Documents de vente | Chantiers (établissement « Chantiers », décision du 08/12/2026) | `module-08-activites-des-etablissements.md` | L32 | action |
| 3 | Décisions de l'éditeur › Documents de vente | Un chantier réunit un client, une adresse et | `module-08-activites-des-etablissements.md` | L32 | action |
| 3 | Décisions de l'éditeur › Documents de vente | Une facture de situation est numérotée comme toute | `module-08-activites-des-etablissements.md` | L32 | action |
| 3 | Décisions de l'éditeur › Documents de vente | Un avoir sur une situation imprime, pour chaque | `module-08-activites-des-etablissements.md` | L32 | action |
| 3 | Décisions de l'éditeur › Documents de vente | Sa retenue de garantie s'imprime avec son taux, | `module-08-activites-des-etablissements.md` | L32 | action |
| 3 | Décisions de l'éditeur › Documents de vente | La mention par laquelle le client certifie les | `module-08-activites-des-etablissements.md` | L32 | action |
| 3 | Décisions de l'éditeur › Documents de vente | Les mentions d'assurance professionnelle y sont obligatoires (voir | `module-08-activites-des-etablissements.md` | L32 | action |
| 2 | Décisions de l'éditeur › Documents de vente | Autres lignes et notes : | `module-06-ventes-et-caisse.md` | L21 | action |
| 3 | Décisions de l'éditeur › Documents de vente | Une ligne « Débours » porte la référence | `module-06-ventes-et-caisse.md` ; `module-08-activites-des-etablissements.md` | L21 ; L31 | action |
| 3 | Décisions de l'éditeur › Documents de vente | La ligne « Taxe de séjour » d'un | `module-08-activites-des-etablissements.md` | L31 | action |
| 3 | Décisions de l'éditeur › Documents de vente | Le reçu d'indemnité d'un dépôt de garantie gardé | `module-08-activites-des-etablissements.md` | L33 | action |
| 3 | Décisions de l'éditeur › Documents de vente | À Saint-Barthélemy et à Saint-Pierre-et-Miquelon, le document d'hébergement | `module-08-activites-des-etablissements.md` | L31 | action |
| 3 | Décisions de l'éditeur › Documents de vente | Le ticket ou la facture de PILIQI vaut | `module-08-activites-des-etablissements.md` | L30 ; L31 | action |
| 2 | Décisions de l'éditeur › Documents de vente | Une ligne par produit : | `module-06-ventes-et-caisse.md` | L16 ; L21 ; L24 | action |
| 3 | Décisions de l'éditeur › Documents de vente | Un produit n'a qu'une ligne d'un ticket, d'une | `module-06-ventes-et-caisse.md` | L16 ; L21 ; L24 | action |
| 3 | Décisions de l'éditeur › Documents de vente | Une ligne qui porte une remise ou un | `module-06-ventes-et-caisse.md` | L16 ; L21 ; L24 | action |
| 3 | Décisions de l'éditeur › Documents de vente | Un service suit la même règle, sauf un | `module-06-ventes-et-caisse.md` | L16 ; L21 ; L24 | action |
| 3 | Décisions de l'éditeur › Documents de vente | Un produit d'occasion, unique, reste à la quantité | `module-12-livre-de-police.md` | L43 | action |
| 3 | Décisions de l'éditeur › Documents de vente | Aucun document ne s'enregistre avec deux lignes du | `module-06-ventes-et-caisse.md` | L16 ; L21 ; L24 | base |
| 3 | Décisions de l'éditeur › Documents de vente | Un avoir garde une ligne par ligne du | `module-06-ventes-et-caisse.md` | L23 | base |

## `ecrans.md`

| Niv. | Section | Extrait | Cahier des tests | Lots | Sorte |
| --- | --- | --- | --- | --- | --- |
| 1 | Façon de travailler | Images des écrans : pas de maquette. Claude | — | — | aucun test : règle de conception des écrans : l'éditeur accepte l'image, aucun test ne juge un dessin |
| 2 | Façon de travailler › Images des écrans | Exception : les 229 écrans de la maquette | — | — | aucun test : règle de conception des écrans : l'éditeur accepte l'image, aucun test ne juge un dessin |
| 2 | Façon de travailler › Images des écrans | Écrans nouveaux (décision du 08/12/2026) : tout écran | — | — | aucun test : règle de conception des écrans : l'éditeur accepte l'image, aucun test ne juge un dessin |
| 2 | Façon de travailler › Images des écrans | Ce qui n'est que de la démonstration dans | `tests-generaux.md` | L06 | général |
| 2 | Façon de travailler › Images des écrans | Le code des écrans ne commence que quand | — | — | aucun test : règle d'organisation du travail, que suit Claude ; aucun code de PILIQI ne la porte (le code des écrans attend la phrase de l'éditeur) |
| 1 | Décisions de l'éditeur | Écrans : une erreur métier s'affiche partout en | `tests-generaux.md` ; `module-01-socle.md` | L06 | écran ou geste |
| 2 | Décisions de l'éditeur › Écrans | Le champ en cours de frappe n'est jamais | `module-01-socle.md` ; `module-19-ecrans-communs.md` | L06 ; L86 | écran ou geste |
| 2 | Décisions de l'éditeur › Écrans | Un geste d'écran qui ne change que l'affichage | `tests-generaux.md` ; `module-01-socle.md` ; `module-19-ecrans-communs.md` | L06 ; L86 | écran ou geste |
| 2 | Décisions de l'éditeur › Écrans | Un geste qui change une préférence retenue en | `module-11-tableaux-de-bord.md` ; `module-19-ecrans-communs.md` | L29 ; L36 ; L86 | écran ou geste |
| 2 | Décisions de l'éditeur › Écrans | Seuls les gestes qui changent ce que la | `module-11-tableaux-de-bord.md` ; `module-19-ecrans-communs.md` | L29 ; L36 ; L86 | écran ou geste |
| 2 | Décisions de l'éditeur › Écrans | Afficher un écran ou proposer un geste n'écrit | `module-01-socle.md` ; `module-19-ecrans-communs.md` | L11 ; L86 | écran ou geste |
| 2 | Décisions de l'éditeur › Écrans | Après chaque enregistrement, l'écran revient à la liste | `module-01-socle.md` ; `module-19-ecrans-communs.md` | L06 ; L86 | écran ou geste |
| 2 | Décisions de l'éditeur › Écrans | Une liste charge les lignes de sa période, | `module-01-socle.md` ; `module-19-ecrans-communs.md` | L06 ; L86 | écran ou geste |
| 2 | Décisions de l'éditeur › Écrans | Les quantités de produits s'affichent et se saisissent | `tests-generaux.md` ; `module-01-socle.md` ; `module-19-ecrans-communs.md` | L06 ; L86 | écran ou geste |
| 2 | Décisions de l'éditeur › Écrans | Tout numéro de document affiché ouvre sa fiche | `module-19-ecrans-communs.md` | L86 | écran ou geste |
| 2 | Décisions de l'éditeur › Écrans | Sur un téléphone, les listes de l'établissement s'affichent | `module-19-ecrans-communs.md` | L86 | écran ou geste |
| 2 | Décisions de l'éditeur › Écrans | Une liste d'une fiche s'affiche en un seul | `module-19-ecrans-communs.md` | L86 | écran ou geste |
| 2 | Décisions de l'éditeur › Écrans | Une fenêtre de sélection en plein écran (« | `module-19-ecrans-communs.md` | L86 | écran ou geste |
| 2 | Décisions de l'éditeur › Écrans | Une fenêtre qui porte un formulaire de gestes | `module-01-socle.md` ; `module-19-ecrans-communs.md` | L12 ; L86 | écran ou geste |
| 2 | Décisions de l'éditeur › Écrans | Chaque page publique (inscription, connexion, mot de passe | `module-02-inscription-et-connexion.md` | L07 ; L09 | action, écran ou geste |
| 2 | Décisions de l'éditeur › Écrans | Toute fenêtre de tous les écrans se mène | `module-19-ecrans-communs.md` | L12 ; L86 | écran ou geste |
| 2 | Décisions de l'éditeur › Écrans | Un écran relit la fiche qu'il montre, par | `module-19-ecrans-communs.md` | L12 ; L86 | action, écran ou geste |
| 2 | Décisions de l'éditeur › Écrans | Un choix entre options (ronds ou cases) s'écrit | `module-01-socle.md` ; `module-19-ecrans-communs.md` | L11 ; L12 ; L86 | écran ou geste |
| 2 | Décisions de l'éditeur › Écrans | Une notification de la cloche arrivée pendant qu'une | `module-01-socle.md` ; `module-19-ecrans-communs.md` | L08 ; L86 | écran ou geste |
| 3 | Décisions de l'éditeur › Écrans | la carte glisse depuis le bord droit, en | `module-01-socle.md` ; `module-19-ecrans-communs.md` | L08 ; L86 | écran ou geste |
| 3 | Décisions de l'éditeur › Écrans | elle reste 8 secondes, ou tant que la | `module-01-socle.md` ; `module-19-ecrans-communs.md` | L08 ; L86 | écran ou geste |
| 3 | Décisions de l'éditeur › Écrans | une notification lue ou déjà montrée à ce | `module-01-socle.md` ; `module-19-ecrans-communs.md` | L08 ; L86 | écran ou geste |
| 3 | Décisions de l'éditeur › Écrans | la page regarde au rythme de la cloche | `module-01-socle.md` ; `module-19-ecrans-communs.md` | L08 ; L86 | écran ou geste |
| 3 | Décisions de l'éditeur › Écrans | la carte n'écrit rien sur la notification, que | `module-01-socle.md` ; `module-19-ecrans-communs.md` | L08 ; L86 | écran ou geste |
| 3 | Décisions de l'éditeur › Écrans | elle est annoncée aux lecteurs d'écran, et avec | `module-01-socle.md` ; `module-19-ecrans-communs.md` | L08 ; L86 | écran ou geste |
| 2 | Décisions de l'éditeur › Écrans | Aucune page ne charge rien d'un autre site | `tests-generaux.md` | L06 ; L87 | général |
| 2 | Décisions de l'éditeur › Écrans | Aucun formulaire ne part vers un autre site, | `tests-generaux.md` | L06 ; L87 | général |
| 2 | Décisions de l'éditeur › Écrans | Aucun écran n'utilise une classe de style absente | `tests-generaux.md` | L06 | général |
| 2 | Décisions de l'éditeur › Écrans | Le gris des écrans est le gris « | `tests-generaux.md` | L06 | général |
| 2 | Décisions de l'éditeur › Écrans | Chaque écran, chaque fenêtre, chaque menu déroulant ouvert, | `tests-generaux.md` ; `module-01-socle.md` ; `module-19-ecrans-communs.md` | L06 ; L86 | écran ou geste |
| 2 | Décisions de l'éditeur › Écrans | Tout se fait au clavier ; les montants | `module-19-ecrans-communs.md` | L86 | écran ou geste |
| 2 | Décisions de l'éditeur › Écrans | Une longue explication sous un champ devient une | `module-01-socle.md` ; `module-19-ecrans-communs.md` | L06 ; L86 | écran ou geste |
| 2 | Décisions de l'éditeur › Écrans | Ctrl K ouvre une palette des écrans permis | `module-01-socle.md` ; `module-19-ecrans-communs.md` | L06 ; L86 | écran ou geste |
| 2 | Décisions de l'éditeur › Écrans | Le menu et la palette d'un établissement ne | `module-01-socle.md` ; `module-19-ecrans-communs.md` | L06 ; L11 ; L86 | écran ou geste |
| 2 | Décisions de l'éditeur › Écrans | Un écran de l'espace courant que le compte | `tests-generaux.md` ; `module-01-socle.md` | L06 | écran ou geste |
| 3 | Décisions de l'éditeur › Écrans | Une page qui désigne une fiche absente, ou | `tests-generaux.md` ; `module-01-socle.md` | L06 | action, écran ou geste |
| 3 | Décisions de l'éditeur › Écrans | Dans le panneau d'un établissement, sur toute route, | `module-01-socle.md` | L06 | action, écran ou geste |
| 2 | Décisions de l'éditeur › Écrans | Un bouton suit la garde de son geste, | `tests-generaux.md` ; `module-01-socle.md` | L06 | action, écran ou geste |
| 2 | Décisions de l'éditeur › Écrans | Une erreur du code d'un écran affiche « | `module-01-socle.md` ; `module-19-ecrans-communs.md` | L06 ; L86 | action, écran ou geste |
| 2 | Décisions de l'éditeur › Écrans | Un message bref (toast) ne s'affiche qu'à la | `module-01-socle.md` ; `module-19-ecrans-communs.md` | L06 ; L86 | action, écran ou geste |
| 2 | Décisions de l'éditeur › Écrans | La version des règles fiscales s'affiche en bas | `module-01-socle.md` ; `module-19-ecrans-communs.md` | L06 ; L84 | écran ou geste |
| 2 | Décisions de l'éditeur › Écrans | Le menu de l'espace de la société ne | `module-01-socle.md` ; `module-19-ecrans-communs.md` | L06 ; L12 ; L86 | écran ou geste |

## `emails-audit-fichiers.md`

| Niv. | Section | Extrait | Cahier des tests | Lots | Sorte |
| --- | --- | --- | --- | --- | --- |
| 1 | Décisions de l'éditeur | E-mails : au plus 60 e-mails par heure | `module-01-socle.md` ; `module-07-devis-et-envois.md` | L08 ; L27 | action |
| 2 | Décisions de l'éditeur › E-mails | Les relances partent dans l'ordre, chacune pas avant | `module-01-socle.md` ; `module-07-devis-et-envois.md` | L08 ; L27 | action |
| 2 | Décisions de l'éditeur › E-mails | Les relances automatiques ne partent qu'aux clients professionnels, | `module-01-socle.md` ; `module-07-devis-et-envois.md` | L08 ; L27 | action |
| 2 | Décisions de l'éditeur › E-mails | Les alertes de stock bas ou négatif vont | `module-01-socle.md` ; `module-07-devis-et-envois.md` | L08 ; L27 | action |
| 2 | Décisions de l'éditeur › E-mails | Un envoi d'e-mail raté repart aussitôt, puis 30 | `module-01-socle.md` ; `module-07-devis-et-envois.md` | L08 ; L27 | action |
| 2 | Décisions de l'éditeur › E-mails | Le PDF d'une facture d'un établissement de Saint-Martin | `module-06-ventes-et-caisse.md` ; `module-07-devis-et-envois.md` | L21 ; L27 | action |
| 2 | Décisions de l'éditeur › E-mails | Les e-mails du cabinet suivent les mêmes plafonds | `module-01-socle.md` ; `module-13-cabinets.md` | L08 ; L47 | action |
| 2 | Décisions de l'éditeur › E-mails | L'adresse de collecte d'un dossier et la réception | — | — | aucun test : renvoi à un lot à part dont le service attend l'accord de l'éditeur ; rien à tester avant lui |
| 2 | Décisions de l'éditeur › E-mails | Les e-mails se vérifient aussi sur une vraie | — | — | aucun test : contrôle réel de l'envoi sur la boîte de test, fait de temps en temps et non à chaque envoi de la CI ; sa forme est une question à l'éditeur |
| 2 | Décisions de l'éditeur › E-mails | Ces envois réels se font de temps en | — | — | aucun test : contrôle réel de l'envoi sur la boîte de test, fait de temps en temps et non à chaque envoi de la CI ; sa forme est une question à l'éditeur |
| 1 | Décisions de l'éditeur | Journal d'audit : les opérations importantes (factures, paiements, | `module-01-socle.md` ; `module-13-cabinets.md` | L05 ; L51 | action |
| 2 | Décisions de l'éditeur › Journal d'audit | Il est en ajout seul, chaîné par établissement | `module-01-socle.md` ; `module-13-cabinets.md` | L05 ; L51 | base, action |
| 2 | Décisions de l'éditeur › Journal d'audit | Le journal d'audit inscrit aussi les écritures comptables, | `module-01-socle.md` ; `module-13-cabinets.md` | L05 ; L51 | base, action |
| 2 | Décisions de l'éditeur › Journal d'audit | Le journal d'audit du cabinet entier se consulte | `module-01-socle.md` ; `module-13-cabinets.md` | L05 ; L51 | base, action |
| 2 | Décisions de l'éditeur › Journal d'audit | Les échanges de chaque interface extérieure (date, contenu | `module-01-socle.md` ; `module-09-facture-electronique.md` ; `module-19-ecrans-communs.md` | L05 ; L38 ; L81 ; L82 | action |
| 2 | Décisions de l'éditeur › Journal d'audit | Chaque catégorie se conserve selon l'obligation légale qui | `module-01-socle.md` ; `module-19-ecrans-communs.md` | L05 ; L80 | action |
| 2 | Décisions de l'éditeur › Journal d'audit | L'adresse IP et le navigateur, du journal d'audit | `module-01-socle.md` ; `module-06-ventes-et-caisse.md` | L05 ; L20 | base |
| 2 | Décisions de l'éditeur › Journal d'audit | L'adresse IP des actions sensibles du cabinet (validation, | `module-13-cabinets.md` | L51 | action |
| 1 | Décisions de l'éditeur | Téléchargement des documents par période : dans chaque | `module-11-tableaux-de-bord.md` | L28 | action, écran ou geste |
| 2 | Décisions de l'éditeur › Téléchargement des documents par période | Les types sont : ventes, avoirs des clients, | `module-11-tableaux-de-bord.md` | L28 | action |
| 2 | Décisions de l'éditeur › Téléchargement des documents par période | Pour un micro-entrepreneur, PILIQI produit de lui-même, depuis | `module-11-tableaux-de-bord.md` | L28 | action |
| 2 | Décisions de l'éditeur › Téléchargement des documents par période | Les charges se choisissent par leur mois de | `module-10-charges-et-tva.md` ; `module-11-tableaux-de-bord.md` | L28 ; L34 | action |
| 3 | Décisions de l'éditeur › Téléchargement des documents par période | celles d'un établissement pour qui y voit les | `module-10-charges-et-tva.md` ; `module-11-tableaux-de-bord.md` | L28 ; L34 | action |
| 3 | Décisions de l'éditeur › Téléchargement des documents par période | celles de « Toute la société » pour | `module-10-charges-et-tva.md` ; `module-11-tableaux-de-bord.md` | L28 ; L34 | action |
| 2 | Décisions de l'éditeur › Téléchargement des documents par période | Les pièces des charges vont, telles qu'enregistrées, dans | `module-11-tableaux-de-bord.md` | L28 | action |
| 2 | Décisions de l'éditeur › Téléchargement des documents par période | La liste de ses téléchargements se relit d'elle-même | `module-11-tableaux-de-bord.md` | L28 | action |
| 2 | Décisions de l'éditeur › Téléchargement des documents par période | Le bouton du ZIP du mois de l'écran | `module-11-tableaux-de-bord.md` | L28 | action, écran ou geste |
| 2 | Décisions de l'éditeur › Téléchargement des documents par période | L'autorisation « télécharger les documents par période » | `module-11-tableaux-de-bord.md` | L28 | action |
| 2 | Décisions de l'éditeur › Téléchargement des documents par période | Chacun ne reçoit que les documents qu'il peut | `module-11-tableaux-de-bord.md` | L28 | action |
| 2 | Décisions de l'éditeur › Téléchargement des documents par période | Les originaux des pièces reçues entrent dans le | `module-11-tableaux-de-bord.md` | L28 | action |
| 1 | Décisions de l'éditeur | Exports : les éditions et les listes s'exportent | `tests-generaux.md` ; `module-10-charges-et-tva.md` ; `module-11-tableaux-de-bord.md` ; `module-16-production-comptable-1.md` | L28 ; L34 ; L59 | action |
| 2 | Décisions de l'éditeur › Exports | Tout CSV et tout tableur fait précéder d'une | `tests-generaux.md` | L28 ; L34 ; L59 | général |
| 2 | Décisions de l'éditeur › Exports | Chaque export s'inscrit au journal d'audit de la | `module-10-charges-et-tva.md` ; `module-11-tableaux-de-bord.md` ; `module-13-cabinets.md` ; `module-16-production-comptable-1.md` | L28 ; L34 ; L51 ; L59 | action |
| 2 | Décisions de l'éditeur › Exports | Le téléchargement de l'état de la TGCA (PDF | `module-10-charges-et-tva.md` | L35 | action |
| 1 | Décisions de l'éditeur | Fichiers reçus : toute pièce reçue, d'où qu'elle | `module-01-socle.md` ; `module-10-charges-et-tva.md` ; `module-15-echanges-et-mon-cabinet.md` ; `module-19-ecrans-communs.md` | L08 ; L34 ; L52 ; L79 ; L81 | action |
| 2 | Décisions de l'éditeur › Fichiers reçus | Type lu dans son contenu (PDF, JPEG ou | `module-01-socle.md` ; `module-10-charges-et-tva.md` ; `module-15-echanges-et-mon-cabinet.md` ; `module-19-ecrans-communs.md` | L08 ; L34 ; L52 ; L79 ; L81 | action |
| 2 | Décisions de l'éditeur › Fichiers reçus | Un HEIC (photo d'iPhone) s'accepte et se convertit | `module-01-socle.md` ; `module-10-charges-et-tva.md` ; `module-15-echanges-et-mon-cabinet.md` ; `module-19-ecrans-communs.md` | L08 ; L34 ; L52 ; L79 ; L81 | action |
| 2 | Décisions de l'éditeur › Fichiers reçus | Un PDF qui contient du JavaScript, un lancement | `module-01-socle.md` ; `module-10-charges-et-tva.md` ; `module-15-echanges-et-mon-cabinet.md` ; `module-19-ecrans-communs.md` | L08 ; L34 ; L52 ; L79 ; L81 | action |
| 2 | Décisions de l'éditeur › Fichiers reçus | Le fichier reçu se garde tel quel, octet | `module-01-socle.md` ; `module-10-charges-et-tva.md` ; `module-15-echanges-et-mon-cabinet.md` ; `module-19-ecrans-communs.md` | L08 ; L34 ; L52 ; L79 ; L81 | base, action |
| 3 | Décisions de l'éditeur › Fichiers reçus | Le propriétaire peut le télécharger. | `module-01-socle.md` ; `module-10-charges-et-tva.md` ; `module-15-echanges-et-mon-cabinet.md` ; `module-19-ecrans-communs.md` | L08 ; L34 ; L52 ; L79 ; L81 | action |
| 3 | Décisions de l'éditeur › Fichiers reçus | Une photo est décodée et réenregistrée sans ses | `module-01-socle.md` ; `module-10-charges-et-tva.md` ; `module-15-echanges-et-mon-cabinet.md` ; `module-19-ecrans-communs.md` | L08 ; L34 ; L52 ; L79 ; L81 | action |
| 3 | Décisions de l'éditeur › Fichiers reçus | Une photo de facture papier est aussi rangée | `module-01-socle.md` ; `module-10-charges-et-tva.md` ; `module-15-echanges-et-mon-cabinet.md` ; `module-19-ecrans-communs.md` | L08 ; L34 ; L52 ; L79 ; L81 | action |
| 2 | Décisions de l'éditeur › Fichiers reçus | Chaque fichier passe un antivirus (ClamAV sur le | `module-01-socle.md` ; `module-10-charges-et-tva.md` ; `module-15-echanges-et-mon-cabinet.md` ; `module-19-ecrans-communs.md` | L08 ; L34 ; L52 ; L79 ; L81 | action |
| 2 | Décisions de l'éditeur › Fichiers reçus | Une pièce reçue se télécharge toujours en pièce | `module-01-socle.md` ; `module-10-charges-et-tva.md` ; `module-15-echanges-et-mon-cabinet.md` ; `module-19-ecrans-communs.md` | L08 ; L34 ; L52 ; L79 ; L81 | action |
| 2 | Décisions de l'éditeur › Fichiers reçus | La lecture des pièces par reconnaissance de texte | — | — | aucun test : le service de reconnaissance de texte attend l'accord de l'éditeur ; aucun code avant lui |
| 2 | Décisions de l'éditeur › Fichiers reçus | Chaque refus s'inscrit au journal d'audit. | `module-01-socle.md` ; `module-10-charges-et-tva.md` ; `module-15-echanges-et-mon-cabinet.md` ; `module-19-ecrans-communs.md` | L08 ; L34 ; L52 ; L79 ; L81 | action |

## `facture-electronique.md`

| Niv. | Section | Extrait | Cahier des tests | Lots | Sorte |
| --- | --- | --- | --- | --- | --- |
| 1 | Décisions de l'éditeur | Facture électronique (SUPER PDP) : toute société, cabinet | `module-09-facture-electronique.md` | L38 | action |
| 2 | Décisions de l'éditeur › Facture électronique (SUPER PDP) | Toute société qui a au moins un établissement | `module-09-facture-electronique.md` | L38 ; L39 | action |
| 2 | Décisions de l'éditeur › Facture électronique (SUPER PDP) | Une société dont aucun établissement n'est dans un | `module-09-facture-electronique.md` | L38 | action |
| 2 | Décisions de l'éditeur › Facture électronique (SUPER PDP) | Le cabinet peut recevoir, pour ses dossiers non | `module-09-facture-electronique.md` ; `module-16-production-comptable-1.md` | L40 ; L56 | action |
| 2 | Décisions de l'éditeur › Facture électronique (SUPER PDP) | Attribution d'une facture reçue : | `module-09-facture-electronique.md` | L40 | action |
| 3 | Décisions de l'éditeur › Facture électronique (SUPER PDP) | elle est attribuée automatiquement à l'établissement que désignent | `module-09-facture-electronique.md` | L40 | action |
| 3 | Décisions de l'éditeur › Facture électronique (SUPER PDP) | seule une facture dont le destinataire exact est | `module-09-facture-electronique.md` | L40 | action |
| 3 | Décisions de l'éditeur › Facture électronique (SUPER PDP) | chaque établissement ne voit que les factures qui | `module-09-facture-electronique.md` | L40 | action |
| 3 | Décisions de l'éditeur › Facture électronique (SUPER PDP) | refuser ou contester une facture reçue : au | `module-09-facture-electronique.md` | L40 | action |
| 2 | Décisions de l'éditeur › Facture électronique (SUPER PDP) | Import d'une facture reçue : | `module-09-facture-electronique.md` | L40 | action |
| 3 | Décisions de l'éditeur › Facture électronique (SUPER PDP) | seule une facture reçue de marchandises, attribuée à | `module-09-facture-electronique.md` | L40 | action |
| 3 | Décisions de l'éditeur › Facture électronique (SUPER PDP) | ce brouillon prend ses totaux (HT, TVA et | `module-09-facture-electronique.md` | L40 | calcul |
| 3 | Décisions de l'éditeur › Facture électronique (SUPER PDP) | une facture reçue de frais (loyer, énergie, honoraires, | `module-09-facture-electronique.md` | L40 | action |
| 2 | Décisions de l'éditeur › Facture électronique (SUPER PDP) | Encaissement des services : | `module-09-facture-electronique.md` | L41 | action |
| 3 | Décisions de l'éditeur › Facture électronique (SUPER PDP) | le statut « encaissée » d'une facture de | `module-09-facture-electronique.md` | L41 | action |
| 3 | Décisions de l'éditeur › Facture électronique (SUPER PDP) | les paiements de particuliers pour des services, sans | `module-09-facture-electronique.md` | L41 | calcul |
| 3 | Décisions de l'éditeur › Facture électronique (SUPER PDP) | d'une vente qui mêle biens, services, débours ou | `module-09-facture-electronique.md` | L41 | action |
| 3 | Décisions de l'éditeur › Facture électronique (SUPER PDP) | chaque paiement, contre-passation, avoir et utilisation d'un crédit | `tests-generaux.md` ; `module-09-facture-electronique.md` | L41 | calcul |
| 3 | Décisions de l'éditeur › Facture électronique (SUPER PDP) | un crédit d'avoir utilisé compte comme un paiement | `module-09-facture-electronique.md` | L41 | action |
| 3 | Décisions de l'éditeur › Facture électronique (SUPER PDP) | le crédit d'un avoir qui s'impute sur ce | `module-09-facture-electronique.md` | L41 | action |
| 3 | Décisions de l'éditeur › Facture électronique (SUPER PDP) | quand le crédit d'un avoir qui annule une | `module-09-facture-electronique.md` | L41 | calcul |
| 3 | Décisions de l'éditeur › Facture électronique (SUPER PDP) | une vente émise sous l'option pour les débits, | `module-09-facture-electronique.md` | L41 | action |
| 3 | Décisions de l'éditeur › Facture électronique (SUPER PDP) | une prestation de services réglée par un crédit | `module-09-facture-electronique.md` | L41 | action |
| 3 | Décisions de l'éditeur › Facture électronique (SUPER PDP) | pour les ventes de PILIQI, la répartition entre | `tests-generaux.md` ; `module-09-facture-electronique.md` | L41 | calcul |
| 2 | Décisions de l'éditeur › Facture électronique (SUPER PDP) | Acomptes : une facture d'acompte se transmet comme | `module-09-facture-electronique.md` | L39 ; L41 | action |
| 2 | Décisions de l'éditeur › Facture électronique (SUPER PDP) | Les factures aux clients publics et aux professionnels | `module-09-facture-electronique.md` | L39 | action |
| 2 | Décisions de l'éditeur › Facture électronique (SUPER PDP) | Émission (décision de Claude) : PILIQI envoie la | `module-09-facture-electronique.md` | L39 | action |
| 2 | Décisions de l'éditeur › Facture électronique (SUPER PDP) | E-reporting des opérations internationales entre professionnels (`b2bint_invoices`, décision | `module-09-facture-electronique.md` | L41 | action |
| 3 | Décisions de l'éditeur › Facture électronique (SUPER PDP) | un client professionnel non établi en France (export, | `module-09-facture-electronique.md` | L41 | action |
| 3 | Décisions de l'éditeur › Facture électronique (SUPER PDP) | dans le sens « in » entrent seulement | `module-09-facture-electronique.md` | L41 | action |
| 2 | Décisions de l'éditeur › Facture électronique (SUPER PDP) | Le crédit d'avoir compte dans le montant déjà | `module-09-facture-electronique.md` | L39 | action |
| 2 | Décisions de l'éditeur › Facture électronique (SUPER PDP) | Une vente à 0 % se transmet avec | `module-09-facture-electronique.md` | L39 | calcul |
| 3 | Décisions de l'éditeur › Facture électronique (SUPER PDP) | l'export vers un territoire tiers et la livraison | `module-09-facture-electronique.md` | L39 | action |
| 3 | Décisions de l'éditeur › Facture électronique (SUPER PDP) | d'un établissement d'un territoire de la TVA vers | `module-09-facture-electronique.md` | L39 | action |
| 3 | Décisions de l'éditeur › Facture électronique (SUPER PDP) | la livraison intracommunautaire en K (VATEX-EU-IC) ; | `module-09-facture-electronique.md` | L39 | action |
| 3 | Décisions de l'éditeur › Facture électronique (SUPER PDP) | la prestation à un professionnel établi dans un | `module-09-facture-electronique.md` | L39 | action |
| 3 | Décisions de l'éditeur › Facture électronique (SUPER PDP) | la vente en franchise en base en E | `module-09-facture-electronique.md` | L39 | base |
| 3 | Décisions de l'éditeur › Facture électronique (SUPER PDP) | la sous-traitance de travaux de construction en autoliquidation, | `module-09-facture-electronique.md` | L39 | action |
| 3 | Décisions de l'éditeur › Facture électronique (SUPER PDP) | une ligne au taux nul de la liste | `module-09-facture-electronique.md` | L39 | calcul |
| 3 | Décisions de l'éditeur › Facture électronique (SUPER PDP) | une nature dont le motif n'a pas encore | `module-09-facture-electronique.md` | L39 | action |
| 2 | Décisions de l'éditeur › Facture électronique (SUPER PDP) | Hors du dispositif (décision du 08/12/2026) : | `module-09-facture-electronique.md` | L39 ; L41 | action |
| 3 | Décisions de l'éditeur › Facture électronique (SUPER PDP) | Une ligne exonérée par un motif des anciens | `module-09-facture-electronique.md` | L39 ; L41 | action |
| 3 | Décisions de l'éditeur › Facture électronique (SUPER PDP) | Un établissement de Guyane, de Mayotte, de Saint-Martin, | `module-09-facture-electronique.md` | L39 ; L41 | action |
| 3 | Décisions de l'éditeur › Facture électronique (SUPER PDP) | Les débours, la taxe de séjour et les | `module-09-facture-electronique.md` | L39 ; L41 | action |
| 2 | Décisions de l'éditeur › Facture électronique (SUPER PDP) | Une ligne d'article fabriqué ou préparé par l'entreprise | `module-09-facture-electronique.md` | L39 ; L41 | action |
| 2 | Décisions de l'éditeur › Facture électronique (SUPER PDP) | Une ligne sur la marge se transmet sans | `module-09-facture-electronique.md` ; `module-12-livre-de-police.md` | L39 ; L43 | action |
| 2 | Décisions de l'éditeur › Facture électronique (SUPER PDP) | Le code de date d'exigibilité de la TVA | `module-09-facture-electronique.md` | L39 | action |
| 2 | Décisions de l'éditeur › Facture électronique (SUPER PDP) | Les ventes aux particuliers sont déclarées par clôture | `module-09-facture-electronique.md` | L41 | action, écran ou geste |
| 2 | Décisions de l'éditeur › Facture électronique (SUPER PDP) | Une facture rejetée est redéposée sous le même | `module-09-facture-electronique.md` | L39 | action |
| 2 | Décisions de l'éditeur › Facture électronique (SUPER PDP) | Une transmission interrompue par une panne se reprend | `module-09-facture-electronique.md` | L39 | action, écran ou geste |

## `inscription-et-verification.md`

| Niv. | Section | Extrait | Cahier des tests | Lots | Sorte |
| --- | --- | --- | --- | --- | --- |
| 1 | Décisions de l'éditeur | Vérification de la société : un SIREN n'appartient | `module-02-inscription-et-connexion.md` | L09 | action |
| 2 | Décisions de l'éditeur › Vérification de la société | Une société s'inscrit avec son SIREN, son type | `module-02-inscription-et-connexion.md` | L09 | action |
| 2 | Décisions de l'éditeur › Vérification de la société | Refus à l'inscription, d'après la catégorie juridique lue | `module-02-inscription-et-connexion.md` | L09 | action |
| 3 | Décisions de l'éditeur › Vérification de la société | une personne morale de droit public soumise au droit administratif | `module-02-inscription-et-connexion.md` | L09 | action |
| 3 | Décisions de l'éditeur › Vérification de la société | un assujetti unique à la TVA (catégorie « | `module-02-inscription-et-connexion.md` | L09 | action |
| 2 | Décisions de l'éditeur › Vérification de la société | Courrier recommandé : | `module-02-inscription-et-connexion.md` | L09 | action |
| 3 | Décisions de l'éditeur › Vérification de la société | Une fois l'adresse confirmée par le lien d'inscription, | `module-02-inscription-et-connexion.md` | L09 | action |
| 3 | Décisions de l'éditeur › Vérification de la société | Une association que le registre national des entreprises | `module-02-inscription-et-connexion.md` | L09 | action |
| 3 | Décisions de l'éditeur › Vérification de la société | Elle porte un code unique, à usage unique, | `module-02-inscription-et-connexion.md` | L09 | action, écran ou geste |
| 3 | Décisions de l'éditeur › Vérification de la société | Un courrier ne part qu'après la confirmation de | `module-02-inscription-et-connexion.md` | L09 | action |
| 3 | Décisions de l'éditeur › Vérification de la société | Un seul nouveau courrier peut être demandé, au | `module-02-inscription-et-connexion.md` | L09 | action |
| 3 | Décisions de l'éditeur › Vérification de la société | Vers une adresse de Saint-Pierre-et-Miquelon, que la lettre | `module-02-inscription-et-connexion.md` | L09 | action |
| 2 | Décisions de l'éditeur › Vérification de la société | Validation : | `module-02-inscription-et-connexion.md` | L09 | action |
| 3 | Décisions de l'éditeur › Vérification de la société | Saisir le code valide la société qui s'inscrit | `module-02-inscription-et-connexion.md` | L09 | action |
| 3 | Décisions de l'éditeur › Vérification de la société | La seule autre voie est l'invitation acceptée d'un | `module-02-inscription-et-connexion.md` | L09 | action |
| 3 | Décisions de l'éditeur › Vérification de la société | Une inscription qui attend son code garde le | `module-02-inscription-et-connexion.md` | L09 | action, écran ou geste |
| 2 | Décisions de l'éditeur › Vérification de la société | Propriétaire : | `module-02-inscription-et-connexion.md` | L09 | action |
| 3 | Décisions de l'éditeur › Vérification de la société | La personne qui saisit le code devient propriétaire | `module-02-inscription-et-connexion.md` | L09 | action |
| 3 | Décisions de l'éditeur › Vérification de la société | Si ce n'est pas la personne inscrite, tous | `module-02-inscription-et-connexion.md` | L09 | action |
| 3 | Décisions de l'éditeur › Vérification de la société | L'adresse qu'elle choisit est refusée si elle est | `module-02-inscription-et-connexion.md` | L09 | action |
| 3 | Décisions de l'éditeur › Vérification de la société | Cette adresse ne sert à se connecter et | `module-02-inscription-et-connexion.md` | L09 | action |
| 2 | Décisions de l'éditeur › Vérification de la société | Clôture de l'inscription : | `module-02-inscription-et-connexion.md` | L09 | action |
| 3 | Décisions de l'éditeur › Vérification de la société | Sans code au bout de 30 jours, ou | `module-02-inscription-et-connexion.md` | L09 | action |
| 3 | Décisions de l'éditeur › Vérification de la société | L'adresse de son propriétaire cesse alors d'être une | `module-02-inscription-et-connexion.md` | L09 | action |
| 2 | Décisions de l'éditeur › Vérification de la société | Avant la validation, aucune opération commerciale réelle (ticket, | `module-02-inscription-et-connexion.md` ; `module-06-ventes-et-caisse.md` | L09 ; L21 | base |
| 2 | Décisions de l'éditeur › Vérification de la société | Contrôle de chaque établissement : | `module-01-socle.md` ; `module-02-inscription-et-connexion.md` | L09 ; L11 | action |
| 3 | Décisions de l'éditeur › Vérification de la société | Chaque nouvel établissement, changement de SIRET ou réouverture | `module-01-socle.md` ; `module-02-inscription-et-connexion.md` | L09 ; L11 | action |
| 3 | Décisions de l'éditeur › Vérification de la société | Le premier contrôle concluant fixe le territoire de | `module-01-socle.md` ; `module-02-inscription-et-connexion.md` | L09 ; L11 | action |
| 4 | Décisions de l'éditeur › Vérification de la société | Il se lit au code de la commune | `module-01-socle.md` ; `module-02-inscription-et-connexion.md` | L09 ; L11 | action |
| 3 | Décisions de l'éditeur › Vérification de la société | Une revérification qui lit un autre territoire pour | `module-01-socle.md` ; `module-02-inscription-et-connexion.md` | L09 ; L11 | action |
| 3 | Décisions de l'éditeur › Vérification de la société | Tant qu'aucun document de l'établissement n'est numéroté, l'éditeur | `module-01-socle.md` ; `module-02-inscription-et-connexion.md` | L09 ; L11 | action |
| 3 | Décisions de l'éditeur › Vérification de la société | Une revérification négative après la validation alerte le | `module-01-socle.md` ; `module-02-inscription-et-connexion.md` | L09 ; L11 | action |
| 2 | Décisions de l'éditeur › Vérification de la société | La même procédure postale sert à récupérer le | `module-02-inscription-et-connexion.md` | L09 | action |
| 2 | Décisions de l'éditeur › Vérification de la société | Chaque fournisseur externe (INSEE, INPI, envoi recommandé, annuaire | `module-02-inscription-et-connexion.md` | L09 | action |
| 1 | Décisions de l'éditeur | Type d'activité de la société (décision du 08/12/2026) | `module-02-inscription-et-connexion.md` | L09 | action, écran ou geste |
| 2 | Décisions de l'éditeur › Type d'activité de la société (décision … | Les types, dans cet ordre : | `module-02-inscription-et-connexion.md` | L09 | action |
| 3 | Décisions de l'éditeur › Type d'activité de la société (décision … | « Entreprise » : toute entreprise de France | `module-02-inscription-et-connexion.md` | L09 | action |
| 3 | Décisions de l'éditeur › Type d'activité de la société (décision … | « Cabinet d'expertise comptable » : la même | `module-02-inscription-et-connexion.md` | L09 | action |
| 2 | Décisions de l'éditeur › Type d'activité de la société (décision … | Le choix se confirme sur la page du | `module-02-inscription-et-connexion.md` | L09 | base, écran ou geste |
| 2 | Décisions de l'éditeur › Type d'activité de la société (décision … | Une inscription faite avec un mauvais type se | `module-02-inscription-et-connexion.md` | L09 | action |
| 2 | Décisions de l'éditeur › Type d'activité de la société (décision … | Une société invitée par un cabinet est du | `module-02-inscription-et-connexion.md` | L09 | action |
| 2 | Décisions de l'éditeur › Type d'activité de la société (décision … | Un cabinet d'expertise comptable a ses établissements, créés | `module-02-inscription-et-connexion.md` | L09 | calcul |
| 2 | Décisions de l'éditeur › Type d'activité de la société (décision … | Factures et mentions, caisse sécurisée, clôtures, e-reporting et | `module-02-inscription-et-connexion.md` | L09 | action |
| 2 | Décisions de l'éditeur › Type d'activité de la société (décision … | Le type ne se lit que pour la | `module-02-inscription-et-connexion.md` | L09 | action, écran ou geste |
| 2 | Décisions de l'éditeur › Type d'activité de la société (décision … | La page « La société » d'un établissement | `module-02-inscription-et-connexion.md` | L09 | action, écran ou geste |
| 1 | Décisions de l'éditeur | Code d'activité : | `module-01-socle.md` ; `module-02-inscription-et-connexion.md` ; `module-13-cabinets.md` | L09 ; L11 ; L46 | action |
| 2 | Décisions de l'éditeur › Code d'activité : | PILIQI lit et garde le code d'activité de | `module-01-socle.md` ; `module-02-inscription-et-connexion.md` ; `module-13-cabinets.md` | L09 ; L11 ; L46 | action |
| 2 | Décisions de l'éditeur › Code d'activité : | Il ne bloque que le cabinet d'expertise comptable | `module-01-socle.md` ; `module-02-inscription-et-connexion.md` ; `module-13-cabinets.md` | L09 ; L11 ; L46 | action |

## `isolation-et-lectures.md`

| Niv. | Section | Extrait | Cahier des tests | Lots | Sorte |
| --- | --- | --- | --- | --- | --- |
| 1 | Produit | Chaque société est strictement isolée des autres, et | `tests-generaux.md` ; `module-01-socle.md` | L03 | base, général |
| 1 | Produit | Aucun identifiant interne (`id`) d'une ligne ne sort | `tests-generaux.md` | L06 | général |
| 1 | Produit | Une donnée d'un établissement qui dit quelque chose | `module-01-socle.md` | L03 ; L11 | action |
| 1 | Produit | Une référence vers une ligne qu'un compte ne | `tests-generaux.md` ; `module-01-socle.md` | L03 ; L06 | action |
| 1 | Produit | Les données propres à une société utilisent `BelongsToSociete` | `tests-generaux.md` ; `module-01-socle.md` | L03 | base, général |
| 2 | Produit › Les données propres à une société … | journal d'audit, vérifications, identifiants de connexion ; | `module-01-socle.md` ; `module-02-inscription-et-connexion.md` | L05 ; L07 ; L09 | base |
| 2 | Produit › Les données propres à une société … | ses déclarations du crédit de TVA, ses transmissions | `module-01-socle.md` ; `module-10-charges-et-tva.md` | L12 ; L35 | base |
| 2 | Produit › Les données propres à une société … | du côté d'un client : son lien avec | `module-13-cabinets.md` ; `module-14-lectures-du-cabinet.md` | L48 ; L49 ; L50 | base |
| 2 | Produit › Les données propres à une société … | du côté d'un cabinet : sa vérification à | `module-13-cabinets.md` | L46 ; L47 | base |
| 2 | Produit › Les données propres à une société … | les téléchargements des documents par période qu'elle sert | `module-11-tableaux-de-bord.md` | L28 | base |
| 2 | Produit › Les données propres à une société … | ses fournisseurs, proposés dans chacun de ses établissements, | `module-04-catalogue.md` | L14 | base |
| 2 | Produit › Les données propres à une société … | à l'étape 2, sa connexion et ses factures | `module-09-facture-electronique.md` | L38 ; L40 | base |
| 1 | Produit | Les tables d'un lien entre un cabinet et | `module-13-cabinets.md` ; `module-14-lectures-du-cabinet.md` | L48 ; L49 | base |
| 1 | Produit | Dans un cabinet, chaque dossier est isolé : | `module-13-cabinets.md` ; `module-16-production-comptable-1.md` | L48 ; L53 | base |
| 1 | Produit | Les comptes d'un cabinet appartiennent au cabinet et | `module-14-lectures-du-cabinet.md` | L49 | action |
| 1 | Produit | L'identité légale et les réglages fiscaux communs n'existent | `module-03-parametres-fiscaux.md` | L10 | base |
| 1 | Produit | Seules lectures permises hors de l'établissement ou de | `tests-generaux.md` | L03 | général |
| 2 | Produit › Seules lectures permises hors de l'établissement … | Espace d'administration, pour le propriétaire et, dans sa | `module-01-socle.md` ; `module-11-tableaux-de-bord.md` | L06 ; L36 | action |
| 3 | Produit › Seules lectures permises hors de l'établissement … | la liste et le tableau de bord des | `module-01-socle.md` ; `module-11-tableaux-de-bord.md` | L06 ; L36 | action |
| 3 | Produit › Seules lectures permises hors de l'établissement … | au tableau de bord, le nombre, le restant | `module-06-ventes-et-caisse.md` ; `module-11-tableaux-de-bord.md` | L22 ; L23 ; L36 | action |
| 3 | Produit › Seules lectures permises hors de l'établissement … | au même tableau de bord, le nombre et | `module-06-ventes-et-caisse.md` ; `module-11-tableaux-de-bord.md` | L22 ; L23 ; L36 | action |
| 3 | Produit › Seules lectures permises hors de l'établissement … | au même tableau de bord, le nombre des | `module-05-produits-achats-et-stock.md` ; `module-06-ventes-et-caisse.md` ; `module-07-devis-et-envois.md` ; `module-11-tableaux-de-bord.md` | L29 ; L36 | action |
| 3 | Produit › Seules lectures permises hors de l'établissement … | à la page « Les caisses », les | `module-06-ventes-et-caisse.md` ; `module-11-tableaux-de-bord.md` | L24 ; L36 | action |
| 3 | Produit › Seules lectures permises hors de l'établissement … | à la page « Fournisseurs », pour le | `module-04-catalogue.md` ; `module-05-produits-achats-et-stock.md` ; `module-11-tableaux-de-bord.md` | L14 ; L17 ; L36 | action |
| 2 | Produit › Seules lectures permises hors de l'établissement … | Caisses : les caisses encore ouvertes d'un compte | `module-06-ventes-et-caisse.md` | L24 | action |
| 2 | Produit › Seules lectures permises hors de l'établissement … | Avant qu'aucune société ne soit ouverte : | `module-02-inscription-et-connexion.md` | L09 | action |
| 3 | Produit › Seules lectures permises hors de l'établissement … | à la connexion, le compte que désigne un | `module-02-inscription-et-connexion.md` | L07 | action |
| 3 | Produit › Seules lectures permises hors de l'établissement … | aux pages du code du courrier recommandé, les | `module-02-inscription-et-connexion.md` | L09 | action |
| 3 | Produit › Seules lectures permises hors de l'établissement … | à la connexion et pour son nom figé | `module-02-inscription-et-connexion.md` ; `module-14-lectures-du-cabinet.md` | L07 ; L50 | action |
| 3 | Produit › Seules lectures permises hors de l'établissement … | l'invitation d'un cabinet que désigne son lien (le | `module-13-cabinets.md` | L48 | action |
| 3 | Produit › Seules lectures permises hors de l'établissement … | la demande de rattachement que désigne son lien | `module-13-cabinets.md` | L48 | action |
| 3 | Produit › Seules lectures permises hors de l'établissement … | le compte d'expert-comptable d'une société que désigne le | `module-14-lectures-du-cabinet.md` | L50 | action |
| 2 | Produit › Seules lectures permises hors de l'établissement … | Devis, avant qu'aucun établissement ne soit ouvert : | `module-07-devis-et-envois.md` | L25 | action |
| 2 | Produit › Seules lectures permises hors de l'établissement … | Société : | `module-01-socle.md` ; `module-03-parametres-fiscaux.md` ; `module-06-ventes-et-caisse.md` ; `module-07-devis-et-envois.md` ; `module-09-facture-electronique.md` ; `module-10-charges-et-tva.md` ; `module-11-tableaux-de-bord.md` ; `module-14-lectures-du-cabinet.md` | L08 ; L10 ; L21 ; L35 ; L36 ; L37 ; L38 ; L39 ; L45 ; L50 | action |
| 3 | Produit › Seules lectures permises hors de l'établissement … | l'existence d'une première vente de la société ; | `module-06-ventes-et-caisse.md` | L21 | action |
| 3 | Produit › Seules lectures permises hors de l'établissement … | les destinataires des notifications ; | `module-01-socle.md` | L08 | action |
| 3 | Produit › Seules lectures permises hors de l'établissement … | les SIRET, adresses de réception SUPER PDP, codes | `module-09-facture-electronique.md` | L38 ; L39 | action |
| 3 | Produit › Seules lectures permises hors de l'établissement … | à l'étape 5, les écritures et les documents | `module-11-tableaux-de-bord.md` | L37 | action |
| 3 | Produit › Seules lectures permises hors de l'établissement … | pour savoir si la TVA d'un écran compte | `module-10-charges-et-tva.md` | L35 | action |
| 3 | Produit › Seules lectures permises hors de l'établissement … | dans l'« À faire » de l'espace de la société, pour | `module-10-charges-et-tva.md` ; `module-11-tableaux-de-bord.md` | L35 ; L36 | action |
| 3 | Produit › Seules lectures permises hors de l'établissement … | le cumul, en centimes HT, des ventes à | `module-07-devis-et-envois.md` | L45 | action |
| 3 | Produit › Seules lectures permises hors de l'établissement … | le prorata de déduction d'une société qui fait | `module-10-charges-et-tva.md` | L35 | action |
| 3 | Produit › Seules lectures permises hors de l'établissement … | les cumuls de la franchise en base de | `module-06-ventes-et-caisse.md` ; `module-10-charges-et-tva.md` | L10 ; L35 | action |
| 3 | Produit › Seules lectures permises hors de l'établissement … | au remboursement forfaitaire agricole, la liste des encaissements | `module-10-charges-et-tva.md` | L35 | action |
| 3 | Produit › Seules lectures permises hors de l'établissement … | les CA3 notées par la société, données de | `module-10-charges-et-tva.md` | L35 | action |
| 3 | Produit › Seules lectures permises hors de l'établissement … | l'état de la TGCA d'une société qui a | `module-10-charges-et-tva.md` | L35 | action |
| 3 | Produit › Seules lectures permises hors de l'établissement … | dans l'espace de la société, les écrans « | `module-06-ventes-et-caisse.md` ; `module-11-tableaux-de-bord.md` | L36 | action |
| 3 | Produit › Seules lectures permises hors de l'établissement … | sur la page « Ventes et achats » | `module-11-tableaux-de-bord.md` ; `module-14-lectures-du-cabinet.md` | L36 ; L50 | action |
| 2 | Produit › Seules lectures permises hors de l'établissement … | Téléchargement des documents par période : | `module-11-tableaux-de-bord.md` | L28 | action |
| 3 | Produit › Seules lectures permises hors de l'établissement … | dans l'espace de la société, les documents des | `module-11-tableaux-de-bord.md` | L28 | action |
| 3 | Produit › Seules lectures permises hors de l'établissement … | pour l'expert-comptable déclaré à qui sa déclaration l'accorde, | `module-11-tableaux-de-bord.md` ; `module-14-lectures-du-cabinet.md` | L28 ; L50 | action |
| 3 | Produit › Seules lectures permises hors de l'établissement … | dans l'espace d'un cabinet vérifié et actif, ceux | `module-11-tableaux-de-bord.md` ; `module-14-lectures-du-cabinet.md` | L28 ; L49 | action |
| 2 | Produit › Seules lectures permises hors de l'établissement … | Chiffres clés et graphiques du tableau de bord, | `module-11-tableaux-de-bord.md` | L29 ; L36 | action |
| 3 | Produit › Seules lectures permises hors de l'établissement … | dans l'espace de la société, pour le propriétaire | `module-11-tableaux-de-bord.md` | L29 ; L36 | action |
| 3 | Produit › Seules lectures permises hors de l'établissement … | jamais, pour un client, à un compte de | `module-11-tableaux-de-bord.md` ; `module-14-lectures-du-cabinet.md` | L29 ; L36 ; L49 ; L50 | action |
| 2 | Produit › Seules lectures permises hors de l'établissement … | Charges de la société (voir « Charges et | `module-10-charges-et-tva.md` | L34 | action |
| 3 | Produit › Seules lectures permises hors de l'établissement … | dans l'espace d'un cabinet vérifié et actif, celles | `module-10-charges-et-tva.md` ; `module-14-lectures-du-cabinet.md` | L34 ; L49 | action |
| 3 | Produit › Seules lectures permises hors de l'établissement … | pour l'expert-comptable déclaré, celles de sa société et | `module-10-charges-et-tva.md` ; `module-14-lectures-du-cabinet.md` | L34 ; L50 | action |
| 3 | Produit › Seules lectures permises hors de l'établissement … | pour proposer le fournisseur d'une charge, à quiconque | `module-10-charges-et-tva.md` | L34 | action |
| 3 | Produit › Seules lectures permises hors de l'établissement … | pour éviter un doublon, l'existence dans la société | `module-10-charges-et-tva.md` | L34 | action |
| 2 | Produit › Seules lectures permises hors de l'établissement … | Déclarations du crédit de TVA de la société | `module-10-charges-et-tva.md` | L35 | action |
| 3 | Produit › Seules lectures permises hors de l'établissement … | dans l'espace d'un cabinet vérifié et actif, pour | `module-10-charges-et-tva.md` ; `module-14-lectures-du-cabinet.md` | L35 ; L49 | action |
| 3 | Produit › Seules lectures permises hors de l'établissement … | pour l'expert-comptable déclaré, celles de sa société. | `module-10-charges-et-tva.md` ; `module-14-lectures-du-cabinet.md` | L35 ; L50 | action |
| 2 | Produit › Seules lectures permises hors de l'établissement … | Espace d'un cabinet d'expertise comptable vérifié et actif, | `module-13-cabinets.md` ; `module-14-lectures-du-cabinet.md` | L48 ; L49 | action |
| 3 | Produit › Seules lectures permises hors de l'établissement … | la liste de ses clients liés (dénomination, SIREN, | `module-13-cabinets.md` | L48 | action |
| 3 | Produit › Seules lectures permises hors de l'établissement … | l'identité légale, le type d'activité et les réglages | `module-13-cabinets.md` ; `module-14-lectures-du-cabinet.md` | L48 ; L49 | action |
| 3 | Produit › Seules lectures permises hors de l'établissement … | au tableau de bord du cabinet, pour le | `module-14-lectures-du-cabinet.md` | L49 | action |
| 3 | Produit › Seules lectures permises hors de l'établissement … | dans « Ventes et achats » du dossier | `module-14-lectures-du-cabinet.md` | L49 | action |
| 3 | Produit › Seules lectures permises hors de l'établissement … | selon les partages que le client accorde au | `module-14-lectures-du-cabinet.md` ; `module-15-echanges-et-mon-cabinet.md` | L49 ; L52 | action |
| 3 | Produit › Seules lectures permises hors de l'établissement … | dans un établissement du cabinet, pour créer la | `module-17-production-comptable-2.md` | L69 | action |
| 2 | Produit › Seules lectures permises hors de l'établissement … | Pour le propriétaire d'un cabinet : | `module-13-cabinets.md` | L48 | action |
| 3 | Produit › Seules lectures permises hors de l'établissement … | les demandes de lien que des sociétés lui | `module-13-cabinets.md` | L48 | action |
| 3 | Produit › Seules lectures permises hors de l'établissement … | le seul SIREN de chaque demande qu'il a | `module-13-cabinets.md` | L48 | action |
| 3 | Produit › Seules lectures permises hors de l'établissement … | même quand son cabinet n'est plus vérifié, la | `module-13-cabinets.md` | L48 | action |
| 2 | Produit › Seules lectures permises hors de l'établissement … | Pour le propriétaire d'une société : | `module-13-cabinets.md` | L48 | action |
| 3 | Produit › Seules lectures permises hors de l'établissement … | la recherche des cabinets vérifiés (dénomination, SIREN, code | `module-13-cabinets.md` | L48 | action |
| 3 | Produit › Seules lectures permises hors de l'établissement … | du cabinet qui demande le lien, son identité, | `module-13-cabinets.md` | L48 | action |
| 3 | Produit › Seules lectures permises hors de l'établissement … | quand il déclare son expert-comptable ou ajoute une | `module-14-lectures-du-cabinet.md` | L50 | action |
| 2 | Produit › Seules lectures permises hors de l'établissement … | « Mon cabinet » d'une société liée, tant | `module-15-echanges-et-mon-cabinet.md` | L52 | action |
| 3 | Produit › Seules lectures permises hors de l'établissement … | du cabinet lié, son identité, son état de | `module-13-cabinets.md` ; `module-15-echanges-et-mon-cabinet.md` | L52 | action |
| 3 | Produit › Seules lectures permises hors de l'établissement … | la production que le cabinet tient sur ce | `module-15-echanges-et-mon-cabinet.md` ; `module-16-production-comptable-1.md` ; `module-17-production-comptable-2.md` ; `module-18-autres-missions.md` | L70 | action |
| 3 | Produit › Seules lectures permises hors de l'établissement … | les données de paie et le foyer fiscal | `module-18-autres-missions.md` | L71 ; L74 | action |
| 3 | Produit › Seules lectures permises hors de l'établissement … | les fils de messages du dossier, selon les | `module-15-echanges-et-mon-cabinet.md` | L52 | action |
| 2 | Produit › Seules lectures permises hors de l'établissement … | Liens entre cabinets et sociétés : | `module-13-cabinets.md` ; `module-14-lectures-du-cabinet.md` | L48 ; L49 ; L50 | action |
| 3 | Produit › Seules lectures permises hors de l'établissement … | quand un cabinet devient vérifié et actif, et | `module-14-lectures-du-cabinet.md` | L50 | action |
| 3 | Produit › Seules lectures permises hors de l'établissement … | pour inscrire l'événement 130 au journal des événements | `module-13-cabinets.md` ; `module-14-lectures-du-cabinet.md` | L49 | action |
| 3 | Produit › Seules lectures permises hors de l'établissement … | pour adresser la demande de rattachement d'un cabinet | `module-13-cabinets.md` | L48 | action |
| 3 | Produit › Seules lectures permises hors de l'établissement … | pour les rendre caduques, les invitations ouvertes d'autres | `module-13-cabinets.md` | L48 | action |
| 3 | Produit › Seules lectures permises hors de l'établissement … | à la fin d'un lien décidée du côté | `module-13-cabinets.md` ; `module-15-echanges-et-mon-cabinet.md` | L48 ; L70 | action |
| 3 | Produit › Seules lectures permises hors de l'établissement … | à la révocation d'un cabinet par l'éditeur ou | `module-13-cabinets.md` | L46 ; L48 | action |
| 2 | Produit › Seules lectures permises hors de l'établissement … | Éditeur : l'examen exceptionnel d'un SIREN. | `module-19-ecrans-communs.md` | L84 | action |
| 2 | Produit › Seules lectures permises hors de l'établissement … | Pour un même SIREN : | `module-01-socle.md` ; `module-02-inscription-et-connexion.md` ; `module-13-cabinets.md` | L09 ; L11 ; L48 | action |
| 3 | Produit › Seules lectures permises hors de l'établissement … | l'existence d'une autre inscription (sans jamais son identité), | `module-02-inscription-et-connexion.md` ; `module-13-cabinets.md` | L09 ; L48 | action |
| 3 | Produit › Seules lectures permises hors de l'établissement … | quand ce SIREN est celui d'une société inscrite comme cabinet, | `module-13-cabinets.md` | L48 | action |
| 3 | Produit › Seules lectures permises hors de l'établissement … | l'existence d'un code d'établissement d'une autre société qui | `module-01-socle.md` ; `module-02-inscription-et-connexion.md` | L09 ; L11 | action |
| 1 | Unicités voulues dans tout le logiciel (détail du point 2 du protocole de rigueur) | Les unicités voulues dans tout le logiciel (SIREN, | `module-02-inscription-et-connexion.md` ; `module-13-cabinets.md` ; `module-14-lectures-du-cabinet.md` | L09 ; L48 ; L50 | action |
| 2 | Unicités voulues dans tout le logiciel (détail du point 2 du protocole de rigueur) › Les unicités voulues dans tout le … | Le refus d'inscrire un SIREN déjà pris, qui | `module-02-inscription-et-connexion.md` | L09 | action |
| 2 | Unicités voulues dans tout le logiciel (détail du point 2 du protocole de rigueur) › Les unicités voulues dans tout le … | À l'invitation d'un cabinet d'expertise comptable, le fait | `module-13-cabinets.md` | L48 | action |
| 2 | Unicités voulues dans tout le logiciel (détail du point 2 du protocole de rigueur) › Les unicités voulues dans tout le … | À cette même invitation, quand ce SIREN est | `module-13-cabinets.md` | L48 | action |
| 2 | Unicités voulues dans tout le logiciel (détail du point 2 du protocole de rigueur) › Les unicités voulues dans tout le … | À la déclaration de l'expert-comptable d'une société, le | `module-14-lectures-du-cabinet.md` | L50 | action |
| 1 | Unicités voulues dans tout le logiciel (détail du point 2 du protocole de rigueur) | Aucune règle d'unicité ne porte, hors de la | `module-14-lectures-du-cabinet.md` | L50 | base |

## `nouveau-piliqi.md`

| Niv. | Section | Extrait | Cahier des tests | Lots | Sorte |
| --- | --- | --- | --- | --- | --- |
| 1 | La maquette, le cahier et le code | Le nouveau PILIQI (décisions de l'éditeur du 07/12/2026) | — | — | aucun test : règle de conception de la maquette et du cahier, que suit Claude ; aucun code de PILIQI ne la porte (le nouveau PILIQI se conçoit dans la maquette) |
| 2 | La maquette, le cahier et le code › Le nouveau PILIQI (décisions de l'éditeur … | La maquette conçoit tout PILIQI, de A à | — | — | aucun test : règle de conception de la maquette et du cahier, que suit Claude ; aucun code de PILIQI ne la porte (ce que la maquette conçoit et montre) |
| 2 | La maquette, le cahier et le code › Le nouveau PILIQI (décisions de l'éditeur … | Chaque module de la maquette commence par une | — | — | aucun test : règle de conception de la maquette et du cahier, que suit Claude ; aucun code de PILIQI ne la porte (étude de complétude de chaque module ; ce qu'elle ajoute a ses tests dans le module) |
| 3 | La maquette, le cahier et le code › Le nouveau PILIQI (décisions de l'éditeur … | Pour la comptabilité, celle de chaque société (étape | — | — | aucun test : règle de conception de la maquette et du cahier, que suit Claude ; aucun code de PILIQI ne la porte (liste de l'étude de la comptabilité ; ce qu'elle ajoute a ses tests dans les modules 10, 11, 16 et 17) |
| 3 | La maquette, le cahier et le code › Le nouveau PILIQI (décisions de l'éditeur … | L'étude note aussi, dans le dossier `cahier/9-site-public/`, ce | — | — | aucun test : règle de conception de la maquette et du cahier, que suit Claude ; aucun code de PILIQI ne la porte (dossier des textes du site public ; les pages publiques se testent au lot qui les crée) |
| 2 | La maquette, le cahier et le code › Le nouveau PILIQI (décisions de l'éditeur … | Le site public de PILIQI (accueil, ce que | — | — | aucun test : règle d'organisation du travail, que suit Claude ; aucun code de PILIQI ne la porte (idées soumises en oui ou non, image acceptée avant la création ; chaque page publique a ses tests en navigateur au lot qui la crée) |
| 2 | La maquette, le cahier et le code › Le nouveau PILIQI (décisions de l'éditeur … | Ses calculs écrivent un fichier de cas de | `tests-generaux.md` | L01 | calcul |
| 2 | La maquette, le cahier et le code › Le nouveau PILIQI (décisions de l'éditeur … | Elle est aussi la démonstration publique de PILIQI | — | — | aucun test : règle de conception de la maquette et du cahier, que suit Claude ; aucun code de PILIQI ne la porte (la démonstration publique, que `demonstration.md` décrit) |
| 2 | La maquette, le cahier et le code › Le nouveau PILIQI (décisions de l'éditeur … | La maquette et le cahier des charges se | — | — | aucun test : règle de conception de la maquette et du cahier, que suit Claude ; aucun code de PILIQI ne la porte (où se travaillent la maquette et le cahier) |
| 2 | La maquette, le cahier et le code › Le nouveau PILIQI (décisions de l'éditeur … | Chaque changement de la maquette se reconstruit, passe | — | — | aucun test : règle de conception de la maquette et du cahier, que suit Claude ; aucun code de PILIQI ne la porte (tests de la maquette, sur la machine de Claude) |
| 2 | La maquette, le cahier et le code › Le nouveau PILIQI (décisions de l'éditeur … | Dans le même envoi, Claude écrit ce que | — | — | aucun test : règle de conception de la maquette et du cahier, que suit Claude ; aucun code de PILIQI ne la porte (ce que chaque changement de la maquette met à jour) |
| 2 | La maquette, le cahier et le code › Le nouveau PILIQI (décisions de l'éditeur … | La base de données du cahier (dossier `cahier/2-base-de-donnees/`, | — | — | aucun test : règle de conception de la maquette et du cahier, que suit Claude ; aucun code de PILIQI ne la porte (les tables du cahier, que le schéma réel compare) |
| 2 | La maquette, le cahier et le code › Le nouveau PILIQI (décisions de l'éditeur … | Le tableau de correspondance (`cahier/6-correspondance-base-maquette.md`, décision du 08/12/2026) | — | — | aucun test : règle de conception de la maquette et du cahier, que suit Claude ; aucun code de PILIQI ne la porte (le tableau de correspondance, que contrôle la maquette) |
| 2 | La maquette, le cahier et le code › Le nouveau PILIQI (décisions de l'éditeur … | Le cahier des tests (dossier `cahier/7-tests-de-piliqi/`, décision du | `tests-generaux.md` | L01 | général |
| 2 | La maquette, le cahier et le code › Le nouveau PILIQI (décisions de l'éditeur … | Le plan de construction (`cahier/5-plan-de-construction.md`, décision du 08/12/2026) | — | — | aucun test : règle de conception de la maquette et du cahier, que suit Claude ; aucun code de PILIQI ne la porte (le plan de construction) |
| 2 | La maquette, le cahier et le code › Le nouveau PILIQI (décisions de l'éditeur … | Le dossier `maquette-et-cahier/` reprend tout le vrai PILIQI | — | — | aucun test : règle de conception de la maquette et du cahier, que suit Claude ; aucun code de PILIQI ne la porte (la reprise du code existant, que contrôlent C17 et C18 de la maquette) |
| 2 | La maquette, le cahier et le code › Le nouveau PILIQI (décisions de l'éditeur … | Aucun code de PILIQI ne s'écrit avant que | — | — | aucun test : règle d'organisation du travail, que suit Claude ; aucun code de PILIQI ne la porte (le code attend la phrase de l'éditeur) |
| 2 | La maquette, le cahier et le code › Le nouveau PILIQI (décisions de l'éditeur … | La maquette et le cahier priment sur une | — | — | aucun test : règle de conception de la maquette et du cahier, que suit Claude ; aucun code de PILIQI ne la porte (ordre de priorité des règles) |
| 2 | La maquette, le cahier et le code › Le nouveau PILIQI (décisions de l'éditeur … | Une contradiction entre la maquette et le cahier, | — | — | aucun test : règle d'organisation du travail, que suit Claude ; aucun code de PILIQI ne la porte (questions à l'éditeur) |

## `organisation-du-travail.md`

| Niv. | Section | Extrait | Cahier des tests | Lots | Sorte |
| --- | --- | --- | --- | --- | --- |
| 1 | Détail des points 3, 8 et 9 du protocole de rigueur | Avant le commit, seuls Pint (`vendor/bin/pint --dirty --format agent`) | — | — | aucun test : règle d'organisation du travail, que suit Claude ; aucun code de PILIQI ne la porte ; les tâches Pint et Larastan de la CI refusent un fichier fautif |
| 1 | Détail des points 3, 8 et 9 du protocole de rigueur | Chaque lot relit la CI de la tête | — | — | aucun test : règle d'organisation du travail, que suit Claude ; aucun code de PILIQI ne la porte (relecture et réparation de la CI) |
| 1 | Détail des points 3, 8 et 9 du protocole de rigueur | Avant la mise en production, l'échec de la | — | — | aucun test : règle d'organisation du travail, que suit Claude ; aucun code de PILIQI ne la porte (CI rouge et audit des dépendances) |
| 1 | Détail des points 3, 8 et 9 du protocole de rigueur | Psalm au niveau 1, la couverture et les | — | — | aucun test : règle d'organisation du travail, que suit Claude ; aucun code de PILIQI ne la porte (moment de Psalm au niveau 1, de la couverture et des tests de mutation) |
| 1 | Détail des points 3, 8 et 9 du protocole de rigueur | Quand un geste demande une action sur le | — | — | aucun test : règle d'organisation du travail, que suit Claude ; aucun code de PILIQI ne la porte (gestes sur le poste de l'éditeur) |
| 1 | Détail des points 3, 8 et 9 du protocole de rigueur | Modèles des agents (paramètres `model` et `effort` de | — | — | aucun test : règle d'organisation du travail, que suit Claude ; aucun code de PILIQI ne la porte (modèles des agents) |
| 1 | Détail des points 3, 8 et 9 du protocole de rigueur | Le plan couvre tout, de la façon la | — | — | aucun test : règle d'organisation du travail, que suit Claude ; aucun code de PILIQI ne la porte (précision du plan) |
| 1 | Détail des points 3, 8 et 9 du protocole de rigueur | Démonstrations (montrer PILIQI qui tourne) : seulement à | — | — | aucun test : règle d'organisation du travail, que suit Claude ; aucun code de PILIQI ne la porte (qui voit la maquette et quand) |
| 1 | Détail des points 3, 8 et 9 du protocole de rigueur | Ultracode et l'outil Workflow : désactivés. | — | — | aucun test : règle d'organisation du travail, que suit Claude ; aucun code de PILIQI ne la porte (outils des agents) |
| 1 | Lots | Claude fait mieux que ce qui lui est | — | — | aucun test : règle d'organisation du travail, que suit Claude ; aucun code de PILIQI ne la porte (exigence et franchise envers l'éditeur) |
| 1 | Lots | Un ordre d'arrêt de l'éditeur tient jusqu'à son | — | — | aucun test : règle d'organisation du travail, que suit Claude ; aucun code de PILIQI ne la porte (ordre d'arrêt) |
| 1 | Lots | Le travail d'une autre session s'annule par `git revert`, | — | — | aucun test : règle d'organisation du travail, que suit Claude ; aucun code de PILIQI ne la porte (travail d'une autre session) |
| 1 | Lots | Avant de dire qu'une fonctionnalité est finie, Claude | — | — | aucun test : règle d'organisation du travail, que suit Claude ; aucun code de PILIQI ne la porte (treize questions avant de dire une fonctionnalité finie) |
| 1 | Lots | Une explication ne remplace jamais un test : | — | — | aucun test : règle d'organisation du travail, que suit Claude ; aucun code de PILIQI ne la porte (chercher le chemin testable) |
| 1 | Lots | Un défaut se corrige à sa source, pour | — | — | aucun test : règle d'organisation du travail, que suit Claude ; aucun code de PILIQI ne la porte (corriger à la source et partout) |
| 1 | Lots | Un lot fait le moins de commits possible | — | — | aucun test : règle d'organisation du travail, que suit Claude ; aucun code de PILIQI ne la porte (nombre de commits d'un lot) |
| 1 | Lots | Les archives d'audits externes que remet l'éditeur se | — | — | aucun test : règle d'organisation du travail, que suit Claude ; aucun code de PILIQI ne la porte (audits externes) |
| 1 | Lots | Après chaque lot, un agent neuf relit à | — | — | aucun test : règle d'organisation du travail, que suit Claude ; aucun code de PILIQI ne la porte (relecture à froid de la note de reprise) |
| 1 | Décisions de l'éditeur | Règles légales et réglementaires : chaque point reçoit | — | — | aucun test : règle d'organisation du travail, que suit Claude ; aucun code de PILIQI ne la porte (décisions de droit écrites dans le document de pilotage) |
| 2 | Décisions de l'éditeur › Règles légales et réglementaires | La décision s'écrit dans l'onglet « À faire | — | — | aucun test : règle d'organisation du travail, que suit Claude ; aucun code de PILIQI ne la porte (décisions de droit écrites dans le document de pilotage) |
| 2 | Décisions de l'éditeur › Règles légales et réglementaires | Aucun code, écran, mention ni règle n'attend l'avis | `tests-generaux.md` | L01 | général |
| 2 | Décisions de l'éditeur › Règles légales et réglementaires | Une réponse d'un professionnel écrite dans cet onglet, | — | — | aucun test : règle d'organisation du travail, que suit Claude ; aucun code de PILIQI ne la porte (décisions de droit écrites dans le document de pilotage) |
| 1 | Notes de pilotage, reprise et sauvegardes | Les notes de pilotage (reprise, décisions datées de | — | — | aucun test : règle d'organisation du travail, que suit Claude ; aucun code de PILIQI ne la porte (notes de pilotage) |
| 1 | Notes de pilotage, reprise et sauvegardes | Rien ne reste seulement sur la machine : | — | — | aucun test : règle d'organisation du travail, que suit Claude ; aucun code de PILIQI ne la porte (sauvegardes) |
| 1 | Notes de pilotage, reprise et sauvegardes | La note de reprise dit, pour chaque lot | — | — | aucun test : règle d'organisation du travail, que suit Claude ; aucun code de PILIQI ne la porte (note de reprise) |
| 1 | Questions et comptes rendus | Une question à l'éditeur ne bloque jamais le | — | — | aucun test : règle d'organisation du travail, que suit Claude ; aucun code de PILIQI ne la porte |
| 1 | Questions et comptes rendus | Une question à l'éditeur n'emploie aucune formulation ambiguë | — | — | aucun test : règle d'organisation du travail, que suit Claude ; aucun code de PILIQI ne la porte (questions à l'éditeur) |
| 1 | Questions et comptes rendus | Chaque compte rendu d'un lot poussé, et chaque | — | — | aucun test : règle d'organisation du travail, que suit Claude ; aucun code de PILIQI ne la porte (« À faire sur votre PC ») |
| 2 | Questions et comptes rendus › Chaque compte rendu d'un lot poussé, … | Tant que le code n'a pas commencé, un | — | — | aucun test : règle d'organisation du travail, que suit Claude ; aucun code de PILIQI ne la porte (« À faire sur votre PC ») |

## `outillage.md`

| Niv. | Section | Extrait | Cahier des tests | Lots | Sorte |
| --- | --- | --- | --- | --- | --- |
| 1 | Décisions de l'éditeur | Outillage : aucun paquet inutilisé. | `tests-generaux.md` | L01 | général |
| 2 | Décisions de l'éditeur › Outillage | Ajout de paquets : | — | — | aucun test : règle de choix et de justification des paquets, vérifiée à la relecture du lot |
| 3 | Décisions de l'éditeur › Outillage | tout paquet ou toute extension utile à la | — | — | aucun test : règle de choix et de justification des paquets, vérifiée à la relecture du lot |
| 3 | Décisions de l'éditeur › Outillage | les outils de développement vont en dépendances de | — | — | aucun test : règle de choix et de justification des paquets, vérifiée à la relecture du lot |
| 3 | Décisions de l'éditeur › Outillage | restent soumis à l'éditeur un paquet ou un | — | — | aucun test : décision réservée à l'éditeur, sans code |
| 3 | Décisions de l'éditeur › Outillage | chaque service extérieur du cahier (signature électronique eIDAS, | `module-19-ecrans-communs.md` | L81 ; L82 | action |
| 2 | Décisions de l'éditeur › Outillage | Aucun outil Node (Vite, Tailwind) tant qu'aucun thème | `tests-generaux.md` | L01 | général |
| 2 | Décisions de l'éditeur › Outillage | Tests : PHPUnit pour les tests Feature et | `tests-generaux.md` | L01 | général |
| 2 | Décisions de l'éditeur › Outillage | Chaque test de PILIQI est décrit en entier | `tests-generaux.md` | L01 | général |
| 2 | Décisions de l'éditeur › Outillage | Licence propriétaire. | `tests-generaux.md` | L01 | général |
| 2 | Décisions de l'éditeur › Outillage | Extensions PHP gd, openssl, pdo_pgsql, sodium (signatures Ed25519 | `tests-generaux.md` | L01 | général |
| 2 | Décisions de l'éditeur › Outillage | Programmes du système : qpdf, qui lit les | `tests-generaux.md` | L08 ; L87 | général |
| 2 | Décisions de l'éditeur › Outillage | Poste de l'éditeur sous Windows (XAMPP) : aucun | `tests-generaux.md` | L01 | général |
| 3 | Décisions de l'éditeur › Outillage | Cette règle et l'interdiction des outils Node visent | — | — | aucun test : règle de portée : elle dit seulement que la règle précédente ne vise pas la maquette |
| 2 | Décisions de l'éditeur › Outillage | Domaines réservés : en production, le site réel | `module-01-socle.md` | L08 | action |
| 2 | Décisions de l'éditeur › Outillage | PHP 8.5 et PostgreSQL 18 en production, en | `tests-generaux.md` | L01 | général |
| 2 | Décisions de l'éditeur › Outillage | Collation : la base PostgreSQL est en UTF8 | `tests-generaux.md` | L01 | général |
| 2 | Décisions de l'éditeur › Outillage | Instants et jours : | `tests-generaux.md` | L01 ; L02 | général |
| 3 | Décisions de l'éditeur › Outillage | les instants (horodatages) s'enregistrent, se comparent et se | `tests-generaux.md` | L01 ; L02 | général |
| 3 | Décisions de l'éditeur › Outillage | un jour (échéance, journée de caisse, validité, date | `tests-generaux.md` | L01 ; L02 | général |
| 3 | Décisions de l'éditeur › Outillage | seule la classe Calendrier connaît un fuseau : | `tests-generaux.md` | L01 ; L02 | général |
| 2 | Décisions de l'éditeur › Outillage | Heure des territoires : | `module-01-socle.md` | L02 | calcul |
| 3 | Décisions de l'éditeur › Outillage | chaque établissement suit l'heure locale de son territoire | `module-01-socle.md` | L02 | calcul |
| 3 | Décisions de l'éditeur › Outillage | la société, ses courriers et ses e-mails, le | `module-01-socle.md` | L02 | calcul |
| 3 | Décisions de l'éditeur › Outillage | une page qui montre des heures de plusieurs | `module-01-socle.md` ; `module-19-ecrans-communs.md` | L02 ; L86 | écran ou geste |
| 2 | Décisions de l'éditeur › Outillage | Codes d'activité (décision du 08/12/2026) : une table | `module-01-socle.md` ; `module-02-inscription-et-connexion.md` | L03 ; L09 ; L11 | base, action |
| 3 | Décisions de l'éditeur › Outillage | Ses lignes viennent des fichiers publiés par l'INSEE | `module-01-socle.md` ; `module-02-inscription-et-connexion.md` | L03 ; L09 ; L11 | base, action |
| 3 | Décisions de l'éditeur › Outillage | Les activités qu'un code propose à un établissement | `module-01-socle.md` ; `module-02-inscription-et-connexion.md` | L03 ; L09 ; L11 | base, action |
| 3 | Décisions de l'éditeur › Outillage | Chaque nouvelle version de la NAF ou de | — | — | aucun test : tâche de relecture de la NAF sur insee.fr avant chaque campagne, sans code |
| 2 | Décisions de l'éditeur › Outillage | Heure répétée : le journal des événements et | `module-01-socle.md` | L02 ; L05 | calcul |
| 2 | Décisions de l'éditeur › Outillage | Planificateur : il suit l'heure de Paris, sans | `tests-generaux.md` | L02 | général |
| 2 | Décisions de l'éditeur › Outillage | Le contenu signé garde ses dates avec le | `module-01-socle.md` ; `module-06-ventes-et-caisse.md` | L02 ; L20 | calcul |
| 2 | Décisions de l'éditeur › Outillage | Tests sans hasard ni heure réelle : | `tests-generaux.md` | L01 ; L02 | général |
| 3 | Décisions de l'éditeur › Outillage | aucun test ne dépend du hasard ni de | `tests-generaux.md` | L01 ; L02 | général |
| 3 | Décisions de l'éditeur › Outillage | la suite passe aussi, sur PostgreSQL, sous faketime | `tests-generaux.md` | L01 ; L02 | général |
| 2 | Décisions de l'éditeur › Outillage | Horloge des serveurs : chaque serveur qui écrit | `tests-generaux.md` ; `module-06-ventes-et-caisse.md` | L20 ; L87 | action |
| 2 | Décisions de l'éditeur › Outillage | Paquets : pendant le développement, aucune mise à | — | — | aucun test : règle de travail sur les versions des paquets (composer install, jamais update), sans code |
| 2 | Décisions de l'éditeur › Outillage | Une CI rouge ne se répare que si | — | — | aucun test : règle d'organisation du travail, que suit Claude ; aucun code de PILIQI ne la porte (CI rouge et audit des dépendances) |
| 2 | Décisions de l'éditeur › Outillage | Dependabot est arrêté (`open-pull-requests-limit: 0`). À la mise | `tests-generaux.md` | L01 | général |
| 2 | Décisions de l'éditeur › Outillage | La CI tourne une seule fois par envoi | `tests-generaux.md` | L01 | général |
| 2 | Décisions de l'éditeur › Outillage | Avant la mise en production : hébergement en | `tests-generaux.md` | L87 | général |
| 2 | Décisions de l'éditeur › Outillage | Aucune action manuelle à retenir pour la production | — | — | aucun test : règle de déploiement, que suit Claude ; chaque étape automatisée a le test de sa migration ou de sa commande |
| 2 | Décisions de l'éditeur › Outillage | Réversibilité : à la demande de départ d'une | `module-15-echanges-et-mon-cabinet.md` ; `module-19-ecrans-communs.md` | L70 ; L80 | action |
| 2 | Décisions de l'éditeur › Outillage | Les mentions des factures citent les articles du | `module-06-ventes-et-caisse.md` ; `module-09-facture-electronique.md` | L21 ; L39 | action |

## `paiements-et-avoirs.md`

| Niv. | Section | Extrait | Cahier des tests | Lots | Sorte |
| --- | --- | --- | --- | --- | --- |
| 1 | Décisions de l'éditeur | Paiements et avoirs : le montant d'un paiement | `module-06-ventes-et-caisse.md` ; `module-08-activites-des-etablissements.md` | L22 ; L32 | action |
| 2 | Décisions de l'éditeur › Paiements et avoirs | Modes de règlement : | `module-06-ventes-et-caisse.md` | L22 ; L24 | action |
| 3 | Décisions de l'éditeur › Paiements et avoirs | Une vente se règle en un ou plusieurs | `module-06-ventes-et-caisse.md` | L22 ; L24 | action |
| 3 | Décisions de l'éditeur › Paiements et avoirs | Les titres-restaurant et les chèques-vacances sont des modes | `module-06-ventes-et-caisse.md` | L22 ; L24 | action |
| 3 | Décisions de l'éditeur › Paiements et avoirs | À la caisse, les parts et le crédit | `module-06-ventes-et-caisse.md` | L22 ; L24 | action |
| 3 | Décisions de l'éditeur › Paiements et avoirs | Sur une facture, leur somme ne dépasse jamais | `module-06-ventes-et-caisse.md` | L22 ; L24 | action |
| 3 | Décisions de l'éditeur › Paiements et avoirs | Un paiement a une date de réception, au | `module-06-ventes-et-caisse.md` | L22 ; L24 | calcul |
| 2 | Décisions de l'éditeur › Paiements et avoirs | Qui encaisse : | `module-01-socle.md` ; `module-06-ventes-et-caisse.md` | L04 ; L22 | base, action |
| 3 | Décisions de l'éditeur › Paiements et avoirs | Un compte autorisé à vendre dans l'établissement, le | `module-01-socle.md` ; `module-06-ventes-et-caisse.md` | L04 ; L22 | base, action |
| 2 | Décisions de l'éditeur › Paiements et avoirs | Paiement en ligne (étape 11) : | `module-06-ventes-et-caisse.md` | L82 | action |
| 3 | Décisions de l'éditeur › Paiements et avoirs | PILIQI ne pilote aucun terminal de paiement sur | `module-06-ventes-et-caisse.md` | L22 | action |
| 3 | Décisions de l'éditeur › Paiements et avoirs | À distance, le client paie une facture émise, | `module-06-ventes-et-caisse.md` | L82 | action |
| 3 | Décisions de l'éditeur › Paiements et avoirs | La contestation d'un paiement en ligne par la | `module-06-ventes-et-caisse.md` | L22 ; L82 | action |
| 3 | Décisions de l'éditeur › Paiements et avoirs | PILIQI enregistre seul le paiement en ligne, dès | `module-06-ventes-et-caisse.md` | L22 ; L82 | action |
| 3 | Décisions de l'éditeur › Paiements et avoirs | Un devis ne se paie pas en ligne | `module-06-ventes-et-caisse.md` ; `module-07-devis-et-envois.md` | L25 ; L82 | action |
| 3 | Décisions de l'éditeur › Paiements et avoirs | L'établissement paie les frais du prestataire sur son | `module-06-ventes-et-caisse.md` ; `module-10-charges-et-tva.md` | L34 ; L82 | action |
| 3 | Décisions de l'éditeur › Paiements et avoirs | Sa date de réception est le jour, au | `module-06-ventes-et-caisse.md` | L22 ; L82 | action |
| 2 | Décisions de l'éditeur › Paiements et avoirs | Acompte : | `module-06-ventes-et-caisse.md` | L21 ; L22 | calcul, action |
| 3 | Décisions de l'éditeur › Paiements et avoirs | Un acompte reçu avant la facture est un | `module-06-ventes-et-caisse.md` | L21 ; L22 | calcul, action |
| 3 | Décisions de l'éditeur › Paiements et avoirs | Paiement reçu avant tout document de sa vente | `module-06-ventes-et-caisse.md` | L21 ; L22 | calcul, action |
| 4 | Décisions de l'éditeur › Paiements et avoirs | reçu avant la livraison ou la prestation, c'est | `module-06-ventes-et-caisse.md` | L21 ; L22 | calcul, action |
| 4 | Décisions de l'éditeur › Paiements et avoirs | reçu après, il règle la facture, ou le | `module-06-ventes-et-caisse.md` | L21 ; L22 | calcul, action |
| 4 | Décisions de l'éditeur › Paiements et avoirs | exemples : un virement de 1 200,00 € | `module-06-ventes-et-caisse.md` | L21 ; L22 | calcul, action |
| 2 | Décisions de l'éditeur › Paiements et avoirs | Crédit d'avoir : | `module-06-ventes-et-caisse.md` | L22 | action |
| 3 | Décisions de l'éditeur › Paiements et avoirs | Il ne fait entrer aucun argent : il | `module-06-ventes-et-caisse.md` | L22 | action, écran ou geste |
| 3 | Décisions de l'éditeur › Paiements et avoirs | La TVA de services que rend le crédit | `tests-generaux.md` ; `module-06-ventes-et-caisse.md` | L22 | action |
| 2 | Décisions de l'éditeur › Paiements et avoirs | Correction d'un paiement : | `module-06-ventes-et-caisse.md` | L22 | action |
| 3 | Décisions de l'éditeur › Paiements et avoirs | Un paiement erroné se corrige par une contre-passation | `module-06-ventes-et-caisse.md` | L22 | action |
| 3 | Décisions de l'éditeur › Paiements et avoirs | À la contre-passation, le crédit d'avoir disponible du | `module-06-ventes-et-caisse.md` | L22 | action |
| 2 | Décisions de l'éditeur › Paiements et avoirs | Retours : | `module-06-ventes-et-caisse.md` | L23 | action |
| 3 | Décisions de l'éditeur › Paiements et avoirs | Rien n'est jamais remboursé : un retour donne | `module-06-ventes-et-caisse.md` | L23 | action |
| 3 | Décisions de l'éditeur › Paiements et avoirs | Le remboursement de la TVA au voyageur après | `module-06-ventes-et-caisse.md` | L23 | action |
| 3 | Décisions de l'éditeur › Paiements et avoirs | Exceptions à cet ordre d'imputation : le crédit | `module-06-ventes-et-caisse.md` | L23 | action |
| 2 | Décisions de l'éditeur › Paiements et avoirs | Bon d'avoir : | `module-06-ventes-et-caisse.md` | L23 | action |
| 3 | Décisions de l'éditeur › Paiements et avoirs | Un avoir fait au client comptoir sert de | `module-06-ventes-et-caisse.md` | L23 | action |
| 3 | Décisions de l'éditeur › Paiements et avoirs | Son crédit ne s'impute jamais sur une autre | `module-06-ventes-et-caisse.md` | L23 | action |
| 3 | Décisions de l'éditeur › Paiements et avoirs | L'avoir d'annulation d'un ticket transformé en facture n'est | `module-06-ventes-et-caisse.md` | L23 | action |
| 2 | Décisions de l'éditeur › Paiements et avoirs | Facture en retard : | `module-06-ventes-et-caisse.md` | L22 | action |
| 3 | Décisions de l'éditeur › Paiements et avoirs | Une facture en retard le reste tant qu'un | `module-06-ventes-et-caisse.md` | L22 | action |
| 3 | Décisions de l'éditeur › Paiements et avoirs | Réglée ou soldée par un avoir, même après | `module-06-ventes-et-caisse.md` | L22 | calcul |
| 2 | Décisions de l'éditeur › Paiements et avoirs | Retenue de garantie (établissement « Chantiers », décision | `module-06-ventes-et-caisse.md` ; `module-08-activites-des-etablissements.md` | L22 ; L32 | calcul |
| 3 | Décisions de l'éditeur › Paiements et avoirs | C'est la dernière part du dû de sa | `module-06-ventes-et-caisse.md` ; `module-08-activites-des-etablissements.md` | L22 ; L32 | calcul |
| 3 | Décisions de l'éditeur › Paiements et avoirs | Son encaissement rend exigible la TVA de sa | `module-06-ventes-et-caisse.md` ; `module-08-activites-des-etablissements.md` | L22 ; L32 | calcul |
| 2 | Décisions de l'éditeur › Paiements et avoirs | Dépôts de garantie (établissement « Location », décision | `module-08-activites-des-etablissements.md` | L33 | action |
| 3 | Décisions de l'éditeur › Paiements et avoirs | Un dépôt reçu ou rendu n'est ni une | `module-08-activites-des-etablissements.md` | L33 | action |
| 3 | Décisions de l'éditeur › Paiements et avoirs | Il désigne son contrat de location et son | `module-08-activites-des-etablissements.md` | L33 | action |
| 3 | Décisions de l'éditeur › Paiements et avoirs | La part gardée l'est avec son motif, par | `module-08-activites-des-etablissements.md` | L33 | action |
| 4 | Décisions de l'éditeur › Paiements et avoirs | pour un dommage au bien loué, une indemnité | `module-08-activites-des-etablissements.md` | L33 | action |
| 4 | Décisions de l'éditeur › Paiements et avoirs | pour régler une facture restée due du même | `module-08-activites-des-etablissements.md` | L33 | action |
| 4 | Décisions de l'éditeur › Paiements et avoirs | le reste se rend (voir l'exemple de « | `module-08-activites-des-etablissements.md` | L33 | action |
| 3 | Décisions de l'éditeur › Paiements et avoirs | Chaque geste porte le jeton du dépôt gardé | `module-01-socle.md` ; `module-08-activites-des-etablissements.md` | L08 ; L33 | concurrence |
| 3 | Décisions de l'éditeur › Paiements et avoirs | Un dépôt enregistré par erreur se corrige par | `module-08-activites-des-etablissements.md` | L33 | action |
| 1 | Décisions de l'éditeur | Demandes répétées : chaque émission, vente à la | `tests-generaux.md` ; `module-01-socle.md` ; `module-05-produits-achats-et-stock.md` ; `module-06-ventes-et-caisse.md` ; `module-07-devis-et-envois.md` ; `module-08-activites-des-etablissements.md` ; `module-10-charges-et-tva.md` | L08 ; L17 ; L21 ; L22 ; L23 ; L24 ; L25 ; L26 ; L27 ; L33 ; L35 | action, concurrence |
| 2 | Décisions de l'éditeur › Demandes répétées | Le visa et le remboursement de la détaxe, | `tests-generaux.md` ; `module-01-socle.md` ; `module-06-ventes-et-caisse.md` ; `module-10-charges-et-tva.md` | L08 ; L24 ; L35 | concurrence |
| 2 | Décisions de l'éditeur › Demandes répétées | Une demande répétée après une réponse perdue renvoie | `tests-generaux.md` ; `module-01-socle.md` | L08 | concurrence |
| 2 | Décisions de l'éditeur › Demandes répétées | Le même jeton avec une demande différente est | `tests-generaux.md` ; `module-01-socle.md` | L08 | concurrence |
| 2 | Décisions de l'éditeur › Demandes répétées | Les autres gestes sont protégés par leur état | `tests-generaux.md` ; `module-01-socle.md` | L08 | concurrence |

## `prix-et-tva.md`

| Niv. | Section | Extrait | Cahier des tests | Lots | Sorte |
| --- | --- | --- | --- | --- | --- |
| 1 | Façon de travailler | Lois fiscales : tout code de fiscalité, de | `module-03-parametres-fiscaux.md` ; `module-06-ventes-et-caisse.md` | L10 ; L16 | calcul |
| 2 | Façon de travailler › Lois fiscales | Une loi à venir déjà publiée s'applique d'elle-même | `module-03-parametres-fiscaux.md` ; `module-06-ventes-et-caisse.md` | L10 ; L16 | calcul |
| 1 | Décisions de l'éditeur | Prix et TVA des ventes : seul le | `module-06-ventes-et-caisse.md` | L16 | calcul |
| 2 | Décisions de l'éditeur › Prix et TVA des ventes | Le prix TTC d'un article fabriqué ou préparé | `module-04-catalogue.md` ; `module-06-ventes-et-caisse.md` | L15 ; L16 | calcul |
| 2 | Décisions de l'éditeur › Prix et TVA des ventes | Arrondi du prix de vente | `module-05-produits-achats-et-stock.md` | L19 | calcul |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | Le barème de l'établissement (Paramètres, « Prix de | `tests-generaux.md` ; `module-05-produits-achats-et-stock.md` | L19 | calcul |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | La formule se calcule sur le prix exact | `tests-generaux.md` ; `module-05-produits-achats-et-stock.md` | L19 | calcul |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | Ces trois formules restent celles du nouveau PILIQI | `module-05-produits-achats-et-stock.md` | L19 | action, écran ou geste |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | Un prix qui deviendrait 0 € (pour un | `module-05-produits-achats-et-stock.md` | L19 | action |
| 2 | Décisions de l'éditeur › Prix et TVA des ventes | Taux de TVA | `module-06-ventes-et-caisse.md` | L16 | calcul |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | Le taux de TVA se choisit dans la | `module-06-ventes-et-caisse.md` | L16 | calcul |
| 4 | Décisions de l'éditeur › Prix et TVA des ventes | Ce territoire est celui de l'établissement pour une | `module-06-ventes-et-caisse.md` | L16 ; L21 | calcul |
| 4 | Décisions de l'éditeur › Prix et TVA des ventes | Dans un établissement de la métropole, la vente | `module-06-ventes-et-caisse.md` | L16 | action |
| 4 | Décisions de l'éditeur › Prix et TVA des ventes | Métropole continentale : 20 %, 10 %, 5,5 | `module-06-ventes-et-caisse.md` | L16 | calcul |
| 4 | Décisions de l'éditeur › Prix et TVA des ventes | Corse : 20 %, 13 % (produits pétroliers), | `module-06-ventes-et-caisse.md` | L16 | calcul |
| 4 | Décisions de l'éditeur › Prix et TVA des ventes | Guadeloupe, Martinique et La Réunion : 8,5 %, | `module-06-ventes-et-caisse.md` | L16 | calcul |
| 4 | Décisions de l'éditeur › Prix et TVA des ventes | La liste est datée et se met à | `module-06-ventes-et-caisse.md` | L16 | action |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | 0 % se choisit seulement avec son fondement | `module-06-ventes-et-caisse.md` | L16 | calcul |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | Un bien qui relève de plusieurs taux dérogatoires | `module-06-ventes-et-caisse.md` | L16 | calcul |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | Territoires de la TVA, Guyane, Mayotte, Saint-Martin, Saint-Barthélemy | `module-06-ventes-et-caisse.md` | L16 ; L21 | calcul |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | Une ligne de produit ou d'article fabriqué prend | `module-06-ventes-et-caisse.md` | L16 | calcul |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | Restauration (décision du 08/12/2026 ; taux de la | `module-06-ventes-et-caisse.md` ; `module-08-activites-des-etablissements.md` | L16 ; L30 | calcul |
| 4 | Décisions de l'éditeur › Prix et TVA des ventes | Chaque article y a deux taux, que PILIQI | `module-06-ventes-et-caisse.md` ; `module-08-activites-des-etablissements.md` | L16 ; L30 | calcul |
| 5 | Décisions de l'éditeur › Prix et TVA des ventes | métropole continentale : sur place, 10 % pour | `module-06-ventes-et-caisse.md` ; `module-08-activites-des-etablissements.md` | L16 ; L30 | calcul |
| 5 | Décisions de l'éditeur › Prix et TVA des ventes | Corse : sur place, 10 % pour tout, | `module-06-ventes-et-caisse.md` ; `module-08-activites-des-etablissements.md` | L16 ; L30 | calcul |
| 5 | Décisions de l'éditeur › Prix et TVA des ventes | Guadeloupe, Martinique et La Réunion : 2,1 % | `module-06-ventes-et-caisse.md` ; `module-08-activites-des-etablissements.md` | L16 ; L30 | calcul |
| 5 | Décisions de l'éditeur › Prix et TVA des ventes | à emporter, partout, les confiseries, certains chocolats, la | `module-06-ventes-et-caisse.md` ; `module-08-activites-des-etablissements.md` | L16 ; L30 | calcul |
| 4 | Décisions de l'éditeur › Prix et TVA des ventes | La frontière entre « à consommer tout de | `module-06-ventes-et-caisse.md` ; `module-08-activites-des-etablissements.md` | L16 ; L30 | calcul |
| 4 | Décisions de l'éditeur › Prix et TVA des ventes | Un menu à prix unique qui mêle plusieurs | `module-06-ventes-et-caisse.md` ; `module-08-activites-des-etablissements.md` | L16 ; L30 | calcul |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | Hébergement : la nuitée d'un établissement « Hébergement | `module-06-ventes-et-caisse.md` ; `module-08-activites-des-etablissements.md` | L16 ; L31 | calcul |
| 4 | Décisions de l'éditeur › Prix et TVA des ventes | Le petit-déjeuner et les repas suivent la restauration | `module-06-ventes-et-caisse.md` ; `module-08-activites-des-etablissements.md` | L16 ; L31 | calcul |
| 4 | Décisions de l'éditeur › Prix et TVA des ventes | En Corse, une pension ou une demi-pension à | `module-06-ventes-et-caisse.md` ; `module-08-activites-des-etablissements.md` | L16 ; L31 | calcul |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | Travaux dans un logement : dans un établissement | `module-06-ventes-et-caisse.md` ; `module-08-activites-des-etablissements.md` | L16 ; L32 | calcul |
| 4 | Décisions de l'éditeur › Prix et TVA des ventes | En Corse, toute ligne de travaux immobiliers prend | `module-06-ventes-et-caisse.md` ; `module-08-activites-des-etablissements.md` | L16 ; L32 | calcul |
| 2 | Décisions de l'éditeur › Prix et TVA des ventes | Remises et prix dérogatoires | `module-04-catalogue.md` ; `module-06-ventes-et-caisse.md` | L15 ; L16 | action |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | Accorder une remise, fixer le prix d'un service | `module-04-catalogue.md` ; `module-06-ventes-et-caisse.md` | L15 ; L16 | action |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | Les responsables de l'établissement et le propriétaire l'ont | `module-04-catalogue.md` ; `module-06-ventes-et-caisse.md` | L15 ; L16 | action |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | Elle est précochée pour les administrateurs, pour qui | `module-04-catalogue.md` ; `module-06-ventes-et-caisse.md` | L15 ; L16 | action |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | Elle n'est jamais précochée pour les vendeurs et | `module-04-catalogue.md` ; `module-06-ventes-et-caisse.md` | L15 ; L16 | action |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | Changer le produit, la quantité ou le prix | `module-04-catalogue.md` ; `module-06-ventes-et-caisse.md` | L15 ; L16 | action |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | Sans elle, une ligne de produit prend le | `module-04-catalogue.md` ; `module-06-ventes-et-caisse.md` | L15 ; L16 | calcul |
| 2 | Décisions de l'éditeur › Prix et TVA des ventes | Calcul d'une vente | `module-06-ventes-et-caisse.md` ; `module-08-activites-des-etablissements.md` | L16 ; L30 ; L31 | calcul |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | Toute vente, à un particulier comme à un | `module-06-ventes-et-caisse.md` ; `module-08-activites-des-etablissements.md` | L16 ; L30 ; L31 | calcul |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | Le TTC de chaque ligne est quantité × | `module-06-ventes-et-caisse.md` ; `module-08-activites-des-etablissements.md` | L16 ; L30 ; L31 | calcul |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | Les lignes de débours et de taxe de | `module-06-ventes-et-caisse.md` ; `module-08-activites-des-etablissements.md` | L16 ; L31 | calcul |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | Seule exception légale : la TVA et le | `module-06-ventes-et-caisse.md` ; `module-12-livre-de-police.md` | L16 ; L43 | calcul |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | La TVA de chaque ligne est son TTC | `tests-generaux.md` ; `module-06-ventes-et-caisse.md` ; `module-08-activites-des-etablissements.md` | L16 ; L30 ; L31 | calcul |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | Pour chaque taux, la TVA du taux est | `tests-generaux.md` ; `module-06-ventes-et-caisse.md` ; `module-08-activites-des-etablissements.md` | L16 ; L30 ; L31 | calcul, écran ou geste |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | Quand la somme des TVA des lignes d'un | `tests-generaux.md` ; `module-06-ventes-et-caisse.md` ; `module-08-activites-des-etablissements.md` | L16 ; L30 ; L31 | calcul |
| 4 | Décisions de l'éditeur › Prix et TVA des ventes | Une somme trop haute retire un centime de | `module-06-ventes-et-caisse.md` ; `module-08-activites-des-etablissements.md` | L16 ; L30 ; L31 | calcul |
| 4 | Décisions de l'éditeur › Prix et TVA des ventes | Une somme trop basse en ajoute un à | `module-06-ventes-et-caisse.md` ; `module-08-activites-des-etablissements.md` | L16 ; L30 ; L31 | calcul |
| 4 | Décisions de l'éditeur › Prix et TVA des ventes | À égalité, la ligne au plus gros TTC, | `module-06-ventes-et-caisse.md` ; `module-08-activites-des-etablissements.md` | L16 ; L30 ; L31 | calcul |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | La TVA de chaque taux s'écarte ainsi de | `module-06-ventes-et-caisse.md` ; `module-08-activites-des-etablissements.md` | L16 ; L30 ; L31 | calcul |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | Exemples : 9,99 € TTC à 20 % | `tests-generaux.md` ; `module-06-ventes-et-caisse.md` ; `module-08-activites-des-etablissements.md` | L16 ; L30 ; L31 | calcul |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | Un même panier a les mêmes montants pour | `module-06-ventes-et-caisse.md` ; `module-08-activites-des-etablissements.md` | L16 ; L30 ; L31 | action |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | Deux lignes de produits ou de services différents, | `module-06-ventes-et-caisse.md` ; `module-08-activites-des-etablissements.md` | L16 ; L30 ; L31 | calcul |
| 2 | Décisions de l'éditeur › Prix et TVA des ventes | PU HT enregistré | `module-06-ventes-et-caisse.md` ; `module-09-facture-electronique.md` | L16 ; L39 | calcul |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | Le PU HT d'une ligne est son PU | `tests-generaux.md` ; `module-06-ventes-et-caisse.md` ; `module-09-facture-electronique.md` | L16 ; L39 | calcul |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | La quantité × le PU HT, moins la | `module-06-ventes-et-caisse.md` ; `module-09-facture-electronique.md` | L16 ; L39 | calcul |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | Il reste celui de la facture électronique. | `module-06-ventes-et-caisse.md` ; `module-09-facture-electronique.md` | L16 ; L39 | action |
| 2 | Décisions de l'éditeur › Prix et TVA des ventes | PU HT affiché | `module-06-ventes-et-caisse.md` | L16 | calcul, écran ou geste |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | Une ligne sur la marge ne montre nulle | `module-06-ventes-et-caisse.md` | L16 | calcul, écran ou geste |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | Partout où PILIQI le montre (fiches des produits | `module-06-ventes-et-caisse.md` | L16 | calcul, écran ou geste |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | Il vaut son PU TTC moins la TVA | `tests-generaux.md` ; `module-06-ventes-et-caisse.md` | L16 | calcul |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | Seul le PDF d'un document qui montre le | `module-06-ventes-et-caisse.md` | L16 | calcul, écran ou geste |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | Tout autre prix unitaire de vente montré en | `module-06-ventes-et-caisse.md` | L16 | calcul, écran ou geste |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | La note de calcul imprimée sous les lignes | `module-06-ventes-et-caisse.md` | L16 | calcul |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | Partout où elle accompagne un PU HT (la | `module-06-ventes-et-caisse.md` | L16 | calcul, écran ou geste |
| 2 | Décisions de l'éditeur › Prix et TVA des ventes | Retours et avoirs | `module-06-ventes-et-caisse.md` | L23 | action |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | Un retour rend, pour tous les articles d'une | `tests-generaux.md` ; `module-06-ventes-et-caisse.md` | L23 | calcul |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | Le retour de toute la ligne rend exactement | `module-06-ventes-et-caisse.md` | L23 | action |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | Dans un avoir, la TVA de chaque taux | `tests-generaux.md` ; `module-06-ventes-et-caisse.md` | L23 | calcul |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | Bornes : ce qui reste garde une TVA | `module-06-ventes-et-caisse.md` | L23 | calcul |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | L'avoir qui solde une ligne, comme celui qui | `module-06-ventes-et-caisse.md` | L23 | calcul |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | Faute d'assez de lignes rendues en partie qui | `module-06-ventes-et-caisse.md` | L23 | calcul |
| 2 | Décisions de l'éditeur › Prix et TVA des ventes | Acomptes | `module-06-ventes-et-caisse.md` | L21 ; L22 | calcul |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | La TVA d'un acompte reçu avant la facture, | `module-06-ventes-et-caisse.md` | L21 ; L22 | calcul |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | Les acomptes d'un devis se répartissent sur ses | `module-06-ventes-et-caisse.md` ; `module-07-devis-et-envois.md` | L22 ; L25 | calcul |
| 4 | Décisions de l'éditeur › Prix et TVA des ventes | Les biens et les services portent leur TVA | `module-06-ventes-et-caisse.md` ; `module-07-devis-et-envois.md` | L22 ; L25 | calcul |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | La facture finale se calcule comme toute vente, | `module-06-ventes-et-caisse.md` | L21 ; L22 | calcul |
| 4 | Décisions de l'éditeur › Prix et TVA des ventes | Ses acomptes s'y répartissent de nouveau, en cumul, | `module-06-ventes-et-caisse.md` | L21 ; L22 | calcul |
| 4 | Décisions de l'éditeur › Prix et TVA des ventes | La TVA qui reste à chaque taux, exigible | `module-06-ventes-et-caisse.md` | L21 ; L22 | calcul |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | Le TTC d'une facture finale n'est jamais inférieur | `module-06-ventes-et-caisse.md` | L21 ; L22 | calcul |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | Exemples : | `module-06-ventes-et-caisse.md` | L21 ; L22 | calcul |
| 4 | Décisions de l'éditeur › Prix et TVA des ventes | un devis de 1 000,00 € TTC à | `module-06-ventes-et-caisse.md` | L21 ; L22 | calcul |
| 4 | Décisions de l'éditeur › Prix et TVA des ventes | un devis de 1 100,00 € (1 000,00 | `module-06-ventes-et-caisse.md` | L21 ; L22 | calcul |
| 2 | Décisions de l'éditeur › Prix et TVA des ventes | Chantiers (établissement « Chantiers », décision du 08/12/2026) | `module-08-activites-des-etablissements.md` | L32 | calcul |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | Une facture de situation facture l'avancement depuis la | `tests-generaux.md` ; `module-08-activites-des-etablissements.md` | L32 | calcul |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | La TVA et le HT de chaque ligne | `tests-generaux.md` ; `module-08-activites-des-etablissements.md` | L32 | calcul |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | Un avoir sur une situation dit, pour chaque | `module-08-activites-des-etablissements.md` | L32 | calcul |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | La retenue de garantie est au plus 5 | `tests-generaux.md` ; `module-08-activites-des-etablissements.md` | L32 | calcul |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | Elle ne change ni le TTC, ni la | `tests-generaux.md` ; `module-08-activites-des-etablissements.md` | L32 | calcul |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | Les acomptes d'un chantier s'imputent sur ses situations | `module-08-activites-des-etablissements.md` | L32 | calcul |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | Exemple : un devis de 20 000,00 € | `tests-generaux.md` ; `module-08-activites-des-etablissements.md` | L32 | calcul |
| 2 | Décisions de l'éditeur › Prix et TVA des ventes | Biens et services | `module-06-ventes-et-caisse.md` ; `module-10-charges-et-tva.md` | L16 ; L22 ; L35 | calcul |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | Une ligne de produit ou d'article fabriqué ou | `module-06-ventes-et-caisse.md` ; `module-10-charges-et-tva.md` | L16 ; L22 ; L35 | calcul |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | Une livraison de biens a sa TVA exigible | `module-06-ventes-et-caisse.md` ; `module-10-charges-et-tva.md` | L16 ; L22 ; L35 | calcul |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | Exemple : un banquet de 2 200,00 € | `module-06-ventes-et-caisse.md` ; `module-10-charges-et-tva.md` | L16 ; L22 ; L35 | calcul |
| 2 | Décisions de l'éditeur › Prix et TVA des ventes | Ventes exonérées et franchise | `module-06-ventes-et-caisse.md` | L16 ; L21 | action |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | Une vente exonérée (export, livraison vers un autre | `module-06-ventes-et-caisse.md` | L16 ; L21 | calcul |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | Motifs d'exonération (décision du 08/12/2026) : une ligne | `module-06-ventes-et-caisse.md` | L16 ; L21 | action |
| 4 | Décisions de l'éditeur › Prix et TVA des ventes | La liste ne s'ouvre qu'aux motifs que la | `module-06-ventes-et-caisse.md` | L16 ; L21 | action |
| 4 | Décisions de l'éditeur › Prix et TVA des ventes | Premiers motifs : soins à finalité thérapeutique des | `module-06-ventes-et-caisse.md` | L16 ; L21 | action |
| 4 | Décisions de l'éditeur › Prix et TVA des ventes | Une ligne exonérée n'a pas de TVA : | `module-06-ventes-et-caisse.md` | L16 ; L21 | calcul |
| 4 | Décisions de l'éditeur › Prix et TVA des ventes | Une ligne exonérée par un motif des anciens | `module-06-ventes-et-caisse.md` | L16 ; L21 | action |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | Sous le régime « activité exonérée de TVA | `module-03-parametres-fiscaux.md` ; `module-06-ventes-et-caisse.md` | L10 ; L16 | calcul |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | Un établissement en franchise en base vend à | `module-03-parametres-fiscaux.md` ; `module-06-ventes-et-caisse.md` | L10 ; L16 | calcul |
| 2 | Décisions de l'éditeur › Prix et TVA des ventes | Sommes hors vente | `module-08-activites-des-etablissements.md` | L31 ; L33 | calcul |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | Débours : toute facture, dans tout établissement, peut | `module-06-ventes-et-caisse.md` | L16 ; L21 | calcul |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | Taxe de séjour au réel (établissement « Hébergement | `module-08-activites-des-etablissements.md` | L31 | calcul |
| 4 | Décisions de l'éditeur › Prix et TVA des ventes | l'établissement saisit, pour chaque catégorie et chaque période, | `module-08-activites-des-etablissements.md` | L31 | calcul |
| 4 | Décisions de l'éditeur › Prix et TVA des ventes | tarif proportionnel par personne, pour chaque nuit = | `tests-generaux.md` ; `module-08-activites-des-etablissements.md` | L31 | calcul |
| 4 | Décisions de l'éditeur › Prix et TVA des ventes | chaque ticket ou facture d'hébergement porte une ligne | `module-08-activites-des-etablissements.md` | L31 | calcul |
| 4 | Décisions de l'éditeur › Prix et TVA des ventes | sont exonérés les mineurs, les saisonniers employés dans | `module-08-activites-des-etablissements.md` | L31 | calcul |
| 4 | Décisions de l'éditeur › Prix et TVA des ventes | PILIQI établit l'état de chaque période, avec ce | `module-08-activites-des-etablissements.md` | L31 | calcul |
| 4 | Décisions de l'éditeur › Prix et TVA des ventes | exemples : deux adultes et un enfant, trois | `tests-generaux.md` ; `module-08-activites-des-etablissements.md` | L31 | calcul |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | Taxe de séjour au forfait (mêmes établissements) : | `module-08-activites-des-etablissements.md` | L31 | calcul |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | Dépôts de garantie (établissement « Location ») : | `module-08-activites-des-etablissements.md` | L33 | calcul |
| 4 | Décisions de l'éditeur › Prix et TVA des ventes | pour un dommage au bien loué, c'est une | `module-08-activites-des-etablissements.md` | L33 | calcul |
| 4 | Décisions de l'éditeur › Prix et TVA des ventes | pour régler une facture restée due du même | `module-08-activites-des-etablissements.md` | L33 | calcul |
| 4 | Décisions de l'éditeur › Prix et TVA des ventes | le reste se rend ; | `module-08-activites-des-etablissements.md` | L33 | calcul |
| 4 | Décisions de l'éditeur › Prix et TVA des ventes | exemple : dépôt de 500,00 €, loyer impayé | `module-08-activites-des-etablissements.md` | L33 | calcul |
| 2 | Décisions de l'éditeur › Prix et TVA des ventes | TVA sur la marge (biens d'occasion) | `module-12-livre-de-police.md` | L43 | calcul |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | Hors franchise en base, se taxent de plein | `module-12-livre-de-police.md` | L43 | calcul |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | Taux : celui que le bien aurait neuf | `module-12-livre-de-police.md` | L43 | calcul |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | Base, objet par objet : la marge d'une | `tests-generaux.md` ; `module-12-livre-de-police.md` | L43 | calcul |
| 4 | Décisions de l'éditeur › Prix et TVA des ventes | Le prix d'achat est celui que facture le | `module-12-livre-de-police.md` | L43 | calcul |
| 4 | Décisions de l'éditeur › Prix et TVA des ventes | Une marge négative donne une base nulle et | `module-12-livre-de-police.md` | L43 | calcul |
| 4 | Décisions de l'éditeur › Prix et TVA des ventes | Un objet dont le prix d'achat n'a aucune | `module-12-livre-de-police.md` | L43 | calcul |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | Calcul : la ligne se calcule une seule | `module-12-livre-de-police.md` | L43 | calcul |
| 4 | Décisions de l'éditeur › Prix et TVA des ventes | Sa TVA est sa base (sa marge, zéro | `tests-generaux.md` ; `module-12-livre-de-police.md` | L43 | calcul |
| 4 | Décisions de l'éditeur › Prix et TVA des ventes | Les lignes sur la marge se totalisent à | `tests-generaux.md` ; `module-12-livre-de-police.md` | L43 | calcul |
| 4 | Décisions de l'éditeur › Prix et TVA des ventes | Exemples à 20 % en métropole : acheté | `module-12-livre-de-police.md` | L43 | calcul |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | La ligne garde sa marge, son taux, sa | `module-12-livre-de-police.md` | L43 | calcul |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | Option pour le régime général : la case | `module-12-livre-de-police.md` | L43 | calcul |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | Aucun document que voit le client ne montre | `module-12-livre-de-police.md` | L43 | calcul |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | Dépôt-vente : un objet déposé se vend seulement | `module-12-livre-de-police.md` | L44 | calcul |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | Globalisation : un réglage daté de la société, | `module-12-livre-de-police.md` | L44 | calcul |
| 4 | Décisions de l'éditeur › Prix et TVA des ventes | La ligne n'a alors ni marge ni TVA | `module-12-livre-de-police.md` | L44 | calcul |
| 4 | Décisions de l'éditeur › Prix et TVA des ventes | À la clôture de la période, un relevé | `tests-generaux.md` ; `module-12-livre-de-police.md` | L44 | calcul |
| 4 | Décisions de l'éditeur › Prix et TVA des ventes | C'est une des exceptions écrites à la règle | `module-12-livre-de-police.md` | L44 | calcul |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | L'option pour le régime général et la globalisation | `module-12-livre-de-police.md` | L44 | calcul |
| 2 | Décisions de l'éditeur › Prix et TVA des ventes | Achats | `module-05-produits-achats-et-stock.md` | L17 ; L18 | action |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | Un achat garde les montants qu'écrit la facture | `tests-generaux.md` ; `module-05-produits-achats-et-stock.md` | L17 | calcul, écran ou geste |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | PILIQI propose le HT de chaque ligne (quantité | `tests-generaux.md` ; `module-05-produits-achats-et-stock.md` | L17 | calcul |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | Un achat importé d'une facture électronique prend ses | `module-05-produits-achats-et-stock.md` | L17 | calcul |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | PILIQI accepte ces montants sans rien demander jusqu'à | `tests-generaux.md` ; `module-05-produits-achats-et-stock.md` | L17 | calcul |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | Au-delà, une confirmation, inscrite au journal d'audit, marque | `module-05-produits-achats-et-stock.md` | L17 | action |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | La TVA du taux se répartit sur ses | `module-05-produits-achats-et-stock.md` | L17 | calcul |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | Un avoir fournisseur garde de même les montants | `module-05-produits-achats-et-stock.md` | L17 ; L18 | calcul |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | Une TVA autoliquidée que PILIQI ne sait pas | `module-05-produits-achats-et-stock.md` | L17 | calcul |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | Une facture d'un fournisseur d'un autre État membre | `module-05-produits-achats-et-stock.md` ; `module-10-charges-et-tva.md` | L17 ; L35 | action |
| 2 | Décisions de l'éditeur › Prix et TVA des ventes | Sommes enregistrées | `module-06-ventes-et-caisse.md` | L16 | calcul |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | Ensuite plus rien ne s'arrondit ni ne se | `module-06-ventes-et-caisse.md` ; `module-10-charges-et-tva.md` ; `module-11-tableaux-de-bord.md` | L16 ; L26 ; L29 ; L35 | calcul |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | Une clôture, un relevé, un tableau de bord | `module-06-ventes-et-caisse.md` ; `module-10-charges-et-tva.md` ; `module-11-tableaux-de-bord.md` | L16 ; L26 ; L29 ; L35 | calcul |
| 3 | Décisions de l'éditeur › Prix et TVA des ventes | Les montants se calculent en centimes entiers, et | `tests-generaux.md` ; `module-06-ventes-et-caisse.md` | L16 ; L21 ; L26 | calcul, général |

## `societe-et-etablissements.md`

| Niv. | Section | Extrait | Cahier des tests | Lots | Sorte |
| --- | --- | --- | --- | --- | --- |
| 1 | Décisions de l'éditeur | Société ou établissement suspendu, fermé, résilié ou révoqué | `module-01-socle.md` | L11 | action |
| 2 | Décisions de l'éditeur › Société ou établissement suspendu, fermé, résilié … | Clôtures, statuts, e-reporting des établissements et preuves d'exonération | `module-01-socle.md` | L11 | action |
| 2 | Décisions de l'éditeur › Société ou établissement suspendu, fermé, résilié … | Une société suspendue ou résiliée met tous ses | `module-01-socle.md` | L11 | action |
| 2 | Décisions de l'éditeur › Société ou établissement suspendu, fermé, résilié … | Dans une société suspendue, résiliée ou révoquée, fermer | `module-01-socle.md` | L11 | action |
| 2 | Décisions de l'éditeur › Société ou établissement suspendu, fermé, résilié … | La société ferme elle-même un établissement et le | `module-01-socle.md` | L11 | action |
| 3 | Décisions de l'éditeur › Société ou établissement suspendu, fermé, résilié … | La fermeture et la réouverture refusent tout champ | `module-01-socle.md` | L11 | action |
| 2 | Décisions de l'éditeur › Société ou établissement suspendu, fermé, résilié … | La carte d'un établissement fermé dit « Fermé | `module-01-socle.md` | L11 | écran ou geste |
| 2 | Décisions de l'éditeur › Société ou établissement suspendu, fermé, résilié … | Seul le propriétaire cède un établissement (nom de | `module-01-socle.md` | L11 | action |
| 3 | Décisions de l'éditeur › Société ou établissement suspendu, fermé, résilié … | « Céder » ne se montre qu'au propriétaire | `module-01-socle.md` | L11 | action, écran ou geste |
| 2 | Décisions de l'éditeur › Société ou établissement suspendu, fermé, résilié … | Une société et un établissement ne se suppriment | `module-01-socle.md` | L03 ; L11 | base |
| 1 | Décisions de l'éditeur | Établissements, toutes les entreprises de France (décision du | `module-01-socle.md` | L11 | action |
| 2 | Décisions de l'éditeur › Établissements, toutes les entreprises de France … | PILIQI parle d'établissements, jamais de magasins, partout : | `tests-generaux.md` | L01 | général |
| 2 | Décisions de l'éditeur › Établissements, toutes les entreprises de France … | Toute société, quel que soit son métier, fait | `module-01-socle.md` ; `module-06-ventes-et-caisse.md` | L11 ; L21 | action |
| 2 | Décisions de l'éditeur › Établissements, toutes les entreprises de France … | Les deux types de société et les six | `module-01-socle.md` ; `module-02-inscription-et-connexion.md` | L03 ; L09 ; L11 | base |
| 2 | Décisions de l'éditeur › Établissements, toutes les entreprises de France … | Toute vente se fait dans un établissement : | `module-06-ventes-et-caisse.md` ; `module-11-tableaux-de-bord.md` | L21 ; L36 | action |
| 1 | Décisions de l'éditeur | Société et établissements : chaque société (un SIREN, | `module-02-inscription-et-connexion.md` | L09 | action |
| 2 | Décisions de l'éditeur › Société et établissements | Premier établissement : | `module-01-socle.md` ; `module-02-inscription-et-connexion.md` | L09 ; L11 | action |
| 3 | Décisions de l'éditeur › Société et établissements | Sur la page du lien d'inscription, une fois | `module-01-socle.md` ; `module-02-inscription-et-connexion.md` | L09 ; L11 | action |
| 3 | Décisions de l'éditeur › Société et établissements | Pour une société invitée par un cabinet d'expertise | `module-01-socle.md` ; `module-02-inscription-et-connexion.md` | L09 ; L11 | action |
| 3 | Décisions de l'éditeur › Société et établissements | Un établissement en diffusion partielle (adresse exacte cachée | `module-01-socle.md` ; `module-02-inscription-et-connexion.md` | L09 ; L11 | action |
| 3 | Décisions de l'éditeur › Société et établissements | Un commerçant ambulant, un artisan qui travaille chez | `module-01-socle.md` ; `module-02-inscription-et-connexion.md` | L09 ; L11 | action |
| 2 | Décisions de l'éditeur › Société et établissements | Création des autres établissements : | `module-01-socle.md` | L11 | action |
| 3 | Décisions de l'éditeur › Société et établissements | Ils se créent dans l'espace d'administration de la | `module-01-socle.md` | L11 | action |
| 3 | Décisions de l'éditeur › Société et établissements | Le SIRET, à clé de contrôle valide, actif | `module-01-socle.md` | L11 | action |
| 3 | Décisions de l'éditeur › Société et établissements | La création contrôle tout ce qui est propre | `module-01-socle.md` | L11 | action |
| 3 | Décisions de l'éditeur › Société et établissements | À la création, PILIQI propose la liste des | `module-01-socle.md` | L11 | action |
| 3 | Décisions de l'éditeur › Société et établissements | La liste des établissements du répertoire ne se | `module-01-socle.md` | L11 | action |
| 3 | Décisions de l'éditeur › Société et établissements | Aucun établissement ne rejoint une société par la | `module-01-socle.md` | L11 | action |
| 2 | Décisions de l'éditeur › Société et établissements | Territoires : | `module-01-socle.md` ; `module-02-inscription-et-connexion.md` ; `module-03-parametres-fiscaux.md` ; `module-06-ventes-et-caisse.md` | L02 ; L09 ; L10 ; L11 ; L16 | action |
| 3 | Décisions de l'éditeur › Société et établissements | Les territoires de la TVA sont la métropole, | `module-01-socle.md` ; `module-03-parametres-fiscaux.md` | L02 ; L10 ; L11 | action |
| 3 | Décisions de l'éditeur › Société et établissements | Guyane et Mayotte entrent dans PILIQI : la | `module-01-socle.md` ; `module-06-ventes-et-caisse.md` | L02 ; L11 ; L16 | action |
| 3 | Décisions de l'éditeur › Société et établissements | Saint-Martin, Saint-Barthélemy et Saint-Pierre-et-Miquelon entrent dans PILIQI (décision | `module-01-socle.md` ; `module-06-ventes-et-caisse.md` | L02 ; L11 ; L16 | action |
| 3 | Décisions de l'éditeur › Société et établissements | Les entreprises de Nouvelle-Calédonie, de Polynésie française et | `module-01-socle.md` ; `module-02-inscription-et-connexion.md` | L09 ; L11 | action |
| 2 | Décisions de l'éditeur › Société et établissements | L'abonnement (étape 12) compte les établissements de toute | `module-19-ecrans-communs.md` | L83 | action |
| 2 | Décisions de l'éditeur › Société et établissements | Une société membre d'un assujetti unique (groupe TVA, | `module-02-inscription-et-connexion.md` ; `module-03-parametres-fiscaux.md` | L09 ; L10 | action |
| 2 | Décisions de l'éditeur › Société et établissements | Régime de TVA obligatoire : | `module-03-parametres-fiscaux.md` | L10 | action |
| 3 | Décisions de l'éditeur › Société et établissements | Il n'est exigé que pour les opérations des | `module-03-parametres-fiscaux.md` | L10 | action |
| 3 | Décisions de l'éditeur › Société et établissements | Tant que le régime de TVA de la | `module-03-parametres-fiscaux.md` | L10 | action |
| 3 | Décisions de l'éditeur › Société et établissements | L'« À faire » de l'espace de la | `module-03-parametres-fiscaux.md` | L10 | action |
| 3 | Décisions de l'éditeur › Société et établissements | Une fois choisi, il ne redevient jamais vide | `module-03-parametres-fiscaux.md` | L10 | action |
| 2 | Décisions de l'éditeur › Société et établissements | Numéro d'identification TGCA (décision du 08/12/2026) : il | `module-03-parametres-fiscaux.md` ; `module-06-ventes-et-caisse.md` | L10 ; L21 | base, action |
| 2 | Décisions de l'éditeur › Société et établissements | Rythme de la CA3 (voir « TVA exigible | `module-03-parametres-fiscaux.md` ; `module-10-charges-et-tva.md` | L10 ; L35 | action |
| 2 | Décisions de l'éditeur › Société et établissements | Identité et réglages communs : | `module-03-parametres-fiscaux.md` | L10 | action |
| 3 | Décisions de l'éditeur › Société et établissements | La société porte l'identité légale (raison sociale, forme | `module-03-parametres-fiscaux.md` | L10 | action |
| 3 | Décisions de l'éditeur › Société et établissements | Elle a un seul propriétaire dans PILIQI, même | `module-03-parametres-fiscaux.md` | L10 | action |
| 3 | Décisions de l'éditeur › Société et établissements | Elle porte aussi les réglages fiscaux communs : | `module-03-parametres-fiscaux.md` | L10 | action |
| 4 | Décisions de l'éditeur › Société et établissements | le régime de TVA, pour une société qui | `module-03-parametres-fiscaux.md` | L10 | base, calcul |
| 4 | Décisions de l'éditeur › Société et établissements | le remboursement forfaitaire agricole (exploitant sous 46 000 | `module-03-parametres-fiscaux.md` | L10 | base |
| 4 | Décisions de l'éditeur › Société et établissements | le régime simplifié d'imposition n'existe plus depuis le | `module-03-parametres-fiscaux.md` | L10 | action |
| 4 | Décisions de l'éditeur › Société et établissements | l'option pour les débits, les motifs d'exonération qu'elle | `module-03-parametres-fiscaux.md` | L10 | calcul |
| 4 | Décisions de l'éditeur › Société et établissements | pour une société qui a un établissement de | `module-03-parametres-fiscaux.md` | L10 | action |
| 3 | Décisions de l'éditeur › Société et établissements | Plafonds de la franchise en base (CIBS L. | `module-03-parametres-fiscaux.md` | L10 | base |
| 4 | Décisions de l'éditeur › Société et établissements | PILIQI tient pour la société, en centimes HT, | `module-03-parametres-fiscaux.md` | L10 | calcul |
| 5 | Décisions de l'éditeur › Société et établissements | N'y entrent ni une ligne de nature « | `module-03-parametres-fiscaux.md` | L10 | action |
| 5 | Décisions de l'éditeur › Société et établissements | Exemple : un consultant en franchise facture en | `module-03-parametres-fiscaux.md` | L10 | action |
| 4 | Décisions de l'éditeur › Société et établissements | Plafonds : 85 000 € l'année précédente et | `module-03-parametres-fiscaux.md` | L10 | action |
| 5 | Décisions de l'éditeur › Société et établissements | Chaque fiche de service et d'article fabriqué ou | `module-03-parametres-fiscaux.md` | L10 | action |
| 4 | Décisions de l'éditeur › Société et établissements | L'année du début d'activité, chaque plafond se proratise | `module-03-parametres-fiscaux.md` | L10 | calcul |
| 4 | Décisions de l'éditeur › Société et établissements | Au plafond de l'année précédente (85 000 €, | `module-03-parametres-fiscaux.md` | L10 | action |
| 4 | Décisions de l'éditeur › Société et établissements | La vente qui ferait dépasser un plafond de | `module-03-parametres-fiscaux.md` | L10 | action |
| 4 | Décisions de l'éditeur › Société et établissements | Dans un établissement, le refus ne donne aucun | `module-03-parametres-fiscaux.md` | L10 | base |
| 4 | Décisions de l'éditeur › Société et établissements | PILIQI ne voit pas les ventes faites hors | `module-03-parametres-fiscaux.md` | L10 | base |
| 3 | Décisions de l'éditeur › Société et établissements | Une société qui ne fait que des opérations | `module-03-parametres-fiscaux.md` | L10 | action |
| 3 | Décisions de l'éditeur › Société et établissements | Chaque changement d'un réglage qui touche la conformité | `module-03-parametres-fiscaux.md` | L10 | action |
| 2 | Décisions de l'éditeur › Société et établissements | Établissements : | `module-01-socle.md` ; `module-06-ventes-et-caisse.md` | L11 ; L21 ; L22 ; L23 | base, action |
| 3 | Décisions de l'éditeur › Société et établissements | Chacun garde sa caisse, ses stocks, ses ventes, | `module-01-socle.md` | L11 | base |
| 3 | Décisions de l'éditeur › Société et établissements | Il a un code court, unique dans la | `module-01-socle.md` ; `module-06-ventes-et-caisse.md` | L11 ; L21 | base |
| 3 | Décisions de l'éditeur › Société et établissements | Un retour ou un paiement se fait dans | `module-06-ventes-et-caisse.md` | L22 ; L23 | action |
| 2 | Décisions de l'éditeur › Société et établissements | SIREN : il ne change jamais. | `module-01-socle.md` ; `module-02-inscription-et-connexion.md` | L03 ; L09 | base |
| 3 | Décisions de l'éditeur › Société et établissements | Une inscription faite sous un SIREN erroné se | `module-02-inscription-et-connexion.md` | L09 | action |
| 3 | Décisions de l'éditeur › Société et établissements | Une erreur ou une usurpation de SIREN d'une | `module-19-ecrans-communs.md` | L84 | action |
| 3 | Décisions de l'éditeur › Société et établissements | Cet avoir de régularisation se fait comme tout | `module-06-ventes-et-caisse.md` ; `module-19-ecrans-communs.md` | L23 ; L84 | action |
| 3 | Décisions de l'éditeur › Société et établissements | La facture rectificative, émise par un compte autorisé | `module-06-ventes-et-caisse.md` ; `module-19-ecrans-communs.md` | L21 ; L84 | action |
| 3 | Décisions de l'éditeur › Société et établissements | La contre-passation d'un paiement de la facture régularisée | `module-06-ventes-et-caisse.md` ; `module-19-ecrans-communs.md` | L22 ; L84 | action |
| 2 | Décisions de l'éditeur › Société et établissements | Un changement de SIRET (déménagement) se fait par | `module-01-socle.md` | L11 | calcul |
| 2 | Décisions de l'éditeur › Société et établissements | Une activité reprise par une autre société s'ouvre | `module-01-socle.md` | L11 | action |
| 1 | Décisions de l'éditeur | Activités de l'établissement (décision du 08/12/2026) : six | `module-01-socle.md` | L11 | action |
| 2 | Décisions de l'éditeur › Activités de l'établissement (décision du 08/12/2026) | Elles se cochent à la création de l'établissement, | `module-01-socle.md` | L11 | action |
| 2 | Décisions de l'éditeur › Activités de l'établissement (décision du 08/12/2026) | Les six cases : | `module-01-socle.md` | L11 | action |
| 3 | Décisions de l'éditeur › Activités de l'établissement (décision du 08/12/2026) | « Revente d'articles » : produits suivis en | `module-01-socle.md` ; `module-05-produits-achats-et-stock.md` | L11 ; L17 | base |
| 3 | Décisions de l'éditeur › Activités de l'établissement (décision du 08/12/2026) | « Objets d'occasion », qui exige « Revente | `module-01-socle.md` ; `module-12-livre-de-police.md` | L11 ; L42 | base |
| 3 | Décisions de l'éditeur › Activités de l'établissement (décision du 08/12/2026) | « Restauration » : « Sur place » | `module-01-socle.md` ; `module-08-activites-des-etablissements.md` | L11 ; L30 | action |
| 3 | Décisions de l'éditeur › Activités de l'établissement (décision du 08/12/2026) | « Hébergement » : nuitées, taxe de séjour, | `module-01-socle.md` ; `module-08-activites-des-etablissements.md` | L11 ; L31 | action |
| 3 | Décisions de l'éditeur › Activités de l'établissement (décision du 08/12/2026) | « Chantiers » : chantiers, factures de situation, | `module-01-socle.md` ; `module-08-activites-des-etablissements.md` | L11 ; L32 | action |
| 3 | Décisions de l'éditeur › Activités de l'établissement (décision du 08/12/2026) | « Location » : contrats de location à | `module-01-socle.md` ; `module-08-activites-des-etablissements.md` | L11 ; L33 | action |
| 2 | Décisions de l'éditeur › Activités de l'établissement (décision du 08/12/2026) | Ce qu'a tout établissement, sans case : services | `module-01-socle.md` ; `module-04-catalogue.md` | L11 ; L15 | action |
| 2 | Décisions de l'éditeur › Activités de l'établissement (décision du 08/12/2026) | Les autorisations d'établissement se rangent en deux familles, | `module-01-socle.md` | L04 ; L11 | action |
| 2 | Décisions de l'éditeur › Activités de l'établissement (décision du 08/12/2026) | Un établissement qui n'a pas coché « Revente | `module-01-socle.md` ; `module-05-produits-achats-et-stock.md` | L11 ; L17 | base |
| 1 | Décisions de l'éditeur | Limites connues, dites à l'inscription ou à la | `module-01-socle.md` ; `module-02-inscription-et-connexion.md` | L09 ; L11 | écran ou geste |
| 2 | Décisions de l'éditeur › Limites connues, dites à l'inscription ou … | feuilles de soins électroniques et tiers payant (santé, | `module-01-socle.md` ; `module-02-inscription-et-connexion.md` | L09 ; L11 | écran ou geste |
| 2 | Décisions de l'éditeur › Limites connues, dites à l'inscription ou … | taximètre : le taxi garde son taximètre et | `module-01-socle.md` ; `module-02-inscription-et-connexion.md` | L09 ; L11 | écran ou geste |
| 2 | Décisions de l'éditeur › Limites connues, dites à l'inscription ou … | tabac, jeux d'argent, presse, timbres et titres de | `module-01-socle.md` ; `module-02-inscription-et-connexion.md` | L09 ; L11 | écran ou geste |
| 2 | Décisions de l'éditeur › Limites connues, dites à l'inscription ou … | fiche individuelle de police des clients étrangers d'un | `module-01-socle.md` ; `module-02-inscription-et-connexion.md` | L09 ; L11 | écran ou geste |
| 2 | Décisions de l'éditeur › Limites connues, dites à l'inscription ou … | octroi de mer en Guyane et à Mayotte | `module-01-socle.md` ; `module-02-inscription-et-connexion.md` ; `module-07-devis-et-envois.md` | L09 ; L11 ; L45 | écran ou geste |
| 2 | Décisions de l'éditeur › Limites connues, dites à l'inscription ou … | à Saint-Martin, à Saint-Barthélemy et à Saint-Pierre-et-Miquelon : | `module-01-socle.md` ; `module-02-inscription-et-connexion.md` | L09 ; L11 | écran ou geste |
| 2 | Décisions de l'éditeur › Limites connues, dites à l'inscription ou … | TVA des services achetés à l'étranger par une | `module-01-socle.md` ; `module-02-inscription-et-connexion.md` | L09 ; L11 | écran ou geste |

## `tableau-de-bord.md`

| Niv. | Section | Extrait | Cahier des tests | Lots | Sorte |
| --- | --- | --- | --- | --- | --- |
| 1 | Décisions de l'éditeur | Vendeurs : les ventes sont faites par les | `module-01-socle.md` ; `module-06-ventes-et-caisse.md` ; `module-11-tableaux-de-bord.md` | L04 ; L21 ; L29 | action |
| 2 | Décisions de l'éditeur › Vendeurs | Un vendeur ne voit et n'encaisse que ses | `module-11-tableaux-de-bord.md` | L29 | calcul, écran ou geste |
| 2 | Décisions de l'éditeur › Vendeurs | Le relevé de caisse de chaque compte qui | `module-06-ventes-et-caisse.md` ; `module-11-tableaux-de-bord.md` | L24 ; L29 | calcul |
| 2 | Décisions de l'éditeur › Vendeurs | Le tableau de bord dit le rôle de | `module-11-tableaux-de-bord.md` | L29 | calcul |
| 3 | Décisions de l'éditeur › Vendeurs | « À faire » : ce qu'elle peut | `module-11-tableaux-de-bord.md` | L29 | action, écran ou geste |
| 3 | Décisions de l'éditeur › Vendeurs | « À surveiller » : ce que son | `module-11-tableaux-de-bord.md` | L29 | action, écran ou geste |
| 3 | Décisions de l'éditeur › Vendeurs | chaque ligne donne un nombre et une phrase | `module-11-tableaux-de-bord.md` | L29 | action, écran ou geste |
| 3 | Décisions de l'éditeur › Vendeurs | un brouillon (facture, devis, facture d'achat, avoir fournisseur, | `module-11-tableaux-de-bord.md` | L29 | action |
| 3 | Décisions de l'éditeur › Vendeurs | ce qui se fera tout seul y est | `module-11-tableaux-de-bord.md` | L29 | action |
| 3 | Décisions de l'éditeur › Vendeurs | « À faire » et « À surveiller | `module-11-tableaux-de-bord.md` | L29 | action, écran ou geste |
| 2 | Décisions de l'éditeur › Vendeurs | Le tableau de bord d'un établissement garde ses | `module-11-tableaux-de-bord.md` | L29 | action |
| 3 | Décisions de l'éditeur › Vendeurs | les raccourcis que permettent les droits de la | `module-11-tableaux-de-bord.md` | L29 | action |
| 3 | Décisions de l'éditeur › Vendeurs | « Aujourd'hui » : les ventes du jour | `module-11-tableaux-de-bord.md` | L29 | calcul |
| 3 | Décisions de l'éditeur › Vendeurs | le chiffre d'affaires, ou « Mes ventes », | `module-11-tableaux-de-bord.md` | L29 | action |
| 3 | Décisions de l'éditeur › Vendeurs | les dernières ventes, pour qui voit les factures | `module-11-tableaux-de-bord.md` | L29 | action |
| 3 | Décisions de l'éditeur › Vendeurs | le stock à surveiller (les produits suivis à | `module-11-tableaux-de-bord.md` | L29 | action |
| 2 | Décisions de l'éditeur › Vendeurs | Le tableau de bord est le seul endroit | `module-11-tableaux-de-bord.md` | L29 | action, écran ou geste |
| 2 | Décisions de l'éditeur › Vendeurs | Le propriétaire y a les ventes et les | `module-11-tableaux-de-bord.md` | L29 | action |
| 2 | Décisions de l'éditeur › Vendeurs | Les factures à encaisser y figurent avec leur | `module-11-tableaux-de-bord.md` | L29 | action |
| 3 | Décisions de l'éditeur › Vendeurs | toutes celles de l'établissement pour le propriétaire, un | `module-11-tableaux-de-bord.md` | L29 | action |
| 3 | Décisions de l'éditeur › Vendeurs | pour tout compte qui peut encaisser, même sans | `module-11-tableaux-de-bord.md` | L29 | action |
| 2 | Décisions de l'éditeur › Vendeurs | Dans l'espace d'administration, le propriétaire et chaque administrateur | `module-11-tableaux-de-bord.md` | L29 ; L36 | calcul |
| 2 | Décisions de l'éditeur › Vendeurs | Le tableau de bord montre aussi, à qui | `module-11-tableaux-de-bord.md` | L29 ; L36 | action, écran ou geste |
| 1 | Décisions de l'éditeur | Graphiques du tableau de bord : modèle « | `module-11-tableaux-de-bord.md` | L29 ; L36 | action |
| 2 | Décisions de l'éditeur › Graphiques du tableau de bord | En tête des graphiques, quatre chiffres clés du | `module-11-tableaux-de-bord.md` | L29 | action |
| 3 | Décisions de l'éditeur › Graphiques du tableau de bord | CA HT net des avoirs et sa variation | `module-11-tableaux-de-bord.md` | L29 | calcul |
| 3 | Décisions de l'éditeur › Graphiques du tableau de bord | achats HT nets, quand le tableau compte au | `module-11-tableaux-de-bord.md` | L29 | calcul |
| 3 | Décisions de l'éditeur › Graphiques du tableau de bord | TVA à payer, pour le propriétaire et l'administrateur | `module-11-tableaux-de-bord.md` | L29 | base, calcul |
| 3 | Décisions de l'éditeur › Graphiques du tableau de bord | restant dû des clients, avec sa part en | `module-11-tableaux-de-bord.md` | L29 | action |
| 2 | Décisions de l'éditeur › Graphiques du tableau de bord | Puis les filtres : | `module-11-tableaux-de-bord.md` | L29 | action |
| 3 | Décisions de l'éditeur › Graphiques du tableau de bord | la période : 12 derniers mois par défaut, | `module-11-tableaux-de-bord.md` | L29 | action, écran ou geste |
| 3 | Décisions de l'éditeur › Graphiques du tableau de bord | l'établissement : « Tous mes établissements » ou | `module-11-tableaux-de-bord.md` | L29 | action |
| 3 | Décisions de l'éditeur › Graphiques du tableau de bord | « Comparer avec l'année précédente » et le | `module-11-tableaux-de-bord.md` | L29 | action, écran ou geste |
| 2 | Décisions de l'éditeur › Graphiques du tableau de bord | Puis les cartes, deux colonnes sur grand écran, | `module-11-tableaux-de-bord.md` | L29 | calcul, écran ou geste |
| 2 | Décisions de l'éditeur › Graphiques du tableau de bord | Le dix-neuvième, « Écart des prix d'achat », | `module-11-tableaux-de-bord.md` | L29 | action, écran ou geste |
| 3 | Décisions de l'éditeur › Graphiques du tableau de bord | pour chaque produit de chaque établissement, il compare | `module-11-tableaux-de-bord.md` | L29 | calcul |
| 3 | Décisions de l'éditeur › Graphiques du tableau de bord | son seul réglage retenu est l'affichage (un total | `module-11-tableaux-de-bord.md` | L29 | action |
| 2 | Décisions de l'éditeur › Graphiques du tableau de bord | Les graphiques se montrent au propriétaire (espace de | `module-11-tableaux-de-bord.md` | L29 | action, écran ou geste |
| 2 | Décisions de l'éditeur › Graphiques du tableau de bord | Le graphique de la TVA, comme son chiffre | `module-11-tableaux-de-bord.md` | L29 | action, écran ou geste |
| 2 | Décisions de l'éditeur › Graphiques du tableau de bord | Les montants sont ceux des documents émis ou | `module-11-tableaux-de-bord.md` | L29 | calcul |
| 2 | Décisions de l'éditeur › Graphiques du tableau de bord | Les graphiques affichés, leur ordre, leur type et | `module-11-tableaux-de-bord.md` | L29 | base, écran ou geste |

## `territoires-et-ventes-hors-de-france.md`

| Niv. | Section | Extrait | Cahier des tests | Lots | Sorte |
| --- | --- | --- | --- | --- | --- |
| 1 | Décisions de l'éditeur | Territoires | `module-01-socle.md` ; `module-03-parametres-fiscaux.md` ; `module-06-ventes-et-caisse.md` ; `module-08-activites-des-etablissements.md` ; `module-10-charges-et-tva.md` | L02 ; L10 ; L11 ; L16 ; L21 ; L22 ; L31 ; L35 | action, calcul |
| 2 | Décisions de l'éditeur › Territoires | Territoires de la TVA (décision du 08/12/2026) : | `module-01-socle.md` ; `module-03-parametres-fiscaux.md` | L02 ; L10 ; L11 | action |
| 2 | Décisions de l'éditeur › Territoires | Guyane et Mayotte (décision du 08/12/2026) : la | `module-01-socle.md` ; `module-06-ventes-et-caisse.md` | L02 ; L11 ; L16 | action |
| 2 | Décisions de l'éditeur › Territoires | Saint-Martin, Saint-Barthélemy et Saint-Pierre-et-Miquelon (décision du 08/12/2026) : | `module-06-ventes-et-caisse.md` | L16 ; L21 | calcul |
| 3 | Décisions de l'éditeur › Territoires | Pour les trois : aucune ligne de TVA, | `module-06-ventes-et-caisse.md` | L16 ; L21 | calcul |
| 3 | Décisions de l'éditeur › Territoires | Saint-Martin : chaque ligne porte la taxe générale | `module-06-ventes-et-caisse.md` | L16 ; L21 | calcul |
| 4 | Décisions de l'éditeur › Territoires | Taux, dans une liste datée : 4 % | `module-06-ventes-et-caisse.md` | L16 ; L21 | calcul |
| 4 | Décisions de l'éditeur › Territoires | Une ligne ne se vend sans TGCA qu'avec | `module-06-ventes-et-caisse.md` | L16 ; L21 | calcul |
| 5 | Décisions de l'éditeur › Territoires | expédition par l'établissement, ou sur son ordre, à | `module-06-ventes-et-caisse.md` | L16 ; L21 | calcul |
| 5 | Décisions de l'éditeur › Territoires | livraison à un assujetti pour son stock, jamais | `module-06-ventes-et-caisse.md` | L16 ; L21 | calcul |
| 5 | Décisions de l'éditeur › Territoires | livraison d'un article fabriqué, transformé, extrait, cultivé ou | `module-06-ventes-et-caisse.md` | L16 ; L21 | calcul |
| 5 | Décisions de l'éditeur › Territoires | première livraison après importation d'un bien que la | `module-06-ventes-et-caisse.md` | L16 ; L21 | calcul |
| 5 | Décisions de l'éditeur › Territoires | service non utilisé à Saint-Martin, à un preneur | `module-06-ventes-et-caisse.md` | L16 ; L21 | calcul |
| 5 | Décisions de l'éditeur › Territoires | exonération des art. 253 et 253 bis, choisie | `module-06-ventes-et-caisse.md` | L16 ; L21 | calcul |
| 4 | Décisions de l'éditeur › Territoires | Hébergement : nuitée à 4 %, sans taxe | `module-06-ventes-et-caisse.md` ; `module-08-activites-des-etablissements.md` | L16 ; L31 | calcul |
| 4 | Décisions de l'éditeur › Territoires | Exigibilité : à l'encaissement, biens compris, sauf option | `module-06-ventes-et-caisse.md` ; `module-10-charges-et-tva.md` | L22 ; L35 | calcul |
| 4 | Décisions de l'éditeur › Territoires | État de la TGCA : un état de | `module-10-charges-et-tva.md` | L35 | calcul |
| 5 | Décisions de l'éditeur › Territoires | Mensuel, ou trimestriel au choix quand la TGCA | `module-10-charges-et-tva.md` | L35 | calcul |
| 5 | Décisions de l'éditeur › Territoires | Il reprend, depuis les montants enregistrés, les lignes | `module-10-charges-et-tva.md` | L35 | calcul |
| 5 | Décisions de l'éditeur › Territoires | Arrondi, exception écrite (voir « Prix et TVA | `module-10-charges-et-tva.md` | L35 | calcul |
| 5 | Décisions de l'éditeur › Territoires | Document de travail, en PDF et en Excel, | `module-10-charges-et-tva.md` | L35 | calcul |
| 3 | Décisions de l'éditeur › Territoires | Saint-Barthélemy et Saint-Pierre-et-Miquelon : aucune taxe sur les | `module-08-activites-des-etablissements.md` | L31 | calcul |
| 4 | Décisions de l'éditeur › Territoires | Un établissement « Hébergement » ajoute à la | `module-08-activites-des-etablissements.md` | L31 | calcul |
| 4 | Décisions de l'éditeur › Territoires | Exonérés, par une case du document : à | `module-08-activites-des-etablissements.md` | L31 | calcul |
| 4 | Décisions de l'éditeur › Territoires | Le numéro d'enregistrement à 13 chiffres d'un meublé | `module-08-activites-des-etablissements.md` | L31 | calcul |
| 4 | Décisions de l'éditeur › Territoires | PILIQI établit l'état de chaque mois (nuitées, prix | `module-08-activites-des-etablissements.md` | L31 | calcul |
| 3 | Décisions de l'éditeur › Territoires | Depuis ces collectivités, un service taxé là où | `module-06-ventes-et-caisse.md` | L16 ; L21 | action |
| 4 | Décisions de l'éditeur › Territoires | Siège de la société hors des territoires de | `module-06-ventes-et-caisse.md` | L16 ; L21 | action |
| 4 | Décisions de l'éditeur › Territoires | Siège dans un territoire de la TVA : | `module-06-ventes-et-caisse.md` | L16 ; L21 | action |
| 1 | Décisions de l'éditeur | Ventes hors de France : les natures qui | `module-06-ventes-et-caisse.md` | L16 ; L21 | action |
| 2 | Décisions de l'éditeur › Ventes hors de France | Natures d'opération | `module-06-ventes-et-caisse.md` | L16 ; L21 | action |
| 3 | Décisions de l'éditeur › Ventes hors de France | La nature d'opération de la facture (vente en | `module-06-ventes-et-caisse.md` | L16 ; L21 | action |
| 3 | Décisions de l'éditeur › Ventes hors de France | Sinon la vente reste à la TVA française. | `module-06-ventes-et-caisse.md` | L16 ; L21 | action |
| 3 | Décisions de l'éditeur › Ventes hors de France | Territoire tiers (CIBS L. 112-2) : hors du | `module-06-ventes-et-caisse.md` | L16 ; L21 | action |
| 4 | Décisions de l'éditeur › Ventes hors de France | Un client professionnel des trois collectivités, sans n° | `module-06-ventes-et-caisse.md` | L16 ; L21 | action |
| 4 | Décisions de l'éditeur › Ventes hors de France | Dans un établissement de ces collectivités, la livraison | `module-06-ventes-et-caisse.md` | L16 ; L21 | action |
| 3 | Décisions de l'éditeur › Ventes hors de France | Pour la TVA, les cinq territoires de L. | `module-06-ventes-et-caisse.md` | L16 ; L21 | action |
| 4 | Décisions de l'éditeur › Ventes hors de France | « Livraison vers un autre territoire français » | `module-06-ventes-et-caisse.md` | L16 ; L21 | action |
| 4 | Décisions de l'éditeur › Ventes hors de France | Dans un établissement de la Guadeloupe, de la | `module-06-ventes-et-caisse.md` | L16 ; L21 | action |
| 4 | Décisions de l'éditeur › Ventes hors de France | Un service de la règle générale à un | `module-06-ventes-et-caisse.md` | L16 ; L21 | action |
| 2 | Décisions de l'éditeur › Ventes hors de France | Vente à distance dans l'Union (décision du 08/12/2026 | `module-07-devis-et-envois.md` | L45 | action |
| 3 | Décisions de l'éditeur › Ventes hors de France | Les ventes à distance de biens à des | `module-07-devis-et-envois.md` | L45 | action |
| 3 | Décisions de l'éditeur › Ventes hors de France | Le propriétaire coche la case datée « Le | `module-07-devis-et-envois.md` | L45 | action |
| 3 | Décisions de l'éditeur › Ventes hors de France | PILIQI prévient à 8 000 € sur l'année | `module-07-devis-et-envois.md` | L45 | action |
| 4 | Décisions de l'éditeur › Ventes hors de France | Dans un établissement, l'avertissement et le refus ne | `module-07-devis-et-envois.md` | L45 | action |
| 3 | Décisions de l'éditeur › Ventes hors de France | Exemples : 9 500 € vendus en Belgique | `module-07-devis-et-envois.md` | L45 | action |
| 3 | Décisions de l'éditeur › Ventes hors de France | Une boutique en ligne en France vend comme | `module-06-ventes-et-caisse.md` | L21 | action |
| 2 | Décisions de l'éditeur › Ventes hors de France | Preuves d'export et de livraison | `module-06-ventes-et-caisse.md` | L21 | action |
| 3 | Décisions de l'éditeur › Ventes hors de France | Les références des preuves d'export et de livraison | `module-06-ventes-et-caisse.md` | L21 | action |
| 3 | Décisions de l'éditeur › Ventes hors de France | Chaque preuve porte « Établie par » (qui | `module-06-ventes-et-caisse.md` | L21 | action |
| 3 | Décisions de l'éditeur › Ventes hors de France | Une preuve notée par erreur s'annule par une | `module-06-ventes-et-caisse.md` | L21 | action |
| 3 | Décisions de l'éditeur › Ventes hors de France | Une livraison intracommunautaire est présumée prouvée par deux | `module-06-ventes-et-caisse.md` | L21 | action |
| 3 | Décisions de l'éditeur › Ventes hors de France | Un export vers un territoire tiers sans sa | `module-06-ventes-et-caisse.md` | L21 | action |
| 3 | Décisions de l'éditeur › Ventes hors de France | Sans preuve de sortie 150 jours après la | `module-06-ventes-et-caisse.md` | L21 | action |
| 3 | Décisions de l'éditeur › Ventes hors de France | Une expédition hors de Saint-Martin sans TGCA (art. | `module-06-ventes-et-caisse.md` | L21 | action |
| 3 | Décisions de l'éditeur › Ventes hors de France | Noter ces preuves, comme le n° du bordereau | `module-01-socle.md` ; `module-06-ventes-et-caisse.md` | L04 ; L21 | action |
| 3 | Décisions de l'éditeur › Ventes hors de France | Le propriétaire et les responsables de l'établissement l'ont | `module-01-socle.md` ; `module-06-ventes-et-caisse.md` | L04 ; L21 | action |
| 2 | Décisions de l'éditeur › Ventes hors de France | Détaxe | `module-06-ventes-et-caisse.md` | L24 | action |
| 3 | Décisions de l'éditeur › Ventes hors de France | Le ticket reste à la TVA française ; | `module-06-ventes-et-caisse.md` | L24 | action |
| 3 | Décisions de l'éditeur › Ventes hors de France | La TVA n'est régularisée qu'après le visa, dont | `module-06-ventes-et-caisse.md` | L24 | action |
| 3 | Décisions de l'éditeur › Ventes hors de France | Jusque-là, le ticket attend son visa dans l'« | `module-06-ventes-et-caisse.md` | L24 | action |
| 3 | Décisions de l'éditeur › Ventes hors de France | Au visa noté, la vente devient une exportation | `module-06-ventes-et-caisse.md` | L24 | action |
| 3 | Décisions de l'éditeur › Ventes hors de France | Le visa et le remboursement au voyageur portent | `module-01-socle.md` ; `module-06-ventes-et-caisse.md` | L08 ; L24 | concurrence |
| 3 | Décisions de l'éditeur › Ventes hors de France | Exemple : un ticket de 1 200,00 € | `module-06-ventes-et-caisse.md` ; `module-10-charges-et-tva.md` | L24 ; L35 | calcul |
| 3 | Décisions de l'éditeur › Ventes hors de France | Avoir sur un ticket qui porte un bordereau | `module-06-ventes-et-caisse.md` | L23 ; L24 | action |
| 3 | Décisions de l'éditeur › Ventes hors de France | Un bordereau annulé par l'établissement ne reçoit plus | `module-06-ventes-et-caisse.md` | L24 | action, écran ou geste |
| 3 | Décisions de l'éditeur › Ventes hors de France | Après le visa noté, l'avoir rend le prix | `module-06-ventes-et-caisse.md` ; `module-10-charges-et-tva.md` | L23 ; L35 | action |
| 3 | Décisions de l'éditeur › Ventes hors de France | Dans une société suspendue ou résiliée, le visa | `module-06-ventes-et-caisse.md` ; `module-10-charges-et-tva.md` | L24 ; L35 | action, écran ou geste |

## `tva-exigible-et-regimes.md`

| Niv. | Section | Extrait | Cahier des tests | Lots | Sorte |
| --- | --- | --- | --- | --- | --- |
| 1 | Décisions de l'éditeur | TVA d'une période | `module-10-charges-et-tva.md` | L35 | calcul |
| 2 | Décisions de l'éditeur › TVA d'une période | `TvaDeLaPeriode` est la seule fonction qui donne la | `tests-generaux.md` ; `module-10-charges-et-tva.md` | L35 | calcul, écran ou geste |
| 2 | Décisions de l'éditeur › TVA d'une période | Elle additionne en centimes, dans le code, les | `tests-generaux.md` ; `module-10-charges-et-tva.md` | L35 | calcul |
| 3 | Décisions de l'éditeur › TVA d'une période | une livraison de biens au mois de sa | `module-10-charges-et-tva.md` | L35 | action |
| 3 | Décisions de l'éditeur › TVA d'une période | un acompte au mois de son encaissement, la | `module-10-charges-et-tva.md` | L35 | action |
| 3 | Décisions de l'éditeur › TVA d'une période | une prestation de services, restauration sur place comprise, | `module-10-charges-et-tva.md` | L35 | action |
| 3 | Décisions de l'éditeur › TVA d'une période | chaque régularisation de détaxe au mois où le | `module-10-charges-et-tva.md` | L35 | action |
| 3 | Décisions de l'éditeur › TVA d'une période | chaque achat au mois de la date de | `module-10-charges-et-tva.md` | L35 | calcul |
| 2 | Décisions de l'éditeur › TVA d'une période | Un encaissement compte au mois de sa date | `module-10-charges-et-tva.md` | L35 | action |
| 2 | Décisions de l'éditeur › TVA d'une période | Retard (décision de Claude, comme pour la correction | `module-10-charges-et-tva.md` | L35 | action |
| 3 | Décisions de l'éditeur › TVA d'une période | Un message, sur la page TVA, pour qui | `module-10-charges-et-tva.md` | L35 | action, écran ou geste |
| 3 | Décisions de l'éditeur › TVA d'une période | Exemple : un virement de 1 200,00 € | `module-10-charges-et-tva.md` | L35 | calcul |
| 2 | Décisions de l'éditeur › TVA d'une période | Pour les ventes d'un établissement de PILIQI, la | `module-10-charges-et-tva.md` | L35 | action |
| 2 | Décisions de l'éditeur › TVA d'une période | Hors des territoires de la TVA (décision du | `module-10-charges-et-tva.md` | L35 | action |
| 2 | Décisions de l'éditeur › TVA d'une période | Réelle : TVA collectée des ventes nettes des | `module-10-charges-et-tva.md` | L35 | calcul |
| 2 | Décisions de l'éditeur › TVA d'une période | Estimée : avec aussi les charges à valider. | `module-10-charges-et-tva.md` | L35 | action |
| 2 | Décisions de l'éditeur › TVA d'une période | Aucune TVA ne s'affiche en franchise en base, | `module-10-charges-et-tva.md` | L35 | base, écran ou geste |
| 1 | Décisions de l'éditeur | Répartition des encaissements : une seule, gardée à | `module-06-ventes-et-caisse.md` ; `module-10-charges-et-tva.md` | L22 ; L35 | calcul |
| 2 | Décisions de l'éditeur › Répartition des encaissements | La TVA exigible d'un encaissement se calcule une | `tests-generaux.md` ; `module-06-ventes-et-caisse.md` ; `module-10-charges-et-tva.md` | L22 ; L35 | calcul |
| 2 | Décisions de l'éditeur › Répartition des encaissements | Parts d'un document, dans cet ordre : chaque | `module-06-ventes-et-caisse.md` ; `module-10-charges-et-tva.md` | L22 ; L35 | calcul |
| 3 | Décisions de l'éditeur › Répartition des encaissements | Pour chaque part k : P(k), son TTC, | `module-06-ventes-et-caisse.md` ; `module-10-charges-et-tva.md` | L22 ; L35 | calcul |
| 3 | Décisions de l'éditeur › Répartition des encaissements | E est le cumul des paiements du document, | `module-06-ventes-et-caisse.md` ; `module-10-charges-et-tva.md` | L22 ; L35 | calcul |
| 2 | Décisions de l'éditeur › Répartition des encaissements | Après chaque événement (paiement, contre-passation, avoir, utilisation d'un | `module-06-ventes-et-caisse.md` ; `module-10-charges-et-tva.md` | L22 ; L35 | calcul |
| 3 | Décisions de l'éditeur › Répartition des encaissements | C(0) = 0 et C(k) = arrondi(E' × | `tests-generaux.md` ; `module-06-ventes-et-caisse.md` ; `module-10-charges-et-tva.md` | L22 ; L35 | calcul |
| 3 | Décisions de l'éditeur › Répartition des encaissements | la TVA cumulée de k est arrondi(V(k) × | `tests-generaux.md` ; `module-06-ventes-et-caisse.md` ; `module-10-charges-et-tva.md` | L22 ; L35 | calcul |
| 3 | Décisions de l'éditeur › Répartition des encaissements | la base HT cumulée de k est sa | `module-06-ventes-et-caisse.md` ; `module-10-charges-et-tva.md` | L22 ; L35 | calcul |
| 2 | Décisions de l'éditeur › Répartition des encaissements | Chaque événement garde, par part et par taux, | `module-06-ventes-et-caisse.md` ; `module-10-charges-et-tva.md` | L22 ; L35 | calcul |
| 2 | Décisions de l'éditeur › Répartition des encaissements | Seule la TVA des parts de services devient | `module-06-ventes-et-caisse.md` ; `module-10-charges-et-tva.md` | L22 ; L35 | calcul |
| 2 | Décisions de l'éditeur › Répartition des encaissements | Avoir sur un document de services : la | `module-06-ventes-et-caisse.md` ; `module-10-charges-et-tva.md` | L22 ; L35 | calcul |
| 2 | Décisions de l'éditeur › Répartition des encaissements | Crédit resté au client : R est la | `tests-generaux.md` ; `module-06-ventes-et-caisse.md` ; `module-10-charges-et-tva.md` | L22 ; L35 | calcul |
| 3 | Décisions de l'éditeur › Répartition des encaissements | Tant qu'il n'est pas utilisé, il garde sa | `module-06-ventes-et-caisse.md` ; `module-10-charges-et-tva.md` | L22 ; L35 | calcul |
| 3 | Décisions de l'éditeur › Répartition des encaissements | La part exigible cumulée d'un document est celle | `module-06-ventes-et-caisse.md` ; `module-10-charges-et-tva.md` | L22 ; L35 | calcul |
| 3 | Décisions de l'éditeur › Répartition des encaissements | À une contre-passation, le crédit disponible du client | `module-06-ventes-et-caisse.md` ; `module-10-charges-et-tva.md` | L22 ; L35 | calcul |
| 2 | Décisions de l'éditeur › Répartition des encaissements | Exemples, en euros : | `module-06-ventes-et-caisse.md` ; `module-10-charges-et-tva.md` | L22 ; L35 | calcul |
| 3 | Décisions de l'éditeur › Répartition des encaissements | main-d'œuvre de 120,00 € TTC à 20 % | `module-06-ventes-et-caisse.md` ; `module-10-charges-et-tva.md` | L22 ; L35 | calcul |
| 3 | Décisions de l'éditeur › Répartition des encaissements | réparation de 60,00 € (TVA 10,00 €) et | `module-06-ventes-et-caisse.md` ; `module-10-charges-et-tva.md` | L22 ; L35 | calcul |
| 3 | Décisions de l'éditeur › Répartition des encaissements | la même facture payée 100,00 €, puis la | `module-06-ventes-et-caisse.md` ; `module-10-charges-et-tva.md` | L22 ; L35 | calcul |
| 3 | Décisions de l'éditeur › Répartition des encaissements | la même facture payée 70,00 € (réparation 42,00 | `module-06-ventes-et-caisse.md` ; `module-10-charges-et-tva.md` | L22 ; L35 | calcul |
| 3 | Décisions de l'éditeur › Répartition des encaissements | Saint-Martin : facture de 1 040,00 € à | `module-06-ventes-et-caisse.md` ; `module-10-charges-et-tva.md` | L22 ; L35 | calcul |
| 1 | Décisions de l'éditeur | Régime de TVA daté | `module-10-charges-et-tva.md` | L35 | action |
| 2 | Décisions de l'éditeur › Régime de TVA daté | Le régime de TVA, le rythme de la | `module-10-charges-et-tva.md` | L35 | action |
| 2 | Décisions de l'éditeur › Régime de TVA daté | Le régime de TVA n'est exigé que pour | `module-10-charges-et-tva.md` | L35 | action |
| 2 | Décisions de l'éditeur › Régime de TVA daté | Page « TVA et TGCA » (décision du | `module-10-charges-et-tva.md` | L35 | action, écran ou geste |
| 2 | Décisions de l'éditeur › Régime de TVA daté | Régimes sans TVA (voir « Société et établissements | `module-10-charges-et-tva.md` | L35 | base, écran ou geste |
| 2 | Décisions de l'éditeur › Régime de TVA daté | Au remboursement forfaitaire agricole, la page TVA ne | `module-10-charges-et-tva.md` | L35 | action, écran ou geste |
| 2 | Décisions de l'éditeur › Régime de TVA daté | Le choix du remboursement forfaitaire agricole et son | `module-10-charges-et-tva.md` | L35 | action |
| 2 | Décisions de l'éditeur › Régime de TVA daté | Régime simplifié agricole : la TVA se calcule | `module-10-charges-et-tva.md` | L35 | calcul, écran ou geste |
| 2 | Décisions de l'éditeur › Régime de TVA daté | L'option pour les débits vaut pour tous les | `module-10-charges-et-tva.md` | L35 | action |
| 1 | Décisions de l'éditeur | Rythme de la CA3 | `module-03-parametres-fiscaux.md` ; `module-10-charges-et-tva.md` | L10 ; L35 | action |
| 2 | Décisions de l'éditeur › Rythme de la CA3 | Au réel normal, il se choisit dans les | `module-03-parametres-fiscaux.md` ; `module-10-charges-et-tva.md` | L10 ; L35 | action |
| 2 | Décisions de l'éditeur › Rythme de la CA3 | PILIQI compte ces seuils en HT, sur les | `module-03-parametres-fiscaux.md` ; `module-10-charges-et-tva.md` | L10 ; L35 | action |
| 2 | Décisions de l'éditeur › Rythme de la CA3 | Le passage au mensuel est d'office, dès le | `module-03-parametres-fiscaux.md` ; `module-10-charges-et-tva.md` | L10 ; L35 | action |
| 2 | Décisions de l'éditeur › Rythme de la CA3 | Quand les ventes que PILIQI voit franchissent un | `module-03-parametres-fiscaux.md` ; `module-10-charges-et-tva.md` | L10 ; L35 | action |
| 2 | Décisions de l'éditeur › Rythme de la CA3 | L'option pour le mensuel prend effet le premier | `module-03-parametres-fiscaux.md` ; `module-10-charges-et-tva.md` | L10 ; L35 | action |
| 1 | Décisions de l'éditeur | Fin du régime simplifié | `module-03-parametres-fiscaux.md` ; `module-10-charges-et-tva.md` | L10 ; L35 | action |
| 2 | Décisions de l'éditeur › Fin du régime simplifié | PILIQI n'offre pas le régime simplifié d'imposition, supprimé | `module-03-parametres-fiscaux.md` ; `module-10-charges-et-tva.md` | L10 ; L35 | action |
| 2 | Décisions de l'éditeur › Fin du régime simplifié | Exercice civil : la dernière CA12, celle de | `module-03-parametres-fiscaux.md` ; `module-10-charges-et-tva.md` | L10 ; L35 | action |
| 2 | Décisions de l'éditeur › Fin du régime simplifié | Exercice ouvert en 2026 et clos entre janvier | `module-03-parametres-fiscaux.md` ; `module-10-charges-et-tva.md` | L10 ; L35 | action |
| 3 | Décisions de l'éditeur › Fin du régime simplifié | la dernière CA12E, à déposer dans les 3 | `module-03-parametres-fiscaux.md` ; `module-10-charges-et-tva.md` | L10 ; L35 | action |
| 3 | Décisions de l'éditeur › Fin du régime simplifié | la première CA3, au titre du premier mois | `module-03-parametres-fiscaux.md` ; `module-10-charges-et-tva.md` | L10 ; L35 | action |
| 3 | Décisions de l'éditeur › Fin du régime simplifié | l'acompte de juillet 2027, dû seulement pour une | `module-03-parametres-fiscaux.md` ; `module-10-charges-et-tva.md` | L10 ; L35 | action |
| 3 | Décisions de l'éditeur › Fin du régime simplifié | aucun acompte en décembre 2027. | `module-03-parametres-fiscaux.md` ; `module-10-charges-et-tva.md` | L10 ; L35 | action |
| 2 | Décisions de l'éditeur › Fin du régime simplifié | Jusqu'à cette clôture, la page TVA montre la | `module-03-parametres-fiscaux.md` ; `module-10-charges-et-tva.md` | L10 ; L35 | action |
| 2 | Décisions de l'éditeur › Fin du régime simplifié | PILIQI demande la date de clôture de l'exercice | `module-03-parametres-fiscaux.md` ; `module-10-charges-et-tva.md` | L10 ; L35 | action |

## `CLAUDE.md`

| Niv. | Section | Extrait | Cahier des tests | Lots | Sorte |
| --- | --- | --- | --- | --- | --- |
| 1 | Protocole de rigueur (prioritaire sur toutes les autres règles) | 1. Jamais de raccourci : pas de `// ...`, | `tests-generaux.md` | L01 | général |
| 1 | Protocole de rigueur (prioritaire sur toutes les autres règles) | 2. À chaque modification, vérifier l'isolation des sociétés | `tests-generaux.md` | L03 | général |
| 2 | Protocole de rigueur (prioritaire sur toutes les autres règles) › 2. À chaque modification, vérifier l'isolation … | Modèles : tout modèle de données d'un établissement | `tests-generaux.md` | L03 | général |
| 2 | Protocole de rigueur (prioritaire sur toutes les autres règles) › 2. À chaque modification, vérifier l'isolation … | Requêtes : toute requête qui contourne `EtablissementScope` ou | `tests-generaux.md` | L03 | général |
| 2 | Protocole de rigueur (prioritaire sur toutes les autres règles) › 2. À chaque modification, vérifier l'isolation … | Règles `unique`/`exists` : limitées à l'établissement ou à | `tests-generaux.md` ; `module-01-socle.md` ; `module-02-inscription-et-connexion.md` | L03 ; L07 | base, action |
| 2 | Protocole de rigueur (prioritaire sur toutes les autres règles) › 2. À chaque modification, vérifier l'isolation … | Clés : en base, toute référence d'une table | `tests-generaux.md` ; `module-01-socle.md` | L03 | base |
| 2 | Protocole de rigueur (prioritaire sur toutes les autres règles) › 2. À chaque modification, vérifier l'isolation … | Fiches : une action qui reçoit une fiche | `module-04-catalogue.md` ; `module-05-produits-achats-et-stock.md` | L13 ; L14 ; L15 ; L17 | action, concurrence |
| 1 | Protocole de rigueur (prioritaire sur toutes les autres règles) | 3. Tests : Claude ne lance aucun test | `tests-generaux.md` | L01 ; CT1 | général |
| 1 | Protocole de rigueur (prioritaire sur toutes les autres règles) | 4. Si un test échoue dans la CI, | `tests-generaux.md` | L01 | général |
| 1 | Protocole de rigueur (prioritaire sur toutes les autres règles) | 5. Avant chaque commit, lancer `vendor/bin/pint --dirty --format agent`. | — | — | aucun test : règle d'organisation du travail, que suit Claude ; aucun code de PILIQI ne la porte ; la tâche Pint de la CI refuse un fichier mal formaté |
| 1 | Protocole de rigueur (prioritaire sur toutes les autres règles) | 6. Semis : supprimé (décision de l'éditeur du | `tests-generaux.md` | L01 ; L03 ; CT1 | général |
| 1 | Protocole de rigueur (prioritaire sur toutes les autres règles) | 7. Types : jamais de `@var`, `@phpstan-var` ni | `tests-generaux.md` | L01 | général |
| 1 | Protocole de rigueur (prioritaire sur toutes les autres règles) | 8. Écrans et gestes : pas de maquette, | `tests-generaux.md` ; `module-01-socle.md` ; `module-19-ecrans-communs.md` | L06 ; L86 | écran ou geste |
| 1 | Protocole de rigueur (prioritaire sur toutes les autres règles) | 9. Modèles des agents (paramètres `model` et `effort` | — | — | aucun test : règle d'organisation du travail, que suit Claude ; aucun code de PILIQI ne la porte (modèles des agents) |
| 1 | Produit | Logiciel indépendant (SaaS) vendu à des entreprises — | `module-01-socle.md` ; `module-02-inscription-et-connexion.md` ; `module-19-ecrans-communs.md` | L03 ; L09 ; L11 ; L84 | action |
| 1 | Produit | Chaque société est strictement isolée des autres, et | `tests-generaux.md` ; `module-01-socle.md` | L03 | base, général |
| 1 | Produit | Aucun écran ni aucun message du panneau d'un | `tests-generaux.md` ; `module-01-socle.md` | L06 | écran ou geste |
| 1 | Décisions de l'éditeur › Rappels qui valent partout (le texte du thème prime) | Vocabulaire (décision du 07/12/2026) : PILIQI parle d'établissements, | `tests-generaux.md` | L01 | général |
| 1 | Décisions de l'éditeur › Rappels qui valent partout (le texte du thème prime) | Le propriétaire ne vend que dans les établissements | `module-01-socle.md` ; `module-06-ventes-et-caisse.md` ; `module-14-lectures-du-cabinet.md` | L03 ; L04 ; L21 ; L22 ; L24 ; L49 ; L50 | base |
| 1 | Décisions de l'éditeur › Rappels qui valent partout (le texte du thème prime) | Une facture émise ne change plus jamais et | `tests-generaux.md` ; `module-01-socle.md` ; `module-04-catalogue.md` ; `module-06-ventes-et-caisse.md` | L03 ; L11 ; L13 ; L14 ; L15 ; L21 ; L23 | base |
| 1 | Décisions de l'éditeur › Rappels qui valent partout (le texte du thème prime) | Toute vente (ticket, facture, avoir ou devis) se | `tests-generaux.md` ; `module-06-ventes-et-caisse.md` ; `module-08-activites-des-etablissements.md` | L16 ; L21 ; L31 | calcul |
| 1 | Décisions de l'éditeur › Rappels qui valent partout (le texte du thème prime) | Les montants se calculent en centimes entiers, et | `tests-generaux.md` ; `module-06-ventes-et-caisse.md` ; `module-10-charges-et-tva.md` | L16 ; L21 ; L26 ; L35 | calcul, général |
| 1 | Décisions de l'éditeur › Rappels qui valent partout (le texte du thème prime) | Une ligne « Sur place » d'un établissement | `module-08-activites-des-etablissements.md` ; `module-10-charges-et-tva.md` | L30 ; L35 | calcul |
| 1 | Décisions de l'éditeur › Rappels qui valent partout (le texte du thème prime) | Un produit suivi en stock naît seulement de | `module-05-produits-achats-et-stock.md` ; `module-12-livre-de-police.md` | L17 ; L19 ; L42 | base |
| 1 | Décisions de l'éditeur › Rappels qui valent partout (le texte du thème prime) | Aucune opération commerciale réelle avant la validation de | `module-02-inscription-et-connexion.md` ; `module-03-parametres-fiscaux.md` ; `module-06-ventes-et-caisse.md` | L09 ; L10 ; L21 | base, action |
| 1 | Décisions de l'éditeur › Rappels qui valent partout (le texte du thème prime) | Le calendrier d'un établissement est celui de son | `tests-generaux.md` ; `module-01-socle.md` ; `module-06-ventes-et-caisse.md` ; `module-19-ecrans-communs.md` | L02 ; L26 ; L80 | calcul, base |
| 1 | Décisions de l'éditeur › Rappels qui valent partout (le texte du thème prime) | Chaque émission, vente à la caisse, émission de | `tests-generaux.md` ; `module-01-socle.md` ; `module-05-produits-achats-et-stock.md` ; `module-06-ventes-et-caisse.md` ; `module-07-devis-et-envois.md` ; `module-08-activites-des-etablissements.md` ; `module-10-charges-et-tva.md` | L08 ; L17 ; L21 ; L22 ; L23 ; L24 ; L25 ; L26 ; L27 ; L33 ; L35 | action, concurrence |
| 1 | Décisions de l'éditeur › Rappels qui valent partout (le texte du thème prime) | Une erreur métier s'affiche partout en alerte claire, | `tests-generaux.md` ; `module-01-socle.md` | L06 | écran ou geste |
| 1 | Décisions de l'éditeur › Rappels qui valent partout (le texte du thème prime) | Les instants s'enregistrent, se comparent et se calculent | `tests-generaux.md` | L01 ; L02 | général |


# Étude de complétude · Partie 19 · Stock avancé : comptage, casse, catégories, unités, import, cession d'un établissement

Faite le 13/12/2026 sur la maquette de la branche `claude/sauvegarde-maquette-cahier` (commit 88f18f4e, lue sans rien modifier) et sur les règles du dépôt au commit c6291bd5 (règles des parties 2 à 17 installées ; celles de la partie 18 encore à écrire, son étude faisant foi là où les règles se taisent). Le plan à 26 modules (module 19, « Stock avancé ») et ses cinq tables sont lus sur la branche `claude/sauvegarde-modules-etapes` (commit 4b7c5f4d), qui seule les porte.

Lu pour l'étude :

- `CLAUDE.md` ; les règles, lues en entier : `achats-et-stock.md`, `catalogue.md`, `societe-et-etablissements.md`, `comptabilite.md`, `isolation-et-lectures.md`, `ecrans.md`, `nouveau-piliqi.md`, `organisation-du-travail.md` ; par recherche ciblée sur le stock, l'inventaire, la casse, les unités, l'import et la cession : `livre-de-police-et-occasion.md`, `prix-et-tva.md`, `prix-et-tva-des-achats.md`, `caisse-et-clotures.md`, `charges-et-tva.md`, `declaration-de-tva.md`, `tva-exigible-et-regimes.md`, `comptes-et-equipe.md`, `emails-audit-fichiers.md`, `paiements-et-avoirs.md`, `tableau-de-bord.md`, `hebergement-chantiers-location.md`, `territoires-et-ventes-hors-de-france.md`, `cabinets.md`, `isolation-cabinets.md`, `production-comptable-du-cabinet.md`, `facture-electronique.md`, `developpement.md` ; `.claude/feuille-de-route.md` (étape 7) ;
- le plan à 26 modules, module 19 en entier (objet, étude, tables, gestes, écrans, cas de référence `stock_avance`, écriture, tests) ; ses tables `fiches_stock`, `lignes_fiche_stock`, `categories_produits`, `unites_produits`, `imports_catalogue` ; l'entrée ST1 de `cahier/4` de la même branche ;
- `cahier/1` (M10, travaux d'inventaire et extournes, EF-M10-03, RG-M10-02) ; `cahier/2` (`mouvements_stock`, `produits`, `services`, `inventaires_ouverture`, `lignes_inventaire_ouverture`, `periodes_activite`, `etablissements`, `sequences_documents`, `referentiel_autorisations_etablissement`, `0-index.md`) ; `cahier/4` (R46, R50, R51, R172, R243, S26) ; `cahier/5` (L78, L19, L26) ;
- `PARTIES-ET-ECRANS.md` (part 19 : aucun écran rangé ; D1 ; parties 4, 5, 11, 12, 14 pour ce que la partie 19 leur impose) ;
- les études 4 (Q4.1, Q4.4, N4.7), 5 (D1, D2, Q5.1 à Q5.5, M5.28, M5.43, M5.48, M5.49, N5.2, N5.8, F5.11, « Ce que la partie 5 prépare pour les parties 12 et 19 »), 6 (Q6.4), 9 (D3, E9.12), 11 (N11.9, complément de R51), 14 (N14.2, R14.3), 16 (D4, Q16.1, Q16.2), 17 (Q17.7), 18 (modèle et Q18.2, Q18.4) ;
- le code de la maquette : `app-listes.js` (`pgProduits`), `app-etab2.js` (`pgProduitForm`, `F.prsave`, `pgProduit`, `pgInventaires`, `pgInventaire`, `A.invnew`), `app-fin3.js` (`pgStock`), `app-m1.js` (« Céder l'établissement », `A.m1ceder`, `F.m1ceder`), `app-etab.js` et `app-cabr2.js` (bandeau d'un établissement cédé), `app-real3.js` ;
- les images : `modeles/ecrans/etablissement/` 001, 014, 015, 020, 070 (et 028, 037, 040, 053, 054, 059 par leur fiche) ; `modeles/ecrans/societe/` 105, 109 ; `en-cours/images-module-05/` E5.1, E5.2, E5.3 (denrée), E5.8, E5.11, N5.2, N5.8 ; `en-cours/images-module-04/` N4.7 (aperçu des services) ; `en-cours/images-module-09/` E9.12 (céder, adresse retirée) ; `en-cours/images-module-1/` A-etablissements, A-modification ; et les LISEZMOI des modules 4, 5, 9 et 14 ;
- les textes de droit de la section 8, lus le 13/12/2026.

Décisions de l'éditeur appliquées : les écrans de la société et des établissements tirés de la maquette unique se gardent tels quels, complétés seulement de ce qu'une règle exige, à leur style, sans rien retirer ni changer d'autre (13/12/2026) ; les écrans nouveaux se dessinent au style nouveau de `ecrans.md` (09/12/2026), chaque image étant acceptée sauf refus de l'éditeur (13/12/2026) ; le cabinet lié et l'expert-comptable déclaré ont les mêmes droits, seul le lieu change (12/12/2026) ; « établissement », jamais « magasin » (07/12/2026) ; un établissement est strictement isolé ; l'éditeur n'est jamais obligé de répondre : chaque question porte une option a recommandée, appliquée sans réponse, et une recommandation ne remplace jamais une décision écrite de l'éditeur (13/12/2026) ; la page de revue montre « Tel qu'il est » à côté de « Ce que je vais faire » (13/12/2026). Q16.1, Q16.2, Q17.7, Q18.2 et Q18.4 restent ouvertes : rien ne se construit ici sur leur option a.

Repères utilisés :

- M19.1 à M19.58 : manques ; D1 à D6 : décisions de droit de cette étude, à numéroter dans `cahier/4` par le coordinateur ; « cahier/4 · R51 » : une entrée existante ; « ST1 de la branche » : l'entrée de `cahier/4` de `claude/sauvegarde-modules-etapes`, absente du cahier courant ; « D2 de l'étude de la partie 5 » : un repère d'une autre étude ;
- Q19.1 à Q19.6 : questions à l'éditeur ;
- E19.1 à E19.13 : écrans existants complétés ; N19.1 à N19.10 : écrans nouveaux ; F19.1 à F19.6 : défauts ;
- IL19.1 à IL19.3 : lignes d'isolation à écrire ; LR19.1 à LR19.16 : lignes de règle à écrire ;
- C19.1 à C19.12 : contradictions ;
- [S1] à [S13] : sources (section 8) ; PC19.n et CG19.n : phrases pour les pages légales (section 9).

Vocabulaire. Une « fiche de stock » est la fiche de comptage ou la fiche de casse (et, selon Q19.2 a, la fiche de transfert), le document numéroté de l'établissement qui seul justifie un ajustement à la main du grand livre du stock (`achats-et-stock.md`, l. 64). Un « manquant » est l'écart négatif d'une ligne de comptage, un « surplus » son écart positif. La « démarque inconnue » est l'ensemble des vols de faible importance d'un commerce de détail, constatés par le seul comptage (BOI-TVA-DED-60-30, § 50 [S1]). Un « inventaire complet » est une fiche de comptage qui couvre tous les produits suivis en stock de l'établissement ; un « comptage tournant » n'en couvre qu'une partie, et s'appelle « Comptage partiel » à l'écran. La « cession » est celle d'un établissement par le geste « Céder » du propriétaire (`societe-et-etablissements.md`, l. 25) ; le « repreneur » est la société qui reprend l'activité, toujours une autre société dans PILIQI (l. 103).

Ce que couvre la partie 19, et où c'est défini :

| Sujet | Définition lue | Ce qu'elle en dit |
|---|---|---|
| Comptage du stock (inventaire annuel et tournant, fiche, écarts) | Plan, module 19, objet et étude ; `cahier/5` L78 ; feuille de route, étape 7 ; `achats-et-stock.md`, l. 64 et 69 | Document numéroté avec motif, validé par le propriétaire, un responsable ou un compte autorisé ; jamais par un cabinet ni un expert-comptable déclaré |
| Casse, perte, vol, péremption, don | Plan, module 19 ; ST1 de la branche ; `achats-et-stock.md`, l. 64 | Fiche de casse ; TVA déduite à reverser sauf destruction prouvée, vol avec plainte, démarque inconnue ; le don n'y est pas |
| Catégories de produits | Plan, module 19 (`categories_produits`) ; feuille de route ; N4.7 (colonne « Catégorie » de l'import des services) | Propres à l'établissement, archivées jamais supprimées |
| Unités de vente et de mesure | Plan (`unites_produits`, codes EN 16931 entiers) ; `societe-et-etablissements.md`, l. 135 ; `catalogue.md`, l. 51 ; Q5.1 a | Quantités entières ; vente au poids et étiquettes « jusqu'à la partie 19 » |
| Import de fichiers | `catalogue.md`, l. 74 ; Q4.1 a et N4.7 ; plan (`imports_catalogue`) ; `cahier/5` L78 | Clients et services par établissement, fournisseurs dans la société, jamais un produit suivi en stock ; inventaire d'ouverture par fichier (plan) |
| Cession d'un établissement | `societe-et-etablissements.md`, l. 25, 26, 103 ; `caisse-et-clotures.md`, l. 105 ; `facture-electronique.md`, l. 25 ; plan | Stock sorti au coût moyen, valeur HT remise au propriétaire, « rien d'autre ne suit » |
| Écrans à créer | Plan, module 19, « Écrans à créer » ; `PARTIES-ET-ECRANS.md`, D1 | Liste et fiche de comptage ; fiche de casse ; catégories et unités ; import ; cession ; onglet « Comptage » de 020 et 059 |

## 1. En bref

- **Le stock avancé, d'abord : la règle exige déjà la fiche de comptage ou de casse, mais rien ne dit ce qu'elle contient, ce qu'elle fait de la TVA ni comment l'inventaire se fait.** `achats-et-stock.md`, l. 64, impose que tout ajustement à la main passe par « un document numéroté (fiche de comptage ou de casse) avec son motif », sans écran, sans motif fermé ni calcul ; la l. 55, qui dresse la liste des documents qu'un mouvement du grand livre peut désigner, ne la nomme même pas (C19.11). Le droit, lu le 13/12/2026, demande pourtant trois choses que PILIQI ne fait pas : reverser la TVA déduite d'une marchandise disparue, sauf destruction justifiée, vol avec plainte ou démarque inconnue d'un détaillant (BOI-TVA-DED-60-30 [S1] ; CGI, ann. II, art. 207 [S5]) ; ne pas reverser celle d'un don d'invendus à une association reconnue d'utilité publique ou à une banque alimentaire (CGI, art. 273 septies D [S4]) ; inventorier tout le stock au moins une fois tous les douze mois (C. com., L. 123-12 [S2]). D1 à D3 y répondent, et la partie gagne dix écrans nouveaux.
- **Manques : 58** (section 3) : 20 de droit, 16 besoins des professionnels, 1 d'écrans et d'états (le tableau des états de la partie), 6 d'isolation, 6 de vitesse, 9 pour le lot du code.
- **Six décisions de droit (section 4)** :
  - D1 : fiche de casse à motif fermé (destruction et sa raison, perte, vol et sa plainte, don) ; sortie au coût moyen ; TVA déduite moyenne par unité, tenue comme le coût moyen, reversée sauf destruction justifiée, vol avec plainte, démarque inconnue ; taux de TVA déduite sur chaque ligne d'inventaire d'ouverture ; ligne 15 de la CA3 ; écriture `607` / `44574` au journal `AC` ; jamais au-delà du stock du livre ; avertissement avant de détruire un invendu ;
  - D2 : don d'invendus noté par la fiche de casse : bénéficiaire et son type, sans TVA à reverser pour une association reconnue d'utilité publique ou une banque alimentaire, attestation attendue et rappelée, valeur au coût de revient montrée pour la réduction d'impôt, jamais calculée ;
  - D3 : comptage complet ou partiel, à plusieurs, sans voir les quantités du livre, instant gardé par ligne, code-barres, feuille imprimable, choix pour chaque produit non compté, note au-delà de 10 % ou 50 € d'écart, rappel de l'inventaire à onze mois et urgent à douze, phrase datée de l'état du stock, conservation dix ans ;
  - D4 : import en CSV au modèle de PILIQI (UTF-8, point-virgule, 5 Mo, 20 000 lignes), contrôlé ligne par ligne, cellules lues comme du texte, import partiel, file d'attente par paquets de 500 avec reprise ; un inventaire d'ouverture s'importe en brouillon, jamais en produits ;
  - D5 : clients importés avec leur source déclarée, origine gardée sur chaque fiche, rappel de l'information des personnes dans le mois (RGPD, art. 14 [S11]) ; fichier effacé trente jours après, sauf celui d'un inventaire d'ouverture appliqué, gardé dix ans ;
  - D6 : cession : la fenêtre montre ce qui sortira et les phrases à savoir (ligne E2, publication, salariés, délais de cessation), l'établissement passe « Cession en cours » le temps d'une tâche, puis « Cédé » ; le propriétaire reçoit la valeur sortie, l'état du stock du jour et les chiffres d'affaires mensuels HT (C. com., L. 141-2 [S2]).
- **Six questions (section 5)**, l'option a recommandée et appliquée sans réponse : Q19.1 vente au poids (étiquettes de prix imprimées dans le navigateur, quantités toujours entières) ; Q19.2 transfert entre établissements (deux documents sans lien en base) ; Q19.3 objet d'occasion volé ou perdu (fiche de casse et mention datée au livre) ; Q19.4 lots et dates limites (aucun suivi) ; Q19.5 prix de cession pour la ligne E2 (une phrase seulement) ; Q19.6 import des articles fabriqués (oui, menus exceptés).
- **Écrans (section 6)** : 13 écrans existants complétés (E19.1 à E19.13 : produits, mouvements, fiche produit, inventaire d'ouverture, « À faire », téléchargements, services, stock de la société, fenêtre de cession, bandeau de l'établissement cédé, import, état du stock, état du stock du cabinet) ; 10 écrans nouveaux (N19.1 à N19.10 : liste « Comptages et casses », fiche de comptage, validation, fiche de casse, feuille imprimable, catégories et unités, import d'un inventaire, étiquettes, fiche d'entrée d'un transfert, documents de la cession) ; 6 défauts (F19.1 à F19.6), dont la fenêtre de cession E9.12 sans nom retapé ni mot de passe, la phrase « Stock actuel » incomplète, le vieux mot « magasin » des images 015, 020, 070 et 105, et l'extourne de l'écriture du stock dans N11.9.
- **Douze contradictions (section 7)**, dont C19.1 (le plan importe des produits, la règle l'interdit), C19.2 (un CSV n'est pas un type de fichier reçu), C19.3 (la vente au poids promise « jusqu'à la partie 19 », les unités entières du plan), C19.4 (la marque dépassée de L78 sur le comptage par un cabinet), C19.8 (une seule lecture du livre par fiche) et C19.9 (le don absent des motifs).
- **Parité** : ni le cabinet lié ni l'expert-comptable déclaré ne comptent, ne cassent, n'importent ni ne cèdent ; ils lisent le stock aux mêmes données, l'un dans le dossier, l'autre dans l'espace de la société. Il leur manque la lecture des fiches validées, pièces de l'inventaire et de la TVA à reverser : IL19.2 la donne au cabinet lié, l'expert-comptable déclaré la recevant par `isolation-et-lectures.md`, l. 81. Rien ne se bâtit ici sur Q16.1, Q16.2, Q17.7, Q18.2 ni Q18.4, qui restent ouvertes.
- **Isolation** : chaque fiche, import, catégorie, unité et cession reste dans l'établissement actif, l'import de fournisseurs dans la société ; la recherche des doublons d'un import ne regarde jamais ailleurs ; la valeur sortie à la cession ne se montre qu'au propriétaire ; le repreneur ne lit rien du cédant ; un transfert se fait par deux documents sans lien. Trois lignes d'isolation (IL19.1 à IL19.3).
- **Vitesse** : une table de totaux nouvelle, `totaux_ajustements_stock_jour` (LR19.12), et la date du dernier comptage gardée sur chaque produit ; une ligne de comptage lit la quantité gardée après le dernier mouvement de son produit à son instant (M5.43 de l'étude de la partie 5, dont la partie 19 dépend), jamais en sommant le grand livre ; la cession et l'import de plus de 500 lignes passent par une file d'attente, par paquets.
- **Taille des règles** : seize lignes de règle (LR19.1 à LR19.16) dans onze fichiers ; aucun ne dépasse 40 000 caractères : `achats-et-stock.md` 26 813, `isolation-et-lectures.md` 38 872, `societe-et-etablissements.md` 39 440 (20 de moins, la l. 135 réécrite), `paiements-et-avoirs.md` 33 172, `comptabilite.md` 32 042 avec l'étude 18.

## 2. Ce qui est complet

### 2.1 Ce que lisent et font le cabinet lié et l'expert-comptable déclaré

Aucun des deux ne compte, ne casse, n'importe ni ne cède : ces gestes sont ceux de la société, dans ses établissements (`cabinets.md`, l. 20 et 23 ; `achats-et-stock.md`, l. 64 ; feuille de route, étape 7). Ils lisent le stock et tiennent la comptabilité qui en découle.

| Geste | Cabinet lié | Expert-comptable déclaré | Mêmes données, même façon ? |
|---|---|---|---|
| Lire l'état du stock à une date (inventaire de fin d'exercice) | Dossier du client, « Ventes et achats », « Voir l'état du stock à une date » (N14.2 de l'étude de la partie 14), pour les rôles qui lisent les pièces (`isolation-cabinets.md`, l. 25) | Espace de la société, « Ventes et achats », la fenêtre de la société telle quelle (N14.2 ; `isolation-et-lectures.md`, l. 81 et 83) | Oui ; la phrase « Quantités du grand livre, sans comptage » change aux deux lieux (E19.12, E19.13) |
| Lire la valeur du stock par mois | « Mois par mois » du dossier (`cabinets.md`, l. 20) | La même page de la société (l. 81) | Oui |
| Lire les fiches de comptage et de casse validées (pièces de l'inventaire et de la TVA à reverser) | Aucune règle : manque M19.38, IL19.2 | Aucune règle : suit le cabinet par l. 81 une fois IL19.2 écrite | Oui après IL19.2 |
| Valider l'écriture du stock à la clôture (`37` / `6037`) | Dossier, comptabilité, travaux d'inventaire, validés par le chef de mission (`comptabilite.md`, l. 20 et 83) quand l'exercice est « Tenue dans PILIQI » ; pour un exercice « Tenue hors de PILIQI » : dépend de Q16.1, ouverte | Espace de la société, « Comptabilité », travaux d'inventaire (N11.9 ; `comptabilite.md`, l. 18) | Oui pour « Tenue dans PILIQI » ; le reste dépend de Q16.1 |
| Saisir une dépréciation (`397`) | Même lieu, au brouillard puis validée par qui le peut (`comptabilite.md`, l. 26) | Même lieu | Oui ; qui arrête les comptes qui la portent dépend de Q17.7, ouverte |
| Saisir le stock de matières premières (`31` / `6031`, `32` / `6032`) | Même lieu (`comptabilite.md`, l. 85) | Même lieu | Oui |
| Porter la TVA à reverser d'une fiche en ligne 15 de la CA3 | La CA3 préparée par le cabinet (`declaration-de-tva.md`, l. 64) : la ligne ne la connaît pas (M19.6, LR19.9) | La CA3 notée ou préparée selon sa déclaration : même manque | Oui après LR19.9 |
| Lire le document des chiffres d'affaires mensuels d'un établissement cédé (C. com., L. 141-2) | Par sa lecture des chiffres du client (`cabinets.md`, l. 20), une fois D6 écrite | Même lecture | Oui |

### 2.2 Ce que les règles et la maquette tiennent déjà

| Point | Règle | Maquette | Ce qui manque |
|---|---|---|---|
| Un ajustement à la main passe par une fiche numérotée avec motif, validée par le propriétaire, un responsable ou un compte autorisé | `achats-et-stock.md`, l. 64 ; autorisation `produit.ajuster_stock` (`cahier/2`, `referentiel_autorisations_etablissement`) | Aucun écran ; 070 et E5.3 disent « Il ne se modifie pas ici » | Écrans (N19.1 à N19.4), motifs, TVA à reverser (D1, D2) |
| Grand livre en ajout seul, chaque mouvement justifié par un document | `achats-et-stock.md`, l. 55 | E5.2 (onglet « Mouvements ») | La fiche de stock manque à la liste des documents (C19.11, LR19.1) |
| Coût moyen pondéré, coût de sortie | `achats-et-stock.md`, l. 48 à 53 ; cahier/4 · R50 | E5.2, N5.8 | La sortie d'une casse au coût moyen (D1) |
| État du stock à une date, sans dépréciation calculée | `achats-et-stock.md`, l. 66 à 71 ; cahier/4 · R51 | N5.8, N14.2 | La phrase après un comptage (D3, E19.12) |
| Écriture du stock à la clôture, jamais extournée | `comptabilite.md`, l. 83 à 85 ; cahier/4 · R172 | N11.9 (étude de la partie 11) | N11.9 dit l'inverse (C19.5) |
| Inventaire d'ouverture jusqu'à la première vente | `achats-et-stock.md`, l. 33 à 35 | 020, 059, N5.2, E5.8 | Import par fichier (D4, N19.7) ; TVA déduite à l'achat de chaque ligne (D1) |
| Import des clients et des services par établissement, des fournisseurs dans la société, jamais d'un produit suivi en stock | `catalogue.md`, l. 74 | N4.7 (fichier, aperçu, résultat ; services ; fournisseurs) | Format CSV hors des fichiers reçus (C19.2) ; grands fichiers (D4) ; données personnelles (D5) ; articles fabriqués (Q19.6) |
| Rien ne se copie entre établissements | `isolation-et-lectures.md`, l. 21 ; Q4.4 a | — | Transfert de marchandises (Q19.2) |
| Cession : propriétaire seul, nom retapé, mot de passe, société validée ; cédé ne se rouvre jamais | `societe-et-etablissements.md`, l. 25 et 26 ; `comptes-et-equipe.md`, l. 87 | `app-m1.js` (`A.m1ceder`) ; A-modification ; E9.12 | E9.12 sans le nom retapé ni le mot de passe (F19.1) ; valeur du stock, documents, rappels (D6, E19.9) |
| Stock sorti au coût moyen à la cession, valeur HT remise au propriétaire | `societe-et-etablissements.md`, l. 103 | Aucun écran ne la montre | D6, E19.9 |
| Clôtures et archive finales d'un établissement fermé | `caisse-et-clotures.md`, l. 105 | — | Rien pour la partie 19 |
| Adresse de réception retirée à la cession | `facture-electronique.md`, l. 25 ; D3 de l'étude de la partie 9 | E9.12 | Rien |
| Seuil d'alerte, alertes et récapitulatif du jour | `achats-et-stock.md`, l. 65 ; `emails-audit-fichiers.md`, l. 17 et 18 ; Q5.5 a | E5.11 | Rien ; le rappel d'inventaire s'y ajoute (D3) |
| Quantités entières | `ecrans.md`, l. 32 ; Q5.1 a | Partout | Vente au poids et étiquettes (Q19.1) |
| Quantité nette et unité de mesure sur la fiche, pour de futures étiquettes | `catalogue.md`, l. 51 | Non dessinées | Q19.1 |
| Article fabriqué sans stock ; matières premières en charges, sans stock | `achats-et-stock.md`, l. 21 ; `comptabilite.md`, l. 85 ; D4 de l'étude de la partie 16 | N5.1 | Rien : le restaurateur n'a ni comptage ni casse dans PILIQI (M19.21) |
| Produit d'occasion à stock 0 ou 1 | `livre-de-police-et-occasion.md`, l. 73 | Partie 12 | Sa perte ou son vol (Q19.3) |

## 3. Ce qui manque

### 3.1 Droit

- **M19.1 · La fiche de casse n'a pas de règle de TVA dans le cahier courant.** La TVA déduite d'une marchandise disparue se reverse (CGI, ann. II, art. 207, VI, 1° [S5] ; BOI-TVA-DED-60-30, § 20 [S1]), sauf destruction justifiée (§ 30), vol prouvé par une plainte (§ 40) et démarque inconnue d'un détaillant (§ 50). ST1, qui le décide, n'existe que sur la branche `claude/sauvegarde-modules-etapes` ; `achats-et-stock.md` ne dit que le document. → D1.
- **M19.2 · La base du reversement n'est pas sûre pour un produit né d'un inventaire d'ouverture.** Le reversement porte sur la TVA « initialement déduite » (§ 20, § 110) ; l'inventaire d'ouverture entre le stock « sans TVA ni fournisseur » (`achats-et-stock.md`, l. 33), alors que la société a déduit cette TVA avant PILIQI ; pour une activité reprise, le repreneur « est réputé continuer la personne du cédant, notamment à raison des régularisations » (CGI, art. 257 bis [S4]). Le plan ajoute `lignes_inventaire_ouverture.taux_tva_deduite`, que le cahier courant n'a pas. → D1.
- **M19.3 · La preuve d'une destruction n'est pas dite.** Une destruction accidentelle se prouve (incendie, inondation, transport) ; une destruction volontaire de marchandises devenues invendables se justifie par « sa traduction en comptabilité » (§ 30). PILIQI ne demande aucune pièce et ne distingue pas les deux. → D1.
- **M19.4 · Le vol sans plainte et le vol avec plainte ne se distinguent pas.** Seule la plainte pour vol ou abus de confiance déposée auprès du procureur évite le reversement (§ 40 ; ann. II, art. 207, VI). → D1.
- **M19.5 · La démarque inconnue n'a ni condition ni garde-fou.** Elle ne vaut que pour un commerçant détaillant victime de petits vols « dans les proportions habituellement constatées », sans plainte (§ 50). → D1.
- **M19.6 · La ligne 15 de la CA3 ne reçoit pas la TVA à reverser d'une fiche.** `declaration-de-tva.md`, l. 64, y met l'avoir fournisseur, l'extourne d'une charge et le prorata en baisse ; la notice met en ligne 15 « le reversement de la taxe déductible en application de l'article 207 de l'annexe II » [S9] ; le reversement est dû avant le 25 du mois qui suit l'événement (ann. II, art. 207, VI). → D1, LR19.9.
- **M19.7 · Aucune écriture comptable ne porte la TVA à reverser.** `comptabilite.md` a le compte `44574` « TVA antérieurement déduite à reverser » (l. 55) mais ne dit pas quelle écriture le mouvemente ; le plan propose `607` au débit, `44574` au crédit, au journal `AC` de l'établissement. → D1, LR19.13.
- **M19.8 · Le don d'invendus n'existe pas.** Un don d'invendus neufs à une association reconnue d'utilité publique d'intérêt général humanitaire, éducatif, social ou charitable ne régularise pas la TVA (CGI, art. 273 septies D [S4]), sur attestation du bénéficiaire (ann. III, art. 84 B [S6]) ; l'administration admet les banques alimentaires de la Fédération française des banques alimentaires (BOI-TVA-DED-60-30, § 70) ; le don en nature se valorise au coût de revient pour la réduction d'impôt (CGI, art. 238 bis, 1 [S4]). Le plan ne connaît que destruction, perte et vol. → D2.
- **M19.9 · Détruire un invendu peut être interdit.** Un distributeur alimentaire ne peut rendre délibérément impropres à la consommation des invendus encore consommables (C. env., L. 541-15-5 [S7]) ; un invendu non alimentaire neuf se réemploie, se donne ou se recycle, sauf exceptions (L. 541-15-8, I [S7]), sous peine d'une amende administrative jusqu'à 15 000 € pour une personne morale (III). La fiche de casse ne demande pas pourquoi l'objet est détruit. → D1, D2.
- **M19.10 · L'inventaire annuel n'est ni rappelé ni attesté.** Tout commerçant contrôle par inventaire, au moins une fois tous les douze mois, l'existence et la valeur des éléments de son patrimoine (C. com., L. 123-12 [S2]) ; les données d'inventaire se conservent et s'organisent pour justifier le contenu et l'évaluation de chaque poste du bilan (R. 123-177 [S2]). PILIQI ne dit jamais quand l'établissement a compté pour la dernière fois. → D3.
- **M19.11 · Un comptage pendant que l'établissement vend fausse l'écart.** Le plan lit le grand livre à un seul instant par fiche (`compte_le`) ; un comptage tournant qui dure une journée, ventes ouvertes, compare une quantité comptée à 15 h à un livre lu à 9 h. → D3, C19.8.
- **M19.12 · La conservation des fiches et de leurs pièces n'est pas écrite.** Pièces justificatives de l'inventaire et de la TVA à reverser, elles se gardent dix ans, sans blanc ni altération (C. com., L. 123-22 [S2]) ; la liste de `caisse-et-clotures.md`, l. 108 à 110, ne les nomme pas. → D3, LR19.10.
- **M19.13 · L'état du stock ne se lit pas par catégorie.** À l'inventaire, les stocks s'évaluent « unité par unité ou catégorie par catégorie », et « le prix et les perspectives de vente » servent à juger des dépréciations (PCG, art. 214-22 [S3]). → D3, E19.12.
- **M19.14 · Le fichier d'un import n'entre dans aucun type reçu.** `catalogue.md`, l. 74, dit que le fichier « suit les règles des fichiers reçus » ; ces règles n'acceptent qu'un PDF, un JPEG ou un PNG, et un relevé bancaire (`emails-audit-fichiers.md`, l. 77 et 78). Un CSV de clients serait refusé. → D4, C19.2, LR19.8.
- **M19.15 · Un fichier importé peut porter des formules.** Une cellule qui commence par `=`, `+`, `-`, `@`, une tabulation ou un retour à la ligne s'exécute dans un tableur à la réouverture (OWASP [S13]) ; la règle protège l'export (`emails-audit-fichiers.md`, l. 68), pas la lecture ni la réexportation de ce qui a été importé. → D4.
- **M19.16 · Les clients importés arrivent sans information des personnes.** Quand les données ne viennent pas de la personne, le responsable lui donne, dans un délai d'un mois au plus, les informations de l'article 14, dont « la source d'où proviennent les données » (RGPD, art. 14, 2 f) et 3 a) [S11]) ; la CNIL rappelle que l'acquéreur d'un fichier informe les personnes et que les données gardées à des fins comptables ou de contentieux ne se transmettent pas [S12] ; le fichier lui-même, gardé dix ans comme une pièce, contredirait la minimisation (art. 5, 1 c) et e)). → D5.
- **M19.17 · La TVA de la cession n'est pas dite.** Le stock transmis avec le fonds, entre redevables, ne porte pas de TVA, et le repreneur continue la personne du cédant (CGI, art. 257 bis ; BOI-TVA-CHAMP-10-10-50-10, § 10, 20 et 60 [S8]) ; la simple vente d'un stock, hors transmission du fonds, est une livraison taxable (§ 10) ; la transmission se déclare en ligne E2 de la CA3 [S9]. → D6, Q19.5.
- **M19.18 · Le cédant doit viser un document que PILIQI peut lui donner.** « Au jour de la cession, le vendeur et l'acquéreur visent un document présentant les chiffres d'affaires mensuels réalisés entre la clôture du dernier exercice comptable et le mois précédant celui de la vente » (C. com., L. 141-2 [S2]) ; PILIQI a ces chiffres par établissement (`totaux_ventes_jour`, `developpement.md`). → D6.
- **M19.19 · Les obligations autour de la cession ne sont pas rappelées.** Publication dans la quinzaine par l'acquéreur (L. 141-12 [S2]) ; information des salariés au plus tard un mois avant la vente dans une entreprise sans comité social et économique (L. 141-23, rédaction de la loi n° 2026-403 du 26/05/2026 [S2]) ; déclaration de TVA dans les trente jours d'une cession ou cessation d'activité (CGI, art. 287, 4 [S4]) ; pour un entrepreneur individuel, avis dans les quarante-cinq jours et déclaration du bénéfice dans les soixante jours (art. 201, 1 et 3 [S4]). PILIQI n'en dit rien. → D6.
- **M19.20 · Le prix à l'unité de mesure reste sans outil.** Le vendeur informe le consommateur des prix par marquage, étiquetage ou affichage selon des arrêtés (C. consom., L. 112-1 [S10]), dont celui du 16/11/1999 sur le prix à l'unité de mesure de certains préemballés (lu en résumé) ; la fiche porte la quantité nette et l'unité de mesure « pour de futures étiquettes » (`catalogue.md`, l. 51), que PILIQI n'imprime pas « jusqu'à la partie 19 » (`societe-et-etablissements.md`, l. 135). → Q19.1.

### 3.2 Besoins des professionnels

- **M19.21 · Le restaurateur n'a pas de stock dans PILIQI, et ne doit pas en avoir.** Sans « Revente d'articles », ni produit suivi, ni comptage, ni casse (`achats-et-stock.md`, l. 21) ; ses denrées sont des charges `601` ou `602` et leur stock de clôture une écriture `31` / `6031` saisie (`comptabilite.md`, l. 85 ; D4 de l'étude de la partie 16). Ses pertes (denrées périmées jetées) n'appellent aucun document de PILIQI : la destruction se traduit par la variation du stock à la clôture. Reste sans outil le vol de matières premières ou de biens de frais généraux, dont la TVA se reverse aussi (§ 20) : une limite à écrire (LR19.6), que qui tient la comptabilité régularise par une écriture saisie.
- **M19.22 · Le commerçant compte vite.** Il veut scanner les codes-barres (chaque lecture ajoute une unité), compter sur son téléphone, imprimer une feuille de comptage. → D3, N19.2, N19.5.
- **M19.23 · Le chef de rayon compte un rayon.** Un comptage tournant se limite à une catégorie ou à une zone écrite (« Réserve », « Vitrine 2 »), et la liste des produits non comptés depuis longtemps lui dit par où commencer. → D3, N19.1, N19.2.
- **M19.24 · Plusieurs personnes comptent en même temps.** Deux magasiniers comptent la réserve et la surface de vente ; leurs saisies sur la même fiche ne doivent ni s'écraser ni compter deux fois. → D3.
- **M19.25 · Le comptage à l'aveugle.** Qui compte ne doit pas voir la quantité du livre, sinon il la recopie ; qui valide voit l'écart. → D3, N19.2.
- **M19.26 · Le gérant explique les écarts.** Il veut voir l'écart en quantité et en valeur de chaque ligne, une note sur les grands écarts, la valeur des pertes du mois par motif, et retrouver qui a compté. → D3, N19.3, E19.5.
- **M19.27 · L'expert-comptable prépare l'inventaire de fin d'exercice.** Il lit l'état du stock à la date de clôture avec la date du dernier inventaire complet, les fiches de l'exercice et leur TVA à reverser, la valeur des pertes ; la colonne « Dernière vente » l'aide pour la dépréciation, qu'il fixe seul (`achats-et-stock.md`, l. 70). → D3, IL19.2, E19.12, E19.13.
- **M19.28 · Le repreneur arrive avec ses fichiers.** Catalogue de services et d'articles fabriqués, clients, fournisseurs, inventaire d'ouverture de centaines de produits nouveaux ; il ne peut rien lire du cédant, même client de PILIQI (l. 103). → D4, D5, N19.7, Q19.6.
- **M19.29 · Le cédant veut savoir ce qu'il cède.** La valeur du stock sorti, l'état du stock du jour, le document des chiffres d'affaires mensuels, ce qui reste ouvert (brouillons, objets en dépôt, quantités négatives). → D6, E19.9.
- **M19.30 · L'enseigne à plusieurs établissements déplace des marchandises.** Une société qui réassortit un établissement depuis un autre n'a aucun moyen de le noter : rien ne se copie entre établissements (`isolation-et-lectures.md`, l. 21). → Q19.2.
- **M19.31 · L'épicier suit des dates limites.** Dates limites de consommation et numéros de lot ne sont pas suivis ; le plan les met « à l'étude ». → Q19.4.
- **M19.32 · Le revendeur d'occasion perd ou se fait voler un objet.** Un produit d'occasion (stock 0 ou 1) ne peut entrer dans une fiche de casse (déclencheur `lignes_fiche_stock_produit_suivi` du plan) : volé, il reste en stock pour toujours. → Q19.3, C19.7.
- **M19.33 · Les catégories servent partout dans l'établissement.** Filtre de « Produits », de « Services » et des articles fabriqués, regroupement de l'état du stock, choix d'un comptage tournant ; N4.7 montre déjà une colonne « Catégorie » à l'import des services sans qu'aucune règle la définisse. → LR19.7, N19.6.
- **M19.34 · L'unité d'un produit doit atteindre la facture électronique.** Chaque ligne d'une facture électronique porte un code d'unité (norme EN 16931, recommandations 20 et 21 de l'UN/CEFACT, liste non relue le 13/12/2026) ; aucune règle ne dit lequel. Le plan retient une liste fermée d'unités entières (C62, H87, PR, SET, DZN, XBX, XPK, XBO, XRO, XSA), C62 par défaut. → LR19.7.
- **M19.35 · Une unité changée après des ventes.** Changer l'unité d'un produit ne doit rien changer aux documents émis : chaque ligne recopie l'unité, figée à son enregistrement, comme elle recopie le taux. → LR19.7, N19.6.
- **M19.36 · Une catégorie ou une unité ne se supprime pas.** Archivée, elle reste sur ses produits et ne se choisit plus (plan) ; une catégorie vide se montre comme telle. → N19.6.

### 3.3 Écrans et états

- **M19.37 · Aucun des états de la partie n'est dessiné.** Le tableau ci-dessous dit où chacun se dessine.

| État | Écran | Repère |
|---|---|---|
| Comptage en cours (brouillon, plusieurs personnes) | Fiche de comptage | N19.2 |
| Comptage validé | Fiche de comptage, liste | N19.1, N19.2 |
| Écart à expliquer (manquant ou surplus au-delà du seuil) | Validation du comptage | N19.3 |
| Produit non compté (dans un inventaire complet ; depuis plus de 12 mois) | Validation ; liste ; « À faire » | N19.3, N19.1, E19.5 |
| Casse ou perte à motiver | Fiche de casse | N19.4 |
| Vol (avec ou sans plainte) | Fiche de casse | N19.4 |
| Produit périmé | Fiche de casse, motif « Destruction », raison « Périmé » | N19.4 |
| Don (attestation reçue ou attendue) | Fiche de casse, motif « Don » ; « À faire » | N19.4, E19.5 |
| Catégorie vide ou archivée | Catégories et unités | N19.6 |
| Unité changée après des ventes | Catégories et unités ; fiche produit | N19.6, E19.3 |
| Import en erreur ou en doublon (fichier refusé, lignes refusées, même fichier déjà importé) | Import | N19.7 |
| Import partiel, import en cours, import repris après une erreur | Import | N19.7 |
| Établissement en cours de cession | Bandeau ; « Établissements » de la société | E19.10, E19.9 |
| Établissement cédé | Bandeau ; carte | E19.10 |
| Stock négatif (au comptage, à la casse, à la cession) | Validation ; fenêtre de cession | N19.3, E19.9 |

### 3.4 Isolation

- **M19.38 · Le comptable ne lit pas les fiches de stock.** `isolation-cabinets.md`, l. 25, ouvre au cabinet lié l'état du stock à une date, pas les fiches qui le justifient et qui portent la TVA à reverser qu'il déclare ; l'expert-comptable déclaré lit « le même stock » (`isolation-et-lectures.md`, l. 81). → IL19.2.
- **M19.39 · Un import pourrait créer une ligne ailleurs.** Aucune règle ne dit qu'un import ne crée que dans l'établissement actif (un fournisseur dans la société active), ni que la recherche des doublons ne regarde que là, ni que le rapport ne cite jamais une ligne d'un autre établissement. → IL19.1.
- **M19.40 · La valeur du stock sorti à la cession n'a pas de lecteur défini.** La règle la remet « au propriétaire » (l. 103) ; ni un administrateur ni le repreneur ne la lisent ; le cabinet lié et l'expert-comptable déclaré la retrouvent par leur lecture du stock (l'état du stock au jour de la cession). → IL19.1, D6.
- **M19.41 · Un transfert entre établissements lirait les deux.** Selon Q19.2 a, chaque document reste dans son établissement, sans lien en base, et aucun écran d'un établissement ne nomme l'autre. → Q19.2.
- **M19.42 · Les lignes d'une fiche n'ont pas d'uuid.** `lignes_fiche_stock` (plan) se modifie ligne par ligne depuis l'écran, qui ne peut la désigner que par un uuid (`isolation-et-lectures.md`, l. 22). → M19.50.
- **M19.43 · La vérification de l'isolation ne connaît aucune table de la partie.** Les requêtes du plan existent pour ses cinq tables ; il faut celles des tables et colonnes ajoutées ici (`pieces_fiche_stock`, `imports_fournisseurs`, `totaux_ajustements_stock_jour`, auteur de chaque ligne comptée). → M19.50.

### 3.5 Vitesse

| Compteur ou liste | Table ou index |
|---|---|
| Valeur du stock de l'établissement, à la cession comprise | `totaux_stock_jour` (`developpement.md`) |
| Quantité du livre d'un produit à l'instant d'une ligne de comptage | la quantité gardée après chaque mouvement (M5.43 de l'étude de la partie 5), index (`etablissement_id`, `produit_id`, `survenu_le`) |
| Valeur des pertes, des écarts et de la TVA à reverser du jour, du mois, de l'année, par motif | **`totaux_ajustements_stock_jour`** (établissement, jour, nature et motif) : quantité, valeur HT au coût moyen, TVA à reverser ; écrite à la validation de chaque fiche (M19.44) |
| Date du dernier comptage d'un produit ; produits non comptés depuis 12 mois | **`produits.dernier_comptage_le`**, écrite à la validation ; index (`etablissement_id`, `dernier_comptage_le`) sur les produits suivis (M19.45) |
| Date du dernier inventaire complet de l'établissement (rappel, état du stock) | **index** (`etablissement_id`, `complet`, `valide_le` décroissant) de `fiches_stock` (M19.45) |
| Produits à sortir à la cession | **index partiel** de `produits` (`etablissement_id`) où le stock n'est pas nul (M19.49) |
| Brouillons de fiches dans l'« À faire » | index partiel de `fiches_stock` (`etablissement_id`) où le statut est brouillon |
| Dons sans attestation dans l'« À faire » | index partiel de `fiches_stock` (`etablissement_id`) où le motif est don et l'attestation absente |

- **M19.44 · Aucune table ne compte les ajustements.** La valeur des pertes du mois et la TVA à reverser ne doivent jamais se lire en relisant les fiches (`developpement.md`). → `totaux_ajustements_stock_jour`, LR19.12.
- **M19.45 · Le dernier comptage n'est gardé nulle part.** → colonne et index ci-dessus.
- **M19.46 · La quantité du livre à un instant dépend de la partie 5.** Sans la quantité gardée après chaque mouvement (M5.43), l'écart se calculerait en sommant le grand livre : la partie 19 ne se code qu'après.
- **M19.47 · Une cession de milliers de produits ne tient pas dans une requête web.** La cession écrit un mouvement par produit en stock : elle passe par une tâche en file d'attente, en une seule transaction découpée en paquets de 500 mouvements, l'établissement étant « Cession en cours » (fermé à toute écriture) jusqu'à la fin ; une erreur annule toute la transaction et la tâche reprend du début, la cession étant protégée par l'unicité de la période d'activité qui la porte. → D6, E19.10.
- **M19.48 · Un import de milliers de lignes ne doit pas bloquer.** Le fichier gardé se relit en file d'attente, par paquets de 500 lignes, chaque paquet dans sa transaction ; `lignes_traitees` dit où reprendre après une erreur ; les unicités (référence normalisée, SIREN, empreinte) rendent la reprise sans doublon ; l'écran montre la progression sans appeler le serveur plus d'une fois toutes les deux secondes. → D4, N19.7.
- **M19.49 · La liste des produits à sortir à la cession** se lit sur l'index partiel ci-dessus, jamais sur tout le catalogue.

### 3.6 Pour le lot du code

- **M19.50 · `cahier/2` n'a aucune table de la partie.** À reprendre de la branche, avec ces changements :
  - `fiches_stock` : `motif_casse` dans (destruction, perte, vol, don) ; `raison_destruction` (accidentelle, perime, invendable, impropre, rappel, recyclage) pour une destruction ; `beneficiaire_nom`, `beneficiaire_type` (reconnue_utilite_publique, banque_alimentaire, autre) pour un don ; `attestation_recue_le` ; `complet` (inventaire complet) ; `zone` (texte) ; `categorie_id` (comptage d'une catégorie) ; `masquer_livre` (comptage à l'aveugle) ; `nature` dans (comptage, casse, transfert), `transfert` selon Q19.2 a, avec `sens` (sortie, entree) et `meme_territoire_confirme` ; la contrainte `fiches_stock_comptage_date` s'efface (l'instant passe sur chaque ligne).
  - `lignes_fiche_stock` : `uuid` ; `compte_le` et `compte_par` (et son nom figé) par ligne ; `note` ; la quantité du livre lue à `compte_le` de la ligne ; `produit_d_occasion` accepté selon Q19.3 a.
  - Nouvelles : `pieces_fiche_stock` (`BelongsToEtablissement` : procès-verbal, constat, plainte, attestation de don ; fichier reçu, empreinte, conservation dix ans) ; `imports_fournisseurs` (`BelongsToSociete`, même forme que l'import d'un établissement) ; `totaux_ajustements_stock_jour` (`BelongsToEtablissement`).
  - `imports_catalogue` devient `imports_fichiers` : natures clients, services, articles fabriqués (selon Q19.6), inventaire d'ouverture ; `lignes_traitees` ; `fichier_efface_le` (D5) ; `source_declaree` (D5).
  - `categories_produits` et `unites_produits` telles que le plan, plus `services.categorie_id` et la catégorie des articles fabriqués ; `produits.quantite_nette` et `produits.unite_mesure` (`catalogue.md`, l. 51) ; chaque ligne de vente et d'achat recopie le code d'unité (M19.35).
  - `lignes_inventaire_ouverture.taux_tva_deduite` (D1).
  - `produits.dernier_comptage_le` et les index de 3.5.
- **M19.51 · Le grand livre ne connaît ni la fiche ni la cession comme source.** `mouvements_stock.source_type` reçoit `fiche_stock` (types `ajustement_comptage`, `sortie_casse`, et selon Q19.2 `sortie_transfert`, `entree_transfert`) et `periode_activite` (`sortie_cession`) ; `mouvements_stock_justifies` les vérifie. → LR19.1.
- **M19.52 · La série des fiches.** `sequences_documents` reçoit le type `fiche_stock`, par établissement et par année, continue et sans trou, le numéro donné à la validation.
- **M19.53 · Les jetons ne couvrent pas les gestes de la partie.** La liste de `paiements-et-avoirs.md` (l. 88 à 96) porte la validation d'achat et l'import de clients, de services ou de fournisseurs, pas la validation d'une fiche de stock, la validation d'un inventaire d'ouverture, l'application d'un import d'inventaire ni la cession. → LR19.14.
- **M19.54 · Le journal d'audit.** Validation d'une fiche, suppression d'un brouillon, ajout d'une pièce, création, renommage et archivage d'une catégorie ou d'une unité, dépôt, application et abandon d'un import, cession : chacun s'inscrit au journal d'audit de la société, au nom de son auteur, sans le contenu d'un fichier.
- **M19.55 · Les droits.** Compter, casser, donner : le propriétaire, un responsable de l'établissement et qui a `produit.ajuster_stock` ; voir la valeur et la TVA à reverser d'une fiche : en plus, `produit.voir_valeur_stock` (sans elle, les quantités seulement) ; catégories et unités : qui modifie les produits (`produit.update`) ; importer : qui crée ce que l'import crée (`catalogue.md`, l. 74), un inventaire d'ouverture par qui valide les achats et crée les produits (`achats-et-stock.md`, l. 33) ; céder : le propriétaire seul (`comptes-et-equipe.md`, l. 87) ; jamais un compte d'un cabinet ni un expert-comptable déclaré.
- **M19.56 · Les tests.** Chaque cas de D1 à D6 (destruction prouvée ou non, vol avec ou sans plainte, démarque inconnue, don avec et sans attestation, produit d'inventaire d'ouverture, reprise), la limite de 12 mois du rappel de part et d'autre, deux personnes qui comptent la même fiche en même temps (groupe `concurrence`), deux validations simultanées, une vente pendant un comptage, un import repris après une erreur, le même fichier importé deux fois, une formule dans une cellule, un fichier exécutable nommé `.csv`, une cession de 10 000 produits, chaque refus d'isolation (produit, catégorie, unité, pièce d'un autre établissement ; fournisseur d'une autre société), et chaque geste de chaque écran en navigateur.
- **M19.57 · `app:verifier-isolation`.** Ajouter les requêtes des tables nouvelles (M19.43) ; vérifier qu'aucune ligne de fiche ne vise une fiche, un produit ou une catégorie d'un autre établissement, qu'aucune pièce ne vise une fiche d'un autre établissement, qu'aucun import de fournisseurs ne vise une autre société.
- **M19.58 · Le cas de référence.** Le cas `stock_avance` du plan reste (7 comptés pour 9 au livre, écart −2 à 2,5000 € = −5,00 € ; TVA 0,5000 € par unité, manquant 2 : 1,00 € ; cession de 10 unités à 2,5000 € = 25,00 €) ; s'y ajoutent un don de 3 unités à une banque alimentaire avec attestation (aucune TVA à reverser, coût 7,50 € montré pour la réduction d'impôt) et un vol sans plainte de 2 unités nées d'un inventaire d'ouverture à 20 % sur 2,5000 € (TVA 0,5000 € par unité, 1,00 € à reverser).

## 4. Décisions de droit

Six décisions, là où aucune règle ne tranche, puis les compléments d'entrées existantes. Chaque texte est prêt à copier dans `cahier/4` ; les numéros définitifs sont ceux que le coordinateur leur donne. Les textes sont lus le 13/12/2026 (section 8) : le code général des impôts dans l'édition de codes.droit.org du 21/11/2026, ses annexes II et III dans celles du 09/12/2026 et du 24/11/2026, le code de commerce dans celle du 01/12/2026, le code de l'environnement dans celle du 26/11/2026, le code de la consommation dans celle du 13/12/2026 ; le BOFiP dans ses exports PDF du jour.

### Texte de D1

```markdown
## D1 · Casse, perte, vol, péremption et démarque inconnue : la fiche de casse et la TVA déduite à reverser

**Question.** Quand une marchandise suivie en stock disparaît (cassée, périmée, perdue, volée, manquante au comptage), que doit faire la fiche de stock, et quelle TVA déduite PILIQI fait-il reverser ?

**Décision de Claude.**
- Toute sortie à la main passe par une fiche de casse, ou par le manquant d'une fiche de comptage, numérotée à sa validation ; la marchandise sort au coût moyen du moment, qui ne change pas.
- La fiche de casse a un motif, choisi dans une liste fermée : « Destruction », « Perte », « Vol », « Don » (voir D2). La liste ne vaut que pour la casse : un transfert entre établissements (Q19.2) est une autre nature de fiche, sans motif de casse ni TVA à reverser.
- Une ligne de casse ne sort jamais plus d'unités que le grand livre n'en porte à la validation : « Il n'en reste que [n] en stock. » ; un stock faux se corrige d'abord par une fiche de comptage.
- « Destruction » demande sa raison : « Accident (incendie, dégât des eaux, transport) », « Périmé », « Abîmé ou invendable », « Impropre à la consommation », « Rappel du fabricant », « Remis à une filière de recyclage ». Une destruction accidentelle exige une pièce jointe (constat, déclaration de sinistre, photographies) ; les autres raisons sont justifiées par la fiche elle-même, qui se traduit en comptabilité.
- « Vol » demande la référence de la plainte pour vol ou abus de confiance, et son récépissé en pièce jointe, ou la case « Pas de plainte ».
- Une destruction, un vol avec plainte et un don à un bénéficiaire admis (D2) ne reversent aucune TVA. Une perte, un vol sans plainte, et un manquant de comptage qui n'est pas noté « démarque inconnue », reversent la TVA déduite des unités sorties.
- La case « Démarque inconnue » s'offre au manquant d'une fiche de comptage d'un établissement qui vend au détail ; elle n'exige aucune plainte ; l'écran montre la démarque inconnue des douze derniers mois en valeur, et avertit que la dispense ne vaut que dans les proportions habituelles de l'établissement.
- La TVA à reverser d'une ligne est le nombre d'unités × la TVA déduite moyenne de l'unité, arrondie au centime une fois, à la validation ; la TVA déduite moyenne se tient comme le coût moyen : une entrée d'achat ajoute la TVA déductible de sa ligne, une entrée d'inventaire d'ouverture celle de son « taux de TVA déduite à l'achat », un objet entré par le livre de police au régime de la marge rien ; une sortie la garde.
- Chaque ligne d'inventaire d'ouverture porte son « taux de TVA déduite à l'achat », proposé au taux du produit, 0 % pour une société en franchise en base ou en activité exonérée et pour un objet d'occasion sur la marge, modifiable dans le brouillon ; il ne se déduit jamais une seconde fois et ne sert qu'à ce reversement. Pour une activité reprise, c'est la TVA que le cédant a déduite, que le repreneur continue (CGI, art. 257 bis).
- Le reversement va en ligne 15 de la CA3 du mois de l'événement (la date de la casse ou du comptage, jamais à venir) ; si ce mois est déjà déclaré, en ligne 15 de la CA3 en cours, avec le texte à porter au cadre réservé à la correspondance : « Régularisation de [mois] : TVA déduite à reverser, fiche [numéro], [montant] €. »
- La comptabilité en tire l'écriture au journal `AC` de l'établissement : `607` au débit, `44574` au crédit ; la sortie du stock elle-même ne fait aucune écriture, la variation du stock de la clôture la constate.
- Une destruction d'un invendu non alimentaire neuf ou d'une denrée encore consommable avertit, sans refuser : « Un invendu neuf ne se détruit que s'il ne peut être ni donné, ni réemployé, ni recyclé (code de l'environnement, L. 541-15-5 et L. 541-15-8). Pensez au don. »

**Pourquoi**
- La disparition d'un bien empêche son usage pour une opération qui ouvre droit à déduction : la taxe déduite se reverse, quelle que soit l'origine de la disparition, sous réserve des dispenses.
- Les dispenses sont la destruction justifiée (accidentelle, prouvée ; volontaire, traduite en comptabilité), le vol ou le détournement justifiés par une plainte au procureur, et la démarque inconnue des détaillants dans les proportions habituelles, sans plainte.
- Le reversement porte sur la TVA initialement déduite des biens disparus, avant le 25 du mois qui suit l'événement, sur une ligne particulière de la déclaration de la période de l'événement.
- Les pertes et gaspillages sont exclus du coût des stocks : la sortie au coût moyen ne change pas le coût moyen de ce qui reste.
- Le bénéficiaire d'une transmission d'universalité continue la personne du cédant, notamment pour les régularisations de la taxe déduite.

**Ce que PILIQI fait**
1. La fiche de casse (N19.4) et la validation du comptage (N19.3) appliquent ces motifs ; la base refuse un motif ou une raison hors de la liste, un vol sans plainte ni case « Pas de plainte », une destruction accidentelle sans pièce, et la démarque inconnue sur une fiche de casse.
2. La TVA à reverser de chaque ligne et de la fiche se fige à la validation et ne se recalcule jamais ; une erreur se corrige par une nouvelle fiche.
3. `totaux_ajustements_stock_jour` compte, par jour et par motif, les quantités, la valeur HT et la TVA à reverser ; la CA3 et la page TVA les lisent.
4. Qui ne voit pas la valeur du stock ne voit ni le coût ni la TVA d'une fiche, seulement les quantités.
5. Règles : `achats-et-stock.md` (« Comptage, casse et don »), `declaration-de-tva.md` (ligne 15), `comptabilite.md` (écriture), `caisse-et-clotures.md` (conservation).

**Sources**
- CGI, ann. II, art. 207, III et VI : lu le 13/12/2026 (codes.droit.org, édition du 09/12/2026).
- BOI-TVA-DED-60-30-20200826, § 20, 30, 40, 50, 110, 120 et 140 : lu en entier le 13/12/2026.
- CGI, art. 257 bis : lu le 13/12/2026 (édition du 21/11/2026).
- PCG, art. 213-30 et 213-34 (recueil de l'ANC, version du 1er janvier 2025) : lus le 13/12/2026.
- Notice de la CA3 n° 50449#27, ligne 15 : relue le 13/12/2026 (la règle suit la notice de 2026, n° 50449#29, numéros relus au lot).
- Code de l'environnement, L. 541-15-5 et L. 541-15-8 : lus le 13/12/2026 (édition du 26/11/2026).
- Reprend et complète ST1 du `cahier/4` de la branche `claude/sauvegarde-modules-etapes` (BOFiP lu par elle le 09/12/2026).

**Questions au professionnel**
- La fiche de casse et sa pièce suffisent-elles à prouver une destruction volontaire, sans procès-verbal ni huissier ?
- La TVA déduite moyenne, tenue comme le coût moyen, est-elle une base acceptée du reversement ?
- Le compte `607` est-il le bon débit de la TVA reversée, plutôt qu'un compte de charges diverses ?
- À quelle proportion de son chiffre d'affaires un détaillant doit-il cesser de se dire en démarque inconnue ?
- Pour un établissement qui ne vend qu'à des professionnels, faut-il refuser la case « Démarque inconnue » ?

**État.** Décision prise le 13/12/2026 (étude de complétude de la partie 19). Règles à compléter. Maquette : N19.3, N19.4, E19.4. Réponse d'un professionnel : en attente.
```

### Texte de D2

```markdown
## D2 · Don d'invendus : sans TVA à reverser, sur attestation du bénéficiaire

**Question.** Comment une société qui donne ses invendus le note-t-elle dans PILIQI, et quand la TVA déduite reste-t-elle acquise ?

**Décision de Claude.**
- Le don est un motif de la fiche de casse : « Don ». Il demande le nom du bénéficiaire et son type : « Association ou fondation reconnue d'utilité publique », « Banque alimentaire (Fédération française des banques alimentaires) », « Autre bénéficiaire ».
- Pour les deux premiers types, aucune TVA ne se reverse ; la fiche attend l'attestation du bénéficiaire (pièce jointe), que l'« À faire » de l'établissement rappelle tant qu'elle manque : « Don n° [numéro] à [bénéficiaire] : joignez l'attestation du bénéficiaire. » ; une même attestation, annuelle, peut se joindre à plusieurs fiches.
- Pour « Autre bénéficiaire », la TVA déduite se reverse comme une perte (D1).
- Douze mois après la validation, un don sans attestation passe dans l'« À faire » de qui tient la comptabilité : « Don n° [numéro] sans attestation : la TVA de [montant] € est peut-être à reverser. » ; PILIQI ne reverse rien de lui-même, la fiche validée ne changeant plus.
- La fiche montre le coût des unités données au coût moyen, « Valeur au coût de revient, pour votre réduction d'impôt » ; PILIQI ne calcule aucune réduction d'impôt.
- Une denrée impropre à la consommation ne se donne pas : la raison « Impropre à la consommation » mène à « Destruction ».
- L'aide de la fiche dit qu'un commerce de détail alimentaire au-delà du seuil de surface de la loi propose une convention de don à une association habilitée.

**Pourquoi**
- Aucune régularisation de la taxe déduite n'est faite pour les invendus alimentaires et non alimentaires neufs donnés aux associations reconnues d'utilité publique d'intérêt général humanitaire, éducatif, social ou charitable ; l'administration l'admet aussi pour les banques alimentaires affiliées à la fédération.
- Le bénéficiaire délivre une attestation (nom, adresse et objet ; date et numéro du décret de reconnaissance ; nom et adresse du donateur ; inventaire détaillé de la date, de la nature et de la quantité), qui peut couvrir les dons d'une année civile, et que le donateur conserve.
- Le don en nature ouvrant droit à la réduction d'impôt se valorise au coût de revient du bien donné.
- La lutte contre le gaspillage met le don avant toute autre valorisation des invendus consommables ; les commerces alimentaires au-delà du seuil proposent une convention à une association habilitée.

**Ce que PILIQI fait**
1. La fiche de casse « Don » (N19.4) : bénéficiaire, type, lignes, coût au coût moyen, attestation.
2. L'« À faire » de l'établissement et celui de qui tient la comptabilité (E19.5).
3. `totaux_ajustements_stock_jour` compte les dons à part.
4. Règles : `achats-et-stock.md` (« Comptage, casse et don »), `tableau-de-bord.md` (« À faire »).

**Sources**
- CGI, art. 273 septies D et 238 bis, 1 : lus le 13/12/2026 (édition du 21/11/2026).
- CGI, ann. III, art. 84 B : lu le 13/12/2026 (édition du 24/11/2026).
- BOI-TVA-DED-60-30-20200826, § 70 : lu le 13/12/2026.
- Code de l'environnement, L. 541-15-4, L. 541-15-5, L. 541-15-6 : lus le 13/12/2026 (édition du 26/11/2026).

**Questions au professionnel**
- Une attestation reçue après la déclaration du mois du don suffit-elle, sans aucune régularisation provisoire ?
- Le don à une association habilitée qui n'est pas reconnue d'utilité publique (une épicerie solidaire) doit-il toujours reverser la TVA ?
- Le coût moyen du stock est-il le coût de revient qu'attend la réduction d'impôt ?

**État.** Décision prise le 13/12/2026 (étude de complétude de la partie 19). Règles à compléter. Maquette : N19.4, E19.5. Réponse d'un professionnel : en attente.
```

### Texte de D3

```markdown
## D3 · Comptage : inventaire complet et comptage tournant, rappel annuel, conservation

**Question.** Comment l'établissement compte-t-il son stock pour l'inventaire annuel et en cours d'année, et que garde PILIQI ?

**Décision de Claude.**
- Une fiche de comptage est « Inventaire complet » (tous les produits suivis en stock de l'établissement) ou « Comptage partiel » (une catégorie, une zone écrite ou des produits choisis).
- Chaque ligne garde la quantité comptée, son auteur et l'instant de sa dernière saisie ; la quantité du livre se lit à cet instant, et l'écart se fige à la validation. Un même produit compté à deux endroits s'additionne sur sa ligne, chaque ajout s'inscrivant au journal des événements avec son auteur.
- Plusieurs personnes autorisées comptent la même fiche en même temps ; deux saisies sur la même ligne ne s'écrasent pas : la seconde reçoit « Cette ligne vient d'être changée par [nom] : vérifiez la quantité. ».
- « Masquer les quantités du livre » est coché par défaut : qui compte ne voit pas la quantité du livre ; qui valide voit l'écart de chaque ligne.
- La lecture d'un code-barres ajoute une unité à sa ligne, ou crée la ligne d'un produit de l'établissement ; un code-barres inconnu le dit sans rien créer.
- La feuille de comptage s'imprime depuis le navigateur, sans appeler le serveur : produits, emplacement à remplir, sans la quantité du livre si elle est masquée.
- À la validation d'un inventaire complet, les produits non comptés se listent ; la validation exige de choisir pour eux « Compter à 0 » ou « Garder la quantité du livre », ce que la fiche garde.
- Un écart au-delà de 10 % de la quantité du livre, ou de 50 € au coût moyen, demande une note sur sa ligne ; la fiche demande toujours un motif.
- Un surplus entre au coût moyen du produit (ou, sans coût moyen, à 0 €, ce que l'écran dit), sans TVA.
- L'« À faire » de l'établissement dit, au propriétaire, aux responsables et aux comptes autorisés, onze mois après le dernier inventaire complet validé, ou onze mois après la première entrée en stock s'il n'y en a pas : « Dernier inventaire complet le JJ/MM/AAAA : la loi demande un inventaire au moins tous les douze mois. » ; douze mois passés, l'entrée devient urgente.
- L'état du stock à une date dit « Quantités du grand livre, sans comptage » sans fiche validée ; sinon « Dernier inventaire complet le JJ/MM/AAAA ; N produits comptés depuis. » ; il se regroupe à la demande par catégorie.
- Les fiches, leurs lignes, leurs pièces jointes et leurs événements se conservent dix ans, sans altération ; une fiche validée ne change plus.

**Pourquoi**
- Tout commerçant contrôle par inventaire, au moins une fois tous les douze mois, l'existence et la valeur des éléments de son patrimoine ; l'inventaire est le contrôle annuel, à la date de clôture, de l'existence et de la valeur des éléments d'actif et de passif.
- Les données d'inventaire se conservent dix ans et s'organisent pour justifier le contenu et l'évaluation de chaque poste du bilan.
- À l'inventaire, les stocks s'évaluent unité par unité ou catégorie par catégorie ; le prix et les perspectives de vente servent à juger des dépréciations.
- Un comptage fait pendant que l'établissement vend ne se compare qu'au livre du même instant.

**Ce que PILIQI fait**
1. Liste, fiche et validation du comptage (N19.1 à N19.3), feuille imprimable (N19.5).
2. `produits.dernier_comptage_le` et l'index des inventaires complets donnent le rappel et la phrase de l'état du stock sans relire les fiches.
3. La fiche de comptage d'un établissement qui n'a encore rien vendu ne remplace pas l'inventaire d'ouverture : le bouton « Nouveau comptage » ne s'y montre qu'après la première entrée en stock.
4. Règles : `achats-et-stock.md` (« Comptage, casse et don », « État du stock à une date »), `tableau-de-bord.md`, `caisse-et-clotures.md`.

**Sources**
- Code de commerce, L. 123-12, L. 123-22 et R. 123-177 : lus le 13/12/2026 (édition du 01/12/2026).
- PCG, art. 214-22 : lu le 13/12/2026 (recueil de l'ANC, version du 1er janvier 2025).
- CGI, art. 38, 3 : lu le 13/12/2026 (édition du 21/11/2026).

**Questions au professionnel**
- Les seuils de 10 % et de 50 € qui demandent une note sont-ils utiles, ou faut-il une note à chaque écart ?
- Un comptage tournant qui couvre tous les produits au fil de l'année vaut-il inventaire annuel, ou faut-il un inventaire complet à la date de clôture ?

**État.** Décision prise le 13/12/2026 (étude de complétude de la partie 19). Règles à compléter. Maquette : N19.1 à N19.3, N19.5, E19.5, E19.12, E19.13. Réponse d'un professionnel : en attente.
```

### Texte de D4

```markdown
## D4 · Import d'un fichier : format, contrôle, doublons, import partiel, grands fichiers

**Question.** Comment PILIQI reçoit-il un fichier de clients, de services, d'articles fabriqués, de fournisseurs ou d'inventaire d'ouverture, sans risque pour la société ni pour les autres ?

**Décision de Claude.**
- Le fichier est un CSV au modèle de PILIQI, téléchargé depuis la fenêtre : UTF-8 (une marque d'ordre des octets acceptée), séparateur point-virgule, une ligne d'en-tête aux noms du modèle ; 5 Mo et 20 000 lignes au plus ; son type se lit dans son contenu (texte, sans octet nul, UTF-8 valide), jamais dans son nom ni dans ce qu'annonce le navigateur ; il passe l'antivirus ; son empreinte SHA-256 se garde.
- Un fichier qui n'est pas au modèle est refusé avant tout aperçu, avec la colonne qui manque ; un fichier déjà appliqué dans le même établissement (ou la même société pour des fournisseurs), même empreinte et même nature, est refusé : « Ce fichier a déjà été importé le JJ/MM/AAAA. »
- Chaque ligne se contrôle comme la saisie à l'écran : prête, à vérifier (doublon possible, signalé comme à la saisie) ou refusée avec sa raison ; rien n'est créé avant « Importer ».
- Une cellule se lit comme du texte, jamais comme une formule ; une valeur qui commence par `=`, `+`, `-`, `@`, une tabulation ou un retour à la ligne se garde telle quelle et ressort à l'export précédée d'une apostrophe ; un montant se lit avec une virgule décimale, deux décimales au plus pour un prix, six pour un coût d'inventaire.
- « Importer » applique les lignes prêtes et les lignes à vérifier cochées ; les refusées restent écartées, et le rapport des refus (rang, raison, contenu de la ligne) se télécharge : l'import partiel est la règle, l'utilisateur corrigeant et réimportant les seules lignes refusées.
- Au-delà de 500 lignes, le contrôle et l'application passent par une tâche en file d'attente, par paquets de 500 lignes, chacun dans sa transaction ; une erreur arrête la tâche, qui reprend au premier paquet non écrit ; l'écran montre « Import en cours : N lignes sur M » et peut se fermer ; la fin s'annonce dans la cloche de l'auteur.
- Un import d'inventaire d'ouverture crée un brouillon d'inventaire d'ouverture, jamais un produit : ses lignes (référence, nom, code-barres, quantité, coût unitaire HT, taux de TVA, taux de TVA déduite à l'achat, catégorie, unité) deviennent des produits à sa validation, par qui la loi et la règle le permettent, jusqu'à la première vente.
- Les fournisseurs s'importent dans l'espace de la société, jamais dans un établissement.

**Pourquoi**
- Un fichier reçu se contrôle avant tout enregistrement ; un CSV est un texte, qui peut porter une formule exécutée par un tableur à la réouverture.
- Un produit suivi en stock ne naît que d'une facture d'achat, d'un inventaire d'ouverture ou du livre de police, ce qu'un import ne contourne pas.
- Un import de milliers de lignes ne doit ni bloquer l'écran ni laisser une moitié de fichier sans moyen de reprendre.

**Ce que PILIQI fait**
1. La fenêtre d'import (N4.7 de l'étude de la partie 4, complétée par N19.7) pour chaque nature, avec son modèle.
2. `imports_fichiers` (établissement) et `imports_fournisseurs` (société) gardent le fichier, son empreinte, ses comptes, son rapport et son état (contrôle, en cours, appliqué, abandonné).
3. Le dépôt, l'application et l'abandon portent chacun un jeton et s'inscrivent au journal d'audit, sans le contenu du fichier.
4. Règles : `catalogue.md` (« Import »), `achats-et-stock.md` (« Import d'un inventaire d'ouverture »), `emails-audit-fichiers.md` (« Fichiers reçus »).

**Sources**
- OWASP, « CSV Injection » : lu le 13/12/2026 (résumé de l'outil de lecture).
- RGPD, art. 5, 1 c) : lu le 13/12/2026 (EUR-Lex).

**Questions au professionnel**
- Faut-il accepter aussi un classeur Excel, ou le CSV suffit-il aux logiciels de caisse qu'on quitte ?
- 20 000 lignes suffisent-elles à l'inventaire d'ouverture d'un grand établissement ?

**État.** Décision prise le 13/12/2026 (étude de complétude de la partie 19). Règles à compléter. Maquette : N19.7, E19.4, E19.6. Réponse d'un professionnel : en attente.
```

### Texte de D5

```markdown
## D5 · Clients et fournisseurs importés : données personnelles

**Question.** Que doit la société qui importe un fichier de clients venu d'ailleurs (un autre logiciel, ou le cédant d'une activité reprise), et que fait PILIQI du fichier ?

**Décision de Claude.**
- L'import d'un fichier de clients demande d'où il vient : « De mon ancien logiciel » ou « D'une autre entreprise (reprise d'une activité) », et dans ce cas le nom de cette entreprise.
- Pour une autre entreprise, l'aperçu rappelle : « Ces clients ne vous ont pas donné leurs données : informez-les dans le mois que vous les détenez, en nommant [entreprise] comme source (RGPD, art. 14). N'importez que vos clients actifs, sans les données gardées par le cédant pour sa seule comptabilité. » ; la case « J'ai lu » est exigée pour importer.
- Chaque fiche créée garde son origine : « Importée le JJ/MM/AAAA (fichier [nom]) », visible sur la fiche, avec la source déclarée.
- Le fichier d'un import s'efface trente jours après son abandon ou son application ; restent son nom, son empreinte, ses comptes et le rapport des refus sans le contenu des lignes. Seul le fichier d'un import d'inventaire d'ouverture appliqué se garde dix ans avec l'inventaire, dont il est une pièce.
- PILIQI ne lit jamais les données du cédant, même s'il est client de PILIQI : le cédant exporte ses clients, le repreneur importe le fichier.

**Pourquoi**
- Quand les données ne viennent pas de la personne, le responsable lui donne, dans un délai raisonnable d'un mois au plus, les informations de l'article 14, dont la source des données.
- La CNIL rappelle que l'acquéreur d'un fichier de clients informe les personnes en nommant la source, et que les données gardées à des fins administratives ne se transmettent pas.
- Les données sont limitées à ce qui est nécessaire, et ne se gardent pas plus longtemps que nécessaire ; un fichier de clients n'est pas une pièce comptable.

**Ce que PILIQI fait**
1. N19.7 : le choix de la source et le rappel, pour les clients seulement.
2. `imports_fichiers.source_declaree` et `fichier_efface_le` ; l'effacement par une tâche planifiée, filtrée par établissement, inscrite au journal des événements.
3. Règles : `catalogue.md` (« Import »), `caisse-et-clotures.md` (effacements) ; page légale (PC19.3).

**Sources**
- RGPD, art. 5, 1 c) et e), art. 14, 2 f), 3 a) et 5 b) : lus le 13/12/2026 (EUR-Lex).
- CNIL, « Vente de fichiers clients : la CNIL rappelle les règles », 05/12/2022 : lu le 13/12/2026 (résumé de l'outil de lecture).

**Questions au professionnel**
- Trente jours suffisent-ils pour reprendre un import qui s'est mal passé ?
- Faut-il aussi rappeler l'article 14 pour un import depuis l'ancien logiciel de la même société, dont les clients la connaissent déjà ?

**État.** Décision prise le 13/12/2026 (étude de complétude de la partie 19). Règles à compléter. Maquette : N19.7. Réponse d'un professionnel : en attente.
```

### Texte de D6

```markdown
## D6 · Cession d'un établissement : le stock, la TVA, les documents remis, les rappels

**Question.** Que montre et que remet PILIQI au propriétaire qui cède un établissement, et que dit-il de la TVA et des obligations de la cession ?

**Décision de Claude.**
- La fenêtre « Céder l'établissement » montre, avant la confirmation, la valeur HT du stock qui sortira au coût moyen, le nombre de produits, les objets d'occasion et leur valeur au prix d'achat, les quantités négatives (qui sortent à 0 €), les objets en dépôt (qui ne sortent pas : « N objets en dépôt appartiennent à leurs déposants : rendez-les ou réglez-les. »), et les brouillons ouverts (fiches, inventaires, factures, achats), qui restent tels quels, en lecture seule.
- Elle garde le nom retapé et le mot de passe de la règle, et ses phrases : la TVA (« Le stock transmis avec le fonds à une entreprise redevable de la TVA ne porte pas de TVA : la transmission se déclare en ligne E2 de votre CA3. Un stock vendu seul, sans le fonds, se facture avec TVA avant de céder. »), la publication (« L'acquéreur publie la vente dans les quinze jours. »), les salariés (« Dans une entreprise sans comité social et économique, les salariés sont informés au plus tard un mois avant la vente. »).
- Quand l'établissement cédé est le dernier établissement ouvert de la société, elle ajoute : « Votre société n'aura plus d'établissement ouvert : sa déclaration de TVA se dépose dans les trente jours » et, pour un entrepreneur individuel, « l'administration fiscale s'avise dans les quarante-cinq jours de la publication, et le bénéfice se déclare dans les soixante jours ».
- Confirmée, la cession passe l'établissement « Cession en cours » : fermé à toute écriture, il sort son stock produit par produit, au coût moyen, par une tâche en file d'attente, dans une seule transaction ; à la fin, il est « Cédé ».
- Le propriétaire reçoit alors, dans la cloche et sur la carte de l'établissement, trois documents à télécharger : l'état du stock au jour de la cession (PDF et Excel), la valeur HT du stock sorti « à rapprocher du prix de cession », et le document des chiffres d'affaires mensuels HT de l'établissement entre la clôture du dernier exercice et le mois précédant la cession, à viser avec l'acquéreur.
- Rien d'autre ne suit : ni facture, ni écriture de cession, ni donnée remise au repreneur.

**Pourquoi**
- Le stock d'une universalité transmise entre redevables n'est pas une livraison : aucune TVA, et le bénéficiaire continue le cédant ; la simple vente d'un stock, hors transmission, reste une livraison taxable ; la transmission se déclare en ligne E2 de la CA3.
- Au jour de la cession, le vendeur et l'acquéreur visent un document des chiffres d'affaires mensuels entre la clôture du dernier exercice et le mois précédant la vente ; pendant trois ans, le vendeur met ses livres des trois derniers exercices à la disposition de l'acquéreur.
- L'acquéreur publie la vente dans la quinzaine ; les salariés d'une entreprise sans comité social et économique sont informés au plus tard un mois avant.
- En cas de cession ou de cessation d'activité, la déclaration de TVA se dépose dans les trente jours ; un entrepreneur individuel avise l'administration dans les quarante-cinq jours et déclare son bénéfice dans les soixante jours.

**Ce que PILIQI fait**
1. La fenêtre de cession complétée (E19.9), le bandeau « Cession en cours » puis « Cédé » (E19.10).
2. La valeur du stock se lit dans `totaux_stock_jour`, les produits à sortir dans l'index partiel de `produits`, les chiffres d'affaires mensuels dans `totaux_ventes_jour` : rien ne relit les documents.
3. Les trois documents ne se montrent qu'au propriétaire ; le cabinet lié et l'expert-comptable déclaré lisent l'état du stock et les chiffres par leur lecture du stock et des chiffres (`cabinets.md`, l. 20).
4. Les livres restent dans la société : ses archives et le téléchargement des documents par période servent la mise à disposition de L. 141-2.
5. Règles : `achats-et-stock.md` (« Cession d'un établissement »), `isolation-et-lectures.md` (IL19.1).

**Sources**
- CGI, art. 201 (1 et 3), 257 bis et 287 (4) : lus le 13/12/2026 (édition du 21/11/2026).
- BOI-TVA-CHAMP-10-10-50-10-20221025, § 1, 10, 20, 40, 50 et 60 : lu le 13/12/2026.
- Notice de la CA3 n° 50449#27, ligne E2 : relue le 13/12/2026.
- Code de commerce, L. 141-2, L. 141-12, L. 141-23 (rédaction de la loi n° 2026-403 du 26/05/2026) : lus le 13/12/2026 (édition du 01/12/2026) ; L. 141-1 n'est plus en vigueur.

**Questions au professionnel**
- Le document des chiffres d'affaires mensuels doit-il être HT ou TTC, et par établissement cédé ou pour toute la société ?
- La cession partielle d'une entreprise individuelle (un établissement sur plusieurs) appelle-t-elle les délais de l'article 201 ?
- Le cédant doit-il aussi déposer une déclaration de TVA dans les trente jours quand il garde d'autres établissements ?

**État.** Décision prise le 13/12/2026 (étude de complétude de la partie 19). Règles à compléter. Maquette : E19.9, E19.10. Réponse d'un professionnel : en attente.
```

### Compléments d'entrées existantes de `cahier/4`

Complément de cahier/4 · R51 (à ajouter à l'entrée existante)

- **Ce que PILIQI fait, point 4, à remplacer par :** « L'état dit « Quantités du grand livre, sans comptage » tant que l'établissement n'a pas de fiche de comptage validée à cette date ; sinon, « Dernier inventaire complet le JJ/MM/AAAA ; N produits comptés depuis. » (D3 de l'étude de la partie 19). Il se regroupe à la demande par catégorie (PCG, art. 214-22). »
- **Ce sur quoi repose la décision, à compléter par :** « PCG, art. 214-22, et Code de commerce, R. 123-177 : lus le 13/12/2026. »
- **État, à compléter par :** « Complétée le 13/12/2026 (étude de complétude de la partie 19). »

Complément de cahier/4 · R50 (à ajouter à l'entrée existante)

- **Ce que PILIQI fait, nouveau point :** « Une sortie de casse, de perte, de vol, de don ou de manquant de comptage se fait au coût moyen du moment, qui ne change pas ; un surplus de comptage entre au coût moyen (PCG, art. 213-30 : « Les pertes et gaspillages sont exclus des coûts ») (D1 de l'étude de la partie 19). »
- **Ce sur quoi repose la décision, à compléter par :** « PCG, art. 213-30 et 213-34 (recueil de l'ANC, version du 1er janvier 2025) : lus le 13/12/2026. »

Complément de cahier/4 · R172 (à ajouter à l'entrée existante)

- **Ce que PILIQI fait, nouveau point :** « Les fiches de casse et de comptage ne font aucune écriture de stock : la variation de la clôture les constate. Seule leur TVA à reverser fait une écriture, au journal `AC` de l'établissement, `607` au débit, `44574` au crédit (D1 de l'étude de la partie 19). »

Complément de cahier/4 · R46 (à ajouter à l'entrée existante)

- **Ce que PILIQI fait, nouveau point :** « Un client importé garde son origine et la source déclarée ; l'import d'un fichier venu d'une autre entreprise rappelle l'information des personnes dans le mois (RGPD, art. 14) ; le fichier s'efface trente jours après son application (D5 de l'étude de la partie 19). »

Complément de cahier/4 · S26 (à ajouter à l'entrée existante)

- **Ce que PILIQI fait, nouveau point :** « Le fichier d'un import est un fichier reçu : contrôlé, empreinte gardée ; celui d'un inventaire d'ouverture appliqué se garde dix ans avec l'inventaire ; tout autre s'efface trente jours après (D4 et D5 de l'étude de la partie 19). »

Complément de cahier/4 · R243 (à ajouter à l'entrée existante)

- **Ce que PILIQI fait, nouveau point :** « Le vol de matières premières ou de biens de frais généraux, dont la TVA déduite se reverse aussi (BOI-TVA-DED-60-30, § 20), n'a pas de fiche dans PILIQI : qui tient la comptabilité le régularise par une écriture saisie et le porte lui-même en ligne 15 de la CA3, PILIQI ne le calculant pas (M19.21 de l'étude de la partie 19). »

### Lignes du tableau récapitulatif

| Repère | Sujet | Décision | Règles | État |
|---|---|---|---|---|
| D1 | Casse, perte, vol, péremption, démarque inconnue | Fiche à motif fermé ; TVA déduite reversée sauf destruction justifiée, vol avec plainte, démarque inconnue ; ligne 15 ; `607` / `44574` | `achats-et-stock.md`, `declaration-de-tva.md`, `comptabilite.md` | Décision prise le 13/12/2026 (partie 19) ; réponse en attente |
| D2 | Don d'invendus | Motif « Don » ; sans reversement pour une association reconnue d'utilité publique ou une banque alimentaire, sur attestation ; coût au coût moyen | `achats-et-stock.md`, `tableau-de-bord.md` | Idem |
| D3 | Comptage et inventaire | Inventaire complet ou partiel ; instant par ligne ; aveugle ; rappel à 11 mois ; état du stock daté ; conservation dix ans | `achats-et-stock.md`, `tableau-de-bord.md`, `caisse-et-clotures.md` | Idem |
| D4 | Import d'un fichier | CSV au modèle, 5 Mo, 20 000 lignes ; contrôle ; partiel ; file d'attente ; inventaire en brouillon | `catalogue.md`, `achats-et-stock.md`, `emails-audit-fichiers.md` | Idem |
| D5 | Données personnelles des fiches importées | Source déclarée ; rappel de l'article 14 ; fichier effacé à 30 jours | `catalogue.md`, `caisse-et-clotures.md` | Idem |
| D6 | Cession d'un établissement | Valeur, documents remis (état du stock, valeur, chiffres d'affaires mensuels), phrases de TVA et d'obligations ; « Cession en cours » | `achats-et-stock.md`, `isolation-et-lectures.md` | Idem |

## 5. Questions à l'éditeur

Chaque question porte une option a, recommandée, que le code applique si l'éditeur ne répond pas. Aucune option a ne contredit une décision écrite de l'éditeur ; une option qui en contredirait une le dit, et la question resterait alors ouverte si elle était choisie.

### Q19.1 · Vente au poids et prix à l'unité de mesure : que fait PILIQI ?

**Le contexte.**
- Les quantités sont entières (`ecrans.md`, l. 32) ; le vrac se vend en conditionnements, un produit par conditionnement, et PILIQI n'imprime pas d'étiquettes de prix « jusqu'à la partie 19 » (`societe-et-etablissements.md`, l. 135, décision de Claude, option recommandée).
- La fiche porte déjà, facultatives, la quantité nette et l'unité de mesure, « qui ne servent qu'au prix à l'unité de mesure de ses futures étiquettes » (`catalogue.md`, l. 51).
- Le vendeur informe le consommateur du prix, et pour certains préemballés du prix au kilogramme ou au litre, par étiquetage ou affichage (C. consom., L. 112-1 ; arrêté du 16/11/1999, lu en résumé).
- Le plan ne retient que des unités entières (codes EN 16931 C62, H87, PR, SET, DZN, XBX, XPK, XBO, XRO, XSA), « aucune unité de poids, de volume, de longueur ou de surface ».

**Les options.**
- **a. Recommandée : des étiquettes de prix, sans vente au poids.** Depuis « Produits », « Imprimer des étiquettes » imprime, dans le navigateur et sans appeler le serveur, pour les produits cochés : nom, prix TTC, et, quand la fiche a une quantité nette, le prix à l'unité de mesure (« 12,40 € le kg »), calculé à l'affichage du prix TTC ÷ la quantité nette ramenée au kilogramme, au litre ou au mètre, arrondi au centime ; les quantités restent entières, un produit par conditionnement ; les unités de vente restent la liste fermée du plan.
  - Conséquences : une fenêtre et une page d'impression (N19.8) ; une ligne de `catalogue.md` ; la limite de `societe-et-etablissements.md`, l. 135, se réécrit (LR19.15) ; aucune balance, aucun ticket de pesée.
- **b. Rien : ni étiquettes, ni vente au poids.**
  - Conséquences : la limite de l. 135 reste, sans « jusqu'à la partie 19 » ; la quantité nette de la fiche ne sert à rien ; l'épicier imprime ses étiquettes ailleurs.
- **c. La vente au poids, au volume et à la longueur.** Quantités décimales lues sur une balance, unités KGM, LTR, MTR, ticket de pesée.
  - Conséquences : contraire aux quantités entières de `ecrans.md`, l. 32 et à Q5.1 a ; tout le calcul ligne par ligne (`prix-et-tva.md`) et le stock en entiers se reprennent ; balance soumise à la métrologie légale. Si elle était choisie, la question resterait ouverte jusqu'à ce que l'éditeur change `ecrans.md`.

### Q19.2 · Marchandises déplacées d'un établissement à un autre de la société ?

**Le contexte.**
- Rien ne se copie ni ne se mélange entre établissements (`isolation-et-lectures.md`, l. 21 ; Q4.4 a) ; un produit suivi en stock ne naît que d'une facture d'achat, d'un inventaire d'ouverture ou du livre de police (`CLAUDE.md`).
- Le plan met « le passage d'un produit d'un établissement à un autre » à l'étude, « dans les limites de l'isolation (aucun document ne vise deux établissements) ».
- Entre deux établissements de la même société, il n'y a pas de vente ; entre deux territoires (métropole et un département d'outre-mer), il y a une expédition qui suit ses propres règles.

**Les options.**
- **a. Recommandée : deux documents séparés, un dans chaque établissement, sans lien en base.** Dans l'établissement qui envoie, une fiche de stock de nature « Transfert », en sortie (« Vers un autre établissement de la société », sans en nommer aucun), au coût moyen, sans TVA à reverser, imprimable en bon de transfert qui porte, par produit, le coût moyen et la TVA déduite moyenne de l'unité ; dans celui qui reçoit, l'entrée se fait par son inventaire d'ouverture avant sa première vente, ou ensuite par une fiche « Transfert » en entrée, « Reçu d'un autre établissement de la société », sur un produit qui y existe déjà, au coût et à la TVA déduite de l'unité recopiés du bon ; un produit nouveau pour lui n'y entre que par une facture d'achat ou l'inventaire d'ouverture. Un envoi vers un autre territoire (métropole et outre-mer) est une expédition, pas un transfert : PILIQI ne pouvant le vérifier sans lire l'autre établissement, qui envoie confirme « L'établissement qui reçoit est dans le même territoire que celui-ci », sans quoi la fiche ne se valide pas.
  - Conséquences : une troisième nature de fiche, « Transfert », en sortie et en entrée (N19.4, N19.9), hors de la liste fermée des motifs de casse ; deux types de mouvement ; aucune lecture hors de l'établissement ; le coût et la TVA déduite saisis à l'arrivée ne sont contrôlés que par le bon imprimé, et le territoire que par la confirmation de qui envoie.
- **b. Pas de transfert dans PILIQI.**
  - Conséquences : l'établissement qui envoie sort les marchandises par une fiche de casse « Perte » (et reverse une TVA qui n'est pas due) ou garde un stock faux ; une limite à écrire.
- **c. Un transfert lié, fait depuis l'espace de la société, qui crée le produit à l'arrivée.**
  - Conséquences : une quatrième naissance d'un produit suivi, contraire à la règle des trois naissances, et un document qui lit deux établissements : si elle était choisie, la question resterait ouverte jusqu'à ce que l'éditeur change ces règles.

### Q19.3 · Un objet d'occasion volé, perdu ou détruit : comment sort-il du stock ?

**Le contexte.**
- Un produit d'occasion a un stock de 0 ou 1, ne bouge que par le livre de police, ses ventes, ses avoirs et ses pièces de correction (`livre-de-police-et-occasion.md`, l. 72 à 76 ; `achats-et-stock.md`, l. 55) ; le plan refuse qu'une fiche de stock le vise.
- Volé ou détruit, il resterait en stock, dans la valeur du stock et sur la liste des produits à vendre.

**Les options.**
- **a. Recommandée : la fiche de casse accepte un objet d'occasion, et sa ligne du livre reçoit une mention datée.** Motif « Vol » (avec la plainte), « Perte » ou « Destruction » ; l'objet passe à 0 et quitte les produits à vendre ; une mention datée s'ajoute à sa ligne du livre de police (« Volé le JJ/MM/AAAA, fiche n° [numéro], plainte [référence] ») ; acheté à un particulier ou sur la marge, il n'a aucune TVA déduite à reverser ; acheté avec TVA déduite (régime général), D1 s'applique.
  - Conséquences : une ligne de `livre-de-police-et-occasion.md` (LR19.16) ; le déclencheur du plan se change ; un test par motif.
- **b. Une pièce du livre de police, hors des fiches de stock.**
  - Conséquences : un document de plus, une série de plus ; la fiche de casse ne voit pas tout ce qui sort.
- **c. Rien : l'objet reste en stock.**
  - Conséquences : un stock et une valeur faux, contraires à l'inventaire (C. com., L. 123-12).

### Q19.4 · Dates limites et numéros de lot ?

**Le contexte.**
- Un produit suivi a une quantité et un coût moyen, sans lot ni date limite ; le plan met « DLC et numéro de lot » à l'étude.
- Un détaillant alimentaire jette ce qui est périmé (D1, raison « Périmé ») et donne ce qui est encore consommable (D2).

**Les options.**
- **a. Recommandée : aucun suivi par lot ni par date à l'étape 7.** La péremption se note par la fiche de casse ; la limite s'écrit dans `achats-et-stock.md`.
  - Conséquences : rien à coder de plus ; un rappel de produit se traite hors de PILIQI, la fiche de casse « Rappel du fabricant » notant la sortie.
- **b. Une date limite par entrée en stock, avec une alerte avant la date.**
  - Conséquences : chaque achat et chaque inventaire porte une date par ligne ; le stock reste unique par produit, la date ne disant que la plus proche ; une liste « À surveiller ».
- **c. Des lots, avec leur quantité, leur date et leur traçabilité.**
  - Conséquences : un stock par lot, un choix du lot à chaque vente, un coût par lot : un autre modèle de stock que le coût moyen pondéré de la règle.

### Q19.5 · Le prix de cession se note-t-il pour la ligne E2 de la CA3 ?

**Le contexte.**
- La transmission d'un fonds avec son stock, dispensée de TVA, se déclare en ligne E2 de la CA3 [S9] ; PILIQI ne connaît pas le prix de cession.
- La règle de l'éditeur dit : « cette valeur hors taxe est remise au propriétaire pour la rapprocher du prix de cession ; rien d'autre ne suit » (`societe-et-etablissements.md`, l. 103).
- La CA3 ne remplit que les lignes que PILIQI peut justifier par ses pièces (`declaration-de-tva.md`, l. 62).

**Les options.**
- **a. Recommandée : une phrase seulement.** La fenêtre de cession et la page TVA du mois disent que la transmission se déclare en ligne E2, que qui déclare la TVA la remplit lui-même ; PILIQI ne demande ni ne garde le prix.
  - Conséquences : rien ne suit la cession, comme le veut la règle ; la ligne E2 reste à la main.
- **b. Un champ « Prix de cession HT (pour la ligne E2) » dans la fenêtre de cession, repris dans la CA3 du mois.**
  - Conséquences : une donnée et une écriture de plus après la cession, contraires à « rien d'autre ne suit » : si elle était choisie, la question resterait ouverte jusqu'à ce que l'éditeur change sa règle.
- **c. Rien, même pas la phrase.**
  - Conséquences : la ligne E2 s'oublie.

### Q19.6 · Les articles fabriqués s'importent-ils aussi ?

**Le contexte.**
- `catalogue.md`, l. 74, fait importer les clients et les services par établissement et les fournisseurs dans la société, jamais un produit suivi en stock ; elle ne dit rien des articles fabriqués ou préparés par l'entreprise, qui n'ont pas de stock (`achats-et-stock.md`, l. 21).
- Une boulangerie ou un restaurant qui arrive a des dizaines d'articles et leurs taux (sur place, à emporter, `catalogue.md`, l. 42).

**Les options.**
- **a. Recommandée : oui, comme les services.** Même fenêtre, un modèle propre (référence, nom, prix TTC, taux, et dans un établissement « Restauration » les deux taux, catégorie), par qui a « Articles fabriqués : créer et modifier » ; un menu à prix unique ne s'importe pas (ses composants se choisissent à l'écran).
  - Conséquences : une nature d'import ; une ligne de `catalogue.md` (LR19.7).
- **b. Non : les articles fabriqués se saisissent un à un.**
  - Conséquences : rien à faire ; l'arrivée d'un restaurant reste lente.
- **c. Oui, menus compris.**
  - Conséquences : un modèle à plusieurs niveaux, que le CSV porte mal.

## 6. Écrans

### Ce qui vaut pour tous les écrans de la partie (dit ici une seule fois)

- Les écrans existants (E) sont de la maquette unique ou déjà complétés par une partie précédente : ils se gardent tels quels, à leur style, et ne reçoivent que ce qu'une règle exige, sans rien retirer ni changer d'autre. Pour chacun, l'image « Tel qu'il est » est donnée dans `modeles/ecrans/`, et, quand une partie précédente l'a déjà complété, l'image de cette partie dans `en-cours/`, sur laquelle les ajouts se posent.
- Les écrans nouveaux (N) se dessinent au style de `ecrans.md` (en-tête de page, sections à titre, tableaux de la maquette, fenêtres `fiModal`), en clair et en sombre, à 1280 et 390 px. « Image à faire accepter. »
- Accès : compter, casser, donner, transférer, gérer les catégories et les unités, importer : dans l'établissement actif, pour le propriétaire, un responsable de l'établissement et un compte qui a l'autorisation du geste (M19.55) ; jamais un compte d'un cabinet ni un expert-comptable déclaré, à qui aucun de ces boutons ne se montre ; la valeur, le coût et la TVA ne se montrent qu'avec « Produits : voir la valeur totale du stock ».
- Chaque geste qui écrit porte un jeton (LR19.14) et s'inscrit au journal d'audit ; chaque filtre, onglet, tri, impression et masquage ne change que l'affichage et n'appelle pas le serveur ; chaque geste a son test en navigateur.
- Une ligne se désigne par son uuid ; aucun refus ne laisse deviner un autre établissement ou une autre société (« Produit introuvable dans cet établissement. »).
- Un établissement fermé, « Cession en cours » ou « Cédé » montre ces écrans en lecture seule, sans bouton qui écrit.

### Écrans existants complétés

**E19.1 · « Produits » d'un établissement (015, 037, 054)**

- Image « Tel qu'il est » : `modeles/ecrans/etablissement/015-produits-etablissement-mtr.webp` (et 037, 054 pour Vincennes et Lyon) ; complétée par la partie 5 : `en-cours/images-module-05/E5.1-liste-produits-clair-1280.webp`, `E5.1-liste-produits-menu-ouvert-clair-1280.webp`.
- Tel qu'il est : tuiles « Produits », « À réapprovisionner », « En rupture », « Prix à fixer », « Valeur du stock » ; filtres ; colonnes ; menu « ⋯ » de la partie 5 (état du stock à une date, article fabriqué).
- Ajout :
  - au menu « ⋯ » de la page : « Nouveau comptage », « Nouvelle fiche de casse », « Comptages et casses » (N19.1), « Catégories et unités » (N19.6), « Imprimer des étiquettes » (N19.8, selon Q19.1 a), « Importer un inventaire d'ouverture » tant que l'établissement n'a rien vendu (N19.7) ;
  - un filtre « Catégorie » et la catégorie sous le nom de chaque produit, en gris ;
  - sous la tuile « Valeur du stock », pour qui la voit : « Dernier inventaire complet le JJ/MM/AAAA », ou « Aucun inventaire complet », lue sur l'index des fiches (D3).
- Changé ce qu'une règle exige : rien.
- Retiré : rien.
- Vitesse : la ligne d'inventaire lit un index ; le filtre de catégorie se fait sur la page déjà lue.

**E19.2 · Fiche d'un produit, onglet « Mouvements »**

- Image « Tel qu'il est » : aucune image dans `modeles/ecrans/` (fiche lue dans le code, `pgProduit` de `app-etab2.js`) ; complétée par la partie 5 : `en-cours/images-module-05/E5.2-fiche-produit-mouvements-clair-1280.webp`.
- Tel qu'il est : mouvements avec auteur, quantité, quantité après, coût unitaire, valeur après.
- Ajout : les libellés des mouvements nouveaux, chacun menant à son document : « Comptage n° [numéro] (écart) », « Casse n° [numéro] · [motif] », « Don n° [numéro] », « Transfert n° [numéro] » (selon Q19.2 a), « Cession » ; dans l'en-tête, « Compté le JJ/MM/AAAA », ou « Jamais compté ».
- Changé ce qu'une règle exige : rien. Retiré : rien.

**E19.3 · « Nouveau produit » et modification d'un produit (070)**

- Image « Tel qu'il est » : `modeles/ecrans/etablissement/070-nouveau-produit-etablissement-mtr.webp` ; complétée par la partie 5 : `en-cours/images-module-05/E5.3-modification-produit-clair-1280.webp`, `E5.3-modification-produit-denree-clair-1280.webp`.
- Tel qu'il est : sections « Produit » (référence, code-barres, nom, taille, couleur), « Prix », « Stock » (suivre le stock, seuil d'alerte, fournisseur, stock actuel et sa phrase).
- Ajout : dans « Produit », « Catégorie » et « Unité de vente » (listes des catégories et unités non archivées de l'établissement, « unité » par défaut), « Quantité nette » et « Unité de mesure » (kg, L, m) de `catalogue.md`, l. 51 ; quand l'unité change sur un produit déjà vendu, la phrase grise « Les documents déjà émis gardent leur unité. ».
- Changé ce qu'une règle exige : la phrase du stock actuel, « Il ne se modifie pas ici : il bouge par les factures d'achat, l'inventaire d'ouverture, les ventes et les avoirs. », devient « Il ne se modifie pas ici : il bouge par ses documents (achats, inventaire d'ouverture, ventes, avoirs, fiches de comptage et de casse). » (`achats-et-stock.md`, l. 55 et 64 ; F19.2).
- Retiré : rien.

**E19.4 · « Inventaire d'ouverture » (020, 059)**

- Image « Tel qu'il est » : `modeles/ecrans/etablissement/020-inventaire-d-ouverture-etablissement-mtr.webp` (et 059) ; complétée par la partie 5 : `en-cours/images-module-05/E5.8-liste-inventaires-clair-1280.webp`, `N5.2-inventaire-saisie-clair-1280.webp`.
- Tel qu'il est : liste des inventaires (numéro, état, produits, valeur, auteur, date), saisie N5.2 (date du comptage, note, quantité, coût unitaire HT, prix de vente proposé, valeur).
- Ajout :
  - dans la liste, « Importer un fichier » à côté de « Nouvel inventaire d'ouverture », jusqu'à la première vente (D4) ;
  - dans la saisie, la colonne « TVA déduite à l'achat » (taux, proposé, modifiable dans le brouillon, D1) et, pour une ligne nouvelle, « Catégorie » et « Unité » ;
  - l'onglet « Comptage » de `PARTIES-ET-ECRANS.md` (D1) : après la première vente, la page « Inventaire d'ouverture » garde ses inventaires et ouvre l'onglet « Comptages et casses » (N19.1), la phrase de N5.2 après la première vente ajoutant « Vos écarts se corrigent désormais par une fiche de comptage. ».
- Changé ce qu'une règle exige : rien. Retiré : rien.

**E19.5 · Tableau de bord d'un établissement, « À faire » (001, 028, 040)**

- Image « Tel qu'il est » : `modeles/ecrans/etablissement/001-tableau-de-bord-etablissement-mtr.webp` (et 028, 040) ; complétée par la partie 5 : `en-cours/images-module-05/E5.11-tableau-de-bord-stock-a-surveiller-clair-1280.webp`.
- Tel qu'il est : « Aujourd'hui », « Chiffre d'affaires », « Stock à surveiller », « À faire » (urgent, en attente, pour information), « Factures à encaisser ».
- Ajout dans « À faire », pour le propriétaire, les responsables et qui a `produit.ajuster_stock` :
  - « En attente · Stock » : « 1 fiche de comptage en brouillon », « 1 fiche de casse en brouillon » ;
  - « En attente · Stock » onze mois après le dernier inventaire complet, « Urgent » à douze : « Dernier inventaire complet le JJ/MM/AAAA : la loi demande un inventaire au moins tous les douze mois. » ;
  - « En attente · Stock » : « Don n° [numéro] à [bénéficiaire] : joignez l'attestation du bénéficiaire. ».
- Changé ce qu'une règle exige : rien. Retiré : rien.
- Vitesse : index partiels de 3.5 ; aucune fiche relue.

**E19.6 · « Télécharger les documents » (établissement 014, 053 ; société 108)**

- Image « Tel qu'il est » : `modeles/ecrans/etablissement/014-telecharger-les-documents-etablissement-mtr.webp` (et 053), `modeles/ecrans/societe/108-telecharger-les-documents.webp` ; complétée par la partie 5 : `en-cours/images-module-05/E5.12-telecharger-etat-du-stock-clair-1280.webp`.
- Ajout : dans un établissement qui a coché « Revente d'articles », la case « Fiches de comptage et de casse » dans le ZIP de la période (PDF de chaque fiche validée et ses pièces jointes), pour qui voit la valeur du stock ; dans 108, la même case par établissement de la portée.
- Changé ce qu'une règle exige : rien. Retiré : rien.

**E19.7 · « Services » d'un établissement (016, 038)**

- Image « Tel qu'il est » : `modeles/ecrans/etablissement/016-services-etablissement-mtr.webp` (et 038) ; complétée par la partie 4 : `en-cours/images-module-04/E4.5-services-exporter-importer-et-categories-clair-1280.webp`.
- Ajout : le filtre « Catégorie » (catégories de l'établissement, M19.33) et la catégorie sous le nom ; la puce de E4.5 reste celle du lieu de taxation, que la catégorie ne remplace pas.
- Changé ce qu'une règle exige : rien. Retiré : rien.

**E19.8 · « Stock et occasions » de la société (109)**

- Image « Tel qu'il est » : `modeles/ecrans/societe/109-stock-et-occasions.webp` ; complétée par la partie 5 : `en-cours/images-module-05/E5.14-stock-et-occasions-valeur-du-stock-clair-1280.webp`.
- Ajout : dans le tableau de la valeur du stock par établissement, la colonne « Dernier inventaire complet » (date, ou « Aucun »), pour chaque établissement de la portée où la personne voit la valeur du stock.
- Changé ce qu'une règle exige : rien. Retiré : rien.
- Vitesse : une ligne par établissement, lue sur l'index des fiches.

**E19.9 · Fenêtre « Céder l'établissement » (espace de la société)**

- Image « Tel qu'il est » : la page « Établissements » est `modeles/ecrans/societe/105-etablissements.webp`, en état (a), remplacée par l'image acceptée `en-cours/images-module-1/A-etablissements-clair-1280.png` ; son menu « Céder l'établissement » est dans `A-modification-clair-1280.png` ; la fenêtre est dans `en-cours/images-module-09/E9.12-etablissements-ceder-adresse-retiree-clair-1280.webp` et dans le code (`A.m1ceder`, `app-m1.js`).
- Tel qu'il est (E9.12) : « Céder l'établissement / [nom] », « Son adresse de réception sera retirée de l'annuaire. », « [nom] est fermé pour cession : ses ventes, ses factures reçues et ses documents restent lisibles dans la société, et plus rien ne lui est adressé par la plateforme. », « Annuler » / « Céder l'établissement ».
- Ajout (D6) :
  - un bloc « Le stock qui sortira », pour un établissement qui a coché « Revente d'articles » : valeur HT au coût moyen, nombre de produits, objets d'occasion et leur valeur au prix d'achat, quantités négatives (« sortent à 0 € »), objets en dépôt (« ne sortent pas : rendez-les ou réglez-les »), brouillons ouverts (« restent tels quels, en lecture seule ») ;
  - un bloc « À savoir » : les phrases de la TVA (ligne E2, stock vendu seul), de la publication et des salariés, et, pour le dernier établissement ouvert, des délais de cessation (D6, Q19.5 a) ;
  - après la confirmation, la fenêtre « Documents de la cession » (N19.10).
- Changé ce qu'une règle exige : les champs « Retapez le nom de l'établissement : [nom] » et « Votre mot de passe », que E9.12 n'a pas et que la règle exige (`societe-et-etablissements.md`, l. 25 ; F19.1), reviennent tels qu'ils sont dans `app-m1.js`.
- Retiré : rien.
- Vitesse : valeur lue dans `totaux_stock_jour` ; nombres lus sur les index partiels ; aucun produit relu.

**E19.10 · Bandeau et carte d'un établissement « Cession en cours » et « Cédé »**

- Image « Tel qu'il est » : `en-cours/images-module-1/A-etablissements-clair-1280.png` (carte) ; le bandeau est dans le code (`app-etab.js`, l. 311 : « Cet établissement est cédé : il est en lecture seule. ») sans image.
- Ajout : l'état « Cession en cours » (puce grise sur la carte, bandeau « La cession de cet établissement est en cours : son stock sort au coût moyen. Rien ne peut plus y être enregistré. ») ; sur la carte d'un établissement cédé, pour le propriétaire, « Documents de la cession » (N19.10).
- Changé ce qu'une règle exige : rien. Retiré : rien.

**E19.11 · Fenêtre d'import (N4.7 de l'étude de la partie 4)**

- Image « Tel qu'il est » : aucune image dans `modeles/ecrans/` (écran nouveau de la partie 4) ; `en-cours/images-module-04/N4.7-importer-des-clients-fichier-clair-1280.webp`, `N4.7-importer-des-clients-apercu-clair-1280.webp`, `N4.7-importer-des-clients-resultat-clair-1280.webp`, `N4.7-importer-des-services-apercu-clair-1280.webp`, `N4.7-importer-des-fournisseurs-apercu-clair-1280.webp`.
- Ajout : pour les clients, l'étape « Source » et le rappel de D5 ; pour un fichier de plus de 500 lignes, l'état « Import en cours : N lignes sur M », « Vous pouvez fermer cette fenêtre » ; l'état « Repris après une erreur » ; le refus « Ce fichier a déjà été importé le JJ/MM/AAAA. » ; au résultat, « Télécharger les lignes refusées » ; la nature « Articles fabriqués » (Q19.6 a).
- Changé ce qu'une règle exige : « CSV, 1 000 lignes au plus » devient « CSV, 5 Mo et 20 000 lignes au plus » (D4) ; ce n'est pas un écran de la maquette unique, et la règle de vitesse demande l'import de milliers de lignes.
- Retiré : rien.

**E19.12 · Fenêtre « État du stock à une date » (N5.8 de l'étude de la partie 5)**

- Image « Tel qu'il est » : aucune dans `modeles/ecrans/` ; `en-cours/images-module-05/N5.8-etat-du-stock-clair-1280.webp`, `N5.8-etat-du-stock-societe-clair-1280.webp`.
- Ajout : la case « Regrouper par catégorie » (affichage et fichier) ; la phrase « Dernier inventaire complet le JJ/MM/AAAA ; N produits comptés depuis. » après une fiche validée (D3).
- Changé ce qu'une règle exige : rien ; « Quantités du grand livre, sans comptage. » reste tant qu'aucune fiche n'est validée. Retiré : rien.

**E19.13 · « État du stock à une date » du cabinet lié et de l'expert-comptable déclaré (N14.2 de l'étude de la partie 14)**

- Image « Tel qu'il est » : aucune dans `modeles/ecrans/` ; `en-cours/images-module-14/N14.2-etat-du-stock-cabinet-clair-1280.webp`, `N14.2-etat-du-stock-expert-comptable-clair-1280.webp`.
- Ajout : la même phrase et le même regroupement que E19.12 ; le lien « Voir les fiches de comptage et de casse de l'exercice » (liste en lecture seule, IL19.2), sans aucun bouton qui écrit.
- Changé ce qu'une règle exige : rien. Retiré : rien.

### Écrans nouveaux

**N19.1 · « Comptages et casses » d'un établissement (liste)**

- Pourquoi un écran nouveau : le plan (« liste et fiche de comptage ») ; aucune liste des fiches n'existe.
- Accès : menu « ⋯ » de « Produits » et onglet de « Inventaire d'ouverture » (E19.1, E19.4) ; pour qui compte, casse ou voit la valeur du stock ; en lecture seule pour le cabinet lié et l'expert-comptable déclaré depuis N14.2 (E19.13), fiches validées seulement.
- Contenu : tuiles « Brouillons », « Pertes du mois » (valeur HT, par motif au survol), « TVA à reverser du mois », « Dernier inventaire complet » ; filtres nature (comptage, casse), motif, état, période, catégorie ; colonnes numéro (ou « Brouillon »), nature et motif, date, produits, écart ou quantité, valeur HT, TVA à reverser, auteur, état ; une section « Produits non comptés depuis plus de 12 mois » (nombre, lien vers le filtre de « Produits »).
- Boutons : « Nouveau comptage », « Nouvelle fiche de casse » ; « Voir ».
- États : aucune fiche (« Aucune fiche de stock. Comptez votre stock au moins une fois tous les douze mois. ») ; établissement qui n'a encore rien reçu en stock (« Vos produits entrent d'abord par l'inventaire d'ouverture ou vos factures d'achat. », sans bouton) ; sans « Produits : voir la valeur totale du stock » (colonnes de valeur et tuiles de valeur absentes) ; lecture seule.
- Vitesse : tuiles lues dans `totaux_ajustements_stock_jour` ; liste paginée sur l'index (`etablissement_id`, `valide_le`).
- Image à faire accepter.

**N19.2 · Fiche de comptage (saisie)**

- Pourquoi un écran nouveau : D3 ; le plan.
- Accès : « Nouveau comptage » (N19.1, E19.1).
- Contenu : en-tête (numéro « Donné à la validation », « Inventaire complet » ou « Comptage partiel », catégorie ou zone, motif, « Masquer les quantités du livre » coché) ; champ « Code-barres ou référence » toujours actif (la lecture ajoute 1) ; tableau des lignes : produit, catégorie, quantité comptée (entière, « + » et « − »), compté par et heure, note ; et, pour qui valide et si les quantités ne sont pas masquées, quantité du livre à l'instant et écart ; compteur « N produits comptés sur M » pour un inventaire complet.
- Boutons : « Ajouter un produit », « Imprimer la feuille de comptage » (N19.5), « Enregistrer le brouillon », « Valider le comptage » (N19.3, pour qui valide), « Supprimer le brouillon ».
- États : comptage en cours à plusieurs (« Aussi sur cette fiche : [noms] », chaque ligne avec son auteur) ; ligne changée par un autre (« Cette ligne vient d'être changée par [nom] : vérifiez la quantité. ») ; code-barres inconnu (« Aucun produit de cet établissement n'a ce code-barres. ») ; produit non suivi en stock ou article fabriqué (« Ce produit n'est pas suivi en stock. ») ; quantité négative refusée ; validée (lecture seule, numéro, écart et valeur figés).
- Image à faire accepter (clair, sombre, 1280 et 390 : le comptage se fait au téléphone).

**N19.3 · Valider un comptage (fenêtre)**

- Pourquoi un écran nouveau : D1, D3.
- Contenu : nombre de lignes, manquants et surplus en quantité et en valeur ; « Écarts à expliquer » (lignes au-delà de 10 % ou 50 €, chacune avec sa note, exigée) ; pour un inventaire complet, « Produits non comptés » (N, liste) avec « Compter à 0 » ou « Garder la quantité du livre », choix exigé ; « Stock négatif » (les produits négatifs au livre que le comptage remet) ; la case « Démarque inconnue » pour les manquants (D1), avec la démarque des douze derniers mois et l'avertissement ; la TVA à reverser calculée ; le motif de la fiche.
- Boutons : « Valider le comptage » (jeton), « Revenir à la fiche ».
- États : sans manquant (pas de case, pas de TVA) ; sans « Produits : voir la valeur totale du stock » (quantités seulement ; la valeur et la TVA à reverser se calculent et s'enregistrent sans se montrer, la validation restant à qui a l'autorisation de la ligne 64) ; concurrence : une seconde validation simultanée reçoit « Ce comptage vient d'être validé par [nom]. ».
- Image à faire accepter.

**N19.4 · Fiche de casse, de perte, de vol ou de don, et sortie d'un transfert (selon Q19.2 a)**

- Pourquoi un écran nouveau : D1, D2 ; le plan (« fiche de casse »).
- Contenu : pour la nature « Casse », le motif (« Destruction », « Perte », « Vol », « Don ») ; pour la nature « Transfert » en sortie (selon Q19.2 a), ni motif ni TVA à reverser, la case « L'établissement qui reçoit est dans le même territoire que celui-ci » à cocher, et « Imprimer le bon de transfert » (référence, nom, quantité, coût moyen et TVA déduite moyenne de l'unité, dans le navigateur) ; pour la casse, selon le motif : raison de la destruction et pièce exigée pour un accident ; plainte (référence, récépissé) ou « Pas de plainte » ; bénéficiaire, type, attestation ; date de l'événement (jamais à venir) ; lignes (produit, quantité, coût unitaire et valeur pour qui voit la valeur, TVA à reverser) ; total ; phrase de TVA (« Aucune TVA à reverser : destruction justifiée. », « TVA à reverser : [montant] €, en ligne 15 de la CA3 de [mois]. ») ; pour un don, « Valeur au coût de revient, pour votre réduction d'impôt : [montant] € » ; avertissement de L. 541-15-5 et L. 541-15-8 pour une destruction.
- Boutons : « Ajouter un produit », « Joindre une pièce », « Enregistrer le brouillon », « Valider la fiche » (jeton), « Supprimer le brouillon » ; sur une fiche validée de don, « Joindre l'attestation ».
- États : casse à motiver (motif vide : « Choisissez le motif de la fiche. ») ; vol sans plainte (« La TVA déduite sera à reverser. Avec une plainte, elle ne l'est pas. ») ; produit périmé ; don en attente d'attestation (puce « Attestation attendue ») ; quantité supérieure au stock (« Il n'en reste que [n] en stock. » : refusée, une casse ne rend jamais un stock négatif) ; produit d'occasion (selon Q19.3 a, quantité 1, mention du livre annoncée) ; validée.
- Image à faire accepter.

**N19.5 · Feuille de comptage imprimable**

- Pourquoi un écran nouveau : D3 (M19.22).
- Contenu : en-tête (établissement, date, zone ou catégorie, « Compté par : … ») ; produits triés par catégorie puis nom : référence, nom, code-barres, case « Quantité comptée », et la quantité du livre seulement si elle n'est pas masquée.
- Boutons : « Imprimer » (navigateur, sans appel au serveur).
- Image à faire accepter.

**N19.6 · « Catégories et unités » (réglages de l'établissement)**

- Pourquoi un écran nouveau : le plan ; M19.33 à M19.36.
- Contenu : deux sections ; « Catégories » : nom, produits, services et articles qui la portent, état ; « Unités de vente » : nom, code de la facture électronique (liste fermée), produits qui la portent, état.
- Boutons : « Nouvelle catégorie », « Renommer », « Archiver », « Restaurer » ; « Nouvelle unité », « Archiver », « Restaurer ».
- États : catégorie vide (« Aucun produit ni service »), archivée (grise, « Ne se choisit plus ; reste sur ses fiches. ») ; nom déjà pris, sans casse ni accents (« Cette catégorie existe déjà dans cet établissement. ») ; unité utilisée par des produits déjà vendus (« Les documents déjà émis gardent leur unité. »).
- Image à faire accepter.

**N19.7 · Import d'un inventaire d'ouverture et des articles fabriqués**

- Pourquoi un écran nouveau : D4, Q19.6 a ; le plan (« import : dépôt, rapport des refus, application »). Même fenêtre que N4.7 (E19.11), avec ses colonnes propres.
- Contenu : « Fichier » (modèle à télécharger, dépôt) ; « Aperçu » : référence, nom, code-barres, quantité, coût unitaire HT, taux de TVA, TVA déduite à l'achat, catégorie, unité, contrôle (prête, à vérifier : référence ou code-barres déjà sur un produit de l'établissement ; refusée : quantité décimale, coût à plus de six décimales, taux inconnu) ; « Résultat » : « Brouillon d'inventaire créé : N lignes », lien vers le brouillon (E19.4).
- Boutons : « Créer le brouillon d'inventaire » (jeton), « Télécharger les lignes refusées », « Annuler ».
- États : fichier refusé (pas au modèle, trop gros, pas un texte, antivirus) ; déjà importé ; en cours (progression) ; repris après une erreur ; établissement qui a déjà vendu (« Votre établissement a déjà vendu un produit suivi en stock : un inventaire d'ouverture n'est plus possible. ») ; import partiel.
- Image à faire accepter.

**N19.8 · Étiquettes de prix (selon Q19.1 a)**

- Pourquoi un écran nouveau : Q19.1 a ; `catalogue.md`, l. 51.
- Contenu : produits cochés dans « Produits » ; format (planche A4 de 21 ou 40 étiquettes) ; par étiquette : nom, prix TTC, et, avec une quantité nette, « [prix] € le kg » (ou le L, le m).
- Boutons : « Imprimer » (navigateur, sans appel au serveur).
- États : produit sans prix (« Prix à fixer » : non imprimé, dit) ; produit sans quantité nette (prix seul).
- Image à faire accepter.

**N19.9 · Entrée d'un transfert, « Reçu d'un autre établissement de la société » (selon Q19.2 a)**

- Pourquoi un écran nouveau : Q19.2 a.
- Contenu : une fiche de nature « Transfert », en entrée ; référence du bon (texte libre, celle du bon imprimé), date ; lignes sur des produits de l'établissement : quantité, coût unitaire HT et TVA déduite par unité, recopiés du bon (six décimales au plus) ; total ; la case « L'établissement qui a envoyé est dans le même territoire que celui-ci » à cocher.
- Boutons : « Valider l'entrée » (jeton), « Enregistrer le brouillon ».
- États : case du territoire non cochée (« Un envoi entre deux territoires est une expédition, pas un transfert. » : la fiche ne se valide pas) ; produit inconnu ici (« Ce produit n'existe pas encore dans cet établissement : il y entre par une facture d'achat ou l'inventaire d'ouverture. »).
- Image à faire accepter.

**N19.10 · « Documents de la cession » (fenêtre, espace de la société)**

- Pourquoi un écran nouveau : D6.
- Accès : à la fin de la cession, puis depuis la carte de l'établissement cédé, pour le propriétaire seul.
- Contenu : valeur HT du stock sorti (« à rapprocher du prix de cession ») ; « État du stock au JJ/MM/AAAA » (PDF, Excel) ; « Chiffres d'affaires mensuels HT depuis le JJ/MM/AAAA » (PDF, à viser avec l'acquéreur, C. com., L. 141-2) ; le rappel que les livres restent téléchargeables trois ans et plus par « Télécharger les documents ».
- Boutons : les trois téléchargements (inscrits au journal d'audit), « Fermer ».
- États : établissement sans stock (sans le bloc du stock) ; cession en cours (« Les documents seront prêts à la fin de la cession. »).
- Image à faire accepter.

### Défauts

| Repère | Écran | Défaut | Ce qui l'exige |
|---|---|---|---|
| F19.1 | E9.12 (fenêtre « Céder l'établissement ») | Ni « Retapez le nom de l'établissement », ni « Votre mot de passe » ; `app-m1.js` les a | `societe-et-etablissements.md`, l. 25 |
| F19.2 | 070, E5.3 (« Stock actuel ») | La phrase ne nomme que les factures d'achat, l'inventaire d'ouverture, les ventes et les avoirs, pas les fiches de comptage et de casse, ni le livre de police, ni les avoirs fournisseur, ni la cession | `achats-et-stock.md`, l. 55 et 64 |
| F19.3 | Images 015, 020, 070, 105 de `modeles/ecrans/` | « Charges du magasin », « Responsable du magasin de Montreuil », « L'inventaire d'ouverture du magasin est validé », « Magasins » : les images « Tel qu'il est » sont antérieures au vocabulaire, que les images des parties 1 et 5 suivent déjà | Décision du 07/12/2026 |
| F19.4 | E5.8 (annotation) | « Un établissement n'en a qu'un » contre N5.2 (« plusieurs inventaires sont possibles jusqu'à la première vente ») ; le code (`A.invnew`) le dit aussi, déjà relevé par F5.11 | `achats-et-stock.md`, l. 33 |
| F19.5 | N11.9 (étude de la partie 11) | « Chaque écriture d'inventaire s'extourne d'elle-même » : l'écriture du stock ne s'extourne jamais | `comptabilite.md`, l. 84 |
| F19.6 | `cahier/5`, L78 | « À revoir … règle qui laisse un compte du cabinet faire un inventaire de comptage, contraire à S70 » : la règle est tranchée (aucun comptage par un cabinet), la note est à retirer | `achats-et-stock.md`, l. 64 ; feuille de route, étape 7 |

### Messages et « À faire » de la partie

| Où | Message |
|---|---|
| Fiche de casse, motif vide | « Choisissez le motif de la fiche. » |
| Fiche de casse, destruction accidentelle sans pièce | « Joignez le constat, la déclaration de sinistre ou des photographies : une destruction accidentelle se prouve. » |
| Fiche de casse, vol sans plainte | « La TVA déduite sera à reverser. Avec une plainte, elle ne l'est pas. » |
| Fiche de casse, destruction d'un invendu neuf | « Un invendu neuf ne se détruit que s'il ne peut être ni donné, ni réemployé, ni recyclé (code de l'environnement, L. 541-15-5 et L. 541-15-8). Pensez au don. » |
| Fiche de casse, quantité trop grande | « Il n'en reste que [n] en stock. » |
| Validation d'un comptage, démarque inconnue | « La démarque inconnue ne dispense de reverser la TVA que dans les proportions habituelles de votre établissement : [montant] € sur les douze derniers mois. » |
| Validation d'un comptage, produits non comptés | « [N] produits n'ont pas été comptés : comptez-les à 0 ou gardez la quantité du livre. » |
| Comptage à plusieurs | « Cette ligne vient d'être changée par [nom] : vérifiez la quantité. » |
| Validation simultanée | « Ce comptage vient d'être validé par [nom]. » |
| Code-barres inconnu | « Aucun produit de cet établissement n'a ce code-barres. » |
| « À faire », inventaire | « Dernier inventaire complet le JJ/MM/AAAA : la loi demande un inventaire au moins tous les douze mois. » |
| « À faire », don | « Don n° [numéro] à [bénéficiaire] : joignez l'attestation du bénéficiaire. » |
| « À faire » de qui tient la comptabilité, don | « Don n° [numéro] sans attestation : la TVA de [montant] € est peut-être à reverser. » |
| Catégorie en double | « Cette catégorie existe déjà dans cet établissement. » |
| Unité d'un produit déjà vendu | « Les documents déjà émis gardent leur unité. » |
| Import, déjà importé | « Ce fichier a déjà été importé le JJ/MM/AAAA. » |
| Import, en cours | « Import en cours : [n] lignes sur [m]. Vous pouvez fermer cette fenêtre. » |
| Import de clients d'une autre entreprise | « Ces clients ne vous ont pas donné leurs données : informez-les dans le mois que vous les détenez, en nommant [entreprise] comme source (RGPD, art. 14). N'importez que vos clients actifs, sans les données gardées par le cédant pour sa seule comptabilité. » |
| Bandeau, cession en cours | « La cession de cet établissement est en cours : son stock sort au coût moyen. Rien ne peut plus y être enregistré. » |
| Cession, objets en dépôt | « [N] objets en dépôt appartiennent à leurs déposants : rendez-les ou réglez-les. » |
| Cession, TVA | « Le stock transmis avec le fonds à une entreprise redevable de la TVA ne porte pas de TVA : la transmission se déclare en ligne E2 de votre CA3. Un stock vendu seul, sans le fonds, se facture avec TVA avant de céder. » |

### Lignes d'isolation à écrire

- **IL19.1** · `isolation-et-lectures.md`, sous la l. 21 (deux espaces ; 38 185 caractères au commit c6291bd5, l'étude 18 n'y ajoutant rien ; 38 618 après) : « Une fiche de comptage ou de casse, un import et une cession ne lisent et n'écrivent que l'établissement actif, un import de fournisseurs que la société active ; la recherche des doublons d'un import ne regarde que là et son rapport ne cite aucune ligne d'ailleurs ; la valeur du stock sorti à une cession et ses documents ne se montrent qu'au propriétaire ; le repreneur ne lit rien du cédant (décision de Claude du 13/12/2026). »
- **IL19.2** · `isolation-cabinets.md`, l. 25, mots gardés, ajout à la fin du point, avant son point-virgule (21 796 au commit c6291bd5 ; 23 176 après les lignes de l'étude 18 ; 23 390 après celle-ci) : « ; avec lui, les fiches de comptage et de casse validées de ces établissements (numéro, date, motif, lignes, quantités, coût, TVA à reverser, pièces jointes), jamais un brouillon (décision de Claude du 13/12/2026) ». L'expert-comptable déclaré les lit par `isolation-et-lectures.md`, l. 81 (« le même stock »), sans autre ligne.
- **IL19.3** · `isolation-et-lectures.md`, à la suite de IL19.1 (deux espaces ; 38 872 après les deux), selon Q19.2 a : « Un transfert de marchandises entre deux établissements de la société se fait par deux documents, chacun dans son établissement, sans lien en base ; aucun écran d'un établissement ne nomme l'autre (décision de Claude, option recommandée, 13/12/2026). »
- Si une autre étude ajoute plus de 1 128 caractères à `isolation-et-lectures.md` avant celles-ci, IL19.1 et IL19.3, qui ne sont pas des lectures hors portée, vont dans `achats-et-stock.md`, après LR19.6 (27 500 caractères avec elles).

### Lignes de règle à écrire

Mesures au commit c6291bd5, `LC_ALL=C.UTF-8 wc -m` ; les tailles « après » comptent les lignes de l'étude 18 qui ne sont pas encore écrites (`tableau-de-bord.md` +746, `developpement.md` +556, `comptabilite.md` +144). La longueur d'une ligne nouvelle est comptée avec son retrait et son retour à la ligne ; un ajout dans une ligne existante, sans retour à la ligne. Aucun fichier ne dépasse 40 000 caractères ; `societe-et-etablissements.md`, le plus près, raccourcit de 20.

| Repère | Fichier et place | Texte | Taille du fichier après |
|---|---|---|---|
| LR19.1 | `achats-et-stock.md` (22 106), l. 55, mots gardés, ajout dans la liste des documents, après « facture d'achat ou inventaire d'ouverture validé, » ; M19.51, C19.11 | « fiche de comptage, de casse ou de transfert validée (voir « Comptage, casse et don » et « Limites »), » | 102 de plus |
| LR19.2 | même fichier, l. 62, mots gardés, ajout après « par un achat, une réception ou un inventaire » : la règle dit ce qu'est une réception | « (une facture d'achat, une fiche de comptage ou l'entrée d'un transfert, validées) » | 82 de plus |
| LR19.3 | même fichier, après l. 65 (deux espaces, sous-points à quatre) ; D1, D2, D3, Q19.2 a | bloc ci-dessous | 2 573 de plus |
| LR19.4 | même fichier, l. 69, mots gardés, ajout après « tant que l'établissement n'a pas de fiche de comptage validée à cette date » ; D3 | « ; ensuite, « Dernier inventaire complet le JJ/MM/AAAA ; N produits comptés depuis. », et il se regroupe à la demande par catégorie (décision de Claude du 13/12/2026) » | 166 de plus |
| LR19.5 | même fichier, après l. 35 (quatre espaces) ; D1, D4 | « - Chaque ligne porte son taux de TVA déduite à l'achat, proposé au taux du produit, 0 % en franchise en base, en activité exonérée et pour un objet sur la marge ; il ne sert qu'au reversement d'une casse, et pour une activité reprise c'est celui du cédant (CGI, art. 257 bis) ; un inventaire s'importe par un fichier en brouillon, jamais en produits (décision de Claude du 13/12/2026). » | 390 de plus |
| LR19.6 | même fichier, après l. 71 (deux espaces) ; D6, Q19.2 a, Q19.4 a | bloc ci-dessous | 26 813 (4 707 de plus pour LR19.1 à LR19.6) |
| LR19.7 | `catalogue.md` (20 852), deux lignes : la première après l. 75 (deux espaces), la seconde sous l. 74 (quatre espaces) ; D4, D5, Q19.1 a, Q19.6 a | bloc ci-dessous | 21 815 (963 de plus) |
| LR19.8 | `emails-audit-fichiers.md` (22 912), après l. 78 (quatre espaces), à côté du relevé bancaire ; D4, C19.2 | « - Un fichier d'import (clients, services, articles fabriqués, fournisseurs, inventaire d'ouverture) est un CSV au modèle de PILIQI, UTF-8, point-virgule, 5 Mo et 20 000 lignes au plus, son type lu dans son contenu ; chaque cellule se lit comme du texte, jamais comme une formule (décision de Claude du 13/12/2026). » | 23 231 (319 de plus) |
| LR19.9 | `declaration-de-tva.md` (22 134), l. 64, mots gardés, ajout après « d'une régularisation du prorata en baisse » ; D1 | « , et la TVA à reverser d'une fiche de casse ou de comptage validée (voir « Achats et stock ») » | 22 227 (93 de plus) |
| LR19.10 | `caisse-et-clotures.md` (28 380), sous l. 108 (six espaces) ; D3, D5 | « - Les fiches de comptage et de casse, leurs lignes, leurs pièces et leurs événements se gardent dix ans ; le fichier d'un import s'efface trente jours après son abandon ou son application, son empreinte et ses comptes restant, sauf celui d'un inventaire d'ouverture appliqué, gardé dix ans avec lui (décision de Claude du 13/12/2026). » | 28 721 (341 de plus) |
| LR19.11 | `tableau-de-bord.md` (17 438 ; 18 184 après l'étude 18), après l. 20 (quatre espaces) ; D2, D3 | « - y entrent aussi une fiche de comptage ou de casse en brouillon, le rappel d'inventaire onze mois après le dernier inventaire complet (urgent à douze), et un don qui attend son attestation (décision de Claude du 13/12/2026) ; » | 18 415 (231 de plus) |
| LR19.12 | `developpement.md` (22 581 ; 23 137 après l'étude 18), sous l. 42, après l. 52 (quatre espaces) ; M19.44 | « - `totaux_ajustements_stock_jour` (établissement, jour, nature et motif) : quantité, valeur HT au coût moyen et TVA à reverser des fiches de comptage et de casse ; à la validation de chaque fiche (décision de Claude du 13/12/2026) ; » | 23 374 (237 de plus) |
| LR19.13 | `comptabilite.md` (31 612 ; 31 756 après l'étude 18), après l. 46 (deux espaces, à côté de « facture d'achat » et de « charge validée ») ; D1, M19.7 | « - fiche de casse ou de comptage validée : sa TVA à reverser, `607` au débit, `44574` au crédit, au journal `AC` de son établissement, à la date de la fiche ; la sortie du stock n'a pas d'écriture, la variation du stock de la clôture la constatant (décision de Claude du 13/12/2026) ; » | 32 042 (286 de plus) |
| LR19.14 | `paiements-et-avoirs.md` (32 795), après l. 96 (deux espaces), qui porte déjà l'import de clients, de services ou de fournisseurs ; M19.53 | « - Portent aussi chacun leur jeton unique, lié au contenu de la demande, et s'inscrivent au journal d'audit : la validation d'un inventaire d'ouverture, d'une fiche de comptage ou de casse, l'import d'un inventaire d'ouverture ou d'articles fabriqués, et la cession d'un établissement, protégée aussi par l'unicité de sa période d'activité (décision de Claude du 13/12/2026). » | 33 172 (377 de plus) |
| LR19.15 | `societe-et-etablissements.md` (39 460), l. 135, réécriture de la fin du point, de « vente au poids » à la fin ; Q19.1 a, C19.3 | « vente au poids, au volume ou à la longueur : les quantités restent entières, le vrac se vend en conditionnements (sachet de 250 g, bouteille), un produit par conditionnement ; les étiquettes de prix sont dans « Clients, produits, fournisseurs » (décision de Claude, option recommandée, 13/12/2026). » | 39 440 (20 de moins) |
| LR19.16 | `livre-de-police-et-occasion.md` (27 317), sous l. 71, après l. 75 (quatre espaces) ; Q19.3 a | « - Un objet volé, perdu ou détruit sort par une fiche de casse (voir « Achats et stock »), qui ajoute à sa ligne du livre une mention datée (motif, numéro de la fiche, plainte) ; acheté sans TVA déduite, il n'a rien à reverser (décision de Claude, option recommandée, 13/12/2026). » | 27 601 (284 de plus) |

Texte de LR19.3 (`achats-et-stock.md`, après l. 65) :

```markdown
  - Comptage, casse et don (décision de Claude du 13/12/2026) :
    - une fiche de comptage est « Inventaire complet » (tous les produits suivis de l'établissement) ou « Comptage partiel » (une catégorie, une zone, des produits choisis) ; chaque ligne garde la quantité comptée, son auteur et l'instant de sa dernière saisie, la quantité du livre se lisant à cet instant ; plusieurs comptes autorisés comptent la même fiche en même temps, un même produit compté à deux endroits s'additionnant sur sa ligne ; « Masquer les quantités du livre » est coché par défaut, et qui valide voit l'écart ; la feuille de comptage s'imprime dans le navigateur ;
    - à la validation d'un inventaire complet, chaque produit non compté reçoit « Compter à 0 » ou « Garder la quantité du livre » ; un écart de plus de 10 % ou de 50 € au coût moyen demande une note ; un surplus entre au coût moyen, sans TVA ;
    - la fiche de casse a pour motif « Destruction » (raison : accident, périmé, abîmé ou invendable, impropre à la consommation, rappel du fabricant, recyclage), « Perte », « Vol » (référence de la plainte et récépissé, ou « Pas de plainte ») ou « Don » ; une destruction accidentelle exige une pièce ; détruire un invendu neuf ou une denrée consommable avertit sans refuser (C. env., L. 541-15-5 et L. 541-15-8) ;
    - toute sortie se fait au coût moyen, qui ne change pas, une casse jamais au-delà du stock du livre ; la TVA déduite des unités sorties se reverse, sauf destruction justifiée, vol avec plainte, don à une association reconnue d'utilité publique ou à une banque alimentaire, et manquant de comptage noté « Démarque inconnue » dans un établissement qui vend au détail, avec un avertissement sur les proportions habituelles (BOI-TVA-DED-60-30) ;
    - la TVA à reverser d'une ligne est les unités sorties × la TVA déduite moyenne de l'unité, tenue comme le coût moyen (achat : TVA déductible de sa ligne ; inventaire d'ouverture : son taux de TVA déduite à l'achat ; entrée d'un transfert : celle du bon ; objet sur la marge : rien), arrondie au centime une fois, à la validation ;
    - un don demande le bénéficiaire et son type, montre le coût des unités au coût moyen pour la réduction d'impôt, et attend l'attestation du bénéficiaire (CGI, ann. III, art. 84 B), que l'« À faire » rappelle ; sans elle douze mois après, l'« À faire » de qui tient la comptabilité le signale, PILIQI ne reversant rien de lui-même ;
    - une fiche validée ne change plus, se corrige par une nouvelle fiche, et ne s'ouvre qu'après la première entrée en stock de l'établissement.
```

Texte de LR19.6 (`achats-et-stock.md`, après l. 71) :

```markdown
  - Cession d'un établissement (décision de Claude du 13/12/2026) : avant la confirmation, la fenêtre montre la valeur HT du stock qui sortira, les objets d'occasion, les quantités négatives (sorties à 0 €), les objets en dépôt (qui ne sortent pas) et les brouillons (qui restent, en lecture seule), avec les phrases de la TVA (ligne E2, stock vendu seul facturé avec TVA), de la publication, des salariés et, pour le dernier établissement ouvert, des délais de cessation ; l'établissement passe « Cession en cours », sort son stock par une tâche en une transaction, puis « Cédé » ; le propriétaire reçoit l'état du stock du jour, la valeur sortie et les chiffres d'affaires mensuels HT depuis la clôture du dernier exercice (C. com., L. 141-2).
  - Limites (décision de Claude du 13/12/2026) : ni lot ni date limite ; le vol de matières premières ou de frais généraux se régularise par une écriture saisie ; un transfert entre établissements se fait par une fiche de nature « Transfert », en sortie au départ, au coût moyen et sans TVA à reverser, son bon imprimé portant le coût et la TVA déduite moyenne de l'unité, et, à l'arrivée, par l'inventaire d'ouverture ou une fiche « Transfert » en entrée sur un produit existant, au coût et à la TVA déduite du bon ; chaque côté confirme que l'autre établissement est dans le même territoire, un envoi entre deux territoires étant une expédition.
```

Texte de LR19.7 (`catalogue.md` ; la première ligne après l. 75, la seconde sous l. 74, l'import) :

```markdown
  - Catégories et unités (décision de Claude du 13/12/2026) : chaque établissement a ses catégories (produits, services, articles fabriqués) et ses unités de vente, à code de la facture électronique tiré d'une liste fermée d'unités entières, « unité » (C62) par défaut ; aucune ne se supprime, une archivée reste sur ses fiches sans plus se choisir ; chaque ligne de vente et d'achat recopie l'unité, figée à son enregistrement ; « Imprimer des étiquettes » imprime dans le navigateur le nom, le prix TTC et, avec une quantité nette, le prix au kilogramme, au litre ou au mètre.
    - Les articles fabriqués s'importent comme les services, par qui a « Articles fabriqués : créer et modifier », menus exceptés ; un import de clients demande sa source et, d'une autre entreprise, rappelle l'information des personnes dans le mois (RGPD, art. 14) ; chaque fiche importée garde son origine ; le fichier s'efface trente jours après (décision de Claude du 13/12/2026).
```

Texte remplacé par LR19.15 (`societe-et-etablissements.md`, l. 135, 319 caractères mesurés avec un retour à la ligne) : « vente au poids, au volume ou à la longueur, et étiquettes de prix : les quantités restent entières, le vrac se vend en conditionnements (sachet de 250 g, bouteille), un produit par conditionnement, et PILIQI n'imprime pas d'étiquettes de prix, jusqu'à la partie 19 (décision de Claude, option recommandée, 13/12/2026). »

Aucune ligne de `achats-et-stock.md` ne change de sens : LR19.1, LR19.2 et LR19.4 ajoutent la fiche aux documents que la base accepte et à l'état du stock, que la l. 64 annonçait déjà (« D'ici l'étape 7, la base refuse tout ajustement sans document »). `charges-et-tva.md`, `prix-et-tva-des-achats.md` et `tva-exigible-et-regimes.md` ne reçoivent rien : le reversement d'une casse est une TVA de la période de l'événement, sans exigibilité propre ni prorata (D1).

## 7. Contradictions

- **C19.1 · L'import de produits (cahier contre règle).** Le plan à 26 modules, module 19 (`import_catalogue.appliquer` « crée les produits et les services acceptés »), et `cahier/5`, L78 (« l'import d'un catalogue ») font importer des produits ; `catalogue.md`, l. 74 : « un produit suivi en stock ne s'importe jamais » ; `achats-et-stock.md` : un produit suivi en stock ne naît que d'une facture d'achat, d'un inventaire d'ouverture ou du livre de police (`CLAUDE.md`, rappels). **Recommandation** : la règle prime ; D4 : l'inventaire d'ouverture s'importe en brouillon, ses produits naissant à sa validation ; les services et, selon Q19.6 a, les articles fabriqués s'importent ; le module 19 du plan et L78 se corrigent à la prochaine mise à jour du plan.
- **C19.2 · Le type du fichier importé (règle contre règle).** `catalogue.md`, l. 74 : le fichier d'import « suit les règles des fichiers reçus » ; `emails-audit-fichiers.md`, l. 77 : un fichier reçu est un PDF, un JPEG ou un PNG, son type lu dans son contenu ; un CSV y serait refusé, ce que seul le relevé bancaire contourne (l. 78). **Recommandation** : LR19.8, une exception au même niveau que le relevé bancaire, avec sa forme (UTF-8, point-virgule, 5 Mo, 20 000 lignes) et la lecture de chaque cellule comme du texte (D4, M19.14, M19.15).
- **C19.3 · Les unités et la vente au poids (règle contre plan).** `societe-et-etablissements.md`, l. 135, renvoie la vente au poids, au volume ou à la longueur et les étiquettes de prix « jusqu'à la partie 19 » ; le plan à 26 modules, module 19, ferme la liste des unités aux unités qui se comptent en nombres entiers (« aucune unité de poids, de volume, de longueur ni de surface »), et `ecrans.md`, l. 32, garde les quantités entières. **Recommandation** : Q19.1 a ; LR19.15 réécrit la fin de l. 135 sans échéance, les étiquettes passant à `catalogue.md` (LR19.7) ; l'option c de Q19.1 exige de changer `ecrans.md`, l. 32, ce que seul l'éditeur décide.
- **C19.4 · Le comptage par un cabinet (cahier contre règle).** `cahier/5`, L78, « Marques » : « À revoir après une étude : la règle d'`achats-et-stock.md` qui laisse un compte du cabinet faire un inventaire de comptage, contraire à S70 » ; la feuille de route, étape 7, garde la même phrase ; `achats-et-stock.md`, l. 64, dit l'inverse depuis la décision de l'éditeur du 09/12/2026 : jamais par un compte d'un cabinet ni par un expert-comptable déclaré. **Recommandation** : la règle prime ; la marque de L78 se retire (F19.6) et la phrase de la feuille de route se corrige à la prochaine mise à jour du coordinateur ; le cabinet et l'expert-comptable déclaré lisent les fiches validées (IL19.2), sans en saisir aucune.
- **C19.5 · L'extourne de l'écriture du stock (étude contre règle).** N11.9 de l'étude de la partie 11, « États » : « Chaque écriture d'inventaire s'extourne d'elle-même au premier jour de l'exercice suivant » ; `comptabilite.md`, l. 84 : l'écriture du stock « ne s'extourne jamais, la clôture suivante l'annulant comme stock initial ». **Recommandation** : la règle prime ; la phrase de N11.9 excepte l'écriture du stock (F19.5) ; la dépréciation du stock (`397`), que le comptable saisit, suit la règle des écritures d'inventaire.
- **C19.6 · Un ou plusieurs inventaires d'ouverture (maquette contre règle et étude).** L'annotation de E5.8 (« un établissement n'en a qu'un ») et le code de la maquette (`A.invnew`, qui refuse un second brouillon) contre `achats-et-stock.md`, l. 33 (« se saisit et se valide jusqu'à la première vente ») et N5.2 de l'étude de la partie 5 (« plusieurs inventaires sont possibles jusqu'à la première vente »). **Recommandation** : la règle prime ; F5.11 et F19.4 ; l'import d'un inventaire (D4, N19.7) crée un brouillon de plus, jamais un remplacement.
- **C19.7 · L'objet d'occasion dans une fiche (plan contre besoin).** Le plan à 26 modules, module 19, « Tests » : « un article fabriqué ou un objet d'occasion refusé dans une fiche » ; un objet d'occasion volé, perdu ou détruit n'a alors aucun moyen de sortir du stock, la base refusant tout mouvement sans document (`achats-et-stock.md`, l. 55) et le livre de police n'ayant pas de sortie sans vente (`livre-de-police-et-occasion.md`, l. 72 à 76). **Recommandation** : Q19.3 a : la fiche de casse accepte un objet d'occasion (quantité 1, sans TVA à reverser, mention datée au livre, LR19.16) ; la fiche de comptage le refuse toujours, son stock étant 0 ou 1 et tenu par la base.
- **C19.8 · L'instant de la lecture du livre (cahier contre besoin).** `fiches_stock.compte_le`, une seule date par fiche, et `cahier/5`, L78, « Calculs » (« quantité du grand livre à l'instant de la validation ») : un comptage fait pendant que l'établissement vend, ou en plusieurs jours, compte comme manquantes les unités vendues entre le comptage de la ligne et la validation ; le plan lit aussi le rappel de l'inventaire sur toute fiche de comptage, quand l'inventaire annuel porte sur tout le stock. **Recommandation** : D3 : chaque ligne garde l'instant de sa dernière saisie (`lignes_fiche_stock.compte_le`), la quantité du livre se lisant à cet instant ; le rappel se lit sur le dernier inventaire complet ; `fiches_stock.compte_le` devient la date de la fiche (M19.11, M19.52). Le test du plan (« absent la veille des douze mois après la dernière fiche de comptage validée, présent le jour même ») se réécrit : la ligne « En attente » paraît onze mois après le dernier inventaire complet et devient « Urgent » le jour des douze mois, l'une et l'autre testées de part et d'autre de leur jour.
- **C19.9 · Le don absent des motifs (cahier contre loi).** `fiches_stock.motif_casse` dans (`destruction`, `perte`, `vol`) ; or le don d'invendus neufs à une association reconnue d'utilité publique ou à une banque alimentaire ne régularise pas la TVA déduite (CGI, art. 273 septies D [S4] ; BOI-TVA-DED-60-30, § 70 [S1]), et le code de l'environnement fait passer le don avant la destruction (L. 541-15-4, L. 541-15-5 et L. 541-15-8 [S7]) : sans motif « Don », la fiche ferait reverser une TVA qui n'est pas due, ou ferait noter un don comme une destruction. **Recommandation** : D2 ; `motif_casse` reçoit `don`, avec le bénéficiaire, son type et l'attestation (M19.50).
- **C19.10 · La TVA à reverser d'une société mixte (cahier contre décision, apparente).** Le cas de référence `stock_avance` du plan donne « le même 1,00 € dans une société mixte au prorata de 80 % », soit la TVA entière de la ligne d'achat, quand ST1 de la branche et D1 parlent de la TVA réellement déduite. Dans PILIQI, la TVA d'une facture d'achat de marchandises se déduit en entier (`prix-et-tva-des-achats.md`, l. 15 et 22), le prorata ne frappant que les lignes de charges « mixtes » (`charges-et-tva.md`, l. 76 à 78) : la TVA de la ligne d'achat est donc celle réellement déduite, et les deux disent la même chose. **Recommandation** : garder le cas ; D1 nomme sa base « TVA déductible de sa ligne d'achat », non la TVA facturée ; si une règle future applique le prorata à un achat de marchandises, la TVA déduite moyenne suit la ligne, sans autre changement.
- **C19.11 · Le grand livre ne nomme pas la fiche (règle contre règle).** `achats-et-stock.md`, l. 64, exige qu'un ajustement à la main passe par une fiche de comptage ou de casse ; l. 55 dresse la liste fermée des documents qu'un mouvement peut désigner, sans la fiche, et finit par « la base refuse tout autre mouvement ». **Recommandation** : LR19.1 ajoute la fiche validée à la liste ; la l. 64 garde « D'ici l'étape 7, la base refuse tout ajustement sans document », que la partie 19 remplit.
- **C19.12 · « Rien d'autre ne suit » et les documents de la cession (règle contre décision).** `societe-et-etablissements.md`, l. 103 : à la cession, le stock sort au coût moyen et sa valeur HT est remise au propriétaire, « rien d'autre ne suit » ; D6 remet aussi au propriétaire l'état du stock du jour et les chiffres d'affaires mensuels HT depuis la clôture du dernier exercice (C. com., L. 141-2 [S2]). **Recommandation** : compatibles : « rien d'autre ne suit » vise ce qui passerait au repreneur ou changerait les données du cédant ; les deux documents de D6 sont des lectures des données du cédant, pour lui seul, sans rien écrire ni transmettre ; si l'éditeur lit la phrase autrement, D6 garde la valeur sortie et abandonne les deux documents (N19.10 se réduit à elle).

## 8. Sources lues

- [S1] BOFiP, BOI-TVA-DED-60-30-20200826 (« Régularisations de la taxe déductible » ; publié le 26/08/2020), export PDF du site, lu en entier le 13/12/2026 : § 20 (reversement de la taxe déduite d'une marchandise disparue), § 30 (destruction justifiée, accidentelle ou volontaire), § 40 (vol ou détournement justifié par une plainte), § 50 (démarque inconnue des commerces de détail, dans les proportions habituelles), § 70 (dons aux associations reconnues d'utilité publique et aux banques alimentaires), § 110 et 120 (base du reversement), § 140 (ligne particulière de la déclaration de la période).
- [S2] Code de commerce, édition de codes.droit.org du 01/12/2026, lu le 13/12/2026 : L. 123-12, L. 123-18, L. 123-22, R. 123-177, R. 123-178 ; L. 141-2 (document des chiffres d'affaires mensuels visé à la cession ; livres des trois derniers exercices à la disposition de l'acquéreur trois ans), L. 141-12 (publication dans la quinzaine, à la diligence de l'acquéreur), L. 141-23 (information des salariés, rédaction de la loi n° 2026-403 du 26/05/2026) ; L. 141-1 n'y est plus (abrogé).
- [S3] Recueil des normes comptables françaises de l'ANC, version du 1er janvier 2025 (copie du 12/12/2026), relu le 13/12/2026 : PCG, art. 213-30 (pertes et gaspillages exclus du coût), 213-31, 213-33, 213-34 (coût moyen pondéré à chaque entrée, ou premier entré premier sorti), 213-35, 214-22 (évaluation à la clôture, unité par unité ou catégorie par catégorie ; dépréciations), 214-23, 214-24.
- [S4] Code général des impôts, édition de codes.droit.org du 21/11/2026, lu le 13/12/2026 : art. 38, 3 ; 201, 1 et 3 (45 et 60 jours ; point de départ, la publication de L. 141-12) ; 221, 2 ; 223, 1 ; 238 bis, 1 (dons en nature valorisés au coût de revient) ; 257 bis ; 273 septies D (rédaction de la loi n° 2020-105, art. 36) ; 287, 4 (déclaration de TVA dans les trente jours d'une cession ou cessation, soixante au régime simplifié).
- [S5] Annexe II au CGI, édition de codes.droit.org du 09/12/2026, lue le 13/12/2026 : art. 207, III (biens volés ou détruits, avec justification) et VI (reversement avant le 25 du mois qui suit la disparition ; dispense pour un bien détruit avant son utilisation ou volé, sur justification).
- [S6] Annexe III au CGI, édition de codes.droit.org du 24/11/2026, lue le 13/12/2026 : art. 84 B (attestation du bénéficiaire d'un don : mentions, délivrance, conservation selon LPF, L. 102 B).
- [S7] Code de l'environnement, édition de codes.droit.org du 26/11/2026, lu le 13/12/2026 : L. 541-15-4 (hiérarchie de la lutte contre le gaspillage alimentaire), L. 541-15-5 (interdiction de rendre impropres à la consommation des invendus alimentaires encore consommables), L. 541-15-6 (I, II, II bis, IV, V : convention de don à une association habilitée, proposée par les commerces de détail alimentaires au-delà du seuil de surface), L. 541-15-8 (I et III, rédaction de la loi n° 2021-1104 : réemploi, don ou recyclage des invendus non alimentaires neufs).
- [S8] BOFiP, BOI-TVA-CHAMP-10-10-50-10-20221025 (transmission d'une universalité totale ou partielle de biens ; publié le 25/10/2022), export PDF, lu le 13/12/2026 : § 1, 10 (définition ; la simple vente d'un stock n'en est pas une), 20 (le bénéficiaire continue la personne du cédant), 40, 50, 60 (stocks compris dans l'universalité).
- [S9] Notice de la déclaration de TVA CA3, n° 50449#27 (copie du 09/12/2026 gardée par les études), relue le 13/12/2026 : ligne E2 (transmissions de l'article 257 bis), ligne 15 (reversement de la taxe déductible de l'article 207 de l'annexe II). La règle cite la notice de 2026, n° 50449#29, non relue ici : les numéros de ligne se relisent au lot qui code la CA3.
- [S10] Code de la consommation, édition de codes.droit.org du 13/12/2026, lu le 13/12/2026 : L. 112-1 (information sur les prix par marquage, étiquetage ou affichage, selon des arrêtés).
- [S11] Règlement (UE) 2016/679 (RGPD), version française d'EUR-Lex, lu le 13/12/2026 : art. 5, 1, a) à d) ; art. 14, 2, f), 3, a), et 5, b).
- [S12] CNIL, « Vente de fichiers clients : la CNIL rappelle les règles », 05/12/2022 : lu le 13/12/2026 en résumé de l'outil de lecture, avec de courtes citations.
- [S13] OWASP, « CSV Injection » (community.owasp.org) : lu le 13/12/2026 en résumé de l'outil de lecture.

Lus en résumé seulement : l'arrêté du 16/11/1999 relatif à l'indication des prix à l'unité de mesure de certains produits préemballés (recherche sur Internet ; Légifrance refuse la lecture automatique), cité dans le texte sans numéro.

Non relus : l'arrêté du 03/12/1987 relatif à l'information du consommateur sur les prix et le décret n° 61-501 (unités de mesure), que Q19.1 n'utilise pas avec son option a ; le règlement (CE) n° 178/2002, art. 18 (traçabilité), cité par le plan pour les lots et les dates limites, que Q19.4 a écarte ; la liste des codes d'unité de la norme EN 16931 (recommandations n° 20 et 21 de l'UN/CEFACT), dont le plan recopie dix codes, relus au lot qui code la facture électronique ; la série BOI-BIC-PDSTK (évaluation des stocks), le PCG suffisant aux points de l'étude ; Légifrance, qui répond 403 à la lecture automatique, les codes étant lus dans les éditions de codes.droit.org ci-dessus.

Lus aussi, sans être des sources de droit : le plan à 26 modules, module 19, et ses cinq tables (branche `claude/sauvegarde-modules-etapes`) ; ST1 de `cahier/4` de cette branche ; `cahier/1` (M10), `cahier/2` (tables du stock, des produits, des services, des périodes d'activité, des séquences, des autorisations), `cahier/4` (R46, R50, R51, R172, R243, S26), `cahier/5` (L19, L26, L78) ; les études des parties 4, 5, 6, 9, 11, 14, 16, 17 et 18.

## 9. Pour les pages légales du site public

À copier dans `cahier/9-site-public/pages-legales.md`.

### 9.1 Mentions légales

Rien de nouveau.

### 9.2 Politique de confidentialité

- **PC19.1 · Les fiches de stock.** « Les fiches de comptage, de casse, de perte, de vol et de don de votre établissement, avec le nom de qui a compté ou validé, l'heure de chaque saisie et leurs pièces jointes (récépissé de plainte, constat, attestation de don), se gardent dix ans, comme vos autres documents. Elles ne se lisent que dans votre établissement, par les comptes qui gèrent le stock, et, une fois validées, par votre cabinet lié et votre expert-comptable déclaré. » (D1 à D3, IL19.2)
- **PC19.2 · Les fichiers que vous importez.** « Un fichier que vous importez (clients, services, articles fabriqués, fournisseurs, inventaire d'ouverture) est contrôlé avant tout enregistrement : son type, sa taille et l'absence de virus ; il ne sert qu'à créer les fiches de votre établissement, ou de votre société pour les fournisseurs, et s'efface trente jours après son import ; PILIQI en garde l'empreinte, le nombre de lignes et le rapport des lignes refusées. Le fichier d'un inventaire d'ouverture se garde dix ans, comme l'inventaire qu'il justifie. » (D4, D5, LR19.10)
- **PC19.3 · Les clients que vous importez.** « Quand vous importez des clients, vous déclarez d'où viennent leurs données, et PILIQI garde cette origine sur chaque fiche. Des clients repris d'une autre entreprise, avec son fonds par exemple, ne vous ont pas donné leurs données : vous devez les informer dans le mois, en leur disant d'où elles viennent (RGPD, art. 14) ; PILIQI vous le rappelle, sans écrire à vos clients à votre place. » (D5)
- **PC19.4 · La cession d'un établissement.** « Quand vous cédez un établissement, rien de ses données ne passe à l'acquéreur par PILIQI : ses clients, ses documents, son stock et ses fichiers restent à votre société, en lecture seule, et vous seul lisez la valeur du stock sorti et les documents de la cession. Si l'acquéreur utilise PILIQI, il repart de ses propres fichiers. » (D6, IL19.1)

### 9.3 Conditions générales d'utilisation

- **CG19.1 · Comptage et inventaire.** « PILIQI rappelle l'inventaire annuel et en garde les fiches, mais ne compte pas votre stock à votre place : les quantités saisies sont les vôtres, et l'inventaire de clôture reste sous votre responsabilité et celle de votre expert-comptable. PILIQI ne calcule aucune dépréciation du stock. » (D3)
- **CG19.2 · Casse, perte, vol et don.** « La TVA à reverser que PILIQI calcule pour une fiche de casse, de perte, de vol ou de don dépend du motif et des pièces que vous déclarez : une destruction se prouve, un vol sans plainte fait reverser la TVA, un don se justifie par l'attestation du bénéficiaire. Vous répondez de l'exactitude du motif et de la conservation des pièces. PILIQI ne calcule pas la réduction d'impôt d'un don : il montre la valeur des biens donnés au coût de revient. » (D1, D2)
- **CG19.3 · Destruction d'invendus.** « Avant de détruire des invendus, vérifiez que la loi ne vous oblige pas à les donner, les réemployer ou les recycler : PILIQI vous avertit, sans l'interdire. » (D1, [S7])
- **CG19.4 · Cession d'un établissement.** « PILIQI sort le stock de l'établissement cédé au coût moyen et vous remet sa valeur, l'état du stock et vos chiffres d'affaires mensuels ; il ne rédige ni l'acte de cession, ni sa publication, ni l'information des salariés, et ne déclare pas la transmission à votre place : la ligne de la déclaration de TVA et les délais de déclaration de la cession vous appartiennent. » (D6, Q19.5 a)
- **CG19.5 · Fichiers importés.** « Un fichier importé doit suivre le modèle de PILIQI ; les lignes refusées ne sont pas créées, et vous vérifiez les lignes signalées comme doublons possibles avant de les importer. » (D4)

### 9.4 Cookies et traceurs

Rien de nouveau.

## 10. Pour les pages de présentation du site public

À copier dans `cahier/9-site-public/`, page « Commerce et stock » (fonctionnalités de l'établissement qui revend des articles), page « Votre expert-comptable » pour la dernière phrase.

- « Comptez votre stock au téléphone, à plusieurs, rayon par rayon, sans voir les quantités attendues : PILIQI calcule l'écart à l'instant de chaque saisie, même si l'établissement vend pendant le comptage. »
- « Un code-barres lu, une unité de plus : la feuille de comptage s'imprime aussi pour ceux qui préfèrent le papier. »
- « Casse, perte, vol, produit périmé : une fiche, un motif, une pièce, et la TVA à reverser calculée et portée à votre déclaration. »
- « Donnez vos invendus plutôt que de les jeter : la fiche de don garde le bénéficiaire, attend son attestation et vous donne la valeur des biens donnés. »
- « Reprenez votre inventaire d'ouverture, vos clients, vos services et vos fournisseurs depuis un fichier : chaque ligne est contrôlée avant d'être créée, et les lignes refusées se corrigent et se réimportent. »
- « Rangez vos produits et vos services par catégories, choisissez leur unité de vente, et imprimez vos étiquettes de prix. »
- « Vous cédez un établissement ? PILIQI sort son stock au coût moyen et vous remet la valeur à rapprocher du prix de cession, l'état du stock du jour et vos chiffres d'affaires mensuels. »
- Pour l'expert-comptable : « Les fiches de comptage et de casse validées de vos clients, avec leurs pièces et leur TVA à reverser, lues sans rien leur demander. »
- À ne pas écrire : « vente au poids », « balance connectée », « suivi des lots et des dates limites », « dépréciation du stock calculée », « transfert automatique entre établissements », « réduction d'impôt du don calculée », « inventaire fait par votre expert-comptable », « reprise des données du cédant », « cession déclarée par PILIQI » (Q19.1 à Q19.5, C19.1, C19.4, D6).

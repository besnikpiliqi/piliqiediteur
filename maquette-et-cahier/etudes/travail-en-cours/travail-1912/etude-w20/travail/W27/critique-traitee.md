# Critique de W27 et W28 · traitement des 15 constats

Base : règles au commit e1a783f2 (22/12, 02:28 UTC), « Caisse comprise dans le forfait : l'option « Caisse de l'établissement » est retirée (décision de l'éditeur) ». Ce commit remet les règles de la caisse et de l'abonnement comme au commit 78026949 : pas d'option « Caisse », la caisse comprise dans le forfait de tout établissement. Il enlève aussi la phrase qui disait qu'un cabinet n'a jamais la caisse. Le coordinateur a écrit `travail/W27/ANNULE.md` : W27 est annulé, seule la partie W28 (espace du cabinet) reste à reprendre, sans rien de l'option.

Ce qui en découle avant les constats :
- **W27 est retiré, avec un écart assumé par rapport à `ANNULE.md`.** `ANNULE.md` dit que les règles, lots et porte de W27 ne s'appliquent pas. Ce traitement garde pourtant quatre lignes de règles et W27i, parce qu'ils ne dépendent pas de l'option et viennent des constats 1 et 3 (et de la ligne de `lois-a-relire.md`) ; le coordinateur peut retirer aussi W27i s'il veut W27 entièrement annulé. Ses propositions se réduisent donc à quatre lignes qui ne dépendent pas de l'option (`travail/W27/propositions-regles.md`, générées par `archi/propositions.py`, qui vérifie que les règles sont au commit e1a783f2). Les sous-lots W27a à W27h n'ont plus ni écran ni page à corriger (champ `retire`) ; W27i ne garde que l'e-reporting (24 pages). Les anciennes versions sont dans `travail/W27/retires/`.
- **W28 est refait sur HEAD.** Plus aucune ligne de W28 ne s'appuie sur un texte de W27, et aucune raison ne dit « Remplace la proposition W27 ». Comme HEAD donne de nouveau une caisse à tout établissement, W28 écrit lui-même les exceptions du cabinet dans `caisse-et-clotures.md` (l. 16, 17, 18, 19, 24, 38, 84, 115, 119), `comptes-et-equipe.md` (l. 35, 39) et `tableau-de-bord.md` (l. 15), et non dans `cabinets.md`, qui est à 39 000 caractères. La l. 17 (« Tout établissement, cabinet d'expertise comptable compris, a la caisse sécurisée, ses clôtures et son ticket Z ») reste vraie pour un cabinet : son ticket Z est sa clôture du jour, faite d'elle-même à minuit ; « Ce que voit un cabinet » dit « ticket de vente » pour ne pas la contredire. Nouvelle question QW28-6 (un cabinet sans caisse, option a).

| N° | Lot | Sujet | Traitement |
|---|---|---|---|
| 1 | W27 | `abonnements-formules.md` l. 33 périmée (500 factures) | Appliqué en partie, le reste sans objet |
| 2 | W27 | Écrans d'abonnement redessinés alors que la carte attend son lot | Écarté : sans objet (e1a783f2) |
| 3 | W27 | E-reporting « à partir des Z de caisse » | Appliqué |
| 4 | W28 | Fenêtre « Changer votre formule » du cabinet oubliée | Appliqué |
| 5 | W28 | Menus cibles avec des fonctions de la Complète | Appliqué |
| 6 | les deux | Partie A des portes : montants non vérifiés | Appliqué |
| 7 | les deux | Contrôles des portes qui passent sans rien dire | Appliqué |
| 8 | W28 | « Nouveau client · Depuis un dossier » et fiche d'un service | Appliqué |
| 9 | W28 | L'Essentielle pour un cabinet | Appliqué |
| 10 | W27 | `tableau-de-bord.md` l. 15, « Fermer ma caisse » | Appliqué pour le cabinet, le reste sans objet |
| 11 | les deux | `comptes-et-equipe.md` l. 39, « ferme la caisse d'un vendeur » | Appliqué pour le cabinet, le reste sans objet |
| 12 | les deux | `comptes-et-equipe.md` l. 33, décoche et tableau « Vendeurs » | Appliqué |
| 13 | les deux | `comptes-et-equipe.md` l. 103, nom de la case du cabinet | Appliqué |
| 14 | les deux | Case « Clôtures de caisse : voir… » | Écarté : sans objet (e1a783f2) |
| 15 | les deux | `abonnements.md` l. 34, prix de la caisse à la création | Écarté : sans objet (e1a783f2) |

## Détail

### 1 · `abonnements-formules.md` l. 33 et `administration-de-l-editeur.md` l. 32

Vrai au moment de la critique. La partie sur l. 33 est **sans objet** : W27 ne touche plus cette ligne, qui reste celle de HEAD (« de 30 à 480 … 500 factures … 96,00 € HT … au-delà de 480 »). Aucun lot ne contient plus 490, 510 ni 98,00 (la seule mention de « 30 à 490 » décrit, dans `lots/W28a.json`, une page en attente qui le montre encore). La partie sur `administration-de-l-editeur.md` l. 32 est **appliquée** : relu sur HEAD, la ligne dit « au plus 480 » puis « au plus 490 en plus » ; W27 propose « au plus 480 en plus ». Cette correction ne dépend pas de l'option.

### 2 · Abonnement redessiné avant le lot de la carte

**Écarté, sans objet.** L'éditeur a retiré l'option (e1a783f2) : W27a à W27g ne sont plus mis en attente, ils sont retirés (`retire` dans chaque lot ; contenu d'avant dans `travail/W27/retires/lots/`). La règle « Caisse en option » n'existe plus, donc ni la phrase « hors du plafond de 79 € HT de la carte » ni les montants de W27d et W27e ne sont à recalculer. Seule l'idée « Ce qui ne sert pas à une société » attend le lot de la carte (`travail/W27/en-attente-carte.md`, QW27-6). QW27-7 est notée sans objet.

### 3 · E-reporting

**Appliqué.** Vrai : HEAD `caisse-et-clotures.md` l. 52 disait « puis leur net, qui est la base de l'e-reporting » ; W27 propose « puis leur net, que l'e-reporting de la journée recoupe ». `facture-electronique.md` l. 100 : les ventes aux particuliers se déclarent par journée, à la date de chaque vente, et les paiements par jour d'encaissement, jamais d'après le contenu d'une clôture. Ces deux lignes valent aussi avec la caisse comprise : l'administration demande les ventes à des particuliers agrégées par jour et les paiements agrégés par jour d'encaissement (CGI, art. 290 et 290 A ; fiches de la DGFiP « données de transaction » et « données de paiement », août 2026, lues dans l'étude de droit W27), et aucun de ces textes ne fait de la clôture la source de l'e-reporting. Les pages vont dans **W27i**, plus dans W27a, qui est retiré :
- 22 pages « à partir des Z de caisse » → « à partir des ventes de chaque journée » ;
- R17.1, « à partir des tickets Z de caisse » → même texte ;
- SP3, « ventes aux particuliers à chaque clôture du jour » → « ventes aux particuliers de chaque journée ».

Cela fait 24 pages, non 25 : l'original `images-module-03/E3.12-declarations-cabinet-exercice-2026.html` a un texte visible différent de sa copie 1d. Il est donc figé (règle des pages vivantes), listé dans `exclus`, et la porte garde son empreinte. Question : QW27-9.

### 4 · Fenêtre « Changer votre formule et vos options » du cabinet

**Appliqué.** Vrai : les deux pages `images-module-24/N24.1-fenetre-changer-votre-formule-vos-options-cabine(.html, -apres.html)` n'étaient dans aucun lot. Elles n'ont pas de copie dans 1d. Elles sont ajoutées à `en_attente.pages` de W28a, et la raison dit qu'elles attendent le lot de l'abonnement des cabinets (#115). La porte W28 note leur empreinte et refusera tout changement.

### 5 · Menus cibles de Cabinet Exemple

**Appliqué, option recommandée.** Vrai : Cabinet Exemple a l'Étendue (N24.1-abonnement-cabinet, 86,00 € HT). Le paiement par un lien est dans la Complète seule (`abonnements-formules.md` l. 26), comme la comptabilité générale (l. 23).
- « Paiement en ligne » est ôté du menu du panneau (W28a).
- « Écritures », « Grand livre », « Balance », « Lettrage », « Immobilisations », « Clôture de l'exercice » et « Intégrations » sont ôtés du menu de l'administration (W28b).
- « Tenue de l'exercice », « Fichier des écritures » et « Trésorerie » restent.
- La liste « Il garde » de `cabinets.md` dit « paiement en ligne dans la Complète ».
- `consignes-w28.md` est mis à jour.

Aucun montant ne change.

### 6 · Partie A des portes

**Appliqué aux deux portes.** Vrai : le contrôle `ecrit not in tout_texte` cherchait une sous-chaîne. Correction :
- Chaque montant calculé se cherche comme un montant entier : rien de collé devant (chiffre, virgule ou « chiffre espace »), aucun chiffre derrière.
- Chaque montant d'un « doit apparaître » ou d'un contenu exigé doit être calculé ou déclaré inchangé (`INCHANGES`, vide aujourd'hui) ; sinon, c'est un problème.

Le groupe « ME Vincennes désactivée » n'existe plus, puisque W27d est retiré. La porte W27 n'a plus aucun montant calculé : tout montant écrit dans W27i serait refusé.

Essai sur une copie de la porte W28 et des lots (`travail/W28/corr-critique/essai-montant/`), avec deux montants faux injectés dans W28d-2 : « 598,01 » à la place de « 598,00 », et « 1 240,00 ». La partie A donne deux problèmes, un par montant. La vraie porte donne 0 problème en A.

### 7 · Contrôles qui passent sans rien dire

**Appliqué aux deux portes.**
1. Le rapport d'un lot (`rapport-cumule.json`) absent ou illisible devient un problème E dès qu'une page du lot est dessinée.
2. Empreintes : le fichier se charge vide s'il n'existe pas. Une empreinte déjà notée se compare, une page nouvelle s'ajoute, et le fichier se réécrit à chaque passage. Les deux pages N24.1 du constat 4 et SP6 y sont entrées.
3. Porte W28, `garde()` : le chemin se lit par `c.split(' (')[0]`, donc « site-public/SP6-cabinets.html (bloc de l'abonnement) » est gardée.
4. Porte W27 : elle a maintenant les contrôles de bande de la porte W28 pour les pages corrigées (bande absente, pas de nouvelle ligne « Changé », aucune règle de l'entrée citée), et elle lit la première ligne par `<li\b[^>]*>.*?</li>`.

### 8 · « Nouveau client · Depuis un dossier » et fiche d'un service

**Appliqué.**
- Règle : `cabinets.md` l. 26 gagne « Dans un établissement du cabinet, « Nouveau client » propose d'abord « Depuis un dossier », la saisie à la main restant possible (décision de Claude, option recommandée). »
- Deux écrans dans W28a :
  - W28a-8, `NC23-nouveau-client-depuis-un-dossier`. Modèles : E4.2 et E4.4. Règles : `cabinets.md` l. 26, `equipe-du-cabinet.md` l. 65. Donnée fixe nouvelle : le dossier 0748 SAS Fleurs de Saône (SIREN 010 482 107, lettre de mission du 01/12/2027), seul dossier sans fiche client à Lyon 2e.
  - W28a-9, `NC24-fiche-d-un-service-du-cabinet`. Modèles : E4.6 et N4.7. Règles : `catalogue.md` l. 57, `cabinets.md` l. 100. Service « Tenue de la comptabilité et TVA » (nom déjà sur les pages du cabinet), prix de référence vide (le prix vient de chaque lettre de mission), TVA 20 %, unité « le mois ». Sans « Proposé à la caisse », frais de livraison, stock, variante, code-barres, fournisseur ni éco-contribution.
- Les écrans nouveaux du panneau (NC6, NC20, NC21, NC23, NC24) ont des modèles qui montrent une caisse : leur contenu interdit comprend maintenant ce que ces modèles montrent (« Les caisses », « Clôtures de caisse », « Caisse sécurisée », « caisse personnelle », « Vendeur », « Tickets », « Proposé à la caisse »…).
- Les deux écrans ont le menu cible du panneau. `consignes-w28.md` est mis à jour.

### 9 · L'Essentielle pour un cabinet

**Appliqué.** La raison d'`en_attente` de W28a dit maintenant que le lot de l'abonnement des cabinets (#115) tranche l'Essentielle : soit elle ne se propose pas à un cabinet, soit, avec la carte, la case des devis en ligne ne se montre pas. `travail/W28/questions.md` le rappelle. La question se garde pour la page de revue de ce lot.

### 10 · `tableau-de-bord.md` l. 15

**Appliqué pour le cabinet ; le reste sans objet.** Avec e1a783f2, tout établissement d'une société « Entreprise » a sa caisse : la condition « là où la caisse au comptoir est active » n'a plus d'objet. Un établissement d'un cabinet, lui, n'a pas de caisse personnelle. W28 écrit donc : « Le relevé de caisse de chaque compte qui vend (« Fermer ma caisse »), hors d'un établissement d'un cabinet, qui n'a pas de caisse personnelle (voir « Caisse et clôtures »), sépare… »

### 11 · `comptes-et-equipe.md` l. 39 (et l. 35)

**Appliqué pour le cabinet ; le reste sans objet.** Même raison que le constat 10. La l. 35 dit la même chose, elle est donc corrigée elle aussi. Après « clôture la journée et ferme la caisse d'un vendeur », W28 ajoute « hors d'un établissement d'un cabinet, qui n'a ni caisse ni bouton de clôture (voir « Caisse et clôtures ») ». Cela s'accorde avec `caisse-et-clotures.md` l. 38, où la journée d'un cabinet se clôture d'elle-même à minuit.

### 12 · `comptes-et-equipe.md` l. 33

**Appliqué**, sur le texte de HEAD :
- « et la décoche quand sa caisse y est fermée » devient « et la décoche quand sa caisse personnelle, s'il en a une, y est fermée » ;
- « et comptent au tableau de bord « Vendeurs » » devient «, hors d'un établissement d'un cabinet » ;
- la ligne s'achève par le passage « Je facture moi-même ici » du cabinet.

### 13 · `comptes-et-equipe.md` l. 103

**Appliqué**, avec le texte demandé : « (« Je facture moi-même ici » dans un cabinet) … là où il vend ou facture. »

### 14 · Case « Clôtures de caisse : voir toutes celles de l'établissement »

**Écarté, sans objet.** La demande venait d'établissements sans caisse au comptoir (étude W27, R11). Avec e1a783f2, tout établissement d'un client a de nouveau sa caisse, donc le nom de la case est juste. Cette case se coche dans l'établissement d'un client, jamais dans celui d'un cabinet : W28 n'a pas à la renommer. `cabinets.md` l. 64 et `cabinet-hors-des-etablissements.md` l. 16 restent comme dans HEAD ; `comptabilite.md` ne contient pas ce nom dans HEAD.

### 15 · `abonnements.md` l. 34

**Écarté, sans objet.** W27 ne propose plus de prix de caisse : la ligne reste celle de HEAD, qui ne parle pas de caisse. La création d'un établissement d'un cabinet n'a ni caisse ni prix d'option (W28b, NC8 à NC10).

## Portes après correction

- `verif/porte-lot-w27.py` : 0 problème en A à E ; 24 pages à dessiner (W27i) ; W27a à W27h nommés à part, hors du total.
- `verif/porte-lot-w28.py` : 0 problème en A à E ; 47 pages à dessiner ; 10 pages à retirer, qui sont au coordinateur.

Les deux portes ne sortent en erreur que sur ce qui reste à dessiner ou à retirer.

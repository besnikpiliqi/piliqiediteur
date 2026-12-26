# Plan W : écrans des fonctions QL et des formules d’abonnement

Étude du 15/12/2026. Base : maquette au commit c88b3302, arbre de travail identique hors essai-factures-recues/ et etudes/travail-en-cours/ (non suivis) ; règles de /home/user/piliqiediteur/.claude/rules/ au commit 72d0745e ; données fixes : 194 lignes ; pages relues le 15/12/2026.

## Réduction du 19/12/2026 (à lire d’abord)

Décision de l’éditeur du 19/12/2026 (nouveau-piliqi.md l. 41) : le zéro erreur vaut pour le code, pas pour la maquette. Dans la maquette ne se corrige que ce qui changerait le code (une règle, une fonction, un droit, une mention, une façon de calculer) ou une erreur visible sur un seul écran ; les données d’exemple ne s’accordent plus d’une page à l’autre. Le plan garde les fonctions QL, les règles, les droits, les mentions, les calculs, les écrans nouveaux et les erreurs visibles sur un seul écran. Plan d’avant : plan.avant-reduction.json et plan.avant-reduction.md. Script : scripts/reduire_plan_w.py.

- Base du dessin : commit 7464d804 (passe C). Lots dans l’ordre : W1, W1b, W2, W3, puis W6. W2 vient après W1 : ses écrans nouveaux N5.13, N5.14, N5.15 et N7.12 partent de pages de W1, prises après leurs changements de W1. AB4 attend W3 (« Écrire à l’éditeur », SP10). W6 ne partage plus aucune page avec les lots K (repris par eux le 19/12/2026) ni avec les lots AB.
- W4 et W5 sont remplacés par les lots AB1 à AB4 (etude-abonnements/plan.json) ; ils sortent des lots.

| Lot | Titre | Pages avant | Pages après | Changements avant | Changements après |
|---|---|---|---|---|---|
| W1 | Déclinaisons, échéance et paiement des achats, commandes, remise de fidélité (parties 19 et 5) | 35 | 35 | 117 | 96 |
| W1b | Pages sœurs des écrans de W1, qui a ses 35 pages : nouvelle facture d’achat (E5.5), liste et fiche d’achat (E5.4, E5.6), prix de vente (E5.9) | 32 | 33 | 86 | 88 |
| W2 | Commandes (suite), factures répétées, logo et bon de livraison (parties 5, 6 et 7) | 32 | 32 | 141 | 114 |
| W3 | Indemnités kilométriques, aide publique et « Écrire à l’éditeur » (parties 10, 2b et 26, site public) | 33 | 33 | 80 | 68 |
| W6 | Écrans nouveaux de la caisse, des charges et de la remise de fidélité (parties 6, 10 et 19) | 9 | 9 | 50 | 36 |
| | **Total** | 141 | 142 | 474 | 402 |

Retirés :
- accord des données d’exemple entre pages : 3 changements (Z092, Z100, Z251).
- ligne de bande « Données fixes · … » qui ne fait que renvoyer aux données fixes (les données de l’écran restent dans nouveaux_ecrans et dans les textes de chaque état) : 13 changements (Z075, Z110, Z119, Z137, Z175, Z185, Z202, Z215, Z227, Z236, Z244, Z259, Z267).
  - Z092 : accord des produits d’un établissement entre pages (liste « Ajouter un produit » de N19.13 : produits de Paris 11e au lieu de ceux de Montreuil) ; aucun écran ne le montre faux.
  - Z100 : accord des ventes en attente entre pages (« En attente (2) » → « En attente (0) » sur N19.14 : les deux ventes sont celles de Montreuil).
  - Z251 : accord d’un compteur avec une autre page (« À valider par le cabinet 5 » → « 6 » sur N10.11 : la liste de l’écran ne montre que les indemnités kilométriques, la tuile compte toute la société).
- Pages sorties du plan, faute de changement restant : aucune.

Ajouté : Z332, « Validée le 24/11/2027 » → « Validée le 01/12/2027 » sur les deux fiches de ACH-MTR-2027-000092 (W1b : images-module-1d/images-module-05-E5.6-joindre-la-facture.html, déjà au lot, et images-module-1d/images-module-05-E5.6-fiche-achat-a-recevoir.html, ajoutée). La fiche montre sur le même écran « Date du bon de livraison 01/12/2027 » et « Validée le 24/11/2027 », alors qu’un achat « Facture à recevoir » se valide à la réception, sur le bon de livraison (achats-et-stock.md l. 28) : erreur visible sur un seul écran, qui reste (a-ajouter-au-plan-w.md).

Renvois mis à jour dans les changements gardés : « abonnements.md l. 33 » → « abonnements-formules.md l. 36 » (la ligne qui la remplace) ; « nouveau-piliqi.md l. 35 (zéro erreur, données d’exemple comprises) » → « nouveau-piliqi.md l. 41 (erreur visible sur un seul écran) » : sur un écran nouveau, ce qui reste de la page de départ et ne lui appartient pas se retire. Chaque changement a sa ligne de bande (« bande » dans plan.json). Pages dont l’écran ne change pas (F26.20, ligne de bande seule) : images gardées.

Portés de etude-abonnements/a-ajouter-ailleurs.md, partie 1 : QM140 (titre et option a : la Simple et l’Essentielle), la puce N5.13 des données fixes proposées W6 et C21 (partie 4).

## 1. Synthèse (étude du 15/12/2026, avant la réduction)

- **213 pages** en tout : 130 pages existantes à changer et 83 pages nouvelles.
- **39 écrans nouveaux** : 25 pour les fonctions QL et 14 pour les formules. Chaque état d’un écran est une page à part.
- **Pages existantes à changer** :
  - 81 pour les fonctions QL ;
  - 49 pour les formules, dont SP8, qui porte aussi QL3, QL4 et QL8.
  - Elles se répartissent ainsi : 65 pages de Claude, 52 pages à part existantes, 2 écrans du cabinet, 7 copies, 3 pages à part à créer et 1 page à part que crée la passe C.
  - Parmi elles, 52 pages sœurs (§ 13) : 32 « même ajout » du tri par script et 20 tranchées page par page qui changent.
- **331 changements distincts** (ids Z001 à Z331). Le même changement fait sur plusieurs pages garde le même id.
- **19 pages relues, qui ne changent pas** (partie 9).
- **15 questions**, QM140 à QM154. QM146 est tranché par la l. 34 de abonnements.md (« ne se fait dans aucune formule ») : rien ne se demande à l’éditeur. Le plan applique l’option a de chacune des 14 autres.
- **7 lignes de données fixes proposées**, W1, W1b et W2 à W6, dans `etude-w/donnees-fixes-proposees.md`.
- **Vérification** : `scripts/verifier_plan_w.py`, sortie `o-verifier-plan-w.txt`. Elle trouve 0 problème :
  - chaque texte d’avant est à l’écran aujourd’hui ;
  - chaque nom nouveau est libre ;
  - chaque ligne de règle citée existe et a été relue ;
  - chaque montant est recalculé en centimes ;
  - chaque couleur d’état suit le tableau.

| Lot | Titre | Pages changées | Pages nouvelles | Total |
|---|---|---|---|---|
| W1 | Déclinaisons, échéance et paiement des achats, commandes, remise de fidélité (parties 19 et 5) | 17 | 18 | 35 |
| W1b | Pages sœurs des écrans de W1, qui a ses 35 pages : nouvelle facture d’achat (E5.5), liste et fiche d’achat (E5.4, E5.6), prix de vente (E5.9) | 32 | 0 | 32 |
| W2 | Commandes (suite), factures répétées, logo et bon de livraison (parties 5, 6 et 7) | 5 | 27 | 32 |
| W3 | Indemnités kilométriques, aide publique et « Écrire à l’éditeur » (parties 10, 2b et 26, site public) | 21 | 12 | 33 |
| W4 | Formules : page « Abonnement », résiliation, changement de formule, limite de factures (partie 24) | 24 | 6 | 30 |
| W5 | Formules : paiement, réactivation, premières étapes, conditions, factures de PILIQI, e-mails, éditeur, SP8 (parties 24 et 25, site public) | 25 | 8 | 33 |
| W6 | Pages partagées avec les lots K, à revérifier après eux : factures, trésorerie, caisse, charges (parties 6, 10 et 19) | 6 | 12 | 18 |
| | **Total** | 130 | 83 | 213 |

**Ordre** :
1. la passe C du plan V ;
2. les lots K de l’étude des caisses ;
3. W1, W1b, W2, W3, W4, W5, puis W6.

Pourquoi cet ordre :
- Une page de départ se change avant l’écran nouveau qui part d’elle : dans un lot plus tôt, ou plus haut dans le même lot.
- W6 réunit les pages partagées avec les lots K. Elles portent « à revérifier après les lots K ».

## 2. Façons et porte des lots W

- **claude** : la page se corrige à sa place, et ses quatre images sont recapturées.
- **part** : la page d’origine de la maquette unique ne change pas. La correction va sur sa page à part existante de `images-module-1d/`.
- **part-a-creer** : 3 pages à part à créer (images-module-24-E24.9-conditions-generales-abonnement, images-module-24-E24.9-conditions-changent-prix, images-module-05-E5.9-prix-de-vente-lecture-seule). Leur bande commence par « Correction proposée ». Suivent les lignes de la bande de l’original, telles quelles, puis les nouvelles lignes.
- **part-passe-c** : la page à part que la passe C du plan V crée (E19.1-produits-lecture-seule). Elle se corrige à sa place, une fois créée : ses lignes de la passe C restent telles quelles, les nouvelles s’ajoutent à la fin.
- **cabinet** : un écran de l’espace du cabinet, modernisé à sa place.
- **copie** : la page se recopie après sa source, par script.
- **nouveau** :
  - La page se recopie depuis sa page de départ, puis change comme dit.
  - La première ligne de sa bande est « Nouvel écran · … ».
  - Chaque autre ligne de la bande dit un changement, avec sa règle.
  - L’en-tête change quand le compte qui regarde n’est pas celui de la page de départ (`ENTETES` de `donnees_plan_w.py`).
- **Bande** : les lignes `<aside class="annotation">` existantes ne changent jamais. Les nouvelles lignes s’ajoutent à la fin, sous les étiquettes « Changé », « Retiré », « Ajout » et « Données fixes ».

**Porte des lots W.** Elle se bâtit sur `etude-v/verif/porte-lot-v.py`. Il lui faut trois choses de plus :
1. **Une branche « nouveau »**, comme `etude-u/verif/porte-lot.py`. Une page absente du commit de base y est un écran nouveau du plan, de façon « nouveau » ou « part-a-creer », et non une erreur ; une page de façon « part-passe-c » se lit après la passe C. La porte V n’a pas cette branche.
2. **Le contrôle des pages de `site-public/`**, que `HORS` écarte aujourd’hui : SP8, SP10, SP14 et SP15.
3. **La présence de chaque texte cité dans une ligne « Ajout · »** : sur un écran nouveau, chacun des « textes de cet état ». Aujourd’hui, la porte V ne vérifie que les paires « avant » → « après ».

**Règle d’écriture.** Aucune ligne du plan ne met des guillemets « » dans d’autres guillemets, car `avant_fleches()` les lit mal. Quand un texte cité en contient, ils deviennent “ ”.

**Passe C du plan V.** Elle passe avant les lots W. Elle change des couleurs (contraste AA) sur environ 2 650 pages, ajoute une ligne à la fin de leur bande sans changer le texte des écrans, et crée cinq pages à part dans `images-module-1d/`.
- Le dessinateur part de chaque page telle qu’elle sera au moment du dessin : couleurs après la passe C, et changements des lots W plus tôt. Les couleurs dites dans ce plan sont des mots d’état (`etude-u/etats-et-couleurs.md`), jamais des valeurs de couleur.
- La ligne de bande de la passe C vient avant les lignes W, qui s’ajoutent à la fin.
- Si le dessinateur relit une page pendant l’écriture, il la relit ensuite, avant de capturer.
- Des cinq pages à part de la passe C (E5.1-liste-produits-lecture-seule, E6.11-paiement-lecture-seule, E10.2-charges-etablissement-ferme, E19.1-produits-lecture-seule, E19.10-bandeau-cession-en-cours), aucune n’est page de départ dans les lots W1 à W6, et quatre ne changent pas (vérifié le 15/12/2026). Le plan touche E19.1-produits et E6.11-paiement-titres-restaurant-et-bulle, d’autres pages. E19.1-produits-lecture-seule, page sœur de E19.1-produits (§ 13), se corrige dans le lot W1 une fois que la passe C l’a créée (façon part-passe-c) : elle reçoit la bascule « Grouper par modèle », sans « Nouveau modèle » (lecture seule).

## 3. Pages partagées avec les lots K

`etude-caisses/` n’a pas encore de `plan.json`. La liste des pages K est donc provisoire. C’est la réunion de deux listes :
- `scripts/liste_k.py` (118 pages, `o-liste-k-provisoire.txt`). Elle prend les erreurs « totaux » et « compteurs » de porte-V6, les pages de la l. 171 et les écrans E6.1, E6.2 et E10.1, avec leurs pages à part.
- `etude-caisses/plan-brut.json`, lu à 11:18 (93 pages, `o-k-plan-brut.txt`).

Dans le plan W, ces pages sont toutes au lot W6 et portent « à revérifier après les lots K » :
- `images-module-1d/images-module-06-E6.2-factures-nature-et-recherche.html` (part)
- `images-module-1d/images-module-10-E10.4-tresorerie.html` (part)
- `images-module-1d/images-module-10-E10.4-tresorerie-sans-releve.html` (part)
- `images-module-1d/images-module-06-E6.2-factures-liste-vide.html` (part)
- `images-module-1d/images-module-06-E6.2-factures-puces-transforme-et-cheque-impaye.html` (part)
- `images-module-1d/images-module-06-E6.2-factures-lecture-seule.html` (part)
- `images-module-19/N19.14-choix-de-la-declinaison-a-la-caisse-recherche.html` (nouveau)
- `images-module-19/N19.14-choix-de-la-declinaison-a-la-caisse.html` (nouveau)
- `images-module-19/N19.14-choix-de-la-declinaison-a-la-caisse-refus-sans-stock.html` (nouveau)
- `images-module-10/N10.7-tresorerie-semaines-a-venir-sans-releve.html` (nouveau)
- `images-module-10/N10.7-tresorerie-semaines-a-venir.html` (nouveau)
- `images-module-10/N10.7-tresorerie-semaines-a-venir-refus-compte.html` (nouveau)
- `images-module-10/N10.11-trajet-dans-les-charges-sans-trajet.html` (nouveau)
- `images-module-10/N10.11-trajet-dans-les-charges.html` (nouveau)
- `images-module-10/N10.11-trajet-dans-les-charges-refus-carte-grise.html` (nouveau)
- `images-module-06/N6.16-remise-de-fidelite-proposee-sous-le-seuil.html` (nouveau)
- `images-module-06/N6.16-remise-de-fidelite-proposee.html` (nouveau)
- `images-module-06/N6.16-remise-de-fidelite-proposee-vendeur.html` (nouveau)

Ce qui est au lot W6, et pourquoi :
- **E10.4 et E10.4-sans-releve**, par prudence : elles montrent les espèces des caisses (3 284 €), que les lots K peuvent changer.
- **N10.7**, qui part d’elles.
- **N19.14 et N6.16**, qui partent de la caisse E6.1.
- **N10.11**, qui part de E10.1.

Une fois le `plan.json` des caisses écrit, il faut refaire `liste_k.json` et relancer `verifier_plan_w.py`.

## 4. Contradictions, et comment chacune se règle

| # | Entre | Contradiction | Réglée par |
|---|---|---|---|
| C1 | Brouillon QL et pages d’aujourd’hui | `ecrans.md` disait « nouvelle page à part » pour 12 originaux. Ces pages à part existent toutes maintenant dans `images-module-1d/`. | façon « part » (consignes). |
| C2 | Brouillon QL et pages d’aujourd’hui | `ecrans.md` donnait à P15 la façon « claude », pour N. Roux. P15 est un original de la maquette unique, et sa page à part montre C. Ferrand, propriétaire de SAS Maison Ferrand. | la page à part de P15 reçoit la carte « Mes véhicules », vide. N10.9 (N. Roux) part de `images-module-2/P9-profil-membre`, le profil d’un membre d’un établissement (données fixes proposées W6). |
| C3 | Brouillon QL et pages d’aujourd’hui | `ecrans.md` disait que les pages de R26.1 dans `images-module-1d/` sont des pages à part. `pages-suivies.json` en fait des copies. | façon « copie », dans le même lot que leur source. |
| C4 | Brouillon QL et pages d’aujourd’hui | E6.2 : le brouillon voulait les onglets « Modèles répétés » et « À émettre (n) ». | QM150 a : un bouton seulement. |
| C5 | Brouillon QL et données fixes | E5.4 : le brouillon voulait une colonne « Échéance · Payée le », qui contredirait la l. 178. | QM149 a : pas de colonne. E5.4 n’a pas d’onglets : « Commandes » y est un bouton. |
| C6 | Brouillon QL et données fixes | N10.5 : le brouillon voulait une proposition contre un achat, mais aucune opération ne paie un achat des données fixes. | QM148 a : N10.5 ne change pas. |
| C7 | Brouillon QL et règle | N10.7 : dans le brouillon, un administrateur d’une sélection voyait « Montants des seuls établissements de votre portée ». Or isolation-espace-de-la-societe.md l. 51 ne lui ouvre jamais la banque, et donc pas la « Trésorerie ». | par la règle : la page de refus de ecrans.md l. 71, vue par C. Lemoine. |
| C8 | Brouillon QL et pages d’aujourd’hui | N10.7 : le brouillon partait de 201 774,00 € (l. 178). Onze pages écrivent 198 490,13 € en banque. | QM147 a. |
| C9 | Brouillon QL et données | N5.11 : le refus du brouillon était vu par un observateur, mais Montreuil n’en a pas. | R. Diallo, vendeur, sans « Factures d’achat : voir », reçoit « Cette page n’est pas ouverte à votre compte. » (ecrans.md l. 71). |
| C10 | Brouillon QL et données | N5.12 : le refus du brouillon portait sur un fournisseur archivé, mais aucun ne l’est dans les données. | le refus devient le fournisseur non choisi, « Choisissez le fournisseur de la commande. ». Aucune donnée n’est inventée. |
| C11 | Brouillon QL et règle | N5.13 : le brouillon voulait une phrase qui dit la formule, sur un écran d’établissement. abonnements.md l. 48 ne le permet pas. | QM140 a. |
| C12 | Brouillon QL | N4.8 était annoncé libre, mais aucun écran ne l’utilise. | il n’est pas pris. |
| C13 | Brouillon QL et règle | Le brouillon citait achats-et-stock.md l. 31 et l. 32 pour le champ du bon de commande. Ces lignes parlent des documents joints. | seule l. 117 fonde le champ « N° du bon de commande ». |
| C14 | Brouillon des formules et règle | `etude-formules.md` § 9 mettait l’API dans la Complète. abonnements.md l. 35 dit qu’aucune formule n’a d’API. | par la règle : aucune page ne nomme l’API (contrôle « api »). |
| C15 | Brouillon des formules et données | Le brouillon parlait d’une « Boutique du port », inconnue de m01.js. | QM141 a : SARL Hôtel des Tilleuls. |
| C16 | Brouillon des formules et pages d’aujourd’hui | SP1 et SP8 montrent déjà les trois formules. | SP1 est seulement relue. SP8 ne reçoit que ce que QL ajoute. |
| C17 | Brouillon des formules et règle | E24.1 : le brouillon y voulait le bouton « Changer de formule ». abonnements.md l. 44 dit ce que montre l’écran, sans ce bouton. | l’écran nomme la formule ; on en change depuis « Abonnement » (l. 31). |
| C18 | Brouillon des formules et pages d’aujourd’hui | E24.9-conditions-changent-prix est vue par C. Ferrand (SAS Maison Ferrand), pas par S. Haddad. | SAS Maison Ferrand est dans la Complète (W1). |
| C19 | Brouillon des formules et pages d’aujourd’hui | Les 62 pages du brouillon se relisent toutes, et la recherche sur toute la maquette en trouve d’autres (`o-recherche-formules.txt`, `o-pages-formules-sort.txt`). | N25.4-fiche-societe-validee-abonnement s’ajoute. Les autres trouvailles sont du bruit : un livre par établissement, 58,80 € de CB Emballages Express, menus. |
| C20 | Règle et règle | abonnements.md l. 33 met encore « Lien ouvert le … » dans chaque formule ; la l. 34 dit qu’il ne se fait pas. | QM146 : tranché par la l. 34, sans rien demander à l’éditeur ; rien ne se dessine. |
| C21 | QL et formules | QL3 (semaines à venir), QL4 (quantités proposées) et QL8 (fidélité) ne sont que dans l’Étendue et la Complète (abonnements-formules.md l. 36, qui remplace abonnements.md l. 33). | par la règle et la l. 188 : SAS Mobile Express est dans la Complète, donc ses écrans QL valent. L’état Simple ou Essentielle de N5.13 est illustratif (QM140). N24.10-descendre (W4) est abandonnée : ce qui se coupe en baissant se lit dans AB1, N24.10-changer-votre-formule-sous-la-complete. |
| C22 | QL et formules | SP8 : les fonctions QL de chaque formule doivent suivre la l. 33. | SP8 : carte Étendue, tableau ligne par ligne, et « Dans chaque formule ». |
| C23 | Données et pages | L’en-tête N24.1 de SAS Atelier Morel donne « Début 11/01/2027 ». Or m01.js, avec `age: 335`, donne le 02/01/2027. | QM152 a : les pages font foi (11/01/2027, jour du lien avec Cabinet Exemple) ; W1 renvoie à QM152 sans autre date ; aucune page ne change, et l’écart avec m01.js se signale à l’éditeur. |

## 5. Écrans nouveaux

Les numéros ont été vérifiés libres le 15/12/2026, dans tous les dossiers, y compris 1c et 1d. N24.1 et N24.6 sont des écrans existants qui reçoivent des états nouveaux ; N24.10, N24.11, N24.12 et EM24.13 à EM24.15 sont libres.

Pour chaque écran, les pages sont décrites à 1 280 px. « Téléphone » dit sa mise en page à 390 px, capturée pour chaque page d’état.

### N19.11 · produits-groupes-par-modele (W1)

- Dossier : `images-module-19` ; page de départ : `images-module-1d/images-module-19-E19.1-produits.html`
- Compte : K. Benali · Responsable de l’établissement · Paris 11e · Oberkampf (SAS Mobile Express)
- En-tête : en-tête du panneau de Paris 11e · Oberkampf : avatar « KB », « K. Benali », « Responsable de l’établissement », sélecteur « PA » « Paris 11e · Oberkampf », « MOBILE EXPRESS · PAR » (m01.js l. 127 ; donnees-fixes-des-images.md l. 156) ; menu du responsable d’un établissement de SAS Mobile Express, celui de images-module-1d/images-module-06-E6.2-factures-nature-et-recherche.html
- Ce qui se montre : « Produits » de Paris 11e · Oberkampf, bascule « Grouper par modèle » ouverte
- Règles : catalogue.md l. 51 et l. 52 ; demandes-repetees.md l. 34 ; données : donnees-fixes-des-images.md l. 177
- **N19.11-produits-groupes-par-modele-vide.html** (vide, vu par H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express ; m01.js l. 125 ; la page de départ telle quelle : Montreuil n’a aucun modèle)) : « Grouper par modèle » ; « Aucun modèle dans cet établissement : la liste reste celle des fiches. » ; « Nouveau modèle »
- **N19.11-produits-groupes-par-modele.html** (rempli) : « Grouper par modèle » ; « Coque cuir iPhone 15 » ; « CCU-IP15 » ; « 3 déclinaisons » ; « 13 en stock » ; « Noir » ; « CCU-IP15-NOI » ; « 6 » ; « Marron » ; « CCU-IP15-MAR » ; « 4 » ; « Bleu » ; « CCU-IP15-BLE » ; « 3 » ; « 29,90 € »
- **N19.11-produits-groupes-par-modele-refus-deja-dans-le-modele.html** (refus) : « Rattacher à un modèle » ; « Ce modèle a déjà une déclinaison Noir. »
- Téléphone : le modèle en carte (nom, nombre de déclinaisons, stock), ses déclinaisons dessous

### N19.12 · fiche-modele (W1)

- Dossier : `images-module-19` ; page de départ : `images-module-19/N19.2-fiche-comptage-brouillon.html`
- Compte : K. Benali · Responsable de l’établissement · Paris 11e · Oberkampf (SAS Mobile Express)
- En-tête : en-tête du panneau de Paris 11e · Oberkampf : avatar « KB », « K. Benali », « Responsable de l’établissement », sélecteur « PA » « Paris 11e · Oberkampf », « MOBILE EXPRESS · PAR » (m01.js l. 127 ; donnees-fixes-des-images.md l. 156) ; menu du responsable d’un établissement de SAS Mobile Express, celui de images-module-1d/images-module-06-E6.2-factures-nature-et-recherche.html
- Ce qui se montre : fiche du modèle « Coque cuir iPhone 15 » et sa grille taille × couleur
- Règles : catalogue.md l. 52 ; CLAUDE.md, « Rappels » (un produit suivi naît d’un achat, d’un inventaire d’ouverture ou du livre de police) ; demandes-repetees.md l. 34 ; données : donnees-fixes-des-images.md l. 177
- **N19.12-fiche-modele-vide.html** (vide) : « Nouveau modèle » ; « Les déclinaisons naissent d’un achat, d’un inventaire d’ouverture ou du livre de police. »
- **N19.12-fiche-modele.html** (rempli) : « Coque cuir iPhone 15 » ; « Protection » ; « Sans taille » ; « Noir 6 » ; « Marron 4 » ; « Bleu 3 » ; « Seuil d’alerte 1 » ; « Détacher » ; « Archiver le modèle »
- **N19.12-fiche-modele-detacher.html** (refus) : « Détacher CCU-IP15-BLE de ce modèle ? » ; « La fiche, ses documents et son stock ne changent pas. » ; « Annuler » ; « Détacher »
- Téléphone : la grille devient une liste, une ligne par case

### N19.13 · saisie-en-grille-achat (W1)

- Dossier : `images-module-19` ; page de départ : `images-module-1d/images-module-05-E5.5-totaux-par-taux.html`
- Compte : K. Benali · Responsable de l’établissement · Paris 11e · Oberkampf (SAS Mobile Express)
- En-tête : en-tête du panneau de Paris 11e · Oberkampf : avatar « KB », « K. Benali », « Responsable de l’établissement », sélecteur « PA » « Paris 11e · Oberkampf », « MOBILE EXPRESS · PAR » (m01.js l. 127 ; donnees-fixes-des-images.md l. 156) ; menu du responsable d’un établissement de SAS Mobile Express, celui de images-module-1d/images-module-06-E6.2-factures-nature-et-recherche.html
- Ce qui se montre : saisie en grille dans « Nouvelle facture d’achat » de Paris 11e, pas encore enregistrée
- Règles : catalogue.md l. 52 ; achats-et-stock.md l. 117 (rien) ; CLAUDE.md, « Rappels » ; données : donnees-fixes-des-images.md l. 177
- **N19.13-saisie-en-grille-achat-vide.html** (vide) : « Saisir en grille » ; « Coque cuir iPhone 15 » ; « Noir » ; « Marron » ; « Bleu »
- **N19.13-saisie-en-grille-achat.html** (rempli) : « Accessoires Pro Distribution » ; « Noir 4 » ; « Marron 2 » ; « Bleu 6 » ; « PU HT 11,20 € » ; « 3 lignes »
- **N19.13-saisie-en-grille-achat-refus-quantite.html** (refus) : « La quantité est un nombre entier. »
- Téléphone : une ligne par case remplie

### N19.14 · choix-de-la-declinaison-a-la-caisse (W6, à revérifier après les lots K)

- Dossier : `images-module-19` ; page de départ : `images-module-1d/images-module-06-E6.1-caisse-remise-et-attente.html`
- Compte : K. Benali · Responsable de l’établissement · Paris 11e · Oberkampf (SAS Mobile Express)
- En-tête : en-tête du panneau de Paris 11e · Oberkampf : avatar « KB », « K. Benali », « Responsable de l’établissement », sélecteur « PA » « Paris 11e · Oberkampf », « MOBILE EXPRESS · PAR » (m01.js l. 127 ; donnees-fixes-des-images.md l. 156) ; menu du responsable d’un établissement de SAS Mobile Express, celui de images-module-1d/images-module-06-E6.2-factures-nature-et-recherche.html
- Ce qui se montre : choix de la déclinaison à la caisse de Paris 11e · Oberkampf, panier pas encore encaissé
- Règles : catalogue.md l. 52 ; données : donnees-fixes-des-images.md l. 177
- **N19.14-choix-de-la-declinaison-a-la-caisse-recherche.html** (vide) : « coque cuir » ; « Coque cuir iPhone 15 » ; « 3 déclinaisons »
- **N19.14-choix-de-la-declinaison-a-la-caisse.html** (rempli) : « Coque cuir iPhone 15 » ; « Noir · 6 » ; « Marron · 4 » ; « Bleu · 3 » ; « Marron » ; « 29,90 € »
- **N19.14-choix-de-la-declinaison-a-la-caisse-refus-sans-stock.html** (refus) : « Plus de stock pour cette déclinaison dans l’établissement. »
- Téléphone : la fenêtre prend tout l’écran

### N5.10 · noter-le-paiement (W1)

- Dossier : `images-module-05` ; page de départ : `images-module-1d/images-module-05-E5.6-fiche-achat.html`
- Compte : H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express)
- Ce qui se montre : fenêtre « Noter le paiement » de la fiche de ACH-MTR-2027-000088
- Règles : comptabilite.md l. 94 ; prix-et-tva-des-achats.md l. 22 (« Noter le paiement » : date, puis virement, prélèvement, chèque ou carte, jamais espèces) ; caisse-et-clotures.md l. 27 (le comptage ne sort aucune espèce pour un achat) ; données : donnees-fixes-des-images.md l. 179
- **N5.10-noter-le-paiement-vide.html** (vide) : « Noter le paiement » ; « Restant à payer 864,76 € » ; « Date du paiement » ; « Mode » ; « Virement » ; « Prélèvement » ; « Chèque » ; « Carte »
- **N5.10-noter-le-paiement.html** (rempli) : « 03/12/2027 » ; « Virement » ; « Une fois noté, l’achat est payé le 03/12/2027, sort des achats à payer et reste proposé à la banque, qui confirmera le paiement. Vous pouvez le retirer tant qu’aucune opération ne l’a confirmé. » ; « Annuler » ; « Noter le paiement »
- **N5.10-noter-le-paiement-refus-date.html** (refus) : « La date du paiement ne peut pas être après aujourd’hui. »
- Téléphone : la fenêtre prend tout l’écran

### N5.11 · commandes (W1)

- Dossier : `images-module-05` ; page de départ : `images-module-1d/images-module-05-E5.4-liste-achats.html`
- Compte : H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express)
- Ce qui se montre : liste « Commandes » de Montreuil, ouverte depuis « Factures d’achat »
- Règles : achats-et-stock.md l. 117 ; abonnements.md l. 33 ; ecrans.md l. 71 (refus : R. Diallo, vendeur, sans « Factures d’achat : voir ») ; données : donnees-fixes-des-images.md l. 180
- **N5.11-commandes-vide.html** (vide) : « Commandes » ; « Aucune commande » ; « Nouvelle commande »
- **N5.11-commandes.html** (rempli) : « BC-MTR-2027-000001 » ; « Caisse Pro Solutions » ; « 03/12/2027 » ; « Envoyée » ; « Affichage de 1 à 1 sur 1 »
- **N5.11-commandes-refus-vendeur.html** (refus, vu par R. Diallo · Vendeur · Montreuil · Croix-de-Chavaux (SAS Mobile Express ; m01.js l. 129 ; un vendeur n’a pas « Factures d’achat : voir »)) : « Cette page n’est pas ouverte à votre compte. »
- Pastilles : « Envoyée » en bleu
- Téléphone : chaque commande en carte

### N5.12 · nouvelle-commande (W1)

- Dossier : `images-module-05` ; page de départ : `images-module-1d/images-module-05-E5.5-totaux-par-taux.html`
- Compte : H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express)
- Ce qui se montre : « Nouvelle commande » de Montreuil, brouillon sans numéro
- Règles : achats-et-stock.md l. 117 ; demandes-repetees.md l. 34 ; données : donnees-fixes-des-images.md l. 180
- **N5.12-nouvelle-commande-vide.html** (vide) : « Nouvelle commande » ; « Fournisseur * » ; « Proposer depuis le stock bas »
- **N5.12-nouvelle-commande.html** (rempli) : « Caisse Pro Solutions » ; « Carte microSD 128 Go » ; « SD-128 » ; « 28 » ; « PU HT indicatif » ; « Enregistrer le brouillon » ; « Envoyer la commande »
- **N5.12-nouvelle-commande-refus-sans-fournisseur.html** (refus) : « Choisissez le fournisseur de la commande. »
- Téléphone : une colonne

### N5.13 · proposer-depuis-le-stock-bas (W2)

- Dossier : `images-module-05` ; page de départ : `images-module-1d/images-module-05-E5.5-totaux-par-taux.html`
- Compte : H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express)
- Ce qui se montre : fenêtre « Proposer depuis le stock bas » de la commande à Caisse Pro Solutions
- Règles : achats-et-stock.md l. 117 ; abonnements-formules.md l. 24 et l. 36 (QM140) ; données : donnees-fixes-des-images.md l. 180 et l. 188
- **N5.13-proposer-depuis-le-stock-bas-vide.html** (vide) : « Aucun produit de ce fournisseur n’est sous son seuil. »
- **N5.13-proposer-depuis-le-stock-bas.html** (rempli) : « SD-128 » ; « Ventes des 28 jours 26 » ; « Seuil 3 » ; « Stock 1 » ; « Commandé 0 » ; « Proposé 28 » ; « Ajouter à la commande »
- **N5.13-proposer-depuis-le-stock-bas-formule-legere.html** (refus (Simple ou Essentielle) ; règles : achats-et-stock.md l. 117 ; abonnements-formules.md l. 24, l. 36 et l. 42 (QM140, QM181)) : « Nouvelle commande » ; « Caisse Pro Solutions »
- Téléphone : une ligne par produit

### N5.14 · commande (W2)

- Dossier : `images-module-05` ; page de départ : `images-module-1d/images-module-05-E5.6-fiche-achat.html`
- Compte : H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express)
- Ce qui se montre : fiche de la commande BC-MTR-2027-000001, son envoi et son PDF
- Règles : achats-et-stock.md l. 117 ; données : donnees-fixes-des-images.md l. 180
- **N5.14-commande-brouillon.html** (vide) : « Brouillon » ; « Envoyer la commande »
- **N5.14-commande.html** (rempli) : « BC-MTR-2027-000001 » ; « Envoyée » ; « Envoyée le 03/12/2027 à 16:05 » ; « factures@caisseprosolut.example » ; « Télécharger le PDF » ; « Annuler la commande » ; « Reçu 0 sur 28 »
- **N5.14-commande-refus-annuler.html** (refus) : « Une commande reçue en partie ne s’annule plus. »
- Pastilles : « Brouillon » en neutre ; « Envoyée » en bleu
- Téléphone : une colonne

### N5.15 · reprendre-une-commande (W2)

- Dossier : `images-module-05` ; page de départ : `images-module-1d/images-module-05-E5.5-totaux-par-taux.html`
- Compte : H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express)
- Ce qui se montre : « Reprendre une commande » dans une nouvelle facture d’achat de Caisse Pro Solutions, pas encore enregistrée
- Règles : achats-et-stock.md l. 117 ; données : donnees-fixes-des-images.md l. 180
- **N5.15-reprendre-une-commande-vide.html** (vide) : « Aucune commande envoyée de ce fournisseur. »
- **N5.15-reprendre-une-commande.html** (rempli) : « Reprendre une commande » ; « BC-MTR-2027-000001 » ; « N° du bon de commande » ; « SD-128 » ; « 28 »
- **N5.15-reprendre-une-commande-quantite-au-dessus.html** (refus) : « Plus que la quantité commandée (28) : vérifiez la livraison. »
- Téléphone : une ligne par produit

### N10.7 · tresorerie-semaines-a-venir (W6, à revérifier après les lots K)

- Dossier : `images-module-10` ; page de départ : `images-module-1d/images-module-10-E10.4-tresorerie.html`
- Compte : S. Haddad · Propriétaire · SAS Mobile Express
- Ce qui se montre : onglet « Semaines à venir » de la « Trésorerie » de SAS Mobile Express
- Règles : comptabilite.md l. 105 et l. 106 ; abonnements.md l. 33 ; developpement.md l. 37 ; isolation-espace-de-la-societe.md l. 51 ; ecrans.md l. 71 ; données : donnees-fixes-des-images.md l. 178, précisée par la ligne proposée W3 (QM147)
- **N10.7-tresorerie-semaines-a-venir-sans-releve.html** (vide) : « Semaines à venir » ; « Importez un relevé pour voir les semaines à venir. » ; « Importer un relevé »
- **N10.7-tresorerie-semaines-a-venir.html** (rempli) : « Semaines à venir » ; « Départ 201 774,13 € » ; « du 29/11 au 05/12/2027 » ; « 2 310,00 € » ; « dont 1 353,20 € en retard » ; « 4 212,60 € » ; « dont 1 160,40 € en retard » ; « 199 871,53 € » ; « du 06/12 au 12/12/2027 » ; « 3 450,00 € » ; « 6 480,00 € » ; « 196 841,53 € » ; « du 13/12 au 19/12/2027 » ; « 1 980,00 € » ; « 6 854,20 € » ; « 191 967,33 € » ; « du 20/12 au 26/12/2027 » ; « 10 922,73 € » ; « 181 044,60 € » ; « du 27/12/2027 au 02/01/2028 » ; « 1 953,00 € » ; « 2 960,00 € » ; « 180 037,60 € » ; « du 21/02 au 27/02/2028 » ; « Aucun montant saisi à la main : seulement ce que PILIQI tient. »
- **N10.7-tresorerie-semaines-a-venir-refus-compte.html** (refus, vu par C. Lemoine · Administrateur d’une sélection (Paris 11e · Oberkampf, Montreuil · Croix-de-Chavaux) · SAS Mobile Express (donnees-fixes-des-images.md l. 57 ; isolation-espace-de-la-societe.md l. 51 : jamais la banque pour un administrateur d’une sélection)) : « Cette page n’est pas ouverte à votre compte. »
- Téléphone : une carte par semaine

### N6.13 · modeles-repetes (W2)

- Dossier : `images-module-06` ; page de départ : `images-module-08/N8.7-contrats-de-location.html`
- Compte : K. Benali · Responsable de l’établissement · Paris 11e · Oberkampf (SAS Mobile Express)
- En-tête : en-tête du panneau de Paris 11e · Oberkampf : avatar « KB », « K. Benali », « Responsable de l’établissement », sélecteur « PA » « Paris 11e · Oberkampf », « MOBILE EXPRESS · PAR » (m01.js l. 127 ; donnees-fixes-des-images.md l. 156) ; menu du responsable d’un établissement de SAS Mobile Express, celui de images-module-1d/images-module-06-E6.2-factures-nature-et-recherche.html
- Ce qui se montre : liste « Modèles répétés » de Paris 11e · Oberkampf, ouverte depuis « Factures »
- Règles : documents-de-vente.md l. 115 à l. 120 ; tableau-de-bord.md l. 22 ; hebergement-chantiers-location.md l. 114 ; outillage.md l. 64 ; données : donnees-fixes-des-images.md l. 175 et l. 176
- **N6.13-modeles-repetes-vide.html** (vide) : « Modèles répétés » ; « Aucun modèle répété » ; « Nouveau modèle »
- **N6.13-modeles-repetes.html** (rempli) : « SAS Nettoyage Pro Est » ; « Actif » ; « Mensuel, le 3 » ; « Prochaine date 03/01/2028 » ; « 94,80 € » ; « SARL Café Oberkampf » ; « À revoir : le client est archivé » ; « À émettre (1) » ; « Affichage de 1 à 2 sur 2 »
- **N6.13-modeles-repetes-vendeur.html** (refus, vu par A. Morin · Vendeur · Paris 11e · Oberkampf (SAS Mobile Express ; m01.js l. 128 ; donnees-fixes-des-images.md l. 176)) : « Aucun modèle répété »
- Pastilles : « Actif » en vert ; « À revoir » en orange
- Téléphone : chaque modèle en carte

### N6.14 · modele-repete (W2)

- Dossier : `images-module-06` ; page de départ : `images-module-08/N8.8-contrat-de-location.html`
- Compte : K. Benali · Responsable de l’établissement · Paris 11e · Oberkampf (SAS Mobile Express)
- En-tête : en-tête du panneau de Paris 11e · Oberkampf : avatar « KB », « K. Benali », « Responsable de l’établissement », sélecteur « PA » « Paris 11e · Oberkampf », « MOBILE EXPRESS · PAR » (m01.js l. 127 ; donnees-fixes-des-images.md l. 156) ; menu du responsable d’un établissement de SAS Mobile Express, celui de images-module-1d/images-module-06-E6.2-factures-nature-et-recherche.html
- Ce qui se montre : création et fiche du modèle répété de SAS Nettoyage Pro Est
- Règles : documents-de-vente.md l. 115 à l. 120, l. 25 et l. 39 ; prix-et-tva.md l. 65 ; demandes-repetees.md l. 34 ; données : donnees-fixes-des-images.md l. 175
- **N6.14-modele-repete-nouveau.html** (vide) : « Nouveau modèle » ; « Client * » ; « Le client comptoir ne peut pas avoir de modèle répété. »
- **N6.14-modele-repete.html** (rempli) : « SAS Nettoyage Pro Est » ; « Actif » ; « Entretien de la flotte de téléphones (forfait mensuel) » ; « 94,80 € » ; « Mensuel » ; « Le 3 » ; « À échoir » ; « Depuis le 03/11/2027 » ; « Sans fin » ; « FAC-PAR-2027-000303 » ; « du 03/11/2027 au 02/12/2027 » ; « Suspendre » ; « Arrêter »
- **N6.14-modele-repete-refus-prix.html** (refus, vu par A. Morin · Vendeur · Paris 11e · Oberkampf (SAS Mobile Express ; donnees-fixes-des-images.md l. 176)) : « Seul un compte autorisé à accorder des remises peut fixer ce prix. »
- Pastilles : « Actif » en vert
- Téléphone : formulaire en une colonne

### N6.15 · a-emettre (W2)

- Dossier : `images-module-06` ; page de départ : `images-module-08/N8.7-contrats-de-location.html`
- Compte : K. Benali · Responsable de l’établissement · Paris 11e · Oberkampf (SAS Mobile Express)
- En-tête : en-tête du panneau de Paris 11e · Oberkampf : avatar « KB », « K. Benali », « Responsable de l’établissement », sélecteur « PA » « Paris 11e · Oberkampf », « MOBILE EXPRESS · PAR » (m01.js l. 127 ; donnees-fixes-des-images.md l. 156) ; menu du responsable d’un établissement de SAS Mobile Express, celui de images-module-1d/images-module-06-E6.2-factures-nature-et-recherche.html
- Ce qui se montre : liste « À émettre » des brouillons préparés par les modèles de Paris 11e
- Règles : documents-de-vente.md l. 120 et l. 25 ; tableau-de-bord.md l. 20 ; demandes-repetees.md l. 34 ; données : donnees-fixes-des-images.md l. 175
- **N6.15-a-emettre-vide.html** (vide) : « Aucun brouillon à émettre »
- **N6.15-a-emettre.html** (rempli) : « SAS Nettoyage Pro Est » ; « du 03/12/2027 au 02/01/2028 » ; « 94,80 € » ; « Préparé le 03/12/2027 » ; « Émettre la sélection »
- **N6.15-a-emettre-refus-prix-fixe.html** (refus, vu par A. Morin · Vendeur · Paris 11e · Oberkampf (SAS Mobile Express ; donnees-fixes-des-images.md l. 176)) : « À émettre par un compte autorisé à accorder des remises »
- Téléphone : cartes, bouton en bas

### N7.10 · logo (W2)

- Dossier : `images-module-07` ; page de départ : `images-module-1d/images-module-07-E7.4-factures-et-devis-validite-et-conditions.html`
- Compte : H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express)
- Ce qui se montre : fenêtre « Logo » des paramètres « Factures et devis » de Montreuil
- Règles : documents-de-vente.md l. 61 et l. 62 ; emails-audit-fichiers.md l. 86 ; demandes-repetees.md l. 34 ; données : donnees-fixes-des-images.md l. 181
- **N7.10-logo-vide.html** (vide) : « Aucun logo » ; « Déposer un logo » ; « PNG ou JPEG, 1 Mo au plus »
- **N7.10-logo.html** (rempli) : « logo-mobile-express.png » ; « 600 × 180 px » ; « 24 Ko » ; « Remplacer » ; « Retirer » ; « Vaut pour les documents émis à partir de maintenant. »
- **N7.10-logo-refus-svg.html** (refus) : « logo-mobile-express.svg » ; « Ce fichier n’est pas un PNG ou un JPEG : il n’a pas été envoyé. »
- Téléphone : la fenêtre prend tout l’écran

### N7.11 · apercu-du-pdf-avec-le-logo (W2)

- Dossier : `images-module-07` ; page de départ : `images-module-26/N26.6-impression-fiche-d-une-facture.html`
- Compte : H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express)
- Ce qui se montre : aperçu d’un document d’exemple avec le logo de Montreuil
- Règles : documents-de-vente.md l. 61 et l. 62 ; devis.md l. 39 ; données : donnees-fixes-des-images.md l. 181
- **N7.11-apercu-du-pdf-avec-le-logo-sans-logo.html** (vide) : « Exemple » ; « Montreuil · Croix-de-Chavaux »
- **N7.11-apercu-du-pdf-avec-le-logo.html** (rempli) : « Exemple » ; « logo-mobile-express.png » ; « Montreuil · Croix-de-Chavaux »
- Téléphone : aperçu réduit

### N7.12 · imprimer-un-bon-de-livraison (W2)

- Dossier : `images-module-07` ; page de départ : `images-module-19/N19.8-etiquettes-de-prix.html`
- Compte : H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express)
- Ce qui se montre : fenêtre « Imprimer un bon de livraison » de FAC-MTR-2027-000394
- Règles : documents-de-vente.md l. 129 et l. 19 ; ecrans.md l. 71 (point 8 du protocole : sans appel au serveur) ; données : donnees-fixes-des-images.md l. 184
- **N7.12-imprimer-un-bon-de-livraison-sans-bien.html** (vide) : « Ce document ne porte aucun bien : pas de bon de livraison. »
- **N7.12-imprimer-un-bon-de-livraison.html** (rempli) : « FAC-MTR-2027-000394 » ; « Câble USB-C 1 m » ; « 10 » ; « Coque silicone iPhone 15 » ; « 8 » ; « Imprimer »
- **N7.12-imprimer-un-bon-de-livraison-refus-quantite.html** (refus) : « Au plus 10, la quantité de la facture »
- Téléphone : liste

### N7.13 · bon-de-livraison-imprime (W2)

- Dossier : `images-module-07` ; page de départ : `images-module-26/N26.6-impression-fiche-d-une-facture.html`
- Compte : H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express)
- Ce qui se montre : bon de livraison imprimé (aperçu du navigateur)
- Règles : documents-de-vente.md l. 129 et l. 19 ; données : donnees-fixes-des-images.md l. 184
- **N7.13-bon-de-livraison-imprime.html** (rempli) : « Bon de livraison » ; « SAS Nettoyage Pro Est » ; « 34 rue du Commerce, 93100 Montreuil » ; « Facture FAC-MTR-2027-000394 du 19/11/2027 » ; « Câble USB-C 1 m » ; « Coque silicone iPhone 15 » ; « Reçu le » ; « Nom » ; « Signature »
- Téléphone : aperçu réduit

### N10.8 · ajouter-un-trajet (W3)

- Dossier : `images-module-10` ; page de départ : `images-module-10/N10.4-deposer-une-note.html`
- Compte : N. Roux · Vendeur · Montreuil · Croix-de-Chavaux (SAS Mobile Express)
- En-tête : en-tête et menu de N. Roux, vendeur de Montreuil · Croix-de-Chavaux, ceux de images-module-10/N10.4-mes-notes-de-frais.html (donnees-fixes-des-images.md l. 189)
- Ce qui se montre : « Ajouter un trajet » de N. Roux
- Règles : charges-et-tva.md l. 50 à l. 54 ; outillage.md l. 61 ; données : donnees-fixes-des-images.md l. 182, l. 183 et l. 189
- **N10.8-ajouter-un-trajet-premier-trajet.html** (vide) : « Ajouter un trajet » ; « Kilomètres déjà indemnisés cette année hors de PILIQI »
- **N10.8-ajouter-un-trajet.html** (rempli) : « 02/12/2027 » ; « Montreuil » ; « Reims » ; « Aller et retour » ; « 320 km » ; « Peugeot 208 · 5 CV · GE-418-KT » ; « Estimation 170,04 € » ; « calculée à la validation »
- **N10.8-ajouter-un-trajet-refus-kilometres.html** (refus) : « Les kilomètres sont un nombre entier, au moins 1. »
- Téléphone : une colonne

### N10.9 · mes-vehicules (W3)

- Dossier : `images-module-10` ; page de départ : `images-module-2/P9-profil-membre.html`
- Compte : N. Roux · Vendeur · Montreuil · Croix-de-Chavaux (SAS Mobile Express)
- En-tête : en-tête et menu de N. Roux, vendeur de Montreuil · Croix-de-Chavaux, ceux de images-module-10/N10.4-mes-notes-de-frais.html (donnees-fixes-des-images.md l. 189)
- Ce qui se montre : « Mes véhicules » dans le profil de N. Roux
- Règles : charges-et-tva.md l. 51 ; connexion-et-securite.md l. 61 ; emails-audit-fichiers.md l. 87 et l. 98 ; données : donnees-fixes-des-images.md l. 182
- **N10.9-mes-vehicules-vide.html** (vide) : « Mes véhicules » ; « Aucun véhicule » ; « Ajouter un véhicule »
- **N10.9-mes-vehicules.html** (rempli) : « Peugeot 208 » ; « Automobile » ; « 5 CV » ; « Non électrique » ; « GE-418-KT » ; « carte-grise-208.pdf » ; « Remplacer »
- **N10.9-mes-vehicules-refus-format.html** (refus) : « carte-grise-208.docx » ; « Ce fichier n’est pas un PDF, un JPEG, un PNG ou une photo d’iPhone : il n’a pas été envoyé. »
- Téléphone : carte

### N10.10 · etat-annuel-des-trajets (W3)

- Dossier : `images-module-10` ; page de départ : `images-module-10/N10.4-mes-notes-de-frais.html`
- Compte : N. Roux · Vendeur · Montreuil · Croix-de-Chavaux (SAS Mobile Express)
- En-tête : en-tête et menu de N. Roux, vendeur de Montreuil · Croix-de-Chavaux, ceux de images-module-10/N10.4-mes-notes-de-frais.html (donnees-fixes-des-images.md l. 189)
- Ce qui se montre : « État annuel des trajets » 2027 de N. Roux pour GE-418-KT
- Règles : charges-et-tva.md l. 53 et l. 54 ; données : donnees-fixes-des-images.md l. 182 et l. 183
- **N10.10-etat-annuel-des-trajets-sans-trajet.html** (vide) : « 2027 » ; « GE-418-KT » ; « 4 800 km indemnisés hors de PILIQI » ; « Aucun trajet dans PILIQI »
- **N10.10-etat-annuel-des-trajets.html** (rempli) : « 2027 » ; « GE-418-KT » ; « 4 800 km indemnisés hors de PILIQI » ; « 320 km » ; « 170,04 € » ; « 5 120 km » ; « 3 222,84 € » ; « Écart 0,00 € » ; « Le barème des kilomètres de 2027 se publie au printemps 2028 ; d’ici là, l’écart se lit au dernier barème publié. »
- Téléphone : tableau en cartes

### N10.11 · trajet-dans-les-charges (W6, à revérifier après les lots K)

- Dossier : `images-module-10` ; page de départ : `images-module-1d/images-module-10-E10.1-charges-entete-et-tva-du-mois.html`
- Compte : S. Haddad · Propriétaire · SAS Mobile Express
- Ce qui se montre : le trajet de N. Roux dans « Charges » de la société
- Règles : charges-et-tva.md l. 22, l. 46 et l. 50 à l. 53 ; comptabilite.md l. 48 ; isolation-et-lectures.md l. 51 ; données : donnees-fixes-des-images.md l. 182
- **N10.11-trajet-dans-les-charges-sans-trajet.html** (vide) : « Indemnités kilométriques » ; « Aucun trajet »
- **N10.11-trajet-dans-les-charges.html** (rempli) : « Indemnités kilométriques » ; « N. Roux » ; « 170,04 € » ; « À valider » ; « État du trajet » ; « carte-grise-208.pdf »
- **N10.11-trajet-dans-les-charges-refus-carte-grise.html** (refus) : « Ce trajet ne se validera qu’avec la carte grise du véhicule. »
- Pastilles : « À valider » en orange
- Téléphone : une colonne

### N6.16 · remise-de-fidelite-proposee (W6, à revérifier après les lots K)

- Dossier : `images-module-06` ; page de départ : `images-module-1d/images-module-06-E6.1-caisse-remise-et-attente.html`
- Compte : H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express)
- Ce qui se montre : remise de fidélité proposée à la caisse de Montreuil
- Règles : catalogue.md l. 26, l. 60 et l. 83 ; prix-et-tva.md l. 36, l. 65 et l. 74 ; abonnements.md l. 33 ; données : donnees-fixes-des-images.md l. 185 et l. 188
- **N6.16-remise-de-fidelite-proposee-sous-le-seuil.html** (vide) : « Inès Garnier » ; « Fidélité : encore 17,50 € HT »
- **N6.16-remise-de-fidelite-proposee.html** (rempli) : « Lucas Bernard » ; « 512,50 € HT depuis le 01/11/2027 » ; « Seuil 500,00 € » ; « Appliquer 5 % » ; « 59,80 € » ; « −2,99 € » ; « Fidélité » ; « 56,81 € »
- **N6.16-remise-de-fidelite-proposee-vendeur.html** (refus, vu par R. Diallo · Vendeur · Montreuil · Croix-de-Chavaux (SAS Mobile Express ; m01.js l. 129 ; sans l’autorisation des remises)) : « Remise de fidélité possible (5 %) : un compte autorisé à accorder des remises peut l’appliquer. »
- Téléphone : bandeau au-dessus du total

### SP14 · aide (W3)

- Dossier : `site-public` ; page de départ : `site-public/SP10-aide-et-contact.html`
- Compte : visiteur du site public, sans compte
- Ce qui se montre : page publique « Aide » : sommaire rangé comme les menus et recherche dans le navigateur
- Règles : ecrans.md l. 40, l. 42 et l. 43 ; nouveau-piliqi.md l. 27 et l. 36 ; données : donnees-fixes-des-images.md l. 186
- **SP14-aide-recherche-sans-reponse.html** (vide) : « Aide » ; « xyz » ; « Aucune page ne répond à “xyz”. »
- **SP14-aide.html** (rempli) : « Aide » ; « Ventes » ; « Achats » ; « Catalogue » ; « Charges » ; « Paramètres » ; « Émettre les factures répétées »
- **SP14-aide-page-introuvable.html** (refus) : « Page introuvable. »
- Téléphone : rubriques en accordéon

### SP15 · aide-emettre-les-factures-repetees (W3)

- Dossier : `site-public` ; page de départ : `site-public/SP13-avec-votre-comptable.html`
- Compte : visiteur du site public, sans compte
- Ce qui se montre : page d’aide type « Émettre les factures répétées »
- Règles : ecrans.md l. 43 ; documents-de-vente.md l. 115 à l. 120 ; nouveau-piliqi.md l. 36 ; données : donnees-fixes-des-images.md l. 186
- **SP15-aide-emettre-les-factures-repetees.html** (rempli) : « Émettre les factures répétées » ; « Écrire à l’éditeur » ; « Texte à jour au 03/12/2027. »
- Téléphone : une colonne

### N24.1 · abonnement-changement-de-formule-a-venir (W4)

- Dossier : `images-module-24` ; page de départ : `images-module-24/N24.1-abonnement-actif.html`
- Compte : S. Haddad · Propriétaire · SAS Mobile Express
- Ce qui se montre : page « Abonnement » de SAS Mobile Express le 03/12/2027, la descente vers l’Étendue programmée pour la fin du 31/12/2027 (état illustratif, W5) ; page de départ prise après son propre changement de W4 ; le bandeau prend la place et la forme de celui de N24.1-abonnement-resiliation-a-venir
- Règles : abonnements.md l. 31, l. 32 et l. 35 ; données : données fixes proposées W5
- **N24.1-abonnement-changement-de-formule-a-venir.html** (rempli) : « Votre formule passe à l’Étendue à la fin du 31/12/2027 : 29,00 € HT par établissement et par mois à partir du 01/01/2028. » ; « Annuler le changement » ; « Formule Complète : sans limite de factures, avec toutes les fonctions de PILIQI. » ; « Actif » ; « Prochaine facture 01/01/2028 » ; « Montant prévu 278,57 € TTC »
- Pastilles : « Actif » en vert
- Téléphone : bandeau en haut, pleine largeur

### N24.1 · abonnement-limite-proche (W4)

- Dossier : `images-module-24` ; page de départ : `images-module-24/N24.1-abonnement-actif.html`
- Compte : S. Renaud · Propriétaire · SARL Hôtel des Tilleuls
- En-tête : en-tête de l’espace de SARL Hôtel des Tilleuls : avatar « SR », « S. Renaud », « Propriétaire · SARL Hôtel des Tilleuls », sélecteur « HO » « HOTEL DES TILLEULS », « SIREN 002 233 443 » (m01.js l. 57 et l. 118 ; donnees-fixes-des-images.md l. 156) ; menu de la page de départ, tel quel
- Ce qui se montre : page « Abonnement » de SARL Hôtel des Tilleuls le 19/11/2027, à 40 des 50 factures de la Légère (état illustratif, W4) ; un seul établissement, une colonne « Factures du mois » de plus dans le tableau (QM144)
- Règles : abonnements.md l. 26, l. 27, l. 28, l. 30, l. 47 et l. 54 ; données : données fixes proposées W2 et W4
- **N24.1-abonnement-limite-proche.html** (rempli) : « Hôtel des Tilleuls a émis 40 des 50 factures de la formule Légère ce mois-ci. » ; « Abonnement SARL Hôtel des Tilleuls » ; « Formule Légère : jusqu’à 50 factures par mois et par établissement ; au-delà, 0,20 € HT la facture. » ; « Actif » ; « 15,00 € HT par établissement et par mois, au jour près. » ; « Changer de formule » ; « Novembre 2027 · Montant prévu au 19/11/2027 : la facture du 01/12/2027 le fixe. » ; « Factures du mois » ; « Hôtel des Tilleuls » ; « HTL · Métropole » ; « 30 jours sur 30 » ; « 40 sur 50 » ; « 15,00 € » ; « 20 % » ; « Total HT prévu 15,00 € » ; « TVA 3,00 € » ; « Total TTC prévu 18,00 € » ; « IBAN ••••2718 » ; « PLQ-HT-000436 » ; « Signé le 06/02/2027 » ; « Dernière facture P8T3LQ6V2HZD9K4W-000009 · 18,00 € TTC · payée le 15/11/2027 » ; « Prochaine facture 01/12/2027 » ; « Montant prévu 18,00 € TTC » ; « Prélèvement prévu 15/12/2027 » ; « Début 06/02/2027, à la validation de la société » ; « Résilier l’abonnement »
- Pastilles : « Actif » en vert
- Téléphone : bandeau en haut ; le tableau en cartes

### N24.1 · abonnement-au-dela-de-la-limite (W4)

- Dossier : `images-module-24` ; page de départ : `images-module-24/N24.1-abonnement-actif.html`
- Compte : S. Renaud · Propriétaire · SARL Hôtel des Tilleuls
- En-tête : en-tête de l’espace de SARL Hôtel des Tilleuls : avatar « SR », « S. Renaud », « Propriétaire · SARL Hôtel des Tilleuls », sélecteur « HO » « HOTEL DES TILLEULS », « SIREN 002 233 443 » (m01.js l. 57 et l. 118 ; donnees-fixes-des-images.md l. 156) ; menu de la page de départ, tel quel
- Ce qui se montre : page « Abonnement » de SARL Hôtel des Tilleuls le 25/11/2027, à la 51e facture (état illustratif, W4) ; même page que l’état « limite proche », sauf ce qui suit
- Règles : abonnements.md l. 28, l. 30 et l. 55 ; données : données fixes proposées W2 et W4
- **N24.1-abonnement-au-dela-de-la-limite.html** (rempli) : « Hôtel des Tilleuls a dépassé la limite : 51 factures ce mois-ci, pour 50 dans la formule Légère. » ; « Formule Légère : jusqu’à 50 factures par mois et par établissement ; au-delà, 0,20 € HT la facture. » ; « Actif » ; « Novembre 2027 · Montant prévu au 25/11/2027 : la facture du 01/12/2027 le fixe. » ; « Factures du mois » ; « 51 sur 50 » ; « Factures au-delà de la limite : 1 × 0,20 € = 0,20 € HT » ; « Novembre ne coûtera pas plus que 29,00 € HT, le prix de l’Étendue. » ; « Total HT prévu 15,20 € » ; « TVA 3,04 € » ; « Total TTC prévu 18,24 € » ; « Montant prévu 18,24 € TTC » ; « Changer de formule »
- Pastilles : « Actif » en vert
- Téléphone : bandeau en haut ; le tableau en cartes

### N24.10 · fenetre-changer-de-formule-monter (W4)

- Dossier : `images-module-24` ; page de départ : `images-module-24/N24.4-resilier-fenetre.html`
- Compte : S. Renaud · Propriétaire · SARL Hôtel des Tilleuls
- En-tête : en-tête de l’espace de SARL Hôtel des Tilleuls : avatar « SR », « S. Renaud », « Propriétaire · SARL Hôtel des Tilleuls », sélecteur « HO » « HOTEL DES TILLEULS », « SIREN 002 233 443 » (m01.js l. 57 et l. 118 ; donnees-fixes-des-images.md l. 156) ; menu de la page de départ, tel quel
- Ce qui se montre : fenêtre « Changer de formule » de SARL Hôtel des Tilleuls, Légère vers Étendue, le 03/12/2027, pas encore validée
- Règles : abonnements.md l. 26, l. 31, l. 36, l. 55 et l. 73 ; données : données fixes proposées W4
- **N24.10-fenetre-changer-de-formule-monter.html** (rempli) : « Changer de formule » ; « Légère » ; « Étendue » ; « Complète » ; « Dès aujourd’hui, 03/12/2027 » ; « 29,00 € HT (34,80 € TTC) par établissement et par mois, jusqu’à 300 factures » ; « Aujourd’hui compte déjà à l’Étendue : décembre se facturera 28,10 € HT, 2 jours à la Légère et 29 jours à l’Étendue. » ; « Code de votre application d’authentification » ; « Annuler » ; « Passer à l’Étendue »
- Téléphone : la fenêtre prend tout l’écran

### N24.10 · fenetre-changer-de-formule-descendre (W4)

- Dossier : `images-module-24` ; page de départ : `images-module-24/N24.4-resilier-fenetre.html`
- Compte : S. Haddad · Propriétaire · SAS Mobile Express
- Ce qui se montre : fenêtre « Changer de formule » de SAS Mobile Express, Complète vers Étendue, à la fin du 31/12/2027, pas encore validée (état illustratif, W5)
- Règles : abonnements.md l. 31, l. 32, l. 33, l. 35 et l. 73 ; données : données fixes proposées W5
- **N24.10-fenetre-changer-de-formule-descendre.html** (rempli) : « Changer de formule » ; « À la fin du jour que vous choisissez » ; « 31/12/2027 » ; « À partir du 01/01/2028 : 29,00 € HT par établissement et par mois, jusqu’à 300 factures. » ; « Décembre reste à la Complète. » ; « Se coupe le 01/01/2028 : le paiement de vos factures par un lien, avec Stripe ; les liens déjà envoyés restent payables. » ; « Rien ne s’efface. » ; « Vous pourrez annuler jusqu’au 31/12/2027. » ; « Code de votre application d’authentification » ; « Annuler » ; « Programmer le changement »
- Téléphone : la fenêtre prend tout l’écran

### N24.10 · refus-poste-reconnu (W4)

- Dossier : `images-module-24` ; page de départ : `images-module-24/N24.4-resilier-refus-poste-reconnu.html`
- Compte : S. Haddad · Propriétaire · SAS Mobile Express
- Ce qui se montre : refus de « Changer de formule » depuis un poste reconnu
- Règles : abonnements.md l. 73 ; données : donnees-fixes-des-images.md l. 188
- **N24.10-refus-poste-reconnu.html** (refus) : « Changer de formule » ; « L’abonnement ne se gère pas depuis un poste reconnu. » ; « Ouvrez PILIQI depuis un autre appareil pour changer de formule. » ; « Fermer »
- Téléphone : la fenêtre prend tout l’écran

### N24.10 · fenetre-choisir-la-formule-avant-la-validation (W5)

- Dossier : `images-module-24` ; page de départ : `images-module-1d/images-module-24-E24.8-premieres-etapes-rien-n-est-facture.html`
- Compte : É. Garnier · Propriétaire · SAS Brasserie du Quai
- Ce qui se montre : fenêtre du choix de la formule pendant les premières étapes de SAS Brasserie du Quai, le 03/12/2027, Complète cliquée, pas encore validée
- Règles : abonnements.md l. 26 et l. 31 ; données : données fixes proposées W1
- **N24.10-fenetre-choisir-la-formule-avant-la-validation.html** (rempli) : « Choisir la formule Complète » ; « 49,00 € HT (58,80 € TTC) par établissement et par mois, sans limite de factures, avec toutes les fonctions. » ; « Rien n’est facturé avant la validation ; vous pouvez changer de formule jusque-là. » ; « Annuler » ; « Choisir la Complète »
- Téléphone : la fenêtre prend tout l’écran

### N24.11 · premieres-etapes-choisir-votre-formule (W5)

- Dossier : `images-module-24` ; page de départ : `images-module-1d/images-module-24-E24.8-premieres-etapes-rien-n-est-facture.html`
- Compte : É. Garnier · Propriétaire · SAS Brasserie du Quai
- Ce qui se montre : premières étapes de SAS Brasserie du Quai, étape « Choisir votre formule » ouverte, le 03/12/2027
- Règles : abonnements.md l. 26, l. 27, l. 28 et l. 31 ; abonnements.md l. 15 (« Prix fictif ») ; données : données fixes proposées W1
- **N24.11-premieres-etapes-choisir-votre-formule.html** (rempli) : « Choisir votre formule » ; « La Légère s’applique tant que vous n’en choisissez pas une autre. » ; « Légère » ; « 15,00 € HT (18,00 € TTC) » ; « Jusqu’à 50 factures par mois » ; « Étendue » ; « 29,00 € HT (34,80 € TTC) » ; « Jusqu’à 300 factures par mois » ; « Complète » ; « 49,00 € HT (58,80 € TTC) » ; « Sans limite de factures » ; « Au-delà de la limite, 0,20 € HT par facture, sans dépasser le prix d’une formule plus haute. » ; « Prix fictif »
- Téléphone : les trois formules l’une sous l’autre

### N24.12 · a-faire-limite-de-factures (W5)

- Dossier : `images-module-24` ; page de départ : `images-module-1d/images-module-24-E24.6-a-faire-changement-de-prix.html`
- Compte : S. Renaud · Propriétaire · SARL Hôtel des Tilleuls
- En-tête : en-tête de l’espace de SARL Hôtel des Tilleuls : avatar « SR », « S. Renaud », « Propriétaire · SARL Hôtel des Tilleuls », sélecteur « HO » « HOTEL DES TILLEULS », « SIREN 002 233 443 » (m01.js l. 57 et l. 118 ; donnees-fixes-des-images.md l. 156) ; menu de la page de départ, tel quel
- Ce qui se montre : « À faire » de l’espace de SARL Hôtel des Tilleuls le 25/11/2027 : les trois alertes de novembre (état illustratif, W4)
- Règles : abonnements.md l. 28 et l. 30 ; tableau-de-bord.md l. 43 (une carte de l’« À faire » de l’espace de la société, pour le propriétaire et l’administrateur de tous les établissements) ; données : données fixes proposées W4
- **N24.12-a-faire-limite-de-factures.html** (rempli) : « Pour information » ; « Hôtel des Tilleuls a émis 40 des 50 factures de la formule Légère ce mois-ci. » ; « 19/11/2027 » ; « Hôtel des Tilleuls a atteint la limite de 50 factures de la formule Légère. » ; « 24/11/2027 » ; « Hôtel des Tilleuls a dépassé la limite : chaque facture en plus coûte 0,20 € HT, sans que novembre coûte plus que 29,00 € HT. » ; « 25/11/2027 » ; « Voir mon abonnement »
- Téléphone : une carte par ligne

### N24.6 · facture-de-piliqi-avec-supplement (W5)

- Dossier : `images-module-24` ; page de départ : `images-module-24/N24.6-facture-de-piliqi-deux-territoires.html`
- Compte : S. Renaud · Propriétaire · SARL Hôtel des Tilleuls
- En-tête : en-tête de l’espace de SARL Hôtel des Tilleuls : avatar « SR », « S. Renaud », « Propriétaire · SARL Hôtel des Tilleuls », sélecteur « HO » « HOTEL DES TILLEULS », « SIREN 002 233 443 » (m01.js l. 57 et l. 118 ; donnees-fixes-des-images.md l. 156) ; menu de la page de départ, tel quel
- Ce qui se montre : facture P8T3LQ6V2HZD9K4W-000010 du 01/12/2027 de SARL Hôtel des Tilleuls (novembre, 80 factures)
- Règles : abonnements.md l. 27, l. 28, l. 54 et l. 55 ; données : données fixes proposées W4
- **N24.6-facture-de-piliqi-avec-supplement.html** (rempli) : « P8T3LQ6V2HZD9K4W-000010 » ; « Novembre 2027 » ; « 01/12/2027 » ; « 21,00 € » ; « 25,20 € TTC » ; « Prélèvement prévu le 15/12/2027 » ; « P8T3LQ6V2HZD9K4W-000009 » ; « Octobre 2027 » ; « 15,00 € » ; « 18,00 € TTC » ; « Payée le 15/11/2027 » ; « Facturé à SARL Hôtel des Tilleuls · SIREN 002 233 443 · N° de TVA FR66 002 233 443 » ; « 3 place des Tilleuls, 21200 Beaune » ; « Échéance : 15/12/2027 » ; « Abonnement PILIQI, formule Légère, du 01/11/2027 au 30/11/2027 » ; « Hôtel des Tilleuls » ; « HTL · Métropole » ; « du 01/11 au 30/11/2027 » ; « 30 sur 30 » ; « 15,00 € » ; « Factures au-delà de la limite : 30 × 0,20 € = 6,00 € HT » ; « Plafond : 29,00 € HT, le prix de l’Étendue, non atteint » ; « Total HT 21,00 € » ; « TVA à 20 % 4,20 € » ; « Total TTC 25,20 € »
- Téléphone : tableau en cartes

### N24.6 · facture-de-piliqi-deux-formules-dans-le-mois (W5)

- Dossier : `images-module-24` ; page de départ : `images-module-24/N24.6-facture-de-piliqi-deux-territoires.html`
- Compte : S. Renaud · Propriétaire · SARL Hôtel des Tilleuls
- En-tête : en-tête de l’espace de SARL Hôtel des Tilleuls : avatar « SR », « S. Renaud », « Propriétaire · SARL Hôtel des Tilleuls », sélecteur « HO » « HOTEL DES TILLEULS », « SIREN 002 233 443 » (m01.js l. 57 et l. 118 ; donnees-fixes-des-images.md l. 156) ; menu de la page de départ, tel quel
- Ce qui se montre : facture P8T3LQ6V2HZD9K4W-000011 du 01/01/2028 de SARL Hôtel des Tilleuls (décembre, deux formules ; état illustratif, W4)
- Règles : abonnements.md l. 31, l. 54 et l. 55 ; données : données fixes proposées W4
- **N24.6-facture-de-piliqi-deux-formules-dans-le-mois.html** (rempli) : « P8T3LQ6V2HZD9K4W-000011 » ; « Décembre 2027 » ; « 01/01/2028 » ; « 28,10 € » ; « 33,72 € TTC » ; « Prélèvement prévu le 15/01/2028 » ; « Facturé à SARL Hôtel des Tilleuls · SIREN 002 233 443 · N° de TVA FR66 002 233 443 » ; « Échéance : 15/01/2028 » ; « Abonnement PILIQI, formules Légère et Étendue, du 01/12/2027 au 31/12/2027 » ; « Légère du 01/12 au 02/12, Étendue du 03/12 au 31/12 » ; « 31 sur 31 » ; « 15,00 € puis 29,00 € » ; « 28,10 € » ; « Total HT 28,10 € » ; « TVA à 20 % 5,62 € » ; « Total TTC 33,72 € »
- Téléphone : tableau en cartes

### EM24.13 · email-limite-proche (W5)

- Dossier : `images-module-24` ; page de départ : `images-module-24/EM24.11-email-le-prix-change.html`
- Compte : S. Renaud · Propriétaire · SARL Hôtel des Tilleuls
- En-tête : en-tête de l’espace de SARL Hôtel des Tilleuls : avatar « SR », « S. Renaud », « Propriétaire · SARL Hôtel des Tilleuls », sélecteur « HO » « HOTEL DES TILLEULS », « SIREN 002 233 443 » (m01.js l. 57 et l. 118 ; donnees-fixes-des-images.md l. 156) ; menu de la page de départ, tel quel
- Ce qui se montre : e-mail du 19/11/2027 à S. Renaud : 40 des 50 factures (état illustratif, W4)
- Règles : abonnements.md l. 28 et l. 30 ; données : données fixes proposées W4
- **EM24.13-email-limite-proche.html** (rempli) : « s.renaud@hotel-des-tilleuls.example » ; « Hôtel des Tilleuls a émis 40 des 50 factures de sa formule ce mois-ci » ; « Rien ne s’arrête : au-delà de 50, chaque facture coûte 0,20 € HT de plus, sans que novembre coûte plus que 29,00 € HT, le prix de l’Étendue. » ; « Voir mon abonnement »
- Téléphone : une colonne

### EM24.14 · email-limite-depassee (W5)

- Dossier : `images-module-24` ; page de départ : `images-module-24/EM24.11-email-le-prix-change.html`
- Compte : S. Renaud · Propriétaire · SARL Hôtel des Tilleuls
- En-tête : en-tête de l’espace de SARL Hôtel des Tilleuls : avatar « SR », « S. Renaud », « Propriétaire · SARL Hôtel des Tilleuls », sélecteur « HO » « HOTEL DES TILLEULS », « SIREN 002 233 443 » (m01.js l. 57 et l. 118 ; donnees-fixes-des-images.md l. 156) ; menu de la page de départ, tel quel
- Ce qui se montre : e-mail du 25/11/2027 à S. Renaud : première facture au-delà (état illustratif, W4)
- Règles : abonnements.md l. 28 et l. 30 ; données : données fixes proposées W4
- **EM24.14-email-limite-depassee.html** (rempli) : « Hôtel des Tilleuls a dépassé la limite de 50 factures de sa formule » ; « 51 factures en novembre 2027 » ; « Chaque facture en plus coûte 0,20 € HT, sans que novembre coûte plus que 29,00 € HT, le prix de l’Étendue. » ; « Changer de formule »
- Téléphone : une colonne

### EM24.15 · email-formule-changee (W5)

- Dossier : `images-module-24` ; page de départ : `images-module-24/EM24.11-email-le-prix-change.html`
- Compte : S. Renaud · Propriétaire · SARL Hôtel des Tilleuls
- En-tête : en-tête de l’espace de SARL Hôtel des Tilleuls : avatar « SR », « S. Renaud », « Propriétaire · SARL Hôtel des Tilleuls », sélecteur « HO » « HOTEL DES TILLEULS », « SIREN 002 233 443 » (m01.js l. 57 et l. 118 ; donnees-fixes-des-images.md l. 156) ; menu de la page de départ, tel quel
- Ce qui se montre : e-mail du 03/12/2027 à S. Renaud : passage à l’Étendue (état illustratif, W4)
- Règles : abonnements.md l. 31 et l. 36 ; données : données fixes proposées W4
- **EM24.15-email-formule-changee.html** (rempli) : « Votre formule passe à l’Étendue dès aujourd’hui » ; « 03/12/2027 » ; « 29,00 € HT (34,80 € TTC) par établissement et par mois, jusqu’à 300 factures » ; « Décembre se facturera 28,10 € HT : 2 jours à la Légère et 29 jours à l’Étendue. » ; « Voir mon abonnement »
- Téléphone : une colonne

## 6. Pages à part à créer

- `images-module-1d/images-module-24-E24.9-conditions-generales-abonnement.html`, depuis `images-module-24/E24.9-conditions-generales-abonnement.html` (W5)
- `images-module-1d/images-module-24-E24.9-conditions-changent-prix.html`, depuis `images-module-24/E24.9-conditions-changent-prix.html` (W5)
- `images-module-1d/images-module-05-E5.9-prix-de-vente-lecture-seule.html`, depuis `images-module-05/E5.9-prix-de-vente-lecture-seule.html` (W1b)

## 7. Détail par lot

Réécrit par scripts/reduire_plan_w.py le 19/12/2026, après la réduction : chaque page du lot, puis chacune de ses lignes de bande, telles qu’elles s’ajoutent à la fin de la bande (texte du changement, puis ses règles entre parenthèses). Détail d’avant : plan.avant-reduction.md.

### W1 · Déclinaisons, échéance et paiement des achats, commandes, remise de fidélité (parties 19 et 5)

- **`images-module-1d/images-module-19-E19.1-produits.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · page à part existante de images-module-1d/, corrigée à sa place ; sa page d’origine (images-module-19/E19.1-produits.html) ne change pas ; quatre images recapturées · points QL2 · ids Z001, Z002
  - Ajout · bascule « Grouper par modèle » au-dessus de la liste, à gauche de « Colonnes » ; Montreuil n’a aucun modèle : la liste, ses 11 produits, ses tuiles et « Affichage de 1 à 11 sur 11 » ne changent pas (catalogue.md l. 52 ; donnees-fixes-des-images.md l. 177 (le modèle est à Paris 11e))
  - Ajout · bouton « Nouveau modèle » à côté de « Nouveau produit » (catalogue.md l. 52 (le modèle se gère par qui crée et modifie les fiches))
- **`images-module-1d/images-module-05-E5.2-fiche-produit-prix.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · page à part existante de images-module-1d/, corrigée à sa place ; sa page d’origine (images-module-05/E5.2-fiche-produit-prix.html) ne change pas ; quatre images recapturées · points QL2 · ids Z003
  - Ajout · sous « Couleur — », la ligne « Modèle — » et le lien « Rattacher à un modèle » (Carte microSD 128 Go n’a ni taille, ni couleur, ni modèle) (catalogue.md l. 52 (une fiche existante se rattache à un modèle ou s’en détache sans rien changer de ses documents ni de son stock))
- **`images-module-19/N19.8-etiquettes-de-prix.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · à sa place (page de Claude), quatre images recapturées · points QL2 · ids Z004
  - Ajout · sous « Étiquettes de prix », le champ « Ajouter les déclinaisons d’un modèle », vide, avec la bulle « Aucun modèle dans cet établissement » : Montreuil n’a aucun modèle, la liste de ses quatre produits ne change pas (catalogue.md l. 52 (le modèle sert à imprimer les étiquettes) ; ecrans.md l. 64 et l. 65 (contraste du champ vide))
- **`images-module-1d/images-module-05-E5.4-liste-achats.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · page à part existante de images-module-1d/, corrigée à sa place ; sa page d’origine (images-module-05/E5.4-liste-achats.html) ne change pas ; quatre images recapturées · points QL4 · ids Z005
  - Ajout · bouton « Commandes » à gauche de « Nouvelle facture d’achat » (QM149 : pas de colonne des échéances, voir les questions) (achats-et-stock.md l. 117 ; abonnements-formules.md l. 36 (le bon de commande est dans chaque formule))
- **`images-module-1d/images-module-05-E5.5-totaux-par-taux.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · page à part existante de images-module-1d/, corrigée à sa place ; sa page d’origine (images-module-05/E5.5-totaux-par-taux.html) ne change pas ; quatre images recapturées · points QL3, QL4 · ids Z006, Z007, Z008
  - Ajout · après « Date de la facture du fournisseur * », le champ facultatif « Échéance » et son aide « La date d’échéance écrite sur la facture du fournisseur, s’il en a une. » (prix-et-tva-des-achats.md l. 22 (échéance facultative, celle qu’écrit la facture du fournisseur))
  - Ajout · après « N° de facture du fournisseur * », le champ facultatif « N° du bon de commande » (achats-et-stock.md l. 117 (« Reprendre une commande » recopie son numéro dans le champ du bon de commande))
  - Ajout · bouton « Reprendre une commande » en tête du formulaire, à côté du fournisseur (achats-et-stock.md l. 117)
- **`images-module-1d/images-module-05-E5.6-fiche-achat.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · page à part existante de images-module-1d/, corrigée à sa place ; sa page d’origine (images-module-05/E5.6-fiche-achat.html) ne change pas ; quatre images recapturées · points QL3 · ids Z009, Z010, Z011
  - Ajout · après « Date de la facture du fournisseur 13/11/2027 », la ligne « Échéance 13/12/2027 » (prix-et-tva-des-achats.md l. 22 ; donnees-fixes-des-images.md l. 179)
  - Ajout · après « Total après avoirs fournisseur 1 037,71 € », la ligne « Restant à payer 864,76 € » et sa bulle « Ce que demande la facture du fournisseur : son HT, la TVA étant autoliquidée, net de ses avoirs fournisseur (926,62 € − 61,86 €). » (prix-et-tva-des-achats.md l. 22 (le restant à payer part du HT quand la TVA est autoliquidée, net des avoirs) ; donnees-fixes-des-images.md l. 179 ; calcul en centimes : 92 662 − 6 186 = 86 476)
  - Ajout · bouton « Noter le paiement » à côté de « Créer un avoir fournisseur » (comptabilite.md l. 94 ; prix-et-tva-des-achats.md l. 22)
- **`images-module-1d/images-module-05-E5.9-prix-de-vente.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · page à part existante de images-module-1d/, corrigée à sa place ; sa page d’origine (images-module-05/E5.9-prix-de-vente.html) ne change pas ; quatre images recapturées · points QL8 · ids Z012
  - Ajout · avant « Enregistrer », le bloc « Remise de fidélité » : « Seuil 500,00 € HT », « Remise 5 % », « En vigueur depuis le 01/11/2027 » et la phrase « Le cumul HT des ventes d’un client identifié, net des avoirs, se compte depuis sa dernière remise de fidélité ; rien ne s’écrit sur sa fiche. » (catalogue.md l. 83 ; abonnements-formules.md l. 36 (Étendue et Complète ; SAS Mobile Express est dans la Complète, donnees-fixes-des-images.md l. 188) ; donnees-fixes-des-images.md l. 185)
- **`images-module-1d/images-module-05-E5.2-fiche-produit-mouvements.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · page à part existante de images-module-1d/, corrigée à sa place ; sa page d’origine (images-module-05/E5.2-fiche-produit-mouvements.html) ne change pas ; quatre images recapturées ; page sœur de images-module-1d/images-module-05-E5.2-fiche-produit-prix.html : même ajout (freres_w.py) · points QL2 · ids Z003
  - Ajout · sous « Couleur — », la ligne « Modèle — » et le lien « Rattacher à un modèle » (Carte microSD 128 Go n’a ni taille, ni couleur, ni modèle) (catalogue.md l. 52 (une fiche existante se rattache à un modèle ou s’en détache sans rien changer de ses documents ni de son stock))
- **`images-module-1d/images-module-05-E5.2-fiche-produit-prix-a-revoir.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · page à part existante de images-module-1d/, corrigée à sa place ; sa page d’origine (images-module-05/E5.2-fiche-produit-prix-a-revoir.html) ne change pas ; quatre images recapturées ; page sœur de images-module-1d/images-module-05-E5.2-fiche-produit-prix.html : même ajout (freres_w.py) · points QL2 · ids Z003
  - Ajout · sous « Couleur — », la ligne « Modèle — » et le lien « Rattacher à un modèle » (Carte microSD 128 Go n’a ni taille, ni couleur, ni modèle) (catalogue.md l. 52 (une fiche existante se rattache à un modèle ou s’en détache sans rien changer de ses documents ni de son stock))
- **`images-module-1d/images-module-05-E5.4-liste-achats-vide.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · page à part existante de images-module-1d/, corrigée à sa place ; sa page d’origine (images-module-05/E5.4-liste-achats-vide.html) ne change pas ; quatre images recapturées ; page sœur de images-module-1d/images-module-05-E5.4-liste-achats.html : même ajout (freres_w.py) · points QL4 · ids Z005
  - Ajout · bouton « Commandes » à gauche de « Nouvelle facture d’achat » (QM149 : pas de colonne des échéances, voir les questions) (achats-et-stock.md l. 117 ; abonnements-formules.md l. 36 (le bon de commande est dans chaque formule))
- **`images-module-1d/images-module-19-E19.1-produits-aucun-inventaire.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · page à part existante de images-module-1d/, corrigée à sa place ; sa page d’origine (images-module-19/E19.1-produits-aucun-inventaire.html) ne change pas ; quatre images recapturées ; page sœur de images-module-1d/images-module-19-E19.1-produits.html, tranchée page par page (soeurs_tranchees.py) : même liste que la page du plan (11 produits, « Affichage de 1 à 11 sur 11 »), seule la tuile de l’inventaire diffère · points QL2 · ids Z001, Z002
  - Ajout · bascule « Grouper par modèle » au-dessus de la liste, à gauche de « Colonnes » ; Montreuil n’a aucun modèle : la liste, ses 11 produits, ses tuiles et « Affichage de 1 à 11 sur 11 » ne changent pas (catalogue.md l. 52 ; donnees-fixes-des-images.md l. 177 (le modèle est à Paris 11e))
  - Ajout · bouton « Nouveau modèle » à côté de « Nouveau produit » (catalogue.md l. 52 (le modèle se gère par qui crée et modifie les fiches))
- **`images-module-1d/images-module-19-E19.1-produits-menu-ouvert.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · page à part existante de images-module-1d/, corrigée à sa place ; sa page d’origine (images-module-19/E19.1-produits-menu-ouvert.html) ne change pas ; quatre images recapturées ; page sœur de images-module-1d/images-module-19-E19.1-produits.html, tranchée page par page (soeurs_tranchees.py) : liste de 10 produits (« Affichage de 1 à 10 sur 10 »), menu ouvert par-dessus · points QL2 · ids Z061, Z002
  - Ajout · bascule « Grouper par modèle » au-dessus de la liste, à gauche de « Colonnes » ; Montreuil n’a aucun modèle : la liste, ses 10 produits, ses tuiles et « Affichage de 1 à 10 sur 10 » ne changent pas (catalogue.md l. 52 ; donnees-fixes-des-images.md l. 177 (le modèle est à Paris 11e))
  - Ajout · bouton « Nouveau modèle » à côté de « Nouveau produit » (catalogue.md l. 52 (le modèle se gère par qui crée et modifie les fiches))
- **`images-module-1d/images-module-19-E19.1-produits-sans-valeur.html`** · R. Diallo · Vendeur · Montreuil · Croix-de-Chavaux (SAS Mobile Express ; m01.js l. 129) · page à part existante de images-module-1d/, corrigée à sa place ; sa page d’origine (images-module-19/E19.1-produits-sans-valeur.html) ne change pas ; quatre images recapturées ; page sœur de images-module-1d/images-module-19-E19.1-produits.html, tranchée page par page (soeurs_tranchees.py) : sans « Nouveau modèle » : R. Diallo, vendeur, ne crée ni ne modifie les fiches de produit (catalogue.md l. 52), et la page n’a pas « Nouveau produit » · points QL2 · ids Z001
  - Ajout · bascule « Grouper par modèle » au-dessus de la liste, à gauche de « Colonnes » ; Montreuil n’a aucun modèle : la liste, ses 11 produits, ses tuiles et « Affichage de 1 à 11 sur 11 » ne changent pas (catalogue.md l. 52 ; donnees-fixes-des-images.md l. 177 (le modèle est à Paris 11e))
- **`images-module-1d/images-module-19-E19.1-produits-lecture-seule.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · page à part que la passe C du plan V crée dans images-module-1d/ depuis images-module-19/E19.1-produits-lecture-seule.html : elle se corrige à sa place une fois créée, ses lignes de la passe C gardées telles quelles, les nouvelles à la fin ; l’original ne change pas ; quatre images recapturées ; page sœur de images-module-1d/images-module-19-E19.1-produits.html, tranchée page par page (soeurs_tranchees.py) : sans « Nouveau modèle » : société suspendue, lecture seule (societe-et-etablissements.md l. 18) ; la bascule ne change que l’affichage · points QL2 · ids Z061
  - Ajout · bascule « Grouper par modèle » au-dessus de la liste, à gauche de « Colonnes » ; Montreuil n’a aucun modèle : la liste, ses 10 produits, ses tuiles et « Affichage de 1 à 10 sur 10 » ne changent pas (catalogue.md l. 52 ; donnees-fixes-des-images.md l. 177 (le modèle est à Paris 11e))
- **`images-module-1d/images-module-05-E5.2-fiche-produit-achats.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · page à part existante de images-module-1d/, corrigée à sa place ; sa page d’origine (images-module-05/E5.2-fiche-produit-achats.html) ne change pas ; quatre images recapturées ; page sœur de images-module-1d/images-module-05-E5.2-fiche-produit-prix.html, tranchée page par page (soeurs_tranchees.py) : fiche de SUP-VOIT, onglet « Achats » · points QL2 · ids Z062
  - Ajout · sous « Couleur — », la ligne « Modèle — » et le lien « Rattacher à un modèle » (Support voiture magnétique n’a ni taille, ni couleur, ni modèle) (catalogue.md l. 52 (une fiche existante se rattache à un modèle ou s’en détache sans rien changer de ses documents ni de son stock))
- **`images-module-1d/images-module-05-E5.2-fiche-produit-sans-valeur.html`** · R. Diallo · Vendeur · Montreuil · Croix-de-Chavaux (SAS Mobile Express ; m01.js l. 129) · page à part existante de images-module-1d/, corrigée à sa place ; sa page d’origine (images-module-05/E5.2-fiche-produit-sans-valeur.html) ne change pas ; quatre images recapturées ; page sœur de images-module-1d/images-module-05-E5.2-fiche-produit-prix.html, tranchée page par page (soeurs_tranchees.py) : sans le lien de rattachement à un modèle : la page de R. Diallo n’a pas de bouton de modification de la fiche (catalogue.md l. 52) · points QL2 · ids Z063
  - Ajout · sous « Couleur — », la ligne « Modèle — », sans lien (Carte microSD 128 Go n’a ni taille, ni couleur, ni modèle ; R. Diallo, vendeur, ne modifie pas les fiches de produit) (catalogue.md l. 52 (le modèle se gère par qui crée et modifie les fiches de produit))
- **`images-module-19/N19.8-etiquettes-de-prix-planche-40.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · à sa place (page de Claude), quatre images recapturées ; page sœur de images-module-19/N19.8-etiquettes-de-prix.html, tranchée page par page (soeurs_tranchees.py) : mêmes quatre produits que la page du plan, format 40 étiquettes · points QL2 · ids Z004
  - Ajout · sous « Étiquettes de prix », le champ « Ajouter les déclinaisons d’un modèle », vide, avec la bulle « Aucun modèle dans cet établissement » : Montreuil n’a aucun modèle, la liste de ses quatre produits ne change pas (catalogue.md l. 52 (le modèle sert à imprimer les étiquettes) ; ecrans.md l. 64 et l. 65 (contraste du champ vide))
- **`images-module-19/N19.11-produits-groupes-par-modele-vide.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express ; m01.js l. 125 ; la page de départ telle quelle : Montreuil n’a aucun modèle) · nouvel écran à créer depuis images-module-1d/images-module-19-E19.1-produits.html (recopiée, puis changée comme dit ; la page de départ ne change pas, prise après son changement du lot W1) ; première ligne de bande « Nouvel écran · “Produits” de Montreuil · Croix-de-Chavaux, bascule “Grouper par modèle” ouverte, sans modèle à grouper ; état “vide” ; vu par H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux », puis une ligne par changement, chacune avec sa règle ; quatre images (clair et sombre, 1 280 et 390 px) · points QL2 · ids Z072, Z073, Z074
  - Ajout · nouvel écran : « Produits » de Montreuil · Croix-de-Chavaux, bascule « Grouper par modèle » ouverte, sans modèle à grouper ; état « vide » ; vu par H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express ; m01.js l. 125 ; la page de départ telle quelle : Montreuil n’a aucun modèle) ; à 390 px : le modèle en carte (nom, nombre de déclinaisons, stock), ses déclinaisons dessous (catalogue.md l. 51 et l. 52 ; demandes-repetees.md l. 34)
  - Changé · l’état vide se voit à Montreuil · Croix-de-Chavaux, sur la page de départ telle quelle, en-tête de H. Perrin compris : Montreuil n’a aucun modèle ; seule la bascule “Grouper par modèle” est ouverte (catalogue.md l. 52 ; donnees-fixes-des-images.md l. 177)
  - Ajout · textes de cet état : « Grouper par modèle » ; « Aucun modèle dans cet établissement : la liste reste celle des fiches. » ; « Nouveau modèle » (catalogue.md l. 51 et l. 52 ; demandes-repetees.md l. 34)
- **`images-module-19/N19.11-produits-groupes-par-modele.html`** · K. Benali · Responsable de l’établissement · Paris 11e · Oberkampf (SAS Mobile Express) · nouvel écran à créer depuis images-module-1d/images-module-19-E19.1-produits.html (recopiée, puis changée comme dit ; la page de départ ne change pas, prise après son changement du lot W1) ; première ligne de bande « Nouvel écran · “Produits” de Paris 11e · Oberkampf, bascule “Grouper par modèle” ouverte ; état “rempli” », puis une ligne par changement, chacune avec sa règle ; quatre images (clair et sombre, 1 280 et 390 px) · points QL2 · ids Z076, Z077, Z078, Z079, Z080
  - Ajout · nouvel écran : « Produits » de Paris 11e · Oberkampf, bascule « Grouper par modèle » ouverte ; état « rempli » ; à 390 px : le modèle en carte (nom, nombre de déclinaisons, stock), ses déclinaisons dessous (catalogue.md l. 51 et l. 52 ; demandes-repetees.md l. 34)
  - Changé · en-tête du panneau de Paris 11e · Oberkampf : avatar « KB », « K. Benali », « Responsable de l’établissement », sélecteur « PA » « Paris 11e · Oberkampf », « MOBILE EXPRESS · PAR » (m01.js l. 127 ; donnees-fixes-des-images.md l. 156) ; menu du responsable d’un établissement de SAS Mobile Express, celui de images-module-1d/images-module-06-E6.2-factures-nature-et-recherche.html (donnees-fixes-des-images.md l. 156)
  - Changé · « Affichage de 1 à 11 sur 11 » → « Affichage de 1 à 3 sur 3 » : la recherche “coque cuir” est saisie, la liste groupée ne montre que le modèle Coque cuir iPhone 15 et ses trois déclinaisons (donnees-fixes-des-images.md l. 177)
  - Retiré · les 11 produits de Montreuil, dont CHG-USBC20 et SMS-RN13, et sa rangée de tuiles (« Valeur du stock 7 696,74 € HT, au coût moyen pondéré » et les suivantes) : aucune image ne détaille le stock de Paris 11e produit par produit (nouveau-piliqi.md l. 41 (erreur visible sur un seul écran) ; donnees-fixes-des-images.md l. 177)
  - Ajout · textes de cet état : « Grouper par modèle » ; « Coque cuir iPhone 15 » ; « CCU-IP15 » ; « 3 déclinaisons » ; « 13 en stock » ; « Noir » ; « CCU-IP15-NOI » ; « 6 » ; « Marron » ; « CCU-IP15-MAR » ; « 4 » ; « Bleu » ; « CCU-IP15-BLE » ; « 3 » ; « 29,90 € » (catalogue.md l. 51 et l. 52 ; demandes-repetees.md l. 34)
- **`images-module-19/N19.11-produits-groupes-par-modele-refus-deja-dans-le-modele.html`** · K. Benali · Responsable de l’établissement · Paris 11e · Oberkampf (SAS Mobile Express) · nouvel écran à créer depuis images-module-1d/images-module-19-E19.1-produits.html (recopiée, puis changée comme dit ; la page de départ ne change pas, prise après son changement du lot W1) ; première ligne de bande « Nouvel écran · “Produits” de Paris 11e · Oberkampf, bascule “Grouper par modèle” ouverte ; état “refus” », puis une ligne par changement, chacune avec sa règle ; quatre images (clair et sombre, 1 280 et 390 px) · points QL2 · ids Z081, Z077, Z078, Z079, Z082
  - Ajout · nouvel écran : « Produits » de Paris 11e · Oberkampf, bascule « Grouper par modèle » ouverte ; état « refus » ; à 390 px : le modèle en carte (nom, nombre de déclinaisons, stock), ses déclinaisons dessous (catalogue.md l. 51 et l. 52 ; demandes-repetees.md l. 34)
  - Changé · en-tête du panneau de Paris 11e · Oberkampf : avatar « KB », « K. Benali », « Responsable de l’établissement », sélecteur « PA » « Paris 11e · Oberkampf », « MOBILE EXPRESS · PAR » (m01.js l. 127 ; donnees-fixes-des-images.md l. 156) ; menu du responsable d’un établissement de SAS Mobile Express, celui de images-module-1d/images-module-06-E6.2-factures-nature-et-recherche.html (donnees-fixes-des-images.md l. 156)
  - Changé · « Affichage de 1 à 11 sur 11 » → « Affichage de 1 à 3 sur 3 » : la recherche “coque cuir” est saisie, la liste groupée ne montre que le modèle Coque cuir iPhone 15 et ses trois déclinaisons (donnees-fixes-des-images.md l. 177)
  - Retiré · les 11 produits de Montreuil, dont CHG-USBC20 et SMS-RN13, et sa rangée de tuiles (« Valeur du stock 7 696,74 € HT, au coût moyen pondéré » et les suivantes) : aucune image ne détaille le stock de Paris 11e produit par produit (nouveau-piliqi.md l. 41 (erreur visible sur un seul écran) ; donnees-fixes-des-images.md l. 177)
  - Ajout · textes de cet état : « Rattacher à un modèle » ; « Ce modèle a déjà une déclinaison Noir. » (catalogue.md l. 51 et l. 52 ; demandes-repetees.md l. 34)
- **`images-module-19/N19.12-fiche-modele-vide.html`** · K. Benali · Responsable de l’établissement · Paris 11e · Oberkampf (SAS Mobile Express) · nouvel écran à créer depuis images-module-19/N19.2-fiche-comptage-brouillon.html (recopiée, puis changée comme dit ; la page de départ ne change pas) ; première ligne de bande « Nouvel écran · fiche du modèle “Coque cuir iPhone 15” et sa grille taille × couleur ; état “vide” », puis une ligne par changement, chacune avec sa règle ; quatre images (clair et sombre, 1 280 et 390 px) · points QL2 · ids Z083, Z077, Z084, Z085
  - Ajout · nouvel écran : fiche du modèle « Coque cuir iPhone 15 » et sa grille taille × couleur ; état « vide » ; à 390 px : la grille devient une liste, une ligne par case (catalogue.md l. 52 ; CLAUDE.md, « Rappels » (un produit suivi naît d’un achat, d’un inventaire d’ouverture ou du livre de police) ; demandes-repetees.md l. 34)
  - Changé · en-tête du panneau de Paris 11e · Oberkampf : avatar « KB », « K. Benali », « Responsable de l’établissement », sélecteur « PA » « Paris 11e · Oberkampf », « MOBILE EXPRESS · PAR » (m01.js l. 127 ; donnees-fixes-des-images.md l. 156) ; menu du responsable d’un établissement de SAS Mobile Express, celui de images-module-1d/images-module-06-E6.2-factures-nature-et-recherche.html (donnees-fixes-des-images.md l. 156)
  - Retiré · la fiche de comptage de la page de départ (« Comptage partiel · Accessoires », son état, ses champs et ses lignes comptées, dont CHG-USBC20) ; la page garde son gabarit de fiche (nouveau-piliqi.md l. 41 (erreur visible sur un seul écran))
  - Ajout · textes de cet état : « Nouveau modèle » ; « Les déclinaisons naissent d’un achat, d’un inventaire d’ouverture ou du livre de police. » (catalogue.md l. 52 ; CLAUDE.md, « Rappels » (un produit suivi naît d’un achat, d’un inventaire d’ouverture ou du livre de police) ; demandes-repetees.md l. 34)
- **`images-module-19/N19.12-fiche-modele.html`** · K. Benali · Responsable de l’établissement · Paris 11e · Oberkampf (SAS Mobile Express) · nouvel écran à créer depuis images-module-19/N19.2-fiche-comptage-brouillon.html (recopiée, puis changée comme dit ; la page de départ ne change pas) ; première ligne de bande « Nouvel écran · fiche du modèle “Coque cuir iPhone 15” et sa grille taille × couleur ; état “rempli” », puis une ligne par changement, chacune avec sa règle ; quatre images (clair et sombre, 1 280 et 390 px) · points QL2 · ids Z086, Z077, Z084, Z087
  - Ajout · nouvel écran : fiche du modèle « Coque cuir iPhone 15 » et sa grille taille × couleur ; état « rempli » ; à 390 px : la grille devient une liste, une ligne par case (catalogue.md l. 52 ; CLAUDE.md, « Rappels » (un produit suivi naît d’un achat, d’un inventaire d’ouverture ou du livre de police) ; demandes-repetees.md l. 34)
  - Changé · en-tête du panneau de Paris 11e · Oberkampf : avatar « KB », « K. Benali », « Responsable de l’établissement », sélecteur « PA » « Paris 11e · Oberkampf », « MOBILE EXPRESS · PAR » (m01.js l. 127 ; donnees-fixes-des-images.md l. 156) ; menu du responsable d’un établissement de SAS Mobile Express, celui de images-module-1d/images-module-06-E6.2-factures-nature-et-recherche.html (donnees-fixes-des-images.md l. 156)
  - Retiré · la fiche de comptage de la page de départ (« Comptage partiel · Accessoires », son état, ses champs et ses lignes comptées, dont CHG-USBC20) ; la page garde son gabarit de fiche (nouveau-piliqi.md l. 41 (erreur visible sur un seul écran))
  - Ajout · textes de cet état : « Coque cuir iPhone 15 » ; « Protection » ; « Sans taille » ; « Noir 6 » ; « Marron 4 » ; « Bleu 3 » ; « Seuil d’alerte 1 » ; « Détacher » ; « Archiver le modèle » (catalogue.md l. 52 ; CLAUDE.md, « Rappels » (un produit suivi naît d’un achat, d’un inventaire d’ouverture ou du livre de police) ; demandes-repetees.md l. 34)
- **`images-module-19/N19.12-fiche-modele-detacher.html`** · K. Benali · Responsable de l’établissement · Paris 11e · Oberkampf (SAS Mobile Express) · nouvel écran à créer depuis images-module-19/N19.2-fiche-comptage-brouillon.html (recopiée, puis changée comme dit ; la page de départ ne change pas) ; première ligne de bande « Nouvel écran · fiche du modèle “Coque cuir iPhone 15” et sa grille taille × couleur ; état “refus” », puis une ligne par changement, chacune avec sa règle ; quatre images (clair et sombre, 1 280 et 390 px) · points QL2 · ids Z088, Z077, Z084, Z089
  - Ajout · nouvel écran : fiche du modèle « Coque cuir iPhone 15 » et sa grille taille × couleur ; état « refus » ; à 390 px : la grille devient une liste, une ligne par case (catalogue.md l. 52 ; CLAUDE.md, « Rappels » (un produit suivi naît d’un achat, d’un inventaire d’ouverture ou du livre de police) ; demandes-repetees.md l. 34)
  - Changé · en-tête du panneau de Paris 11e · Oberkampf : avatar « KB », « K. Benali », « Responsable de l’établissement », sélecteur « PA » « Paris 11e · Oberkampf », « MOBILE EXPRESS · PAR » (m01.js l. 127 ; donnees-fixes-des-images.md l. 156) ; menu du responsable d’un établissement de SAS Mobile Express, celui de images-module-1d/images-module-06-E6.2-factures-nature-et-recherche.html (donnees-fixes-des-images.md l. 156)
  - Retiré · la fiche de comptage de la page de départ (« Comptage partiel · Accessoires », son état, ses champs et ses lignes comptées, dont CHG-USBC20) ; la page garde son gabarit de fiche (nouveau-piliqi.md l. 41 (erreur visible sur un seul écran))
  - Ajout · textes de cet état : « Détacher CCU-IP15-BLE de ce modèle ? » ; « La fiche, ses documents et son stock ne changent pas. » ; « Annuler » ; « Détacher » (catalogue.md l. 52 ; CLAUDE.md, « Rappels » (un produit suivi naît d’un achat, d’un inventaire d’ouverture ou du livre de police) ; demandes-repetees.md l. 34)
- **`images-module-19/N19.13-saisie-en-grille-achat-vide.html`** · K. Benali · Responsable de l’établissement · Paris 11e · Oberkampf (SAS Mobile Express) · nouvel écran à créer depuis images-module-1d/images-module-05-E5.5-totaux-par-taux.html (recopiée, puis changée comme dit ; la page de départ ne change pas, prise après son changement du lot W1) ; première ligne de bande « Nouvel écran · saisie en grille dans “Nouvelle facture d’achat” de Paris 11e, pas encore enregistrée ; état “vide” », puis une ligne par changement, chacune avec sa règle ; quatre images (clair et sombre, 1 280 et 390 px) · points QL2 · ids Z090, Z077, Z091, Z093
  - Ajout · nouvel écran : saisie en grille dans « Nouvelle facture d’achat » de Paris 11e, pas encore enregistrée ; état « vide » ; à 390 px : une ligne par case remplie (catalogue.md l. 52 ; achats-et-stock.md l. 117 (rien) ; CLAUDE.md, « Rappels »)
  - Changé · en-tête du panneau de Paris 11e · Oberkampf : avatar « KB », « K. Benali », « Responsable de l’établissement », sélecteur « PA » « Paris 11e · Oberkampf », « MOBILE EXPRESS · PAR » (m01.js l. 127 ; donnees-fixes-des-images.md l. 156) ; menu du responsable d’un établissement de SAS Mobile Express, celui de images-module-1d/images-module-06-E6.2-factures-nature-et-recherche.html (donnees-fixes-des-images.md l. 156)
  - Retiré · « CHG-USBC20 · Chargeur USB-C 20 W », « CAB-USBC1 · Câble USB-C 1 m », leurs quantités, PU HT et totaux, « Total de la facture d’achat (à payer au fournisseur) : 1 035,24 € (862,70 € HT, 172,54 € de TVA) » et la ligne 20 % du tableau « TVA par taux » : la facture d’achat de Paris 11e n’a encore aucune ligne ; la grille s’ouvre par-dessus le formulaire (nouveau-piliqi.md l. 41 (erreur visible sur un seul écran))
  - Ajout · textes de cet état : « Saisir en grille » ; « Coque cuir iPhone 15 » ; « Noir » ; « Marron » ; « Bleu » (catalogue.md l. 52 ; achats-et-stock.md l. 117 (rien) ; CLAUDE.md, « Rappels »)
- **`images-module-19/N19.13-saisie-en-grille-achat.html`** · K. Benali · Responsable de l’établissement · Paris 11e · Oberkampf (SAS Mobile Express) · nouvel écran à créer depuis images-module-1d/images-module-05-E5.5-totaux-par-taux.html (recopiée, puis changée comme dit ; la page de départ ne change pas, prise après son changement du lot W1) ; première ligne de bande « Nouvel écran · saisie en grille dans “Nouvelle facture d’achat” de Paris 11e, pas encore enregistrée ; état “rempli” », puis une ligne par changement, chacune avec sa règle ; quatre images (clair et sombre, 1 280 et 390 px) · points QL2 · ids Z094, Z077, Z091, Z095
  - Ajout · nouvel écran : saisie en grille dans « Nouvelle facture d’achat » de Paris 11e, pas encore enregistrée ; état « rempli » ; à 390 px : une ligne par case remplie (catalogue.md l. 52 ; achats-et-stock.md l. 117 (rien) ; CLAUDE.md, « Rappels »)
  - Changé · en-tête du panneau de Paris 11e · Oberkampf : avatar « KB », « K. Benali », « Responsable de l’établissement », sélecteur « PA » « Paris 11e · Oberkampf », « MOBILE EXPRESS · PAR » (m01.js l. 127 ; donnees-fixes-des-images.md l. 156) ; menu du responsable d’un établissement de SAS Mobile Express, celui de images-module-1d/images-module-06-E6.2-factures-nature-et-recherche.html (donnees-fixes-des-images.md l. 156)
  - Retiré · « CHG-USBC20 · Chargeur USB-C 20 W », « CAB-USBC1 · Câble USB-C 1 m », leurs quantités, PU HT et totaux, « Total de la facture d’achat (à payer au fournisseur) : 1 035,24 € (862,70 € HT, 172,54 € de TVA) » et la ligne 20 % du tableau « TVA par taux » : la facture d’achat de Paris 11e n’a encore aucune ligne ; la grille s’ouvre par-dessus le formulaire (nouveau-piliqi.md l. 41 (erreur visible sur un seul écran))
  - Ajout · textes de cet état : « Accessoires Pro Distribution » ; « Noir 4 » ; « Marron 2 » ; « Bleu 6 » ; « PU HT 11,20 € » ; « 3 lignes » (catalogue.md l. 52 ; achats-et-stock.md l. 117 (rien) ; CLAUDE.md, « Rappels »)
- **`images-module-19/N19.13-saisie-en-grille-achat-refus-quantite.html`** · K. Benali · Responsable de l’établissement · Paris 11e · Oberkampf (SAS Mobile Express) · nouvel écran à créer depuis images-module-1d/images-module-05-E5.5-totaux-par-taux.html (recopiée, puis changée comme dit ; la page de départ ne change pas, prise après son changement du lot W1) ; première ligne de bande « Nouvel écran · saisie en grille dans “Nouvelle facture d’achat” de Paris 11e, pas encore enregistrée ; état “refus” », puis une ligne par changement, chacune avec sa règle ; quatre images (clair et sombre, 1 280 et 390 px) · points QL2 · ids Z096, Z077, Z091, Z097
  - Ajout · nouvel écran : saisie en grille dans « Nouvelle facture d’achat » de Paris 11e, pas encore enregistrée ; état « refus » ; à 390 px : une ligne par case remplie (catalogue.md l. 52 ; achats-et-stock.md l. 117 (rien) ; CLAUDE.md, « Rappels »)
  - Changé · en-tête du panneau de Paris 11e · Oberkampf : avatar « KB », « K. Benali », « Responsable de l’établissement », sélecteur « PA » « Paris 11e · Oberkampf », « MOBILE EXPRESS · PAR » (m01.js l. 127 ; donnees-fixes-des-images.md l. 156) ; menu du responsable d’un établissement de SAS Mobile Express, celui de images-module-1d/images-module-06-E6.2-factures-nature-et-recherche.html (donnees-fixes-des-images.md l. 156)
  - Retiré · « CHG-USBC20 · Chargeur USB-C 20 W », « CAB-USBC1 · Câble USB-C 1 m », leurs quantités, PU HT et totaux, « Total de la facture d’achat (à payer au fournisseur) : 1 035,24 € (862,70 € HT, 172,54 € de TVA) » et la ligne 20 % du tableau « TVA par taux » : la facture d’achat de Paris 11e n’a encore aucune ligne ; la grille s’ouvre par-dessus le formulaire (nouveau-piliqi.md l. 41 (erreur visible sur un seul écran))
  - Ajout · textes de cet état : « La quantité est un nombre entier. » (catalogue.md l. 52 ; achats-et-stock.md l. 117 (rien) ; CLAUDE.md, « Rappels »)
- **`images-module-05/N5.10-noter-le-paiement-vide.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · nouvel écran à créer depuis images-module-1d/images-module-05-E5.6-fiche-achat.html (recopiée, puis changée comme dit ; la page de départ ne change pas, prise après son changement du lot W1) ; première ligne de bande « Nouvel écran · fenêtre “Noter le paiement” de la fiche de ACH-MTR-2027-000088 ; état “vide” », puis une ligne par changement, chacune avec sa règle ; quatre images (clair et sombre, 1 280 et 390 px) · points QL3 · ids Z107, Z108, Z109
  - Ajout · nouvel écran : fenêtre « Noter le paiement » de la fiche de ACH-MTR-2027-000088 ; état « vide » ; à 390 px : la fenêtre prend tout l’écran (comptabilite.md l. 94 ; prix-et-tva-des-achats.md l. 22 (« Noter le paiement » : date, puis virement, prélèvement, chèque ou carte, jamais espèces) ; caisse-et-clotures.md l. 27 (le comptage ne sort aucune espèce pour un achat))
  - Ajout · la fenêtre s’ouvre par-dessus la fiche de ACH-MTR-2027-000088 telle que le lot W1 la change (prix-et-tva-des-achats.md l. 22)
  - Ajout · textes de cet état : « Noter le paiement » ; « Restant à payer 864,76 € » ; « Date du paiement » ; « Mode » ; « Virement » ; « Prélèvement » ; « Chèque » ; « Carte » (comptabilite.md l. 94 ; prix-et-tva-des-achats.md l. 22 (« Noter le paiement » : date, puis virement, prélèvement, chèque ou carte, jamais espèces) ; caisse-et-clotures.md l. 27 (le comptage ne sort aucune espèce pour un achat))
- **`images-module-05/N5.10-noter-le-paiement.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · nouvel écran à créer depuis images-module-1d/images-module-05-E5.6-fiche-achat.html (recopiée, puis changée comme dit ; la page de départ ne change pas, prise après son changement du lot W1) ; première ligne de bande « Nouvel écran · fenêtre “Noter le paiement” de la fiche de ACH-MTR-2027-000088 ; état “rempli” », puis une ligne par changement, chacune avec sa règle ; quatre images (clair et sombre, 1 280 et 390 px) · points QL3 · ids Z111, Z108, Z112
  - Ajout · nouvel écran : fenêtre « Noter le paiement » de la fiche de ACH-MTR-2027-000088 ; état « rempli » ; à 390 px : la fenêtre prend tout l’écran (comptabilite.md l. 94 ; prix-et-tva-des-achats.md l. 22 (« Noter le paiement » : date, puis virement, prélèvement, chèque ou carte, jamais espèces) ; caisse-et-clotures.md l. 27 (le comptage ne sort aucune espèce pour un achat))
  - Ajout · la fenêtre s’ouvre par-dessus la fiche de ACH-MTR-2027-000088 telle que le lot W1 la change (prix-et-tva-des-achats.md l. 22)
  - Ajout · textes de cet état : « 03/12/2027 » ; « Virement » ; « Une fois noté, l’achat est payé le 03/12/2027, sort des achats à payer et reste proposé à la banque, qui confirmera le paiement. Vous pouvez le retirer tant qu’aucune opération ne l’a confirmé. » ; « Annuler » ; « Noter le paiement » (comptabilite.md l. 94 ; prix-et-tva-des-achats.md l. 22 (« Noter le paiement » : date, puis virement, prélèvement, chèque ou carte, jamais espèces) ; caisse-et-clotures.md l. 27 (le comptage ne sort aucune espèce pour un achat))
- **`images-module-05/N5.10-noter-le-paiement-refus-date.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · nouvel écran à créer depuis images-module-1d/images-module-05-E5.6-fiche-achat.html (recopiée, puis changée comme dit ; la page de départ ne change pas, prise après son changement du lot W1) ; première ligne de bande « Nouvel écran · fenêtre “Noter le paiement” de la fiche de ACH-MTR-2027-000088 ; état “refus” », puis une ligne par changement, chacune avec sa règle ; quatre images (clair et sombre, 1 280 et 390 px) · points QL3 · ids Z113, Z108, Z114
  - Ajout · nouvel écran : fenêtre « Noter le paiement » de la fiche de ACH-MTR-2027-000088 ; état « refus » ; à 390 px : la fenêtre prend tout l’écran (comptabilite.md l. 94 ; prix-et-tva-des-achats.md l. 22 (« Noter le paiement » : date, puis virement, prélèvement, chèque ou carte, jamais espèces) ; caisse-et-clotures.md l. 27 (le comptage ne sort aucune espèce pour un achat))
  - Ajout · la fenêtre s’ouvre par-dessus la fiche de ACH-MTR-2027-000088 telle que le lot W1 la change (prix-et-tva-des-achats.md l. 22)
  - Ajout · textes de cet état : « La date du paiement ne peut pas être après aujourd’hui. » (comptabilite.md l. 94 ; prix-et-tva-des-achats.md l. 22 (« Noter le paiement » : date, puis virement, prélèvement, chèque ou carte, jamais espèces) ; caisse-et-clotures.md l. 27 (le comptage ne sort aucune espèce pour un achat))
- **`images-module-05/N5.11-commandes-vide.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · nouvel écran à créer depuis images-module-1d/images-module-05-E5.4-liste-achats.html (recopiée, puis changée comme dit ; la page de départ ne change pas, prise après son changement du lot W1) ; première ligne de bande « Nouvel écran · liste “Commandes” de Montreuil, ouverte depuis “Factures d’achat” ; état “vide” », puis une ligne par changement, chacune avec sa règle ; quatre images (clair et sombre, 1 280 et 390 px) · points QL4 · ids Z115, Z116, Z117, Z118
  - Ajout · nouvel écran : liste « Commandes » de Montreuil, ouverte depuis « Factures d’achat » ; état « vide » ; à 390 px : chaque commande en carte (achats-et-stock.md l. 117 ; abonnements-formules.md l. 36 ; ecrans.md l. 71 (refus : R. Diallo, vendeur, sans « Factures d’achat : voir »))
  - Changé · « Factures d’achat » (titre) → « Commandes » ; « Nouvelle facture d’achat » → « Nouvelle commande » (achats-et-stock.md l. 117)
  - Retiré · les tuiles des factures d’achat (« 9 548,43 € validés », « 1 276,91 € en brouillon », « Pièce manquante 1 » et les suivantes), leurs filtres et la liste de ACH-MTR-2027-000086 à 000093 avec « Affichage de 1 à 9 sur 9 résultats » et « Total TTC : 9 825,34 € » (nouveau-piliqi.md l. 41 (erreur visible sur un seul écran))
  - Ajout · textes de cet état : « Commandes » ; « Aucune commande » ; « Nouvelle commande » (achats-et-stock.md l. 117 ; abonnements-formules.md l. 36 ; ecrans.md l. 71 (refus : R. Diallo, vendeur, sans « Factures d’achat : voir »))
- **`images-module-05/N5.11-commandes.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · nouvel écran à créer depuis images-module-1d/images-module-05-E5.4-liste-achats.html (recopiée, puis changée comme dit ; la page de départ ne change pas, prise après son changement du lot W1) ; première ligne de bande « Nouvel écran · liste “Commandes” de Montreuil, ouverte depuis “Factures d’achat” ; état “rempli” », puis une ligne par changement, chacune avec sa règle ; quatre images (clair et sombre, 1 280 et 390 px) · points QL4 · ids Z120, Z116, Z117, Z121, Z122
  - Ajout · nouvel écran : liste « Commandes » de Montreuil, ouverte depuis « Factures d’achat » ; état « rempli » ; à 390 px : chaque commande en carte (achats-et-stock.md l. 117 ; abonnements-formules.md l. 36 ; ecrans.md l. 71 (refus : R. Diallo, vendeur, sans « Factures d’achat : voir »))
  - Changé · « Factures d’achat » (titre) → « Commandes » ; « Nouvelle facture d’achat » → « Nouvelle commande » (achats-et-stock.md l. 117)
  - Retiré · les tuiles des factures d’achat (« 9 548,43 € validés », « 1 276,91 € en brouillon », « Pièce manquante 1 » et les suivantes), leurs filtres et la liste de ACH-MTR-2027-000086 à 000093 avec « Affichage de 1 à 9 sur 9 résultats » et « Total TTC : 9 825,34 € » (nouveau-piliqi.md l. 41 (erreur visible sur un seul écran))
  - Ajout · textes de cet état : « BC-MTR-2027-000001 » ; « Caisse Pro Solutions » ; « 03/12/2027 » ; « Envoyée » ; « Affichage de 1 à 1 sur 1 » (achats-et-stock.md l. 117 ; abonnements-formules.md l. 36 ; ecrans.md l. 71 (refus : R. Diallo, vendeur, sans « Factures d’achat : voir »))
  - Ajout · pastilles : « Envoyée » en bleu (ecrans.md l. 65 ; etude-u/etats-et-couleurs.md (QM94, option a))
- **`images-module-05/N5.11-commandes-refus-vendeur.html`** · R. Diallo · Vendeur · Montreuil · Croix-de-Chavaux (SAS Mobile Express ; m01.js l. 129 ; un vendeur n’a pas « Factures d’achat : voir ») · nouvel écran à créer depuis images-module-1d/images-module-05-E5.4-liste-achats.html (recopiée, puis changée comme dit ; la page de départ ne change pas, prise après son changement du lot W1) ; première ligne de bande « Nouvel écran · liste “Commandes” de Montreuil, ouverte depuis “Factures d’achat” ; état “refus” ; vu par R. Diallo · Vendeur · Montreuil · Croix-de-Chavaux », puis une ligne par changement, chacune avec sa règle ; quatre images (clair et sombre, 1 280 et 390 px) · points QL4 · ids Z123, Z124, Z116, Z117, Z125
  - Ajout · nouvel écran : liste « Commandes » de Montreuil, ouverte depuis « Factures d’achat » ; état « refus » ; vu par R. Diallo · Vendeur · Montreuil · Croix-de-Chavaux (SAS Mobile Express ; m01.js l. 129 ; un vendeur n’a pas « Factures d’achat : voir ») ; à 390 px : chaque commande en carte (achats-et-stock.md l. 117 ; abonnements-formules.md l. 36 ; ecrans.md l. 71 (refus : R. Diallo, vendeur, sans « Factures d’achat : voir »))
  - Changé · en-tête et menu de R. Diallo, vendeur de Montreuil · Croix-de-Chavaux : avatar « RD », « Vendeur de l’établissement » (m01.js l. 129), menu du vendeur comme celui de N. Roux sur N10.4-mes-notes-de-frais (seulement dans cet état) (ecrans.md l. 71 ; donnees-fixes-des-images.md l. 156)
  - Changé · « Factures d’achat » (titre) → « Commandes » ; « Nouvelle facture d’achat » → « Nouvelle commande » (achats-et-stock.md l. 117)
  - Retiré · les tuiles des factures d’achat (« 9 548,43 € validés », « 1 276,91 € en brouillon », « Pièce manquante 1 » et les suivantes), leurs filtres et la liste de ACH-MTR-2027-000086 à 000093 avec « Affichage de 1 à 9 sur 9 résultats » et « Total TTC : 9 825,34 € » (nouveau-piliqi.md l. 41 (erreur visible sur un seul écran))
  - Ajout · textes de cet état : « Cette page n’est pas ouverte à votre compte. » (achats-et-stock.md l. 117 ; abonnements-formules.md l. 36 ; ecrans.md l. 71 (refus : R. Diallo, vendeur, sans « Factures d’achat : voir »))
- **`images-module-05/N5.12-nouvelle-commande-vide.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · nouvel écran à créer depuis images-module-1d/images-module-05-E5.5-totaux-par-taux.html (recopiée, puis changée comme dit ; la page de départ ne change pas, prise après son changement du lot W1) ; première ligne de bande « Nouvel écran · “Nouvelle commande” de Montreuil, brouillon sans numéro ; état “vide” », puis une ligne par changement, chacune avec sa règle ; quatre images (clair et sombre, 1 280 et 390 px) · points QL4 · ids Z126, Z127, Z128, Z129
  - Ajout · nouvel écran : « Nouvelle commande » de Montreuil, brouillon sans numéro ; état « vide » ; à 390 px : une colonne (achats-et-stock.md l. 117 ; demandes-repetees.md l. 34)
  - Changé · « Nouvelle facture d’achat » → « Nouvelle commande » (achats-et-stock.md l. 117)
  - Retiré · les champs de la facture d’achat (« N° de facture du fournisseur * », « Date de la facture du fournisseur * », « Escompte obtenu », « Pièce du fournisseur », « Lot d’occasion à inscrire au livre de police ») et « CHG-USBC20 · Chargeur USB-C 20 W », « CAB-USBC1 · Câble USB-C 1 m », leurs quantités, PU HT et totaux, « Total de la facture d’achat (à payer au fournisseur) : 1 035,24 € (862,70 € HT, 172,54 € de TVA) » et la ligne 20 % du tableau « TVA par taux » (achats-et-stock.md l. 117 (une commande n’est pas un achat) ; nouveau-piliqi.md l. 41 (erreur visible sur un seul écran))
  - Ajout · textes de cet état : « Nouvelle commande » ; « Fournisseur * » ; « Proposer depuis le stock bas » (achats-et-stock.md l. 117 ; demandes-repetees.md l. 34)
- **`images-module-05/N5.12-nouvelle-commande.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · nouvel écran à créer depuis images-module-1d/images-module-05-E5.5-totaux-par-taux.html (recopiée, puis changée comme dit ; la page de départ ne change pas, prise après son changement du lot W1) ; première ligne de bande « Nouvel écran · “Nouvelle commande” de Montreuil, brouillon sans numéro ; état “rempli” », puis une ligne par changement, chacune avec sa règle ; quatre images (clair et sombre, 1 280 et 390 px) · points QL4 · ids Z130, Z127, Z128, Z131
  - Ajout · nouvel écran : « Nouvelle commande » de Montreuil, brouillon sans numéro ; état « rempli » ; à 390 px : une colonne (achats-et-stock.md l. 117 ; demandes-repetees.md l. 34)
  - Changé · « Nouvelle facture d’achat » → « Nouvelle commande » (achats-et-stock.md l. 117)
  - Retiré · les champs de la facture d’achat (« N° de facture du fournisseur * », « Date de la facture du fournisseur * », « Escompte obtenu », « Pièce du fournisseur », « Lot d’occasion à inscrire au livre de police ») et « CHG-USBC20 · Chargeur USB-C 20 W », « CAB-USBC1 · Câble USB-C 1 m », leurs quantités, PU HT et totaux, « Total de la facture d’achat (à payer au fournisseur) : 1 035,24 € (862,70 € HT, 172,54 € de TVA) » et la ligne 20 % du tableau « TVA par taux » (achats-et-stock.md l. 117 (une commande n’est pas un achat) ; nouveau-piliqi.md l. 41 (erreur visible sur un seul écran))
  - Ajout · textes de cet état : « Caisse Pro Solutions » ; « Carte microSD 128 Go » ; « SD-128 » ; « 28 » ; « PU HT indicatif » ; « Enregistrer le brouillon » ; « Envoyer la commande » (achats-et-stock.md l. 117 ; demandes-repetees.md l. 34)
- **`images-module-05/N5.12-nouvelle-commande-refus-sans-fournisseur.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · nouvel écran à créer depuis images-module-1d/images-module-05-E5.5-totaux-par-taux.html (recopiée, puis changée comme dit ; la page de départ ne change pas, prise après son changement du lot W1) ; première ligne de bande « Nouvel écran · “Nouvelle commande” de Montreuil, brouillon sans numéro ; état “refus” », puis une ligne par changement, chacune avec sa règle ; quatre images (clair et sombre, 1 280 et 390 px) · points QL4 · ids Z132, Z127, Z128, Z133
  - Ajout · nouvel écran : « Nouvelle commande » de Montreuil, brouillon sans numéro ; état « refus » ; à 390 px : une colonne (achats-et-stock.md l. 117 ; demandes-repetees.md l. 34)
  - Changé · « Nouvelle facture d’achat » → « Nouvelle commande » (achats-et-stock.md l. 117)
  - Retiré · les champs de la facture d’achat (« N° de facture du fournisseur * », « Date de la facture du fournisseur * », « Escompte obtenu », « Pièce du fournisseur », « Lot d’occasion à inscrire au livre de police ») et « CHG-USBC20 · Chargeur USB-C 20 W », « CAB-USBC1 · Câble USB-C 1 m », leurs quantités, PU HT et totaux, « Total de la facture d’achat (à payer au fournisseur) : 1 035,24 € (862,70 € HT, 172,54 € de TVA) » et la ligne 20 % du tableau « TVA par taux » (achats-et-stock.md l. 117 (une commande n’est pas un achat) ; nouveau-piliqi.md l. 41 (erreur visible sur un seul écran))
  - Ajout · textes de cet état : « Choisissez le fournisseur de la commande. » (achats-et-stock.md l. 117 ; demandes-repetees.md l. 34)

### W1b · Pages sœurs des écrans de W1, qui a ses 35 pages : nouvelle facture d’achat (E5.5), liste et fiche d’achat (E5.4, E5.6), prix de vente (E5.9)

- **`images-module-1d/images-module-05-E5.5-acquisition-ue.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · page à part existante de images-module-1d/, corrigée à sa place ; sa page d’origine (images-module-05/E5.5-acquisition-ue.html) ne change pas ; quatre images recapturées ; page sœur de images-module-1d/images-module-05-E5.5-totaux-par-taux.html : même ajout (freres_w.py) · points QL3, QL4 · ids Z006, Z007, Z008
  - Ajout · après « Date de la facture du fournisseur * », le champ facultatif « Échéance » et son aide « La date d’échéance écrite sur la facture du fournisseur, s’il en a une. » (prix-et-tva-des-achats.md l. 22 (échéance facultative, celle qu’écrit la facture du fournisseur))
  - Ajout · après « N° de facture du fournisseur * », le champ facultatif « N° du bon de commande » (achats-et-stock.md l. 117 (« Reprendre une commande » recopie son numéro dans le champ du bon de commande))
  - Ajout · bouton « Reprendre une commande » en tête du formulaire, à côté du fournisseur (achats-et-stock.md l. 117)
- **`images-module-1d/images-module-05-E5.5-code-barres.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · page à part existante de images-module-1d/, corrigée à sa place ; sa page d’origine (images-module-05/E5.5-code-barres.html) ne change pas ; quatre images recapturées ; page sœur de images-module-1d/images-module-05-E5.5-totaux-par-taux.html : même ajout (freres_w.py) · points QL3, QL4 · ids Z006, Z007, Z008
  - Ajout · après « Date de la facture du fournisseur * », le champ facultatif « Échéance » et son aide « La date d’échéance écrite sur la facture du fournisseur, s’il en a une. » (prix-et-tva-des-achats.md l. 22 (échéance facultative, celle qu’écrit la facture du fournisseur))
  - Ajout · après « N° de facture du fournisseur * », le champ facultatif « N° du bon de commande » (achats-et-stock.md l. 117 (« Reprendre une commande » recopie son numéro dans le champ du bon de commande))
  - Ajout · bouton « Reprendre une commande » en tête du formulaire, à côté du fournisseur (achats-et-stock.md l. 117)
- **`images-module-1d/images-module-05-E5.5-creer-produit-prix-impose.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · page à part existante de images-module-1d/, corrigée à sa place ; sa page d’origine (images-module-05/E5.5-creer-produit-prix-impose.html) ne change pas ; quatre images recapturées ; page sœur de images-module-1d/images-module-05-E5.5-totaux-par-taux.html : même ajout (freres_w.py) · points QL3, QL4 · ids Z006, Z007, Z008
  - Ajout · après « Date de la facture du fournisseur * », le champ facultatif « Échéance » et son aide « La date d’échéance écrite sur la facture du fournisseur, s’il en a une. » (prix-et-tva-des-achats.md l. 22 (échéance facultative, celle qu’écrit la facture du fournisseur))
  - Ajout · après « N° de facture du fournisseur * », le champ facultatif « N° du bon de commande » (achats-et-stock.md l. 117 (« Reprendre une commande » recopie son numéro dans le champ du bon de commande))
  - Ajout · bouton « Reprendre une commande » en tête du formulaire, à côté du fournisseur (achats-et-stock.md l. 117)
- **`images-module-1d/images-module-05-E5.5-creer-produit.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · page à part existante de images-module-1d/, corrigée à sa place ; sa page d’origine (images-module-05/E5.5-creer-produit.html) ne change pas ; quatre images recapturées ; page sœur de images-module-1d/images-module-05-E5.5-totaux-par-taux.html : même ajout (freres_w.py) · points QL3, QL4 · ids Z006, Z007, Z008
  - Ajout · après « Date de la facture du fournisseur * », le champ facultatif « Échéance » et son aide « La date d’échéance écrite sur la facture du fournisseur, s’il en a une. » (prix-et-tva-des-achats.md l. 22 (échéance facultative, celle qu’écrit la facture du fournisseur))
  - Ajout · après « N° de facture du fournisseur * », le champ facultatif « N° du bon de commande » (achats-et-stock.md l. 117 (« Reprendre une commande » recopie son numéro dans le champ du bon de commande))
  - Ajout · bouton « Reprendre une commande » en tête du formulaire, à côté du fournisseur (achats-et-stock.md l. 117)
- **`images-module-1d/images-module-05-E5.5-doublon-averti.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · page à part existante de images-module-1d/, corrigée à sa place ; sa page d’origine (images-module-05/E5.5-doublon-averti.html) ne change pas ; quatre images recapturées ; page sœur de images-module-1d/images-module-05-E5.5-totaux-par-taux.html : même ajout (freres_w.py) · points QL3, QL4 · ids Z006, Z007, Z008
  - Ajout · après « Date de la facture du fournisseur * », le champ facultatif « Échéance » et son aide « La date d’échéance écrite sur la facture du fournisseur, s’il en a une. » (prix-et-tva-des-achats.md l. 22 (échéance facultative, celle qu’écrit la facture du fournisseur))
  - Ajout · après « N° de facture du fournisseur * », le champ facultatif « N° du bon de commande » (achats-et-stock.md l. 117 (« Reprendre une commande » recopie son numéro dans le champ du bon de commande))
  - Ajout · bouton « Reprendre une commande » en tête du formulaire, à côté du fournisseur (achats-et-stock.md l. 117)
- **`images-module-1d/images-module-05-E5.5-doublon-refuse.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · page à part existante de images-module-1d/, corrigée à sa place ; sa page d’origine (images-module-05/E5.5-doublon-refuse.html) ne change pas ; quatre images recapturées ; page sœur de images-module-1d/images-module-05-E5.5-totaux-par-taux.html : même ajout (freres_w.py) · points QL3, QL4 · ids Z006, Z007, Z008
  - Ajout · après « Date de la facture du fournisseur * », le champ facultatif « Échéance » et son aide « La date d’échéance écrite sur la facture du fournisseur, s’il en a une. » (prix-et-tva-des-achats.md l. 22 (échéance facultative, celle qu’écrit la facture du fournisseur))
  - Ajout · après « N° de facture du fournisseur * », le champ facultatif « N° du bon de commande » (achats-et-stock.md l. 117 (« Reprendre une commande » recopie son numéro dans le champ du bon de commande))
  - Ajout · bouton « Reprendre une commande » en tête du formulaire, à côté du fournisseur (achats-et-stock.md l. 117)
- **`images-module-1d/images-module-05-E5.5-escompte-franchise.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · page à part existante de images-module-1d/, corrigée à sa place ; sa page d’origine (images-module-05/E5.5-escompte-franchise.html) ne change pas ; quatre images recapturées ; page sœur de images-module-1d/images-module-05-E5.5-totaux-par-taux.html : même ajout (freres_w.py) · points QL3, QL4 · ids Z006, Z007, Z008
  - Ajout · après « Date de la facture du fournisseur * », le champ facultatif « Échéance » et son aide « La date d’échéance écrite sur la facture du fournisseur, s’il en a une. » (prix-et-tva-des-achats.md l. 22 (échéance facultative, celle qu’écrit la facture du fournisseur))
  - Ajout · après « N° de facture du fournisseur * », le champ facultatif « N° du bon de commande » (achats-et-stock.md l. 117 (« Reprendre une commande » recopie son numéro dans le champ du bon de commande))
  - Ajout · bouton « Reprendre une commande » en tête du formulaire, à côté du fournisseur (achats-et-stock.md l. 117)
- **`images-module-1d/images-module-05-E5.5-importation-usd.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · page à part existante de images-module-1d/, corrigée à sa place ; sa page d’origine (images-module-05/E5.5-importation-usd.html) ne change pas ; quatre images recapturées ; page sœur de images-module-1d/images-module-05-E5.5-totaux-par-taux.html : même ajout (freres_w.py) · points QL3, QL4 · ids Z006, Z007, Z008
  - Ajout · après « Date de la facture du fournisseur * », le champ facultatif « Échéance » et son aide « La date d’échéance écrite sur la facture du fournisseur, s’il en a une. » (prix-et-tva-des-achats.md l. 22 (échéance facultative, celle qu’écrit la facture du fournisseur))
  - Ajout · après « N° de facture du fournisseur * », le champ facultatif « N° du bon de commande » (achats-et-stock.md l. 117 (« Reprendre une commande » recopie son numéro dans le champ du bon de commande))
  - Ajout · bouton « Reprendre une commande » en tête du formulaire, à côté du fournisseur (achats-et-stock.md l. 117)
- **`images-module-1d/images-module-05-E5.5-mentions-et-refus.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · page à part existante de images-module-1d/, corrigée à sa place ; sa page d’origine (images-module-05/E5.5-mentions-et-refus.html) ne change pas ; quatre images recapturées ; page sœur de images-module-1d/images-module-05-E5.5-totaux-par-taux.html : même ajout (freres_w.py) · points QL3, QL4 · ids Z006, Z007, Z008
  - Ajout · après « Date de la facture du fournisseur * », le champ facultatif « Échéance » et son aide « La date d’échéance écrite sur la facture du fournisseur, s’il en a une. » (prix-et-tva-des-achats.md l. 22 (échéance facultative, celle qu’écrit la facture du fournisseur))
  - Ajout · après « N° de facture du fournisseur * », le champ facultatif « N° du bon de commande » (achats-et-stock.md l. 117 (« Reprendre une commande » recopie son numéro dans le champ du bon de commande))
  - Ajout · bouton « Reprendre une commande » en tête du formulaire, à côté du fournisseur (achats-et-stock.md l. 117)
- **`images-module-1d/images-module-05-E5.5-totaux-tva-a-verifier.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · page à part existante de images-module-1d/, corrigée à sa place ; sa page d’origine (images-module-05/E5.5-totaux-tva-a-verifier.html) ne change pas ; quatre images recapturées ; page sœur de images-module-1d/images-module-05-E5.5-totaux-par-taux.html : même ajout (freres_w.py) · points QL3, QL4 · ids Z006, Z007, Z008
  - Ajout · après « Date de la facture du fournisseur * », le champ facultatif « Échéance » et son aide « La date d’échéance écrite sur la facture du fournisseur, s’il en a une. » (prix-et-tva-des-achats.md l. 22 (échéance facultative, celle qu’écrit la facture du fournisseur))
  - Ajout · après « N° de facture du fournisseur * », le champ facultatif « N° du bon de commande » (achats-et-stock.md l. 117 (« Reprendre une commande » recopie son numéro dans le champ du bon de commande))
  - Ajout · bouton « Reprendre une commande » en tête du formulaire, à côté du fournisseur (achats-et-stock.md l. 117)
- **`images-module-1d/images-module-05-E5.5-tva-a-la-main.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · page à part existante de images-module-1d/, corrigée à sa place ; sa page d’origine (images-module-05/E5.5-tva-a-la-main.html) ne change pas ; quatre images recapturées ; page sœur de images-module-1d/images-module-05-E5.5-totaux-par-taux.html : même ajout (freres_w.py) · points QL3, QL4 · ids Z006, Z007, Z008
  - Ajout · après « Date de la facture du fournisseur * », le champ facultatif « Échéance » et son aide « La date d’échéance écrite sur la facture du fournisseur, s’il en a une. » (prix-et-tva-des-achats.md l. 22 (échéance facultative, celle qu’écrit la facture du fournisseur))
  - Ajout · après « N° de facture du fournisseur * », le champ facultatif « N° du bon de commande » (achats-et-stock.md l. 117 (« Reprendre une commande » recopie son numéro dans le champ du bon de commande))
  - Ajout · bouton « Reprendre une commande » en tête du formulaire, à côté du fournisseur (achats-et-stock.md l. 117)
- **`images-module-20b/F20b.2-E5.5-acquisition-ue-piece.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · à sa place (page de Claude), quatre images recapturées ; page sœur de images-module-1d/images-module-05-E5.5-totaux-par-taux.html : même ajout (freres_w.py) · points QL3, QL4 · ids Z006, Z007, Z008
  - Ajout · après « Date de la facture du fournisseur * », le champ facultatif « Échéance » et son aide « La date d’échéance écrite sur la facture du fournisseur, s’il en a une. » (prix-et-tva-des-achats.md l. 22 (échéance facultative, celle qu’écrit la facture du fournisseur))
  - Ajout · après « N° de facture du fournisseur * », le champ facultatif « N° du bon de commande » (achats-et-stock.md l. 117 (« Reprendre une commande » recopie son numéro dans le champ du bon de commande))
  - Ajout · bouton « Reprendre une commande » en tête du formulaire, à côté du fournisseur (achats-et-stock.md l. 117)
- **`images-module-20b/F20b.2-E5.5-code-barres-piece.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · à sa place (page de Claude), quatre images recapturées ; page sœur de images-module-1d/images-module-05-E5.5-totaux-par-taux.html : même ajout (freres_w.py) · points QL3, QL4 · ids Z006, Z007, Z008
  - Ajout · après « Date de la facture du fournisseur * », le champ facultatif « Échéance » et son aide « La date d’échéance écrite sur la facture du fournisseur, s’il en a une. » (prix-et-tva-des-achats.md l. 22 (échéance facultative, celle qu’écrit la facture du fournisseur))
  - Ajout · après « N° de facture du fournisseur * », le champ facultatif « N° du bon de commande » (achats-et-stock.md l. 117 (« Reprendre une commande » recopie son numéro dans le champ du bon de commande))
  - Ajout · bouton « Reprendre une commande » en tête du formulaire, à côté du fournisseur (achats-et-stock.md l. 117)
- **`images-module-20b/F20b.2-E5.5-creer-produit-piece.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · à sa place (page de Claude), quatre images recapturées ; page sœur de images-module-1d/images-module-05-E5.5-totaux-par-taux.html : même ajout (freres_w.py) · points QL3, QL4 · ids Z006, Z007, Z008
  - Ajout · après « Date de la facture du fournisseur * », le champ facultatif « Échéance » et son aide « La date d’échéance écrite sur la facture du fournisseur, s’il en a une. » (prix-et-tva-des-achats.md l. 22 (échéance facultative, celle qu’écrit la facture du fournisseur))
  - Ajout · après « N° de facture du fournisseur * », le champ facultatif « N° du bon de commande » (achats-et-stock.md l. 117 (« Reprendre une commande » recopie son numéro dans le champ du bon de commande))
  - Ajout · bouton « Reprendre une commande » en tête du formulaire, à côté du fournisseur (achats-et-stock.md l. 117)
- **`images-module-20b/F20b.2-E5.5-creer-produit-prix-impose-piece.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · à sa place (page de Claude), quatre images recapturées ; page sœur de images-module-1d/images-module-05-E5.5-totaux-par-taux.html : même ajout (freres_w.py) · points QL3, QL4 · ids Z006, Z007, Z008
  - Ajout · après « Date de la facture du fournisseur * », le champ facultatif « Échéance » et son aide « La date d’échéance écrite sur la facture du fournisseur, s’il en a une. » (prix-et-tva-des-achats.md l. 22 (échéance facultative, celle qu’écrit la facture du fournisseur))
  - Ajout · après « N° de facture du fournisseur * », le champ facultatif « N° du bon de commande » (achats-et-stock.md l. 117 (« Reprendre une commande » recopie son numéro dans le champ du bon de commande))
  - Ajout · bouton « Reprendre une commande » en tête du formulaire, à côté du fournisseur (achats-et-stock.md l. 117)
- **`images-module-20b/F20b.2-E5.5-doublon-averti-piece.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · à sa place (page de Claude), quatre images recapturées ; page sœur de images-module-1d/images-module-05-E5.5-totaux-par-taux.html : même ajout (freres_w.py) · points QL3, QL4 · ids Z006, Z007, Z008
  - Ajout · après « Date de la facture du fournisseur * », le champ facultatif « Échéance » et son aide « La date d’échéance écrite sur la facture du fournisseur, s’il en a une. » (prix-et-tva-des-achats.md l. 22 (échéance facultative, celle qu’écrit la facture du fournisseur))
  - Ajout · après « N° de facture du fournisseur * », le champ facultatif « N° du bon de commande » (achats-et-stock.md l. 117 (« Reprendre une commande » recopie son numéro dans le champ du bon de commande))
  - Ajout · bouton « Reprendre une commande » en tête du formulaire, à côté du fournisseur (achats-et-stock.md l. 117)
- **`images-module-20b/F20b.2-E5.5-doublon-refuse-piece.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · à sa place (page de Claude), quatre images recapturées ; page sœur de images-module-1d/images-module-05-E5.5-totaux-par-taux.html : même ajout (freres_w.py) · points QL3, QL4 · ids Z006, Z007, Z008
  - Ajout · après « Date de la facture du fournisseur * », le champ facultatif « Échéance » et son aide « La date d’échéance écrite sur la facture du fournisseur, s’il en a une. » (prix-et-tva-des-achats.md l. 22 (échéance facultative, celle qu’écrit la facture du fournisseur))
  - Ajout · après « N° de facture du fournisseur * », le champ facultatif « N° du bon de commande » (achats-et-stock.md l. 117 (« Reprendre une commande » recopie son numéro dans le champ du bon de commande))
  - Ajout · bouton « Reprendre une commande » en tête du formulaire, à côté du fournisseur (achats-et-stock.md l. 117)
- **`images-module-20b/F20b.2-E5.5-escompte-franchise-piece.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · à sa place (page de Claude), quatre images recapturées ; page sœur de images-module-1d/images-module-05-E5.5-totaux-par-taux.html : même ajout (freres_w.py) · points QL3, QL4 · ids Z006, Z007, Z008
  - Ajout · après « Date de la facture du fournisseur * », le champ facultatif « Échéance » et son aide « La date d’échéance écrite sur la facture du fournisseur, s’il en a une. » (prix-et-tva-des-achats.md l. 22 (échéance facultative, celle qu’écrit la facture du fournisseur))
  - Ajout · après « N° de facture du fournisseur * », le champ facultatif « N° du bon de commande » (achats-et-stock.md l. 117 (« Reprendre une commande » recopie son numéro dans le champ du bon de commande))
  - Ajout · bouton « Reprendre une commande » en tête du formulaire, à côté du fournisseur (achats-et-stock.md l. 117)
- **`images-module-20b/F20b.2-E5.5-importation-usd-piece.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · à sa place (page de Claude), quatre images recapturées ; page sœur de images-module-1d/images-module-05-E5.5-totaux-par-taux.html : même ajout (freres_w.py) · points QL3, QL4 · ids Z006, Z007, Z008
  - Ajout · après « Date de la facture du fournisseur * », le champ facultatif « Échéance » et son aide « La date d’échéance écrite sur la facture du fournisseur, s’il en a une. » (prix-et-tva-des-achats.md l. 22 (échéance facultative, celle qu’écrit la facture du fournisseur))
  - Ajout · après « N° de facture du fournisseur * », le champ facultatif « N° du bon de commande » (achats-et-stock.md l. 117 (« Reprendre une commande » recopie son numéro dans le champ du bon de commande))
  - Ajout · bouton « Reprendre une commande » en tête du formulaire, à côté du fournisseur (achats-et-stock.md l. 117)
- **`images-module-20b/F20b.2-E5.5-mentions-et-refus-piece.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · à sa place (page de Claude), quatre images recapturées ; page sœur de images-module-1d/images-module-05-E5.5-totaux-par-taux.html : même ajout (freres_w.py) · points QL3, QL4 · ids Z006, Z007, Z008
  - Ajout · après « Date de la facture du fournisseur * », le champ facultatif « Échéance » et son aide « La date d’échéance écrite sur la facture du fournisseur, s’il en a une. » (prix-et-tva-des-achats.md l. 22 (échéance facultative, celle qu’écrit la facture du fournisseur))
  - Ajout · après « N° de facture du fournisseur * », le champ facultatif « N° du bon de commande » (achats-et-stock.md l. 117 (« Reprendre une commande » recopie son numéro dans le champ du bon de commande))
  - Ajout · bouton « Reprendre une commande » en tête du formulaire, à côté du fournisseur (achats-et-stock.md l. 117)
- **`images-module-20b/F20b.2-E5.5-totaux-tva-a-verifier-piece.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · à sa place (page de Claude), quatre images recapturées ; page sœur de images-module-1d/images-module-05-E5.5-totaux-par-taux.html : même ajout (freres_w.py) · points QL3, QL4 · ids Z006, Z007, Z008
  - Ajout · après « Date de la facture du fournisseur * », le champ facultatif « Échéance » et son aide « La date d’échéance écrite sur la facture du fournisseur, s’il en a une. » (prix-et-tva-des-achats.md l. 22 (échéance facultative, celle qu’écrit la facture du fournisseur))
  - Ajout · après « N° de facture du fournisseur * », le champ facultatif « N° du bon de commande » (achats-et-stock.md l. 117 (« Reprendre une commande » recopie son numéro dans le champ du bon de commande))
  - Ajout · bouton « Reprendre une commande » en tête du formulaire, à côté du fournisseur (achats-et-stock.md l. 117)
- **`images-module-20b/F20b.2-E5.5-tva-a-la-main-piece.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · à sa place (page de Claude), quatre images recapturées ; page sœur de images-module-1d/images-module-05-E5.5-totaux-par-taux.html : même ajout (freres_w.py) · points QL3, QL4 · ids Z006, Z007, Z008
  - Ajout · après « Date de la facture du fournisseur * », le champ facultatif « Échéance » et son aide « La date d’échéance écrite sur la facture du fournisseur, s’il en a une. » (prix-et-tva-des-achats.md l. 22 (échéance facultative, celle qu’écrit la facture du fournisseur))
  - Ajout · après « N° de facture du fournisseur * », le champ facultatif « N° du bon de commande » (achats-et-stock.md l. 117 (« Reprendre une commande » recopie son numéro dans le champ du bon de commande))
  - Ajout · bouton « Reprendre une commande » en tête du formulaire, à côté du fournisseur (achats-et-stock.md l. 117)
- **`images-module-1d/images-module-05-E5.4-liste-achats-lecture-seule.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · page à part existante de images-module-1d/, corrigée à sa place ; sa page d’origine (images-module-05/E5.4-liste-achats-lecture-seule.html) ne change pas ; quatre images recapturées ; page sœur de images-module-1d/images-module-05-E5.4-liste-achats.html, tranchée page par page (soeurs_tranchees.py) : la page n’a pas « Nouvelle facture d’achat » (lecture seule) : le bouton se place à côté du titre · points QL4 · ids Z064
  - Ajout · bouton « Commandes » à droite du titre « Factures d’achat », au-dessus du bandeau de la lecture seule ; il ouvre la liste des commandes, en consultation (QM149 : pas de colonne des échéances, voir les questions) (achats-et-stock.md l. 117 ; societe-et-etablissements.md l. 18 (consultation et téléchargements) ; abonnements-formules.md l. 36 (le bon de commande est dans chaque formule))
- **`images-module-1d/images-module-05-E5.5-facture-a-recevoir.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · page à part existante de images-module-1d/, corrigée à sa place ; sa page d’origine (images-module-05/E5.5-facture-a-recevoir.html) ne change pas ; quatre images recapturées ; page sœur de images-module-1d/images-module-05-E5.5-totaux-par-taux.html, tranchée page par page (soeurs_tranchees.py) : sans le champ « Échéance » : la facture du fournisseur, qui l’écrit, n’est pas encore là (prix-et-tva-des-achats.md l. 22 ; QM154) · points QL3, QL4 · ids Z065, Z008
  - Ajout · après « N° du bon de livraison * », le champ facultatif « N° du bon de commande » (achats-et-stock.md l. 117 (« Reprendre une commande » recopie son numéro dans le champ du bon de commande) ; achats-et-stock.md l. 28 (la facture à recevoir se valide sur le numéro et la date du bon de livraison))
  - Ajout · bouton « Reprendre une commande » en tête du formulaire, à côté du fournisseur (achats-et-stock.md l. 117)
- **`images-module-20b/F20b.2-E5.5-facture-a-recevoir-piece.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · à sa place (page de Claude), quatre images recapturées ; page sœur de images-module-1d/images-module-05-E5.5-totaux-par-taux.html, tranchée page par page (soeurs_tranchees.py) : même formulaire que images-module-1d/images-module-05-E5.5-facture-a-recevoir.html, pièce déposée ; sans le champ « Échéance » (prix-et-tva-des-achats.md l. 22 ; QM154) · points QL3, QL4 · ids Z065, Z008
  - Ajout · après « N° du bon de livraison * », le champ facultatif « N° du bon de commande » (achats-et-stock.md l. 117 (« Reprendre une commande » recopie son numéro dans le champ du bon de commande) ; achats-et-stock.md l. 28 (la facture à recevoir se valide sur le numéro et la date du bon de livraison))
  - Ajout · bouton « Reprendre une commande » en tête du formulaire, à côté du fournisseur (achats-et-stock.md l. 117)
- **`images-module-20/F20.8-E5.6-fiche-achat-bandeau-comptable.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · à sa place (page de Claude), quatre images recapturées ; page sœur de images-module-1d/images-module-05-E5.6-fiche-achat.html, tranchée page par page (soeurs_tranchees.py) : même achat ACH-MTR-2027-000088 que la page du plan, bandeau du cabinet · points QL3 · ids Z009, Z010, Z011
  - Ajout · après « Date de la facture du fournisseur 13/11/2027 », la ligne « Échéance 13/12/2027 » (prix-et-tva-des-achats.md l. 22 ; donnees-fixes-des-images.md l. 179)
  - Ajout · après « Total après avoirs fournisseur 1 037,71 € », la ligne « Restant à payer 864,76 € » et sa bulle « Ce que demande la facture du fournisseur : son HT, la TVA étant autoliquidée, net de ses avoirs fournisseur (926,62 € − 61,86 €). » (prix-et-tva-des-achats.md l. 22 (le restant à payer part du HT quand la TVA est autoliquidée, net des avoirs) ; donnees-fixes-des-images.md l. 179 ; calcul en centimes : 92 662 − 6 186 = 86 476)
  - Ajout · bouton « Noter le paiement » à côté de « Créer un avoir fournisseur » (comptabilite.md l. 94 ; prix-et-tva-des-achats.md l. 22)
- **`images-module-20/F20.8-E5.6-fiche-achat-bandeau-sans-comptable.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · à sa place (page de Claude), quatre images recapturées ; page sœur de images-module-1d/images-module-05-E5.6-fiche-achat.html, tranchée page par page (soeurs_tranchees.py) : même achat ACH-MTR-2027-000088 que la page du plan, bandeau sans comptable · points QL3 · ids Z009, Z010, Z011
  - Ajout · après « Date de la facture du fournisseur 13/11/2027 », la ligne « Échéance 13/12/2027 » (prix-et-tva-des-achats.md l. 22 ; donnees-fixes-des-images.md l. 179)
  - Ajout · après « Total après avoirs fournisseur 1 037,71 € », la ligne « Restant à payer 864,76 € » et sa bulle « Ce que demande la facture du fournisseur : son HT, la TVA étant autoliquidée, net de ses avoirs fournisseur (926,62 € − 61,86 €). » (prix-et-tva-des-achats.md l. 22 (le restant à payer part du HT quand la TVA est autoliquidée, net des avoirs) ; donnees-fixes-des-images.md l. 179 ; calcul en centimes : 92 662 − 6 186 = 86 476)
  - Ajout · bouton « Noter le paiement » à côté de « Créer un avoir fournisseur » (comptabilite.md l. 94 ; prix-et-tva-des-achats.md l. 22)
- **`images-module-1d/images-module-05-E5.6-fiche-achat-frais.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · page à part existante de images-module-1d/, corrigée à sa place ; sa page d’origine (images-module-05/E5.6-fiche-achat-frais.html) ne change pas ; quatre images recapturées ; page sœur de images-module-1d/images-module-05-E5.6-fiche-achat.html, tranchée page par page (soeurs_tranchees.py) : achat ACH-MTR-2027-000089 de Reconditionneur Atlantique, en France, sans avoir fournisseur · points QL3 · ids Z066, Z067, Z011
  - Ajout · après « Date de la facture du fournisseur 22/11/2027 », la ligne « Échéance 15/12/2027 » (QM153) (prix-et-tva-des-achats.md l. 22 ; données fixes proposées W1b)
  - Ajout · après « Total après avoirs fournisseur 2 143,97 € », la ligne « Restant à payer 2 143,97 € » et sa bulle « Ce que demande la facture du fournisseur : son TTC, qu’aucun avoir fournisseur ne réduit. » (QM153) (prix-et-tva-des-achats.md l. 22 (le restant à payer part du TTC, net des avoirs fournisseur) ; données fixes proposées W1b)
  - Ajout · bouton « Noter le paiement » à côté de « Créer un avoir fournisseur » (comptabilite.md l. 94 ; prix-et-tva-des-achats.md l. 22)
- **`images-module-20b/F20b.3-E5.6-fiche-achat-frais-piece-ouvrable.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · à sa place (page de Claude), quatre images recapturées ; page sœur de images-module-1d/images-module-05-E5.6-fiche-achat.html, tranchée page par page (soeurs_tranchees.py) : même achat ACH-MTR-2027-000089 que images-module-1d/images-module-05-E5.6-fiche-achat-frais.html, pièce ouvrable · points QL3 · ids Z066, Z067, Z011
  - Ajout · après « Date de la facture du fournisseur 22/11/2027 », la ligne « Échéance 15/12/2027 » (QM153) (prix-et-tva-des-achats.md l. 22 ; données fixes proposées W1b)
  - Ajout · après « Total après avoirs fournisseur 2 143,97 € », la ligne « Restant à payer 2 143,97 € » et sa bulle « Ce que demande la facture du fournisseur : son TTC, qu’aucun avoir fournisseur ne réduit. » (QM153) (prix-et-tva-des-achats.md l. 22 (le restant à payer part du TTC, net des avoirs fournisseur) ; données fixes proposées W1b)
  - Ajout · bouton « Noter le paiement » à côté de « Créer un avoir fournisseur » (comptabilite.md l. 94 ; prix-et-tva-des-achats.md l. 22)
- **`images-module-1d/images-module-05-E5.6-joindre-la-facture.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · page à part existante de images-module-1d/, corrigée à sa place ; sa page d’origine (images-module-05/E5.6-joindre-la-facture.html) ne change pas ; quatre images recapturées ; page sœur de images-module-1d/images-module-05-E5.6-fiche-achat.html, tranchée page par page (soeurs_tranchees.py) : la fiche de ACH-MTR-2027-000092, derrière la fenêtre, ne reçoit ni échéance, ni restant à payer, ni « Noter le paiement » : facture à recevoir (QM154) · points QL3, ACH92 · ids Z068, Z332
  - Ajout · dans la fenêtre « Joindre la facture », après « Date de la facture du fournisseur », le champ facultatif « Échéance » et son aide « La date d’échéance écrite sur la facture du fournisseur, s’il en a une. » (QM154) (prix-et-tva-des-achats.md l. 22 (échéance facultative, celle qu’écrit la facture du fournisseur) ; achats-et-stock.md l. 28 (« Joindre la facture » recopie le numéro, la date et les montants de la facture))
  - Changé · « Validée le 24/11/2027 » → « Validée le 01/12/2027 » : un achat « Facture à recevoir » se valide à la réception de son bon de livraison, BL-4471 du 01/12/2027 (Q5.4, option a) (achats-et-stock.md l. 28 ; nouveau-piliqi.md l. 41 (erreur visible sur un seul écran))
- **`images-module-1d/images-module-05-E5.9-essai-arrondi-au-dessus.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · page à part existante de images-module-1d/, corrigée à sa place ; sa page d’origine (images-module-05/E5.9-essai-arrondi-au-dessus.html) ne change pas ; quatre images recapturées ; page sœur de images-module-1d/images-module-05-E5.9-prix-de-vente.html, tranchée page par page (soeurs_tranchees.py) : mêmes paramètres de Montreuil que la page du plan, essai du barème arrondi au-dessus · points QL8 · ids Z012
  - Ajout · avant « Enregistrer », le bloc « Remise de fidélité » : « Seuil 500,00 € HT », « Remise 5 % », « En vigueur depuis le 01/11/2027 » et la phrase « Le cumul HT des ventes d’un client identifié, net des avoirs, se compte depuis sa dernière remise de fidélité ; rien ne s’écrit sur sa fiche. » (catalogue.md l. 83 ; abonnements-formules.md l. 36 (Étendue et Complète ; SAS Mobile Express est dans la Complète, donnees-fixes-des-images.md l. 188) ; donnees-fixes-des-images.md l. 185)
- **`images-module-1d/images-module-05-E5.9-prix-de-vente-lecture-seule.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · page à part à créer dans images-module-1d/ depuis images-module-05/E5.9-prix-de-vente-lecture-seule.html : bande qui commence par « Correction proposée », puis les lignes de la page d’origine telles quelles, puis les nouvelles ; l’original ne change pas ; quatre images ; page sœur de images-module-1d/images-module-05-E5.9-prix-de-vente.html, tranchée page par page (soeurs_tranchees.py) : le compte consulte le barème sans le régler (bandeau de la page) : le réglage de la remise de fidélité, dans les mêmes paramètres, se montre en lecture · points QL8 · ids Z069
  - Ajout · en lecture, comme le reste du barème que la page montre, avant « Enregistrer », le bloc « Remise de fidélité » : « Seuil 500,00 € HT », « Remise 5 % », « En vigueur depuis le 01/11/2027 » et la phrase « Le cumul HT des ventes d’un client identifié, net des avoirs, se compte depuis sa dernière remise de fidélité ; rien ne s’écrit sur sa fiche. » (catalogue.md l. 83 ; abonnements-formules.md l. 36 (Étendue et Complète ; SAS Mobile Express est dans la Complète, donnees-fixes-des-images.md l. 188) ; donnees-fixes-des-images.md l. 185)
- **`images-module-1d/images-module-05-E5.6-fiche-achat-a-recevoir.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · page à part existante de images-module-1d/, corrigée à sa place ; sa page d’origine (images-module-05/E5.6-fiche-achat-a-recevoir.html) ne change pas ; quatre images recapturées · points ACH92 · ids Z332
  - Changé · « Validée le 24/11/2027 » → « Validée le 01/12/2027 » : un achat « Facture à recevoir » se valide à la réception de son bon de livraison, BL-4471 du 01/12/2027 (Q5.4, option a) (achats-et-stock.md l. 28 ; nouveau-piliqi.md l. 41 (erreur visible sur un seul écran))

### W2 · Commandes (suite), factures répétées, logo et bon de livraison (parties 5, 6 et 7)

- **`images-module-1d/images-module-07-E7.4-factures-et-devis-validite-et-conditions.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · page à part existante de images-module-1d/, corrigée à sa place ; sa page d’origine (images-module-07/E7.4-factures-et-devis-validite-et-conditions.html) ne change pas ; quatre images recapturées · points QL5 · ids Z013
  - Ajout · avant « Enregistrer », le bloc « Logo » : « Aucun logo », le bouton « Déposer un logo » et l’aide « PNG ou JPEG, 1 Mo au plus. Il s’imprime en tête de vos factures, devis et avoirs en PDF, à gauche du nom de l’établissement. » (documents-de-vente.md l. 62 ; emails-audit-fichiers.md l. 86 ; donnees-fixes-des-images.md l. 181 (le logo se dépose à 17:50, après l’heure de cette image))
- **`images-module-1d/images-module-07-E7.6-fiche-facture-envois.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · page à part existante de images-module-1d/, corrigée à sa place ; sa page d’origine (images-module-07/E7.6-fiche-facture-envois.html) ne change pas ; quatre images recapturées · points QL7 · ids Z014
  - Ajout · bouton « Imprimer un bon de livraison » après « Envoyer par e-mail » (documents-de-vente.md l. 129 ; donnees-fixes-des-images.md l. 184)
- **`images-module-1d/images-module-07-E7.2-fiche-devis-accepte-envois.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · page à part existante de images-module-1d/, corrigée à sa place ; sa page d’origine (images-module-07/E7.2-fiche-devis-accepte-envois.html) ne change pas ; quatre images recapturées · points QL7 · ids Z015
  - Ajout · bouton « Imprimer un bon de livraison » après « Transformer en facture » (le devis accepté porte deux produits, ECO-BT et SD-128) (documents-de-vente.md l. 129)
- **`images-module-1d/images-module-07-E7.6-facture-envoyer-par-e-mail-premier-envoi.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · page à part existante de images-module-1d/, corrigée à sa place ; sa page d’origine (images-module-07/E7.6-facture-envoyer-par-e-mail-premier-envoi.html) ne change pas ; quatre images recapturées ; page sœur de images-module-1d/images-module-07-E7.6-fiche-facture-envois.html, tranchée page par page (soeurs_tranchees.py) : même facture FAC-MTR-2027-000394 que la page du plan (CAB-USBC1, COQ-IP15 : des biens), fenêtre « Envoyer par e-mail » par-dessus · points QL7 · ids Z014
  - Ajout · bouton « Imprimer un bon de livraison » après « Envoyer par e-mail » (documents-de-vente.md l. 129 ; donnees-fixes-des-images.md l. 184)
- **`images-module-1d/images-module-07-E7.2-fiche-devis-accepte-retractation.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · page à part existante de images-module-1d/, corrigée à sa place ; sa page d’origine (images-module-07/E7.2-fiche-devis-accepte-retractation.html) ne change pas ; quatre images recapturées ; page sœur de images-module-1d/images-module-07-E7.2-fiche-devis-accepte-envois.html, tranchée page par page (soeurs_tranchees.py) : devis accepté, délai de rétractation en cours : la règle n’attend pas la fin du délai · points QL7 · ids Z070
  - Ajout · bouton « Imprimer un bon de livraison » après « Transformer en facture » (le devis accepté DEV-MTR-2027-000079 porte deux produits, ECR-A15 et FILM-A15, et un service, que le bon n’imprime pas) (documents-de-vente.md l. 129)
- **`images-module-05/N5.13-proposer-depuis-le-stock-bas-vide.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · nouvel écran à créer depuis images-module-1d/images-module-05-E5.5-totaux-par-taux.html (recopiée, puis changée comme dit ; la page de départ ne change pas, prise après son changement du lot W1) ; première ligne de bande « Nouvel écran · fenêtre “Proposer depuis le stock bas” de la commande à Caisse Pro Solutions ; état “vide” », puis une ligne par changement, chacune avec sa règle ; quatre images (clair et sombre, 1 280 et 390 px) · points QL4 · ids Z134, Z135, Z136
  - Ajout · nouvel écran : fenêtre « Proposer depuis le stock bas » de la commande à Caisse Pro Solutions ; état « vide » ; à 390 px : une ligne par produit (achats-et-stock.md l. 117 ; abonnements-formules.md l. 24 et l. 36 (QM140))
  - Changé · fond : la page de départ prise comme N5.12-nouvelle-commande la montre (titre “Nouvelle commande”, Caisse Pro Solutions choisi, sans les champs ni les lignes de la facture d’achat) (achats-et-stock.md l. 117 ; nouveau-piliqi.md l. 41 (erreur visible sur un seul écran))
  - Ajout · textes de cet état : « Aucun produit de ce fournisseur n’est sous son seuil. » (achats-et-stock.md l. 117 ; abonnements-formules.md l. 24 et l. 36 (QM140))
- **`images-module-05/N5.13-proposer-depuis-le-stock-bas.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · nouvel écran à créer depuis images-module-1d/images-module-05-E5.5-totaux-par-taux.html (recopiée, puis changée comme dit ; la page de départ ne change pas, prise après son changement du lot W1) ; première ligne de bande « Nouvel écran · fenêtre “Proposer depuis le stock bas” de la commande à Caisse Pro Solutions ; état “rempli” », puis une ligne par changement, chacune avec sa règle ; quatre images (clair et sombre, 1 280 et 390 px) · points QL4 · ids Z138, Z135, Z139
  - Ajout · nouvel écran : fenêtre « Proposer depuis le stock bas » de la commande à Caisse Pro Solutions ; état « rempli » ; à 390 px : une ligne par produit (achats-et-stock.md l. 117 ; abonnements-formules.md l. 24 et l. 36 (QM140))
  - Changé · fond : la page de départ prise comme N5.12-nouvelle-commande la montre (titre “Nouvelle commande”, Caisse Pro Solutions choisi, sans les champs ni les lignes de la facture d’achat) (achats-et-stock.md l. 117 ; nouveau-piliqi.md l. 41 (erreur visible sur un seul écran))
  - Ajout · textes de cet état : « SD-128 » ; « Ventes des 28 jours 26 » ; « Seuil 3 » ; « Stock 1 » ; « Commandé 0 » ; « Proposé 28 » ; « Ajouter à la commande » (achats-et-stock.md l. 117 ; abonnements-formules.md l. 24 et l. 36 (QM140))
- **`images-module-05/N5.13-proposer-depuis-le-stock-bas-formule-legere.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · nouvel écran à créer depuis images-module-1d/images-module-05-E5.5-totaux-par-taux.html (recopiée, puis changée comme dit ; la page de départ ne change pas, prise après son changement du lot W1) ; première ligne de bande « Nouvel écran · fenêtre “Proposer depuis le stock bas” de la commande à Caisse Pro Solutions ; état “refus” », puis une ligne par changement, chacune avec sa règle ; quatre images (clair et sombre, 1 280 et 390 px) · points QL4 · ids Z140, Z135, Z141, Z142
  - Ajout · nouvel écran : fenêtre « Proposer depuis le stock bas » de la commande à Caisse Pro Solutions ; état « refus », la société dans la Simple ou l’Essentielle ; à 390 px : une ligne par produit (achats-et-stock.md l. 117 ; abonnements-formules.md l. 24, l. 36 et l. 42 (QM140, QM181))
  - Changé · fond : la page de départ prise comme N5.12-nouvelle-commande la montre (titre “Nouvelle commande”, Caisse Pro Solutions choisi, sans les champs ni les lignes de la facture d’achat) (achats-et-stock.md l. 117 ; nouveau-piliqi.md l. 41 (erreur visible sur un seul écran))
  - Changé · sans fenêtre : la nouvelle commande de N5.12 seule, sans le lien “Proposer depuis le stock bas”, qu’aucune phrase ne remplace : la Simple et l’Essentielle n’ont pas les quantités proposées depuis le stock bas (QM140, QM181) (abonnements-formules.md l. 24, l. 36 et l. 42 ; données fixes proposées W6)
  - Ajout · textes de cet état : « Nouvelle commande » ; « Caisse Pro Solutions » (achats-et-stock.md l. 117 ; abonnements-formules.md l. 24, l. 36 et l. 42 (QM140, QM181))
- **`images-module-05/N5.14-commande-brouillon.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · nouvel écran à créer depuis images-module-1d/images-module-05-E5.6-fiche-achat.html (recopiée, puis changée comme dit ; la page de départ ne change pas, prise après son changement du lot W1) ; première ligne de bande « Nouvel écran · fiche de la commande BC-MTR-2027-000001, son envoi et son PDF ; état “vide” », puis une ligne par changement, chacune avec sa règle ; quatre images (clair et sombre, 1 280 et 390 px) · points QL4 · ids Z143, Z144, Z145, Z146, Z147
  - Ajout · nouvel écran : fiche de la commande BC-MTR-2027-000001, son envoi et son PDF ; état « vide » ; à 390 px : une colonne (achats-et-stock.md l. 117)
  - Changé · « ACH-MTR-2027-000088 » → « BC-MTR-2027-000001 », dans le titre et le fil (achats-et-stock.md l. 117 ; donnees-fixes-des-images.md l. 180)
  - Retiré · les blocs de la facture d’achat (Mobilteile Großhandel GmbH, nature, monnaie, TVA, pièce, avoirs fournisseur, paiements) et ses boutons, dont « Créer un avoir fournisseur » (nouveau-piliqi.md l. 41 (erreur visible sur un seul écran))
  - Ajout · textes de cet état : « Brouillon » ; « Envoyer la commande » (achats-et-stock.md l. 117)
  - Ajout · pastilles : « Brouillon » en neutre (ecrans.md l. 65 ; etude-u/etats-et-couleurs.md (QM94, option a))
- **`images-module-05/N5.14-commande.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · nouvel écran à créer depuis images-module-1d/images-module-05-E5.6-fiche-achat.html (recopiée, puis changée comme dit ; la page de départ ne change pas, prise après son changement du lot W1) ; première ligne de bande « Nouvel écran · fiche de la commande BC-MTR-2027-000001, son envoi et son PDF ; état “rempli” », puis une ligne par changement, chacune avec sa règle ; quatre images (clair et sombre, 1 280 et 390 px) · points QL4 · ids Z148, Z144, Z145, Z149, Z122
  - Ajout · nouvel écran : fiche de la commande BC-MTR-2027-000001, son envoi et son PDF ; état « rempli » ; à 390 px : une colonne (achats-et-stock.md l. 117)
  - Changé · « ACH-MTR-2027-000088 » → « BC-MTR-2027-000001 », dans le titre et le fil (achats-et-stock.md l. 117 ; donnees-fixes-des-images.md l. 180)
  - Retiré · les blocs de la facture d’achat (Mobilteile Großhandel GmbH, nature, monnaie, TVA, pièce, avoirs fournisseur, paiements) et ses boutons, dont « Créer un avoir fournisseur » (nouveau-piliqi.md l. 41 (erreur visible sur un seul écran))
  - Ajout · textes de cet état : « BC-MTR-2027-000001 » ; « Envoyée » ; « Envoyée le 03/12/2027 à 16:05 » ; « factures@caisseprosolut.example » ; « Télécharger le PDF » ; « Annuler la commande » ; « Reçu 0 sur 28 » (achats-et-stock.md l. 117)
  - Ajout · pastilles : « Envoyée » en bleu (ecrans.md l. 65 ; etude-u/etats-et-couleurs.md (QM94, option a))
- **`images-module-05/N5.14-commande-refus-annuler.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · nouvel écran à créer depuis images-module-1d/images-module-05-E5.6-fiche-achat.html (recopiée, puis changée comme dit ; la page de départ ne change pas, prise après son changement du lot W1) ; première ligne de bande « Nouvel écran · fiche de la commande BC-MTR-2027-000001, son envoi et son PDF ; état “refus” », puis une ligne par changement, chacune avec sa règle ; quatre images (clair et sombre, 1 280 et 390 px) · points QL4 · ids Z150, Z144, Z145, Z151
  - Ajout · nouvel écran : fiche de la commande BC-MTR-2027-000001, son envoi et son PDF ; état « refus » ; à 390 px : une colonne (achats-et-stock.md l. 117)
  - Changé · « ACH-MTR-2027-000088 » → « BC-MTR-2027-000001 », dans le titre et le fil (achats-et-stock.md l. 117 ; donnees-fixes-des-images.md l. 180)
  - Retiré · les blocs de la facture d’achat (Mobilteile Großhandel GmbH, nature, monnaie, TVA, pièce, avoirs fournisseur, paiements) et ses boutons, dont « Créer un avoir fournisseur » (nouveau-piliqi.md l. 41 (erreur visible sur un seul écran))
  - Ajout · textes de cet état : « Une commande reçue en partie ne s’annule plus. » (achats-et-stock.md l. 117)
- **`images-module-05/N5.15-reprendre-une-commande-vide.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · nouvel écran à créer depuis images-module-1d/images-module-05-E5.5-totaux-par-taux.html (recopiée, puis changée comme dit ; la page de départ ne change pas, prise après son changement du lot W1) ; première ligne de bande « Nouvel écran · “Reprendre une commande” dans une nouvelle facture d’achat de Caisse Pro Solutions, pas encore enregistrée ; état “vide” », puis une ligne par changement, chacune avec sa règle ; quatre images (clair et sombre, 1 280 et 390 px) · points QL4 · ids Z152, Z153, Z154, Z155
  - Ajout · nouvel écran : « Reprendre une commande » dans une nouvelle facture d’achat de Caisse Pro Solutions, pas encore enregistrée ; état « vide » ; à 390 px : une ligne par produit (achats-et-stock.md l. 117)
  - Retiré · « CHG-USBC20 · Chargeur USB-C 20 W », « CAB-USBC1 · Câble USB-C 1 m », leurs quantités, PU HT et totaux, « Total de la facture d’achat (à payer au fournisseur) : 1 035,24 € (862,70 € HT, 172,54 € de TVA) » et la ligne 20 % du tableau « TVA par taux » : la facture n’a encore aucune ligne ; la fenêtre « Reprendre une commande » s’ouvre par-dessus le formulaire tel que le lot W1 le change (nouveau-piliqi.md l. 41 (erreur visible sur un seul écran) ; achats-et-stock.md l. 117)
  - Changé · « Fournisseur * » : Caisse Pro Solutions choisi (donnees-fixes-des-images.md l. 180)
  - Ajout · textes de cet état : « Aucune commande envoyée de ce fournisseur. » (achats-et-stock.md l. 117)
- **`images-module-05/N5.15-reprendre-une-commande.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · nouvel écran à créer depuis images-module-1d/images-module-05-E5.5-totaux-par-taux.html (recopiée, puis changée comme dit ; la page de départ ne change pas, prise après son changement du lot W1) ; première ligne de bande « Nouvel écran · “Reprendre une commande” dans une nouvelle facture d’achat de Caisse Pro Solutions, pas encore enregistrée ; état “rempli” », puis une ligne par changement, chacune avec sa règle ; quatre images (clair et sombre, 1 280 et 390 px) · points QL4 · ids Z156, Z153, Z154, Z157
  - Ajout · nouvel écran : « Reprendre une commande » dans une nouvelle facture d’achat de Caisse Pro Solutions, pas encore enregistrée ; état « rempli » ; à 390 px : une ligne par produit (achats-et-stock.md l. 117)
  - Retiré · « CHG-USBC20 · Chargeur USB-C 20 W », « CAB-USBC1 · Câble USB-C 1 m », leurs quantités, PU HT et totaux, « Total de la facture d’achat (à payer au fournisseur) : 1 035,24 € (862,70 € HT, 172,54 € de TVA) » et la ligne 20 % du tableau « TVA par taux » : la facture n’a encore aucune ligne ; la fenêtre « Reprendre une commande » s’ouvre par-dessus le formulaire tel que le lot W1 le change (nouveau-piliqi.md l. 41 (erreur visible sur un seul écran) ; achats-et-stock.md l. 117)
  - Changé · « Fournisseur * » : Caisse Pro Solutions choisi (donnees-fixes-des-images.md l. 180)
  - Ajout · textes de cet état : « Reprendre une commande » ; « BC-MTR-2027-000001 » ; « N° du bon de commande » ; « SD-128 » ; « 28 » (achats-et-stock.md l. 117)
- **`images-module-05/N5.15-reprendre-une-commande-quantite-au-dessus.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · nouvel écran à créer depuis images-module-1d/images-module-05-E5.5-totaux-par-taux.html (recopiée, puis changée comme dit ; la page de départ ne change pas, prise après son changement du lot W1) ; première ligne de bande « Nouvel écran · “Reprendre une commande” dans une nouvelle facture d’achat de Caisse Pro Solutions, pas encore enregistrée ; état “refus” », puis une ligne par changement, chacune avec sa règle ; quatre images (clair et sombre, 1 280 et 390 px) · points QL4 · ids Z158, Z153, Z154, Z159
  - Ajout · nouvel écran : « Reprendre une commande » dans une nouvelle facture d’achat de Caisse Pro Solutions, pas encore enregistrée ; état « refus » ; à 390 px : une ligne par produit (achats-et-stock.md l. 117)
  - Retiré · « CHG-USBC20 · Chargeur USB-C 20 W », « CAB-USBC1 · Câble USB-C 1 m », leurs quantités, PU HT et totaux, « Total de la facture d’achat (à payer au fournisseur) : 1 035,24 € (862,70 € HT, 172,54 € de TVA) » et la ligne 20 % du tableau « TVA par taux » : la facture n’a encore aucune ligne ; la fenêtre « Reprendre une commande » s’ouvre par-dessus le formulaire tel que le lot W1 le change (nouveau-piliqi.md l. 41 (erreur visible sur un seul écran) ; achats-et-stock.md l. 117)
  - Changé · « Fournisseur * » : Caisse Pro Solutions choisi (donnees-fixes-des-images.md l. 180)
  - Ajout · textes de cet état : « Plus que la quantité commandée (28) : vérifiez la livraison. » (achats-et-stock.md l. 117)
- **`images-module-06/N6.13-modeles-repetes-vide.html`** · K. Benali · Responsable de l’établissement · Paris 11e · Oberkampf (SAS Mobile Express) · nouvel écran à créer depuis images-module-08/N8.7-contrats-de-location.html (recopiée, puis changée comme dit ; la page de départ ne change pas) ; première ligne de bande « Nouvel écran · liste “Modèles répétés” de Paris 11e · Oberkampf, ouverte depuis “Factures” ; état “vide” », puis une ligne par changement, chacune avec sa règle ; quatre images (clair et sombre, 1 280 et 390 px) · points QL1 · ids Z170, Z077, Z171, Z172, Z173, Z174
  - Ajout · nouvel écran : liste « Modèles répétés » de Paris 11e · Oberkampf, ouverte depuis « Factures » ; état « vide » ; à 390 px : chaque modèle en carte (documents-de-vente.md l. 115 à l. 120 ; tableau-de-bord.md l. 22 ; hebergement-chantiers-location.md l. 114 ; outillage.md l. 64)
  - Changé · en-tête du panneau de Paris 11e · Oberkampf : avatar « KB », « K. Benali », « Responsable de l’établissement », sélecteur « PA » « Paris 11e · Oberkampf », « MOBILE EXPRESS · PAR » (m01.js l. 127 ; donnees-fixes-des-images.md l. 156) ; menu du responsable d’un établissement de SAS Mobile Express, celui de images-module-1d/images-module-06-E6.2-factures-nature-et-recherche.html (donnees-fixes-des-images.md l. 156)
  - Changé · « Contrats de location » (titre) → « Modèles répétés » ; « Nouveau contrat » → « Nouveau modèle » (documents-de-vente.md l. 115 et l. 120)
  - Retiré · « Exporter la liste », les filtres des contrats, les contrats CTR-LOR-2027-000011 à 000014 de Lorient · Location et le brouillon de Mme Anne Le Roux (nouveau-piliqi.md l. 41 (erreur visible sur un seul écran))
  - Retiré · « À émettre (1) » : aucun brouillon préparé à montrer (documents-de-vente.md l. 117 et l. 120)
  - Ajout · textes de cet état : « Modèles répétés » ; « Aucun modèle répété » ; « Nouveau modèle » (documents-de-vente.md l. 115 à l. 120 ; tableau-de-bord.md l. 22 ; hebergement-chantiers-location.md l. 114 ; outillage.md l. 64)
- **`images-module-06/N6.13-modeles-repetes.html`** · K. Benali · Responsable de l’établissement · Paris 11e · Oberkampf (SAS Mobile Express) · nouvel écran à créer depuis images-module-08/N8.7-contrats-de-location.html (recopiée, puis changée comme dit ; la page de départ ne change pas) ; première ligne de bande « Nouvel écran · liste “Modèles répétés” de Paris 11e · Oberkampf, ouverte depuis “Factures” ; état “rempli” », puis une ligne par changement, chacune avec sa règle ; quatre images (clair et sombre, 1 280 et 390 px) · points QL1 · ids Z176, Z077, Z171, Z172, Z177, Z178
  - Ajout · nouvel écran : liste « Modèles répétés » de Paris 11e · Oberkampf, ouverte depuis « Factures » ; état « rempli » ; à 390 px : chaque modèle en carte (documents-de-vente.md l. 115 à l. 120 ; tableau-de-bord.md l. 22 ; hebergement-chantiers-location.md l. 114 ; outillage.md l. 64)
  - Changé · en-tête du panneau de Paris 11e · Oberkampf : avatar « KB », « K. Benali », « Responsable de l’établissement », sélecteur « PA » « Paris 11e · Oberkampf », « MOBILE EXPRESS · PAR » (m01.js l. 127 ; donnees-fixes-des-images.md l. 156) ; menu du responsable d’un établissement de SAS Mobile Express, celui de images-module-1d/images-module-06-E6.2-factures-nature-et-recherche.html (donnees-fixes-des-images.md l. 156)
  - Changé · « Contrats de location » (titre) → « Modèles répétés » ; « Nouveau contrat » → « Nouveau modèle » (documents-de-vente.md l. 115 et l. 120)
  - Retiré · « Exporter la liste », les filtres des contrats, les contrats CTR-LOR-2027-000011 à 000014 de Lorient · Location et le brouillon de Mme Anne Le Roux (nouveau-piliqi.md l. 41 (erreur visible sur un seul écran))
  - Ajout · textes de cet état : « SAS Nettoyage Pro Est » ; « Actif » ; « Mensuel, le 3 » ; « Prochaine date 03/01/2028 » ; « 94,80 € » ; « SARL Café Oberkampf » ; « À revoir : le client est archivé » ; « À émettre (1) » ; « Affichage de 1 à 2 sur 2 » (documents-de-vente.md l. 115 à l. 120 ; tableau-de-bord.md l. 22 ; hebergement-chantiers-location.md l. 114 ; outillage.md l. 64)
  - Ajout · pastilles : « Actif » en vert ; « À revoir » en orange (ecrans.md l. 65 ; etude-u/etats-et-couleurs.md (QM94, option a))
- **`images-module-06/N6.13-modeles-repetes-vendeur.html`** · A. Morin · Vendeur · Paris 11e · Oberkampf (SAS Mobile Express ; m01.js l. 128 ; donnees-fixes-des-images.md l. 176) · nouvel écran à créer depuis images-module-08/N8.7-contrats-de-location.html (recopiée, puis changée comme dit ; la page de départ ne change pas) ; première ligne de bande « Nouvel écran · liste “Modèles répétés” de Paris 11e · Oberkampf, ouverte depuis “Factures” ; état “refus” ; vu par A. Morin · Vendeur · Paris 11e · Oberkampf », puis une ligne par changement, chacune avec sa règle ; quatre images (clair et sombre, 1 280 et 390 px) · points QL1 · ids Z179, Z180, Z171, Z172, Z173, Z181
  - Ajout · nouvel écran : liste « Modèles répétés » de Paris 11e · Oberkampf, ouverte depuis « Factures » ; état « refus » ; vu par A. Morin · Vendeur · Paris 11e · Oberkampf (SAS Mobile Express ; m01.js l. 128 ; donnees-fixes-des-images.md l. 176) ; à 390 px : chaque modèle en carte (documents-de-vente.md l. 115 à l. 120 ; tableau-de-bord.md l. 22 ; hebergement-chantiers-location.md l. 114 ; outillage.md l. 64)
  - Changé · en-tête et menu de A. Morin, vendeur de Paris 11e · Oberkampf : avatar « AM », « Vendeur de l’établissement », sélecteur « PA » « Paris 11e · Oberkampf » (m01.js l. 128 ; donnees-fixes-des-images.md l. 156) (seulement dans cet état) (ecrans.md l. 71 ; donnees-fixes-des-images.md l. 156)
  - Changé · « Contrats de location » (titre) → « Modèles répétés » ; « Nouveau contrat » → « Nouveau modèle » (documents-de-vente.md l. 115 et l. 120)
  - Retiré · « Exporter la liste », les filtres des contrats, les contrats CTR-LOR-2027-000011 à 000014 de Lorient · Location et le brouillon de Mme Anne Le Roux (nouveau-piliqi.md l. 41 (erreur visible sur un seul écran))
  - Retiré · « À émettre (1) » : aucun brouillon préparé à montrer (documents-de-vente.md l. 117 et l. 120)
  - Ajout · textes de cet état : « Aucun modèle répété » (documents-de-vente.md l. 115 à l. 120 ; tableau-de-bord.md l. 22 ; hebergement-chantiers-location.md l. 114 ; outillage.md l. 64)
- **`images-module-06/N6.14-modele-repete-nouveau.html`** · K. Benali · Responsable de l’établissement · Paris 11e · Oberkampf (SAS Mobile Express) · nouvel écran à créer depuis images-module-08/N8.8-contrat-de-location.html (recopiée, puis changée comme dit ; la page de départ ne change pas) ; première ligne de bande « Nouvel écran · création et fiche du modèle répété de SAS Nettoyage Pro Est ; état “vide” », puis une ligne par changement, chacune avec sa règle ; quatre images (clair et sombre, 1 280 et 390 px) · points QL1 · ids Z182, Z077, Z183, Z184
  - Ajout · nouvel écran : création et fiche du modèle répété de SAS Nettoyage Pro Est ; état « vide » ; à 390 px : formulaire en une colonne (documents-de-vente.md l. 115 à l. 120, l. 25 et l. 39 ; prix-et-tva.md l. 65 ; demandes-repetees.md l. 34)
  - Changé · en-tête du panneau de Paris 11e · Oberkampf : avatar « KB », « K. Benali », « Responsable de l’établissement », sélecteur « PA » « Paris 11e · Oberkampf », « MOBILE EXPRESS · PAR » (m01.js l. 127 ; donnees-fixes-des-images.md l. 156) ; menu du responsable d’un établissement de SAS Mobile Express, celui de images-module-1d/images-module-06-E6.2-factures-nature-et-recherche.html (donnees-fixes-des-images.md l. 156)
  - Retiré · le contrat CTR-LOR-2027-000014 de la page de départ (« Atelier Menuiserie Le Gall », la mini-pelle, son prix, le dépôt de garantie et ses mouvements) et ses boutons (nouveau-piliqi.md l. 41 (erreur visible sur un seul écran))
  - Ajout · textes de cet état : « Nouveau modèle » ; « Client * » ; « Le client comptoir ne peut pas avoir de modèle répété. » (documents-de-vente.md l. 115 à l. 120, l. 25 et l. 39 ; prix-et-tva.md l. 65 ; demandes-repetees.md l. 34)
- **`images-module-06/N6.14-modele-repete.html`** · K. Benali · Responsable de l’établissement · Paris 11e · Oberkampf (SAS Mobile Express) · nouvel écran à créer depuis images-module-08/N8.8-contrat-de-location.html (recopiée, puis changée comme dit ; la page de départ ne change pas) ; première ligne de bande « Nouvel écran · création et fiche du modèle répété de SAS Nettoyage Pro Est ; état “rempli” », puis une ligne par changement, chacune avec sa règle ; quatre images (clair et sombre, 1 280 et 390 px) · points QL1 · ids Z186, Z077, Z183, Z187, Z188
  - Ajout · nouvel écran : création et fiche du modèle répété de SAS Nettoyage Pro Est ; état « rempli » ; à 390 px : formulaire en une colonne (documents-de-vente.md l. 115 à l. 120, l. 25 et l. 39 ; prix-et-tva.md l. 65 ; demandes-repetees.md l. 34)
  - Changé · en-tête du panneau de Paris 11e · Oberkampf : avatar « KB », « K. Benali », « Responsable de l’établissement », sélecteur « PA » « Paris 11e · Oberkampf », « MOBILE EXPRESS · PAR » (m01.js l. 127 ; donnees-fixes-des-images.md l. 156) ; menu du responsable d’un établissement de SAS Mobile Express, celui de images-module-1d/images-module-06-E6.2-factures-nature-et-recherche.html (donnees-fixes-des-images.md l. 156)
  - Retiré · le contrat CTR-LOR-2027-000014 de la page de départ (« Atelier Menuiserie Le Gall », la mini-pelle, son prix, le dépôt de garantie et ses mouvements) et ses boutons (nouveau-piliqi.md l. 41 (erreur visible sur un seul écran))
  - Ajout · textes de cet état : « SAS Nettoyage Pro Est » ; « Actif » ; « Entretien de la flotte de téléphones (forfait mensuel) » ; « 94,80 € » ; « Mensuel » ; « Le 3 » ; « À échoir » ; « Depuis le 03/11/2027 » ; « Sans fin » ; « FAC-PAR-2027-000303 » ; « du 03/11/2027 au 02/12/2027 » ; « Suspendre » ; « Arrêter » (documents-de-vente.md l. 115 à l. 120, l. 25 et l. 39 ; prix-et-tva.md l. 65 ; demandes-repetees.md l. 34)
  - Ajout · pastilles : « Actif » en vert (ecrans.md l. 65 ; etude-u/etats-et-couleurs.md (QM94, option a))
- **`images-module-06/N6.14-modele-repete-refus-prix.html`** · A. Morin · Vendeur · Paris 11e · Oberkampf (SAS Mobile Express ; donnees-fixes-des-images.md l. 176) · nouvel écran à créer depuis images-module-08/N8.8-contrat-de-location.html (recopiée, puis changée comme dit ; la page de départ ne change pas) ; première ligne de bande « Nouvel écran · création et fiche du modèle répété de SAS Nettoyage Pro Est ; état “refus” ; vu par A. Morin · Vendeur · Paris 11e · Oberkampf », puis une ligne par changement, chacune avec sa règle ; quatre images (clair et sombre, 1 280 et 390 px) · points QL1 · ids Z189, Z180, Z183, Z190
  - Ajout · nouvel écran : création et fiche du modèle répété de SAS Nettoyage Pro Est ; état « refus » ; vu par A. Morin · Vendeur · Paris 11e · Oberkampf (SAS Mobile Express ; donnees-fixes-des-images.md l. 176) ; à 390 px : formulaire en une colonne (documents-de-vente.md l. 115 à l. 120, l. 25 et l. 39 ; prix-et-tva.md l. 65 ; demandes-repetees.md l. 34)
  - Changé · en-tête et menu de A. Morin, vendeur de Paris 11e · Oberkampf : avatar « AM », « Vendeur de l’établissement », sélecteur « PA » « Paris 11e · Oberkampf » (m01.js l. 128 ; donnees-fixes-des-images.md l. 156) (seulement dans cet état) (ecrans.md l. 71 ; donnees-fixes-des-images.md l. 156)
  - Retiré · le contrat CTR-LOR-2027-000014 de la page de départ (« Atelier Menuiserie Le Gall », la mini-pelle, son prix, le dépôt de garantie et ses mouvements) et ses boutons (nouveau-piliqi.md l. 41 (erreur visible sur un seul écran))
  - Ajout · textes de cet état : « Seul un compte autorisé à accorder des remises peut fixer ce prix. » (documents-de-vente.md l. 115 à l. 120, l. 25 et l. 39 ; prix-et-tva.md l. 65 ; demandes-repetees.md l. 34)
- **`images-module-06/N6.15-a-emettre-vide.html`** · K. Benali · Responsable de l’établissement · Paris 11e · Oberkampf (SAS Mobile Express) · nouvel écran à créer depuis images-module-08/N8.7-contrats-de-location.html (recopiée, puis changée comme dit ; la page de départ ne change pas) ; première ligne de bande « Nouvel écran · liste “À émettre” des brouillons préparés par les modèles de Paris 11e ; état “vide” », puis une ligne par changement, chacune avec sa règle ; quatre images (clair et sombre, 1 280 et 390 px) · points QL1 · ids Z191, Z077, Z192, Z193, Z194
  - Ajout · nouvel écran : liste « À émettre » des brouillons préparés par les modèles de Paris 11e ; état « vide » ; à 390 px : cartes, bouton en bas (documents-de-vente.md l. 120 et l. 25 ; tableau-de-bord.md l. 20 ; demandes-repetees.md l. 34)
  - Changé · en-tête du panneau de Paris 11e · Oberkampf : avatar « KB », « K. Benali », « Responsable de l’établissement », sélecteur « PA » « Paris 11e · Oberkampf », « MOBILE EXPRESS · PAR » (m01.js l. 127 ; donnees-fixes-des-images.md l. 156) ; menu du responsable d’un établissement de SAS Mobile Express, celui de images-module-1d/images-module-06-E6.2-factures-nature-et-recherche.html (donnees-fixes-des-images.md l. 156)
  - Changé · « Contrats de location » (titre) → « À émettre » (documents-de-vente.md l. 120)
  - Retiré · « Nouveau contrat », « Exporter la liste », les filtres et les contrats CTR-LOR-2027-000011 à 000014 et le brouillon de Mme Anne Le Roux (nouveau-piliqi.md l. 41 (erreur visible sur un seul écran))
  - Ajout · textes de cet état : « Aucun brouillon à émettre » (documents-de-vente.md l. 120 et l. 25 ; tableau-de-bord.md l. 20 ; demandes-repetees.md l. 34)
- **`images-module-06/N6.15-a-emettre.html`** · K. Benali · Responsable de l’établissement · Paris 11e · Oberkampf (SAS Mobile Express) · nouvel écran à créer depuis images-module-08/N8.7-contrats-de-location.html (recopiée, puis changée comme dit ; la page de départ ne change pas) ; première ligne de bande « Nouvel écran · liste “À émettre” des brouillons préparés par les modèles de Paris 11e ; état “rempli” », puis une ligne par changement, chacune avec sa règle ; quatre images (clair et sombre, 1 280 et 390 px) · points QL1 · ids Z195, Z077, Z192, Z193, Z196
  - Ajout · nouvel écran : liste « À émettre » des brouillons préparés par les modèles de Paris 11e ; état « rempli » ; à 390 px : cartes, bouton en bas (documents-de-vente.md l. 120 et l. 25 ; tableau-de-bord.md l. 20 ; demandes-repetees.md l. 34)
  - Changé · en-tête du panneau de Paris 11e · Oberkampf : avatar « KB », « K. Benali », « Responsable de l’établissement », sélecteur « PA » « Paris 11e · Oberkampf », « MOBILE EXPRESS · PAR » (m01.js l. 127 ; donnees-fixes-des-images.md l. 156) ; menu du responsable d’un établissement de SAS Mobile Express, celui de images-module-1d/images-module-06-E6.2-factures-nature-et-recherche.html (donnees-fixes-des-images.md l. 156)
  - Changé · « Contrats de location » (titre) → « À émettre » (documents-de-vente.md l. 120)
  - Retiré · « Nouveau contrat », « Exporter la liste », les filtres et les contrats CTR-LOR-2027-000011 à 000014 et le brouillon de Mme Anne Le Roux (nouveau-piliqi.md l. 41 (erreur visible sur un seul écran))
  - Ajout · textes de cet état : « SAS Nettoyage Pro Est » ; « du 03/12/2027 au 02/01/2028 » ; « 94,80 € » ; « Préparé le 03/12/2027 » ; « Émettre la sélection » (documents-de-vente.md l. 120 et l. 25 ; tableau-de-bord.md l. 20 ; demandes-repetees.md l. 34)
- **`images-module-06/N6.15-a-emettre-refus-prix-fixe.html`** · A. Morin · Vendeur · Paris 11e · Oberkampf (SAS Mobile Express ; donnees-fixes-des-images.md l. 176) · nouvel écran à créer depuis images-module-08/N8.7-contrats-de-location.html (recopiée, puis changée comme dit ; la page de départ ne change pas) ; première ligne de bande « Nouvel écran · liste “À émettre” des brouillons préparés par les modèles de Paris 11e ; état “refus” ; vu par A. Morin · Vendeur · Paris 11e · Oberkampf », puis une ligne par changement, chacune avec sa règle ; quatre images (clair et sombre, 1 280 et 390 px) · points QL1 · ids Z197, Z180, Z192, Z193, Z198
  - Ajout · nouvel écran : liste « À émettre » des brouillons préparés par les modèles de Paris 11e ; état « refus » ; vu par A. Morin · Vendeur · Paris 11e · Oberkampf (SAS Mobile Express ; donnees-fixes-des-images.md l. 176) ; à 390 px : cartes, bouton en bas (documents-de-vente.md l. 120 et l. 25 ; tableau-de-bord.md l. 20 ; demandes-repetees.md l. 34)
  - Changé · en-tête et menu de A. Morin, vendeur de Paris 11e · Oberkampf : avatar « AM », « Vendeur de l’établissement », sélecteur « PA » « Paris 11e · Oberkampf » (m01.js l. 128 ; donnees-fixes-des-images.md l. 156) (seulement dans cet état) (ecrans.md l. 71 ; donnees-fixes-des-images.md l. 156)
  - Changé · « Contrats de location » (titre) → « À émettre » (documents-de-vente.md l. 120)
  - Retiré · « Nouveau contrat », « Exporter la liste », les filtres et les contrats CTR-LOR-2027-000011 à 000014 et le brouillon de Mme Anne Le Roux (nouveau-piliqi.md l. 41 (erreur visible sur un seul écran))
  - Ajout · textes de cet état : « À émettre par un compte autorisé à accorder des remises » (documents-de-vente.md l. 120 et l. 25 ; tableau-de-bord.md l. 20 ; demandes-repetees.md l. 34)
- **`images-module-07/N7.10-logo-vide.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · nouvel écran à créer depuis images-module-1d/images-module-07-E7.4-factures-et-devis-validite-et-conditions.html (recopiée, puis changée comme dit ; la page de départ ne change pas, prise après son changement du lot W2) ; première ligne de bande « Nouvel écran · fenêtre “Logo” des paramètres “Factures et devis” de Montreuil ; état “vide” », puis une ligne par changement, chacune avec sa règle ; quatre images (clair et sombre, 1 280 et 390 px) · points QL5 · ids Z199, Z200, Z201
  - Ajout · nouvel écran : fenêtre « Logo » des paramètres « Factures et devis » de Montreuil ; état « vide » ; à 390 px : la fenêtre prend tout l’écran (documents-de-vente.md l. 61 et l. 62 ; emails-audit-fichiers.md l. 86 ; demandes-repetees.md l. 34)
  - Ajout · la fenêtre s’ouvre par-dessus « Factures et devis » telle que le lot W2 la change (documents-de-vente.md l. 62)
  - Ajout · textes de cet état : « Aucun logo » ; « Déposer un logo » ; « PNG ou JPEG, 1 Mo au plus » (documents-de-vente.md l. 61 et l. 62 ; emails-audit-fichiers.md l. 86 ; demandes-repetees.md l. 34)
- **`images-module-07/N7.10-logo.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · nouvel écran à créer depuis images-module-1d/images-module-07-E7.4-factures-et-devis-validite-et-conditions.html (recopiée, puis changée comme dit ; la page de départ ne change pas, prise après son changement du lot W2) ; première ligne de bande « Nouvel écran · fenêtre “Logo” des paramètres “Factures et devis” de Montreuil ; état “rempli” », puis une ligne par changement, chacune avec sa règle ; quatre images (clair et sombre, 1 280 et 390 px) · points QL5 · ids Z203, Z200, Z204
  - Ajout · nouvel écran : fenêtre « Logo » des paramètres « Factures et devis » de Montreuil ; état « rempli » ; à 390 px : la fenêtre prend tout l’écran (documents-de-vente.md l. 61 et l. 62 ; emails-audit-fichiers.md l. 86 ; demandes-repetees.md l. 34)
  - Ajout · la fenêtre s’ouvre par-dessus « Factures et devis » telle que le lot W2 la change (documents-de-vente.md l. 62)
  - Ajout · textes de cet état : « logo-mobile-express.png » ; « 600 × 180 px » ; « 24 Ko » ; « Remplacer » ; « Retirer » ; « Vaut pour les documents émis à partir de maintenant. » (documents-de-vente.md l. 61 et l. 62 ; emails-audit-fichiers.md l. 86 ; demandes-repetees.md l. 34)
- **`images-module-07/N7.10-logo-refus-svg.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · nouvel écran à créer depuis images-module-1d/images-module-07-E7.4-factures-et-devis-validite-et-conditions.html (recopiée, puis changée comme dit ; la page de départ ne change pas, prise après son changement du lot W2) ; première ligne de bande « Nouvel écran · fenêtre “Logo” des paramètres “Factures et devis” de Montreuil ; état “refus” », puis une ligne par changement, chacune avec sa règle ; quatre images (clair et sombre, 1 280 et 390 px) · points QL5 · ids Z205, Z200, Z206
  - Ajout · nouvel écran : fenêtre « Logo » des paramètres « Factures et devis » de Montreuil ; état « refus » ; à 390 px : la fenêtre prend tout l’écran (documents-de-vente.md l. 61 et l. 62 ; emails-audit-fichiers.md l. 86 ; demandes-repetees.md l. 34)
  - Ajout · la fenêtre s’ouvre par-dessus « Factures et devis » telle que le lot W2 la change (documents-de-vente.md l. 62)
  - Ajout · textes de cet état : « logo-mobile-express.svg » ; « Ce fichier n’est pas un PNG ou un JPEG : il n’a pas été envoyé. » (documents-de-vente.md l. 61 et l. 62 ; emails-audit-fichiers.md l. 86 ; demandes-repetees.md l. 34)
- **`images-module-07/N7.11-apercu-du-pdf-avec-le-logo-sans-logo.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · nouvel écran à créer depuis images-module-26/N26.6-impression-fiche-d-une-facture.html (recopiée, puis changée comme dit ; la page de départ ne change pas) ; première ligne de bande « Nouvel écran · aperçu d’un document d’exemple avec le logo de Montreuil ; état “vide” », puis une ligne par changement, chacune avec sa règle ; quatre images (clair et sombre, 1 280 et 390 px) · points QL5 · ids Z207, Z208, Z209
  - Ajout · nouvel écran : aperçu d’un document d’exemple avec le logo de Montreuil ; état « vide » ; à 390 px : aperçu réduit (documents-de-vente.md l. 61 et l. 62 ; devis.md l. 39)
  - Retiré · la facture de la page de départ : « FAC-MTR-2027-000391 », « Opérateur Mobile Exemple », ses lignes, ses totaux et « Imprimé le 03/12/2027 à 09:12 » ; l’aperçu montre un document d’exemple sans numéro, marqué “Exemple” (nouveau-piliqi.md l. 41 (erreur visible sur un seul écran) ; documents-de-vente.md l. 62)
  - Ajout · textes de cet état : « Exemple » ; « Montreuil · Croix-de-Chavaux » (documents-de-vente.md l. 61 et l. 62 ; devis.md l. 39)
- **`images-module-07/N7.11-apercu-du-pdf-avec-le-logo.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · nouvel écran à créer depuis images-module-26/N26.6-impression-fiche-d-une-facture.html (recopiée, puis changée comme dit ; la page de départ ne change pas) ; première ligne de bande « Nouvel écran · aperçu d’un document d’exemple avec le logo de Montreuil ; état “rempli” », puis une ligne par changement, chacune avec sa règle ; quatre images (clair et sombre, 1 280 et 390 px) · points QL5 · ids Z210, Z208, Z211
  - Ajout · nouvel écran : aperçu d’un document d’exemple avec le logo de Montreuil ; état « rempli » ; à 390 px : aperçu réduit (documents-de-vente.md l. 61 et l. 62 ; devis.md l. 39)
  - Retiré · la facture de la page de départ : « FAC-MTR-2027-000391 », « Opérateur Mobile Exemple », ses lignes, ses totaux et « Imprimé le 03/12/2027 à 09:12 » ; l’aperçu montre un document d’exemple sans numéro, marqué “Exemple” (nouveau-piliqi.md l. 41 (erreur visible sur un seul écran) ; documents-de-vente.md l. 62)
  - Ajout · textes de cet état : « Exemple » ; « logo-mobile-express.png » ; « Montreuil · Croix-de-Chavaux » (documents-de-vente.md l. 61 et l. 62 ; devis.md l. 39)
- **`images-module-07/N7.12-imprimer-un-bon-de-livraison-sans-bien.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · nouvel écran à créer depuis images-module-19/N19.8-etiquettes-de-prix.html (recopiée, puis changée comme dit ; la page de départ ne change pas, prise après son changement du lot W1) ; première ligne de bande « Nouvel écran · fenêtre “Imprimer un bon de livraison” de FAC-MTR-2027-000394 ; état “vide” », puis une ligne par changement, chacune avec sa règle ; quatre images (clair et sombre, 1 280 et 390 px) · points QL7 · ids Z212, Z213, Z214
  - Ajout · nouvel écran : fenêtre « Imprimer un bon de livraison » de FAC-MTR-2027-000394 ; état « vide » ; à 390 px : liste (documents-de-vente.md l. 129 et l. 19 ; ecrans.md l. 71 (point 8 du protocole : sans appel au serveur))
  - Changé · « Étiquettes de prix » (titre) → « Imprimer un bon de livraison » ; Retiré · les produits de la page de départ, leurs prix, le format et l’aperçu des étiquettes (documents-de-vente.md l. 129)
  - Ajout · textes de cet état : « Ce document ne porte aucun bien : pas de bon de livraison. » (documents-de-vente.md l. 129 et l. 19 ; ecrans.md l. 71 (point 8 du protocole : sans appel au serveur))
- **`images-module-07/N7.12-imprimer-un-bon-de-livraison.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · nouvel écran à créer depuis images-module-19/N19.8-etiquettes-de-prix.html (recopiée, puis changée comme dit ; la page de départ ne change pas, prise après son changement du lot W1) ; première ligne de bande « Nouvel écran · fenêtre “Imprimer un bon de livraison” de FAC-MTR-2027-000394 ; état “rempli” », puis une ligne par changement, chacune avec sa règle ; quatre images (clair et sombre, 1 280 et 390 px) · points QL7 · ids Z216, Z213, Z217
  - Ajout · nouvel écran : fenêtre « Imprimer un bon de livraison » de FAC-MTR-2027-000394 ; état « rempli » ; à 390 px : liste (documents-de-vente.md l. 129 et l. 19 ; ecrans.md l. 71 (point 8 du protocole : sans appel au serveur))
  - Changé · « Étiquettes de prix » (titre) → « Imprimer un bon de livraison » ; Retiré · les produits de la page de départ, leurs prix, le format et l’aperçu des étiquettes (documents-de-vente.md l. 129)
  - Ajout · textes de cet état : « FAC-MTR-2027-000394 » ; « Câble USB-C 1 m » ; « 10 » ; « Coque silicone iPhone 15 » ; « 8 » ; « Imprimer » (documents-de-vente.md l. 129 et l. 19 ; ecrans.md l. 71 (point 8 du protocole : sans appel au serveur))
- **`images-module-07/N7.12-imprimer-un-bon-de-livraison-refus-quantite.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · nouvel écran à créer depuis images-module-19/N19.8-etiquettes-de-prix.html (recopiée, puis changée comme dit ; la page de départ ne change pas, prise après son changement du lot W1) ; première ligne de bande « Nouvel écran · fenêtre “Imprimer un bon de livraison” de FAC-MTR-2027-000394 ; état “refus” », puis une ligne par changement, chacune avec sa règle ; quatre images (clair et sombre, 1 280 et 390 px) · points QL7 · ids Z218, Z213, Z219
  - Ajout · nouvel écran : fenêtre « Imprimer un bon de livraison » de FAC-MTR-2027-000394 ; état « refus » ; à 390 px : liste (documents-de-vente.md l. 129 et l. 19 ; ecrans.md l. 71 (point 8 du protocole : sans appel au serveur))
  - Changé · « Étiquettes de prix » (titre) → « Imprimer un bon de livraison » ; Retiré · les produits de la page de départ, leurs prix, le format et l’aperçu des étiquettes (documents-de-vente.md l. 129)
  - Ajout · textes de cet état : « Au plus 10, la quantité de la facture » (documents-de-vente.md l. 129 et l. 19 ; ecrans.md l. 71 (point 8 du protocole : sans appel au serveur))
- **`images-module-07/N7.13-bon-de-livraison-imprime.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · nouvel écran à créer depuis images-module-26/N26.6-impression-fiche-d-une-facture.html (recopiée, puis changée comme dit ; la page de départ ne change pas) ; première ligne de bande « Nouvel écran · bon de livraison imprimé (aperçu du navigateur) ; état “rempli” », puis une ligne par changement, chacune avec sa règle ; quatre images (clair et sombre, 1 280 et 390 px) · points QL7 · ids Z220, Z221, Z222
  - Ajout · nouvel écran : bon de livraison imprimé (aperçu du navigateur) ; état « rempli » ; à 390 px : aperçu réduit (documents-de-vente.md l. 129 et l. 19)
  - Changé · « Facture FAC-MTR-2027-000391 » → « Bon de livraison » ; Retiré · le reste de la facture FAC-MTR-2027-000391 (« Opérateur Mobile Exemple », statut, échéance, prix, TVA, totaux, règlement) : le bon de FAC-MTR-2027-000394 ne porte que les biens et leurs quantités (documents-de-vente.md l. 129 ; donnees-fixes-des-images.md l. 184)
  - Ajout · textes de cet état : « Bon de livraison » ; « SAS Nettoyage Pro Est » ; « 34 rue du Commerce, 93100 Montreuil » ; « Facture FAC-MTR-2027-000394 du 19/11/2027 » ; « Câble USB-C 1 m » ; « Coque silicone iPhone 15 » ; « Reçu le » ; « Nom » ; « Signature » (documents-de-vente.md l. 129 et l. 19)

### W3 · Indemnités kilométriques, aide publique et « Écrire à l’éditeur » (parties 10, 2b et 26, site public)

- **`images-module-10/N10.4-mes-notes-de-frais.html`** · N. Roux · Vendeur · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · à sa place (page de Claude), quatre images recapturées · points QL6 · ids Z016
  - Ajout · bouton « Ajouter un trajet » à côté de « Déposer une note de frais » (charges-et-tva.md l. 50)
- **`images-module-10/N10.4-deposer-une-note.html`** · N. Roux · Vendeur · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · à sa place (page de Claude), quatre images recapturées · points QL6 · ids Z017
  - Ajout · sous le titre « Déposer une note de frais », le lien « C’est un trajet avec mon véhicule ? Ajouter un trajet » (charges-et-tva.md l. 50)
- **`images-module-1d/images-module-2b-P15-profil-appareils-connexions.html`** · C. Ferrand · Propriétaire · SAS Maison Ferrand · page à part existante de images-module-1d/, corrigée à sa place ; sa page d’origine (images-module-2b/P15-profil-appareils-connexions.html) ne change pas ; quatre images recapturées · points QL6 · ids Z018
  - Ajout · après « Vos appareils et connexions », la carte « Mes véhicules » : « Aucun véhicule » et le bouton « Ajouter un véhicule » (C. Ferrand, propriétaire de SAS Maison Ferrand, n’en a pas) (charges-et-tva.md l. 51 ; connexion-et-securite.md l. 61)
- **`site-public/SP10-aide-et-contact.html`** · visiteur du site public, sans compte · à sa place (page de Claude), quatre images recapturées · points QL9 · ids Z019
  - Ajout · sous « Une question ? Écrivez à l’éditeur. », le lien « L’aide, geste par geste » vers SP14 (ecrans.md l. 42 et l. 43)
- **`images-module-1d/images-module-06-E6.11-paiement-titres-restaurant-et-bulle.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · page à part existante de images-module-1d/, corrigée à sa place ; sa page d’origine (images-module-06/E6.11-paiement-titres-restaurant-et-bulle.html) ne change pas ; quatre images recapturées · points QL9 · ids Z020
  - Changé · « Chèque : le jour où il vous est remis, ou celui où il arrive par la poste. » → « Chèque : le jour où il vous est remis, ou celui où il arrive par la poste. En savoir plus » (le lien ouvre la page d’aide publique du geste) (ecrans.md l. 43)
- **`images-module-1d/images-module-26-E26.1-menu-du-compte-etablissement-ouvert.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · page à part existante de images-module-1d/, corrigée à sa place ; sa page d’origine (images-module-26/E26.1-menu-du-compte-etablissement-ouvert.html) ne change pas ; quatre images recapturées · points QL10 · ids Z021
  - Changé · « Aide et contact Informations légales » → « Aide et contact Écrire à l’éditeur Informations légales » (sujet du message : « Question de SAS Mobile Express ») (ecrans.md l. 76 (« Écrire à l’éditeur » suit « Aide et contact » dans les trois espaces) ; abonnements-formules.md l. 36 ; donnees-fixes-des-images.md l. 187)
- **`images-module-1d/images-module-26-E26.1-menu-du-compte-etablissement-informations-legales.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · page à part existante de images-module-1d/, corrigée à sa place ; sa page d’origine (images-module-26/E26.1-menu-du-compte-etablissement-informations-legales.html) ne change pas ; quatre images recapturées · points QL10 · ids Z021
  - Changé · « Aide et contact Informations légales » → « Aide et contact Écrire à l’éditeur Informations légales » (sujet du message : « Question de SAS Mobile Express ») (ecrans.md l. 76 (« Écrire à l’éditeur » suit « Aide et contact » dans les trois espaces) ; abonnements-formules.md l. 36 ; donnees-fixes-des-images.md l. 187)
- **`images-module-1d/images-module-26-E26.2-menu-du-compte-societe-ouvert.html`** · S. Haddad · Propriétaire · SAS Mobile Express · page à part existante de images-module-1d/, corrigée à sa place ; sa page d’origine (images-module-26/E26.2-menu-du-compte-societe-ouvert.html) ne change pas ; quatre images recapturées · points QL10 · ids Z021
  - Changé · « Aide et contact Informations légales » → « Aide et contact Écrire à l’éditeur Informations légales » (sujet du message : « Question de SAS Mobile Express ») (ecrans.md l. 76 (« Écrire à l’éditeur » suit « Aide et contact » dans les trois espaces) ; abonnements-formules.md l. 36 ; donnees-fixes-des-images.md l. 187)
- **`images-module-1d/images-module-26-E26.2-menu-du-compte-societe-informations-legales.html`** · S. Haddad · Propriétaire · SAS Mobile Express · page à part existante de images-module-1d/, corrigée à sa place ; sa page d’origine (images-module-26/E26.2-menu-du-compte-societe-informations-legales.html) ne change pas ; quatre images recapturées · points QL10 · ids Z021
  - Changé · « Aide et contact Informations légales » → « Aide et contact Écrire à l’éditeur Informations légales » (sujet du message : « Question de SAS Mobile Express ») (ecrans.md l. 76 (« Écrire à l’éditeur » suit « Aide et contact » dans les trois espaces) ; abonnements-formules.md l. 36 ; donnees-fixes-des-images.md l. 187)
- **`images-module-26/R26.1-menu-du-compte-du-cabinet-ouvert.html`** · Claire D. · Propriétaire · Cabinet Exemple · écran de l’espace du cabinet, modernisé à sa place ; quatre images recapturées · points QL10 · ids Z022
  - Changé · « Aide et contact Informations légales » → « Aide et contact Écrire à l’éditeur Informations légales » (sujet du message : « Question de Cabinet Exemple ») (ecrans.md l. 76 (« Écrire à l’éditeur » suit « Aide et contact » dans les trois espaces) ; abonnements-formules.md l. 36 ; donnees-fixes-des-images.md l. 187)
- **`images-module-1d/images-module-26-R26.1-menu-du-compte-du-cabinet-ouvert.html`** · Claire D. · Propriétaire · Cabinet Exemple · copie identique de images-module-26/R26.1-menu-du-compte-du-cabinet-ouvert.html, recopiée après elle par script (comme etude-v/scripts/copies_bande_propre_v.py) ; quatre images recapturées · points QL10 · ids Z023
  - Changé · comme sa source : « Aide et contact Informations légales » → « Aide et contact Écrire à l’éditeur Informations légales » (ecrans.md l. 76 (« Écrire à l’éditeur » suit « Aide et contact » dans les trois espaces) ; abonnements-formules.md l. 36 ; donnees-fixes-des-images.md l. 187)
- **`images-module-26/R26.1-menu-du-compte-du-cabinet-informations-legales.html`** · Claire D. · Propriétaire · Cabinet Exemple · écran de l’espace du cabinet, modernisé à sa place ; quatre images recapturées · points QL10 · ids Z022
  - Changé · « Aide et contact Informations légales » → « Aide et contact Écrire à l’éditeur Informations légales » (sujet du message : « Question de Cabinet Exemple ») (ecrans.md l. 76 (« Écrire à l’éditeur » suit « Aide et contact » dans les trois espaces) ; abonnements-formules.md l. 36 ; donnees-fixes-des-images.md l. 187)
- **`images-module-1d/images-module-26-R26.1-menu-du-compte-du-cabinet-informations-legales.html`** · Claire D. · Propriétaire · Cabinet Exemple · copie identique de images-module-26/R26.1-menu-du-compte-du-cabinet-informations-legales.html, recopiée après elle par script (comme etude-v/scripts/copies_bande_propre_v.py) ; quatre images recapturées · points QL10 · ids Z023
  - Changé · comme sa source : « Aide et contact Informations légales » → « Aide et contact Écrire à l’éditeur Informations légales » (ecrans.md l. 76 (« Écrire à l’éditeur » suit « Aide et contact » dans les trois espaces) ; abonnements-formules.md l. 36 ; donnees-fixes-des-images.md l. 187)
- **`images-module-1d/NC1-menu-du-compte-administration-du-cabinet.html`** · Claire D. · Propriétaire · Cabinet Exemple · à sa place (page de Claude), quatre images recapturées · points QL10 · ids Z022
  - Changé · « Aide et contact Informations légales » → « Aide et contact Écrire à l’éditeur Informations légales » (sujet du message : « Question de Cabinet Exemple ») (ecrans.md l. 76 (« Écrire à l’éditeur » suit « Aide et contact » dans les trois espaces) ; abonnements-formules.md l. 36 ; donnees-fixes-des-images.md l. 187)
- **`images-module-26/F26.20-menu-du-compte-panneau-proprietaire.html`** · S. Haddad · Propriétaire · SAS Mobile Express · à sa place (page de Claude), images gardées : l’écran ne change pas (nouveau-piliqi.md l. 41 : les images se refont pour un écran nouveau ou changé) ; bande seule : l’écran ne change pas · points QL10 · ids Z024
  - Ajout · ligne de bande seule : « Écran touché · “Écrire à l’éditeur”, après “Aide et contact”, s’ajoute aussi à ce menu, non redessiné ici : les quatre entrées de E26.1 s’y ajoutent » ; l’écran ne change pas (ecrans.md l. 76)
- **`images-module-26/F26.20-menu-du-compte-panneau-administrateur.html`** · L. Fontaine · Administrateur de tous les établissements · SAS Mobile Express · à sa place (page de Claude), images gardées : l’écran ne change pas (nouveau-piliqi.md l. 41 : les images se refont pour un écran nouveau ou changé) ; bande seule : l’écran ne change pas · points QL10 · ids Z024
  - Ajout · ligne de bande seule : « Écran touché · “Écrire à l’éditeur”, après “Aide et contact”, s’ajoute aussi à ce menu, non redessiné ici : les quatre entrées de E26.1 s’y ajoutent » ; l’écran ne change pas (ecrans.md l. 76)
- **`images-module-10/N10.4-aucune-note.html`** · N. Roux · Vendeur · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · à sa place (page de Claude), quatre images recapturées ; page sœur de images-module-10/N10.4-mes-notes-de-frais.html : même ajout (freres_w.py) · points QL6 · ids Z016
  - Ajout · bouton « Ajouter un trajet » à côté de « Déposer une note de frais » (charges-et-tva.md l. 50)
- **`images-module-10/N10.4-piece-deja-deposee.html`** · N. Roux · Vendeur · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · à sa place (page de Claude), quatre images recapturées ; page sœur de images-module-10/N10.4-mes-notes-de-frais.html : même ajout (freres_w.py) · points QL6 · ids Z016
  - Ajout · bouton « Ajouter un trajet » à côté de « Déposer une note de frais » (charges-et-tva.md l. 50)
- **`images-module-10/N10.4-remplacer-la-piece.html`** · N. Roux · Vendeur · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · à sa place (page de Claude), quatre images recapturées ; page sœur de images-module-10/N10.4-mes-notes-de-frais.html : même ajout (freres_w.py) · points QL6 · ids Z016
  - Ajout · bouton « Ajouter un trajet » à côté de « Déposer une note de frais » (charges-et-tva.md l. 50)
- **`images-module-20/F20.6-N10.4-piece-deja-deposee-message.html`** · N. Roux · Vendeur · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · à sa place (page de Claude), quatre images recapturées ; page sœur de images-module-10/N10.4-mes-notes-de-frais.html : même ajout (freres_w.py) · points QL6 · ids Z016
  - Ajout · bouton « Ajouter un trajet » à côté de « Déposer une note de frais » (charges-et-tva.md l. 50)
- **`images-module-20/F20.6-N10.4-remplacer-la-piece-ancienne-gardee.html`** · N. Roux · Vendeur · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · à sa place (page de Claude), quatre images recapturées ; page sœur de images-module-10/N10.4-mes-notes-de-frais.html : même ajout (freres_w.py) · points QL6 · ids Z016
  - Ajout · bouton « Ajouter un trajet » à côté de « Déposer une note de frais » (charges-et-tva.md l. 50)
- **`images-module-10/N10.8-ajouter-un-trajet-premier-trajet.html`** · N. Roux · Vendeur · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · nouvel écran à créer depuis images-module-10/N10.4-deposer-une-note.html (recopiée, puis changée comme dit ; la page de départ ne change pas, prise après son changement du lot W3) ; première ligne de bande « Nouvel écran · “Ajouter un trajet” de N. Roux ; état “vide” », puis une ligne par changement, chacune avec sa règle ; quatre images (clair et sombre, 1 280 et 390 px) · points QL6 · ids Z223, Z224, Z225, Z226
  - Ajout · nouvel écran : « Ajouter un trajet » de N. Roux ; état « vide » ; à 390 px : une colonne (charges-et-tva.md l. 50 à l. 54 ; outillage.md l. 61)
  - Changé · en-tête et menu de N. Roux, vendeur de Montreuil · Croix-de-Chavaux, ceux de images-module-10/N10.4-mes-notes-de-frais.html (donnees-fixes-des-images.md l. 189) (donnees-fixes-des-images.md l. 156)
  - Changé · « Déposer une note de frais » → « Ajouter un trajet » ; Retiré · les champs de la note de frais (charges-et-tva.md l. 50 et l. 52)
  - Ajout · textes de cet état : « Ajouter un trajet » ; « Kilomètres déjà indemnisés cette année hors de PILIQI » (charges-et-tva.md l. 50 à l. 54 ; outillage.md l. 61)
- **`images-module-10/N10.8-ajouter-un-trajet.html`** · N. Roux · Vendeur · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · nouvel écran à créer depuis images-module-10/N10.4-deposer-une-note.html (recopiée, puis changée comme dit ; la page de départ ne change pas, prise après son changement du lot W3) ; première ligne de bande « Nouvel écran · “Ajouter un trajet” de N. Roux ; état “rempli” », puis une ligne par changement, chacune avec sa règle ; quatre images (clair et sombre, 1 280 et 390 px) · points QL6 · ids Z228, Z224, Z225, Z229
  - Ajout · nouvel écran : « Ajouter un trajet » de N. Roux ; état « rempli » ; à 390 px : une colonne (charges-et-tva.md l. 50 à l. 54 ; outillage.md l. 61)
  - Changé · en-tête et menu de N. Roux, vendeur de Montreuil · Croix-de-Chavaux, ceux de images-module-10/N10.4-mes-notes-de-frais.html (donnees-fixes-des-images.md l. 189) (donnees-fixes-des-images.md l. 156)
  - Changé · « Déposer une note de frais » → « Ajouter un trajet » ; Retiré · les champs de la note de frais (charges-et-tva.md l. 50 et l. 52)
  - Ajout · textes de cet état : « 02/12/2027 » ; « Montreuil » ; « Reims » ; « Aller et retour » ; « 320 km » ; « Peugeot 208 · 5 CV · GE-418-KT » ; « Estimation 170,04 € » ; « calculée à la validation » (charges-et-tva.md l. 50 à l. 54 ; outillage.md l. 61)
- **`images-module-10/N10.8-ajouter-un-trajet-refus-kilometres.html`** · N. Roux · Vendeur · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · nouvel écran à créer depuis images-module-10/N10.4-deposer-une-note.html (recopiée, puis changée comme dit ; la page de départ ne change pas, prise après son changement du lot W3) ; première ligne de bande « Nouvel écran · “Ajouter un trajet” de N. Roux ; état “refus” », puis une ligne par changement, chacune avec sa règle ; quatre images (clair et sombre, 1 280 et 390 px) · points QL6 · ids Z230, Z224, Z225, Z231
  - Ajout · nouvel écran : « Ajouter un trajet » de N. Roux ; état « refus » ; à 390 px : une colonne (charges-et-tva.md l. 50 à l. 54 ; outillage.md l. 61)
  - Changé · en-tête et menu de N. Roux, vendeur de Montreuil · Croix-de-Chavaux, ceux de images-module-10/N10.4-mes-notes-de-frais.html (donnees-fixes-des-images.md l. 189) (donnees-fixes-des-images.md l. 156)
  - Changé · « Déposer une note de frais » → « Ajouter un trajet » ; Retiré · les champs de la note de frais (charges-et-tva.md l. 50 et l. 52)
  - Ajout · textes de cet état : « Les kilomètres sont un nombre entier, au moins 1. » (charges-et-tva.md l. 50 à l. 54 ; outillage.md l. 61)
- **`images-module-10/N10.9-mes-vehicules-vide.html`** · N. Roux · Vendeur · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · nouvel écran à créer depuis images-module-2/P9-profil-membre.html (recopiée, puis changée comme dit ; la page de départ ne change pas) ; première ligne de bande « Nouvel écran · “Mes véhicules” dans le profil de N. Roux ; état “vide” », puis une ligne par changement, chacune avec sa règle ; quatre images (clair et sombre, 1 280 et 390 px) · points QL6 · ids Z232, Z224, Z233, Z234, Z235
  - Ajout · nouvel écran : « Mes véhicules » dans le profil de N. Roux ; état « vide » ; à 390 px : carte (charges-et-tva.md l. 51 ; connexion-et-securite.md l. 61 ; emails-audit-fichiers.md l. 87 et l. 98)
  - Changé · en-tête et menu de N. Roux, vendeur de Montreuil · Croix-de-Chavaux, ceux de images-module-10/N10.4-mes-notes-de-frais.html (donnees-fixes-des-images.md l. 189) (donnees-fixes-des-images.md l. 156)
  - Changé · « Responsable · Lyon · Les Halles » → « Vendeur · Montreuil · Croix-de-Chavaux » ; « 73 019 482 » → « 61 847 302 » ; « Dernière connexion 02/12/2027 à 17:40 » → « Dernière connexion 03/12/2027 à 18:05 » (donnees-fixes-des-images.md l. 189 ; données fixes proposées W6)
  - Retiré · M. Joseph, son avatar « MJ » et SAS Maison Ferrand ; Ajout · après la carte des appareils et connexions, la carte “Mes véhicules” (charges-et-tva.md l. 51 ; nouveau-piliqi.md l. 41 (erreur visible sur un seul écran))
  - Ajout · textes de cet état : « Mes véhicules » ; « Aucun véhicule » ; « Ajouter un véhicule » (charges-et-tva.md l. 51 ; connexion-et-securite.md l. 61 ; emails-audit-fichiers.md l. 87 et l. 98)
- **`images-module-10/N10.9-mes-vehicules.html`** · N. Roux · Vendeur · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · nouvel écran à créer depuis images-module-2/P9-profil-membre.html (recopiée, puis changée comme dit ; la page de départ ne change pas) ; première ligne de bande « Nouvel écran · “Mes véhicules” dans le profil de N. Roux ; état “rempli” », puis une ligne par changement, chacune avec sa règle ; quatre images (clair et sombre, 1 280 et 390 px) · points QL6 · ids Z237, Z224, Z233, Z234, Z238
  - Ajout · nouvel écran : « Mes véhicules » dans le profil de N. Roux ; état « rempli » ; à 390 px : carte (charges-et-tva.md l. 51 ; connexion-et-securite.md l. 61 ; emails-audit-fichiers.md l. 87 et l. 98)
  - Changé · en-tête et menu de N. Roux, vendeur de Montreuil · Croix-de-Chavaux, ceux de images-module-10/N10.4-mes-notes-de-frais.html (donnees-fixes-des-images.md l. 189) (donnees-fixes-des-images.md l. 156)
  - Changé · « Responsable · Lyon · Les Halles » → « Vendeur · Montreuil · Croix-de-Chavaux » ; « 73 019 482 » → « 61 847 302 » ; « Dernière connexion 02/12/2027 à 17:40 » → « Dernière connexion 03/12/2027 à 18:05 » (donnees-fixes-des-images.md l. 189 ; données fixes proposées W6)
  - Retiré · M. Joseph, son avatar « MJ » et SAS Maison Ferrand ; Ajout · après la carte des appareils et connexions, la carte “Mes véhicules” (charges-et-tva.md l. 51 ; nouveau-piliqi.md l. 41 (erreur visible sur un seul écran))
  - Ajout · textes de cet état : « Peugeot 208 » ; « Automobile » ; « 5 CV » ; « Non électrique » ; « GE-418-KT » ; « carte-grise-208.pdf » ; « Remplacer » (charges-et-tva.md l. 51 ; connexion-et-securite.md l. 61 ; emails-audit-fichiers.md l. 87 et l. 98)
- **`images-module-10/N10.9-mes-vehicules-refus-format.html`** · N. Roux · Vendeur · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · nouvel écran à créer depuis images-module-2/P9-profil-membre.html (recopiée, puis changée comme dit ; la page de départ ne change pas) ; première ligne de bande « Nouvel écran · “Mes véhicules” dans le profil de N. Roux ; état “refus” », puis une ligne par changement, chacune avec sa règle ; quatre images (clair et sombre, 1 280 et 390 px) · points QL6 · ids Z239, Z224, Z233, Z234, Z240
  - Ajout · nouvel écran : « Mes véhicules » dans le profil de N. Roux ; état « refus » ; à 390 px : carte (charges-et-tva.md l. 51 ; connexion-et-securite.md l. 61 ; emails-audit-fichiers.md l. 87 et l. 98)
  - Changé · en-tête et menu de N. Roux, vendeur de Montreuil · Croix-de-Chavaux, ceux de images-module-10/N10.4-mes-notes-de-frais.html (donnees-fixes-des-images.md l. 189) (donnees-fixes-des-images.md l. 156)
  - Changé · « Responsable · Lyon · Les Halles » → « Vendeur · Montreuil · Croix-de-Chavaux » ; « 73 019 482 » → « 61 847 302 » ; « Dernière connexion 02/12/2027 à 17:40 » → « Dernière connexion 03/12/2027 à 18:05 » (donnees-fixes-des-images.md l. 189 ; données fixes proposées W6)
  - Retiré · M. Joseph, son avatar « MJ » et SAS Maison Ferrand ; Ajout · après la carte des appareils et connexions, la carte “Mes véhicules” (charges-et-tva.md l. 51 ; nouveau-piliqi.md l. 41 (erreur visible sur un seul écran))
  - Ajout · textes de cet état : « carte-grise-208.docx » ; « Ce fichier n’est pas un PDF, un JPEG, un PNG ou une photo d’iPhone : il n’a pas été envoyé. » (charges-et-tva.md l. 51 ; connexion-et-securite.md l. 61 ; emails-audit-fichiers.md l. 87 et l. 98)
- **`images-module-10/N10.10-etat-annuel-des-trajets-sans-trajet.html`** · N. Roux · Vendeur · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · nouvel écran à créer depuis images-module-10/N10.4-mes-notes-de-frais.html (recopiée, puis changée comme dit ; la page de départ ne change pas, prise après son changement du lot W3) ; première ligne de bande « Nouvel écran · “État annuel des trajets” 2027 de N. Roux pour GE-418-KT ; état “vide” », puis une ligne par changement, chacune avec sa règle ; quatre images (clair et sombre, 1 280 et 390 px) · points QL6 · ids Z241, Z224, Z242, Z243
  - Ajout · nouvel écran : « État annuel des trajets » 2027 de N. Roux pour GE-418-KT ; état « vide » ; à 390 px : tableau en cartes (charges-et-tva.md l. 53 et l. 54)
  - Changé · en-tête et menu de N. Roux, vendeur de Montreuil · Croix-de-Chavaux, ceux de images-module-10/N10.4-mes-notes-de-frais.html (donnees-fixes-des-images.md l. 189) (donnees-fixes-des-images.md l. 156)
  - Changé · « Mes notes de frais » (titre) → « État annuel des trajets » ; Retiré · la liste des notes de frais et le bouton de dépôt (charges-et-tva.md l. 54)
  - Ajout · textes de cet état : « 2027 » ; « GE-418-KT » ; « 4 800 km indemnisés hors de PILIQI » ; « Aucun trajet dans PILIQI » (charges-et-tva.md l. 53 et l. 54)
- **`images-module-10/N10.10-etat-annuel-des-trajets.html`** · N. Roux · Vendeur · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · nouvel écran à créer depuis images-module-10/N10.4-mes-notes-de-frais.html (recopiée, puis changée comme dit ; la page de départ ne change pas, prise après son changement du lot W3) ; première ligne de bande « Nouvel écran · “État annuel des trajets” 2027 de N. Roux pour GE-418-KT ; état “rempli” », puis une ligne par changement, chacune avec sa règle ; quatre images (clair et sombre, 1 280 et 390 px) · points QL6 · ids Z245, Z224, Z242, Z246
  - Ajout · nouvel écran : « État annuel des trajets » 2027 de N. Roux pour GE-418-KT ; état « rempli » ; à 390 px : tableau en cartes (charges-et-tva.md l. 53 et l. 54)
  - Changé · en-tête et menu de N. Roux, vendeur de Montreuil · Croix-de-Chavaux, ceux de images-module-10/N10.4-mes-notes-de-frais.html (donnees-fixes-des-images.md l. 189) (donnees-fixes-des-images.md l. 156)
  - Changé · « Mes notes de frais » (titre) → « État annuel des trajets » ; Retiré · la liste des notes de frais et le bouton de dépôt (charges-et-tva.md l. 54)
  - Ajout · textes de cet état : « 2027 » ; « GE-418-KT » ; « 4 800 km indemnisés hors de PILIQI » ; « 320 km » ; « 170,04 € » ; « 5 120 km » ; « 3 222,84 € » ; « Écart 0,00 € » ; « Le barème des kilomètres de 2027 se publie au printemps 2028 ; d’ici là, l’écart se lit au dernier barème publié. » (charges-et-tva.md l. 53 et l. 54)
- **`site-public/SP14-aide-recherche-sans-reponse.html`** · visiteur du site public, sans compte · nouvel écran à créer depuis site-public/SP10-aide-et-contact.html (recopiée, puis changée comme dit ; la page de départ ne change pas, prise après son changement du lot W3) ; première ligne de bande « Nouvel écran · page publique “Aide” : sommaire rangé comme les menus et recherche dans le navigateur ; état “vide” », puis une ligne par changement, chacune avec sa règle ; quatre images (clair et sombre, 1 280 et 390 px) · points QL9 · ids Z264, Z265, Z266
  - Ajout · nouvel écran : page publique « Aide » : sommaire rangé comme les menus et recherche dans le navigateur ; état « vide » ; à 390 px : rubriques en accordéon (ecrans.md l. 40, l. 42 et l. 43 ; nouveau-piliqi.md l. 27 et l. 36)
  - Changé · « Aide et contact » (titre) → « Aide » ; Retiré · le texte de la page de départ ; la date “Texte à jour au 03/12/2027” reste (ecrans.md l. 43)
  - Ajout · textes de cet état : « Aide » ; « xyz » ; « Aucune page ne répond à “xyz”. » (ecrans.md l. 40, l. 42 et l. 43 ; nouveau-piliqi.md l. 27 et l. 36)
- **`site-public/SP14-aide.html`** · visiteur du site public, sans compte · nouvel écran à créer depuis site-public/SP10-aide-et-contact.html (recopiée, puis changée comme dit ; la page de départ ne change pas, prise après son changement du lot W3) ; première ligne de bande « Nouvel écran · page publique “Aide” : sommaire rangé comme les menus et recherche dans le navigateur ; état “rempli” », puis une ligne par changement, chacune avec sa règle ; quatre images (clair et sombre, 1 280 et 390 px) · points QL9 · ids Z268, Z265, Z269
  - Ajout · nouvel écran : page publique « Aide » : sommaire rangé comme les menus et recherche dans le navigateur ; état « rempli » ; à 390 px : rubriques en accordéon (ecrans.md l. 40, l. 42 et l. 43 ; nouveau-piliqi.md l. 27 et l. 36)
  - Changé · « Aide et contact » (titre) → « Aide » ; Retiré · le texte de la page de départ ; la date “Texte à jour au 03/12/2027” reste (ecrans.md l. 43)
  - Ajout · textes de cet état : « Aide » ; « Ventes » ; « Achats » ; « Catalogue » ; « Charges » ; « Paramètres » ; « Émettre les factures répétées » (ecrans.md l. 40, l. 42 et l. 43 ; nouveau-piliqi.md l. 27 et l. 36)
- **`site-public/SP14-aide-page-introuvable.html`** · visiteur du site public, sans compte · nouvel écran à créer depuis site-public/SP10-aide-et-contact.html (recopiée, puis changée comme dit ; la page de départ ne change pas, prise après son changement du lot W3) ; première ligne de bande « Nouvel écran · page publique “Aide” : sommaire rangé comme les menus et recherche dans le navigateur ; état “refus” », puis une ligne par changement, chacune avec sa règle ; quatre images (clair et sombre, 1 280 et 390 px) · points QL9 · ids Z270, Z265, Z271
  - Ajout · nouvel écran : page publique « Aide » : sommaire rangé comme les menus et recherche dans le navigateur ; état « refus » ; à 390 px : rubriques en accordéon (ecrans.md l. 40, l. 42 et l. 43 ; nouveau-piliqi.md l. 27 et l. 36)
  - Changé · « Aide et contact » (titre) → « Aide » ; Retiré · le texte de la page de départ ; la date “Texte à jour au 03/12/2027” reste (ecrans.md l. 43)
  - Ajout · textes de cet état : « Page introuvable. » (ecrans.md l. 40, l. 42 et l. 43 ; nouveau-piliqi.md l. 27 et l. 36)
- **`site-public/SP15-aide-emettre-les-factures-repetees.html`** · visiteur du site public, sans compte · nouvel écran à créer depuis site-public/SP13-avec-votre-comptable.html (recopiée, puis changée comme dit ; la page de départ ne change pas) ; première ligne de bande « Nouvel écran · page d’aide type “Émettre les factures répétées” ; état “rempli” », puis une ligne par changement, chacune avec sa règle ; quatre images (clair et sombre, 1 280 et 390 px) · points QL9 · ids Z272, Z273, Z274
  - Ajout · nouvel écran : page d’aide type « Émettre les factures répétées » ; état « rempli » ; à 390 px : une colonne (ecrans.md l. 43 ; documents-de-vente.md l. 115 à l. 120 ; nouveau-piliqi.md l. 36)
  - Changé · « Avec votre comptable » (titre) → « Émettre les factures répétées » ; Retiré · le texte de la page de départ (ecrans.md l. 43)
  - Ajout · textes de cet état : « Émettre les factures répétées » ; « Écrire à l’éditeur » ; « Texte à jour au 03/12/2027. » (ecrans.md l. 43 ; documents-de-vente.md l. 115 à l. 120 ; nouveau-piliqi.md l. 36)

### W6 · Écrans nouveaux de la caisse, des charges et de la remise de fidélité (parties 6, 10 et 19)

- **`images-module-19/N19.14-choix-de-la-declinaison-a-la-caisse-recherche.html`** · K. Benali · Responsable de l’établissement · Paris 11e · Oberkampf (SAS Mobile Express) · nouvel écran à créer depuis images-module-1d/images-module-06-E6.1-caisse-remise-et-attente.html (recopiée, puis changée comme dit ; la page de départ ne change pas) ; première ligne de bande « Nouvel écran · choix de la déclinaison à la caisse de Paris 11e · Oberkampf, panier pas encore encaissé ; état “vide” », puis une ligne par changement, chacune avec sa règle ; quatre images (clair et sombre, 1 280 et 390 px) ; à revérifier après les lots K · points QL2 · ids Z098, Z077, Z099, Z101
  - Ajout · nouvel écran : choix de la déclinaison à la caisse de Paris 11e · Oberkampf, panier pas encore encaissé ; état « vide » ; à 390 px : la fenêtre prend tout l’écran (catalogue.md l. 52)
  - Changé · en-tête du panneau de Paris 11e · Oberkampf : avatar « KB », « K. Benali », « Responsable de l’établissement », sélecteur « PA » « Paris 11e · Oberkampf », « MOBILE EXPRESS · PAR » (m01.js l. 127 ; donnees-fixes-des-images.md l. 156) ; menu du responsable d’un établissement de SAS Mobile Express, celui de images-module-1d/images-module-06-E6.2-factures-nature-et-recherche.html (donnees-fixes-des-images.md l. 156)
  - Retiré · le panier de la page de départ : « Référence : SMS-RN13 », « Total HT 954,17 € · TVA 190,83 € · Total TTC 1 145,00 € », « Soit 57,25 € TTC, répartis sur les lignes ; le total à payer devient 1 087,75 €. », « Total à payer 1 145,00 € » (nouveau-piliqi.md l. 41 (erreur visible sur un seul écran))
  - Ajout · textes de cet état : « coque cuir » ; « Coque cuir iPhone 15 » ; « 3 déclinaisons » (catalogue.md l. 52)
- **`images-module-19/N19.14-choix-de-la-declinaison-a-la-caisse.html`** · K. Benali · Responsable de l’établissement · Paris 11e · Oberkampf (SAS Mobile Express) · nouvel écran à créer depuis images-module-1d/images-module-06-E6.1-caisse-remise-et-attente.html (recopiée, puis changée comme dit ; la page de départ ne change pas) ; première ligne de bande « Nouvel écran · choix de la déclinaison à la caisse de Paris 11e · Oberkampf, panier pas encore encaissé ; état “rempli” », puis une ligne par changement, chacune avec sa règle ; quatre images (clair et sombre, 1 280 et 390 px) ; à revérifier après les lots K · points QL2 · ids Z102, Z077, Z099, Z103, Z104
  - Ajout · nouvel écran : choix de la déclinaison à la caisse de Paris 11e · Oberkampf, panier pas encore encaissé ; état « rempli » ; à 390 px : la fenêtre prend tout l’écran (catalogue.md l. 52)
  - Changé · en-tête du panneau de Paris 11e · Oberkampf : avatar « KB », « K. Benali », « Responsable de l’établissement », sélecteur « PA » « Paris 11e · Oberkampf », « MOBILE EXPRESS · PAR » (m01.js l. 127 ; donnees-fixes-des-images.md l. 156) ; menu du responsable d’un établissement de SAS Mobile Express, celui de images-module-1d/images-module-06-E6.2-factures-nature-et-recherche.html (donnees-fixes-des-images.md l. 156)
  - Retiré · le panier de la page de départ : « Référence : SMS-RN13 », « Total HT 954,17 € · TVA 190,83 € · Total TTC 1 145,00 € », « Soit 57,25 € TTC, répartis sur les lignes ; le total à payer devient 1 087,75 €. », « Total à payer 1 145,00 € » (nouveau-piliqi.md l. 41 (erreur visible sur un seul écran))
  - Ajout · dans l’état rempli, la ligne choisie : Coque cuir iPhone 15 Marron, CCU-IP15-MAR, 1, 29,90 € TTC ; Total HT 24,92 € · TVA 4,98 € · Total TTC 29,90 € ; Total à payer 29,90 € (prix-et-tva.md l. 79 (TVA 2 990 × 20 ÷ 120 = 498,33, arrondie à 498 centimes ; HT 2 492) ; donnees-fixes-des-images.md l. 177)
  - Ajout · textes de cet état : « Coque cuir iPhone 15 » ; « Noir · 6 » ; « Marron · 4 » ; « Bleu · 3 » ; « Marron » ; « 29,90 € » (catalogue.md l. 52)
- **`images-module-19/N19.14-choix-de-la-declinaison-a-la-caisse-refus-sans-stock.html`** · K. Benali · Responsable de l’établissement · Paris 11e · Oberkampf (SAS Mobile Express) · nouvel écran à créer depuis images-module-1d/images-module-06-E6.1-caisse-remise-et-attente.html (recopiée, puis changée comme dit ; la page de départ ne change pas) ; première ligne de bande « Nouvel écran · choix de la déclinaison à la caisse de Paris 11e · Oberkampf, panier pas encore encaissé ; état “refus” », puis une ligne par changement, chacune avec sa règle ; quatre images (clair et sombre, 1 280 et 390 px) ; à revérifier après les lots K · points QL2 · ids Z105, Z077, Z099, Z106
  - Ajout · nouvel écran : choix de la déclinaison à la caisse de Paris 11e · Oberkampf, panier pas encore encaissé ; état « refus » ; à 390 px : la fenêtre prend tout l’écran (catalogue.md l. 52)
  - Changé · en-tête du panneau de Paris 11e · Oberkampf : avatar « KB », « K. Benali », « Responsable de l’établissement », sélecteur « PA » « Paris 11e · Oberkampf », « MOBILE EXPRESS · PAR » (m01.js l. 127 ; donnees-fixes-des-images.md l. 156) ; menu du responsable d’un établissement de SAS Mobile Express, celui de images-module-1d/images-module-06-E6.2-factures-nature-et-recherche.html (donnees-fixes-des-images.md l. 156)
  - Retiré · le panier de la page de départ : « Référence : SMS-RN13 », « Total HT 954,17 € · TVA 190,83 € · Total TTC 1 145,00 € », « Soit 57,25 € TTC, répartis sur les lignes ; le total à payer devient 1 087,75 €. », « Total à payer 1 145,00 € » (nouveau-piliqi.md l. 41 (erreur visible sur un seul écran))
  - Ajout · textes de cet état : « Plus de stock pour cette déclinaison dans l’établissement. » (catalogue.md l. 52)
- **`images-module-10/N10.11-trajet-dans-les-charges-sans-trajet.html`** · S. Haddad · Propriétaire · SAS Mobile Express · nouvel écran à créer depuis images-module-1d/images-module-10-E10.1-charges-entete-et-tva-du-mois.html (recopiée, puis changée comme dit ; la page de départ ne change pas) ; première ligne de bande « Nouvel écran · le trajet de N. Roux dans “Charges” de la société ; état “vide” », puis une ligne par changement, chacune avec sa règle ; quatre images (clair et sombre, 1 280 et 390 px) ; à revérifier après les lots K · points QL6 · ids Z247, Z248, Z249
  - Ajout · nouvel écran : le trajet de N. Roux dans « Charges » de la société ; état « vide » ; à 390 px : une colonne (charges-et-tva.md l. 22, l. 46 et l. 50 à l. 53 ; comptabilite.md l. 48 ; isolation-et-lectures.md l. 51)
  - Retiré · la grille de ce qui est déjà saisi et les charges des autres types : la vue montre le type “Indemnités kilométriques” (charges-et-tva.md l. 50 ; nouveau-piliqi.md l. 41 (erreur visible sur un seul écran))
  - Ajout · textes de cet état : « Indemnités kilométriques » ; « Aucun trajet » (charges-et-tva.md l. 22, l. 46 et l. 50 à l. 53 ; comptabilite.md l. 48 ; isolation-et-lectures.md l. 51)
- **`images-module-10/N10.11-trajet-dans-les-charges.html`** · S. Haddad · Propriétaire · SAS Mobile Express · nouvel écran à créer depuis images-module-1d/images-module-10-E10.1-charges-entete-et-tva-du-mois.html (recopiée, puis changée comme dit ; la page de départ ne change pas) ; première ligne de bande « Nouvel écran · le trajet de N. Roux dans “Charges” de la société ; état “rempli” », puis une ligne par changement, chacune avec sa règle ; quatre images (clair et sombre, 1 280 et 390 px) ; à revérifier après les lots K · points QL6 · ids Z250, Z248, Z252, Z253
  - Ajout · nouvel écran : le trajet de N. Roux dans « Charges » de la société ; état « rempli » ; à 390 px : une colonne (charges-et-tva.md l. 22, l. 46 et l. 50 à l. 53 ; comptabilite.md l. 48 ; isolation-et-lectures.md l. 51)
  - Retiré · la grille de ce qui est déjà saisi et les charges des autres types : la vue montre le type “Indemnités kilométriques” (charges-et-tva.md l. 50 ; nouveau-piliqi.md l. 41 (erreur visible sur un seul écran))
  - Ajout · textes de cet état : « Indemnités kilométriques » ; « N. Roux » ; « 170,04 € » ; « À valider » ; « État du trajet » ; « carte-grise-208.pdf » (charges-et-tva.md l. 22, l. 46 et l. 50 à l. 53 ; comptabilite.md l. 48 ; isolation-et-lectures.md l. 51)
  - Ajout · pastilles : « À valider » en orange (ecrans.md l. 65 ; etude-u/etats-et-couleurs.md (QM94, option a))
- **`images-module-10/N10.11-trajet-dans-les-charges-refus-carte-grise.html`** · S. Haddad · Propriétaire · SAS Mobile Express · nouvel écran à créer depuis images-module-1d/images-module-10-E10.1-charges-entete-et-tva-du-mois.html (recopiée, puis changée comme dit ; la page de départ ne change pas) ; première ligne de bande « Nouvel écran · le trajet de N. Roux dans “Charges” de la société ; état “refus” », puis une ligne par changement, chacune avec sa règle ; quatre images (clair et sombre, 1 280 et 390 px) ; à revérifier après les lots K · points QL6 · ids Z254, Z248, Z255
  - Ajout · nouvel écran : le trajet de N. Roux dans « Charges » de la société ; état « refus » ; à 390 px : une colonne (charges-et-tva.md l. 22, l. 46 et l. 50 à l. 53 ; comptabilite.md l. 48 ; isolation-et-lectures.md l. 51)
  - Retiré · la grille de ce qui est déjà saisi et les charges des autres types : la vue montre le type “Indemnités kilométriques” (charges-et-tva.md l. 50 ; nouveau-piliqi.md l. 41 (erreur visible sur un seul écran))
  - Ajout · textes de cet état : « Ce trajet ne se validera qu’avec la carte grise du véhicule. » (charges-et-tva.md l. 22, l. 46 et l. 50 à l. 53 ; comptabilite.md l. 48 ; isolation-et-lectures.md l. 51)
- **`images-module-06/N6.16-remise-de-fidelite-proposee-sous-le-seuil.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · nouvel écran à créer depuis images-module-1d/images-module-06-E6.1-caisse-remise-et-attente.html (recopiée, puis changée comme dit ; la page de départ ne change pas) ; première ligne de bande « Nouvel écran · remise de fidélité proposée à la caisse de Montreuil ; état “vide” », puis une ligne par changement, chacune avec sa règle ; quatre images (clair et sombre, 1 280 et 390 px) ; à revérifier après les lots K · points QL8 · ids Z256, Z099, Z257, Z258
  - Ajout · nouvel écran : remise de fidélité proposée à la caisse de Montreuil ; état « vide » ; à 390 px : bandeau au-dessus du total (catalogue.md l. 26, l. 60 et l. 83 ; prix-et-tva.md l. 36, l. 65 et l. 74 ; abonnements-formules.md l. 36)
  - Retiré · le panier de la page de départ : « Référence : SMS-RN13 », « Total HT 954,17 € · TVA 190,83 € · Total TTC 1 145,00 € », « Soit 57,25 € TTC, répartis sur les lignes ; le total à payer devient 1 087,75 €. », « Total à payer 1 145,00 € » (nouveau-piliqi.md l. 41 (erreur visible sur un seul écran))
  - Changé · « Client comptoir » → « Lucas Bernard » (rempli et refus) ou « Inès Garnier » (vide) ; panier de Lucas Bernard : Écouteurs Bluetooth 39,90 € et Coque silicone iPhone 15 19,90 € ; panier d’Inès Garnier vide (donnees-fixes-des-images.md l. 185)
  - Ajout · textes de cet état : « Inès Garnier » ; « Fidélité : encore 17,50 € HT » (catalogue.md l. 26, l. 60 et l. 83 ; prix-et-tva.md l. 36, l. 65 et l. 74 ; abonnements-formules.md l. 36)
- **`images-module-06/N6.16-remise-de-fidelite-proposee.html`** · H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express) · nouvel écran à créer depuis images-module-1d/images-module-06-E6.1-caisse-remise-et-attente.html (recopiée, puis changée comme dit ; la page de départ ne change pas) ; première ligne de bande « Nouvel écran · remise de fidélité proposée à la caisse de Montreuil ; état “rempli” », puis une ligne par changement, chacune avec sa règle ; quatre images (clair et sombre, 1 280 et 390 px) ; à revérifier après les lots K · points QL8 · ids Z260, Z099, Z257, Z261
  - Ajout · nouvel écran : remise de fidélité proposée à la caisse de Montreuil ; état « rempli » ; à 390 px : bandeau au-dessus du total (catalogue.md l. 26, l. 60 et l. 83 ; prix-et-tva.md l. 36, l. 65 et l. 74 ; abonnements-formules.md l. 36)
  - Retiré · le panier de la page de départ : « Référence : SMS-RN13 », « Total HT 954,17 € · TVA 190,83 € · Total TTC 1 145,00 € », « Soit 57,25 € TTC, répartis sur les lignes ; le total à payer devient 1 087,75 €. », « Total à payer 1 145,00 € » (nouveau-piliqi.md l. 41 (erreur visible sur un seul écran))
  - Changé · « Client comptoir » → « Lucas Bernard » (rempli et refus) ou « Inès Garnier » (vide) ; panier de Lucas Bernard : Écouteurs Bluetooth 39,90 € et Coque silicone iPhone 15 19,90 € ; panier d’Inès Garnier vide (donnees-fixes-des-images.md l. 185)
  - Ajout · textes de cet état : « Lucas Bernard » ; « 512,50 € HT depuis le 01/11/2027 » ; « Seuil 500,00 € » ; « Appliquer 5 % » ; « 59,80 € » ; « −2,99 € » ; « Fidélité » ; « 56,81 € » (catalogue.md l. 26, l. 60 et l. 83 ; prix-et-tva.md l. 36, l. 65 et l. 74 ; abonnements-formules.md l. 36)
- **`images-module-06/N6.16-remise-de-fidelite-proposee-vendeur.html`** · R. Diallo · Vendeur · Montreuil · Croix-de-Chavaux (SAS Mobile Express ; m01.js l. 129 ; sans l’autorisation des remises) · nouvel écran à créer depuis images-module-1d/images-module-06-E6.1-caisse-remise-et-attente.html (recopiée, puis changée comme dit ; la page de départ ne change pas) ; première ligne de bande « Nouvel écran · remise de fidélité proposée à la caisse de Montreuil ; état “refus” ; vu par R. Diallo · Vendeur · Montreuil · Croix-de-Chavaux », puis une ligne par changement, chacune avec sa règle ; quatre images (clair et sombre, 1 280 et 390 px) ; à revérifier après les lots K · points QL8 · ids Z262, Z124, Z099, Z257, Z263
  - Ajout · nouvel écran : remise de fidélité proposée à la caisse de Montreuil ; état « refus » ; vu par R. Diallo · Vendeur · Montreuil · Croix-de-Chavaux (SAS Mobile Express ; m01.js l. 129 ; sans l’autorisation des remises) ; à 390 px : bandeau au-dessus du total (catalogue.md l. 26, l. 60 et l. 83 ; prix-et-tva.md l. 36, l. 65 et l. 74 ; abonnements-formules.md l. 36)
  - Changé · en-tête et menu de R. Diallo, vendeur de Montreuil · Croix-de-Chavaux : avatar « RD », « Vendeur de l’établissement » (m01.js l. 129), menu du vendeur comme celui de N. Roux sur N10.4-mes-notes-de-frais (seulement dans cet état) (ecrans.md l. 71 ; donnees-fixes-des-images.md l. 156)
  - Retiré · le panier de la page de départ : « Référence : SMS-RN13 », « Total HT 954,17 € · TVA 190,83 € · Total TTC 1 145,00 € », « Soit 57,25 € TTC, répartis sur les lignes ; le total à payer devient 1 087,75 €. », « Total à payer 1 145,00 € » (nouveau-piliqi.md l. 41 (erreur visible sur un seul écran))
  - Changé · « Client comptoir » → « Lucas Bernard » (rempli et refus) ou « Inès Garnier » (vide) ; panier de Lucas Bernard : Écouteurs Bluetooth 39,90 € et Coque silicone iPhone 15 19,90 € ; panier d’Inès Garnier vide (donnees-fixes-des-images.md l. 185)
  - Ajout · textes de cet état : « Remise de fidélité possible (5 %) : un compte autorisé à accorder des remises peut l’appliquer. » (catalogue.md l. 26, l. 60 et l. 83 ; prix-et-tva.md l. 36, l. 65 et l. 74 ; abonnements-formules.md l. 36)

### W4 et W5 · remplacés par le plan des abonnements

W4 et W5 sont remplacés par les lots AB1 à AB4 de etude-abonnements/plan.json ; leurs pages sont rangées dans plan.json sous « lots_remplaces_par_le_plan_des_abonnements ».

## 8. Données fixes proposées

Elles sont dans `etude-w/donnees-fixes-proposees.md`. Ces lignes sont à ajouter ; aucune ligne existante ne se réécrit :
- **W1** : formule de chaque société (QM143).
- **W2** : abonnement de SARL Hôtel des Tilleuls (QM141). Elle est validée le 06/02/2027, selon m01.js l. 58.
- **W3** : banque à 198 490,13 € et nouveaux soldes (QM147).
- **W4** : jours illustratifs de la limite (QM142).
- **W5** : descente illustrative de SAS Mobile Express.
- **W6** : autres états illustratifs.

## 9. Pages relues, qui ne changent pas

- `site-public/SP1-accueil.html` : dit déjà « Trois formules : 15 €, 29 € ou 49 € HT par établissement et par mois, sans engagement. »
- `site-public/SP2-ce-que-fait-piliqi.html` : dit déjà « Ce paiement est dans la formule Complète. » (abonnements.md l. 35)
- `images-module-1d/images-module-24-E24.3-societe-resiliee-factures-et-reactivation.html` : « 58,80 € TTC restent dus » : novembre de SAS Atelier Morel dans la Complète (W1)
- `images-module-1d/images-module-25-E25.3-societe-revoquee.html` : « 58,80 € TTC restent dus » : même facture, même formule (W1)
- `images-module-24/EM24.2-email-paiement-refuse.html` : montants de la Complète (l. 188)
- `images-module-24/EM24.3-email-facture-en-retard.html` : montants de la Complète (l. 188)
- `images-module-24/EM24.4-email-rappel-facture-carte.html` : montants de la Complète (l. 188)
- `images-module-24/EM24.6-email-societe-suspendue-pour-impaye.html` : montants de la Complète (l. 188)
- `images-module-24/EM24.1-email-votre-facture-prelevement.html` : montre seulement le TTC de la Complète
- `images-module-24/EM24.1-email-votre-facture-carte.html` : montre seulement le TTC de la Complète
- `images-module-24/N24.2-factures-de-piliqi-avec-factures-avoir-et-reste-du.html` : liste des factures de SAS Mobile Express, Complète, sans supplément : rien à ajouter
- `images-module-1d/images-module-24-E24.10-apres-votre-depart-factures-de-piliqi.html` : 29,40 € TTC dus = 24,50 € HT, la moitié d’un mois de la Complète (4 900 ÷ 2 = 2 450 centimes) : juste avec SARL Troc Multimédia dans la Complète (W1)
- `images-module-25/N25.16-vue-du-mois.html` : factures de sociétés dans la Complète (W1), sans supplément
- `images-module-1d/images-module-24-E24.5-etablissements-compte-ce-mois.html` : aucun prix à l’écran
- `images-module-26/E26.1-menu-du-compte-etablissement-ferme.html` : menu fermé (QL10, ecrans.md B)
- `images-module-07/N7.1-lien-devis-professionnel.html` : le devis montré est envoyé avant tout logo (QL5)
- `images-module-11/F11.2-a-faire-et-a-surveiller-montreuil.html` : aucun modèle répété à Montreuil (QL1)
- `images-module-04/E4.3-fiche-client-professionnel.html` : la remise de fidélité ne met rien sur la fiche (QL8)
- `images-module-10/N10.5-banque-comptes-et-operations.html` : retirée du plan QL3 (QM148) : aucune opération des relevés montrés ne paie un achat des données fixes

## 10. Questions (texte entier dans `questions.txt`)

- **QM140** · « Proposer depuis le stock bas » dans la Simple et l’Essentielle (N5.13) : a (décision de Claude, option recommandée) : le lien « Proposer depuis le stock bas » n’est pas dans « Nouvelle commande », et aucune phrase ne le remplace. L’état N5.13-proposer-depuis-le-stock-bas-formule-legere est illustratif : il montre la nouvelle commande d’une société dans la Simple ou l’Essentielle, sans le lien (données fixes proposées W6). SAS Mobile Express reste dans la Complète (l. 188).
- **QM141** · Société des états de la limite de factures : a (décision de Claude, option recommandée) : SARL Hôtel des Tilleuls (dossier 0512), dans la Légère. Elle a un seul établissement, Hôtel des Tilleuls (HTL), et S. Renaud en est la propriétaire (m01.js l. 57, l. 94 et l. 118). Elle n’est montrée que dans l’espace du cabinet, qui ne montre jamais la formule d’une société (abonnements.md l. 42). Données fixes proposées W1, W2 et W4.
- **QM142** · Dates des états de la limite : a (décision de Claude, option recommandée) : des jours illustratifs de novembre 2027 : la 40e facture le 19/11, la 50e le 24/11, la 51e le 25/11. Puis la facture du 01/12/2027 avec le supplément, le passage à l’Étendue le 03/12/2027, et la facture du 01/01/2028 avec deux formules. Chaque date s’inscrit au registre des dates (données fixes proposées W4).
- **QM143** · Formule des sociétés que montrent les pages : a (décision de Claude, option recommandée) : toutes ces sociétés sont dans la Complète. Aucun montant d’aucune page ne change ; chaque page nomme la formule là où elle montre le prix (données fixes proposées W1). Seule SARL Hôtel des Tilleuls est dans la Légère, puis l’Étendue (QM141).
- **QM144** · Nombre de factures du mois sur la page « Abonnement » d’une formule sans limite : a (décision de Claude, option recommandée) : non : la colonne « Factures du mois » ne paraît que pour une formule qui a une limite (« 40 sur 50 »). Les pages de la Complète ne changent pas.
- **QM145** · Formule de la société qui se réactive : a (décision de Claude, option recommandée) : la société reprend sa dernière formule, que la fenêtre nomme : « Votre abonnement reprend aujourd’hui dans la formule Complète, votre dernière formule : … Vous en changerez ensuite depuis la page Abonnement. » (N24.5-reactiver-fenetre, SAS Atelier Morel).
- **QM146** · « Lien ouvert le … » (abonnements.md l. 33 et l. 34) : tranché par la l. 34 de abonnements.md (« ne se fait dans aucune formule ») : rien ne se demande à l’éditeur ; rien ne se dessine, et SP8 ne nomme pas « Lien ouvert le … ».
- **QM147** · Solde de la banque de SAS Mobile Express : 198 490,13 € ou 198 490,00 € : a (décision de Claude, option recommandée) : 198 490,13 €, celui des onze pages. N10.7 part de 201 774,13 € et finit à 180 037,60 € ; les autres soldes de fin de semaine gagnent aussi 0,13 €. La l. 178 est précisée sans être réécrite (données fixes proposées W3).
- **QM148** · N10.5 : une opération de banque proposée contre une facture d’achat : a (décision de Claude, option recommandée) : N10.5 ne change pas maintenant. La proposition contre un achat se dessinera avec la page de la banque, quand ses relevés auront un tel paiement.
- **QM149** · Colonne des échéances dans la liste des factures d’achat (E5.4) : a (décision de Claude, option recommandée) : pas de colonne. L’échéance se voit sur la fiche de l’achat (E5.6) et dans les semaines à venir (N10.7) ; E5.4 reçoit seulement le bouton « Commandes ».
- **QM150** · « Modèles répétés » et « À émettre (n) » dans « Factures » (E6.2) : a (décision de Claude, option recommandée) : un bouton « Modèles répétés » à gauche de « Nouvelle facture ». « À émettre (n) » est un bouton de la liste des modèles (N6.13), comme sur N8.7. Montreuil n’a aucun modèle répété : la tuile, la liste et les compteurs de E6.2 ne changent pas.
- **QM151** · « Changer de formule » pour une société suspendue, résiliée ou dont la résiliation est à venir : a (décision de Claude, option recommandée) : pas de bouton sur une société suspendue (par l’éditeur ou pour impayé) ni résiliée. Pas de bouton non plus quand la résiliation est à venir : le propriétaire annule d’abord la résiliation (l. 47). Le bouton paraît partout ailleurs où le propriétaire voit « Résilier l’abonnement ».
- **QM152** · Date de validation de SAS Atelier Morel : 11/01/2027 (pages) ou 02/01/2027 (m01.js) : a (décision de Claude, option recommandée) : les pages font foi : SAS Atelier Morel est validée le 11/01/2027, jour où elle se lie à Cabinet Exemple. La ligne W1 renvoie à cette question, sans autre date. m01.js, base arrêtée, garde `age: 335`, et l’écart est signalé à l’éditeur. Aucune page ne change.
- **QM153** · Échéance et paiement de ACH-MTR-2027-000089 (Reconditionneur Atlantique) : a (décision de Claude, option recommandée) : non payé au 03/12/2027, échéance le 15/12/2027, dans la semaine du 13 au 19/12/2027 : 3 914,20 € = 864,76 € (000088) + 2 143,97 € (000089) + 905,47 € d’autres achats, et aucun total de la l. 178 ne change. Les deux pages reçoivent « Échéance 15/12/2027 », « Restant à payer 2 143,97 € » avec sa bulle (son TTC, qu’aucun avoir fournisseur ne réduit) et « Noter le paiement » (données fixes proposées W1b).
- **QM154** · Facture à recevoir : échéance, restant à payer et « Noter le paiement » avant « Joindre la facture » : a (décision de Claude, option recommandée) : une facture à recevoir n’a ni échéance, ni restant à payer, ni « Noter le paiement », et n’entre pas dans les achats à payer, tant que sa facture n’est pas jointe ; la fenêtre « Joindre la facture » reçoit le champ facultatif « Échéance » après « Date de la facture du fournisseur ». E5.6-joindre-la-facture reçoit ce champ ; E5.6-fiche-achat-a-recevoir ne change pas ; E5.5-facture-a-recevoir et F20b.2 n’ont pas le champ « Échéance ».

## 11. Contrôles qui doivent rester à zéro sur les pages du plan

- documents (`c-documents.py`) : numéros, dates, clients, TTC ; à surveiller : BC-MTR-2027-000001, FAC-PAR-2027-000303, FAC-MTR-2027-000394, ACH-MTR-2027-000088 ; factures de PILIQI P8T3LQ6V2HZD9K4W-000009 à -000011
- personnes (`c-personnes.py`) : noms, initiales, rôle de l’en-tête ; à surveiller : K. Benali, S. Renaud, R. Diallo, A. Morin, C. Lemoine, N. Roux en en-tête
- compteurs (`c-compteurs.py`) : pieds, onglets, sommes ; à surveiller : N5.11 « 1 à 1 sur 1 », N6.13 « 1 à 2 sur 2 » ; E6.2 et E19.1 inchangés
- calculs (`c-calculs.py`) : HT + TVA = TTC ; à surveiller : N24.1, N24.6 de SARL Hôtel des Tilleuls ; N6.16 ; N10.7
- ordre (`c-ordre.py`) : listes et séries ; à surveiller : N24.6 (factures de PILIQI du plus récent au plus ancien), N10.7 (semaines dans l’ordre)
- états (`c-etats.py`) : un mot, une couleur ; à surveiller : Actif, Brouillon, Envoyée, À revoir, À valider, Payée
- identifiants (`c-identifiants.py`) : SIREN, TVA, sélecteur ; à surveiller : SIREN 002 233 443, FR66 002 233 443, sélecteurs « HO » et « PA »
- dates (`c-dates.py`) : dates, jour des images, états illustratifs ; à surveiller : jours illustratifs de W4 et W5 au registre ; « Texte à jour au 03/12/2027 » de SP15
- etablissements (`c-etablissements.py`) : établissement et société ; à surveiller : Hôtel des Tilleuls (HTL) seul sur les pages de sa société
- totaux, par-page, cellule-etat, filtre-couleur, dates-calculees, bande-ecran (`c-totaux.py et suivants`) : contrôles du plan V ; à surveiller : chaque page changée ou nouvelle
- stripe, api (`c-stripe.py, c-api.py`) : Stripe nommé ; aucune API ; à surveiller : N24.10-fenetre-changer-de-formule-descendre (Stripe nommé) ; SP8 et E24.9 sans API (abonnements.md l. 35)
- contraste (`c-contraste.py`) : contraste AA ; à surveiller : chaque page nouvelle, avec la palette de la passe P

## 12. Ce que l’étude n’a pas pu trancher

- **Liste des pages K.** Elle reste provisoire tant que `etude-caisses/plan.json` n’existe pas (partie 3).
- **Espèces des caisses de E10.4.** « 3 284 € » est écrit sans centimes. Le départ de N10.7, 201 774,13 €, prend 3 284,00 €. Les lots K peuvent changer ce chiffre : N10.7 se revérifie avec eux.
- **Proposition de N10.5 contre un achat.** Elle est remise à plus tard (QM148).
- **Prix.** Ils restent fictifs jusqu’à l’accord écrit de l’éditeur (Q24.1, abonnements.md l. 15).
- **E19.1-produits-lecture-seule.** La passe C du plan V la crée ; le lot W1 la corrige ensuite (§ 13). Si la passe C ne la crée pas, elle sort du lot W1, et rien d’autre ne change.
- **Date de validation de SAS Atelier Morel.** Ses pages disent 11/01/2027, m01.js (`age: 335`) le 02/01/2027. Le plan suit les pages et ne change rien (QM152) ; m01.js, base arrêtée, ne se change pas dans cette étude (consignes), et l’écart se signale à l’éditeur.
- **Hors du plan W, signalé : ACH-MTR-2027-000092.** E5.6-fiche-achat-a-recevoir et E5.6-joindre-la-facture disent « Date du bon de livraison 01/12/2027 » et « Validée le 24/11/2027 ». Or la facture à recevoir se valide à la réception de la marchandise (achats-et-stock.md l. 28) : la validation ne peut pas précéder le bon de livraison. Aucune ligne W ne touche ces deux dates ; l’écart est à corriger par un autre plan.

## 13. Pages sœurs

Une page qui reçoit un « Ajout · » a souvent d’autres pages du même écran (autres états, fenêtre ouverte par-dessus, autre onglet). Sans le même ajout, deux images du même écran se contrediraient (`nouveau-piliqi.md` l. 35, zéro erreur). Le script `scripts/freres_w.py` les relève, dédoublonnées (d’un original, seule sa page à part de `images-module-1d/` compte), et les trie :
- **même ajout** : chaque repère et chaque texte cité de la page du plan est à l’écran, même compte, sans nombre ni nom propres à la page du plan ; la même ligne s’y recopie, avec sa règle, dans le lot de l’écran (lot W1b pour les 22 pages de E5.5) ;
- **exclue par la règle** : lecture seule pour un geste qui crée (`societe-et-etablissements.md` l. 18), devis non accepté (`documents-de-vente.md` l. 129), page de refus de l’abonnement (`abonnements.md` l. 48) ;
- **à trancher** : un repère ou un texte manque, l’ajout porte des données, un nombre ou un nom propres à sa page, le compte n’est pas le même, ou la règle dépend du document (bon de livraison : biens ou non).

Le tri donne 86 pages : 32 « même ajout », 15 « exclue par la règle » et 39 « à trancher ». Chacune des 39 pages à trancher a été relue le 15/12/2026 avec le changement de la page du plan de son écran, puis tranchée par les règles écrites (`scripts/soeurs_tranchees.py`) : elle reçoit l’ajout quand il serait à l’écran dans son état à elle (compte et autorisations, formule de la société, type et état du document, biens du document, lecture seule), sinon elle ne change pas. 20 changent et 19 ne changent pas.

**Pages tranchées qui changent** (dans le lot de leur écran ; W1 ayant ses 35 pages, celles de E5.4, E5.6 et E5.9 vont dans W1b, le lot ajouté juste après lui) :
- `images-module-1d/images-module-19-E19.1-produits-aucun-inventaire.html` (E19.1, lot W1) : même liste que la page du plan (11 produits, « Affichage de 1 à 11 sur 11 »), seule la tuile de l’inventaire diffère
- `images-module-1d/images-module-19-E19.1-produits-lecture-seule.html` (E19.1, lot W1) : sans « Nouveau modèle » : société suspendue, lecture seule (societe-et-etablissements.md l. 18) ; la bascule ne change que l’affichage
- `images-module-1d/images-module-19-E19.1-produits-menu-ouvert.html` (E19.1, lot W1) : liste de 10 produits (« Affichage de 1 à 10 sur 10 »), menu ouvert par-dessus
- `images-module-1d/images-module-19-E19.1-produits-sans-valeur.html` (E19.1, lot W1) : sans « Nouveau modèle » : R. Diallo, vendeur, ne crée ni ne modifie les fiches de produit (catalogue.md l. 52), et la page n’a pas « Nouveau produit »
- `images-module-1d/images-module-05-E5.2-fiche-produit-achats.html` (E5.2, lot W1) : fiche de SUP-VOIT, onglet « Achats »
- `images-module-1d/images-module-05-E5.2-fiche-produit-sans-valeur.html` (E5.2, lot W1) : sans le lien de rattachement à un modèle : la page de R. Diallo n’a pas de bouton de modification de la fiche (catalogue.md l. 52)
- `images-module-19/N19.8-etiquettes-de-prix-planche-40.html` (N19.8, lot W1) : mêmes quatre produits que la page du plan, format 40 étiquettes
- `images-module-1d/images-module-05-E5.4-liste-achats-lecture-seule.html` (E5.4, lot W1b) : la page n’a pas « Nouvelle facture d’achat » (lecture seule) : le bouton se place à côté du titre
- `images-module-1d/images-module-05-E5.5-facture-a-recevoir.html` (E5.5, lot W1b) : sans le champ « Échéance » : la facture du fournisseur, qui l’écrit, n’est pas encore là (prix-et-tva-des-achats.md l. 22 ; QM154)
- `images-module-20b/F20b.2-E5.5-facture-a-recevoir-piece.html` (E5.5, lot W1b) : même formulaire que images-module-1d/images-module-05-E5.5-facture-a-recevoir.html, pièce déposée ; sans le champ « Échéance » (prix-et-tva-des-achats.md l. 22 ; QM154)
- `images-module-1d/images-module-05-E5.6-fiche-achat-frais.html` (E5.6, lot W1b) : achat ACH-MTR-2027-000089 de Reconditionneur Atlantique, en France, sans avoir fournisseur
- `images-module-1d/images-module-05-E5.6-joindre-la-facture.html` (E5.6, lot W1b) : la fiche de ACH-MTR-2027-000092, derrière la fenêtre, ne reçoit ni échéance, ni restant à payer, ni « Noter le paiement » : facture à recevoir (QM154)
- `images-module-20/F20.8-E5.6-fiche-achat-bandeau-comptable.html` (E5.6, lot W1b) : même achat ACH-MTR-2027-000088 que la page du plan, bandeau du cabinet
- `images-module-20/F20.8-E5.6-fiche-achat-bandeau-sans-comptable.html` (E5.6, lot W1b) : même achat ACH-MTR-2027-000088 que la page du plan, bandeau sans comptable
- `images-module-20b/F20b.3-E5.6-fiche-achat-frais-piece-ouvrable.html` (E5.6, lot W1b) : même achat ACH-MTR-2027-000089 que images-module-1d/images-module-05-E5.6-fiche-achat-frais.html, pièce ouvrable
- `images-module-1d/images-module-05-E5.9-essai-arrondi-au-dessus.html` (E5.9, lot W1b) : mêmes paramètres de Montreuil que la page du plan, essai du barème arrondi au-dessus
- `images-module-1d/images-module-05-E5.9-prix-de-vente-lecture-seule.html` (E5.9, lot W1b) : le compte consulte le barème sans le régler (bandeau de la page) : le réglage de la remise de fidélité, dans les mêmes paramètres, se montre en lecture
- `images-module-1d/images-module-07-E7.6-facture-envoyer-par-e-mail-premier-envoi.html` (E7.6, lot W2) : même facture FAC-MTR-2027-000394 que la page du plan (CAB-USBC1, COQ-IP15 : des biens), fenêtre « Envoyer par e-mail » par-dessus
- `images-module-1d/images-module-07-E7.2-fiche-devis-accepte-retractation.html` (E7.2, lot W2) : devis accepté, délai de rétractation en cours : la règle n’attend pas la fin du délai
- `images-module-1d/images-module-06-E6.2-factures-lecture-seule.html` (E6.2, lot W6) : établissement fermé, lecture seule : la page n’a pas « Nouvelle facture », le bouton se place à côté du titre

**Pages tranchées qui ne changent pas**, avec leur raison :
- E5.6, 1 page · `images-module-05-E5.6-fiche-achat-a-recevoir` : facture à recevoir ACH-MTR-2027-000092 : ni échéance (aucune facture du fournisseur ne l’écrit encore), ni restant à payer, ni « Noter le paiement » avant « Joindre la facture » (prix-et-tva-des-achats.md l. 22 ; achats-et-stock.md l. 28 ; QM154, option a)
- E7.6, 4 pages · `images-module-07-E7.6-facture-encaisser-intervention-urgente` (FAC-MTR-2027-000410 : Dépannage : remplacement du connecteur de charge), `images-module-07-E7.6-facture-encaisser-refuse-sept-jours` (FAC-MTR-2027-000415 : Remplacement de batterie), `images-module-07-E7.6-facture-envoyer-prefere-le-papier` (FAC-MTR-2027-000415 : Remplacement de batterie), `images-module-07-E7.6-fiche-facture-devis-signe-hors-etablissement` (FAC-MTR-2027-000415 : Remplacement de batterie) : la facture ne porte qu’une ligne de service : aucun bien, donc pas de bon de livraison (documents-de-vente.md l. 129)
- N25.16, 1 page · `N25.16-virement-recu` : la fenêtre « Noter un virement reçu » ne montre que le numéro de la facture, la date, le montant et la référence, ni la société ni les lignes : la formule se lit sur la facture (N25.16-facture-de-piliqi) (abonnements.md l. 54 et l. 94 (la formule est celle des lignes de la facture ; la note d’un virement reçu, par un seul opérateur))
- N25.4, 13 pages · `N25.4-fiche-societe-attente` (onglet « Identité et état »), `N25.4-fiche-societe-close` (onglet « Identité et état »), `N25.4-fiche-societe-mise-en-demeure` (onglet « Identité et état »), `N25.4-fiche-societe-resiliee` (onglet « Identité et état »), `N25.4-fiche-societe-revoquee` (onglet « Identité et état »), `N25.4-fiche-societe-suspendue-editeur` (onglet « Identité et état »), `N25.4-fiche-societe-suspendue-impaye` (onglet « Identité et état »), `N25.4-fiche-societe-validee-comptes` (onglet « Comptes »), `N25.4-fiche-societe-validee-etablissements` (onglet « Établissements »), `N25.4-fiche-societe-validee-ouvertures` (onglet « Ouvertures »), `N25.4-fiche-societe-validee-procedures` (onglet « Procédures »), `N25.4-fiche-societe-validee-verification` (onglet « Vérification »), `N25.4-fiche-societe-validee` (onglet « Identité et état ») : la page montre un autre onglet de la fiche ; la formule va dans l’onglet « Abonnement », après « État Actif » (N25.4-fiche-societe-validee-abonnement) (administration-de-l-editeur.md l. 44 (la fiche montre à part identité, établissements, comptes, vérification, abonnement, procédures et ouvertures))

| Écran | Page du plan | Même ajout | Change (tranchée) | Ne change pas (tranchée) | Exclues |
|---|---|---|---|---|---|
| E19.1 | `images-module-1d/images-module-19-E19.1-produits.html` | 0 | 4 | 0 | 0 |
| E5.2 | `images-module-1d/images-module-05-E5.2-fiche-produit-prix.html` | 2 | 2 | 0 | 0 |
| N19.8 | `images-module-19/N19.8-etiquettes-de-prix.html` | 0 | 1 | 0 | 0 |
| E5.4 | `images-module-1d/images-module-05-E5.4-liste-achats.html` | 1 | 1 | 0 | 0 |
| E5.5 | `images-module-1d/images-module-05-E5.5-totaux-par-taux.html` | 22 | 2 | 0 | 0 |
| E5.6 | `images-module-1d/images-module-05-E5.6-fiche-achat.html` | 0 | 5 | 1 | 0 |
| E5.9 | `images-module-1d/images-module-05-E5.9-prix-de-vente.html` | 0 | 2 | 0 | 0 |
| E7.6 | `images-module-1d/images-module-07-E7.6-fiche-facture-envois.html` | 0 | 1 | 4 | 0 |
| E7.2 | `images-module-1d/images-module-07-E7.2-fiche-devis-accepte-envois.html` | 0 | 1 | 0 | 11 |
| N10.4 | `images-module-10/N10.4-mes-notes-de-frais.html` | 5 | 0 | 0 | 1 |
| N24.1 | `images-module-24/N24.1-abonnement-actif.html` | 0 | 0 | 0 | 3 |
| N25.16 | `images-module-25/N25.16-facture-de-piliqi.html` | 0 | 0 | 1 | 0 |
| N25.4 | `images-module-25/N25.4-fiche-societe-validee-abonnement.html` | 0 | 0 | 13 | 0 |
| E6.2 | `images-module-1d/images-module-06-E6.2-factures-nature-et-recherche.html` | 2 | 1 | 0 | 0 |

La liste entière, page par page et ajout par ajout, avec le tri et la décision, est dans `o-freres.txt` et dans `plan.json` (`pages_soeurs`). Les pages de la liste K y sont marquées « K » : celles du plan sont dans le lot W6.

## Repris par le plan des caisses (19/12/2026)

Les 9 pages suivantes quittent le lot W6 : le plan des caisses (lots K5 à K7) applique leurs changements Z056 à Z060, Z071 et Z160 à Z169 avec les montants de la TVA de novembre (QM139 a). Z164 est remplacé par la ligne K23, qui reprend la ligne W3. W6 passe de 18 à 9 pages. W4 et W5 sont remplacés par le plan des abonnements (AB1 à AB4).

- images-module-1d/images-module-06-E6.2-factures-nature-et-recherche.html
- images-module-1d/images-module-10-E10.4-tresorerie.html
- images-module-1d/images-module-10-E10.4-tresorerie-sans-releve.html
- images-module-1d/images-module-06-E6.2-factures-liste-vide.html
- images-module-1d/images-module-06-E6.2-factures-puces-transforme-et-cheque-impaye.html
- images-module-1d/images-module-06-E6.2-factures-lecture-seule.html
- images-module-10/N10.7-tresorerie-semaines-a-venir-sans-releve.html
- images-module-10/N10.7-tresorerie-semaines-a-venir.html
- images-module-10/N10.7-tresorerie-semaines-a-venir-refus-compte.html

# Partie 19 · Stock avancé : comptage, casse, catégories, unités, import, cession d'un établissement

Images proposées, à accepter par l'éditeur. Aucun code de PILIQI n'est écrit. Ouvrir `index.html`.

## Ce que contient le dossier

- 103 pages HTML, chacune en clair et en sombre, à 1 280 px et à 390 px : 412 images WebP sans perte, au facteur 2 ; 90 images « Tel qu'il est » (`depart-<page>-clair-<1280|390>.webp` ; 43 copiées des images des parties 4, 5, 7, 9, 11 et 14, 2 dessinées d'après le code de la maquette) et leurs pages `depart-*.html`.
- Ajouts aux écrans existants : 26 pages (E19.1 à E19.10). Corrections proposées : 19 pages (F19.1, F19.2, F19.4, E19.11, E19.12, E19.13). Écrans nouveaux : 57 pages (N19.1 à N19.10). Question ouverte : 1 page (C19.12).
- Aucune image ne dépasse 13 846 px de haut. Aucun défilement de côté de la page à 390 px ; un tableau large (liste des fiches à la fenêtre du cabinet, à celle de l'expert-comptable) défile dans sa propre carte. Aucun mot « magasin », aucun script, aucun appel externe. Chaque message du tableau de l'étude figure au moins une fois (contrôlé par recherche dans les pages).

## Notes qui valent pour toutes les pages

- Chaque page a en tête sa bande : la marque (Ajout, Correction proposée, Nouvel écran, Question ouverte), puis « Changé », « Ajout », « Retiré » avec la raison et la ligne de règle, puis les lignes de fond (D1 à D6 : `cahier/4` R300 à R309 ; « Q19.n, recommandation appliquée (a) » ; « Données fixes »). Les règles installées dans `.claude/rules/` l'emportent sur l'étude.
- Corrections : la première ligne de la bande de chaque « Correction proposée » dit : « Correction exigée par la règle citée : elle s'applique, sauf si vous dites non. Si vous dites non, l'écran reste tel qu'il est et la règle se revoit. »
- Questions Q19.1 à Q19.6 : l'option a est dessinée et appliquée, hors la phrase de la page « TVA » de Q19.5 (voir C19.12).
- C19.12 reste ouverte : N19.10 « Documents de la cession » est dessinée sans « État du stock au JJ/MM/AAAA » ni « Chiffres d'affaires mensuels HT » ; elle garde la valeur HT du stock sorti et le rappel de « Télécharger les documents ». Les deux documents et la phrase de la page « TVA » ne figurent que sur la page `C19.12-documents-de-la-cession-deux-documents`, marquée « Question ouverte : ne s'applique pas ; la décision de l'éditeur du 08/12/2026 s'applique en attendant ».
- Contradictions C19.1 à C19.11 : aucune page, aucune ne change un écran.
- Données fixes : celles de la maquette (Mobile Express, établissements de Montreuil, Vincennes, Lyon, Paris Oberkampf ; Cabinet Exemple ; Jean P., Cabinet Voisin). Date de référence : vendredi 3 décembre 2027. Les fiches (CMP-MTR-2027-0001 à 0002, CAS-MTR-2027-0001 à 0005, TRF-MTR-2027-0001), les écarts, les valeurs et la TVA à reverser sont fictifs et exacts au centime (coût moyen à quatre décimales, TVA d'une ligne arrondie une seule fois). Le total du stock de Montreuil est 7 696,74 €. Premier inventaire complet daté du 14/01/2027, après l'inventaire d'ouverture validé le 12/01/2027.
- Codes-barres : 9 des 10 codes-barres de la maquette ont une clé EAN-13 fausse ; les pages de cette partie les corrigent (ex. 2713831339468 devient 2713831339468). Les images « Tel qu'il est » gardent les anciens.
- Aucun écran d'un établissement n'en nomme un autre (transfert : « Vers un autre établissement de la société », « Reçu d'un autre établissement de la société ») ; seul l'espace de la société nomme ses établissements. Aucune pièce d'identité, aucun domicile ni numéro de série chez le cabinet ; une ligne ne se désigne jamais par son `id`.
- Alertes de la capture : les contrastes un peu faibles (puces « Stock bas », « Validé », « En attente », « proposé », date sombre du tableau de bord), le texte coupé de 1 à 2 px de `fi-ta`, la bulle d'aide hors écran à 390 px et le bouton « Télécharger en CSV » de l'expert-comptable viennent des pages de départ des parties 5, 7, 11 et 14, que ces pages gardent telles quelles.

## Retouches du 13/12/2026 (commit dfbb8f0b)

- E19.6 : la case s'appelle « Fiches de stock » (fiche de comptage, de casse et de transfert validée de la période, en PDF avec ses pièces jointes, jamais un brouillon), visible seulement par qui voit la valeur du stock, dans l'établissement comme dans l'espace de la société ; bande citant `emails-audit-fichiers.md` l. 53.
- E19.10 : la carte d'un établissement cédé ou en cession garde « Gérer » (il ouvre la fiche, qui reste lisible) et gagne « Documents de la cession » ; le menu « ⋯ » n'offre plus aucun geste (`achats-et-stock.md` l. 96, `societe-et-etablissements.md` l. 26). Le code de la maquette (`entreesDuMenuM1`) cachait déjà, pour un établissement cédé, « Changer de SIRET », « Indiquer comme principal », « Fermer », « Rouvrir » et « Céder » : sur la carte « Cédé », le menu n'est donc pas un changement. Le « Tel qu'il est » de la carte cédée est dessiné d'après ce code : puces « Ouvert » et « Cession enregistrée », « Gérer » seul ; la page garde la puce « Cession enregistrée » telle quelle (aucune règle ne la renomme) et n'ajoute que « Documents de la cession ». Aucune page de la partie ne montre « Cédé » comme puce ; la carte « Cession en cours » suit `achats-et-stock.md` l. 95.
- Les citations de `achats-et-stock.md` après la l. 95 et de `emails-audit-fichiers.md` après la l. 52 ont pris une ligne de plus (calculées par le script à chaque construction).

## Écrans des parties précédentes que les règles de la partie 19 rendent faux

Corrections proposées : N4.7 (import : « 1 000 lignes » devient « 5 Mo et 20 000 lignes », source des clients, effacement à trente jours, file d'attente), N5.8 « État du stock » (phrase du dernier inventaire, regroupement par catégorie), N14.2 cabinet et expert-comptable déclaré (F19.7, trouvé par moi : l'écran regroupait par famille et origine en valeur d'achat et comptait les objets en dépôt), E9.12 (F19.1 : les deux champs « nom retapé » et « mot de passe »), E5.3 et F5.13 (F19.2 : phrase du « Stock actuel »), E5.8 (F19.4 : la bulle « Un établissement n'a qu'un inventaire d'ouverture » est fausse).
Déjà justes : N11.9 (F19.5, déjà « hors l'écriture du stock, s'extourne d'elle-même »), les images anciennes de F19.3 (seulement vérifiées), F19.6 (aucun écran).

## Textes de moi, à relire

Séries CMP-, CAS-, TRF- ; « Association Solidarité 93 » ; chiffres de la cession de Vincennes (5 218,30 € HT, 8 produits, 4 objets d'occasion à 780,00 €) ; « Téléphonie Lambert SARL » ; messages « fichier trop gros », « import interrompu par une erreur », « colonne « code_barres » manque » ; « Une quantité comptée est un nombre entier, zéro ou plus » ; « La valeur du stock sorti sera disponible à la fin de la cession » ; « Cet établissement n'avait aucun stock à sortir » ; la liste des unités et leurs codes ; l'état du stock de Lyon 3e · Guillotière (4 535,20 €, 379 unités) ; (la case « Fiches de stock » de la page de la société n'est plus une extension : `emails-audit-fichiers.md` l. 53 la couvre) ; la phrase de la page « TVA » de Q19.5 ; les rappels E19.5 dessinés à des dates ultérieures (14/12/2027, 15/01/2028).

## Non dessiné

Refus d'import « pas un texte » et « antivirus » (même fenêtre que N4.7 / E19.11) ; l'entrée d'import dans le menu « ⋯ » après la première vente ; le bloc « Stock négatif » de la validation d'un comptage ; la variante « sans stock » de la fenêtre de cession (E19.9) ; la page « TVA » du mois seule.

## Balayage des données du 14/12/2026

- Données fixes · code-barres 3700045678116 → 2700045678117, préfixe 2 des usages restreints et clé recalculée (1 page).
- Données fixes · code-barres 3700045678284 → 2700045678285, préfixe 2 des usages restreints et clé recalculée (1 page).
- Données fixes · code-barres 3700045678901 → 2700045678902, préfixe 2 des usages restreints et clé recalculée (2 pages).
- Données fixes · code-barres 3711884002826 → 2711884002827, préfixe 2 des usages restreints et clé recalculée (9 pages).
- Données fixes · code-barres 3711951113301 → 2711951113302, préfixe 2 des usages restreints et clé recalculée (9 pages).
- Données fixes · code-barres 3711952099048 → 2711952099049, préfixe 2 des usages restreints et clé recalculée (12 pages).
- Données fixes · code-barres 3712018223780 → 2712018223781, préfixe 2 des usages restreints et clé recalculée (11 pages).
- Données fixes · code-barres 3712019209516 → 2712019209517, préfixe 2 des usages restreints et clé recalculée (10 pages).
- Données fixes · code-barres 3712086319996 → 2712086319997, préfixe 2 des usages restreints et clé recalculée (10 pages).
- Données fixes · code-barres 3713831339465 → 2713831339468, préfixe 2 des usages restreints et clé recalculée (1 page).
- Données fixes · code-barres 3713831339467 → 2713831339468, préfixe 2 des usages restreints et clé recalculée (13 pages).
- Données fixes · code-barres 3713898449949 → 2713898449940, préfixe 2 des usages restreints et clé recalculée (10 pages).
- Données fixes · code-barres 3714165906103 → 2714165906104, préfixe 2 des usages restreints et clé recalculée (16 pages).
- Données fixes · code-barres 3714233016581 → 2714233016582, préfixe 2 des usages restreints et clé recalculée (12 pages).
- Données fixes · code d’activité 47.42Z (NAF rév. 2) → 47.40Y (NAF 2025) (9 pages).
- Données fixes · code d’activité 47.42Z (NAF rév. 2) → 95.10Y (NAF 2025) (9 pages).
- Données fixes · code d’activité 47.79Z (NAF rév. 2) → 47.40Y (NAF 2025) (9 pages).
- Bande · une ligne « Données fixes » ajoutée dans la liste des changements de 14 pages dont les numéros ou les codes diffèrent maintenant de ceux de leur page « tel qu’il est » : E19.1-produits, E19.1-produits-aucun-inventaire, E19.1-produits-lecture-seule, E19.1-produits-menu-ouvert, E19.1-produits-sans-valeur, E19.10-bandeau-cession-en-cours, E19.10-carte-cedee, E19.10-carte-cession-en-cours, E19.12-etat-du-stock, E19.12-etat-du-stock-aucun-inventaire, E19.12-etat-du-stock-par-categorie, E19.9-ceder-dernier-etablissement, E19.9-ceder-etablissement, F19.1-ceder-etablissement-champs.
- Images · 28 pages recapturées sur 28 modifiées (112 images, mêmes variantes qu’avant : clair et sombre à 1 280 et à 390 px, clair seul pour les pages « tel qu’il est », WebP sans perte, mêmes noms) : C19.12-documents-de-la-cession-deux-documents, E19.1-produits, E19.1-produits-aucun-inventaire, E19.1-produits-lecture-seule, E19.1-produits-menu-ouvert, E19.1-produits-sans-valeur, E19.10-bandeau-cession-en-cours, E19.10-carte-cedee, E19.10-carte-cession-en-cours, E19.12-etat-du-stock, E19.12-etat-du-stock-aucun-inventaire, E19.12-etat-du-stock-par-categorie, E19.2-fiche-produit-mouvements, E19.2-fiche-produit-sans-valeur, E19.3-modification-produit, E19.3-modification-produit-unite-changee, E19.9-ceder-dernier-etablissement, E19.9-ceder-etablissement, F19.1-ceder-etablissement-champs, F19.2-stock-actuel-fiche, N19.10-documents-de-la-cession, N19.10-documents-de-la-cession-en-cours, N19.10-documents-de-la-cession-sans-stock, N19.2-fiche-comptage-code-barres-inconnu, N19.5-feuille-de-comptage, N19.5-feuille-de-comptage-avec-livre, N19.7-import-inventaire-apercu, N19.9-entree-transfert-produit-inconnu.

- Pages retirées (achats-et-stock.md l. 119, Q19.2 bis) : `N19.4-transfert-sortie.html`, `N19.9-entree-transfert-produit-inconnu.html`, `N19.9-entree-transfert-territoire-non-coche.html`, `N19.9-entree-transfert-validee.html`, `N19.9-entree-transfert.html` : PILIQI ne fait aucun transfert de marchandises entre établissements ; ces pages restent dans le dossier, ne se suivent plus et ne se codent pas.

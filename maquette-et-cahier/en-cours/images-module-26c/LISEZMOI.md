# Défauts de fond : six pages corrigées

Images seulement : aucun code de PILIQI n’est écrit. Ce dossier (`images-module-26c/`) garde, pour chacune des six pages, la page corrigée (même nom que dans son dossier d’origine, avec ses quatre images clair et sombre, 1 280 et 390 px, WebP sans perte) et son **« Tel qu’il est »** (`depart-<nom>.html`, avec ses quatre images d’avant la correction). Chaque page est corrigée **sur place** dans le dossier de sa partie (`images-module-18/`, `images-module-20/`, `images-module-21/`) ; `index.html` range les six pages avec leur avant.

Les règles citées (`.claude/rules/`, commit 5a9178de) ont été relues ligne par ligne à ce commit avant d’être écrites dans les bandes.

## Les pages de ce dossier

| Repère | Page | Dossier d’origine | Ce qui change | Règle | Départ |
|---|---|---|---|---|---|
| E18.3 | `E18.3-remunerations-correction-acces` | `images-module-18/` | Le compte montré n’est plus S. Renaud, propriétaire, mais N. Bernard, administrateur de tous les établissements de SAS Atelier Morel (déjà montré en E24.2), sans l’autorisation « Paie » : son menu, celui de l’administrateur de F1.1, sans « Journal d’audit », sans « Rémunérations » ni « Paie » sous « Mon cabinet », pied « Administrateur ». Lignes « Correction proposée » et « Changé » de la bande réécrites d’après la règle exacte. La page de refus devient « Cette page n’est pas ouverte à votre compte. » (écran de l’espace courant que ce compte n’a pas, modèle de N21.1, titre « Rémunérations », sans cadre) au lieu de « Page introuvable. ». | comptes-et-equipe.md l. 66 (« Rémunérations » ne s’ouvre qu’au propriétaire et à l’administrateur qui a aussi l’autorisation « Paie ») ; l. 67 ; l. 72 ; ecrans.md l. 70 ; isolation-et-lectures.md l. 26 ; ecrans.md l. 90 | `depart-E18.3-remunerations-correction-acces` |
| E18.3 | `E18.3-remunerations-atelier-morel` | `images-module-18/` | Seule la ligne « Ajout » de la bande sur l’accès à la page est réécrite d’après la règle (l’administrateur qui a aussi « Paie », de tous les établissements ou d’une sélection pour ses seuls établissements employeurs). L’écran ne change pas. | comptes-et-equipe.md l. 66 | `depart-E18.3-remunerations-atelier-morel` |
| E18.3 | `E18.3-remunerations-pieces-et-dsn` | `images-module-18/` | Même ligne de bande réécrite. L’écran ne change pas. | comptes-et-equipe.md l. 66 | `depart-E18.3-remunerations-pieces-et-dsn` |
| N20.2 | `N20.2-piece-introuvable` | `images-module-20/` | « Pièce introuvable dans cet établissement. » devient la page « Page introuvable. » du panneau d’un établissement, celle de N23.7 (mêmes titre, phrase et aspect). Bande : ligne « Changé » ajoutée, message retiré de la ligne « Ajout » ; citation de la ligne « IL20.1 » corrigée (l. 22 et ecrans.md l. 45 au lieu d’isolation-et-lectures.md l. 61). | ecrans.md l. 71 ; ecrans.md l. 70 ; isolation-et-lectures.md l. 22 et 26 | `depart-N20.2-piece-introuvable` |
| N20.3 | `N20.3-fournisseur-introuvable` | `images-module-20/` | « Fournisseur introuvable dans la société. » devient la page « Page introuvable. » de l’espace de la société, nue (sans cadre), la même partout. Bande : ligne « Changé » ajoutée, message retiré de la ligne « Ajout » ; citation de la ligne « IL20.1 » corrigée (l. 22 et 26 au lieu de l. 61). | ecrans.md l. 71 ; ecrans.md l. 70 ; isolation-et-lectures.md l. 22 et 26 | `depart-N20.3-fournisseur-introuvable` |
| N21.3 | `N21.3-demande-introuvable` | `images-module-21/` | « Demande introuvable dans la société. » devient la page « Page introuvable. » de l’espace de la société, nue (sans cadre), la même partout. Bande : ligne « Changé » ajoutée, message retiré de la ligne « Ajout ». | ecrans.md l. 71 ; donnees-personnelles.md l. 19 | `depart-N21.3-demande-introuvable` |

## Ce que disent les règles (texte court, commit 5a9178de)

- `comptes-et-equipe.md` l. 66 : « Rémunérations » et les pièces de paie ne s’ouvrent qu’au propriétaire et à l’administrateur qui a aussi l’autorisation « Paie » : celui de tous les établissements, parmi les finances ; celui d’une sélection, seule page des finances qu’il ouvre, pour les seuls établissements employeurs de sa portée.
- `comptes-et-equipe.md` l. 67 : dans « Mon cabinet », l’administrateur de tous les établissements lit ce que voit le propriétaire, hors la paie et le foyer fiscal sans l’autorisation « Paie ».
- `comptes-et-equipe.md` l. 72 : un compte « Paie » ne lit la paie que des établissements employeurs de sa portée.
- `ecrans.md` l. 70 : une fiche ou un panneau d’un autre établissement ou d’une autre société, ou qui n’existe pas, reste « Page introuvable. », la même page dans les deux cas.
- `ecrans.md` l. 71 : une page qui désigne une fiche absente, ou hors de la portée du compte, affiche « Page introuvable. », la même page partout ; jamais un texte propre à l’écran.
- `ecrans.md` l. 45 : le serveur relit la fiche avant toute écriture ; une fiche qui n’y est plus donne « Page introuvable. ».
- `ecrans.md` l. 90 : le menu de l’espace de la société ne montre à un administrateur que les entrées que ses autorisations lui ouvrent, jamais celles des gestes réservés au propriétaire (journal d’audit…).
- `donnees-personnelles.md` l. 19 : la demande se désigne par son uuid ; un uuid inconnu ou d’ailleurs répond « Page introuvable. ».
- `isolation-et-lectures.md` l. 22 : chaque ligne se désigne par son uuid, jamais par son id ; l. 26 : une fiche absente et une fiche hors portée rendent la même page « Page introuvable. ».

## E18.3 · le compte montré

La page refuse l’accès : le compte montré doit être un compte que l. 66 refuse, et la page dit « Cette page n’est pas ouverte à votre compte. ». Aucune personne n’est créée : N. Bernard, administrateur de tous les établissements de SAS Atelier Morel, existe déjà dans les données montrées (`images-module-24/E24.2-societe-suspendue-pour-impaye-administrateur`) ; il n’a pas l’autorisation « Paie » (état illustratif). Le menu est celui de l’administrateur de `images-module-1b/F1.1-menu-espace-client-administrateur` : sans « Journal d’audit » (ecrans.md l. 90), « Rémunérations » retiré des finances (l. 66), « Paie » retirée de « Mon cabinet » (l. 67) ; « Comptes », « Établissements », « Données personnelles » (donnees-personnelles.md l. 20), les autres entrées des finances et de « Mon cabinet », « Identité et paramètres fiscaux » et « Comptes et rôles » sont gardées ; le pied du menu dit « Administrateur » au lieu de « Propriétaire ». La page de refus est la page standard « Cette page n’est pas ouverte à votre compte. » (403) de l’espace de la société, copiée de `images-module-21/N21.1-donnees-personnelles-compte-sans-acces` (alerte d’attention, sans cadre orange), avec le titre « Rémunérations » : « Rémunérations » est un écran de l’espace courant que ce compte n’a pas (ecrans.md l. 70 ; isolation-et-lectures.md l. 26), et non une fiche absente.

## Pages introuvables · l’espace choisi

- `N20.2-piece-introuvable` : panneau d’un établissement (menu de l’établissement Montreuil · Croix-de-Chavaux, H. Perrin, responsable) : page de `images-module-23/N23.7-page-introuvable` (titre « Page introuvable. », phrase « Page introuvable. »).
- `N20.3-fournisseur-introuvable` : espace de la société (menu de la société, S. Haddad, propriétaire) : la page « Page introuvable. » de l’espace de la société, la même partout, nue : « Page introuvable. » suivie de « Cette page n’existe pas ou n’est pas dans votre périmètre. », sans cadre ni pastille, N20.3 et N21.3 étant des écrans nouveaux.
- `N21.3-demande-introuvable` : espace de la société (menu de la société, S. Haddad, propriétaire) : même page nue que N20.3.

Les `<title>` et la description de ces trois pages disent « page introuvable » au lieu de l’ancien message. Les bandes gardent leurs autres lignes, dont les citations ont été vérifiées : celles de la ligne « IL20.1 » de N20.2 et de N20.3 (isolation-et-lectures.md l. 61) ne disaient pas ce qu’elles citaient et sont corrigées.

# Module 1 : images des écrans, acceptées par l'éditeur le 08/12/2026

Vingt écrans nouveaux dans le style accepté le 08/12/2026 (`ecrans.md`) :
- les quatre du temps 1, refaits avec le SIREN fictif de Maison Ferrand, 007 788 995 : même dessin, données de `m01.js` ;
- les quatorze du temps 2 : fiche d'un établissement, autorisations, « Je vends moi-même ici », étapes 3 et 4 de la création, Guyane, bulle du territoire, et cinq refus ;
- les deux du temps 3 : la confirmation du retrait d'une activité (« Revente d'articles » à Lyon, « Objets d'occasion » à Vincennes).

Toutes acceptées par l'éditeur le 08/12/2026 (`ecrans.md`) : la fiche d'un établissement et « Rôle et autorisations » prennent ces nouveaux dessins. Les écrans du module 1 se codent comme elles.

## Comment lire ce dossier

- `index.html` montre les 80 images. Chaque image est dans un simple `<div class="cadre">`, sans chargement différé ni lien.
- Chaque écran a sa page HTML autonome, du même nom que ses images. Elle n'a ni script ni appel extérieur ; la police Inter est intégrée et les icônes sont en SVG dans la page.
  - Les bulles « i » et les menus « ⋯ » s'ouvrent au clic (`<details>`).
  - Les fenêtres, dont « Rôle et autorisations », sont dessinées ouvertes.
  - Derrière un voile, la page est `inert`.
- Chaque écran existe en mode clair et sombre, à 1280 px et à 390 px, en PNG au facteur 2 : `<écran>-<clair|sombre>-<1280|390>.png`.
- Styles : les feuilles de la maquette (`app.css` à `app6.css`), plus `module-1.css`.
  - La partie acceptée de `module-1.css` (sections 1 à 21) n'a pas changé d'un octet.
  - Le temps 2 ajoute les sections 22 à 30 après elle, le temps 3 la section 31 (sections 1 à 30 inchangées d'un octet).
  - Le 09/12/2026, les sections 26, 29 et 30 changent (la grande fenêtre remplace le tiroir) ; les sections 1 à 25, 27, 28 et 31 sont inchangées d'un octet. Seules les trois images « Rôle et autorisations » sont refaites ; les autres images, qui n'emploient ni le tiroir ni ces règles, restent celles du 08/12/2026.
  - Aucun fichier de la maquette n'est modifié.
- Barre du haut et menu : ceux de la maquette, sans le bandeau de démonstration. Ils sont verts dans l'administration de la société et indigo dans le panneau de l'établissement.
- Le menu suit le compte qui regarde :
  - L. Ferrand, administrateur de Fort-de-France seul, ne voit que Tableau de bord, Comptes, Vérification, Établissements, Les caisses et Télécharger les documents ;
  - « Caisse » n'est au menu de Lyon que là où le propriétaire y vend (C1) ;
  - Vincennes a « Occasions › Livre de police ».
- Données : `maquette/demo/fictif/m01.js`.
  - SAS Maison Ferrand, SIREN 007 788 995, et ses cinq établissements :
    - LYO …00012 ;
    - FDF …00020 ;
    - MAR …00046 ;
    - GUS …00061, fermé temporairement ;
    - SPM …00079.
  - Ses comptes : C. Ferrand, L. Ferrand, M. Joseph, D. Roux et A. Vidal.
  - Pour le cas des objets d'occasion : SAS Mobile Express, Vincennes …00037, S. Haddad, T. Girard et E. Caron.
  - Chaque SIREN et chaque SIRET passe la clé de Luhn.
  - Les dates partent du jour d'ancrage, le 03/12/2027, et s'affichent à l'heure de Paris.
  - Les codes de commune sont ceux de l'INSEE, puisque `m01.js` n'en a pas (voir les corrections).
- Messages : ceux de `maquette/demo/messages-fr.json`, sauf les textes proposés, signalés (C1 et C3, puis les deux fenêtres du temps 3).

## Temps 1 refait : seules les données changent

| Écran | Ce qui change |
|---|---|
| `A-etablissements` | Les cinq établissements de `m01.js` au lieu de six inventés. Les chiffres deviennent : Ouverts 4 sur 5, Fermés 1, Territoires 5 dont 3 sans TVA, Répertoire Sirene 4 sur 4. Gustavia est fermé le 24/10/2027. Le menu « ⋯ » est ouvert sur Fort-de-France, puisque Atelier Ferrand n'existe plus. |
| `A-creation-etape-1` | Les tuiles libres du répertoire sont Cave Ferrand · Terreaux (…00038, 47.25Y, Lyon 1er, 69381), choisie, et Cayenne (…00053, 47.27H, 97302). « Déjà dans PILIQI » liste LYO, FDF, MAR, GUS et SPM. |
| `A-creation` | Le rappel de Cave Ferrand avec son nouveau SIRET. |
| `B-equipe` | L'équipe de Lyon dans `m01.js` : M. Joseph, responsable, avec « + Télécharger les documents » ; D. Roux, vendeur, 17 sur 51, dont le mot de passe est encore son identifiant ; A. Vidal, observateur, 8 sur 51. Le propriétaire ne vend pas à Lyon : l'interrupteur est éteint et « Caisse » n'est pas au menu. Le menu « ⋯ » de D. Roux est ouvert. |

Les comptes suspendu et jamais connecté du temps 1 ne sont pas à Lyon dans `m01.js`. Le compte suspendu reparaît à Vincennes (E. Caron, derrière la fenêtre). La seule classe acceptée qu'aucune page n'emploie plus est `carte-membre__alerte--info` (« Caisse ouverte depuis 08:30 » d'un vendeur) ; elle reste pour l'écran qui en aura l'usage.

## Temps 2

### Création d'un établissement (administration de la société, C. Ferrand)

- `A-creation-etape-3` « Votre vente » :
  - le propriétaire coche pour lui-même « Je vends moi-même ici » dans Cave Ferrand ;
  - ce que la case ouvre est montré en pastilles : tickets et factures, encaissements, bons d'avoir, vente sans stock, caisse personnelle ;
  - le mot de passe est redemandé ;
  - la phrase « Le propriétaire seul la coche, pour lui-même » ; le détail est dans la bulle.
- `A-creation-etape-4` « Récapitulatif » :
  - quatre cartes : Établissement, Activités, Votre vente, Numéros, chacune avec « Modifier » ;
  - une ligne dit que le code CAV ne change plus dès le premier document et que le territoire est fixé ;
  - le bouton « Créer l'établissement ».
- `A-creation-guyane` : Cayenne est choisie. Le territoire est Guyane, sans TVA, avec l'avertissement du catalogue (`avertissement.etablissements.octroi_de_mer_non_calcule`) : « La TVA n'existe pas dans ce territoire, et PILIQI ne calcule pas l'octroi de mer de cet établissement. »
- `A-creation-bulle` : l'étape 1 avec la bulle « i » du territoire ouverte. Le territoire se lit au code de commune entier, à défaut au code postal entier, jamais à ses trois premiers chiffres, et il est fixé par le premier contrôle concluant.

### Fiche d'un établissement : `A-modification` (Lyon · Les Halles, C. Ferrand)

- En-tête : le code en pavé, le nom, Ouvert, Métropole, « Établissement principal », et le menu « ⋯ ».
- « Répertoire Sirene », en lecture seule :
  - SIRET, adresse, code postal et ville, code de commune, territoire, code d'activité, et « Vérifié le 07/01/2027 » ;
  - la bulle dit `refus.etablissements.adresse_du_repertoire`, puisque Lyon n'est pas en diffusion partielle.
- « Établissement » :
  - le nom ;
  - le code, modifiable tant qu'aucun document n'existe, avec l'aperçu des numéros `FAC-LYO-2027-…` et `TK-LYO-2027-…` ;
  - l'e-mail et le téléphone, l'un sous l'autre sur téléphone ;
  - le bouton « Enregistrer ».
- « Activités de l'établissement » : les six tuiles et « Enregistrer les activités ».
- « Votre vente » : l'état de « Je vends moi-même ici » en lecture, avec un lien vers « Équipe » (voir les questions).

### Rôle et autorisations : une fenêtre au milieu

Décision de l'éditeur du 09/12/2026, d'après la capture du tiroir d'avant : « reste toujours à droite et pas au milieu, ou peut-être prendre toute la page si c'est mieux ». Le tiroir à droite, accepté le 08/12/2026, est remplacé par une grande fenêtre.
- Sur un ordinateur : au milieu de l'écran, centrée en largeur et en hauteur, large de `min(960 px, écran − 64 px)`, haute de son contenu sans dépasser l'écran moins 32 px en haut et en bas, coins arrondis, ombre des autres fenêtres. Sur ces images à 1 280 × 800 : 960 px de large, marges de 160 px, 32 px en haut et en bas.
- Sur un téléphone (640 px et moins) : tout l'écran, sans marges ni coins arrondis (390 × 844).
- L'en-tête (nom, rôle, état, croix) et le pied (« Revenir au modèle », « Annuler », « Enregistrer ») restent fixes, seul le corps défile ; la page derrière ne défile jamais.
- Les images sont des écrans à la taille réelle (1 280 × 800 et 390 × 844, facteur 2), qui montrent le haut du corps ; le reste des autorisations s'atteint en le faisant défiler. Le contenu, les gestes et les messages ne changent pas.

- `B-autorisations-vendeur` :
  - D. Roux à Lyon ;
  - le rôle en deux tuiles (Vendeur, 17 précochées ; Observateur, 8) ;
  - le compteur « 17 sur 51 », « Comme le modèle Vendeur » et sa jauge ;
  - « Chercher une autorisation » ;
  - les groupes « Dans tout établissement » (13 sur 29), « Revente d'articles », « Vente » et « Réservées au propriétaire » ;
  - une ligne par domaine, avec son nom, son compte et ses puces à cocher ;
  - un point marque chaque case précochée par le modèle ;
  - les cases jamais données à un vendeur sont verrouillées, avec `refus.autorisations.jamais_au_vendeur` ;
  - le pied : « Revenir au modèle », « Annuler », « Enregistrer ».
- `B-autorisations-observateur` : A. Vidal, « 8 sur 51 », « Comme le modèle Observateur ». « Déposer mes notes de frais » est verrouillée, avec `refus.autorisations.notes_de_frais_de_l_observateur`.
- `B-autorisations-vendeur-occasion` :
  - Vincennes · Château, établissement « Objets d'occasion », vu par S. Haddad ;
  - T. Girard, « 18 sur 52 », « + 1 de plus que le modèle Vendeur » ;
  - le groupe « Objets d'occasion » et sa case « Livre de police : inscrire un rachat », cochée.
- Le dénominateur compte les autorisations qui existent dans l'établissement : 51 à Lyon, où « Livre de police » n'a pas d'objet, et 52 à Vincennes.
- La bulle du rôle rappelle que le rôle n'est qu'un modèle et comment un vendeur devient responsable (`refus.comptes.nommer_par_son_geste`).

### « Je vends moi-même ici » : `B-cocher-je-vends`

Une fenêtre au-dessus de l'équipe : ce que la case ouvre, en pastilles ; « Votre mot de passe » ; « Annuler » et « Cocher ».

### Refus

| Écran | Situation | Message |
|---|---|---|
| `C1-refus-caisse-ouverte` | Supposée : le propriétaire vend à Lyon et sa caisse personnelle est ouverte depuis 08:30 ; il décoche. | Proposé, absent du catalogue : « Votre caisse personnelle est encore ouverte dans cet établissement : fermez-la avant de décocher « Je vends moi-même ici ». » |
| `C2-refus-mot-de-passe` | Mauvais mot de passe dans la fenêtre. | `refus.mot_de_passe.incorrect` : « Le mot de passe est incorrect. » Le champ est bordé de rouge. |
| `C3-refus-activite-utilisee` | Supposée : Lyon a déjà des documents. « Revente d'articles » est verrouillée (« Utilisée par des documents »), le code aussi. | Proposé, absent du catalogue : « « Revente d'articles » ne se décoche plus : des documents de l'établissement en dépendent. » |
| `C4-refus-occasion-sans-revente` | Étape 2 : « Objets d'occasion » cochée sans « Revente d'articles ». | `refus.etablissements.etablissements_occasion_avec_articles` : « « Objets d'occasion » demande aussi « Revente d'articles ». » |
| `C5-refus-activites-administrateur` | L. Ferrand, administrateur de Fort-de-France seul, touche une activité. Ses tuiles sont en lecture, sans « Enregistrer les activités ». Son code est verrouillé. Il n'a ni « Établissement principal » ni « Votre vente ». | `refus.autorisation` avec `autorisation.acces_a_tous_les_etablissements` : « Votre compte n'a pas l'autorisation « Accès à tous les établissements de la société ». » |

Chaque refus s'affiche en alerte à l'endroit du geste : dans la carte du propriétaire, sous le champ, ou en tête des activités.

## Composants ajoutés au temps 2 (`module-1.css`, sections 22 à 30)

| Section | Classes | Sert à |
|---|---|---|
| 22 | `entete-page__marques`, `carte__pied`, `marque-verrou`, `valeur-verrouillee` (`--code`), `champ__saisie--erreur`, `champ__aide` | en-tête d'une fiche, pied d'une carte, valeur verrouillée et sa raison, champ en erreur |
| 23 | `alerte` (`__texte`, `--danger`, `--attention`, `--info`) | refus et avertissements, à l'endroit du geste |
| 24 | `tuile-activite--verrouillee`, `tuiles-activites--lecture` | activité gardée par ses documents ; activités en lecture seule |
| 25 | `avantages`, `avantage` (`__icone`), `recapitulatif` | ce qu'ouvre « Je vends moi-même ici » ; récapitulatif de la création |
| 26 | `voile` (`--centre`, `--grande`), `bouton-fermer`, `fenetre` (`__tete`, `__icone`, `__titres`, `__titre`, `__sous-titre`, `__surtitre`, `__corps`, `__pied`, `--grande`) | fenêtres au centre, dont la grande fenêtre « Rôle et autorisations » (tête et pied fixes, corps défilant ; tout l'écran sur téléphone). Le voile est hors de `<main>`, la page derrière est `inert`. |
| 27 | `tuiles-choix`, `tuile-choix` (`__icone`, `--vendeur`, `--observateur`, `__nom`, `__detail`, `__radio`) | rôle choisi en tuiles |
| 28 | `resume-autorisations` (`__nombre`, `__ligne`), `legende`, `point-modele`, `groupe-autorisations` (`__tete`, `__titre`, `--vente`, `__note`), `ligne-autorisations` (`--seule`, `__domaine`, `__icone`, `__textes`, `__nom`, `__compte`, `__puces`), `puce-autorisation` (`__case`, `--verrouillee`) | compteur, groupes, une ligne par domaine, puces à cocher |
| 29 | voile du mode sombre | voile plus dense en sombre |
| 30 | `@container main` (860 et 620 px, dont `champ--seul-sur-telephone`), `@container fenetre-grande` (620 px), `@container fenetre` (460 px), `@media (max-width:640px)` | largeurs : les fenêtres suivent leur propre largeur ; l'e-mail et le téléphone d'une fiche, l'un sous l'autre sur téléphone |

Sur 263 classes de `module-1.css`, une seule n'est employée par aucune page : `carte-membre__alerte--info`, partie acceptée. Les pages n'emploient aucune classe sans définition.

## Temps 3 : confirmation du retrait d'une activité

Deux écrans sur la fiche d'un établissement (même dessin que `A-modification`, administration de la société, vert). Le propriétaire a décoché une activité et cliqué « Enregistrer les activités » ; la fenêtre s'ouvre avant l'enregistrement, la page derrière est `inert`. Rien n'est enregistré tant que « Décocher et retirer ces autorisations » n'est pas cliqué.

| Écran | Établissement et compte | Autorisations nommées |
|---|---|---|
| `A-modification-decocher-revente` | Lyon · Les Halles (SAS Maison Ferrand), C. Ferrand. La tuile « Revente d'articles » est décochée, la fiche dit « 0 cochée ». | D. Roux, vendeur : « Produits : voir » (1). A. Vidal, observateur : « Avoirs fournisseur : voir », « Factures d'achat : voir », « Fournisseurs : voir », « Produits : voir » (4). |
| `A-modification-decocher-occasion` | Vincennes · Château (SAS Mobile Express), S. Haddad. La tuile « Objets d'occasion » est décochée, « Revente d'articles » reste cochée. | T. Girard, vendeur : « Livre de police : inscrire un rachat » (1). L. Fontaine, administrateur, « Accès à tous les établissements de la société » : la même autorisation (1). |

### D'où viennent les comptes et les autorisations

- Règle : l'action `etablissement.activites` (`maquette/demo/base/gestes/m01.js`) retire, dans la même transaction, les cases de la famille articles (décocher « Revente d'articles ») ou `livre_police.inscrire` (décocher « Objets d'occasion »). Elle les retire des affectations de l'établissement, et de celles de « tous les établissements » quand aucun autre établissement de la société ne coche l'activité. Le déclencheur `etablissements_activites_gardees_par_les_autorisations` refuserait l'enregistrement sans ce retrait.
- Comptes et cases : `maquette/demo/fictif/m01.js`, d'après les modèles du référentiel (`base/referentiels.js`, 17 cases de la famille articles, dont `livre_police.inscrire`). Les libellés sont ceux du référentiel.
- Lyon : D. Roux a le modèle Vendeur (seule `produit.view` est de la famille articles), A. Vidal le modèle Observateur (`fournisseur.view`, `produit.view`, `facture_achat.view`, `avoir_fournisseur.view`). M. Joseph, responsable, n'a aucune case de cette famille enregistrée (un responsable n'a pas de cases, `refus.autorisations.responsable_sans_case`) : il n'est pas nommé. Maison Ferrand n'a aucun administrateur de tous les établissements, et Fort-de-France et Marigot cochent aussi « Revente d'articles » : personne d'autre n'est concerné.
- Vincennes : T. Girard a `livre_police.inscrire` en plus du modèle Vendeur. L. Fontaine est administrateur de tous les établissements de Mobile Express : il a toutes les cases permises, dont `livre_police.inscrire`, et Vincennes est le seul établissement de la société qui coche « Objets d'occasion », donc sa case est retirée aussi. E. Caron (observateur, suspendu) n'en a pas.
- Rien ne nomme un autre établissement ni un nombre d'établissements : L. Fontaine est décrit par le texte du catalogue `autorisation.acces_a_tous_les_etablissements`.
- `m01.js` n'a rien à ajouter : ses données rendent les deux cas réels. L'établissement Vincennes de la fiche (adresse, code postal, téléphone) est celui de `m01.js` ; son code de commune (94080) est celui de l'INSEE, comme pour les autres écrans.

### Textes (tous proposés, absents de `messages-fr.json`)

- Titre : « Décocher « Revente d'articles » » ou « Décocher « Objets d'occasion » » ; sous-titre : le nom de l'établissement.
- Texte : « Décocher cette activité retire les autorisations qui en dépendent. Elles sont retirées en même temps que l'enregistrement ; les autres autorisations de ces comptes ne changent pas. »
- Titre de la liste : « Autorisations qui seront retirées ». Par compte : le nom, le rôle, « 1 autorisation » ou « 4 autorisations », puis une pastille « − » par autorisation.
- Note : « Cocher de nouveau l'activité ne les redonne pas : elles se cochent une à une, dans « Rôle et autorisations ». »
- Boutons : « Annuler » et « Décocher et retirer ces autorisations ».

### Composants ajoutés (`module-1.css`, section 31)

| Classes | Sert à |
|---|---|
| `fenetre--retrait`, `fenetre__icone--attention`, `fenetre__texte` | fenêtre de 620 px, icône d'avertissement, texte d'introduction |
| `retrait`, `retrait__titre`, `retrait__comptes`, `retrait__compte`, `retrait__tete`, `retrait__qui`, `retrait__nom`, `retrait__nombre`, `retrait__acces`, `retrait__autorisations`, `retrait__autorisation` | la liste, compte par compte, et les autorisations perdues en pastilles rouges à icône « − » |
| `etiquette-role--administrateur`, `avatar--administrateur` | le rôle administrateur (couleur du panneau) |
| `@container fenetre` (460 px) | sur téléphone, les deux boutons s'empilent, le bouton principal en premier |

### Contrôles

- Même méthode que pour les 72 premières images : les huit images n'ont aucune requête extérieure, Inter est chargée, la barre fait 64 px, aucune classe sans définition, aucun « magasin », aucun défilement de côté à 390 px.
- Contraste du texte (mesuré) : plus bas 5,21:1 en clair (Vincennes) et 5,48:1 en sombre, aussi par `data-theme` ; la page derrière la fenêtre est inerte et non comptée.
- La fenêtre ne dit pas à qui regarde combien d'établissements existent. Elle est vue par le propriétaire, qui les voit tous.

### Points à décider

- Le bouton de confirmation est le bouton principal vert, pas un bouton rouge : aucun bouton de danger n'existe dans les écrans acceptés.
- La fiche d'un établissement sans aucune activité cochée (Lyon après ce retrait) est montrée telle quelle derrière la fenêtre ; aucune règle ne l'interdit (le cabinet médical de `m01.js` n'en a aucune).
- Aucun message du catalogue ne dit ce texte : s'il est accepté, il s'ajoute au catalogue (`messages-fr.json`) avec le changement de la maquette.

## Contraste, vérifié par calcul

### Méthode

- Le calcul se fait dans Chromium, sur chaque texte visible de chaque image.
  - La couleur du texte est posée sur la pile de ses fonds : transparences, `color-mix`, et dégradés pris à leur arrêt le moins favorable.
  - Puis on calcule le rapport de luminance WCAG.
- Seuils :
  - 4,5:1 pour le texte ;
  - 3:1 pour un texte d'au moins 24 px, ou de 18,66 px en gras ;
  - 3:1 pour les bords qui délimitent un contrôle (cases, puces, boutons radio, interrupteur, champs, recherche, ronds des étapes, bouton « i »), mesurés contre leur fond.
- Le mode sombre se mesure deux fois : par `prefers-color-scheme` et par `data-theme="dark"`.
- Derrière un voile, la page est `inert`, assombrie et inaccessible : ses textes ne sont pas comptés, jusqu'à 110 par image (fenêtres).

### Résultats sur les 72 images

| Mesure, contenu des écrans | Clair | Sombre |
|---|---|---|
| Texte courant, plus bas | 4,84:1 (avertissement de Cayenne, « Fermé temporairement », « Mot de passe : encore son identifiant ») | 4,53:1 (« Utilisée par des documents » en C3, « Avec Revente d'articles » sur une tuile cochée en C4) ; même valeur par `data-theme` |
| Grand texte, plus bas | 16,81:1 | 16,28:1 |
| Bords des contrôles, plus bas | 3,58:1 (bouton radio d'une tuile Sirene non choisie) | 3,23:1 (rond d'une étape à venir) |

- Bulles et menus ouverts : toutes les bulles et tous les menus de chaque page ont été mesurés ouverts à la fois, dans chaque mode et à chaque largeur.
  - Le texte le plus bas est à 5,02:1 en clair (« Fermer l'établissement ») et à 9,35:1 en sombre.
  - Aucune bulle ni aucun menu ne sort de l'écran.
- Tout le contenu des dix-huit écrans passe AA dans les deux modes.
- Autres contrôles sur les 72 images :
  - la police Inter est chargée ;
  - aucun appel extérieur ;
  - la barre du haut fait 64 px ;
  - sur téléphone, la largeur du document est de 390 px, donc aucun défilement de côté ;
  - aucune classe sans définition ;
  - aucun « magasin ».
- La coque de la maquette, reprise telle quelle, garde ses défauts (voir les corrections).

## Choix faits

- Toutes les données viennent de `m01.js`, sauf ce que `m01.js` n'a pas :
  - les codes de commune, pris à l'INSEE ;
  - les établissements libres du répertoire Sirene. Cave Ferrand …00038 vient de `app-real3.js` ; Cayenne …00053 est inventé.
- L'identifiant d'A. Vidal (82876040) est fixé pour l'image : `m01.js` le tire de la graine du jeu de données, il change donc d'un navigateur à l'autre.
- La seconde tuile Sirene du temps 1 (Vénissieux) est remplacée par Cayenne, pour que les écrans de la création montrent les mêmes établissements.
- Le cas des objets d'occasion est celui de Vincennes et de T. Girard dans `m01.js`, au lieu d'un « Troc Ferrand » inventé. La fenêtre s'ouvre sur l'équipe de Vincennes, vue par S. Haddad.
- `A-modification` montre Lyon comme dans `m01.js`, sans document : le code se change et les activités sont libres.
  - C3 suppose au contraire des documents : le code et « Revente d'articles » sont verrouillés.
  - C1 suppose que le propriétaire vend à Lyon et que sa caisse est ouverte, ce que `m01.js` n'a pas.
- Le dénominateur des autorisations est le nombre de celles qui existent dans l'établissement, d'après le référentiel (`base/referentiels.js`, 52 clés) : 51 à Lyon, 52 à Vincennes. Il ne vient plus de la grille `AUT` (49).
- L'administrateur d'une sélection a un menu filtré et ne voit pas « Établissement principal », réservé au propriétaire et à l'administrateur de tous les établissements.
- Il voit son code verrouillé : le code ne se choisit et ne se change que par le propriétaire ou un administrateur qui a accès à tous les établissements.
- « Votre vente » sur la fiche est en lecture, avec un lien vers « Équipe » : les règles ne nomment que la création et l'équipe comme endroits où la cocher.
- « Rôle et autorisations » devient une grande fenêtre au milieu de l'écran (décision de l'éditeur du 09/12/2026 : elle remplace le tiroir à droite du 08/12/2026), puisque les cases demandent de la place. Les puces se lisent par domaine, sans tableau.

## Corrections à faire dans la maquette

1. Mode sombre : l'en-tête des tableaux et la pastille grise restent blancs.
2. Des classes sont utilisées sans définition : `bell`, `fi-desc`, `aut-diff`.
3. Sur téléphone, « Équipe de l'établissement » est un tableau qui défile de côté, alors que `ecrans.md` veut des cartes pour les listes de l'établissement.
4. Contraste de la coque, mesuré sur ces images (seuil 4,5:1) :
   - le « P » du logo et l'initiale de la société (« MA ») en blanc sur le vert de l'espace de la société : 3,77:1 ;
   - l'entrée active du menu de la société : 3,42:1 en mode clair ;
   - le chiffre de la cloche en blanc sur #F87171 : 2,77:1 en mode sombre.
5. La grille `AUT` (`app-auts.js`, 49 cases) n'a pas les trois autorisations du référentiel `charges.notes_de_frais`, `articles_fabriques.gerer` et `livre_police.inscrire`.
6. `m01.js` ne donne aucun code de commune à ses établissements, alors que le territoire se lit au code de commune. Ces images prennent ceux de l'INSEE : Lyon 3e 69383, Fort-de-France 97209, Marigot 97801, Gustavia 97701, Saint-Pierre 97502 (et Lyon 1er 69381, Cayenne 97302 pour les tuiles Sirene).
7. Le catalogue `messages-fr.json` n'a de message ni pour décocher « Je vends moi-même ici » caisse ouverte (C1), ni pour le déclencheur `etablissements_activite_gardee_par_ses_documents` (C3). Les deux textes de ces images sont des propositions.
8. Le répertoire Sirene simulé doit connaître les établissements libres que montre la création, Cave Ferrand …00038 et Cayenne …00053, ou les images changent.

## Balayage des données du 14/12/2026

- Données fixes · code d’activité 47.19B (NAF rév. 2) → 47.78H (NAF 2025) (1 page).
- Données fixes · code d’activité 47.25Z → 47.25Y (8 pages).
- Données fixes · code d’activité 47.25Z (NAF rév. 2) → 47.25Y (NAF 2025) (3 pages).
- Données fixes · code d’activité 47.29Z → 47.27H (4 pages).
- Données fixes · code d’activité 47.29Z (NAF rév. 2) → 47.27H (NAF 2025) (6 pages).
- Données fixes · code d’activité 47.79Z (NAF rév. 2) → 47.40Y (NAF 2025) (1 page).
- Données fixes · code d’activité 55.10Z (NAF rév. 2) → 55.10Y (NAF 2025) (1 page).
- Données fixes · code d’activité 55.20Z (NAF rév. 2) → 55.20Y (NAF 2025) (1 page).
- Images · 13 pages recapturées sur 13 modifiées (52 images, mêmes variantes qu’avant : clair et sombre à 1 280 et à 390 px, clair seul pour les pages « tel qu’il est », WebP sans perte, mêmes noms) : A-creation, A-creation-bulle, A-creation-etape-1, A-creation-etape-3, A-creation-etape-4, A-creation-guyane, A-etablissements, A-modification, A-modification-decocher-occasion, A-modification-decocher-revente, C3-refus-activite-utilisee, C4-refus-occasion-sans-revente, C5-refus-activites-administrateur.

---
paths:
  - "app/Filament/**"
  - "resources/views/**"
  - "resources/css/**"
  - "public/css/**"
  - "tests/Browser/**"
---
# Écrans

Décisions de l'éditeur : elles s'appliquent à tout le code ; une nouvelle décision de ce thème s'ajoute ici, courte et claire, sans la discussion qui l'a amenée.

## Façon de travailler

- Images des écrans : pas de maquette. Claude propose une image de chaque écran, conçu de la façon la plus performante pour ses besoins ; l'éditeur décide si elle est bonne ; l'écran ne se code qu'une fois son image acceptée, et comme elle.
  - Exception : les 229 écrans de la maquette du nouveau PILIQI, la maquette unique (`ECRANS.md` ; dernière version publiée, branche `claude/sauvegarde-maquette-cahier`, galeries et pages des comptes de `maquette-et-cahier/modeles/`), sont acceptés. Un tel écran se code comme elle, rôle par rôle, sans nouvelle image ; un écran qui n'y figure pas suit la règle ci-dessus.
  - Écrans nouveaux (décision du 08/12/2026) : tout écran qui n'est pas déjà dans la maquette se dessine très moderne, au moins aussi soigné que les écrans de la maquette unique (tableaux de bord, « Bonjour »), jamais à la façon des premières images du module 1 (formulaires et tableaux chargés de texte). Cartes, icônes, chiffres et états mis en avant, peu de texte (les explications dans les bulles « i »), choix en tuiles, étapes, gestes d'une ligne groupés dans un menu. Les images des quatre premiers écrans nouveaux du module 1 (établissements, création étapes 1 et 2, équipe de l'établissement) sont acceptées (08/12/2026) : elles sont le modèle de tout écran nouveau. Toutes les images du module 1 sont acceptées (08/12/2026), refus et fenêtres de confirmation compris. Les écrans de la maquette unique gardent leur style, sauf « Établissements », « Équipe de l'établissement », la fiche d'un établissement et « Rôle et autorisations », redessinés au module 1 ; ils se codent comme ces images. Tous gardent la même barre du haut et le même menu.
  - Ce qui n'est que de la démonstration dans la maquette ne se reproduit pas dans PILIQI : bandeau « Démonstration », sélecteur « Qui regarde », « Parcours guidé », « Réinitialiser », encadré « Écran proposé » (la démonstration publique garde les quatre premiers, `demonstration.md`).
  - Le code des écrans ne commence que quand l'éditeur le dit, et suit le plan noté lot par lot : chaque lot code ses écrans tels qu'ils sont dans la maquette à ce moment ; un écran dont la refonte n'est pas finie se code quand elle l'est.

## Décisions de l'éditeur

- Écrans : une erreur métier s'affiche partout en alerte claire, en français, qui dit pourquoi le geste est refusé, jamais en erreur technique.
  - Le champ en cours de frappe n'est jamais réécrit ; les champs voisins se calculent en direct.
  - Un geste d'écran qui ne change que l'affichage de données déjà présentes dans la page (choisir un mois, déplier, replier, ouvrir « Voir les chiffres ») n'appelle jamais le serveur ni la base : la page contient déjà ce qu'il montre. Un test en navigateur compte les requêtes réseau pendant ce geste (zéro attendu) ; tout geste qui appelle le serveur change des données retenues, et le compte rendu du lot le dit (protocole de rigueur, point 8, même priorité).
  - Un geste qui change une préférence retenue en base sans changer ce que la page contient (le type d'un graphique, « Monter », « Descendre », la croix, « Classer par », le menu « Afficher : » de la carte « Écart des prix d'achat ») change l'écran aussitôt, sans attendre le serveur, qui le retient ensuite en arrière-plan sans redessiner ni recalculer la page ; si cet enregistrement échoue, l'écran revient à ce qui était enregistré avec une alerte claire.
  - Seuls les gestes qui changent ce que la page contient (période, établissement, comparaison, graphique ajouté) attendent le serveur.
  - Afficher un écran ou proposer un geste n'écrit jamais : les gardes lisent la base sans pouvoir y écrire, et une écriture y est une erreur technique.
  - Après chaque enregistrement, l'écran revient à la liste de la ressource.
  - Une liste charge les lignes de sa période, le mois en cours au départ : filtrer, trier, chercher, les compteurs qui filtrent et changer de page dans ces lignes n'appellent jamais le serveur ; une autre période, ou une recherche dans toutes les périodes, ouvre une nouvelle page, comme un lien, sans rien enregistrer.
  - Les quantités de produits s'affichent et se saisissent entières (« 2 », jamais « 2.000 ») ; une durée se saisit en heures et minutes (« 7 h 30 »), jamais en décimales.
  - Tout numéro de document affiché ouvre sa fiche d'un clic pour qui peut le voir ; les autres en lisent le numéro, sans lien.
  - Sur un téléphone, les listes de l'établissement s'affichent en cartes (une carte par ligne, le libellé à gauche, la valeur à droite, le tri en pastilles) ; les autres tableaux défilent de côté dans leur cadre. L'application de PILIQI est le site ouvert sur un téléphone, sans application à installer : une photo se prend par le champ de fichier du navigateur.
  - Une liste d'une fiche s'affiche en un seul tableau, au modèle D : les titres une fois en haut, une ligne par élément dans l'ordre fixe, « – » en gris pour une valeur nulle et toute la ligne en gris quand ses valeurs le sont toutes, le total en dernière ligne, en gras, puis les lignes d'information, en gris ; sur un téléphone, le tableau défile de côté dans son cadre. Une liste déjà en tableau, un export et les PDF des documents légaux ne changent pas.
  - Une fenêtre de sélection en plein écran (« Ajouter des produits », « Chercher un client ») tient dans la hauteur de l'écran : son haut (titre, tri, recherche, filtres) et son bas (produits choisis, total, bouton d'ajout, pagination) restent visibles, seul le tableau défile, ses titres collés en haut.
  - Une fenêtre qui porte un formulaire de gestes (« Rôle et autorisations ») s'ouvre au milieu de l'écran, jamais en tiroir sur un bord : sur un ordinateur, centrée en largeur et en hauteur, large de 960 px au plus (l'écran moins 2 × 32 px), haute de son contenu sans dépasser l'écran moins 2 × 32 px, coins arrondis ; sur un téléphone (640 px et moins), tout l'écran, sans marges ni coins ; son en-tête et son pied restent fixes, seul son corps défile, et la page derrière ne défile jamais (décision du 09/12/2026).
  - Toute fenêtre de tous les écrans se mène au clavier par une seule fonction : à l'ouverture, le focus va au premier champ, sinon au premier bouton ; Tab et Maj+Tab tournent dans la fenêtre sans en sortir, un groupe de ronds ne comptant qu'une fois ; Échap la ferme comme son bouton « Annuler » ou « Fermer », sauf pendant l'envoi d'un geste ; à la fermeture, le focus revient au bouton qui l'a ouverte, ou au titre de la page quand ce bouton n'existe plus. Ouvrir et fermer une fenêtre n'appellent jamais le serveur.
  - Un écran relit la fiche qu'il montre, par son uuid et dans la portée de la session, avant d'ouvrir une fenêtre sur elle, et le serveur la relit avant toute écriture (point 2 du protocole) : une fiche qui n'y est plus donne « Page introuvable. » ou le refus du catalogue du geste, jamais l'erreur technique.
  - Un choix entre options (ronds ou cases) s'écrit en lignes : le rond ou la case (20 px) puis son libellé sur la même ligne, dans une ligne à bordure fine et coins arrondis, l'option choisie en couleur d'accent, le focus clavier visible, en clair et en sombre ; le style général des champs ne s'applique jamais aux ronds ni aux cases (décision du 09/12/2026).
  - Une notification de la cloche arrivée pendant qu'une page est ouverte s'y montre toute seule en carte (modèle A, gardé dans le nouveau PILIQI le 07/12/2026 ; la confirmation brève d'un geste garde sa carte courte), dans les trois espaces, pour tout compte qui a la cloche et seulement ce que sa cloche lui montre :
    - la carte glisse depuis le bord droit, en haut à droite, sous la barre du haut, la cloche bouge un instant, et elle porte l'icône, le titre, le texte et les boutons de la notification, une croix et la barre du temps qui reste ;
    - elle reste 8 secondes, ou tant que la souris ou le clavier est dessus, trois au plus à la fois, une seule à l'ouverture d'une session ;
    - une notification lue ou déjà montrée à ce compte ne revient jamais en carte ;
    - la page regarde au rythme de la cloche (30 secondes, réglable), sans service extérieur ;
    - la carte n'écrit rien sur la notification, que la cloche garde telle quelle, et seul son bouton la marque comme lue ; dans la cloche, ouvrir une notification la marque lue ;
    - elle est annoncée aux lecteurs d'écran, et avec « réduire les animations » rien ne glisse.
  - Aucune page ne charge rien d'un autre site (la police Inter est servie par PILIQI).
  - Aucun formulaire ne part vers un autre site, et aucune page n'élargit `form-action` dans sa politique de contenu ; les seuls sites permis sont ceux des services extérieurs que l'éditeur a acceptés (`outillage.md`), inscrits ici un par un à leur acceptation : aucun aujourd'hui.
  - Aucun écran n'utilise une classe de style absente de la feuille de Filament ou de nos feuilles de public/css/app (un test le contrôle) : un écran se dessine comme son modèle choisi. Les feuilles de style sont écrites à la main et enregistrées comme ressources de Filament, sans outil Node.
  - Le gris des écrans est le gris « Gray » de la maquette, avec le même contrôle du contraste AA.
  - Chaque écran, chaque fenêtre, chaque menu déroulant ouvert, chaque carte et chaque pastille se lit aussi bien en mode clair qu'en mode sombre : aucun texte de la couleur de son fond, contraste AA (4,5:1 pour le texte, 3:1 pour les grands textes et les bordures utiles), et un test en navigateur le contrôle sur chaque page de chaque panneau, dans les deux modes.
  - Tout se fait au clavier ; les montants s'alignent à droite, en chiffres de largeur fixe ; chaque état a une couleur et un mot ; tout geste irréversible se confirme ; les écrans visent le niveau AA du WCAG 2.1. Le niveau AA (contraste, clavier, étiquettes) se contrôle dans les tests en navigateur, sans autre outil Node que Playwright.
  - Une longue explication sous un champ devient une bulle « i », qui s'ouvre au toucher, au clic et au clavier, sans appel au serveur.
  - Ctrl K ouvre une palette des écrans permis au compte, sans appel au serveur ; elle ne cherche pas de fiches.
  - Le menu et la palette d'un établissement ne montrent les écrans d'une activité (« Revente d'articles », « Objets d'occasion », « Restauration », « Hébergement », « Chantiers », « Location ») que s'il l'a cochée (voir « Société et établissements »).
  - Un écran de l'espace courant que le compte n'a pas ouvre une page en français : « Cette page n'est pas ouverte à votre compte. » Une fiche ou un panneau d'un autre établissement ou d'une autre société, ou qui n'existe pas, reste « Page introuvable », la même page dans les deux cas. Aucune page ne s'intitule « Accès refusé ». Un geste refusé dit quelle autorisation manque.
  - La version des règles fiscales s'affiche en bas du menu, dans l'espace du cabinet comme dans celui de la société, avec un lien vers « Veille et mises à jour ».
  - Le menu de l'espace de la société ne montre à un administrateur que les entrées que ses autorisations lui ouvrent (« Fournisseurs » s'il a « Gérer les fournisseurs de la société »), jamais celles des gestes réservés au propriétaire (journal d'audit, administrateurs, expert-comptable de la société).

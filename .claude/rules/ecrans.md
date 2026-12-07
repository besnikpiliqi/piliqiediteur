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
  - Exception : les écrans de la maquette du nouveau PILIQI (dernière version publiée, branche `claude/sauvegarde-maquette-cahier`, galeries et pages des comptes de `maquette-et-cahier/modeles/`) sont acceptés. Un écran qui y figure se code comme elle, rôle par rôle, sans nouvelle image ; un écran qui n'y figure pas suit la règle ci-dessus.
  - Ce qui n'est que de la démonstration dans la maquette ne se reproduit pas : bandeau « Démonstration », sélecteur « Qui regarde », « Parcours guidé », « Réinitialiser », encadré « Écran proposé ».

## Décisions de l'éditeur

- Écrans : une erreur métier s'affiche partout en alerte claire, en français, qui dit pourquoi le geste est refusé, jamais en erreur technique.
  - Le champ en cours de frappe n'est jamais réécrit ; les champs voisins se calculent en direct.
  - Un geste d'écran qui ne change que l'affichage de données déjà présentes dans la page (choisir un mois, déplier, replier, ouvrir « Voir les chiffres ») n'appelle jamais le serveur ni la base : la page contient déjà ce qu'il montre.
  - Un geste qui change une préférence retenue en base sans changer ce que la page contient (le type d'un graphique, « Monter », « Descendre », la croix, « Classer par », le menu « Afficher : » de la carte « Écart des prix d'achat ») change l'écran aussitôt, sans attendre le serveur, qui le retient ensuite en arrière-plan sans redessiner ni recalculer la page ; si cet enregistrement échoue, l'écran revient à ce qui était enregistré avec une alerte claire.
  - Seuls les gestes qui changent ce que la page contient (période, magasin, comparaison, graphique ajouté) attendent le serveur.
  - Après chaque enregistrement, l'écran revient à la liste de la ressource.
  - Les quantités s'affichent et se saisissent entières (« 2 », jamais « 2.000 »).
  - Tout numéro de document affiché ouvre sa fiche d'un clic pour qui peut le voir ; les autres en lisent le numéro, sans lien.
  - Une liste d'une fiche s'affiche en un seul tableau, au modèle D : les titres une fois en haut, une ligne par élément dans l'ordre fixe, « – » en gris pour une valeur nulle et toute la ligne en gris quand ses valeurs le sont toutes, le total en dernière ligne, en gras, puis les lignes d'information, en gris ; sur un téléphone, le tableau défile de côté dans son cadre. Une liste déjà en tableau, un export et les PDF des documents légaux ne changent pas.
  - Une fenêtre de sélection en plein écran (« Ajouter des produits », « Chercher un client ») tient dans la hauteur de l'écran : son haut (titre, tri, recherche, filtres) et son bas (produits choisis, total, bouton d'ajout, pagination) restent visibles, seul le tableau défile, ses titres collés en haut.
  - Une notification de la cloche arrivée pendant qu'une page est ouverte s'y montre toute seule en carte (modèle A), dans les trois espaces, pour tout compte qui a la cloche et seulement ce que sa cloche lui montre :
    - la carte glisse depuis le bord droit, en haut à droite, sous la barre du haut, la cloche bouge un instant, et elle porte l'icône, le titre, le texte et les boutons de la notification, une croix et la barre du temps qui reste ;
    - elle reste 8 secondes, ou tant que la souris ou le clavier est dessus, trois au plus à la fois, une seule à l'ouverture d'une session ;
    - une notification lue ou déjà montrée à ce compte ne revient jamais en carte ;
    - la page regarde au rythme de la cloche (30 secondes, réglable), sans service extérieur ;
    - la carte n'écrit rien sur la notification, que la cloche garde telle quelle, et seul son bouton la marque comme lue, comme dans la cloche ;
    - elle est annoncée aux lecteurs d'écran, et avec « réduire les animations » rien ne glisse.
  - Aucune page ne charge rien d'un autre site.
  - Dans la copie de démonstration, le bandeau « Vous êtes : » est en haut de chaque page des espaces de la copie, lisible en clair et en sombre, comme tout écran.
  - Le formulaire qui envoie le billet d'entrée au site de démonstration est le seul du logiciel qui parte vers un autre site, et sa page est la seule dont la politique de contenu élargit `form-action`.
  - Aucun écran n'utilise une classe de style absente de la feuille de Filament ou de nos feuilles de public/css/app (un test le contrôle) : un écran se dessine comme son modèle choisi.
  - Chaque écran, chaque fenêtre, chaque menu déroulant ouvert, chaque carte et chaque pastille se lit aussi bien en mode clair qu'en mode sombre : aucun texte de la couleur de son fond, contraste AA (4,5:1 pour le texte, 3:1 pour les grands textes et les bordures utiles), et un test en navigateur le contrôle sur chaque page de chaque panneau, dans les deux modes.
  - Le menu de l'espace de la société ne montre à un administrateur que les entrées que ses autorisations lui ouvrent (« Fournisseurs » s'il a « Gérer les fournisseurs de la société »), jamais celles des gestes réservés au propriétaire (journal d'audit, administrateurs, expert-comptable de la société).

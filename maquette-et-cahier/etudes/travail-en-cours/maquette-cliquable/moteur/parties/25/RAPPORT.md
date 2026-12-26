# Partie 25 · Administration de l’éditeur · rapport

Début 02:51:55 UTC, fin 03:07:20 UTC (20/12/2026) : environ 16 minutes.
Fichiers : `decisions.json` (écrit par `outils/generer.py`, relançable), `outils/` (aides de lecture, `atteign.py`, `parcours.js`), `sortie/`.

## Chiffres

- 213 pages, 4 182 éléments cliquables : 1 719 décidés mécaniquement (41 %), 2 300 par 169 règles par clé (dont beaucoup avec `*` pour les comptes et `pages` pour distinguer les écrans), 163 par élément (cartes qui n’ont pas le même sens à chaque ligne : « Ouvrir » des tableaux de bord, des listes, de l’accueil du cabinet).
- Marques : liens 2 074, dont « Autre exemple » 101 ; hors 1 476 ; à dessiner 30 boutons pour 13 écrans ; affichage 497 ; sans effet 4. « Au plus proche » : 142.
- Atteignables depuis « Commencer » (`N25.1-connexion-formulaire`, la connexion de l’opérateur) : **63 / 213**. Depuis l’index : 214 / 214. Le reste n’a aucun bouton qui y mène dans le dessin : la plupart des états « refus » du serveur (16 pour la seule partie N25.8), les états de filtre et de recherche (journal, statistiques, sociétés), les lignes de listes sans bouton (récupérations, ouvertures), les 27 e-mails et courriers, tout le côté société et cabinet (S. Haddad, Morel, Ferrand, Fontaine, Claire D.), qui s’ouvre par le menu de ces comptes et non depuis la connexion de l’opérateur, le compte de l’Opérateur B (autre connexion).
- `verifier.py 25` : **RÉSULTAT : OK**, 0 « à décider ».
- Contrôle visuel : `controle_pixels` sur `N25.1-connexion-formulaire` et `E25.1-journal-d-audit-intervention-de-l-editeur` (page à fenêtre) : 8 captures comparées, 1 différente (21 px sur 2,9 millions, écart max 2 : marque). Parcours Playwright cliqué : Commencer → Se connecter → Ouvrir la société (Atelier Nord) → Envoyer un courrier → Annuler → liste des procédures → Ouvrir (Clore une inscription), puis retour ×4 au tableau de bord : tout juste.

## Décisions principales

- Opérateur A : toutes les entrées de menu vers la page de la partie du même compte (Sociétés, À traiter = liste des procédures, Récupérations, Ouvertures, Abonnements, Attestations, Violations, Journal, Opérateurs, Journaux, Statistiques). Opérateur B : Tableau de bord et À traiter vers ses pages ; les sept autres entrées sont « hors » vers la page dessinée pour l’Opérateur A (`25:…`, grisées : la règle 7 interdit le lien vers la page d’un autre compte ; l’écran existe, il n’est donc pas « à dessiner »).
- Boutons de contenu : vers la page du résultat ; « Préparer » mène à l’état suivant dessiné pour la même société quand il existe (révocation de Delta → modèle « en attente » ; levée pour Atelier Morel → « levée » ; suspension → « prête à suspendre » ; « Prendre la demande » → formulaire puis ouverture ouverte), sinon à « Geste à deux : vu par l’opérateur qui l’a préparé » ; « Annuler » à la liste ou à la fiche d’où l’on vient, « Faire » (un opérateur) à la fiche de la société ; la liste des 20 procédures mène une à une à son formulaire ; les lignes de listes vers la fiche dessinée (autres données = « Autre exemple »).
- Côté société : cartes « À faire » reprises des décisions des parties 23, 24 et 26 (cibles hors) ; accueil du cabinet (R25.2) décidé carte par carte à partir de la partie 24 (mêmes cartes, `generer.py`) avec les pages 17 et 24 trouvées pour « Mes signatures » et les invitations ; opposition, accès de l’éditeur, Aide et contact : pages de la partie.
- CSV (journal du cabinet) : « affichage » (un fichier, aucun écran), comme en partie 09. PDF d’une facture de PILIQI : hors, partie 24.
- Le « Déconnexion » du menu (139 pages) est « hors » (`25:N25.1-connexion-formulaire`) : la page de connexion n’a pas de compte, la règle 7 refuserait un lien ; celui du contenu (ligne mobile) est un lien vers la connexion.

## Écrans à dessiner (13 écrans, 30 boutons)

« manque pour le code » (aucune règle ni écran ne dit ce que fait le geste) :
- Confirmation « vérifié après appel » d’une alerte (5 boutons : cartes « Comptes bancaires à vérifier », E25.2, E25.7, E25.8) : aucune règle trouvée (`grep` de `.claude/rules/`).
- Changement de SIRET d’un établissement de la Maison Ferrand (3 boutons, E25.7-etablissements) : seuls les effets sur l’adresse de facture électronique sont écrits, pas le geste.

« manque pour la maquette seulement » (le code le sait par une règle ou un écran voisin) :
- Annulation de la nomination d’un administrateur ; Nomination gardée (4 + 4) : décrites dans `comptes-et-equipe.md`, mêmes écrans à dessiner qu’aux parties 23, 24 et 26.
- Établissement indiqué comme principal (2) : règle de `societe-et-etablissements.md` (« peut seulement être indiqué »).
- PDF de l’attestation individuelle de l’éditeur (3) ; PDF du modèle d’attestation (1) : contenu décrit sur la page de l’attestation.
- Pièce du demandeur ouverte dans la page (3, N25.9-recuperation-recue) : « ouvertes dans la page, jamais téléchargées », dit par la page.
- Ajouter une adresse IP autorisée : formulaire du geste à deux (1) : la page dit que c’est un geste à deux, formulaire comme les autres.
- Côté cabinet (Claire D.) : Assistance de PILIQI du cabinet, accès fermé, Administration de la société du cabinet, Opposition « opposée » (4 boutons) : dessinés pour S. Haddad, le lien cabinet ↔ société étant refusé.

## Contradictions et défauts vus dans les pages

- Compteurs du menu : le tableau de bord de l’Opérateur A montre « À traiter 7 », « Récupérations 1 », « Ouvertures 1 » ; les autres pages « À traiter 3 », « Récupérations 3 », « Ouvertures 2 » ; le bloc « À traiter » du tableau de bord totalise 10.
- Mobile Express : la liste des sociétés dit 6 établissements, validée le 06/12/2026 ; sa fiche dit 4 établissements, validée le 08/01/2027 ; l’accueil du cabinet en compte 3 ouverts.
- Quatre pages (`N25.12-journal-liste`, `N25.12-journal-chaine-rompue`, `N25.13-journaux-liste`, `N25.14-operateurs-liste`) ont leur note de pied de tableau écrite un caractère par ligne de tableau (`<tfoot>` de 69 à 104 lignes d’une lettre) : à corriger dans le dessin.
- « SAS Cabinet Exemple » (factures) et « Cabinet Exemple » (sociétés) pour la même société.

## Ce qui a gêné dans le moteur et la politique

- Un opérateur est du « même côté » qu’une société (famille « société ») : un lien opérateur → société serait permis comme « Autre exemple » alors qu’il n’a pas de sens ; évité à la main.
- La règle 7 interdit « Déconnexion » du menu vers une page de connexion (compte vide) : « hors » vers une page de la même partie, grisée.
- Les entrées de menu d’un compte qui n’a que quelques pages (Opérateur B) ne peuvent mener qu’à « hors » vers la partie même (70 boutons grisés alors que l’écran est dessiné pour A).
- `a-decider.md` ne dit pas à quelle carte appartient un « Ouvrir » ou un « Voir » : il a fallu lire le texte de chaque page pour numéroter les occurrences.

## W16 (20/12/2026)

Liens des pages nouvelles et des pages à part posés par `outils/w16.py` (entrées marquées `"lot": "W16"`) ; détail dans `../../../RAPPORT-W16.md`.

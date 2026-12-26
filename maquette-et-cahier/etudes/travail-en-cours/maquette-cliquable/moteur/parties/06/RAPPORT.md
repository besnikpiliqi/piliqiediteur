# Partie 06 · rapport (caisse, tickets, clôtures)

Début 03:05 UTC, fin 03:19 UTC : **14 minutes** (20/12/2026).

## Éléments
5 132 éléments cliquables (126 pages, 12 retirées écartées) : 3 521 mécaniques (69 %) ; 1 611 « à décider » en 127 gestes, réglés ainsi : **1 548 par règle** (157 règles, certaines limitées par `pages`), **63 par élément** (les « Voir TK/AV/Z-… » et les clés dont le résultat change d’une ligne à l’autre). `decisions.json` est produit par `outils/generer.py` (relançable) ; `outils/parcours.js` est le parcours cliqué.

## Marques (5 132 éléments)
liens 985 · « Autre exemple » 184 (251 « au plus proche » en tout, dont « Fermer »/« Annuler » non marqués) · hors 3 054 (en-tête, menu des autres parties, chaque geste de menu hors partie) · à dessiner 49 boutons / 18 écrans · affichage 799 · sans effet 61.

## Accessibilité par les liens
Depuis « Commencer » (`E6.1-caisse-retrouver-un-ticket`, la caisse vide) : **36 / 126** pages ; depuis l’index : 127 / 127. Le reste, ce sont des états (refus, lecture seule, société non validée, page de lecture seule…) qu’aucun geste n’amène : ils ne s’ouvrent que par l’index. Le point le plus riche du graphe n’en atteint que 40.

## Écrans à dessiner (18)
**Manque pour la maquette seulement** (le code le sait par une règle ou un écran voisin) :
- PDF de la clôture du mois ou de l’exercice (CLM/CLE) · 3 boutons (N6.5)
- PDF du ticket Z d’une journée · 5 (E6.7, F6.9, F6.16)
- PDF du reçu de paiement (série RP) · 1 (E6.5-fiche-paiement-recu)
- Fichier de l’archive signée d’un exercice clos · 2 (N6.6)
- PDF de l’attestation de l’éditeur · 3 (N6.7)
- PDF du volet 2 signé · 1 (N6.7-attestation-signee)
- Fichier CSV du journal de la caisse sécurisée · 3 (E6.8)
- Sept entrées de menu de S. Haddad (propriétaire) sur `F6.10` : « Avoirs », « Paiements », « Les caisses », « Clôtures de caisse », « Caisse sécurisée », « Prix de vente », « Relances » de l’établissement de Montreuil vu par le propriétaire : la règle 7 interdit la page de H. Perrin, aucune page de S. Haddad n’existe.

**Manque pour le code** (aucune règle ni écran ne dit ce que le geste affiche) :
- Résultat de « Vérifier la signature » d’une clôture du mois ou de l’exercice · 3 (N6.5-fiche-d-un-mois, -fiche-d-un-exercice, -fin-anticipee)
- Détail d’une ligne du registre signé, bouton « Afficher » · 15 (E6.8) : aucun écran, aucune règle ne dit ce qu’il montre
- Liste des modèles de factures répétées, bouton « Modèles répétés » · 5 (E6.2, F6.12) : les règles disent ce que fait un modèle, pas l’écran ; les pages N6.13 sont retirées de la galerie
- Page d’aide `SP14-aide` (« En savoir plus », E6.11-paiement-titres-restaurant-et-bulle) : page retirée, posée « à dessiner » par le moteur (règle 1) sans que j’aie à décider

## Choix à relire
- **« Vérifier l’intégrité »** (E6.8) mène à `E6.8-registre-chaine-rompue`, seul résultat dessiné (marqué « Autre exemple ») ; la chaîne intacte (« message actuel ») n’est dessinée nulle part.
- **« Vérifier l’archive »** reste sur `N6.6-archives-de-la-caisse` (la puce « Intègre » y est déjà), ou sur `N6.6-archives-echec` depuis cette page.
- **Après « Transformer en facture » / « Encaisser l’acompte » / « Créer »** : aucune fiche de la facture née du geste n’est dessinée ; liens « Autre exemple » vers `E6.3-fiche-facture-acomptes-deduits` (FAC-MTR-2027-000394).
- **Réimprimer** mène à `N6.12-ticket-80-mm-duplicata-saint-martin` (même personne, Marigot), seul « Duplicata » dessiné.
- **Fichiers téléchargés** : PDF d’un ticket, d’une facture ou d’un avoir → `12:F12.9-facture-pdf` (comme la partie 24) ; les autres fichiers sont « à dessiner » (la partie 04 a mis « affichage » pour ses fichiers, la partie 05 « à dessiner » : j’ai suivi 05).
- **Marigot** (H. Perrin, même personne et même rôle que Montreuil) est le même compte pour le moteur : ses entrées de menu mènent aux écrans de Montreuil.
- Entrées de menu de S. Haddad sur `F6.10` : « La société » → `11:E11.5-accueil-de-la-societe`, « Équipe de l’établissement » → `1:B-autorisations-vendeur-occasion` (hors) ; `Les caisses` des pages de la société → `E6.13-caisses-de-la-societe-derniere-cloture`.

## Contradictions vues
- Les pages N6.4 portent un menu « Réglages de la caisse » absent de toutes les autres pages, avec la même route `prel` que « Relances » : le moteur propose N6.4 à « Relances » ; j’ai relié « Relances » à la partie 07. Les trois pages N6.4 ne s’ouvrent donc que par l’index (aucun menu n’y mène).
- Les pages de la caisse autres que E6.1-retrouver-un-ticket (et N6.2, N6.11…) gardent « Retour d’un ticket » là où E6.1-retrouver-un-ticket affiche « Retrouver un ticket » ; j’ai relié les deux à N6.2.
- E6.2-factures-nature-et-recherche : l’en-tête dit « Ventes 6 · 2 factures · 4 tickets » et les onglets « Tout 1 · Factures 0 · Tickets 1 » : c’est la recherche par numéro, mais les deux ne s’expliquent pas sur la page.
- « Voir le paiement du 03/12/2027 » mène à la fiche du 27/11/2027 (seule fiche d’un paiement dessinée sans fenêtre) : montants et dates différents, d’où « Autre exemple ».

## Vérifications
- `python3 -I verifier.py 06` : **RÉSULTAT : OK**, 0 « à décider », 127/127 atteignables depuis l’index.
- Pixels (`E6.1-caisse-retrouver-un-ticket`, `N6.2-retrouver-un-ticket`, 390/1280, clair/sombre) : 8 comparaisons, 2 différentes de 35 et 21 pixels (écart max 3 niveaux, en-tête à droite à 1280 clair) ; 5 captures gardées dans `controle/`.
- Parcours Playwright (sous verrou), 9 clics : Commencer → caisse ; « Retrouver un ticket » → N6.2 ; « Fermer » → caisse ; menu « Avoirs » → liste ; « Voir AV-MTR-2027-000033 » → fiche ; « Rembourser » → N6.9 ; « Annuler » → fiche ; menu « Clôtures de caisse » → liste ; « Voir Z-MTR-2027-000258 » → fiche. Tout est conforme.

## Ce qui m’a gêné dans le moteur
- Aucun moyen de dire « même écran dessiné pour un autre compte, dans la même partie » pour une entrée de menu (règle 7) : `hors` n’est pas fait pour ça, j’ai pris « à dessiner » (7 entrées de S. Haddad).
- La clé de geste efface les chiffres : « Voir TK-… », « Voir le paiement du … », « Z-MTR-… » mélangent des objets différents ; il a fallu décider par libellé (le générateur le fait).
- « En savoir plus » sur une page retirée devient « à dessiner » sans passer par `decisions.json` (règle 1), alors qu’une page d’aide existe peut-être ailleurs.

## Lot W15 (20/12/2026)

### Pages ajoutées
N6.5-fiche-d-un-mois-signature-intacte, N6.5-fiche-d-un-mois-rupture-trouvee (résultats de « Vérifier la signature »).

### Décisions ajoutées (7 éléments)
Les deux pages reprennent les décisions de N6.5-fiche-d-un-mois (alignées par zone et libellé) ; leur « Vérifier la signature » mène à la page « signature intacte » .

### Éléments reliés à une nouvelle page (page, bouton : avant → après)
- N6.5-fiche-d-un-mois, « Vérifier la signature » : à dessiner (résultat de la vérification) → N6.5-fiche-d-un-mois-signature-intacte.
- N6.5-fiche-d-un-exercice et N6.5-fin-anticipee, « Vérifier la signature » : à dessiner → N6.5-fiche-d-un-mois-signature-intacte (« autre exemple »).
- « rupture trouvée » n'a aucun bouton qui y mène : c'est l'autre issue possible de la même vérification, atteinte seulement par l'URL de l'index.

### À dessiner restant
49/18 → 48/17 (trois boutons résolus ; « PDF de la clôture… » passe de 3 à 5 car les nouvelles pages héritent de la règle). Aucune nouvelle demande d'écran ; les restants gardent leur classement antérieur.

### Pages atteignables depuis « Commencer »
36/128 (inchangé) ; les deux nouvelles pages ne le sont pas (la fiche d'un mois n'est pas sur le chemin de « Commencer »).

### Contrôles
`verifier.py 06` : **RÉSULTAT : OK**, 0 « à décider » (5 214 éléments). Pas de contrôle visuel ni de parcours pour cette partie (3 parties choisies : 16, 17, 1b).

### Rejouer
Appliquer `python3 -I parties/06/outils/w15.py` après le générateur de la partie ou après `inventaire.py` (statique, idempotent : il retire d'abord ses entrées `"lot": "W15"`, puis rétablit en tête de `regles`, avec `remplace: true`, les décisions antérieures que les nouvelles pages ont fait basculer en mécanique, sauf celles que le lot change exprès) ; puis `construire.py`, `verifier.py`. États d'avant le lot : `sauvegardes-moteur/avant-w15/06/`.

## W16 (20/12/2026)

Liens des pages nouvelles et des pages à part posés par `outils/w16.py` (entrées marquées `"lot": "W16"`) ; détail dans `../../../RAPPORT-W16.md`.

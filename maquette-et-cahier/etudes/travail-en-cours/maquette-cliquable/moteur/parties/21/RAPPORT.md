# Partie 21 · maquette cliquable · rapport

**Début** 03:01:43 UTC · **fin** 03:15:44 UTC (20/12/2026) · **durée** 14 min.

## Chiffres

- 92 pages courantes, 3 205 éléments cliquables.
- Décidés : **2 212 mécaniquement** (dont 24 entrées de l’ancien menu du cabinet que le moteur avait posées « à dessiner » et que j’ai reprises par règle avec `remplace`), **913 par règle** (189 règles par clé, plusieurs avec `pages`), **80 par élément** (l’accueil du cabinet ligne par ligne, les boutons sous une fenêtre déjà ouverte, les e-mails, la recherche de la personne).
- Marques : lien 573 · **« Autre exemple » 23** · hors 2 065 · à dessiner 27 boutons (15 écrans) · affichage 492 · sans effet 25. « Au plus proche » : 34.
- `verifier.py 21` : **RÉSULTAT : OK**, 0 « à décider ». Index : 93/93 atteignables. **Depuis « Commencer » (tableau de bord de S. Haddad) : 23 / 92** (voir « Défaut du moteur » : c’est la cause principale).

## Contrôle

- Pixels (2 pages, 1280 px clair : le tableau de bord et la fenêtre « Noter une demande ») : 35 et 21 pixels différents, écart maximal 3 sur 255, dans l’en-tête (bouton de recherche et cloche rendus en lien) ; rien d’autre.
- Parcours cliqué (Playwright, facteur 1, sous verrou) : tableau de bord → « Lire l’avis » → avis non lu → « Marquer comme lu » → avis lu → onglet « Conservation » → « Effacer » → fenêtre « Effacer l’exercice 2016 » → « Effacer l’exercice 2016 » → « aucun exercice à effacer » → « Noter une demande » → fenêtre vide → « Noter la demande » → refus « aucune nature cochée » → « Annuler » → liste des demandes. Chaque clic arrive sur la bonne page. Captures gardées : 5 (dans `controle/`).

## Décisions

- **Même compte, même société (S. Haddad)** : les cartes du tableau de bord ouvrent leur résultat dans la partie (avis, annonce, conservation, demandes ouvertes, comptes) ; les onglets de « Données personnelles » et « Retour aux demandes » mènent à la page d’arrivée de l’onglet.
- **Fiche d’un client** (H. Perrin) : Camille Roux a toutes les fenêtres dessinées ; la fiche de l’entrepreneur individuel (Karim Aubert) renvoie vers les mêmes fenêtres avec `au_plus_proche` : c’est ce qui produit les « Autre exemple » du compte HP. Les fenêtres de S. Haddad (« Limiter ») mènent à la fenêtre dessinée pour H. Perrin (même côté, autre compte).
- **Boutons « Télécharger… »** (ZIP, PDF, export complet, contrat, registre, « Télécharger mes données », « Exporter ses données ») : « affichage » (un fichier, aucun écran), sauf « Télécharger l’attestation » d’un e-mail, qui mène à l’aperçu du PDF dessiné, et « Aperçu » du registre.
- **Livre de police (pages F21.1)** : « Fermer », « Annuler » et « Enregistrer » de N. Lebrun mènent au livre de la société dessiné en partie 12 ; pour Claire D. (cabinet), la page sous la fenêtre n’est pas dessinée sans fenêtre, la page elle-même est l’état le plus proche (`au_plus_proche`).
- **Accueil du cabinet (R21.1)** : les 44 « Ouvrir » sont décidés ligne par ligne (échanges, pièces, banque, charges, TVA, approbation des comptes, lettres de mission, clôture, invitations, dossiers) vers les écrans des parties 03, 13 à 18 et 24 ; « DSN à déposer » mène à la page « Paie et DSN » de la partie (Sarah V., même côté).
- **Menus** : même compte seulement (règle 7). Sans page du compte dans la partie : « hors » vers une page du même compte d’une autre partie quand elle existe (J. Masson, N. Lebrun, J. Morel, N. Bernard, C. Lemoine, Claire D., Sarah V.), sinon « à dessiner » (les « Comptes » et « Données personnelles » des autres comptes, qui n’existent que pour S. Haddad).

## Écrans à dessiner (15)

| Page | Bouton | Écran qu’il faudrait | Classe |
|---|---|---|---|
| E21.1 (tableau de bord) | « Vérifié après appel » | confirmation « vérifié après appel » d’une alerte | maquette seulement (la case de l’appel de N20.3 et la carte disent l’effet) |
| E21.1 | « Annuler la nomination » | annulation de la nomination d’un administrateur | maquette seulement (la carte écrit l’effet ; comptes-et-equipe.md l. 44) |
| E21.1 | « Garder » | nomination gardée | maquette seulement (idem) |
| E21.2 (2 pages) | « Créer un administrateur N » | fenêtre « Créer un administrateur » | maquette seulement (comptes-et-equipe.md l. 37) |
| E21.3 admin, N21.1 sans accès | « Comptes » | « Comptes » vu par C. Lemoine | maquette seulement (même écran, autre compte) |
| E21.3 (pièces, fenêtre), F21.3, N21.8, N21.9, N21.11 (11 pages) | « Comptes » | « Comptes » de Troc Multimédia vu par J. Masson | maquette seulement |
| F21.1-077 | « Comptes » | « Comptes » de Lebrun Mobile vu par N. Lebrun | maquette seulement |
| F21.3 Atelier Morel | « Comptes » ; « Données personnelles » | idem vus par J. Morel | maquette seulement |
| F21.3 accès refusé | « Comptes » ; « Données personnelles » | idem vus par N. Bernard | maquette seulement |
| F21.1-077 | « Clore » | clôture du livre de police | maquette seulement (livre-de-police-et-occasion.md l. 17 ; même décision qu’en partie 12) |
| N21.1 cabinet | « Noter une demande » | fenêtre « Noter une demande » du cabinet | maquette seulement (même fenêtre que celle de la société ; pas de lien cabinet → société) |
| N21.3 demande prolongée | « Préparer la lettre de prolongation » | aperçu du PDF « Lettre de prolongation du délai de réponse » | **manque pour le code** : aucune règle ni aucun écran ne donne les mentions de la lettre (donnees-personnelles.md l. 21 dit seulement qu’elle se prépare) |
| N21.8 effacer maintenant | « Effacer maintenant » | société effacée : il ne reste que la ligne de la société | maquette seulement (donnees-personnelles.md l. 49) |

## Contradictions vues

- Fiche de Camille Roux (E21.4) : « Facturé en 2027 0,00 € · 0 facture émise · Documents 0 » dans l’en-tête, mais « Documents émis 6 (4 factures, 2 tickets) » dans la fenêtre « Données personnelles » et « 6 documents » dans la fiche de la demande (N21.3).
- Pages F21.1-077 et F21.1-202 : filtres « Pièce manquante » et « À contrôler » et bouton « Marquer contrôlé » encore dessinés, alors que F12.1 et F12.2 (partie 12) retirent le contrôle du cabinet et la pièce manquante ; liés à la partie 12 faute de mieux (« Marquer contrôlé » → fiche sans contrôle).
- Pages F21.1-198/202/206 : le cabinet y lit le livre de police d’un dossier, alors que la phrase corrigée de la même fenêtre dit que le cabinet ne lit jamais l’identité du livre.
- Le dessin « Atelier Morel » (F21.3) montre N. Bernard et J. Morel ; « Administrateur · SAS Mobile Express » (C. Lemoine) et « Administrateur de tous les établissements » sont la même personne : traité comme un seul compte.

## Défaut du moteur et gênes

- **Lignes de tableau cliquables non reconnues** : dans « Données personnelles · Demandes » (et ses filtres), chaque ligne est un `<tr class="lx-clic">` sans bouton ni `onclick` : l’inventaire ne la voit pas. Aucune fiche de demande (N21.3-*) ni ses fenêtres n’est donc atteignable depuis la liste ; 69 pages sur 92 restent hors de « Commencer » (fiches, fenêtres, PDF, pièces d’un salarié, comptes des autres sociétés d’exemple, e-mails). À corriger dans le moteur (`tr.lx-clic` = élément cliquable) ; il suffira ensuite de relier ces lignes à `N21.3-demande-ouverte` et aux autres états.
- Les entrées de menu à routes d’ancien format (`{"v":"c",…}`) du cabinet (pages F21.1-198/202/206) sont posées « à dessiner » par la règle 3 même quand la page existe sous un autre nom en partie 13 : il a fallu `remplace: true`.
- Les « Fermer » d’une fenêtre dont la page sous la fenêtre n’est pas dessinée (livre du cabinet) n’ont d’autre cible que la page elle-même.

## Lot W15 (20/12/2026)

### Page ajoutée
N21.4-pdf-lettre-de-prolongation (PDF de la lettre de prolongation du délai de réponse).

### Décisions ajoutées (6 entrées dont 2 règles)
Copie par alignement de N21.4-pdf-reponse-a-votre-demande-faite-en-partie (aucun élément aligné : décisions posées à la main) ; « Rechercher » → la page elle-même. Rétablies : « Paramètres fiscaux » JM (11), « Portefeuille » SV (6).

### Éléments reliés (page, bouton : avant → après)
- N21.3-demande-prolongee et N21.4 (les pages PDF), « Préparer la lettre de prolongation » : à dessiner → N21.4-pdf-lettre-de-prolongation.
- E21.1-075-tableau-de-bord-a-faire-donnees-personnelles, « Vérifié après appel » : à dessiner → hors 20:N20.4-carte-apres-verifie-administrateur.

### À dessiner restant
27/15 → 25/13. Aucun ajouté.

### Pages atteignables depuis « Commencer »
23/93 ; la nouvelle page ne l'est pas.

### Contrôles
`verifier.py 21` : **RÉSULTAT : OK**, 0 « à décider » (3 236 éléments). Pas de contrôle visuel ni de parcours pour cette partie.

### Rejouer
Appliquer `python3 -I parties/21/outils/w15.py` après le générateur de la partie ou après `inventaire.py` (statique, idempotent : il retire d'abord ses entrées `"lot": "W15"`, puis rétablit en tête de `regles`, avec `remplace: true`, les décisions antérieures que les nouvelles pages ont fait basculer en mécanique, sauf celles que le lot change exprès) ; puis `construire.py`, `verifier.py`. États d'avant le lot : `sauvegardes-moteur/avant-w15/21/`.

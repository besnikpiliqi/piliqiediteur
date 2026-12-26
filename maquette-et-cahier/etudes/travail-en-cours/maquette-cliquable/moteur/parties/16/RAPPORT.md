# Partie 16 — maquette cliquable : rapport

**Début 03:16 UTC, fin 03:29 UTC (20/12/2026) : environ 13 minutes.**

## Chiffres
- 71 pages, 3 092 éléments : 2 117 mécaniques (68 %), 681 décidés par règle de clé (83 règles), 294 par élément (dont 13 onglets du dossier posés à tort par la règle 2, corrigés) ; 132 gestes « à décider » au départ.
- Marques : 389 liens, **94 « Autre exemple »**, 1 799 « hors », **243 « à dessiner » (28 écrans)**, 558 affichage, 9 sans effet.
- Atteignables depuis « Commencer » (`R16.1-synthese-tenue-par-mon-cabinet`) par les seuls liens : **31 / 71** ; depuis l'index : 72 / 72.
- Pages non atteignables depuis « Commencer » : pages d'un autre compte (CD, SV, SH, JM, JP) — un lien de contenu ne passe pas du cabinet à la société, une entrée de menu ne change pas de compte — et états d'un même écran (N16.2 déséquilibrée / sans pièce / mois figé, jumeaux de F16.8, etc.).
- `verifier.py 16` : **RÉSULTAT : OK**, 0 « à décider ».
- Contrôle au pixel (2 pages, 4 vues chacune) : 2 vues différentes sur 8, 21 et 35 pixels dans l'en-tête (écart max 3 sur 255), sans effet visible. Parcours cliqué (Playwright, sous verrou) : Synthèse → onglet Écritures → « Nouvelle écriture » → « Enregistrer au brouillard » (fiche brouillard) → fil « Écritures » → retour : conforme.

## Décisions principales
- **Onglets du dossier** (Synthèse, Fiche, Pièces, Banque, Écritures, Comptes) : même compte et même dossier d'abord, sinon même dossier pour un autre compte du cabinet, sinon écran le plus proche (« Autre exemple »). Sous-onglets des comptes (Grand livre, Clients, Lettrage, Éditions) : pages de la collaboratrice.
- **Menu** (règle 7, même compte) : un dossier mène à la page du compte (Synthèse d'abord) ; sinon écran du même compte dessiné dans une autre partie (« hors ») ; sinon « à dessiner ». Carte du cabinet et pied « Règles fiscales » : même cible que « Accueil » / « Veille » de la page. Côté société, les entrées de la comptabilité (Grand livre, Balance, Immobilisations, FEC…) sont « hors » vers la partie 11 ; Lettrage et Clôture vers F16.23 / F16.17 (même compte SH).
- **Fenêtres** : « Fermer » / « Annuler » vers la liste sous la fenêtre (partie 11 ou 16, `au_plus_proche` quand dessinée pour un autre compte).
- **Journal des dossiers** : chaque « Ouvrir » vers l'écran de l'action (pièces, banque, écritures, TVA, DSN, lien terminé, FEC) d'après le texte de la ligne.
- **Références** (ACH-, AV-, CHG-, VIR-, REL-BQ) : « hors » vers les parties 5, 6, 9, 10. Pagination, filtres de pièces, « Afficher de plus » : affichage.

## Écrans à dessiner (243 boutons, 28 écrans)
**Manque pour le code** (aucune règle ni écran ne dit ce que montre le geste) :
- Portefeuille du cabinet (entrée de menu, 53 boutons).
- Justificatifs (entrée de menu de l'expert-comptable déclaré, 3).
- Frais importés en charge depuis une pièce (côté cabinet, 3 ; la page « côté société » existe en partie 9) ; choix de l'écriture à laquelle joindre une pièce (2) ; choix de l'opération bancaire à laquelle joindre une pièce (2) ; pièce classée sans écriture, motif demandé (3).

**Manque pour la maquette seulement** (le code le sait par une règle ou un écran voisin) :
- Dossier Troc Multimédia vu par PR (13) ; dossiers Mobile Express, Maison Ferrand, Café Rivoli et Journal des dossiers vus par IB (23, 23, 21, 23) ; Journal des dossiers vu par SV (2) — entrées de menu : le même écran n'est dessiné que pour d'autres comptes.
- Demande de lien du Dr A. K. refusée (2) ; pièce rejetée avec son motif (3) ; liste après validation en lot des propositions prêtes (4) ; banque après validation d'une proposition (13 ; 3 pages) ; fenêtre « Affecter une opération » côté cabinet (15) ; opération classée en attente (2) ; fenêtre « Figer novembre » côté cabinet (6) ; fenêtres d'édition Centralisateur, Grand livre, Balance, Balance âgée (4 chacune, même modèle que le livre-journal) ; fichiers PDF et tableur du livre-journal, export des écritures de gestion (3, des téléchargements) ; fenêtres « Désigner un compte » (7) et « Ajouter une subdivision » (1) du plan standard.

## Contradictions et remarques
- Pas de contradiction de montant relevée sur les pages parcourues ; je n'ai pas fait de comparaison systématique des chiffres entre pages.
- Les trois pages F16.16 portent un onglet « Comptabilité / Écritures » qui regroupe ce que les autres pages ont en onglets séparés ; je les ai traitées comme l'état « Écritures » du dossier.
- « Importer en charge », « Joindre à… », « Classer sans écriture » existent aussi sur les pages N16.1 de l'expert-comptable déclaré (côté société) : l'écran « à dessiner » les regroupe à tort sous « côté cabinet ».

## Gênes dans le moteur
- La règle 2 pose les onglets d'un dossier sur la page du même compte **sans regarder le dossier** (ex. Atelier Morel → Pièces de Maison Ferrand) et sans marque « Autre exemple » ; j'en ai corrigé 13 par décision d'élément.
- Une entrée de menu d'un compte qui n'a pas la page (IB, SV, PR pour la plupart des dossiers) ne peut qu'aller « hors » ou « à dessiner » : beaucoup de pages sont inatteignables par les menus ; permettre « Autre exemple » pour le menu du même côté améliorerait le parcours.
- Aucun moyen de dire qu'un « Valider » ou un « Lettrer » mène à « la même page, autres données » sans lien vers soi-même.

## Outils (dans `parties/16/outils/`)
`generer.py` écrit `decisions.json` (relancer après `inventaire.py 16`), `dump.py` + `contexte.py` donnent le texte autour de chaque bouton, `chercher.py` interroge `_global.json`, `parcours.js` rejoue le parcours cliqué.

## Lot W15 (20/12/2026)

### Pages ajoutées
N16.1-justificatifs-expert-comptable-declare, N16.1-joindre-a-une-ecriture, N16.1-joindre-a-une-operation-bancaire, N16.1-classer-sans-ecriture (compte JP, expert-comptable déclaré).

### Décisions ajoutées (28 entrées dont 4 règles)
- Page « Justificatifs » : « Pièces » → N16.1-pieces-expert-comptable-declare ; 4 « Télécharger » → à dessiner (fichier d'un dépôt de la société).
- Trois fenêtres (copiées de la page des pièces) : les fonds mènent aux trois fenêtres, « Fermer/Annuler » → N16.1-pieces-expert-comptable-declare, confirmation → à dessiner (3 écrans « Pièces … après la jointure / le classement »).
- Règle `menu|JP…|justificatifs` (à dessiner) retirée : la page existe (mécanique). Règles côté cabinet « Joindre à une écriture / à une opération bancaire », « Classer sans écriture » : texte complété (« la fenêtre est dessinée côté société »), toujours à dessiner côté cabinet.
- Rétablies : « Portefeuille » PR/IB/SV (à dessiner), « Paramètres fiscaux » JM (5, hors 17:N17.8-reglages…).

### Éléments reliés (page, bouton : avant → après)
- N16.1-pieces-expert-comptable-declare : « Joindre à une écriture », « Joindre à une opération bancaire », « Classer sans écriture » : à dessiner → les trois fenêtres.
- N16.1-pieces-acces-incomplets, « Classer sans écriture » : à dessiner → N16.1-classer-sans-ecriture (autre exemple).
- 3 « Justificatifs » (menu JP) : à dessiner → N16.1-justificatifs-expert-comptable-declare.
- 13 « Portefeuille » du propriétaire du cabinet (CD) : à dessiner → hors 13:N13.6-portefeuille-proprietaire.

### À dessiner restant
243/28 → 233/31. Ajoutés : « **manque pour la maquette seulement** » : trois écrans « pièces après jointure / classement » ; téléchargement du fichier d'un dépôt (4) : contenu non décrit, à confirmer dans les règles avant de le classer « manque pour le code ». « Portefeuille » des membres PR/IB/SV (3) : l'écran existe maintenant pour CD, reste maquette seulement.

### Pages atteignables depuis « Commencer »
31/75 ; les 4 nouvelles pages ne le sont pas (JP est un compte de l'autre côté ; « Commencer » est un compte du cabinet).

### Rejouer
Rejouer : générateur de la partie (s'il y en a un), puis `python3 -I parties/16/outils/w15.py` (statique, sans effet de bord hors `decisions.json`, idempotent : il retire d'abord ses propres entrées marquées `"lot": "W15"`), puis `inventaire.py`/`construire.py`/`verifier.py`. Après `inventaire.py`, des décisions mécaniques ont changé (nouvelles pages → règles 2, 3, 7) : `w15.py` rétablit en tête de `regles` (avec `remplace: true`) les décisions antérieures perdues, sauf celles que le lot change exprès. États d'avant le lot : `sauvegardes-moteur/avant-w15/16/`.
Le générateur `generer.py` ne reproduit pas la `decisions.json` actuelle (5 règles et 1 élément y ont été ajoutés à la main après lui) : ne pas le relancer sans les reporter.

### Contrôles
- `verifier.py 16` : **RÉSULTAT : OK**, 0 « à décider » (3 204 éléments).
- Pixels (N16.1-joindre-a-une-ecriture) : 1 vue sur 4 avec 21 pixels différents dans l'en-tête (écart max 2), même bruit que sur les pages déjà contrôlées de la partie ; aucune erreur de page.
- Parcours cliqué (Playwright, sous verrou, départ N16.1-pieces-expert-comptable-declare) : « Joindre à une écriture » → fenêtre ; croix de fermeture → retour aux pièces ; « Classer sans écriture » → fenêtre : OK, aucune erreur JS. Capture : `controle/W15-parcours-fin.png`.

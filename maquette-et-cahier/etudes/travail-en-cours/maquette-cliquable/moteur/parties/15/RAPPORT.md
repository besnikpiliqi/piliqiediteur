# Rapport · partie 15 (échanges cabinet ↔ client)

**Début** 03:10:50 UTC · **fin** 03:23 UTC · **durée** environ 12 min (20/12/2026).
Aides : `outils/generer.py` (écrit `decisions.json`), `outils/contexte.py`, `outils/indecis.py`, `outils/atteint.py`, `outils/parcours.js`.

## Éléments
3 283 éléments cliquables sur 68 pages. 900 étaient « à décider » (134 gestes) ; il en reste 0.

| Décidé… | Nombre |
|---|---|
| mécaniquement | 2 149 (2 383 au départ ; 234 sont devenus des décisions par élément, voir « onglets » plus bas) |
| par règle (une clé de geste, parfois limitée à des pages) | 795 (157 règles) |
| par élément (lignes de l'« À faire », lignes du tableau de bord de H. Perrin, onglets du dossier) | 339 |

Marques : lien 443, « Autre exemple » 167 (liens d'un autre compte ou « au plus proche »), hors 2 342, écran à dessiner 44 boutons (11 écrans), affichage 286, sans effet 1.
Un seul « hors » sans page visée (`cible_hors` nulle) : « Créer ma démonstration » (aucune page de démonstration dessinée).

## Pages atteignables depuis « Commencer » (`R15.1-echanges-du-dossier`, Claire D.)
14 sur 68 par les seuls liens. C'est voulu par la politique : la partie a deux côtés (cabinet : 28 pages de Claire D., Paul R., Sarah V., Marc L., L. Garnier ; société : 40 pages de J. Morel, J. Masson, H. Perrin, administrateurs, expert-comptable déclaré), et un lien de contenu ne passe jamais de l'un à l'autre ; les entrées de menu ne vont qu'au même compte. Du côté de Claire D., 13 des 21 pages sont atteintes (plus une page de Marc L.) ; les 8 autres sont des états sans bouton qui y mène (cabinet non vérifié, « À faire » vide ou filtré, « À traiter » retiré, « Passer en Paie » dont aucun bouton d'ouverture n'est dessiné, « plusieurs pièces » et « refus » de la fenêtre « Nouvelle demande »). Toutes les pages sont atteignables depuis l'index (69/69).

## Écrans à dessiner (11 écrans, 44 boutons)
Aucun n'est « manque pour le code » : chacun a sa règle écrite (`comptes-et-equipe.md` l. 64-67 pour l'administrateur ; `equipe-du-cabinet.md` pour la signature ; `echanges-cabinet-client.md` pour les fils).

Tous **« manque pour la maquette seulement »** :
1. `R15.1-echanges-consultation` « Messagerie » : messagerie du cabinet vue par Marc L. (menu : règle 7, autre compte dessiné).
2. `R15.1-echanges-membre-retire` et `…-sans-paie` « Messagerie » : messagerie vue par Paul R. (idem).
3. `E15.2-089-a-faire` et 7 fenêtres `N15.3-*` « Lire et signer » : signature de la lettre de mission par le propriétaire du client (seule la signature côté cabinet est dessinée, partie 17).
4. `E15.3-*` et `N15.4-*` « Nouveau fil » : fenêtre « Nouveau fil » du client (seule celle du cabinet est dessinée ; cabinet ↔ société refusé).
5. `E15.4-091-copie-des-echanges` « Ouvrir » ×2 : visionneuse du PDF « Échanges avec … » remis à la fin du lien.
6. `E15.4-091-*` « Ouvrir » (docview ×14) et `N15.4-mon-expert-comptable-documents` : visionneuse d'un document remis par le cabinet.
7. `E15.7-075-administrateur`, `F15.7-088/089/090-administrateur` (menu « Documents », L. Fontaine) : Documents de Mon cabinet vus par l'administrateur.
8. Idem menu « Le dossier vu par le cabinet » de L. Fontaine.
9. `F15.7-098-administrateur` (menu, R. Lambert) : « Vue d'ensemble », « Messages », « Documents » de Mon cabinet vus par R. Lambert (dessinés seulement pour L. Fontaine ou J. Morel).

## Décisions notables
- Boutons de confirmation (Relancer, Clore, Créer le fil, Envoyer, Redemander, Passer en Paie, confirmer l'annulation) : liés à la page qui montre l'état obtenu (ligne « Relancée 2 fois », « Déjà traité », fil clos…), toujours `au_plus_proche`, donc marqués « Autre exemple ». Relancer / Clore sur la page de destination mènent à elle-même.
- « Ouvrir les échanges » de l'« À faire » : par code de dossier (0427, 0512, 0633, 0702, 0388, 0731 ont leur page ; 0641 et 0655 n'en ont pas : page du 0427 « au plus proche »).
- Lignes « Ouvrir » de l'« À faire » : hors, vers les onglets des parties 13, 14, 16, 17, 18, 22 (pièces, banque, TVA, DSN, approbation, clôture, vigilance…).
- « Voir tout » (pagination de « Déjà traité ») : affichage. « Voir les chiffres » des graphiques : affichage.
- **Onglets du dossier** (Synthèse, Fiche, Pièces, Comptes, TVA, etc.) : le moteur les classait « affichage » (« aucune page ne montre l'état ») ou les reliait à des pages d'un autre dossier (ex. Synthèse → « société suspendue » de Lebrun). Ce sont des navigations vers un autre écran : 234 décisions par élément les remplacent par « hors » vers l'onglet du dossier 0427 (parties 14, 16, 17, 18).
- Entrées de menu : même compte seulement ; sinon hors vers la partie qui dessine l'écran, ou à dessiner (items 1, 2, 7, 8, 9).

## Contradictions vues entre pages
- « À faire » du cabinet : Troc Multimédia 5 pièces / 6 opérations bancaires sur `R15.2-a-faire-du-cabinet`, mais 9 pièces / 15 opérations sur `R15.2-a-faire-borne-au-role` (portées différentes ? à confirmer).
- Lebrun Mobile : « 2 demandes en retard » dans l'« À faire », mais sa page d'échanges (`R15.1-echanges-sans-echange`) dit « aucun échange ». « Ouvrir les échanges » y mène quand même (même dossier).
- `R15.1-echanges-membre-retire` / `…-sans-paie` (Paul R.) et `…-gestionnaire-de-paie` (Sarah V.) montrent le même dossier 0427 que Claire D. avec les mêmes chiffres ; les « Nouvelle demande », « Annuler la demande », etc. y mènent aux fenêtres de Claire D. (autre exemple), faute de fenêtres propres.

## Contrôles
- `verifier.py 15` : **RÉSULTAT : OK**, 0 « à décider ».
- Pixels (`R15.1-echanges-du-dossier`, `R15.1-annuler-une-demande` ; 390 et 1280, clair et sombre) : 8 comparaisons, 2 différentes (21 et 35 px sur 5,2 millions, écart max 3, dans l'en-tête à 1280 clair ; le reste identique).
- Parcours Playwright (1280, facteur 1) : Commencer → Nouvelle demande → Annuler → Annuler la demande → Garder la demande → Redemander → Annuler → menu Messagerie → Nouveau fil → Fermer → menu Accueil → Ouvrir les échanges → retour sur l'échange du dossier. Tous les clics aboutissent aux pages attendues. 6 captures gardées dans `controle/`.

## Ce qui a gêné dans le moteur ou la politique
- Les onglets de dossier mécaniquement « affichage » (règle 5) alors qu'ils changent d'écran ; les cibles « hors » mécaniques des onglets d'un autre dossier sont arbitraires (suggestions).
- Un lien vers soi-même (« Relancer » sur la page qui montre déjà l'état) n'est pas marqué : rien ne le distingue d'un bouton sans effet.
- La règle 7 impose « à dessiner » pour les entrées de menu dont le seul écran existant est celui d'un autre compte de la même partie ; cela gonfle la liste (items 1, 2, 7, 8, 9) alors que le code sait ces écrans.
- Les clés de menu portent le compte tronqué à 60 caractères : écrire les règles avec `*` après le nom.

## Lot W15 (20/12/2026)

### Page ajoutée
R15.1-echanges-question-close-et-fil-clos (une question close et un fil clos).

### Décisions ajoutées (32 entrées dont 5 règles)
- Sur la page : « Voir » → hors 16:R16.3-pieces-tenue-par-mon-cabinet, « Nouveau fil » → R15.1-nouveau-fil.
- Rétablies : « Portefeuille » des membres ML/SV/PR/LG (→ hors 13:R13.3-dossiers-membre), « Paramètres fiscaux » de JM (6).

### Éléments reliés (page, bouton : avant → après)
- 11 pages dossiers (CD/PR/SV), « Clore » (question) : R15.1-echanges-du-dossier → R15.1-echanges-question-close-et-fil-clos (exact).
- 11 pages, « Clore le fil » : R15.1-echanges-du-dossier → la nouvelle page ; 3 « Clore le fil » de la messagerie R15.3 : idem en « autre exemple ».
- 21 « Portefeuille » du propriétaire (CD) : hors 13:R13.3-dossiers-proprietaire → hors 13:N13.6-portefeuille-proprietaire.
- 3 « Justificatifs » du compte JP : hors 16:N16.1-pieces-expert-comptable-declare → hors 16:N16.1-justificatifs-expert-comptable-declare.

### À dessiner restant
44/11 (inchangé). Aucun ajouté.

### Pages atteignables depuis « Commencer »
15/69 ; la nouvelle page l'est (par R15.1-echanges-du-dossier).

### Rejouer
Rejouer : générateur de la partie (s'il y en a un), puis `python3 -I parties/15/outils/w15.py` (statique, sans effet de bord hors `decisions.json`, idempotent : il retire d'abord ses propres entrées marquées `"lot": "W15"`), puis `inventaire.py`/`construire.py`/`verifier.py`. Après `inventaire.py`, des décisions mécaniques ont changé (nouvelles pages → règles 2, 3, 7) : `w15.py` rétablit en tête de `regles` (avec `remplace: true`) les décisions antérieures perdues, sauf celles que le lot change exprès. États d'avant le lot : `sauvegardes-moteur/avant-w15/15/`.

### Contrôles
`verifier.py 15` : **RÉSULTAT : OK**, 0 « à décider » (3 342 éléments). Pas de contrôle visuel ni de parcours pour cette partie.

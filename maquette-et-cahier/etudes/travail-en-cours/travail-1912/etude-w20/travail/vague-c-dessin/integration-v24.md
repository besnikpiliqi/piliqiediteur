# Maquette cliquable, version 24 (vague C), assemblée et non publiée

## Contenu

- 3 456 pages en 36 parties : 3 711 pages de la version 23, moins 268 pages retirées par la vague C, plus 13 écrans
  (WC1 à WC13). `publie-tout` : 192 fichiers, 69,6 Mo.
- WC14 à WC21 ne sont pas dessinés : ils ne sont pas dans la maquette.
- NC1 à NC3 (`images-module-1d`) ne figurent dans aucun index : ils ne sont pas dans la maquette.
- La barre « Qui regarde » propose 17 entrées.

## Outils (`integration/`)

Ordre : `rempl.py` (remplaçante de chaque page retirée), `reindexer.py --ecrire` (décisions reportées sur les pages
corrigées et cibles portées), `nouveaux.py --ecrire` avec la table `a_la_main.py`, `legaux.py`, `regle7.py`, `p7c.py`,
`retouches.py`, `perdus.py`, puis `relier_et_refaire.sh`, `assembler_v24.sh` (assemblage et `liens_partis.py`), `essais.sh`
(serveur sur `127.0.0.1:8765`, dossier `publie-tout`), `cote.js`.

`reindexer.py --ecrire` repart de la sauvegarde d'avant : le relancer impose de relancer toute la suite.

Sauvegarde d'avant : `maquette-cliquable/sauvegardes-moteur/vague-c/json-avant.tar.gz`.

Moteur : `construire.py` met dans la page les polices et l'icône du site public liées par les pages légales ;
`relier.py` (accueils des dossiers) et `assembler.py` (rôles) ne nomment que des pages servies ; les parties 13 et 24
se refont par `construire.py` (leur `outils/refaire.sh` est rangé sous le nom `refaire.avant-v24.sh`) ;
`reagir/echantillon.json` est refait par `echantillon.py`.

## Contrôles

- `verifier.py` : « RÉSULTAT : OK » pour les 36 parties. `etat.py` : 0 élément « à décider », 0 erreur de décision.
- 115 499 liens entre pages contrôlés dans `publie-tout` : 0 vers une page absente ; aucune des 268 pages retirées
  n'est nommée dans `_reliure.json`.
- `comparer.py` : aucun bouton de même page et de même libellé qu'un bouton de la version 23 menant à une page n'est
  sans cible ou « à dessiner » (une page retirée y est lue comme sa remplaçante). Les « Changer le mot de passe » et
  « Télécharger mes données » de l'expert-comptable déclaré (P10) sont des gestes sur place : leur fenêtre n'existe
  pour aucune page de ce compte.
- 145 086 éléments : 115 499 mènent à une page, 28 001 sont des gestes d'affichage, 994 sans effet, 268 « à dessiner »,
  324 sans cible (entrées de menu et boutons sans page pour le compte qui regarde).

## Essais (`maquette-cliquable/essai-v24/`)

- `essai-tout.js` et `essai-fenetres.js` (1 005 pages à fenêtre) : aucune erreur.
- `essai-menu.js` : 0 erreur JavaScript ; 8 clics sur « ⋯ » expirent (N4.7, E4.3 et E19.11), comme en version 23.
- `essai-gestes.js` (388 essais) : 177 réagissent, 127 rien, 84 introuvables, 0 erreur. `essai-entete.js` : 0 erreur.
- Liens dans le voile : 240 sur 63 pages, 0 erreur sur `essai.html` et sur `page.html`.
- `cote.js` : 228 pages neuves ou corrigées, à 390 et à 1 280 de large, 0 défilement de côté, 0 erreur.

## Envoi (rien n'est envoyé, `--publie` non lancé)

- `maquette-cliquable/a-publier-v24.json` : 43 fichiers, 58,5 Mo, une seule liste, `index.html` et `manifeste.json`
  à la fin.
- `maquette-cliquable/a-retirer-v24.json` : 71 feuilles de style qu'aucune page n'emploie.

## Restes

- WC14 à WC21 à dessiner ; NC1 à NC3 à inscrire dans un index.
- Factures d'honoraires du cabinet : « Nouvelle facture », la fiche d'une facture FAC-CAB ouverte par un membre et
  « Avoir » restent « à dessiner ».
- Sur « Mon expert-comptable », des boutons « Retirer » et « Suspendre » de la liste des personnes ouvrent l'écran
  d'après une réactivation.
- 87 boutons « Caisse » du propriétaire : l'écran de vente du propriétaire n'est pas dessiné.
- « Mon temps » vu par Claire D. dans la partie 17 : sans page, les écrans sont dessinés pour Inès B.
- « Marquer traitée » (commissions), les boutons de l'Atelier Lemoine et « Retirer de l'établissement » restent
  « à dessiner ».

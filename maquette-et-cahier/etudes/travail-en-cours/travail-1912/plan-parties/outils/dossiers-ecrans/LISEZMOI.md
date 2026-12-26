# Dossiers d'écrans, un par espace

Six artefacts privés, un par espace, chacun avec les écrans qui servent à coder PILIQI. Un écran garde son numéro : le registre est `PP/donnees/dossiers-ecrans.tsv` (dossier, numéro, thème, code, titre, phrase, largeur, page). Un écran nouveau prend le numéro suivant ; aucun numéro ne se réutilise.

| Dossier | Se cite | Lien | slug |
|---|---|---|---|
| Écrans du comptable | Comptable 12 | https://claude.ai/artifact/K5TW6d4mVUMiwY7TmteBQg | 9263cd9e-2f4b-4e0b-b2f8-e70638fa92bd |
| Écrans de la société | Société 12 | https://claude.ai/artifact/GftbLN9jmhpNsmCCbwEVN3 | 7ee72349-47d7-4692-a581-75de75808d9c |
| Écrans de l'établissement | Établissement 12 | https://claude.ai/artifact/1NvcwyMaW4jaRZEtucsABm | 030fa9dd-b67b-4f24-a964-372accbafd74 |
| Écrans de l'éditeur | Éditeur 12 | https://claude.ai/artifact/E6o7khJpP17A1eG3iU41Sz | 6a15f112-dd89-4781-af81-ecce119c0eab |
| Écrans du site public | Site public 12 | https://claude.ai/artifact/NHcX6r5aPTvc2axEPNuj7g | ac61b397-5ec0-407f-87e7-78fcdccae95b |
| Connexion et parties communes | Connexion 12 | https://claude.ai/artifact/GSoCgSUcRTTX1rRXiSLnxn | 7d132592-26cb-4f46-b77c-8a2761ebda9f |

Aucun dossier ne mène à un autre : celui du comptable se montre seul.

Refaire après un changement d'écran : `lire.py` (pages vivantes), `classer.py --doubles` (registre et `ecartes.tsv`, la raison de chaque page laissée hors), `saisir.js <liste.json> <dossier>` (captures), `planches.py <dossier>`, `maj_textes.py` si un titre ou une phrase du registre a changé, `essai-dossiers.js` (ouvre 30 écrans de chaque dossier, 0 défaut attendu), `envoi.py <dossier>…` (les seuls fichiers changés, chacun sous un nouveau nom, et la liste de ceux à ôter), envoi, puis `envoi.py --publie <dossier>…`, qui écrit `PP/donnees/dossiers-en-ligne.json`. Dire à l'éditeur le numéro des écrans changés. `essai-affichage.js` essaie un dossier au PC, au téléphone et en sombre. `pages-annexes-bleues.py` écrit les quatre pages annexes du site.

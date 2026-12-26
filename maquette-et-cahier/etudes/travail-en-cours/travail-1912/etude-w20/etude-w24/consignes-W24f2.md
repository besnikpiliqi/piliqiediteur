# Lot W24f2 : ce qui manque encore à la fiche du dossier par rapport à l'écran d'origine

Lis d'abord en entier `/tmp/claude-0/s/776445562285/scratchpad/etude-w20/etude-w24/consignes-W24f.md` : ses chemins (`EC`, `W`, `<maquette>`), ses interdits, « Pourquoi », « Chaque sorte de page », « Pour chaque page » et « Vérification » valent ici, avec le lot de capture `ECH-W24f2`, le dossier de travail `W/travail/W24f2/` et la liste de fin `W/travail/w24f2-a-commiter.txt`. Lis aussi `/tmp/claude-0/s/776445562285/scratchpad/etude-w20/consignes-w20.md` (captures, aspect). Ce lot ne crée aucune page : il complète en place les 15 pages refaites par le lot W24f (liste des pages dans `W/travail/w24f-a-commiter.txt`, commit dd0e622f), et seulement elles.

## Pourquoi

Décision de l'éditeur du 20/12/2026 : la page garde la disposition du modèle et y ajoute tout ce que la page modernisée avait, sans rien perdre ni du modèle ni de la page. Le lot W24f a laissé de côté trois éléments du modèle (`W/travail/W24f/modele-fiche.png` et `.html`, compte `paul`, dossier 0427, onglet « Fiche »), faute de chiffre ; aucun ne demande de montant.

## Ce qui s'ajoute

1. Dans la carte « Prochaines obligations », après les quatre échéances d'aujourd'hui, les deux lignes planifiées du modèle, à son allure (date sur trois lignes avec l'année, puce grise « Planifié », sans montant) :
   - « 17 janv. 2028 » · « DSN de décembre » · « Déposée par le cabinet (le 15 tombe un samedi) » ;
   - « 21 janv. 2028 » · « TVA de décembre (CA3) » · « Préparée par le cabinet ».
   Chaque ligne porte le code du dossier devant son titre, comme les quatre autres lignes de la carte (« 0427 »). Le 15 janvier 2028 est bien un samedi ; la DSN mensuelle d'une entreprise de moins de 50 salariés est due le 15 du mois suivant, reportée au premier jour ouvré quand le 15 tombe un samedi, un dimanche ou un jour férié.
2. Dans la carte « Mission et équipe », sous la liste de l'équipe, la phrase du modèle : « L'équipe donne l'accès à ce client : le propriétaire du cabinet la compose. » (`equipe-du-cabinet.md` l. 61).
3. Rien d'autre : la pièce d'identité du dirigeant et le montant de la CFE restent hors de la page (`equipe-du-cabinet.md` l. 24, `production-comptable-du-cabinet.md` l. 31).

Sur les pages de fond (cloche, menu du compte, palette), la fenêtre ou le menu ne change pas ; seul le fond reprend la fiche complétée de la page qui lui sert de fond. Sur `F26.2-fiche-collaboratrice-troc-multimedia` et ses fonds, les échéances montrées sont celles du dossier 0427 (défaut d'avant, laissé) : ajoute les deux lignes avec le code « 0427 », comme les autres lignes de la carte.

## Bande

En tête de la liste de la bande de chaque page touchée, ajoute une ligne (celle de W24f reste) :
- page principale ou de correction : `<li><b>Corrigé le 21/12/2026</b> · ajoutés depuis l'écran d'origine : « DSN de décembre » et « TVA de décembre (CA3) » planifiées dans « Prochaines obligations », et la phrase sur l'équipe du dossier (equipe-du-cabinet.md l. 61).</li>`
- page de fond : `<li><b>Corrigé le 21/12/2026</b> · le fond reprend la fiche complétée depuis l'écran d'origine ; la fenêtre ou le menu ne change pas (equipe-du-cabinet.md l. 61).</li>`

## Vérification

Copie `W/travail/W24f/verifier.py` dans `W/travail/W24f2/` et adapte-le : copies `avant/` prises au début de ce lot, même liste de 15 pages, et en plus : les deux lignes planifiées présentes, dans cet ordre, après les quatre échéances ; la phrase sur l'équipe présente une seule fois ; aucun montant ajouté. Il doit finir par « 0 problème ».

## Fin du lot

- Ajoute à la fin de `EC/donnees-fixes-des-images.md`, en une seule fois et en mode ajout (`open(..., 'a')`), une section « W24f2 · fiche du dossier complétée » qui liste les deux échéances planifiées du dossier 0427.
- Liste des fichiers changés dans `W/travail/w24f2-a-commiter.txt`.

## Compte rendu

Court, en français simple : ce qui est ajouté, sur quelles pages, résultat de `verifier.py`, ce que tu n'as pas pu faire.

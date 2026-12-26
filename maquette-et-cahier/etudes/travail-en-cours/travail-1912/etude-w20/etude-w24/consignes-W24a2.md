# Lot W24a2 : les colonnes de l'écran d'origine qui manquent aux journaux des achats, des encaissements et des clôtures

Lis d'abord en entier `/tmp/claude-0/s/776445562285/scratchpad/etude-w20/etude-w24/consignes-W24a.md` : ses chemins (`EC`, `W`, `<maquette>`), ses interdits, « Pourquoi », « Chaque sorte de page », « Pour chaque page » et « Vérification » valent ici, avec le lot de capture `ECH-W24a2`, le dossier de travail `W/travail/W24a2/` et la liste de fin `W/travail/w24a2-a-commiter.txt`. Lis aussi `/tmp/claude-0/s/776445562285/scratchpad/etude-w20/consignes-w20.md` (captures, aspect). Ce lot ne crée aucune page : il corrige en place les pages de sa liste, refaites hier par le lot W24a, et seulement elles.

## Pourquoi

Le lot W24a a mis les journaux dans la carte du modèle, mais il a gardé les colonnes de la page modernisée sans ajouter celles du modèle qui leur manquaient. La décision de l'éditeur du 20/12/2026 demande les deux : la disposition du modèle, avec tout ce que la page modernisée avait en plus. L'éditeur l'a redit : « tu inclus tout, ce que tu as fait et ce qui manque de l'autre ». Les modèles sont déjà capturés : `W/travail/W24a/modele-achats.png` et `.html`, `modele-enc.*`, `modele-z.*` (compte `claire`, dossier 0633, onglet « Ventes et achats », vue « Journaux »).

Règles à lire : `/home/user/piliqiediteur/.claude/rules/cabinet-hors-des-etablissements.md` l. 23 (jusqu'au bout de la ligne : fenêtres d'une pièce, dont « les encaissements d'un mode et d'une journée » et « une clôture de caisse ») à l. 35.

## Ce qui change

**1. Journal des achats** (`images-module-14/R14.1-journal-achats.html`)
- Ajoute les deux colonnes du modèle : « N° du fournisseur » (numéro de la facture ou de l'avoir chez le fournisseur, en police à chasse fixe) et « Pièce jointe » (« Électronique » avec l'icône d'envoi, « Jointe » avec le trombone, « Manquante » en orange avec le triangle, comme le modèle).
- Ordre : Date, Pièce, Journal, Libellé, Nom sur la pièce, N° du fournisseur, HT, TVA, TTC, Pièce jointe. Le tableau défile dans sa carte ; à 390 il reste en fiches, avec ces deux champs.
- Valeurs : une facture d'achat ou un avoir d'un fournisseur prend un numéro du fournisseur inventé, court et plausible ; un rachat et une facture du dépôt-vente n'en ont pas (« — »), le document étant fait par l'établissement. « Pièce jointe » : « Manquante » pour la ligne dont la pastille dit déjà « Bon de rachat manquant » ou « Contrat de dépôt manquant » ; pour `F-2027-1011`, « Manquante », puisque sa fenêtre (`R14.1-fenetre-facture-d-achat-piece-manquante`) dit « Pièce jointe manquante » ; pour `F-2027-0988`, ce que dit sa fenêtre `R14.1-fenetre-facture-d-achat` (lis-la) ; les autres lignes « Jointe » ou « Électronique ». Lis chaque fenêtre qui s'ouvre depuis ce journal (liste ci-dessous) : la ligne ne dit jamais autre chose que sa fenêtre.

**2. Journal des encaissements** (`images-module-14/R14.1-journal-encaissements.html` et `images-module-23/R23.1-ventes-et-achats-encaissements-paiement-en-ligne.html`)
- Comme le modèle, une ligne par journée et par mode : Date, Mode de paiement, Paiements (nombre), Contre-passations (nombre), Montant, et le lien « Voir » à droite, qui ouvre la fenêtre des encaissements de ce mode et de cette journée.
- Garde de la page modernisée : la colonne « Journal » (code `CA-CB-LYN`…), les puces des modes au-dessus du tableau (avec « Paiement en ligne » sur la page R23.1), « Préparer le ZIP du mois », « Exporter », la ligne de total, la pagination.
- Chiffres : regroupe les lignes que la page montre par journée et par mode, sans en inventer : chaque ligne d'aujourd'hui (une pièce, un mode, un montant) devient la ligne de sa journée et de son mode, avec 1 paiement, 0 contre-passation et son montant (deux pièces de même journée et même mode s'additionnent). La ligne « Carte bancaire · 01/11/2027 · 1 paiement · 249,00 € » doit dire exactement ce que dit la fenêtre `R14.1-fenetre-encaissements`. La ligne de total garde « 158 encaissements » et « 46 820,10 € » ; ajoute la somme des contre-passations (0).
- Les numéros de pièce de ces lignes ne s'affichent plus dans le journal : ils sont dans la fenêtre. Écris `W/lots/W24a2-liens-pages-corrigees.json`, au format de `W/lots/W23e-liens-pages-corrigees.json` (`page`, `libelle`, `cible`) : sur chaque page refaite, le libellé « Voir » vers `14:R14.1-fenetre-encaissements`. Dans ton compte rendu, liste les entrées de `W23e-liens-pages-corrigees.json` dont le libellé n'est plus dans la page (ton `verifier.py` les excepte, et seulement elles).

**3. Journal des clôtures de caisse** (`images-module-14/R14.1-journal-clotures.html` et `images-module-23/R23.1-ventes-et-achats-clotures-paiement-en-ligne.html`)
- Ajoute les colonnes du modèle : « Ventes nettes TTC » (en gras), « Encaissé » et « Clôture » (« Clôturée par » et le vendeur, ou la puce « Automatique, à minuit »).
- Ordre : Date, Pièce, Établissement, Journal, Tickets, Ventes nettes TTC, Espèces, Carte bancaire (et Paiement en ligne sur la page R23.1), Encaissé, Clôture. La colonne « Total » d'aujourd'hui devient « Encaissé », avec les mêmes montants (somme des modes).
- Chiffres : « Ventes nettes TTC » égale l'encaissé de la journée sur chaque ligne (journées de tickets seuls, sans facture ni avoir). « Clôture » : prends les vendeurs de ces établissements dans `EC/donnees-fixes-des-images.md` ; s'il n'y en a pas, mets « Automatique, à minuit » partout.
- Ajoute la ligne de total du modèle sous le tableau : « Total · N clôtures » (N = nombre de lignes du mois, celui de l'onglet), avec la somme de chaque colonne de montant, quand toutes les clôtures du mois sont dans le tableau ; sinon, dis-le dans le compte rendu sans l'ajouter.
- La liste des tickets de la première clôture, sous le tableau, reste telle quelle.

**4. Les autres pages de W24a qui montrent l'un de ces tableaux** (`R14.1-case-close`, `R14.1-huit-cases-fermees`, `R14.1-cabinet-non-verifie`, `R14.1-societe-suspendue`) : regarde chacune ; si elle montre le tableau des achats, des encaissements ou des clôtures, applique-lui le même changement ; sinon, n'y touche pas.

**5. Les fonds des fenêtres** (`R14.1-fenetre-facture-d-achat`, `-facture-d-achat-piece-manquante`, `-fenetre-rachat`, `-piece-en-question` sur le journal des achats ; `R14.1-fenetre-encaissements` sur celui des encaissements) : leur fond reprend, octet pour octet, la vue refaite de sa page ; la fenêtre elle-même ne change pas.

## Bande

En tête de la liste de la bande de chaque page touchée, ajoute une ligne (la ligne de W24a reste) :
- page principale : `<li><b>Corrigé le 21/12/2026</b> · colonnes de l'écran d'origine ajoutées (…les colonnes de cette page…), en plus de celles de l'écran modernisé (cabinet-hors-des-etablissements.md l. 23).</li>`
- page de fond : `<li><b>Corrigé le 21/12/2026</b> · le fond reprend le journal refait avec les colonnes de l'écran d'origine ; la fenêtre ne change pas (cabinet-hors-des-etablissements.md l. 23).</li>`

## Vérification

Copie `W/travail/W24a/verifier.py` dans `W/travail/W24a2/` et adapte-le : copies `avant/` prises au début de ce lot, liste fermée de ce lot, et en plus : les en-têtes de chaque tableau refait dans l'ordre ci-dessus ; la ligne « Carte bancaire » du 01/11/2027 égale à la fenêtre (1 paiement, 249,00 €) ; chaque « Pièce jointe » cohérente avec la fenêtre de sa ligne ; « Encaissé » = somme des modes sur chaque ligne des clôtures ; les seuls libellés absents sont ceux que tu as listés. Il doit finir par « 0 problème ».

## Fin du lot

- Ajoute à la fin de `EC/donnees-fixes-des-images.md`, en une seule fois et en mode ajout (`open(..., 'a')`), une section « W24a2 · colonnes de l'écran d'origine dans les journaux » : numéros du fournisseur, états des pièces jointes, vendeurs des clôtures. Elle précise aussi la section W24a : le modèle a un total sur la page des clôtures ; dis si ce lot l'a ajouté.
- Liste des fichiers changés (pages, images, `donnees-fixes-des-images.md`, `W/lots/W24a2-liens-pages-corrigees.json` en chemin absolu) dans `W/travail/w24a2-a-commiter.txt`.

## Compte rendu

Court, en français simple : colonnes ajoutées page par page, chiffres et valeurs ajoutés, liens changés, résultat de `verifier.py`, ce que tu n'as pas pu faire.

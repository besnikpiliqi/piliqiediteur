# Lot W23b : deux pages d'essai, « Journaux » et « Mois par mois », à la disposition de l'écran d'origine, avec tous leurs ajouts

Lis d'abord en entier `/tmp/claude-0/s/776445562285/scratchpad/etude-w20/consignes-w20.md` : ses interdits, ses captures (commande `cap-lot.sh`, lot de capture `ECH-W23b`) et son aspect valent ici. Ce lot ne crée aucune page nouvelle : il corrige en place deux pages seulement, qui serviront d'exemple à l'éditeur avant que toutes les autres pages de ces vues suivent.

Chemins : `EC` = `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/`, `W` = `/tmp/claude-0/s/776445562285/scratchpad/etude-w20/`, `<maquette>` = `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/maquette`.

Ne touche à rien dans `EC/images-module-16/`, `EC/images-module-17/` (un autre lot y dessine), ni à aucune page de `EC/images-module-14/` hors des deux de ce lot (un autre lot redessine le « Suivi des pièces »). Ne fais aucun commit. Ne touche ni `.claude/`, ni `CLAUDE.md`, ni la maquette unique (lecture seule).

## Pourquoi

L'éditeur a comparé les vues « Journaux » et « Mois par mois » de l'écran d'origine (maquette unique, onglet « Ventes et achats » d'un dossier de l'espace du cabinet) aux écrans modernisés : l'origine est meilleure. Sa décision du 20/12/2026 : reprendre la disposition de l'origine, et l'améliorer de tout ce que l'écran modernisé y avait ajouté et de ce que les règles y changent, sans rien perdre ni de l'un ni de l'autre. Le choix « Exercice 2027 » avec ses mois (Janv. … Déc. « en cours ») lui plaît : il reste tel quel.

Lis `/home/user/piliqiediteur/.claude/rules/cabinet-hors-des-etablissements.md` l. 23 à 35 en entier (l. 23 jusqu'au bout de la ligne : elle décrit les trois vues), et la dernière ligne de `/home/user/piliqiediteur/.claude/rules/ecrans.md` (compteurs d'une liste). Cite « cabinet-hors-des-etablissements.md l. 23 ».

## L'écran d'origine

- Son code (lecture seule) est extrait dans `W/travail/W23/origine-journaux-et-mois.txt` (modèles A « Journaux » et B « Mois par mois », `tVentesAchats`, CSS d'origine). Les deux pages portent déjà ces classes dans leur `<style id="maquette">` (`cpt-card`, `cx-seg`, `cpt-ks`, `cpt-etabs-g`, `cpt-etab`, `cpt-mh`, `cpt-blks`, `cpt-blk`, `cpt-r`, `cpt-tvl`, `cpt-verif`, `cpt-num`…) : sers-t'en telles quelles. N'ajoute du CSS que pour ce que l'origine n'a pas, court, dans un `<style>` ajouté après celui de la page, aux variables de la page, clair et sombre.
- Ouvre la démonstration dans le navigateur, en lecture seule, comme `/tmp/claude-0/s/776445562285/scratchpad/correction-4/sonde-p19-dos.js` : `const { ouvrir } = require('<maquette>/tests/m1-outils')`, `ouvrir('<maquette>/piliqi-demo.html')`, `t.aller('claire', { v: 'dos', d: '<un dossier qui a des pièces>', t: 'vach' })`, puis la vue « Journaux » (onglet « Ventes ») et la vue « Mois par mois ». Enregistre pour chacune le `outerHTML` de la zone de la vue et une capture 1280 : `W/travail/W23b/origine-journaux.html`, `origine-journaux.png`, `origine-mois.html`, `origine-mois.png`. Scripts dans `W/travail/W23b/`, jamais dans la maquette.

## Page 1 : `EC/images-module-14/R14.1-journal-ventes.html` (Paul R., journal des ventes, novembre 2027)

Garde à l'identique, octet pour octet, tout ce qui vient avant le choix de l'exercice (barre du haut, menu, en-tête et onglets du dossier, ligne du rôle, encadré « Seulement les pièces comptables… », sélecteur « Journaux · Mois par mois · Suivi des pièces »). Garde le choix « Exercice 2027 » et ses mois, et les puces d'établissement s'il y en a. Puis, comme l'origine, une seule carte `cpt-card` qui contient :
1. les onglets des journaux dans un `cx-seg`, chacun avec son icône (reçu, camion, billets, calculatrice) et son nombre (`span.n`) : « Ventes », « Achats », « Encaissements », « Clôtures de caisse », avec les nombres que la page montre ; pas d'onglet « Avoirs » (les avoirs des clients sont dans « Ventes », ceux des fournisseurs dans « Achats » : l. 26) ;
2. la ligne de titre de l'origine : icône du journal, « Ventes · novembre 2027 », la bulle « i », le code du journal que la page montre (`VT`) ; à droite « Préparer le ZIP du mois » et « Exporter » (les mots de la page modernisée, que les règles demandent : l. 24 et l. 27), aux boutons de l'origine ;
3. le tableau de l'origine (même allure : en-têtes clairs, lignes fines, montants alignés à droite, TTC en gras, numéro de pièce en police à chasse fixe et couleur de lien) avec les colonnes de la page modernisée : Date, Pièce, Établissement (le lien en ouvre plusieurs), Journal, Libellé, Nom sur la pièce, HT, TVA, TTC ; les mêmes lignes, dans le même ordre ;
4. sous le tableau, ce que la page avait (total, « Afficher les … lignes suivantes », « Page 1 sur … »).

## Page 2 : `EC/images-module-14/R14.1-mois-par-mois.html` (Inès B., dossier 0633 Lebrun Mobile, novembre 2027)

Même règle pour le haut de la page, le choix de l'exercice et ses mois. Puis :
1. la ligne de titre de la page modernisée : icône, « Novembre 2027, tel que la société le compte », bulle « i », et à droite la bascule « Mois » (allumée) / « Exercice » ;
2. les chiffres du mois à la façon de l'origine (`cpt-ks`, une étiquette, un grand montant, une ligne dessous) : « Ventes HT », « TVA collectée » (avec ses taux dessous, comme la page), « Achats HT », « TVA déductible », « Écart de TVA » (« collectée moins déductible », avec la bulle « i » de l'origine), « Encaissé » (« tous modes »), puis les deux de la page modernisée : « Stock à la fin du mois » (« valeur d'achat ») et « Marge à 20 % » (« TVA sur la marge : … ») ;
3. une carte par établissement du lien, à la façon de l'origine (`cpt-etab` : icône, nom, ville et code, montant « HT vendus » ; blocs « Ventes » (factures, tickets sur n journées, avoirs clients, TVA collectée par taux), « Encaissements » (par mode), « Caisse » (clôtures sur n journées de vente), « Achats » (factures d'achat, avoirs fournisseur, TVA déductible), « À vérifier » (liste, ou « Rien à vérifier »)) ;
4. la phrase et les deux boutons de la page modernisée : « Voir l'état du stock à une date » et « Exporter » ;
5. le tableau « Mois par mois · exercice 2027 » de la page, tel quel (mêmes colonnes, mêmes chiffres), dans une carte de l'origine.

Chiffres : tous ceux que la page montre restent exactement. Ceux qu'il faut ajouter (TVA déductible, écart, encaissé, détail par établissement) se calculent pour tomber juste : « Achats HT » = celui de novembre du tableau ; l'écart = TVA collectée − TVA déductible ; la somme des cartes = les chiffres du mois ; les établissements de Lebrun Mobile et leurs codes se prennent dans les autres pages du dossier 0633 (`timeout 60 grep -l "Lebrun" EC/images-module-14/*.html EC/images-module-1d/*.html`). Ajoute à la fin de `EC/donnees-fixes-des-images.md` (ce fichier ne s'écrit qu'à la fin, jamais au milieu) une section « W23b · Mois par mois de 0633, novembre 2027 » qui liste chaque chiffre ajouté.

## Pour chaque page

- Copie d'abord la page dans `W/travail/W23b/avant/`, puis copie aussi ses quatre images actuelles (`<nom>-clair-1280.webp`, etc.) dans `W/travail/W23b/avant/`.
- Change la page par un script Python dans `W/travail/W23b/`.
- Garde son `<title>` et sa bande `<aside class="annotation">`. En tête de la bande, ajoute `<li><b>Corrigé le 20/12/2026</b> · disposition de l'écran d'origine reprise, avec tout ce que l'écran modernisé y avait ajouté et ce que les règles y changent (cabinet-hors-des-etablissements.md l. 23).</li>` ; change seulement, dans les autres lignes, les mots qui décrivent l'ancienne disposition.
- Aucune marque de travail à l'écran.
- Recapture ses quatre images par `cap-lot.sh ECH-W23b images-module-14 <nom>`. Aucune alerte « contraste ». À 390, rien ne déborde.
- Regarde toi-même la capture claire 1280 à côté de `origine-*.png` : même disposition, même allure.

## Vérification

`W/travail/W23b/verifier.py` : pour chaque page, `<title>` et HTML avant le choix de l'exercice identiques à la copie `avant/` (bande mise à part) ; tous les numéros de pièce et tous les montants de la copie `avant/` encore présents ; aucune marque de travail hors de la bande ; images plus récentes que la page. Il doit finir sans problème.

## Compte rendu

Court, en français : ce que tu as repris de l'origine, ce que tu as gardé de la page modernisée, chiffres ajoutés, résultat de `verifier.py`, ce que tu n'as pas pu faire.

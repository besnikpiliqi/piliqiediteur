# Règles et écrans des fonctions nouvelles (QL, option a)

L'étude des logiciels comparables (`/tmp/claude-0/s/776445562285/scratchpad/comparaison/logiciels/propositions.md` et `etude-fonctions.md`) propose onze fonctions nouvelles dont l'option a est « ajouter » : QL1, QL2, QL3, QL4, QL5, QL6, QL7, QL8, QL9, QL10 et QL16. Selon la décision de l'éditeur du 13/12/2026, l'option a s'applique sans réponse et s'écrit « décision de Claude, option recommandée ». Une réponse de l'éditeur la remplacera.

Tu prépares, sans rien écrire dans les règles ni dans la maquette :
1. les lignes de règles, prêtes à coller ;
2. la liste des écrans à dessiner ;
3. les lignes de données fixes qu'il faut.

Tu écris seulement dans `/tmp/claude-0/s/776445562285/scratchpad/comparaison/logiciels/regles/`. Tu ne fais aucun commit, tu ne lances aucun agent, tu ne touches ni aux règles, ni à la maquette, ni aux données fixes. Lance Python avec `python3 -I`.

## Lire d'abord

- `/home/user/piliqiediteur/CLAUDE.md`, en entier. Le protocole de rigueur et les rappels qui valent partout s'appliquent à chaque ligne :
  - l'isolation des établissements et des sociétés ;
  - les montants en centimes, calculés une seule fois, ligne par ligne ;
  - un jeton unique pour chaque émission ;
  - rien d'enregistré ne se recalcule ;
  - une erreur dite en alerte claire, en français ;
  - un geste qui ne change que l'affichage n'appelle jamais le serveur ;
  - aucune opération commerciale avant la validation de la société.
- Pour chaque fonction, le fichier de règles de son thème, **en entier**, avant d'écrire, ainsi que `ecrans.md`, `isolation-et-lectures.md` et `developpement.md`.
- La proposition de chaque QL dans `propositions.md`, avec sa fiche dans `etude-fonctions.md`.

## Les lignes de règles

Pour chaque QL, une ou plusieurs lignes, dans le style du fichier visé : courtes, claires, la décision seule, sans la discussion qui l'a amenée.
- Chaque ligne se termine par « (décision de Claude, option recommandée, 14/12/2026, QLn) ».
- Donne pour chaque ligne :
  - le fichier ;
  - l'endroit, c'est-à-dire le début exact de la ligne existante juste après laquelle elle se colle, ou « à la fin du fichier » ;
  - le texte exact.
- Aucune ligne existante ne se réécrit.
- Aucune ligne ne contredit une décision de l'éditeur. Si une proposition en contredit une, dis-le et ne l'écris pas.
- `societe-et-etablissements.md` et `cabinets.md` ne reçoivent rien. Si une ligne y irait, mets-la dans le fichier le plus proche du thème.
- Après tes ajouts, chaque fichier reste sous 40 000 caractères (`wc -m`). Calcule-le et donne le compte.
- Écris aussi, pour chaque nouvelle donnée gardée :
  - ce qu'elle lit et écrit ;
  - sa portée (établissement ou société) ;
  - les clés composées ;
  - ce que l'isolation impose.
  Ces points vont dans le fichier du thème ou dans `developpement.md`, selon l'usage des autres lignes.
- **Loi.** Pour QL6 (barème kilométrique) et pour toute fonction qui touche un montant, une mention ou une obligation :
  - lis la loi en vigueur sur Légifrance, le BOFiP ou impots.gouv.fr, et cite-la ;
  - un calcul que les règles ne tranchent pas (arrondi, cumul) se dit dans la ligne comme « décision de Claude, option recommandée », et tu le marques à soumettre à l'éditeur ;
  - pour QL8, vérifie la règle du seuil de revente à perte et celle des remises, dans `prix-et-tva.md`.

## Les écrans

Pour chaque QL, liste les écrans à dessiner :
- la partie et le dossier de la maquette (`/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/images-module-XX/`) ;
- le nom de la page nouvelle ;
- le compte qui regarde ;
- les états (vide, rempli, refus, téléphone) ;
- l'écran existant le plus proche, à prendre pour modèle (chemin exact) ;
- les lignes de règles à citer dans la bande.

Les pages existantes qui doivent changer, par exemple un menu ou un réglage qui gagne une entrée, se listent à part. Pour chacune, donne sa façon :
- `cabinet` ;
- `claude` ;
- `part`, si c'est un écran de la maquette unique, dont la correction va sur la page à part de `images-module-1d/` ;
- `copie`.

## Les données fixes

Les exemples des écrans suivent `.../en-cours/donnees-fixes-des-images.md`. Propose les lignes nouvelles qu'il faut :
- modèles répétés ;
- articles à déclinaisons ;
- commandes ;
- véhicule et barème ;
- seuil de fidélité ;
- etc.

Ne les numérote pas : un autre travail ajoute en ce moment ses propres lignes à la fin du fichier. Écris « à numéroter après celles du plan U ». Elles ne contredisent aucune ligne existante, et chaque nouveau numéro de document suit les séries des données fixes.

## Ce que tu rends

- `regles-proposees.md` : par fichier, les lignes avec leur endroit, et le compte de caractères après ajout.
- `ecrans.md` : les écrans nouveaux, puis les pages existantes à changer.
- `donnees-fixes.md`.
- `a-soumettre.md` : les calculs ou points de loi qui restent à trancher par l'éditeur.

Rends à la fin un compte rendu court, en français simple :
- le nombre de lignes par fichier ;
- le nombre d'écrans nouveaux et de pages à changer ;
- les points à soumettre ;
- ce qui reste douteux.

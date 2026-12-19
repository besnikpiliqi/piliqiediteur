# Réécriture des règles de PILIQI après la relecture (passe de consolidation)

Les règles de PILIQI (`/home/user/piliqiediteur/.claude/rules/`, un fichier par thème) vont servir à coder le logiciel, avec zéro erreur (décision de l'éditeur du 19/12/2026, `nouveau-piliqi.md`, dernière ligne). Cinq relecteurs les ont relues ; leurs points sont fusionnés dans `/tmp/claude-0/s/776445562285/scratchpad/audit-regles/synthese.json` (289 éléments) et expliqués dans `synthese.md` du même dossier. Jusqu'ici, une nouvelle décision s'ajoutait en fin de fichier et disait « remplace l. N » : une même règle se lit donc à deux endroits, et un développeur qui ne lit que l'ancienne ligne code faux. Cette passe réécrit chaque règle à sa place, une seule fois, à jour.

Tu as un groupe de fichiers (liste dans le message qui t'envoie). Tu ne touches qu'à eux. Six autres agents font les autres groupes en même temps.

## Ce que tu appliques

Pour chaque fichier de ton groupe, tous les éléments de `synthese.json` dont une cible (`ou[]`) vise ce fichier, si leur `classe` est :
- `option-a` : écris l'option a ;
- `loi-fausse` : écris le texte corrigé (section 4 de `synthese.md`) ;
- `editeur` : écris aussi l'option a (décision de l'éditeur du 13/12/2026 : sans réponse, l'option a s'applique aussitôt ; sa réponse plus tard la remplacera).

Les éléments `loi-a-relire` ne changent **rien** dans ton fichier : un autre agent les range dans un fichier à part.

Lis aussi `/tmp/claude-0/s/776445562285/scratchpad/audit-regles/points-hors-audit.md` : ses points H1 et H2 s'appliquent (option a) s'ils visent un fichier de ton groupe (H1 : `charges-et-tva.md` ; H2 : `documents-de-vente.md`).

Avant d'écrire, relis dans les rapports d'origine (`audit-regles/G1.md` à `G5.md`, numéros dans `points`) le point complet quand l'option a de la synthèse est un fragment (« début de l. N », « fin de l. N », quelques mots) : 156 lignes à remplacer n'ont qu'un morceau prêt ; tu écris la ligne entière à partir de `ligne_actuelle`, de `option_a` et du rapport. Vérifie chaque cible avant de l'écrire : la synthèse a pu se tromper de ligne (`ligne_actuelle` doit être la ligne que tu changes). Si une cible est fausse ou si deux éléments se contredisent sur la même ligne, choisis ce qui suit la règle la plus récente de l'éditeur et dis-le dans ton compte rendu.

## Comment tu réécris

1. Copie chaque fichier de ton groupe depuis `/home/user/piliqiediteur/.claude/rules/` (ou `/home/user/piliqiediteur/CLAUDE.md`, `/home/user/piliqiediteur/.claude/feuille-de-route.md`) vers `/tmp/claude-0/s/776445562285/scratchpad/consolidation/nouveau/<même nom>`, et ne travaille que sur la copie.
2. **Une règle, une place.** Une ligne remplacée (« remplace l. N », « précise … », ou une décision plus récente qui la contredit) est réécrite à la place de l'ancienne, avec le texte consolidé : la règle dit tout ce qui vaut aujourd'hui, sans renvoi « remplace ». La ligne qui faisait le remplacement disparaît, ou ne garde que ce qu'elle ajoute. Rien de ce qui vaut encore ne se perd : avant de supprimer une phrase, vérifie qu'elle est dite ailleurs ou qu'un élément de la synthèse la retire (`disparait`).
3. **Mentions de décision.** Garde la mention de qui a décidé et quand (« décision de l'éditeur du 15/12/2026 », « décision de Claude, option recommandée, 14/12/2026, QL6 ») de chaque règle gardée ; quand deux lignes se fondent, garde les deux mentions. Une ligne changée par cette passe porte en plus, à sa fin : « (décision de Claude, option recommandée, 19/12/2026, S0xx) » avec le numéro de l'élément ; pour un élément de classe `editeur` : « (décision de Claude, option recommandée, 19/12/2026, S0xx, question posée à l'éditeur) » ; pour une loi fausse corrigée : la source officielle relue (BOFiP ou impots.gouv.fr, paragraphe), sans mention de décision.
4. **Plus aucun numéro de ligne cité.** Toute citation `fichier.md l. N` (ou « l. N » d'un autre fichier, ou « lignes N à M ») dans tes fichiers devient `fichier.md, « ancre »`, où l'ancre est un court morceau exact (3 à 8 mots) de la règle visée : de préférence son étiquette en gras, le début de sa phrase ou le nom de sa section. Prends l'ancre dans la ligne visée telle qu'elle est aujourd'hui ; si cette ligne appartient à un autre groupe, choisis des mots qui ont peu de chances de changer (étiquette, nom). Une citation dans ton propre fichier : même règle (« ci-dessus, « ancre » »).
5. **Forme.** Garde le front matter (`---`, `paths:`) tel quel, la section `## …`, les puces et leur retrait. Une règle s'écrit courte et claire : la décision seule, sans la discussion qui l'a amenée (CLAUDE.md). Ne réécris pas une règle pour le style. Ne change rien qu'aucun élément ne vise, hors les citations (point 4).
6. **Taille.** Chaque fichier reste sous 40 000 caractères (`LC_ALL=C.UTF-8 wc -m`). Un fichier qui les dépasserait se partage en deux fichiers de thème, chacun avec son front matter `paths:` (reprends celui du fichier d'origine, ou plus étroit s'il le faut), et le second nommé d'après ce qu'il contient (par exemple `comptabilite-cloture-et-comptes-annuels.md`). La synthèse prévoit ce partage pour `comptabilite.md` et `prix-et-tva.md`. Donne dans ton compte rendu la ligne du tableau de `CLAUDE.md` pour chaque nouveau fichier (« Le lire avant tout travail sur… » | nom).
7. Lignes nouvelles (`ajouter`) : à leur place dans le thème (pas forcément à la fin).

## Ce que tu rends

Pour chaque fichier de ton groupe :
- `consolidation/nouveau/<fichier>` (et le fichier né d'un partage) ;
- `consolidation/journal/<fichier>.json`, qui dit le sort de **chaque** ancienne ligne, et l'origine de **chaque** nouvelle ligne :
```json
{"fichier": "x.md",
 "anciennes": [{"ligne": 12, "etat": "inchangée|réécrite|supprimée|déplacée", "nouvelle": "x.md:12" , "S": ["S001"], "disparait": "ce que la réécriture enlève, ou vide"}],
 "nouvelles_sans_ancienne": [{"nouvelle": "x.md:40", "S": ["S010"]}]}
```
  - `inchangée` : texte identique, octet pour octet (numéro de ligne libre) ;
  - `réécrite` : `S` donne les éléments appliqués ; pour une citation seulement, `"S": ["citation"]` ;
  - `supprimée` : `S` dit quel élément la retire, ou quelle ligne la remplace dans `nouvelle` ;
  - `déplacée` : texte identique, dans un autre fichier de ton groupe (`nouvelle` le dit) ;
  - `nouvelle` vaut `"fichier:ligne"` dans le nouveau fichier (ou `null` pour une ligne supprimée).
  Les lignes du front matter et les lignes vides comptent aussi.
- Vérifie que chaque JSON se charge (`python3 -I -c "import json; json.load(open(...))"`) et que les numéros de `nouvelle` tombent sur la bonne ligne.

## Ce que tu ne fais pas

- Tu n'écris rien dans `/home/user/piliqiediteur` (ni règles, ni CLAUDE.md, ni `.claude/`) ; tu ne commites rien ; tu n'écris que sous `/tmp/claude-0/s/776445562285/scratchpad/consolidation/`.
- Tu ne lis pas la maquette.
- Tu ne vas pas sur Internet, sauf pour relire une source officielle que cite un élément `loi-fausse` de ton groupe (lecture seule, rien sur PILIQI, son éditeur ni ce projet).
- Python toujours avec `python3 -I`.

## Compte rendu

En français simple, court : fichiers rendus et leur taille, nombre de lignes réécrites, supprimées, ajoutées, citations converties ; éléments appliqués ; éléments que tu n'as pas pu appliquer et pourquoi ; cibles fausses de la synthèse ; contradictions trouvées et ton choix ; lignes du tableau de `CLAUDE.md` pour les fichiers nés d'un partage ; ce qui t'a paru risqué.

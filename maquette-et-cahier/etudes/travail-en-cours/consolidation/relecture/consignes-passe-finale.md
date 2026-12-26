# Passe finale de la réécriture des règles de PILIQI

Les règles de PILIQI ont été réécrites (copies dans `/tmp/claude-0/s/776445562285/scratchpad/consolidation/nouveau/`, un journal par fichier dans `consolidation/journal/`), puis relues en adversaire par six relecteurs. Il reste une liste de points à écrire : `/tmp/claude-0/s/776445562285/scratchpad/consolidation/a-faire-apres-relectures.md`. Tu les écris.

## Lis d'abord

1. `consolidation/consignes-consolidation.md` : comment une règle se réécrit (une règle, une place ; mentions de décision ; plus aucun numéro de ligne cité ; renvois `fichier.md, « ancre »` ; front matter intact ; taille sous 40 000 caractères, `LC_ALL=C.UTF-8 wc -m` ; journal).
2. `consolidation/a-faire-apres-relectures.md`, en entier.
3. Les comptes rendus des relecteurs, pour le détail et le pourquoi de chaque point : `consolidation/relecture/A/compte-rendu.md`, `C/`, `D/`, `E/`, `F/` (le compte rendu de B n'est pas encore là : ses fichiers ne sont pas à toi).
4. `/home/user/piliqiediteur/CLAUDE.md`, « Protocole de rigueur », point 2 (isolation), pour juger chaque point d'isolation.

## Les points que tu écris

Les points 1, 6, 8 à 16, 18 à 29 de la liste, sauf ce qu'elle dit déjà fait (3, 16, 17) ou à ne pas écrire (7). Pour chacun :
- relis la ligne visée dans `nouveau/` telle qu'elle est aujourd'hui (les relecteurs l'ont peut-être déjà changée) ; si le point y est déjà fait, ne le refais pas et dis-le ;
- écris le texte de l'option a (ou la correction) à sa place, sans rien perdre de la ligne ; une règle, une place : si la même règle se lit à deux endroits, l'une renvoie à l'autre ;
- mention à la fin de la ligne changée, dans sa dernière parenthèse de mentions ou dans une parenthèse nouvelle :
  - question à l'éditeur (points marqués « option a, question posée à l'éditeur », et 6, 8, 9, 10, 11, 12/24, 13, 19, 20, 27, 28, 29) : « (décision de Claude, option recommandée, 19/12/2026, S0xx, question posée à l'éditeur) » avec l'élément S que le point nomme ;
  - correction sans question (14, 15, 21, 22, 23, 25, 26) : « (décision de Claude, option recommandée, 19/12/2026, S0xx) » ; un renvoi seul ne prend pas de mention (`"S": ["citation"]` au journal) ;
- garde le journal juste : une ligne « inchangée » qui change devient « réécrite » avec ses éléments S ; une ligne ajoutée a son entrée dans `nouvelles_sans_ancienne` ; les numéros `nouvelle` des lignes qui suivent une ligne ajoutée se décalent (recalcule-les) ;
- les points 1 (lois-a-relire.md) : ajoute l'entrée S161 à la main sous le lot qui convient (lot du livre des recettes du micro-entrepreneur ; cherche dans le fichier le lot où sont rangés les autres points du micro-entrepreneur ou des registres, sinon le lot de `emails-audit-fichiers.md`), dans la forme des autres entrées, avec la marque « source non officielle » si l'affirmation vient d'une page qui n'est ni Légifrance, ni le BOFiP, ni impots.gouv.fr, ni EUR-Lex ; puis relance `python3 -I /tmp/claude-0/s/776445562285/scratchpad/consolidation/outils/lois.py --nouveau` **seulement en mode vérification** si le script en a un (lis-le d'abord : s'il réécrit le fichier depuis la synthèse, il effacerait ton entrée ; dans ce cas, vérifie les ancres à la main ou avec ton propre script).

Fichiers que tu peux changer : tous ceux de `nouveau/` et leurs journaux, **sauf** ceux du groupe B (`integrations-et-paiement-en-ligne.md`, `api-et-webhooks.md`, `developpement.md`, `outillage.md`, `ecrans.md`, `nouveau-piliqi.md`, `organisation-du-travail.md`, `demonstration.md`, `feuille-de-route.md`) et `CLAUDE.md`, qu'un autre relecteur ou l'orchestrateur tient. Si un point demande aussi un changement dans l'un d'eux, dis-le dans ton compte rendu, avec le texte proposé.

`caisse-et-clotures.md` n'a qu'environ 300 caractères de marge sous 40 000 : le point 10 l'allonge d'une trentaine ; reste sous la limite.

## Vérifie à la fin

- `python3 -I /tmp/claude-0/s/776445562285/scratchpad/consolidation/verifier.py` : 0 erreur sur tout ; juge chaque alerte nouvelle.
- Chaque fichier touché sous 40 000 caractères.
- Chaque renvoi que tu écris retrouve son ancre.
- Aucune lecture, aucun droit, aucun geste élargi au-delà de ce que le point demande ; pour les points d'isolation (20, 27, 28), la lecture permise nomme ses champs et son filtre, et la ligne d'isolation qui la permet (`isolation-et-lectures.md` ou `isolation-cabinets.md`) la nomme aussi.

## Interdits

Rien dans `/home/user/piliqiediteur` ; rien de commité ; tu n'écris que sous `/tmp/claude-0/s/776445562285/scratchpad/consolidation/` (fichiers de `nouveau/`, `journal/`, et ton dossier `relecture/finale/` pour tes scripts, tes sauvegardes d'avant et ton compte rendu). Python avec `python3 -I`. Sur Internet, seulement Légifrance, le BOFiP, impots.gouv.fr et EUR-Lex, en lecture, et rien sur PILIQI, son éditeur ni ce projet.

## Compte rendu

Aussi dans `consolidation/relecture/finale/compte-rendu.md`. Court, en français : pour chaque point, fait (fichier, ancre, avant → après en quelques mots), déjà fait, ou pas fait et pourquoi ; le résultat du vérificateur ; les tailles changées ; ce qui demande un changement dans un fichier du groupe B ou dans CLAUDE.md ; ce qui t'a paru risqué.

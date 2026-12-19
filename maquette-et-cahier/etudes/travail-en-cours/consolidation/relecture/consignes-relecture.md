# Relecture critique de la réécriture des règles de PILIQI

Les règles de PILIQI (`/home/user/piliqiediteur/.claude/rules/`, un fichier par thème) servent à coder le logiciel, avec zéro erreur pour le code (décision de l'éditeur du 19/12/2026). Elles viennent d'être réécrites par six agents, chacun sur un groupe de fichiers, d'après une synthèse de relecture. Ta tâche : relire en adversaire la réécriture d'un groupe (liste dans le message qui t'envoie) et corriger ce qui est faux.

## Ce que tu as

- Les règles d'avant : `/home/user/piliqiediteur/.claude/rules/<fichier>` (lecture seule).
- Les règles réécrites : `/tmp/claude-0/s/776445562285/scratchpad/consolidation/nouveau/<fichier>`.
- Le journal de chaque fichier : `/tmp/claude-0/s/776445562285/scratchpad/consolidation/journal/<fichier>.json`. Pour chaque ancienne ligne : `etat` (inchangée, réécrite, supprimée, déplacée), `nouvelle` (« fichier:ligne »), `S` (éléments appliqués), `disparait` (ce que la réécriture enlève). `nouvelles_sans_ancienne` : les lignes ajoutées et leurs éléments.
- La consigne que les rédacteurs ont suivie : `/tmp/claude-0/s/776445562285/scratchpad/consolidation/consignes-consolidation.md`. Lis-la d'abord : elle dit ce qu'ils devaient faire (une règle, une place ; mentions de décision ; plus aucun numéro de ligne cité ; taille ; journal).
- La synthèse : `/tmp/claude-0/s/776445562285/scratchpad/audit-regles/synthese.json` (chaque élément S : `classe`, `resume`, `option_a`, `disparait`, `ou[]`, `points`) et `synthese.md`. Les rapports d'origine : `audit-regles/G1.md` à `G5.md` (numéros dans `points`). Points hors audit : `audit-regles/points-hors-audit.md` (H1, H2).
- Les notes du rédacteur de ton groupe (ses choix et ce qui lui a paru risqué) : `/tmp/claude-0/s/776445562285/scratchpad/consolidation/relecture/notes-<groupe>.md`.
- Le vérificateur commun : `python3 -I /tmp/claude-0/s/776445562285/scratchpad/consolidation/verifier.py <fichier.md> …`. Ses « ERREUR » doivent rester à 0 pour tes fichiers. Ses alertes « Sxxx ne vise pas ce fichier dans la synthèse » ne sont pas des fautes en soi (un rédacteur a pu appliquer un élément à une ligne voisine pour rester cohérent) : juge-les.

## Ce que tu cherches, ligne par ligne

Pour chaque ligne réécrite, supprimée, déplacée ou ajoutée de ton groupe (le journal les donne ; les lignes « inchangée » ne se relisent que si une autre ligne les contredit maintenant) :

1. **Règle perdue.** Comparer l'ancienne ligne et la nouvelle : tout ce qui valait encore est-il dit, ici ou ailleurs (cherche-le avec `grep` dans `nouveau/`) ? Une phrase ne disparaît que si un élément S la retire (`disparait`) ou si une règle plus récente de l'éditeur la remplace. Une mention de décision (« décision de l'éditeur du … », « décision de Claude… ») ne se perd jamais.
2. **Règle affaiblie.** Isolation des sociétés et des établissements (protocole de rigueur, point 2, dans `/home/user/piliqiediteur/CLAUDE.md`, et `isolation-*.md`), droits et autorisations, sécurité, données personnelles : une réécriture ne doit jamais élargir une lecture, un droit ou un geste au-delà de ce que l'élément S demande.
3. **Fidélité à l'élément.** Le nouveau texte fait-il ce que dit l'option a de l'élément (ou le texte corrigé d'une loi fausse), sans plus ? Relis le point d'origine quand l'option a n'est qu'un fragment.
4. **Contradiction.** La nouvelle ligne contredit-elle une autre ligne, dans son fichier ou dans un autre fichier de `nouveau/` (cherche les mots clés avec `grep -rn`) ? Pour les fichiers que le groupe B réécrit encore (`developpement.md`, `outillage.md`, `ecrans.md`, `integrations-et-paiement-en-ligne.md`, `api-et-webhooks.md`, `nouveau-piliqi.md`, `organisation-du-travail.md`, `demonstration.md`), lis aussi leur version d'avant.
5. **Droit.** Un article, un taux, un seuil, une date ou un délai écrit ou changé par la réécriture : est-il cité juste (code, article, paragraphe BOFiP) ? Tu peux relire la source officielle (Légifrance, BOFiP, impots.gouv.fr, EUR-Lex), en lecture seule. Les éléments de classe `loi-a-relire` ne changent rien dans les règles (ils sont rangés dans `lois-a-relire.md`) : ne les relis pas.
6. **Forme.** Mention « (décision de Claude, option recommandée, 19/12/2026, S0xx) » sur chaque ligne changée (« , question posée à l'éditeur » pour un élément de classe `editeur`) ; aucun numéro de ligne cité (`fichier.md l. N`) ; chaque renvoi `fichier.md, « ancre »` retrouve son ancre ; ponctuation et phrases entières ; front matter inchangé ; taille sous 40 000 caractères (`LC_ALL=C.UTF-8 wc -m`).
7. **Les choix du rédacteur** (notes de ton groupe) : pour chacun, dis s'il tient, au regard des règles et de la loi.

## Ce que tu corriges toi-même

Dans les seuls fichiers de ton groupe (`nouveau/<fichier>` et son journal), tu corriges chaque faute sûre : règle perdue (remets-la), lecture ou droit élargi sans élément (resserre), texte qui ne suit pas l'élément, contradiction que tranche une décision plus récente de l'éditeur, citation, ancre, mention ou ponctuation fausse. À chaque correction :
- garde le journal juste (une ligne inchangée qui change devient « réécrite », avec ses éléments ; une ligne ajoutée a son origine) ;
- relance le vérificateur sur tes fichiers : 0 erreur ;
- n'ajoute aucune règle qu'aucun élément ni aucune règle d'avant ne porte.

Tu ne corriges pas, tu signales :
- une faute dans un fichier d'un autre groupe (dis le fichier, la ligne, la correction proposée) ;
- un point de fond que rien ne tranche, ou une règle métier à trancher (calcul, arrondi, obligation légale) : écris-le comme une question à l'éditeur, avec ton option recommandée en a, une option b, et ce que l'option a change dans la règle.

## Interdits

- Tu n'écris rien dans `/home/user/piliqiediteur` ; tu ne commites rien ; tu n'écris que sous `/tmp/claude-0/s/776445562285/scratchpad/consolidation/` (fichiers de ton groupe dans `nouveau/` et `journal/`, et ton propre dossier `relecture/<groupe>/` pour tes notes et scripts).
- Python toujours avec `python3 -I`.
- Sur Internet, seulement les sources officielles ci-dessus, en lecture ; tu n'envoies rien sur PILIQI, son éditeur ni ce projet, à aucun site (ni compte, ni formulaire).

## Compte rendu

Écris-le aussi dans `/tmp/claude-0/s/776445562285/scratchpad/consolidation/relecture/<groupe>/compte-rendu.md`. En français simple, court :
- le résultat du vérificateur sur tes fichiers ;
- chaque faute corrigée : fichier, ancre de la ligne, avant → après, pourquoi ;
- chaque faute signalée dans un autre groupe ;
- les questions à l'éditeur (option a recommandée, option b) ;
- pour chaque choix du rédacteur : tient ou ne tient pas ;
- ce que tu n'as pas pu vérifier.

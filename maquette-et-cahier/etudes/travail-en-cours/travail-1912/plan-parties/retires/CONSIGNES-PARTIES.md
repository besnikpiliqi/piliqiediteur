# Finir le fichier d'une partie du plan de PILIQI

Chaque entrée de menu et chaque onglet de PILIQI est une partie, avec un fichier : `plan/<espace>/<partie>.md`. Un programme l'a écrit : boutons, écrans, tables, lots et règles. Il te reste, pour chaque bouton qui enregistre, à dire ce qu'il fait, les tables qu'il écrit et la ligne de sa règle. Les droits, les refus et les tests sont dans les règles : ne les recopie pas.

## Ce que tu lis

1. Le brouillon de la partie, puis les lignes de règles de sa liste « Règles » et, dans les fichiers communs qu'elle nomme, celles qui parlent de ses boutons (`/home/user/piliqiediteur/.claude/rules/`, `donnees/regles-par-partie.tsv` donne les lignes de chaque fichier commun). Les règles priment sur tout.
2. La ligne « Rôle » et les colonnes des tables de la partie (`tables/<table>.md`) ; `donnees/tables-canon.tsv` donne la liste des tables, `donnees/fonctions-de-la-base.md` les fonctions.
3. Une page de la maquette seulement quand un bouton ne se comprend pas sans elle (`/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/<page>.html`).

## Ce que tu écris, dans le tableau « Boutons qui enregistrent »

- *Ce qu'il fait* : le résultat, en une phrase courte. Un bouton qui ouvre d'abord une fenêtre de confirmation dit ce que la confirmation enregistre.
- *Tables écrites* : leurs noms exacts entre accents graves, les siennes et celles qu'il écrit par l'action d'une autre partie. « — » s'il n'en écrit aucune. Le journal d'audit et les jetons ne se citent pas : ils valent pour tous.
- *Règles* : la ou les lignes, `fichier.md:ligne`.
- Un bouton qui n'enregistre rien (il ferme, affiche, télécharge, ou ouvre un écran ou une fenêtre) sort du tableau et va dans une liste `### Sans effet`, juste sous le tableau, une ligne `- <libellé exact>` par bouton.
- Un même libellé qui fait deux choses différentes a deux lignes : `Enregistrer (tarif)`, `Enregistrer (hébergement)`.
- Une table de la partie que nul bouton n'écrit : une section `## Tâches`, sous le tableau, avec une ligne par table : ce qui l'écrit (tâche de la nuit, notification reçue, geste d'une autre partie nommée).
- La phrase sous le titre et « Boutons qui l'ouvrent » : corrige-les si une règle les contredit.
- Une règle qui demande un bouton absent des écrans, ou deux règles qui se contredisent : une ligne dans `## Points ouverts`, en fin de fichier avant `## Règles`.

## Forme

Français simple. Le fichier dit ce qui est, jamais ce qui a changé ni qui l'a demandé. Aucun prix. Ne touche ni aux autres sections, ni aux règles, ni aux tables, ni aux fichiers d'un autre lot. Ne lance que le contrôle ci-dessous, jamais `partie_brouillon.py` ni `fiches_parties.py`, et aucune commande git.

Écris vite : une partie après l'autre, par un petit script qui remplit ses lignes d'un coup, sans relire ce qui est déjà juste.

## Contrôle

`python3 -I outils/partie_controle.py <partie>…` depuis `/tmp/claude-0/s/776445562285/scratchpad/plan-parties`, jusqu'à 0 défaut. Une table ou une colonne qui manque se note dans `tables-demandes/lot-<lettre>.parties.tsv`, le fichier de ton lot (partie, table, colonne, besoin, règle).

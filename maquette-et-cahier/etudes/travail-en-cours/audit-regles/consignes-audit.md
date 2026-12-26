# Relecture des règles de PILIQI avant le code

Le logiciel PILIQI n'a pas encore de code. Il se code bientôt en suivant les règles de `/home/user/piliqiediteur/.claude/rules/` (un fichier par thème), le sommaire `/home/user/piliqiediteur/CLAUDE.md` et `/home/user/piliqiediteur/.claude/feuille-de-route.md`.

Décision de l'éditeur du 19/12/2026 (`nouveau-piliqi.md`, dernière ligne) : le zéro erreur vaut pour le code, pas pour la maquette ; quand une image de la maquette et une règle diffèrent, le code suit la règle. Le but de cette relecture : que le code puisse se faire sans aucun problème, sans qu'un développeur ait à deviner.

## Ce que tu fais

Tu lis **en entier** chaque fichier de ton groupe (liste dans le message qui t'envoie), ligne par ligne, puis tu cherches (grep) dans **tous** les autres fichiers de règles chaque notion de ton groupe qui y apparaît aussi, pour trouver les contradictions entre fichiers.

Tu relèves cinq sortes de points :

1. **Contradictions** : deux lignes (même fichier ou deux fichiers) qui disent des choses qu'un code ne peut pas suivre ensemble. Cite les deux (`fichier.md l. N`, avec la phrase exacte en court). Propose une résolution (option a recommandée, option b), avec la raison.
2. **Lignes remplacées** : une ligne qui dit « Elle remplace … l. N » ou « précise … », ou une décision plus récente qui en contredit une plus ancienne sans le dire. Pour chaque ligne remplacée, écris le texte consolidé qu'aurait la règle si on la réécrivait à sa place (une seule règle claire, sans renvoi « remplace »), et dis ce qui disparaît.
3. **Trous** : un cas que le code devra traiter et qu'aucune règle ne tranche (valeur, ordre, droit d'accès, état, cas limite, erreur, date, arrondi), alors qu'un développeur devrait deviner. Pose-le en question, avec une option a recommandée et une option b, et dis où la ligne irait (à la fin de quel fichier). Ne relève pas ce qui est un choix technique libre du développeur (nom de classe, structure de table), sauf s'il touche l'isolation, la sécurité, l'argent ou la loi.
4. **Loi** : chaque affirmation fiscale, comptable ou légale (TVA, taux, seuils, dates d'entrée en vigueur, mentions obligatoires, conservation, CGI, CIBS, BOFiP, Code de commerce, RGPD, facture électronique) : vérifie-la sur une source officielle (Légifrance, BOFiP, impots.gouv.fr, economie.gouv.fr, CNIL, URSSAF) et dis si elle est juste, à préciser ou fausse, avec l'adresse de la source lue et la date de la version. Si une source refuse la lecture, dis-le et prends une autre source officielle. Les lois publiées qui entrent en vigueur plus tard doivent être prévues à leur date (protocole 9 de CLAUDE.md).
5. **Texte qu'un code ne peut pas suivre** : phrase ambiguë, deux lectures possibles, renvoi vers une ligne qui ne dit pas ce qui est annoncé, numéro de ligne faux, mot non défini. Propose une réécriture.

## Ce que tu ne fais pas

- Tu n'écris rien dans `/home/user/piliqiediteur` (ni règles, ni CLAUDE.md, ni `.claude/`), tu ne commites rien.
- Tu ne lis pas la maquette (elle n'est pas la référence du code), sauf pour comprendre un mot.
- Sur Internet, tu lis seulement : tu n'envoies rien sur PILIQI, son éditeur ou ce projet à aucun site (aucun compte, aucun formulaire, aucune demande). Les recherches ne nomment que des textes de loi ou des notions générales.
- Tu ne relèves pas ce qui ne touche que la maquette (données d'exemple, images, bandes).
- Tu ne réécris pas une règle juste pour le style.

## Ce que tu rends

Un fichier `/tmp/claude-0/s/776445562285/scratchpad/audit-regles/<groupe>.md`, en français simple, avec cinq parties (1 à 5 ci-dessus). Chaque point a un numéro `<groupe>-<n>` (par exemple `G1-7`), ses renvois exacts, et, pour les parties 1, 3 et 5, une proposition prête à écrire (texte de la ligne de règle, option a). En tête, un résumé : nombre de points par partie, et les dix plus graves pour le code (argent, loi, isolation, sécurité d'abord).

Puis un compte rendu court : le chemin du fichier, les nombres, les dix points les plus graves en une ligne chacun.

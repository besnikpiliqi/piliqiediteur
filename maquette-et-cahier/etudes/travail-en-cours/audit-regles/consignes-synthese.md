# Synthèse de la relecture des règles (G1 à G5)

Cinq relecteurs ont relu les règles de PILIQI avant le code. Leurs rapports sont dans `/tmp/claude-0/s/776445562285/scratchpad/audit-regles/` : `G1.md` (ventes, 32 points), `G2.md` (caisse, comptabilité, TVA, 58), `G3.md` (société, comptes, abonnements, 110), `G4.md` (cabinets, isolation, 68), `G5.md` (développement, écrans, outillage, plan des lots, 70). Leur consigne commune est `consignes-audit.md` dans le même dossier : lis-la d'abord.

Les règles sont dans `/home/user/piliqiediteur/.claude/rules/` (un fichier par thème), avec le sommaire `/home/user/piliqiediteur/CLAUDE.md` et `/home/user/piliqiediteur/.claude/feuille-de-route.md`. Décision de l'éditeur du 19/12/2026 (`nouveau-piliqi.md`, dernière ligne) : le zéro erreur vaut pour le code ; quand une image de la maquette et une règle diffèrent, le code suit la règle.

## But

Faire **une seule liste sans doublon** de tout ce que les cinq rapports relèvent, triée pour qu'on puisse ensuite :
1. poser à l'éditeur les seules questions qui lui reviennent ;
2. écrire tout le reste dans les règles (option a), dans une passe qui réécrit à leur place les lignes remplacées ;
3. relire la loi qui n'a pas pu l'être.

## Ce que tu fais

1. Lis les cinq rapports en entier.
2. **Fusionne les doublons** : plusieurs groupes ont trouvé le même problème (par exemple les articles du CIBS cités sur les factures : G1-15, G3-75, G5-46 ; l'invitation « En attente » : G3-2 et G4-1 ; le compte Stripe par société : G5-15, G5-23 et d'autres). Un seul élément par problème, qui cite tous les points d'origine. Si deux groupes proposent deux options a différentes pour le même problème, choisis-en une, dis pourquoi, et garde l'autre en option b.
3. **Revérifie chaque numéro de ligne cité** contre le fichier tel qu'il est maintenant (`sed -n 'Np'`). Note `ok` ou la correction.
4. **Classe chaque élément** dans une seule de ces classes :
   - `editeur` : réservé à l'éditeur. C'est le cas quand l'option a :
     - reviendrait sur une décision datée de l'éditeur (« décision de l'éditeur du … ») — mais retirer une ligne périmée qui contredit une décision plus récente de l'éditeur (par exemple le refus de l'API et l'acceptation de Stripe du 15/12/2026) n'est que du rangement, classe `option-a` ;
     - toucherait ce qu'une règle réserve à l'éditeur (les versions des paquets : `outillage.md`, ligne « Paquets » ; le prix ou le contenu des formules ; un prestataire extérieur) ;
     - engagerait de l'argent ou un contrat de l'éditeur.
   - `loi-a-relire` : l'affirmation de loi n'a été lue sur **aucune source officielle** (Légifrance refusé, ou seule une source privée l'a donnée, comme G2-34 sur maxcompta.com ou G2-37 sur maire-info.com). On n'écrit aucune règle depuis une source privée. Donne le texte exact à relire (code, article, ou numéro du JO) et le lot qui en dépend.
   - `loi-fausse` : un relecteur a conclu « fausse » sur une source officielle, et la règle actuelle doit changer (par exemple G1-17, pain et riz des DOM ; G4-42 et G4-43, dates des résultats BIC, BNC et du solde de l'impôt sur les sociétés). **Relis toi-même la source officielle** (BOFiP, impots.gouv.fr, service-public.gouv.fr) et cite le paragraphe exact avec son adresse et sa date. Dis si tu confirmes ou non. Sans ta confirmation, l'élément passe en `loi-a-relire`.
   - `option-a` : tout le reste. L'option a s'écrira telle quelle.
5. **Repère ce qui touche les abonnements** (`abonnements.md`, `abonnements-formules.md`, les formules, les options, les factures de PILIQI) : un lot de dessin (AB4) attend que ces règles soient sûres. Liste-les à part, au début.
6. Pour chaque élément, dis **où il s'écrit** :
   - `remplacer l. N` : la ligne N est réécrite à sa place, avec le texte consolidé (cas des lignes remplacées : la règle dit tout, sans renvoi « remplace l. N ») ;
   - `supprimer l. N` : la ligne est périmée et rien ne la remplace (dis quelle ligne plus récente dit la règle) ;
   - `ajouter` : une ligne nouvelle, avec le fichier et la section où elle irait (pas forcément à la fin : la passe qui suit réécrit les fichiers).
   Les fichiers `societe-et-etablissements.md`, `cabinets.md`, `activites-et-limites.md` et `cabinet-hors-des-etablissements.md` peuvent recevoir des lignes : leur gel ne tenait qu'à la place, et la passe suivante la refera.
7. Mesure la taille de chaque fichier visé (`LC_ALL=C.UTF-8 wc -m`) et estime sa taille après tous ses éléments. Signale chaque fichier qui passerait 40 000 caractères.
8. **Plan des lots** : G5-11 et G5-24 disent que le plan des lots (dans le cahier, daté du 08/12/2026) n'est plus tenu et que des thèmes n'ont aucun lot. Fais la liste des thèmes des règles qu'aucun lot ne couvre, avec la règle qui les porte. Ne réécris pas le plan.

## Ce que tu ne fais pas

- Tu n'écris rien dans `/home/user/piliqiediteur`, tu ne commites rien.
- Tu ne lis pas la maquette.
- Sur Internet, tu lis seulement (BOFiP, impots.gouv.fr, service-public.gouv.fr, economie.gouv.fr, CNIL, URSSAF, Légifrance si elle répond) : tu n'envoies rien sur PILIQI, son éditeur ou ce projet à aucun site, aucun compte, aucun formulaire. Les recherches ne nomment que des textes de loi ou des notions générales.
- Tu ne réécris pas une règle pour le style.

## Ce que tu rends

1. `/tmp/claude-0/s/776445562285/scratchpad/audit-regles/synthese.json` : une liste d'objets, un par élément :
   `{"id": "S001", "points": ["G3-2", "G4-1"], "sorte": "contradiction|remplacee|trou|loi|texte", "classe": "editeur|loi-a-relire|loi-fausse|option-a", "abonnements": true|false, "fichiers": [{"fichier": "x.md", "lignes": [12, 40], "verif_lignes": "ok|corrigé : …"}], "resume": "une ou deux phrases simples", "option_a": "texte prêt à écrire (pour une ligne remplacée : le texte consolidé entier)", "disparait": "ce que le texte consolidé enlève (vide sinon)", "option_b": "…", "ou": [{"fichier": "x.md", "mode": "remplacer|supprimer|ajouter", "ligne": 12, "section": "…"}], "source_loi": "officielle|privee|non-lue|sans-objet", "loi_a_relire": "texte exact à relire et lot qui en dépend (vide sinon)", "gravite": "argent|loi|isolation|securite|autre"}`.
   Vérifie que le JSON se charge (`python3 -I -c "import json; json.load(open(...))"`).
2. `/tmp/claude-0/s/776445562285/scratchpad/audit-regles/synthese.md`, en français simple :
   - les nombres : points d'origine, éléments après fusion, par classe et par sorte ;
   - **les éléments qui touchent les abonnements** (à trancher avant AB4) ;
   - **les questions à l'éditeur** (classe `editeur`), chacune en langage simple, sans jargon, avec l'option a recommandée et l'option b, et ce que chacune change pour le code ;
   - les éléments `loi-fausse` confirmés ou non, avec la source relue ;
   - la liste `loi-a-relire`, rangée par lot ou thème ;
   - les fichiers qui passeraient 40 000 caractères ;
   - les thèmes sans lot ;
   - les numéros de ligne cités qui étaient faux.

Puis un compte rendu court : les chemins, les nombres, les questions à l'éditeur en une ligne chacune.

# Étude U : amener chaque contrôle de la maquette à zéro

Décision de l'éditeur du 14/12/2026 (`/home/user/piliqiediteur/.claude/rules/nouveau-piliqi.md`, lignes « zéro erreur ») : la maquette se corrige jusqu'à zéro erreur avant le code, données d'exemple comprises. Chaque contrôle couvre toutes les pages. Ton étude prépare le plan U, qui corrige toutes les erreurs que les contrôles trouvent et les restes du plan T.

Tu fais une étude, sans dessiner aucune page. Tu écris :
- dans `/tmp/claude-0/s/776445562285/scratchpad/etude-u/` ;
- dans `/tmp/claude-0/s/776445562285/scratchpad/controles/` (scripts des contrôles, `exceptions.json`, `LISEZMOI.md`, résultats) ;
- à la fin de `EC/donnees-fixes-des-images.md`, seulement par lignes ajoutées après la ligne 150 (voir « Phase A »).

Tu ne modifies aucune page HTML de la maquette, ni `m01.js`, ni rien sous `/home/user/piliqiediteur/`. Tu ne touches jamais `EC/site-public/` (un autre travail le redessine) : tu le contrôles seulement. Tu ne fais aucun commit et tu ne lances aucun agent. Lance Python avec `python3 -I`.

État de la maquette : le dépôt `/tmp/claude-0/s/776445562285/scratchpad/maquette`, HEAD `f521a7a1`. Ses pages sont celles de `0d41c96e` (plan T), plus `EC/site-public/`. EC = `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/`. Les fichiers `depart-*` et `essai-factures-recues/` ne comptent pas et ne changent jamais. Copie des données fixes avant toi : `etude-u/donnees-fixes.avant-U.md` (150 lignes).

## Lire d'abord

- Les contrôles : `/tmp/claude-0/s/776445562285/scratchpad/controles/LISEZMOI.md`, `conflits.md`, `exceptions.json`, `pages-suivies.json` (avec `groupes_de_copies` et `candidats_sans_preuve`), puis les résultats sur le commit du plan T : `controles/resultats/2026-12-14-T/` (`resume.md` et un fichier JSON par sorte). Au commit `0d41c96e`, il y a 623 erreurs : documents 18, personnes 5, dossiers 24, compteurs 43, calculs 0, ordre 46, états 355, identifiants 78, dates 54, plus 17 conflits du registre.
- Les restes du plan T : `/tmp/claude-0/s/776445562285/scratchpad/etude-t/restes-apres-t.md` (tout), et la section « Douteux, non vérifié » de `etude-t/plan.md`.
- Les plans déjà faits, pour ne pas les refaire : `etude-t/plan.md` et `plan.json`, `etude-s/plan.md`. Leurs questions QM76 à QM91 (`etude-s/questions.txt`, `etude-t/questions.txt`) : leur option a est appliquée (décision de Claude, option recommandée).
- Les règles, en entier, avant de citer : `/home/user/piliqiediteur/.claude/rules/`, au moins :
  - `ecrans.md` (l. 64 : « chaque état a une couleur et un mot ») ;
  - `nouveau-piliqi.md`, `documents-de-vente.md`, `devis.md`, `comptabilite.md`, `production-comptable-du-cabinet.md`, `cabinets.md`, `equipe-du-cabinet.md`, `missions-du-cabinet.md`, `societe-et-etablissements.md`, `paiements-et-avoirs.md`, `caisse-et-clotures.md`, `charges-et-tva.md`, `declaration-de-tva.md`, `tva-exigible-et-regimes.md`, `territoires-et-ventes-hors-de-france.md`, `echanges-cabinet-client.md`, `achats-et-stock.md`, `facture-electronique.md`, `hebergement-chantiers-location.md`, `catalogue.md` ;
  - tout autre fichier qu'un point touche.
  Cite toujours « fichier.md l. N », après avoir relu la ligne. Une ligne marquée comme décision de l'éditeur ne se contredit jamais. Ne tranche pas une question de droit que les règles ne tranchent pas : pose-la.
- Les données fixes : `EC/donnees-fixes-des-images.md` et `maquette-et-cahier/maquette/demo/fictif/m01.js` (gelé).
- Les consignes de dessin du plan T : `/tmp/claude-0/s/776445562285/scratchpad/etude-t/consignes-dessin-t.md`. Ton plan doit pouvoir être dessiné avec les mêmes consignes (lots U1, U2…).

## Phase A : une seule vérité avant tout changement de page

Le registre a 17 conflits. Sans eux réglés, les contrôles prennent la valeur la plus fréquente, qui peut être fausse (exemple : C15, MO ou ME pour Mobile Express). Règle chacun avant de planifier une page.

1. **Chaque conflit de `conflits.md`** se règle de l'une de deux façons :
   - une ligne ajoutée aux données fixes, à partir de la l. 151, sous la forme `- l. 151 : …` dans ton plan, puis écrite à la fin du fichier ;
   - une question à l'éditeur, numérotée à partir de QM92, dont l'option a est écrite tout de suite en ligne de données fixes (« décision de Claude, option recommandée »).

   Ne prends jamais une valeur parce qu'elle est la plus fréquente. Prends-la parce qu'une règle, une ligne de données fixes, `m01.js` ou le sens de l'écran la donne, et dis lequel.

2. **Les couleurs des états partagés** (« couleur (mot partagé) », 142 erreurs). Le critère : le mot veut-il dire la même chose pour l'utilisateur dans les deux parties ?
   - Si oui, c'est le même état, et il a une seule couleur dans tout PILIQI.
   - Si non, l'un des deux états change de mot.

   Écris `etude-u/etats-et-couleurs.md` : chaque mot d'état de la maquette, ce qu'il veut dire, sa couleur unique, les parties où il paraît, et le nouveau mot là où le sens diffère. Pose une question QM (option a = ce tableau). Le registre et `c-etats.py` doivent ensuite lire ce tableau comme source : chaque mot n'a plus qu'une couleur.

3. **Les lettres de l'avatar du sélecteur** (36 erreurs, conflit C15). Aucune règle ne fixe ces lettres. Écris une ligne de données fixes qui donne la règle de formation et les lettres de chaque société d'exemple.

4. **Les documents de 2026 de Rennes · Rénovation** (C16, et FAC-RRN-2026-000188, datée avant la validation du 08/01/2027).
   - Ne redate pas sans réfléchir. La page E8.4 montre une retenue « échue ». Une retenue d'une facture postérieure au 08/01/2027 peut-elle être échue au 03/12/2027 ? Lis la règle de la retenue de garantie (`hebergement-chantiers-location.md`) et dis-le.
   - Si l'écran a besoin d'une facture plus ancienne, règle-le par une ligne de données fixes, par exemple sur les dates de Mobile Express ou de Rennes. Elle doit toujours respecter « aucune opération commerciale réelle avant la validation de la société ».

5. **Mise à jour du registre.** `registre.py` doit lire tes nouvelles lignes. S'il ne sait pas les lire, apprends-le-lui : c'est une source de plus, pas un affaiblissement. Relance ensuite `python3 -I tout.py --date 2026-12-14-U0` (dossier de travail, sans `--commit`).
   - **Porte** : 0 conflit dans `conflits.md` avant la phase C.

## Phase B : chaque contrôle lit-il bien les pages ?

Pour chaque sorte et chaque genre d'erreur, ouvre au moins cinq pages HTML signalées (bande exclue) et regarde si l'erreur est vraie. Fais-le au moins pour :
- `compteurs` : pied, onglet, liste entière. Vérifie les listes en cartes, les lignes d'en-tête, les lignes de total et les lignes repliées.
- `ordre` : par exemple le journal d'audit E9.11. Une liste groupée, ou triée sur une autre colonne, n'est pas en désordre.
- `états`, genre « sans pastille » : un mot qui n'est pas un état, ou un état dit dans une phrase, n'est pas une erreur.
- `dates`, genre « fait passé après le jour des images » : un champ de saisie, une échéance à venir ou une date prévue n'est pas un fait passé.
- `identifiants` : le SIREN ou le SIRET d'un fournisseur ou d'un client qui n'est pas une société d'exemple.

Si un contrôle lit mal une page, corrige le contrôle et écris pourquoi dans une section « Journal des changements des contrôles » du `LISEZMOI.md` des contrôles. Ne change jamais un contrôle pour baisser son compte. Une exception (`exceptions.json`) ne s'ajoute que si une ligne de règle ou de données fixes la justifie, citée.

**Les 53 « faits passés » ne se règlent pas en les déclarant illustratifs.** Par défaut, la page se redate. Une ligne « illustratif » comme la l. 86 ne vaut que pour un écran qui existe pour montrer un état plus tard que le 03/12/2027 ; dis lequel et pourquoi.

**Le site public entre dans les contrôles.** Au moins `dates` et `identifiants` contrôlent `EC/site-public/`, et tout autre contrôle qui s'y applique. Pour chaque contrôle qui ne s'y applique pas, écris pourquoi dans le LISEZMOI. Compte ses erreurs à part, sous « site public ». Elles ne vont dans aucun lot U : le redessin du site les reprendra. Exemple déjà signalé : « Texte à jour au 14/12/2026 » à côté de « État au 03/12/2027 » sur SP12.

**Les 44 pages « -v2 » sans preuve.** Pour chaque paire, cherche une preuve de la version en vigueur : un LISEZMOI, `PARTIES-ET-ECRANS.md`, une page de revue ou une bande.
- Si tu en trouves une, propose une ligne de LISEZMOI qui dit « remplacée par … », avec la preuve citée.
- Sinon, les deux pages restent suivies et se corrigent toutes les deux.

Relance tout et donne les nouveaux comptes par contrôle. C'est la base du plan.

## Phase C : le plan U

Chaque erreur restante, et chaque point des restes du plan T, reçoit l'un des trois :
- **changement** de page(s), tranché par une règle (ligne citée) ou par les données fixes (« Données fixes ») ;
- **conforme**, avec pourquoi, seulement si le contrôle se trompe ; alors le contrôle se corrige (phase B), et l'erreur disparaît du compte ;
- **question** à l'éditeur (QM92 et suivantes), avec son option a recommandée, que les lots appliquent sans attendre.

But : après les lots, chaque contrôle est à 0.

### Copies

Un écran copié octet pour octet (`groupes_de_copies` de `pages-suivies.json`) se contrôle par sa source. Si seule la source change, la copie cesse d'être identique, redevient une page suivie et ramène les mêmes erreurs. Donc :
- pour chaque page source que tu changes, liste son groupe de copies ;
- mets dans le même lot, juste après elle, chaque copie avec le même changement d'écran (façon `copie`).

La bande d'une copie peut différer ; l'écran, jamais.

### Pages à part

Un écran venu de la maquette unique hors de l'espace du cabinet se corrige sur sa page à part de `images-module-1d/` (façon `part`). Les contrôles suivent déjà la page à part. Une erreur trouvée sur une page à part se corrige sur elle.

### Bandes

Une ligne de bande ne se réécrit jamais. Si elle est fausse ou cite mal, une ligne ajoutée à la fin de la bande dit ce qui vaut, en citant la vraie ligne de règle, ou « affichage seul, aucune règle ne change ».

### Porte de chaque lot

Écris `etude-u/verif/porte-lot.py`, à partir de `etude-t/verif/verif-lot.py` (base `0d41c96e`, plan `etude-u/plan.json`). Il fait les vérifications de `verif-lot.py` (texte d'avant absent, texte d'après présent, pages hors plan, etc.), puis :
- il lance `controles/tout.py` sur le dossier de travail ;
- il échoue si une erreur rattachée à une page du lot reste ;
- il échoue si le compte d'un contrôle monte, n'importe où, par rapport au compte d'avant le lot ;
- il échoue si un groupe de copies n'est plus identique.

Chaque changement du plan porte les identifiants des erreurs qu'il corrige (page, genre, texte), pour que la porte les retrouve.

## Ce que tu rends

- `plan.md`, en français simple et en phrases courtes, avec :
  - un résumé ;
  - la méthode ;
  - les phases A et B : conflits réglés, contrôles corrigés et pourquoi, nouveaux comptes ;
  - par point, ce qui est montré, ce qui change et la règle (ligne relue), ou « conforme », ou la question ;
  - « Lignes ajoutées aux données fixes » (l. 151 et suivantes, texte exact écrit) ;
  - les questions ;
  - « Douteux, non vérifié ».
- `questions.txt`, dans la forme de `etude-t/questions.txt` (`### QMnn · titre`, paragraphes, puis `- **a (décision de Claude, option recommandée)** : …`, `- **b** : …`), avec les numéros réels des lignes de données fixes.
- `plan.json`, dans la même forme que celui du plan T :
  - forme : `{"lots": {"U1": [{"page", "compte", "facon", "facon_texte", "points", "ids", "changements": [{"texte", "regles", "erreurs": [...]}], "lot"}]}, "nombre_de_pages", "changements"}` ;
  - lots de 35 pages au plus, aucune page dans deux lots ;
  - identifiants des changements : W01, W02… ;
  - chaque texte de changement commence par « Changé · », « Retiré · », « Ajout · » ou « Données fixes · » ;
  - le texte cité avant « → » doit être à l'écran de la page (bande exclue) : vérifie-le par script.
- `etats-et-couleurs.md`.
- `verif/porte-lot.py`, essayé sur le dossier de travail avant tout lot : il doit passer pour les pages hors lot et échouer pour un lot pas encore dessiné.
- Dans `controles/` : les contrôles corrigés, le LISEZMOI à jour (journal des changements, site public, pourquoi chaque contrôle s'applique ou non au site), et les résultats `resultats/2026-12-14-U0/`.

Rends à la fin un compte rendu court, en français simple :
- les comptes par contrôle, avant et après les phases A et B ;
- les conflits réglés et comment ;
- les contrôles corrigés et pourquoi ;
- le nombre de pages et de lots ;
- les questions ;
- les erreurs du site public ;
- ce qui reste douteux.

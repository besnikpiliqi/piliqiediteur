# Plan de PILIQI par partie : consignes communes

Décision de l'éditeur (`.claude/rules/organisation-du-travail.md`, « Plan de PILIQI par partie ») : avant le code, PILIQI a son plan de A à Z, **une partie par bouton**. Chaque entrée de menu et chaque onglet d'un espace est une partie. Par exemple, chacun des onglets du dossier dans l'espace du cabinet est une partie : Synthèse, Fiche, Pièces, Ventes et achats, Charges, Banque, Écritures, Comptes, TVA, Contrôles, Paie et DSN, Juridique, Conseil et IS, Mission, Échanges. Chaque partie a son fichier, que le code suivra comme sa fiche, sans rien chercher ailleurs que dans ce fichier et dans les fichiers communs qu'il nomme.

Ces consignes valent pour tous les agents de ce travail. **Aucun code de PILIQI ne s'écrit** : on écrit le plan. Chaque forme fixée ici est contrôlée par `outils/assembler.py` (la porte) ou `outils/fusionner_propositions.py` (la fusion) ; le code du contrôle est donné entre crochets, comme il paraît dans la porte.

## Chemins

| Nom | Chemin |
|---|---|
| Règles actuelles, qui font foi | `/home/user/piliqiediteur/.claude/rules/` (55 fichiers, dont `laravel-boost/laravel-boost.md`) et `/home/user/piliqiediteur/CLAUDE.md` |
| Travail du plan (seul endroit où écrire) | `/tmp/claude-0/s/776445562285/scratchpad/plan-parties/` |
| Maquette (écrans) | `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/images-module-*/` (pages `.html` et images `.webp`) |
| Cahier | `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/cahier/` : `1-cahier-des-charges.md`, `2-base-de-donnees/` (un fichier par table), `5-plan-de-construction.md` (lots L01 à L110, arborescence 2.4, ordre 3.1), `8-reprise-du-code-existant/` |
| Maquette cliquable | `/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/` (`parties/NN/inventaire.json`, `decisions.json`, `parties/_global.json`) |
| Étude précédente | `/tmp/claude-0/s/776445562285/scratchpad/historique/parties/` (`proposition.md`, `ecrans-par-partie.tsv`, `boutons-par-ecran.tsv`) |
| Lignes de règles à jour, avec la partie de l'étude | `plan-parties/donnees/lignes-regles.tsv` (colonnes `id`, `fichier`, `ligne`, `partie_etude`, `etat`, `texte`) |
| Registres communs, écrits par la fusion seule | `plan-parties/donnees/noms-partages.tsv`, `tables-proposees.tsv`, `index-demandes.tsv`, `colonnes-demandees.tsv` |
| Données fixes de la porte | `plan-parties/donnees/contrats-communs.tsv`, `termes-retires.tsv`, `decisions-annoncees.tsv` |

## Interdits

- N'écrire **que** dans `plan-parties/`. Ne jamais toucher `/home/user/piliqiediteur/` (ni `.claude/`, ni `CLAUDE.md`), la maquette, le cahier ni la maquette cliquable.
- **Ne jamais réécrire une règle.** Une ligne de règle se range par son `id` (`fichier.md:ligne`), et un script la recopie telle quelle. Seule exception : un renvoi devenu faux après le rangement (« ci-dessus », « voir « X » », « (`fichier.md`) »). Il se corrige par une entrée de `reecritures` qui donne l'`id`, le texte exact avant et après, et ne change que le renvoi.
- Une ligne de règle va dans **une seule** partie ou un seul fichier commun. Ses sous-points (lignes plus indentées qui la suivent) restent avec elle, sauf dans trois cas que la porte accepte : la ligne mère est un titre (liste `meres_titres` de `decoupage/autres.json`), chaque sous-point allant à sa partie ; la ligne mère est dans un fichier commun que la partie du sous-point nomme ; la ligne mère est notée dans `meres_en_renvoi` de la partie du sous-point, et l'assembleur la recopie alors en tête du bloc, car le fichier d'une partie remplace les fichiers de thème.
- Une partie n'écrit jamais les registres communs : elle propose (`.noms.tsv`, `.tables-proposees.json`) et la fusion écrit.
- Une partie ne réécrit jamais les conventions de la base (niveaux, colonnes d'auteur, instants, modèle de politique, rôles et droits) : elles sont dans `commun/tables-de-la-base` et `commun/securite-de-la-base`, que la partie cite ; une section « Règles communes » dans une partie est refusée [C24].
- Une politique `<t>_fn_recherche_lecture … USING (true)` ne sert qu'à la fonction de recherche de sa table (`commun/tables-de-la-base`, section 9, point « recherche ») : la fiche d'une telle table dit que chaque autre fonction du rôle des migrations qui la lit filtre elle-même par le contexte, les politiques permissives s'additionnant ; le contrôle V02 refuse `USING (true)` et `WITH CHECK (true)` sous tout autre nom.
- Aucun terme retiré des règles (`donnees/termes-retires.tsv`, par exemple « Je vends moi-même ici ») ne s'écrit dans une partie [C22].
- Aucune donnée personnelle réelle, aucune adresse e-mail, aucun appel à un site extérieur au sujet de PILIQI, de son éditeur ou du projet.
- Aucun identifiant de modèle dans un fichier.
- Chaque script se lance par `python3 -I -B` : `-B` n'écrit aucun cache de Python, ni dans le plan ni hors de lui (un outil qui importe un module hors du plan fixe aussi `sys.dont_write_bytecode` avant l'import).

## Ordre de lancement

1. Les décisions de l'éditeur déjà annoncées (`donnees/decisions-annoncees.tsv`, aujourd'hui W30) s'écrivent dans les règles avant les parties qui les touchent ; tant qu'une ne l'est pas, chaque partie qui en parle a son point « Décision annoncée » en section 9 [C23].
2. `commun/tables-de-la-base` (plan de chaque table, niveaux, clés, colonnes, index ; les trois annexes, les noms de la base et leurs points ouverts) et `commun/securite-de-la-base` (sécurité au niveau des lignes, rôles et droits, déclencheurs, création des tables, tests, modèles) s'écrivent avant toute autre partie, et chaque partie les suit tous deux (« À lire aussi »). Le découpage ne leur donne aucun lot : leur section 8 dit « Lot de la partie : aucun », et chaque fonction de la base que fournit `commun/tables-de-la-base` (gardes, jour de l'établissement, fuseau du territoire, recherche sans casse ni accents) a, dans son `.noms.tsv`, le lot de socle qui la crée.
3. La fusion des parties déjà écrites passe et ses conflits se règlent, puis ces parties se réalignent et passent la porte à 0 problème ; ensuite seulement, les autres parties. Un conflit que seul le réalignement de sa partie propriétaire règle (fiche d'une table qu'elle doit écrire, signature fixée à recopier) se règle par ce réalignement, la fusion à blanc puis avec `--ecrire` venant juste après lui, avant toute autre partie. Tant que la fusion n'a jamais pu s'écrire, la porte d'une partie propriétaire de tables dit C25 « registre absent » ; pour un essai, la fusion s'écrit dans un dossier (`--ecrire-dans DIR`) et la porte lit ce dossier (`--donnees-de DIR`).
4. Pour chaque partie : l'agent écrit `sortie/` ; Claude lance la fusion à blanc, puis avec `--ecrire`, qui n'écrit rien tant qu'il reste un conflit ; puis la porte, qui doit dire 0 problème ; puis la relecture. Une partie qui prend un nom ou une table d'une autre partie déjà écrite reprend ce que celle-ci a fixé, mot pour mot.

## Ce qu'est une partie

- Précision de l'éditeur : « bouton » veut dire ce que le bouton ouvre. Un bouton appelle un écran, et l'écran affiche les données de ce qu'il montre ; par exemple, l'onglet « Charges » du dossier affiche son écran avec les charges de la société cliente. Une partie, c'est donc : le ou les boutons qui l'ouvrent → l'écran ou les écrans qu'ils affichent → les données que ces écrans montrent (tables et colonnes, lien qui permet de les lire) → ce que fait chaque bouton de ces écrans.
- Une partie, c'est **un bouton** : une entrée de menu d'un espace (établissement, société, cabinet, éditeur), un onglet d'un espace (les onglets du dossier, les étapes de « Nouveau dossier »), une page hors menu (inscription, connexion, profil, lien public d'un devis), ou une page du site public.
- Deux boutons qui ouvrent **les mêmes données**, avec le même écran ou la même vue, forment une seule partie : l'entrée « Juridique » du menu du cabinet et l'onglet « Juridique » du dossier, ou « Messagerie » et l'onglet « Échanges ». Le fichier nomme alors tous ses boutons.
- Deux boutons qui ouvrent des données différentes sont deux parties, même si l'étude précédente les réunissait : « Charges » et « TVA », ou « Écritures » et « Comptes ».
- Un sous-onglet à l'intérieur d'un écran (« Reçues » dans « Factures d'achat », « Balance » dans « Comptes ») appartient à la partie de son écran.
- Un même écran montré dans deux espaces appartient à **une** partie, qui décrit ses deux vues et les droits de chacune. Par exemple, la TVA de la société et l'onglet « TVA » du dossier forment une seule partie. L'autre espace la nomme comme un bouton qui l'ouvre.
- Une règle qui vaut pour plusieurs parties va dans un **fichier commun** (`commun/…`) : isolation, calcul des ventes, demandes répétées, conservation, écrans et gestes, e-mails et journal d'audit, vitesse et tables de totaux, outillage, organisation.

## Le fichier d'une partie

Chemin final : `.claude/rules/<espace>/<partie>.md`. Pendant le travail : `plan-parties/sortie/<espace>/<partie>.md`. Les espaces sont `acces`, `etablissement`, `societe`, `cabinet`, `editeur`, `site-public` et `commun`.

À côté du fichier, l'agent écrit : `<partie>.regles.json` (rangement des règles), `<partie>.noms.tsv` (noms partagés), `<partie>.tables-proposees.json` (tables et colonnes proposées, s'il y en a) et ses annexes. Les fichiers de travail `<partie>.relecture.*` et `<partie>.corrections.md`, `<partie>.corrections-N.md` restent dans `sortie/` et ne s'assemblent pas ; tout autre fichier pointé (`<partie>.<autre>.md`) est ignoré par l'assembleur, qui le dit.

### Commit des règles

Sous le titre, la ligne `Règles au commit : `<sha>`.`, où `<sha>` est le commit des règles contre lequel la partie a été écrite (`git -C /home/user/piliqiediteur log -1 --format=%h -- .claude/rules`) [C10]. La porte lit chaque règle citée à ce commit, et liste celles qui ont changé, bougé ou disparu depuis, ainsi que les règles de la partie elle-même qui ont changé : chacune se relit, la partie se corrige s'il le faut, et le commit noté se met à jour [C13].

### Citations

- Une seule forme : l'identifiant de la règle, fichier.md:N (par exemple comptes-et-equipe.md:33), tel quel, jamais entre accents graves (décision de Claude) ; pour un fichier du cahier, cahier/2/<table>.md:N. Deux lignes se citent par deux identifiants, jamais par une plage ni par `:N` seul ; un fichier de thème ne se nomme jamais sans sa ligne [C11].
- La ligne citée existe et n'est pas vide au commit noté [C12].
- `assembler.py --citations-en-blocs` réécrit chaque identifiant en « `<partie>.md`, « <bloc> » » (ou « section 2, « <bloc> » » dans la partie qui porte la ligne), d'après le `.regles.json` de la partie qui range la ligne ; ce qu'il ne peut pas réécrire, il le liste, un identifiant entre accents graves compris (forme refusée [C11]).
- Les fichiers du plan (`commun/<x>.md`, `<partie>.donnees.md`) se nomment par leur chemin, sans ligne.

### Taille et annexes

- Chaque fichier sous 40 000 caractères, comptés avec `python3` (`len(texte)`) ; le fichier principal, une fois assemblé avec ses règles recopiées, et chaque annexe visent **34 500** au plus, soit 36 000 moins une marge de 1 500 pour les règles qui changeront [C04]. Quand les règles seules dépassent la cible, rien ne peut aller en annexe : la porte le dit, et la partie se partage en deux dans le découpage.
- Au-delà, des annexes se mettent à côté, dans un plan fixé [C05, C27] :
  - `<partie>.donnees.md` : les fiches des tables de la partie, puis les tables d'autres parties (lues, écrites) ;
  - `<partie>.donnees-N.md` : les index et les lectures, avec leur EXPLAIN, puis les tests des actions, de la base et de la concurrence (`tests/Feature`, `tests/Unit`) ; une fiche qui ne tient plus dans `.donnees` y va aussi ;
  - `<partie>.ecrans.md` : les écrans, leurs boutons et les droits ;
  - `<partie>.ecrans-N.md` : la suite des écrans, puis les tests en navigateur (`tests/Browser`).
- Une annexe `.ecrans*` ne porte aucun test du serveur, une annexe `.donnees*` aucun test en navigateur : chaque annexe ne se charge qu'avec le code qu'elle décrit.
- Le fichier principal garde tous les `paths` de la partie et nomme toutes ses annexes ; chaque annexe n'a que les siens : une annexe `.donnees*`, la migration (`database/migrations/*_create_<table>_table.php`), le modèle (`app/Domain/<Domaine>/Models/<Modèle>.php`, `cahier/5` § 2.4) et les tests (`tests/Feature/…`, `tests/Unit/…`) de chaque table dont elle porte la fiche ; une annexe `.ecrans*`, les ressources et pages Filament (`app/Filament/…`), les vues (`resources/views/…`) et les tests en navigateur (`tests/Browser/…`). **`outils/assembler.py` écrit lui-même ces en-têtes** : celui du fichier principal recopie les `paths` du découpage (`donnees/parties.json`), ceux des annexes s'en tirent avec les fiches qu'elles portent ; l'agent n'écrit pas d'en-tête aux annexes [C03, C05].
- Il écrit aussi la ligne « À lire aussi » : chaque fichier commun de la partie (`communs` du découpage), une fois, avec la courte parenthèse que l'agent lui a mise ; un commun que la partie ne suit pas est un problème, à régler dans le découpage [C03].
- Chaque fiche de table a son titre `### <table>` (suivi au besoin de « (proposée) ») et sa ligne `- Modèle : `<Modèle>`, <trait>, `$fillable` …` ; chaque table de la partie a une fiche et une seule, dans le fichier principal ou une annexe `.donnees*` [C06].

### Ordre des sections

Même vide, une section reste, avec « Aucun. » (ou « Aucune. ») et la raison [C09].

```
---
paths:
  - "<chemins du code de la partie, d'après cahier/5 § 2.4 : app/Domain/<Domaine>/**, app/Filament/<Panneau>/…, database/migrations/*_create_<table>_table.php, tests/**/<Partie>*>"
---
# <Nom de la partie> · <espace>

Règles au commit : `<sha>`.

<Une ou deux phrases : à quoi sert la partie, qui l'ouvre.>

À lire aussi : `commun/<fichier>.md` (<parenthèse>), … (chaque fichier commun dont la partie suit les règles)

## 1. Boutons qui ouvrent la partie
<Chaque entrée de menu ou onglet, son espace, les comptes et rôles qui le voient, la route.>

## 2. Règles
<!-- RÈGLES -->
<L'agent n'écrit aucune règle ici : il laisse la seule marque `<!-- RÈGLES -->` et écrit à côté `<nom>.regles.json`, une liste `[{"sous_titre": "…", "ids": ["fichier.md:ligne", …]}, …]` qui range sous des sous-titres par sujet **toutes** les lignes de la partie (`donnees/regles-par-partie.tsv`), chacune une fois, chaque sous-puce après sa ligne mère. `outils/assembler.py` remplace la marque par les lignes recopiées telles quelles et contrôle qu'aucune ne manque ni ne vient d'une autre partie [C01, C02].>

## 3. Écrans
<Pour chaque écran de la galerie (code et titre) : sa page et son image, qui le voit, ses états (pages jumelles, fenêtres) ; puis un tableau de **tous** ses boutons : libellé, ce qu'il fait (affiche sur place, ou mène à tel écran de telle partie), droit demandé, enregistrement fait (table et colonnes), jeton unique s'il est dans la liste de `demandes-repetees.md`, ligne au journal d'audit. Un bouton que la maquette laisse sans écran dit ce que le code fera.
Chaque geste qui écrit a ses étapes numérotées (« 1. », « 2. »…), dans l'ordre de la transaction ; chaque étape nomme entre accents graves l'action, la garde ou la fonction qu'elle appelle. Chaque écriture d'une table d'une autre partie est une étape [C16]. Chaque garde de règle (relecture de la fiche et du propriétaire avant toute autre écriture, fonction prise ce jour-là, lien du cabinet, chaîne signée de la caisse) a son étape et son test de concurrence qui la nomme [C16].>

## 4. Données
### Tables de la partie
<Pour chaque table dont la partie est propriétaire, sa **fiche de création**, complète, dans l'ordre que fixe `tables-de-la-base.md` (« Le plan de chaque table ») : nom, niveau, partie propriétaire, migration existante reprise (`database/migrations/…`) et fichier de `cahier/2` repris, ou « nouvelle » avec sa source, et rang de création ; un tableau des colonnes (nom, type PostgreSQL, nul, défaut, contrainte de contrôle, sens, règle, « formulaire » ou « action seule ») ; clé primaire, uuid (`uuidv7()`), unicités de la portée et métier, clés étrangères composées en `ON DELETE RESTRICT` ; contraintes de contrôle et déclencheurs nommés, avec ce que chacun refuse ; index (colonnes, sorte, et l'écran, la recherche ou la clé qui le justifie) ; politique de sécurité au niveau des lignes (`USING`, `WITH CHECK`, lectures permises hors portée) ; droits du rôle de PILIQI (ajout seul ou non) ; ce qui se fige ; conservation et effacements ; modèle, trait, `$fillable` ; requêtes SQL de `app:verifier-isolation` ; tests de la table. Partir de ce que `cahier/2` et la migration existante disent déjà et compléter ce qui manque (index, sécurité au niveau des lignes, droits, contraintes de contrôle, rang de création), sans rien changer d'une décision. Les conventions communes se citent (`commun/tables-de-la-base`), jamais ne se réécrivent ; chaque instant est un `timestamptz(N)` avec sa précision [C24].>
### Tables d'autres parties
#### Tables lues
<Les tables sont strictement séparées (décision de l'éditeur, organisation-du-travail.md:54). Un tableau `| Table | Partie propriétaire | Colonnes lues | Lecture permise | Index |` : chaque colonne lue entre accents graves, avec le nom exact de la fiche de sa partie (ou de `cahier/2` tant qu'elle n'est pas écrite) [C26] ; la lecture permise qui l'autorise, citée par son identifiant (isolation-et-lectures.md:N, isolation-cabinets.md:N, isolation-espace-de-la-societe.md:N, vitesse-et-tables-de-totaux.md:N) ; l'index ou l'unicité lus, cités comme la fiche du propriétaire les écrit (`` `nom (colonnes)` `` ou « unicité (colonnes) », mêmes colonnes dans le même ordre) [fusion, C25]. Sans lecture permise, la lecture est interdite et va en section 9. « Aucune. » sinon.>
#### Tables écrites
<Un tableau `| Table | Partie propriétaire | Action appelée | Étapes |` : la table, sa partie propriétaire (celle de `donnees/tables-par-partie.tsv`, où une table technique a la sienne entre parenthèses, « technique (acces/connexion) », ou celle du registre des tables proposées), l'action de cette partie qui l'écrit, entre accents graves, et les numéros des étapes de la section 3 qui l'appellent, précédés du geste quand la section 3 en numérote plusieurs (« Reconnaître 3 ; Retirer 4 »). L'action d'écriture d'une table appartient toujours à la partie propriétaire de la table ; jamais une écriture directe [C14, C15, C16]. Une table de niveau « Cabinet » ne s'écrit que depuis une partie du cabinet, sauf la ligne du cabinet que le client écrit (`client_societe_id`) [C17]. « Aucune. » sinon.>
### Noms partagés
<La liste, une ligne par nom : `- `Nom` · sorte · fourni` pour ce que la partie tient, `- `Nom` · sorte · pris à <partie>` pour ce qu'elle appelle (voir « Noms partagés » plus bas). « Aucun. » si la partie n'en a pas [C07].>
### Champs des écrans
<Pour chaque écran, chaque liste, tri proposé, filtre, recherche, compteur et fiche ouverte → l'index qu'il lit (table, colonnes, sorte), aucun écran sans index (`tables-de-la-base.md`, « Index »). Chaque champ de saisie des écrans → sa colonne, ou « calculé » avec le calcul. Chaque donnée affichée (colonne d'un tableau, terme d'une fiche, chiffre d'une carte, total) → sa colonne, sa table de totaux, ou « calculé » avec le calcul. Le relevé de ce que chaque écran affiche est dans `donnees/donnees-par-ecran.jsonl` (un écran par ligne : intitulés, tableaux et leurs colonnes, champs, termes, cartes, fenêtres) ; les gestes de chaque écran sont dans `historique/parties/boutons-par-ecran.tsv` et, pour les pages venues après ce relevé (« hors relevé »), dans `donnees/boutons-hors-releve.tsv` ; `donnees/parties/<espace>/<nom>.ecrans.json` les réunit pour chaque partie, avec la partie de chaque cible lue dans le découpage du moment.>

## 5. Droits
<Un tableau `| Geste | <rôle> | <rôle> | … |`, une colonne par rôle de la liste fermée (« Droits » plus bas), une ligne par geste ; une condition (case cochée, portée d'un administrateur, partie de la société) s'écrit dans la cellule, jamais comme une variante de rôle (P+, P−) [C19]. Puis ce que voit un rôle sans le droit.>

## 6. Code existant repris
<D'après `cahier/8` : les fichiers du code existant qui servent cette partie et leur sort.>

## 7. Tests
<Les tests à écrire : cas permis et refusés, limites de part et d'autre, isolation (sociétés, établissements, comptes, clients d'un cabinet), concurrence (groupe `concurrence`), chaque geste de chaque écran en navigateur (`tests/Browser`).>

## 8. Lot
Lot de la partie : Lxx.
<Les dépendances (parties et tables qui doivent exister avant), son ordre.>
### Noms pris et leur lot
- `Nom` · Lyy · déjà là
- `Nom` · Lzz · arrive avec Lzz, ses tests compris ; d'ici là, <ce que fait la partie sans lui, et le test qui le vérifie>.
- `Nom` · Lzz · pour Lww · … (quand le nom ne sert qu'à un lot plus tardif de la partie)

## 9. Points ouverts
1. Question : <constat en phrases complètes, avec la règle citée fichier.md:N>. Recommandation : <…>. Option (a), appliquée en attendant : <…>.
2. Trou : …
3. Demande de changement : `Nom` <…>.
4. Décision annoncée : W30, <ce qui changera dans la partie>.
```

### Section 8 : lots

- « Lot de la partie : Lxx. » nomme le lot qui code la partie ; une partie à plusieurs lots en nomme le premier et dit les autres en clair ; une partie à qui le découpage ne donne aucun lot (un fichier commun) écrit « Lot de la partie : aucun » [C18].
- Chaque nom pris à une autre partie a sa ligne sous « ### Noms pris et leur lot », avec son lot, le même qu'au registre. Les lots se comparent **selon l'ordre de `cahier/5` § 3.1**, jamais selon leur numéro (L110 vient avant L88) : un nom dont le lot vient après celui de la partie (ou du lot nommé par « pour ») dit « arrive avec Lzz, ses tests compris ; d'ici là, … » ; un nom déjà là ne le dit pas. Un lot inconnu de § 3.1 (L81, L101, retirés) est refusé [C18].

### Section 9 : points ouverts

- Chaque point est numéroté et rédigé en phrases complètes : sa sorte (« Question », « Trou », « Demande de changement », « Décision annoncée »), le constat, la règle citée par son identifiant, « Recommandation : », et « Option (a), appliquée en attendant : » [C21].
- Une signature de nom qui s'écarte de celle que son propriétaire a fixée n'est permise qu'avec son point « Demande de changement : `Nom` … » [C08].
- Une décision de l'éditeur annoncée mais pas encore dans les règles (`donnees/decisions-annoncees.tsv`) a son point « Décision annoncée : <code> » qui dit son effet sur la partie, jamais seulement dans un fichier de travail [C23].
- « Aucun. » si la partie n'en a pas.

### Droits

Liste fermée des rôles, une colonne chacun (`outils/plan_commun.py`, `ROLES`) [C19] :

| Code | Rôle |
|---|---|
| P | propriétaire (de la société, ou du cabinet dans l'espace du cabinet) |
| A | administrateur (sa portée se dit dans la cellule) |
| R | responsable |
| V | vendeur |
| O | observateur |
| M | membre du cabinet hors d'un dossier (établissement du cabinet, équipe) |
| SG | signataire du dossier |
| CM | chef de mission |
| CC | collaborateur comptable |
| AST | assistant |
| CO | consultation |
| GP | gestionnaire de paie |
| JU | juriste |
| EC | expert-comptable déclaré |
| OP | opérateur de l'éditeur |
| AE | administrateur de l'éditeur |
| VI | visiteur sans compte (lien public, site public) |

Le tableau des droits est en section 5 ou dans une section « Droits » de l'annexe `.ecrans` ; un tableau de droits sous une autre forme (« Compte × bloc ») est refusé. Une partie sans bouton au découpage (un fichier commun) écrit en section 5 « Aucun geste » et la raison [C19].

## Noms partagés

- Chaque nom qu'une autre partie appelle (action, lecture, fonction de la base, garde, politique, registre, contrat, état d'une colonne, rôle, table de totaux) se tient dans `donnees/noms-partages.tsv`, que seule la fusion écrit.
- La partie écrit ses noms dans `<partie>.noms.tsv` : en-tête `# nom\tsorte\tsignature\tpartie\tlot\tetat\tsource` (`\t` : une tabulation), sept colonnes séparées par des tabulations, **lot obligatoire** (le lot de la partie propriétaire qui fournit le nom), état « fixé » (seulement par la partie propriétaire) ou « demandé » [C07]. Une action, une lecture, une fonction de la base ou une garde a sa signature qui commence par ses paramètres, `(…) : …` ; « nom à confirmer » n'est jamais une signature [C07].
- `<partie>.noms.tsv` et la sous-section « ### Noms partagés » nomment exactement les mêmes noms, avec la même partie et la même sorte [C07].
- Un nom pris recopie mot pour mot la signature que son propriétaire a fixée au registre ; tout écart devient une « Demande de changement » en section 9 [C08]. Un nom qui manque au registre ne s'invente pas : la partie le demande à la partie propriétaire (état « demandé »), et la fusion l'ajoute.
- Un nom en conflit au registre (deux propriétaires, deux sortes, deux lots ou deux signatures) bloque la porte de chaque partie qui le nomme, jusqu'à ce que le conflit soit réglé [C08].
- Quand la signature fixée au registre et celle que fixe la partie propriétaire diffèrent, la fusion le dit en conflit et n'écrit rien. Claude tranche : ou la partie propriétaire reprend la signature du registre, ou, si elle la change à raison, Claude corrige la ligne du registre à la main, après sa copie d'avant dans `retires/`, et dit en section 9 de chaque partie qui prend le nom de la recopier [C08].

## Contrats communs

- Toute partie qui nourrit l'« À faire » prend `SourceDeLAFaire` ; toute partie qui montre une liste à compteurs (compteurs, tuiles) prend `CompteursDesListes` (une partie qui nomme des compteurs sans en montrer l'écrit : « Aucune liste à compteurs. », que la relecture vérifie) ; toute partie propriétaire d'une table de totaux prend `TableDeTotaux`. Chacun est pris dans « Noms partagés » à la partie qui le fournit au registre [C20].
- Les sources de l'« À faire » sont listées dans `donnees/contrats-communs.tsv`, tirées des entrées de l'« À faire » (`tableau-de-bord.md`, `charges-et-tva.md`) ; la liste se tient à jour avec `commun/a-faire`.

## Tables proposées

- Une partie ne propose une table que si elle en est la partie propriétaire (`partie_proprietaire` égal à la partie) ; pour une table d'une autre partie, elle la **demande** à cette partie (colonne, index, ou table manquante en section 9), et la fusion refuse la proposition, qu'elle garde « demandée » à sa partie [fusion].
- Une table du découpage (`donnees/tables-par-partie.tsv`) ne se repropose jamais ; une colonne qui lui manque se demande (`"colonne_seule": true`) à sa partie propriétaire.
- Le registre `donnees/tables-proposees.tsv` a une ligne par table, avec un seul niveau et un seul propriétaire : deux niveaux ou deux propriétaires pour une table sont un conflit ; un niveau qui ne va pas avec l'espace de la partie propriétaire (table « Société » d'une partie d'établissement) se relit ; une clé vers une table inconnue est un conflit [fusion].
- Format de `<partie>.tables-proposees.json` : `[{"table", "partie_proprietaire", "niveau", "regle", "extrait", "colonnes", "raison", "colonne_seule"?}, …]` ; `regle` est l'identifiant fichier.md:N dont la ligne contient `extrait` mot pour mot ; une clé s'écrit « clé … vers <table> (…) ».

## Index demandés

- Un index demandé à la table d'une autre partie s'écrit `` `<nom> ON <table> (<colonnes>) WHERE …` ``, dans le tableau « Index demandés » de l'annexe `.donnees-N` (`| Index demandé | Partie | Lectures | EXPLAIN |`), ou dans la colonne « Index » des tables lues.
- La fusion tient le registre `donnees/index-demandes.tsv` : chaque index ou unicité demandé est comparé à la fiche de la partie propriétaire (mêmes nom et colonnes ; une unicité, mêmes colonnes dans le même ordre). États : conforme, absent de la fiche, différent, table proposée sans fiche, propriétaire pas encore écrit [fusion]. La porte de la partie propriétaire liste chaque demande qui ne lui est pas conforme ; sans ce registre, elle ne peut pas le vérifier, ce qui est un problème : la fusion passe avant la porte [C25].

## Essais SQL

- Une fiche de table s'essaie sur une grappe PostgreSQL 18 jetable (`/usr/lib/postgresql/18/bin`, sous l'utilisateur `postgres` par `runuser`) dont les données sont dans `/dev/shm` (mémoire), jamais sur le disque de la session, qui se remplit ; un port libre au-dessus de 55200 ; la grappe s'arrête et son dossier de `/dev/shm` s'efface à la fin de l'essai, et le rapport dit son code de sortie.
- Le script SQL de l'essai et sa sortie se gardent dans `plan-parties/travail/<partie>/`. Un essai qui n'a pas pu se faire se dit dans le rapport, avec sa raison, jamais tu.
- Les squelettes des tables d'autres parties reprennent le nom, les colonnes et la clé exacts de la fiche du propriétaire (ou de `cahier/2` tant qu'il n'est pas écrit).
- Chaque index des fiches (`<nom>_idx`) a sa ligne dans le tableau `| Index | Lecture | EXPLAIN |` de l'annexe `.donnees-N`, la case « EXPLAIN » remplie : le plan de la lecture d'écran, gardé avec l'essai, ou, pour un index qui ne sert à aucun écran, « clé : … » ou « lecture de la nuit : … » [C28].

## Outils et porte

- `python3 -I -B outils/fusionner_propositions.py [--ecrire | --ecrire-dans DIR] [<espace>/<nom> …]` : lit les `.noms.tsv`, les `.tables-proposees.json` et les index demandés de toutes les parties de `sortie/` (ou de celles données), et dit chaque conflit : un nom à deux propriétaires, deux sortes, deux lots ou deux signatures, même quand son propriétaire n'en a fixé aucune ; une table proposée par une partie qui n'en est pas propriétaire ; deux niveaux pour une table ; une clé vers une table inconnue ; un index ou une unicité demandés qui ne sont pas ceux de la fiche du propriétaire. Elle dit aussi les défauts de forme (en-tête, colonnes, lot absent, signature sans paramètres ou « nom à confirmer », au registre comme dans chaque partie) et, en avis, les noms voisins (deux noms pour une même chose). Sans option, elle n'écrit rien ; `--ecrire-dans DIR` écrit les registres dans DIR pour un essai, même avec des conflits, chaque nom ou table en conflit y étant marqué « conflit » ; `--ecrire` n'écrit rien tant qu'il reste un conflit, puis écrit les registres de `donnees/` et, pour chaque table proposée par sa partie propriétaire, l'entrée de `tables_proposees` (`decoupage/autres.json`), la table et le chemin de sa migration dans la partie (`tables`, `paths`) et ses clés de niveau (`donnees/cles-des-parties.tsv`) ; seul un fichier qui change s'écrit, après sa copie d'avant, numérotée, dans `retires/fusion/` (ou `<racine>/retires-fusion/` pour une racine d'essai). Ensuite, `outils/appliquer_decoupage.py` se relance et sa porte doit dire 0 problème. Un nom sans lot n'entre pas au registre.
- `python3 -I -B outils/assembler.py [--porte-seule] [--vers DIR] [--citations-en-blocs] [--commit-suppose SHA] [--donnees-de DIR] [--racine DIR] [<espace>/<nom> …]` : assemble chaque partie (ou toutes celles de `sortie/`, hors `.ecrans(-N)`, `.donnees(-N)`, `.relecture.*` et `.corrections(-N)`) dans `parties/` (ou DIR) et passe sa porte. La porte s'affiche **en entier** et s'écrit pour chaque partie dans `donnees/porte-<espace>-<nom>.txt`, et pour la course dans `donnees/porte-assemblage.txt`. `--commit-suppose` ne sert qu'à l'essai d'une partie qui n'a pas noté son commit ; `--donnees-de` lit les registres d'un essai de fusion.
- Une partie n'est prête que quand sa porte dit 0 problème ; un avis se lit, un problème se corrige.

Contrôles de la porte :

| Code | Contrôle |
|---|---|
| C01 | partie connue du découpage, fichier présent, marque `<!-- RÈGLES -->` une fois |
| C02 | chaque ligne de règle de la partie placée une fois, aucune d'une autre partie, sous-puces après leur mère, texte inchangé depuis le relevé |
| C03 | `paths` du découpage, ligne « À lire aussi » |
| C04 | taille : 34 500 visés, 40 000 au plus, pour le fichier assemblé et chaque annexe |
| C05 | annexes : première annexe présente, chemins de leur domaine, chacune nommée dans le fichier principal |
| C06 | une fiche par table de la partie, avec sa ligne « Modèle » |
| C07 | « Noms partagés » : forme des lignes, noms au registre avec la même partie, `.noms.tsv` (en-tête, 7 colonnes, lot, état, paramètres, « nom à confirmer ») identique à la section |
| C08 | signature d'un nom pris égale à celle fixée au registre, sauf « Demande de changement » ; nom en conflit au registre |
| C09 | sections 1 à 9, sous-titres fixes de la section 4 |
| C10 | ligne « Règles au commit » et commit connu |
| C11 | forme unique des citations : fichier.md:N, sans accents graves |
| C12 | ligne citée existante et non vide au commit noté |
| C13 | règles citées ou de la partie changées depuis le commit noté |
| C14 | « Tables écrites » : un seul titre, tableau `Table · Partie propriétaire · Action appelée · Étapes`, ou « Aucune. » |
| C15 | propriétaire de chaque table écrite et de son action d'écriture, égaux à celui de la table |
| C16 | chaque action d'écriture et chaque garde appelée par une étape numérotée ; chaque garde nommée par un test de concurrence |
| C17 | table de niveau « Cabinet » écrite hors du cabinet |
| C18 | lot de la partie, ligne de lot de chaque nom pris, « arrive avec … ; d'ici là … » selon l'ordre de `cahier/5` § 3.1 |
| C19 | tableaux des droits geste × rôle, rôles de la liste fermée, aucune variante P+ ou P− ; « Aucun geste » pour une partie sans bouton |
| C20 | contrats communs pris (`SourceDeLAFaire`, `CompteursDesListes`, `TableDeTotaux`) |
| C21 | forme de chaque point de la section 9 |
| C22 | termes retirés des règles |
| C23 | décision annoncée sans son point en section 9 |
| C24 | conventions de la base réécrites hors de `commun/tables-de-la-base` et `commun/securite-de-la-base`, instants sans précision |
| C25 | index et unicités demandés à la partie et non conformes à sa fiche ; registre des index demandés absent, pour une partie propriétaire d'au moins une table |
| C26 | colonnes lues entre accents graves et présentes dans la fiche du propriétaire (ou `cahier/2`) |
| C27 | plan des annexes : tests du serveur hors des annexes `.ecrans`, tests en navigateur hors des annexes `.donnees`, tests et index dans les annexes `-N` |
| C28 | index des fiches sans leur ligne remplie dans un tableau à colonne « EXPLAIN » |

Ce que la porte ne peut pas voir se relit : le fond d'une règle appliquée (un calcul refait par la partie au lieu d'appeler son propriétaire, une caisse oubliée dans un état), la justesse d'une étape, la vérité d'un EXPLAIN, les squelettes des essais SQL. Chaque relecture cherche aussi les gardes que les gestes de la partie doivent prendre (propriétaire de la société, fonction prise ce jour-là, lien du cabinet), car C16 ne voit qu'une garde nommée, jamais une garde omise ; chaque garde trouvée s'ajoute avec son étape et son test de concurrence qui la nomme [C16].

## Fichiers du découpage

`decoupage/{cabinet,etablissement,societe,autres}.json` rangent les parties, les écrans et les lignes de règles ; `outils/appliquer_decoupage.py` les fusionne dans `donnees/parties.json`, `donnees/regles-par-partie.tsv`, `donnees/ecrans-par-partie.tsv` et `donnees/tables-par-partie.tsv`, et sa porte (`donnees/porte-decoupage.txt`) doit dire 0 problème. Ensuite, dans cet ordre, `python3 -I -B outils/boutons_hors_releve.py` réécrit `donnees/boutons-hors-releve.tsv` (gestes des pages hors du relevé, lus dans les pages construites de la maquette cliquable, avec les parties du découpage), puis `python3 -I -B outils/fiche_ecrans.py` refait les fiches `donnees/parties/<espace>/<nom>.ecrans.json` et `donnees/parties-taille.tsv` : une page qui change de partie change la partie de la cible des gestes qui mènent à elle.

- Chaque fichier : `groupe`, `parties`, `parties_d_autres_espaces`, `communs_proposes`, `ecrans` (`chemin`, `partie`), `regles` (`id`, `partie`), `remarques`.
- Chaque partie : `id`, `titre`, `espace`, `boutons` (`libelle`, `sorte`, `comptes`), `vient_de` (parties de l'étude précédente qu'elle reprend), `description`, `paths`, `communs` (fichiers communs qu'elle suit), `lots` (lots de `cahier/5`), `tables` (tables dont elle est la seule propriétaire : celle dont les actions les écrivent), et au besoin `meres_en_renvoi` (lignes mères d'une autre partie recopiées en tête de ses sous-points).
- Une entrée `commun/…` de `parties`, sans bouton, tient les tables de tous que nomme `organisation-du-travail.md` (journal d'audit, jetons des demandes répétées) ; un fichier commun de `communs_proposes` ne tient jamais de table ni de lot. Les parties de cadre (`commun/menu-du-compte`, `commun/cloche`, `commun/recherche`, `commun/coquille-des-ecrans`, `commun/veille-et-mises-a-jour`) sont des parties à bouton, avec leurs écrans.
- Dans `autres.json` seulement : `meres_titres` (lignes mères qui ne sont qu'un titre), `ecrans_hors_releve` (pages hors du relevé des écrans, comme celles du site public, avec leur partie), `lots_transversaux` (lots de `cahier/5` sans partie : outillage, CI, hébergement, avec leur sujet), `tables_techniques` (tables de Laravel ou d'outillage, avec le fichier commun qui les décrit), `tables_retirees` (tables qui ne se créent pas, avec la règle citée qui le dit) et `tables_proposees` (tables ajoutées par la fusion : `table`, `niveau`, `regle` et son `extrait`, `raison` ; leur partie propriétaire les a dans sa liste `tables`, avec le chemin de leur migration dans ses `paths`).
- Chaque table de `cahier/2`, des migrations existantes et des règles a soit une seule partie propriétaire, soit sa place dans `tables_techniques` ou `tables_retirees` ; chaque lot de `cahier/5` a sa partie ou sa place dans `lots_transversaux`, hors les lots retirés.

## Marques des règles

Elles se gardent telles quelles : « (décision de Claude) », « (décision de Claude, option recommandée) », « (précisée par Claude) ». Une règle sans marque est une décision de l'éditeur.

## Ce que le plan ne fait pas

- Il ne change aucune décision. S'il trouve une contradiction ou un trou (une fonction sans table, un bouton sans effet décidé), il le note dans « Points ouverts » avec une recommandation. Il ne l'invente pas en silence.
- Il ne recopie pas la maquette : il la nomme par ses chemins et dit ce que fait chaque bouton.
- Il ne recalcule jamais dans une partie ce que tient une autre (TVA d'une période, écritures générées, totaux) : il appelle le nom de son propriétaire.

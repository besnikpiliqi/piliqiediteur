# Maquette et cahier des charges · espace cabinet et établissements (règles 2027)

Ce dossier sauvegarde tout le travail fait **en dehors du code de PILIQI** :

- la maquette interactive ;
- le cahier des charges et ses quatre onglets ;
- les tests de la maquette ;
- l'état du chantier : ce qui est fait et ce qui reste à faire.

Il sert de référence à la session qui construira ces écrans et ces tables dans le vrai PILIQI.

## La méthode de travail (décisions de l'éditeur du 7 décembre 2026)

- Le nouveau PILIQI se conçoit d'abord ici, dans la maquette et le cahier, puis se code d'après eux, pour toujours : même après la mise en production, toute nouveauté passe d'abord par la maquette.
- La maquette conçoit tout PILIQI, de A à Z, avec les étapes 1 à 14 de la feuille de route (`.claude/feuille-de-route.md`). Tout ce qu'elle montre suit les lois en vigueur, avec des données fictives aux formats réels ; SUPER PDP et les autres services extérieurs y sont simulés. Ce qu'elle ne peut pas montrer (isolation, concurrence, sécurité, signature de la caisse, étape 15) s'écrit dans le cahier et le plan.
- Ses calculs écrivent un fichier de cas de référence (ventes, TVA ligne par ligne, totaux, clôtures, écritures comptables), que les tests de PILIQI rejouent au centime près.
- La maquette est aussi la démonstration publique de PILIQI, ouverte à tout visiteur sans inscription, et remplace l'ancien site de démonstration. La démonstration publique se construit depuis la version de la maquette que réalise le code mis en production, sans les annotations de travail ni l'administration de l'éditeur ; la maquette de travail reste privée. Ses règles sont dans `.claude/rules/demonstration.md` de la branche du code.
- On travaille directement dans cette branche, `claude/sauvegarde-maquette-cahier`. Chaque changement est commité et poussé.
- Chaque changement de la maquette se reconstruit (`python3 maquette/demo/build.py`), passe la suite de la maquette (`maquette/run-all.sh`) et se republie au même lien (voir « Les versions publiées »).
- Dans le même envoi, Claude écrit ce que le changement implique :
  - les règles, dans `.claude/rules/` de la branche du code ;
  - les tables et leur isolation, dans le dossier `cahier/2-base-de-donnees/` (un fichier par table, `0-index.md` pour les lister) ;
  - la procédure de construction, dans `cahier/3-realisation.md` ;
  - le tableau de correspondance entre chaque règle de la base, la réaction de la maquette et leurs tests, dans `cahier/6-correspondance-base-maquette.md` ;
  - le plan de construction, dans `cahier/5-plan-de-construction.md`, dans l'ordre des lots ;
  - ce que le site public devra dire (pages légales et pages de présentation), noté module par module dans `cahier/9-site-public/` et rédigé à l'étape 15 ;
  - l'état du chantier, dans `ETAT.md`.
- Aucun code de PILIQI ne s'écrit avant que l'éditeur dise « commence à créer le code ». Le code suit alors le plan noté, lot par lot, dans une branche de travail du code.
- PILIQI part de son code existant (décision de l'éditeur du 8 décembre 2026) : ce qui suit la maquette se garde, avec ses tests ; ce qui diffère s'adapte ; ce qui manque s'ajoute ; seul l'ancien site de démonstration se retire. `cahier/8-reprise-du-code-existant/` dit ce que devient chaque fichier du code existant, et le contrôle C17 de chaque construction de la maquette vérifie qu'aucun n'y manque ni n'y figure deux fois.

Ce dossier ne change aucun fichier de PILIQI. La branche `claude/sauvegarde-maquette-cahier` part de `claude/saas-invoice-editor-architecture-q6eizh` (commit `e5db4e81`) et n'ajoute que ce dossier.

## Ce qu'il contient

**Par où commencer** (pour comprendre vite) :

1. Regarder les galeries : chaque écran de la maquette en image, dans l'ordre des menus.
   - [établissement](modeles/GALERIE-etablissement.md)
   - [société](modeles/GALERIE-societe.md)
   - [cabinet](modeles/GALERIE-cabinet.md)
2. Lire [COMPTES.md](COMPTES.md) : la logique des rôles (propriétaire, administrateurs, responsable, vendeur, chaque rôle du cabinet, dirigeant sans établissement dans PILIQI). Elle renvoie à une page par compte, avec son menu exact et chaque écran tel qu'il le voit.
3. Lire [ETAT.md](ETAT.md) : ce qui est fait et ce qui reste à faire. Le travail commencé et pas fini est dans [en-cours/](en-cours/CLIENT-PAS-SUR-PILIQI.md).
4. Lire [REPRODUIRE.md](REPRODUIRE.md) : comment obtenir dans PILIQI des écrans identiques à la maquette.
5. Garder sous la main [ECRANS.md](ECRANS.md) (la liste des écrans, avec leur route et qui y a accès), puis le cahier.

```
maquette-et-cahier/
├── README.md                 ce fichier : à quoi sert le dossier, comment construire
├── ETAT.md                   ce qui est fait, ce qui reste à faire, questions ouvertes
├── REPRODUIRE.md             comment construire des écrans identiques : méthode, équivalents Filament, couleurs
├── COMPTES.md               la logique des rôles et les 17 comptes de la maquette
├── ECRANS.md                 les 229 écrans : titre, image, personne, route, accès
├── en-cours/                 travail commencé, pas fini : le client pas sur PILIQI (décision et correctif)
├── modeles/                  les images modèles
│   ├── GALERIE-etablissement.md, GALERIE-societe.md, GALERIE-cabinet.md   chaque écran en image (version 31)
│   ├── ecrans/               les captures de la version 31 : ordinateur (1440 px) et téléphone (390 px) pour l'établissement
│   ├── comptes/              une page par compte (droits, menu, écrans vus, refus) et les vues propres à chaque compte
│   ├── MONTRES.md, montres/  les 68 images montrées au propriétaire pendant le travail, avec leur légende
│   ├── style/                la toile de style : « Aujourd'hui » (fidèle à PILIQI), ancienne maquette, propositions
│   └── premiere-page-des-maquettes/   la première page des maquettes (début décembre), en 13 parties
├── cahier/
│   ├── 1-cahier-des-charges.md                     onglet principal (36 sections, modules M01 à M25)
│   ├── 2-base-de-donnees/                          un fichier par table (clés, isolation), 0-index.md, parties (RG-BD, RG-OCC)
│   ├── 3-realisation.md                            de la table à l'écran : migration, modèle…
│   ├── 4-a-faire-verifier-par-un-professionnel.md  décisions de Claude sur chaque point de loi
│   ├── 5-plan-de-construction.md                   le plan qui construit PILIQI de A à Z, à partir du code existant
│   ├── 6-correspondance-base-maquette.md           chaque règle de la base, sa réaction dans la maquette, leurs tests
│   ├── 7-tests-de-piliqi/                          le cahier des tests de PILIQI
│   └── 8-reprise-du-code-existant/                 ce que devient chaque fichier du code existant, et dans quel lot
└── maquette/
    ├── piliqi-demo.html      la maquette construite : un seul fichier, à ouvrir dans un navigateur
    ├── demo/                 sources : app-*.js, app*.css, seed.json, build.py, gen*.py
    ├── tests/                tests Playwright de la maquette
    ├── outils/               capture.js (un écran en image), ecrans.js (liste et galeries), comptes.js (pages par compte), en-webp.py, jetons.js (couleurs)
    ├── debord.js             contrôle des débordements d'écran
    ├── zipchk/lire.py        lecture des ZIP produits par la maquette (pour les tests)
    └── run-all.sh            lance toute la suite
```

## Les versions publiées

Ces pages sont privées. Le propriétaire du compte peut les ouvrir, et une session Claude du même compte peut les lire avec l'outil Artifact (`action: "read"`).

| Quoi | Lien | Remarque |
| --- | --- | --- |
| Maquette (lien de travail, depuis le 7 décembre 2026) | https://claude.ai/artifact/QB4Ew4Rron4w9cC8zYrnvQ | republiée à chaque changement depuis `maquette/piliqi-demo.html` ; capacité `downloads` déclarée (exports ZIP et CSV) |
| Maquette (ancien lien) | https://claude.ai/artifact/9a4vitQER6WXboWcqbcGD3 | « Version 31 » ; pas visible depuis le compte de la session du 7 décembre |
| Cahier des charges (doc à onglets) | https://claude.ai/artifact/NkPayAU8oDSRmUKzwpqQWR | export du 7 décembre 2026 ; depuis, ce sont les fichiers de `cahier/` qui font foi, et le doc ne se met à jour qu'à la demande de l'éditeur |
| Page des maquettes | https://claude.ai/artifact/MNWcFhweESPMRQy9QXPdHX | ancienne page de présentation |
| Toile de style | https://claude.ai/artifact/3T6XpieAfseJnw8UaWfGCC | propositions de style, écran par écran (inachevée) |

**Ce que l'export en Markdown a perdu.** Cinq schémas intégrés au doc sont remplacés dans les fichiers par une ligne `[embedded content: …]` :

- dans `1-cahier-des-charges.md` : l'architecture fonctionnelle, la liaison cabinet–société, le cycle de vie d'une écriture et le planning indicatif ;
- dans `2-base-de-donnees/0-index.md` : les niveaux d'isolation.

Pour les voir, il faut ouvrir le doc publié.

## Ce qui fait foi

1. Une réponse d'un professionnel écrite dans l'onglet 4 (« À faire vérifier ») passe avant tout le reste.
2. Ensuite viennent le cahier (les fichiers de `cahier/`, onglets 1 à 3) et les règles de PILIQI ci-dessous.
3. La maquette montre le comportement attendu, écran par écran. Si elle contredit le cahier, c'est le cahier qui a raison : il faut le signaler au propriétaire, sans trancher seul.

## Construire dans le vrai PILIQI

À faire dans une branche de travail du code, pas dans cette branche de sauvegarde.

1. Lire `ETAT.md`, puis le dossier `cahier/2-base-de-donnees/` (`0-index.md`, puis le fichier de chaque table) et `cahier/3-realisation.md`. Le premier donne les tables, avec leur niveau, leurs clés composées et leur état (« Existe », « À changer », « Nouvelle »). Le second donne la méthode de A à Z.
2. Respecter les conventions du dépôt (`CLAUDE.md`, `AGENTS.md`) :
   - Laravel 13, Filament 3, PostgreSQL ;
   - Pest 4, Pint, Larastan ;
   - `PermissionRegistry` pour les autorisations ;
   - `ReglesDIsolation` et `app:verifier-isolation` pour l'isolation.
3. Pour chaque table, dans l'ordre de « De A à Z » (onglet 3) :
   1. la table validée dans l'onglet « Base de données » ;
   2. la migration, avec ses gardes en base ;
   3. sa règle d'isolation ;
   4. les énumérations ;
   5. le modèle (`BelongsToEtablissement` ou `BelongsToSociete`) ;
   6. l'autorisation ;
   7. l'action ;
   8. la policy ;
   9. l'écran Filament ;
   10. la lecture du cabinet ;
   11. la fabrique (jamais de semis) ;
   12. `migrate:fresh`, Pint et Larastan sur la machine, puis les tests et `app:verifier-isolation` dans la CI.
4. Ordre de construction proposé, partie par partie de l'onglet 2 :
   1. **Partie 2** : le nouveau `referentiel_autorisations_cabinet`, limité aux huit cases du client, et la migration qui retire les autres lignes.
   2. **Partie 3** : `suivis_pieces_cabinet` et `questions_pieces`, pour l'onglet « Ventes et achats » du cabinet, qui lit les pièces de l'établissement sans les copier.
   3. **Partie 4 · Livre de police** : `declarations_prealables`, `pieces_declaration_prealable`, `livres_police`, `rachats`, `objets_rachetes`, `mentions_rachat`, `pieces_rachat`, `presentations_livre` et `controles_livre_cabinet`.
   4. **Du livre au stock** : les changements de `factures_achat`, `lignes_achat`, `produits` et `mouvements_stock`, avec les règles RG-OCC-01 à 05.
   5. **Parties 5 à 9** : elles ne sont pas encore écrites (voir `ETAT.md`). Il faut les écrire et les faire valider avant de coder.
5. Pour chaque écran, suivre [REPRODUIRE.md](REPRODUIRE.md). On part de l'image modèle et de l'écran en direct dans la maquette. On reprend les textes mot pour mot, l'ordre, les actions et les accès. Ensuite, on capture l'écran construit à la même taille et on le compare côte à côte avec le modèle, jusqu'à ce qu'il soit identique.

## Les règles de PILIQI à ne jamais casser

- Aucun menu n'affiche de nombre.
- Le propriétaire ne vend jamais.
- On ne corrige pas une facture : on fait un avoir. On ne corrige pas un paiement : on fait une contre-passation.
- Rien n'est caché ni supprimé. Une ligne du livre de police ne se modifie jamais : on la corrige par une mention datée.
- Les graphiques ne s'affichent que pour le propriétaire, ou pour un administrateur ou un responsable autorisé.
- Le cabinet n'entre pas dans les établissements. Il lit les pièces de son client seulement par le lien, l'autorisation accordée et l'établissement ouvert (RG-BD-05).
- Isolation stricte : chaque ligne appartient à un seul niveau, et chaque référence passe par une clé étrangère composée.
- Une longue explication sous un champ devient une bulle d'information (« i ») qu'on ouvre en appuyant.

## Faire tourner la maquette

Pour l'ouvrir, il suffit d'ouvrir `maquette/piliqi-demo.html` dans un navigateur. Aucun serveur n'est nécessaire. L'état est gardé dans le `localStorage` du navigateur, sous la clé `piliqi-demo-state`.

Pour la reconstruire après un changement dans `demo/` :

```bash
python3 maquette/demo/build.py
```

- `build.py` assemble les CSS et les JS dans un ordre fixe, écrit dans le fichier. Quand deux fichiers définissent la même fonction (`A.x`, `F.x`), le plus tardif gagne.
- Quand la forme de l'état change, il faut changer `VERSION` dans `demo/app-core.js` (aujourd'hui `piliqi-demo-2027-v8`) : l'ancien état gardé dans le navigateur sera alors vidé.
- `seed.json` contient les données de départ. Les personnes et les sociétés sont toutes fictives. Les scripts `gen*.py` sont ceux qui ont produit les premières données.

Pour la tester, il faut Node, Playwright avec Chromium, Python 3 et `pdftotext` (paquet poppler-utils) :

```bash
maquette/run-all.sh
```

Résultat attendu au 7 décembre 2026 :

- aucune ligne « ÉCHEC » ;
- routes : 966 écrans ouverts sans erreur ;
- parcours : 36 sur 36 ;
- livre de police : 201 vérifications ;
- occasion : 41 ;
- comptabilité du cabinet : 65 ;
- débordements : aucun.

Les captures d'écran faites pendant les tests vont dans `maquette/out/`, que git ignore.

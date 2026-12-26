# Consignes de dessin des lots W15 (W15a à W15g)

Tu dessines des pages HTML de la maquette de PILIQI, en français, selon l'étude W15 (`/tmp/claude-0/s/776445562285/scratchpad/etude-w15/classement.json`). Chaque dessinateur a un lot W15. Ne touche à aucune page d'un autre lot.

EC = `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/`. Tous les chemins de ces consignes partent de EC.

Interdits :
- aucun `git` qui écrit (ni add, ni commit, ni push, ni checkout, ni stash, ni restore) ; `git status`, `git diff`, `git log`, `git show` sont permis ;
- ne touche ni à `CLAUDE.md`, ni à `.claude/`, ni à rien sous `/home/user/piliqiediteur` (les règles s'y lisent seulement), ni à `donnees-fixes-des-images.md`, ni à `m01.js`, ni à une page hors de ton lot, ni à une page `depart-*` (tu n'en crées aucune) ; une page de départ se recopie, elle ne change jamais ;
- ne supprime aucun fichier ;
- les dossiers `etude-*`, `controles/` et `dessin-1d/` se lisent seulement, hors le script de captures nommé plus bas ;
- Python toujours avec `python3 -I` ; tu ne vas sur aucun site et tu n'envoies rien nulle part.

## Ce qui guide le dessin (décisions de l'éditeur du 19/12/2026)

- Le zéro erreur vaut pour le code, pas pour la maquette : le code prend des images l'aspect des écrans (disposition, éléments, gestes) et des règles tout le reste (nouveau-piliqi.md l. 36). Un écran ne se code qu'une fois son image acceptée.
- Un élément qu'une règle demande et qu'aucune image ne montre se dessine. Un élément qu'aucune règle ne demande ne se dessine pas, même si une maquette d'avant ou le plan le cite, et ne s'invente jamais.
- Un écran de la maquette unique se garde tel quel (ecrans.md l. 17) : ce qu'une règle lui demande et qui lui manque se dessine sur une page à part de `images-module-1d/`, dans son aspect (façon ajout-a-part).
- Un écran nouveau se dessine très moderne, dans l'aspect des écrans voisins déjà acceptés.
- Les données d'exemple ne s'accordent pas d'une page à l'autre. Sur un même écran, les montants restent justes entre eux (lignes, totaux, TVA).

## Façons

- **nouveau** (tous les lots) : copie la page de départ sous le nom donné, dans le dossier donné. Vide la liste de la bande. Écris d'abord la ligne `<li><b class="marque marque--nouveau">Nouvel écran</b> · …</li>` donnée, puis une ligne par changement, dans l'ordre donné. La page de départ ne change pas.
- **ajout-a-part** (W15c, W15f, W15g) : copie la page de départ sous le nom donné, dans `images-module-1d/`. Vide la liste de la bande. Écris d'abord la ligne `<li><b class="marque marque--ajout">Ajout</b> · …</li>` donnée, puis une ligne par changement, dans l'ordre donné, et en dernier la ligne « Repris ». Ce qui s'ajoute à l'écran se cerne du cadre `<div class="ajout ajout--sans-marge" data-etiquette="Ajout">` de la page de départ, sauf une fenêtre entière, qui n'en a pas besoin. La page de départ ne change pas.
- **galerie** (tous les lots) : l'`index.html` de la partie se change à sa place : chapeau, sommaire et cartes. Ni image, ni bande.

## Bande

- Les textes de ces consignes sont à écrire tels quels, à l'écran comme dans la bande. À l'écran, l'apostrophe est `’`, comme sur les pages voisines, et une espace insécable précède « : », « ; », « ? », « ! » et « € » là où les pages voisines en ont une.
- Une ligne de bande s'écrit `<li><b>Ajout</b> · …</li>` (ou `<b>Changé</b>`, `<b>Retiré</b>`, `<b>Données fixes</b>`, `<b>Repris</b>`), sauf la première ligne, qui porte sa marque.
- Aucun `sed` ni remplacement sur tout le fichier : chaque remplacement vise un seul endroit de l'écran, hors de `<aside class="annotation">`.
- « Retiré » : le texte cité part de l'écran. « Changé · « a » → « b » » : « a » part de l'écran (une fois de moins quand il vise une seule ligne) et « b » y est, tel quel.
- **Pages sans bande** (`images-module-1/B-cocher-je-vends.html`) : avant `</style>`, recopie toutes les règles CSS dont le sélecteur commence par `.annotation` de `images-module-1d/images-module-2-P3-profil-inscription-close.html` ; place l'`<aside class="annotation" aria-label="Annotation de maquette">` comme dans cette page : juste après la balise `<body …>`, avant `<div id="app">`, avec son titre « Annotation de maquette · ne se code pas » (et son icône) et sa liste `<ul class="annotation__liste">`.
- **Marques** : si la page n'a pas la règle `.marque{…}` ni la règle de sa marque, recopie-les, avant `</style>`, depuis `images-module-23/N23.3-page-publique-a-payer.html` :
  - `.marque{display:inline-block;padding:0 9px;border-radius:999px;box-shadow:inset 0 0 0 1.5px currentColor;white-space:nowrap}`
  - `.marque--nouveau{color:var(--m1-accent-texte)}`
  - `.marque--ajout{color:var(--m1-inf-texte)}`
  - `.marque--correction{color:var(--m1-att-texte)}`
- **Fenêtre recopiée** : quand une consigne dit de recopier la fenêtre d'une autre page, recopie aussi, avant `</style>`, chaque règle CSS de cette fenêtre qui manque à ta page (la porte ne le vérifie pas : regarde la capture).

## Captures et LISEZMOI

Pour les détails (contraste, page trop haute, recapture), suis la section « Captures et LISEZMOI » de `/tmp/claude-0/s/776445562285/scratchpad/etude-w/consignes-dessin-w.md`, en lisant `W15a`… à la place de `W1`….

- Quatre images par page nouvelle (clair et sombre, 1 280 et 390 px), depuis EC, 12 noms au plus par appel :
  `cd /tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-<lot> <dossier> <noms sans .html…>`
- Un appel par dossier : les pages de `images-module-1d/` se capturent dans leur dossier, comme les autres.
- Le rapport `/tmp/claude-0/s/776445562285/scratchpad/dessin-1d/ECH-<lot>/rapport-cumule.json` ne doit garder aucune alerte « contraste » pour une page de ton lot.
- LISEZMOI : `images-module-1d/LISEZMOI-ECH-<lot>.md`, un court texte, puis un tableau dont l'en-tête est exactement `| Dossier | Page | Compte | Façon | Ce qui change | Règles |`, une ligne par page de ton lot, chaque galerie comprise. « Dossier » est le dossier sous EC ; « Page » est le nom sans `.html`.

## Porte

Avant de lancer un dessinateur, l'appelant :
- lance une fois `python3 -I tout.py --date base-W15` dans `/tmp/claude-0/s/776445562285/scratchpad/controles/`, sur le commit c34554af de la maquette, sans aucun changement en cours : sans `controles/resultats/base-W15`, la porte dit un problème ;
- relance `python3 -I /tmp/claude-0/s/776445562285/scratchpad/etude-w15/verif/plan_depuis_consignes.py` si ces consignes changent : la porte refuse un plan dont le hachage n'est plus celui des consignes.

Quand tout est fait, lance la porte, en une seule commande, avec ton lot (W15a à W15g) à la place de `<lot>`. Le verrou fait attendre ton tour quand un autre dessinateur lance la sienne ; compte jusqu'à 30 minutes.

`flock /tmp/claude-0/s/776445562285/scratchpad/etude-v/verif/porte.lock python3 -I /tmp/claude-0/s/776445562285/scratchpad/etude-w15/verif/porte-lot-w15.py <lot>`

- Elle doit dire 0 problème. Chaque problème se corrige dans ton lot, puis tu relances la porte.
- Un problème qui vient d'une page hors de ton lot (un autre dessinateur au travail) se dit dans le compte rendu, sans toucher à cette page.
- Un problème que la porte dit « venu du texte même de la consigne » ne se corrige pas en changeant un texte donné : dis-le dans le compte rendu, l'appelant le tranche.
- Ces avertissements ne bloquent rien (décision du 19/12/2026) :
  - un compte de contrôle plus haut qu'avant ;
  - une erreur d'un contrôle qui ne vérifie que l'accord des données d'exemple d'une page à l'autre (documents, personnes, dossiers, identifiants, établissements).

  Tu n'as pas à les faire tomber : dis-les dans le compte rendu.
- Les autres avertissements s'expliquent un par un.
- La sortie est aussi écrite dans `etude-w15/verif/o-porte-<lot>.txt`.

## Ordre des lots

Les sept lots sont indépendants : aucun ne part d'une page d'un autre lot, aucune page ni aucune galerie n'est dans deux lots, et aucune page de départ n'est changée par un lot. Ils peuvent se dessiner en même temps.

Pages lues seulement :
- pages de départ : `images-module-1d/images-module-24-E24.5-fermer-un-etablissement-fenetre.html`, `images-module-1/B-cocher-je-vends.html`, `images-module-16/N16.1-pieces-expert-comptable-declare.html`, `images-module-13/R13.3-dossiers-proprietaire.html`, `images-module-1d/images-module-13-R13.3-dossier-equipe-proposee.html`, `images-module-1d/images-module-13-E13.2-ajouter-une-personne.html`, `images-module-21/EM21.1-email-demande-qui-echoit.html`, `images-module-11/N11.7-remboursements-a-rapprocher.html`, `images-module-11/N11.9-valider-le-stock.html`, `images-module-1d/images-module-20-N20.4-carte-comptes-bancaires-a-verifier-administrateur.html`, `images-module-17/R17.1-tva-envoyee-pour-accord.html`, `images-module-17/N17.4-mon-temps-saisie-et-semaine.html`, `images-module-17/N17.8-ajouter-un-compte-de-paiement-des-impots.html`, `images-module-17/N17.8-reglages-fiscaux-comptes-de-paiement-des-impots.html`, `images-module-15/R15.1-echanges-du-dossier.html`, `images-module-06/N6.5-fiche-d-un-mois.html`, `images-module-1d/images-module-06-E6.8-registre-attestation-et-archives.html`, `images-module-1d/images-module-09-E9.8-a-faire-de-la-societe.html`, `images-module-1d/images-module-09-E9.7-charges-a-valider-d-une-facture-recue.html`, `images-module-1d/images-module-23-E23.1-fiche-facture-fenetre-nouveau-lien.html`, `images-module-1d/images-module-05-E5.12-telecharger-etat-du-stock.html`, `images-module-21/N21.3-demande-prolongee.html` ;
- pages dont une fenêtre, un balisage, une règle CSS ou une donnée se recopie : `images-module-1/B-autorisations-observateur.html`, `images-module-1/A-creation-etape-1.html`, `images-module-11/N11.7-affecter-une-operation.html`, `images-module-16/F16.12-affecter-mettre-en-attente.html`, `images-module-21/N21.4-pdf-reponse-a-votre-demande-acces-avec-export.html`, `images-module-21/N21.5-pdf-registre-des-traitements.html` ; la fenêtre de `images-module-1d/images-module-23-E23.1-fiche-facture-fenetre-nouveau-lien.html`, page de départ de W15g-4, sert aussi de modèle à W15f-3, W15g-2 et W15g-3.

Hors W15 (vérifié le 20/12/2026) : `git status` de la maquette ne montre aucune page suivie changée au commit c34554af. Si un autre lot s'ouvre sur l'une de ces pages ou de ces galeries, il attend la fin du lot W15 qui la touche.

## Ordre de travail dans ton lot

1. Lis la section de ton lot en entier, puis chaque règle qu'elle cite, dans `/home/user/piliqiediteur/.claude/rules/`, en lecture seule.
2. Pages nouvelles : copie la page de départ sous son nom, puis fais les changements et écris la bande, dans l'ordre donné.
3. Galerie de ton lot, une fois les pages finies.
4. Captures de chaque page nouvelle ; corrige chaque alerte « contraste », puis recapture.
5. LISEZMOI du lot.
6. Porte (section « Porte »), jusqu'à 0 problème.
7. Compte rendu.

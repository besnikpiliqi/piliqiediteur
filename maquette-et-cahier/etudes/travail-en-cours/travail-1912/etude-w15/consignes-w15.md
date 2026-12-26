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

---

## Lot W15a

Trois écrans nouveaux de la partie 1, façon nouveau, dans `images-module-1b/` : la confirmation de « Indiquer comme principal », la fenêtre « Changer de SIRET » et la fenêtre « Redonner l’accès » d'un compte de l'équipe. Puis la galerie `images-module-1b/index.html`.

Données fixes communes :
- société : SAS Maison Ferrand, SIREN 007 788 995 ; propriétaire : C. Ferrand ; date du jour : le vendredi 03/12/2027, comme les pages de départ ;
- Lyon · Les Halles (LYO, SIRET 007 788 995 00012) est l'établissement principal ; Fort-de-France · Martinique (FDF, SIRET 007 788 995 00020) ; SIRET lus au répertoire Sirene pour la société et pas encore dans PILIQI (de `images-module-1/A-creation-etape-1.html`) : « Cave Ferrand », 5 place des Terreaux, 69001 Lyon, 007 788 995 00038, et « Sans enseigne », 12 avenue du Général de Gaulle, 97300 Cayenne, 007 788 995 00053 ;
- A. Vidal, observateur de Lyon · Les Halles, identifiant 82876040 (de `images-module-1/B-cocher-je-vends.html`).
- Captures, depuis EC : `bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W15a images-module-1b N1.1-etablissements-indiquer-comme-principal N1.2-etablissements-changer-de-siret N1.3-equipe-redonner-l-acces`
- LISEZMOI : `images-module-1d/LISEZMOI-ECH-W15a.md`, quatre lignes (les trois pages et la galerie).

### W15a-1 · Fenêtre « Indiquer comme établissement principal »

- Départ : `images-module-1d/images-module-24-E24.5-fermer-un-etablissement-fenetre.html`
- Page nouvelle : `images-module-1b/N1.1-etablissements-indiquer-comme-principal.html`
- Façon : nouveau. `<title>` : « Indiquer comme établissement principal : fenêtre ». Ajoute `.marque` et `.marque--nouveau` si elles manquent.
- Compte : C. Ferrand, propriétaire de SAS Maison Ferrand, dans l'espace de la société (« Établissements »), comme la page de départ.
- Écran (le reste de la page de départ ne change pas) :
  - Titre de la fenêtre : `<h2 class="fenetre__titre" id="titre-fenetre">Fermer l’établissement</h2>` → `<h2 class="fenetre__titre" id="titre-fenetre">Indiquer comme établissement principal</h2>`
  - Sous-titre de la fenêtre : `<p class="fenetre__sous-titre">Marigot · Boutique et location de voitures</p>` → `<p class="fenetre__sous-titre">Fort-de-France · Martinique</p>`
  - Première phrase du corps : `<p class="p21-sous">Marigot · Boutique et location de voitures · MAR.</p>` → `<p class="p21-sous">Fort-de-France · Martinique · FDF. Aujourd’hui, l’établissement principal est Lyon · Les Halles.</p>`
  - Retirés de l'écran : les boutons radio « Fermeture temporaire » et « Cessation d’activité », avec leurs phrases « L’établissement se rouvre quand vous le décidez. » et « L’établissement ferme pour toujours. »
  - Cadre d'ajout de l'alerte, qui se retire avec sa balise de fin : `<div class="ajout ajout--sans-marge" data-etiquette="Ajout"><div class="alerte alerte--info" role="alert">` → `<div class="alerte alerte--info" role="alert">`
  - Texte de l'alerte : `<p><b>Il n’est plus compté dans votre abonnement après ce jour : le 03/12/2027 est le dernier jour compté.</b></p>` → `<p><b>Fort-de-France · Martinique devient l’établissement principal, à la place de Lyon · Les Halles.</b></p><p>C’est une simple indication : le répertoire Sirene, son territoire et l’établissement compris dans votre formule ne changent pas.</p>`
  - Retirée de l'écran : la confirmation, `<div class="confirmation">…`, avec son champ « Code de votre application d’authentification » et son aide « Confirmez l’enregistrement avec le code à 6 chiffres. Sans double authentification, PILIQI demande votre mot de passe. »
  - Pied : le bouton principal « Fermer l’établissement » → « Indiquer comme principal » ; « Annuler » reste.
  - L'écran n'a pas de « siège ».
- Bande (dans cet ordre) :
  1. `<li><b class="marque marque--nouveau">Nouvel écran</b> · N1.1 · fenêtre « Indiquer comme établissement principal », ouverte par le geste « Indiquer comme principal » d’un établissement de la liste : l’établissement principal est une indication, un seul à la fois par société, que le propriétaire ou l’administrateur autorisé change après cette confirmation (societe-et-etablissements.md l. 96 ; comptes-et-equipe.md l. 45).</li>`
  2. `<li><b>Ajout</b> · l’écran dit établissement principal, jamais siège : l’indication ne change ni le siège lu au répertoire Sirene, ni le territoire du siège, ni l’établissement compris du forfait ; chaque changement s’inscrit au journal d’audit de la société, avec l’ancien et le nouveau (societe-et-etablissements.md l. 96, QW15-1).</li>`
  3. `<li><b>Ajout</b> · un établissement cédé ne devient pas l’établissement principal : son geste ne lui est pas offert (achats-et-stock.md l. 93).</li>`
  4. `<li><b>Retiré</b> · le choix de la fermeture et le code de la double authentification de la fenêtre recopiée : aucune règle ne les demande pour ce geste.</li>`
  5. `<li><b>Données fixes</b> · SAS Maison Ferrand ; Lyon · Les Halles est l’établissement principal avant le geste ; la fenêtre s’ouvre depuis Fort-de-France · Martinique.</li>`

### W15a-2 · Fenêtre « Changer de SIRET »

- Départ : `images-module-1d/images-module-24-E24.5-fermer-un-etablissement-fenetre.html`
- Page nouvelle : `images-module-1b/N1.2-etablissements-changer-de-siret.html`
- Façon : nouveau. `<title>` : « Changer de SIRET : fenêtre ». Ajoute `.marque` et `.marque--nouveau` si elles manquent.
- Compte : C. Ferrand, propriétaire de SAS Maison Ferrand, comme W15a-1.
- Écran (le reste de la page de départ ne change pas) :
  - Titre de la fenêtre : `<h2 class="fenetre__titre" id="titre-fenetre">Fermer l’établissement</h2>` → `<h2 class="fenetre__titre" id="titre-fenetre">Changer de SIRET</h2>`
  - Sous-titre de la fenêtre : `<p class="fenetre__sous-titre">Marigot · Boutique et location de voitures</p>` → `<p class="fenetre__sous-titre">Lyon · Les Halles</p>`
  - Première phrase du corps : `<p class="p21-sous">Marigot · Boutique et location de voitures · MAR.</p>` → `<p class="p21-sous">SIRET actuel : 007 788 995 00012. Choisissez le SIRET du nouvel emplacement, lu au répertoire Sirene pour votre société.</p>`
  - Premier bouton radio, coché : « Fermeture temporaire » → « Cave Ferrand » ; sa phrase « L’établissement se rouvre quand vous le décidez. » → « 5 place des Terreaux, 69001 Lyon · SIRET 007 788 995 00038 · Métropole ».
  - Second bouton radio, grisé (`disabled=""` sur son champ) : « Cessation d’activité » → « Sans enseigne » ; sa phrase « L’établissement ferme pour toujours. » → « 12 avenue du Général de Gaulle, 97300 Cayenne · SIRET 007 788 995 00053 · Guyane : un autre territoire. Ce déménagement passe par un nouvel établissement. »
  - Cadre d'ajout de l'alerte, qui se retire avec sa balise de fin : `<div class="ajout ajout--sans-marge" data-etiquette="Ajout"><div class="alerte alerte--info" role="alert">` → `<div class="alerte alerte--info" role="alert">`
  - Texte de l'alerte : `<p><b>Il n’est plus compté dans votre abonnement après ce jour : le 03/12/2027 est le dernier jour compté.</b></p>` → `<p><b>Le changement prend effet aujourd’hui : Lyon · Les Halles garde son historique, sous le SIRET 007 788 995 00038.</b></p><p>L’ancien SIRET reste réservé à votre société. L’adresse de réception de vos factures électroniques passe au nouveau SIRET le même jour.</p>`
  - Retirée de l'écran : la confirmation, `<div class="confirmation">…`, avec son champ « Code de votre application d’authentification » et son aide « Confirmez l’enregistrement avec le code à 6 chiffres. Sans double authentification, PILIQI demande votre mot de passe. »
  - Pied : le bouton principal « Fermer l’établissement » → « Changer de SIRET » ; « Annuler » reste.
- Bande (dans cet ordre) :
  1. `<li><b class="marque marque--nouveau">Nouvel écran</b> · N1.2 · fenêtre « Changer de SIRET », ouverte par le geste du même nom d’un établissement de la liste : le nouveau SIRET se choisit parmi ceux que le répertoire Sirene donne pour la société, et le changement prend effet le jour même, sur le même établissement, avec son historique (societe-et-etablissements.md l. 105 ; inscription-et-verification.md l. 53).</li>`
  2. `<li><b>Ajout</b> · un SIRET d’un autre territoire ne se choisit pas : le territoire fixé au premier contrôle ne change plus, et ce déménagement passe par un nouvel établissement (inscription-et-verification.md l. 54 ; societe-et-etablissements.md l. 105).</li>`
  3. `<li><b>Ajout</b> · l’ancien SIRET reste réservé ; l’adresse de réception des factures électroniques passe au nouveau SIRET le même jour (societe-et-etablissements.md l. 105 ; facture-electronique.md l. 25).</li>`
  4. `<li><b>Ajout</b> · le geste est au propriétaire et à l’administrateur autorisé qui a l’accès à tous les établissements ; un établissement cédé ne change plus de SIRET ; l’« À faire » de l’espace de la société dit ensuite le déménagement d’un établissement qui a un livre de police ouvert (comptes-et-equipe.md l. 45 ; achats-et-stock.md l. 93 ; livre-de-police-et-occasion.md l. 24).</li>`
  5. `<li><b>Retiré</b> · le choix de la fermeture et le code de la double authentification de la fenêtre recopiée : aucune règle ne les demande pour ce geste.</li>`
  6. `<li><b>Données fixes</b> · les deux SIRET proposés sont ceux que la création d’un établissement lit déjà au répertoire Sirene pour SAS Maison Ferrand ; la fenêtre s’ouvre depuis Lyon · Les Halles.</li>`

### W15a-3 · Fenêtre « Redonner l’accès » d'un compte de l'équipe

- Départ : `images-module-1/B-cocher-je-vends.html`
- Page nouvelle : `images-module-1b/N1.3-equipe-redonner-l-acces.html`
- Façon : nouveau. La page de départ n'a pas de bande : ajoute l'`<aside>` et sa CSS (voir « Pages sans bande »), et `.marque`, `.marque--nouveau`. `<title>` : « Redonner l’accès · A. Vidal ».
- Compte : C. Ferrand, propriétaire, dans l'établissement Lyon · Les Halles (« Équipe de l’établissement »), comme la page de départ.
- Écran (le reste de la page de départ ne change pas) :
  - Description de la page : `content="PILIQI · module 1 · image proposée de l’écran « Cocher « Je vends moi-même ici » », à accepter par l’éditeur."` → `content="PILIQI · module 1 · image proposée de l’écran « Redonner l’accès », à accepter par l’éditeur."`
  - Titre de la fenêtre : `<h2 class="fenetre__titre" id="titre-fenetre">Cocher « Je vends moi-même ici »</h2>` → `<h2 class="fenetre__titre" id="titre-fenetre">Redonner l’accès</h2>`
  - Sous-titre de la fenêtre : `<p class="fenetre__sous-titre">Lyon · Les Halles</p>` → `<p class="fenetre__sous-titre">A. Vidal · Observateur · 82876040</p>`
  - Retirée de l'écran : la rangée `<div class="avantages" aria-label="Ce qu’elle vous donne ici">…`, avec « Tickets et factures », « Encaissements », « Bons d’avoir », « Vente sans stock » et « Caisse personnelle ».
  - Retiré de l'écran : le champ du mot de passe du propriétaire, `<div class="champ"><label class="champ__libelle" for="champ-mdp">…`, en entier.
  - À sa place, d'abord deux tuiles de choix, recopiées des tuiles du rôle de `images-module-1/B-autorisations-observateur.html`, chacune avec son bouton radio caché (classe sr, nom presence), son icône, son nom, son détail et son rond, la première cochée. Conteneur : `<div class="tuiles-choix" role="radiogroup" aria-label="La personne">`. Tuiles, dans cet ordre :
    - nom : « A. Vidal est là » · détail : « La personne tape elle-même son nouveau mot de passe, ici, sur votre écran. » ;
    - nom : « A. Vidal n’est pas là » · détail : « Son mot de passe redevient son identifiant, 82876040 : il ne sert qu’à une connexion, depuis un poste reconnu de Lyon · Les Halles, où la personne choisit le sien. »
  - Puis le champ de la première tuile, dans le balisage du champ retiré : `<div class="champ"><label class="champ__libelle" for="champ-nouveau">Nouveau mot de passe, tapé par A. Vidal</label><input class="champ__saisie" id="champ-nouveau" type="password" value="Terreaux-Velo-42" autocomplete="new-password"><p class="champ__aide">Au moins 8 caractères, dont trois des quatre sortes (majuscules, minuscules, chiffres, caractères spéciaux), ou au moins 15 caractères ; jamais l’identifiant, ni un seul caractère répété, ni une suite de chiffres.</p></div>`
  - Pied : le bouton principal « Cocher » → « Redonner l’accès » ; « Annuler » reste.
- Bande (dans cet ordre) :
  1. `<li><b class="marque marque--nouveau">Nouvel écran</b> · N1.3 · fenêtre « Redonner l’accès », ouverte par le geste du même nom sur un compte de l’équipe : la personne présente tape elle-même son nouveau mot de passe sur l’écran de qui le redonne ; absente, son mot de passe redevient son identifiant (connexion-et-securite.md l. 81 ; connexion-et-securite.md l. 80).</li>`
  2. `<li><b>Ajout</b> · le geste est au propriétaire pour tout compte, au responsable de l’établissement pour un vendeur ou un observateur, et à l’administrateur que la règle autorise, dans sa portée (connexion-et-securite.md l. 80 ; comptes-et-equipe.md l. 41 ; comptes-et-equipe.md l. 74).</li>`
  3. `<li><b>Ajout</b> · le nouveau mot de passe suit la règle des mots de passe choisis, rappelée sous le champ (connexion-et-securite.md l. 62).</li>`
  4. `<li><b>Ajout</b> · absente, la personne n’ouvre son compte avec son identifiant qu’une fois, depuis un poste reconnu de son établissement, et y choisit le sien ; la liste de l’équipe dit alors que le mot de passe est encore l’identifiant (connexion-et-securite.md l. 70 ; connexion-et-securite.md l. 74 ; connexion-et-securite.md l. 71).</li>`
  5. `<li><b>Retiré</b> · les autorisations de vente et le mot de passe du propriétaire de la fenêtre recopiée : aucune règle ne redemande son mot de passe pour ce geste.</li>`
  6. `<li><b>Données fixes</b> · A. Vidal, observateur de Lyon · Les Halles, identifiant 82876040, comme la liste de l’équipe ; le mot de passe tapé est inventé.</li>`

### W15a-4 · Galerie des ajouts de la partie 1

- Galerie : `images-module-1b/index.html`
- Chapeau : « 8 ajouts, 1 correction proposée, 12 pages aux données fixes. » → « 8 ajouts, 1 correction proposée, 12 pages aux données fixes ; puis 3 écrans nouveaux, sans page de départ. »
- Sommaire, après « Écrans nouveaux » (le titre de groupe `<li class="sommaire__groupe">Écrans nouveaux</li>`, qui s'ajoute juste avant `<li class="sommaire__groupe">Corrections proposées</li>`) : `<li><a href="#N1.1-etablissements-indiquer-comme-principal">N1.1 · Établissements : indiquer comme principal</a></li>`, `<li><a href="#N1.2-etablissements-changer-de-siret">N1.2 · Établissements : changer de SIRET</a></li>`, `<li><a href="#N1.3-equipe-redonner-l-acces">N1.3 · Équipe : redonner l’accès</a></li>`.
- Groupe « Écrans nouveaux », après la dernière carte de D1.2 et avant `<h2 class="groupe">Corrections proposées</h2>` : son titre de groupe et son chapeau, dans le style des groupes voisins, « Écrans nouveaux » et « Écran que les règles demandent et qu’aucune image ne montrait, dessiné en entier. », puis trois cartes `<section class="ecran" id="<nom>">` comme les cartes voisines (titre, étiquette « Nouvel écran », nom du fichier, la phrase donnée et « Ouvrir la page », quatre figures), sans bloc « Tel qu’il est » :
  - N1.1-etablissements-indiquer-comme-principal · « N1.1 · Établissements : indiquer comme principal » · phrase « La confirmation du geste : l’établissement principal est une simple indication, un seul à la fois. » ;
  - N1.2-etablissements-changer-de-siret · « N1.2 · Établissements : changer de SIRET » · phrase « Le nouveau SIRET lu au répertoire Sirene, pris le jour même ; un autre territoire passe par un nouvel établissement. » ;
  - N1.3-equipe-redonner-l-acces · « N1.3 · Équipe : redonner l’accès » · phrase « La personne présente tape son nouveau mot de passe ; absente, il redevient son identifiant. »

---

## Lot W15b

Quatre écrans nouveaux de l'expert-comptable déclaré, façon nouveau, dans `images-module-16/` : la page « Justificatifs », puis les trois fenêtres qu'ouvrent les boutons de la pièce sélectionnée sur la page « Pièces » : « Joindre à une écriture », « Joindre à une opération bancaire » et « Classer sans écriture ». Puis la galerie de la partie 16.

Données fixes communes (de `images-module-16/N16.1-pieces-expert-comptable-declare.html`) :
- société : SARL Troc Multimédia (TROC MULTIMÉDIA, SIREN 006 679 310), propriétaire J. Masson ; expert-comptable déclaré : Jean P., Cabinet Voisin ; exercice 2027, mois de novembre 2027 ; date du jour : le 03/12/2027 ;
- pièce sélectionnée : la facture électronique reçue de Lambert Avocats, FA-2027-088, du 29/11/2027, 1 000,00 € HT, TVA 200,00 €, 1 200,00 € TTC ;
- compte de banque : « Compte courant · •••• 7305 ».
- Fenêtres de W15b-2 à W15b-4 : chacune s'ouvre sur la page « Pièces », qui ne change pas ; elle se place juste après la zone principale, `</main></div>`, dans le balisage de la fenêtre de `images-module-16/F16.12-affecter-mettre-en-attente.html` (voile, tête avec son icône et le bouton « Fermer », corps, pied), avec, dans le corps, les seuls composants de la page : `.liste-donnees`, le tableau `.tw compact` et `table.t`, les puces `.chip`, `.alerte`, `.champ` et `p.muted`.
- Captures, depuis EC : `bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W15b images-module-16 N16.1-justificatifs-expert-comptable-declare N16.1-joindre-a-une-ecriture N16.1-joindre-a-une-operation-bancaire N16.1-classer-sans-ecriture`
- LISEZMOI : `images-module-1d/LISEZMOI-ECH-W15b.md`, cinq lignes (les quatre pages et la galerie).

### W15b-1 · Page « Justificatifs » de l'expert-comptable déclaré

- Départ : `images-module-16/N16.1-pieces-expert-comptable-declare.html`
- Page nouvelle : `images-module-16/N16.1-justificatifs-expert-comptable-declare.html`
- Façon : nouveau. `<title>` : « Justificatifs · expert-comptable déclaré ». Ajoute `.marque` et `.marque--nouveau` si elles manquent.
- Compte : Jean P., expert-comptable déclaré de SARL Troc Multimédia (Cabinet Voisin), dans l'espace de la société, comme la page de départ.
- Écran (le reste de la page de départ ne change pas) :
  - Description de la page : `content="PILIQI · partie 12 · image proposée de l’écran « Pièces · expert-comptable déclaré », à accepter par l’éditeur."` → `content="PILIQI · partie 12 · image proposée de l’écran « Justificatifs · expert-comptable déclaré », à accepter par l’éditeur."`
  - Titre de la page : `<h1>Pièces</h1><p class="sub">Troc Multimédia · les pièces qui attendent un geste, comme dans le dossier d’un cabinet lié</p>` → `<h1>Justificatifs</h1><p class="sub">Troc Multimédia · les dépôts de la société que vous lisez, mois par mois ; leurs gestes se font depuis « Pièces »</p>`
  - Menu, entrée Pièces, qui n'est plus l'entrée en cours : `<button class="ni on" type="button"><svg aria-hidden="true" class="i" height="18" viewbox="0 0 24 24" width="18"><path d="M6 3h8l4 4v14H6z"></path><path d="M14 3v4h4"></path></svg><span class="nl">Pièces</span></button>` → `<button class="ni" type="button"><svg aria-hidden="true" class="i" height="18" viewbox="0 0 24 24" width="18"><path d="M6 3h8l4 4v14H6z"></path><path d="M14 3v4h4"></path></svg><span class="nl">Pièces</span></button>`
  - Menu, entrée Justificatifs, qui devient l'entrée en cours : `<button class="ni" type="button"><svg aria-hidden="true" class="i" height="18" viewbox="0 0 24 24" width="18"><path d="M6 3h8l4 4v14H6z"></path><path d="M14 3v4h4"></path></svg><span class="nl">Justificatifs</span></button>` → `<button class="ni on" type="button"><svg aria-hidden="true" class="i" height="18" viewbox="0 0 24 24" width="18"><path d="M6 3h8l4 4v14H6z"></path><path d="M14 3v4h4"></path></svg><span class="nl">Justificatifs</span></button>`
  - Filtres, qui restent avec leurs valeurs : `<label class="fl "><span>Exercice</span><select name="exo"><option selected>Exercice 2027</option><option>Exercice 2026</option></select></label><label class="fl "><span>Mois</span><select name="mois"><option selected>novembre 2027</option>`
  - Retirés de l'écran : les boutons « À traiter · 4 », « Classées · 6 » et « Toutes · 10 ».
  - Retirée de l'écran : la carte `<section class="card"><div class="ch"><h3>Pièces du mois</h3></div>…`, en entier, avec « 41 documents de PILIQI comptabilisés d’eux-mêmes ce mois » et « 2 pièces d’octobre sans écriture ».
  - Retirée de l'écran : la carte `<section class="card"><div class="ch"><h3>Pièce sélectionnée</h3></div>…`, en entier, avec la facture de Lambert Avocats, sa proposition d'écriture, ses boutons « Importer en charge », « Joindre à une écriture », « Joindre à une opération bancaire », « Classer sans écriture » et « Poser une question », et sa phrase `<p class="muted" style="margin-top:6px">« Classer sans écriture » demande un motif écrit.</p>`.
  - Carte de la liste, son titre : `<div class="ch"><h3>Pièces à traiter</h3></div>` → `<div class="ch"><h3>Dépôts de novembre 2027</h3></div>`
  - En-tête du tableau : `<thead><tr><th class="">Pièce</th><th class="num">Montant</th><th class="">Note</th></tr></thead>` → `<thead><tr><th class="">Fichier</th><th class="">Dépôt</th><th class="">État</th><th class="">Télécharger</th></tr></thead>`
  - Retirées de l'écran : les quatre lignes « Lambert Avocats FA-2027-088 », « Énergie Nantes EN-1127 », « Assurance Atlantique AT-4410 » et « Journal de paie novembre », avec leurs montants et leurs notes.
  - À leur place, quatre lignes, chacune dans le balisage de la première : `<tr><td class="" data-l="Fichier"><b>loyer-novembre-2027.pdf</b></td><td class="" data-l="Dépôt">Hors d’une demande · déposé par J. Masson le 02/11/2027</td><td class="" data-l="État"><span class="chip ok s">Utilisé</span></td><td class="" data-l="Télécharger"><button type="button" class="b q s">Télécharger</button></td></tr>`
  - Les trois autres lignes, après elle, dans cet ordre :
    - « energie-nantes-EN-1127.pdf » · « Hors d’une demande · déposé par J. Masson le 03/11/2027 » · puce warn : « Nouveau » ;
    - « releve-banque-octobre-2027.pdf » · « Demande de documents du 05/11/2027 · déposé par J. Masson le 08/11/2027 » · puce ok : « Utilisé » ;
    - « assurance-atlantique-AT-4410.pdf » · « Hors d’une demande · déposé par J. Masson le 27/11/2027 » · puce warn : « Nouveau ».
  - Sous le tableau : `<p class="muted" style="margin-top:6px">Lecture seule : chaque fichier se télécharge en pièce jointe. Pour comptabiliser un dépôt, le joindre ou le classer, ouvrez « Pièces ».</p>`
- Bande (dans cet ordre) :
  1. `<li><b class="marque marque--nouveau">Nouvel écran</b> · N16.1 · page « Justificatifs » de l’expert-comptable déclaré : la liste en lecture, par mois, des dépôts de la société que l’expert-comptable déclaré lit, ceux d’une demande et, sous le partage des justificatifs déposés, ceux faits hors d’une demande, avec leur état, nouveau ou utilisé ; un dépôt retiré quitte la liste (cabinet-hors-des-etablissements.md l. 38, QW15-5 ; echanges-cabinet-client.md l. 28 ; isolation-cabinets.md l. 28).</li>`
  2. `<li><b>Ajout</b> · chaque fichier se télécharge en pièce jointe, jamais affiché dans une page de PILIQI ; les gestes sur un dépôt se font depuis la page des pièces (cabinet-hors-des-etablissements.md l. 38 ; emails-audit-fichiers.md l. 104 ; comptabilite.md l. 23).</li>`
  3. `<li><b>Retiré</b> · les filtres d’état, la carte des pièces du mois et la pièce sélectionnée : ils appartiennent à la page des pièces.</li>`
  4. `<li><b>Données fixes</b> · quatre dépôts de novembre 2027 de J. Masson, propriétaire de SARL Troc Multimédia ; les noms des fichiers sont inventés, ceux d’Énergie Nantes et d’Assurance Atlantique repris de la page des pièces.</li>`

### W15b-2 · Fenêtre « Joindre à une écriture »

- Départ : `images-module-16/N16.1-pieces-expert-comptable-declare.html`
- Page nouvelle : `images-module-16/N16.1-joindre-a-une-ecriture.html`
- Façon : nouveau. `<title>` : « Pièces · joindre à une écriture ». Ajoute `.marque` et `.marque--nouveau` si elles manquent.
- Compte : Jean P., expert-comptable déclaré, comme W15b-1.
- Écran (le reste de la page de départ ne change pas) :
  - Description de la page : `content="PILIQI · partie 12 · image proposée de l’écran « Pièces · expert-comptable déclaré », à accepter par l’éditeur."` → `content="PILIQI · partie 12 · image proposée de la fenêtre « Joindre à une écriture », à accepter par l’éditeur."`
  - Fenêtre, juste après la zone principale, comme celle de `images-module-16/F16.12-affecter-mettre-en-attente.html` : `</main></div><div class="voile voile--centre"><section aria-labelledby="titre-fenetre" aria-modal="true" class="fenetre fenetre--large" role="dialog">` ; ces seuls contenus, dans cet ordre :
    - titre « Joindre à une écriture » et sous-titre « Lambert Avocats · FA-2027-088 · 1 200,00 € » ;
    - texte : « Écritures enregistrées au brouillard sans pièce, marquées Pièce à indiquer : choisissez celle que cette facture justifie. » ;
    - tableau des écritures : `<thead><tr><th class=""></th><th class="">Date</th><th class="">Journal</th><th class="">Libellé</th><th class="num">Montant</th><th class="">État</th></tr></thead>` ;
    - première ligne, cochée : « 29/11/2027 », « CH », « Honoraires juridiques : contrat de dépôt-vente », « 1 200,00 € » et, en puce warn : « Pièce à indiquer » ;
    - seconde ligne : « 26/11/2027 », « OD », « Régularisation du loyer de novembre », « 950,00 € » et, en puce warn : « Pièce à indiquer » ;
    - texte : « Jointe, la facture devient la pièce de l’écriture : sa référence, FA-2027-088, et sa date, le 29/11/2027, passent dans l’écriture, qui peut alors se valider. » ;
    - texte : « Ce geste porte un jeton unique, lié à son contenu : un envoi répété ne joint jamais deux fois la même pièce. » ;
    - pied : « Annuler » (secondaire) et « Joindre la pièce » (principal).
- Bande (dans cet ordre) :
  1. `<li><b class="marque marque--nouveau">Nouvel écran</b> · N16.1 · fenêtre « Joindre à une écriture », ouverte depuis la pièce sélectionnée : la pièce devient celle d’une écriture enregistrée au brouillard sans pièce ; sa référence et sa date passent dans l’écriture, qui peut alors se valider (comptabilite.md l. 23 ; comptabilite.md l. 29 ; comptabilite.md l. 30).</li>`
  2. `<li><b>Ajout</b> · la pièce jointe à une écriture porte son jeton et s’inscrit au journal d’audit de la société (demandes-repetees.md l. 20).</li>`
  3. `<li><b>Données fixes</b> · la facture de Lambert Avocats de la pièce sélectionnée ; les deux écritures au brouillard sont inventées.</li>`

### W15b-3 · Fenêtre « Joindre à une opération bancaire »

- Départ : `images-module-16/N16.1-pieces-expert-comptable-declare.html`
- Page nouvelle : `images-module-16/N16.1-joindre-a-une-operation-bancaire.html`
- Façon : nouveau. `<title>` : « Pièces · joindre à une opération bancaire ». Ajoute `.marque` et `.marque--nouveau` si elles manquent.
- Compte : Jean P., expert-comptable déclaré, comme W15b-1.
- Écran (le reste de la page de départ ne change pas) :
  - Description de la page : `content="PILIQI · partie 12 · image proposée de l’écran « Pièces · expert-comptable déclaré », à accepter par l’éditeur."` → `content="PILIQI · partie 12 · image proposée de la fenêtre « Joindre à une opération bancaire », à accepter par l’éditeur."`
  - Fenêtre, juste après la zone principale, comme celle de `images-module-16/F16.12-affecter-mettre-en-attente.html` : `</main></div><div class="voile voile--centre"><section aria-labelledby="titre-fenetre" aria-modal="true" class="fenetre fenetre--large" role="dialog">` ; ces seuls contenus, dans cet ordre :
    - titre « Joindre à une opération bancaire » et sous-titre « Lambert Avocats · FA-2027-088 · 1 200,00 € » ;
    - texte : « Opérations sans pièce des comptes que vous voyez : celles de 1 200,00 € d’abord, puis celles de novembre 2027. » ;
    - tableau des opérations : `<thead><tr><th class=""></th><th class="">Date</th><th class="">Compte</th><th class="">Libellé</th><th class="num">Montant</th></tr></thead>` ;
    - rangée de groupe « Du même montant », puis la ligne cochée : « 01/12/2027 », « Compte courant · •••• 7305 », « PRLV SEPA LAMBERT AVOCATS » et « − 1 200,00 € » ;
    - rangée de groupe « De novembre 2027 », puis deux lignes : « 26/11/2027 », « Compte courant · •••• 7305 », « CB FOURNITURES BUREAU NANTES » et « − 86,40 € » ; « 18/11/2027 », « Compte courant · •••• 7305 », « VIR SEPA LOYER NOVEMBRE » et « − 950,00 € » ;
    - texte : « Le choix joint la facture à l’opération et à l’écriture de son affectation, sans rien créer d’autre. » ;
    - texte : « Ce geste porte un jeton unique, lié à son contenu : un envoi répété ne joint jamais deux fois la même pièce. » ;
    - pied : « Annuler » (secondaire) et « Joindre la pièce » (principal).
- Bande (dans cet ordre) :
  1. `<li><b class="marque marque--nouveau">Nouvel écran</b> · N16.1 · fenêtre « Joindre à une opération bancaire », ouverte depuis la pièce sélectionnée : PILIQI propose les opérations sans pièce des comptes de banque que la personne voit, celles du montant de la pièce d’abord, puis celles de son mois (comptabilite-cloture-banque-et-tresorerie.md l. 36, QW15-15 ; comptabilite.md l. 23).</li>`
  2. `<li><b>Ajout</b> · le choix joint la pièce à l’opération et à l’écriture de son affectation, sans rien créer d’autre ; le geste porte son jeton et s’inscrit au journal d’audit de la société (comptabilite-cloture-banque-et-tresorerie.md l. 36 ; demandes-repetees.md l. 20).</li>`
  3. `<li><b>Données fixes</b> · la facture de Lambert Avocats de la pièce sélectionnée ; le compte et les trois opérations sont inventés.</li>`

### W15b-4 · Fenêtre « Classer sans écriture »

- Départ : `images-module-16/N16.1-pieces-expert-comptable-declare.html`
- Page nouvelle : `images-module-16/N16.1-classer-sans-ecriture.html`
- Façon : nouveau. `<title>` : « Pièces · classer sans écriture ». Ajoute `.marque` et `.marque--nouveau` si elles manquent.
- Compte : Jean P., expert-comptable déclaré, comme W15b-1.
- Écran (le reste de la page de départ ne change pas) :
  - Description de la page : `content="PILIQI · partie 12 · image proposée de l’écran « Pièces · expert-comptable déclaré », à accepter par l’éditeur."` → `content="PILIQI · partie 12 · image proposée de la fenêtre « Classer sans écriture », à accepter par l’éditeur."`
  - Fenêtre, juste après la zone principale, comme celle de `images-module-16/F16.12-affecter-mettre-en-attente.html` : `</main></div><div class="voile voile--centre"><section aria-labelledby="titre-fenetre" aria-modal="true" class="fenetre fenetre--large" role="dialog">` ; ces seuls contenus, dans cet ordre :
    - titre « Classer sans écriture » et sous-titre « Lambert Avocats · FA-2027-088 · 1 200,00 € » ;
    - champ « Motif * », sur trois lignes, valeur : « Facture reçue en double : la même facture est déjà comptabilisée le 29/11/2027. » ;
    - aide : « Obligatoire pour classer une pièce sans écriture. » ;
    - texte : « Ce geste porte un jeton unique, lié à son contenu : un envoi répété ne classe jamais deux fois la même pièce. » ;
    - pied : « Annuler » (secondaire) et « Classer sans écriture » (principal).
  - Le champ s'écrit dans le balisage du champ de motif de la mise en attente de F16.12, sans le cadre de correction : `<textarea class="champ__saisie" id="motif" name="motif" rows="3">`.
- Bande (dans cet ordre) :
  1. `<li><b class="marque marque--nouveau">Nouvel écran</b> · N16.1 · fenêtre « Classer sans écriture », ouverte depuis la pièce sélectionnée : une pièce se classe avec un motif écrit, obligatoire (comptabilite.md l. 23).</li>`
  2. `<li><b>Ajout</b> · le classement d’une pièce porte son jeton et s’inscrit au journal d’audit de la société (demandes-repetees.md l. 20).</li>`
  3. `<li><b>Données fixes</b> · la facture de Lambert Avocats de la pièce sélectionnée ; le motif est inventé.</li>`

### W15b-5 · Galerie de la partie 16

- Galerie : `images-module-16/index.html`
- Chapeau : « 71 pages » → « 75 pages » ; « (284 images » → « (300 images » ; « 19 écrans nouveaux » → « 23 écrans nouveaux ».
- Groupe « Écrans nouveaux », après la dernière carte de N16.1 et avant `<h3 id="sec-N16.2"` : quatre cartes `<section class="ecran" id="<nom>">` comme les cartes voisines (titre, étiquette « Nouvel écran », nom du fichier, la phrase donnée et « Ouvrir la page », quatre figures) :
  - N16.1-justificatifs-expert-comptable-declare · « Justificatifs · expert-comptable déclaré » · phrase « Les dépôts de la société, mois par mois, en lecture, avec leur état ; chaque fichier se télécharge. » ;
  - N16.1-joindre-a-une-ecriture · « Pièces · joindre à une écriture » · phrase « La pièce devient celle d’une écriture enregistrée au brouillard sans pièce. » ;
  - N16.1-joindre-a-une-operation-bancaire · « Pièces · joindre à une opération bancaire » · phrase « Les opérations sans pièce, celles du même montant d’abord, puis celles du mois de la pièce. » ;
  - N16.1-classer-sans-ecriture · « Pièces · classer sans écriture » · phrase « La pièce se classe avec un motif écrit, obligatoire. »

---

## Lot W15c

Quatre pages des cabinets : la page « Portefeuille » de l'espace du cabinet et l'e-mail d'invitation à créer l'espace d'un cabinet, façon nouveau, dans `images-module-13/` ; la fiche d'un dossier dont l'équipe est validée et la fenêtre « Inviter votre expert-comptable » de la société, façon ajout-a-part, dans `images-module-1d/`, comme leurs pages de départ. Puis la galerie de la partie 13 (les deux pages de `images-module-1d/` n'y ont pas de carte).

Données fixes communes :
- cabinet : Cabinet Exemple (SIREN 009 900 119), propriétaire Claire D. ; date du jour : le vendredi 03/12/2027 ;
- société qui invite son expert-comptable : SARL Troc Multimédia (SIREN 006 679 310), propriétaire J. Masson ; son expert-comptable déclaré, Cabinet Voisin, n'a pas encore d'espace ; adresse saisie : contact@cabinet-voisin.example.
- Captures, depuis EC : `bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W15c images-module-13 N13.6-portefeuille-proprietaire EM13.1-email-invitation-a-creer-l-espace-du-cabinet`, puis `bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W15c images-module-1d images-module-13-R13.3-dossier-equipe-validee images-module-13-E13.2-inviter-votre-expert-comptable`
- LISEZMOI : `images-module-1d/LISEZMOI-ECH-W15c.md`, cinq lignes (les quatre pages et la galerie).

### W15c-1 · Page « Portefeuille » de l'espace du cabinet

- Départ : `images-module-13/R13.3-dossiers-proprietaire.html`
- Page nouvelle : `images-module-13/N13.6-portefeuille-proprietaire.html`
- Façon : nouveau. `<title>` : « Portefeuille · propriétaire ». Ajoute `.marque` et `.marque--nouveau` si elles manquent.
- Compte : Claire D., propriétaire de Cabinet Exemple, dans l'espace du cabinet, comme la page de départ.
- Écran (le reste de la page de départ ne change pas) :
  - Description de la page : `content="Liste des dossiers du cabinet pour son propriétaire."` → `content="Portefeuille du cabinet : les dossiers où sa propriétaire tient un rôle."`
  - Titre de la page : `<h1 class="titre-nu">Dossiers</h1>` → `<h1 class="titre-nu">Portefeuille</h1>`
  - Sous-titre : `<p class="entete-page__sous-titre">9 dossiers suivis par le cabinet · un clic ouvre le dossier.</p>` → `<p class="entete-page__sous-titre">8 dossiers où vous tenez un rôle · un clic ouvre le dossier.</p>`
  - Retiré de l'écran : `<div class="entete-page__actions">…`, avec son bouton « Nouveau dossier ».
  - Filtres : `<button class="filtre filtre--actif">Tous<span class="filtre__nombre">9</span></button>` → `<button class="filtre filtre--actif">Tous<span class="filtre__nombre">8</span></button>`
  - Filtre des dossiers liés : `<button class="filtre">Liés<span class="filtre__nombre">6</span></button>` → `<button class="filtre">Liés<span class="filtre__nombre">5</span></button>`
  - Retirée de l'écran : la ligne « SAS Maison Ferrand », en entier, `<div class="tab13__ligne" role="row">` du dossier 0702, où Claire D. ne tient aucun rôle.
  - Pied de la liste : `<p class="petit13">Affichage de 1 à 9 sur 9 dossiers · 50 par page.</p>` → `<p class="petit13">Affichage de 1 à 8 sur 8 dossiers · 50 par page.</p>`
  - Retirée de l'écran : la carte « Invitations et demandes », en entier, avec ses blocs « Demandes reçues des clients » et « Invitations envoyées », et leurs lignes « Garage Dubois » et « Atelier du Port ».
  - Menu, entrée Dossiers, qui reste au menu sans être l'entrée en cours : `<button class="ni on"><svg class="i" width="18" height="18" viewBox="0 0 24 24" aria-hidden="true"><path d="M3.75 21h16.5M4.5 3h15M5.25 3v18m13.5-18v18M9 6.75h1` → `<button class="ni"><svg class="i" width="18" height="18" viewBox="0 0 24 24" aria-hidden="true"><path d="M3.75 21h16.5M4.5 3h15M5.25 3v18m13.5-18v18M9 6.75h1`
  - Menu, entrée Portefeuille, qui devient l'entrée en cours : `<button class="ni"><svg class="i" width="18" height="18" viewBox="0 0 24 24" aria-hidden="true"><path d="M20.25 14.15v4.25c0 1.094-.787 2.036-1.872 2.18` → `<button class="ni on"><svg class="i" width="18" height="18" viewBox="0 0 24 24" aria-hidden="true"><path d="M20.25 14.15v4.25c0 1.094-.787 2.036-1.872 2.18`
- Bande (dans cet ordre) :
  1. `<li><b class="marque marque--nouveau">Nouvel écran</b> · N13.6 · page « Portefeuille » de l’espace du cabinet : les seuls dossiers où le membre tient lui-même un rôle, chacun avec son rôle et ce que lit la liste des dossiers, sans autre chiffre (ecrans.md l. 100, QW15-6 ; isolation-cabinets.md l. 33).</li>`
  2. `<li><b>Ajout</b> · la liste des dossiers reste celle de tous les dossiers que le membre ouvre, tous pour le propriétaire, et les deux entrées restent au menu (ecrans.md l. 100).</li>`
  3. `<li><b>Retiré</b> · le bouton « Nouveau dossier » de l’en-tête, la carte « Invitations et demandes » et la ligne du dossier 0702, où Claire D. n’a pas de rôle : le portefeuille n’a que ses dossiers (ecrans.md l. 100).</li>`
  4. `<li><b>Données fixes</b> · les huit dossiers de la liste des dossiers où Claire D. tient un rôle ; Tous 8, Liés 5.</li>`

### W15c-2 · Fiche d'un dossier : l'équipe validée

- Départ : `images-module-1d/images-module-13-R13.3-dossier-equipe-proposee.html`
- Page nouvelle : `images-module-1d/images-module-13-R13.3-dossier-equipe-validee.html`
- Façon : ajout-a-part. `<title>` : « Dossier · équipe validée ». Ajoute `.marque` et `.marque--ajout` si elles manquent.
- Compte : Claire D., propriétaire de Cabinet Exemple, comme la page de départ.
- Écran (le reste de la page de départ ne change pas) :
  - Description de la page : `content="Fiche d’un dossier tout juste lié, avec l’équipe proposée."` → `content="Fiche d’un dossier tout juste lié, avec l’équipe validée."`
  - Retiré de l'écran : `<div class="bandeau bandeau--danger">…`, avec « Ce dossier n’a pas encore d’équipe » et « Tant qu’aucun signataire n’est désigné, seules la collecte des pièces, la saisie en brouillard et les questions au client sont possibles. »
  - Titre de la carte : « Équipe proposée » → « Équipe du dossier ».
  - Texte sous l'équipe : `<p class="petit13" style="margin-top:10px">Le lien vient d’être accepté : le dossier n’a pas d’équipe. PILIQI propose Claire D., signataire, ou l’équipe d’un autre dossier. <b>Cette équipe ne vaut qu’une fois validée par vous</b> : aucun rôle ne se donne d’office.</p>` → `<p class="petit13" style="margin-top:10px">Équipe validée par Claire D. le 03/12/2027 à 10:15. Chaque rôle se donne ou se retire ensuite depuis Composer l’équipe.</p>`
  - Ce texte se cerne du cadre d'ajout de la page de départ (`<div class="ajout ajout--sans-marge" data-etiquette="Ajout">`).
  - Retirés de l'écran : les boutons « Valider cette équipe » et « Reprendre l’équipe de Atelier Morel » ; le bouton « Composer l’équipe » reste.
  - Établissement de facturation : « Cabinet Exemple · Lyon 2e (siège) » → « Cabinet Exemple · Lyon 2e ».
- Bande (dans cet ordre) :
  1. `<li><b class="marque marque--ajout">Ajout</b> · fiche du dossier après le geste qui valide l’équipe proposée : l’équipe ne vaut qu’une fois validée ; validée, elle devient l’équipe du dossier, et le bandeau d’un dossier sans signataire s’en va (equipe-du-cabinet.md l. 62 ; equipe-du-cabinet.md l. 33).</li>`
  2. `<li><b>Ajout</b> · la composition de l’équipe porte son jeton et s’inscrit au journal d’audit du cabinet ; chaque rôle se change ensuite depuis « Composer l’équipe » (demandes-repetees.md l. 23).</li>`
  3. `<li><b>Retiré</b> · « Valider cette équipe » et « Reprendre l’équipe de Atelier Morel » : l’équipe est validée.</li>`
  4. `<li><b>Changé</b> · « Cabinet Exemple · Lyon 2e (siège) » → « Cabinet Exemple · Lyon 2e » : l’écran dit établissement principal, jamais siège (societe-et-etablissements.md l. 96).</li>`
  5. `<li><b>Repris</b> · l’en-tête, le menu et les couleurs de images-module-13-R13.3-dossier-equipe-proposee, avec les corrections que dit sa bande.</li>`

### W15c-3 · Fenêtre « Inviter votre expert-comptable »

- Départ : `images-module-1d/images-module-13-E13.2-ajouter-une-personne.html`
- Page nouvelle : `images-module-1d/images-module-13-E13.2-inviter-votre-expert-comptable.html`
- Façon : ajout-a-part. `<title>` : « Cabinet comptable · inviter votre expert-comptable ». Ajoute `.marque` et `.marque--ajout` si elles manquent.
- Compte : J. Masson, propriétaire de SARL Troc Multimédia, dans l'espace de la société (« Cabinet comptable »), comme la page de départ.
- Écran (le reste de la page de départ ne change pas) :
  - Description de la page : `content="PILIQI · partie 12 · image proposée de l’écran « Cabinet comptable · ajouter une personne », à accepter par l’éditeur."` → `content="PILIQI · partie 12 · image proposée de l’écran « Cabinet comptable · inviter votre expert-comptable », à accepter par l’éditeur."`
  - La fenêtre est celle qu'ouvre le bouton « L’inviter à créer son espace », qui reste.
  - Titre de la fenêtre : `<h2 class="fenetre__titre" id="titre-fenetre">Ajouter une personne</h2>` → `<h2 class="fenetre__titre" id="titre-fenetre">Inviter votre expert-comptable</h2>`
  - Sous-titre de la fenêtre : `<p class="fenetre__sous-titre">Cabinet Voisin · expert-comptable déclaré</p>` → `<p class="fenetre__sous-titre">Cabinet Voisin · créer l’espace de son cabinet sur PILIQI</p>`
  - Retiré de l'écran : le champ `<div class="fi-fld full"><label class="lb" for="np-nom">Nom de la personne</label>…`, en entier.
  - Champ de l'adresse : `<label class="lb" for="np-mail">Adresse e-mail</label><input id="np-mail" class="fi-in" type="text" value="m.dupuis@cabinet-voisin.example">` → `<label class="lb" for="np-mail">Adresse e-mail de votre expert-comptable</label><input id="np-mail" class="fi-in" type="text" value="contact@cabinet-voisin.example">`
  - Texte sous le champ : `<p class="fi-desc">PILIQI lui envoie un lien, valable 7 jours, pour choisir son mot de passe et mettre en service la double authentification. Sa qualité n’est pas vérifiée par PILIQI.</p>` → `<p class="fi-desc">PILIQI envoie à cette adresse un e-mail qui nomme SARL Troc Multimédia et mène à la page d’inscription des cabinets, sans aucun lien qui ouvre votre société. Une invitation par adresse tous les 7 jours au plus. Une fois l’espace de son cabinet créé, c’est vous qui le désignez.</p>`
  - Retirée de l'écran : la confirmation, `<div class="confirmation">…`, avec son champ « Code de votre application d’authentification ».
  - Pied : le bouton principal « Envoyer le lien » → « Envoyer l’invitation » ; « Annuler » reste.
- Bande (dans cet ordre) :
  1. `<li><b class="marque marque--ajout">Ajout</b> · fenêtre « Inviter votre expert-comptable », ouverte par « L’inviter à créer son espace » : le propriétaire seul invite, à une adresse saisie, l’expert-comptable qui n’a pas encore d’espace à créer celui de son cabinet (cabinets.md l. 73, QW15-9).</li>`
  2. `<li><b>Ajout</b> · l’e-mail nomme la société et mène à la page publique d’inscription d’un cabinet, sans aucun lien qui ouvre la société ; une invitation par adresse et par 7 × 24 heures, comptée dans les plafonds d’e-mails, avec son jeton et son entrée au journal d’audit (cabinets.md l. 73 ; emails-audit-fichiers.md l. 15).</li>`
  3. `<li><b>Ajout</b> · le cabinet qui s’inscrit ne se lie pas de lui-même : la société le désigne (cabinets.md l. 73).</li>`
  4. `<li><b>Retiré</b> · le nom de la personne et le code de la double authentification de la fenêtre recopiée : aucune règle ne les demande pour ce geste.</li>`
  5. `<li><b>Repris</b> · l’en-tête, le menu et les couleurs de images-module-13-E13.2-ajouter-une-personne, avec les corrections que dit sa bande.</li>`

### W15c-4 · E-mail d'invitation à créer l'espace du cabinet

- Départ : `images-module-21/EM21.1-email-demande-qui-echoit.html`
- Page nouvelle : `images-module-13/EM13.1-email-invitation-a-creer-l-espace-du-cabinet.html`
- Façon : nouveau. `<title>` : « E-mail : invitation à créer l’espace du cabinet ». Ajoute `.marque` et `.marque--nouveau` si elles manquent.
- Compte : aucun (e-mail reçu à l'adresse saisie par la société).
- Écran (le reste de la page de départ ne change pas) :
  - Phrase au-dessus de l'e-mail : `<div class="p21-mail__enc">E-mail envoyé au propriétaire de la société huit jours avant l’échéance d’une demande</div>` → `<div class="p21-mail__enc">E-mail envoyé à l’adresse que le propriétaire d’une société a saisie pour inviter son expert-comptable</div>`
  - Destinataire : `<span>À : <b>S. Haddad</b> &lt;s.haddad@mobile-express.example&gt;</span>` → `<span>À : <b>contact@cabinet-voisin.example</b></span>`
  - Objet : `<span>Objet : <b>Une demande sur des données personnelles échoit le 11/12/2027</b></span>` → `<span>Objet : <b>SARL Troc Multimédia vous invite à créer l’espace de votre cabinet sur PILIQI</b></span>`
  - Corps : `<div class="p21-mail__corps"><p>Bonjour S. Haddad,</p><p>La demande de <b>Camille Roux</b> (accès · portabilité), reçue le 11/11/2027 par e-mail, échoit le <b>11/12/2027</b>, dans 8 jours.</p><p>C’est votre société qui répond : PILIQI suit l’échéance et vous aide à préparer l’export et la réponse.</p><a class="p21-mail__btn" href="#">Ouvrir la demande</a></div>` → `<div class="p21-mail__corps"><p>Bonjour,</p><p><b>SARL Troc Multimédia</b> vous invite à créer l’espace de votre cabinet sur PILIQI.</p><p>Cet e-mail ne donne accès à aucune donnée de la société. Une fois l’espace de votre cabinet créé, c’est SARL Troc Multimédia qui le désigne comme son expert-comptable.</p><a class="p21-mail__btn" href="#">Inscrire mon cabinet</a></div>`
  - Pied : `<div class="p21-mail__pied">Une prolongation de deux mois au plus se note avant l’échéance, avec son motif.</div>` → `<div class="p21-mail__pied">Vous recevez cet e-mail parce que le propriétaire de SARL Troc Multimédia a saisi votre adresse. Une société n’envoie qu’une invitation par adresse tous les 7 jours.</div>`
  - Expéditeur, qui reste : `<span>De : <b>PILIQI</b> &lt;ne-pas-repondre@piliqi.example&gt;</span>`
- Bande (dans cet ordre) :
  1. `<li><b class="marque marque--nouveau">Nouvel écran</b> · EM13.1 · e-mail d’invitation à créer l’espace d’un cabinet, envoyé à l’adresse saisie par le propriétaire de la société : il nomme la société et mène à la page publique d’inscription d’un cabinet, sans aucun lien qui ouvre la société (cabinets.md l. 73, QW15-9).</li>`
  2. `<li><b>Ajout</b> · le cabinet qui s’inscrit ne se lie pas de lui-même : la société le désigne ; une invitation par adresse et par 7 × 24 heures, comptée dans les plafonds d’e-mails (cabinets.md l. 73 ; emails-audit-fichiers.md l. 15).</li>`
  3. `<li><b>Données fixes</b> · adresse sur le domaine .example ; société et cabinet de la fenêtre d’invitation ; le texte autour de l’objet est écrit par Claude, à relire.</li>`

### W15c-5 · Galerie de la partie 13

- Galerie : `images-module-13/index.html`
- Chapeau : « 72 écrans » → « 74 écrans » ; « (288 images » → « (296 images » ; « 33 écrans nouveaux » → « 35 écrans nouveaux ».
- Sommaire, groupe « Écrans nouveaux », après « N13.5 · Invitation d’un cabinet » : `<li><a href="#sec-N13.6">N13.6 · Portefeuille</a></li>`, `<li><a href="#sec-EM13.1">EM13.1 · E-mail : invitation à créer l’espace du cabinet</a></li>`.
- Groupe « Écrans nouveaux », après la dernière carte de N13.5 et avant `<h3 id="sec-Q13.4"` : un titre `<h3 id="sec-N13.6">` dans le style des titres voisins, « N13.6 · Portefeuille — Les seuls dossiers où le membre tient un rôle, avec ce rôle. », puis la carte `N13.6-portefeuille-proprietaire`, titre « Portefeuille · propriétaire », étiquette « Nouvel écran », phrase « Les dossiers où Claire D., propriétaire du cabinet, tient un rôle, chacun avec ce rôle, sans autre chiffre. », comme les cartes voisines (nom du fichier, « Ouvrir la page », quatre figures) ; puis un titre `<h3 id="sec-EM13.1">` dans le style des titres voisins, « EM13.1 · E-mail : invitation à créer l’espace du cabinet — Envoyé à l’adresse saisie par une société, sans aucun lien qui l’ouvre. », puis la carte `EM13.1-email-invitation-a-creer-l-espace-du-cabinet`, titre « E-mail : invitation à créer l’espace du cabinet », étiquette « Nouvel écran », phrase « L’e-mail qui nomme la société et mène à la page d’inscription des cabinets. », comme les cartes voisines (nom du fichier, « Ouvrir la page », quatre figures).

---

## Lot W15d

Quatre écrans nouveaux, façon nouveau : dans `images-module-11/`, la fenêtre « Affecter » d'un remboursement à rapprocher, la fenêtre « Marquer sans objet » d'un travail d'inventaire et la fenêtre « Valider le travail » des dotations aux amortissements ; dans `images-module-20/`, la carte « Comptes bancaires à vérifier » après « Vérifié après appel ». Puis les galeries des parties 11 et 20.

Données fixes communes :
- société : SAS Mobile Express (MOBILE EXPRESS, SIREN 005 569 900), propriétaire S. Haddad, administrateur A. Bernard ; exercice 2027, terminé le 31/12/2027 ;
- banque : « Banque Exemple · compte professionnel » (de `images-module-11/N11.7-affecter-une-operation.html`) ;
- remboursement à rapprocher : avoir AV-MTR-2027-000014, Montreuil · Croix-de-Chavaux, par virement le 21/10/2027, 180,00 € (de `images-module-11/N11.7-remboursements-a-rapprocher.html`) ;
- dotations aux amortissements de 2027 : 11 162,42 €, de la liste des travaux d'inventaire, réparties en 3 780,00 € (28154), 3 232,42 € (28183) et 4 150,00 € (28184).
- Pages W15d-2 et W15d-3 : même liste des travaux d'inventaire, changée de la même façon ; chacune y change la fenêtre.
- Captures, depuis EC : `bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W15d images-module-11 N11.7-affecter-un-remboursement N11.9-sans-objet-avec-motif N11.9-valider-les-dotations`, puis `bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W15d images-module-20 N20.4-carte-apres-verifie-administrateur`
- LISEZMOI : `images-module-1d/LISEZMOI-ECH-W15d.md`, six lignes (les quatre pages et les deux galeries).

### W15d-1 · Fenêtre « Affecter un remboursement »

- Départ : `images-module-11/N11.7-remboursements-a-rapprocher.html`
- Page nouvelle : `images-module-11/N11.7-affecter-un-remboursement.html`
- Façon : nouveau. `<title>` : « Banque de la société · affecter un remboursement ». Ajoute `.marque` et `.marque--nouveau` si elles manquent.
- Compte : S. Haddad, propriétaire de SAS Mobile Express, dans l'espace de la société (« Banque »), comme la page de départ.
- Écran (le reste de la page de départ ne change pas) :
  - Phrase sous la liste : « 638,00 € au total, sur le compte 4674. » → « 638,00 € au total, sur le compte 4684. »
  - Fenêtre, juste après la zone principale, comme celle de `images-module-11/N11.7-affecter-une-operation.html` : `</main></div><div class="voile voile--centre"><section class="fenetre fenetre--large" role="dialog" aria-modal="true" aria-labelledby="titre-fenetre">` ; elle reprend sa tête, ses lectures, sa liste de propositions, son tableau, ses phrases grises et son pied, avec ces seuls contenus, dans cet ordre :
    - titre « Affecter un remboursement » et sous-titre « AV-MTR-2027-000014 · Montreuil · Croix-de-Chavaux » ;
    - lectures, dans le balisage des lectures de la fenêtre de départ : « Date » · « 21/10/2027 », « Mode » · « Virement », « Montant » · « 180,00 € », « Compte » · « 4684 · Remboursements aux clients à rapprocher » ;
    - phrase grise : « Propositions : opérations de débit de 180,00 €, datées du 21/10/2027 ou après, des comptes de la société. » ;
    - liste des propositions, une seule ligne, cochée comme dans la fenêtre de départ : « 25/10/2027 · VIR SEPA REMBOURSEMENT AV-MTR-2027-000014 · − 180,00 € » ;
    - tableau de l'écriture : `<thead><tr><th>Compte</th><th>Intitulé</th><th class="num">Débit</th><th class="num">Crédit</th></tr></thead>` ;
    - première ligne : « 4684 » · « Remboursements aux clients à rapprocher » · débit : « 180,00 » ;
    - seconde ligne : « 512 » · « Banque Exemple · compte professionnel » · crédit : « 180,00 » ;
    - phrase grise : « L’affectation se lettre avec le remboursement et le sort de la liste des remboursements à rapprocher. » ;
    - phrase grise du jeton, recopiée : « Chaque geste de ce formulaire porte un jeton unique, lié à son contenu : un envoi répété ne crée jamais deux fois la même écriture. » ;
    - pied : « Annuler » (secondaire) et « Affecter » (principal).
  - La fenêtre n'a pas de « Ajouter une part ».
- Bande (dans cet ordre) :
  1. `<li><b class="marque marque--nouveau">Nouvel écran</b> · N11.7 · fenêtre « Affecter un remboursement », ouverte par « Affecter » sur la liste des remboursements à rapprocher : PILIQI propose les opérations de débit du même montant, datées du jour du remboursement ou après (comptabilite-cloture-banque-et-tresorerie.md l. 38, QW15-7 ; comptabilite.md l. 64).</li>`
  2. `<li><b>Ajout</b> · l’affectation écrit au débit le compte que le remboursement a crédité, 4684, contre le compte de la banque, se lettre avec lui et le sort de la liste ; elle porte son jeton et s’inscrit au journal d’audit de la société (comptabilite-cloture-banque-et-tresorerie.md l. 38 ; comptabilite.md l. 62 ; demandes-repetees.md l. 20).</li>`
  3. `<li><b>Changé</b> · « 638,00 € au total, sur le compte 4674. » → « 638,00 € au total, sur le compte 4684. » : un remboursement par chèque ou par virement crédite le compte 4684 (comptabilite.md l. 62).</li>`
  4. `<li><b>Données fixes</b> · l’avoir AV-MTR-2027-000014, remboursé par virement le 21/10/2027, 180,00 €, de la liste ; l’opération du 25/10/2027 est inventée.</li>`

### W15d-2 · Fenêtre « Marquer sans objet » d'un travail d'inventaire

- Départ : `images-module-11/N11.9-valider-le-stock.html`
- Page nouvelle : `images-module-11/N11.9-sans-objet-avec-motif.html`
- Façon : nouveau. `<title>` : « Travaux d’inventaire · marquer sans objet ». Ajoute `.marque` et `.marque--nouveau` si elles manquent.
- Compte : S. Haddad, propriétaire de SAS Mobile Express, qui tient la comptabilité, comme la page de départ.
- Écran (le reste de la page de départ ne change pas) :
  - Bulle des écritures d'inventaire : « Chaque écriture d’inventaire est datée du dernier jour de l’exercice et, hors l’écriture du stock, s’extourne d’elle-même au premier jour de l’exercice suivant. » → « Chaque écriture d’inventaire est datée du dernier jour de l’exercice. »
  - Retiré de l'écran : le menu `<details class="menu-gestes">…` (deux fois), avec son seul geste, Sans objet, sur la ligne du stock de Vincennes · Château et sur celle des dotations aux amortissements ; le menu de la ligne des charges constatées d’avance reste.
  - Ligne des charges constatées d'avance, son travail : `<b>Charge constatée d’avance · logiciel de sauvegarde</b><span class="apercu__raison">Comptes 486 · Facture du 06/12/2027 · 12 mois</span>` → `<b>Charges constatées d’avance</b><span class="apercu__raison">Comptes 486 · Se saisissent à la main : PILIQI n’en calcule aucune.</span>`
  - Ligne des charges constatées d'avance, son montant : `<td class="num" data-l="Montant proposé">1 336,00 €</td>` → `<td class="num" data-l="Montant proposé"><span class="gris">–</span></td>`
  - Ligne des charges constatées d'avance : son bouton « Valider » se retire.
  - Dans la ligne « Produits constatés d’avance », dans la ligne « Dépréciation des stocks » et dans la ligne « Créances douteuses et provisions » : le tiret gris de la cellule des gestes devient le bouton secondaire « Reprendre ».
  - Titre de la fenêtre : `<h2 class="fenetre__titre" id="titre-fenetre">Valider le travail</h2>` → `<h2 class="fenetre__titre" id="titre-fenetre">Marquer sans objet</h2>`
  - Sous-titre de la fenêtre : `<p class="fenetre__sous-titre">Stock de marchandises · Vincennes · Château</p>` → `<p class="fenetre__sous-titre">Charges constatées d’avance · exercice 2027</p>`
  - Retirées de la fenêtre : les lectures `<div class="lectures">…` et le tableau `<div class="apercu apercu--defile"><table class="apercu__table"><thead><tr><th>Compte</th><th>Intitulé</th>…`, en entier.
  - Retiré de la fenêtre : le champ `<div class="champ"><label class="champ__libelle" for="compte">Montant compté</label>…`, avec son aide « Corrigez-le d’après votre comptage : PILIQI propose l’état du stock à la date de clôture. »
  - À leur place, au début du corps : `<div class="champ"><label class="champ__libelle" for="motif">Motif</label><textarea class="champ__saisie" id="motif" name="motif" rows="2">Aucune charge payée en 2027 ne couvre une période après le 31/12/2027.</textarea><p class="champ__aide">Obligatoire. Le travail se reprend jusqu’à l’arrêté des comptes.</p></div>`
  - La phrase grise du jeton reste : « Chaque geste de ce formulaire porte un jeton unique, lié à son contenu : un envoi répété ne crée jamais deux fois la même écriture. »
  - Pied : le bouton principal « Valider » → « Marquer sans objet » ; « Annuler » reste.
- Bande (dans cet ordre) :
  1. `<li><b class="marque marque--nouveau">Nouvel écran</b> · N11.9 · fenêtre « Marquer sans objet », ouverte par le geste du même nom sur un travail que PILIQI ne calcule pas, ici les charges constatées d’avance : un motif écrit, obligatoire ; le travail se reprend jusqu’à l’arrêté des comptes (comptabilite-cloture-banque-et-tresorerie.md l. 30, QW15-8).</li>`
  2. `<li><b>Ajout</b> · le geste est à qui valide les travaux d’inventaire ; il porte son jeton et s’inscrit au journal d’audit de la société (comptabilite-cloture-banque-et-tresorerie.md l. 30 ; comptabilite.md l. 21 ; demandes-repetees.md l. 20).</li>`
  3. `<li><b>Retiré</b> · le menu du geste sans objet sur l’écriture du stock et sur les dotations : elles se valident ou se corrigent, jamais sans objet (comptabilite-cloture-banque-et-tresorerie.md l. 30).</li>`
  4. `<li><b>Changé</b> · « Charge constatée d’avance · logiciel de sauvegarde » → « Charges constatées d’avance », sans montant proposé ni bouton de validation : elles se saisissent en écritures d’inventaire, PILIQI n’en calculant aucune (comptabilite-cloture-banque-et-tresorerie.md l. 33).</li>`
  5. `<li><b>Ajout</b> · « Reprendre » sur chaque travail sans objet, jusqu’à l’arrêté des comptes (comptabilite-cloture-banque-et-tresorerie.md l. 30).</li>`
  6. `<li><b>Changé</b> · la bulle ne dit plus qu’une écriture d’inventaire s’extourne d’elle-même : aucune règle ne le dit.</li>`

### W15d-3 · Fenêtre « Valider le travail » des dotations aux amortissements

- Départ : `images-module-11/N11.9-valider-le-stock.html`
- Page nouvelle : `images-module-11/N11.9-valider-les-dotations.html`
- Façon : nouveau. `<title>` : « Travaux d’inventaire · valider les dotations ». Ajoute `.marque` et `.marque--nouveau` si elles manquent.
- Compte : S. Haddad, comme W15d-2.
- Écran (le reste de la page de départ ne change pas) :
  - Bulle des écritures d'inventaire : « Chaque écriture d’inventaire est datée du dernier jour de l’exercice et, hors l’écriture du stock, s’extourne d’elle-même au premier jour de l’exercice suivant. » → « Chaque écriture d’inventaire est datée du dernier jour de l’exercice. »
  - Retiré de l'écran : le menu `<details class="menu-gestes">…` (deux fois), avec son seul geste, Sans objet, sur la ligne du stock de Vincennes · Château et sur celle des dotations aux amortissements ; le menu de la ligne des charges constatées d’avance reste.
  - Ligne des charges constatées d'avance, son travail : `<b>Charge constatée d’avance · logiciel de sauvegarde</b><span class="apercu__raison">Comptes 486 · Facture du 06/12/2027 · 12 mois</span>` → `<b>Charges constatées d’avance</b><span class="apercu__raison">Comptes 486 · Se saisissent à la main : PILIQI n’en calcule aucune.</span>`
  - Ligne des charges constatées d'avance, son montant : `<td class="num" data-l="Montant proposé">1 336,00 €</td>` → `<td class="num" data-l="Montant proposé"><span class="gris">–</span></td>`
  - Ligne des charges constatées d'avance : son bouton « Valider » se retire.
  - Dans la ligne « Produits constatés d’avance », dans la ligne « Dépréciation des stocks » et dans la ligne « Créances douteuses et provisions » : le tiret gris de la cellule des gestes devient le bouton secondaire « Reprendre ».
  - Sous-titre de la fenêtre : `<p class="fenetre__sous-titre">Stock de marchandises · Vincennes · Château</p>` → `<p class="fenetre__sous-titre">Dotations aux amortissements de 2027</p>`
  - Lecture du travail : `<span class="lecture__valeur">Stock de marchandises · Vincennes · Château</span>` → `<span class="lecture__valeur">Dotations aux amortissements de 2027</span>`
  - Lecture de la pièce : `<span class="lecture__valeur">État du stock au 31/12/2027 · Vincennes · Château</span>` → `<span class="lecture__valeur">Tableau des immobilisations de 2027</span>`
  - La lecture de la date, « 31/12/2027 · journal IN », reste.
  - Retirées de la fenêtre : les quatre lignes de l'écriture du stock, avec « Variation des stocks de marchandises » et « Stocks de marchandises » (deux fois chacune), et leur total « 88 770,00 ».
  - À leur place, dans le balisage des lignes retirées, cinq lignes, dans cet ordre, les montants au crédit dans des champs qui se corrigent (`class="champ__saisie champ__saisie--petit"`) :
    - « 6811 » · « Dotations aux amortissements des immobilisations incorporelles et corporelles » · débit : « 11 162,42 » ;
    - « 28154 » · « Amortissements du matériel industriel » · crédit, en saisie : « 3 780,00 » ;
    - « 28183 » · « Amortissements du matériel de bureau et informatique » · crédit, en saisie : « 3 232,42 » ;
    - « 28184 » · « Amortissements du mobilier » · crédit, en saisie : « 4 150,00 » ;
    - ligne de total : « Total » et « 11 162,42 », au débit et au crédit.
  - Retiré de la fenêtre : le champ `<div class="champ"><label class="champ__libelle" for="compte">Montant compté</label>…`, avec son aide « Corrigez-le d’après votre comptage : PILIQI propose l’état du stock à la date de clôture. »
  - À sa place : `<p class="phrase-grise">Amortissement linéaire au prorata des jours, sur une année de 360 jours, tiré du tableau des immobilisations : corrigez un montant si besoin.</p>`
  - La phrase grise du jeton, « Annuler » et « Valider » restent.
- Bande (dans cet ordre) :
  1. `<li><b class="marque marque--nouveau">Nouvel écran</b> · N11.9 · fenêtre « Valider le travail » des dotations aux amortissements : PILIQI propose l’écriture 6811 contre 28… au journal IN, que qui tient la comptabilité valide ou corrige (comptabilite-cloture-banque-et-tresorerie.md l. 33).</li>`
  2. `<li><b>Ajout</b> · PILIQI calcule seulement l’amortissement linéaire au prorata des jours, sur une année de 360 jours ; chaque montant au crédit se corrige (comptabilite-cloture-banque-et-tresorerie.md l. 33).</li>`
  3. `<li><b>Ajout</b> · la validation d’un travail d’inventaire porte son jeton et s’inscrit au journal d’audit de la société ; dans le dossier d’un cabinet lié, c’est le chef de mission qui valide les travaux d’inventaire (demandes-repetees.md l. 20 ; comptabilite.md l. 21).</li>`
  4. `<li><b>Retiré</b> · le menu du geste sans objet sur l’écriture du stock et sur les dotations : elles se valident ou se corrigent, jamais sans objet (comptabilite-cloture-banque-et-tresorerie.md l. 30).</li>`
  5. `<li><b>Changé</b> · « Charge constatée d’avance · logiciel de sauvegarde » → « Charges constatées d’avance », sans montant proposé ni bouton de validation : elles se saisissent en écritures d’inventaire, PILIQI n’en calculant aucune (comptabilite-cloture-banque-et-tresorerie.md l. 33).</li>`
  6. `<li><b>Données fixes</b> · 11 162,42 € de dotations, le montant de la liste, répartis en 3 780,00 €, 3 232,42 € et 4 150,00 € ; « Reprendre » sur chaque travail sans objet, et la bulle sans extourne, comme W15d-2.</li>`

### W15d-4 · Carte « Comptes bancaires à vérifier » après « Vérifié après appel »

- Départ : `images-module-1d/images-module-20-N20.4-carte-comptes-bancaires-a-verifier-administrateur.html`
- Page nouvelle : `images-module-20/N20.4-carte-apres-verifie-administrateur.html`
- Façon : nouveau. `<title>` : « Tableau de bord de la société : la carte après une facture vérifiée ». Ajoute `.marque` et `.marque--nouveau` si elles manquent.
- Compte : A. Bernard, administrateur de SAS Mobile Express, comme la page de départ.
- Écran (le reste de la page de départ ne change pas) :
  - Texte de la carte : `<p class="carte-afaire__texte"><b>Comptes bancaires à vérifier</b> · 1 compte à confirmer, 1 facture avec un autre compte</p>` → `<p class="carte-afaire__texte"><b>Comptes bancaires à vérifier</b> · 1 compte à confirmer</p>`
  - Retiré de l'écran : le groupe `<div class="p20-faire__g"><h4>Factures avec un autre compte</h4>…`, en entier, avec « Facture n° DM-2027-118452 · Distrimobile France · 02/12/2027 · Montreuil · Croix-de-Chavaux » et le bouton « Vérifié après appel ».
  - Le groupe « À confirmer », avec « Seul le propriétaire le confirme. », reste.
  - Retiré de l'écran : `<div id="ma-demonstration">…`, en entier, avec « Ma démonstration » et « Créer ma démonstration ».
- Bande (dans cet ordre) :
  1. `<li><b class="marque marque--nouveau">Nouvel écran</b> · N20.4 · la carte « Comptes bancaires à vérifier » après « Vérifié après appel » : la facture quitte la carte ; l’administrateur, qui ne confirme pas le compte, garde le seul groupe « À confirmer » (tableau-de-bord.md l. 44 ; facture-electronique.md l. 51).</li>`
  2. `<li><b>Ajout</b> · le geste porte son jeton et s’inscrit au journal d’audit de la société ; aucune règle ne demande de confirmation ni de message (demandes-repetees.md l. 29).</li>`
  3. `<li><b>Retiré</b> · « Ma démonstration » : la démonstration propre à une société n’existe plus (demonstration.md l. 18).</li>`
  4. `<li><b>Données fixes</b> · la facture DM-2027-118452 de Distrimobile France, vérifiée par A. Bernard le 03/12/2027 ; le compte •••• 7868 attend toujours le propriétaire.</li>`

### W15d-5 · Galerie de la partie 11

- Galerie : `images-module-11/index.html`
- Chapeau : « 125 écrans » → « 128 écrans » ; « (500 images » → « (512 images » ; « 99 pages d’écrans nouveaux » → « 102 pages d’écrans nouveaux ».
- Groupe « Écrans nouveaux », après la dernière carte de N11.7 et avant `<h3 id="sec-N11.8"` : la carte `N11.7-affecter-un-remboursement`, titre « Affecter un remboursement », étiquette « Nouveau », phrase « Les opérations de débit du même montant, datées du jour du remboursement ou après ; l’affectation solde le compte 4684 et sort le remboursement de la liste. », comme les cartes voisines (nom du fichier, « Ouvrir la page », quatre figures).
- Groupe « Écrans nouveaux », après la dernière carte de N11.9 et avant `<h3 id="sec-N11.10"` : deux cartes `<section class="ecran" id="<nom>">` comme les cartes voisines (titre, étiquette « Nouveau », nom du fichier, la phrase donnée et « Ouvrir la page », quatre figures) :
  - N11.9-sans-objet-avec-motif · « Travaux d’inventaire · marquer sans objet » · phrase « Un travail que PILIQI ne calcule pas se marque sans objet avec un motif écrit, et se reprend jusqu’à l’arrêté des comptes. » ;
  - N11.9-valider-les-dotations · « Travaux d’inventaire · valider les dotations » · phrase « L’écriture 6811 contre 28… proposée au journal IN, dont chaque montant se corrige. »

### W15d-6 · Galerie de la partie 20

- Galerie : `images-module-20/index.html`
- Chapeau : « 71 pages » → « 72 pages » ; « (284 images » → « (288 images » ; « 41 écrans nouveaux » → « 42 écrans nouveaux ».
- Groupe « Écrans nouveaux », après la dernière carte de N20.4 et avant `<h3 id="sec-N-N20.5"` : la carte `N20.4-carte-apres-verifie-administrateur`, titre « Tableau de bord de la société : la carte après une facture vérifiée », étiquette « Nouvel écran », phrase « La facture vérifiée après appel quitte la carte ; l’administrateur garde le compte à confirmer. », comme les cartes voisines (nom du fichier, « Ouvrir la page », quatre figures).

---

## Lot W15e

Cinq écrans nouveaux, façon nouveau : dans `images-module-17/`, l'onglet « TVA » d'un dossier après une relance du propriétaire, la page « Mon temps » avec une saisie corrigée, une retirée et une reprise dans une facture, la fenêtre « Retirer un compte de paiement des impôts » et les réglages fiscaux après ce retrait ; dans `images-module-15/`, l'onglet « Échanges » d'un dossier avec une question close et un fil clos. Puis les galeries des parties 17 et 15.

Données fixes communes :
- cabinet : Cabinet Exemple (SIREN 009 900 119) ; dossier 0427, SAS Atelier Morel, propriétaire J. Morel ; Paul R., chef de mission ; Inès B., au rôle de collaborateur comptable ; Claire D., propriétaire du cabinet et signataire du dossier 0427 ;
- société des comptes de paiement des impôts : SARL Troc Multimédia (SIREN 006 679 310), propriétaire J. Masson ; ses comptes : « Compte courant · SARL Troc Multimédia » (•••• 7305) et « Compte de TVA · SARL Troc Multimédia » (•••• 1190).
- Captures, depuis EC : `bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W15e images-module-17 R17.1-tva-relance-envoyee N17.4-mon-temps-corrigee-retiree-facturee N17.8-retirer-un-compte-de-paiement-fenetre N17.8-compte-de-paiement-retire`, puis `bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W15e images-module-15 R15.1-echanges-question-close-et-fil-clos`
- LISEZMOI : `images-module-1d/LISEZMOI-ECH-W15e.md`, sept lignes (les cinq pages et les deux galeries).

### W15e-1 · Onglet « TVA » : la relance du propriétaire envoyée

- Départ : `images-module-17/R17.1-tva-envoyee-pour-accord.html`
- Page nouvelle : `images-module-17/R17.1-tva-relance-envoyee.html`
- Façon : nouveau. `<title>` : « TVA · relance envoyée ». Ajoute `.marque` et `.marque--nouveau` si elles manquent.
- Compte : Paul R., chef de mission du dossier 0427, dans l'espace du cabinet, comme la page de départ.
- Écran (le reste de la page de départ ne change pas) :
  - Retiré de l'écran : le bouton « Relancer le client ».
  - Sous la question de J. Morel, à la place du bouton : `<div class="note17 note17--inf"><b>Accord relancé le 13/12/2027 à 16:10 par Paul R.</b> J. Morel a reçu de nouveau l’avis de la CA3, par la cloche et par un e-mail sans contenu.</div>`
  - Refus du jour, dans le conteneur des gestes, après cette note : `<div class="gestes13"><span class="geste-refuse13"><svg class="i" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg> Accord déjà relancé aujourd’hui : prochaine relance possible demain.</span></div>`
- Bande (dans cet ordre) :
  1. `<li><b class="marque marque--nouveau">Nouvel écran</b> · R17.1 · onglet « TVA » du dossier 0427 après « Relancer le client » : tant que l’accord manque, le chef de mission relance le propriétaire à la main, une fois par jour au plus et par CA3 ; aucune relance ne part d’elle-même (declaration-de-tva.md l. 36, QW15-10).</li>`
  2. `<li><b>Ajout</b> · la relance renvoie à J. Morel le même avis, par la cloche et par un e-mail sans contenu ; la note dit le jour, l’heure et l’auteur de la relance (declaration-de-tva.md l. 36).</li>`
  3. `<li><b>Retiré</b> · « Relancer le client », jusqu’au lendemain : une seule relance par jour et par CA3, comme pour les échanges (declaration-de-tva.md l. 36 ; echanges-cabinet-client.md l. 18).</li>`
  4. `<li><b>Ajout</b> · la relance, geste du circuit de la CA3, porte son jeton et s’inscrit au journal d’audit du cabinet et à celui de la société (demandes-repetees.md l. 26).</li>`
  5. `<li><b>Changé</b> · la relance n’envoie pas un message du dossier : elle renvoie l’avis du circuit de la CA3 (declaration-de-tva.md l. 36).</li>`

### W15e-2 · Page « Mon temps » : saisie corrigée, saisie retirée, saisie facturée

- Départ : `images-module-17/N17.4-mon-temps-saisie-et-semaine.html`
- Page nouvelle : `images-module-17/N17.4-mon-temps-corrigee-retiree-facturee.html`
- Façon : nouveau. `<title>` : « Mon temps · corrigée, retirée, facturée ». Ajoute `.marque` et `.marque--nouveau` si elles manquent.
- Compte : Inès B., membre de Cabinet Exemple au rôle de collaborateur comptable, dans l'espace du cabinet, comme la page de départ.
- Écran (le reste de la page de départ ne change pas) :
  - Semaine, ligne « Saisie des factures de novembre » : `<div data-l="Note" role="cell">Saisie des factures de novembre</div><div data-l="" role="cell" class="tab13__droite"><a class="bouton bouton--secondaire" href="#">Corriger</a><a class="bouton bouton--secondaire" href="#">Retirer</a></div>` → `<div data-l="Note" role="cell">Saisie des factures de novembre</div><div data-l="" role="cell" class="tab13__droite"><span class="petit13">Reprise dans une facture d’honoraires émise : elle ne se corrige ni ne se retire.</span></div>`
  - Semaine, ligne « Rapprochement » : `<div data-l="Durée" role="cell"><b>1 h 15</b></div>` → `<div data-l="Durée" role="cell"><b>1 h 45</b><span class="petit13">Corrigée le 02/12/2027 · avant : 1 h 15</span></div>`
  - Semaine, ligne « Bulletin de novembre » : `<div data-l="Durée" role="cell"><b>0 h 45</b></div><div data-l="Note" role="cell">Bulletin de novembre</div><div data-l="" role="cell" class="tab13__droite"><a class="bouton bouton--secondaire" href="#">Corriger</a><a class="bouton bouton--secondaire" href="#">Retirer</a></div>` → `<div data-l="Durée" role="cell"><s>0 h 45</s></div><div data-l="Note" role="cell">Bulletin de novembre</div><div data-l="" role="cell" class="tab13__droite"><span class="petit13">Retirée le 01/12/2027</span></div>`
  - Total : `<p class="petit13"><b>Total : 10 h 45</b></p>` → `<p class="petit13"><b>Total : 10 h 30</b> · hors la saisie retirée</p>`
  - Boutons qui restent sur les quatre autres lignes : « Corriger » et « Retirer ».
- Bande (dans cet ordre) :
  1. `<li><b class="marque marque--nouveau">Nouvel écran</b> · N17.4 · « Mon temps » d’Inès B. avec une saisie corrigée, une retirée et une reprise dans une facture d’honoraires émise : chacun corrige ou retire ses seules saisies, en ajout seul (equipe-du-cabinet.md l. 43, QW15-12).</li>`
  2. `<li><b>Ajout</b> · la correction garde l’ancienne valeur ; le retrait marque la saisie « Retirée le JJ/MM/AAAA » sans l’effacer, et le total ne la compte plus (equipe-du-cabinet.md l. 43).</li>`
  3. `<li><b>Ajout</b> · un temps repris dans une facture d’honoraires émise ne se corrige ni ne se retire : ses deux boutons laissent place à la phrase qui le dit (equipe-du-cabinet.md l. 43).</li>`
  4. `<li><b>Ajout</b> · la saisie, la correction et le retrait d’un temps passé portent chacun leur jeton et s’inscrivent au journal d’audit du cabinet (demandes-repetees.md l. 26).</li>`
  5. `<li><b>Données fixes</b> · 1 h 15 corrigée en 1 h 45 le 02/12/2027 ; le bulletin de novembre retiré le 01/12/2027 ; la saisie du 29/11 reprise dans une facture d’honoraires émise ; total 10 h 30.</li>`

### W15e-3 · Fenêtre « Retirer un compte de paiement des impôts »

- Départ : `images-module-17/N17.8-ajouter-un-compte-de-paiement-des-impots.html`
- Page nouvelle : `images-module-17/N17.8-retirer-un-compte-de-paiement-fenetre.html`
- Façon : nouveau. `<title>` : « Réglages fiscaux · retirer un compte ». Ajoute `.marque` et `.marque--nouveau` si elles manquent.
- Compte : J. Masson, propriétaire de SARL Troc Multimédia, dans l'administration de la société, comme la page de départ.
- Écran (sous la fenêtre, la page ne perd que ses deux boutons de modification) :
  - Sous la fenêtre, ligne du compte courant : `<small class="muted">Titulaire : SARL Troc Multimédia · •••• 7305</small></span><span><button class="b q s" type="button">Modifier</button>` → `<small class="muted">Titulaire : SARL Troc Multimédia · •••• 7305</small></span><span>`
  - Sous la fenêtre, ligne du compte de TVA : `<small class="muted">Titulaire : SARL Troc Multimédia · •••• 1190</small></span><span><button class="b q s" type="button">Modifier</button>` → `<small class="muted">Titulaire : SARL Troc Multimédia · •••• 1190</small></span><span>`
  - Titre de la fenêtre : `<h2 class="fenetre__titre" id="titre-fenetre">Ajouter un compte de paiement des impôts</h2>` → `<h2 class="fenetre__titre" id="titre-fenetre">Retirer un compte de paiement des impôts</h2>`
  - Le sous-titre « SARL Troc Multimédia · SIREN 006 679 310 » reste.
  - Retiré de la fenêtre : `<div class="champ"><label class="champ__libelle" for="cp-tit">Titulaire du compte</label>…`, en entier.
  - Retiré de la fenêtre : `<div class="champ"><label class="champ__libelle" for="cp-iban">IBAN</label>…`, en entier, avec son aide.
  - Retiré de la fenêtre : `<div class="champ"><label class="champ__libelle" for="cp-bic">BIC</label>…`, en entier.
  - Retirée de la fenêtre : `<p class="muted small">PILIQI ne vérifie pas ce compte…`, en entier ; la même phrase reste sur la page, sous la fenêtre.
  - À leur place, au début du corps, le compte retiré : `<p><b>Compte de TVA · SARL Troc Multimédia</b><br><small class="muted">Titulaire : SARL Troc Multimédia · •••• 1190</small></p>`
  - Puis l'alerte : `<div class="alerte alerte--info" role="note">…<div class="alerte__texte"><p>Le compte reste dans la liste, marqué « Retiré le 03/12/2027 » : il ne se modifie ni ne s’efface. Un accord sur une CA3 qui l’a choisi tombe : la CA3 ne se télétransmet pas, et l’accord se redonne avec un autre compte.</p></div></div>`, avec l'icône d'information des alertes de la page.
  - Aide du code : `<p class="champ__aide" id="confirmation-aide">Confirmez l’enregistrement avec le code à 6 chiffres. Sans double authentification, PILIQI demande votre mot de passe.</p>` → `<p class="champ__aide" id="confirmation-aide">Confirmez le retrait avec le code à 6 chiffres : il se demande même sur un appareil de confiance.</p>`
  - Pied : le bouton principal « Enregistrer le compte » → « Retirer le compte » ; « Annuler » reste.
- Bande (dans cet ordre) :
  1. `<li><b class="marque marque--nouveau">Nouvel écran</b> · N17.8 · fenêtre « Retirer un compte de paiement des impôts », ouverte par « Retirer » sur la page des réglages fiscaux : réservée au propriétaire, avec le code de la double authentification, redemandé même sur un appareil de confiance (comptes-et-equipe.md l. 98 ; connexion-et-securite.md l. 41).</li>`
  2. `<li><b>Ajout</b> · le compte ne s’efface pas : il reste, marqué « Retiré le JJ/MM/AAAA », en ajout seul ; un accord qui l’a choisi tombe, et la CA3 ne se télétransmet pas avant un nouvel accord (isolation-cabinets.md l. 75).</li>`
  3. `<li><b>Ajout</b> · le retrait porte son jeton et s’inscrit au journal d’audit de la société (demandes-repetees.md l. 26).</li>`
  4. `<li><b>Changé</b> · l’aide du code ne parle plus d’un compte sans double authentification : le propriétaire la met en service à sa première connexion, et un geste qui l’exige ne se fait jamais sans elle (connexion-et-securite.md l. 34 ; connexion-et-securite.md l. 45).</li>`
  5. `<li><b>Retiré</b> · « Modifier » sur les comptes de la page, sous la fenêtre : un compte de paiement des impôts ne se modifie jamais ; un changement crée un nouveau compte (isolation-cabinets.md l. 75).</li>`
  6. `<li><b>Données fixes</b> · le compte de TVA •••• 1190 de SARL Troc Multimédia, retiré le 03/12/2027 par J. Masson.</li>`

### W15e-4 · Réglages fiscaux : un compte de paiement retiré

- Départ : `images-module-17/N17.8-reglages-fiscaux-comptes-de-paiement-des-impots.html`
- Page nouvelle : `images-module-17/N17.8-compte-de-paiement-retire.html`
- Façon : nouveau. `<title>` : « Réglages fiscaux · compte de paiement retiré ». Ajoute `.marque` et `.marque--nouveau` si elles manquent.
- Compte : J. Masson, comme W15e-3.
- Écran (le reste de la page de départ ne change pas) :
  - Ligne du compte de TVA, ses gestes : `<small class="muted">Titulaire : SARL Troc Multimédia · •••• 1190</small></span><span><button class="b q s" type="button">Modifier</button><button class="b q s" type="button">Retirer</button></span>` → `<small class="muted">Titulaire : SARL Troc Multimédia · •••• 1190</small></span><span class="muted">Retiré le 03/12/2027</span>`
  - Ligne du compte courant, ses gestes : `<small class="muted">Titulaire : SARL Troc Multimédia · •••• 7305</small></span><span><button class="b q s" type="button">Modifier</button><button class="b q s" type="button">Retirer</button></span>` → `<small class="muted">Titulaire : SARL Troc Multimédia · •••• 7305</small></span><span><button class="b q s" type="button">Retirer</button></span>`
  - Bouton qui reste sous la liste : « Ajouter un compte ».
- Bande (dans cet ordre) :
  1. `<li><b class="marque marque--nouveau">Nouvel écran</b> · N17.8 · comptes de paiement des impôts après le retrait du compte •••• 1190 : il reste dans la liste, marqué « Retiré le 03/12/2027 », sans geste ; un compte ne se modifie jamais, un changement crée un nouveau compte (isolation-cabinets.md l. 75).</li>`
  2. `<li><b>Retiré</b> · « Modifier » sur le compte qui reste : un compte de paiement des impôts ne se modifie jamais ; un changement crée un nouveau compte, l’ancien se retirant (isolation-cabinets.md l. 75).</li>`
  3. `<li><b>Ajout</b> · le cabinet lié et l’expert-comptable déclaré lisent seulement « Comptes de paiement des impôts modifiés » et les quatre derniers chiffres (declaration-de-tva.md l. 47 ; isolation-cabinets.md l. 75).</li>`
  4. `<li><b>Données fixes</b> · retrait du 03/12/2027 par J. Masson, celui de la fenêtre N17.8-retirer-un-compte-de-paiement-fenetre.</li>`

### W15e-5 · Onglet « Échanges » : une question close et un fil clos

- Départ : `images-module-15/R15.1-echanges-du-dossier.html`
- Page nouvelle : `images-module-15/R15.1-echanges-question-close-et-fil-clos.html`
- Façon : nouveau. `<title>` : « Échanges du dossier · question close et fil clos ». Ajoute `.marque` et `.marque--nouveau` si elles manquent.
- Compte : Claire D., propriétaire du cabinet et signataire du dossier 0427, dans l'espace du cabinet, comme la page de départ.
- Écran (le reste de la page de départ ne change pas) :
  - Nombre des réponses reçues : `<span class="chiffre__libelle">Réponse reçue</span><span class="chiffre__valeur">1</span>` → `<span class="chiffre__libelle">Réponse reçue</span><span class="chiffre__valeur">0</span>`
  - Nombre des fils non lus : `<span class="chiffre__libelle">Non lus</span><span class="chiffre__valeur">2</span><span class="chiffre__detail">fils non lus</span>` → `<span class="chiffre__libelle">Non lus</span><span class="chiffre__valeur">1</span><span class="chiffre__detail">fil non lu</span>`
  - Retirée de l'écran : la demande `<article class="dem15 dem15--reponse">…` de la facture Martel, en entier, avec sa réponse, sa pièce jointe et ses gestes « Comptabiliser la pièce jointe », « Catégoriser l’opération », « Rapprocher la banque », « Voir les pièces » et « Revoir la pièce ».
  - Intitulé de la rubrique : `<p class="sous-titre15" style="margin-top:6px">Déjà traité · 2</p>` → `<p class="sous-titre15" style="margin-top:6px">Déjà traité · 3</p>`
  - Liste des échanges déjà traités, en tête, une ligne dans le balisage de la ligne « Accord de la TVA d’octobre », avec la puce de type de la question retirée : `<span class="pastille pastille--neutre"><span class="pastille__point"></span>Close</span> <b>Facture Martel du 18/11 : l’acompte a-t-il été versé ?</b></span><small>Posée par Inès B. le 26/11/2027 · répondue par J. Morel le 02/12/2027 · close par Claire D. le 03/12/2027</small>`
  - Liste des fils, ligne « Tickets de novembre » : `<span class="dernier">Inès B. : Merci, je termine novembre cette semaine…</span></span><span class="quand">30/11<br><span class="nonlu">1</span></span>` → `<span class="dernier">Claire D. : Fil clos le 03/12/2027.</span></span><span class="quand">03/12</span>`
  - Titre de la carte du fil : « Fil ouvert » → « Fil clos ».
  - Retiré de la carte du fil : le bouton « Clore le fil ».
  - Puce d'état du fil : `<span class="pastille pastille--info"><span class="pastille__point"></span>Ouvert</span>` → `<span class="pastille pastille--neutre"><span class="pastille__point"></span>Clos</span>`
  - Retirée de la carte du fil : la zone d'écriture `<div class="comp15">…`, en entier, avec « Écrire un message… », « Joindre des fichiers » et « Envoyer ».
  - À sa place, sous les messages : `<p class="petit13">Fil clos le 03/12/2027 par Claire D. Il se lit sans plus recevoir de message ; un nouveau fil reprend le sujet.</p>`
  - Puce du dépôt « Facture Menuiserie Fabre » : `<span class="pastille pastille--accent"><span class="pastille__point"></span>Nouveau</span>` → `<span class="pastille pastille--attention"><span class="pastille__point"></span>Nouveau</span>`
- Bande (dans cet ordre) :
  1. `<li><b class="marque marque--nouveau">Nouvel écran</b> · R15.1 · onglet « Échanges » du dossier 0427 après deux gestes de Claire D., signataire : la question répondue sur la facture Martel est close et passe dans « Déjà traité » ; le fil « Tickets de novembre » est clos (echanges-cabinet-client.md l. 17 ; echanges-cabinet-client.md l. 19, QW15-13).</li>`
  2. `<li><b>Ajout</b> · une question du dossier se lit « Posée », « Répondue » ou « Close » ; tout membre de l’équipe du dossier, sauf la consultation, la clôt (echanges-cabinet-client.md l. 17 ; echanges-cabinet-client.md l. 19).</li>`
  3. `<li><b>Ajout</b> · un fil se clôt du côté du comptable, jamais par la société ; clos, il se lit sans plus recevoir de message, marqué « Fil clos le JJ/MM/AAAA par [nom] », et un nouveau fil reprend le sujet (echanges-cabinet-client.md l. 16 ; echanges-cabinet-client.md l. 19).</li>`
  4. `<li><b>Retiré</b> · « Clore le fil » et la zone d’écriture du fil clos.</li>`
  5. `<li><b>Ajout</b> · la clôture d’une question et celle d’un fil portent chacune leur jeton (demandes-repetees.md l. 25).</li>`
  6. `<li><b>Changé</b> · « Déjà traité · 2 » → « Déjà traité · 3 » ; une réponse reçue et un fil non lu de moins.</li>`
  7. `<li><b>Changé</b> · la puce « Nouveau » d’un dépôt du client passe en orange : un dépôt que le comptable n’a pas encore utilisé est à traiter, comme « Non lu » ; un mot d’état a une seule couleur (ecrans.md l. 65).</li>`

### W15e-6 · Galerie de la partie 17

- Galerie : `images-module-17/index.html`
- Chapeau : « 129 pages » → « 133 pages » ; « (516 images » → « (532 images » ; « 45 écrans nouveaux » → « 49 écrans nouveaux ».
- Groupe « Écrans nouveaux », après la dernière carte de R17.1 et avant `<h3 id="sec-R17.2"` : la carte `R17.1-tva-relance-envoyee`, titre « TVA · relance envoyée », étiquette « Nouvel écran », phrase « Après la relance du propriétaire : la note de la relance et le refus d’une seconde relance le même jour. », comme les cartes voisines (nom du fichier, « Ouvrir la page », quatre figures).
- Groupe « Écrans nouveaux », après la dernière carte de N17.4 et avant `<h3 id="sec-N17.5"` : la carte `N17.4-mon-temps-corrigee-retiree-facturee`, titre « Mon temps · corrigée, retirée, facturée », étiquette « Nouvel écran », phrase « Une saisie corrigée qui garde l’ancienne valeur, une retirée qui reste, une reprise dans une facture qui ne change plus. », comme les cartes voisines (nom du fichier, « Ouvrir la page », quatre figures).
- Groupe « Écrans nouveaux », après la dernière carte de N17.8 et avant `<h3 id="sec-N17.9"` : deux cartes `<section class="ecran" id="<nom>">` comme les cartes voisines (titre, étiquette « Nouvel écran », nom du fichier, la phrase donnée et « Ouvrir la page », quatre figures) :
  - N17.8-retirer-un-compte-de-paiement-fenetre · « Réglages fiscaux · retirer un compte » · phrase « Le retrait d’un compte de paiement des impôts, avec le code de la double authentification. » ;
  - N17.8-compte-de-paiement-retire · « Réglages fiscaux · compte de paiement retiré » · phrase « Le compte retiré reste dans la liste, avec sa date de retrait et sans geste. »

### W15e-7 · Galerie de la partie 15

- Galerie : `images-module-15/index.html`
- Chapeau : « 68 écrans » → « 69 écrans » ; « (272 images » → « (276 images » ; « 23 écrans nouveaux » → « 24 écrans nouveaux ».
- Groupe « Écrans nouveaux », après la dernière carte de R15.1 et avant `<h3 id="sec-R15.2"` : la carte `R15.1-echanges-question-close-et-fil-clos`, titre « Échanges du dossier · question close et fil clos », étiquette « Nouvel écran », phrase « Une question répondue close, passée dans les échanges déjà traités, et un fil clos, qui se lit sans plus recevoir de message. », comme les cartes voisines (nom du fichier, « Ouvrir la page », quatre figures).

---

## Lot W15f

Quatre pages de la caisse sécurisée : la fiche d'une clôture du mois après « Vérifier la signature », intacte puis avec une rupture, façon nouveau, dans `images-module-06/` ; la fiche d'une ligne du registre et l'export du registre en XLSX, façon ajout-a-part, dans `images-module-1d/`, comme leur page de départ. Puis la galerie de la partie 6 (les deux pages de `images-module-1d/` n'y ont pas de carte).

Données fixes communes :
- société : SAS Mobile Express ; établissement : Montreuil · Croix-de-Chavaux (MTR) ; compte : H. Perrin, responsable de l'établissement ; date du jour : le 03/12/2027 ;
- clôture du mois de novembre 2027 : CLM-MTR-2027-000009, précédente CLM-MTR-2027-000008 ;
- ligne du registre : suite « Paiements », n° 8 603, PAIEMENT du 03/12/2027 à 09:07:35, R. Diallo, ticket TK-MTR-2027-008192 ;
- empreinte SHA-256 de cette ligne : 7bbb62135559573378fd2e40ee52fa525c6a8d5226eadd57bf266f146c9b4c4f ;
- empreinte de la ligne précédente de la suite, n° 8 602 : 264257b0bdea12209373edcee32668725f12731493114c337e6f677616a63efc ;
- signature Ed25519 de cette ligne : a4e78b67b3fddda9947f4144c09e18fb8b70675cfcef1999897429df6a6dfb6768bec31733d08331dd84962f3a627d838ae257a83d0422b5635812b8bb229ed6.
- Captures, depuis EC : `bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W15f images-module-06 N6.5-fiche-d-un-mois-signature-intacte N6.5-fiche-d-un-mois-rupture-trouvee`, puis `bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W15f images-module-1d images-module-06-E6.8-registre-fiche-d-une-ligne images-module-06-E6.8-registre-export-xlsx`
- LISEZMOI : `images-module-1d/LISEZMOI-ECH-W15f.md`, cinq lignes (les quatre pages et la galerie).

### W15f-1 · Fiche d'une clôture du mois : signature intacte

- Départ : `images-module-06/N6.5-fiche-d-un-mois.html`
- Page nouvelle : `images-module-06/N6.5-fiche-d-un-mois-signature-intacte.html`
- Façon : nouveau. `<title>` : « Clôture du mois · signature intacte ». Ajoute `.marque` et `.marque--nouveau` si elles manquent.
- Compte : H. Perrin, responsable de Montreuil · Croix-de-Chavaux, comme la page de départ.
- Écran (le reste de la page de départ ne change pas) :
  - En tête du contenu, avant la première carte : `<div class="fi-stack"><div class="pile-m5">` → `<div class="fi-stack"><div class="alerte alerte--info" role="status"><svg class="i" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 11v5.25M12 7.75h.01" stroke-width="2"/></svg><div class="alerte__texte"><p>Signature vérifiée le 03/12/2027 à 10:42 : intacte.</p></div></div><div class="pile-m5">`
  - Les boutons « Télécharger le PDF » et « Vérifier la signature » restent.
- Bande (dans cet ordre) :
  1. `<li><b class="marque marque--nouveau">Nouvel écran</b> · N6.5 · fiche de la clôture du mois après « Vérifier la signature » : PILIQI recalcule l’empreinte, vérifie la signature et le chaînage à la clôture précédente, et dit « Signature vérifiée le 03/12/2027 à 10:42 : intacte. » (caisse-et-clotures.md l. 64, QW15-2).</li>`
  2. `<li><b>Ajout</b> · la vérification se fait pour qui lit la fiche ; une clôture intacte n’écrit rien (caisse-et-clotures.md l. 64).</li>`
  3. `<li><b>Données fixes</b> · vérification du 03/12/2027 à 10:42 par H. Perrin.</li>`

### W15f-2 · Fiche d'une clôture du mois : rupture trouvée

- Départ : `images-module-06/N6.5-fiche-d-un-mois.html`
- Page nouvelle : `images-module-06/N6.5-fiche-d-un-mois-rupture-trouvee.html`
- Façon : nouveau. `<title>` : « Clôture du mois · rupture trouvée ». Ajoute `.marque` et `.marque--nouveau` si elles manquent.
- Compte : H. Perrin, comme W15f-1.
- Écran (le reste de la page de départ ne change pas) :
  - En tête du contenu, avant la première carte : `<div class="fi-stack"><div class="pile-m5">` → `<div class="fi-stack"><div class="alerte alerte--danger" role="alert"><svg class="i" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7.5v5.25M12 16.25h.01" stroke-width="2"/></svg><div class="alerte__texte"><p>Signature vérifiée le 03/12/2027 à 10:42 : rupture trouvée. Le chaînage à la clôture précédente, CLM-MTR-2027-000008, ne correspond pas. L’éditeur est prévenu.</p></div></div><div class="pile-m5">`
  - Les boutons « Télécharger le PDF » et « Vérifier la signature » restent.
- Bande (dans cet ordre) :
  1. `<li><b class="marque marque--nouveau">Nouvel écran</b> · N6.5 · fiche de la clôture du mois après « Vérifier la signature », quand la vérification trouve une rupture : l’écran dit la rupture trouvée (caisse-et-clotures.md l. 64, QW15-2).</li>`
  2. `<li><b>Ajout</b> · la seule écriture de la vérification est l’alerte de la rupture, qui prévient aussi l’éditeur ; la clôture ne se modifie ni ne se supprime (caisse-et-clotures.md l. 64).</li>`
  3. `<li><b>Données fixes</b> · rupture inventée du chaînage à CLM-MTR-2027-000008, pour dessiner l’état ; le texte de la rupture est écrit par Claude, à relire.</li>`

### W15f-3 · Registre : la fiche d'une ligne

- Départ : `images-module-1d/images-module-06-E6.8-registre-attestation-et-archives.html`
- Page nouvelle : `images-module-1d/images-module-06-E6.8-registre-fiche-d-une-ligne.html`
- Façon : ajout-a-part. `<title>` : « Caisse sécurisée · fiche d’une ligne ». Ajoute `.marque` et `.marque--ajout` si elles manquent.
- Compte : H. Perrin, comme la page de départ.
- Écran (la page sous la fenêtre ne change pas) :
  - Fenêtre, juste après la zone principale, dans le balisage de la fenêtre de `images-module-1d/images-module-23-E23.1-fiche-facture-fenetre-nouveau-lien.html` (sa tête avec le bouton « Fermer » en icône, son corps, son pied ; les règles CSS sont déjà dans la page) : `</main></div><div class="modal-fige"><div class="ov"><div aria-label="Ligne du registre" aria-modal="true" class="mod fi-mod w2" role="dialog">`
  - Titre de la fenêtre : `<div class="mh"><h2>Paiements · n° 8 603</h2>`
  - Corps, liste des lectures (`<ul class="kv">`), une ligne par lecture, son libellé puis sa valeur, dans cet ordre : « Suite » · « Paiements », « Numéro » · « 8 603 », « Code » · « PAIEMENT », « Horodatage » · « 03/12/2027 à 09:07:35 », « Opérateur » · « R. Diallo », « Document » · « TK-MTR-2027-008192 ».
  - Valeur du document, en lien vers la fiche du ticket : `<button class="fi-lk" type="button">TK-MTR-2027-008192</button>`
  - Sous la liste, trois lectures, chacune son libellé (`<p class="fi-desc">`) puis sa valeur entière (`<code class="pg-code">`), dans cet ordre : « Empreinte SHA-256 » · « 7bbb62135559573378fd2e40ee52fa525c6a8d5226eadd57bf266f146c9b4c4f », « Empreinte de la ligne précédente, n° 8 602 » · « 264257b0bdea12209373edcee32668725f12731493114c337e6f677616a63efc », « Signature Ed25519 » · « a4e78b67b3fddda9947f4144c09e18fb8b70675cfcef1999897429df6a6dfb6768bec31733d08331dd84962f3a627d838ae257a83d0422b5635812b8bb229ed6 ».
  - Pied : `<div class="mf"><button class="fi-btn gray" type="button">Fermer</button></div>`
- Bande (dans cet ordre) :
  1. `<li><b class="marque marque--ajout">Ajout</b> · « Afficher », sur une ligne du registre, ouvre sa fiche, lue par son uuid dans l’établissement actif, sans rien écrire : suite, numéro, horodatage, opérateur, document désigné par son numéro, empreinte entière, empreinte de la ligne précédente et signature entière (caisse-et-clotures.md l. 120, QW15-3).</li>`
  2. `<li><b>Ajout</b> · le numéro du document mène à sa fiche, pour qui la lit seulement (caisse-et-clotures.md l. 120).</li>`
  3. `<li><b>Données fixes</b> · la première ligne de la liste ; ses empreintes et sa signature sont inventées, de leur longueur, la signature commençant comme dans la liste.</li>`
  4. `<li><b>Repris</b> · l’en-tête, le menu et les couleurs de images-module-06-E6.8-registre-attestation-et-archives, avec les corrections que dit sa bande.</li>`

### W15f-4 · Registre : export en XLSX

- Départ : `images-module-1d/images-module-06-E6.8-registre-attestation-et-archives.html`
- Page nouvelle : `images-module-1d/images-module-06-E6.8-registre-export-xlsx.html`
- Façon : ajout-a-part. `<title>` : « Caisse sécurisée · export XLSX ». Ajoute `.marque` et `.marque--ajout` si elles manquent.
- Compte : H. Perrin, comme la page de départ.
- Écran (le reste de la page de départ ne change pas) :
  - Gestes de l'en-tête, après l'export en CSV : `Exporter le journal (CSV)</button></div></header>` → `Exporter le journal (CSV)</button><div class="ajout ajout--inline" data-etiquette="Ajout"><button class="fi-btn gray" type="button">…Exporter le journal (XLSX)</button></div></div></header>`, avec l'icône de téléchargement du bouton de l'export en CSV.
  - Le bouton « Exporter le journal (CSV) » reste.
- Bande (dans cet ordre) :
  1. `<li><b class="marque marque--ajout">Ajout</b> · « Exporter le journal (XLSX) », à côté de l’export en CSV : les éditions et les listes s’exportent en CSV et en XLSX (emails-audit-fichiers.md l. 77).</li>`
  2. `<li><b>Ajout</b> · l’export garde les filtres de la liste et s’inscrit au journal d’audit de la société, au nom du compte qui l’a fait (emails-audit-fichiers.md l. 79).</li>`
  3. `<li><b>Repris</b> · l’en-tête, le menu et les couleurs de images-module-06-E6.8-registre-attestation-et-archives, avec les corrections que dit sa bande.</li>`

### W15f-5 · Galerie de la partie 6

- Galerie : `images-module-06/index.html`
- Chapeau : « 126 écrans » → « 128 écrans » ; « (504 images » → « (512 images » ; « 48 écrans nouveaux » → « 50 écrans nouveaux ».
- Groupe « Écrans nouveaux », après la dernière carte de N6.5 et avant `<h3 id="sec-N6.6"` : deux cartes `<section class="ecran" id="<nom>">` comme les cartes voisines (titre, étiquette « Nouveau », nom du fichier, la phrase donnée et « Ouvrir la page », quatre figures) :
  - N6.5-fiche-d-un-mois-signature-intacte · « Fiche d’une clôture · signature intacte » · phrase « Après la vérification : l’empreinte recalculée, la signature et le chaînage à la clôture précédente sont intacts. » ;
  - N6.5-fiche-d-un-mois-rupture-trouvee · « Fiche d’une clôture · rupture trouvée » · phrase « La vérification trouve une rupture du chaînage : l’alerte le dit, et l’éditeur est prévenu. »

---

## Lot W15g

Six pages : cinq ajouts à part, façon ajout-a-part, dans `images-module-1d/`, comme leur page de départ (le refus d'une nomination déjà décidée dans l'« À faire » de la société, les fenêtres « Ajouter un type de charge » et « Supprimer un type de charge », la fenêtre « Message envoyé » d'un reçu de paiement, l'aperçu du PDF de l'état du stock) ; un écran nouveau, façon nouveau, dans `images-module-21/` : l'aperçu du PDF de la lettre de prolongation d'une demande sur des données personnelles. Puis la galerie de la partie 21 (les cinq pages de `images-module-1d/` n'ont pas de carte).

Données fixes communes :
- société : SAS Mobile Express (SIREN 005 569 900), propriétaire S. Haddad ; établissement Montreuil · Croix-de-Chavaux (MTR), responsable H. Perrin ; date du jour : le 03/12/2027 ;
- reçu de paiement : RP-MTR-2027-000001, du paiement de 118,04 € du 27/11/2027 sur la facture FAC-MTR-2027-000394 de SAS Nettoyage Pro Est, envoyé le 27/11/2027 à 14:05 à compta@sasnettoyagepr.example ; empreinte SHA-256 de son PDF : dcca081487995f22bb5e3ce059c5805d1bbe2ce3b41c150ea4234c297406ec27 ;
- demande de Julien Faure (accès), reçue le 04/11/2027, échéance d'origine le 04/12/2027, prolongée le 02/12/2027 par S. Haddad jusqu'au 04/02/2028.
- Captures, depuis EC : `bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W15g images-module-1d images-module-09-E9.8-a-faire-nomination-deja-decidee images-module-09-E9.7-ajouter-un-type-de-charge images-module-09-E9.7-supprimer-un-type-de-charge images-module-23-E23.1-message-envoye-recu-de-paiement images-module-05-E5.12-pdf-etat-du-stock`, puis `bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W15g images-module-21 N21.4-pdf-lettre-de-prolongation`
- LISEZMOI : `images-module-1d/LISEZMOI-ECH-W15g.md`, sept lignes (les six pages et la galerie).

### W15g-1 · « À faire » de la société : nomination déjà décidée

- Départ : `images-module-1d/images-module-09-E9.8-a-faire-de-la-societe.html`
- Page nouvelle : `images-module-1d/images-module-09-E9.8-a-faire-nomination-deja-decidee.html`
- Façon : ajout-a-part. `<title>` : « Accueil · nomination déjà décidée ». Ajoute `.marque` et `.marque--ajout` si elles manquent.
- Compte : S. Haddad, propriétaire de SAS Mobile Express, comme la page de départ.
- Écran (le reste de la page de départ ne change pas) :
  - Retirée de l'écran : la carte `<li data-a-faire="nomination" data-compte="0d11d6ea-dd3f-4716-a7e9-cd7687994f42">…`, en entier, avec « K. Benali a été nommé responsable de Paris 11e · Oberkampf par L. Fontaine le 09/01/2027 : la nomination a pris effet. » et ses boutons « Annuler la nomination » et « Garder ».
  - En tête de la carte « À faire », avant la liste : `<div class="sb"><div class="ajout ajout--sans-marge" data-etiquette="Ajout"><ul class="pg-afaire">` → `<div class="sb"><div class="ajout ajout--sans-marge" data-etiquette="Ajout"><div class="alerte alerte--danger" role="alert"><svg class="i" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7.5v5.25M12 16.25h.01" stroke-width="2"/></svg><div class="alerte__texte"><p>Cette nomination a déjà été décidée, ou refaite depuis : rien n’a été enregistré.</p></div></div></div><div class="ajout ajout--sans-marge" data-etiquette="Ajout"><ul class="pg-afaire">`
  - Retirée de l'écran : la carte `<div id="ma-demonstration">…`, en entier, avec « Ma démonstration » et « Créer ma démonstration ».
- Bande (dans cet ordre) :
  1. `<li><b class="marque marque--ajout">Ajout</b> · « Annuler la nomination » ou « Garder » sur une nomination déjà décidée, ou refaite depuis : la carte envoie la nomination qu’elle a lue, et le geste est refusé sans rien écrire ; la carte quitte l’« À faire » (comptes-et-equipe.md l. 44 ; comptes-et-equipe.md l. 43).</li>`
  2. `<li><b>Ajout</b> · le refus s’affiche en alerte claire, en français, qui dit pourquoi le geste est refusé (ecrans.md l. 24).</li>`
  3. `<li><b>Retiré</b> · « Ma démonstration » : la démonstration propre à une société n’existe plus (demonstration.md l. 18).</li>`
  4. `<li><b>Données fixes</b> · la nomination de K. Benali, gardée entre-temps depuis un autre onglet de S. Haddad ; le texte du refus est écrit par Claude, à relire.</li>`
  5. `<li><b>Repris</b> · l’en-tête, le menu et les couleurs de images-module-09-E9.8-a-faire-de-la-societe, avec les corrections que dit sa bande.</li>`

### W15g-2 · Fenêtre « Ajouter un type de charge »

- Départ : `images-module-1d/images-module-09-E9.7-charges-a-valider-d-une-facture-recue.html`
- Page nouvelle : `images-module-1d/images-module-09-E9.7-ajouter-un-type-de-charge.html`
- Façon : ajout-a-part. `<title>` : « Charges · ajouter un type ». Ajoute `.marque` et `.marque--ajout` si elles manquent.
- Compte : S. Haddad, comme la page de départ.
- Écran (la page sous la fenêtre ne change pas) :
  - Fenêtre, juste après la zone principale, dans le balisage de la fenêtre de `images-module-1d/images-module-23-E23.1-fiche-facture-fenetre-nouveau-lien.html` (sa tête avec le bouton « Fermer » en icône, son corps, son pied ; les règles CSS sont déjà dans la page) : `</main></div><div class="modal-fige"><div class="ov"><div aria-label="Ajouter un type de charge" aria-modal="true" class="mod fi-mod w2" role="dialog">`
  - Titre de la fenêtre : `<div class="mh"><h2>Ajouter un type de charge</h2>`
  - Corps, premier champ, dans le balisage des filtres de la page : `<label class="fi-fld"><span class="lb">Nom du type</span><span class="fi-in"><input name="nom" type="text" value="Nettoyage des vitrines"></span></label>`
  - Second champ : `<label class="fi-fld"><span class="lb">Type de PILIQI qu’il précise</span><span class="fi-in"><select name="type"><option selected="">Entretien et réparations</option><option>Fournitures</option><option>Honoraires</option></select></span></label>`
  - Sous les champs, ce qu'il reprend du type de PILIQI, liste des lectures (`<ul class="kv">`), libellé puis valeur, dans cet ordre : « Compte » · « 615 · Entretien et réparations », « Nature proposée » · « Toute autre nature : toute la TVA de la ligne », « Biens ou services » · « Services », « Achat » · « Non ».
  - Puis la phrase : `<p class="fi-desc">Ces quatre valeurs sont celles du type de PILIQI : elles ne se changent pas. Le nom est unique dans la société.</p>`
  - Pied : `<div class="mf"><button class="fi-btn gray" type="button">Annuler</button><button class="fi-btn" type="button">Ajouter le type</button></div>`
- Bande (dans cet ordre) :
  1. `<li><b class="marque marque--ajout">Ajout</b> · fenêtre « Ajouter un type de charge », ouverte par « Ajouter un type » : un type de la société se crée par son nom, unique dans la société, sous un type de PILIQI qu’il précise et dont il reprend, sans les changer, le compte, la nature proposée, biens ou services et la marque « achat » (charges-et-tva.md l. 31, QW15-4).</li>`
  2. `<li><b>Ajout</b> · seuls le propriétaire et l’administrateur coché complètent la liste, jamais le comptable ; la création porte son jeton et s’inscrit au journal d’audit de la société (charges-et-tva.md l. 31).</li>`
  3. `<li><b>Ajout</b> · le compte repris est celui de l’écriture de la charge validée, et la nature proposée donne la TVA déductible proposée de chaque ligne (comptabilite.md l. 49 ; charges-et-tva.md l. 61).</li>`
  4. `<li><b>Ajout</b> · la marque « achat » range ses charges validées au registre des achats (emails-audit-fichiers.md l. 65).</li>`
  5. `<li><b>Données fixes</b> · le nouveau type et son type de PILIQI ; le compte, la nature et les marques du type de PILIQI sont à relire avec la table datée des types de charge.</li>`
  6. `<li><b>Repris</b> · l’en-tête, le menu et les couleurs de images-module-09-E9.7-charges-a-valider-d-une-facture-recue, avec les corrections que dit sa bande.</li>`

### W15g-3 · Fenêtre « Supprimer un type de charge »

- Départ : `images-module-1d/images-module-09-E9.7-charges-a-valider-d-une-facture-recue.html`
- Page nouvelle : `images-module-1d/images-module-09-E9.7-supprimer-un-type-de-charge.html`
- Façon : ajout-a-part. `<title>` : « Charges · supprimer un type ». Ajoute `.marque` et `.marque--ajout` si elles manquent.
- Compte : S. Haddad, comme la page de départ.
- Écran (la page sous la fenêtre ne change pas) :
  - Fenêtre, juste après la zone principale, dans le balisage de la fenêtre de W15g-2 : `</main></div><div class="modal-fige"><div class="ov"><div aria-label="Supprimer un type de charge" aria-modal="true" class="mod fi-mod w2" role="dialog">`
  - Titre de la fenêtre : `<div class="mh"><h2>Supprimer un type de charge</h2>`
  - Corps, la phrase : `<p class="fi-desc">Un type qu’aucune charge ne porte se supprime ; un type qui sert s’archive.</p>`
  - Puis la liste des types de la société, une ligne par type : `<ul class="kv"><li><span>Nettoyage des vitrines<br><small>Entretien et réparations · aucune charge</small></span><button class="fi-btn gray sm" type="button">Supprimer</button></li><li><span>Maintenance des caisses<br><small>Entretien et réparations · 5 charges</small></span><button class="fi-btn gray sm" type="button">Archiver</button></li></ul>`
  - Pied : `<div class="mf"><button class="fi-btn gray" type="button">Fermer</button></div>`
- Bande (dans cet ordre) :
  1. `<li><b class="marque marque--ajout">Ajout</b> · fenêtre « Supprimer un type de charge », ouverte par « Supprimer un type » : les types de la société, chacun avec le nombre de ses charges ; un type qu’aucune charge ne porte se supprime, un type qui sert s’archive (charges-et-tva.md l. 31, QW15-4).</li>`
  2. `<li><b>Ajout</b> · la suppression et l’archivage portent chacun leur jeton et s’inscrivent au journal d’audit de la société ; seuls les types de la société s’y montrent (charges-et-tva.md l. 31).</li>`
  3. `<li><b>Données fixes</b> · « Nettoyage des vitrines », sans charge, et « Maintenance des caisses », avec 5 charges de 2026, hors de l’année affichée.</li>`
  4. `<li><b>Repris</b> · l’en-tête, le menu et les couleurs de images-module-09-E9.7-charges-a-valider-d-une-facture-recue, avec les corrections que dit sa bande.</li>`

### W15g-4 · Fenêtre « Message envoyé » d'un reçu de paiement

- Départ : `images-module-1d/images-module-23-E23.1-fiche-facture-fenetre-nouveau-lien.html`
- Page nouvelle : `images-module-1d/images-module-23-E23.1-message-envoye-recu-de-paiement.html`
- Façon : ajout-a-part. `<title>` : « Facture · message envoyé ». Ajoute `.marque` et `.marque--ajout` si elles manquent.
- Compte : H. Perrin, responsable de Montreuil · Croix-de-Chavaux, comme la page de départ.
- Écran (le reste de la page de départ ne change pas) :
  - Paiements reçus, numéro du reçu : `<td class="">REC-MTR-00665</td>` → `<td class="">RP-MTR-2027-000001</td>`
  - Fenêtre, son nom : `<div aria-label="Lien de paiement" aria-modal="true" class="mod fi-mod w2" role="dialog">` → `<div aria-label="Message envoyé" aria-modal="true" class="mod fi-mod w2" role="dialog">`
  - Titre de la fenêtre : `<div class="mh"><h2>Lien de paiement</h2>` → `<div class="mh"><h2>Message envoyé</h2>`
  - Le premier paragraphe du corps, « Facture FAC-MTR-2027-000394 · SAS Nettoyage Pro Est », reste.
  - Retiré de la fenêtre : `<p class="fi-desc">Le client paie <b>177,06 €</b>…`, en entier.
  - Retiré de la fenêtre : `<div class="p23-bandeau p23-bandeau--att">…`, en entier, avec son texte sur le lien ouvert depuis le 19/11/2027.
  - Corps, après le premier paragraphe, liste des lectures (`<ul class="kv">`), libellé puis valeur, dans cet ordre : « Envoyé le » · « 27/11/2027 à 14:05 », « Envoyé par » · « H. Perrin », « Destinataire » · « compta@sasnettoyagepr.example », « Objet » · « Reçu de paiement RP-MTR-2027-000001 », « État de remise » · « Remis au serveur du destinataire ».
  - Sous la liste, quatre lectures, chacune son libellé (`<p class="fi-desc">`) puis sa valeur, dans cet ordre : « Message » · « Bonjour, vous trouverez ci-joint le reçu de votre paiement de 118,04 € du 27/11/2027 sur la facture FAC-MTR-2027-000394. Mobile Express · Montreuil · Croix-de-Chavaux », « Pièce jointe » · « RP-MTR-2027-000001.pdf », « Empreinte SHA-256 de la pièce jointe » · « dcca081487995f22bb5e3ce059c5805d1bbe2ce3b41c150ea4234c297406ec27 », « Identifiant du message chez le fournisseur d’e-mails » · « 20271127140512.8f3a6c2e@envoi.piliqi.example ».
  - L'empreinte s'écrit en code : `<code class="pg-code">dcca081487995f22bb5e3ce059c5805d1bbe2ce3b41c150ea4234c297406ec27</code>` ; l'identifiant du message de même.
  - Pied : `<div class="mf"><button class="fi-btn" type="button">Créer un nouveau lien</button><button class="fi-btn gray" type="button">Annuler</button></div>` → `<div class="mf"><button class="fi-btn gray" type="button">Fermer</button></div>`
- Bande (dans cet ordre) :
  1. `<li><b class="marque marque--ajout">Ajout</b> · « Voir le message envoyé », sur un envoi de la fiche, ouvre ce que l’envoi garde : destinataire, objet, message, instant, membre, PDF joint et son empreinte SHA-256, identifiant du message chez le fournisseur d’e-mails et état de remise (emails-audit-fichiers.md l. 26).</li>`
  2. `<li><b>Ajout</b> · un reçu part toujours, même au client qui préfère ses factures sur papier (emails-audit-fichiers.md l. 25).</li>`
  3. `<li><b>Changé</b> · « REC-MTR-00665 » → « RP-MTR-2027-000001 » : un reçu est le PDF de son mouvement, numéroté sur la série RP, comme le propose F6.16 (caisse-et-clotures.md l. 120).</li>`
  4. `<li><b>Données fixes</b> · l’envoi du 27/11/2027 à 14:05 de la liste des envois ; objet, message, identifiant et empreinte sont écrits par Claude, à relire.</li>`
  5. `<li><b>Repris</b> · l’en-tête, le menu et les couleurs de images-module-23-E23.1-fiche-facture-fenetre-nouveau-lien, avec les corrections que dit sa bande.</li>`

### W15g-5 · Aperçu du PDF de l'état du stock

- Départ : `images-module-1d/images-module-05-E5.12-telecharger-etat-du-stock.html`
- Page nouvelle : `images-module-1d/images-module-05-E5.12-pdf-etat-du-stock.html`
- Façon : ajout-a-part. `<title>` : « Télécharger les documents · PDF de l’état du stock ». Ajoute `.marque` et `.marque--ajout` si elles manquent.
- Compte : H. Perrin, comme la page de départ.
- Écran (le reste de la page de départ ne change pas) :
  - Date de l'état : `<input aria-describedby="e-date-aide" class="champ__saisie" id="e-date" name="e-date" type="text" value="03/12/2027"/>` → `<input aria-describedby="e-date-aide" class="champ__saisie" id="e-date" name="e-date" type="text" value="30/11/2027"/>`
  - Son aide : `<p class="champ__aide" id="e-date-aide">Un jour passé ou aujourd’hui ; pas une date à venir.</p>` → `<p class="champ__aide" id="e-date-aide">PILIQI propose la fin du dernier exercice, le 31/12/2026. Un jour passé ou aujourd’hui ; jamais une date à venir.</p>`
  - Format : `<option selected="">PDF</option><option>CSV</option>` → `<option selected="">PDF</option><option>Excel</option>`
  - Fenêtre d'aperçu, juste après la zone principale, dans le balisage de celle de `images-module-21/N21.5-pdf-registre-des-traitements.html` (voile, tête avec son icône et le bouton « Fermer », corps, pied ; ses règles CSS du papier se recopient aussi, voir plus haut la règle des fenêtres recopiées) : `</main></div><div class="voile voile--centre"><section aria-labelledby="titre-fenetre" aria-modal="true" class="fenetre fenetre--large" role="dialog">`
  - Titre de la fenêtre : `<h2 class="fenetre__titre" id="titre-fenetre">Aperçu du PDF · État du stock au 30/11/2027</h2><p class="fenetre__sous-titre">Montreuil · Croix-de-Chavaux · page 1 sur 4</p>`
  - Corps, le papier, son en-tête, son titre et sa phrase : `<article aria-label="État du stock" class="p21-papier"><div class="ent"><div><b>SAS Mobile Express</b>Montreuil · Croix-de-Chavaux (MTR)</div><div style="text-align:right"><b>État du stock</b>au 30/11/2027</div></div><h2>État du stock au 30/11/2027</h2><p><small>Chaque produit suivi en stock de l’établissement, au coût moyen.</small></p>`
  - En-tête du tableau du papier : `<thead><tr><th>Référence</th><th>Nom</th><th>Quantité</th><th>Coût moyen</th><th>Valeur HT</th><th>Dernière vente</th></tr></thead>`
  - Six lignes, dans cet ordre, chaque cellule avec le nom de sa colonne en data-l :
    - « BAT-EXT10 » · « Batterie externe 10 000 mAh » · « 32 » · « 11,40 € » · « 364,80 € » · « 29/11/2027 » ;
    - « CAB-USBC1 » · « Câble USB-C 1 m » · « 120 » · « 3,10 € » · « 372,00 € » · « 30/11/2027 » ;
    - « CHG-USBC20 » · « Chargeur USB-C 20 W » · « 45 » · « 8,90 € » · « 400,50 € » · « 28/11/2027 » ;
    - « COQ-IP15 » · « Coque silicone iPhone 15 » · « 64 » · « 5,40 € » · « 345,60 € » · « 27/11/2027 » ;
    - « ECO-BT » · « Écouteurs Bluetooth » · « 18 » · « 21,30 € » · « 383,40 € » · « 22/11/2027 » ;
    - « FILM-A15 » · « Film de protection écran » · « 150 » · « 1,85 € » · « 277,50 € » · « 26/11/2027 ».
  - Pied du papier : `<div class="pied">État établi le 03/12/2027 par H. Perrin · page 1 sur 4 · le total de l’établissement suit le dernier produit, page 4.</div>`
  - Pied de la fenêtre : « Fermer » (secondaire) et « Télécharger le PDF » (principal), comme dans la fenêtre de N21.5.
- Bande (dans cet ordre) :
  1. `<li><b class="marque marque--ajout">Ajout</b> · aperçu du PDF de l’état du stock à une date : chaque produit suivi en stock de l’établissement, sa référence, son nom, sa quantité, son coût moyen, sa valeur HT et la date de sa dernière vente, puis le total de l’établissement (achats-et-stock.md l. 83).</li>`
  2. `<li><b>Changé</b> · format « CSV » → « Excel » : l’état du stock se donne en PDF et en Excel (achats-et-stock.md l. 83).</li>`
  3. `<li><b>Ajout</b> · PILIQI propose la fin du dernier exercice, jamais une date à venir ; le responsable a choisi le 30/11/2027 (achats-et-stock.md l. 83).</li>`
  4. `<li><b>Données fixes</b> · la première page d’un état de quatre pages ; quantités, coûts et dates inventés pour l’image ; Montreuil vend depuis le 20/03/2027 : la fin de l’exercice 2026 précède sa première vente.</li>`
  5. `<li><b>Repris</b> · l’en-tête, le menu et les couleurs de images-module-05-E5.12-telecharger-etat-du-stock, avec les corrections que dit sa bande.</li>`

### W15g-6 · Aperçu du PDF de la lettre de prolongation

- Départ : `images-module-21/N21.3-demande-prolongee.html`
- Page nouvelle : `images-module-21/N21.4-pdf-lettre-de-prolongation.html`
- Façon : nouveau. `<title>` : « PDF · lettre de prolongation ». Ajoute `.marque` et `.marque--nouveau` si elles manquent.
- Compte : S. Haddad, propriétaire de SAS Mobile Express, dans l'administration de la société, comme la page de départ.
- Écran (la page sous la fenêtre ne change pas) :
  - Fenêtre d'aperçu, juste après la zone principale, dans le balisage de celle de `images-module-21/N21.4-pdf-reponse-a-votre-demande-acces-avec-export.html` (voile, tête avec son icône et le bouton « Fermer », corps, pied ; les règles CSS du papier sont déjà dans la page) : `</main></div><div class="voile voile--centre"><section aria-labelledby="titre-fenetre" aria-modal="true" class="fenetre fenetre--large" role="dialog">`
  - Titre de la fenêtre : `<h2 class="fenetre__titre" id="titre-fenetre">Aperçu du PDF · Lettre de prolongation</h2><p class="fenetre__sous-titre">Julien Faure · lettre du 02/12/2027</p>`
  - En-tête du papier : `<article aria-label="Lettre de prolongation" class="p21-papier"><div class="ent"><div><b>SAS Mobile Express</b>SIREN 005 569 900<br>112 rue Oberkampf, Paris 11e</div><div style="text-align:right"><b>Julien Faure</b>j.faure@courriel.example</div></div>`
  - Puis, dans cet ordre, titre « Prolongation du délai de réponse à votre demande » ; texte « Demande reçue le 04/11/2027 · lettre du 02/12/2027 » ; texte « Vous nous avez demandé l’accès à vos données. » ; titre « Délai de réponse » ; texte « Nous devions vous répondre au plus tard le 04/12/2027. Nous prolongeons ce délai de deux mois : nous vous répondrons au plus tard le 04/02/2028. » ; titre « Motif » ; texte « Demande d’accès portant sur trois établissements : recherche longue. » ; titre « Fondement » ; texte « Règlement général sur la protection des données (RGPD), article 12, paragraphe 3 : le délai d’un mois peut être prolongé de deux mois, compte tenu de la complexité et du nombre de demandes. »
  - Balises du papier, comme dans la page recopiée : le premier titre (`<h2>`), les autres titres (`<h3>`), les textes (`<p>`), la date de réception (`<small>`).
  - Pied du papier : `<div class="pied">Lettre établie le 02/12/2027 par S. Haddad, pour SAS Mobile Express. Document à envoyer par la société elle-même.</div>`
  - Pied de la fenêtre : « Fermer » (secondaire) et « Télécharger le PDF » (principal), comme dans la fenêtre recopiée.
- Bande (dans cet ordre) :
  1. `<li><b class="marque marque--nouveau">Nouvel écran</b> · N21.4 · aperçu du PDF de la lettre de prolongation, ouvert par « Préparer la lettre de prolongation » : un PDF daté que la société télécharge et envoie elle-même (donnees-personnelles.md l. 21, QW15-14).</li>`
  2. `<li><b>Ajout</b> · la lettre dit la société, la personne, la date de réception, les droits demandés, l’échéance d’origine, la nouvelle échéance et le motif, avec le renvoi à l’article 12, § 3, du RGPD (donnees-personnelles.md l. 21).</li>`
  3. `<li><b>Ajout</b> · comme la réponse, elle se télécharge, et la société l’envoie elle-même (donnees-personnelles.md l. 24).</li>`
  4. `<li><b>Données fixes</b> · la demande de Julien Faure de la page de départ ; le texte de la lettre est écrit par Claude, à relire.</li>`

### W15g-7 · Galerie de la partie 21

- Galerie : `images-module-21/index.html`
- Chapeau : « 92 pages » → « 93 pages » ; « (368 images » → « (372 images » ; « 65 écrans nouveaux » → « 66 écrans nouveaux ».
- Groupe « Écrans nouveaux », après la dernière carte de N21.4 et avant `<h3 id="sec-N-N21.5"` : la carte `N21.4-pdf-lettre-de-prolongation`, titre « PDF : lettre de prolongation », étiquette « Nouvel écran », phrase « L’aperçu du PDF qui annonce à la personne la prolongation de deux mois, avec son motif et ses deux échéances. », comme les cartes voisines (nom du fichier, « Ouvrir la page », quatre figures).

## Ton compte rendu

Court, en français :
- le résultat de la porte (problèmes et avertissements) ;
- les pages nouvelles faites et la galerie changée ;
- les alertes de contraste corrigées (page, élément, couleurs et contrastes avant et après) et les autres alertes nouvelles des captures ;
- un texte « avant » introuvable à l'écran, s'il y en a (ne l'invente pas) ;
- chaque contradiction trouvée entre ces consignes et une règle : ne la tranche pas, fais le reste et dis-la.

## Résumé

**Classement des 42 candidats** (45 entrées, `classement.json`, avec T25b, T29b et T41b, qui séparent un état d'un autre) :
- à dessiner : 30 entrées (T01, T02, T03, T06, T07, T08, T09, T12, T13, T15, T16, T18 à T26, T28, T29, T29b, T32 à T35, T38, T41), en 30 pages nouvelles ;
- déjà dessiné : 7 (T04, T05, T14, T17, T36, T37, T39) ;
- ne se dessine pas, aucune règle : 2 (T11, T41b) ;
- ne se dessine pas, la règle l'exclut : 2 (T10, demonstration.md l. 18 ; T27, QW15-11, equipe-du-cabinet.md l. 52) ;
- question ouverte de l'éditeur, à ne pas trancher : 2 (T30, Q17.7 ; T31, Q18.2) ;
- la règle manque, question à l'éditeur : 1 (T40) ;
- note seule, désaccord des données d'exemple : 1 (T42).

**Lots** : 30 pages nouvelles et 9 galeries, en sept lots indépendants, sans page ni galerie partagée, aucun ne partant d'une page d'un autre lot.
- W15a : 3 pages (N1.1 « Indiquer comme principal », N1.2 « Changer de SIRET », N1.3 « Redonner l'accès ») et la galerie 1b.
- W15b : 4 pages (N16.1 « Justificatifs » de l'expert-comptable déclaré, et les fenêtres « Joindre à une écriture », « Joindre à une opération bancaire », « Classer sans écriture ») et la galerie 16.
- W15c : 4 pages (N13.6 « Portefeuille », la fiche d'un dossier après « Valider cette équipe » et la fenêtre « Inviter votre expert-comptable », toutes deux à part, et l'e-mail EM13.1) et la galerie 13.
- W15d : 4 pages (N11.7 « Affecter » un remboursement, N11.9 « Sans objet » avec son motif et la validation des dotations, N20.4 la carte après « Vérifié après appel ») et les galeries 11 et 20.
- W15e : 5 pages (R17.1 la relance envoyée, N17.4 « Mon temps » corrigé, retiré et facturé, N17.8 la fenêtre « Retirer » d'un compte de paiement et la liste qui le garde retiré, R15.1 la question close et le fil clos) et les galeries 17 et 15.
- W15f : 4 pages (N6.5 la signature intacte et la rupture trouvée, et, à part, la fiche d'une ligne du registre et l'export du journal en XLSX) et la galerie 06.
- W15g : 6 pages (à part : le refus d'une nomination déjà décidée, l'ajout et la suppression d'un type de charge, le message envoyé d'un reçu de paiement, le PDF de l'état du stock ; N21.4 la lettre de prolongation) et la galerie 21.
- La porte existe : `etude-w15/verif/porte-lot-w15.py`, avec son plan `etude-w15/plan.json`, tiré de ces consignes ; l'appelant lance d'abord `controles/tout.py --date base-W15` (section « Porte »).

**Questions QW15** : l'option a de QW15-1 à QW15-15 est écrite dans les règles (décision de Claude, option recommandée, 20/12/2026, question posée à l'éditeur) : societe-et-etablissements.md l. 96 (QW15-1), caisse-et-clotures.md l. 64 (QW15-2) et l. 120 (QW15-3), charges-et-tva.md l. 31 (QW15-4), cabinet-hors-des-etablissements.md l. 38 (QW15-5), ecrans.md l. 100 (QW15-6), comptabilite-cloture-banque-et-tresorerie.md l. 38 (QW15-7), l. 30 (QW15-8) et l. 36 (QW15-15), cabinets.md l. 73 (QW15-9), declaration-de-tva.md l. 36 (QW15-10), equipe-du-cabinet.md l. 52 (QW15-11) et l. 43 (QW15-12), echanges-cabinet-client.md l. 19 (QW15-13), donnees-personnelles.md l. 21 (QW15-14). Les dessins suivent ces règles telles qu'elles sont écrites ; une réponse de l'éditeur, quand elle vient, change la règle et l'image qui la suit.

**Question nouvelle à l'éditeur** :
- **T40, page d'aide « En savoir plus » des titres-restaurant.** Une page d'aide attend ses idées en points numérotés, puis son image, acceptées par l'éditeur (ecrans.md l. 43) ; aucune n'est écrite. Le modèle d'une page d'aide existe (`site-public/SP15-aide-emettre-les-factures-repetees.html`), mais aucune règle ne dit le contenu de celle-ci. a) Claude écrit d'abord ses idées en points numérotés, puis la dessine, dans l'aspect de SP15, une fois acceptées (recommandé). b) La dessiner tout de suite, dans l'aspect de SP15, d'après les seules règles des titres-restaurant. Rien ne se dessine en W15.

**Trouvé en passant** (rien n'y est touché, sauf ce que reprend un lot, comme dit à la fin de chaque point) :
- echanges-cabinet-client.md l. 28 fait quitter au dépôt retiré « les listes et les nombres du comptable » : le texte de QW15-5 (cabinet-hors-des-etablissements.md l. 38) a été corrigé par l'appelant le 20/12/2026 pour le suivre (état nouveau ou utilisé, un dépôt retiré quittant la liste). W15b-1 n'a plus de dépôt retiré.
- `images-module-11/N11.9-valider-le-stock.html` dit de la charge constatée d'avance qu'elle « s’extourne d’elle-même au premier jour de l’exercice suivant » : aucune règle ne le dit. Elle propose aussi « Sans objet » sur le stock et les dotations, contre comptabilite-cloture-banque-et-tresorerie.md l. 30, et une charge constatée d'avance calculée par PILIQI, contre l. 33. Repris par W15d-2 et W15d-3, sur leurs seules pages.
- `images-module-11/N11.7-remboursements-a-rapprocher.html` et `images-module-16/F16.12-affecter-mettre-en-attente.html` disent « 4674 » où comptabilite.md l. 62 dit `4684` « Remboursements aux clients à rapprocher ». Repris par W15d-1, sur sa seule page.
- Le registre signé (`images-module-1d/images-module-06-E6.8-registre-attestation-et-archives.html`) n'exporte son journal qu'en CSV, alors que emails-audit-fichiers.md l. 77 veut le CSV et le XLSX. Repris par W15f-4.
- La fenêtre de l'état du stock (`images-module-1d/images-module-05-E5.12-telecharger-etat-du-stock.html`) propose le CSV au lieu de l'Excel et la date du jour au lieu de la fin du dernier exercice (achats-et-stock.md l. 83), dans une section où la règle dit « fenêtre ». Repris par W15g-5 pour le format et l'aide ; la section reste, la page étant de la maquette unique. La fin du dernier exercice, le 31/12/2026, précède l'ouverture des ventes de Montreuil · Croix-de-Chavaux (20/03/2027) : l'état à cette date serait vide ; W15g-5 montre l'état au 30/11/2027, une date saisie.
- Le numéro « REC-MTR-00665 » du reçu de paiement, sur 58 pages (parties 06 à 09, 1d et 23, dont la page à part E23.1), ne suit pas la numérotation RP de caisse-et-clotures.md l. 120, que propose déjà `images-module-06/F6.16-fiche-facture-numero-du-recu.html`. Repris par W15g-4, sur sa seule page.
- « Ma démonstration » et « Créer ma démonstration » sont encore sur les pages à part E9.8 et N20.4, alors que demonstration.md l. 18 ne garde plus de démonstration propre à une société. Repris par W15g-1 et W15d-4.
- « (siège) » est écrit sur 111 pages (parties 13, 1c, 1d, 24, 26b), alors que societe-et-etablissements.md l. 96 dit « établissement principal », jamais « siège ».
- L'aide « Sans double authentification, PILIQI demande votre mot de passe. » de la fenêtre « Ajouter un compte de paiement » (N17.8) contredit connexion-et-securite.md l. 34 et l. 45. W15e-3 la remplace, sur sa seule fenêtre.
- `images-module-17/N17.8-reglages-fiscaux-comptes-de-paiement-des-impots.html` et `images-module-17/N17.8-ajouter-un-compte-de-paiement-des-impots.html` montrent « Modifier » sur chaque compte de paiement, alors que isolation-cabinets.md l. 75 dit qu'un compte ne se modifie jamais, un changement créant un nouveau compte. La règle l'emporte : W15e-3 et W15e-4 retirent « Modifier » de leurs pages ; les pages de départ le gardent.
- La bande de `images-module-17/R17.1-tva-envoyee-pour-accord.html` fait envoyer par la relance un message du dossier, contre declaration-de-tva.md l. 36 (QW15-10 : le même avis par la cloche et par un e-mail sans contenu). Ses dates ne s'accordent pas : « dans 18 jours » avant le 21/12/2027, avec des gestes du 13/12/2027. W15e-1 ne recopie pas cette bande.
- `images-module-17/N17.4-mon-temps-saisie-et-semaine.html` cite à l'écran et dans sa bande la ligne 41 du fichier des règles de l'équipe du cabinet, où la règle est aujourd'hui à equipe-du-cabinet.md l. 43. W15e-2 garde cette phrase de l'écran ; sa bande cite l. 43.
- La bande de `images-module-13/R13.3-dossiers-proprietaire.html` cite des lignes qui ont changé de place. W15c ne recopie pas cette bande.
- La fenêtre de démonstration d'« Ajouter un type » de charge (nom et nature biens ou services) précède QW15-4 : W15g-2 dessine les champs de charges-et-tva.md l. 31. La table des types de PILIQI (compte, nature proposée) n'est dans aucune règle : ses valeurs sur W15g-2 sont des données à relire.
- E23.1 envoie le reçu de paiement à l'adresse du client : c'est l'envoi d'un document (emails-audit-fichiers.md l. 25), pas un des e-mails de integrations-et-paiement-en-ligne.md l. 50 ; pas de contradiction.
- Le choix du type d'une charge importée depuis une pièce (T17) n'est dit par aucune règle.
- T42 : `images-module-1/C3-refus-activite-utilisee.html` verrouille « Revente d'articles » à Lyon · Les Halles, que `images-module-1/A-modification-decocher-revente.html` décoche : désaccord des données d'exemple ; le code lit la base (activites-et-limites.md l. 19).

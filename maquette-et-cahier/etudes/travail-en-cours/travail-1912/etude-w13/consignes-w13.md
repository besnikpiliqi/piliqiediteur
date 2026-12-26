# Consignes de dessin des lots W13 (W13a à W13f)

Tu dessines des pages HTML de la maquette de PILIQI, en français, selon l'étude W13 (`/tmp/claude-0/s/776445562285/scratchpad/etude-w13/classement.json`). Chaque dessinateur a un lot W13. Ne touche à aucune page d'un autre lot.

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
- Un écran de la maquette unique se garde tel quel (ecrans.md l. 17) : ce qu'une règle lui demande et qui lui manque se dessine sur une page à part de `images-module-1d/`, dans son aspect.
- Un écran nouveau se dessine très moderne, dans l'aspect des écrans voisins déjà acceptés.
- Les données d'exemple ne s'accordent pas d'une page à l'autre. Sur un même écran, les montants restent justes entre eux (lignes, totaux, TVA).

## Façons

- **ajout-a-part** (W13a, W13f) : copie la page de départ sous le nom donné, dans `images-module-1d/`. Vide la liste de la bande. Écris d'abord la ligne `<li><b class="marque marque--ajout">Ajout</b> · …</li>` donnée, puis une ligne par changement, dans l'ordre donné, et en dernier la ligne « Repris ». La page de départ ne change pas.
- **part-a-creer** (W13b) : copie la page d'origine sous le nom donné, dans `images-module-1d/`. Sa bande commence par la ligne `<li><b class="marque marque--correction">Correction proposée</b> · …</li>` donnée. Suivent les lignes de la page d'origine, telles quelles, dans leur ordre, puis une ligne par changement. La page d'origine ne change pas.
- **nouveau** (W13c, W13d) : copie la page de départ sous le nom donné, dans le dossier donné. Vide la liste de la bande. Écris d'abord la ligne `<li><b class="marque marque--nouveau">Nouvel écran</b> · …</li>` donnée, puis une ligne par changement. La page de départ ne change pas.
- **claude** (W13e, W13f) : la page se corrige à sa place. Chaque `<li>` de sa bande reste identique, octet pour octet, à sa place ; les lignes données s'ajoutent à la fin.
- **galerie** (W13c, W13d) : l'`index.html` de la partie se change à sa place : chapeau, sommaire et cartes. Ni image, ni bande.

## Bande

- Les textes de ces consignes sont à écrire tels quels, à l'écran comme dans la bande. À l'écran, l'apostrophe est `’`, comme sur les pages voisines.
- Une ligne de bande s'écrit `<li><b>Ajout</b> · …</li>` (ou `<b>Changé</b>`, `<b>Retiré</b>`, `<b>Données fixes</b>`, `<b>Repris</b>`), sauf la première ligne, qui porte sa marque.
- Aucun `sed` ni remplacement sur tout le fichier : chaque remplacement vise un seul endroit de l'écran, hors de `<aside class="annotation">`.
- « Retiré » : le texte cité part de l'écran. « Changé · « a » → « b » » : « a » part de l'écran (une fois de moins quand il vise une seule ligne) et « b » y est, tel quel.
- **Pages sans bande** (`images-module-2/X1-inscription-close.html`, `images-module-2/L4-lien-invalide.html`) : avant `</style>`, recopie toutes les règles CSS dont le sélecteur commence par `.annotation` de `images-module-1d/images-module-2-P3-profil-inscription-close.html` ; place l'`<aside class="annotation" aria-label="Annotation de maquette">` comme dans cette page : juste après la balise `<body …>`, avant `<div id="app">`, avec son titre « Annotation de maquette · ne se code pas » (et son icône) et sa liste `<ul class="annotation__liste">`.
- **Marques** : si la page n'a pas la règle `.marque{…}` ni la règle de sa marque, recopie-les, avant `</style>`, depuis `images-module-23/N23.3-page-publique-a-payer.html` :
  - `.marque{display:inline-block;padding:0 9px;border-radius:999px;box-shadow:inset 0 0 0 1.5px currentColor;white-space:nowrap}`
  - `.marque--nouveau{color:var(--m1-accent-texte)}`
  - `.marque--ajout{color:var(--m1-inf-texte)}`
  - `.marque--correction{color:var(--m1-att-texte)}`

## Captures et LISEZMOI

Pour les détails (contraste, page trop haute, recapture), suis la section « Captures et LISEZMOI » de `/tmp/claude-0/s/776445562285/scratchpad/etude-w/consignes-dessin-w.md`, en lisant `W13a`… à la place de `W1`….

- Quatre images par page nouvelle ou changée (clair et sombre, 1 280 et 390 px), depuis EC, 12 noms au plus par appel :
  `cd /tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-<lot> <dossier> <noms sans .html…>`
- Le rapport `/tmp/claude-0/s/776445562285/scratchpad/dessin-1d/ECH-<lot>/rapport-cumule.json` ne doit garder aucune alerte « contraste » pour une page de ton lot.
- LISEZMOI : `images-module-1d/LISEZMOI-ECH-<lot>.md`, un court texte, puis un tableau dont l'en-tête est exactement `| Dossier | Page | Compte | Façon | Ce qui change | Règles |`, une ligne par page de ton lot, galeries comprises. « Dossier » est le dossier sous EC ; « Page » est le nom sans `.html`.

## Porte

Aucune porte n'existe pour W13 : `etude-w/verif/porte-lot-w.py` ne connaît que les lots de `etude-w/plan.json` (W1 à W8). Avant de lancer un dessinateur, l'appelant écrit une porte W13, ou étend celle de W avec un plan W13 tiré de ces consignes. Elle vérifie au moins, pour chaque page du lot :
- la page existe (ou, pour une page nouvelle, n'existait pas avant le lot) ; ses quatre images existent ;
- chaque texte à écrire est à l'écran, espaces normalisés, hors de l'`<aside>` ; chaque texte « Retiré » ou « a » est parti de l'écran ;
- chaque ligne de bande donnée est dans la bande, balises ôtées ; pour « claude » et « part-a-creer », les lignes d'avant sont toutes là, dans leur ordre ;
- la page de départ et la page d'origine n'ont pas changé ;
- le LISEZMOI du lot a une ligne par page ; le rapport des captures n'a aucune alerte « contraste ».

D'ici là, le dessinateur fait ces vérifications lui-même et les dit dans son compte rendu.

## Ordre des lots

Les six lots sont indépendants : aucun ne part d'une page d'un autre lot, et aucune page n'est dans deux lots. Ils peuvent se dessiner en même temps.

Hors W13 (vérifié le 20/12/2026) : les plans `etude-w/plan.json` (W1 à W8), `etude-abonnements/plan.json` (AB1 à AB4) et `etude-caisses/plan.json` (K1 à K3) ne touchent aucune page de ces lots, hors des lots finis et commités (W7 et W8 pour les pages N23.8, N23.11, N23.12 et E23.1 ; AB4 pour N24.11 et E24.1, lues seulement ici) ; `git status` de la maquette ne montre aucune page suivie changée. Si un autre lot s'ouvre sur l'une de ces pages, il attend la fin du lot W13 qui la touche.

La copie cliquable de la partie 23 (`/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/`) a été faite avant W13e et W13f : elle se refait après eux si l'appelant la garde.

## Ordre de travail dans ton lot

1. Lis la section de ton lot en entier, puis chaque règle qu'elle cite, dans `/home/user/piliqiediteur/.claude/rules/`, en lecture seule.
2. Pages corrigées à leur place (façon claude) : fais les changements à l'écran, puis ajoute les lignes de bande à la fin.
3. Pages à part et écrans nouveaux : copie la page de départ sous son nom, puis fais les changements et écris la bande, dans l'ordre donné.
4. Galeries (W13c, W13d), une fois les pages finies.
5. Captures de chaque page nouvelle ou changée ; corrige chaque alerte « contraste », puis recapture.
6. LISEZMOI du lot.
7. Vérifications de la section « Porte », faites toi-même tant qu'aucune porte W13 n'existe.

---

## Lot W13a

Trois pages à part, façon ajout-a-part : le débours et la ligne exonérée de « Créer Facture » (067), la case « Gérer les fournisseurs de la société » de 101.

### W13a-1 · Créer Facture avec une ligne de débours

- Départ : `images-module-1d/images-module-06-E6.9-facture-remise-sur-le-total.html`
- Page nouvelle : `images-module-1d/images-module-06-E6.15-creer-facture-debours.html`
- Façon : ajout-a-part. `<title>` : « Créer Facture · débours ».
- Compte : H. Perrin, Responsable de l'établissement Montreuil · Croix-de-Chavaux (SAS Mobile Express), comme la page de départ ; en-tête et menu inchangés.
- Écran (le reste de la page de départ ne change pas) :
  - Client : « SAS Nettoyage Pro Est » choisi à la place de « Sélectionnez une option ».
  - Lignes : une ligne de service, dans le balisage d'une ligne de `images-module-1d/images-module-08-E8.3-facture-sejour.html` (Service, Quantité *, PU HT, PU TTC *, TVA %, Remise %) : « Service MO-REP · Main-d’œuvre de réparation », quantité 1, PU HT 100,00, PU TTC 120,00, TVA 20 %, remise vide.
  - Sous elle, une ligne de débours, dans l'aspect de la ligne « Taxe de séjour » de E8.3 (sans quantité, sans taux, sans remise) : étiquette « Débours », champs « Référence de la pièce * » = « Reçu n° 2027-118734 » et « Montant * » = « 29,76 », et l'aide « Payé au nom et pour le compte du client, refacturé au centime près sur justificatif : sans TVA ni remise, hors chiffre d’affaires. »
  - Boutons sous les lignes : « Ajouter un produit », « Ajouter un service », « Ajouter un débours ».
  - Aide de la remise sur le total : « Répartie sur les lignes au centime près ; la remise ne dépasse jamais le total. » → « Répartie sur les lignes de vente au centime près, jamais sur les débours ; la remise ne dépasse jamais le total. »
  - Totaux : « Total HT 0,00 € · TVA 0,00 € · Total TTC 0,00 € » → « Total HT 100,00 € · TVA 20,00 € · Total TTC 120,00 € · Débours 29,76 € (hors TVA) · Net à payer 149,76 € ».
- Bande (dans cet ordre) :
  1. `<li><b class="marque marque--ajout">Ajout</b> · 067 « Créer Facture » : une ligne « Débours », avec la référence de sa pièce et son montant, sans TVA ni remise, et sa rangée dans les totaux, hors base et hors TVA, comptée dans le net à payer (prix-et-tva.md l. 141 ; prix-et-tva.md l. 80 ; documents-de-vente.md l. 71 ; documents-de-vente.md l. 132).</li>`
  2. `<li><b>Ajout</b> · bouton « Ajouter un débours », dans toute facture de tout établissement (prix-et-tva.md l. 141).</li>`
  3. `<li><b>Changé</b> · « Répartie sur les lignes au centime près ; la remise ne dépasse jamais le total. » → « Répartie sur les lignes de vente au centime près, jamais sur les débours ; la remise ne dépasse jamais le total. » (prix-et-tva.md l. 77).</li>`
  4. `<li><b>Données fixes</b> · l’exemple de la règle : main-d’œuvre de 120,00 € TTC à 20 % (TVA 20,00 €) et carte grise de 29,76 € : net à payer 149,76 € ; le numéro du reçu est inventé (prix-et-tva.md l. 141).</li>`
  5. `<li><b>Ajout</b> · la ligne de débours n’a que ce que la règle lui donne : la référence de sa pièce et son montant ; ni quantité, ni taux, ni remise (documents-de-vente.md l. 132 ; prix-et-tva.md l. 80).</li>`
  6. `<li><b>Ajout</b> · QW13-1, option a : un devis ne porte pas de débours ; ils s’ajoutent à la facture, avec leur pièce. Cette page ne vaut donc que pour 067.</li>`
  7. `<li><b>Changé</b> · « Remise sur le total » de 10 % à vide : les totaux montrés sont ceux des deux lignes seules, sans remise (prix-et-tva.md l. 77).</li>`
  8. `<li><b>Repris</b> · l’en-tête, le menu et les couleurs de images-module-06-E6.9-facture-remise-sur-le-total, avec les corrections que dit sa bande.</li>`

### W13a-2 · Créer Facture avec une ligne exonérée

- Départ : `images-module-1d/images-module-06-E6.9-facture-remise-sur-le-total.html`
- Page nouvelle : `images-module-1d/images-module-06-E6.15-creer-facture-ligne-exoneree.html`
- Façon : ajout-a-part. `<title>` : « Créer Facture · ligne exonérée ».
- Compte : Y. Bernard, Responsable de l'établissement Lyon 3e · Guillotière (SAS Lebrun Mobile), la seule société des images qui a déclaré un motif d'exonération (`images-module-03/N3.4-motifs-d-exoneration.html`).
- Écran :
  - En-tête et menu : ceux de `images-module-1d/images-module-03-E3.1-parametres-fiscaux-page-fermee.html`, page « Factures » en cours : « YB Y. Bernard Responsable de l’établissement Lyon 3e · Guillotière » et « LY Lyon 3e · Guillotière LEBRUN MOBILE · LYN ». Retirés du menu de départ : « Charges de l’établissement », « Télécharger les documents », le groupe « Occasions » et « Livre de police ».
  - Client : « M. Paul Girard ».
  - Lignes, dans le balisage d'une ligne de E8.3, chacune avec, après « Remise % », une case « Exonérée » :
    - « COQ-IP15 · Coque silicone iPhone 15 », quantité 1, PU HT 16,58, PU TTC 19,90, TVA 20 %, case « Exonérée » non cochée ;
    - « Service SOIN-1 · Séance de soins », quantité 1, PU HT 60,00, PU TTC 60,00, TVA « — », case « Exonérée » cochée ; sous la ligne, la liste « Motif d’exonération * » ouverte sur la seule valeur déclarée, choisie : « Soins à finalité thérapeutique des professions de santé · Exonération de TVA, article L. 213-98 du CIBS », et l'aide « Imprimée sur la facture : « Exonération de TVA, article L. 213-98 du CIBS ». Une ligne exonérée n’a pas de TVA : son HT est son TTC. »
  - Totaux : « Total HT 0,00 € · TVA 0,00 € · Total TTC 0,00 € » → « Total HT 76,58 € · TVA 3,32 € · Total TTC 79,90 € ».
- Bande :
  1. `<li><b class="marque marque--ajout">Ajout</b> · 067 « Créer Facture » et 066 « Créer Devis », même éditeur de lignes : la case « Exonérée » de chaque ligne et la liste « Motif d’exonération », ouverte aux seuls motifs que la société a déclarés, avec la mention imprimée (prix-et-tva.md l. 131 ; prix-et-tva.md l. 132 ; documents-de-vente.md l. 87).</li>`
  2. `<li><b>Ajout</b> · ligne exonérée sans TVA : son HT est son TTC ; elle entre au total HT et au total TTC, pas au total TVA (prix-et-tva.md l. 135 ; documents-de-vente.md l. 69).</li>`
  3. `<li><b>Ajout</b> · une société qui n’a déclaré aucun motif ne voit jamais la case (prix-et-tva.md l. 132).</li>`
  4. `<li><b>Changé</b> · compte montré : H. Perrin, Montreuil · Croix-de-Chavaux → Y. Bernard, Responsable de l’établissement Lyon 3e · Guillotière (SAS Lebrun Mobile), dont la société a déclaré le motif des soins (N3.4) ; menu de son rôle, comme E3.1.</li>`
  5. `<li><b>Données fixes</b> · M. Paul Girard et la séance de soins sont inventés ; 16,58 € + 3,32 € = 19,90 € ; 16,58 € + 60,00 € = 76,58 € HT ; 19,90 € + 60,00 € = 79,90 € TTC.</li>`
  6. `<li><b>Changé</b> · « Remise sur le total » de 10 % à vide : les totaux montrés sont ceux des deux lignes seules, sans remise (prix-et-tva.md l. 77).</li>`
  7. `<li><b>Repris</b> · l’en-tête, le menu et les couleurs de images-module-06-E6.9-facture-remise-sur-le-total, avec les corrections que dit sa bande, l’en-tête et le menu changés comme dit plus haut.</li>`

### W13a-3 · 101 « Comptes et rôles » : portée et autorisations de société d'un administrateur

- Départ : `images-module-1d/images-module-22-E22.8-101-comptes-suspendre-un-compte-jetons.html`
- Page nouvelle : `images-module-1d/images-module-04-E4.13-101-comptes-portee-et-autorisations-de-societe.html`
- Façon : ajout-a-part. `<title>` : « Comptes · portée et autorisations de société ».
- Compte : S. Haddad, Propriétaire (SAS Mobile Express), espace de la société, qui regarde le compte de L. Fontaine, administrateur, comme la page de départ.
- Écran :
  - Retiré : la fenêtre « Suspendre » et tout son contenu, dont « Ses 2 jetons de l’API seront révoqués et ses 1 adresses de webhook désactivées. Les outils qui s’en servent s’arrêteront. ».
  - Ajout : la fenêtre ouverte (`role="dialog"`, dans l'aspect de la fenêtre retirée) « Modifier la portée et les autorisations de société », sous-titre « L. Fontaine · Administrateur » :
    - groupe « Accès aux établissements » : boutons radio « Tous les établissements, présents et futurs » (choisi) et « Une sélection d’établissements » ;
    - groupe « Autorisations de société » : cinq cases cochées, les quatre de la fiche, avec leurs textes tels quels (« Établissements : créer (avec tous les établissements), modifier, fermer et rouvrir », « Responsables : … », « Paramètres de la société : … », « Accès : … »), puis « Gérer les fournisseurs de la société », avec l'aide « Créer, modifier, archiver et restaurer les fiches des fournisseurs, avec leur compte bancaire et leurs documents ; voir les achats et les avoirs des établissements de sa portée. » ;
    - boutons « Annuler » et « Enregistrer ».
  - La fiche derrière la fenêtre ne change pas : elle garde ses quatre autorisations (la cinquième n'est pas encore enregistrée).
- Bande :
  1. `<li><b class="marque marque--ajout">Ajout</b> · 101 « Comptes et rôles » : la fenêtre « Modifier la portée et les autorisations de société » d’un administrateur, avec la case « Gérer les fournisseurs de la société » (comptes-et-equipe.md l. 37 ; comptes-et-equipe.md l. 95 ; catalogue.md l. 89).</li>`
  2. `<li><b>Ajout</b> · « Gérer les fournisseurs de la société » ouvre la page « Fournisseurs » de l’espace de la société, son entrée de menu, le compte bancaire et les documents des fiches ; les achats et avoirs ne se lisent que pour les établissements de sa portée (catalogue.md l. 89 ; catalogue.md l. 102 ; ecrans.md l. 92).</li>`
  3. `<li><b>Ajout</b> · la fenêtre envoie la portée et les cases lues à son ouverture ; si elles ont changé depuis, l’enregistrement est refusé sans rien écrire : « Ces autorisations ont changé depuis l’ouverture de la fenêtre. Fermez-la et rouvrez-la pour voir leur état. » (comptes-et-equipe.md l. 95).</li>`
  4. `<li><b>Retiré</b> · la fenêtre « Suspendre » de la page de départ, qui n’appartient pas à cet état.</li>`
  5. `<li><b>Repris</b> · l’en-tête, le menu, la fiche de L. Fontaine et les couleurs de images-module-22-E22.8-101-comptes-suspendre-un-compte-jetons, avec les corrections que dit sa bande.</li>`

---

## Lot W13b

Trois pages à part, façon part-a-creer : X1 (page de l'inscription close), « Cookies et traceurs » (N12) et « Politique de confidentialité » (N10), pour la règle S151 et les traceurs de Stripe.

### W13b-1 · X1 « Inscription close »

- Départ : `images-module-2/X1-inscription-close.html`
- Page nouvelle : `images-module-1d/images-module-2-X1-inscription-close.html`
- Façon : part-a-creer. La page d'origine n'a pas de bande : ajoute l'`<aside>` et sa CSS (voir « Pages sans bande »), et la règle `.marque--correction` si elle manque. `<title>` inchangé.
- Compte : J. Lambert, propriétaire de l'inscription close de SARL Garage Lambert (SIREN 009 324 625), comme la page d'origine.
- Écran :
  - Titre : « Cette inscription est close » → « Inscription close le 05/12/2027 ».
  - Retirés : le bouton du menu latéral (« Ouvrir le menu »), la cloche et son badge « 1 », le bouton « Inscrire la société de nouveau », le bouton « Me déconnecter ».
  - Ajoutés, dans `.pub-actions`, dans cet ordre : « Télécharger mes données » (principal), « Votre profil » (secondaire), « Déconnexion » (secondaire).
  - Le reste ne change pas : la phrase de la clôture, les trois conséquences, le nom du compte en haut.
- Bande :
  1. `<li><b class="marque marque--correction">Correction proposée</b> · <b>X1</b> · Connecté, un compte d’une inscription close ne voit qu’une page « Inscription close le JJ/MM/AAAA », avec « Télécharger mes données », « Votre profil » et « Déconnexion ». Aujourd’hui : « Cette inscription est close », « Inscrire la société de nouveau », « Me déconnecter », une cloche et le menu latéral. Proposé : « Inscription close le 05/12/2027 », « Télécharger mes données », « Votre profil », « Déconnexion », sans cloche ni menu. Elle s’applique, sauf si vous dites non ; si vous dites non, l’écran reste tel qu’il est et la règle se revoit (inscription-et-verification.md l. 50 ; ecrans.md l. 17).</li>`
  2. `<li><b>Changé</b> · « Cette inscription est close » → « Inscription close le 05/12/2027 » (inscription-et-verification.md l. 50).</li>`
  3. `<li><b>Retiré</b> · « Inscrire la société de nouveau » et « Me déconnecter » : la page n’a que les trois gestes de la règle (inscription-et-verification.md l. 50).</li>`
  4. `<li><b>Ajout</b> · « Télécharger mes données », « Votre profil » et « Déconnexion » ; « Votre profil » ouvre le profil de l’inscription close, déjà dessiné (images-module-2-P3-profil-inscription-close) (inscription-et-verification.md l. 50).</li>`
  5. `<li><b>Retiré</b> · la cloche, son badge « 1 » et le bouton du menu latéral : le compte ne voit que cette page (inscription-et-verification.md l. 50).</li>`

### W13b-2 · « Cookies et traceurs » avec les traceurs de Stripe

- Départ : `images-module-2b/N12-cookies-et-traceurs.html`
- Page nouvelle : `images-module-1d/images-module-2b-N12-cookies-et-traceurs.html`
- Façon : part-a-creer (les lignes de la bande d'origine suivent la première ligne, telles quelles). Ajoute `.marque` et `.marque--correction` si elles manquent. `<title>` inchangé.
- Compte : aucun (page publique), comme la page d'origine.
- Écran :
  - « Version du 03/12/2027 » → « Version du 06/12/2027 ».
  - Changé, dans le chapeau : « Il ne pose aucun témoin de mesure d’audience ni de publicité, et aucune de ses pages ne charge de contenu d’un autre site. » → « Il ne pose aucun témoin de mesure d’audience ni de publicité. Seule la page d’un lien de paiement charge le script de Stripe, et seulement si vous l’acceptez sur cette page, qui vous le demande à chaque ouverture. »
  - Ajout, après le tableau « Les témoins de PILIQI », une section `id="traceurs-de-stripe"`, titre « Les traceurs de Stripe, sur la seule page d’un lien de paiement », avec :
    - le texte « Stripe, qui reçoit le paiement d’une facture par un lien, propose de déposer ces traceurs contre la fraude à la carte. Ils ne se posent qu’après « Accepter » sur la page du lien. Après « Refuser », rien de Stripe ne se charge, et « Payer » mène quand même à la page de Stripe. Votre choix ne se garde pas. » ;
    - un tableau aux mêmes colonnes et au même aspect que le premier (Nom, À quoi il sert, Durée, Posé quand), quatre rangées, « À quoi il sert » = « Lutte contre la fraude au paiement par carte » et « Posé quand » = « Après « Accepter », sur la page d’un lien de paiement » pour chacune :
      - « __stripe_mid » · « 1 an » ;
      - « __stripe_sid » · « 30 minutes » ;
      - « m », de m.stripe.com · « 2 ans » ;
      - « Stockage de session de m.stripe.network » · « Jusqu’à la fermeture de l’onglet » ;
    - le lien « Ce que Stripe en fait et vos droits : la politique de confidentialité » (`href="#"`).
- Bande :
  1. `<li><b class="marque marque--correction">Correction proposée</b> · <b>N12</b> · « Cookies et traceurs » liste les traceurs de Stripe, posés avec l’accord du client sur la seule page d’un lien de paiement. Aujourd’hui : « aucune de ses pages ne charge de contenu d’un autre site », sans traceur de Stripe. Proposé : le script de Stripe sur la seule page d’un lien de paiement, avec l’accord du client, et ses quatre traceurs, nom, finalité et durée. Elle s’applique, sauf si vous dites non ; si vous dites non, l’écran reste tel qu’il est et la règle se revoit (ecrans.md l. 41 ; ecrans.md l. 44 ; integrations-et-paiement-en-ligne.md l. 19).</li>`
  2. *(les lignes de la bande d'origine, telles quelles)*
  3. `<li><b>Changé</b> · « Version du 03/12/2027 » → « Version du 06/12/2027 ».</li>`
  4. `<li><b>Changé</b> · « Il ne pose aucun témoin de mesure d’audience ni de publicité, et aucune de ses pages ne charge de contenu d’un autre site. » → « Il ne pose aucun témoin de mesure d’audience ni de publicité. Seule la page d’un lien de paiement charge le script de Stripe, et seulement si vous l’acceptez sur cette page, qui vous le demande à chaque ouverture. » (integrations-et-paiement-en-ligne.md l. 19 ; ecrans.md l. 44).</li>`
  5. `<li><b>Ajout</b> · section « Les traceurs de Stripe, sur la seule page d’un lien de paiement » : __stripe_mid (1 an), __stripe_sid (30 minutes), m de m.stripe.com (2 ans) et le stockage de session de m.stripe.network, pour la lutte contre la fraude au paiement par carte, posés après « Accepter » ; le lien mène à la mention de la politique de confidentialité (ecrans.md l. 41 ; donnees-personnelles.md l. 39).</li>`
  6. `<li><b>Données fixes</b> · la durée du stockage de session, « Jusqu’à la fermeture de l’onglet », est celle de tout stockage de session : la règle n’en donne pas (texte de Claude).</li>`

### W13b-3 · « Politique de confidentialité » : Stripe et la mention de ses traceurs

- Départ : `images-module-2b/N10-politique-de-confidentialite.html`
- Page nouvelle : `images-module-1d/images-module-2b-N10-politique-de-confidentialite.html`
- Façon : part-a-creer. Ajoute `.marque` et `.marque--correction` si elles manquent. `<title>` inchangé.
- Compte : aucun (page publique).
- Écran :
  - « Version du 03/12/2027 » → « Version du 06/12/2027 ».
  - Navigation : « Paiement par un lien » s'ajoute entre « Vos données » et « Vos droits », lien vers `#traceurs-de-stripe`.
  - « Qui reçoit les données » : un point de plus, après « l’INSEE et l’INPI, que PILIQI interroge avec le SIREN saisi. » : « Stripe, quand votre société lui fait recevoir le paiement de ses factures par un lien : votre société le choisit sous son propre contrat ; il reçoit les données du paiement et répond de ses traitements, sans jamais être un sous-traitant de PILIQI. Le compte Stripe de plateforme de l’éditeur ne sert qu’à connecter le compte de votre société et à y agir pour elle. »
  - « Qui reçoit les données » : un point de plus, juste avant celui de Stripe : « La plateforme agréée que votre société désigne pour recevoir et émettre ses factures électroniques : votre société la désigne par son accord formel ; elle reçoit les factures et leurs données et répond de ses traitements, sans jamais être un sous-traitant de PILIQI. »
  - Ajout, avant « Vos droits », une section `id="traceurs-de-stripe"`, titre « Le paiement d’une facture par un lien », dans l'aspect des sections voisines, avec ces paragraphes :
    - « Sur la page d’un lien de paiement, et seulement si vous l’acceptez, Stripe dépose des traceurs et lit votre appareil, votre navigateur, votre activité sur la page et votre adresse IP. »
    - « Pour quoi : la lutte contre la fraude au paiement par carte. »
    - « Lesquels : __stripe_mid (1 an), __stripe_sid (30 minutes), m de m.stripe.com (2 ans) et le stockage de session de m.stripe.network ; la liste est dans « Cookies et traceurs ». » (« Cookies et traceurs » en lien, `href="#"`)
    - « Qui les reçoit : Stripe, qui déclare n’en faire que la lutte contre la fraude et la sécurité. » puis deux liens, `href="#"` : « La politique de confidentialité de Stripe » et « Les réglages des témoins de Stripe ».
    - « Qui en répond : l’éditeur de PILIQI, qui sert la page, et Stripe, conjointement. »
    - « Vos droits : vous refusez ces traceurs sans perdre le paiement, « Payer » menant quand même à la page de Stripe, et votre choix ne se garde pas. Vos autres droits sont plus bas, dans « Vos droits », et dans la politique de confidentialité de Stripe. »
- Bande :
  1. `<li><b class="marque marque--correction">Correction proposée</b> · <b>N10</b> · La politique de confidentialité nomme Stripe comme destinataire, jamais sous-traitant, et porte la mention des traceurs de Stripe que lie la page d’un lien de paiement. Aujourd’hui : Stripe n’est pas nommé. Proposé : Stripe dans « Qui reçoit les données » et la section « Le paiement d’une facture par un lien ». Elle s’applique, sauf si vous dites non ; si vous dites non, l’écran reste tel qu’il est et la règle se revoit (donnees-personnelles.md l. 39 ; integrations-et-paiement-en-ligne.md l. 21).</li>`
  2. *(les lignes de la bande d'origine, telles quelles)*
  3. `<li><b>Changé</b> · « Version du 03/12/2027 » → « Version du 06/12/2027 ».</li>`
  4. `<li><b>Ajout</b> · « Qui reçoit les données » : Stripe, destinataire choisi par la société sous son propre contrat, responsable de ses traitements, jamais sous-traitant de PILIQI ; le compte de plateforme de l’éditeur ne sert qu’à connecter le compte de la société et à y agir pour elle (donnees-personnelles.md l. 39 ; integrations-et-paiement-en-ligne.md l. 21).</li>`
  5. `<li><b>Ajout</b> · section « Le paiement d’une facture par un lien » (ancre #traceurs-de-stripe) : finalité, données lues, noms et durées, destinataire, responsables conjoints, droits ; c’est la mention que lie « En savoir plus sur ces traceurs » de la page d’un lien de paiement (N23.3) (donnees-personnelles.md l. 39 ; integrations-et-paiement-en-ligne.md l. 19 ; ecrans.md l. 41).</li>`
  6. `<li><b>Ajout</b> · entrée « Paiement par un lien » dans la navigation de la page.</li>`
  7. `<li><b>Ajout</b> · « Qui reçoit les données » : la plateforme agréée, destinataire que la société désigne par son accord formel, jamais sous-traitant de PILIQI (donnees-personnelles.md l. 38 ; RGPD, art. 13, 1, e).</li>`

---

## Lot W13c

Cinq écrans nouveaux, façon nouveau : la page publique de l'invitation d'un cabinet, ses deux étapes et ses trois refus. Puis la galerie de la partie 13.

Données fixes communes (de `images-module-13/R13.3-inviter-sur-piliqi.html`, sauf mention) :
- cabinet qui invite : Cabinet Exemple ;
- entreprise invitée : SARL Boulangerie des Quais, SIREN 004 981 270 ; établissements « Boulangerie des Quais · Lyon 2e », SIRET 004 981 270 00012, et « Boulangerie des Quais · Villeurbanne », SIRET 004 981 270 00020 ;
- activités choisies par le cabinet (inventées, parmi les six de PILIQI) : Lyon 2e « Revente d’articles » et « Restauration » ; Villeurbanne « Revente d’articles » ;
- invitation envoyée le 03/12/2027 à 09:41, valable jusqu'au 10/12/2027 à 09:41 ; ouverte le 06/12/2027 ;
- adresse de l'invitation (inventée) : gerance@boulangerie-des-quais.example ; coordonnées saisies par le cabinet dans son dossier (inventées) : contact@boulangerie-des-quais.example, 01 99 00 07 19.
- Pages publiques : en-tête « P PILIQI » et « Déjà inscrit ? Se connecter » ; pied « Mentions légales Politique de confidentialité Conditions générales d’utilisation Aide » (ecrans.md l. 40), comme les pages de départ.

### W13c-1 · L'invitation, étape 1 : votre compte et votre formule

- Départ : `images-module-2b/A3-inscription-proprietaire-v2.html`
- Page nouvelle : `images-module-13/N13.5-invitation-du-cabinet.html`
- Façon : nouveau. `<title>` : « Invitation de votre cabinet ». Ajoute `.marque` et `.marque--nouveau` si elles manquent.
- Compte : la personne invitée, pas encore connectée (page publique du lien de l'invitation).
- Écran :
  - Étapes : la liste d'étapes de A3 devient « 1 Votre compte et votre formule » (en cours) et « 2 Votre abonnement commence » ; « Étape 3 sur 6 » → « Étape 1 sur 2 ».
  - Titre : « Cabinet Exemple vous invite sur PILIQI ».
  - Chapeau : « Cabinet Exemple, votre cabinet d’expertise comptable, vous invite à inscrire SARL Boulangerie des Quais sur PILIQI. En acceptant, vous en devenez le propriétaire. »
  - Ligne : « Invitation envoyée le 03/12/2027 à 09:41 · valable jusqu’au 10/12/2027 à 09:41 ».
  - Bloc « Votre entreprise », en lecture seule : « SARL Boulangerie des Quais · SIREN 004 981 270 », et « Ses données légales (dénomination, forme juridique, capital, immatriculation, siège, représentant légal, n° de TVA) sont lues au registre national des entreprises quand vous acceptez. »
  - Bloc « Vos établissements, choisis par Cabinet Exemple », en lecture seule, deux rangées : « Boulangerie des Quais · Lyon 2e · SIRET 004 981 270 00012 · Revente d’articles, Restauration » et « Boulangerie des Quais · Villeurbanne · SIRET 004 981 270 00020 · Revente d’articles » ; dessous : « Ils ne conviennent pas ? Refusez l’invitation : Cabinet Exemple pourra vous en envoyer une nouvelle. »
  - Bloc « Vos coordonnées, saisies par Cabinet Exemple », en lecture seule : « Adresse e-mail contact@boulangerie-des-quais.example » et « Téléphone 01 99 00 07 19 » ; dessous : « Elles ne remplissent que ce que les registres ne donnent pas. Vous les corrigerez ensuite dans votre société. »
  - Bloc « Votre compte de propriétaire » : « Adresse de connexion gerance@boulangerie-des-quais.example », en lecture seule, avec l'aide « L’adresse de l’invitation devient votre adresse de connexion. » ; puis « Votre mot de passe », « Confirmez-le » et le bloc « Choisissez l’une des deux voies » de A3, tels quels.
  - Bloc « Votre formule » : recopie celui de `images-module-24/N24.11-societe-invitee-par-son-cabinet.html` (formules, cases « Ce qu’il vous faut », paiement, factures, établissements, comptes, prix, phrase des conditions), avec ces seuls changements :
    - « Cabinet Exemple vous a invité sur PILIQI : la Complète est choisie d’office. Votre choix se change jusqu’à la validation de la société. » → « Cabinet Exemple vous invite sur PILIQI : la Complète est choisie d’office. » ;
    - « Comptes 1 sur 3 compris » → « Comptes 3 compris, en plus du vôtre » ;
    - le bouton « Enregistrer » ne se recopie pas.
  - Boutons : « Continuer » (principal) et « Refuser l’invitation » (secondaire).
  - Retirés de A3 : les intitulés « Votre demande » et « Après votre e-mail » de la liste d'étapes, les étapes « Activité », « Entreprise », « Propriétaire », « Établissements », « Votre vente », « Confirmation », le texte « Vous serez le seul propriétaire de la société dans PILIQI : … », le champ « Votre adresse e-mail » et son aide, le bloc « Ce que vous acceptez » (il va à l'étape 2), la phrase du groupe TVA, la vérification anti-robot, « Recevoir le lien d’inscription », « Retour ».
- Bande :
  1. `<li><b class="marque marque--nouveau">Nouvel écran</b> · N13.5 · page publique de l’invitation d’un cabinet, ouverte par son lien, étape 1 : la personne invitée voit en lecture seule l’entreprise, les établissements et les coordonnées choisis par le cabinet, et ne choisit que son mot de passe et sa formule (cabinets.md l. 44 ; cabinets.md l. 48 ; cabinets.md l. 52).</li>`
  2. `<li><b>Ajout</b> · « Invitation envoyée le … · valable jusqu’au … » : 7 × 24 heures après l’envoi (cabinets.md l. 45 ; comptes-et-equipe.md l. 30).</li>`
  3. `<li><b>Ajout</b> · établissements et activités en lecture seule, choisis par le cabinet au répertoire Sirene ; s’ils ne conviennent pas, la personne refuse l’invitation (cabinets.md l. 48).</li>`
  4. `<li><b>Ajout</b> · données légales lues au registre national des entreprises à l’acceptation ; l’e-mail et le téléphone saisis par le cabinet ne remplissent que ce que les registres ne donnent pas, vus ici, corrigés ensuite dans la société (cabinets.md l. 51).</li>`
  5. `<li><b>Ajout</b> · l’adresse de l’invitation devient l’adresse de connexion, en lecture seule (cabinets.md l. 49).</li>`
  6. `<li><b>Ajout</b> · « Votre formule », la Complète choisie d’office, comme N24.11 ; « Comptes 3 compris, en plus du vôtre » : les comptes compris s’ajoutent à celui du propriétaire (cabinets.md l. 52 ; abonnements-formules.md l. 19 ; abonnements-formules.md l. 33).</li>`
  7. `<li><b>Retiré</b> · la vérification anti-robot, le champ de l’adresse et « Je déclare agir pour cette entreprise » de l’inscription ordinaire : le lien secret de l’invitation et l’invitation du cabinet en tiennent lieu (cabinets.md l. 50 ; QW13-5, option a).</li>`
  8. `<li><b>Données fixes</b> · SARL Boulangerie des Quais et ses deux établissements viennent de R13.3 ; les activités, les adresses e-mail et le téléphone sont inventés.</li>`
  9. `<li><b>Changé</b> · « vérifier votre entreprise par courrier recommandé » → « vérifier votre entreprise au répertoire Sirene » : la société invitée naît validée, sans courrier, et PILIQI la contrôle au répertoire Sirene (cabinets.md l. 47 ; cabinets.md l. 50).</li>`

### W13c-2 · L'invitation, étape 2 : votre abonnement commence

- Départ : `images-module-2b/A3-inscription-proprietaire-v2.html`
- Page nouvelle : `images-module-13/N13.5-invitation-du-cabinet-votre-abonnement-commence.html`
- Façon : nouveau. `<title>` : « Invitation de votre cabinet · votre abonnement commence ».
- Compte : la personne invitée, pas encore connectée.
- Écran :
  - Étapes : « 1 Votre compte et votre formule » (fait) et « 2 Votre abonnement commence » (en cours) ; « Étape 2 sur 2 ».
  - Titre : « Votre abonnement commence ».
  - Chapeau : « En acceptant aujourd’hui, le 06/12/2027, vous devenez propriétaire de SARL Boulangerie des Quais, validée sans courrier recommandé : l’invitation de Cabinet Exemple en tient lieu. Votre lien avec Cabinet Exemple naît en même temps. »
  - Carte « Votre abonnement », dans l'aspect de la carte « Votre abonnement commence » de `images-module-1d/images-module-24-E24.1-verification-validee-abonnement-proprietaire.html` :
    - « Formule Complète, payée chaque mois » ;
    - rangées de prix : « Formule Complète · 79,00 € HT (94,80 € TTC) par mois » ; « Établissement en plus · Boulangerie des Quais · Villeurbanne · 20,00 € HT (24,00 € TTC) par mois » ; « Total · 99,00 € HT (118,80 € TTC) par mois » ;
    - « Établissements comptés dès ce jour · 2, dont 1 compris dans la formule », avec les deux noms ;
    - « Comptes comptés dès ce jour · aucun en plus du vôtre, 3 compris » ;
    - « Factures par mois · 20 comprises » ;
    - « Première facture · 01/01/2028, pour les jours du 06/12 au 31/12 : 83,03 € HT (99,64 € TTC) » ;
    - « Ajoutez un moyen de paiement avant le 15/01/2028. »
  - Bloc « Ce que vous acceptez », de A3, avec ces seuls changements : la case « J’accepte les conditions générales d’utilisation de PILIQI. » et sa ligne « Version du 03/12/2027 · Télécharger (PDF) · la date et la version de votre acceptation sont conservées. » restent ; « Je déclare agir pour cette entreprise. » et « Un courrier recommandé partira au représentant légal : seule la saisie de son code valide la société. » se retirent ; le paragraphe « Vos données. … » reste tel quel.
  - Boutons : « Accepter l’invitation » (principal), « Retour » (secondaire), « Refuser l’invitation » (secondaire).
  - Retirés de A3 : tout ce que l'étape 1 retire, plus les champs du mot de passe.
- Bande :
  1. `<li><b class="marque marque--nouveau">Nouvel écran</b> · N13.5 · étape 2 de l’invitation : l’écran « Votre abonnement commence », puis « Accepter l’invitation », qui valide la société sans courrier, commence l’abonnement et fait naître le lien avec la Complète (cabinets.md l. 50 ; cabinets.md l. 52 ; abonnements.md l. 33).</li>`
  2. `<li><b>Ajout</b> · chaque ligne de prix HT et TTC par mois, les établissements et les comptes comptés dès ce jour et la date de la première facture (abonnements.md l. 33 ; abonnements-formules.md l. 19 ; abonnements-formules.md l. 33).</li>`
  3. `<li><b>Ajout</b> · la case des conditions générales, lisibles avant, avec leur version et leur date, acceptées avant la validation et avant tout paiement (comptes-et-equipe.md l. 22 ; abonnements-formules.md l. 53).</li>`
  4. `<li><b>Ajout</b> · l’information courte sur les données personnelles, comme l’inscription ordinaire (comptes-et-equipe.md l. 20 ; QW13-5, option a).</li>`
  5. `<li><b>Données fixes</b> · Complète 79,00 € HT + Villeurbanne 20,00 € HT = 99,00 € HT (118,80 € TTC) ; du 06/12 au 31/12, 26 jours sur 31 : 83,03 € HT (99,64 € TTC), comme E24.1.</li>`
  6. `<li><b>Changé</b> · « vérifier votre entreprise par courrier recommandé » → « vérifier votre entreprise au répertoire Sirene » : la société invitée naît validée, sans courrier, et PILIQI la contrôle au répertoire Sirene (cabinets.md l. 47 ; cabinets.md l. 50).</li>`

### W13c-3 · Lien de l'invitation qui n'est plus valable

- Départ : `images-module-2/L4-lien-invalide.html`
- Page nouvelle : `images-module-13/N13.5-invitation-du-cabinet-lien-plus-valable.html`
- Façon : nouveau. La page de départ n'a pas de bande : ajoute l'`<aside>` et sa CSS (voir « Pages sans bande »), et `.marque`, `.marque--nouveau`. `<title>` : « Lien d’invitation ».
- Compte : aucun (page publique).
- Écran :
  - Le titre « Ce lien n’est plus valable. » reste.
  - « Un lien d’inscription ne vaut que 24 heures et ne sert qu’une fois. Recommencez votre demande : un nouvel e-mail vous sera envoyé. » → « Un lien d’invitation ne vaut que 7 jours et ne sert qu’une fois. Demandez une nouvelle invitation à votre cabinet. »
  - Retirés : « Recommencer l’inscription », et la ligne « Votre société est déjà inscrite et vous attendez un courrier ? Saisir le code du courrier ». « Me connecter » reste.
- Bande :
  1. `<li><b class="marque marque--nouveau">Nouvel écran</b> · N13.5 · lien d’invitation refusé : une seule page, qui ne révèle rien, pour un lien expiré, déjà servi, retiré par le cabinet ou inconnu ; elle ne nomme ni le cabinet ni l’entreprise (connexion-et-securite.md l. 27 ; cabinets.md l. 45).</li>`
  2. `<li><b>Ajout</b> · « Un lien d’invitation ne vaut que 7 jours et ne sert qu’une fois. Demandez une nouvelle invitation à votre cabinet. » (cabinets.md l. 45 ; QW13-5, option a).</li>`

### W13c-4 · Adresse de l'invitation déjà prise

- Départ : `images-module-2/L4-lien-invalide.html`
- Page nouvelle : `images-module-13/N13.5-invitation-du-cabinet-adresse-deja-utilisee.html`
- Façon : nouveau, comme W13c-3 pour l'`<aside>` et la CSS. `<title>` : « Invitation de votre cabinet ».
- Compte : la personne invitée, au moment d'accepter.
- Écran :
  - Titre : « Ce lien n’est plus valable. » → « Invitation de Cabinet Exemple ».
  - Texte : « Un lien d’inscription ne vaut que 24 heures et ne sert qu’une fois. Recommencez votre demande : un nouvel e-mail vous sera envoyé. » → « Demandez à Cabinet Exemple une invitation à une autre adresse e-mail. »
  - Retirés : « Recommencer l’inscription », « Me connecter », et la ligne « Votre société est déjà inscrite et vous attendez un courrier ? Saisir le code du courrier ».
- Bande :
  1. `<li><b class="marque marque--nouveau">Nouvel écran</b> · N13.5 · activation refusée : l’adresse de l’invitation est déjà l’adresse de connexion d’un propriétaire ; seul message, demander au cabinet une invitation à une autre adresse ; rien n’est créé ; le cabinet voit seulement que l’invitation n’est pas activée (cabinets.md l. 49).</li>`
  2. `<li><b>Retiré</b> · tout autre geste ou texte, même « Me connecter » : la page n’a que le message de la règle (cabinets.md l. 49).</li>`

### W13c-5 · Invitation d'un cabinet suspendu

- Départ : `images-module-2/L4-lien-invalide.html`
- Page nouvelle : `images-module-13/N13.5-invitation-du-cabinet-cabinet-suspendu.html`
- Façon : nouveau, comme W13c-3. `<title>` : « Invitation de votre cabinet ».
- Compte : la personne invitée.
- Écran :
  - Titre : « Ce lien n’est plus valable. » → « Invitation de Cabinet Exemple ».
  - Texte : « Un lien d’inscription ne vaut que 24 heures et ne sert qu’une fois. Recommencez votre demande : un nouvel e-mail vous sera envoyé. » → « Cette invitation ne peut pas être acceptée pour le moment. Vous pouvez la refuser. »
  - Boutons : « Recommencer l’inscription » et « Me connecter » retirés ; un seul bouton, « Refuser l’invitation » (secondaire). La ligne du code du courrier est retirée.
- Bande :
  1. `<li><b class="marque marque--nouveau">Nouvel écran</b> · N13.5 · invitation d’un cabinet suspendu : elle ne s’accepte pas, elle se refuse seulement ; le texte ne dit pas pourquoi (cabinets.md l. 32 ; QW13-5, option a).</li>`
  2. `<li><b>Ajout</b> · « Refuser l’invitation », seul geste : rien n’est créé (cabinets.md l. 32).</li>`

### W13c-6 · Galerie de la partie 13

- Galerie : `images-module-13/index.html`
- Chapeau : « 66 écrans » → « 71 écrans » ; « (264 images » → « (284 images » ; « 27 écrans nouveaux » → « 32 écrans nouveaux ».
- Sommaire, groupe « Écrans nouveaux », après « N13.4 · … » : `<li><a href="#sec-N13.5">N13.5 · Invitation d’un cabinet</a></li>`.
- Groupe « Écrans nouveaux », après la dernière carte de N13.4 et avant la section « Images « Tel qu’il est » » : un titre `<h3 id="sec-N13.5">` dans le style des titres voisins, « N13.5 · Invitation d’un cabinet — La page publique de l’invitation : le compte et la formule, l’abonnement qui commence, et ses trois refus. », puis cinq cartes `<section class="ecran" id="<nom>">` comme les cartes voisines (titre, étiquette « Nouvel écran », nom du fichier, une phrase et « Ouvrir la page », quatre figures) :
  - N13.5-invitation-du-cabinet · « Invitation · votre compte et votre formule » ;
  - N13.5-invitation-du-cabinet-votre-abonnement-commence · « Invitation · votre abonnement commence » ;
  - N13.5-invitation-du-cabinet-lien-plus-valable · « Invitation · lien plus valable » ;
  - N13.5-invitation-du-cabinet-adresse-deja-utilisee · « Invitation · adresse déjà utilisée » ;
  - N13.5-invitation-du-cabinet-cabinet-suspendu · « Invitation · cabinet suspendu ».

---

## Lot W13d

Deux écrans nouveaux de l'espace du cabinet, façon nouveau : le plan standard du cabinet et l'écriture d'affectation et de distribution proposée. Puis les galeries des parties 16 et 18.

### W13d-1 · Plan standard du cabinet

- Départ : `images-module-13/R13.5-identite-du-cabinet.html`
- Page nouvelle : `images-module-16/N16.7-plan-standard-du-cabinet.html`
- Façon : nouveau. `<title>` : « Plan standard du cabinet ». La page de départ porte toute sa CSS en ligne : la copie dans `images-module-16/` n'a aucun chemin à corriger.
- Compte : Claire D., Propriétaire du cabinet (Cabinet Exemple), comme la page de départ.
- Écran :
  - Menu du cabinet : « Plan standard » s'ajoute après « Identité du cabinet », page en cours.
  - Titre : « Plan standard du cabinet ».
  - Chapeau : « Les dossiers que votre cabinet tient suivent ce plan. Il part de la liste datée des comptes de PILIQI, gardée entière, et de vos subdivisions. Pour chaque compte de PILIQI, vous pouvez désigner l’une de vos subdivisions comme compte des propositions : une proposition prend ce compte, sinon celui de PILIQI. »
  - Note : « Un compte de PILIQI ne se retire jamais de ce plan. Une désignation s’ajoute, datée ; elle ne change aucune écriture enregistrée. La comptabilité d’une société tenue dans PILIQI garde le plan de PILIQI. »
  - Barre : champ « Rechercher un compte », bouton « Ajouter une subdivision ».
  - Tableau, colonnes « Compte de PILIQI · Intitulé · Vos subdivisions · Compte des propositions · Depuis le · Gestes » :
    - « 401 · Fournisseurs · 401000, 401100 · 401000 · 01/01/2027 · Désigner un autre compte » ;
    - « 411 · Clients · 411000 · 411000 · 01/01/2027 · Désigner un autre compte » ;
    - « 512 · Banques · 512000 · 512000 · 01/01/2027 · Désigner un autre compte » ;
    - « 5118 · Paiements en ligne, à encaisser · 511800 · 511800 · 01/01/2027 · Désigner un autre compte » ;
    - « 6037 · Variation des stocks de marchandises · — · — (compte de PILIQI) · — · Désigner un compte » ;
    - « 6226 · Honoraires · 622600 · 622600 · 01/01/2027 · Désigner un autre compte » ;
    - « 44566 · TVA sur autres biens et services · 445660 · 445660 · 01/01/2027 · Désigner un autre compte ».
  - Au-dessus du tableau, l'étiquette « Extrait · liste des comptes de PILIQI en vigueur depuis le 12/12/2026 » : le tableau n'en montre que sept, sans nombre total.
- Bande :
  1. `<li><b class="marque marque--nouveau">Nouvel écran</b> · N16.7 · le plan standard du cabinet, que seul le propriétaire règle : la liste datée des comptes de PILIQI, gardée entière, ses subdivisions et, pour chaque compte, le compte des propositions désigné dans une table datée, en ajout seul (production-comptable-du-cabinet.md l. 19 ; equipe-du-cabinet.md l. 52).</li>`
  2. `<li><b>Ajout</b> · entrée « Plan standard » du menu du cabinet, pour le propriétaire seul (equipe-du-cabinet.md l. 52).</li>`
  3. `<li><b>Ajout</b> · le plan d’un dossier tenu par le cabinet est ce plan standard ; la comptabilité d’une société garde le plan de PILIQI, qui ne se personnalise pas (production-comptable-du-cabinet.md l. 18 ; comptabilite.md l. 65).</li>`
  4. `<li><b>Ajout</b> · un compte de PILIQI ne se retire jamais : aucun geste de retrait ; une désignation s’ajoute, datée, sans changer aucune écriture enregistrée (production-comptable-du-cabinet.md l. 19 ; comptabilite.md l. 65).</li>`
  5. `<li><b>Données fixes</b> · un extrait de sept comptes, dont 5118, subdivision de PILIQI sous 511 ; la liste entière n’est pas montrée ; les subdivisions à six chiffres et leurs dates sont inventées (comptabilite.md l. 67).</li>`
  6. `<li><b>Ajout</b> · QW13-2, option a : les autres méthodes du cabinet (modèles d’écritures, règles d’affectation, réglage des cycles de révision, modèles de lettres de mission) ne se dessinent ni ne se codent tant que l’éditeur ne les a pas définies.</li>`

### W13d-2 · Écriture d'affectation et de distribution proposée

- Départ : `images-module-18/R18.3-juridique-distribution.html`
- Page nouvelle : `images-module-18/N18.9-ecriture-d-affectation-et-de-distribution.html`
- Façon : nouveau. `<title>` : « Juridique · écriture d’affectation et de distribution ».
- Compte : Claire D., signataire du dossier 0512 SARL Hôtel des Tilleuls (Tenue dans PILIQI), comme la page de départ. La scène est le 28/06/2027, jour de la décision.
- Écran, derrière la fenêtre (la page de départ, avec ces changements) :
  - « Payée le 05/07/2027 » → « Décidée » (deux fois, une par associé) ;
  - « 2777 déposée le 12/08/2027 » → « — » (deux fois) ;
  - retiré : « Rappel « À faire » : IFU 2027 à déposer au plus tard le 15/02/2028. » ;
  - ajout, sous le tableau des associés : la ligne « Écriture d’affectation et de distribution · Proposée » avec le bouton « Voir l’écriture ».
- Écran, la fenêtre ouverte (`role="dialog"`), dans l'aspect de la fenêtre « Valider le travail » de `images-module-11/N11.9-valider-le-stock.html` :
  - titre « Écriture d’affectation et de distribution », sous-titre « Hôtel des Tilleuls · résultat 2026 » ;
  - « Pièce · Décision des associés du 28/06/2027 » ;
  - « Date de l’écriture · 28/06/2027 · journal OD » ;
  - tableau « Compte · Intitulé · Débit · Crédit » :
    - « 120 · Résultat de l’exercice - bénéfice · 64 300,00 · – » ;
    - « 1061 · Réserve légale · – · 3 215,00 » ;
    - « 1068 · Autres réserves · – · 41 085,00 » ;
    - « 457 · Associés - Dividendes à payer · S. Renaud · – · 12 000,00 » ;
    - « 457 · Associés - Dividendes à payer · M. Renaud · – · 8 000,00 » ;
    - « Total · 64 300,00 · 64 300,00 » ;
  - textes : « PILIQI propose l’écriture d’affectation et de distribution, la décision pour pièce ; elle ne s’enregistre jamais seule. » puis « Saisie, elle naît au brouillard ; elle se valide comme toute écriture. » ;
  - boutons « Annuler » et « Saisir au brouillard ».
- Bande :
  1. `<li><b class="marque marque--nouveau">Nouvel écran</b> · N18.9 · l’écriture d’affectation et de distribution que PILIQI propose, la décision des associés pour pièce, avec le geste qui la saisit dans la comptabilité de la société ; elle ne s’enregistre jamais seule (missions-du-cabinet.md l. 42 ; missions-du-cabinet.md l. 37).</li>`
  2. `<li><b>Ajout</b> · le résultat sort de 120, où les à-nouveaux l’ont mis jusqu’à son affectation ; réserve légale, autres réserves et dividendes de chaque associé au crédit (comptabilite-cloture-banque-et-tresorerie.md l. 29 ; missions-du-cabinet.md l. 37).</li>`
  3. `<li><b>Ajout</b> · journal OD de la société ; l’écriture saisie naît au brouillard (comptabilite.md l. 60 ; comptabilite.md l. 27).</li>`
  4. `<li><b>Changé</b> · scène le 28/06/2027, jour de la décision : « Payée le 05/07/2027 » → « Décidée » ; « 2777 déposée le 12/08/2027 » → « — » ; le rappel de l’IFU, qui suit le paiement, est retiré.</li>`
  5. `<li><b>Données fixes</b> · 64 300,00 € = 3 215,00 € + 41 085,00 € + 12 000,00 € + 8 000,00 €, les montants de R18.3 ; intitulés de 1061, 1068 et 457 du plan comptable général.</li>`

### W13d-3 · Galerie de la partie 16

- Galerie : `images-module-16/index.html`
- Chapeau : « 70 pages » → « 71 pages » ; « (280 images » → « (284 images » ; « 18 écrans nouveaux » → « 19 écrans nouveaux ».
- Sommaire, après « N16.6 · Fiche d’une écriture » : `<li><a href="#sec-N16.7">N16.7 · Plan standard du cabinet</a></li>`.
- Groupe « Écrans nouveaux », après la dernière carte de N16.6 et avant `<h2 class="groupe">Questions ouvertes</h2>` : un titre `<h3 id="sec-N16.7">` dans le style des titres voisins, « N16.7 · Plan standard du cabinet : Les comptes de PILIQI, les subdivisions du cabinet et le compte des propositions. », puis la carte `N16.7-plan-standard-du-cabinet`, titre « Plan standard du cabinet », étiquette « Nouvel écran ».

### W13d-4 · Galerie de la partie 18

- Galerie : `images-module-18/index.html`
- Chapeau : « 99 pages » → « 101 pages » ; « (396 images » → « (404 images » ; « 27 écrans nouveaux » → « 29 écrans nouveaux ». La page `N18.8-saisie-ecriture-de-paie`, déjà dessinée (passe C), n’avait pas de carte : elle en reçoit une ici, et le chapeau la compte.
- Sommaire, après « N18.7 · Foyer fiscal d’un dirigeant » : `<li><a href="#sec-N-N18.8">N18.8 · Saisir l’écriture de paie</a></li>` puis `<li><a href="#sec-N-N18.9">N18.9 · Écriture d’affectation et de distribution</a></li>`.
- Groupe « Écrans nouveaux », après la dernière carte de N18.7 et avant `<h2 class="groupe">Questions ouvertes</h2>` : un titre `<h3 id="sec-N-N18.8">` dans le style des titres voisins, « N18.8 · Saisir l’écriture de paie : L’écriture de paie du mois, ouverte par « Saisir l’écriture de paie » de l’onglet « Paie et DSN » (R18.2). », puis la carte `N18.8-saisie-ecriture-de-paie`, titre « Saisir l’écriture de paie », étiquette « Nouvel écran » (ses quatre images existent déjà : ne les recapture pas, la page ne change pas). Ensuite un titre `<h3 id="sec-N-N18.9">` dans le style des titres voisins, « N18.9 · Écriture d’affectation et de distribution : L’écriture que PILIQI propose avec la décision des associés, à saisir au brouillard. », puis la carte `N18.9-ecriture-d-affectation-et-de-distribution`, étiquette « Nouvel écran ».

---

## Lot W13e

Sept pages de la partie 23, façon claude, corrigées à leur place : les onglets « Compte », « Notifications » et « Versements » se retirent ; sur trois d'entre elles, aussi « Dernière notification reçue ».

- Page corrigée : `images-module-23/N23.8-compte-de-la-societe-branche.html`
- Page corrigée : `images-module-23/N23.8-compte-de-la-societe-non-branche.html`
- Page corrigée : `images-module-23/N23.8-compte-de-la-societe-poste-reconnu.html`
- Page corrigée : `images-module-23/N23.8-fenetre-brancher-le-compte-de-la-societe.html`
- Page corrigée : `images-module-23/N23.8-fenetre-couper-le-compte-de-la-societe.html`
- Page corrigée : `images-module-23/N23.8-fenetre-double-authentification.html`
- Page corrigée : `images-module-23/N23.12-compte-d-un-etablissement.html`

Sur chaque page :
- Retiré : l'élément entier `<div class="cx-tabs p21-t" role="tablist">…</div>` et ses trois boutons « Compte », « Notifications », « Versements ». La carte du compte reste où elle est.
- Bande, à la fin : `<li><b>Retiré</b> · les onglets « Compte », « Notifications » et « Versements » au-dessus de la carte : aucune règle ne demande d’écran des notifications ni des versements sur la page d’un compte ; « Intégrations » montre l’état des comptes et les paiements pas encore versés, les versements se lisent et s’affectent dans « Banque » (integrations-et-paiement-en-ligne.md l. 67 ; integrations-et-paiement-en-ligne.md l. 66 ; integrations-et-paiement-en-ligne.md l. 68).</li>`

En plus, sur `N23.8-compte-de-la-societe-branche`, `N23.8-fenetre-couper-le-compte-de-la-societe` et `N23.12-compte-d-un-etablissement` :
- Retiré : la rangée `<div><span>Dernière notification reçue</span><b>…</b></div>` de la carte (une à l'écran ; les mentions dans la bande restent).
- Bande, après la ligne des onglets : `<li><b>Retiré</b> · « Dernière notification reçue » de la carte : aucune règle ne la demande ; une notification de Stripe ne se garde que réduite, dans le journal des interfaces, qui n’est pas un écran de la société (emails-audit-fichiers.md l. 46).</li>`

La galerie de la partie 23 ne nomme pas les onglets : elle ne change pas.

---

## Lot W13f

Deux pages de la partie 23 corrigées à leur place (les onglets), et la fiche d'une facture avec un trop-perçu, page à part.

### W13f-1 · Onglets retirés

- Page corrigée : `images-module-23/N23.11-compte-stripe-refuse.html`
- Page corrigée : `images-module-23/N23.11-connexion-n-a-pas-abouti.html`

Façon claude, comme le lot W13e : retire l'élément `<div class="cx-tabs p21-t" role="tablist">…</div>`, puis ajoute à la fin de la bande la ligne des onglets de W13e, telle quelle. Ces deux pages n'ont pas de « Dernière notification reçue ».

### W13f-2 · Fiche d'une facture avec un trop-perçu

- Départ : `images-module-1d/images-module-23-E23.1-fiche-facture-paiement-en-ligne-recu.html`
- Page nouvelle : `images-module-1d/images-module-23-E23.1-fiche-facture-trop-percu.html`
- Façon : ajout-a-part. `<title>` : « Facture · trop-perçu d’un paiement en ligne ».
- Compte : H. Perrin, Responsable de l'établissement Montreuil · Croix-de-Chavaux (SAS Mobile Express), comme la page de départ.
- Scène : le lien de paiement de FAC-MTR-2027-000394 est ouvert le 02/12/2027 à 14:01 pour 295,10 € ; à 14:03, H. Perrin note le virement de 118,04 € reçu le 27/11/2027 ; à 14:05, Stripe confirme le paiement de 295,10 €, déjà fait.
- Écran (le reste de la page de départ ne change pas) :
  - « Paiements reçus », ligne « Paiement 02/12/2027 Paiement en ligne 177,06 € PS-7Q2F-0A91 REC-MTR-00671 » : sous le montant imputé, la note « Reçu 295,10 € · trop-perçu 118,04 € au crédit du client ».
  - « Totaux et règlement » : après « Restant dû 0,00 € », la rangée « Trop-perçu, au crédit du client 118,04 € ».
  - Bloc nouveau « Trop-perçu », sous « Paiements reçus », dans l'aspect d'une carte d'information de la page :
    - « Stripe a confirmé un paiement de 295,10 € ; 177,06 € soldent cette facture. SAS Nettoyage Pro Est n’a pas d’autre facture impayée dans cet établissement : 118,04 € restent à son crédit, comme un crédit d’avoir. »
    - « Trop-perçu de 118,04 € sur la facture FAC-MTR-2027-000394 : remboursez-le chez Stripe puis notez-le, ou laissez-le en crédit. »
    - bouton « Rembourser » (secondaire).
  - « Passages à la page de Stripe » : la rangée « 30/11/2027 à 18:31 177,06 € Carte Refusé » est retirée ; « 02/12/2027 à 14:05 177,06 € Carte Reçu » → « 02/12/2027 à 14:01 295,10 € Carte Reçu ».
  - « Envois » : la rangée « 27/11/2027 à 14:05 Reçu de paiement … » devient « 02/12/2027 à 14:03 Reçu de paiement … » (même destinataire, même état).
- Bande :
  1. `<li><b class="marque marque--ajout">Ajout</b> · fiche d’une facture dont le paiement en ligne confirmé dépasse le restant dû : il s’enregistre en entier, solde la facture, et l’excédent, faute d’autre facture impayée du client dans l’établissement, reste à son crédit, comme un crédit d’avoir (integrations-et-paiement-en-ligne.md l. 43 ; paiements-et-avoirs.md l. 20).</li>`
  2. `<li><b>Ajout</b> · sur la ligne du paiement en ligne, « Reçu 295,10 € · trop-perçu 118,04 € au crédit du client » ; dans les totaux, la rangée « Trop-perçu, au crédit du client » (paiements-et-avoirs.md l. 20).</li>`
  3. `<li><b>Ajout</b> · bloc « Trop-perçu », avec la phrase de l’« À faire » du propriétaire et du responsable, et « Rembourser », qui ouvre la fenêtre de E23.8 préremplie depuis ce crédit, jamais au-delà (integrations-et-paiement-en-ligne.md l. 43 ; paiements-et-avoirs.md l. 62 ; QW13-4, option a).</li>`
  4. `<li><b>Changé</b> · scène : passage ouvert le 02/12/2027 à 14:01 pour 295,10 €, virement noté à 14:03, paiement confirmé à 14:05 ; le client avait payé chez Stripe avant que le virement soit noté, et l’expiration du passage, demandée par ce virement, est venue trop tard : le code doit accepter cet ordre (integrations-et-paiement-en-ligne.md l. 39 ; integrations-et-paiement-en-ligne.md l. 43) ; le passage refusé du 30/11/2027 est retiré, l’envoi du reçu du virement passe au 02/12/2027 à 14:03.</li>`
  5. `<li><b>Données fixes</b> · 295,10 € − 118,04 € = 177,06 € imputés ; 295,10 € − 177,06 € = 118,04 € de trop-perçu.</li>`
  6. `<li><b>Repris</b> · l’en-tête, le menu, la fiche et les couleurs de images-module-23-E23.1-fiche-facture-paiement-en-ligne-recu, avec les corrections que dit sa bande.</li>`

---

## Lot W13g

Quatre points trouvés en passant (classement 23 à 26). Chacun ferait coder un état, un geste ou un texte faux. Le lot corrige sept pages à leur place et la galerie de la partie 24. **W13g n'est pas indépendant de W13c :** W13g-4 et W13g-5 attendent la fin de W13c (voir l'ordre de travail ci-dessous). Les autres points se font tout de suite.

Façons de ce lot (les sections communes ne les ont pas toutes) :
- **claude** (sources R13.3 et R24.1, N24.11) : comme dans « Façons ».
- **part** (E23.1 et E23.9 de `images-module-1d/`) : ces pages sont déjà les pages à part de deux écrans de la maquette unique. Elles se corrigent à leur place, comme claude :
  - chaque `<li>` de leur bande reste identique, octet pour octet, à sa place ;
  - les lignes données s'ajoutent à la fin ;
  - leur page d'origine, `images-module-23/E23.1-fiche-facture-paiement-en-attente.html` ou `images-module-23/E23.9-a-faire-etablissement-proprietaire.html`, ne change pas.
- **copie** (les deux pages R de `images-module-1d/`) : chacune est aujourd'hui identique, octet pour octet, à sa source (`cmp`, 20/12/2026). Elle ne se corrige jamais à la main.
  1. Avant de toucher la source, vérifie avec `cmp` que la copie lui est encore identique. Sinon, ne touche ni à la source ni à la copie, et dis-le.
  2. Une fois la source finie, recopie-la sur la copie (`cp`).
  3. Vérifie de nouveau avec `cmp`.
  4. Capture les quatre images de la copie.

Ordre de travail du lot (à la place de celui des sections communes) :
1. W13g-1 : la source R13.3, puis sa copie ; la source R24.1, puis sa copie.
2. W13g-2 et W13g-3 : E23.1 et E23.9.
3. W13g-4 : N24.11, seulement une fois W13c fini, car W13c-1 recopie le bloc « Votre formule » de cette page.
   - Avant de la toucher, vérifie que `images-module-13/N13.5-invitation-du-cabinet.html` existe avec ses quatre images, et que `images-module-1d/LISEZMOI-ECH-W13c.md` existe.
   - Sinon, laisse N24.11 et la galerie 24 telles quelles, finis le reste du lot et dis-le.
4. W13g-5 : la galerie 24, après N24.11.
5. Captures, un appel par dossier, depuis EC :
   - `bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W13g images-module-13 R13.3-inviter-sur-piliqi`
   - `bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W13g images-module-24 R24.1-inviter-sur-piliqi-qui-paie N24.11-societe-invitee-par-son-cabinet`
   - `bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W13g images-module-1d images-module-13-R13.3-inviter-sur-piliqi images-module-24-R24.1-inviter-sur-piliqi-qui-paie images-module-23-E23.1-fiche-facture-paiement-en-attente images-module-23-E23.9-a-faire-etablissement-proprietaire`
   - Une alerte « contraste » sur une source ou sur sa copie se corrige sur la source. Recopie ensuite la source sur la copie, puis recapture les deux.
6. LISEZMOI : `images-module-1d/LISEZMOI-ECH-W13g.md`, huit lignes. Dans la colonne « Façon » : claude, copie, part ou galerie.
7. Vérifications de la section « Porte », avec, en plus :
   - chaque copie identique à sa source (`cmp`) ;
   - les deux pages d'origine de `images-module-23/` inchangées (`git diff --quiet` sur chacune) ;
   - pour une page « part », les lignes d'avant toutes là, dans leur ordre.

### W13g-1 · Fenêtre « Inviter sur PILIQI » : mot de passe et activités

- Page corrigée : `images-module-13/R13.3-inviter-sur-piliqi.html`
- Page corrigée : `images-module-1d/images-module-13-R13.3-inviter-sur-piliqi.html`
- Page corrigée : `images-module-24/R24.1-inviter-sur-piliqi-qui-paie.html`
- Page corrigée : `images-module-1d/images-module-24-R24.1-inviter-sur-piliqi-qui-paie.html`
- Façon :
  - claude pour les deux sources, `images-module-13/R13.3-inviter-sur-piliqi.html` et `images-module-24/R24.1-inviter-sur-piliqi-qui-paie.html` ;
  - copie pour les deux pages de `images-module-1d/`, chacune recopiée de sa source finie.
- Compte : Claire D., propriétaire du cabinet (sa qualité « Signataire » s'affiche sous son nom), comme les pages.
- Écran : les mêmes changements sur les deux sources, chacun écrit dans la syntaxe de sa page (R24.1 ferme ses balises vides par `/>`).
  - « Activités à cocher pour chaque établissement » :
    - `<span>Vente de produits de boulangerie</span>` → `<span>Revente d’articles</span>` (case cochée, comme avant) ;
    - `<span>Restauration sur place</span>` → `<span>Restauration</span>` (case non cochée, comme avant).
  - Nouveau champ, juste après celui de l'adresse e-mail (après son aide « L’invitation lui est envoyée ; la création du compte du client lui revient. ») et avant le pied de la fenêtre :
    `<div class="champ"><label class="champ__libelle" for="inv-mdp">Votre mot de passe</label><div class="champ__rangee"><input class="champ__saisie" id="inv-mdp" type="password" value="••••••••••"><button type="button" class="champ__oeil" aria-label="Afficher le mot de passe">…</button></div><p class="champ__aide">Le vôtre, redemandé pour envoyer l’invitation : le client choisit le sien en l’acceptant.</p></div>`
    - Le `…` est l'icône de l'œil du bouton `champ__oeil` de `images-module-1d/images-module-2-T8-transmission-proposer.html`, à recopier telle quelle.
    - Les règles `.champ__rangee` et `.champ__oeil` sont déjà dans la CSS des deux pages.
  - Rien d'autre ne change : SIREN, établissements, adresse e-mail, « Annuler », « Envoyer l’invitation », et sur R24.1 la phrase sur l'abonnement du client.
- Bande de `images-module-13/R13.3-inviter-sur-piliqi.html`, à la fin :
  1. `<li><b>Ajout</b> · champ « Votre mot de passe » avant « Envoyer l’invitation » : le propriétaire du cabinet invite en redonnant son mot de passe ; le client choisit le sien en acceptant l’invitation. La ligne d’avant qui retirait le mot de passe de la fenêtre ne vaut plus (cabinets.md l. 44 ; cabinets.md l. 48).</li>`
  2. `<li><b>Changé</b> · « Vente de produits de boulangerie » → « Revente d’articles » ; « Restauration sur place » → « Restauration » : les activités se cochent parmi les six cases de PILIQI (activites-et-limites.md l. 27 ; activites-et-limites.md l. 28 ; activites-et-limites.md l. 30 ; cabinets.md l. 48).</li>`
- Bande de `images-module-24/R24.1-inviter-sur-piliqi-qui-paie.html`, à la fin :
  1. `<li><b>Ajout</b> · champ « Votre mot de passe » avant « Envoyer l’invitation » : le propriétaire du cabinet invite en redonnant son mot de passe ; le client choisit le sien en acceptant l’invitation (cabinets.md l. 44 ; cabinets.md l. 48).</li>`
  2. La ligne 2 de R13.3, telle quelle.
- Ces deux pages ne changent pas :
  - `images-module-13/R13.3-inviter-limite-du-jour.html` : un état refusé, qui ne montre que le message et l'adresse ;
  - `images-module-13/index.html` : la galerie appartient au lot W13c.

### W13g-2 · Paiement en ligne en attente : la carte, jamais la banque

- Page corrigée : `images-module-1d/images-module-23-E23.1-fiche-facture-paiement-en-attente.html`
- Façon : part.
- Compte : H. Perrin, responsable de l'établissement Montreuil · Croix-de-Chavaux (SAS Mobile Express), comme la page.
- Écran : dans « Passages à la page de Stripe », la rangée du 02/12/2027 à 14:05 change : `<td>Depuis sa banque</td>` → `<td>Carte</td>`. L'état « En attente de confirmation » et le reste de la page ne changent pas.
- Bande, à la fin :
  1. `<li><b>Changé</b> · passage du 02/12/2027 à 14:05 : « Depuis sa banque » → « Carte » ; il reste en attente de confirmation, et la facture reste due (integrations-et-paiement-en-ligne.md l. 40 ; integrations-et-paiement-en-ligne.md l. 41).</li>`

### W13g-3 · « À faire » du propriétaire dans un établissement : pas de « Reconnecter »

- Page corrigée : `images-module-1d/images-module-23-E23.9-a-faire-etablissement-proprietaire.html`
- Façon : part.
- Compte : S. Haddad, propriétaire de SAS Mobile Express, dans l'établissement Montreuil · Croix-de-Chavaux, comme la page.
- Écran :
  - Partie « À faire », bloc des entrées du paiement en ligne (`<div class="ajout ajout--sans-marge" data-etiquette="Ajout">`) : retire la dernière entrée, `<li class="orange">…</li>`, en entier. C'est celle du groupe « Paiement en ligne », avec la phrase « Compte de paiement en ligne de Mobile Express · Montreuil · Croix-de-Chavaux : à reconnecter. » et le bouton « Reconnecter ». Les trois autres entrées du bloc restent.
  - Filtres : `Tout<span class="n">13</span>` → `Tout<span class="n">12</span>` ; `En attente<span class="n">8</span>` → `En attente<span class="n">7</span>`. « Urgent » (2) et « Pour information » (3) ne changent pas.
  - Rien ne remplace cette entrée dans l'établissement. Elle est déjà dessinée dans l'« À faire » de l'espace de la société, avec la phrase de la règle et « Ouvrir » (`images-module-1d/images-module-23-E23.9-a-faire-societe.html`). Cette page ne change pas.
- Bande, à la fin :
  1. `<li><b>Retiré</b> · l’entrée « Compte de paiement en ligne de Mobile Express · Montreuil · Croix-de-Chavaux : à reconnecter. » et son bouton « Reconnecter ». Le propriétaire reconnecte le compte Stripe dans Intégrations, dans l’espace de la société seulement, et une entrée de cette liste porte le bouton de son geste. L’entrée du compte à reconnecter, avec sa phrase, est dans la liste de l’espace de la société (images-module-23-E23.9-a-faire-societe) ; rien ne la remplace dans l’établissement. La ligne d’avant qui l’ajoutait ne vaut plus (integrations-et-paiement-en-ligne.md l. 23 ; integrations-et-paiement-en-ligne.md l. 27 ; tableau-de-bord.md l. 17 ; tableau-de-bord.md l. 58).</li>`
  2. `<li><b>Données fixes</b> · compteurs du filtre : « Tout » 12, « Urgent » 2, « En attente » 7, « Pour information » 3.</li>`

### W13g-4 · Premières étapes d'une société invitée : validée, sans courrier

- Page corrigée : `images-module-24/N24.11-societe-invitee-par-son-cabinet.html`
- Façon : claude. Seulement après la fin de W13c (voir l'ordre de travail du lot).
- Compte : le propriétaire de SAS Boulangerie des Quais (SIREN 004 981 270), invitée par Cabinet Exemple, comme la page.
- Données : invitation envoyée le 03/12/2027 à 09:41 et acceptée le 06/12/2027, comme sur les écrans N13.5 de W13c.
- Écran :
  - Bandeau `<div class="bandeau bandeau--gris">`, qui reste gris :
    - icône : le chemin `M12 6v6h4.5m4.5 0a9 9 0 1 1-18 0 9 9 0 0 1 18 0Z` (une horloge) → `M9 12.75 11.25 15 15 9.75M21 12a9 9 0 1 1-18 0 9 9 0 0 1 18 0Z` (une coche dans un cercle) ;
    - titre : « Votre société attend le code de son courrier recommandé » → « Votre société est validée » ;
    - texte : « Vous la configurez dès maintenant : identité, établissements, équipe, catalogue. Aucune vente, facture, avoir, paiement, devis numéroté, PDF de document ni e-mail à un client n’est possible avant la validation. » → « Vous avez accepté l’invitation de Cabinet Exemple le 06/12/2027 : votre société est validée, sans courrier recommandé. »
  - Étapes :
    - 1re étape (faite) :
      - « Inscription confirmée » → « Invitation acceptée » ;
      - son détail « Boulangerie des Quais · 2 établissements, invitée par Cabinet Exemple, le 03/12/2027 à 09:41 » → « Boulangerie des Quais · 2 établissements, invitée par Cabinet Exemple le 03/12/2027 à 09:41, acceptée le 06/12/2027 ».
    - 2e étape (faite) :
      - « Courrier recommandé envoyé » → « Société validée » ;
      - son détail « Au représentant légal, à l’adresse officielle du siège, le 03/12/2027 » → « Sans courrier : l’invitation de Cabinet Exemple en est la preuve, le 06/12/2027 ».
    - 3e étape : retire en entier l'étape `<li class="etape-demarrage etape-demarrage--en-cours">`, c'est-à-dire « Saisir le code du courrier », son détail « Il valide la société : valable jusqu’au 02/01/2028 » et son bouton « Saisir le code ».
    - « Vérifier vos établissements », « Créer votre équipe » et « Choisir le régime de TVA de la société » ne changent pas.
  - Bloc « Votre formule » : retire-le en entier, avec le `<div class="ajout ajout--sans-marge" data-etiquette="Nouvel écran">` qui l'entoure. Il contient :
    - formules, cases, paiement, factures et établissements ;
    - « Comptes 1 sur 3 compris » ;
    - prix, conditions et notes ;
    - « Enregistrer ».
  - `<title>` : inchangé.
- Bande, à la fin :
  1. `<li><b>Changé</b> · « Votre société attend le code de son courrier recommandé » → « Votre société est validée » : une société invitée par son cabinet naît validée, sans courrier ni QR code, quand la personne accepte l’invitation ; le courrier recommandé ne sert qu’aux sociétés qui s’inscrivent elles-mêmes (cabinets.md l. 50 ; comptes-et-equipe.md l. 30 ; inscription-et-verification.md l. 38).</li>`
  2. `<li><b>Changé</b> · « Inscription confirmée » → « Invitation acceptée » ; « Courrier recommandé envoyé » → « Société validée » (cabinets.md l. 50).</li>`
  3. `<li><b>Retiré</b> · l’étape « Saisir le code du courrier » et son bouton « Saisir le code » : une société invitée n’a aucun code à saisir (cabinets.md l. 50 ; inscription-et-verification.md l. 38).</li>`
  4. `<li><b>Retiré</b> · le bloc « Votre formule ». La personne choisit sa formule sur la page de l’invitation, avant d’accepter (N13.5), et l’acceptation valide la société et commence l’abonnement ; ensuite, la formule ne change que par « Changer votre formule et vos options ». « Votre choix se change jusqu’à la validation », « Rien n’est facturé avant la validation » et « Enregistrer » n’ont plus d’objet. « Comptes 1 sur 3 compris » non plus : il comptait le propriétaire, alors que les comptes compris s’ajoutent au sien. abonnements-formules.md l. 42 le dit depuis QW13-6, option a (cabinets.md l. 50 ; cabinets.md l. 52 ; abonnements-formules.md l. 28 ; abonnements-formules.md l. 42 ; abonnements-formules.md l. 19).</li>`
  5. `<li><b>Données fixes</b> · invitation envoyée le 03/12/2027 à 09:41, acceptée le 06/12/2027, comme sur les écrans N13.5.</li>`

### W13g-5 · Galerie de la partie 24

- Galerie : `images-module-24/index.html`
- Après W13g-4. Le chapeau, le sommaire et les nombres ne changent pas : le lot n'a aucune page nouvelle.
- Titre `<h3 id="sec-N-N24.11">` : « rempli et pour une société invitée par son cabinet. » → « rempli, et les premières étapes d’une société invitée par son cabinet, validée sans courrier. »
- Carte `N24.11-societe-invitee-par-son-cabinet`, phrase : « Les premières étapes d’une société invitée par son cabinet : la Complète choisie d’office. » → « Les premières étapes d’une société invitée par son cabinet, validée dès son acceptation, sans courrier ; sa formule se choisit sur la page de l’invitation. »
- Les images de la carte gardent leurs noms : elles se recapturent avec la page.


## Ton compte rendu

Court, en français :
- les vérifications de la section « Porte », une par une, et leur résultat ;
- les pages corrigées, les pages à part et les écrans nouveaux faits, et les galeries changées ;
- les alertes de contraste corrigées (page, élément, couleurs et contrastes avant et après) et les autres alertes nouvelles des captures ;
- un texte « avant » introuvable à l'écran, s'il y en a (ne l'invente pas) ;
- chaque contradiction trouvée entre ces consignes et une règle : ne la tranche pas, fais le reste et dis-la.

---

## Résumé

**Classement des 22 candidats et des 4 points trouvés en passant** (33 entrées, `classement.json`) :
- à dessiner : 13 (1, 2a, 2c, 6, 7c, 9b, 12, 18, 22 ; et 23, 24, 25, 26, trouvés en passant, lot W13g) ;
- déjà dessiné : 11 (4, 5, 8b, 10a, 13, 14, 15, 16, 17, 19, 20) ;
- ne se dessine pas, aucune règle : 6 (3, 7b, 8a, 9a, 10b, 21 ; pour 21, les onglets déjà dessinés se retirent, lots W13e et W13f) ;
- la règle manque, question à l'éditeur : 3 (2b, 7a, 11).

**Lots** : 30 pages et 4 galeries, en sept lots, sans page partagée. W13a à W13f sont indépendants. W13g attend la fin de W13c pour N24.11 et la galerie 24.
- W13a : 3 pages à part (débours, ligne exonérée, autorisations de société).
- W13b : 3 pages à part (X1, N12, N10).
- W13c : 5 écrans nouveaux N13.5 et la galerie 13.
- W13d : 2 écrans nouveaux (N16.7, N18.9) et les galeries 16 et 18.
- W13e : 7 pages de la partie 23 corrigées à leur place.
- W13f : 2 pages de la partie 23 corrigées à leur place et 1 page à part (trop-perçu).
- W13g : 7 pages corrigées à leur place (R13.3 et R24.1 avec leurs copies de `images-module-1d/`, les pages à part E23.1 et E23.9, N24.11) et la galerie 24. W13g-4 et W13g-5 attendent la fin de W13c, dont W13c-1 recopie le bloc « Votre formule » de N24.11.
- W13e et W13f-1 ne dessinent rien de nouveau : ils retirent des images des onglets qu'aucune règle ne demande (candidat 21, « ne se dessine pas »), pour que le code ne les prenne pas pour de l'aspect. L'appelant peut les écarter ; W13f-2 reste alors seul dans W13f.
- Aucune porte n'existe pour W13 : elle s'écrit avant de lancer les dessinateurs (section « Porte »).

**Questions à l'éditeur** (l'option a s'applique dans les dessins, sauf s'il dit non ; elle est écrite dans les règles, en attendant l'éditeur, par le commit 994de6e9) :
- **QW13-1, débours d'un devis.** prix-et-tva.md l. 141 ne permet les débours que sur une facture, sur justificatif, mais documents-de-vente.md l. 69 et documents-de-vente.md l. 71 donnent une rangée de débours à « Tous » les documents. a) Pas de débours sur un devis : ils s'ajoutent à la facture avec leur pièce, et « Tous » se lit « tous ceux qui en portent ». b) Un devis porte des débours prévus, sans pièce, repris par la facture avec leur pièce.
- **QW13-2, méthodes du cabinet sans contenu.** equipe-du-cabinet.md l. 52 nomme modèles d'écritures, règles d'affectation, cycles de révision et modèles de lettres de mission sans les définir. a) Ils ne se dessinent ni ne se codent tant que l'éditeur ne les a pas définis ; seul le plan standard se dessine (N16.7). b) Claude les définit et les dessine.
- **QW13-3, plaquette.** production-comptable-du-cabinet.md l. 37 la nomme seulement. a) Un seul PDF produit par PILIQI, sans composition (couverture, sommaire, comptes annuels arrêtés, attestation une fois signée) ; « Composer » et « Modèle du cabinet » de N17.3 ne se codent pas. b) Une fenêtre « Composer » avec aperçu paginé.
- **QW13-4, remboursement d'un trop-perçu.** integrations-et-paiement-en-ligne.md l. 47 dit « sans avoir : Émettez d'abord l'avoir », et paiements-et-avoirs.md l. 63 lie le remboursement « à son avoir ». Un trop-perçu n'a pas d'avoir. a) Le remboursement d'un trop-perçu se note depuis ce crédit, jusqu'à lui, sans avoir, lié au paiement qui l'a fait ; un remboursement signalé par Stripe sur ce paiement prépare la note de même. b) Un avoir est exigé d'abord.
- **QW13-5, textes de l'invitation.** a) Les textes de W13c, plus : entreprise inactive au répertoire Sirene, « Votre entreprise n’est pas active au répertoire Sirene : l’invitation ne peut pas être acceptée. Rien n’a été créé. Demandez à Cabinet Exemple de vérifier le SIREN invité. » ; registre injoignable, « Le registre des entreprises ne répond pas : rien n’a été créé. Réessayez plus tard. » ; après un refus, « Invitation refusée : rien n’a été créé. » (alertes, à l'aspect déjà dessiné) ; l'information courte sur les données personnelles de l'inscription ordinaire, sans « Je déclare agir pour cette entreprise » (cabinets.md l. 47 ; cabinets.md l. 51 ; comptes-et-equipe.md l. 20). b) L'éditeur donne ses textes.
- **QW13-6, formule d'une société invitée** (écrite dans les règles le 20/12/2026, commit cb2730cb, option a). abonnements-formules.md l. 42 fait choisir la formule « aux premières étapes », la Complète d'office pour une société invitée par son cabinet, et la fait changer « jusqu'à la validation ». Or cabinets.md l. 52 et abonnements-formules.md l. 28 la font choisir sur la page de l'invitation, et cabinets.md l. 50 valide la société dès l'acceptation. a) cabinets.md l. 50 et cabinets.md l. 52 priment : une société invitée choisit sa formule sur la page de son invitation (N13.5) ; ses premières étapes, après l'acceptation, n'ont pas de bloc « Votre formule » ; la Complète d'office de abonnements-formules.md l. 42 est celle que propose la page de l'invitation, et cette ligne se récrit pour le dire (dessiné par W13g-4). b) abonnements-formules.md l. 42 tient tel quel : il faut alors changer cabinets.md l. 50 et cabinets.md l. 52, pour que la validation ne vienne plus à l'acceptation.

**Trouvé en passant** (rien n'y est touché, sauf ce que reprend un lot, comme dit à la fin de chaque point) :
- `images-module-24/N24.11-societe-invitee-par-son-cabinet.html` dit que la société invitée « attend le code de son courrier recommandé », contre cabinets.md l. 50 et comptes-et-equipe.md l. 30 (elle naît validée, sans courrier). Son « Comptes 1 sur 3 compris » semble compter le propriétaire, alors que abonnements-formules.md l. 19 compte les comptes compris en plus du sien. Repris par W13g-4 : la page passe à « Votre société est validée », et le bloc « Votre formule » part en entier, son « Comptes 1 sur 3 compris » avec lui.
- `images-module-13/R13.3-inviter-sur-piliqi.html` ne redemande pas le mot de passe (cabinets.md l. 44) ; ses activités « Vente de produits de boulangerie » et « Restauration sur place » ne sont pas parmi les six de PILIQI. Repris par W13g-1, avec R24.1 et les deux copies.
- `images-module-1d/images-module-23-E23.1-fiche-facture-paiement-en-attente.html` montre « Depuis sa banque » : la page de Stripe n'a que la carte. Repris par W13g-2.
- `images-module-1d/images-module-23-E23.9-a-faire-etablissement-proprietaire.html` montre « à reconnecter » et « Reconnecter » dans le panneau d'un établissement : un compte se reconnecte dans « Intégrations » seulement (integrations-et-paiement-en-ligne.md l. 23). Repris par W13g-3 : l'entrée se retire, et rien ne la remplace dans l'établissement.
- `images-module-2b/N10-politique-de-confidentialite.html` ne nomme pas non plus la plateforme agréée parmi les destinataires (donnees-personnelles.md l. 39 la range avec Stripe). Repris par W13b-3.
- `images-module-17/N17.2-liasse-preparee.html` ne montre ni les cases ni le tableur : `images-module-11/N11.11-liasse-preparee.html` fait foi.
- `images-module-18/N18.8-saisie-ecriture-de-paie.html` existe mais n'a pas de carte dans `images-module-18/index.html`. Repris par W13d-4.
- La ligne emails-audit-fichiers.md l. 63 (livre des recettes, registre des achats) est rangée dans la section du téléchargement par période, sans être un de ses types (emails-audit-fichiers.md l. 57) : l'éditeur peut la déplacer.
- L'« À faire » du propriétaire, dans l'espace de la société, « [Cabinet] attend votre lien : le lien avec un cabinet est dans la Complète. », avec « Changer votre formule et vos options » (cabinets.md l. 52), n'est dessiné nulle part : il se dessine dans un lot à venir.

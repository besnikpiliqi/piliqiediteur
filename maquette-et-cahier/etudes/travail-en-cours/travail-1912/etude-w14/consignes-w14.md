# Consignes de dessin des lots W14 (W14a et W14b)

Tu dessines des pages HTML de la maquette de PILIQI, en français, selon l'étude W14 (`/tmp/claude-0/s/776445562285/scratchpad/etude-w14/classement.json`). Chaque dessinateur a un lot W14. Ne touche à aucune page d'un autre lot.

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
- Un écran de la maquette unique se garde tel quel (ecrans.md l. 17) : ce qu'une règle lui demande et qui lui manque se dessine sur une page à part de `images-module-1d/`, dans son aspect. Aucune page de ces lots n'est un écran de la maquette unique.
- Un écran nouveau se dessine très moderne, dans l'aspect des écrans voisins déjà acceptés.
- Les données d'exemple ne s'accordent pas d'une page à l'autre. Sur un même écran, les montants restent justes entre eux (lignes, totaux, TVA).

## Façons

- **nouveau** (W14a, W14b) : copie la page de départ sous le nom donné, dans le dossier donné. Vide la liste de la bande. Écris d'abord la ligne `<li><b class="marque marque--nouveau">Nouvel écran</b> · …</li>` donnée, puis une ligne par changement, dans l'ordre donné. La page de départ ne change pas.
- **galerie** (W14a, W14b) : l'`index.html` de la partie se change à sa place : chapeau, sommaire et cartes. Ni image, ni bande.

## Bande

- Les textes de ces consignes sont à écrire tels quels, à l'écran comme dans la bande. À l'écran, l'apostrophe est `’`, comme sur les pages voisines.
- Une ligne de bande s'écrit `<li><b>Ajout</b> · …</li>` (ou `<b>Changé</b>`, `<b>Retiré</b>`, `<b>Données fixes</b>`), sauf la première ligne, qui porte sa marque.
- Aucun `sed` ni remplacement sur tout le fichier : chaque remplacement vise un seul endroit de l'écran, hors de `<aside class="annotation">`.
- « Retiré » : le texte cité part de l'écran. « Changé · « a » → « b » » : « a » part de l'écran (une fois de moins quand il vise une seule ligne) et « b » y est, tel quel.
- **Marques** : si la page n'a pas la règle `.marque{…}` ni la règle de sa marque, recopie-les, avant `</style>`, depuis `images-module-23/N23.3-page-publique-a-payer.html` :
  - `.marque{display:inline-block;padding:0 9px;border-radius:999px;box-shadow:inset 0 0 0 1.5px currentColor;white-space:nowrap}`
  - `.marque--nouveau{color:var(--m1-accent-texte)}`
  - `.marque--ajout{color:var(--m1-inf-texte)}`
  - `.marque--correction{color:var(--m1-att-texte)}`

## Captures et LISEZMOI

Pour les détails (contraste, page trop haute, recapture), suis la section « Captures et LISEZMOI » de `/tmp/claude-0/s/776445562285/scratchpad/etude-w/consignes-dessin-w.md`, en lisant `W14a`… à la place de `W1`….

- Quatre images par page nouvelle (clair et sombre, 1 280 et 390 px), depuis EC, 12 noms au plus par appel :
  `cd /tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-<lot> <dossier> <noms sans .html…>`
- Le rapport `/tmp/claude-0/s/776445562285/scratchpad/dessin-1d/ECH-<lot>/rapport-cumule.json` ne doit garder aucune alerte « contraste » pour une page de ton lot.
- LISEZMOI : `images-module-1d/LISEZMOI-ECH-<lot>.md`, un court texte, puis un tableau dont l'en-tête est exactement `| Dossier | Page | Compte | Façon | Ce qui change | Règles |`, une ligne par page de ton lot, galerie comprise. « Dossier » est le dossier sous EC ; « Page » est le nom sans `.html`.

## Porte

Avant de lancer un dessinateur, l'appelant :
- lance une fois `python3 -I tout.py --date base-W14` dans `/tmp/claude-0/s/776445562285/scratchpad/controles/`, sur le commit 317abf30 de la maquette, sans aucun changement en cours : sans `controles/resultats/base-W14`, la porte dit un problème ;
- relance `python3 -I /tmp/claude-0/s/776445562285/scratchpad/etude-w14/verif/plan_depuis_consignes.py` si ces consignes changent : la porte refuse un plan dont le hachage n'est plus celui des consignes.

Quand tout est fait, lance la porte, en une seule commande, avec ton lot (W14a ou W14b) à la place de `<lot>`. Le verrou fait attendre ton tour quand un autre dessinateur lance la sienne ; compte jusqu'à 30 minutes.

`flock /tmp/claude-0/s/776445562285/scratchpad/etude-v/verif/porte.lock python3 -I /tmp/claude-0/s/776445562285/scratchpad/etude-w14/verif/porte-lot-w14.py <lot>`

- Elle doit dire 0 problème. Chaque problème se corrige dans ton lot, puis tu relances la porte.
- Un problème qui vient d'une page hors de ton lot (un autre dessinateur au travail) se dit dans le compte rendu, sans toucher à cette page.
- Un problème que la porte dit « venu du texte même de la consigne » ne se corrige pas en changeant un texte donné : dis-le dans le compte rendu, l'appelant le tranche.
- Ces avertissements ne bloquent rien (décision du 19/12/2026) :
  - un compte de contrôle plus haut qu'avant ;
  - une erreur d'un contrôle qui ne vérifie que l'accord des données d'exemple d'une page à l'autre (documents, personnes, dossiers, identifiants, établissements).

  Tu n'as pas à les faire tomber : dis-les dans le compte rendu.
- Les autres avertissements s'expliquent un par un.
- La sortie est aussi écrite dans `etude-w14/verif/o-porte-<lot>.txt`.

## Ordre des lots

Les deux lots sont indépendants : aucun ne part d'une page de l'autre, et aucune page n'est dans les deux. Ils peuvent se dessiner en même temps.

Pages lues seulement : les pages de départ (`images-module-13/N13.5-invitation-du-cabinet-votre-abonnement-commence.html`, `images-module-24/N24.12-a-faire-nombre-de-factures.html`, `images-module-24/R24.1-dossiers-invitations-envoyees-qui-paie.html`) et les pages dont une fenêtre se recopie (`images-module-24/N24.10-changer-votre-formule-sous-la-complete.html`, `images-module-24/E24.5-fermer-un-etablissement-fenetre.html`).

Hors W14 (vérifié le 20/12/2026) : les galeries 13 et 24 ont été changées en dernier par le lot W13, commité (317abf30) ; `git status` de la maquette ne montre aucune page suivie changée. Les plans `etude-abonnements`, `etude-w`, `etude-coherence-i`, `etude-r`, `etude-t`, `etude-u`, `etude-v`, `etude-g2-g3` et `etude-w13` citent aussi ces pages. Si un autre lot s'ouvre sur l'une d'elles, il attend la fin du lot W14 qui la touche.

## Ordre de travail dans ton lot

1. Lis la section de ton lot en entier, puis chaque règle qu'elle cite, dans `/home/user/piliqiediteur/.claude/rules/`, en lecture seule.
2. Écrans nouveaux : copie la page de départ sous son nom, puis fais les changements et écris la bande, dans l'ordre donné.
3. Galerie de ton lot, une fois les pages finies.
4. Captures de chaque page nouvelle ; corrige chaque alerte « contraste », puis recapture.
5. LISEZMOI du lot.
6. Porte (section « Porte »), jusqu'à 0 problème.
7. Compte rendu.

---

## Lot W14a

Un écran nouveau, façon nouveau : l'étape 2 de la page publique de l'invitation d'un cabinet, quand la personne a choisi une autre formule que la Complète. Puis la galerie de la partie 13, dont le sommaire ne change pas (il a déjà N13.5).

Données fixes communes (de `images-module-13/N13.5-invitation-du-cabinet-votre-abonnement-commence.html`, sauf mention) :
- cabinet qui invite : Cabinet Exemple ; entreprise invitée : SARL Boulangerie des Quais, SIREN 004 981 270, ses deux établissements « Boulangerie des Quais · Lyon 2e » (compris dans la formule) et « Boulangerie des Quais · Villeurbanne » (en plus) ;
- acceptation le 06/12/2027 ; formule choisie à l'étape 1 : l'Étendue, 45 € HT par mois, payée chaque mois, sans compte ni facture en plus.
- Captures, depuis EC : `bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W14a images-module-13 N13.5-invitation-du-cabinet-votre-abonnement-commence-sans-la-complete`
- LISEZMOI : `images-module-1d/LISEZMOI-ECH-W14a.md`, deux lignes (la page et la galerie).

### W14a-1 · L'invitation, étape 2 : votre abonnement commence, sans la Complète

- Départ : `images-module-13/N13.5-invitation-du-cabinet-votre-abonnement-commence.html`
- Page nouvelle : `images-module-13/N13.5-invitation-du-cabinet-votre-abonnement-commence-sans-la-complete.html`
- Façon : nouveau. `<title>` : « Invitation de votre cabinet · votre abonnement commence sans la Complète ». Ajoute `.marque` et `.marque--nouveau` si elles manquent.
- Compte : la personne invitée, pas encore connectée, qui a choisi l'Étendue à l'étape 1.
- Écran (le reste de la page de départ ne change pas) :
  - Description de la page : « PILIQI · partie 13 · page publique de l’invitation d’un cabinet, étape 2 : votre abonnement commence. » → « PILIQI · partie 13 · page publique de l’invitation d’un cabinet, étape 2 : votre abonnement commence, sans la Complète. »
  - Chapeau : « Votre lien avec Cabinet Exemple naît en même temps. » → « Le lien avec un cabinet est dans la Complète : l’invitation de Cabinet Exemple reste en attente, sans date de fin, jusqu’à ce que vous preniez la Complète, que vous la refusiez ou que Cabinet Exemple la retire. » ; la phrase d'avant, « En acceptant aujourd’hui, le 06/12/2027, vous devenez propriétaire de SARL Boulangerie des Quais, validée sans courrier recommandé : l’invitation de Cabinet Exemple en tient lieu. », reste.
  - Carte de l'abonnement, ces seuls changements :
    - titre : « Formule Complète, payée chaque mois » → « Formule Étendue, payée chaque mois » ;
    - rangée de la formule : `<li><span>Formule Complète</span> <b>79,00 € HT (94,80 € TTC) par mois</b></li>` → `<li><span>Formule Étendue</span> <b>45,00 € HT (54,00 € TTC) par mois</b></li>` ;
    - rangée « Total » : « 99,00 € HT (118,80 € TTC) par mois » → « 65,00 € HT (78,00 € TTC) par mois » ;
    - rangée « Première facture » : « 01/01/2028, pour les jours du 06/12 au 31/12 : 83,03 € HT (99,64 € TTC) » → « 01/01/2028, pour les jours du 06/12 au 31/12 : 54,51 € HT (65,41 € TTC) » ;
    - « Établissement en plus · Boulangerie des Quais · Villeurbanne », « Établissements comptés dès ce jour », « Comptes comptés dès ce jour », « Factures par mois » et « Ajoutez un moyen de paiement avant le 15/01/2028. » restent, avec leurs valeurs.
  - Retiré de l'écran, partout : « Formule Complète ».
  - Boutons : « Accepter l’invitation » (principal), « Retour » et « Refuser l’invitation » (secondaires) restent.
- Bande (dans cet ordre) :
  1. `<li><b class="marque marque--nouveau">Nouvel écran</b> · N13.5 · étape 2 de l’invitation avec une autre formule que la Complète, ici l’Étendue : « Accepter l’invitation » valide la société et commence l’abonnement, sans lien ; l’invitation passe « En attente », sans expiration, jusqu’à ce que la société prenne la Complète, que son propriétaire la refuse ou que le cabinet la retire (cabinets.md l. 52 ; abonnements-formules.md l. 28 ; cabinets.md l. 45).</li>`
  2. `<li><b>Changé</b> · « Votre lien avec Cabinet Exemple naît en même temps. » → « Le lien avec un cabinet est dans la Complète : l’invitation de Cabinet Exemple reste en attente, sans date de fin, jusqu’à ce que vous preniez la Complète, que vous la refusiez ou que Cabinet Exemple la retire. » : le lien ne vaut que dans la Complète du client (cabinets.md l. 52 ; cabinets.md l. 97 ; abonnements-formules.md l. 23).</li>`
  3. `<li><b>Changé</b> · « Formule Complète, payée chaque mois » → « Formule Étendue, payée chaque mois », avec la rangée de la formule, le total et la première facture de l’Étendue ; les établissements, les comptes et les factures comptés dès ce jour ne changent pas (abonnements-formules.md l. 19 ; abonnements-formules.md l. 33 ; abonnements.md l. 33).</li>`
  4. `<li><b>Données fixes</b> · Étendue 45,00 € HT + Villeurbanne 20,00 € HT = 65,00 € HT (78,00 € TTC) par mois ; du 06/12 au 31/12, 26 jours sur 31, chaque ligne arrondie une fois : 37,74 € + 16,77 € = 54,51 € HT, TVA 10,90 €, 65,41 € TTC (abonnements.md l. 30 ; abonnements.md l. 45).</li>`

### W14a-2 · Galerie de la partie 13

- Galerie : `images-module-13/index.html`
- Chapeau : « 71 écrans » → « 72 écrans » ; « (284 images » → « (288 images » ; « 32 écrans nouveaux » → « 33 écrans nouveaux ».
- Titre `<h3 id="sec-N13.5">` : « l’abonnement qui commence, et ses trois refus. » → « l’abonnement qui commence, avec la Complète ou sans elle, et ses trois refus. »
- Groupe « Écrans nouveaux », après la dernière carte de N13.5 et avant la section « Q13.4 · Rappel du secret professionnel — Montré une fois à chaque membre, juste après la mise en service de sa double authentification. » : la carte `N13.5-invitation-du-cabinet-votre-abonnement-commence-sans-la-complete`, titre « Invitation · abonnement sans la Complète », étiquette « Nouvel écran », phrase « Invitation acceptée avec une autre formule que la Complète : la société est validée sans lien, et l’invitation reste en attente. », comme les cartes voisines (nom du fichier, « Ouvrir la page », quatre figures).

---

## Lot W14b

Quatre écrans nouveaux, façon nouveau : l'« À faire » du propriétaire d'une société validée sans la Complète, dont l'invitation de son cabinet est en attente ; la fenêtre où il la refuse ; la fenêtre « Changer votre formule et vos options » où il prend la Complète, qui fait naître le lien ; la page « Dossiers » du cabinet, qui voit l'invitation en attente. Puis la galerie de la partie 24.

Données fixes communes :
- société : SARL Boulangerie des Quais, SIREN 004 981 270 ; établissements « Boulangerie des Quais · Lyon 2e » (compris) et « Boulangerie des Quais · Villeurbanne » (en plus) ;
- invitée par Cabinet Exemple (SIREN 009 900 119, Lyon, inscrit à l'Ordre sous le n° 14-0042871, vérifié) ; validée le 06/12/2027, à l'acceptation, avec l'Étendue, payée chaque mois, sans compte ni facture en plus : 65,00 € HT par mois ; avec la Complète, 99,00 € HT (118,80 € TTC) ;
- propriétaire (inventé, compte que la base n'a pas) : E. Collin, initiales EC ;
- page « Dossiers » du cabinet (W14b-4) : comme sa page de départ, au 03/12/2027, l'invitation envoyée le 28/11/2027.
- Pages W14b-1 à W14b-3 : même tableau de bord, partie « À faire », changé de la même façon ; W14b-2 et W14b-3 y ajoutent chacune une fenêtre.
- Captures, depuis EC : `bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W14b images-module-24 N24.14-a-faire-cabinet-attend-votre-lien N24.14-refuser-l-invitation-fenetre N24.14-changer-votre-formule-prendre-la-complete N24.14-dossiers-invitation-en-attente`
- LISEZMOI : `images-module-1d/LISEZMOI-ECH-W14b.md`, cinq lignes (les quatre pages et la galerie).

### W14b-1 · « À faire » du propriétaire : Cabinet Exemple attend votre lien

- Départ : `images-module-24/N24.12-a-faire-nombre-de-factures.html`
- Page nouvelle : `images-module-24/N24.14-a-faire-cabinet-attend-votre-lien.html`
- Façon : nouveau. `<title>` : « À faire : Cabinet Exemple attend votre lien ». Ajoute `.marque` et `.marque--nouveau` si elles manquent.
- Compte : E. Collin, propriétaire de SARL Boulangerie des Quais, dans l'espace de la société (tableau de bord).
- Écran (le reste de la page de départ ne change pas) :
  - En-tête, menu du compte : `<span class="av av-soc" title="S. Renaud · Propriétaire · SARL Hôtel des Tilleuls">SR</span><span class="who-t"><b>S. Renaud</b><small>Propriétaire · SARL Hôtel des Tilleuls</small></span>` → `<span class="av av-soc" title="E. Collin · Propriétaire · SARL Boulangerie des Quais">EC</span><span class="who-t"><b>E. Collin</b><small>Propriétaire · SARL Boulangerie des Quais</small></span>`
  - Tuile de la société, en tête du menu : `<span class="tav">HO</span><span style="min-width:0"><b>HOTEL DES TILLEULS</b><small>SIREN 002 233 443</small></span>` → `<span class="tav">BQ</span><span style="min-width:0"><b>BOULANGERIE DES QUAIS</b><small>SIREN 004 981 270</small></span>`
  - Titre de la page : `<h1>HOTEL DES TILLEULS</h1>` → `<h1>BOULANGERIE DES QUAIS</h1>`
  - Bienvenue : `<span class="av av-soc" title="S. Renaud · Propriétaire · SARL Hôtel des Tilleuls">SR</span><div class="t"><h2>Bonjour S. Renaud</h2><p>Propriétaire de HOTEL DES TILLEULS</p></div>` → `<span class="av av-soc" title="E. Collin · Propriétaire · SARL Boulangerie des Quais">EC</span><div class="t"><h2>Bonjour E. Collin</h2><p>Propriétaire de BOULANGERIE DES QUAIS</p></div>`
  - Retirés de l'écran, partout : « S. Renaud », « HOTEL DES TILLEULS », « Hôtel des Tilleuls », « 002 233 443 ».
  - Menu : retire l’entrée « Cabinet comptable », le titre « Mon cabinet » et ses neuf entrées « Vue d’ensemble », « Messages », « Documents », « Comptabilité », « Déclarations », « Juridique », « Mission et honoraires », « Le dossier vu par le cabinet » et « Liaison et partage ». Les autres entrées du menu, « Charges », « TVA », « Données personnelles » et « Intégrations » comprises, restent.
  - La carte de la liste, seule carte de la page :
    - cadre de la liste, qui se retire avec sa balise de fin : `<div class="ajout ajout--bas" data-etiquette="Ajout"><div class="liste-cartes">` → `<div class="liste-cartes">` ;
    - pastille : `<span class="pastille pastille--info"><span class="pastille__point"></span>Pour information</span>` → `<span class="pastille pastille--attention"><span class="pastille__point"></span>En attente</span>` ;
    - textes : `<p class="carte-afaire__texte"><b>Abonnement</b> · 16 factures sur les 20 de votre forfait ce mois-ci.</p><p class="carte-afaire__precision">Au-delà, 0,30 € HT la facture.</p>` → `<p class="carte-afaire__texte"><b>Abonnement</b> · Cabinet Exemple attend votre lien : le lien avec un cabinet est dans la Complète.</p><p class="carte-afaire__precision">Avec la Complète, l’invitation de Cabinet Exemple devient votre lien ; vous pouvez aussi la refuser.</p>` ;
    - boutons : `<div class="carte-afaire__actions"><a class="bouton bouton--principal bouton--petit" href="#">Voir mon abonnement</a><a class="bouton bouton--secondaire bouton--petit" href="#">Prendre plus de factures</a></div>` → `<div class="carte-afaire__actions"><a class="bouton bouton--principal bouton--petit" href="#">Changer votre formule et vos options</a><a class="bouton bouton--secondaire bouton--petit" href="#">Refuser l’invitation</a></div>`.
- Bande (dans cet ordre) :
  1. `<li><b class="marque marque--nouveau">Nouvel écran</b> · N24.14 · « À faire » du propriétaire, dans l’espace d’une société validée sans la Complète, dont l’invitation de son cabinet est « En attente » : « Cabinet Exemple attend votre lien : le lien avec un cabinet est dans la Complète. », avec « Changer votre formule et vos options » (cabinets.md l. 52 ; tableau-de-bord.md l. 59 ; abonnements-formules.md l. 28).</li>`
  2. `<li><b>Ajout</b> · l’entrée ne se montre qu’au propriétaire, dans l’espace de la société, jamais dans un établissement ; elle s’arrête quand l’invitation prend fin ou devient le lien ; chaque bouton suit la garde de son geste, que seul le propriétaire fait (cabinets.md l. 52 ; cabinets.md l. 59 ; tableau-de-bord.md l. 59 ; abonnements-formules.md l. 43).</li>`
  3. `<li><b>Ajout</b> · « Refuser l’invitation », second bouton de l’entrée : le propriétaire refuse l’invitation depuis son espace (cabinets.md l. 52 ; QW14-1, option a).</li>`
  4. `<li><b>Changé</b> · « Pour information » → « En attente » : l’entrée attend un geste du propriétaire (tableau-de-bord.md l. 24 ; tableau-de-bord.md l. 17 ; QW14-3, option a).</li>`
  5. `<li><b>Retiré</b> · « Cabinet comptable », « Mon cabinet » et ses neuf entrées du menu : le comptable et « Mon cabinet » ne sont que dans la Complète, et le menu ne montre que les entrées de la formule en vigueur (abonnements-formules.md l. 30 ; abonnements-formules.md l. 23 ; nouveau-piliqi.md l. 35).</li>`
  6. `<li><b>Données fixes</b> · SARL Boulangerie des Quais, SIREN 004 981 270, invitée par Cabinet Exemple, validée le 06/12/2027 à l’acceptation, avec l’Étendue, payée chaque mois ; son propriétaire, E. Collin, est inventé.</li>`

### W14b-2 · Fenêtre « Refuser l'invitation », ouverte depuis l'« À faire »

- Départ : `images-module-24/N24.12-a-faire-nombre-de-factures.html`
- Page nouvelle : `images-module-24/N24.14-refuser-l-invitation-fenetre.html`
- Façon : nouveau. `<title>` : « Refuser l’invitation de Cabinet Exemple ». Ajoute `.marque` et `.marque--nouveau` si elles manquent.
- Compte : E. Collin, propriétaire, comme W14b-1.
- Écran (le reste de la page de départ ne change pas) :
  - En-tête, menu du compte : `<span class="av av-soc" title="S. Renaud · Propriétaire · SARL Hôtel des Tilleuls">SR</span><span class="who-t"><b>S. Renaud</b><small>Propriétaire · SARL Hôtel des Tilleuls</small></span>` → `<span class="av av-soc" title="E. Collin · Propriétaire · SARL Boulangerie des Quais">EC</span><span class="who-t"><b>E. Collin</b><small>Propriétaire · SARL Boulangerie des Quais</small></span>`
  - Tuile de la société, en tête du menu : `<span class="tav">HO</span><span style="min-width:0"><b>HOTEL DES TILLEULS</b><small>SIREN 002 233 443</small></span>` → `<span class="tav">BQ</span><span style="min-width:0"><b>BOULANGERIE DES QUAIS</b><small>SIREN 004 981 270</small></span>`
  - Titre de la page : `<h1>HOTEL DES TILLEULS</h1>` → `<h1>BOULANGERIE DES QUAIS</h1>`
  - Bienvenue : `<span class="av av-soc" title="S. Renaud · Propriétaire · SARL Hôtel des Tilleuls">SR</span><div class="t"><h2>Bonjour S. Renaud</h2><p>Propriétaire de HOTEL DES TILLEULS</p></div>` → `<span class="av av-soc" title="E. Collin · Propriétaire · SARL Boulangerie des Quais">EC</span><div class="t"><h2>Bonjour E. Collin</h2><p>Propriétaire de BOULANGERIE DES QUAIS</p></div>`
  - Retirés de l'écran, partout : « S. Renaud », « HOTEL DES TILLEULS », « Hôtel des Tilleuls », « 002 233 443 ».
  - Menu : retire l’entrée « Cabinet comptable », le titre « Mon cabinet » et ses neuf entrées « Vue d’ensemble », « Messages », « Documents », « Comptabilité », « Déclarations », « Juridique », « Mission et honoraires », « Le dossier vu par le cabinet » et « Liaison et partage ». Les autres entrées du menu, « Charges », « TVA », « Données personnelles » et « Intégrations » comprises, restent.
  - La carte de la liste, seule carte de la page, comme dans W14b-1 :
    - cadre de la liste, qui se retire avec sa balise de fin : `<div class="ajout ajout--bas" data-etiquette="Ajout"><div class="liste-cartes">` → `<div class="liste-cartes">` ;
    - pastille : `<span class="pastille pastille--info"><span class="pastille__point"></span>Pour information</span>` → `<span class="pastille pastille--attention"><span class="pastille__point"></span>En attente</span>` ;
    - textes : `<p class="carte-afaire__texte"><b>Abonnement</b> · 16 factures sur les 20 de votre forfait ce mois-ci.</p><p class="carte-afaire__precision">Au-delà, 0,30 € HT la facture.</p>` → `<p class="carte-afaire__texte"><b>Abonnement</b> · Cabinet Exemple attend votre lien : le lien avec un cabinet est dans la Complète.</p><p class="carte-afaire__precision">Avec la Complète, l’invitation de Cabinet Exemple devient votre lien ; vous pouvez aussi la refuser.</p>` ;
    - boutons : `<div class="carte-afaire__actions"><a class="bouton bouton--principal bouton--petit" href="#">Voir mon abonnement</a><a class="bouton bouton--secondaire bouton--petit" href="#">Prendre plus de factures</a></div>` → `<div class="carte-afaire__actions"><a class="bouton bouton--principal bouton--petit" href="#">Changer votre formule et vos options</a><a class="bouton bouton--secondaire bouton--petit" href="#">Refuser l’invitation</a></div>`.
  - Fenêtre, juste après la zone principale, comme celle de `images-module-24/E24.5-fermer-un-etablissement-fenetre.html` : `</main></div><div class="voile voile--centre"><section aria-labelledby="titre-fenetre" aria-modal="true" class="fenetre" role="dialog">` ; elle reprend la tête, le corps et le pied de la fenêtre de E24.5, avec ces seuls contenus, dans cet ordre :
    - icône de la tête, celle de E24.5 : `<span class="fenetre__icone"><svg aria-hidden="true" class="i" fill="none" height="22" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" viewbox="0 0 24 24" width="22"><circle cx="12" cy="12" r="9"></circle><path d="M12 7.5v5.25M12 16.25h.01" stroke-width="2"></path></svg></span>` ;
    - titre « Refuser l’invitation de Cabinet Exemple » et sous-titre « SARL Boulangerie des Quais » ;
    - texte « Cabinet Exemple a invité votre société sur PILIQI ; elle est validée, et son invitation attend que vous preniez la Complète. » dans `.p21-sous` ;
    - rangées « Cabinet · Cabinet Exemple · SIREN 009 900 119 · Lyon », « Inscription à l’Ordre · n° 14-0042871 · vérifiée », « Établissements qu’elle ouvre · Boulangerie des Quais · Lyon 2e, Boulangerie des Quais · Villeurbanne », « Autorisations proposées · 7 sur 8 : toutes sauf le téléchargement des documents par période » et « Partages proposés · aucun », dans `.liste-donnees` ;
    - chaque rangée s'écrit comme celles de N13.5, la première ainsi : `<li><span>Cabinet</span> <b>Cabinet Exemple · SIREN <span class="nombre-fixe">009 900 119</span> · Lyon</b></li>` ;
    - texte de l'alerte : « Refusée, l’invitation prend fin et aucun lien n’en naît. Votre formule et votre abonnement ne changent pas. » dans `.alerte--info`, l'alerte recopiée de E24.5 avec son icône, sans le cadre d'ajout qui l'entoure dans E24.5 ;
    - début de l'alerte, dont le cadre d'ajout de E24.5 se retire avec sa balise de fin : `<div class="ajout ajout--sans-marge" data-etiquette="Ajout"><div class="alerte alerte--info" role="alert">` → `<div class="alerte alerte--info" role="alert">` ;
    - confirmation, recopiée de E24.5 avec son icône : champ « Code de votre application d’authentification » ; valeur : « 482 917 » ; aide « Confirmez le refus avec le code à 6 chiffres : il est demandé même sur un appareil de confiance. » ;
    - pied, dans cet ordre : `<a class="bouton bouton--secondaire" href="#">Annuler</a><a class="bouton bouton--danger" href="#">Refuser l’invitation</a>`.
- Bande (dans cet ordre) :
  1. `<li><b class="marque marque--nouveau">Nouvel écran</b> · N24.14 · fenêtre « Refuser l’invitation », ouverte par le second bouton de l’entrée « Cabinet Exemple attend votre lien » : le propriétaire seul refuse, depuis son espace, l’invitation « En attente » de son cabinet (cabinets.md l. 52 ; cabinets.md l. 59 ; QW14-1, option a).</li>`
  2. `<li><b>Ajout</b> · la fenêtre montre le cabinet, son inscription à l’Ordre vérifiée, les établissements que l’invitation ouvre et les cases et partages proposés : toutes les cases sauf le téléchargement des documents par période, aucun partage (isolation-cabinets.md l. 47 ; cabinet-hors-des-etablissements.md l. 16 ; cabinets.md l. 58 ; QW14-2, option a).</li>`
  3. `<li><b>Ajout</b> · le code de la double authentification, redemandé même sur un appareil de confiance ; le refus porte son jeton et s’inscrit au journal d’audit de la société et à celui du cabinet (connexion-et-securite.md l. 33 ; connexion-et-securite.md l. 47 ; demandes-repetees.md l. 23 ; emails-audit-fichiers.md l. 44).</li>`
  4. `<li><b>Ajout</b> · après le refus, l’entrée de l’« À faire » s’arrête ; le cabinet voit l’invitation « Refusée » et ne renouvelle son invitation à cette société que 7 × 24 heures après ; l’invitation refusée s’efface 7 jours après sa fin (tableau-de-bord.md l. 59 ; cabinets.md l. 96 ; conservation-et-effacements.md l. 30 ; QW14-7, option a).</li>`
  5. `<li><b>Retiré</b> · « Cabinet comptable », « Mon cabinet » et ses neuf entrées du menu : le comptable et « Mon cabinet » ne sont que dans la Complète, et le menu ne montre que les entrées de la formule en vigueur (abonnements-formules.md l. 30 ; abonnements-formules.md l. 23 ; nouveau-piliqi.md l. 35).</li>`
  6. `<li><b>Données fixes</b> · Cabinet Exemple, SIREN 009 900 119, n° 14-0042871 à l’Ordre, invite SARL Boulangerie des Quais et ses deux établissements ; son propriétaire, E. Collin, est inventé.</li>`

### W14b-3 · « Changer votre formule et vos options » : la Complète prise depuis l'« À faire »

- Départ : `images-module-24/N24.12-a-faire-nombre-de-factures.html`
- Page nouvelle : `images-module-24/N24.14-changer-votre-formule-prendre-la-complete.html`
- Façon : nouveau. `<title>` : « Changer votre formule : prendre la Complète ». Ajoute `.marque` et `.marque--nouveau` si elles manquent.
- Compte : E. Collin, propriétaire, comme W14b-1.
- Écran (le reste de la page de départ ne change pas) :
  - En-tête, menu du compte : `<span class="av av-soc" title="S. Renaud · Propriétaire · SARL Hôtel des Tilleuls">SR</span><span class="who-t"><b>S. Renaud</b><small>Propriétaire · SARL Hôtel des Tilleuls</small></span>` → `<span class="av av-soc" title="E. Collin · Propriétaire · SARL Boulangerie des Quais">EC</span><span class="who-t"><b>E. Collin</b><small>Propriétaire · SARL Boulangerie des Quais</small></span>`
  - Tuile de la société, en tête du menu : `<span class="tav">HO</span><span style="min-width:0"><b>HOTEL DES TILLEULS</b><small>SIREN 002 233 443</small></span>` → `<span class="tav">BQ</span><span style="min-width:0"><b>BOULANGERIE DES QUAIS</b><small>SIREN 004 981 270</small></span>`
  - Titre de la page : `<h1>HOTEL DES TILLEULS</h1>` → `<h1>BOULANGERIE DES QUAIS</h1>`
  - Bienvenue : `<span class="av av-soc" title="S. Renaud · Propriétaire · SARL Hôtel des Tilleuls">SR</span><div class="t"><h2>Bonjour S. Renaud</h2><p>Propriétaire de HOTEL DES TILLEULS</p></div>` → `<span class="av av-soc" title="E. Collin · Propriétaire · SARL Boulangerie des Quais">EC</span><div class="t"><h2>Bonjour E. Collin</h2><p>Propriétaire de BOULANGERIE DES QUAIS</p></div>`
  - Retirés de l'écran, partout : « S. Renaud », « HOTEL DES TILLEULS », « Hôtel des Tilleuls », « 002 233 443 ».
  - Menu : retire l’entrée « Cabinet comptable », le titre « Mon cabinet » et ses neuf entrées « Vue d’ensemble », « Messages », « Documents », « Comptabilité », « Déclarations », « Juridique », « Mission et honoraires », « Le dossier vu par le cabinet » et « Liaison et partage ». Les autres entrées du menu, « Charges », « TVA », « Données personnelles » et « Intégrations » comprises, restent.
  - La carte de la liste, seule carte de la page, comme dans W14b-1 :
    - cadre de la liste, qui se retire avec sa balise de fin : `<div class="ajout ajout--bas" data-etiquette="Ajout"><div class="liste-cartes">` → `<div class="liste-cartes">` ;
    - pastille : `<span class="pastille pastille--info"><span class="pastille__point"></span>Pour information</span>` → `<span class="pastille pastille--attention"><span class="pastille__point"></span>En attente</span>` ;
    - textes : `<p class="carte-afaire__texte"><b>Abonnement</b> · 16 factures sur les 20 de votre forfait ce mois-ci.</p><p class="carte-afaire__precision">Au-delà, 0,30 € HT la facture.</p>` → `<p class="carte-afaire__texte"><b>Abonnement</b> · Cabinet Exemple attend votre lien : le lien avec un cabinet est dans la Complète.</p><p class="carte-afaire__precision">Avec la Complète, l’invitation de Cabinet Exemple devient votre lien ; vous pouvez aussi la refuser.</p>` ;
    - boutons : `<div class="carte-afaire__actions"><a class="bouton bouton--principal bouton--petit" href="#">Voir mon abonnement</a><a class="bouton bouton--secondaire bouton--petit" href="#">Prendre plus de factures</a></div>` → `<div class="carte-afaire__actions"><a class="bouton bouton--principal bouton--petit" href="#">Changer votre formule et vos options</a><a class="bouton bouton--secondaire bouton--petit" href="#">Refuser l’invitation</a></div>`.
  - Fenêtre : recopie de `images-module-24/N24.10-changer-votre-formule-sous-la-complete.html` sa fenêtre « Changer votre formule et vos options », voile et icônes compris, juste après la zone principale, comme dans cette page : `</main></div><div class="voile voile--centre"><section aria-labelledby="titre-fenetre" aria-modal="true" class="fenetre fenetre--large" role="dialog">` ; puis, dans cette fenêtre, ces seuls changements :
    - sous-titre : « SAS Mobile Express » → « SARL Boulangerie des Quais » ;
    - formule Étendue : `<label class="p24-radio p24-radio--on"><input checked="" name="formule" type="radio"/> <span><b>Étendue 45 € HT</b>` → `<label class="p24-radio"><input name="formule" type="radio"/> <span><b>Étendue 45 € HT · votre formule</b>` ;
    - formule Complète : `<label class="p24-radio"><input name="formule" type="radio"/> <span><b>Complète 79 € HT · votre formule</b>` → `<label class="p24-radio p24-radio--on"><input checked="" name="formule" type="radio"/> <span><b>Complète 79 € HT</b>` ;
    - Établissements : « 5, dont 1 compris : ils suivent vos établissements ouverts » → « 2, dont 1 compris : ils suivent vos établissements ouverts » ;
    - Comptes : « 13, dont 3 compris : ils suivent votre équipe » → « 3, dont 3 compris : ils suivent votre équipe » ;
    - Factures par mois : « 200 (inchangé) » → « 20 (inchangé) » ;
    - aide des factures : « Par dizaine, de 30 à 490 par mois : 20 comprises, 0,20 € HT chacune en plus ; 500 ou plus, sur devis. » → « 20 comprises ; en plus, par 10, de 30 à 490 par mois, 0,20 € HT chacune ; au-delà de 490 en plus, sur devis ; chaque facture au-delà du nombre du mois, 0,30 € HT. » ;
    - première note : « Dès le 01/01/2028 : 211,00 € HT par mois (246,90 € TTC), au lieu de 245,00 € HT. » → « Dès aujourd’hui : 99,00 € HT par mois (118,80 € TTC), au lieu de 65,00 € HT. » ;
    - premier paragraphe de l'alerte, qui garde sa classe et son icône : « Ce jour-là, votre lien avec Cabinet Exemple prend fin ; votre comptabilité générale passe en lecture seule : elle se lit, se télécharge et s’exporte, et vos écritures s’exportent toujours au format du FEC ; le paiement de vos factures par un lien s’arrête. Rien ne s’efface. » → « En enregistrant, vous prenez la Complète, et l’invitation de Cabinet Exemple devient votre lien, dans le même geste. » ;
    - second paragraphe de l'alerte : « Votre déclaration de TVA (CA3) reste préparée ; c’est vous qui la déposez. » → « Le lien ouvre à Cabinet Exemple vos établissements Boulangerie des Quais · Lyon 2e et Boulangerie des Quais · Villeurbanne, avec toutes les autorisations sauf le téléchargement des documents par période, et aucun partage : vous les réglez ensuite à tout moment. » ;
    - aide de la confirmation : « Confirmez l’enregistrement avec le code à 6 chiffres. Sans double authentification, PILIQI demande votre mot de passe. » → « Confirmez l’enregistrement avec le code à 6 chiffres : il est demandé même sur un appareil de confiance. » ;
    - « Code de votre application d’authentification », « 482 917 », « Une baisse prend effet le 1er du mois suivant ; vous pouvez l’annuler jusque-là. », « Simple 13 € HT », « Essentielle 25 € HT », « Annuler » et « Enregistrer le changement » restent ;
    - le texte d'en-tête de la fenêtre reste aussi : « Chaque formule a tout ce qu’a celle d’en dessous. Une hausse prend effet le jour même. »
- Bande (dans cet ordre) :
  1. `<li><b class="marque marque--nouveau">Nouvel écran</b> · N24.14 · « Changer votre formule et vos options », ouverte par le premier bouton de l’entrée « Cabinet Exemple attend votre lien », la Complète choisie : en enregistrant, la société prend la Complète et son invitation « En attente » devient le lien (cabinets.md l. 52 ; abonnements-formules.md l. 28 ; cabinets.md l. 35).</li>`
  2. `<li><b>Ajout</b> · l’alerte dit que le lien naît dans le même geste, avec les établissements et les autorisations de l’invitation, que le propriétaire règle ensuite ; il en va de même quelle que soit la page d’où la fenêtre s’ouvre (cabinets.md l. 52 ; cabinets.md l. 62 ; QW14-2, option a).</li>`
  3. `<li><b>Ajout</b> · « Dès aujourd’hui » : une hausse prend effet le jour même, et ce jour compte à la Complète ; le mois a une ligne par formule (abonnements-formules.md l. 42 ; abonnements.md l. 46).</li>`
  4. `<li><b>Ajout</b> · les options de SARL Boulangerie des Quais : 2 établissements, dont 1 compris ; 3 comptes, ceux compris, le nombre ne descendant jamais sous eux ; 20 factures ; l’aide des factures dit la règle des options : par 10, de 30 à 490 en plus, sur devis au-delà, 0,30 € HT chaque facture au-delà du nombre du mois (abonnements-formules.md l. 33 ; abonnements-formules.md l. 37 ; abonnements-formules.md l. 19).</li>`
  5. `<li><b>Ajout</b> · le code de la double authentification, redemandé même sur un appareil de confiance, jamais depuis un poste reconnu ; l’aide ne parle plus d’un mot de passe à la place du code, le propriétaire ayant toujours la double authentification ; le changement porte son jeton, s’inscrit au journal d’audit de la société, avec l’avant et l’après, et à celui du cabinet pour le lien qui naît, et un e-mail le confirme au propriétaire (abonnements-formules.md l. 43 ; connexion-et-securite.md l. 33 ; connexion-et-securite.md l. 47 ; demandes-repetees.md l. 23 ; emails-audit-fichiers.md l. 44 ; comptes-et-equipe.md l. 101).</li>`
  6. `<li><b>Ajout</b> · la fenêtre envoie l’invitation qu’elle a lue ; l’enregistrement verrouille d’abord la ligne de la société et relit l’invitation : si elle n’est plus « En attente », rien ne s’écrit (cabinets.md l. 42 ; QW14-4, option a).</li>`
  7. `<li><b>Retiré</b> · « Cabinet comptable », « Mon cabinet » et ses neuf entrées du menu : le comptable et « Mon cabinet » ne sont que dans la Complète, et le menu ne montre que les entrées de la formule en vigueur (abonnements-formules.md l. 30 ; abonnements-formules.md l. 23 ; nouveau-piliqi.md l. 35).</li>`
  8. `<li><b>Données fixes</b> · Étendue 45 € HT + Villeurbanne 20 € HT = 65,00 € HT par mois ; Complète 79 € HT + 20 € HT = 99,00 € HT (118,80 € TTC) par mois ; son propriétaire, E. Collin, est inventé.</li>`

### W14b-4 · Page « Dossiers » du cabinet : l'invitation en attente

- Départ : `images-module-24/R24.1-dossiers-invitations-envoyees-qui-paie.html`
- Page nouvelle : `images-module-24/N24.14-dossiers-invitation-en-attente.html`
- Façon : nouveau. `<title>` : « Dossiers : invitation en attente ». Ajoute `.marque` et `.marque--nouveau` si elles manquent.
- Compte : Claire D., propriétaire du cabinet, comme la page de départ.
- Écran (le reste de la page de départ ne change pas) :
  - Liste des dossiers, rangée du dossier 0719 : « Invitation envoyée le 28/11/2027 · expire le 05/12/2027 » → « Invitation envoyée le 28/11/2027 · En attente » ; sa pastille « Invitation envoyée » et son rôle « Signataire » restent.
  - Sous le titre « Invitations envoyées » : « Les entreprises pas encore inscrites que votre cabinet a invitées à PILIQI. » → « Les entreprises que votre cabinet a invitées à PILIQI quand elles n’y étaient pas encore inscrites. » ; la phrase qui suit, « Vous en envoyez au plus 50 par jour, invitations et demandes comprises. », reste.
  - Rangée de SARL Boulangerie des Quais dans la liste des invitations envoyées :
    - nom : `<span><b>SARL Boulangerie des Quais</b> · jusqu’au 05/12/2027</span>` → `<span><b>SARL Boulangerie des Quais</b></span>` ;
    - détail : `SIREN <span class="nombre-fixe">004 981 270</span> · envoyée le 28/11/2027 · expire dans 2 jours` → `SIREN <span class="nombre-fixe">004 981 270</span> · envoyée le 28/11/2027` ;
    - état : `<span class="pastille pastille--info"><span class="pastille__point"></span>Envoyée</span>` → `<span class="pastille pastille--attention"><span class="pastille__point"></span>En attente</span>` ; le bouton « Retirer » reste, à sa droite.
  - Les rangées de « Garage Dubois », « Atelier du Port », « Atelier Berthier » et « Garage Lemoine » restent.
- Bande (dans cet ordre) :
  1. `<li><b class="marque marque--nouveau">Nouvel écran</b> · N24.14 · page « Dossiers » du cabinet, vue par Claire D., propriétaire du cabinet : l’invitation acceptée par une société qui n’a pas pris la Complète se montre « En attente », sans la raison et sans date de fin (cabinets.md l. 46 ; cabinets.md l. 52 ; abonnements-formules.md l. 28).</li>`
  2. `<li><b>Changé</b> · « Envoyée » → « En attente » : l’invitation « En attente » n’expire pas ; « jusqu’au 05/12/2027 » et « expire dans 2 jours » partent de sa rangée (cabinets.md l. 45 ; cabinets.md l. 46).</li>`
  3. `<li><b>Changé</b> · « Invitation envoyée le 28/11/2027 · expire le 05/12/2027 » → « Invitation envoyée le 28/11/2027 · En attente » : le dossier reste en invitation tant qu’aucun lien n’est né (equipe-du-cabinet.md l. 61 ; cabinets.md l. 46).</li>`
  4. `<li><b>Ajout</b> · « Retirer » reste sur l’invitation « En attente » : le propriétaire du cabinet la retire tant qu’aucun lien n’en est né ; retirée, elle s’efface 48 heures après sa fin (cabinets.md l. 43 ; cabinets.md l. 45 ; cabinets.md l. 52 ; conservation-et-effacements.md l. 30).</li>`
  5. `<li><b>Changé</b> · « Les entreprises pas encore inscrites que votre cabinet a invitées à PILIQI. » → « Les entreprises que votre cabinet a invitées à PILIQI quand elles n’y étaient pas encore inscrites. » : une invitation « En attente » vise une société désormais inscrite (cabinets.md l. 52).</li>`
  6. `<li><b>Données fixes</b> · page du 03/12/2027 ; invitation de SARL Boulangerie des Quais envoyée le 28/11/2027, acceptée avec une autre formule que la Complète ; rien ne dit au cabinet laquelle (cabinets.md l. 46).</li>`

### W14b-5 · Galerie de la partie 24

- Galerie : `images-module-24/index.html`
- Chapeau : « 114 pages » → « 118 pages » ; « (456 images » → « (472 images » ; « 84 écrans nouveaux » → « 88 écrans nouveaux ».
- Sommaire, groupe « Écrans nouveaux », après « N24.13 · Passer à l’année, revenir au mois » : `<li><a href="#sec-N-N24.14">N24.14 · Invitation en attente de la Complète</a></li>`.
- Groupe « Écrans nouveaux », après la dernière carte de N24.13 et avant la section « EM24.1 · E-mail : Votre facture : Prélèvement SEPA et carte. » : un titre `<h3 id="sec-N-N24.14">` dans le style des titres voisins, « N24.14 · Invitation en attente de la Complète : La carte du propriétaire, le refus de l’invitation, la Complète prise depuis la carte, qui fait naître le lien, et l’invitation en attente vue par le cabinet. », puis quatre cartes `<section class="ecran" id="<nom>">` comme les cartes voisines (titre, étiquette « Nouvel écran », nom du fichier, la phrase donnée et « Ouvrir la page », quatre figures) :
  - N24.14-a-faire-cabinet-attend-votre-lien · « Cabinet Exemple attend votre lien » · phrase « Le propriétaire d’une société validée sans la Complète voit que son cabinet attend le lien. » ;
  - N24.14-refuser-l-invitation-fenetre · « Refuser l’invitation » · phrase « La fenêtre où le propriétaire refuse l’invitation en attente de son cabinet. » ;
  - N24.14-changer-votre-formule-prendre-la-complete · « Prendre la Complète » · phrase « La Complète prise depuis la carte : l’invitation en attente devient le lien, dans le même geste. » ;
  - N24.14-dossiers-invitation-en-attente · « Dossiers : invitation en attente » · phrase « La page des dossiers du cabinet : l’invitation acceptée sans la Complète est en attente, sans date de fin. »


## Ton compte rendu

Court, en français :
- le résultat de la porte (problèmes et avertissements) ;
- les écrans nouveaux faits et la galerie changée ;
- les alertes de contraste corrigées (page, élément, couleurs et contrastes avant et après) et les autres alertes nouvelles des captures ;
- un texte « avant » introuvable à l'écran, s'il y en a (ne l'invente pas) ;
- chaque contradiction trouvée entre ces consignes et une règle : ne la tranche pas, fais le reste et dis-la.

---

## Résumé

**Classement des 18 candidats** (18 entrées, `classement.json`) :
- à dessiner : 5 (1, 3, 5, 6, 8 ; lots W14a et W14b) ;
- déjà dessiné : 6 (2, 9, 10, 11, 13, 14) ;
- ne se dessine pas, aucune règle : 2 (4, 12) ;
- la règle manque, question à l'éditeur : 5 (7, 15, 16, 17, 18).

**Lots** : 5 pages nouvelles et 2 galeries, en deux lots indépendants, sans page partagée.
- W14a : 1 écran nouveau N13.5 (l'étape 2 de l'invitation sans la Complète) et la galerie 13.
- W14b : 4 écrans nouveaux N24.14 (l'« À faire » du propriétaire, le refus de l'invitation, la Complète prise qui fait naître le lien, l'invitation « En attente » vue par le cabinet) et la galerie 24.
- La porte existe : `etude-w14/verif/porte-lot-w14.py`, avec son plan `etude-w14/plan.json`, tiré de ces consignes ; l'appelant lance d'abord `controles/tout.py --date base-W14` (section « Porte »).

**Questions à l'éditeur** (l'option a s'applique dans les dessins, sauf s'il dit non) :
- **QW14-1, refus depuis l'espace de la société.** cabinets.md l. 52 met fin à l'invitation « En attente » si le propriétaire la refuse depuis son espace, sans dire où ni comment. a) Un second bouton « Refuser l’invitation » sur l'entrée de l'« À faire », qui ouvre une fenêtre : le cabinet, son inscription à l'Ordre, les établissements, cases et partages proposés (isolation-cabinets.md l. 47), le code de la double authentification (connexion-et-securite.md l. 33), le jeton et les journaux d'audit de la société et du cabinet ; l'entrée s'arrête et le cabinet voit « Refusée ». b) Une page « Invitation de votre cabinet » dans l'espace de la société, ouverte par l'entrée, avec « Passer à la Complète et accepter » et « Refuser ».
- **QW14-2, établissements, cases et partages du lien né de l'invitation.** cabinets.md l. 52 fait naître le lien « avec les établissements et les autorisations de l'invitation », mais la fenêtre « Inviter sur PILIQI » ne fait choisir au cabinet ni cases ni partages, et cabinets.md l. 62 donne « Tous les établissements, présents et futurs » par défaut. a) Les cases par défaut, toutes sauf le téléchargement des documents par période (cabinet-hors-des-etablissements.md l. 16 ; cabinets.md l. 58), aucun partage, et les établissements de l'invitation, en sélection ; le propriétaire les règle ensuite dans « Mon cabinet ». b) « Tous les établissements, présents et futurs », ou une invitation qui propose ses cases et ses partages, choisis par le cabinet dans « Inviter sur PILIQI » (R13.3 et R24.1 à redessiner).
- **QW14-3, textes.** a) Les textes de ces consignes, l'entrée de l'« À faire » rangée « En attente » (tableau-de-bord.md l. 24) ; après le refus, le message « Invitation de Cabinet Exemple refusée. » ; pour une fenêtre périmée, le message de QW14-4. b) Les textes que l'éditeur donne.
- **QW14-4, fenêtre périmée ou gestes en même temps.** cabinets.md l. 42 fait verrouiller la ligne de la société et relire l'état à chaque geste qui crée ou termine un lien. a) La fenêtre envoie l'uuid de l'invitation qu'elle a lue ; la transaction de la prise de la Complète verrouille la ligne de la société et relit l'invitation ; si elle n'est plus « En attente » (retirée, refusée dans un autre onglet, déjà devenue le lien), rien ne s'écrit, ni formule ni lien : « L’invitation de Cabinet Exemple ne peut plus devenir votre lien : fermez la fenêtre et rouvrez-la. » ; tests du groupe `concurrence` : Complète et retrait, Complète et refus, deux prises de la Complète, Complète et tâche de chaque heure. b) La Complète se prend quand même, sans lien.
- **QW14-5, cabinet qui n'est plus vérifié ou actif, ou suspendu, quand la société prend la Complète.** cabinets.md l. 31 et cabinets.md l. 32 lui interdisent de lier un client, et cabinets.md l. 35 fait naître le lien à la prise de la Complète. a) La Complète se prend sans lien, et l'invitation prend fin dans la même transaction, « Close » pour le cabinet (cabinets.md l. 46) ; la fenêtre le dit avant : « L’invitation de Cabinet Exemple ne peut pas devenir votre lien pour le moment : si vous prenez la Complète maintenant, elle prend fin, sans lien. » b) L'invitation reste « En attente », et le lien naît quand le cabinet redevient vérifié et actif.
- **QW14-6, demande d'un autre cabinet.** cabinets.md l. 54 fait accepter une demande de rattachement par « Passer à la Complète et accepter », et cabinets.md l. 41 ne laisse qu'un cabinet à la fois. Si la société a aussi une invitation « En attente » d'un autre cabinet : a) cette invitation prend fin dans la même transaction, « Close » pour son cabinet, et seule la demande acceptée devient le lien. b) Le geste est refusé tant que l'invitation est « En attente » : la société la refuse d'abord.
- **QW14-7, effacement d'une invitation refusée.** cabinets.md l. 52 efface l'invitation 48 heures après sa fin ; conservation-et-effacements.md l. 30 garde 7 jours une invitation refusée. a) 7 jours pour une invitation refusée, le temps du délai de cabinets.md l. 96 avant une nouvelle invitation ; 48 heures pour une invitation retirée, devenue caduque ou devenue le lien. b) 48 heures dans tous les cas.

**Trouvé en passant** (rien n'y est touché, sauf ce que reprend un lot, comme dit à la fin de chaque point) :
- L'aide « Sans double authentification, PILIQI demande votre mot de passe. » est sur 111 pages (parties 10, 24, 25 et d'autres), dont les fenêtres des gestes du propriétaire, qui a toujours la double authentification (connexion-et-securite.md l. 33 ; abonnements-formules.md l. 43) : pour lui, cette phrase ne sert jamais. Repris par W14b-3, sur sa seule fenêtre ; W14b-2 ne la recopie pas.
- `images-module-24/N24.10-changer-votre-formule-sous-la-complete.html` dit, pour les factures, « 500 ou plus, sur devis », alors que abonnements-formules.md l. 33 ouvre le devis au-delà de 490 factures en plus, et ne dit pas le prix d'une facture au-delà du nombre du mois. Le plan le relève déjà (L83, « Textes des écrans »). Repris par W14b-3, sur sa seule fenêtre.
- `images-module-24/N24.11-societe-invitee-par-son-cabinet.html` dit « SAS Boulangerie des Quais », les pages R13.3, N13.5 et R24.1 « SARL Boulangerie des Quais » : simple désaccord de données d'exemple entre pages.
- La bande de `images-module-24/R24.1-dossiers-invitations-envoyees-qui-paie.html` cite des lignes qui ont changé de place (cabinets.md à la ligne 120, abonnements-formules.md aux lignes 51 et 66) : la règle visée est aujourd'hui cabinets.md l. 97 et abonnements.md l. 32. W14b-4 ne recopie pas cette bande.
- La page d'une demande de rattachement reçue hors de la Complète, avec « Passer à la Complète et accepter », et son entrée de l'« À faire » (cabinets.md l. 54 ; tableau-de-bord.md l. 59) ne sont dessinées nulle part : elles se dessinent dans un lot à venir.
- Les cartes de l'« À faire » de la partie 24 portent la pastille « À faire » (76 fois), alors que tableau-de-bord.md l. 24 range les entrées en « Urgent », « En attente » et « Pour information ».
- `images-module-11/N11.15-a-faire-passage-au-reel-formule.html` montre une société dans l'Essentielle (sa bande le dit) avec « Cabinet comptable », « Charges » et « TVA » dans son menu, contre abonnements-formules.md l. 30 et activites-et-limites.md l. 42.
- Le plan de construction, L83, dit « de N24.1 à N24.13 » pour les tests en navigateur : il dit N24.14 après ces lots (`plan-a-ajouter.md`).

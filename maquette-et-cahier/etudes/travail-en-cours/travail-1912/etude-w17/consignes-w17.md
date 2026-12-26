# Consignes de dessin du lot W17 (W17a)

Tu dessines des pages HTML de la maquette de PILIQI, en français, selon la décision de l'éditeur du 20/12/2026 : dans la fenêtre du paiement d'une facture (page « Nouveau paiement »), le mode « Paiement en ligne » montre le lien de paiement de la facture et son QR code, que le client scanne sur place avec l'appareil photo de son téléphone pour arriver sur la page de paiement de Stripe, et les envoie par e-mail au client, qui clique sur le lien. Un seul dessinateur, un seul lot : W17a.

EC = `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/`. Tous les chemins de ces consignes partent de EC.

Interdits :
- aucun `git` qui écrit (ni add, ni commit, ni push, ni checkout, ni stash, ni restore) ; `git status`, `git diff`, `git log`, `git show` sont permis ;
- ne touche ni à `CLAUDE.md`, ni à `.claude/`, ni à rien sous `/home/user/piliqiediteur` (les règles s'y lisent seulement), ni à `donnees-fixes-des-images.md`, ni à `m01.js`, ni à une page hors de ton lot, ni à une page `depart-*` (tu n'en crées aucune) ; une page de départ se recopie, elle ne change jamais ;
- ne supprime aucun fichier ;
- les dossiers `etude-*`, `controles/` et `dessin-1d/` se lisent seulement, hors le script de captures nommé plus bas ;
- Python toujours avec `python3 -I` ; tu ne vas sur aucun site et tu n'envoies rien nulle part.

## État de départ

- La base du lot est le commit `4f7702cb` de la maquette (« Lot W16 »), `HEAD` au moment où tu commences. Le dossier de travail est propre, hors des dossiers non suivis que tu ne touches pas (`maquette-et-cahier/en-cours/essai-factures-recues/`, `maquette-et-cahier/etudes/travail-en-cours/`, `maquette-et-cahier/maquette/outils/__pycache__/`).
- L'appelant a lancé `python3 -I tout.py --date base-W17` dans `/tmp/claude-0/s/776445562285/scratchpad/controles/` et `python3 -I /tmp/claude-0/s/776445562285/scratchpad/etude-w17/verif/plan_depuis_consignes.py --base HEAD`, qui dit 0 problème et 0 texte non lu.
- Une page nouvelle part de sa page de départ telle qu'elle est dans la base, lue par `git -C /tmp/claude-0/s/776445562285/scratchpad/maquette show HEAD:maquette-et-cahier/en-cours/<page>`.

## Ce qui guide le dessin (décisions de l'éditeur du 13/12/2026, du 19/12/2026 et du 20/12/2026)

- Le zéro erreur vaut pour le code, pas pour la maquette : le code prend des images l'aspect des écrans (disposition, éléments, gestes) et des règles tout le reste (nouveau-piliqi.md l. 36). Quand une image et une règle diffèrent, la règle l'emporte.
- Un écran venu de la maquette unique se garde tel quel ; ce qui lui manque se dessine sur une page à part de `images-module-1d/`, dans son aspect (ecrans.md l. 17). Une page de `images-module-1d/` déjà dessinée se corrige à sa place (part) ; une page du site public dessinée par Claude aussi (claude).
- Un élément qu'aucune règle ne demande ne se dessine pas et ne s'invente jamais. Les données d'exemple ne s'accordent pas d'une page à l'autre ; sur un même écran, elles restent justes entre elles.
- Les règles à lire, en lecture seule, dans `/home/user/piliqiediteur/.claude/rules/` : `paiements-et-avoirs.md` l. 16, l. 34, l. 36, l. 38 et l. 39 ; `integrations-et-paiement-en-ligne.md` l. 16, l. 24, l. 32 à l. 36 et l. 49 ; `demandes-repetees.md` l. 31 ; `emails-audit-fichiers.md` l. 26 ; `ecrans.md` l. 17, l. 43, l. 64 et l. 65.

## Façons

- **claude** et **part** : la page se corrige à sa place, comme le disent ses changements ; quatre images recapturées.
- **ajout-a-part** : copie la page de départ sous le nom donné, dans `images-module-1d/`. Vide la liste de la bande. Écris d'abord la ligne `<li><b class="marque marque--ajout">Ajout</b> · …</li>` donnée, puis les autres lignes, dans l'ordre donné, la ligne « Repris » en dernier. Une fenêtre entière ne se cerne pas du cadre « Ajout ». Change le `<title>` de la page pour le titre donné. La page de départ ne change pas. Quatre images.

## Changements à l'écran

Chaque changement est une ligne de la liste « Écran ». La porte vérifie chacun, hors de `<aside class="annotation">` :
- `« a » → « b »` : le texte visible « a » part de l'écran, toutes ses occurrences, et « b » y est, tel quel (balises ôtées, espaces normalisés, apostrophe `’`).
- `Retiré : « a »` : le texte visible « a » part de l'écran (plusieurs textes se séparent par « ; »).
- `Ajout : « b »` : le texte visible « b » est à l'écran.
- ``HTML : `a` → `b` `` : le morceau de HTML `a` part de la page (hors bande) et `b` y est, octet pour octet.
- ``HTML ajout : `b` `` : le morceau de HTML `b` est dans la page, octet pour octet.
- `Consigne : …` : ce que tu fais sans que la porte le vérifie ; regarde la capture.
- La porte lit le texte balises ôtées, chaque balise devenant une espace : un texte vérifié (`→`, `Retiré`, `Ajout`) s'écrit d'un seul tenant, sans aucune balise au milieu (ni `<b>`, ni `<a>`, ni `<span>`).

Aucun `sed` ni remplacement sur tout le fichier : chaque remplacement vise un seul endroit de l'écran, hors de `<aside class="annotation">`, et chaque texte se recopie tel quel depuis ces consignes. Un texte d'écran entre guillemets « » s'écrit avec ses guillemets intérieurs tels quels.

## Bande

- L'écran change, la bande d'avant jamais (claude, part) : chaque `<li>` d'avant reste identique, octet pour octet, à sa place et dans son ordre. Les lignes nouvelles s'ajoutent à la fin, dans l'ordre donné, telles quelles.
- Une ligne de bande s'écrit `<li><b>Changé</b> · …</li>` (ou `<b>Retiré</b>`, `<b>Ajout</b>`, `<b>Données fixes</b>`, `<b>Repris</b>`), sauf la première ligne d'une page nouvelle, qui porte sa marque.
- **Marques** : si une page nouvelle n'a pas la règle `.marque{…}` ni la règle de sa marque, recopie-les, avant `</style>`, depuis `images-module-23/N23.3-page-publique-a-payer.html` :
  - `.marque{display:inline-block;padding:0 9px;border-radius:999px;box-shadow:inset 0 0 0 1.5px currentColor;white-space:nowrap}`
  - `.marque--ajout{color:var(--m1-inf-texte)}`
- **Fenêtre recopiée** : quand une consigne dit de recopier la fenêtre d'une autre page, recopie aussi, avant `</style>`, chaque règle CSS de cette fenêtre qui manque à ta page (`.modal-fige`, `.ov`, `.mod`, `.fi-mod`, `.w2`, `.mh`, `.mb`, `.mf`, `.ib`, `.p23-lien`, `.kv`, `.pastille…`, et leurs règles du thème sombre) ; la porte ne le vérifie pas : regarde la capture.

## Le QR code

- Le QR code de ces écrans est un vrai QR code de l'adresse d'exemple du lien, fait par l'appelant : le fichier `/tmp/claude-0/s/776445562285/scratchpad/etude-w17/qr-lien.svg` (un `<svg>` d'une ligne, fond blanc, modules noirs, `viewBox="0 0 49 49"`). Recopie-le tel quel, octet pour octet, dans la page, sans rien changer à son contenu ; seule sa taille se règle par la CSS de la page.
- Il se pose dans `<figure class="p17-qr">…</figure>`, avec sa légende en `<figcaption>`. Règles à ajouter avant `</style>`, telles quelles : `.p17-qr{margin:0;display:flex;flex-direction:column;align-items:center;gap:8px}` `.p17-qr svg{width:184px;height:184px;display:block;background:#fff;padding:8px;border-radius:12px;box-shadow:0 0 0 1px rgba(0,0,0,.12)}` `.p17-qr figcaption{font-size:13px;text-align:center;max-width:240px}` `.p17-lien{display:grid;grid-template-columns:auto minmax(0,1fr);gap:20px;align-items:start}` `@media (max-width:600px){.p17-lien{grid-template-columns:minmax(0,1fr)}}`. En sombre, le QR code garde son fond blanc : un QR code se lit foncé sur clair.

## Ordre de travail dans ton lot

1. Lis la section du lot en entier, puis chaque règle citée, en lecture seule.
2. Pages part et claude (W17a-6, W17a-7) : leurs changements à l'écran, puis leurs lignes de bande.
3. Pages nouvelles (W17a-1 à W17a-5 et W17a-8), dans l'ordre : chacune depuis sa page de départ telle qu'elle est dans la base.
4. Captures de chaque page du lot ; corrige chaque alerte « contraste », puis recapture.
5. LISEZMOI.
6. Porte, puis corrige jusqu'à 0 problème.

## Captures et LISEZMOI

Pour les détails (contraste, page trop haute, recapture), suis la section « Captures et LISEZMOI » de `/tmp/claude-0/s/776445562285/scratchpad/etude-w/consignes-dessin-w.md`, en lisant `W17a` à la place de `W1`.

- Quatre images par page changée ou nouvelle (clair et sombre, 1 280 et 390 px), depuis EC, 12 noms au plus par appel, un appel par dossier :
  `cd /tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W17a <dossier> <noms sans .html…>`
- Deux appels : `images-module-1d` (sept pages) et `site-public` (une page).
- Le rapport `/tmp/claude-0/s/776445562285/scratchpad/dessin-1d/ECH-W17a/rapport-cumule.json` ne doit garder aucune alerte « contraste » pour une page du lot.
- LISEZMOI : `images-module-1d/LISEZMOI-ECH-W17a.md`, un court texte, puis un tableau dont l'en-tête est exactement `| Dossier | Page | Compte | Façon | Ce qui change | Règles |`, une ligne par page du lot. « Dossier » est le dossier sous EC ; « Page » est le nom sans `.html`.

## Porte

Quand tout est fait, lance la porte, en une seule commande. Le verrou fait attendre ton tour quand une autre porte tourne ; compte jusqu'à 30 minutes.

`flock /tmp/claude-0/s/776445562285/scratchpad/etude-v/verif/porte.lock python3 -I /tmp/claude-0/s/776445562285/scratchpad/etude-w17/verif/porte-lot-w17.py W17a`

- Elle doit dire 0 problème. Chaque problème se corrige dans ton lot, puis tu relances la porte.
- Un problème que la porte dit « venu du texte même de la consigne » ne se corrige pas en changeant un texte donné : dis-le dans le compte rendu, l'appelant le tranche.
- Ces avertissements ne bloquent rien (décision du 19/12/2026) : un compte de contrôle plus haut qu'avant ; une erreur d'un contrôle qui ne vérifie que l'accord des données d'exemple d'une page à l'autre. Dis-les dans le compte rendu.
- La sortie est aussi écrite dans `etude-w17/verif/o-porte-W17a.txt`.

## Ton compte rendu

Court, en français : le résultat de la porte (problèmes et avertissements) ; les pages du lot ; ce que tu n'as pas pu faire, et pourquoi.

## Lot W17a · Paiement en ligne choisi dans la fenêtre du paiement : lien, QR code et e-mail

Six pages à part nouvelles, toutes dans `images-module-1d/`, et deux corrections : la fenêtre « Lien de paiement » de la fiche d'une facture (page à part déjà dessinée) et la page d'aide SP16 du site public. Chaque texte se recopie tel quel.

Données fixes communes (de `images-module-1d/images-module-23-E23.1-fiche-facture-fenetre-lien-cree.html`) : SAS Mobile Express, établissement Montreuil · Croix-de-Chavaux (MTR) ; H. Perrin, responsable de l'établissement, qui peut encaisser ; formule Complète ; compte Stripe connecté le 15/11/2027 ; facture FAC-MTR-2027-000394 de SAS Nettoyage Pro Est, 295,10 € TTC, payée 118,04 € par virement le 27/11/2027, restant dû 177,06 €, échéance 03/01/2028 ; son lien ouvert, créé le 19/11/2027 avec l'envoi de la facture, valable jusqu'au 19/11/2028 ; adresse e-mail du client `compta@sasnettoyagepr.example`. Ce jour : le 03/12/2027 ; H. Perrin ouvre « Nouveau paiement » à 14:08, le client est au comptoir.

### W17a-1 · « Nouveau paiement », mode « Paiement en ligne » choisi

- Page nouvelle : `images-module-1d/images-module-06-E6.11-paiement-en-ligne-choisi.html`
- Façon : ajout-a-part
- Départ : `images-module-1d/images-module-06-E6.11-paiement-titres-restaurant-et-bulle.html`
- Titre : « Nouveau paiement · mode « Paiement en ligne » choisi »
- Compte : H. Perrin, responsable de l’établissement Montreuil · Croix-de-Chavaux, comme la page de départ ; formule Complète, compte Stripe connecté
- Écran :
  - Consigne : la page de départ reste telle quelle, hors ce qui suit : en-tête, menu, fil « Paiements › Créer », titre « Nouveau paiement », bouton « Encaisser un acompte », champ « Client » (SAS Nettoyage Pro Est), cadres « Ajout » d'avant.
  - HTML : `<option selected="">Chèque</option>` → `<option>Chèque</option>`
  - HTML : `<option>Chèques-vacances</option></select>` → `<option>Chèques-vacances</option><option selected="">Paiement en ligne</option></select>`
  - Retiré : « Montant reçu » ; « Reçu le » ; « Chèque : le jour où il vous est remis, ou celui où il arrive par la poste. » ; « Notes » ; « Imputé » ; « Répartissez ce paiement sur une ou plusieurs factures du client : le montant reçu est égal au total imputé. »
  - Consigne : les champs « Montant reçu », « Référence », « Reçu le » (avec sa bulle et son « En savoir plus ») et « Notes » se retirent de la section « Paiement », qui ne garde que « Client » et « Mode de paiement ».
  - Ajout : « Le client paie par carte, sur la page de Stripe, en scannant le QR code du lien avec son téléphone ou depuis l’e-mail qui le lui envoie. Rien ne s’enregistre ici : PILIQI enregistre le paiement dès que Stripe le confirme. »
  - Ajout : « Une part payée dans un autre mode s’enregistre avant ou après : le lien propose ce qui reste dû. »
  - Consigne : ces deux phrases forment l'aide du champ « Mode de paiement », un `<span class="hp">` sous le `select`, dans le cadre « Ajout » du champ, la seconde après la première.
  - « Imputation » → « Facture à payer en ligne »
  - Ajout : « Choisissez la facture : le lien paie tout son restant dû, sans montant à saisir. »
  - Consigne : le tableau garde les colonnes « Facture », « Échéance » et « Reste dû », sans la colonne « Imputé » ; chaque rangée commence par un bouton radio, dans une première colonne sans titre ; la seule rangée, FAC-MTR-2027-000394, 03/01/2028, 177,06 €, a son bouton coché.
  - HTML ajout : `<input aria-label="Choisir FAC-MTR-2027-000394" checked="" name="facture-en-ligne" type="radio"/>`
  - HTML : `<button class="fi-btn" type="submit">Créer</button>` → `<button class="fi-btn" type="submit">Montrer le lien et le QR code</button>`
  - Consigne : la section « Facture à payer en ligne » et le bouton « Montrer le lien et le QR code » se cernent chacun du cadre « Ajout » de la page (`<div class="ajout ajout--sans-marge" data-etiquette="Ajout">`) ; « Annuler » reste.
- Bande, dans cet ordre, après avoir vidé la liste de la page de départ :
  1. `<li><b class="marque marque--ajout">Ajout</b> · E6.11 · « Nouveau paiement » avec le mode « Paiement en ligne », choisi par H. Perrin pour SAS Nettoyage Pro Est : rien ne s’y saisit ni ne s’y enregistre ; « Montrer le lien et le QR code » ouvre la fenêtre du lien de la facture choisie, la même que « Lien de paiement » de sa fiche (paiements-et-avoirs.md l. 16 ; integrations-et-paiement-en-ligne.md l. 34).</li>`
  2. `<li><b>Ajout</b> · le lien paie tout le restant dû de la facture choisie, sans montant saisi ; « Paiement en ligne » se choisit seul, une part d’un autre mode s’enregistrant avant ou après (integrations-et-paiement-en-ligne.md l. 34, QW17-3 ; integrations-et-paiement-en-ligne.md l. 49).</li>`
  3. `<li><b>Ajout</b> · le mode s’offre dans la Complète, compte Stripe connecté, à qui peut créer le lien ; il ne se choisit pas à la caisse, où la carte se paie au terminal de l’établissement (integrations-et-paiement-en-ligne.md l. 34, QW17-6 ; paiements-et-avoirs.md l. 16, QW17-1).</li>`
  4. `<li><b>Données fixes</b> · FAC-MTR-2027-000394 (295,10 € TTC, payée 118,04 € par virement le 27/11/2027, restant dû 177,06 €) et son lien ouvert le 19/11/2027, comme images-module-23-E23.1-fiche-facture-fenetre-lien-cree ; compte Stripe connecté le 15/11/2027.</li>`
  5. `<li><b>Repris</b> · l’en-tête, le menu, la page « Nouveau paiement » et ses cadres « Ajout » de images-module-06-E6.11-paiement-titres-restaurant-et-bulle, avec les corrections que dit sa bande.</li>`

### W17a-2 · Fenêtre du lien : le lien et son QR code

- Page nouvelle : `images-module-1d/images-module-06-E6.11-paiement-en-ligne-lien-et-qr-code.html`
- Façon : ajout-a-part
- Départ : `images-module-1d/images-module-06-E6.11-paiement-titres-restaurant-et-bulle.html`
- Titre : « Nouveau paiement · lien de paiement et son QR code »
- Compte : H. Perrin, responsable de l’établissement Montreuil · Croix-de-Chavaux, comme la page de départ ; formule Complète, compte Stripe connecté
- Écran :
  - Consigne : d'abord, fais sur cette page tous les changements à l'écran de W17a-1, tels quels (la page « Nouveau paiement » est dessous, la même) ; puis, après son `</main></div>`, ajoute une fenêtre recopiée de celle de `images-module-1d/images-module-23-E23.1-fiche-facture-fenetre-lien-cree.html` (lue dans la base) : `<div class="modal-fige"><div class="ov"><div … role="dialog">`, sa tête (« Lien de paiement », « Fermer »), son corps et son pied, avec ses règles CSS qui manquent.
  - HTML : `<option selected="">Chèque</option>` → `<option>Chèque</option>`
  - HTML : `<option>Chèques-vacances</option></select>` → `<option>Chèques-vacances</option><option selected="">Paiement en ligne</option></select>`
  - HTML : `<button class="fi-btn" type="submit">Créer</button>` → `<button class="fi-btn" type="submit">Montrer le lien et le QR code</button>`
  - HTML ajout : `<div aria-label="Lien de paiement" aria-modal="true" class="mod fi-mod w2" role="dialog">`
  - Ajout : « Facture FAC-MTR-2027-000394 · SAS Nettoyage Pro Est »
  - Ajout : « Le client paie 177,06 €, le restant dû de la facture au moment où il ouvre la page, sur la page de Stripe. Aucuns frais ne s’ajoutent. »
  - Consigne : cette phrase s'écrit en texte simple, sans les `<b>` de la page recopiée.
  - Consigne : sous ces deux phrases, un bloc `<div class="p17-lien">` de deux colonnes (une seule à 390 px) : à gauche, la figure du QR code (section « Le QR code ») ; à droite, dans cet ordre, l'adresse du lien dans un `<code>` comme sur la page recopiée, les boutons « Copier le lien » et « Envoyer par e-mail » côte à côte (`fi-btn gray`, chacun avec son icône), la pastille de l'état, puis la phrase qui suit la pastille.
  - HTML ajout : `<svg role="img" aria-label="QR code du lien de paiement"`
  - Ajout : « Le client scanne ce QR code avec l’appareil photo de son téléphone : il arrive sur la page de paiement. »
  - Ajout : « https://piliqi.example/payer/b6d1e9a2-5c47-4f30-8a1e-27d9c04f6b83.k7Qx…Vt3M »
  - Ajout : « Copier le lien »
  - Ajout : « Envoyer par e-mail »
  - Consigne : la pastille de l'état est `<span class="pastille pastille--attention"><span class="pastille__point"></span>En attente du paiement</span>`, comme la pastille « En attente de confirmation » de `images-module-1d/images-module-23-E23.1-fiche-facture-paiement-en-attente.html`, avec ses règles CSS qui manquent.
  - Ajout : « En attente du paiement »
  - Ajout : « Cette fenêtre suit le paiement : elle dit « Payé » dès que Stripe le confirme. »
  - Ajout : « Lien ouvert depuis le 19/11/2027 : il vaut un an, jusqu’au 19/11/2028. »
  - Consigne : le pied porte le seul bouton « Fermer » (`fi-btn`).
- Bande, dans cet ordre, après avoir vidé la liste de la page de départ :
  1. `<li><b class="marque marque--ajout">Ajout</b> · E6.11 · fenêtre du lien, ouverte par « Montrer le lien et le QR code » : le restant dû, le lien et son QR code, que le client scanne sur place avec l’appareil photo de son téléphone pour arriver sur la page de Stripe, « Copier le lien » et « Envoyer par e-mail » (paiements-et-avoirs.md l. 16 et l. 34 ; integrations-et-paiement-en-ligne.md l. 34).</li>`
  2. `<li><b>Ajout</b> · PILIQI fait le QR code, sans aucun service extérieur ; la facture a déjà un lien ouvert : la fenêtre le montre de nouveau, sans en créer un autre, PILIQI gardant son secret chiffré ; sans lien ouvert, le geste en crée un, avec le jeton de « créer un lien » (integrations-et-paiement-en-ligne.md l. 34 et l. 35, QW17-2 ; demandes-repetees.md l. 31, QW17-4).</li>`
  3. `<li><b>Ajout</b> · « En attente du paiement » : ouverte, la fenêtre relit l’état du lien toutes les cinq secondes, au plus quinze minutes, et dit « Payé le JJ/MM à HH:MM » dès que Stripe confirme le paiement (integrations-et-paiement-en-ligne.md l. 34, QW17-5).</li>`
  4. `<li><b>Données fixes</b> · le QR code de l’image est un vrai QR code de l’adresse d’exemple, dont le secret entier est inventé ; le lien ouvert le 19/11/2027 vaut un an, jusqu’au 19/11/2028 (integrations-et-paiement-en-ligne.md l. 36).</li>`
  5. `<li><b>Repris</b> · la page « Nouveau paiement » de images-module-06-E6.11-paiement-en-ligne-choisi, dessous ; la forme de la fenêtre et du lien, de images-module-23-E23.1-fiche-facture-fenetre-lien-cree.</li>`

### W17a-3 · Fenêtre du lien : payé

- Page nouvelle : `images-module-1d/images-module-06-E6.11-paiement-en-ligne-paye.html`
- Façon : ajout-a-part
- Départ : `images-module-1d/images-module-06-E6.11-paiement-titres-restaurant-et-bulle.html`
- Titre : « Nouveau paiement · paiement en ligne confirmé par Stripe »
- Compte : H. Perrin, responsable de l’établissement Montreuil · Croix-de-Chavaux, comme la page de départ ; formule Complète, compte Stripe connecté
- Écran :
  - Consigne : comme W17a-2 (la page « Nouveau paiement » de W17a-1 dessous, la même fenêtre recopiée), mais le corps de la fenêtre n'a ni QR code, ni adresse du lien, ni « Copier le lien », ni « Envoyer par e-mail », ni la phrase « Cette fenêtre suit le paiement… » : il porte, dans cet ordre, la ligne de la facture, la pastille de l'état, puis les deux phrases données.
  - HTML : `<option selected="">Chèque</option>` → `<option>Chèque</option>`
  - HTML : `<option>Chèques-vacances</option></select>` → `<option>Chèques-vacances</option><option selected="">Paiement en ligne</option></select>`
  - HTML : `<button class="fi-btn" type="submit">Créer</button>` → `<button class="fi-btn" type="submit">Montrer le lien et le QR code</button>`
  - HTML ajout : `<div aria-label="Lien de paiement" aria-modal="true" class="mod fi-mod w2" role="dialog">`
  - Ajout : « Facture FAC-MTR-2027-000394 · SAS Nettoyage Pro Est »
  - HTML ajout : `<span class="pastille pastille--ok"><span class="pastille__point"></span>Payé le 03/12 à 14:12</span>`
  - Ajout : « Stripe a confirmé le paiement de 177,06 € : PILIQI l’a enregistré au nom de l’établissement, sans vendeur, en mode « Paiement en ligne ». La facture FAC-MTR-2027-000394 est payée. »
  - Ajout : « Le lien est fermé : la facture est soldée. »
  - Consigne : le pied porte « Voir la facture » (`fi-btn gray`) puis « Fermer » (`fi-btn`).
  - Ajout : « Voir la facture »
- Bande, dans cet ordre, après avoir vidé la liste de la page de départ :
  1. `<li><b class="marque marque--ajout">Ajout</b> · E6.11 · la même fenêtre quand Stripe confirme le paiement : « Payé le 03/12 à 14:12 » ; rien ne s’est saisi sur la page « Nouveau paiement » : PILIQI seul a enregistré le paiement (integrations-et-paiement-en-ligne.md l. 34, QW17-5 ; paiements-et-avoirs.md l. 36).</li>`
  2. `<li><b>Ajout</b> · le paiement s’enregistre pour la somme entière payée par le client, au nom de l’établissement, sans vendeur, reçu le jour où Stripe le confirme, et la clôture du jour le compte dans ce mode ; le lien se ferme « Payé » dès que la facture est soldée (paiements-et-avoirs.md l. 36, l. 38 et l. 39 ; integrations-et-paiement-en-ligne.md l. 36).</li>`
  3. `<li><b>Données fixes</b> · fenêtre ouverte à 14:08, paiement confirmé à 14:12, le 03/12/2027.</li>`
  4. `<li><b>Repris</b> · la page « Nouveau paiement » de images-module-06-E6.11-paiement-en-ligne-choisi, dessous ; la forme de la fenêtre, de images-module-23-E23.1-fiche-facture-fenetre-lien-cree.</li>`

### W17a-4 · Fenêtre du lien : envoyer le lien par e-mail

- Page nouvelle : `images-module-1d/images-module-06-E6.11-paiement-en-ligne-envoyer-par-e-mail.html`
- Façon : ajout-a-part
- Départ : `images-module-1d/images-module-06-E6.11-paiement-titres-restaurant-et-bulle.html`
- Titre : « Nouveau paiement · envoyer le lien de paiement par e-mail »
- Compte : H. Perrin, responsable de l’établissement Montreuil · Croix-de-Chavaux, comme la page de départ ; formule Complète, compte Stripe connecté
- Écran :
  - Consigne : comme W17a-2 (la page « Nouveau paiement » de W17a-1 dessous, la fenêtre recopiée), mais la fenêtre est celle qu'ouvre « Envoyer par e-mail » : tête « Envoyer le lien par e-mail » avec « Fermer » ; corps : la ligne de la facture, le champ « Adresse e-mail » (champ de la page, `fi-fld`, avec son aide), puis trois lectures en `<ul class="kv">` comme la fenêtre de `images-module-1d/images-module-23-E23.1-message-envoye-recu-de-paiement.html` (« Objet », « Pièces jointes », « Message »), puis la phrase finale ; pied : « Envoyer » (`fi-btn`) puis « Retour » (`fi-btn gray`).
  - HTML : `<option selected="">Chèque</option>` → `<option>Chèque</option>`
  - HTML : `<option>Chèques-vacances</option></select>` → `<option>Chèques-vacances</option><option selected="">Paiement en ligne</option></select>`
  - HTML : `<button class="fi-btn" type="submit">Créer</button>` → `<button class="fi-btn" type="submit">Montrer le lien et le QR code</button>`
  - HTML ajout : `<div aria-label="Envoyer le lien par e-mail" aria-modal="true" class="mod fi-mod w2" role="dialog">`
  - Ajout : « Envoyer le lien par e-mail »
  - Ajout : « Facture FAC-MTR-2027-000394 · SAS Nettoyage Pro Est »
  - Ajout : « Adresse e-mail »
  - HTML ajout : `<input autocomplete="off" name="email" type="email" value="compta@sasnettoyagepr.example"/>`
  - Ajout : « L’adresse du client de la facture : vous pouvez la changer. »
  - Ajout : « Payer la facture FAC-MTR-2027-000394 en ligne »
  - Ajout : « FAC-MTR-2027-000394.pdf et le QR code du lien, en image »
  - Ajout : « Le lien de paiement, ses 177,06 € et son QR code : le client clique sur le lien, ou scanne le QR code avec son téléphone. »
  - Ajout : « L’e-mail compte comme un envoi de la facture : il se garde avec ses pièces jointes, sur la fiche de la facture. »
  - Ajout : « Envoyer »
  - Ajout : « Retour »
- Bande, dans cet ordre, après avoir vidé la liste de la page de départ :
  1. `<li><b class="marque marque--ajout">Ajout</b> · E6.11 · « Envoyer par e-mail » de la fenêtre du lien : l’adresse du client de la facture, modifiable, l’objet « Payer la facture FAC-MTR-2027-000394 en ligne », et en pièces jointes le PDF de la facture et le QR code du lien en image (integrations-et-paiement-en-ligne.md l. 34, QW17-4).</li>`
  2. `<li><b>Ajout</b> · l’envoi porte son jeton et compte comme l’envoi d’un document : il se garde avec son destinataire, son objet, son message, ses pièces jointes et leur empreinte (demandes-repetees.md l. 31, QW17-4 ; emails-audit-fichiers.md l. 26).</li>`
  3. `<li><b>Repris</b> · la page « Nouveau paiement » de images-module-06-E6.11-paiement-en-ligne-choisi, dessous ; la forme de la fenêtre, de images-module-23-E23.1-fiche-facture-fenetre-lien-cree ; ses lectures, de images-module-23-E23.1-message-envoye-recu-de-paiement.</li>`

### W17a-5 · Fiche de la facture : le message « Payer la facture en ligne » envoyé

- Page nouvelle : `images-module-1d/images-module-23-E23.1-message-envoye-payer-en-ligne.html`
- Façon : ajout-a-part
- Départ : `images-module-1d/images-module-23-E23.1-message-envoye-recu-de-paiement.html`
- Titre : « Fiche d’une facture : message envoyé, payer la facture en ligne »
- Compte : H. Perrin, responsable de l’établissement Montreuil · Croix-de-Chavaux, comme la page de départ
- Écran :
  - Consigne : la fiche de la facture de la page de départ reste dessous, telle quelle, hors la section « Envois », qui reçoit en premier une rangée nouvelle ; la fenêtre « Message envoyé » reste, avec les changements qui suivent.
  - HTML : `<tbody><tr><td class="">27/11/2027 à 14:05</td><td class="">Reçu de paiement</td>` → `<tbody><tr><td class="">03/12/2027 à 14:09</td><td class="">Lien de paiement en ligne</td><td class="">compta@sasnettoyagepr.example</td><td class=""><span class="pastille pastille--ok pastille--petite">Remis au serveur du destinataire</span></td><td class=""><a class="lien-action" href="#">Voir le message envoyé</a></td></tr><tr><td class="">27/11/2027 à 14:05</td><td class="">Reçu de paiement</td>`
  - HTML : `<li><span>Envoyé le</span><span>27/11/2027 à 14:05</span></li>` → `<li><span>Envoyé le</span><span>03/12/2027 à 14:09</span></li>`
  - HTML : `<li><span>Objet</span><span>Reçu de paiement RP-MTR-2027-000001</span></li>` → `<li><span>Objet</span><span>Payer la facture FAC-MTR-2027-000394 en ligne</span></li>`
  - HTML : `<p>Bonjour, vous trouverez ci-joint le reçu de votre paiement de 118,04 € du 27/11/2027 sur la facture FAC-MTR-2027-000394. Mobile Express · Montreuil · Croix-de-Chavaux</p>` → `<p>Bonjour, vous pouvez payer en ligne la facture FAC-MTR-2027-000394 : restant dû 177,06 €, par carte bancaire, sur la page sécurisée de Stripe. Aucuns frais ne s’ajoutent. Cliquez sur le lien https://piliqi.example/payer/b6d1e9a2-…, ou scannez le QR code joint avec l’appareil photo de votre téléphone. La facture est jointe en PDF. Mobile Express · Montreuil · Croix-de-Chavaux</p>`
  - HTML : `<p class="fi-desc">Pièce jointe</p><p>RP-MTR-2027-000001.pdf</p><p class="fi-desc">Empreinte SHA-256 de la pièce jointe</p><p><code class="pg-code">dcca081487995f22bb5e3ce059c5805d1bbe2ce3b41c150ea4234c297406ec27</code></p>` → `<p class="fi-desc">Pièces jointes</p><p>FAC-MTR-2027-000394.pdf · QR-FAC-MTR-2027-000394.png</p><p class="fi-desc">Empreintes SHA-256 des pièces jointes</p><p><code class="pg-code">89769f5e45fb88b799e28e4574f749d4f719ef1997685febdcc6ba7b9bfb3b72</code></p><p><code class="pg-code">7ade911512feb2e4d66d2e02b9214bd10123e10de02695a02a3a460e33420813</code></p>`
  - HTML : `<code class="pg-code">20271127140512.8f3a6c2e@envoi.piliqi.example</code>` → `<code class="pg-code">20271203140912.4b7e1d09@envoi.piliqi.example</code>`
- Bande, dans cet ordre, après avoir vidé la liste de la page de départ :
  1. `<li><b class="marque marque--ajout">Ajout</b> · E23.1 · l’e-mail « Payer la facture FAC-MTR-2027-000394 en ligne », envoyé depuis la fenêtre du lien de la page « Nouveau paiement », se garde sur la fiche de la facture comme tout envoi d’un document : rangée « Lien de paiement en ligne » des « Envois » et « Voir le message envoyé » (integrations-et-paiement-en-ligne.md l. 34, QW17-4 ; emails-audit-fichiers.md l. 26).</li>`
  2. `<li><b>Ajout</b> · le message porte le lien et le restant dû ; ses pièces jointes sont le PDF de la facture et le QR code du lien en image, chacune avec son empreinte SHA-256 ; l’adresse du lien s’y montre abrégée : PILIQI ne garde jamais le secret du lien en clair (integrations-et-paiement-en-ligne.md l. 34 et l. 35, QW17-2 et QW17-4).</li>`
  3. `<li><b>Données fixes</b> · e-mail envoyé par H. Perrin le 03/12/2027 à 14:09, une minute après l’ouverture de la fenêtre du lien ; empreintes et identifiant du message inventés.</li>`
  4. `<li><b>Repris</b> · la fiche de la facture et la fenêtre « Message envoyé » de images-module-23-E23.1-message-envoye-recu-de-paiement.</li>`

### W17a-6 · La fenêtre « Lien de paiement » de la fiche montre de nouveau le lien, avec son QR code

- Pages :
  - `images-module-1d/images-module-23-E23.1-fiche-facture-fenetre-lien-cree.html` (part)
- Écran :
  - Retiré : « Copiez-le maintenant : PILIQI n’en garde que l’uuid public et l’empreinte du secret, et ne pourra plus le montrer. »
  - « Le lien vaut un an, jusqu’au 03/12/2028. » → « Lien ouvert depuis le 19/11/2027 : il vaut un an, jusqu’au 19/11/2028. »
  - Consigne : dans le corps de la fenêtre, sous ses deux premières phrases, le bloc `<div class="p17-lien">` de W17a-2 remplace le bloc `<div class="p23-lien">` : à gauche, la figure du QR code (section « Le QR code ») ; à droite, l'adresse du lien dans son `<code>`, « Copier le lien » (le bouton d'avant, déplacé) et « Envoyer par e-mail » (`fi-btn gray`, avec son icône), côte à côte, la pastille « En attente du paiement » et sa phrase ; puis la phrase de la durée du lien. La fiche de la facture, dessous, ne change pas.
  - HTML ajout : `<svg role="img" aria-label="QR code du lien de paiement"`
  - Ajout : « Le client scanne ce QR code avec l’appareil photo de son téléphone : il arrive sur la page de paiement. »
  - Ajout : « Envoyer par e-mail »
  - HTML ajout : `<span class="pastille pastille--attention"><span class="pastille__point"></span>En attente du paiement</span>`
  - Ajout : « Cette fenêtre suit le paiement : elle dit « Payé » dès que Stripe le confirme. »
- Bande, à la fin de la bande de la page, dans cet ordre :
  1. `<li><b>Changé</b> · la fenêtre « Lien de paiement » montre de nouveau le lien ouvert, avec son QR code, que le client scanne sur place avec son téléphone, « Copier le lien » et « Envoyer par e-mail » : PILIQI garde le secret du lien chiffré par la clé de la configuration ; « Copiez-le maintenant… ne pourra plus le montrer » se retire, et les lignes d’avant qui disent que le lien ne se montre qu’à sa création ne valent plus (integrations-et-paiement-en-ligne.md l. 34 et l. 35, QW17-2).</li>`
  2. `<li><b>Changé</b> · « Le lien vaut un an, jusqu’au 03/12/2028. » → « Lien ouvert depuis le 19/11/2027 : il vaut un an, jusqu’au 19/11/2028. » : la fenêtre montre le lien ouvert de la fiche, créé le 19/11/2027 (integrations-et-paiement-en-ligne.md l. 36).</li>`
  3. `<li><b>Ajout</b> · « En attente du paiement » : ouverte, la fenêtre suit le paiement, comme celle de la page « Nouveau paiement », et dit « Payé le JJ/MM à HH:MM » dès que Stripe le confirme (integrations-et-paiement-en-ligne.md l. 34, QW17-5).</li>`

### W17a-7 · Aide « Enregistrer un paiement reçu » : le paiement en ligne se choisit sur une facture

- Pages :
  - `site-public/SP16-aide-enregistrer-un-paiement-recu.html` (claude)
- Écran :
  - « Le prélèvement n’est pas proposé à la caisse, et le paiement en ligne ne se saisit jamais : seul PILIQI l’enregistre. » → « Le prélèvement n’est pas proposé à la caisse. Sur une facture, le mode « Paiement en ligne » montre le lien de paiement et son QR code, que le client scanne avec l’appareil photo de son téléphone, ou les lui envoie par e-mail : rien ne s’y saisit, PILIQI enregistre le paiement dès que Stripe le confirme. Il demande la formule Complète et un compte Stripe connecté, et ne se choisit pas à la caisse. »
  - Consigne : seul ce morceau du texte de l'étape « Choisissez le mode » change ; sa première phrase, « Espèces, carte bancaire, chèque, virement, prélèvement, titre-restaurant ou chèque-vacances : une vente se règle en un ou plusieurs modes, chaque part étant un paiement. », reste devant, telle quelle.
- Bande, à la fin de la bande de la page :
  1. `<li><b>Changé</b> · l’étape « Choisissez le mode » ne dit plus que le paiement en ligne ne se saisit jamais : sur une facture, le mode « Paiement en ligne » montre le lien et son QR code, à scanner sur place, ou les envoie par e-mail, et PILIQI enregistre le paiement quand Stripe le confirme ; il demande la Complète et un compte Stripe connecté, et ne se choisit pas à la caisse (paiements-et-avoirs.md l. 16 et l. 34 ; integrations-et-paiement-en-ligne.md l. 34).</li>`

### W17a-8 · « Nouveau paiement » sans compte Stripe connecté : le mode grisé

- Page nouvelle : `images-module-1d/images-module-06-E6.11-paiement-en-ligne-sans-compte-stripe.html`
- Façon : ajout-a-part
- Départ : `images-module-1d/images-module-06-E6.11-paiement-titres-restaurant-et-bulle.html`
- Titre : « Nouveau paiement · paiement en ligne grisé, sans compte Stripe connecté »
- Compte : H. Perrin, responsable de l’établissement Montreuil · Croix-de-Chavaux, comme la page de départ ; formule Complète, aucun compte Stripe connecté
- Écran :
  - Consigne : la page de départ reste telle quelle (mode « Chèque » choisi, montant, date, bulle, imputation), hors le champ « Mode de paiement », que tu montres avec sa liste ouverte.
  - HTML : `<option>Chèques-vacances</option></select>` → `<option>Chèques-vacances</option><option disabled="">Paiement en ligne</option></select>`
  - Consigne : sous le `select`, dans le cadre « Ajout » du champ, dessine la liste ouverte, en surimpression sur les champs qui suivent : `<ul class="p17-liste" role="listbox">`, les huit modes dans l'ordre du `select`, « Chèque » choisi (`aria-selected="true"`, coche à droite), « Paiement en ligne » grisé ; sous la liste, l'aide du champ en `<span class="hp">`. Règles à ajouter : `.p17-liste{position:absolute;z-index:5;left:0;right:0;margin:4px 0 0;padding:4px;list-style:none;border-radius:10px;background:var(--fi-surface,#fff);box-shadow:0 8px 24px rgba(0,0,0,.16),0 0 0 1px rgba(0,0,0,.08)}` `.p17-liste li{padding:8px 10px;border-radius:6px}` `.p17-liste li[aria-selected="true"]{font-weight:600}` `.p17-liste li[aria-disabled="true"]{opacity:.5;cursor:not-allowed}`, le cadre du champ en `position:relative` ; en sombre, le fond de la liste suit le fond des champs du thème sombre de la page.
  - HTML ajout : `<li aria-disabled="true" role="option">Paiement en ligne</li>`
  - Ajout : « Le paiement en ligne demande un compte Stripe connecté : le propriétaire le connecte dans « Intégrations ». »
- Bande, dans cet ordre, après avoir vidé la liste de la page de départ :
  1. `<li><b class="marque marque--ajout">Ajout</b> · E6.11 · dans la Complète, sans compte Stripe connecté, le mode « Paiement en ligne » se montre grisé, avec la phrase qui dit pourquoi ; hors de la Complète, il ne se montre pas (integrations-et-paiement-en-ligne.md l. 34, QW17-6).</li>`
  2. `<li><b>Données fixes</b> · la société a la Complète et n’a pas encore connecté son compte Stripe ; seul le propriétaire le connecte (integrations-et-paiement-en-ligne.md l. 24).</li>`
  3. `<li><b>Repris</b> · l’en-tête, le menu, la page « Nouveau paiement » et ses cadres « Ajout » de images-module-06-E6.11-paiement-titres-restaurant-et-bulle, avec les corrections que dit sa bande.</li>`

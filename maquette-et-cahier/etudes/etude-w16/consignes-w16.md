# Consignes de dessin des lots W16 (W16a à W16h)

Tu corriges des pages HTML de la maquette de PILIQI, en français, selon l'étude W16 (`/tmp/claude-0/s/776445562285/scratchpad/etude-w16/classement.json`). Chaque dessinateur a un lot W16. Ne touche à aucune page d'un autre lot : deux lots n'ont aucune page ni aucune galerie en commun.

EC = `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/`. Tous les chemins de ces consignes partent de EC.

Interdits :
- aucun `git` qui écrit (ni add, ni commit, ni push, ni checkout, ni stash, ni restore) ; `git status`, `git diff`, `git log`, `git show` sont permis ;
- ne touche ni à `CLAUDE.md`, ni à `.claude/`, ni à rien sous `/home/user/piliqiediteur` (les règles s'y lisent seulement), ni à `donnees-fixes-des-images.md`, ni à `m01.js`, ni à une page hors de ton lot, ni à une page `depart-*` (tu n'en crées aucune) ; une page de départ se recopie, elle ne change jamais ;
- ne supprime aucun fichier ;
- les dossiers `etude-*`, `controles/` et `dessin-1d/` se lisent seulement, hors le script de captures et le script des copies nommés plus bas ;
- Python toujours avec `python3 -I` ; tu ne vas sur aucun site et tu n'envoies rien nulle part.

## État de départ

- L'appelant a fait le commit de W15 : `72467841` (« Lot W15 : 30 écrans qui manquaient pour le code »). La base de W16 est `HEAD` au moment où tu commences : ce commit, ou celui que l'appelant ferait encore avant W16. Le dossier de travail est propre, hors trois dossiers non suivis : `maquette-et-cahier/en-cours/essai-factures-recues/`, que la porte ignore, et, hors de EC, `maquette-et-cahier/etudes/travail-en-cours/` et `maquette-et-cahier/maquette/outils/__pycache__/`, que la porte dit en avertissement. Tu n'y touches pas.
- W16 change des pages de départ de W15 (R17.1, N17.4, N17.8, N11.7, N11.9, E5.12, E6.11, E9.8, N20.4, E13.2, E24.5, R13.3…) et trois pages que W15 a dessinées (`images-module-17/R17.1-tva-relance-envoyee.html`, `images-module-17/N17.4-mon-temps-corrigee-retiree-facturee.html`, `images-module-15/R15.1-echanges-question-close-et-fil-clos.html`) : une porte W15 relancée après W16 dirait des problèmes. Elle ne se relance plus.
- Avant de lancer un dessinateur, l'appelant, sans aucun changement en cours dans EC :
  - lance une fois `python3 -I tout.py --date base-W16` dans `/tmp/claude-0/s/776445562285/scratchpad/controles/` : sans `controles/resultats/base-W16`, la porte dit un problème ;
  - relance `python3 -I /tmp/claude-0/s/776445562285/scratchpad/etude-w16/verif/plan_depuis_consignes.py --base HEAD` : il relit chaque texte d'avant dans les pages du commit ; il doit dire 0 problème et 0 texte non lu. La porte refuse un plan dont le hachage n'est plus celui des consignes.

## Ce qui guide la correction (décisions de l'éditeur du 13/12/2026 et du 19/12/2026)

- Le zéro erreur vaut pour le code, pas pour la maquette : le code prend des images l'aspect des écrans (disposition, éléments, gestes) et des règles tout le reste ; ne se corrige dans la maquette que ce qui changerait le code (une règle, une fonction, un droit, une mention, une façon de calculer) ou une erreur visible sur un seul écran (nouveau-piliqi.md l. 36). Quand une image et une règle diffèrent, la règle l'emporte.
- Un écran venu de la maquette unique se garde tel quel ; sa correction se fait sur sa page à part de `images-module-1d/` (ecrans.md l. 17). Une page dessinée par Claude (pages N, F, C, R, X, SP, pages des dossiers `images-module-1c/` et `images-module-1d/`, écrans de l'espace du cabinet) se corrige à sa place.
- Test qui les sépare (celui des plans V, W et W15, `etude-w16/outils-etude/facon.py`), dans cet ordre : une page `depart-*` ne change jamais ; une copie identique (`controles/pages-suivies.json`, `groupes_de_copies`) change comme sa source, dans le même lot ; `index.html` est une galerie ; une page de `images-module-1d/` est une page à part (part) ; une page de `images-module-1c/` est de Claude ; un écran de la maquette unique (nom qui commence par « E » et un chiffre, ou dossier `images-module-1`, `-2`, `-2b`, `-2c`, `-2d`, `images-remises-p1-p2`), hors espace du cabinet, se corrige sur sa page à part `images-module-1d/<dossier>-<nom>` ; un écran de l'espace du cabinet se corrige à sa place (cabinet) ; toute autre page est de Claude.
- Un élément qu'aucune règle ne demande ne se dessine pas et ne s'invente jamais. Les données d'exemple ne s'accordent pas d'une page à l'autre ; sur un même écran, elles restent justes entre elles.

## Façons

- **claude**, **cabinet** et **part** : la page se corrige à sa place, comme le disent ses changements ; quatre images recapturées.
- **part, images gardées** : seul un attribut change (le lien d'« En savoir plus ») ; rien de visible ne change : les quatre images se gardent, sans capture.
- **bande seule** : rien ne change à l'écran ; seule la bande reçoit ses lignes ; les quatre images se gardent, sans capture ; la porte vérifie que l'écran est celui de la base.
- **copie de `<source>`** : ne se corrige jamais à la main. Quand toutes les sources du lot sont finies, lance `python3 -I /tmp/claude-0/s/776445562285/scratchpad/etude-w16/verif/copies_w16.py <lot> --essai`, puis la même commande sans `--essai` : chaque copie prend le HTML de sa source ; sa bande garde ses lignes de la base, puis reçoit les lignes nouvelles de sa source ; son titre et sa description restent les siens. Quatre images (sauf une copie d'une page en bande seule).
- **nouveau** (W16h) : copie la page de départ sous le nom donné, dans le dossier donné. Vide la liste de la bande. Écris d'abord la ligne `<li><b class="marque marque--nouveau">Nouvel écran</b> · …</li>` donnée, puis les autres lignes, dans l'ordre donné. La page de départ ne change pas. Quatre images.
- **ajout-a-part** (W16h) : copie la page de départ sous le nom donné, dans `images-module-1d/`. Vide la liste de la bande. Écris d'abord la ligne `<li><b class="marque marque--ajout">Ajout</b> · …</li>` donnée, puis les autres lignes, dans l'ordre donné, la ligne « Repris » en dernier. Une fenêtre entière ne se cerne pas du cadre « Ajout ». La page de départ ne change pas. Quatre images.
- **galerie** (W16h) : l'`index.html` de la partie se change à sa place : chapeau et cartes. Ni image, ni bande.

## Changements à l'écran

Chaque changement est une ligne de la liste « Écran ». La porte vérifie chacun, hors de `<aside class="annotation">`, sur chaque page de la section qui le porte dans la base :
- `« a » → « b »` : le texte visible « a » part de l'écran, toutes ses occurrences, et « b » y est, tel quel (balises ôtées, espaces normalisés, apostrophe `’`). Sur une section de plusieurs pages, un changement ne vise que les pages qui portent « a ».
- `Retiré : « a »` : le texte visible « a » part de l'écran (plusieurs textes se séparent par « ; »).
- `Ajout : « b »` : le texte visible « b » est à l'écran de chaque page de la section.
- ``HTML : `a` → `b` `` : le morceau de HTML `a` part de la page (hors bande) et `b` y est, octet pour octet.
- ``HTML retiré : `a` `` et ``HTML ajout : `b` `` : le morceau de HTML part de la page, ou y est.
- `Consigne : …` : ce que tu fais sans que la porte le vérifie ; regarde la capture.

Aucun `sed` ni remplacement sur tout le fichier : chaque remplacement vise un seul endroit de l'écran, hors de `<aside class="annotation">`, et chaque texte se recopie tel quel depuis ces consignes.

## Bande

- L'écran change, la bande d'avant jamais (claude, cabinet, part, bande seule) : chaque `<li>` d'avant reste identique, octet pour octet, à sa place et dans son ordre. Les lignes nouvelles s'ajoutent à la fin, dans l'ordre donné, telles quelles.
- Une ligne de bande s'écrit `<li><b>Changé</b> · …</li>` (ou `<b>Retiré</b>`, `<b>Ajout</b>`, `<b>Données fixes</b>`, `<b>Repris</b>`), sauf la première ligne d'une page nouvelle, qui porte sa marque.
- Sur une section de plusieurs pages, les lignes de bande données vont sur chaque page de la section, dans l'ordre des sections du lot.
- **Marques** : si une page nouvelle n'a pas la règle `.marque{…}` ni la règle de sa marque, recopie-les, avant `</style>`, depuis `images-module-23/N23.3-page-publique-a-payer.html` :
  - `.marque{display:inline-block;padding:0 9px;border-radius:999px;box-shadow:inset 0 0 0 1.5px currentColor;white-space:nowrap}`
  - `.marque--nouveau{color:var(--m1-accent-texte)}`
  - `.marque--ajout{color:var(--m1-inf-texte)}`
- **Fenêtre recopiée** : quand une consigne dit de recopier la fenêtre d'une autre page, recopie aussi, avant `</style>`, chaque règle CSS de cette fenêtre qui manque à ta page (la porte ne le vérifie pas : regarde la capture).

## Ordre de travail dans ton lot

1. Pages claude, cabinet, part et bande seule : leurs changements à l'écran, puis leurs lignes de bande.
2. Pages nouvelles (W16h) : depuis leur page de départ, telle qu'elle est dans la base.
3. Copies : `copies_w16.py`, comme plus haut.
4. Captures de chaque écran changé ou nouveau, copies comprises ; une page « bande seule » ou « images gardées » ne se recapture pas.
5. LISEZMOI.
6. Porte, puis corrige jusqu'à 0 problème.

## Captures et LISEZMOI

Pour les détails (contraste, page trop haute, recapture), suis la section « Captures et LISEZMOI » de `/tmp/claude-0/s/776445562285/scratchpad/etude-w/consignes-dessin-w.md`, en lisant `W16a`… à la place de `W1`….

- Quatre images par page changée ou nouvelle (clair et sombre, 1 280 et 390 px), depuis EC, 12 noms au plus par appel, un appel par dossier :
  `cd /tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-<lot> <dossier> <noms sans .html…>`
- Le dossier peut être `site-public` (W16h). Les pages de `images-module-1d/` et `images-module-1c/` se capturent dans leur dossier, comme les autres.
- Le rapport `/tmp/claude-0/s/776445562285/scratchpad/dessin-1d/ECH-<lot>/rapport-cumule.json` ne doit garder aucune alerte « contraste » pour une page de ton lot.
- LISEZMOI : `images-module-1d/LISEZMOI-ECH-<lot>.md`, un court texte, puis un tableau dont l'en-tête est exactement `| Dossier | Page | Compte | Façon | Ce qui change | Règles |`, une ligne par page de ton lot, copies, pages en bande seule et galerie comprises. « Dossier » est le dossier sous EC ; « Page » est le nom sans `.html`.

## Porte

Quand tout est fait, lance la porte, en une seule commande, avec ton lot (W16a à W16h) à la place de `<lot>`. Le verrou fait attendre ton tour quand un autre dessinateur lance la sienne ; compte jusqu'à 30 minutes.

`flock /tmp/claude-0/s/776445562285/scratchpad/etude-v/verif/porte.lock python3 -I /tmp/claude-0/s/776445562285/scratchpad/etude-w16/verif/porte-lot-w16.py <lot>`

- Elle doit dire 0 problème. Chaque problème se corrige dans ton lot, puis tu relances la porte.
- Un problème qui vient d'une page hors de ton lot (un autre dessinateur au travail) se dit dans le compte rendu, sans toucher à cette page.
- Ces avertissements ne bloquent rien (décision du 19/12/2026) : un compte de contrôle plus haut qu'avant ; une erreur d'un contrôle qui ne vérifie que l'accord des données d'exemple d'une page à l'autre ; des fichiers changés d'un autre lot W16. Dis-les dans le compte rendu.
- La sortie est aussi écrite dans `etude-w16/verif/o-porte-<lot>.txt`.

## Ton compte rendu

Court, en français : le résultat de la porte (problèmes et avertissements) ; les pages de ton lot ; ce que tu n'as pas pu faire, et pourquoi.

## Lot W16a · Numéros des reçus de paiement et d’acompte

Les reçus de paiement « REC-… » prennent la série RP de leur établissement, au format des numéros de PILIQI, comme `images-module-06/F6.16-fiche-facture-numero-du-recu.html` ; le reçu d’acompte d’un particulier prend la série RAC. Les écrans de la maquette unique gardent leur numéro : leur page à part se corrige. Sur trois pages, l’aide du code à 6 chiffres se corrige aussi (W16a-3), comme dans W16c à W16e. Le lot corrige aussi, dans l’espace du cabinet, le décompte de l’échéance de la CA3 de R17.1 et la relance du client (W16a-4 à W16a-7, et W16a-9 pour la page de W15 où l’accord est relancé) et la phrase du temps passé de N17.4 (W16a-8, dont une page de W15).

### W16a-1 · Numéro du reçu de paiement

- Pages :
  - `images-module-07/N7.3-modele-envoi-d-une-facture.html` (claude)
  - `images-module-09/C9.1-annuler-et-refaire-fenetre.html` (claude)
  - `images-module-09/C9.1-facture-rejetee-annuler-et-refaire.html` (claude)
  - `images-module-09/E9.3-fiche-facture-rejetee.html` (copie de `images-module-09/C9.1-facture-rejetee-annuler-et-refaire.html`)
  - `images-module-09/N9.7-redeposer-code-de-routage-vide.html` (claude)
  - `images-module-09/N9.7-redeposer-la-facture-rejetee.html` (claude)
  - `images-module-1d/images-module-06-E6.3-encaisser-titres-restaurant-et-date.html` (part)
  - `images-module-1d/images-module-06-E6.3-fiche-facture-acomptes-deduits.html` (part)
  - `images-module-1d/images-module-07-E7.6-facture-envoyer-par-e-mail-premier-envoi.html` (part)
  - `images-module-1d/images-module-07-E7.6-fiche-facture-envois.html` (part)
  - `images-module-1d/images-module-08-E8.4-fiche-facture-chantier.html` (part)
  - `images-module-1d/images-module-08-E8.4-fiche-facture-retenue-echue.html` (part)
  - `images-module-1d/images-module-09-E9.3-fiche-facture-refusee-par-la-conversion.html` (part)
  - `images-module-1d/images-module-23-E23.1-fiche-facture-contestation.html` (part)
  - `images-module-1d/images-module-23-E23.1-fiche-facture-fenetre-lien-cree.html` (part)
  - `images-module-1d/images-module-23-E23.1-fiche-facture-fenetre-nouveau-lien.html` (part)
  - `images-module-1d/images-module-23-E23.1-fiche-facture-paiement-en-attente.html` (part)
  - `images-module-1d/images-module-23-E23.1-fiche-facture-paiement-en-ligne-recu.html` (part)
  - `images-module-1d/images-module-23-E23.1-fiche-facture-remboursement-a-noter.html` (part)
  - `images-module-1d/images-module-23-E23.1-fiche-facture-trop-percu.html` (part)
  - `images-module-1d/images-module-23-E23.1-lien-de-paiement-refus-compte-non-branche.html` (part)
  - `images-module-1d/images-module-23-E23.1-lien-de-paiement-refus-rien-a-payer.html` (part)
  - `images-module-1d/images-module-23-E23.2-modele-envoi-payer-en-ligne.html` (part)
  - `images-module-1d/images-module-23-E23.3-facture-envoyer-par-e-mail-lien.html` (part)
  - `images-module-1d/images-module-23-E23.6-menu-etablissement-paiement-en-ligne.html` (part)
  - `images-module-23/N23.13-contre-passer-un-paiement-en-ligne-fenetre.html` (claude)
  - `images-module-23/N23.13-contre-passer-un-paiement-en-ligne.html` (claude)
- Écran, sur chaque page qui porte le texte d’avant :
  - « REC-MTR-00665 » → « RP-MTR-2027-000001 »
  - « REC-MTR-00671 » → « RP-MTR-2027-000002 »
  - « REC-RRN-00118 » → « RP-RRN-2027-000118 »
  - « REC-RRN-00051 » → « RP-RRN-2027-000051 »
- Bande, à la fin de la bande de chaque page de la section, dans cet ordre :
  1. `<li><b>Changé</b> · le numéro du reçu de paiement « REC-… » devient celui de la série RP de l’établissement, au format préfixe, code de l’établissement, année et numéro sur six chiffres (documents-de-vente.md l. 32 et l. 34).</li>`

### W16a-2 · Reçu de l’acompte d’un particulier

- Pages :
  - `images-module-1d/images-module-08-E8.4-fiche-facture-chantier.html` (part)
- Écran :
  - « Reçu ACC-RRN-2027-000019 » → « Reçu RAC-RRN-2027-000019 »
  - Consigne : la référence de l’acompte, « ACC-RRN-2027-000019 » dans la colonne « Référence », ne change pas.
- Bande, à la fin, après la ligne de W16a-1 :
  1. `<li><b>Changé</b> · « Reçu ACC-RRN-2027-000019 » → « Reçu RAC-RRN-2027-000019 » : M. et Mme Le Bihan, particuliers, reçoivent un reçu d’acompte, de la série RAC ; « ACC » est la série des acceptations en ligne (documents-de-vente.md l. 32, l. 110 et l. 111).</li>`

### W16a-3 · Aide du code à 6 chiffres

- Pages :
  - `images-module-09/C9.1-annuler-et-refaire-fenetre.html` (claude)
  - `images-module-09/N9.7-redeposer-code-de-routage-vide.html` (claude)
  - `images-module-09/N9.7-redeposer-la-facture-rejetee.html` (claude)
- Écran, sur chaque page qui porte le texte d’avant :
  - « Confirmez l’enregistrement avec le code à 6 chiffres. Sans double authentification, PILIQI demande votre mot de passe. » → « Confirmez l’enregistrement avec le code à 6 chiffres. »
  - Retiré : « Sans double authentification, PILIQI demande votre mot de passe. »
- Bande, à la fin de la bande de chaque page de la section, dans cet ordre :
  1. `<li><b>Retiré</b> · « Sans double authentification, PILIQI demande votre mot de passe. » : aucune règle ne remplace le code par le mot de passe ; la double authentification est obligatoire pour le propriétaire, l’administrateur et tout compte d’un cabinet, et un geste qui l’exige se refuse sans elle avec « Ce geste demande la double authentification : activez-la. » (connexion-et-securite.md l. 33 et l. 45).</li>`

### W16a-4 · Échéance de la CA3 : dans 11 jours

- Pages :
  - `images-module-17/R17.1-tva-collaboratrice-prepare-sans-valider.html` (cabinet)
  - `images-module-17/R17.1-tva-preparee.html` (cabinet)
  - `images-module-17/R17.1-tva-sans-chef-de-mission.html` (cabinet)
  - `images-module-17/R17.1-tva-sans-signataire.html` (cabinet)
  - `images-module-26b/F14.11a-R17.1-tva-preparee.html` (copie de `images-module-17/R17.1-tva-preparee.html`)
- Écran, sur chaque page qui porte le texte d’avant :
  - « dans 18 jours » → « dans 11 jours »
- Bande, à la fin de la bande de chaque page de la section, dans cet ordre :
  1. `<li><b>Changé</b> · « dans 18 jours » → « dans 11 jours » : cet état est du 10/12/2027, jour de son dernier geste daté, et l’échéance vers le 21/12/2027 se compte depuis lui ; « dans 18 jours » ne vaut que pour l’état du 03/12/2027 (nouveau-piliqi.md l. 36).</li>`

### W16a-5 · Échéance de la CA3 : dans 8 jours

- Pages :
  - `images-module-17/R17.1-tva-envoyee-pour-accord.html` (cabinet)
- Écran, sur chaque page qui porte le texte d’avant :
  - « dans 18 jours » → « dans 8 jours »
- Bande, à la fin de la bande de chaque page de la section, dans cet ordre :
  1. `<li><b>Changé</b> · « dans 18 jours » → « dans 8 jours » : cet état est du 13/12/2027, jour de son dernier geste daté, et l’échéance vers le 21/12/2027 se compte depuis lui ; « dans 18 jours » ne vaut que pour l’état du 03/12/2027 (nouveau-piliqi.md l. 36).</li>`
  2. `<li><b>Changé</b> · « Relancer le client » n’envoie pas un message du dossier : le chef de mission relance à la main, une fois par jour au plus pour cette CA3, ce qui renvoie au propriétaire le même avis, par la cloche et par un e-mail sans contenu ; aucune relance ne part d’elle-même (declaration-de-tva.md l. 36).</li>`

### W16a-6 · Échéance de la CA3 : dans 7 jours

- Pages :
  - `images-module-17/R17.1-tva-accord-donne.html` (cabinet)
  - `images-module-17/R17.1-tva-lettre-de-mission-non-signee.html` (cabinet)
  - `images-module-17/R17.1-tva-rejetee.html` (cabinet)
- Écran, sur chaque page qui porte le texte d’avant :
  - « dans 18 jours » → « dans 7 jours »
- Bande, à la fin de la bande de chaque page de la section, dans cet ordre :
  1. `<li><b>Changé</b> · « dans 18 jours » → « dans 7 jours » : cet état est du 14/12/2027, jour de son dernier geste daté, et l’échéance vers le 21/12/2027 se compte depuis lui ; « dans 18 jours » ne vaut que pour l’état du 03/12/2027 (nouveau-piliqi.md l. 36).</li>`

### W16a-7 · Échéance de la CA3 : dans 4 jours

- Pages :
  - `images-module-17/R17.1-tva-noter-le-depot.html` (cabinet)
- Écran, sur chaque page qui porte le texte d’avant :
  - « dans 18 jours » → « dans 4 jours »
- Bande, à la fin de la bande de chaque page de la section, dans cet ordre :
  1. `<li><b>Changé</b> · « dans 18 jours » → « dans 4 jours » : cet état est du 17/12/2027, jour de son dernier geste daté, et l’échéance vers le 21/12/2027 se compte depuis lui ; « dans 18 jours » ne vaut que pour l’état du 03/12/2027 (nouveau-piliqi.md l. 36).</li>`

### W16a-8 · Qui lit le temps passé

- Pages :
  - `images-module-17/N17.4-mon-temps-corrigee-retiree-facturee.html` (cabinet)
  - `images-module-17/N17.4-mon-temps-saisie-et-semaine.html` (cabinet)
- Écran :
  - « Chacun saisit son temps passé et ne voit que le sien (equipe-du-cabinet.md l. 41). » → « Chacun saisit son temps passé, que le signataire et le chef de mission lisent pour leur dossier (equipe-du-cabinet.md l. 43). »
  - HTML : `<p class="petit13">Chacun saisit son temps passé et ne voit que le sien (equipe-du-cabinet.md l. 41).</p>` → `<p class="petit13">Chacun saisit son temps passé, que le signataire et le chef de mission lisent pour leur dossier (equipe-du-cabinet.md l. 43).</p>`
- Bande, à la fin de la bande de chaque page de la section, dans cet ordre :
  1. `<li><b>Changé</b> · « Chacun saisit son temps passé et ne voit que le sien » → « Chacun saisit son temps passé, que le signataire et le chef de mission lisent pour leur dossier » : la règle ouvre le temps de chacun au signataire et au chef de mission de son dossier ; la page, faite pour Inès B., collaboratrice comptable, ne montre que le sien (equipe-du-cabinet.md l. 43).</li>`

### W16a-9 · Échéance de la CA3 : dans 8 jours, accord relancé

- Pages :
  - `images-module-17/R17.1-tva-relance-envoyee.html` (cabinet)
- Écran, sur chaque page qui porte le texte d’avant :
  - « dans 18 jours » → « dans 8 jours »
- Bande, à la fin de la bande de chaque page de la section, dans cet ordre :
  1. `<li><b>Changé</b> · « dans 18 jours » → « dans 8 jours » : cet état est du 13/12/2027, jour de son dernier geste daté, et l’échéance vers le 21/12/2027 se compte depuis lui ; « dans 18 jours » ne vaut que pour l’état du 03/12/2027 (nouveau-piliqi.md l. 36).</li>`

- Captures, depuis EC, 12 noms au plus par appel :
  - `bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W16a images-module-07 N7.3-modele-envoi-d-une-facture`
  - `bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W16a images-module-09 C9.1-annuler-et-refaire-fenetre C9.1-facture-rejetee-annuler-et-refaire E9.3-fiche-facture-rejetee N9.7-redeposer-code-de-routage-vide N9.7-redeposer-la-facture-rejetee`
  - `bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W16a images-module-17 N17.4-mon-temps-corrigee-retiree-facturee N17.4-mon-temps-saisie-et-semaine R17.1-tva-accord-donne R17.1-tva-collaboratrice-prepare-sans-valider R17.1-tva-envoyee-pour-accord R17.1-tva-lettre-de-mission-non-signee R17.1-tva-noter-le-depot R17.1-tva-preparee R17.1-tva-rejetee R17.1-tva-relance-envoyee R17.1-tva-sans-chef-de-mission R17.1-tva-sans-signataire`
  - `bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W16a images-module-1d images-module-06-E6.3-encaisser-titres-restaurant-et-date images-module-06-E6.3-fiche-facture-acomptes-deduits images-module-07-E7.6-facture-envoyer-par-e-mail-premier-envoi images-module-07-E7.6-fiche-facture-envois images-module-08-E8.4-fiche-facture-chantier images-module-08-E8.4-fiche-facture-retenue-echue images-module-09-E9.3-fiche-facture-refusee-par-la-conversion images-module-23-E23.1-fiche-facture-contestation images-module-23-E23.1-fiche-facture-fenetre-lien-cree images-module-23-E23.1-fiche-facture-fenetre-nouveau-lien images-module-23-E23.1-fiche-facture-paiement-en-attente images-module-23-E23.1-fiche-facture-paiement-en-ligne-recu`
  - `bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W16a images-module-1d images-module-23-E23.1-fiche-facture-remboursement-a-noter images-module-23-E23.1-fiche-facture-trop-percu images-module-23-E23.1-lien-de-paiement-refus-compte-non-branche images-module-23-E23.1-lien-de-paiement-refus-rien-a-payer images-module-23-E23.2-modele-envoi-payer-en-ligne images-module-23-E23.3-facture-envoyer-par-e-mail-lien images-module-23-E23.6-menu-etablissement-paiement-en-ligne`
  - `bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W16a images-module-23 N23.13-contre-passer-un-paiement-en-ligne-fenetre N23.13-contre-passer-un-paiement-en-ligne`
  - `bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W16a images-module-26b F14.11a-R17.1-tva-preparee`

---

## Lot W16b · La carte « Ma démonstration » se retire

La démonstration propre à une société ou à un cabinet n’existe plus : la démonstration de PILIQI est sa maquette publique (demonstration.md l. 17 et l. 18). La carte « Ma démonstration » et son geste « Créer ma démonstration » se retirent de chaque page qui les montre, comme W15g-1 l’a fait sur sa page. `images-module-26/F26.17-tableau-de-bord-societe-ma-demonstration.html`, qui montre déjà la carte retirée, ne change pas ; la partie 22 (API refusée) non plus.

### W16b-1 · Carte « Ma démonstration »

- Pages :
  - `images-module-03/E3.5-menu-du-cabinet-version-des-regles.html` (cabinet)
  - `images-module-05/N5.9-achats-a-verifier-cest-verifie.html` (claude)
  - `images-module-05/N5.9-achats-a-verifier-liste.html` (claude)
  - `images-module-05/N5.9-carte-achats-a-verifier.html` (claude)
  - `images-module-11/F11.4-graphiques-et-tva-d-un-administrateur.html` (claude)
  - `images-module-11/F11.5-valeur-negative-des-graphiques.html` (claude)
  - `images-module-11/F11.6-achats-ht-du-mois.html` (claude)
  - `images-module-1c/images-module-11-F11.4-graphiques-et-tva-d-un-administrateur.html` (copie de `images-module-11/F11.4-graphiques-et-tva-d-un-administrateur.html`)
  - `images-module-1d/images-module-03-E3.5-menu-de-la-societe-version-des-regles.html` (part)
  - `images-module-1d/images-module-03-E3.8-a-faire-franchise-documents-et-versions.html` (part)
  - `images-module-1d/images-module-03-E3.8-a-faire-regimes-et-exercice.html` (part)
  - `images-module-1d/images-module-07-E7.9-tableau-de-bord-de-la-societe-a-faire.html` (part)
  - `images-module-1d/images-module-09-E9.8-a-faire-de-la-societe-non-connectee.html` (part)
  - `images-module-1d/images-module-09-E9.8-a-faire-de-la-societe.html` (part)
  - `images-module-1d/images-module-10-E10.3-a-faire-ca3-non-deposee.html` (part)
  - `images-module-1d/images-module-10-E10.3-a-faire-ca3-sans-majoration.html` (part)
  - `images-module-1d/images-module-10-E10.3-a-faire-janvier.html` (part)
  - `images-module-1d/images-module-11-E11.5-accueil-de-la-societe-fin-d-annee.html` (part)
  - `images-module-1d/images-module-11-E11.5-accueil-de-la-societe.html` (part)
  - `images-module-1d/images-module-11-F11.4-graphiques-et-tva-d-un-administrateur.html` (copie de `images-module-11/F11.4-graphiques-et-tva-d-un-administrateur.html`)
  - `images-module-1d/images-module-12-E12.6-a-faire-demenagement.html` (part)
  - `images-module-1d/images-module-15-E15.7-075-mon-expert-comptable.html` (part)
  - `images-module-1d/images-module-19-E19.5-a-faire-comptable-don.html` (part)
  - `images-module-1d/images-module-20-N20.4-carte-comptes-bancaires-a-verifier-administrateur.html` (copie de `images-module-20/N20.4-carte-comptes-bancaires-a-verifier-administrateur.html`)
  - `images-module-1d/images-module-21-E21.1-075-tableau-de-bord-a-faire-donnees-personnelles.html` (part)
  - `images-module-1d/images-module-23-E23.10-menu-societe-integrations.html` (part)
  - `images-module-1d/images-module-23-E23.9-a-faire-societe.html` (part)
  - `images-module-1d/images-module-24-E24.4-menu-societe-abonnement.html` (part)
  - `images-module-1d/images-module-26-E26.2-menu-du-compte-societe-informations-legales.html` (part)
  - `images-module-1d/images-module-26-E26.2-menu-du-compte-societe-ouvert.html` (part)
  - `images-module-20/N20.4-aucun-compte-a-verifier.html` (claude)
  - `images-module-20/N20.4-carte-comptes-bancaires-a-verifier-administrateur.html` (claude)
  - `images-module-20/N20.4-carte-comptes-bancaires-a-verifier-proprietaire.html` (claude)
  - `images-module-24/N24.8-changement-de-prix.html` (claude)
  - `images-module-24/N24.8-prelevement-rejete.html` (claude)
  - `images-module-24/N24.8-sans-moyen.html` (claude)
  - `images-module-24/N24.8-suspension-annoncee.html` (claude)
  - `images-module-26/N26.2-maintenance-bandeau-societe.html` (claude)
  - `images-module-26/N26.3-trop-de-demandes-societe.html` (claude)
  - `images-module-26/N26.4-connexion-societe-perdue.html` (claude)
  - `images-module-26/N26.5-carte-de-notification-societe-une-carte.html` (claude)
- Écran, sur chaque page :
  - HTML retiré : `id="ma-demonstration"`
  - Retiré : « Créer ma démonstration »
  - Retiré : « Ma démonstration »
  - Consigne : retire l’élément `<div id="ma-demonstration" …>` en entier, de sa balise ouvrante à sa balise fermante, sans rien laisser à sa place ; les cartes voisines se suivent.
- Bande, à la fin de la bande de chaque page de la section, dans cet ordre :
  1. `<li><b>Retiré</b> · la carte « Ma démonstration » et son geste « Créer ma démonstration » : la démonstration propre à une société ou à un cabinet n’existe plus, celle de PILIQI est sa maquette publique (demonstration.md l. 17 et l. 18).</li>`

### W16b-2 · Étape « Ouvrir ma démonstration » du cabinet

- Pages :
  - `images-module-03/E3.5-menu-du-cabinet-version-des-regles.html` (cabinet)
- Écran :
  - Retiré : « Ouvrir ma démonstration » ; « Essayez un cabinet fictif, sans rien de votre vrai cabinet. »
  - Consigne : retire l’étape entière (son `<li>`), sans toucher aux autres étapes.
- Bande, à la fin, après la ligne de W16b-1 :
  1. `<li><b>Retiré</b> · l’étape « Ouvrir ma démonstration » : elle n’est pas dans la liste des étapes du cabinet, et la démonstration propre à un cabinet n’existe plus (cabinets.md l. 30 ; demonstration.md l. 18).</li>`

- Captures, depuis EC, 12 noms au plus par appel :
  - `bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W16b images-module-03 E3.5-menu-du-cabinet-version-des-regles`
  - `bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W16b images-module-05 N5.9-achats-a-verifier-cest-verifie N5.9-achats-a-verifier-liste N5.9-carte-achats-a-verifier`
  - `bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W16b images-module-11 F11.4-graphiques-et-tva-d-un-administrateur F11.5-valeur-negative-des-graphiques F11.6-achats-ht-du-mois`
  - `bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W16b images-module-1c images-module-11-F11.4-graphiques-et-tva-d-un-administrateur`
  - `bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W16b images-module-1d images-module-03-E3.5-menu-de-la-societe-version-des-regles images-module-03-E3.8-a-faire-franchise-documents-et-versions images-module-03-E3.8-a-faire-regimes-et-exercice images-module-07-E7.9-tableau-de-bord-de-la-societe-a-faire images-module-09-E9.8-a-faire-de-la-societe-non-connectee images-module-09-E9.8-a-faire-de-la-societe images-module-10-E10.3-a-faire-ca3-non-deposee images-module-10-E10.3-a-faire-ca3-sans-majoration images-module-10-E10.3-a-faire-janvier images-module-11-E11.5-accueil-de-la-societe-fin-d-annee images-module-11-E11.5-accueil-de-la-societe images-module-11-F11.4-graphiques-et-tva-d-un-administrateur`
  - `bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W16b images-module-1d images-module-12-E12.6-a-faire-demenagement images-module-15-E15.7-075-mon-expert-comptable images-module-19-E19.5-a-faire-comptable-don images-module-20-N20.4-carte-comptes-bancaires-a-verifier-administrateur images-module-21-E21.1-075-tableau-de-bord-a-faire-donnees-personnelles images-module-23-E23.10-menu-societe-integrations images-module-23-E23.9-a-faire-societe images-module-24-E24.4-menu-societe-abonnement images-module-26-E26.2-menu-du-compte-societe-informations-legales images-module-26-E26.2-menu-du-compte-societe-ouvert`
  - `bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W16b images-module-20 N20.4-aucun-compte-a-verifier N20.4-carte-comptes-bancaires-a-verifier-administrateur N20.4-carte-comptes-bancaires-a-verifier-proprietaire`
  - `bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W16b images-module-24 N24.8-changement-de-prix N24.8-prelevement-rejete N24.8-sans-moyen N24.8-suspension-annoncee`
  - `bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W16b images-module-26 N26.2-maintenance-bandeau-societe N26.3-trop-de-demandes-societe N26.4-connexion-societe-perdue N26.5-carte-de-notification-societe-une-carte`

---

## Lot W16c · Aide du code à 6 chiffres (parties 9 exemples, 10, 11 et 25)

L’aide « Sans double authentification, PILIQI demande votre mot de passe. » se retire : la double authentification est obligatoire pour le propriétaire, l’administrateur et tout compte d’un cabinet, et un geste qui l’exige ne se fait pas sans elle (connexion-et-securite.md l. 33, l. 34 et l. 45). La première phrase de l’aide reste. La partie 22 (API refusée) ne change pas.

### W16c-1 · Aide du code à 6 chiffres

- Pages :
  - `images-module-09-exemples/X9.7-refuser-doublon.html` (claude)
  - `images-module-10/N10.1-noter-une-ca3-credit.html` (claude)
  - `images-module-10/N10.1-noter-une-ca3-nouvelle-note.html` (claude)
  - `images-module-10/N10.1-noter-une-ca3-refus-26-27.html` (claude)
  - `images-module-10/N10.1-noter-une-ca3-refus-date.html` (claude)
  - `images-module-10/N10.1-noter-une-ca3-refus-due-et-credit.html` (claude)
  - `images-module-10/N10.1-noter-une-ca3-sous-le-seuil.html` (claude)
  - `images-module-10/N10.1-noter-une-ca3-tva-due.html` (claude)
  - `images-module-10/N10.2-fenetre-noter-la-decision.html` (claude)
  - `images-module-10/N10.2-fenetre-parts-differentes.html` (claude)
  - `images-module-10/N10.2-fenetre-periode-sans-la-part.html` (claude)
  - `images-module-10/N10.3-fenetre-corriger-avec-un-motif.html` (claude)
  - `images-module-10/N10.3-fenetre-previsionnel.html` (claude)
  - `images-module-10/N10.5-fichier-illisible.html` (claude)
  - `images-module-10/N10.5-importer-un-releve.html` (claude)
  - `images-module-10/N10.5-partager-avec-mon-cabinet.html` (claude)
  - `images-module-10/N10.5-releve-deja-importe.html` (claude)
  - `images-module-11/C11.5-exercice-en-cours-a-l-arrivee.html` (claude)
  - `images-module-11/N11.1-changer-la-tenue.html` (claude)
  - `images-module-11/N11.1-reprendre-l-exercice.html` (claude)
  - `images-module-1c/images-module-25-N25.20-opposition-en-cours-administrateur.html` (copie de `images-module-25/N25.20-opposition-en-cours-administrateur.html`)
  - `images-module-1d/images-module-09-exemples-X9.7-refuser-doublon.html` (copie de `images-module-09-exemples/X9.7-refuser-doublon.html`)
  - `images-module-1d/images-module-10-E10.3-regime-sans-tva-fenetre.html` (part)
  - `images-module-1d/images-module-25-N25.20-opposition-en-cours-administrateur.html` (copie de `images-module-25/N25.20-opposition-en-cours-administrateur.html`)
  - `images-module-25/N25.14-changer-le-role.html` (claude)
  - `images-module-25/N25.14-desactiver-dernier-administrateur.html` (claude)
  - `images-module-25/N25.14-desactiver.html` (claude)
  - `images-module-25/N25.14-inviter.html` (claude)
  - `images-module-25/N25.14-trop-de-gestes-graves.html` (claude)
  - `images-module-25/N25.15-signer-le-modele.html` (claude)
  - `images-module-25/N25.16-avoir-de-piliqi.html` (claude)
  - `images-module-25/N25.19-assistance-aucune.html` (claude)
  - `images-module-25/N25.20-opposition-cabinet.html` (cabinet)
  - `images-module-25/N25.20-opposition-en-cours-administrateur.html` (claude)
  - `images-module-25/N25.20-opposition-en-cours.html` (claude)
  - `images-module-25/N25.20-opposition-transfert-en-cours.html` (claude)
  - `images-module-25/N25.21-ecrire-formule-propre.html` (claude)
  - `images-module-25/N25.21-geste-formule-propre-en-attente.html` (claude)
  - `images-module-25/N25.7-geste-en-attente.html` (claude)
- Écran, sur chaque page qui porte le texte d’avant :
  - « Confirmez l’enregistrement avec le code à 6 chiffres. Sans double authentification, PILIQI demande votre mot de passe. » → « Confirmez l’enregistrement avec le code à 6 chiffres. »
  - Retiré : « Sans double authentification, PILIQI demande votre mot de passe. »
- Bande, à la fin de la bande de chaque page de la section, dans cet ordre :
  1. `<li><b>Retiré</b> · « Sans double authentification, PILIQI demande votre mot de passe. » : aucune règle ne remplace le code par le mot de passe ; la double authentification est obligatoire pour le propriétaire, l’administrateur et tout compte d’un cabinet, et un geste qui l’exige se refuse sans elle avec « Ce geste demande la double authentification : activez-la. » (connexion-et-securite.md l. 33 et l. 45).</li>`

- Captures, depuis EC, 12 noms au plus par appel :
  - `bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W16c images-module-09-exemples X9.7-refuser-doublon`
  - `bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W16c images-module-10 N10.1-noter-une-ca3-credit N10.1-noter-une-ca3-nouvelle-note N10.1-noter-une-ca3-refus-26-27 N10.1-noter-une-ca3-refus-date N10.1-noter-une-ca3-refus-due-et-credit N10.1-noter-une-ca3-sous-le-seuil N10.1-noter-une-ca3-tva-due N10.2-fenetre-noter-la-decision N10.2-fenetre-parts-differentes N10.2-fenetre-periode-sans-la-part N10.3-fenetre-corriger-avec-un-motif N10.3-fenetre-previsionnel`
  - `bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W16c images-module-10 N10.5-fichier-illisible N10.5-importer-un-releve N10.5-partager-avec-mon-cabinet N10.5-releve-deja-importe`
  - `bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W16c images-module-11 C11.5-exercice-en-cours-a-l-arrivee N11.1-changer-la-tenue N11.1-reprendre-l-exercice`
  - `bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W16c images-module-1c images-module-25-N25.20-opposition-en-cours-administrateur`
  - `bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W16c images-module-1d images-module-09-exemples-X9.7-refuser-doublon images-module-10-E10.3-regime-sans-tva-fenetre images-module-25-N25.20-opposition-en-cours-administrateur`
  - `bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W16c images-module-25 N25.14-changer-le-role N25.14-desactiver-dernier-administrateur N25.14-desactiver N25.14-inviter N25.14-trop-de-gestes-graves N25.15-signer-le-modele N25.16-avoir-de-piliqi N25.19-assistance-aucune N25.20-opposition-cabinet N25.20-opposition-en-cours-administrateur N25.20-opposition-en-cours N25.20-opposition-transfert-en-cours`
  - `bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W16c images-module-25 N25.21-ecrire-formule-propre N25.21-geste-formule-propre-en-attente N25.7-geste-en-attente`

---

## Lot W16d · Aide du code à 6 chiffres (parties 9, 17, 21 et 24) et comptes de paiement des impôts

Comme W16c. En plus, sur les deux pages N17.8 qui le montrent, « Modifier » se retire de chaque compte de paiement des impôts : un compte ne se modifie jamais, un changement crée un nouveau compte (isolation-cabinets.md l. 75), comme W15e-3 et W15e-4 l’ont fait sur leurs pages.

### W16d-1 · Aide du code à 6 chiffres

- Pages :
  - `images-module-09/C9.3-tout-rattraper.html` (claude)
  - `images-module-09/N9.1-ajouter-un-code-de-routage.html` (claude)
  - `images-module-09/N9.1-declarer-la-taille.html` (claude)
  - `images-module-09/N9.4-contester-la-facture.html` (claude)
  - `images-module-09/N9.4-refuser-la-facture.html` (claude)
  - `images-module-09/N9.5-attribuer.html` (claude)
  - `images-module-09/N9.6-rectifier-la-periode.html` (claude)
  - `images-module-09/N9.7-retransmettre-la-facture-refusee.html` (claude)
  - `images-module-09/N9.8-tout-transmettre.html` (claude)
  - `images-module-17/N17.10-noter-un-depot-fenetre-expert-comptable-declare.html` (claude)
  - `images-module-17/N17.10-noter-un-depot-fenetre-proprietaire.html` (claude)
  - `images-module-17/N17.7-lettre-de-mission-signature-du-client.html` (claude)
  - `images-module-17/N17.8-accord-sur-la-ca3-compte-et-montant.html` (claude)
  - `images-module-17/N17.8-accord-sur-la-ca3-paiement-partiel.html` (claude)
  - `images-module-17/N17.8-accord-sur-la-ca3-sans-compte.html` (claude)
  - `images-module-17/N17.8-accord-sur-une-rectificative-a-la-baisse.html` (claude)
  - `images-module-17/N17.8-ajouter-un-compte-de-paiement-des-impots.html` (claude)
  - `images-module-17/Q17.7-arreter-les-comptes-option-a.html` (claude)
  - `images-module-1d/images-module-17-N17.10-noter-un-depot-fenetre-expert-comptable-declare.html` (copie de `images-module-17/N17.10-noter-un-depot-fenetre-expert-comptable-declare.html`)
  - `images-module-1d/images-module-17-N17.10-noter-un-depot-fenetre-proprietaire.html` (copie de `images-module-17/N17.10-noter-un-depot-fenetre-proprietaire.html`)
  - `images-module-21/N21.6-effacer-un-exercice-annee-fausse.html` (claude)
  - `images-module-21/N21.6-effacer-un-exercice.html` (claude)
  - `images-module-21/N21.8-effacer-maintenant.html` (claude)
  - `images-module-24/N24.10-changer-votre-formule-fenetre.html` (claude)
  - `images-module-24/N24.10-changer-votre-formule-formule-propre.html` (claude)
  - `images-module-24/N24.10-changer-votre-formule-sous-la-complete.html` (claude)
  - `images-module-24/N24.10-prendre-plus-de-factures-a-l-annee.html` (claude)
  - `images-module-24/N24.13-passer-a-l-annee-fenetre.html` (claude)
  - `images-module-24/N24.13-revenir-au-mois-fenetre.html` (claude)
  - `images-module-24/N24.3-fenetre-carte.html` (claude)
  - `images-module-24/N24.3-fenetre-prelevement-sepa.html` (claude)
  - `images-module-24/N24.3-regler-maintenant-choix.html` (claude)
  - `images-module-24/N24.4-resilier-a-l-annee.html` (claude)
  - `images-module-24/N24.4-resilier-date-future.html` (claude)
  - `images-module-24/N24.4-resilier-fenetre.html` (claude)
  - `images-module-24/N24.4-resilier-refus-nom.html` (claude)
  - `images-module-24/N24.5-reactiver-fenetre.html` (claude)
- Écran, sur chaque page qui porte le texte d’avant :
  - « Confirmez l’enregistrement avec le code à 6 chiffres. Sans double authentification, PILIQI demande votre mot de passe. » → « Confirmez l’enregistrement avec le code à 6 chiffres. »
  - « Confirmez avec le code à 6 chiffres. Sans double authentification, PILIQI demande votre mot de passe. » → « Confirmez avec le code à 6 chiffres. »
  - Retiré : « Sans double authentification, PILIQI demande votre mot de passe. »
- Bande, à la fin de la bande de chaque page de la section, dans cet ordre :
  1. `<li><b>Retiré</b> · « Sans double authentification, PILIQI demande votre mot de passe. » : aucune règle ne remplace le code par le mot de passe ; la double authentification est obligatoire pour le propriétaire, l’administrateur et tout compte d’un cabinet, et un geste qui l’exige se refuse sans elle avec « Ce geste demande la double authentification : activez-la. » (connexion-et-securite.md l. 33 et l. 45).</li>`

### W16d-2 · « Modifier » d’un compte de paiement des impôts

- Pages :
  - `images-module-17/N17.8-ajouter-un-compte-de-paiement-des-impots.html` (claude)
  - `images-module-17/N17.8-reglages-fiscaux-comptes-de-paiement-des-impots.html` (claude)
- Écran, sur chaque page :
  - HTML : `<small class="muted">Titulaire : SARL Troc Multimédia · •••• 7305</small></span><span><button class="b q s" type="button">Modifier</button><button class="b q s" type="button">Retirer</button></span>` → `<small class="muted">Titulaire : SARL Troc Multimédia · •••• 7305</small></span><span><button class="b q s" type="button">Retirer</button></span>`
  - HTML : `<small class="muted">Titulaire : SARL Troc Multimédia · •••• 1190</small></span><span><button class="b q s" type="button">Modifier</button><button class="b q s" type="button">Retirer</button></span>` → `<small class="muted">Titulaire : SARL Troc Multimédia · •••• 1190</small></span><span><button class="b q s" type="button">Retirer</button></span>`
  - HTML retiré : `<button class="b q s" type="button">Modifier</button>`
- Bande, à la fin, après la ligne de W16d-1 sur la page qui l’a :
  1. `<li><b>Retiré</b> · « Modifier » de chaque compte de paiement des impôts : un compte ne se modifie jamais ; un changement crée un nouveau compte, l’ancien restant, marqué « Retiré le JJ/MM/AAAA » ; « Retirer » reste (isolation-cabinets.md l. 75).</li>`

- Captures, depuis EC, 12 noms au plus par appel :
  - `bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W16d images-module-09 C9.3-tout-rattraper N9.1-ajouter-un-code-de-routage N9.1-declarer-la-taille N9.4-contester-la-facture N9.4-refuser-la-facture N9.5-attribuer N9.6-rectifier-la-periode N9.7-retransmettre-la-facture-refusee N9.8-tout-transmettre`
  - `bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W16d images-module-17 N17.10-noter-un-depot-fenetre-expert-comptable-declare N17.10-noter-un-depot-fenetre-proprietaire N17.7-lettre-de-mission-signature-du-client N17.8-accord-sur-la-ca3-compte-et-montant N17.8-accord-sur-la-ca3-paiement-partiel N17.8-accord-sur-la-ca3-sans-compte N17.8-accord-sur-une-rectificative-a-la-baisse N17.8-ajouter-un-compte-de-paiement-des-impots N17.8-reglages-fiscaux-comptes-de-paiement-des-impots Q17.7-arreter-les-comptes-option-a`
  - `bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W16d images-module-1d images-module-17-N17.10-noter-un-depot-fenetre-expert-comptable-declare images-module-17-N17.10-noter-un-depot-fenetre-proprietaire`
  - `bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W16d images-module-21 N21.6-effacer-un-exercice-annee-fausse N21.6-effacer-un-exercice N21.8-effacer-maintenant`
  - `bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W16d images-module-24 N24.10-changer-votre-formule-fenetre N24.10-changer-votre-formule-formule-propre N24.10-changer-votre-formule-sous-la-complete N24.10-prendre-plus-de-factures-a-l-annee N24.13-passer-a-l-annee-fenetre N24.13-revenir-au-mois-fenetre N24.3-fenetre-carte N24.3-fenetre-prelevement-sepa N24.3-regler-maintenant-choix N24.4-resilier-a-l-annee N24.4-resilier-date-future N24.4-resilier-fenetre`
  - `bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W16d images-module-24 N24.4-resilier-refus-nom N24.5-reactiver-fenetre`

---

## Lot W16e · Compte 4684, dépôts du client et aide du code à 6 chiffres (pages à part)

Trois corrections, chacune sur ses pages : le compte des remboursements aux clients à rapprocher est 4684 (comptabilite.md l. 62 et l. 68) ; dans l’espace du cabinet, la pastille « Nouveau » d’un dépôt prend l’orange d’un état à traiter et le dépôt retiré quitte la liste du comptable (W16e-2, W16e-3, et W16e-5 pour la page de W15 qui le montre) ; l’aide du code à 6 chiffres des pages à part, comme W16c.

### W16e-1 · Compte des remboursements aux clients à rapprocher

- Pages :
  - `images-module-11/N11.5-balance-ecart.html` (claude)
  - `images-module-11/N11.5-balance-un-etablissement.html` (claude)
  - `images-module-11/N11.5-balance.html` (claude)
  - `images-module-11/N11.7-affecter-a-classer.html` (claude)
  - `images-module-11/N11.7-affecter-parts-differentes.html` (claude)
  - `images-module-11/N11.7-affecter-une-operation.html` (claude)
  - `images-module-11/N11.7-banque-lecture-seule.html` (claude)
  - `images-module-11/N11.7-banque-operations-a-affecter.html` (claude)
  - `images-module-11/N11.7-contre-passer-l-affectation.html` (claude)
  - `images-module-11/N11.7-remboursements-a-rapprocher.html` (claude)
  - `images-module-16/F16.12-affecter-mettre-en-attente.html` (claude)
  - `images-module-1c/images-module-11-N11.7-banque-lecture-seule.html` (copie de `images-module-11/N11.7-banque-lecture-seule.html`)
  - `images-module-1d/images-module-11-N11.7-banque-lecture-seule.html` (copie de `images-module-11/N11.7-banque-lecture-seule.html`)
  - `images-module-1d/images-module-23-E23.7-affecter-versement-du-prestataire-attente.html` (part)
  - `images-module-1d/images-module-23-E23.7-affecter-versement-du-prestataire-charge.html` (part)
  - `images-module-1d/images-module-23-E23.7-affecter-versement-du-prestataire-choix.html` (part)
  - `images-module-1d/images-module-23-E23.7-banque-versements-du-prestataire.html` (part)
  - `images-module-23/N23.10-banque-versement-du-compte-de-la-societe.html` (claude)
- Écran, sur chaque page qui porte le texte d’avant :
  - « 638,00 € au total, sur le compte 4674. » → « 638,00 € au total, sur le compte 4684. »
  - « 4674 Remboursements aux clients à rapprocher » → « 4684 Remboursements aux clients à rapprocher »
  - Retiré : « 4674 »
- Bande, à la fin de la bande de chaque page de la section, dans cet ordre :
  1. `<li><b>Changé</b> · « 4674 » → « 4684 » : un remboursement par chèque ou par virement crédite le compte 4684 « Remboursements aux clients à rapprocher » (comptabilite.md l. 62 et l. 68).</li>`

### W16e-2 · Pastille « Nouveau » d’un dépôt du client

- Pages :
  - `images-module-15/N15.2-nouvelle-demande-plusieurs-pieces.html` (cabinet)
  - `images-module-15/N15.2-nouvelle-demande-refus.html` (cabinet)
  - `images-module-15/N15.2-nouvelle-demande.html` (cabinet)
  - `images-module-15/R15.1-annuler-une-demande.html` (cabinet)
  - `images-module-15/R15.1-echanges-du-dossier.html` (cabinet)
  - `images-module-15/R15.1-echanges-gestionnaire-de-paie.html` (cabinet)
  - `images-module-15/R15.1-echanges-sans-paie.html` (cabinet)
  - `images-module-15/R15.1-joindre-des-fichiers.html` (cabinet)
  - `images-module-15/R15.1-nouveau-fil.html` (cabinet)
  - `images-module-15/R15.1-passer-en-paie.html` (cabinet)
  - `images-module-15/R15.1-redemander.html` (cabinet)
  - `images-module-20/F20.1-R15.1-joindre-des-fichiers-trop-lourd.html` (cabinet)
- Écran, sur chaque page :
  - HTML : `<span class="pastille pastille--accent"><span class="pastille__point"></span>Nouveau</span>` → `<span class="pastille pastille--attention"><span class="pastille__point"></span>Nouveau</span>`
- Bande, à la fin de la bande de chaque page de la section, dans cet ordre :
  1. `<li><b>Changé</b> · la pastille « Nouveau » d’un dépôt que le comptable n’a pas encore utilisé passe de la couleur d’accent à l’orange : un mot d’état a la couleur de son état, ici à traiter, comme « Non lu » ; « Utilisé » est vert (ecrans.md l. 65 ; etude-u/etats-et-couleurs.md).</li>`

### W16e-3 · Le dépôt retiré quitte la liste du comptable

- Pages :
  - `images-module-15/N15.2-nouvelle-demande-plusieurs-pieces.html` (cabinet)
  - `images-module-15/N15.2-nouvelle-demande-refus.html` (cabinet)
  - `images-module-15/N15.2-nouvelle-demande.html` (cabinet)
  - `images-module-15/R15.1-annuler-une-demande.html` (cabinet)
  - `images-module-15/R15.1-echanges-du-dossier.html` (cabinet)
  - `images-module-15/R15.1-echanges-gestionnaire-de-paie.html` (cabinet)
  - `images-module-15/R15.1-echanges-sans-paie.html` (cabinet)
  - `images-module-15/R15.1-joindre-des-fichiers.html` (cabinet)
  - `images-module-15/R15.1-nouveau-fil.html` (cabinet)
  - `images-module-15/R15.1-passer-en-paie.html` (cabinet)
  - `images-module-15/R15.1-redemander.html` (cabinet)
  - `images-module-20/F20.1-R15.1-joindre-des-fichiers-trop-lourd.html` (cabinet)
- Écran, sur chaque page :
  - Retiré : « Facture Brico du Parc » ; « Retiré par J. Morel le 30/11/2027 : il ne compte plus parmi les dépôts à traiter »
  - Consigne : dans « Dépôts du client », retire la ligne entière (son `<li>`) du dépôt « Facture Brico du Parc », pastille « Retiré » comprise ; les autres dépôts restent.
- Bande, à la fin, après la ligne de W16e-2 :
  1. `<li><b>Retiré</b> · le dépôt retiré « Facture Brico du Parc » de la liste « Dépôts du client » : un dépôt retiré quitte les listes et les nombres du comptable et ne reste que dans « Vos dépôts » de la société (echanges-cabinet-client.md l. 28).</li>`

### W16e-4 · Aide du code à 6 chiffres des pages à part

- Pages :
  - `images-module-1d/images-module-09-N9.4-contester-la-facture.html` (part)
  - `images-module-1d/images-module-09-N9.4-refuser-la-facture.html` (part)
  - `images-module-1d/images-module-10-E10.5-noter-une-echeance.html` (part)
  - `images-module-1d/images-module-13-E13.1-liaison-et-partage-code-de-double-authentification.html` (part)
  - `images-module-1d/images-module-13-E13.2-ajouter-une-personne.html` (part)
  - `images-module-1d/images-module-13-E13.2-declarer-un-autre-expert-comptable.html` (part)
  - `images-module-1d/images-module-13-E13.2-designer-un-autre-cabinet.html` (part)
  - `images-module-1d/images-module-13-E13.2-fin-du-lien.html` (part)
  - `images-module-1d/images-module-24-E24.5-fermer-un-etablissement-fenetre.html` (part)
  - `images-module-1d/images-module-24-E24.5-rouvrir-un-etablissement-fenetre.html` (part)
- Écran, sur chaque page qui porte le texte d’avant :
  - « Confirmez l’enregistrement avec le code à 6 chiffres. Sans double authentification, PILIQI demande votre mot de passe. » → « Confirmez l’enregistrement avec le code à 6 chiffres. »
  - « Confirmez avec le code à 6 chiffres. Sans double authentification, PILIQI demande votre mot de passe. » → « Confirmez avec le code à 6 chiffres. »
  - Retiré : « Sans double authentification, PILIQI demande votre mot de passe. »
- Bande, à la fin de la bande de chaque page de la section, dans cet ordre :
  1. `<li><b>Retiré</b> · « Sans double authentification, PILIQI demande votre mot de passe. » : aucune règle ne remplace le code par le mot de passe ; la double authentification est obligatoire pour le propriétaire, l’administrateur et tout compte d’un cabinet, et un geste qui l’exige se refuse sans elle avec « Ce geste demande la double authentification : activez-la. » (connexion-et-securite.md l. 33 et l. 45).</li>`

### W16e-5 · Le dépôt retiré quitte la liste du comptable (page de W15)

- Pages :
  - `images-module-15/R15.1-echanges-question-close-et-fil-clos.html` (cabinet)
- Écran :
  - Retiré : « Facture Brico du Parc » ; « Retiré par J. Morel le 30/11/2027 : il ne compte plus parmi les dépôts à traiter »
  - Consigne : dans « Dépôts du client », retire la ligne entière (son `<li>`) du dépôt « Facture Brico du Parc », pastille « Retiré » comprise ; les autres dépôts, et la question sur le ticket de Brico du Parc, restent.
- Bande, à la fin de la bande de chaque page de la section, dans cet ordre :
  1. `<li><b>Retiré</b> · le dépôt retiré « Facture Brico du Parc » de la liste « Dépôts du client » : un dépôt retiré quitte les listes et les nombres du comptable et ne reste que dans « Vos dépôts » de la société (echanges-cabinet-client.md l. 28).</li>`

- Captures, depuis EC, 12 noms au plus par appel :
  - `bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W16e images-module-11 N11.5-balance-ecart N11.5-balance-un-etablissement N11.5-balance N11.7-affecter-a-classer N11.7-affecter-parts-differentes N11.7-affecter-une-operation N11.7-banque-lecture-seule N11.7-banque-operations-a-affecter N11.7-contre-passer-l-affectation N11.7-remboursements-a-rapprocher`
  - `bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W16e images-module-15 N15.2-nouvelle-demande-plusieurs-pieces N15.2-nouvelle-demande-refus N15.2-nouvelle-demande R15.1-annuler-une-demande R15.1-echanges-du-dossier R15.1-echanges-gestionnaire-de-paie R15.1-echanges-question-close-et-fil-clos R15.1-echanges-sans-paie R15.1-joindre-des-fichiers R15.1-nouveau-fil R15.1-passer-en-paie R15.1-redemander`
  - `bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W16e images-module-16 F16.12-affecter-mettre-en-attente`
  - `bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W16e images-module-1c images-module-11-N11.7-banque-lecture-seule`
  - `bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W16e images-module-1d images-module-09-N9.4-contester-la-facture images-module-09-N9.4-refuser-la-facture images-module-10-E10.5-noter-une-echeance images-module-11-N11.7-banque-lecture-seule images-module-13-E13.1-liaison-et-partage-code-de-double-authentification images-module-13-E13.2-ajouter-une-personne images-module-13-E13.2-declarer-un-autre-expert-comptable images-module-13-E13.2-designer-un-autre-cabinet images-module-13-E13.2-fin-du-lien images-module-23-E23.7-affecter-versement-du-prestataire-attente images-module-23-E23.7-affecter-versement-du-prestataire-charge images-module-23-E23.7-affecter-versement-du-prestataire-choix`
  - `bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W16e images-module-1d images-module-23-E23.7-banque-versements-du-prestataire images-module-24-E24.5-fermer-un-etablissement-fenetre images-module-24-E24.5-rouvrir-un-etablissement-fenetre`
  - `bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W16e images-module-20 F20.1-R15.1-joindre-des-fichiers-trop-lourd`
  - `bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W16e images-module-23 N23.10-banque-versement-du-compte-de-la-societe`

---

## Lot W16f · Types de charge : location et entretien d’un véhicule de tourisme (listes)

La liste de PILIQI n’a plus de type « Véhicule de tourisme (achat, location, entretien) » : il devient « Location d’un véhicule de tourisme » (6135) et « Entretien d’un véhicule de tourisme » (6155) ; l’achat d’un véhicule utilisé au-delà de l’exercice se saisit sur une ligne cochée « Immobilisation » (charges-et-tva.md l. 32). Sur chaque fenêtre « Ajouter une charge », la liste des types change. Les grilles des charges (parties 14 et 17) sont dans W16g.

### W16f-1 · Liste des types de la fenêtre « Ajouter une charge »

- Pages :
  - `images-module-04/F4.12-charges-aide-du-fournisseur.html` (claude)
  - `images-module-10/C10.2-ajouter-une-charge-saint-martin-ht-et-taxe-de-la-piece.html` (claude)
  - `images-module-10/F10.13-ajouter-une-charge-autoliquidation.html` (claude)
  - `images-module-10/F10.8-ajouter-une-charge-taux.html` (claude)
  - `images-module-10/F10.9-ajouter-une-charge-nature-de-la-ligne.html` (claude)
  - `images-module-1d/images-module-04-E4.12-charges-fournisseur-de-la-societe.html` (part)
  - `images-module-1d/images-module-10-E10.1-ajouter-une-charge-article-283.html` (part)
  - `images-module-1d/images-module-10-E10.1-ajouter-une-charge-bien-union.html` (part)
  - `images-module-1d/images-module-10-E10.1-ajouter-une-charge-cadeau.html` (part)
  - `images-module-1d/images-module-10-E10.1-ajouter-une-charge-carburant.html` (part)
  - `images-module-1d/images-module-10-E10.1-ajouter-une-charge-debits-et-immobilisation.html` (part)
  - `images-module-1d/images-module-10-E10.1-ajouter-une-charge-hotel-en-deplacement.html` (part)
  - `images-module-1d/images-module-10-E10.1-ajouter-une-charge-ligne-mixte.html` (part)
  - `images-module-1d/images-module-10-E10.1-ajouter-une-charge-saint-martin.html` (part)
  - `images-module-1d/images-module-10-E10.1-ajouter-une-charge-service-hors-de-france.html` (part)
  - `images-module-1d/images-module-10-E10.1-ajouter-une-charge-sous-traitance.html` (part)
  - `images-module-1d/images-module-10-E10.2-ajouter-une-charge-etablissement.html` (part)
  - `images-module-20/F20.2-E10.1-ajouter-une-charge-carburant-pieces.html` (claude)
  - `images-module-20/F20.2-E10.2-ajouter-une-charge-etablissement-pieces.html` (claude)
  - `images-module-20/F20.2-E4.12-charges-fournisseur-de-la-societe-pieces.html` (claude)
  - `images-module-20b/F20b.1-C10.2-ajouter-une-charge-saint-martin-ht-et-taxe-de-la-piece-pieces.html` (claude)
  - `images-module-20b/F20b.1-E10.1-ajouter-une-charge-article-283-pieces.html` (claude)
  - `images-module-20b/F20b.1-E10.1-ajouter-une-charge-bien-union-pieces.html` (claude)
  - `images-module-20b/F20b.1-E10.1-ajouter-une-charge-cadeau-pieces.html` (claude)
  - `images-module-20b/F20b.1-E10.1-ajouter-une-charge-debits-et-immobilisation-pieces.html` (claude)
  - `images-module-20b/F20b.1-E10.1-ajouter-une-charge-hotel-en-deplacement-pieces.html` (claude)
  - `images-module-20b/F20b.1-E10.1-ajouter-une-charge-ligne-mixte-pieces.html` (claude)
  - `images-module-20b/F20b.1-E10.1-ajouter-une-charge-saint-martin-pieces.html` (claude)
  - `images-module-20b/F20b.1-E10.1-ajouter-une-charge-service-hors-de-france-pieces.html` (claude)
  - `images-module-20b/F20b.1-E10.1-ajouter-une-charge-sous-traitance-pieces.html` (claude)
  - `images-module-20b/F20b.1-F10.13-ajouter-une-charge-autoliquidation-pieces.html` (claude)
  - `images-module-20b/F20b.1-F10.8-ajouter-une-charge-taux-pieces.html` (claude)
  - `images-module-20b/F20b.1-F10.9-ajouter-une-charge-nature-de-la-ligne-pieces.html` (claude)
  - `images-module-20b/F20b.1-F4.12-charges-aide-du-fournisseur-pieces.html` (claude)
- Écran, sur chaque page :
  - HTML : `<option value="vehicule_tourisme">Véhicule de tourisme (achat, location, entretien)</option>` → `<option value="location_vehicule_tourisme">Location d’un véhicule de tourisme</option><option value="entretien_vehicule_tourisme">Entretien d’un véhicule de tourisme</option>`
  - Retiré : « Véhicule de tourisme (achat, location, entretien) »
- Bande, à la fin de la bande de chaque page de la section, dans cet ordre :
  1. `<li><b>Changé</b> · le type « Véhicule de tourisme (achat, location, entretien) » de la liste de PILIQI → deux types, « Location d’un véhicule de tourisme » (6135) et « Entretien d’un véhicule de tourisme » (6155) ; l’achat d’un véhicule se saisit sur une ligne cochée « Immobilisation » (charges-et-tva.md l. 32).</li>`

- Captures, depuis EC, 12 noms au plus par appel :
  - `bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W16f images-module-04 F4.12-charges-aide-du-fournisseur`
  - `bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W16f images-module-10 C10.2-ajouter-une-charge-saint-martin-ht-et-taxe-de-la-piece F10.13-ajouter-une-charge-autoliquidation F10.8-ajouter-une-charge-taux F10.9-ajouter-une-charge-nature-de-la-ligne`
  - `bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W16f images-module-1d images-module-04-E4.12-charges-fournisseur-de-la-societe images-module-10-E10.1-ajouter-une-charge-article-283 images-module-10-E10.1-ajouter-une-charge-bien-union images-module-10-E10.1-ajouter-une-charge-cadeau images-module-10-E10.1-ajouter-une-charge-carburant images-module-10-E10.1-ajouter-une-charge-debits-et-immobilisation images-module-10-E10.1-ajouter-une-charge-hotel-en-deplacement images-module-10-E10.1-ajouter-une-charge-ligne-mixte images-module-10-E10.1-ajouter-une-charge-saint-martin images-module-10-E10.1-ajouter-une-charge-service-hors-de-france images-module-10-E10.1-ajouter-une-charge-sous-traitance images-module-10-E10.2-ajouter-une-charge-etablissement`
  - `bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W16f images-module-20 F20.2-E10.1-ajouter-une-charge-carburant-pieces F20.2-E10.2-ajouter-une-charge-etablissement-pieces F20.2-E4.12-charges-fournisseur-de-la-societe-pieces`
  - `bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W16f images-module-20b F20b.1-C10.2-ajouter-une-charge-saint-martin-ht-et-taxe-de-la-piece-pieces F20b.1-E10.1-ajouter-une-charge-article-283-pieces F20b.1-E10.1-ajouter-une-charge-bien-union-pieces F20b.1-E10.1-ajouter-une-charge-cadeau-pieces F20b.1-E10.1-ajouter-une-charge-debits-et-immobilisation-pieces F20b.1-E10.1-ajouter-une-charge-hotel-en-deplacement-pieces F20b.1-E10.1-ajouter-une-charge-ligne-mixte-pieces F20b.1-E10.1-ajouter-une-charge-saint-martin-pieces F20b.1-E10.1-ajouter-une-charge-service-hors-de-france-pieces F20b.1-E10.1-ajouter-une-charge-sous-traitance-pieces F20b.1-F10.13-ajouter-une-charge-autoliquidation-pieces F20b.1-F10.8-ajouter-une-charge-taux-pieces`
  - `bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W16f images-module-20b F20b.1-F10.9-ajouter-une-charge-nature-de-la-ligne-pieces F20b.1-F4.12-charges-aide-du-fournisseur-pieces`

---

## Lot W16g · Travaux d’inventaire, état du stock à une date et grilles des charges

Trois corrections redessinées sur place : les travaux d’inventaire de la partie 11 (N11.9), comme W15d-2 et W15d-3 les ont dessinés sur leurs pages nouvelles ; la fenêtre « État du stock à une date » de la page à part E5.12 ; la ligne du véhicule de tourisme des grilles des charges (parties 14 et 17), qui devient deux lignes. La page `images-module-11/N11.9-valider-une-charge-constatee-d-avance.html` montre à sa place la saisie à la main de cette charge (W16g-8). Le lot donne aussi, en bande seule, les renvois aux règles de la bande de R13.3 (W16g-6), et corrige le compte 4684 et la ligne des charges constatées d’avance dans la galerie de la partie 11 (W16g-7).

### W16g-1 · Travaux d’inventaire, avec leurs gestes

- Pages :
  - `images-module-11/N11.9-ajouter-un-travail.html` (claude)
  - `images-module-11/N11.9-travaux-d-inventaire.html` (claude)
  - `images-module-11/N11.9-valider-le-stock.html` (claude)
  - `images-module-11/N11.9-valider-une-charge-constatee-d-avance.html` (claude)
- Écran, sur chaque page (la ligne du stock de Vincennes · Château, celle de la charge constatée d’avance et celle des dotations se remplacent chacune en entier) :
  - HTML : `<div class="bulle-i__texte" role="note">Chaque écriture d’inventaire est datée du dernier jour de l’exercice et, hors l’écriture du stock, s’extourne d’elle-même au premier jour de l’exercice suivant.</div>` → `<div class="bulle-i__texte" role="note">Chaque écriture d’inventaire est datée du dernier jour de l’exercice.</div>`
  - « Chaque écriture d’inventaire est datée du dernier jour de l’exercice et, hors l’écriture du stock, s’extourne d’elle-même au premier jour de l’exercice suivant. » → « Chaque écriture d’inventaire est datée du dernier jour de l’exercice. »
  - HTML : `<tr class=""><td class="" data-l="Travail"><span class="apercu__cell"><b>Stock de marchandises · Vincennes · Château</b><span class="apercu__raison">Comptes 37, 6037 · État du stock au 31/12/2027 · Vincennes · Château</span></span></td><td class="num" data-l="Montant proposé"><span class="apercu__cell">45 570,00 €<span class="apercu__raison">variation + 2 370,00 €</span></span></td><td class="" data-l="État"><span class="pastille pastille--attention pastille--petite"><span class="pastille__point"></span>À faire</span></td><td class="" data-l="Gestes"><a class="bouton bouton--secondaire" href="#"><svg class="i" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m4.5 12.75 6 6 9-13.5"/></svg>Valider</a><details class="menu-gestes"><summary class="menu-gestes__bouton" aria-label="Autres gestes" aria-haspopup="menu"><svg class="i" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5.5 12h.01M12 12h.01M18.5 12h.01" stroke-width="3.2"/></svg></summary><div class="menu-gestes__liste" role="menu"><button type="button" class="menu-gestes__geste" role="menuitem"><svg class="i" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 18 18 6M6 6l12 12"/></svg>Sans objet</button></div></details></td></tr>` → `<tr class=""><td class="" data-l="Travail"><span class="apercu__cell"><b>Stock de marchandises · Vincennes · Château</b><span class="apercu__raison">Comptes 37, 6037 · État du stock au 31/12/2027 · Vincennes · Château</span></span></td><td class="num" data-l="Montant proposé"><span class="apercu__cell">45 570,00 €<span class="apercu__raison">variation + 2 370,00 €</span></span></td><td class="" data-l="État"><span class="pastille pastille--attention pastille--petite"><span class="pastille__point"></span>À faire</span></td><td class="" data-l="Gestes"><a class="bouton bouton--secondaire" href="#"><svg class="i" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m4.5 12.75 6 6 9-13.5"/></svg>Valider</a></td></tr>`
  - HTML : `<tr class=""><td class="" data-l="Travail"><span class="apercu__cell"><b>Charge constatée d’avance · logiciel de sauvegarde</b><span class="apercu__raison">Comptes 486 · Facture du 06/12/2027 · 12 mois</span></span></td><td class="num" data-l="Montant proposé">1 336,00 €</td><td class="" data-l="État"><span class="pastille pastille--attention pastille--petite"><span class="pastille__point"></span>À faire</span></td><td class="" data-l="Gestes"><a class="bouton bouton--secondaire" href="#"><svg class="i" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m4.5 12.75 6 6 9-13.5"/></svg>Valider</a><details class="menu-gestes"><summary class="menu-gestes__bouton" aria-label="Autres gestes" aria-haspopup="menu"><svg class="i" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5.5 12h.01M12 12h.01M18.5 12h.01" stroke-width="3.2"/></svg></summary><div class="menu-gestes__liste" role="menu"><button type="button" class="menu-gestes__geste" role="menuitem"><svg class="i" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 18 18 6M6 6l12 12"/></svg>Sans objet</button></div></details></td></tr>` → `<tr class=""><td class="" data-l="Travail"><span class="apercu__cell"><b>Charges constatées d’avance</b><span class="apercu__raison">Comptes 486 · Se saisissent à la main : PILIQI n’en calcule aucune.</span></span></td><td class="num" data-l="Montant proposé"><span class="gris">–</span></td><td class="" data-l="État"><span class="pastille pastille--attention pastille--petite"><span class="pastille__point"></span>À faire</span></td><td class="" data-l="Gestes"><details class="menu-gestes"><summary class="menu-gestes__bouton" aria-label="Autres gestes" aria-haspopup="menu"><svg class="i" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5.5 12h.01M12 12h.01M18.5 12h.01" stroke-width="3.2"/></svg></summary><div class="menu-gestes__liste" role="menu"><button type="button" class="menu-gestes__geste" role="menuitem"><svg class="i" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 18 18 6M6 6l12 12"/></svg>Sans objet</button></div></details></td></tr>`
  - HTML : `<tr class=""><td class="" data-l="Travail"><span class="apercu__cell"><b>Dotations aux amortissements de 2027</b><span class="apercu__raison">Comptes 681 · Tableau des immobilisations de 2027</span></span></td><td class="num" data-l="Montant proposé">11 162,42 €</td><td class="" data-l="État"><span class="pastille pastille--attention pastille--petite"><span class="pastille__point"></span>À faire</span></td><td class="" data-l="Gestes"><a class="bouton bouton--secondaire" href="#"><svg class="i" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m4.5 12.75 6 6 9-13.5"/></svg>Valider</a><details class="menu-gestes"><summary class="menu-gestes__bouton" aria-label="Autres gestes" aria-haspopup="menu"><svg class="i" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5.5 12h.01M12 12h.01M18.5 12h.01" stroke-width="3.2"/></svg></summary><div class="menu-gestes__liste" role="menu"><button type="button" class="menu-gestes__geste" role="menuitem"><svg class="i" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 18 18 6M6 6l12 12"/></svg>Sans objet</button></div></details></td></tr>` → `<tr class=""><td class="" data-l="Travail"><span class="apercu__cell"><b>Dotations aux amortissements de 2027</b><span class="apercu__raison">Comptes 681 · Tableau des immobilisations de 2027</span></span></td><td class="num" data-l="Montant proposé">11 162,42 €</td><td class="" data-l="État"><span class="pastille pastille--attention pastille--petite"><span class="pastille__point"></span>À faire</span></td><td class="" data-l="Gestes"><a class="bouton bouton--secondaire" href="#"><svg class="i" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m4.5 12.75 6 6 9-13.5"/></svg>Valider</a></td></tr>`
  - « Charge constatée d’avance · logiciel de sauvegarde » → « Charges constatées d’avance »
  - « Comptes 486 · Facture du 06/12/2027 · 12 mois » → « Comptes 486 · Se saisissent à la main : PILIQI n’en calcule aucune. »
  - Retiré : « 1 336,00 € »
- Bande, à la fin de la bande de chaque page de la section, dans cet ordre :
  1. `<li><b>Changé</b> · la bulle des écritures d’inventaire ne dit plus qu’elles s’extournent d’elles-mêmes au premier jour de l’exercice suivant : aucune règle ne le prévoit, et l’écriture du stock ne s’extourne jamais (comptabilite-cloture-banque-et-tresorerie.md l. 31).</li>`
  2. `<li><b>Retiré</b> · « Sans objet » sur l’écriture du stock de Vincennes · Château et sur les dotations aux amortissements : elles se valident ou se corrigent, jamais « Sans objet » (comptabilite-cloture-banque-et-tresorerie.md l. 30).</li>`
  3. `<li><b>Changé</b> · la ligne « Charge constatée d’avance · logiciel de sauvegarde », 1 336,00 € proposés, avec « Valider » → « Charges constatées d’avance », sans montant : PILIQI n’en calcule aucune, elles se saisissent à la main en écritures d’inventaire ; « Sans objet », avec son motif, leur reste (comptabilite-cloture-banque-et-tresorerie.md l. 30 et l. 33).</li>`

### W16g-2 · Travaux d’inventaire, en lecture seule

- Pages :
  - `images-module-11/N11.9-lecture-seule.html` (claude)
  - `images-module-1c/images-module-11-N11.9-lecture-seule.html` (copie de `images-module-11/N11.9-lecture-seule.html`)
  - `images-module-1d/images-module-11-N11.9-lecture-seule.html` (copie de `images-module-11/N11.9-lecture-seule.html`)
- Écran, sur chaque page :
  - HTML : `<div class="bulle-i__texte" role="note">Chaque écriture d’inventaire est datée du dernier jour de l’exercice et, hors l’écriture du stock, s’extourne d’elle-même au premier jour de l’exercice suivant.</div>` → `<div class="bulle-i__texte" role="note">Chaque écriture d’inventaire est datée du dernier jour de l’exercice.</div>`
  - « Chaque écriture d’inventaire est datée du dernier jour de l’exercice et, hors l’écriture du stock, s’extourne d’elle-même au premier jour de l’exercice suivant. » → « Chaque écriture d’inventaire est datée du dernier jour de l’exercice. »
  - HTML : `<b>Charge constatée d’avance · logiciel de sauvegarde</b><span class="apercu__raison">Comptes 486 · Facture du 06/12/2027 · 12 mois</span></span></td><td class="num" data-l="Montant proposé">1 336,00 €</td>` → `<b>Charges constatées d’avance</b><span class="apercu__raison">Comptes 486 · Se saisissent à la main : PILIQI n’en calcule aucune.</span></span></td><td class="num" data-l="Montant proposé"><span class="gris">–</span></td>`
  - « Charge constatée d’avance · logiciel de sauvegarde » → « Charges constatées d’avance »
  - « Comptes 486 · Facture du 06/12/2027 · 12 mois » → « Comptes 486 · Se saisissent à la main : PILIQI n’en calcule aucune. »
  - Retiré : « 1 336,00 € »
- Bande, à la fin de la bande de chaque page de la section, dans cet ordre :
  1. `<li><b>Changé</b> · la bulle des écritures d’inventaire ne dit plus qu’elles s’extournent d’elles-mêmes au premier jour de l’exercice suivant : aucune règle ne le prévoit, et l’écriture du stock ne s’extourne jamais (comptabilite-cloture-banque-et-tresorerie.md l. 31).</li>`
  2. `<li><b>Changé</b> · la ligne « Charge constatée d’avance · logiciel de sauvegarde », 1 336,00 € proposés → « Charges constatées d’avance », sans montant : PILIQI n’en calcule aucune, elles se saisissent à la main en écritures d’inventaire (comptabilite-cloture-banque-et-tresorerie.md l. 30 et l. 33).</li>`

### W16g-3 · Travaux d’inventaire, tous validés

- Pages :
  - `images-module-11/N11.9-tout-valide.html` (claude)
- Écran :
  - HTML : `<div class="bulle-i__texte" role="note">Chaque écriture d’inventaire est datée du dernier jour de l’exercice et, hors l’écriture du stock, s’extourne d’elle-même au premier jour de l’exercice suivant.</div>` → `<div class="bulle-i__texte" role="note">Chaque écriture d’inventaire est datée du dernier jour de l’exercice.</div>`
  - « Chaque écriture d’inventaire est datée du dernier jour de l’exercice et, hors l’écriture du stock, s’extourne d’elle-même au premier jour de l’exercice suivant. » → « Chaque écriture d’inventaire est datée du dernier jour de l’exercice. »
  - Consigne : la ligne « Charge constatée d’avance · logiciel de sauvegarde », « Validé », reste : une écriture saisie à la main et validée.
- Bande, à la fin de la bande de chaque page de la section, dans cet ordre :
  1. `<li><b>Changé</b> · la bulle des écritures d’inventaire ne dit plus qu’elles s’extournent d’elles-mêmes au premier jour de l’exercice suivant : aucune règle ne le prévoit, et l’écriture du stock ne s’extourne jamais (comptabilite-cloture-banque-et-tresorerie.md l. 31).</li>`

### W16g-4 · Fenêtre « État du stock à une date »

- Pages :
  - `images-module-1d/images-module-05-E5.12-telecharger-etat-du-stock.html` (part)
- Écran :
  - HTML : `<option selected="">PDF</option><option>CSV</option>` → `<option selected="">PDF</option><option>Excel</option>`
  - HTML : `<input aria-describedby="e-date-aide" class="champ__saisie" id="e-date" name="e-date" type="text" value="03/12/2027"/>` → `<input aria-describedby="e-date-aide" class="champ__saisie" id="e-date" name="e-date" type="text" value="31/12/2026"/>`
  - HTML : `<p class="champ__aide" id="e-date-aide">Un jour passé ou aujourd’hui ; pas une date à venir.</p>` → `<p class="champ__aide" id="e-date-aide">PILIQI propose la fin du dernier exercice, le 31/12/2026. Un jour passé ou aujourd’hui ; jamais une date à venir.</p>`
  - « Un jour passé ou aujourd’hui ; pas une date à venir. » → « PILIQI propose la fin du dernier exercice, le 31/12/2026. Un jour passé ou aujourd’hui ; jamais une date à venir. »
  - Ajout : « Excel »
- Bande, à la fin de la bande de chaque page de la section, dans cet ordre :
  1. `<li><b>Changé</b> · la fenêtre « État du stock à une date » donne le PDF ou l’Excel, et non le CSV, et propose la fin du dernier exercice, le 31/12/2026 (exercice 2026 de SAS Mobile Express, dont le FEC est importé), au lieu du jour même ; jamais une date à venir (achats-et-stock.md l. 83).</li>`

### W16g-5 · Grilles des charges : location et entretien d’un véhicule de tourisme

- Pages :
  - `images-module-14/F14.10-tva-du-mois-votre-tableau-de-bord.html` (claude)
  - `images-module-14/F14.9-types-de-charge-montres-au-comptable.html` (claude)
  - `images-module-17/F17.12-E14.1-charges-expert-comptable.html` (claude)
  - `images-module-17/F17.12-F14.10-tva-du-mois-votre-tableau-de-bord.html` (claude)
  - `images-module-17/F17.12-F14.9-types-de-charge-montres-au-comptable.html` (claude)
  - `images-module-1d/images-module-14-E14.1-charges-expert-comptable.html` (part)
  - `images-module-1d/images-module-14-F14.10-tva-du-mois-votre-tableau-de-bord.html` (copie de `images-module-14/F14.10-tva-du-mois-votre-tableau-de-bord.html`)
  - `images-module-1d/images-module-14-F14.9-types-de-charge-montres-au-comptable.html` (copie de `images-module-14/F14.9-types-de-charge-montres-au-comptable.html`)
  - `images-module-1d/images-module-17-F17.12-E14.1-charges-expert-comptable.html` (copie de `images-module-17/F17.12-E14.1-charges-expert-comptable.html`)
  - `images-module-1d/images-module-17-F17.12-F14.10-tva-du-mois-votre-tableau-de-bord.html` (copie de `images-module-17/F17.12-F14.10-tva-du-mois-votre-tableau-de-bord.html`)
  - `images-module-1d/images-module-17-F17.12-F14.9-types-de-charge-montres-au-comptable.html` (copie de `images-module-17/F17.12-F14.9-types-de-charge-montres-au-comptable.html`)
- Écran, sur chaque page (la ligne `<tr data-type-de-charge="vehicule_tourisme">` se remplace en entier par les deux lignes données, et la ligne de la charge à valider de novembre change de type) :
  - HTML : `<tr data-type-de-charge="vehicule_tourisme"><td class="tl">Véhicule de tourisme (achat, location, entretien)</td><td><button aria-label="Véhicule de tourisme (achat, location, entretien), janvier 2027 : rien de saisi, ajouter une charge" class="piliqi-charges__rien piliqi-charges__rien--ajout" data-a="chadd" data-d="0655" data-m="soc" data-ty="vehicule_tourisme" data-ym="2027-01" title="Rien de saisi : ajouter une charge véhicule de tourisme (achat, location, entretien), janvier 2027" type="button">·</button></td><td><button aria-label="Véhicule de tourisme (achat, location, entretien), février 2027 : rien de saisi, ajouter une charge" class="piliqi-charges__rien piliqi-charges__rien--ajout" data-a="chadd" data-d="0655" data-m="soc" data-ty="vehicule_tourisme" data-ym="2027-02" title="Rien de saisi : ajouter une charge véhicule de tourisme (achat, location, entretien), février 2027" type="button">·</button></td><td><button aria-label="Véhicule de tourisme (achat, location, entretien), mars 2027 : rien de saisi, ajouter une charge" class="piliqi-charges__rien piliqi-charges__rien--ajout" data-a="chadd" data-d="0655" data-m="soc" data-ty="vehicule_tourisme" data-ym="2027-03" title="Rien de saisi : ajouter une charge véhicule de tourisme (achat, location, entretien), mars 2027" type="button">·</button></td><td><button aria-label="Véhicule de tourisme (achat, location, entretien), avril 2027 : rien de saisi, ajouter une charge" class="piliqi-charges__rien piliqi-charges__rien--ajout" data-a="chadd" data-d="0655" data-m="soc" data-ty="vehicule_tourisme" data-ym="2027-04" title="Rien de saisi : ajouter une charge véhicule de tourisme (achat, location, entretien), avril 2027" type="button">·</button></td><td><button aria-label="Véhicule de tourisme (achat, location, entretien), mai 2027 : rien de saisi, ajouter une charge" class="piliqi-charges__rien piliqi-charges__rien--ajout" data-a="chadd" data-d="0655" data-m="soc" data-ty="vehicule_tourisme" data-ym="2027-05" title="Rien de saisi : ajouter une charge véhicule de tourisme (achat, location, entretien), mai 2027" type="button">·</button></td><td><button aria-label="Véhicule de tourisme (achat, location, entretien), juin 2027 : rien de saisi, ajouter une charge" class="piliqi-charges__rien piliqi-charges__rien--ajout" data-a="chadd" data-d="0655" data-m="soc" data-ty="vehicule_tourisme" data-ym="2027-06" title="Rien de saisi : ajouter une charge véhicule de tourisme (achat, location, entretien), juin 2027" type="button">·</button></td><td><button aria-label="Véhicule de tourisme (achat, location, entretien), juillet 2027 : rien de saisi, ajouter une charge" class="piliqi-charges__rien piliqi-charges__rien--ajout" data-a="chadd" data-d="0655" data-m="soc" data-ty="vehicule_tourisme" data-ym="2027-07" title="Rien de saisi : ajouter une charge véhicule de tourisme (achat, location, entretien), juillet 2027" type="button">·</button></td><td><button aria-label="Véhicule de tourisme (achat, location, entretien), août 2027 : rien de saisi, ajouter une charge" class="piliqi-charges__rien piliqi-charges__rien--ajout" data-a="chadd" data-d="0655" data-m="soc" data-ty="vehicule_tourisme" data-ym="2027-08" title="Rien de saisi : ajouter une charge véhicule de tourisme (achat, location, entretien), août 2027" type="button">·</button></td><td><button aria-label="Véhicule de tourisme (achat, location, entretien), septembre 2027 : rien de saisi, ajouter une charge" class="piliqi-charges__rien piliqi-charges__rien--ajout" data-a="chadd" data-d="0655" data-m="soc" data-ty="vehicule_tourisme" data-ym="2027-09" title="Rien de saisi : ajouter une charge véhicule de tourisme (achat, location, entretien), septembre 2027" type="button">·</button></td><td><button aria-label="Véhicule de tourisme (achat, location, entretien), octobre 2027 : rien de saisi, ajouter une charge" class="piliqi-charges__rien piliqi-charges__rien--ajout" data-a="chadd" data-d="0655" data-m="soc" data-ty="vehicule_tourisme" data-ym="2027-10" title="Rien de saisi : ajouter une charge véhicule de tourisme (achat, location, entretien), octobre 2027" type="button">·</button></td><td><button aria-label="Véhicule de tourisme (achat, location, entretien), novembre 2027 : À valider" class="piliqi-charges__case piliqi-charges__case--a_valider" data-a="chcase" data-case="a_valider" data-d="0655" data-m="soc" data-ty="vehicule_tourisme" data-ym="2027-11" title="À valider" type="button">!</button></td><td><button aria-label="Véhicule de tourisme (achat, location, entretien), décembre 2027 : rien de saisi, ajouter une charge" class="piliqi-charges__rien piliqi-charges__rien--ajout" data-a="chadd" data-d="0655" data-m="soc" data-ty="vehicule_tourisme" data-ym="2027-12" title="Rien de saisi : ajouter une charge véhicule de tourisme (achat, location, entretien), décembre 2027" type="button">·</button></td></tr>` → `<tr data-type-de-charge="location_vehicule_tourisme"><td class="tl">Location d’un véhicule de tourisme</td><td><button aria-label="Location d’un véhicule de tourisme, janvier 2027 : rien de saisi, ajouter une charge" class="piliqi-charges__rien piliqi-charges__rien--ajout" data-a="chadd" data-d="0655" data-m="soc" data-ty="location_vehicule_tourisme" data-ym="2027-01" title="Rien de saisi : ajouter une charge location d’un véhicule de tourisme, janvier 2027" type="button">·</button></td><td><button aria-label="Location d’un véhicule de tourisme, février 2027 : rien de saisi, ajouter une charge" class="piliqi-charges__rien piliqi-charges__rien--ajout" data-a="chadd" data-d="0655" data-m="soc" data-ty="location_vehicule_tourisme" data-ym="2027-02" title="Rien de saisi : ajouter une charge location d’un véhicule de tourisme, février 2027" type="button">·</button></td><td><button aria-label="Location d’un véhicule de tourisme, mars 2027 : rien de saisi, ajouter une charge" class="piliqi-charges__rien piliqi-charges__rien--ajout" data-a="chadd" data-d="0655" data-m="soc" data-ty="location_vehicule_tourisme" data-ym="2027-03" title="Rien de saisi : ajouter une charge location d’un véhicule de tourisme, mars 2027" type="button">·</button></td><td><button aria-label="Location d’un véhicule de tourisme, avril 2027 : rien de saisi, ajouter une charge" class="piliqi-charges__rien piliqi-charges__rien--ajout" data-a="chadd" data-d="0655" data-m="soc" data-ty="location_vehicule_tourisme" data-ym="2027-04" title="Rien de saisi : ajouter une charge location d’un véhicule de tourisme, avril 2027" type="button">·</button></td><td><button aria-label="Location d’un véhicule de tourisme, mai 2027 : rien de saisi, ajouter une charge" class="piliqi-charges__rien piliqi-charges__rien--ajout" data-a="chadd" data-d="0655" data-m="soc" data-ty="location_vehicule_tourisme" data-ym="2027-05" title="Rien de saisi : ajouter une charge location d’un véhicule de tourisme, mai 2027" type="button">·</button></td><td><button aria-label="Location d’un véhicule de tourisme, juin 2027 : rien de saisi, ajouter une charge" class="piliqi-charges__rien piliqi-charges__rien--ajout" data-a="chadd" data-d="0655" data-m="soc" data-ty="location_vehicule_tourisme" data-ym="2027-06" title="Rien de saisi : ajouter une charge location d’un véhicule de tourisme, juin 2027" type="button">·</button></td><td><button aria-label="Location d’un véhicule de tourisme, juillet 2027 : rien de saisi, ajouter une charge" class="piliqi-charges__rien piliqi-charges__rien--ajout" data-a="chadd" data-d="0655" data-m="soc" data-ty="location_vehicule_tourisme" data-ym="2027-07" title="Rien de saisi : ajouter une charge location d’un véhicule de tourisme, juillet 2027" type="button">·</button></td><td><button aria-label="Location d’un véhicule de tourisme, août 2027 : rien de saisi, ajouter une charge" class="piliqi-charges__rien piliqi-charges__rien--ajout" data-a="chadd" data-d="0655" data-m="soc" data-ty="location_vehicule_tourisme" data-ym="2027-08" title="Rien de saisi : ajouter une charge location d’un véhicule de tourisme, août 2027" type="button">·</button></td><td><button aria-label="Location d’un véhicule de tourisme, septembre 2027 : rien de saisi, ajouter une charge" class="piliqi-charges__rien piliqi-charges__rien--ajout" data-a="chadd" data-d="0655" data-m="soc" data-ty="location_vehicule_tourisme" data-ym="2027-09" title="Rien de saisi : ajouter une charge location d’un véhicule de tourisme, septembre 2027" type="button">·</button></td><td><button aria-label="Location d’un véhicule de tourisme, octobre 2027 : rien de saisi, ajouter une charge" class="piliqi-charges__rien piliqi-charges__rien--ajout" data-a="chadd" data-d="0655" data-m="soc" data-ty="location_vehicule_tourisme" data-ym="2027-10" title="Rien de saisi : ajouter une charge location d’un véhicule de tourisme, octobre 2027" type="button">·</button></td><td><button aria-label="Location d’un véhicule de tourisme, novembre 2027 : rien de saisi, ajouter une charge" class="piliqi-charges__rien piliqi-charges__rien--ajout" data-a="chadd" data-d="0655" data-m="soc" data-ty="location_vehicule_tourisme" data-ym="2027-11" title="Rien de saisi : ajouter une charge location d’un véhicule de tourisme, novembre 2027" type="button">·</button></td><td><button aria-label="Location d’un véhicule de tourisme, décembre 2027 : rien de saisi, ajouter une charge" class="piliqi-charges__rien piliqi-charges__rien--ajout" data-a="chadd" data-d="0655" data-m="soc" data-ty="location_vehicule_tourisme" data-ym="2027-12" title="Rien de saisi : ajouter une charge location d’un véhicule de tourisme, décembre 2027" type="button">·</button></td></tr><tr data-type-de-charge="entretien_vehicule_tourisme"><td class="tl">Entretien d’un véhicule de tourisme</td><td><button aria-label="Entretien d’un véhicule de tourisme, janvier 2027 : rien de saisi, ajouter une charge" class="piliqi-charges__rien piliqi-charges__rien--ajout" data-a="chadd" data-d="0655" data-m="soc" data-ty="entretien_vehicule_tourisme" data-ym="2027-01" title="Rien de saisi : ajouter une charge entretien d’un véhicule de tourisme, janvier 2027" type="button">·</button></td><td><button aria-label="Entretien d’un véhicule de tourisme, février 2027 : rien de saisi, ajouter une charge" class="piliqi-charges__rien piliqi-charges__rien--ajout" data-a="chadd" data-d="0655" data-m="soc" data-ty="entretien_vehicule_tourisme" data-ym="2027-02" title="Rien de saisi : ajouter une charge entretien d’un véhicule de tourisme, février 2027" type="button">·</button></td><td><button aria-label="Entretien d’un véhicule de tourisme, mars 2027 : rien de saisi, ajouter une charge" class="piliqi-charges__rien piliqi-charges__rien--ajout" data-a="chadd" data-d="0655" data-m="soc" data-ty="entretien_vehicule_tourisme" data-ym="2027-03" title="Rien de saisi : ajouter une charge entretien d’un véhicule de tourisme, mars 2027" type="button">·</button></td><td><button aria-label="Entretien d’un véhicule de tourisme, avril 2027 : rien de saisi, ajouter une charge" class="piliqi-charges__rien piliqi-charges__rien--ajout" data-a="chadd" data-d="0655" data-m="soc" data-ty="entretien_vehicule_tourisme" data-ym="2027-04" title="Rien de saisi : ajouter une charge entretien d’un véhicule de tourisme, avril 2027" type="button">·</button></td><td><button aria-label="Entretien d’un véhicule de tourisme, mai 2027 : rien de saisi, ajouter une charge" class="piliqi-charges__rien piliqi-charges__rien--ajout" data-a="chadd" data-d="0655" data-m="soc" data-ty="entretien_vehicule_tourisme" data-ym="2027-05" title="Rien de saisi : ajouter une charge entretien d’un véhicule de tourisme, mai 2027" type="button">·</button></td><td><button aria-label="Entretien d’un véhicule de tourisme, juin 2027 : rien de saisi, ajouter une charge" class="piliqi-charges__rien piliqi-charges__rien--ajout" data-a="chadd" data-d="0655" data-m="soc" data-ty="entretien_vehicule_tourisme" data-ym="2027-06" title="Rien de saisi : ajouter une charge entretien d’un véhicule de tourisme, juin 2027" type="button">·</button></td><td><button aria-label="Entretien d’un véhicule de tourisme, juillet 2027 : rien de saisi, ajouter une charge" class="piliqi-charges__rien piliqi-charges__rien--ajout" data-a="chadd" data-d="0655" data-m="soc" data-ty="entretien_vehicule_tourisme" data-ym="2027-07" title="Rien de saisi : ajouter une charge entretien d’un véhicule de tourisme, juillet 2027" type="button">·</button></td><td><button aria-label="Entretien d’un véhicule de tourisme, août 2027 : rien de saisi, ajouter une charge" class="piliqi-charges__rien piliqi-charges__rien--ajout" data-a="chadd" data-d="0655" data-m="soc" data-ty="entretien_vehicule_tourisme" data-ym="2027-08" title="Rien de saisi : ajouter une charge entretien d’un véhicule de tourisme, août 2027" type="button">·</button></td><td><button aria-label="Entretien d’un véhicule de tourisme, septembre 2027 : rien de saisi, ajouter une charge" class="piliqi-charges__rien piliqi-charges__rien--ajout" data-a="chadd" data-d="0655" data-m="soc" data-ty="entretien_vehicule_tourisme" data-ym="2027-09" title="Rien de saisi : ajouter une charge entretien d’un véhicule de tourisme, septembre 2027" type="button">·</button></td><td><button aria-label="Entretien d’un véhicule de tourisme, octobre 2027 : rien de saisi, ajouter une charge" class="piliqi-charges__rien piliqi-charges__rien--ajout" data-a="chadd" data-d="0655" data-m="soc" data-ty="entretien_vehicule_tourisme" data-ym="2027-10" title="Rien de saisi : ajouter une charge entretien d’un véhicule de tourisme, octobre 2027" type="button">·</button></td><td><button aria-label="Entretien d’un véhicule de tourisme, novembre 2027 : À valider" class="piliqi-charges__case piliqi-charges__case--a_valider" data-a="chcase" data-case="a_valider" data-d="0655" data-m="soc" data-ty="entretien_vehicule_tourisme" data-ym="2027-11" title="À valider" type="button">!</button></td><td><button aria-label="Entretien d’un véhicule de tourisme, décembre 2027 : rien de saisi, ajouter une charge" class="piliqi-charges__rien piliqi-charges__rien--ajout" data-a="chadd" data-d="0655" data-m="soc" data-ty="entretien_vehicule_tourisme" data-ym="2027-12" title="Rien de saisi : ajouter une charge entretien d’un véhicule de tourisme, décembre 2027" type="button">·</button></td></tr>`
  - HTML : `<b>Véhicule de tourisme (achat, location, entretien)</b><small>Pièce du 25/11/2027</small>` → `<b>Entretien d’un véhicule de tourisme</b><small>Pièce du 25/11/2027</small>`
  - HTML retiré : `data-ty="vehicule_tourisme"`
  - Retiré : « Véhicule de tourisme (achat, location, entretien) »
  - Ajout : « Location d’un véhicule de tourisme »
  - Ajout : « Entretien d’un véhicule de tourisme »
- Bande, à la fin de la bande de chaque page de la section, dans cet ordre :
  1. `<li><b>Changé</b> · la ligne « Véhicule de tourisme (achat, location, entretien) » de la grille → deux lignes, « Location d’un véhicule de tourisme » (6135), sans rien de saisi, et « Entretien d’un véhicule de tourisme » (6155), qui garde la charge à valider de novembre, pièce du 25/11/2027 ; l’achat d’un véhicule se saisit sur une ligne cochée « Immobilisation » (charges-et-tva.md l. 32).</li>`

### W16g-6 · Renvois aux règles de la bande de R13.3

- Pages :
  - `images-module-13/R13.3-dossiers-proprietaire.html` (cabinet, bande seule)
  - `images-module-26b/F26.22-R13.3-dossiers-proprietaire.html` (copie de `images-module-13/R13.3-dossiers-proprietaire.html`, bande seule)
- Écran :
  - Consigne : rien ne change à l’écran ; seule la bande reçoit sa ligne ; la copie se fait par `copies_w16.py`.
- Bande, à la fin de la bande de chaque page de la section, dans cet ordre :
  1. `<li><b>Changé</b> · renvois aux règles de cette bande, relus le 20/12/2026 : « equipe-du-cabinet.md l. 57 » se lit l. 61 ; « cabinets.md l. 70 et equipe-du-cabinet.md l. 56 » se lit cabinets.md l. 44 et equipe-du-cabinet.md l. 60 ; « cabinets.md l. 24 » (ni chiffres clés ni graphiques) se lit cabinet-hors-des-etablissements.md l. 22 ; « cabinets.md l. 70 à 72 » se lit cabinets.md l. 43 à 46 et l. 96 ; « cabinets.md l. 72 » (Close) se lit cabinets.md l. 46 ; « equipe-du-cabinet.md l. 59 » se lit l. 63 ; « tableau-de-bord.md l. 31 » se lit cabinets.md l. 40 ; « nouveau-piliqi.md l. 34 » se lit l. 35 ; « comptabilite.md l. 16 » se lit l. 17 ; rien ne change à l’écran.</li>`

### W16g-7 · Galerie de la partie 11 : compte 4684 et travaux d’inventaire

- Galerie : `images-module-11/index.html`
- Écran :
  - « (compte 4674) » → « (compte 4684) »
  - « la charge constatée d’avance, les dotations aux amortissements » → « les charges constatées d’avance, saisies à la main, les dotations aux amortissements »
  - Consigne : seules les phrases des cartes `N11.7-remboursements-a-rapprocher` et `N11.9-travaux-d-inventaire` changent ; ni image, ni bande ; aucune autre galerie ne change.

### W16g-8 · Charge constatée d’avance saisie à la main

- Pages :
  - `images-module-11/N11.9-valider-une-charge-constatee-d-avance.html` (claude)
- Écran :
  - « Valider le travail » → « Ajouter un travail »
  - Retiré : « Facture du 06/12/2027 · 12 mois »
  - Ajout : « Une charge constatée d’avance se saisit à la main : PILIQI n’en calcule aucune. »
  - Ajout : « Ajouter le travail »
  - Consigne : la page des travaux d’inventaire de dessous reçoit seulement les corrections de W16g-1. La fenêtre « Valider le travail » est remplacée en entier par la fenêtre de `images-module-11/N11.9-ajouter-un-travail.html`, recopiée (titre « Ajouter un travail », « Exercice 2027 »), remplie à la main pour cette charge : « Travail » montre « Charges constatées d’avance » ; « Date de l’écriture » 31/12/2027 ; l’aide du champ « Travail » dit « Une charge constatée d’avance se saisit à la main : PILIQI n’en calcule aucune. Elle se comptabilise en 486 au débit et au crédit du compte de la charge. » ; deux lignes saisies : 486, « Logiciel de sauvegarde · facture du 06/12/2027 », débit 1 336,00 ; 613, même libellé, crédit 1 336,00 (montants sans le signe €, comme la fenêtre recopiée ; « 1 336,00 € » ne reste nulle part à l’écran, W16g-1 le retire) ; la phrase du jeton reste ; le pied porte « Annuler » et « Ajouter le travail ».
- Bande, à la fin de la bande de chaque page de la section, dans cet ordre :
  1. `<li><b>Changé</b> · la fenêtre « Valider le travail » d’une charge constatée d’avance de 1 336,00 € que PILIQI proposait → la fenêtre « Ajouter un travail », remplie à la main pour cette charge (486 au débit, 613 au crédit) : PILIQI ne calcule aucune charge constatée d’avance, elle se saisit à la main en écriture d’inventaire (comptabilite-cloture-banque-et-tresorerie.md l. 30).</li>`

- Captures, depuis EC, 12 noms au plus par appel :
  - `bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W16g images-module-11 N11.9-ajouter-un-travail N11.9-lecture-seule N11.9-tout-valide N11.9-travaux-d-inventaire N11.9-valider-le-stock N11.9-valider-une-charge-constatee-d-avance`
  - `bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W16g images-module-14 F14.10-tva-du-mois-votre-tableau-de-bord F14.9-types-de-charge-montres-au-comptable`
  - `bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W16g images-module-17 F17.12-E14.1-charges-expert-comptable F17.12-F14.10-tva-du-mois-votre-tableau-de-bord F17.12-F14.9-types-de-charge-montres-au-comptable`
  - `bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W16g images-module-1c images-module-11-N11.9-lecture-seule`
  - `bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W16g images-module-1d images-module-05-E5.12-telecharger-etat-du-stock images-module-11-N11.9-lecture-seule images-module-14-E14.1-charges-expert-comptable images-module-14-F14.10-tva-du-mois-votre-tableau-de-bord images-module-14-F14.9-types-de-charge-montres-au-comptable images-module-17-F17.12-E14.1-charges-expert-comptable images-module-17-F17.12-F14.10-tva-du-mois-votre-tableau-de-bord images-module-17-F17.12-F14.9-types-de-charge-montres-au-comptable`

---

## Lot W16h · Écrans nouveaux : aide d’un paiement reçu et fenêtres « Importer en charge »

Deux écrans nouveaux de Claude (la page d’aide SP16 et la fenêtre « Importer en charge » de N9.4), une page à part nouvelle (la même fenêtre sur « À attribuer », pour la facture de PILIQI), le lien de l’aide SP14 vers SP16, le lien « En savoir plus » de la page à part E6.11 et la galerie de la partie 9. Chaque texte se recopie tel quel ; une page nouvelle part de sa page de départ telle qu’elle est dans la base, lue par `git -C /tmp/claude-0/s/776445562285/scratchpad/maquette show HEAD:maquette-et-cahier/en-cours/<page>`.

### W16h-1 · Page d’aide « Enregistrer un paiement reçu »

- Page nouvelle : `site-public/SP16-aide-enregistrer-un-paiement-recu.html`
- Façon : nouveau
- Départ : `site-public/SP15-aide-emettre-les-factures-repetees.html`
- Titre : « PILIQI · Enregistrer un paiement reçu »
- Compte : aucun, page publique de l’aide, sans connexion
- Écran :
  - Consigne : garde la structure de la page de départ : en-tête et pied, section du haut (fil, titre, chapeau, date), section « Pas à pas » (liste `ol.pas` de quatre étapes, chacune un `h3` et un `p`), section « Bon à savoir » (bloc `div.savoir` de quatre `p.ph`), section « Une question ? » telle quelle ; la description (`<meta name="description">`) devient « Site public de PILIQI : aide, enregistrer un paiement reçu ».
  - Retiré : « Émettre les factures répétées » ; « Du modèle à la facture émise » ; « Suspendre, arrêter, revoir » ; « Créez le modèle répété »
  - Ajout : « Aide · Ventes »
  - Ajout : « Enregistrer un paiement reçu »
  - Ajout : « Un paiement règle une ou plusieurs factures, ou le reçu d’un acompte : son montant est celui que vous y imputez. Vous le saisissez avec sa date de réception, qui fixe le mois de sa TVA. »
  - Ajout : « Texte à jour au 03/12/2027. »
  - Ajout : « Du paiement reçu à son enregistrement »
  - Ajout : « Choisissez le mode »
  - Ajout : « Espèces, carte bancaire, chèque, virement, prélèvement, titre-restaurant ou chèque-vacances : une vente se règle en un ou plusieurs modes, chaque part étant un paiement. Le prélèvement n’est pas proposé à la caisse, et le paiement en ligne ne se saisit jamais : seul PILIQI l’enregistre. »
  - Ajout : « Indiquez la date de réception »
  - Ajout : « Chèque : le jour où il vous est remis, ou celui où il arrive par la poste. Carte : le jour de l’opération. Virement : le jour où il arrive sur votre compte. Espèces, titre-restaurant ou chèque-vacances : le jour de leur remise. À la caisse, c’est toujours le jour même. »
  - Ajout : « Restez dans les bornes »
  - Ajout : « La date de réception n’est jamais après le jour de la saisie, ni avant la date du document que le paiement règle, celle du devis pour un acompte. Seul un paiement reçu avant tout document de sa vente règle un document fait après lui, jamais antidaté. »
  - Ajout : « Imputez le paiement »
  - Ajout : « Le montant du paiement est égal au total imputé sur les factures, ou sur le reçu d’un acompte. Sur une facture, les paiements ne dépassent jamais le restant dû. »
  - Ajout : « La date, les espèces, les corrections »
  - Ajout : « La date de réception fixe le mois de la TVA : un virement reçu le 31/01 et saisi le 02/02 rend sa TVA exigible en janvier. Quand ce mois est déjà déclaré, la TVA compte sur la déclaration en cours. »
  - Ajout : « Au-delà de 1 000 € TTC, une vente ne se paie pas en espèces, même en partie (code monétaire et financier, L. 112-6). Le plafond passe à 10 000 € pour un particulier sans domicile fiscal en France qui n’achète pas pour son activité professionnelle, justificatif vu. »
  - Ajout : « Les titres-restaurant et les chèques-vacances se proposent dans tout établissement ; celui qui ne les accepte pas les retire dans les réglages de sa caisse. Les titres-restaurant ne paient que des repas, des préparations alimentaires directement consommables, des fruits et des légumes, directement consommables ou non : vous en répondez. »
  - Ajout : « Un paiement erroné se corrige par une contre-passation, avec son motif (chèque impayé, paiement par carte contesté, virement rejeté, erreur de saisie ou autre), datée du rejet ou du paiement corrigé, puis par le bon paiement. »
  - Ajout : « Écrire à l’éditeur »
  - Consigne : l’ordre des textes est celui de la liste : fil, titre, chapeau, date ; titre de la section « Pas à pas », puis chaque étape (titre, texte) ; titre de la section « Bon à savoir », puis ses quatre paragraphes ; la page ne montre ni droits ni rôles (ecrans.md l. 43).
- Bande, dans cet ordre, après avoir vidé la liste de la page de départ :
  1. `<li><b class="marque marque--nouveau">Nouvel écran</b> · SP16 · page d’aide « Enregistrer un paiement reçu », que la bulle de la date de réception du paiement ouvre par « En savoir plus » ; à 390 px, une colonne (ecrans.md l. 43).</li>`
  2. `<li><b>Ajout</b> · le pas à pas dit les modes, la date de réception de chaque mode, ses bornes et l’imputation ; « Bon à savoir », le mois de la TVA, le plafond des espèces, les titres-restaurant et la contre-passation (paiements-et-avoirs.md l. 14, l. 16, l. 17, l. 19, l. 21, l. 22, l. 26 à l. 29, l. 43, l. 53, l. 55 et l. 56 ; caisse-et-clotures.md l. 19 et l. 21).</li>`
  3. `<li><b>Données fixes</b> · « Texte à jour au 03/12/2027. », comme SP15 ; la page ne montre ni droits ni rôles (ecrans.md l. 43).</li>`
  4. `<li><b>Repris</b> · l’en-tête, le pied, le fil « Aide · Ventes » et la section « Une question ? » de SP15-aide-emettre-les-factures-repetees.</li>`

### W16h-2 · L’aide range la page nouvelle sous « Ventes »

- Pages :
  - `site-public/SP14-aide.html` (claude)
- Écran :
  - HTML : `<li><a href="SP15-aide-emettre-les-factures-repetees.html">Émettre les factures répétées</a></li><li><a href="#">Imprimer un bon de livraison</a></li>` → `<li><a href="SP15-aide-emettre-les-factures-repetees.html">Émettre les factures répétées</a></li><li><a href="SP16-aide-enregistrer-un-paiement-recu.html">Enregistrer un paiement reçu</a></li><li><a href="#">Imprimer un bon de livraison</a></li>`
  - Ajout : « Enregistrer un paiement reçu »
- Bande, à la fin de la bande de la page :
  1. `<li><b>Ajout</b> · « Enregistrer un paiement reçu », sous « Ventes », mène à la page d’aide nouvelle SP16 (ecrans.md l. 43).</li>`

### W16h-3 · « En savoir plus » ouvre la page d’aide du paiement

- Pages :
  - `images-module-1d/images-module-06-E6.11-paiement-titres-restaurant-et-bulle.html` (part, images gardées)
- Écran :
  - HTML : `<a class="lien" href="../site-public/SP14-aide.html" target="_blank" rel="noopener noreferrer">En savoir plus</a>` → `<a class="lien" href="../site-public/SP16-aide-enregistrer-un-paiement-recu.html" target="_blank" rel="noopener noreferrer">En savoir plus</a>`
  - Consigne : rien de visible ne change ; les quatre images se gardent.
- Bande, à la fin de la bande de la page :
  1. `<li><b>Changé</b> · « En savoir plus » de la bulle de la date de réception ouvre sa page d’aide, SP16 « Enregistrer un paiement reçu », dans un nouvel onglet, et non l’accueil de l’aide (ecrans.md l. 43).</li>`

### W16h-4 · Fenêtre « Importer en charge » d’une facture reçue de frais

- Page nouvelle : `images-module-09/N9.4-importer-en-charge-type.html`
- Façon : nouveau
- Départ : `images-module-09/N9.4-facture-recue-charge.html`
- Titre : « Factures d’achat · onglet « Reçues » · importer en charge »
- Compte : S. Haddad, propriétaire, à Montreuil · Croix-de-Chavaux, comme la page de départ
- Écran :
  - Consigne : la page de départ reste dessous ; après son `</main></div>`, ajoute une fenêtre recopiée de celle de `images-module-09/N9.4-refuser-la-facture.html` (lue dans la base) : `<div class="voile voile--centre" data-act="fermer-voile"><section aria-labelledby="titre-fenetre" aria-modal="true" class="fenetre" role="dialog">`, sa tête (icône, titres, « Fermer »), son corps (`pile-champs`, `lectures`, un `champ`) et son pied ; sans alerte, sans précision, sans code à 6 chiffres.
  - HTML ajout : `<h2 class="fenetre__titre" id="titre-fenetre">Importer en charge</h2>`
  - Ajout : « Cabinet Martin & Associés · CMA-2027-0611 »
  - Consigne : trois lectures, dans cet ordre : « Facture » « CMA-2027-0611 · Cabinet Martin & Associés » ; « TTC » « 540,00 € » ; « Établissement » « Montreuil · Croix-de-Chavaux ».
  - Ajout : « CMA-2027-0611 · Cabinet Martin & Associés »
  - Ajout : « Montreuil · Croix-de-Chavaux »
  - Ajout : « Type de la charge »
  - Consigne : le champ « Type de la charge » est un `select` (`id="fe-type"`, `aria-describedby="fe-type-aide"`, classes de la liste du motif de la page recopiée) qui porte exactement les deux groupes donnés ci-dessous ; son aide est un `<p class="champ__aide" id="fe-type-aide">`.
  - HTML ajout : `<optgroup label="Liste de PILIQI"><option>Matières premières et fournitures</option><option>Autres approvisionnements</option><option>Sous-traitance</option><option>Fournitures</option><option>Électricité</option><option>Gaz</option><option>Eau</option><option>Carburant</option><option>Loyer</option><option>Location de matériel</option><option>Location d’un véhicule de tourisme</option><option>Entretien et réparations</option><option>Entretien d’un véhicule de tourisme</option><option>Assurances</option><option>Formation</option><option selected="">Honoraires</option><option>Publicité</option><option>Cadeaux</option><option>Transport de marchandises</option><option>Repas et réceptions</option><option>Transport de personnes</option><option>Hébergement</option><option>Téléphone et internet</option><option>Frais bancaires</option><option>Autres</option><option>Impôts et taxes</option><option>Abonnements et logiciels</option></optgroup><optgroup label="Types de la société"><option>Réparations sous-traitées (écrans)</option></optgroup>`
  - Ajout : « Proposé : le type de la dernière charge validée de ce fournisseur. La charge ne se crée pas sans son type. »
  - Ajout : « Chaque geste de ce formulaire porte un jeton unique, lié à son contenu : un envoi répété ne crée jamais deux fois la même charge. »
  - Consigne : la phrase du jeton est un `<p class="champ__aide">` sous le champ ; le pied porte « Annuler » (`bouton bouton--secondaire`, `data-act="fermer"`) puis « Importer en charge » (`bouton bouton--principal`).
  - HTML ajout : `<button class="bouton bouton--principal"`
- Bande, dans cet ordre, après avoir vidé la liste de la page de départ :
  1. `<li><b class="marque marque--nouveau">Nouvel écran</b> · N9.4 · fenêtre « Importer en charge » d’une facture reçue de frais : elle demande le type de la charge, sans lequel la charge ne se crée pas, et propose le type de la dernière charge validée du même fournisseur, ici « Honoraires » (facture-electronique.md l. 45).</li>`
  2. `<li><b>Ajout</b> · la liste de PILIQI, dans son ordre, sans « Indemnités kilométriques », qui ne se choisit qu’au dépôt d’un trajet, puis les types de la société (charges-et-tva.md l. 32).</li>`
  3. `<li><b>Ajout</b> · le geste porte son jeton ; la charge naît « à valider » dans l’établissement de la facture, et la facture reçue passe à « Importée en charge » (facture-electronique.md l. 45).</li>`
  4. `<li><b>Données fixes</b> · la dernière charge validée de Cabinet Martin &amp; Associés, que S. Haddad voit, est du type « Honoraires ».</li>`
  5. `<li><b>Repris</b> · la fiche de la facture reçue de N9.4-facture-recue-charge, sous la fenêtre ; la forme de la fenêtre, de N9.4-refuser-la-facture.</li>`

### W16h-5 · Fenêtre « Importer en charge de toute la société » de la facture de PILIQI

- Page nouvelle : `images-module-1d/images-module-24-E24.7-importer-en-charge-facture-de-piliqi.html`
- Façon : ajout-a-part
- Départ : `images-module-1d/images-module-24-E24.7-a-attribuer-facture-de-piliqi.html`
- Titre : « « À attribuer » : importer la facture de PILIQI en charge »
- Compte : S. Haddad, propriétaire, comme la page de départ
- Écran :
  - Consigne : la page « À attribuer » de départ reste dessous ; ajoute, en fin de page, une fenêtre recopiée de celle de `images-module-1d/images-module-24-E24.5-fermer-un-etablissement-fenetre.html` (lue dans la base), avec ses règles CSS qui manquent : voile, tête (icône, titres, « Fermer »), corps, pied ; sans code à 6 chiffres.
  - HTML ajout : `<h2 class="fenetre__titre" id="titre-fenetre">Importer en charge de toute la société</h2>`
  - Ajout : « [Dénomination de l’éditeur] · K7Q2XD9M4PTH8WRC-000012 »
  - Consigne : trois lectures, dans cet ordre : « Facture » « K7Q2XD9M4PTH8WRC-000012 · [Dénomination de l’éditeur] » ; « TTC » « 308,12 € », le montant de la ligne de la page ; « Charge de » « Toute la société ».
  - Ajout : « Toute la société »
  - Ajout : « Type de la charge »
  - Consigne : le champ « Type de la charge » est un `select` (`id="fe-type"`, `aria-describedby="fe-type-aide"`) qui porte exactement les deux groupes donnés ci-dessous ; son aide est un `<p … id="fe-type-aide">`.
  - HTML ajout : `<optgroup label="Liste de PILIQI"><option>Matières premières et fournitures</option><option>Autres approvisionnements</option><option>Sous-traitance</option><option>Fournitures</option><option>Électricité</option><option>Gaz</option><option>Eau</option><option>Carburant</option><option>Loyer</option><option>Location de matériel</option><option>Location d’un véhicule de tourisme</option><option>Entretien et réparations</option><option>Entretien d’un véhicule de tourisme</option><option>Assurances</option><option>Formation</option><option>Honoraires</option><option>Publicité</option><option>Cadeaux</option><option>Transport de marchandises</option><option>Repas et réceptions</option><option>Transport de personnes</option><option>Hébergement</option><option>Téléphone et internet</option><option>Frais bancaires</option><option>Autres</option><option>Impôts et taxes</option><option selected="">Abonnements et logiciels</option></optgroup><optgroup label="Types de la société"><option>Réparations sous-traitées (écrans)</option></optgroup>`
  - Ajout : « Proposé pour une facture de PILIQI. La charge ne se crée pas sans son type. »
  - Ajout : « Chaque geste de ce formulaire porte un jeton unique, lié à son contenu : un envoi répété ne crée jamais deux fois la même charge. »
  - Consigne : le pied porte « Annuler » puis « Importer en charge », bouton principal ; la fenêtre entière ne se cerne pas du cadre « Ajout ».
  - Ajout : « Importer en charge »
- Bande, dans cet ordre, après avoir vidé la liste de la page de départ :
  1. `<li><b class="marque marque--ajout">Ajout</b> · fenêtre « Importer en charge de toute la société », ouverte depuis « À attribuer » sur la facture de PILIQI, vue par S. Haddad, propriétaire : elle demande le type de la charge, sans lequel la charge ne se crée pas, et propose « Abonnements et logiciels » pour une facture de PILIQI (facture-electronique.md l. 45).</li>`
  2. `<li><b>Ajout</b> · la liste de PILIQI, dans son ordre, sans « Indemnités kilométriques », qui ne se choisit qu’au dépôt d’un trajet, puis les types de la société (charges-et-tva.md l. 32).</li>`
  3. `<li><b>Ajout</b> · le geste porte son jeton ; la charge naît « à valider », de toute la société (facture-electronique.md l. 45 et l. 50).</li>`
  4. `<li><b>Repris</b> · l’en-tête, le menu, la page « À attribuer » et ses couleurs de images-module-24-E24.7-a-attribuer-facture-de-piliqi, avec les corrections que dit sa bande ; la forme de la fenêtre, de images-module-24-E24.5-fermer-un-etablissement-fenetre.</li>`

### W16h-6 · Galerie de la partie 9

- Galerie : `images-module-09/index.html`
- Écran :
  - « 94 écrans » → « 95 écrans »
  - « 376 images » → « 380 images »
  - « 48 écrans nouveaux » → « 49 écrans nouveaux »
  - Consigne : après la carte `<section class="ecran" id="N9.4-facture-recue-charge">` (après son `</section>`), ajoute une carte copiée d’elle, où seuls changent l’id, le titre, le nom du fichier, la phrase, le lien et les quatre images (noms et textes `alt`) : titre « Importer en charge · type de la charge », phrase « La fenêtre « Importer en charge » demande le type de la charge, sans lequel elle ne se crée pas ; le type de la dernière charge validée du fournisseur est proposé. »
  - HTML ajout : `<section class="ecran" id="N9.4-importer-en-charge-type">`
  - HTML ajout : `<span class="fichier">N9.4-importer-en-charge-type</span>`
  - HTML ajout : `<a href="N9.4-importer-en-charge-type.html">Ouvrir la page</a>`
  - HTML ajout : `<img src="N9.4-importer-en-charge-type-clair-1280.webp"`
  - HTML ajout : `<img src="N9.4-importer-en-charge-type-sombre-1280.webp"`
  - HTML ajout : `<img src="N9.4-importer-en-charge-type-clair-390.webp"`
  - HTML ajout : `<img src="N9.4-importer-en-charge-type-sombre-390.webp"`
  - Ajout : « Importer en charge · type de la charge »
  - Consigne : la page à part nouvelle de W16h-5 n’a pas de carte (les pages à part se listent dans le LISEZMOI) ; aucune autre galerie ne change.

- Captures, depuis EC, 12 noms au plus par appel :
  - `bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W16h site-public SP16-aide-enregistrer-un-paiement-recu SP14-aide`
  - `bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W16h images-module-09 N9.4-importer-en-charge-type`
  - `bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W16h images-module-1d images-module-24-E24.7-importer-en-charge-facture-de-piliqi`
  - `images-module-1d/images-module-06-E6.11-paiement-titres-restaurant-et-bulle.html` ne se recapture pas (images gardées).

---

## Pour l'appelant

Ces points ne sont pas des consignes de dessin : l'appelant les tranche, ou les donne à l'éditeur.

1. Base de W16 : le commit de W15, `72467841`, est fait ; puis `python3 -I tout.py --date base-W16` dans `controles/`, puis `plan_depuis_consignes.py --base HEAD`, qui doit dire 0 problème et 0 texte non lu, et `verifier.py`, qui doit dire 0 problème ; seulement alors les dessinateurs W16a à W16h. Le dossier de travail garde trois dossiers non suivis (`en-cours/essai-factures-recues/`, `etudes/travail-en-cours/`, `maquette/outils/__pycache__/`) : la porte ignore le premier et dit les deux autres en avertissement ; à ranger ou à laisser, au choix de l'appelant.
2. Pages dessinées par W15 qui gardaient une erreur que W16 corrige : elles sont dans le commit de W15 et W16 les reprend : `images-module-17/R17.1-tva-relance-envoyee.html` (« dans 8 jours », W16a-9), `images-module-17/N17.4-mon-temps-corrigee-retiree-facturee.html` (temps passé, W16a-8), `images-module-15/R15.1-echanges-question-close-et-fil-clos.html` (dépôt retiré, W16e-5). La pastille « Nouveau » y est déjà orange (R15.1) ou absente (`images-module-16/N16.1-justificatifs-expert-comptable-declare.html`) : rien à faire. La galerie de la partie 11 disait « (compte 4674) » : W16g-7 la corrige.
3. `images-module-11/N11.9-valider-une-charge-constatee-d-avance.html` : toute la fenêtre valide une charge constatée d'avance que PILIQI proposerait (1 336,00 €, 486 contre 613), contre comptabilite-cloture-banque-et-tresorerie.md l. 30 et l. 33. Aucune correction ne la garde sans inventer un écran : la laisser telle quelle (page d'archive), ou la redessiner en saisie à la main par « Ajouter un travail », se décide hors de W16. Sa bulle et ses « Sans objet » ont les erreurs que W16g-1 corrige ailleurs. Tranché par l'appelant (décision de Claude, option recommandée, 20/12/2026) : la page montre la saisie à la main de cette charge dans la fenêtre « Ajouter un travail » recopiée (W16g-8), et reçoit les corrections de W16g-1.
4. Aide du code à 6 chiffres : `images-module-1d/images-module-10-E10.3-regime-sans-tva-fenetre.html` (« Choisir un régime sans TVA ») gardait « Sans double authentification, PILIQI demande votre mot de passe. », que l'ancienne règle des réglages fiscaux communs semblait permettre. Tranché par l'appelant (décision de Claude, option recommandée, 20/12/2026, QW16-1) : tva-exigible-et-regimes.md l. 74 ne donne jamais le mot de passe à la place du code, seuls le propriétaire et l'administrateur, qui ont la double authentification obligatoire (connexion-et-securite.md l. 33), enregistrant ces réglages ; la page rejoint W16c-1. Pour les autres gestes, aucune règle ne donne le mot de passe à la place du code : un compte sans double authentification voit « Ce geste demande la double authentification : activez-la. » (connexion-et-securite.md l. 45).
5. Dépôts « Retiré » des 12 pages de W16e-3 et de la page de W16e-5 : « Retiré par J. Morel le 30/11/2027 : il ne compte plus parmi les dépôts à traiter » contredit echanges-cabinet-client.md l. 28. W16e-3 et W16e-5 retirent la ligne ; ces deux sections peuvent se retirer si l'appelant préfère attendre l'éditeur. Tranché par l'appelant : W16e-3 et W16e-5 restent, la règle l. 28 s'appliquant.
6. `images-module-1d/images-module-24-E24.7-a-attribuer-importer-en-charge-de-toute-la-societe.html` : sa bande dit que le bouton « ouvre la saisie de la charge préremplie » ; depuis facture-electronique.md l. 45, il ouvre la fenêtre du type (W16h-5). Bande seulement, laissée : à corriger dans un lot qui touche la partie 24.
7. Listes des types de charge (W16f) : « Matières premières et fournitures », « Autres approvisionnements » et « Impôts et taxes », qui sont dans la liste de PILIQI (charges-et-tva.md l. 32), manquent à plusieurs fenêtres « Ajouter une charge » ; c'est un oubli, pas une erreur : le code prend la liste de la règle. Laissé.
8. Point 3 de l'étude, « (siège) » : laissé. Des 111 pages qui le portent au commit c34554af, 25 sont des pages depart-* ; sur les 86 autres, 47 disent « Métropole (siège) » dans la liste des établissements de l'abonnement, le siège étant l'établissement compris du forfait (abonnements-formules.md l. 36), et 39 « Lyon 9e (siège) », l'établissement du cabinet Exemple qui est son siège (cabinets.md l. 24). Chaque occurrence nomme donc le siège lu au répertoire Sirene, que societe-et-etablissements.md l. 96 garde ; « Siège (SIE) » est le nom d'un établissement, « Siège social » une adresse ; les pages « Indiquer comme principal » ne montrent pas de pastille « siège ».
9. Point 9 de l'étude, l'export du registre E6.8 : laissé. W15f-4 dessine l'export XLSX sur sa page à part nouvelle (emails-audit-fichiers.md l. 77) ; le bouton CSV de la page d'origine est incomplet, pas faux.
10. Bandes de pages hors de W16 qui citent encore « equipe-du-cabinet.md l. 41 » pour le temps passé (R16.1 ×3, R16.2 ×2, R17.4, N17.4-temps-passe, R13.6 et leurs copies de 26b) : annotations seulement, laissées.
11. Partie 22 (démonstration publique) : ni « Ma démonstration » (W16b) ni l'aide du code (W16c à W16e) n'y changent ; la maquette s'y montre elle-même.

## Résumé des lots

| Lot | Ce qu'il corrige | Pages |
|---|---|---|
| W16a | numéros des reçus (REC → RP, ACC → RAC) ; aide du code sur 3 pages ; échéance et relance de la CA3 (R17.1) ; temps passé (N17.4) | 40 |
| W16b | « Ma démonstration » retiré des menus ; étape de démonstration du menu du cabinet | 41 |
| W16c | aide du code à 6 chiffres (parties 9, 10, 11 et 25) | 39 |
| W16d | aide du code à 6 chiffres (parties 9, 17, 21 et 24) ; « Modifier » d'un compte de paiement des impôts | 38 |
| W16e | compte 4684 ; pastille « Nouveau » orange ; dépôt « Retiré » ; aide du code sur les pages à part | 41 |
| W16f | listes des types de charge : location et entretien d'un véhicule de tourisme | 34 |
| W16g | travaux d'inventaire (N11.9), charge constatée d'avance saisie à la main ; état du stock à une date (E5.12) ; grilles des charges ; renvois de la bande de R13.3 ; galerie 11 | 23 |
| W16h | page d'aide SP16 et son lien ; fenêtres « Importer en charge » (N9.4, E24.7) ; galerie 09 | 6 |

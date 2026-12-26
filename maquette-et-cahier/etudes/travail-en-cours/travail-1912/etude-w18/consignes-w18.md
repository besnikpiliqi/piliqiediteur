# Consignes de dessin du lot W18 (W18a)

Corrections de la maquette de PILIQI, en français, après les réponses de l'éditeur du 20/12/2026 sur le lot W17 et sa remarque sur l'e-reporting :
- QW17-4 (choix laissé à Claude, selon la réglementation) : l'e-mail du lien de paiement ne joint le PDF de la facture que si elle n'est encore partie au client ; dès que Stripe confirme le paiement d'un lien parti par e-mail, PILIQI envoie de lui-même au client le reçu du paiement en PDF ;
- QW18-1 (remarque de l'éditeur sur E9.8) : la transmission de l'e-reporting se fait d'elle-même ; la ligne de l'« À faire » dit sa cause et ce qu'il y a à faire, jamais « à transmettre ».

Un seul lot : W18a. EC = `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/`. Tous les chemins de ces consignes partent de EC.

Interdits :
- aucun `git` qui écrit (ni add, ni commit, ni push, ni checkout, ni stash, ni restore) ; `git status`, `git diff`, `git log`, `git show` sont permis ;
- ne touche ni à `CLAUDE.md`, ni à `.claude/`, ni à rien sous `/home/user/piliqiediteur` (les règles s'y lisent seulement), ni à `donnees-fixes-des-images.md`, ni à `m01.js`, ni à une page hors de ton lot, ni à une page `depart-*` (tu n'en crées aucune) ; une page de départ se recopie, elle ne change jamais ;
- ne supprime aucun fichier ;
- les dossiers `etude-*`, `controles/` et `dessin-1d/` se lisent seulement, hors le script de captures nommé plus bas ;
- Python toujours avec `python3 -I` ; tu ne vas sur aucun site et tu n'envoies rien nulle part.

## État de départ

- La base du lot est le commit `a61d3bcf` de la maquette (« Lot W17 »), `HEAD` au moment où tu commences. Le dossier de travail est propre, hors des dossiers non suivis que tu ne touches pas (`maquette-et-cahier/en-cours/essai-factures-recues/`, `maquette-et-cahier/etudes/travail-en-cours/`, `maquette-et-cahier/maquette/outils/__pycache__/`).
- L'appelant a lancé `python3 -I tout.py --date base-W18` dans `/tmp/claude-0/s/776445562285/scratchpad/controles/` et `python3 -I /tmp/claude-0/s/776445562285/scratchpad/etude-w18/verif/plan_depuis_consignes.py --base HEAD`, qui dit 0 problème et 0 texte non lu.
- Une page nouvelle part de sa page de départ telle qu'elle est dans la base, lue par `git -C /tmp/claude-0/s/776445562285/scratchpad/maquette show HEAD:maquette-et-cahier/en-cours/<page>`.

## Ce qui guide le dessin (décisions de l'éditeur du 13/12/2026, du 19/12/2026 et du 20/12/2026)

- Le zéro erreur vaut pour le code, pas pour la maquette : le code prend des images l'aspect des écrans (disposition, éléments, gestes) et des règles tout le reste (nouveau-piliqi.md l. 36). Quand une image et une règle diffèrent, la règle l'emporte.
- Un écran venu de la maquette unique se garde tel quel ; ce qui lui manque se dessine sur une page à part de `images-module-1d/`, dans son aspect (ecrans.md l. 17). Une page de `images-module-1d/` déjà dessinée se corrige à sa place (part) ; une page dessinée par Claude aussi (claude).
- Un élément qu'aucune règle ne demande ne se dessine pas et ne s'invente jamais. Les données d'exemple ne s'accordent pas d'une page à l'autre ; sur un même écran, elles restent justes entre elles.
- Les règles à lire, en lecture seule, dans `/home/user/piliqiediteur/.claude/rules/` : `integrations-et-paiement-en-ligne.md` l. 34 ; `demandes-repetees.md` l. 31 ; `emails-audit-fichiers.md` l. 16 et l. 26 ; `tableau-de-bord.md` l. 63 ; `facture-electronique.md` l. 100, l. 101 et l. 107 ; `caisse-et-clotures.md` l. 47 ; `ecrans.md` l. 17, l. 64 et l. 65.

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
- **Fenêtre recopiée** : quand une consigne dit de recopier la fenêtre d'une autre page, recopie aussi, avant `</style>`, chaque règle CSS de cette fenêtre qui manque à ta page ; la porte ne le vérifie pas : regarde la capture.

## Ordre de travail dans ton lot

1. Lis la section du lot en entier, puis chaque règle citée, en lecture seule.
2. Pages part, claude, cabinet et copie (W18a-1, W18a-2, W18a-4 à W18a-9) : leurs changements à l'écran, puis leurs lignes de bande ; la copie change comme sa source, sa bande et son titre restant les siens.
3. Page nouvelle (W18a-3), depuis sa page de départ telle qu'elle est dans la base.
4. Captures de chaque page du lot ; corrige chaque alerte « contraste », puis recapture.
5. LISEZMOI.
6. Porte, puis corrige jusqu'à 0 problème.

## Captures et LISEZMOI

Pour les détails (contraste, page trop haute, recapture), suis la section « Captures et LISEZMOI » de `/tmp/claude-0/s/776445562285/scratchpad/etude-w/consignes-dessin-w.md`, en lisant `W18a` à la place de `W1`.

- Quatre images par page changée ou nouvelle (clair et sombre, 1 280 et 390 px), depuis EC, 12 noms au plus par appel, un appel par dossier :
  `cd /tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W18a <dossier> <noms sans .html…>`
- Trois appels : `images-module-1d` (six pages), `images-module-09` (trois pages) et `images-module-14` (deux pages).
- Le rapport `/tmp/claude-0/s/776445562285/scratchpad/dessin-1d/ECH-W18a/rapport-cumule.json` ne doit garder aucune alerte « contraste » pour une page du lot.
- LISEZMOI : `images-module-1d/LISEZMOI-ECH-W18a.md`, un court texte, puis un tableau dont l'en-tête est exactement `| Dossier | Page | Compte | Façon | Ce qui change | Règles |`, une ligne par page du lot. « Dossier » est le dossier sous EC ; « Page » est le nom sans `.html`.

## Porte

Quand tout est fait, lance la porte, en une seule commande. Le verrou fait attendre ton tour quand une autre porte tourne ; compte jusqu'à 30 minutes.

`flock /tmp/claude-0/s/776445562285/scratchpad/etude-v/verif/porte.lock python3 -I /tmp/claude-0/s/776445562285/scratchpad/etude-w18/verif/porte-lot-w18.py W18a`

- Elle doit dire 0 problème. Chaque problème se corrige dans ton lot, puis tu relances la porte.
- Un problème que la porte dit « venu du texte même de la consigne » ne se corrige pas en changeant un texte donné : dis-le dans le compte rendu, l'appelant le tranche.
- Ces avertissements ne bloquent rien (décision du 19/12/2026) : un compte de contrôle plus haut qu'avant ; une erreur d'un contrôle qui ne vérifie que l'accord des données d'exemple d'une page à l'autre. Dis-les dans le compte rendu.
- La sortie est aussi écrite dans `etude-w18/verif/o-porte-W18a.txt`.

## Ton compte rendu

Court, en français : le résultat de la porte (problèmes et avertissements) ; les pages du lot ; ce que tu n'as pas pu faire, et pourquoi.

## Lot W18a · E-mail du lien sans PDF quand la facture est déjà partie, reçu envoyé de lui-même après le paiement en ligne, ligne de l'e-reporting qui dit sa cause

Deux corrections et une page à part nouvelle pour l'e-mail du lien de paiement (QW17-4), huit corrections pour l'e-reporting, qui se transmet de lui-même (QW18-1). Chaque texte se recopie tel quel.

Données fixes communes des pages du lien (de `images-module-1d/images-module-23-E23.1-fiche-facture-fenetre-lien-cree.html`) : SAS Mobile Express, établissement Montreuil · Croix-de-Chavaux (MTR) ; H. Perrin, responsable de l'établissement ; facture FAC-MTR-2027-000394 de SAS Nettoyage Pro Est, 295,10 € TTC, partie au client par e-mail le 19/11/2027 à 11:41 (« Facture, premier envoi »), avec son lien de paiement créé à cet envoi ; payée 118,04 € par virement le 27/11/2027 ; restant dû 177,06 € ; adresse e-mail du client `compta@sasnettoyagepr.example`.

### W18a-1 · « Envoyer le lien par e-mail » : sans le PDF de la facture, déjà partie au client

- Pages :
  - `images-module-1d/images-module-06-E6.11-paiement-en-ligne-envoyer-par-e-mail.html` (part)
- Écran :
  - HTML : `<li><span>Pièces jointes</span><span>FAC-MTR-2027-000394.pdf et le QR code du lien, en image</span></li>` → `<li><span>Pièce jointe</span><span>Le QR code du lien, en image</span></li>`
  - Retiré : « FAC-MTR-2027-000394.pdf et le QR code du lien, en image »
  - Ajout : « Le QR code du lien, en image »
  - HTML : `<p class="fi-desc">L’e-mail compte comme un envoi de la facture : il se garde avec ses pièces jointes, sur la fiche de la facture.</p>` → `<p class="fi-desc">La facture est déjà partie au client le 19/11/2027 : son PDF ne se joint pas.</p><p class="fi-desc">L’e-mail se garde dans les envois de la facture, avec son QR code. Dès que Stripe confirme le paiement, PILIQI envoie au client, à cette adresse, le reçu du paiement en PDF.</p>`
  - Retiré : « L’e-mail compte comme un envoi de la facture : il se garde avec ses pièces jointes, sur la fiche de la facture. »
  - Ajout : « La facture est déjà partie au client le 19/11/2027 : son PDF ne se joint pas. »
  - Ajout : « Dès que Stripe confirme le paiement, PILIQI envoie au client, à cette adresse, le reçu du paiement en PDF. »
- Bande, à la fin de la bande de la page, dans cet ordre :
  1. `<li><b>Changé</b> · pièces jointes : « FAC-MTR-2027-000394.pdf et le QR code du lien, en image » → « Le QR code du lien, en image » : la facture est déjà partie au client le 19/11/2027, avec son lien ; l’e-mail du lien ne joint le PDF de la facture, et ne compte alors comme son envoi, que si elle n’est encore partie au client ni par e-mail ni par la plateforme agréée et que le client n’a pas demandé ses factures sur papier, car la facture se remet dès la vente, jamais après le paiement ; la ligne « Ajout » d’avant qui dit le PDF joint ne vaut plus (integrations-et-paiement-en-ligne.md l. 34, QW17-4).</li>`
  2. `<li><b>Changé</b> · « L’e-mail compte comme un envoi de la facture… » → l’e-mail sans PDF se garde dans les envois de la facture, envoi de nature « lien de paiement », sous le jeton de l’envoi ; dès que Stripe confirme le paiement, PILIQI envoie de lui-même au client, à cette adresse, le reçu du paiement en PDF (integrations-et-paiement-en-ligne.md l. 34, QW17-4 ; demandes-repetees.md l. 31 ; emails-audit-fichiers.md l. 26).</li>`

### W18a-2 · Message « Payer la facture en ligne » envoyé : sans le PDF de la facture

- Pages :
  - `images-module-1d/images-module-23-E23.1-message-envoye-payer-en-ligne.html` (part)
- Écran :
  - Consigne : la fiche de la facture, dessous, ne change pas ; sa section « Envois » garde la rangée « Facture, premier envoi » du 19/11/2027, qui dit que la facture est déjà partie au client.
  - HTML : `ou scannez le QR code joint avec l’appareil photo de votre téléphone. La facture est jointe en PDF. Mobile Express · Montreuil · Croix-de-Chavaux</p>` → `ou scannez le QR code joint avec l’appareil photo de votre téléphone. Dès que votre paiement est confirmé, son reçu vous est envoyé à cette adresse. Mobile Express · Montreuil · Croix-de-Chavaux</p>`
  - Retiré : « La facture est jointe en PDF. »
  - Ajout : « Dès que votre paiement est confirmé, son reçu vous est envoyé à cette adresse. »
  - HTML : `<p class="fi-desc">Pièces jointes</p><p>FAC-MTR-2027-000394.pdf · QR-FAC-MTR-2027-000394.png</p><p class="fi-desc">Empreintes SHA-256 des pièces jointes</p><p><code class="pg-code">89769f5e45fb88b799e28e4574f749d4f719ef1997685febdcc6ba7b9bfb3b72</code></p><p><code class="pg-code">7ade911512feb2e4d66d2e02b9214bd10123e10de02695a02a3a460e33420813</code></p>` → `<p class="fi-desc">Pièce jointe</p><p>QR-FAC-MTR-2027-000394.png</p><p class="fi-desc">Empreinte SHA-256 de la pièce jointe</p><p><code class="pg-code">7ade911512feb2e4d66d2e02b9214bd10123e10de02695a02a3a460e33420813</code></p>`
  - Retiré : « FAC-MTR-2027-000394.pdf · QR-FAC-MTR-2027-000394.png » ; « 89769f5e45fb88b799e28e4574f749d4f719ef1997685febdcc6ba7b9bfb3b72 »
- Bande, à la fin de la bande de la page, dans cet ordre :
  1. `<li><b>Changé</b> · la facture est déjà partie au client le 19/11/2027 (rangée « Facture, premier envoi » des « Envois ») : l’e-mail du lien ne joint plus son PDF, seulement le QR code du lien, avec son empreinte SHA-256 ; « La facture est jointe en PDF. » → « Dès que votre paiement est confirmé, son reçu vous est envoyé à cette adresse. » ; les lignes d’avant qui disent le PDF de la facture joint ne valent plus (integrations-et-paiement-en-ligne.md l. 34, QW17-4).</li>`
  2. `<li><b>Changé</b> · sans PDF, l’envoi est de nature « lien de paiement » : il ne compte pas comme un envoi de la facture, se garde dans ses envois et porte le jeton de l’envoi (integrations-et-paiement-en-ligne.md l. 34 ; demandes-repetees.md l. 31, QW17-4 ; emails-audit-fichiers.md l. 26).</li>`

### W18a-3 · Fiche de la facture payée en ligne : le reçu envoyé de lui-même au client

- Page nouvelle : `images-module-1d/images-module-23-E23.1-message-envoye-recu-paiement-en-ligne.html`
- Façon : ajout-a-part
- Départ : `images-module-1d/images-module-23-E23.1-fiche-facture-paiement-en-ligne-recu.html`
- Titre : « Fiche d’une facture payée en ligne : reçu envoyé de lui-même »
- Compte : H. Perrin, responsable de l’établissement Montreuil · Croix-de-Chavaux, comme la page de départ
- Écran :
  - Consigne : la fiche de la facture payée de la page de départ reste dessous, telle quelle, hors la section « Envois », qui reçoit en premier une rangée nouvelle. Après son `</main></div>`, ajoute la fenêtre « Message envoyé » recopiée de `images-module-1d/images-module-23-E23.1-message-envoye-recu-de-paiement.html` (lue dans la base) : `<div class="modal-fige"><div class="ov"><div … role="dialog">`, sa tête (« Message envoyé », « Fermer »), son corps et son pied (« Fermer »), avec ses règles CSS qui manquent, et les changements qui suivent dans son corps.
  - HTML : `<tbody><tr><td class="">27/11/2027 à 14:05</td><td class="">Reçu de paiement</td>` → `<tbody><tr><td class="">02/12/2027 à 14:06</td><td class="">Reçu de paiement, envoi automatique</td><td class="">compta@sasnettoyagepr.example</td><td class=""><span class="pastille pastille--ok pastille--petite">Remis au serveur du destinataire</span></td><td class=""><a class="lien-action" href="#">Voir le message envoyé</a></td></tr><tr><td class="">27/11/2027 à 14:05</td><td class="">Reçu de paiement</td>`
  - HTML ajout : `<div aria-label="Message envoyé" aria-modal="true" class="mod fi-mod w2" role="dialog">`
  - Ajout : « Facture FAC-MTR-2027-000394 · SAS Nettoyage Pro Est »
  - HTML ajout : `<li><span>Envoyé le</span><span>02/12/2027 à 14:06</span></li>`
  - HTML ajout : `<li><span>Envoyé par</span><span>Montreuil · Croix-de-Chavaux, envoi automatique</span></li>`
  - HTML ajout : `<li><span>Destinataire</span><span>compta@sasnettoyagepr.example</span></li>`
  - HTML ajout : `<li><span>Objet</span><span>Paiement reçu : facture FAC-MTR-2027-000394</span></li>`
  - HTML ajout : `<li><span>État de remise</span><span>Remis au serveur du destinataire</span></li>`
  - HTML ajout : `<p>Bonjour, nous avons bien reçu votre paiement en ligne de 177,06 € du 02/12/2027 sur la facture FAC-MTR-2027-000394, qui est maintenant payée. Vous trouverez ci-joint le reçu de ce paiement. Mobile Express · Montreuil · Croix-de-Chavaux</p>`
  - HTML ajout : `<p class="fi-desc">Pièce jointe</p><p>RP-MTR-2027-000002.pdf</p><p class="fi-desc">Empreinte SHA-256 de la pièce jointe</p><p><code class="pg-code">ea0cae424a9cdfe44c2f0b3d6c9932361d2046ed5e2c7ee9bc919b612519d48d</code></p>`
  - HTML ajout : `<code class="pg-code">20271202140611.6c2f9e14@envoi.piliqi.example</code>`
  - Consigne : la fenêtre recopiée garde l'ordre de ses lectures (« Envoyé le », « Envoyé par », « Destinataire », « Objet », « État de remise »), puis « Message », la pièce jointe, son empreinte et l'identifiant du message chez le fournisseur d'e-mails ; rien d'autre ne change.
- Bande, dans cet ordre, après avoir vidé la liste de la page de départ :
  1. `<li><b class="marque marque--ajout">Ajout</b> · E23.1 · dès que Stripe confirme le paiement d’un lien parti par e-mail, PILIQI envoie de lui-même, à la dernière adresse où ce lien est parti, « Paiement reçu : facture FAC-MTR-2027-000394 », avec le reçu du paiement en PDF, au nom de l’établissement, sans membre ; l’envoi se garde dans les « Envois » de la facture, avec « Voir le message envoyé » (integrations-et-paiement-en-ligne.md l. 34, QW17-4 ; emails-audit-fichiers.md l. 26).</li>`
  2. `<li><b>Ajout</b> · l’envoi porte le jeton du paiement, l’identifiant de l’événement de Stripe, et ne part qu’une fois ; il compte dans le plafond de l’établissement et, s’il l’atteindrait, part l’heure suivante ; un lien payé sur place, sans e-mail, n’envoie rien de lui-même (demandes-repetees.md l. 31 ; emails-audit-fichiers.md l. 16 ; integrations-et-paiement-en-ligne.md l. 34, QW17-4).</li>`
  3. `<li><b>Données fixes</b> · le lien est parti avec l’e-mail de la facture du 19/11/2027 à compta@sasnettoyagepr.example ; passage « Reçu » le 02/12/2027 à 14:05, reçu RP-MTR-2027-000002 envoyé à 14:06 ; empreinte et identifiant du message inventés.</li>`
  4. `<li><b>Repris</b> · la fiche de la facture payée en ligne de images-module-23-E23.1-fiche-facture-paiement-en-ligne-recu ; la fenêtre « Message envoyé » de images-module-23-E23.1-message-envoye-recu-de-paiement.</li>`

### W18a-4 · « À faire » de la société : la ligne de l'e-reporting dit sa cause

- Pages :
  - `images-module-1d/images-module-09-E9.8-a-faire-de-la-societe.html` (part)
- Écran :
  - « Période d’e-reporting du 01/12 au 10/12 à transmettre avant le 20/12. » → « Période d’e-reporting du 01/12 au 10/12 transmise le 11/12, sans réponse de la plateforme, échéance le 20/12 : PILIQI la suit, rien à faire de votre côté. »
- Bande, à la fin de la bande de la page :
  1. `<li><b>Changé</b> · la ligne de l’e-reporting dit sa cause et ce qu’il y a à faire, jamais « à transmettre » : la transmission se fait d’elle-même, chaque journée close partant à la plateforme agréée, et la ligne ne s’affiche que trois jours avant l’échéance d’une période qui n’est pas acceptée ; ici, la période est partie le 11/12 sans réponse de la plateforme ; les mots d’avant « la période d’e-reporting à transmettre avec sa date limite » ne valent plus (tableau-de-bord.md l. 63, QW18-1 ; facture-electronique.md l. 101 et l. 107).</li>`

### W18a-5 · « À faire » de la société, nomination déjà décidée : la ligne de l'e-reporting dit sa cause

- Pages :
  - `images-module-1d/images-module-09-E9.8-a-faire-nomination-deja-decidee.html` (part)
- Écran :
  - « Période d’e-reporting du 01/12 au 10/12 à transmettre avant le 20/12. » → « Période d’e-reporting du 01/12 au 10/12 transmise le 11/12, sans réponse de la plateforme, échéance le 20/12 : PILIQI la suit, rien à faire de votre côté. »
- Bande, à la fin de la bande de la page :
  1. `<li><b>Changé</b> · la ligne de l’e-reporting dit sa cause et ce qu’il y a à faire, jamais « à transmettre » : la transmission se fait d’elle-même, chaque journée close partant à la plateforme agréée, et la ligne ne s’affiche que trois jours avant l’échéance d’une période qui n’est pas acceptée ; ici, la période est partie le 11/12 sans réponse de la plateforme (tableau-de-bord.md l. 63, QW18-1 ; facture-electronique.md l. 101 et l. 107).</li>`

### W18a-6 · E-reporting, échéance dépassée : la période n'attend plus une clôture

- Pages :
  - `images-module-09/N9.6-e-reporting-periode-en-retard.html` (claude)
- Écran :
  - HTML : `<span class="pastille pastille--danger pastille--petite"><span class="pastille__point"></span>En retard</span><span class="apercu__raison">En attente de la clôture du 14/11/2027</span></span></td><td class="" data-l="Transmission">—</td>` → `<span class="pastille pastille--ok pastille--petite"><span class="pastille__point"></span>Déposée</span><span class="apercu__raison">sans réponse de la plateforme</span></span></td><td class="" data-l="Transmission"><span class="apercu__cell"><span class="nombre-fixe">TR-005569900-20271120-T1</span><span class="apercu__raison">le 21/11/2027</span></span></td>`
  - Retiré : « En attente de la clôture du 14/11/2027 » ; « En retard »
  - Ajout : « TR-005569900-20271120-T1 »
  - « Période d’e-reporting du 11/11 au 20/11 à transmettre avant le 30/11. » → « Période d’e-reporting du 11/11 au 20/11 transmise le 21/11, sans réponse de la plateforme, échéance le 30/11 : PILIQI la suit, rien à faire de votre côté. »
  - Consigne : l'alerte reste rouge, l'échéance étant dépassée, et le rappel de la sanction reste dessous ; la rangée garde « échéance dépassée » sous sa date.
- Bande, à la fin de la bande de la page, dans cet ordre :
  1. `<li><b>Changé</b> · la période du 11/11 au 20/11 n’attend plus la clôture du 14/11/2027 : la clôture automatique clôt chaque journée passé son minuit et rattrape les journées manquées, si bien qu’aucune période n’attend une clôture à son échéance ; « En retard · En attente de la clôture du 14/11/2027 » → « Déposée · sans réponse de la plateforme », partie le 21/11/2027 (TR-005569900-20271120-T1) et sans réponse à son échéance du 30/11 (caisse-et-clotures.md l. 47 ; facture-electronique.md l. 101 et l. 107).</li>`
  2. `<li><b>Changé</b> · la ligne de l’« À faire », en rouge dès le lendemain de l’échéance avec le rappel de la sanction, dit sa cause, jamais « à transmettre » : « Période d’e-reporting du 11/11 au 20/11 transmise le 21/11, sans réponse de la plateforme, échéance le 30/11 : PILIQI la suit, rien à faire de votre côté. » ; la ligne « Nouveau » d’avant, qui dit l’état « En retard » et la ligne « à transmettre », ne vaut plus ; l’état « En retard » ne se lit que dans « À rattraper », pour une société connectée après la date de son obligation (tableau-de-bord.md l. 63, QW18-1 ; facture-electronique.md l. 100).</li>`

### W18a-7 · E-reporting, période rejetée : la ligne de l'« À faire » dit le rejet

- Pages :
  - `images-module-09/N9.6-e-reporting-periode-rejetee.html` (claude)
- Écran :
  - « Période d’e-reporting du 11/11 au 20/11 à transmettre avant le 30/11. » → « Période d’e-reporting du 11/11 au 20/11 rejetée par la plateforme, échéance le 30/11 : rectifiez-la. »
- Bande, à la fin de la bande de la page :
  1. `<li><b>Changé</b> · la ligne de l’« À faire » dit sa cause, jamais « à transmettre » : « Période d’e-reporting du 11/11 au 20/11 rejetée par la plateforme, échéance le 30/11 : rectifiez-la. », en rouge, l’échéance étant dépassée, avec le rappel de la sanction (tableau-de-bord.md l. 63, QW18-1 ; facture-electronique.md l. 107).</li>`

### W18a-8 · « Ventes dans l’Union et e-reporting » : période pas encore transmise

- Pages :
  - `images-module-14/N14.4-ventes-dans-l-union-et-e-reporting-cabinet.html` (cabinet)
  - `images-module-14/N14.4-ventes-dans-l-union-et-e-reporting-expert-comptable.html` (claude)
  - `images-module-1d/images-module-14-N14.4-ventes-dans-l-union-et-e-reporting-expert-comptable.html` (copie de `images-module-14/N14.4-ventes-dans-l-union-et-e-reporting-expert-comptable.html`)
- Écran, sur chaque page qui porte le texte d’avant :
  - « À transmettre avant le 10/12 » → « Pas encore transmise · échéance le 10/12 »
  - HTML : `<span class="pastille pastille--attention"><span class="pastille__point"></span>À transmettre avant le 10/12</span>` → `<span class="pastille pastille--info"><span class="pastille__point"></span>Pas encore transmise · échéance le 10/12</span>`
  - HTML : `<span class="chip warn s">À transmettre avant le 10/12</span>` → `<span class="chip info s">Pas encore transmise · échéance le 10/12</span>`
  - Consigne : la première pastille est celle de la vue du cabinet, la seconde celle de la vue de l'expert-comptable et de sa copie ; chacune passe en bleu, la couleur de ce qui est à venir sans rien à faire.
- Bande, à la fin de la bande de chaque page de la section :
  1. `<li><b>Changé</b> · « À transmettre avant le 10/12 » → « Pas encore transmise · échéance le 10/12 », en bleu au lieu de l’orange : la période se transmet d’elle-même, chaque journée close partant à la plateforme agréée ; rien ne se transmet à la main ni n’est à faire (facture-electronique.md l. 101 et l. 107, QW18-1 ; ecrans.md l. 65).</li>`

### W18a-9 · E-reporting, période qui attend la clôture d'une journée : « Pas encore transmise »

- Pages :
  - `images-module-09/N9.6-e-reporting-attente-de-la-cloture.html` (claude)
- Écran :
  - HTML : `<span class="pastille pastille--attention pastille--petite"><span class="pastille__point"></span>À transmettre</span>` → `<span class="pastille pastille--info pastille--petite"><span class="pastille__point"></span>Pas encore transmise</span>`
  - Retiré : « À transmettre »
  - Ajout : « Pas encore transmise »
  - Consigne : la raison « En attente de la clôture du 30/11/2027 » reste sous la pastille, et l'échéance du 10/12/2027 dans sa colonne.
- Bande, à la fin de la bande de la page :
  1. `<li><b>Changé</b> · « À transmettre » → « Pas encore transmise », en bleu au lieu de l’orange, rien n’étant à faire : la période se transmet d’elle-même dès que toutes ses journées sont closes, la clôture automatique clôturant chaque journée passé son minuit, à l’heure de son territoire ; elle attend ici la clôture du 30/11 dans un établissement, son échéance du 10/12 se lisant dans sa colonne ; la ligne « Nouveau » d’avant qui dit « À transmettre » ne vaut plus (facture-electronique.md l. 101 et l. 107, QW18-1 ; caisse-et-clotures.md l. 47 ; ecrans.md l. 65).</li>`

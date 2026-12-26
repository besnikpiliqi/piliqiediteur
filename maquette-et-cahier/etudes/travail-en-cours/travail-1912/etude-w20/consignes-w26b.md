# Consignes du lot W26b (les 104 boutons restants du relevé 6)

Le relevé 6 (`W/travail/W25/releve-6.json`) garde 104 boutons qui n'ouvrent encore aucun écran : 103 visibles sur une page sans fenêtre ouverte, 1 dans une fenêtre. Chacun a sa décision dans `W/travail/W26/decisions-w26b.json` : 86 mènent à un écran déjà dessiné (47 dans leur partie, 39 dans une autre), 4 ne changent que l'affichage, 6 mènent à un écran nouveau de ce lot, et 8 sont refusés par une règle et disparaissent avec la correction de leur page (la cloche de X1, les entrées « Factures reçues », « Paie » et « Juridique » du menu de Jean P. sur deux pages, le « Corriger » du livre de police sur la page des contrôles). Le dessinateur dessine **5 pages nouvelles** et corrige **10 pages** ; il ne relie rien lui-même.

EC = `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/`. W = `/tmp/claude-0/s/776445562285/scratchpad/etude-w20/`. MC = `/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/`. Les règles sont dans `/home/user/piliqiediteur/.claude/rules/`, en lecture seule.

## Quand

W26b se dessine **après** le lot W26 (onglets « Paie et DSN », « Juridique », « Conseil et IS » des dossiers du cabinet), qui change des pages du cabinet (N13.4-*, R14.x, F16.17, F17.7-*, F17.12-*, N17.13-*). Avant de commencer, relis les pages de départ et les pages à corriger telles que W26 les a laissées : si W26 a changé une page à corriger, la correction se fait sur sa version d'après W26.

Avant le dessin, une fois W26 intégré dans la maquette cliquable (inventaires à jour), Claude note l'état d'avant :
`python3 -I /tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W26b/reindexer.py --noter`
(empreintes des pages de départ, des 10 pages à corriger, des galeries, du plan et des données fixes, et, pour chaque bouton des pages à corriger, sa place et sa décision, pour les lui rendre après la correction). Elle refuse si un inventaire ne lit plus sa page : relancer alors `inventaire.py` de la partie. Le dessinateur ne commence pas tant que `W/travail/W26b/avant-dessin.json` n'existe pas ; ensuite, les pages de départ ne changent plus, et chaque copie d'avant doit être la page notée.

## Interdits

Ceux de `W/consignes-w20.md` (section « Interdits »), sauf ce qui suit : ce lot **corrige sur place** les 10 pages de `pages_a_corriger` de `W/lots/W26b.json`, et aucune autre page existante.
- Avant de changer une page à corriger, garde sa copie exacte dans `W/travail/W26/avant/W26b/`, nommée par son chemin sous EC dont les `/` deviennent `__` (par exemple `images-module-13__N13.4-comptabilite-tenue-par-le-cabinet-controles.html`). Ne réécris jamais une copie déjà faite.
- Ne touche à aucun fichier `depart-*`, ni à `m01.js`, `piliqi-demo.html`, `maquette-et-cahier/maquette/`, aux cahiers 6 et 7, à `maquette-et-cahier/cahier/5-plan-de-construction.md`, aux données fixes des images, à aucun `index.html`, ni à rien sous MC. Aucun `git` qui écrit, aucun commit, aucune publication.
- Python avec `python3 -I` ; une longue recherche par `/usr/bin/rg` avec `timeout`. Efface chaque PNG intermédiaire dès qu'il est converti (le disque est limité).

## Règles d'écran

- Un geste que les règles permettent n'est jamais montré refusé ; un bouton qu'une règle refuse ne se montre pas.
- Aucune marque de travail à l'écran (classes `ajout`, `ajout-col`, `ajout-ligne`, `correction`, `correction--*`, `data-etiquette`) hors de la bande `<aside class="annotation">` ; enlève celles que la page de départ ou de fond porte sur ce que tu gardes.
- Aucune citation de règle ni de question dans les textes de l'écran (ni « … .md l. 12 », ni « (Q17.2) ») : seulement dans la bande.
- Le mot « magasin » ne s'écrit jamais. Les tableaux tiennent à 1 280 px sans défilement de côté.
- Un écran déjà dessiné pour un autre compte se reprend tel quel en changeant seulement ce qui dépend du compte (nom, rôle, société, menu, gestes que ses droits permettent).
- Bande d'une page nouvelle : la forme de `consignes-w20.md` (« Construire une page nouvelle », point 5), première ligne « Nouvel écran » avec la citation de sa règle.
- Bande d'une page corrigée : ajoute en tête de sa liste `<li><b>Changé</b> · <ce qui a changé, en une phrase> (<fichier de règle> l. <n>).</li>` et ôte les lignes de la bande qui décrivaient ce qui a disparu. Une page corrigée suit les mêmes règles d'écran qu'une page nouvelle : enlève aussi les marques de travail qu'elle portait déjà à l'écran (F16.17 et F17.7-F16.17 ont des lignes `correction correction--ligne` avec `data-etiquette`).

## Pages nouvelles (5)

Construction, captures et LISEZMOI comme dans `consignes-w20.md` (« Construire une page nouvelle », « Captures et LISEZMOI »). Chaque écran est décrit dans `W/lots/W26b.json` (`ecrans`), avec sa page de départ, son compte, ses modèles et `liens_attendus`.

### W26b-1 · `images-module-2/X1-inscription-close-telecharger-mes-donnees.html` (partie 2, fenêtre)

- Compte : J. Lambert, compte d'une inscription close de SARL Garage Lambert.
- Fond : recopie de `images-module-1d/images-module-2-X1-inscription-close.html` (« Inscription close le 05/12/2027 », boutons « Télécharger mes données », « Votre profil », « Déconnexion »).
- Par-dessus, la fenêtre « Télécharger mes données » reprise de `images-module-1d/images-module-2b-P16-profil-telecharger-mes-donnees.html` (C. Ferrand) : ce que contient le fichier (identité, adresses, connexions, appareils de confiance, acceptations des conditions), formats JSON et PDF, tous deux cochés comme sur la fenêtre du profil, mot de passe actuel avec « Afficher le mot de passe », « Annuler » et « Télécharger ». Rien de la société (ni clients ni documents : il n'y en a aucun).
- Règles : `connexion-et-securite.md` l. 59 ; `inscription-et-verification.md` l. 50.
- Liens (`W/lots/W26b-liens.json`) : « Annuler », « Fermer » ou « × » → `depart` ; « Télécharger » → `affichage` ; les cases et le champ → `affichage`.
- Boutons qui y mènent : n° 0 (page X1-inscription-close) et n° 2 (page du menu du compte, après sa correction W26b-C1).

### W26b-2 · `images-module-17/N17.10-impots-et-taxes-depot-note-expert-comptable-declare.html` (partie 17, après)

- Compte : Jean P., expert-comptable déclaré de SARL Troc Multimédia (« JP Jean P. Expert-comptable · Cabinet Voisin »).
- Départ : bouton « Enregistrer le dépôt » de la fenêtre `images-module-1d/images-module-17-N17.10-noter-un-depot-fenetre-expert-comptable-declare.html` (liasse fiscale 2027, accusé `accuse-liasse-2027-troc.pdf`).
- Fond : recopie de `images-module-1d/images-module-18-F18.8-N17.10-impots-et-taxes-expert-comptable-declare.html` (dernière version de la page de Jean P., menu de `images-module-1d/REF-5-menu-expert-comptable-declare.html`, entrée « Impôts et taxes » allumée).
- Changements : la ligne « Liasse fiscale 2027 (2065 et annexes) » lit « Déposée le 12/05/2028 par Jean P. · accusé en pièce jointe », état « Faite », comme la ligne de la même échéance sur `images-module-1d/images-module-17-N17.10-impots-et-taxes-depot-note.html` (J. Masson) ; bandeau de réussite court « Dépôt noté : liasse fiscale 2027. ». Rien d'autre ne change : les autres lignes restent celles du fond, comme sur le modèle de J. Masson, même si leurs dates (décembre 2027) précèdent ce dépôt ; ne les « corrige » pas, l'incohérence est signalée à part.
- Enlève de l'écran la citation « (Q17.2) » et les marques `ajout` que porte le fond.
- Règle : `cabinets.md` l. 83.
- Liens : « Noter un dépôt » → `17:N17.10-noter-un-depot-fenetre-expert-comptable-declare`.

### W26b-3 · `images-module-17/N17.12-charge-validee-collaboratrice.html` (partie 17, après)

- Compte : Inès B., collaboratrice comptable du dossier 0633 Lebrun Mobile.
- Départ et fond : recopie de `images-module-17/F17.12-R14.2-charges-collaboratrice.html`, bouton « Valider » de la ligne « Transport de marchandises · Fret Express (transitaire) N° FE-27-4410 » (222,00 € TTC, TVA 37,00 €, soit 185,00 € HT).
- Changements : la ligne passe « ✓ Validée · Validée par le cabinet » et son bouton devient « Corriger » ; « Charges validées en 2027 » 51 884,40 € · 117 charges validées ; « TVA récupérée » 9 537,43 € ; « À valider » 1 ; la case de novembre de « Transport de marchandises » passe au vert si elle était orange ; bandeau de réussite court « Charge validée : Transport de marchandises, Fret Express (FE-27-4410). ».
- Règles : `charges-et-tva.md` l. 20 et l. 46.
- Liens : le « Corriger » de la ligne validée → `14:R14.2-fenetre-corriger-une-charge`.

### W26b-4 · `images-module-14/R14.1-fenetre-encaissements-carte-troc-nantes.html` (partie 14, fenêtre)

- Compte : Inès B., collaboratrice comptable du dossier 0655 Troc Multimédia.
- Fond : `images-module-14/R14.1-fenetre-poser-une-question-apres.html` (bouton « TK-NTE-2027-008041 » du suivi des pièces).
- Fenêtre de la forme de `images-module-14/R14.1-fenetre-encaissements.html`, qui montre les pièces d'un autre client : « Carte bancaire du 23/11/2027 », Troc Multimédia, Nantes · Talensac, TK-NTE-2027-008041, 189,00 €, un paiement ; pièce « Traitée », « Remettre à traiter », « Poser une question », « Fermer » (état et pied de `R14.1-fenetre-rachat`).
- Règle : `cabinet-hors-des-etablissements.md` l. 23.
- Liens : « Fermer » → `depart` ; « Remettre à traiter » → `affichage` ; « Poser une question » → `14:R14.1-fenetre-poser-une-question`.

### W26b-5 · `images-module-14/R14.1-fenetre-reglement-du-deposant.html` (partie 14, fenêtre)

- Même compte, même fond (bouton « DV-NTE-2027-0031 »).
- Fenêtre de la forme de `images-module-14/R14.1-fenetre-paiement-du-rachat.html` : « Règlement du déposant n° DV-NTE-2027-0031 », facture du dépôt-vente au nom d'Étienne Gaillard (360,00 €, sans TVA), contrat de dépôt signé (dépôt n° 31), puis le règlement (360,00 €, virement, 08/11/2027), sans caisse ; ni numéro de pièce d'identité, ni rien du livre de police ; « À traiter », « Marquer traitée », « Poser une question », « Fermer ».
- Règle : `cabinet-hors-des-etablissements.md` l. 19 et l. 20.
- Liens : « Fermer » → `depart` ; « Marquer traitée » → `affichage` ; « Poser une question » → `14:R14.1-fenetre-poser-une-question`.

## Pages corrigées (10)

Chaque page de `pages_a_corriger` de `W/lots/W26b.json` dit ce qui change (`ce_qui_change`), ce qui doit disparaître (`doit_disparaitre`) et apparaître (`doit_apparaitre`), et sa règle. Après la correction, recapture ses quatre images avec `cap-lot.sh ECH-W26b <son dossier> <son nom>`.

### W26b-C1 · `images-module-2/X1-inscription-close-menu-du-compte.html`

Redessine la page sur le fond de `images-module-1d/images-module-2-X1-inscription-close.html` (pas de cloche), menu du compte ouvert dans l'en-tête avec seulement « Télécharger mes données », « Votre profil » et « Déconnexion » (forme du menu du compte ouvert de `26:E26.2-menu-du-compte-societe-ouvert`). « Inscrire la société de nouveau », « Me déconnecter » et la cloche disparaissent (`inscription-et-verification.md` l. 50). Garde le `<title>` de la page. Liens, dans `W/lots/W26b-liens-pages-corrigees.json` (même forme que `W26b-liens.json`, lu par `integrer.py corrigees`) : « Télécharger mes données » → `2:X1-inscription-close-telecharger-mes-donnees`, « Votre profil » → `2:P3-profil-inscription-close`, « Déconnexion » → `2:C1-connexion`. Une entrée par bouton, dans l'ordre de la page : si un libellé paraît deux fois (dans la page et dans le menu ouvert), il a deux entrées.

### W26b-C2 à C6 · menu de Jean P. (expert-comptable déclaré)

Pages : `images-module-03/N3.9-veille-et-mises-a-jour-vue-expert-comptable-declare.html`, `images-module-14/N14.2-tva-ca3-notee-vue-expert-comptable-declare.html`, `images-module-14/E14.1-menu-du-compte-expert-comptable-declare.html`, `images-module-14/E14.1-fenetre-ajouter-une-charge-expert-comptable-declare.html` et sa page `-apres`.

Remplace leur menu de gauche par celui de `images-module-1d/REF-5-menu-expert-comptable-declare.html`, à l'identique : « TR TROC MULTIMÉDIA SIREN 006 679 310 · Bonjour · Ventes et achats · Échanges · Charges · TVA · Impôts et taxes · Comptabilité · Pièces · Contrôles · Banque · Justificatifs · Rémunérations · Associés et dividendes · Télécharger les documents · La société · Règles fiscales 2027.4 Veille et mises à jour ». L'entrée allumée reste celle de la page. « Factures reçues », « Paie » et « Juridique » disparaissent (`ecrans.md` l. 99, `cabinets.md` l. 84). Rien d'autre ne change. Aucun lien à écrire : les entrées du menu se relient d'elles-mêmes.

### W26b-C7 à C10 · contrôle du livre de police vu par le cabinet

Pages : `images-module-13/N13.4-comptabilite-tenue-par-le-cabinet-controles.html`, `images-module-16/F16.17-controles-ecart-du-rapprochement.html`, `images-module-17/F17.7-F16.17-controles-ecart-du-rapprochement.html`, `images-module-17/F17.7-N13.4-comptabilite-tenue-par-le-cabinet-controles.html`.

Dans « Stock et occasions », la ligne « Livre de police (rachats à des particuliers) · Rachat n° 2027-147 du 26/11/2027 : pièce d'identité du vendeur non enregistrée · Corriger » devient « Rachats à des particuliers · Chaque rachat a son bon de rachat signé », satisfaisante, sans bouton, dans la forme des autres lignes satisfaisantes de la page. Les compteurs deviennent « Satisfaisants 8 · À surveiller 3 · Anomalies 0 ». Un rachat sans pièce d'identité est refusé et le cabinet ne voit ni le livre ni la pièce (`livre-de-police-et-occasion.md` l. 34, `cabinet-hors-des-etablissements.md` l. 19).

## Captures, LISEZMOI, porte

- Captures depuis EC, 12 noms au plus par appel, un appel par dossier : `cd /tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W26b <dossier> <noms sans .html…>`. Les pages corrigées se recapturent aussi. Aucune alerte « contraste » ni « TROP HAUTE » ne doit rester dans `/tmp/claude-0/s/776445562285/scratchpad/dessin-1d/ECH-W26b/rapport-cumule.json`.
- LISEZMOI : `EC/images-module-1d/LISEZMOI-ECH-W26b.md`, en-tête exact `| Id | Dossier | Page | Titre | Compte | Sorte | Ce qui se montre | Règles |`, une ligne par page nouvelle et par page corrigée (Sorte `fenêtre`, `après` ou `corrigée`).
- Porte du dessin (elle remplace `porte-w20.py` pour ce lot et en fait tous les contrôles) :
  `flock /tmp/claude-0/s/776445562285/scratchpad/etude-w20/verif/porte.lock python3 -I /tmp/claude-0/s/776445562285/scratchpad/etude-w20/verif/porte-lot-w26b.py --dessin`
  Elle doit dire « 0 problème ». Elle vérifie aussi le contenu de chaque page (textes exigés et interdits), la ligne « Changé » en tête de bande, le menu ouvert de C1, le menu de REF-5 (C2 à C6), les compteurs (C7 à C10), les alertes de capture (contraste et page trop haute partout ; défilement de côté et élément hors de l'écran à 1 280 px) et, avec `--dessin`, que les galeries, le plan, les données fixes et le moteur sont ceux de l'état noté. Avant le dessin, elle échoue sur les 5 pages à dessiner, les 10 pages à corriger, les deux fichiers de liens, le LISEZMOI et l'état d'avant à noter.

## Après le dessin (Claude, pas le dessinateur)

O = `/tmp/claude-0/s/776445562285/scratchpad/etude-w20/outils/integrer.py`, R = `/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W26b/reindexer.py`, C = `/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W25/controle-propositions.py`, P = `/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W25/reporter-propositions.py`, D = `/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W26/`.

1. Pages dans la maquette cliquable : `python3 -I O galeries W26b`, puis `python3 -I O preparer W26b` (inventaires des parties 2, 14 et 17 refaits, liens de `W26b-liens.json` posés), puis l'inventaire des autres parties des pages corrigées : `cd MC && python3 -I inventaire.py 03`, de même pour 13, 14 et 16.
2. Index des 104 décisions remis à jour (chaque décision désigne son bouton par page, zone, libellé, rang et contexte ; un bouton dont le contexte noté ne se retrouve plus est dit introuvable, jamais pris au hasard) : `python3 -I R`, puis `python3 -I R --ecrire`. Les « laisser » dont le bouton a disparu passent dans `D/decisions-w26b-resolues.json`.
3. Décisions d'avant des pages corrigées rendues à leurs boutons (leurs index ont bougé) : `python3 -I R --recaler`, puis `python3 -I R --recaler --ecrire`, qui écrit `D/decisions-w26b-recalees.json`.
4. Lecture des deux fichiers de décisions (la commande qui lit `decisions-w26b.json`) : `python3 -I C D/decisions-w26b.json` (avant le dessin, elle compte 6 fautes : les cibles des pages nouvelles ; après, 0) et `python3 -I C D/decisions-w26b-recalees.json` (0 faute).
5. Report et liens : `python3 -I P D/decisions-w26b.json D/decisions-w26b-recalees.json --ecrire` (les « laisser » ne se reportent pas), puis `python3 -I O corrigees W26b` (liens de `W26b-liens-pages-corrigees.json`), puis `python3 -I O appliquer`, `relier.py` et l'assemblage, comme pour W25.
6. Porte complète, sans `--dessin` : elle vérifie en plus que chaque page est dans l'inventaire et la galerie, qu'aucune erreur du moteur ne touche une page du lot, que les décisions recalées et les 104 décisions sont appliquées et que chaque « hors » a son lien dans `_reliure.json`, et qu'aucun bouton des pages nouvelles et corrigées ne reste sans écran.

## Ton compte rendu

Court, en français : le résultat de la porte `--dessin` ; les pages créées et corrigées ; ce que tu as dessiné au plus simple faute de règle ; ce que tu n'as pas pu faire.

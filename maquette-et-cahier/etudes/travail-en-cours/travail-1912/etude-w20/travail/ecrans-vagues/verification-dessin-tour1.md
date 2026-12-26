# Vague A, tour 1 : vérification indépendante du dessin avant le commit

Maquette : commit 9e5a6807 (branche claude/sauvegarde-maquette-cahier), règles : 84734c3d. Rien n'a été changé hors de `scratchpad/verif-vague-a/tour1/` et de ce rapport ; ni commit, ni envoi, ni publication. `git status` de la maquette : 67 743 entrées avant et après la vérification, HEAD 9e5a6807.

Scripts et sorties : `scratchpad/verif-vague-a/tour1/scripts/` (commun.py, balayage.py, liens_menus.py, ventes_autres.py, figees.py, listes.py, parcours.py, diffs.py, images.py, citations.py, ecran.py) et `scratchpad/verif-vague-a/tour1/o-*.txt|json`, `diffs/<id>.txt`.

## Verdict

Aucun défaut bloquant : le commit de la vague A peut se faire. Seule la section G de la porte reste (93 liens à relier dans la maquette cliquable, attendu après le dessin). Les points non bloquants sont listés en fin de rapport.

## 1. Porte

- `verif/porte-lot-w29.py` : sha256 c23c0350937422b58684922bd0a58df319045ab1f926815cd12f69b42c44e840, inchangé avant et après.
- Lancée une fois, sous `flock verif/porte.lock`, sortie dans `tour1/o-porte-lot-w29.txt` : A 0, B 0, C 0, D 0, E 0, « Reste à dessiner » 0, F 0, G 93 liens à relier ; TOTAL 93 (0 à dessiner, 0 à retirer, 93 à relier) ; code de sortie 1, dû à G seule.
- Le fichier des empreintes que la porte réécrit à chaque passage garde la même empreinte avant et après (sha256 6cd38549…7ffbc8).

## 2. Balayage indépendant de toute la maquette

4 789 pages HTML lues hors `depart-*` (4 805 avant le dessin, moins les 16 pages retirées), par un analyseur HTML à moi (`balayage.py`, `liens_menus.py`, `ventes_autres.py`).

- « moi-même ici » : 73 pages, toutes hors vague A : 25 variantes figées, 37 pages de la vague B, 8 de la vague C, et les 3 pages PR6 du cabinet (`images-module-1d/images-module-2c-PR6-…`, `images-module-1d/images-remises-p1-p2-PR6-…`, `images-module-2c/PR6-…`), que W28 retire (vague C, questions.md Q3 et Q6). Vague A : 0 (129 avant le dessin).
- Menus du propriétaire d'une entreprise : 1 621 pages de propriétaire, 179 avec un groupe « Ventes ». 41 n'ont pas « Caisse » en tête : 2 figées, 36 de la vague B, 2 de la vague C, et `images-module-22/N22.2-api-et-webhooks-etablissement-webhooks.html` (page de l'API refusée, à retirer, questions.md Q2). Vague A : 0. Une seconde méthode (expressions régulières) donne le même ensemble ; aucune page à groupe « Ventes » sans compte lisible.
- Pages retirées : aucun lien HTML vers l'une des 16 pages ni vers leurs images ; aucune ne reste sur le disque. Leurs noms ne figurent plus que dans 15 mentions de comptes rendus passés (`LISEZMOI-ECH-U26.md`, `-W29b.md`, `-W15a.md`, `-P.md`, `-C.md`), qui restent tels quels (Q27). Toutes les cibles locales de tous les `index.html` existent.
- E-reporting (W27i, 14 entrées) : aucune page de la vague A ne dit plus « à partir des Z de caisse » ni « tickets Z de caisse » à l'écran ; la citation de l'ancienne phrase ne reste que dans la bande (« Changé · « à partir des Z de caisse » devient … »). Restent 11 pages hors vague A : l'original figé `images-module-03/E3.12…` et 10 pages renvoyées à la vague C.
- Contrôles d'écran sur les 224 pages (`ecran.py`, `o-ecran.txt`) : chaque bande (`<aside … annotation …>`, présente sur les 219 pages hors index) est ôtée avant la recherche, et chaque marque est cherchée partout dans la page. Résultat : ni « magasin », ni `data-etiquette`, ni classe `ajout`, `correction`, `marque`, `marque--…` ou `fi-prop` hors de la bande, ni citation de règle ou de question à l'écran : 0 problème. Deux cas sont écartés, qui sont l'écran voulu : les pastilles « Proposée » et « À cocher ? » des tuiles d'activité (`marque-proposee` : activités « proposées d'après le code d'activité », activites-et-limites.md l. 18) et le logo du site public (`class="marque"` vers SP1).
- Citations de règles dans les bandes des 219 pages hors index (`citations.py`, 1 578 citations) : toutes tombent sur une ligne non vide d'un fichier de règles à 84734c3d, sauf une citation déjà là avant le dessin (point non bloquant 9). Lignes relues à la main : comptes-et-equipe.md l. 31 à 36 et l. 103, caisse-et-clotures.md l. 18, 39, 40, 52, 82, 84, facture-electronique.md l. 35, 37, 100, 101, comptabilite-cloture-banque-et-tresorerie.md l. 47, 49, 51, 53, tableau-de-bord.md l. 26, paiements-et-avoirs.md l. 31, demonstration.md l. 24, api-et-webhooks.md l. 16, societe-et-etablissements.md l. 18 et 45 : chacune dit ce que la bande lui fait dire.

## 3. Pages corrigées tirées dans tous les lots

### Différences avec la copie « avant »

54 entrées comparées à leur copie « avant » (`P29/avant/<lot>/`), dans les 11 lots, texte visible, menus, bande et HTML séparés (`tour1/diffs/<id>.txt`) : W29a-C1, C2, C4, C11, C16 ; W29b-C5, C8, C10, C13 ; W29c-C1, C6, C7, C10, C12, C20, C22 ; W29d-C4, C6, C15, C16, C18, C24, C25 ; W29e-C9, C11, C17, C19 ; W29f-C1, C2, C4, C9, C18, C19 ; W29g-C1, C4, C18, C20 ; W29h-C1, C2, C24 ; W29i-C2, C5, C7, C10, C13, C19 ; W29j-C1, C2, C9, C12 ; W27i-C1, C4, C18, C24.

- Chaque consigne de chaque entrée est faite, et le menu de chaque page qui en a un est exactement son `menu_cible` (« Caisse » entre « La société »/« #Ventes » et « Clients »).
- Les lignes de bande demandées sont là, et les lignes à effacer sont effacées (« Retiré · « Caisse » … », « Ajout · pas de « Nouveau paiement » … », « Correction proposée · F6.10 … », citation de comptes-et-equipe.md l. 32 récrite en « l. 32 et l. 33 »).
- Les frises d'inscription passent de 6 à 5 étapes (CSS `repeat(5)`, temps 3fr et 2fr, barre de 5 traits), celles de création d'un établissement de 4 à 3, avec « Ensuite : Récapitulatif ».
- Les blocs « Votre vente » s'ôtent, et le champ du mot de passe se place avant « Créer » avec son aide.
- Les raccourcis « Caisse » et « Nouvelle facture » s'ajoutent, ainsi que « Fermer ma caisse » grisé avec sa bulle (W29i-C5) et « Nouveau paiement N » (W29i-C7, W29j-C12).
- W29i-C2 : l'écran est vu par R. Diallo, avec son menu de vendeur, sans « Avoir » ni « Contre-passer », comme l'entrée le demande et comme le disent les données fixes (l. 43).
- Les citations mortes sont remplacées comme la préparation l'a décidé (comptabilite.md l. 104 devient comptabilite-cloture-banque-et-tresorerie.md l. 51, api-et-webhooks.md l. 21 devient l. 16, « LISEZMOI.md l. 29 à 35 » devient « LISEZMOI.md, partie « Données » »).
- Les marques de travail (`ajout`, `data-etiquette`, cadres pointillés, encadré « Proposé ») sont ôtées sans toucher au texte.
- Hors des consignes, trois sortes de changements, tous décidés ou consignés sauf le style de W27i-C1 :
  - (a) CSS ajouté dans le `<style>` de la page. J'ai rendu la page à 9e5a6807 et la page actuelle dans les mêmes conditions (`o-alertes-avant-apres.txt`) :
    - W29d-C25 : contrastes de 2,43 à 3,67 en clair et en sombre, et « élément hors de l'écran : TABLE » à 1 280 px ; après le dessin ne reste que « texte coupé ? », et le CSS de la variante est celui de sa page vivante W29d-C24, déjà tel à 9e5a6807 ;
    - W29d-C24 : « élément hors de l'écran : TABLE » à 1 280 px, levée ;
    - W29i-C7 : en-tête du tableau hors de l'écran à 1 280 px, levé ;
    - W29j-C12 : défilement de côté (scrollWidth 1 373) et en-tête hors de l'écran à 1 280 px, levés ;
    - W27i-C24 (SP3) : contraste de 1,05 en clair (« Essayez PILIQI sans inscription. », « Inscrire ma société ») et page trop haute à 390 px, levés ;
    - ces cinq pages suivent la décision de la préparation (alerte déjà là que la porte refuse, levée dans le `<style>` de la page) ;
    - W29j-C2 : aucune alerte que la porte compte à 9e5a6807 ; le tableau est resserré pour qu'aucun montant ne se coupe, décision consignée (coordination-dessin.md l. 43, LISEZMOI-ECH-W29j.md) ;
    - W27i-C1 : aucune alerte que la porte compte, ni à 9e5a6807 ni sur la page actuelle privée du style ajouté ; c'est un changement de présentation hors consigne, que rien ne consigne (point non bloquant 2).
  - (b) W29g-C16 à C19, fenêtre « Refuser » : point non bloquant 1.
  - (c) W29j-C1 et W29g-C20 : exceptions consignées dans coordination-dessin.md (bloc « Retiré » du menu du compte ôté, « Seul ce qui est encadré est nouveau. » ôté).

### Images

`df -h /` avant les captures : 3,5 Go libres, et 3,5 Go après.

71 pages hors index, tirées dans les 11 lots : les 49 pages hors index des 54 entrées ci-dessus (les 5 autres, W29b-C10, W29c-C7, W29d-C15, W29d-C18 et W29i-C10, sont des index, sans image), et 22 variantes ou pages vivantes de plus. Je les ai rendues moi-même avec `dessin-26b/outils/cap.js` : Chromium (canal « chromium »), 1 280 et 390 px, clair et sombre, échelle 2, fr-FR, Europe/Paris, page entière. Les PNG sont allés dans `tour1/tmp-png/`, effacés après chaque dossier. Chaque rendu a été comparé pixel à pixel à la WebP de la maquette (`images.py`, `o-images.json`).

- Sur les 284 images, les tailles sont identiques et 0 pixel diffère (seuil : 24 sur un canal). Les images sont donc à jour et montrent la page telle qu'elle est.
- Vu à l'œil : B-equipe (clair, 1 280), N6.10-caisses vue par S. Haddad (sombre, 1 280), L3-lien-confirmation (clair, 390), N9.4-refuser-sans-motif (clair, 1 280), et le haut de SP3 avant et après (même rendu, même police).
- Alertes du rendu, relues sur les 71 pages, une fois le rendu fini :
  - « texte coupé ? », déjà là et admis ;
  - « élément hors de l'écran », seulement à 390 px (en-têtes de tableaux passés en cartes, bulles, pastilles) ; la porte ne le compte qu'à 1 280 px ;
  - pour SP3, les erreurs de console de la police en `file://`, les mêmes que dans le rapport du dessin.
- Aucune alerte de défilement de côté ni d'élément hors de l'écran à 1 280 px : les tableaux tiennent à 1 280 px.

## 4. Variantes figées

30 variantes figées (champ `figees`) et 37 autres pages exclues d'un lot : octets égaux à 9e5a6807 et aux empreintes, absentes de `git status`, images inchangées (0 problème, `o-figees.txt`). Aucune copie `depart-*` changée ou nouvelle ; m01.js, piliqi-demo.html, `maquette/` et `cahier/` sont intacts.

## 5. Listes du commit

`a-commiter-vague-a.txt` 1 122 lignes, `a-retirer-vague-a.txt` 90, `hors-commit-vague-a.txt` 66 531. Aucun doublon, listes disjointes deux à deux, union égale à `git status` (67 743 : ' M' 1 041, ' D' 90, '??' 66 612). Détail : `o-listes.txt`.

- À commiter :
  - 0 problème : tout existe, rien n'est effacé, ni figé, ni `depart-*`, ni défendu ;
  - chaque page d'entrée et ses 4 images sont là, ainsi que les 9 documents de module et `donnees-fixes-des-images.md` ;
  - aucune image n'est plus ancienne que sa page ;
  - les fichiers en plus sont les 11 comptes rendus `LISEZMOI-ECH-W27i.md` et `-W29a.md` à `-W29j.md`, et `site-public/LISEZMOI.md` (idée 51 récrite pour SP3, comme W27i-C24).
- À retirer :
  - les 16 pages et leurs 52 images (les trois copies 1d de C1, C2 et B-cocher-je-vends n'en avaient pas : coordination-dessin.md l. 7) ;
  - 16 PNG périmés de `images-module-1` (B-equipe, B-autorisations-*), cités par aucune page ;
  - les 6 tranches 390 px de SP3, devenues une image par mode ;
  - tous en ' D', chacun copié octet pour octet dans `retires/vague-a/`.
- Hors commit :
  - `essai-factures-recues` (21 fichiers non suivis) ;
  - le cache de `etudes/controles` (3 fichiers) ;
  - `etudes/travail-en-cours` (66 507 fichiers non suivis, écrits pour la dernière fois avant le dessin) ;
  - 0 problème.

## 6. Documents des modules

Les 9 documents de module : ni « moi-même ici », ni nom de page retirée (les touches « N22.3 » de module-22 sont d'autres pages N22.3). `remise.json` se lit. Compteurs suivis : index du module 2 de 97 à 95 écrans et de 388 à 380 images ; index 1b de 12 à 11 pages. `donnees-fixes-des-images.md` l. 43 (R. Diallo, « Avoirs : créer » décochée au 01/11/2027) s'accorde avec W29i-C2 ; l. 47 : point non bloquant 5.

## 7. Parcours

- Inscription (`o-parcours.txt`) : les 29 pages de la vague A disent toutes 5 étapes (Activité, Entreprise, Propriétaire, Établissements, Confirmation) et « Étape N sur 5 » (A2 = 2, A3 = 3, L1 = 4, L3 = 5), avec la barre de 5 traits dont N faits et les temps « Votre demande » puis « Après votre e-mail ». Les index des modules 2 et 2b suivent (« Le lien · étape 4/5 »).
- Création d'un établissement : les 6 pages de la vague A disent « Étape N sur 3 » (Répertoire Sirene, Activités, Récapitulatif), comme E24.5 et E8.8/F8.2. Les originaux figés gardent « sur 4 », sans qu'on y touche. L'index du module 1 suit (« Créer un établissement · étape 3, Récapitulatif » ; « Temps 2 · création, étape 3, et territoires »).

## Points non bloquants

1. W29g-C16 à C19 (fenêtre « Refuser » d'une facture reçue) : changements en plus des consignes de l'entrée, faits par le dessin, écrits dans `LISEZMOI-ECH-W29g.md` (décision de Claude, option recommandée) et notés dans coordination-dessin.md pour C18 et C19.
   - L'aide « Liste de l'annexe 7 des spécifications externes. Les motifs permis pour un refus restent à vérifier dans la norme XP Z12-012. » devient « Les motifs sont ceux de la liste officielle des motifs de refus. ». C'était une note de travail à l'écran, contraire à facture-electronique.md l. 35.
   - La précision « Le taux de TVA des chargeurs est de 20 %, la ligne indique 10 %. » devient « 10 smartphones reçus, la facture en compte 12. », avec le motif QTE_ERR sur C16 et C17. La facture DM-2027-118452 n'a qu'une ligne de 12 smartphones à 20 %.
   - Sur C18 et C19, aucun motif n'est plus choisi, l'erreur « Choisissez le motif du refus. » s'affiche et le code n'est plus en erreur. La bande de la page disait déjà « Aucun motif choisi : le refus est refusé en alerte claire », et l'écran la contredisait.
   - Ces changements rendent l'écran juste, mais aucune ligne de bande ne les nomme. Je les garde (décision de Claude, option recommandée) : ils lèvent une note de travail et une contradiction entre l'écran, sa bande et la facture. Il faut les montrer à l'éditeur sur la page de revue, et en tenir compte au reliage (section G).
2. CSS ajouté dans le `<style>` de la page, sans toucher au contenu :
   - Lèvent une alerte déjà là que la porte refuse, vérifiée par mon rendu de 9e5a6807 (contraste AA, tableau hors de l'écran ou défilement de côté à 1 280 px, page trop haute à 390 px) : W29d-C24 et C25, W29i-C7, W29j-C12, W27i-C24. Sur W29d-C25, les couleurs des boutons, des liens et des pastilles changent un peu : la variante reprend le CSS de sa page vivante. C'est la décision de la préparation.
   - W29j-C2 : tableau resserré pour un montant coupé, décision consignée (coordination-dessin.md l. 43).
   - W27i-C1 : marges de 5 px dans les cellules du tableau à partir de 1 024 px. Cela ne lève aucune alerte : ni la page à 9e5a6807 ni la page actuelle privée de ce style n'en ont que la porte compte. C'est un changement de présentation hors consigne, consigné nulle part ; il est sans effet sur le contenu, et le tableau tient à 1 280 px avec ou sans lui. On peut le garder, ou l'ôter à un prochain tour.
3. W29b-C8 et C13 (L3) : le bloc récapitulatif « Votre vente » et son « Modifier » s'ôtent, mais la bande n'a que la ligne de la frise, que le lot proposait seule ; aucune ligne « Retiré » ne nomme ce bloc.
4. Les 6 tranches de SP3 sont rangées sous `retires/vague-a/maquette-et-cahier/en-cours/site-public/`, alors que les autres retraits sont sous `retires/vague-a/<chemin relatif à en-cours>`. Les fichiers sont gardés et identiques à HEAD ; seul le rangement diffère (noté dans coordination-dessin.md l. 7).
5. `donnees-fixes-des-images.md` l. 47 dit encore « Je vends moi-même ici » pour Claire D. (Cabinet Exemple), comme les 3 pages PR6 du cabinet : c'est le travail de W28a, vague C (Q27).
6. Six pages d'inscription de la vague C (`A1-inscription-type`, `A1-inscription-type-choisi`, `A1-inscription-type-refus`, `A2-cabinet-code`, `A2-inscription-cabinet`, `A3-inscription-proprietaire`) montrent encore 6 étapes avec « Votre vente ». C'est un désaccord passager avec les pages de la vague A, jusqu'à la vague C (Q19).
7. Restent hors de la vague A, comme prévu par recouvrements.tsv :
   - 37 pages de la vague B et 8 de la vague C avec « moi-même ici » ;
   - 36 pages de la vague B et 2 de la vague C dont le menu du propriétaire n'a pas « Caisse » en tête ;
   - 10 pages de la vague C qui disent encore « Z de caisse » pour l'e-reporting ;
   - la page de l'API N22.2, à retirer (Q2).
8. Section G : 93 liens à relier dans la maquette cliquable, dont `parties/_global.json`, qui nomme encore C1-refus-caisse-ouverte, C2-refus-mot-de-passe, L2-lien-vente et L2-lien-vente-mot-de-passe. C'est attendu après le dessin.
9. Citation morte déjà là à 9e5a6807 et hors des consignes : « developpement.md l. 35 » (ligne vide ; la partie « Vitesse » est aux l. 34 à 36) dans la bande des 13 pages du site public, dont SP3 (W27i-C24). Elle est à corriger dans un lot à venir.
10. Déjà là, et sans effet sur l'écran ni sur les liens :
    - l'en-tête de l'index du module 1 annonce « 20 écrans, 80 images », alors qu'il y a 26 liens ;
    - les compteurs des LISEZMOI sont ceux de leur date ;
    - un commentaire CSS invisible « Étape 2 sur 4 » reste dans des pages du module 1.

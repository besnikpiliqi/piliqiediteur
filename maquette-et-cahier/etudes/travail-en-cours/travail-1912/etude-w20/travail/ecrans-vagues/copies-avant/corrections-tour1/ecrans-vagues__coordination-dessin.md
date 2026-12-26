# Vague A : coordination après le dessin

Maquette au commit 9e5a6807, rien de commité ni de poussé. Porte `verif/porte-lot-w29.py` inchangée (sha256 c23c0350937422b58684922bd0a58df319045ab1f926815cd12f69b42c44e840).

## Ce qui a été fait

1. Retraits : les 16 pages de la section F et leurs images, plus les 16 PNG périmés de `images-module-1` (`B-equipe` et les trois `B-autorisations-*`, remplacés par des images webp, cités par aucune page), soit 84 fichiers déplacés dans `scratchpad/retires/vague-a/<chemin relatif à en-cours>`. Les 6 tranches d'images de SP3 retirées par W27i sont sous `retires/vague-a/maquette-et-cahier/en-cours/site-public/`. Les trois copies 1d des pages C1, C2 et B-cocher-je-vends des remises n'avaient pas d'images.
2. Documents : les 9 documents mis à jour par `vague-a-outils/documents_a_jour.py --appliquer`. Un changement ajouté à l'outil avant (LISEZMOI du module 2, « Six étapes en deux temps » devient « Cinq étapes », demandé par W29a) : 109 changements au lieu de 108, `--essai` OK. Un changement de plus fait à la main après l'outil : ligne 3 du LISEZMOI du module 22, « 86 pages » et « 344 images » deviennent « 85 pages » et « 340 images » (la somme des titres par lot valait 86 avant le retrait de N22.3) (décision de Claude, option recommandée). Les index des modules 1, 2 et 22 montrent un autre nombre d'images que leur LISEZMOI, écart d'avant la vague, non recalculé.
3. `donnees-fixes-des-images.md` l. 43 (R. Diallo) : « Avoirs : créer » cochée jusqu'au 31/10/2027, décochée par S. Haddad le 01/11/2027 (F6.10), comme le dit la bande de F6.10 (décision de Claude, option recommandée). La ligne est complétée en place : aucun numéro de ligne ne bouge.
4. Liens : recherche des noms des pages retirées dans les `.html`, `.md`, `.json`, `.js`, `.txt`, `.tsv` et `.csv` de `en-cours` : plus que cinq comptes rendus `LISEZMOI-*.md`, sans lien. Aucun index à corriger.

Copies « avant » : `travail/ecrans-vagues/copies-avant/coordination/` (documents, outil, consignes) et `scratchpad/retires/vague-a/documents-avant/`.

## Porte

```
== A. Montants : 0 problème(s)
== B. Consignes justes avant le dessin : 0 problème(s)
== C. Pages corrigées : 0 problème(s)
== D. Liens et documents : 0 problème(s)
== E. Écrans : 0 problème(s)
== Reste à dessiner : 0 page(s) (pas encore dessiné)
== F. Reste à retirer (coordinateur) : 0 page(s)
== G. Reste à relier (maquette cliquable, après le dessin) : 93 lien(s)
TOTAL : 93 (dont 0 à dessiner, 0 à retirer et 93 à relier)
```

Code de sortie 1, dû à la seule section G.

## Nombres et listes (dans `travail/W29-proprietaire-vend/`)

- 224 entrées de lot, dont 5 index ; 219 pages recapturées.
- `a-commiter-vague-a.txt` : 1 122 fichiers (listes des 11 lots, moins les 6 tranches de SP3 déplacées, plus les 9 documents et `donnees-fixes-des-images.md`). Chaque fichier existe et a changé ; chaque entrée hors index a sa page et ses quatre images ; aucun fichier gelé, aucune variante figée.
- `a-retirer-vague-a.txt` : 90 fichiers suivis par git, absents de la maquette.
- `hors-commit-vague-a.txt` : 66 531 fichiers (essai des factures reçues du 13/12 : 21 ; cache des contrôles du 21/12 : 3 ; copie de sauvegarde `etudes/travail-en-cours` : 66 507).
- Les trois listes sont disjointes et couvrent tout `git status --porcelain -uall`.

Un seul commit pour toute la vague : W29b montre les images de W29f, l'index du module 1 celles de W29c.

## Points des lots acceptés ou inscrits

- W29j-C1 : le bloc « Retiré » du menu du compte est ôté avec son séparateur ; le garder sans marque laisserait à l'écran une note de travail qui nomme les autres établissements (décision de Claude, option recommandée). La bande garde ses deux lignes « Retiré ».
- W29j-C2 et C8 : correction de présentation des tableaux (montants, dates et numéros coupés), faite au passage, écart à « rien d'autre ne change » (décision de Claude, option recommandée).
- W29g-C20 : exception acceptée, « Seul ce qui est encadré est nouveau. » ôté de la bande (décision de Claude, option recommandée).
- W29g-C18 et C19 : un paragraphe d'erreur de plus dans la fenêtre, à prendre en compte au reliage (section G).

## Reste (hors des lots, rien modifié)

Maquette, pour un lot suivant :

- `images-module-09/N9.6-e-reporting-attente-de-la-cloture.html` et son index : « En attente de la clôture », contraire à `facture-electronique.md` l. 101.
- `site-public/SP1-accueil.html` (vague B) : « E-reporting : ce que la clôture déclare » ; `cahier/9-site-public` garde l'ancienne phrase de l'idée 51.
- `images-module-2/A2-diffusion-partielle.html` et `L1-lien-diffusion-partielle.html` (avec TEXTES.md et LISEZMOI.md) : adresse du courrier recommandé contraire à `inscription-et-verification.md` l. 25. À corriger ensemble par deux entrées d'une vague suivante, avec le texte des pages de la version 2 (décision de Claude, option recommandée).
- A3 de la version 1 (quatre pages, vivantes) : trois règles de mot de passe, sans les deux voies (`connexion-et-securite.md` l. 62 et l. 65). Ouvrir une entrée qui reprend le bloc « Choisissez l’une des deux voies » de la version 2, met 6 points dans le champ de la page des erreurs, ajoute la ligne de bande et recapture, plutôt qu'une note au LISEZMOI (décision de Claude, option recommandée).
- « leurs activités et leur vente » : pages V1 (modules 2, 2b, 1d), E24.8, N24.11, TEXTES.md et LISEZMOI.md du module 2.
- Adresse de L. Fontaine : `exemple.fr` et `mobile-express.example` selon les pages.
- `images-module-1d/REF-1-menu-proprietaire-espace-de-la-societe.html` : « Avec votre cabinet » au lieu de « Mon cabinet ».
- `images-module-1d/LISEZMOI-D.md` (compte rendu passé, hors des 9 documents) : l. 16 et l. 30 disent encore l'ancien état de S. Haddad.
- `images-module-26/F26.20-menu-du-compte-panneau-administrateur.html` : bloc « Retiré » qui nomme les autres établissements.
- `images-module-2c/PR5-lecture-seule-cede.html` : message de refus et « Reconnaître ce navigateur » différents de ses copies.
- F6.8 : texte différent de `caisse-et-clotures.md` l. 40 ; numéros d'avoirs AV-MTR-2027-000034 et 000035 différents des données fixes ; rôle coupé dans le bouton du compte (« Vendeur · établissement Montreuil »).
- `images-module-09/LISEZMOI.md` : motif de refus et bouton grisé différents des pages.
- Fenêtres PR4 « Retirer » : le voile s'arrête à une hauteur d'écran.

Vague elle-même :

- 93 liens à relier dans la maquette cliquable (section G ; `lots/W29-liens.json`, boutons ôtés) ; au reliage, les 24 cibles « MTR » du tableau de bord de Rennes et le raccourci « Caisse » mènent à Rennes.
- `lots/W29d.json` à compléter (C15 et C18, index des modules 1 et 1b) et `lots/W29c.json` complété à la main : relancer le générateur des lots perdrait ces ajouts.
- `images-remises-p1-p2/remise.json` : relancer `scratchpad/rm/fin.py` effacerait les changements.

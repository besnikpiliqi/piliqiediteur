import sys
p='/tmp/claude-0/s/776445562285/scratchpad/notes/notes/REPRISE-2026-11-23.md'; s=open(p).read()
i=s.index('**En ce moment : le site public en bleu**'); j=s.index('**Maquette cliquable en ligne : version 23**')
s=s[:i]+'''**En ce moment : le site public en bleu** (`nouveau-piliqi.md`, « Site public, aspect et comparaison »). Dossier `.../scratchpad/site-bleu/` :
- `site/` : les 21 pages au nouvel aspect, l'accueil SP1 (accepté par l'éditeur), SP2 à SP11, SP13, SP14 et les pages légales N9 à N12 ; `images/`, `polices/`, `favicon.svg`. Les pages se font depuis `src/pages/` (contenu), `src/commun.css` et `src/icones.svg` par `construire.py` ; la tête, le pied et les styles viennent de SP1. `src/legales.py` fait N9 à N12 depuis les pages de la maquette, avec leurs faits (hébergeur, double authentification, partie « L'abonnement »).
- Contrôles, à 0 défaut : `voir.sh PAGE…` (construit, débordements à 1280, 1024, 720 et 390 px, contrastes clair et sombre, vues dans `coup/`), `caches.js` (texte recouvert), `essai-prix.js` (calculateur de SP8), `src/liens.py ADRESSE-DE-LA-MAQUETTE` (fait `vitrine/`, le site à une seule adresse, et vérifie liens et ancres). Une classe propre à une page ne reprend jamais un nom de classe de l'accueil (`scene`, `tete`).
- À l'accord de l'éditeur sur ces pages : les copier dans `en-cours/site-public/` (N9 à N12 dans `en-cours/images-module-2b/`, chemins des images et des polices ajustés), refaire leurs captures, réécrire `etudes/aspect-du-site/principes.md` et `en-cours/site-public/LISEZMOI.md`, mettre à jour la page de revue 9p4m1fkW59tD2HxmamGJrN. SP12 ne se refait pas et aucune page n'y mène.
- Restent verts : l'inscription (A2) et la connexion (C1), écrans du logiciel. À confirmer par l'éditeur : « Stockage » à 5 € HT.

'''+s[j:]
a='- **Site public** : 13 pages dessinées'; k=s.index(a); e=s.index('\n',k)+1; s=s[:k]+s[e:]
open(p,'w').write(s); print(len(s))

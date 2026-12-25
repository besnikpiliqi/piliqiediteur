# Site public de PILIQI : principes d'aspect

Les règles de `.claude/rules/` priment sur ce fichier. Le modèle est l'accueil, `en-cours/site-public/SP1-accueil.html` : ses styles, sa tête et son pied servent à toutes les pages.

En une phrase : le bleu de PILIQI en grandes surfaces, le vrai logiciel montré net, une police de titre forte, une touche de jaune, peu de mots.

## Couleurs

| Jeton | Sert à | Clair | Sombre |
|---|---|---|---|
| `--bleu` | haut des pages, bandes fortes, boutons | `#4f46e5` | `#4f46e5` |
| `--bleu-fort` | bandes dans le bleu, survol | `#4338ca` | `#4338ca` |
| `--lavande`, `--pale`, `--pale-2` | fonds doux, pastilles | `#c7d2fe`, `#eef2ff`, `#e0e7ff` | `--pale-2` : `#262357` |
| `--nuit` | textes sur le jaune, cartes sombres | `#1e1b4b` | `#1e1b4b` |
| `--soleil` | une seule touche par bloc : pastille, point, trait | `#ffc53d` | `#ffc53d` |
| `--fond`, `--surface`, `--bande` | page, cartes, bandes teintées | blanc, blanc, `#eef2ff` | `#0c0b22`, `#17153a`, `#14123a` |
| `--encre`, `--texte`, `--lien` | titres, texte, liens | `#15133b`, `#45446b`, `#4338ca` | `#f3f3ff`, `#c0c0e4`, `#a5b4fc` |
| `--bord` | filets | `#dcdff7` | `#2f2c63` |

- Le vert reste aux écrans du logiciel montrés en image.
- Contraste mesuré texte par texte, clair et sombre : 4,5:1 pour le texte, 3:1 pour les grands titres et les contours utiles.

## Polices

- Titres : Red Hat Display, 700 à 800, serrés. Texte : Inter, 16 à 18 px. Rien sous 14 px. Une police de repli réglée évite tout saut à l'affichage.

## Mise en page

- Haut de page en bleu plein : un titre court, une phrase, deux boutons, une image du sujet.
- Une section, une idée : titre, phrase, puis le vrai écran, une liste courte ou trois cartes. Bandes blanches et teintées en alternance, un appel bleu à la fin.
- Deux blocs côte à côte parlent du même sujet ; chaque image a son propre texte.
- Une fonction payante porte son étiquette « Avec « … » », qui mène à la page « Abonnements ».
- Menu fixe en haut, sans script ; sous 1200 px, un bouton « Menu ». Pied en colonnes, avec les pages légales.
- Téléphone : une colonne, l'image juste après le titre, aucun défilement de côté.

## Images

- Captures du vrai logiciel, recadrées sur ce que dit le texte, en `.webp`, une claire et une sombre. Jamais de photo ni d'image d'un autre site.

## Vitesse et accès

- Aucune requête vers un autre site. Polices en avance, images sous l'écran chargées au défilement, largeur et hauteur écrites.
- Animations courtes, coupées quand l'appareil demande moins de mouvement.
- Clavier partout, contour de focus visible, textes de remplacement sur les images.

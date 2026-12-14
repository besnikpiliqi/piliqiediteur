# Vérification du cabinet (7 bis.2), modernisée : pages et images

Les 17 écrans de « Vérification du cabinet » de `images-module-2c/` redessinés dans l'aspect des écrans modernes (décision du 10/12/2026) : cartes, icônes, états et chiffres mis en valeur, peu de texte, explications dans des bulles « i », gestes groupés. Ces écrans fixent l'aspect de l'espace du cabinet (barre du haut, menu, cartes) que les parties 13 à 18 reprendront.

Le fond ne change pas : mêmes états, mêmes phrases métier, mêmes règles. Chaque page commence par un bandeau d'annotation dont le premier point, « Modernisé », dit ce qui change dans l'aspect, suivi des points de fond (F4, F6, F7, F9, A…, Q…, notes, sources).

Ouvrir `index.html` pour voir toutes les pages. Chaque page existe en 4 images WebP sans perte, échelle 2 : `<nom>-<clair|sombre>-<1280|390>.webp`. Les images `depart-*.webp` (aspect d'avant) sont copiées de `images-module-2c/` sous le même nom, pour les pages qui en ont une.

Feuilles de style : celles de la maquette, `module-1.css`, `module-2.css` et `module-3.css` ne changent pas ; `module-2d.css` (dans ce dossier) ajoute seulement ce qui manquait. Chaque page est autonome : aucun script, aucun appel extérieur, police Inter intégrée, icônes SVG en ligne ; les fenêtres ouvertes sont dessinées sur la page restée derrière, rendue `inert`.

Données fictives : Cabinet Exemple, SIREN 009 900 119 (la clé de Luhn passe, correction F6), Claire D., n° d'inscription 14-0042871, conseil régional Auvergne-Rhône-Alpes, dates à partir du 07/12/2026 comme sur les pages d'origine.

## Ce qui est commun à toutes les pages

- Barre du haut « Espace du cabinet » et menu complet du cabinet (Tableau de bord, Collaborateurs, Vérification, Identité, Clients, Télécharger les documents, Journal d'audit ; Portefeuille, À traiter, Échéancier, Messagerie ; groupe Clients ; groupe Cabinet avec « Règles fiscales 2027.4 / Veille et mises à jour »). F8 reste une proposition : « Collaborateurs » est gardé dans le menu, F8 est noté dans le bandeau de VC1 pour la partie 13.
- Le titre orange « Proposé · cahier des charges » et la note « Le sélecteur Qui regarde… » du menu actuel de la démonstration ne sont pas dessinés : ce sont des éléments de la démonstration seule.
- Teinte du cabinet : bleu ciel (bouton principal et repère actif), pour le distinguer de la société et de l'établissement ; « Fait » reste vert, « Refusé », « Suspendu », « Résilié », « Révoqué » rouge.
- Carte « Où en est votre cabinet » : quatre repères (société validée, code d'activité contrôlé 69.20Y ou 69.20Z, inscription au tableau de l'Ordre vérifiée, cabinet actif), chacun « Fait », « En attente », « À faire » ou « Refusé », une pastille « n sur 4 » en haut à droite, puis une ligne sur ce que le cabinet peut faire (corrige F5). Dessous, deux cartes : Code d'activité (code en grand, NAF rév. 2 ou NAF 2025, date de contrôle) et Inscription au tableau de l'Ordre.
- Q16, choix (a) : une revérification par an ; la date s'écrit « Revérifiée le … » ou « Relu le … » (choix nommé dans le bandeau de `VC2-verification-cabinet-verifiee`).
- Les bulles « i » sont fermées sur les images ; leur texte, tiré de `cabinets.md` et `inscription-et-verification.md`, est dans les pages. Elles sont dessinées ouvertes dans `VC2-bulle-inscription`.

## Les 17 pages d'origine

| Page | Ce qu'elle montre | Ce qui change dans l'aspect |
|---|---|---|
| `VC1-verification-cabinet-v2` | Cabinet validé, code 69.20Z contrôlé le 07/12/2026, inscription vérifiée (corrections F4, F6, F7, F8, F9). | Version fine et fidèle : une carte d'en-tête avec la phrase F5 (corrigée par A15 en VC2), le code en grand, le n° d'inscription et le conseil régional en deux repères. |
| `VC2-verification-cabinet-69-20Y-attestation` | Code 69.20Y (comptabilité), attestation à déposer. | Les quatre repères, le code en grand, la pastille « À faire ». |
| `VC2-verification-cabinet-verifiee` | Tout est « Fait », cabinet actif, 4 sur 4. | Quatre repères verts, ligne sur ce que le cabinet peut faire. |
| `VC3-courrier-attente` | Courrier recommandé parti, code à saisir. | Chronologie, destinataire, saisie du code, « Le courrier n'arrive pas ? ». |
| `VC3-courrier-epuise` | Courriers épuisés, dépôt de pièces proposé. | Même disposition, alerte et geste de dépôt. |
| `VC4-declarer` | Fenêtre « Déclarer l'inscription » (jamais dessinée avant). | Fenêtre sur la page restée derrière (`inert`). |
| `VC4-ordre-a-declarer` | « À déclarer », bouton « Déclarer l'inscription » au propriétaire seul (A17). | Repère « À faire », bouton bleu. |
| `VC4-ordre-a-reverifier` | SIREN corrigé par l'éditeur : code d'activité à contrôler de nouveau, inscription à vérifier de nouveau (A16, A17). | Deux repères « À faire » et les deux cartes qui le disent. |
| `VC4-ordre-en-attente` | Inscription déclarée, en attente de l'éditeur, geste « Modifier ». | Repère « En attente » (orange). |
| `VC4-ordre-introuvable` | Inscription introuvable. | Repère « Refusé », motif (exemple) dans une alerte rouge, gestes « Corriger » et « Déposer l'attestation ». |
| `VC4-ordre-radiee` | Inscription radiée. | Alerte rouge et repère « Refusé ». |
| `VC5-code-en-attente` | Cabinet pas encore validé, code d'activité à contrôler. | Bandeau, repères « En attente » et « À faire ». |
| `VC6-cabinet-suspendu` | « Suspendu le 02/12/2027 » ; « Vos liens restent, sans aucun accès. » (A18). | Bandeau rouge, repère « Cabinet actif » rouge ; la ligne « ce que le cabinet peut faire » est retirée. |
| `VC6-cabinet-resilie` | Cabinet résilié. | Idem, en « Résilié ». |
| `VC6-cabinet-revoque` | Cabinet révoqué. | Idem, en « Révoqué ». |
| `VC7-membre-a-declarer` | Vue d'un membre du cabinet : inscription à déclarer, lecture seule (Q17 a). | Pas de bouton ; la carte dit que le propriétaire seul déclare. |
| `VC7-membre-verifiee` | Vue d'un membre : tout est vérifié. | Idem, repères verts. |

Départs : 16 pages ont leur image `depart-*` (32 fichiers) ; `VC4-declarer` n'en a pas.

## Les 7 états ajoutés

Gestes dont la fenêtre ou l'écran n'était dessiné nulle part. Chaque état est signalé « État ajouté » dans l'index et dans son bandeau.

| Page | Ce qu'elle montre |
|---|---|
| `VC2-bulle-inscription` | Les bulles « i » ouvertes (cabinet, code d'activité, inscription), à 1280 et 390. |
| `VC3-code-expire-bientot` | Code du courrier qui expire bientôt (pendant de V4). |
| `VC3-nouveau-courrier` | Fenêtre « Demander un nouveau courrier » (pendant de V5). |
| `VC3-depot-de-pieces` | Fenêtre de dépôt de pièces (pendant de V7). |
| `VC3-piece-deposee` | Pièce déposée, en attente de l'éditeur (pendant de V8). |
| `VC4-modifier` | Fenêtre « Modifier » l'inscription déclarée. |
| `VC4-attestation` | Fenêtre « Déposer l'attestation » (code 69.20Y). |

## Textes écrits en plus (à relire)

- Textes des bulles « i » : cabinet, code d'activité, inscription (d'après `cabinets.md`).
- Titres des bandeaux : « Votre cabinet est suspendu », « … résilié », « … révoqué » ; en VC5 : « Votre cabinet n'est pas encore validé » et « Le courrier recommandé part une fois son code d'activité contrôlé. »
- Textes d'introduction des fenêtres nouveau courrier, dépôt de pièces et attestation.
- Motif de « Introuvable » : un exemple.
- La liste des conseils régionaux de l'Ordre n'est pas dessinée : le champ « Conseil régional » est montré, la liste n'est pas déroulée.

## Vérifications

Les 24 pages ont été contrôlées à 390 px, en clair et en sombre : pas de défilement latéral, rien de coupé, contrastes lisibles, aucun appel extérieur, aucun script, police Inter chargée. Le seul point signalé par l'outil de contrôle à 390 px est le texte des bulles « i » fermées, qui n'est pas peint.

## Balayage des données du 14/12/2026

- Gardé volontairement · le code 69.20Z (NAF rév. 2) reste dans 1 page, parce qu’elle montre exprès un code NAF rév. 2 (le répertoire en donne encore un, ou la règle cite « 69.20Y ou 69.20Z ») : VC1-verification-cabinet-v2.
- Images · 1 page recapturée sur 1 modifiée (4 images, mêmes variantes qu’avant : clair et sombre à 1 280 et à 390 px, clair seul pour les pages « tel qu’il est », WebP sans perte, mêmes noms) : VC1-verification-cabinet-v2.

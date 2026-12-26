# Partie 1c · menus selon l'autorisation (journal d'audit retiré) · rapport

Début 02:56 UTC, fin 03:05 UTC, soit environ 9 minutes (20/12/2026).

## Ce que contient la partie
54 pages venues de 17 dossiers (`images-module-2`, `2b`, `2c`, `2d`, `04`, `09`, `10`, `11`, `15`, `17`, `18`, `20`, `21`, `22`, `23`, `24`, `25`). Ce sont les pages corrigées de F1.1 : chacune est une page d'une autre partie, au menu sans « Journal d'audit ». Elles se répartissent entre 17 comptes d'exemple. 3 pages retirées sont écartées. La partie n'a donc pas de parcours propre : 10 pages seulement se suivent par les liens (voir plus bas).

## Éléments (1 391 cliquables)
- Décidés mécaniquement : 936 (dont 3 menus « Comptabilité » remplacés ensuite par un élément).
- Décidés par règle de clé : 285 éléments, par 84 règles. Ce sont les entrées de menu et les cartes de société : 71 « hors », 13 « page ».
- Décidés par élément : 170. Les 152 contenus à décider ont d'abord été **repris des parties d'origine** (04, 09, 11, 17, 20, 23, 24, 2, 2b), par le script `outils/reprise.py`, qui lit leur `decisions.json` et apparie par libellé et rang. Les autres, à la main : E25.8, N10.6 (numéros de documents), « Voir tous les contrôles », VS1 « Revérifier », E21.3 « Préparer les pièces ». Une cible qui n'est pas une page de 1c devient « hors » avec `cible_hors`.
- Scripts d'aide : `outils/generer.py` (écrit `decisions.json`), `manuel.py`, `reprise.py`, `graphe.py` (atteignabilité), `q.py`, `ctx.py`, `parcours.js`.

## Marques construites
Liens 150, dont « Autre exemple » 2 ; hors 1 022 ; à dessiner 17 boutons (8 écrans) ; affichage 196 ; sans effet 4.
Le « au plus proche » est unique : « Revérifier auprès de l'INSEE » (VS1 attente) mène à VS1 validée, même compte.

## Menus (règle 7, même compte seulement)
- L. Fontaine (Mobile Express) : « Tableau de bord » et la carte de la société vont à E24.6 ; Écritures, Grand livre, Lettrage, Immobilisations, Tenue de l'exercice et Clôture vont aux pages N11.x. Le groupe « Comptabilité » mène à N11.1 (3 menus mécaniquement « hors » remplacés).
- A. Morel, C. Lemoine et N. Bernard : la carte de la société mène à leur propre tableau de bord de la partie.
- Les autres entrées sont « hors ». Aucune page de 1c ne les montre pour ce compte ; l'écran existe pour un autre compte du même côté, et `cible_hors` le désigne. Les pages visées sont des candidats à relire lors de la passe sur toute la maquette. Les plus incertains : « Justificatifs » de S. Marchetti → 16:N16.1 (« Pièces »), « Portefeuille » de Paul R. → 13:R13.3-dossiers-membre.

## Pages atteignables depuis « Commencer » (E24.6, tableau de bord de L. Fontaine)
**10 / 54** par les seuls liens. 55 / 55 depuis l'index. Les autres pages se suivent par groupes de comptes. Chaque menu ne montre que les entrées de sa page : Banque, Clôture ou Facture électronique ne s'ouvrent qu'à l'intérieur de leur groupe. Les écrans de transmission (T1 à T7), les pages VS1/VC7 et les pages des autres sociétés n'ont aucun lien entrant d'une autre page de la partie.

## Écrans à dessiner (8 écrans, 17 boutons)
| Écran | Pages / boutons | Classement |
|---|---|---|
| Modification d'un fournisseur de la société (formulaire rempli) | N4.1 admin (« Modifier » ×7), N4.2 admin, N20.3 | manque pour la maquette seulement (`catalogue.md` l. 85-86 donne les autorisations ; la fenêtre « Nouveau fournisseur » donne les champs) |
| Création de la démonstration de la société | F11.4 « Créer ma démonstration » | manque pour la maquette seulement (`demonstration.md`) |
| Aperçu du PDF de la description du FEC | N11.1 | maquette seulement |
| Aperçu du PDF des comptes annuels arrêtés | N11.11 | maquette seulement |
| Aperçu du PDF du livre-journal | N11.2 | maquette seulement |
| Fichier des opérations de la banque | N11.7 « Télécharger » | maquette seulement |
| Aperçu du PDF du tableau des immobilisations | N11.8 | maquette seulement |
| Confirmation « vérifié après appel » d'une alerte | E24.6 et E25.8 | **manque pour le code** : `catalogue.md` l. 105 décrit la case d'appel et la confirmation par le propriétaire, pas ce geste sur une carte de l'administrateur |

Les cinq téléchargements ont été repris tels quels des parties 11 et 24. Si l'éditeur les tient pour de simples fichiers, ils deviennent « affichage ».

## Contradictions vues entre pages
- Le rôle de L. Fontaine s'écrit de trois façons : « Administrateur · SAS Mobile Express », « Administrateur de tous les établissements » et « Administrateur, tous les établissements · SAS Mobile Express ». Le moteur les tient pour le même compte, mais le menu varie selon la page (« Intégrations » seulement sur certaines).
- N4.1 et N4.2 (administrateur) montrent « Archiver » ; `catalogue.md` l. 85 dit que la personne autorisée à gérer les fournisseurs « ne l'archive ni ne la restaure jamais ». **À vérifier.**
- E24.6 et E25.8 (carte « À confirmer » du compte bancaire), vues par un administrateur, montrent « Confirmer » et « Vérifié après appel », alors que `catalogue.md` l. 105 réserve la confirmation au propriétaire (N20.3 a bien une page « administrateur »). **À vérifier.**
- E24.6 « Voir » (dernière carte, notification Stripe gardée) mène à 23:E23.11, qui est un « journal d'audit du paiement en ligne », alors que F1.1 retire le journal d'audit aux administrateurs. Repris de la partie 24, à relire.

## Résultats
- `verifier.py 1c` : **RÉSULTAT : OK**, 0 « à décider ».
- Contrôle au pixel (E24.6 et T2-transmission-refus, 390 et 1280 px, clair et sombre) : 1 page sur 8 captures diffère, de 11 px sur 2,9 millions (écart max 3).
- Parcours cliqué (Playwright, sous verrou, facteur 1) : Commencer → Comptabilité → Grand livre → Lettrage → Clôture de l'exercice → Tableau de bord, sans erreur. Les 19 entrées « hors » du menu sont grisées, `title="Hors de cette partie"`.

## Ce qui a gêné
- La règle 7 laisse en « à décider » les menus d'un compte qui n'a aucune page de la partie (une grande part des 452 éléments) : il faut les décider « hors » avec une cible d'un autre compte, sans moyen de vérifier la cible. Ce sont des suggestions.
- Le menu de chaque page n'ouvre que son propre groupe (Comptabilité, Facture électronique…), ce qui limite les liens entre pages de la partie. Le seul gain de connexité vient d'un lien manuel du même compte (« Comptabilité » → N11.1).

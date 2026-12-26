# Rapport · partie 1b (journal d'audit, identité, fiche d'établissement, premier mot de passe)

Début 03:26:13 UTC, fin 03:29:55 UTC : **environ 3 min 40 s** (`date -u`).

## Éléments
- 361 éléments cliquables, 10 pages (états corrigés de petites parties : audit E1.1 ×3, identité E1.2 ×2, aperçu du ticket, fiche E1.3 et F1.4, premier mot de passe D1.2, menu F1.1). Mécaniques : 287 (80 %) ; par règle (12 clés) : 27 ; par élément : 47 (générateur `outils/gen.py`).
- Marques : lien 28 (aucun « Autre exemple »), hors 237, à dessiner 4 boutons (2 écrans), affichage 91, sans effet 1.
- Commencer : `E1.1-journal-d-audit-periode-et-export`.
- Atteignables depuis « Commencer » : **3 / 10** (E1.1 période, E1.1 export en préparation, E1.2 identité). Les autres sont des pages d'un autre compte (C. Ferrand, H. Perrin, M. Joseph, C. Lemoine : aucun lien de contenu n'y mène, le menu ne change pas de compte) ou des états de la même page atteints par un geste d'affichage : le menu « Exporter » (`summary` natif du navigateur, il s'ouvre au clic) et la case « Société en liquidation » (case à cocher, pas un élément cliquable du moteur).

## Choix à relire
- Lignes du journal : le bouton « Afficher » est au bout de sa ligne. Les lignes de facture électronique mènent à la partie 09 (fiche de facture rejetée, détail d'une période d'e-reporting, facture reçue en litige / refusée) ; les trois lignes de connexion (route d'audit avec identifiant) restent sur le journal, sans vue détaillée dessinée.
- « CSV » et « XLSX » : la page « Export en préparation ». Les liens d'un `summary` ne sont pas permis par le moteur (un `a` dans un `summary` casse l'affichage : « Details » apparaît) : « Exporter » reste « affichage ».
- Menus : Établissements de S. Haddad / C. Lemoine → partie 09 ; Identité et Journal d'audit de C. Ferrand → parties 07 et 09 (autre société d'exemple) ; Identité et Journal d'audit de S. Haddad → pages de la partie.
- Fiche d'établissement : Fermer → partie 24, Céder → partie 19, Annuler → partie 1 (`A-etablissements`).
- Aperçu du ticket (caisse de Montreuil dessous) : « Retour d'un ticket » → avoir (06), « Nouveau client » → 04, « Fermer » → la caisse de la partie 05 ; les ajouts de ligne et la recherche de client sont « affichage ».
- Premier mot de passe : « Choisir mon mot de passe » → tableau de bord de Lyon (11), « Me déconnecter » → connexion (2), politique de confidentialité → 21.

## Écrans à dessiner (2 écrans, 4 boutons), tous « manque pour la maquette seulement »
- Changer le SIRET d'un établissement (E1.3 et F1.4) : `societe-et-etablissements.md` dit ce qu'il fait (contrôle Sirene, effet le jour même).
- Ne plus indiquer l'établissement comme principal (confirmation) : même remarque.

## Contradictions / remarques
- La page E1.1 annonce « 1 à 24 sur 24 résultats » et en montre 24 lignes : cohérent.
- Aucune autre contradiction vue entre pages (montants, dates, libellés).

## Contrôles
- `verifier.py 1b` : **RÉSULTAT : OK**, 0 « à décider », 361 éléments.
- Pixels (E1.1 période, E1.1 menu ouvert, E1.2 aperçu du ticket ; 390 et 1280 px, clair et sombre : 12 paires) : 6 identiques ; les autres de 21 à 80 px (écart max 2 à 69), sauf `E1.2-facture-mention-liquidation` à 1280 px sombre : 4 416 px, écart max 35 (zone des boutons de la caisse sous la fenêtre).
- Parcours Playwright sous `flock` (`outils/parcours.js`) : Exporter → XLSX → Exporter → CSV → menu Identité → Enregistrer → menu Journal d'audit : OK. Une capture (`controle/parcours-fin.png`).

## Gêne rencontrée
Lier un `summary` casse la page construite (un `a` dans un `summary` fait apparaître le « Details » par défaut) ; essayé, vu à la comparaison au pixel, retiré.

## Lot W15 (20/12/2026)

### Pages ajoutées
N1.1-etablissements-indiquer-comme-principal, N1.2-etablissements-changer-de-siret (fenêtres sur la liste des établissements du propriétaire CF), N1.3-equipe-redonner-l-acces (fenêtre sur l'équipe de Lyon, compte LY).

### Décisions ajoutées (75 éléments, `"lot": "W15"`)
- Fond des trois fenêtres : « Gérer » → F1.4 (Lyon exact, les autres lignes « autre exemple »), « Changer de SIRET » → N1.2 (Lyon exact, autres « autre exemple »), « Indiquer comme principal » → N1.1 (idem), « Redonner l'accès » → N1.3 (idem), « Fermer l'établissement », « Céder », « Rouvrir » → hors (24:E24.5-fermer…, 19:E19.9-ceder-etablissement, 24:E24.5-rouvrir…), menu de LY → hors 11:E11.1-tableau-de-bord-de-lyon, Fermer/Annuler d'une fenêtre → hors 1:A-etablissements (N1.3 : hors 1:B-equipe), « Rôle et autorisations » → hors 1:B-autorisations-vendeur/observateur.
- Confirmations (« Changer de SIRET », « Indiquer comme principal », « Redonner l'accès ») → à dessiner : liste après l'opération.

### Éléments reliés à une nouvelle page (page, bouton : avant → après)
- E1.3-fiche-etablissement-exploitation-du-fonds et F1.4-a-modification, « Changer de SIRET » : à dessiner → N1.2.
- Ces deux mêmes pages, « Établissements » (fil d'Ariane) : lien mécanique vers l'autre fiche (devenu ambigu avec les nouvelles pages) → hors 1:A-etablissements.
- **À relier dans la partie 1 (hors de mon périmètre)** : A-etablissements, boutons « Changer de SIRET » (#37, 42, 48, 58), « Indiquer comme principal » (#43, 49, 59) et B-equipe « Redonner l'accès » (#40, 46, 52) : ils doivent mener aux pages N1.1/N1.2/N1.3 de la partie 1b.

### À dessiner restant
4/2 avant le lot → 14/8 écrans. Tous « **manque pour la maquette seulement** » : liste des établissements après changement de SIRET / d'établissement principal ; équipe après « Redonner l'accès » ; « Créer un compte », « Suspendre » (3), « Retirer de la société » (3), « Nommer responsable » (2) de l'équipe de Lyon (mêmes écrans à dessiner qu'en partie 1). Aucun « manque pour le code » relevé.

### Pages atteignables depuis « Commencer »
Les trois nouvelles pages ne le sont pas (« Commencer » est la page d'audit du compte administrateur, les fenêtres s'ouvrent depuis la fiche d'un établissement du propriétaire). Chaque nouvelle page est atteinte par un vrai bouton depuis E1.3/F1.4/liste (partie 1b : 3/13 atteignables depuis « Commencer », inchangé).

### Contrôles
- `verifier.py 1b` : **RÉSULTAT : OK**, 0 « à décider » (549 éléments).
- Pixels (N1.2-etablissements-changer-de-siret, 4 vues) : 3 vues sur 4 avec 16 à 21 pixels différents dans l'en-tête / la barre du haut (écart max 3 sur 255), même bruit déjà relevé aux lots précédents ; aucun défilement horizontal, aucune erreur de page.
- Parcours cliqué (Playwright, sous verrou, départ E1.3 : la page de départ de la partie n'y mène pas) : « Changer de SIRET » → N1.2 : OK ; « Annuler » → marque « hors » de la partie 1 (#sans-effet) : OK. Capture : `controle/W15-parcours-fin.png`.

### Rejouer
Appliquer `python3 -I parties/1b/outils/w15.py` après le générateur de la partie ou après `inventaire.py` (statique, idempotent : il retire d'abord ses entrées `"lot": "W15"`, puis rétablit en tête de `regles`, avec `remplace: true`, les décisions antérieures que les nouvelles pages ont fait basculer en mécanique, sauf celles que le lot change exprès) ; puis `construire.py`, `verifier.py`. États d'avant le lot : `sauvegardes-moteur/avant-w15/1b/`.

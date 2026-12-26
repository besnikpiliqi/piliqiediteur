# Rapport · partie 13 (espace du cabinet : accueil, dossiers, membres et équipes, identité, journal d’audit ; liaison côté société ; comptabilité d’un dossier ; invitation)

Début 03 h 08 UTC, fin 03 h 21 UTC : **environ 13 min** (le contrôle visuel et le parcours cliqué compris).

## Éléments
- 2 713 éléments cliquables sur 71 pages (aucune page retirée).
- **1 657 décidés mécaniquement** (règles 2 à 7 du moteur), **0 par règle** (`regles` vide), **1 056 par élément** (`decisions.json` est généré par `outils/generer.py`, rejouable avec `outils/refaire.sh` ; chaque décision porte sa `raison`). Choix de génération : les clés « Ouvrir », « Équipe du dossier », « Fiche », « Fermer/Annuler » et les entrées de menu se décident par page et par dossier, pas par clé, d’où aucune règle par clé.
- Marques : lien 559, **« Autre exemple » 122**, hors 1 399 (dont 10 sans page cible trouvée), à dessiner 141 boutons (31 écrans), affichage 492, sans effet 0. « Au plus proche » : 127.
- `commencer` = `R13.1-accueil-proprietaire` (accueil du cabinet actif de la propriétaire).

## Pages atteignables depuis « Commencer » : 34 / 71 (72 / 72 depuis l’index)
Les autres comptes (Paul R., Inès B., Sarah V., L. Garnier) et le côté société (E13.x, F13.x, N13.5, Q13.4) sont des îlots : un lien de contenu ne passe pas du cabinet à la société et une entrée de menu reste au même compte (règle 7). Restent aussi hors parcours, faute de geste qui y mène : états d’accueil (suspendu, sans dossier), `R13.3-inviter-limite-du-jour`, `R13.4-membres-avis-quinze-fois`, `R13.6-journal-d-audit-periode-vide`, `N13.1-fiche-membre-qualite-radiee`, `N13.2-equipe-du-dossier-deja-un-signataire` et `-qualite-perdue`, `N13.4-comptabilite-lien-termine`.

## Contrôles
- `verifier.py 13` : **RÉSULTAT : OK**, 0 « à décider ».
- Pixels (`R13.1-accueil-proprietaire`, `R13.3-nouveau-dossier`, 390 et 1280 px, clair et sombre) : 8 comparaisons, 1 différente (21 px sur 2 122 240, écart max 2, en haut à droite de la fenêtre « Nouveau dossier » : anticrénelage).
- Parcours Playwright (1280 px, 0 erreur de script) : Commencer → accueil de la propriétaire → « Nouveau dossier » (fenêtre) → « Annuler » (liste des dossiers) → menu « Membres et équipes » → « Fiche » de Paul R. → « Équipe du dossier » (fenêtre, Autre exemple en pointillés bleus) → « Annuler » (équipes des dossiers) → retour à l’accueil. Captures gardées : `controle/p1.png`, `controle/p2.png`.

## Écrans à dessiner (31 écrans, 141 boutons)
**« Manque pour le code »** (aucune règle ni écran voisin ne dit ce que fait le geste) :
1. Dossier du Dr A. K. après la validation de son équipe proposée : « Valider cette équipe » (R13.3-dossier-equipe-proposee).
2. Fenêtre « Inviter son expert-comptable à créer son espace PILIQI » : « L’inviter à créer son espace » (8 boutons, 8 pages E13.2 / F13.x, côté société).

**« Manque pour la maquette seulement »** (le code le sait par une règle ou un écran voisin) :
- Après « Accepter » (R13.1-accueil-proprietaire, R13.3-dossiers-proprietaire) et « Refuser » une demande de lien du Dr A. K. (même décision qu’en partie 17).
- Fenêtre « Noter la date » de fin de relation (R13.1-accueil-proprietaire, R13.3-dossier-lien-termine).
- « Retirer » une invitation ou une demande de rattachement envoyée (R13.3-dossiers-proprietaire, 3 boutons).
- Côté expert-comptable déclaré (E13.2-ajouter-une-personne, E13.2-cabinet-comptable-expert-comptable-declare) : « Envoyer un nouveau lien » (4), « Corriger l’adresse » (2), « Retirer » une personne (8), « Suspendre » (2), « Réactiver » (2), « Réintégrer » (2).
- E13.2-designer-un-autre-cabinet : « Désigner ce cabinet » (page « Cabinet comptable » avec Cabinet Voisin lié).
- « Redonner l’accès » à un membre (5 fiches N13.1, fenêtre « en présence du membre »).
- Banque du dossier après « Valider » une proposition ou « Valider les 11 propositions prêtes » (N13.4-comptabilite-tenue-par-le-cabinet-banque, 7 boutons).
- « Refuser l’invitation » (3 pages N13.5) : confirmation du refus par le client.
- Entrées de menu sans page du même compte (règle 7) : « Dossiers » / « Portefeuille » et « Membres et équipes » vus par Paul R. (10 pages) et par Sarah V., L. Garnier ; « Identité du cabinet » vue par Inès B., Sarah V., L. Garnier ; « Accueil » vu par Inès B. ; « 0702 Maison Ferrand » et « 0731 Café Rivoli » vus par Inès B. ; « 0702 » vu par Sarah V. ; « Cabinet comptable » (J. Morel) et « Liaison et partage » (N. Lebrun). Même écran qu’un autre compte du même côté, déjà dessiné : le code le sait (menu identique pour chaque membre, `ecrans.md`).

## Contradictions vues entre pages
- Troc Multimédia (0655) : 5 pièces à traiter et 6 opérations bancaires pour la propriétaire (R13.1), 9 pièces et 15 opérations pour Paul R. (R13.2) ; l’accueil de la propriétaire et celui du chef de mission ne devraient différer que par les rôles.
- Lebrun Mobile (0633) : « 16 opérations à traiter » (carte de l’accueil, onglet Banque) mais « 13 opérations à traiter · écart 22 218,19 € » dans les contrôles du dossier (N13.4 · contrôles).
- Libellés : « Collaborateur comptable » dans la fenêtre d’équipe (N13.2) contre « Collaboratrice comptable » partout ailleurs (liste des équipes, fiche de membre).

## Choix à relire
- 0633 et 0719 « Ouvrir » (propriétaire) mènent aux fiches dessinées avec fenêtre (`R13.3-mettre-fin-au-lien`, `R13.3-inviter-sur-piliqi`), seules pages du dossier pour ce compte ; l’entrée de menu, elle, va en `hors` (partie 16), car la règle 7 demande une page sans fenêtre.
- « Portefeuille » = la liste des dossiers (décision des parties 25 et 26).
- Téléchargements (CSV du journal, PDF des conditions générales, FEC) : « affichage », comme en parties 09, 19, 21, 25.
- 10 cibles « hors » sans page (`cible_hors: null`) : administration de la société du cabinet (choix du régime de TVA, réponse, gestion des établissements, comptes), vigilance à revoir, livre de police.

## Moteur et politique
- Rien de bloquant. Gêne : un geste d’état (suspendre, réactiver, réintégrer une personne) dessiné comme une ligne d’un catalogue d’états sur la même page n’a pas de décision naturelle (la page « résultat » est la page elle-même) : classé « à dessiner ». Le moteur ne distingue pas un lien vers soi-même d’un geste sans effet.
- Les entrées de menu sans page du même compte donnent beaucoup de « à dessiner » (quatre comptes de membres) : le moteur n’a pas de décision « même écran, autre membre » pour le menu.

## Lot W15 (20/12/2026)

### Pages ajoutées
N13.6-portefeuille-proprietaire (menu « Portefeuille » du propriétaire du cabinet), EM13.1-email-invitation-a-creer-l-espace-du-cabinet (e-mail d'invitation envoyé à l'expert-comptable).

### Décisions ajoutées (53 entrées dont 1 règle)
- N13.6 : menu et lignes copiés de R13.3-dossiers-proprietaire (lignes 33–40 ← 34–42 sans le dossier 0702), « Dossiers » → R13.3-dossiers-proprietaire.
- EM13.1 : « Inscrire mon cabinet » → hors 2:A1-inscription-type.
- Décisions antérieures rétablies : « Paramètres fiscaux » du compte JM (3).

### Éléments reliés (page, bouton : avant → après)
- 31 pages, entrée de menu « Portefeuille » des comptes propriétaire du cabinet (CD) : R13.3-dossiers-proprietaire → N13.6-portefeuille-proprietaire ; R13.3-dossiers-proprietaire elle-même : R13.3-dossiers-vide → N13.6 (1) ; au total 32 éléments.

### À dessiner restant
142/31 (inchangé). La fenêtre « Inviter son expert-comptable à créer son espace » n'est pas dessinée : les boutons de E13.2 qui envoient l'invitation restent à dessiner (maquette seulement), donc EM13.1 n'est lié à rien. Aucun « manque pour le code » ajouté.

### Pages atteignables depuis « Commencer »
34/74 ; N13.6 l'est, EM13.1 non (aucun bouton ne mène à un e-mail).

### Rejouer
`parties/13/outils/refaire.sh` lance désormais `parties/13/outils/w15.py` avant `construire.py 13`. Rejouer : générateur de la partie (s'il y en a un), puis `python3 -I parties/13/outils/w15.py` (statique, sans effet de bord hors `decisions.json`, idempotent : il retire d'abord ses propres entrées marquées `"lot": "W15"`), puis `inventaire.py`/`construire.py`/`verifier.py`. Après `inventaire.py`, des décisions mécaniques ont changé (nouvelles pages → règles 2, 3, 7) : `w15.py` rétablit en tête de `regles` (avec `remplace: true`) les décisions antérieures perdues, sauf celles que le lot change exprès. États d'avant le lot : `sauvegardes-moteur/avant-w15/13/`.

### Contrôles
`verifier.py 13` : **RÉSULTAT : OK**, 0 « à décider » (2 767 éléments). Pas de contrôle visuel ni de parcours pour cette partie.

## W16 (20/12/2026)

Liens des pages nouvelles et des pages à part posés par `outils/w16.py` (entrées marquées `"lot": "W16"`) ; détail dans `../../../RAPPORT-W16.md`.

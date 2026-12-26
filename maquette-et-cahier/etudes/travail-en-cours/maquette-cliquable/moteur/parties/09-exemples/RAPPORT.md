# Partie 09-exemples · rapport

**Début** 02:55 UTC (20/12/2026) · **fin** 03:00:18 UTC · **durée** ≈ 5 min (total des deux parties : 21 min 42 s).

## Chiffres (verifier.py : RÉSULTAT : OK, 0 à décider)
- 24 pages, 2 636 éléments cliquables : 780 mécaniques, 1 845 par règle (66 règles), 11 par élément, 0 à décider.
- Marques : 96 liens de page (dont 12 « Autre exemple »), 2 325 hors, 37 boutons « Écran à dessiner » (5 écrans), 178 affichage, 0 sans effet. « Au plus proche » : 12.
- Atteignables depuis l'index : 25/25. **Depuis « Commencer » (`X9.0-factures-recues-exemples`) : 22/24.** Non atteignables : `X9.8-facture-recue-sous-traitance` et `X9.8-charge-sous-traitance` (la liste X9.0 n'a aucune ligne MLG-2027-0233 : la facture de sous-traitance n'est liée de nulle part).
- La grande majorité des « hors » (≈2 000) sont les cases de la grille « Charges » (✓ · !) renvoyées à la partie 10 / 4, comme en partie 09.

## Contrôle visuel
- `controle_pixels` sur X9.0-factures-recues-exemples et X9.1-charge-loyer : 8 comparaisons, 3 « différents » : X9.1-charge-loyer 21 px (négligeable) ; **X9.0 : 1 540 px, écart max 90** : l'icône « œil » de chaque ligne « Voir … » (boutons-icônes devenus `<a>`) est plus foncée que sur l'original (la règle CSS de `button` copiée pour `a` ne reprend pas la couleur par défaut du bouton). Défaut du moteur, décrit ici, pas corrigé.
- Parcours Playwright sous verrou, 7 pages : Commencer (X9.0) → Voir LOY → Importer en charge (X9.1-charge-loyer) → « Facture reçue d'origine » (dans la fenêtre) → Refuser (X9.7-refuser-doublon, autre exemple) → Annuler (X9.7-facture-recue-fournitures) → Reçues (X9.0) : OK. Script : `outils/parcours.js`.

## Écrans à dessiner — classement
Manque **pour le code** :
- Fenêtre « Ajouter un type de charge » et confirmation « Supprimer un type de charge » (9 boutons chacune, une par page de charge) : champs et suppression d'un type non documentés (mêmes écrans que la partie 09).

Manque **pour la maquette seulement** :
- « Cabinet comptable de la société vu par le propriétaire » (menu, 9 pages de charge) et « Mission et honoraires de la société vu par le propriétaire » (idem) : écrans connus des règles, dessinés seulement pour d'autres comptes (parties 13 et 17) ; la règle 7 interdit le lien de menu vers un autre compte.
- Écran du menu « RR Rennes · Rénovation MOBILE EXPRESS · RRN » (1 bouton, pages X9.8, établissement de Rennes) : même tableau de bord que celui de Montreuil.

## Choix notables
- Fiche ↔ liste ↔ charge : « Importer en charge » → charge de la même facture ; « Voir la facture reçue » et « Facture reçue d'origine » → sa fiche ; « Refuser » → fenêtre X9.7 (autre exemple hors fournitures) ; « Contester » → fenêtre de la partie 09 ; « Télécharger » → 12:F12.9 ; « Rattacher » → X9.9-achat-rattache-transport ; « Importer en charge » de la facture de transport → la charge du loyer (autre exemple : aucune charge de transport n'est dessinée).
- « Fermer » des fenêtres de charge → « hors » vers l'écran « Charges » (partie 10), qui est le fond réel ; « Fermer »/« Annuler » de la fenêtre « Refuser » → la fiche dessous.
- Fil d'Ariane « Factures d'achat » de la facture rattachée → la liste X9.0 (autre onglet, marqué « Autre exemple »).

## Contradictions / observations
- La liste X9.0 annonce « À traiter 8, Importées 1, Refusées ou en litige 2 » : la liste montre bien 8 / 1 / 2 ; mais aucune ligne pour la sous-traitance (X9.8) ni le transport rattaché n'a de lien depuis une autre page que la fiche transport.
- Les pages à fenêtre de charge portent des boutons de contenu (« Voir la facture reçue », « Types de charge »…) recouverts par le voile : inclus dans l'inventaire mais non cliquables en vrai ; le parcours passe par le lien de la fenêtre.

## Ce qui a gêné
- Même point qu'en 09 : éléments sous voile comptés ; icône-lien plus foncée (écart de couleur) ; impossible de dire « fermer = écran d'une autre partie » autrement que par « hors ».

## W16 (20/12/2026)

Liens des pages nouvelles et des pages à part posés par `outils/w16.py` (entrées marquées `"lot": "W16"`) ; détail dans `../../../RAPPORT-W16.md`.

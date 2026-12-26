# Rapport · partie 04 (clients, services, fournisseurs)

Début 02:38:36 UTC · fin 02:49:42 UTC · durée : environ 11 minutes.

## Éléments

- 4 199 éléments cliquables sur 74 pages ; 2 446 décidés mécaniquement (58 %) ; 1 753 « à décider » en 208 gestes : 1 449 réglés par 191 règles (par clé), 304 par entrée d’élément. 0 « à décider » restant.
- Décisions générées par `outils/generer.py` (relançable : `python3 -I parties/04/outils/generer.py ecrire`), qui calcule une décision par élément puis regroupe en règles quand toute une clé se décide pareil.

## Marques (sortie de `construire.py`)

| Marque | Nombre |
|---|---|
| Liens | 919 |
| dont « Autre exemple » (pointillés bleus) | 29 |
| Hors (autres parties ; surtout menu et en-tête, mécaniques) | 2 384 |
| À dessiner | 75 boutons, 3 écrans |
| Affichage | 791 |
| Sans effet | 1 |
| « Au plus proche » (règle 4) | 12 |

Pages atteignables depuis « Commencer » (`E4.1-clients-exporter-importer-et-statut`) par les seuls liens : **28 / 74** ; depuis l’index : 75 / 75. Les 46 autres sont : tout le côté « société » (N4.1, N4.2 : le menu de l’établissement ne mène jamais à l’espace de la société, règle 7), les fenêtres Saint-Martin (N4.4, aucune liste de clients de Marigot dessinée), les états de refus ou de variante d’un formulaire (créer client, créer facture, nouveau fournisseur, VIES non valide / indisponible / sans n° / nom différent), les écrans « F4.x » de correction ou de rôle, les pages des charges (E4.12, F4.12 : côté société).

## Écrans à dessiner

Tous « **manque pour la maquette seulement** » : le code sait par `catalogue.md` que créer et modifier une fiche (service, fournisseur) suivent la même autorisation et le même formulaire, rempli avec la fiche. Aucun ne « manque pour le code ».

Recherche faite dans les titres de toute la maquette (`_global.json`) : le formulaire « Modifier un client » existe (parties 07, `E7.3-fiche-client-cinq-salaries` et `E7.9-fiche-client-prefere-le-papier`) : les « Modifier » de client sont donc « hors » vers ces pages (84 boutons). Aucune page ne montre la modification d’un service ni d’un fournisseur (seules existent « Nouveau service » et « Nouveau fournisseur », des créations).

| Écran | Boutons | Pages (exemples) |
|---|---|---|
| Modification d’un fournisseur de la société | 55 | « Modifier » des lignes et de la fiche (N4.1, N4.2, N4.7 fournisseurs) |
| Modification d’un service | 18 | « Modifier <service> » (E4.5, F4.8, N4.7 services) |
| Modification d’un fournisseur de l’établissement | 2 | « Modifier » de E4.8-fiche-fournisseur et F4.2 |

## Choix qui méritent un coup d’œil

- **Autre fiche du même écran** (même compte, autre client ou autre fournisseur) : « Voir / <nom> » d’un client sans fiche dessinée mène à la fiche de SAS Nettoyage Pro Est (professionnel) ou de Camille Roux (particulier) ; « Voir <fournisseur> » mène à la fiche de Mobilteile Großhandel (établissement) ou Distrimobile France (société). Le moteur ne les marque pas « Autre exemple » (même compte) ; la raison de chaque règle le dit.
- Entrées de menu « Factures » et « Factures d’achat » de l’établissement : « hors » vers les listes du même compte (06:E6.2-factures-nature-et-recherche, 05:E5.4-liste-achats), comme le fil d’Ariane ; la partie 04 ne montre que des formulaires de création sous ces entrées (E4.10, E4.11, atteints par « Nouvelle facture » et « Facture d’achat »).
- Comptes Vendeur (R. Diallo), Cabinet Exemple (Claire D.) : aucune page de leur compte pour les entrées de menu ; grisées en « hors » avec `cible_hors: null` (règle 7 : jamais la page d’un autre compte).
- Téléchargements (Exporter, modèle CSV, rapport d’import, export des données, état des charges) : « affichage » (aucun écran), comme en partie 24.
- Case d’une charge, types de charge, « Voir la pièce » (E4.12, F4.12) : « hors » avec `cible_hors: null` (écran de la partie 10 / 09 sans page sûre pour ce détail).
- « Fermer » des fenêtres de Saint-Martin (N4.4) et « Fermer / Annuler / Reprendre » de E4.3-reprendre-l’identité : page sous la fenêtre non dessinée ; « au plus proche » = la fiche d’un professionnel E4.3 (même disposition) ; « Fermer » de « annuler un engagement » : la fenêtre TGCA.
- « Archiver » de la fiche d’un fournisseur de l’établissement (E4.8) : « sans effet » (la correction F4.2 le retire de l’établissement).
- « Enregistrer » de « Nouveau fournisseur » (société) : la liste ; les trois refus (SIRET déjà pris, SIREN de la société, même SIREN) ne sont atteignables que depuis l’index (un refus dépend de la saisie).

## Contradictions vues entre pages

- Fiche d’Atelier Mobile Bruxelles SRL : « Facturé en 2027 1 476,00 € · 1 facture émise » dans E4.3-fiche-client-verifications-vies, mais « 0,00 € · 0 facture · Documents 0 » dans les 6 pages N4.3-vies-*.
- Fiche du client de Marigot (N4.4, « Les Cayes Marine SARL », SIREN 006 284 517) : mêmes montants (5 002,50 €, 177,06 €) et mêmes documents que SAS Nettoyage Pro Est de Montreuil, mais numéros « FAC-MAR-… » ; le bouton « Modifier » de N4.4 porte la route du client `cl1` (SAS Nettoyage).
- Devis de la fiche SAS Nettoyage Pro Est : une correction proposée renumérote « DEV-MTR-2027-000078 » en « …000069 » ; E4.3 et F4.7 montrent déjà « …000069 », E4.3 reprendre-l’identité montre la même fiche pour un autre compte (Claire D.).
- Liste des clients (E4.1) : l’e-mail du client est un lien `mailto:` « hors », sans écran.

## Résultat de `verifier.py 04`

« RÉSULTAT : OK », 0 « à décider », 74 pages construites (75 avec l’index), 4 199 éléments contrôlés.

Contrôle visuel : `controle_pixels.js` + `comparer_pixels.py` sur E4.1-clients… et N4.3-vies-avant : 8 comparaisons, 1 différente (35 px sur 1 952 000, écart max 3, en-tête 1280 px clair : marque de l’élément). Parcours cliqué (Playwright, `outils/parcours.js`) : Commencer → Voir Atelier Mobile Bruxelles SRL → Vérifier sur VIES → Vérifier (réponse valide) → Fermer → Clients → Voir Camille Roux → Données personnelles → Anonymiser la fiche → confirmer (fiche anonymisée) → Clients : 10 clics corrects. Deux captures gardées dans `parties/04/captures/` (`p04-1.png`, `p04-2.png`).

## Ce qui a gêné

- Le moteur compte les deux comptes « H. Perrin » (Montreuil et Marigot) comme le même compte pour les menus : les menus de N4.4 mènent donc aux pages de Montreuil.
- Les routes `data-r` n’ont pas de page-par-objet (`x:cl1`, `x:f669`) dans `_global.json` (`routes_actives` sans `x` ni `f`) : impossible de relier une facture ou un devis précis ; cibles « hors » choisies à la main (suggestions seulement).
- Pas de moyen de dire « même écran, autre donnée » pour un même compte : il faut le lire dans les `raison`.

## W16 (20/12/2026)

Liens des pages nouvelles et des pages à part posés par `outils/w16.py` (entrées marquées `"lot": "W16"`) ; détail dans `../../../RAPPORT-W16.md`.

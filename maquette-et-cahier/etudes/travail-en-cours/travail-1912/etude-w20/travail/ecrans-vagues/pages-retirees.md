# Pages à retirer et liens qui y mènent

Script : `ecrans-vagues/outils/pages_retirees.py`. Arbre 9e5a6807 (attributs href, src, data-href résolus depuis la page qui les porte) et maquette cliquable : liens réels dans `parties/*/decisions.json` (éléments « page » et « hors », règles du menu, page d'entrée) et `_reliure.json` (menus reliés entre parties) ; suggestions (listes de candidats de `inventaire.json`, `liens-entre-parties.json`, `w20.json`, `candidats_hors`, `parties/_global.json`) comptées à part. Un écran et ses copies (1c, 1d, remises) comptent pour un ; un bouton (partie, page, index) compte pour un. Détail : `pages-retirees.tsv` (une ligne par lien, avec sa cible) ; pages qui portent un lien : `pages-retirees-pages-a-corriger.tsv`.

- Pages retirées : 46, soit 36 écrans distincts (W28 10, W29 16, W29 (proposé) 1, W30-lot2 19) ; dont 41 citées par les lots et 5 variantes non citées, qui se retirent avec leur écran (questions.md Q18).
- Liens dans les pages de la maquette : 29, tous dans l'index d'un module ; portés par 11 pages (hors pages retirées et copies depart-*), dont 6 hors de tous les lots (l'entrée s'ôte avec la vague de la page retirée).
- Boutons de la maquette cliquable qui mènent à un écran retiré (liens réels) : 491 (décision 214, menu relié entre parties 256, règle du menu 21), dont 122 dont le bouton s'ôte et 369 qui changent de cible.
- Suggestions (listes de candidats) qui nomment un écran retiré : 3536 boutons distincts, pour 28 écrans.
- `parties/_global.json` (index des pages) : 29 écrans retirés y ont leur propre entrée, qui s'ôte avec eux ; aucun lien.

Cible d'un lien de la maquette cliquable : « Modifier » du bloc retiré s'ôte ; « Continuer » et « Retour » prennent la cible du bouton de même libellé de la page retirée (l'étape suivante ou précédente) ; sinon la cible de l'écran ; une cible qui serait la page du bouton elle-même ôte le bouton. Les cibles de W30 lot 2 se choisissent en vague C, hors « Nouveau dossier » (« Inviter un client », d'après son relevé).

| Écran retiré | Lots | Cible de l'écran | Liens maquette | Liens réels de la maquette cliquable | Suggestions |
|---|---|---|---|---|---|
| `images-module-1/A-creation-etape-3.html` | W29 | `images-module-1/A-creation-etape-4.html` | 1 | 9 | 51 |
| `images-module-1/B-cocher-je-vends.html` | W29 | `images-module-1/B-equipe.html` | 1 | 1 | 0 |
| `images-module-1/C1-refus-caisse-ouverte.html` | W29 | `images-module-1/B-equipe.html` | 1 | 0 | 1094 |
| `images-module-1/C2-refus-mot-de-passe.html` | W29 | `images-module-1/B-equipe.html` | 1 | 0 | 0 |
| `images-module-13/N13.1-dossier-dr-k-apres-refus-sa-demande-lien.html` | W30-lot2 | aucune (à choisir en vague C : un refus ne laisse aucun dossier ; il se lit dans la liste des invitations et demandes (écran nouveau de W30 lot 2)) | 1 | 5 | 432 |
| `images-module-13/R13.3-nouveau-dossier.html` | W30-lot2 | `images-module-13/R13.3-inviter-sur-piliqi.html` | 1 | 355 | 328 |
| `images-module-15/R15.1-echanges-dossier-non-relie.html` | W30-lot2 | aucune (à choisir en vague C : plus de dossier non lié (W30 lot 2) ; le lien s'ôte ou mène à la page du dossier lié qui le remplace) | 1 | 9 | 167 |
| `images-module-16/N16.1-demande-lien-dr-k-refusee.html` | W30-lot2 | aucune (à choisir en vague C : un refus ne laisse aucun dossier ; il se lit dans la liste des invitations et demandes (écran nouveau de W30 lot 2)) | 1 | 4 | 166 |
| `images-module-17/F17.20-R16.1-synthese-client-non-lie.html` | W30-lot2 | aucune (à choisir en vague C : plus de dossier non lié (W30 lot 2) ; le lien s'ôte ou mène à la page du dossier lié qui le remplace) | 1 | 7 | 11 |
| `images-module-17/N17.1-tva-dossier-non-lie-apres-note-depot-ca3-etat-de.html` | W30-lot2 | aucune (à choisir en vague C : plus de dossier non lié (W30 lot 2) ; le lien s'ôte ou mène à la page du dossier lié qui le remplace) | 1 | 3 | 256 |
| `images-module-17/N17.3-livrables-client-non-lie.html` | W30-lot2 | aucune (à choisir en vague C : plus de dossier non lié (W30 lot 2) ; le lien s'ôte ou mène à la page du dossier lié qui le remplace) | 1 | 4 | 9 |
| `images-module-17/N17.6-lettre-de-mission-deposer-hors-de-piliqi.html` | W30-lot2 | aucune (à choisir en vague C : la lettre de mission se signe dans PILIQI ; le lien s'ôte) | 1 | 1 | 8 |
| `images-module-17/R17.1-tva-dossier-non-lie.html` | W30-lot2 | aucune (à choisir en vague C : plus de dossier non lié (W30 lot 2) ; le lien s'ôte ou mène à la page du dossier lié qui le remplace) | 1 | 38 | 291 |
| `images-module-17/R17.4-mission-signee-hors-de-piliqi.html` | W30-lot2 | aucune (à choisir en vague C : la lettre de mission se signe dans PILIQI ; le lien s'ôte) | 1 | 5 | 8 |
| `images-module-18/R18.1-conseil-et-is-dossier-non-lie.html` | W30-lot2 | aucune (à choisir en vague C : plus de dossier non lié (W30 lot 2) ; le lien s'ôte ou mène à la page du dossier lié qui le remplace) | 1 | 1 | 49 |
| `images-module-2/L2-lien-vente-mot-de-passe.html` | W29 | `images-module-2/L3-lien-confirmation.html` | 1 | 0 | 0 |
| `images-module-2/L2-lien-vente.html` | W29 | `images-module-2/L3-lien-confirmation.html` | 1 | 11 | 4 |
| `images-module-22/N22.2-api-et-webhooks-etablissement-webhooks.html` | W29 (proposé) | aucune (aucune cible : l'API publique est refusée (api-et-webhooks.md l. 16) ; retrait proposé avec les autres pages de l'API, dans un lot à part (questions.md Q2)) | 0 | 0 | 1 |
| `images-module-22/N22.3-creer-un-jeton-proprietaire-sans-vente.html` | W29 | aucune (aucune cible : l'API publique est refusée (api-et-webhooks.md l. 16) ; le lien s'ôte) | 0 | 0 | 1 |
| `images-module-24/N24.1-fenetre-changer-votre-formule-vos-options-cabine-apres.html` | W30-lot2 | aucune (à choisir en vague C : le bouton qui ouvre la fenêtre s'ôte de la page « Abonnement » du cabinet (aucune formule, option ni paiement à l'année)) | 1 | 0 | 88 |
| `images-module-24/N24.1-fenetre-changer-votre-formule-vos-options-cabine.html` | W30-lot2 | aucune (à choisir en vague C : le bouton qui ouvre la fenêtre s'ôte de la page « Abonnement » du cabinet (aucune formule, option ni paiement à l'année)) | 1 | 2 | 2 |
| `images-module-24/N24.1-fenetre-passer-annee-cabinet-exemple-apres.html` | W30-lot2 | aucune (à choisir en vague C : le bouton qui ouvre la fenêtre s'ôte de la page « Abonnement » du cabinet (aucune formule, option ni paiement à l'année)) | 1 | 0 | 88 |
| `images-module-24/N24.1-fenetre-passer-annee-cabinet-exemple.html` | W30-lot2 | aucune (à choisir en vague C : le bouton qui ouvre la fenêtre s'ôte de la page « Abonnement » du cabinet (aucune formule, option ni paiement à l'année)) | 1 | 2 | 2 |
| `images-module-24/N24.1-fenetre-resilier-abonnement-cabinet-exemple-apres.html` | W30-lot2 | aucune (à choisir en vague C : RETIRER, ou RÉÉCRIRE en « quitter PILIQI » si la résiliation reste (point ouvert 4 de W30 lot 2) ; le bouton qui l'ouvre suit le même sort) | 1 | 0 | 88 |
| `images-module-24/N24.1-fenetre-resilier-abonnement-cabinet-exemple.html` | W30-lot2 | aucune (à choisir en vague C : RETIRER, ou RÉÉCRIRE en « quitter PILIQI » si la résiliation reste (point ouvert 4 de W30 lot 2) ; le bouton qui l'ouvre suit le même sort) | 1 | 2 | 2 |
| `images-module-26b/F16.10-echanges-dossier-non-relie.html` | W30-lot2 | aucune (à choisir en vague C : plus de dossier non lié (W30 lot 2) ; le lien s'ôte ou mène à la page du dossier lié qui le remplace) | 1 | 29 | 46 |
| `images-module-2c/N2c-reconnaitre-ce-navigateur-etablissement-cabinet-apres.html` | W28 | aucune (même raison) | 1 | 0 | 165 |
| `images-module-2c/N2c-reconnaitre-ce-navigateur-etablissement-cabinet.html` | W28 | aucune (aucune cible : le geste « Reconnaître ce navigateur » n'existe pas dans un établissement d'un cabinet) | 1 | 0 | 4 |
| `images-module-2c/N2c-retirer-poste-etablissement-cabinet-fenetre-apres.html` | W28 | aucune (même raison) | 1 | 0 | 165 |
| `images-module-2c/N2c-retirer-poste-etablissement-cabinet-fenetre.html` | W28 | aucune (aucune cible : pas de poste à retirer dans un établissement d'un cabinet) | 1 | 0 | 4 |
| `images-module-2c/PR6-postes-reconnus-etablissement-cabinet.html` (et 1 copie(s) depart-*, jamais touchées) | W28 | aucune (même raison que 2c/PR6) | 0 | 3 | 6 |
| `images-remises-p1-p2/A-creation-etape-3.html` | W29 | `images-remises-p1-p2/A-creation-etape-4.html` | 1 | 0 | 0 |
| `images-remises-p1-p2/B-cocher-je-vends.html` | W29 | `images-remises-p1-p2/B-equipe.html` | 0 | 0 | 0 |
| `images-remises-p1-p2/C1-refus-caisse-ouverte.html` | W29 | `images-remises-p1-p2/B-equipe.html` | 0 | 0 | 0 |
| `images-remises-p1-p2/C2-refus-mot-de-passe.html` | W29 | `images-remises-p1-p2/B-equipe.html` | 0 | 0 | 0 |
| `images-remises-p1-p2/PR6-postes-reconnus-etablissement-cabinet.html` (et 1 copie(s) depart-*, jamais touchées) | W28 | aucune (même raison que 2c/PR6) | 0 | 0 | 0 |

## Pages hors des lots qui portent un lien vers une page retirée

- `images-module-2c/index.html` → `images-module-2c/N2c-reconnaitre-ce-navigateur-etablissement-cabinet-apres.html`, `images-module-2c/N2c-reconnaitre-ce-navigateur-etablissement-cabinet.html`, `images-module-2c/N2c-retirer-poste-etablissement-cabinet-fenetre-apres.html`, `images-module-2c/N2c-retirer-poste-etablissement-cabinet-fenetre.html`
- `images-module-15/index.html` → `images-module-15/R15.1-echanges-dossier-non-relie.html`
- `images-module-17/index.html` → `images-module-17/F17.20-R16.1-synthese-client-non-lie.html`, `images-module-17/N17.1-tva-dossier-non-lie-apres-note-depot-ca3-etat-de.html`, `images-module-17/N17.3-livrables-client-non-lie.html`, `images-module-17/N17.6-lettre-de-mission-deposer-hors-de-piliqi.html`, `images-module-17/R17.1-tva-dossier-non-lie.html`, `images-module-17/R17.4-mission-signee-hors-de-piliqi.html`
- `images-module-18/index.html` → `images-module-18/R18.1-conseil-et-is-dossier-non-lie.html`
- `images-module-26b/index.html` → `images-module-26b/F16.10-echanges-dossier-non-relie.html`
- `images-module-16/index.html` → `images-module-16/N16.1-demande-lien-dr-k-refusee.html`

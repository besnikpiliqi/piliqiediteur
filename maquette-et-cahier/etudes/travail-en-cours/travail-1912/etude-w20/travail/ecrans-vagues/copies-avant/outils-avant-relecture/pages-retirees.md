# Pages à retirer et liens qui y mènent

Script : `ecrans-vagues/outils/pages_retirees.py`. Arbre 9e5a6807 (attributs href, src, data-href résolus depuis la page qui les porte) et décisions de la maquette cliquable (`maquette-cliquable/moteur/parties/*/*.json`, valeur exacte du nom, ou « partie:nom »). Détail : `pages-retirees.tsv` ; pages qui portent un lien : `pages-retirees-pages-a-corriger.tsv`.

- Pages retirées : 41 (W28 10, W29 12, W29 (proposé) 1, W30-lot2 18).
- Liens dans les pages de la maquette : 27, portés par 10 pages (hors pages retirées et copies depart-*), dont 6 hors de tous les lots (à corriger quand même, avec la vague de la page retirée).
- Boutons de la maquette cliquable qui mènent à une page retirée (partie, page, index distincts ; décisions, liens entre parties, inventaire) : 3541, dans 122 fichiers.

| Page retirée | Lots | Cible proposée | Liens maquette | Boutons de la maquette cliquable |
|---|---|---|---|---|
| `images-module-2c/PR6-postes-reconnus-etablissement-cabinet.html` | W28 | aucune | 0 | 7 |
| `images-remises-p1-p2/PR6-postes-reconnus-etablissement-cabinet.html` | W28 | aucune | 0 | 0 |
| `images-module-1d/images-module-2c-PR6-postes-reconnus-etablissement-cabinet.html` | W28 | aucune | 0 | 7 |
| `images-module-1d/images-remises-p1-p2-PR6-postes-reconnus-etablissement-cabinet.html` | W28 | aucune | 0 | 0 |
| `images-module-1d/depart-images-module-2c-PR6-postes-reconnus-etablissement-cabinet.html` (depart-*, jamais touchée) | W28 | aucune | 0 | 7 |
| `images-module-1d/depart-images-remises-p1-p2-PR6-postes-reconnus-etablissement-cabinet.html` (depart-*, jamais touchée) | W28 | aucune | 0 | 0 |
| `images-module-2c/N2c-reconnaitre-ce-navigateur-etablissement-cabinet.html` | W28 | aucune | 1 | 6 |
| `images-module-2c/N2c-reconnaitre-ce-navigateur-etablissement-cabinet-apres.html` | W28 | aucune | 1 | 159 |
| `images-module-2c/N2c-retirer-poste-etablissement-cabinet-fenetre.html` | W28 | aucune | 1 | 6 |
| `images-module-2c/N2c-retirer-poste-etablissement-cabinet-fenetre-apres.html` | W28 | aucune | 1 | 159 |
| `images-module-1/A-creation-etape-3.html` | W29 | `images-module-1/A-creation-etape-4.html` | 1 | 50 |
| `images-module-1/B-cocher-je-vends.html` | W29 | `images-module-1/B-equipe.html` | 1 | 1 |
| `images-module-1/C1-refus-caisse-ouverte.html` | W29 | `images-module-1/B-equipe.html` | 1 | 1073 |
| `images-module-1/C2-refus-mot-de-passe.html` | W29 | `images-module-1/B-equipe.html` | 1 | 2 |
| `images-module-1d/images-module-1-A-creation-etape-3.html` | W29 | `images-module-1d/images-module-1-A-creation-etape-4.html` | 0 | 50 |
| `images-module-1d/images-remises-p1-p2-A-creation-etape-3.html` | W29 | `images-module-1d/images-remises-p1-p2-A-creation-etape-4.html` | 0 | 0 |
| `images-module-1d/images-remises-p1-p2-B-cocher-je-vends.html` | W29 | `images-module-1d/images-remises-p1-p2-B-equipe.html` | 0 | 0 |
| `images-module-1d/images-remises-p1-p2-C1-refus-caisse-ouverte.html` | W29 | `images-module-1d/images-remises-p1-p2-B-equipe.html` | 0 | 0 |
| `images-module-1d/images-remises-p1-p2-C2-refus-mot-de-passe.html` | W29 | `images-module-1d/images-remises-p1-p2-B-equipe.html` | 0 | 0 |
| `images-module-2/L2-lien-vente-mot-de-passe.html` | W29 | `images-module-2/L3-lien-confirmation.html` | 1 | 1 |
| `images-module-2/L2-lien-vente.html` | W29 | `images-module-2/L3-lien-confirmation.html` | 1 | 10 |
| `images-module-22/N22.3-creer-un-jeton-proprietaire-sans-vente.html` | W29 | aucune | 0 | 0 |
| `images-module-15/R15.1-echanges-dossier-non-relie.html` | W30-lot2 | `images-module-15/R15.1-echanges-du-dossier.html` | 1 | 160 |
| `images-module-17/F17.20-R16.1-synthese-client-non-lie.html` | W30-lot2 | `images-module-17/F17.20-094-declarations.html` | 1 | 12 |
| `images-module-17/N17.1-tva-dossier-non-lie-apres-note-depot-ca3-etat-de.html` | W30-lot2 | `images-module-17/N17.1-cloture-role-refuse.html` | 1 | 248 |
| `images-module-17/N17.3-livrables-client-non-lie.html` | W30-lot2 | `images-module-17/N17.3-livrables-composer-et-attestation.html` | 1 | 6 |
| `images-module-17/R17.1-tva-dossier-non-lie.html` | W30-lot2 | `images-module-17/R17.1-tva-rejetee.html` | 1 | 290 |
| `images-module-18/R18.1-conseil-et-is-dossier-non-lie.html` | W30-lot2 | `images-module-18/R18.1-conseil-et-is-dispense-du-4e-acompte.html` | 1 | 42 |
| `images-module-26b/F16.10-echanges-dossier-non-relie.html` | W30-lot2 | aucune | 1 | 52 |
| `images-module-13/N13.1-dossier-dr-k-apres-refus-sa-demande-lien.html` | W30-lot2 | `images-module-13/N13.1-dossier-dr-k-apres-acceptation-sa-demande-lien.html` | 1 | 395 |
| `images-module-16/N16.1-demande-lien-dr-k-refusee.html` | W30-lot2 | `images-module-16/N16.1-dossier-cafe-rivoli-vu-ib-ines-b.html` | 1 | 156 |
| `images-module-17/N17.6-lettre-de-mission-deposer-hors-de-piliqi.html` | W30-lot2 | `images-module-17/N17.6-lettre-de-mission-modele-et-rubriques.html` | 1 | 6 |
| `images-module-17/R17.4-mission-signee-hors-de-piliqi.html` | W30-lot2 | `images-module-17/R17.4-mission-signataire-lettre-a-signer.html` | 1 | 9 |
| `images-module-1d/images-module-13-R13.3-nouveau-dossier.html` | W30-lot2 | `images-module-1d/images-module-13-R13.3-mettre-fin-au-lien.html` | 0 | 353 |
| `images-module-24/N24.1-fenetre-changer-votre-formule-vos-options-cabine-apres.html` | W30-lot2 | `images-module-24/N24.1-abonnement-actif.html` | 1 | 82 |
| `images-module-24/N24.1-fenetre-changer-votre-formule-vos-options-cabine.html` | W30-lot2 | `images-module-24/N24.1-abonnement-actif.html` | 1 | 13 |
| `images-module-24/N24.1-fenetre-passer-annee-cabinet-exemple-apres.html` | W30-lot2 | `images-module-24/N24.1-abonnement-actif.html` | 1 | 83 |
| `images-module-24/N24.1-fenetre-passer-annee-cabinet-exemple.html` | W30-lot2 | `images-module-24/N24.1-abonnement-actif.html` | 1 | 7 |
| `images-module-24/N24.1-fenetre-resilier-abonnement-cabinet-exemple-apres.html` | W30-lot2 | `images-module-24/N24.1-abonnement-actif.html` | 1 | 82 |
| `images-module-24/N24.1-fenetre-resilier-abonnement-cabinet-exemple.html` | W30-lot2 | `images-module-24/N24.1-abonnement-actif.html` | 1 | 7 |
| `images-module-22/N22.2-api-et-webhooks-etablissement-webhooks.html` | W29 (proposé) | aucune | 0 | 0 |

## Pages hors des lots qui portent un lien vers une page retirée

- `images-module-2c/index.html` → `images-module-2c/N2c-reconnaitre-ce-navigateur-etablissement-cabinet-apres.html`, `images-module-2c/N2c-reconnaitre-ce-navigateur-etablissement-cabinet.html`, `images-module-2c/N2c-retirer-poste-etablissement-cabinet-fenetre-apres.html`, `images-module-2c/N2c-retirer-poste-etablissement-cabinet-fenetre.html`
- `images-module-15/index.html` → `images-module-15/R15.1-echanges-dossier-non-relie.html`
- `images-module-17/index.html` → `images-module-17/F17.20-R16.1-synthese-client-non-lie.html`, `images-module-17/N17.1-tva-dossier-non-lie-apres-note-depot-ca3-etat-de.html`, `images-module-17/N17.3-livrables-client-non-lie.html`, `images-module-17/N17.6-lettre-de-mission-deposer-hors-de-piliqi.html`, `images-module-17/R17.1-tva-dossier-non-lie.html`, `images-module-17/R17.4-mission-signee-hors-de-piliqi.html`
- `images-module-18/index.html` → `images-module-18/R18.1-conseil-et-is-dossier-non-lie.html`
- `images-module-26b/index.html` → `images-module-26b/F16.10-echanges-dossier-non-relie.html`
- `images-module-16/index.html` → `images-module-16/N16.1-demande-lien-dr-k-refusee.html`

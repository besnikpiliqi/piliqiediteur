# Vague A : lots de dessin de W29 (le propriétaire vend d'office) et de W27i

Maquette : commit 9e5a6807 (après W26), branche claude/sauvegarde-maquette-cahier. Règles : commit 84734c3d. Rien n'est dessiné dans ce travail : les lots disent quoi dessiner, la porte le contrôle.

Règle des vagues (décision de Claude) : chaque page se redessine une seule fois, dans la vague de sa dernière dépendance. Vague A : maintenant (W29 et W27i seuls). Vague B : après le commit des règles de W30 lot 1 (carte, abonnement, « Paiement par lien », commission, place des documents). Vague C : après le commit des règles de W30 lot 2 (espace du cabinet, pages vues par un membre du cabinet ou par l'expert-comptable déclaré, W28).

Page vivante : la copie de images-module-1d, sinon celle de images-module-1c, sinon l'original. Une autre variante se corrige (sa propre entrée, « variante à corriger ») si son texte visible est celui de la page vivante ; sinon elle est figée et ne se touche pas. Les copies depart-* ne se touchent jamais.

## Nombres

| Lot | Objet | Pages vivantes | Variantes à corriger | Variantes figées | Pages à retirer | Boutons ôtés |
|---|---|---|---|---|---|---|
| W29a | Inscription (étapes 2 et 3 de la page de demande) : la frise passe de 6 à 5 étapes, sans l'étape « Votre vente ». | 16 | 1 | 0 | 0 | 0 |
| W29b | Page du lien d'inscription (étapes 4 et 5) : la frise passe de 6 à 5 étapes ; la confirmation n'a plus le bloc « Votre vente » ; l'index du module 2 suit (fiches L2 retirées, étapes renumérotées, légende de la transmission acceptée). | 13 | 0 | 0 | 2 | 4 |
| W29c | Création et fiche d'un établissement : le bloc et l'étape « Votre vente » s'ôtent, la création passe de 4 à 3 étapes et garde son mot de passe ; l'index du module 09 suit. | 24 | 0 | 17 | 4 | 1 |
| W29d | Équipe de l'établissement : la carte du propriétaire garde « Tous les droits », sans case, bulle, mot de passe ni « Vous ne vendez pas ici » ; « Caisse » en tête de « Ventes » ; les index des modules 1 et 1b suivent. | 22 | 3 | 1 | 9 | 1 |
| W29e | Postes reconnus vus par le propriétaire : « Caisse » en tête de « Ventes » (en lecture seule quand l'établissement l'est). | 12 | 7 | 0 | 0 | 0 |
| W29f | Transmission de la propriété et pages de référence du menu du propriétaire : tous les droits, vente comprise ; plus de case à cocher ni à décocher. | 12 | 7 | 8 | 0 | 0 |
| W29g | Factures reçues (N9.4, E20.8, F20.5) vues par le propriétaire : « Caisse » en tête de « Ventes » ; la ligne de bande « Retiré · « Caisse » » s'efface. | 12 | 10 | 1 | 0 | 0 |
| W29h | Exemples de factures reçues (X9) et tableau de bord de Rennes : « Caisse » en tête de « Ventes » ; la ligne de bande « Retiré · « Caisse » » s'efface ; raccourci « Caisse ». | 16 | 15 | 0 | 0 | 0 |
| W29i | Panneau du propriétaire, ventes et divers (modules 03, 06, 11, 12, 23) : « Caisse » en tête de « Ventes », raccourcis « Caisse » et « Nouvelle facture », « Nouveau paiement », « Fermer ma caisse » grisé, F6.10 vue par un vendeur ; l'index du module 06 suit. | 19 | 5 | 2 | 1 | 0 |
| W29j | Panneau de Montreuil vu par le propriétaire (module 26) : « Caisse » en tête de « Ventes », raccourcis, « Nouveau paiement » ; bandes qui disaient la case récrites. | 16 | 0 | 0 | 0 | 0 |
| W29, total | | 162 | 48 | 29 | 16 | 6 |
| W27i (part de la vague A) | e-reporting par journée | 8 | 6 | 1 | 0 | 0 |

Vague A : 170 pages vivantes (W29 162, W27i 8), 224 entrées de lot en tout (W29 210, W27i 14). Les deux états A1-inscription-type-choisi et A1-inscription-type-refus passent en vague C (questions.md Q19). Les index de module comptent comme pages vivantes (ni bande ni images).

## Ordre du dessin

1. W27i (aucune page commune avec W29 ; copies « avant » dans travail/W27/avant/W27i/).
2. W29a, puis W29b (page du lien et index du module 2) ; après W29b, le coordinateur retire les deux pages L2.
3. W29c (création et fiche d'un établissement, index du module 09), puis W29d (équipe, index des modules 1 et 1b) ; après W29d seulement, il retire les pages de W29c (A-creation-etape-3 ×4) et de W29d (B-cocher-je-vends, C1, C2 ×3 chacune) : les liens vers A-creation-etape-3 sont dans les index de W29d.
4. W29e, W29f, W29g, W29h, W29i (N22.3 se retire après lui : aucun index ne la cite), W29j.
5. Le coordinateur met à jour les documents des modules (questions.md Q27), relie la maquette cliquable (lots/W29-liens.json, boutons ôtés, nettoyage du moteur ci-dessous), puis lance la porte jusqu'à 0.

Chaque lot : copie « avant » de chaque page dans etude-w20/<copies_avant>/<chemin avec / remplacé par __> avant d'y toucher ; une page se dessine avec toutes les consignes de son entrée ; recapture des quatre images ; rapport dans dessin-1d/ECH-<lot>/rapport-cumule.json.

## Porte

`flock /tmp/claude-0/s/776445562285/scratchpad/etude-w20/verif/porte.lock python3 -I /tmp/claude-0/s/776445562285/scratchpad/etude-w20/verif/porte-lot-w29.py` : sortie dans travail/W29-proprietaire-vend/o-porte-lot-w29.txt, code 1 tant qu'il reste un problème, une page à dessiner, une page à retirer ou un lien à relier. Empreintes des variantes figées : travail/ecrans-vagues/empreintes-w29-avant-dessin.json (questions.md Q33).

Passage avant le dessin :

```
== A. Montants : 0 problème(s)
== B. Consignes justes avant le dessin : 0 problème(s)
== C. Pages corrigées : 0 problème(s) (pas encore dessiné)
== D. Liens et documents : 0 problème(s) (pas encore dessiné)
== E. Écrans : 0 problème(s) (pas encore dessiné)
== Reste à dessiner : 224 page(s) (pas encore dessiné)
== F. Reste à retirer (coordinateur) : 16 page(s)
== G. Reste à relier (maquette cliquable, après le dessin) : 93 lien(s)
TOTAL : 333 (dont 224 à dessiner, 16 à retirer et 93 à relier)
```

Essai de la porte sur un dessin simulé de trois entrées (W29i-C4 menu seul, W29f-C9 texte de T3, W29d-C18 index du module 1b) : `vague-a-outils/essai/essai_porte.py`, dossier superposé et options d'essai de la porte (`--superpose`, `--avant`, `--rapports`, `--sortie`, `--empreintes`, `--absentes`), maquette intacte. Le cas juste donne 0 problème en C, D et E ; l'état après les retraits (les seize pages lues comme absentes, documents des modules justes) donne 0 en D et en F ; chaque falsification est refusée : en C, « Caisse » après « Clients », case laissée dans un aria-label, lien vers L2-lien-vente, index 1b non corrigé, bande sans nouvelle ligne « Changé », variante figée changée (deux passages : le premier note l'empreinte, le second la refuse) ; en E, image plus vieille que la page, image absente, alerte de contraste du rapport, marque de travail à l'écran ; en D, documents des modules qui nomment encore les pages retirées. Bilan (`vague-a-outils/essai/bilan-essai.txt`) :

```
juste                  OK   B=0 C=0 D=0 E=0 F=16 code=1
caisse-mal-placee      OK   B=0 C=2 D=0 E=0 F=16 code=1
case-dans-attribut     OK   B=0 C=1 D=0 E=0 F=16 code=1
lien-retire            OK   B=0 C=1 D=0 E=0 F=16 code=1
index-non-corrige      OK   B=0 C=3 D=0 E=0 F=16 code=1
sans-ligne-change      OK   B=0 C=2 D=0 E=0 F=16 code=1
images                 OK   B=0 C=0 D=0 E=2 F=16 code=1
rapport-alerte         OK   B=0 C=0 D=0 E=1 F=16 code=1
marque-de-travail      OK   B=0 C=0 D=0 E=1 F=16 code=1
figee-changee          OK   B=0 C=1 D=0 E=0 F=16 code=1
retraits-docs-anciens  OK   B=0 C=0 D=23 E=0 F=0 code=1
retraits-docs-case     OK   B=0 C=0 D=1 E=0 F=0 code=1
retraits-docs-justes   OK   B=0 C=0 D=0 E=0 F=0 code=1
```

## Balayage indépendant du relevé

`vague-a-outils/balayage_independant.py` lit le HTML de chaque page de la maquette (hors copies depart-*), sans passer par le relevé : menus du propriétaire d'une entreprise où « Caisse » n'est pas en tête de « Ventes », et toute mention de « moi-même ici ». Sortie : `vague-a-outils/o-balayage-independant.txt`.

- Balayage indépendant du relevé : 4805 pages HTML lues (hors depart-*)
- menu : 184 page(s) ; A 135, API-refusée 1, B-avec-W29 36, C-avec-W29 2, figée 2, retirée 8
- case : 218 page(s) ; A 129, B-avec-W29 37, C-avec-W29 8, figée 25, retirée 16, retirée-W28 3
- pages avec « Ventes » sans « Caisse » en tête et sans compte lisible : 0

Deux pages manquaient au relevé de W29 (questions.md Q34) : `images-remises-p1-p2/PR1-postes-reconnus-proprietaire.html` s'ajoute en vague A au lot W29e (entrée W29e-C19) ; `site-public/SP2-ce-que-fait-piliqi.html`, en vague B, compte W29 dans `recouvrements.tsv`. Toutes les autres pages trouvées sont rangées : dans un lot de la vague A, variantes figées, pages retirées (par W29, ou par W28 pour PR6), lignes B ou C qui comptent W29, page de l'API refusée (N22.2, Q2).

## Lots

### W29a

Inscription (étapes 2 et 3 de la page de demande) : la frise passe de 6 à 5 étapes, sans l'étape « Votre vente ».

- W29a-C1 `images-module-1d/images-module-2b-A3-inscription-anti-robot-en-cours.html` (page vivante)
- W29a-C2 `images-module-2b/A3-inscription-anti-robot-en-cours.html` (variante à corriger)
- W29a-C3 `images-module-2/A2-diffusion-partielle.html` (page vivante)
- W29a-C4 `images-module-2/A2-inscription-siren.html` (page vivante)
- W29a-C5 `images-module-2/A2-repertoire-indisponible.html` (page vivante)
- W29a-C6 `images-module-2/A2-siren-ferme.html` (page vivante)
- W29a-C7 `images-module-2/A2-siren-inconnu.html` (page vivante)
- W29a-C8 `images-module-2/A2-siren-invalide.html` (page vivante)
- W29a-C9 `images-module-2/A2-siren-pris.html` (page vivante)
- W29a-C10 `images-module-2/A3-inscription-adresse-exemple.html` (page vivante)
- W29a-C11 `images-module-2/A3-inscription-champs-obligatoires.html` (page vivante)
- W29a-C12 `images-module-2/A3-inscription-erreurs.html` (page vivante)
- W29a-C13 `images-module-2/A3-mot-de-passe-refus.html` (page vivante)
- W29a-C14 `images-module-2b/A2-diffusion-partielle-v2.html` (page vivante)
- W29a-C15 `images-module-2b/A3-inscription-anti-robot-echec.html` (page vivante)
- W29a-C16 `images-module-2b/A3-inscription-proprietaire-v2.html` (page vivante)
- W29a-C17 `images-module-2b/A3-mot-de-passe-refus-v2.html` (page vivante)

### W29b

Page du lien d'inscription (étapes 4 et 5) : la frise passe de 6 à 5 étapes ; la confirmation n'a plus le bloc « Votre vente » ; l'index du module 2 suit (fiches L2 retirées, étapes renumérotées, légende de la transmission acceptée).

- W29b-C1 `images-module-2/L1-lien-aucun-etablissement.html` (page vivante)
- W29b-C2 `images-module-2/L1-lien-avertissement.html` (page vivante)
- W29b-C3 `images-module-2/L1-lien-code-refuse.html` (page vivante)
- W29b-C4 `images-module-2/L1-lien-diffusion-partielle.html` (page vivante)
- W29b-C5 `images-module-2/L1-lien-etablissements.html` (page vivante)
- W29b-C6 `images-module-2/L1-lien-nic-refuse.html` (page vivante)
- W29b-C7 `images-module-2/L3-lien-case-non-cochee.html` (page vivante)
- W29b-C8 `images-module-2/L3-lien-confirmation.html` (page vivante)
- W29b-C9 `images-module-2/L3-lien-trop-de-courriers.html` (page vivante)
- W29b-C10 `images-module-2/index.html` (index)
- W29b-C11 `images-module-2b/L1-lien-avertissement-v2.html` (page vivante)
- W29b-C12 `images-module-2b/L1-lien-diffusion-partielle-v2.html` (page vivante)
- W29b-C13 `images-module-2b/L3-lien-adresse-introuvable.html` (page vivante)

Pages à retirer (avec leurs quatre images) : `images-module-2/L2-lien-vente.html`, `images-module-2/L2-lien-vente-mot-de-passe.html`.

Boutons ôtés : 2:L3-lien-case-non-cochee « Modifier » (#3) ; 2:L3-lien-confirmation « Modifier » (#3) ; 2:L3-lien-trop-de-courriers « Modifier » (#3) ; 2b:L3-lien-adresse-introuvable « Modifier » (#3).

### W29c

Création et fiche d'un établissement : le bloc et l'étape « Votre vente » s'ôtent, la création passe de 4 à 3 étapes et garde son mot de passe ; l'index du module 09 suit.

- W29c-C1 `images-module-08/E8.8-creation-code-68-20-logements.html` (page vivante)
- W29c-C2 `images-module-08/E8.8-creation-limites-connues.html` (page vivante)
- W29c-C3 `images-module-08/E8.8-creation-premier-hebergement.html` (page vivante)
- W29c-C4 `images-module-08/F8.2-creation-code-55-restauration.html` (page vivante)
- W29c-C5 `images-module-09/N9.12-fiche-gestion-etablissement-bouton-gerer-apres.html` (page vivante)
- W29c-C6 `images-module-09/N9.12-fiche-gestion-etablissement-bouton-gerer.html` (page vivante)
- W29c-C7 `images-module-09/index.html` (index)
- W29c-C8 `images-module-1d/images-module-1-A-creation-bulle.html` (page vivante) ; figées : `images-module-1/A-creation-bulle.html`
- W29c-C9 `images-module-1d/images-module-1-A-creation-etape-1.html` (page vivante) ; figées : `images-module-1/A-creation-etape-1.html`
- W29c-C10 `images-module-1d/images-module-1-A-creation-etape-4.html` (page vivante) ; figées : `images-module-1/A-creation-etape-4.html`
- W29c-C11 `images-module-1d/images-module-1-A-creation-guyane.html` (page vivante) ; figées : `images-module-1/A-creation-guyane.html`
- W29c-C12 `images-module-1d/images-module-1-A-creation.html` (page vivante) ; figées : `images-module-1/A-creation.html`
- W29c-C13 `images-module-1d/images-module-1-A-modification-decocher-occasion.html` (page vivante) ; figées : `images-module-1/A-modification-decocher-occasion.html`
- W29c-C14 `images-module-1d/images-module-1-A-modification-decocher-revente.html` (page vivante) ; figées : `images-module-1/A-modification-decocher-revente.html`
- W29c-C15 `images-module-1d/images-module-1-A-modification.html` (page vivante) ; figées : `images-module-1/A-modification.html`
- W29c-C16 `images-module-1d/images-module-1-C3-refus-activite-utilisee.html` (page vivante) ; figées : `images-module-1/C3-refus-activite-utilisee.html`
- W29c-C17 `images-module-1d/images-module-1-C4-refus-occasion-sans-revente.html` (page vivante) ; figées : `images-module-1/C4-refus-occasion-sans-revente.html`
- W29c-C18 `images-module-1d/images-module-12-E12.6-limites-occasion.html` (page vivante) ; figées : `images-module-12/E12.6-limites-occasion.html`
- W29c-C19 `images-module-1d/images-module-24-E24.5-creation-derniere-etape-avant-la-validation.html` (page vivante) ; figées : `images-module-24/E24.5-creation-derniere-etape-avant-la-validation.html`
- W29c-C20 `images-module-1d/images-remises-p1-p2-A-creation-bulle.html` (page vivante) ; figées : `images-remises-p1-p2/A-creation-bulle.html`
- W29c-C21 `images-module-1d/images-remises-p1-p2-A-creation-etape-1.html` (page vivante) ; figées : `images-remises-p1-p2/A-creation-etape-1.html`
- W29c-C22 `images-module-1d/images-remises-p1-p2-A-creation-etape-4.html` (page vivante) ; figées : `images-remises-p1-p2/A-creation-etape-4.html`
- W29c-C23 `images-module-1d/images-remises-p1-p2-A-creation.html` (page vivante) ; figées : `images-remises-p1-p2/A-creation.html`
- W29c-C24 `images-module-1d/images-remises-p1-p2-C4-refus-occasion-sans-revente.html` (page vivante) ; figées : `images-remises-p1-p2/C4-refus-occasion-sans-revente.html`

Pages à retirer (avec leurs quatre images) : `images-module-1/A-creation-etape-3.html`, `images-module-1d/images-module-1-A-creation-etape-3.html`, `images-module-1d/images-remises-p1-p2-A-creation-etape-3.html`, `images-remises-p1-p2/A-creation-etape-3.html`.

Boutons ôtés : 1:A-creation-etape-4 « Modifier » (#29).

### W29d

Équipe de l'établissement : la carte du propriétaire garde « Tous les droits », sans case, bulle, mot de passe ni « Vous ne vendez pas ici » ; « Caisse » en tête de « Ventes » ; les index des modules 1 et 1b suivent.

- W29d-C1 `images-module-1/B-autorisations-observateur.html` (page vivante)
- W29d-C2 `images-module-1/B-autorisations-vendeur-occasion.html` (page vivante)
- W29d-C3 `images-module-1/B-autorisations-vendeur.html` (page vivante)
- W29d-C4 `images-module-1/B-equipe.html` (page vivante)
- W29d-C5 `images-module-1/N1-creer-compte-dans-etablissement-role-identifiant-apres.html` (page vivante)
- W29d-C6 `images-module-1/N1-creer-compte-dans-etablissement-role-identifiant.html` (page vivante)
- W29d-C7 `images-module-1/N1-nommer-responsable-vendeur-ou-observateur-confir-apres.html` (page vivante)
- W29d-C8 `images-module-1/N1-nommer-responsable-vendeur-ou-observateur-confir.html` (page vivante)
- W29d-C9 `images-module-1/N1-reactiver-compte-suspendu-confirmation-apres.html` (page vivante)
- W29d-C10 `images-module-1/N1-reactiver-compte-suspendu-confirmation.html` (page vivante)
- W29d-C11 `images-module-1/N1-retirer-compte-societe-confirmation-apres.html` (page vivante)
- W29d-C12 `images-module-1/N1-retirer-compte-societe-confirmation.html` (page vivante)
- W29d-C13 `images-module-1/N1-suspendre-compte-etablissement-confirmation-apres.html` (page vivante)
- W29d-C14 `images-module-1/N1-suspendre-compte-etablissement-confirmation.html` (page vivante)
- W29d-C15 `images-module-1/index.html` (index)
- W29d-C16 `images-module-1b/N1.3-equipe-etablissement-apres-redonner-acces-vidal.html` (page vivante)
- W29d-C17 `images-module-1b/N1.3-equipe-redonner-l-acces.html` (page vivante)
- W29d-C18 `images-module-1b/index.html` (index)
- W29d-C19 `images-module-1d/images-remises-p1-p2-B-autorisations-observateur.html` (page vivante)
- W29d-C20 `images-remises-p1-p2/B-autorisations-observateur.html` (variante à corriger)
- W29d-C21 `images-module-1d/images-remises-p1-p2-B-autorisations-vendeur-occasion.html` (page vivante) ; figées : `images-remises-p1-p2/B-autorisations-vendeur-occasion.html`
- W29d-C22 `images-module-1d/images-remises-p1-p2-B-autorisations-vendeur.html` (page vivante)
- W29d-C23 `images-remises-p1-p2/B-autorisations-vendeur.html` (variante à corriger)
- W29d-C24 `images-module-1d/images-remises-p1-p2-B-equipe.html` (page vivante)
- W29d-C25 `images-remises-p1-p2/B-equipe.html` (variante à corriger)

Pages à retirer (avec leurs quatre images) : `images-module-1/B-cocher-je-vends.html`, `images-module-1d/images-remises-p1-p2-B-cocher-je-vends.html`, `images-remises-p1-p2/B-cocher-je-vends.html`, `images-module-1/C1-refus-caisse-ouverte.html`, `images-module-1d/images-remises-p1-p2-C1-refus-caisse-ouverte.html`, `images-remises-p1-p2/C1-refus-caisse-ouverte.html`, `images-module-1/C2-refus-mot-de-passe.html`, `images-module-1d/images-remises-p1-p2-C2-refus-mot-de-passe.html`, `images-remises-p1-p2/C2-refus-mot-de-passe.html`.

Boutons ôtés : 1:B-equipe « (interrupteur « Je vends moi-même ici ») » (#32).

### W29e

Postes reconnus vus par le propriétaire : « Caisse » en tête de « Ventes » (en lecture seule quand l'établissement l'est).

- W29e-C1 `images-module-1d/images-remises-p1-p2-PR1-postes-reconnus-bulle.html` (page vivante)
- W29e-C2 `images-remises-p1-p2/PR1-postes-reconnus-bulle.html` (variante à corriger)
- W29e-C3 `images-module-1d/images-remises-p1-p2-PR1-postes-reconnus-vide.html` (page vivante)
- W29e-C4 `images-remises-p1-p2/PR1-postes-reconnus-vide.html` (variante à corriger)
- W29e-C5 `images-module-1d/images-remises-p1-p2-PR4-retirer-ce-navigateur.html` (page vivante)
- W29e-C6 `images-remises-p1-p2/PR4-retirer-ce-navigateur.html` (variante à corriger)
- W29e-C7 `images-module-1d/images-remises-p1-p2-PR4-retirer-deja-retire.html` (page vivante)
- W29e-C8 `images-remises-p1-p2/PR4-retirer-deja-retire.html` (variante à corriger)
- W29e-C9 `images-module-1d/images-remises-p1-p2-PR4-retirer.html` (page vivante)
- W29e-C10 `images-remises-p1-p2/PR4-retirer.html` (variante à corriger)
- W29e-C11 `images-module-1d/images-remises-p1-p2-PR5-lecture-seule-cede.html` (page vivante)
- W29e-C12 `images-remises-p1-p2/PR5-lecture-seule-cede.html` (variante à corriger)
- W29e-C13 `images-module-1d/images-remises-p1-p2-PR5-lecture-seule-suspendu.html` (page vivante)
- W29e-C14 `images-remises-p1-p2/PR5-lecture-seule-suspendu.html` (variante à corriger)
- W29e-C15 `images-module-2c/PR1-postes-reconnus-bulle.html` (page vivante)
- W29e-C16 `images-module-2c/PR1-postes-reconnus-proprietaire.html` (page vivante)
- W29e-C17 `images-module-2c/PR5-lecture-seule-cede.html` (page vivante)
- W29e-C18 `images-module-2c/PR5-lecture-seule-suspendu.html` (page vivante)
- W29e-C19 `images-remises-p1-p2/PR1-postes-reconnus-proprietaire.html` (page vivante)

### W29f

Transmission de la propriété et pages de référence du menu du propriétaire : tous les droits, vente comprise ; plus de case à cocher ni à décocher.

- W29f-C1 `images-module-04/N4.13-transmission-propriete-societe-administrateur-fo.html` (page vivante)
- W29f-C2 `images-module-1d/REF-1-menu-proprietaire-espace-de-la-societe.html` (page vivante)
- W29f-C3 `images-module-1d/REF-2-menu-proprietaire-espace-client-propose.html` (page vivante)
- W29f-C4 `images-module-1d/REF-6-menu-proprietaire-panneau-de-montreuil.html` (page vivante)
- W29f-C5 `images-module-1d/images-module-2-T1-transmission-proposition.html` (page vivante) ; figées : `images-module-2/T1-transmission-proposition.html`
- W29f-C6 `images-module-1c/images-module-2-T1-transmission-proposition.html` (variante à corriger)
- W29f-C7 `images-module-1d/images-module-2-T2-transmission-refus.html` (page vivante) ; figées : `images-module-2/T2-transmission-refus.html`
- W29f-C8 `images-module-1c/images-module-2-T2-transmission-refus.html` (variante à corriger)
- W29f-C9 `images-module-1d/images-module-2-T3-transmission-acceptee.html` (page vivante) ; figées : `images-module-2/T3-transmission-acceptee.html`
- W29f-C10 `images-module-1d/images-module-2-T5-transmission-adresse-changee.html` (page vivante) ; figées : `images-module-2/T5-transmission-adresse-changee.html`
- W29f-C11 `images-module-1c/images-module-2-T5-transmission-adresse-changee.html` (variante à corriger)
- W29f-C12 `images-module-1d/images-module-2-T5-transmission-adresse-prise.html` (page vivante) ; figées : `images-module-2/T5-transmission-adresse-prise.html`
- W29f-C13 `images-module-1c/images-module-2-T5-transmission-adresse-prise.html` (variante à corriger)
- W29f-C14 `images-module-1d/images-module-2-T5-transmission-mot-de-passe.html` (page vivante) ; figées : `images-module-2/T5-transmission-mot-de-passe.html`
- W29f-C15 `images-module-1c/images-module-2-T5-transmission-mot-de-passe.html` (variante à corriger)
- W29f-C16 `images-module-1d/images-module-2-T6-transmission-mot-de-passe-identifiant.html` (page vivante) ; figées : `images-module-2/T6-transmission-mot-de-passe-identifiant.html`
- W29f-C17 `images-module-1c/images-module-2-T6-transmission-mot-de-passe-identifiant.html` (variante à corriger)
- W29f-C18 `images-module-1d/images-module-2-T7-transmission-caisse-ouverte.html` (page vivante) ; figées : `images-module-2/T7-transmission-caisse-ouverte.html`
- W29f-C19 `images-module-1c/images-module-2-T7-transmission-caisse-ouverte.html` (variante à corriger)

### W29g

Factures reçues (N9.4, E20.8, F20.5) vues par le propriétaire : « Caisse » en tête de « Ventes » ; la ligne de bande « Retiré · « Caisse » » s'efface.

- W29g-C1 `images-module-09/N9.4-importer-en-charge-type.html` (page vivante)
- W29g-C2 `images-module-1d/images-module-09-N9.4-contester-la-facture.html` (page vivante)
- W29g-C3 `images-module-09/N9.4-contester-la-facture.html` (variante à corriger)
- W29g-C4 `images-module-1d/images-module-09-N9.4-facture-recue-a-traiter.html` (page vivante)
- W29g-C5 `images-module-09/N9.4-facture-recue-a-traiter.html` (variante à corriger)
- W29g-C6 `images-module-1d/images-module-09-N9.4-facture-recue-achat-valide.html` (page vivante)
- W29g-C7 `images-module-09/N9.4-facture-recue-achat-valide.html` (variante à corriger)
- W29g-C8 `images-module-1d/images-module-09-N9.4-facture-recue-charge.html` (page vivante)
- W29g-C9 `images-module-09/N9.4-facture-recue-charge.html` (variante à corriger)
- W29g-C10 `images-module-1d/images-module-09-N9.4-facture-recue-en-litige.html` (page vivante)
- W29g-C11 `images-module-09/N9.4-facture-recue-en-litige.html` (variante à corriger)
- W29g-C12 `images-module-1d/images-module-09-N9.4-facture-recue-importee.html` (page vivante)
- W29g-C13 `images-module-09/N9.4-facture-recue-importee.html` (variante à corriger)
- W29g-C14 `images-module-1d/images-module-09-N9.4-facture-recue-refusee.html` (page vivante)
- W29g-C15 `images-module-09/N9.4-facture-recue-refusee.html` (variante à corriger)
- W29g-C16 `images-module-1d/images-module-09-N9.4-refuser-la-facture.html` (page vivante)
- W29g-C17 `images-module-09/N9.4-refuser-la-facture.html` (variante à corriger)
- W29g-C18 `images-module-1d/images-module-09-N9.4-refuser-sans-motif.html` (page vivante)
- W29g-C19 `images-module-09/N9.4-refuser-sans-motif.html` (variante à corriger)
- W29g-C20 `images-module-1d/images-module-20-E20.8-facture-recue-compte-de-paiement.html` (page vivante) ; figées : `images-module-20/E20.8-facture-recue-compte-de-paiement.html`
- W29g-C21 `images-module-1d/images-module-20-F20.5-N9.4-facture-recue-a-traiter-document-lu.html` (page vivante)
- W29g-C22 `images-module-20/F20.5-N9.4-facture-recue-a-traiter-document-lu.html` (variante à corriger)

### W29h

Exemples de factures reçues (X9) et tableau de bord de Rennes : « Caisse » en tête de « Ventes » ; la ligne de bande « Retiré · « Caisse » » s'efface ; raccourci « Caisse ».

- W29h-C1 `images-module-09-exemples/N9.8-ecran-rr-rennes-renovation-mobile-express-rrn-me.html` (page vivante)
- W29h-C2 `images-module-1d/images-module-09-exemples-X9.0-factures-recues-exemples.html` (page vivante)
- W29h-C3 `images-module-09-exemples/X9.0-factures-recues-exemples.html` (variante à corriger)
- W29h-C4 `images-module-1d/images-module-09-exemples-X9.1-facture-recue-loyer.html` (page vivante)
- W29h-C5 `images-module-09-exemples/X9.1-facture-recue-loyer.html` (variante à corriger)
- W29h-C6 `images-module-1d/images-module-09-exemples-X9.10-facture-recue-cadeaux.html` (page vivante)
- W29h-C7 `images-module-09-exemples/X9.10-facture-recue-cadeaux.html` (variante à corriger)
- W29h-C8 `images-module-1d/images-module-09-exemples-X9.2-facture-recue-electricite-en-litige.html` (page vivante)
- W29h-C9 `images-module-09-exemples/X9.2-facture-recue-electricite-en-litige.html` (variante à corriger)
- W29h-C10 `images-module-1d/images-module-09-exemples-X9.2-facture-recue-electricite.html` (page vivante)
- W29h-C11 `images-module-09-exemples/X9.2-facture-recue-electricite.html` (variante à corriger)
- W29h-C12 `images-module-1d/images-module-09-exemples-X9.3-facture-recue-telephone.html` (page vivante)
- W29h-C13 `images-module-09-exemples/X9.3-facture-recue-telephone.html` (variante à corriger)
- W29h-C14 `images-module-1d/images-module-09-exemples-X9.5-facture-recue-gazole.html` (page vivante)
- W29h-C15 `images-module-09-exemples/X9.5-facture-recue-gazole.html` (variante à corriger)
- W29h-C16 `images-module-1d/images-module-09-exemples-X9.6-facture-recue-hotel.html` (page vivante)
- W29h-C17 `images-module-09-exemples/X9.6-facture-recue-hotel.html` (variante à corriger)
- W29h-C18 `images-module-1d/images-module-09-exemples-X9.7-facture-recue-fournitures-doublon.html` (page vivante)
- W29h-C19 `images-module-09-exemples/X9.7-facture-recue-fournitures-doublon.html` (variante à corriger)
- W29h-C20 `images-module-1d/images-module-09-exemples-X9.7-facture-recue-fournitures.html` (page vivante)
- W29h-C21 `images-module-09-exemples/X9.7-facture-recue-fournitures.html` (variante à corriger)
- W29h-C22 `images-module-1d/images-module-09-exemples-X9.7-refuser-doublon.html` (page vivante)
- W29h-C23 `images-module-09-exemples/X9.7-refuser-doublon.html` (variante à corriger)
- W29h-C24 `images-module-1d/images-module-09-exemples-X9.8-facture-recue-sous-traitance.html` (page vivante)
- W29h-C25 `images-module-09-exemples/X9.8-facture-recue-sous-traitance.html` (variante à corriger)
- W29h-C26 `images-module-1d/images-module-09-exemples-X9.9-achat-rattache-transport.html` (page vivante)
- W29h-C27 `images-module-09-exemples/X9.9-achat-rattache-transport.html` (variante à corriger)
- W29h-C28 `images-module-1d/images-module-09-exemples-X9.9-facture-recue-transport.html` (page vivante)
- W29h-C29 `images-module-09-exemples/X9.9-facture-recue-transport.html` (variante à corriger)
- W29h-C30 `images-module-1d/images-module-20b-F20b.3-X9.9-achat-rattache-transport-piece-ouvrable.html` (page vivante)
- W29h-C31 `images-module-20b/F20b.3-X9.9-achat-rattache-transport-piece-ouvrable.html` (variante à corriger)

### W29i

Panneau du propriétaire, ventes et divers (modules 03, 06, 11, 12, 23) : « Caisse » en tête de « Ventes », raccourcis « Caisse » et « Nouvelle facture », « Nouveau paiement », « Fermer ma caisse » grisé, F6.10 vue par un vendeur ; l'index du module 06 suit.

- W29i-C1 `images-module-03/F3.14-nouveau-produit-taux-des-dom.html` (page vivante)
- W29i-C2 `images-module-06/F6.10-fiche-ticket-sans-bouton-avoir.html` (page vivante)
- W29i-C3 `images-module-06/N6.10-avoirs-etablissement-montreuil-vu-s-haddad-propr.html` (page vivante)
- W29i-C4 `images-module-06/N6.10-caisse-securisee-etablissement-montreuil-vu-s-ha.html` (page vivante)
- W29i-C5 `images-module-06/N6.10-caisses-etablissement-montreuil-vu-s-haddad-prop.html` (page vivante)
- W29i-C6 `images-module-06/N6.10-clotures-caisse-etablissement-montreuil-vu-s-had.html` (page vivante)
- W29i-C7 `images-module-06/N6.10-paiements-etablissement-montreuil-vu-s-haddad-pr.html` (page vivante)
- W29i-C8 `images-module-06/N6.10-prix-vente-etablissement-montreuil-vu-s-haddad-p.html` (page vivante)
- W29i-C9 `images-module-06/N6.10-relances-etablissement-montreuil-vu-s-haddad-pro.html` (page vivante)
- W29i-C10 `images-module-06/index.html` (index)
- W29i-C11 `images-module-12/N12.1-cloture-livre-police-etablissement-apres.html` (page vivante)
- W29i-C12 `images-module-12/N12.1-cloture-livre-police-etablissement.html` (page vivante)
- W29i-C13 `images-module-1d/images-module-11-E11.1-tableau-de-bord-du-proprietaire.html` (page vivante)
- W29i-C14 `images-module-11/E11.1-tableau-de-bord-du-proprietaire.html` (variante à corriger)
- W29i-C15 `images-module-1d/images-module-12-E12.1-nouveau-depot-estimation.html` (page vivante)
- W29i-C16 `images-module-12/E12.1-nouveau-depot-estimation.html` (variante à corriger)
- W29i-C17 `images-module-1d/images-module-12-E12.1-nouveau-depot.html` (page vivante)
- W29i-C18 `images-module-12/E12.1-nouveau-depot.html` (variante à corriger)
- W29i-C19 `images-module-1d/images-module-12-E12.6-a-faire-depots.html` (page vivante)
- W29i-C20 `images-module-12/E12.6-a-faire-depots.html` (variante à corriger)
- W29i-C21 `images-module-1d/images-module-23-E23.6-menu-etablissement-paiement-en-ligne.html` (page vivante) ; figées : `images-module-23/E23.6-menu-etablissement-paiement-en-ligne.html`
- W29i-C22 `images-module-1d/images-module-23-E23.9-a-faire-etablissement-proprietaire.html` (page vivante) ; figées : `images-module-23/E23.9-a-faire-etablissement-proprietaire.html`
- W29i-C23 `images-module-1d/images-module-23-N23.7-page-introuvable.html` (page vivante)
- W29i-C24 `images-module-23/N23.7-page-introuvable.html` (variante à corriger)

Pages à retirer (avec leurs quatre images) : `images-module-22/N22.3-creer-un-jeton-proprietaire-sans-vente.html`.

### W29j

Panneau de Montreuil vu par le propriétaire (module 26) : « Caisse » en tête de « Ventes », raccourcis, « Nouveau paiement » ; bandes qui disaient la case récrites.

- W29j-C1 `images-module-26/F26.20-menu-du-compte-panneau-proprietaire.html` (page vivante)
- W29j-C2 `images-module-26/N26.20-avoirs-fournisseur-panneau-etablissement-vue-s-h.html` (page vivante)
- W29j-C3 `images-module-26/N26.20-avoirs-panneau-etablissement-vue-s-haddad-propri.html` (page vivante)
- W29j-C4 `images-module-26/N26.20-caisse-securisee-panneau-etablissement-vue-s-had.html` (page vivante)
- W29j-C5 `images-module-26/N26.20-clients-panneau-etablissement-vue-s-haddad-propr.html` (page vivante)
- W29j-C6 `images-module-26/N26.20-clotures-caisse-panneau-etablissement-vue-s-hadd.html` (page vivante)
- W29j-C7 `images-module-26/N26.20-coordonnees-panneau-etablissement-vue-s-haddad-p.html` (page vivante)
- W29j-C8 `images-module-26/N26.20-devis-panneau-etablissement-vue-s-haddad-proprie.html` (page vivante)
- W29j-C9 `images-module-26/N26.20-e-reporting-panneau-etablissement-vue-s-haddad-p.html` (page vivante)
- W29j-C10 `images-module-26/N26.20-inventaire-ouverture-panneau-etablissement-vue-s.html` (page vivante)
- W29j-C11 `images-module-26/N26.20-livre-police-panneau-etablissement-vue-s-haddad.html` (page vivante)
- W29j-C12 `images-module-26/N26.20-paiements-panneau-etablissement-vue-s-haddad-pro.html` (page vivante)
- W29j-C13 `images-module-26/N26.20-postes-reconnus-panneau-etablissement-vue-s-hadd.html` (page vivante)
- W29j-C14 `images-module-26/N26.20-produits-panneau-etablissement-vue-s-haddad-prop.html` (page vivante)
- W29j-C15 `images-module-26/N26.20-services-panneau-etablissement-vue-s-haddad-prop.html` (page vivante)
- W29j-C16 `images-module-26/N26.20-societe-panneau-etablissement-vue-s-haddad-propr.html` (page vivante)

### W27i

E-reporting par journée : les pages qui disaient l'e-reporting fait « à partir des Z de caisse » (ou « à chaque clôture du jour ») disent « à partir des ventes de chaque journée ».

- W27i-C1 `images-module-1d/images-module-03-E3.12-declarations-cabinet-exercice-2026.html` (page vivante) ; figées : `images-module-03/E3.12-declarations-cabinet-exercice-2026.html`
- W27i-C4 `images-module-10/F10.12-impots-et-taxes-quatrieme-acompte.html` (variante à corriger)
- W27i-C5 `images-module-1d/images-module-10-F10.12-impots-et-taxes-quatrieme-acompte.html` (page vivante)
- W27i-C6 `images-module-17/F17.20-083-impots-et-taxes-troc-multimedia.html` (variante à corriger)
- W27i-C7 `images-module-1d/images-module-17-F17.20-083-impots-et-taxes-troc-multimedia.html` (page vivante)
- W27i-C9 `images-module-17/N17.10-impots-et-taxes-depot-note.html` (variante à corriger)
- W27i-C10 `images-module-1d/images-module-17-N17.10-impots-et-taxes-depot-note.html` (page vivante)
- W27i-C13 `images-module-17/N17.10-impots-et-taxes-noter-un-depot-proprietaire.html` (variante à corriger)
- W27i-C14 `images-module-1d/images-module-17-N17.10-impots-et-taxes-noter-un-depot-proprietaire.html` (page vivante)
- W27i-C17 `images-module-17/N17.10-noter-un-depot-fenetre-proprietaire.html` (variante à corriger)
- W27i-C18 `images-module-1d/images-module-17-N17.10-noter-un-depot-fenetre-proprietaire.html` (page vivante)
- W27i-C20 `images-module-18/F18.8-F17.20-083-impots-et-taxes-troc-multimedia.html` (variante à corriger)
- W27i-C21 `images-module-1d/images-module-18-F18.8-F17.20-083-impots-et-taxes-troc-multimedia.html` (page vivante)
- W27i-C24 `site-public/SP3-facture-electronique.html` (page vivante)

Renvoyées à la vague C (champ `renvoyees_a_la_vague_c`, questions.md Q24) : W27i-C2 `images-module-03/E3.13-echeancier-sans-jour-de-depot.html`, W27i-C3 `images-module-03/F3.15-echeancier-vers-le.html`, W27i-C8 `images-module-17/N17.10-impots-et-taxes-depot-note-expert-comptable-declare.html`, W27i-C11 `images-module-17/N17.10-impots-et-taxes-expert-comptable-declare.html`, W27i-C12 `images-module-1d/images-module-17-N17.10-impots-et-taxes-expert-comptable-declare.html`, W27i-C15 `images-module-17/N17.10-noter-un-depot-fenetre-expert-comptable-declare.html`, W27i-C16 `images-module-1d/images-module-17-N17.10-noter-un-depot-fenetre-expert-comptable-declare.html`, W27i-C19 `images-module-17/R17.1-tva-trimestrielle-marge-et-ventes-dans-l-union.html`, W27i-C22 `images-module-18/F18.8-N17.10-impots-et-taxes-expert-comptable-declare.html`, W27i-C23 `images-module-1d/images-module-18-F18.8-N17.10-impots-et-taxes-expert-comptable-declare.html`.

## Copies 1c et 1d

Chaque variante à corriger a sa propre entrée dans le lot de sa page vivante, avec les mêmes consignes calculées sur son propre texte ; chaque variante figée est dans le champ `figees` de sa page vivante et dans les `exclus` de son lot, avec les copies depart-* voisines. La porte note leurs empreintes et refuse tout changement.

Variantes à corriger (54) : `images-module-2b/A3-inscription-anti-robot-en-cours.html` (W29a), `images-remises-p1-p2/B-autorisations-observateur.html` (W29d), `images-remises-p1-p2/B-autorisations-vendeur.html` (W29d), `images-remises-p1-p2/B-equipe.html` (W29d), `images-remises-p1-p2/PR1-postes-reconnus-bulle.html` (W29e), `images-remises-p1-p2/PR1-postes-reconnus-vide.html` (W29e), `images-remises-p1-p2/PR4-retirer-ce-navigateur.html` (W29e), `images-remises-p1-p2/PR4-retirer-deja-retire.html` (W29e), `images-remises-p1-p2/PR4-retirer.html` (W29e), `images-remises-p1-p2/PR5-lecture-seule-cede.html` (W29e), `images-remises-p1-p2/PR5-lecture-seule-suspendu.html` (W29e), `images-module-1c/images-module-2-T1-transmission-proposition.html` (W29f), `images-module-1c/images-module-2-T2-transmission-refus.html` (W29f), `images-module-1c/images-module-2-T5-transmission-adresse-changee.html` (W29f), `images-module-1c/images-module-2-T5-transmission-adresse-prise.html` (W29f), `images-module-1c/images-module-2-T5-transmission-mot-de-passe.html` (W29f), `images-module-1c/images-module-2-T6-transmission-mot-de-passe-identifiant.html` (W29f), `images-module-1c/images-module-2-T7-transmission-caisse-ouverte.html` (W29f), `images-module-09/N9.4-contester-la-facture.html` (W29g), `images-module-09/N9.4-facture-recue-a-traiter.html` (W29g), `images-module-09/N9.4-facture-recue-achat-valide.html` (W29g), `images-module-09/N9.4-facture-recue-charge.html` (W29g), `images-module-09/N9.4-facture-recue-en-litige.html` (W29g), `images-module-09/N9.4-facture-recue-importee.html` (W29g), `images-module-09/N9.4-facture-recue-refusee.html` (W29g), `images-module-09/N9.4-refuser-la-facture.html` (W29g), `images-module-09/N9.4-refuser-sans-motif.html` (W29g), `images-module-20/F20.5-N9.4-facture-recue-a-traiter-document-lu.html` (W29g), `images-module-09-exemples/X9.0-factures-recues-exemples.html` (W29h), `images-module-09-exemples/X9.1-facture-recue-loyer.html` (W29h), `images-module-09-exemples/X9.10-facture-recue-cadeaux.html` (W29h), `images-module-09-exemples/X9.2-facture-recue-electricite-en-litige.html` (W29h), `images-module-09-exemples/X9.2-facture-recue-electricite.html` (W29h), `images-module-09-exemples/X9.3-facture-recue-telephone.html` (W29h), `images-module-09-exemples/X9.5-facture-recue-gazole.html` (W29h), `images-module-09-exemples/X9.6-facture-recue-hotel.html` (W29h), `images-module-09-exemples/X9.7-facture-recue-fournitures-doublon.html` (W29h), `images-module-09-exemples/X9.7-facture-recue-fournitures.html` (W29h), `images-module-09-exemples/X9.7-refuser-doublon.html` (W29h), `images-module-09-exemples/X9.8-facture-recue-sous-traitance.html` (W29h), `images-module-09-exemples/X9.9-achat-rattache-transport.html` (W29h), `images-module-09-exemples/X9.9-facture-recue-transport.html` (W29h), `images-module-20b/F20b.3-X9.9-achat-rattache-transport-piece-ouvrable.html` (W29h), `images-module-11/E11.1-tableau-de-bord-du-proprietaire.html` (W29i), `images-module-12/E12.1-nouveau-depot-estimation.html` (W29i), `images-module-12/E12.1-nouveau-depot.html` (W29i), `images-module-12/E12.6-a-faire-depots.html` (W29i), `images-module-23/N23.7-page-introuvable.html` (W29i), `images-module-10/F10.12-impots-et-taxes-quatrieme-acompte.html` (W27i), `images-module-17/F17.20-083-impots-et-taxes-troc-multimedia.html` (W27i), `images-module-17/N17.10-impots-et-taxes-depot-note.html` (W27i), `images-module-17/N17.10-impots-et-taxes-noter-un-depot-proprietaire.html` (W27i), `images-module-17/N17.10-noter-un-depot-fenetre-proprietaire.html` (W27i), `images-module-18/F18.8-F17.20-083-impots-et-taxes-troc-multimedia.html` (W27i).

Variantes figées (30) : `images-module-03/E3.12-declarations-cabinet-exercice-2026.html` (W27i), `images-module-1/A-creation-bulle.html` (W29c), `images-module-1/A-creation-etape-1.html` (W29c), `images-module-1/A-creation-etape-4.html` (W29c), `images-module-1/A-creation-guyane.html` (W29c), `images-module-1/A-creation.html` (W29c), `images-module-1/A-modification-decocher-occasion.html` (W29c), `images-module-1/A-modification-decocher-revente.html` (W29c), `images-module-1/A-modification.html` (W29c), `images-module-1/C3-refus-activite-utilisee.html` (W29c), `images-module-1/C4-refus-occasion-sans-revente.html` (W29c), `images-module-12/E12.6-limites-occasion.html` (W29c), `images-module-2/T1-transmission-proposition.html` (W29f), `images-module-2/T2-transmission-refus.html` (W29f), `images-module-2/T3-transmission-acceptee.html` (W29f), `images-module-2/T5-transmission-adresse-changee.html` (W29f), `images-module-2/T5-transmission-adresse-prise.html` (W29f), `images-module-2/T5-transmission-mot-de-passe.html` (W29f), `images-module-2/T6-transmission-mot-de-passe-identifiant.html` (W29f), `images-module-2/T7-transmission-caisse-ouverte.html` (W29f), `images-module-20/E20.8-facture-recue-compte-de-paiement.html` (W29g), `images-module-23/E23.6-menu-etablissement-paiement-en-ligne.html` (W29i), `images-module-23/E23.9-a-faire-etablissement-proprietaire.html` (W29i), `images-module-24/E24.5-creation-derniere-etape-avant-la-validation.html` (W29c), `images-remises-p1-p2/A-creation-bulle.html` (W29c), `images-remises-p1-p2/A-creation-etape-1.html` (W29c), `images-remises-p1-p2/A-creation-etape-4.html` (W29c), `images-remises-p1-p2/A-creation.html` (W29c), `images-remises-p1-p2/B-autorisations-vendeur-occasion.html` (W29d), `images-remises-p1-p2/C4-refus-occasion-sans-revente.html` (W29c).

## Pages retirées et leurs liens

Seize fichiers se retirent, chacun avec ses quatre images : les douze que cite W29 et quatre variantes non citées des remises (questions.md Q18). Le coordinateur les retire après le dessin du lot qui porte leurs liens (ordre ci-dessus) ; la porte les compte en F tant qu'ils sont dans la maquette.

- Liens de la maquette cliquable vers une page retirée : `lots/W29-liens.json` (16 liens, format de W26a : page, libellé, cible « <partie>:<page> », avec la partie, l'index avant le dessin, l'ancienne cible, la décision à changer et la raison). Continuer de l'étape 2 de la création → `1:A-creation-etape-4` ; « Retour » du récapitulatif → `1:A-creation` ; « Continuer » de l'étape 4 du lien → `2:L3-lien-confirmation` ; « Retour » de la confirmation → `2:L1-lien-etablissements` (questions.md Q10).
- Boutons qui s'ôtent avec leur bloc (champ `boutons_otes`) : « Modifier » du bloc « Votre vente » des confirmations L3 (×3, et 2b L3-lien-adresse-introuvable) et du récapitulatif A-creation-etape-4 ; l'interrupteur de B-equipe vers B-cocher-je-vends.
- Index de module à récrire (entrées des lots) : images-module-1/index.html et images-module-1b/index.html (W29d), images-module-2/index.html (W29b), images-module-06/index.html (W29i), images-module-09/index.html (W29c). N22.3 n'est dans aucun index.
- Nettoyage du moteur, après le dessin (section G de la porte) : clés `1:A-creation-etape-3`, `1:B-cocher-je-vends`, `1:C1-refus-caisse-ouverte`, `1:C2-refus-mot-de-passe`, `2:L2-lien-vente`, `2:L2-lien-vente-mot-de-passe` de parties/_global.json ; éléments de parties/1/decisions.json et parties/2/decisions.json dont la page est retirée ; leurs liens dans _reliure.json ; les deux règles « contenu|continuer| » des parties 08 et 2 prennent leur nouvelle cible. Les suggestions qui nomment une page retirée ne sont pas des liens (questions.md Q12).
- Documents des modules : images-module-2/TEXTES.md, les LISEZMOI des modules 1, 1b, 2, 06 et 22, MODULE-1.md, le LISEZMOI et remise.json de images-remises-p1-p2 se mettent à jour quand les pages se retirent, avec les consignes de documents-a-mettre-a-jour.md (questions.md Q27) ; la porte le contrôle (section D).

## Ce qui reste pour la vague B (après le commit des règles de W30 lot 1)

190 pages vivantes, 24 variantes à corriger, 33 variantes figées (recouvrements.tsv). Chaque page y prend aussi le changement de W29 ou de W27i qui la touche.

- `images-module-1d/images-module-23-N23.1-compte-a-reconnecter.html` (W29, W30-lot1) ; variantes : `images-module-23/N23.1-compte-a-reconnecter.html`
- `images-module-1d/images-module-23-N23.1-compte-branche.html` (W29, W30-lot1) ; variantes : `images-module-23/N23.1-compte-branche.html`
- `images-module-1d/images-module-23-N23.1-compte-coupe-d-office.html` (W29, W30-lot1) ; variantes : `images-module-23/N23.1-compte-coupe-d-office.html`
- `images-module-1d/images-module-23-N23.1-compte-coupe.html` (W29, W30-lot1) ; variantes : `images-module-23/N23.1-compte-coupe.html`
- `images-module-1d/images-module-23-N23.1-compte-en-attente-de-verification.html` (W29, W30-lot1) ; variantes : `images-module-23/N23.1-compte-en-attente-de-verification.html`
- `images-module-1d/images-module-23-N23.1-compte-en-erreur.html` (W29, W30-lot1) ; variantes : `images-module-23/N23.1-compte-en-erreur.html`
- `images-module-1d/images-module-23-N23.1-compte-non-branche.html` (W29, W30-lot1) ; variantes : `images-module-23/N23.1-compte-non-branche.html`
- `images-module-1d/images-module-23-N23.1-compte-poste-reconnu.html` (W29, W30-lot1) ; variantes : `images-module-23/N23.1-compte-poste-reconnu.html`
- `images-module-1d/images-module-23-N23.1-compte-societe-suspendue.html` (W29, W30-lot1) ; variantes : `images-module-23/N23.1-compte-societe-suspendue.html`
- `images-module-1d/images-module-23-N23.1-versements.html` (W29, W30-lot1) ; variantes : `images-module-23/N23.1-versements.html`
- `images-module-1d/images-module-23-N23.2-notifications-vide.html` (W29, W30-lot1) ; variantes : `images-module-23/N23.2-notifications-vide.html`
- `images-module-1d/images-module-23-N23.2-notifications.html` (W29, W30-lot1) ; variantes : `images-module-23/N23.2-notifications.html`
- `images-module-1d/images-module-23-N23.6-fenetre-brancher-le-compte.html` (W29, W30-lot1) ; variantes : `images-module-23/N23.6-fenetre-brancher-le-compte.html`
- `images-module-1d/images-module-23-N23.6-fenetre-brancher-titulaire-refuse.html` (W29, W30-lot1) ; variantes : `images-module-23/N23.6-fenetre-brancher-titulaire-refuse.html`
- `images-module-1d/images-module-23-N23.6-fenetre-changer-le-secret.html` (W29, W30-lot1) ; variantes : `images-module-23/N23.6-fenetre-changer-le-secret.html`
- `images-module-1d/images-module-23-N23.6-fenetre-couper-le-compte.html` (W29, W30-lot1) ; variantes : `images-module-23/N23.6-fenetre-couper-le-compte.html`
- `images-module-1d/images-module-23-N23.6-fenetre-double-authentification.html` (W29, W30-lot1) ; variantes : `images-module-23/N23.6-fenetre-double-authentification.html`
- `images-module-23/N23.1-compte-debranche.html` (W29, W30-lot1)
- `images-module-23/N23.9-paiement-en-ligne-compte-de-la-societe.html` (W29, W30-lot1)
- `images-module-1d/images-module-24-E24.5-creation-derniere-etape-apres-la-validation.html` (W29, carte)
- `images-module-1c/images-module-23-N23.5-integrations-administrateur.html` (W30-lot1) ; variantes : `images-module-23/N23.5-integrations-administrateur.html`
- `images-module-1d/images-module-06-E6.11-paiement-en-ligne-envoyer-par-e-mail.html` (W30-lot1)
- `images-module-1d/images-module-06-E6.11-paiement-en-ligne-lien-et-qr-code.html` (W30-lot1)
- `images-module-1d/images-module-06-E6.11-paiement-en-ligne-paye.html` (W30-lot1)
- `images-module-1d/images-module-23-E23.1-fiche-facture-contestation.html` (W30-lot1)
- `images-module-1d/images-module-23-E23.1-fiche-facture-fenetre-lien-cree.html` (W30-lot1)
- `images-module-1d/images-module-23-E23.1-fiche-facture-fenetre-nouveau-lien.html` (W30-lot1)
- `images-module-1d/images-module-23-E23.1-fiche-facture-remboursement-a-noter.html` (W30-lot1)
- `images-module-1d/images-module-23-E23.3-facture-envoyer-par-e-mail-lien.html` (W30-lot1)
- `images-module-1d/images-module-23-E23.3-facture-relancer-lien.html` (W30-lot1) ; variantes : `images-module-23/E23.3-facture-relancer-lien.html`
- `images-module-1d/images-module-23-E23.7-affecter-versement-du-prestataire-attente.html` (W30-lot1)
- `images-module-1d/images-module-23-E23.7-affecter-versement-du-prestataire-charge.html` (W30-lot1)
- `images-module-1d/images-module-23-E23.7-affecter-versement-du-prestataire-choix.html` (W30-lot1)
- `images-module-1d/images-module-23-E23.7-banque-versements-du-prestataire.html` (W30-lot1)
- `images-module-1d/images-module-23-E23.8-rembourser-paiement-en-ligne.html` (W30-lot1)
- `images-module-1d/images-module-23-E23.8-rembourser-prerempli-depuis-la-facture.html` (W30-lot1)
- `images-module-1d/images-module-2b-N10-politique-de-confidentialite.html` (W30-lot1)
- `images-module-23/EM23.1-email-paiement-en-ligne-conteste.html` (W30-lot1)
- `images-module-23/N23.1-compte-vue-du-responsable.html` (W30-lot1)
- `images-module-23/N23.10-banque-versement-du-compte-de-la-societe.html` (W30-lot1)
- `images-module-23/N23.11-compte-stripe-refuse.html` (W30-lot1)
- `images-module-23/N23.11-confirmer-le-compte-stripe-nom-different.html` (W30-lot1)
- `images-module-23/N23.11-confirmer-le-compte-stripe.html` (W30-lot1)
- `images-module-23/N23.11-connexion-n-a-pas-abouti.html` (W30-lot1)
- `images-module-23/N23.12-compte-d-un-etablissement.html` (W30-lot1)
- `images-module-23/N23.12-fenetre-couper-compte-compte-propre-etablissemen-apres.html` (W30-lot1)
- `images-module-23/N23.12-fenetre-couper-compte-compte-propre-etablissemen.html` (W30-lot1)
- `images-module-23/N23.13-contre-passer-un-paiement-en-ligne-fenetre.html` (W30-lot1)
- `images-module-23/N23.5-integrations-proprietaire.html` (W30-lot1)
- `images-module-23/N23.7-banque-societe-apres-affectation-versement-strip.html` (W30-lot1)
- `images-module-23/N23.8-compte-de-la-societe-branche.html` (W30-lot1)
- `images-module-23/N23.8-compte-de-la-societe-non-branche.html` (W30-lot1)
- `images-module-23/N23.8-compte-de-la-societe-poste-reconnu.html` (W30-lot1)
- `images-module-23/N23.8-compte-stripe-propre-creteil-soleil-etat-coupe-m.html` (W30-lot1)
- `images-module-23/N23.8-compte-stripe-societe-etat-coupe-page-n23-8-apre.html` (W30-lot1)
- `images-module-23/N23.8-fenetre-brancher-le-compte-de-la-societe.html` (W30-lot1)
- `images-module-23/N23.8-fenetre-couper-le-compte-de-la-societe.html` (W30-lot1)
- `images-module-23/N23.8-fenetre-double-authentification.html` (W30-lot1)
- `images-module-25/N25.2-tableau-de-bord-administrateur.html` (W30-lot1)
- `images-module-05/N5.13-proposer-depuis-le-stock-bas-formule-legere.html` (carte)
- `images-module-05/index.html` (carte)
- `images-module-07/N7.15-guichet-unique-oss.html` (carte)
- `images-module-11/N11.1-tenue-sortie-du-micro.html` (carte)
- `images-module-11/N11.14-bilan-d-ouverture-apres-le-micro.html` (carte)
- `images-module-11/N11.15-a-faire-passage-au-reel-formule.html` (carte)
- `images-module-11/N11.15-faire-r-lemoine-sans-rappel-formules-passage-ree.html` (carte)
- `images-module-11/index.html` (carte)
- `images-module-13/index.html` (carte)
- `images-module-1b/N1.1-etablissements-indiquer-comme-principal.html` (carte)
- `images-module-1b/N1.3-ne-plus-indiquer-etablissement-comme-principal-c.html` (carte)
- `images-module-1d/images-module-05-E5.4-liste-achats-lecture-seule.html` (carte)
- `images-module-1d/images-module-05-E5.4-liste-achats-vide.html` (carte)
- `images-module-1d/images-module-05-E5.4-liste-achats.html` (carte)
- `images-module-1d/images-module-05-E5.9-prix-de-vente-lecture-seule.html` (carte)
- `images-module-1d/images-module-05-E5.9-prix-de-vente.html` (carte)
- `images-module-1d/images-module-07-E7.9-tva-de-la-societe-guichet-unique.html` (carte)
- `images-module-1d/images-module-24-E24.10-apres-votre-depart-factures-de-piliqi.html` (carte)
- `images-module-1d/images-module-24-E24.2-societe-suspendue-pour-impaye-administrateur.html` (carte) ; variantes : `images-module-1c/images-module-24-E24.2-societe-suspendue-pour-impaye-administrateur.html`
- `images-module-1d/images-module-24-E24.2-societe-suspendue-pour-impaye-proprietaire.html` (carte)
- `images-module-1d/images-module-24-E24.3-societe-resiliee-factures-et-reactivation.html` (carte)
- `images-module-1d/images-module-24-E24.5-etablissements-compte-ce-mois.html` (carte)
- `images-module-1d/images-module-24-E24.6-a-faire-changement-de-prix.html` (carte)
- `images-module-1d/images-module-24-E24.6-a-faire-retard-et-suspension.html` (carte)
- `images-module-1d/images-module-24-E24.6-a-faire-vue-de-l-administrateur.html` (carte) ; variantes : `images-module-1c/images-module-24-E24.6-a-faire-vue-de-l-administrateur.html`
- `images-module-1d/images-module-24-E24.7-a-attribuer-facture-de-piliqi.html` (carte)
- `images-module-1d/images-module-24-E24.7-importer-en-charge-facture-de-piliqi.html` (carte)
- `images-module-1d/images-module-24-E24.8-premieres-etapes-rien-n-est-facture.html` (carte)
- `images-module-1d/images-module-25-E25.3-societe-revoquee.html` (carte)
- `images-module-1d/images-module-26-E26.6-journal-d-audit-heure-repetee.html` (carte)
- `images-module-24/EM24.1-email-votre-facture-carte.html` (carte)
- `images-module-24/EM24.1-email-votre-facture-prelevement.html` (carte)
- `images-module-24/EM24.11-email-le-prix-change.html` (carte)
- `images-module-24/EM24.15-email-formule-ou-options-changees.html` (carte)
- `images-module-24/EM24.16-email-annee-qui-se-renouvelle.html` (carte)
- `images-module-24/EM24.2-email-paiement-refuse.html` (carte)
- `images-module-24/EM24.3-email-facture-en-retard.html` (carte)
- `images-module-24/EM24.4-email-rappel-facture-carte.html` (carte)
- `images-module-24/EM24.4-email-rappel-facture.html` (carte)
- `images-module-24/EM24.5-email-mise-en-demeure-resolution.html` (carte)
- `images-module-24/EM24.5-email-mise-en-demeure.html` (carte)
- `images-module-24/EM24.6-email-societe-suspendue-pour-impaye.html` (carte)
- `images-module-24/EM24.7-email-societe-de-nouveau-active.html` (carte)
- `images-module-24/N24-confirmation-verifie-apres-appel-alerte.html` (carte)
- `images-module-24/N24.14-a-faire-cabinet-attend-votre-lien.html` (carte)
- `images-module-24/N24.14-mon-cabinet-sarl-boulangerie-quais-avec-lien-ne.html` (carte)
- `images-module-24/N24.14-refuser-l-invitation-fenetre.html` (carte)
- `images-module-24/N24.5-liste-etablissements-maison-ferrand-avec-nouvel.html` (carte)
- `images-module-24/N24.8-changement-de-prix.html` (carte)
- `images-module-24/N24.9-enregistrement-en-cours.html` (carte)
- `images-module-24/N24.9-moyen-enregistre.html` (carte)
- `images-module-24/N24.9-moyen-refuse.html` (carte)
- `images-module-24/N24.9-paiement-en-cours-de-confirmation.html` (carte)
- `images-module-24/N24.9-rien-enregistre.html` (carte)
- `images-module-24/index.html` (carte)
- `images-module-25/N25.16-avoir-de-piliqi.html` (carte)
- `images-module-25/N25.16-facture-de-piliqi.html` (carte)
- `images-module-25/N25.16-virement-recu.html` (carte)
- `images-module-25/index.html` (carte)
- `site-public/SP9-commencer.html` (carte)
- `site-public/SP2-ce-que-fait-piliqi.html` (carte, W29, W30-lot1)
- `images-module-06/N6.11-ecran-page-retiree-sp16-aide-enregistrer-paiemen.html` (carte, W30-lot1)
- `images-module-13/N13.5-invitation-du-cabinet-votre-abonnement-commence-sans-la-complete.html` (carte, W30-lot1)
- `images-module-13/N13.5-invitation-du-cabinet-votre-abonnement-commence.html` (carte, W30-lot1)
- `images-module-1d/images-module-06-E6.11-paiement-en-ligne-choisi.html` (carte, W30-lot1)
- `images-module-1d/images-module-06-E6.11-paiement-en-ligne-sans-compte-stripe.html` (carte, W30-lot1)
- `images-module-1d/images-module-24-E24.1-verification-validee-abonnement-administrateur.html` (carte, W30-lot1) ; variantes : `images-module-1c/images-module-24-E24.1-verification-validee-abonnement-administrateur.html`
- `images-module-1d/images-module-24-E24.1-verification-validee-abonnement-proprietaire.html` (carte, W30-lot1)
- `images-module-1d/images-module-24-E24.9-conditions-changent-prix.html` (carte, W30-lot1)
- `images-module-1d/images-module-24-N24.1-abonnement-vue-de-l-administrateur.html` (carte, W30-lot1) ; variantes : `images-module-1c/images-module-24-N24.1-abonnement-vue-de-l-administrateur.html`, `images-module-24/N24.1-abonnement-vue-de-l-administrateur.html`
- `images-module-24/N24.1-abonnement-a-l-annee.html` (carte, W30-lot1)
- `images-module-24/N24.1-abonnement-actif.html` (carte, W30-lot1)
- `images-module-24/N24.1-abonnement-annee-qui-se-renouvelle.html` (carte, W30-lot1)
- `images-module-24/N24.1-abonnement-au-dela-du-nombre.html` (carte, W30-lot1)
- `images-module-24/N24.1-abonnement-baisse-a-venir.html` (carte, W30-lot1)
- `images-module-24/N24.1-abonnement-carte-expire.html` (carte, W30-lot1)
- `images-module-24/N24.1-abonnement-en-retard.html` (carte, W30-lot1)
- `images-module-24/N24.1-abonnement-formule-propre.html` (carte, W30-lot1)
- `images-module-24/N24.1-abonnement-mandat-revoque.html` (carte, W30-lot1)
- `images-module-24/N24.1-abonnement-nombre-de-factures-proche.html` (carte, W30-lot1)
- `images-module-24/N24.1-abonnement-paiement-echoue.html` (carte, W30-lot1)
- `images-module-24/N24.1-abonnement-poste-reconnu.html` (carte, W30-lot1)
- `images-module-24/N24.1-abonnement-prix-annonce.html` (carte, W30-lot1)
- `images-module-24/N24.1-abonnement-resiliation-a-venir.html` (carte, W30-lot1)
- `images-module-24/N24.1-abonnement-resiliee.html` (carte, W30-lot1)
- `images-module-24/N24.1-abonnement-suspendue-par-l-editeur.html` (carte, W30-lot1)
- `images-module-24/N24.1-abonnement-suspendue-pour-impaye.html` (carte, W30-lot1)
- `images-module-24/N24.1-abonnement-suspension-annoncee.html` (carte, W30-lot1)
- `images-module-24/N24.10-changer-votre-formule-fenetre.html` (carte, W30-lot1)
- `images-module-24/N24.10-changer-votre-formule-formule-propre.html` (carte, W30-lot1)
- `images-module-24/N24.10-changer-votre-formule-refus-poste-reconnu.html` (carte, W30-lot1)
- `images-module-24/N24.10-changer-votre-formule-sous-la-complete.html` (carte, W30-lot1)
- `images-module-24/N24.10-prendre-plus-de-factures-a-l-annee.html` (carte, W30-lot1)
- `images-module-24/N24.11-premieres-etapes-votre-formule.html` (carte, W30-lot1)
- `images-module-24/N24.11-societe-invitee-par-son-cabinet.html` (carte, W30-lot1)
- `images-module-24/N24.13-passer-a-l-annee-fenetre.html` (carte, W30-lot1)
- `images-module-24/N24.13-revenir-au-mois-fenetre.html` (carte, W30-lot1)
- `images-module-24/N24.14-changer-votre-formule-prendre-la-complete.html` (carte, W30-lot1)
- `images-module-24/N24.2-factures-de-piliqi-avec-factures-avoir-et-reste-du.html` (carte, W30-lot1)
- `images-module-24/N24.3-fenetre-carte.html` (carte, W30-lot1)
- `images-module-24/N24.3-fenetre-code-incorrect.html` (carte, W30-lot1)
- `images-module-24/N24.3-fenetre-prelevement-sepa.html` (carte, W30-lot1)
- `images-module-24/N24.3-regler-maintenant-choix.html` (carte, W30-lot1)
- `images-module-24/N24.3-regler-maintenant-rien-a-payer.html` (carte, W30-lot1)
- `images-module-24/N24.3-regler-maintenant-virement.html` (carte, W30-lot1)
- `images-module-24/N24.4-resilier-a-l-annee.html` (carte, W30-lot1)
- `images-module-24/N24.4-resilier-date-future.html` (carte, W30-lot1)
- `images-module-24/N24.4-resilier-fenetre.html` (carte, W30-lot1)
- `images-module-24/N24.4-resilier-refus-code.html` (carte, W30-lot1)
- `images-module-24/N24.4-resilier-refus-nom.html` (carte, W30-lot1)
- `images-module-24/N24.4-resilier-refus-poste-reconnu.html` (carte, W30-lot1)
- `images-module-24/N24.5-reactiver-fenetre.html` (carte, W30-lot1)
- `images-module-24/N24.5-reactiver-refus-societe-effacee.html` (carte, W30-lot1)
- `images-module-24/N24.5-reactiver-refus-societe-revoquee.html` (carte, W30-lot1)
- `images-module-24/N24.6-avoir-de-piliqi.html` (carte, W30-lot1)
- `images-module-24/N24.6-facture-de-l-annee.html` (carte, W30-lot1)
- `images-module-24/N24.6-facture-de-piliqi-deux-territoires.html` (carte, W30-lot1)
- `images-module-24/N24.6-facture-factures-au-dela.html` (carte, W30-lot1)
- `images-module-24/N24.6-facture-hausse-en-cours-d-annee.html` (carte, W30-lot1)
- `images-module-25/N25.16-vue-du-mois.html` (carte, W30-lot1)
- `images-module-25/N25.18-statistiques-jour.html` (carte, W30-lot1)
- `images-module-25/N25.21-ecrire-formule-propre.html` (carte, W30-lot1)
- `images-module-25/N25.21-fiche-abonnement-formule-propre-en-vigueur.html` (carte, W30-lot1)
- `images-module-25/N25.21-fiche-abonnement-sans-formule-propre.html` (carte, W30-lot1)
- `images-module-25/N25.21-geste-formule-propre-en-attente.html` (carte, W30-lot1)
- `images-module-25/N25.21-geste-formule-propre-refus-meme-operateur.html` (carte, W30-lot1)
- `images-module-25/N25.4-fiche-societe-validee-abonnement.html` (carte, W30-lot1)
- `site-public/SP1-accueil.html` (carte, W30-lot1)
- `site-public/SP10-aide-et-contact.html` (carte, W30-lot1)
- `site-public/SP13-avec-votre-comptable.html` (carte, W30-lot1)
- `site-public/SP16-aide-enregistrer-un-paiement-recu.html` (carte, W30-lot1)

## Ce qui reste pour la vague C (après le commit des règles de W30 lot 2)

169 pages vivantes, 36 variantes à corriger, 2 variantes figées (recouvrements.tsv). Chaque page y prend aussi le changement de W29 ou de W27i qui la touche.

- `images-module-17/N17.10-impots-et-taxes-depot-note-expert-comptable-declare.html` (W27i)
- `images-module-17/R17.1-tva-trimestrielle-marge-et-ventes-dans-l-union.html` (W27i)
- `images-module-1d/images-module-17-N17.10-impots-et-taxes-expert-comptable-declare.html` (W27i) ; variantes : `images-module-17/N17.10-impots-et-taxes-expert-comptable-declare.html`
- `images-module-1d/images-module-17-N17.10-noter-un-depot-fenetre-expert-comptable-declare.html` (W27i) ; variantes : `images-module-17/N17.10-noter-un-depot-fenetre-expert-comptable-declare.html`
- `images-module-1d/images-module-18-F18.8-N17.10-impots-et-taxes-expert-comptable-declare.html` (W27i) ; variantes : `images-module-18/F18.8-N17.10-impots-et-taxes-expert-comptable-declare.html`
- `images-module-03/E3.13-echeancier-sans-jour-de-depot.html` (W27i, W30-lot2)
- `images-module-03/F3.15-echeancier-vers-le.html` (W27i, W30-lot2)
- `images-module-09-exemples/X9.4-charge-honoraires.html` (W28)
- `images-module-13/R13.1-credit-de-tva-de-depart-societe-du-cabinet-apres.html` (W28)
- `images-module-13/R13.1-credit-de-tva-de-depart-societe-du-cabinet.html` (W28)
- `images-module-13/R13.1-regime-de-tva-societe-du-cabinet-apres.html` (W28)
- `images-module-13/R13.1-regime-de-tva-societe-du-cabinet.html` (W28)
- `images-module-13/R13.5-etablissements-societe-du-cabinet.html` (W28)
- `images-module-1d/NC1-menu-du-compte-administration-du-cabinet.html` (W28)
- `images-module-1d/NC2-comptes-administration-du-cabinet.html` (W28)
- `images-module-1d/NC3-factures-d-achat-recues-cabinet.html` (W28)
- `images-module-1d/REF-14-menu-proprietaire-administration-du-cabinet.html` (W28)
- `images-module-21/N21.1-fenetre-noter-demande-espace-cabinet.html` (W28)
- `images-module-26/N25.2-administration-societe-cabinet-vue-proprietaire.html` (W28)
- `images-module-26b/N26.22-administration-societe-cabinet-page-comptes.html` (W28)
- `images-module-1d/images-module-04-E4.3-fiche-client-reprendre-l-identite.html` (W28, W29)
- `images-module-1d/images-module-09-exemples-X9.4-facture-recue-honoraires.html` (W28, W29) ; variantes : `images-module-09-exemples/X9.4-facture-recue-honoraires.html`
- `images-module-2/A1-inscription-type.html` (W28, W29)
- `images-module-2/A2-cabinet-code.html` (W28, W29)
- `images-module-2/A3-inscription-proprietaire.html` (W28, W29)
- `images-module-1d/REF-13-menu-proprietaire-panneau-du-cabinet.html` (W28, W29, W30-lot2)
- `images-module-1d/images-module-17-N17.5-honoraires-emettre-une-facture.html` (W28, W29, W30-lot2) ; variantes : `images-module-17/N17.5-honoraires-emettre-une-facture.html`
- `images-module-1d/images-module-17-N17.5-honoraires-lecture-sans-droit-de-vendre.html` (W28, W29, W30-lot2) ; variantes : `images-module-17/N17.5-honoraires-lecture-sans-droit-de-vendre.html`
- `images-module-2/A2-inscription-cabinet.html` (W28, W29, W30-lot2)
- `images-module-26/N26.1-panneau-etablissement-cabinet-ou-il-facture-ses.html` (W28, W29, W30-lot2)
- `site-public/SP6-cabinets.html` (W28, W30-lot1, W30-lot2)
- `images-module-17/N17.5-honoraires-facturer-apres-emission-cinq-factures.html` (W28, W30-lot2)
- `images-module-17/N17.5-honoraires-mettre-de-cote.html` (W28, W30-lot2)
- `images-module-1d/images-module-17-N17.5-honoraires-a-facturer-liste.html` (W28, W30-lot2) ; variantes : `images-module-17/N17.5-honoraires-a-facturer-liste.html`
- `site-public/SP8-abonnements.html` (W28, carte, W30-lot1, W30-lot2)
- `images-module-1d/images-module-24-N24.1-abonnement-cabinet-espace-du-cabinet.html` (W28, carte, W30-lot2) ; variantes : `images-module-24/N24.1-abonnement-cabinet-espace-du-cabinet.html`
- `images-module-1d/images-module-24-N24.1-abonnement-cabinet.html` (W28, carte, W30-lot2) ; variantes : `images-module-24/N24.1-abonnement-cabinet.html`
- `images-module-24/N24.1-onglet-factures-piliqi-cabinet-exemple.html` (W28, carte, W30-lot2)
- `images-module-2/A1-inscription-type-choisi.html` (W29)
- `images-module-2/A1-inscription-type-refus.html` (W29)
- `images-module-03/F3.7-la-societe-type-de-societe.html` (W30-lot1)
- `images-module-23/R23.2-banque-versement-du-prestataire-a-affecter.html` (W30-lot1)
- `images-module-23/R23.2-banque-versement-du-prestataire-affecte.html` (W30-lot1)
- `images-module-26b/F14.11a-R23.2-banque-versement-du-prestataire-affecte.html` (W30-lot1)
- `images-module-03/E3.13-a-traiter-changement-de-reglage-fiscal.html` (W30-lot2)
- `images-module-03/F3.15-a-traiter-echeance-vers-le.html` (W30-lot2)
- `images-module-03/R3.5-menu-du-cabinet-version-des-regles.html` (W30-lot2)
- `images-module-09/F9.4-dossier-du-cabinet-date-de-l-obligation.html` (W30-lot2)
- `images-module-09/R9.4-bilan-d-ouverture-du-dossier-apres.html` (W30-lot2)
- `images-module-09/R9.4-bilan-d-ouverture-du-dossier.html` (W30-lot2)
- `images-module-09/R9.4-identification-du-client-vigilance-apres.html` (W30-lot2)
- `images-module-09/R9.4-identification-du-client-vigilance.html` (W30-lot2)
- `images-module-13/N13.1-dossier-dr-k-apres-acceptation-sa-demande-lien.html` (W30-lot2)
- `images-module-13/N13.1-fenetre-noter-date-fin-relation-avec-client-dont-apres.html` (W30-lot2)
- `images-module-13/N13.1-fenetre-noter-date-fin-relation-avec-client-dont.html` (W30-lot2)
- `images-module-13/N13.2-equipe-du-dossier-deja-un-signataire.html` (W30-lot2)
- `images-module-13/N13.2-equipe-du-dossier-qualite-perdue.html` (W30-lot2)
- `images-module-13/N13.2-page-dossiers-vue-pr-paul-r.html` (W30-lot2)
- `images-module-13/N13.3-retrait-invitation-envoyee-cabinet-confirmation-apres.html` (W30-lot2)
- `images-module-13/N13.3-retrait-invitation-envoyee-cabinet-confirmation.html` (W30-lot2)
- `images-module-13/N13.6-portefeuille-proprietaire.html` (W30-lot2)
- `images-module-13/R13.1-accueil-cabinet-suspendu.html` (W30-lot2)
- `images-module-13/R13.1-accueil-proprietaire-etapes-depliees.html` (W30-lot2)
- `images-module-13/R13.3-dossiers-vide.html` (W30-lot2)
- `images-module-16/N16.1-portefeuille-cabinet-entree-menu.html` (W30-lot2)
- `images-module-16/Q16.2-tuiles-et-graphique-de-la-synthese.html` (W30-lot2)
- `images-module-16/R16.4-recettes-et-depenses.html` (W30-lot2)
- `images-module-16/R16.7-journal-des-dossiers-proprietaire.html` (W30-lot2)
- `images-module-17/R17.1-mon-temps-proprietaire-du-cabinet-apres.html` (W30-lot2)
- `images-module-17/R17.1-mon-temps-proprietaire-du-cabinet.html` (W30-lot2)
- `images-module-17/R17.1-tva-noter-le-depot.html` (W30-lot2)
- `images-module-17/R17.2-controles-dossier-bnc.html` (W30-lot2)
- `images-module-17/R17.3-declaration-2035-a-preparer.html` (W30-lot2)
- `images-module-17/R17.3-declaration-2035-deposee-et-notee.html` (W30-lot2)
- `images-module-17/R17.3-declaration-2035-noter-le-depot.html` (W30-lot2)
- `images-module-17/R17.3-declaration-2035-preparee.html` (W30-lot2)
- `images-module-17/R17.5-echeancier-dates-2028-a-confirmer.html` (W30-lot2)
- `images-module-18/F18.2-R15.2-a-faire-filtre-par-dossier.html` (W30-lot2)
- `images-module-18/F18.2-R15.2-a-traiter-retire.html` (W30-lot2)
- `images-module-18/F18.2-R16.2-fiche-collaboratrice.html` (W30-lot2)
- `images-module-18/N18.2-revue-annuelle-vigilance-dossier-apres.html` (W30-lot2)
- `images-module-18/N18.2-revue-annuelle-vigilance-dossier.html` (W30-lot2)
- `images-module-18/R18.1-onglets-lien-termine-paie-0731-claire-d.html` (W30-lot2)
- `images-module-18/R18.1-onglets-lien-termine.html` (W30-lot2)
- `images-module-1d/REF-11-menu-proprietaire-espace-du-cabinet.html` (W30-lot2)
- `images-module-1d/images-module-13-N13.1-fiche-membre-qualite-radiee.html` (W30-lot2) ; variantes : `images-module-13/N13.1-fiche-membre-qualite-radiee.html`
- `images-module-1d/images-module-13-R13.1-accueil-cabinet-non-actif.html` (W30-lot2) ; variantes : `images-module-13/R13.1-accueil-cabinet-non-actif.html`
- `images-module-1d/images-module-13-R13.1-accueil-sans-dossier.html` (W30-lot2) ; variantes : `images-module-13/R13.1-accueil-sans-dossier.html`
- `images-module-1d/images-module-13-R13.3-inviter-limite-du-jour.html` (W30-lot2) ; variantes : `images-module-13/R13.3-inviter-limite-du-jour.html`
- `images-module-1d/images-module-13-R13.3-inviter-sur-piliqi.html` (W30-lot2) ; variantes : `images-module-13/R13.3-inviter-sur-piliqi.html`
- `images-module-1d/images-module-18-F18.2-R15.2-a-faire-du-cabinet.html` (W30-lot2) ; variantes : `images-module-18/F18.2-R15.2-a-faire-du-cabinet.html`
- `images-module-1d/images-module-21-R21.1-menu-du-cabinet-donnees-personnelles.html` (W30-lot2) ; variantes : `images-module-21/R21.1-menu-du-cabinet-donnees-personnelles.html`
- `images-module-1d/images-module-22-R22.1-menu-du-cabinet-api-et-webhooks.html` (W30-lot2) ; variantes : `images-module-22/R22.1-menu-du-cabinet-api-et-webhooks.html`
- `images-module-1d/images-module-26b-F26.22-N13.1-fiche-d-un-membre.html` (W30-lot2) ; variantes : `images-module-26b/F26.22-N13.1-fiche-d-un-membre.html`
- `images-module-1d/images-module-26b-F26.22-N13.3-retirer-un-membre.html` (W30-lot2) ; variantes : `images-module-26b/F26.22-N13.3-retirer-un-membre.html`
- `images-module-1d/images-module-26b-F26.22-R13.1-accueil-proprietaire.html` (W30-lot2) ; variantes : `images-module-26b/F26.22-R13.1-accueil-proprietaire.html`
- `images-module-1d/images-module-2d-VC7-membre-a-declarer.html` (W30-lot2) ; variantes : `images-module-1c/images-module-2d-VC7-membre-a-declarer.html`, `images-module-2d/VC7-membre-a-declarer.html`
- `images-module-1d/images-module-2d-VC7-membre-verifiee.html` (W30-lot2) ; variantes : `images-module-1c/images-module-2d-VC7-membre-verifiee.html`, `images-module-2d/VC7-membre-verifiee.html`
- `images-module-26/N26.1-revue-annuelle-vigilance-dossier-cabinet.html` (W30-lot2)
- `images-module-26/N26.2-cloche-ouverte-avec-sa-carte-vue-ines-b-membre-c.html` (W30-lot2)
- `images-module-26/N26.2-menu-compte-ouvert-vu-ines-b-membre-cabinet.html` (W30-lot2)
- `images-module-26/N26.2-palette-ctrl-k-ouverte-vue-ines-b-membre-cabinet.html` (W30-lot2)
- `images-module-26b/F14.11a-F26.2-fiche-chef-de-mission-atelier-morel.html` (W30-lot2)
- `images-module-26b/F26.22-F26.2-fiche-collaboratrice-troc-multimedia.html` (W30-lot2)
- `images-module-26b/F26.22-N13.2-equipe-du-dossier.html` (W30-lot2)
- `images-module-26b/F26.22-R13.2-accueil-chef-de-mission.html` (W30-lot2)
- `images-module-26b/F26.22-R13.3-dossiers-membre.html` (W30-lot2)
- `images-module-26b/F26.22-R13.3-dossiers-proprietaire.html` (W30-lot2)
- `images-module-26b/F26.22-R13.4-equipes-des-dossiers.html` (W30-lot2)
- `images-module-26b/F26.22-R16.2-fiche-chef-de-mission.html` (W30-lot2)
- `images-module-26b/F26.22-R16.7-journal-des-dossiers-membre.html` (W30-lot2)
- `images-module-26b/F26.22-R17.1-tva-lien-termine.html` (W30-lot2)
- `images-module-26b/F26.22-R17.5-echeancier-chef-de-mission.html` (W30-lot2)
- `images-module-26b/N16.10-refus-demande-lien-dr-k-apres.html` (W30-lot2)
- `images-module-26b/N16.10-refus-demande-lien-dr-k.html` (W30-lot2)
- `images-module-26b/N26.22-noter-date-fin-relation-avec-client-apres.html` (W30-lot2)
- `images-module-26b/N26.22-noter-date-fin-relation-avec-client.html` (W30-lot2)
- `images-module-26b/N26.22-retrait-invitation-ou-demande-rattachement-envoy-apres.html` (W30-lot2)
- `images-module-26b/N26.22-retrait-invitation-ou-demande-rattachement-envoy.html` (W30-lot2)
- `images-module-26b/N26.22-revue-annuelle-vigilance-dossier-apres.html` (W30-lot2)
- `images-module-26b/N26.22-revue-annuelle-vigilance-dossier.html` (W30-lot2)
- `images-module-2d/VC1-verification-cabinet-v2.html` (W30-lot2)
- `images-module-2d/VC2-bulle-inscription.html` (W30-lot2)
- `images-module-2d/VC2-verification-cabinet-69-20Y-attestation.html` (W30-lot2)
- `images-module-2d/VC2-verification-cabinet-verifiee.html` (W30-lot2)
- `images-module-2d/VC3-code-expire-bientot.html` (W30-lot2)
- `images-module-2d/VC3-courrier-attente.html` (W30-lot2)
- `images-module-2d/VC3-courrier-epuise.html` (W30-lot2)
- `images-module-2d/VC3-depot-de-pieces.html` (W30-lot2)
- `images-module-2d/VC3-nouveau-courrier.html` (W30-lot2)
- `images-module-2d/VC3-piece-deposee.html` (W30-lot2)
- `images-module-2d/VC4-attestation.html` (W30-lot2)
- `images-module-2d/VC4-declarer.html` (W30-lot2)
- `images-module-2d/VC4-modifier.html` (W30-lot2)
- `images-module-2d/VC4-ordre-a-declarer.html` (W30-lot2)
- `images-module-2d/VC4-ordre-a-reverifier.html` (W30-lot2)
- `images-module-2d/VC4-ordre-en-attente.html` (W30-lot2)
- `images-module-2d/VC4-ordre-introuvable.html` (W30-lot2)
- `images-module-2d/VC4-ordre-radiee.html` (W30-lot2)
- `images-module-2d/VC5-code-en-attente.html` (W30-lot2)
- `images-module-2d/VC6-cabinet-resilie.html` (W30-lot2)
- `images-module-2d/VC6-cabinet-revoque.html` (W30-lot2)
- `images-module-2d/VC6-cabinet-suspendu.html` (W30-lot2)
- `images-module-13/N13.5-invitation-du-cabinet.html` (carte, W30-lot1, W30-lot2)
- `images-module-1d/images-module-24-E24.9-conditions-generales-abonnement.html` (carte, W30-lot1, W30-lot2)
- `images-module-24/N24.9-apercu-pdf-version-conditions-generales.html` (carte, W30-lot1, W30-lot2)
- `images-module-2b/N24.9-apercu-pdf-conditions-generales-version-03-12-20.html` (carte, W30-lot1, W30-lot2)
- `images-module-2b/N24.9-apercu-pdf-version-acceptee-conditions-generales.html` (carte, W30-lot1, W30-lot2)
- `images-module-1d/images-module-24-R24.1-inviter-sur-piliqi-qui-paie.html` (carte, W30-lot2) ; variantes : `images-module-24/R24.1-inviter-sur-piliqi-qui-paie.html`
- `images-module-1d/images-module-24-R24.2-accueil-du-cabinet-espace-du-cabinet.html` (carte, W30-lot2) ; variantes : `images-module-24/R24.2-accueil-du-cabinet-espace-du-cabinet.html`
- `images-module-1d/images-module-24-R24.2-accueil-du-cabinet-menu-et-a-faire.html` (carte, W30-lot2) ; variantes : `images-module-24/R24.2-accueil-du-cabinet-menu-et-a-faire.html`
- `images-module-1d/images-module-25-R25.2-menu-du-cabinet-assistance-de-piliqi.html` (carte, W30-lot2) ; variantes : `images-module-25/R25.2-menu-du-cabinet-assistance-de-piliqi.html`
- `images-module-1d/images-module-26-N26.2-maintenance-bandeau-cabinet.html` (carte, W30-lot2) ; variantes : `images-module-26/N26.2-maintenance-bandeau-cabinet.html`
- `images-module-1d/images-module-26-N26.3-trop-de-demandes-cabinet.html` (carte, W30-lot2) ; variantes : `images-module-26/N26.3-trop-de-demandes-cabinet.html`
- `images-module-1d/images-module-26-N26.4-connexion-cabinet-perdue.html` (carte, W30-lot2) ; variantes : `images-module-26/N26.4-connexion-cabinet-perdue.html`
- `images-module-1d/images-module-26-R26.1-menu-du-compte-du-cabinet-informations-legales.html` (carte, W30-lot2) ; variantes : `images-module-26/R26.1-menu-du-compte-du-cabinet-informations-legales.html`
- `images-module-1d/images-module-26-R26.1-menu-du-compte-du-cabinet-ouvert.html` (carte, W30-lot2) ; variantes : `images-module-26/R26.1-menu-du-compte-du-cabinet-ouvert.html`
- `images-module-1d/images-module-26-R26.2-carte-de-notification-cabinet-ouverture-de-session.html` (carte, W30-lot2) ; variantes : `images-module-26/R26.2-carte-de-notification-cabinet-ouverture-de-session.html`
- `images-module-1d/images-module-26-R26.2-carte-de-notification-cabinet-trois-cartes.html` (carte, W30-lot2) ; variantes : `images-module-26/R26.2-carte-de-notification-cabinet-trois-cartes.html`
- `images-module-1d/images-module-26-R26.2-carte-de-notification-cabinet-une-carte.html` (carte, W30-lot2) ; variantes : `images-module-26/R26.2-carte-de-notification-cabinet-une-carte.html`
- `images-module-24/N24.1-retrait-invitation-envoyee-cabinet-confirmation-apres.html` (carte, W30-lot2)
- `images-module-24/N24.1-retrait-invitation-envoyee-cabinet-confirmation.html` (carte, W30-lot2)
- `images-module-24/N24.14-dossiers-invitation-en-attente.html` (carte, W30-lot2)
- `images-module-24/N24.2-fenetre-changer-moyen-paiement-cabinet-exemple.html` (carte, W30-lot2)
- `images-module-24/R24.1-dossiers-invitations-envoyees-qui-paie.html` (carte, W30-lot2)
- `images-module-26/N26.2-cloche-ouverte-avec-sa-carte-vue-paul-r-membre-c.html` (carte, W30-lot2)
- `images-module-26/N26.2-menu-compte-ouvert-vu-paul-r-membre-cabinet.html` (carte, W30-lot2)
- `images-module-26/N26.2-palette-ctrl-k-ouverte-vue-claire-proprietaire-c.html` (carte, W30-lot2)
- `images-module-26/N26.2-palette-ctrl-k-ouverte-vue-paul-r-membre-cabinet.html` (carte, W30-lot2)

Parmi elles, les 10 entrées de W27i renvoyées à la vague C (7 pages vivantes et 3 variantes de ces lignes, déjà comptées ci-dessus) : W27i-C2 `images-module-03/E3.13-echeancier-sans-jour-de-depot.html`, W27i-C3 `images-module-03/F3.15-echeancier-vers-le.html`, W27i-C8 `images-module-17/N17.10-impots-et-taxes-depot-note-expert-comptable-declare.html`, W27i-C11 `images-module-17/N17.10-impots-et-taxes-expert-comptable-declare.html`, W27i-C12 `images-module-1d/images-module-17-N17.10-impots-et-taxes-expert-comptable-declare.html`, W27i-C15 `images-module-17/N17.10-noter-un-depot-fenetre-expert-comptable-declare.html`, W27i-C16 `images-module-1d/images-module-17-N17.10-noter-un-depot-fenetre-expert-comptable-declare.html`, W27i-C19 `images-module-17/R17.1-tva-trimestrielle-marge-et-ventes-dans-l-union.html`, W27i-C22 `images-module-18/F18.8-N17.10-impots-et-taxes-expert-comptable-declare.html`, W27i-C23 `images-module-1d/images-module-18-F18.8-N17.10-impots-et-taxes-expert-comptable-declare.html`.

## Décisions de Claude (questions.md)

- Q19. A1-inscription-type-choisi et A1-inscription-type-refus en vague C (décision de Claude, option recommandée).
- Q20. Mot de passe des autres états de la création (remises) (décision de Claude, option recommandée).
- Q21. État « étape 4 » de la création des remises gardé (décision de Claude, option recommandée).
- Q22. Mot de passe au récapitulatif de la création (module 1) (décision de Claude, option recommandée).
- Q23. F6.10 vue par R. Diallo : en-tête, menu et « Contre-passer » (décision de Claude, option recommandée).
- Q24. W27i partagé entre la vague A et la vague C (décision de Claude, option recommandée).
- Q25. Bloc « Votre vente » de B-equipe des remises (décision de Claude, option recommandée).
- Q26. Index des modules 1 et 2 : étapes renumérotées (décision de Claude, option recommandée).
- Q27. Documents des modules qui nomment des pages retirées ou décrivent la case (décision de Claude, option recommandée).
- Q28. Postes reconnus en lecture seule : « Caisse » au menu (décision de Claude, option recommandée).
- Q29. Citations de comptes-et-equipe.md l. 34 devenues fausses (décision de Claude, option recommandée).
- Q30. E23.6, REF-1, REF-2 et REF-6 restent en vague A (décision de Claude, option recommandée).
- Q31. N6.10-caisses : « Fermer ma caisse » grisé (décision de Claude, option recommandée).
- Q32. Découpage de la vague A en lots et ordre du dessin (décision de Claude, option recommandée).
- Q33. Empreintes « avant dessin » de la porte de la vague A (décision de Claude, option recommandée).
- Q34. Pages que le relevé de W29 n'a pas vues (balayage indépendant) (décision de Claude, option recommandée).

Décisions déjà écrites qui servent ici : Q1. F6.10, ticket sans le bouton « Avoir » ; Q2. N22.2 et les autres pages de l'API ; Q4. Pages qui omettent « Paiement en ligne » et vague B ; Q6. Page qu'un lot change et qu'un autre retire ; Q7. Lignes d'un lot qui visent une variante figée ; Q8. Empreintes « avant dessin » de W27 et de W28 ; Q9. Texte de T7 (transmission retenue par une caisse ouverte) ; Q10. Cibles des liens vers les pages retirées ; Q12. Suggestions de la maquette cliquable qui nomment une page retirée ; Q13. Pages dont le seul changement est « Caisse » en tête de « Ventes » ; Q18. Variantes d'un écran retiré que le lot ne cite pas.

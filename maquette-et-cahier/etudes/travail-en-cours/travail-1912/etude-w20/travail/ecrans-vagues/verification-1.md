# Vérification 1 : vagues A, B et C des pages de la maquette

Relecture indépendante, sans rien corriger. La maquette est à 9e5a6807, propre ; les règles sont à 84734c3d. Les outils et les sorties du vérificateur sont dans `/tmp/claude-0/s/776445562285/scratchpad/verif-vagues-1/`. Aucun fichier d'origine n'a été changé : les lots, la porte et les empreintes gardent leurs heures d'avant la vérification.

**Verdict : aucun défaut bloquant. Trois défauts non bloquants, plus des remarques.**

## 1. Complétude

- `recouvrements.tsv` compte 529 pages vivantes : 170 en A, 188 en B et 171 en C. Chacune a une seule vague.
- Chaque page des relevés se retrouve dans `recouvrements-lignes.tsv` (`outils/completude.py`) :

  | Relevé | Pages retrouvées |
  |---|---|
  | W27i | 25 sur 25 |
  | W28 | 38, plus les 43 de l'étude |
  | W29 recalé | 308 |
  | Carte | 293, plus les 174 des consignes |
  | W30 lot 1 | 179 |
  | W30 lot 2 | 200 |

  Deux sortes de lignes manquent, toutes deux admises. Ce sont 5 copies `depart-*`, notées figées par W28, et 2 chemins `moteur/parties/05/sortie/…` des consignes de la carte, qui ne sont pas des pages. Les 15 lignes « hors table » sont les 8 pages retirées par Q6.
- Vagues recalculées de façon indépendante selon le principe de la dernière dépendance (`outils/vagues.py`) :
  - 524 pages tombent dans la même vague.
  - Trois écarts sont justifiés : A1-inscription-type-choisi et A1-inscription-type-refus passent de A à C (Q19), et F3.7 passe de B à C (Q11).
  - Deux écarts ne le sont pas : défaut n° 1 ci-dessous.
- **Règle du nom de fichier, dans les deux sens.**
  - En C, seules les deux pages N13.5 du défaut n° 1 n'ont pas d'autre raison que la règle du nom de fichier.
  - En B, 32 pages n'ont pas de compte qui regarde. Celles qui parlent d'un cabinet sont SP1, SP2, SP9 et SP13 du site public, et les index des modules 11, 13, 24 et 25. Le relevé du cabinet de W30 lot 2 (`releve-ecrans-cabinet.md`, partie f) les dit « GARDER » : W30 lot 2 ne les change pas.
  - Les pages du site public que W30 lot 2 récrit, SP6 et SP8, sont bien en C, avec A2-inscription-cabinet et les pages N24.1 du cabinet.
  - Aucune page d'un cabinet n'est donc dessinée en B avant les règles de W30 lot 2.
- **Thèmes en vague A.** Aucune page de vague A ne porte les lots carte, W28 ou W30, et aucun de ses changements ne touche la carte, l'abonnement, le paiement par lien, la commission, la place des documents ou le cabinet.
  - Les comptes qui regardent sont le propriétaire de SAS Mobile Express, de SAS Maison Ferrand, de SARL Troc Multimédia, de SAS Lebrun Mobile ou de SAS Atelier Morel, ou un administrateur de SAS Mobile Express. Il y a aussi 34 pages publiques ou index.
  - Parmi ces pages, 64 contiennent un mot de ces thèmes. Je les ai toutes relues : ce sont des mentions sans rapport, par exemple « 128 Go », « Indemnité forfaitaire », Cabinet Exemple comme fournisseur, « le cabinet » dans l'aide du livre de police, le choix « Cabinet » de l'inscription, ou les pages « Mon cabinet » vues par le propriétaire.
  - images-module-2/index.html décrit aussi les deux pages d'inscription d'un cabinet, mais W28 ne change pas cet index.
- **Un seul lot par page.** Chaque page de vague A est dans un seul lot : 224 entrées et 170 pages vivantes, sans doublon. Les 10 entrées que W27i renvoie en C restent en C, avec le changement W27i écrit dans leur ligne. Les 33 lignes B ou C qui portent W29 ont toutes le texte de W29.
- **25 pages tirées au hasard** (graine 20261224, `outils/tirage.py`) et relues dans la maquette : toutes justes. Les consignes, menus avant et cibles, bandes, textes à ôter et figées concordent avec la page. Le menu cible suit REF-8 et les raccourcis suivent tableau-de-bord.md l. 26.

## 2. Exactitude

- **Chaque consigne lue contre les règles.** J'ai découpé les `ce_qui_change` des 224 entrées sur « // » (`phrases-cqc.txt`). Ils donnent 48 phrases distinctes, toutes lues, d'abord les plus rares. Aucune ne va contre une règle :
  - **Transmission (T1 à T7, W29f) :**
    - le nouveau propriétaire a « vente comprise » (comptes-et-equipe.md l. 103) ;
    - « sauf celles de vente » reste pour l'ancien propriétaire (l. 107) ;
    - la proposition attend les caisses non vides, une caisse vide se fermant d'elle-même (l. 103, caisse-et-clotures.md l. 40) ;
    - T7 garde une caisse « avec des ventes du jour », exemple fixe de la page (Q9).
  - **F6.10 (W29i-C2) :** la page passe au vendeur R. Diallo. J'ai vérifié son modèle d'autorisations (images-module-1/B-autorisations-vendeur.html) : « Avoirs : créer » et « Paiements : contre-passer » non cochés, « Envoyer et relancer » coché, comme la consigne le dit.
  - **Bouton « Nouveau paiement » du propriétaire :** il suit paiements-et-avoirs.md l. 31.
  - **Remboursement par le propriétaire :** il suit paiements-et-avoirs.md l. 62.
  - **Bouton « Fermer ma caisse » grisé, avec sa bulle :** il suit caisse-et-clotures.md l. 40.
  - **Raccourcis :** ils suivent tableau-de-bord.md l. 26.
  - **Établissement en lecture seule :** il suit societe-et-etablissements.md l. 18 et Q28.
  - **Mot de passe au récapitulatif de la création :** il suit societe-et-etablissements.md l. 45 et Q20 à Q22.
  - **E-reporting par journée (W27i) :** il suit facture-electronique.md l. 100.
- **Citations.** Les lots citent 15 couples « fichier, ligne ». Je les ai tous relus à 84734c3d et ils concordent :
  - comptes-et-equipe.md l. 31, 32, 33, 35, 36 et 103 ;
  - caisse-et-clotures.md l. 18, 40 et 52 ;
  - facture-electronique.md l. 100 ;
  - paiements-et-avoirs.md l. 31 et 62 ;
  - societe-et-etablissements.md l. 18 et 45 ;
  - tableau-de-bord.md l. 26.

  J'ai aussi relu comptes-et-equipe.md l. 34 et l. 107, caisse-et-clotures.md l. 39 et l. 84, ecrans.md l. 96, nouveau-piliqi.md l. 35 et api-et-webhooks.md l. 16.
- **Textes à ôter et à ajouter** (`outils/entrees.py`, sur les 224 entrées) :
  - chaque texte de `doit_disparaitre` est sur la page aujourd'hui, et aucun de `doit_apparaitre` n'y est déjà ;
  - les textes de bande concordent ;
  - aucune mention visible de « moi-même ici » n'est laissée sans consigne.

  Un grep indépendant trouve 218 pages HTML avec « moi-même ici », hors `depart-*`, soit le même nombre que le balayage.
- **Montants.** Aucun montant n'est inventé : il n'y a ni « € » ni nombre à virgule dans les lots W29 et W27i. Chaque montant de `changement_de_chaque_lot` a sa source (`outils/montants_table.py`, 0 sans source).
- **Variantes figées** (`outils/variantes.py`). J'ai recalculé les variantes de chacune des 529 lignes en comparant le texte visible, sans la bande. Il y a 0 écart, avec 114 variantes à corriger et 65 figées.
- **Pages retirées.** Toutes les variantes existantes des écrans retirés par W29 sont listées : L2 ×2, A-creation-etape-3 ×4, B-cocher-je-vends ×3, C1 ×3, C2 ×3 et N22.3, soit 16. Aucun index ne relie N22.3. Seul images-module-2/index.html relie L2, et cette page est dans W29b.

## 3. Outil (porte-lot-w29.py)

- **Porte officielle relancée** (sortie dans `o-porte-officielle.txt`, empreintes écrites dans une copie) :

  | Section | Résultat |
  |---|---|
  | A, montants | 0 |
  | B, consignes justes avant le dessin | **0** |
  | C, D, E | 0 (pas encore dessiné) |
  | Reste à dessiner | 224 |
  | F, pages à retirer | 16 |
  | G, liens à relier | 93 |
  | Total | 333, code de sortie 1 (attendu avant le dessin) |

- **Copie de travail.** La copie `porte-copie.py` ne diffère de l'original que par `LOTS_DIR`, qui pointe vers `faux/lots`. Sur les lots justes, elle donne le même résultat que l'original.
- **Premier essai de faux cas** (`outils/falsifier.py`, sortie `o-porte-copie-faux.txt`). Dix fautes ont été semées et la porte les refuse toutes : 1 en A et 10 lignes en B.
  - « Total 12,50 € » ajouté : montant refusé (A).
  - « Votre entreprise », qui est déjà sur la page, mis à ajouter.
  - Un texte absent mis à ôter, sur W29b et sur W27i.
  - PR1 ôtée de son lot : page vivante de vague A dans aucun lot.
  - W29h-C16 recopiée dans W29i : page dans deux lots.
  - Figée de W29c-C14 effacée du champ `figees` : figée absente, et compte des figées rompu (28 pour 29 attendues).
  - « Je vends moi-même ici » ôté d'une consigne : mention sans consigne.
  - Menu cible sans « Caisse » en tête de « Ventes ».
  - Citation de la ligne 9999.
- **Second essai** (`o-porte-copie-faux2.txt`). Deux fautes ont été semées et la porte les refuse : 5 lignes en B.
  - Une page de vague B (N23.1) ajoutée à W29j : refusée comme page qui n'est pas de vague A, compte de 163 pages pour 162, menu changé, et ligne de bande sans consigne.
  - Un `alt` qui cite la case ôté de ses consignes : mention sans consigne.

## 4. W29 recalé

Ses écarts avec l'ancien relevé sont tous expliqués dans `w29-releve/ecart-avec-l-ancien.md` :

- le relevé refait sur 9e5a6807 est identique à l'ancien (308 lignes) ;
- après le recalage, 70 lignes diffèrent :
  - 33 par leur changement : 32 à faire et 1 page de l'API ;
  - 37 par leur seul état : 19 `depart`, 6 pages cabinet de W28 et 12 pages à retirer ;
- la différence avec W26 porte sur 3 pages, sans qu'aucune marque W29 bouge.

`trous-du-releve-w30.md` ne compte aucun trou. L'omission de « Paiement en ligne » y est permise par nouveau-piliqi.md l. 35.

## Défauts non bloquants

1. **Deux pages N13.5 sont en vague C pour une raison inexacte.** Il s'agit de `images-module-13/N13.5-invitation-du-cabinet-votre-abonnement-commence.html` et de `…-commence-sans-la-complete.html`.
   - Leurs lots sont carte et W30 lot 1. La raison donnée, « page sans menu qui s'adresse à un cabinet », vient de la seule règle sur le nom du fichier.
   - Ces pages s'adressent à la société invitée, future propriétaire de SARL Boulangerie des Quais, et non au cabinet. Aucun lot cabinet ne les touche.
   - **Correction :** passer les deux pages en vague B, avec la raison « touchée par la carte ; touchée par W30 lot 1 ». Les comptes deviennent 190 pages en B et 169 en C. Mettre à jour `recouvrements.tsv`, `recouvrements.md` (l. 161 et 162) et la liste de `vague-a.md` (l. 739 et 740).
2. **Q27 et la section D de la porte oublient des documents de module.**
   - Elles ne visent que images-module-2/TEXTES.md et les LISEZMOI des modules 1, 1b et 2.
   - La proposition W29 (point 9) cite aussi d'autres documents, qui décrivent encore la case « Je vends moi-même ici » :
     - images-module-06/LISEZMOI.md, l. 178 (F6.10) et l. 210 ;
     - images-module-22/LISEZMOI.md, l. 235, qui nomme aussi N22.3, que W29i retire ;
     - MODULE-1.md, l. 75 et l. 86 ;
     - images-remises-p1-p2/remise.json.
   - Le LISEZMOI du module 07, que cite aussi la proposition, ne contient pas la case : il n'y a rien à y faire.
   - **Correction :** dans Q27, dire pour chacun de ces documents s'il se met à jour avec les quatre autres, et alors l'ajouter à la section D de la porte, ou s'il reste tel quel comme compte rendu d'un lot passé.
3. **Nombre faux dans la porte.** La docstring de porte-lot-w29.py dit « W29 : 161 pages vivantes », alors que le code attend 162 (`ATTENDU_W29`).
   - **Correction :** écrire 162 dans la docstring.

## Remarques sans défaut

- La maquette jouable (`maquette/demo`) n'entre dans aucun relevé. Ce n'est pas un défaut : sa base dans le navigateur est arrêtée et reste telle qu'elle est (nouveau-piliqi.md l. 15).
- Le champ `who` des entrées W27i contient des restes d'en-tête. C'est antérieur à ce travail.
- Plusieurs bandes citent des numéros de ligne anciens, par exemple ecrans.md l. 96 pour « Charges de l'établissement ». C'est antérieur, et hors du champ de W29.

# Plan U de la maquette de PILIQI

## Résumé

État lu : maquette au commit `f521a7a1` (pages du commit `0d41c96e`, plan T, plus `EC/site-public/`), avec le dossier de travail de l’étude U : données fixes l. 151 à 172 et contrôles corrigés. L’étude n’a changé aucune page HTML (les pages du site public, dans le dossier de travail, sont changées par un autre travail). Les décisions de l’éditeur du 15/12/2026 (API refusée, Stripe accepté, site public à part, règles partagées) et les règles au commit `7fa07931` sont prises en compte.

- Avant l’étude (commit `0d41c96e`, `controles/resultats/2026-12-14-T/`) : 623 erreurs et 17 conflits du registre.
- Après les phases A et B (`controles/resultats/2026-12-14-U0/`) : 841 erreurs et 0 conflit. Le compte monte parce que les contrôles lisent maintenant une source (règle ou ligne des données fixes) au lieu de la valeur la plus fréquente, et parce qu’ils lisent mieux les pages (voir « Phase B »). Aucun contrôle n’a été affaibli.
- Le plan U : 1039 pages en 31 lots (U1 à U31, 35 pages au plus chacun), 277 changements (W01 à W277), 17 points (U01 à U17). Façons : claude 426, part 297, cabinet 110, copie 109, retiree 86, nouveau 6, galerie 5.
- Sur les 841 erreurs : 825 sont corrigées par un changement, 16 restent sous la question QM96 (plan à part pour les caisses), 0 sans issue. Après les lots U1 à U31, chaque contrôle est à 0, sauf `compteurs`, à 16 jusqu’au plan à part de QM96.
- Ajout du 15/12/2026 (J20, QM100) : un dixième contrôle, « établissements », relie chaque établissement nommé avec sa société, et chaque code, à sa société. Sur les mêmes pages qu’à U0, il compte 144 erreurs sur 50 pages (0 sur le site public), toutes dans des lots U et toutes corrigées par W273 à W277 (55 pages avec les copies) : « Mobile Express · Lyon LYO » et « Mobile Express · Fort-de-France · Centre FDF » (établissements de SAS Maison Ferrand) deviennent « Créteil · Soleil » (CRS) et « Saint-Denis · Centre » (SDE), même sans le nom de la société (journal d’audit, e-mail), et les pages de l’abonnement d’Atelier Morel ne montrent plus que son établissement. Son compte de départ est dans `controles/resultats/2026-12-14-U0/etablissements.json` ; attendu après les lots : 0.
- 22 lignes ajoutées aux données fixes (l. 151 à 172), 8 questions (QM92 à QM99), chacune avec son option a, que le plan suit déjà ; puis, le 15/12/2026, les l. 173 (numéros de ligne des règles) et 174 (QM100), et la question QM100. QP1 à QP3 (Stripe) sont déjà tranchées dans les règles et ne se reposent pas.
- Décisions du 15/12/2026 : 86 pages retirées (5 du transfert entre établissements, 81 de l’API), 117 pages à corriger pour Stripe, 6 écrans nouveaux du compte Stripe de la société. Les 13 pages du site public n’entrent dans aucun lot : leurs 13 erreurs de U0 sont dans `etude-u/site-public-erreurs.md` ; à la seconde porte hors lot, il n’en reste qu’une (SP1), l’autre travail ayant corrigé les douze autres.
- La porte de chaque lot est `etude-u/verif/porte-lot.py`. Essayée sur le dossier de travail : elle passe hors lot (0 problème, comptes égaux à U0, avec un vrai passage de `controles/tout.py`), et elle échoue, comme il faut, pour un lot pas encore dessiné (U1 : 56 problèmes ; U23 : 71 ; U30 : 85 ; sorties dans `etude-u/o-porte-U1.txt`, `o-porte-U23.txt`, `o-porte-U30.txt`).

## Méthode

- Tous les scripts sont lancés avec `python3 -I`. Les contrôles sont dans `controles/` ; le plan se fait par `etude-u/scripts/faire_plan.py`, qui lit les résultats U0 (`controles/resultats/2026-12-14-U0/`) et la liste des pages suivies figée à U0 (`etude-u/pages-suivies-U0.json`).
- Phase A : chaque conflit du registre est réglé par une ligne des données fixes (l. 151 et suivantes), écrite à la fin du fichier, ou par une question dont l’option a est écrite tout de suite en ligne de données fixes. Aucune valeur n’est prise parce qu’elle est la plus fréquente.
- Phase B : pour chaque sorte et chaque genre d’erreur, au moins cinq pages signalées ont été ouvertes (bande exclue). Quand un contrôle lisait mal une page, il a été corrigé, et le journal du LISEZMOI des contrôles dit pourquoi (J01 à J19).
- Phase C : chaque erreur reçoit un changement (règle citée, relue à sa ligne), « conforme » (alors le contrôle se corrige en phase B), ou une question. Chaque changement porte les identifiants des erreurs qu’il corrige (`erreurs` dans `plan.json`), pour que la porte les retrouve.
- Chaque texte cité avant « → » a été retrouvé par script à l’écran de la page qui se corrige (bande, scripts et styles exclus ; pour une page à créer, à l’écran de sa page de départ) : 0 problème. Un texte qui n’est pas à l’écran (le titre de la page) est dit sans guillemets avant la flèche.
- Façons : « part » (page à part de `images-module-1d/` d’un écran de la maquette unique, à créer ou déjà là), « claude » (page de Claude, à sa place), « cabinet » (écran de l’espace du cabinet, à sa place), « copie » (copie identique, dans le même lot, juste après sa source, avec le même changement d’écran), « galerie » (un `index.html`), « retiree » (page retirée, voir plus bas), « nouveau » (écran nouveau, à créer depuis sa page de départ).
- Une ligne de bande ne se réécrit jamais : quand elle ne vaut plus, une ligne ajoutée à la fin de la bande dit ce qui vaut.
- La porte d’un lot refuse tout compte d’un contrôle plus haut qu’avant le lot. Pour le site public, hors des lots et changé par un autre travail, un compte plus haut n’est qu’un avertissement « à relire » : un lot U ne peut pas échouer pour une page qu’il ne touche pas.
- Aucune page n’est dans deux lots. Les changements des décisions du 15/12/2026 (U16, U17) sur une page déjà dans U1 à U22 sont mis dans son entrée de ce lot ; les pages que seules ces décisions touchent vont dans U23 à U31. Une page retirée et ses copies sont dans le même lot.

## Phase A : une seule vérité

Les 17 conflits du registre sont réglés. `controles/conflits.md` dit « Aucun conflit ouvert » et range chacun sous « Réglés par les données fixes » :

- R01 · Représentant légal de Cabinet Exemple : donnees-fixes-des-images.md l. 151.
- R02 · Activités de Montreuil · Croix-de-Chavaux (MTR) : donnees-fixes-des-images.md l. 151.
- R03 · Code MAR porté par deux établissements : donnees-fixes-des-images.md l. 152.
- R04 · Cases cochées de H. Perrin : donnees-fixes-des-images.md l. 151.
- R05 · Cases cochées de T. Girard : donnees-fixes-des-images.md l. 151.
- R06 · Cases cochées de R. Diallo : donnees-fixes-des-images.md l. 151.
- R07 · Cases cochées de L. Robin : donnees-fixes-des-images.md l. 151.
- R08 · Cases cochées de L. Fontaine : donnees-fixes-des-images.md l. 151.
- R09 · Cases cochées de M. Joseph : donnees-fixes-des-images.md l. 151.
- R10 · Cases cochées de Claire D. : donnees-fixes-des-images.md l. 151.
- R11 · Date et montant TTC de ACH-MTR-2027-000091 (conflits C11 et C12 du plan T) : donnees-fixes-des-images.md l. 153.
- R12 · Date de AVF-MTR-2027-000008 (conflit C13 du plan T) : donnees-fixes-des-images.md l. 154.
- R13 · Client de TK-MTR-2027-008124 (conflit C14 du plan T) : donnees-fixes-des-images.md l. 155.
- R14 · Tickets de Vannes du 01/11/2027 et date de FAC-RRN-2027-000124 (ordre des séries) : donnees-fixes-des-images.md l. 167.
- R15 · Avatar du sélecteur de MAISON FERRAND (MF/MA) et de MOBILE EXPRESS (MO/ME) : donnees-fixes-des-images.md l. 156.
- R16 · Documents de 2026 de SAS Mobile Express (Rennes · Rénovation) : donnees-fixes-des-images.md l. 157.
- R17 · Graphie des raisons sociales : donnees-fixes-des-images.md l. 159.

Trois sujets ont demandé plus qu’une ligne :

- **Couleurs des états** (142 erreurs « couleur (mot partagé) » au départ) : `etude-u/etats-et-couleurs.md` donne à chacun des 145 mots d’état ce qu’il veut dire, sa couleur unique, ses parties, et le mot nouveau là où le sens diffère (« À valider » pour une note de frais déposée et pas encore validée ; « Expirée » pour « Échue » dans la partie 25). Le registre et `c-etats.py` lisent ce tableau (QM94 ; données fixes l. 160).
- **Lettres de l’avatar du sélecteur** (conflit C15) : la règle de formation et les lettres de chaque société et établissement d’exemple sont à la l. 156 (QM92), d’après le code de la maquette unique et l’image acceptée 001 (« MT » pour Montreuil).
- **Documents de 2026 de Rennes · Rénovation** (C16, et FAC-RRN-2026-000188) : une retenue de garantie échoit un an après la réception (`hebergement-chantiers-location.md` l. 97). Une facture postérieure à la validation du 08/01/2027 ne peut donc pas avoir sa retenue échue au 03/12/2027. Les quatre chantiers passent en 2027 (l. 157) ; les écrans qui existent pour montrer une retenue échue montrent l’état illustratif du 16/05/2028 (l. 158) (QM93).

## Phase B : contrôles corrigés

Chaque changement est écrit dans le journal de `controles/LISEZMOI.md` (« Étude U »). Aucun ne baisse un compte en affaiblissant un contrôle : chacun corrige une page mal lue, ou donne au contrôle une source au lieu de la majorité.

| N° | Fichier | Changement | Pourquoi |
|---|---|---|---|
| J01 | `registre.py` | Un conflit tranché par une ligne des données fixes l. 151 à 166 se range dans « Réglés par les données fixes », la valeur de la ligne devient celle du registre. | Les 17 conflits de l'étude T sont tranchés par ces lignes. Les pages qui montrent une autre valeur restent comptées : le compte de « documents » passe de 18 à 53. |
| J02 | `registre.py`, `c-documents.py` | Les anciens numéros des chantiers de Rennes (l. 157) sont des « numéros remplacés » ; l'attendu donne le nouveau. | Les devis et factures de 2026 ne pouvaient pas exister avant la validation de la société (règle « aucune opération commerciale réelle avant la validation »). |
| J03 | `registre.py`, `c-identifiants.py` | L'avatar du sélecteur se compare à la règle de la l. 156, non plus à la majorité des pages. Le sélecteur d'un opérateur de l'éditeur est laissé. | La règle remplace le conflit sans source. L'espace de l'éditeur garde les initiales de l'opérateur (même ligne). |
| J04 | `registre.py`, `c-etats.py` | La couleur d'un état se compare au tableau `etude-u/etats-et-couleurs.md` (l. 160), non plus à la majorité de la partie. Genres nouveaux : « mot », « hors tableau ». | Une couleur prise parce qu'elle est la plus fréquente n'a pas de source. Pour le genre « mot », la couleur attendue est celle du mot nouveau dans le tableau (« À valider », orange). |
| J05 | `commun.py`, `c-etats.py` | Les pastilles d'une barre de filtres (« Tous », « Toutes », « Tout ») ne sont pas des états. | Mal lu sur N11.7, N8.7, N7.2 et d'autres : un filtre « En retard » n'est pas l'état d'une ligne. |
| J06 | `c-etats.py` | Une cellule « État » qui est une phrase de sept mots ou plus n'est pas un mot d'état sans pastille. | Mal lu sur N25.4 : « Possible à partir du … » est une phrase, pas un état. |
| J07 | `commun.py`, `c-dates.py` | La valeur d'un champ de saisie n'est pas lue pour « fait passé ». | Mal lu sur N6.8 : « Reçu le 28/02/2028 » est la valeur tapée dans un champ, pas un fait montré. Douteux : voir le plan U. |
| J08 | `registre.py`, `c-dates.py` | Le jour de l'écran vient des données fixes pour les écrans illustratifs (l. 84, l. 158, l. 161 à 163, l. 165). | Ces lignes disent que ces écrans montrent un état d'après le 03/12/2027 ; chaque écran et sa raison sont dans le plan U. |
| J09 | `c-dates.py` | Genre nouveau « jour de référence ». | « Texte à jour au 14/12/2026 » du site public n'est pas le jour des images. |
| J10 | `c-compteurs.py` | Les lignes de solde, de report et de total ne sont pas des lignes de la liste. | Mal lu sur le grand livre : « Solde d'ouverture » et « Totaux de la période » se comptaient comme des écritures. |
| J11 | `docs.py` | Une ligne où une autre référence précède le numéro PILIQI est une ligne liée : ni client ni date lus. | Mal lu sur N7.5 : la ligne du bordereau PABLO-2027-1182 nomme le voyageur, pas le client du ticket. |
| J12 | `c-dossiers.py` | Sur une page de 0655 où paraît Jean P., « paie société » et « DSN » ne s'appliquent pas. | Données fixes l. 83 et l. 141 : dans cet état sans cabinet lié, la paie est faite par un prestataire. Jean P. se cherche dans tout l'écran, en-tête compris : sur N18.1 et N18.2 « expert-comptable », il n'est nommé que dans l'en-tête du compte. |
| J13 | `exceptions.json` | X06. | Données fixes l. 166. |
| J14 | `tout.py`, `commun.py` | Le site public se contrôle à part. | Consigne de l'étude U ; ses erreurs n'entrent dans aucun lot. |
| J15 | `pages.py` | Lecture des deux lignes proposées (P-V2, P-TRF). | Rien ne change tant qu'elles ne sont pas écrites. |
| J16 | `registre.py`, `c-dossiers.py` | Le registre lit les l. 167 et 168 des données fixes. La clé du jour illustratif des trois e-mails EM25.7 devient « EM25.7-email- » ; l'entrée du 22/12/2027 de R17.1-tva-rejetee-apres-l-echeance est retirée. Une erreur d'honoraires ou de paie cite d'abord la ligne de l'étude U qui fixe la valeur. | La clé d'avant, ancrée, ne trouvait pas les pages EM25.7. La l. 162 ne nomme pas R17.1-tva-rejetee-apres-l-echeance : la page relève de la l. 163 (« R17.1-tva- », 31/12/2027). Sans la citation, l'erreur de 0388 citait les l. 120 et 123, qui ne parlent pas de 0388. |
| J17 | `c-personnes.py` | « rôle (dossier) » lit aussi la carte « Votre équipe » ou « Votre équipe au cabinet » d'une page de société. Le compte passe de 4 à 14. | Mal lu : sur F15.7-088, F15.7-090 et leurs pages F17.22 et F21b.2 (0641), la carte donne à Claire D. « Expert-comptable signataire » et à Paul R. « Chef de mission », contre R13.4 et les données fixes l. 66 et l. 139 (Paul R. signataire, Claire D. cheffe de mission). Le contrôle ne lisait que les pages où le numéro du dossier paraît. |
| J18 | `etude-u/etats-et-couleurs.md` (lu par `registre.py`) | « Échue » a un nouveau mot dans la partie 25 : « Expirée ». Les quatre erreurs « couleur » de N25.11, N25.19 et N25.4 deviennent des erreurs « mot » ; le compte reste 337. | Dans la partie 25, « Échue » veut dire « n'est plus valable » (ouverture arrivée à son terme, demande pas prise dans les sept jours), pas « reste à encaisser » comme la retenue de garantie (`tableau-de-bord.md` l. 38). Le critère du tableau veut alors un autre mot (QM94). |
| J19 | `registre.py` | Le registre lit aussi la l. 170 des données fixes (Stripe, décision de l'éditeur du 15/12/2026) : le jour illustratif de N23.10-banque-versement-du-compte-de-la-societe, nouvel écran du plan U, est le 06/12/2027. Aucun compte ne change (la page n'existe pas encore). | Sans cette entrée, le contrôle des dates lirait cet écran au 03/12/2027, alors que la l. 170 le dit au 06/12/2027 : il lirait mal la page une fois dessinée. |
| J20 | `c-etablissements.py`, `tout.py`, `etude-u/verif/porte-lot.py` | Nouveau contrôle « établissements » (15/12/2026, QM100) : il relie chaque établissement nommé avec sa société, et chaque code, à sa société, et voit une page d'une entreprise qui montre les établissements d'une autre. Son compte de départ est écrit dans `resultats/2026-12-14-U0/etablissements.json` (144 erreurs sur 50 pages, toutes dans des lots U : W273 à W277 ; une exception, X07, pour l'établissement d'exemple que crée E8.8) et `site-public/etablissements.json` (0), lancé le 15/12/2026 sur les mêmes pages que U0 (aucune page de la maquette n'a changé depuis ; seul le site public a changé, contrôlé à part). | Des pages de SAS Mobile Express montraient « Lyon LYO » et « Fort-de-France · Centre FDF », établissements de SAS Maison Ferrand, et des pages d'Atelier Morel les établissements de Mobile Express : aucun contrôle ne le voyait (« Ce qu'aucun contrôle ne couvre », « Établissement nommé ailleurs »). |

Contrôles et site public : `dates`, `identifiants`, `documents`, `compteurs`, `calculs`, `ordre` et `etats` contrôlent aussi `EC/site-public/`, à part ; `personnes` et `dossiers` ne s’y appliquent pas (le site public n’a ni en-tête de compte, ni dossier, ni équipe). Le LISEZMOI le dit (« Site public »).

**Les 44 pages « -v2 »** (`candidats_sans_preuve`). La preuve trouvée : le LISEZMOI de `images-module-2b/` présente chaque « -v2 » comme l’écran accepté de `images-module-2/` complété (« Ajout ») ou corrigé (« Correction proposée »), et `ecrans.md` l. 17 dit que tout écran passé à l’éditeur est accepté, sauf ceux qu’il refuse. Ligne proposée (point P-V2), pas encore écrite, que `pages.py` lit déjà : dans `images-module-2b/LISEZMOI.md`, « - Chaque écran « -v2 » de ce dossier remplace l’écran du même nom de `images-module-2/` (`ecrans.md` l. 17 : écrans passés à l’éditeur acceptés, sauf refus). » Tant qu’elle n’est pas écrite, les deux versions restent suivies et le plan corrige les deux. Elle ne s’écrit que si l’éditeur n’a refusé aucun de ces écrans ; sinon, l’écran refusé s’ôte de la ligne.

## Comptes par contrôle

| Contrôle | Avant (commit `0d41c96e`) | Après les phases A et B (U0) | Attendu après les lots U1 à U31 |
|---|---:|---:|---:|
| documents | 18 | 62 | 0 |
| personnes | 5 | 14 | 0 |
| dossiers | 24 | 14 | 0 |
| compteurs | 43 | 38 | 16 |
| calculs | 0 | 0 | 0 |
| ordre | 46 | 42 | 0 |
| etats | 355 | 337 | 0 |
| identifiants | 78 | 318 | 0 |
| dates | 54 | 16 | 0 |
| **en tout** | **623** (+ 17 conflits) | **841** (0 conflit) | **16** (QM96) |

Raisons des écarts entre avant et U0 : `identifiants` 78 → 318, l’avatar se comparant à la règle de la l. 156 et non plus à la majorité (J03) ; `documents` 18 → 62, les conflits réglés par les l. 151 à 168 faisant compter les pages qui montrent une autre valeur, et les anciens numéros de Rennes devenant des « numéros remplacés » (J01, J02) ; `personnes` 5 → 14 (J17) ; `dates` 54 → 16, les écrans illustratifs nommés par les l. 158 et 161 à 165 étant lus à leur jour (J08) et les champs de saisie n’étant plus lus (J07) ; `etats` 355 → 337 (J04 à J06, J18) ; `compteurs` 43 → 38 (J10) ; `dossiers` 24 → 14 (J12, J16) ; `ordre` 46 → 42 (l. 167).

Porte hors lot du 15/12/2026, avec un vrai passage de `controles/tout.py` (`controles/resultats/porte-hors-lot/`) : 0 problème, 0 avertissement, mêmes comptes qu’à U0 (première porte, puis seconde après les l. 171 et 172 et la dernière version de `plan.json`, puis une troisième sur les mêmes résultats après le changement de la porte pour le site public : `etude-u/o-porte-hors-lot-sp.txt`). Site public, à part : 13 erreurs à U0 et à la première porte, toutes « jour de référence » ; 1 à la seconde (SP1), l’autre travail ayant corrigé le pied commun (`etude-u/site-public-erreurs.md`).

## Par point

- **U01 · Lettres de l’avatar du sélecteur** (296 pages ; W01, W02, W03, W04, W05, W06, W07, W12, W13, W14, W15, W16, W17, W19, W20) : Le même sélecteur s’écrit « MF » ou « MA » (Maison Ferrand), « ME » ou « MO » (Mobile Express), « AM » (Atelier Morel), « VH », « LL », « LP »… → les deux premières lettres de la raison sociale sans sa forme, ou du code de l’établissement. Règle : donnees-fixes-des-images.md l. 156 (QM92).
- **U02 · Couleur des pastilles d’état** (190 pages ; W09, W11, W18, W24, W25, W27, W28, W31, W32, W33, W34, W35, W36, W37, W38, W39, W40, W41, W42, W43, W44, W47, W52, W53, W55, W57, W59, W60, W61, W62, W63, W64) : Un même mot en plusieurs couleurs (« En retard » orange ou rouge, « Ouvert » vert ou bleu…) → la couleur du tableau des états. Règle : ecrans.md l. 65 ; `etude-u/etats-et-couleurs.md` ; donnees-fixes-des-images.md l. 160 (QM94).
- **U03 · Mots d’état écrits sans pastille** (104 pages ; W48, W49, W51, W65, W66, W67, W68, W69, W70, W71, W72, W73, W74, W75, W76, W77, W78, W79, W80, W81, W82, W83, W84, W85, W86, W87, W92, W93, W94, W95, W96) : Une colonne « État » ou « Statut » écrit le mot sans pastille → le même mot dans sa pastille, de la couleur du tableau. Règle : ecrans.md l. 65 (QM94).
- **U04 · Mot nouveau là où le sens diffère** (11 pages ; W58, W97, W98, W99) : Note de frais « Déposée » pas encore validée → « À valider » (orange) ; « Échue » de la partie 25 → « Expirée » (neutre). Règle : ecrans.md l. 65 ; donnees-fixes-des-images.md l. 160 (QM94).
- **U05 · SIRET, SIREN et n° de TVA du registre** (34 pages ; W26, W100, W102, W103, W105) : SIRET de Montreuil, SIREN de Cabinet Exemple et de SAS Atelier Morel, n° de TVA de Cabinet Exemple autres que ceux du registre (`m01.js`, `numeros-fictifs.json`) → ceux du registre.
- **U06 · SIREN fictifs, graphies et écriture du sélecteur** (7 pages ; W54, W91, W106, W107) : SIREN de Garage Lemoine et d’Atelier du Port réels possibles → SIREN fictifs à clé juste (donnees-fixes-des-images.md l. 167 ; catalogue.md l. 20 ; demonstration.md l. 33 et l. 35) ; « SIREN 009900119 » → « SIREN 009 900 119 » ; « Fort-de-France Martinique » → « Fort-de-France · Martinique ».
- **U07 · Chantiers de Rennes en 2027** (18 pages ; W29, W30, W108, W109, W110, W111, W112, W113, W114, W115, W116, W117, W118, W119, W120, W121, W122, W123, W124, W125, W126, W127, W128, W129, W130, W131) : Devis, factures, réceptions et retenues de 2026, retenues « Échue » au 03/12/2027 → numéros et dates de 2027, retenues « Pas encore due » ; écrans d’une retenue échue au 16/05/2028. Règle : donnees-fixes-des-images.md l. 157 et l. 158 (QM93) ; inscription-et-verification.md l. 48 ; hebergement-chantiers-location.md l. 97 et l. 98 ; tableau-de-bord.md l. 39.
- **U08 · Documents : numéros, dates, montants et clients** (12 pages ; W10, W101, W132, W133, W134, W135) : Tickets de Vannes du 01/11/2027, export à Sunrise Trading Ltd, FAC-RRN-2027-000124, FAC-MTR-2027-000391, avoir AVF-MTR-2027-000008 sur la fiche d’un produit qu’il ne touche pas → valeurs des l. 124, 154 et 167 ; documents-de-vente.md l. 27 ; territoires-et-ventes-hors-de-france.md l. 85.
- **U09 · Faits datés après le jour des images** (15 pages ; W136, W137, W138, W139, W140, W141, W142, W143, W144) : DSN « Déposée le 10/12/2027 », dividende payé le 15/12/2027, e-mails du 05/12 ou du 11/12/2027, jour sans caisse du 05/12/2027 → dates du 03/12/2027 ou d’avant (l. 163 à 165). Les écrans qui existent pour montrer un état plus tardif sont nommés par les l. 158 et 161 à 163, chacun avec sa raison, et se lisent à leur jour (J08).
- **U10 · Compteurs des listes** (20 pages ; W145, W146, W147, W148, W151, W152, W154, W155, W156, W158, W160, W162, W164, W168) : Un compteur ou un onglet qui ne compte pas les lignes de sa liste → le nombre des lignes, recompté par script sur la page corrigée. Règle : ecrans.md l. 65 ; pour une page à part de la maquette unique, QM95 a. Les 16 compteurs des caisses vont à QM96.
- **U11 · Ordre des listes** (11 pages ; W153, W157, W159, W161, W163, W165, W166, W169) : Journaux d’audit dont les lignes ajoutées ne suivent pas l’ordre des dates annoncé ; liste des paiements de F23.1 → lignes remises dans l’ordre annoncé (QM95 a pour les pages à part).
- **U12 · Rôles des personnes** (9 pages ; W56, W170, W173) : Dossier 0641 : Claire D. « signataire », Paul R. « chef de mission » → Paul R. signataire, Claire D. cheffe de mission (l. 66 et l. 139 ; R13.4) ; Claire D. « Expert-comptable associée » dans l’en-tête → « Propriétaire du cabinet » (`m01.js` l. 143 ; l. 47).
- **U13 · Paie et honoraires des dossiers** (13 pages ; W171, W172, W174, W175, W176, W177) : Paie de 0641 et 0655 dite « confiée à un prestataire » → tenue par le cabinet (l. 81, 137, 139), avec Sarah V. dans l’équipe ; honoraires du dossier 0388 → 220,00 € HT par mois (l. 168, QM98).
- **U14 · Transferts entre établissements retirés** (26 pages ; W45, W46, W178, W179, W180, W181, W182, W183, W184, W185) : PILIQI ne fait aucun transfert de marchandises entre établissements (achats-et-stock.md l. 119, Q19.2 bis ; societe-et-etablissements.md l. 96) : 5 pages retirées, le choix « Transfert » ôté des filtres et des listes « Nature », la ligne TRF-MTR-2027-0001 ôtée, une ligne de bande sur 8 pages.
- **U15 · Points laissés par le plan T** (18 pages ; W50, W186, W187, W188, W189, W190) : Voir « Restes du plan T » plus bas.
- **U16 · API, jetons et webhooks retirés** (336 pages ; W08, W21, W22, W23, W149, W150, W192, W193, W194, W195, W196, W197, W198, W199, W200, W201, W202, W203, W204, W205) : L’éditeur ne retient pas l’API publique ni ses webhooks (api-et-webhooks.md l. 21 ; outillage.md l. 30 ; nouveau-piliqi.md l. 40) : 81 pages retirées ; l’entrée « API et webhooks » ôtée du menu de 178 pages ; « Récupérée par API » → « Reçue par la plateforme agréée » (facture-electronique.md l. 39 ; l. 169) ; jetons et webhooks ôtés du téléchargement des données d’un compte (connexion-et-securite.md l. 62) ; une ligne de bande sur 65 pages ; galeries mises à jour. Les connecteurs vers d’autres outils (boutique, outil d’automatisation, logiciel comptable : QL12) et la lecture automatique des pièces (QL14), refusés le même jour (outillage.md l. 30 ; nouveau-piliqi.md l. 40), ne paraissent sur aucun écran : la recherche par script ne trouve que « connecteur de charge » et « Réparation d’un connecteur », deux réparations de téléphone. L’agrégateur bancaire (« Partage du compte bancaire (DSP2) » de F9.4, banque « synchronisée chaque jour » de pages « Banque » du cabinet) est un autre service de outillage.md l. 28, que la décision du 15/12/2026 ne refuse pas : il reste simulé dans la maquette (integrations-et-paiement-en-ligne.md l. 59) et ne change pas.
- **U17 · Paiement en ligne avec Stripe** (150 pages ; W88, W89, W90, W104, W167, W191, W206, W207, W208, W209, W210, W211, W212, W213, W214, W215, W216, W217, W218, W219, W220, W221, W222, W223, W224, W225, W226, W227, W228, W229, W230, W231, W232, W233, W234, W235, W236, W237, W238, W239, W240, W241, W242, W243, W244, W245, W246, W247, W248, W249, W250, W251, W252, W253, W254, W255, W256, W257, W258, W259, W260, W261, W262, W263, W264, W265, W266, W267, W268, W269, W270, W271, W272, W273, W274, W275, W276, W277) : Le prestataire fictif devient Stripe, avatar « ST », page checkout.stripe.com ; la page de Stripe ne propose que la carte bancaire, Apple Pay et Google Pay compris (QP2) ; le compte Stripe de la société s’ajoute à « Intégrations » (QP1), avec six écrans nouveaux ; une ligne de bande sur 70 pages. Règle : integrations-et-paiement-en-ligne.md l. 17 à l. 22 et l. 73 ; outillage.md l. 30 ; donnees-fixes-des-images.md l. 170 (QM99).

## Restes du plan T : issue de chacun

| Reste (`etude-t/restes-apres-t.md`, douteux de `etude-t/plan.md`) | Issue |
|---|---|
| QM88 : contenu du Z du 02/12, listes des clôtures, fiche de l’exercice et fin anticipée de N6.5, e-reporting, avoirs aux professionnels dans les Z | question QM96 (plan à part) ; données fixes l. 171 |
| QM91 : six charges de novembre et lignes des grands livres | question QM96 (plan à part) ; données fixes l. 171 |
| T5 : total du jour de F23.1-cloture-du-jour-paiement-en-ligne (paiement en ligne de 177,06 €) | question QM96 ; données fixes l. 171 |
| T5 : bouton « Aucun FEC remis à ce jour… » avec icône et lien (N13.4, F17.12) | changement W186 |
| T2 : F15.7-088 et ses copies (0641) sans Sarah V., paie « confiée à un prestataire » | changements W171, W172 |
| T2 : « Fiscal 36 » de E3.13 et F3.15 non recompté ; hauteurs à 390 px | douteux (aucune balise ne marque les lignes fiscales) ; hauteurs : réglage du dessin, conforme |
| T3 : N18.1 (Jean P.) « la paie se fait dans le logiciel du cabinet » | changement W189 (QM85 a) |
| T3 : contraste de la pastille « Rétracté » sur E7.1 (4,41 sous 4,5) | douteux (CSS, aucun contrôle) |
| T3 : bandes de V21 et V22 qui citent `consignes-dessin-s.md` | changements W187, W190 ; et W188 pour V26 |
| T4 : V47 cite caisse-et-clotures.md l. 65 | changement W50 (l. 59 et l. 67) |
| T4 : F6.16, F6.9, E6.7 : grands totaux sans avoir, contenu avec avoir | question QM96 |
| Douteux T : DSN de Montreuil « Déposée le 10/12/2027 » (R18.2) | changement W137 (l. 163) |
| Douteux T : N18.5-expert-comptable-dsn-notee « Déposée le 13/12/2027 » | conforme : exception X02 (donnees-fixes-des-images.md l. 86) |
| Douteux T : date du bordereau PABLO-2027-1182 | question QM97 (l. 168 ; rien ne change) |
| Douteux T : série TK-PAR-2027 | douteux (non revu) |
| Douteux T : TK-NTE-2027-008041 | douteux (date non montrée) |
| Douteux T : montant de AV-MTR-2027-000037 | question QM96 ; données fixes l. 171 |
| Douteux T : bloc « 00029 Place de la Croix-de-Chavaux » des factures reçues (24 pages) | douteux ; QM89 a (la mention est celle du fournisseur) |
| Douteux T : montants des cotisations | douteux (non comparés aux taux de la loi) |
| Douteux T : bande de la page à part de E5.13 (« Créée par le livre de police ») | douteux (non changé) |
| Douteux T : « Clôtures 54 » de E8.9 (Vannes, Lorient, Lyon · Presqu’île) | question QM96 ; données fixes l. 171 |

## Décisions de l’éditeur du 15/12/2026

### Pages retirées (transferts et API)

Une page qui n’existait que pour un transfert entre établissements ou pour l’API se dit « page retirée ». Elle ne se supprime pas : elle reste dans son dossier, ne se suit plus et ne se code pas. Le lot qui la retire écrit, dans le LISEZMOI de son dossier (dans `images-module-1d/`, le `LISEZMOI-ECH-<lot>.md` du lot), la ligne ci-dessous ; `controles/pages.py` lit toute ligne qui commence par « - Pages retirées » et écarte chaque page nommée entre accents graves. La copie d’une page retirée se nomme dans le LISEZMOI de son propre dossier. 86 pages retirées en tout.

- Lot U21, `images-module-19/LISEZMOI.md` :

  ```
  - Pages retirées (achats-et-stock.md l. 119, Q19.2 bis) : `N19.4-transfert-sortie.html`, `N19.9-entree-transfert-produit-inconnu.html`, `N19.9-entree-transfert-territoire-non-coche.html`, `N19.9-entree-transfert-validee.html`, `N19.9-entree-transfert.html` : PILIQI ne fait aucun transfert de marchandises entre établissements ; ces pages restent dans le dossier, ne se suivent plus et ne se codent pas.
  ```

- Lot U23, `images-module-22/LISEZMOI.md` :

  ```
  - Pages retirées (api-et-webhooks.md l. 21 ; outillage.md l. 30) : `E22.1-075-tableau-de-bord-menu-api-et-webhooks.html`, `E22.2-menu-d-un-etablissement-api-et-webhooks.html`, `E22.6-102-journal-d-audit-jetons-et-api.html`, `E22.8-101-comptes-retirer-un-compte-jetons.html`, `E22.8-101-comptes-suspendre-un-compte-jetons.html`, `E22.9-075-tableau-de-bord-a-faire-jeton-et-webhook.html` : l’éditeur ne retient pas l’API publique ni ses webhooks (décision du 15/12/2026) ; ces pages restent dans le dossier, ne se suivent plus et ne se codent pas.
  ```

- Lot U24, `images-module-1d/LISEZMOI-ECH-U24.md` :

  ```
  - Pages retirées (api-et-webhooks.md l. 21 ; outillage.md l. 30) : `images-module-22-E22.1-075-tableau-de-bord-menu-api-et-webhooks.html`, `images-module-22-E22.2-menu-d-un-etablissement-api-et-webhooks.html` : l’éditeur ne retient pas l’API publique ni ses webhooks (décision du 15/12/2026) ; ces pages restent dans le dossier, ne se suivent plus et ne se codent pas.
  ```

- Lot U25, `images-module-1d/LISEZMOI-ECH-U25.md` :

  ```
  - Pages retirées (api-et-webhooks.md l. 21 ; outillage.md l. 30) : `images-module-22-E22.6-102-journal-d-audit-jetons-et-api.html`, `images-module-22-E22.8-101-comptes-retirer-un-compte-jetons.html`, `images-module-22-E22.8-101-comptes-suspendre-un-compte-jetons.html`, `images-module-22-E22.9-075-tableau-de-bord-a-faire-jeton-et-webhook.html`, `images-module-22-N22.1-api-et-webhooks-compte-sans-acces.html`, `images-module-22-N22.1-api-et-webhooks-vue-de-l-administrateur.html` : l’éditeur ne retient pas l’API publique ni ses webhooks (décision du 15/12/2026) ; ces pages restent dans le dossier, ne se suivent plus et ne se codent pas.
  ```

- Lot U25, `images-module-22/LISEZMOI.md` :

  ```
  - Pages retirées (api-et-webhooks.md l. 21 ; outillage.md l. 30) : `E22.3-profil-aucun-jeton.html`, `E22.3-profil-vos-jetons-de-l-api.html`, `E22.4-profil-deconnecter-tous-revoquer-les-jetons.html`, `E22.5-profil-telecharger-mes-donnees-jetons.html`, `E22.7-E9.6-factures-d-achat-saisie-par-l-api.html`, `E22.7-fiche-d-une-facture-d-achat-saisie-par-l-api.html`, `EM22.1-email-jeton-qui-expire-14-jours.html`, `EM22.1-email-jeton-qui-expire-3-jours.html`, `EM22.2-email-webhook-desactive.html`, `EM22.3-email-alerte-un-jeton-a-ete-cree.html`, `EM22.4-email-jeton-revoque.html`, `N22.1-api-et-webhooks-aucun-jeton.html`, `N22.1-api-et-webhooks-compte-sans-acces.html`, `N22.1-api-et-webhooks-conditions.html`, `N22.1-api-et-webhooks-jetons.html`, `N22.1-api-et-webhooks-poste-reconnu.html`, `N22.1-api-et-webhooks-societe-suspendue.html`, `N22.1-api-et-webhooks-vue-de-l-administrateur.html`, `N22.1-api-et-webhooks-webhooks.html`, `N22.10-console-creer-un-client.html`, `N22.10-console-limite-atteinte.html` : l’éditeur ne retient pas l’API publique ni ses webhooks (décision du 15/12/2026) ; ces pages restent dans le dossier, ne se suivent plus et ne se codent pas.
  ```

- Lot U25, `images-module-1c/LISEZMOI.md` :

  ```
  - Pages retirées (api-et-webhooks.md l. 21 ; outillage.md l. 30) : `images-module-22-N22.1-api-et-webhooks-compte-sans-acces.html`, `images-module-22-N22.1-api-et-webhooks-vue-de-l-administrateur.html` : l’éditeur ne retient pas l’API publique ni ses webhooks (décision du 15/12/2026) ; ces pages restent dans le dossier, ne se suivent plus et ne se codent pas.
  ```

- Lot U26, `images-module-22/LISEZMOI.md` :

  ```
  - Pages retirées (api-et-webhooks.md l. 21 ; outillage.md l. 30) : `N22.10-console-lister-les-factures.html`, `N22.10-console-paiement-en-especes-refuse.html`, `N22.10-console-simuler-un-webhook.html`, `N22.2-api-et-webhooks-etablissement-aucun-jeton.html`, `N22.2-api-et-webhooks-etablissement-jetons.html`, `N22.2-api-et-webhooks-etablissement-responsable.html`, `N22.2-api-et-webhooks-etablissement-webhooks.html`, `N22.3-creer-un-jeton-administrateur-365-jours.html`, `N22.3-creer-un-jeton-aucune-case.html`, `N22.3-creer-un-jeton-cases-grisees.html`, `N22.3-creer-un-jeton-premier-jeton.html`, `N22.3-creer-un-jeton-proprietaire-sans-vente.html`, `N22.3-creer-un-jeton-refus-du-nom.html`, `N22.4-jeton-perdu.html`, `N22.4-votre-jeton-fermer-sans-copier.html`, `N22.4-votre-jeton.html`, `N22.5-fiche-d-un-jeton-actif.html`, `N22.5-fiche-d-un-jeton-expire.html`, `N22.5-fiche-d-un-jeton-pres-d-expirer.html`, `N22.5-fiche-d-un-jeton-revoque.html`, `N22.5-fiche-d-un-jeton-societe-suspendue.html`, `N22.5-jeton-introuvable.html`, `N22.6-revoquer-tous-les-jetons-rempli.html`, `N22.6-revoquer-tous-les-jetons.html`, `N22.6-revoquer-un-jeton.html`, `N22.7-adresse-avec-identifiant.html`, `N22.7-adresse-reseau-interne.html`, `N22.7-adresse-sans-https.html`, `N22.7-ajouter-une-adresse.html`, `N22.7-changer-le-secret.html`, `N22.7-le-secret-de-l-adresse.html`, `N22.7-nouveau-secret.html`, `N22.7-secret-non-copie.html` : l’éditeur ne retient pas l’API publique ni ses webhooks (décision du 15/12/2026) ; ces pages restent dans le dossier, ne se suivent plus et ne se codent pas.
  ```

- Lot U26, `images-module-1d/LISEZMOI-ECH-U26.md` :

  ```
  - Pages retirées (api-et-webhooks.md l. 21 ; outillage.md l. 30) : `images-module-22-N22.3-creer-un-jeton-administrateur-365-jours.html` : l’éditeur ne retient pas l’API publique ni ses webhooks (décision du 15/12/2026) ; ces pages restent dans le dossier, ne se suivent plus et ne se codent pas.
  ```

- Lot U26, `images-module-1c/LISEZMOI.md` :

  ```
  - Pages retirées (api-et-webhooks.md l. 21 ; outillage.md l. 30) : `images-module-22-N22.3-creer-un-jeton-administrateur-365-jours.html` : l’éditeur ne retient pas l’API publique ni ses webhooks (décision du 15/12/2026) ; ces pages restent dans le dossier, ne se suivent plus et ne se codent pas.
  ```

- Lot U27, `images-module-22/LISEZMOI.md` :

  ```
  - Pages retirées (api-et-webhooks.md l. 21 ; outillage.md l. 30) : `N22.8-fiche-d-une-adresse-active.html`, `N22.8-fiche-d-une-adresse-desactivee-410.html`, `N22.8-fiche-d-une-adresse-desactivee.html`, `N22.8-fiche-d-une-adresse-en-echec.html`, `N22.9-documentation-de-l-api-v1-erreurs-et-webhooks.html`, `N22.9-documentation-de-l-api-v1.html`, `R22.1-menu-du-cabinet-api-et-webhooks.html`, `R22.1-page-api-et-webhooks-du-cabinet.html` : l’éditeur ne retient pas l’API publique ni ses webhooks (décision du 15/12/2026) ; ces pages restent dans le dossier, ne se suivent plus et ne se codent pas.
  ```

- Lot U27, `images-module-1d/LISEZMOI-ECH-U27.md` :

  ```
  - Pages retirées (api-et-webhooks.md l. 21 ; outillage.md l. 30) : `images-module-22-R22.1-menu-du-cabinet-api-et-webhooks.html` : l’éditeur ne retient pas l’API publique ni ses webhooks (décision du 15/12/2026) ; ces pages restent dans le dossier, ne se suivent plus et ne se codent pas.
  ```

### Stripe : pages à corriger

QP1 à QP3 sont tranchées dans les règles (commit `7fa07931`) : un compte Stripe pour la société, branché une fois par le propriétaire dans « Intégrations », sauf un autre compte pour un établissement (QP1, integrations-et-paiement-en-ligne.md l. 19) ; carte seule, Apple Pay et Google Pay compris (QP2, l. 18) ; paiement Stripe dans la Complète seule (QP3, abonnements.md l. 35). Aucune page de la maquette hors du site public ne nomme une formule de l’abonnement (aucun « Complète », cherché par script) : QP3 ne change aucun écran. Qui se sert du compte de la société est la question QM99 (l. 170).

150 pages portent un changement U17. Le « texte avant » de chacun est dans le catalogue (W88 à W90, W104, W167, W191, W206 à W277) et dans `plan.json`. Pages, par lot :

- U9 (6) : `images-module-24/N24.1-abonnement-resiliee.html`, `images-module-24/N24.1-abonnement-suspendue-par-l-editeur.html`, `images-module-24/N24.1-abonnement-suspendue-pour-impaye.html`, `images-module-24/N24.5-reactiver-fenetre.html`, `images-module-24/N24.5-reactiver-refus-societe-effacee.html`, `images-module-24/N24.5-reactiver-refus-societe-revoquee.html`
- U14 (6) : `images-module-24/N24.1-abonnement-en-retard.html`, `images-module-24/N24.3-regler-maintenant-choix.html`, `images-module-24/N24.3-regler-maintenant-rien-a-payer.html`, `images-module-24/N24.3-regler-maintenant-virement.html`, `images-module-24/N24.6-avoir-de-piliqi.html`, `images-module-24/N24.6-facture-de-piliqi-deux-territoires.html`
- U17 (6) : `images-module-1d/images-module-23-E23.10-menu-societe-integrations.html`, `images-module-1d/images-module-23-E23.9-a-faire-societe.html`, `images-module-24/N24.8-changement-de-prix.html`, `images-module-24/N24.8-prelevement-rejete.html`, `images-module-24/N24.8-sans-moyen.html`, `images-module-24/N24.8-suspension-annoncee.html`
- U18 (2) : `images-module-1d/images-module-23-E23.2-modele-envoi-payer-en-ligne.html`, `images-module-1d/images-module-23-E23.2-modele-relance-payer-en-ligne.html`
- U20 (8) : `images-module-25/EM25.9-email-l-etablissement-est-suspendu.html`, `images-module-1d/images-module-23-E23.11-journal-d-audit-paiement-en-ligne.html`, `images-module-23/F23.1-paiements-liste-filtre-paiement-en-ligne.html`, `images-module-1d/images-module-24-E24.11-journal-d-audit-abonnement.html`, `images-module-1d/images-module-25-E25.1-journal-d-audit-actes-de-l-editeur.html`, `images-module-1d/images-module-25-E25.1-journal-d-audit-intervention-de-l-editeur.html`, `images-module-25/F25.7-journal-d-audit-filtre-origine-l-editeur.html`, `images-module-1d/images-module-26-E26.6-journal-d-audit-heure-repetee.html`
- U22 (1) : `images-module-23/F23.1-cloture-du-jour-paiement-en-ligne.html`
- U27 (23) : `images-module-1d/images-module-23-E23.1-fiche-facture-lien-devis-signe-hors-etablissement.html`, `images-module-1d/images-module-23-E23.6-menu-etablissement-paiement-en-ligne.html`, `images-module-23/N23.3-page-publique-sept-jours.html`, `images-module-23/N23.5-integrations-administrateur.html`, `images-module-1c/images-module-23-N23.5-integrations-administrateur.html`, `images-module-23/N23.5-integrations-proprietaire.html`, `images-module-24/N24.1-abonnement-actif.html`, `images-module-24/N24.1-abonnement-carte-expire.html`, `images-module-24/N24.1-abonnement-mandat-revoque.html`, `images-module-24/N24.1-abonnement-paiement-echoue.html`, `images-module-24/N24.1-abonnement-poste-reconnu.html`, `images-module-24/N24.1-abonnement-prix-annonce.html`, `images-module-24/N24.1-abonnement-resiliation-a-venir.html`, `images-module-24/N24.1-abonnement-suspension-annoncee.html`, `images-module-24/N24.1-abonnement-vue-de-l-administrateur.html`, `images-module-1d/images-module-24-N24.1-abonnement-vue-de-l-administrateur.html`, `images-module-1c/images-module-24-N24.1-abonnement-vue-de-l-administrateur.html`, `images-module-24/N24.3-fenetre-carte.html`, `images-module-24/N24.3-fenetre-code-incorrect.html`, `images-module-24/N24.3-fenetre-prelevement-sepa.html`, `images-module-24/N24.4-resilier-date-future.html`, `images-module-24/N24.4-resilier-fenetre.html`, `images-module-24/N24.4-resilier-refus-code.html`
- U28 (13) : `images-module-24/N24.4-resilier-refus-nom.html`, `images-module-24/N24.4-resilier-refus-poste-reconnu.html`, `images-module-23/index.html`, `images-module-1d/images-module-23-E23.1-fiche-facture-contestation.html`, `images-module-1d/images-module-23-E23.1-fiche-facture-fenetre-lien-cree.html`, `images-module-1d/images-module-23-E23.1-fiche-facture-fenetre-nouveau-lien.html`, `images-module-1d/images-module-23-E23.1-fiche-facture-paiement-en-attente.html`, `images-module-1d/images-module-23-E23.1-fiche-facture-paiement-en-ligne-recu.html`, `images-module-1d/images-module-23-E23.1-fiche-facture-remboursement-a-noter.html`, `images-module-1d/images-module-23-E23.1-lien-de-paiement-refus-compte-non-branche.html`, `images-module-1d/images-module-23-E23.1-lien-de-paiement-refus-devis.html`, `images-module-1d/images-module-23-E23.1-lien-de-paiement-refus-rien-a-payer.html`, `images-module-1d/images-module-23-E23.3-facture-envoyer-par-e-mail-lien.html`
- U29 (34) : `images-module-1d/images-module-23-E23.3-facture-relancer-lien.html`, `images-module-1d/images-module-23-E23.7-affecter-versement-du-prestataire-attente.html`, `images-module-1d/images-module-23-E23.7-affecter-versement-du-prestataire-charge.html`, `images-module-1d/images-module-23-E23.7-affecter-versement-du-prestataire-choix.html`, `images-module-1d/images-module-23-E23.7-banque-versements-du-prestataire.html`, `images-module-1d/images-module-23-E23.8-rembourser-paiement-en-ligne.html`, `images-module-1d/images-module-23-E23.8-rembourser-prerempli-depuis-la-facture.html`, `images-module-1d/images-module-23-E23.9-a-faire-etablissement-proprietaire.html`, `images-module-1d/images-module-23-E23.9-a-faire-etablissement-responsable.html`, `images-module-23/EM23.1-email-paiement-en-ligne-conteste.html`, `images-module-23/EM23.2-email-compte-a-reconnecter.html`, `images-module-23/EM23.3-email-alerte-de-securite-branche.html`, `images-module-23/EM23.3-email-alerte-de-securite-coupe.html`, `images-module-23/N23.1-compte-a-reconnecter.html`, `images-module-1d/images-module-23-N23.1-compte-a-reconnecter.html`, `images-module-23/N23.1-compte-branche.html`, `images-module-1d/images-module-23-N23.1-compte-branche.html`, `images-module-23/N23.1-compte-coupe-d-office.html`, `images-module-1d/images-module-23-N23.1-compte-coupe-d-office.html`, `images-module-23/N23.1-compte-coupe.html`, `images-module-1d/images-module-23-N23.1-compte-coupe.html`, `images-module-23/N23.1-compte-en-attente-de-verification.html`, `images-module-1d/images-module-23-N23.1-compte-en-attente-de-verification.html`, `images-module-23/N23.1-compte-en-erreur.html`, `images-module-1d/images-module-23-N23.1-compte-en-erreur.html`, `images-module-23/N23.1-compte-non-branche.html`, `images-module-1d/images-module-23-N23.1-compte-non-branche.html`, `images-module-23/N23.1-compte-poste-reconnu.html`, `images-module-1d/images-module-23-N23.1-compte-poste-reconnu.html`, `images-module-23/N23.1-compte-societe-suspendue.html`, `images-module-1d/images-module-23-N23.1-compte-societe-suspendue.html`, `images-module-23/N23.1-compte-vue-du-responsable.html`, `images-module-23/N23.1-versements.html`, `images-module-1d/images-module-23-N23.1-versements.html`
- U30 (30) : `images-module-23/N23.2-notifications-vide.html`, `images-module-1d/images-module-23-N23.2-notifications-vide.html`, `images-module-23/N23.2-notifications.html`, `images-module-1d/images-module-23-N23.2-notifications.html`, `images-module-23/N23.3-page-du-prestataire.html`, `images-module-23/N23.3-page-publique-a-payer.html`, `images-module-23/N23.3-page-publique-en-attente.html`, `images-module-23/N23.3-page-publique-expiree.html`, `images-module-23/N23.3-page-publique-indisponible.html`, `images-module-23/N23.3-page-publique-introuvable.html`, `images-module-23/N23.3-page-publique-payee.html`, `images-module-23/N23.3-page-publique-reglee-autrement.html`, `images-module-23/N23.4-retour-en-attente.html`, `images-module-23/N23.4-retour-refuse.html`, `images-module-23/N23.4-retour-reussi.html`, `images-module-23/N23.6-fenetre-brancher-le-compte.html`, `images-module-1d/images-module-23-N23.6-fenetre-brancher-le-compte.html`, `images-module-23/N23.6-fenetre-brancher-titulaire-refuse.html`, `images-module-1d/images-module-23-N23.6-fenetre-brancher-titulaire-refuse.html`, `images-module-23/N23.6-fenetre-changer-le-secret.html`, `images-module-1d/images-module-23-N23.6-fenetre-changer-le-secret.html`, `images-module-23/N23.6-fenetre-couper-le-compte.html`, `images-module-1d/images-module-23-N23.6-fenetre-couper-le-compte.html`, `images-module-23/N23.6-fenetre-double-authentification.html`, `images-module-1d/images-module-23-N23.6-fenetre-double-authentification.html`, `images-module-23/N23.7-page-introuvable.html`, `images-module-1d/images-module-23-N23.7-page-introuvable.html`, `images-module-23/N23.7-page-non-ouverte-a-votre-compte.html`, `images-module-1d/images-module-23-N23.7-page-non-ouverte-a-votre-compte.html`, `images-module-23/R23.1-ventes-et-achats-clotures-paiement-en-ligne.html`
- U31 (15) : `images-module-23/R23.1-ventes-et-achats-encaissements-paiement-en-ligne.html`, `images-module-23/R23.2-banque-versement-du-prestataire-a-affecter.html`, `images-module-23/R23.2-banque-versement-du-prestataire-affecte.html`, `images-module-26b/F14.11a-R23.2-banque-versement-du-prestataire-affecte.html`, `images-module-1d/images-module-24-E24.6-a-faire-changement-de-prix.html`, `images-module-1d/images-module-24-E24.6-a-faire-moyen-de-paiement.html`, `images-module-1d/images-module-24-E24.6-a-faire-retard-et-suspension.html`, `images-module-1d/images-module-24-E24.6-a-faire-vue-de-l-administrateur.html`, `images-module-1c/images-module-24-E24.6-a-faire-vue-de-l-administrateur.html`, `images-module-1d/images-module-25-E25.2-societe-mise-en-demeure.html`, `images-module-1d/images-module-25-E25.2-societe-suspension-levee.html`, `images-module-1d/images-module-25-E25.7-etablissement-bandeau-suspendu.html`, `images-module-1d/images-module-25-E25.8-a-faire-actes-de-l-editeur-administrateur.html`, `images-module-1c/images-module-25-E25.8-a-faire-actes-de-l-editeur-administrateur.html`, `images-module-1d/images-module-25-E25.8-a-faire-actes-de-l-editeur-proprietaire.html`

### Stripe : écrans nouveaux

| Écran nouveau | Lot | Page de départ | Ce qui se montre | Changements depuis la page de départ |
|---|---|---|---|---|
| `images-module-23/N23.8-compte-de-la-societe-non-branche.html` | U30 | `images-module-23/N23.1-compte-non-branche.html` | page « Compte Stripe de la société » de l’espace de la société, ouverte depuis « Intégrations », vue par S. Haddad, propriétaire ; état d’avant le 22/11/2027, jour où le compte de la société se branche (données fixes l. 170) | W248, W249, W239, W240, W241, W242, W243, W250, W251 |
| `images-module-23/N23.8-fenetre-brancher-le-compte-de-la-societe.html` | U30 | `images-module-23/N23.6-fenetre-brancher-le-compte.html` | fenêtre « Brancher le compte de la société », ouverte sur N23.8-compte-de-la-societe-non-branche par S. Haddad, propriétaire | W252, W253, W254, W255, W256, W257 |
| `images-module-23/N23.8-compte-de-la-societe-branche.html` | U30 | `images-module-23/N23.1-compte-branche.html` | page « Compte Stripe de la société » de l’espace de la société, branché, vue par S. Haddad, propriétaire | W237, W238, W239, W240, W241, W242, W243, W244, W220, W245, W246, W247 |
| `images-module-23/N23.8-fenetre-couper-le-compte-de-la-societe.html` | U30 | `images-module-23/N23.6-fenetre-couper-le-compte.html` | fenêtre « Couper le compte de la société », ouverte sur N23.8-compte-de-la-societe-branche par S. Haddad, propriétaire | W258, W259, W260, W261 |
| `images-module-23/N23.9-paiement-en-ligne-compte-de-la-societe.html` | U30 | `images-module-23/N23.1-compte-branche.html` | page « Paiement en ligne » de Paris 11e · Oberkampf, qui se sert du compte Stripe de la société, vue par S. Haddad, propriétaire ; aucun texte ne dit que le compte sert à d’autres établissements (l. 21) | W262, W263, W264, W265, W240, W241, W266, W221, W267, W244, W220, W245, W268, W269 |
| `images-module-23/N23.10-banque-versement-du-compte-de-la-societe.html` | U29 | `images-module-23/E23.7-banque-versements-du-prestataire.html` | « Banque » de la société, vue par S. Haddad, propriétaire, le 06/12/2027 (état illustratif, données fixes l. 170) : un versement du compte de la société avec ses paiements établissement par établissement ; le reste de l’écran garde les chiffres du 03/12/2027 (E23.7) | W225, W226, W227, W215, W228, W229, W230 |

Une porte vérifie qu’un écran nouveau existe, que sa page de départ n’a pas changé, que sa bande commence par « Nouvel écran » et qu’aucune erreur ne reste sur lui.

### Règles partagées

`paiements-et-avoirs.md`, `cabinets.md` et `societe-et-etablissements.md` ont chacun une suite (`demandes-repetees.md`, `cabinet-hors-des-etablissements.md`, `activites-et-limites.md`). De ces trois fichiers, `plan.json`, `questions.txt` et les l. 151 à 172 des données fixes ne citent que `societe-et-etablissements.md` l. 96, qui ne change pas (cherché par script). Des lignes des données fixes d’avant la l. 151 citent les anciens numéros ; elles ne se réécrivent pas. La l. 172 dit où ils sont maintenant (chaque ligne retrouvée mot pour mot dans le nouveau fichier) :

| Ligne des données fixes | Renvoi d’avant | Renvoi d’aujourd’hui |
|---|---|---|
| l. 33 | societe-et-etablissements.md l. 111 et l. 119 | activites-et-limites.md l. 21 et l. 29 |
| l. 47 | cabinets.md l. 53 | cabinets.md l. 25 |
| l. 83 et l. 85 | cabinets.md l. 68 | cabinets.md l. 40 |
| l. 86 | cabinets.md l. 111 et l. 118 | cabinets.md l. 83 et l. 90 |
| l. 114 | cabinets.md l. 48 | cabinets.md l. 20 |
| l. 128 | paiements-et-avoirs.md l. 26 | paiements-et-avoirs.md l. 26 (inchangé) |

## Lots

| Lot | Pages | Façons | Points |
|---|---:|---|---|
| U1 | 35 | part 27, copie 8 | U01 U02 |
| U2 | 35 | part 33, copie 1, claude 1 | U01 U02 |
| U3 | 35 | claude 35 | U01 |
| U4 | 35 | claude 35 | U01 |
| U5 | 35 | part 26, claude 9 | U01 U02 U08 |
| U6 | 35 | claude 19, part 14, copie 2 | U01 U02 U16 |
| U7 | 35 | claude 20, part 11, copie 4 | U01 U02 U16 |
| U8 | 35 | part 16, claude 10, copie 9 | U01 U16 |
| U9 | 34 | claude 11, copie 10, part 7, cabinet 6 | U01 U02 U16 U17 |
| U10 | 35 | claude 20, part 9, cabinet 5, copie 1 | U02 U05 U07 U16 |
| U11 | 35 | part 17, claude 13, cabinet 3, copie 2 | U02 U03 U15 |
| U12 | 35 | cabinet 30, part 2, copie 2, claude 1 | U02 U16 |
| U13 | 35 | claude 17, cabinet 7, part 6, copie 5 | U02 U06 U12 U14 |
| U14 | 35 | claude 25, part 9, cabinet 1 | U02 U03 U04 U06 U16 U17 |
| U15 | 35 | claude 18, copie 15, part 2 | U03 |
| U16 | 34 | part 25, claude 7, copie 2 | U03 |
| U17 | 35 | claude 27, part 6, copie 2 | U03 U04 U05 U16 U17 |
| U18 | 35 | claude 24, cabinet 7, part 3, copie 1 | U05 U06 U08 U12 U17 |
| U19 | 35 | claude 23, cabinet 7, part 3, copie 2 | U07 U08 U09 |
| U20 | 35 | part 21, claude 13, cabinet 1 | U09 U10 U11 U12 U13 U16 U17 |
| U21 | 35 | claude 17, part 9, retiree 5, cabinet 3, galerie 1 | U13 U14 U15 |
| U22 | 12 | cabinet 9, claude 2, copie 1 | U15 U17 |
| U23 | 34 | part 11, cabinet 7, copie 7, retiree 6, galerie 3 | U16 |
| U24 | 35 | cabinet 18, part 8, claude 6, retiree 2, copie 1 | U16 |
| U25 | 35 | retiree 29, claude 4, part 1, copie 1 | U16 |
| U26 | 35 | retiree 35 | U16 |
| U27 | 35 | claude 19, retiree 9, copie 5, part 2 | U16 U17 |
| U28 | 35 | claude 15, part 11, copie 6, cabinet 2, galerie 1 | U16 U17 |
| U29 | 35 | claude 15, copie 10, part 9, nouveau 1 | U17 |
| U30 | 35 | claude 20, copie 9, nouveau 5, cabinet 1 | U17 |
| U31 | 15 | part 9, cabinet 3, copie 3 | U17 |

## Lignes ajoutées aux données fixes

Écrites à la fin de `EC/donnees-fixes-des-images.md` ; les lignes 1 à 150 n’ont pas changé (vérifié par script contre `etude-u/donnees-fixes.avant-U.md`). Texte exact :

- l. 151 : Étude U, conflits C01 à C10 du registre : les données fixes complètent `m01.js` (base arrêtée, qui ne change pas) et priment là où il se tait ou en dit moins. Cabinet Exemple a pour présidente Claire D. (l. 114 ; `m01.js` l. 85 a « representant: null ») ; Montreuil · Croix-de-Chavaux a les deux activités « Revente d’articles » et « Objets d’occasion » (l. 13 ; `m01.js` l. 98 n’en dit qu’une) ; H. Perrin, T. Girard, R. Diallo, L. Robin, L. Fontaine, M. Joseph et Claire D. ont, en plus des cases de `m01.js` (l. 124 à 143), celles des l. 41 à 47.
- l. 152 : Étude U, conflit C03 : le code court d’un établissement est unique dans sa société, pas dans tout PILIQI (`societe-et-etablissements.md` l. 95). « MAR » est donc à la fois Marigot · Boutique et location de voitures (SAS Maison Ferrand, `m01.js` l. 103) et Marigot · Rue de la République (établissement d’exemple de SAS Mobile Express, l. 27). Un numéro FAC-MAR-… ou DEV-MAR-… se lit avec la société de la page : ceux de Les Cayes Marine SARL (l. 133) sont de Mobile Express ; une page qui montre les deux Marigot les nomme chacun avec sa société.
- l. 153 : Étude U, conflits C11 et C12 : ACH-MTR-2027-000091 est la facture d’achat validée de Shenzhen Accessoires Ltd (n° d’origine SZ-271105), importation en USD, du 05/11/2027, 2 087,32 € TTC (E5.4). Le brouillon de SCI Oberkampf (n° d’origine F24282, 276,91 €, du 29/11/2027, « Saisie par l’API », E22.7-E9.6) n’a pas de numéro : une facture d’achat prend son numéro à sa validation (`achats-et-stock.md` l. 108).
- l. 154 : Étude U, conflit C13 : AVF-MTR-2027-000008 est l’avoir de Distrimobile France sur ACH-MTR-2027-000086 (Coque silicone iPhone 15, retour du 24/10/2027), émis le 26/10/2027, 10,34 € TTC (E5.7, N5.7). Il ne touche pas la Carte microSD 128 Go : sur la fiche de ce produit (F5.9), le mouvement du 26/11/2027 est le ticket TK-MTR-2027-008098, −1.
- l. 155 : Étude U, conflit C14 : TK-MTR-2027-008124 (218,90 €, du 29/11/2027) est au nom de « Client comptoir » (N7.6). Sur N7.5-preuves-et-visas-a-suivre, la ligne du bordereau PABLO-2027-1182 nomme dans sa colonne « Client » le voyageur du bordereau, « Voyageur hors de l’Union » ; ce bordereau reprend TK-MTR-2027-008124 et TK-MTR-2027-008139 sans en changer le client.
- l. 156 : Lettres de l’avatar du sélecteur (QM92, décision de Claude, option recommandée ; étude U, conflit C15) : elles suivent le code de la maquette unique (`maquette/demo/app-m1.js` l. 1121 et `app-cabr.js` l. 163 : deux premières lettres du nom, en capitales ; `app-etab.js` l. 276 : deux premières lettres du code ; image acceptée `maquette-et-cahier/modeles/ecrans/etablissement/001-tableau-de-bord-etablissement-mtr.webp` : « MT » pour Montreuil · Croix-de-Chavaux). Dans l’espace d’une société ou d’un cabinet : les deux premières lettres de la raison sociale, sans sa forme (SAS, SARL, EI) : ATELIER COLIN, ATELIER LEMOINE, ATELIER MOREL et ATELIER REY « AT », BRASSERIE DU QUAI « BR », Cabinet Exemple « CA », DOMAINE DES CÈDRES « DO », FERME DU VAL « FE », GARAGE LAMBERT « GA », HOTEL DES TILLEULS « HO », LEBRUN MOBILE « LE », LIBRAIRIE VASSEUR « LI », MAISON FERRAND « MA », MOBILE EXPRESS « MO », TROC MULTIMÉDIA « TR ». Dans le panneau d’un établissement : les deux premières lettres de son code : Ajaccio · Cours Napoléon « AJ », Cabinet Exemple · Lyon 2e « CA », Cayenne · Centre « CA », Fort-de-France · Martinique « FD », Lorient · Location « LO », Lyon 3e · Guillotière « LY », Lyon · Les Halles « LY », Lyon · Presqu’île « LY », Marigot (l’un ou l’autre) « MA », Montreuil · Croix-de-Chavaux « MT », Nantes · Commerce « NC », Nantes · Talensac « NT », Paris 11e · Oberkampf « PA », Rennes · Rénovation « RR », Saint-Denis · Centre « SD », Vannes · Hôtel du Golfe « VG », Vincennes · Château « VI ». L’espace de l’éditeur garde les initiales de l’opérateur (« OA », « OB »).
- l. 157 : Chantiers de Rennes · Rénovation (QM93, décision de Claude, option recommandée ; étude U, conflit C16) : SAS Mobile Express est validée le 08/01/2027 (l. 111) et ses premières ventes sont du 20/03/2027 (l. 112) ; aucun devis de Rennes n’est d’avant le 08/01/2027, aucune facture ni aucune réception d’avant le 20/03/2027. Un chantier réunit un devis accepté dans PILIQI (`hebergement-chantiers-location.md` l. 65) et sa retenue échoit un an après la réception (l. 97 du même fichier) : aucune retenue de Rennes n’est échue au 03/12/2027. Les quatre chantiers de 2026 de la l. 126 deviennent de 2027 ; cette ligne remplace, pour eux, les numéros et les dates de la l. 126 (montants inchangés) : M. Kerven, DEV-RRN-2027-000050, accepté le 22/03/2027, ouvert le 29/03/2027, réception le 26/04/2027, retenue 750,00 €, échéance le 26/04/2028 ; Mme Dubreuil, DEV-RRN-2027-000051, accepté le 24/03/2027, ouvert le 05/04/2027, réception le 30/04/2027, facture FAC-RRN-2027-000041, retenue 480,00 €, échéance le 30/04/2028, opposition notée avant l’échéance ; SARL Bati Ouest, DEV-RRN-2027-000053, accepté le 25/03/2027, ouvert le 12/04/2027, réception le 05/05/2027, facture FAC-RRN-2027-000047, retenue 700,00 € consignée auprès de l’Étude notariale Prigent, échéance le 05/05/2028 ; M. et Mme Guéguen, DEV-RRN-2027-000054, accepté le 29/03/2027, ouvert le 19/04/2027, réception le 12/05/2027, facture FAC-RRN-2027-000044 émise le 03/05/2027 à 14:05, échéance de paiement le 02/06/2027, payée par virement le 20/05/2027 (VIR 20270520-045, REC-RRN-00051), retenue 1 240,00 €, échéance le 12/05/2028. L’attestation de l’ouverture de ces quatre chantiers est DEC-2027-48120 (du 01/01/2027 au 31/12/2027). Au 03/12/2027, ces retenues sont « Pas encore due » (celle de Mme Dubreuil « Opposition ») et aucun de ces chantiers n’est « Soldé ».
- l. 158 : Retenues échues de Rennes · Rénovation (QM93, décision de Claude, option recommandée) : une retenue de Rennes ne peut échoir avant le 26/04/2028 (ligne précédente). Les écrans qui existent pour montrer une retenue échue, encaissée ou à encaisser montrent l’état illustratif du mardi 16/05/2028 : N8.4-chantier-retenue-echue, N8.4-chantier-solde (retenue de M. Kerven encaissée le 27/04/2028), N8.4-chantier-noter-une-opposition-apres-l-echeance, N8.6-retenues-a-encaisser, N8.6-retenues-a-encaisser-lecture-seule, N8.6-retenues-a-encaisser-echues, N8.6-encaisser-la-retenue, N8.6-encaisser-la-retenue-consignataire et E8.4-fiche-facture-retenue-echue. Ce jour-là, les retenues de M. Kerven, de Mme Dubreuil, de SARL Bati Ouest et de M. et Mme Guéguen sont échues ; celle de SCI Les Mouettes (échéance le 20/05/2028) ne l’est pas encore. Toute autre image de Rennes est du 03/12/2027 (ligne précédente).
- l. 159 : Étude U, conflit C17 : les écrans écrivent le nom affiché des données fixes (SARL Hôtel des Tilleuls, SARL Troc Multimédia, L. Marchand, boulangère) ; la graphie du répertoire de `m01.js` (HOTEL DES TILLEULS, TROC MULTIMEDIA, L. MARCHAND, BOULANGERE) ne paraît que là où le répertoire est montré (inscription, vérification de la société) et dans le sélecteur, en capitales.
- l. 160 : États et couleurs (QM94, décision de Claude, option recommandée) : chaque mot d’état a une seule couleur dans tout PILIQI, celle du tableau `etude-u/etats-et-couleurs.md` de l’étude U (`ecrans.md` l. 64) ; une note de frais déposée et pas encore validée est « À valider » (orange), « Déposée » restant le mot d’un dépôt fait auprès de l’administration ou de la plateforme (vert). Les pastilles d’une barre de filtres (« Tous », « Toutes », puis les états à filtrer) ne sont pas des états.
- l. 161 : Exercice 2027 déposé (étude U) : la liasse, la déclaration 2035 et les comptes de l’exercice 2027 ne se déposent qu’en 2028. Les écrans qui existent pour montrer ces dépôts montrent l’état illustratif du jour de leur dernier fait : N17.10-impots-et-taxes-depot-note (liasse déposée le 12/05/2028), images-module-17-E17.1-declarations-liasse-deposee-et-comptes-au-greffe (comptes déposés au greffe le 20/07/2028), N17.3-remettre-au-client (attestation signée le 04/05/2028), R17.3-declaration-2035-deposee-et-notee (2035 déposée le 29/04/2028) ; toute autre date de ces écrans garde son sens.
- l. 162 : États illustratifs d’après le 03/12/2027 (étude U) : EM24.5-email-mise-en-demeure-resolution (e-mail du 15/02/2028, trois mois après la suspension pour impayé du 14/11/2027 de N24.1) ; V3-verification-valide, VS1-verification-administrateur-valide, VS3-verification-propriete-transmise et E24.1-verification-validee-abonnement-* de SAS Brasserie du Quai, validée le 06/12/2027 à la remise de son courrier : V2-verification-attente et VS1-verification-administrateur-attente la montrent au 03/12/2027, courrier envoyé, pas encore remis (comme sa transmission du 09/12/2027 de la l. 84) ; les trois e-mails EM25.7 (accès du propriétaire rendu, propriété changée, adresse de connexion à confirmer, du 10/12/2027), qui suivent l’opposition de sept jours ouverte jusqu’au 09/12/2027 à 14 h (`connexion-et-securite.md` l. 39, `administration-de-l-editeur.md` l. 48) ; EM25.9-email-la-suspension-est-levee (15/12/2027), qui suit la suspension par l’éditeur en cours au 03/12/2027 (E24.2, N25.4) ; N21.2-noter-une-demande-reception-le-31-janvier-2028 (demande reçue le 31/01/2028, échéance le 29/02/2028), qui existe pour montrer l’exemple de l’année bissextile de `donnees-personnelles.md` l. 21.
- l. 163 : Déclarations de novembre 2027 (étude U) : au 03/12/2027, la CA3 de novembre de SAS Atelier Morel (dossier 0427) est « À préparer », échéance le 21/12 (maquette unique, `modeles/ecrans/societe/098-sas-atelier-morel.webp`), et les DSN de novembre des dossiers 0427, 0641, 0655 et 0702 sont préparées, pas déposées (même image pour 0427 ; l. 137, 138, 140 et 141 pour les autres : « À déposer avant le 15/12 »). Les écrans qui existent pour montrer une étape d’après de ces déclarations montrent l’état illustratif du jour de leur dernier fait : les R17.1-tva-* (dossier-non-lie, noter-le-depot, rejetee, rejetee-apres-l-echeance, remplace-un-depot, teletransmise), les E17.1-declarations-* et leurs copies F18.14-E17.1-* (depot-qui-remplace-et-rectificative, en-attente-de-votre-accord, rejetee-par-la-dgfip, teletransmise-par-le-partenaire, autres-echeances), R18.2-paie-et-dsn-dsn-deposee, R18.2-paie-et-dsn-dsn-rejetee et images-module-18-E18.1-paie-dsn-deposee-et-historique. Un écran qui existe pour autre chose et cite la DSN de novembre la montre au 03/12/2027 : « À déposer avant le 15/12 » (N21.11-pieces-d-un-salarie-*, R21.2-222-paie-et-dsn-pieces-d-un-salarie*, R18.2-paie-et-dsn-etablissements-employeurs, R18.2-paie-et-dsn-proprietaire-sans-role).
- l. 164 : Dividende de SARL Troc Multimédia (étude U) : la distribution du 03/12/2027 à J. Masson (10 000,00 €) est payée le 03/12/2027 et sa déclaration 2777 déposée le 03/12/2027 (N18.3-cabinet-noter-le-paiement-et-la-2777, N18.3-societe-noter-le-paiement-et-la-2777, N18.6-expert-comptable-distribution-et-2777).
- l. 165 : Autres dates de l’étude U : sur E6.6-releves-aucune-caisse, le jour sans caisse est le dimanche 28/11/2027 (son ticket Z de la l. 112 est à zéro) ; EM24.7-email-societe-de-nouveau-active : paiement reçu le 03/12/2027 ; EM25.6 : procédure arrêtée par une opposition le 03/12/2027, e-mail du même jour ; EM25.9-email-votre-societe-est-suspendue-par-l-editeur : société suspendue par l’éditeur le 03/12/2027, comme N25.10 (« suspendue par l’éditeur depuis le 03/12/2027 »), e-mail du même jour ; EM25.9-email-l-etablissement-est-suspendu : établissement suspendu par l’éditeur le 03/12/2027, e-mail du même jour.
- l. 166 : Dossier 0427 sans chef de mission (étude U) : R17.1-tva-sans-chef-de-mission montre l’onglet « TVA » du dossier 0427 dans un état illustratif sans chef de mission, pour le cas où le signataire valide et envoie la CA3 (`declaration-de-tva.md` l. 37) ; sa pile d’avatars y est « CD IB SV ML ». L’équipe réelle de 0427 garde Paul R., chef de mission (maquette unique, `modeles/ecrans/societe/098-sas-atelier-morel.webp`).
- l. 167 : Étude U, numéros et dates sans source (décision de Claude, option recommandée) : les six tickets de Vannes · Hôtel du Golfe du 01/11/2027 de E8.11-telecharger-hebergement sont TK-VGO-2027-004736 à TK-VGO-2027-004741, la série suivant l’ordre des dates (TK-VGO-2027-004698 du 25/10/2027, TK-VGO-2027-005120 du 26/11/2027, TK-VGO-2027-005198 du 30/11/2027 ; `documents-de-vente.md` l. 27) ; FAC-RRN-2027-000124, SCI Les Lilas, 4 560,00 €, est du 14/09/2027, avant FAC-RRN-2027-000131 du 15/09/2027 (M. et Mme Le Bihan) ; la facture d’export à Sunrise Trading Ltd de N7.4 (preuves à fournir, noter une preuve, prouvée) est FAC-MTR-2027-000399 du 30/11/2027 à 10:40, et celle de N7.4-preuves-export-en-retard est FAC-MTR-2027-000262 du 06/07/2027 à 10:40 (l. 124 ; FAC-MTR-2027-000385 est d’Opérateur Mobile Exemple) ; Garage Lemoine (R13.3) a le SIREN 005 273 412 et Atelier du Port (R24.1) le SIREN 004 021 192, fictifs, à clé juste, écrits ici une fois (`demonstration.md` l. 33 à 35).
- l. 168 : Étude U, dossier 0388 et bordereau de détaxe (QM97 et QM98, décision de Claude, option recommandée) : les honoraires 2027 du dossier 0388 (Dr A. K.) sont ceux de sa lettre signée hors de PILIQI le 14/03/2027 (R17.4) : 220,00 € HT par mois, forfait annuel de 2 640,00 € HT, pour la tenue des recettes et dépenses (BNC), la déclaration 2035 et ses annexes et l’aide à la déclaration de revenus, sans paie (dossier sans salarié) ; R16.1-synthese-client-non-lie et sa copie montrent ce même forfait. Le bordereau PABLO-2027-1182 réunit TK-MTR-2027-008124 du 29/11/2027 et TK-MTR-2027-008139 du 30/11/2027 ; la colonne « Date » de N7.5 montre le jour du premier achat, le 29/11/2027, et rien ne change dans la maquette ; le lot qui codera la détaxe vérifiera au BOFiP la date d’un bordereau qui réunit les achats de deux jours.
- l. 169 : API retirée (étude U, point U16 ; `api-et-webhooks.md` l. 21 et `outillage.md` l. 30, décision de l’éditeur du 15/12/2026) : aucune image ne montre plus l’API publique, ses jetons ni ses webhooks, et les pages qui n’existaient que pour eux sont retirées (ligne « Pages retirées » d’un LISEZMOI de leur dossier). Ce qui vaut à la place : FAC-MTR-2027-000412 (l. 124) est émise à l’écran le 03/12/2027 à 09:07, et non par l’API ; FAC-MTR-2027-000409 reste une facture du 02/12/2027 au plus tard, sans le paiement refusé par l’API le 03/12/2027 à 08:12 que dit la l. 124 ; ACH-MTR-2027-000087 a pour source « Reçue par la plateforme agréée », comme sur F22.1-E9.6-factures-d-achat-recue-par-la-plateforme-agreee, et non « Récupérée par API » ; le brouillon de SCI Oberkampf (l. 153) est une saisie manuelle, sans « Saisie par l’API ».
- l. 170 : Paiement en ligne avec Stripe (étude U, point U17 ; QP1 à QP3, décisions de Claude, options recommandées, et QM99 ; `integrations-et-paiement-en-ligne.md` l. 17 à l. 22 et l. 72 ; `abonnements.md` l. 34) : le prestataire des images est Stripe, sous ce nom, avec l’avatar « ST » ; sa page est à l’adresse checkout.stripe.com et ne propose que la carte bancaire, Apple Pay et Google Pay compris. Le compte Stripe de SAS Mobile Express (acct_…4K9D, titulaire SAS Mobile Express · SIREN 005 569 900) est branché par S. Haddad le 22/11/2027 à 10:05, dans « Intégrations » de l’espace de la société ; sa dernière notification est du 02/12/2027 à 16:41 ; Paris 11e · Oberkampf, Rennes · Rénovation et les autres établissements d’exemple de la société s’en servent. Montreuil · Croix-de-Chavaux (acct_…7Q2F, branché le 15/11/2027), Mobile Express · Vincennes et Mobile Express · Lyon ont chacun leur propre compte Stripe au nom de la société : leurs lignes de N23.5 et leurs écrans N23.1 et N23.2 restent ceux d’un compte propre. Au 03/12/2027, aucun paiement n’est encore fait sur le compte de la société. N23.8-compte-de-la-societe-non-branche montre l’état d’avant le 22/11/2027. N23.10-banque-versement-du-compte-de-la-societe montre le 06/12/2027 : VERS-4K9D-1206 porte trois paiements du 04/12/2027, 1 518,40 € (Paris 11e · Oberkampf, 2 paiements, 318,40 € ; Rennes · Rénovation, 1 paiement, 1 200,00 €), 23,53 € de frais et 1 494,87 € versés ; le reste de cet écran garde les chiffres du 03/12/2027 (E23.7).
- l. 171 : Caisses et listes qui montrent un extrait (étude U, QM96, décision de Claude, option recommandée) : ce que les l. 149 et l. 150 renvoient au plan U n’est pas fait par le plan U, qui ne fixe aucun chiffre nouveau de caisse. Un plan à part, après le plan U et avant tout autre lot des caisses de SAS Mobile Express, le fixe par script depuis le 20/03/2027, avec une ligne de ces données fixes : les six charges de novembre 2027 qui manquent à la liste et les lignes des grands livres (l. 149) ; le contenu du Z du 02/12/2027 de Montreuil · Croix-de-Chavaux, les listes des clôtures (pieds, « Total TTC », « Clôtures automatiques »), la fiche de l’exercice et la fin anticipée de N6.5, l’e-reporting et les avoirs aux professionnels dans les Z, AV-MTR-2027-000037 compris (l. 131 et l. 150) ; le total du jour de F23.1-cloture-du-jour-paiement-en-ligne, avec son paiement en ligne de 177,06 € ; « Clôtures 54 » et « Clôtures automatiques 11 » des pages E8.9 ; les seize listes de caisse plus courtes que leur compteur (E6.2, F6.12, E6.6, F6.8, F6.14, N6.10, E8.9-releves-location et les pages à part de E6.8). Jusque-là, ces chiffres et ces listes restent ceux que les pages montrent.
- l. 172 : Règles partagées le 15/12/2026 (étude U) : `cabinets.md`, `societe-et-etablissements.md` et `paiements-et-avoirs.md` ont chacun une suite dans un autre fichier (`cabinet-hors-des-etablissements.md`, `activites-et-limites.md`, `demandes-repetees.md`). Les renvois des lignes d’avant se lisent ainsi : `cabinets.md` l. 48 (l. 114), l. 53 (l. 47), l. 68 (l. 83 et l. 85), l. 111 et l. 118 (l. 86) sont `cabinets.md` l. 20, l. 25, l. 40, l. 83 et l. 90 ; `societe-et-etablissements.md` l. 111 et l. 119 (l. 33) sont `activites-et-limites.md` l. 21 et l. 29 ; `paiements-et-avoirs.md` l. 26 (l. 128) et `societe-et-etablissements.md` l. 95 et l. 96 ne changent pas.
- l. 173 : Numéros de ligne des règles (15/12/2026) : après l’écriture des l. 151 à 172, des lignes ont été ajoutées aux règles, sans en réécrire aucune (commits `7ce99960` et `72d0745e`) ; dans les l. 151 à 172, `abonnements.md` l. 34 se lit l. 35, `ecrans.md` l. 64 se lit l. 65 et `integrations-et-paiement-en-ligne.md` l. 72 se lit l. 73 ; les autres numéros cités ne changent pas. Le plan U et ses lots citent les nouveaux numéros.
- l. 174 : Établissements des pages de l’abonnement et du paiement en ligne de SAS Mobile Express (QM100, décision de Claude, option recommandée ; étude U, « Douteux ») : « Lyon · Les Halles » (LYO) et « Fort-de-France · Martinique » (FDF) sont des établissements de SAS Maison Ferrand (`m01.js` l. 101 et 102) ; aucune page de SAS Mobile Express ne montre « Mobile Express · Lyon » (LYO) ni « Fort-de-France · Centre » (FDF), même sans le nom de la société (« Territoire corrigé Fort-de-France · Centre », « L’établissement Fort-de-France · Centre est suspendu »). Sur les pages de l’abonnement de SAS Mobile Express, de ses e-mails, de son journal d’audit et de l’espace de l’éditeur, l’établissement d’outre-mer est « Saint-Denis · Centre » (SDE, La Réunion, TVA 8,5 %, l. 26) ; l’établissement fermé le 30/11/2027 est « Créteil · Soleil » (CRS, Métropole, « Revente d’articles »), établissement d’exemple de SAS Mobile Express montré seulement sur les pages de l’abonnement, de ses e-mails, de l’espace de l’éditeur et du paiement en ligne. Dans la l. 170 et sur N23.5, « Mobile Express · Lyon » se lit « Créteil · Soleil » : son propre compte Stripe au nom de la société est « Coupé d’office » depuis sa fermeture. Une page de l’abonnement d’une autre société ne montre que les établissements de cette société. Ces pages se corrigent dans leurs lots U (plan U, W273 à W277) ; les pages de l’abonnement de SAS Atelier Morel ne montrent que son établissement, « Atelier Morel · Grands Champs » (ATM, `m01.js` l. 93) ; le contrôle « établissements » (`controles/c-etablissements.py`) relie chaque établissement nommé et chaque code à sa société.

## Questions à l’éditeur

Chaque question porte son option a, décision de Claude, que les lots appliquent sans attendre de réponse (le plan suit déjà l’option a). Même texte que `etude-u/questions.txt`.

### QM92 · Lettres de l'avatar du sélecteur

Le sélecteur de l'en-tête montre un avatar de deux lettres. Les pages n'écrivent pas ces lettres de la même façon. Pour SAS Maison Ferrand, 42 pages écrivent « MF » et 21 pages « MA ». Pour SAS Mobile Express, des pages écrivent « MO » et d'autres « ME ». SAS Atelier Morel est « AM » sur 97 pages. Vannes · Hôtel du Golfe, Lorient · Location et Lyon · Presqu'île ont aussi des lettres qui varient. Le contrôle `identifiants` compte 276 erreurs « sélecteur avatar ».

Le code de la maquette unique prend les deux premières lettres du nom, en capitales (`maquette/demo/app-m1.js` l. 1121, `app-cabr.js` l. 163), et pour un établissement les deux premières lettres de son code (`app-etab.js` l. 276). L'image acceptée `modeles/ecrans/etablissement/001-tableau-de-bord-etablissement-mtr.webp` montre « MT » pour Montreuil · Croix-de-Chavaux (code MTR). Aucune ligne de `.claude/rules/` ne fixe ces lettres. Le code suit les images (nouveau-piliqi.md l. 35).

- **a (décision de Claude, option recommandée)** : les lettres suivent le code de la maquette unique. Société ou cabinet : les deux premières lettres de la raison sociale, sans sa forme (SAS, SARL, EI). Établissement : les deux premières lettres de son code. L'espace de l'éditeur garde les initiales de l'opérateur. La liste complète est à la ligne 156 des données fixes (donnees-fixes-des-images.md l. 156). 296 pages changent (point U01 du plan U).
- **b** : pour une société ou un cabinet, les initiales des deux premiers mots du nom, sans sa forme (« AM » pour Atelier Morel, « MF » pour Maison Ferrand, « ME » pour Mobile Express, « BQ » pour Brasserie du Quai) ; pour un établissement, les deux premières lettres de son code, comme a. Moins de pages changent, mais le code de la maquette unique (`app-m1.js` l. 1121, `app-cabr.js` l. 163) ne suit plus les images et change lui aussi. Avec a, les quatre sociétés Atelier Colin, Atelier Lemoine, Atelier Morel et Atelier Rey ont toutes « AT » ; avec b, chacune a ses propres lettres.

### QM93 · Chantiers de Rennes · Rénovation d'avant la société

SAS Mobile Express est créée le 06/01/2027 et validée le 08/01/2027 (donnees-fixes-des-images.md l. 111 ; `m01.js` l. 70). Ses premières ventes sont du 20/03/2027 (l. 112). Aucune opération commerciale réelle ne se fait avant la validation de la société (inscription-et-verification.md l. 48).

Pourtant, les pages des chantiers de Rennes · Rénovation (N8.3, N8.4, N8.6, E8.4, E8.10 et leurs pages à part) montrent quatre devis de 2026 : DEV-RRN-2026-000040 (M. Kerven, accepté le 07/01/2026), 000058 (SARL Bati Ouest, 20/01/2026), 000064 (Mme Dubreuil, 11/02/2026) et 000071 (M. et Mme Guéguen, 02/03/2026) (l. 126). Leurs réceptions sont de 2026, et au 03/12/2027 leurs retenues sont « Échue », l'une est « Soldé ». Un chantier réunit un devis accepté (hebergement-chantiers-location.md l. 65), et sa retenue échoit un an après la réception (l. 97 du même fichier).

- **a (décision de Claude, option recommandée)** : les quatre chantiers passent en 2027, montants inchangés : DEV-RRN-2027-000050, 000051, 000053 et 000054, acceptés du 22/03 au 29/03/2027, réceptions du 26/04 au 12/05/2027, retenues dues du 26/04 au 12/05/2028 (donnees-fixes-des-images.md l. 157). Au 03/12/2027, aucune retenue de Rennes n'est échue : « Retenues échues 0,00 € » et « Retenues à encaisser 5 140,00 € » (600,00 + 1 240,00 + 1 850,00 + 700,00 + 750,00 ; celle de Mme Dubreuil, sous opposition, n'est plus à encaisser). Les écrans qui existent pour montrer une retenue échue ou encaissée montrent l'état illustratif du mardi 16/05/2028 (l. 158). 18 pages changent (point U07).
- **b** : les quatre chantiers restent de 2026, et SAS Mobile Express est validée avant le 07/01/2026. Les l. 111 et 112 changent, avec toutes les pages qui datent la validation, l'abonnement, les premières ventes et les numéros des tickets Z de la société.

### QM94 · Une couleur par état

`ecrans.md` l. 65 dit : « chaque état a une couleur et un mot ». Les pages montrent pourtant un même mot en plusieurs couleurs. Par exemple, « Brouillon » est neutre sur 32 pages et orange sur 3. « Caution » est neutre sur 4 pages et bleu sur 3. « Expirée » est rouge sur 5 pages et neutre sur 2. Des états sont aussi écrits sans pastille. Le contrôle `etats` compte 337 erreurs : 180 « couleur », 146 « sans pastille », 11 « mot ».

Deux mots veulent dire autre chose selon la partie. « Déposée » veut dire déposée auprès de l'administration ou de la plateforme (un fait), mais aussi une note de frais déposée par un salarié et pas encore validée (reste à faire). « Échue » veut dire « reste à encaisser » pour une retenue de garantie (tableau-de-bord.md l. 39), mais « n'est plus valable » dans la partie 25 (ouverture de l'éditeur arrivée à son terme, demande d'assistance pas prise dans les sept jours).

- **a (décision de Claude, option recommandée)** : chaque mot a une seule couleur dans tout PILIQI, celle du tableau `etude-u/etats-et-couleurs.md` (145 mots : 48 orange, 36 vert, 23 bleu, 22 neutre, 16 rouge). Familles : vert = fait ; orange = à faire ; rouge = refus, échec, retard ; bleu = en cours, attente d'un tiers ; neutre = brouillon, fini sans suite. Un état s'écrit toujours dans sa pastille. Une note de frais déposée et pas encore validée devient « À valider » (orange). « Échue » devient « Expirée » (neutre) dans la partie 25 (donnees-fixes-des-images.md l. 160). 301 pages changent (points U02, U03 et U04).
- **b** : la couleur d'un mot peut changer selon la partie, quand le sens change ; le tableau donne alors une couleur par mot et par partie. Moins de pages changent, mais un même mot n'a plus une seule couleur, ce que `ecrans.md` l. 65 ne permet pas.

### QM95 · Compteurs et ordre des listes complétées sur les écrans de la maquette unique

Les écrans venus avec la maquette unique ne se touchent pas : ce qu'une règle exige et qui leur manque les complète, à leur aspect, sans jamais en retirer ni en changer une partie, compteurs compris (ecrans.md l. 17, décision de l'éditeur du 13/12/2026). Un tel écran se vérifie par sa page à part (`images-module-1d/`), que le code suit, et la maquette ne doit plus avoir aucune erreur, compteurs et ordre des listes compris (nouveau-piliqi.md l. 35, décision de l'éditeur du 14/12/2026). Un défaut trouvé sur un écran existant se propose avec l'image corrigée dessinée à part ; la correction s'applique sans réponse (nouveau-piliqi.md l. 20).

Sur 20 pages à part, la liste ne tient pas avec son compteur ou avec son ordre. Les deux cas viennent des ajouts des lots d'avant (pages « E… », dont la bande dit « seule la partie encadrée est nouvelle »), pas de l'écran de la maquette unique lui-même :

- un état dessiné en plus garde le compteur de l'écran de base : E5.1-liste-produits-archives (tuile « Archivés ») dit « Affichage de 1 à 10 sur 10 » au-dessus de 2 fiches archivées ;
- des lignes exigées par une règle s'ajoutent sous un compteur resté le même : E5.1-liste-produits, E5.1-liste-produits-sans-valeur et les trois E19.1 (11 lignes sous « 1 à 10 sur 10 »), E5.4 (9 lignes sous « 1 à 5 sur 5 »), E5.7 (3 lignes sous « 1 à 1 sur 1 »), E12.1 (onglet « Tous 6 » pour 7 lignes), E14.5 (8 lignes sous « 1 à 6 sur 6 »), et les journaux d'audit E9.11, E20.12, E23.11, E24.11, E25.1 et E26.6 (de 18 à 51 lignes sous « 1 à 9 sur 9 ») ; dans ces journaux et dans les trois E1.1, les lignes ajoutées ne sont pas à leur place dans l'ordre des dates, du plus récent au plus ancien, que le journal annonce.

- **a (décision de Claude, option recommandée)** : l'écran de la maquette unique ne change pas (son image de `modeles/ecrans/` et sa page d'origine). Sur la page à part, le compteur garde sa place, sa forme et ses mots ; seul son nombre compte les lignes que la liste montre, et les lignes ajoutées prennent leur place dans l'ordre des dates. Le compteur reste le même élément, qui compte ce qu'il a sous lui : ce n'est ni le retirer ni le changer au sens de ecrans.md l. 17. Laisser « 9 » au-dessus de 49 lignes ferait de l'ajout exigé par une règle un défaut de l'écran (nouveau-piliqi.md l. 20 et l. 35). 27 changements sur 20 pages (points U10 et U11).
- **b** : lecture stricte de ecrans.md l. 17 : les nombres des compteurs ne changent pas et les lignes ajoutées restent où elles sont. Les 27 erreurs restent, et les contrôles `compteurs` et `ordre` ne reviennent pas à zéro, contre nouveau-piliqi.md l. 35. Ajouter des fiches jusqu'au nombre du compteur (8 fiches archivées de plus sur E5.1) ne règlerait que le premier cas.

### QM96 · Caisses de SAS Mobile Express : chiffres et listes que le plan U ne fixe pas

Seize pages de caisse de SAS Mobile Express montrent une liste plus courte que son compteur : douze de Montreuil · Croix-de-Chavaux, trois de Vincennes · Château, une de Lorient · Location. Exemples : E6.6-releves-* et N6.10 (Montreuil) et E8.9-releves-location (Lorient) disent « Affichage de 1 à 14 sur 14 » et montrent de 2 à 8 lignes ; E6.6-ma-caisse-especes-a-part, F6.8 et F6.14 (Vincennes) disent « 1 à 7 sur 7 » et montrent 3 ou 4 lignes ; E6.2-factures-* et F6.12 ont l'onglet « Tout 872 » au-dessus de 6 ou 8 lignes ; les pages à part de E6.8 (registre) disent « 1 à 100 sur 100 » et montrent 6 lignes. Le contrôle `compteurs` compte 16 erreurs.

Recompter ces listes demande les chiffres des caisses depuis le 20/03/2027 : tickets, clôtures, relevés, factures. La maquette ne les a pas, et une étude qui ne dessine rien ne les invente pas page par page.

Les options a de QM88 et QM91 (étude T, appliquées) confiaient au plan U d'autres restes du même genre (donnees-fixes-des-images.md l. 149 et l. 150 ; `etude-t/restes-apres-t.md`) :

- les six charges de novembre 2027 qui manquent à la liste des charges, et les lignes des grands livres N11.4 et C11.1 (l. 149) ;
- le contenu du Z du 02/12/2027 de Montreuil : « Avoirs » à 0, mais « Avoirs à 20 % 1 − 199,00 € » dans le contenu, et des lignes qui ne font ni 23 tickets ni 2 657,71 € (F6.16, F6.9 et les pages à part de E6.7) ;
- les listes des clôtures : pieds, « Total TTC 105 993,81 € », « Clôtures automatiques 11 » ;
- la fiche de l'exercice et la fin anticipée de N6.5 ;
- l'e-reporting (« 17 ventes », 1 640,00 €) ;
- les avoirs aux professionnels dans les Z, AV-MTR-2027-000037 compris (l. 131) ;
- le total du jour de F23.1-cloture-du-jour-paiement-en-ligne (2 834,77 €, avec un paiement en ligne de 177,06 €), quand le grand total de la l. 150 n'ajoute que 2 657,71 € pour le Z du 02/12 ;
- « Clôtures 54 » et « Clôtures automatiques 11 » des pages E8.9 (Vannes, Lorient, Lyon · Presqu'île), qu'aucune ligne des données fixes ne date.

- **a (décision de Claude, option recommandée)** : ces restes sortent du plan U, qui les laisse tels quels. Un plan à part, après le plan U et avant tout autre lot des caisses, les fixe par script depuis le 20/03/2027, avec une ligne des données fixes, ajoute les lignes qui manquent et recompte. Pour ces restes, cela remplace ce que les options a de QM88 et QM91 confiaient au plan U ; la l. 171 des données fixes le dit (donnees-fixes-des-images.md l. 171 ; la l. 149 ne se réécrit pas). Jusque-là, les 16 erreurs de compteur restent : `etude-u/plan.json` les range sous QM96, et `etude-u/verif/porte-lot.py` ne les compte pas comme un échec d'un lot. Les contrôles ne seront à zéro qu'après ce plan à part.
- **b** : le plan U fait suivre chaque compteur aux lignes montrées, comme QM95 a (« Affichage de 1 à 5 sur 5 », « Tout 6 »). Il n'y a plus d'erreur de compteur, mais ces écrans comptent alors moins de lignes que leurs totaux (Z, clôtures, nombre de factures) ; les autres restes vont au plan à part, comme a.

### QM97 · Date du bordereau de détaxe PABLO-2027-1182

Sur N7.5-preuves-et-visas-a-suivre, le bordereau PABLO-2027-1182 réunit TK-MTR-2027-008124 du 29/11/2027 et TK-MTR-2027-008139 du 30/11/2027 (QM86, option a ; donnees-fixes-des-images.md l. 146 et l. 155). Sa colonne « Date » dit 29/11/2027 : c'est le jour du premier achat, pas le jour du second. Aucune ligne de `.claude/rules/` ne dit quelle date montrer pour un bordereau qui réunit les achats de deux jours. C'est une question de droit (CGI, art. 262-0 bis ; BOFiP) : Claude ne la tranche pas.

- **a (décision de Claude, option recommandée)** : la colonne « Date » montre le jour du premier achat, le 29/11/2027 ; rien ne change dans la maquette (donnees-fixes-des-images.md l. 168). Le lot qui codera la détaxe cherchera au BOFiP la date d'un bordereau qui réunit les achats de plusieurs jours.
- **b** : la colonne « Date » montre le jour où le bordereau est fait, au plus tôt le 30/11/2027 ; N7.5 et les pages N7.6-detaxe-* qui datent le bordereau changent.

### QM98 · Honoraires du dossier 0388

Le dossier 0388 (Dr A. K., BNC, sans salarié) montre trois honoraires différents. R16.1-synthese-client-non-lie et sa copie F17.20 disent « 180 € HT par mois (forfait annuel de 2 160 €) ». R17.4-mission-signee-hors-de-piliqi dit, dans « Lettre 2027 », « Honoraires 220,00 € HT par mois », mais son bloc « Lettre de mission » dit « 890,00 € HT par mois (comptabilité, paie, juridique) ». Un dossier sans salarié n'a pas de paie. Le contrôle `dossiers` compte 4 erreurs.

- **a (décision de Claude, option recommandée)** : les honoraires 2027 du dossier 0388 sont ceux de sa lettre signée hors de PILIQI le 14/03/2027 : 220,00 € HT par mois, forfait annuel de 2 640,00 € HT, pour la tenue des recettes et dépenses (BNC), la déclaration 2035 et ses annexes et l'aide à la déclaration de revenus, sans paie (donnees-fixes-des-images.md l. 168). R16.1, F17.20 et le bloc « Lettre de mission » de R17.4 changent : 3 pages (point U13).
- **b** : 180,00 € HT par mois (forfait annuel de 2 160,00 € HT), comme R16.1 ; « Lettre 2027 » et le bloc « Lettre de mission » de R17.4 changent.

### QM99 · Quels établissements se servent du compte Stripe de la société

Le compte Stripe de la société se branche une fois, dans « Intégrations » de l'espace de la société. Chaque établissement s'en sert, sauf celui pour lequel le propriétaire branche un autre compte Stripe au nom de la société (integrations-et-paiement-en-ligne.md l. 19 ; QP1, option a). La maquette ne montre que des comptes d'établissement : toutes les pages N23.1 et N23.2 montrent le compte de Montreuil · Croix-de-Chavaux (acct_…7Q2F, branché le 15/11/2027) ; N23.5 montre aussi Mobile Express · Vincennes (« En erreur ») et Mobile Express · Lyon (« Coupé d'office », établissement fermé). La fermeture d'un établissement ne ferme que ses liens, sans couper le compte de la société (l. 20) : un compte « Coupé d'office » ne peut donc être que le compte propre d'un établissement.

- **a (décision de Claude, option recommandée)** : le compte Stripe de la société (acct_…4K9D) est branché par S. Haddad le 22/11/2027 à 10:05 ; Paris 11e · Oberkampf, Rennes · Rénovation et les autres établissements d'exemple s'en servent. Montreuil, Vincennes et Lyon ont chacun leur propre compte : leurs lignes de N23.5 et les pages N23.1 et N23.2 ne changent pas de sens. Six écrans nouveaux montrent le compte de la société (N23.8 à N23.10) (donnees-fixes-des-images.md l. 170 ; point U17).
- **b** : Montreuil se sert du compte de la société, qui est alors acct_…7Q2F, branché le 15/11/2027 ; Vincennes et Lyon gardent leur propre compte. Toutes les pages N23.1 et N23.2 se redessinent pour le compte de la société, et la ligne 170 change.

### QM100 · Quels établissements montrent les pages de l'abonnement et du paiement en ligne de SAS Mobile Express

Les pages de l'abonnement de SAS Mobile Express listent « Mobile Express · Lyon » (LYO, Métropole, fermé le 30/11/2027) et « Mobile Express · Fort-de-France · Centre » (FDF, Martinique, TVA 8,5 %). N23.5 montre aussi « Mobile Express · Lyon » (« Coupé d'office », établissement fermé) ; le journal d'audit de la société montre « Territoire corrigé Fort-de-France · Centre » et un e-mail « L'établissement Fort-de-France · Centre est suspendu ». Or LYO (« Lyon · Les Halles ») et FDF (« Fort-de-France · Martinique ») sont des établissements de SAS Maison Ferrand (m01.js l. 101 et 102). Des pages au nom de SAS Atelier Morel (« Abonnement : résiliée », « suspendue », « Réactiver ») listent aussi des établissements de SAS Mobile Express. Le contrôle de la base ne relie pas encore un code d'établissement à sa société.

- **a (décision de Claude, option recommandée)** : sur les pages de SAS Mobile Express, l'établissement d'outre-mer est « Saint-Denis · Centre » (SDE, La Réunion, TVA 8,5 %, donnees-fixes-des-images.md l. 26) et l'établissement fermé le 30/11/2027 est « Créteil · Soleil » (CRS, Métropole, « Revente d'articles »), nouvel établissement d'exemple de SAS Mobile Express ; sur N23.5, son propre compte Stripe est « Coupé d'office ». Une page de l'abonnement d'une autre société ne montre que ses propres établissements. Les pages d'Atelier Morel ne montrent que « Atelier Morel · Grands Champs » (ATM), 0 jour, totaux 0,00 €. 55 pages changent dans leurs lots U (W273 à W277 ; lots U9, U14, U17, U20, U27, U28 et U31) ; un nouveau contrôle, « établissements », relie chaque établissement nommé et chaque code à sa société (donnees-fixes-des-images.md l. 174).
- **b** : SAS Mobile Express reçoit deux établissements d'exemple de plus, « Lyon » et « Fort-de-France · Centre », avec d'autres codes que LYO et FDF ; les pages gardent leurs noms et changent seulement de code.

## Site public

Les 13 pages de `EC/site-public/` n’entrent dans aucun lot. Leurs 13 erreurs de U0 (toutes « jour de référence » : « Texte à jour au … » au lieu du 03/12/2027) sont listées, page par page, avec leur identifiant et ce qu’il faut corriger, dans `etude-u/site-public-erreurs.md`. L’autre travail du site public a déjà corrigé le pied commun : à la seconde porte, il ne reste que « Texte à jour au 15/12/2026. » du haut de SP1 (DAT-64ed63). Le même fichier dit le point QL9 (SP15 proposé « à jour au 14/12/2026 », contre J09).

## Douteux, non vérifié

- Fait faux connu, qu’aucun contrôle ne voit : « Fort-de-France · Centre » montré comme établissement de SAS Mobile Express sur une quarantaine de pages (N24.x, N25.4, E25.1, F25.7, EM25.9, copie 1c de N24.1). Il n’est ni dans `m01.js` ni aux l. 21 à 29 ; le code FDF est à SAS Maison Ferrand. Aucun contrôle ne le voit.
- N6.8 : « Reçu le 28/02/2028 » est la valeur tapée dans un champ ; le contrôle ne la lit plus (J07). Non changé.
- E8.4 montre DEV-RRN-2027-000058 (M. et Mme Le Bihan, accepté le 12/07/2027, l. 126), autre devis que l’ancien DEV-RRN-2026-000058, devenu DEV-RRN-2027-000053 : un remplacement « à chaque mention » ne doit pas le toucher. Non vérifié ligne par ligne.
- Pages N8 : les dates de Rennes changent « à chaque mention » sur la page ; une même date d’un autre fait sur la même page n’a pas été cherchée ligne par ligne.
- Sens de la tuile « Retenues à encaisser » de N8.3 (5 140,00 € : retenues pas encore dues comprises) ; bouton « Encaisser la retenue » montré avant l’échéance (tableau-de-bord.md l. 39 dit « jamais avant son échéance » pour la carte « À faire »).
- E19.2 : la liste des mouvements commence au don (quantité 33 avant) ; les mouvements plus anciens ne sont pas montrés.
- R16.1 dit « lettre de mission à signer après la liaison » alors que R17.4 montre la lettre de 0388 signée hors de PILIQI le 14/03/2027.
- « Comptable au quotidien » et « Collaboratrice comptable » : deux libellés pour un même rôle ? Non tranché.
- Série TK-PAR-2027, TK-NTE-2027-008041, montants des cotisations, bande de la page à part de E5.13, « Fiscal 36 » de E3.13, contraste de « Rétracté » sur E7.1 : restes du plan T, non revus.
- Bloc « 00029 Place de la Croix-de-Chavaux » des factures reçues (24 pages), sans « 4 » : non changé (QM89 a).
- Règles : les fichiers nommés par la consigne et ceux que touche un point ont été lus ; les autres ne l’ont été qu’en partie.
- Stripe : N23.3-page-du-prestataire dessine la page de paiement de Stripe ; elle doit rester une illustration sobre de la maquette.
- integrations-et-paiement-en-ligne.md l. 25 dit encore que PILIQI reçoit « la famille du moyen (carte, banque, PayPal) », quand QP2 (l. 18) ne garde que la carte. Ligne de règle à mettre à jour par Claude, hors de l’étude.
- N23.4-retour-en-attente est gardé : un paiement par carte peut rester « en attente » tant que Stripe ne l’a pas confirmé (l. 44).
- N23.10 montre un versement du 06/12/2027 (état illustratif, l. 170) ; le reste de l’écran garde les chiffres du 03/12/2027.
- N23.9 : les onglets « Compte Notifications Versements » s’ôtent pour un établissement qui se sert du compte de la société ; ses propres paiements versés se lisent alors à « Banque » de l’espace de la société. À confirmer au dessin.
- QM95 a lit `ecrans.md` l. 17 (compteurs jamais changés) avec `nouveau-piliqi.md` l. 20 et l. 35 (zéro erreur, image corrigée à part) : le nombre change, pas l’élément. Si l’éditeur lit l. 17 au mot près, c’est l’option b.
- Les l. 124 et l. 153 disent encore l’API (000412 émise par l’API, brouillon « Saisi par l’API ») : la l. 169 dit ce qui vaut.
- Un autre travail propose une ligne de données fixes pour l’aide publique (QL9, commit `ad7536a5`, `etudes/logiciels-comparables/regles/donnees-fixes.md`) : « texte à jour au 14/12/2026, comme SP10 ». Le contrôle J09 attend le jour des images (03/12/2027). À trancher avec le site public. Ses lignes ne sont pas numérotées et se mettent après celles du plan U : elles commencent donc à la l. 173.
- La porte hors lot du 15/12/2026 a lu le site public du dossier de travail, que l’autre travail change : ses identifiants d’erreur ont changé avec la date (voir `etude-u/site-public-erreurs.md`).

## Pages par lot

### Lot U1 (35 pages)

| Page | Compte | Façon | Changements | Points |
|---|---|---|---|---|
| `images-module-1d/images-module-2-P1-profil-proprietaire.html` | C. Ferrand · Propriétaire · SAS Maison Ferrand | part | W15 | U01 |
| `images-module-1d/images-module-2-P10-profil-expert-comptable.html` | S. Marchetti · Expert-comptable · SAS Maison Ferrand | part | W15 | U01 |
| `images-module-1c/images-module-2-P10-profil-expert-comptable.html` | S. Marchetti · Expert-comptable · SAS Maison Ferrand | copie | W15 | U01 |
| `images-module-1d/images-module-2-P2-profil-adresse-en-attente.html` | C. Ferrand · Propriétaire · SAS Maison Ferrand | part | W15 | U01 |
| `images-module-1d/images-module-2-P3-profil-adresse-lien-envoye.html` | C. Ferrand · Propriétaire · SAS Maison Ferrand | part | W15 | U01 |
| `images-module-1d/images-module-2-P3-profil-changer-adresse.html` | C. Ferrand · Propriétaire · SAS Maison Ferrand | part | W15 | U01 |
| `images-module-1d/images-module-2-P3-profil-inscription-close.html` | C. Ferrand · Propriétaire · SAS Maison Ferrand | part | W15 | U01 |
| `images-module-1d/images-module-2-P4-profil-mot-de-passe.html` | C. Ferrand · Propriétaire · SAS Maison Ferrand | part | W15 | U01 |
| `images-module-1d/images-module-2-P5-profil-2fa-activer.html` | C. Ferrand · Propriétaire · SAS Maison Ferrand | part | W15 | U01 |
| `images-module-1d/images-module-2-P6-profil-codes-de-secours.html` | C. Ferrand · Propriétaire · SAS Maison Ferrand | part | W15 | U01 |
| `images-module-1d/images-module-2-P7-profil-2fa-en-service.html` | C. Ferrand · Propriétaire · SAS Maison Ferrand | part | W15 | U01 |
| `images-module-1d/images-module-2-P8-profil-2fa-desactiver.html` | C. Ferrand · Propriétaire · SAS Maison Ferrand | part | W15 | U01 |
| `images-module-1d/images-module-2-S1-societe-suspendue.html` | J. Morel · Propriétaire · SAS Atelier Morel | part | W07 | U01 |
| `images-module-1d/images-module-2-S2-societe-resiliee.html` | J. Morel · Propriétaire · SAS Atelier Morel | part | W07 | U01 |
| `images-module-1d/images-module-2-T1-transmission-proposition.html` | L. Fontaine · Administrateur · SAS Mobile Express | part | W16 | U01 |
| `images-module-1c/images-module-2-T1-transmission-proposition.html` | L. Fontaine · Administrateur · SAS Mobile Express | copie | W16 | U01 |
| `images-module-1d/images-module-2-T2-transmission-refus.html` | L. Fontaine · Administrateur · SAS Mobile Express | part | W16 | U01 |
| `images-module-1c/images-module-2-T2-transmission-refus.html` | L. Fontaine · Administrateur · SAS Mobile Express | copie | W16 | U01 |
| `images-module-1d/images-module-2-T3-transmission-acceptee.html` | L. Fontaine · Propriétaire · SAS Mobile Express | part | W16 | U01 |
| `images-module-1d/images-module-2-T5-transmission-adresse-changee.html` | L. Fontaine · Administrateur · SAS Mobile Express | part | W16 | U01 |
| `images-module-1c/images-module-2-T5-transmission-adresse-changee.html` | L. Fontaine · Administrateur · SAS Mobile Express | copie | W16 | U01 |
| `images-module-1d/images-module-2-T5-transmission-adresse-prise.html` | L. Fontaine · Administrateur · SAS Mobile Express | part | W16 | U01 |
| `images-module-1c/images-module-2-T5-transmission-adresse-prise.html` | L. Fontaine · Administrateur · SAS Mobile Express | copie | W16 | U01 |
| `images-module-1d/images-module-2-T5-transmission-mot-de-passe.html` | L. Fontaine · Administrateur · SAS Mobile Express | part | W16 | U01 |
| `images-module-1c/images-module-2-T5-transmission-mot-de-passe.html` | L. Fontaine · Administrateur · SAS Mobile Express | copie | W16 | U01 |
| `images-module-1d/images-module-2-T6-transmission-mot-de-passe-identifiant.html` | L. Fontaine · Administrateur · SAS Mobile Express | part | W16 | U01 |
| `images-module-1c/images-module-2-T6-transmission-mot-de-passe-identifiant.html` | L. Fontaine · Administrateur · SAS Mobile Express | copie | W16 | U01 |
| `images-module-1d/images-module-2-T7-transmission-caisse-ouverte.html` | L. Fontaine · Administrateur · SAS Mobile Express | part | W16 | U01 |
| `images-module-1c/images-module-2-T7-transmission-caisse-ouverte.html` | L. Fontaine · Administrateur · SAS Mobile Express | copie | W16 | U01 |
| `images-module-1d/images-module-2-T8-transmission-proposer-refus.html` | S. Haddad · Propriétaire · SAS Mobile Express | part | W16 | U01 |
| `images-module-1d/images-module-2-T8-transmission-proposer.html` | S. Haddad · Propriétaire · SAS Mobile Express | part | W16 | U01 |
| `images-module-1d/images-module-2-T9-transmission-en-attente.html` | S. Haddad · Propriétaire · SAS Mobile Express | part | W16 | U01 |
| `images-module-1d/images-module-2-V1-premieres-etapes.html` | É. Garnier · Propriétaire · SAS Brasserie du Quai | part | W17, W18 | U01 U02 |
| `images-module-1d/images-module-2-V2-verification-attente.html` | É. Garnier · Propriétaire · SAS Brasserie du Quai | part | W17 | U01 |
| `images-module-1d/images-module-2-V3-verification-valide.html` | É. Garnier · Propriétaire · SAS Brasserie du Quai | part | W17 | U01 |

### Lot U2 (35 pages)

| Page | Compte | Façon | Changements | Points |
|---|---|---|---|---|
| `images-module-1d/images-module-2-V4-verification-expire-bientot.html` | J. Lambert · Propriétaire · SARL Garage Lambert | part | W19 | U01 |
| `images-module-1d/images-module-2-V5-nouveau-courrier.html` | J. Lambert · Propriétaire · SARL Garage Lambert | part | W19 | U01 |
| `images-module-1d/images-module-2-V6-courrier-epuise.html` | M. Vasseur · Propriétaire · SAS Librairie Vasseur | part | W20 | U01 |
| `images-module-1d/images-module-2-V7-depot-de-pieces.html` | M. Vasseur · Propriétaire · SAS Librairie Vasseur | part | W20 | U01 |
| `images-module-1d/images-module-2-V8-piece-deposee.html` | M. Vasseur · Propriétaire · SAS Librairie Vasseur | part | W20 | U01 |
| `images-module-1d/images-module-2b-N14-confirmer-double-authentification-attente.html` | C. Ferrand · Propriétaire · SAS Maison Ferrand | part | W15 | U01 |
| `images-module-1d/images-module-2b-N14-confirmer-double-authentification-refus.html` | C. Ferrand · Propriétaire · SAS Maison Ferrand | part | W15 | U01 |
| `images-module-1d/images-module-2b-N14-confirmer-double-authentification.html` | C. Ferrand · Propriétaire · SAS Maison Ferrand | part | W15 | U01 |
| `images-module-1d/images-module-2b-P1-profil-proprietaire-v2.html` | C. Ferrand · Propriétaire · SAS Maison Ferrand | part | W15 | U01 |
| `images-module-1d/images-module-2b-P10-profil-expert-comptable-v2.html` | S. Marchetti · Expert-comptable · SAS Maison Ferrand | part | W15 | U01 |
| `images-module-1c/images-module-2b-P10-profil-expert-comptable-v2.html` | S. Marchetti · Expert-comptable · SAS Maison Ferrand | copie | W15 | U01 |
| `images-module-1d/images-module-2b-P13-profil-application-changee.html` | C. Ferrand · Propriétaire · SAS Maison Ferrand | part | W15 | U01 |
| `images-module-1d/images-module-2b-P13-profil-changer-application-attente.html` | C. Ferrand · Propriétaire · SAS Maison Ferrand | part | W15 | U01 |
| `images-module-1d/images-module-2b-P13-profil-changer-application-code-refuse.html` | C. Ferrand · Propriétaire · SAS Maison Ferrand | part | W15 | U01 |
| `images-module-1d/images-module-2b-P13-profil-changer-application-mot-de-passe-refuse.html` | C. Ferrand · Propriétaire · SAS Maison Ferrand | part | W15 | U01 |
| `images-module-1d/images-module-2b-P13-profil-changer-application.html` | C. Ferrand · Propriétaire · SAS Maison Ferrand | part | W15 | U01 |
| `images-module-1d/images-module-2b-P14-profil-nouveaux-codes-etape-1.html` | C. Ferrand · Propriétaire · SAS Maison Ferrand | part | W15 | U01 |
| `images-module-1d/images-module-2b-P14-profil-nouveaux-codes-etape-2-gardes.html` | C. Ferrand · Propriétaire · SAS Maison Ferrand | part | W15 | U01 |
| `images-module-1d/images-module-2b-P14-profil-nouveaux-codes-etape-2.html` | C. Ferrand · Propriétaire · SAS Maison Ferrand | part | W15 | U01 |
| `images-module-1d/images-module-2b-P14-profil-nouveaux-codes-refus.html` | C. Ferrand · Propriétaire · SAS Maison Ferrand | part | W15 | U01 |
| `images-module-1d/images-module-2b-P15-profil-appareils-connexions-vide.html` | C. Ferrand · Propriétaire · SAS Maison Ferrand | part | W15 | U01 |
| `images-module-1d/images-module-2b-P15-profil-appareils-connexions.html` | C. Ferrand · Propriétaire · SAS Maison Ferrand | part | W15 | U01 |
| `images-module-1d/images-module-2b-P15-profil-deconnecter-tous-refus.html` | C. Ferrand · Propriétaire · SAS Maison Ferrand | part | W15 | U01 |
| `images-module-1d/images-module-2b-P15-profil-deconnecter-tous.html` | C. Ferrand · Propriétaire · SAS Maison Ferrand | part | W15 | U01 |
| `images-module-1d/images-module-2b-P16-profil-telecharger-mes-donnees.html` | C. Ferrand · Propriétaire · SAS Maison Ferrand | part | W15 | U01 |
| `images-module-1d/images-module-2b-P2-profil-adresse-en-attente-v2.html` | C. Ferrand · Propriétaire · SAS Maison Ferrand | part | W15 | U01 |
| `images-module-1d/images-module-2b-P4-profil-mot-de-passe-v2.html` | C. Ferrand · Propriétaire · SAS Maison Ferrand | part | W15 | U01 |
| `images-module-1d/images-module-2b-P5-profil-2fa-activer-v2.html` | C. Ferrand · Propriétaire · SAS Maison Ferrand | part | W15 | U01 |
| `images-module-1d/images-module-2b-P6-profil-codes-de-secours-v2.html` | C. Ferrand · Propriétaire · SAS Maison Ferrand | part | W15 | U01 |
| `images-module-1d/images-module-2b-P7-profil-2fa-en-service-v2.html` | C. Ferrand · Propriétaire · SAS Maison Ferrand | part | W15 | U01 |
| `images-module-1d/images-module-2b-P7-profil-2fa-peu-de-codes.html` | C. Ferrand · Propriétaire · SAS Maison Ferrand | part | W15 | U01 |
| `images-module-1d/images-module-2b-T8-transmission-proposer-refus-v2.html` | S. Haddad · Propriétaire · SAS Mobile Express | part | W16 | U01 |
| `images-module-1d/images-module-2b-T9-transmission-en-attente-v2.html` | S. Haddad · Propriétaire · SAS Mobile Express | part | W16 | U01 |
| `images-module-1d/images-module-2b-V1-premieres-etapes-v2.html` | É. Garnier · Propriétaire · SAS Brasserie du Quai | part | W17, W18 | U01 U02 |
| `images-module-05/N5.1-article-fabrique-restauration.html` | H. Perrin · Responsable de l’établissement Lyon · Presqu’île | claude | W01 | U01 |

### Lot U3 (35 pages)

| Page | Compte | Façon | Changements | Points |
|---|---|---|---|---|
| `images-module-05/N5.1-menu-sans-composant.html` | H. Perrin · Responsable de l’établissement Lyon · Presqu’île | claude | W01 | U01 |
| `images-module-08/C8.1-garder-une-part-perte-ou-destruction.html` | H. Perrin · Responsable de l’établissement Lorient · Location | claude | W02 | U01 |
| `images-module-08/C8.1-garder-une-part-remise-en-etat.html` | H. Perrin · Responsable de l’établissement Lorient · Location | claude | W02 | U01 |
| `images-module-08/C8.7-hebergements-prestations.html` | H. Perrin · Responsable de l’établissement Vannes · Hôtel du Golfe | claude | W03 | U01 |
| `images-module-08/C8.7-sejour-de-plus-de-trente-nuitees.html` | H. Perrin · Responsable de l’établissement Vannes · Hôtel du Golfe | claude | W03 | U01 |
| `images-module-08/C8.7-sejour-refuse-sans-motif.html` | H. Perrin · Responsable de l’établissement Vannes · Hôtel du Golfe | claude | W03 | U01 |
| `images-module-08/N8.1-taxe-de-sejour-ajouter-un-hebergement.html` | H. Perrin · Responsable de l’établissement Vannes · Hôtel du Golfe | claude | W03 | U01 |
| `images-module-08/N8.1-taxe-de-sejour-ajouter-un-meuble-sans-numero.html` | H. Perrin · Responsable de l’établissement Vannes · Hôtel du Golfe | claude | W03 | U01 |
| `images-module-08/N8.1-taxe-de-sejour-ajouter-un-tarif-au-dessus-du-plafond.html` | H. Perrin · Responsable de l’établissement Vannes · Hôtel du Golfe | claude | W03 | U01 |
| `images-module-08/N8.1-taxe-de-sejour-ajouter-un-tarif-refuse.html` | H. Perrin · Responsable de l’établissement Vannes · Hôtel du Golfe | claude | W03 | U01 |
| `images-module-08/N8.1-taxe-de-sejour-ajouter-un-tarif-sous-le-plancher.html` | H. Perrin · Responsable de l’établissement Vannes · Hôtel du Golfe | claude | W03 | U01 |
| `images-module-08/N8.1-taxe-de-sejour-ajouter-un-taux-refuse.html` | H. Perrin · Responsable de l’établissement Vannes · Hôtel du Golfe | claude | W03 | U01 |
| `images-module-08/N8.1-taxe-de-sejour-aucun-hebergement.html` | H. Perrin · Responsable de l’établissement Vannes · Hôtel du Golfe | claude | W03 | U01 |
| `images-module-08/N8.1-taxe-de-sejour-catalogue-non-publie.html` | H. Perrin · Responsable de l’établissement Vannes · Hôtel du Golfe | claude | W03 | U01 |
| `images-module-08/N8.1-taxe-de-sejour-etat-a-etablir.html` | H. Perrin · Responsable de l’établissement Vannes · Hôtel du Golfe | claude | W03 | U01 |
| `images-module-08/N8.1-taxe-de-sejour-etat-etabli.html` | H. Perrin · Responsable de l’établissement Vannes · Hôtel du Golfe | claude | W03 | U01 |
| `images-module-08/N8.1-taxe-de-sejour-etats-et-reversements.html` | H. Perrin · Responsable de l’établissement Vannes · Hôtel du Golfe | claude | W03 | U01 |
| `images-module-08/N8.1-taxe-de-sejour-forfait.html` | H. Perrin · Responsable de l’établissement Vannes · Hôtel du Golfe | claude | W03 | U01 |
| `images-module-08/N8.1-taxe-de-sejour-hebergements.html` | H. Perrin · Responsable de l’établissement Vannes · Hôtel du Golfe | claude | W03 | U01 |
| `images-module-08/N8.1-taxe-de-sejour-lecture-seule.html` | H. Perrin · Responsable de l’établissement Vannes · Hôtel du Golfe | claude | W03 | U01 |
| `images-module-08/N8.1-taxe-de-sejour-noter-le-reversement-en-retard.html` | H. Perrin · Responsable de l’établissement Vannes · Hôtel du Golfe | claude | W03 | U01 |
| `images-module-08/N8.1-taxe-de-sejour-noter-le-reversement.html` | H. Perrin · Responsable de l’établissement Vannes · Hôtel du Golfe | claude | W03 | U01 |
| `images-module-08/N8.1-taxe-de-sejour-proposer-les-tarifs-du-catalogue.html` | H. Perrin · Responsable de l’établissement Vannes · Hôtel du Golfe | claude | W03 | U01 |
| `images-module-08/N8.1-taxe-de-sejour-reglages.html` | H. Perrin · Responsable de l’établissement Vannes · Hôtel du Golfe | claude | W03 | U01 |
| `images-module-08/N8.1-taxe-de-sejour-tarif-hors-bareme-confirme.html` | H. Perrin · Responsable de l’établissement Vannes · Hôtel du Golfe | claude | W03 | U01 |
| `images-module-08/N8.1-taxe-de-sejour-tarifs-2028-a-saisir.html` | H. Perrin · Responsable de l’établissement Vannes · Hôtel du Golfe | claude | W03 | U01 |
| `images-module-08/N8.1-taxe-de-sejour-tarifs.html` | H. Perrin · Responsable de l’établissement Vannes · Hôtel du Golfe | claude | W03 | U01 |
| `images-module-08/N8.1-taxe-de-sejour-taxes-additionnelles-a-confirmer.html` | H. Perrin · Responsable de l’établissement Vannes · Hôtel du Golfe | claude | W03 | U01 |
| `images-module-08/N8.1-taxe-de-sejour-taxes-additionnelles.html` | H. Perrin · Responsable de l’établissement Vannes · Hôtel du Golfe | claude | W03 | U01 |
| `images-module-08/N8.11-ajouter-a-la-note.html` | H. Perrin · Responsable de l’établissement Vannes · Hôtel du Golfe | claude | W03 | U01 |
| `images-module-08/N8.11-annuler-une-ligne-sans-motif.html` | H. Perrin · Responsable de l’établissement Vannes · Hôtel du Golfe | claude | W03 | U01 |
| `images-module-08/N8.11-annuler-une-ligne.html` | H. Perrin · Responsable de l’établissement Vannes · Hôtel du Golfe | claude | W03 | U01 |
| `images-module-08/N8.11-facturer-le-sejour-en-facture.html` | H. Perrin · Responsable de l’établissement Vannes · Hôtel du Golfe | claude | W03 | U01 |
| `images-module-08/N8.11-facturer-le-sejour.html` | H. Perrin · Responsable de l’établissement Vannes · Hôtel du Golfe | claude | W03 | U01 |
| `images-module-08/N8.11-ouvrir-un-sejour.html` | H. Perrin · Responsable de l’établissement Vannes · Hôtel du Golfe | claude | W03 | U01 |

### Lot U4 (35 pages)

| Page | Compte | Façon | Changements | Points |
|---|---|---|---|---|
| `images-module-08/N8.11-sejour-depart-passe.html` | H. Perrin · Responsable de l’établissement Vannes · Hôtel du Golfe | claude | W03 | U01 |
| `images-module-08/N8.11-sejour-en-cours.html` | H. Perrin · Responsable de l’établissement Vannes · Hôtel du Golfe | claude | W03 | U01 |
| `images-module-08/N8.11-sejour-facture.html` | H. Perrin · Responsable de l’établissement Vannes · Hôtel du Golfe | claude | W03 | U01 |
| `images-module-08/N8.11-sejours-en-cours-vide.html` | H. Perrin · Responsable de l’établissement Vannes · Hôtel du Golfe | claude | W03 | U01 |
| `images-module-08/N8.11-sejours-en-cours.html` | H. Perrin · Responsable de l’établissement Vannes · Hôtel du Golfe | claude | W03 | U01 |
| `images-module-08/N8.12-addition-provisoire.html` | H. Perrin · Responsable de l’établissement Lyon · Presqu’île | claude | W01 | U01 |
| `images-module-08/N8.12-nouvelle-table-numero-deja-ouvert.html` | H. Perrin · Responsable de l’établissement Lyon · Presqu’île | claude | W01 | U01 |
| `images-module-08/N8.12-nouvelle-table.html` | H. Perrin · Responsable de l’établissement Lyon · Presqu’île | claude | W01 | U01 |
| `images-module-08/N8.12-table-modifiee.html` | H. Perrin · Responsable de l’établissement Lyon · Presqu’île | claude | W01 | U01 |
| `images-module-08/N8.12-tables-aucune.html` | H. Perrin · Responsable de l’établissement Lyon · Presqu’île | claude | W01 | U01 |
| `images-module-08/N8.12-tables.html` | H. Perrin · Responsable de l’établissement Lyon · Presqu’île | claude | W01 | U01 |
| `images-module-08/N8.2-sejour-exoneres-et-domicilie.html` | H. Perrin · Responsable de l’établissement Vannes · Hôtel du Golfe | claude | W03 | U01 |
| `images-module-08/N8.2-sejour-formule-petit-dejeuner.html` | H. Perrin · Responsable de l’établissement Vannes · Hôtel du Golfe | claude | W03 | U01 |
| `images-module-08/N8.2-sejour-meuble-sans-numero.html` | H. Perrin · Responsable de l’établissement Vannes · Hôtel du Golfe | claude | W03 | U01 |
| `images-module-08/N8.2-sejour-non-classe.html` | H. Perrin · Responsable de l’établissement Vannes · Hôtel du Golfe | claude | W03 | U01 |
| `images-module-08/N8.2-sejour-plafond.html` | H. Perrin · Responsable de l’établissement Vannes · Hôtel du Golfe | claude | W03 | U01 |
| `images-module-08/N8.2-sejour-plateforme.html` | H. Perrin · Responsable de l’établissement Vannes · Hôtel du Golfe | claude | W03 | U01 |
| `images-module-08/N8.2-sejour-refus-aucun-tarif.html` | H. Perrin · Responsable de l’établissement Vannes · Hôtel du Golfe | claude | W03 | U01 |
| `images-module-08/N8.2-sejour-refus-depart-avant-arrivee.html` | H. Perrin · Responsable de l’établissement Vannes · Hôtel du Golfe | claude | W03 | U01 |
| `images-module-08/N8.2-sejour-refus-exoneres.html` | H. Perrin · Responsable de l’établissement Vannes · Hôtel du Golfe | claude | W03 | U01 |
| `images-module-08/N8.2-sejour.html` | H. Perrin · Responsable de l’établissement Vannes · Hôtel du Golfe | claude | W03 | U01 |
| `images-module-08/N8.7-contrats-de-location-depot-a-rendre.html` | H. Perrin · Responsable de l’établissement Lorient · Location | claude | W02 | U01 |
| `images-module-08/N8.7-contrats-de-location-lecture-seule.html` | H. Perrin · Responsable de l’établissement Lorient · Location | claude | W02 | U01 |
| `images-module-08/N8.7-contrats-de-location-vide.html` | H. Perrin · Responsable de l’établissement Lorient · Location | claude | W02 | U01 |
| `images-module-08/N8.7-contrats-de-location.html` | H. Perrin · Responsable de l’établissement Lorient · Location | claude | W02 | U01 |
| `images-module-08/N8.8-contrat-de-location-depot-a-rendre.html` | H. Perrin · Responsable de l’établissement Lorient · Location | claude | W02 | U01 |
| `images-module-08/N8.8-contrat-de-location-lecture-seule.html` | H. Perrin · Responsable de l’établissement Lorient · Location | claude | W02 | U01 |
| `images-module-08/N8.8-contrat-de-location.html` | H. Perrin · Responsable de l’établissement Lorient · Location | claude | W02 | U01 |
| `images-module-08/N8.8-nouveau-contrat-moyen-de-transport-refus.html` | H. Perrin · Responsable de l’établissement Lorient · Location | claude | W02 | U01 |
| `images-module-08/N8.8-nouveau-contrat.html` | H. Perrin · Responsable de l’établissement Lorient · Location | claude | W02 | U01 |
| `images-module-08/N8.9-garder-une-part-au-dela-du-reste.html` | H. Perrin · Responsable de l’établissement Lorient · Location | claude | W02 | U01 |
| `images-module-08/N8.9-garder-une-part-dommage.html` | H. Perrin · Responsable de l’établissement Lorient · Location | claude | W02 | U01 |
| `images-module-08/N8.9-garder-une-part-facture-due.html` | H. Perrin · Responsable de l’établissement Lorient · Location | claude | W02 | U01 |
| `images-module-08/N8.9-recevoir-un-depot-au-dela-du-prix.html` | H. Perrin · Responsable de l’établissement Lorient · Location | claude | W02 | U01 |
| `images-module-08/N8.9-recevoir-un-depot-caisse-fermee.html` | H. Perrin · Responsable de l’établissement Lorient · Location | claude | W02 | U01 |

### Lot U5 (35 pages)

| Page | Compte | Façon | Changements | Points |
|---|---|---|---|---|
| `images-module-08/N8.9-recevoir-un-depot.html` | H. Perrin · Responsable de l’établissement Lorient · Location | claude | W02 | U01 |
| `images-module-08/N8.9-rendre-le-depot-au-dela-du-reste.html` | H. Perrin · Responsable de l’établissement Lorient · Location | claude | W02 | U01 |
| `images-module-08/N8.9-rendre-le-depot-lecture-seule.html` | H. Perrin · Responsable de l’établissement Lorient · Location | claude | W02 | U01 |
| `images-module-08/N8.9-rendre-le-depot.html` | H. Perrin · Responsable de l’établissement Lorient · Location | claude | W02 | U01 |
| `images-module-1d/images-module-08-E8.1-caisse-hebergement-mettre-sur-la-chambre.html` | H. Perrin · Responsable de l’établissement Vannes · Hôtel du Golfe | part | W03 | U01 |
| `images-module-1d/images-module-08-E8.1-caisse-hebergement-nuitee.html` | H. Perrin · Responsable de l’établissement Vannes · Hôtel du Golfe | part | W03 | U01 |
| `images-module-1d/images-module-08-E8.1-caisse-location-depots.html` | H. Perrin · Responsable de l’établissement Lorient · Location | part | W02 | U01 |
| `images-module-1d/images-module-08-E8.1-caisse-restauration-a-emporter.html` | H. Perrin · Responsable de l’établissement Lyon · Presqu’île | part | W01 | U01 |
| `images-module-1d/images-module-08-E8.1-caisse-restauration-sur-place.html` | H. Perrin · Responsable de l’établissement Lyon · Presqu’île | part | W01 | U01 |
| `images-module-1d/images-module-08-E8.1-caisse-restauration-tables.html` | H. Perrin · Responsable de l’établissement Lyon · Presqu’île | part | W01 | U01 |
| `images-module-1d/images-module-08-E8.10-tableau-de-bord-hebergement.html` | H. Perrin · Responsable de l’établissement Vannes · Hôtel du Golfe | part | W03 | U01 |
| `images-module-1d/images-module-08-E8.10-tableau-de-bord-location.html` | H. Perrin · Responsable de l’établissement Lorient · Location | part | W02 | U01 |
| `images-module-1d/images-module-08-E8.11-telecharger-hebergement.html` | H. Perrin · Responsable de l’établissement Vannes · Hôtel du Golfe | part | W03, W10 | U01 U08 |
| `images-module-1d/images-module-08-E8.11-telecharger-location.html` | H. Perrin · Responsable de l’établissement Lorient · Location | part | W02 | U01 |
| `images-module-1d/images-module-08-E8.3-facture-meuble.html` | H. Perrin · Responsable de l’établissement Vannes · Hôtel du Golfe | part | W03 | U01 |
| `images-module-1d/images-module-08-E8.3-facture-reservation-non-honoree.html` | H. Perrin · Responsable de l’établissement Vannes · Hôtel du Golfe | part | W03 | U01 |
| `images-module-1d/images-module-08-E8.3-facture-restauration.html` | H. Perrin · Responsable de l’établissement Lyon · Presqu’île | part | W01 | U01 |
| `images-module-1d/images-module-08-E8.3-facture-sejour.html` | H. Perrin · Responsable de l’établissement Vannes · Hôtel du Golfe | part | W03 | U01 |
| `images-module-1d/images-module-08-E8.4-fiche-facture-sejour-signale.html` | H. Perrin · Responsable de l’établissement Vannes · Hôtel du Golfe | part | W03 | U01 |
| `images-module-1d/images-module-08-E8.4-fiche-facture-sejour.html` | H. Perrin · Responsable de l’établissement Vannes · Hôtel du Golfe | part | W03 | U01 |
| `images-module-1d/images-module-08-E8.4-fiche-ticket-sejour.html` | H. Perrin · Responsable de l’établissement Vannes · Hôtel du Golfe | part | W03 | U01 |
| `images-module-1d/images-module-08-E8.5-produit-formule-hebergement.html` | H. Perrin · Responsable de l’établissement Vannes · Hôtel du Golfe | part | W03 | U01 |
| `images-module-1d/images-module-08-E8.6-service-location-moyen-de-transport.html` | H. Perrin · Responsable de l’établissement Lorient · Location | part | W02 | U01 |
| `images-module-1d/images-module-08-E8.6-service-nuitee.html` | H. Perrin · Responsable de l’établissement Vannes · Hôtel du Golfe | part | W03 | U01 |
| `images-module-1d/images-module-08-E8.9-clotures-hebergement.html` | H. Perrin · Responsable de l’établissement Vannes · Hôtel du Golfe | part | W03 | U01 |
| `images-module-1d/images-module-08-E8.9-clotures-location.html` | H. Perrin · Responsable de l’établissement Lorient · Location | part | W02 | U01 |
| `images-module-1d/images-module-08-E8.9-clotures-restauration.html` | H. Perrin · Responsable de l’établissement Lyon · Presqu’île | part | W01 | U01 |
| `images-module-1d/images-module-08-E8.9-releves-location.html` | H. Perrin · Responsable de l’établissement Lorient · Location | part | W02, W11 | U01 U02 |
| `images-module-1d/images-module-10-E10.3-tva-remboursement-forfaitaire-agricole.html` | M. Brunet · Propriétaire · SAS Ferme du Val | part | W12 | U01 |
| `images-module-1d/images-module-10-E10.3-tva-simplifie-agricole.html` | S. Carpentier · Propriétaire · SAS Domaine des Cèdres | part | W13 | U01 |
| `images-module-11/C11.6-micro-entrepreneur-livres-seulement.html` | R. Lemoine · Propriétaire · EI Atelier Lemoine | claude | W04 | U01 |
| `images-module-11/N11.11-entrepreneur-individuel.html` | P. Colin · Propriétaire · EI Atelier Colin | claude | W05 | U01 |
| `images-module-11/N11.11-societe-micro-entreprise.html` | M. Rey · Propriétaire · SARL Atelier Rey | claude | W06 | U01 |
| `images-module-11/N11.13-livre-des-recettes.html` | R. Lemoine · Propriétaire · EI Atelier Lemoine | claude | W04 | U01 |
| `images-module-11/N11.13-livre-sans-recette.html` | R. Lemoine · Propriétaire · EI Atelier Lemoine | claude | W04 | U01 |

### Lot U6 (35 pages)

| Page | Compte | Façon | Changements | Points |
|---|---|---|---|---|
| `images-module-11/N11.13-registre-des-achats.html` | R. Lemoine · Propriétaire · EI Atelier Lemoine | claude | W04 | U01 |
| `images-module-11/N11.13-registre-non-demande.html` | R. Lemoine · Propriétaire · EI Atelier Lemoine | claude | W04 | U01 |
| `images-module-13/F13.16-dossier-sans-signataire.html` | J. Morel · Propriétaire · SAS Atelier Morel | claude | W07, W08 | U01 U16 |
| `images-module-13/F13.16-equipe-lue-par-le-lien.html` | J. Morel · Propriétaire · SAS Atelier Morel | claude | W07, W08 | U01 U16 |
| `images-module-1d/images-module-13-E13.1-liaison-et-partage-cabinet-lie.html` | J. Morel · Propriétaire · SAS Atelier Morel | part | W07, W08 | U01 U16 |
| `images-module-1d/images-module-13-E13.1-liaison-et-partage-code-de-double-authentification.html` | J. Morel · Propriétaire · SAS Atelier Morel | part | W07, W08 | U01 U16 |
| `images-module-15/F15.11-090-phrase-d-en-tete.html` | J. Morel · Propriétaire · SAS Atelier Morel | claude | W07, W08 | U01 U16 |
| `images-module-15/F15.6-098-poser-une-question.html` | J. Morel · Propriétaire · SAS Atelier Morel | claude | W07, W08 | U01 U16 |
| `images-module-15/F15.7-098-administrateur.html` | R. Lambert · Administrateur, tous les établissements · SAS Atelier Morel | claude | W07, W08 | U01 U16 |
| `images-module-1d/images-module-15-F15.7-098-administrateur.html` | R. Lambert · Administrateur, tous les établissements · SAS Atelier Morel | copie | W07, W08 | U01 U16 |
| `images-module-1c/images-module-15-F15.7-098-administrateur.html` | R. Lambert · Administrateur, tous les établissements · SAS Atelier Morel | copie | W07, W08 | U01 U16 |
| `images-module-15/F15.7-098-echanges-lecture-seule.html` | J. Morel · Propriétaire · SAS Atelier Morel | claude | W07, W08 | U01 U16 |
| `images-module-15/N15.3-repondre-controle.html` | J. Morel · Propriétaire · SAS Atelier Morel | claude | W07, W08 | U01 U16 |
| `images-module-15/N15.3-repondre-envoyee.html` | J. Morel · Propriétaire · SAS Atelier Morel | claude | W07, W08 | U01 U16 |
| `images-module-15/N15.3-repondre-fichiers.html` | J. Morel · Propriétaire · SAS Atelier Morel | claude | W07, W08 | U01 U16 |
| `images-module-15/N15.3-repondre-photos.html` | J. Morel · Propriétaire · SAS Atelier Morel | claude | W07, W08 | U01 U16 |
| `images-module-15/N15.3-repondre-refus-fichiers.html` | J. Morel · Propriétaire · SAS Atelier Morel | claude | W07, W08 | U01 U16 |
| `images-module-15/N15.3-repondre-sans-document.html` | J. Morel · Propriétaire · SAS Atelier Morel | claude | W07, W08 | U01 U16 |
| `images-module-15/N15.3-repondre.html` | J. Morel · Propriétaire · SAS Atelier Morel | claude | W07, W08 | U01 U16 |
| `images-module-1d/images-module-15-E15.1-088-cabinet-non-verifie.html` | J. Morel · Propriétaire · SAS Atelier Morel | part | W07, W08 | U01 U16 |
| `images-module-1d/images-module-15-E15.1-088-vue-d-ensemble.html` | J. Morel · Propriétaire · SAS Atelier Morel | part | W07, W08 | U01 U16 |
| `images-module-1d/images-module-15-E15.2-089-a-faire.html` | J. Morel · Propriétaire · SAS Atelier Morel | part | W07, W08 | U01 U16 |
| `images-module-1d/images-module-15-E15.3-090-fil-paie.html` | J. Morel · Propriétaire · SAS Atelier Morel | part | W07, W08 | U01 U16 |
| `images-module-1d/images-module-15-E15.3-090-fil-vide.html` | J. Morel · Propriétaire · SAS Atelier Morel | part | W07, W08 | U01 U16 |
| `images-module-1d/images-module-15-E15.3-090-messages.html` | J. Morel · Propriétaire · SAS Atelier Morel | part | W07, W08 | U01 U16 |
| `images-module-1d/images-module-15-E15.4-091-copie-des-echanges.html` | J. Morel · Propriétaire · SAS Atelier Morel | part | W07, W08 | U01 U16 |
| `images-module-1d/images-module-15-E15.4-091-depots-retirer.html` | J. Morel · Propriétaire · SAS Atelier Morel | part | W07, W08 | U01 U16 |
| `images-module-1d/images-module-15-E15.7-075-mon-cabinet.html` | J. Morel · Propriétaire · SAS Atelier Morel | part | W07, W09, W08 | U01 U02 U16 |
| `images-module-1d/images-module-16-E16.1-comptabilite-fec-remis.html` | J. Morel · Propriétaire · SAS Atelier Morel | part | W07, W08 | U01 U16 |
| `images-module-1d/images-module-16-E16.1-comptabilite-fin-du-lien.html` | J. Morel · Propriétaire · SAS Atelier Morel | part | W07, W08 | U01 U16 |
| `images-module-1d/images-module-16-E16.1-comptabilite-tenue-par-mon-cabinet.html` | J. Morel · Propriétaire · SAS Atelier Morel | part | W07, W08 | U01 U16 |
| `images-module-17/F17.10-F17.22-097-mission-et-honoraires-equipe.html` | J. Morel · Propriétaire · SAS Atelier Morel | claude | W07, W08 | U01 U16 |
| `images-module-17/F17.12-F17.13-097-mission-et-honoraires-factures.html` | J. Morel · Propriétaire · SAS Atelier Morel | claude | W07, W08 | U01 U16 |
| `images-module-17/F17.2-F17.3-F17.4-081-tva-du-mois.html` | J. Morel · Propriétaire · SAS Atelier Morel | claude | W07, W08 | U01 U16 |
| `images-module-17/F17.20-083-impots-et-taxes.html` | J. Morel · Propriétaire · SAS Atelier Morel | claude | W07, W08 | U01 U16 |

### Lot U7 (35 pages)

| Page | Compte | Façon | Changements | Points |
|---|---|---|---|---|
| `images-module-17/F17.20-094-declarations.html` | J. Morel · Propriétaire · SAS Atelier Morel | claude | W07, W08 | U01 U16 |
| `images-module-17/F17.22-E15.1-088-cabinet-non-verifie.html` | J. Morel · Propriétaire · SAS Atelier Morel | claude | W07, W08 | U01 U16 |
| `images-module-17/F17.22-E15.1-088-vue-d-ensemble.html` | J. Morel · Propriétaire · SAS Atelier Morel | claude | W07, W08 | U01 U16 |
| `images-module-17/F17.22-F15.6-098-poser-une-question.html` | J. Morel · Propriétaire · SAS Atelier Morel | claude | W07, W08 | U01 U16 |
| `images-module-17/F17.22-F15.7-098-administrateur.html` | R. Lambert · Administrateur, tous les établissements · SAS Atelier Morel | claude | W07, W08 | U01 U16 |
| `images-module-1d/images-module-17-F17.22-F15.7-098-administrateur.html` | R. Lambert · Administrateur, tous les établissements · SAS Atelier Morel | copie | W07, W08 | U01 U16 |
| `images-module-1c/images-module-17-F17.22-F15.7-098-administrateur.html` | R. Lambert · Administrateur, tous les établissements · SAS Atelier Morel | copie | W07, W08 | U01 U16 |
| `images-module-17/N17.7-lettre-de-mission-lecture-par-un-administrateur.html` | A. Roux · Administrateur · SAS Atelier Morel | claude | W07, W08 | U01 U16 |
| `images-module-1d/images-module-17-N17.7-lettre-de-mission-lecture-par-un-administrateur.html` | A. Roux · Administrateur · SAS Atelier Morel | copie | W07, W08 | U01 U16 |
| `images-module-1c/images-module-17-N17.7-lettre-de-mission-lecture-par-un-administrateur.html` | A. Roux · Administrateur · SAS Atelier Morel | copie | W07, W08 | U01 U16 |
| `images-module-17/N17.7-lettre-de-mission-signature-du-client.html` | J. Morel · Propriétaire · SAS Atelier Morel | claude | W07, W08 | U01 U16 |
| `images-module-17/N17.8-accord-sur-la-ca3-compte-et-montant.html` | J. Morel · Propriétaire · SAS Atelier Morel | claude | W07, W08 | U01 U16 |
| `images-module-17/N17.8-accord-sur-la-ca3-paiement-partiel.html` | J. Morel · Propriétaire · SAS Atelier Morel | claude | W07, W08 | U01 U16 |
| `images-module-17/N17.8-accord-sur-la-ca3-sans-compte.html` | J. Morel · Propriétaire · SAS Atelier Morel | claude | W07, W08 | U01 U16 |
| `images-module-17/N17.8-accord-sur-une-rectificative-a-la-baisse.html` | J. Morel · Propriétaire · SAS Atelier Morel | claude | W07, W08 | U01 U16 |
| `images-module-1d/images-module-17-E17.1-declarations-accord-donne-et-prelevement-prevu.html` | J. Morel · Propriétaire · SAS Atelier Morel | part | W07, W08 | U01 U16 |
| `images-module-1d/images-module-17-E17.1-declarations-autres-echeances.html` | J. Morel · Propriétaire · SAS Atelier Morel | part | W07, W08 | U01 U16 |
| `images-module-1d/images-module-17-E17.1-declarations-depot-qui-remplace-et-rectificative.html` | J. Morel · Propriétaire · SAS Atelier Morel | part | W07, W08 | U01 U16 |
| `images-module-1d/images-module-17-E17.1-declarations-en-attente-de-votre-accord.html` | J. Morel · Propriétaire · SAS Atelier Morel | part | W07, W08 | U01 U16 |
| `images-module-1d/images-module-17-E17.1-declarations-liasse-deposee-et-comptes-au-greffe.html` | J. Morel · Propriétaire · SAS Atelier Morel | part | W07, W08 | U01 U16 |
| `images-module-1d/images-module-17-E17.1-declarations-rejetee-par-la-dgfip.html` | J. Morel · Propriétaire · SAS Atelier Morel | part | W07, W08 | U01 U16 |
| `images-module-1d/images-module-17-E17.1-declarations-teletransmise-par-le-partenaire-edi.html` | J. Morel · Propriétaire · SAS Atelier Morel | part | W07, W08 | U01 U16 |
| `images-module-1d/images-module-17-E17.1-tva-de-la-societe-en-attente-de-votre-accord.html` | J. Morel · Propriétaire · SAS Atelier Morel | part | W07, W08 | U01 U16 |
| `images-module-1d/images-module-17-E17.1-tva-de-la-societe-rejetee.html` | J. Morel · Propriétaire · SAS Atelier Morel | part | W07, W08 | U01 U16 |
| `images-module-1d/images-module-17-E17.2-mission-et-honoraires-lettre-signee-par-les-deux-cotes.html` | J. Morel · Propriétaire · SAS Atelier Morel | part | W07, W08 | U01 U16 |
| `images-module-1d/images-module-17-E17.2-mission-et-honoraires-mandat-temps-passe-et-ordre.html` | J. Morel · Propriétaire · SAS Atelier Morel | part | W07, W08 | U01 U16 |
| `images-module-18/F18.14-E17.1-declarations-accord-donne-et-prelevement-prevu.html` | J. Morel · Propriétaire · SAS Atelier Morel | claude | W07, W08 | U01 U16 |
| `images-module-18/F18.14-E17.1-declarations-depot-qui-remplace-et-rectificative.html` | J. Morel · Propriétaire · SAS Atelier Morel | claude | W07, W08 | U01 U16 |
| `images-module-18/F18.14-E17.1-declarations-en-attente-de-votre-accord.html` | J. Morel · Propriétaire · SAS Atelier Morel | claude | W07, W08 | U01 U16 |
| `images-module-18/F18.14-E17.1-declarations-rejetee-par-la-dgfip.html` | J. Morel · Propriétaire · SAS Atelier Morel | claude | W07, W08 | U01 U16 |
| `images-module-18/F18.14-E17.1-declarations-teletransmise-par-le-partenaire-edi.html` | J. Morel · Propriétaire · SAS Atelier Morel | claude | W07, W08 | U01 U16 |
| `images-module-18/F18.14-F17.20-094-declarations.html` | J. Morel · Propriétaire · SAS Atelier Morel | claude | W07, W08 | U01 U16 |
| `images-module-18/F18.8-F17.20-083-impots-et-taxes.html` | J. Morel · Propriétaire · SAS Atelier Morel | claude | W07, W08 | U01 U16 |
| `images-module-18/F18.9-E15.7-075-mon-cabinet.html` | J. Morel · Propriétaire · SAS Atelier Morel | claude | W07, W09, W08 | U01 U02 U16 |
| `images-module-18/F18.9-F17.22-E15.1-088-cabinet-non-verifie.html` | J. Morel · Propriétaire · SAS Atelier Morel | claude | W07, W08 | U01 U16 |

### Lot U8 (35 pages)

| Page | Compte | Façon | Changements | Points |
|---|---|---|---|---|
| `images-module-18/F18.9-F17.22-E15.1-088-vue-d-ensemble.html` | J. Morel · Propriétaire · SAS Atelier Morel | claude | W07, W08 | U01 U16 |
| `images-module-18/F18.9-F17.22-F15.6-098-poser-une-question.html` | J. Morel · Propriétaire · SAS Atelier Morel | claude | W07, W08 | U01 U16 |
| `images-module-18/F18.9-F17.22-F15.7-098-administrateur.html` | R. Lambert · Administrateur, tous les établissements · SAS Atelier Morel | claude | W07, W08 | U01 U16 |
| `images-module-1d/images-module-18-F18.9-F17.22-F15.7-098-administrateur.html` | R. Lambert · Administrateur, tous les établissements · SAS Atelier Morel | copie | W07, W08 | U01 U16 |
| `images-module-1c/images-module-18-F18.9-F17.22-F15.7-098-administrateur.html` | R. Lambert · Administrateur, tous les établissements · SAS Atelier Morel | copie | W07, W08 | U01 U16 |
| `images-module-1d/images-module-18-E18.1-paie-correction.html` | J. Morel · Propriétaire · SAS Atelier Morel | part | W07, W08 | U01 U16 |
| `images-module-1d/images-module-18-E18.1-paie-dsn-deposee-et-historique.html` | J. Morel · Propriétaire · SAS Atelier Morel | part | W07, W08 | U01 U16 |
| `images-module-1d/images-module-18-E18.1-paie-pieces-deposees-et-dsn-a-deposer.html` | J. Morel · Propriétaire · SAS Atelier Morel | part | W07, W08 | U01 U16 |
| `images-module-1d/images-module-18-E18.1-paie-variables-absences-entrees-sorties.html` | J. Morel · Propriétaire · SAS Atelier Morel | part | W07, W08 | U01 U16 |
| `images-module-1d/images-module-18-E18.2-juridique-correction.html` | J. Morel · Propriétaire · SAS Atelier Morel | part | W07, W08 | U01 U16 |
| `images-module-1d/images-module-18-E18.2-juridique-decision-deposee-et-formalites.html` | J. Morel · Propriétaire · SAS Atelier Morel | part | W07, W08 | U01 U16 |
| `images-module-1d/images-module-18-E18.2-juridique-delai-passe.html` | J. Morel · Propriétaire · SAS Atelier Morel | part | W07, W08 | U01 U16 |
| `images-module-1d/images-module-18-E18.3-remunerations-atelier-morel.html` | J. Morel · Propriétaire · SAS Atelier Morel | part | W07, W08 | U01 U16 |
| `images-module-1d/images-module-26c-E18.3-remunerations-atelier-morel.html` | J. Morel · Propriétaire · SAS Atelier Morel | copie | W07, W08 | U01 U16 |
| `images-module-1d/images-module-18-E18.3-remunerations-correction-acces.html` | N. Bernard · Administrateur · SAS Atelier Morel | part | W07, W08 | U01 U16 |
| `images-module-1d/images-module-26c-E18.3-remunerations-correction-acces.html` | N. Bernard · Administrateur · SAS Atelier Morel | copie | W07, W08 | U01 U16 |
| `images-module-1d/images-module-18-E18.4-associes-et-dividendes-distribution-et-2777.html` | S. Renaud · Propriétaire · SARL Hôtel des Tilleuls | part | W14, W08 | U01 U16 |
| `images-module-1d/images-module-18-E18.4-associes-et-dividendes-reglages-et-decisions.html` | J. Morel · Propriétaire · SAS Atelier Morel | part | W07, W08 | U01 U16 |
| `images-module-20/F20.1-N15.3-repondre-refus-fichiers-trop-lourd.html` | J. Morel · Propriétaire · SAS Atelier Morel | claude | W07, W08 | U01 U16 |
| `images-module-21/F21.3-E18.3-remunerations-atelier-morel.html` | J. Morel · Propriétaire · SAS Atelier Morel | claude | W07, W08 | U01 U16 |
| `images-module-21/F21.3-E18.3-remunerations-correction-acces.html` | N. Bernard · Administrateur · SAS Atelier Morel | claude | W07, W08 | U01 U16 |
| `images-module-1d/images-module-21-F21.3-E18.3-remunerations-correction-acces.html` | N. Bernard · Administrateur · SAS Atelier Morel | copie | W07, W08 | U01 U16 |
| `images-module-22/F21b.2-F15.7-098-administrateur-bande.html` | R. Lambert · Administrateur, tous les établissements · SAS Atelier Morel | claude | W07, W08 | U01 U16 |
| `images-module-1d/images-module-22-F21b.2-F15.7-098-administrateur-bande.html` | R. Lambert · Administrateur, tous les établissements · SAS Atelier Morel | copie | W07, W08 | U01 U16 |
| `images-module-1c/images-module-22-F21b.2-F15.7-098-administrateur-bande.html` | R. Lambert · Administrateur, tous les établissements · SAS Atelier Morel | copie | W07, W08 | U01 U16 |
| `images-module-22/F21b.2-F15.7-098-echanges-lecture-seule-bande.html` | J. Morel · Propriétaire · SAS Atelier Morel | claude | W07, W08 | U01 U16 |
| `images-module-22/F22.2-P1-profil-vos-donnees-phrase.html` | C. Ferrand · Propriétaire · SAS Maison Ferrand | claude | W15, W21, W22 | U01 U16 |
| `images-module-22/F22.2-P16-telecharger-mes-donnees-phrase.html` | C. Ferrand · Propriétaire · SAS Maison Ferrand | claude | W15, W23, W22 | U01 U16 |
| `images-module-1d/images-module-24-E24.1-verification-validee-abonnement-administrateur.html` | M. Bailly · Administrateur de tous les établissements | part | W17 | U01 |
| `images-module-1c/images-module-24-E24.1-verification-validee-abonnement-administrateur.html` | M. Bailly · Administrateur de tous les établissements | copie | W17 | U01 |
| `images-module-1d/images-module-24-E24.1-verification-validee-abonnement-proprietaire.html` | É. Garnier · Propriétaire · SAS Brasserie du Quai | part | W17 | U01 |
| `images-module-1d/images-module-24-E24.2-societe-suspendue-par-l-editeur.html` | J. Morel · Propriétaire · SAS Atelier Morel | part | W07 | U01 |
| `images-module-1d/images-module-24-E24.2-societe-suspendue-pour-impaye-administrateur.html` | N. Bernard · Administrateur · SAS Atelier Morel | part | W07 | U01 |
| `images-module-1c/images-module-24-E24.2-societe-suspendue-pour-impaye-administrateur.html` | N. Bernard · Administrateur · SAS Atelier Morel | copie | W07 | U01 |
| `images-module-1d/images-module-24-E24.2-societe-suspendue-pour-impaye-proprietaire.html` | J. Morel · Propriétaire · SAS Atelier Morel | part | W07 | U01 |

### Lot U9 (34 pages)

| Page | Compte | Façon | Changements | Points |
|---|---|---|---|---|
| `images-module-1d/images-module-24-E24.3-societe-resiliee-factures-et-reactivation.html` | J. Morel · Propriétaire · SAS Atelier Morel | part | W07 | U01 |
| `images-module-1d/images-module-24-E24.6-a-faire-plateforme-a-designer.html` | J. Morel · Propriétaire · SAS Atelier Morel | part | W07 | U01 |
| `images-module-1d/images-module-24-E24.8-premieres-etapes-rien-n-est-facture.html` | É. Garnier · Propriétaire · SAS Brasserie du Quai | part | W17, W18 | U01 U02 |
| `images-module-24/F24.1-societe-suspendue-declaration-de-tva.html` | J. Morel · Propriétaire · SAS Atelier Morel | claude | W07 | U01 |
| `images-module-24/N24.1-abonnement-resiliee.html` | J. Morel · Propriétaire · SAS Atelier Morel | claude | W07, W08, W275 | U01 U16 U17 |
| `images-module-24/N24.1-abonnement-suspendue-par-l-editeur.html` | J. Morel · Propriétaire · SAS Atelier Morel | claude | W07, W08, W275 | U01 U16 U17 |
| `images-module-24/N24.1-abonnement-suspendue-pour-impaye.html` | J. Morel · Propriétaire · SAS Atelier Morel | claude | W07, W08, W275 | U01 U16 U17 |
| `images-module-24/N24.2-factures-de-piliqi-vide.html` | É. Garnier · Propriétaire · SAS Brasserie du Quai | claude | W17, W08 | U01 U16 |
| `images-module-24/N24.5-reactiver-fenetre.html` | J. Morel · Propriétaire · SAS Atelier Morel | claude | W07, W08, W275 | U01 U16 U17 |
| `images-module-24/N24.5-reactiver-refus-societe-effacee.html` | J. Morel · Propriétaire · SAS Atelier Morel | claude | W07, W08, W275 | U01 U16 U17 |
| `images-module-24/N24.5-reactiver-refus-societe-revoquee.html` | J. Morel · Propriétaire · SAS Atelier Morel | claude | W07, W08, W275 | U01 U16 U17 |
| `images-module-24/N24.8-plateforme-a-designer.html` | J. Morel · Propriétaire · SAS Atelier Morel | claude | W07 | U01 |
| `images-module-1d/images-module-25-E25.2-societe-suspendue-par-l-editeur-motif-proprietaire.html` | J. Morel · Propriétaire · SAS Atelier Morel | part | W07 | U01 |
| `images-module-1d/images-module-25-E25.3-societe-revoquee.html` | J. Morel · Propriétaire · SAS Atelier Morel | part | W07 | U01 |
| `images-module-25/N25.11-ouverte-cadre-rouge.html` | Opérateur B · Opérateur | claude | W16 | U01 |
| `images-module-25/N25.11-page-interdite.html` | Opérateur B · Opérateur | claude | W16 | U01 |
| `images-module-1d/images-module-2b-A3-inscription-anti-robot-en-cours.html` | — | part | W53 | U02 |
| `images-module-1d/images-module-2c-VC7-membre-a-declarer.html` | Paul R. · Membre du cabinet | part | W18 | U02 |
| `images-module-1d/images-module-2d-VC7-membre-a-declarer.html` | Paul R. · Membre du cabinet | copie | W18 | U02 |
| `images-module-2c/VC7-membre-a-declarer.html` | Paul R. · Membre du cabinet | copie | W18 | U02 |
| `images-module-2d/VC7-membre-a-declarer.html` | Paul R. · Membre du cabinet | copie | W18 | U02 |
| `images-module-1c/images-module-2d-VC7-membre-a-declarer.html` | Paul R. · Membre du cabinet | copie | W18 | U02 |
| `images-module-2c/VC3-courrier-attente.html` | Claire D. · Propriétaire du cabinet | cabinet | W18, W08, W22 | U02 U16 |
| `images-module-2d/VC3-courrier-attente.html` | Claire D. · Propriétaire du cabinet | copie | W18, W08, W22 | U02 U16 |
| `images-module-2c/VC3-courrier-epuise.html` | Claire D. · Propriétaire du cabinet | cabinet | W18, W08, W22 | U02 U16 |
| `images-module-2d/VC3-courrier-epuise.html` | Claire D. · Propriétaire du cabinet | copie | W18, W08, W22 | U02 U16 |
| `images-module-2c/VC4-declarer.html` | Claire D. · Propriétaire du cabinet | cabinet | W18, W08, W22 | U02 U16 |
| `images-module-2d/VC4-declarer.html` | Claire D. · Propriétaire du cabinet | copie | W18, W08, W22 | U02 U16 |
| `images-module-2c/VC4-ordre-a-declarer.html` | Claire D. · Propriétaire du cabinet | cabinet | W18, W08, W22 | U02 U16 |
| `images-module-2d/VC4-ordre-a-declarer.html` | Claire D. · Propriétaire du cabinet | copie | W18, W08, W22 | U02 U16 |
| `images-module-2c/VC4-ordre-a-reverifier.html` | Claire D. · Propriétaire du cabinet | cabinet | W18, W08, W22 | U02 U16 |
| `images-module-2d/VC4-ordre-a-reverifier.html` | Claire D. · Propriétaire du cabinet | copie | W18, W08, W22 | U02 U16 |
| `images-module-2c/VC5-code-en-attente.html` | Claire D. · Propriétaire du cabinet | cabinet | W18, W08, W22 | U02 U16 |
| `images-module-2d/VC5-code-en-attente.html` | Claire D. · Propriétaire du cabinet | copie | W18, W08, W22 | U02 U16 |

### Lot U10 (35 pages)

| Page | Compte | Façon | Changements | Points |
|---|---|---|---|---|
| `images-module-2c/VC6-cabinet-suspendu.html` | Claire D. · Propriétaire du cabinet | cabinet | W64, W08, W22 | U02 U16 |
| `images-module-2d/VC6-cabinet-suspendu.html` | Claire D. · Propriétaire du cabinet | copie | W64, W08, W22 | U02 U16 |
| `images-module-2d/VC3-code-expire-bientot.html` | Claire D. · Propriétaire du cabinet | cabinet | W18, W08, W22 | U02 U16 |
| `images-module-2d/VC3-depot-de-pieces.html` | Claire D. · Propriétaire du cabinet | cabinet | W18, W08, W22 | U02 U16 |
| `images-module-2d/VC3-nouveau-courrier.html` | Claire D. · Propriétaire du cabinet | cabinet | W18, W08, W22 | U02 U16 |
| `images-module-2d/VC3-piece-deposee.html` | Claire D. · Propriétaire du cabinet | cabinet | W18, W08, W22 | U02 U16 |
| `images-module-06/F6.14-ma-caisse-fermee-automatiquement.html` | T. Girard · Vendeur · établissement Vincennes · Château | claude | W11 | U02 |
| `images-module-06/N6.10-compter-la-caisse-sans-ecart.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | W11 | U02 |
| `images-module-06/N6.10-compter-la-caisse.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | W11 | U02 |
| `images-module-06/N6.5-clotures-du-mois.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | W24 | U02 |
| `images-module-1d/images-module-06-E6.6-ma-caisse-especes-a-part.html` | T. Girard · Vendeur · établissement Vincennes · Château | part | W11 | U02 |
| `images-module-1d/images-module-06-E6.6-releves-compter-et-ecart.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | W11 | U02 |
| `images-module-1d/images-module-06-E6.6-releves-especes-a-part.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | W11 | U02 |
| `images-module-1d/images-module-06-E6.6-releves-lecture-seule.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | W11 | U02 |
| `images-module-07/N7.2-envois-lecture-seule.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | W25, W22 | U02 U16 |
| `images-module-07/N7.2-envois.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | W25, W22 | U02 U16 |
| `images-module-07/N7.3-modele-confirmation-d-acceptation.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | W26, W25 | U02 U05 |
| `images-module-07/N7.3-modele-envoi-d-un-avoir.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | W26, W25 | U02 U05 |
| `images-module-1d/images-module-07-E7.1-devis-colonne-envoi.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | W25 | U02 |
| `images-module-1d/images-module-07-E7.2-devis-noter-une-retractation.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | W25 | U02 |
| `images-module-1d/images-module-07-E7.2-devis-retractation-en-ligne-recue.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | W25 | U02 |
| `images-module-1d/images-module-07-E7.2-fiche-devis-accepte-retractation.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | W25 | U02 |
| `images-module-1d/images-module-07-E7.2-fiche-devis-retracte.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | W25 | U02 |
| `images-module-08/N8.10-attestations-d-assurance-expiree.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W27 | U02 |
| `images-module-08/N8.10-attestations-d-assurance.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W27 | U02 |
| `images-module-08/N8.10-deposer-une-attestation-fichier-refuse.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W27 | U02 |
| `images-module-08/N8.10-deposer-une-attestation.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W27 | U02 |
| `images-module-08/N8.10-etablissements-couverts.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W27 | U02 |
| `images-module-08/N8.4-chantier-caution-bancaire.html` | H. Perrin · Responsable de l’établissement Rennes · Rénovation | claude | W28 | U02 |
| `images-module-08/N8.6-retenues-a-encaisser-lecture-seule.html` | H. Perrin · Responsable de l’établissement Rennes · Rénovation | claude | W28, W29, W30 | U02 U07 |
| `images-module-08/N8.6-retenues-a-encaisser.html` | H. Perrin · Responsable de l’établissement Rennes · Rénovation | claude | W28, W29, W30 | U02 U07 |
| `images-module-09/N9.1-plateforme-en-attente-de-l-accord.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W24 | U02 |
| `images-module-09/N9.6-e-reporting-detail-de-la-periode.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W31 | U02 |
| `images-module-09/N9.6-e-reporting-paiements.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W31 | U02 |
| `images-module-09/N9.6-e-reporting-periode-en-retard.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W31 | U02 |

### Lot U11 (35 pages)

| Page | Compte | Façon | Changements | Points |
|---|---|---|---|---|
| `images-module-09/N9.6-e-reporting-periode-rejetee.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W31 | U02 |
| `images-module-09/N9.6-e-reporting-transactions.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W31 | U02 |
| `images-module-09/N9.6-rectifier-la-periode.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W31 | U02 |
| `images-module-1d/images-module-09-E9.1-e-reporting-lyon.html` | M. Joseph · Responsable de l’établissement Lyon · Les Halles | part | W31 | U02 |
| `images-module-1d/images-module-09-E9.1-e-reporting-montreuil-journees-transmises.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | W31 | U02 |
| `images-module-1d/images-module-09-E9.1-e-reporting-montreuil.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | W31 | U02 |
| `images-module-1d/images-module-09-E9.1-e-reporting-paiements.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | W31 | U02 |
| `images-module-1d/images-module-09-E9.10-comptes-autorisations-facture-electronique.html` | S. Haddad · Propriétaire · SAS Mobile Express | part | W47 | U02 |
| `images-module-1d/images-module-09-E9.12-etablissements-adresse-de-reception.html` | S. Haddad · Propriétaire · SAS Mobile Express | part | W43 | U02 |
| `images-module-1d/images-module-09-E9.12-etablissements-ceder-adresse-retiree.html` | S. Haddad · Propriétaire · SAS Mobile Express | part | W43 | U02 |
| `images-module-1d/images-module-09-E9.2-fiche-d-une-journee-marge-et-non-soumis.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | W31 | U02 |
| `images-module-1d/images-module-09-E9.2-fiche-d-une-journee.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | W31 | U02 |
| `images-module-1d/images-module-09-E9.3-fiche-facture-deposee.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | W48, W49, W31 | U02 U03 |
| `images-module-1d/images-module-09-E9.3-liste-des-factures-transmission.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | W31 | U02 |
| `images-module-1d/images-module-09-E9.4-fiche-d-une-cloture.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | W31, W50 | U02 U15 |
| `images-module-10/N10.5-banque-comptes-et-operations.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W32 | U02 |
| `images-module-10/N10.5-banque-sans-cabinet.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W32 | U02 |
| `images-module-10/N10.5-fichier-illisible.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W32 | U02 |
| `images-module-10/N10.5-importer-un-releve.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W32 | U02 |
| `images-module-10/N10.5-operations-ecartees.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W32 | U02 |
| `images-module-10/N10.5-partager-avec-mon-cabinet.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W32 | U02 |
| `images-module-10/N10.5-releve-deja-importe.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W32 | U02 |
| `images-module-1d/images-module-10-E10.3-a-faire-ca3-sans-majoration.html` | S. Haddad · Propriétaire · SAS Mobile Express | part | W51, W18 | U02 U03 |
| `images-module-1d/images-module-10-E10.3-a-faire-janvier.html` | S. Haddad · Propriétaire · SAS Mobile Express | part | W51, W18 | U02 U03 |
| `images-module-1d/images-module-10-E10.6-achats-et-depenses-charges.html` | S. Haddad · Propriétaire · SAS Mobile Express | part | W52 | U02 |
| `images-module-1d/images-module-10-E10.6-achats-et-depenses-sans-cabinet.html` | S. Haddad · Propriétaire · SAS Mobile Express | part | W52 | U02 |
| `images-module-11/N11.10-cloture-etapes.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W33 | U02 |
| `images-module-11/N11.10-mois-non-figes.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W33 | U02 |
| `images-module-11/N11.11-liasse-preparee.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W34 | U02 |
| `images-module-13/N13.1-fiche-membre-suspendu.html` | Claire D. · Propriétaire du cabinet | cabinet | W35 | U02 |
| `images-module-13/R13.1-accueil-cabinet-non-actif.html` | Claire D. · Propriétaire du cabinet | cabinet | W18 | U02 |
| `images-module-1d/images-module-13-R13.1-accueil-cabinet-non-actif.html` | Claire D. · Propriétaire du cabinet | copie | W18 | U02 |
| `images-module-13/R13.1-accueil-sans-dossier.html` | Claire D. · Propriétaire du cabinet | cabinet | W18 | U02 |
| `images-module-1d/images-module-13-R13.1-accueil-sans-dossier.html` | Claire D. · Propriétaire du cabinet | copie | W18 | U02 |
| `images-module-1d/images-module-13-E13.2-ajouter-une-personne.html` | J. Masson · Propriétaire · SARL Troc Multimédia | part | W47 | U02 |

### Lot U12 (35 pages)

| Page | Compte | Façon | Changements | Points |
|---|---|---|---|---|
| `images-module-1d/images-module-13-E13.2-cabinet-comptable-cabinet-lie-verifie.html` | N. Lebrun · Propriétaire · SAS Lebrun Mobile | part | W43 | U02 |
| `images-module-1d/images-module-13-E13.2-cabinet-comptable-expert-comptable-declare.html` | J. Masson · Propriétaire · SARL Troc Multimédia | part | W47 | U02 |
| `images-module-15/N15.2-nouvelle-demande-plusieurs-pieces.html` | Claire D. · Propriétaire du cabinet | cabinet | W36 | U02 |
| `images-module-15/N15.2-nouvelle-demande-refus.html` | Claire D. · Propriétaire du cabinet | cabinet | W36 | U02 |
| `images-module-15/N15.2-nouvelle-demande.html` | Claire D. · Propriétaire du cabinet | cabinet | W36 | U02 |
| `images-module-15/R15.1-annuler-une-demande.html` | Claire D. · Propriétaire du cabinet | cabinet | W36 | U02 |
| `images-module-15/R15.1-echanges-consultation.html` | Marc L. · Membre du cabinet | cabinet | W36 | U02 |
| `images-module-15/R15.1-echanges-du-dossier.html` | Claire D. · Propriétaire du cabinet | cabinet | W36 | U02 |
| `images-module-15/R15.1-echanges-gestionnaire-de-paie.html` | Sarah V. · Membre du cabinet | cabinet | W36 | U02 |
| `images-module-15/R15.1-echanges-sans-paie.html` | Paul R. · Membre du cabinet | cabinet | W36 | U02 |
| `images-module-15/R15.1-joindre-des-fichiers.html` | Claire D. · Propriétaire du cabinet | cabinet | W36 | U02 |
| `images-module-15/R15.1-nouveau-fil.html` | Claire D. · Propriétaire du cabinet | cabinet | W36 | U02 |
| `images-module-15/R15.1-passer-en-paie.html` | Claire D. · Propriétaire du cabinet | cabinet | W36 | U02 |
| `images-module-15/R15.1-redemander.html` | Claire D. · Propriétaire du cabinet | cabinet | W36 | U02 |
| `images-module-16/F16.17-cloture-compte-4711-et-etats.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W33 | U02 |
| `images-module-17/N17.1-cloture-etape-4-revision-visee.html` | Claire D. · Propriétaire du cabinet | cabinet | W18 | U02 |
| `images-module-17/N17.2-liasse-deposee-et-notee.html` | Claire D. · Propriétaire du cabinet | cabinet | W37 | U02 |
| `images-module-17/N17.2-liasse-preparee.html` | Paul R. · Membre du cabinet | cabinet | W18 | U02 |
| `images-module-17/R17.1-tva-collaboratrice-prepare-sans-valider.html` | Inès B. · Membre du cabinet | cabinet | W38 | U02 |
| `images-module-17/R17.1-tva-dossier-non-lie.html` | Claire D. · Propriétaire du cabinet | cabinet | W39, W08 | U02 U16 |
| `images-module-17/R17.1-tva-noter-le-depot.html` | Claire D. · Propriétaire du cabinet | cabinet | W39, W08 | U02 U16 |
| `images-module-17/R17.1-tva-preparee.html` | Paul R. · Membre du cabinet | cabinet | W38 | U02 |
| `images-module-26b/F14.11a-R17.1-tva-preparee.html` | Paul R. · Membre du cabinet | copie | W38 | U02 |
| `images-module-17/R17.1-tva-rectificative-a-la-baisse.html` | Paul R. · Membre du cabinet | cabinet | W40 | U02 |
| `images-module-17/R17.1-tva-rectificative-apres-la-date-limite.html` | Paul R. · Membre du cabinet | cabinet | W40 | U02 |
| `images-module-17/R17.1-tva-rejetee-apres-l-echeance.html` | Paul R. · Membre du cabinet | cabinet | W41 | U02 |
| `images-module-17/R17.1-tva-rejetee.html` | Paul R. · Membre du cabinet | cabinet | W41 | U02 |
| `images-module-17/R17.1-tva-sans-chef-de-mission.html` | Claire D. · Propriétaire du cabinet | cabinet | W38 | U02 |
| `images-module-17/R17.1-tva-sans-signataire.html` | Paul R. · Membre du cabinet | cabinet | W38 | U02 |
| `images-module-17/R17.2-controles.html` | Paul R. · Membre du cabinet | cabinet | W18, W42 | U02 |
| `images-module-17/R17.5-echeancier-chef-de-mission.html` | Paul R. · Membre du cabinet | cabinet | W18 | U02 |
| `images-module-26b/F26.22-R17.5-echeancier-chef-de-mission.html` | Paul R. · Membre du cabinet | copie | W18 | U02 |
| `images-module-17/R17.5-echeancier-gestionnaire-de-paie.html` | Sarah V. · Membre du cabinet | cabinet | W18 | U02 |
| `images-module-17/R17.5-echeancier-juriste.html` | Marc L. · Membre du cabinet | cabinet | W18 | U02 |
| `images-module-18/R18.1-conseil-et-is-dispense-du-4e-acompte.html` | Paul R. · Membre du cabinet | cabinet | W24 | U02 |

### Lot U13 (35 pages)

| Page | Compte | Façon | Changements | Points |
|---|---|---|---|---|
| `images-module-18/R18.1-conseil-et-is-dossier-non-lie.html` | Claire D. · Propriétaire du cabinet | cabinet | W24 | U02 |
| `images-module-18/R18.1-conseil-et-is-estimation-preparee.html` | Paul R. · Membre du cabinet | cabinet | W24 | U02 |
| `images-module-18/R18.1-conseil-et-is-hotel-des-tilleuls-collaboratrice.html` | Inès B. · Membre du cabinet | cabinet | W24 | U02 |
| `images-module-18/R18.1-conseil-et-is-taux-normal-conditions-non-cochees.html` | Paul R. · Membre du cabinet | cabinet | W24 | U02 |
| `images-module-18/R18.1-onglets-societe-suspendue.html` | Paul R. · Membre du cabinet | cabinet | W24 | U02 |
| `images-module-19/C19.12-documents-de-la-cession-deux-documents.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W43 | U02 |
| `images-module-1d/images-module-19-C19.12-documents-de-la-cession-deux-documents.html` | S. Haddad · Propriétaire · SAS Mobile Express | copie | W43 | U02 |
| `images-module-19/F19.1-ceder-etablissement-champs.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W43 | U02 |
| `images-module-1d/images-module-19-F19.1-ceder-etablissement-champs.html` | S. Haddad · Propriétaire · SAS Mobile Express | copie | W43 | U02 |
| `images-module-19/N19.1-comptages-et-casses-lecture-seule.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | W44, W45 | U02 U14 |
| `images-module-19/N19.1-comptages-et-casses-sans-valeur.html` | R. Diallo · Vendeur · établissement Montreuil · Croix-de-Chavaux | claude | W44, W45 | U02 U14 |
| `images-module-19/N19.1-comptages-et-casses.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | W44, W45, W46 | U02 U14 |
| `images-module-19/N19.10-documents-de-la-cession-en-cours.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W43 | U02 |
| `images-module-1d/images-module-19-N19.10-documents-de-la-cession-en-cours.html` | S. Haddad · Propriétaire · SAS Mobile Express | copie | W43 | U02 |
| `images-module-19/N19.10-documents-de-la-cession-sans-stock.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W43 | U02 |
| `images-module-1d/images-module-19-N19.10-documents-de-la-cession-sans-stock.html` | S. Haddad · Propriétaire · SAS Mobile Express | copie | W43 | U02 |
| `images-module-19/N19.10-documents-de-la-cession.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W43 | U02 |
| `images-module-1d/images-module-19-N19.10-documents-de-la-cession.html` | S. Haddad · Propriétaire · SAS Mobile Express | copie | W43 | U02 |
| `images-module-1d/images-module-19-E19.10-carte-cedee.html` | S. Haddad · Propriétaire · SAS Mobile Express | part | W43 | U02 |
| `images-module-1d/images-module-19-E19.10-carte-cession-en-cours.html` | S. Haddad · Propriétaire · SAS Mobile Express | part | W43 | U02 |
| `images-module-1d/images-module-19-E19.9-ceder-dernier-etablissement.html` | S. Haddad · Propriétaire · SAS Mobile Express | part | W43 | U02 |
| `images-module-1d/images-module-19-E19.9-ceder-etablissement.html` | S. Haddad · Propriétaire · SAS Mobile Express | part | W43 | U02 |
| `images-module-20/F20.1-R15.1-joindre-des-fichiers-trop-lourd.html` | Claire D. · Propriétaire du cabinet | cabinet | W36 | U02 |
| `images-module-1d/images-module-21-E21.2-101-comptes-colonne-paie-administrateur-d-une-selection.html` | S. Haddad · Propriétaire · SAS Mobile Express | part | W47 | U02 |
| `images-module-1d/images-module-21-E21.2-101-comptes-colonne-paie.html` | S. Haddad · Propriétaire · SAS Mobile Express | part | W47 | U02 |
| `images-module-21/F21.1-206-livre-de-police-completer-la-piece-d-identite.html` | Claire D. · Expert-comptable associée | cabinet | W54, W55, W56 | U02 U06 U12 |
| `images-module-21/N21.1-donnees-personnelles-demandes-refusees.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W57 | U02 |
| `images-module-21/N21.1-donnees-personnelles-demandes.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W57 | U02 |
| `images-module-21/N21.1-donnees-personnelles-societe-en-lecture-seule.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W57 | U02 |
| `images-module-21/N21.2-noter-une-demande-aucune-nature.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W57 | U02 |
| `images-module-21/N21.2-noter-une-demande-reception-a-venir.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W57 | U02 |
| `images-module-21/N21.2-noter-une-demande-reception-le-31-janvier-2028.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W57 | U02 |
| `images-module-21/N21.2-noter-une-demande-remplie.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W57 | U02 |
| `images-module-21/N21.2-noter-une-demande-transmise-par-piliqi.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W57 | U02 |
| `images-module-21/N21.2-noter-une-demande-vide.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W57 | U02 |

### Lot U14 (35 pages)

| Page | Compte | Façon | Changements | Points |
|---|---|---|---|---|
| `images-module-21/N21.3-demande-refusee.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W57 | U02 |
| `images-module-1d/images-module-24-E24.5-etablissements-compte-ce-mois.html` | C. Ferrand · Propriétaire · SAS Maison Ferrand | part | W43 | U02 |
| `images-module-1d/images-module-24-E24.5-fermer-un-etablissement-fenetre.html` | C. Ferrand · Propriétaire · SAS Maison Ferrand | part | W43 | U02 |
| `images-module-1d/images-module-24-E24.5-rouvrir-un-etablissement-fenetre.html` | C. Ferrand · Propriétaire · SAS Maison Ferrand | part | W43 | U02 |
| `images-module-24/N24.1-abonnement-en-retard.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W09, W08, W274 | U02 U16 U17 |
| `images-module-24/N24.2-factures-de-piliqi-avec-factures-avoir-et-reste-du.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W09, W08 | U02 U16 |
| `images-module-24/N24.3-regler-maintenant-choix.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W09, W08, W274 | U02 U16 U17 |
| `images-module-24/N24.3-regler-maintenant-rien-a-payer.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W09, W08, W274 | U02 U16 U17 |
| `images-module-24/N24.3-regler-maintenant-virement.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W09, W08, W274 | U02 U16 U17 |
| `images-module-24/N24.6-avoir-de-piliqi.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W09, W08, W274 | U02 U16 U17 |
| `images-module-24/N24.6-facture-de-piliqi-deux-territoires.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W09, W08, W274 | U02 U16 U17 |
| `images-module-1d/images-module-25-E25.7-etablissements-suspendu-par-l-editeur.html` | C. Ferrand · Propriétaire · SAS Maison Ferrand | part | W43 | U02 |
| `images-module-25/N25.11-etat-ouverte.html` | Opérateur A · Administrateur de l’éditeur | claude | W11 | U02 |
| `images-module-25/N25.11-ouvertures-liste.html` | Opérateur A · Administrateur de l’éditeur | claude | W11, W58 | U02 U04 |
| `images-module-25/N25.14-operateurs-liste.html` | Opérateur A · Administrateur de l’éditeur | claude | W59 | U02 |
| `images-module-25/N25.16-facture-de-piliqi.html` | Opérateur A · Administrateur de l’éditeur | claude | W09 | U02 |
| `images-module-25/N25.16-vue-du-mois.html` | Opérateur A · Administrateur de l’éditeur | claude | W09 | U02 |
| `images-module-25/N25.17-demandes-liste.html` | Opérateur A · Administrateur de l’éditeur | claude | W60 | U02 |
| `images-module-25/N25.17-violation-fiche.html` | Opérateur A · Administrateur de l’éditeur | claude | W61 | U02 |
| `images-module-25/N25.17-violations-registre.html` | Opérateur A · Administrateur de l’éditeur | claude | W61 | U02 |
| `images-module-25/N25.19-assistance-en-cours.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W62, W08 | U02 U16 |
| `images-module-25/N25.4-fiche-societe-validee-etablissements.html` | Opérateur A · Administrateur de l’éditeur | claude | W43 | U02 |
| `images-module-25/N25.9-recuperation-refusee.html` | Opérateur A · Administrateur de l’éditeur | claude | W57 | U02 |
| `images-module-1d/images-module-26-E26.5-liste-releves-telephone.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | W11 | U02 |
| `images-module-26/N26.8-maintenances-en-cours.html` | Opérateur A · Administrateur de l’éditeur | claude | W24, W63 | U02 |
| `images-module-26/N26.8-maintenances-terminee.html` | Opérateur A · Administrateur de l’éditeur | claude | W63 | U02 |
| `images-module-1d/images-remises-p1-p2-A-etablissements.html` | C. Ferrand · Propriétaire · SAS Maison Ferrand | part | W91, W92 | U03 U06 |
| `images-module-03/E3.5-menu-du-cabinet-version-des-regles.html` | Claire D. · Propriétaire du cabinet | cabinet | W65, W08, W22 | U03 U16 |
| `images-module-1d/images-module-03-E3.5-menu-de-la-societe-version-des-regles.html` | N. Lebrun · Propriétaire · SAS Lebrun Mobile | part | W81 | U03 |
| `images-module-1d/images-module-03-E3.8-a-faire-franchise-documents-et-versions.html` | N. Lebrun · Propriétaire · SAS Lebrun Mobile | part | W81 | U03 |
| `images-module-1d/images-module-03-E3.8-a-faire-regimes-et-exercice.html` | N. Lebrun · Propriétaire · SAS Lebrun Mobile | part | W81 | U03 |
| `images-module-05/N5.8-etat-du-stock-societe.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W66, W67, W68 | U03 |
| `images-module-05/N5.9-achats-a-verifier-cest-verifie.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W51 | U03 |
| `images-module-05/N5.9-achats-a-verifier-liste.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W51 | U03 |
| `images-module-05/N5.9-carte-achats-a-verifier.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W51 | U03 |

### Lot U15 (35 pages)

| Page | Compte | Façon | Changements | Points |
|---|---|---|---|---|
| `images-module-1d/images-module-05-E5.14-stock-et-occasions-valeur-du-stock.html` | S. Haddad · Propriétaire · SAS Mobile Express | part | W66, W67, W68 | U03 |
| `images-module-1d/images-module-07-E7.9-tableau-de-bord-de-la-societe-a-faire.html` | S. Haddad · Propriétaire · SAS Mobile Express | part | W51 | U03 |
| `images-module-09-exemples/X9.1-facture-recue-loyer.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W69, W70 | U03 |
| `images-module-1d/images-module-09-exemples-X9.1-facture-recue-loyer.html` | S. Haddad · Propriétaire · SAS Mobile Express | copie | W69, W70 | U03 |
| `images-module-09-exemples/X9.10-facture-recue-cadeaux.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W69, W70 | U03 |
| `images-module-1d/images-module-09-exemples-X9.10-facture-recue-cadeaux.html` | S. Haddad · Propriétaire · SAS Mobile Express | copie | W69, W70 | U03 |
| `images-module-09-exemples/X9.2-facture-recue-electricite-en-litige.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W69, W71, W70 | U03 |
| `images-module-1d/images-module-09-exemples-X9.2-facture-recue-electricite-en-litige.html` | S. Haddad · Propriétaire · SAS Mobile Express | copie | W69, W71, W70 | U03 |
| `images-module-09-exemples/X9.2-facture-recue-electricite.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W69, W70 | U03 |
| `images-module-1d/images-module-09-exemples-X9.2-facture-recue-electricite.html` | S. Haddad · Propriétaire · SAS Mobile Express | copie | W69, W70 | U03 |
| `images-module-09-exemples/X9.3-facture-recue-telephone.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W69, W70 | U03 |
| `images-module-1d/images-module-09-exemples-X9.3-facture-recue-telephone.html` | S. Haddad · Propriétaire · SAS Mobile Express | copie | W69, W70 | U03 |
| `images-module-09-exemples/X9.4-facture-recue-honoraires.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W69, W70 | U03 |
| `images-module-1d/images-module-09-exemples-X9.4-facture-recue-honoraires.html` | S. Haddad · Propriétaire · SAS Mobile Express | copie | W69, W70 | U03 |
| `images-module-09-exemples/X9.5-facture-recue-gazole.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W69, W70 | U03 |
| `images-module-1d/images-module-09-exemples-X9.5-facture-recue-gazole.html` | S. Haddad · Propriétaire · SAS Mobile Express | copie | W69, W70 | U03 |
| `images-module-09-exemples/X9.6-facture-recue-hotel.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W69, W70 | U03 |
| `images-module-1d/images-module-09-exemples-X9.6-facture-recue-hotel.html` | S. Haddad · Propriétaire · SAS Mobile Express | copie | W69, W70 | U03 |
| `images-module-09-exemples/X9.7-facture-recue-fournitures-doublon.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W69, W70, W72 | U03 |
| `images-module-1d/images-module-09-exemples-X9.7-facture-recue-fournitures-doublon.html` | S. Haddad · Propriétaire · SAS Mobile Express | copie | W69, W70, W72 | U03 |
| `images-module-09-exemples/X9.7-facture-recue-fournitures.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W69, W70, W73 | U03 |
| `images-module-1d/images-module-09-exemples-X9.7-facture-recue-fournitures.html` | S. Haddad · Propriétaire · SAS Mobile Express | copie | W69, W70, W73 | U03 |
| `images-module-09-exemples/X9.7-refuser-doublon.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W69, W70 | U03 |
| `images-module-1d/images-module-09-exemples-X9.7-refuser-doublon.html` | S. Haddad · Propriétaire · SAS Mobile Express | copie | W69, W70 | U03 |
| `images-module-09-exemples/X9.8-facture-recue-sous-traitance.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W69, W70 | U03 |
| `images-module-1d/images-module-09-exemples-X9.8-facture-recue-sous-traitance.html` | S. Haddad · Propriétaire · SAS Mobile Express | copie | W69, W70 | U03 |
| `images-module-09-exemples/X9.9-facture-recue-transport.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W69, W70 | U03 |
| `images-module-1d/images-module-09-exemples-X9.9-facture-recue-transport.html` | S. Haddad · Propriétaire · SAS Mobile Express | copie | W69, W70 | U03 |
| `images-module-09/C9.1-annuler-et-refaire-fenetre.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | W49, W74 | U03 |
| `images-module-09/C9.1-facture-refusee-annuler-et-refaire.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | W48, W49, W75 | U03 |
| `images-module-09/E9.3-fiche-facture-refusee-par-le-client.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | copie | W48, W49, W75 | U03 |
| `images-module-09/C9.1-facture-rejetee-annuler-et-refaire.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | W49, W74 | U03 |
| `images-module-09/E9.3-fiche-facture-rejetee.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | copie | W49, W74 | U03 |
| `images-module-09/N9.7-redeposer-code-de-routage-vide.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | W49, W75 | U03 |
| `images-module-09/N9.7-redeposer-la-facture-rejetee.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | W49, W75 | U03 |

### Lot U16 (34 pages)

| Page | Compte | Façon | Changements | Points |
|---|---|---|---|---|
| `images-module-09/N9.7-retransmettre-la-facture-refusee.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | W48, W49, W75 | U03 |
| `images-module-1d/images-module-09-E9.3-fiche-facture-non-transmise-incident.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | W49, W82, W83 | U03 |
| `images-module-1d/images-module-09-E9.3-fiche-facture-refusee-erreur-de-routage.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | W48, W49, W75 | U03 |
| `images-module-1d/images-module-09-E9.3-fiche-facture-refusee-par-la-conversion.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | W49, W75 | U03 |
| `images-module-1d/images-module-09-E9.8-a-faire-de-la-societe-non-connectee.html` | S. Haddad · Propriétaire · SAS Mobile Express | part | W51 | U03 |
| `images-module-1d/images-module-09-E9.8-a-faire-de-la-societe.html` | S. Haddad · Propriétaire · SAS Mobile Express | part | W51 | U03 |
| `images-module-1d/images-module-09-N9.4-contester-la-facture.html` | S. Haddad · Propriétaire · SAS Mobile Express | part | W69, W70 | U03 |
| `images-module-1d/images-module-09-N9.4-facture-recue-a-traiter.html` | S. Haddad · Propriétaire · SAS Mobile Express | part | W69, W70 | U03 |
| `images-module-1d/images-module-09-N9.4-facture-recue-achat-valide.html` | S. Haddad · Propriétaire · SAS Mobile Express | part | W69, W70, W84 | U03 |
| `images-module-1d/images-module-09-N9.4-facture-recue-charge.html` | S. Haddad · Propriétaire · SAS Mobile Express | part | W69, W70 | U03 |
| `images-module-1d/images-module-09-N9.4-facture-recue-en-litige.html` | S. Haddad · Propriétaire · SAS Mobile Express | part | W69, W70, W85 | U03 |
| `images-module-1d/images-module-09-N9.4-facture-recue-importee.html` | S. Haddad · Propriétaire · SAS Mobile Express | part | W69, W70, W84 | U03 |
| `images-module-1d/images-module-09-N9.4-facture-recue-refusee.html` | S. Haddad · Propriétaire · SAS Mobile Express | part | W69, W70, W72 | U03 |
| `images-module-1d/images-module-09-N9.4-refuser-la-facture.html` | S. Haddad · Propriétaire · SAS Mobile Express | part | W69, W70 | U03 |
| `images-module-1d/images-module-09-N9.4-refuser-sans-motif.html` | S. Haddad · Propriétaire · SAS Mobile Express | part | W69, W70 | U03 |
| `images-module-1d/images-module-10-E10.3-a-faire-ca3-non-deposee.html` | S. Haddad · Propriétaire · SAS Mobile Express | part | W51 | U03 |
| `images-module-11/F11.4-graphiques-et-tva-d-un-administrateur.html` | A. Morel · Administrateur · SAS Mobile Express | claude | W76 | U03 |
| `images-module-1d/images-module-11-F11.4-graphiques-et-tva-d-un-administrateur.html` | A. Morel · Administrateur · SAS Mobile Express | copie | W76 | U03 |
| `images-module-1c/images-module-11-F11.4-graphiques-et-tva-d-un-administrateur.html` | A. Morel · Administrateur · SAS Mobile Express | copie | W76 | U03 |
| `images-module-11/F11.5-valeur-negative-des-graphiques.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W51 | U03 |
| `images-module-11/F11.6-achats-ht-du-mois.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W51 | U03 |
| `images-module-1d/images-module-11-E11.5-accueil-de-la-societe-fin-d-annee.html` | S. Haddad · Propriétaire · SAS Mobile Express | part | W51 | U03 |
| `images-module-1d/images-module-11-E11.5-accueil-de-la-societe.html` | S. Haddad · Propriétaire · SAS Mobile Express | part | W51 | U03 |
| `images-module-12/F12.10-registre.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W77, W78 | U03 |
| `images-module-12/F12.11-registre.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W79, W80 | U03 |
| `images-module-12/F12.14-menu-societe.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W66, W67, W68 | U03 |
| `images-module-1d/images-module-12-E12.3-registre-des-objets.html` | S. Haddad · Propriétaire · SAS Mobile Express | part | W86 | U03 |
| `images-module-1d/images-module-12-E12.6-a-faire-demenagement.html` | S. Haddad · Propriétaire · SAS Mobile Express | part | W51 | U03 |
| `images-module-1d/images-module-15-E15.7-075-administrateur.html` | L. Fontaine · Administrateur, tous les établissements · SAS Mobile Express | part | W51 | U03 |
| `images-module-1d/images-module-15-E15.7-075-mon-expert-comptable.html` | J. Masson · Propriétaire · SARL Troc Multimédia | part | W81 | U03 |
| `images-module-1d/images-module-19-E19.12-etat-du-stock-societe.html` | S. Haddad · Propriétaire · SAS Mobile Express | part | W66, W67, W68 | U03 |
| `images-module-1d/images-module-19-E19.5-a-faire-comptable-don.html` | S. Haddad · Propriétaire · SAS Mobile Express | part | W51 | U03 |
| `images-module-1d/images-module-19-E19.8-stock-et-occasions-societe.html` | S. Haddad · Propriétaire · SAS Mobile Express | part | W66, W67, W68 | U03 |
| `images-module-1d/images-module-20-E20.8-facture-recue-compte-de-paiement.html` | S. Haddad · Propriétaire · SAS Mobile Express | part | W69, W87 | U03 |

### Lot U17 (35 pages)

| Page | Compte | Façon | Changements | Points |
|---|---|---|---|---|
| `images-module-20/F20.5-N9.4-facture-recue-a-traiter-document-lu.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W69, W87 | U03 |
| `images-module-1d/images-module-20-F20.5-N9.4-facture-recue-a-traiter-document-lu.html` | S. Haddad · Propriétaire · SAS Mobile Express | copie | W69, W87 | U03 |
| `images-module-20/N20.4-aucun-compte-a-verifier.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W51 | U03 |
| `images-module-20/N20.4-carte-comptes-bancaires-a-verifier-administrateur.html` | A. Bernard · Administrateur · SAS Mobile Express | claude | W51 | U03 |
| `images-module-1d/images-module-20-N20.4-carte-comptes-bancaires-a-verifier-administrateur.html` | A. Bernard · Administrateur · SAS Mobile Express | copie | W51 | U03 |
| `images-module-20/N20.4-carte-comptes-bancaires-a-verifier-proprietaire.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W51 | U03 |
| `images-module-1d/images-module-21-E21.1-075-tableau-de-bord-a-faire-donnees-personnelles.html` | S. Haddad · Propriétaire · SAS Mobile Express | part | W51 | U03 |
| `images-module-22/F21b.4-stock-et-occasions-phrase-du-cabinet.html` | N. Lebrun · Propriétaire · SAS Lebrun Mobile | claude | W93, W94 | U03 |
| `images-module-1d/images-module-23-E23.10-menu-societe-integrations.html` | S. Haddad · Propriétaire · SAS Mobile Express | part | W51, W22, W88 | U03 U16 U17 |
| `images-module-1d/images-module-23-E23.9-a-faire-societe.html` | S. Haddad · Propriétaire · SAS Mobile Express | part | W51, W89, W90, W88, W276 | U03 U17 |
| `images-module-1d/images-module-24-E24.4-menu-societe-abonnement.html` | S. Haddad · Propriétaire · SAS Mobile Express | part | W51, W08, W22 | U03 U16 |
| `images-module-24/N24.8-changement-de-prix.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W51, W89, W90, W276 | U03 U17 |
| `images-module-24/N24.8-prelevement-rejete.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W51, W89, W90, W276 | U03 U17 |
| `images-module-24/N24.8-sans-moyen.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W51, W89, W90, W276 | U03 U17 |
| `images-module-24/N24.8-suspension-annoncee.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W51, W89, W90, W276 | U03 U17 |
| `images-module-1d/images-module-26-E26.2-menu-du-compte-societe-informations-legales.html` | S. Haddad · Propriétaire · SAS Mobile Express | part | W51 | U03 |
| `images-module-1d/images-module-26-E26.2-menu-du-compte-societe-ouvert.html` | S. Haddad · Propriétaire · SAS Mobile Express | part | W51 | U03 |
| `images-module-26/F26.17-tableau-de-bord-societe-ma-demonstration.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W51 | U03 |
| `images-module-26/N26.2-maintenance-bandeau-societe.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W51 | U03 |
| `images-module-26/N26.3-trop-de-demandes-societe.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W51 | U03 |
| `images-module-26/N26.4-connexion-societe-perdue.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W51 | U03 |
| `images-module-26/N26.5-carte-de-notification-societe-une-carte.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W51 | U03 |
| `images-module-26/N26.6-impression-liste-des-factures.html` | — | claude | W95, W96 | U03 |
| `images-module-10/N10.4-deposer-une-note.html` | N. Roux · Vendeur de l’établissement Montreuil · Croix-de-Chavaux | claude | W97 | U04 |
| `images-module-10/N10.4-lecture-seule.html` | N. Roux · Vendeur de l’établissement Montreuil · Croix-de-Chavaux | claude | W97 | U04 |
| `images-module-10/N10.4-mes-notes-de-frais.html` | N. Roux · Vendeur de l’établissement Montreuil · Croix-de-Chavaux | claude | W97 | U04 |
| `images-module-10/N10.4-piece-deja-deposee.html` | N. Roux · Vendeur de l’établissement Montreuil · Croix-de-Chavaux | claude | W97 | U04 |
| `images-module-10/N10.4-remplacer-la-piece.html` | N. Roux · Vendeur de l’établissement Montreuil · Croix-de-Chavaux | claude | W97 | U04 |
| `images-module-20/F20.6-N10.4-piece-deja-deposee-message.html` | N. Roux · Vendeur de l’établissement Montreuil · Croix-de-Chavaux | claude | W97 | U04 |
| `images-module-20/F20.6-N10.4-remplacer-la-piece-ancienne-gardee.html` | N. Roux · Vendeur de l’établissement Montreuil · Croix-de-Chavaux | claude | W97 | U04 |
| `images-module-25/N25.11-etat-expiree.html` | Opérateur A · Administrateur de l’éditeur | claude | W58, W98 | U04 |
| `images-module-25/N25.19-assistance-echue.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W58, W99, W08 | U04 U16 |
| `images-module-25/N25.4-fiche-societe-validee-ouvertures.html` | Opérateur A · Administrateur de l’éditeur | claude | W58 | U04 |
| `images-module-04/F4.6-fournisseurs-bouton-selon-l-autorisation.html` | L. Robin · Observateur · établissement Nantes · Talensac | claude | W100 | U05 |
| `images-module-07/N7.1-lien-devis-accepte.html` | — | claude | W26 | U05 |

### Lot U18 (35 pages)

| Page | Compte | Façon | Changements | Points |
|---|---|---|---|---|
| `images-module-07/N7.1-lien-devis-email-en-echec.html` | — | claude | W26 | U05 |
| `images-module-07/N7.1-lien-devis-expire.html` | — | claude | W26 | U05 |
| `images-module-07/N7.1-lien-devis-particulier.html` | — | claude | W26 | U05 |
| `images-module-07/N7.1-lien-devis-professionnel.html` | — | claude | W26 | U05 |
| `images-module-07/N7.1-lien-devis-recapitulatif.html` | — | claude | W26 | U05 |
| `images-module-07/N7.1-lien-devis-refuse.html` | — | claude | W26 | U05 |
| `images-module-07/N7.1-lien-devis-remplace-par-un-envoi.html` | — | claude | W26 | U05 |
| `images-module-07/N7.1-lien-devis-reponse-incomplete.html` | — | claude | W26 | U05 |
| `images-module-07/N7.1-lien-devis-retire.html` | — | claude | W26 | U05 |
| `images-module-07/N7.1-lien-devis-societe-suspendue.html` | — | claude | W26 | U05 |
| `images-module-07/N7.1-pdf-des-la-premiere-visite.html` | — | claude | W26 | U05 |
| `images-module-07/N7.1-retractation-adresse-invalide.html` | — | claude | W26 | U05 |
| `images-module-07/N7.1-retractation-delai-passe.html` | — | claude | W26 | U05 |
| `images-module-07/N7.1-retractation-en-ligne.html` | — | claude | W26 | U05 |
| `images-module-07/N7.1-retractation-formulaire.html` | — | claude | W26 | U05 |
| `images-module-07/N7.1-retractation-pas-de-droit.html` | — | claude | W26 | U05 |
| `images-module-07/N7.1-retractation-recue.html` | — | claude | W26 | U05 |
| `images-module-07/N7.1-retractation-societe-suspendue.html` | — | claude | W26 | U05 |
| `images-module-07/N7.3-modele-envoi-d-un-devis.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | W26 | U05 |
| `images-module-07/N7.3-modele-envoi-d-une-facture.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | W26 | U05 |
| `images-module-07/N7.3-modele-rappel-d-un-devis.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | W26 | U05 |
| `images-module-07/N7.3-modele-relance-cheque-rejete.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | W26 | U05 |
| `images-module-07/N7.3-modele-relance-particulier.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | W26, W101 | U05 U08 |
| `images-module-09-exemples/X9.4-charge-honoraires.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W102 | U05 |
| `images-module-17/N17.6-lettre-de-mission-modele-et-rubriques.html` | Claire D. · Propriétaire du cabinet | cabinet | W103 | U05 |
| `images-module-17/N17.6-lettre-de-mission-signer-pour-le-cabinet.html` | Claire D. · Propriétaire du cabinet | cabinet | W103 | U05 |
| `images-module-18/F18.6-N17.6-lettre-de-mission-signer-pour-le-cabinet.html` | Claire D. · Propriétaire du cabinet | cabinet | W103 | U05 |
| `images-module-1d/images-module-23-E23.2-modele-envoi-payer-en-ligne.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | W26, W104, W88 | U05 U17 |
| `images-module-1d/images-module-23-E23.2-modele-relance-payer-en-ligne.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | W26, W101, W104, W88 | U05 U08 U17 |
| `images-module-1d/images-module-26-E26.5-liste-fournisseurs-telephone.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | W105 | U05 |
| `images-module-13/R13.3-dossiers-proprietaire.html` | Claire D. · Propriétaire du cabinet | cabinet | W106 | U06 |
| `images-module-26b/F26.22-R13.3-dossiers-proprietaire.html` | Claire D. · Propriétaire du cabinet | copie | W106 | U06 |
| `images-module-21/F21.1-198-livre-de-police-completer-la-piece-d-identite.html` | Claire D. · Expert-comptable associée | cabinet | W54, W56 | U06 U12 |
| `images-module-21/F21.1-202-livre-de-police-completer-la-piece-d-identite.html` | Claire D. · Expert-comptable associée | cabinet | W54, W56 | U06 U12 |
| `images-module-24/R24.1-dossiers-invitations-envoyees-qui-paie.html` | Claire D. · Propriétaire du cabinet | cabinet | W107 | U06 |

### Lot U19 (35 pages)

| Page | Compte | Façon | Changements | Points |
|---|---|---|---|---|
| `images-module-08/N8.3-chantiers-lecture-seule.html` | H. Perrin · Responsable de l’établissement Rennes · Rénovation | claude | W108, W109, W110 | U07 |
| `images-module-08/N8.3-chantiers-receptionnes.html` | H. Perrin · Responsable de l’établissement Rennes · Rénovation | claude | W111, W112, W113 | U07 |
| `images-module-08/N8.3-chantiers-sans-attestation.html` | H. Perrin · Responsable de l’établissement Rennes · Rénovation | claude | W108, W109, W110 | U07 |
| `images-module-08/N8.3-chantiers.html` | H. Perrin · Responsable de l’établissement Rennes · Rénovation | claude | W108, W109, W110 | U07 |
| `images-module-08/N8.4-chantier-consignation.html` | H. Perrin · Responsable de l’établissement Rennes · Rénovation | claude | W114, W115, W116 | U07 |
| `images-module-08/N8.4-chantier-lecture-seule.html` | H. Perrin · Responsable de l’établissement Rennes · Rénovation | claude | W117, W118, W119 | U07 |
| `images-module-08/N8.4-chantier-noter-une-opposition-apres-l-echeance.html` | H. Perrin · Responsable de l’établissement Rennes · Rénovation | claude | W120, W121 | U07 |
| `images-module-08/N8.4-chantier-noter-une-opposition.html` | H. Perrin · Responsable de l’établissement Rennes · Rénovation | claude | W120, W122, W119 | U07 |
| `images-module-08/N8.4-chantier-retenue-echue.html` | H. Perrin · Responsable de l’établissement Rennes · Rénovation | claude | W117, W123 | U07 |
| `images-module-08/N8.4-chantier-solde.html` | H. Perrin · Responsable de l’établissement Rennes · Rénovation | claude | W124, W125 | U07 |
| `images-module-08/N8.4-chantier-sous-opposition.html` | H. Perrin · Responsable de l’établissement Rennes · Rénovation | claude | W120, W122 | U07 |
| `images-module-08/N8.6-encaisser-la-retenue-consignataire.html` | H. Perrin · Responsable de l’établissement Rennes · Rénovation | claude | W126, W127 | U07 |
| `images-module-08/N8.6-encaisser-la-retenue.html` | H. Perrin · Responsable de l’établissement Rennes · Rénovation | claude | W126, W127 | U07 |
| `images-module-08/N8.6-retenues-a-encaisser-echues.html` | H. Perrin · Responsable de l’établissement Rennes · Rénovation | claude | W126, W127 | U07 |
| `images-module-1d/images-module-08-E8.10-tableau-de-bord-chantiers.html` | H. Perrin · Responsable de l’établissement Rennes · Rénovation | part | W128, W129 | U07 |
| `images-module-1d/images-module-08-E8.4-fiche-facture-retenue-echue.html` | H. Perrin · Responsable de l’établissement Rennes · Rénovation | part | W130, W131 | U07 |
| `images-module-05/F5.9-mouvements-grand-livre.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | W132 | U08 |
| `images-module-07/N7.4-noter-une-preuve-export.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | W133 | U08 |
| `images-module-07/N7.4-preuves-export-a-fournir.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | W133 | U08 |
| `images-module-07/N7.4-preuves-export-en-retard.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | W134 | U08 |
| `images-module-07/N7.4-preuves-export-prouve.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | W133 | U08 |
| `images-module-09/C9.3-a-rattraper-periodes-depuis-l-obligation.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W135 | U08 |
| `images-module-09/N9.8-a-rattraper.html` | S. Haddad · Propriétaire · SAS Mobile Express | copie | W135 | U08 |
| `images-module-09/C9.3-tout-rattraper.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W135 | U08 |
| `images-module-09/N9.8-tout-transmettre.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W135 | U08 |
| `images-module-1d/images-module-06-E6.6-releves-aucune-caisse.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | W139 | U09 |
| `images-module-18/N18.6-expert-comptable-distribution-et-2777.html` | Jean P. · Expert-comptable · Cabinet Voisin | claude | W136 | U09 |
| `images-module-1d/images-module-18-N18.6-expert-comptable-distribution-et-2777.html` | Jean P. · Expert-comptable · Cabinet Voisin | copie | W136 | U09 |
| `images-module-18/R18.2-paie-et-dsn-etablissements-employeurs.html` | Sarah V. · Membre du cabinet | cabinet | W137 | U09 |
| `images-module-18/R18.2-paie-et-dsn-proprietaire-sans-role.html` | Claire D. · Propriétaire du cabinet | cabinet | W138 | U09 |
| `images-module-21/N21.11-pieces-d-un-salarie-expire-cabinet.html` | Sarah V. · Membre du cabinet | cabinet | W140 | U09 |
| `images-module-21/N21.11-pieces-d-un-salarie-inconnu-cabinet.html` | Sarah V. · Membre du cabinet | cabinet | W140 | U09 |
| `images-module-21/N21.11-pieces-d-un-salarie-preparation-cabinet.html` | Sarah V. · Membre du cabinet | cabinet | W140 | U09 |
| `images-module-21/N21.11-pieces-d-un-salarie-saisie-cabinet.html` | Sarah V. · Membre du cabinet | cabinet | W140 | U09 |
| `images-module-21/R21.2-222-paie-et-dsn-pieces-d-un-salarie-pret.html` | Sarah V. · Membre du cabinet | cabinet | W140 | U09 |

### Lot U20 (35 pages)

| Page | Compte | Façon | Changements | Points |
|---|---|---|---|---|
| `images-module-21/R21.2-222-paie-et-dsn-pieces-d-un-salarie.html` | Sarah V. · Membre du cabinet | cabinet | W140 | U09 |
| `images-module-24/EM24.7-email-societe-de-nouveau-active.html` | — | claude | W141 | U09 |
| `images-module-25/EM25.6-email-la-procedure-est-arretee-par-une-opposition.html` | — | claude | W142 | U09 |
| `images-module-25/EM25.9-email-l-etablissement-est-suspendu.html` | — | claude | W143, W277 | U09 U17 |
| `images-module-25/EM25.9-email-votre-societe-est-suspendue-par-l-editeur.html` | — | claude | W144 | U09 |
| `images-module-1d/images-module-05-E5.1-liste-produits-archives.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | W146 | U10 |
| `images-module-1d/images-module-05-E5.1-liste-produits-sans-valeur.html` | R. Diallo · Vendeur · établissement Montreuil · Croix-de-Chavaux | part | W147 | U10 |
| `images-module-1d/images-module-05-E5.1-liste-produits.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | W147 | U10 |
| `images-module-1d/images-module-05-E5.4-liste-achats.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | W148, W149, W150 | U10 U16 |
| `images-module-1d/images-module-05-E5.7-liste-avoirs-fournisseur.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | W151 | U10 |
| `images-module-1d/images-module-09-E9.11-journal-d-audit-facture-electronique.html` | S. Haddad · Propriétaire · SAS Mobile Express | part | W152, W153 | U10 U11 |
| `images-module-12/C12.1-ligne-du-livre.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | W145 | U10 |
| `images-module-1d/images-module-12-E12.1-livre-vendeur-autorise.html` | T. Girard · Vendeur · établissement Vincennes · Château | part | W154 | U10 |
| `images-module-1d/images-module-14-E14.5-journal-d-audit-exports-de-mon-expert-comptable.html` | J. Masson · Propriétaire · SARL Troc Multimédia | part | W155 | U10 |
| `images-module-1d/images-module-19-E19.1-produits-aucun-inventaire.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | W147 | U10 |
| `images-module-1d/images-module-19-E19.1-produits-sans-valeur.html` | R. Diallo · Vendeur · établissement Montreuil · Croix-de-Chavaux | part | W147 | U10 |
| `images-module-1d/images-module-19-E19.1-produits.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | W147 | U10 |
| `images-module-1d/images-module-20-E20.12-journal-d-audit-evenements-des-fichiers-et-des-comptes.html` | S. Haddad · Propriétaire · SAS Mobile Express | part | W156, W157 | U10 U11 |
| `images-module-1d/images-module-23-E23.11-journal-d-audit-paiement-en-ligne.html` | S. Haddad · Propriétaire · SAS Mobile Express | part | W158, W159, W104, W88 | U10 U11 U17 |
| `images-module-23/F23.1-paiements-liste-filtre-paiement-en-ligne.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | W155, W166, W167, W88 | U10 U11 U17 |
| `images-module-1d/images-module-24-E24.11-journal-d-audit-abonnement.html` | S. Haddad · Propriétaire · SAS Mobile Express | part | W160, W161, W104 | U10 U11 U17 |
| `images-module-1d/images-module-25-E25.1-journal-d-audit-actes-de-l-editeur.html` | S. Haddad · Propriétaire · SAS Mobile Express | part | W162, W163, W104, W277 | U10 U11 U17 |
| `images-module-1d/images-module-25-E25.1-journal-d-audit-intervention-de-l-editeur.html` | S. Haddad · Propriétaire · SAS Mobile Express | part | W162, W163, W104, W277 | U10 U11 U17 |
| `images-module-25/F25.7-journal-d-audit-filtre-origine-l-editeur.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W168, W277 | U10 U17 |
| `images-module-1d/images-module-26-E26.6-journal-d-audit-heure-repetee.html` | S. Haddad · Propriétaire · SAS Mobile Express | part | W164, W165, W104, W277 | U10 U11 U17 |
| `images-module-1d/images-module-1b-E1.1-journal-d-audit-export-en-preparation.html` | S. Haddad · Propriétaire · SAS Mobile Express | part | W169 | U11 |
| `images-module-1d/images-module-1b-E1.1-journal-d-audit-menu-d-export.html` | S. Haddad · Propriétaire · SAS Mobile Express | part | W169 | U11 |
| `images-module-1d/images-module-1b-E1.1-journal-d-audit-periode-et-export.html` | S. Haddad · Propriétaire · SAS Mobile Express | part | W169 | U11 |
| `images-module-1d/images-module-09-E9.14-liaison-et-partage-facture-electronique.html` | S. Haddad · Propriétaire · SAS Mobile Express | part | W173 | U12 |
| `images-module-15/F15.7-088-administrateur.html` | L. Fontaine · Administrateur, tous les établissements · SAS Mobile Express | claude | W170, W171, W172 | U12 U13 |
| `images-module-15/F15.7-090-administrateur.html` | L. Fontaine · Administrateur, tous les établissements · SAS Mobile Express | claude | W170, W171, W172 | U12 U13 |
| `images-module-17/F17.22-F15.7-088-administrateur.html` | L. Fontaine · Administrateur, tous les établissements · SAS Mobile Express | claude | W170, W171, W172 | U12 U13 |
| `images-module-22/F21b.2-F15.7-088-administrateur-bande.html` | L. Fontaine · Administrateur, tous les établissements · SAS Mobile Express | claude | W170, W171, W172 | U12 U13 |
| `images-module-22/F21b.2-F15.7-090-administrateur-bande.html` | L. Fontaine · Administrateur, tous les établissements · SAS Mobile Express | claude | W170, W171, W172 | U12 U13 |
| `images-module-11/N11.2-mois-fige-de-lui-meme.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W174 | U13 |

### Lot U21 (35 pages)

| Page | Compte | Façon | Changements | Points |
|---|---|---|---|---|
| `images-module-1d/images-module-11-E11.6-comptabilite-tenue-dans-piliqi.html` | S. Haddad · Propriétaire · SAS Mobile Express | part | W174 | U13 |
| `images-module-16/F16.11-comptabilite-sous-titre-tenue-dans-piliqi.html` | J. Masson · Propriétaire · SARL Troc Multimédia | claude | W175 | U13 |
| `images-module-16/R16.1-synthese-client-non-lie.html` | Claire D. · Propriétaire du cabinet | cabinet | W176 | U13 |
| `images-module-1d/images-module-16-E16.1-comptabilite-tenue-dans-piliqi.html` | J. Masson · Propriétaire · SARL Troc Multimédia | part | W175 | U13 |
| `images-module-17/F17.20-R16.1-synthese-client-non-lie.html` | Claire D. · Propriétaire du cabinet | cabinet | W176 | U13 |
| `images-module-17/Q17.7-arreter-les-comptes-option-a.html` | J. Masson · Propriétaire · SARL Troc Multimédia | claude | W175 | U13 |
| `images-module-17/R17.4-mission-signee-hors-de-piliqi.html` | Claire D. · Propriétaire du cabinet | cabinet | W177 | U13 |
| `images-module-19/index.html` | — | galerie | W182 | U14 |
| `images-module-19/F19.2-bandeau-inventaire.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | W178, W46 | U14 |
| `images-module-19/F19.2-stock-actuel-fiche.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | W178, W46 | U14 |
| `images-module-19/N19.4-casse-destruction-accident-sans-piece.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | W179 | U14 |
| `images-module-19/N19.4-casse-destruction-avec-piece.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | W179 | U14 |
| `images-module-19/N19.4-casse-destruction-invendu-neuf.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | W179 | U14 |
| `images-module-19/N19.4-casse-don.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | W179 | U14 |
| `images-module-19/N19.4-casse-motif-vide.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | W179 | U14 |
| `images-module-19/N19.4-casse-objet-occasion.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | W179, W46 | U14 |
| `images-module-19/N19.4-casse-perte.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | W179 | U14 |
| `images-module-19/N19.4-casse-quantite-trop-grande.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | W179 | U14 |
| `images-module-19/N19.4-casse-sans-valeur.html` | R. Diallo · Vendeur · établissement Montreuil · Croix-de-Chavaux | claude | W179 | U14 |
| `images-module-19/N19.4-casse-vol-avec-plainte.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | W179 | U14 |
| `images-module-19/N19.4-casse-vol-sans-plainte.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | W179 | U14 |
| `images-module-19/N19.4-transfert-sortie.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | retiree | W180 | U14 |
| `images-module-19/N19.9-entree-transfert-produit-inconnu.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | retiree | W181 | U14 |
| `images-module-19/N19.9-entree-transfert-territoire-non-coche.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | retiree | W181 | U14 |
| `images-module-19/N19.9-entree-transfert-validee.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | retiree | W181 | U14 |
| `images-module-19/N19.9-entree-transfert.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | retiree | W181 | U14 |
| `images-module-1d/images-module-19-E19.2-fiche-produit-mouvements.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | W183, W46 | U14 |
| `images-module-1d/images-module-19-E19.2-fiche-produit-sans-valeur.html` | R. Diallo · Vendeur · établissement Montreuil · Croix-de-Chavaux | part | W184, W46 | U14 |
| `images-module-1d/images-module-19-E19.6-telecharger-les-documents-etablissement.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | W185, W46 | U14 |
| `images-module-1d/images-module-19-E19.6-telecharger-les-documents-societe.html` | S. Haddad · Propriétaire · SAS Mobile Express | part | W185, W46 | U14 |
| `images-module-1d/images-module-04-E4.3-fiche-client-verifications-vies.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | W190 | U15 |
| `images-module-06/F6.16-fiche-cloture-numero-sur-six-chiffres.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | W50 | U15 |
| `images-module-06/F6.9-fiche-cloture-pour-information.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | W50 | U15 |
| `images-module-1d/images-module-06-E6.7-fiche-cloture-contenu.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | W50 | U15 |
| `images-module-1d/images-module-06-E6.7-fiche-cloture-documents-et-ereporting.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | W50 | U15 |

### Lot U22 (12 pages)

| Page | Compte | Façon | Changements | Points |
|---|---|---|---|---|
| `images-module-13/N13.4-comptabilite-remise-du-fec.html` | Paul R. · Membre du cabinet | cabinet | W186 | U15 |
| `images-module-13/N13.4-comptabilite-tenue-par-le-cabinet-ecritures.html` | Paul R. · Membre du cabinet | cabinet | W186 | U15 |
| `images-module-16/F16.16-comptabilite-assistant.html` | Sarah V. · Membre du cabinet | cabinet | W187 | U15 |
| `images-module-16/R16.2-fiche-collaboratrice.html` | Inès B. · Membre du cabinet | cabinet | W188 | U15 |
| `images-module-16/R16.5-ecritures-brouillards.html` | Paul R. · Membre du cabinet | cabinet | W187 | U15 |
| `images-module-17/F17.12-F16.16-comptabilite-assistant.html` | Sarah V. · Membre du cabinet | cabinet | W187 | U15 |
| `images-module-17/F17.12-N13.4-comptabilite-remise-du-fec.html` | Paul R. · Membre du cabinet | cabinet | W186 | U15 |
| `images-module-17/F17.12-N13.4-comptabilite-tenue-par-le-cabinet-ecritures.html` | Paul R. · Membre du cabinet | cabinet | W186 | U15 |
| `images-module-18/F18.2-R16.2-fiche-collaboratrice.html` | Inès B. · Membre du cabinet | cabinet | W188 | U15 |
| `images-module-18/N18.1-expert-comptable-deposer-les-pieces-de-paie.html` | Jean P. · Expert-comptable · Cabinet Voisin | claude | W189 | U15 |
| `images-module-1d/images-module-18-N18.1-expert-comptable-deposer-les-pieces-de-paie.html` | Jean P. · Expert-comptable · Cabinet Voisin | copie | W189 | U15 |
| `images-module-23/F23.1-cloture-du-jour-paiement-en-ligne.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | W50, W191, W88 | U15 U17 |

### Lot U23 (34 pages)

| Page | Compte | Façon | Changements | Points |
|---|---|---|---|---|
| `images-module-09/index.html` | — | galerie | W192 | U16 |
| `images-module-1c/index.html` | — | galerie | W194 | U16 |
| `images-module-22/E22.1-075-tableau-de-bord-menu-api-et-webhooks.html` | — | retiree | W193 | U16 |
| `images-module-22/E22.2-menu-d-un-etablissement-api-et-webhooks.html` | — | retiree | W193 | U16 |
| `images-module-22/E22.6-102-journal-d-audit-jetons-et-api.html` | — | retiree | W195 | U16 |
| `images-module-22/E22.8-101-comptes-retirer-un-compte-jetons.html` | — | retiree | W196 | U16 |
| `images-module-22/E22.8-101-comptes-suspendre-un-compte-jetons.html` | — | retiree | W196 | U16 |
| `images-module-22/E22.9-075-tableau-de-bord-a-faire-jeton-et-webhook.html` | — | retiree | W197 | U16 |
| `images-module-22/index.html` | — | galerie | W204, W205 | U16 |
| `images-module-1d/NC2-comptes-administration-du-cabinet.html` | Claire D. · Propriétaire · Cabinet Exemple | part | W22 | U16 |
| `images-module-1d/NC3-factures-d-achat-recues-cabinet.html` | Claire D. · Propriétaire · Cabinet Exemple | part | W08 | U16 |
| `images-module-1d/REF-1-menu-proprietaire-espace-de-la-societe.html` | S. Haddad · Propriétaire · SAS Mobile Express | part | W08 | U16 |
| `images-module-1d/REF-11-menu-proprietaire-espace-du-cabinet.html` | Claire D. · Propriétaire du cabinet | part | W08 | U16 |
| `images-module-1d/REF-12-menu-membre-chef-de-mission-espace-du-cabinet.html` | Paul R. · Membre du cabinet | part | W22 | U16 |
| `images-module-1d/REF-13-menu-proprietaire-panneau-du-cabinet.html` | Claire D. · Propriétaire · Cabinet Exemple | part | W08 | U16 |
| `images-module-1d/REF-14-menu-proprietaire-administration-du-cabinet.html` | Claire D. · Propriétaire · Cabinet Exemple | part | W08, W22 | U16 |
| `images-module-1d/REF-3-menu-administratrice-de-tous-les-etablissements.html` | L. Fontaine · Administrateur · SAS Mobile Express | part | W08, W22 | U16 |
| `images-module-1d/REF-4-menu-administrateur-d-une-selection.html` | A. Morel · Administrateur · SAS Mobile Express | part | W22 | U16 |
| `images-module-1d/REF-6-menu-proprietaire-panneau-de-montreuil.html` | S. Haddad · Propriétaire · SAS Mobile Express | part | W08 | U16 |
| `images-module-1d/REF-7-menu-administratrice-panneau-de-montreuil.html` | L. Fontaine · Administrateur · Montreuil · Croix-de-Chavaux | part | W08, W22 | U16 |
| `images-module-2c/VC1-verification-cabinet-v2.html` | Claire D. · Propriétaire du cabinet | cabinet | W08, W22 | U16 |
| `images-module-2d/VC1-verification-cabinet-v2.html` | Claire D. · Propriétaire du cabinet | copie | W08, W22 | U16 |
| `images-module-2c/VC2-verification-cabinet-69-20Y-attestation.html` | Claire D. · Propriétaire du cabinet | cabinet | W08, W22 | U16 |
| `images-module-2d/VC2-verification-cabinet-69-20Y-attestation.html` | Claire D. · Propriétaire du cabinet | copie | W08, W22 | U16 |
| `images-module-2c/VC2-verification-cabinet-verifiee.html` | Claire D. · Propriétaire du cabinet | cabinet | W08, W22 | U16 |
| `images-module-2d/VC2-verification-cabinet-verifiee.html` | Claire D. · Propriétaire du cabinet | copie | W08, W22 | U16 |
| `images-module-2c/VC4-ordre-en-attente.html` | Claire D. · Propriétaire du cabinet | cabinet | W08, W22 | U16 |
| `images-module-2d/VC4-ordre-en-attente.html` | Claire D. · Propriétaire du cabinet | copie | W08, W22 | U16 |
| `images-module-2c/VC4-ordre-introuvable.html` | Claire D. · Propriétaire du cabinet | cabinet | W08, W22 | U16 |
| `images-module-2d/VC4-ordre-introuvable.html` | Claire D. · Propriétaire du cabinet | copie | W08, W22 | U16 |
| `images-module-2c/VC4-ordre-radiee.html` | Claire D. · Propriétaire du cabinet | cabinet | W08, W22 | U16 |
| `images-module-2d/VC4-ordre-radiee.html` | Claire D. · Propriétaire du cabinet | copie | W08, W22 | U16 |
| `images-module-2c/VC6-cabinet-resilie.html` | Claire D. · Propriétaire du cabinet | cabinet | W08, W22 | U16 |
| `images-module-2d/VC6-cabinet-resilie.html` | Claire D. · Propriétaire du cabinet | copie | W08, W22 | U16 |

### Lot U24 (35 pages)

| Page | Compte | Façon | Changements | Points |
|---|---|---|---|---|
| `images-module-2c/VC6-cabinet-revoque.html` | Claire D. · Propriétaire du cabinet | cabinet | W08, W22 | U16 |
| `images-module-2d/VC6-cabinet-revoque.html` | Claire D. · Propriétaire du cabinet | copie | W08, W22 | U16 |
| `images-module-2d/VC2-bulle-inscription.html` | Claire D. · Propriétaire du cabinet | cabinet | W08, W22 | U16 |
| `images-module-2d/VC4-attestation.html` | Claire D. · Propriétaire du cabinet | cabinet | W08, W22 | U16 |
| `images-module-2d/VC4-modifier.html` | Claire D. · Propriétaire du cabinet | cabinet | W08, W22 | U16 |
| `images-module-03/E3.11-dossier-fiche-fiscalite-reglages-de-la-societe.html` | Claire D. · Propriétaire du cabinet | cabinet | W08, W22 | U16 |
| `images-module-03/E3.13-a-traiter-changement-de-reglage-fiscal.html` | Claire D. · Propriétaire du cabinet | cabinet | W08, W22 | U16 |
| `images-module-03/E3.13-echeancier-sans-jour-de-depot.html` | Claire D. · Propriétaire du cabinet | cabinet | W08, W22 | U16 |
| `images-module-03/E3.4-veille-du-cabinet-aucune-version-a-venir.html` | Claire D. · Propriétaire du cabinet | cabinet | W08, W22 | U16 |
| `images-module-03/E3.4-veille-du-cabinet-versions.html` | Claire D. · Propriétaire du cabinet | cabinet | W08, W22 | U16 |
| `images-module-03/F3.10-veille-du-cabinet-validation-par-l-editeur.html` | Claire D. · Propriétaire du cabinet | cabinet | W08, W22 | U16 |
| `images-module-03/F3.11-veille-du-cabinet-dossiers-concernes.html` | Claire D. · Propriétaire du cabinet | cabinet | W08, W22 | U16 |
| `images-module-03/F3.12-veille-du-cabinet-rien-ne-se-recalcule.html` | Claire D. · Propriétaire du cabinet | cabinet | W08, W22 | U16 |
| `images-module-03/F3.13-veille-du-cabinet-taux-des-dom.html` | Claire D. · Propriétaire du cabinet | cabinet | W08, W22 | U16 |
| `images-module-03/F3.15-a-traiter-echeance-vers-le.html` | Claire D. · Propriétaire du cabinet | cabinet | W08, W22 | U16 |
| `images-module-03/F3.15-dossier-fiche-echeance-vers-le.html` | Claire D. · Propriétaire du cabinet | cabinet | W08, W22 | U16 |
| `images-module-03/F3.15-echeancier-vers-le.html` | Claire D. · Propriétaire du cabinet | cabinet | W08, W22 | U16 |
| `images-module-05/F5.18-brouillon-chez-un-grossiste.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | W149, W150 | U16 |
| `images-module-05/N5.4-douane-avoir-deja.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | W149, W150 | U16 |
| `images-module-05/N5.4-douane-lecture-seule.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | W149, W150 | U16 |
| `images-module-05/N5.4-douane.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | W149, W150 | U16 |
| `images-module-05/N5.6-regulariser-autre-motif.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | W149, W150 | U16 |
| `images-module-05/N5.6-regulariser-choix.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | W149, W150 | U16 |
| `images-module-1d/images-module-05-E5.4-liste-achats-lecture-seule.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | W149, W150 | U16 |
| `images-module-1d/images-module-05-E5.4-liste-achats-vide.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | W149 | U16 |
| `images-module-1d/images-module-07-E7.6-facture-encaisser-refuse-sept-jours.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | W22 | U16 |
| `images-module-1d/images-module-07-E7.6-facture-envoyer-prefere-le-papier.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | W22 | U16 |
| `images-module-1d/images-module-07-E7.6-fiche-facture-devis-signe-hors-etablissement.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | W22 | U16 |
| `images-module-09/F9.4-dossier-du-cabinet-date-de-l-obligation.html` | Claire D. · Propriétaire du cabinet | cabinet | W08, W22 | U16 |
| `images-module-1d/images-module-09-E9.6-factures-d-achat-origine.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | W149, W150, W22 | U16 |
| `images-module-1d/images-module-13-E13.1-liaison-et-partage-expert-comptable-declare.html` | J. Masson · Propriétaire · SARL Troc Multimédia | part | W08 | U16 |
| `images-module-1d/images-module-15-E15.6-018-factures-d-achat-puce-du-comptable.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | W149, W150 | U16 |
| `images-module-18/R18.1-onglets-lettre-de-mission-sans-paie.html` | Claire D. · Propriétaire du cabinet | cabinet | W08 | U16 |
| `images-module-1d/images-module-22-E22.1-075-tableau-de-bord-menu-api-et-webhooks.html` | S. Haddad · Propriétaire · SAS Mobile Express | retiree | W193 | U16 |
| `images-module-1d/images-module-22-E22.2-menu-d-un-etablissement-api-et-webhooks.html` | L. Fontaine · Administrateur · Montreuil · Croix-de-Chavaux | retiree | W193 | U16 |

### Lot U25 (35 pages)

| Page | Compte | Façon | Changements | Points |
|---|---|---|---|---|
| `images-module-1d/images-module-22-E22.6-102-journal-d-audit-jetons-et-api.html` | S. Haddad · Propriétaire · SAS Mobile Express | retiree | W195 | U16 |
| `images-module-1d/images-module-22-E22.8-101-comptes-retirer-un-compte-jetons.html` | S. Haddad · Propriétaire · SAS Mobile Express | retiree | W196 | U16 |
| `images-module-1d/images-module-22-E22.8-101-comptes-suspendre-un-compte-jetons.html` | S. Haddad · Propriétaire · SAS Mobile Express | retiree | W196 | U16 |
| `images-module-1d/images-module-22-E22.9-075-tableau-de-bord-a-faire-jeton-et-webhook.html` | S. Haddad · Propriétaire · SAS Mobile Express | retiree | W197 | U16 |
| `images-module-1d/images-module-22-E22.9-tableau-de-bord-d-un-etablissement-a-faire.html` | L. Fontaine · Administrateur · Montreuil · Croix-de-Chavaux | part | W22 | U16 |
| `images-module-22/C21b.2-menu-de-l-administrateur-d-une-selection.html` | A. Morel · Administrateur · SAS Mobile Express | claude | W22 | U16 |
| `images-module-1d/images-module-22-C21b.2-menu-de-l-administrateur-d-une-selection.html` | A. Morel · Administrateur · SAS Mobile Express | copie | W22 | U16 |
| `images-module-22/E22.3-profil-aucun-jeton.html` | C. Ferrand · Propriétaire · SAS Maison Ferrand | retiree | W198 | U16 |
| `images-module-22/E22.3-profil-vos-jetons-de-l-api.html` | C. Ferrand · Propriétaire · SAS Maison Ferrand | retiree | W198 | U16 |
| `images-module-22/E22.4-profil-deconnecter-tous-revoquer-les-jetons.html` | C. Ferrand · Propriétaire · SAS Maison Ferrand | retiree | W196 | U16 |
| `images-module-22/E22.5-profil-telecharger-mes-donnees-jetons.html` | C. Ferrand · Propriétaire · SAS Maison Ferrand | retiree | W196 | U16 |
| `images-module-22/E22.7-E9.6-factures-d-achat-saisie-par-l-api.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | retiree | W199 | U16 |
| `images-module-22/E22.7-fiche-d-une-facture-d-achat-saisie-par-l-api.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | retiree | W199 | U16 |
| `images-module-22/EM22.1-email-jeton-qui-expire-14-jours.html` | — | retiree | W200 | U16 |
| `images-module-22/EM22.1-email-jeton-qui-expire-3-jours.html` | — | retiree | W200 | U16 |
| `images-module-22/EM22.2-email-webhook-desactive.html` | — | retiree | W197 | U16 |
| `images-module-22/EM22.3-email-alerte-un-jeton-a-ete-cree.html` | — | retiree | W201 | U16 |
| `images-module-22/EM22.4-email-jeton-revoque.html` | — | retiree | W200 | U16 |
| `images-module-22/F22.1-E9.6-factures-d-achat-recue-par-la-plateforme-agreee.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | W22 | U16 |
| `images-module-22/F22.1-fiche-d-une-facture-d-achat-origine.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | W22 | U16 |
| `images-module-22/F22.1-liste-d-achats-de-l-etablissement-origine.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | W22 | U16 |
| `images-module-22/N22.1-api-et-webhooks-aucun-jeton.html` | S. Haddad · Propriétaire · SAS Mobile Express | retiree | W193 | U16 |
| `images-module-22/N22.1-api-et-webhooks-compte-sans-acces.html` | C. Lemoine · Administrateur · SAS Mobile Express | retiree | W193 | U16 |
| `images-module-1d/images-module-22-N22.1-api-et-webhooks-compte-sans-acces.html` | — | retiree | W193 | U16 |
| `images-module-1c/images-module-22-N22.1-api-et-webhooks-compte-sans-acces.html` | — | retiree | W193 | U16 |
| `images-module-22/N22.1-api-et-webhooks-conditions.html` | S. Haddad · Propriétaire · SAS Mobile Express | retiree | W193 | U16 |
| `images-module-22/N22.1-api-et-webhooks-jetons.html` | S. Haddad · Propriétaire · SAS Mobile Express | retiree | W193 | U16 |
| `images-module-22/N22.1-api-et-webhooks-poste-reconnu.html` | S. Haddad · Propriétaire · SAS Mobile Express | retiree | W193 | U16 |
| `images-module-22/N22.1-api-et-webhooks-societe-suspendue.html` | S. Haddad · Propriétaire · SAS Mobile Express | retiree | W193 | U16 |
| `images-module-22/N22.1-api-et-webhooks-vue-de-l-administrateur.html` | L. Fontaine · Administrateur · SAS Mobile Express | retiree | W193 | U16 |
| `images-module-1d/images-module-22-N22.1-api-et-webhooks-vue-de-l-administrateur.html` | — | retiree | W193 | U16 |
| `images-module-1c/images-module-22-N22.1-api-et-webhooks-vue-de-l-administrateur.html` | — | retiree | W193 | U16 |
| `images-module-22/N22.1-api-et-webhooks-webhooks.html` | S. Haddad · Propriétaire · SAS Mobile Express | retiree | W193 | U16 |
| `images-module-22/N22.10-console-creer-un-client.html` | — | retiree | W202 | U16 |
| `images-module-22/N22.10-console-limite-atteinte.html` | — | retiree | W202 | U16 |

### Lot U26 (35 pages)

| Page | Compte | Façon | Changements | Points |
|---|---|---|---|---|
| `images-module-22/N22.10-console-lister-les-factures.html` | — | retiree | W202 | U16 |
| `images-module-22/N22.10-console-paiement-en-especes-refuse.html` | — | retiree | W202 | U16 |
| `images-module-22/N22.10-console-simuler-un-webhook.html` | — | retiree | W202 | U16 |
| `images-module-22/N22.2-api-et-webhooks-etablissement-aucun-jeton.html` | L. Fontaine · Administrateur · Montreuil · Croix-de-Chavaux | retiree | W193 | U16 |
| `images-module-22/N22.2-api-et-webhooks-etablissement-jetons.html` | L. Fontaine · Administrateur · Montreuil · Croix-de-Chavaux | retiree | W193 | U16 |
| `images-module-22/N22.2-api-et-webhooks-etablissement-responsable.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | retiree | W193 | U16 |
| `images-module-22/N22.2-api-et-webhooks-etablissement-webhooks.html` | S. Haddad · Propriétaire · SAS Mobile Express | retiree | W193 | U16 |
| `images-module-22/N22.3-creer-un-jeton-administrateur-365-jours.html` | L. Fontaine · Administrateur · SAS Mobile Express | retiree | W193 | U16 |
| `images-module-1d/images-module-22-N22.3-creer-un-jeton-administrateur-365-jours.html` | — | retiree | W193 | U16 |
| `images-module-1c/images-module-22-N22.3-creer-un-jeton-administrateur-365-jours.html` | — | retiree | W193 | U16 |
| `images-module-22/N22.3-creer-un-jeton-aucune-case.html` | S. Haddad · Propriétaire · SAS Mobile Express | retiree | W193 | U16 |
| `images-module-22/N22.3-creer-un-jeton-cases-grisees.html` | C. Lemoine · Administrateur · Montreuil · Croix-de-Chavaux | retiree | W193 | U16 |
| `images-module-22/N22.3-creer-un-jeton-premier-jeton.html` | S. Haddad · Propriétaire · SAS Mobile Express | retiree | W193 | U16 |
| `images-module-22/N22.3-creer-un-jeton-proprietaire-sans-vente.html` | S. Haddad · Propriétaire · SAS Mobile Express | retiree | W193 | U16 |
| `images-module-22/N22.3-creer-un-jeton-refus-du-nom.html` | S. Haddad · Propriétaire · SAS Mobile Express | retiree | W193 | U16 |
| `images-module-22/N22.4-jeton-perdu.html` | S. Haddad · Propriétaire · SAS Mobile Express | retiree | W193 | U16 |
| `images-module-22/N22.4-votre-jeton-fermer-sans-copier.html` | S. Haddad · Propriétaire · SAS Mobile Express | retiree | W193 | U16 |
| `images-module-22/N22.4-votre-jeton.html` | S. Haddad · Propriétaire · SAS Mobile Express | retiree | W193 | U16 |
| `images-module-22/N22.5-fiche-d-un-jeton-actif.html` | S. Haddad · Propriétaire · SAS Mobile Express | retiree | W193 | U16 |
| `images-module-22/N22.5-fiche-d-un-jeton-expire.html` | S. Haddad · Propriétaire · SAS Mobile Express | retiree | W193 | U16 |
| `images-module-22/N22.5-fiche-d-un-jeton-pres-d-expirer.html` | S. Haddad · Propriétaire · SAS Mobile Express | retiree | W193 | U16 |
| `images-module-22/N22.5-fiche-d-un-jeton-revoque.html` | S. Haddad · Propriétaire · SAS Mobile Express | retiree | W193 | U16 |
| `images-module-22/N22.5-fiche-d-un-jeton-societe-suspendue.html` | S. Haddad · Propriétaire · SAS Mobile Express | retiree | W193 | U16 |
| `images-module-22/N22.5-jeton-introuvable.html` | S. Haddad · Propriétaire · SAS Mobile Express | retiree | W193 | U16 |
| `images-module-22/N22.6-revoquer-tous-les-jetons-rempli.html` | S. Haddad · Propriétaire · SAS Mobile Express | retiree | W193 | U16 |
| `images-module-22/N22.6-revoquer-tous-les-jetons.html` | S. Haddad · Propriétaire · SAS Mobile Express | retiree | W193 | U16 |
| `images-module-22/N22.6-revoquer-un-jeton.html` | S. Haddad · Propriétaire · SAS Mobile Express | retiree | W193 | U16 |
| `images-module-22/N22.7-adresse-avec-identifiant.html` | S. Haddad · Propriétaire · SAS Mobile Express | retiree | W193 | U16 |
| `images-module-22/N22.7-adresse-reseau-interne.html` | S. Haddad · Propriétaire · SAS Mobile Express | retiree | W193 | U16 |
| `images-module-22/N22.7-adresse-sans-https.html` | S. Haddad · Propriétaire · SAS Mobile Express | retiree | W193 | U16 |
| `images-module-22/N22.7-ajouter-une-adresse.html` | S. Haddad · Propriétaire · SAS Mobile Express | retiree | W193 | U16 |
| `images-module-22/N22.7-changer-le-secret.html` | S. Haddad · Propriétaire · SAS Mobile Express | retiree | W193 | U16 |
| `images-module-22/N22.7-le-secret-de-l-adresse.html` | S. Haddad · Propriétaire · SAS Mobile Express | retiree | W193 | U16 |
| `images-module-22/N22.7-nouveau-secret.html` | S. Haddad · Propriétaire · SAS Mobile Express | retiree | W193 | U16 |
| `images-module-22/N22.7-secret-non-copie.html` | S. Haddad · Propriétaire · SAS Mobile Express | retiree | W193 | U16 |

### Lot U27 (35 pages)

| Page | Compte | Façon | Changements | Points |
|---|---|---|---|---|
| `images-module-22/N22.8-fiche-d-une-adresse-active.html` | S. Haddad · Propriétaire · SAS Mobile Express | retiree | W193 | U16 |
| `images-module-22/N22.8-fiche-d-une-adresse-desactivee-410.html` | S. Haddad · Propriétaire · SAS Mobile Express | retiree | W193 | U16 |
| `images-module-22/N22.8-fiche-d-une-adresse-desactivee.html` | S. Haddad · Propriétaire · SAS Mobile Express | retiree | W193 | U16 |
| `images-module-22/N22.8-fiche-d-une-adresse-en-echec.html` | S. Haddad · Propriétaire · SAS Mobile Express | retiree | W193 | U16 |
| `images-module-22/N22.9-documentation-de-l-api-v1-erreurs-et-webhooks.html` | — | retiree | W203 | U16 |
| `images-module-22/N22.9-documentation-de-l-api-v1.html` | — | retiree | W203 | U16 |
| `images-module-22/R22.1-menu-du-cabinet-api-et-webhooks.html` | Claire D. · Propriétaire du cabinet | retiree | W193 | U16 |
| `images-module-1d/images-module-22-R22.1-menu-du-cabinet-api-et-webhooks.html` | — | retiree | W193 | U16 |
| `images-module-22/R22.1-page-api-et-webhooks-du-cabinet.html` | Claire D. · Propriétaire du cabinet | retiree | W193 | U16 |
| `images-module-1d/images-module-23-E23.1-fiche-facture-lien-devis-signe-hors-etablissement.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | W22, W88 | U16 U17 |
| `images-module-1d/images-module-23-E23.6-menu-etablissement-paiement-en-ligne.html` | S. Haddad · Propriétaire · SAS Mobile Express | part | W22, W88 | U16 U17 |
| `images-module-23/N23.3-page-publique-sept-jours.html` | — | claude | W22, W88 | U16 U17 |
| `images-module-23/N23.5-integrations-administrateur.html` | A. Bernard · Administrateur de tous les établissements | claude | W22, W206, W207, W208, W88, W273 | U16 U17 |
| `images-module-1c/images-module-23-N23.5-integrations-administrateur.html` | A. Bernard · Administrateur de tous les établissements | copie | W22, W206, W207, W208, W88, W273 | U16 U17 |
| `images-module-23/N23.5-integrations-proprietaire.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W22, W206, W207, W209, W88, W273 | U16 U17 |
| `images-module-24/N24.1-abonnement-actif.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W08, W274 | U16 U17 |
| `images-module-24/N24.1-abonnement-carte-expire.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W08, W274 | U16 U17 |
| `images-module-24/N24.1-abonnement-compte-sans-acces.html` | C. Lemoine · Administrateur d’une sélection | claude | W22 | U16 |
| `images-module-1d/images-module-24-N24.1-abonnement-compte-sans-acces.html` | C. Lemoine · Administrateur d’une sélection | copie | W22 | U16 |
| `images-module-1c/images-module-24-N24.1-abonnement-compte-sans-acces.html` | C. Lemoine · Administrateur d’une sélection | copie | W22 | U16 |
| `images-module-24/N24.1-abonnement-mandat-revoque.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W08, W274 | U16 U17 |
| `images-module-24/N24.1-abonnement-paiement-echoue.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W08, W274 | U16 U17 |
| `images-module-24/N24.1-abonnement-poste-reconnu.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W08, W274 | U16 U17 |
| `images-module-24/N24.1-abonnement-prix-annonce.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W08, W274 | U16 U17 |
| `images-module-24/N24.1-abonnement-resiliation-a-venir.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W08, W274 | U16 U17 |
| `images-module-24/N24.1-abonnement-suspension-annoncee.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W08, W274 | U16 U17 |
| `images-module-24/N24.1-abonnement-vue-de-l-administrateur.html` | L. Fontaine · Administrateur de tous les établissements | claude | W08, W274 | U16 U17 |
| `images-module-1d/images-module-24-N24.1-abonnement-vue-de-l-administrateur.html` | L. Fontaine · Administrateur de tous les établissements | copie | W08, W274 | U16 U17 |
| `images-module-1c/images-module-24-N24.1-abonnement-vue-de-l-administrateur.html` | L. Fontaine · Administrateur de tous les établissements | copie | W08, W274 | U16 U17 |
| `images-module-24/N24.3-fenetre-carte.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W08, W274 | U16 U17 |
| `images-module-24/N24.3-fenetre-code-incorrect.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W08, W274 | U16 U17 |
| `images-module-24/N24.3-fenetre-prelevement-sepa.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W08, W274 | U16 U17 |
| `images-module-24/N24.4-resilier-date-future.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W08, W274 | U16 U17 |
| `images-module-24/N24.4-resilier-fenetre.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W08, W274 | U16 U17 |
| `images-module-24/N24.4-resilier-refus-code.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W08, W274 | U16 U17 |

### Lot U28 (35 pages)

| Page | Compte | Façon | Changements | Points |
|---|---|---|---|---|
| `images-module-24/N24.4-resilier-refus-nom.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W08, W274 | U16 U17 |
| `images-module-24/N24.4-resilier-refus-poste-reconnu.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W08, W274 | U16 U17 |
| `images-module-25/N25.19-assistance-administrateur.html` | L. Fontaine · Administrateur de tous les établissements | claude | W08 | U16 |
| `images-module-1d/images-module-25-N25.19-assistance-administrateur.html` | L. Fontaine · Administrateur de tous les établissements | copie | W08 | U16 |
| `images-module-1c/images-module-25-N25.19-assistance-administrateur.html` | L. Fontaine · Administrateur de tous les établissements | copie | W08 | U16 |
| `images-module-25/N25.19-assistance-aucune.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W08 | U16 |
| `images-module-25/N25.19-assistance-demandee.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W08 | U16 |
| `images-module-25/N25.19-assistance-fermee.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W08 | U16 |
| `images-module-25/N25.19-assistance-incident.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W08 | U16 |
| `images-module-25/N25.19-assistance-pages-lues.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W08 | U16 |
| `images-module-25/N25.19-assistance-requisition-revelee.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W08 | U16 |
| `images-module-25/N25.20-opposition-arretee-par-un-autre-compte.html` | L. Fontaine · Administrateur de tous les établissements | claude | W08 | U16 |
| `images-module-1d/images-module-25-N25.20-opposition-arretee-par-un-autre-compte.html` | L. Fontaine · Administrateur de tous les établissements | copie | W08 | U16 |
| `images-module-1c/images-module-25-N25.20-opposition-arretee-par-un-autre-compte.html` | L. Fontaine · Administrateur de tous les établissements | copie | W08 | U16 |
| `images-module-25/N25.20-opposition-en-cours-administrateur.html` | L. Fontaine · Administrateur de tous les établissements | claude | W08 | U16 |
| `images-module-1d/images-module-25-N25.20-opposition-en-cours-administrateur.html` | L. Fontaine · Administrateur de tous les établissements | copie | W08 | U16 |
| `images-module-1c/images-module-25-N25.20-opposition-en-cours-administrateur.html` | L. Fontaine · Administrateur de tous les établissements | copie | W08 | U16 |
| `images-module-25/N25.20-opposition-en-cours.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W08 | U16 |
| `images-module-25/N25.20-opposition-opposee.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W08 | U16 |
| `images-module-25/N25.20-opposition-terminee.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W08 | U16 |
| `images-module-25/N25.20-opposition-transfert-en-cours.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W08 | U16 |
| `images-module-1d/images-module-26-E26.5-liste-achats-telephone.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | W149, W150 | U16 |
| `images-module-26/F26.2-dossier-fiche-echeance-maison-ferrand.html` | Claire D. · Propriétaire du cabinet | cabinet | W08, W22 | U16 |
| `images-module-26/F26.2-dossier-fiche-fiscalite-maison-ferrand.html` | Claire D. · Propriétaire du cabinet | cabinet | W08, W22 | U16 |
| `images-module-23/index.html` | — | galerie | W271, W272 | U17 |
| `images-module-1d/images-module-23-E23.1-fiche-facture-contestation.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | W104, W88 | U17 |
| `images-module-1d/images-module-23-E23.1-fiche-facture-fenetre-lien-cree.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | W210, W88 | U17 |
| `images-module-1d/images-module-23-E23.1-fiche-facture-fenetre-nouveau-lien.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | W210, W88 | U17 |
| `images-module-1d/images-module-23-E23.1-fiche-facture-paiement-en-attente.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | W211, W104, W88 | U17 |
| `images-module-1d/images-module-23-E23.1-fiche-facture-paiement-en-ligne-recu.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | W104, W88 | U17 |
| `images-module-1d/images-module-23-E23.1-fiche-facture-remboursement-a-noter.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | W212, W210, W88 | U17 |
| `images-module-1d/images-module-23-E23.1-lien-de-paiement-refus-compte-non-branche.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | W88 | U17 |
| `images-module-1d/images-module-23-E23.1-lien-de-paiement-refus-devis.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | W88 | U17 |
| `images-module-1d/images-module-23-E23.1-lien-de-paiement-refus-rien-a-payer.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | W88 | U17 |
| `images-module-1d/images-module-23-E23.3-facture-envoyer-par-e-mail-lien.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | W104, W88 | U17 |

### Lot U29 (35 pages)

| Page | Compte | Façon | Changements | Points |
|---|---|---|---|---|
| `images-module-1d/images-module-23-E23.3-facture-relancer-lien.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | W88 | U17 |
| `images-module-1d/images-module-23-E23.7-affecter-versement-du-prestataire-attente.html` | S. Haddad · Propriétaire · SAS Mobile Express | part | W213, W104, W88 | U17 |
| `images-module-1d/images-module-23-E23.7-affecter-versement-du-prestataire-charge.html` | S. Haddad · Propriétaire · SAS Mobile Express | part | W104, W88 | U17 |
| `images-module-1d/images-module-23-E23.7-affecter-versement-du-prestataire-choix.html` | S. Haddad · Propriétaire · SAS Mobile Express | part | W214, W104, W88 | U17 |
| `images-module-1d/images-module-23-E23.7-banque-versements-du-prestataire.html` | S. Haddad · Propriétaire · SAS Mobile Express | part | W215, W89, W210, W88 | U17 |
| `images-module-1d/images-module-23-E23.8-rembourser-paiement-en-ligne.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | W104, W88 | U17 |
| `images-module-1d/images-module-23-E23.8-rembourser-prerempli-depuis-la-facture.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | W216, W217, W88 | U17 |
| `images-module-1d/images-module-23-E23.9-a-faire-etablissement-proprietaire.html` | S. Haddad · Propriétaire · SAS Mobile Express | part | W218, W104, W88 | U17 |
| `images-module-1d/images-module-23-E23.9-a-faire-etablissement-responsable.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | W218, W104, W88 | U17 |
| `images-module-23/EM23.1-email-paiement-en-ligne-conteste.html` | — | claude | W219, W88 | U17 |
| `images-module-23/EM23.2-email-compte-a-reconnecter.html` | — | claude | W104, W88 | U17 |
| `images-module-23/EM23.3-email-alerte-de-securite-branche.html` | — | claude | W220, W104, W88 | U17 |
| `images-module-23/EM23.3-email-alerte-de-securite-coupe.html` | — | claude | W220, W104, W88 | U17 |
| `images-module-23/N23.1-compte-a-reconnecter.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W221, W222, W223, W224, W217, W88 | U17 |
| `images-module-1d/images-module-23-N23.1-compte-a-reconnecter.html` | S. Haddad · Propriétaire · SAS Mobile Express | copie | W221, W222, W223, W224, W217, W88 | U17 |
| `images-module-23/N23.1-compte-branche.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W221, W222, W223, W220, W210, W88 | U17 |
| `images-module-1d/images-module-23-N23.1-compte-branche.html` | S. Haddad · Propriétaire · SAS Mobile Express | copie | W221, W222, W223, W220, W210, W88 | U17 |
| `images-module-23/N23.1-compte-coupe-d-office.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W221, W222, W210, W88 | U17 |
| `images-module-1d/images-module-23-N23.1-compte-coupe-d-office.html` | S. Haddad · Propriétaire · SAS Mobile Express | copie | W221, W222, W210, W88 | U17 |
| `images-module-23/N23.1-compte-coupe.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W221, W222, W210, W88 | U17 |
| `images-module-1d/images-module-23-N23.1-compte-coupe.html` | S. Haddad · Propriétaire · SAS Mobile Express | copie | W221, W222, W210, W88 | U17 |
| `images-module-23/N23.1-compte-en-attente-de-verification.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W221, W222, W223, W217, W88 | U17 |
| `images-module-1d/images-module-23-N23.1-compte-en-attente-de-verification.html` | S. Haddad · Propriétaire · SAS Mobile Express | copie | W221, W222, W223, W217, W88 | U17 |
| `images-module-23/N23.1-compte-en-erreur.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W221, W222, W223, W217, W88 | U17 |
| `images-module-1d/images-module-23-N23.1-compte-en-erreur.html` | S. Haddad · Propriétaire · SAS Mobile Express | copie | W221, W222, W223, W217, W88 | U17 |
| `images-module-23/N23.1-compte-non-branche.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W221, W222, W210, W88 | U17 |
| `images-module-1d/images-module-23-N23.1-compte-non-branche.html` | S. Haddad · Propriétaire · SAS Mobile Express | copie | W221, W222, W210, W88 | U17 |
| `images-module-23/N23.1-compte-poste-reconnu.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W221, W222, W210, W88 | U17 |
| `images-module-1d/images-module-23-N23.1-compte-poste-reconnu.html` | S. Haddad · Propriétaire · SAS Mobile Express | copie | W221, W222, W210, W88 | U17 |
| `images-module-23/N23.1-compte-societe-suspendue.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W221, W222, W223, W220, W210, W88 | U17 |
| `images-module-1d/images-module-23-N23.1-compte-societe-suspendue.html` | S. Haddad · Propriétaire · SAS Mobile Express | copie | W221, W222, W223, W220, W210, W88 | U17 |
| `images-module-23/N23.1-compte-vue-du-responsable.html` | H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | W221, W222, W223, W220, W210, W88 | U17 |
| `images-module-23/N23.1-versements.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W222, W217, W88 | U17 |
| `images-module-1d/images-module-23-N23.1-versements.html` | S. Haddad · Propriétaire · SAS Mobile Express | copie | W222, W217, W88 | U17 |
| `images-module-23/N23.10-banque-versement-du-compte-de-la-societe.html` | S. Haddad · Propriétaire · SAS Mobile Express | nouveau | W225, W226, W227, W215, W228, W229, W230 | U17 |

### Lot U30 (35 pages)

| Page | Compte | Façon | Changements | Points |
|---|---|---|---|---|
| `images-module-23/N23.2-notifications-vide.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W222, W217, W88 | U17 |
| `images-module-1d/images-module-23-N23.2-notifications-vide.html` | S. Haddad · Propriétaire · SAS Mobile Express | copie | W222, W217, W88 | U17 |
| `images-module-23/N23.2-notifications.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W222, W217, W88 | U17 |
| `images-module-1d/images-module-23-N23.2-notifications.html` | S. Haddad · Propriétaire · SAS Mobile Express | copie | W222, W217, W88 | U17 |
| `images-module-23/N23.3-page-du-prestataire.html` | — | claude | W231, W232, W233, W234, W235, W104, W88 | U17 |
| `images-module-23/N23.3-page-publique-a-payer.html` | — | claude | W210, W88 | U17 |
| `images-module-23/N23.3-page-publique-en-attente.html` | — | claude | W104, W88 | U17 |
| `images-module-23/N23.3-page-publique-expiree.html` | — | claude | W88 | U17 |
| `images-module-23/N23.3-page-publique-indisponible.html` | — | claude | W88 | U17 |
| `images-module-23/N23.3-page-publique-introuvable.html` | — | claude | W88 | U17 |
| `images-module-23/N23.3-page-publique-payee.html` | — | claude | W88 | U17 |
| `images-module-23/N23.3-page-publique-reglee-autrement.html` | — | claude | W88 | U17 |
| `images-module-23/N23.4-retour-en-attente.html` | — | claude | W104, W88 | U17 |
| `images-module-23/N23.4-retour-refuse.html` | — | claude | W88 | U17 |
| `images-module-23/N23.4-retour-reussi.html` | — | claude | W104, W88 | U17 |
| `images-module-23/N23.6-fenetre-brancher-le-compte.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W221, W222, W236, W88 | U17 |
| `images-module-1d/images-module-23-N23.6-fenetre-brancher-le-compte.html` | S. Haddad · Propriétaire · SAS Mobile Express | copie | W221, W222, W236, W88 | U17 |
| `images-module-23/N23.6-fenetre-brancher-titulaire-refuse.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W221, W222, W217, W88 | U17 |
| `images-module-1d/images-module-23-N23.6-fenetre-brancher-titulaire-refuse.html` | S. Haddad · Propriétaire · SAS Mobile Express | copie | W221, W222, W217, W88 | U17 |
| `images-module-23/N23.6-fenetre-changer-le-secret.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W221, W222, W223, W220, W217, W88 | U17 |
| `images-module-1d/images-module-23-N23.6-fenetre-changer-le-secret.html` | S. Haddad · Propriétaire · SAS Mobile Express | copie | W221, W222, W223, W220, W217, W88 | U17 |
| `images-module-23/N23.6-fenetre-couper-le-compte.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W221, W222, W223, W220, W210, W88 | U17 |
| `images-module-1d/images-module-23-N23.6-fenetre-couper-le-compte.html` | S. Haddad · Propriétaire · SAS Mobile Express | copie | W221, W222, W223, W220, W210, W88 | U17 |
| `images-module-23/N23.6-fenetre-double-authentification.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W221, W222, W223, W220, W217, W88 | U17 |
| `images-module-1d/images-module-23-N23.6-fenetre-double-authentification.html` | S. Haddad · Propriétaire · SAS Mobile Express | copie | W221, W222, W223, W220, W217, W88 | U17 |
| `images-module-23/N23.7-page-introuvable.html` | S. Haddad · Propriétaire · SAS Mobile Express | claude | W88 | U17 |
| `images-module-1d/images-module-23-N23.7-page-introuvable.html` | S. Haddad · Propriétaire · SAS Mobile Express | copie | W88 | U17 |
| `images-module-23/N23.7-page-non-ouverte-a-votre-compte.html` | R. Diallo · Vendeur · SAS Mobile Express | claude | W88 | U17 |
| `images-module-1d/images-module-23-N23.7-page-non-ouverte-a-votre-compte.html` | R. Diallo · Vendeur · SAS Mobile Express | copie | W88 | U17 |
| `images-module-23/N23.8-compte-de-la-societe-branche.html` | S. Haddad · Propriétaire · SAS Mobile Express | nouveau | W237, W238, W239, W240, W241, W242, W243, W244, W220, W245, W246, W247 | U17 |
| `images-module-23/N23.8-compte-de-la-societe-non-branche.html` | S. Haddad · Propriétaire · SAS Mobile Express | nouveau | W248, W249, W239, W240, W241, W242, W243, W250, W251 | U17 |
| `images-module-23/N23.8-fenetre-brancher-le-compte-de-la-societe.html` | S. Haddad · Propriétaire · SAS Mobile Express | nouveau | W252, W253, W254, W255, W256, W257 | U17 |
| `images-module-23/N23.8-fenetre-couper-le-compte-de-la-societe.html` | S. Haddad · Propriétaire · SAS Mobile Express | nouveau | W258, W259, W260, W261 | U17 |
| `images-module-23/N23.9-paiement-en-ligne-compte-de-la-societe.html` | S. Haddad · Propriétaire · SAS Mobile Express | nouveau | W262, W263, W264, W265, W240, W241, W266, W221, W267, W244, W220, W245, W268, W269 | U17 |
| `images-module-23/R23.1-ventes-et-achats-clotures-paiement-en-ligne.html` | Claire D. · Propriétaire du cabinet | cabinet | W88 | U17 |

### Lot U31 (15 pages)

| Page | Compte | Façon | Changements | Points |
|---|---|---|---|---|
| `images-module-23/R23.1-ventes-et-achats-encaissements-paiement-en-ligne.html` | Inès B. · Membre du cabinet | cabinet | W167, W88 | U17 |
| `images-module-23/R23.2-banque-versement-du-prestataire-a-affecter.html` | Inès B. · Membre du cabinet | cabinet | W214, W270, W104, W88 | U17 |
| `images-module-23/R23.2-banque-versement-du-prestataire-affecte.html` | Inès B. · Membre du cabinet | cabinet | W104, W88 | U17 |
| `images-module-26b/F14.11a-R23.2-banque-versement-du-prestataire-affecte.html` | Inès B. · Membre du cabinet | copie | W104, W88 | U17 |
| `images-module-1d/images-module-24-E24.6-a-faire-changement-de-prix.html` | S. Haddad · Propriétaire · SAS Mobile Express | part | W89, W90, W276 | U17 |
| `images-module-1d/images-module-24-E24.6-a-faire-moyen-de-paiement.html` | S. Haddad · Propriétaire · SAS Mobile Express | part | W89, W90, W276 | U17 |
| `images-module-1d/images-module-24-E24.6-a-faire-retard-et-suspension.html` | S. Haddad · Propriétaire · SAS Mobile Express | part | W89, W90, W276 | U17 |
| `images-module-1d/images-module-24-E24.6-a-faire-vue-de-l-administrateur.html` | L. Fontaine · Administrateur · SAS Mobile Express | part | W89, W90, W276 | U17 |
| `images-module-1c/images-module-24-E24.6-a-faire-vue-de-l-administrateur.html` | L. Fontaine · Administrateur · SAS Mobile Express | copie | W89, W90, W276 | U17 |
| `images-module-1d/images-module-25-E25.2-societe-mise-en-demeure.html` | S. Haddad · Propriétaire · SAS Mobile Express | part | W89, W90, W276 | U17 |
| `images-module-1d/images-module-25-E25.2-societe-suspension-levee.html` | S. Haddad · Propriétaire · SAS Mobile Express | part | W89, W90, W276 | U17 |
| `images-module-1d/images-module-25-E25.7-etablissement-bandeau-suspendu.html` | S. Haddad · Propriétaire · SAS Mobile Express | part | W89, W90, W276 | U17 |
| `images-module-1d/images-module-25-E25.8-a-faire-actes-de-l-editeur-administrateur.html` | L. Fontaine · Administrateur · SAS Mobile Express | part | W89, W90, W276 | U17 |
| `images-module-1c/images-module-25-E25.8-a-faire-actes-de-l-editeur-administrateur.html` | L. Fontaine · Administrateur · SAS Mobile Express | copie | W89, W90, W276 | U17 |
| `images-module-1d/images-module-25-E25.8-a-faire-actes-de-l-editeur-proprietaire.html` | S. Haddad · Propriétaire · SAS Mobile Express | part | W89, W90, W276 | U17 |

## Catalogue des changements

| Id | Point | Étiquette | Changement | Règles | Pages | Erreurs |
|---|---|---|---|---|---:|---:|
| W01 | U01 | Changé | Changé · avatar du sélecteur « LP » → « LY » (Lyon · Presqu’île : deux premières lettres du code de l’établissement) | donnees-fixes-des-images.md l. 156 (QM92) | 13 | 13 |
| W02 | U01 | Changé | Changé · avatar du sélecteur « LL » → « LO » (Lorient · Location : deux premières lettres du code de l’établissement) | donnees-fixes-des-images.md l. 156 (QM92) | 26 | 26 |
| W03 | U01 | Changé | Changé · avatar du sélecteur « VH » → « VG » (Vannes · Hôtel du Golfe : deux premières lettres du code de l’établissement) | donnees-fixes-des-images.md l. 156 (QM92) | 60 | 60 |
| W04 | U01 | Changé | Changé · avatar du sélecteur « AL » → « AT » (ATELIER LEMOINE : deux premières lettres de la raison sociale sans sa forme, en capitales) | donnees-fixes-des-images.md l. 156 (QM92) | 5 | 5 |
| W05 | U01 | Changé | Changé · avatar du sélecteur « AC » → « AT » (ATELIER COLIN : deux premières lettres de la raison sociale sans sa forme, en capitales) | donnees-fixes-des-images.md l. 156 (QM92) | 1 | 1 |
| W06 | U01 | Changé | Changé · avatar du sélecteur « AR » → « AT » (ATELIER REY : deux premières lettres de la raison sociale sans sa forme, en capitales) | donnees-fixes-des-images.md l. 156 (QM92) | 1 | 1 |
| W07 | U01 | Changé | Changé · avatar du sélecteur « AM » → « AT » (ATELIER MOREL : deux premières lettres de la raison sociale sans sa forme, en capitales) | donnees-fixes-des-images.md l. 156 (QM92) | 97 | 97 |
| W08 | U16 | Retiré | Retiré · l’entrée « API et webhooks » du menu → aucune entrée (les autres entrées gardent leur ordre) ; partout où l’écran la nomme encore (texte d’une page de référence d’un menu), elle s’ôte aussi | api-et-webhooks.md l. 21 ; outillage.md l. 30 ; nouveau-piliqi.md l. 40 ; abonnements.md l. 35 | 178 | 0 |
| W09 | U02 | Changé | Changé · pastille « En retard », en orange → en rouge, sa couleur dans tout PILIQI (échéance passée : en rouge dès le lendemain (tableau-de-bord.md l. 55 et l. 64)) | ecrans.md l. 65 ; etude-u/etats-et-couleurs.md (QM94) ; donnees-fixes-des-images.md l. 160 | 11 | 11 |
| W10 | U08 | Données fixes | Données fixes · « TK-VGO-2027-007736 » → « TK-VGO-2027-004736 » ; « TK-VGO-2027-007737 » → « TK-VGO-2027-004737 » ; « TK-VGO-2027-007738 » → « TK-VGO-2027-004738 » ; « TK-VGO-2027-007739 » → « TK-VGO-2027-004739 » ; « TK-VGO-2027-007740 » → « TK-VGO-2027-004740 » ; « TK-VGO-2027-007741 » → « TK-VGO-2027-004741 » (tickets du 01/11/2027 de Vannes · Hôtel du Golfe, à leur place dans la série ; l’erreur d’ordre de E8.4-fiche-ticket-sejour, TK-VGO-2027-005198 du 30/11/2027, vient d’eux et part avec eux) | documents-de-vente.md l. 27 ; donnees-fixes-des-images.md l. 167 | 1 | 13 |
| W11 | U02 | Changé | Changé · pastille « Ouverte », en vert → en bleu, sa couleur dans tout PILIQI (pas encore close) | ecrans.md l. 65 ; etude-u/etats-et-couleurs.md (QM94) ; donnees-fixes-des-images.md l. 160 | 11 | 11 |
| W12 | U01 | Changé | Changé · avatar du sélecteur « FD » → « FE » (FERME DU VAL : deux premières lettres de la raison sociale sans sa forme, en capitales) | donnees-fixes-des-images.md l. 156 (QM92) | 1 | 1 |
| W13 | U01 | Changé | Changé · avatar du sélecteur « DD » → « DO » (DOMAINE DES CÈDRES : deux premières lettres de la raison sociale sans sa forme, en capitales) | donnees-fixes-des-images.md l. 156 (QM92) | 1 | 1 |
| W14 | U01 | Changé | Changé · avatar du sélecteur « HT » → « HO » (HOTEL DES TILLEULS : deux premières lettres de la raison sociale sans sa forme, en capitales) | donnees-fixes-des-images.md l. 156 (QM92) | 1 | 1 |
| W15 | U01 | Changé | Changé · avatar du sélecteur « MF » → « MA » (MAISON FERRAND : deux premières lettres de la raison sociale sans sa forme, en capitales) | donnees-fixes-des-images.md l. 156 (QM92) | 38 | 38 |
| W16 | U01 | Changé | Changé · avatar du sélecteur « ME » → « MO » (MOBILE EXPRESS : deux premières lettres de la raison sociale sans sa forme, en capitales) | donnees-fixes-des-images.md l. 156 (QM92) | 15 | 15 |
| W17 | U01 | Changé | Changé · avatar du sélecteur « BD » → « BR » (BRASSERIE DU QUAI : deux premières lettres de la raison sociale sans sa forme, en capitales) | donnees-fixes-des-images.md l. 156 (QM92) | 8 | 8 |
| W18 | U02 | Changé | Changé · pastille « À faire », en neutre → en orange, sa couleur dans tout PILIQI (reste à faire) | ecrans.md l. 65 ; etude-u/etats-et-couleurs.md (QM94) ; donnees-fixes-des-images.md l. 160 | 24 | 24 |
| W19 | U01 | Changé | Changé · avatar du sélecteur « GL » → « GA » (GARAGE LAMBERT : deux premières lettres de la raison sociale sans sa forme, en capitales) | donnees-fixes-des-images.md l. 156 (QM92) | 2 | 2 |
| W20 | U01 | Changé | Changé · avatar du sélecteur « LV » → « LI » (LIBRAIRIE VASSEUR : deux premières lettres de la raison sociale sans sa forme, en capitales) | donnees-fixes-des-images.md l. 156 (QM92) | 3 | 3 |
| W21 | U16 | Retiré | Retiré · « de confiance, jetons de l’API et adresses de webhook, acceptations des conditions » → « de confiance, acceptations des conditions » (le fichier de « Télécharger mes données » ne liste plus de jeton ni d’adresse de webhook) | api-et-webhooks.md l. 21 ; outillage.md l. 30 ; nouveau-piliqi.md l. 40 ; abonnements.md l. 35 ; connexion-et-securite.md l. 62 | 1 | 0 |
| W22 | U16 | Ajout | Ajout · à la fin de la bande, une ligne dit que l’éditeur ne retient pas l’API publique ni ses webhooks (décision du 15/12/2026, Q22.1 close) : ce que les lignes d’avant disent de l’API, de ses jetons, de ses webhooks ou de api-et-webhooks.md ne vaut plus ; FAC-MTR-2027-000412 est émise à l’écran et ACH-MTR-2027-000087 est reçue par la plateforme agréée (données fixes l. 169) ; les lignes d’avant ne sont pas réécrites | api-et-webhooks.md l. 21 ; outillage.md l. 30 ; nouveau-piliqi.md l. 40 ; abonnements.md l. 35 ; donnees-fixes-des-images.md l. 169 | 65 | 0 |
| W23 | U16 | Retiré | Retiré · « dernières connexions, jetons de l’API et adresses de webhook, acceptations des conditions » → « dernières connexions, acceptations des conditions » (le fichier de « Télécharger mes données » ne liste plus de jeton ni d’adresse de webhook) | api-et-webhooks.md l. 21 ; outillage.md l. 30 ; nouveau-piliqi.md l. 40 ; abonnements.md l. 35 ; connexion-et-securite.md l. 62 | 1 | 0 |
| W24 | U02 | Changé | Changé · pastille « En cours », en orange → en bleu, sa couleur dans tout PILIQI (commencé, pas fini, rien à faire tout de suite) | ecrans.md l. 65 ; etude-u/etats-et-couleurs.md (QM94) ; donnees-fixes-des-images.md l. 160 | 9 | 9 |
| W25 | U02 | Changé | Changé · pastille « Envoyé », en neutre → en bleu, sa couleur dans tout PILIQI (parti, la réponse du destinataire reste à venir) | ecrans.md l. 65 ; etude-u/etats-et-couleurs.md (QM94) ; donnees-fixes-des-images.md l. 160 | 9 | 9 |
| W26 | U05 | Changé | Changé · « SIRET 005 569 900 67341 » → « SIRET 005 569 900 00029 » (SIRET de Montreuil · Croix-de-Chavaux (MTR)) | registre.json, établissement MTR (m01.js, numeros-fictifs.json) | 28 | 28 |
| W27 | U02 | Changé | Changé · pastille « Expirée », en rouge → en neutre, sa couleur dans tout PILIQI (n’est plus valable, comme « Expiré ») | ecrans.md l. 65 ; etude-u/etats-et-couleurs.md (QM94) ; donnees-fixes-des-images.md l. 160 | 5 | 5 |
| W28 | U02 | Changé | Changé · pastille « Caution », en bleu → en neutre, sa couleur dans tout PILIQI (la caution bancaire remplace la retenue : rien à encaisser) | ecrans.md l. 65 ; etude-u/etats-et-couleurs.md (QM94) ; donnees-fixes-des-images.md l. 160 | 3 | 3 |
| W29 | U07 | Données fixes | Données fixes · « FAC-RRN-2026-000163 » → « FAC-RRN-2027-000041 » ; « FAC-RRN-2026-000177 » → « FAC-RRN-2027-000047 » ; « FAC-RRN-2026-000188 » → « FAC-RRN-2027-000044 » (numéros de 2027 des chantiers de Rennes) | donnees-fixes-des-images.md l. 157 (QM93) ; inscription-et-verification.md l. 48 (aucune opération commerciale réelle avant la validation) | 2 | 6 |
| W30 | U07 | Données fixes | Données fixes · « 05/11/2027 » → « 05/05/2028 » ; « 10/09/2027 » → « 30/04/2028 » ; « 12/11/2027 » → « 12/05/2028 » (dates des chantiers de Rennes en 2027 ; écran du 16/05/2028, jour illustratif de la l. 158) | donnees-fixes-des-images.md l. 157 et l. 158 (QM93) ; hebergement-chantiers-location.md l. 97 | 2 | 0 |
| W31 | U02 | Changé | Changé · pastille « Déposée », en bleu → en vert, sa couleur dans tout PILIQI (déposée auprès de l’administration ou de la plateforme : fait (comptabilite.md l. 80, facture-electronique.md l. 108 et l. 114)) | ecrans.md l. 65 ; etude-u/etats-et-couleurs.md (QM94) ; donnees-fixes-des-images.md l. 160 | 15 | 15 |
| W32 | U02 | Changé | Changé · pastille « Importée », en neutre → en vert, sa couleur dans tout PILIQI (entrée dans PILIQI : fait) | ecrans.md l. 65 ; etude-u/etats-et-couleurs.md (QM94) ; donnees-fixes-des-images.md l. 160 | 7 | 7 |
| W33 | U02 | Changé | Changé · pastille « À venir », en neutre → en bleu, sa couleur dans tout PILIQI (prévu, pas encore commencé) | ecrans.md l. 65 ; etude-u/etats-et-couleurs.md (QM94) ; donnees-fixes-des-images.md l. 160 | 3 | 3 |
| W34 | U02 | Changé | Changé · pastille « Préparée », en vert → en bleu, sa couleur dans tout PILIQI (prête, la validation ou le dépôt reste à venir) | ecrans.md l. 65 ; etude-u/etats-et-couleurs.md (QM94) ; donnees-fixes-des-images.md l. 160 | 1 | 1 |
| W35 | U02 | Changé | Changé · pastille « Suspendu », en neutre → en orange, sa couleur dans tout PILIQI (arrêté pour un temps) | ecrans.md l. 65 ; etude-u/etats-et-couleurs.md (QM94) ; donnees-fixes-des-images.md l. 160 | 1 | 1 |
| W36 | U02 | Changé | Changé · pastille « Reçue », en vert → en bleu, sa couleur dans tout PILIQI (arrivée, pas encore traitée (echanges-cabinet-client.md l. 17, donnees-personnelles.md l. 22)) | ecrans.md l. 65 ; etude-u/etats-et-couleurs.md (QM94) ; donnees-fixes-des-images.md l. 160 | 13 | 13 |
| W37 | U02 | Changé | Changé · pastille « Déposée », en orange → en vert, sa couleur dans tout PILIQI (déposée auprès de l’administration ou de la plateforme : fait (comptabilite.md l. 80, facture-electronique.md l. 108 et l. 114)) | ecrans.md l. 65 ; etude-u/etats-et-couleurs.md (QM94) ; donnees-fixes-des-images.md l. 160 | 1 | 1 |
| W38 | U02 | Changé | Changé · pastille « Préparée », en orange → en bleu, sa couleur dans tout PILIQI (prête, la validation ou le dépôt reste à venir) | ecrans.md l. 65 ; etude-u/etats-et-couleurs.md (QM94) ; donnees-fixes-des-images.md l. 160 | 4 | 4 |
| W39 | U02 | Changé | Changé · pastille « Validée », en orange → en vert, sa couleur dans tout PILIQI (validée : fait) | ecrans.md l. 65 ; etude-u/etats-et-couleurs.md (QM94) ; donnees-fixes-des-images.md l. 160 | 2 | 2 |
| W40 | U02 | Changé | Changé · pastille « Déposée », en neutre → en vert, sa couleur dans tout PILIQI (déposée auprès de l’administration ou de la plateforme : fait (comptabilite.md l. 80, facture-electronique.md l. 108 et l. 114)) | ecrans.md l. 65 ; etude-u/etats-et-couleurs.md (QM94) ; donnees-fixes-des-images.md l. 160 | 2 | 2 |
| W41 | U02 | Changé | Changé · pastille « Rejetée », en orange → en rouge, sa couleur dans tout PILIQI (rejetée par l’administration ou la plateforme (declaration-de-tva.md, facture-electronique.md l. 114)) | ecrans.md l. 65 ; etude-u/etats-et-couleurs.md (QM94) ; donnees-fixes-des-images.md l. 160 | 2 | 2 |
| W42 | U02 | Changé | Changé · pastille « À faire », en rouge → en orange, sa couleur dans tout PILIQI (reste à faire) | ecrans.md l. 65 ; etude-u/etats-et-couleurs.md (QM94) ; donnees-fixes-des-images.md l. 160 | 1 | 1 |
| W43 | U02 | Changé | Changé · pastille « Ouvert », en vert → en bleu, sa couleur dans tout PILIQI (pas encore clos) | ecrans.md l. 65 ; etude-u/etats-et-couleurs.md (QM94) ; donnees-fixes-des-images.md l. 160 | 17 | 17 |
| W44 | U02 | Changé | Changé · pastille « Brouillon », en orange → en neutre, sa couleur dans tout PILIQI (pas encore émis ni validé : rien ne compte encore (documents-de-vente.md l. 25)) | ecrans.md l. 65 ; etude-u/etats-et-couleurs.md (QM94) ; donnees-fixes-des-images.md l. 160 | 3 | 3 |
| W45 | U14 | Retiré | Retiré · le choix « Transfert » du filtre « Nature » (« Toutes Comptage Casse Transfert ») → « Toutes Comptage Casse » | achats-et-stock.md l. 119 (Q19.2 bis) ; societe-et-etablissements.md l. 96 | 3 | 0 |
| W46 | U14 | Ajout | Ajout · à la fin de la bande, une ligne dit que le transfert entre établissements des lignes d’avant (Q19.2 a) ne vaut plus : PILIQI n’en fait aucun ; les lignes d’avant ne sont pas réécrites | achats-et-stock.md l. 119 (Q19.2 bis) ; societe-et-etablissements.md l. 96 | 8 | 0 |
| W47 | U02 | Changé | Changé · pastille « Retiré », en rouge → en neutre, sa couleur dans tout PILIQI (retiré : n’a plus d’accès, rien à faire) | ecrans.md l. 65 ; etude-u/etats-et-couleurs.md (QM94) ; donnees-fixes-des-images.md l. 160 | 5 | 5 |
| W48 | U03 | Changé | Changé · colonne « État » : « Déposée », écrit sans pastille (1 ligne) → le même mot dans sa pastille verte (`fi-badge success`, ou la classe verte de la page) | ecrans.md l. 65 ; etude-u/etats-et-couleurs.md (QM94) ; donnees-fixes-des-images.md l. 160 | 4 | 4 |
| W49 | U03 | Changé | Changé · colonne « État » : « En préparation », écrit sans pastille (1 ligne) → le même mot dans sa pastille bleue (`fi-badge info`, ou la classe bleue de la page) | ecrans.md l. 65 ; etude-u/etats-et-couleurs.md (QM94) ; donnees-fixes-des-images.md l. 160 | 10 | 10 |
| W50 | U15 | Ajout | Ajout · à la fin de la bande, une ligne dit que les grands totaux du Z du jour suivent `caisse-et-clotures.md` l. 59 et l. 67 (grands totaux perpétuels après le dernier document du Z), et non la l. 65 (clôture d’un exercice) que cite la ligne d’avant de V47 ; la ligne d’avant n’est pas réécrite | caisse-et-clotures.md l. 59 et l. 67 | 6 | 0 |
| W51 | U03 | Changé | Changé · colonne « État » : « ouvert », écrit sans pastille (3 lignes) → le même mot dans sa pastille bleue (`fi-badge info`, ou la classe bleue de la page) | ecrans.md l. 65 ; etude-u/etats-et-couleurs.md (QM94) ; donnees-fixes-des-images.md l. 160 | 34 | 34 |
| W52 | U02 | Changé | Changé · pastille « Renvoyée », en rouge → en orange, sa couleur dans tout PILIQI (renvoyée pour être refaite) | ecrans.md l. 65 ; etude-u/etats-et-couleurs.md (QM94) ; donnees-fixes-des-images.md l. 160 | 2 | 2 |
| W53 | U02 | Changé | Changé · pastille « En cours », en neutre → en bleu, sa couleur dans tout PILIQI (commencé, pas fini, rien à faire tout de suite) | ecrans.md l. 65 ; etude-u/etats-et-couleurs.md (QM94) ; donnees-fixes-des-images.md l. 160 | 1 | 1 |
| W54 | U06 | Changé | Changé · « SIREN 009900119 » → « SIREN 009 900 119 » (écriture du sélecteur, comme sur toutes les autres pages) | pages du sélecteur « Cabinet Exemple » : SIREN 009 900 119 (390 pages), SIREN 009900119 (3 pages) | 3 | 3 |
| W55 | U02 | Changé | Changé · pastille « Pièce manquante », en rouge → en orange, sa couleur dans tout PILIQI (une pièce reste à déposer) | ecrans.md l. 65 ; etude-u/etats-et-couleurs.md (QM94) ; donnees-fixes-des-images.md l. 160 | 1 | 1 |
| W56 | U12 | Changé | Changé · en-tête du compte : « CD Claire D. Expert-comptable associée » → « CD Claire D. Propriétaire du cabinet », comme sur les autres écrans de l’espace du cabinet (rôle de son compte) | m01.js l. 143 ; donnees-fixes-des-images.md l. 47 | 3 | 3 |
| W57 | U02 | Changé | Changé · pastille « Refusée », en neutre → en rouge, sa couleur dans tout PILIQI (refusée : un refus, comme « Refusé ») | ecrans.md l. 65 ; etude-u/etats-et-couleurs.md (QM94) ; donnees-fixes-des-images.md l. 160 | 11 | 11 |
| W58 | U04 | Changé | Changé · pastille « Échue » → « Expirée », dans sa pastille grise (`fi-badge gray`, ou la classe neutre de la page) : une ouverture arrivée à son terme, ou une demande d’assistance pas prise dans les sept jours, n’est plus valable : « Expirée », comme ailleurs ; « Échue » reste le mot de la retenue de garantie à encaisser | ecrans.md l. 65 ; etude-u/etats-et-couleurs.md (QM94) ; donnees-fixes-des-images.md l. 160 | 4 | 4 |
| W59 | U02 | Changé | Changé · pastille « Désactivé », en neutre → en rouge, sa couleur dans tout PILIQI (coupé, comme « Révoqué » et « Désactivée ») | ecrans.md l. 65 ; etude-u/etats-et-couleurs.md (QM94) ; donnees-fixes-des-images.md l. 160 | 1 | 1 |
| W60 | U02 | Changé | Changé · pastille « Transmise », en bleu → en vert, sa couleur dans tout PILIQI (transmise : fait de notre côté) | ecrans.md l. 65 ; etude-u/etats-et-couleurs.md (QM94) ; donnees-fixes-des-images.md l. 160 | 1 | 1 |
| W61 | U02 | Changé | Changé · pastille « Ouverte », en orange → en bleu, sa couleur dans tout PILIQI (pas encore close) | ecrans.md l. 65 ; etude-u/etats-et-couleurs.md (QM94) ; donnees-fixes-des-images.md l. 160 | 2 | 2 |
| W62 | U02 | Changé | Changé · pastille « En cours », en vert → en bleu, sa couleur dans tout PILIQI (commencé, pas fini, rien à faire tout de suite) | ecrans.md l. 65 ; etude-u/etats-et-couleurs.md (QM94) ; donnees-fixes-des-images.md l. 160 | 1 | 1 |
| W63 | U02 | Changé | Changé · pastille « Terminée », en vert → en neutre, sa couleur dans tout PILIQI (finie, rien à faire) | ecrans.md l. 65 ; etude-u/etats-et-couleurs.md (QM94) ; donnees-fixes-des-images.md l. 160 | 2 | 2 |
| W64 | U02 | Changé | Changé · pastille « Suspendu », en rouge → en orange, sa couleur dans tout PILIQI (arrêté pour un temps) | ecrans.md l. 65 ; etude-u/etats-et-couleurs.md (QM94) ; donnees-fixes-des-images.md l. 160 | 1 | 1 |
| W65 | U03 | Changé | Changé · colonne « Statut » : « Validée », écrit sans pastille (6 lignes) → le même mot dans sa pastille verte (`fi-badge success`, ou la classe verte de la page) | ecrans.md l. 65 ; etude-u/etats-et-couleurs.md (QM94) ; donnees-fixes-des-images.md l. 160 | 1 | 1 |
| W66 | U03 | Changé | Changé · colonne « Statut » : « En stock », écrit sans pastille (18 lignes) → le même mot dans sa pastille verte (`fi-badge success`, ou la classe verte de la page) | ecrans.md l. 65 ; etude-u/etats-et-couleurs.md (QM94) ; donnees-fixes-des-images.md l. 160 | 5 | 5 |
| W67 | U03 | Changé | Changé · colonne « Statut » : « Réservé », écrit sans pastille (1 ligne) → le même mot dans sa pastille bleue (`fi-badge info`, ou la classe bleue de la page) | ecrans.md l. 65 ; etude-u/etats-et-couleurs.md (QM94) ; donnees-fixes-des-images.md l. 160 | 5 | 5 |
| W68 | U03 | Changé | Changé · colonne « Statut » : « Vendu », écrit sans pastille (27 lignes) → le même mot dans sa pastille grise (`fi-badge gray`, ou la classe neutre de la page) | ecrans.md l. 65 ; etude-u/etats-et-couleurs.md (QM94) ; donnees-fixes-des-images.md l. 160 | 5 | 5 |
| W69 | U03 | Changé | Changé · colonne « Statut » : « Attribuée à l’établissement », écrit sans pastille (1 ligne) → le même mot dans sa pastille verte (`fi-badge success`, ou la classe verte de la page) | ecrans.md l. 65 ; etude-u/etats-et-couleurs.md (QM94) ; donnees-fixes-des-images.md l. 160 | 24 | 24 |
| W70 | U03 | Changé | Changé · colonne « Statut » : « Déposée », écrit sans pastille (1 ligne) → le même mot dans sa pastille verte (`fi-badge success`, ou la classe verte de la page) | ecrans.md l. 65 ; etude-u/etats-et-couleurs.md (QM94) ; donnees-fixes-des-images.md l. 160 | 22 | 22 |
| W71 | U03 | Changé | Changé · colonne « Statut » : « Contestée », écrit sans pastille (1 ligne) → le même mot dans sa pastille orange (`fi-badge warning`, ou la classe orange de la page) | ecrans.md l. 65 ; etude-u/etats-et-couleurs.md (QM94) ; donnees-fixes-des-images.md l. 160 | 1 | 1 |
| W72 | U03 | Changé | Changé · colonne « Statut » : « Refusée », écrit sans pastille (1 ligne) → le même mot dans sa pastille rouge (`fi-badge danger`, ou la classe rouge de la page) | ecrans.md l. 65 ; etude-u/etats-et-couleurs.md (QM94) ; donnees-fixes-des-images.md l. 160 | 2 | 2 |
| W73 | U03 | Changé | Changé · colonne « Statut » : « Importée en charge », écrit sans pastille (1 ligne) → le même mot dans sa pastille verte (`fi-badge success`, ou la classe verte de la page) | ecrans.md l. 65 ; etude-u/etats-et-couleurs.md (QM94) ; donnees-fixes-des-images.md l. 160 | 1 | 1 |
| W74 | U03 | Changé | Changé · colonne « État » : « Rejetée », écrit sans pastille (1 ligne) → le même mot dans sa pastille rouge (`fi-badge danger`, ou la classe rouge de la page) | ecrans.md l. 65 ; etude-u/etats-et-couleurs.md (QM94) ; donnees-fixes-des-images.md l. 160 | 2 | 2 |
| W75 | U03 | Changé | Changé · colonne « État » : « Refusée », écrit sans pastille (1 ligne) → le même mot dans sa pastille rouge (`fi-badge danger`, ou la classe rouge de la page) | ecrans.md l. 65 ; etude-u/etats-et-couleurs.md (QM94) ; donnees-fixes-des-images.md l. 160 | 6 | 6 |
| W76 | U03 | Changé | Changé · colonne « État » : « ouvert », écrit sans pastille (2 lignes) → le même mot dans sa pastille bleue (`fi-badge info`, ou la classe bleue de la page) | ecrans.md l. 65 ; etude-u/etats-et-couleurs.md (QM94) ; donnees-fixes-des-images.md l. 160 | 1 | 1 |
| W77 | U03 | Changé | Changé · colonne « Statut » : « En stock », écrit sans pastille (5 lignes) → le même mot dans sa pastille verte (`fi-badge success`, ou la classe verte de la page) | ecrans.md l. 65 ; etude-u/etats-et-couleurs.md (QM94) ; donnees-fixes-des-images.md l. 160 | 1 | 1 |
| W78 | U03 | Changé | Changé · colonne « Statut » : « Vendu », écrit sans pastille (7 lignes) → le même mot dans sa pastille grise (`fi-badge gray`, ou la classe neutre de la page) | ecrans.md l. 65 ; etude-u/etats-et-couleurs.md (QM94) ; donnees-fixes-des-images.md l. 160 | 1 | 1 |
| W79 | U03 | Changé | Changé · colonne « Statut » : « En stock », écrit sans pastille (2 lignes) → le même mot dans sa pastille verte (`fi-badge success`, ou la classe verte de la page) | ecrans.md l. 65 ; etude-u/etats-et-couleurs.md (QM94) ; donnees-fixes-des-images.md l. 160 | 1 | 1 |
| W80 | U03 | Changé | Changé · colonne « Statut » : « Vendu », écrit sans pastille (2 lignes) → le même mot dans sa pastille grise (`fi-badge gray`, ou la classe neutre de la page) | ecrans.md l. 65 ; etude-u/etats-et-couleurs.md (QM94) ; donnees-fixes-des-images.md l. 160 | 1 | 1 |
| W81 | U03 | Changé | Changé · colonne « État » : « ouvert », écrit sans pastille (1 ligne) → le même mot dans sa pastille bleue (`fi-badge info`, ou la classe bleue de la page) | ecrans.md l. 65 ; etude-u/etats-et-couleurs.md (QM94) ; donnees-fixes-des-images.md l. 160 | 4 | 4 |
| W82 | U03 | Changé | Changé · colonne « État » : « Non transmise », écrit sans pastille (1 ligne) → le même mot dans sa pastille orange (`fi-badge warning`, ou la classe orange de la page) | ecrans.md l. 65 ; etude-u/etats-et-couleurs.md (QM94) ; donnees-fixes-des-images.md l. 160 | 1 | 1 |
| W83 | U03 | Changé | Changé · colonne « État » : « Relance automatique », écrit sans pastille (1 ligne) → le même mot dans sa pastille orange (`fi-badge warning`, ou la classe orange de la page) | ecrans.md l. 65 ; etude-u/etats-et-couleurs.md (QM94) ; donnees-fixes-des-images.md l. 160 | 1 | 1 |
| W84 | U03 | Changé | Changé · colonne « Statut » : « Importée », écrit sans pastille (1 ligne) → le même mot dans sa pastille verte (`fi-badge success`, ou la classe verte de la page) | ecrans.md l. 65 ; etude-u/etats-et-couleurs.md (QM94) ; donnees-fixes-des-images.md l. 160 | 2 | 2 |
| W85 | U03 | Changé | Changé · colonne « Statut » : « En litige », écrit sans pastille (1 ligne) → le même mot dans sa pastille orange (`fi-badge warning`, ou la classe orange de la page) | ecrans.md l. 65 ; etude-u/etats-et-couleurs.md (QM94) ; donnees-fixes-des-images.md l. 160 | 1 | 1 |
| W86 | U03 | Changé | Changé · colonne « Statut » : « Vendu », écrit sans pastille (9 lignes) → le même mot dans sa pastille grise (`fi-badge gray`, ou la classe neutre de la page) | ecrans.md l. 65 ; etude-u/etats-et-couleurs.md (QM94) ; donnees-fixes-des-images.md l. 160 | 1 | 1 |
| W87 | U03 | Changé | Changé · colonne « Statut » : « Déposée », écrit sans pastille (1 ligne) → « À valider », dans sa pastille orange (`fi-badge warning`, ou la classe orange de la page) | ecrans.md l. 65 ; etude-u/etats-et-couleurs.md (QM94) ; donnees-fixes-des-images.md l. 160 | 2 | 2 |
| W88 | U17 | Ajout | Ajout · à la fin de la bande, une ligne dit que l’éditeur accepte Stripe (décision du 15/12/2026, Q23.1 close) : « le prestataire » et « Prestataire de paiement (fictif) » des lignes d’avant sont Stripe ; sa page ne propose que la carte bancaire, Apple Pay et Google Pay compris (QP2), ni le paiement depuis la banque ni PayPal ; les lignes d’avant ne sont pas réécrites | integrations-et-paiement-en-ligne.md l. 17 et l. 18 (QP2) ; outillage.md l. 30 ; donnees-fixes-des-images.md l. 170 | 70 | 0 |
| W89 | U17 | Changé | Changé · « versements du prestataire à affecter » → « versements de Stripe à affecter » | integrations-et-paiement-en-ligne.md l. 17 et l. 18 (QP2) ; outillage.md l. 30 ; donnees-fixes-des-images.md l. 170 | 15 | 0 |
| W90 | U17 | Changé | Changé · « Notification du prestataire gardée » → « Notification de Stripe gardée » | integrations-et-paiement-en-ligne.md l. 17 et l. 18 (QP2) ; outillage.md l. 30 ; donnees-fixes-des-images.md l. 170 | 14 | 0 |
| W91 | U06 | Changé | Changé · « Fort-de-France Martinique » → « Fort-de-France · Martinique » (nom de l’établissement FDF de SAS Maison Ferrand (m01.js l. 102)) | registre.json (nom du registre : données fixes, m01.js) | 1 | 1 |
| W92 | U03 | Changé | Changé · colonne « État » : « Ouvert », écrit sans pastille (2 lignes) → le même mot dans sa pastille bleue (`fi-badge info`, ou la classe bleue de la page) | ecrans.md l. 65 ; etude-u/etats-et-couleurs.md (QM94) ; donnees-fixes-des-images.md l. 160 | 1 | 1 |
| W93 | U03 | Changé | Changé · colonne « Statut » : « En stock », écrit sans pastille (3 lignes) → le même mot dans sa pastille verte (`fi-badge success`, ou la classe verte de la page) | ecrans.md l. 65 ; etude-u/etats-et-couleurs.md (QM94) ; donnees-fixes-des-images.md l. 160 | 1 | 1 |
| W94 | U03 | Changé | Changé · colonne « Statut » : « Vendu », écrit sans pastille (4 lignes) → le même mot dans sa pastille grise (`fi-badge gray`, ou la classe neutre de la page) | ecrans.md l. 65 ; etude-u/etats-et-couleurs.md (QM94) ; donnees-fixes-des-images.md l. 160 | 1 | 1 |
| W95 | U03 | Changé | Changé · colonne « Statut » : « Brouillon », écrit sans pastille (2 lignes) → le même mot dans sa pastille grise (`fi-badge gray`, ou la classe neutre de la page) | ecrans.md l. 65 ; etude-u/etats-et-couleurs.md (QM94) ; donnees-fixes-des-images.md l. 160 | 1 | 1 |
| W96 | U03 | Changé | Changé · colonne « Statut » : « Payée », écrit sans pastille (22 lignes) → le même mot dans sa pastille verte (`fi-badge success`, ou la classe verte de la page) | ecrans.md l. 65 ; etude-u/etats-et-couleurs.md (QM94) ; donnees-fixes-des-images.md l. 160 | 1 | 1 |
| W97 | U04 | Changé | Changé · pastille « Déposée » → « À valider », dans sa pastille orange (`fi-badge warning`, ou la classe orange de la page) : une note de frais déposée par un salarié et pas encore validée est « À valider » | ecrans.md l. 65 ; etude-u/etats-et-couleurs.md (QM94) ; donnees-fixes-des-images.md l. 160 | 7 | 7 |
| W98 | U04 | Changé | Changé · « Échue Non prise dans les sept jours · le 01/12/2027 » → « Expirée Non prise dans les sept jours · le 01/12/2027 » (même mot que la pastille) | ecrans.md l. 65 ; etude-u/etats-et-couleurs.md (QM94) ; donnees-fixes-des-images.md l. 160 | 1 | 0 |
| W99 | U04 | Changé | Changé · « Accès échu » → « Accès expiré » ; « Échue le 01/12/2027 » → « Expirée le 01/12/2027 » (même mot que la pastille) | ecrans.md l. 65 ; etude-u/etats-et-couleurs.md (QM94) ; donnees-fixes-des-images.md l. 160 | 1 | 0 |
| W100 | U05 | Changé | Changé · fournisseur Cabinet Exemple : « 00289883118175 » → « 00990011900018 » ; « FR67002898831 » → « FR36009900119 » (SIRET de Cabinet Exemple · Lyon 2e, son établissement qui facture, et n° de TVA de la société) | société CAB (m01.js l. 84 et l. 85, SIREN 009 900 119) et établissement CAB (m01.js l. 107, SIRET 00990011900018) ; donnees-fixes-des-images.md l. 114 | 1 | 1 |
| W101 | U08 | Données fixes | Données fixes · « FAC-MTR-2027-000391 du 22/10/2027 » → « FAC-MTR-2027-000391 du 23/10/2027 » | donnees-fixes-des-images.md l. 124 | 2 | 2 |
| W102 | U05 | Changé | Changé · « 000 996 538 » → « 009 900 119 » (SIREN de Cabinet Exemple) | registre.json, société CAB (m01.js, numeros-fictifs.json) | 1 | 1 |
| W103 | U05 | Changé | Changé · « SIREN 009 900 028 » → « SIREN 001 122 332 » (SIREN de SAS Atelier Morel, dossier 0427) | registre.json, société 0427 (m01.js, numeros-fictifs.json) | 3 | 3 |
| W104 | U17 | Changé | Changé · « Prestataire de paiement (fictif) » → « Stripe », partout où l’écran le nomme encore (1 fois) | integrations-et-paiement-en-ligne.md l. 17 et l. 18 (QP2) ; outillage.md l. 30 ; donnees-fixes-des-images.md l. 170 | 26 | 0 |
| W105 | U05 | Changé | Changé · fournisseur Cabinet Exemple : « 00808555768411 » → « 00990011900018 » ; « FR87008085557 » → « FR36009900119 » (SIRET de Cabinet Exemple · Lyon 2e, son établissement qui facture, et n° de TVA de la société) | société CAB (m01.js l. 84 et l. 85, SIREN 009 900 119) et établissement CAB (m01.js l. 107, SIRET 00990011900018) ; donnees-fixes-des-images.md l. 114 | 1 | 1 |
| W106 | U06 | Changé | Changé · « SIREN 527 340 910 » → « SIREN 005 273 412 » (SIREN fictif de Garage Lemoine (donnees-fixes-des-images.md l. 167)) | catalogue.md l. 20 (clé de Luhn du SIREN, et du SIRET) ; demonstration.md l. 33 et l. 35 (chaque numéro avec sa clé juste) ; donnees-fixes-des-images.md l. 167 | 1 | 2 |
| W107 | U06 | Changé | Changé · « SIREN 402 118 530 » → « SIREN 004 021 192 » (SIREN fictif d’Atelier du Port (donnees-fixes-des-images.md l. 167)) | catalogue.md l. 20 (clé de Luhn du SIREN, et du SIRET) ; demonstration.md l. 33 et l. 35 (chaque numéro avec sa clé juste) ; donnees-fixes-des-images.md l. 167 | 1 | 2 |
| W108 | U07 | Données fixes | Données fixes · « DEV-RRN-2026-000040 » → « DEV-RRN-2027-000050 » ; « DEV-RRN-2026-000064 » → « DEV-RRN-2027-000051 » ; « DEV-RRN-2026-000058 » → « DEV-RRN-2027-000053 » ; « DEV-RRN-2026-000071 » → « DEV-RRN-2027-000054 » (numéros de 2027 des chantiers de Rennes) | donnees-fixes-des-images.md l. 157 (QM93) ; inscription-et-verification.md l. 48 (aucune opération commerciale réelle avant la validation) | 3 | 12 |
| W109 | U07 | Données fixes | Données fixes · « 05/11/2026 » → « 05/05/2027 » ; « 10/09/2026 » → « 30/04/2027 » ; « 12/11/2026 » → « 12/05/2027 » (dates des chantiers de Rennes en 2027 ; écran du 03/12/2027) | donnees-fixes-des-images.md l. 157 et l. 158 (QM93) ; hebergement-chantiers-location.md l. 97 | 3 | 0 |
| W110 | U07 | Données fixes | Données fixes · « 15 000,00 € 15 000,00 € 750,00 € 15/03/2026 Soldé » → « 15 000,00 € 14 250,00 € 750,00 € 26/04/2027 Réceptionné » ; « Retenues échues 1 940,00 € » → « Retenues échues 0,00 € » ; « Retenues à encaisser 4 870,00 € » → « Retenues à encaisser 5 140,00 € » (au 03/12/2027, aucune retenue de ces chantiers n’est échue ni soldée ; la retenue de M. Kerven, pas encore due, n’est pas encore payée ; celle de Mme Dubreuil, sous opposition, n’est plus « à encaisser » ; à encaisser : 600,00 + 1 240,00 + 1 850,00 + 700,00 + 750,00 = 5 140,00 €) | donnees-fixes-des-images.md l. 157 (QM93) ; hebergement-chantiers-location.md l. 97 et l. 98 | 3 | 0 |
| W111 | U07 | Données fixes | Données fixes · « DEV-RRN-2026-000058 » → « DEV-RRN-2027-000053 » ; « DEV-RRN-2026-000071 » → « DEV-RRN-2027-000054 » (numéros de 2027 des chantiers de Rennes) | donnees-fixes-des-images.md l. 157 (QM93) ; inscription-et-verification.md l. 48 (aucune opération commerciale réelle avant la validation) | 1 | 2 |
| W112 | U07 | Données fixes | Données fixes · « 05/11/2026 » → « 05/05/2027 » ; « 12/11/2026 » → « 12/05/2027 » (dates des chantiers de Rennes en 2027 ; écran du 03/12/2027) | donnees-fixes-des-images.md l. 157 et l. 158 (QM93) ; hebergement-chantiers-location.md l. 97 | 1 | 0 |
| W113 | U07 | Données fixes | Données fixes · « Retenues échues 1 940,00 € » → « Retenues échues 0,00 € » ; « Retenues à encaisser 4 870,00 € » → « Retenues à encaisser 5 140,00 € » (au 03/12/2027, aucune retenue de ces chantiers n’est échue ni soldée ; la retenue de M. Kerven, pas encore due, n’est pas encore payée ; celle de Mme Dubreuil, sous opposition, n’est plus « à encaisser » ; à encaisser : 600,00 + 1 240,00 + 1 850,00 + 700,00 + 750,00 = 5 140,00 €) | donnees-fixes-des-images.md l. 157 (QM93) ; hebergement-chantiers-location.md l. 97 et l. 98 | 1 | 0 |
| W114 | U07 | Données fixes | Données fixes · « DEV-RRN-2026-000058 » → « DEV-RRN-2027-000053 » ; « DEC-2026-31877 » → « DEC-2027-48120 » (numéros de 2027 des chantiers de Rennes) | donnees-fixes-des-images.md l. 157 (QM93) ; inscription-et-verification.md l. 48 (aucune opération commerciale réelle avant la validation) | 1 | 1 |
| W115 | U07 | Données fixes | Données fixes · « du 01/01/2026 au 31/12/2026 » → « du 01/01/2027 au 31/12/2027 » ; « 20/01/2026 » → « 25/03/2027 » ; « 09/02/2026 » → « 12/04/2027 » ; « 05/11/2026 » → « 05/05/2027 » ; « 05/11/2027 » → « 05/05/2028 » (dates des chantiers de Rennes en 2027 ; écran du 03/12/2027) | donnees-fixes-des-images.md l. 157 et l. 158 (QM93) ; hebergement-chantiers-location.md l. 97 | 1 | 0 |
| W116 | U07 | Données fixes | Données fixes · « échue depuis le 05/11/2027 » → « due le 05/05/2028 » ; « Situation Échue » → « Situation Pas encore due » (au 03/12/2027, aucune retenue de ces chantiers n’est échue ni soldée ; la retenue de M. Kerven, pas encore due, n’est pas encore payée ; celle de Mme Dubreuil, sous opposition, n’est plus « à encaisser » ; à encaisser : 600,00 + 1 240,00 + 1 850,00 + 700,00 + 750,00 = 5 140,00 €) | donnees-fixes-des-images.md l. 157 (QM93) ; hebergement-chantiers-location.md l. 97 et l. 98 | 1 | 0 |
| W117 | U07 | Données fixes | Données fixes · « DEV-RRN-2026-000071 » → « DEV-RRN-2027-000054 » ; « DEC-2026-31877 » → « DEC-2027-48120 » (numéros de 2027 des chantiers de Rennes) | donnees-fixes-des-images.md l. 157 (QM93) ; inscription-et-verification.md l. 48 (aucune opération commerciale réelle avant la validation) | 2 | 2 |
| W118 | U07 | Données fixes | Données fixes · « du 01/01/2026 au 31/12/2026 » → « du 01/01/2027 au 31/12/2027 » ; « 02/03/2026 » → « 29/03/2027 » ; « 16/03/2026 » → « 19/04/2027 » ; « 12/11/2026 » → « 12/05/2027 » ; « 12/11/2027 » → « 12/05/2028 » (dates des chantiers de Rennes en 2027 ; écran du 03/12/2027) | donnees-fixes-des-images.md l. 157 et l. 158 (QM93) ; hebergement-chantiers-location.md l. 97 | 1 | 0 |
| W119 | U07 | Données fixes | Données fixes · « Situation Échue » → « Situation Pas encore due » (au 03/12/2027, aucune retenue de ces chantiers n’est échue ni soldée ; la retenue de M. Kerven, pas encore due, n’est pas encore payée ; celle de Mme Dubreuil, sous opposition, n’est plus « à encaisser » ; à encaisser : 600,00 + 1 240,00 + 1 850,00 + 700,00 + 750,00 = 5 140,00 €) | donnees-fixes-des-images.md l. 157 (QM93) ; hebergement-chantiers-location.md l. 97 et l. 98 | 2 | 0 |
| W120 | U07 | Données fixes | Données fixes · « DEV-RRN-2026-000064 » → « DEV-RRN-2027-000051 » ; « DEC-2026-31877 » → « DEC-2027-48120 » (numéros de 2027 des chantiers de Rennes) | donnees-fixes-des-images.md l. 157 (QM93) ; inscription-et-verification.md l. 48 (aucune opération commerciale réelle avant la validation) | 3 | 3 |
| W121 | U07 | Données fixes | Données fixes · « du 01/01/2026 au 31/12/2026 » → « du 01/01/2027 au 31/12/2027 » ; « 11/02/2026 » → « 24/03/2027 » ; « 23/02/2026 » → « 05/04/2027 » ; « 10/09/2026 » → « 30/04/2027 » ; « 10/09/2027 » → « 30/04/2028 » (dates des chantiers de Rennes en 2027 ; écran du 16/05/2028, jour illustratif de la l. 158) | donnees-fixes-des-images.md l. 157 et l. 158 (QM93) ; hebergement-chantiers-location.md l. 97 | 1 | 0 |
| W122 | U07 | Données fixes | Données fixes · « du 01/01/2026 au 31/12/2026 » → « du 01/01/2027 au 31/12/2027 » ; « 11/02/2026 » → « 24/03/2027 » ; « 23/02/2026 » → « 05/04/2027 » ; « 10/09/2026 » → « 30/04/2027 » ; « 10/09/2027 » → « 30/04/2028 » (dates des chantiers de Rennes en 2027 ; écran du 03/12/2027) | donnees-fixes-des-images.md l. 157 et l. 158 (QM93) ; hebergement-chantiers-location.md l. 97 | 2 | 0 |
| W123 | U07 | Données fixes | Données fixes · « du 01/01/2026 au 31/12/2026 » → « du 01/01/2027 au 31/12/2027 » ; « 02/03/2026 » → « 29/03/2027 » ; « 16/03/2026 » → « 19/04/2027 » ; « 12/11/2026 » → « 12/05/2027 » ; « 12/11/2027 » → « 12/05/2028 » (dates des chantiers de Rennes en 2027 ; écran du 16/05/2028, jour illustratif de la l. 158) | donnees-fixes-des-images.md l. 157 et l. 158 (QM93) ; hebergement-chantiers-location.md l. 97 | 1 | 0 |
| W124 | U07 | Données fixes | Données fixes · « DEV-RRN-2026-000040 » → « DEV-RRN-2027-000050 » ; « DEC-2026-31877 » → « DEC-2027-48120 » (numéros de 2027 des chantiers de Rennes) | donnees-fixes-des-images.md l. 157 (QM93) ; inscription-et-verification.md l. 48 (aucune opération commerciale réelle avant la validation) | 1 | 1 |
| W125 | U07 | Données fixes | Données fixes · « du 01/01/2026 au 31/12/2026 » → « du 01/01/2027 au 31/12/2027 » ; « 07/01/2026 » → « 22/03/2027 » ; « 19/01/2026 » → « 29/03/2027 » ; « 15/03/2026 » → « 26/04/2027 » ; « 15/03/2027 » → « 26/04/2028 » ; « 16/03/2027 » → « 27/04/2028 » (dates des chantiers de Rennes en 2027 ; écran du 16/05/2028, jour illustratif de la l. 158) | donnees-fixes-des-images.md l. 157 et l. 158 (QM93) ; hebergement-chantiers-location.md l. 97 | 1 | 0 |
| W126 | U07 | Données fixes | Données fixes · « FAC-RRN-2026-000177 » → « FAC-RRN-2027-000047 » ; « FAC-RRN-2026-000188 » → « FAC-RRN-2027-000044 » (numéros de 2027 des chantiers de Rennes) | donnees-fixes-des-images.md l. 157 (QM93) ; inscription-et-verification.md l. 48 (aucune opération commerciale réelle avant la validation) | 3 | 6 |
| W127 | U07 | Données fixes | Données fixes · « 05/11/2027 » → « 05/05/2028 » ; « 12/11/2027 » → « 12/05/2028 » (dates des chantiers de Rennes en 2027 ; écran du 16/05/2028, jour illustratif de la l. 158) | donnees-fixes-des-images.md l. 157 et l. 158 (QM93) ; hebergement-chantiers-location.md l. 97 | 3 | 0 |
| W128 | U07 | Retiré | Retiré · la carte « Retenue de garantie échue : à encaisser. (2) » de « À faire » → aucune carte (au 03/12/2027, aucune retenue de Rennes n’est échue) ; « Tout 11 » → « Tout 10 » ; « En attente 7 » → « En attente 6 » | donnees-fixes-des-images.md l. 157 (QM93) ; tableau-de-bord.md l. 39 (jamais avant son échéance) | 1 | 0 |
| W129 | U07 | Données fixes | Données fixes · « Retenues à encaisser 4 870,00 € dont 1 940,00 € échues » → « Retenues à encaisser 5 140,00 € dont 0,00 € échues » (même compte que la liste des chantiers N8.3 corrigée) | donnees-fixes-des-images.md l. 157 (QM93) ; hebergement-chantiers-location.md l. 97 et l. 98 | 1 | 0 |
| W130 | U07 | Données fixes | Données fixes · « DEV-RRN-2026-000071 » → « DEV-RRN-2027-000054 » ; « FAC-RRN-2026-000188 » → « FAC-RRN-2027-000044 » (numéros de 2027 des chantiers de Rennes) | donnees-fixes-des-images.md l. 157 (QM93) ; inscription-et-verification.md l. 48 (aucune opération commerciale réelle avant la validation) | 1 | 3 |
| W131 | U07 | Données fixes | Données fixes · « 12/11/2027 » → « 12/05/2028 » ; « 30/10/2026 » → « 03/05/2027 » ; « 29/11/2026 » → « 02/06/2027 » ; « 20/11/2026 » → « 20/05/2027 » (dates des chantiers de Rennes en 2027 ; écran du 16/05/2028, jour illustratif de la l. 158) | donnees-fixes-des-images.md l. 157 et l. 158 (QM93) ; hebergement-chantiers-location.md l. 97 | 1 | 0 |
| W132 | U08 | Données fixes | Données fixes · « 26/11/2027 Avoir fournisseur AVF-MTR-2027-000008 -1 » → « 26/11/2027 Ticket TK-MTR-2027-008098 -1 » (l’avoir AVF-MTR-2027-000008 est du 26/10/2027 et ne touche pas ce produit) | donnees-fixes-des-images.md l. 154 | 1 | 1 |
| W133 | U08 | Données fixes | Données fixes · « FAC-MTR-2027-000385 » → « FAC-MTR-2027-000399 », à chaque mention ; « Émise le 15/11/2027 à 10:40 » → « Émise le 30/11/2027 à 10:40 » (l’export à Sunrise Trading Ltd ; FAC-MTR-2027-000385 est d’Opérateur Mobile Exemple) | donnees-fixes-des-images.md l. 124 et l. 167 | 3 | 9 |
| W134 | U08 | Données fixes | Données fixes · « FAC-MTR-2027-000385 » → « FAC-MTR-2027-000262 », à chaque mention ; « Émise le 29/10/2027 à 10:40 » → « Émise le 06/07/2027 à 10:40 » (l’export à Sunrise Trading Ltd sans preuve de sortie ; FAC-MTR-2027-000385 est d’Opérateur Mobile Exemple) | donnees-fixes-des-images.md l. 124 et l. 167 ; territoires-et-ventes-hors-de-france.md l. 85 | 1 | 3 |
| W135 | U08 | Données fixes | Données fixes · « FAC-RRN-2027-000124 SCI Les Lilas 17/09/2027 » → « FAC-RRN-2027-000124 SCI Les Lilas 14/09/2027 » (avant FAC-RRN-2027-000131 du 15/09/2027 ; l’erreur d’ordre de E8.4-fiche-facture-chantier vient de cette date et part avec elle) | documents-de-vente.md l. 27 ; donnees-fixes-des-images.md l. 167 | 3 | 3 |
| W136 | U09 | Données fixes | Données fixes · « Payé le 15/12/2027 » → « Payé le 03/12/2027 » ; « 2777 déposée le 12/01/2028 » → « 2777 déposée le 03/12/2027 » | donnees-fixes-des-images.md l. 164 | 1 | 2 |
| W137 | U09 | Données fixes | Données fixes · « Déposée le 10/12/2027 » → « À déposer avant le 15/12/2027 » (DSN de novembre de Montreuil, préparée, pas encore déposée au 03/12/2027) | donnees-fixes-des-images.md l. 163 | 1 | 1 |
| W138 | U09 | Données fixes | Données fixes · « Déposée le 10/12/2027 » → « À déposer avant le 15/12/2027 » (DSN de novembre de Montreuil, pas encore déposée au 03/12/2027) | donnees-fixes-des-images.md l. 163 | 1 | 1 |
| W139 | U09 | Données fixes | Données fixes · « personne n’a vendu ni encaissé le 05/12/2027 » → « personne n’a vendu ni encaissé le 28/11/2027 » (le dimanche 28/11/2027, dont le Z est à zéro), avec la journée choisie dans l’écran | donnees-fixes-des-images.md l. 112 et l. 165 | 1 | 1 |
| W140 | U09 | Données fixes | Données fixes · « Déposée le 10/12/2027 » → « À déposer avant le 15/12/2027 » (DSN de novembre de Vincennes, pas encore déposée au 03/12/2027) | donnees-fixes-des-images.md l. 163 | 6 | 6 |
| W141 | U09 | Données fixes | Données fixes · « Paiement reçu le 06/12/2027 » → « Paiement reçu le 03/12/2027 » | donnees-fixes-des-images.md l. 165 | 1 | 1 |
| W142 | U09 | Données fixes | Données fixes · « E-mail envoyé le 05/12/2027 » → « E-mail envoyé le 03/12/2027 », et la date de l’opposition au 03/12/2027 | donnees-fixes-des-images.md l. 165 | 1 | 1 |
| W143 | U09 | Données fixes | Données fixes · « E-mail envoyé le 11/12/2027 » → « E-mail envoyé le 03/12/2027 » | donnees-fixes-des-images.md l. 165 | 1 | 1 |
| W144 | U09 | Données fixes | Données fixes · « E-mail envoyé le 11/12/2027 » → « E-mail envoyé le 03/12/2027 », comme N25.10 (« depuis le 03/12/2027 ») | donnees-fixes-des-images.md l. 165 | 1 | 1 |
| W145 | U10 | Changé | Changé · onglet « Tous 9 » → « Tous 10 » : l’onglet compte les 10 lignes de la liste entière | ecrans.md l. 65 (une liste annonce ce qu’elle montre) | 1 | 1 |
| W146 | U10 | Changé | Changé · « Affichage de 1 à 10 sur 10 » → « Affichage de 1 à 2 sur 2 » : le compteur compte les 2 lignes de la liste (à recompter par script sur la page corrigée) | ecrans.md l. 65 (une liste annonce ce qu’elle montre) ; QM95, option a (le nombre du compteur d’un écran de la maquette unique suit ses lignes) | 1 | 1 |
| W147 | U10 | Changé | Changé · « Affichage de 1 à 10 sur 10 » → « Affichage de 1 à 11 sur 11 » : le compteur compte les 11 lignes de la liste (à recompter par script sur la page corrigée) | ecrans.md l. 65 (une liste annonce ce qu’elle montre) ; QM95, option a (le nombre du compteur d’un écran de la maquette unique suit ses lignes) | 5 | 5 |
| W148 | U10 | Changé | Changé · « Affichage de 1 à 5 sur 5 » → « Affichage de 1 à 9 sur 9 » : le compteur compte les 9 lignes de la liste (à recompter par script sur la page corrigée) | ecrans.md l. 65 (une liste annonce ce qu’elle montre) ; QM95, option a (le nombre du compteur d’un écran de la maquette unique suit ses lignes) | 1 | 1 |
| W149 | U16 | Changé | Changé · « Toutes Saisie manuelle Récupérée automatiquement (API) Créée par le livre de police » → « Toutes Saisie manuelle Reçue par la plateforme agréée Créée par le livre de police » | api-et-webhooks.md l. 21 ; outillage.md l. 30 ; nouveau-piliqi.md l. 40 ; abonnements.md l. 35 ; facture-electronique.md l. 39 (import d’une facture reçue) ; comme F22.1-E9.6-factures-d-achat-recue-par-la-plateforme-agreee ; donnees-fixes-des-images.md l. 169 | 12 | 0 |
| W150 | U16 | Changé | Changé · « ACH-MTR-2027-000087 Récupérée par API » → « ACH-MTR-2027-000087 Reçue par la plateforme agréée » | api-et-webhooks.md l. 21 ; outillage.md l. 30 ; nouveau-piliqi.md l. 40 ; abonnements.md l. 35 ; facture-electronique.md l. 39 (import d’une facture reçue) ; comme F22.1-E9.6-factures-d-achat-recue-par-la-plateforme-agreee ; donnees-fixes-des-images.md l. 169 | 11 | 0 |
| W151 | U10 | Changé | Changé · « Affichage de 1 à 1 sur 1 » → « Affichage de 1 à 3 sur 3 » : le compteur compte les 3 lignes de la liste (à recompter par script sur la page corrigée) | ecrans.md l. 65 (une liste annonce ce qu’elle montre) ; QM95, option a (le nombre du compteur d’un écran de la maquette unique suit ses lignes) | 1 | 1 |
| W152 | U10 | Changé | Changé · « Affichage de 1 à 9 sur 9 » → « Affichage de 1 à 18 sur 18 » : le compteur compte les 18 lignes de la liste (à recompter par script sur la page corrigée) | ecrans.md l. 65 (une liste annonce ce qu’elle montre) ; QM95, option a (le nombre du compteur d’un écran de la maquette unique suit ses lignes) | 1 | 1 |
| W153 | U11 | Changé | Changé · journal remis dans l’ordre des dates, du plus récent au plus ancien, comme il l’annonce : « 03/12/2027 10:05 » (Facture rejetée redéposée, ligne 4) ; « 15/01/2027 12:00 » (Compte créé, ligne 14) → chaque ligne à la place de sa date et de son heure ; les lignes gardent leurs textes (affichage seul) | ecrans.md (une liste suit l’ordre qu’elle annonce) ; QM95, option a (les lignes ajoutées à un écran de la maquette unique se rangent à leur place) | 1 | 2 |
| W154 | U10 | Changé | Changé · onglet « Tous 6 » → « Tous 7 » : l’onglet compte les 7 lignes de la liste entière | ecrans.md l. 65 (une liste annonce ce qu’elle montre) ; QM95, option a (le nombre du compteur d’un écran de la maquette unique suit ses lignes) | 1 | 1 |
| W155 | U10 | Changé | Changé · « Affichage de 1 à 6 sur 6 » → « Affichage de 1 à 8 sur 8 » : le compteur compte les 8 lignes de la liste (à recompter par script sur la page corrigée) | ecrans.md l. 65 (une liste annonce ce qu’elle montre) ; QM95, option a (le nombre du compteur d’un écran de la maquette unique suit ses lignes) | 2 | 2 |
| W156 | U10 | Changé | Changé · « Affichage de 1 à 9 sur 9 » → « Affichage de 1 à 28 sur 28 » : le compteur compte les 28 lignes de la liste (à recompter par script sur la page corrigée) | ecrans.md l. 65 (une liste annonce ce qu’elle montre) ; QM95, option a (le nombre du compteur d’un écran de la maquette unique suit ses lignes) | 1 | 1 |
| W157 | U11 | Changé | Changé · journal remis dans l’ordre des dates, du plus récent au plus ancien, comme il l’annonce : « 03/12/2027 09:12 » (Connexion depuis « Qui regarde », ligne 12) ; « 03/12/2027 10:05 » (Facture rejetée redéposée, ligne 14) ; « 15/01/2027 12:00 » (Compte créé, ligne 24) → chaque ligne à la place de sa date et de son heure ; les lignes gardent leurs textes (affichage seul) | ecrans.md (une liste suit l’ordre qu’elle annonce) ; QM95, option a (les lignes ajoutées à un écran de la maquette unique se rangent à leur place) | 1 | 3 |
| W158 | U10 | Changé | Changé · « Affichage de 1 à 9 sur 9 » → « Affichage de 1 à 33 sur 33 » : le compteur compte les 33 lignes de la liste (à recompter par script sur la page corrigée) | ecrans.md l. 65 (une liste annonce ce qu’elle montre) ; QM95, option a (le nombre du compteur d’un écran de la maquette unique suit ses lignes) | 1 | 1 |
| W159 | U11 | Changé | Changé · journal remis dans l’ordre des dates, du plus récent au plus ancien, comme il l’annonce : « 03/12/2027 09:12 » (Connexion depuis « Qui regarde », ligne 12) ; « 03/12/2027 10:05 » (Facture rejetée redéposée, ligne 14) ; « 15/01/2027 12:00 » (Compte créé, ligne 29) → chaque ligne à la place de sa date et de son heure ; les lignes gardent leurs textes (affichage seul) | ecrans.md (une liste suit l’ordre qu’elle annonce) ; QM95, option a (les lignes ajoutées à un écran de la maquette unique se rangent à leur place) | 1 | 3 |
| W160 | U10 | Changé | Changé · « Affichage de 1 à 9 sur 9 » → « Affichage de 1 à 42 sur 42 » : le compteur compte les 42 lignes de la liste (à recompter par script sur la page corrigée) | ecrans.md l. 65 (une liste annonce ce qu’elle montre) ; QM95, option a (le nombre du compteur d’un écran de la maquette unique suit ses lignes) | 1 | 1 |
| W161 | U11 | Changé | Changé · journal remis dans l’ordre des dates, du plus récent au plus ancien, comme il l’annonce : « 03/12/2027 09:12 » (Connexion depuis « Qui regarde », ligne 14) ; « 03/12/2027 10:05 » (Facture rejetée redéposée, ligne 16) ; « 15/01/2027 12:00 » (Compte créé, ligne 38) → chaque ligne à la place de sa date et de son heure ; les lignes gardent leurs textes (affichage seul) | ecrans.md (une liste suit l’ordre qu’elle annonce) ; QM95, option a (les lignes ajoutées à un écran de la maquette unique se rangent à leur place) | 1 | 3 |
| W162 | U10 | Changé | Changé · « Affichage de 1 à 9 sur 9 » → « Affichage de 1 à 49 sur 49 » : le compteur compte les 49 lignes de la liste (à recompter par script sur la page corrigée) | ecrans.md l. 65 (une liste annonce ce qu’elle montre) ; QM95, option a (le nombre du compteur d’un écran de la maquette unique suit ses lignes) | 2 | 2 |
| W163 | U11 | Changé | Changé · journal remis dans l’ordre des dates, du plus récent au plus ancien, comme il l’annonce : « 03/12/2027 10:52 » (Fichier retiré d’un brouillon : facture-F93283-page-3.jpg, pièce de l’achat F-2027-0412, ligne 9) ; « 03/12/2027 09:12 » (Connexion depuis « Qui regarde », ligne 21) ; « 03/12/2027 10:05 » (Facture rejetée redéposée, ligne 23) ; « 15/01/2027 12:00 » (Compte créé, ligne 45) → chaque ligne à la place de sa date et de son heure ; les lignes gardent leurs textes (affichage seul) | ecrans.md (une liste suit l’ordre qu’elle annonce) ; QM95, option a (les lignes ajoutées à un écran de la maquette unique se rangent à leur place) | 2 | 8 |
| W164 | U10 | Changé | Changé · « Affichage de 1 à 9 sur 9 » → « Affichage de 1 à 51 sur 51 » : le compteur compte les 51 lignes de la liste (à recompter par script sur la page corrigée) | ecrans.md l. 65 (une liste annonce ce qu’elle montre) ; QM95, option a (le nombre du compteur d’un écran de la maquette unique suit ses lignes) | 1 | 1 |
| W165 | U11 | Changé | Changé · journal remis dans l’ordre des dates, du plus récent au plus ancien, comme il l’annonce : « 03/12/2027 10:52 » (Fichier retiré d’un brouillon : facture-F93283-page-3.jpg, pièce de l’achat F-2027-0412, ligne 9) ; « 03/12/2027 09:12 » (Connexion depuis « Qui regarde », ligne 21) ; « 03/12/2027 10:05 » (Facture rejetée redéposée, ligne 23) ; « 15/01/2027 12:00 » (Compte créé, ligne 47) → chaque ligne à la place de sa date et de son heure ; les lignes gardent leurs textes (affichage seul) | ecrans.md (une liste suit l’ordre qu’elle annonce) ; QM95, option a (les lignes ajoutées à un écran de la maquette unique se rangent à leur place) | 1 | 4 |
| W166 | U11 | Changé | Changé · liste des paiements remise dans l’ordre de sa flèche « Reçu le », du plus récent au plus ancien : la ligne « TK-MTR-2027-008191 » du 03/12/2027 monte au-dessus des lignes du 02/12/2027 ; chaque ligne garde ses chiffres (affichage seul) | ecrans.md (une liste suit l’ordre qu’elle annonce) | 1 | 1 |
| W167 | U17 | Changé | Changé · « (contestation chez le prestataire) » → « (contestation chez Stripe) » | integrations-et-paiement-en-ligne.md l. 17 et l. 18 (QP2) ; outillage.md l. 30 ; donnees-fixes-des-images.md l. 170 | 2 | 0 |
| W168 | U10 | Changé | Changé · « Affichage de 1 à 9 sur 9 » → « Affichage de 1 à 7 sur 7 » : le compteur compte les 7 lignes de la liste (à recompter par script sur la page corrigée) | ecrans.md l. 65 (une liste annonce ce qu’elle montre) | 1 | 1 |
| W169 | U11 | Changé | Changé · journal remis dans l’ordre des dates, du plus récent au plus ancien, comme il l’annonce : « 03/12/2027 10:52 » (Fichier retiré d’un brouillon : facture-F93283-page-3.jpg, pièce de l’achat F-2027-0412, ligne 6) ; « 03/12/2027 09:12 » (Connexion depuis « Qui regarde », ligne 18) ; « 03/12/2027 10:05 » (Facture rejetée redéposée, ligne 21) → chaque ligne à la place de sa date et de son heure ; les lignes gardent leurs textes (affichage seul) | ecrans.md (une liste suit l’ordre qu’elle annonce) ; QM95, option a (les lignes ajoutées à un écran de la maquette unique se rangent à leur place) | 3 | 9 |
| W170 | U12 | Données fixes | Données fixes · « CD Claire D. Expert-comptable signataire · propriétaire du cabinet PR Paul R. Chef de mission » → « PR Paul R. Expert-comptable signataire CD Claire D. Cheffe de mission · propriétaire du cabinet » (dossier 0641 : Paul R. signataire, Claire D. cheffe de mission) | donnees-fixes-des-images.md l. 66 et l. 139 ; R13.4-equipes-des-dossiers | 5 | 10 |
| W171 | U13 | Données fixes | Données fixes · « Paie confiée à un prestataire extérieur : le cabinet comptabilise chaque mois le journal de paie reçu. » → « Paie tenue par le cabinet, comptabilisée chaque mois par lui. » | donnees-fixes-des-images.md l. 81, l. 137 et l. 139 ; missions-du-cabinet.md l. 28 | 5 | 5 |
| W172 | U13 | Ajout | Ajout · carte « Votre équipe au cabinet » : « SV Sarah V. Gestionnaire de paie », après « ML Marc L. Juriste » (Sarah V. tient la paie du dossier 0641) | donnees-fixes-des-images.md l. 66, l. 81 et l. 139 | 5 | 0 |
| W173 | U12 | Données fixes | Données fixes · « expert-comptable : Claire D. · chef de mission : Paul R. » → « expert-comptable : Paul R. · cheffe de mission : Claire D. » (dossier 0641 : Paul R. signataire, Claire D. cheffe de mission) | donnees-fixes-des-images.md l. 66 et l. 139 ; R13.4-equipes-des-dossiers | 1 | 1 |
| W174 | U13 | Données fixes | Données fixes · « journal de paie du prestataire » → « journal de paie du cabinet » (dossier 0641 : paie tenue par le cabinet) | donnees-fixes-des-images.md l. 81 et l. 137 | 2 | 2 |
| W175 | U13 | Données fixes | Données fixes · « journal de paie du prestataire » → « journal de paie du cabinet » (dossier 0655 : paie tenue par le cabinet) | donnees-fixes-des-images.md l. 81 et l. 137 | 3 | 3 |
| W176 | U13 | Données fixes | Données fixes · « 180 € HT par mois (forfait annuel de 2 160 €) » → « 220 € HT par mois (forfait annuel de 2 640 €) » | donnees-fixes-des-images.md l. 168 (QM98) | 2 | 2 |
| W177 | U13 | Données fixes | Données fixes · bloc « Lettre de mission » : « Honoraires 890,00 € HT par mois (comptabilité, paie, juridique) 890,00 € » → « Honoraires 220,00 € HT par mois (recettes et dépenses, déclaration 2035, aide à la déclaration de revenus) 220,00 € », comme « Lettre 2027 … Honoraires 220,00 € HT par mois » du même écran (dossier 0388, sans salarié, sans paie) | donnees-fixes-des-images.md l. 168 (QM98) | 1 | 2 |
| W178 | U14 | Retiré | Retiré · « vos fiches de comptage, de casse et de transfert » → « vos fiches de comptage et de casse » | achats-et-stock.md l. 119 (Q19.2 bis) ; societe-et-etablissements.md l. 96 | 2 | 0 |
| W179 | U14 | Retiré | Retiré · le choix « Transfert » de la liste « Nature » (« Casse Transfert ») → seule « Casse » reste (une fiche de casse ne devient jamais un transfert) | achats-et-stock.md l. 119 (Q19.2 bis) ; societe-et-etablissements.md l. 96 | 11 | 0 |
| W180 | U14 | Retiré | Retiré · page retirée : « Sortie de transfert » et tout son écran (fiche de transfert entre établissements) → aucun écran ne la remplace ; la page reste dans le dossier, marquée retirée par la ligne de LISEZMOI du point U14 | achats-et-stock.md l. 119 (Q19.2 bis) ; societe-et-etablissements.md l. 96 | 1 | 0 |
| W181 | U14 | Retiré | Retiré · page retirée : « Reçu d’un autre établissement de la société » et tout son écran (fiche de transfert entre établissements) → aucun écran ne la remplace ; la page reste dans le dossier, marquée retirée par la ligne de LISEZMOI du point U14 | achats-et-stock.md l. 119 (Q19.2 bis) ; societe-et-etablissements.md l. 96 | 4 | 0 |
| W182 | U14 | Retiré | Retiré · l’entrée « N19.9 · Entrée d’un transfert » du sommaire, la section de N19.9 et la carte de N19.4-transfert-sortie, avec leurs images → aucune entrée ; « de casse, de don et de transfert » → « de casse et de don » ; une phrase dit que les pages retirées restent dans le dossier (LISEZMOI) | achats-et-stock.md l. 119 (Q19.2 bis) ; societe-et-etablissements.md l. 96 | 1 | 0 |
| W183 | U14 | Retiré | Retiré · la ligne « 02/11/2027 Transfert n° TRF-MTR-2027-0001 · reçu d’un autre établissement de la société +4 H. Perrin 33 9,7800 € 322,74 € » → aucune ligne : la liste finit au don du 09/11/2027 (la quantité d’avant, 33, reste celle des mouvements plus anciens) | achats-et-stock.md l. 119 (Q19.2 bis) ; societe-et-etablissements.md l. 96 | 1 | 0 |
| W184 | U14 | Retiré | Retiré · la ligne « 02/11/2027 Transfert n° TRF-MTR-2027-0001 · reçu d’un autre établissement de la société +4 H. Perrin 33 » → aucune ligne : la liste finit au don du 09/11/2027 | achats-et-stock.md l. 119 (Q19.2 bis) ; societe-et-etablissements.md l. 96 | 1 | 0 |
| W185 | U14 | Retiré | Retiré · « chaque fiche de comptage, de casse et de transfert validée » → « chaque fiche de comptage et de casse validée » | achats-et-stock.md l. 119 (Q19.2 bis) ; societe-et-etablissements.md l. 96 | 2 | 0 |
| W186 | U15 | Changé | Changé · « Aucun FEC remis à ce jour : l’exercice 2026 a été tenu dans PILIQI » : bouton avec l’icône de téléchargement et son lien → texte d’information, sans icône ni lien (rien ne se télécharge) (affichage seul) | production-comptable-du-cabinet.md l. 24 (seul un FEC remis se lit et se télécharge) ; donnees-fixes-des-images.md l. 147 ; affichage seul | 4 | 0 |
| W187 | U15 | Ajout | Ajout · à la fin de la bande, une ligne dit que la ligne d’avant de V21 (plan T) cite `consignes-dessin-s.md`, qui n’est pas une règle : l’ordre de la liste est un choix d’affichage seul, aucune règle ne change ; la ligne d’avant n’est pas réécrite | affichage seul, aucune règle ne change (comptabilite.md l. 25 ne fixe aucun ordre) | 3 | 0 |
| W188 | U15 | Ajout | Ajout · à la fin de la bande, une ligne dit que la ligne d’avant de V26 (plan T) cite aussi `consignes-dessin-s.md`, qui n’est pas une règle : ce qui vaut est `equipe-du-cabinet.md` l. 30 (une CA3 ne part qu’après l’accord du client) ; la ligne d’avant n’est pas réécrite | equipe-du-cabinet.md l. 30 | 2 | 0 |
| W189 | U15 | Données fixes | Données fixes · « la paie se fait dans le logiciel du cabinet » → « la paie se fait chez le prestataire de paie » (état sans cabinet lié, où Jean P. est l’expert-comptable déclaré) | donnees-fixes-des-images.md l. 83 et l. 141 (QM85, option a) | 1 | 0 |
| W190 | U15 | Ajout | Ajout · à la fin de la bande, une ligne dit que la ligne d’avant de V22 (plan T) cite `consignes-dessin-s.md`, qui n’est pas une règle : le n° FR07005569900 vient de m01.js l. 69 et de donnees-fixes-des-images.md l. 142 ; la ligne d’avant n’est pas réécrite | m01.js l. 69 ; donnees-fixes-des-images.md l. 142 | 1 | 0 |
| W191 | U17 | Changé | Changé · « Référence du prestataire » → « Référence de Stripe » | integrations-et-paiement-en-ligne.md l. 17 et l. 18 (QP2) ; outillage.md l. 30 ; donnees-fixes-des-images.md l. 170 | 1 | 0 |
| W192 | U16 | Retiré | Retiré · dans la description de E9.6, la valeur « Récupérée automatiquement (API) » de la colonne « Origine » → aucune : l’origine d’une facture reçue se lit « Reçue par la plateforme agréée » | api-et-webhooks.md l. 21 ; outillage.md l. 30 ; nouveau-piliqi.md l. 40 ; abonnements.md l. 35 | 1 | 0 |
| W193 | U16 | Retiré | Retiré · page retirée : « API et webhooks » et tout son écran (API publique, jetons ou webhooks, que l’éditeur ne retient pas) → aucun écran ne la remplace ; la page reste dans son dossier, marquée retirée par la ligne de LISEZMOI du point U16 | api-et-webhooks.md l. 21 ; outillage.md l. 30 ; nouveau-piliqi.md l. 40 ; abonnements.md l. 35 | 55 | 9 |
| W194 | U16 | Retiré | Retiré · les entrées et les cartes des trois copies retirées (images-module-22-N22.1-api-et-webhooks-compte-sans-acces, -N22.1-api-et-webhooks-vue-de-l-administrateur, -N22.3-creer-un-jeton-administrateur-365-jours) et de leurs pages de départ → aucune entrée ; une phrase dit que ces copies sont retirées (LISEZMOI) | api-et-webhooks.md l. 21 ; outillage.md l. 30 ; nouveau-piliqi.md l. 40 ; abonnements.md l. 35 | 1 | 0 |
| W195 | U16 | Retiré | Retiré · page retirée : « Jeton de l’API » et tout son écran (API publique, jetons ou webhooks, que l’éditeur ne retient pas) → aucun écran ne la remplace ; la page reste dans son dossier, marquée retirée par la ligne de LISEZMOI du point U16 | api-et-webhooks.md l. 21 ; outillage.md l. 30 ; nouveau-piliqi.md l. 40 ; abonnements.md l. 35 | 2 | 3 |
| W196 | U16 | Retiré | Retiré · page retirée : « jetons de l’API » et tout son écran (API publique, jetons ou webhooks, que l’éditeur ne retient pas) → aucun écran ne la remplace ; la page reste dans son dossier, marquée retirée par la ligne de LISEZMOI du point U16 | api-et-webhooks.md l. 21 ; outillage.md l. 30 ; nouveau-piliqi.md l. 40 ; abonnements.md l. 35 | 6 | 2 |
| W197 | U16 | Retiré | Retiré · page retirée : « Webhook désactivé » et tout son écran (API publique, jetons ou webhooks, que l’éditeur ne retient pas) → aucun écran ne la remplace ; la page reste dans son dossier, marquée retirée par la ligne de LISEZMOI du point U16 | api-et-webhooks.md l. 21 ; outillage.md l. 30 ; nouveau-piliqi.md l. 40 ; abonnements.md l. 35 | 3 | 1 |
| W198 | U16 | Retiré | Retiré · page retirée : « Vos jetons de l’API » et tout son écran (API publique, jetons ou webhooks, que l’éditeur ne retient pas) → aucun écran ne la remplace ; la page reste dans son dossier, marquée retirée par la ligne de LISEZMOI du point U16 | api-et-webhooks.md l. 21 ; outillage.md l. 30 ; nouveau-piliqi.md l. 40 ; abonnements.md l. 35 | 2 | 2 |
| W199 | U16 | Retiré | Retiré · page retirée : « Saisie par l’API » et tout son écran (API publique, jetons ou webhooks, que l’éditeur ne retient pas) → aucun écran ne la remplace ; la page reste dans son dossier, marquée retirée par la ligne de LISEZMOI du point U16 | api-et-webhooks.md l. 21 ; outillage.md l. 30 ; nouveau-piliqi.md l. 40 ; abonnements.md l. 35 | 2 | 4 |
| W200 | U16 | Retiré | Retiré · page retirée : « Votre jeton de l’API » et tout son écran (API publique, jetons ou webhooks, que l’éditeur ne retient pas) → aucun écran ne la remplace ; la page reste dans son dossier, marquée retirée par la ligne de LISEZMOI du point U16 | api-et-webhooks.md l. 21 ; outillage.md l. 30 ; nouveau-piliqi.md l. 40 ; abonnements.md l. 35 | 3 | 0 |
| W201 | U16 | Retiré | Retiré · page retirée : « Un jeton de l’API a été créé » et tout son écran (API publique, jetons ou webhooks, que l’éditeur ne retient pas) → aucun écran ne la remplace ; la page reste dans son dossier, marquée retirée par la ligne de LISEZMOI du point U16 | api-et-webhooks.md l. 21 ; outillage.md l. 30 ; nouveau-piliqi.md l. 40 ; abonnements.md l. 35 | 1 | 0 |
| W202 | U16 | Retiré | Retiré · page retirée : « Console de l’API » et tout son écran (API publique, jetons ou webhooks, que l’éditeur ne retient pas) → aucun écran ne la remplace ; la page reste dans son dossier, marquée retirée par la ligne de LISEZMOI du point U16 | api-et-webhooks.md l. 21 ; outillage.md l. 30 ; nouveau-piliqi.md l. 40 ; abonnements.md l. 35 | 5 | 0 |
| W203 | U16 | Retiré | Retiré · page retirée : « Documentation de l’API v1 » et tout son écran (API publique, jetons ou webhooks, que l’éditeur ne retient pas) → aucun écran ne la remplace ; la page reste dans son dossier, marquée retirée par la ligne de LISEZMOI du point U16 | api-et-webhooks.md l. 21 ; outillage.md l. 30 ; nouveau-piliqi.md l. 40 ; abonnements.md l. 35 | 2 | 0 |
| W204 | U16 | Retiré | Retiré · l’entrée et la carte de chaque page retirée du dossier (N22, R22, EM22 et E22), avec leurs images, et les titres de sections qui restent vides → aucune entrée ; une phrase dit que l’éditeur ne retient pas l’API (15/12/2026) et que les pages retirées restent dans le dossier (LISEZMOI) | api-et-webhooks.md l. 21 ; outillage.md l. 30 ; nouveau-piliqi.md l. 40 ; abonnements.md l. 35 | 1 | 0 |
| W205 | U16 | Changé | Changé · « 86 pages, chacune en mode clair et sombre » → « 18 pages, chacune en mode clair et sombre » (les 18 pages qui restent : C21b.1-tableau-de-bord-d-un-etablissement-demandes-et-fiches-a-anonymiser, C21b.2-menu-de-l-administrateur-d-une-selection, C21b.3-donnees-personnelles-du-cabinet-conservation, C21b.4-pdf-attestation-de-depart-garder-jusqu-aux-delais-legaux, E22.9-tableau-de-bord-d-un-etablissement-a-faire, F21b.1-N18.4-societe-compte-paie-en-lecture-seule-bande, F21b.2-F15.7-088-administrateur-bande, F21b.2-F15.7-089-administrateur-bande, F21b.2-F15.7-090-administrateur-bande, F21b.2-F15.7-098-administrateur-bande, F21b.2-F15.7-098-echanges-lecture-seule-bande, F21b.3-livre-de-police-phrase-du-cabinet, F21b.4-stock-et-occasions-phrase-du-cabinet, F22.1-E9.6-factures-d-achat-recue-par-la-plateforme-agreee, F22.1-fiche-d-une-facture-d-achat-origine, F22.1-liste-d-achats-de-l-etablissement-origine, F22.2-P1-profil-vos-donnees-phrase, F22.2-P16-telecharger-mes-donnees-phrase) | api-et-webhooks.md l. 21 ; outillage.md l. 30 ; nouveau-piliqi.md l. 40 ; abonnements.md l. 35 | 1 | 0 |
| W206 | U17 | Changé | Changé · l’avatar « PF » de chaque compte de paiement en ligne → « ST » | integrations-et-paiement-en-ligne.md l. 17 et l. 18 (QP2) ; outillage.md l. 30 ; donnees-fixes-des-images.md l. 170 ; donnees-fixes-des-images.md l. 156 | 2 | 0 |
| W207 | U17 | Changé | Changé · « PA Paiement en ligne Chaque établissement, l’état de son compte et ce qui n’est pas encore versé. » → « ST Paiement en ligne Le compte Stripe de la société, dont se sert chaque établissement qui n’a pas son propre compte, puis chaque établissement qui a le sien. » | integrations-et-paiement-en-ligne.md l. 19 (QP1) ; donnees-fixes-des-images.md l. 170 | 2 | 0 |
| W208 | U17 | Ajout | Ajout · en tête de la carte « Paiement en ligne », la ligne « ST Compte Stripe de la société · acct_…4K9D · Se servent de ce compte : Paris 11e · Oberkampf, Rennes · Rénovation et les autres établissements sans compte propre · 0 paiement pas encore versé · Branché » sans « Ouvrir », comme les lignes des établissements : A. Bernard, administrateur de tous les établissements, lit la carte, et seul le propriétaire ouvre la page d’un compte ; sous chaque ligne d’établissement d’avant, « Son propre compte » | integrations-et-paiement-en-ligne.md l. 19 et l. 20 (QP1), l. 30 (le propriétaire seul) et l. 71 ; donnees-fixes-des-images.md l. 170 | 1 | 0 |
| W209 | U17 | Ajout | Ajout · en tête de la carte « Paiement en ligne », la ligne « ST Compte Stripe de la société · acct_…4K9D · Se servent de ce compte : Paris 11e · Oberkampf, Rennes · Rénovation et les autres établissements sans compte propre · 0 paiement pas encore versé · Branché » avec « Ouvrir » (vers N23.8-compte-de-la-societe-branche) ; sous chaque ligne d’établissement d’avant, « Son propre compte » | integrations-et-paiement-en-ligne.md l. 19 et l. 20 (QP1) ; donnees-fixes-des-images.md l. 170 | 1 | 0 |
| W210 | U17 | Changé | Changé · « Prestataire de paiement (fictif) » → « Stripe », partout où l’écran le nomme encore (2 fois) | integrations-et-paiement-en-ligne.md l. 17 et l. 18 (QP2) ; outillage.md l. 30 ; donnees-fixes-des-images.md l. 170 | 13 | 0 |
| W211 | U17 | Changé | Changé · « tant que le prestataire ne l’a pas confirmé » → « tant que Stripe ne l’a pas confirmé » | integrations-et-paiement-en-ligne.md l. 17 et l. 18 (QP2) ; outillage.md l. 30 ; donnees-fixes-des-images.md l. 170 | 1 | 0 |
| W212 | U17 | Changé | Changé · « Le prestataire l’a signalé » → « Stripe l’a signalé » | integrations-et-paiement-en-ligne.md l. 17 et l. 18 (QP2) ; outillage.md l. 30 ; donnees-fixes-des-images.md l. 170 | 1 | 0 |
| W213 | U17 | Changé | Changé · « saisi la charge du prestataire » → « saisi la charge de Stripe » | integrations-et-paiement-en-ligne.md l. 17 et l. 18 (QP2) ; outillage.md l. 30 ; donnees-fixes-des-images.md l. 170 | 1 | 0 |
| W214 | U17 | Changé | Changé · « Versement du prestataire de paiement en ligne » → « Versement de Stripe » | integrations-et-paiement-en-ligne.md l. 17 et l. 18 (QP2) ; outillage.md l. 30 ; donnees-fixes-des-images.md l. 170 | 2 | 0 |
| W215 | U17 | Changé | Changé · « Versements du prestataire à affecter » → « Versements de Stripe à affecter » | integrations-et-paiement-en-ligne.md l. 17 et l. 18 (QP2) ; outillage.md l. 30 ; donnees-fixes-des-images.md l. 170 | 2 | 0 |
| W216 | U17 | Changé | Changé · « le prestataire a signalé » → « Stripe a signalé » | integrations-et-paiement-en-ligne.md l. 17 et l. 18 (QP2) ; outillage.md l. 30 ; donnees-fixes-des-images.md l. 170 | 1 | 0 |
| W217 | U17 | Changé | Changé · « Prestataire de paiement (fictif) » → « Stripe », partout où l’écran le nomme encore (3 fois) | integrations-et-paiement-en-ligne.md l. 17 et l. 18 (QP2) ; outillage.md l. 30 ; donnees-fixes-des-images.md l. 170 | 10 | 0 |
| W218 | U17 | Changé | Changé · « remboursez-le chez votre prestataire » → « remboursez-le chez Stripe » | integrations-et-paiement-en-ligne.md l. 17 et l. 18 (QP2) ; outillage.md l. 30 ; donnees-fixes-des-images.md l. 170 | 2 | 0 |
| W219 | U17 | Changé | Changé · « Votre prestataire vous dit » → « Stripe vous dit » | integrations-et-paiement-en-ligne.md l. 17 et l. 18 (QP2) ; outillage.md l. 30 ; donnees-fixes-des-images.md l. 170 | 1 | 0 |
| W220 | U17 | Changé | Changé · « Titulaire lu chez le prestataire » → « Titulaire lu chez Stripe » | integrations-et-paiement-en-ligne.md l. 17 et l. 18 (QP2) ; outillage.md l. 30 ; donnees-fixes-des-images.md l. 170 | 10 | 0 |
| W221 | U17 | Changé | Changé · « PF Compte chez Prestataire de paiement (fictif) » → « ST Compte chez Stripe » | integrations-et-paiement-en-ligne.md l. 17 et l. 18 (QP2) ; outillage.md l. 30 ; donnees-fixes-des-images.md l. 170 | 16 | 0 |
| W222 | U17 | Changé | Changé · « par carte, depuis leur banque ou par PayPal » → « par carte bancaire, Apple Pay et Google Pay compris » | integrations-et-paiement-en-ligne.md l. 17 et l. 18 (QP2) ; outillage.md l. 30 ; donnees-fixes-des-images.md l. 170 | 18 | 0 |
| W223 | U17 | Changé | Changé · « Identifiant chez le prestataire » → « Identifiant chez Stripe » | integrations-et-paiement-en-ligne.md l. 17 et l. 18 (QP2) ; outillage.md l. 30 ; donnees-fixes-des-images.md l. 170 | 9 | 0 |
| W224 | U17 | Changé | Changé · « Accès retiré chez le prestataire » → « Accès retiré chez Stripe » | integrations-et-paiement-en-ligne.md l. 17 et l. 18 (QP2) ; outillage.md l. 30 ; donnees-fixes-des-images.md l. 170 | 1 | 0 |
| W225 | U17 | Ajout | Ajout · nouvel écran : « Banque » de la société, vue par S. Haddad, propriétaire, le 06/12/2027 (état illustratif, données fixes l. 170) : un versement du compte de la société avec ses paiements établissement par établissement ; le reste de l’écran garde les chiffres du 03/12/2027 (E23.7) | integrations-et-paiement-en-ligne.md l. 19, l. 20, l. 21 et l. 22 (QP1) ; donnees-fixes-des-images.md l. 170 (QM99) | 1 | 0 |
| W226 | U17 | Changé | Changé · le titre de la page (balise title) → « Banque : versement du compte Stripe de la société » | integrations-et-paiement-en-ligne.md l. 19, l. 20, l. 21 et l. 22 (QP1) ; donnees-fixes-des-images.md l. 170 (QM99) | 1 | 0 |
| W227 | U17 | Changé | Changé · « 2 versements du prestataire à affecter. » → « 3 versements de Stripe à affecter. » | integrations-et-paiement-en-ligne.md l. 19, l. 20, l. 21 et l. 22 (QP1) ; donnees-fixes-des-images.md l. 170 (QM99) | 1 | 0 |
| W228 | U17 | Ajout | Ajout · en tête de la carte, la ligne « VERS-4K9D-1206 Compte de la société · 06/12/2027 1 518,40 € 0,00 € 23,53 € 1 494,87 € Affecter », et sous elle ses paiements établissement par établissement : « Paris 11e · Oberkampf 2 paiements 318,40 € » ; « Rennes · Rénovation 1 paiement 1 200,00 € » | integrations-et-paiement-en-ligne.md l. 19, l. 20, l. 21 et l. 22 (QP1) ; donnees-fixes-des-images.md l. 170 (QM99) | 1 | 0 |
| W229 | U17 | Ajout | Ajout · en tête des opérations, « 06/12/2027 VIR SEPA Stripe · VERS-4K9D-1206 + 1 494,87 € À affecter – Affecter » | integrations-et-paiement-en-ligne.md l. 19, l. 20, l. 21 et l. 22 (QP1) ; donnees-fixes-des-images.md l. 170 (QM99) | 1 | 0 |
| W230 | U17 | Changé | Changé · « VIR SEPA Prestataire de paiement (fictif) » → « VIR SEPA Stripe » (deux fois) | integrations-et-paiement-en-ligne.md l. 19, l. 20, l. 21 et l. 22 (QP1) ; donnees-fixes-des-images.md l. 170 (QM99) | 1 | 0 |
| W231 | U17 | Changé | Changé · « PF Prestataire de paiement (fictif) » → « ST Stripe » | integrations-et-paiement-en-ligne.md l. 17 et l. 18 (QP2) ; outillage.md l. 30 ; donnees-fixes-des-images.md l. 170 | 1 | 0 |
| W232 | U17 | Changé | Changé · « Carte bancaire Depuis ma banque PayPal » → « Carte bancaire Apple Pay Google Pay » | integrations-et-paiement-en-ligne.md l. 17 et l. 18 (QP2) ; outillage.md l. 30 ; donnees-fixes-des-images.md l. 170 | 1 | 0 |
| W233 | U17 | Changé | Changé · « pay.prestataire-fictif.example » → « checkout.stripe.com » | integrations-et-paiement-en-ligne.md l. 17 et l. 18 (QP2) ; outillage.md l. 30 ; donnees-fixes-des-images.md l. 170 | 1 | 0 |
| W234 | U17 | Changé | Changé · « page du prestataire, pas de PILIQI » → « page de Stripe, pas de PILIQI » | integrations-et-paiement-en-ligne.md l. 17 et l. 18 (QP2) ; outillage.md l. 30 ; donnees-fixes-des-images.md l. 170 | 1 | 0 |
| W235 | U17 | Changé | Changé · « cette page est celle du prestataire » → « cette page est celle de Stripe » | integrations-et-paiement-en-ligne.md l. 17 et l. 18 (QP2) ; outillage.md l. 30 ; donnees-fixes-des-images.md l. 170 | 1 | 0 |
| W236 | U17 | Changé | Changé · « Prestataire de paiement (fictif) » → « Stripe », partout où l’écran le nomme encore (5 fois) | integrations-et-paiement-en-ligne.md l. 17 et l. 18 (QP2) ; outillage.md l. 30 ; donnees-fixes-des-images.md l. 170 | 1 | 0 |
| W237 | U17 | Ajout | Ajout · nouvel écran : page « Compte Stripe de la société » de l’espace de la société, branché, vue par S. Haddad, propriétaire | integrations-et-paiement-en-ligne.md l. 19, l. 20, l. 21 et l. 22 (QP1) ; donnees-fixes-des-images.md l. 170 (QM99) | 1 | 0 |
| W238 | U17 | Changé | Changé · le titre de la page (balise title) → « Compte Stripe de la société : branché » | integrations-et-paiement-en-ligne.md l. 19, l. 20, l. 21 et l. 22 (QP1) ; donnees-fixes-des-images.md l. 170 (QM99) | 1 | 0 |
| W239 | U17 | Changé | Changé · l’espace « Établissement » → « Administration de la société » ; le sélecteur « MT Montreuil · Croix-de-Chavaux MOBILE EXPRESS · MTR » → « MO MOBILE EXPRESS SIREN 005 569 900 » ; le menu de l’établissement → le menu de l’espace de la société, « Intégrations » ouvert, comme sur N23.5-integrations-proprietaire | integrations-et-paiement-en-ligne.md l. 19, l. 20, l. 21 et l. 22 (QP1) ; donnees-fixes-des-images.md l. 170 (QM99) | 2 | 0 |
| W240 | U17 | Changé | Changé · « Vos clients paient vos factures en ligne, par carte, depuis leur banque ou par PayPal. L’argent va directement sur le compte de Mobile Express · Montreuil · Croix-de-Chavaux chez Prestataire de paiement (fictif) : PILIQI ne le touche jamais et ne prend rien dessus. » → « Vos clients paient vos factures en ligne, par carte bancaire, Apple Pay et Google Pay compris. L’argent va directement sur le compte Stripe de SAS Mobile Express : PILIQI ne le touche jamais et ne prend rien dessus. » | integrations-et-paiement-en-ligne.md l. 19, l. 20, l. 21 et l. 22 (QP1) ; donnees-fixes-des-images.md l. 170 (QM99) | 3 | 0 |
| W241 | U17 | Changé | Changé · « Prestataire de paiement (fictif) vous facture ses frais » → « Stripe vous facture ses frais » | integrations-et-paiement-en-ligne.md l. 19, l. 20, l. 21 et l. 22 (QP1) ; donnees-fixes-des-images.md l. 170 (QM99) | 3 | 0 |
| W242 | U17 | Changé | Changé · « PF Compte chez Prestataire de paiement (fictif) » → « ST Compte Stripe de la société » | integrations-et-paiement-en-ligne.md l. 19, l. 20, l. 21 et l. 22 (QP1) ; donnees-fixes-des-images.md l. 170 (QM99) | 2 | 0 |
| W243 | U17 | Changé | Changé · « Compte de Mobile Express · Montreuil · Croix-de-Chavaux, au nom de SAS Mobile Express » → « Compte de SAS Mobile Express, pour chaque établissement qui n’a pas son propre compte » | integrations-et-paiement-en-ligne.md l. 19, l. 20, l. 21 et l. 22 (QP1) ; donnees-fixes-des-images.md l. 170 (QM99) | 2 | 0 |
| W244 | U17 | Changé | Changé · « Identifiant chez le prestataire acct_…7Q2F » → « Identifiant chez Stripe acct_…4K9D » | integrations-et-paiement-en-ligne.md l. 19, l. 20, l. 21 et l. 22 (QP1) ; donnees-fixes-des-images.md l. 170 (QM99) | 2 | 0 |
| W245 | U17 | Changé | Changé · « Branché le 15/11/2027 à 09:02 par S. Haddad » → « Branché le 22/11/2027 à 10:05 par S. Haddad » | integrations-et-paiement-en-ligne.md l. 19, l. 20, l. 21 et l. 22 (QP1) ; donnees-fixes-des-images.md l. 170 (QM99) | 2 | 0 |
| W246 | U17 | Changé | Changé · « Dernière notification reçue 03/12/2027 à 08:47 » → « Dernière notification reçue 02/12/2027 à 16:41 » | integrations-et-paiement-en-ligne.md l. 19, l. 20, l. 21 et l. 22 (QP1) ; donnees-fixes-des-images.md l. 170 (QM99) | 1 | 0 |
| W247 | U17 | Ajout | Ajout · sous la carte du compte, la liste « Établissements » : Paris 11e · Oberkampf et Rennes · Rénovation « Se sert du compte de la société » ; Montreuil · Croix-de-Chavaux, Mobile Express · Vincennes et Mobile Express · Lyon « Son propre compte » (espace de la société, vu par le propriétaire, qui a accès à tous les établissements) | integrations-et-paiement-en-ligne.md l. 19, l. 20, l. 21 et l. 22 (QP1) ; donnees-fixes-des-images.md l. 170 (QM99) | 1 | 0 |
| W248 | U17 | Ajout | Ajout · nouvel écran : page « Compte Stripe de la société » de l’espace de la société, ouverte depuis « Intégrations », vue par S. Haddad, propriétaire ; état d’avant le 22/11/2027, jour où le compte de la société se branche (données fixes l. 170) | integrations-et-paiement-en-ligne.md l. 19, l. 20, l. 21 et l. 22 (QP1) ; donnees-fixes-des-images.md l. 170 (QM99) | 1 | 0 |
| W249 | U17 | Changé | Changé · le titre de la page (balise title) → « Compte Stripe de la société : non branché » | integrations-et-paiement-en-ligne.md l. 19, l. 20, l. 21 et l. 22 (QP1) ; donnees-fixes-des-images.md l. 170 (QM99) | 1 | 0 |
| W250 | U17 | Changé | Changé · « Brancher le compte de Mobile Express · Montreuil · Croix-de-Chavaux » → « Brancher le compte de la société » | integrations-et-paiement-en-ligne.md l. 19, l. 20, l. 21 et l. 22 (QP1) ; donnees-fixes-des-images.md l. 170 (QM99) | 1 | 0 |
| W251 | U17 | Ajout | Ajout · sous la carte du compte, la liste « Établissements » : Paris 11e · Oberkampf et Rennes · Rénovation « Se servira du compte de la société » ; Montreuil · Croix-de-Chavaux, Mobile Express · Vincennes et Mobile Express · Lyon « Son propre compte » (espace de la société, vu par le propriétaire, qui a accès à tous les établissements) | integrations-et-paiement-en-ligne.md l. 19, l. 20, l. 21 et l. 22 (QP1) ; donnees-fixes-des-images.md l. 170 (QM99) | 1 | 0 |
| W252 | U17 | Ajout | Ajout · nouvel écran : fenêtre « Brancher le compte de la société », ouverte sur N23.8-compte-de-la-societe-non-branche par S. Haddad, propriétaire | integrations-et-paiement-en-ligne.md l. 19, l. 20, l. 21 et l. 22 (QP1) ; donnees-fixes-des-images.md l. 170 (QM99) | 1 | 0 |
| W253 | U17 | Changé | Changé · la page derrière la fenêtre → celle de N23.8-compte-de-la-societe-non-branche (en-tête, espace « Administration de la société », menu de la société, carte « ST Compte Stripe de la société ») | integrations-et-paiement-en-ligne.md l. 19, l. 20, l. 21 et l. 22 (QP1) ; donnees-fixes-des-images.md l. 170 (QM99) | 1 | 0 |
| W254 | U17 | Changé | Changé · « Brancher le compte Mobile Express · Montreuil · Croix-de-Chavaux » → « Brancher le compte Stripe de SAS Mobile Express » | integrations-et-paiement-en-ligne.md l. 19, l. 20, l. 21 et l. 22 (QP1) ; donnees-fixes-des-images.md l. 170 (QM99) | 1 | 0 |
| W255 | U17 | Changé | Changé · « Vous allez sur le site de Prestataire de paiement (fictif) pour autoriser PILIQI à créer des pages de paiement sur le compte de Mobile Express · Montreuil · Croix-de-Chavaux. » → « Vous allez sur le site de Stripe pour autoriser PILIQI à créer des pages de paiement sur le compte de SAS Mobile Express. Chaque établissement qui n’a pas son propre compte s’en servira. » | integrations-et-paiement-en-ligne.md l. 19, l. 20, l. 21 et l. 22 (QP1) ; donnees-fixes-des-images.md l. 170 (QM99) | 1 | 0 |
| W256 | U17 | Changé | Changé · « PILIQI ne verra jamais votre mot de passe chez Prestataire de paiement (fictif). » → « PILIQI ne verra jamais votre mot de passe chez Stripe. » | integrations-et-paiement-en-ligne.md l. 19, l. 20, l. 21 et l. 22 (QP1) ; donnees-fixes-des-images.md l. 170 (QM99) | 1 | 0 |
| W257 | U17 | Changé | Changé · « Continuer vers Prestataire de paiement (fictif) » → « Continuer vers Stripe » | integrations-et-paiement-en-ligne.md l. 19, l. 20, l. 21 et l. 22 (QP1) ; donnees-fixes-des-images.md l. 170 (QM99) | 1 | 0 |
| W258 | U17 | Ajout | Ajout · nouvel écran : fenêtre « Couper le compte de la société », ouverte sur N23.8-compte-de-la-societe-branche par S. Haddad, propriétaire | integrations-et-paiement-en-ligne.md l. 19, l. 20, l. 21 et l. 22 (QP1) ; donnees-fixes-des-images.md l. 170 (QM99) | 1 | 0 |
| W259 | U17 | Changé | Changé · la page derrière la fenêtre → celle de N23.8-compte-de-la-societe-branche | integrations-et-paiement-en-ligne.md l. 19, l. 20, l. 21 et l. 22 (QP1) ; donnees-fixes-des-images.md l. 170 (QM99) | 1 | 0 |
| W260 | U17 | Changé | Changé · « Couper le compte Mobile Express · Montreuil · Croix-de-Chavaux » → « Couper le compte Stripe de la société » | integrations-et-paiement-en-ligne.md l. 19, l. 20, l. 21 et l. 22 (QP1) ; donnees-fixes-des-images.md l. 170 (QM99) | 1 | 0 |
| W261 | U17 | Changé | Changé · « Les liens ouverts se ferment et aucun nouveau ne s’ouvre. » → « Les liens ouverts de tous les établissements qui se servent de ce compte se ferment (Paris 11e · Oberkampf, Rennes · Rénovation) et aucun nouveau ne s’ouvre. Les établissements qui ont leur propre compte le gardent. » | integrations-et-paiement-en-ligne.md l. 19, l. 20, l. 21 et l. 22 (QP1) ; donnees-fixes-des-images.md l. 170 (QM99) | 1 | 0 |
| W262 | U17 | Ajout | Ajout · nouvel écran : page « Paiement en ligne » de Paris 11e · Oberkampf, qui se sert du compte Stripe de la société, vue par S. Haddad, propriétaire ; aucun texte ne dit que le compte sert à d’autres établissements (l. 21) | integrations-et-paiement-en-ligne.md l. 19, l. 20, l. 21 et l. 22 (QP1) ; donnees-fixes-des-images.md l. 170 (QM99) | 1 | 0 |
| W263 | U17 | Changé | Changé · le titre de la page (balise title) → « Paiement en ligne : compte de la société » | integrations-et-paiement-en-ligne.md l. 19, l. 20, l. 21 et l. 22 (QP1) ; donnees-fixes-des-images.md l. 170 (QM99) | 1 | 0 |
| W264 | U17 | Changé | Changé · « MT Montreuil · Croix-de-Chavaux MOBILE EXPRESS · MTR » → « PA Paris 11e · Oberkampf MOBILE EXPRESS · PAR » | integrations-et-paiement-en-ligne.md l. 19, l. 20, l. 21 et l. 22 (QP1) ; donnees-fixes-des-images.md l. 170 (QM99) | 1 | 0 |
| W265 | U17 | Changé | Changé · « Paiement en ligne Mobile Express · Montreuil · Croix-de-Chavaux » → « Paiement en ligne Mobile Express · Paris 11e · Oberkampf » | integrations-et-paiement-en-ligne.md l. 19, l. 20, l. 21 et l. 22 (QP1) ; donnees-fixes-des-images.md l. 170 (QM99) | 1 | 0 |
| W266 | U17 | Retiré | Retiré · les onglets « Compte Notifications Versements » → aucun onglet : les notifications et les versements du compte de la société se lisent dans l’espace de la société (l. 21 et l. 72) | integrations-et-paiement-en-ligne.md l. 19, l. 20, l. 21 et l. 22 (QP1) ; donnees-fixes-des-images.md l. 170 (QM99) | 1 | 0 |
| W267 | U17 | Changé | Changé · « Compte de Mobile Express · Montreuil · Croix-de-Chavaux, au nom de SAS Mobile Express » → « Compte de la société SAS Mobile Express, branché dans Intégrations de l’espace de la société » | integrations-et-paiement-en-ligne.md l. 19, l. 20, l. 21 et l. 22 (QP1) ; donnees-fixes-des-images.md l. 170 (QM99) | 1 | 0 |
| W268 | U17 | Retiré | Retiré · « Dernière notification reçue 03/12/2027 à 08:47 » → aucune ligne (une notification du compte de la société peut venir d’un autre établissement) | integrations-et-paiement-en-ligne.md l. 19, l. 20, l. 21 et l. 22 (QP1) ; donnees-fixes-des-images.md l. 170 (QM99) | 1 | 0 |
| W269 | U17 | Changé | Changé · « Changer le secret des notifications Couper le compte » → « Brancher un autre compte pour cet établissement » (propriétaire seul ; le compte de la société se coupe à Intégrations) | integrations-et-paiement-en-ligne.md l. 19, l. 20, l. 21 et l. 22 (QP1) ; donnees-fixes-des-images.md l. 170 (QM99) | 1 | 0 |
| W270 | U17 | Changé | Changé · « vers la charge du prestataire » → « vers la charge de Stripe » | integrations-et-paiement-en-ligne.md l. 17 et l. 18 (QP2) ; outillage.md l. 30 ; donnees-fixes-des-images.md l. 170 | 1 | 0 |
| W271 | U17 | Changé | Changé · « page du prestataire fictif » → « page de Stripe » ; « Page du prestataire de paiement (fictif) » → « Page de Stripe » ; « La page du prestataire fictif, où le client paie. » → « La page de Stripe, où le client paie. » | integrations-et-paiement-en-ligne.md l. 17 et l. 18 (QP2) ; outillage.md l. 30 ; donnees-fixes-des-images.md l. 170 | 1 | 0 |
| W272 | U17 | Ajout | Ajout · les entrées et les cartes des six nouveaux écrans du compte Stripe de la société (N23.8 à N23.10), chacune avec ses quatre images, après celles de N23.7 | integrations-et-paiement-en-ligne.md l. 19 à l. 22 et l. 73 (QP1) | 1 | 0 |
| W273 | U17 | Changé | Changé · sur N23.5, « Mobile Express · Lyon 0 paiement » → « Mobile Express · Créteil · Soleil 0 paiement » (compte Stripe propre « Coupé d’office ») ; une ligne de bande nouvelle dit que « Lyon » se lit « Créteil · Soleil » | donnees-fixes-des-images.md l. 174 (QM100), l. 26 et l. 170 ; m01.js l. 101 et l. 102 | 3 | 0 |
| W274 | U17 | Changé | Changé · pages de l’abonnement de SAS Mobile Express : « Mobile Express · Lyon LYO · Métropole » → « Mobile Express · Créteil · Soleil CRS · Métropole » ; « Mobile Express · Fort-de-France · Centre FDF · Martinique » → « Mobile Express · Saint-Denis · Centre SDE · La Réunion » (mêmes montants, TVA 8,5 %) ; seules les paires montrées par la page ; une ligne de bande nouvelle dit ce qui se lit autrement | donnees-fixes-des-images.md l. 174 (QM100), l. 26 et l. 170 ; m01.js l. 101 et l. 102 | 25 | 0 |
| W275 | U17 | Changé | Changé · pages de l’abonnement d’Atelier Morel (résiliée, suspendue, réactiver) : les six lignes de SAS Mobile Express → la seule ligne « Atelier Morel · Grands Champs ATM · Métropole », 0 jour, totaux 0,00 € | donnees-fixes-des-images.md l. 174 (QM100) ; m01.js l. 93 ; abonnements.md l. 20 et l. 39 (un jour où la société est suspendue ne compte pas ; plus aucun jour après la résiliation) ; CLAUDE.md, « Produit » | 6 | 0 |
| W276 | U17 | Changé | Changé · « Mobile Express · Lyon est fermé » → « Mobile Express · Créteil · Soleil est fermé » ; une ligne de bande nouvelle dit que « Lyon » se lit « Créteil · Soleil » | donnees-fixes-des-images.md l. 174 (QM100), l. 26 et l. 170 ; m01.js l. 101 et l. 102 | 16 | 0 |
| W277 | U17 | Changé | Changé · journal d’audit et e-mail de SAS Mobile Express : « Territoire corrigé Fort-de-France · Centre » → « Territoire corrigé Saint-Denis · Centre » ; « L’établissement Fort-de-France · Centre est suspendu » → « L’établissement Saint-Denis · Centre est suspendu » ; une ligne de bande nouvelle dit que « Fort-de-France · Centre » se lit « Saint-Denis · Centre » | donnees-fixes-des-images.md l. 174 (QM100), l. 26 et l. 170 ; m01.js l. 101 et l. 102 | 5 | 0 |

## Corrections du plan pendant le dessin

- 15/12/2026, lot U14 : W91 ôté de `images-module-1d/images-remises-p1-p2-A-etablissements` (plan.json ; copie d'avant `plan.avant-W91.json`). « Fort-de-France Martinique » est la lecture à la suite des cellules « Ville » et « Territoire », pas un nom : la colonne « Nom » écrit déjà « Fort-de-France · Martinique » (m01.js l. 102). Exception X08 des contrôles (journal J22).
- 15/12/2026, lot U9 : 21 copies du plan avaient, au commit 0d41c96e, une bande différente de celle de leur source (`copies-a-bande-propre.json`, lots U9, U10, U15, U19, U23, U24) : façon « copie à bande propre » (écran recopié, bande d'avant de la copie gardée, lignes nouvelles de la source à la suite, quatre images recapturées ; script `scripts/copies_bande_propre.py`). La porte permet aussi qu'une page d'origine change quand le plan la range « copie » (VC7 de images-module-2c, écran du cabinet modernisé à sa place).
- 15/12/2026, lot U16 : W87 corrigé (E20.8, F20.5 et sa copie) : « Déposée » d'une facture reçue (statut 200, dépôt sur la plateforme) reste « Déposée », dans sa pastille verte ; « À valider » ne vaut que pour une note de frais (`donnees-fixes-des-images.md` l. 160). Contrôle des états ajusté (journal J23). Copie d'avant : `plan.avant-W87.json`.
- 15/12/2026, lot U30 : la porte cherche maintenant un texte d'avant (paire « a » → « b », ou « Retiré · ») en mots entiers et non en sous-chaîne : « Établissement » n'est plus vu dans « Établissements » (N23.8 ×2, menu de la société et liste « Établissements »). Copie d'avant : `verif/porte-lot.avant-mots-entiers.py`. Les lots déjà passés restent bons : la recherche en mots entiers ne trouve rien que la sous-chaîne n'eût trouvé.

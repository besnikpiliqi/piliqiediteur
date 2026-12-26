# Rapport — partie 11 « Comptabilité de la société (et ajouts aux écrans existants) » rendue cliquable

## 1. Durée
- Début : 02:38:35 UTC (20/12/2026) ; fin : 02:51 UTC ; durée : environ 12 min 30 s (`date -u`).
- Outils : `outils/generer.py` (ma table de décisions, écrit `decisions.json`), `outils/parcours.js` (parcours cliqué), `outils/reach.py`, `outils/cle.py`, `outils/ctx.py`, `outils/fen.py`, `outils/texte.py` (aides de lecture).

## 2. Éléments
| | Nombre |
|---|---|
| Pages | 125 |
| Éléments cliquables | 4 422 |
| Mécaniques (règles 2 à 7) | 2 346 |
| « À décider » au départ (208 gestes distincts) | 1 974 |
| Décidés par moi par **règle de clé** (95 règles) | 1 389 |
| Décidés par moi **élément par élément** (687 entrées) | 585 + 102 corrections de faux positifs du moteur (voir § 8) |

Méthode : la politique du LISEZMOI. Même compte d'abord ; sinon même écran d'un autre compte du même côté (« Autre exemple », 16 éléments : les boutons « Télécharger (PDF) / CSV / XLSX » du grand livre lu par L. Fontaine, administrateur, mènent à la fenêtre « Télécharger » dessinée pour S. Haddad) ; sinon « hors » avec `cible_hors` trouvée dans `_global.json` ; sinon « à dessiner ». Menus : même compte seulement (règle 7), et, pour S. Haddad, **même état** que la page de départ (société suspendue, exercice tenu par le cabinet, tenue hors de PILIQI, exercice clos) quand l'écran existe dans cet état. Pièces citées (FAC-, AV-, ACH-, PAI-, TK-, Z-, VIR-, CHG-, REL-BQ-) : « hors » vers l'écran de la partie 05, 06, 07 ou 10 qui montre ce type de pièce. Tableaux de bord : la route `{t, f, x}` du bouton décide (nouvelle facture, devis à facturer, ticket, produit…). « Fermer » / « Annuler » : la page sous la fenêtre (36 « au plus proche »).

## 3. Marques (`construire.py 11`)
| Marque | Nombre |
|---|---|
| Liens vers une page de la partie | 1 369 |
| dont « Autre exemple » | 16 |
| « Hors » (grisés ; 1 810 mécaniques, 461 par moi) | 2 271 |
| « Écran à dessiner » | 194 boutons = **45 écrans** |
| Affichage | 529 |
| Sans effet | 43 |
| « Au plus proche » | 36 |

## 4. Pages atteignables depuis « Commencer »
« Commencer » = `E11.5-accueil-de-la-societe-fin-d-annee` (l'accueil où commence le parcours de fin d'exercice : valider les brouillards, clôturer, importer le bilan d'ouverture, reprendre l'exercice). **51 pages sur 125** par les seuls liens (toutes sur 126 depuis l'index). Parcours vérifié en navigateur : accueil → « Clôturer » → travaux d'inventaire → « Valider » (fenêtre) → « Annuler » → « Passer à la clôture » → clôture → menu « Grand livre » → « Télécharger (PDF) » (fenêtre) → « Fermer » → menu « Tableau de bord » (390 et 1280 px : tout est OK, aucune erreur de script, pas de défilement horizontal).

Les 74 autres pages sont des **états ou des comptes** qu'aucun bouton ne déclenche : états sortis d'un menu déroulant ou d'un filtre (balance d'un établissement, comptes auxiliaires, écart de la nuit ; grand livre d'un établissement ou sans mouvement), données qui diffèrent (saisie déséquilibrée, compte hors plan, mois figé ; bilan d'ouverture en écart / compte inconnu / déjà importé ; lettrage en écart ; FEC avec contrôle échoué), autres comptes (administrateurs en lecture seule : L. Fontaine, A. Morel ; expert-comptable déclaré C. Martin ; micro-entrepreneurs R. Lemoine, A. Marchal ; M. Rey, P. Colin ; responsables et vendeur des tableaux de bord), et les pages « F11.x » (corrections de l'état d'un écran existant).

## 5. Écrans à dessiner (45 ; classés)
**Manque pour le code** (aucune règle ne dit ce que fait le geste) :
1. « Fenêtre « Affecter » d'un remboursement à rapprocher (choix de l'opération de banque) » — « Affecter » des lignes de « Remboursements à rapprocher » (N11.7 ; 18 boutons).
2. « Travail d'inventaire marqué « sans objet » » — « Sans objet » (N11.9 ; 12 boutons).
3. « Fenêtre « Valider » des dotations aux amortissements » — « Valider » de la ligne des dotations (N11.9 ; 4 boutons).
4. « Création de la démonstration de la société » — « Créer ma démonstration » (E11.5 ; 5 boutons).

**Manque pour la maquette seulement** (le code le sait par une règle ou un écran voisin) :
- Aperçus de PDF : description de la comptabilité / du FEC (19), livre-journal de la société (13), grand livre (1), tableau des immobilisations (5), plan d'amortissement (1), comptes annuels arrêtés (2), liasse préparée (1), livre des recettes (3), registre des achats (1), livre-journal des recettes et des dépenses d'un BNC (1), registre des immobilisations et des amortissements d'un BNC (1).
- Fichiers téléchargés : FEC / écritures (5), tableur du livre des recettes et du registre des achats (8), liste des opérations de banque (7).
- « Production à nouveau du FEC » avec double authentification (2) ; « Confirmation de la suppression d'un brouillard » (3) ; « Fenêtre « Télécharger » de la balance » (12) et, vue par l'expert-comptable déclaré, du grand livre (3).
- « Annulation de la nomination d'un administrateur » (4) et « Nomination gardée » (4) (mêmes écrans qu'en partie 24).
- « À faire » de R. Lemoine sans le rappel des formules (1, « J'ai compris »).
- Menus d'autres comptes sans page : Balance et Télécharger les documents pour L. Fontaine (10 + 10) ; Télécharger les documents pour R. Lemoine (9), A. Morel (1), M. Rey, P. Colin, A. Marchal ; en-têtes de société, Tableau de bord, Tenue, Écritures, Grand livre, Balance, Lettrage, Clôture, Fichier des écritures pour A. Marchal ; accueil, Banque et Justificatifs vus par C. Martin (règle 7 : le menu ne quitte pas le compte).

## 6. Contradictions vues entre pages
Contrôle partiel (montants et dates croisés entre pages de la partie) : cohérents — 3 opérations en 4711 = 412,80 € (200,00 + 191,80 + 21,00) sur l'accueil, la banque et la clôture ; opération de 4 353,20 € = FAC-MTR 1 353,20 + FAC-PAR 3 000,00, comme au lettrage et au grand livre ; exercice 2027 clos le 15/04/2028 sur la tenue, la clôture et le FEC. Aucune contradiction de montant ou de date trouvée.

## 7. Résultat de `verifier.py 11`
`RÉSULTAT : OK`, 0 « à décider », 125 pages construites, 126/126 atteignables depuis l'index, 51/125 depuis « Commencer ». Contrôle au pixel (accueil de fin d'année, fenêtre « Affecter ») : 35 et 21 pixels différents sur ~4,7 M et ~2,6 M, écart maximal 3, dans l'en-tête (marques) ; 8 comparaisons, 2 avec écart.

## 8. Ce qui dans le moteur ou la politique m'a gêné
- **Faux positif de la règle 5** : les numéros de compte de la balance (101, 1068, 411, 707…, 102 éléments sur 3 pages) sont pris pour une pagination (« libellé de geste d'affichage ») et posés en « affichage ». Je les ai remplacés par un lien vers le grand livre du compte (`elements`, `remplace`), mais le moteur devrait les laisser « à décider ».
- **« Voir les chiffres »** (15 boutons) : `ecrans.md` le range parmi les gestes d'affichage ; je l'ai mis en « affichage ». La partie 24 l'a mis en « à dessiner » : à harmoniser.
- Les clés de `a-decider.md` ne portent pas le contexte (un même « Valider » ou « Affecter » désigne des gestes différents sur une même page) : j'ai dû décider par élément avec le texte voisin.
- Les menus « plusieurs pages (états) » exigent un choix manuel par état ; le moteur n'a pas de notion d'état de société (suspendue, cabinet, clos) : table `VARIANTE` dans `generer.py`.
- Le champ `classe` (code / maquette) de mes décisions « à dessiner » n'existe pas dans le moteur : je le garde à part dans `outils/_classes.json`.
- Les états déclenchés par un menu déroulant ou un filtre ne se relient pas par un lien : plafond de ~40 % de pages atteignables.

## Lot W15 (20/12/2026)

### Pages ajoutées
N11.7-affecter-un-remboursement, N11.9-sans-objet-avec-motif, N11.9-valider-les-dotations (fenêtres de la comptabilité de la société, compte SH).

### Décisions ajoutées (47 éléments)
- N11.7-affecter-un-remboursement : « Télécharger » → à dessiner (fichier de la liste des opérations de la banque), Fermer/Annuler → N11.7-remboursements-a-rapprocher, confirmation → à dessiner (liste après l'affectation).
- N11.9-sans-objet-avec-motif et N11.9-valider-les-dotations : entrées de menu copiées des fenêtres voisines, « Reprendre » (6) → à dessiner (travail repris), Fermer/Annuler → N11.9-travaux-d-inventaire, confirmation « dotations » → N11.9-tout-valide (autre exemple), confirmation « sans objet » → à dessiner.

### Éléments reliés (page, bouton : avant → après)
- N11.7-remboursements-a-rapprocher, « Affecter » (3 : 1 exact, 2 « autre exemple ») : à dessiner → N11.7-affecter-un-remboursement.
- N11.9-travaux-d-inventaire, valider-le-stock, valider-une-charge-constatee-d-avance, ajouter-un-travail : « Valider » (4) → N11.9-valider-les-dotations ; « Sans objet » (4) → N11.9-sans-objet-avec-motif (avant : à dessiner).

### À dessiner restant
194/45 → 193/47. Tous les ajoutés : « **manque pour la maquette seulement** » (liste après affectation ; liste des travaux après « sans objet » ; « travail repris »), sauf le **fichier de la liste des opérations de la banque** (téléchargement : contenu non décrit dans les pages ; à confirmer dans les règles avant de le classer « manque pour le code »). Les trois entrées « Justificatifs » de C. Martin (expert-comptable d'une autre société) restent à dessiner (pas le même compte que JP).

### Pages atteignables depuis « Commencer »
54/128 ; les trois nouvelles pages le sont.

### Contradictions relevées (à trancher par le dessinateur de la maquette)
- La liste des remboursements dit compte 4674, la fenêtre 4684.
- N11.9-travaux-d-inventaire montre encore « Sans objet » sur les lignes stock/dotations et « Charge constatée d'avance · logiciel de sauvegarde », alors que les pages W15 retirent « Sans objet » sur ces lignes et écrivent « Charges constatées d'avance » ; les boutons « Sans objet » des lignes stock et dotations (#30, #36) restent à dessiner.

### Contrôles
`verifier.py 11` : **RÉSULTAT : OK**, 0 « à décider » (4 536 éléments). Pas de contrôle visuel ni de parcours pour cette partie.

### Rejouer
Appliquer `python3 -I parties/11/outils/w15.py` après le générateur de la partie ou après `inventaire.py` (statique, idempotent : il retire d'abord ses entrées `"lot": "W15"`, puis rétablit en tête de `regles`, avec `remplace: true`, les décisions antérieures que les nouvelles pages ont fait basculer en mécanique, sauf celles que le lot change exprès) ; puis `construire.py`, `verifier.py`. États d'avant le lot : `sauvegardes-moteur/avant-w15/11/`.

## W16 (20/12/2026)

Liens des pages nouvelles et des pages à part posés par `outils/w16.py` (entrées marquées `"lot": "W16"`) ; détail dans `../../../RAPPORT-W16.md`.

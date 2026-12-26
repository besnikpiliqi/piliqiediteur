# Rapport · partie 17 (moteur de maquette cliquable)

## Temps
Début 02:38:35 UTC, fin 02:56:35 UTC (`date -u`) : environ 18 minutes.

## Éléments
- 129 pages, 6 104 éléments cliquables : 4 061 décidés mécaniquement (67 %), 2 043 « à décider » (205 gestes).
- Les 2 043 : 1 600 décidés par règle de clé (177 règles), 443 par élément. Tout est produit par `outils/generer.py` (relançable : `python3 -I parties/17/outils/generer.py`, puis `construire.py` et `verifier.py`) ; chaque décision porte sa `raison`.
- Répartition de mes 2 043 : 888 « hors », 715 liens (dont 59 « Autre exemple »), 300 affichage, 140 « à dessiner ». 52 « au plus proche ».
- Par zone : menu 991 (689 hors, 294 liens, 8 à dessiner), contenu 993 (370 liens, 300 affichage, 196 hors, 127 à dessiner), fenêtres 59 (51 liens, 3 hors, 5 à dessiner).

## Marques (toute la partie, après construction)
liens 968 (dont « Autre exemple » 67), hors 3 752, à dessiner 140 boutons (32 écrans), affichage 1 176, sans effet 1.

## Pages atteignables depuis « Commencer » (R17.1-tva-a-preparer)
62 sur 129 par les seuls liens (130 sur 130 depuis l'index). Les 67 autres :
- le côté société (E17.*, F17.20/22, N17.7 à N17.10, Q17.7, F17.2/F17.4) : on y entre par le menu de ce compte, jamais depuis un compte de cabinet (règle de la politique, cabinet ↔ société refusé) ;
- des états qu'aucun bouton ne produit, parce qu'ils viennent d'un événement extérieur (accord du client, rejet de la DGFiP, rectificative, exercice clos, lettre non signée, budget dépassé) ou d'un autre compte (échéancier du juriste) ;
- les doublons de corrections F17.12 (variantes N13.4 / F16.16 du même écran).

## Choix principaux
- Onglets du dossier (TVA, Contrôles, Mission, Conseil et IS, Écritures, Charges, Déclaration 2035) : page du même compte et du même dossier (page d'arrivée choisie : TVA « à préparer », Contrôles, Mission du chef de mission, liasse préparée ; côté propriétaire : clôture étape 1, lettre à signer, liasse déposée) ; sinon même écran d'un autre dossier ou compte du cabinet (« Autre exemple »). « Écritures » prend l'écran du même rôle (Lebrun Mobile), pas celui de l'assistante.
- Entrées de menu : règle 7 stricte (même compte). Un dossier a sa page d'arrivée par compte ; sans page de ce compte : « hors » vers l'écran d'une autre partie (même compte, sinon même côté). Quand l'écran n'est dessiné dans cette partie que pour un autre compte du même côté : « hors » avec `cible_hors` = « 17:<page> » (le lien est refusé par la règle 7 ; la `raison` le dit), jamais « à dessiner ». Même traitement pour deux résultats de fenêtre d'un compte de cabinet dessinés pour le propriétaire de la société (CA3 notée, dépôt noté).
- Flux dessinés suivis : préparer → préparée → envoyée pour accord ; accord → télétransmise ; rejetée → reprendre ; clôture étapes 1 à 6 et exercice clos ; liasse / 2035 / TVA « noter le dépôt » et leur fenêtre ; livrables (composer, attestation refusée, remettre, remis) ; lettre de mission (rédiger, signer, envoyer, déposer hors de PILIQI) ; honoraires (émettre, mettre de côté) ; comptes de paiement des impôts ; accord sur la CA3 (propriétaire).
- Tableau « Ce qui est déjà saisi » des charges (cases ✓ et !) : affichage (la liste du mois est déjà dans la page) ; points « · » et « Ajouter une charge » : fenêtre de la partie 04.
- « Vingt jours précédents / suivants » : « au plus proche » vers les fenêtres dessinées de l'échéancier (dates 2028, états et natures) pour le chef de mission, affichage ailleurs.
- « Fermer » / « Annuler » : proposition de l'inventaire, ou page d'où l'on vient (7 pages sans proposition, listées dans `outils/generer.py`, tableau FERMER). Pour la fenêtre « Déposer la lettre » (client non lié), la page proche est la synthèse du dossier, la mission avant dépôt n'étant pas dessinée.

## Écrans à dessiner (32 écrans, 140 boutons) · classement
**Manque pour le code** (aucune règle ni écran ne dit ce que fait le geste ; 6 écrans, 19 boutons) :
- Relance envoyée au client pour l'accord sur la CA3 (« Relancer le client », R17.1-tva-envoyee-pour-accord).
- Feuille maîtresse d'un cycle de révision (« Ouvrir la feuille maîtresse », R17.2-revision-cycles-et-visas).
- Correction d'une saisie de temps et retrait d'une saisie de temps (« Corriger » / « Retirer », N17.4-mon-temps-saisie-et-semaine, 6 + 6) : les règles disent que chacun saisit son temps, pas comment il le corrige ni le retire.
- Retrait d'un compte de paiement des impôts, confirmation (« Retirer », N17.8, 4 boutons).
- Comptes arrêtés après « Enregistrer l'arrêté » (Q17.7 option a : question ouverte, non tranchée).

**Manque pour la maquette seulement** (le code le sait par une règle ou un écran voisin ; 26 écrans, 121 boutons) :
- Fichiers téléchargés : compte rendu EDI, les deux dépôts, CA3, 2035 (PDF et tableur), PDF (lettre, liasse), livre-journal, état des charges, livrable d'un client non lié ; lecture du PDF de la lettre (N17.7).
- Crédit de TVA : saisie ou modification par le propriétaire (16 boutons des pages E17.1) ; modification et correction par l'expert-comptable déclaré (F17.4, 2 + 2).
- Écritures et FEC : saisie d'une écriture, mois figé, FEC produit, FEC produit et remis (F17.12, 5 + 3 + 1 + 1).
- Charges (`charges-et-tva.md` : « Corriger » crée une extourne et une charge nouvelle ; pièce jusqu'à dix fichiers) : correction d'une charge validée (14), modification (4), suppression (10), saisie des chiffres d'une pièce sans chiffres (6), aperçu de la pièce (22).
- Résultats voisins non dessinés : TVA d'un dossier non lié après « Enregistrer la note » ; honoraires après l'émission des cinq factures prêtes ; dossier du Dr A. K. après « Accepter » et après « Refuser ».
- Menu « Justificatifs » de l'expert-comptable déclaré (8) : aucune page de la maquette ne le montre.

## Liens « hors » vers cette même partie (cible enregistrée, lien refusé par la règle 7 ou cabinet ↔ société)
- Menu : « Contrôles » de J. Morel (24 boutons) → 17:N17.9-controles-de-la-comptabilite-proprietaire ; « Mission et honoraires » de J. Masson, L. Fontaine et R. Lambert (10) → 17:E17.2-mission-et-honoraires-mandat-temps-passe-et-ordre ; « Mon temps » de Claire D. (2) → 17:N17.4-mon-temps-saisie-et-semaine.
- Fenêtre : « Noter la CA3 » de l'expert-comptable → 17:E17.1-tva-de-la-societe-ca3-notee-par-l-expert-comptable-declare ; « Enregistrer le dépôt » de l'expert-comptable → 17:N17.10-impots-et-taxes-depot-note.

## Contradictions vues entre pages
Aucune contradiction de montant ou de date relevée dans les parcours cliqués (CA3 de novembre 2027, échéance « vers le 21 », dossier 0427). À signaler :
- l'échéancier chef de mission dit « Toutes 10 », la page « dates 2028 » dit « Toutes 5 » avec la même ligne d'en-tête « CA3 à préparer 3 » : les fenêtres de vingt jours ne sont pas cohérentes avec un décalage de vingt jours (décembre 2027 → janvier 2028, mai 2027) ; j'ai donc marqué ces liens « au plus proche » ;
- « Portefeuille » est une entrée du menu du cabinet qu'aucune page dessinée ne porte (seule « Juridique du portefeuille », partie 18) : « hors » avec `cible_hors: null` pour les 5 comptes de cabinet (à relier avec la passe sur toute la maquette) ;
- le même écran « Charges » est dessiné pour l'expert-comptable (E14.1) et pour la collaboratrice (R14.2) avec des lignes et montants différents (loyer 2 520 € contre 2 760 €) : voulu (sociétés différentes), à ne pas confondre.

## Contrôles
- `verifier.py 17` : **RÉSULTAT : OK**, 0 « à décider ».
- Pixels (page « Commencer » R17.1-tva-a-preparer et page à fenêtre N17.3-remettre-au-client) : 5 des 8 comparaisons montrent quelques pixels différents, de 35 à 9 260 px, tous sur les marques posées sur les boutons (contours, grisés) ; aucun défilement horizontal, aucune erreur de page. Captures gardées : 2 (R17.1 clair 1280, original et construit) + 3 du parcours = 5 images dans `controle/`.
- Parcours cliqué (Playwright, sous verrou) : Commencer → « Préparer la déclaration » → « Valider et envoyer au client » → « Mission » → « Conseil et IS » → « Noter le dépôt » → « Fermer » (6 clics, toutes les pages attendues) puis trois retours du navigateur : OK.

## Ce qui m'a gêné dans le moteur ou la politique
- Une entrée de menu dont l'écran n'est dessiné que pour un autre compte de la même partie n'a aucune décision propre : le lien est refusé (règle 7), « à dessiner » n'est plus permis, et `cible_hors` vise une autre partie. J'ai enregistré `cible_hors: "17:<page>"` (le moteur et `verifier.py` l'acceptent) ; la reliure globale devra lire ces valeurs comme des pages de la même partie.
- `cible_hors` d'un onglet posé mécaniquement prend le premier candidat de l'index, parfois un état exceptionnel (« membre retiré », « pièces sans signataire »). Je l'ai remplacé par un état courant quand je réutilise cette cible ; les décisions mécaniques gardent la valeur du moteur.
- Non reconnus comme affichage : « Vingt jours précédents / suivants », « Afficher 110 de plus », les cases `chcase`, « Télécharger ».
- Un compte « Expert-comptable déclaré » (JP) est rangé côté cabinet : ses fenêtres ne peuvent mener à la page « notée » du propriétaire de la société.

## Lot W15 (20/12/2026)

### Pages ajoutées
R17.1-tva-relance-envoyee, N17.4-mon-temps-corrigee-retiree-facturee, N17.8-retirer-un-compte-de-paiement-fenetre, N17.8-compte-de-paiement-retire.

### Décisions ajoutées (33 entrées dont 5 règles)
- R17.1-tva-relance-envoyee : copie de R17.1-tva-envoyee-pour-accord (5 éléments).
- N17.4 (nouvelle) : 8 « Corriger / Retirer » → à dessiner (écrans de la saisie en édition / confirmation).
- N17.8 : fenêtre « Retirer » : Fermer/Annuler → réglages, « Retirer le compte » → N17.8-compte-de-paiement-retire ; page retirée : bouton → fenêtre (autre exemple).
- Rétablies : « Portefeuille » PR/IB/SV/ML, « Paramètres fiscaux » JM (7, → page N17.8-reglages…).

### Éléments reliés (page, bouton : avant → après)
- R17.1-tva-envoyee-pour-accord, « Relancer le client » : à dessiner → R17.1-tva-relance-envoyee.
- N17.4-mon-temps-saisie-et-semaine, « Corriger » (Hôtel 1h15) et « Retirer » (bulletin 0h45) : à dessiner → N17.4-mon-temps-corrigee-retiree-facturee.
- N17.8 réglages fiscaux et ajout de compte, « Retirer » (4 : 2 exacts, 2 « autre exemple ») : à dessiner → N17.8-retirer-un-compte-de-paiement-fenetre.
- 30 « Portefeuille » du propriétaire (CD) : hors sans cible → hors 13:N13.6-portefeuille-proprietaire.
- 8 « Justificatifs » du compte JP : à dessiner → hors 16:N16.1-justificatifs-expert-comptable-declare.

### À dessiner restant
140/32 → 133/29. Ajoutés : 4 « Correction d'une saisie de temps » et 4 « Retrait d'une saisie de temps » (autres lignes de la semaine), « **manque pour la maquette seulement** » (la page N17.4 corrigée/retirée montre le résultat ; les autres lignes en sont des variantes). Aucun « manque pour le code ».

### Pages atteignables depuis « Commencer »
64/133 ; R17.1-tva-relance-envoyee et N17.4-mon-temps-corrigee-retiree-facturee le sont ; les deux pages N17.8 (comptes de paiement) ne le sont pas.

### Rejouer
Rejouer : générateur de la partie (s'il y en a un), puis `python3 -I parties/17/outils/w15.py` (statique, sans effet de bord hors `decisions.json`, idempotent : il retire d'abord ses propres entrées marquées `"lot": "W15"`), puis `inventaire.py`/`construire.py`/`verifier.py`. Après `inventaire.py`, des décisions mécaniques ont changé (nouvelles pages → règles 2, 3, 7) : `w15.py` rétablit en tête de `regles` (avec `remplace: true`) les décisions antérieures perdues, sauf celles que le lot change exprès. États d'avant le lot : `sauvegardes-moteur/avant-w15/17/`.

### Contrôles
- `verifier.py 17` : **RÉSULTAT : OK**, 0 « à décider » (6 245 éléments).
- Pixels (R17.1-tva-relance-envoyee) : 1 vue sur 4 avec 35 pixels différents dans l'en-tête (écart max 3), bruit déjà relevé ; aucune erreur de page.
- Parcours cliqué (Playwright, sous verrou) : Commencer R17.1-tva-a-preparer → « Préparer la déclaration » → « Valider et envoyer au client » → « Relancer le client » → R17.1-tva-relance-envoyee : OK, aucune erreur JS. Capture : `controle/W15-parcours-fin.png`.

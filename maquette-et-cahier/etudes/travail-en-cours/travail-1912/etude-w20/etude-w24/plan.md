# Plan W24 : les écrans du cabinet reprennent la disposition de leur modèle

Chemins : `EC` = `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/`, `W` = `/tmp/claude-0/s/776445562285/scratchpad/etude-w20/`, `R` = `/home/user/piliqiediteur/.claude/rules/` (lecture seule).

## La décision

Décision de l'éditeur du 20/12/2026 (`R/nouveau-piliqi.md` l. 19, `R/ecrans.md` l. 17, `R/cabinet-hors-des-etablissements.md` l. 23) : un écran modernisé de l'espace du cabinet qui a un modèle dans la maquette unique garde la disposition de ce modèle (cartes, grilles à deux colonnes, onglets et leur nombre, puces, tuiles de chiffres, frises d'étapes, tableaux, blocs). Il y ajoute tout ce que l'écran modernisé avait de plus et ce que les règles changent, sans rien perdre. « Charges » et « TVA » sont le même écran dans la société et dans le dossier ; seuls les gestes suivent les droits de chacun (`charges-et-tva.md` l. 12, `declaration-de-tva.md` l. 22). Une règle passe toujours avant le modèle : ce qu'elle retire ou change le reste.

Sources de ce plan : le relevé `W/travail/audit-modeles/rapport.md` (tableau 1 et parties 2 et 4), ses captures du modèle `W/travail/audit-modeles/modeles/*.png` et ses montages `W/travail/audit-modeles/mont/*.png`, les pages d'essai déjà refaites (W23, W23b, W23c), les bandes des pages et les règles relues à leur ligne. Les listes de pages ont été refaites depuis le contenu des pages (`etude-w24/outils/onglets.json`, `fiches.json`, `listes.json`), pas depuis `groupes.json`, qui était incomplet.

## Les sortes de pages

- **Page principale** : la vue elle-même, dans un état (rôle, refus partiel, vide, bandeau…). Son contenu est redessiné.
- **Page de fond** : une fenêtre, un menu ou une cloche ouverts sur la vue, qui se voit derrière. Seul le fond est redessiné, comme la page principale du même état ; la fenêtre ne change pas.
- **Copie** : une page de `images-module-1d/` (`images-module-<partie>-<page>.html`, celle que lit la maquette cliquable) ou une page `F…-<page>` d'une autre partie, identique octet pour octet à sa page d'origine. Quand l'origine est refaite, la copie la reprend octet pour octet, puis ses quatre images sont recapturées. Chaque copie compte dans la limite de 15 pages d'un lot.
- **Page de correction à elle** : une page `F…-<page>` qui a son propre titre et sa propre bande (« Correction proposée », « · correction »). Elle est redessinée comme l'origine, en gardant son titre et sa bande.
- **Hors du lot** : refus sans contenu de la vue, sous-écran sans modèle, fenêtre qui cache toute la vue, page déjà refaite. Rien ne change ; la raison est dite plus bas.

Jamais de page `depart-*` (dans `images-module-1d/`, `images-module-26b/` ni ailleurs) : ce sont les instantanés des pages de départ des lots passés ; elles gardent l'ancienne disposition et ne se touchent jamais. Jamais `m01.js` ni `piliqi-demo.html`.

Un tableau large (accueil : dix colonnes ; équipe : sept colonnes de rôles ; journaux) défile en lui-même dans sa carte, comme le `.tw` du modèle (`overflow-x:auto` sur la boîte du tableau) : à 390, la page ne défile jamais de côté.

Aucun lot W24 ne crée de page : il n'a pas de fichier `W/lots/W24x.json` et ne passe pas la porte `porte-w20.py`. Plusieurs pages corrigées sont la page de départ d'entrées de lots passés (W20b, W20c, W20g, W20h, W20i, W20j, W20o, W20p, W20r, W23e) : relancer la porte de ces lots avant le commit dirait « page de départ changée », c'est attendu. Les libellés que lisent leurs liens (`W/lots/*liens*.json`, et `depart.libelle` de `W/lots/W*.json`) restent tous dans la page.

## Les vues qui suivent déjà leur modèle

Les vues du tableau 1 que le relevé dit conformes ne changent pas. Trois vues qui s'écartent n'ont rien à reprendre, car tout leur écart vient d'une règle :

- **Synthèse du dossier (15)** : rien ne revient du modèle. Ses six tuiles et son graphique « Chiffre d'affaires par mois » sont retirés par la règle : ni chiffres clés ni graphiques d'un client pour le cabinet (`cabinet-hors-des-etablissements.md` l. 22 ; `tableau-de-bord.md` l. 84). Le reste suit déjà le modèle au même gabarit (capture du modèle à 1280 dans `mont/dos-synthese.png`) : « Avancement » à côté de « Prochaines échéances », « Équipe » à côté de « Contrôles », puis « Mission » et « Activité » : la grille `.g3` du modèle passe elle-même à deux colonnes à cette largeur (requête de conteneur du modèle). Aucune page. La question Q16.2 (tuiles de la synthèse), encore ouverte chez l'éditeur, peut seule changer cela.
- **À traiter (16 du relevé, écran 216)** : rien ne revient. La page est retirée : l'accueil est le seul endroit où se rassemble ce qui reste à faire, et aucun menu n'affiche de nombre (`tableau-de-bord.md` l. 32) ; l'« À faire » de l'accueil du cabinet a ses puces Tout, Urgent, En attente, Pour information et son filtre par dossier (`echanges-cabinet-client.md` l. 25). Aucune page.
- **Menu latéral (32)** : rien ne revient. La disposition est déjà celle du modèle (icônes, groupe des dossiers avec carré de couleur, code et point). Les noms et les entrées viennent des règles : menu le même pour chaque membre, sans les pages de gestion du propriétaire (`ecrans.md` l. 100) ; « Juridique » après « Portefeuille » (`missions-du-cabinet.md` l. 50) ; « Accueil » unique (`cabinets.md` l. 40) ; pas d'« À traiter » ni de nombre (`tableau-de-bord.md` l. 32). Aucune page. L'ordre des entrées est la question 2.

---

## 1. Ventes et achats : « Journaux » et « Mois par mois » (lots W24a et W24b)

Modèle : compte `claire`, `{ v: 'dos', d: '0633', t: 'vach' }`, vues « Journaux » et « Mois par mois » ; pages d'essai refaites : `EC/images-module-14/R14.1-journal-ventes.html` et `R14.1-mois-par-mois.html` (lot W23b), qui servent d'exemple.

**Revient du modèle**
- Une seule carte `cpt-card` par vue.
- Dans « Journaux », les onglets des journaux dans un `cx-seg`, chacun avec son icône et son nombre (`span.n`) : « Ventes », « Achats », « Encaissements », « Clôtures de caisse ».
- La ligne de titre du journal : icône, « [Journal] · novembre 2027 », bulle « i », code du journal ; à droite les boutons.
- Le tableau du modèle : en-têtes clairs, lignes fines, montants à droite, TTC en gras, numéro de pièce en police à chasse fixe et couleur de lien.
- Dans « Mois par mois », les chiffres du mois en `cpt-ks` (étiquette, grand montant, ligne dessous) et une carte par établissement du lien (`cpt-etab` : ventes, encaissements, caisse, achats, à vérifier).

**Reste de l'écran modernisé**
- Le choix « Exercice 2027 » et ses mois, la ligne du rôle, l'encadré « Seulement les pièces comptables… », le sélecteur « Journaux · Mois par mois · Suivi des pièces ».
- Les colonnes de la page (Date, Pièce, Établissement, Journal, Libellé, Nom sur la pièce, HT, TVA, TTC), la colonne « Paiement en ligne » des pages R23.1, le total, la pagination.
- « Préparer le ZIP du mois » et « Exporter » (`cabinet-hors-des-etablissements.md` l. 24 et l. 27).
- La bascule « Mois » / « Exercice », « Stock à la fin du mois », « Marge à 20 % », « Voir l'état du stock à une date », le tableau « Mois par mois · exercice ».

**Reste retiré ou changé par une règle**
- Pas d'onglet « Avoirs » : les avoirs des clients sont dans « Ventes », ceux des fournisseurs dans « Achats » (`cabinet-hors-des-etablissements.md` l. 26).
- Une case fermée laisse son journal visible et grisé, « Non accordé par [client]. » ; avec les huit cases fermées, seul « Mois par mois » reste (l. 32).
- Société suspendue : la lecture continue, avec un bandeau qui dit son état, jamais son motif (l. 33 et l. 34).
- « Établissement », jamais « magasin » (`societe-et-etablissements.md`, rappel de `CLAUDE.md`).

**Pages, lot W24a (journaux)**
1. `images-module-14/R14.1-journal-achats.html` : Troc Multimédia, journal « Achats » ; onglet « Achats » allumé.
2. `images-module-14/R14.1-journal-encaissements.html` : Lebrun Mobile, journal « Encaissements ».
3. `images-module-14/R14.1-journal-clotures.html` : Mobile Express, journal « Clôtures de caisse ».
4. `images-module-23/R23.1-ventes-et-achats-encaissements-paiement-en-ligne.html` : comme 2, avec la colonne « Paiement en ligne ».
5. `images-module-23/R23.1-ventes-et-achats-clotures-paiement-en-ligne.html` : comme 3, avec la colonne « Paiement en ligne ».
6. `images-module-14/R14.1-case-close.html` : Troc Multimédia, case « Paiements » fermée : l'onglet « Encaissements » (et « Clôtures de caisse » si la page le grise) reste dans le `cx-seg`, grisé, avec « Non accordé par Troc Multimédia. » (l. 32).
7. `images-module-14/R14.1-huit-cases-fermees.html` : Lebrun Mobile, les quatre onglets grisés « Non accordé », le lien « Ouvrir « Mois par mois » » gardé (l. 32).
8. `images-module-14/R14.1-cabinet-non-verifie.html` : Maison Ferrand, cabinet plus vérifié : les quatre onglets grisés, la phrase « Les pièces ne se lisent plus · Votre cabinet n'est plus vérifié » gardée.
9. `images-module-14/R14.1-societe-suspendue.html` : Maison Ferrand, bandeau de la société suspendue (l. 33 et l. 34) au-dessus de la carte ; onglets « Ventes 60 · Achats 6 · Encaissements 158 · Clôtures de caisse 52 » dans le `cx-seg`, avec le journal que la page montre.
Les fenêtres du lot W23e (fini) posées sur ces journaux : fond redessiné comme la page 1 ou 2, fenêtre inchangée.
10. `images-module-14/R14.1-fenetre-facture-d-achat.html` : sur `R14.1-journal-achats` (F-2027-0988).
11. `images-module-14/R14.1-fenetre-facture-d-achat-piece-manquante.html` : sur `R14.1-journal-achats` (F-2027-1011).
12. `images-module-14/R14.1-fenetre-rachat.html` : sur `R14.1-journal-achats` (RB-NTE-2027-0412).
13. `images-module-14/R14.1-fenetre-piece-en-question.html` : sur `R14.1-journal-achats` (F-2027-0988).
14. `images-module-14/R14.1-fenetre-encaissements.html` : sur `R14.1-journal-encaissements` (TK-LYN-2027-005012).

**Pages, lot W24b (mois par mois, fenêtres sur le journal des ventes, expert-comptable déclaré)**
1. `images-module-14/R14.1-mois-par-mois-exercice.html` : Lebrun Mobile, bascule sur « Exercice » : chiffres de l'exercice en `cpt-ks`, une carte par établissement sur l'exercice, tableau « Mois par mois · exercice 2027 ».
2. `images-module-26b/F26.22-R14.1-mois-par-mois.html` : copie de l'ancienne `R14.1-mois-par-mois` ; elle reprend octet pour octet la page refaite en W23b.
3. `images-module-14/R14.1-export.html` : fenêtre « Exporter le journal des ventes » sur le journal des ventes de Maison Ferrand : fond redessiné comme `R14.1-journal-ventes` refaite (onglets dans le `cx-seg`, titre du journal, tableau visible derrière le voile).
4. `images-module-14/R14.1-zip-du-mois.html` : fenêtre « Préparer le ZIP de novembre 2027 », même fond.
5. `images-module-14/N14.1-ventes-et-achats-journaux.html` : espace de la société, expert-comptable déclaré, avec ses choix « Période » et « Établissement » gardés.
6. `images-module-1d/images-module-14-N14.1-ventes-et-achats-journaux.html` : copie de 5.
7. `images-module-14/N14.1-ventes-et-achats-mois-par-mois.html` : même espace, « Mois par mois ».
8. `images-module-1d/images-module-14-N14.1-ventes-et-achats-mois-par-mois.html` : copie de 7.
9. `images-module-14/N14.1-ventes-et-achats-case-fermee.html` : même espace, journal grisé « Non accordé » (l. 32).
10. `images-module-1d/images-module-14-N14.1-ventes-et-achats-case-fermee.html` : copie de 9.

**Hors du lot**
- Déjà refaites : `R14.1-journal-ventes`, `R14.1-mois-par-mois`, et toutes les pages du « Suivi des pièces » (W23 : `R14.1-suivi-des-pieces`, `R14.1-role-assistante`, `R14.1-mois-sans-piece`, `R14.1-avant-votre-lien`, `N14.1-ventes-et-achats-suivi-des-pieces` et sa copie 1d).
- Fenêtres qui cachent toute la vue, rien ne change : `R14.1-ticket-ouvert`, `R14.1-piece-et-questions`, `N14.1-ventes-et-achats-piece-ouverte` et sa copie 1d (W23e change leur fenêtre), `E20.10-r14-1-piece-ouverte-fichiers-recus-et-documents-joints`, `N14.2-etat-du-stock-cabinet`, `E19.13-etat-du-stock-cabinet`, `N19.1-comptages-et-casses-cabinet`, `N19.1-fiche-comptage-ou-casse-validee-lue-lecture-seul`.
- Les autres pages `R14.1-fenetre-*` (W23d et W23e) : leur fond est `R14.1-journal-ventes`, `R14.1-suivi-des-pieces` ou une autre fenêtre, déjà à la disposition du modèle.

## 2. Charges du dossier (lot W24c)

Modèle : compte `paul`, `{ v: 'dos', d: '0633', t: 'charges' }` et page de la société `shaddad`, `{ v: 'fin', t: 'charges' }` ; captures `W/travail/W23c/modele-charges-cabinet.png` et `modele-charges-societe.png`. Page d'essai refaite : `EC/images-module-14/R14.2-charges-collaboratrice.html` (lot W23c), qui sert d'exemple.

**Revient du modèle**
- Les tuiles en tête : « Charges validées en 2027 », « TVA récupérée », « À valider », « Renvoyées à la société ».
- Les choix « Période », « Vue », « Établissement », puis « Télécharger » et « Ajouter une charge ».
- La carte « Ce qui est déjà saisi » : une case par type et par mois, ses couleurs et sa légende.
- « Charges de novembre 2027 » avec les puces des mois, puis la liste : État, Type et date, Fournisseur et n°, (Établissement quand le lien en ouvre plusieurs), TTC, TVA déductible, gestes en icônes ; total du mois.
- La carte « La TVA du mois » : choix « Mois », quatre tuiles, tableau du trimestre « Réelle / Estimation ».

**Reste de l'écran modernisé**
- La ligne du rôle. Sous les onglets, tout est **identique à l'écran d'origine** (décision de l'éditeur du 21/12/2026 : il a refusé la page d'essai et demandé « comme l'écran d'origine ») : mêmes textes, mêmes boutons, mêmes gestes de ligne (une charge validée : « Corriger » seul, sans icône de pièce en plus ; à valider : pièce, « Valider », modifier, renvoyer, supprimer), seuls les gestes que le rôle n'a pas disparaissent. La page d'essai refaite en W23f (`R14.2-charges-collaboratrice`) est l'exemple exact : prends son HTML sous la ligne du rôle comme gabarit.
- Les bandeaux d'état (sans signataire, report du crédit) et leurs phrases.

**Reste retiré ou changé par une règle**
- « Types de charge » et « Ajouter un type » : présents, comme l'origine, pour le comptable qui valide les charges ; absents pour un rôle qui ne valide pas (l'assistant) et quand aucune validation n'est possible (sans signataire valable) (`charges-et-tva.md` l. 31, changée le 21/12/2026).
- Les gestes suivent le rôle du dossier : l'assistant saisit, ne valide pas ; sans signataire valable, aucune validation (`charges-et-tva.md` l. 20 ; `equipe-du-cabinet.md` l. 36 à l. 41).
- « Établissement », jamais « magasin ».

**Pages**
1. `images-module-14/R14.2-charges-assistante.html` : Atelier Morel, Sarah V., assistante : pas de « Valider ».
2. `images-module-14/R14.2-charges-sans-report-du-credit.html` : Mobile Express (0641), lien qui ouvre 2 des 3 établissements : la colonne « Établissement » revient ; la phrase « Sans le report du crédit… 2 des 3 établissements » reste.
3. `images-module-14/R14.2-charges-sans-signataire.html` : Maison Ferrand (0702), 5 établissements : la colonne « Établissement » ; le bandeau « sans signataire » ; pas de « Valider ».
4. `images-module-17/N17.12-modification-charge-formulaire-edition-apres.html` : Lebrun Mobile, la liste du mois après la modification d'une charge.
5. `images-module-14/R14.2-renvoyer-une-charge.html` : fenêtre « Renvoyer la charge au client » ; fond comme la page d'essai.
6. `images-module-17/N17.12-modification-charge-formulaire-edition.html` : fenêtre « Modifier la charge » ; fond comme la page d'essai.
7. `images-module-17/F17.12-R14.2-charges-collaboratrice.html` : correction à elle (« Correction proposée », question 4) ; contenu comme la page d'essai, titre et bande gardés.
8. `images-module-17/F17.12-R14.2-renvoyer-une-charge.html` : correction à elle ; fond comme 5, fenêtre et bande gardées.

**Hors du lot**
- `R14.2-role-sans-acces` : Marc L., juriste, la page ne s'ouvre pas à son rôle ; rien de la vue ne se montre.
- `R14.2-charges-collaboratrice` et `R14.2-fenetre-charges-d-une-case` : déjà faites en W23c.
- Les pages « Charges » de la société suivent déjà le modèle (relevé, partie 4).

## 3. TVA du dossier (lots W24d et W24e)

Modèle : compte `paul`, `{ v: 'dos', d: '0427', t: 'tva' }` (et `d: '0633'`), page de la société `shaddad`, `{ v: 'fin', t: 'tva' }` ; captures `W/travail/W23c/modele-tva-cabinet.png`, `modele-tva-cabinet-0633.png`, `modele-tva-societe.png`. Page d'essai refaite : `EC/images-module-17/R17.1-tva-a-preparer.html` (lot W23c), qui sert d'exemple.

**Revient du modèle**
- Le bandeau du crédit en tête quand il y en a un ; le titre « TVA de [période] · CA3 » avec le grand montant à droite (`ph2` et `big-amt`).
- Quatre tuiles : « TVA de la période », « Estimation avec les charges à valider », « État », « Échéance ».
- La frise des six étapes du circuit (`ol.steps`), l'étape en cours marquée.
- L'alerte des charges à valider, la rangée de boutons.
- La grille « Déclaration CA3 » (tableau des lignes, libellés qui expliquent) | colonne « Comment ce montant est calculé », « Règles appliquées » en liste.
- La carte « Le crédit de TVA de la société » ; le tableau « Déclarations de TVA 2027 » avec sa colonne « État ».

**Reste de l'écran modernisé**
- La ligne du rôle, les gestes du cabinet selon le rôle (« Préparer la déclaration », « Envoyer pour accord », « Relancer le client », « Télétransmettre », « Noter le dépôt »), les mentions de chaque état (préparée, envoyée, accord donné, télétransmise, rejetée, remplacée, rectificative), « Historique des dépôts de la période ».
- « vers le JJ » pour l'échéance (`declaration-de-tva.md` l. 34).

**Reste retiré ou changé par une règle**
- Le comptable ne voit la TVA de la société que si son lien ouvre tous les établissements et la case des charges ; sinon l'onglet dit seulement la phrase de la règle, sans CA3 (`declaration-de-tva.md` l. 23 et l. 32).
- Rejet, remplacement, rectificative complète (`declaration-de-tva.md` l. 40 à l. 42).
- Société suspendue : aucune CA3 ne se prépare plus dans PILIQI ; la page, en lecture, dit que la société déclare elle-même hors de PILIQI (`declaration-de-tva.md` l. 55).
- Lien terminé : le dossier reste au cabinet en lecture, sans accès aux pièces ni aux partages (`equipe-du-cabinet.md` l. 72).
- Ni chiffres clés ni graphiques du client (`cabinet-hors-des-etablissements.md` l. 22).

**Pages, lot W24d (le circuit de la CA3)**
1. `images-module-17/R17.1-tva-preparee.html` : CA3 préparée le 10/12, Paul R. ; étape 2 marquée.
2. `images-module-17/R17.1-tva-collaboratrice-prepare-sans-valider.html` : Inès B., prépare sans valider.
3. `images-module-17/R17.1-tva-envoyee-pour-accord.html` : envoyée au propriétaire pour accord.
4. `images-module-17/R17.1-tva-relance-envoyee.html` : après « Relancer le client ».
5. `images-module-17/R17.1-tva-accord-donne.html` : accord donné le 14/12.
6. `images-module-17/R17.1-tva-teletransmise.html` : télétransmise et accusée ; dernière étape.
7. `images-module-17/R17.1-tva-rejetee.html` : rejetée le 14/12, motif.
8. `images-module-17/R17.1-tva-rejetee-apres-l-echeance.html` : rejetée après l'échéance.
9. `images-module-17/R17.1-tva-remplace-un-depot.html` : nouveau dépôt qui remplace, « Historique des dépôts de la période ».
10. `images-module-17/R17.1-tva-rectificative-a-la-baisse.html` : rectificative de septembre ; repère « Rectificative de la CA3 du JJ/MM », phrase du remboursement (l. 42).
11. `images-module-17/R17.1-tva-rectificative-apres-la-date-limite.html` : rectificative d'octobre, « Historique des dépôts ».
12. `images-module-17/R17.1-tva-sans-chef-de-mission.html` : état sans chef de mission.
13. `images-module-17/R17.1-tva-sans-signataire.html` : Maison Ferrand, sans signataire valable.
14. `images-module-17/R17.1-tva-lettre-de-mission-non-signee.html` : lettre de mission non signée.
15. `images-module-26b/F14.11a-R17.1-tva-preparee.html` : copie de 1.

**Pages, lot W24e (dossiers non liés, liens réduits, blocs de la TVA)**
1. `images-module-17/R17.1-tva-dossier-non-lie.html` : Boulangerie des Quais, dossier non lié : circuit réduit à ce qui se note.
2. `images-module-17/R17.1-tva-noter-le-depot.html` : fenêtre « Noter le dépôt de la CA3 » sur 1 ; fond comme 1.
3. `images-module-17/N17.1-tva-dossier-non-lie-apres-note-depot-ca3-etat-de.html` : après la note du dépôt.
4. `images-module-17/R17.1-tva-lien-partiel.html` : Lebrun Mobile, lien partiel : titre de la vue, puis seulement la phrase de la règle (l. 23 et l. 32) dans une carte du modèle ; pas de tuiles ni de frise.
5. `images-module-17/R17.1-tva-lien-termine.html` : Café Rivoli, lien terminé : bandeau, lecture seule, pas de CA3 à préparer ; tableau de l'année gardé.
6. `images-module-26b/F26.22-R17.1-tva-lien-termine.html` : copie de 5.
7. `images-module-17/R17.1-tva-societe-suspendue.html` : Hôtel des Tilleuls : bandeau, phrase de la règle (l. 55), pas de frise ni de bouton ; tableau de l'année gardé.
8. `images-module-17/R17.1-tva-trimestrielle-marge-et-ventes-dans-l-union.html` : Troc Multimédia, 4e trimestre : disposition complète, puis les blocs « TVA sur la marge », « Ventes dans l'Union », « E-reporting du mois », chacun dans une carte du modèle.
9. `images-module-14/N14.4-tva-sur-la-marge-cabinet.html` : la page ne montre qu'un bloc de l'onglet ; le bloc passe dans une carte du modèle (voir la question 5).
10. `images-module-14/N14.4-ventes-dans-l-union-et-e-reporting-cabinet.html` : même façon, deux blocs.
11. `images-module-14/N14.4-lien-sans-tous-les-etablissements.html` : Mobile Express, lien sur 2 des 3 établissements : la phrase de la règle (l. 23) et le bloc qu'elle laisse, en cartes du modèle.
12. `images-module-14/N14.5-guichet-unique-oss-cabinet.html` : blocs « Ventes dans l'Union », « Guichet unique (OSS) », « E-reporting du mois » en cartes du modèle.

**Hors du lot** : `R17.1-tva-a-preparer` (déjà faite en W23c) ; les pages « TVA » de la société suivent déjà le modèle (relevé, partie 4). Aucune des pages TVA n'a de copie dans `images-module-1d/`.

## 4. Fiche du dossier (lot W24f)

Modèle : compte `paul`, `{ v: 'dos', d: '0427', t: 'fiche' }` ; captures `modeles/dos-fiche.png`, montage `mont/dos-fiche.png`.

**Revient du modèle**
- Le titre « Fiche du dossier » et sa phrase, en tête.
- La grille à deux colonnes, dans l'ordre du modèle : « Identité » | « Fiscalité » ; « Mission et équipe » | colonne « Social » puis « Lien avec le client » ; « Dossier permanent » (avec son repère « 5/5 ») | « Prochaines obligations ».
- Les lignes clé / valeur, valeur alignée à droite.

**Reste de l'écran modernisé**
- « Lien avec le client » en détail (8 cases, 5 partages, « Mettre fin au lien »), les cartes « Comptabilité » et « Banques », la ligne du rôle ; elles se rangent dans la grille, à la suite.
- Les marques pointillées « Ajout » à l'écran disparaissent (marque de travail), le contenu reste.

**Reste retiré ou changé par une règle**
- « Pièce d'identité du dirigeant et bénéficiaires effectifs » : retiré (vigilance tenue par le responsable du dispositif, `equipe-du-cabinet.md` l. 24).
- Pas de montant de CFE : PILIQI n'estime pas la CFE ; une échéance n'a de montant que d'une déclaration préparée, copiée ou notée (`production-comptable-du-cabinet.md` l. 31).

**Pages, lot W24f**
1. `images-module-16/R16.2-fiche-chef-de-mission.html` : Atelier Morel, Paul R.
2. `images-module-16/R16.2-fiche-collaboratrice.html` : Troc Multimédia, Inès B.
3. `images-module-18/F18.2-R16.2-fiche-chef-de-mission.html` : correction à elle (question 4).
4. `images-module-18/F18.2-R16.2-fiche-collaboratrice.html` : correction à elle.
5. `images-module-26/F26.2-fiche-chef-de-mission-atelier-morel.html` : page à elle de la partie 26 (code d'activité), titre et bande à elle (`<aside aria-label=… class="annotation">`) ; redessinée comme 1, avec ce que sa bande y change.
6. `images-module-26/F26.2-fiche-collaboratrice-troc-multimedia.html` : même façon, comme 2.
7. `images-module-26b/F14.11a-F26.2-fiche-chef-de-mission-atelier-morel.html` : copie de 5.
8. `images-module-26b/F26.22-F26.2-fiche-collaboratrice-troc-multimedia.html` : copie de 6.
9. `images-module-26b/F26.22-R16.2-fiche-chef-de-mission.html` : copie de 1.
La fiche derrière la cloche, le menu du compte ou la palette (fond redessiné) :
10. `images-module-26/N26.2-cloche-ouverte-avec-sa-carte-vue-ines-b-membre-c.html` : fond comme 2.
11. `images-module-26/N26.2-cloche-ouverte-avec-sa-carte-vue-paul-r-membre-c.html` : fond comme 1.
12. `images-module-26/N26.2-menu-compte-ouvert-vu-ines-b-membre-cabinet.html` : fond comme 2.
13. `images-module-26/N26.2-menu-compte-ouvert-vu-paul-r-membre-cabinet.html` : fond comme 1.
14. `images-module-26/N26.2-palette-ctrl-k-ouverte-vue-ines-b-membre-cabinet.html` : fond comme 2.
15. `images-module-26/N26.2-palette-ctrl-k-ouverte-vue-paul-r-membre-cabinet.html` : fond comme 1.

**Hors du lot** : `R13.3-dossier-equipe-proposee` et `R13.3-dossier-lien-termine`, leurs copies `images-module-1d/images-module-13-R13.3-dossier-*`, `F26.22-R13.3-dossier-lien-termine` et sa copie 1d : elles n'ont pas la barre d'onglets du dossier et ne montrent que ce que la partie 13 met sur le dossier (« Le dossier », « Équipe ») ; le modèle n'a pas cet écran.

## 5. Mission (lot W24g)

Modèle : compte `paul`, `{ v: 'dos', d: '0427', t: 'mission' }` ; captures `modeles/dos-mission.png`, `mont/dos-mission.png`.

**Revient du modèle**
- La grille à deux colonnes : à gauche « Lettre de mission » puis « Lettre de mission 2028 » avec ses deux lignes de signature « Cabinet » et « Client » et leur état, et la note bleue ; à droite « Temps passé en 2027 » avec le grand chiffre, « sur 142 h budgétées » et la barre, puis « Honoraires facturés » en tableau.

**Reste de l'écran modernisé**
- Le choix de l'exercice, la ligne du mandat, le temps par mission, par mois et par membre (pour les rôles qui le lisent), le tableau complet des honoraires, l'alerte de dépassement, « Télécharger le PDF ».

**Reste retiré ou changé par une règle**
- « Interne au cabinet » devient : le client lit le temps passé en total par mission et par mois, face au budget, jamais par membre ni par jour (`equipe-du-cabinet.md` l. 45).
- Les honoraires viennent de la lettre de mission signée et se facturent dans l'établissement de facturation du dossier (`production-comptable-du-cabinet.md` l. 28) ; numéros de factures de la série de cet établissement.
- La lettre de mission au modèle du cabinet, signée des deux côtés (`equipe-du-cabinet.md` l. 67).

**Pages**
1. `images-module-17/R17.4-mission-chef-de-mission.html` : Paul R.
2. `images-module-17/R17.4-mission-collaboratrice-son-temps.html` : Inès B., son temps seulement ; pas de colonne de droite « Honoraires » si la page ne l'a pas.
3. `images-module-17/R17.4-mission-lettre-non-signee.html` : Mobile Express, lettre 2027 signée par le cabinet seulement : ligne « Client » à signer.
4. `images-module-17/R17.4-mission-signataire-lettre-a-signer.html` : Claire D., signataire, lettre à signer.
5. `images-module-17/R17.4-mission-signee-hors-de-piliqi.html` : Dr A. K., dossier non lié, lettre signée hors de PILIQI.
6. `images-module-17/R17.4-mission-temps-au-dela-du-budget.html` : 148,5 h sur 142 h : barre pleine, alerte.

**Hors du lot** : `N17.4-temps-passe-du-dossier-par-membre` (sous-écran du temps, sans modèle) ; `N17.6-*`, `N17.16-*` et `F18.6-N17.6-*` (lettre de mission en préparation et ses fenêtres, sous-écrans sans modèle).

## 6. Conseil et IS (lot W24g, suite)

Modèle : compte `paul`, `{ v: 'dos', d: '0427', t: 'conseil' }` ; captures `modeles/dos-conseil.png`, `mont/dos-conseil.png`.

**Revient du modèle**
- La grille à deux colonnes : « Estimation de l'impôt sur les sociétés 2027 » à gauche, « Notes de conseil » à droite, à la place des « Pistes pour 2028 » du modèle (liste et note gardées dans leur allure).
- « Historique des estimations » en dessous, pleine largeur, en carte du modèle.

**Reste de l'écran modernisé**
- La ligne du rôle, les états (préparée, remise, dispense du 4e acompte), les cases du taux réduit, les gestes.

**Reste retiré ou changé par une règle**
- L'estimation est un travail du comptable, jamais un calcul de PILIQI ; taux réduit à trois cases (`missions-du-cabinet.md` l. 43).
- « Remettre au client » ; une estimation remise ne change plus, une nouvelle la remplace, l'ancienne reste lisible (l. 45).
- « Notes de conseil » (l. 48).

**Pages**
7. `images-module-18/R18.1-conseil-et-is-estimation-preparee.html`
8. `images-module-18/R18.1-conseil-et-is-estimation-remise.html`
9. `images-module-18/R18.1-conseil-et-is-dispense-du-4e-acompte.html` : Lebrun Mobile.
10. `images-module-18/R18.1-conseil-et-is-taux-normal-conditions-non-cochees.html`
11. `images-module-18/R18.1-conseil-et-is-hotel-des-tilleuls-collaboratrice.html`
12. `images-module-18/R18.1-conseil-et-is-dossier-non-lie.html` : Boulangerie des Quais.
13. `images-module-18/R18.1-onglets-societe-suspendue.html` : Hôtel des Tilleuls, bandeau de la société suspendue au-dessus de la grille.
14. `images-module-18/N18.1-notes-conseil-cours-modification.html` : la carte « Notes de conseil » en modification, dans la colonne de droite.
15. `images-module-18/N18.1-notes-conseil-cours-modification-apres.html` : après l'enregistrement.

**Hors du lot** : `N17.2-*` (liasse) et `N17.3-*` (livrables), sous-écrans sans modèle ; `R18.1-onglets-lettre-de-mission-sans-conseil` (« Ce que le cabinet ne lit pas », rien de la vue) ; `R18.1-onglets-sans-role-page-introuvable` (refus).

## 7. Paie et DSN (lots W24h et W24i)

Modèle : compte `claire`, `{ v: 'dos', d: '0427', t: 'paie' }` ; captures `modeles/dos-paie.png`, `mont/dos-paie.png`.

**Revient du modèle**
- Les quatre tuiles en tête (rangée `.tiles`).
- La grille à deux colonnes : carte « DSN de novembre · échéance le 15/12 » | carte « Décembre 2027 : variables ».
- Dans la carte DSN, la frise de trois étapes du modèle, adaptée aux états de la règle : « Pièces de paie déposées le 26/11 » → « À déposer avant le 15/12 » → « Déposée (notée) » (ou « Rejetée »).
- Le tableau des pièces de paie du mois dans l'allure du modèle (carte pleine largeur).

**Reste de l'écran modernisé**
- La carte « À faire », « DSN des mois passés », « Saisir l'écriture de paie », « Ouvrir » par salarié, les établissements employeurs (une paire de cartes DSN | variables par établissement), les gestes de chaque rôle.

**Reste retiré ou changé par une règle**
- PILIQI ne calcule aucun bulletin : « Bulletins » devient « Pièces de paie » (`missions-du-cabinet.md` l. 19).
- Les variables se demandent et se reçoivent par un échange « Paie » (l. 23).
- États d'une DSN : à déposer, déposée, rejetée ; PILIQI ne paie rien ; aucune DSN ne part de PILIQI tant que l'éditeur n'a pas choisi le canal (l. 28, l. 30, l. 31).
- Le propriétaire sans rôle de paie ne lit que les totaux du mois et l'état des DSN (`missions-du-cabinet.md` l. 15 ; `equipe-du-cabinet.md` l. 25).

**Pages, lot W24h (états de la page)**
1. `images-module-18/R18.2-paie-et-dsn-dsn-a-deposer.html` : Atelier Morel, état de référence.
2. `images-module-18/R18.2-paie-et-dsn-dsn-deposee.html` : frise à la 3e étape, « variables reçues ».
3. `images-module-18/R18.2-paie-et-dsn-dsn-rejetee.html` : frise « Rejetée », motif.
4. `images-module-18/R18.2-paie-et-dsn-aucune-paie.html` : Vincennes, DSN « néant » : tuiles à zéro du mois si la page n'en a pas d'autres, carte DSN seule.
5. `images-module-18/R18.2-paie-et-dsn-proprietaire-sans-role.html` : Mobile Express, totaux et états seulement : tuiles « Brut », « Salariés », puis les cartes DSN par établissement ; pas de tableau des pièces.
6. `images-module-18/R18.2-paie-et-dsn-etablissements-employeurs.html` : Mobile Express, trois établissements : tuiles, « À faire », puis une grille DSN | variables par établissement.
7. `images-module-21/R21.2-222-paie-et-dsn-pieces-d-un-salarie.html` : même dossier, comme 6.
8. `images-module-18/N18.2-dsn-teletransmise-piliqi-option-question-q18-2.html` : Troc Multimédia, option de Q18.2 : frise « Télétransmise ».
9. `images-module-18/Q18.2-dsn-qui-depose-option-a.html` : page de la question Q18.2, option a : même façon.
10. `images-module-26b/F14.11a-R18.2-paie-et-dsn-dsn-a-deposer.html` : copie de 1.
11. `images-module-26b/F18.19-R18.2-paie-et-dsn-dsn-a-deposer.html` : copie de 1.
12. `images-module-18/R18.2-paie-et-dsn-depot-remplace.html` : fenêtre « Déposer les pièces de paie » sur 1 ; fond comme 1.
13. `images-module-18/N18.2-apercu-compte-rendu-dsn-pdf.html` : aperçu du compte rendu sur 1 ; fond comme 1.

**Pages, lot W24i (fenêtres de la paie)** : fond redessiné, fenêtre inchangée.
1. `images-module-18/N18.1-cabinet-deposer-les-pieces-de-paie.html` : fond Troc Multimédia, comme 8 de W24h dans l'état « à déposer ».
2. `images-module-18/N18.1-cabinet-ecart-entre-le-brut-et-le-net.html`
3. `images-module-18/N18.1-cabinet-le-depot-remplace-le-precedent.html`
4. `images-module-26b/F26.22-N18.1-cabinet-le-depot-remplace-le-precedent.html` : copie de 3.
5. `images-module-18/N18.2-cabinet-noter-le-depot-de-la-dsn.html`
6. `images-module-18/N18.2-cabinet-dsn-rejetee.html`
7. `images-module-18/N18.2-cabinet-dossier-sans-signataire.html` : fond Maison Ferrand.
8. `images-module-18/N18.4-cabinet-demander-les-variables-du-mois.html`
9. `images-module-21/R21.2-222-paie-et-dsn-pieces-d-un-salarie-pret.html` : fond Mobile Express, comme 6 de W24h.
10. `images-module-21/N21.11-pieces-d-un-salarie-expire-cabinet.html`
11. `images-module-21/N21.11-pieces-d-un-salarie-inconnu-cabinet.html`
12. `images-module-21/N21.11-pieces-d-un-salarie-preparation-cabinet.html`
13. `images-module-21/N21.11-pieces-d-un-salarie-saisie-cabinet.html`

**Hors du lot** : `R18.1-onglets-lettre-de-mission-sans-paie` et `R18.1-onglets-partage-ferme-paie` (« Ce que le cabinet ne lit pas », rien de la vue).

## 8. Juridique (lot W24j)

Modèle : compte `marc`, `{ v: 'dos', d: '0427', t: 'juridique' }` ; captures `modeles/dos-juridique.png`, `mont/dos-juridique.png`.

**Revient du modèle**
- La grille à deux colonnes : « Vie sociale » (tableau et ses quatre boutons) | la fiche juridique en lignes clé / valeur (Forme, Dirigeant, Associés, SIREN, Clôture), suivie des réglages juridiques en cases.

**Reste de l'écran modernisé**
- Le titre « Associés et réglages juridiques », les associés (nom, titres, pourcentage), les gestes du rôle, les états (comptes à approuver, approuvés, délai passé), les formalités notées.

**Reste retiré ou changé par une règle**
- Associés et réglages juridiques (associé unique, dirigeant associé unique, délai des statuts, consultation écrite) (`missions-du-cabinet.md` l. 33).
- PILIQI ne tient pas les registres et ne fait signer aucun procès-verbal : la décision signée se dépose en PDF (l. 34).
- Les formalités se font sur le guichet unique, hors de PILIQI, et se notent (l. 36).
- Pas de « Résultat provisoire » ni de chiffre clé : ni chiffres clés pour le cabinet (`cabinet-hors-des-etablissements.md` l. 22), et le juriste n'ouvre que le juridique (`equipe-du-cabinet.md` l. 25).

**Pages**
1. `images-module-18/R18.3-juridique-comptes-approuves.html` : Atelier Morel.
2. `images-module-18/R18.3-juridique-comptes-a-approuver.html` : Mobile Express, Marc L.
3. `images-module-18/R18.3-juridique-associe-unique-dirigeant.html` : Troc Multimédia.
4. `images-module-18/R18.3-juridique-delai-passe.html` : Maison Ferrand, sans signataire ; la colonne de droite seulement si la page a la fiche.
5. `images-module-18/R18.3-juridique-fenetre-formalite.html` : fenêtre « Noter une formalité » ; fond comme 1.
6. `images-module-18/R18.3-juridique-fenetre-programmer.html` : fenêtre « Programmer l'approbation » ; fond comme 2.
7. `images-module-18/N18.3-apercu-document-juridique-depose-recepisse-depot.html` : aperçu ; fond comme 2.
8. `images-module-18/N18.3-cabinet-deposer-une-decision-et-noter-une-distribution.html` : fond comme 3.
9. `images-module-18/N18.3-cabinet-noter-le-paiement-et-la-2777.html` : fond comme 3.

**Hors du lot** : `R18.3-juridique-distribution`, `R18.3-juridique-fenetre-distribution`, `N18.9-ecriture-d-affectation-et-de-distribution` (sous-écran « Distribution des dividendes », sans modèle) ; les `R18.1-onglets-*` du juridique (« Ce que le cabinet ne lit pas »).

## 9. Accueil du cabinet (lots W24k, W24l, W24m, W24n)

Modèle : écran 209, compte `claire`, `{ v: 'c', t: 'dash' }`, et écran 110, `{ v: 'home' }` ; captures `modeles/accueil-c-209.png` et `accueil-portefeuille-110.png`, montage `mont/accueil-c-209.png`. La page fond 209 et 110 ; elle suit déjà 110 (tuiles, « À faire », « Échéances à venir », « Activité récente »).

**Revient du modèle**
- Le tableau de 209 pour la liste des dossiers : colonnes séparées, dans cet ordre : Dossier (code et nom), SIREN, État de la société, Fin d'exercice, Établissements (le nombre ouvert au lien), Factures à encaisser, Charges, Lié depuis, Mon rôle, Ouvrir. Aujourd'hui SIREN, établissements, fin d'exercice et date du lien sont tassés sous le nom. Les puces de filtre (Tous, Liés, Non liés, Invitations envoyées, Liens terminés) et le choix « Établissement de facturation » restent au-dessus. Le titre est la question 3.
- La carte « Vérification du cabinet » (phrase d'état et SIREN), au propriétaire, seulement tant que la vérification reste à finir (`cabinets.md` l. 40) : elle revient sur `R13.1-accueil-cabinet-non-actif` ; ailleurs, cabinet actif, le repère « Cabinet actif » reste seul.
- « Vos étapes » dépliée : la liste à cocher du modèle (rond vert coché, titre en lien, ligne de date dessous).

**Reste de l'écran modernisé**
- Les quatre tuiles, « Votre société », « À faire » et ses puces, « Mes signatures », « Échéances à venir », « Activité récente », « Cabinet actif », « Nouveau dossier », la ligne repliée « Vos étapes : les huit sont faites », les états du cabinet (non actif, suspendu, sans dossier, membre sans rôle).

**Reste retiré ou changé par une règle**
- « Ma démonstration » : retirée, la démonstration publique est la maquette (`demonstration.md` l. 18).
- « Bonjour Claire D. » et « Déconnexion » : un seul accueil (`cabinets.md` l. 40) ; « Déconnexion » est dans le menu du compte (`ecrans.md` l. 74 et l. 79).
- « Vos priorités » et « À traiter » : fondus dans l'« À faire » (`tableau-de-bord.md` l. 32 ; `echanges-cabinet-client.md` l. 25).
- « Mes dossiers » d'un membre : bornés aux dossiers où il a un rôle, son rôle sur chaque ligne (`cabinets.md` l. 40).
- Pas de montant de CFE dans les échéances (`production-comptable-du-cabinet.md` l. 31).

**Pages, lot W24k (pages principales du propriétaire)**
1. `images-module-13/R13.1-accueil-proprietaire.html` : tableau à colonnes ; vérification finie, pas de carte.
2. `images-module-1d/images-module-13-R13.1-accueil-proprietaire.html` : copie de 1.
3. `images-module-13/R13.1-accueil-proprietaire-etapes-depliees.html` : comme 1, avec « Vos étapes » en liste à cocher du modèle.
4. `images-module-13/R13.1-accueil-cabinet-non-actif.html` : la carte « Vérification du cabinet » revient (phrase de l'état, SIREN) ; tableau à colonnes des deux dossiers non liés.
5. `images-module-1d/images-module-13-R13.1-accueil-cabinet-non-actif.html` : copie de 4.
6. `images-module-13/R13.1-accueil-cabinet-suspendu.html` : la liste ne dit que nom, état et rôle (règle de la page) : tableau du modèle à ces trois colonnes et « Ouvrir ».
7. `images-module-13/R13.1-accueil-sans-dossier.html` : tableau vide du modèle, phrase « Aucun dossier pour le moment… ».
8. `images-module-1d/images-module-13-R13.1-accueil-sans-dossier.html` : copie de 7.
9. `images-module-18/F18.2-R13.1-accueil-proprietaire.html` : correction à elle (question 4).
10. `images-module-1d/images-module-18-F18.2-R13.1-accueil-proprietaire.html` : copie de 9.
11. `images-module-26b/F26.22-R13.1-accueil-proprietaire.html` : copie de 1.
12. `images-module-1d/images-module-26b-F26.22-R13.1-accueil-proprietaire.html` : copie de 11.
13. `images-module-24/R24.2-accueil-du-cabinet-espace-du-cabinet.html` : comme 1.
14. `images-module-1d/images-module-24-R24.2-accueil-du-cabinet-espace-du-cabinet.html` : copie de 13.
15. `images-module-24/R24.2-accueil-du-cabinet-menu-et-a-faire.html` : comme 1.

**Pages, lot W24l (membres et pages « après »)**
1. `images-module-1d/images-module-24-R24.2-accueil-du-cabinet-menu-et-a-faire.html` : copie de 15 de W24k.
2. `images-module-13/R13.2-accueil-chef-de-mission.html` : « Mes dossiers » en tableau à colonnes, rôle sur chaque ligne.
3. `images-module-13/R13.2-accueil-assistante-paie.html` : même façon, quatre dossiers.
4. `images-module-13/R13.2-accueil-membre-sans-role.html` : tableau vide, phrase gardée.
5. `images-module-13/N13.3-page-accueil-vue-ib-ines-b.html` : Inès B., comme 2.
6. `images-module-18/F18.2-R13.2-accueil-chef-de-mission.html` : correction à elle.
7. `images-module-18/F18.2-R13.2-accueil-assistante-paie.html` : correction à elle.
8. `images-module-26b/F26.22-R13.2-accueil-chef-de-mission.html` : copie de 2.
9. `images-module-13/N13.1-fenetre-noter-date-fin-relation-avec-client-dont-apres.html` : accueil après la note de la date de fin : comme 1 de W24k.
10. `images-module-18/N18.2-revue-annuelle-vigilance-dossier-apres.html` : même façon.
11. `images-module-26b/N26.22-noter-date-fin-relation-avec-client-apres.html` : même façon.
12. `images-module-26b/N26.22-revue-annuelle-vigilance-dossier-apres.html` : même façon.

**Pages, lot W24m (fenêtres et menus sur l'accueil)** : fond comme 1 de W24k, fenêtre ou menu inchangé.
1. `images-module-13/N13.1-fenetre-noter-date-fin-relation-avec-client-dont.html`
2. `images-module-18/N18.2-revue-annuelle-vigilance-dossier.html`
3. `images-module-26/N26.1-revue-annuelle-vigilance-dossier-cabinet.html`
4. `images-module-26b/N26.22-noter-date-fin-relation-avec-client.html`
5. `images-module-26b/N26.22-revue-annuelle-vigilance-dossier.html`
6. `images-module-24/N24.2-fenetre-changer-moyen-paiement-cabinet-exemple.html`
7. `images-module-21/R21.1-menu-du-cabinet-donnees-personnelles.html`
8. `images-module-1d/images-module-21-R21.1-menu-du-cabinet-donnees-personnelles.html` : copie de 7.
9. `images-module-22/R22.1-menu-du-cabinet-api-et-webhooks.html`
10. `images-module-1d/images-module-22-R22.1-menu-du-cabinet-api-et-webhooks.html` : copie de 9.
11. `images-module-25/R25.2-menu-du-cabinet-assistance-de-piliqi.html`
12. `images-module-1d/images-module-25-R25.2-menu-du-cabinet-assistance-de-piliqi.html` : copie de 11.
13. `images-module-26/R26.2-carte-de-notification-cabinet-une-carte.html`
14. `images-module-1d/images-module-26-R26.2-carte-de-notification-cabinet-une-carte.html` : copie de 13.

**Pages, lot W24n (bandeaux, menu du compte, cloche)** : fond comme 1 de W24k.
1. `images-module-26/N26.2-maintenance-bandeau-cabinet.html` et 2. sa copie `images-module-1d/images-module-26-N26.2-maintenance-bandeau-cabinet.html`
3. `images-module-26/N26.3-trop-de-demandes-cabinet.html` et 4. sa copie 1d
5. `images-module-26/N26.4-connexion-cabinet-perdue.html` et 6. sa copie 1d
7. `images-module-26/R26.1-menu-du-compte-du-cabinet-informations-legales.html` et 8. sa copie 1d
9. `images-module-26/R26.1-menu-du-compte-du-cabinet-ouvert.html` et 10. sa copie 1d
11. `images-module-26/R26.2-carte-de-notification-cabinet-ouverture-de-session.html` et 12. sa copie 1d
13. `images-module-26/R26.2-carte-de-notification-cabinet-trois-cartes.html` et 14. sa copie 1d

**Hors du lot** : les pages qui ne montrent que la carte « À faire » ou la page retirée « À traiter » (`R15.2-a-faire-du-cabinet` et sa copie 1d, `R15.2-a-faire-borne-au-role`, `R15.2-a-faire-filtre-par-dossier`, `R15.2-a-faire-vide`, `R15.2-a-traiter-retire`, `E3.13-a-traiter-changement-de-reglage-fiscal`, `F3.15-a-traiter-echeance-vers-le`, `F18.2-R15.2-*` et leurs copies, `F26.22-R15.2-a-faire-borne-au-role`) : rien de ce qui revient n'y est dessiné ; leur ligne repliée « Vos étapes » reste. `N25.20-opposition-*`, `N26.1-erreur-du-serveur-cabinet`, `N13.2-dossier-sans-role-page-introuvable` : pages de refus ou d'erreur. `E3.5-menu-du-cabinet-version-des-regles` montre encore l'ancien accueil « Bonjour Claire D. » derrière le menu : voir la question 6.

## 10. Équipe des dossiers (lot W24o)

Modèle : écran 219, compte `claire`, `{ v: 'team' }` ; captures `modeles/equipe-droits-219.png`, `mont/equipe-droits-219.png`.

**Revient du modèle**
- Le tableau « Affectation des dossiers » avec une colonne par rôle, à la place de la colonne « Autres rôles » : Signataire, Chef de mission, Collaborateur comptable, Assistant, Consultation, Gestionnaire de paie, Juriste (noms de `equipe-du-cabinet.md` l. 25).
- Dans chaque case : l'avatar et le nom ; le code du dossier en pastille de couleur.

**Reste de l'écran modernisé**
- Les onglets « Membres » / « Équipes des dossiers » et leur nombre, le bandeau « Un dossier est sans signataire », « Équipe du dossier » sur chaque ligne, « Nouveau membre », la note « En clair ».

**Reste retiré ou changé par une règle**
- La matrice « Droits par personne » : retirée ; les droits suivent le rôle dans chaque dossier (`equipe-du-cabinet.md` l. 25 et l. 36 à l. 41) et le menu est le même pour chaque membre (`ecrans.md` l. 100).
- « Comptable au quotidien » devient « Collaborateur comptable », « Accès au dossier » devient « Consultation » (l. 25).

**Pages**
1. `images-module-13/R13.4-equipes-des-dossiers.html` : propriétaire, neuf dossiers.
2. `images-module-26b/F26.22-R13.4-equipes-des-dossiers.html` : copie de 1.
3. `images-module-13/N13.2-equipe-du-dossier.html` : fenêtre « Équipe du dossier » ; fond comme 1.
4. `images-module-13/N13.2-equipe-du-dossier-deja-un-signataire.html` : même fond.
5. `images-module-13/N13.2-equipe-du-dossier-qualite-perdue.html` : même fond.
6. `images-module-26b/F26.22-N13.2-equipe-du-dossier.html` : copie de 3.

**Hors du lot** : l'onglet « Membres » (`R13.4-membres*`, `N13.2-page-membres-equipes-vue-*`), dont le modèle est l'écran 210 « Collaborateurs », déjà suivi ; `R13.4-designer-responsable` et `R13.4-nouveau-membre` (fenêtres sur l'onglet « Membres »).

## 11. Télécharger les documents (lot W24o, suite)

Modèle : écran 214, compte `claire`, `{ v: 'c', t: 'dl' }` ; captures `modeles/telecharger-214.png`, `mont/telecharger-214.png`.

**Revient du modèle**
- La carte du client choisi en tête.
- Les champs de dates et les puces de période, dont « Trimestre dernier », avec « Exercice en cours » (`emails-audit-fichiers.md` l. 56).
- Les cases des types, avec « Origine des factures d'achat et des avoirs fournisseurs » (l. 57), « Seulement les charges validées / Toutes » (l. 66) et « Toute la société (charges sans établissement) » (l. 67 et l. 68).
- La carte « Documents trouvés : N » : tableau à cases à cocher, « Tout sélectionner / Tout désélectionner », pagination et total de la sélection (l. 55).
- La carte « Format et téléchargement » : PDF (ZIP) ou CSV (l. 55), avec le bouton de la page « Préparer le téléchargement ».

**Reste de l'écran modernisé**
- « État du stock à une date » (l. 61), la liste des clients bornée au rôle (`equipe-du-cabinet.md` l. 43), le bloc « Vos téléchargements » des sept derniers jours sur la même page, qui se relit tant qu'un téléchargement se prépare (l. 70).

**Reste retiré ou changé par une règle**
- Préparation en arrière-plan, lien valable 7 jours ; une charge sans pièce est « Manquante » (l. 69 et l. 71).
- Droits : propriétaire, signataire, chef de mission et collaborateur comptable (`equipe-du-cabinet.md` l. 43 ; `emails-audit-fichiers.md` l. 72 à l. 74).

**Pages**
7. `images-module-14/R14.4-telecharger-les-documents.html` : propriétaire.
8. `images-module-14/R14.4-clients-du-membre.html` : membre, clients bornés à ses dossiers.
9. `images-module-26b/F26.22-R14.4-clients-du-membre.html` : copie de 8.
10. `images-module-14/R14.4-aucun-dossier.html` : aucun client : cartes du modèle vides, phrase gardée.
11. `images-module-14/R14.4-telechargement-pret-et-expire.html` : le bloc « Vos téléchargements » dans la carte du modèle, au pied de la page.

## 12. Journal des dossiers (lot W24p)

Modèle : écran 221, compte `claire`, `{ v: 'audit' }` ; captures `modeles/journal-dossiers-221.png`, `mont/journal-dossiers-221.png`.

**Revient du modèle**
- La liste « Dernières actions » en phrases : avatar, phrase (« Inès B. a validé… »), pastille du dossier, date et heure, lignes fines.

**Reste de l'écran modernisé**
- Les filtres « Du / au », « Dossier », « Membre », « Nature » ; la phrase de la période vide.

**Reste retiré ou changé par une règle**
- Le journal réunit, pour chaque membre, les seuls dossiers où il a un rôle ; période bornée, filtre par dossier, 50 lignes par page (`equipe-du-cabinet.md` l. 53).

**Pages**
1. `images-module-16/R16.7-journal-des-dossiers-proprietaire.html`
2. `images-module-16/R16.7-journal-des-dossiers-membre.html`
3. `images-module-26b/F26.22-R16.7-journal-des-dossiers-membre.html` : copie de 2.
4. `images-module-16/R16.7-journal-des-dossiers-periode-vide.html` : liste vide du modèle, phrase gardée.
5. `images-module-16/N16.1-journal-dossiers-vu-ib-ines-b.html` : Inès B.
6. `images-module-16/N16.3-journal-dossiers-vu-sv-sarah-v.html` : Sarah V.

## 13. Fenêtre « Nouveau dossier » (lot W24p, suite)

Modèle : fenêtre « Nouveau client » de l'écran 213, compte `claire`, `{ v: 'c', t: 'clients' }`, bouton « Nouveau client » ; capture `modeles/fenetre-nouveau-client.png`.

**Revient du modèle**
- Les deux étapes du modèle en tête de la fenêtre (étape 1 la société, étape 2 la mission), et le panneau « Ce que PILIQI paramètre seul ».

**Reste de l'écran modernisé**
- Les champs de la page (dénomination, SIREN, forme, fin d'exercice, régimes…), « Créer le dossier », « Annuler ».

**Reste retiré ou changé par une règle**
- Aucune recherche parmi les sociétés inscrites sur PILIQI : le cabinet qui crée un dossier ne lit aucune inscription (`isolation-et-lectures.md` l. 83) ; voir la question 1.
- Le choix de l'« Établissement de facturation » du dossier, par le propriétaire (`equipe-du-cabinet.md` l. 63).
- Pas d'honoraires dans la fenêtre : ils viennent de la lettre de mission (`production-comptable-du-cabinet.md` l. 28).

**Pages**
7. `images-module-13/R13.3-nouveau-dossier.html` : fenêtre ; le fond (liste des dossiers) ne change pas.
8. `images-module-1d/images-module-13-R13.3-nouveau-dossier.html` : copie de 7.

---

## Les lots

| Lot | Vues | Pages | Attend |
|---|---|---|---|
| W24a | Ventes et achats : journaux, et cinq fenêtres de W23e posées sur eux | 14 | W23e (fini) |
| W24b | Ventes et achats : mois par mois, fenêtres du journal des ventes, expert-comptable déclaré | 10 | — |
| W24c | Charges | 8 | — |
| W24d | TVA : le circuit de la CA3 | 15 | — |
| W24e | TVA : non lié, liens réduits, blocs | 12 | — |
| W24f | Fiche, et la fiche derrière la cloche, le menu du compte, la palette | 15 | — |
| W24g | Mission, Conseil et IS | 15 | — |
| W24h | Paie et DSN : états | 13 | — |
| W24i | Paie et DSN : fenêtres | 13 | W24h |
| W24j | Juridique | 9 | — |
| W24k | Accueil : propriétaire | 15 | — |
| W24l | Accueil : membres et pages « après » | 12 | W24k |
| W24m | Accueil : fenêtres et menus | 14 | W24k |
| W24n | Accueil : bandeaux, menu du compte, cloche | 14 | W24k |
| W24o | Équipe des dossiers, Télécharger les documents | 11 | — |
| W24p | Journal des dossiers, fenêtre « Nouveau dossier » | 8 | — |

En tout : les 15 vues du relevé qui s'écartent (12 avec des pages, 3 sans rien à reprendre), plus les vues « Journaux » et « Mois par mois » ; 16 lots ; 198 pages, copies comprises. Deux lots qui touchent des pages différentes peuvent tourner en même temps ; un lot dont une page recopie le fond d'une page d'un autre lot attend ce lot (colonne « Attend »).

## Ce que chaque lot fait de la même façon

Voir `consignes-W24a.md` et les suivantes : pages corrigées en place après copie dans `W/travail/W24x/avant/`, changements par un script Python, ligne « Corrigé le 21/12/2026 » en tête de la bande, quatre images recapturées par `cap-lot.sh`, `verifier.py` à 0 problème, liste fermée, `donnees-fixes-des-images.md` seulement complété à la fin, jamais de `depart-*`, liste des fichiers changés dans `W/travail/w24x-a-commiter.txt`.

Les points qu'aucune règle ni le modèle ne tranchent sont dans `questions.md` (questions 1 à 6) ; les consignes suivent l'option a en attendant la réponse de l'éditeur, sauf la question 6, qui n'est dans aucun lot. Les outils de cette étude (listes refaites depuis le contenu des pages, découpage, écriture des consignes) sont dans `etude-w24/outils/` : `lots.py` lit ce plan et écrit `lots.json`, `consignes.py` écrit les consignes depuis ce plan.

# Lot W26 « finitions » : vérification indépendante

Vérification faite sans rien changer aux pages, aux portes, au moteur ni aux listes. Toutes les sorties de la vérification
sont dans `relecture-finale/verif/`. Les 634 fichiers de sortie officiels ont la même empreinte avant et après
(`verif/md5-officiels-avant.txt`, `md5sum -c` : 0 écart).

## Verdict

- **Commit : NON en l'état.** Les points 1 à 4 bloquent : la correction Q2 laisse une incohérence nouvelle sur 50 pages et
  leurs captures, et trois corrections dites faites ne le sont qu'en partie (Q2, Q1, B5). Ce sont des corrections de texte
  courtes. Une fois ces quatre points corrigés, il faut recapturer les pages et compléter `a-commiter.txt` : les deux pages du
  point 2 et leurs captures n'y sont pas, car elles ne sont pas changées aujourd'hui.
- **Publication : NON en l'état.** Les points 1 à 4 bloquent, et le point 5 bloque aussi : l'entrée « Échanges » de Jean P.
  est faussée par B4 dans le moteur. Le point 6 date d'avant le lot ; le lot (M3) y envoie seulement 68 liens. Il ne bloque
  pas, mais il est à corriger dans la même passe. Après correction, il faut refaire les parties touchées, l'assemblage de
  publie-tout, `a-publier-v21.json` et les essais.

## Ce qui reste faux

### Bloquant pour le commit et la publication

1. **Q2 : tuile « À faire » non baissée (défaut nouveau, 50 pages, captures comprises).**
   - La ligne « 0633 Programmer l'approbation » est retirée. Ont baissé d'un : la liste, « Tout », « Pour information »,
     « Tous les dossiers » et « Lebrun Mobile ». Ne baisse pas : la tuile « À faire N · 8 urgentes ».
   - Avant les finitions, la tuile valait « Tout » ; maintenant elle vaut un de plus. Le constat demandait « À faire 44 » → 43.
   - Écarts : 26 pages tuile 44 pour une liste de 43 ; 19 pages 47 pour 46 ; 3 pages 45 pour 44 ; 2 pages 43 pour 42.
   - Liste des pages : `verif/q2-tuiles-fausses.txt` (exactement les 50 de `relecture-finale/qw26a1-programmer-0633.txt`).
   - Sur toutes les pages de `en-cours`, aucune autre page n'a une tuile différente de ses filtres (`verif/q2-balayage-complet.txt`).
   - Les bandes de 12 pages donnent elles aussi l'ancien total, 44 au lieu de 43 (`verif/q2-bandes-perimees.txt`) :
     - « la tuile et la carte « À faire » passent à 44 entrées, dont 8 urgentes » : `images-module-13/R13.1-accueil-proprietaire`,
       `images-module-18/F18.2-R13.1-accueil-proprietaire`, `images-module-26b/F26.22-R13.1-accueil-proprietaire` et leurs
       trois copies de `images-module-1d`.
     - « les compteurs suivent la nouvelle ligne : « À faire » 44 » : `images-module-03/F3.15-a-traiter-echeance-vers-le`,
       `images-module-15/R15.2-a-faire-du-cabinet`, `images-module-18/F18.2-R15.2-a-faire-du-cabinet` et les copies de 1d de
       R15.2 et de F18.2-R15.2. R15.2 et sa copie disent aussi « la tuile et la carte « À faire » disent 44 ».
     - « dont les nombres passent à 44 » : `images-module-03/E3.13-a-traiter-changement-de-reglage-fiscal`.
   - La capture `images-module-13/R13.1-accueil-proprietaire-clair-1280.webp` montre la tuile « À faire 44 » à côté de
     « À faire 43 » et « Tout 43 » (`verif/vues/r13-2.png`).
   - Les parenthèses doublées « (QW26a-1, (décision de Claude, option recommandée)) » (et de même pour QW26a-2) sont sur
     54 pages : les 50 du point 1, plus `images-module-18/R18.1-onglets-lettre-de-mission-sans-juridique`,
     `images-module-18/R18.4-juridique-portefeuille-juriste`, `images-module-18/R18.4-juridique-portefeuille-signataire` et
     `images-module-26b/F26.22-R18.4-juridique-portefeuille-signataire` (`verif/parentheses-doublees.txt`). Non bloquant.
2. **Q2 : page « À traiter » retirée.** `images-module-15/R15.2-a-traiter-retire.html` et
   `images-module-18/F18.2-R15.2-a-traiter-retire.html` (non changées) disent encore « « Programmer l'approbation des comptes
   2027 » (6 dossiers) » et « Six lignes « Pour information » ». Il en reste cinq (0427, 0512, 0641, 0655, 0702).
3. **Q1 : bande du portefeuille de Marc L.** `images-module-18/R18.4-juridique-portefeuille-juriste.html` a deux lignes de
   bande périmées :
   - « Modernisé · … vue par Marc L., juriste : cinq dossiers » : le tableau en montre quatre (0427, 0512, 0641, 0702).
   - « Changé · … l'« À faire » du juridique : approbation à programmer, délai passé, 2777 et IFU à déposer » : son
     « À faire » n'a plus ni 2777 ni IFU.

   La page signataire (Claire D.) et sa copie F26.22 sont justes.
4. **B5, corrigé en partie sur C3** (`images-module-14/N14.2-tva-ca3-notee-vue-expert-comptable-declare.html`). Le
   sous-titre et le message sont corrigés. Restent, contre cabinets.md l. 16 et l. 83 :
   - la carte adressée au propriétaire : « Votre crédit de TVA · … Faites vérifier ce montant par votre expert-comptable · …
     -600,00 € À vérifier par votre comptable · Saisi par J. Masson (propriétaire) · Modifier » ;
   - la mention « Préparée en janvier » sous « État de la déclaration ».

   LISEZMOI-ECH-W26b dit B5 fait.

### Bloquant pour la publication seulement (moteur, pas les pages)

5. **B4 : l'entrée « Échanges » des nouveaux menus de Jean P. mène à un fil, pas aux échanges.**
   - Les menus sont justes : 128 pages sur 129 ont exactement le menu de REF-5, avec une seule entrée allumée par page.
   - Le lien est faux. Sur 77 des 80 pages de Jean P., « Échanges » mène à `18:N18.4-expert-comptable-variables-du-mois`
     (« Échanges · variables de décembre », un fil « Paie ») au lieu de la liste `15:N15.1-echanges-expert-comptable`.
   - C'est un défaut du lot. Les pages qui lient vers N18.4 passent de 37 à 97 (`_reliure.json` d'avant les finitions :
     `avant-finitions/moteur/_reliure.json`). Les 60 pages nouvelles sont celles dont l'ancien menu n'avait pas
     d'« Échanges », par exemple `14:E14.2-tva-credit-a-verifier` et `14:E14.1-charges-expert-comptable`.
   - `liens_finitions.py` nomme pourtant la bonne cible : `B4 = {…, 'Échanges': '15:N15.1-echanges-expert-comptable'}`. Mais
     seules 3 décisions « Échanges » sont posées (21 = 18 « Impôts et taxes » + 3 « Échanges »).
   - Ailleurs, `relier.py` relie l'entrée de menu de lui-même. Exemple : la décision de `17:F17.4-E14.2-noter-une-ca3`
     porte `cible_hors` 15:N15.1, mais la reliure donne `relie` 18:N18.4.
   - Cause probable, non calculée : `rang()` met les deux pages à égalité, puis départage par la « partie maison ».
   - Clic réel : depuis `14:E14.2-tva-credit-a-verifier`, « Échanges » arrive sur `18:N18.4-expert-comptable-variables-du-mois`.
   - corrections.md ne le dit pas.

### Non bloquant, d'avant le lot, à corriger dans la même passe

6. **Le défaut B5 se trouve sur les autres pages TVA de Jean P.** On y lit « CA3 trimestrielle, préparée par le cabinet,
   déposée après votre accord. Vous voyez le même écran que votre comptable » et « Votre comptable le confirme ou le
   corrige ». Depuis M3, l'entrée « TVA » de Jean P. mène à `14:E14.2-tva-credit-a-verifier` (68 liens), qui porte ce défaut.
   Pages :
   - `images-module-14/E14.2-tva-credit-a-verifier`
   - `images-module-14/E14.2-noter-une-ca3`
   - `images-module-14/N14.2-fenetre-corriger-credit-tva-depart-avec-motif-ob` et `-apres`
   - `images-module-14/N14.2-tva-apres-confirmer-credit-bandeau-verifier-reti`
   - `images-module-17/F17.4-E14.2-noter-une-ca3`
   - `images-module-17/F17.4-E14.2-tva-credit-a-verifier`
   - `images-module-17/N17.4-correction-credit-tva-depart-champ-edition` et `-apres`
   - `images-module-17/N17.4-modification-credit-tva-depart-expert-comptable` et `-apres`
   - les copies de `images-module-1d` : `images-module-14-E14.2-noter-une-ca3`, `images-module-14-E14.2-tva-credit-a-verifier`,
     `images-module-17-F17.4-E14.2-noter-une-ca3`, `images-module-17-F17.4-E14.2-tva-credit-a-verifier` (les copies
     `depart-*` sont gelées)

### Non bloquant (restes dits, ou mineurs)

7. **B7 : C5 n'est pas tout en français.** La capture de C5 date de 03:33:35, après le correctif de `cap.js` (03:32:34). Elle
   rend « 01/12/2027 » et « décembre 2027 », mais le champ vide « Date de paiement » montre « dd/mm/yyyy », pas
   « jj/mm/aaaa » comme corrections.md l'affirme (`verif/vues/c5-dates.png`).
8. **B9 : F21.1-206 contredit les pages corrigées.** `F21.1-206` montre encore 2027-147 « Manquante / Pièce manquante 1 ».
   `F21.1-198` et `F21.1-202` ne sont pas corrigés par B9 non plus (le lot n'y change que la barre d'onglets ou la bande). Reste dit « en attente de l'éditeur », et c'est à lui dire.
9. **M1, M6 et M7 : 3 110 liens (535 groupes) sans page juste**, dits « à dessiner » (`finitions/liens-restants.json`).
   Exemples cliqués :
   - « 0633 Lebrun Mobile » de Claire D. mène à `17:N17.1-cloture-etape-5-revision-sans-objet`.
   - « 0719 » mène à `09:R9.4-bilan-d-ouverture-du-dossier`.
   - « Paie et DSN » et « Juridique » de Paul R. sur 0641 mènent aux pages de 0427
     (`R18.1-onglets-role-sans-acces-paie-0427-paul-r`, `…-juridique-0427-paul-r`), **sans marque « Autre exemple »**.
   - S'y ajoute un repli « Autre exemple » non posé pour 129 onglets « Synthèse » (dit dans corrections.md).
10. **Captures d'avant le lot sur 326 pages de la liste à commiter.**
    - 326 des 605 pages html de `a-commiter.txt` ont des captures plus anciennes que la page. Ces captures ne sont pas dans
      la liste (`verif/captures-a-commiter.txt`, `verif/captures-vieilles-classees.txt`).
    - Toutes viennent du lot W26 d'avant les finitions. Sur 288 pages, la barre d'onglets (et parfois le menu) change :
      selon la page, « Paie et DSN », « Juridique » ou « Conseil et IS » s'y ajoutent, avec une note « Changé ». Sur 38 pages,
      seule la bande change ; trois d'entre elles ont une note dans le corps (`F20.1-R15.1-joindre-des-fichiers-trop-lourd`,
      `F21.1-202`, `F21.1-206`).
    - Leurs images montrent donc l'ancienne barre d'onglets. corrections.md ne les déclare pas : il dit seulement que les 222
      pages des finitions sont à jour. C'est conforme à l'abandon de la recapture de masse (décision du 19/12) si elle couvre
      ce cas : à dire à l'éditeur.
    - Les 222 pages des finitions ont leurs quatre captures, plus récentes que la page.
11. **Mineurs.**
    - L'onglet « Banque » de `16:F16.17-controles-ecart-du-rapprochement` mène à `13:N13.4-comptabilite-tenue-par-le-cabinet-banque`,
      au lieu de `F16.17-banque-etat-de-rapprochement` avant le lot. corrections.md le dit (limite « etat- » de l'expression
      APRES).
    - L'expression APRES de `liens_finitions.py` est large. Je l'ai mesurée sur toutes les pages concernées :
      - 42 pages des parties 13 à 18 ne sont écartées que par elle (`verif/apres-regex-42.txt`).
      - Une seule touche un groupe resté sans page juste : Inès B. 0427 « Écritures », 29 liens. Sa page,
        `16:N16.2-saisie-ecriture-mois-fige`, est elle-même un état particulier (mois figé).
      - Aucune perte réelle de page juste.
    - La ligne QW26a-2 du LISEZMOI ne nomme pas « Paie 0655 » de Claire D.

## Défauts dits corrigés : contrôle sur la page, l'image et le lien

| Défaut | Résultat | Preuve |
|---|---|---|
| Q1 | En partie (point 3) | Page signataire et copie F26.22 au même corps ; 0633 absent du tableau et de l'« À faire » ; IFU de 0655 d'accord avec les données fixes l. 164. |
| Q2 | En partie (points 1 et 2) | Plus aucune ligne « 0633 Programmer » ; sur les 50 pages, les compteurs de la liste baissent tous d'un, mais pas la tuile ni les bandes. |
| Q3 | OK | LISEZMOI-ECH-W26a l. 66 et 67 en décisions de Claude ; W26a-26 (page et 4 captures) dans a-commiter.txt, l. 1134 à 1138 ; a-commiter-en-attente.txt vide. « Juridique » de 0633 pour Claire D., cliqué depuis `17:N17.1-cloture-etape-5-revision-sans-objet` et `16:R16.1-synthese-societe-suspendue`, mène à W26a-26 (`18:R18.1-onglets-sans-mission-juridique-0633-claire-d`). |
| Q4, Q5, Q6 | OK | « Conseil et IS » (0641 et 0655 d'Inès B., 0731 de Claire D.) et « Paie et DSN » (0512 de Claire D.) sont des boutons sans lien : le clic ne change pas d'écran. « Juridique » de 0655 mène à `18:R18.3-juridique-associe-unique-dirigeant`. |
| Q7 | OK | Texte juste, captures plus récentes que la page. |
| Q8 | OK, parenthèses doublées | Idem. |
| B1 | OK | Ni « cabinet lié » ni « préparée par le cabinet » sur les 4 pages ; CA3 « déposée par vous hors de PILIQI, à noter ». |
| B2 | OK, écart gardé et signalé | « Note » dans la bande de W26b-2 (`N17.10-impots-et-taxes-depot-note-expert-comptable-declare`) et section « Finitions » du LISEZMOI. |
| B3 | OK | 0633 à 5 250,00 € (avec 99,21 €) ; 0427 à 5 027,00 € ; 0702 à 5 127,00 € ; 0641 à 5 067,00 €. Calcul et autoliquidation d'accord avec R14.2 et les données fixes. |
| B4 | Menu OK, lien « Échanges » faux (point 5) | 128 menus sur 129 égaux à REF-5, une seule entrée allumée par page. `N16.1-pieces-declaration-retiree` garde son menu réduit, voulu. |
| B5 | En partie (points 4 et 6) | |
| B6 | OK | Balise de style ôtée : 147 pages figées, toutes avec un élément voile ou fenêtre. Le menu de C3 se clique : « Charges » → `14:E14.1-charges-expert-comptable`. |
| B7 | En partie (point 7) | Le reste est voulu (décision du 19/12). |
| B8 | OK | P3 et sa copie de 1d au même corps, page de J. Lambert. Clic « Votre profil » → `2:P3-profil-inscription-close` ; « Télécharger mes données » → `2:X1-inscription-close-telecharger-mes-donnees`. |
| B9 | En partie, dit (point 8) | Cinq pages corrigées (CNI K4TR8N2PX « Contrôlé », filtre « Pièce manquante 0 ») ; F21.1-077 garde sa fenêtre et sa Note. |
| B10 | OK | « comme la fenêtre du profil P16 (connexion-et-securite.md l. 59 ; inscription-et-verification.md l. 50) ». |
| B11 | OK | Le « Poser une question » de la fenêtre (W26b-4 et W26b-5) et le 2e « Corriger » de N17.12 portent `essai-exemple`. Clics → `14:R14.1-fenetre-poser-une-question` et `14:R14.2-fenetre-corriger-une-charge`. |
| B12 | OK (C7 à C10 seulement) | « 5 · 2 · 0 » pour sept lignes, comptées. |
| B13 | OK | Aucune occurrence de « Question envoyée au client. » hors de la bande sur W26b-4 et W26b-5 ; Note présente. |
| B14 | OK | Bouton du compte à 240 px ; à 390 px, « Inscription close · SARL Garage Lambert » se lit entier. |
| M1 | OK là où l'accueil existe | Exception de la règle 7 étroite et prouvée : sans elle, exactement 185 erreurs, toutes des entrées « NNNN Nom » marquées vers l'accueil du même dossier ; table ACCUEILS identique à celle du constat. Clics : « 0427 » (Claire D.) → `16:R16.1-synthese-tenue-par-mon-cabinet`, marqué ; « 0702 » → `13:N13.2-dossier-sans-signataire-proprietaire` ; « 0641 » (Inès B.) et « 0655 » (Paul R.) → leur accueil, « Synthèse » allumé. |
| M2 | OK | « Charges » de N13.4-sans-signataire → `14:R14.2-charges-sans-signataire` ; « Échanges » de R14.1-cabinet-non-verifie → `15:R15.1-echanges-proprietaire-en-lecture`. |
| M3 | OK | « Impôts et taxes » de Jean P. → `17:N17.10-impots-et-taxes-expert-comptable-declare` ; « TVA » → `14:E14.2-tva-credit-a-verifier` ou son jumeau `17:F17.4-E14.2-tva-credit-a-verifier`. |
| M4 | OK | « TVA » de R14.1-societe-suspendue et de R16.3-pieces-sans-signataire → `17:R17.1-tva-sans-signataire`, avec « 0702 Maison Ferrand · TVA » allumé. |
| M5 | OK | `controle-effectif.py` l. 68-70 ne laisse de côté que la zone « note », les onglets (jugés par les tests absolus) et les éléments nouveaux. |
| M6, M7 | OK là où une page juste existe (reste au point 9) | « Paie et DSN » de W26a-26 → `18:R18.1-onglets-lettre-de-mission-sans-paie` (0633). |
| Section E de la porte W26b | Exception acceptable | L'ancienne section E, sur l'état actuel, donne exactement 15 problèmes : des onglets de pages de contrôles de 0633, dont la cible d'avant était un « affichage ». Les nouvelles cibles sont des pages d'Inès B. sur 0633. |
| En-tête « compte » d'un administrateur | Liens justes, sans effet au clic | Les 40 liens mènent à `26:F26.20-…`. Dans publie-tout, le bouton du compte s'ouvre sur place (option a) : le lien ne s'emprunte pas. |

Les 96 décisions explicites des finitions (M2 27, B4 21, B11 8, en-tête administrateur 40) se retrouvent toutes dans les
pages de sortie.

## Défauts écartés : jugement

- **M3, « lien non marqué » : raison juste.** L'entrée « Impôts et taxes » de S. Marchetti (`2:P10-profil-expert-comptable`)
  et de C. Martin (`11:C11.1-fec-de-l-expert-comptable-declare`) porte la classe `essai-exemple` et le titre « Autre exemple :
  le même écran, dessiné pour une autre société, un autre compte ou d'autres données ».
- **M4, cible « société suspendue » : raison juste.** `14:R14.1-societe-suspendue` montre « Dossier 0702 » et « SAS Maison
  Ferrand est suspendue ». Aucune page TVA de 0702 à l'état suspendu n'est dessinée, et la cible retenue est la TVA de 0702.
- **B2, écart de date gardé : raison acceptable.** Il est signalé dans la bande et dans le LISEZMOI, avec le redessin à faire.
- **B7, autres pages non recapturées : raison acceptable** (décision du 19/12). C5 reste fautive (point 7).
- **B9, pages F21.1-198, -202 et -206 laissées à l'éditeur : acceptable comme question.** F21.1-206 contredit les pages
  corrigées : c'est à dire à l'éditeur.

## Contrôles relancés (sorties dans `verif/`)

- **Porte W26a** (copie, seule la sortie redirigée : diff d'une ligne) : 0 problème, 32 avertissements, identique à
  `o-porte-W26a.txt`.
- **Porte W26b** (copie, sorties redirigées) : sections A à F à 0 problème, 346 avertissements, identique à
  `o-porte-lot-w26b-final2.txt`. La section F ne prouve que « page = copie d'avant + étapes » : elle ne juge pas le fond.
- **controle-valeurs.py** : 764 écarts, identique à `ecarts-valeurs.json`.
  - corrections.md (« Vérifications ») les classe ainsi : 93 des 98 de la relecture, inchangés ; 273 posés par les
    finitions ; 355 décalés d'un rang par la ligne ôtée par Q2 ; 38 rangs absents (34 « Ouvrir » de cette ligne, 4 entrées du
    menu de P3, redessinée sans menu) ; 5 « Ouvrir » de la revue de vigilance.
  - Je n'ai pas rééchantillonné ce classement. Le décalage de rang est cohérent avec la ligne ôtée, que j'ai vérifiée sur les
    50 pages.
- **Vérificateur de la partie 16** : la version actuelle est OK ; sans l'exception, 185 erreurs « autre compte (règle 7) ».
- **Essais de `essai-v21`** (serveurs lancés et arrêtés par moi, ports 8765 puis 8781) : identiques aux essais officiels.
  - essai-tout : 0 erreur.
  - essai-fenetres : 1 043 pages à fenêtre, 0 erreur.
  - menu : 0 erreur JS.
  - gestes : réagit 178, rien 118, introuvable 84, erreur 0.
  - en-tête : 0 erreur JS.
- **Captures** : les 222 pages des finitions ont leurs 4 variantes, toutes plus récentes que la page. Les images identiques ne
  viennent que de pages au même corps (une page et ses copies). Pour le reste de la liste à commiter, voir le point 10.
- **Clics réels dans Chromium sur publie-tout**, sans clic forcé ni clic en JS, 0 erreur JS
  (`verif/clics/clics-1.json`, `clics-2.json`, `clics-3.json`) :
  - 38 clics en tout ;
  - 28 arrivées sur une page ;
  - 5 « sans lien » confirmés (le clic ne change pas d'écran) ;
  - 4 bloqués : leur lien est au fond d'une fenêtre ouverte, donc non cliquable, ce qui est voulu ; les liens B11 de ces
    fenêtres ont été recliqués dans la fenêtre ;
  - 1 bouton de compte ouvert sur place.

## Liste à commiter et publication

- **a-commiter.txt** : 1 728 lignes, toutes uniques et présentes, aucun fichier gelé (depart-*, m01.js, piliqi-demo.html,
  maquette-et-cahier/maquette/, cahiers 6 et 7). Chaque ligne est un fichier changé de `git status -uall`.
- **Fichiers changés hors de la liste** : 15 000, tous expliqués, aucun en « M » :
  - 14 976 dans `maquette-et-cahier/etudes/travail-en-cours/` : la copie de sauvegarde de `sauvegarder.sh`, que son
    LISEZMOI dit « jamais commitée telle quelle » ;
  - 21 dans `en-cours/essai-factures-recues/` : prototype d'avant, déjà là avant l'intégration ;
  - 3 dans `etudes/controles/` : cache et `__pycache__`.
- **a-publier-v21.json** : 45 fichiers, tous présents dans publie-tout. Ce sont exactement les fichiers de données changés
  depuis la dernière publication ; il s'y ajoute `page.html` (la page elle-même), `fichiers.json` et `essai.html` (non
  publiés).
- **Fraîcheur** : aucune page source n'est plus récente que l'assemblage de publie-tout (05:13:55).

# Plan des écrans d’abonnement : lots AB1 à AB4 (quatre formules)

Remplace les lots W4 et W5 de etude-w/plan.json. W1, W1b, W2, W3, W6 et le plan des caisses (lots K) ne changent pas.

**AB4 vient après W3.** « Demander un devis » de SP8 (AB4) ouvre « Écrire à l’éditeur », sujet « Devis pour 500 factures ou plus », que W3 ajoute avec SP10-aide-et-contact : AB4 ne se dessine qu’une fois W3 fait, et sa porte se lance sur un commit où W3 est fait.

- Base : maquette au commit c88b3302 (pages d’abonnement hors de la passe C, restées à ce commit) ; règles de .claude/rules/ au commit 31ef574e de la branche des règles (19/12/2026) ; données fixes : 194 lignes, plus donnees-fixes-proposees.md ; pages relues le 19/12/2026.
- Règles : lignes réelles du commit 31ef574e de la branche des règles : « abonnements-formules.md l. n » (nouveau fichier, l. 21 à l. 67) ; la dernière ligne de abonnements.md (l. 106), comptabilite.md (l. 110), devis.md (l. 73), charges-et-tva.md (l. 132), facture-electronique.md (l. 125) et administration-de-l-editeur.md (l. 94) ; « abonnements.md l. n » : ligne gardée, qui vaut encore ; une ligne d’abonnements.md remplacée se cite par la ligne d’abonnements-formules.md qui la remplace ; table des codes de l’étude (A1 à A21, F1 à F22 de regles-proposees.md) et des lignes remplacées : scripts/lignes_reelles.py.
- 140 pages : 118 pages existantes (textes changés, palette seule ou galerie) et 22 écrans nouveaux ; 201 changements distincts ; montants vérifiés par scripts/montants_plan.py (29 montants, 0 faute) ; chaque texte d’avant cherché à l’écran de sa page au commit c88b3302 (scripts/faire_plan.py : 436 paires, 0 faute).
- Ordre : passe C du plan V → lots K (étude des caisses) → W1 → W1b → W2 → W3 → AB1 → AB2 → AB3 → AB4 → W6. AB4 vient après W3 (« Écrire à l’éditeur », SP10).
- Palette : les 108 pages de etude-v/passe-c/mesure/abonnements-exclus.txt (pages d’abonnement hors de la passe C, restées au commit c88b3302, qui prennent la palette à leur redessin) sont toutes dans ce plan, sauf les deux originaux E24.9 de la maquette unique, gardés tels quels (pages relues ; leurs pages à part, créées en AB4, ont la palette) ; sur chacune, le dessinateur pose ses changements, puis la passe C (etude-v/passe-c/palette_c.py, essai sur la page, et sa ligne de bande ligne_de() à la fin) ; 35 n’ont aucun texte à changer (« palette seule »). Les autres pages du plan disent leur cas dans leur façon : trois pages de la passe C, déjà en place (N25.16-avoir-de-piliqi, N25.16-virement-recu, la page à part de E25.3), trois pages du lot V5 (pages à part de E24.5), deux pages du lot V6 (pages à part de E26.6 et de E24.11, QM182) et SP1, SP8, sans palette à poser.
- Montants du plan des caisses (lots K1 à K7, aucune page commune) : aucune page de ce plan ne montre la TVA de novembre 2027 de SAS Mobile Express (CA3 de novembre : 17 018 € à payer, plan des caisses), le solde de la banque au 30/11/2027 (198 490,13 €) ni le 512 (220 628,23 € D au 03/12/2027) ; la seule TVA montrée est l’estimation de décembre 2027, 1 257,78 €, au fond du tableau de bord de cinq pages (1d E24.4-menu, N24.8 ×4), que le plan des caisses ne change pas. Une page qui les montrerait prendrait ses montants.
- Façons : « claude » à sa place ; « copie » refaite par script depuis sa source ; « part » page à part existante de images-module-1d (l’original, écran de la maquette gardé tel quel, ne change pas) ; « part-a-creer » ; « cabinet » (espace du cabinet modernisé) ; « nouveau ».
- Ligne de bande : chaque changement ajoute à la fin de la bande la ligne donnée sous lui (« bande · … »), les lignes d’avant gardées telles quelles et dans l’ordre. La ligne Q24.1 d’avant reste ; une ligne nouvelle dit Q24.1 close.
- Porte : verif/porte-lot-ab.py, copie de etude-v/verif/porte-lot-v.py, lit ce plan (plan, dossier de sortie et lots AB<n> changés ; façon « nouveau » : page absente de la base, bande qui commence par « Nouvel écran » ; « part-a-creer » lue comme « part » ; source d’une copie lue dans « copie identique de … »). Elle se lance avec --base <commit d’avant AB1>, celui où W3 est fait : les pages de ce plan y sont encore celles de c88b3302 (aucune n’est dans la passe C ni dans les lots K ou W ; verif/essai-plan.py base <commit> le vérifie) ; pour AB1, avec --avant <résultats de la porte de W3>. Elle n’a pas été lancée par l’étude : elle lance controles/tout.py, qui écrit sous R/controles/. La porte lit SP1 et SP8 comme toute page du lot AB4 (paires, bande, images en parties « -1 », « -2 »… acceptées par la copie) ; elle ne lit pas le reste du site public (HORS) ; verif/essai-plan.py apres <dossier en-cours> refait la lecture des paires de chaque page, SP1 et SP8 compris. Essai à blanc de la porte, sans rien dessiner (--base c88b3302, --resultats et --avant controles/resultats/porte-V6 ; sorties verif/o-porte-AB<n>.txt) : elle lit tout le plan sans erreur ; ses problèmes sont ceux d’avant le dessin (images, textes, bandes, LISEZMOI, pages de la passe C hors plan avec cette base) et aucune erreur de contrôle ne reste sur une page des lots.
- Relevé du 19/12/2026 dans l’arbre de travail (texte seul, la passe C ne changeant que les styles), hors site public et pages de départ : 87 pages portent une série de facture de PILIQI (K7Q2XD9M4PTH8WRC, H3M8WQ5R2NXV7D4P, T5N9XW2K7QDV4M8R, R2H7KD5W9CL4P8NA, M4F8ZJ2N6VQ9T3BX), « par établissement et par mois », « Prix fictif », « tout compris », « 49,00 € HT », « établissements comptés », « Légère » ou « formule Étendue/Complète » ; hors du plan et des pages relues, il ne reste que les 17 originaux E24.1 à E26.6 de la maquette unique, gardés tels quels et corrigés par leur page à part (images-module-1d) ; les statistiques et le tableau de bord de l’éditeur (N25.18, N25.2) ne montrent ni montant ni formule (liste : scan/hits2.txt). Menus des sociétés d’exemple : scripts/scan_societes.py (scan/societes.json) ; ils fixent leur formule (QM181, donnees-fixes-proposees.md).
- Chaque lot écrit images-module-1d/LISEZMOI-ECH-AB<n>.md, d’en-tête « | Dossier | Page | Compte | Façon | Ce qui change | Règles | », une ligne par page, comme les lots du plan V.
- Avant les lots : verif/essai-plan.py lit ce plan comme la porte et cherche chaque texte d’avant à l’écran de sa page au commit c88b3302 (140 pages, 491 textes, 0 problème) ; après un lot : verif/essai-plan.py apres <dossier en-cours>, qui vérifie aussi SP1 et SP8.

## Lots

| Lot | Pages | Nouvelles | Ce qu’il dessine |
|---|---|---|---|
| AB1 | 35 | 12 | Page « Abonnement » : formule, forfait, compteur de factures, changer de formule, paiement à l’année (partie 24) ; palette seule sur le refus d’un compte sans accès et le menu de la société |
| AB2 | 35 | 3 | Fenêtres de paiement, de résiliation et de réactivation ; factures de PILIQI ; espace de l’éditeur (parties 24 et 25) ; palette seule sur l’onglet vide, trois bandeaux et deux retours du prestataire |
| AB3 | 35 | 5 | E-mails d’abonnement, « À faire », sociétés suspendues, résiliées, révoquées ou parties (parties 24 et 25) ; nom du propriétaire de SAS Atelier Morel dans ses e-mails (QM184) ; palette seule sur six e-mails, deux retours du prestataire et deux fiches de l’éditeur |
| AB4 | 35 | 2 | Premières étapes, validation, établissements, conditions générales, invitation du cabinet, site public (partie 24, site public) ; journal d’audit de SAS Mobile Express sans la suspension du 02/11/2027 (pages à part de E26.6 et de E24.11, QM182) ; palette seule sur les autres pages d’abonnement de la passe C ; galerie de la partie 24 |

## AB1 · Page « Abonnement » : formule, forfait, compteur de factures, changer de formule, paiement à l’année (partie 24) ; palette seule sur le refus d’un compte sans accès et le menu de la société

### images-module-24/N24.1-abonnement-actif.html

- Compte : S. Haddad · Propriétaire · SAS Mobile Express
- Façon : à sa place (page de Claude) ; une ligne de bande par changement, chacune avec sa règle, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Questions : QM155, QM158, QM166, QM172, QM178
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y001, Y002, Y003, Y004, Y005, Y006, Y007, Y008, Y009, Y010, Y011, Y012, Y013, Y014, Y015, Y016, Y017

### images-module-24/N24.1-abonnement-carte-expire.html

- Compte : S. Haddad · Propriétaire · SAS Mobile Express
- Façon : à sa place (page de Claude) ; une ligne de bande par changement, chacune avec sa règle, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Questions : QM155, QM158, QM166, QM172, QM178
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y001, Y002, Y003, Y004, Y005, Y006, Y007, Y008, Y009, Y010, Y011, Y012, Y013, Y014, Y015, Y016, Y017

### images-module-24/N24.1-abonnement-mandat-revoque.html

- Compte : S. Haddad · Propriétaire · SAS Mobile Express
- Façon : à sa place (page de Claude) ; une ligne de bande par changement, chacune avec sa règle, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Questions : QM155, QM158, QM166, QM172, QM178
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y001, Y002, Y003, Y004, Y005, Y006, Y007, Y008, Y009, Y010, Y011, Y012, Y013, Y014, Y015, Y016, Y017

### images-module-24/N24.1-abonnement-prix-annonce.html

- Compte : S. Haddad · Propriétaire · SAS Mobile Express
- Façon : à sa place (page de Claude) ; une ligne de bande par changement, chacune avec sa règle, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Questions : QM155, QM158, QM166, QM172, QM178
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y018, Y001, Y002, Y003, Y004, Y005, Y006, Y007, Y008, Y009, Y010, Y011, Y012, Y013, Y014, Y015, Y016, Y017

### images-module-24/N24.1-abonnement-resiliation-a-venir.html

- Compte : S. Haddad · Propriétaire · SAS Mobile Express
- Façon : à sa place (page de Claude) ; une ligne de bande par changement, chacune avec sa règle, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Questions : QM155, QM158, QM166, QM172, QM178
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y001, Y002, Y003, Y004, Y005, Y006, Y007, Y008, Y009, Y010, Y011, Y012, Y013, Y014, Y015, Y016, Y017

### images-module-24/N24.1-abonnement-suspension-annoncee.html

- Compte : S. Haddad · Propriétaire · SAS Mobile Express
- Façon : à sa place (page de Claude) ; une ligne de bande par changement, chacune avec sa règle, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Questions : QM155, QM158, QM166, QM172, QM178
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y019, Y001, Y002, Y003, Y004, Y005, Y006, Y007, Y008, Y009, Y010, Y011, Y012, Y013, Y014, Y015, Y016, Y017

### images-module-24/N24.1-abonnement-en-retard.html

- Compte : S. Haddad · Propriétaire · SAS Mobile Express
- Façon : à sa place (page de Claude) ; une ligne de bande par changement, chacune avec sa règle, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Questions : QM155, QM158, QM166, QM172, QM178
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y020, Y001, Y002, Y003, Y021, Y022, Y023, Y024, Y025, Y026, Y010, Y027, Y028, Y014, Y029, Y016, Y017

### images-module-24/N24.1-abonnement-paiement-echoue.html

- Compte : S. Haddad · Propriétaire · SAS Mobile Express
- Façon : à sa place (page de Claude) ; une ligne de bande par changement, chacune avec sa règle, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Questions : QM155, QM158, QM166, QM172, QM178
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y001, Y002, Y003, Y021, Y022, Y023, Y024, Y025, Y026, Y010, Y027, Y028, Y014, Y030, Y016, Y017

### images-module-24/N24.1-abonnement-poste-reconnu.html

- Compte : S. Haddad · Propriétaire · SAS Mobile Express
- Façon : à sa place (page de Claude) ; une ligne de bande par changement, chacune avec sa règle, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Questions : QM155, QM158, QM172, QM178
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y001, Y002, Y003, Y004, Y005, Y006, Y007, Y008, Y009, Y010, Y011, Y012, Y013, Y014, Y015, Y031, Y017

### images-module-24/N24.1-abonnement-vue-de-l-administrateur.html

- Compte : L. Fontaine · Administrateur de tous les établissements · SAS Mobile Express
- Façon : à sa place (page de Claude) ; une ligne de bande par changement, chacune avec sa règle, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Questions : QM155, QM158, QM172, QM178
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y001, Y002, Y003, Y004, Y005, Y006, Y007, Y008, Y009, Y010, Y011, Y012, Y013, Y014, Y015, Y032, Y017

### images-module-1d/images-module-24-N24.1-abonnement-vue-de-l-administrateur.html

- Compte : L. Fontaine · Administrateur de tous les établissements · SAS Mobile Express
- Façon : copie identique de images-module-24/N24.1-abonnement-vue-de-l-administrateur.html, recopiée après elle par script (comme etude-v/scripts/copies_bande_propre_v.py) ; quatre images recapturées
- Questions : QM155, QM158, QM172, QM178
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y001, Y002, Y003, Y004, Y005, Y006, Y007, Y008, Y009, Y010, Y011, Y012, Y013, Y014, Y015, Y032, Y017

### images-module-1c/images-module-24-N24.1-abonnement-vue-de-l-administrateur.html

- Compte : L. Fontaine · Administrateur de tous les établissements · SAS Mobile Express
- Façon : copie identique de images-module-24/N24.1-abonnement-vue-de-l-administrateur.html, recopiée après elle par script (comme etude-v/scripts/copies_bande_propre_v.py) ; quatre images recapturées
- Questions : QM155, QM158, QM172, QM178
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y001, Y002, Y003, Y004, Y005, Y006, Y007, Y008, Y009, Y010, Y011, Y012, Y013, Y014, Y015, Y032, Y017

### images-module-24/N24.1-abonnement-resiliee.html

- Compte : J. Morel · Propriétaire · SAS Atelier Morel
- Façon : à sa place (page de Claude) ; une ligne de bande par changement, chacune avec sa règle, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y001, Y033, Y003, Y034, Y035, Y014, Y017

### images-module-24/N24.1-abonnement-suspendue-par-l-editeur.html

- Compte : J. Morel · Propriétaire · SAS Atelier Morel
- Façon : à sa place (page de Claude) ; une ligne de bande par changement, chacune avec sa règle, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y001, Y033, Y003, Y036, Y035, Y014, Y017

### images-module-24/N24.1-abonnement-suspendue-pour-impaye.html

- Compte : J. Morel · Propriétaire · SAS Atelier Morel
- Façon : à sa place (page de Claude) ; une ligne de bande par changement, chacune avec sa règle, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y037, Y001, Y033, Y003, Y036, Y035, Y014, Y017

### images-module-24/N24.1-abonnement-cabinet.html

- Compte : Claire D. · présidente · Cabinet Exemple (espace du cabinet)
- Façon : à sa place (page de Claude) ; une ligne de bande par changement, chacune avec sa règle, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Questions : QM155, QM165, QM166, QM172, QM178
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y038, Y039, Y003, Y040, Y041, Y042, Y043, Y044, Y045, Y014, Y016, Y017

### images-module-1d/images-module-24-N24.1-abonnement-cabinet.html

- Compte : Claire D. · présidente · Cabinet Exemple (espace du cabinet)
- Façon : copie identique de images-module-24/N24.1-abonnement-cabinet.html, recopiée après elle par script (comme etude-v/scripts/copies_bande_propre_v.py) ; quatre images recapturées
- Questions : QM155, QM165, QM166, QM172, QM178
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y038, Y039, Y003, Y040, Y041, Y042, Y043, Y044, Y045, Y014, Y016, Y017

### images-module-24/N24.1-abonnement-cabinet-espace-du-cabinet.html

- Compte : Claire D. · présidente · Cabinet Exemple (espace du cabinet)
- Façon : à sa place (page de Claude) ; une ligne de bande par changement, chacune avec sa règle, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Questions : QM155, QM165, QM166, QM172, QM178
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y038, Y046, Y047, Y048, Y049, Y050, Y051, Y052, Y053, Y014, Y016, Y017

### images-module-1d/images-module-24-N24.1-abonnement-cabinet-espace-du-cabinet.html

- Compte : Claire D. · présidente · Cabinet Exemple (espace du cabinet)
- Façon : copie identique de images-module-24/N24.1-abonnement-cabinet-espace-du-cabinet.html, recopiée après elle par script (comme etude-v/scripts/copies_bande_propre_v.py) ; quatre images recapturées
- Questions : QM155, QM165, QM166, QM172, QM178
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y038, Y046, Y047, Y048, Y049, Y050, Y051, Y052, Y053, Y014, Y016, Y017

### images-module-24/N24.1-abonnement-a-l-annee.html

- Compte : S. Renaud · Propriétaire · SARL Hôtel des Tilleuls
- Façon : nouvel écran à créer depuis images-module-24/N24.1-abonnement-actif.html (recopiée, puis changée comme dit ; la page de départ ne change pas, prise après son changement du lot AB1) ; première ligne de bande « Nouvel écran · page « Abonnement » de SARL Hôtel des Tilleuls, payée à l’année, le 03/12/2027, après la hausse à 40 factures du jour ; état “rempli” », puis une ligne par changement, chacune avec sa règle ; puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images (clair et sombre, 1 280 et 390 px)
- Questions : QM166, QM168
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y054, Y055, Y056, Y057, Y017

### images-module-24/N24.1-abonnement-nombre-de-factures-proche.html

- Compte : S. Renaud · Propriétaire · SARL Hôtel des Tilleuls
- Façon : nouvel écran à créer depuis images-module-24/N24.1-abonnement-a-l-annee.html (recopiée, puis changée comme dit ; la page de départ ne change pas, prise après son changement du lot AB1) ; première ligne de bande « Nouvel écran · page « Abonnement » de SARL Hôtel des Tilleuls le 24/11/2027 (état illustratif), avant la hausse : 16 factures sur 20 ; état “alerte à 80 %” », puis une ligne par changement, chacune avec sa règle ; puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images (clair et sombre, 1 280 et 390 px)
- Questions : QM172
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y058, Y059, Y060

### images-module-24/N24.1-abonnement-au-dela-du-nombre.html

- Compte : S. Renaud · Propriétaire · SARL Hôtel des Tilleuls
- Façon : nouvel écran à créer depuis images-module-24/N24.1-abonnement-a-l-annee.html (recopiée, puis changée comme dit ; la page de départ ne change pas, prise après son changement du lot AB1) ; première ligne de bande « Nouvel écran · page « Abonnement » de SARL Hôtel des Tilleuls le 30/11/2027 (état illustratif) : 27 factures sur 20, 7 au-delà ; état “au-delà du nombre choisi” », puis une ligne par changement, chacune avec sa règle ; puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images (clair et sombre, 1 280 et 390 px)
- Questions : QM169, QM172
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y061, Y062

### images-module-24/N24.1-abonnement-baisse-a-venir.html

- Compte : S. Haddad · Propriétaire · SAS Mobile Express
- Façon : nouvel écran à créer depuis images-module-24/N24.1-abonnement-actif.html (recopiée, puis changée comme dit ; la page de départ ne change pas, prise après son changement du lot AB1) ; première ligne de bande « Nouvel écran · page « Abonnement » de SAS Mobile Express le 03/12/2027, après une baisse de 200 à 150 factures par mois enregistrée ce jour ; état “baisse à venir” », puis une ligne par changement, chacune avec sa règle ; puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images (clair et sombre, 1 280 et 390 px)
- Questions : QM162
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y063, Y064

### images-module-24/N24.1-abonnement-annee-qui-se-renouvelle.html

- Compte : S. Renaud · Propriétaire · SARL Hôtel des Tilleuls
- Façon : nouvel écran à créer depuis images-module-24/N24.1-abonnement-a-l-annee.html (recopiée, puis changée comme dit ; la page de départ ne change pas, prise après son changement du lot AB1) ; première ligne de bande « Nouvel écran · page « Abonnement » de SARL Hôtel des Tilleuls le 07/01/2028 (état illustratif), trente jours avant le renouvellement ; état “renouvellement annoncé” », puis une ligne par changement, chacune avec sa règle ; puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images (clair et sombre, 1 280 et 390 px)
- Questions : QM167
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y065

### images-module-24/N24.10-changer-votre-formule-fenetre.html

- Compte : S. Haddad · Propriétaire · SAS Mobile Express
- Façon : nouvel écran à créer depuis images-module-24/N24.1-abonnement-actif.html (recopiée, puis changée comme dit ; la page de départ ne change pas, prise après son changement du lot AB1) ; première ligne de bande « Nouvel écran · fenêtre « Changer votre formule et vos options » de SAS Mobile Express, baisse de 200 à 150 factures par mois ; état “rempli” », puis une ligne par changement, chacune avec sa règle ; puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images (clair et sombre, 1 280 et 390 px)
- Questions : QM162, QM175, QM178, QM181
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y066, Y067, Y068

### images-module-24/N24.10-changer-votre-formule-sous-la-complete.html

- Compte : S. Haddad · Propriétaire · SAS Mobile Express
- Façon : nouvel écran à créer depuis images-module-24/N24.10-changer-votre-formule-fenetre.html (recopiée, puis changée comme dit ; la page de départ ne change pas, prise après son changement du lot AB1) ; première ligne de bande « Nouvel écran · même fenêtre, l’Étendue choisie : ce que SAS Mobile Express perd de la Complète ; état “avertissement” », puis une ligne par changement, chacune avec sa règle ; puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images (clair et sombre, 1 280 et 390 px)
- Questions : QM156, QM163, QM175
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y069, Y070

### images-module-24/N24.10-changer-votre-formule-refus-poste-reconnu.html

- Compte : S. Haddad · Propriétaire · SAS Mobile Express
- Façon : nouvel écran à créer depuis images-module-24/N24.4-resilier-refus-poste-reconnu.html (recopiée, puis changée comme dit ; la page de départ ne change pas, prise après son changement du lot AB1) ; première ligne de bande « Nouvel écran · refus de « Changer votre formule et vos options » depuis un poste reconnu ; état “refus” », puis une ligne par changement, chacune avec sa règle ; puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images (clair et sombre, 1 280 et 390 px)
- Questions : QM178
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y071

### images-module-24/N24.10-prendre-plus-de-factures-a-l-annee.html

- Compte : S. Renaud · Propriétaire · SARL Hôtel des Tilleuls
- Façon : nouvel écran à créer depuis images-module-24/N24.1-abonnement-a-l-annee.html (recopiée, puis changée comme dit ; la page de départ ne change pas, prise après son changement du lot AB1) ; première ligne de bande « Nouvel écran · fenêtre « Changer votre formule et vos options » de SARL Hôtel des Tilleuls, payée à l’année : de 20 à 40 factures par mois ; état “hausse en cours d’année” », puis une ligne par changement, chacune avec sa règle ; puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images (clair et sombre, 1 280 et 390 px)
- Questions : QM168, QM176
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y072

### images-module-24/N24.13-passer-a-l-annee-fenetre.html

- Compte : S. Haddad · Propriétaire · SAS Mobile Express
- Façon : nouvel écran à créer depuis images-module-24/N24.1-abonnement-actif.html (recopiée, puis changée comme dit ; la page de départ ne change pas, prise après son changement du lot AB1) ; première ligne de bande « Nouvel écran · fenêtre « Passer à l’année » de SAS Mobile Express ; état “rempli” », puis une ligne par changement, chacune avec sa règle ; puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images (clair et sombre, 1 280 et 390 px)
- Questions : QM166
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y073

### images-module-24/N24.13-revenir-au-mois-fenetre.html

- Compte : S. Renaud · Propriétaire · SARL Hôtel des Tilleuls
- Façon : nouvel écran à créer depuis images-module-24/N24.1-abonnement-a-l-annee.html (recopiée, puis changée comme dit ; la page de départ ne change pas, prise après son changement du lot AB1) ; première ligne de bande « Nouvel écran · fenêtre « Revenir au paiement chaque mois » de SARL Hôtel des Tilleuls ; état “rempli” », puis une ligne par changement, chacune avec sa règle ; puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images (clair et sombre, 1 280 et 390 px)
- Questions : QM166
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y074

### images-module-24/N24.4-resilier-a-l-annee.html

- Compte : S. Renaud · Propriétaire · SARL Hôtel des Tilleuls
- Façon : nouvel écran à créer depuis images-module-24/N24.4-resilier-fenetre.html (recopiée, puis changée comme dit ; la page de départ ne change pas, prise après son changement du lot AB1) ; première ligne de bande « Nouvel écran · fenêtre « Résilier l’abonnement » de SARL Hôtel des Tilleuls, payée à l’année ; état “rempli” », puis une ligne par changement, chacune avec sa règle ; puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images (clair et sombre, 1 280 et 390 px)
- Questions : QM179
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y075, Y076

### images-module-24/N24.1-abonnement-compte-sans-acces.html

- Compte : C. Lemoine · Administrateur d’une sélection · SAS Mobile Express
- Façon : à sa place (page de Claude) ; une ligne de bande par changement, chacune avec sa règle, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y077

### images-module-1c/images-module-24-N24.1-abonnement-compte-sans-acces.html

- Compte : C. Lemoine · Administrateur d’une sélection · SAS Mobile Express
- Façon : copie identique de images-module-24/N24.1-abonnement-compte-sans-acces.html, recopiée après elle par script (comme etude-v/scripts/copies_bande_propre_v.py) ; quatre images recapturées
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y077

### images-module-1d/images-module-24-N24.1-abonnement-compte-sans-acces.html

- Compte : C. Lemoine · Administrateur d’une sélection · SAS Mobile Express
- Façon : copie identique de images-module-24/N24.1-abonnement-compte-sans-acces.html, recopiée après elle par script (comme etude-v/scripts/copies_bande_propre_v.py) ; quatre images recapturées
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y077

### images-module-1d/images-module-24-E24.4-menu-societe-abonnement.html

- Compte : S. Haddad · Propriétaire · SAS Mobile Express
- Façon : page à part existante de images-module-1d/, corrigée à sa place ; sa page d’origine (images-module-24/E24.4-menu-societe-abonnement.html) ne change pas ; une ligne de bande par changement, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y078

## AB2 · Fenêtres de paiement, de résiliation et de réactivation ; factures de PILIQI ; espace de l’éditeur (parties 24 et 25) ; palette seule sur l’onglet vide, trois bandeaux et deux retours du prestataire

### images-module-24/N24.3-fenetre-carte.html

- Compte : S. Haddad · Propriétaire · SAS Mobile Express
- Façon : à sa place (page de Claude) ; une ligne de bande par changement, chacune avec sa règle, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Questions : QM155, QM158, QM166, QM172, QM178
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y079, Y001, Y002, Y003, Y004, Y005, Y006, Y007, Y008, Y009, Y010, Y011, Y012, Y013, Y014, Y015, Y016, Y017

### images-module-24/N24.3-fenetre-code-incorrect.html

- Compte : S. Haddad · Propriétaire · SAS Mobile Express
- Façon : à sa place (page de Claude) ; une ligne de bande par changement, chacune avec sa règle, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Questions : QM155, QM158, QM166, QM172, QM178
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y079, Y001, Y002, Y003, Y004, Y005, Y006, Y007, Y008, Y009, Y010, Y011, Y012, Y013, Y014, Y015, Y016, Y017

### images-module-24/N24.3-fenetre-prelevement-sepa.html

- Compte : S. Haddad · Propriétaire · SAS Mobile Express
- Façon : à sa place (page de Claude) ; une ligne de bande par changement, chacune avec sa règle, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Questions : QM155, QM158, QM166, QM172, QM178
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y079, Y001, Y002, Y003, Y004, Y005, Y006, Y007, Y008, Y009, Y010, Y011, Y012, Y013, Y014, Y015, Y016, Y017

### images-module-24/N24.3-regler-maintenant-choix.html

- Compte : S. Haddad · Propriétaire · SAS Mobile Express
- Façon : à sa place (page de Claude) ; une ligne de bande par changement, chacune avec sa règle, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Questions : QM155, QM158, QM166, QM172, QM178
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y080, Y020, Y001, Y002, Y003, Y021, Y022, Y023, Y024, Y025, Y026, Y010, Y027, Y028, Y014, Y029, Y016, Y017

### images-module-24/N24.3-regler-maintenant-rien-a-payer.html

- Compte : S. Haddad · Propriétaire · SAS Mobile Express
- Façon : à sa place (page de Claude) ; une ligne de bande par changement, chacune avec sa règle, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Questions : QM155, QM158, QM166, QM172, QM178
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y020, Y001, Y002, Y003, Y021, Y022, Y023, Y024, Y025, Y026, Y010, Y027, Y028, Y014, Y029, Y016, Y017

### images-module-24/N24.3-regler-maintenant-virement.html

- Compte : S. Haddad · Propriétaire · SAS Mobile Express
- Façon : à sa place (page de Claude) ; une ligne de bande par changement, chacune avec sa règle, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Questions : QM155, QM158, QM166, QM172, QM178
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y080, Y081, Y020, Y001, Y002, Y003, Y021, Y022, Y023, Y024, Y025, Y026, Y010, Y027, Y028, Y014, Y029, Y016, Y017

### images-module-24/N24.4-resilier-fenetre.html

- Compte : S. Haddad · Propriétaire · SAS Mobile Express
- Façon : à sa place (page de Claude) ; une ligne de bande par changement, chacune avec sa règle, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Questions : QM155, QM158, QM166, QM172, QM178
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y001, Y002, Y003, Y004, Y005, Y006, Y007, Y008, Y009, Y010, Y011, Y012, Y013, Y014, Y015, Y016, Y017, Y082

### images-module-24/N24.4-resilier-date-future.html

- Compte : S. Haddad · Propriétaire · SAS Mobile Express
- Façon : à sa place (page de Claude) ; une ligne de bande par changement, chacune avec sa règle, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Questions : QM155, QM158, QM166, QM172, QM178
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y001, Y002, Y003, Y004, Y005, Y006, Y007, Y008, Y009, Y010, Y011, Y012, Y013, Y014, Y015, Y016, Y017

### images-module-24/N24.4-resilier-refus-code.html

- Compte : S. Haddad · Propriétaire · SAS Mobile Express
- Façon : à sa place (page de Claude) ; une ligne de bande par changement, chacune avec sa règle, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Questions : QM155, QM158, QM166, QM172, QM178
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y001, Y002, Y003, Y004, Y005, Y006, Y007, Y008, Y009, Y010, Y011, Y012, Y013, Y014, Y015, Y016, Y017

### images-module-24/N24.4-resilier-refus-nom.html

- Compte : S. Haddad · Propriétaire · SAS Mobile Express
- Façon : à sa place (page de Claude) ; une ligne de bande par changement, chacune avec sa règle, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Questions : QM155, QM158, QM166, QM172, QM178
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y001, Y002, Y003, Y004, Y005, Y006, Y007, Y008, Y009, Y010, Y011, Y012, Y013, Y014, Y015, Y016, Y017

### images-module-24/N24.4-resilier-refus-poste-reconnu.html

- Compte : S. Haddad · Propriétaire · SAS Mobile Express
- Façon : à sa place (page de Claude) ; une ligne de bande par changement, chacune avec sa règle, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Questions : QM155, QM158, QM172, QM178
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y001, Y002, Y003, Y004, Y005, Y006, Y007, Y008, Y009, Y010, Y011, Y012, Y013, Y014, Y015, Y031, Y017

### images-module-24/N24.5-reactiver-fenetre.html

- Compte : J. Morel · Propriétaire · SAS Atelier Morel
- Façon : à sa place (page de Claude) ; une ligne de bande par changement, chacune avec sa règle, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Questions : QM180
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y083, Y001, Y033, Y003, Y034, Y035, Y014, Y017

### images-module-24/N24.5-reactiver-refus-societe-effacee.html

- Compte : J. Morel · Propriétaire · SAS Atelier Morel
- Façon : à sa place (page de Claude) ; une ligne de bande par changement, chacune avec sa règle, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y001, Y033, Y003, Y034, Y035, Y014, Y017

### images-module-24/N24.5-reactiver-refus-societe-revoquee.html

- Compte : J. Morel · Propriétaire · SAS Atelier Morel
- Façon : à sa place (page de Claude) ; une ligne de bande par changement, chacune avec sa règle, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y001, Y033, Y003, Y034, Y035, Y014, Y017

### images-module-24/N24.9-paiement-en-cours-de-confirmation.html

- Compte : S. Haddad · Propriétaire · SAS Mobile Express (retour de la page du prestataire)
- Façon : à sa place (page de Claude) ; une ligne de bande par changement, chacune avec sa règle, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y084

### images-module-24/N24.2-factures-de-piliqi-avec-factures-avoir-et-reste-du.html

- Compte : S. Haddad · Propriétaire · SAS Mobile Express
- Façon : à sa place (page de Claude) ; une ligne de bande par changement, chacune avec sa règle, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y085, Y086, Y087, Y088, Y017

### images-module-24/N24.6-facture-de-piliqi-deux-territoires.html

- Compte : S. Haddad · Propriétaire · SAS Mobile Express
- Façon : à sa place (page de Claude) ; une ligne de bande par changement, chacune avec sa règle, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y089, Y090, Y091, Y092, Y093, Y094, Y095, Y096, Y097, Y098, Y099, Y085, Y086, Y087, Y088, Y017

### images-module-24/N24.6-avoir-de-piliqi.html

- Compte : S. Haddad · Propriétaire · SAS Mobile Express
- Façon : à sa place (page de Claude) ; une ligne de bande par changement, chacune avec sa règle, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y100, Y101, Y102, Y103, Y099, Y085, Y086, Y087, Y088, Y017

### images-module-24/N24.8-changement-de-prix.html

- Compte : S. Haddad · Propriétaire · SAS Mobile Express
- Façon : à sa place (page de Claude) ; une ligne de bande par changement, chacune avec sa règle, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y104

### images-module-24/N24.8-suspension-annoncee.html

- Compte : S. Haddad · Propriétaire · SAS Mobile Express
- Façon : à sa place (page de Claude) ; une ligne de bande par changement, chacune avec sa règle, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y019

### images-module-1d/images-module-24-E24.7-a-attribuer-facture-de-piliqi.html

- Compte : S. Haddad · Propriétaire · SAS Mobile Express
- Façon : page à part existante de images-module-1d/, corrigée à sa place ; sa page d’origine (images-module-24/E24.7-a-attribuer-facture-de-piliqi.html) ne change pas ; une ligne de bande par changement, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y105

### images-module-25/N25.16-avoir-de-piliqi.html

- Compte : Opérateur A · Administrateur de l’éditeur (espace de l’éditeur)
- Façon : à sa place (page de Claude) ; une ligne de bande par changement, chacune avec sa règle, sa palette est celle de la passe C, posée en place avant les lots AB (etude-v/passe-c/passe-c-liste.json, « en_place ») : ses textes d’avant restent ceux du commit c88b3302 (la passe C ne change que les styles) et la ligne de bande de la passe C reste à sa place ; quatre images recapturées
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y106, Y107

### images-module-25/N25.16-facture-de-piliqi.html

- Compte : Opérateur A · Administrateur de l’éditeur (espace de l’éditeur)
- Façon : à sa place (page de Claude) ; une ligne de bande par changement, chacune avec sa règle, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y108

### images-module-25/N25.16-virement-recu.html

- Compte : Opérateur A · Administrateur de l’éditeur (espace de l’éditeur)
- Façon : à sa place (page de Claude) ; une ligne de bande par changement, chacune avec sa règle, sa palette est celle de la passe C, posée en place avant les lots AB (etude-v/passe-c/passe-c-liste.json, « en_place ») : ses textes d’avant restent ceux du commit c88b3302 (la passe C ne change que les styles) et la ligne de bande de la passe C reste à sa place ; quatre images recapturées
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y109

### images-module-25/N25.16-vue-du-mois.html

- Compte : Opérateur A · Administrateur de l’éditeur (espace de l’éditeur)
- Façon : à sa place (page de Claude) ; une ligne de bande par changement, chacune avec sa règle, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y110, Y111, Y112

### images-module-25/N25.4-fiche-societe-validee-abonnement.html

- Compte : Opérateur A · Administrateur de l’éditeur (espace de l’éditeur)
- Façon : à sa place (page de Claude) ; une ligne de bande par changement, chacune avec sa règle, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Questions : QM178, QM183
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y113

### images-module-24/N24.6-facture-de-l-annee.html

- Compte : S. Renaud · Propriétaire · SARL Hôtel des Tilleuls
- Façon : nouvel écran à créer depuis images-module-24/N24.6-facture-de-piliqi-deux-territoires.html (recopiée, puis changée comme dit ; la page de départ ne change pas, prise après son changement du lot AB2) ; première ligne de bande « Nouvel écran · aperçu de la facture de l’année T4W8HN2Q6ZKD9R3V-000001 de SARL Hôtel des Tilleuls, du 06/02/2027 ; état “rempli” », puis une ligne par changement, chacune avec sa règle ; puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images (clair et sombre, 1 280 et 390 px)
- Questions : QM166
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y114

### images-module-24/N24.6-facture-factures-au-dela.html

- Compte : S. Renaud · Propriétaire · SARL Hôtel des Tilleuls
- Façon : nouvel écran à créer depuis images-module-24/N24.6-facture-de-piliqi-deux-territoires.html (recopiée, puis changée comme dit ; la page de départ ne change pas, prise après son changement du lot AB2) ; première ligne de bande « Nouvel écran · aperçu de la facture des factures au-delà de novembre 2027, T4W8HN2Q6ZKD9R3V-000003, de SARL Hôtel des Tilleuls ; état “rempli” », puis une ligne par changement, chacune avec sa règle ; puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images (clair et sombre, 1 280 et 390 px)
- Questions : QM169
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y115

### images-module-24/N24.6-facture-hausse-en-cours-d-annee.html

- Compte : S. Renaud · Propriétaire · SARL Hôtel des Tilleuls
- Façon : nouvel écran à créer depuis images-module-24/N24.6-facture-de-piliqi-deux-territoires.html (recopiée, puis changée comme dit ; la page de départ ne change pas, prise après son changement du lot AB2) ; première ligne de bande « Nouvel écran · aperçu de la facture de la hausse du 03/12/2027, T4W8HN2Q6ZKD9R3V-000004, de SARL Hôtel des Tilleuls ; état “rempli” », puis une ligne par changement, chacune avec sa règle ; puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images (clair et sombre, 1 280 et 390 px)
- Questions : QM168, QM176
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y116

### images-module-24/N24.2-factures-de-piliqi-vide.html

- Compte : É. Garnier · Propriétaire · SAS Brasserie du Quai
- Façon : à sa place (page de Claude) ; une ligne de bande par changement, chacune avec sa règle, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y117

### images-module-24/N24.8-plateforme-a-designer.html

- Compte : J. Morel · Propriétaire · SAS Atelier Morel
- Façon : à sa place (page de Claude) ; une ligne de bande par changement, chacune avec sa règle, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y118

### images-module-24/N24.8-prelevement-rejete.html

- Compte : S. Haddad · Propriétaire · SAS Mobile Express
- Façon : à sa place (page de Claude) ; une ligne de bande par changement, chacune avec sa règle, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y119

### images-module-24/N24.8-sans-moyen.html

- Compte : S. Haddad · Propriétaire · SAS Mobile Express
- Façon : à sa place (page de Claude) ; une ligne de bande par changement, chacune avec sa règle, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y118

### images-module-24/N24.9-moyen-enregistre.html

- Compte : S. Haddad · Propriétaire · SAS Mobile Express (retour de la page du prestataire)
- Façon : à sa place (page de Claude) ; une ligne de bande par changement, chacune avec sa règle, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y120

### images-module-24/N24.9-enregistrement-en-cours.html

- Compte : S. Haddad · Propriétaire · SAS Mobile Express (retour de la page du prestataire)
- Façon : à sa place (page de Claude) ; une ligne de bande par changement, chacune avec sa règle, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y120

## AB3 · E-mails d’abonnement, « À faire », sociétés suspendues, résiliées, révoquées ou parties (parties 24 et 25) ; nom du propriétaire de SAS Atelier Morel dans ses e-mails (QM184) ; palette seule sur six e-mails, deux retours du prestataire et deux fiches de l’éditeur

### images-module-24/EM24.1-email-votre-facture-prelevement.html

- Compte : e-mail à S. Haddad et L. Fontaine (SAS Mobile Express)
- Façon : à sa place (page de Claude) ; une ligne de bande par changement, chacune avec sa règle, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y121

### images-module-24/EM24.1-email-votre-facture-carte.html

- Compte : e-mail à S. Haddad et L. Fontaine (SAS Mobile Express)
- Façon : à sa place (page de Claude) ; une ligne de bande par changement, chacune avec sa règle, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y121

### images-module-24/EM24.4-email-rappel-facture.html

- Compte : e-mail à S. Haddad et L. Fontaine (SAS Mobile Express)
- Façon : à sa place (page de Claude) ; une ligne de bande par changement, chacune avec sa règle, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y122

### images-module-24/EM24.5-email-mise-en-demeure.html

- Compte : e-mail à S. Haddad et L. Fontaine (SAS Mobile Express)
- Façon : à sa place (page de Claude) ; une ligne de bande par changement, chacune avec sa règle, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y123

### images-module-24/EM24.5-email-mise-en-demeure-resolution.html

- Compte : e-mail à J. Morel, propriétaire de SAS Atelier Morel (la page dit H. Morel avant le lot, QM184)
- Façon : à sa place (page de Claude) ; une ligne de bande par changement, chacune avec sa règle, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Questions : QM184
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y124, Y125, Y126, Y127

### images-module-24/EM24.6-email-societe-suspendue-pour-impaye.html

- Compte : e-mail à J. Morel, propriétaire de SAS Atelier Morel (la page dit H. Morel avant le lot, QM184)
- Façon : à sa place (page de Claude) ; une ligne de bande par changement, chacune avec sa règle, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Questions : QM184
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y128, Y125, Y126, Y127

### images-module-24/EM24.7-email-societe-de-nouveau-active.html

- Compte : e-mail à J. Morel, propriétaire de SAS Atelier Morel (la page dit H. Morel avant le lot, QM184)
- Façon : à sa place (page de Claude) ; une ligne de bande par changement, chacune avec sa règle, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Questions : QM184
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y129, Y125, Y126, Y127

### images-module-24/EM24.11-email-le-prix-change.html

- Compte : e-mail à S. Haddad et L. Fontaine (SAS Mobile Express)
- Façon : à sa place (page de Claude) ; une ligne de bande par changement, chacune avec sa règle, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y130, Y131, Y132

### images-module-1d/images-module-24-E24.6-a-faire-changement-de-prix.html

- Compte : S. Haddad · Propriétaire · SAS Mobile Express
- Façon : page à part existante de images-module-1d/, corrigée à sa place ; sa page d’origine (images-module-24/E24.6-a-faire-changement-de-prix.html) ne change pas ; une ligne de bande par changement, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y133

### images-module-1d/images-module-24-E24.6-a-faire-retard-et-suspension.html

- Compte : S. Haddad · Propriétaire · SAS Mobile Express
- Façon : page à part existante de images-module-1d/, corrigée à sa place ; sa page d’origine (images-module-24/E24.6-a-faire-retard-et-suspension.html) ne change pas ; une ligne de bande par changement, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y134

### images-module-1d/images-module-24-E24.6-a-faire-vue-de-l-administrateur.html

- Compte : L. Fontaine · Administrateur · SAS Mobile Express
- Façon : page à part existante de images-module-1d/, corrigée à sa place ; sa page d’origine (images-module-24/E24.6-a-faire-vue-de-l-administrateur.html) ne change pas ; une ligne de bande par changement, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y134

### images-module-1c/images-module-24-E24.6-a-faire-vue-de-l-administrateur.html

- Compte : L. Fontaine · Administrateur · SAS Mobile Express
- Façon : copie identique de images-module-1d/images-module-24-E24.6-a-faire-vue-de-l-administrateur.html, recopiée après elle par script (comme etude-v/scripts/copies_bande_propre_v.py) ; quatre images recapturées
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y134

### images-module-1d/images-module-24-E24.2-societe-suspendue-pour-impaye-proprietaire.html

- Compte : H. Morel · Propriétaire · SARL Atelier Morel (nom et forme de la page)
- Façon : page à part existante de images-module-1d/, corrigée à sa place ; sa page d’origine (images-module-24/E24.2-societe-suspendue-pour-impaye-proprietaire.html) ne change pas ; une ligne de bande par changement, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y135

### images-module-1d/images-module-24-E24.2-societe-suspendue-pour-impaye-administrateur.html

- Compte : N. Bernard · Administrateur · Atelier Morel
- Façon : page à part existante de images-module-1d/, corrigée à sa place ; sa page d’origine (images-module-24/E24.2-societe-suspendue-pour-impaye-administrateur.html) ne change pas ; une ligne de bande par changement, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y135

### images-module-1c/images-module-24-E24.2-societe-suspendue-pour-impaye-administrateur.html

- Compte : N. Bernard · Administrateur · Atelier Morel
- Façon : copie identique de images-module-1d/images-module-24-E24.2-societe-suspendue-pour-impaye-administrateur.html, recopiée après elle par script (comme etude-v/scripts/copies_bande_propre_v.py) ; quatre images recapturées
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y135

### images-module-1d/images-module-24-E24.3-societe-resiliee-factures-et-reactivation.html

- Compte : H. Morel · Propriétaire · SARL Atelier Morel (nom et forme de la page)
- Façon : page à part existante de images-module-1d/, corrigée à sa place ; sa page d’origine (images-module-24/E24.3-societe-resiliee-factures-et-reactivation.html) ne change pas ; une ligne de bande par changement, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y136

### images-module-1d/images-module-25-E25.3-societe-revoquee.html

- Compte : H. Morel · Propriétaire · SARL Atelier Morel (nom et forme de la page)
- Façon : page à part existante de images-module-1d/, corrigée à sa place ; sa page d’origine (images-module-25/E25.3-societe-revoquee.html) ne change pas ; une ligne de bande par changement, sa palette est celle de la passe C, posée en place avant les lots AB (etude-v/passe-c/passe-c-liste.json, « en_place ») : ses textes d’avant restent ceux du commit c88b3302 (la passe C ne change que les styles) et la ligne de bande de la passe C reste à sa place ; quatre images recapturées
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y136

### images-module-1d/images-module-24-E24.10-apres-votre-depart-factures-de-piliqi.html

- Compte : J. Masson · Propriétaire · SARL Troc Multimédia
- Façon : page à part existante de images-module-1d/, corrigée à sa place ; sa page d’origine (images-module-24/E24.10-apres-votre-depart-factures-de-piliqi.html) ne change pas ; une ligne de bande par changement, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y137

### images-module-24/EM24.13-email-nombre-de-factures-proche.html

- Compte : e-mail à S. Renaud (SARL Hôtel des Tilleuls)
- Façon : nouvel écran à créer depuis images-module-24/EM24.11-email-le-prix-change.html (recopiée, puis changée comme dit ; la page de départ ne change pas, prise après son changement du lot AB3) ; première ligne de bande « Nouvel écran · e-mail du 24/11/2027 à S. Renaud : 16 factures sur 20 ; état “rempli” », puis une ligne par changement, chacune avec sa règle ; puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images (clair et sombre, 1 280 et 390 px)
- Questions : QM172
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y138

### images-module-24/EM24.14-email-premiere-facture-au-dela.html

- Compte : e-mail à S. Renaud (SARL Hôtel des Tilleuls)
- Façon : nouvel écran à créer depuis images-module-24/EM24.11-email-le-prix-change.html (recopiée, puis changée comme dit ; la page de départ ne change pas, prise après son changement du lot AB3) ; première ligne de bande « Nouvel écran · e-mail du 27/11/2027 à S. Renaud : première facture au-delà ; état “rempli” », puis une ligne par changement, chacune avec sa règle ; puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images (clair et sombre, 1 280 et 390 px)
- Questions : QM172
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y139

### images-module-24/EM24.15-email-formule-ou-options-changees.html

- Compte : e-mail à S. Haddad et L. Fontaine (SAS Mobile Express)
- Façon : nouvel écran à créer depuis images-module-24/EM24.11-email-le-prix-change.html (recopiée, puis changée comme dit ; la page de départ ne change pas, prise après son changement du lot AB3) ; première ligne de bande « Nouvel écran · e-mail du 03/12/2027 à S. Haddad et L. Fontaine : 150 factures par mois dès le 01/01/2028 ; état “rempli” », puis une ligne par changement, chacune avec sa règle ; puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images (clair et sombre, 1 280 et 390 px)
- Questions : QM178
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y140

### images-module-24/EM24.16-email-annee-qui-se-renouvelle.html

- Compte : e-mail à S. Renaud (SARL Hôtel des Tilleuls)
- Façon : nouvel écran à créer depuis images-module-24/EM24.11-email-le-prix-change.html (recopiée, puis changée comme dit ; la page de départ ne change pas, prise après son changement du lot AB3) ; première ligne de bande « Nouvel écran · e-mail du 07/01/2028 à S. Renaud : l’année se renouvelle le 06/02/2028 ; état “rempli” », puis une ligne par changement, chacune avec sa règle ; puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images (clair et sombre, 1 280 et 390 px)
- Questions : QM167
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y141

### images-module-24/N24.12-a-faire-nombre-de-factures.html

- Compte : S. Renaud · Propriétaire · SARL Hôtel des Tilleuls
- Façon : nouvel écran à créer depuis images-module-1d/images-module-24-E24.6-a-faire-changement-de-prix.html (recopiée, puis changée comme dit ; la page de départ ne change pas, prise après son changement du lot AB3) ; première ligne de bande « Nouvel écran · « À faire » de SARL Hôtel des Tilleuls le 24/11/2027 : 16 factures sur 20 ; état “alerte à 80 %” », puis une ligne par changement, chacune avec sa règle ; puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images (clair et sombre, 1 280 et 390 px)
- Questions : QM172
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y142, Y143

### images-module-24/EM24.2-email-paiement-refuse.html

- Compte : e-mail à S. Haddad et L. Fontaine (SAS Mobile Express)
- Façon : à sa place (page de Claude) ; une ligne de bande par changement, chacune avec sa règle, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y144

### images-module-24/EM24.3-email-facture-en-retard.html

- Compte : e-mail à S. Haddad et L. Fontaine (SAS Mobile Express)
- Façon : à sa place (page de Claude) ; une ligne de bande par changement, chacune avec sa règle, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y145

### images-module-24/EM24.4-email-rappel-facture-carte.html

- Compte : e-mail à S. Haddad et L. Fontaine (SAS Mobile Express)
- Façon : à sa place (page de Claude) ; une ligne de bande par changement, chacune avec sa règle, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y145

### images-module-24/EM24.8-email-carte-expire-bientot.html

- Compte : e-mail à S. Haddad et L. Fontaine (SAS Mobile Express)
- Façon : à sa place (page de Claude) ; une ligne de bande par changement, chacune avec sa règle, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y146

### images-module-24/EM24.9-email-mandat-n-est-plus-valable.html

- Compte : e-mail à S. Haddad et L. Fontaine (SAS Mobile Express)
- Façon : à sa place (page de Claude) ; une ligne de bande par changement, chacune avec sa règle, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y146

### images-module-24/EM24.12-email-alerte-moyen-de-paiement-change.html

- Compte : e-mail à S. Haddad seul (SAS Mobile Express)
- Façon : à sa place (page de Claude) ; une ligne de bande par changement, chacune avec sa règle, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y147

### images-module-24/N24.9-moyen-refuse.html

- Compte : S. Haddad · Propriétaire · SAS Mobile Express (retour de la page du prestataire)
- Façon : à sa place (page de Claude) ; une ligne de bande par changement, chacune avec sa règle, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y120

### images-module-24/N24.9-rien-enregistre.html

- Compte : S. Haddad · Propriétaire · SAS Mobile Express (retour de la page du prestataire)
- Façon : à sa place (page de Claude) ; une ligne de bande par changement, chacune avec sa règle, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y120

### images-module-24/EM24.10-email-rappel-designer-plateforme.html

- Compte : e-mail à J. Morel, propriétaire de SAS Atelier Morel (la page dit H. Morel avant le lot, QM184)
- Façon : à sa place (page de Claude) ; une ligne de bande par changement, chacune avec sa règle, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Questions : QM184
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y125, Y126, Y127

### images-module-24/EM24.10-email-resiliation-de-votre-abonnement.html

- Compte : e-mail à J. Morel, propriétaire de SAS Atelier Morel (la page dit H. Morel avant le lot, QM184)
- Façon : à sa place (page de Claude) ; une ligne de bande par changement, chacune avec sa règle, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Questions : QM184
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y125, Y126, Y127

### images-module-25/N25.4-fiche-societe-resiliee.html

- Compte : Opérateur A · Administrateur de l’éditeur (espace de l’éditeur)
- Façon : à sa place (page de Claude) ; une ligne de bande par changement, chacune avec sa règle, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y148

### images-module-25/N25.4-fiche-societe-suspendue-impaye.html

- Compte : Opérateur A · Administrateur de l’éditeur (espace de l’éditeur)
- Façon : à sa place (page de Claude) ; une ligne de bande par changement, chacune avec sa règle, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y149

## AB4 · Premières étapes, validation, établissements, conditions générales, invitation du cabinet, site public (partie 24, site public) ; journal d’audit de SAS Mobile Express sans la suspension du 02/11/2027 (pages à part de E26.6 et de E24.11, QM182) ; palette seule sur les autres pages d’abonnement de la passe C ; galerie de la partie 24

### images-module-1d/images-module-24-E24.1-verification-validee-abonnement-proprietaire.html

- Compte : É. Garnier · Propriétaire · SAS Brasserie du Quai
- Façon : page à part existante de images-module-1d/, corrigée à sa place ; sa page d’origine (images-module-24/E24.1-verification-validee-abonnement-proprietaire.html) ne change pas ; une ligne de bande par changement, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Questions : QM181
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y150, Y151, Y152

### images-module-1d/images-module-24-E24.1-verification-validee-abonnement-administrateur.html

- Compte : M. Bailly · Administrateur de tous les établissements · SAS Brasserie du Quai
- Façon : page à part existante de images-module-1d/, corrigée à sa place ; sa page d’origine (images-module-24/E24.1-verification-validee-abonnement-administrateur.html) ne change pas ; une ligne de bande par changement, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Questions : QM181
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y150, Y151, Y152

### images-module-1c/images-module-24-E24.1-verification-validee-abonnement-administrateur.html

- Compte : M. Bailly · Administrateur de tous les établissements · SAS Brasserie du Quai
- Façon : copie identique de images-module-1d/images-module-24-E24.1-verification-validee-abonnement-administrateur.html, recopiée après elle par script (comme etude-v/scripts/copies_bande_propre_v.py) ; quatre images recapturées
- Questions : QM181
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y150, Y151, Y152

### images-module-1d/images-module-24-E24.5-creation-derniere-etape-apres-la-validation.html

- Compte : C. Ferrand · Propriétaire · SAS Maison Ferrand
- Façon : page à part existante de images-module-1d/, corrigée à sa place ; sa page d’origine (images-module-24/E24.5-creation-derniere-etape-apres-la-validation.html) ne change pas ; une ligne de bande par changement, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y153

### images-module-1d/images-module-24-E24.5-fermer-un-etablissement-fenetre.html

- Compte : C. Ferrand · Propriétaire · SAS Maison Ferrand
- Façon : page à part existante de images-module-1d/, corrigée à sa place ; sa page d’origine (images-module-24/E24.5-fermer-un-etablissement-fenetre.html) ne change pas ; une ligne de bande par changement, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y154

### images-module-1d/images-module-24-E24.5-rouvrir-un-etablissement-fenetre.html

- Compte : C. Ferrand · Propriétaire · SAS Maison Ferrand
- Façon : page à part existante de images-module-1d/, corrigée à sa place ; sa page d’origine (images-module-24/E24.5-rouvrir-un-etablissement-fenetre.html) ne change pas ; une ligne de bande par changement, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y155

### images-module-1d/images-module-24-E24.5-etablissements-compte-ce-mois.html

- Compte : C. Ferrand · Propriétaire · SAS Maison Ferrand
- Façon : page à part existante de images-module-1d/, corrigée à sa place ; sa page d’origine (images-module-24/E24.5-etablissements-compte-ce-mois.html) ne change pas ; une ligne de bande par changement, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Questions : QM158
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y156, Y157, Y158

### images-module-1d/images-module-26-E26.6-journal-d-audit-heure-repetee.html

- Compte : S. Haddad · Propriétaire · SAS Mobile Express
- Façon : page à part existante de images-module-1d/, corrigée à sa place ; sa page d’origine (images-module-26/E26.6-journal-d-audit-heure-repetee.html) ne change pas ; une ligne de bande par changement, page du lot V6, hors de la passe C (ses pages tiennent déjà le contraste, QM109 a de la passe C) : aucune palette à poser ; quatre images recapturées
- Questions : QM182
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y159, Y160, Y161, Y162, Y163

### images-module-1d/images-module-24-E24.11-journal-d-audit-abonnement.html

- Compte : S. Haddad · Propriétaire · SAS Mobile Express
- Façon : page à part existante de images-module-1d/, corrigée à sa place ; sa page d’origine (images-module-24/E24.11-journal-d-audit-abonnement.html) ne change pas ; une ligne de bande par changement, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Questions : QM182
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y164, Y165

### images-module-1d/images-module-24-E24.8-premieres-etapes-rien-n-est-facture.html

- Compte : É. Garnier · Propriétaire · SAS Brasserie du Quai
- Façon : page à part existante de images-module-1d/, corrigée à sa place ; sa page d’origine (images-module-24/E24.8-premieres-etapes-rien-n-est-facture.html) ne change pas ; une ligne de bande par changement, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Questions : QM177
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y166, Y167

### images-module-1d/images-module-24-E24.9-conditions-generales-abonnement.html

- Compte : visiteur du site public, sans compte
- Façon : page à part à créer dans images-module-1d/ depuis images-module-24/E24.9-conditions-generales-abonnement.html : bande qui commence par « Correction proposée », puis les lignes de la page d’origine telles quelles, puis les nouvelles ; l’original ne change pas ; puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images
- Questions : QM166, QM167, QM171, QM179
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y168, Y169, Y170, Y171, Y172, Y173, Y174

### images-module-1d/images-module-24-E24.9-conditions-changent-prix.html

- Compte : C. Ferrand · Propriétaire · SAS Maison Ferrand
- Façon : page à part à créer dans images-module-1d/ depuis images-module-24/E24.9-conditions-changent-prix.html : bande qui commence par « Correction proposée », puis les lignes de la page d’origine telles quelles, puis les nouvelles ; l’original ne change pas ; puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y175

### images-module-24/R24.1-inviter-sur-piliqi-qui-paie.html

- Compte : Claire D. · présidente · Cabinet Exemple (espace du cabinet)
- Façon : écran de l’espace du cabinet, modernisé à sa place ; une ligne de bande par changement, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Questions : QM164
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y176

### images-module-1d/images-module-24-R24.1-inviter-sur-piliqi-qui-paie.html

- Compte : Claire D. · présidente · Cabinet Exemple (espace du cabinet)
- Façon : copie identique de images-module-24/R24.1-inviter-sur-piliqi-qui-paie.html, recopiée après elle par script (comme etude-v/scripts/copies_bande_propre_v.py) ; quatre images recapturées
- Questions : QM164
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y176

### images-module-24/R24.1-dossiers-invitations-envoyees-qui-paie.html

- Compte : Claire D. · présidente · Cabinet Exemple (espace du cabinet)
- Façon : écran de l’espace du cabinet, modernisé à sa place ; une ligne de bande par changement, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Questions : QM164
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y176

### site-public/SP1-accueil.html

- Compte : visiteur du site public, sans compte
- Façon : à sa place (page de Claude) ; une ligne de bande par changement, chacune avec sa règle, page du site public, hors de la passe C : aucune palette à poser, le gabarit du site public garde ses styles ; quatre images recapturées
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y177, Y178

### site-public/SP8-abonnements.html

- Compte : visiteur du site public, sans compte
- Façon : à sa place (page de Claude) ; une ligne de bande par changement, chacune avec sa règle, page du site public, hors de la passe C : aucune palette à poser, le gabarit du site public garde ses styles ; quatre images recapturées
- Questions : QM173, QM175
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y177, Y179, Y180, Y181, Y182, Y183, Y184

### images-module-24/N24.11-premieres-etapes-votre-formule.html

- Compte : É. Garnier · Propriétaire · SAS Brasserie du Quai
- Façon : nouvel écran à créer depuis images-module-1d/images-module-24-E24.8-premieres-etapes-rien-n-est-facture.html (recopiée, puis changée comme dit ; la page de départ ne change pas, prise après son changement du lot AB4) ; première ligne de bande « Nouvel écran · premières étapes de SAS Brasserie du Quai le 03/12/2027 : « Votre formule », la Complète choisie ; état “rempli” », puis une ligne par changement, chacune avec sa règle ; puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images (clair et sombre, 1 280 et 390 px)
- Questions : QM175, QM177, QM181
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y185, Y186, Y068

### images-module-24/N24.11-societe-invitee-par-son-cabinet.html

- Compte : Propriétaire · SAS Boulangerie des Quais (invitée par Cabinet Exemple, R24.1)
- Façon : nouvel écran à créer depuis images-module-24/N24.11-premieres-etapes-votre-formule.html (recopiée, puis changée comme dit ; la page de départ ne change pas, prise après son changement du lot AB4) ; première ligne de bande « Nouvel écran · premières étapes d’une société invitée par Cabinet Exemple (SAS Boulangerie des Quais, R24.1) : la Complète choisie d’office ; état “invitée” », puis une ligne par changement, chacune avec sa règle ; puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images (clair et sombre, 1 280 et 390 px)
- Questions : QM164, QM177
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y187

### images-module-1d/images-module-2-S2-societe-resiliee.html

- Compte : J. Morel · Propriétaire · SAS Atelier Morel
- Façon : page à part existante de images-module-1d/, corrigée à sa place ; sa page d’origine (images-module-2/S2-societe-resiliee.html) ne change pas ; une ligne de bande par changement, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y188

### images-module-1d/images-module-24-E24.2-societe-suspendue-par-l-editeur.html

- Compte : J. Morel · Propriétaire · SAS Atelier Morel
- Façon : page à part existante de images-module-1d/, corrigée à sa place ; sa page d’origine (images-module-24/E24.2-societe-suspendue-par-l-editeur.html) ne change pas ; une ligne de bande par changement, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y189

### images-module-1d/images-module-24-E24.5-creation-derniere-etape-avant-la-validation.html

- Compte : C. Ferrand · Propriétaire · SAS Maison Ferrand
- Façon : page à part existante de images-module-1d/, corrigée à sa place ; sa page d’origine (images-module-24/E24.5-creation-derniere-etape-avant-la-validation.html) ne change pas ; une ligne de bande par changement, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y190

### images-module-1d/images-module-24-E24.6-a-faire-moyen-de-paiement.html

- Compte : S. Haddad · Propriétaire · SAS Mobile Express
- Façon : page à part existante de images-module-1d/, corrigée à sa place ; sa page d’origine (images-module-24/E24.6-a-faire-moyen-de-paiement.html) ne change pas ; une ligne de bande par changement, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y191

### images-module-1d/images-module-24-E24.6-a-faire-plateforme-a-designer.html

- Compte : J. Morel · Propriétaire · SAS Atelier Morel
- Façon : page à part existante de images-module-1d/, corrigée à sa place ; sa page d’origine (images-module-24/E24.6-a-faire-plateforme-a-designer.html) ne change pas ; une ligne de bande par changement, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y191

### images-module-1d/images-module-24-E24.7-a-attribuer-importer-en-charge-de-toute-la-societe.html

- Compte : S. Haddad · Propriétaire · SAS Mobile Express
- Façon : page à part existante de images-module-1d/, corrigée à sa place ; sa page d’origine (images-module-24/E24.7-a-attribuer-importer-en-charge-de-toute-la-societe.html) ne change pas ; une ligne de bande par changement, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y192

### images-module-1d/images-module-24-E24.7-a-attribuer-sans-le-bouton.html

- Compte : C. Lemoine · Administrateur d’une sélection · SAS Mobile Express
- Façon : page à part existante de images-module-1d/, corrigée à sa place ; sa page d’origine (images-module-24/E24.7-a-attribuer-sans-le-bouton.html) ne change pas ; une ligne de bande par changement, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y192

### images-module-1c/images-module-24-E24.7-a-attribuer-sans-le-bouton.html

- Compte : C. Lemoine · Administrateur d’une sélection · SAS Mobile Express
- Façon : copie identique de images-module-1d/images-module-24-E24.7-a-attribuer-sans-le-bouton.html, recopiée après elle par script (comme etude-v/scripts/copies_bande_propre_v.py) ; quatre images recapturées
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y192

### images-module-24/R24.2-accueil-du-cabinet-espace-du-cabinet.html

- Compte : Claire D. · présidente · Cabinet Exemple (espace du cabinet)
- Façon : écran de l’espace du cabinet, modernisé à sa place ; une ligne de bande par changement, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y193

### images-module-1d/images-module-24-R24.2-accueil-du-cabinet-espace-du-cabinet.html

- Compte : Claire D. · présidente · Cabinet Exemple (espace du cabinet)
- Façon : copie identique de images-module-24/R24.2-accueil-du-cabinet-espace-du-cabinet.html, recopiée après elle par script (comme etude-v/scripts/copies_bande_propre_v.py) ; quatre images recapturées
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y193

### images-module-24/R24.2-accueil-du-cabinet-menu-et-a-faire.html

- Compte : Claire D. · présidente · Cabinet Exemple (espace du cabinet)
- Façon : écran de l’espace du cabinet, modernisé à sa place ; une ligne de bande par changement, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y193

### images-module-1d/images-module-24-R24.2-accueil-du-cabinet-menu-et-a-faire.html

- Compte : Claire D. · présidente · Cabinet Exemple (espace du cabinet)
- Façon : copie identique de images-module-24/R24.2-accueil-du-cabinet-menu-et-a-faire.html, recopiée après elle par script (comme etude-v/scripts/copies_bande_propre_v.py) ; quatre images recapturées
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y193

### images-module-24/F24.1-societe-suspendue-declaration-de-tva.html

- Compte : J. Morel · Propriétaire · SAS Atelier Morel
- Façon : à sa place (page de Claude) ; une ligne de bande par changement, chacune avec sa règle, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y194

### images-module-2c/VC6-cabinet-resilie.html

- Compte : Claire D. · présidente · Cabinet Exemple (espace du cabinet)
- Façon : à sa place (page de Claude) ; une ligne de bande par changement, chacune avec sa règle, puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py essai sur la page changée, puis sa ligne de bande ligne_de() à la fin) ; quatre images recapturées
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y195

### images-module-2d/VC6-cabinet-resilie.html

- Compte : Claire D. · présidente · Cabinet Exemple (espace du cabinet)
- Façon : copie identique de images-module-2c/VC6-cabinet-resilie.html, recopiée après elle par script (comme etude-v/scripts/copies_bande_propre_v.py) ; quatre images recapturées
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y195

### images-module-24/index.html

- Compte : galerie de la partie 24
- Façon : galerie (index.html du dossier), corrigée à sa place, sans image ni bande ; ses changements sont dits dans images-module-1d/LISEZMOI-ECH-AB4.md ; restée au commit c88b3302 hors de la passe C (abonnements-exclus.txt), elle prend la règle sombre des liens de la passe C
- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : Y196, Y197, Y198, Y199, Y200, Y201

## Changements

- Y001 · Changé · « Un seul prix, sans limite : caisses, comptes, documents, plateforme agréée et export au départ. » → « Formule Complète · chaque mois · tout de l’Étendue, plus la comptabilité générale, votre comptable et le paiement par lien. » (29 pages)  
  règles : abonnements-formules.md l. 21, l. 25, l. 39  
  bande · Changé · « Formule Complète · chaque mois · tout de l’Étendue, plus la comptabilité générale, votre comptable et le paiement par lien. » (abonnements-formules.md l. 21, l. 25, l. 39)
- Y002 · Changé · « 49,00 € HT par établissement ouvert et par mois, tout compris, au jour près. Prix fictif Vous ne payez que les jours où chaque établissement est ouvert. » → « 245,00 € HT par mois : la Complète, 79,00 € HT, avec 1 établissement, 3 comptes et 20 factures compris ; vos options : 4 établissements, 10 comptes et 180 factures en plus. Un établissement en plus se compte au jour près, les jours où il est ouvert. » ; l’étiquette Prix fictif part avec la phrase (23 pages)  
  règles : abonnements-formules.md l. 21, l. 25, l. 27, l. 28, l. 29, l. 30 ; l. 46 (Q24.1 close)  
  bande · Changé · « 245,00 € HT par mois : la Complète, 79,00 € HT, avec 1 établissement, 3 comptes et 20 factures compris ; vos options : 4 établissements, 10 comptes et 180 factures en plus. Un établissement en plus se compte au jour près, les jours où il est ouvert. » ; l’étiquette Prix fictif part avec la phrase (abonnements-formules.md l. 21, l. 25, l. 27, l. 28, l. 29, l. 30 ; l. 46 (Q24.1 close))
- Y003 · Changé · « Établissement Jours comptés HT prévu Taux » → « Ligne Jours ou nombre HT prévu Taux » ; en-tête du tableau du mois (31 pages)  
  règles : abonnements-formules.md l. 55  
  bande · Changé · « Ligne Jours ou nombre HT prévu Taux » ; en-tête du tableau du mois (abonnements-formules.md l. 55)
- Y004 · Changé · « Mobile Express · Paris 11e · Oberkampf PAR · Métropole 31 jours sur 31 49,00 € 20 % » → « Formule Complète · avec Mobile Express · Paris 11e · Oberkampf PAR · Métropole (siège) 31 jours sur 31 79,00 € 20 % » ; ligne placée en tête du tableau ; QM158 (18 pages)  
  règles : abonnements-formules.md l. 55 ; l. 58 (TVA : siège pour la formule, les comptes et les factures ; territoire de chaque établissement en plus)  
  bande · Changé · « Formule Complète · avec Mobile Express · Paris 11e · Oberkampf PAR · Métropole (siège) 31 jours sur 31 79,00 € 20 % » ; ligne placée en tête du tableau ; QM158 (abonnements-formules.md l. 55 ; l. 58 (TVA : siège pour la formule, les comptes et les factures ; territoire de chaque établissement en plus))
- Y005 · Changé · « Mobile Express · Montreuil · Croix-de-Chavaux MTR · Métropole 31 jours sur 31 49,00 € 20 % » → « Établissement en plus · Mobile Express · Montreuil · Croix-de-Chavaux MTR · Métropole 31 jours sur 31 20,00 € 20 % » (18 pages)  
  règles : abonnements-formules.md l. 55 ; l. 58 (TVA : siège pour la formule, les comptes et les factures ; territoire de chaque établissement en plus) ; abonnements-formules.md l. 27, l. 29  
  bande · Changé · « Établissement en plus · Mobile Express · Montreuil · Croix-de-Chavaux MTR · Métropole 31 jours sur 31 20,00 € 20 % » (abonnements-formules.md l. 55 ; l. 58 (TVA : siège pour la formule, les comptes et les factures ; territoire de chaque établissement en plus) ; abonnements-formules.md l. 27, l. 29)
- Y006 · Changé · « Mobile Express · Vincennes · Château VIN · Métropole 31 jours sur 31 49,00 € 20 % » → « Établissement en plus · Mobile Express · Vincennes · Château VIN · Métropole 31 jours sur 31 20,00 € 20 % » (18 pages)  
  règles : abonnements-formules.md l. 55 ; l. 58 (TVA : siège pour la formule, les comptes et les factures ; territoire de chaque établissement en plus) ; abonnements-formules.md l. 27, l. 29  
  bande · Changé · « Établissement en plus · Mobile Express · Vincennes · Château VIN · Métropole 31 jours sur 31 20,00 € 20 % » (abonnements-formules.md l. 55 ; l. 58 (TVA : siège pour la formule, les comptes et les factures ; territoire de chaque établissement en plus) ; abonnements-formules.md l. 27, l. 29)
- Y007 · Changé · « Mobile Express · Créteil · Soleil CRS · Métropole 0 jour · fermé le 30/11/2027 — 20 % » → « Établissement en plus · Mobile Express · Créteil · Soleil CRS · Métropole 0 jour · fermé le 30/11/2027 — 20 % » (18 pages)  
  règles : abonnements-formules.md l. 29 ; abonnements.md l. 20  
  bande · Changé · « Établissement en plus · Mobile Express · Créteil · Soleil CRS · Métropole 0 jour · fermé le 30/11/2027 — 20 % » (abonnements-formules.md l. 29 ; abonnements.md l. 20)
- Y008 · Changé · « Mobile Express · Saint-Denis · Centre SDE · La Réunion 31 jours sur 31 49,00 € 8,5 % » → « Établissement en plus · Mobile Express · Saint-Denis · Centre SDE · La Réunion 31 jours sur 31 20,00 € 8,5 % » (18 pages)  
  règles : abonnements-formules.md l. 55 ; l. 58 (TVA : siège pour la formule, les comptes et les factures ; territoire de chaque établissement en plus)  
  bande · Changé · « Établissement en plus · Mobile Express · Saint-Denis · Centre SDE · La Réunion 31 jours sur 31 20,00 € 8,5 % » (abonnements-formules.md l. 55 ; l. 58 (TVA : siège pour la formule, les comptes et les factures ; territoire de chaque établissement en plus))
- Y009 · Changé · « Mobile Express · Cayenne · Centre CAY · Guyane 31 jours sur 31 49,00 € Sans TVA » → « Établissement en plus · Mobile Express · Cayenne · Centre CAY · Guyane 31 jours sur 31 20,00 € Sans TVA » (18 pages)  
  règles : abonnements-formules.md l. 55 ; l. 58 (TVA : siège pour la formule, les comptes et les factures ; territoire de chaque établissement en plus)  
  bande · Changé · « Établissement en plus · Mobile Express · Cayenne · Centre CAY · Guyane 31 jours sur 31 20,00 € Sans TVA » (abonnements-formules.md l. 55 ; l. 58 (TVA : siège pour la formule, les comptes et les factures ; territoire de chaque établissement en plus))
- Y010 · Ajout · sous les établissements, deux lignes : « Comptes en plus · 13 comptes, dont 3 compris · 10 × 5,00 € · 50,00 € · 20 % » et « Factures en plus · 200 par mois, dont 20 comprises · 18 × 2,00 € · 36,00 € · 20 % » (23 pages)  
  règles : abonnements-formules.md l. 27, l. 28, l. 30 ; l. 55, l. 58  
  bande · Ajout · sous les établissements, deux lignes : « Comptes en plus · 13 comptes, dont 3 compris · 10 × 5,00 € · 50,00 € · 20 % » et « Factures en plus · 200 par mois, dont 20 comprises · 18 × 2,00 € · 36,00 € · 20 % » (abonnements-formules.md l. 27, l. 28, l. 30 ; l. 55, l. 58)
- Y011 · Changé · « Total HT prévu 245,00 € TVA 33,57 € Total TTC prévu 278,57 € » → « Total HT prévu 245,00 € TVA 42,70 € Total TTC prévu 287,70 € » ; TVA : 41,00 € à 20 % sur 205,00 € et 1,70 € à 8,5 % sur 20,00 € (Saint-Denis) ; Cayenne sans TVA (18 pages)  
  règles : abonnements-formules.md l. 58  
  bande · Changé · « Total HT prévu 245,00 € TVA 42,70 € Total TTC prévu 287,70 € » ; TVA : 41,00 € à 20 % sur 205,00 € et 1,70 € à 8,5 % sur 20,00 € (Saint-Denis) ; Cayenne sans TVA (abonnements-formules.md l. 58)
- Y012 · Changé · « K7Q2XD9M4PTH8WRC-000012 · 316,24 € TTC » → « K7Q2XD9M4PTH8WRC-000012 · 308,12 € TTC » ; facture de novembre : 261,20 € HT, dont 14 factures au-delà, 4,20 € HT (18 pages)  
  règles : abonnements-formules.md l. 53, l. 55  
  bande · Changé · « K7Q2XD9M4PTH8WRC-000012 · 308,12 € TTC » ; facture de novembre : 261,20 € HT, dont 14 factures au-delà, 4,20 € HT (abonnements-formules.md l. 53, l. 55)
- Y013 · Changé · « Montant prévu 278,57 € TTC » → « Montant prévu 287,70 € TTC » (18 pages)  
  règles : abonnements-formules.md l. 53  
  bande · Changé · « Montant prévu 287,70 € TTC » (abonnements-formules.md l. 53)
- Y014 · Changé · « Vous résiliez à tout moment, en ligne, sans frais ni préavis. » → « Payé chaque mois : vous résiliez à tout moment, en ligne, sans frais ni préavis. » (33 pages)  
  règles : abonnements-formules.md l. 39 ; abonnements.md l. 87  
  bande · Changé · « Payé chaque mois : vous résiliez à tout moment, en ligne, sans frais ni préavis. » (abonnements-formules.md l. 39 ; abonnements.md l. 87)
- Y015 · Ajout · sous le prix, la ligne « Vos factures ce mois-ci : 23 sur 200 au 03/12/2027 » et sa barre (11 %) (18 pages)  
  règles : abonnements-formules.md l. 31, l. 32, l. 33 ; QM155, QM172  
  bande · Ajout · sous le prix, la ligne « Vos factures ce mois-ci : 23 sur 200 au 03/12/2027 » et sa barre (11 %) (abonnements-formules.md l. 31, l. 32, l. 33 ; QM155, QM172)
- Y016 · Ajout · sous le prix, pour le propriétaire seul, deux boutons : « Changer votre formule et vos options » (ouvre N24.10) et « Passer à l’année : 15 % de moins » (ouvre N24.13), à côté de « Résilier l’abonnement » (22 pages)  
  règles : abonnements-formules.md l. 34, l. 39, l. 40 ; abonnements.md l. 73 ; QM178, QM166  
  bande · Ajout · sous le prix, pour le propriétaire seul, deux boutons : « Changer votre formule et vos options » (ouvre N24.10) et « Passer à l’année : 15 % de moins » (ouvre N24.13), à côté de « Résilier l’abonnement » (abonnements-formules.md l. 34, l. 39, l. 40 ; abonnements.md l. 73 ; QM178, QM166)
- Y017 · Ajout · ligne de bande seule : « Q24.1 close le 19/12/2026 : formules, prix et options sont ceux de la page des quatre formules acceptée par l’éditeur ; le prestataire d’encaissement et la plateforme restent des exemples (Q24.4, Q24.5). » ; l’ancienne ligne Q24.1 reste telle quelle au-dessus (37 pages)  
  règles : abonnements-formules.md l. 46  
  bande · Ajout · ligne de bande seule : « Q24.1 close le 19/12/2026 : formules, prix et options sont ceux de la page des quatre formules acceptée par l’éditeur ; le prestataire d’encaissement et la plateforme restent des exemples (Q24.4, Q24.5). » ; l’ancienne ligne Q24.1 reste telle quelle au-dessus (abonnements-formules.md l. 46)
- Y018 · Changé · « Le prix de l’abonnement passe à 54,00 € HT par établissement et par mois le 01/04/2028. » → « Le prix de la formule Complète passe à 84,00 € HT par mois le 01/04/2028 ; vos options ne changent pas : votre abonnement passe à 250,00 € HT par mois. » ; l’étiquette Prix fictif qui suit reste : le prix à venir est un exemple (1 page)  
  règles : abonnements-formules.md l. 38 ; abonnements.md l. 91  
  bande · Changé · « Le prix de la formule Complète passe à 84,00 € HT par mois le 01/04/2028 ; vos options ne changent pas : votre abonnement passe à 250,00 € HT par mois. » ; l’étiquette Prix fictif qui suit reste : le prix à venir est un exemple (abonnements-formules.md l. 38 ; abonnements.md l. 91)
- Y019 · Changé · « faute de paiement de 235,20 € TTC » → « faute de paiement de 270,00 € TTC » (2 pages)  
  règles : abonnements-formules.md l. 53  
  bande · Changé · « faute de paiement de 270,00 € TTC » (abonnements-formules.md l. 53)
- Y020 · Changé · « 235,20 € TTC dus depuis le 15/11/2027 » → « 270,00 € TTC dus depuis le 15/11/2027 » ; K7Q2XD9M4PTH8WRC-000010 : 294,00 € TTC, moins l’avoir K7Q2XD9M4PTH8WRC-000011 de 24,00 € TTC (4 pages)  
  règles : abonnements-formules.md l. 53  
  bande · Changé · « 270,00 € TTC dus depuis le 15/11/2027 » ; K7Q2XD9M4PTH8WRC-000010 : 294,00 € TTC, moins l’avoir K7Q2XD9M4PTH8WRC-000011 de 24,00 € TTC (abonnements-formules.md l. 53)
- Y021 · Changé · « Mobile Express · Paris 11e · Oberkampf PAR · Métropole 30 jours sur 30 49,00 € 20 % » → « Formule Complète · avec Mobile Express · Paris 11e · Oberkampf PAR · Métropole (siège) 30 jours sur 30 79,00 € 20 % » ; ligne placée en tête du tableau ; QM158 (5 pages)  
  règles : abonnements-formules.md l. 55 ; l. 58 (TVA : siège pour la formule, les comptes et les factures ; territoire de chaque établissement en plus)  
  bande · Changé · « Formule Complète · avec Mobile Express · Paris 11e · Oberkampf PAR · Métropole (siège) 30 jours sur 30 79,00 € 20 % » ; ligne placée en tête du tableau ; QM158 (abonnements-formules.md l. 55 ; l. 58 (TVA : siège pour la formule, les comptes et les factures ; territoire de chaque établissement en plus))
- Y022 · Changé · « Mobile Express · Montreuil · Croix-de-Chavaux MTR · Métropole 30 jours sur 30 49,00 € 20 % » → « Établissement en plus · Mobile Express · Montreuil · Croix-de-Chavaux MTR · Métropole 30 jours sur 30 20,00 € 20 % » (5 pages)  
  règles : abonnements-formules.md l. 55 ; l. 58 (TVA : siège pour la formule, les comptes et les factures ; territoire de chaque établissement en plus) ; abonnements-formules.md l. 27, l. 29  
  bande · Changé · « Établissement en plus · Mobile Express · Montreuil · Croix-de-Chavaux MTR · Métropole 30 jours sur 30 20,00 € 20 % » (abonnements-formules.md l. 55 ; l. 58 (TVA : siège pour la formule, les comptes et les factures ; territoire de chaque établissement en plus) ; abonnements-formules.md l. 27, l. 29)
- Y023 · Changé · « Mobile Express · Vincennes · Château VIN · Métropole 30 jours sur 30 49,00 € 20 % » → « Établissement en plus · Mobile Express · Vincennes · Château VIN · Métropole 30 jours sur 30 20,00 € 20 % » (5 pages)  
  règles : abonnements-formules.md l. 55 ; l. 58 (TVA : siège pour la formule, les comptes et les factures ; territoire de chaque établissement en plus) ; abonnements-formules.md l. 27, l. 29  
  bande · Changé · « Établissement en plus · Mobile Express · Vincennes · Château VIN · Métropole 30 jours sur 30 20,00 € 20 % » (abonnements-formules.md l. 55 ; l. 58 (TVA : siège pour la formule, les comptes et les factures ; territoire de chaque établissement en plus) ; abonnements-formules.md l. 27, l. 29)
- Y024 · Changé · « Mobile Express · Créteil · Soleil CRS · Métropole 30 jours sur 30 49,00 € 20 % » → « Établissement en plus · Mobile Express · Créteil · Soleil CRS · Métropole 30 jours sur 30 20,00 € 20 % » (5 pages)  
  règles : abonnements-formules.md l. 55 ; l. 58 (TVA : siège pour la formule, les comptes et les factures ; territoire de chaque établissement en plus) ; abonnements-formules.md l. 27, l. 29  
  bande · Changé · « Établissement en plus · Mobile Express · Créteil · Soleil CRS · Métropole 30 jours sur 30 20,00 € 20 % » (abonnements-formules.md l. 55 ; l. 58 (TVA : siège pour la formule, les comptes et les factures ; territoire de chaque établissement en plus) ; abonnements-formules.md l. 27, l. 29)
- Y025 · Changé · « Mobile Express · Saint-Denis · Centre SDE · La Réunion 19 jours sur 30 31,03 € 8,5 % » → « Établissement en plus · Mobile Express · Saint-Denis · Centre SDE · La Réunion 19 jours sur 30 12,67 € 8,5 % » (5 pages)  
  règles : abonnements-formules.md l. 55 ; l. 58 (TVA : siège pour la formule, les comptes et les factures ; territoire de chaque établissement en plus) ; abonnements-formules.md l. 49  
  bande · Changé · « Établissement en plus · Mobile Express · Saint-Denis · Centre SDE · La Réunion 19 jours sur 30 12,67 € 8,5 % » (abonnements-formules.md l. 55 ; l. 58 (TVA : siège pour la formule, les comptes et les factures ; territoire de chaque établissement en plus) ; abonnements-formules.md l. 49)
- Y026 · Changé · « Mobile Express · Cayenne · Centre CAY · Guyane 29 jours sur 30 47,37 € Sans TVA » → « Établissement en plus · Mobile Express · Cayenne · Centre CAY · Guyane 29 jours sur 30 19,33 € Sans TVA » (5 pages)  
  règles : abonnements-formules.md l. 55 ; l. 58 (TVA : siège pour la formule, les comptes et les factures ; territoire de chaque établissement en plus) ; abonnements-formules.md l. 49  
  bande · Changé · « Établissement en plus · Mobile Express · Cayenne · Centre CAY · Guyane 29 jours sur 30 19,33 € Sans TVA » (abonnements-formules.md l. 55 ; l. 58 (TVA : siège pour la formule, les comptes et les factures ; territoire de chaque établissement en plus) ; abonnements-formules.md l. 49)
- Y027 · Changé · « Total HT prévu 274,40 € TVA 41,84 € Total TTC prévu 316,24 € » → « Total HT prévu 257,00 € TVA 46,08 € Total TTC prévu 303,08 € » ; les factures au-delà se comptent à la fin du mois : la facture du 01/12/2027 en a 14, 308,12 € TTC (5 pages)  
  règles : abonnements-formules.md l. 49, l. 58  
  bande · Changé · « Total HT prévu 257,00 € TVA 46,08 € Total TTC prévu 303,08 € » ; les factures au-delà se comptent à la fin du mois : la facture du 01/12/2027 en a 14, 308,12 € TTC (abonnements-formules.md l. 49, l. 58)
- Y028 · Changé · « Montant prévu 316,24 € TTC » → « Montant prévu 303,08 € TTC » (5 pages)  
  règles : abonnements-formules.md l. 53  
  bande · Changé · « Montant prévu 303,08 € TTC » (abonnements-formules.md l. 53)
- Y029 · Ajout · sous le prix, la ligne « Vos factures ce mois-ci : 187 sur 200 au 25/11/2027 » et sa barre (93 %), barre à l’orange ; en haut de la page, le bandeau d’attention « Vous avez fait 187 factures sur les 200 de votre forfait ce mois-ci. Au-delà, chaque facture coûte 0,30 € HT, comptée à la fin du mois ; rien ne s’arrête. » (alerte à 80 %) (4 pages)  
  règles : abonnements-formules.md l. 31, l. 32, l. 33 ; QM155, QM172  
  bande · Ajout · sous le prix, la ligne « Vos factures ce mois-ci : 187 sur 200 au 25/11/2027 » et sa barre (93 %), barre à l’orange ; en haut de la page, le bandeau d’attention « Vous avez fait 187 factures sur les 200 de votre forfait ce mois-ci. Au-delà, chaque facture coûte 0,30 € HT, comptée à la fin du mois ; rien ne s’arrête. » (alerte à 80 %) (abonnements-formules.md l. 31, l. 32, l. 33 ; QM155, QM172)
- Y030 · Ajout · sous le prix, la ligne « Vos factures ce mois-ci : 121 sur 200 au 16/11/2027 » et sa barre (60 %) (1 page)  
  règles : abonnements-formules.md l. 31, l. 32, l. 33 ; QM155, QM172  
  bande · Ajout · sous le prix, la ligne « Vos factures ce mois-ci : 121 sur 200 au 16/11/2027 » et sa barre (60 %) (abonnements-formules.md l. 31, l. 32, l. 33 ; QM155, QM172)
- Y031 · Ajout · « Changer votre formule et vos options » et « Passer à l’année : 15 % de moins » ne se montrent pas, comme « Résilier l’abonnement » sur ce poste : la phrase « L’abonnement ne se gère pas depuis un poste reconnu. » les couvre (2 pages)  
  règles : abonnements-formules.md l. 34 ; abonnements.md l. 73 ; QM178  
  bande · Ajout · « Changer votre formule et vos options » et « Passer à l’année : 15 % de moins » ne se montrent pas, comme « Résilier l’abonnement » sur ce poste : la phrase « L’abonnement ne se gère pas depuis un poste reconnu. » les couvre (abonnements-formules.md l. 34 ; abonnements.md l. 73 ; QM178)
- Y032 · Ajout · aucun bouton : l’administrateur lit la formule, les options et le compteur de factures, sans « Changer votre formule et vos options » ni « Passer à l’année » (3 pages)  
  règles : abonnements.md l. 47 ; abonnements-formules.md l. 34 ; QM178  
  bande · Ajout · aucun bouton : l’administrateur lit la formule, les options et le compteur de factures, sans « Changer votre formule et vos options » ni « Passer à l’année » (abonnements.md l. 47 ; abonnements-formules.md l. 34 ; QM178)
- Y033 · Changé · « 49,00 € HT par établissement ouvert et par mois, tout compris, au jour près. Prix fictif Vous ne payez que les jours où chaque établissement est ouvert. » → « 84,00 € HT par mois : la Complète, 79,00 € HT, avec 1 établissement, 3 comptes et 20 factures compris ; votre option : 1 compte en plus. » ; l’étiquette Prix fictif part avec la phrase (6 pages)  
  règles : abonnements-formules.md l. 21, l. 25, l. 27, l. 28, l. 29, l. 30 ; l. 46 (Q24.1 close)  
  bande · Changé · « 84,00 € HT par mois : la Complète, 79,00 € HT, avec 1 établissement, 3 comptes et 20 factures compris ; votre option : 1 compte en plus. » ; l’étiquette Prix fictif part avec la phrase (abonnements-formules.md l. 21, l. 25, l. 27, l. 28, l. 29, l. 30 ; l. 46 (Q24.1 close))
- Y034 · Changé · « Atelier Morel · Grands Champs ATM · Métropole 0 jour · résiliée le 30/11/2027 — 20 % » → « Formule Complète · avec Atelier Morel · Grands Champs ATM · Métropole (siège) 0 jour · résiliée le 30/11/2027 — 20 % » (4 pages)  
  règles : abonnements-formules.md l. 55 ; l. 58 (TVA : siège pour la formule, les comptes et les factures ; territoire de chaque établissement en plus)  
  bande · Changé · « Formule Complète · avec Atelier Morel · Grands Champs ATM · Métropole (siège) 0 jour · résiliée le 30/11/2027 — 20 % » (abonnements-formules.md l. 55 ; l. 58 (TVA : siège pour la formule, les comptes et les factures ; territoire de chaque établissement en plus))
- Y035 · Ajout · sous la formule, la ligne « Comptes en plus · 4 comptes, dont 3 compris · 0 jour · — · 20 % » (6 pages)  
  règles : abonnements-formules.md l. 27, l. 30 ; l. 49, l. 55  
  bande · Ajout · sous la formule, la ligne « Comptes en plus · 4 comptes, dont 3 compris · 0 jour · — · 20 % » (abonnements-formules.md l. 27, l. 30 ; l. 49, l. 55)
- Y036 · Changé · « Atelier Morel · Grands Champs ATM · Métropole 0 jour · société suspendue — 20 % » → « Formule Complète · avec Atelier Morel · Grands Champs ATM · Métropole (siège) 0 jour · société suspendue — 20 % » (2 pages)  
  règles : abonnements-formules.md l. 55 ; l. 58 (TVA : siège pour la formule, les comptes et les factures ; territoire de chaque établissement en plus)  
  bande · Changé · « Formule Complète · avec Atelier Morel · Grands Champs ATM · Métropole (siège) 0 jour · société suspendue — 20 % » (abonnements-formules.md l. 55 ; l. 58 (TVA : siège pour la formule, les comptes et les factures ; territoire de chaque établissement en plus))
- Y037 · Changé · « 143,08 € TTC restent dus depuis le 15/10/2027 » → « 245,28 € TTC restent dus depuis le 15/10/2027 » ; H3M8WQ5R2NXV7D4P-000009 et -000010, 100,80 € TTC chacune ; -000011, du 01 au 13/11/2027, 43,68 € TTC (1 page)  
  règles : abonnements-formules.md l. 53  
  bande · Changé · « 245,28 € TTC restent dus depuis le 15/10/2027 » ; H3M8WQ5R2NXV7D4P-000009 et -000010, 100,80 € TTC chacune ; -000011, du 01 au 13/11/2027, 43,68 € TTC (abonnements-formules.md l. 53)
- Y038 · Changé · « Un seul prix, sans limite : caisses, comptes, documents, plateforme agréée et export au départ. » → « Formule Étendue · chaque mois · tout de l’Essentielle, plus la TVA en temps réel, les charges, les chiffres clés et la trésorerie ; l’espace du cabinet est dans chaque formule. » (4 pages)  
  règles : abonnements-formules.md l. 21, l. 24, l. 39 ; l. 50 (QM165)  
  bande · Changé · « Formule Étendue · chaque mois · tout de l’Essentielle, plus la TVA en temps réel, les charges, les chiffres clés et la trésorerie ; l’espace du cabinet est dans chaque formule. » (abonnements-formules.md l. 21, l. 24, l. 39 ; l. 50 (QM165))
- Y039 · Changé · « 49,00 € HT par établissement ouvert et par mois, tout compris, au jour près. Prix fictif Vous ne payez que les jours où chaque établissement est ouvert. » → « 86,00 € HT par mois : l’Étendue, 45,00 € HT, avec 1 établissement, 3 comptes et 20 factures compris ; vos options : 1 établissement, 3 comptes et 30 factures en plus. Un établissement en plus se compte au jour près, les jours où il est ouvert. » ; l’étiquette Prix fictif part avec la phrase (2 pages)  
  règles : abonnements-formules.md l. 21, l. 25, l. 27, l. 28, l. 29, l. 30 ; l. 46 (Q24.1 close) ; abonnements-formules.md l. 50  
  bande · Changé · « 86,00 € HT par mois : l’Étendue, 45,00 € HT, avec 1 établissement, 3 comptes et 20 factures compris ; vos options : 1 établissement, 3 comptes et 30 factures en plus. Un établissement en plus se compte au jour près, les jours où il est ouvert. » ; l’étiquette Prix fictif part avec la phrase (abonnements-formules.md l. 21, l. 25, l. 27, l. 28, l. 29, l. 30 ; l. 46 (Q24.1 close) ; abonnements-formules.md l. 50)
- Y040 · Changé · « Cabinet Exemple · Lyon 2e (siège) CAB · Métropole 31 jours sur 31 49,00 € 20 % » → « Formule Étendue · avec Cabinet Exemple · Lyon 2e (siège) CAB · Métropole 31 jours sur 31 45,00 € 20 % » (2 pages)  
  règles : abonnements-formules.md l. 55 ; l. 58 (TVA : siège pour la formule, les comptes et les factures ; territoire de chaque établissement en plus)  
  bande · Changé · « Formule Étendue · avec Cabinet Exemple · Lyon 2e (siège) CAB · Métropole 31 jours sur 31 45,00 € 20 % » (abonnements-formules.md l. 55 ; l. 58 (TVA : siège pour la formule, les comptes et les factures ; territoire de chaque établissement en plus))
- Y041 · Changé · « Cabinet Exemple · Lyon 7e LY7 · Métropole 31 jours sur 31 49,00 € 20 % » → « Établissement en plus · Cabinet Exemple · Lyon 7e LY7 · Métropole 31 jours sur 31 20,00 € 20 % » (2 pages)  
  règles : abonnements-formules.md l. 55 ; l. 58 (TVA : siège pour la formule, les comptes et les factures ; territoire de chaque établissement en plus)  
  bande · Changé · « Établissement en plus · Cabinet Exemple · Lyon 7e LY7 · Métropole 31 jours sur 31 20,00 € 20 % » (abonnements-formules.md l. 55 ; l. 58 (TVA : siège pour la formule, les comptes et les factures ; territoire de chaque établissement en plus))
- Y042 · Ajout · sous les établissements, deux lignes : « Comptes en plus · 6 comptes, dont 3 compris · 3 × 5,00 € · 15,00 € · 20 % » et « Factures en plus · 50 par mois, dont 20 comprises · 3 × 2,00 € · 6,00 € · 20 % » (2 pages)  
  règles : abonnements-formules.md l. 27, l. 30 ; l. 50 (QM165), abonnements-formules.md l. 55  
  bande · Ajout · sous les établissements, deux lignes : « Comptes en plus · 6 comptes, dont 3 compris · 3 × 5,00 € · 15,00 € · 20 % » et « Factures en plus · 50 par mois, dont 20 comprises · 3 × 2,00 € · 6,00 € · 20 % » (abonnements-formules.md l. 27, l. 30 ; l. 50 (QM165), abonnements-formules.md l. 55)
- Y043 · Changé · « Total HT prévu 98,00 € TVA 19,60 € Total TTC prévu 117,60 € » → « Total HT prévu 86,00 € TVA 17,20 € Total TTC prévu 103,20 € » (2 pages)  
  règles : abonnements-formules.md l. 58  
  bande · Changé · « Total HT prévu 86,00 € TVA 17,20 € Total TTC prévu 103,20 € » (abonnements-formules.md l. 58)
- Y044 · Changé · « Montant prévu 117,60 € TTC » → « Montant prévu 103,20 € TTC » (2 pages)  
  règles : abonnements-formules.md l. 53  
  bande · Changé · « Montant prévu 103,20 € TTC » (abonnements-formules.md l. 53)
- Y045 · Ajout · sous le prix, la ligne « Vos factures ce mois-ci : 4 sur 50 au 03/12/2027 » et sa barre (8 %) (2 pages)  
  règles : abonnements-formules.md l. 31, l. 32, l. 33 ; QM155, QM172  
  bande · Ajout · sous le prix, la ligne « Vos factures ce mois-ci : 4 sur 50 au 03/12/2027 » et sa barre (8 %) (abonnements-formules.md l. 31, l. 32, l. 33 ; QM155, QM172)
- Y046 · Changé · « 49,00 € HT par établissement ouvert et par mois, tout compris, au jour près. Prix fictif Vous ne payez que les jours où chaque établissement est ouvert. » → « 66,00 € HT par mois : l’Étendue, 45,00 € HT, avec 3 comptes et 20 factures compris ; vos options : 3 comptes et 30 factures en plus. » ; l’étiquette Prix fictif part avec la phrase (2 pages)  
  règles : abonnements-formules.md l. 21, l. 25, l. 27, l. 28, l. 29, l. 30 ; l. 46 (Q24.1 close) ; abonnements-formules.md l. 50  
  bande · Changé · « 66,00 € HT par mois : l’Étendue, 45,00 € HT, avec 3 comptes et 20 factures compris ; vos options : 3 comptes et 30 factures en plus. » ; l’étiquette Prix fictif part avec la phrase (abonnements-formules.md l. 21, l. 25, l. 27, l. 28, l. 29, l. 30 ; l. 46 (Q24.1 close) ; abonnements-formules.md l. 50)
- Y047 · Changé · « Aucun établissement du cabinet n’est ouvert : tant que le cabinet a au moins un lien actif avec un client (6 liens actifs), il compte une ligne » → « Aucun établissement du cabinet n’est ouvert : tant que le cabinet a au moins un lien actif avec un client (6 liens actifs), il paie sa formule, son établissement compris s’appelant » ; le nom de ligne entre guillemets, Espace du cabinet, reste (2 pages)  
  règles : abonnements-formules.md l. 50 (QM165)  
  bande · Changé · « Aucun établissement du cabinet n’est ouvert : tant que le cabinet a au moins un lien actif avec un client (6 liens actifs), il paie sa formule, son établissement compris s’appelant » ; le nom de ligne entre guillemets, Espace du cabinet, reste (abonnements-formules.md l. 50 (QM165))
- Y048 · Changé · « au prix d’un établissement. Ligne Jours comptés HT prévu Taux » → « , sans établissement en plus. Ligne Jours ou nombre HT prévu Taux » (2 pages)  
  règles : abonnements-formules.md l. 50 ; l. 55  
  bande · Changé · « , sans établissement en plus. Ligne Jours ou nombre HT prévu Taux » (abonnements-formules.md l. 50 ; l. 55)
- Y049 · Changé · « Espace du cabinet — · Métropole (siège) 31 jours sur 31 49,00 € 20 % » → « Formule Étendue · Espace du cabinet — · Métropole (siège) 31 jours sur 31 45,00 € 20 % » (2 pages)  
  règles : abonnements-formules.md l. 50, l. 55, l. 58  
  bande · Changé · « Formule Étendue · Espace du cabinet — · Métropole (siège) 31 jours sur 31 45,00 € 20 % » (abonnements-formules.md l. 50, l. 55, l. 58)
- Y050 · Ajout · sous la formule, deux lignes : « Comptes en plus · 6 comptes, dont 3 compris · 3 × 5,00 € · 15,00 € · 20 % » et « Factures en plus · 50 par mois, dont 20 comprises · 3 × 2,00 € · 6,00 € · 20 % » (2 pages)  
  règles : abonnements-formules.md l. 27, l. 30 ; l. 50 (QM165), abonnements-formules.md l. 55  
  bande · Ajout · sous la formule, deux lignes : « Comptes en plus · 6 comptes, dont 3 compris · 3 × 5,00 € · 15,00 € · 20 % » et « Factures en plus · 50 par mois, dont 20 comprises · 3 × 2,00 € · 6,00 € · 20 % » (abonnements-formules.md l. 27, l. 30 ; l. 50 (QM165), abonnements-formules.md l. 55)
- Y051 · Changé · « Total HT prévu 49,00 € TVA 9,80 € Total TTC prévu 58,80 € » → « Total HT prévu 66,00 € TVA 13,20 € Total TTC prévu 79,20 € » (2 pages)  
  règles : abonnements-formules.md l. 58  
  bande · Changé · « Total HT prévu 66,00 € TVA 13,20 € Total TTC prévu 79,20 € » (abonnements-formules.md l. 58)
- Y052 · Changé · « Montant prévu 58,80 € TTC » → « Montant prévu 79,20 € TTC » (2 pages)  
  règles : abonnements-formules.md l. 53  
  bande · Changé · « Montant prévu 79,20 € TTC » (abonnements-formules.md l. 53)
- Y053 · Ajout · sous le prix, la ligne « Vos factures ce mois-ci : 0 sur 50 au 03/12/2027 » et sa barre (0 %) : le cabinet n’émet aucune facture sans établissement ouvert (2 pages)  
  règles : abonnements-formules.md l. 31, l. 32, l. 33 ; QM155, QM172  
  bande · Ajout · sous le prix, la ligne « Vos factures ce mois-ci : 0 sur 50 au 03/12/2027 » et sa barre (0 %) : le cabinet n’émet aucune facture sans établissement ouvert (abonnements-formules.md l. 31, l. 32, l. 33 ; QM155, QM172)
- Y054 · Ajout · nouvel écran : page « Abonnement » de SARL Hôtel des Tilleuls, payée à l’année, le 03/12/2027, après la hausse à 40 factures du jour ; état « rempli » (1 page)  
  règles : abonnements-formules.md l. 39, l. 40, l. 41 ; l. 54, l. 57, l. 60, l. 61 ; QM166, QM168  
  bande · Ajout · nouvel écran : page « Abonnement » de SARL Hôtel des Tilleuls, payée à l’année, le 03/12/2027, après la hausse à 40 factures du jour ; état « rempli » (abonnements-formules.md l. 39, l. 40, l. 41 ; l. 54, l. 57, l. 60, l. 61 ; QM166, QM168)
- Y055 · Ajout · la page de départ prise après son changement du lot AB1 ; tout ce qui est de Mobile Express devient Hôtel des Tilleuls (1 page)  
  règles : abonnements-formules.md l. 39  
  bande · Ajout · la page de départ prise après son changement du lot AB1 ; tout ce qui est de Mobile Express devient Hôtel des Tilleuls (abonnements-formules.md l. 39)
- Y056 · Ajout · le tableau « Votre année » remplace « Ce mois-ci » : la formule pour l’année payée, et la ligne de la hausse du 03/12/2027 (1 page)  
  règles : abonnements-formules.md l. 54, l. 55 ; l. 41  
  bande · Ajout · le tableau « Votre année » remplace « Ce mois-ci » : la formule pour l’année payée, et la ligne de la hausse du 03/12/2027 (abonnements-formules.md l. 54, l. 55 ; l. 41)
- Y057 · Ajout · « Passer à l’année : 15 % de moins » devient « Revenir au paiement chaque mois » (ouvre N24.13-revenir-au-mois-fenetre) (1 page)  
  règles : abonnements-formules.md l. 40  
  bande · Ajout · « Passer à l’année : 15 % de moins » devient « Revenir au paiement chaque mois » (ouvre N24.13-revenir-au-mois-fenetre) (abonnements-formules.md l. 40)
- Y058 · Ajout · nouvel écran : page « Abonnement » de SARL Hôtel des Tilleuls le 24/11/2027 (état illustratif), avant la hausse : 16 factures sur 20 ; état « alerte à 80 % » (1 page)  
  règles : abonnements-formules.md l. 31, l. 33 ; QM172  
  bande · Ajout · nouvel écran : page « Abonnement » de SARL Hôtel des Tilleuls le 24/11/2027 (état illustratif), avant la hausse : 16 factures sur 20 ; état « alerte à 80 % » (abonnements-formules.md l. 31, l. 33 ; QM172)
- Y059 · Ajout · bandeau d’attention en haut de la page, barre du compteur à l’orange dès 80 % (1 page)  
  règles : abonnements-formules.md l. 33  
  bande · Ajout · bandeau d’attention en haut de la page, barre du compteur à l’orange dès 80 % (abonnements-formules.md l. 33)
- Y060 · Ajout · « Prendre plus de factures » ouvre N24.10-prendre-plus-de-factures-a-l-annee (1 page)  
  règles : abonnements-formules.md l. 41  
  bande · Ajout · « Prendre plus de factures » ouvre N24.10-prendre-plus-de-factures-a-l-annee (abonnements-formules.md l. 41)
- Y061 · Ajout · nouvel écran : page « Abonnement » de SARL Hôtel des Tilleuls le 30/11/2027 (état illustratif) : 27 factures sur 20, 7 au-delà ; état « au-delà du nombre choisi » (1 page)  
  règles : abonnements-formules.md l. 31, l. 33 ; l. 53 ; QM169, QM172  
  bande · Ajout · nouvel écran : page « Abonnement » de SARL Hôtel des Tilleuls le 30/11/2027 (état illustratif) : 27 factures sur 20, 7 au-delà ; état « au-delà du nombre choisi » (abonnements-formules.md l. 31, l. 33 ; l. 53 ; QM169, QM172)
- Y062 · Ajout · bandeau d’information, sans couleur d’erreur : rien n’est bloqué (1 page)  
  règles : abonnements-formules.md l. 31, l. 33  
  bande · Ajout · bandeau d’information, sans couleur d’erreur : rien n’est bloqué (abonnements-formules.md l. 31, l. 33)
- Y063 · Ajout · nouvel écran : page « Abonnement » de SAS Mobile Express le 03/12/2027, après une baisse de 200 à 150 factures par mois enregistrée ce jour ; état « baisse à venir » (1 page)  
  règles : abonnements-formules.md l. 34, l. 35 ; l. 56 ; QM162  
  bande · Ajout · nouvel écran : page « Abonnement » de SAS Mobile Express le 03/12/2027, après une baisse de 200 à 150 factures par mois enregistrée ce jour ; état « baisse à venir » (abonnements-formules.md l. 34, l. 35 ; l. 56 ; QM162)
- Y064 · Ajout · bandeau d’information sous l’en-tête ; le mois en cours garde 200 factures (1 page)  
  règles : abonnements-formules.md l. 34 ; QM162  
  bande · Ajout · bandeau d’information sous l’en-tête ; le mois en cours garde 200 factures (abonnements-formules.md l. 34 ; QM162)
- Y065 · Ajout · nouvel écran : page « Abonnement » de SARL Hôtel des Tilleuls le 07/01/2028 (état illustratif), trente jours avant le renouvellement ; état « renouvellement annoncé » (1 page)  
  règles : abonnements-formules.md l. 40 ; QM167 ; C. com., L. 441-1  
  bande · Ajout · nouvel écran : page « Abonnement » de SARL Hôtel des Tilleuls le 07/01/2028 (état illustratif), trente jours avant le renouvellement ; état « renouvellement annoncé » (abonnements-formules.md l. 40 ; QM167 ; C. com., L. 441-1)
- Y066 · Ajout · nouvel écran : fenêtre « Changer votre formule et vos options » de SAS Mobile Express, baisse de 200 à 150 factures par mois ; état « rempli » (1 page)  
  règles : abonnements-formules.md l. 21, l. 26, l. 27, l. 34, l. 35 ; abonnements.md l. 73 ; QM162, QM178  
  bande · Ajout · nouvel écran : fenêtre « Changer votre formule et vos options » de SAS Mobile Express, baisse de 200 à 150 factures par mois ; état « rempli » (abonnements-formules.md l. 21, l. 26, l. 27, l. 34, l. 35 ; abonnements.md l. 73 ; QM162, QM178)
- Y067 · Ajout · jeton unique du geste, journal d’audit et e-mail EM24.15 aux comptes qui lisent l’abonnement (1 page)  
  règles : abonnements-formules.md l. 34 ; demandes-repetees.md ; QM178  
  bande · Ajout · jeton unique du geste, journal d’audit et e-mail EM24.15 aux comptes qui lisent l’abonnement (abonnements-formules.md l. 34 ; demandes-repetees.md ; QM178)
- Y068 · Ajout · ce que chaque formule ajoute se lit comme sur SP8, la ligne de la déclaration de TVA vraie de chaque formule : dans l’Étendue, « Votre déclaration de TVA (CA3) : ses lignes préparées, déposée par vous » ; dans la Complète, au groupe « Votre comptable », « Votre déclaration de TVA déposée par votre cabinet, après votre accord » (2 pages)  
  règles : abonnements-formules.md l. 24, l. 25, l. 42 ; QM175, QM181  
  bande · Ajout · ce que chaque formule ajoute se lit comme sur SP8, la ligne de la déclaration de TVA vraie de chaque formule : dans l’Étendue, « Votre déclaration de TVA (CA3) : ses lignes préparées, déposée par vous » ; dans la Complète, au groupe « Votre comptable », « Votre déclaration de TVA déposée par votre cabinet, après votre accord » (abonnements-formules.md l. 24, l. 25, l. 42 ; QM175, QM181)
- Y069 · Ajout · nouvel écran : même fenêtre, l’Étendue choisie : ce que SAS Mobile Express perd de la Complète ; état « avertissement » (1 page)  
  règles : abonnements-formules.md l. 24, l. 25, l. 35 ; l. 51 ; comptabilite.md l. 110 ; QM156, QM163, QM175  
  bande · Ajout · nouvel écran : même fenêtre, l’Étendue choisie : ce que SAS Mobile Express perd de la Complète ; état « avertissement » (abonnements-formules.md l. 24, l. 25, l. 35 ; l. 51 ; comptabilite.md l. 110 ; QM156, QM163, QM175)
- Y070 · Ajout · l’avertissement s’écrit dans la fenêtre, au-dessus du code, en couleur d’attention (1 page)  
  règles : abonnements-formules.md l. 35 ; QM163  
  bande · Ajout · l’avertissement s’écrit dans la fenêtre, au-dessus du code, en couleur d’attention (abonnements-formules.md l. 35 ; QM163)
- Y071 · Ajout · nouvel écran : refus de « Changer votre formule et vos options » depuis un poste reconnu ; état « refus » (1 page)  
  règles : abonnements.md l. 73 ; QM178  
  bande · Ajout · nouvel écran : refus de « Changer votre formule et vos options » depuis un poste reconnu ; état « refus » (abonnements.md l. 73 ; QM178)
- Y072 · Ajout · nouvel écran : fenêtre « Changer votre formule et vos options » de SARL Hôtel des Tilleuls, payée à l’année : de 20 à 40 factures par mois ; état « hausse en cours d’année » (1 page)  
  règles : abonnements-formules.md l. 41 ; l. 54, l. 57 ; QM168, QM176  
  bande · Ajout · nouvel écran : fenêtre « Changer votre formule et vos options » de SARL Hôtel des Tilleuls, payée à l’année : de 20 à 40 factures par mois ; état « hausse en cours d’année » (abonnements-formules.md l. 41 ; l. 54, l. 57 ; QM168, QM176)
- Y073 · Ajout · nouvel écran : fenêtre « Passer à l’année » de SAS Mobile Express ; état « rempli » (1 page)  
  règles : abonnements-formules.md l. 39, l. 40 ; l. 54, l. 57, l. 60 ; QM166  
  bande · Ajout · nouvel écran : fenêtre « Passer à l’année » de SAS Mobile Express ; état « rempli » (abonnements-formules.md l. 39, l. 40 ; l. 54, l. 57, l. 60 ; QM166)
- Y074 · Ajout · nouvel écran : fenêtre « Revenir au paiement chaque mois » de SARL Hôtel des Tilleuls ; état « rempli » (1 page)  
  règles : abonnements-formules.md l. 40 ; l. 49, l. 53 ; QM166  
  bande · Ajout · nouvel écran : fenêtre « Revenir au paiement chaque mois » de SARL Hôtel des Tilleuls ; état « rempli » (abonnements-formules.md l. 40 ; l. 49, l. 53 ; QM166)
- Y075 · Ajout · nouvel écran : fenêtre « Résilier l’abonnement » de SARL Hôtel des Tilleuls, payée à l’année ; état « rempli » (1 page)  
  règles : abonnements-formules.md l. 60, l. 61 ; QM179 ; C. civ., 1103  
  bande · Ajout · nouvel écran : fenêtre « Résilier l’abonnement » de SARL Hôtel des Tilleuls, payée à l’année ; état « rempli » (abonnements-formules.md l. 60, l. 61 ; QM179 ; C. civ., 1103)
- Y076 · Ajout · pas de choix de date : à l’année, la seule date est la fin de l’année payée (1 page)  
  règles : abonnements-formules.md l. 61  
  bande · Ajout · pas de choix de date : à l’année, la seule date est la fin de l’année payée (abonnements-formules.md l. 61)
- Y077 · Ajout · aucun texte ne change ; la palette de la passe C seule (etude-v/passe-c/palette_c.py essai sur la page, puis sa ligne de bande ligne_de() à la fin) ; texte relu le 19/12/2026 avec les quatre formules : refus seul, sans formule ni montant (3 pages)  
  règles : décision de l’éditeur du 19/12/2026 (etude-v/passe-c/mesure/abonnements-exclus.txt) ; ecrans.md (palette)  
  bande · Ajout · aucun texte ne change ; la palette de la passe C seule (etude-v/passe-c/palette_c.py essai sur la page, puis sa ligne de bande ligne_de() à la fin) ; texte relu le 19/12/2026 avec les quatre formules : refus seul, sans formule ni montant (décision de l’éditeur du 19/12/2026 (etude-v/passe-c/mesure/abonnements-exclus.txt) ; ecrans.md (palette))
- Y078 · Ajout · aucun texte ne change ; la palette de la passe C seule (etude-v/passe-c/palette_c.py essai sur la page, puis sa ligne de bande ligne_de() à la fin) ; texte relu le 19/12/2026 avec les quatre formules : menu de la société et entrée « Abonnement », sans prix (1 page)  
  règles : décision de l’éditeur du 19/12/2026 (etude-v/passe-c/mesure/abonnements-exclus.txt) ; ecrans.md (palette)  
  bande · Ajout · aucun texte ne change ; la palette de la passe C seule (etude-v/passe-c/palette_c.py essai sur la page, puis sa ligne de bande ligne_de() à la fin) ; texte relu le 19/12/2026 avec les quatre formules : menu de la société et entrée « Abonnement », sans prix (décision de l’éditeur du 19/12/2026 (etude-v/passe-c/mesure/abonnements-exclus.txt) ; ecrans.md (palette))
- Y079 · Changé · « Comment voulez-vous payer ? Prix fictif Prélèvement SEPA » → « Comment voulez-vous payer ? Prélèvement SEPA » (3 pages)  
  règles : abonnements-formules.md l. 46  
  bande · Changé · « Comment voulez-vous payer ? Prélèvement SEPA » (abonnements-formules.md l. 46)
- Y080 · Changé · « 235,20 € TTC à régler » → « 270,00 € TTC à régler » (2 pages)  
  règles : abonnements-formules.md l. 53  
  bande · Changé · « 270,00 € TTC à régler » (abonnements-formules.md l. 53)
- Y081 · Changé · « Virez 235,20 € à l’éditeur » → « Virez 270,00 € à l’éditeur » (1 page)  
  règles : abonnements-formules.md l. 53  
  bande · Changé · « Virez 270,00 € à l’éditeur » (abonnements-formules.md l. 53)
- Y082 · Ajout · dans la fenêtre, sous le choix de la date : « Payé chaque mois : votre dernière facture, le 1er du mois suivant, compte vos jours jusqu’à la fin et les factures au-delà de ce mois. » ; à l’année, la fenêtre est N24.4-resilier-a-l-annee (1 page)  
  règles : abonnements-formules.md l. 39 ; l. 53, l. 61 ; abonnements.md l. 87  
  bande · Ajout · dans la fenêtre, sous le choix de la date : « Payé chaque mois : votre dernière facture, le 1er du mois suivant, compte vos jours jusqu’à la fin et les factures au-delà de ce mois. » ; à l’année, la fenêtre est N24.4-resilier-a-l-annee (abonnements-formules.md l. 39 ; l. 53, l. 61 ; abonnements.md l. 87)
- Y083 · Changé · « Votre abonnement reprend aujourd’hui : vos établissements ouverts sont comptés dès ce jour. » → « Votre abonnement reprend aujourd’hui dans la formule Complète, avec 1 compte en plus et 20 factures par mois, payé chaque mois : il se compte dès ce jour. Vous pourrez ensuite changer votre formule et vos options. » (1 page)  
  règles : abonnements-formules.md l. 63 (QM180)  
  bande · Changé · « Votre abonnement reprend aujourd’hui dans la formule Complète, avec 1 compte en plus et 20 factures par mois, payé chaque mois : il se compte dès ce jour. Vous pourrez ensuite changer votre formule et vos options. » (abonnements-formules.md l. 63 (QM180))
- Y084 · Changé · « traite votre paiement de 235,20 €. » → « traite votre paiement de 270,00 €. » (1 page)  
  règles : abonnements-formules.md l. 53  
  bande · Changé · « traite votre paiement de 270,00 €. » (abonnements-formules.md l. 53)
- Y085 · Changé · « Reste dû : 235,20 € TTC » → « Reste dû : 270,00 € TTC » (3 pages)  
  règles : abonnements-formules.md l. 53  
  bande · Changé · « Reste dû : 270,00 € TTC » (abonnements-formules.md l. 53)
- Y086 · Changé · « 01/12/2027 274,40 € 316,24 € TTC » → « 01/12/2027 261,20 € 308,12 € TTC » ; ligne de la facture de novembre (3 pages)  
  règles : abonnements-formules.md l. 53, l. 55  
  bande · Changé · « 01/12/2027 261,20 € 308,12 € TTC » ; ligne de la facture de novembre (abonnements-formules.md l. 53, l. 55)
- Y087 · Changé · « 22/11/2027 −49,00 € −58,80 € TTC » → « 22/11/2027 −20,00 € −24,00 € TTC » ; ligne de l’avoir : Créteil comptée deux fois en octobre, 20,00 € HT, prix d’un établissement en plus (3 pages)  
  règles : abonnements-formules.md l. 55 ; paiements-et-avoirs.md  
  bande · Changé · « 22/11/2027 −20,00 € −24,00 € TTC » ; ligne de l’avoir : Créteil comptée deux fois en octobre, 20,00 € HT, prix d’un établissement en plus (abonnements-formules.md l. 55 ; paiements-et-avoirs.md)
- Y088 · Changé · « reste dû 235,20 € » → « reste dû 270,00 € » ; ligne de la facture d’octobre (245,00 € HT, 294,00 € TTC, inchangée) (3 pages)  
  règles : abonnements-formules.md l. 53  
  bande · Changé · « reste dû 270,00 € » ; ligne de la facture d’octobre (245,00 € HT, 294,00 € TTC, inchangée) (abonnements-formules.md l. 53)
- Y089 · Changé · « Établissement Période Jours comptés Prix mensuel HT Montant HT Taux ou mention » → « Ligne Période Jours ou nombre Prix HT Montant HT Taux ou mention » (1 page)  
  règles : abonnements-formules.md l. 55  
  bande · Changé · « Ligne Période Jours ou nombre Prix HT Montant HT Taux ou mention » (abonnements-formules.md l. 55)
- Y090 · Changé · « Mobile Express · Paris 11e · Oberkampf PAR · Métropole du 01/11 au 30/11/2027 30 sur 30 49,00 € 49,00 € 20 % » → « Formule Complète · avec Mobile Express · Paris 11e · Oberkampf PAR · Métropole (siège) du 01/11 au 30/11/2027 30 sur 30 79,00 € 79,00 € 20 % » ; ligne placée en tête (1 page)  
  règles : abonnements-formules.md l. 55 ; l. 58 (TVA : siège pour la formule, les comptes et les factures ; territoire de chaque établissement en plus)  
  bande · Changé · « Formule Complète · avec Mobile Express · Paris 11e · Oberkampf PAR · Métropole (siège) du 01/11 au 30/11/2027 30 sur 30 79,00 € 79,00 € 20 % » ; ligne placée en tête (abonnements-formules.md l. 55 ; l. 58 (TVA : siège pour la formule, les comptes et les factures ; territoire de chaque établissement en plus))
- Y091 · Changé · « Mobile Express · Montreuil · Croix-de-Chavaux MTR · Métropole du 01/11 au 30/11/2027 30 sur 30 49,00 € 49,00 € 20 % » → « Établissement en plus · Mobile Express · Montreuil · Croix-de-Chavaux MTR · Métropole du 01/11 au 30/11/2027 30 sur 30 20,00 € 20,00 € 20 % » (1 page)  
  règles : abonnements-formules.md l. 55 ; l. 58 (TVA : siège pour la formule, les comptes et les factures ; territoire de chaque établissement en plus)  
  bande · Changé · « Établissement en plus · Mobile Express · Montreuil · Croix-de-Chavaux MTR · Métropole du 01/11 au 30/11/2027 30 sur 30 20,00 € 20,00 € 20 % » (abonnements-formules.md l. 55 ; l. 58 (TVA : siège pour la formule, les comptes et les factures ; territoire de chaque établissement en plus))
- Y092 · Changé · « Mobile Express · Vincennes · Château VIN · Métropole du 01/11 au 30/11/2027 30 sur 30 49,00 € 49,00 € 20 % » → « Établissement en plus · Mobile Express · Vincennes · Château VIN · Métropole du 01/11 au 30/11/2027 30 sur 30 20,00 € 20,00 € 20 % » (1 page)  
  règles : abonnements-formules.md l. 55 ; l. 58 (TVA : siège pour la formule, les comptes et les factures ; territoire de chaque établissement en plus)  
  bande · Changé · « Établissement en plus · Mobile Express · Vincennes · Château VIN · Métropole du 01/11 au 30/11/2027 30 sur 30 20,00 € 20,00 € 20 % » (abonnements-formules.md l. 55 ; l. 58 (TVA : siège pour la formule, les comptes et les factures ; territoire de chaque établissement en plus))
- Y093 · Changé · « Mobile Express · Créteil · Soleil CRS · Métropole du 01/11 au 30/11/2027 30 sur 30 49,00 € 49,00 € 20 % » → « Établissement en plus · Mobile Express · Créteil · Soleil CRS · Métropole du 01/11 au 30/11/2027 30 sur 30 20,00 € 20,00 € 20 % » (1 page)  
  règles : abonnements-formules.md l. 55 ; l. 58 (TVA : siège pour la formule, les comptes et les factures ; territoire de chaque établissement en plus)  
  bande · Changé · « Établissement en plus · Mobile Express · Créteil · Soleil CRS · Métropole du 01/11 au 30/11/2027 30 sur 30 20,00 € 20,00 € 20 % » (abonnements-formules.md l. 55 ; l. 58 (TVA : siège pour la formule, les comptes et les factures ; territoire de chaque établissement en plus))
- Y094 · Changé · « Mobile Express · Saint-Denis · Centre SDE · La Réunion du 12/11 au 30/11/2027 19 sur 30 49,00 € 31,03 € 8,5 % » → « Établissement en plus · Mobile Express · Saint-Denis · Centre SDE · La Réunion du 12/11 au 30/11/2027 19 sur 30 20,00 € 12,67 € 8,5 % » (1 page)  
  règles : abonnements-formules.md l. 55 ; l. 58 (TVA : siège pour la formule, les comptes et les factures ; territoire de chaque établissement en plus) ; abonnements-formules.md l. 49  
  bande · Changé · « Établissement en plus · Mobile Express · Saint-Denis · Centre SDE · La Réunion du 12/11 au 30/11/2027 19 sur 30 20,00 € 12,67 € 8,5 % » (abonnements-formules.md l. 55 ; l. 58 (TVA : siège pour la formule, les comptes et les factures ; territoire de chaque établissement en plus) ; abonnements-formules.md l. 49)
- Y095 · Changé · « Mobile Express · Cayenne · Centre CAY · Guyane du 02/11 au 30/11/2027 29 sur 30 49,00 € 47,37 € TVA non applicable » → « Établissement en plus · Mobile Express · Cayenne · Centre CAY · Guyane du 02/11 au 30/11/2027 29 sur 30 20,00 € 19,33 € TVA non applicable » ; la suite de la mention, art. L. 211-92 du CIBS, reste (1 page)  
  règles : abonnements-formules.md l. 55 ; l. 58 (TVA : siège pour la formule, les comptes et les factures ; territoire de chaque établissement en plus) ; abonnements-formules.md l. 49  
  bande · Changé · « Établissement en plus · Mobile Express · Cayenne · Centre CAY · Guyane du 02/11 au 30/11/2027 29 sur 30 20,00 € 19,33 € TVA non applicable » ; la suite de la mention, art. L. 211-92 du CIBS, reste (abonnements-formules.md l. 55 ; l. 58 (TVA : siège pour la formule, les comptes et les factures ; territoire de chaque établissement en plus) ; abonnements-formules.md l. 49)
- Y096 · Ajout · sous les établissements, trois lignes : « Comptes en plus · 13 comptes, dont 3 compris · du 01/11 au 30/11/2027 · 10 · 5,00 € · 50,00 € · 20 % », « Factures en plus · 200 par mois, dont 20 comprises · novembre 2027 · 18 dizaines · 2,00 € · 36,00 € · 20 % » et « Factures au-delà · 214 factures pour 200 · novembre 2027 · 14 · 0,30 € · 4,20 € · 20 % » (1 page)  
  règles : abonnements-formules.md l. 27, l. 28, l. 31 ; l. 53, l. 55, l. 58  
  bande · Ajout · sous les établissements, trois lignes : « Comptes en plus · 13 comptes, dont 3 compris · du 01/11 au 30/11/2027 · 10 · 5,00 € · 50,00 € · 20 % », « Factures en plus · 200 par mois, dont 20 comprises · novembre 2027 · 18 dizaines · 2,00 € · 36,00 € · 20 % » et « Factures au-delà · 214 factures pour 200 · novembre 2027 · 14 · 0,30 € · 4,20 € · 20 % » (abonnements-formules.md l. 27, l. 28, l. 31 ; l. 53, l. 55, l. 58)
- Y097 · Changé · « Total HT, taxable à 20 % 196,00 € Total HT, taxable à 8,5 % 31,03 € Total HT, hors TVA 47,37 € TVA à 20 % 39,20 € TVA à 8,5 % 2,64 € Total HT 274,40 € Total TTC 316,24 € » → « Total HT, taxable à 20 % 229,20 € Total HT, taxable à 8,5 % 12,67 € Total HT, hors TVA 19,33 € TVA à 20 % 45,84 € TVA à 8,5 % 1,08 € Total HT 261,20 € Total TTC 308,12 € » (1 page)  
  règles : abonnements-formules.md l. 58 ; CGI, ann. II, art. 242 nonies A, I, 11°  
  bande · Changé · « Total HT, taxable à 20 % 229,20 € Total HT, taxable à 8,5 % 12,67 € Total HT, hors TVA 19,33 € TVA à 20 % 45,84 € TVA à 8,5 % 1,08 € Total HT 261,20 € Total TTC 308,12 € » (abonnements-formules.md l. 58 ; CGI, ann. II, art. 242 nonies A, I, 11°)
- Y098 · Changé · « Prélèvement SEPA de 316,24 € » → « Prélèvement SEPA de 308,12 € » (1 page)  
  règles : abonnements-formules.md l. 53  
  bande · Changé · « Prélèvement SEPA de 308,12 € » (abonnements-formules.md l. 53)
- Y099 · Changé · « 4 place de la Croix-de-Chavaux, 93100 Montreuil » → « 112 rue Oberkampf, 75011 Paris » ; adresse du siège de la société, celle de ses données fixes (l. 87 et l. 116) (2 pages)  
  règles : abonnements-formules.md l. 55 ; CGI, ann. II, art. 242 nonies A  
  bande · Changé · « 112 rue Oberkampf, 75011 Paris » ; adresse du siège de la société, celle de ses données fixes (l. 87 et l. 116) (abonnements-formules.md l. 55 ; CGI, ann. II, art. 242 nonies A)
- Y100 · Changé · « Mobile Express · Créteil · Soleil CRS · Métropole Établissement compté deux fois » → « Établissement en plus · Mobile Express · Créteil · Soleil CRS · Métropole Établissement compté deux fois » (1 page)  
  règles : abonnements-formules.md l. 55  
  bande · Changé · « Établissement en plus · Mobile Express · Créteil · Soleil CRS · Métropole Établissement compté deux fois » (abonnements-formules.md l. 55)
- Y101 · Changé · « Établissement compté deux fois, par erreur de l’éditeur 31 sur 31 −49,00 € 20 % » → « Établissement compté deux fois, par erreur de l’éditeur 31 sur 31 −20,00 € 20 % » (1 page)  
  règles : abonnements-formules.md l. 55 ; l. 27  
  bande · Changé · « Établissement compté deux fois, par erreur de l’éditeur 31 sur 31 −20,00 € 20 % » (abonnements-formules.md l. 55 ; l. 27)
- Y102 · Changé · « Total HT −49,00 € TVA à 20 % −9,80 € Total TTC −58,80 € » → « Total HT −20,00 € TVA à 20 % −4,00 € Total TTC −24,00 € » (1 page)  
  règles : abonnements-formules.md l. 58  
  bande · Changé · « Total HT −20,00 € TVA à 20 % −4,00 € Total TTC −24,00 € » (abonnements-formules.md l. 58)
- Y103 · Changé · « passe de 294,00 € à 235,20 € TTC » → « passe de 294,00 € à 270,00 € TTC » (1 page)  
  règles : abonnements-formules.md l. 53  
  bande · Changé · « passe de 294,00 € à 270,00 € TTC » (abonnements-formules.md l. 53)
- Y104 · Changé · « Le prix de l’abonnement passe à 54,00 € HT le 01/04/2028. » → « Le prix de la formule Complète passe à 84,00 € HT par mois le 01/04/2028. » ; l’étiquette Prix fictif du bandeau reste : le prix à venir est un exemple (1 page)  
  règles : abonnements-formules.md l. 38 ; abonnements.md l. 91  
  bande · Changé · « Le prix de la formule Complète passe à 84,00 € HT par mois le 01/04/2028. » ; l’étiquette Prix fictif du bandeau reste : le prix à venir est un exemple (abonnements-formules.md l. 38 ; abonnements.md l. 91)
- Y105 · Changé · « K7Q2XD9M4PTH8WRC-000012 01/12/2027 316,24 € » → « K7Q2XD9M4PTH8WRC-000012 01/12/2027 308,12 € » (1 page)  
  règles : abonnements-formules.md l. 53  
  bande · Changé · « K7Q2XD9M4PTH8WRC-000012 01/12/2027 308,12 € » (abonnements-formules.md l. 53)
- Y106 · Changé · « Abonnement d’octobre 2027 · un établissement en moins : −49,00 € HT » → « Abonnement d’octobre 2027 · un établissement en plus compté deux fois : −20,00 € HT » (1 page)  
  règles : abonnements-formules.md l. 55 ; l. 27  
  bande · Changé · « Abonnement d’octobre 2027 · un établissement en plus compté deux fois : −20,00 € HT » (abonnements-formules.md l. 55 ; l. 27)
- Y107 · Changé · « Après Reste dû : 235,20 € TTC » → « Après Reste dû : 270,00 € TTC » (1 page)  
  règles : abonnements-formules.md l. 53  
  bande · Changé · « Après Reste dû : 270,00 € TTC » (abonnements-formules.md l. 53)
- Y108 · Changé · « reste dû 235,20 € TTC » → « reste dû 270,00 € TTC » (1 page)  
  règles : abonnements-formules.md l. 53  
  bande · Changé · « reste dû 270,00 € TTC » (abonnements-formules.md l. 53)
- Y109 · Changé · « Montant reçu 235,20 € » → « Montant reçu 270,00 € » (1 page)  
  règles : abonnements-formules.md l. 53  
  bande · Changé · « Montant reçu 270,00 € » (abonnements-formules.md l. 53)
- Y110 · Changé · « Prélèvement prévu 316,24 € TTC » → « Prélèvement prévu 308,12 € TTC » (1 page)  
  règles : abonnements-formules.md l. 53  
  bande · Changé · « Prélèvement prévu 308,12 € TTC » (abonnements-formules.md l. 53)
- Y111 · Changé · « M4F8ZJ2N6VQ9T3BX-000007 SARL Atelier Morel 01/12/2027 Payée 117,60 € TTC » → « C3K7PW5N9QTX2D8H-000012 SAS Cabinet Exemple 01/12/2027 Payée 103,20 € TTC » ; ligne refaite : SAS Atelier Morel, suspendue pour impayé depuis le 14/11/2027 (série H3M8WQ5R2NXV7D4P), ne pouvait avoir une facture payée de deux établissements ; la facture de novembre de Cabinet Exemple la remplace (données fixes proposées) (1 page)  
  règles : abonnements-formules.md l. 53 ; l. 50  
  bande · Changé · « C3K7PW5N9QTX2D8H-000012 SAS Cabinet Exemple 01/12/2027 Payée 103,20 € TTC » ; ligne refaite : SAS Atelier Morel, suspendue pour impayé depuis le 14/11/2027 (série H3M8WQ5R2NXV7D4P), ne pouvait avoir une facture payée de deux établissements ; la facture de novembre de Cabinet Exemple la remplace (données fixes proposées) (abonnements-formules.md l. 53 ; l. 50)
- Y112 · Changé · « Rejetée 235,20 € TTC » → « Rejetée 199,70 € TTC » ; facture de novembre de SAS Maison Ferrand, Complète (1 page)  
  règles : abonnements-formules.md l. 53, l. 58  
  bande · Changé · « Rejetée 199,70 € TTC » ; facture de novembre de SAS Maison Ferrand, Complète (abonnements-formules.md l. 53, l. 58)
- Y113 · Changé · « Établissements comptés 4 » → « Formule Complète · chaque mois Établissements 5, dont 1 compris Comptes 13, dont 3 compris Factures par mois 200, dont 20 comprises » ; la fiche ne montre aucun montant ni le nombre de factures d’un mois ; cinq établissements ouverts au 03/12/2027, Saint-Denis · Centre (SDE) compris (QM183) (1 page)  
  règles : administration-de-l-editeur.md l. 94 ; QM178, QM183  
  bande · Changé · « Formule Complète · chaque mois Établissements 5, dont 1 compris Comptes 13, dont 3 compris Factures par mois 200, dont 20 comprises » ; la fiche ne montre aucun montant ni le nombre de factures d’un mois ; cinq établissements ouverts au 03/12/2027, Saint-Denis · Centre (SDE) compris (QM183) (administration-de-l-editeur.md l. 94 ; QM178, QM183)
- Y114 · Ajout · nouvel écran : aperçu de la facture de l’année T4W8HN2Q6ZKD9R3V-000001 de SARL Hôtel des Tilleuls, du 06/02/2027 ; état « rempli » (1 page)  
  règles : abonnements-formules.md l. 54, l. 57, l. 58 ; QM166 ; CGI, art. 289, I, 1, c ; CGI, ann. II, art. 242 nonies A, I, 8° à 11°  
  bande · Ajout · nouvel écran : aperçu de la facture de l’année T4W8HN2Q6ZKD9R3V-000001 de SARL Hôtel des Tilleuls, du 06/02/2027 ; état « rempli » (abonnements-formules.md l. 54, l. 57, l. 58 ; QM166 ; CGI, art. 289, I, 1, c ; CGI, ann. II, art. 242 nonies A, I, 8° à 11°)
- Y115 · Ajout · nouvel écran : aperçu de la facture des factures au-delà de novembre 2027, T4W8HN2Q6ZKD9R3V-000003, de SARL Hôtel des Tilleuls ; état « rempli » (1 page)  
  règles : abonnements-formules.md l. 53, l. 57 ; l. 31 ; QM169  
  bande · Ajout · nouvel écran : aperçu de la facture des factures au-delà de novembre 2027, T4W8HN2Q6ZKD9R3V-000003, de SARL Hôtel des Tilleuls ; état « rempli » (abonnements-formules.md l. 53, l. 57 ; l. 31 ; QM169)
- Y116 · Ajout · nouvel écran : aperçu de la facture de la hausse du 03/12/2027, T4W8HN2Q6ZKD9R3V-000004, de SARL Hôtel des Tilleuls ; état « rempli » (1 page)  
  règles : abonnements-formules.md l. 41 ; l. 57 ; QM168, QM176  
  bande · Ajout · nouvel écran : aperçu de la facture de la hausse du 03/12/2027, T4W8HN2Q6ZKD9R3V-000004, de SARL Hôtel des Tilleuls ; état « rempli » (abonnements-formules.md l. 41 ; l. 57 ; QM168, QM176)
- Y117 · Ajout · aucun texte ne change ; la palette de la passe C seule (etude-v/passe-c/palette_c.py essai sur la page, puis sa ligne de bande ligne_de() à la fin) ; texte relu le 19/12/2026 avec les quatre formules : « Votre première facture arrivera le 01/01/2028. » reste vrai pour la Brasserie, dans la Complète, sans montant (1 page)  
  règles : décision de l’éditeur du 19/12/2026 (etude-v/passe-c/mesure/abonnements-exclus.txt) ; ecrans.md (palette)  
  bande · Ajout · aucun texte ne change ; la palette de la passe C seule (etude-v/passe-c/palette_c.py essai sur la page, puis sa ligne de bande ligne_de() à la fin) ; texte relu le 19/12/2026 avec les quatre formules : « Votre première facture arrivera le 01/01/2028. » reste vrai pour la Brasserie, dans la Complète, sans montant (décision de l’éditeur du 19/12/2026 (etude-v/passe-c/mesure/abonnements-exclus.txt) ; ecrans.md (palette))
- Y118 · Ajout · aucun texte ne change ; la palette de la passe C seule (etude-v/passe-c/palette_c.py essai sur la page, puis sa ligne de bande ligne_de() à la fin) ; texte relu le 19/12/2026 avec les quatre formules : bandeau sans prix (2 pages)  
  règles : décision de l’éditeur du 19/12/2026 (etude-v/passe-c/mesure/abonnements-exclus.txt) ; ecrans.md (palette)  
  bande · Ajout · aucun texte ne change ; la palette de la passe C seule (etude-v/passe-c/palette_c.py essai sur la page, puis sa ligne de bande ligne_de() à la fin) ; texte relu le 19/12/2026 avec les quatre formules : bandeau sans prix (décision de l’éditeur du 19/12/2026 (etude-v/passe-c/mesure/abonnements-exclus.txt) ; ecrans.md (palette))
- Y119 · Ajout · aucun texte ne change ; la palette de la passe C seule (etude-v/passe-c/palette_c.py essai sur la page, puis sa ligne de bande ligne_de() à la fin) ; texte relu le 19/12/2026 avec les quatre formules : bandeau sans prix d’abonnement (K7Q2XD9M4PTH8WRC-000010 rejetée le 15/11/2027) (1 page)  
  règles : décision de l’éditeur du 19/12/2026 (etude-v/passe-c/mesure/abonnements-exclus.txt) ; ecrans.md (palette)  
  bande · Ajout · aucun texte ne change ; la palette de la passe C seule (etude-v/passe-c/palette_c.py essai sur la page, puis sa ligne de bande ligne_de() à la fin) ; texte relu le 19/12/2026 avec les quatre formules : bandeau sans prix d’abonnement (K7Q2XD9M4PTH8WRC-000010 rejetée le 15/11/2027) (décision de l’éditeur du 19/12/2026 (etude-v/passe-c/mesure/abonnements-exclus.txt) ; ecrans.md (palette))
- Y120 · Ajout · aucun texte ne change ; la palette de la passe C seule (etude-v/passe-c/palette_c.py essai sur la page, puis sa ligne de bande ligne_de() à la fin) ; texte relu le 19/12/2026 avec les quatre formules : retour du prestataire, sans montant (4 pages)  
  règles : décision de l’éditeur du 19/12/2026 (etude-v/passe-c/mesure/abonnements-exclus.txt) ; ecrans.md (palette)  
  bande · Ajout · aucun texte ne change ; la palette de la passe C seule (etude-v/passe-c/palette_c.py essai sur la page, puis sa ligne de bande ligne_de() à la fin) ; texte relu le 19/12/2026 avec les quatre formules : retour du prestataire, sans montant (décision de l’éditeur du 19/12/2026 (etude-v/passe-c/mesure/abonnements-exclus.txt) ; ecrans.md (palette))
- Y121 · Changé · « Votre facture PILIQI de novembre 2027 est émise : 316,24 € TTC » → « Votre facture PILIQI de novembre 2027 est émise : 308,12 € TTC, dont 14 factures au-delà de vos 200, 4,20 € HT » (2 pages)  
  règles : abonnements-formules.md l. 53 ; l. 31  
  bande · Changé · « Votre facture PILIQI de novembre 2027 est émise : 308,12 € TTC, dont 14 factures au-delà de vos 200, 4,20 € HT » (abonnements-formules.md l. 53 ; l. 31)
- Y122 · Changé · « reste due : 235,20 € TTC » → « reste due : 270,00 € TTC » (1 page)  
  règles : abonnements-formules.md l. 53  
  bande · Changé · « reste due : 270,00 € TTC » (abonnements-formules.md l. 53)
- Y123 · Changé · « K7Q2XD9M4PTH8WRC-000010 : 235,20 € TTC » → « K7Q2XD9M4PTH8WRC-000010 : 270,00 € TTC » (1 page)  
  règles : abonnements-formules.md l. 53  
  bande · Changé · « K7Q2XD9M4PTH8WRC-000010 : 270,00 € TTC » (abonnements-formules.md l. 53)
- Y124 · Changé · « et 143,08 € TTC restent dus » → « et 245,28 € TTC restent dus » (1 page)  
  règles : abonnements-formules.md l. 53  
  bande · Changé · « et 245,28 € TTC restent dus » (abonnements-formules.md l. 53)
- Y125 · Changé · « À : H. Morel » → « À : J. Morel » (5 pages)  
  règles : donnees-fixes-des-images.md l. 118 ; m01.js l. 117 ; QM184  
  bande · Changé · « À : J. Morel » (donnees-fixes-des-images.md l. 118 ; m01.js l. 117 ; QM184)
- Y126 · Changé · « h.morel@atelier-morel.example » → « j.morel@atelier-morel.example » (5 pages)  
  règles : donnees-fixes-des-images.md l. 118 ; m01.js l. 117 ; QM184  
  bande · Changé · « j.morel@atelier-morel.example » (donnees-fixes-des-images.md l. 118 ; m01.js l. 117 ; QM184)
- Y127 · Changé · « Bonjour H. Morel, » → « Bonjour J. Morel, » (5 pages)  
  règles : donnees-fixes-des-images.md l. 118 ; m01.js l. 117 ; QM184  
  bande · Changé · « Bonjour J. Morel, » (donnees-fixes-des-images.md l. 118 ; m01.js l. 117 ; QM184)
- Y128 · Changé · « Faute de paiement de 58,80 € TTC » → « Faute de paiement de 100,80 € TTC » ; facture de septembre, la Complète et 1 compte en plus (1 page)  
  règles : abonnements-formules.md l. 53  
  bande · Changé · « Faute de paiement de 100,80 € TTC » ; facture de septembre, la Complète et 1 compte en plus (abonnements-formules.md l. 53)
- Y129 · Changé · « Paiement reçu le 03/12/2027 : 143,08 € TTC » → « Paiement reçu le 03/12/2027 : 245,28 € TTC » (1 page)  
  règles : abonnements-formules.md l. 53  
  bande · Changé · « Paiement reçu le 03/12/2027 : 245,28 € TTC » (abonnements-formules.md l. 53)
- Y130 · Changé · « Le prix de votre abonnement change le 01/04/2028 , par établissement et par mois : » → « Le prix de votre formule Complète change le 01/04/2028 ; vos options ne changent pas : » (1 page)  
  règles : abonnements-formules.md l. 38 ; abonnements.md l. 91  
  bande · Changé · « Le prix de votre formule Complète change le 01/04/2028 ; vos options ne changent pas : » (abonnements-formules.md l. 38 ; abonnements.md l. 91)
- Y131 · Changé · « Aujourd’hui : 49,00 € HT (58,80 € TTC à 20 %) » → « Aujourd’hui : 79,00 € HT (94,80 € TTC à 20 %) par mois » (1 page)  
  règles : abonnements-formules.md l. 21, l. 38  
  bande · Changé · « Aujourd’hui : 79,00 € HT (94,80 € TTC à 20 %) par mois » (abonnements-formules.md l. 21, l. 38)
- Y132 · Changé · « À partir du 01/04/2028 : 54,00 € HT (64,80 € TTC à 20 %) » → « À partir du 01/04/2028 : 84,00 € HT (100,80 € TTC à 20 %) par mois ; votre abonnement passe de 245,00 € HT à 250,00 € HT par mois » ; le prix à venir reste un exemple (1 page)  
  règles : abonnements-formules.md l. 38  
  bande · Changé · « À partir du 01/04/2028 : 84,00 € HT (100,80 € TTC à 20 %) par mois ; votre abonnement passe de 245,00 € HT à 250,00 € HT par mois » ; le prix à venir reste un exemple (abonnements-formules.md l. 38)
- Y133 · Changé · « Il passe à 54,00 € HT par établissement et par mois ; » → « La formule Complète passe à 84,00 € HT par mois, vos options ne changeant pas ; » ; l’étiquette Prix fictif reste : le prix à venir est un exemple (1 page)  
  règles : abonnements-formules.md l. 38 ; abonnements.md l. 91  
  bande · Changé · « La formule Complète passe à 84,00 € HT par mois, vos options ne changeant pas ; » ; l’étiquette Prix fictif reste : le prix à venir est un exemple (abonnements-formules.md l. 38 ; abonnements.md l. 91)
- Y134 · Changé · « K7Q2XD9M4PTH8WRC-000010 · 235,20 € dus depuis le 15/11/2027. » → « K7Q2XD9M4PTH8WRC-000010 · 270,00 € dus depuis le 15/11/2027. » (3 pages)  
  règles : abonnements-formules.md l. 53  
  bande · Changé · « K7Q2XD9M4PTH8WRC-000010 · 270,00 € dus depuis le 15/11/2027. » (abonnements-formules.md l. 53)
- Y135 · Changé · « 143,08 € TTC restent dus depuis le 15/10/2027 » → « 245,28 € TTC restent dus depuis le 15/10/2027 » (3 pages)  
  règles : abonnements-formules.md l. 53  
  bande · Changé · « 245,28 € TTC restent dus depuis le 15/10/2027 » (abonnements-formules.md l. 53)
- Y136 · Changé · « 58,80 € TTC restent dus : » → « 100,80 € TTC restent dus : » ; facture H3M8WQ5R2NXV7D4P-000011, novembre entier (2 pages)  
  règles : abonnements-formules.md l. 53  
  bande · Changé · « 100,80 € TTC restent dus : » ; facture H3M8WQ5R2NXV7D4P-000011, novembre entier (abonnements-formules.md l. 53)
- Y137 · Changé · « 29,40 € TTC restent dus » → « 50,40 € TTC restent dus » ; facture T5N9XW2K7QDV4M8R-000011 : la Complète et 1 compte en plus, du 01 au 15/11/2027, 42,00 € HT (1 page)  
  règles : abonnements-formules.md l. 49, l. 53  
  bande · Changé · « 50,40 € TTC restent dus » ; facture T5N9XW2K7QDV4M8R-000011 : la Complète et 1 compte en plus, du 01 au 15/11/2027, 42,00 € HT (abonnements-formules.md l. 49, l. 53)
- Y138 · Ajout · nouvel écran : e-mail du 24/11/2027 à S. Renaud : 16 factures sur 20 ; état « rempli » (1 page)  
  règles : abonnements-formules.md l. 33 ; QM172  
  bande · Ajout · nouvel écran : e-mail du 24/11/2027 à S. Renaud : 16 factures sur 20 ; état « rempli » (abonnements-formules.md l. 33 ; QM172)
- Y139 · Ajout · nouvel écran : e-mail du 27/11/2027 à S. Renaud : première facture au-delà ; état « rempli » (1 page)  
  règles : abonnements-formules.md l. 33 ; QM172  
  bande · Ajout · nouvel écran : e-mail du 27/11/2027 à S. Renaud : première facture au-delà ; état « rempli » (abonnements-formules.md l. 33 ; QM172)
- Y140 · Ajout · nouvel écran : e-mail du 03/12/2027 à S. Haddad et L. Fontaine : 150 factures par mois dès le 01/01/2028 ; état « rempli » (1 page)  
  règles : abonnements-formules.md l. 34 ; QM178  
  bande · Ajout · nouvel écran : e-mail du 03/12/2027 à S. Haddad et L. Fontaine : 150 factures par mois dès le 01/01/2028 ; état « rempli » (abonnements-formules.md l. 34 ; QM178)
- Y141 · Ajout · nouvel écran : e-mail du 07/01/2028 à S. Renaud : l’année se renouvelle le 06/02/2028 ; état « rempli » (1 page)  
  règles : abonnements-formules.md l. 40 ; QM167  
  bande · Ajout · nouvel écran : e-mail du 07/01/2028 à S. Renaud : l’année se renouvelle le 06/02/2028 ; état « rempli » (abonnements-formules.md l. 40 ; QM167)
- Y142 · Ajout · nouvel écran : « À faire » de SARL Hôtel des Tilleuls le 24/11/2027 : 16 factures sur 20 ; état « alerte à 80 % » (1 page)  
  règles : abonnements-formules.md l. 33 ; QM172  
  bande · Ajout · nouvel écran : « À faire » de SARL Hôtel des Tilleuls le 24/11/2027 : 16 factures sur 20 ; état « alerte à 80 % » (abonnements-formules.md l. 33 ; QM172)
- Y143 · Ajout · une seule carte par seuil et par mois, pour le propriétaire et les comptes qui lisent l’abonnement (1 page)  
  règles : abonnements-formules.md l. 33  
  bande · Ajout · une seule carte par seuil et par mois, pour le propriétaire et les comptes qui lisent l’abonnement (abonnements-formules.md l. 33)
- Y144 · Ajout · aucun texte ne change ; la palette de la passe C seule (etude-v/passe-c/palette_c.py essai sur la page, puis sa ligne de bande ligne_de() à la fin) ; texte relu le 19/12/2026 avec les quatre formules : 294,00 € TTC : la facture d’octobre garde ce total (245,00 € HT) (1 page)  
  règles : décision de l’éditeur du 19/12/2026 (etude-v/passe-c/mesure/abonnements-exclus.txt) ; ecrans.md (palette)  
  bande · Ajout · aucun texte ne change ; la palette de la passe C seule (etude-v/passe-c/palette_c.py essai sur la page, puis sa ligne de bande ligne_de() à la fin) ; texte relu le 19/12/2026 avec les quatre formules : 294,00 € TTC : la facture d’octobre garde ce total (245,00 € HT) (décision de l’éditeur du 19/12/2026 (etude-v/passe-c/mesure/abonnements-exclus.txt) ; ecrans.md (palette))
- Y145 · Ajout · aucun texte ne change ; la palette de la passe C seule (etude-v/passe-c/palette_c.py essai sur la page, puis sa ligne de bande ligne_de() à la fin) ; texte relu le 19/12/2026 avec les quatre formules : 294,00 € TTC, inchangé (2 pages)  
  règles : décision de l’éditeur du 19/12/2026 (etude-v/passe-c/mesure/abonnements-exclus.txt) ; ecrans.md (palette)  
  bande · Ajout · aucun texte ne change ; la palette de la passe C seule (etude-v/passe-c/palette_c.py essai sur la page, puis sa ligne de bande ligne_de() à la fin) ; texte relu le 19/12/2026 avec les quatre formules : 294,00 € TTC, inchangé (décision de l’éditeur du 19/12/2026 (etude-v/passe-c/mesure/abonnements-exclus.txt) ; ecrans.md (palette))
- Y146 · Ajout · aucun texte ne change ; la palette de la passe C seule (etude-v/passe-c/palette_c.py essai sur la page, puis sa ligne de bande ligne_de() à la fin) ; texte relu le 19/12/2026 avec les quatre formules : sans prix (2 pages)  
  règles : décision de l’éditeur du 19/12/2026 (etude-v/passe-c/mesure/abonnements-exclus.txt) ; ecrans.md (palette)  
  bande · Ajout · aucun texte ne change ; la palette de la passe C seule (etude-v/passe-c/palette_c.py essai sur la page, puis sa ligne de bande ligne_de() à la fin) ; texte relu le 19/12/2026 avec les quatre formules : sans prix (décision de l’éditeur du 19/12/2026 (etude-v/passe-c/mesure/abonnements-exclus.txt) ; ecrans.md (palette))
- Y147 · Ajout · aucun texte ne change ; la palette de la passe C seule (etude-v/passe-c/palette_c.py essai sur la page, puis sa ligne de bande ligne_de() à la fin) ; texte relu le 19/12/2026 avec les quatre formules : alerte de sécurité, sans prix (1 page)  
  règles : décision de l’éditeur du 19/12/2026 (etude-v/passe-c/mesure/abonnements-exclus.txt) ; ecrans.md (palette)  
  bande · Ajout · aucun texte ne change ; la palette de la passe C seule (etude-v/passe-c/palette_c.py essai sur la page, puis sa ligne de bande ligne_de() à la fin) ; texte relu le 19/12/2026 avec les quatre formules : alerte de sécurité, sans prix (décision de l’éditeur du 19/12/2026 (etude-v/passe-c/mesure/abonnements-exclus.txt) ; ecrans.md (palette))
- Y148 · Ajout · aucun texte ne change ; la palette de la passe C seule (etude-v/passe-c/palette_c.py essai sur la page, puis sa ligne de bande ligne_de() à la fin) ; texte relu le 19/12/2026 avec les quatre formules : fiche de l’éditeur d’une société résiliée, sans prix (1 page)  
  règles : décision de l’éditeur du 19/12/2026 (etude-v/passe-c/mesure/abonnements-exclus.txt) ; ecrans.md (palette)  
  bande · Ajout · aucun texte ne change ; la palette de la passe C seule (etude-v/passe-c/palette_c.py essai sur la page, puis sa ligne de bande ligne_de() à la fin) ; texte relu le 19/12/2026 avec les quatre formules : fiche de l’éditeur d’une société résiliée, sans prix (décision de l’éditeur du 19/12/2026 (etude-v/passe-c/mesure/abonnements-exclus.txt) ; ecrans.md (palette))
- Y149 · Ajout · aucun texte ne change ; la palette de la passe C seule (etude-v/passe-c/palette_c.py essai sur la page, puis sa ligne de bande ligne_de() à la fin) ; texte relu le 19/12/2026 avec les quatre formules : fiche de l’éditeur d’une société suspendue pour impayé, sans prix (1 page)  
  règles : décision de l’éditeur du 19/12/2026 (etude-v/passe-c/mesure/abonnements-exclus.txt) ; ecrans.md (palette)  
  bande · Ajout · aucun texte ne change ; la palette de la passe C seule (etude-v/passe-c/palette_c.py essai sur la page, puis sa ligne de bande ligne_de() à la fin) ; texte relu le 19/12/2026 avec les quatre formules : fiche de l’éditeur d’une société suspendue pour impayé, sans prix (décision de l’éditeur du 19/12/2026 (etude-v/passe-c/mesure/abonnements-exclus.txt) ; ecrans.md (palette))
- Y150 · Changé · « Depuis le 06/12/2027, PILIQI compte vos établissements ouverts : 49,00 € HT (58,80 € TTC) par établissement et par mois, au jour près. Prix fictif » → « Depuis le 06/12/2027, votre abonnement compte la formule Complète, payée chaque mois : 99,00 € HT (118,80 € TTC) par mois, avec 2 établissements, dont 1 compris, 3 comptes et 20 factures par mois. » (3 pages)  
  règles : abonnements-formules.md l. 52 ; l. 21, l. 25, l. 27, l. 28 ; QM181  
  bande · Changé · « Depuis le 06/12/2027, votre abonnement compte la formule Complète, payée chaque mois : 99,00 € HT (118,80 € TTC) par mois, avec 2 établissements, dont 1 compris, 3 comptes et 20 factures par mois. » (abonnements-formules.md l. 52 ; l. 21, l. 25, l. 27, l. 28 ; QM181)
- Y151 · Changé · « Établissements comptés aujourd’hui 2 » → « Établissements aujourd’hui 2, dont 1 compris dans la formule » (3 pages)  
  règles : abonnements-formules.md l. 29  
  bande · Changé · « Établissements aujourd’hui 2, dont 1 compris dans la formule » (abonnements-formules.md l. 29)
- Y152 · Changé · « Première facture 01/01/2028, pour les jours du 06/12 au 31/12 » → « Première facture 01/01/2028, pour les jours du 06/12 au 31/12 : 83,03 € HT (99,64 € TTC) » (3 pages)  
  règles : abonnements-formules.md l. 49, l. 52, l. 53  
  bande · Changé · « Première facture 01/01/2028, pour les jours du 06/12 au 31/12 : 83,03 € HT (99,64 € TTC) » (abonnements-formules.md l. 49, l. 52, l. 53)
- Y153 · Changé · « 49,00 € HT par mois , au jour près. Prix fictif » → « 20,00 € HT par mois, au jour près, comme chaque établissement en plus de celui que comprend votre formule. » (1 page)  
  règles : abonnements-formules.md l. 27, l. 29 ; l. 58  
  bande · Changé · « 20,00 € HT par mois, au jour près, comme chaque établissement en plus de celui que comprend votre formule. » (abonnements-formules.md l. 27, l. 29 ; l. 58)
- Y154 · Changé · « Son abonnement s’arrête ce jour : » → « Il n’est plus compté dans votre abonnement après ce jour : » (1 page)  
  règles : abonnements-formules.md l. 29 ; abonnements.md l. 20  
  bande · Changé · « Il n’est plus compté dans votre abonnement après ce jour : » (abonnements-formules.md l. 29 ; abonnements.md l. 20)
- Y155 · Changé · « Son abonnement reprend aujourd’hui. » → « Il est de nouveau compté dans votre abonnement dès aujourd’hui : 20,00 € HT par mois, au jour près. » (1 page)  
  règles : abonnements-formules.md l. 27, l. 29 ; abonnements.md l. 20  
  bande · Changé · « Il est de nouveau compté dans votre abonnement dès aujourd’hui : 20,00 € HT par mois, au jour près. » (abonnements-formules.md l. 27, l. 29 ; abonnements.md l. 20)
- Y156 · Changé (une ligne) · « Compté ce mois : 31 jours » → « Compris dans votre formule · compté 31 jours ce mois » ; ligne de Lyon, établissement principal, siège (1 page)  
  règles : abonnements-formules.md l. 29 ; QM158  
  bande · Changé (une ligne) · « Compris dans votre formule · compté 31 jours ce mois » ; ligne de Lyon, établissement principal, siège (abonnements-formules.md l. 29 ; QM158)
- Y157 · Changé (trois lignes) · « Compté ce mois : 31 jours » → « Établissement en plus · compté 31 jours ce mois » ; lignes de Fort-de-France, Marigot et Saint-Pierre (1 page)  
  règles : abonnements-formules.md l. 27, l. 29  
  bande · Changé (trois lignes) · « Établissement en plus · compté 31 jours ce mois » ; lignes de Fort-de-France, Marigot et Saint-Pierre (abonnements-formules.md l. 27, l. 29)
- Y158 · Changé · « Compté ce mois : — » → « Établissement en plus · fermé, aucun jour compté ce mois » ; ligne de Gustavia (1 page)  
  règles : abonnements-formules.md l. 29 ; abonnements.md l. 20  
  bande · Changé · « Établissement en plus · fermé, aucun jour compté ce mois » ; ligne de Gustavia (abonnements-formules.md l. 29 ; abonnements.md l. 20)
- Y159 · Retiré · « Suspension levée (paiement reçu) » → rien ; « Facture de PILIQI réglée : K7Q2XD9M4PTH8WRC-000009, 235,20 € » → rien ; « Société suspendue pour impayé » → rien (1 page)  
  règles : abonnements.md l. 77 ; QM182  
  bande · Retiré · les trois lignes du 02/11/2027 (10:31 suspension levée, 10:30 K7Q2XD9M4PTH8WRC-000009 réglée, 08:00 société suspendue pour impayé) : -000009 est payée le 15/10/2027, à son échéance, et la société n’a pas été suspendue (abonnements.md l. 77 ; QM182)
- Y160 · Changé · « 51 entrées. » → « 48 entrées. » (1 page)  
  règles : abonnements.md l. 77 ; QM182  
  bande · Changé · « 48 entrées. » (abonnements.md l. 77 ; QM182)
- Y161 · Changé · « Affichage de 26 à 50 sur 51 résultats » → « Affichage de 26 à 48 sur 48 résultats » (1 page)  
  règles : abonnements.md l. 77 ; QM182  
  bande · Changé · « Affichage de 26 à 48 sur 48 résultats » (abonnements.md l. 77 ; QM182)
- Y162 · Changé · « Précédent 1 2 3 Suivant » → « Précédent 1 2 Suivant » ; « Suivant » inactif, comme « Précédent » sur la page 1 (1 page)  
  règles : abonnements.md l. 77 ; QM182  
  bande · Changé · « Précédent 1 2 Suivant » ; « Suivant » inactif, comme « Précédent » sur la page 1 (abonnements.md l. 77 ; QM182)
- Y163 · Ajout · à la fin du tableau, après la dernière ligne « 09/01/2027 11:00 · Opérations · Établissement créé · Vincennes · Château », la ligne « 09/01/2027 10:30 · Accès · Première connexion · La société (hors établissement) · S. Haddad · Afficher », la 48e et la plus ancienne, telle que dans l’original E26.6 ; les autres lignes ne changent pas, les deux lignes du 31/10/2027 à l’heure répétée comprises (1 page)  
  règles : abonnements.md l. 77 ; QM182  
  bande · Ajout · à la fin du tableau, après la dernière ligne « 09/01/2027 11:00 · Opérations · Établissement créé · Vincennes · Château », la ligne « 09/01/2027 10:30 · Accès · Première connexion · La société (hors établissement) · S. Haddad · Afficher », la 48e et la plus ancienne, telle que dans l’original E26.6 ; les autres lignes ne changent pas, les deux lignes du 31/10/2027 à l’heure répétée comprises (abonnements.md l. 77 ; QM182)
- Y164 · Changé · « 42 entrées. » → « 39 entrées. » ; les trois lignes du 02/11/2027, en page 2, ne sont plus au journal (1 page)  
  règles : abonnements.md l. 77 ; QM182  
  bande · Changé · « 39 entrées. » ; les trois lignes du 02/11/2027, en page 2, ne sont plus au journal (abonnements.md l. 77 ; QM182)
- Y165 · Changé · « Affichage de 1 à 25 sur 42 résultats » → « Affichage de 1 à 25 sur 39 résultats » ; les 25 lignes de la page 1 et « 1 2 Suivant » ne changent pas (1 page)  
  règles : abonnements.md l. 77 ; QM182  
  bande · Changé · « Affichage de 1 à 25 sur 39 résultats » ; les 25 lignes de la page 1 et « 1 2 Suivant » ne changent pas (abonnements.md l. 77 ; QM182)
- Y166 · Changé · « Ensuite, 49,00 € HT par établissement ouvert et par mois. Prix fictif » → « Ensuite, la formule que vous choisissez, payée chaque mois ou à l’année : la Simple, 13,00 € HT par mois, est choisie d’office et se change jusqu’à la validation. » (1 page)  
  règles : abonnements-formules.md l. 21, l. 34 ; QM177  
  bande · Changé · « Ensuite, la formule que vous choisissez, payée chaque mois ou à l’année : la Simple, 13,00 € HT par mois, est choisie d’office et se change jusqu’à la validation. » (abonnements-formules.md l. 21, l. 34 ; QM177)
- Y167 · Ajout · sous la phrase, le lien « Choisir votre formule », qui ouvre N24.11-premieres-etapes-votre-formule (1 page)  
  règles : abonnements-formules.md l. 34 ; QM177  
  bande · Ajout · sous la phrase, le lien « Choisir votre formule », qui ouvre N24.11-premieres-etapes-votre-formule (abonnements-formules.md l. 34 ; QM177)
- Y168 · Changé · « 1. Le prix. L’abonnement coûte 49,00 € HT par établissement ouvert et par mois, tout compris : caisses, comptes, documents, plateforme agréée de facturation électronique, courrier recommandé de la vérification, export de vos données au départ. » → « 1. Les formules et leur prix. Votre société choisit l’une des quatre formules, Simple, Essentielle, Étendue ou Complète, à 13, 25, 45 ou 79 € HT par mois, chacune avec 1 établissement, ses comptes et 20 factures par mois compris, et ses options : 20 € HT par établissement en plus, 5 € HT par compte en plus, des factures en plus par dizaines, à 0,20 € HT la facture ; chaque facture au-delà du nombre choisi coûte 0,30 € HT, comptée à la fin du mois. Les prix s’entendent hors taxes : PILIQI ne s’adresse qu’aux professionnels. » (1 page)  
  règles : abonnements-formules.md l. 62 ; l. 21, l. 27, l. 28 ; C. com., L. 441-1  
  bande · Changé · « 1. Les formules et leur prix. Votre société choisit l’une des quatre formules, Simple, Essentielle, Étendue ou Complète, à 13, 25, 45 ou 79 € HT par mois, chacune avec 1 établissement, ses comptes et 20 factures par mois compris, et ses options : 20 € HT par établissement en plus, 5 € HT par compte en plus, des factures en plus par dizaines, à 0,20 € HT la facture ; chaque facture au-delà du nombre choisi coûte 0,30 € HT, comptée à la fin du mois. Les prix s’entendent hors taxes : PILIQI ne s’adresse qu’aux professionnels. » (abonnements-formules.md l. 62 ; l. 21, l. 27, l. 28 ; C. com., L. 441-1)
- Y169 · Changé · « Prix fictif 2. Le début et la durée. » → « 2. Le début, la durée et le paiement à l’année. » (1 page)  
  règles : abonnements-formules.md l. 46, l. 62  
  bande · Changé · « 2. Le début, la durée et le paiement à l’année. » (abonnements-formules.md l. 46, l. 62)
- Y170 · Changé · « L’abonnement commence le jour de la validation et dure sans terme fixé. » → « L’abonnement commence le jour de la validation et dure sans terme fixé. Payé chaque mois, il se résilie à tout moment. Payé à l’année, il coûte 15 % de moins sur chaque ligne, se paie d’avance pour douze mois, n’est jamais remboursé et se renouvelle de lui-même, sauf si vous revenez au mois ou résiliez avant la fin de l’année payée ; nous vous le rappelons trente jours avant. Vous montez de formule ou prenez plus le jour même ; vous baissez le 1er du mois suivant, ou, à l’année, à la fin de l’année payée. » (1 page)  
  règles : abonnements-formules.md l. 62 ; l. 34, l. 39, l. 40, l. 41 ; QM166, QM167  
  bande · Changé · « L’abonnement commence le jour de la validation et dure sans terme fixé. Payé chaque mois, il se résilie à tout moment. Payé à l’année, il coûte 15 % de moins sur chaque ligne, se paie d’avance pour douze mois, n’est jamais remboursé et se renouvelle de lui-même, sauf si vous revenez au mois ou résiliez avant la fin de l’année payée ; nous vous le rappelons trente jours avant. Vous montez de formule ou prenez plus le jour même ; vous baissez le 1er du mois suivant, ou, à l’année, à la fin de l’année payée. » (abonnements-formules.md l. 62 ; l. 34, l. 39, l. 40, l. 41 ; QM166, QM167)
- Y171 · Changé · « Chaque établissement compte pour les jours où il est ouvert, au calendrier de son territoire : » → « Votre formule et vos options comptent chaque jour où votre société n’est ni suspendue ni résiliée ; chaque établissement en plus compte pour les jours où il est ouvert, au calendrier de son territoire : » (1 page)  
  règles : abonnements-formules.md l. 49, l. 62 ; l. 29  
  bande · Changé · « Votre formule et vos options comptent chaque jour où votre société n’est ni suspendue ni résiliée ; chaque établissement en plus compte pour les jours où il est ouvert, au calendrier de son territoire : » (abonnements-formules.md l. 49, l. 62 ; l. 29)
- Y172 · Changé · « Chaque mois, le 1er, nous vous adressons, par notre plateforme agréée, la facture du mois écoulé, qui vaut notification du prélèvement : » → « Chaque mois, le 1er, nous vous adressons, par notre plateforme agréée, la facture du mois écoulé ; à l’année, la facture de l’année part le premier jour de l’année payée, et une facture part le 1er du mois pour les factures au-delà du mois écoulé. Chaque facture vaut notification du prélèvement : » (1 page)  
  règles : abonnements-formules.md l. 53, l. 54, l. 57, l. 62  
  bande · Changé · « Chaque mois, le 1er, nous vous adressons, par notre plateforme agréée, la facture du mois écoulé ; à l’année, la facture de l’année part le premier jour de l’année payée, et une facture part le 1er du mois pour les factures au-delà du mois écoulé. Chaque facture vaut notification du prélèvement : » (abonnements-formules.md l. 53, l. 54, l. 57, l. 62)
- Y173 · Changé · « Vous résiliez à tout moment, en ligne, sans frais ni préavis, à la fin du jour que vous choisissez. » → « Payé chaque mois, vous résiliez à tout moment, en ligne, sans frais ni préavis, à la fin du jour que vous choisissez ; payé à l’année, la résiliation prend effet à la fin de l’année payée, sans remboursement. » (1 page)  
  règles : abonnements-formules.md l. 61, l. 62 ; abonnements.md l. 87 ; QM179  
  bande · Changé · « Payé chaque mois, vous résiliez à tout moment, en ligne, sans frais ni préavis, à la fin du jour que vous choisissez ; payé à l’année, la résiliation prend effet à la fin de l’année payée, sans remboursement. » (abonnements-formules.md l. 61, l. 62 ; abonnements.md l. 87 ; QM179)
- Y174 · Changé · « Le prix ne change pas pendant les douze mois qui suivent la validation de votre société. » → « Pendant les douze mois qui suivent la validation de votre société, chaque formule et chaque option gardent le prix du jour de la validation ; une année payée garde son prix jusqu’à sa fin. » (1 page)  
  règles : abonnements-formules.md l. 37, l. 62 ; QM171  
  bande · Changé · « Pendant les douze mois qui suivent la validation de votre société, chaque formule et chaque option gardent le prix du jour de la validation ; une année payée garde son prix jusqu’à sa fin. » (abonnements-formules.md l. 37, l. 62 ; QM171)
- Y175 · Changé · « Le prix de l’abonnement passe à 54,00 € HT par établissement et par mois le 01/04/2028 . » → « Le prix de la formule Complète passe à 84,00 € HT par mois le 01/04/2028 ; vos options ne changent pas. » ; l’étiquette Prix fictif reste : le prix à venir est un exemple (1 page)  
  règles : abonnements-formules.md l. 38 ; abonnements.md l. 91  
  bande · Changé · « Le prix de la formule Complète passe à 84,00 € HT par mois le 01/04/2028 ; vos options ne changent pas. » ; l’étiquette Prix fictif reste : le prix à venir est un exemple (abonnements-formules.md l. 38 ; abonnements.md l. 91)
- Y176 · Changé · « Votre client paie son propre abonnement à PILIQI, dès la validation de sa société. » → « Votre client paie son propre abonnement à PILIQI, dès la validation de sa société ; le lien avec votre cabinet est dans la formule Complète, que PILIQI lui propose d’office. » ; rien ne dit au cabinet la formule que le client choisit (3 pages)  
  règles : abonnements-formules.md l. 51 ; l. 66 ; QM164  
  bande · Changé · « Votre client paie son propre abonnement à PILIQI, dès la validation de sa société ; le lien avec votre cabinet est dans la formule Complète, que PILIQI lui propose d’office. » ; rien ne dit au cabinet la formule que le client choisit (abonnements-formules.md l. 51 ; l. 66 ; QM164)
- Y177 · Changé · « Trois formules : 15 €, 29 € ou 49 € HT par établissement et par mois, sans engagement. » → « Quatre formules : 13 €, 25 €, 45 € ou 79 € HT par mois pour votre société, un établissement et 20 factures par mois compris ; chaque mois, sans engagement, ou à l’année, 15 % de moins. » (2 pages)  
  règles : abonnements-formules.md l. 21, l. 39 ; l. 62  
  bande · Changé · « Quatre formules : 13 €, 25 €, 45 € ou 79 € HT par mois pour votre société, un établissement et 20 factures par mois compris ; chaque mois, sans engagement, ou à l’année, 15 % de moins. » (abonnements-formules.md l. 21, l. 39)
- Y178 · Changé · « L’abonnement compte vos établissements, et PILIQI » → « L’abonnement compte votre formule et vos options, et PILIQI » (1 page)  
  règles : abonnements-formules.md l. 28  
  bande · Changé · « L’abonnement compte votre formule et vos options, et PILIQI » (abonnements-formules.md l. 28)
- Y179 · Changé · « Trois formules, un prix par établissement et par mois. » → « Quatre formules, un prix par mois pour votre société. » (1 page)  
  règles : abonnements-formules.md l. 21  
  bande · Changé · « Quatre formules, un prix par mois pour votre société. » (abonnements-formules.md l. 21)
- Y180 · Changé · tout le corps de la page, entre « Texte à jour au 03/12/2027. » et le pied, devient celui de la page des quatre formules de l’éditeur (etude-w/formules-editeur/abonnements-quatre-formules-v7.html), posé dans le gabarit actuel du site public (en-tête, menu, chapeau, sections, pied et styles de SP8) : le principe, le calculateur, les quatre formules et leurs fonctions, les options, le forfait, le paiement à l’année, ce qui compte, au-delà du nombre choisi, changer, payer, partir, les cabinets ; sans les notes datées des décisions, sans les encadrés à trancher, à confirmer ou proposé, sans la note des plateformes et de leurs coûts (#plateformes), sans les titres « Pages du site » (#t-pages) et « Pages légales » (#t-legales) ni leurs liens, que le pied du gabarit remplace (1 page)  
  règles : abonnements-formules.md l. 21 à l. 42 ; l. 62, l. 64 ; ecrans.md (site public)  
  bande · Changé · tout le corps de la page, entre « Texte à jour au 03/12/2027. » et le pied, devient celui de la page des quatre formules de l’éditeur (etude-w/formules-editeur/abonnements-quatre-formules-v7.html), posé dans le gabarit actuel du site public (en-tête, menu, chapeau, sections, pied et styles de SP8) : le principe, le calculateur, les quatre formules et leurs fonctions, les options, le forfait, le paiement à l’année, ce qui compte, au-delà du nombre choisi, changer, payer, partir, les cabinets ; sans les notes datées des décisions, sans les encadrés à trancher, à confirmer ou proposé, sans la note des plateformes et de leurs coûts (#plateformes), sans les titres « Pages du site » (#t-pages) et « Pages légales » (#t-legales) ni leurs liens, que le pied du gabarit remplace (abonnements-formules.md l. 21 à l. 42 ; l. 62, l. 64 ; ecrans.md (site public))
- Y181 · Retiré · « Factures par mois et par établissement » → rien ; « Sans engagement, sans remise à l’année » → rien ; « Seules vos factures comptent. Vos tickets, vos avoirs et vos factures d’acompte ne comptent jamais » → rien ; « Un établissement fermé n’est plus compté dès le lendemain de sa fermeture » → rien (1 page)  
  règles : abonnements-formules.md l. 21, l. 31, l. 39  
  bande · Retiré · les textes des trois formules par établissement (abonnements-formules.md l. 21, l. 31, l. 39)
- Y182 · Ajout · dans la page des quatre formules posée sur SP8, la ligne de la déclaration de TVA est vraie de chaque formule (QM175) : dans la liste de l’Étendue et dans le tableau « Les formules, ligne par ligne », elle se lit « Votre déclaration de TVA (CA3) : ses lignes préparées, déposée par vous » (Simple : Non, Essentielle : Non, Étendue : Oui, Complète : Oui) ; dans la liste de la Complète, au groupe « Votre comptable », et dans le même groupe du tableau, une ligne de plus : « Votre déclaration de TVA déposée par votre cabinet, après votre accord » (Non, Non, Non, Oui) ; la ligne de la page de l’éditeur qui finit par « déposée par votre cabinet après votre accord ou par vous » ne s’y lit plus (1 page)  
  règles : abonnements-formules.md l. 24, l. 25 ; QM175  
  bande · Ajout · dans la page des quatre formules posée sur SP8, la ligne de la déclaration de TVA est vraie de chaque formule (QM175) : dans la liste de l’Étendue et dans le tableau « Les formules, ligne par ligne », elle se lit « Votre déclaration de TVA (CA3) : ses lignes préparées, déposée par vous » (Simple : Non, Essentielle : Non, Étendue : Oui, Complète : Oui) ; dans la liste de la Complète, au groupe « Votre comptable », et dans le même groupe du tableau, une ligne de plus : « Votre déclaration de TVA déposée par votre cabinet, après votre accord » (Non, Non, Non, Oui) ; la ligne de la page de l’éditeur qui finit par « déposée par votre cabinet après votre accord ou par vous » ne s’y lit plus (abonnements-formules.md l. 24, l. 25 ; QM175)
- Y183 · Ajout · sous les prix, la phrase « Prix hors taxes : PILIQI ne s’adresse qu’aux professionnels ; la TVA de la facture est celle du territoire de votre société, 20 % en métropole. » (1 page)  
  règles : abonnements-formules.md l. 58, l. 62 ; C. com., L. 441-1 ; droit.md  
  bande · Ajout · sous les prix, la phrase « Prix hors taxes : PILIQI ne s’adresse qu’aux professionnels ; la TVA de la facture est celle du territoire de votre société, 20 % en métropole. » (abonnements-formules.md l. 58, l. 62 ; C. com., L. 441-1 ; droit.md)
- Y184 · Ajout · le bouton « Demander un devis » de 500 factures ou plus par mois ouvre SP10-aide-et-contact, sujet « Devis pour 500 factures ou plus » (1 page)  
  règles : abonnements-formules.md l. 64 ; QM173  
  bande · Ajout · le bouton « Demander un devis » de 500 factures ou plus par mois ouvre SP10-aide-et-contact, sujet « Devis pour 500 factures ou plus » (abonnements-formules.md l. 64 ; QM173)
- Y185 · Ajout · nouvel écran : premières étapes de SAS Brasserie du Quai le 03/12/2027 : « Votre formule », la Complète choisie ; état « rempli » (1 page)  
  règles : abonnements-formules.md l. 21 à l. 28, l. 34, l. 39, l. 42 ; l. 62 ; QM177, QM181  
  bande · Ajout · nouvel écran : premières étapes de SAS Brasserie du Quai le 03/12/2027 : « Votre formule », la Complète choisie ; état « rempli » (abonnements-formules.md l. 21 à l. 28, l. 34, l. 39, l. 42 ; l. 62 ; QM177, QM181)
- Y186 · Ajout · les conditions générales (E24.9) s’acceptent avant la validation, avant tout paiement (1 page)  
  règles : abonnements-formules.md l. 62  
  bande · Ajout · les conditions générales (E24.9) s’acceptent avant la validation, avant tout paiement (abonnements-formules.md l. 62)
- Y187 · Ajout · nouvel écran : premières étapes d’une société invitée par Cabinet Exemple (SAS Boulangerie des Quais, R24.1) : la Complète choisie d’office ; état « invitée » (1 page)  
  règles : abonnements-formules.md l. 34 ; l. 51 ; QM164, QM177  
  bande · Ajout · nouvel écran : premières étapes d’une société invitée par Cabinet Exemple (SAS Boulangerie des Quais, R24.1) : la Complète choisie d’office ; état « invitée » (abonnements-formules.md l. 34 ; l. 51 ; QM164, QM177)
- Y188 · Ajout · aucun texte ne change ; la palette de la passe C seule (etude-v/passe-c/palette_c.py essai sur la page, puis sa ligne de bande ligne_de() à la fin) ; texte relu le 19/12/2026 avec les quatre formules : tableau de bord d’une société résiliée, sans prix (1 page)  
  règles : décision de l’éditeur du 19/12/2026 (etude-v/passe-c/mesure/abonnements-exclus.txt) ; ecrans.md (palette)  
  bande · Ajout · aucun texte ne change ; la palette de la passe C seule (etude-v/passe-c/palette_c.py essai sur la page, puis sa ligne de bande ligne_de() à la fin) ; texte relu le 19/12/2026 avec les quatre formules : tableau de bord d’une société résiliée, sans prix (décision de l’éditeur du 19/12/2026 (etude-v/passe-c/mesure/abonnements-exclus.txt) ; ecrans.md (palette))
- Y189 · Ajout · aucun texte ne change ; la palette de la passe C seule (etude-v/passe-c/palette_c.py essai sur la page, puis sa ligne de bande ligne_de() à la fin) ; texte relu le 19/12/2026 avec les quatre formules : ce qui reste ouvert et ce qui est arrêté, sans prix (1 page)  
  règles : décision de l’éditeur du 19/12/2026 (etude-v/passe-c/mesure/abonnements-exclus.txt) ; ecrans.md (palette)  
  bande · Ajout · aucun texte ne change ; la palette de la passe C seule (etude-v/passe-c/palette_c.py essai sur la page, puis sa ligne de bande ligne_de() à la fin) ; texte relu le 19/12/2026 avec les quatre formules : ce qui reste ouvert et ce qui est arrêté, sans prix (décision de l’éditeur du 19/12/2026 (etude-v/passe-c/mesure/abonnements-exclus.txt) ; ecrans.md (palette))
- Y190 · Ajout · aucun texte ne change ; la palette de la passe C seule (etude-v/passe-c/palette_c.py essai sur la page, puis sa ligne de bande ligne_de() à la fin) ; texte relu le 19/12/2026 avec les quatre formules : « Rien n’est facturé avant la validation » reste vrai (1 page)  
  règles : décision de l’éditeur du 19/12/2026 (etude-v/passe-c/mesure/abonnements-exclus.txt) ; ecrans.md (palette)  
  bande · Ajout · aucun texte ne change ; la palette de la passe C seule (etude-v/passe-c/palette_c.py essai sur la page, puis sa ligne de bande ligne_de() à la fin) ; texte relu le 19/12/2026 avec les quatre formules : « Rien n’est facturé avant la validation » reste vrai (décision de l’éditeur du 19/12/2026 (etude-v/passe-c/mesure/abonnements-exclus.txt) ; ecrans.md (palette))
- Y191 · Ajout · aucun texte ne change ; la palette de la passe C seule (etude-v/passe-c/palette_c.py essai sur la page, puis sa ligne de bande ligne_de() à la fin) ; texte relu le 19/12/2026 avec les quatre formules : ligne de l’« À faire » sans prix (2 pages)  
  règles : décision de l’éditeur du 19/12/2026 (etude-v/passe-c/mesure/abonnements-exclus.txt) ; ecrans.md (palette)  
  bande · Ajout · aucun texte ne change ; la palette de la passe C seule (etude-v/passe-c/palette_c.py essai sur la page, puis sa ligne de bande ligne_de() à la fin) ; texte relu le 19/12/2026 avec les quatre formules : ligne de l’« À faire » sans prix (décision de l’éditeur du 19/12/2026 (etude-v/passe-c/mesure/abonnements-exclus.txt) ; ecrans.md (palette))
- Y192 · Ajout · aucun texte ne change ; la palette de la passe C seule (etude-v/passe-c/palette_c.py essai sur la page, puis sa ligne de bande ligne_de() à la fin) ; texte relu le 19/12/2026 avec les quatre formules : factures reçues des fournisseurs, sans facture de PILIQI (3 pages)  
  règles : décision de l’éditeur du 19/12/2026 (etude-v/passe-c/mesure/abonnements-exclus.txt) ; ecrans.md (palette)  
  bande · Ajout · aucun texte ne change ; la palette de la passe C seule (etude-v/passe-c/palette_c.py essai sur la page, puis sa ligne de bande ligne_de() à la fin) ; texte relu le 19/12/2026 avec les quatre formules : factures reçues des fournisseurs, sans facture de PILIQI (décision de l’éditeur du 19/12/2026 (etude-v/passe-c/mesure/abonnements-exclus.txt) ; ecrans.md (palette))
- Y193 · Ajout · aucun texte ne change ; la palette de la passe C seule (etude-v/passe-c/palette_c.py essai sur la page, puis sa ligne de bande ligne_de() à la fin) ; texte relu le 19/12/2026 avec les quatre formules : accueil du cabinet, sans prix d’abonnement (4 pages)  
  règles : décision de l’éditeur du 19/12/2026 (etude-v/passe-c/mesure/abonnements-exclus.txt) ; ecrans.md (palette)  
  bande · Ajout · aucun texte ne change ; la palette de la passe C seule (etude-v/passe-c/palette_c.py essai sur la page, puis sa ligne de bande ligne_de() à la fin) ; texte relu le 19/12/2026 avec les quatre formules : accueil du cabinet, sans prix d’abonnement (décision de l’éditeur du 19/12/2026 (etude-v/passe-c/mesure/abonnements-exclus.txt) ; ecrans.md (palette))
- Y194 · Ajout · aucun texte ne change ; la palette de la passe C seule (etude-v/passe-c/palette_c.py essai sur la page, puis sa ligne de bande ligne_de() à la fin) ; texte relu le 19/12/2026 avec les quatre formules : déclaration de TVA d’une société suspendue, sans prix (1 page)  
  règles : décision de l’éditeur du 19/12/2026 (etude-v/passe-c/mesure/abonnements-exclus.txt) ; ecrans.md (palette)  
  bande · Ajout · aucun texte ne change ; la palette de la passe C seule (etude-v/passe-c/palette_c.py essai sur la page, puis sa ligne de bande ligne_de() à la fin) ; texte relu le 19/12/2026 avec les quatre formules : déclaration de TVA d’une société suspendue, sans prix (décision de l’éditeur du 19/12/2026 (etude-v/passe-c/mesure/abonnements-exclus.txt) ; ecrans.md (palette))
- Y195 · Ajout · aucun texte ne change ; la palette de la passe C seule (etude-v/passe-c/palette_c.py essai sur la page, puis sa ligne de bande ligne_de() à la fin) ; texte relu le 19/12/2026 avec les quatre formules : vérification d’un cabinet résilié, sans prix (2 pages)  
  règles : décision de l’éditeur du 19/12/2026 (etude-v/passe-c/mesure/abonnements-exclus.txt) ; ecrans.md (palette)  
  bande · Ajout · aucun texte ne change ; la palette de la passe C seule (etude-v/passe-c/palette_c.py essai sur la page, puis sa ligne de bande ligne_de() à la fin) ; texte relu le 19/12/2026 avec les quatre formules : vérification d’un cabinet résilié, sans prix (décision de l’éditeur du 19/12/2026 (etude-v/passe-c/mesure/abonnements-exclus.txt) ; ecrans.md (palette))
- Y196 · Changé · « 90 pages, chacune en mode clair et sombre, à 1 280 px et à 390 px (360 images, au facteur 2 » → « 112 pages, chacune en mode clair et sombre, à 1 280 px et à 390 px (448 images, au facteur 2 » (1 page)  
  règles : ecrans.md (maquette et images) ; plan.json, nouveaux_ecrans  
  bande · Changé · « 112 pages, chacune en mode clair et sombre, à 1 280 px et à 390 px (448 images, au facteur 2 » (ecrans.md (maquette et images) ; plan.json, nouveaux_ecrans)
- Y197 · Changé · « 4 écrans modernisés et 60 écrans nouveaux » → « 4 écrans modernisés et 82 écrans nouveaux » (1 page)  
  règles : ecrans.md (maquette et images) ; plan.json, nouveaux_ecrans  
  bande · Changé · « 4 écrans modernisés et 82 écrans nouveaux » (ecrans.md (maquette et images) ; plan.json, nouveaux_ecrans)
- Y198 · Changé · « Le prix de l’abonnement passe à 54,00 € HT le 01/04/2028. Prix fictif » → « Le prix de la formule Complète passe à 84,00 € HT par mois le 01/04/2028. Prix fictif » ; carte de N24.8-changement-de-prix (1 page)  
  règles : abonnements-formules.md l. 38 ; abonnements.md l. 91  
  bande · Changé · « Le prix de la formule Complète passe à 84,00 € HT par mois le 01/04/2028. Prix fictif » ; carte de N24.8-changement-de-prix (abonnements-formules.md l. 38 ; abonnements.md l. 91)
- Y199 · Changé · « suspendue le 15/12/2027 faute de paiement de 235,20 » → « suspendue le 15/12/2027 faute de paiement de 270,00 » ; carte de N24.8-suspension-annoncee (1 page)  
  règles : abonnements-formules.md l. 53  
  bande · Changé · « suspendue le 15/12/2027 faute de paiement de 270,00 » ; carte de N24.8-suspension-annoncee (abonnements-formules.md l. 53)
- Y200 · Ajout · une carte par écran nouveau des lots AB1 à AB4 dans le dossier (22 écrans : plan.json, nouveaux_ecrans), rangée dans la section de son numéro, comme les autres cartes (titre, façon « Nouvel écran », nom de la page, une phrase, « Ouvrir la page », quatre images) ; sections nouvelles N24.10 « Changer votre formule et vos options », N24.11 « Premières étapes : votre formule », N24.12 « À faire : nombre de factures », N24.13 « Passer à l’année, revenir au mois », EM24.13 à EM24.16 (e-mails : nombre de factures proche, au-delà du nombre, facture de l’année, année qui se renouvelle), et leur ligne au sommaire (1 page)  
  règles : ecrans.md (maquette et images) ; plan.json, nouveaux_ecrans  
  bande · Ajout · une carte par écran nouveau des lots AB1 à AB4 dans le dossier (22 écrans : plan.json, nouveaux_ecrans), rangée dans la section de son numéro, comme les autres cartes (titre, façon « Nouvel écran », nom de la page, une phrase, « Ouvrir la page », quatre images) ; sections nouvelles N24.10 « Changer votre formule et vos options », N24.11 « Premières étapes : votre formule », N24.12 « À faire : nombre de factures », N24.13 « Passer à l’année, revenir au mois », EM24.13 à EM24.16 (e-mails : nombre de factures proche, au-delà du nombre, facture de l’année, année qui se renouvelle), et leur ligne au sommaire (ecrans.md (maquette et images) ; plan.json, nouveaux_ecrans)
- Y201 · Ajout · la règle sombre des liens de la passe C (etude-v/passe-c/palette_c.py, « galeries ») ; une galerie n’a pas de bande : la correction est dite dans images-module-1d/LISEZMOI-ECH-AB4.md (1 page)  
  règles : décision de l’éditeur du 19/12/2026 (etude-v/passe-c/mesure/abonnements-exclus.txt) ; ecrans.md (palette)  
  bande · Ajout · la règle sombre des liens de la passe C (etude-v/passe-c/palette_c.py, « galeries ») ; une galerie n’a pas de bande : la correction est dite dans images-module-1d/LISEZMOI-ECH-AB4.md (décision de l’éditeur du 19/12/2026 (etude-v/passe-c/mesure/abonnements-exclus.txt) ; ecrans.md (palette))

## Écrans nouveaux

### images-module-24/N24.1-abonnement-a-l-annee.html (AB1)

- Ce qui se montre : page « Abonnement » de SARL Hôtel des Tilleuls, payée à l’année, le 03/12/2027, après la hausse à 40 factures du jour ; état « rempli »
- Départ : images-module-24/N24.1-abonnement-actif.html
- Compte : S. Renaud · Propriétaire · SARL Hôtel des Tilleuls
- À 390 px : une colonne
- Règles : abonnements-formules.md l. 39, l. 40, l. 41 ; l. 54, l. 57, l. 60, l. 61 ; QM166, QM168
- Données : donnees-fixes-proposees.md, Hôtel des Tilleuls
- Textes :
  - « Formule Complète · à l’année, jusqu’au 05/02/2028 »
  - « 70,55 € HT par mois, payés à l’année : 846,60 € HT pour douze mois, 15 % de moins compris ; la Complète, avec 1 établissement, 3 comptes et 20 factures compris ; votre option : 20 factures en plus. »
  - « Votre année Ligne Période Jours ou nombre HT Taux »
  - « Formule Complète · avec Hôtel des Tilleuls HTL · Métropole (siège) du 06/02/2027 au 05/02/2028 12 mois 805,80 € 20 % »
  - « Factures en plus · 40 par mois, dont 20 comprises du 03/12/2027 au 05/02/2028 65 jours sur 365 7,27 € 20 % »
  - « Vos factures ce mois-ci : 4 sur 40 au 03/12/2027 »
  - « Factures au-delà : chaque mois, 0,30 € HT la facture, sans remise, sur une facture du 1er du mois suivant. »
  - « Année payée : facture T4W8HN2Q6ZKD9R3V-000001 du 06/02/2027 · 966,96 € TTC · payée le 20/02/2027 »
  - « Hausse du 03/12/2027 : facture T4W8HN2Q6ZKD9R3V-000004 · 8,72 € TTC · prélèvement prévu le 17/12/2027 »
  - « Prochaine année 06/02/2028 Montant prévu 846,60 € HT, 1 015,92 € TTC Prélèvement prévu 20/02/2028 »
  - « Payé à l’année : la résiliation prend effet à la fin de l’année payée, le 05/02/2028 ; rien n’est remboursé. »
  - « Changer votre formule et vos options »
  - « Revenir au paiement chaque mois »
  - « Résilier l’abonnement »

### images-module-24/N24.1-abonnement-nombre-de-factures-proche.html (AB1)

- Ce qui se montre : page « Abonnement » de SARL Hôtel des Tilleuls le 24/11/2027 (état illustratif), avant la hausse : 16 factures sur 20 ; état « alerte à 80 % »
- Départ : images-module-24/N24.1-abonnement-a-l-annee.html
- Compte : S. Renaud · Propriétaire · SARL Hôtel des Tilleuls
- À 390 px : une colonne
- Règles : abonnements-formules.md l. 31, l. 33 ; QM172
- Données : donnees-fixes-proposees.md, Hôtel des Tilleuls
- Textes :
  - « Vous avez fait 16 factures sur les 20 de votre forfait ce mois-ci. Au-delà, chaque facture coûte 0,30 € HT, comptée à la fin du mois ; rien ne s’arrête. »
  - « Prendre plus de factures »
  - « Vos factures ce mois-ci : 16 sur 20 au 24/11/2027 »
  - « la Complète, avec 1 établissement, 3 comptes et 20 factures compris ; aucune option. »

### images-module-24/N24.1-abonnement-au-dela-du-nombre.html (AB1)

- Ce qui se montre : page « Abonnement » de SARL Hôtel des Tilleuls le 30/11/2027 (état illustratif) : 27 factures sur 20, 7 au-delà ; état « au-delà du nombre choisi »
- Départ : images-module-24/N24.1-abonnement-a-l-annee.html
- Compte : S. Renaud · Propriétaire · SARL Hôtel des Tilleuls
- À 390 px : une colonne
- Règles : abonnements-formules.md l. 31, l. 33 ; l. 53 ; QM169, QM172
- Données : donnees-fixes-proposees.md, Hôtel des Tilleuls
- Textes :
  - « 27 factures sur 20 ce mois-ci : 7 au-delà, 2,10 € HT, sur une facture du 01/12/2027. Vos factures partent et votre caisse vend. »
  - « Prendre plus de factures »
  - « Vos factures ce mois-ci : 27 sur 20 au 30/11/2027 »

### images-module-24/N24.1-abonnement-baisse-a-venir.html (AB1)

- Ce qui se montre : page « Abonnement » de SAS Mobile Express le 03/12/2027, après une baisse de 200 à 150 factures par mois enregistrée ce jour ; état « baisse à venir »
- Départ : images-module-24/N24.1-abonnement-actif.html
- Compte : S. Haddad · Propriétaire · SAS Mobile Express
- À 390 px : une colonne
- Règles : abonnements-formules.md l. 34, l. 35 ; l. 56 ; QM162
- Données : donnees-fixes-proposees.md, Mobile Express
- Textes :
  - « Le 01/01/2028, vos factures en plus passent de 180 à 130 : votre abonnement passera à 235,00 € HT (275,70 € TTC) par mois. »
  - « Annuler ce changement »
  - « Total HT prévu 245,00 € TVA 42,70 € Total TTC prévu 287,70 € »

### images-module-24/N24.1-abonnement-annee-qui-se-renouvelle.html (AB1)

- Ce qui se montre : page « Abonnement » de SARL Hôtel des Tilleuls le 07/01/2028 (état illustratif), trente jours avant le renouvellement ; état « renouvellement annoncé »
- Départ : images-module-24/N24.1-abonnement-a-l-annee.html
- Compte : S. Renaud · Propriétaire · SARL Hôtel des Tilleuls
- À 390 px : une colonne
- Règles : abonnements-formules.md l. 40 ; QM167 ; C. com., L. 441-1
- Données : donnees-fixes-proposees.md, Hôtel des Tilleuls
- Textes :
  - « Votre année payée se renouvelle le 06/02/2028 : 846,60 € HT, 1 015,92 € TTC, pour douze mois payés d’avance et non remboursés. Vous pouvez revenir au paiement chaque mois ou résilier jusqu’au 05/02/2028. »
  - « Revenir au paiement chaque mois »
  - « Résilier l’abonnement »

### images-module-24/N24.10-changer-votre-formule-fenetre.html (AB1)

- Ce qui se montre : fenêtre « Changer votre formule et vos options » de SAS Mobile Express, baisse de 200 à 150 factures par mois ; état « rempli »
- Départ : images-module-24/N24.1-abonnement-actif.html
- Compte : S. Haddad · Propriétaire · SAS Mobile Express
- À 390 px : les formules en liste, une par ligne, puis les options
- Règles : abonnements-formules.md l. 21, l. 26, l. 27, l. 34, l. 35 ; abonnements.md l. 73 ; QM162, QM178
- Données : donnees-fixes-proposees.md, Mobile Express
- Textes :
  - « Changer votre formule et vos options »
  - « Simple 13 € HT »
  - « Essentielle 25 € HT »
  - « Étendue 45 € HT »
  - « Complète 79 € HT · votre formule »
  - « Votre déclaration de TVA (CA3) : ses lignes préparées, déposée par vous »
  - « Votre déclaration de TVA déposée par votre cabinet, après votre accord »
  - « Établissements 5, dont 1 compris : ils suivent vos établissements ouverts »
  - « Comptes 13, dont 3 compris : ils suivent votre équipe »
  - « Factures par mois 150 (aujourd’hui 200) »
  - « Dès le 01/01/2028 : 235,00 € HT par mois (275,70 € TTC), au lieu de 245,00 € HT. »
  - « Une baisse prend effet le 1er du mois suivant ; vous pouvez l’annuler jusque-là. »
  - « Code de votre application d’authentification »
  - « Annuler »
  - « Enregistrer le changement »

### images-module-24/N24.10-changer-votre-formule-sous-la-complete.html (AB1)

- Ce qui se montre : même fenêtre, l’Étendue choisie : ce que SAS Mobile Express perd de la Complète ; état « avertissement »
- Départ : images-module-24/N24.10-changer-votre-formule-fenetre.html
- Compte : S. Haddad · Propriétaire · SAS Mobile Express
- À 390 px : une colonne
- Règles : abonnements-formules.md l. 24, l. 25, l. 35 ; l. 51 ; comptabilite.md l. 110 ; QM156, QM163, QM175
- Données : donnees-fixes-proposees.md, Mobile Express
- Textes :
  - « Étendue 45 € HT »
  - « Dès le 01/01/2028 : 211,00 € HT par mois (246,90 € TTC), au lieu de 245,00 € HT. »
  - « Ce jour-là, votre lien avec Cabinet Exemple prend fin ; votre comptabilité générale passe en lecture seule : elle se lit, se télécharge et s’exporte, et vos écritures s’exportent toujours au format du FEC ; le paiement de vos factures par un lien s’arrête. Rien ne s’efface. »
  - « Votre déclaration de TVA (CA3) reste préparée ; c’est vous qui la déposez. »
  - « Enregistrer le changement »

### images-module-24/N24.10-changer-votre-formule-refus-poste-reconnu.html (AB1)

- Ce qui se montre : refus de « Changer votre formule et vos options » depuis un poste reconnu ; état « refus »
- Départ : images-module-24/N24.4-resilier-refus-poste-reconnu.html
- Compte : S. Haddad · Propriétaire · SAS Mobile Express
- À 390 px : une colonne
- Règles : abonnements.md l. 73 ; QM178
- Données : données fixes telles quelles
- Textes :
  - « L’abonnement ne se gère pas depuis un poste reconnu. »
  - « Fermer »

### images-module-24/N24.10-prendre-plus-de-factures-a-l-annee.html (AB1)

- Ce qui se montre : fenêtre « Changer votre formule et vos options » de SARL Hôtel des Tilleuls, payée à l’année : de 20 à 40 factures par mois ; état « hausse en cours d’année »
- Départ : images-module-24/N24.1-abonnement-a-l-annee.html
- Compte : S. Renaud · Propriétaire · SARL Hôtel des Tilleuls
- À 390 px : une colonne
- Règles : abonnements-formules.md l. 41 ; l. 54, l. 57 ; QM168, QM176
- Données : donnees-fixes-proposees.md, Hôtel des Tilleuls
- Textes :
  - « Factures par mois 40 (aujourd’hui 20) »
  - « Aujourd’hui : 7,27 € HT (8,72 € TTC), pour les 65 jours qui restent de votre année payée, 15 % de moins compris. La facture part aujourd’hui et se prélève le 17/12/2027. »
  - « Dès le 06/02/2028, votre année coûte 846,60 € HT. »
  - « Code de votre application d’authentification »
  - « Annuler »
  - « Enregistrer le changement »

### images-module-24/N24.13-passer-a-l-annee-fenetre.html (AB1)

- Ce qui se montre : fenêtre « Passer à l’année » de SAS Mobile Express ; état « rempli »
- Départ : images-module-24/N24.1-abonnement-actif.html
- Compte : S. Haddad · Propriétaire · SAS Mobile Express
- À 390 px : une colonne
- Règles : abonnements-formules.md l. 39, l. 40 ; l. 54, l. 57, l. 60 ; QM166
- Données : donnees-fixes-proposees.md, Mobile Express
- Textes :
  - « Passer à l’année »
  - « Dès le 01/01/2028 : 2 499,00 € HT (2 934,54 € TTC) pour douze mois, payés d’avance, au lieu de 2 940,00 € HT en douze mois : 441,00 € HT de moins. »
  - « Facture le 01/01/2028, prélevée le 15/01/2028. Décembre reste payé au mois. »
  - « Rien n’est remboursé si vous baissez, fermez un établissement ou résiliez avant la fin de l’année : la résiliation prend alors effet le 31/12/2028. »
  - « Vos factures au-delà restent facturées chaque mois, 0,30 € HT la facture, sans remise. »
  - « Code de votre application d’authentification »
  - « Annuler »
  - « Passer à l’année »

### images-module-24/N24.13-revenir-au-mois-fenetre.html (AB1)

- Ce qui se montre : fenêtre « Revenir au paiement chaque mois » de SARL Hôtel des Tilleuls ; état « rempli »
- Départ : images-module-24/N24.1-abonnement-a-l-annee.html
- Compte : S. Renaud · Propriétaire · SARL Hôtel des Tilleuls
- À 390 px : une colonne
- Règles : abonnements-formules.md l. 40 ; l. 49, l. 53 ; QM166
- Données : donnees-fixes-proposees.md, Hôtel des Tilleuls
- Textes :
  - « Revenir au paiement chaque mois »
  - « Votre année payée va jusqu’au 05/02/2028. Dès le 06/02/2028, vous payez chaque mois : 83,00 € HT (99,60 € TTC) ; la première facture, le 01/03/2028, compte les jours du 06/02 au 29/02/2028 : 68,69 € HT (82,43 € TTC). »
  - « Code de votre application d’authentification »
  - « Annuler »
  - « Revenir au paiement chaque mois »

### images-module-24/N24.4-resilier-a-l-annee.html (AB1)

- Ce qui se montre : fenêtre « Résilier l’abonnement » de SARL Hôtel des Tilleuls, payée à l’année ; état « rempli »
- Départ : images-module-24/N24.4-resilier-fenetre.html
- Compte : S. Renaud · Propriétaire · SARL Hôtel des Tilleuls
- À 390 px : une colonne
- Règles : abonnements-formules.md l. 60, l. 61 ; QM179 ; C. civ., 1103
- Données : donnees-fixes-proposees.md, Hôtel des Tilleuls
- Textes :
  - « Résilier l’abonnement »
  - « Payé à l’année : votre abonnement prend fin le 05/02/2028 au soir, à la fin de l’année payée. Rien n’est remboursé ; d’ici là, tout reste ouvert, et votre export et votre départ se font quand vous voulez. »
  - « Vous pourrez annuler la résiliation jusqu’au 05/02/2028. »
  - « Code de votre application d’authentification »
  - « Annuler »
  - « Confirmer la résiliation »

### images-module-24/N24.6-facture-de-l-annee.html (AB2)

- Ce qui se montre : aperçu de la facture de l’année T4W8HN2Q6ZKD9R3V-000001 de SARL Hôtel des Tilleuls, du 06/02/2027 ; état « rempli »
- Départ : images-module-24/N24.6-facture-de-piliqi-deux-territoires.html
- Compte : S. Renaud · Propriétaire · SARL Hôtel des Tilleuls
- À 390 px : une colonne
- Règles : abonnements-formules.md l. 54, l. 57, l. 58 ; QM166 ; CGI, art. 289, I, 1, c ; CGI, ann. II, art. 242 nonies A, I, 8° à 11°
- Données : donnees-fixes-proposees.md, Hôtel des Tilleuls
- Textes :
  - « Facture n° T4W8HN2Q6ZKD9R3V-000001 »
  - « Date d’émission : 06/02/2027 »
  - « Échéance : 20/02/2027 »
  - « Facturé à SARL Hôtel des Tilleuls · 3 place des Tilleuls, 21200 Beaune »
  - « Prestations de services Abonnement PILIQI du 06/02/2027 au 05/02/2028, payé d’avance »
  - « Formule Complète · avec Hôtel des Tilleuls HTL · Métropole (siège) 12 mois × 79,00 € 948,00 € »
  - « Paiement à l’année, 15 % −142,20 € »
  - « Total HT 805,80 € TVA à 20 % 161,16 € Total TTC 966,96 € »
  - « Factures au-delà : facturées chaque mois, à part, sans remise. »

### images-module-24/N24.6-facture-factures-au-dela.html (AB2)

- Ce qui se montre : aperçu de la facture des factures au-delà de novembre 2027, T4W8HN2Q6ZKD9R3V-000003, de SARL Hôtel des Tilleuls ; état « rempli »
- Départ : images-module-24/N24.6-facture-de-piliqi-deux-territoires.html
- Compte : S. Renaud · Propriétaire · SARL Hôtel des Tilleuls
- À 390 px : une colonne
- Règles : abonnements-formules.md l. 53, l. 57 ; l. 31 ; QM169
- Données : donnees-fixes-proposees.md, Hôtel des Tilleuls
- Textes :
  - « Facture n° T4W8HN2Q6ZKD9R3V-000003 »
  - « Date d’émission : 01/12/2027 »
  - « Échéance : 15/12/2027 »
  - « Factures au-delà · 27 factures pour 20 · novembre 2027 7 0,30 € 2,10 € »
  - « Total HT 2,10 € TVA à 20 % 0,42 € Total TTC 2,52 € »

### images-module-24/N24.6-facture-hausse-en-cours-d-annee.html (AB2)

- Ce qui se montre : aperçu de la facture de la hausse du 03/12/2027, T4W8HN2Q6ZKD9R3V-000004, de SARL Hôtel des Tilleuls ; état « rempli »
- Départ : images-module-24/N24.6-facture-de-piliqi-deux-territoires.html
- Compte : S. Renaud · Propriétaire · SARL Hôtel des Tilleuls
- À 390 px : une colonne
- Règles : abonnements-formules.md l. 41 ; l. 57 ; QM168, QM176
- Données : donnees-fixes-proposees.md, Hôtel des Tilleuls
- Textes :
  - « Facture n° T4W8HN2Q6ZKD9R3V-000004 »
  - « Date d’émission : 03/12/2027 »
  - « Échéance : 17/12/2027 »
  - « Factures en plus · de 20 à 40 par mois · du 03/12/2027 au 05/02/2028 · 65 jours sur 365 · 40,80 € pour un an, 15 % de moins compris 7,27 € »
  - « Total HT 7,27 € TVA à 20 % 1,45 € Total TTC 8,72 € »

### images-module-24/EM24.13-email-nombre-de-factures-proche.html (AB3)

- Ce qui se montre : e-mail du 24/11/2027 à S. Renaud : 16 factures sur 20 ; état « rempli »
- Départ : images-module-24/EM24.11-email-le-prix-change.html
- Compte : e-mail à S. Renaud (SARL Hôtel des Tilleuls)
- À 390 px : une colonne
- Règles : abonnements-formules.md l. 33 ; QM172
- Données : donnees-fixes-proposees.md, Hôtel des Tilleuls
- Textes :
  - « Objet : 16 factures sur les 20 de votre forfait »
  - « Au-delà, chaque facture coûte 0,30 € HT, comptée à la fin du mois ; rien ne s’arrête. Vous pouvez prendre plus de factures dès aujourd’hui. »
  - « Voir mon abonnement »

### images-module-24/EM24.14-email-premiere-facture-au-dela.html (AB3)

- Ce qui se montre : e-mail du 27/11/2027 à S. Renaud : première facture au-delà ; état « rempli »
- Départ : images-module-24/EM24.11-email-le-prix-change.html
- Compte : e-mail à S. Renaud (SARL Hôtel des Tilleuls)
- À 390 px : une colonne
- Règles : abonnements-formules.md l. 33 ; QM172
- Données : donnees-fixes-proposees.md, Hôtel des Tilleuls
- Textes :
  - « Objet : votre première facture au-delà de 20 ce mois-ci »
  - « Elle part, comme les suivantes : chacune coûte 0,30 € HT, sur une facture du 01/12/2027. »
  - « Voir mon abonnement »

### images-module-24/EM24.15-email-formule-ou-options-changees.html (AB3)

- Ce qui se montre : e-mail du 03/12/2027 à S. Haddad et L. Fontaine : 150 factures par mois dès le 01/01/2028 ; état « rempli »
- Départ : images-module-24/EM24.11-email-le-prix-change.html
- Compte : e-mail à S. Haddad et L. Fontaine (SAS Mobile Express)
- À 390 px : une colonne
- Règles : abonnements-formules.md l. 34 ; QM178
- Données : donnees-fixes-proposees.md, Mobile Express
- Textes :
  - « Objet : votre abonnement change le 01/01/2028 »
  - « S. Haddad a choisi 150 factures par mois au lieu de 200. Dès le 01/01/2028, votre abonnement coûte 235,00 € HT (275,70 € TTC) par mois. »
  - « Voir mon abonnement »

### images-module-24/EM24.16-email-annee-qui-se-renouvelle.html (AB3)

- Ce qui se montre : e-mail du 07/01/2028 à S. Renaud : l’année se renouvelle le 06/02/2028 ; état « rempli »
- Départ : images-module-24/EM24.11-email-le-prix-change.html
- Compte : e-mail à S. Renaud (SARL Hôtel des Tilleuls)
- À 390 px : une colonne
- Règles : abonnements-formules.md l. 40 ; QM167
- Données : donnees-fixes-proposees.md, Hôtel des Tilleuls
- Textes :
  - « Objet : votre année PILIQI se renouvelle le 06/02/2028 »
  - « 846,60 € HT, 1 015,92 € TTC, pour douze mois payés d’avance et non remboursés. Vous pouvez revenir au paiement chaque mois ou résilier jusqu’au 05/02/2028. »
  - « Voir mon abonnement »

### images-module-24/N24.12-a-faire-nombre-de-factures.html (AB3)

- Ce qui se montre : « À faire » de SARL Hôtel des Tilleuls le 24/11/2027 : 16 factures sur 20 ; état « alerte à 80 % »
- Départ : images-module-1d/images-module-24-E24.6-a-faire-changement-de-prix.html
- Compte : S. Renaud · Propriétaire · SARL Hôtel des Tilleuls
- À 390 px : une colonne
- Règles : abonnements-formules.md l. 33 ; QM172
- Données : donnees-fixes-proposees.md, Hôtel des Tilleuls
- Textes :
  - « Pour information Abonnement · 16 factures sur les 20 de votre forfait ce mois-ci. Au-delà, 0,30 € HT la facture. »
  - « Voir mon abonnement »

### images-module-24/N24.11-premieres-etapes-votre-formule.html (AB4)

- Ce qui se montre : premières étapes de SAS Brasserie du Quai le 03/12/2027 : « Votre formule », la Complète choisie ; état « rempli »
- Départ : images-module-1d/images-module-24-E24.8-premieres-etapes-rien-n-est-facture.html
- Compte : É. Garnier · Propriétaire · SAS Brasserie du Quai
- À 390 px : les formules en liste
- Règles : abonnements-formules.md l. 21 à l. 28, l. 34, l. 39, l. 42 ; l. 62 ; QM177, QM181
- Données : donnees-fixes-proposees.md, Brasserie du Quai
- Textes :
  - « Votre formule »
  - « Ce qu’il vous faut »
  - « Simple 13 € HT »
  - « Essentielle 25 € HT »
  - « Étendue 45 € HT »
  - « Complète 79 € HT · choisie »
  - « Votre déclaration de TVA (CA3) : ses lignes préparées, déposée par vous »
  - « Votre déclaration de TVA déposée par votre cabinet, après votre accord »
  - « Paiement Chaque mois · À l’année, 15 % de moins »
  - « Factures par mois 20 »
  - « Établissements 2, dont 1 compris : 20,00 € HT pour Le Petit Quai »
  - « Comptes 3, compris »
  - « Votre abonnement dès la validation : 99,00 € HT (118,80 € TTC) par mois. »
  - « Rien n’est facturé avant la validation ; vous changez votre choix jusque-là. »
  - « Enregistrer »

### images-module-24/N24.11-societe-invitee-par-son-cabinet.html (AB4)

- Ce qui se montre : premières étapes d’une société invitée par Cabinet Exemple (SAS Boulangerie des Quais, R24.1) : la Complète choisie d’office ; état « invitée »
- Départ : images-module-24/N24.11-premieres-etapes-votre-formule.html
- Compte : Propriétaire · SAS Boulangerie des Quais (invitée par Cabinet Exemple, R24.1)
- À 390 px : une colonne
- Règles : abonnements-formules.md l. 34 ; l. 51 ; QM164, QM177
- Données : données fixes de R24.1 (Boulangerie des Quais, deux établissements)
- Textes :
  - « Complète 79 € HT · choisie : elle a votre lien avec Cabinet Exemple »
  - « Dans une autre formule, l’invitation de votre cabinet attend que vous preniez la Complète. »
  - « Votre abonnement dès la validation : 99,00 € HT (118,80 € TTC) par mois. »

## Pages relues, sans changement

- images-module-24/E24.5-creation-derniere-etape-avant-la-validation.html : « Rien n’est facturé avant la validation » reste vrai
- site-public/SP2-ce-que-fait-piliqi.html : « Ce paiement est dans la formule Complète. » reste vrai
- images-module-11/N11.1-* : les conditions générales de N11 (partie 2b) n’ont aucune clause d’abonnement : la partie « L’abonnement » des conditions générales est E24.9, changée en AB4
- images-module-24/E24.4-menu-societe-abonnement.html : aucun prix d’abonnement
- images-module-24/E24.9-conditions-generales-abonnement.html : écran gardé de la maquette unique, tel quel (abonnements-exclus.txt) : sa page à part créée en AB4 porte les quatre formules et la palette, comme la passe C le fait pour un écran gardé
- images-module-24/E24.9-conditions-changent-prix.html : idem, page à part créée en AB4

## À ajouter ailleurs (QM182 à QM184)

Pages hors de l’abonnement que les questions QM182 à QM184 changent ; leur changement exact est dans a-ajouter-ailleurs.md, avec le texte corrigé du changement W2 de N5.13 (formule Légère). Les pages à part de E26.6 et de E24.11, que QM182 change aussi, sont dans AB4.

- images-module-1d/images-module-25-E25.1-journal-d-audit-actes-de-l-editeur.html (QM182) : « 49 entrées. » devient « 46 entrées. » et « Affichage de 1 à 25 sur 49 résultats » devient « Affichage de 1 à 25 sur 46 résultats » : le journal perd les trois lignes du 02/11/2027 (page 2) ; les lignes de la page 1 ne changent pas ; page du lot V6 du plan V, passé
- images-module-1d/images-module-25-E25.1-journal-d-audit-intervention-de-l-editeur.html (QM182) : les deux mêmes changements
- images-module-25/N25.4-fiche-societe-validee.html (QM183) : « Établissements 4 » devient « Établissements 5 »
- images-module-25/N25.4-fiche-societe-validee-etablissements.html (QM183) : une ligne de plus : Saint-Denis · Centre (SDE), 97400 Saint-Denis, SIRET 005 569 900 00078, La Réunion, « Vente, revente d’articles » (donnees-fixes-proposees.md)
- images-module-25/N25.10-*.html (5 pages), N25.4-fiche-societe-suspendue-editeur, N25.3-societes-liste, N25.12-journal-* (3 pages), index.html de la partie 25 (QM184) : « SARL Atelier Morel » devient « SAS Atelier Morel »

## Pages partagées

- Avec les lots K (étude des caisses) : aucune.
- Avec W2 : images-module-05/N5.13-proposer-depuis-le-stock-bas-formule-legere.html : aucune page commune, mais l’état nouveau de W2 nomme la formule Légère, qui n’existe plus : les quantités proposées depuis le stock bas sont dans l’Étendue et la Complète (abonnements-formules.md l. 24 et l. 36) ; l’état devient « formule Simple ou Essentielle » (QM140 de W2 à relire avec les quatre formules) ; W2 n’est pas changé ici : texte corrigé de Z140, Z141, Z142 et de la page dans a-ajouter-ailleurs.md
- Avec W3 : site-public/SP10-aide-et-contact.html : aucune page commune : « Demander un devis » (SP8, AB4) ouvre « Écrire à l’éditeur » que W3 ajoute ; AB4 vient après W3 (ordre_des_lots)

## Ce que deviennent les 63 pages de W4 et W5

- images-module-24/N24.1-abonnement-actif.html (W4) : AB1
- images-module-24/N24.1-abonnement-carte-expire.html (W4) : AB1
- images-module-24/N24.1-abonnement-en-retard.html (W4) : AB1
- images-module-24/N24.1-abonnement-mandat-revoque.html (W4) : AB1
- images-module-24/N24.1-abonnement-paiement-echoue.html (W4) : AB1
- images-module-24/N24.1-abonnement-poste-reconnu.html (W4) : AB1
- images-module-24/N24.1-abonnement-prix-annonce.html (W4) : AB1
- images-module-24/N24.1-abonnement-resiliation-a-venir.html (W4) : AB1
- images-module-24/N24.1-abonnement-resiliee.html (W4) : AB1
- images-module-24/N24.1-abonnement-suspendue-par-l-editeur.html (W4) : AB1
- images-module-24/N24.1-abonnement-suspendue-pour-impaye.html (W4) : AB1
- images-module-24/N24.1-abonnement-suspension-annoncee.html (W4) : AB1
- images-module-24/N24.1-abonnement-vue-de-l-administrateur.html (W4) : AB1
- images-module-1d/images-module-24-N24.1-abonnement-vue-de-l-administrateur.html (W4) : AB1
- images-module-1c/images-module-24-N24.1-abonnement-vue-de-l-administrateur.html (W4) : AB1
- images-module-24/N24.1-abonnement-cabinet.html (W4) : AB1
- images-module-1d/images-module-24-N24.1-abonnement-cabinet.html (W4) : AB1
- images-module-24/N24.1-abonnement-cabinet-espace-du-cabinet.html (W4) : AB1
- images-module-1d/images-module-24-N24.1-abonnement-cabinet-espace-du-cabinet.html (W4) : AB1
- images-module-24/N24.4-resilier-date-future.html (W4) : AB2
- images-module-24/N24.4-resilier-fenetre.html (W4) : AB2
- images-module-24/N24.4-resilier-refus-code.html (W4) : AB2
- images-module-24/N24.4-resilier-refus-nom.html (W4) : AB2
- images-module-24/N24.4-resilier-refus-poste-reconnu.html (W4) : AB2
- images-module-24/N24.1-abonnement-changement-de-formule-a-venir.html (W4) : abandonnée
- images-module-24/N24.1-abonnement-limite-proche.html (W4) : abandonnée
- images-module-24/N24.1-abonnement-au-dela-de-la-limite.html (W4) : abandonnée
- images-module-24/N24.10-fenetre-changer-de-formule-monter.html (W4) : abandonnée
- images-module-24/N24.10-fenetre-changer-de-formule-descendre.html (W4) : abandonnée
- images-module-24/N24.10-refus-poste-reconnu.html (W4) : abandonnée
- images-module-24/N24.3-fenetre-carte.html (W5) : AB2
- images-module-24/N24.3-fenetre-code-incorrect.html (W5) : AB2
- images-module-24/N24.3-fenetre-prelevement-sepa.html (W5) : AB2
- images-module-24/N24.3-regler-maintenant-choix.html (W5) : AB2
- images-module-24/N24.3-regler-maintenant-rien-a-payer.html (W5) : AB2
- images-module-24/N24.3-regler-maintenant-virement.html (W5) : AB2
- images-module-24/N24.5-reactiver-fenetre.html (W5) : AB2
- images-module-24/N24.5-reactiver-refus-societe-effacee.html (W5) : AB2
- images-module-24/N24.5-reactiver-refus-societe-revoquee.html (W5) : AB2
- images-module-1d/images-module-24-E24.1-verification-validee-abonnement-administrateur.html (W5) : AB4
- images-module-1c/images-module-24-E24.1-verification-validee-abonnement-administrateur.html (W5) : AB4
- images-module-1d/images-module-24-E24.1-verification-validee-abonnement-proprietaire.html (W5) : AB4
- images-module-1d/images-module-24-E24.5-creation-derniere-etape-apres-la-validation.html (W5) : AB4
- images-module-1d/images-module-24-E24.6-a-faire-changement-de-prix.html (W5) : AB3
- images-module-1d/images-module-24-E24.8-premieres-etapes-rien-n-est-facture.html (W5) : AB4
- images-module-1d/images-module-24-E24.9-conditions-generales-abonnement.html (W5) : AB4
- images-module-1d/images-module-24-E24.9-conditions-changent-prix.html (W5) : AB4
- images-module-24/EM24.11-email-le-prix-change.html (W5) : AB3
- images-module-24/N24.6-facture-de-piliqi-deux-territoires.html (W5) : AB2
- images-module-24/N24.6-avoir-de-piliqi.html (W5) : AB2
- images-module-24/N24.8-changement-de-prix.html (W5) : AB2
- images-module-25/N25.16-avoir-de-piliqi.html (W5) : AB2
- images-module-25/N25.16-facture-de-piliqi.html (W5) : AB2
- images-module-25/N25.4-fiche-societe-validee-abonnement.html (W5) : AB2
- site-public/SP8-abonnements.html (W5) : AB4
- images-module-24/N24.10-fenetre-choisir-la-formule-avant-la-validation.html (W5) : abandonnée
- images-module-24/N24.11-premieres-etapes-choisir-votre-formule.html (W5) : abandonnée
- images-module-24/N24.12-a-faire-limite-de-factures.html (W5) : abandonnée
- images-module-24/N24.6-facture-de-piliqi-avec-supplement.html (W5) : abandonnée
- images-module-24/N24.6-facture-de-piliqi-deux-formules-dans-le-mois.html (W5) : abandonnée
- images-module-24/EM24.13-email-limite-proche.html (W5) : abandonnée
- images-module-24/EM24.14-email-limite-depassee.html (W5) : abandonnée
- images-module-24/EM24.15-email-formule-changee.html (W5) : abandonnée

## Questions touchées

- QM155 · Factures comptées : avoirs, factures d'acompte, factures hors plateforme, facture qui en remplace une autre : option a, comptent une fois chacune les factures émises (série « FAC », facture faite d'un ticket, facture d'acompte) et les factures reçues par la plateforme, toutes territoires compris ; ne comptent jamais les avoirs, émis ou reçus, ni la facture qui remplace une facture annulée par un avoir, ni les tickets, les devis, les reçus et les factures de PILIQI. Pourquoi : une facture d'acompte est une vraie fac… (pages : N24.1-abonnement-actif, N24.1-abonnement-cabinet, N24.1-abonnement-cabinet-espace-du-cabinet, N24.1-abonnement-carte-expire, N24.1-abonnement-en-retard, N24.1-abonnement-mandat-revoque, N24.1-abonnement-paiement-echoue, N24.1-abonnement-poste-reconnu, N24.1-abonnement-prix-annonce, N24.1-abonnement-resiliation-a-venir, N24.1-abonnement-suspension-annoncee, N24.1-abonnement-vue-de-l-administrateur, N24.3-fenetre-carte, N24.3-fenetre-code-incorrect, N24.3-fenetre-prelevement-sepa, N24.3-regler-maintenant-choix, N24.3-regler-maintenant-rien-a-payer, N24.3-regler-maintenant-virement, N24.4-resilier-date-future, N24.4-resilier-fenetre, N24.4-resilier-refus-code, N24.4-resilier-refus-nom, N24.4-resilier-refus-poste-reconnu, images-module-24-N24.1-abonnement-cabinet, images-module-24-N24.1-abonnement-cabinet-espace-du-cabinet, images-module-24-N24.1-abonnement-vue-de-l-administrateur)
- QM156 · « Sans comptable » et abonnements.md l. 42 (remplacée par abonnements-formules.md l. 51) : option a, le cabinet lié et l'expert-comptable déclaré ne sont que dans la Complète ; dans la Complète, la formule ne limite jamais ce que lit ou fait le comptable (le reste de l. 42 est gardé) ; une société qui quitte la Complète voit son lien ou sa déclaration finir le jour où la baisse prend effet, avec la copie des échanges en PDF de echanges-cabinet-client.md ; le cabinet garde son dossier, sans lien. … (pages : N24.10-changer-votre-formule-sous-la-complete)
- QM157 · Les relances des factures impayées dans chaque formule : option a, oui, dans chaque formule. Pourquoi : activites-et-limites.md l. 27 met les relances dans « ce qu'a tout établissement, sans case » ; la page les écrit dans « Vendre » ; les retirer de la Simple obligerait à suivre les impayés hors de PILIQI. (pages : règles seulement)
- QM158 · Le territoire de chaque ligne, l'établissement compris, la société de plusieurs territoires : option a, la ligne de la formule, celle des comptes en plus, celle des factures en plus et celle des factures au-delà prennent le territoire du siège, la société étant servie à son siège ; chaque établissement en plus a sa ligne, à son nom et à la TVA de son territoire ; l'établissement compris dans la formule est celui du siège s'il est ouvert, sinon le plus ancien établissement ouvert ; la ligne « Espace … (pages : N24.1-abonnement-actif, N24.1-abonnement-carte-expire, N24.1-abonnement-en-retard, N24.1-abonnement-mandat-revoque, N24.1-abonnement-paiement-echoue, N24.1-abonnement-poste-reconnu, N24.1-abonnement-prix-annonce, N24.1-abonnement-resiliation-a-venir, N24.1-abonnement-suspension-annoncee, N24.1-abonnement-vue-de-l-administrateur, N24.3-fenetre-carte, N24.3-fenetre-code-incorrect, N24.3-fenetre-prelevement-sepa, N24.3-regler-maintenant-choix, N24.3-regler-maintenant-rien-a-payer, N24.3-regler-maintenant-virement, N24.4-resilier-date-future, N24.4-resilier-fenetre, N24.4-resilier-refus-code, N24.4-resilier-refus-nom, N24.4-resilier-refus-poste-reconnu, images-module-24-E24.5-etablissements-compte-ce-mois, images-module-24-N24.1-abonnement-vue-de-l-administrateur)
- QM159 · Les établissements comptés suivent les établissements ouverts (abonnements.md l. 20) : option a, le nombre d'établissements du forfait est celui des établissements ouverts, jamais un nombre tapé à part : ouvrir ou rouvrir un établissement l'ajoute le jour même ; chaque mois, le fermer l'arrête après son dernier jour (l. 20 gardée) ; à l'année, un établissement fermé reste payé jusqu'à la fin de l'année payée, sans remboursement, et un établissement ouvert en cours d'année se paie pour les jou… (pages : règles seulement)
- QM160 · Les comptes comptés : option a, comptent le propriétaire et chaque membre non retiré, actif ou suspendu, avec ou sans e-mail (identifiant de 8 chiffres) ; ne comptent ni un compte retiré, ni un poste reconnu, ni le cabinet lié, ni l'expert-comptable déclaré, ni un opérateur de l'éditeur ; le nombre suit l'équipe comme les établissements (QM159) : créer un compte l'ajoute le jour même, sans jamais bloquer (l. 83), le retirer l'ar… (pages : règles seulement)
- QM161 · Chaque mois : les jours comptés et les factures en plus : option a, chaque ligne du forfait d'un mois incomplet (mois de la validation, établissement ou compte ajouté ou arrêté, formule montée, jours de suspension, résiliation) se paie au prorata des jours comptés : prix × jours ÷ jours du mois, arrondi une fois au centime (l. 39 et l. 54 gardées) ; le jour d'un changement compte à la plus haute des deux formules (l. 31) ; les factures en plus se paient pour le mo… (pages : règles seulement)
- QM162 · Baisser chaque mois : option a, chaque mois, baisser la formule ou le nombre de factures prend effet le 1er du mois suivant, annulable jusque-là ; la résiliation garde l. 87 (fin du jour choisi) ; un établissement fermé ou un compte retiré s'arrête après son dernier jour (QM159, QM160). Pourquoi : une seule date pour toute baisse choisie, celle des factures que l'éditeur a choisie ; la page publique dit « moins : au mois suivant… (pages : N24.1-abonnement-baisse-a-venir, N24.10-changer-votre-formule-fenetre)
- QM163 · Ce qui se cache quand on baisse : option a, baisser n'efface jamais rien ; ce que la nouvelle formule n'a pas se lit, se télécharge et s'exporte encore, sans geste nouveau : sous l'Essentielle, un devis déjà envoyé par son lien reste acceptable jusqu'à sa date de validité et un contrat de location déjà envoyé jusqu'à sa date, rien de nouveau ne part par lien ; sous l'Étendue, la « TVA » en temps réel, la « Trésorerie », les chiffres clés et… (pages : N24.10-changer-votre-formule-sous-la-complete)
- QM164 · Un client invité par son cabinet, dans une formule sans « Votre comptable » : option a, la société invitée par son cabinet, ou venue par la déclaration de son expert-comptable, trouve la Complète choisie à ses premières étapes, avec « Votre cabinet vous a invité : le lien avec lui est dans la Complète » ; elle peut choisir moins : le lien ne commence pas et reste « En attente » chez le cabinet, sans la raison (l. 49 : le cabinet ne voit rien de l'abonnement) ; il commence le jour où … (pages : N24.11-societe-invitee-par-son-cabinet, R24.1-dossiers-invitations-envoyees-qui-paie, R24.1-inviter-sur-piliqi-qui-paie, images-module-24-R24.1-inviter-sur-piliqi-qui-paie)
- QM165 · Le cabinet d'expertise comptable, sa formule et sa ligne « Espace du cabinet » : option a, le cabinet choisit l'une des quatre formules ; l'espace du cabinet (dossiers, production, échanges, équipe des dossiers) est dans chaque formule, sans prix par dossier et sans supplément ; chaque membre du cabinet est un compte du cabinet et compte comme tel ; sans établissement ouvert, tant qu'il a au moins un lien actif, le cabinet paie sa formule seule, son établissement compris s'appelant « Es… (pages : N24.1-abonnement-cabinet, N24.1-abonnement-cabinet-espace-du-cabinet, images-module-24-N24.1-abonnement-cabinet, images-module-24-N24.1-abonnement-cabinet-espace-du-cabinet)
- QM166 · Passer à l'année, revenir au mois, la facture de l'année et sa TVA : option a, le paiement se choisit aux premières étapes et se change ensuite par le propriétaire seul ; passer à l'année prend effet le 1er du mois suivant (le mois en cours reste payé au mois) ; revenir au mois prend effet à la fin de l'année payée. La facture de l'année part le premier jour de l'année payée, pour les 12 mois (du … au …), chaque ligne avec son prix d'un mois, × 12, et la remise « Paiement à … (pages : N24.1-abonnement-a-l-annee, N24.1-abonnement-actif, N24.1-abonnement-cabinet, N24.1-abonnement-cabinet-espace-du-cabinet, N24.1-abonnement-carte-expire, N24.1-abonnement-en-retard, N24.1-abonnement-mandat-revoque, N24.1-abonnement-paiement-echoue, N24.1-abonnement-prix-annonce, N24.1-abonnement-resiliation-a-venir, N24.1-abonnement-suspension-annoncee, N24.13-passer-a-l-annee-fenetre, N24.13-revenir-au-mois-fenetre, N24.3-fenetre-carte, N24.3-fenetre-code-incorrect, N24.3-fenetre-prelevement-sepa, N24.3-regler-maintenant-choix, N24.3-regler-maintenant-rien-a-payer, N24.3-regler-maintenant-virement, N24.4-resilier-date-future, N24.4-resilier-fenetre, N24.4-resilier-refus-code, N24.4-resilier-refus-nom, N24.6-facture-de-l-annee, images-module-24-E24.9-conditions-generales-abonnement, images-module-24-N24.1-abonnement-cabinet, images-module-24-N24.1-abonnement-cabinet-espace-du-cabinet)
- QM167 · Fin de l'année payée et nouvelle année : option a, l'année se renouvelle d'elle-même pour 12 mois, aux prix en vigueur ce jour-là ; trente jours avant, un e-mail, un bandeau de la page « Abonnement » et l'« À faire » disent au propriétaire et à l'administrateur qui a accès à tous les établissements la date, le montant HT et TTC prévu et comment baisser, revenir au mois ou résilier avant cette date. Pourquoi : le code de la consommation n'impose ri… (pages : EM24.16-email-annee-qui-se-renouvelle, N24.1-abonnement-annee-qui-se-renouvelle, images-module-24-E24.9-conditions-generales-abonnement)
- QM168 · Monter en cours d'année : le calcul et la facture : option a, une facture part le jour même de la hausse : prix d'un an de ce qui est ajouté (prix d'un mois × 12, moins 15 %) × jours qui restent, le jour de la hausse compris ÷ jours de l'année payée (365 ou 366), arrondi une fois au centime ; une formule montée se paie pour la différence de prix ; échéance comme QM176. Exemple : SARL Hôtel des Tilleuls, année du 06/02/2027 au 05/02/2028, passe de 20 à 40 fac… (pages : N24.1-abonnement-a-l-annee, N24.10-prendre-plus-de-factures-a-l-annee, N24.6-facture-hausse-en-cours-d-annee)
- QM169 · Les factures au-delà pour une société payée à l'année : option a, le 1er du mois, une facture part pour les factures au-delà du mois écoulé, seulement s'il y en a, au territoire du siège ; aucune facture sans facture au-delà. Pourquoi : pas de facture à zéro, pas de dette qui s'accumule sur l'année. (pages : N24.1-abonnement-au-dela-du-nombre, N24.6-facture-factures-au-dela)
- QM170 · Rien remboursé, sauf quand l'arrêt vient de l'éditeur : option a, rien n'est remboursé quand la société baisse, résilie, ferme un établissement, retire un compte ou est suspendue pour impayé ; l'éditeur rembourse, par un avoir, les jours entiers payés et non servis quand l'arrêt ou la suspension vient de lui sans faute de la société (fin de l'abonnement avec le préavis de l. 82, suspension par l'éditeur levée sans faute retenue, révocation d'office sans faute) ;… (pages : règles seulement)
- QM171 · Les douze mois de prix gardés (abonnements.md l. 36 (remplacée par abonnements-formules.md l. 37)) et le changement de prix à l'année : option a, pendant les douze mois qui suivent sa validation, la société garde les prix en vigueur à sa validation pour chaque formule et chaque option (établissement, compte, factures en plus, factures au-delà), même si elle change de formule ; à l'année, l'année payée garde ses prix jusqu'à sa fin, et un nouveau prix s'applique à la première année qui commence après sa date ; l. 91 (trois mois d'avis, résil… (pages : images-module-24-E24.9-conditions-generales-abonnement)
- QM172 · Les alertes du nombre de factures : option a, par société et par mois civil : à 80 % du nombre choisi, à ce nombre et à la première facture au-delà, l'« À faire », un bandeau de la page « Abonnement » et un e-mail par seuil le disent au propriétaire et à l'administrateur qui a accès à tous les établissements, avec « Prendre plus de factures » ; rien n'attend de confirmation, rien ne bloque (l. 83). Pourquoi : le compte est pour toute la socié… (pages : EM24.13-email-nombre-de-factures-proche, EM24.14-email-premiere-facture-au-dela, N24.1-abonnement-actif, N24.1-abonnement-au-dela-du-nombre, N24.1-abonnement-cabinet, N24.1-abonnement-cabinet-espace-du-cabinet, N24.1-abonnement-carte-expire, N24.1-abonnement-en-retard, N24.1-abonnement-mandat-revoque, N24.1-abonnement-nombre-de-factures-proche, N24.1-abonnement-paiement-echoue, N24.1-abonnement-poste-reconnu, N24.1-abonnement-prix-annonce, N24.1-abonnement-resiliation-a-venir, N24.1-abonnement-suspension-annoncee, N24.1-abonnement-vue-de-l-administrateur, N24.12-a-faire-nombre-de-factures, N24.3-fenetre-carte, N24.3-fenetre-code-incorrect, N24.3-fenetre-prelevement-sepa, N24.3-regler-maintenant-choix, N24.3-regler-maintenant-rien-a-payer, N24.3-regler-maintenant-virement, N24.4-resilier-date-future, N24.4-resilier-fenetre, N24.4-resilier-refus-code, N24.4-resilier-refus-nom, N24.4-resilier-refus-poste-reconnu, images-module-24-N24.1-abonnement-cabinet, images-module-24-N24.1-abonnement-cabinet-espace-du-cabinet, images-module-24-N24.1-abonnement-vue-de-l-administrateur)
- QM173 · 500 factures ou plus : « sur devis » : option a, « Demander un devis » ouvre « Écrire à l'éditeur » (QL10) avec le sujet « Devis pour 500 factures ou plus · <société> » ; le devis accepté devient une formule datée propre à cette société (son prix, son nombre de factures, ses fonctions, au moins celles de la formule qu'elle a), écrite par deux opérateurs dans l'espace de l'éditeur ; d'ici là, la société garde sa formule, au plus 490 factures en p… (pages : SP8-abonnements)
- QM174 · La facture de PILIQI d'une société sans charges (Simple, Essentielle) : option a, dans la Simple et l'Essentielle, la facture de PILIQI se lit et se télécharge dans « Factures de PILIQI » et dans les factures reçues de la société (« À attribuer » la montre « Facture de PILIQI · sans charges dans votre formule »), sans bouton d'import ; dans l'Étendue et la Complète, l. 63 est gardée. Pourquoi : la société la donne à son comptable comme toute pièce, et rien ne promet une fonctio… (pages : règles seulement)
- QM175 · La ligne de la déclaration de TVA (CA3) sur la page des formules : option a, la page des formules (SP8, et toute page qui liste ce qu'ont les formules : N24.10 « Changer votre formule et vos options », N24.11 « Votre formule ») est corrigée pour être vraie de chaque formule. Dans l'Étendue : « Votre déclaration de TVA (CA3) : ses lignes préparées, déposée par vous ». Dans la Complète, au groupe « Votre comptable » : une ligne « Votre déclaration de TVA déposée par votre ca… (pages : N24.10-changer-votre-formule-fenetre, N24.10-changer-votre-formule-sous-la-complete, N24.11-premieres-etapes-votre-formule, SP8-abonnements ; dans le plan : SP8 (AB4), N24.10-changer-votre-formule-fenetre et N24.10-changer-votre-formule-sous-la-complete (AB1), N24.11-premieres-etapes-votre-formule (AB4).)
- QM176 · L'échéance d'une facture émise en cours de mois : option a, la facture de l'année, celle d'une hausse en cours d'année et celle des factures au-delà ont pour échéance le 15 du mois d'émission, ou le quatorzième jour après leur envoi s'il tombe plus tard (Hôtel des Tilleuls : hausse du 03/12/2027, échéance le 17/12/2027) ; jamais plus de soixante jours après l'émission (C. com., L. 441-10, I). Pourquoi : c'est l. 58 telle qu'elle est, appliquée à des factur… (pages : N24.10-prendre-plus-de-factures-a-l-annee, N24.6-facture-hausse-en-cours-d-annee)
- QM177 · Les premières étapes : formule, paiement, nombre de factures : option a, aux premières étapes, la carte « Votre formule » montre les quatre formules, la Simple choisie (la Complète pour une société invitée, QM164), rien coché dans « Ce qu'il vous faut », « Chaque mois » choisi, 20 factures ; les établissements et les comptes sont ceux déjà créés (QM159, QM160) ; le propriétaire change tout cela jusqu'à la validation ; « Votre abonnement commence » montre ensuite la for… (pages : N24.11-premieres-etapes-votre-formule, N24.11-societe-invitee-par-son-cabinet, images-module-24-E24.8-premieres-etapes-rien-n-est-facture)
- QM178 · La fenêtre « Changer votre formule et vos options » dans PILIQI : option a, la page « Abonnement » a « Changer votre formule et vos options », réservé au propriétaire (double authentification redemandée, jamais depuis un poste reconnu, comme l. 73) : la même carte des quatre formules et la même liste « Ce qu'il vous faut » que la page publique, la formule active d'elle-même par ce qui est coché, le nombre de factures par 10 ; elle dit, avant l'envoi, la date d'effet (le j… (pages : EM24.15-email-formule-ou-options-changees, N24.1-abonnement-actif, N24.1-abonnement-cabinet, N24.1-abonnement-cabinet-espace-du-cabinet, N24.1-abonnement-carte-expire, N24.1-abonnement-en-retard, N24.1-abonnement-mandat-revoque, N24.1-abonnement-paiement-echoue, N24.1-abonnement-poste-reconnu, N24.1-abonnement-prix-annonce, N24.1-abonnement-resiliation-a-venir, N24.1-abonnement-suspension-annoncee, N24.1-abonnement-vue-de-l-administrateur, N24.10-changer-votre-formule-fenetre, N24.10-changer-votre-formule-refus-poste-reconnu, N24.3-fenetre-carte, N24.3-fenetre-code-incorrect, N24.3-fenetre-prelevement-sepa, N24.3-regler-maintenant-choix, N24.3-regler-maintenant-rien-a-payer, N24.3-regler-maintenant-virement, N24.4-resilier-date-future, N24.4-resilier-fenetre, N24.4-resilier-refus-code, N24.4-resilier-refus-nom, N24.4-resilier-refus-poste-reconnu, N25.4-fiche-societe-validee-abonnement, images-module-24-N24.1-abonnement-cabinet, images-module-24-N24.1-abonnement-cabinet-espace-du-cabinet, images-module-24-N24.1-abonnement-vue-de-l-administrateur)
- QM179 · Arrêter avant la fin de l'année payée : option a, la résiliation d'une société payée à l'année prend toujours effet à la fin de l'année payée ; d'ici là, le propriétaire peut faire son export et son départ quand il veut (l. 92), fermer ses établissements et retirer ses comptes, sans remboursement ni nouvelle facture, sauf celles des factures au-delà déjà faites. Pourquoi : la décision de l'éditeur est gardée, et la société n'est jamais retenue (e… (pages : N24.4-resilier-a-l-annee, images-module-24-E24.9-conditions-generales-abonnement)
- QM180 · Formule, options et paiement à la réactivation : option a, la société reprend le jour même la formule, les comptes et le nombre de factures qu'elle avait le dernier jour compté, payés chaque mois, au prix de la formule datée en vigueur ce jour-là ; le propriétaire peut en changer ensuite par « Changer votre formule et vos options » ; une société suspendue pour impayé à l'année reprend son année payée, sans la prolonger. La fenêtre « Réactiver l'abonnement… (pages : N24.5-reactiver-fenetre)
- QM181 · Le menu sous une formule qui n'a pas une fonction : option a, le menu de l'espace de la société et celui d'un établissement ne montrent que les entrées des fonctions de la formule active ; l'entrée « Cabinet comptable » n'est que dans la Complète (QM156) ; après une baisse, une entrée reste, en lecture seule, tant qu'elle a quelque chose à lire (charges, CA3, comptabilité, copie des échanges) ; « Changer votre formule et vos options » dit ce que chaque formu… (pages : N24.10-changer-votre-formule-fenetre, N24.11-premieres-etapes-votre-formule, images-module-24-E24.1-verification-validee-abonnement-administrateur, images-module-24-E24.1-verification-validee-abonnement-proprietaire)
- QM182 · La facture K7Q2XD9M4PTH8WRC-000009 : payée le 15/10/2027 ou le 02/11/2027 : option a, N24.2 et les règles font foi : -000009 est payée le 15/10/2027, à son échéance, par prélèvement ; SAS Mobile Express n'a jamais été suspendue avant décembre 2027. Les originaux E de la maquette unique restent tels quels. La page à part de E26.6 (images-module-1d, du lot V6 du plan V, déjà passé) perd les trois lignes du 02/11/2027 dans le lot AB4, comme les trois pages V5 déjà dans AB4 ; le journa… (pages : images-module-24-E24.11-journal-d-audit-abonnement, images-module-26-E26.6-journal-d-audit-heure-repetee ; dans le plan : AB4, images-module-1d/images-module-26-E26.6-journal-d-audit-heure-repetee.html et images-module-1d/images-module-24-E24.11-journal-d-audit-abonnement.html (façon « part », pages du lot V6 du plan V, sans palette à poser) ; a-ajouter-ailleurs.md, les deux pages à part de E25.1 (images-module-1d/images-module-25-E25.1-journal-d-audit-actes-de-l-editeur.html et …-intervention-de-l-editeur.html, lot V6).)
- QM183 · Les établissements de SAS Mobile Express au 03/12/2027 : quatre ou cinq : option a, au 03/12/2027, SAS Mobile Express a cinq établissements ouverts : PAR (compris, au siège), MTR, VIN, SDE (ouvert le 12/11/2027) et CAY (ouvert le 02/11/2027) ; Créteil · Soleil (CRS) est fermé depuis le 30/11/2027. La l. 116 se précise ainsi (donnees-fixes-proposees.md), comme la l. 174 le dit déjà. L'onglet « Abonnement » de la fiche (N25.4-fiche-societe-validee-abonnement, AB2) montre « Établiss… (pages : N25.4-fiche-societe-validee-abonnement ; dans le plan : N25.4-fiche-societe-validee-abonnement (AB2) ; N25.4-fiche-societe-validee et N25.4-fiche-societe-validee-etablissements dans a-ajouter-ailleurs.md.)
- QM184 · Le propriétaire et la forme de SAS Atelier Morel, et sa date de validation : option a, les données fixes font foi : SAS Atelier Morel, J. Morel propriétaire et président, j.morel@atelier-morel.example. Les originaux E et leurs pages de départ restent tels quels (leurs pages à part le disent déjà). Les cinq e-mails de l'abonnement passent à « À : J. Morel <j.morel@atelier-morel.example> » et « Bonjour J. Morel, » (AB3). Les pages de l'espace de l'éditeur hors de l'abonnement passent … (pages : EM24.10-email-rappel-designer-plateforme, EM24.10-email-resiliation-de-votre-abonnement, EM24.5-email-mise-en-demeure-resolution, EM24.6-email-societe-suspendue-pour-impaye, EM24.7-email-societe-de-nouveau-active ; dans le plan : EM24.5-email-mise-en-demeure-resolution, EM24.6, EM24.7, EM24.10-email-rappel-designer-plateforme, EM24.10-email-resiliation-de-votre-abonnement (AB3) ; les pages de la partie 25 dans a-ajouter-ailleurs.md.)

## Contrôles à surveiller

- documents (c-documents.py) : numéros, dates, TTC des factures de PILIQI ; K7Q2XD9M4PTH8WRC-000006 à -000012 (Mobile Express), H3M8WQ5R2NXV7D4P-000009 à -000011 (Atelier Morel), T4W8HN2Q6ZKD9R3V-000001 à -000004 (Hôtel des Tilleuls), C3K7PW5N9QTX2D8H-000012 (Cabinet Exemple)
- calculs (c-calculs.py) : HT, TVA par taux, TTC ; scripts/montants_plan.py : 29 montants vérifiés, 0 faute
- compteurs (c-compteurs.py) : compteur de factures ; « Vos factures ce mois-ci : 23 sur 200 au 03/12/2027 » (Mobile Express), « 187 sur 200 au 25/11/2027 » avec le bandeau des 80 %, « 4 sur 40 » (Hôtel)
- personnes (c-personnes.py) : noms en en-tête ; S. Haddad, L. Fontaine, J. Morel (SAS Atelier Morel : après AB3, H. Morel ne reste que sur les originaux E et leurs pages de départ, gardés tels quels, QM184), S. Renaud, É. Garnier, M. Bailly et J. Bonnet (Brasserie du Quai)

# Doutes de la réécriture de la note de reprise

Chaque point dit ce que la nouvelle note affirme, pourquoi je ne suis pas sûr, et les lignes de l'ancienne note (`REPRISE-2026-11-23.md`) concernées.

## A. Points que la demande donne comme ouverts, et que l'ancienne note ne confirme pas

1. **W20 « dessiner les écrans manquants ».** L'ancienne note montre les lots W20a à W20u, W21 à W25 dessinés, commités et intégrés (l. 704-712, 713-742). La nouvelle note dit que W20 est fini et que seul le relevé de 428 boutons reste. À confirmer si l'éditeur attend d'autres écrans.
2. **QW15-19.** Aucune ligne ne la nomme seule ; la page W15 porte « QW15-1 à 20 » (l. 692), donc elle existe, avec l'option a appliquée comme les autres (règle du 13/12, l. 468). Rien ne dit qu'elle soit ouverte : absente de la nouvelle note.
3. **L90.** La demande la donne comme possiblement ouverte. L'ancienne note la dit tranchée : « L90 = a : formule et garde codées dès le début » (l. 669-670, 675). Je l'ai retirée des questions ouvertes.
4. **« Option a (gestes d'affichage, cadres « Ajout »). »** L'ancienne note ne contient ni « gestes d'affichage » ni « cadres ». Elle dit seulement : QMC-1 option a pour W20 (l. 704) ; marques de travail cachées à la demande de l'éditeur (l. 703) ; étiquettes « Ajout » cachées par l'assembleur (l. 737) ; menu « ⋯ » d'une ligne, « Afficher N de plus » (l. 704-705). J'ai décrit ces éléments et pointé `reagir/gestes.js` et `reagir/essai-gestes.js` (trouvés sur le disque). J'ai aussi trouvé, dans `maquette-cliquable/moteur/LISEZMOI.md`, la décision `affichage` (« geste d'affichage, ni lien ni marque ») : la nouvelle note s'y appuie. « QMC-1 » (l. 704) n'est dans aucun fichier lu de `etude-w20`, `page-w20` ni `maquette-cliquable` : le contenu exact de « l'option a » reste à confirmer.
5. **Réponse de l'éditeur à « la maquette doit réagir comme un vrai logiciel ».** Question posée (l. 703) ; aucune réponse notée. La nouvelle note garde la règle des données fixes.
6. **Étude W22.** La demande la donne comme chantier ouvert. L'ancienne note la montre dessinée, intégrée (v18) avec ses règles (l. 715, 719-725, 737) ; seule QW22-4 reste ouverte à l'option b (l. 721). La collision « Étape suivante » et `decisions.json` de la partie 17 (l. 725) ne sont plus signalées après l'intégration (l. 737) : à confirmer.

## B. Questions ouvertes : état incertain

7. **Q23.6 à Q23.12** (agrégateur bancaire, signature électronique, lecture des pièces, réception d'e-mails, SSO, plateformes agréées, connecteurs). Ouvertes l. 523 et 548 ; la lecture automatique des pièces est refusée (l. 707) et « toutes les fonctions pas maintenant sont écartées » (l. 605). Je ne sais pas lesquelles restent ouvertes. La nouvelle note les renvoie à `QUESTIONS-OUVERTES.md` (daté du 14/12, donc en retard sur l. 605 et 675).
8. **Q22.1, Q23.1, Q24.4.** Closes par le refus de l'API (l. 605) et par Stripe (l. 605, 666, 675) ; `QUESTIONS-OUVERTES.md` les liste encore ouvertes (l. 548). J'ai suivi l'ancienne note : closes, absentes de la nouvelle.
9. **Q24.1** (formule et prix). Les quatre formules sont gardées avec leurs prix (l. 639) ; mais Q24.1 est « ouverte pour le code » (l. 524) et les prix « proposés en attendant Q24.1 » (l. 631). Absente de la nouvelle note, à confirmer.
10. **Q16.1, Q16.2, Q17.7, Q18.4, C19.12, Q25.10, Q26.6, Q26.9, Q26.10, Q24.5, Q25.7, Q18.2.** Dernière mention : l. 548 (14/12), sauf Q24.5 (« seule ouverte », l. 675), Q18.2 (l. 733) et Q25.7. Aucune clôture ensuite : je les garde ouvertes.
11. **QM152** (validation de SAS Atelier Morel : 11/01/2027 sur les pages, 02/01/2027 par `m01.js`), « à signaler à l'éditeur » (l. 633). Pas de suite notée ; absente de la nouvelle note.
12. **Pages de revue sans réponse notée** : sécurité P1 à P10 (l. 445, copie `notes/a-trancher/securite-2026-12-12/`) ; contenu du site public et son aspect (l. 602). Je les ai listées au § 6 sans dire si elles sont répondues.

## C. Contradictions dans l'ancienne note (la plus récente retenue)

13. **Repartir de zéro ou du code existant.** § 25 (l. 273, « Arrêt pour repartir à neuf », l. 306) puis l. 342 (« plan de A à Z comme si PILIQI n'existait pas ») contre l. 399 (« PILIQI ne repart pas d'un projet vide ; le code part du PILIQI existant »). `nouveau-piliqi.md` l. 32 confirme l. 399 ; `developpement.md` l. 16 garde « toujours repartir de zéro » au sens de réécrire proprement. J'ai retenu l. 399.
14. **Audit des dépendances rouge permis** (l. 279, 295, 306 : « aucune mise à jour des paquets avant la mise en production ») contre S256 (l. 671 : paquets à leur dernière version stable au lot L01). J'ai retenu S256 (renvoi à `outillage.md`, rien sur l'audit).
15. **« Le cahier n'est plus tenu à jour »** (l. 404) contre les mises à jour des cahiers 1, 2, 4, 5 et 9 jusqu'en l. 742. La nouvelle note dit : 4, 5, 9 tenus à jour, 6 et 7 arrêtés. Les cahiers 1, 2, 3 et 8 : à confirmer.
16. **`claude/sauvegarde-failles`** est listée « à garder » mais décrite « abandonnée » (l. 295). Gardée dans la liste, sans conseil de suppression.
17. **Branches de travail jamais fusionné** (tva27, cibs, graph-an, lot-ecrans, chaine-mdp-ident, fusion-tva27) : l. 270, 294, 297-306. Leur sort après « repartir du code existant » n'est écrit nulle part ; j'ai renvoyé au plan de reprise `cahier/8`.
18. **Ordre des lignes.** Les entrées du 12/12 (l. 445-447) et du 13/12 (l. 468-496) ne sont pas dans l'ordre des heures ; les heures ont été corrigées (l. 481, 488). Aucun effet sur l'état retenu.

## D. Choses vues sur le disque ou non écrites dans l'ancienne note

19. **`R/` et `W/`.** Dans les anciennes lignes, `R/` = scratchpad et `W/` = `etude-w20` (vérifié sur le disque). **`EC`** (l. 704, « la maquette (EC) ») : sens non trouvé.
20. **Commandes de la maquette cliquable** (l. 685, 689, 704, 738-742). L'ancienne note nomme les scripts (l. 685-704, 738-742) mais pas leurs arguments. La nouvelle note donne la suite de `etude-w20/outils/chaine-complete.sh`, `refaire-tout.sh`, `reagir/assembler-essai.sh`, l'en-tête de `integrer.py` et `moteur/a_publier.py` : lus dans ces fichiers, pas dans la note. Non essayés. Arguments de `essai-fenetres-liste.py`, de `manuel.py`, `controle-propositions.py` et `reporter-propositions.py` non vérifiés.
21. **Instantané des bases** (l. 741, 726, 737) : le nom `JJMM + lettre`, le contenu de `ids.txt` (75 pages) et le rôle de `CUT` dans `comparer.py` viennent de `bases-revue/2112f/`. La note dit seulement « copie des bases 2112f : 458 documents » (l. 741).
22. **Sauvegarde** (l. 632, 713). `notes-copie-travail.py` ne copie pas `page-w20` à `page-w25` ni `bases-revue/` (vu dans sa liste `SOURCES`), alors que ces dossiers existent. La nouvelle note dit d'ajouter à `SOURCES` ce qui doit survivre ; rien n'a été modifié.
23. **Tâches planifiées.** `trig_01W2zYj6xizZ1kReTf47n394` : désactivée par l. 406 et 697, réarmée par l. 415, 618, 625, 655 ; état actuel supposé « désactivée » (l. 697). `trig_01Rqhwx114doFLWtbXzfNABd` (veille légale) : citée seulement l. 13, état inconnu.
24. **Agents en cours.** Dernière ligne (l. 742) : aucun agent nommé. J'ai écrit « Aucun agent n'est signalé en cours ».
25. **Lots qui attendent encore un écran** (« 4.8 liste les 12 lots », l. 677) : le nombre actuel n'est pas connu après W20 à W25 ; la nouvelle note ne donne pas de nombre.
26. **Restes de W24 à la maquette cliquable** (l. 728 : `W23e.json`, libellé « Voir » de TK-LYN-2027-005012 ; l. 736 : entrée « API et webhooks », marque `p24-ligne-aj`) : je ne sais pas s'ils sont faits. Non repris.
27. **Site public.** L'agent de l'aspect (l. 605, `consignes-aspect.md`) n'a pas de résultat noté ; SP8 « après l'étude des formules » (l. 602). Non repris. La page SP12 « État du service » est dessinée mais S264 b ne veut pas de page d'état pour l'instant (l. 671).
28. **« [skip ci] »** sur les commits de règles et de maquette : vu dans `git log`, noté dans l'ancienne note seulement pour les sauvegardes (l. 17, 178).
29. **Disque** : l. 619, 727 (0 Mo libres, 11 Go d'objets git en vrac laissés). L'espace actuel n'est pas connu ; la nouvelle note dit seulement de vérifier `df -h`.
30. **Procédures du code** (l. 58-63, 139, 185, 263, 285) : gardées pour le jour où le code commence, mais écrites pour des machines et des copies (`wt-*`) qui n'existent plus ; `fusion-mots.py` et `sauvegarde-arbre.sh` existent encore dans `notes/outils-sauvegarde/` (vu), non essayés.
31. **Maquette unique publiée** à https://claude.ai/artifact/QB4Ew4Rron4w9cC8zYrnvQ (l. 330) : « page inchangée, pas de republication » (l. 404). Je ne sais pas si elle sert encore de démonstration publique ou si c'est la maquette cliquable. Non listée dans la nouvelle note.
32. **Dossier `notes/historique/`** (`DIRECTIVES.md`, `HISTORIQUE.md`, `messages-editeur.md`, `resumes-de-session.md`) : fichiers d'historique cités par l'ancienne note (l. 103, 172). Ils vont contre la décision « aucun historique » ; je n'y ai pas touché et ne les cite plus.
33. **Citations de lignes des règles** dans les images (l. 550-552) : décalées par la consolidation et le nettoyage ; « pas de recapture de masse » (l. 644). La nouvelle note dit que la règle prime.
34. **Identifiants lus dans `bases-revue/2112f/ids.txt` seulement** (absents de l'ancienne note) : 2mEiEx8HXawQ97bqWtxRy5, H1bHtMN8JjWjhqzfQi7RnZ, NetX53pKGmNNK2Th3m3tov, RuUH2Lrby7cZ6QHiMWrF9R, XF2fJ21VGsN3y8ruGosRK3. Les 70 autres identifiants de la liste figurent dans l'ancienne note (l. 330 et suivantes). Je ne sais pas à quelle page correspondent ces cinq-là (`build.py` de `bases-revue` en marque cinq « sans base » dont 2mEiEx8HXawQ97bqWtxRy5 et XF2fJ21VGsN3y8ruGosRK3).
35. **Identifiants hors de l'ancienne note** : le commit 61687437 (donné par la demande) ; Q23.7 et Q23.9 (l. 523 ne dit que « Q23.6–12 ») ; les descriptions de Q16.1 à Q26.10 viennent de `QUESTIONS-OUVERTES.md` (cité l. 548).
36. **W21.** La page de revue de W21 (`page-w21`) est « préparée » (l. 713) ; son lien n'est dans aucune ligne : absente du tableau du § 6 (peut-être dans la liste des 75).

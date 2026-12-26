# W30 · lot 1 · notes du groupe G2

Fichier : `proposition-G2.json`, 31 entrées : 30 remplacements sur place et une ligne « fin », dans nouveau-piliqi.md. Elles couvrent les 31 points G2 du plan. Chaque « avant » a été relu au dépôt, au commit 84734c3d. Chaque « apres » naît de la ligne actuelle par des remplacements exacts (script hors du dossier : `scratchpad/g2/build_g2.py`).

## Contrôles

- `controle.py --partiel proposition-G2.json` : code 0, « AUCUNE ERREUR ».
- `controle.py proposition-G2.json`, sans `--partiel` : code 1 et 21 erreurs. Ce sont toutes des restes dans des fichiers de G1 : abonnements-formules.md (8), abonnements.md (10), integrations-et-paiement-en-ligne.md l. 34, vitesse-et-tables-de-totaux.md l. 97 et CLAUDE.md l. 68. Aucune n'est dans un fichier de G2. Le contrôle sans `--partiel` ne peut passer qu'à la fusion avec G1.
- Tailles après G2. Aucun autre groupe ne touche ces fichiers :
  - cabinets.md : 39 452 caractères, soit 11 de moins qu'avant. La marge reste de 548 pour le lot 2.
  - societe-et-etablissements.md : 34 440.
  - Tous les autres fichiers sont sous 30 000.
- Restes cherchés sur le texte final des fichiers de G2 : aucun. Motifs : « selon son abonnement », « choix de son abonnement », « aucun nouveau document ne se déposera », « les nouveaux dépôts », « ne compte dans aucune place », « page dédiée », « abonnement (est) à part », « ne fixe pas sa place comprise », « sans un mot sur la place », « neuf fonctions », « fonction « Paiement par lien » », « trois mois offerts ».
- Le dépôt n'est pas touché (`git status` est vide).

## Écarts au plan, à garder à la fusion

1. **cb101** : « selon son abonnement » est retiré aux deux endroits de la ligne, notes de frais et paiement en ligne. Le plan ne nommait que le premier, mais le second contredirait cb100.
2. **cb97** : « paie le sien » perdait son antécédent et devient « paie son propre abonnement ». La gratuité porte sa marque « (décision de l'éditeur ; voir … ») ». Ainsi, la marque de fin, « précisée par Claude, option recommandée », ne la couvre pas.
3. **cb99** : quand on retire « et aucun choix de son abonnement », la liste se referme par « aucun réglage et aucune étape … ne montre ».
4. **se54** : le renvoi vise aussi « Un cabinet d'expertise comptable », titre réécrit par G1, et la phrase ajoute « dont aucun établissement ne se compte ».
5. **al42** : le renvoi « Abonnements · forfait et fonctions » reste après « Charges », qui est toujours une fonction. Le paiement par lien renvoie à « Commission du paiement en ligne ».
6. **de40** : le texte devient « le forfait et les huit fonctions, ramenés au plafond de 79 € HT », sans le total de 82 €. Ce total compte le prix de « Stockage » (5 €), qu'abonnements-formules.md l. 19 dit « proposé par Claude, à confirmer par l'éditeur » : écrire 82 € ferait écrire un prix qui n'est pas de l'éditeur. La bulle dit la commission « au prix de ses données fixes ». La démonstration n'a pas de tarifs lus : ses données sont fixes.
7. **ch12** : le plan disait « l'ayant gratuitement » ; j'écris « l'ayant d'office (décision de l'éditeur) ». Partout où s'écrit « gratuit », la commission doit s'écrire au même endroit (C12), ce qui n'a pas d'objet dans une règle des charges.
8. **ch32** : le type est « proposé » et la ligne dit « à vérifier par un expert-comptable », pas « vérifié ». La phrase est placée après la liste des types, sous la marque de Claude de la fin.
9. **pd16** : le refus de tout l'envoi devient « tout l'envoi d'un compte de la société se refuse : … ». L'exception du comptable est placée après « une place égale à la place comprise passant ». Sans ce changement, « aucune ligne de fichier ne s'écrit » décrirait un envoi du comptable. Marque de fin : « (refus de tout l'envoi, envoi de l'expert-comptable déclaré jamais refusé : décision de Claude, option recommandée ; envoi du cabinet lié jamais refusé : décision de l'éditeur) ».
10. **pd14** : en plus du retrait du cabinet de la liste, le début de la ligne dit « même déposés par son cabinet lié ou son expert-comptable déclaré » (K8).
11. **pd13** : le renvoi pointe vers « Le contrôle se fait » (pd16), où s'écrit l'exception, et non vers « Refus faute de place » (l. 18), qui ne contient que les messages et reste inchangé.
12. **pd26, concurrence** : le plan disait « l'envoi du cabinet accepté et le dépôt refusé, quel que soit l'ordre ». C'est faux : si le dépôt de la société prend le verrou d'abord et tient dans la place, il passe, puis l'envoi du cabinet passe aussi. Le texte dit donc « l'envoi du cabinet toujours accepté, le dépôt de la société accepté ou refusé selon l'ordre de leurs verrous, sans interblocage ni écart ».
13. **np31** : le texte dit « forfait, « Paiement par lien » compris » plutôt que « n'est plus une fonction », qui serait de l'historique.
14. **ic33** : le texte dit « le cabinet écrit aussi, par le lien actif, dans la place des documents de la société d'un client lié … », avec un sujet explicite. Le « ; » final de la ligne est gardé.
15. **ou28** : la marque « (décision de l'éditeur) » est posée sur la commission, avant « par `application_fee_amount` ». La part de la ligne sur les services porte une marque de Claude.
16. **se93** : la phrase ajoutée porte sa propre marque, « (décision de l'éditeur) », après la marque de Claude de la phrase qui précède. Elle ne dit pas la date du jour du paiement : c'est une décision de Claude, écrite dans le nouveau fichier.
17. **td59** : en plus des entrées que nomme le plan (moyen de paiement, carte, mandat, facture en retard, suspension pour impayé), le cabinet n'a jamais celles des seuils des factures, du renouvellement de l'année, du compte de plus ni de la place. Il n'a ni forfait, ni option, ni limite (af27, pd25). Il garde « changement de prix annoncé ». « Plateforme agréée à désigner » après la résiliation n'est pas touchée : le départ du cabinet relève du lot 2.
18. **fr26** : la phrase sur l'ordre (sessions sans commission à l'étape 11, commission à l'étape 12) porte « (décision de Claude) ». C'est un choix de Claude (critique du plan N1), pas une question restée sans réponse. La marque de fin de ligne, sur les connecteurs, reste.
19. **QW30-1** est ajouté dans `questions` pour fr27, ce48, np31, pd22 et np-fin : chacune écrit le trop retenu de commission (option a). pd22 le cite aussi dans le texte : « (voir « Commission du paiement en ligne », QW30-1) ».
20. **pd22** : le message du trop retenu reste dans cette ligne, comme le veut le plan, mais commence par « hors de cette section », car la ligne décrit la section « Place des documents déposés ».
21. **pd26, premier test** : « un envoi permis et un refusé de chaque sorte qui compte » devient « un envoi permis et un refusé, par un compte de la société, de chaque sorte qui compte ». Un envoi du comptable compte désormais et n'est jamais refusé : sans ce changement, le test serait impossible (même défaut que B1, que le plan n'avait pas vu).
22. **np37** : marques séparées, « (bulle qui dit la commission : décision de l'éditeur ; sur le site public : décision de Claude, option recommandée) ». La bulle qui dit la commission est une décision de l'éditeur ; seule sa présence sur le site public est l'option a de Q1.
23. **dp39** : le texte dit « à recevoir, sans aucune donnée du payeur, la commission que Stripe retient … ». Avec « qui ne porte aucune donnée du payeur », le « qui » se rapporterait au paiement, qui en porte.
24. **td59** : le texte dit « un cabinet d'expertise comptable, dont l'abonnement n'a ni prix, ni moyen de paiement, ni limite, … ». La formule « qui n'a ni prix » contredirait « changement de prix annoncé », gardé pour la commission.
25. **np-fin** : la phrase du trop retenu de commission ne vise que la page « Abonnement ». Les phrases de la place visent la page « Abonnement » et la page de l'invitation.

## Ce que G1 doit garder pour que les renvois de G2 tiennent

- abonnements-formules.md (af27) : la règle du cabinet commence par « Un cabinet d'expertise comptable » (renvois de cb35, cb97, se54).
- commission-paiement-en-ligne.md a pour titre « Commission du paiement en ligne ». Ses règles commencent par « Comptes de la société » (renvoi de ch32) ; « Annonce » et « Cabinet » sont aussi attendus.
- lois-a-relire-suite.md porte l'entrée W30-5 (renvoi de ch32).
- vitesse-et-tables-de-totaux.md (vt97) : la fonction de `place_documents` note chaque seuil pour un envoi du comptable et verrouille la ligne de la société cliente (renvois de pd16, ic33).

## Points laissés au lot 2, ou à voir

- Copie, à la fin du lien, des pièces jointes du cabinet chez le client (isolation-cabinets.md l. 78). Elle n'est pas nommée dans « Comptent, seuls » (pd13) : elle ne compte donc pas. C'est à revoir avec la fin du lien (lot 2).
- place-des-documents.md l. 24 : « une société suspendue … ne dépose plus rien ». Le dépôt du cabinet chez un client suspendu suit K1 (lot 2).
- cabinets.md l. 35 : seul le renvoi change. La fin du lien, le cabinet qui n'est plus actif et le départ du cabinet restent au lot 2.

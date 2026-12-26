# Questions et décisions de Claude de la tâche « table des recouvrements et relevé W29 recalé »

Chaque point ci-dessous n'est tranché par aucune règle du commit 84734c3d ; il est pris comme décision de Claude, option recommandée, en attendant l'avis de l'éditeur. Les points que les règles tranchent sont dans `w29-releve/releve-recale.md`, avec leurs lignes.

## Q1. F6.10, ticket sans le bouton « Avoir »

(décision de Claude, option recommandée) L'écran se redessine pour un compte sans l'autorisation « créer un avoir » (un vendeur de Montreuil) : menu de ce vendeur, bouton « Avoir » absent, bande récrite (le bouton suit l'autorisation « créer un avoir »). C'est le seul écran de la maquette qui montre un ticket sans « Avoir » ; le retirer ferait perdre cet état. Le propriétaire crée toujours un avoir (comptes-et-equipe.md l. 33 et l. 35) : la version du propriétaire n'a plus d'objet.

- Autre option : retirer l'écran (il sort alors de la vague A et va dans `pages-retirees.tsv`).

## Q2. N22.2 et les autres pages de l'API

(décision de Claude, option recommandée) L'API publique est refusée (api-et-webhooks.md l. 16). N22.2 ne se redessine dans aucune vague : elle se retire, avec les autres pages de l'API encore dans la partie 22, dans un lot à part qui fait aussi le tour de leurs liens. N22.3 se retire déjà avec W29. Dans `pages-retirees.tsv`, N22.2 porte le lot « W29 (proposé) ».

- Autre option : laisser N22.2 en place jusqu'au lot de l'API, sans la redessiner.

## Q3. Copies depart-* que W28a compte dans ses retraits

(décision de Claude, option recommandée) W28a liste dans ses pages à retirer les deux copies `images-module-1d/depart-images-module-2c-PR6-…` et `images-module-1d/depart-images-remises-p1-p2-PR6-…`. La règle de cette tâche dit qu'une copie depart-* ne se touche jamais : elles restent en place, et seules les quatre autres variantes de PR6 se retirent. `pages-retirees.tsv` les garde avec la note « jamais touchée ».

- Autre option : les retirer avec PR6, puisque la page qu'elles copient disparaît.

## Q4. Pages qui omettent « Paiement en ligne » et vague B

(décision de Claude, option recommandée) Une page qui omet l'entrée « Paiement en ligne » au menu d'un établissement ne dépend pas de W30 lot 1 et reste dans sa vague : nouveau-piliqi.md l. 35 permet à une image d'omettre une entrée que le compte a ; seule la page de référence du menu montre le menu complet. Pour le propriétaire, 100 pages vivantes du panneau d'un établissement omettent l'entrée, pour le responsable 981 ; aucune ne change avec W30 (`trous-du-releve-w30.md`).

- Autre option : mettre en vague B toutes les pages du propriétaire et du responsable dont le menu d'établissement n'a pas « Paiement en ligne », raison « menu seul : Paiement en ligne ». Cela ferait passer 92 pages vivantes de la vague A (toutes du propriétaire, toutes de W29) en vague B : A 79, B 280, C 169 au lieu de A 171, B 188, C 169.

## Q5. Qui est « vu par le cabinet » pour la vague C

(décision de Claude, option recommandée) Une page va en vague C si le contexte de son menu est « Espace du cabinet » ou « Expert-comptable déclaré », si le compte qui regarde est du cabinet (propriétaire du cabinet, membre, expert-comptable, chef de mission, juriste) ou du panneau de Cabinet Exemple, si une page sans menu s'adresse à un cabinet par son nom (A2-inscription-cabinet, A2-cabinet-code, SP6-cabinets), ou si W28 ou W30 lot 2 la touchent. Le mot « cabinet » dans le texte de la page ne compte pas (l'entrée « Cabinet comptable » est dans presque tous les menus de la société). Les pages de l'étude W28 hors des lots W28a à W28d (A1-inscription-type, A3-inscription-proprietaire) vont aussi en C.

## Q6. Page qu'un lot change et qu'un autre retire

(décision de Claude, option recommandée) Le retrait l'emporte : la page ne se redessine pas et sort de la table (8 pages vivantes : les deux PR6 que W28 retire et que W29 change ; les six fenêtres N24.1 de l'abonnement de Cabinet Exemple que W30 lot 2 retire et que la carte et W28 changent). Pour les deux fenêtres « résilier » de N24.1, W30 lot 2 dit « RETIRER, ou RÉÉCRIRE en « quitter PILIQI » si la résiliation reste (point ouvert 4) » : si l'éditeur garde la résiliation, elles reviennent en vague C.

## Q7. Lignes d'un lot qui visent une variante figée

(décision de Claude, option recommandée) Une variante figée (texte visible différent de la page vivante) ne se corrige pas, même si un lot la cite ; le changement se fait sur la page vivante par sa propre ligne. Les lignes de ce genre qui n'ont pas de ligne du même lot sur la page vivante ont été relues : pour W28, D5-2fa-obligatoire et D6-2fa-plus-de-code-cabinet (données fixes « Cabinet Delmas Expertise » devenu « Cabinet Exemple »), la page vivante de images-module-1d ne montre plus « Cabinet Delmas Expertise » dans son texte visible (seulement « Cabinet Exemple ») : rien à faire sur elle ; l'original et sa copie 1c restent figés.

## Q8. Empreintes « avant dessin » de W27 et de W28

(décision de Claude, option recommandée) Dix empreintes diffèrent du fichier du commit 9e5a6807 (`empreintes.md`) : neuf de W27 (huit d'avant W26, une d'un état intermédiaire de l'arbre de travail) et une de W28 (`donnees-fixes-des-images.md`). Sept sont des pages à corriger de W27i, deux (N1-reactiver-compte-suspendu-confirmation-apres, N1.3-equipe-etablissement-apres-redonner-acces-vidal) ne sont plus dans aucun lot actif, et aucune n'est une variante figée. La porte ne les rafraîchit pas (elle garde l'empreinte déjà notée, `fusion.setdefault`). Elles ne sont pas réécrites ici ; une étape à part les renote sur 9e5a6807 avant que le lot se dessine, après avoir vérifié que la différence vient de W26.

## Q9. Texte de T7 (transmission retenue par une caisse ouverte)

(décision de Claude, option recommandée) Une caisse vide se ferme d'elle-même et ne retient pas la transmission (caisse-et-clotures.md l. 40) : le message de T7 dit que la caisse de S. Haddad encore ouverte porte des ventes ou des encaissements, par exemple « une caisse personnelle de S. Haddad, avec des ventes du jour, est encore ouverte ». Le texte exact est de Claude.

## Q10. Cibles des liens vers les pages retirées

(décision de Claude, option recommandée) La cible se donne lien par lien (`pages-retirees.tsv`) : une entrée de l'index d'un module s'ôte avec la page ; « Modifier » du bloc « Votre vente » d'un récapitulatif s'ôte ; « Continuer » et « Retour » prennent la cible du bouton de même libellé de la page retirée (l'étape suivante ou précédente : A-creation → A-creation-etape-4, A-creation-etape-4 « Retour » → A-creation, L3 « Retour » → L1-lien-etablissements) ; un lien dont la cible serait la page qui le porte s'ôte (B-equipe vers B-cocher-je-vends). Pour les 18 pages que W30 lot 2 retire, aucune cible n'est choisie par le nom : « Nouveau dossier » mène à « Inviter un client » (`R13.3-inviter-sur-piliqi`, d'après le relevé de W30 lot 2, à confirmer) ; les autres se choisissent quand la vague C se dessine, avec les écrans qui manquent de W30 lot 2 (liste « Invitations et demandes », état vide du cabinet).

## Q11. Page F3.7 du groupe c de W30 lot 1, absente du relevé de W30 lot 2

(décision de Claude, option recommandée) `images-module-03/F3.7-la-societe-type-de-societe.html` est au groupe c (cabinet) du relevé de W30 lot 1, que le relevé de W30 lot 2 remplace, mais ce dernier ne la reprend pas. Elle garde le changement de W30 lot 1, dont la condition est levée par les décisions de W30 (le cabinet a PILIQI gratuit, sans condition) : au choix « Cabinet d'expertise comptable », annoncer la gratuité sans condition et, au même endroit, la commission de 0,20 € HT par paiement en ligne (C12). Elle va en vague C.

## Q12. Suggestions de la maquette cliquable qui nomment une page retirée

(décision de Claude, option recommandée) Les listes de candidats de la maquette cliquable (`inventaire.json`, `liens-entre-parties.json`, `w20.json`, `candidats_hors`) nomment des pages retirées pour 3 536 boutons distincts (C1-refus-caisse-ouverte seule pour 1 094, candidate de l'entrée « Équipe de l'établissement » des autres parties). Ce ne sont pas des liens : la prochaine passe de reliure retire ces candidats et en choisit un autre (pour C1 : `B-equipe`), sans toucher la maquette cliquable dans ce travail. Les liens réels (491 boutons : décisions, règles du menu, menus reliés entre parties) ont chacun leur cible dans `pages-retirees.tsv`.

## Q13. Pages dont le seul changement est « Caisse » en tête de « Ventes »

(décision de Claude, option recommandée) 32 pages vivantes de la vague A (9 variantes à corriger en plus) ne changent que par l'entrée « Caisse » ajoutée en tête du groupe « Ventes » du menu du propriétaire, sans bande à récrire. La convention des images (nouveau-piliqi.md l. 35) permettrait de les laisser telles quelles, une image pouvant omettre une entrée que le compte a. Recommandé : les garder dans la vague A, parce que leur menu montrait l'état d'avant W29 (un propriétaire qui ne vend pas) et que la page de référence du menu du propriétaire change aussi ; la table les garde.

- Autre option : les sortir de la vague A, pour un lot plus court.

## Q14. Pages de la vague B qui parlent de la gratuité du cabinet

(décision de Claude, option recommandée) `images-module-25/N25.16-vue-du-mois.html` (la facture d'abonnement de Cabinet Exemple disparaît) et `site-public/SP13-avec-votre-comptable.html` (gratuité du cabinet invitant) restent dans la vague B : la gratuité du cabinet est au lot 1 de W30 (`W30-cabinet-gratuit-commission/decisions-de-claude.md`, « Ordre : lot 1 (commission, « Paiement par lien » au forfait, gratuité du cabinet, place des dépôts du cabinet) »), et aucune des deux n'est vue par un membre du cabinet (espace de l'éditeur, site public).

## Q15. Lignes conditionnelles de W30 lot 1 levées par ses décisions

(décision de Claude, option recommandée) `W30-cabinet-gratuit-commission/decisions-de-claude.md` prime sur les relevés. Ses décisions lèvent ces conditions du relevé de W30 lot 1 :

- Q1 (le coût s'annonce sur la carte, la page publique, les conditions générales, la connexion du compte Stripe, la page « Intégrations » et la page « Paiement en ligne », jamais dans la fenêtre du lien ni dans l'envoi) : les 4 fenêtres « Lien de paiement » en refus ne changent pas ; les 2 pages « Intégrations » changent.
- Point 5 (une facture des commissions à part, chaque mois) : la liste « Factures de PILIQI » (N24.6) change.
- Gratuité du cabinet sans condition (et C12) : F3.7 et A2-inscription-cabinet annoncent la gratuité sans condition avec la commission (A2 suit le relevé de W30 lot 2).
- Point 4 (commission gardée, aucun avoir) : l'avoir de PILIQI vu par l'éditeur (N25.16-avoir-de-piliqi) ne change pas ; la facture vue par l'éditeur (N25.16-facture-de-piliqi) non plus, la facture des commissions étant l'écran nouveau M19.

Restent conditionnelles jusqu'au commit des règles de W30 lot 1 : les 6 fiches de facture en remboursement ou contestation (la commission est gardée, l'image ne change que si l'éditeur veut que l'écran le dise), le bloc « commissions du mois » du tableau de bord de l'éditeur (proposition) et la phrase de SP13 sur la gratuité du cabinet invitant.

## Q16. Carte : les consignes l'emportent sur le relevé

(décision de Claude, option recommandée) Quand `carte/consignes-ecrans.md` donne un changement à une page que `carte/releve-ecrans.json` disait « aucun changement » (N24.9 ×5 : le reste dû de Mobile Express ; N25.18-statistiques-jour : les fonctions prises ; N24.11-societe-invitee-par-son-cabinet : « Votre comptable » cochée d'office), la page se corrige ; quand les consignes disent « Pages sans changement » d'une page que le relevé changeait (SP4, SP5, SP7), elle ne change pas. Les consignes sont écrites après le relevé et le corrigent.

## Q17. Écrans nouveaux de W30 lot 1 et de la carte

(décision de Claude, option recommandée) Les écrans qui manquent de W30 lot 1 se rangent par le titre de leur groupe : « Cabinet (c) » va en vague C, avec le relevé du cabinet ; les autres en vague B. Les décisions de W30 en rendent 7 sans objet, qui ne se dessinent pas : M3 (ni impayé ni relance, point 1), M5 (jamais de coût dans la fenêtre du lien ni dans l'envoi, Q1), M6 (commission gardée, aucun avoir, point 4), M8, M9 et M10 (gratuité sans condition), M15 (un client hors de PILIQI n'a rien dans PILIQI). Elles en changent 4 : M11 (sans condition, sans prix ni moyen de paiement, « Quitter PILIQI »), M16 (sans l'état « rendue »), M19 (sans avoir pour un remboursement), M20 (possible, avec le prix gardé et le préavis). Les écrans nouveaux de la carte que W30 lot 1 change se dessinent avec leur contenu de W30 (C01, C02, C06, C11b, C13, C14, C17) ; C10b ne se dessine pas, W30 lot 1 le supprime (`ecrans-nouveaux.tsv`, colonnes `w30_lot1` et `dessin`).

## Q18. Variantes d'un écran retiré que le lot ne cite pas

(décision de Claude, option recommandée) Un écran retiré se retire avec toutes ses variantes (original, copie 1c, copie 1d), sauf les copies depart-* : une variante que le lot ne cite pas redeviendrait sinon la page vivante de l'écran. Cinq variantes s'ajoutent ainsi aux pages citées : `images-module-13/R13.3-nouveau-dossier.html` (W30 lot 2 ne cite que sa copie 1d) et les originaux de `images-remises-p1-p2/` A-creation-etape-3, B-cocher-je-vends, C1-refus-caisse-ouverte et C2-refus-mot-de-passe (W29 ne cite que leurs copies 1d). Elles portent la note « variante non citée par le lot, se retire avec l'écran » dans `pages-retirees.tsv`.


## Q19. A1-inscription-type-choisi et A1-inscription-type-refus en vague C

(décision de Claude, option recommandée) Le relevé ne les touche que par W29 (la frise de 6 étapes passe à 5), mais elles montrent la même carte « Cabinet d'expertise comptable » que W28 change sur `A1-inscription-type` (« vos établissements, où vous facturez vos honoraires, sans caisse »). Pour qu'elles ne se dessinent qu'une fois, elles passent en vague C, avec W28, et y prennent aussi le changement de W29 (colonne `vague` de `recouvrements.tsv`, copie d'avant dans `copies-avant/`). La vague A garde 161 pages vivantes de W29 (48 variantes à corriger, 29 figées) et 8 de W27i.

## Q20. Mot de passe des autres états de la création (remises)

(décision de Claude, option recommandée) Sur les états de la création des remises (`images-remises-p1-p2-A-creation`, `-bulle`, `-etape-1`, `-C4-refus-occasion-sans-revente`, copies 1d), le bloc « Votre vente » s'ôte et le champ « Votre mot de passe * » s'ajoute juste avant « Créer », vide, avec l'aide « Redonnez votre mot de passe pour créer l'établissement. » : la création contrôle toujours le mot de passe (societe-et-etablissements.md l. 45), qui n'était demandé que dans le bloc retiré.

## Q21. État « étape 4 » de la création des remises gardé

(décision de Claude, option recommandée) `images-module-1d/images-remises-p1-p2-A-creation-etape-4.html` ne se retire pas : sans le bloc « Votre vente », elle diffère encore de `A-creation` (adresse e-mail remplie, mot de passe tapé). Son champ « Votre mot de passe * » rempli sort du bloc, se place juste avant « Créer », et son aide devient « Redonnez votre mot de passe pour créer l'établissement. ».

## Q22. Mot de passe au récapitulatif de la création (module 1)

(décision de Claude, option recommandée) Dans le parcours en étapes (`images-module-1-A-creation-etape-4`, `images-module-24-E24.5-creation-derniere-etape-avant-la-validation`, copies 1d), le mot de passe n'était demandé qu'à l'étape « Votre vente », qui s'ôte. Il passe au récapitulatif, devenu l'étape 3 sur 3 : champ « Votre mot de passe * » juste avant « Créer », aide « Redonnez votre mot de passe pour créer l'établissement. » (societe-et-etablissements.md l. 45 ; proposition de W29, famille 3).

## Q23. F6.10 vue par R. Diallo : en-tête, menu et « Contre-passer »

(décision de Claude, option recommandée) Suite de Q1 : F6.10 se redessine vue par R. Diallo, vendeur de Montreuil, qui a créé le ticket TK-MTR-2027-008192 (`donnees-fixes-des-images.md` l. 194) et n'a que « Avoirs : voir » (l. 43). L'en-tête devient « RD R. Diallo Vendeur · établissement Montreuil · Croix-de-Chavaux » et le menu est exactement celui de `REF-9-menu-vendeur-panneau-de-montreuil`. L'action « Contre-passer » de la ligne de paiement s'ôte, le modèle du vendeur n'ayant pas « Paiements : contre-passer » ; « Télécharger le PDF » et « Envoyer par e-mail » restent.

## Q24. W27i partagé entre la vague A et la vague C

(décision de Claude, option recommandée) Les 14 entrées de W27i dont les pages sont en vague A (C1, C4, C5, C6, C7, C9, C10, C13, C14, C17, C18, C20, C21, C24 : 8 pages vivantes et 6 variantes) restent dans `lots/W27i.json`, qui se dessine en vague A, sans aucune page commune avec W29. Les 10 autres (C2, C3, C8, C11, C12, C15, C16, C19, C22, C23), dont les pages sont vues par un cabinet ou touchées par W28 ou W30, passent dans le champ `renvoyees_a_la_vague_c` du même fichier, avec leur raison ; elles se dessineront avec les autres changements de leur page. `porte-lot-w29.py` contrôle aussi W27i, sans réécrire les fichiers de `travail/W27/`.

## Q25. Bloc « Votre vente » de B-equipe des remises

(décision de Claude, option recommandée) Le relevé de W29 ne donne à `images-module-1d/images-remises-p1-p2-B-equipe.html` (et à sa variante `images-remises-p1-p2/B-equipe.html`) que « Caisse » en tête de « Ventes », mais la page porte au-dessus de l'équipe un bloc « Votre vente » (case « Je vends moi-même ici », son texte, « Votre mot de passe vous est redemandé pour la cocher. »). Le bloc s'ôte avec le reste du lot W29d (comptes-et-equipe.md l. 33).

## Q26. Index des modules 1 et 2 : étapes renumérotées

(décision de Claude, option recommandée) Le relevé ne le dit pas, mais les légendes des index suivent les frises : dans l'index du module 2, « Le lien · étape 6, … » devient « Le lien · étape 5, … » (trois fiches de la confirmation) ; dans l'index du module 1, « Créer un établissement · étape 4, Récapitulatif » devient « étape 3, Récapitulatif » et le titre « Temps 2 · création, étapes 3 et 4, et territoires » devient « Temps 2 · création, étape 3, et territoires ».

## Q27. Documents des modules qui nomment des pages retirées

(décision de Claude, option recommandée) `images-module-2/TEXTES.md` (textes des écrans et leur source), `images-module-1/LISEZMOI.md`, `images-module-1b/LISEZMOI.md` et `images-module-2/LISEZMOI.md` décrivent les pages de leur module et nomment les pages retirées (A-creation-etape-3, B-cocher-je-vends, C1, C2, L2) et leurs textes. Le coordinateur les met à jour quand il retire les pages : lignes des pages retirées ôtées, textes changés suivis. Les comptes rendus de lots passés (`images-module-1d/LISEZMOI-*.md`, `images-module-1c/LISEZMOI.md`) restent tels quels : ils disent ce qu'un lot a fait. La porte contrôle les quatre premiers, une fois les retraits faits.

## Q28. Postes reconnus en lecture seule : « Caisse » au menu

(décision de Claude, option recommandée) Sur `PR5-lecture-seule-cede` et `PR5-lecture-seule-suspendu` (remises et module 2c), l'établissement est en lecture seule (societe-et-etablissements.md l. 18) ; la règle vaut pour le propriétaire comme pour les autres (comptes-et-equipe.md l. 36). « Caisse » s'ajoute au menu comme sur toute autre page du propriétaire : en lecture seule, le menu garde ses entrées et c'est la caisse qui refuse la vente, comme pour H. Perrin, responsable, dans `images-module-07/N7.4-preuves-lecture-seule.html` et `images-module-08/N8.9-rendre-le-depot-lecture-seule.html`.

## Q29. Citations de comptes-et-equipe.md l. 34 devenues fausses

(décision de Claude, option recommandée) Depuis W29, comptes-et-equipe.md l. 34 parle de l'établissement d'un cabinet (« Facturer ») ; la vente d'office du propriétaire est à la l. 33. Les lignes de bande gardées qui citaient l. 34 pour la vente du propriétaire se corrigent : « Nouvel écran » de N6.10-paiements (« l. 32 et l. 34 » devient « l. 32 et l. 33 ») et de N26.20-paiements (« l. 34 et l. 35 ; paiements-et-avoirs.md » devient « l. 33 et l. 35 ; paiements-et-avoirs.md l. 31 »). Les autres lignes qui citaient l. 34 s'effacent ou se récrivent avec la case (lignes « Retiré · « Caisse » », REF-6, X9.8).

## Q30. E23.6, REF-1, REF-2 et REF-6 restent en vague A

(décision de Claude, option recommandée) Leur menu ou leur bande nomme « Paiement en ligne », mais rien de la carte ni de W30 n'y change en dehors de ce que dit Q4 : elles restent en vague A, avec leur seul changement de W29.

## Q31. N6.10-caisses : « Fermer ma caisse » grisé

(décision de Claude, option recommandée) Sur `N6.10-caisses-etablissement-montreuil-vu-s-haddad-prop`, S. Haddad n'a aucune caisse ouverte à son nom ce jour-là à Montreuil (données de la page) : « Fermer ma caisse » s'affiche, toujours visible, grisé avec la bulle « Aucune vente, aucun encaissement ni aucun mouvement d'espèces à fermer. » (caisse-et-clotures.md l. 40), avant « Fermer la caisse d'un vendeur », comme sur `images-module-1d/images-module-06-E6.6-releves-aucune-caisse.html`.

## Q32. Découpage de la vague A en lots et ordre du dessin

(décision de Claude, option recommandée) Les 162 pages vivantes de W29 (161 du relevé et la page que le balayage de Q34 ajoute) se rangent en dix lots par famille et par module (W29a inscription, W29b page du lien, W29c création et fiche d'un établissement, W29d équipe, W29e postes reconnus, W29f transmission et références du menu, W29g factures reçues, W29h exemples de factures reçues, W29i ventes et divers, W29j panneau de Montreuil), de 12 à 24 pages vivantes chacun, chaque variante à corriger dans le lot de sa page vivante. W29d se dessine avant les retraits de W29c, parce que l'index du module 1 (W29d) porte les liens vers A-creation-etape-3 (W29c). Les liens de la maquette cliquable vers les pages retirées sont dans `lots/W29-liens.json` (liste de liens, au format de W26a) ; les boutons ôtés sont dans le champ `boutons_otes` de leur lot ; le nettoyage du moteur (clés de `_global.json`, éléments de `decisions.json` des pages retirées) est dans `vague-a.md`.

## Q33. Empreintes « avant dessin » de la porte de la vague A

(décision de Claude, option recommandée) `porte-lot-w29.py` note les empreintes des variantes figées dans `travail/ecrans-vagues/empreintes-w29-avant-dessin.json`, jamais dans `travail/W27/` ni `travail/W28/` : les lots W29 et la part de W27i en vague A ont leurs propres empreintes, prises au premier passage de la porte, sans toucher celles de W27 (Q8). Les copies « avant » des pages de W29 vont dans `travail/W29-proprietaire-vend/avant/<lot>/`, celles de W27i restent dans `travail/W27/avant/W27i/`.

## Q34. Pages que le relevé de W29 n'a pas vues (balayage indépendant)

(décision de Claude, option recommandée) Un balayage de toute la maquette, lu dans le HTML de chaque page et non dans le relevé (`vague-a-outils/balayage_independant.py`, sortie `vague-a-outils/o-balayage-independant.txt`), cherche les menus du propriétaire d'une entreprise où « Caisse » n'est pas en tête de « Ventes » et toute mention de « moi-même ici ». Il trouve deux pages que le relevé de W29 n'a pas vues :
- `images-remises-p1-p2/PR1-postes-reconnus-proprietaire.html` (postes reconnus vus par le propriétaire de SAS Maison Ferrand, sans copie 1c ni 1d, donc page vivante) : « Caisse » en tête de « Ventes », comme `images-module-2c/PR1-postes-reconnus-proprietaire.html` ; elle s'ajoute à `recouvrements.tsv` en vague A et au lot W29e ;
- `site-public/SP2-ce-que-fait-piliqi.html` (page publique, vague B : carte et W30 lot 1) dit « le propriétaire ne vend que là où il coche « Je vends moi-même ici » » : la phrase se récrit, le propriétaire vendant d'office dans chaque établissement de sa société (comptes-et-equipe.md l. 33) ; W29 s'ajoute à ses lots dans `recouvrements.tsv` et la page se dessine une seule fois, en vague B.
Les autres pages trouvées sont déjà rangées : dans un lot de la vague A, variantes figées, pages retirées par W29 ou par W28 (PR6, établissement d'un cabinet), lignes B ou C qui comptent W29, ou page de l'API refusée (N22.2, Q2).


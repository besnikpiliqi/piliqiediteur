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

- Autre option : mettre en vague B toutes les pages du propriétaire et du responsable dont le menu d'établissement n'a pas « Paiement en ligne », raison « menu seul : Paiement en ligne ». Cela ferait passer 93 pages vivantes de la vague A (toutes du propriétaire, toutes de W29, `images-remises-p1-p2/PR1-postes-reconnus-proprietaire.html` de Q34 comprise) en vague B : A 77, B 283, C 169 au lieu de A 170, B 190, C 169.

## Q5. Qui est « vu par le cabinet » pour la vague C

(décision de Claude, option recommandée) Une page va en vague C si le contexte de son menu est « Espace du cabinet » ou « Expert-comptable déclaré », si le compte qui regarde est du cabinet (propriétaire du cabinet, membre, expert-comptable, chef de mission, juriste) ou du panneau de Cabinet Exemple, si une page sans menu s'adresse à un cabinet par son nom (A2-inscription-cabinet, A2-cabinet-code, SP6-cabinets), ou si W28 ou W30 lot 2 la touchent. Le mot « cabinet » dans le texte de la page ne compte pas (l'entrée « Cabinet comptable » est dans presque tous les menus de la société). Les pages de l'étude W28 hors des lots W28a à W28d (A1-inscription-type, A3-inscription-proprietaire) vont aussi en C.

## Q6. Page qu'un lot change et qu'un autre retire

(décision de Claude, option recommandée) Le retrait l'emporte : la page ne se redessine pas et sort de la table (8 pages vivantes : les deux PR6 que W28 retire et que W29 change ; les six fenêtres N24.1 de l'abonnement de Cabinet Exemple que W30 lot 2 retire et que la carte et W28 changent). Pour les deux fenêtres « résilier » de N24.1, W30 lot 2 dit « RETIRER, ou RÉÉCRIRE en « quitter PILIQI » si la résiliation reste (point ouvert 4) » : si l'éditeur garde la résiliation, elles reviennent en vague C.

## Q7. Lignes d'un lot qui visent une variante figée

(décision de Claude, option recommandée) Une variante figée (texte visible différent de la page vivante) ne se corrige pas, même si un lot la cite ; le changement se fait sur la page vivante par sa propre ligne. Les lignes de ce genre qui n'ont pas de ligne du même lot sur la page vivante ont été relues : pour W28, D5-2fa-obligatoire et D6-2fa-plus-de-code-cabinet (données fixes « Cabinet Delmas Expertise » devenu « Cabinet Exemple »), la page vivante de images-module-1d ne montre plus « Cabinet Delmas Expertise » dans son texte visible (seulement « Cabinet Exemple ») : rien à faire sur elle ; l'original et sa copie 1c restent figés.

## Q8. Empreintes « avant dessin » de W27 et de W28

(décision de Claude, option recommandée) Dix empreintes différaient du fichier du commit 9e5a6807 : neuf de W27 (huit d'avant W26, une d'un état intermédiaire de W26, égale à `travail/W26/avant-finitions/pages/images-module-17__N17.10-impots-et-taxes-depot-note-expert-comptable-declare.html`) et une de W28 (`donnees-fixes-des-images.md`). Sept sont des pages à corriger de W27i, deux (N1-reactiver-compte-suspendu-confirmation-apres, N1.3-equipe-etablissement-apres-redonner-acces-vidal) ne sont dans aucun lot actif, et aucune n'est une variante figée. Pour chacune, le fichier d'aujourd'hui est, octet pour octet, celui de 9e5a6807, et seul ce commit l'a changé depuis 5de4a098 : la différence vient de W26. Les dix sont renotées sur 9e5a6807 par `vague-a-outils/renoter_empreintes.py` (sous le verrou des portes, forme du fichier gardée) ; `empreintes.md` le montre. Les trente variantes figées de la vague A ont dans `empreintes-w29-avant-dessin.json` l'empreinte de leur fichier d'aujourd'hui.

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

## Q27. Documents des modules qui nomment des pages retirées ou décrivent la case

(décision de Claude, option recommandée) Neuf documents décrivent les pages de leur module et nomment une page retirée (A-creation-etape-3, B-cocher-je-vends, C1, C2, L2, N22.3-creer-un-jeton-proprietaire-sans-vente) ou décrivent encore « Je vends moi-même ici » : `images-module-2/TEXTES.md`, `images-module-1/LISEZMOI.md`, `images-module-1b/LISEZMOI.md`, `images-module-2/LISEZMOI.md`, `images-module-06/LISEZMOI.md`, `images-module-22/LISEZMOI.md`, `MODULE-1.md`, `images-remises-p1-p2/LISEZMOI.md` et `images-remises-p1-p2/remise.json` (données lues par aucun outil, écrites par `scratchpad/rm/fin.py` : elles gardent leur forme). Le coordinateur les met à jour quand il retire les pages, avec les consignes exactes de `documents-a-mettre-a-jour.md` (outil `vague-a-outils/documents_a_jour.py`, essayé sur des copies : section D à 0) : lignes des pages retirées ôtées, textes changés suivis, comptes refaits. `m01.js` ne change pas. Les comptes rendus de lots passés (`images-module-1d/LISEZMOI-*.md`, `images-module-1c/LISEZMOI.md`) restent tels quels : ils disent ce qu'un lot a fait. `donnees-fixes-des-images.md` relève du lot W28a (vague C). Une fois les retraits faits, la porte contrôle les neuf : chacun lisible (JSON compris), sans page retirée ni « … moi-même ici » (section D).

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


## Q35. Découpage de la vague B en lots et ordre du dessin

(décision de Claude, option recommandée) La vague B se dessine en dix lots, `lots/WBa.json` à `lots/WBj.json`, de 12 à 23 pages vivantes chacun, rangés par sujet pour qu'un lot ne touche qu'un groupe de fichiers : WBa la page « Abonnement » de la société ; WBb la fenêtre « Changer vos fonctions et vos options », les premières étapes et le passage à l'année ; WBc les factures de PILIQI, leur paiement et la facture des commissions ; WBd les e-mails de l'abonnement et le changement de prix ; WBe les états de la société (suspension, résiliation, réactivation, révocation) et l'index du module 24 ; WBf « Paiement en ligne » de l'établissement ; WBg le compte Stripe de la société, la page « Intégrations » et les versements ; WBh l'espace de l'éditeur ; WBi les fonctions ailleurs dans PILIQI, les pages d'une fonction non prise et la place des documents déposés ; WBj le site public. Chaque page vivante est dans un seul lot, ses variantes à corriger avec elle. WBe se dessine après WBa à WBd, dont son index montre les pages, et WBj après WBa, dont l'accueil montre l'image ; l'ordre et les chaînes parallèles sont dans `vague-b.md` : deux lots ne se dessinent en même temps que si aucun fichier ne leur est commun.

## Q36. Données de la carte corrigées avant d'entrer dans les lots

(décision de Claude, option recommandée) Les consignes de `travail/carte/consignes-ecrans.md` sont reprises dans les lots après correction aux règles du commit a38cd995 (`vague-b-outils/carte_vague_b.py`) : huit fonctions et non neuf, 82,00 € ramenés à 79,00 € (−3,00 €) et non 102,00 € (−23,00 €), « Changer vos fonctions et vos options » au lieu de « Ajouter des fonctions », « Place des documents déposés », « Paiement par lien » dans le forfait et jamais une fonction. Une consigne qui garde un texte périmé après correction n'est pas reprise : la page suit la seule consigne de la vague B. Chaque lot garde le texte d'origine de la consigne, sa ligne et les corrections faites. Les e-mails de l'impayé (EM24.2 à EM24.7) gardent leur société et leurs factures, avec les montants recalculés de la carte (Mobile Express, Atelier Morel) ; l'e-mail de la facture (EM24.1) porte 320,12 € TTC, la facture de novembre de Mobile Express recalculée ; les montants de Hôtel des Tilleuls se déduisent de son paiement à l'année (805,80 €, plafond compris, sans ligne mensuelle de −3,00 €) ; EI Studio Marchal, société des données fixes de la maquette (`donnees-fixes-des-images.md` l. 198), reste le compte que la carte donne aux écrans C02 et C25, sans « Paiement par lien » parmi ses fonctions, qui est dans le forfait.

## Q37. Logistique Rivage : commission à 0 € par son forfait propre

(décision de Claude, option recommandée) SAS Logistique Rivage, société de démonstration au forfait propre, a la commission du paiement en ligne à 0 €, prix que permet un forfait propre (commission-paiement-en-ligne.md l. 22). Sa page « Abonnement », sa fenêtre des fonctions, l'écran « Paiement en ligne » d'un de ses établissements et sa fiche dans l'espace de l'éditeur disent, mot pour mot, le texte de la règle pour ce prix : « Aucune commission pour PILIQI : seuls les frais de Stripe s'appliquent. » dans la bulle, « Aucune commission pour PILIQI. » sur la page « Paiement en ligne » (commission-paiement-en-ligne.md l. 28). Toutes les autres sociétés de démonstration ont le prix de la règle, 0,22 € TTC retenus par Stripe sur chaque paiement réussi par un lien.

## Q38. Texte de la bulle de « Paiement par lien »

(décision de Claude, option recommandée) Le relevé de W30 donnait pour la bulle « Paiement d'une facture par lien : 0,20 € HT par paiement, en plus des frais de Stripe ». Les lots prennent le texte de la règle, seul à faire foi : « Chaque paiement réussi par un lien : 0,22 € TTC pour PILIQI, en plus des frais de Stripe. » (commission-paiement-en-ligne.md l. 28). La porte de la vague B refuse le texte du relevé et tout ancien texte de la commission (0,20 € HT, 0,24 € retenus, trop retenu, remise d'une hausse du taux) sur toute page dessinée. La bulle se dessine sur chaque page « Abonnement » d'une entreprise qui nomme le forfait ; celle de la page publique des abonnements (SP8) se dessine en vague C, avec les cabinets (Q44).

## Q39. Données fixes des commissions de novembre 2027

(décision de Claude, option recommandée) Les écrans de la commission prennent des données fixes, calculées par `vague-b-outils/calcul_vague_b.py` : 0,22 € TTC retenus par Stripe sur chaque paiement, la même somme dans tous les territoires ; pour chaque taux, le HT est le plus haut montant B tel que B + arrondi(B × taux) ne dépasse pas ce que Stripe a retenu, et la TVA le reste (commission-paiement-en-ligne.md l. 22 et l. 24). SAS Mobile Express : 42 paiements à 20 % (métropole), 9,24 € retenus, 7,70 € HT, TVA 1,54 € ; 10 à 8,5 % (Saint-Denis, La Réunion), 2,20 € retenus, 2,03 € HT, TVA 0,17 € ; 5 sans TVA (Cayenne · Centre, Guyane), 1,10 € ; total 10,83 € HT, 1,71 € de TVA, 12,54 € TTC, égal à ce que Stripe a retenu, rien à rendre. SAS Maison Ferrand : 25 paiements en métropole, 5,50 € retenus, 4,58 € HT, TVA 0,92 €. Total du mois des deux sociétés : 82 paiements, 18,04 € retenus (15,41 € HT, 2,63 € de TVA, chaque facture gardant les siens). Prix unitaire HT d'une ligne : 0,183333 € à 20 %, 0,202765 € à 8,5 %, 0,220000 € sans TVA ; montant HT d'une ligne par la différence de deux cumuls : 0,18 € ou 0,19 € à 20 %, 0,20 € ou 0,21 € à 8,5 %, 0,22 € sans TVA.

## Q40. Données fixes de la place des documents déposés

(décision de Claude, option recommandée) SARL Boulangerie des Quais occupe 819,2 Mo sur 1 Go compris, soit 80 %, seuil de l'alerte (place-des-documents.md l. 21) ; SAS Mobile Express a « Stockage » et lit « 1,4 Go utilisés · sans limite avec « Stockage » » (l. 22) ; EI Atelier Lemoine, au forfait seul, occupe 37 Mo. Le chiffre de 812 Mo de la carte devient 819,2 Mo, qui est exactement 80 % de 1 Go (1 024 Mo). Ces 819,2 Mo sont l'état du 13/12/2027 ; les écrans de la place refusée, pleine ou au-delà montrent la société plus tard, chacun à sa date (Q66).

## Q41. Pages qui sortent de la vague B et page retirée

(décision de Claude, option recommandée) Dix-huit pages que le relevé rangeait en vague B n'ont rien à changer et sortent de la vague, chacune avec sa raison dans `vague-b-table.tsv` : la fenêtre du lien, son envoi et la fiche payée, qui ne montrent jamais la commission (commission-paiement-en-ligne.md l. 28) ; les pages du remboursement et de la contestation, où la commission reste due sans avoir et ne se montre pas (l. 26) ; les quatre pages de retour de l'encaissement de l'abonnement (N24.9), qui ne montrent ni montant ni formule, le paiement s'enregistrant à la notification signée (abonnements.md l. 61), seule N24.9-paiement-en-cours-de-confirmation montrant le montant que change la carte ; le tableau de bord de l'éditeur, où les commissions ne se lisent qu'à l'onglet « Commissions » (l. 32). La page `images-module-05/N5.13-proposer-depuis-le-stock-bas-formule-legere.html` se retire : les quantités proposées depuis le stock bas sont dans le forfait (abonnements-formules.md l. 20). Le bouton « Proposer depuis le stock bas » de N5.13 mène alors à `05:N5.13-proposer-depuis-le-stock-bas`, et les documents qui la nommaient la disent « retirée en vague B ».

## Q42. Pages ajoutées à la vague B

(décision de Claude, option recommandée) Huit pages vivantes que le relevé ne rangeait pas en vague B y entrent : `images-module-09/N9.6-e-reporting-attente-de-la-cloture.html` et `images-module-09/index.html`, restes de la vague A qui disent « en attente de la clôture », contraire à la règle de l'e-reporting ; six pages du site public (SP3, SP4, SP5, SP7, SP11, SP12) dont la bande cite une ligne vide (« developpement.md l. 35 », devenue l. 36) ou qui nomment une fonction ou un prix que la carte change. Elles se dessinent avec la page de leur sujet, une seule fois.

## Q43. Écrans nouveaux de la vague B et écrans de la carte non dessinés

(décision de Claude, option recommandée) Les écrans nouveaux sont ceux qu'une règle de W30 lot 1 ou de la carte demande et qu'aucune page ne montre (page « Abonnement » au forfait seul, place à 80 % et au-delà, fenêtre des fonctions au plafond, PDF de la facture des commissions, de sa facture complémentaire et de l'avoir d'une commission remboursée, « Paiement en ligne » sans TVA et à 0 €, case de la connexion cochée, onglet « Commissions », ses entrées « À traiter » et l'avoir d'une commission remboursée par deux opérateurs, fonctions non prises, lecture seule après un retrait, dépôt refusé faute de place, e-mails de la place). Ne se dessinent pas, chacun avec sa raison dans `ecrans_vague_b.py` : C10b, C19, l'ancien C23 et l'ancien C24 de « Stock », M2 à M7, M17 et M20, dont aucune règle du commit a38cd995 ne fait un écran ou que la règle contredit ; M19 se dessine : la facture des commissions vue par l'éditeur (W30-PDF-COMMISSIONS) et l'avoir d'une commission que l'éditeur rembourse lui-même chez Stripe (W30-PDF-AVOIR-COMMISSION, W30-AVOIR-A-DEUX ; commission-paiement-en-ligne.md l. 30 et l. 38) ; C14, C16 et la phrase de la place sur la page « Abonnement » du cabinet vont en vague C.

## Q44. Ce que la vague B laisse à la vague C

(décision de Claude, option recommandée) Une page vue par un cabinet ou par l'expert-comptable déclaré ne se dessine qu'en vague C, même quand un changement de la vague B la touche : les pages « Abonnement » du cabinet et ses fenêtres (N24.1-…-cabinet), l'invitation du cabinet et son retrait, la page publique des abonnements (SP8, dont la bulle de « Paiement par lien »), la page publique des cabinets (SP6), la page des conditions générales vue par un cabinet, et N17.10. Leurs changements de la vague B sont notés dans `vague-b-ecarts.md` pour que la vague C les reprenne, sans dessiner deux fois une page.

## Q45. « 1 compte en plus de celui du propriétaire » et « 5,00 € de moins »

(décision de Claude, option recommandée) Le texte « 3 comptes et 20 factures compris » de la carte devient « 1 compte en plus de celui du propriétaire », ce que dit la règle du forfait (abonnements-formules.md l. 19). Mobile Express sans « Devis en ligne » paie 74,00 € par mois, sous le plafond de 79 € : l'écran dit « 5,00 € de moins », et non « 0 € de moins ».

## Q46. Empreintes « avant dessin » de la porte de la vague B

(décision de Claude, option recommandée) `verif/porte-vague-b.py` note les empreintes des variantes figées dans `travail/ecrans-vagues/empreintes-vague-b-avant-dessin.json`, à part de celles de la vague A (Q33) ; elles se prennent au premier passage de la porte, avant tout dessin, et ne se refont jamais ensuite. Les copies « avant » des pages de la vague B vont dans `travail/vague-b-dessin/avant/<lot>/` ; une page compte comme dessinée dès que sa copie existe.

## Q47. E-mails de la place des documents déposés

(décision de Claude, option recommandée) Les deux e-mails de la place (place-des-documents.md l. 21) sont deux écrans nouveaux du lot WBd, sur le modèle des e-mails du nombre de factures : `images-module-24/EM24.17-email-place-des-documents-a-80.html` (« Vos documents déposés occupent 819,2 Mo sur 1 Go compris. Au-delà, vos nouveaux dépôts seront refusés ; rien ne s'efface. », avec « Ajouter « Stockage » ») et `images-module-24/EM24.18-email-place-des-documents-pleine.html` (« La place de vos documents déposés est pleine : un envoi a été refusé. Rien ne s'efface ; les documents faits par PILIQI et les factures électroniques reçues continuent sans limite. »). Ils vont au propriétaire, et à l'administrateur de tous les établissements sans bouton.

## Q48. Index du module 23 et vignettes des écrans nouveaux

(décision de Claude, option recommandée) Une neuvième page entre dans la vague B, en plus des huit de Q42 : `images-module-23/index.html`, dans le lot WBf, parce que les écrans nouveaux de « Paiement en ligne » (WBf) y prennent leur vignette (commission-paiement-en-ligne.md l. 38). De même, chaque écran nouveau rangé dans un dossier de module prend sa vignette dans l'index de ce module : les trois de WBf dans `images-module-23/index.html` (WBf), les cinq de WBh dans `images-module-25/index.html` (WBh), les seize de WBa, WBb, WBc et WBd dans `images-module-24/index.html`, que dessine WBe, après ces quatre lots (Q35). Les quatorze écrans nouveaux de WBi, rangés dans `images-module-1d`, qui n'a pas d'index, se nomment seulement dans le `LISEZMOI-ECH-WBi.md`. Chaque entrée d'index dit, dans « ce qui change », les vignettes qu'elle ajoute.

## Q49. Dessin à la main et états des écrans nouveaux

(décision de Claude, option recommandée) La vague B n'a pas d'outil de dessin, comme celui de la vague A : ses changements (forfait et fonctions, montants recalculés, bulle, place, écrans nouveaux) touchent le texte de chaque page de façon différente, et chaque page se dessine à la main, entrée par entrée, la porte disant ce qui reste. Un écran nouveau part de son modèle et montre son état « rempli » ; ses états « vide » et « refus », quand ils ne sont ni « sans objet » ni un autre écran nouveau, s'écrivent chacun en une ligne « Ajout » de sa bande, dont la première ligne est « Nouvel écran » et cite sa règle, comme le veut `consignes-w20.md` (l. 48). La porte refuse un écran nouveau identique à son modèle ou dont la bande ne commence pas par « Nouvel écran ».

## Q50. L'index du module 05 ôte le lien de la page retirée en se dessinant

(décision de Claude, option recommandée) `images-module-05/index.html`, qui nomme la page retirée N5.13-proposer-depuis-le-stock-bas-formule-legere (l. 1472 à 1474), est une page du lot WBi : WBi ôte son lien, sa vignette et ses images en la dessinant, ce que dit son entrée, et la porte refuse, une fois l'index dessiné, tout `href` ou `src` qui la nomme encore. Le coordinateur ne fait après le retrait que la marque « (retirée en vague B) » de la ligne 18 de `images-module-1d/LISEZMOI-ECH-W2.md`.

## Q51. WBi se dessine après WBc ; aucun ancien nom de formule sur un écran nouveau

(décision de Claude, option recommandée) Les écrans nouveaux C24 et W30-PLACE-COMPTABLE du lot WBi partent de la page `images-module-1d/images-module-24-E24.6-a-faire-retard-et-suspension.html`, que corrige le lot WBc : WBi se dessine après WBc, pour que ces deux écrans partent de la page déjà corrigée (champ `apres_le_lot` de `lots/WBi.json`), en plus des deux ordres de Q35 (WBe après WBa à WBd, WBj après WBa). La porte refuse sur tout écran nouveau un ancien nom de formule (Simple, Essentielle, Étendue, Complète, « votre formule », « formule propre ») : un écran nouveau ne garde rien de l'abonnement par formules (abonnements-formules.md l. 19).

## Q52. Tout l'ancien vocabulaire des formules quitte les pages de la vague B

(décision de Claude, option recommandée) Sur chaque page de la vague B, rien ne reste de l'abonnement par formules : ni les noms Simple, Essentielle, Étendue et Complète (« l'Étendue », « la Complète », « Formule de base Étendue », « formule propre »), ni « votre formule », « la formule », « une formule », « les formules », « quatre formules », « Formule ou options », ni les cartes des formules avec leurs prix (25 € et 45 € HT) et leurs comptes compris (« 2 comptes compris », « 3 comptes compris », « 1 établissement, 3 comptes »). Le forfait donne « 1 compte en plus de celui du propriétaire » (abonnements-formules.md l. 19) ; un forfait propre garde le forfait et les fonctions de la société (administration-de-l-editeur.md l. 32). Chaque texte ôté se récrit avec le forfait, les fonctions et les options, jamais laissé en blanc. Ne sont pas de l'abonnement et restent : « formule d'arrondi », « formule à prix unique », « formule de tableur », « formule de calcul », et le nombre de comptes d'un établissement ou d'une société (« 3 comptes » de la liste des établissements, « 3 comptes dont 1 compris » de Brasserie du Quai).

Les légendes des index de la vague B (modules 11, 13, 24, 25) se récrivent de même. Celles des pages de la vague C (pages du cabinet) perdent seulement le nom de la formule, en mots neutres (« les options du cabinet », « son abonnement »), sans rien annoncer de la page que la vague C redessinera, dont les règles du cabinet ne sont pas encore toutes écrites ; le nom de fichier ne change pas. La phrase « Quatre formules : 13 €, 25 €, 45 € ou 79 € HT par mois » de l'accueil SP1 devient « Un forfait à 13 € HT par mois, et les fonctions que vous ajoutez, jamais plus de 79 € HT par mois » (consigne de la carte).

Chaque fenêtre ou étape qui faisait choisir une formule (ses cartes « Simple 13 € HT »…) fait choisir les fonctions : le forfait d'office, « Paiement par lien » nommé dedans, sans prix ni case, avec sa bulle « i » au texte de la règle (commission-paiement-en-ligne.md l. 28 ; « Aucune commission… » pour Logistique Rivage, Q37), puis les huit fonctions à cocher avec leurs prix ; le bouton ou la fenêtre « Changer votre formule » devient « Changer vos fonctions et vos options » (abonnements-formules.md l. 43). La porte le contrôle : avant le dessin, un ancien nom de formule ou un prix « … € HT » qui n'est ni des règles ni des cas de l'entrée, laissé sur une page sans consigne, est un problème B ; après le dessin, un ancien nom de formule sur une page corrigée est un problème C, et un prix en euros entiers nouveau sur la page, ni des règles ni des cas, un problème A.

## Q53. Logistique Rivage : 9 comptes, dont 1 compris ; Boulangerie des Quais à l'acceptation de l'invitation

(décision de Claude, option recommandée) Un forfait propre fixe son prix mensuel HT, son plafond, ses factures comprises, sa place comprise, le prix de la facture au-delà, ceux des options et celui de la commission (administration-de-l-editeur.md l. 32), mais pas les établissements ni les comptes compris, qui restent ceux du forfait : 1 établissement et 1 compte en plus de celui du propriétaire (abonnements-formules.md l. 19). Logistique Rivage, avec 6 établissements et 9 comptes, paie donc chaque mois 190,00 € de forfait propre, 5 établissements en plus à 20,00 € et 8 comptes en plus à 5,00 € : 330,00 € HT, 66,00 € de TVA, 396,00 € TTC (cas LR-MOIS), au lieu de 320,00 € avec 3 comptes compris ; « 9 comptes, dont 3 compris » devient « 9 comptes, dont 1 compris », et les champs « Établissements compris » et « Comptes compris » quittent le formulaire du forfait propre et sa fiche. La facture de décembre 2027 déjà émise (330,00 € HT, dont 190 factures au-delà) reste telle qu'elle est : une facture émise ne change plus.

À l'acceptation de l'invitation de son cabinet, la page « Votre abonnement commence » de Boulangerie des Quais montre les lignes du forfait et des fonctions, chacune à son prix HT, au lieu de la ligne de la formule : sans « Votre comptable », 47,00 € de forfait et de fonctions, 67,00 € HT (80,40 € TTC) avec l'établissement en plus (cas BDQ-SANS-VC-MOIS) ; avec « Votre comptable », 62,00 € et 82,00 € HT (98,40 € TTC) (cas BDQ-VC-MOIS) ; « aucun en plus du vôtre, 3 compris » devient « aucun en plus du vôtre, 1 compris ».

## Q54. Place des documents déposés de Hôtel des Tilleuls et d'Atelier Morel

(décision de Claude, option recommandée) SARL Hôtel des Tilleuls et SAS Atelier Morel ont les huit fonctions, « Stockage » comprise : leur page « Abonnement » lit « 2,3 Go utilisés · sans limite avec « Stockage » » (Hôtel des Tilleuls) et « 860,5 Mo utilisés · sans limite avec « Stockage » » (Atelier Morel), sans barre, avec la phrase « Ne comptent pas … » et celle des dépôts du comptable, chacune ayant un cabinet lié (place-des-documents.md l. 22) ; la suspension d'Atelier Morel ne retire aucune fonction et le lien de son cabinet continue en lecture (abonnements-formules.md l. 29), d'où la phrase des dépôts du comptable sur ses pages suspendues ; sa page résiliée ne l'a pas : le lien de son cabinet a pris fin le jour où la résiliation a pris effet, et Atelier Morel n'a pas de déclaration (place-des-documents.md l. 22 ; cabinets-suite.md, « Causes de la fin d'un lien »).

## Q55. Vue du mois de « Factures de PILIQI » de l'éditeur : seulement des cas

(décision de Claude, option recommandée) La vue du mois de novembre 2027 (N25.16-vue-du-mois) ne montre que des factures d'un cas de calculs-vague-b.json : la facture d'abonnement C3K7PW5N9QTX2D8H-000012 de SAS Cabinet Exemple (103,20 € TTC) disparaît, un cabinet ne payant aucun abonnement, et aucune facture des commissions du cabinet ne s'ajoute, faute de cas ; s'ajoutent les deux factures « Commissions de novembre 2027 », émises le 01/12/2027 et déjà payées : SAS Mobile Express, 12,54 € TTC (cas ME-COM-NOV), et SAS Maison Ferrand, 5,50 € TTC (cas MF-COM-NOV), chacune égale à ce que Stripe a retenu. La facture de novembre de Maison Ferrand ne montre que son total TTC, 211,70 € (cas MF-NOV, HT et TVA non calculés, notés null).

## Q56. Versements de Stripe : frais de Stripe et commission de PILIQI

(décision de Claude, option recommandée) Chaque versement de Stripe de SAS Mobile Express montré dans la vague B garde son total des paiements, son net versé et sa ligne du relevé ; ce qu'il retenait sous « Frais » se partage entre les frais de Stripe et la commission de PILIQI, nombre de paiements × 0,22 € (commission-paiement-en-ligne.md l. 22 ; integrations-et-paiement-en-ligne.md l. 48) : VERS-7Q2F-1202 (Montreuil, 02/12/2027), 6 paiements, 1 420,06 €, frais de Stripe 27,28 €, commission 1,32 €, net 1 391,46 € ; VERS-9K4D-1130 (Vincennes), 2 paiements, 689,00 €, frais 14,96 €, commission 0,44 €, net 673,60 € ; VERS-4K9D-1206 (compte de la société, Paris 2 et Rennes 1), 3 paiements, 1 518,40 €, frais 22,87 €, commission 0,66 €, net 1 494,87 € ; VERS-7Q2F-1125, 4 paiements, frais 18,42 €, commission 0,88 €, net 842,17 € ; VERS-7Q2F-1118, 2 paiements, frais 11,36 €, commission 0,44 €, net 515,00 €. À l'affectation, la commission va en 4711, motif « Commission de PILIQI, facture attendue » (comptabilite-cloture-banque-et-tresorerie.md l. 37). L'onglet « Versements » de la page « Paiement en ligne » de l'établissement (N23.1-versements), que ne lisent que le propriétaire et le responsable (commission-paiement-en-ligne.md l. 28), montre la colonne « Frais de Stripe » et la colonne « Commission de PILIQI ». Les pages de la vague C qui montrent ces versements prennent les mêmes cas.

## Q57. Confirmation du retrait de « Votre comptable »

(décision de Claude, option recommandée) La confirmation du retrait de « Votre comptable », qui dit « Le lien avec [cabinet] prendra fin le JJ/MM/AAAA. » (abonnements-formules.md l. 45), est un écran nouveau de la vague B, variante de C06 : W30-RETRAIT-VC, lot WBb, SAS Mobile Express, effet le 01/01/2028, « Le lien avec Cabinet Exemple prendra fin le 01/01/2028. », 12,00 € de moins, 243,00 € HT, TVA 42,30 €, 285,30 € TTC (cas ME-SANS-VC). Ce que voit le cabinet à la fin du lien reste à la vague C (cab-d11).

## Q58. Retrait et fin de « Stockage » au-delà de la place comprise

(décision de Claude, option recommandée) Deux écrans nouveaux disent les textes de place-des-documents.md l. 23 : W30-RETRAIT-STOCKAGE (lot WBb, variante de C06) : SAS Mobile Express, à 1,4 Go, retire « Stockage » le 03/12/2027, effet le 01/01/2028 ; la confirmation dit « Vos documents déposés occupent 1,4 Go pour 1 Go compris. Sans « Stockage », rien ne s'efface, mais vos nouveaux dépôts seront refusés à partir du 01/01/2028 : vos documents se gardent dix ans, et la place utilisée ne redescendra presque jamais sous 1 Go. », 2,00 € de moins (le forfait et les sept autres fonctions font 77,00 €, sous le plafond), 253,00 € HT, TVA 44,30 €, 297,30 € TTC (cas ME-SANS-STOCKAGE), le texte de 900 Mo en état décrit ; W30-FIN-STOCKAGE (lot WBi) : l'alerte du 01/01/2028, « « Stockage » a pris fin : vos documents déposés occupent 1,4 Go pour 1 Go compris ; vos nouveaux dépôts sont refusés. Rien ne s'efface. ».

## Q59. Identifiants C23 et C24 de la vague B

(décision de Claude, option recommandée) Les identifiants C23 et C24 ne se renumérotent pas : dans la carte, ils nomment deux écrans de la case « Stock », non dessinés (Q43) ; dans la vague B, ils nomment le dépôt refusé place pleine et l'« À faire » de la place à 80 % ; ecrans-nouveaux.tsv et la liste des écrans non dessinés le disent, chacun avec son renvoi.

## Q60. Citations mortes des bandes

(décision de Claude, option recommandée) Chaque citation morte d'une bande (ligne vide ou au-delà de la fin du fichier de règles au commit a38cd995) se remplace, dans son entrée, par la ligne qui porte aujourd'hui la même règle, relue à ce commit : la table est dans vague-b-outils/citations_mortes.py (par exemple api-et-webhooks.md l. 21 → l. 16 ; abonnements-formules.md l. 58 → abonnements.md l. 51 ; comptabilite.md l. 91 → comptabilite-cloture-banque-et-tresorerie.md l. 35). Une citation se lit au large, nombres nus compris (« comptabilite.md l. 103, 90 »). La ligne « Ajout · pas de choix de date » de la résiliation à l'année se supprime au lieu de se recitier : elle dit le contraire de la règle (reponses-vague-b-1.md).

## Q61. Fiche de l'abonnement d'une société vue par l'éditeur

(décision de Claude, option recommandée) La fiche de l'abonnement d'une société vue par l'éditeur (N25.21-fiche-abonnement-*) nomme le forfait propre, les fonctions qu'il garde et sa ligne « Commission », sans aucun prix (administration-de-l-editeur.md l. 32 et l. 46) ; les prix du forfait propre et de la commission se lisent dans le geste à deux qui l'écrit (N25.21-ecrire-formule-propre, N25.21-geste-formule-propre-en-attente) et dans « Factures de PILIQI ».

## Q62. Comptes de Hôtel des Tilleuls, Brasserie du Quai et Boulangerie des Quais

(décision de Claude, option recommandée) SARL Hôtel des Tilleuls, payée à l'année sans option, garde 805,80 € HT pour l'année (cas HT-ANNEE) : elle n'a qu'un compte en plus de celui du propriétaire, le compris ; « Comptes 3, dont 3 compris » devient « Comptes 1, dont 1 compris ». SAS Brasserie du Quai a 3 comptes, dont 1 compris, 2 en plus à 5,00 € (cas BQ-BRASSERIE-MOIS, 109,00 € HT, 130,80 € TTC) ; à ses premières étapes, aucune fonction cochée, son total est 43,00 € HT, 51,60 € TTC (cas BQ-ETAPES). SARL Boulangerie des Quais n'a aucun compte en plus du sien (Q53) : « Comptes 3, dont 3 compris » devient « Comptes : aucun en plus du vôtre, 1 compris », et prendre « Votre comptable » la porte de 67,00 € à 82,00 € HT par mois (98,40 € TTC) (cas BDQ-SANS-VC-MOIS et BDQ-VC-MOIS).

## Q63. Résilier à l'année : date de fin choisie

(décision de Claude, option recommandée) Payée à l'année, la résiliation prend effet à la fin de l'année payée ou plus tôt, au jour que choisit le propriétaire, sans remboursement (abonnements.md l. 78 ; abonnements-formules.md l. 48). La fenêtre « Résilier l'abonnement » de SARL Hôtel des Tilleuls (N24.4-resilier-a-l-annee) propose d'office la fin de l'année payée, le 05/02/2028, et laisse choisir un jour plus tôt, aujourd'hui ou plus tard. La ligne de bande « Ajout · pas de choix de date » s'y supprime (Q60). Les pages « Abonnement » de l'Hôtel des Tilleuls qui disaient « la résiliation prend effet à la fin de l'année payée, le 05/02/2028 ; rien n'est remboursé » disent « la résiliation prend effet à la fin de l'année payée, le 05/02/2028, ou plus tôt, au jour que vous choisissez ; rien n'est remboursé ».

## Q64. Statistiques de l'éditeur : place de toutes les sociétés et commissions du mois

(décision de Claude, option recommandée) La page des statistiques (N25.18-statistiques-jour, le 03/12/2027) montre les deux données de administration-de-l-editeur.md l. 69 : « Place utilisée par toutes les sociétés : 146,3 Go », la place additionnée des 212 sociétés, au moins 10 (« moins de 10 sociétés » sinon), sans aucun nombre par société ; et « Commissions de novembre 2027, toutes les sociétés : 82 paiements, 18,04 € retenus par Stripe », lu dans `commissions_mois`, qui ne garde que le nombre et la somme retenue (commission-paiement-en-ligne.md l. 29), jamais par société (cas COM-NOV-TOUTES). La phrase « Aucun montant, aucune société : la page compte, … » devient « Aucune société nommée : la page compte, pour les seuls jours affichés, les tickets, factures et avoirs de tous les établissements, sans aucun montant de leurs ventes, et additionne la place utilisée par toutes les sociétés et les commissions de chaque mois ; un nombre inférieur à 10 s'affiche « moins de 10 ». Chaque lecture s'inscrit au journal de l'éditeur. ».

## Q65. Hôtel des Tilleuls : factures comptées sur l'année payée

(décision de Claude, option recommandée) SARL Hôtel des Tilleuls paie à l'année, du 06/02/2027 au 05/02/2028 : ses factures se comptent sur l'année (abonnements-formules.md l. 48), jamais au mois. Le nombre de l'année est 240 (12 × 20) ; la hausse du 03/12/2027, de 20 à 50 factures par mois, y ajoute (50 − 20) × 12 × 65 ÷ 365 = 64,1, arrondi à la facture du dessus, 65 : 305 (cas HT-FACTURES-ANNEE). Données fixes : le 21/09/2027, 192 factures sur 240, l'alerte de 80 % (page N24.1-abonnement-nombre-de-factures-proche et e-mail EM24.13, datés du 21/09/2027) ; le 26/10/2027, la 241e, première au-delà (e-mail EM24.14) ; fin octobre, 244 : 4 au-delà, 1,20 € HT, facture T4W8HN2Q6ZKD9R3V-000002 du 01/11/2027 ; le 30/11/2027, 251 : 7 au-delà en novembre, 2,10 € HT, facture 000003 du 01/12/2027 (page N24.1-abonnement-au-dela-du-nombre et son PDF) ; le 03/12/2027, 255 sur 240 avant la hausse (fond de la fenêtre N24.10-prendre-plus-de-factures-a-l-annee, qui dit « Factures par mois 50 (aujourd'hui 20) » et « Nombre de factures de l'année : 305 au lieu de 240, 65 de plus. »), puis 255 sur 305 (N24.1-abonnement-a-l-annee, N24.13-revenir-au-mois-fenetre, N24.4-resilier-a-l-annee) ; le 07/01/2028, 290 sur 305 (N24.1-abonnement-annee-qui-se-renouvelle). Chaque compteur dit « Vos factures de l'année : [n] sur [nombre de l'année] au JJ/MM/AAAA », jamais « ce mois-ci ». Ce que la règle ne dit pas : une facture déjà facturée au-delà reste comptée dans l'année, n'est jamais refacturée ni remboursée, et la fin de chaque mois facture le nombre compté au-delà du nombre de l'année moins celles déjà facturées ; après une hausse, aucune nouvelle alerte de 80 % ne part dans la même année payée (une par seuil et par année payée, abonnements-formules.md l. 41). EM24.13 et EM24.14, que le relevé laissait hors de la vague B, y entrent, au lot WBd.

## Q66. Boulangerie des Quais : dates de la place de ses documents (Q40 complétée)

(décision de Claude, option recommandée) Chaque écran de la place de SARL Boulangerie des Quais montre un jour fixé : le 13/12/2027, avant l'ajout de « Votre comptable » du 16/12/2027, 819,2 Mo sur 1 Go compris, 80 % (C24, C26, EM-C1, cas BDQ-SANS-VC-MOIS) ; le 10/01/2028, il reste 2,1 Mo et un envoi de 4,2 Mo est refusé, le premier : dans le panneau de « Boulangerie des Quais · Lyon 2e » (C23, sans chiffre) puis dans l'espace de la société, pièce d'une charge (C23b : « Il reste 2,1 Mo ; cet envoi pèse 4,2 Mo. »), l'alerte de la place pleine née de ce refus (EM-C2, et le bandeau de la page « Abonnement ») et la charge qui attend sa pièce (C27) ; le 20/01/2028, après des dépôts du comptable, jamais refusés, 1,2 Go sur 1 Go compris, « 0 Mo restant », avec le bandeau de la place pleine né le 10/01/2028, dont l'entrée ne s'arrête qu'avec son fait (W30-PLACE-PLEINE, cas BDQ-VC-MOIS). L'alerte née d'un envoi du comptable (W30-PLACE-COMPTABLE) est un autre chemin, illustratif : le même 10/01/2028, si un dépôt du comptable avait porté la place à 1 Go avant tout refus ; une seule alerte de la place pleine part par seuil (place-des-documents.md l. 21). Les écrans de retrait de C20 à C22 sont des états illustratifs hors de ce fil.

## Q67. Logistique Rivage : place comprise de son forfait propre

(décision de Claude, option recommandée) Le forfait propre de SAS Logistique Rivage fixe sa place comprise des documents déposés (administration-de-l-editeur.md l. 32) : 5 Go, écrite « Place comprise des documents déposés : 5 Go » dans le bloc du forfait propre de sa page « Abonnement » (N24.1-abonnement-formule-propre), de la fenêtre « Changer vos fonctions et vos options » (N24.10-changer-votre-formule-formule-propre), du geste à deux de l'éditeur qui l'écrit (N25.21-ecrire-formule-propre, N25.21-geste-formule-propre-en-attente) et de sa fiche vue par l'éditeur (N25.21-fiche-abonnement-formule-propre-en-vigueur), une taille et non un prix. Le 05/01/2028, sa page « Abonnement » lit « 3,1 Go utilisés sur 5 Go compris », barre à 62 %, sous le seuil de 80 %, sans alerte ; la place utilisée ne se montre jamais à l'éditeur (administration-de-l-editeur.md l. 97).

## Q68. Remise d'une hausse du taux : sans objet

Sans objet depuis les règles a38cd995 : la facture des commissions tire son HT et sa TVA de ce que Stripe a retenu, sans remise ni montant de l'arrondi (commission-paiement-en-ligne.md l. 24), et l. 38 ne demande plus d'écran de remise. L'écran W30-PDF-HAUSSE-TAUX et le cas ME-COM-HAUSSE sont retirés de la vague B ; un nouveau taux ne change que le taux de la ligne, au jour du paiement (l. 22).

## Q69. « À traiter » de l'éditeur : paiements illisibles et commissions possibles

(décision de Claude, option recommandée) L'écran W30-A-TRAITER montre deux entrées « Paiement illisible, compte déconnecté » (administration-de-l-editeur.md l. 91), chacune avec le `fee_` de la commission de Stripe, la date du paiement, la somme retenue et « compte inconnu » : la première, du 28/11/2027, 0,22 €, dit « Commissions possibles de ce paiement, déjà nées chez PILIQI : », puis PS-7Q2F-0B14 et PS-7Q2F-0B15, de SAS Mobile Express (SIREN 005 569 900), et « Vérifiez-les à l'onglet « Commissions » avant tout remboursement. » ; la seconde, du 29/11/2027, 0,22 €, dit « Aucune commission possible de ce paiement chez PILIQI. ». Les références suivent la forme des références PILIQI des paiements de la maquette (PS-7Q2F-0A91). L'écran montre aussi l'entrée d'un remboursement fait chez Stripe par l'éditeur (Q73).

## Q70. Refus d'un dépôt faute de place : panneau et espace de la société

(décision de Claude, option recommandée) Le refus d'un dépôt faute de place se dessine en deux écrans de SARL Boulangerie des Quais, le 10/01/2028 (Q66). C23, dans le panneau de « Boulangerie des Quais · Lyon 2e », la pièce d'une facture d'achat : sans aucun chiffre de la place et sans bouton (place-des-documents.md l. 18 ; abonnements.md l. 37), le propriétaire lit « Ce fichier n'a pas été enregistré : la place des documents déposés de la société est pleine. Rien ne s'efface. » et « Ajoutez « Stockage » dans l'espace de la société, page « Abonnement ». », l'achat se validant « pièce du fournisseur manquante » ; l'administrateur qui a accès à tous les établissements lit le même message avec « Seul le propriétaire change les fonctions et les options. » ; un autre compte qui dépose deux fichiers lit « Ces fichiers n'ont pas été enregistrés pour le moment. Rien ne s'efface. Demandez au propriétaire. ». C23b, dans l'espace de la société, la pièce d'une charge : le propriétaire lit le même message avec « Il reste 2,1 Mo ; cet envoi pèse 4,2 Mo. » et le bouton « Ajouter « Stockage » », l'administrateur sans bouton, un autre compte le message sans la place. La société n'ayant que le compte de sa gérante (Q62), les états de l'administrateur et des autres comptes sont illustratifs. Les pages de E5.6 (Mobile Express, Montreuil) ne servent que de modèle de mise en page : la société, l'établissement, le compte et le fournisseur sont ceux de Boulangerie des Quais.

## Q71. Phrase de la place sur la page de l'invitation d'un cabinet

(décision de Claude, option recommandée) La phrase « Les documents que Cabinet Exemple déposera chez vous compteront dans la place de vos documents ; ses dépôts ne sont jamais refusés. » (place-des-documents.md l. 22) va sur la page de l'invitation elle-même, où la personne choisit ses fonctions (cabinets.md l. 52) : `images-module-13/N13.5-invitation-du-cabinet.html`, écran C14, dessiné en vague C. Les deux écrans « Votre abonnement commence » qui la suivent (N13.5-invitation-du-cabinet-votre-abonnement-commence et sa variante sans « Votre comptable », WBb-C20 et WBb-C21) ne la portent pas : la phrase ne se dessine qu'une fois.

## Q72. Factures en plus au forfait public : 480 en plus, 500 par mois

(décision de Claude, option recommandée) Les pages du forfait propre et de sa fenêtre gardaient les nombres d'avant la carte (490 en plus, 510 par mois). Elles disent ceux de abonnements-formules.md l. 33 : « au plus 480 factures en plus par mois (500 par mois) », « de 30 à 480 en plus par mois (de 50 à 500 par mois), 0,20 € HT chacune ; plus de 500 par mois, sur devis », « Devis pour plus de 500 factures par mois », « Factures par mois 500, dont 20 comprises » et « 800 (plus de 500 par mois, soit plus de 480 en plus des 20 comprises) ». La fiche de l'éditeur, qui ne montre aucun montant (administration-de-l-editeur.md l. 97), dit « chaque facture au-delà comptée à son prix public » au lieu de « au prix de l'option ».

## Q73. Remboursement d'une commission par l'éditeur, son avoir, et la facture complémentaire

(décision de Claude, option recommandée) Les règles a38cd995 demandent à l'écran l'entrée de « À traiter » d'un remboursement fait chez Stripe, l'avoir d'une commission remboursée par deux opérateurs et son PDF (commission-paiement-en-ligne.md l. 30 et l. 38 ; administration-de-l-editeur.md l. 30 et l. 91 ; abonnements.md l. 50). Données fixes : le 02/12/2027, l'éditeur rembourse à la main chez Stripe la commission du paiement PS-7Q2F-0A27 de Montreuil (métropole, 20 %), après la facture du 01/12/2027 et avant le jour des pages « À traiter » (04/12/2027), sur la facture des commissions de novembre 2027 de SAS Mobile Express, 0,22 € ; « À traiter » montre son entrée (société et SIREN, référence PILIQI, date et montant, jamais le `fr_`) ; le 03/12/2027, deux opérateurs en font l'avoir (W30-AVOIR-A-DEUX), qui cite la facture et porte une ligne au taux de sa facture : −0,18 € HT, TVA −0,04 €, −0,22 € TTC, déjà remboursé par Stripe, sans rien à payer ni crédit laissé (cas ME-AVOIR-COM ; W30-PDF-AVOIR-COMMISSION). La facture complémentaire des commissions de novembre 2027 porte une seule commission de Montreuil trouvée après la facture du mois : 0,18 € HT, TVA 0,04 €, 0,22 € TTC, « Retenu par Stripe : 0,22 € », déjà payée (cas ME-COM-COMPL ; W30-PDF-COMPLEMENTAIRE). Les écrans du trop retenu (W30-TROP-RETENU, W30-NOTE-A-DEUX) sont retirés : rien n'est jamais rendu (l. 22 à l. 24). Numéros et dates, à la suite de la série de SAS Mobile Express (dernière pièce K7Q2XD9M4PTH8WRC-000012, facture du 01/12/2027) : facture des commissions de novembre 2027, K7Q2XD9M4PTH8WRC-000013 du 01/12/2027 ; avoir de la commission remboursée, K7Q2XD9M4PTH8WRC-000014 du 03/12/2027 ; facture complémentaire des commissions de novembre 2027, K7Q2XD9M4PTH8WRC-000015 du 08/12/2027, après le jour des pages de la vague B, si bien que les totaux de novembre (57 paiements, 12,54 € pour Mobile Express ; 82 paiements, 18,04 € pour les deux sociétés) et les listes de ces pages ne la comptent pas, et aucune liste de la vague B ne la montre : son PDF (W30-PDF-COMPLEMENTAIRE) se dessine seul. SAS Maison Ferrand, dont aucune pièce de PILIQI n'a encore de numéro dans la maquette : facture des commissions de novembre 2027, R3D8MF5K2QXW7T9N-000009 du 01/12/2027.

## Q74. Plafond fictif de l'exemple d'un changement de prix

(décision de Claude, option recommandée) Le plafond de 84 € HT de l'exemple d'un changement de prix (cas ME-PRIX-FICTIF) n'est pas un prix de l'éditeur : il reste marqué « Prix fictif » sur chaque page qui le montre, et aucune autre page ne le reprend ; le vrai prix d'un changement sera celui que l'éditeur annoncera.

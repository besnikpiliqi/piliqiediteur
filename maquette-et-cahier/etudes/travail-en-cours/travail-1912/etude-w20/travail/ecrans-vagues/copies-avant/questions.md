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


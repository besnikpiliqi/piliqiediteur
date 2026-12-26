# L'aide dans l'espace du client : consignes d'écriture

PILIQI est un logiciel français de facturation, caisse, stock, TVA et comptabilité. Cette aide s'ouvre DANS le logiciel, par le menu du compte. Le lecteur est un commerçant, un artisan, un gérant ou un vendeur, déjà connecté, pas un comptable. Il veut savoir quoi faire et comment, tout de suite. Les règles de PILIQI suivent déjà les lois : aucune recherche sur Internet.

## Travail
Dossier : `/tmp/claude-0/s/776445562285/scratchpad/aide-logiciel/`. Votre groupe est `groupes/<G>.json` : une liste de pages du logiciel (`partie`), chacune avec ses fichiers de règles (`/home/user/piliqiediteur/.claude/rules/<regles>`), le texte visible de ses écrans (`ecrans`, entre crochets : les boutons et les liens ; entre accolades : l'aide d'un champ), ses boutons (`boutons`) et ses questions.
1. Pour chaque page, lisez ses règles et ses écrans EN ENTIER. Quand une réponse dépend d'un fichier commun nommé dans « Fichiers communs », cherchez-y par `grep` (ne le lisez pas en entier).
2. Répondez à chaque question, dans l'ordre. Ne changez ni `id` ni `q`. Une question avec `ancienne` a déjà une réponse relue, écrite pour le site public : gardez-la si elle est juste, en y ajoutant ce qui aide quelqu'un qui est dans le logiciel (la page exacte, l'autorisation qu'il faut, ce qui bloque).
3. Chaque bouton de `boutons` doit être expliqué par une réponse au moins, citée dans ses `gestes`. Si aucune question ne s'y prête, AJOUTEZ une question courte, avec les mots d'un client, dans la même page (`id` en minuscules et tirets, 2 à 5 mots, précédé de `plus-`). Un bouton qui ne mérite pas de réponse (doublon, exemple de la maquette, bouton d'un comptable) va dans `brut/<G>-ecartes.json` : `{"partie": {"bouton": "raison courte"}}`.
4. Ajoutez aussi, si une page le mérite, la question qu'un client se posera sûrement et qui manque (un refus, un bouton gris, un état affiché), au plus trois par page.
5. Lancez `python3 -I verifier.py <G> brut` et corrigez jusqu'à 0 à voir. Une citation signalée à tort (ce n'est pas un nom d'écran) se récrit sans guillemets.

## Sortie : `brut/<G>.json`, un tableau JSON
`{"id":"…","partie":"…","q":"…","r":["paragraphe",…],"pas":["étape 1",…],"mots":["…"],"gestes":["Émettre l'avoir"],"fonction":null,"regles":["PAI59"],"doute":""}`
- `r` : un à trois paragraphes courts ; la première phrase répond à la question. `pas` : deux à cinq étapes si on demande « comment », sinon `[]` ; une étape = un geste.
- r + pas : 30 à 80 mots, jamais plus de 95. Texte seul, sans balise.
- `mots` : 3 à 8 mots qu'un client taperait et qui ne sont ni dans la question ni dans la réponse.
- `gestes` : les boutons de `boutons` que la réponse explique, écrits exactement comme là.
- `fonction` : le nom de la fonction payante dont la réponse a besoin (« Devis en ligne », « Charges », « TVA en temps réel », « Trésorerie », « Chiffres clés », « Comptabilité », « Votre comptable », « Stockage »), sinon `null`. Dites-le aussi dans la réponse quand sans elle le geste n'existe pas.
- `regles` : les codes des règles qui prouvent CHAQUE affirmation. Si la page n'a pas de règle à elle, prenez ceux de la colonne « Règles » de son tableau de boutons ou d'un fichier commun.
- `doute` : vide, ou ce que ni les règles ni les écrans ne disent clairement. Mieux vaut une réponse plus courte et sûre.

## Les noms
Un menu, un bouton, un champ ou un état s'écrit « exactement comme à l'écran ». Le chemin d'une page se dit « Ouvrez « Factures » » (nom du menu de côté). Une page qui n'est pas au menu se dit par le chemin qui y mène. N'inventez jamais un bouton. Ne citez jamais un nom, une somme ou un établissement d'exemple de la maquette.

## Ton
Français simple, vouvoiement, phrases courtes, présent. Aucun mot de développeur. Un terme de métier obligatoire s'explique en quelques mots. Guillemets « », apostrophe ’, « 1 000 € ». Un mot de loi seulement s'il aide ; jamais de numéro d'article.

## Interdit (bloquant)
1. Affirmer ce que ni les règles ni les écrans ne disent ; promettre un délai.
2. Certifié, certificat, certification (dites « l'attestation individuelle de l'éditeur ») ; magasin (dites « établissement ») ; gagner (dites « bénéfice ») ; Piliqi (écrivez PILIQI) ; intelligence artificielle ; assistance gratuite, comprise ou payante.
3. Les secrets : protections internes, ce que PILIQI surveille, nombre d'essais avant un blocage, délais contre la fraude, gestes et accès de l'éditeur, isolation des sociétés, hébergeurs et outils (hors Stripe et SUPER PDP), le premier mot de passe d'un compte.
4. Une question `etablissement` se lit par un vendeur : elle ne parle JAMAIS d'autres établissements, du nombre d'établissements, ni de l'espace de la société. Ce qui se fait ailleurs se dit : « Demandez-le au propriétaire de la société. »
5. Quand un geste demande une autorisation, dites « Il vous faut l'autorisation « … » » avec son nom exact ; quand il est réservé au propriétaire, dites « Seul le propriétaire… ».
6. Points non tranchés, à ne jamais écrire : reprise des anciennes factures d'un autre logiciel ; prix de l'assistance ; qui répond à l'assistance au-delà de « une personne vous répond » ; chèque d'acompte refusé après la facture finale ; abonnement payé deux fois ; facture d'un cabinet après la fin du lien ; foyer fiscal du dirigeant ; clôture avant la fin de la révision du comptable ; qui coche les autorisations d'un vendeur ; cession annulée.
7. La gratuité et la commission d'un cabinet ; les anciens prix. Un prix ne s'écrit que dans une question sur le prix, tiré des règles AFO19 à AFO54.

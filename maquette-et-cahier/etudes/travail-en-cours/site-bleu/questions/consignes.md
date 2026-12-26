# Questions et réponses de l'aide de PILIQI : consignes d'écriture

PILIQI est un logiciel français de facturation, caisse, stock, TVA et comptabilité. Ces réponses se lisent sur le site public, dans l'aide. Le lecteur est un commerçant, un artisan ou un gérant, pas un comptable. Il veut savoir quoi faire et comment, tout de suite.

## Travail
- `titres.json` donne la liste fixe : chaque question de votre groupe sans clé `verbatim`. N'en ajoutez pas, n'en retirez pas, ne changez pas `q` ni `id`.
- Pour chaque question, lisez les fichiers de règles de `lire` (`/home/user/piliqiediteur/.claude/rules/<nom>.md`, avec leurs suites `.ecrans.md` et `.regles-2.md` du même nom), puis répondez. Un nom de menu ou de bouton se lit dans ces fichiers (« Boutons qui l'ouvrent », « Boutons qui enregistrent ») et s'écrit exactement comme là.
- Vous n'écrivez que votre fichier de sortie. Ne touchez à aucun autre fichier. Aucune recherche sur Internet, aucun commit.

## Sortie : un tableau JSON, un objet par question, dans l'ordre de `titres.json`
`{"id":"…","r":["phrase ou paragraphe",…],"pas":["étape 1",…],"mots":["…"],"lien":null,"regles":["PTV38"],"doute":""}`
- `r` : un à trois paragraphes courts. La première phrase répond à la question, sans détour.
- `pas` : deux à cinq étapes si la question demande « comment », sinon `[]`. Une étape = un geste : « Ouvrez « Ventes », puis « Devis ». »
- Toute la réponse (r + pas) tient en 30 à 80 mots. Texte seul, sans balise.
- `mots` : 3 à 8 mots ou expressions qu'un client taperait et qui ne sont pas déjà dans la question ni la réponse (autres noms, mots courants : « facturette », « mdp », « RIB »).
- `lien` : `null`, ou `{"href":"…","texte":"…"}` vers la page du site qui en dit plus, dans cette liste seulement :
  SP2-ce-que-fait-piliqi.html (#vendre #encaisser #cloture #acheter #recue #stock #declarer #declaration #ecritures #garder #equipe #etablissements #limites), SP3-facture-electronique.html (#concerne #loi #fait #vous #mots), SP4-caisse-securisee.html (#jour #mois #attestation), SP5-pour-votre-activite.html (#commerce #batiment #restauration #hebergement #location #occasion #services #outre-mer), SP6-cabinets.html, SP7-securite-et-donnees.html (#donnees #duree #donnees-clients #partir), SP8-abonnements.html (#calcul #forfait #fonctions #payer), SP9-commencer.html (#etapes #attente #passer #non), SP13-avec-votre-comptable.html (#question #lier #lit #comptabilite #charges #tva #echanges #fin), SP15-aide-emettre-les-factures-repetees.html, SP16-aide-enregistrer-un-paiement-recu.html
- `regles` : les codes des règles qui prouvent CHAQUE affirmation de la réponse (jamais affichés).
- `doute` : vide, ou ce que les règles ne disent pas clairement. Mieux vaut une réponse plus courte et sûre.

## Ton
- Français simple, vouvoiement, phrases courtes, présent. « Vous ouvrez », « PILIQI fait ». Aucun mot de développeur (jeton, table, champ de base, UTC, serveur).
- Un terme de métier obligatoire s'explique en quelques mots.
- Une fonction payante en plus du forfait se dit : « avec la fonction « Charges » ». Sans prix, sauf dans les questions sur le prix.
- Guillemets « », apostrophe ’ (typographique), nombres « 1 000 € ».

## Interdit (bloquant)
1. Affirmer ce que les règles ne disent pas. Pas de « en général », pas de promesse de délai pour l'assistance.
2. Les mots : certifié, certificat, certification (dites « l'attestation individuelle de l'éditeur ») ; magasin (dites « établissement ») ; gagner (dites « bénéfice ») ; le seul, aucun autre logiciel ; « assistance comprise » ou gratuite ou payante ; intelligence artificielle, Claude ; client « Piliqi » (écrivez PILIQI).
3. Les secrets : protections internes, ce que PILIQI surveille, nombre d'essais avant un blocage, délais contre la fraude, gestes à deux opérateurs de l'éditeur, accès de l'éditeur à un espace, réponses pareilles que le SIREN soit inscrit ou non, isolation des sociétés entre elles, nom des hébergeurs ou des outils (hors Stripe et SUPER PDP).
4. Les rôles : pas de tableau de qui peut quoi, ni « seul le responsable… ». Dites le geste. « Votre compte de propriétaire » est permis quand le geste ne se fait que de là (s'abonner, résilier, lier un comptable…).
5. Ces points ne sont pas tranchés, n'en parlez pas du tout : reprise des anciennes factures d'un autre logiciel ; prix de l'assistance ; qui répond à l'assistance au-delà de « une personne vous répond » ; chèque d'acompte refusé après la facture finale ; abonnement payé deux fois ; facture d'un cabinet après la fin du lien ou avant la signature de la lettre de mission ; foyer fiscal du dirigeant ; clôture de l'exercice avant la fin de la révision du comptable ; un responsable qui coche les droits de ses vendeurs ; cession d'établissement annulée ; six fenêtres d'équipe (réintégrer ou réactiver un compte, retirer une clé de sécurité).
6. La gratuité et la commission d'un cabinet : jamais ici ; un comptable est renvoyé vers la page « Cabinets » (SP6).
7. La maquette ou « démonstration » : la seule phrase permise est celle de la page « Commencer » (« vous découvrez PILIQI de l'intérieur, avec un exemple déjà rempli »), sans lien.
8. Ce qu'un comptable ne voit pas se dit « jamais dans l'espace de la société ».
9. Les anciens prix. Les seuls prix : ceux de `site-bleu/src/pages/SP8-abonnements.html`.

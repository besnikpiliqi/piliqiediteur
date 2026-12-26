# W29 · Relecture adverse n° 1 (complet et sans contradiction)

Proposition relue : `proposition.json` et `proposition.md` (35 entrées), appliquées sur une copie de `CLAUDE.md`, `.claude/feuille-de-route.md` et de toutes les règles (`.claude/rules/*.md`) au commit `3ca2e9b3` (le même que la proposition, et que la branche distante). Rien n'est corrigé ici.

## Contrôles mécaniques : sans défaut

- Les 33 « avant » sont mot pour mot la ligne actuelle, au numéro dit ; les deux ajouts vont à la fin de leur fichier ; aucune ligne ajoutée ni ôtée au milieu d'un fichier ; nombre de lignes inchangé ailleurs (comptes-et-equipe 108, cabinets 102, etc.).
- Indentation et puce gardées pour chaque ligne ; ni espace double, ni espace de fin.
- `proposition.md` cite exactement les « avant » et « après » du JSON.
- Tailles après application (caractères, `LC_ALL=C.UTF-8 wc -m`) : toutes sous 40 000 ; `cabinets.md` 39 445, `lois-a-relire.md` 38 949. Attention : `wc -m` sous la locale POSIX de cette machine compte des octets (41 069 et 40 401) ; mesurer en UTF-8.
- Plus aucune « moi-même » dans `CLAUDE.md`, la feuille de route et les règles.
- Les numéros cités dans les raisons et le tableau du sens retenu sont justes (caisse-et-clotures 16, 17, 38, 48, 119 ; abonnements-formules 20, 37 ; comptes-et-equipe 38 ; societe-et-etablissements 45 ; demonstration 25 ; emails-audit-fichiers 30 ; documents-de-vente 109 ; paiements-et-avoirs 48 ; cabinets 71, 100).
- Aucun prix tranché ; `integrations-et-paiement-en-ligne.md` l. 34 ne change que la clause du propriétaire.
- Relu hors du relevé (grep large : propriétaire avec vend, vente, caisse, factur, encaiss ; « autorisé à vendre », « autorisés à encaisser », « Facturer », « page du lien d'inscription », « étape », « verrou ») : aucune autre ligne ne suppose encore un propriétaire qui ne vend pas.

## Défauts

### Bloquants

**B1 · Règle écrite depuis une source non officielle** — `production-comptable-du-cabinet.md` l. 29 (et `lois-a-relire.md`, ajout W29-1).
La radiation constatée existe déjà (`cabinets.md` l. 34, `equipe-du-cabinet.md` l. 21, `administration-de-l-editeur.md` l. 18), mais la ligne nouvelle en tire deux règles de droit neuves : après elle, la facture sort « sans titre ni mention de l'Ordre (ordonnance n° 45-2138, art. 20) », « le travail fait avant la radiation se facturant toujours » ; et une association de gestion et de comptabilité porte « l'indication du conseil régional » (« décret n° 2012-432, art. 153 »). Ces articles n'ont été lus que dans les recueils publiés par l'Ordre (`usages-facturation-cabinets.md`, l. 18 : Légifrance refusé ; l. 75 : art. 153 « [D], lu » dans le recueil), et la proposition elle-même les range dans W29-1 « (source non officielle) ». Or `lois-a-relire.md` l. 14 : « Jamais une règle écrite depuis un site privé, la presse, une source secondaire […] : un élément marqué « source non officielle » se lit au Journal officiel […] avant son lot, et la règle qu'il vise ne change pas d'ici là. » W29-1 vise justement « La facture d'honoraires est une facture ordinaire », que ce même lot change.
Correction : garder l. 29 sans ce qu'elle tire de l'art. 20 (facture après la radiation) ni l'association de gestion (art. 153), seulement ce que fondent des sources officielles lues (CGI, ann. II, art. 242 nonies A, lu par service-public) ; laisser ces deux cas dans W29-1, que le lot de la facture d'honoraires relit sur Légifrance et soumet à l'éditeur s'ils ajoutent un cas (`lois-a-relire.md` l. 12) ; ou citer la source officielle effectivement lue.

**B2 · Verrou partagé de la ligne de la société à chaque vente** — `comptes-et-equipe.md` l. 103 (après).
« toute vente, tout encaissement et toute ouverture de caisse relisent le propriétaire sous un verrou partagé de cette ligne » contredit `tables-de-la-base.md` l. 165 et 166 : « verrouiller une ligne (`FOR UPDATE`, `FOR SHARE`) demande le droit de la modifier » et la ligne verrouillée « passe la politique de modification du compte » ; chaque vendeur, responsable ou observateur devrait donc pouvoir modifier la ligne de la société, hors de ses droits. L. 167 prévoit, pour une ligne d'une autre portée, « une fonction de la base faite pour cela » : la proposition ne la nomme pas. Aucun ordre des verrous n'est dit, alors que `cabinets.md` l. 42 verrouille « d'abord la ligne de la société » à chaque geste d'un lien et dans la tâche de chaque heure. Enfin le verrou vise toutes les ventes de toute la société, alors que seules celles du compte du propriétaire dépendent de la transmission (ligne chaude, contraire à « Vitesse »).
Correction : limiter la relecture sous verrou aux ventes, encaissements et ouvertures de caisse faits par le compte du propriétaire ; nommer le mécanisme (fonction de la base de `tables-de-la-base.md` l. 167, ou verrou sur la ligne du compte du propriétaire) et sa place dans l'ordre des verrous ; garder la paire de tests du groupe `concurrence`.

**B3 · Décision de l'éditeur restreinte sans question** — `comptes-et-equipe.md` l. 93.
« un compte autorisé à vendre n'encaisse que dans un établissement à la fois » est sans marque, donc une décision de l'éditeur (`organisation-du-travail.md` l. 60). L'après la réduit à la caisse personnelle et ouvre, pour les modes autres que les espèces, l'encaissement « dans tout établissement où le compte encaisse » ; elle ôte aussi le membre du cabinet, qui n'encaissait que dans un établissement à la fois et peut désormais noter des paiements dans plusieurs. La proposition le signale (« À voir de près ») mais n'en fait aucune question : QW29-1 à 5 n'en parlent pas. `CLAUDE.md` : une contradiction « se soumet à l'éditeur ».
Correction : ajouter QW29-6 (a, recommandée : la restriction proposée, avec sa marque bornée ; b : garder « n'encaisse que dans un établissement à la fois » pour tout paiement, le propriétaire fermant sa caisse avant de noter un paiement ailleurs), ou garder la phrase de l'éditeur mot pour mot et ne changer que la clause du propriétaire.

**B4 · Forfait de la lettre en HT, ventes calculées depuis le TTC** — `equipe-du-cabinet.md` l. 67 et `production-comptable-du-cabinet.md` l. 28 (après).
La lettre porte « le montant HT de chacune de ses périodes », que « Honoraires à facturer » propose « au montant […] que fixe la lettre ». Or `prix-et-tva.md` l. 75 : toute vente « se calcule une seule fois, à son enregistrement, depuis les prix TTC » ; l. 94 : le PU HT d'une ligne est « son PU TTC ÷ (1 + le taux compris dans ce prix) » ; l. 99 : le PU HT d'une vente « ne se saisit jamais » ; la feuille de route (étape 1) : « ventes toujours au prix TTC ». Aucune règle ne dit comment un montant HT devient le prix TTC d'une ligne ; la raison de l. 28 (« aucune règle d'arrondi n'est nécessaire ») est donc fausse. Exemple tiré de `prix-et-tva.md` l. 91 : un forfait de 20,83 € HT à 20 % donne 25,00 € TTC ; seule, la ligne redonne 20,83 € HT, mais deux lignes de 25,00 € donnent 20,84 € et 20,83 €, soit 41,67 € HT au lieu des 41,66 € de la lettre. C'est un point de calcul et d'arrondi, à soumettre à l'éditeur (protocole, point 4).
Correction : d'abord, puisque les cabinets facturent en HT (décision de l'éditeur : « comme font tout expert comptable » ; prix unitaire HT relevé dans `usages-facturation-cabinets.md`), une règle de passage du HT de la lettre au TTC de la ligne (arrondi au centime, puis calcul depuis ce TTC, avec l'écart possible d'un centime sur le HT), soumise à l'éditeur comme question QW29 ; à défaut, une lettre qui fixe le TTC de chaque période ; corriger la raison de l. 28.

### Non bloquants

**N1 · Transmission d'un cabinet hors du verrou** — `comptes-et-equipe.md` l. 103 (après).
La ligne commence par « Dans une entreprise » puis dit « ou y facture dans un cabinet » : le cabinet est à la fois hors et dans la phrase, et le verrou qui empêche une vente de l'ancien propriétaire après le passage ne vise que l'entreprise (« avant de relire ces caisses »), alors que `equipe-du-cabinet.md` l. 58 transmet la propriété d'un cabinet « comme celle d'une société » : une facture de l'ancien propriétaire peut passer après le passage.
Correction : séparer l'attente des caisses (entreprise) de ce qui vaut pour tous (vente ou facture d'office du nouveau propriétaire ; sérialisation avec toute vente et toute facture du compte du propriétaire, cabinet compris, et son test).

**N2 · « Vendeurs » dans un établissement d'un cabinet** — `tableau-de-bord.md` l. 13 (après).
« par le propriétaire dans chaque établissement de sa société » vise aussi un établissement d'un cabinet, qui n'a ni vendeur ni tableau « Vendeurs » (`cabinets.md` l. 100).
Correction : « dans chaque établissement de sa société, hors d'un établissement d'un cabinet », comme `comptes-et-equipe.md` l. 33.

**N3 · Fermeture d'office au transfert forcé incomplète** — `administration-de-l-editeur.md` l. 51 (après).
Un nouveau cas de fermeture d'office naît hors du thème de la caisse : `caisse-et-clotures.md` l. 38 ne connaît que la clôture du jour et le minuit. Le pluriel « ses caisses personnelles encore ouvertes » ne s'accorde pas avec une seule ouverte à la fois (`caisse-et-clotures.md` l. 18). La fermeture écrit dans des établissements hors de la portée possible du compte qui accepte : `isolation-et-lectures.md` l. 67 ne permet que la lecture des caisses ouvertes. Le relevé garde le « nom figé de qui l'a fermée » (`isolation-et-lectures.md` l. 64), que la règle ne donne pas. La paire vente contre transfert forcé, citée pour le cahier, n'est pas dans la règle.
Correction : « sa caisse personnelle encore ouverte, s'il en a une » ; ajouter ce cas à `caisse-et-clotures.md` (ligne en fin de fichier ou renvoi) ; dire qu'elle se ferme dans le contexte de son établissement et qui est nommé sur son relevé ; reprendre le verrou de B2 pour le transfert forcé.

**N4 · Débours d'un cabinet** — `production-comptable-du-cabinet.md`, ajout en fin.
« ne vaut que pour une somme payée […] sous le mandat de débours de sa lettre de mission » : `cabinets.md` l. 26 garde la saisie à la main d'une fiche client, qui peut n'avoir ni dossier ni lettre : son débours n'est alors ni permis ni refusé ; le texte ne dit pas si PILIQI refuse la ligne sans mandat ou seulement l'aide ; `prix-et-tva.md` l. 141 (« toute facture, dans tout établissement, peut porter une ligne « Débours » ») ne renvoie pas à cette condition.
Correction : trancher (refus sans mandat ou aide seule) et le dire ; régler le client sans lettre ; ajouter un renvoi dans la règle nouvelle vers `prix-et-tva.md` « Débours » (ou l'inverse, en fin de fichier).

**N5 · Marques « option recommandée » sans question** — `comptes-et-equipe.md` l. 103, `administration-de-l-editeur.md` l. 51, `production-comptable-du-cabinet.md` (ajout en fin), `missions-du-cabinet.md` l. 47.
`organisation-du-travail.md` l. 60 et 65 : « (décision de Claude, option recommandée) » applique la recommandation d'une question restée sans réponse. Ni la caisse gardée et les verrous, ni la fermeture d'office du transfert forcé, ni les débours n'ont de question QW29. À l. 47, la ligne mère (l. 46) porte déjà « ce que tient son dossier : décision de Claude, option recommandée » : la marque bornée ajoutée la redit, contre la règle que la proposition se donne (« une ligne déjà marquée en tête n'en reçoit pas d'autre »).
Correction : une question par choix (avec option a) ou la marque « (décision de Claude) » seule ; ôter la marque redite de l. 47 ou la ramener à QW29-5.

**N6 · La décision de l'éditeur sur la facturation du cabinet n'est écrite nulle part comme la sienne** — `cabinets.md` l. 24 ; `equipe-du-cabinet.md` l. 65.
« un cabinet doit facturer selon comme font tout expert comptable » n'est écrit que par des détails marqués « décision de Claude » (mensualités, débours, mentions, foyer). `CLAUDE.md` : une nouvelle décision de l'éditeur s'écrit dans le fichier de son thème. À `equipe-du-cabinet.md` l. 65, la marque de fin de ligne « (décision de Claude, option recommandée) » couvre maintenant « par le propriétaire du cabinet », décision de l'éditeur.
Correction : écrire le principe sans marque dans « Établissement et honoraires » (`cabinets.md` l. 24, « décision de l'éditeur, précisée par Claude ») ; borner la marque de l. 65 à ce que Claude a tranché.

**N7 · Facture d'honoraires : liste incomplète** — `production-comptable-du-cabinet.md` l. 29 (après).
« la nature (forfait, provision, temps passé, travail en plus) » oublie « l'honoraire complémentaire lié à un résultat » que l. 28 propose.
Correction : ajouter l'honoraire complémentaire à la liste.

**N8 · Tournures ambiguës** — `inscription-et-verification.md` l. 71 ; `paiements-et-avoirs.md` l. 31 ; `societe-et-etablissements.md` l. 103.
L. 71 : « son propriétaire y facturant d'office dans chaque établissement » : « y » renvoie à la page du lien d'inscription. L. 31 : « Un compte autorisé à vendre […] et le propriétaire […], ses paiements étant à son nom » : « ses » a deux sujets. Les règles nomment tantôt « le propriétaire ou un compte autorisé à vendre » (paiements l. 31, societe l. 103, integrations l. 34), tantôt « un compte autorisé à vendre » seul pour y comprendre le propriétaire (`devis.md` l. 70, `comptes-et-equipe.md` l. 99, `paiements-et-avoirs.md` l. 83 et 84) : un lot pourrait en conclure que le propriétaire n'y est pas.
Correction : « son propriétaire facturant d'office » ; « leurs paiements étant à leur nom » ; dire une fois, à `comptes-et-equipe.md` l. 33, que « compte autorisé à vendre » (« à encaisser ») comprend toujours le propriétaire.

**N9 · Même ligne et même fichier que W30** — `integrations-et-paiement-en-ligne.md` l. 34 ; `cabinets.md`.
W30 (paiement par lien au forfait, abonnement du cabinet) change la fin de la même l. 34 (« Sans « Paiement par lien », le mode ne se montre pas ») : le second lot appliqué aura un « avant » périmé. `cabinets.md` n'a plus que 555 caractères de marge sous 40 000.
Correction : appliquer W29 et W30 l'un après l'autre, en relançant `proposition-outils/generer.py` entre les deux, et mesurer `cabinets.md` en UTF-8 après le second.

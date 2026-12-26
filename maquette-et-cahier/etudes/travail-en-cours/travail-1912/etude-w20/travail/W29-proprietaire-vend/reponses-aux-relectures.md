# W29 · Réponses aux deux relectures adverses

Proposition corrigée : `proposition.json` (39 entrées : 36 lignes remplacées, 3 ajoutées à la fin) et `proposition.md`, régénérés par `proposition-outils/generer.py` et `proposition-outils/ecrire_md.py`, relus au commit `3ca2e9b3`, qui est encore celui du dépôt et de la branche distante. La première version est gardée pour comparaison dans `verifs/` (`proposition-premiere-version.json` et `.md`, et les deux outils).

Contrôles refaits sur la version corrigée (`verifs/controle.py`, en plus de ceux de `generer.py`) :

- chaque « avant » est mot pour mot la ligne actuelle, au numéro donné ; chaque « avant » et chaque « après » sont dans `proposition.md` ;
- aucune ligne ajoutée ni retirée au milieu d'un fichier ; indentation et puce gardées ; ni espace double, ni espace de fin, ni « désormais » ;
- tailles en caractères (`len()` sur le texte UTF-8) : `cabinets.md` 39 483, `lois-a-relire.md` 39 611, tous les autres fichiers de règles sous 37 000 ; en octets, `cabinets.md` fait 41 107 et `lois-a-relire.md` 41 075, ce que compte `wc -m` sous la locale C : ce n'est pas la mesure de la règle ;
- plus aucune « moi-même ici » dans les règles, `CLAUDE.md` et la feuille de route ;
- isolation (protocole de rigueur, point 2) : la seule écriture nouvelle hors de l'établissement courant, la fermeture d'une caisse vide, et la lecture des caisses du propriétaire au passage de la propriété sont écrites dans la liste fermée de `isolation-et-lectures.md` (l. 67) ;
- les dix questions QW29-1 à QW29-10 sont dans `proposition.md`, et chaque marque « option recommandée » nouvelle ou déplacée y renvoie (tableau « Marques et questions »).

Vérifications faites pour ce tour :

- `verifs/ht_ttc.py` : un montant hors taxe passé au TTC (HT × (1 + taux), arrondi au centime, demi-centime au-dessus), puis recalculé comme toute ligne de PILIQI (`prix-et-tva.md`, l. 82), redonne son HT pour tous les montants de 0,01 € à 10 000,00 €, aux taux de 20 ; 13 ; 10 ; 8,5 ; 5,5 ; 2,1 ; 1,75 ; 1,05 et 0,9 %.
- `verifs/ht_ttc_lignes.py` : plusieurs lignes au même taux s'écartent de la somme de leurs HT d'au plus un centime par paire de lignes, mesuré jusqu'à 8 lignes (3 centimes au plus). La borne se prouve : l'écart vaut moins de n × 0,5 ÷ (1 + taux) + 0,5 centime, donc au plus la partie entière de n ÷ 2.
- `verifs/temps_passe.py` : au temps passé, arrondir un PU TTC horaire puis le multiplier par les heures s'écarte jusqu'à 13 centimes pour 37,5 heures ; passer au TTC le HT de la ligne entière, sur une ligne d'une unité, ne s'écarte jamais.
- Légifrance refuse toujours la lecture automatique (403, essayé sur R. 111-2). La rétractation est lue sur service-public.gouv.fr, F10485 (« Vérifié le 01 janvier 2026 ») : délai de 14 jours au moins, à partir du lendemain de la signature pour un service ; demande expresse recueillie sur papier ou sur un support durable, sans laquelle le consommateur qui se rétracte ne paie rien ; L. 221-18 à L. 221-28. R. 111-2 n'est trouvé que par extrait.
- Le message du refus d'une seconde caisse existe dans le code actuel (`app/Domain/Facturation/Services/VerificateurCaissesPersonnelles.php`, l. 171 : « Fermez d'abord votre caisse de {nom} : vous n'encaissez que dans un magasin à la fois. ») ; il est repris, « magasin » devenant « établissement ».

Arbitrages entre les deux relectures, là où elles se contredisent :

1. `comptes-et-equipe.md` l. 93 : la relecture 1 proposait une question dont l'option a serait l'assouplissement ; la relecture 2 demande de garder la phrase de l'éditeur. Retenu : la relecture 2, parce que `organisation-du-travail.md` (« Questions et comptes rendus ») dit qu'« une recommandation ne remplace jamais une décision de l'éditeur déjà écrite ». La phrase reste mot pour mot, « membre du cabinet » compris ; l'assouplissement est l'option b de QW29-6.
2. `production-comptable-du-cabinet.md` l. 29 : la relecture 1 demande de retirer ce qui vient des art. 20 et 153 ; la relecture 2 demande de les corriger (suspension, faculté). Retenu : la relecture 1, parce que ces articles ne sont lus que dans les recueils de l'Ordre (`lois-a-relire.md`, l. 14). Les corrections de la relecture 2 passent dans W29-1 : radiation et suspension, art. 153 noté comme une faculté.
3. Débours : la relecture 2 demande de citer l'art. 22 dans la clause du mandat. Mais l'art. 22 n'est lu, lui aussi, que dans le recueil de l'Ordre. Retenu : aucune clause de mandat dans la lettre, aucune règle tirée de l'art. 22 ; l'art. 22 et la question de l'avance sur les fonds du cabinet vont dans W29-1. La ligne « Débours » ne s'appuie que sur le BOFiP lu.
4. Transfert forcé : la relecture 1 demande de compléter la fermeture d'office des caisses. Retenu : le transfert forcé attend la caisse fermée, comme la transmission, ce qui ôte le défaut lui-même (raisons au point N3 de la relecture 1) ; la fermeture d'office devient l'option b de QW29-8.

## Relecture 1

### B1 · Règle écrite depuis une source non officielle (`production-comptable-du-cabinet.md` l. 29, W29-1) — corrigé

- La l. 29 ne garde que ce que fondent des sources officielles lues : la désignation de chaque ligne (mission, nature, période) selon CGI, ann. II, art. 242 nonies A, lu par service-public.gouv.fr (F31808), et la date de la version de la lettre de mission, que suit la facture.
- La clause de la mention de l'Ordre ne change pas : « dès que son inscription est vérifiée ». Plus rien sur la facture après une radiation (art. 20) ni sur l'association de gestion et de comptabilité (art. 153).
- W29-1 garde ces deux cas comme points à relire sur Légifrance avant le lot. Il vise les seuls points en attente (« « La facture d'honoraires est une facture ordinaire » (mention de l'Ordre) »), que ce lot ne change pas : `lois-a-relire.md` l. 14 est respecté.
- QW29-4 a ne parle plus de radiation.

### B2 · Verrou partagé de la ligne de la société à chaque vente (`comptes-et-equipe.md` l. 103) — corrigé

- Seuls les gestes du compte du propriétaire en exercice prennent le verrou : chaque vente (ticket ou facture), encaissement ou ouverture de caisse qu'il fait. Les gestes des autres comptes ne le prennent pas, ce que la ligne dit : la ligne de la société ne devient pas chaude.
- Mécanisme nommé : un verrou partagé posé par « une fonction de la base faite pour cela », comme `tables-de-la-base.md` l. 167, puisque verrouiller une ligne demande le droit de la modifier (l. 165).
- Ordre : la transmission verrouille « d'abord la ligne de la société, avant toute autre écriture », et chaque geste du propriétaire relit « d'abord, avant toute autre écriture », comme `cabinets.md` l. 42.
- Chaque paire garde son test du groupe `concurrence`. Le cahier ajoute la vente d'un autre compte, qui ne prend pas le verrou.

### B3 · Décision de l'éditeur restreinte sans question (`comptes-et-equipe.md` l. 93) — corrigé

- La phrase de l'éditeur reste mot pour mot, sans marque. Seule change la clause « comme le propriétaire qui vend lui-même dans plusieurs », qui devient « comme le propriétaire, qui vend dans chaque établissement ». Le membre du cabinet reste dans la phrase.
- QW29-6 pose le choix. a), appliquée : la règle reste, tout encaissement compris. b) : l'assouplissement de la première version, sur la caisse personnelle et « Hors des caisses ». Voir l'arbitrage 1 : l'option a ne peut pas être l'assouplissement.

### B4 · Forfait de la lettre en HT, ventes calculées depuis le TTC — corrigé

- Une ligne nouvelle à la fin de `production-comptable-du-cabinet.md`, « Montants hors taxe des honoraires », fait passer le HT au TTC. Chaque ligne d'honoraires est d'une seule unité. Son PU TTC vaut son montant HT × (1 + taux), arrondi une fois au centime (demi-centime au-dessus), comme au guichet unique (`guichet-unique-oss.md` l. 39). La ligne se calcule ensuite comme toute vente.
- Au temps passé, c'est le HT de la ligne entière (heures × taux, arrondi) qui passe au TTC. La désignation dit les heures et le taux.
- L'écart est dit et mesuré : une ligne seule retombe pile ; un document de plusieurs lignes au même taux s'écarte au plus d'un centime par paire de lignes. L'exemple de la relecture est repris : 41,67 € au lieu de 41,66 €.
- Point de calcul et d'arrondi : soumis à l'éditeur comme QW29-9. Option a appliquée ; b : une lettre en TTC ; c : un calcul depuis le HT pour un cabinet.
- La raison de la l. 28 est corrigée : elle ne dit plus qu'aucune règle d'arrondi n'est nécessaire.
- `equipe-du-cabinet.md` l. 67 dit que la lettre fixe ses honoraires « en montants hors taxe », avec le taux horaire du temps passé.

### N1 · Transmission d'un cabinet hors du verrou — corrigé

La l. 103 sépare deux choses :

- « Dans une entreprise, elle attend que toutes les caisses personnelles du propriétaire soient fermées », la phrase de l'éditeur gardée ;
- « Dans toute société, cabinet compris », ce qui vaut pour tous : vente ou facture d'office du nouveau propriétaire, journal des événements, verrou de la ligne de la société.

Le verrou vaut donc pour la facture du propriétaire d'un cabinet, qui se transmet « comme celle d'une société » (`equipe-du-cabinet.md` l. 58).

### N2 · « Vendeurs » dans un établissement d'un cabinet (`tableau-de-bord.md` l. 13) — corrigé

« par le propriétaire dans chaque établissement de sa société, hors d'un établissement d'un cabinet ».

### N3 · Fermeture d'office au transfert forcé incomplète (`administration-de-l-editeur.md` l. 51) — corrigé autrement : plus de fermeture d'office d'une caisse avec un mouvement

- Le transfert forcé reprend l'attente de la transmission. Il attend que la caisse personnelle de l'ancien propriétaire, « s'il en a une ouverte qui n'est pas vide » (au singulier), soit fermée.
- Seule une caisse avec un mouvement est attendue. Elle se ferme par l'une des trois voies déjà écrites :
  - le propriétaire, un responsable ou une personne autorisée à clôturer la journée, qui ferme la caisse d'un vendeur (`caisse-et-clotures.md` l. 39) ;
  - la clôture du jour ;
  - le minuit de l'établissement (l. 38).
  Le propriétaire absent n'est donc jamais attendu au-delà de la fin de la journée.
- Une caisse ouverte vide ne retient pas le passage de la propriété : elle se ferme d'elle-même, avec « fermée automatiquement », comme à la transmission. C'est le seul cas de fermeture nouveau, écrit dans `caisse-et-clotures.md` l. 40 et non ailleurs.
  - Cette fermeture est une écriture dans un autre établissement que celui du compte qui accepte. Elle passe par une seule fonction de la base, faite pour cela, qui ne ferme qu'une caisse sans aucun mouvement, de ce compte ou, au passage de la propriété, de l'ancien propriétaire.
  - Elle est écrite dans la liste fermée de `isolation-et-lectures.md` (l. 67, « Caisses », ligne ajoutée à la proposition), avec la lecture des caisses ouvertes du propriétaire au passage de la propriété, dont qui accepte ne lit que l'existence, sans nom d'établissement.
  - Le relevé d'une caisse vide fermée ainsi porte « fermée automatiquement », comme celle que ferme le minuit : aucun nom de qui l'a fermée n'est à inventer.
- L'inscription au journal des événements de chaque établissement (relecture 2, N2) est aussi une écriture dans chaque établissement, faite par la transmission ou le transfert pour remplacer celle de la case d'avant, qui s'inscrivait au journal des événements de l'établissement ; elle ne nomme aucun autre établissement.
- Le compte désigné lit un message qui ne nomme aucun établissement : « La caisse personnelle du propriétaire est encore ouverte : vous accepterez la propriété quand elle sera fermée, au plus tard à la fin de la journée. »
- Le verrou de B2 et l'inscription au journal des événements sont repris pour le transfert forcé. Le cahier garde la paire vente du propriétaire contre transfert forcé.
- Le choix est QW29-8 : a), appliquée, attendre une caisse avec un mouvement ; b) fermer d'office.

### N4 · Débours d'un cabinet — corrigé

- Tranché : une aide seule, sans refus. PILIQI ne peut pas vérifier le mandat ni la pièce, et la ligne n'est jamais refusée, que le client ait ou non une lettre de mission. Cela règle la fiche saisie à la main (`cabinets.md` l. 26).
- L'aide dit les conditions du BOFiP (« sous son mandat, sur une pièce à son nom ») et que, sinon, la somme est un frais, avec la TVA.
- La règle nouvelle renvoie à `prix-et-tva.md` : « (voir « Prix et TVA des ventes », « Débours ») ».
- Le mandat de débours ne s'écrit plus dans la lettre de mission (relecture 2, B2). Le choix est QW29-10 : a), appliquée, l'aide ; b) refus sans mandat, à n'ouvrir qu'après la relecture de l'art. 22.

### N5 · Marques « option recommandée » sans question — corrigé

- Chaque marque « (décision de Claude, option recommandée) » nouvelle ou déplacée a sa question :
  - caisse gardée de la transmission et caisse du transfert forcé : QW29-8 ;
  - message du refus et caisse vide : QW29-7 ;
  - aide des débours : QW29-10 ;
  - passage du HT au TTC : QW29-9.
- Ce que Claude tranche sans choix à proposer porte « (décision de Claude) » seule, selon `organisation-du-travail.md`, « Règles légales et réglementaires » et « Marques ». C'est le cas du verrou et du journal de la l. 103, et des règles tirées du BOFiP dans la ligne des débours.
- La consigne du lot veut « option recommandée » pour ce que Claude tranche ; la relecture veut une question pour chaque telle marque. Les deux sont tenues : chaque « option recommandée » a sa question.
- La marque redite de `missions-du-cabinet.md` l. 47 est ôtée : la l. 46 porte déjà « ce que tient son dossier : décision de Claude, option recommandée », rattachée à QW29-5.
- Tableau complet : `proposition.md`, « Marques et questions ».

### N6 · Décision de l'éditeur sur la facturation du cabinet non écrite comme la sienne — corrigé

- `cabinets.md` l. 24 (« Établissement et honoraires », « décision de l'éditeur, précisée par Claude ») dit maintenant : « y facture ses honoraires comme le font les experts-comptables, avec le même moteur… ». L'ajout est court (+12 caractères net avec la l. 25), parce que le fichier reste à 39 483 caractères et que W30 passe après.
- `equipe-du-cabinet.md` l. 65 : la marque de fin est bornée, « (fiche client et « Facturer » : décision de Claude, option recommandée) ». « par le propriétaire du cabinet » reste hors de la marque, comme décision de l'éditeur.

### N7 · Liste des natures incomplète (l. 29) — corrigé

« la nature (forfait, provision, temps passé, travail en plus, honoraire complémentaire lié à un résultat) ».

### N8 · Tournures ambiguës — corrigé

- `inscription-et-verification.md` l. 71 : « son propriétaire facturant d'office dans chaque établissement du cabinet, et qui facture dans ces établissements suit… ». Plus de « y » qui renverrait à la page du lien d'inscription.
- `paiements-et-avoirs.md` l. 31 : « leurs paiements étant à leur nom ».
- Convention dite une fois, à `comptes-et-equipe.md` l. 32 : « dans les règles, « un compte autorisé à vendre » (« à encaisser », « à y facturer ») le comprend toujours ».
  - Elle va à la l. 32 plutôt qu'à la l. 33, que demandait la relecture. La l. 33 ne vaut que « hors d'un établissement d'un cabinet », alors que la l. 32 définit le propriétaire de toute société, cabinet compris.

### N9 · Même ligne et même fichier que W30 — pris en compte

- `proposition.md` a une section « Ordre d'application avec W30 ». Elle liste les quatre lignes communes relevées dans le relevé de W30 : `integrations-et-paiement-en-ligne.md` l. 34, `production-comptable-du-cabinet.md` l. 28, `paiements-et-avoirs.md` l. 31 et `cabinets.md` l. 25.
- Elle liste aussi les autres lignes de W30 dans les mêmes fichiers.
- L'ordre est : appliquer W29, puis relancer le générateur de W30.
- Elle dit la mesure à faire après : `len()` en UTF-8, ou `LC_ALL=C.UTF-8 wc -m`. Il reste 517 caractères à `cabinets.md` et 389 à `lois-a-relire.md` après W29.

## Relecture 2

### B1 · `comptes-et-equipe.md` l. 93 : décision de l'éditeur remplacée — corrigé

- Même correction que la relecture 1, B3, et arbitrage 1 : la phrase est gardée mot pour mot, avec la seule clause du propriétaire, exactement comme la relecture le propose.
- QW29-6 :
  - a) la règle reste ;
  - b) un paiement noté hors des caisses, en un autre mode que les espèces, et tout paiement dans un établissement d'un cabinet, se note dans tout établissement où le compte encaisse ; le membre du cabinet sort de la phrase.
- La question dit comment « un établissement à la fois » vaut dans un cabinet sans caisse personnelle.

### B2 · Mandat de débours et ordonnance, art. 22 — corrigé

- La clause du mandat est retirée de `equipe-du-cabinet.md` l. 67 : la lettre de mission n'organise aucun paiement pour le compte du client.
- Aucune règle n'est tirée de l'art. 22 : la ligne « Débours » n'y fait qu'un renvoi vers W29-1 (« ce que l'ordonnance n° 45-2138, art. 22, permet au cabinet de payer pour son client se relit avant le lot »). Il n'est lu que dans le recueil de l'Ordre de mars 2024, et `lois-a-relire.md` l. 14 interdit d'en tirer une règle avant de le lire au Journal officiel (arbitrage 3).
- Il va dans W29-1, dans sa version d'aujourd'hui, avec ses exceptions. W29-1 porte aussi le point à trancher, marqué comme lecture d'un relecteur : « une avance du cabinet sur ses propres fonds (greffe, annonces légales) se refacture-t-elle en débours ? ».
- La ligne « Débours » n'est pas réduite : `prix-et-tva.md` l. 141 et `cabinets.md` l. 101 ne changent pas.
- La règle nouvelle du cabinet dit, depuis le BOFiP lu (§ 230), qu'une somme que le cabinet paie en son propre nom et refacture est un frais. C'est une ligne de service, à la TVA de ses honoraires, ce que demandait la relecture pour « d'ici là ».

### N1 · Verrou de la transmission — corrigé

Même correction que la relecture 1, B2. Les trois points sont réglés :

- le droit de verrouiller passe par une fonction de la base ;
- le verrou ne vaut que pour les gestes du compte du propriétaire ;
- l'ordre est dit : d'abord, avant toute autre écriture.

Le transfert forcé prend le même verrou (`administration-de-l-editeur.md` l. 51).

### N2 · Trace du journal des événements disparue — corrigé

- La transmission « s'inscrit au journal des événements de chaque établissement, avec le nom de l'ancien et du nouveau propriétaire, sans nommer aucun autre établissement » (l. 103). Le transfert forcé reprend cette inscription (l. 51).
- La règle vaut dans toute société, cabinet compris, comme la case d'avant, qui s'inscrivait aussi dans un établissement d'un cabinet.

### N3 · Caisse ouverte sans mouvement, et refus sans message — corrigé

- `caisse-et-clotures.md` l. 40 : le bouton grisé ne change pas. Une caisse ouverte vide ne retient plus rien :
  - ni l'ouverture de la caisse de son compte ou un encaissement dans un autre établissement ;
  - ni le passage de la propriété.
- Elle se ferme alors d'elle-même, dans la même transaction, avec « fermée automatiquement » sur son relevé. La fermeture passe par une fonction de la base faite pour cela, qui ne ferme qu'une caisse de ce compte sans aucun mouvement.
- `caisse-et-clotures.md` l. 18 : le message du refus est écrit, pour le propriétaire comme pour tout compte autorisé à vendre dans plusieurs établissements. C'est celui du code existant, « Fermez d'abord votre caisse de [établissement] : vous n'encaissez que dans un établissement à la fois. ».
  - Il ne nomme que l'établissement de la caisse ouverte du compte lui-même. Cette lecture est permise (`isolation-et-lectures.md` l. 67, « Caisses »), et le compte voit cet établissement.
- Choix : QW29-7 (b : bouton actif sur une caisse vide et message sans nom d'établissement).
- La fermeture d'une caisse vide dans un autre établissement est une écriture hors de l'établissement courant : elle est écrite dans `isolation-et-lectures.md` l. 67 (« Caisses »), qui ne permettait que la lecture, par la seule fonction de la base faite pour cela (protocole de rigueur, point 2).
- L'écran du refus est ajouté à la liste des écrans à dessiner.

### N4 · Association de gestion et de comptabilité : une faculté — corrigé par retrait

La phrase est retirée de la l. 29 (relecture 1, B1). W29-1 note l'art. 153 comme « une faculté », pour que le lot ne l'exige jamais.

### N5 · Art. 20 et suspension — corrigé par retrait

- La citation de l'art. 20 est retirée de la l. 29 (relecture 1, B1).
- W29-1 vise « titre et mention du tableau d'un cabinet radié ou suspendu, et facture de son travail d'avant » : la suspension y est.
- « Avant la vérification » reste la règle actuelle, sous la marque de la ligne, et c'est QW29-4.

### N6 · Art. 151-2 cité pour une phrase qu'il ne dit pas (`missions-du-cabinet.md` l. 47) — corrigé

- La fin de la ligne dit : « ces travaux se font hors de PILIQI, la télétransmission comme tiers de confiance demandant dans la lettre du foyer les clauses que fixe le décret n° 2012-432, art. 151-2 ». L'art. 151-2 n'est rattaché qu'à la télétransmission comme tiers de confiance.
- Le texte que proposait la relecture n'est pas repris mot pour mot. Il tirait de l'art. 151-2, lu seulement dans le recueil de l'Ordre, un contenu nouveau : l'autorisation du client, son engagement de remettre les justificatifs et le CGI, art. 170 ter, non lu.
- La ligne garde donc le seul renvoi qu'elle avait déjà à cet article, et W29-1 fait relire l'art. 151-2 (« lettre du tiers de confiance »).

### N7 · Foyer fiscal : informations et rétractation d'un consommateur — corrigé en partie, le reste expliqué

- Écrit dans `equipe-du-cabinet.md` l. 67 (« Lettre de mission », déjà marquée « décision de Claude »), pour une lettre signée à distance ou hors du cabinet avec un client particulier :
  - le droit de rétractation de quatorze jours à compter du lendemain de la signature ;
  - la demande expresse du client, sur papier ou sur un support durable, de commencer la mission avant la fin du délai ;
  - sans cette demande, le client qui se rétracte ne doit rien pour ce qui a été fait.
  - Source : code de la consommation, L. 221-18 à L. 221-28, lu sur service-public.gouv.fr, F10485, page de l'État vérifiée le 01/01/2026.
- Non écrit : le contenu de R. 111-2 (numéro de TVA, assureur ou garant, ses coordonnées, couverture géographique).
  - Ni Légifrance (403, essayé de nouveau) ni une recherche limitée aux sites de l'État n'ont donné plus qu'un extrait.
  - `lois-a-relire.md` l. 14 : « Jamais une règle écrite depuis […] l'extrait d'un moteur de recherche ». Cette règle prime sur « chaque point reçoit une décision de Claude ».
  - La décision de Claude est donc la relecture avant le lot : R. 111-2 reste dans W29-1, qui vise « « Lettre de mission » (informations à donner à un client particulier avant le contrat) », point en attente que ce lot n'écrit pas, et non la rétractation, que ce lot écrit (`lois-a-relire.md` l. 14 : la règle visée ne change pas d'ici là). Le lot de la lettre de mission le lit et soumet le cas à l'éditeur s'il s'ajoute (`lois-a-relire.md` l. 12).

### N8 · Débours : conditions du BOFiP — corrigé

- La règle reprend les conditions du § 220 : « sous son mandat », « sur une pièce du tiers au nom du client », « dont le cabinet lui rend compte au centime près ».
- Elle ajoute le compte de passage (§ 200), que tient déjà `comptabilite.md` l. 68 (`4671`), par un renvoi à « Comptabilité de la société », « Comptes de PILIQI ».
- L'aide dit : « sur une pièce à son nom ».
- Le mandat n'est plus exigé dans la lettre. Le mandat tacite vraisemblable du § 220 reste donc possible, et rien de plus strict que la source n'est présenté comme la doctrine.
- La marque distingue la source et le choix : « (décision de Claude ; aide sans refus : décision de Claude, option recommandée) ».

### N9 · QW29-5 b : facturer à la société la mission du dirigeant — corrigé

L'option b est retirée et remplacée par « le dossier du foyer n'a ni lettre ni honoraires dans PILIQI ». Une note dit pourquoi la facture à la société n'est pas proposée : elle va à qui signe la lettre, et une prise en charge par la société se décide hors de PILIQI.

### N10 · Forfait facturé en début de période : sources — corrigé

- La l. 28 cite les sources des factures répétées, par renvoi : « Documents de vente », « Factures répétées » (CGI, art. 289, I, 3 ; BOI-TVA-DECLA-30-20-10-40, § 10 et 70).
- La mensualité imprime sa période « du … au … » (CGI, ann. II, art. 242 nonies A).
- Sous l'option pour les débits, sa TVA est exigible au mois de sa facture, par renvoi à « TVA exigible et régimes de TVA » : `tva-exigible-et-regimes.md` l. 19 le dit déjà pour toute prestation de services.

### N11 · Décret n° 2025-506 non confirmé — corrigé

W29-1 écrit « les décrets n° 2025-483 et n° 2025-506 (ce dernier non lu, à confirmer) » et ajoute l'ordonnance, art. 22, avec le point des avances. W28-1, déjà dans les règles, cite le même numéro sans réserve. Il n'est pas changé ici, hors du lot, mais le lot qui relira W28-1 le confirmera par la même occasion.

### N12 · `CLAUDE.md` l. 107 : « sans caisse » — corrigé

« (dans un cabinet, il y facture, sans caisse personnelle, son registre sécurisé et ses clôtures restant) ».

### Hors du lot, signalé par la relecture 2

L'étude `usages-facturation-cabinets.md` date à tort le passage de la TVA au CIBS. L'écart est noté dans `proposition.md`, « Écarts trouvés et laissés » : aucune ligne de la proposition ne cite le CIBS.

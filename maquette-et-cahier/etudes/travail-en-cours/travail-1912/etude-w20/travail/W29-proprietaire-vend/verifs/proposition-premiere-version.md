# W29 · Le propriétaire vend par défaut : nouveau texte des règles

Décision de l'éditeur (22/12), mot pour mot : « Nouveaux noms : « Je facture moi-même ici », ca il faut enlever car c est n importe quoi meme pour les autres societes, donc tu enleve pour tout le monde, donc le proprietaire doit pouvoir vendre par defaut et apres lui coche les autorisation pour les autres membres. et un cabinet doit facturer selon comme font tout expert comptable. »

Proposition lue au commit `3ca2e9b3` ; chaque « avant » de `proposition.json` est la ligne lue mot pour mot, chaque « après » la ligne entière, au même numéro. Rien n'est appliqué : Claude applique.

## En bref

- **33 lignes remplacées** et **2 lignes ajoutées à la fin** de leur fichier, dans 19 fichiers : `CLAUDE.md`, `comptes-et-equipe.md`, `caisse-et-clotures.md`, `achats-et-stock.md`, `prix-et-tva.md`, `paiements-et-avoirs.md`, `integrations-et-paiement-en-ligne.md`, `societe-et-etablissements.md`, `tableau-de-bord.md`, `demonstration.md`, `emails-audit-fichiers.md`, `inscription-et-verification.md`, `administration-de-l-editeur.md`, `cabinets.md`, `equipe-du-cabinet.md`, `production-comptable-du-cabinet.md`, `missions-du-cabinet.md`, `lois-a-relire.md`, `.claude/feuille-de-route.md`.
- Plus aucune « moi-même ici » dans les règles, `CLAUDE.md` et la feuille de route (contrôlé sur la copie en mémoire) ; les autres tournures relues (« s'il y vend », « ne vend que », « ne vend pas », « sans vendre », « Votre vente », « Votre facturation », « étape de vente »…) ne restent que pour un administrateur ou dans le texte nouveau.
- Aucune ligne ajoutée ni retirée au milieu d'un fichier ; indentation et puce gardées ; chaque fichier de règles sous 40 000 caractères (`cabinets.md` passe de 39 471 à 39 445 ; `lois-a-relire.md` passe de 38 108 à 38 949).
- Hors de ce lot (W30) : aucun prix, ni l'abonnement du cabinet, ni « Paiement par lien » ni ses frais ; dans `integrations-et-paiement-en-ligne.md` l. 34, seule la clause du propriétaire change (contrôlé : le reste de la ligne est identique).
- `.claude/feuille-de-route.md` (l. 15 et 16) n'est pas dans `.claude/rules/` : ses deux lignes sont dans le JSON parce qu'elles décrivent un propriétaire « qui supervise sans vendre » et une campagne de tests avec un propriétaire « qui ne vend pas ». Les deux étapes ne sont pas cochées (« [ ] ») : les changer ne marque rien de fait. À écarter si Claude ne veut toucher que les règles.
- Ordre des ajouts « fin » : chacun s'ajoute à la fin de son fichier, dans l'ordre du JSON (un seul par fichier).
- Marques : une décision de l'éditeur sans marque ; ce que Claude tranche porte sa marque à la fin de la ligne, bornée à ce qu'elle vise quand la ligne mêle les deux (« (« Facturer » : décision de Claude, option recommandée) », « (caisse gardée et verrous : … ) »), comme le font déjà les règles ; une ligne déjà marquée en tête (« Honoraires du cabinet (décision de Claude, option recommandée) : ») n'en reçoit pas d'autre.
- À voir de près : `comptes-et-equipe.md` l. 93 restreint une phrase de l'éditeur, sans marque (« n'encaisse que dans un établissement à la fois »), à la caisse personnelle et aux espèces, un virement ou un chèque noté depuis une fiche se notant dans tout établissement où le compte encaisse (« Hors des caisses », caisse-et-clotures l. 119) ; la restriction porte sa marque bornée « (paiements hors des caisses : décision de Claude, option recommandée) ». Sans elle, le propriétaire qui vend partout ne pourrait noter un virement d'un autre établissement qu'après avoir fermé sa caisse.
- Outil : `proposition-outils/generer.py` relit chaque ligne et refait les contrôles ; à relancer juste avant d'appliquer, d'autres lots changeant les mêmes fichiers.

## Sens retenu, conséquence par conséquence

| Conséquence | Ce qui est retenu | Où |
|---|---|---|
| Vente du propriétaire | D'office, sans case ni geste, dans chaque établissement : ticket, facture, encaissement, bon d'avoir, vente sans stock, remises et prix d'un service, lien de paiement, facture rectificative | comptes-et-equipe 32, 33, 35, 54 ; achats-et-stock 68 ; prix-et-tva 69 ; paiements-et-avoirs 31 ; integrations 34 ; societe-et-etablissements 103 |
| Cabinet | Le propriétaire a d'office « Facturer » (créer et émettre une facture, enregistrer un encaissement, sans ticket, bon d'avoir, vente sans stock ni caisse personnelle) ; les membres l'ont quand il la leur coche | comptes-et-equipe 34 ; cabinets 25 ; equipe-du-cabinet 15, 65 |
| Autorisations des autres | Le propriétaire coche celles des autres comptes ; rien ne change aux délégations (responsable pour ses vendeurs et observateurs, administrateur autorisé) : voir Q1 | comptes-et-equipe 32, 54 |
| Caisse personnelle | Une dans chaque établissement d'une entreprise, ouverte dans un seul à la fois ; « une caisse à la fois » vise la caisse (ventes à la caisse, espèces), pas un virement ou un chèque noté depuis une fiche (« Hors des caisses ») ; aucune clôture ni aucun ticket Z n'est propre à une caisse personnelle ; « Fermer ma caisse » grisé là où il n'a rien vendu (règle existante) | caisse-et-clotures 18 ; comptes-et-equipe 93 |
| « À faire » et « Vendeurs » | Comme un responsable : ses propres ventes et encaissements « À faire », ceux de l'équipe « À surveiller » ; ses ventes comptent dans « Vendeurs » comme celles de tout vendeur | tableau-de-bord 13, 33 |
| Garde de la base | Le propriétaire vend tant qu'il l'est ; un ancien propriétaire n'a la vente que cochée | comptes-et-equipe 92 |
| Transmission | Plus de décochage : le nouveau propriétaire vend d'office et garde la caisse qu'il avait ouverte ; l'attente des caisses fermées reste pour une entreprise, sans objet dans un cabinet ; vente et transmission se sérialisent (verrou de la ligne de la société), testées en `concurrence` ; l'ancien propriétaire d'un cabinet perd « Facturer » | comptes-et-equipe 103, 107 ; equipe-du-cabinet 58 |
| Transfert forcé | Les caisses encore ouvertes de l'ancien propriétaire se ferment d'office (« fermée automatiquement »), le transfert ne pouvant attendre un propriétaire absent | administration-de-l-editeur 51 |
| Inscription et établissements | Plus d'étape « Votre vente » (entreprise) ni « Votre facturation » (cabinet) sur la page du lien d'inscription ; la case n'est plus une modification d'un établissement ; la création garde son mot de passe (societe-et-etablissements l. 45, inchangée) | inscription-et-verification 71 ; societe-et-etablissements 21 |
| Journal d'audit | Le geste de la case disparaît ; les entrées déjà écrites restent (ajout seul) | emails-audit-fichiers 38 |
| Démonstration | Chaque propriétaire vend (facture, dans un cabinet) | demonstration 26 (l. 25, « une personne seule qui vend elle-même », reste juste) |
| Compte des comptes | Inchangé : le compte du propriétaire ne compte jamais (abonnements-formules l. 37), la caisse personnelle de chaque vendeur est au forfait (l. 20) | aucune ligne |
| Facturer comme les experts-comptables | Mensualités au montant et à la date fixés par la lettre, sans partage par PILIQI ; mandat de débours explicite et préalable ; frais refacturés avec TVA ; mentions après une radiation, d'une association de gestion et de comptabilité, désignation de chaque ligne ; lettre et honoraires du foyer fiscal ; provisions déjà réglées (documents-de-vente 109, paiements-et-avoirs 48) | equipe-du-cabinet 67 ; production-comptable-du-cabinet 28, 29, fin ; missions-du-cabinet 47 ; lois-a-relire fin |

## Les lignes, une par une

### `CLAUDE.md` · ligne 107

Raison : Rappel qui vaut partout : la case disparaît ; le propriétaire vend d'office et coche les autorisations des autres (décision de l'éditeur).

Avant :

> - Le propriétaire ne vend que dans les établissements où il a coché « Je vends moi-même ici » (« Je facture moi-même ici » dans un cabinet) (`comptes-et-equipe.md`, `cabinets.md`).

Après :

> - Le propriétaire vend, facture et encaisse d'office dans chaque établissement de sa société, sans rien cocher (dans un cabinet, il y facture, sans caisse), et coche les autorisations des autres comptes (`comptes-et-equipe.md`, `cabinets.md`).

### `.claude/rules/comptes-et-equipe.md` · ligne 32

Raison : Définition du propriétaire : la vente rejoint « tous les droits » ; il coche les autorisations des autres (décision de l'éditeur).

Avant :

> - Propriétaire : une société a un seul propriétaire, même quand elle a plusieurs associés ou cogérants, les autres étant administrateurs ; il supervise et contrôle la société et chacun de ses établissements ; il y a tous les droits sans qu'aucune autorisation ne lui soit demandée, et ne vend que dans les établissements où il a coché « Je vends moi-même ici ».

Après :

> - Propriétaire : une société a un seul propriétaire, même quand elle a plusieurs associés ou cogérants, les autres étant administrateurs ; il supervise et contrôle la société et chacun de ses établissements ; il y a tous les droits sans qu'aucune autorisation ne lui soit demandée, vente comprise, et coche celles des autres comptes.

### `.claude/rules/comptes-et-equipe.md` · ligne 33

Raison : La case, son geste, son mot de passe redemandé, ses trois écrans, son décochage et ses deux journaux disparaissent ; ce qu'elle donnait (autorisations de vente, caisse personnelle, ventes à son nom, « Vendeurs ») devient d'office dans chaque établissement d'une entreprise (décision de l'éditeur).

Avant :

> - « Je vends moi-même ici » : il la coche seul, en redonnant son mot de passe, pour chaque établissement qu'il gère sur la page du lien d'inscription, à la création d'un établissement ou dans « Équipe de l'établissement », et la décoche quand sa caisse personnelle, s'il en a une, y est fermée ; chaque geste s'inscrit au journal d'audit et au journal des événements de l'établissement. Cochée, elle lui donne dans cet établissement les autorisations de vente (créer et émettre un ticket ou une facture, enregistrer un encaissement, utiliser un bon d'avoir, vendre sans stock) et une caisse personnelle ; ses ventes sont à son nom, comme celles de tout vendeur, et comptent au tableau de bord « Vendeurs », hors d'un établissement d'un cabinet. Dans un établissement d'un cabinet d'expertise comptable, elle se dit « Je facture moi-même ici » et lui donne l'autorisation « Facturer » (créer et émettre une facture, enregistrer un encaissement), sans ticket, bon d'avoir, vente sans stock ni caisse personnelle (voir « Cabinets d'expertise comptable », « Ce que voit un cabinet ») (décision de Claude, option recommandée).

Après :

> - Vente : dans chaque établissement de sa société, hors d'un établissement d'un cabinet, il a d'office, sans case ni geste, les autorisations de vente (créer et émettre un ticket ou une facture, enregistrer un encaissement, utiliser un bon d'avoir, vendre sans stock) et une caisse personnelle, comme celle de tout vendeur ; ses ventes et ses encaissements sont à son nom et comptent au tableau de bord « Vendeurs ».

### `.claude/rules/comptes-et-equipe.md` · ligne 34

Raison : L'ancienne ligne (le propriétaire qui ne vend pas) n'a plus lieu d'être ; sa place reçoit la règle du cabinet, avec la définition de « Facturer », qui n'était écrite que dans la ligne de la case et doit survivre (décision de l'éditeur ; le nom et le contenu de « Facturer » restent une décision de Claude).

Avant :

> - Dans un établissement où elle n'est pas cochée, il n'y crée ni n'y émet aucun ticket ni aucune facture, n'y enregistre aucun encaissement, n'y utilise aucun bon d'avoir, n'y ouvre pas la caisse et n'y a pas de caisse personnelle.

Après :

> - Dans un établissement d'un cabinet d'expertise comptable, il a d'office l'autorisation « Facturer » (créer et émettre une facture, enregistrer un encaissement), sans ticket, bon d'avoir, vente sans stock ni caisse personnelle (voir « Cabinets d'expertise comptable », « Ce que voit un cabinet ») (« Facturer » : décision de Claude, option recommandée).

### `.claude/rules/comptes-et-equipe.md` · ligne 35

Raison : « s'il y vend » supposait un propriétaire qui peut ne pas vendre.

Avant :

> - Il contre-passe un paiement saisi par erreur, le bon paiement étant enregistré, comme tout encaissement, par un compte autorisé à vendre dans cet établissement, lui-même s'il y vend ; il envoie et relance un document émis, clôture la journée et ferme la caisse d'un vendeur, hors d'un établissement d'un cabinet, qui n'a ni caisse ni bouton de clôture (voir « Caisse et clôtures ») ; il fait les avoirs et les devis ; il note les preuves d'exonération et les bordereaux de détaxe.

Après :

> - Il contre-passe un paiement saisi par erreur, le bon paiement étant enregistré, comme tout encaissement, par lui-même ou par un compte autorisé à vendre dans cet établissement ; il envoie et relance un document émis, clôture la journée et ferme la caisse d'un vendeur, hors d'un établissement d'un cabinet, qui n'a ni caisse ni bouton de clôture (voir « Caisse et clôtures ») ; il fait les avoirs et les devis ; il note les preuves d'exonération et les bordereaux de détaxe.

### `.claude/rules/comptes-et-equipe.md` · ligne 54

Raison : Seule la réserve de la case s'efface ; il coche toujours toutes les autorisations des autres (décision de l'éditeur).

Avant :

> - Le propriétaire coche toutes les autorisations, y compris celles de vente, qu'il n'exerce lui-même que là où il a coché « Je vends moi-même ici », hors les graphiques du tableau de bord, qui ne se cochent jamais à un vendeur ni à un observateur (la base le refuse) ; un responsable ne coche jamais au-delà des siennes.

Après :

> - Le propriétaire coche toutes les autorisations, y compris celles de vente, qu'il a lui-même d'office, hors les graphiques du tableau de bord, qui ne se cochent jamais à un vendeur ni à un observateur (la base le refuse) ; un responsable ne coche jamais au-delà des siennes.

### `.claude/rules/comptes-et-equipe.md` · ligne 92

Raison : La garde de la base ne lit plus une case : le propriétaire vend tant qu'il l'est ; l'ancien propriétaire, devenu administrateur, n'a la vente que cochée (comptes-et-equipe.md, l. 38).

Avant :

> - Ventes : chaque vente enregistre l'établissement où elle est faite, avec son SIRET, et le compte qui l'a faite, autorisé à vendre dans cet établissement à ce moment, avec le nom de la personne : le propriétaire seulement dans un établissement où « Je vends moi-même ici » était cochée au moment de la vente, jamais un expert-comptable de la société ni, dans un établissement d'un client, un compte d'un cabinet ; la base refuse toute autre vente et tout autre encaissement en leur nom.

Après :

> - Ventes : chaque vente enregistre l'établissement où elle est faite, avec son SIRET, et le compte qui l'a faite, autorisé à vendre dans cet établissement à ce moment, avec le nom de la personne : le propriétaire dans chaque établissement de sa société tant qu'il en est le propriétaire, jamais un expert-comptable de la société ni, dans un établissement d'un client, un compte d'un cabinet ; la base refuse toute autre vente et tout autre encaissement en leur nom, comme au nom d'un ancien propriétaire à qui la vente n'est pas cochée.

### `.claude/rules/comptes-et-equipe.md` · ligne 93

Raison : Tout propriétaire d'une entreprise de plusieurs établissements entre dans « une caisse à la fois » ; la règle vise la caisse personnelle (ventes à la caisse et espèces), pas un virement ou un chèque noté depuis une fiche, qui va « Hors des caisses » (caisse-et-clotures.md, l. 119) ; le membre du cabinet, qui n'a pas de caisse personnelle (cabinets.md, l. 100), sort de la phrase.

Avant :

> - Caisse : un compte autorisé à vendre n'encaisse que dans un établissement à la fois ; un administrateur ou un membre du cabinet autorisé à vendre dans plusieurs établissements, comme le propriétaire qui vend lui-même dans plusieurs, ferme sa caisse d'un établissement avant d'encaisser dans un autre ; une personne qui a un compte dans deux établissements peut avoir une caisse ouverte avec chacun.

Après :

> - Caisse : un compte autorisé à vendre n'a sa caisse personnelle ouverte que dans un établissement à la fois ; le propriétaire, qui vend dans chaque établissement, et un administrateur autorisé à vendre dans plusieurs ferment leur caisse d'un établissement avant d'en ouvrir une dans un autre ; un paiement noté hors des caisses en un autre mode que les espèces se note dans tout établissement où le compte encaisse (voir « Caisse et clôtures ») ; un établissement d'un cabinet n'a pas de caisse personnelle ; une personne qui a un compte dans deux établissements peut avoir une caisse ouverte avec chacun (paiements hors des caisses : décision de Claude, option recommandée).

### `.claude/rules/comptes-et-equipe.md` · ligne 103

Raison : Plus de décochage ni de case à recocher : le nouveau propriétaire vend d'office ; l'attente des caisses fermées reste pour une entreprise, sans objet dans un cabinet ; la vente et la transmission se sérialisent pour qu'aucune vente de l'ancien propriétaire ne passe après le passage de la propriété.

Avant :

> - Elle attend que toutes les caisses personnelles du propriétaire soient fermées ; quand elle passe, chaque « Je vends moi-même ici » (« Je facture moi-même ici » dans un cabinet) se décoche, le nouveau propriétaire la cochant lui-même là où il vend ou facture.

Après :

> - Dans une entreprise, elle attend que toutes les caisses personnelles du propriétaire soient fermées ; quand elle passe, le nouveau propriétaire vend d'office dans chaque établissement, ou y facture dans un cabinet, sans rien cocher, et garde la caisse qu'il avait déjà ouverte ; la transmission verrouille la ligne de la société avant de relire ces caisses, et toute vente, tout encaissement et toute ouverture de caisse relisent le propriétaire sous un verrou partagé de cette ligne, si bien qu'aucune vente de l'ancien propriétaire ne passe après elle, chaque paire avec son test du groupe `concurrence` (caisse gardée et verrous : décision de Claude, option recommandée).

### `.claude/rules/comptes-et-equipe.md` · ligne 107

Raison : Dans un cabinet, l'autorisation de vente s'appelle « Facturer » ; l'ancien propriétaire la perd et le nouveau la lui coche s'il le veut.

Avant :

> - L'ancien propriétaire devient administrateur, avec toutes les autorisations d'établissement sauf celles de vente et toutes celles de la société (dans un cabinet, membre du cabinet, qui garde ses rôles, reçoit la consultation de chaque dossier où il n'en a aucun et, dans les établissements du cabinet, toutes les autorisations d'établissement sauf celles de vente), garde son identifiant et ne se connecte plus qu'avec lui.

Après :

> - L'ancien propriétaire devient administrateur, avec toutes les autorisations d'établissement sauf celles de vente et toutes celles de la société (dans un cabinet, membre du cabinet, qui garde ses rôles, reçoit la consultation de chaque dossier où il n'en a aucun et, dans les établissements du cabinet, toutes les autorisations d'établissement sauf « Facturer »), garde son identifiant et ne se connecte plus qu'avec lui.

### `.claude/rules/caisse-et-clotures.md` · ligne 18

Raison : La caisse personnelle du propriétaire ne naît plus de la case ; aucune clôture ni aucun ticket Z n'est propre à une caisse personnelle (l. 16, 17, 38, 48 inchangées).

Avant :

> - Le propriétaire qui a coché « Je vends moi-même ici » dans un établissement, hors d'un établissement d'un cabinet, y a une caisse personnelle à son nom, ouverte dans un seul établissement à la fois, comme un administrateur autorisé à vendre ; ses ventes et ses encaissements sont à son nom (voir « Comptes et équipe »).

Après :

> - Le propriétaire a, dans chaque établissement de sa société, hors d'un établissement d'un cabinet, une caisse personnelle à son nom, ouverte dans un seul établissement à la fois, comme un administrateur autorisé à vendre ; ses ventes et ses encaissements sont à son nom (voir « Comptes et équipe »).

### `.claude/rules/achats-et-stock.md` · ligne 68

Raison : « Vendre sans stock » : le propriétaire l'a d'office partout, comme les responsables.

Avant :

> - les responsables de l'établissement le sont toujours ; le propriétaire l'est dans un établissement où il a coché « Je vends moi-même ici », jamais ailleurs ; pour les autres, cette autorisation n'est jamais précochée, et un cabinet lié ne l'a jamais ;

Après :

> - les responsables de l'établissement et le propriétaire le sont toujours ; pour les autres, cette autorisation n'est jamais précochée, et un cabinet lié ne l'a jamais ;

### `.claude/rules/prix-et-tva.md` · ligne 69

Raison : Remises et prix d'un service : la réserve de la case s'efface.

Avant :

> - Les responsables de l'établissement et le propriétaire l'ont toujours (le propriétaire, sur une ligne de ticket ou de facture, seulement dans un établissement où il a coché « Je vends moi-même ici »).

Après :

> - Les responsables de l'établissement et le propriétaire l'ont toujours.

### `.claude/rules/paiements-et-avoirs.md` · ligne 31

Raison : Qui encaisse : le propriétaire encaisse dans chaque établissement ; l'exception du paiement en ligne, sans vendeur, reste.

Avant :

> - Un compte autorisé à vendre dans l'établissement, le propriétaire seulement dans un établissement où il a coché « Je vends moi-même ici », ses paiements étant alors à son nom, comme ceux de tout vendeur ; ailleurs, il n'encaisse pas (voir « Comptes et équipe »). Seule exception : un paiement en ligne, et la contre-passation que PILIQI en fait quand le prestataire retire la somme, s'enregistrent au nom de l'établissement, sans vendeur (voir « Paiement en ligne » ; contre-passation : décision de Claude).

Après :

> - Un compte autorisé à vendre dans l'établissement et le propriétaire dans chaque établissement de sa société, ses paiements étant à son nom, comme ceux de tout vendeur (voir « Comptes et équipe »). Seule exception : un paiement en ligne, et la contre-passation que PILIQI en fait quand le prestataire retire la somme, s'enregistrent au nom de l'établissement, sans vendeur (voir « Paiement en ligne » ; contre-passation : décision de Claude).

### `.claude/rules/integrations-et-paiement-en-ligne.md` · ligne 34

Raison : Seule la clause du propriétaire change (le reste de la ligne relève du lot W30) : il crée et retire le lien de paiement dans chaque établissement.

Avant :

> - Le créent et le retirent les comptes autorisés à encaisser dans l'établissement, le propriétaire seulement là où il a coché « Je vends moi-même ici » ; il part avec l'e-mail de la facture ou de sa relance, par qui peut l'envoyer, case « Joindre le lien de paiement en ligne » cochée par défaut ; s'il n'y en a pas, il se crée avec l'envoi, sous le jeton de l'envoi, pour qui peut le créer ; il se copie (décision de Claude, option recommandée). Dans la fenêtre du paiement d'une facture (« Nouveau paiement »), le mode « Paiement en ligne », offert à qui peut créer le lien, ouvre la fenêtre du lien, la même que « Lien de paiement » de la facture : elle montre le restant dû, le lien et son QR code, fait par PILIQI sans aucun service extérieur, que le client scanne sur place avec l'appareil photo de son téléphone pour arriver sur la page du lien, avec « Copier le lien » et « Envoyer par e-mail », qui envoie au client le lien et son QR code ; rien ne s'enregistre avant la confirmation de Stripe. L'e-mail, « Payer la facture [numéro] en ligne », part à l'adresse du client de la facture, modifiable, avec le lien et son QR code en image jointe, sous le jeton de l'envoi, se garde dans les envois de la facture et compte dans les plafonds ; il ne joint le PDF de la facture, et ne compte alors comme son envoi, que si elle n'est encore partie au client ni par e-mail ni par la plateforme agréée et que le client n'a pas demandé ses factures sur papier, car la facture se remet dès la vente, jamais après le paiement (code de commerce, L. 441-9, I), et, pour un service de 25,00 € TTC ou plus à un particulier, avant le paiement (arrêté n° 83-50/A du 03/10/1983) ; sans PDF, c'est un envoi de nature `lien_paiement`. Dès que Stripe confirme le paiement d'un lien parti par e-mail, PILIQI envoie de lui-même, à la dernière adresse où ce lien est parti, « Paiement reçu : facture [numéro] », avec le reçu de ce paiement en PDF, au nom de l'établissement, sans membre, sous le jeton du paiement, gardé dans les envois de la facture comme l'envoi d'un document et compté dans le plafond de l'établissement ; un lien payé sur place, sans e-mail, n'envoie rien de lui-même (décision de Claude). Le lien paie toujours tout le restant dû, sans montant saisi, et « Paiement en ligne » se choisit seul : une part d'un autre mode s'enregistre avant ou après, le lien proposant ce qui reste (décision de Claude, option recommandée). Ouverte, la fenêtre suit le paiement : « En attente du paiement », puis « Payé le JJ/MM à HH:MM » dès que Stripe le confirme, en relisant l'état du lien toutes les cinq secondes, au plus quinze minutes. Sans « Paiement par lien », le mode ne se montre pas ; avec elle et sans compte connecté, il se montre grisé : « Le paiement en ligne demande un compte Stripe connecté : le propriétaire le connecte dans « Intégrations ». ».

Après :

> - Le créent et le retirent les comptes autorisés à encaisser dans l'établissement, le propriétaire dans chaque établissement ; il part avec l'e-mail de la facture ou de sa relance, par qui peut l'envoyer, case « Joindre le lien de paiement en ligne » cochée par défaut ; s'il n'y en a pas, il se crée avec l'envoi, sous le jeton de l'envoi, pour qui peut le créer ; il se copie (décision de Claude, option recommandée). Dans la fenêtre du paiement d'une facture (« Nouveau paiement »), le mode « Paiement en ligne », offert à qui peut créer le lien, ouvre la fenêtre du lien, la même que « Lien de paiement » de la facture : elle montre le restant dû, le lien et son QR code, fait par PILIQI sans aucun service extérieur, que le client scanne sur place avec l'appareil photo de son téléphone pour arriver sur la page du lien, avec « Copier le lien » et « Envoyer par e-mail », qui envoie au client le lien et son QR code ; rien ne s'enregistre avant la confirmation de Stripe. L'e-mail, « Payer la facture [numéro] en ligne », part à l'adresse du client de la facture, modifiable, avec le lien et son QR code en image jointe, sous le jeton de l'envoi, se garde dans les envois de la facture et compte dans les plafonds ; il ne joint le PDF de la facture, et ne compte alors comme son envoi, que si elle n'est encore partie au client ni par e-mail ni par la plateforme agréée et que le client n'a pas demandé ses factures sur papier, car la facture se remet dès la vente, jamais après le paiement (code de commerce, L. 441-9, I), et, pour un service de 25,00 € TTC ou plus à un particulier, avant le paiement (arrêté n° 83-50/A du 03/10/1983) ; sans PDF, c'est un envoi de nature `lien_paiement`. Dès que Stripe confirme le paiement d'un lien parti par e-mail, PILIQI envoie de lui-même, à la dernière adresse où ce lien est parti, « Paiement reçu : facture [numéro] », avec le reçu de ce paiement en PDF, au nom de l'établissement, sans membre, sous le jeton du paiement, gardé dans les envois de la facture comme l'envoi d'un document et compté dans le plafond de l'établissement ; un lien payé sur place, sans e-mail, n'envoie rien de lui-même (décision de Claude). Le lien paie toujours tout le restant dû, sans montant saisi, et « Paiement en ligne » se choisit seul : une part d'un autre mode s'enregistre avant ou après, le lien proposant ce qui reste (décision de Claude, option recommandée). Ouverte, la fenêtre suit le paiement : « En attente du paiement », puis « Payé le JJ/MM à HH:MM » dès que Stripe le confirme, en relisant l'état du lien toutes les cinq secondes, au plus quinze minutes. Sans « Paiement par lien », le mode ne se montre pas ; avec elle et sans compte connecté, il se montre grisé : « Le paiement en ligne demande un compte Stripe connecté : le propriétaire le connecte dans « Intégrations ». ».

### `.claude/rules/societe-et-etablissements.md` · ligne 21

Raison : La case n'est plus une modification d'un établissement.

Avant :

> - Dans une société suspendue, résiliée ou révoquée, fermer un établissement reste permis (son statut survit, comme ses clôtures) ; en créer, en rouvrir ou en modifier un (paramètres, activités, « Je vends moi-même ici ») est refusé.

Après :

> - Dans une société suspendue, résiliée ou révoquée, fermer un établissement reste permis (son statut survit, comme ses clôtures) ; en créer, en rouvrir ou en modifier un (paramètres, activités) est refusé.

### `.claude/rules/societe-et-etablissements.md` · ligne 103

Raison : Facture rectificative après correction du SIREN : le propriétaire l'émet dans tout établissement.

Avant :

> - La facture rectificative, émise par un compte autorisé à vendre dans l'établissement (le propriétaire seulement s'il y a coché « Je vends moi-même ici »), porte le nouveau SIREN ; le crédit de l'avoir est réservé à la facture qu'il régularise, puis à sa rectificative, qui ne s'émet qu'après lui, le reçoit dans la transaction signée de son émission et imprime la date de la livraison ou de la prestation d'origine.

Après :

> - La facture rectificative, émise par le propriétaire ou par un compte autorisé à vendre dans l'établissement, porte le nouveau SIREN ; le crédit de l'avoir est réservé à la facture qu'il régularise, puis à sa rectificative, qui ne s'émet qu'après lui, le reçoit dans la transaction signée de son émission et imprime la date de la livraison ou de la prestation d'origine.

### `.claude/rules/tableau-de-bord.md` · ligne 13

Raison : « Vendeurs » : le propriétaire vend dans chaque établissement ; ses ventes comptent comme celles de tout vendeur (il n'y paraît que là où il a vendu, comme tout vendeur).

Avant :

> - Vendeurs : les ventes sont faites par les responsables et les vendeurs, par un administrateur ou un observateur seulement si on lui a coché les autorisations de vente, et par le propriétaire seulement dans les établissements où il a coché « Je vends moi-même ici », ses ventes y comptant comme celles de tout vendeur.

Après :

> - Vendeurs : les ventes sont faites par les responsables et les vendeurs, par un administrateur ou un observateur seulement si on lui a coché les autorisations de vente, et par le propriétaire dans chaque établissement de sa société, ses ventes y comptant comme celles de tout vendeur.

### `.claude/rules/tableau-de-bord.md` · ligne 33

Raison : « À faire » : ses propres ventes et encaissements (à son nom) partout ; ceux de l'équipe restent « À surveiller », comme pour un responsable (suite directe de la décision de l'éditeur, sans marque).

Avant :

> - Le propriétaire y a les ventes et les encaissements de l'équipe à surveiller et, dans un établissement où il a coché « Je vends moi-même ici », les siens à faire, comme tout vendeur ; un compte d'un cabinet lié, qui n'entre jamais dans un établissement d'un client, et un expert-comptable de la société n'en voient rien.

Après :

> - Le propriétaire y a les ventes et les encaissements de l'équipe à surveiller et, dans chaque établissement, les siens à faire, comme tout vendeur ; un compte d'un cabinet lié, qui n'entre jamais dans un établissement d'un client, et un expert-comptable de la société n'en voient rien.

### `.claude/rules/demonstration.md` · ligne 26

Raison : La démonstration suit la règle nouvelle ; ses données fixes suivront (maquette).

Avant :

> - Ce qu'elle montre suit les règles de PILIQI : chaque compte du sélecteur n'y voit que ce que son rôle voit dans le logiciel, le propriétaire ne vendant que dans les établissements où il a coché « Je vends moi-même ici », et ses montants, mentions, numéros et documents, fixes, sont justes ; aucun geste n'y calcule ni n'y enregistre rien.

Après :

> - Ce qu'elle montre suit les règles de PILIQI : chaque compte du sélecteur n'y voit que ce que son rôle voit dans le logiciel, le propriétaire vendant dans chaque établissement de sa société, ou y facturant dans un cabinet, et ses montants, mentions, numéros et documents, fixes, sont justes ; aucun geste n'y calcule ni n'y enregistre rien.

### `.claude/rules/emails-audit-fichiers.md` · ligne 38

Raison : Le geste de la case, qui s'inscrivait au journal d'audit, disparaît ; les entrées déjà écrites restent (ajout seul).

Avant :

> - Journal d'audit : les opérations importantes (factures, paiements, autorisations, liens avec un cabinet, procédures, réglages de la société et paramètres des établissements, leurs activités et la case « Je vends moi-même ici » du propriétaire compris) s'inscrivent au journal d'audit de la société.

Après :

> - Journal d'audit : les opérations importantes (factures, paiements, autorisations, liens avec un cabinet, procédures, réglages de la société et paramètres des établissements, leurs activités comprises) s'inscrivent au journal d'audit de la société.

### `.claude/rules/inscription-et-verification.md` · ligne 71

Raison : L'étape « Votre facturation » ne portait que la case « Je facture moi-même ici » : elle disparaît, comme l'étape « Votre vente » d'une entreprise (relevé de la maquette : L2 se retire, 6 étapes deviennent 5).

Avant :

> - Un cabinet d'expertise comptable a ses établissements, créés à l'inscription comme ceux de toute société, sans aucune activité, et y facture ses honoraires avec le moteur de vente de toutes les sociétés (numérotation de l'établissement, calcul ligne par ligne, avoirs, paiements, relances, caisse sécurisée et clôtures, facture électronique) ; sa page du lien d'inscription ne montre ni activité ni caisse, son étape de vente s'y appelant « Votre facturation », et qui y facture suit « Cabinets d'expertise comptable » et « Comptes et équipe » (décision de l'éditeur, précisée par Claude, option recommandée).

Après :

> - Un cabinet d'expertise comptable a ses établissements, créés à l'inscription comme ceux de toute société, sans aucune activité, et y facture ses honoraires avec le moteur de vente de toutes les sociétés (numérotation de l'établissement, calcul ligne par ligne, avoirs, paiements, relances, caisse sécurisée et clôtures, facture électronique) ; sa page du lien d'inscription ne montre ni activité, ni caisse, ni étape de vente, son propriétaire y facturant d'office dans chaque établissement, et qui y facture suit « Cabinets d'expertise comptable » et « Comptes et équipe » (décision de l'éditeur, précisée par Claude, option recommandée).

### `.claude/rules/administration-de-l-editeur.md` · ligne 51

Raison : Le transfert forcé ne peut pas attendre les caisses d'un propriétaire absent ; il les ferme d'office, comme la clôture du jour (caisse-et-clotures.md, l. 38), l'ancien propriétaire perdant la vente.

Avant :

> - Après sept jours, deux opérateurs décident. La récupération change l'adresse de connexion par un lien de confirmation valable 24 heures, remet à zéro la double authentification, retire les appareils de confiance, ferme les sessions. Le transfert forcé propose la propriété au compte que le représentant légal désigne : un administrateur actif, sinon un compte nouveau d'administrateur créé par une invitation pour la personne qu'il nomme (décision de Claude, option recommandée) ; la propriété ne passe, comme à une transmission, que quand ce compte l'accepte avec son propre mot de passe, différent de son identifiant, sa double authentification en service et son adresse contrôlée avec le message unique de « Comptes et équipe » ; l'ancien propriétaire devient administrateur comme à une transmission.

Après :

> - Après sept jours, deux opérateurs décident. La récupération change l'adresse de connexion par un lien de confirmation valable 24 heures, remet à zéro la double authentification, retire les appareils de confiance, ferme les sessions. Le transfert forcé propose la propriété au compte que le représentant légal désigne : un administrateur actif, sinon un compte nouveau d'administrateur créé par une invitation pour la personne qu'il nomme (décision de Claude, option recommandée) ; la propriété ne passe, comme à une transmission, que quand ce compte l'accepte avec son propre mot de passe, différent de son identifiant, sa double authentification en service et son adresse contrôlée avec le message unique de « Comptes et équipe » ; l'ancien propriétaire devient administrateur comme à une transmission, et ses caisses personnelles encore ouvertes se ferment d'office dans la même transaction, avec la mention « fermée automatiquement » sur leur relevé (caisses : décision de Claude, option recommandée).

### `.claude/rules/cabinets.md` · ligne 25

Raison : Le propriétaire du cabinet facture d'office dans chaque établissement du cabinet ; la marque de Claude ne vise plus que le nom « Facturer » (le nom « Je facture moi-même ici » disparaît).

Avant :

> - Y facturent son propriétaire, là où il coche « Je facture moi-même ici », et les membres du cabinet à qui il y coche l'autorisation « Facturer », sans caisse personnelle (voir « Comptes et équipe ») ; aucun compte d'un cabinet ne vend jamais chez un client (noms : décision de Claude, option recommandée).

Après :

> - Y facturent son propriétaire, d'office, et les membres du cabinet à qui il y coche l'autorisation « Facturer », sans caisse personnelle (voir « Comptes et équipe ») ; aucun compte d'un cabinet ne vend jamais chez un client (« Facturer » : décision de Claude, option recommandée).

### `.claude/rules/equipe-du-cabinet.md` · ligne 15

Raison : « Chacun » comprenait le propriétaire, qui ne se coche rien : il a d'office « Facturer » ; les membres gardent les autorisations cochées par lui.

Avant :

> - Équipe du cabinet : un cabinet n'a ni administrateur, ni responsable, ni vendeur, ni observateur ; il a son propriétaire et les membres du cabinet que celui-ci crée. Chacun travaille dans l'espace du cabinet selon ses rôles, comme dans un vrai cabinet d'expertise comptable, et, dans les établissements du cabinet, avec les autorisations d'établissement que le propriétaire lui y coche, jamais précochées.

Après :

> - Équipe du cabinet : un cabinet n'a ni administrateur, ni responsable, ni vendeur, ni observateur ; il a son propriétaire et les membres du cabinet que celui-ci crée. Chacun travaille dans l'espace du cabinet selon ses rôles, comme dans un vrai cabinet d'expertise comptable ; dans les établissements du cabinet, le propriétaire a d'office tous les droits, « Facturer » compris, et chaque membre les autorisations d'établissement que le propriétaire lui y coche, jamais précochées.

### `.claude/rules/equipe-du-cabinet.md` · ligne 58

Raison : Vocabulaire du cabinet : l'ancien propriétaire perd « Facturer » ; le nouveau la lui coche s'il le veut.

Avant :

> - La propriété d'un cabinet se transmet comme celle d'une société, à un membre du cabinet actif, aux mêmes conditions qu'à un administrateur. L'ancien propriétaire devient membre du cabinet, garde ses rôles, reçoit la consultation de chaque dossier où il n'en a aucun et, dans les établissements du cabinet, toutes les autorisations d'établissement sauf celles de vente.

Après :

> - La propriété d'un cabinet se transmet comme celle d'une société, à un membre du cabinet actif, aux mêmes conditions qu'à un administrateur. L'ancien propriétaire devient membre du cabinet, garde ses rôles, reçoit la consultation de chaque dossier où il n'en a aucun et, dans les établissements du cabinet, toutes les autorisations d'établissement sauf « Facturer ».

### `.claude/rules/equipe-du-cabinet.md` · ligne 65

Raison : Qui émet la facture d'honoraires : le propriétaire d'office, les membres avec « Facturer » (« autorisé à vendre » ne vaut pas dans un cabinet).

Avant :

> - La fiche client d'un dossier se crée par le propriétaire du cabinet ou par un membre de l'équipe du dossier qui a, dans l'établissement de facturation, l'autorisation de créer un client ; la facture d'honoraires s'émet par un compte autorisé à vendre dans cet établissement, comme toute facture (décision de Claude, option recommandée).

Après :

> - La fiche client d'un dossier se crée par le propriétaire du cabinet ou par un membre de l'équipe du dossier qui a, dans l'établissement de facturation, l'autorisation de créer un client ; la facture d'honoraires s'émet par le propriétaire du cabinet ou par un membre à qui il coche « Facturer » dans cet établissement, comme toute facture (décision de Claude, option recommandée).

### `.claude/rules/equipe-du-cabinet.md` · ligne 67

Raison : Facturer comme les experts-comptables : la lettre fixe le montant de chaque période du forfait (mensualités) et le moment de sa facture, sans partage par PILIQI ; un débours n'est hors base de la TVA qu'avec un mandat explicite et préalable (BOFiP, § 220).

Avant :

> - Lettre de mission (décision de Claude) : au modèle du cabinet, elle porte l'identité du cabinet, son titre suivi de la mention du tableau de l'Ordre de sa circonscription (ordonnance n° 45-2138, art. 18), le client, chaque mission et ce qu'elle comprend, les droits et obligations de chacun (pièces à fournir, délais), le renvoi aux règles professionnelles de l'Ordre, le mandat et son étendue, dont la télétransmission des CA3 par le partenaire EDI de PILIQI, nommé, après l'accord du client, avec leur télérèglement, et les déclarations que le cabinet dépose hors de PILIQI, la durée et son renouvellement, les honoraires (forfait, temps passé, provision, travail en plus, honoraire complémentaire lié à un résultat seulement où l'ordonnance n° 45-2138, art. 24, le permet, périodicité) et le budget de temps, la case de l'article 163, pour un client particulier le médiateur de la consommation du cabinet (code de la consommation, L. 616-1) et, pour la paie, les clauses de l'article 28 du RGPD ; pour une présentation des comptes, aussi la nature et l'objectif de la mission, le référentiel comptable, la répartition des tâches et le fait qu'elle ne vise pas à déceler les fraudes ; un champ vide se signale avant la signature (décret n° 2012-432, art. 151 ; norme professionnelle NP 2300, § 8 et A4) (décision de Claude, option recommandée).

Après :

> - Lettre de mission (décision de Claude) : au modèle du cabinet, elle porte l'identité du cabinet, son titre suivi de la mention du tableau de l'Ordre de sa circonscription (ordonnance n° 45-2138, art. 18), le client, chaque mission et ce qu'elle comprend, les droits et obligations de chacun (pièces à fournir, délais), le renvoi aux règles professionnelles de l'Ordre, le mandat et son étendue, dont la télétransmission des CA3 par le partenaire EDI de PILIQI, nommé, après l'accord du client, avec leur télérèglement, et les déclarations que le cabinet dépose hors de PILIQI, la durée et son renouvellement, les honoraires (forfait, avec le montant HT de chacune de ses périodes, mois, trimestre ou année, et sa facture au début ou à la fin de chacune, temps passé, provision, travail en plus, honoraire complémentaire lié à un résultat seulement où l'ordonnance n° 45-2138, art. 24, le permet, périodicité) et le budget de temps, le mandat de débours s'il y en a un, explicite et préalable, de payer au nom et pour le compte du client contre compte rendu (BOI-TVA-BASE-10-10-30, § 220), la case de l'article 163, pour un client particulier le médiateur de la consommation du cabinet (code de la consommation, L. 616-1) et, pour la paie, les clauses de l'article 28 du RGPD ; pour une présentation des comptes, aussi la nature et l'objectif de la mission, le référentiel comptable, la répartition des tâches et le fait qu'elle ne vise pas à déceler les fraudes ; un champ vide se signale avant la signature (décret n° 2012-432, art. 151 ; norme professionnelle NP 2300, § 8 et A4) (décision de Claude, option recommandée).

### `.claude/rules/production-comptable-du-cabinet.md` · ligne 28

Raison : Mensualités : chaque période du forfait se propose au montant et à la date de la lettre ; une facture peut s'émettre au début de la période qu'elle couvre (service-public.fr, « Facturation ») ; aucune règle d'arrondi n'est nécessaire.

Avant :

> - Honoraires du cabinet (décision de Claude, option recommandée) : la page « Honoraires à facturer » de l'espace du cabinet propose, depuis chaque lettre de mission signée, le forfait de chaque période, la provision que prévoit la lettre, le temps passé d'une mission au temps, le travail en plus convenu par écrit avec le client et l'honoraire complémentaire lié à un résultat fixé d'avance que la lettre prévoit, ces deux derniers saisis par « Ajouter des honoraires » par le propriétaire, le signataire ou le chef de mission du dossier, avec la date et la pièce de l'accord écrit, et inscrits au journal du dossier ; l'honoraire lié à un résultat ne se propose ni ne se saisit jamais sur une mission de tenue, centralisation, ouverture, arrêté, surveillance, redressement ou consolidation des comptabilités, de révision ou d'attestation des comptes, ni sur une mission qui participe à la détermination de l'assiette fiscale ou sociale du client (ordonnance n° 45-2138, art. 2 et 24) ; « Émettre » ouvre la facture préremplie dans l'établissement de facturation du dossier, qu'émet un compte autorisé à y facturer, jamais seule, plusieurs factures prêtes pouvant s'émettre d'un geste, chacune avec son jeton ; « Mettre de côté » demande un motif, et la ligne passe dans l'onglet « Mises de côté », d'où « Remettre à facturer » la rend ; une ligne au temps passé reste « À préciser » jusqu'à ce que « Préciser et émettre » confirme ses heures, lues dans les saisies de temps de la période, au taux de la lettre de mission ; l'onglet « Rentabilité » montre la rentabilité de chaque dossier, à qui peut la lire (voir « Équipe et dossiers du cabinet ») (onglets et noms : décision de Claude, option recommandée).

Après :

> - Honoraires du cabinet (décision de Claude, option recommandée) : la page « Honoraires à facturer » de l'espace du cabinet propose, depuis chaque lettre de mission signée, le forfait de chaque période (au montant et à la date, début ou fin de la période, que fixe la lettre, PILIQI ne le partageant jamais ; chaque mensualité est une facture ordinaire de sa période), la provision que prévoit la lettre, le temps passé d'une mission au temps, le travail en plus convenu par écrit avec le client et l'honoraire complémentaire lié à un résultat fixé d'avance que la lettre prévoit, ces deux derniers saisis par « Ajouter des honoraires » par le propriétaire, le signataire ou le chef de mission du dossier, avec la date et la pièce de l'accord écrit, et inscrits au journal du dossier ; l'honoraire lié à un résultat ne se propose ni ne se saisit jamais sur une mission de tenue, centralisation, ouverture, arrêté, surveillance, redressement ou consolidation des comptabilités, de révision ou d'attestation des comptes, ni sur une mission qui participe à la détermination de l'assiette fiscale ou sociale du client (ordonnance n° 45-2138, art. 2 et 24) ; « Émettre » ouvre la facture préremplie dans l'établissement de facturation du dossier, qu'émet un compte autorisé à y facturer, jamais seule, plusieurs factures prêtes pouvant s'émettre d'un geste, chacune avec son jeton ; « Mettre de côté » demande un motif, et la ligne passe dans l'onglet « Mises de côté », d'où « Remettre à facturer » la rend ; une ligne au temps passé reste « À préciser » jusqu'à ce que « Préciser et émettre » confirme ses heures, lues dans les saisies de temps de la période, au taux de la lettre de mission ; l'onglet « Rentabilité » montre la rentabilité de chaque dossier, à qui peut la lire (voir « Équipe et dossiers du cabinet ») (onglets et noms : décision de Claude, option recommandée).

### `.claude/rules/production-comptable-du-cabinet.md` · ligne 29

Raison : Mentions d'une facture d'honoraires : après une radiation constatée, plus de titre (usage abusif, art. 20) ; une association de gestion et de comptabilité suit l'art. 153 ; la désignation de chaque prestation est précise (art. 242 nonies A).

Avant :

> - La facture d'honoraires est une facture ordinaire de cet établissement (voir « Cabinets d'expertise comptable », « Établissement et honoraires ») : sa série « FAC », continue, jamais une série par dossier ni un numéro qui porte celui du dossier (voir « Documents de vente », « Numérotation »), ses mentions obligatoires, son calcul ligne par ligne et sa facture électronique ; le titre du cabinet y est suivi de la mention du tableau de l'Ordre de sa circonscription (ordonnance n° 45-2138, art. 18) et de son n° d'inscription, dès que son inscription est vérifiée, comme sur ses lettres de mission et ses livrables ; l'assureur et le numéro de police, mention permise, n'y figurent que si le cabinet les a saisis dans son identité (décret n° 2012-432, art. 154, 4°) (décision de Claude, option recommandée).

Après :

> - La facture d'honoraires est une facture ordinaire de cet établissement (voir « Cabinets d'expertise comptable », « Établissement et honoraires ») : sa série « FAC », continue, jamais une série par dossier ni un numéro qui porte celui du dossier (voir « Documents de vente », « Numérotation »), ses mentions obligatoires, son calcul ligne par ligne et sa facture électronique ; le titre du cabinet y est suivi de la mention du tableau de l'Ordre de sa circonscription (ordonnance n° 45-2138, art. 18) et de son n° d'inscription, dès que son inscription est vérifiée et jusqu'à sa radiation constatée, comme sur ses lettres de mission et ses livrables, la facture sortant avant et après sans titre ni mention de l'Ordre (ordonnance n° 45-2138, art. 20), le travail fait avant la radiation se facturant toujours ; une association de gestion et de comptabilité y porte l'indication du conseil régional à la suite du tableau duquel elle est inscrite (décret n° 2012-432, art. 153) ; chaque ligne proposée par « Honoraires à facturer » dit la mission, la nature (forfait, provision, temps passé, travail en plus) et la période facturées (CGI, ann. II, art. 242 nonies A), et la facture cite la date de la version de la lettre de mission qu'elle suit ; l'assureur et le numéro de police, mention permise, n'y figurent que si le cabinet les a saisis dans son identité (décret n° 2012-432, art. 154, 4°) (décision de Claude, option recommandée).

### `.claude/rules/production-comptable-du-cabinet.md` · ligne fin

Raison : Débours d'un cabinet : condition du mandat explicite et frais refacturés soumis à la TVA (BOFiP lu, § 200 à 230) ; règle tout à fait nouvelle, ajoutée à la fin.

Ajout à la fin du fichier :

> - Débours et frais d'une facture d'honoraires : dans un établissement d'un cabinet, une ligne « Débours » ne vaut que pour une somme payée au nom et pour le compte du client sous le mandat de débours de sa lettre de mission (voir « Équipe et dossiers du cabinet », « Lettre de mission »), avec sa pièce, ce que rappelle l'aide de la ligne : « Un débours demande le mandat du client dans la lettre de mission ; sans lui, la somme est un frais et porte la TVA. » ; les frais du cabinet qu'il refacture (déplacements, logiciels, affranchissement) sont des lignes de service, à la TVA de ses honoraires, jamais des débours (BOI-TVA-BASE-10-10-30, § 200 à 230) (décision de Claude, option recommandée).

### `.claude/rules/missions-du-cabinet.md` · ligne 47

Raison : Un contrat écrit avec chaque client est obligatoire (décret, art. 151) : le dossier du foyer fiscal a sa lettre et ses honoraires ; « Il ne tient que… » et « ce que demanderait une lettre de mission propre » empêchaient de facturer cette mission comme les experts-comptables ; la fin de la ligne dit que ces travaux, confiés par la lettre du foyer, restent hors de PILIQI.

Avant :

> - Il ne tient que des pièces, des notes et des échéances (déclaration de revenus, impôt sur la fortune immobilière), datées par le calendrier fiscal ; les documents que la société remet au dirigeant (bulletins, IFU, relevés de dividendes) s'y déposent comme pièces. PILIQI n'y calcule ni l'impôt sur le revenu ni l'impôt sur la fortune immobilière, n'y fait aucun inventaire du patrimoine et ne télétransmet aucune déclaration de revenus, ce que demanderait une lettre de mission propre (décret n° 2012-432, art. 151-2).

Après :

> - Il ne tient que des pièces, des notes, des échéances (déclaration de revenus, impôt sur la fortune immobilière), datées par le calendrier fiscal, et, comme tout dossier, sa lettre de mission, passée avec le dirigeant, client particulier, et signée hors de PILIQI, et ses honoraires, facturés à sa fiche client de particulier, sans SIREN, dans l'établissement de facturation du dossier (décret n° 2012-432, art. 151) ; les documents que la société remet au dirigeant (bulletins, IFU, relevés de dividendes) s'y déposent comme pièces. PILIQI n'y calcule ni l'impôt sur le revenu ni l'impôt sur la fortune immobilière, n'y fait aucun inventaire du patrimoine et ne télétransmet aucune déclaration de revenus : ces travaux, quand la lettre du foyer les confie au cabinet, se font hors de PILIQI (décret n° 2012-432, art. 151-2) (lettre et honoraires : décision de Claude, option recommandée).

### `.claude/rules/lois-a-relire.md` · ligne fin

Raison : Ce que la recherche n'a lu que par extrait ou dans le recueil de l'Ordre (pas au Journal officiel) se relit avant le lot ; R. 111-2 n'est pas écrit dans les règles tant qu'il n'est pas relu (la règle de la lettre de mission recevra peut-être ce cas, soumis alors à l'éditeur).

Ajout à la fin du fichier :

> - **W29-1** (source non officielle) · Code de la consommation, L. 111-2, R. 111-2, L. 221-5 et L. 221-18 ; ordonnance n° 45-2138, art. 18 et 20, et décret n° 2012-432, art. 153, 154 et 158 à 163, avec les décrets n° 2025-483 et n° 2025-506, qui les ont peut-être changés : à un client particulier, avant le contrat, numéro de TVA, assureur ou garant, ses coordonnées et la couverture géographique de l'assurance du cabinet, et rétractation d'une lettre de mission signée à distance ou hors du cabinet ; titre et mention du tableau avant la vérification et après une radiation, mention d'une association de gestion et de comptabilité ; honoraires contestés et confrère qui reprend un client. Règles : `equipe-du-cabinet.md`, « Lettre de mission » ; `production-comptable-du-cabinet.md`, « La facture d'honoraires est une facture ordinaire ».

### `.claude/feuille-de-route.md` · ligne 15

Raison : L'étape 1 décrivait un propriétaire qui supervise sans vendre.

Avant :

> 1. [ ] Corrections : ventes toujours au prix TTC et achats toujours au prix HT, retours partiels cumulés, défauts de l'audit complet, décisions de l'éditeur qui ne relèvent ni de SUPER PDP ni de la fin de la caisse sécurisée, dont l'architecture société → établissements → membres (inscription par lien, type d'activité choisi à l'inscription, définitif, vérification de la société, espace d'administration de la société, réglages communs de la société, administrateurs créés par le propriétaire, qui ne vendent que si le propriétaire le leur coche, propriétaire qui supervise sans vendre, responsables nommés par lui ou par un administrateur autorisé, vendeurs et observateurs créés par le propriétaire ou le responsable de leur établissement, chaque compte avec son identifiant de connexion et, pour un membre, un seul établissement, double authentification par application, obligatoire pour le propriétaire, l'administrateur et les comptes d'un cabinet dès leur première connexion (`connexion-et-securite.md`), espace des cabinets d'expertise comptable (cabinet vérifié à l'Ordre, collaborateurs et clients confiés, invitation d'un client par son SIREN, validé sans courrier, rattachement d'une société inscrite et autorisations accordées par le client), autorisations propres à PILIQI avec leur référentiel en base, journal d'audit de société, fermeture et réouverture des établissements, procédures de l'éditeur, fournisseurs de la société partagés par ses établissements (lot FOURNISSEURS-SOCIETE, fait)), les règles R1 à R5 (vente sans stock, remises et prix, demandes répétées, répartition par taux, caisses personnelles fermées d'office) et les retours de la série 8 (politique d'arrondi unique des ventes et des achats, PDF des ventes, règlements en plusieurs modes et mode « Avoir », clôtures détaillées et aperçu de l'e-reporting, retours cherchés par numéro, sélecteurs de produits et de clients, avoirs fournisseur à la main, produits nés d'un achat ou d'un inventaire d'ouverture, « Les caisses » de l'établissement et de la société, connexion par identifiant, transmission de la propriété par un lien) (décision de Claude, option recommandée).

Après :

> 1. [ ] Corrections : ventes toujours au prix TTC et achats toujours au prix HT, retours partiels cumulés, défauts de l'audit complet, décisions de l'éditeur qui ne relèvent ni de SUPER PDP ni de la fin de la caisse sécurisée, dont l'architecture société → établissements → membres (inscription par lien, type d'activité choisi à l'inscription, définitif, vérification de la société, espace d'administration de la société, réglages communs de la société, administrateurs créés par le propriétaire, qui ne vendent que si le propriétaire le leur coche, propriétaire qui vend d'office dans chaque établissement et coche les autorisations des autres, responsables nommés par lui ou par un administrateur autorisé, vendeurs et observateurs créés par le propriétaire ou le responsable de leur établissement, chaque compte avec son identifiant de connexion et, pour un membre, un seul établissement, double authentification par application, obligatoire pour le propriétaire, l'administrateur et les comptes d'un cabinet dès leur première connexion (`connexion-et-securite.md`), espace des cabinets d'expertise comptable (cabinet vérifié à l'Ordre, collaborateurs et clients confiés, invitation d'un client par son SIREN, validé sans courrier, rattachement d'une société inscrite et autorisations accordées par le client), autorisations propres à PILIQI avec leur référentiel en base, journal d'audit de société, fermeture et réouverture des établissements, procédures de l'éditeur, fournisseurs de la société partagés par ses établissements (lot FOURNISSEURS-SOCIETE, fait)), les règles R1 à R5 (vente sans stock, remises et prix, demandes répétées, répartition par taux, caisses personnelles fermées d'office) et les retours de la série 8 (politique d'arrondi unique des ventes et des achats, PDF des ventes, règlements en plusieurs modes et mode « Avoir », clôtures détaillées et aperçu de l'e-reporting, retours cherchés par numéro, sélecteurs de produits et de clients, avoirs fournisseur à la main, produits nés d'un achat ou d'un inventaire d'ouverture, « Les caisses » de l'établissement et de la société, connexion par identifiant, transmission de la propriété par un lien) (décision de Claude, option recommandée).

### `.claude/feuille-de-route.md` · ligne 16

Raison : La campagne de tests prévoyait un propriétaire qui ne vend pas, qui n'existe plus ; elle exerce le propriétaire qui vend partout, une caisse à la fois.

Avant :

> 1 bis. [ ] Campagne de tests initiale, après l'architecture société et les lots de décisions 14 à 21 : environnement isolé, sociétés fictives (par société 1 propriétaire, qui ne vend pas, au moins 1 administrateur sans vente et 1 administrateur autorisé à vendre dans deux établissements ; par établissement au moins 1 responsable et 2 vendeurs, dont une même personne avec un compte dans deux établissements ; un cabinet d'expertise comptable vérifié, avec son propriétaire et deux collaborateurs, lié à deux des sociétés, chaque collaborateur avec un client confié), concurrence réelle sur PostgreSQL, lancée par une tâche de la CI déclenchée à la main (`workflow_dispatch`), au plus grand volume qu'elle tient (au-delà, résultats signalés comme extrapolés), d'abord avec la configuration actuelle puis avec Redis ; chaque anomalie classée et corrigée par Claude avec un test qui la reproduit, le rapport montrant chaque classement, que l'éditeur peut contester, l'éditeur ne validant que le déclassement d'une anomalie bloquante ; preuves publiées après chaque palier dans une page privée, avec leur empreinte enregistrée dans le dépôt. La campagne est relancée à la fin des étapes 2, 3, 5, 9 et 13 ; une campagne finale, sur une machine dédiée au volume complet que l'éditeur fournit, précède la mise en production (étape 15). Chaque palier repart d'une base recréée au commit testé et publie son commit, l'état de la copie, le moteur et sa version, la commande, le code de sortie et les nombres de tests réussis, échoués et sautés ; un test n'est sauté que pour une raison permise, aucune limite de temps n'est relevée pour faire passer un test, les anomalies se comptent par cause (jamais en additionnant variantes et campagnes), et chaque résultat dit son niveau de preuve (exécuté avec son journal brut publié et son empreinte, journal d'un tiers, ou simple déclaration) (décision de Claude, option recommandée).

Après :

> 1 bis. [ ] Campagne de tests initiale, après l'architecture société et les lots de décisions 14 à 21 : environnement isolé, sociétés fictives (par société 1 propriétaire, qui vend dans plusieurs établissements, une caisse ouverte à la fois, au moins 1 administrateur sans vente et 1 administrateur autorisé à vendre dans deux établissements ; par établissement au moins 1 responsable et 2 vendeurs, dont une même personne avec un compte dans deux établissements ; un cabinet d'expertise comptable vérifié, avec son propriétaire et deux collaborateurs, lié à deux des sociétés, chaque collaborateur avec un client confié), concurrence réelle sur PostgreSQL, lancée par une tâche de la CI déclenchée à la main (`workflow_dispatch`), au plus grand volume qu'elle tient (au-delà, résultats signalés comme extrapolés), d'abord avec la configuration actuelle puis avec Redis ; chaque anomalie classée et corrigée par Claude avec un test qui la reproduit, le rapport montrant chaque classement, que l'éditeur peut contester, l'éditeur ne validant que le déclassement d'une anomalie bloquante ; preuves publiées après chaque palier dans une page privée, avec leur empreinte enregistrée dans le dépôt. La campagne est relancée à la fin des étapes 2, 3, 5, 9 et 13 ; une campagne finale, sur une machine dédiée au volume complet que l'éditeur fournit, précède la mise en production (étape 15). Chaque palier repart d'une base recréée au commit testé et publie son commit, l'état de la copie, le moteur et sa version, la commande, le code de sortie et les nombres de tests réussis, échoués et sautés ; un test n'est sauté que pour une raison permise, aucune limite de temps n'est relevée pour faire passer un test, les anomalies se comptent par cause (jamais en additionnant variantes et campagnes), et chaque résultat dit son niveau de preuve (exécuté avec son journal brut publié et son empreinte, journal d'un tiers, ou simple déclaration) (décision de Claude, option recommandée).

## Changements de la maquette, du cahier et du plan qui en découlent (à faire après)

Les pages, une par une, sont dans les relevés ; seules les familles sont reprises ici.

### Maquette (`releve-maquette.md`, `releve-maquette.tsv` : 289 pages, 207 écrans ; 12 à retirer)

1. **Équipe de l'établissement** (B-equipe, B-autorisations-*, N1-*, N1.3-*) : la carte du propriétaire garde « Tous les droits » sans interrupteur, sans bulle, sans mot de passe ni « Vous ne vendez pas ici » (décision de Claude) ; « Caisse » en tête de « Ventes ».
2. **Écrans à retirer** : B-cocher-je-vends, C1-refus-caisse-ouverte, C2-refus-mot-de-passe, A-creation-etape-3, L2-lien-vente et L2-lien-vente-mot-de-passe, leurs copies de `images-module-1d`, et N22.3 (API refusée) ; leurs fiches ôtées des index.
3. **Création et fiche d'un établissement** (A-creation*, A-modification*, C3, C4, N9.12, E8.8, F8.2, E12.6, E24.5) : le bloc « Votre vente » s'ôte ; la création passe de 4 à 3 étapes ; le mot de passe de la création reste (societe-et-etablissements l. 45), placé à l'étape du récapitulatif là où il n'était que dans le bloc « Votre vente ».
4. **Page du lien d'inscription** (A1 à A3, L1 à L3, v2 de `images-module-2b`) : l'étape « Votre vente » s'ôte, 6 étapes deviennent 5 ; pour un cabinet, aucune étape « Votre facturation ».
5. **Panneau du propriétaire d'une entreprise** (149 pages) : « Caisse » en tête de « Ventes » ; au tableau de bord, « Caisse » et « Nouvelle facture » ; « Nouveau paiement » aux paiements ; « Avoir » au ticket (F6.10 à récrire pour les membres ou à retirer) ; bandes « Retiré · « Caisse » » supprimées.
6. **Transmission** (T1 à T7 et copies) : ôter « sauf celui de vendre » et « se décoche » ; T3 sans la carte « Cochez « Je vends moi-même ici » » ; l'attente des caisses fermées reste ; ajouter, si un écran le montre, le transfert forcé qui ferme d'office les caisses de l'ancien propriétaire.
7. **Cabinet** : le propriétaire facture d'office (N17.5, REF-13, N26.1 avec « Nouvelle facture ») ; « Caisse » ôtée des pages du cabinet (lot W28).
8. **Nouveaux écrans ou états, venus des règles du cabinet** (à dessiner, image acceptée par l'éditeur avant le code) :
   - lettre de mission : montant HT de chaque période du forfait (mois, trimestre ou année), facture au début ou à la fin de chaque période, rubrique « Mandat de débours » ; pour le foyer fiscal, lettre au dirigeant, client particulier, signée hors de PILIQI ;
   - « Honoraires à facturer » : lignes datées par période (« Tenue comptable · forfait de mars 2027 »), avec la date de la version de la lettre ; dossier du foyer fiscal compris ;
   - facture d'honoraires : sans titre ni mention de l'Ordre avant la vérification et après une radiation constatée ; mention d'une association de gestion et de comptabilité (art. 153) ; aide de la ligne « Débours » dans un établissement d'un cabinet ;
   - transfert forcé : relevé « fermée automatiquement » d'une caisse de l'ancien propriétaire.
9. **Hors des pages** : `donnees-fixes-des-images.md` (Claire D., case cochée), `MODULE-1.md`, les `LISEZMOI` des modules 06, 07, 1, 2, 22, 1d, `images-module-2/TEXTES.md`, `remise.json`, la page publique `SP2-ce-que-fait-piliqi.html` ; chaque page changée recapturée (quatre images). La maquette cliquable et la maquette jouable ne sont pas relevées : à relever avec elles.

### Cahier (`releve-cahier-et-plan.md`, parties 2 à 4 : 70 mentions)

- Cahier 5 : 27 lignes (vente du propriétaire, colonne `proprietaire_vend` jamais créée, gardes et tests, démonstration, couverture des règles, étude close Q1 « choix B » remplacé par la décision du 22/12) ; proposition du relevé reprise : lever en un seul lot (L04) le refus du propriétaire dans les droits et en base, avec ses tests.
- Cahier 2 : `etablissements.md` (colonne et exception de la garde retirées), `factures.md:90` (la garde ne refuse plus que l'expert-comptable déclaré et un compte d'un cabinet chez un client ; dans l'établissement d'un cabinet, son propriétaire et ses membres avec « Facturer » passent), `liens_paiement.md:67`, `referentiel_autorisations_etablissement.md:89` (le propriétaire a d'office les quatre clés de vente ; dans un cabinet, celles de « Facturer »), `0-controle-verifier-isolation.md:362`.
- Cahier 8 : code existant qui refuse la vente au propriétaire (`PermissionRegistry::duProprietaire()`, `User`, `GardesDeLaVente`, transmission qui doit écrire « tout sauf `deVente()` » pour l'ancien propriétaire, `ClotureCaissePersonnellePolicy`) et 47 tests à inverser, relire ou garder ; tri méthode par méthode de `ProprietaireSansVente*` (relevé, partie 4).
- Cahier 9 : `idees-des-pages.md:216-217` et `.json:521-522`.
- Cahier 4 : l. 9810 et 10257.
- En plus de ce relevé : les règles nouvelles du cabinet (mensualités, débours, mentions, foyer fiscal) et du transfert forcé entrent au cahier 5 dans les lots qui les codent (L46, L47, L69 pour la facturation du cabinet ; L84 pour le transfert forcé ; L04 et L12 pour la transmission et ses verrous), avec leurs tests : mensualité au début et à la fin de période, facture sans mention avant la vérification et après une radiation, ligne « Débours » et son aide, foyer fiscal facturé à un particulier sans SIREN, transfert forcé avec une caisse ouverte, paire vente contre transmission et vente contre transfert forcé (groupe `concurrence`).

### Plan (`plan-parties`, relevé partie 5)

- 39 mentions du découpage et des parties d'essai (`decoupage/etablissement.json`, `sortie/etablissement/factures*`, `tableau-de-bord*`) : « propriétaire (d'office) » ; colonne P unique (P+ et P− disparaissent) ; point ouvert 21 clos ; écran `B-cocher-je-vends` retiré.
- 111 lignes de données dérivées : corriger la source puis régénérer (`lignes.py`, `appliquer_decoupage.py`, `tables.py`, `donnees_ecrans.py`) ; aucune ligne de règle n'étant ajoutée ni retirée au milieu d'un fichier, les ids `fichier.md:ligne` ne bougent pas ; seuls changent les textes copiés des 33 lignes, et les deux lignes ajoutées à la fin de `production-comptable-du-cabinet.md` et de `lois-a-relire.md` sont à ranger.
- Tableaux de couverture du cahier 5 (§ 4.1) : titres de `CLAUDE.md` § 20 et de `caisse-et-clotures.md` § 3 à reprendre.

## Écarts trouvés et laissés (hors de ce lot)

- `comptes-et-equipe.md` l. 38 : la liste des autorisations de vente d'un administrateur ne compte pas « utiliser un bon d'avoir », que compte celle du propriétaire (l. 33) ; écart déjà présent.
- « la caisse » d'un établissement d'un cabinet, qui n'en a pas : `equipe-du-cabinet.md` l. 44 et 63, `isolation-cabinets.md` l. 40 ; « il fait les avoirs et les devis » (`comptes-et-equipe.md` l. 35) dans un cabinet, qui n'a pas de devis : vocabulaire du lot W28.
- Honoraires du prédécesseur quand un cabinet reprend un client (décret n° 2012-432, art. 163, al. 3 et 4) : la lettre porte déjà la case de l'information du confrère ; la justification du paiement du prédécesseur n'est pas suivie ; mis dans `lois-a-relire.md` (W29-1) pour être relu au lot, sans règle nouvelle.
- Conciliation des honoraires contestés (décret, art. 159 et 160) : hors de PILIQI, comme la rétention (cabinets.md l. 71) ; aucune règle à écrire.
- Code de la consommation, R. 111-2 (assureur, couverture géographique, numéro de TVA donnés à un client particulier avant le contrat) et L. 221-5 et L. 221-18 (rétractation d'une lettre signée à distance) : connus par extrait seulement ; non écrits dans les règles ; W29-1 de `lois-a-relire.md` les fait relire avant le lot de la lettre de mission, qui soumettra le cas à l'éditeur s'il s'ajoute.

## Questions qui restent à l'éditeur (option a appliquée en attendant)

**QW29-1 · Le responsable d'un établissement.** Votre décision dit que le propriétaire coche les autorisations des autres membres. Aujourd'hui, un responsable vend aussi sans case dans son établissement et coche des autorisations à ses vendeurs et observateurs, jamais au-delà des siennes.
- a) (appliquée, rien ne change) Le responsable garde tout cela ; le propriétaire coche celles des administrateurs et peut cocher celles de tout membre.
- b) Seul le propriétaire coche les autorisations des membres ; le responsable ne coche plus rien.

**QW29-2 · Envoyer en une fois les factures d'honoraires du mois.** « Honoraires à facturer » émet plusieurs factures d'un geste, mais chaque facture s'envoie ensuite de sa fiche (`emails-audit-fichiers.md` l. 30, « Aucun envoi groupé »). Les logiciels de cabinets envoient en série.
- a) (appliquée, rien ne change) Chaque facture s'envoie de sa fiche ; une facture à une entreprise passe par la plateforme agréée à sa date d'obligation.
- b) Dans l'espace du cabinet, « Envoyer les [n] factures émises » : un e-mail par facture, dans les plafonds, avec le jeton de chacune.

**QW29-3 · Révision annuelle du forfait.** Beaucoup de lettres de mission prévoient une révision chaque année (souvent indexée).
- a) (appliquée, rien ne change) Un forfait changé est une nouvelle version de la lettre, signée des deux côtés, qui vaut pour les périodes suivantes.
- b) La lettre porte une clause de révision et son calcul ; à sa date, PILIQI propose le montant révisé sans nouvelle signature, avec un rappel dans l'« À faire » du signataire.

**QW29-4 · Facture d'honoraires avant la vérification à l'Ordre.** Un cabinet validé travaille et facture avant que son inscription soit vérifiée.
- a) (appliquée, règle actuelle) La facture sort sans titre ni mention de l'Ordre jusqu'à la vérification (et de même après une radiation constatée).
- b) Elle imprime la circonscription déclarée par le cabinet, non contrôlée.
- c) Le cabinet attend la vérification pour facturer.

**QW29-5 · Qui paie les honoraires du foyer fiscal d'un dirigeant.** Le dossier du foyer reçoit sa lettre de mission et ses honoraires (décret n° 2012-432, art. 151).
- a) (appliquée) La lettre est passée avec le dirigeant, client particulier, et la facture va à sa fiche de particulier, sans SIREN.
- b) La facture va aussi, au choix du cabinet, à la société du dirigeant, à sa fiche de client professionnel.

# W29 · Relecture adverse n° 2 : loi et caisse

Objet : `proposition.json` et `proposition.md` (35 entrées), avec `usages-facturation-cabinets.md`. Lu au commit `3ca2e9b3`. Rien n'est corrigé ici.

Contrôles faits avant la lecture de fond :

- `proposition.json` et `proposition.md` disent la même chose : chaque « après » du JSON est dans le MD, mot pour mot.
- Chaque « avant » est la ligne actuelle du dépôt, au numéro donné. Les deux ajouts sont en fin de fichier.
- Une fois les 35 entrées appliquées sur une copie en mémoire, aucune « moi-même ici », « Je vends » ou « Je facture » ne reste dans `CLAUDE.md`, les règles ou la feuille de route.
- Tailles mesurées en caractères : `cabinets.md` 39 471, `lois-a-relire.md` 38 108 avant l'ajout (environ 38 950 après). Les deux restent sous 40 000. `wc -m` sous la locale C compte des octets, d'où 41 098 pour `cabinets.md` : ce chiffre n'est pas celui qui compte.
- `generer.py` n'a pas été relancé.

Copies des sources lues (pour les relire) : `relecture-2-sources/`.

## Défauts bloquants

### B1 · `comptes-et-equipe.md` l. 93 : une décision de l'éditeur remplacée par une décision de Claude

- **Constat.** La ligne actuelle ne porte aucune marque, donc c'est une décision de l'éditeur : « un compte autorisé à vendre n'encaisse que dans un établissement à la fois ; [...] ferme sa caisse d'un établissement avant d'encaisser dans un autre ».
- La proposition la change en « n'a sa caisse personnelle ouverte que dans un établissement à la fois », « avant d'en ouvrir une dans un autre ». Elle y ajoute : « un paiement noté hors des caisses en un autre mode que les espèces se note dans tout établissement où le compte encaisse ». Le tout porte « (décision de Claude, option recommandée) », sans question à l'éditeur.
- **Pourquoi c'est bloquant.**
  - `organisation-du-travail.md` (« Questions et comptes rendus ») : « Une recommandation ne remplace jamais une décision de l'éditeur déjà écrite : la question qui la contredit reste ouverte. »
  - La décision du 22/12 n'oblige pas ce changement. L'ancienne l. 93 prévoyait déjà « le propriétaire qui vend lui-même dans plusieurs » établissements, avec la même contrainte.
  - Le changement ne vise pas que le propriétaire : il élargit aussi ce que peut faire un administrateur autorisé à vendre dans plusieurs établissements.
- **Incohérence en plus.** Dans un établissement d'un cabinet, les espèces vont aussi « Hors des caisses » (`caisse-et-clotures.md` l. 119, dernière phrase). La réserve « en un autre mode que les espèces » contredit donc cette règle pour un cabinet.
- **Correction.**
  - Garder la phrase de l'éditeur mot pour mot, avec la seule mise à jour de la clause du propriétaire : « un compte autorisé à vendre n'encaisse que dans un établissement à la fois ; un administrateur ou un membre du cabinet autorisé à vendre dans plusieurs établissements, comme le propriétaire, qui vend dans chaque établissement, ferme sa caisse d'un établissement avant d'encaisser dans un autre ; une personne qui a un compte dans deux établissements peut avoir une caisse ouverte avec chacun ».
  - La proposition retire aussi « un membre du cabinet » et ajoute « un établissement d'un cabinet n'a pas de caisse personnelle ». C'est vrai (`cabinets.md` l. 100 et 101), mais cela change encore la phrase de l'éditeur : à poser dans la même question, pas à appliquer d'office.
  - Ajouter la question QW29-6 :
    - a) la règle reste ;
    - b) un paiement noté hors des caisses, en un autre mode que les espèces, ou en tout mode dans un cabinet, se note dans tout établissement où le compte encaisse.
  - Poser dans la même question comment « un établissement à la fois » vaut pour un membre du cabinet, qui n'a pas de caisse.

### B2 · Mandat de débours d'un cabinet : l'ordonnance, art. 22, l'interdit hors de ses exceptions

- **Constat.** Deux passages organisent un « mandat de débours » général, « de payer au nom et pour le compte du client » :
  - `equipe-du-cabinet.md` l. 67 (ajout dans la lettre de mission) ;
  - `production-comptable-du-cabinet.md`, ajout en fin de fichier (ligne « Débours » d'un cabinet).
- **Texte lu.** Ordonnance n° 45-2138, art. 22 : l'activité d'expertise comptable est incompatible « avec tout mandat de recevoir, conserver ou délivrer des fonds ou valeurs ou de donner quittance ». Il n'y a que deux exceptions, à titre accessoire et sous mandat :
  - le recouvrement amiable des créances et le paiement des dettes du client « par le compte bancaire de leur client », dans les conditions du décret (décret n° 2012-432, art. 151-3 : mandat spécial, virement par les codes d'accès du client) ;
  - « la délivrance de fonds [...] lorsqu'elle correspond au paiement de dettes fiscales ou sociales ».
- Écrit sans borne, « de payer au nom et pour le compte du client » est un mandat de délivrer des fonds au sens littéral de l'art. 22. La proposition ne cite pas l'art. 22 et n'en reprend aucune exception : c'est ce qui rend le défaut bloquant.
- Lecture du relecteur, qu'aucun texte lu ne tranche : une avance faite par le cabinet sur ses propres fonds (greffe, annonces, INPI…), refacturée en débours, tombe peut-être aussi sous cette interdiction. Ni le recueil de l'Ordre lu ni le code de déontologie lu ne parlent des débours. C'est un point à faire trancher, pas une règle à écrire de soi-même.
- **Source.** Recueil de l'Ordre « Réglementation de l'expertise comptable », mars 2024, art. 22, version issue de la loi n° 2022-172 (lu) ; décret n° 2012-432, art. 151-3 (lu). Légifrance n'a pas été relu (refus 403).
- **Correction.**
  - Citer l'art. 22 dans la clause du mandat. Exclure de la lettre tout maniement de fonds du client hors de ses exceptions : recouvrement amiable, paiement par le compte bancaire du client sous mandat spécial (décret, art. 151-3), délivrance de fonds pour des dettes fiscales ou sociales.
  - Un paiement fait par le compte bancaire du client ne passe pas par le cabinet et ne se refacture pas.
  - Mettre à W29-1 de `lois-a-relire.md` l'art. 22, dans sa version en vigueur, et le point à trancher : une avance sur les propres fonds du cabinet peut-elle se refacturer en débours ? Le marquer comme lecture du relecteur.
  - D'ici là, une somme que le cabinet paie en son nom hors de ces exceptions est un frais refacturé, avec la TVA de ses honoraires (BOI-TVA-BASE-10-10-30, § 230).
  - Ne pas réduire la ligne « Débours » sans décision : la décision de l'éditeur demande de facturer « comme font tout expert comptable ».

## Défauts non bloquants

### N1 · Le verrou de la transmission (`comptes-et-equipe.md` l. 103) contredit les règles des verrous, et un ordre fait craindre des blocages croisés

- **Constat.** « toute vente, tout encaissement et toute ouverture de caisse relisent le propriétaire sous un verrou partagé de cette ligne [la ligne de la société] ».
- **Trois défauts.**
  1. **Droit de verrouiller.** `tables-de-la-base.md`, « Verrous » : « verrouiller une ligne (`FOR UPDATE`, `FOR SHARE`) demande le droit de la modifier ». Une ligne d'une autre portée se verrouille « par une fonction de la base faite pour cela ». Un vendeur ou un responsable n'a pas le droit de modifier la ligne de la société. Écrite ainsi, la règle pousse soit à élargir la politique de modification de cette ligne (affaiblissement de la sécurité au niveau des lignes), soit à un verrou qui ne prend aucune ligne.
  2. **Portée trop large.** Seule une vente, un encaissement ou une ouverture de caisse faits par le propriétaire en exercice dépend de l'identité du propriétaire. Verrouiller la ligne de la société pour toutes les ventes de tous les comptes fait attendre toutes les ventes de la société derrière chaque geste qui verrouille cette ligne (tout geste qui crée, rattache ou termine un lien avec un cabinet, « la tâche de chaque heure comprise » : `cabinets.md` l. 42).
  3. **Ordre des verrous.** Les gestes qui verrouillent la ligne de la société la prennent « d'abord » (`cabinets.md` l. 42). La règle proposée ne dit pas où la vente prend son verrou partagé. Une vente du propriétaire qui écrirait d'abord au journal d'audit (paiements, factures : `emails-audit-fichiers.md` l. 38), puis verrouillerait la société, pourrait se bloquer contre la transmission. `place_documents` (`place-des-documents.md` l. 16), table à part qui se verrouille en dernier, n'est pas en cause.
- **Correction.**
  - Seuls les gestes de vente, d'encaissement et d'ouverture de caisse du propriétaire en exercice relisent le propriétaire, sous un verrou partagé de la ligne de la société, posé par une fonction de la base faite pour cela.
  - Le verrou de la société se prend d'abord, avant toute écriture au journal d'audit, comme à `cabinets.md` l. 42.
  - Le transfert forcé (`administration-de-l-editeur.md` l. 51) prend le même verrou.
  - Garder chaque paire avec son test du groupe `concurrence`.

### N2 · Une trace du journal des événements disparaît

- **Constat.** La case s'inscrivait « au journal d'audit et au journal des événements de l'établissement » (`comptes-et-equipe.md` l. 33, avant). C'est la seule règle qui portait au journal des événements le droit de vente du propriétaire.
- Avec la proposition, la transmission et le transfert forcé donnent ou retirent la vente dans chaque établissement sans aucune ligne au journal des événements.
- **Source.** BOI-TVA-DECLA-30-10-30 (version du 25/03/2026), § 50 : « l'ensemble des données permettant d'assurer la traçabilité et de garantir l'intégrité des données concourant à la réalisation de la transaction ». Ni ce paragraphe ni le § 130 ne demandent de tracer les droits d'accès : ce n'est donc pas une obligation légale, mais c'est un recul par rapport à la règle d'avant.
- **Correction.** La transmission et le transfert forcé s'inscrivent au journal des événements de chaque établissement d'une entreprise, avec le nom de l'ancien et du nouveau propriétaire, sans établissement voisin.

### N3 · Ouverture d'une caisse personnelle non définie, et refus sans message

- **Constat.** Aucune règle ne dit comment une caisse personnelle s'ouvre : par un geste, ou à son premier mouvement.
  - Si c'est par un geste, un propriétaire qui ouvre sa caisse en A sans rien vendre ne peut pas la fermer : « Fermer ma caisse » est grisé sans mouvement (`caisse-et-clotures.md` l. 40).
  - Il ne peut alors ni ouvrir sa caisse en B (l. 93, l. 18) ni transmettre la propriété (l. 103) avant minuit.
  - Le cas devient courant, puisque tout propriétaire de plusieurs établissements a une caisse dans chacun.
- Aucun message n'est écrit pour le refus d'ouvrir une caisse, ou d'encaisser, en B quand la caisse de A est ouverte (`ecrans.md` : une erreur métier s'affiche en alerte claire). La proposition retire l'écran `C1-refus-caisse-ouverte`.
- Une caisse s'ouvre par un geste : `caisse-et-clotures.md` l. 119 dit « Ouvrez votre caisse pour noter un paiement en espèces. ».
- **Correction.**
  - Écrire que « Fermer ma caisse » reste permis pour une caisse ouverte sans mouvement, ou qu'une telle caisse se ferme d'elle-même au changement d'établissement.
  - Écrire le message du refus. Il ne nomme qu'un établissement de la portée du compte (`isolation-et-lectures.md` l. 67 : lecture permise des caisses ouvertes du compte).

### N4 · Association de gestion et de comptabilité : l'art. 153 permet, il n'oblige pas (`production-comptable-du-cabinet.md` l. 29)

- **Constat.** « une association de gestion et de comptabilité y porte l'indication du conseil régional [...] (décret n° 2012-432, art. 153) ».
- **Texte lu.** Art. 153 : les associations « peuvent utiliser l'appellation [...] et la faire suivre de l'indication du conseil régional de l'ordre qui les a inscrites à la suite de son tableau ».
- L'ordonnance, art. 18, n'oblige que « les membres de l'ordre », les stagiaires et les professionnels à exercice partiel.
- **Correction.** « peut y porter, si le cabinet le règle dans son identité » ; ne jamais l'exiger.

### N5 · L'art. 20 cité pour « avant la vérification », et la suspension oubliée (`production-comptable-du-cabinet.md` l. 29)

- **Constat.** « la facture sortant avant et après sans titre ni mention de l'Ordre (ordonnance n° 45-2138, art. 20) ».
- **Texte lu.** L'art. 20 réprime l'exercice illégal et l'usage abusif du titre. Il justifie l'absence du titre après une radiation. Il ne dit rien d'un cabinet inscrit que PILIQI n'a pas encore vérifié : là, c'est le choix de PILIQI (QW29-4), pas la loi.
- Son al. 3 vise aussi celui qui est « suspendu ou radié du tableau ». `equipe-du-cabinet.md` traite ensemble « la radiation ou la suspension constatée ».
- **Correction.**
  - Borner la citation de l'art. 20 à la radiation et à la suspension constatées, et ajouter la suspension.
  - Rattacher « avant la vérification » à la marque de Claude (QW29-4).

### N6 · L'art. 151-2 cité pour une phrase qu'il ne dit pas (`missions-du-cabinet.md` l. 47)

- **Constat.** « ces travaux, quand la lettre du foyer les confie au cabinet, se font hors de PILIQI (décret n° 2012-432, art. 151-2) ».
- **Texte lu.** L'art. 151-2 vise la lettre de mission du tiers de confiance (CGI, art. 170 ter). Le client y autorise la télétransmission de sa déclaration de revenus et s'oblige à remettre les justificatifs. Il ne dit rien du lieu des travaux.
- La phrase d'avant (« ce que demanderait une lettre de mission propre ») était juste. La nouvelle perd ce contenu exigé.
- **Correction.** « ces travaux se font hors de PILIQI ; quand le cabinet télétransmet la déclaration de revenus comme tiers de confiance, la lettre du foyer porte l'autorisation du client et son engagement de remettre les justificatifs (décret n° 2012-432, art. 151-2 ; CGI, art. 170 ter) ».

### N7 · Foyer fiscal : contrat avec un consommateur sans décision sur les informations ni sur la rétractation

- **Constat.** La proposition fait de chaque dossier de foyer une lettre de mission avec un particulier, client consommateur. Elle renvoie pourtant à W29-1 le code de la consommation :
  - R. 111-2 : assureur ou garant, ses coordonnées, couverture géographique, avant le contrat ;
  - L. 221-5 et L. 221-18 : rétractation d'une lettre signée à distance ou hors de l'établissement.
- Ces points ne sont pas écrits dans les règles.
- **Règle.** `organisation-du-travail.md`, « Décisions de l'éditeur » : « Règles légales et réglementaires : chaque point reçoit une décision de Claude, que PILIQI applique sans attendre. »
- **Source.** R. 111-2 connu par extrait seulement (Légifrance : 403). Son contenu est confirmé par la même recherche : assurance ou garantie, coordonnées de l'assureur, couverture géographique.
- **Correction.**
  - Écrire dès ce lot, dans « Lettre de mission », pour un client particulier : n° de TVA du cabinet, assureur et ses coordonnées, couverture géographique, champ vide signalé avant la signature. Pour une lettre signée à distance ou hors du cabinet, écrire le délai de rétractation et la demande expresse de commencer avant sa fin.
  - Le tout est marqué décision de Claude. W29-1 reste pour la relecture sur Légifrance.

### N8 · Débours : conditions du BOFiP incomplètes, et règle plus stricte que sa source sans le dire

- **Constat.** « une ligne « Débours » ne vaut que pour une somme payée [...] sous le mandat de débours de sa lettre de mission », avec la source « BOI-TVA-BASE-10-10-30, § 200 à 230 ».
- **Texte lu (version du 11/05/2022, en vigueur).**
  - Le § 220 demande un mandat « préalable et explicite », mais admet le mandat tacite « suffisamment vraisemblable ».
  - Il demande aussi que l'intermédiaire agisse « au nom du mandant » : le contrat, ou la facture du tiers, désigne le client.
- La règle ne reprend pas cette dernière condition. Exiger le mandat dans la lettre est un choix de PILIQI, pas la doctrine.
- Le compte de passage est déjà tenu : `4671` (`comptabilite.md` l. 68).
- **Correction.**
  - L'aide ajoute : « La pièce du tiers doit être au nom du client. »
  - L'exigence de la lettre porte la marque de Claude, distincte de la source.
  - À lire avec B2.

### N9 · QW29-5 b : facturer à la société la mission personnelle du dirigeant

- **Constat.** L'option b envoie la facture du foyer à la société du dirigeant, alors que la lettre est passée avec le dirigeant.
- **Sources.**
  - La facture désigne le client du contrat : décret n° 2012-432, art. 151, contrat avec « leur client » (lu) ; mentions de la facture, nom et adresse du client (CGI, ann. II, art. 242 nonies A).
  - Ordonnance n° 45-2138, art. 24 (lu) : les honoraires sont « exclusifs de toute autre rémunération indirecte, d'un tiers, à quelque titre que ce soit ». Lecture du relecteur : la société qui paie la mission de son dirigeant serait ce tiers.
  - La société paierait la dépense personnelle de son dirigeant.
- **Correction.** Retirer l'option b. Sinon, lui donner son avertissement : la facture va à qui signe la lettre ; une prise en charge par la société se décide hors de PILIQI, sous la responsabilité de la société.

### N10 · Forfait facturé en début de période : la source donnée n'est pas la doctrine

- **Constat.** La raison de `production-comptable-du-cabinet.md` l. 28 ne cite que service-public.fr (F23208, lu : « La facture peut également être émise en début de période »).
- **Doctrine lue.** BOI-TVA-DECLA-30-20-10-40, version du 13/08/2021 en vigueur :
  - § 1 : la facture s'émet « dès la réalisation » ;
  - § 70 : pour des encaissements successifs, le fait générateur et la facture arrivent à l'expiration de chaque période.
- `documents-de-vente.md`, « Factures répétées », règle déjà la période « à échoir » avec ces sources.
- **Correction.**
  - Citer les mêmes sources que les factures répétées (CGI, art. 289, I, 3 ; BOI-TVA-DECLA-30-20-10-40, § 10 et 70).
  - Dire que la facture imprime la période « du … au … » (CGI, ann. II, art. 242 nonies A).
  - Dire qu'avec l'option pour les débits, la TVA d'une mensualité facturée en début de période devient exigible à la date de la facture.

### N11 · W29-1 cite un décret non confirmé

- **Constat.** « décrets n° 2025-483 et n° 2025-506 ».
- Le décret n° 2025-483 du 30/05/2025 modifie le décret n° 2012-432, art. 134 (attestation d'assurance), en vigueur le 01/07/2025 (extrait).
- Le décret n° 2025-506 n'est pas confirmé : une recherche ne l'a pas trouvé, et Légifrance n'a pas pu être lu (403).
- **Correction.** Garder le numéro, marqué « non lu, à confirmer ». Ajouter l'art. 22 de l'ordonnance (B2).

### N12 · `CLAUDE.md` l. 107 : « sans caisse » se lit mal

- **Constat.** Texte proposé : « (dans un cabinet, il y facture, sans caisse) ».
- Un établissement d'un cabinet garde la caisse sécurisée et ses clôtures (`caisse-et-clotures.md` l. 16 et 17). Ce rappel, lu partout, peut être pris pour « sans caisse sécurisée ».
- **Correction.** « sans caisse personnelle, son registre sécurisé et ses clôtures restant ».

## Points vérifiés conformes

- **Le propriétaire qui vend d'office ne heurte pas la loi de la caisse.** BOI-TVA-DECLA-30-10-30, version du 25/03/2026, § 130 : « La condition de sécurisation ne vise pas à limiter les droits d'accès [...] mais à assurer que les enregistrements des règlements réalisés par toute personne qui accède au logiciel [...] soient mémorisés. » Les ventes restent au nom de qui les fait (`comptes-et-equipe.md` l. 92, nouvelle).
- **Aucune clôture ni aucun ticket Z propre à une caisse personnelle.** Les clôtures journalière, mensuelle et annuelle sont celles du « logiciel ou système de caisse » (§ 170). `caisse-et-clotures.md` l. 16 (une seule caisse par établissement) et l. 48 (ticket Z de l'établissement, même à zéro, dès sa première vente) ne changent pas. La donnée « numéro de la caisse » (§ 50) reste celle de l'établissement.
- **Caisse personnelle qui n'a rien enregistré.** « Fermer ma caisse » grisé (l. 40) et minuit qui ferme toute caisse (l. 38) ne changent pas ; rien n'est déclaré pour un jour sans opération (l. 48). Le transfert forcé ferme les caisses de l'ancien propriétaire avec la mention de la l. 38.
- **Attestation.** Elle est individuelle, au nom de l'assujetti (§ 370), par version majeure (§ 380). Elle ne dépend pas de qui vend. `caisse-et-clotures.md` l. 113 à 118 ne changent pas, volet 2 compris.
- **Conservation.** Aucun effacement touché (`conservation-et-effacements.md`). Les entrées déjà écrites de la case restent au journal d'audit, en ajout seul (`tables-de-la-base.md`, journal d'audit en lecture et ajout seuls).
- **Exigibilité.** Aucune ligne ne change l'exigibilité à l'encaissement des services ni l'option pour les débits. Les débours restent hors base et au compte de passage `4671` (BOI-TVA-BASE-10-10-30, § 200 ; `comptabilite.md` l. 68). Les frais refacturés portent la TVA de la prestation (§ 230).
- **Mention de l'Ordre.** Elle suit le titre (ordonnance, art. 18, lu). Le décret, art. 154, la dit obligatoire sur les imprimés (« Outre les mentions obligatoires énumérées à l'article 18 ») et range l'assureur et la police parmi les mentions permises (4°), comme la règle actuelle.
- **Contrat écrit avec chaque client.** Décret, art. 151 (lu) : la lettre du foyer est fondée.
- **Honoraires.** Ordonnance, art. 24 (lu) : honoraires « convenus par écrit [...] préalablement ». La mensualité au montant de la lettre, jamais partagée par PILIQI, est conforme.
- **CGI, ann. II, art. 242 nonies A.** La citation reste juste : l'ordonnance ne transfère au CIBS que « les dispositions législatives » de la TVA (BOFiP, ACTU-2026-00126, lu), et l'annexe II est réglementaire.
- **Isolation.**
  - Aucune ligne ne laisse vendre un compte au-delà de ses autorisations. Le propriétaire ne vend que dans les établissements de sa société, tant qu'il l'est (l. 92). L'ancien propriétaire n'a la vente que cochée (l. 38). Un compte d'un cabinet ne vend jamais chez un client. Lecture seule, validation et fermeture s'appliquent à lui (l. 36).
  - Aucune ligne ne nomme ni ne compte un autre établissement : « Vendeurs » et « À faire » restent ceux de l'établissement.

## Hors du lot (pour information)

- `usages-facturation-cabinets.md` dit : « La TVA est au livre II du CIBS depuis le 01/09/2026 ». C'est inexact. L'ordonnance n° 2026-671 du 27/07/2026 reporte l'entrée en vigueur au 01/01/2027. Les anciennes références au CGI restent utilisables jusqu'au 30/06/2028 (BOFiP, ACTU-2026-00126, 07/10/2026, lu).
- Les règles qui citent déjà le CIBS (`caisse-et-clotures.md` l. 67 et 117) restent justes comme loi à venir publiée. Aucune ligne de la proposition ne cite le CIBS.

## Sources et degré de lecture

- **Lus :**
  - BOI-TVA-DECLA-30-10-30, version du 25/03/2026 (§ 50, 130, 170, 370 à 390) ;
  - BOI-TVA-BASE-10-10-30, version du 11/05/2022 (§ 200 à 230) ;
  - BOI-TVA-DECLA-30-20-10-40, version du 13/08/2021 (§ 1, 10, 70) ;
  - BOFiP ACTU-2026-00126 ;
  - ordonnance n° 45-2138, art. 18, 20, 22 et 24, et décret n° 2012-432, art. 151 à 158 : recueils de l'Ordre (mars 2024 et janvier 2024) ;
  - service-public.fr F23208.
- **Par extrait :**
  - code de la consommation, R. 111-2 (Légifrance : 403) ;
  - décret n° 2025-483 ;
- **Non relus sur Légifrance (403) :** les articles de l'ordonnance et du décret dans leur version d'aujourd'hui. Ils sont à relire avant le lot (W29-1, que B2 et N11 complètent).

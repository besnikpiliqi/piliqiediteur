# Relevé 2 : compteurs et abonnement (pour la place « Stockage »)

Les chemins sont relatifs à `/home/user/piliqiediteur/.claude/rules/`.

Attention : les fichiers de règles décrivent encore les quatre formules. La carte et la case « Stockage » ne sont que dans `/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/carte/decision-editeur.md` (ci-après `decision-editeur.md`), dont la section « Chaque case dans une table de la base » prévoit une table de totaux de la place et une colonne `place_comprise_octets`. Ce relevé ne conçoit aucune table et n'écrit aucune règle.

- Décidé par l'éditeur : 1 Go compris, case de stockage sans limite, calcul de la place par le code, chaque case dans une table de la base.
- Proposé par Claude, non tranché : alerte à 80 %, refus à la place pleine, prix de 5 € HT (à confirmer), case retirée au mois suivant (option a de la page).

## (a) Compteurs et limites d'aujourd'hui

Dans le tableau, un renvoi `:N` seul désigne `abonnements-formules.md`.

| Sujet | Factures comptées | Comptes | Établissements |
|---|---|---|---|
| Ce qui est compris | 20 par mois, plus « factures en plus » (`abonnements-formules.md:19,33`) | 1, 2 ou 3 en plus du propriétaire (`:19,37`) | 1 (`:19,36`) |
| Ce qui compte | factures émises et reçues de toute la société ; jamais les avoirs, tickets, devis, factures de PILIQI, ni un jour de suspension ; le compte ne baisse jamais (`:39`) | chaque compte, suspendu compris, chaque jour d'existence ; pas si tous ses établissements sont fermés ou cédés ; le membre d'un cabinet toujours (`:37-38`) | établissements ouverts, non suspendus par l'éditeur (`:36` ; `abonnements.md:26-31`) |
| Écriture et lecture | dans la transaction, sous le verrou de la série, table de totaux par jour (établissement, ou société pour « À attribuer ») (`abonnements-formules.md:40` ; `vitesse-et-tables-de-totaux.md:18`) | lu par jour par la tâche du mois (`abonnements.md:92`) ; aucun texte lu ne dit où il s'écrit | `periodes_activite` (`vitesse-et-tables-de-totaux.md:91`) |
| Au dépassement | rien ne s'arrête ; 0,30 € HT par facture au-delà ; plus de 480 factures en plus : sur devis, la société gardant sa formule d'ici là (`abonnements-formules.md:33-35`) | ajouté le jour même, sans rien bloquer ; la création ne montre aucun prix (`:37-38`) | ajouté le jour même, sans rien bloquer (`:36`) ; prix dit à la création (`abonnements.md:34`) |
| Alertes | 80 %, nombre atteint, première au-delà : « À faire » de l'espace de la société, bandeau de la page « Abonnement », un e-mail par seuil et par mois ou année payée (`abonnements-formules.md:41`). Aucune cloche citée | cloche et « À faire » du seul propriétaire : « Un compte de plus : … » (`:38`). Aucun e-mail cité | aucune alerte citée ; « Compté ce mois » dans la liste des établissements (`vitesse-et-tables-de-totaux.md:91`) |
| Qui voit | propriétaire (avec « Prendre plus de factures ») et administrateur de tous les établissements (sans bouton, « Seul le propriétaire change la formule et les options. »), eux seuls (`abonnements-formules.md:41`) | propriétaire et administrateur de tous les établissements (page « Abonnement ») (`abonnements.md:36-37`) | idem |

Règles communes :
- Page « Abonnement » : propriétaire (tous les gestes) et administrateur de tous les établissements (lecture seule) ; les autres : « Cette page n'est pas ouverte à votre compte. » (`abonnements.md:36-37` ; `comptes-et-equipe.md:101`).
- Aucun écran d'un établissement ne montre l'abonnement, une facture de PILIQI ni le moyen de paiement ; seul le bandeau de lecture seule, sans montant ni nom d'un autre établissement (`abonnements.md:37`). « À faire » : jamais dans un établissement (`tableau-de-bord.md:59`).
- Ni impayé, ni suspension, ni nombre de factures, ni baisse ne bloquent jamais la réception des factures, les consultations, les téléchargements, l'export, le départ, les effacements, l'équipe (`abonnements.md:74`).
- E-mails de l'abonnement : aux comptes de la société ; ils ne nomment un établissement qu'à qui voit toute la société (`abonnements.md:75`).
- Changer la formule ou les options : propriétaire seul, double authentification, jeton, journal d'audit, e-mail (`abonnements-formules.md:43`).

Date d'effet, et ce que cache une baisse :
- Hausse : le jour même. Baisse : le 1er du mois suivant (chaque mois) ou à la fin de l'année payée, annulable (`abonnements-formules.md:42,48`). Carte, proposition : « fonction ajoutée : tout de suite ; retirée : au mois suivant » (`decision-editeur.md`), sans mot sur le paiement à l'année.
- Compte retiré : arrêt après son dernier jour, à l'année à la fin de l'année payée (`abonnements-formules.md:37`).
- « Baisser n'efface rien » : ce qui n'est plus pris se lit, se télécharge et s'exporte ; certains écrans se cachent, la comptabilité passe en lecture seule (`abonnements-formules.md:44`).
- Menus : seules les fonctions de la formule ; après baisse, une entrée reste en lecture tant qu'elle a à lire (`abonnements-formules.md:30`).
- Hors formule : « Cette fonction est dans la formule [nom]. », y compris dans un établissement, le bouton « Changer votre formule et vos options » pour le seul propriétaire ; refus sans rien écrire ; lu dans la transaction de l'écriture ; tâche en file arrêtée (`abonnements-formules.md:31`).
- Un prix plus haut ou moins de comptes ou de factures compris : nouvelle formule datée, annoncée trois mois avant (`abonnements.md:23-25,82`). Prix gardés douze mois (`abonnements-formules.md:47`).

## (b) Lectures hors portée pour un total de toute la société

- Liste fermée des lectures permises, chacune explicite, filtrée, limitée et testée (`isolation-et-lectures.md:57` et suivantes ; abonnements : `isolation-et-lectures.md:79`).
- Une donnée qui dit quelque chose des autres établissements (un nombre) ne se montre qu'au propriétaire et à l'administrateur de tous les établissements (`isolation-et-lectures.md:24`).
- Factures comptées : la tâche du mois lit le compte par établissement et pour la société, par jour (`abonnements.md:92`) ; la vue de la société n'additionne que les établissements où la personne voit tous les documents (`vitesse-et-tables-de-totaux.md:18`).
- Précédents les plus proches (un total de la société fait refuser un geste dans un établissement, sans montant ni autre établissement) :
  - seuil OSS de 10 000 € : avertissement à 8 000 € et refus, le cumul ne se lisant que dans l'espace de la société (`isolation-espace-de-la-societe.md:29`) ;
  - franchise en base : seul le refus dans l'établissement (`isolation-espace-de-la-societe.md:32`).
- Un total de place par société serait nouveau à trois endroits : la liste des lectures permises ; l'exception des tables de totaux de société (`vitesse-et-tables-de-totaux.md:18`) ; « Abonnements : aucune table de totaux, hors le compte des factures » (`vitesse-et-tables-de-totaux.md:89`).
- Contrôle de chaque nuit applicable à tout total : comparaison aux lignes enregistrées, reprise sous verrou (`vitesse-et-tables-de-totaux.md:19`). Verrou d'une ligne : droit de la modifier requis (`tables-de-la-base.md:164-166`).

## (c) Cabinets : qui paie, qui voit, à quelle société sont les fichiers

Règles actuelles. L'abonnement des cabinets est à une étude à part (`decision-editeur.md`, `W28-abonnement/`).

- Chaque société paie le sien : le cabinet ses établissements et ses membres (comptes), le client le sien ; aucune facture ne parle d'une autre société (`abonnements.md:32` ; `cabinets.md:97`).
- Le propriétaire du cabinet voit « Abonnement » et les « À faire » de l'abonnement dans l'espace du cabinet (`tableau-de-bord.md:91` ; `ecrans.md:102`). Les membres n'ont pas la page (`ecrans.md:100`).
- Le cabinet lié et l'expert-comptable déclaré ne voient rien de l'abonnement de leur client (`abonnements.md:38`), ni le motif d'une suspension (`administration-de-l-editeur.md:60`).

La règle qui désigne le propriétaire d'un fichier est le `societe_id` de la ligne, jamais l'auteur du dépôt (`isolation-et-lectures.md:44,46`). Le rattachement à la place d'une société est une déduction : aucune règle ne parle de place.

| Fichier | Déposé par | Société propriétaire | Source |
|---|---|---|---|
| Dépôt, même en réponse à une demande du cabinet | client | client | `isolation-et-lectures.md:44,46` |
| Réponse à une question sur une pièce (pièce jointe) | client | client | `isolation-et-lectures.md:35` ; `echanges-cabinet-client.md:27` |
| Pièces jointes du cabinet dans les fils, demandes et questions du dossier | cabinet | cabinet | `isolation-et-lectures.md:44` ; `echanges-cabinet-client.md:27` |
| Pièces jointes du client dans ces mêmes fils et demandes | client | cabinet : déduit de `isolation-et-lectures.md:44,46`, à confirmer (aucun texte ne les nomme) | `isolation-et-lectures.md:44,46` |
| Échanges de l'expert-comptable déclaré | expert ou société | société cliente | `echanges-cabinet-client.md:23` |
| Charge et pièce saisies par le cabinet chez le client | cabinet | client (charges de la société) | `isolation-et-lectures.md:33` ; `isolation-espace-de-la-societe.md:50,64` |
| Paie et juridique sous partage | cabinet ou société | client, gardés à la fin du lien | `isolation-cabinets.md:29,79` ; `missions-du-cabinet.md:18,20` |
| Production du dossier (dont dossier non lié) | cabinet | cabinet | `isolation-et-lectures.md:36` ; `missions-du-cabinet.md:18` |
| Copies faites par une tâche : FEC remis, estimation, note de conseil, projet de décision, copie des échanges à la fin du lien | tâche de PILIQI | client (le fichier existe aussi chez le cabinet) | `isolation-cabinets.md:68,70,78` |
| Rattachement d'une déclaration : échanges et pièces jointes copiés dans le dossier | tâche | cabinet (copie), la société gardant les siens | `isolation-cabinets.md:67` |

- Les échanges « Paie » et leurs pièces ne se lisent que par des comptes désignés (`isolation-cabinets.md:55`) : une liste de fichiers « qui occupe la place » les révélerait.
- Les échanges se gardent dix ans ; un dépôt retiré garde son fichier dix ans (`echanges-cabinet-client.md:27-28`).

## (d) Espace de l'éditeur

- Hors ouverture, la fiche d'une société ne montre jamais un montant ni un nombre de documents (`administration-de-l-editeur.md:46`).
- De l'abonnement : formule, paiement, établissements, comptes, nombre de factures choisi, dates, état ; jamais le nombre de factures d'un mois ni un montant ; seules les factures de PILIQI donnent le nombre au-delà (`administration-de-l-editeur.md:97`).
- Statistiques : jamais par société, aucune table du site, « moins de 10 » sous 10 (`administration-de-l-editeur.md:68-69,93` ; `vitesse-et-tables-de-totaux.md:96`). Elles ne se lisent que par l'administrateur de l'éditeur (`administration-de-l-editeur.md:71`).
- Formule propre à une société : deux opérateurs ; fixe prix, factures comprises, prix au-delà et options (`administration-de-l-editeur.md:30,32`). Aucune place n'y figure.
- Suspension par l'éditeur : société ou établissement, deux opérateurs, motif fermé, mise en demeure de huit jours ; établissement en lecture seule ; jours non comptés (`administration-de-l-editeur.md:54-58`). Aucun motif « place dépassée ». Impayé : `administration-de-l-editeur.md:59`.
- Par analogie (déduction, aucun texte) : l'éditeur ne lirait pas la place utilisée d'une société.

## Points à trancher ou à écrire

Conflits avec l'existant :
1. Aucun compteur ne bloque aujourd'hui (`abonnements-formules.md:35,36,38`). La place serait le premier à refuser un geste pour dépassement : `abonnements.md:74` est à compléter.
2. Un refus qui « propose Stockage » dans un établissement parle de l'abonnement et révèle une consommation de toute la société, donc d'autres établissements (`abonnements.md:37` ; `isolation-et-lectures.md:24`). Modèle possible : `abonnements-formules.md:31` (message à tous, bouton au seul propriétaire), sans total ni pourcentage hors propriétaire et administrateur de tous les établissements.
3. Un dépôt du cabinet ou de l'expert chez un client dont la place est pleine : le refus ne doit rien révéler de l'abonnement (`abonnements.md:38`). Inversement, si une pièce jointe du client dans un fil compte au cabinet (à confirmer, tableau (c)), elle tomberait sur la place du cabinet, et son refus révélerait au client l'abonnement du cabinet.
4. Le compte des factures ne baisse jamais (`abonnements-formules.md:39-40`) ; la place peut baisser, mais presque pas par un geste de la société. Un fichier retiré ou remplacé, comme un dépôt retiré, se garde dix ans (`conservation-et-effacements.md:21` ; `achats-et-stock.md:30` ; `echanges-cabinet-client.md:28`). Seuls libèrent : la suppression d'un brouillon ou d'une charge non validée (`conservation-et-effacements.md:46`), les effacements à terme (fichier d'import à 30 jours, `conservation-et-effacements.md:26` ; exercice de plus de dix ans, `conservation-et-effacements.md:44`) et le départ (`conservation-et-effacements.md:52`). Une société pleine n'a donc presque aucun moyen de faire de la place : le message de refus doit en tenir compte.
5. « Se valide dès la pièce déposée » vaut pour une charge (`charges-et-tva.md:29`), pas pour un achat ni un avoir fournisseur, qui se valident sans pièce et restent « pièce du fournisseur manquante » (`achats-et-stock.md:25`).

Non réglé par aucun texte :
6. Retrait de « Stockage » avec plus de 1 Go utilisé ; le plus proche est « Baisser n'efface rien » (`abonnements-formules.md:44`). Date d'effet à l'année.
7. Quels fichiers comptent. Nommés par l'éditeur : achats, avoirs fournisseurs, charges et notes de frais, dépôts pour le comptable, documents des fournisseurs. Non nommés (`emails-audit-fichiers.md:83-92`, `missions-du-cabinet.md:20`) : livre de police, chantiers (certification, PV, opposition), attestation d'assurance, fiche de stock, logo, carte grise, relevés bancaires, imports, paie, messages, comptes rendus et accusés, « e-mails reçus », pièces de la vérification (effacées à la décision, avant tout abonnement). Au livre de police, le rachat s'inscrit sans le bon signé, qui se joint ensuite (`livre-de-police-et-occasion.md:40` ; contrat de dépôt de même, `livre-de-police-et-occasion.md:82`), et les photos sont facultatives : un refus laisserait manquer une pièce à garder, sans bloquer l'inscription. L'attestation d'assurance se joint aux devis et factures de travaux soumis à la décennale (`hebergement-chantiers-location.md:93`).
8. Copies faites par PILIQI : photo nettoyée, JPEG d'un HEIC, PDF de photos (`emails-audit-fichiers.md:93,97,98,99,102`) ; copies écrites chez le client par une tâche (`isolation-cabinets.md:68,70,78`) : comptent-elles, peuvent-elles être refusées ?
9. Facture reçue importée en charge : la facture jointe comme pièce (`facture-electronique.md:45,50`) ne doit ni compter ni être refusée.
10. 1 Go : nombre exact d'octets ; place comprise portée par la formule datée (une baisse serait une hausse au sens de `abonnements.md:24-25`) ; formule propre à une société (`administration-de-l-editeur.md:32`).
11. Alerte à 80 % : canaux et destinataires à reprendre de `abonnements-formules.md:41` ; « un e-mail par seuil et par mois » n'a pas de sens pour un stock (quand réalerter après être redescendu ?).
12. Concurrence : deux dépôts simultanés près de la limite ; le moment naturel du compte est la transaction où le fichier accepté rejoint sa pièce (`emails-audit-fichiers.md:102`), mais le refus des limites actuelles se fait avant l'envoi (`emails-audit-fichiers.md:99`). Test du groupe `concurrence`, jeton du dépôt (`demandes-repetees.md:25,27,29`), contrôle de nuit (`vitesse-et-tables-de-totaux.md:19`).
13. Établissement fermé ou cédé : ses fichiers restent à la société d'origine (`societe-et-etablissements.md:107`) et occuperaient toujours sa place.
14. Cabinet : sa propre case « Stockage » et son 1 Go (étude `W28-abonnement/`).

Limites déjà en règle : 10 Mo par fichier, dix par envoi (`emails-audit-fichiers.md:99,101`) ; logo 1 Mo (`emails-audit-fichiers.md:88`) ; import 5 Mo (`emails-audit-fichiers.md:92`) ; stockage objet, verrou de dix ans (`securite-du-code.md:34-42`).

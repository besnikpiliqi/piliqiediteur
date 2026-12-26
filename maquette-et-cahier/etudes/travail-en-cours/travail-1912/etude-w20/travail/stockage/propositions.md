# Place des documents et fonction « Stockage » : propositions de règles

Texte exact à écrire dans `.claude/rules/` (et une ligne du tableau de `CLAUDE.md`). Les lignes « ancien » ont été lues dans les fichiers tels qu'ils sont au commit fd76b5d0 (caisse de l'établissement comprise). Chaque changement en place remplace une seule ligne, sans saut de ligne ajouté ; les autres lignes s'ajoutent à la fin de leur fichier. Appliquées sur des copies (`copies-verifiees/`), toutes les tailles restent sous 40 000 caractères (`python3 -I`) et chaque fichier garde ses numéros de ligne.

## Ce que décident ces règles, en bref

- Place : le forfait comprend 1 Go (décision de l'éditeur) = 1 073 741 824 octets, valeur datée de la table des prix (`place_comprise_octets`), jamais écrite dans le code ; « Stockage » ôte la limite ; une seule place pour toute la société.
- Ce qui compte : une liste fermée, celle de la case « Stockage » (pièces et documents joints des achats et avoirs fournisseurs, pièces des charges et notes de frais, fichier joint à une écriture, documents d'une fiche de fournisseur, dépôts et pièces jointes des échanges gardés par la société). Tout le reste ne compte jamais et ne se refuse donc jamais faute de place : documents faits par PILIQI et leurs copies, factures électroniques reçues (même importées en charge), fichiers prêts à télécharger, imports, relevés, pièces de la vérification, et tout fichier que demande la loi ou un geste jamais bloqué (livre de police, casse, assurance, chantiers, carte grise, logo, paie, juridique, accusés).
- Mesure : la taille de l'original (gardé octet pour octet), mesurée par le serveur, notée sur la ligne du fichier avec « compte ou non », d'après le geste qui l'a reçu, sans jamais changer. Les copies faites par PILIQI (photo nettoyée, JPEG d'un HEIC, PDF des photos) ne comptent pas.
- Contrôle : à l'envoi, dans la transaction qui l'enregistre, sous le verrou de la ligne de la société dans `place_documents` (pris en dernier) : place utilisée + tout l'envoi comparé à la place comprise ; refus de tout l'envoi s'il dépasse (sans « Stockage »), sinon ajout. Égal à la place comprise : accepté. Aucun verrou pendant l'antivirus ni l'écriture dans le stockage objet.
- Baisse : seulement quand un fichier compté s'efface (refusé par ses contrôles, brouillon ou charge non validée supprimés, exercice effacé au bout de dix ans, départ). Un fichier retiré ou remplacé reste compté.
- Vérification de chaque nuit : une société à la fois, sous le même verrou, somme des tailles des fichiers qui comptent (gardés ou encore en contrôle), écart corrigé, écrit aux journaux du système, message de 30 jours sur la page « Abonnement ».
- Alertes : 80 % et premier envoi refusé, une fois par seuil, réarmées sous 80 % ou à la prise de « Stockage » ; « À faire », cloche, bandeau, e-mail ; propriétaire (bouton « Prendre « Stockage » ») et administrateur de tous les établissements (sans bouton) seulement.
- Écrans : la page « Abonnement » seule (barre et chiffres) ; dans un établissement, aucun chiffre pour personne, même le propriétaire, seulement le refus d'un envoi (avec « Prendre « Stockage » » pour le propriétaire) ; les chiffres d'un refus seulement dans l'espace de la société ; l'éditeur ne voit qu'une somme de toutes les sociétés dans ses statistiques.
- « Stockage » : le propriétaire seul la prend (le jour même) ou la retire (fin du mois, au calendrier du siège ; à l'année, fin de l'année payée) ; au-dessus de 1 Go, le retrait n'efface rien, les dépôts qui comptent se refusent, en pratique pour toujours ; la confirmation le dit avant, et une alerte propre part à sa fin.
- Cabinet : même compte, aucun refus ni alerte tant que son abonnement à part ne fixe pas sa place ; ce qu'il dépose chez un client compte chez le client.

## Où le texte de la tâche ne collait pas aux règles (corrigé dans les propositions)

- « Taille après réenregistrement » : l'original se garde octet pour octet (emails-audit-fichiers.md, « Le fichier reçu se garde tel quel ») ; c'est sa taille qui compte, les copies faites par PILIQI ne comptant pas.
- « Ce qui arrive à un achat sans sa pièce » : un achat se valide déjà sans sa pièce, « pièce du fournisseur manquante » (achats-et-stock.md, « Une facture d'achat ou un avoir fournisseur saisi à la main ») ; seule la charge attend sa pièce (charges-et-tva.md, « La pièce (PDF, JPEG, PNG) ») ; la TVA d'un achat « Facture à recevoir » attend sa facture.
- « La place ne repasse jamais sous 1 Go » : presque, mais pas jamais ; un brouillon ou une charge non validée supprimés, un exercice effacé au bout de dix ans et le départ rendent de la place ; le message du retrait dit « ne redescendra presque jamais », et aucun écran ne propose d'effacer pour faire de la place.
- « Retrait au mois suivant » : à l'année, à la fin de l'année payée, comme toute baisse.
- « Dépôts d'un client ou d'un fournisseur » : aucun client ni fournisseur ne dépose de fichier dans PILIQI ; les seuls déposants extérieurs à la société sont son cabinet lié et son expert-comptable déclaré (règle « Refus faute de place ») et le demandeur d'une récupération (pièces de l'éditeur, hors place).
- Verrou « de la ligne de la société » : la ligne de la société dans `place_documents`, jamais la ligne de `societes`, qu'un verrou `FOR UPDATE` empêcherait d'être référencée par toute insertion (ventes comprises).
- Compte au moment où le fichier rejoint sa pièce : impossible de refuser un envoi de dix fichiers en entier (chaque fichier rejoint sa pièce après son antivirus) ; le compte se fait donc à l'envoi, et le fichier refusé ou sans réponse rend sa place.

## Chaque sorte de fichier, une par une

| Repère | Fichier | Place | Raison |
|---|---|---|---|
| E1 | Pièce d'un achat saisi à la main | compte | case « Stockage » ; l'achat se valide sans elle |
| E2 | Pièce d'un avoir fournisseur | compte | case « Stockage » |
| E3 | « Joindre la facture » d'un achat « Facture à recevoir » | compte | case ; sa TVA attend la facture, une facture reçue par la plateforme sert de pièce sans compter |
| E4 | Page oubliée ou copie lisible ajoutée | compte | partie de la pièce |
| E5 | Documents joints d'un achat (bon de commande, de livraison, PV, échange) | compte | « avec leurs pièces » |
| E6 | Pièce d'une charge, note de frais | compte | case « Stockage » ; la charge attend sa pièce |
| E7 | Récépissé d'une déclaration de déménagement | hors place | livre de police, obligation |
| E8 | Bon de rachat signé | hors place | livre de police, obligation |
| E9 | Photos d'un objet racheté | hors place | livre de police, obligation |
| E10 | Contrat de dépôt signé | hors place | livre de police |
| E11 | Document de restitution signé | hors place | livre de police |
| E12 | Pièces d'une fiche de casse ou de don | hors place | exigées pour la destruction ou le don |
| E13 | Attestation d'un don | hors place | exigée pour le don |
| E14 | Inventaire d'ouverture importé (CSV) | hors place | fichier d'import |
| E15 | Import CSV de clients, services, articles | hors place | fichier d'import, effacé à 30 jours |
| E16 | « Document signé » d'un devis | hors place | preuve de l'accord, devis jamais bloqué |
| E17 | Pièce d'une rétractation | hors place | obligation du code de la consommation |
| E18 | Copie de la mention de certification | hors place | chantiers, obligation |
| E19 | Attestation annuelle d'opérateur d'un client | hors place | chantiers, autoliquidation |
| E20 | Procès-verbal de réception | hors place | chantiers |
| E21 | Lettre d'opposition à la retenue de garantie | hors place | chantiers |
| E22 | Preuve d'une vente hors de France | hors place | preuve de l'exonération de TVA |
| E23 | Logo de l'établissement | hors place | 1 Mo au plus, sert aux documents |
| E24 | Avoir d'un fournisseur sur une charge validée | compte | pièce d'une charge |
| S1 | Récépissé de la déclaration préalable | hors place | bloquerait tout rachat |
| S2 | Documents d'une fiche de fournisseur | compte | « documents de vos fournisseurs » |
| S3 | Import CSV de fournisseurs | hors place | fichier d'import |
| S4 | Attestation d'assurance décennale | hors place | bloquerait devis et factures de travaux |
| S5 | Carte grise | hors place | bloquerait un trajet |
| S6 | Relevé bancaire importé | hors place | fichier texte d'import |
| S7 | Bilan d'ouverture importé | hors place | fichier d'import |
| S8 | Fichier joint à une écriture | compte | justificatif comme une pièce d'achat ; évite qu'une pièce passe hors place par une écriture |
| S9 | Pièces jointes d'une justification de la révision | compte chez le cabinet | fichier que son équipe dépose dans un dossier ; sans refus tant que son abonnement est à décider |
| S10 | Accusé d'un dépôt noté (liasse, greffe) | hors place | accusé |
| S11 | Compte rendu du partenaire EDI | hors place | fichier d'un système |
| S12 | Accusé DGFiP d'une CA3 notée | hors place | accusé |
| S13 | Attestation de dépôt OSS | hors place | accusé |
| S14 | Pièce d'un réglage fiscal daté | hors place | réglage fiscal |
| S15 | Facture électronique reçue et fichiers de la plateforme | hors place | jamais bloquée |
| S16 | Pièces de la vérification de la société | hors place | avant l'abonnement, effacées à 30 jours |
| S17 | Décision des associés signée | hors place | obligation |
| S18 | Pièce de la 2777 | hors place | déclaration |
| S19 | Pièces de paie | hors place | paie et DSN, obligation |
| S20 | Dépôts du client dans les échanges | compte | « documents déposés pour votre comptable » |
| S21 | Pièces jointes d'une réponse à une question sur une pièce | compte | idem |
| S22 | Récépissé d'une formalité | hors place | accusé |
| S23 | Décision de justice jointe | hors place | obligation |
| C1 | Pièces jointes du cabinet dans ses échanges | compte chez le cabinet | sans refus tant que son abonnement est à décider |
| C2 | Échanges de l'expert-comptable déclaré | compte chez la société | tables de sa déclaration, données de la société |
| C3 | Vigilance anti-blanchiment | hors place | obligation |
| C4 | Lettre de mission signée | hors place | obligation |
| C5 | Attestation d'inscription à l'Ordre | hors place | vérification |
| C6 | Preuve de la qualité d'un membre | hors place | vérification |
| C7 | Pièce d'un paiement sous mandat | hors place | mission, obligation |
| C8 | Documents d'un dirigeant et du foyer fiscal | hors place | mission |
| C9 | Pièce d'une déclaration complémentaire | hors place | déclaration |
| C10 | Pièces d'écritures d'un dossier | compte chez le cabinet | fichiers que son équipe dépose dans ses dossiers ; sans refus |
| C11 | Accusé d'un dépôt noté par le cabinet | hors place | accusé |
| C12 | Factures d'autres plateformes pour un dossier non lié | hors place | factures électroniques |
| C13 | E-mails reçus | hors place | lot à part, non décidé |
| C14 | Estimations, notes et projets du cabinet | hors place | faits par PILIQI ou travaux du cabinet |
| D1–D3 | Pièces de l'éditeur (récupération, acte à deux, réquisition) | hors place | aucune société |
| P1–P29 | Documents faits par PILIQI, fichiers prêts, exports, sauvegardes, copies dérivées | hors place | faits par PILIQI |

## Points à reprendre ailleurs

- « Fichier joint à une écriture » compte dans ces règles (pour qu'une pièce d'achat ne passe pas hors place par une écriture), mais n'est pas dans les lignes de la case « Stockage » de la page v9 montrée à l'éditeur : la page doit l'ajouter (« Documents déposés pour votre comptable ou joints à vos écritures »), ou la règle le retirer.
- Une entrée vise `CLAUDE.md` (ligne 85 du tableau), hors de `.claude/rules`.
- Base : commit fd76b5d0 ; toute entrée dont l'« ancien » ne correspond plus se refait à la main sur le texte de HEAD.

## Tables et code à prévoir (pour le plan)

- `place_documents` (société) : une ligne par société, née dans la fonction qui crée la société ; place utilisée en octets (`bigint`, contrainte ≥ 0), état des deux alertes.
- Sur chaque table de fichiers reçus : taille en octets (`bigint`) et « compte dans la place » (booléen), écrits à la réception, jamais changés ; un index partiel des fichiers qui comptent, pour la vérification de chaque nuit. Quatre tables n'ont aujourd'hui qu'un chemin de fichier, sans taille (`ca3_societe.accuse_chemin`, `dsn_societe.compte_rendu_chemin`, `distributions.decision_justice_chemin`, `lignes_distribution.piece_2777_chemin`) : toutes hors place, la colonne de taille y sert seulement au journal.
- Deux fonctions de la base, `SECURITY DEFINER` : ajouter un envoi (rend oui ou non et note le seuil franchi, l'alerte partant après la transaction) et retirer un fichier effacé (jamais bloquant : sous zéro, la place s'arrête à zéro et l'écart va aux journaux du système) ; politiques du rôle des migrations `FOR SELECT` et `FOR UPDATE` (et `WITH CHECK` limité à la société du contexte) sur `place_documents`.
- Aucune ligne d'envoi pour un envoi refusé faute de place : seuls le journal d'audit et le seuil de la place pleine (noté par la fonction de la base) s'écrivent.
- `tarifs_abonnement.place_comprise_octets` (table datée des prix) et la ligne `stockage` des fonctions de la carte, lues par la garde commune dans la transaction de l'envoi.
- Quand la carte réécrira la ligne 68 de `CLAUDE.md` (« Abonnements, suite »), y ajouter « place comprise et « Stockage » ».

## Propositions, fichier par fichier

### vitesse-et-tables-de-totaux.md

**Ligne 18, changée en place** : La place utilisée est une table de totaux de la société : elle entre dans la liste fermée des exceptions.

Ancien :

>   - Chaque table de totaux est une table d'établissement (`BelongsToEtablissement`, clés composées), sauf `totaux_temps_jour`, table du cabinet (`BelongsToSociete`, ci-dessous, « `totaux_temps_jour` (table du cabinet »), `lignes_a_lettrer`, table de la société, ou du cabinet pour un dossier (ci-dessous, « `lignes_a_lettrer` (table de la société »), et le compte des factures par jour, table de l'établissement, ou de la société (`BelongsToSociete`) pour une facture reçue « À attribuer » (`abonnements-formules.md`, « Le compte s'écrit dans la transaction ») ; la vue de la société n'additionne que les établissements où la personne voit tous les documents (décision de Claude, option recommandée ; compte des factures : décision de l'éditeur).

Nouveau :

>   - Chaque table de totaux est une table d'établissement (`BelongsToEtablissement`, clés composées), sauf `totaux_temps_jour`, table du cabinet (`BelongsToSociete`, ci-dessous, « `totaux_temps_jour` (table du cabinet »), `lignes_a_lettrer`, table de la société, ou du cabinet pour un dossier (ci-dessous, « `lignes_a_lettrer` (table de la société »), `place_documents`, table de la société (`BelongsToSociete`, ci-dessous, « `place_documents` (table de la société »), et le compte des factures par jour, table de l'établissement, ou de la société (`BelongsToSociete`) pour une facture reçue « À attribuer » (`abonnements-formules.md`, « Le compte s'écrit dans la transaction ») ; la vue de la société n'additionne que les établissements où la personne voit tous les documents (décision de Claude, option recommandée ; compte des factures : décision de l'éditeur).

**Ligne 61, changée en place** : Sinon la ligne dirait qu'aucune table de totaux ne touche les pièces.

Ancien :

>   - Pièces et fournisseurs (décision de Claude) : aucune table de totaux, et aucune liste ni aucun compteur ne lit un fichier ;

Nouveau :

>   - Pièces et fournisseurs (décision de Claude) : aucune table de totaux, hors `place_documents` (ci-dessous, « `place_documents` (table de la société »), et aucune liste ni aucun compteur ne lit un fichier ;

**Ligne 89, changée en place** : La page « Abonnement » lit la place ; un établissement ne la lit jamais.

Ancien :

>   - Abonnements (décision de Claude ; voir « Abonnements ») : aucune table de totaux, hors le compte des factures (ci-dessus, « Chaque table de totaux est une table ») ; chaque lecture filtre par la société, et aucun écran d'un établissement ne lit l'abonnement ;

Nouveau :

>   - Abonnements (décision de Claude ; voir « Abonnements ») : aucune table de totaux, hors le compte des factures (ci-dessus, « Chaque table de totaux est une table ») et `place_documents` (ci-dessous, « `place_documents` (table de la société ») ; chaque lecture filtre par la société, et aucun écran d'un établissement ne lit l'abonnement ni la place utilisée ;

**Ligne 96, changée en place** : Les statistiques de l'éditeur lisent la somme de la place : la ligne qui dit ce qu'elles lisent la nomme.

Ancien :

>   - Espace de l'éditeur (décision de Claude ; voir « Administration de l'éditeur ») : aucune table de totaux ; une société se cherche par SIREN, SIRET ou identifiant sur leur unicité, par dénomination sur un index trigramme (`pg_trgm`), par l'adresse de connexion du propriétaire sur un index de sa forme en minuscules ; files, procédures, gestes, ouvertures et journaux sur des index partiels de leur état et de leur date ; les statistiques additionnent, pour les seuls jours affichés, les nombres de `totaux_ventes_jour` sur un index (jour) qui les couvre, et comptent sociétés, établissements et comptes sur l'index de leur état.

Nouveau :

>   - Espace de l'éditeur (décision de Claude ; voir « Administration de l'éditeur ») : aucune table de totaux ; une société se cherche par SIREN, SIRET ou identifiant sur leur unicité, par dénomination sur un index trigramme (`pg_trgm`), par l'adresse de connexion du propriétaire sur un index de sa forme en minuscules ; files, procédures, gestes, ouvertures et journaux sur des index partiels de leur état et de leur date ; les statistiques additionnent, pour les seuls jours affichés, les nombres de `totaux_ventes_jour` sur un index (jour) qui les couvre, et comptent sociétés, établissements et comptes sur l'index de leur état ; la place de toutes les sociétés s'additionne sur `place_documents`, par une fonction de la base.

**Ajout à la fin** : La table de la place, ses deux fonctions, son verrou et sa vérification de chaque nuit.

>   - `place_documents` (table de la société, `BelongsToSociete`, une ligne par société, sans établissement ; voir « E-mails, journal d'audit, téléchargements, fichiers reçus », « Place des documents déposés ») (décision de Claude, option recommandée) : la place utilisée en octets (`bigint`, jamais négative, par une contrainte de contrôle) et l'état de ses deux alertes ; la ligne naît dans la fonction qui crée la société et vit autant qu'elle, une ligne absente étant une erreur, jamais un zéro ; deux fonctions de la base, `SECURITY DEFINER`, la tiennent, « Stockage » pris ou non : l'une ajoute un envoi, rend oui ou non et note elle-même, sous le même verrou, le seuil qu'il franchit (80 % ou premier refus), dont l'alerte part après la transaction, dans le contexte de la société ; l'autre retire un fichier effacé sans jamais bloquer l'effacement, une place qui passerait sous zéro s'arrêtant à zéro, l'écart écrit aux journaux du système et repris la nuit ; chacune verrouille en dernier la ligne de la société du contexte (`FOR UPDATE`) et lève une erreur si elle ne touche aucune ligne, avec les politiques du rôle des migrations qu'elle demande (voir « Tables de la base ») ; chaque nuit, une société à la fois, sous le même verrou, la vérification compare la place à la somme des tailles des fichiers qui comptent, gardés ou encore en contrôle, lue sur un index partiel de chaque table de fichiers, corrige l'écart et l'écrit aux journaux du système ; pendant 30 jours, la page « Abonnement » dit « La place utilisée a été recomptée cette nuit depuis vos fichiers : un écart de [taille] a été corrigé. Vos fichiers n'ont pas changé. » ; une correction au-dessus de la place comprise n'efface rien.

### abonnements.md

**Ligne 74, changée en place** : La place pleine ne refuse que les dépôts qui comptent ; tout le reste de la liste continue.

Ancien :

>   - Ni un impayé, ni une suspension, ni le nombre de factures choisi, ni une baisse de formule ne bloque jamais : la clôture de caisse et le ticket Z, l'e-reporting, la réception des factures, l'accusé de réception d'une rétractation, la consultation et le téléchargement de tout document, registre et journal, et de ce qu'une baisse laisse lisible (voir « Abonnements · formules », « Baisser n'efface rien »), l'export complet, le départ et son attestation, la réponse à une demande d'une personne, les effacements à leur terme, la gestion de l'équipe et le paiement du reste dû ; la CA3 et les charges d'une société suspendue s'arrêtent, comme le dit « Société et établissements » (décision de Claude, option recommandée).

Nouveau :

>   - Ni un impayé, ni une suspension, ni le nombre de factures choisi, ni une baisse de formule, ni une place des documents pleine ne bloque jamais : la clôture de caisse et le ticket Z, l'e-reporting, la réception des factures, l'accusé de réception d'une rétractation, la consultation et le téléchargement de tout document, registre et journal, et de ce qu'une baisse laisse lisible (voir « Abonnements · formules », « Baisser n'efface rien »), l'export complet, le départ et son attestation, la réponse à une demande d'une personne, les effacements à leur terme, la gestion de l'équipe et le paiement du reste dû ; la CA3 et les charges d'une société suspendue s'arrêtent, comme le dit « Société et établissements » (décision de Claude, option recommandée).

**Ajout à la fin** : Lectures de la place hors de la portée courante, explicites et limitées.

> - La place des documents (voir « Abonnements · formules », « Place comprise ») : dans le panneau d'un établissement, et pour le cabinet lié et l'expert-comptable déclaré chez leur client, la fonction de la base qui ajoute un envoi ne rend que oui ou non, jamais la place utilisée ni la place comprise ; la page « Abonnement » lit la seule ligne de sa société ; la vérification de chaque nuit lit la liste des sociétés par la fonction qui liste ce qu'une tâche traite, puis travaille une société à la fois, dans son contexte ; les statistiques de l'éditeur n'en lisent, par une fonction de la base, qu'une somme de toutes les sociétés (voir « Administration de l'éditeur ») (décision de Claude, option recommandée).

### isolation-et-lectures.md

**Ligne 79, changée en place** : La vérification de chaque nuit et la somme de l'éditeur lisent hors de la portée courante.

Ancien :

>   - Abonnements (tâche de facturation du mois, notifications du prestataire d'encaissement, relances et suspension pour impayé, page publique des abonnements, page « Abonnement » et factures de PILIQI) : voir `abonnements.md`, dont chaque lecture fait partie de celles-ci (décision de Claude).

Nouveau :

>   - Abonnements (tâche de facturation du mois, notifications du prestataire d'encaissement, relances et suspension pour impayé, page publique des abonnements, page « Abonnement » et factures de PILIQI, place des documents et sa vérification de chaque nuit) : voir `abonnements.md`, dont chaque lecture fait partie de celles-ci (décision de Claude).

### tableau-de-bord.md

**Ligne 59, changée en place** : Les alertes de la place entrent dans l'« À faire » de l'abonnement, liste fermée.

Ancien :

>   - Abonnement, dans l'« À faire » de l'espace de la société, jamais dans un établissement, pour le propriétaire et l'administrateur qui a accès à tous les établissements (voir « Abonnements ») (décision de Claude) : moyen de paiement à ajouter avant le 15, carte qui expire, mandat révoqué ou caduc, facture de PILIQI en retard, suspension annoncée, changement de prix annoncé et, après la résiliation, plateforme agréée à désigner ; y entrent aussi, chacune pour les seuls comptes que sa règle nomme, les entrées de « Abonnements · formules » (seuils des factures : « À 80 % du nombre de factures du mois » ; renouvellement de l'année : « Passer à l'année prend effet » ; compte de plus : « Les comptes de membre d'un établissement cédé ») et de « Cabinets d'expertise comptable » (« [Cabinet] attend votre lien » : « Sur la page de son invitation » ; demande de rattachement hors de la Complète : « Une demande de rattachement reçue ») ; chaque entrée s'arrête quand son fait cesse, le bouton suivant la garde de son geste, que seul le propriétaire fait.

Nouveau :

>   - Abonnement, dans l'« À faire » de l'espace de la société, jamais dans un établissement, pour le propriétaire et l'administrateur qui a accès à tous les établissements (voir « Abonnements ») (décision de Claude) : moyen de paiement à ajouter avant le 15, carte qui expire, mandat révoqué ou caduc, facture de PILIQI en retard, suspension annoncée, changement de prix annoncé et, après la résiliation, plateforme agréée à désigner ; y entrent aussi, chacune pour les seuls comptes que sa règle nomme, les entrées de « Abonnements · formules » (seuils des factures : « À 80 % du nombre de factures du mois » ; seuils de la place des documents : « Alertes de la place » ; renouvellement de l'année : « Passer à l'année prend effet » ; compte de plus : « Les comptes de membre d'un établissement cédé ») et de « Cabinets d'expertise comptable » (« [Cabinet] attend votre lien » : « Sur la page de son invitation » ; demande de rattachement hors de la Complète : « Une demande de rattachement reçue ») ; chaque entrée s'arrête quand son fait cesse, le bouton suivant la garde de son geste, que seul le propriétaire fait.

### administration-de-l-editeur.md

**Ligne 69, changée en place** : L'éditeur paie le stockage objet : il voit le total, jamais une société.

Ancien :

>   - Aucune table du site ne les garde : la page des statistiques compte, pour les seuls jours affichés, les tickets, factures et avoirs des `totaux_ventes_jour` de tous les établissements, jamais un montant ni une ligne d'un vendeur, et les sociétés, cabinets, établissements (par territoire et par activité) et comptes sur l'index de leur état ; un nombre inférieur à 10 s'affiche « moins de 10 » ; aucun nombre ne se montre ni ne se garde par société ; elle ne lit ni une table de documents ni une table de totaux par client, vendeur ou produit, et sa lecture s'inscrit au journal de l'éditeur.

Nouveau :

>   - Aucune table du site ne les garde : la page des statistiques compte, pour les seuls jours affichés, les tickets, factures et avoirs des `totaux_ventes_jour` de tous les établissements, jamais un montant ni une ligne d'un vendeur, et les sociétés, cabinets, établissements (par territoire et par activité) et comptes sur l'index de leur état, et, par une fonction de la base, la place utilisée par toutes les sociétés, additionnée ; un nombre inférieur à 10 s'affiche « moins de 10 » ; aucun nombre ne se montre ni ne se garde par société ; elle ne lit ni une table de documents ni une table de totaux par client, vendeur ou produit, et sa lecture s'inscrit au journal de l'éditeur.

**Ligne 97, changée en place** : La fiche d'une société ne dit rien de son activité hors d'une ouverture.

Ancien :

> - De l'abonnement d'une société, la fiche montre sa formule, son paiement (chaque mois ou à l'année, jusqu'au …), ses établissements, ses comptes et son nombre de factures choisis, ses dates et son état, jamais le nombre de factures d'un mois ni un montant ; ses factures de PILIQI se lisent dans « Factures de PILIQI » de l'espace de l'éditeur (décision de Claude, option recommandée). Les factures et avoirs de PILIQI sont des pièces de l'éditeur ; ils se lisent dans « Factures de PILIQI », par tout opérateur, jamais par un compte limité à l'approbation (ci-dessus, « L'éditeur a toujours deux personnes »), avec leurs lignes, leurs montants et le nombre de factures au-delà qu'ils facturent ; c'est la seule donnée de l'activité d'une société que l'éditeur lit hors d'une ouverture (décision de Claude, option recommandée).

Nouveau :

> - De l'abonnement d'une société, la fiche montre sa formule, son paiement (chaque mois ou à l'année, jusqu'au …), ses établissements, ses comptes et son nombre de factures choisis, ses dates et son état, jamais le nombre de factures d'un mois, la place utilisée par ses documents ni un montant ; ses factures de PILIQI se lisent dans « Factures de PILIQI » de l'espace de l'éditeur (décision de Claude, option recommandée). Les factures et avoirs de PILIQI sont des pièces de l'éditeur ; ils se lisent dans « Factures de PILIQI », par tout opérateur, jamais par un compte limité à l'approbation (ci-dessus, « L'éditeur a toujours deux personnes »), avec leurs lignes, leurs montants et le nombre de factures au-delà qu'ils facturent ; c'est la seule donnée de l'activité d'une société que l'éditeur lit hors d'une ouverture (décision de Claude, option recommandée).

### CLAUDE.md

**Ligne 85, changée en place** : Le sommaire nomme la place, pour que son fichier se lise avant le lot qui la code.

Ancien :

> | E-mails, journal d'audit, téléchargement des documents par période, fichiers reçus | `emails-audit-fichiers.md` |

Nouveau :

> | E-mails, journal d'audit, téléchargement des documents par période, fichiers reçus et place des documents déposés | `emails-audit-fichiers.md` |

### emails-audit-fichiers.md

**Ajout à la fin** : Règle d'entrée : ce que mesure la place, d'où elle vient, quand elle se compare.

> - Place des documents déposés : le forfait comprend une place pour les fichiers que la société dépose (voir « Abonnements · formules », « Place comprise »), sans limite avec la fonction « Stockage » ; une seule place pour toute la société et tous ses établissements, mise à jour à chaque dépôt, qui se compare à la place comprise avant de s'enregistrer.

**Ajout à la fin** : Liste fermée, reprise des quatre lignes de la case « Stockage » ; le fichier joint à une écriture y entre pour qu'une pièce d'achat ne passe pas hors place par une écriture.

>   - Comptent, seuls : la pièce, les pages ajoutées et les documents joints d'un achat ou d'un avoir fournisseur, « Joindre la facture » compris ; la pièce d'une charge, d'une note de frais ou d'un avoir sur une charge ; le fichier joint à une écriture ; les documents d'une fiche de fournisseur ; les dépôts et les pièces jointes des échanges gardés par la société (dépôts, réponses aux questions sur ses pièces, échanges de l'expert-comptable déclaré) (décision de Claude, option recommandée).

**Ajout à la fin** : Tout ce qui n'est pas dans la liste fermée est hors place : aucune obligation légale ni aucun flux jamais bloqué ne dépend de la place.

>   - Ne comptent jamais, et ne se refusent donc jamais faute de place : les documents faits par PILIQI et leurs copies (PDF, copie nettoyée d'une photo, JPEG d'un HEIC, PDF des photos d'une facture papier, état d'un trajet) ; les factures électroniques reçues et les fichiers de la plateforme, même devenus la pièce d'une charge, et les factures de PILIQI ; les fichiers prêts à télécharger (documents par période, exports, export complet du départ) ; les fichiers d'import et les relevés bancaires ; les pièces de la vérification de la société ; tout autre fichier reçu, que demande la loi ou un geste qui ne se bloque jamais (livre de police, casse et don, assurance, chantiers, devis et rétractation, carte grise, logo, déclarations et accusés, paie, décisions des associés) (décision de Claude, option recommandée).

**Ajout à la fin** : Mesure : la taille de l'original, sur sa ligne ; les copies faites par PILIQI ne comptent pas.

>   - Chaque fichier reçu porte sur sa ligne, dès sa réception et sans jamais changer, sa taille en octets (`bigint`), celle de l'original gardé octet pour octet, mesurée par le serveur, jamais lue dans ce qu'annonce le navigateur, et s'il compte, d'après le geste qui l'a reçu, jamais d'après la table où il est rangé ; il compte une seule fois, à sa réception, sa reprise dans une charge, un achat ou une écriture ne comptant pas de nouveau ; retiré ou remplacé, il reste gardé dix ans et reste compté (décision de Claude, option recommandée).

**Ajout à la fin** : Comparaison et ajout dans la même transaction, sous le verrou de la ligne de la société : deux envois simultanés ne dépassent jamais la place ; un envoi de dix fichiers est accepté ou refusé en entier.

>   - Le contrôle se fait dans la transaction qui enregistre l'envoi, avant les contrôles de ses fichiers : la ligne de la société dans `place_documents` (voir « Vitesse et tables de totaux ») se verrouille en dernier, puis la place utilisée plus la taille de tous les fichiers de l'envoi qui comptent se compare à la place comprise, « Stockage » et la place comprise lus en vigueur ce jour-là dans cette transaction ; sans « Stockage », si elle la dépasse, tout l'envoi se refuse et rien ne s'écrit, hors la ligne du journal d'audit du refus et le seuil de la place pleine, que note la fonction de la base ; sinon ses fichiers s'enregistrent en contrôle et leur taille s'ajoute, une place égale à la place comprise passant ; aucun verrou ne se tient pendant l'écriture dans le stockage objet ni pendant l'antivirus, un envoi refusé effaçant aussitôt ses objets déjà écrits ; l'envoi porte son jeton et ne compte jamais deux fois (voir « Demandes répétées ») (refus de tout l'envoi : décision de Claude, option recommandée).

**Ajout à la fin** : Seuls les effacements de la liste fermée rendent de la place.

>   - La place ne baisse que dans la transaction qui efface un fichier compté : refusé par ses contrôles ou sans réponse de l'antivirus, d'une charge supprimée avant sa validation ou d'un brouillon d'achat ou d'avoir supprimé, d'un exercice effacé au bout des dix ans, ou au départ ; un fichier accepté qui rejoint sa pièce ne la change pas (décision de Claude, option recommandée).

**Ajout à la fin** : Messages exacts selon l'écran puis le compte : aucun chiffre dans un établissement, même pour le propriétaire ; les chiffres seulement dans l'espace de la société.

>   - Refus faute de place (décision de Claude, option recommandée) : le navigateur ne contrôle jamais la place et la page n'en porte aucun chiffre ; dans le panneau d'un établissement, sans aucun chiffre pour personne, « Ces fichiers n'ont pas été enregistrés : la place des documents déposés est pleine. Rien ne s'efface. », avec « Prendre « Stockage » » pour le propriétaire, le message des seuils des factures pour l'administrateur qui a accès à tous les établissements (voir « Abonnements · formules », « À 80 % du nombre de factures »), et « Demandez au propriétaire. » pour tout autre compte ; dans l'espace de la société, le propriétaire et cet administrateur lisent en plus « Il reste [x] Mo ; cet envoi pèse [y] Mo. » ; au cabinet lié et à l'expert-comptable déclaré qui déposent chez leur client, « Ces fichiers n'ont pas été enregistrés : [société] ne reçoit plus de document déposé pour le moment. », sans rien dire de son abonnement ; pour un seul fichier, « Ce fichier n'a pas été enregistré : … ».

**Ajout à la fin** : Ce que devient l'achat ou la charge sans sa pièce, d'après les règles déjà écrites.

>   - Sans sa pièce refusée, un achat ou un avoir fournisseur se valide quand même, « pièce du fournisseur manquante » (voir « Achats et stock »), la TVA d'un achat « Facture à recevoir » attend sa facture, et une charge reste à valider, sans TVA déduite (voir « Charges et TVA ») ; une facture reçue par la plateforme, jamais refusée, sert de pièce.

### abonnements-formules.md

**Ajout à la fin** : 1 Go compris (décision de l'éditeur), valeur datée du tarif, en unités binaires comme le code des 10 Mo.

> - Place comprise : le forfait comprend 1 Go de place pour les documents déposés (ce qui compte : voir « E-mails, journal d'audit, téléchargements, fichiers reçus », « Place des documents déposés »), une seule pour toute la société et tous ses établissements ; elle se lit dans la table datée des prix de l'abonnement (`place_comprise_octets`), jamais écrite dans le code ; 1 Go vaut 1 073 741 824 octets et 1 Mo 1 048 576 octets, comme les 10 Mo d'un fichier (octets : décision de Claude, option recommandée).

**Ajout à la fin** : La case « Stockage » de la carte ; prise tout de suite, retirée au mois suivant (option a de Claude sur la page de la carte), par le propriétaire seul ; le total se tient même quand elle est prise.

> - « Stockage » : une fonction de l'abonnement, une seule pour toute la société, 5 € HT par mois, qui ôte la limite de la place : pièces en PDF ou en photo, dix fichiers au plus par pièce, 10 Mo au plus par fichier, sans limite de place, gardées dix ans ; le propriétaire seul la prend ou la retire, avec les gardes de « Changer la formule, les options » (ci-dessus) ; elle se paie comme toute fonction de l'abonnement, en ligne datée de la société ; prise, elle vaut le jour même, un envoi refusé avant se refaisant ; retirée, elle finit le dernier jour du mois, au calendrier du siège, à l'année à la fin de l'année payée, le retrait s'annulant jusque-là ; avec ou sans elle, la place utilisée se tient à jour à chaque dépôt (prix, prise le jour même, retrait au mois suivant et année payée : décision de Claude, option recommandée).

**Ajout à la fin** : Seuils, destinataires, canaux, une alerte par seuil, réarmement ; jamais dans un établissement.

> - Alertes de la place, sans « Stockage » (décision de Claude, option recommandée) : à 80 % de la place comprise (place utilisée × 10 ≥ place comprise × 8, en nombres entiers : 858 993 460 octets pour 1 Go) et au premier envoi refusé faute de place, une seule fois par seuil, l'« À faire » de l'espace de la société, la cloche, un bandeau de la page « Abonnement » et un e-mail le disent au propriétaire, avec « Prendre « Stockage » », et à l'administrateur qui a accès à tous les établissements, sans bouton, avec le message des seuils des factures (ci-dessus, « À 80 % du nombre de factures du mois »), à eux seuls, sans nommer d'établissement : « Vos documents déposés occupent [819,2 Mo] sur [1 Go] compris. Au-delà, les nouveaux dépôts seront refusés ; rien ne s'efface. », puis « La place de vos documents déposés est pleine : un envoi a été refusé. Rien ne s'efface ; les documents faits par PILIQI et les factures électroniques reçues continuent sans limite. » ; un seuil se réarme quand la place repasse sous 80 % ou quand « Stockage » est pris ; l'entrée de l'« À faire » s'arrête quand son fait cesse.

**Ajout à la fin** : Où se lit la place : la page « Abonnement » seule, pour les deux comptes qui la voient.

> - Page « Abonnement », section « Place des documents déposés » (décision de Claude, option recommandée) : une barre et « [614,4 Mo] utilisés sur [1 Go] compris », ou, avec « Stockage », « [1,4 Go] utilisés · sans limite avec « Stockage » », sans barre ; en Mo sous 1 Go, en Go au-delà, à une décimale, arrondi au dixième du dessous, « moins de 0,1 Mo » plutôt que zéro ; la barre change de couleur à 80 % et pleine ; dessous, « Ne comptent pas : les documents faits par PILIQI et les factures électroniques reçues. » ; elle lit la seule ligne de sa société dans `place_documents`, la place comprise en vigueur et « Stockage » ; aucun écran d'un établissement ne montre la place, ni chiffre, ni barre, ni alerte, seulement le refus d'un envoi ; chaque écran attend son image acceptée (voir « Écrans »).

**Ajout à la fin** : Retrait au-dessus de 1 Go : rien d'effacé, dépôts refusés, et la personne le sait avant de confirmer.

> - Retirer « Stockage » quand la place utilisée dépasse la place comprise (décision de Claude, option recommandée) : rien ne s'efface, et dès la fin de « Stockage » chaque envoi qui compte se refuse tant que la place utilisée plus l'envoi dépasse la place comprise ; les documents se gardant dix ans, elle ne baisse que par les effacements de la liste fermée (voir « Conservation et effacements ») et, en pratique, les dépôts restent refusés ; la confirmation du retrait le dit : « Vos documents déposés occupent [1,4 Go], plus que le [1 Go] compris. Sans « Stockage », rien ne s'efface, mais aucun nouveau document ne se déposera à partir du JJ/MM/AAAA : vos documents se gardent dix ans, et la place utilisée ne redescendra presque jamais sous [1 Go]. » ; à la fin de « Stockage », l'alerte de la place pleine part aussitôt, avec « « Stockage » a pris fin : vos documents déposés occupent [1,4 Go], plus que le [1 Go] compris ; les nouveaux dépôts sont refusés. Rien ne s'efface. ».

**Ajout à la fin** : Suspension, résiliation, fermeture, cession et départ.

> - La place suit la société (décision de Claude, option recommandée) : les fichiers d'un établissement fermé, cédé ou passé à la cession restent à la société et restent comptés, rien ne passant à l'acquéreur ; une société suspendue ou résiliée, en lecture seule, ne dépose plus rien et reçoit toujours ses factures électroniques ; une baisse ou un retrait n'efface jamais rien (ci-dessus, « Baisser n'efface rien ») ; « Effacer maintenant » efface la ligne de la place avec la société, « Garder jusqu'aux délais légaux » la garde.

**Ajout à la fin** : Seulement ce qui vaut pour le cabinet, sans préjuger de son prix ni de sa place comprise.

> - Cabinet d'expertise comptable, dont l'abonnement est à part (décision de Claude, option recommandée) : sa place se compte de même, sur sa ligne de `place_documents`, avec en plus les pièces jointes de ses échanges et les fichiers que son équipe dépose dans ses dossiers ; tant que son abonnement ne fixe pas sa place comprise, aucun de ses envois ne se refuse faute de place et aucune alerte ne part, sa page d'abonnement disant « [x] utilisés », sans barre ; ce que son équipe dépose chez un client se range chez le client et compte dans la place du client (voir « E-mails, journal d'audit, téléchargements, fichiers reçus », « Refus faute de place »).

**Ajout à la fin** : Liste des cas à tester, protocole de rigueur n° 3.

> - Tests de la place des documents (décision de Claude, option recommandée) : un envoi permis et un refusé de chaque sorte qui compte, et un envoi de chaque sorte qui ne compte jamais, accepté à place pleine (facture électronique reçue, import en charge, livre de police, assurance) ; place après l'envoi à la place comprise moins un octet, égale et plus un octet ; un envoi de dix fichiers qui dépasse, refusé en entier, sans ligne ni objet gardé ; deux envois simultanés de deux établissements qui ne tiennent pas ensemble, un seul accepté (groupe `concurrence`) ; un fichier refusé par ses contrôles ou sans réponse qui rend sa place, un fichier accepté qui ne la change pas, un fichier retiré qui reste compté, une charge ou un brouillon supprimé qui la rend ; un jeton rejoué qui ne compte pas deux fois ; « Stockage » pris (envoi au-delà accepté le jour même), retiré au-dessus de la place comprise (envoi refusé dès sa fin, rien d'effacé) et retrait annulé ; chaque seuil une seule fois, réarmé sous 80 % ; chaque message selon l'écran et le compte, aucun chiffre dans un établissement, propriétaire compris, les chiffres dans l'espace de la société pour le propriétaire et l'administrateur de tous les établissements seuls ; le seuil noté même quand l'envoi est refusé, et un fichier effacé sur une place déjà à zéro qui s'efface quand même ; la place d'une société jamais lue ni changée depuis une autre ou par l'uuid d'une autre, la fonction de la base ne rendant que oui ou non dans un établissement ; la ligne née avec la société ; la vérification de chaque nuit qui corrige un écart sous verrou ; en navigateur, chaque geste : envoi refusé et son message, « Prendre « Stockage » », la barre, la confirmation du retrait et son annulation, l'alerte de l'« À faire ».

### conservation-et-effacements.md

**Ajout à la fin** : La conservation de dix ans prime sur la place.

> - Place des documents (décision de Claude, option recommandée) : ni une place pleine, ni le retrait de « Stockage », ni une baisse n'effacent un fichier ; la place ne baisse que par les effacements de la liste fermée ci-dessus, et aucun écran ne propose d'effacer un document pour faire de la place (voir « E-mails, journal d'audit, téléchargements, fichiers reçus », « Place des documents déposés »).

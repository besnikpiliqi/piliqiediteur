# W30 · lot 2 · critique adverse du plan

Ce qui a été relu :
- les fichiers `plan-lot2.json` (82 entrées, 5 points de droit), `couverture-lot2.tsv` (968 lignes) et `questions-lot2.md` (QW30-6 à 8, E1, E3, E4) ;
- les règles telles que le lot 1 les a laissées (copie `regles-w30`, commit 348f0bf0), avec `decisions-de-claude.md` et les mots de l'éditeur ;
- le plan de construction (`cahier/5`), seulement pour les numéros de lots.

Rien n'a été corrigé.

Contrôles lancés :
- `controle_plan.py` sur le plan et la couverture : AUCUNE ERREUR ;
- `essayer.py` : les 22 essais passent ;
- `controle.py` : 16 fausses propositions, rangées dans `scratchpad/critique-lot2-essais/` (voir la partie C).

Verdict : **le plan ne peut pas être appliqué tel quel.**
- Il a deux défauts bloquants (partie A) :
  - `cabinets.md` passerait au-dessus de 40 000 caractères ;
  - la règle de la provision à la fin du lien va contre le droit que le plan cite lui-même.
- Il a treize défauts non bloquants (partie B).
- L'outil de contrôle laisse passer quatre sortes de fautes : dates, renvois, restes et marques (partie C).

---

## A. Défauts bloquants

### A1 · `cabinets.md` dépasse 40 000 caractères avec les textes que le plan prescrit (cb17 à cb101)

**Preuve.** `cabinets.md` fait 39 452 caractères : il reste 548 caractères de marge.

J'ai appliqué sur la ligne actuelle chaque remplacement que le plan écrit mot pour mot. Toutes les chaînes « avant » se trouvent bien. Voici l'écart de chaque point, sans aucune marque :

| Point | Écart (caractères) |
|---|---|
| cb17 | +87 |
| cb24 | +25 |
| cb31 | +27 |
| cb34 | +142 |
| cb35 | −18 |
| cb39 | +27 |
| cb43 | +103 |
| cb44 | +121 |
| cb51 | −64 |
| cb71 | +27 |
| cb101 | +5 |
| **Total** | **+482** |

cb26 ne donne pas de texte, seulement l'ordre de « réécrire en plus court ». Son contenu obligé, écrit en entier avec la marque que la ligne garde, fait pourtant +36. Ce contenu comprend :
- la naissance du seul dossier d'un client lié, par ses deux chemins ;
- « ne se tape jamais » ;
- ni vente ni import ;
- le renvoi ;
- « Depuis un dossier » seulement.

Le fichier arrive donc à environ 39 970 caractères **avant toute nouvelle marque**.

Or les lignes 31, 34, 43 et 44 ne portent aujourd'hui aucune marque. Ce sont des décisions de l'éditeur. La marque de la ligne 51 ne couvre que le message d'erreur du registre. Le plan demande pourtant pour cb31, cb34, cb43, cb44 et cb51 une marque « sur la seule partie nouvelle », et `organisation-du-travail.md`, l. 60, l'impose : « une règle sans marque se tient comme une décision de l'éditeur ».

Une seule marque « (décision de Claude, option recommandée) » (+41) suffit à passer la limite : 40 011. Les cinq marques mènent vers 40 175.

Chaque point affirme pourtant : « ensemble, les points cb17 à cb101 ne l'allongent pas de plus de 300 caractères ». Les propres textes du plan contredisent cette phrase. `controle.py` refusera les propositions (essai `trop-long`), mais trop tard : il faudra alors réécrire le plan.

**Correction.**
- Ne garder dans `cabinets.md` que des renvois courts, et mettre le détail dans `cabinets-suite.md` :
  - cb34 : « son départ met fin à tous ses liens (voir `cabinets-suite.md`, « Départ d'un cabinet ») », sans « chaque client prévenu » ni le nom du geste, déjà dans (9) ;
  - cb43 : un renvoi seul vers « Causes de la fin d'un lien » ;
  - cb44 : « Il invite par « Inviter un client » (voir `cabinets-suite.md`) », la liste des champs étant dans (3).
- Écrire le texte de cb26 avec son nombre de caractères.
- Ajouter au plan un tableau des écarts point par point, marques comprises, dont la somme reste sous 450.

### A2 · La provision non imputée est rendue tout entière, même la part due pour un travail fait avant la fin (pr-fin-1 ; aussi dv109, td50, cabinets-suite (9), QW30-7)

**Preuve.** Trois textes se contredisent.
- **pr-fin-1** : à la fin du lien, la provision non imputée « se constate par un avoir d'acompte ». Elle s'impute sur les factures encore dues, « sinon se rembourse ». Une « À faire » la rappelle tant qu'elle n'est pas rendue. Toute la provision non imputée est donc à rendre.
- **K7**, dans `decisions-de-claude.md` (l. 105, fichier qui prime sur les relevés), dit la même chose : « la provision non imputée se rembourse ». Le plan applique donc K7 fidèlement.
- **DROIT-a**, le point de droit que le plan donne pour source, dit seulement que « la part qu'aucun travail n'a justifiée n'est pas due et se rend ». C. civ., art. 1302 : seul ce qui a été reçu sans être dû est sujet à restitution.

K7, tel qu'il est écrit, va donc contre le droit que l'étude a lu.

Sous la version stricte (E1 b), le travail fait avant la fin ne se facture plus dans PILIQI. La provision qui le paie ne peut donc jamais s'imputer dans PILIQI. Le cabinet n'a plus que deux issues :
- rendre une somme qui lui est due, ce que la loi n'exige pas ;
- noter un remboursement qui n'a pas eu lieu, ce qui rend le registre faux ; sinon, l'« À faire » reste ouverte pour toujours.

L'avoir annule en plus la TVA de l'acompte. La facture tenue hors de PILIQI devrait alors facturer de nouveau toute la somme, au lieu de déduire l'acompte déjà facturé.

La question E1 décrit le fait (« une provision qu'il n'a pas encore imputée »), mais pas cette conséquence. L'éditeur ne la voit donc pas.

**Correction**, à faire d'abord dans K7 et dans le texte de E1, puis dans pr-fin-1 :
- Ne rendre que la part de la provision que le cabinet ne garde pas pour un travail fait avant la fin.
- À la fin du lien, le cabinet note l'une de deux issues, chacune avec sa date et sans aucune nouvelle facture dans PILIQI :
  - « rendue » : avoir d'acompte, puis remboursement noté ;
  - « gardée pour des honoraires facturés hors de PILIQI » : la facture d'acompte reste telle quelle, et la facture tenue hors de PILIQI la déduit.
- L'« À faire » se ferme dans les deux cas.
- Ajouter cette conséquence au « fait » de E1.
- Reporter le même choix dans cabinets-suite (9), QW30-7, dv109 et td50.

---

## B. Défauts non bloquants

### B1 · cb31 : la phrase « avant sa vérification, n'a ni dossier ni client lié » devient fausse après une correction du SIREN

**Preuve.** `cabinets.md`, l. 33 : une correction du SIREN du cabinet « remet à faire » sa vérification, et « ses liens restent, sans aucun accès ». Dans ce cas, le cabinet a des dossiers et des clients liés avant sa nouvelle vérification.

**Correction.** Écrire « avant sa première vérification » (+9 caractères, à compter dans A1).

### B2 · La phrase que cabinets-suite (3) prescrit est refusée par l'outil du lot lui-même

**Preuve.** Le plan prescrit, dans cabinets-suite (3), la phrase « aucun « Nouveau dossier » n'existe ». J'ai essayé `v1` : un fichier `cabinets-suite.md` nouveau qui porte cette phrase. `controle.py` répond : `reste « Nouveau dossier » (aucun dossier ne se crée à la main)`. En cause, le motif `«\s*Nouveau dossier\s*»` de `RESTES_LOT2`.

**Correction.** Dire la règle sans nommer le bouton retiré : « aucun dossier ne se crée à la main ». Sinon, ne faire passer le motif que lorsque « aucun » le précède.

### B3 · L'outil de contrôle ne vérifie pas les renvois à un seul titre, et le plan en ajoute plusieurs

**Preuve.** `controle.py` (`renvois`) ne lit que deux formes de renvoi : `x.md`, « phrase » et « Titre », « phrase ». Il ne lit pas « (voir « Titre ») » seul, ni « « phrase » dans `x.md` ». Trois essais le montrent :
- `t3` : renvoi « voir « Autres misions du cabinet » », avec une faute de frappe : passe ;
- `t4` : « phrase absente » dans `x.md`, dans l'ordre inverse : passe ;
- `t4b` : la forme que l'outil lit, vers la même phrase absente : refusé.

Le plan ajoute justement ces renvois non contrôlés :
- eq59, ca75, fe28 ;
- eq61 et eq64, vers « Tables de la base, suite », titre d'un fichier qui naît dans le même lot ;
- cabinets-suite (2) et (8) ;
- pr28, « voir ci-dessous, « Fin du lien et honoraires » », phrase que seule la ligne nouvelle pr-fin-1 crée.

Une faute de frappe dans l'un d'eux passerait sans erreur.

**Correction.** Faire lire à `controle.py` :
- chaque « voir « X » » : X doit être le titre d'un fichier de règles, nouveaux compris, ou se lire dans le fichier qui cite ;
- « « phrase » … `x.md` » dans les deux ordres.

### B4 · ls-fin-0 : les lots nommés, « lots L46 et L47 », sont inexacts

**Preuve.** Dans `cahier/5`, partie 4 :
- L46 code l'inscription et la vérification du cabinet ;
- L47 code l'équipe ;
- L48 code les dossiers, les invitations et les liens (« Dossiers, invitations et liens » : `dossiers_cabinet`, `invitations_cabinet`, `liens_cabinet`) ;
- L69 code les honoraires et la provision (gestion interne du cabinet ; ligne 349 : `honoraires_a_facturer` en L46 et L69) ;
- L80 et L83 codent la conservation et le départ.

W30-10 (provision), W30-11 (conservation) et W30-12 (départ) seraient donc relues au lot L46 ou L47, et pas avant le lot qui les code, comme le veut la règle des lois à relire.

**Correction.** Écrire « (lots L47, L48, L69, L80 et L83) », ou nommer son lot sur chacune des entrées W30-9 à 12.

### B5 · `tables-de-la-base-suite` (4) et (7) : la clé du dossier vers son lien n'est pas dite, et l'index de la garde est faux

**Preuve.**
- (7) prévoit « liens par (cabinet, dossier, état) ». Or `liens_cabinet` est une table de la société cliente, sans colonne de dossier (`tables-de-la-base.md`, l. 33, 37 et 49). C'est le dossier, table du cabinet, qui porte `lien_id`.
- Le lien porte déjà l'unicité (cabinet_id, id, societe_id), « pour son index mené par le cabinet » (l. 49). Les dossiers ont déjà leur index (societe_id, etat, denomination) (`vitesse-et-tables-de-totaux.md`, l. 41).
- (4) dit seulement « clé composée vers `liens_cabinet` ». La seule forme de clé que les règles donnent d'une ligne du cabinet vers le lien, (societe_id, lien_id, client_societe_id) → liens_cabinet (cabinet_id, id, societe_id), est écrite à la l. 53 pour une ligne « que le client écrit ». Le dossier naît de l'acceptation du client. Il faut donc dire si cette clé s'applique au dossier : c'est alors elle, avec la colonne `client_societe_id` qu'elle demande.

**Correction.**
- (4) : nommer la clé et `client_societe_id`.
- (7) : retirer « liens par (cabinet, dossier, état) ». La garde lit le dossier par (societe_id, id), puis le lien par l'unicité (cabinet_id, id, societe_id), qui sert déjà d'index.

### B6 · `tables-de-la-base-suite` (1) : rien ne dit comment la colonne est « exigée dans un établissement d'un cabinet, nulle partout ailleurs »

**Preuve.** La fiche client sert aux établissements des deux sortes de sociétés, et une contrainte de contrôle ne voit pas le type de la société. Le modèle des règles (l. 39) passe par une colonne `type_societe` et la clé (societe_id, type_societe) → societes (id, type), sinon par un déclencheur. (1) ne choisit pas entre les deux. Il ne dit pas non plus que la fiche porte `societe_id`, colonne dont la clé (societe_id, dossier_id) a besoin.

**Correction.** Écrire :
- `societe_id` et `type_societe` sur la fiche ;
- la clé (societe_id, type_societe) → societes (id, type) ;
- la contrainte nommée « (type_societe = 'cabinet') = (dossier_id IS NOT NULL) ».

Sinon, écrire qu'un déclencheur nommé le garantit.

### B7 · cabinets-suite (6) et (7) : des causes de fin et leurs messages manquent

**Preuve.**
- (7) donne un message neutre pour la « résolution du contrat pour impayé » (`abonnements.md`, l. 72). (6) ne la nomme pas : elle y tombe sous « la résiliation », qui reçoit le message « à l'initiative du client ».
- La fin d'un abonnement par l'éditeur sans faute de la société (`abonnements.md`, l. 73, préavis de six mois) n'est nommée ni dans (6) ni dans (7). Elle recevrait donc, à tort, le message « à l'initiative du client ».

**Correction.** Nommer ces deux causes dans (6) et leur donner dans (7) le message neutre « Le lien avec … a pris fin le JJ/MM/AAAA. ».

### B8 · `equipe-du-cabinet.md`, l. 44, laissée : « dans l'établissement de facturation » ne lit plus toutes les factures du dossier

**Preuve.** Le plan admet qu'un dossier ait plusieurs établissements de facturation :
- `tables-de-la-base-suite` (1) : « un dossier a au plus une fiche par établissement du cabinet » ;
- l'établissement de facturation peut changer (C10, eq64, ic40).

La l. 44 fait pourtant lire au signataire « les factures d'honoraires de ce client dans l'établissement de facturation », c'est-à-dire seulement dans l'établissement actuel. La couverture laisse cette ligne pour un autre motif (« rien n'y facture un client hors de PILIQI »).

**Correction.** Remplacer sur place par « dans chaque établissement du cabinet où le dossier a une fiche ».

### B9 · `production-comptable-du-cabinet.md`, l. 40, laissée : le plan ne dit pas si un client lié peut recevoir une facture tapée avant que sa lettre de mission soit signée

**Preuve.**
- La l. 40 (débours) dit : « que le client ait ou non une lettre de mission ».
- cb26 fait naître la fiche seulement d'une lettre signée ou d'« Honoraires à facturer ».
- La garde de cabinets-suite (2) ne demande qu'un lien actif.
- E3 dit seulement qu'« aucun honoraire ne se propose » avant la nouvelle signature.

Le plan ne dit donc pas si un client lié, sans lettre signée dans PILIQI (lettre papier en attente de signature, par exemple), peut recevoir une facture tapée. La l. 40 laisse croire que oui, cb26 que non.

**Correction.** Trancher dans cabinets-suite (2) :
- option a : pas de facture tant que la fiche n'existe pas, donc avant la lettre signée ;
- option b : la fiche naît aussi du lien seul.

Puis accorder la l. 40 à ce choix.

### B10 · Lectures nouvelles sans leur index

**Preuve.** Le plan ne nomme aucun index pour deux lectures nouvelles :
- l'« À faire » « provision ou crédit à rendre depuis la fin du lien » (pr-fin-1, td50) : il faut joindre la fiche client, son dossier « au lien terminé » et `totaux_avoirs_ouverts` ;
- la liste de « Quitter PILIQI » : provisions, crédits et factures dues dans tous les établissements du cabinet.

La liste et les nombres des invitations ont déjà le leur (`vitesse-et-tables-de-totaux.md`, l. 40 et 41). `vitesse-et-tables-de-totaux.md` n'a plus que 183 caractères de marge.

**Correction.** Nommer l'index de chacune des deux lectures dans une section de `tables-de-la-base-suite.md`. Par exemple : un index partiel des fiches client sur (societe_id, dossier_id), lu avec `totaux_avoirs_ouverts`, et les factures dues lues établissement par établissement sur l'index des relances. Ajouter leurs tests à (10).

### B11 · Foyer fiscal gardé (mi46) : à montrer à l'éditeur

**Preuve.** Le plan garde un dossier pour le dirigeant, personne privée qui n'est pas une société sur PILIQI. Sa lettre de mission et ses honoraires restent hors de PILIQI (`missions-du-cabinet.md`, l. 46 et 47). Ce choix est l'option a de Claude (Q10), pas une décision de l'éditeur. Il est rattaché au lien d'un client lié, mais il touche directement la décision de l'éditeur : le cabinet ne travaille dans PILIQI qu'avec des clients déjà sur PILIQI.

**Correction.** Garder la marque « décision de Claude, option recommandée ». Poser à l'éditeur une question QW30-9 :
- option a : le foyer rattaché au dossier d'un client lié ;
- option b : le foyer retiré.

### B12 · Une loi à venir déjà publiée n'est pas lue (DROIT-b, W30-11)

**Preuve.** La version de LPF, art. L. 102 B en vigueur au 01/01/2027 (LEGIARTI000054566874) est publiée et prend effet dans huit jours. Le plan la renvoie à W30-11, « non lue ici ». La règle 9 du protocole demande pourtant d'appliquer à leur date les lois à venir déjà publiées. L'extrait local (`legi-lot2/sortie/articles.txt`) n'en porte que la liste des versions. Le risque reste faible : les dix ans du dossier au lien terminé dépassent les six ans de L. 102 B.

**Correction.** Lire cette version avant d'écrire DROIT-b et eq72. Sinon, dire dans W30-11 que la durée de dix ans ne dépend pas de L. 102 B.

### B13 · Courriel d'invitation : la politique de confidentialité de qui ? (dp-fin-1, DROIT-e)

**Preuve.** D'après DROIT-d, PILIQI traite pour le cabinet les données de ses dossiers : le cabinet est donc responsable de l'adresse de l'invitation. Le RGPD, art. 14, § 1, a et b, demande l'identité et les coordonnées du responsable. dp-fin-1 dit que le courriel « nomme le cabinet » et « renvoie à la politique de confidentialité », sans dire de qui.

**Correction.** Écrire : « nomme le cabinet, responsable de ces données, et renvoie à ses coordonnées ou à sa politique, et à celle de PILIQI pour ce que PILIQI traite pour lui ».

### Remarques mineures

- **Lien actif et client suspendu.** cabinets-suite (1) règle déjà le cas : « un client suspendu reste lié… seule la fin du lien l'empêche ». La garde (2) et `tables-de-la-base-suite` (2) gagneraient à dire « lien qui n'a pas pris fin » plutôt que « lien actif », pour qu'aucun code ne lise « actif » comme un état qui exclut la suspension.
- **Qualificatifs devenus toujours vrais.** « Pour un client lié » reste dans `equipe-du-cabinet.md`, l. 50, `missions-du-cabinet.md`, l. 15 et 50, et `production-comptable-du-cabinet.md`, l. 33. C'est une répétition sans contradiction : on peut les laisser.
- **Texte de la page de l'invitation (cabinets-suite (5)).** « [prix HT] HT » risque de s'afficher « 0,20 € HT HT » : nommer la variable « [prix] » ou retirer le « HT » qui la suit. Aucun prix n'est inventé, puisque les montants sont lus à l'affichage : c'est conforme.
- **Correction du SIREN d'un client par la procédure de l'éditeur.** Rien ne dit ce que devient le SIREN copié dans le dossier, alors que deux règles s'appuient dessus : l'unicité (societe_id, siren) du dossier (`tables-de-la-base-suite` (4)) et le retour d'un client au lien terminé, retrouvé par son SIREN. Écrire une ligne dans (4) : le SIREN du dossier suit celui de la société liée, ou le dossier reste attaché à son lien.

---

## C. Essais de l'outil de contrôle (`controle.py --partiel`)

Chaque essai glisse une faute dans une fausse proposition, en fin de `equipe-du-cabinet.md`, sauf `v1`, qui crée un nouveau fichier `cabinets-suite.md`.

| Essai | Faute glissée | Résultat |
|---|---|---|
| t1 | « décision de l'éditeur du 24/12/2026 » | refusé (date de décision) |
| u5 | « (arrêté le 24/12) » | refusé |
| u4 | « (arrêté le 24/12/2026) » : date avec l'année, sans « décision de » | **passe** |
| t2 | « décision de l'éditeur, 24 décembre » | **passe** |
| u1, u2 | six mots de suite de l'éditeur, en minuscules ou avec PILIQI en majuscules | refusé |
| t8 | « tout est gratuit pour le comptable » | passe, à juste titre : l'éditeur a écrit ces mots dans un autre ordre (« pour le comptable tout est gratuit »), donc il n'y a pas six mots de suite |
| u3 | mots de l'éditeur, orthographe corrigée | passe (paraphrase : acceptable) |
| t3 | renvoi à un seul titre, avec une faute de frappe | **passe** (voir B3) |
| t4 | « « phrase absente » dans `x.md` » | **passe** (voir B3) |
| t4b | `x.md`, « phrase absente » | refusé |
| t5 | « dossier d'un client hors de PILIQI, sans lien » | **passe** (reste non détecté) |
| t6 | « ouvre un dossier sans lien pour un prospect » | **passe** (reste non détecté) |
| t7 | règle nouvelle de Claude, sans marque | **passe** (une règle sans marque se lit comme une décision de l'éditeur) |
| t9 | codes de l'étude dans la seule raison | passe, à juste titre : la raison n'entre pas dans les règles |
| v1 | phrase prescrite par cabinets-suite (3) | refusé (voir B2) |

Deux autres essais ont été faits puis effacés, pour ne garder aucun fichier interdit : un identifiant de modèle d'IA et une adresse e-mail. L'outil les a refusés tous les deux.

**Corrections proposées pour `controle.py`** :
- **Dates.** Ajouter un motif pour les dates en lettres (« 24 décembre ») et pour une date JJ/MM/AAAA proche de « décision », « accepté », « arrêté » ou « réponse ».
- **Restes.** Ajouter à `RESTES_LOT2` « dossier sans lien » et « dossier d'un client hors de PILIQI ». Garder « client hors de PILIQI » quand il suit « n'y a ni dossier ».
- **Renvois.** Voir B3.
- **Marques.** Refuser une entrée « fin » ou « nouveau » dont la raison dit « décision de Claude » et dont le texte ne porte aucune marque « décision de Claude ».

---

## D. Vérifié sans défaut

- **Questions et prix.** Aucune des questions QW30-6 à 8 n'est un prix. QW30-6 décide seulement si la copie de fin de lien compte dans la place, ce qui suit la décision de l'éditeur : le client paie la place, et le cabinet peut toujours déposer. Aucun prix n'est fixé sans l'éditeur, puisque la page de l'invitation lit chaque prix au moment de l'affichage.
- **Lot 1.** Le plan ne le réécrit pas sans raison :
  - cabinets-suite (5) ajoute le texte de la page de l'invitation, que le lot 1 n'avait pas écrit (C12, couverture du lot 2) ;
  - cb35 ne change que le renvoi que cb31 rend faux.
- **Fichiers presque pleins.** Le plan ne touche pas `tables-de-la-base.md` (9 caractères de marge), `administration-de-l-editeur.md` (11), `commission-paiement-en-ligne.md` (19), `vitesse-et-tables-de-totaux.md` (183) ni `lois-a-relire.md` (343). Aucun d'eux ne garde de reste du lot 2. Hors `cabinets.md` (A1), les autres fichiers touchés ont de la marge.
- **`CLAUDE.md`.** CL38 et CL48 ajoutent au tableau les lignes des deux nouveaux fichiers. CL109 fond le rappel « seulement ses clients liés » dans une ligne existante. `lois-a-relire-suite.md` est déjà nommé dans la phrase « au début de chaque lot ».
- **Feuille de route.** `.claude/feuille-de-route.md` n'a pas besoin de changer.
- **Points de droit.**
  - Les sources sont officielles : archive LEGI de la DILA, avec les identifiants des articles ; RGPD au texte de l'Office des publications.
  - C. civ., art. 1302, 1302-3 et 1352-6 : leurs mises à jour n'ont pas été contrôlées. Aucune règle ne les cite, et W30-10 les fait relire.
  - CMF, L. 561-12 : ses mises à jour n'ont pas été contrôlées non plus. Il est cité dans les règles (cabinets-suite (9), dp49), et W30-9 le fait relire avant le lot.
  - W30-10 laisse ouverte, honnêtement, la question du fondement : contrat ou paiement de l'indu.
  - Deux points restent à revoir : A2 (la part due de la provision) et B12.
- **Codes de l'étude.** Aucun code (K, C, E, N, PO, P, Q) n'est dans les textes que le plan prescrit, et chaque fichier nouveau dit les marques qu'il permet.

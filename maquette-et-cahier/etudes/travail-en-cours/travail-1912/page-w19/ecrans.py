# Écrans du lot W19 : (clé, chemin sous EC sans suffixe, nouveau ?, titre, phrase), par groupe.
# Guichet unique OSS (lot L45 du plan) : règles guichet-unique-oss.md (commit 2d719ebc), relues deux fois par le relecteur TVA.
LOTS_W19A = ("ia", "L’inscription notée et la vente au taux du pays du client",
  "La société s’inscrit sur impots.gouv.fr, jamais par PILIQI : le propriétaire note l’inscription, puis sa fin, avec le code de son application d’authentification. De la date d’effet, chaque vente à distance dans l’Union se taxe au taux du pays du client, même sous le seuil.", [
  ("N7.8-seuil", "images-module-07/N7.8-ventes-a-distance-seuil-depasse", False,
   "Ventes à distance : seuil dépassé, société pas inscrite",
   "Nouvelle carte « Guichet unique (OSS) » avec la pastille « Pas inscrite » et le bouton « Noter l’inscription » ; la vente à distance reste refusée au-delà du seuil, sauf inscription de la société au guichet unique."),
  ("N7.8-noter", "images-module-07/N7.8-ventes-a-distance-noter-l-inscription", True,
   "Fenêtre « Noter l’inscription au guichet unique »",
   "Date de la demande, date d’effet et code à 6 chiffres. La fenêtre dit : « Dès le 01/04/2027, toute vente à distance de la société se taxe au taux du pays du client, même sous le seuil, jusqu’au 31/12/2029 au moins. »"),
  ("N7.8-inscrite", "images-module-07/N7.8-ventes-a-distance-inscrite-au-guichet-unique", True,
   "Société inscrite au guichet unique",
   "Pastille « Inscrite », date d’effet, demande, numéro de TVA, et qui l’a noté : « le 08/01/2027 par S. Haddad ». La case du seuil dépassé ne se demande plus ; ses coches passées restent lisibles (QW19-4)."),
  ("N7.8-fin", "images-module-07/N7.8-ventes-a-distance-noter-la-fin-de-l-inscription", True,
   "Fenêtre « Noter la fin de l’inscription »",
   "Motif, date de la demande, date d’effet et code. Une sortie se demande au moins 15 jours avant la fin d’un trimestre ; dès le 01/01/2028, la vente à distance ne se fait plus dans PILIQI, et la déclaration du 4e trimestre 2027 reste due (QW19-7)."),
  ("N7.14-creer", "images-module-07/N7.14-creer-facture-vente-a-distance-taux-du-pays", True,
   "« Créer Facture » au taux de la Belgique",
   "Vente à distance à J. Peeters, particulier de Liège : chaque ligne prend le taux de la Belgique, 21 % d’office, choisi dans la liste des taux du pays (QW19-1). Le prix hors taxe de l’article reste le même (QW19-5)."),
  ("N7.14-refusee", "images-module-07/N7.14-creer-facture-vente-a-distance-refusee", True,
   "Vente à distance refusée",
   "Seuil dépassé et société pas inscrite : l’alerte en tête du formulaire dit que la vente se taxe dans le pays du client, par le guichet unique, et que le propriétaire doit inscrire la société sur impots.gouv.fr, puis le noter dans PILIQI."),
  ("N7.14-fiche", "images-module-07/N7.14-fiche-facture-vente-a-distance-taux-du-pays", True,
   "Fiche de la facture FAC-MTR-2027-000402",
   "Pays et taux de chaque ligne, « 21 % · Belgique » : Écouteurs Bluetooth 33,25 € HT, 40,23 € TTC ; coque 16,58 € HT, 20,06 € TTC ; total 49,83 € HT, 10,46 € de TVA, 60,29 € TTC. Aucune mention propre au guichet sur la facture."),
  ("E7.9-tva", "images-module-1d/images-module-07-E7.9-tva-de-la-societe-guichet-unique", False,
   "Page TVA de la société : le lien vers le guichet unique",
   "Page à part (l’écran d’origine reste tel quel) : dans la carte « Ventes dans l’Union », une phrase dit que la société est inscrite et que PILIQI prépare la déclaration, déposée sur impots.gouv.fr ; puis le lien « Guichet unique (OSS) »."),
 ])
LOTS_W19B = ("db", "Les déclarations de chaque trimestre",
  "PILIQI prépare la déclaration de chaque trimestre, tous les établissements de la société réunis ; la société la dépose et la paie sur impots.gouv.fr, puis en note le dépôt et le paiement. PILIQI ne transmet ni ne paie rien.", [
  ("N7.15-liste", "images-module-07/N7.15-guichet-unique-oss", True,
   "Page « Guichet unique (OSS) »",
   "Inscrite depuis le 01/04/2027 : une ligne par trimestre, avec la date limite, l’état, la TVA à payer, les dates de dépôt et de paiement notées. 3e trimestre « Payée » (446,25 €), 2e trimestre « Néant · déposée »."),
  ("N7.15-prete", "images-module-07/N7.15-declaration-oss-prete", True,
   "Déclaration du 4e trimestre 2027 à déposer",
   "Vue le 10/01/2028 : ventes par pays, type et taux (Allemagne, Belgique, Espagne, Italie, Luxembourg), base 4 257,40 €, TVA des documents 852,90 € et du portail 852,91 € ; correction du 3e trimestre pour la Belgique, − 10,50 € d’un avoir ; total à payer 842,41 €."),
  ("N7.15-depot", "images-module-07/N7.15-declaration-oss-noter-le-depot", True,
   "Fenêtre « Noter le dépôt »",
   "Date du dépôt, numéro de référence unique (« Le numéro que donne le portail au dépôt. »), attestation de dépôt en PDF et code à 6 chiffres."),
  ("N7.15-deposee", "images-module-07/N7.15-declaration-oss-deposee", True,
   "Déclaration déposée, reste à payer",
   "« Déposée · reste à payer 842,41 € » : déposée le 24/01/2028, numéro FR/FR07005569900/Q4.2027, notée par S. Haddad ; lignes et totaux figés ; un pays ne se compense jamais avec un autre ; bouton « Noter le paiement »."),
  ("N7.15-paiement", "images-module-07/N7.15-declaration-oss-noter-le-paiement", True,
   "Fenêtre « Noter le paiement »",
   "Date, montant et référence du virement, qui cite le numéro de la déclaration, puis le code à 6 chiffres. Dans la comptabilité, ce paiement solde le compte 44575 « TVA due au guichet unique (OSS) » contre la banque (QW19-3)."),
  ("N7.15-retard", "images-module-07/N7.15-declaration-oss-en-retard", True,
   "Déclaration en retard",
   "Vue le 03/02/2028 sans dépôt noté : l’alerte rouge dit de la déposer sur impots.gouv.fr puis de noter son dépôt ; des rappels restés sans dépôt ou sans paiement complet dans les dix jours, trois trimestres de suite, peuvent exclure la société du guichet pour deux ans."),
 ])
LOTS_W19C = ("cab", "Le guichet unique chez le cabinet",
  "Le cabinet lié qui voit la TVA de la société lit ses déclarations du guichet dans l’onglet « TVA » du dossier et ses échéances dans celles du dossier ; dans le dossier, son chef de mission note le dépôt et le paiement (QW19-6).", [
  ("E3.11", "images-module-03/E3.11-dossier-fiche-fiscalite-reglages-de-la-societe", False,
   "Réglages fiscaux du dossier 0702",
   "La pastille « Guichet unique (OSS) » revient à côté de « Exportations » : PILIQI tient maintenant le guichet unique ; la ligne « Retiré » d’avant (QM47) ne vaut plus."),
  ("E3.13", "images-module-03/E3.13-echeancier-sans-jour-de-depot", False,
   "Échéancier du cabinet",
   "L’échéance du 31/01/2028 de 0702, « Déclaration OSS du 4e trimestre 2027 », revient, sans montant : préparée dans PILIQI, déposée sur impots.gouv.fr. « Toutes 52 » devient « Toutes 53 », « Fiscal 36 » devient « Fiscal 37 »."),
  ("N14.5", "images-module-14/N14.5-guichet-unique-oss-cabinet", True,
   "Onglet « TVA » du dossier : le guichet unique",
   "Dossier 0633 SAS Lebrun Mobile, vu par Inès B., collaboratrice comptable : inscrite depuis le 01/07/2027 ; 3e trimestre 2027 : Allemagne 860,00 € de base, 163,40 € de TVA, Belgique 1 420,00 €, 298,20 €, 461,60 € payés le 28/10/2027 ; 4e trimestre en cours. Le chef de mission note le dépôt et le paiement ; elle les lit sans geste."),
 ])
LOTS = [LOTS_W19A, LOTS_W19B, LOTS_W19C]
H1 = 'Lot W19 : le guichet unique OSS, @@NNOUV@@ écrans nouveaux, tous acceptés sauf refus'
INTRO = ('Une société qui vend à distance à des particuliers d’autres pays de l’Union, au-delà du seuil de 10 000 €, ne pouvait plus '
         'vendre dans PILIQI. Elle peut maintenant noter son inscription au guichet unique (OSS), faite sur impots.gouv.fr ; ses ventes '
         'se taxent alors au taux du pays du client, et PILIQI lui prépare chaque trimestre sa déclaration, qu’elle dépose et paie sur '
         'impots.gouv.fr, puis note dans PILIQI. Les règles (guichet-unique-oss.md) ont été relues deux fois par le relecteur de la TVA, '
         'qui a trouvé 14 points, tous corrigés avant le dessin. Dix questions restent pour vous ; sans réponse, l’option a s’applique.')
QUESTIONS = [
 {
  'id': 'QW19-1',
  'titre': 'D’où viennent les taux de TVA des autres pays de l’Union, et qui les tient à jour ?',
  'contexte': ('Une société inscrite facture au taux du pays du client : 21 % en Belgique, 19 % en Allemagne… Chaque pays a plusieurs '
               'taux, qui changent par ses lois. Nos sources officielles françaises ne les donnent pas. La Commission européenne tient '
               'une base officielle, la TEDB, remplie par chaque pays, à laquelle renvoie le guide du guichet unique.'),
  'opts': [
   {'l': 'a', 'texte': 'Une liste tenue par l’éditeur, comme les autres référentiels : par pays, chaque taux avec son libellé, ses dates '
                       'de début et de fin et la date où l’éditeur l’a lu dans la TEDB ; PILIQI n’appelle jamais la TEDB lui-même. Sur '
                       'la ligne, l’établissement choisit le taux dans la liste du pays, le taux normal d’office.'},
   {'l': 'b', 'texte': 'La même liste, mais chaque taux relu sur la source officielle de son pays, la TEDB ne servant que d’index : plus '
                       'sûr, plus long pour l’éditeur (27 pays).'},
   {'l': 'c', 'texte': 'Pas de liste : l’établissement tape le taux sur chaque ligne, PILIQI vérifiant seulement qu’il est entre 0 % et '
                       '27 %. Plus simple, mais rien n’empêche un taux faux.'}],
 },
 {
  'id': 'QW19-2',
  'titre': 'Dans quelle formule est le guichet unique ?',
  'contexte': ('Une société au-delà du seuil de 10 000 € ne peut plus vendre à distance que par le guichet unique. La page « TVA » et '
               'la CA3 notée sont dans l’Étendue et la Complète.'),
  'opts': [
   {'l': 'a', 'texte': 'Dans chaque formule : l’inscription notée, la vente au taux du pays du client, la déclaration préparée, ses notes '
                       'et son registre. Sinon une société de la Simple qui a dépassé le seuil reste bloquée, alors que la loi l’oblige '
                       'à déclarer.'},
   {'l': 'b', 'texte': 'L’inscription, la vente au taux du pays et le registre dans chaque formule ; la déclaration préparée et ses notes '
                       'seulement dans l’Étendue et la Complète. Dans la Simple et l’Essentielle, la société remplit le portail depuis '
                       'le registre (une image en plus).'}],
 },
 {
  'id': 'QW19-3',
  'titre': 'Dans quel compte va la TVA due au guichet unique ?',
  'contexte': ('La TVA d’une vente du guichet est due au pays du client, payée à l’administration française qui la reverse. Le compte '
               '4673 « TVA étrangère à régulariser » sert à une créance (TVA payée à l’étranger sur des achats).'),
  'opts': [
   {'l': 'a', 'texte': 'Un compte 44575 « TVA due au guichet unique (OSS) », crédité à la vente, soldé par le paiement noté ; l’écart '
                       'entre la TVA des documents et celle du portail en 658 ou 758, comme pour la CA3.'},
   {'l': 'b', 'texte': 'Le compte 4673, déjà là : une seule ligne de plan, mais une dette et une créance mêlées.'},
   {'l': 'c', 'texte': 'Un sous-compte de 44575 par pays (445751 Allemagne…) : utile au cabinet, mais 27 comptes en plus.'}],
 },
 {
  'id': 'QW19-4',
  'titre': 'Que devient la case « seuil dépassé » quand la société est inscrite ?',
  'contexte': ('Le propriétaire coche cette case datée pour un dépassement que PILIQI ne voit pas ; cochée, elle fait refuser toute vente '
               'à distance. Une fois la société inscrite, le seuil ne décide plus rien.'),
  'opts': [
   {'l': 'a', 'texte': 'Tant que dure l’inscription, la case ne se demande plus ; ses coches passées restent lisibles, avec leur date et '
                       'leur auteur. À la fin de l’inscription, la case revient, et avec elle le refus.'},
   {'l': 'b', 'texte': 'La case reste à cocher pendant l’inscription, sans effet sur les ventes, pour garder la trace des dépassements '
                       'de l’année.'}],
 },
 {
  'id': 'QW19-5',
  'titre': 'Quel prix pour un article vendu au taux d’un autre pays ?',
  'contexte': ('Le prix d’un article est un prix TTC, à la TVA française. Vendu à distance en Belgique, il prend 21 % au lieu de 20 %.'),
  'opts': [
   {'l': 'a', 'texte': 'On garde le prix hors taxe : les Écouteurs Bluetooth à 39,90 € TTC (33,25 € HT) se vendent 40,23 € TTC en '
                       'Belgique, 39,57 € en Allemagne. La marge reste la même partout.'},
   {'l': 'b', 'texte': 'On garde le prix TTC : 39,90 € partout, le hors taxe baissant quand le taux monte (32,98 € à 21 %). La marge '
                       'change selon le pays.'}],
 },
 {
  'id': 'QW19-6',
  'titre': 'Qui note le dépôt et le paiement d’une société qui a un cabinet lié ?',
  'contexte': ('La déclaration du guichet ne se télétransmet pas : elle se dépose sur impots.gouv.fr, par la société ou par son '
               'expert-comptable, qui peut y avoir une délégation.'),
  'opts': [
   {'l': 'a', 'texte': 'Le propriétaire, l’expert-comptable déclaré qui voit la TVA de la société et, dans le dossier, le chef de mission '
                       'd’un cabinet lié qui voit la TVA ; l’échéance du dossier devient « faite » au dépôt noté.'},
   {'l': 'b', 'texte': 'Seul le propriétaire note, même avec un cabinet lié, qui ne fait que lire.'}],
 },
 {
  'id': 'QW19-7',
  'titre': 'Que devient la vente à distance d’une société sortie du guichet unique ?',
  'contexte': ('L’inscription vaut une option qui couvre l’année de la demande et les deux années suivantes, puis se renouvelle de deux '
               'ans en deux ans sauf dénonciation au plus tard le 31 octobre. Sortie du guichet, une société encore liée par l’option '
               'doit s’immatriculer dans chaque pays de ses clients, ce que PILIQI ne tient pas.'),
  'opts': [
   {'l': 'a', 'texte': 'Après la fin de l’inscription, toute vente à distance est refusée dans PILIQI ; une nouvelle inscription notée '
                       'lève le refus. C’est une limite connue ; aucune vente ne se taxe à tort en France.'},
   {'l': 'b', 'texte': 'Le propriétaire note aussi la dénonciation de l’option ; du 1er janvier suivant, la vente reprend la règle du '
                       'seuil (une fenêtre de plus à dessiner).'}],
 },
 {
  'id': 'QW19-8',
  'titre': 'Une société sans TVA en France peut-elle passer par le guichet unique ?',
  'contexte': ('Une société en franchise en base, au remboursement forfaitaire agricole ou dont l’activité est exonérée ne facture pas '
               'de TVA en France. Au-delà du seuil, sa vente à distance se taxe dans le pays du client, et la loi lui permet de '
               's’inscrire au guichet.'),
  'opts': [
   {'l': 'a', 'texte': 'Elle ne note pas d’inscription : au-delà du seuil, sa vente à distance reste refusée ; c’est une limite connue, '
                       'dite à l’inscription. Aucune ligne à la TVA d’un autre pays ne se mêle à une facture en franchise.'},
   {'l': 'b', 'texte': 'Elle note son inscription comme une autre société : ses ventes à distance prennent le taux du pays du client, '
                       'les autres gardent la franchise (écrans de plus à dessiner).'}],
 },
 {
  'id': 'QW19-9',
  'titre': 'Un bien expédié à un professionnel sans n° de TVA de l’Union, c’est quelle vente ?',
  'contexte': ('Une livraison intracommunautaire n’est exonérée qu’avec un n° de TVA valide du client. Mais la loi fait aussi une vente '
               'à distance de la livraison à certains professionnels (petite entreprise, activité exonérée, exploitant agricole), '
               'souvent sans n° de TVA. PILIQI ne peut pas savoir lequel des deux est le client.'),
  'opts': [
   {'l': 'a', 'texte': 'Sans n° de TVA donné, la vente se fait comme à un particulier, en vente à distance. Un n° donné que VIES ne dit '
                       'pas valide le jour même laisse la vente à la TVA française. Un produit soumis à accise vendu à un professionnel '
                       'reste à la TVA française.'},
   {'l': 'b', 'texte': 'Tout bien expédié à un professionnel sans n° valide reste à la TVA française ; le cas du professionnel sans n° '
                       'de TVA est une limite connue.'}],
 },
 {
  'id': 'QW19-10',
  'titre': 'Moyen de transport neuf, ou bien monté ou installé, vendu à un particulier de l’Union ?',
  'contexte': ('La loi n’en fait jamais une vente à distance : le moyen de transport neuf est une livraison intracommunautaire exonérée, '
               'même à un particulier ; le bien installé se taxe dans le pays de l’installation. PILIQI ne tient ni l’un ni l’autre.'),
  'opts': [
   {'l': 'a', 'texte': 'Une limite connue, dite à l’inscription : PILIQI ne tient pas ces ventes vers un autre pays de l’Union, et elles '
                       'n’entrent jamais au guichet.'},
   {'l': 'b', 'texte': 'Une case « Moyen de transport neuf » sur la fiche d’un produit, qui le vend exonéré à un particulier de l’Union ; '
                       'le bien installé reste une limite connue (écrans de plus à dessiner).'}],
 },
]

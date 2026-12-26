# Questions du lot W19 · guichet unique OSS

Sept questions à l'éditeur. Chacune s'applique sans réponse, par son option a, la recommandation de Claude, déjà écrite dans les règles proposées (`regles-proposees.md`) et dans les consignes de dessin (`consignes-w19.md`). Une réponse b ou c change les règles et les écrans que la question nomme.

## QW19-1 · D'où viennent les taux de TVA des autres pays de l'Union, et qui les tient à jour ?

**Situation.** Une société inscrite au guichet unique facture une vente à distance au taux du pays du client : 21 % en Belgique, 19 % en Allemagne, 22 % en Italie… Chaque pays a plusieurs taux, qui changent par ses lois. Aujourd'hui, nos référentiels du site ne se lisent que sur Légifrance, le BOFiP, collectivites-locales.gouv.fr et impots.gouv.fr (outillage.md l. 55), et aucun ne donne les taux des autres pays. La Commission européenne tient une base officielle, la TEDB (« Taxes in Europe Database »), remplie par chaque pays et à laquelle renvoie le guide du guichet unique ; elle se lit à une date, pays par pays.

**Option a (recommandée).** Un référentiel du site, comme les autres : par pays, chaque taux avec son libellé, sa date de début, sa date de fin et la date où l'éditeur l'a lu dans la TEDB. L'éditeur le complète par une migration ou par sa commande, à chaque changement annoncé ; PILIQI n'appelle jamais la TEDB lui-même. Sur la ligne, l'établissement choisit le taux dans la liste du pays, le taux normal d'office (guichet-unique-oss.md l. 33 à 36 ; ajout à outillage.md l. 55).

**Option b.** Même référentiel, mais chaque taux se lit sur la source nationale de son pays (journal officiel, site de l'administration fiscale), la TEDB ne servant que d'index : plus sûr, plus long pour l'éditeur (27 pays).

**Option c.** Pas de référentiel : l'établissement tape le taux sur chaque ligne, PILIQI vérifiant seulement qu'il est entre 0 % et 27 %. Plus simple, mais rien n'empêche un taux faux, et la déclaration en dépend.

**Écrans changés.** Avec b : aucun (la bande de N7.14 change de source). Avec c : N7.14-fiche-facture-vente-a-distance-taux-du-pays montre un taux tapé, et la bande ne cite plus la TEDB.

## QW19-2 · Dans quelle formule est le guichet unique ?

**Situation.** Une société au-delà du seuil de 10 000 € ne peut plus vendre à distance que par le guichet unique. La page « TVA » et la CA3 notée sont dans l'Étendue et la Complète (abonnements-formules.md l. 22). Une fonction qu'aucune ligne des formules ne range est dans chaque formule (l. 20).

**Option a (recommandée).** Le guichet unique est dans chaque formule : l'inscription notée, la vente au taux du pays du client, la déclaration préparée, ses notes et son registre. Sinon, une société de la Simple qui a dépassé le seuil reste bloquée, alors que la loi l'oblige à déclarer. La page « Guichet unique (OSS) » s'ouvre depuis « Ventes à distance dans l'Union », et aussi depuis « TVA » là où la formule l'a (guichet-unique-oss.md l. 90).

**Option b.** L'inscription, la vente au taux du pays et le registre (CSV) dans chaque formule ; la déclaration préparée, ses notes et son « À faire » dans l'Étendue et la Complète, comme la CA3 notée. Dans la Simple et l'Essentielle, la société remplit le portail depuis le registre.

**Écrans changés.** Avec b : la page « Guichet unique (OSS) » (N7.15-…) dit, dans la Simple et l'Essentielle, « Dans votre formule, téléchargez le registre du trimestre pour remplir votre déclaration sur impots.gouv.fr. », sans tableau ni notes ; une image en plus.

## QW19-3 · Dans quel compte va la TVA due au guichet unique ?

**Situation.** La TVA d'une vente du guichet est due au pays du client, payée à la DGFiP qui la reverse. Le plan de comptes de PILIQI a `44571x` pour la TVA collectée en France et `4673` « TVA étrangère à régulariser » (comptabilite.md l. 66 et l. 68), qui est une créance : la TVA payée à l'étranger sur des achats, à se faire rembourser.

**Option a (recommandée).** Un compte `44575` « TVA due au guichet unique (OSS) », sous `4457` (taxes collectées), crédité à la vente, soldé par le paiement noté contre la banque ; l'écart entre la TVA des documents et celle du portail en `658` ou `758`, comme pour la CA3 (guichet-unique-oss.md l. 81 à 83 ; ajout à comptabilite.md l. 66).

**Option b.** Le compte `4673`, déjà là : une seule ligne de plan, mais une dette et une créance mêlées.

**Option c.** Un sous-compte de `44575` par pays (`445751` Allemagne…), utile à un cabinet qui rapproche pays par pays, mais 27 comptes en plus.

**Écrans changés.** Aucun écran du lot ne montre le compte ; la question change la comptabilité générée (lot de la comptabilité).

## QW19-4 · Que devient la case « Le seuil de 10 000 € HT des ventes à distance est dépassé » quand la société est inscrite ?

**Situation.** Le propriétaire coche cette case datée pour un dépassement que PILIQI ne voit pas (territoires-et-ventes-hors-de-france.md l. 71 et l. 72) ; cochée, elle fait refuser toute vente à distance. Une fois la société inscrite au guichet unique, le seuil ne décide plus rien : toute vente à distance se taxe dans le pays du client, même sous le seuil.

**Option a (recommandée).** Tant que dure l'inscription, la case ne se demande plus et ne se montre plus à cocher ; ses coches passées restent lisibles, avec leur date et leur auteur ; le cumul reste montré pour mémoire. À la fin de l'inscription, la case revient, et avec elle le refus (guichet-unique-oss.md l. 23 et l. 29 ; ajout à territoires-et-ventes-hors-de-france.md l. 71).

**Option b.** La case reste à cocher pendant l'inscription, sans effet sur les ventes, pour que la société garde la trace de ses dépassements de l'année, utile si elle sort du guichet.

**Écrans changés.** Avec b : N7.8-ventes-a-distance-inscrite-au-guichet-unique garde le bloc « Seuil dépassé hors de PILIQI » avec sa case à cocher.

## QW19-5 · Quel prix pour un article vendu au taux d'un autre pays ?

**Situation.** Le prix d'un article est un prix TTC, à la TVA française (prix-et-tva.md l. 22). Vendu à distance en Belgique, il prend 21 % au lieu de 20 %. Pour une vente exonérée, PILIQI garde le prix hors taxe, « calculé de la même façon » (prix-et-tva.md l. 130).

**Option a (recommandée).** On garde le prix hors taxe : le PU HT d'un article, calculé comme pour une vente exonérée, puis le PU TTC vaut ce PU HT × (1 + le taux du pays), arrondi une fois au centime. Les Écouteurs Bluetooth à 39,90 € TTC (PU HT 33,25 €) se vendent 40,23 € TTC en Belgique, 39,57 € en Allemagne. La marge reste la même partout (guichet-unique-oss.md l. 38 à 41).

**Option b.** On garde le prix TTC : 39,90 € partout, le hors taxe baissant quand le taux monte (32,98 € à 21 %). Le client paie le prix affiché en ligne, mais la marge change selon le pays.

**Écrans changés.** Avec b : N7.14-fiche-facture-vente-a-distance-taux-du-pays montre 39,90 € et 19,90 € TTC, et ses totaux changent.

## QW19-6 · Qui note le dépôt et le paiement d'une société qui a un cabinet lié ?

**Situation.** Avec un cabinet lié, la CA3 se télétransmet par le chef de mission après l'accord du propriétaire (declaration-de-tva.md l. 36). La déclaration du guichet unique ne se télétransmet pas : elle se dépose sur le portail, par la société ou par son expert-comptable, qui peut y avoir une délégation. Sans cabinet lié, le propriétaire et l'expert-comptable déclaré notent la CA3 (l. 53).

**Option a (recommandée).** Le propriétaire, l'expert-comptable déclaré qui voit la TVA de la société et, dans le dossier, le chef de mission d'un cabinet lié qui voit la TVA de la société notent le dépôt et le paiement ; l'échéance du dossier devient « faite » au dépôt noté (guichet-unique-oss.md l. 69 ; ajouts à isolation-cabinets.md l. 27 et production-comptable-du-cabinet.md l. 31).

**Option b.** Seul le propriétaire note, même avec un cabinet lié, qui ne fait que lire ; l'échéance du dossier devient « faite » quand le propriétaire note le dépôt.

**Écrans changés.** Avec b : N14.5-guichet-unique-oss-cabinet dit « Le propriétaire de la société note le dépôt et le paiement. » au lieu de la phrase sur le chef de mission ; E3.13 dit « déposée par la société ».

## QW19-7 · Que devient la vente à distance d'une société sortie du guichet unique ?

**Situation.** L'inscription au guichet unique vaut renonciation au régime des petits vendeurs à distance (BOI-TVA-DECLA-20-20-60-10, § 120). Cette option couvre l'année où elle prend effet et les deux années civiles suivantes, puis se renouvelle de deux ans en deux ans, sauf dénonciation écrite au service des impôts au plus tard le 31 octobre de la dernière année d'une période, qui prend effet le 1er janvier suivant (BOI-TVA-CHAMP-20-50-40-20, § 250 et 260, écrit pour l'ancien article 259 D ; le décret de CIBS L. 232-17 est à relire). Sortie du guichet, une société encore liée par l'option doit s'immatriculer dans chaque pays de ses clients, ce que PILIQI ne tient pas ; son option dénoncée et finie, elle revient, sous le seuil, à la TVA française.

**Option a (recommandée).** Après la fin de l'inscription, toute vente à distance est refusée dans PILIQI, avec le message de guichet-unique-oss.md l. 29 ; PILIQI ne note pas la dénonciation de l'option ; une nouvelle inscription notée lève le refus. C'est une limite connue (ajout à activites-et-limites.md l. 54). Aucune vente ne se taxe à tort en France.

**Option b.** Le propriétaire note aussi, sur la page « Ventes à distance dans l'Union », la dénonciation de l'option (sa date, dans la dernière année d'une période, au plus tard le 31 octobre) ; du 1er janvier suivant, la vente à distance reprend la règle du seuil.

**Écrans changés.** Avec b : une fenêtre de plus à dessiner, « Noter la dénonciation de l'option » (N7.8), et la phrase de la fenêtre « Noter la fin de l'inscription » dit que la vente reprend la règle du seuil à la fin de l'option dénoncée.

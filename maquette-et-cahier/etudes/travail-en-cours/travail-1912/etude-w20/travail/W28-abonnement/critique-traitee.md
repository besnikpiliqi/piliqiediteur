# Critique de la proposition traitée

Proposition « Abonnement des cabinets d'expertise comptable », corrigée le 22/12/2026 d'après sa relecture (16 défauts). Fichiers corrigés, dans ce dossier :

- `proposition.md` : pour l'éditeur (résumé d'une page, ce que font les autres, décisions, questions) ;
- `proposition-regles-tables-tests.md` : nouveau, pour le lot (ordre d'application, règles ligne par ligne, tables, tests) ;
- `questions.md` : les questions QCAB1 à QCAB10, avec le même texte que le § 4 de `proposition.md` ;
- `ecrans-a-dessiner.md` : 43 écrans.

La version d'avant la correction est gardée dans `outils-correction/proposition-avant-critique.md` et `outils-correction/ecrans-avant-critique.md`.

Toutes les pages citées ci-dessous ont été relues le 22/12/2026, sans rien dire du projet. Là où je ne suis pas d'accord avec la critique, la preuve est donnée.

## Défaut 1 (bloquant) : la proposition n'était pas à jour de la carte du 22/12

**Fait** :

- La proposition est réécrite sur la carte : forfait de 13 €, neuf fonctions dont « Stockage », 1 Go compris, caisse comprise dans le forfait. « Stock et fidélité » n'apparaît plus que pour dire que « Stockage » la remplace, et dans les textes d'avant que la proposition cite pour les changer (cabinets.md l. 102 de W28).
- Place de l'Offre cabinet : **20 Go** (prix proposé, à décider par l'éditeur) pour ses propres pièces et celles de ses dossiers non liés, puis **5 € HT par mois par tranche de 100 Go** (prix proposé). C'est la vraie borne propre au cabinet que demande la critique.
- « Stockage » est **refusé** à un cabinet : la carte le vend 5 € pour une place sans limite, ce qui ne borne rien pour un cabinet qui garde les pièces de ses dossiers.
- QCAB9 est réécrite. Elle tranche la place du cabinet, chiffres à l'appui, et dit qu'elle remplace la question Q15 du passage à la carte (`carte/questions.md`). Cette Q15 proposait que « Stockage » et le 1 Go vaillent pour le cabinet comme pour toute société.
- La phrase « borné par la limite de stockage » est retirée. Le coût est maintenant borné par ce qui est donné (3 membres, 20 factures, 20 Go).
- La valeur donnée est recalculée à environ 89 € HT par mois : 74 € de forfait et de fonctions, 10 € de comptes et l'équivalent de « Stockage », 5 €, pour 19 Go de plus.
- Le compteur de place est ajouté. Il se met à jour sous verrou à chaque dépôt (table `place_utilisee_societe`), avec ses tests, dont deux dépôts en même temps dans le groupe `concurrence`.

**Vérifié** :

- Les ordres de grandeur de la critique tiennent avec 0,014 € par Go et par mois : 5 € ÷ 0,014 ≈ 357 Go, et 1 000 Go × 0,014 = 14 € à dix ans.
- Le prix de 0,014 € vient de la plaquette OVHcloud (fichier du 13/02/2025, https://ovhcloud.com/sites/default/files/external_files/ovhcloud-info-object-storage-fr.pdf, « ~€14 » par To et par mois sur trois zones). C'est une estimation d'un autre hébergeur (défaut 12).

**Choix fait parmi ceux de la critique** : 20 Go plutôt que 1 Go. Avec 1 Go, un cabinet est bloqué dès ses premiers dossiers non liés (hypothèse : 1 Go par dossier et par an). Avec 20 Go, un cabinet de 5 dossiers n'achète sa première tranche que la 5e année (20 Go tout juste sont atteints à la fin de la 4e). Le coût reste borné : 20 Go valent environ 0,28 € par mois.

## Défaut 2 (important) : les tables partaient de l'ancien modèle

**Fait** : `proposition-regles-tables-tests.md`, § 3.2.

- Les tables sont celles de la carte. `formules_abonnement` est retirée.
- `tarifs_abonnement` a une ligne datée par offre : la carte et l'Offre cabinet. Celle du cabinet est à 0 €, avec 3 comptes, 1 établissement, 20 factures, 20 Go et sa tranche. Ses contraintes sont nommées par offre. Un cabinet lit la ligne de l'Offre cabinet pendant une période de son offre, sinon celle de la carte pour ses prix ; il lit toujours celle de l'Offre cabinet pour sa place et ses fonctions refusées. Ainsi le cabinet hors offre (QCAB4) se facture au prix de la carte, ce qu'une clé par type de société ne permettait pas.
- `tarifs_fonctions` gagne la colonne `statut` : `payante`, `comprise` ou `refusee`.
- Dans `fonctions_societe` :
  - une clé composée (`societe_id`, `type_societe`) est ajoutée ;
  - l'origine `offre_cabinet` est ajoutée ;
  - le déclencheur `fonctions_societe_permise` refuse à un cabinet toute fonction marquée refusée.

  Un contrôle simple ne suffit pas ici : le statut dépend de la ligne de tarif datée.
- Aucune table de périodes de caisse : la règle est « aucun écran ni aucune route de vente au comptoir pour un établissement d'un cabinet ».
- `reglages_abonnement` gagne la sorte `tranches_place`, réservée au cabinet.
- La table de la place utilisée sert aussi au cabinet.
- La fiche complète de l'arrêt pour impayé est écrite (tables `arrets_options_cabinet` et `comptes_gardes_arret`). Plus rien n'est « à décider au lot ».

## Défaut 3 (important) : le point où un cabinet gratuit coûte plus qu'il ne rapporte n'était pas calculé

**Fait** :

- Le § 2 a) a un tableau. Il donne :
  - le coût d'un cabinet par mois : environ 1,11 € au bas, 7,78 € au haut, place comprise, sans l'hébergement ni l'aide, qui ne sont pas chiffrés ;
  - le revenu d'un client lié : de 28 à 51 € ;
  - ce qui reste d'un client lié : environ 12,72 € au pire, pour un cabinet qui n'a que lui ;
  - le cas d'un cabinet sans client lié, qui ne couvre jamais son coût.
- La phrase « un seul client lié couvre largement le coût » est remplacée par ce calcul.
- Un second tableau pour l'Offre de bienvenue :
  - coût réel de 5,82 à 45,84 €, couvert entre le 1er et le 4e mois payé ;
  - prix non perçu de 84 à 237 €, montré à part.
- La proposition dit que la part des cabinets sans client n'est pas connue.
- Le coût est borné par ce qui est donné, jamais par les clients.

**Vérifié** : https://www.superpdp.tech/tarifs dit « Minimum de facturation (au global) : 10,00 €HT par an ». La page ne dit pas si ce minimum vaut par société : c'est marqué « portée non vérifiée ». Le tableau donne donc 0,50 € ou 0,83 € par mois.

**Nuance** : la critique trouve qu'il reste « environ 13 € » d'un client lié. Avec la place comprise du cabinet (0,28 €), il reste 12,72 €.

## Défaut 4 (important) : le prix pousse à ne pas lier les clients

**Fait** :

- QCAB9 montre l'arbitrage avec des chiffres. Un tableau compare quatre options pour 30 et 150 dossiers, liés et non liés, avec le coût de la place à dix ans.
- La proposition dit clairement qu'aucune option ne retire au client son intérêt à ne pas se lier (15 € HT par mois de « Votre comptable »). Lié, avec la comptabilité tenue par son cabinet, il paie au moins 51 € HT par mois.
- Elle le présente à l'éditeur comme un arbitrage d'argent qui lui revient.
- La question écrite pour l'Ordre demande aussi si un prix sur les seuls dossiers de clients non inscrits est permis.

**Je ne suis pas la recommandation de la critique** (un nombre de dossiers compris, puis un prix par dossier), que j'ai gardée comme option b.

- Je recommande la borne de place (option a). La seule chose dont le coût grandit, ce sont les pièces des dossiers non liés. La borne de place la fait payer à son coût réel : un dossier lié ne prend pas de place au cabinet, puisque ses pièces sont chez le client, qui paie sa propre place.
- Un prix par dossier ferait payer environ 200 € HT par mois à un cabinet de 150 dossiers (option b, 2 € au-delà de 50), liés ou non. Or la place de ses dossiers non liés coûte au plus environ 21 € par mois au bout de dix ans (1 500 Go à 0,014 € par Go, hypothèse haute). Ce prix va aussi contre la demande de l'éditeur d'un accès gratuit.
- Les deux options sont chiffrées côte à côte : l'éditeur choisit.

## Défaut 5 (important) : la règle contre la fraude du seuil ne tenait pas

**Fait** (décision b, option b, et tests « Seulement avec un seuil ») :

- Un client ne compte qu'après trois factures de PILIQI payées après son Offre de bienvenue.
- Le cabinet ne voit que le total.
- Plus de grâce quand la baisse vient d'une suspension.
- L'origine « déclaration » est retirée (cabinets.md l. 16).
- Les lectures entre sociétés (même adresse, même empreinte de paiement) sont abandonnées, puisqu'elles ne sont pas dans `isolation-et-lectures.md`.
- Les tests « faux clients invités + Offre de bienvenue + impayé » sont ajoutés.
- La proposition dit que ce défaut ne compte que si l'éditeur choisit cette option.

**Ajout** : un risque reste. Un cabinet qui a peu de clients peut déduire du total qu'un client n'a pas encore payé, ce qu'abonnements.md l. 38 interdit de lui laisser voir. Le risque est écrit dans la proposition.

## Défaut 6 (important) : le client n'apprenait pas que son cabinet utilise PILIQI pour 0 €

**Fait** : une phrase est ajoutée sur la page de l'invitation et sur la page « Mon cabinet » du client (fonction « Votre comptable », nom de isolation-cabinets.md l. 50 ; écrans 30 et 37). La règle est écrite (`proposition-regles-tables-tests.md`, règle 33) et le test en navigateur est ajouté.

**Texte changé par rapport à la critique** : la phrase proposée, « Votre cabinet utilise PILIQI sans payer », serait fausse pour un cabinet qui paie des options : membres au-delà de 3, autres bureaux, factures en plus, place au-delà de 20 Go. Une annonce de gratuité inexacte est ce que la proposition veut éviter (code de la consommation, L. 121-4, 19°, lu en traduction anglaise). Le texte retenu est exact dans tous les cas : « L'offre de base est à 0 € HT pour tout cabinet vérifié à l'Ordre, que vous vous inscriviez ou non ; PILIQI ne verse rien à votre cabinet. »

## Défaut 7 (important) : une promesse de la page de l'invitation pouvait ne pas être tenue

**Fait** :

- La page de l'invitation dit : « Vos 3 premiers mois de forfait et de fonctions sont offerts par PILIQI, une seule fois par SIREN en trois ans. »
- Après l'acceptation, la page « Abonnement » dit soit « Offre de bienvenue : du … au … », soit « Pas d'offre de bienvenue : votre SIREN l'a déjà reçue il y a moins de trois ans. », sans date. Les écrans 33 et 36 sont ajoutés.
- Le test « aucun message » est remplacé par le test de cette phrase.
- Cette phrase ne dit que l'existence d'une inscription passée du même SIREN, sans son identité, ce que permet déjà isolation-et-lectures.md l. 82 et 83.

**Texte changé par rapport à la critique** : la phrase proposée, « offerts à la première inscription de ce SIREN sur PILIQI », ne correspond pas à la règle, pour deux raisons :

- Le registre ne garde que les SIREN qui ont **reçu** l'offre, pendant trois ans. Un SIREN déjà inscrit une fois sans l'offre (inscription seul, puis effacement) la reçoit à son invitation. Un SIREN qui l'a reçue il y a plus de trois ans la reçoit de nouveau.
- Dans ces deux cas, « première inscription » promettrait moins que ce qui est donné, et la phrase serait inexacte.

La condition écrite est donc celle de la règle.

## Défaut 8 (important) : l'impayé du cabinet était sans fin et compliqué

**Fait** (décision h, QCAB8, règle 23, tables et tests) :

- Au 30e jour, la société n'est pas suspendue. Les membres au-delà de 3, les autres bureaux et les tranches de place s'arrêtent, et ces jours ne se facturent pas.
- Les factures en plus continuent au prix choisi de 0,20 € HT, et non à 0,30 €. PILIQI n'arrête jamais une facture.
- Le choix tient en une phrase : le propriétaire choisit les 3 membres qui restent, sinon restent les 3 comptes les plus anciens.
- Un compte arrêté garde ses rôles dans les dossiers. Ce qu'il devait signer attend sa reprise ou un autre signataire.
- Les tests des bureaux et des factures pendant l'impayé sont ajoutés.

**Fin de l'impayé, choix différent de la critique** :

- La critique propose qu'après trois mois, l'éditeur mette fin aux options, l'Offre cabinet restant. Cela arrête la dette, mais la dette déjà due resterait sans suite, pendant que le cabinet garde son offre.
- Je propose qu'après trois mois d'arrêt et une nouvelle mise en demeure, la société puisse être suspendue comme toute société. C'est la règle commune (abonnements.md l. 68 à 72), qui mène ensuite à la résolution.
- La suspension ne coupe que l'accès du cabinet : ses liens restent (cabinets.md l. 34).

## Défaut 9 (important) : QCAB4 trop compliquée, avec des trous

**Fait** : QCAB4 tient en trois phrases.

- L'offre vaut dès la validation.
- Le délai de 60 jours est fixe, et l'éditeur s'engage à traiter une demande complète en 10 jours ouvrés au plus (délai proposé, à décider par l'éditeur). Sans vérification au 60e jour, ou dès le jour où une radiation est constatée, l'espace du cabinet se lit et s'exporte seulement, sans production ni nouveau dossier.
- Hors de l'offre (au 60e jour, ou à la fin du mois qui suit la radiation), la société paie comme une entreprise, au prix de la carte : forfait de 13 € avec 1 compte compris, autres comptes à 5 €, fonctions reprises ; sa place reste de 20 Go et de ses tranches, sans rien effacer. Exemple : avec 3 membres et 15 Go, 23 € HT par mois.

Les deux trous sont fermés : l'espace de production n'est pas compris dans les 13 €, et un cabinet radié ne garde que la lecture et l'export, dès le jour où la radiation est constatée ; seul son prix change à la fin du mois suivant. Les règles changées sont abonnements-formules.md l. 27 et cabinets.md l. 30, 31 et 34. L'écran de la lecture seule et ses tests sont ajoutés.

## Défaut 10 (important) : une analyse était présentée comme la loi

**Fait** : le texte de la critique est repris (résumé, décision b, QCAB2). La phrase qui explique la différence avec l'option b est ajoutée : les deux avantages dépendent des clients ; le seuil se gagne par palier, et non client par client.

**Vérifié** :

- Article 24, dans l'export Légifrance de l'ordonnance n° 45-2138, version en vigueur au 10/01/2022 (https://www.enseignementsup-recherche.gouv.fr/sites/default/files/2022-01/ordonnance-n-45-2138-du-19-septembre-1945-portant-institution-de-l-ordre-des-experts-comptables-et-r-glementant-le-titre-et-la-profession-d-expert-com-16253.pdf) : « des honoraires qui sont exclusifs de toute autre rémunération indirecte, d'un tiers, à quelque titre que ce soit ». La version d'aujourd'hui n'est pas vérifiée : Légifrance refuse la lecture (403).
- FAQ de Bretagne (https://www.bretagne.experts-comptables.fr/faq/) : « la rémunération du professionnel sous forme de commission est interdite ».
- Conditions des cabinets de Pennylane, version du 16/12/2025 (https://assets.ctfassets.net/b76knntgaaiu/5xI5OW53DQCseVvcsO0mlS/3f83a47a18631c1ed09ea9e23a3ab6b9/PENNYLANE_CABINETS_CGPU_DEC25.pdf), art. 12.4 « Remise » : « Dans le cas où le montant des remises accordées par Pennylane excéderait le montant de la facture sur un mois donné, cet excès ne sera pas facturé à Pennylane ni transféré sur la facture du mois suivant. »

**Nuance** : l'article 12.4 ne dit pas sur quoi reposent ces remises, et rien dans ces conditions ne les lie aux clients ou au revenu apporté. Ce lien ne se lit que dans des données de la page des cabinets, non affichées (non vérifié). La proposition écrit donc « des remises sur la facture du cabinet », sans dire « selon le revenu apporté ».

## Défaut 11 (important) : des tests manquaient

**Fait** (`proposition-regles-tables-tests.md`, § 3.4) :

- **Place du cabinet** :
  - dépôt à 20 Go tout juste, et un octet de plus ;
  - même chose avec une tranche (120 Go) ;
  - alerte à 80 % ;
  - ajout et retrait d'une tranche ;
  - ce qui ne compte jamais ;
  - contrôle de chaque nuit.
- **Concurrence** :
  - deux dépôts près de la limite ;
  - un dépôt pendant le retrait d'une tranche ;
  - deux acceptations du même SIREN.
- **Page de l'invitation** pour un SIREN qui a déjà eu l'offre, et la même chose au bout des trois ans.
- **Faux clients** avec l'option b.
- **Bureaux et factures** pendant un impayé.
- **Refusés à un cabinet** : les écrans de la caisse (vente au comptoir), « Votre comptable », « Devis en ligne », « Stockage ». Ce test remplace celui de « Stock et fidélité ». Le registre, les clôtures automatiques, les archives et l'attestation restent, et sont testés.
- **Navigateur** : messages de place pleine (propriétaire et membre) et phrase sur l'offre de base chez le client.

**Écart avec la critique** : la limite testée est de 20 Go et non de 1 Go, à cause du choix fait au défaut 1. « Stockage » se teste comme refusé.

## Défaut 12 (mineur) : sources mal citées

Chaque citation a été relue le 22/12/2026 et corrigée (§ 1.1 et 1.3).

1. **Cloxo** (https://cloxo.app/fr/comptables) : confirmé. « jusqu'à 2 ans et 35 jours après son inscription » et « Vous ne recevez pas de commission. » La proposition ne dit plus « 12 mois ».
2. **Liflio** (https://liflio.com/accountants) : confirmé. 30 % « for as long as they stay subscribed » et « €0 in commission ».
3. **FAQ de Bretagne** : confirmé. Aucune date, seulement « Copyright 2026 ». Elle est marquée « non datée ».
4. **Pennylane** : confirmé. L'article (https://www.pennylane.com/fr/blog/contenu-expert-comptable/cno-2023-questions-pennylane) est « Mise à jour le 13 juin 2024 ». La page d'aide (https://help.pennylane.com/fr/articles/18631-creer-un-acces-pour-son-expert-comptable) dit « 8€/mois/dossier » sans « HT ».
   **Nuance** : les conditions des cabinets (version du 16/12/2025, art. 12.1) disent « Tous les prix s'entendent hors taxes ». Les deux sont cités.
5. **Sage** (https://cjec.anecs-cjec.org/reduction/sage/) : confirmé. Aucune date, seulement « Copyright 2023 ». Elle est marquée « non datée ».
6. **Axonaut** (https://axonaut.com/affiliation) : confirmé. Le programme est ouvert à tous les apporteurs (« Consultants, accountants, coaches, agencies, business networks »).
   **Erreur de plus, corrigée** : la proposition disait « 15/20/25 % pendant 12 mois ». Or le niveau Gold donne 25 % sur tous les clients tant que l'apporteur reste Gold, sans limite de 12 mois. Les seuils sont de 200, 500 et 1 000 € HT par mois apportés dans l'année, et la commission n'est versée qu'une fois que le client a payé 300 € HT.
7. **Stockage** : le prix d'OVH est marqué « estimation d'un autre hébergeur » ; PILIQI est hébergé chez Scaleway (outillage.md l. 73). La page des tarifs de Scaleway (https://www.scaleway.com/fr/tarifs/storage) refuse la lecture (403). Un moteur de recherche en cite environ 0,0146 € HT par Go et par mois : non vérifié.
8. **Stripe** : la mention « non vérifié » est remplacée par le renvoi aux règles. Chaque société a son propre compte Stripe Standard, paie ses frais, sans frais de plateforme (integrations-et-paiement-en-ligne.md l. 16 et 24).

## Défaut 13 (mineur) : « ce qui ne dépend pas de ses clients » était faux

**Fait** : « Il ne paie que ce qui ne dépend pas de l'inscription de ses clients sur PILIQI » (QCAB1 a). Le résumé dit « son propre usage en plus ».

## Défaut 14 (mineur) : registre des SIREN de dix ans, sans uuid

**Fait** :

- La durée est de **trois ans** (durée proposée, à décider par l'éditeur), avec sa raison : l'abus à empêcher vaut 237 € au plus, et les dix ans des factures viennent d'une obligation légale. Elle est la même partout : QCAB5, règles 10, 22, 43, 46 et 47, table, tests, page de l'invitation.
- La table `sirens_offre_bienvenue` a un `uuid`. Sa seule fonction, `SECURITY DEFINER`, rend l'uuid de la ligne créée, ou rien.

**Correction d'un renvoi de la critique** : la règle « ne rendant que son uuid » est à la ligne **147** de tables-de-la-base.md, et non 145. La ligne 145 parle de la liste des sociétés qu'une tâche doit traiter.

## Défaut 15 (mineur) : l'ordre d'application avec W28 et la carte n'était pas dit

**Fait** (`proposition-regles-tables-tests.md`, § 3.0 et 3.1) :

- L'ordre est : lot W28, passage à la carte, puis cette proposition.
- Chaque ligne dit de quel texte elle part : la règle d'aujourd'hui, le texte de la carte ou celui de W28. Le texte de la carte est repris, et seule sa phrase du cabinet est remplacée. Les « départs » ont été vérifiés, pour tous les fichiers touchés, sur la liste des lignes que la carte réécrit (`carte/propositions-regles.md`) et sur celle de W28 (`W28/propositions-regles.md`) ; les règles 7, 9, 18, 19, 25, 27, 48 et 50 partent du texte de la carte, et la règle 7 cite son texte nouveau.
- Toutes les lignes que la carte laisse « en attente de la page dédiée » sont traitées :
  - abonnements-formules.md l. 27, 37, 38 et « Fonctions prises » ;
  - abonnements.md l. 20, 28, 32, 38, 51 et 92 ;
  - cabinets.md l. 35 et 97 ;
  - charges-et-tva.md l. 12 ;
  - declaration-de-tva.md l. 52 ;
  - ecrans.md l. 100 ;
  - tableau-de-bord.md l. 91 ;
  - societe-et-etablissements.md l. 54 ;
  - emails-audit-fichiers.md « Place des fichiers déposés » ;
  - .claude/feuille-de-route.md l. 27.
- La ligne 102 que W28 ajoute à cabinets.md disait « le stock et la fidélité ». Elle est corrigée en « « Devis en ligne », « Votre comptable » ni « Stockage » ».

**Précisions** :

- La version finale de W28 (`W28/propositions-regles.md`) ne change pas abonnements-formules.md. Seule son étude des besoins (point 25) le proposait. Il n'y a donc pas de texte concurrent à cette ligne.
- W28 change inscription-et-verification.md l. 71, que cette proposition ne touche pas (elle touche la l. 67).
- Les propositions de la carte sont à rebaser sur « pas d'option caisse, caisse au forfait » avant d'être appliquées : leurs règles le sont déjà (commit e1a783f2), leur relevé du plan et des tables pas encore.

## Défaut 16 (mineur) : texte trop long et trop technique

**Fait** :

- Un résumé d'une page est placé en tête de `proposition.md` :
  - ce que font les autres, en cinq lignes ;
  - la solution en six lignes ;
  - les exemples chiffrés du petit (5 clients), du moyen (30) et du grand cabinet (150) ;
  - les trois décisions à prendre : offre du cabinet, avantage du client, place et dossiers.
- La variante des « quatre formules » est retirée.
- Les « mécanismes A et E » sont remplacés par des phrases. « prix × jours » et « empreinte de carte » ont disparu.
- Ce qui ne sert qu'au lot (règles, tables, tests : environ 37 000 caractères) est déplacé dans `proposition-regles-tables-tests.md`.

**Limite** : `proposition.md` fait environ 65 000 caractères. C'est encore long, parce que la critique demande des ajouts : tableaux de coût, arbitrage de QCAB9, impayé et invitation. Mais l'éditeur peut s'arrêter au résumé et aux questions.

## Autres corrections faites en relisant

- La caisse n'est pas une option : elle est au forfait. Un cabinet n'a pas les écrans de la caisse (vente au comptoir) ; son registre, ses clôtures automatiques et l'attestation restent.
- La page « Abonnement » de la société n'affiche pas de facture à 0 € : le plan refuse déjà une facture dont le total HT n'est pas positif.
- Les exemples du résumé sont recalculés ligne par ligne (membres, bureaux, factures par 10, tranches de place) :

  | | 1re année | 5e année |
  |---|---|---|
  | Petit cabinet | 0 € | 5 € |
  | Moyen cabinet | 16 € | 21 € |
  | Grand cabinet | 113 € | 143 € |

## Fichiers de la critique hors du dossier permis

La critique a rangé ses PDF téléchargés (guide QuickBooks, conditions des cabinets de Pennylane, plaquette OVH, ordonnance de 1945) dans `/tmp/claude-0/s/776445562285/scratchpad/relecture-w28ab`. Ce dossier est hors de celui où j'ai le droit d'écrire : je ne l'ai pas effacé. Il peut l'être. Mes propres téléchargements de vérification sont dans `dl/verif-critique/`, dans ce dossier.

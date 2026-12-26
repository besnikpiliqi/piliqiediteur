# cahier/2
B='2-base-de-donnees/'
FA=B+'formules_abonnement.md'
e(FA,1,'# `formules_abonnement`',"Table à redessiner pour la carte : référentiel daté du forfait, des fonctions et des options (nom à trancher au lot, L90) au lieu d'une formule à prix par établissement.")
e(FA,8,'chacune avec son prix mensuel HT par établissement compté',"Prix par société : forfait, chaque fonction, chaque option (établissement, compte, facture, au-delà, caisse), plafond, datés ; Q24.1 close.")
e(FA,14,'lu par la page publique des abonnements',"Lectures inchangées : forfait, fonctions et options (jamais un forfait propre à une autre société).")
e(FA,17,'son prix mensuel HT par établissement compté, ses limites',"Rôle : versions datées du forfait, des fonctions et des options avec leurs prix.")
e(FA,23,'la formule, commune à ses versions (une seule sous Q24.1, option a)',"Code : forfait ou code de fonction ou d'option (neuf fonctions), commun à ses versions.")
e(FA,25,'entreprise ou cabinet quand la formule n\'est ouverte qu\'à l\'un',"Type de société : sert au cabinet à part (W28) et à ne jamais proposer au cabinet la caisse, « Votre comptable » ni « Stock et fidélité ».")
e(FA,26,'centimes : prix HT d\'un établissement compté pour un mois entier',"Prix : de la société pour le forfait et les fonctions, par unité pour les options ; ajouter comptes et factures compris, établissement compris, plafond (79 € HT).")
e(FA,27,'limites de la formule, vides tant que l\'éditeur n\'en a pas décidé',"Limites à écrire : 1 établissement, 1 compte, 20 factures, plafond de 79 €.")
e(FA,28,'fonctionnalités de la formule, pour la page publique',"Fonctions = l'énumération fermée des neuf fonctions (et le forfait), lue aussi par la garde.")
e(FA,39,'`formules_abonnement_prix_positif` : `prix_mensuel_ht > 0`',"Contraintes à étendre aux options et au plafond (prix positifs).")
e(FA,50,'sur la dernière version d\'une formule',"Figée : la version d'un forfait, d'une fonction ou d'une option.")
e(FA,51,'refuse deux versions d\'une même formule valables un même jour',"Pas de chevauchement par code (forfait, fonction, option), annonce trois mois avant une hausse.")
e(FA,52,'aucune ne s\'écrit avant son accord écrit sur la formule et son prix (Q24.1, ouverte)',"Accord donné (carte, 22/12) : lignes écrites par une migration de données, sans semis.")
e(FA,54,'une ligne par formule (`developpement.md`',"La page publique lit une ligne par code (forfait, fonction, option).")
e(B+'abonnements.md',8,'ne se crée qu\'avec l\'accord de l\'éditeur sur la formule',"« Sur les fonctions et leurs prix » (donnés) ; restent Q24.4 (close) et Q24.5.")
e(B+'abonnements.md',17,'sa formule, son début à la validation',"Rôle : l'abonnement et ses fonctions datées (table des choix de la société) au lieu d'une formule.")
e(B+'abonnements.md',24,'`formule_code` | varchar(30)',"Supprimer `formule_code` : les fonctions, options, caisses, factures et paiement choisis se gardent datés dans une table de la société (`formules_societe` du plan, à renommer).")
e(B+'abonnements.md',63,'refuse un `formule_code` qu\'aucune ligne',"Déclencheur à remplacer : un code de fonction ou d'option inconnu ou interdit au type de société (caisse et « Votre comptable » pour un cabinet) refusé.")
e(B+'abonnements.md',56,'`abonnements_formule_connue`',"Déclencheur à remplacer (voir ligne 63).")
L=B+'lignes_facture_editeur.md'
e(L,8,'une ligne par établissement compté, ou la ligne « Espace du cabinet »',"Lignes de la carte : forfait, une par fonction, plafond (montant négatif) "+D+" (QR3), établissements, comptes, factures, au-delà, caisses par établissement.")
e(L,25,'etablissement ou espace_cabinet',"Valeurs d'`objet` à ajouter : forfait, fonction, plafond, compte, facture, facture_au_dela, caisse.")
e(L,29,'version de la formule appliquée à ces jours',"Référence la version du forfait, de la fonction ou de l'option appliquée.")
e(L,49,'formule_id → formules_abonnement (id)',"Clé à renommer avec la table des prix.")
e(B+'partie-16-referentiels-du-site.md',16,'Les formules de l\'abonnement et leur prix, datés',"« Le forfait, les fonctions et les options de l'abonnement, datés ».")
e(B+'partie-01-socle.md',31,'Une ligne par établissement compté ou « Espace du cabinet »',"Ajouter les lignes forfait, fonctions, plafond, options et caisses ; « Espace du cabinet » : attend W28.")
e(B+'0-index.md',11,'`formules_abonnement` (référentiel de l\'éditeur), `abonnements`',"Index : la table des prix porte forfait, fonctions, options ; accord sur la formule (Q24.1) acquis par la carte.")
e(B+'0-index.md',356,'les formules de l\'abonnement, chacune avec son prix mensuel HT par établissement compté',"Ligne d'index à réécrire : forfait, fonctions et options datés.")
e(B+'0-controle-verifier-isolation.md',265,'| `formules_abonnement` | GLOBALE | 4 |',"Suit le nom et les requêtes de la table redessinée ; ajouter la table datée des fonctions de la société (portée SOCIETE).")
# ---------- cahier/5 ----------
P='5-plan-de-construction.md'
def p(n,anc,ch): e(P,n,anc,ch)
p(333,'L90 (`formules_abonnement`, d\'après les quatre formules du 19/12/2026)',"« D'après la carte (22/12) : forfait, fonctions, options ».")
p(343,'la formule datée de la société, `formules_societe` (L90)',"Les fonctions datées de la société (table à renommer).")
p(657,'le référentiel daté des quatre formules',"L90 : référentiel du forfait, des neuf fonctions et des options (dont la caisse) ; fonctions datées de la société ; garde par fonction.")
p(657,'menus et la palette filtrés par la formule',"« Filtrés par les fonctions prises ».")
p(660,'`abonnements-formules.md` (formules acceptées par l\'éditeur le 19/12/2026',"Entrée : règles réécrites pour la carte.")
p(661,'la formule datée de la société, que `cahier/2` ne décrit pas',"Décrire la table des fonctions, options, caisses et factures datées ; `formule_code` disparaît.")
p(663,'la page de refus « Cette fonction est dans la formule [nom]. »',"Page de refus « Cette fonction n'est pas dans votre forfait. » + « Ajouter « X » » (QR7) ; « fonction de la formule proposée » (N24.10, N24.11) supprimée.")
p(665,'les quatre formules du 19/12/2026 entrent par une migration',"Colonnes et migration de la carte : forfait 13 €, neuf fonctions, plafond 79 €, options, caisse 20 € ; « 500 factures ou plus » devient « plus de 500 ».")
p(666,'chaque fonction rangée dans l\'Essentielle, l\'Étendue ou la Complète',"Énumération `FonctionDeFormule` : les neuf fonctions de la carte, chaque lot branche la sienne (renommer au lot).")
p(667,'(la Simple, « Chaque mois » et 20 factures d\'office ; la Complète',"D'office : aucune fonction, « Chaque mois », 20 factures, sans caisse ; société invitée : « Votre comptable » (QR6).")
p(668,'la lecture `FormuleEnVigueur`',"Lecture des fonctions en vigueur (société, jour), une requête ; refus avec le message de la carte.")
p(669,'filtrés par la formule, comme ils le sont',"Menus filtrés par les fonctions ; caisse selon l'établissement.")
p(670,'la fonction `FormuleProposee` de l\'écran de choix',"Supprimer `FormuleProposee` : total en direct, « Charges » ajoutée d'elle-même, lignes grisées avec leur raison, fenêtre avant un ajout inutile.")
p(671,'le lien avec un cabinet et l\'expert-comptable déclaré, dans la Complète seule',"« Avec « Votre comptable » seulement » ; cabinet : abonnement à part (W28).")
p(672,'`abonnements.md` : « Les quatre formules » (§58)',"Titre de section à reprendre ; refaire le relevé des lots.")
p(673,'formule proposée : « Ce qu\'il vous faut » coche « TVA en temps réel »',"Calculs à remplacer : ex. forfait + TVA (8) + Charges (8) = 29 € ; toutes les fonctions = 102 €, plafonné à 79 €.")
p(675,'permise dans la formule qui l\'a et dans celles du dessus',"Test : chaque fonction permise quand elle est prise, refusée sinon (pas d'emboîtement) ; « Charges » avec TVA ou Comptabilité.")
p(676,'la formule qui change un jour donné',"Test : fonction ajoutée le jour même, retirée le 1er du mois suivant.")
p(677,'`formules_abonnement` en ajout seul',"Test de la table redessinée.")
p(678,'la formule de la société A n\'est jamais lue pour la société B',"Isolation des fonctions et caisses d'une société.")
p(679,'un changement de formule en même temps',"Concurrence : un ajout ou retrait de fonction en même temps.")
p(680,'les menus et la palette de chaque formule',"Navigateur : menus par combinaison de fonctions (cas utiles, pas toutes les 2^9).")
p(681,'une formule propre à une société n\'étant lue que pour elle',"« Forfait propre » ; table des fonctions de la société avec BelongsToSociete.")
p(682,'La formule de la société et sa garde se codent',"« Les fonctions de la société et leur garde ».")
p(723,'le choix de la formule aux premières étapes (N24.11)',"Premières étapes et invitation : choix des fonctions ; écrans à redessiner.")
p(723,'Une société invitée par son cabinet choisit sa formule',"« Choisit ses fonctions, « Votre comptable » pré-coché » (QR6).")

p(1370,'la remise de fidélité (Étendue et Complète)',"Remise : avec « Stock et fidélité ».")
p(1373,'hors Étendue et Complète, la remise refusée',"Test : sans « Stock et fidélité », refusée.")
p(1503,'dans les formules qui l\'ont, « Proposer depuis le stock bas »',"Avec « Stock et fidélité ».")
p(1512,'« Proposer depuis le stock bas » (Étendue et Complète)',"Avec « Stock et fidélité ».")
p(1515,'hors Étendue et Complète, « Proposer depuis le stock bas » refusé',"Test : sans « Stock et fidélité ».")
p(1779,'hors Étendue et Complète, refusé',"Indemnités kilométriques : test sans « Charges ».")
p(2190,'avec une autre formule que la Complète',"« Sans « Votre comptable » » : invitation « En attente » ; texte « le lien demande « Votre comptable » » (QR7).")
p(2190,'N24.14-a-faire-cabinet-attend-votre-lien',"Écrans W14 (N13.5, N24.14) à redessiner avec « Votre comptable ».")
p(2209,'invitation acceptée avec une autre formule que la Complète',"« Sans « Votre comptable » » ; « avec la Complète » : « avec « Votre comptable » ».")
p(2219,'n\'existent que dans la Complète : garde de L90',"« Avec « Votre comptable » » ; « fin par une baisse de formule » : retrait de la fonction.")
p(2350,'la comptabilité générale de la société, que la Complète ouvre',"« Que la fonction « Comptabilité » ouvre ».")
p(2354,'la comptabilité générale de chaque société dans la Complète',"« Avec « Comptabilité » » ; « Tenue par mon cabinet » avec « Votre comptable ».")
p(2355,'L90 (Complète)',"« L90 (« Comptabilité ») ».")
p(2362,'hors Complète, refusé',"Test : sans « Comptabilité ».")
p(2384,'la fin de l\'exercice de la société dans la Complète',"« Avec « Comptabilité » ».")
p(2392,'hors Complète, refusé',"Test : sans « Comptabilité ».")
p(2399,'dans chaque formule ; les cumuls du plafond',"« Dans le forfait ».")
p(2403,'le message « Important » du passage au réel hors de la Complète',"Message et écran N11.15 : « sans « Comptabilité » » (QR7).")
p(2404,'hors Complète, le message de la règle',"Sans « Comptabilité ».")
p(2407,'retiré au passage à la Complète',"Retiré à l'ajout de « Comptabilité » ; « hors de la Complète » : sans « Comptabilité ».")
p(2837,'« L\'API n\'est dans aucune formule »',"Citation à mettre à jour avec la règle.")
p(2843,'dans la Complète seule. Rien d\'autre',"Paiement par lien : avec la fonction « Paiement par lien ».")
p(2844,'L90 (Complète seule)',"« L90 (« Paiement par lien ») ».")
p(2855,'hors de la Complète, le mode ne se montre pas',"Sans « Paiement par lien » : mode absent ; avec et sans compte : grisé.")
p(2867,'mode absent à la caisse et hors de la Complète',"Test : sans « Paiement par lien ».")
p(2869,'hors Complète : tout refusé avec « Cette fonction est dans la formule Complète. »',"Message de la carte : « Cette fonction n'est pas dans votre forfait. » (QR7).")
p(2877,'#### L83 · Abonnements : quatre formules, options',"Titre : « la carte : forfait, neuf fonctions, plafond, caisses, factures comptées, paiement à l'année » ; aussi lignes 4931 et l'index 4906.")
p(2879,'Simple 13 €, Essentielle 25 €, Étendue 45 €, Complète 79 € HT par mois',"Forfait 13 € + fonctions (au plus 79 € avec lui), 1 établissement, 1 compte, 20 factures ; établissement 20 €, compte 5 €, facture 0,20 €, au-delà 0,30 €, caisse 20 € par établissement ouvert, hors plafond.")
p(2879,'de 30 à 490 à 0,20 € chacune',"« De 30 à 480 », devis au-delà de 500 (règle à jour ; le plan dit 490 et « à partir de 500 ») ; acomptes non comptés (QR1).")
p(2879,'changement de formule et ses gardes, ce que cache une baisse',"Ajout et retrait de fonctions, ce que cache un retrait ; « La formule en vigueur et la garde : L90 » devient les fonctions.")
p(2881,'Q24.1 est close (formules du 19/12/2026)',"Q24.1 : close par la carte (22/12) ; tables de la partie 24 complétées : fonctions, plafond, caisses ; `formules_societe` renommée.")
p(2883,'N24.10 « Changer votre formule »',"Écrans N24.1, N24.6, N24.10, N24.11, N24.14, page publique à redessiner pour la carte (et caisses).")
p(2885,'le forfait de chaque jour : la formule',"Forfait du jour : 13 € + fonctions plafonnées + établissements + comptes + factures + caisses ouvertes.")

p(2886,'sujet « Devis pour plus de 510 factures par mois »',"« Plus de 500 factures » (règle actuelle) ; « formule propre » : « forfait propre » ; « Changer votre formule » : « Changer vos fonctions ».")
p(2887,'« Changer votre formule et vos options » (formule, options',"« Changer vos fonctions et vos options » ; retirer « Votre comptable » finit le lien ; revenir sans rien faire revivre.")
p(2887,'la fin du lien ou de la déclaration par une baisse',"Par le retrait de « Votre comptable ».")
p(2888,'la prise de la Complète par une société validée',"Prise de « Votre comptable » par une société dont l'invitation est « En attente » ; fenêtre et messages renommés.")
p(2891,'une ligne par prix (formule, établissements en plus',"Lignes : forfait, fonctions, plafond (QR3), établissements, comptes, factures, au-delà, caisses.")
p(2897,'mois incomplet : prix × jours comptés ÷ jours du mois',"Ajouter le plafond de 79 € proratisé (QR3).")
p(2900,'l\'Étendue, 45,00 × 12 × 0,85 = 459,00 €',"Exemple à remplacer : forfait 13 € + TVA 8 € + Charges 8 € = 29,00 × 12 × 0,85 = 295,80 € ; plafond 79,00 × 12 × 0,85 = 805,80 €.")
p(2903,'chaque formule et chaque option',"« Chaque fonction, chaque option et la caisse ».")
p(2905,'baisse sous la Complète qui finit le lien à 00:00',"« Retrait de « Votre comptable » » ; « prendre la Complète » : prendre « Votre comptable ».")
p(2906,'formule propre (S290) : facturée à ses prix',"« Forfait propre » ; le quitter est une baisse ; « au plus 490 factures en plus » devient 480.")
p(2910,'deux changements de formule en même temps',"Concurrence : deux ajouts de fonction ; prise de « Votre comptable » et retrait ou refus.")
p(2881,'sans `formule_code`, remplacé par `formules_societe`',"Table des fonctions datées de la société.")

p(2929,'formule propre à une société écrite, changée ou retirée',"« Forfait propre ».")
p(2935,'la formule propre d\'une société : écrite par deux opérateurs',"« Forfait propre » ; quitter : revenir au forfait et aux fonctions d'avant.")
p(2937,'avec N25.21, la formule propre à une société',"Écran N25.21 à redessiner : « forfait propre ».")
p(2921,'N25.21, la formule propre à une société',"Écran à redessiner : « forfait propre ».")
p(2961,'les formules et les abonnements',"Campagne CT : « la carte et les caisses ».")
p(3060,'aucune formule propre à une société',"« Aucun forfait propre ».")
p(3058,'la page publique des abonnements, qui ne lit que les formules publiques',"Page publique : forfait, fonctions et options publics.")
p(3061,'lit `formules_abonnement` sans aucune formule propre',"Table redessinée.")
for n,anc in [(3170,'`abonnements-formules.md` (35 sections)'),(3174,'Les quatre formules'),(3175,'Dans chaque formule'),(3176,'L\'Essentielle ajoute les devis en ligne'),(3177,'L\'Étendue ajoute la TVA en temps réel'),(3178,'La Complète ajoute la comptabilité générale'),(3181,'L\'API n\'est dans aucune formule'),(3182,'choisit l\'une des quatre formules'),(3197,'choisit aux premières étapes la formule'),(3198,'Changer la formule'),(3201,'Revenir à la Complète ne fait revivre'),(3220,'| 5 | Formule |'),(3230,'Un mois où la formule a changé'),(3273,'Les quatre formules'),(3410,'Dans la Complète du client'),(3463,'L\'abonnement d\'un cabinet suit sa formule'),(3577,'Dans la Complète'),(3579,'Dans la Complète'),(3866,'Dans la Simple'),(4159,'est dans l\'Étendue et')]:
    pass
    p(n,anc,"Index du relevé des lots : titre de section de règle à reprendre quand la règle est réécrite (refaire la partie 4 du plan).")
p(4790,'`abonnements-formules.md` §1 à §6, §8 à §10',"Lot L90 : sections de règle à renuméroter après réécriture.")
p(4884,'`abonnements-formules.md` §16 à §20, §23',"Lot L83 : sections à renuméroter après réécriture.")
p(4906,'| L90 | Formule de la société et garde des fonctions |',"Titre du lot : « Fonctions de la société et leur garde ».")
p(4931,'L83** · Abonnements : quatre formules',"Titre du lot : la carte.")
p(4940,'La garde des fonctions de chaque formule',"Écart 1 : « la garde des fonctions de la carte » (L90).")
p(4960,'quatre formules du 19/12/2026',"« Carte du 22/12 » ; L90 et L83.")
p(4977,'| L90 | S067 : `abonnements-formules.md` §2',"Références de sections à renuméroter.")
p(5051,'L90 (formule et garde des fonctions)',"« Fonctions et garde ».")
p(5344,'la formule, ses limites et son prix : écrits depuis (quatre formules',"« Le forfait, les fonctions et leurs prix (carte du 22/12) ».")
p(2912,'les lectures de `abonnements.md` (« Lectures permises hors portée »), et aucune autre',"Ajouter la lecture des fonctions et caisses par la tâche du mois (nouvelle table).")
p(2889,'les prix gardés douze mois après la validation',"Prix gardés du forfait, de chaque fonction, option et caisse (QR4).")
p(2893,'l\'impayé : relances, mise en demeure',None)
p(1296,'la vente rapide au comptoir, les tickets, les caisses personnelles',"Caisse au comptoir en option (20 € HT par établissement) : le lot lit la caisse ouverte de l'établissement avant toute route et action (W27) ; la caisse sécurisée (L20, L21, L26) reste partout.")
# ---------- site public : idees (md et json) ----------
I='9-site-public/idees-des-pages.md'; J='9-site-public/idees-des-pages.json'
def idee(num,mdl,jl,ch):
    e(I,mdl,'**%s. '%num,ch); e(J,jl,'"texte":',("Idée %s : "%num)+ch)
F_tva="fonction « TVA en temps réel » (en plus du forfait) ; le dire."
for num,mdl,jl,ch in [
(8,87,126,"Ne pas présenter TVA et comptabilité comme comprises : « TVA en temps réel » et « Comptabilité » s'ajoutent ; la caisse au comptoir est une option."),
(28,166,359,"Dire que c'est la "+F_tva),
(29,169,369,"Fonction « Charges » ; le comptable ne valide qu'avec « Votre comptable » aussi."),
(30,172,379,"CA3 : « TVA en temps réel » (« Charges » ajoutée), et « Votre comptable » pour la préparation par le cabinet."),
(32,178,399,"Fonction « Votre comptable »."),
(33,181,409,"« Comptabilité » (15 € HT) en plus du forfait : retirer « toute … même sans cabinet » comme comprise d'office."),
(34,184,419,"Demande « Comptabilité » ; « par votre cabinet lié » demande aussi « Votre comptable »."),
(40,210,501,"« Chaque établissement a sa caisse » : la caisse au comptoir est une option (20 € HT par établissement) ; la caisse sécurisée reste partout."),
(56,278,694,"Page Caisse : dire l'option (20 € HT par mois et par établissement, hors forfait et hors plafond) et ce qui reste compris (caisse sécurisée)."),
(160,754,1819,"« Charges » et « Votre comptable »."),
(171,794,1929,"« Charges » (import d'une facture reçue et notes de frais)."),
(172,797,1939,"Fonction « Trésorerie » ; la TVA estimée demande « TVA en temps réel »."),
(175,809,1969,"Les graphiques sont la fonction « Chiffres clés »."),
(179,826,2009,"Comptes annuels et liasse : « Comptabilité »."),
(190,880,2135,"Page « Avec votre comptable » : dire « Votre comptable » (15 € HT)."),
(191,884,2145,"« Votre comptable »."),
(192,889,2155,"« Votre comptable »."),
(193,892,2165,"« Votre comptable » ; ce qu'il voit dépend aussi des fonctions prises."),
(194,897,2175,"« Votre comptable » ; chiffres et stock selon les fonctions."),
(196,905,2195,"« Comptabilité » pour la tenue dans PILIQI."),
(197,908,2205,"« Votre comptable » ; écritures et révision avec « Comptabilité »."),
(198,913,2215,"« Charges » et « Votre comptable »."),
(199,918,2225,"« TVA en temps réel » ; charges avec « Charges »."),
(200,921,2235,"« TVA en temps réel » et « Votre comptable »."),
(201,924,2245,"CA3 par le cabinet : « TVA en temps réel », « Charges » et « Votre comptable »."),
(202,929,2255,"« Votre comptable »."),
(203,934,2265,"« Votre comptable »."),
(205,942,2285,"« Votre comptable » ; retirer la fonction finit aussi le lien, au mois suivant."),
(210,969,2346,"Import en charge : « Charges » ; sans elle, la facture se lit et se télécharge."),
(303,1014,2438,"Fonction « Chiffres clés »."),
(307,1044,2489,"Bilan d'ouverture : « Comptabilité »."),
(112,508,1353,"« L'abonnement compte vos établissements » : forfait par société, fonctions, plafond de 79 €, établissements, comptes, factures, caisses."),
(113,513,1363,"Prix à réécrire : forfait 13 € HT par société, neuf fonctions et leur prix, plafond 79 €, options ; « par établissement » est faux."),
(114,517,1373,"Question close : la carte (13 € + fonctions, plafond 79 €) remplace « un seul prix » et « deux ou trois formules »."),
(117,530,1441,"La plateforme agréée, le courrier, la caisse sécurisée et l'export restent compris dans le forfait ; la caisse au comptoir est à 20 € HT."),
(119,538,1483,"Cabinets : abonnement à part (W28) ; ne rien promettre ici avant."),
(227,1178,2799,"Le prix en très grand : « 13 € HT par mois » (forfait) et ses fonctions ; capture de l'écran « Abonnement » à redessiner."),
(236,1189,2900,"Plus de cartes de formules en colonnes : la page de la carte (forfait, fonctions à cocher, total en direct, options)."),
(238,1182,2920,"Question close : l'accueil dit le prix du forfait de la carte, jamais trois formules ; « 49 € tout compris » est faux."),
(400,1072,2499,"Idée périmée : remplacée par la carte (22/12)."),
(401,1078,2525,"Idée périmée (Légère, Étendue, Complète par établissement) : forfait 13 € HT par société et fonctions à la carte."),
(403,1086,2545,"Au-delà : 0,30 € HT la facture, sans « formule du dessus » ; rien ne s'arrête ; alerte à 80 %."),
(404,1090,2555,"Calculateur : forfait, fonctions cochées, plafond, établissements, comptes, factures, caisses, sans appel au serveur."),
(405,1094,2565,"Bloc « Dans votre forfait » de la v8 (au lieu de « Dans chaque formule ») ; comptabilité et comptes sans limite n'y sont plus ; caisse sécurisée oui."),
(406,1099,2586,"« Ajoutez ou retirez une fonction : tout de suite, ou au mois suivant »."),
(407,1103,2596,"Pendant douze mois : le prix du forfait, des fonctions et options du jour de la validation (QR4)."),
(408,1107,2606,"Cabinets : abonnement à part (W28)."),
(409,1111,2616,"« Trois prix » : le prix du forfait et des fonctions, HT d'abord."),
(410,1117,2626,"Idée périmée : « 13 € HT par mois, puis les fonctions ; sans engagement » (à l'année, 12 mois payés)."),
(195,900,2185,None),(101,463,1221,None)]:
    if ch: idee(num,mdl,jl,ch)
# ---------- etudes de sites : avis sur le prix de PILIQI ----------
S='9-site-public/etude-des-sites-gestion.md'; K='9-site-public/etude-des-sites-caisse-et-metiers.md'
e(S,592,'Les montants des abonnements se décident à l\'étape 12',"Document d'étude : montants décidés par la carte (13 €, fonctions, plafond 79 €).")
e(S,620,'le prix par établissement et un exemple chiffré',"Prix par société (forfait) et non par établissement.")
e(S,627,'Montants, formules et nombre de comptes compris : questions de l\'étape 12',"Décidés : carte, 1 compte compris.")
e(K,616,'Q6. Le prix de l\'abonnement : seule l\'unité est écrite',"Périmé : le prix est celui de la carte (par société), la caisse à 20 € par établissement.")
e(K,656,'R6. Le prix : la même phrase sur chaque page',"Phrase à remplacer : « forfait 13 € HT par mois, plus les fonctions que vous ajoutez » ; plus « par établissement ».")
e(K,828,'l\'abonnement compte les établissements (étape 12)',"Périmé : forfait par société, fonctions, options.")
e(K,870,'R25. Le prix :** HT, par établissement',"Périmé : forfait par société (carte).")

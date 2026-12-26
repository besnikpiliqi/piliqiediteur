# Règles proposées · quatre formules (étude des abonnements, 19/12/2026)

> Écrites au commit 31ef574e de la branche des règles (19/12/2026), pas à la place proposée ici : aucune ligne existante n'est retirée, réécrite ni insérée au milieu d'un fichier. Les lignes A et F, et celles de cabinets.md et d'activites-et-limites.md, sont dans abonnements-formules.md, chacune disant la ligne qu'elle remplace ou précise ; A21 et les lignes de comptabilite.md, devis.md, charges-et-tva.md, facture-electronique.md et administration-de-l-editeur.md sont la dernière ligne de leur fichier. Ligne réelle de chaque code (scripts/lignes_reelles.py, vérifiée) : F1 → abonnements-formules.md l. 21 ; F2 → abonnements-formules.md l. 22 ; F3 → abonnements-formules.md l. 23 ; F4 → abonnements-formules.md l. 24 ; F5 → abonnements-formules.md l. 25 ; F6 → abonnements-formules.md l. 26 ; F7 → abonnements-formules.md l. 27 ; F8 → abonnements-formules.md l. 28 ; F9 → abonnements-formules.md l. 29 ; F10 → abonnements-formules.md l. 30 ; F11 → abonnements-formules.md l. 31 ; F12 → abonnements-formules.md l. 32 ; F13 → abonnements-formules.md l. 33 ; F14 → abonnements-formules.md l. 34 ; F15 → abonnements-formules.md l. 35 ; F16 → abonnements-formules.md l. 36 ; F17 → abonnements-formules.md l. 37 ; F18 → abonnements-formules.md l. 38 ; F19 → abonnements-formules.md l. 39 ; F20 → abonnements-formules.md l. 40 ; F21 → abonnements-formules.md l. 41 ; F22 → abonnements-formules.md l. 42 ; A1 → abonnements-formules.md l. 46 ; A2 → abonnements-formules.md l. 47 ; A3 → abonnements-formules.md l. 48 ; A4 → abonnements-formules.md l. 49 ; A5 → abonnements-formules.md l. 50 ; A6 → abonnements-formules.md l. 51 ; A7 → abonnements-formules.md l. 52 ; A8 → abonnements-formules.md l. 53 ; A9 → abonnements-formules.md l. 54 ; A10 → abonnements-formules.md l. 55 ; A11 → abonnements-formules.md l. 56 ; A12 → abonnements-formules.md l. 57 ; A13 → abonnements-formules.md l. 58 ; A14 → abonnements-formules.md l. 59 ; A15 → abonnements-formules.md l. 60 ; A16 → abonnements-formules.md l. 61 ; A17 → abonnements-formules.md l. 63 ; A18 → abonnements-formules.md l. 62 ; A19 → abonnements-formules.md l. 64 ; A20 → abonnements-formules.md l. 65 ; A21 → abonnements.md l. 106 ; comptabilite 1 → comptabilite.md l. 110 ; devis 1 → devis.md l. 73 ; charges-et-tva 1 → charges-et-tva.md l. 132 ; facture-electronique 1 → facture-electronique.md l. 125 ; administration-de-l-editeur 1 → administration-de-l-editeur.md l. 94 ; cabinets 1 → abonnements-formules.md l. 66 ; activites-et-limites 1 → abonnements-formules.md l. 67. Le plan (plan.json, plan.md) et droit.md citent ces lignes réelles, et non plus ces codes.

Chaque ligne est à ajouter telle quelle, à la place dite (« après la l. n », numéros des fichiers actuels, branche du dépôt à 72d0745e). Une ligne qui en remplace une le dit : la ligne remplacée se retire, aucune n'est réécrite. Source : la décision de l'éditeur, ou la décision de Claude, option recommandée, avec sa question (questions.txt). Les lignes de chaque fichier sont rangées par place ; celles ajoutées après une même ligne se placent dans l'ordre où elles sont écrites ici. Chaque ligne porte son code, celui que citent plan.json et plan.md : A1 à A21 pour abonnements.md, F1 à F22 pour abonnements-formules.md, numérotés dans l'ordre où l'étude les a écrites (A21, le renvoi vers le nouveau fichier, se place après la l. 25). Tailles mesurées sur les copies de simul-regles/ (python3 -I scripts/faire_regles.py), en caractères (wc -m).

## abonnements.md · 21 lignes · 28475 → 30117 caractères

A1 · Place : après la l. 15 · source : décision de l'éditeur du 19/12/2026 (page des quatre formules acceptée telle quelle) · remplace : l. 15 « Décisions de l'éditeur : elles s'appliquent… »

    Décisions de l'éditeur : elles s'appliquent à tout le code ; une nouvelle décision de ce thème s'ajoute ici, courte et claire, sans la discussion qui l'a amenée. Les formules, leurs prix et leurs options sont décidés par l'éditeur (page des quatre formules, décisions des 16, 17 et 18/12/2026, acceptée le 19/12/2026) : Q24.1 est close. Le code de l'abonnement attend encore son accord écrit sur le prestataire d'encaissement (Q24.4) et sur la plateforme agréée de ses factures (Q24.5), toutes deux ouvertes (voir « Outillage ») : d'ici là, ses écrans se dessinent seulement dans la maquette, avec un prestataire fictif, et ses options recommandées (Q24.2, Q24.3, Q24.6 à Q24.13) ne valent qu'avec cet accord. Ce que d'autres thèmes tiennent ne se répète pas ici : lecture seule d'une société suspendue, résiliée ou révoquée (« Société et établissements »), départ et liste fermée des effacements (« Données personnelles », « Caisse et clôtures »), « À attribuer » et import en charge (« Facture électronique (SUPER PDP) »), charges de « Toute la société » (« Charges et TVA »), jetons des demandes répétées (« Paiements et avoirs, demandes répétées »), double authentification et alertes (« Connexion et sécurité des comptes »), rôles (« Comptes et équipe »), « À faire » (« Vendeurs et tableau de bord »), journal d'audit et journal des interfaces (« E-mails, journal d'audit, téléchargements, fichiers reçus »), vitesse (`developpement.md`).

A2 · Place : après la l. 20 · source : décision de l'éditeur du 17/12/2026 · remplace : aucune (ligne ajoutée)

    - À l'année, un établissement fermé reste payé jusqu'à la fin de l'année payée, sans remboursement, et reprend sans nouveau prix s'il rouvre avant ; chaque mois, l. 20 s'applique telle quelle (décision de l'éditeur du 17/12/2026 ; décision de Claude, option recommandée, 19/12/2026, QM159).

A3 · Place : après la l. 24 · source : décision de l'éditeur du 16/12/2026 · remplace : l. 24 « - Formule (décision de Claude du 13/12/2026)… »

    - Formule : chaque formule a son prix mensuel HT pour la société, ses comptes compris, ses fonctions et les prix de ses options, datés ; un nouveau prix, une nouvelle option ou une nouvelle fonction est une nouvelle formule datée, jamais une formule modifiée ; l'abonnement suit chaque jour la formule en vigueur (décision de Claude du 13/12/2026 ; options : décision de l'éditeur du 16/12/2026).

A21 · Place : après la l. 25 · source : décision de l'éditeur du 19/12/2026 · remplace : aucune (ligne ajoutée)

    - Les quatre formules, leurs fonctions, leurs options, le forfait, les établissements, les comptes et les factures du forfait, les alertes, le changement de formule, ce que cache une baisse, les prix gardés et le paiement à l'année : voir « Abonnements · formules » (abonnements-formules.md) (décision de l'éditeur du 19/12/2026 ; partage du fichier, CLAUDE.md : un fichier de règles reste sous 40 000 caractères).

A4 · Place : après la l. 39 · source : décision de Claude, option recommandée, 19/12/2026, QM161 · remplace : aucune (ligne ajoutée)

    - Chaque mois, chaque ligne du forfait d'un mois incomplet (validation, établissement ou compte ajouté ou arrêté, formule montée, suspension, résiliation) se paie prix × jours comptés ÷ jours du mois, arrondi une fois ; pour la formule, les comptes et les factures, un jour compte quand la société n'est ni suspendue ni résiliée ; les factures en plus se paient pour le mois entier, au plus haut nombre du mois (décision de Claude, option recommandée, 19/12/2026, QM161).

A5 · Place : après la l. 40 · source : décision de Claude, option recommandée, 19/12/2026, QM165 · remplace : l. 41 « - Un cabinet d'expertise comptable dont aucun établissement n'est ouve… »

    - Un cabinet d'expertise comptable choisit l'une des quatre formules ; l'espace du cabinet est dans chaque formule, sans prix par dossier ni supplément ; chaque membre du cabinet est un compte du cabinet ; sans établissement ouvert, tant qu'il a au moins un lien actif avec un client, il paie sa formule, son établissement compris s'appelant « Espace du cabinet » ; sans lien actif ni établissement ouvert, il ne paie rien (décision de Claude, option recommandée, 19/12/2026, QM165).

A6 · Place : après la l. 40 · source : décision de Claude, option recommandée, 19/12/2026, QM156 · remplace : l. 42 « - Un cabinet choisit sa formule comme toute société… »

    - Le cabinet lié et l'expert-comptable déclaré ne sont que dans la Complète ; dans la Complète, la formule ne change jamais ce qu'ils lisent ou font ; une société qui quitte la Complète voit son lien ou sa déclaration finir le jour où la baisse prend effet, le cabinet gardant son dossier, sans lien ; une société invitée par son cabinet qui choisit moins garde l'invitation « En attente » chez lui, sans la raison, jusqu'à ce qu'elle prenne la Complète (décision de l'éditeur du 16/12/2026 ; décision de Claude, option recommandée, 19/12/2026, QM156, QM164).

A7 · Place : après la l. 43 · source : décision de Claude, option recommandée, 19/12/2026, QM177 · remplace : l. 44 « - L'abonnement commence à la validation… »

    - L'abonnement commence à la validation, après l'écran « Votre abonnement commence », qui en montre la formule, le paiement, chaque ligne de prix HT et TTC par mois, ou pour l'année, les établissements et les comptes comptés dès ce jour et la date de la première facture ; l'e-mail de la validation en accuse réception, avec ce prix et la version des conditions acceptées, dont la partie « Abonnement » dit, avant tout paiement, le paiement à l'année d'avance et non remboursé ; il dure sans terme fixé (C. civ., art. 1119, 1127-1 à 1127-3) (décision de Claude du 13/12/2026 ; formule et paiement : décision de Claude, option recommandée, 19/12/2026, QM177, QM166).

A8 · Place : après la l. 52 · source : décision de l'éditeur du 16/12/2026 · remplace : l. 53 « - L'éditeur émet, en son nom, une facture par société et par mois civi… »

    - L'éditeur émet, en son nom, pour une société payée chaque mois, une facture par mois civil, le 1er du mois suivant à 7 h, heure de Paris, quand le mois est fini dans chaque territoire, pour son forfait et ses factures au-delà ; aucune facture sans jour compté ; cette prestation à décomptes successifs est réalisée à l'expiration de chaque mois et se facture dès lors, sans être une facture périodique (CGI, art. 289, I, 1, a et 3, et 269, 1, a bis ; BOI-TVA-DECLA-30-20-10-40, § 10 et 70) (décision de Claude du 13/12/2026 ; forfait : décision de l'éditeur du 16/12/2026).

A9 · Place : après la l. 52 · source : décision de Claude, option recommandée, 19/12/2026, QM166 · remplace : aucune (ligne ajoutée)

    - Pour une société payée à l'année : la facture de l'année part le premier jour de l'année payée, pour ses 12 mois (du … au …) ; payée d'avance, elle est la facture d'un acompte et porte déjà toutes ses mentions, sans autre facture à la fin de l'année (CGI, art. 289, I, 1, c ; BOI-TVA-DECLA-30-20-10-10, § 120) ; une hausse en cours d'année a sa facture le jour même ; le 1er du mois, une facture part pour les factures au-delà du mois écoulé, seulement s'il y en a (décision de l'éditeur du 17/12/2026 ; décision de Claude, option recommandée, 19/12/2026, QM166, QM168, QM169).

A10 · Place : après la l. 52 · source : décision de Claude, option recommandée, 19/12/2026, QM161 · remplace : l. 54 « - Une ligne par établissement compté… »

    - Une ligne par prix : la formule, avec l'établissement compris nommé ; chaque établissement en plus (nom et code figés, du … au …, « n jours sur N ») ; les comptes en plus ; les factures en plus ; les factures au-delà ; chaque ligne porte sa quantité et son prix unitaire HT ; un mois incomplet : prix × jours comptés ÷ jours du mois, arrondi une fois au centime ; à l'année, chaque ligne : prix d'un mois × 12, puis la remise « Paiement à l'année, 15 % » chiffrée ; la facture est faite une seule fois, ligne par ligne, et jamais recalculée ; son PDF garde son empreinte SHA-256 (CGI, ann. II, art. 242 nonies A, I, 8° et 9° ; C. com., L. 441-9, I) (décision de Claude du 13/12/2026 ; lignes du forfait : décision de Claude, option recommandée, 19/12/2026, QM161, QM166).

A11 · Place : après la l. 52 · source : décision de Claude, option recommandée, 19/12/2026, QM161 · remplace : l. 55 « - La ligne d'un établissement qui a eu deux formules dans le mois… »

    - Un mois où la formule a changé a une ligne par formule, chacune avec ses jours (prix × jours ÷ jours du mois), arrondie une fois ; les factures au-delà s'impriment sur leur ligne, avec leur nombre, au territoire du siège (décision de Claude, option recommandée, 14/12/2026 ; décision de Claude, option recommandée, 19/12/2026, QM161, QM158).

A12 · Place : après la l. 58 · source : décision de Claude, option recommandée, 19/12/2026, QM176 · remplace : aucune (ligne ajoutée)

    - La facture de l'année, celle d'une hausse en cours d'année et celle des factures au-delà ont pour échéance le 15 du mois d'émission, ou le quatorzième jour après leur envoi s'il tombe plus tard ; jamais plus de soixante jours après l'émission (C. com., L. 441-10, I) (décision de Claude, option recommandée, 19/12/2026, QM176).

A13 · Place : après la l. 59 · source : décision de Claude, option recommandée, 19/12/2026, QM158 · remplace : l. 60 « - TVA : chaque ligne prend le territoire de l'établissement compté… »

    - TVA : la ligne de chaque établissement en plus prend le territoire de cet établissement, lu sur sa fiche à la fin de la période facturée, l'établissement étant celui auquel le service est fourni ; la formule, les comptes en plus, les factures en plus et au-delà et la ligne « Espace du cabinet » prennent le territoire du siège : 20 % en métropole et en Corse ; 8,5 % en Guadeloupe, en Martinique et à La Réunion, due par l'éditeur ; aucune TVA en Guyane, à Mayotte, à Saint-Martin, à Saint-Barthélemy et à Saint-Pierre-et-Miquelon, avec la mention de la « prestation à un professionnel établi dans un territoire tiers » de « Documents de vente » (CGI, art. 259, 1°, 294, 1, et 296, 1°, b) (décision de Claude du 13/12/2026 ; lignes de la société : décision de Claude, option recommandée, 19/12/2026, QM158).

A14 · Place : après la l. 63 · source : décision de Claude, option recommandée, 19/12/2026, QM174 · remplace : aucune (ligne ajoutée)

    - Dans la Simple et l'Essentielle, sans charges, la facture de PILIQI se lit et se télécharge dans « Factures de PILIQI » et dans les factures reçues, « À attribuer » la montrant « Facture de PILIQI · sans charges dans votre formule », sans bouton d'import (décision de Claude, option recommandée, 19/12/2026, QM174).

A15 · Place : après la l. 82 · source : décision de Claude, option recommandée, 19/12/2026, QM170 · remplace : aucune (ligne ajoutée)

    - À l'année, rien n'est remboursé quand la société baisse, résilie, ferme un établissement, retire un compte ou est suspendue pour impayé ; quand l'arrêt ou la suspension vient de l'éditeur sans faute de la société, il rembourse par un avoir les jours entiers payés et non servis ; l'année n'est jamais prolongée (C. civ., art. 1171 et 1229 ; C. com., L. 442-1, I, 2°) (décision de l'éditeur du 17/12/2026 ; décision de Claude, option recommandée, 19/12/2026, QM170).

A16 · Place : après la l. 87 · source : décision de l'éditeur du 17/12/2026 · remplace : aucune (ligne ajoutée)

    - À l'année, la résiliation prend effet à la fin de l'année payée, annulable jusque-là, tout restant ouvert ; d'ici là, l'export et le départ se font quand le propriétaire veut, sans remboursement ; l. 87 vaut telle quelle pour une société payée chaque mois (décision de l'éditeur du 17/12/2026 ; décision de Claude, option recommandée, 19/12/2026, QM179).

A18 · Place : après la l. 88 · source : décision de l'éditeur du 17/12/2026 · remplace : aucune (ligne ajoutée)

    - Les conditions générales, acceptées avant la validation et avant tout paiement, disent dans leur partie « Abonnement » les formules et leurs prix HT, le forfait, les factures au-delà, le paiement à l'année d'avance et non remboursé, la date d'effet de chaque hausse, baisse et résiliation ; tous les prix s'affichent hors taxes, PILIQI ne s'adressant qu'à des professionnels pour leur activité (C. civ., art. 1119 et 1127-1 ; C. com., L. 441-1 ; C. conso., article liminaire) (décision de l'éditeur du 16/12/2026 ; décision de Claude, option recommandée, 19/12/2026, QM166, QM170).

A17 · Place : après la l. 89 · source : décision de Claude, option recommandée, 19/12/2026, QM180 · remplace : l. 90 « - Réactivation : une société résiliée et non effacée… »

    - Réactivation : une société résiliée et non effacée, ou suspendue pour impayé une fois le reste dû payé, reprend son abonnement le jour même, dans la formule, avec les comptes et le nombre de factures qu'elle avait le dernier jour compté, payés chaque mois, au prix de la formule datée en vigueur ce jour-là, ses établissements ouverts comptés dès ce jour ; une société suspendue pour impayé à l'année reprend son année payée, sans la prolonger ; une société révoquée ou effacée, jamais (« Une société révoquée ne se réactive pas. », « Une société effacée ne se réactive pas : inscrivez-la de nouveau. ») (décision de Claude du 13/12/2026 ; décision de Claude, option recommandée, 19/12/2026, QM180).

A19 · Place : après la l. 92 · source : décision de Claude, option recommandée, 19/12/2026, QM173 · remplace : aucune (ligne ajoutée)

    - Devis de 500 factures ou plus par mois : « Demander un devis » ouvre « Écrire à l'éditeur » avec le sujet « Devis pour 500 factures ou plus » ; le devis accepté devient une formule datée propre à cette société, écrite par deux opérateurs ; d'ici là, la société garde sa formule, au plus 490 factures en plus, et chaque facture au-delà à 0,30 € HT ; sur la page publique, le bouton mène à « Aide et contact » (décision de Claude, option recommandée, 19/12/2026, QM173).

A20 · Place : après la l. 100 · source : décision de Claude, option recommandée, 19/12/2026, QM155 · remplace : l. 101 « - La tâche de facturation du mois lit aussi… »

    - La tâche de facturation du mois lit aussi, une société à la fois, le compte des factures de chacun de ses établissements et de la société, par jour, et le nombre de ses comptes comptés par jour, jamais une facture ni un compte (décision de Claude, option recommandée, 14/12/2026 ; comptes et factures reçues : décision de Claude, option recommandée, 19/12/2026, QM155, QM160).

## abonnements-formules.md · 22 lignes · 928 → 11786 caractères

F1 · Place : à la suite, dans l'ordre, sous « ## Décisions de l'éditeur » · source : décision de l'éditeur du 16/12/2026 · remplace : abonnements.md l. 25 « - Plusieurs formules (décision de l'éditeur du 14/12/2026)… » ; abonnements.md l. 26 « - Les trois formules, prix HT par établissement compté… »

    - Les quatre formules, prix HT par mois pour la société, chacune avec 1 établissement et 20 factures par mois compris : Simple, 13 €, 1 compte compris ; Essentielle, 25 €, 2 comptes ; Étendue, 45 €, 3 comptes ; Complète, 79 €, 3 comptes ; chacune a tout ce qu'a celle d'en dessous ; aucune n'est mise en avant (décision de l'éditeur du 16/12/2026 ; comptes de l'Essentielle : décision de l'éditeur du 17/12/2026).

F2 · Place : à la suite, dans l'ordre, sous « ## Décisions de l'éditeur » · source : décision de l'éditeur du 17/12/2026 · remplace : aucune (ligne ajoutée)

    - Dans chaque formule : tout ce que la page des formules range « dans chaque formule » (vendre, relances comprises, devis, acomptes et chantiers, encaisser, acheter et stocker, facture électronique, équipe et établissements, votre activité, garder) ; une fonction qu'aucune ligne ci-dessous ne range est dans chaque formule (décision de l'éditeur du 16/12/2026 et décision de l'éditeur du 17/12/2026 ; relances : décision de Claude, option recommandée, 19/12/2026, QM157).

F3 · Place : à la suite, dans l'ordre, sous « ## Décisions de l'éditeur » · source : décision de l'éditeur du 17/12/2026 · remplace : aucune (ligne ajoutée)

    - L'Essentielle ajoute les devis en ligne : « Envoyer par e-mail » et le lien du devis, son acceptation et sa signature en ligne, et le contrat de location accepté par le même lien (voir « Devis ») ; dans chaque formule, un devis se fait, s'émet remis en main propre, imprimé ou envoyé hors de PILIQI, se suit, se transforme en facture, et l'établissement note l'accord ou le refus (décision de l'éditeur du 17/12/2026).

F4 · Place : à la suite, dans l'ordre, sous « ## Décisions de l'éditeur » · source : décision de l'éditeur du 16/12/2026 · remplace : aucune (ligne ajoutée)

    - L'Étendue ajoute la TVA en temps réel (TVA de chaque mois, crédit de TVA, CA3 préparée et déposée par la société), les charges (page « Charges », tableau, liste, exports PDF et Excel, validation par le propriétaire, notes de frais, indemnités kilométriques, « Importer en charge »), les chiffres clés, les graphiques et la marge, la « Trésorerie » et ses semaines à venir, les quantités proposées depuis le stock bas et la remise de fidélité (décision de l'éditeur du 16/12/2026 et décision de l'éditeur du 17/12/2026 ; dépôt de la CA3 : décision de Claude, option recommandée, 19/12/2026, QM175).

F5 · Place : à la suite, dans l'ordre, sous « ## Décisions de l'éditeur » · source : décision de l'éditeur du 18/12/2026 · remplace : aucune (ligne ajoutée)

    - La Complète ajoute la comptabilité générale (écritures, lettrage, rapprochement bancaire, grand livre, balance, immobilisations, clôture, comptes annuels et liasse fiscale, FEC), le comptable (cabinet lié ou expert-comptable déclaré, ce qu'il voit, échanges, validation des charges, dépôt de la CA3 après l'accord de la société, « Mon cabinet ») et le paiement d'une facture par un lien avec Stripe ; sans elle, l'exercice est « Tenue hors de PILIQI par mon expert-comptable », les écritures se font toujours et s'exportent au format du FEC, le micro-entrepreneur garde son livre des recettes et le régime de TVA reste dans chaque formule (voir « Comptabilité ») (décision de l'éditeur du 18/12/2026 ; comptable : décision de Claude, option recommandée, 19/12/2026, QM156).

F6 · Place : à la suite, dans l'ordre, sous « ## Décisions de l'éditeur » · source : décision de l'éditeur du 16/12/2026 · remplace : aucune (ligne ajoutée)

    - Formule active : la moins chère, parmi celle choisie et celles du dessus, qui a tout ce qui est coché dans « Ce qu'il vous faut » ; à prix égal, la plus haute ; une case que contient la formule active se colore en vert sans se cocher (décision de l'éditeur du 16/12/2026 et décision de l'éditeur du 17/12/2026).

F7 · Place : à la suite, dans l'ordre, sous « ## Décisions de l'éditeur » · source : décision de l'éditeur du 16/12/2026 · remplace : abonnements.md l. 28 « - Une limite de formule ne bloque jamais rien… »

    - Options, au même prix dans chaque formule : chaque établissement ouvert en plus de celui compris, 20 € HT par mois ; chaque compte en plus des comptes compris, 5 € HT par mois ; les factures en plus, par 10, de 30 à 490 par mois, 0,20 € HT chacune, un nombre tapé entre deux dizaines montant à la dizaine du dessus ; chaque facture au-delà du nombre choisi, 20 sans l'option, 0,30 € HT, comptée à la fin du mois ; 500 factures ou plus par mois : sur devis (décision de l'éditeur du 16/12/2026 et décision de l'éditeur du 17/12/2026).

F8 · Place : à la suite, dans l'ordre, sous « ## Décisions de l'éditeur » · source : décision de l'éditeur du 16/12/2026 · remplace : aucune (ligne ajoutée)

    - Forfait : la formule, les établissements, les comptes et le nombre de factures choisis se paient chaque mois, ou à l'année avec 15 % de moins sur tout, même si la société fait moins de factures ; rien ne s'arrête au-delà du nombre choisi, ni une facture, ni sa réception, ni une vente à la caisse (décision de l'éditeur du 16/12/2026 et décision de l'éditeur du 17/12/2026).

F9 · Place : à la suite, dans l'ordre, sous « ## Décisions de l'éditeur » · source : décision de Claude, option recommandée, 19/12/2026, QM159 · remplace : aucune (ligne ajoutée)

    - Établissements du forfait : les établissements ouverts ; en ouvrir ou en rouvrir un l'ajoute le jour même, sans rien bloquer ; l'établissement compris est celui du siège s'il est ouvert, sinon le plus ancien établissement ouvert (décision de Claude, option recommandée, 19/12/2026, QM159, QM158).

F10 · Place : à la suite, dans l'ordre, sous « ## Décisions de l'éditeur » · source : décision de Claude, option recommandée, 19/12/2026, QM160 · remplace : aucune (ligne ajoutée)

    - Comptes du forfait : le propriétaire et chaque membre non retiré, actif ou suspendu, avec ou sans e-mail, une fois pour toute la société ; ni un poste reconnu, ni le cabinet lié, ni l'expert-comptable déclaré, ni un opérateur de l'éditeur ; le nombre ne descend jamais sous les comptes compris ; créer un compte l'ajoute le jour même, sans rien bloquer ; un compte retiré s'arrête après son dernier jour, à l'année à la fin de l'année payée (décision de l'éditeur du 16/12/2026 ; décision de Claude, option recommandée, 19/12/2026, QM160).

F11 · Place : à la suite, dans l'ordre, sous « ## Décisions de l'éditeur » · source : décision de Claude, option recommandée, 19/12/2026, QM155 · remplace : abonnements.md l. 27 « - Factures comptées : chaque facture de la série « FAC »… »

    - Factures comptées, pour toute la société, par mois civil, quel que soit le territoire : chaque facture émise (série « FAC », facture faite d'un ticket payé, facture d'acompte) le jour de son émission, au calendrier de son établissement, et chaque facture reçue par la plateforme le jour de sa réception, au calendrier du siège ; ne comptent jamais les avoirs émis ou reçus, la facture qui remplace une facture annulée par un avoir, les tickets, les devis, les reçus ni les factures de PILIQI ; le compte ne baisse jamais (décision de l'éditeur du 16/12/2026 ; décision de Claude, option recommandée, 19/12/2026, QM155).

F12 · Place : à la suite, dans l'ordre, sous « ## Décisions de l'éditeur » · source : décision de Claude, option recommandée, 19/12/2026, QM155 · remplace : abonnements.md l. 29 « - Le compte s'écrit dans la transaction qui émet la facture… »

    - Le compte s'écrit dans la transaction qui émet ou enregistre la facture, sous le verrou de sa série pour une facture émise, dans une table de totaux par jour, de l'établissement, ou de la société pour une facture reçue « À attribuer » ; il ne change jamais (décision de Claude, option recommandée, 14/12/2026 ; factures reçues : décision de Claude, option recommandée, 19/12/2026, QM155).

F13 · Place : à la suite, dans l'ordre, sous « ## Décisions de l'éditeur » · source : décision de Claude, option recommandée, 19/12/2026, QM172 · remplace : abonnements.md l. 30 « - À 80 % de la limite… »

    - À 80 % du nombre de factures choisi, à ce nombre et à la première facture au-delà, l'« À faire » de l'espace de la société, un bandeau de la page « Abonnement » et un e-mail par seuil et par mois le disent au propriétaire et à l'administrateur qui a accès à tous les établissements, et à eux seuls, avec « Prendre plus de factures » ; rien n'attend de confirmation (décision de Claude, option recommandée, 19/12/2026, QM172).

F14 · Place : à la suite, dans l'ordre, sous « ## Décisions de l'éditeur » · source : décision de Claude, option recommandée, 19/12/2026, QM162 · remplace : abonnements.md l. 31 « - Le propriétaire choisit la formule pendant les premières étapes… »

    - Le propriétaire choisit aux premières étapes la formule, le paiement et le nombre de factures, la Simple, « Chaque mois » et 20 factures choisis d'office, rien coché, la Complète pour une société invitée par son cabinet (QM164), et en change jusqu'à la validation ; ensuite, il les change seul par « Changer votre formule et vos options », comme il résilie (voir « Paiement ») : monter ou prendre plus de factures prend effet le jour même ; baisser prend effet, chaque mois, le 1er du mois suivant, à l'année, à la fin de l'année payée, annulable jusque-là ; le jour d'une hausse compte à la plus haute des deux formules et le compte du mois continue (décision de l'éditeur du 16/12/2026 et décision de l'éditeur du 17/12/2026 ; décision de Claude, option recommandée, 19/12/2026, QM162, QM177, QM178).

F15 · Place : à la suite, dans l'ordre, sous « ## Décisions de l'éditeur » · source : décision de Claude, option recommandée, 19/12/2026, QM163 · remplace : abonnements.md l. 32 « - Descendre n'efface rien… »

    - Baisser n'efface rien : ce que la nouvelle formule n'a pas se lit, se télécharge et s'exporte, sans geste nouveau ; un devis ou un contrat de location déjà envoyé par son lien reste acceptable jusqu'à sa date ; les charges, notes de frais, indemnités et CA3 déjà faites restent lisibles ; la « TVA » en temps réel, la « Trésorerie », les chiffres clés et les graphiques se cachent ; la comptabilité passe en lecture seule, l'exercice devenant « Tenue hors de PILIQI par mon expert-comptable » ; le lien du cabinet finit le jour de la baisse, avec la copie des échanges (voir « Échanges entre le comptable et la société ») ; un lien de paiement déjà envoyé reste payable (décision de Claude, option recommandée, 19/12/2026, QM163, QM156).

F16 · Place : à la suite, dans l'ordre, sous « ## Décisions de l'éditeur » · source : décision de l'éditeur du 16/12/2026 · remplace : abonnements.md l. 33 « - Fonctions nées de l'étude des logiciels… »

    - Fonctions nées de l'étude des logiciels : les semaines à venir de la « Trésorerie », les quantités proposées depuis le stock bas, la remise de fidélité et les indemnités kilométriques sont dans l'Étendue et la Complète ; les factures récurrentes, les variantes, le bon de commande, le logo, le bon de livraison et « Écrire à l'éditeur » sont dans chaque formule, l'aide publique pour tous ; en descendant, une commande déjà faite reste lisible et se reprend dans une facture d'achat, et les remises faites restent sur leurs documents (décision de Claude, option recommandée, 15/12/2026 ; indemnités kilométriques : décision de l'éditeur du 16/12/2026).

F17 · Place : à la suite, dans l'ordre, sous « ## Décisions de l'éditeur » · source : décision de Claude, option recommandée, 19/12/2026, QM171 · remplace : abonnements.md l. 36 « - Pendant les douze mois qui suivent sa validation… »

    - Pendant les douze mois qui suivent sa validation, la société garde, pour chaque formule et chaque option, les prix en vigueur à sa validation, même si elle change de formule ; une année payée garde ses prix jusqu'à sa fin, un nouveau prix s'appliquant à la première année qui commence après sa date (décision de Claude, option recommandée, 19/12/2026, QM171).

F18 · Place : à la suite, dans l'ordre, sous « ## Décisions de l'éditeur » · source : décision de Claude, option recommandée, 19/12/2026, QM171 · remplace : abonnements.md l. 37 « - Une nouvelle limite ou un nouveau supplément… »

    - Un nouveau prix de formule ou d'option, ou moins de comptes ou de factures compris, est une nouvelle formule datée, annoncée comme un changement de prix (voir « Changement de prix ») (décision de Claude, option recommandée, 14/12/2026 ; options : décision de Claude, option recommandée, 19/12/2026, QM171).

F19 · Place : à la suite, dans l'ordre, sous « ## Décisions de l'éditeur » · source : décision de l'éditeur du 17/12/2026 · remplace : abonnements.md l. 38 « - Aucune remise à l'année… »

    - Paiement chaque mois ou à l'année : à l'année, 15 % de moins sur chaque ligne du forfait, 12 mois payés d'avance et jamais remboursés ; baisser ou résilier prend effet à la fin de l'année payée, tout restant ouvert jusque-là ; monter prend effet le jour même et se paie pour les jours qui restent de l'année, avec ses 15 % de moins ; les factures au-delà restent à 0,30 € HT, comptées et payées chaque mois, sans remise (décision de l'éditeur du 17/12/2026).

F20 · Place : à la suite, dans l'ordre, sous « ## Décisions de l'éditeur » · source : décision de Claude, option recommandée, 19/12/2026, QM166 · remplace : aucune (ligne ajoutée)

    - Passer à l'année prend effet le 1er du mois suivant ; revenir au mois, à la fin de l'année payée ; l'année se renouvelle d'elle-même pour 12 mois, aux prix en vigueur ce jour-là, annoncée trente jours avant au propriétaire et à l'administrateur qui a accès à tous les établissements par un e-mail, un bandeau et l'« À faire », avec son montant HT et TTC prévu (décision de Claude, option recommandée, 19/12/2026, QM166, QM167).

F21 · Place : à la suite, dans l'ordre, sous « ## Décisions de l'éditeur » · source : décision de Claude, option recommandée, 19/12/2026, QM168 · remplace : aucune (ligne ajoutée)

    - Une hausse en cours d'année se facture le jour même : prix d'un an de ce qui est ajouté, moins 15 %, × jours qui restent, le jour de la hausse compris, ÷ jours de l'année payée, arrondi une fois au centime ; une formule montée se paie pour la différence de prix (décision de Claude, option recommandée, 19/12/2026, QM168).

F22 · Place : à la suite, dans l'ordre, sous « ## Décisions de l'éditeur » · source : décision de Claude, option recommandée, 19/12/2026, QM181 · remplace : aucune (ligne ajoutée)

    - Menus : le menu de l'espace de la société et celui d'un établissement ne montrent que les entrées des fonctions de la formule active, comme ils ne montrent que les activités cochées et les autorisations du compte (voir « Écrans ») ; l'entrée « Cabinet comptable » n'est que dans la Complète ; après une baisse, une entrée reste, en lecture seule, tant qu'elle a quelque chose à lire (charges, CA3, comptabilité, copie des échanges) ; « Changer votre formule et vos options » dit ce que chaque formule ajoute (décision de Claude, option recommandée, 19/12/2026, QM181, QM156).

## comptabilite.md · 1 lignes · 35104 → 35506 caractères

comptabilite 1 · Place : après la l. 12 · source : décision de l'éditeur du 18/12/2026 · remplace : l. 12 « - PILIQI tient toute la comptabilité générale de chaque société… »

    - Dans la Complète (voir « Abonnements »), PILIQI tient toute la comptabilité générale de la société, même sans cabinet lié : plan de comptes, journaux par établissement, écritures générées depuis chaque document et écritures saisies, pièces justificatives, lettrage, rapprochement bancaire, grand livre, balance, immobilisations et amortissements, charges et produits constatés d'avance, provisions, stocks de clôture, TVA, clôture et réouverture de l'exercice, comptes annuels et liasse fiscale, fichier des écritures comptables (FEC) conforme et son contrôle, piste d'audit fiable, conservation ; dans les autres formules, l'exercice est « Tenue hors de PILIQI par mon expert-comptable » (l. 17) : les écritures se font toujours et s'exportent au format du FEC, la TVA en temps réel, la CA3, les charges et la « Trésorerie » de l'Étendue marchent sans elle, et le micro-entrepreneur garde son livre des recettes (décision du 09/12/2026 ; formule : décision de l'éditeur du 18/12/2026).

## devis.md · 1 lignes · 16397 → 16940 caractères

devis 1 · Place : après la l. 27 · source : décision de l'éditeur du 17/12/2026 · remplace : aucune (ligne ajoutée)

    - Dans la Simple, un devis s'émet par « Émettre » seulement (remis en main propre, imprimé ou envoyé hors de PILIQI) et l'établissement note l'accord ou le refus ; « Envoyer par e-mail », le lien du devis, la réponse du client en ligne et le contrat de location accepté par le même lien sont dans l'Essentielle et au-dessus (voir « Abonnements ») ; un devis déjà envoyé par son lien reste acceptable jusqu'à sa date quand la société baisse (décision de l'éditeur du 17/12/2026 ; décision de Claude, option recommandée, 19/12/2026, QM163).

## charges-et-tva.md · 1 lignes · 33951 → 34308 caractères

charges-et-tva 1 · Place : après la l. 17 · source : décision de l'éditeur du 16/12/2026 · remplace : aucune (ligne ajoutée)

    - Les charges, leur tableau, leurs exports, les notes de frais, les indemnités kilométriques et « Importer en charge » sont dans l'Étendue et la Complète (voir « Abonnements ») ; dans l'Étendue, sans comptable, le propriétaire valide (l. 17) ; dans la Complète, le cabinet lié ou l'expert-comptable déclaré valide (décision de l'éditeur du 16/12/2026).

## facture-electronique.md · 1 lignes · 34483 → 34719 caractères

facture-electronique 1 · Place : après la l. 46 · source : décision de l'éditeur du 16/12/2026 · remplace : aucune (ligne ajoutée)

    - « Importer en charge » est dans l'Étendue et la Complète (voir « Abonnements ») ; dans la Simple et l'Essentielle, une facture reçue de frais se range, se lit et se télécharge, sans import (décision de l'éditeur du 16/12/2026).

## activites-et-limites.md · 1 lignes · 10452 → 10549 caractères

activites-et-limites 1 · Place : après la l. 27 · source : décision de l'éditeur du 16/12/2026 · remplace : l. 27 « - Ce qu'a tout établissement, sans case… »

    - Ce qu'a tout établissement, sans case : services ; articles fabriqués ou préparés par l'entreprise, sans stock suivi (voir « Clients, produits, fournisseurs ») ; devis, acomptes, factures, avoirs, paiements, relances ; caisse sécurisée, caisses personnelles, clôtures et ticket Z ; débours ; lignes exonérées avec leur motif, si la société en a déclaré ; ventes hors de France, celles qui portent sur des biens dès qu'il vend des articles, achetés ou fabriqués ; facture électronique et e-reporting, équipe, postes reconnus, téléchargements, archivage dix ans ; les charges, dans les formules qui les ont (voir « Abonnements ») (décision de l'éditeur du 16/12/2026).

## administration-de-l-editeur.md · 1 lignes · 23974 → 24382 caractères

administration-de-l-editeur 1 · Place : après la l. 44 · source : décision de Claude, option recommandée, 19/12/2026, QM178 · remplace : aucune (ligne ajoutée)

    - De l'abonnement d'une société, la fiche montre sa formule, son paiement (chaque mois ou à l'année, jusqu'au …), ses établissements, ses comptes et son nombre de factures choisis, ses dates et son état, jamais le nombre de factures d'un mois ni un montant ; ses factures de PILIQI se lisent dans « Factures de PILIQI » de l'espace de l'éditeur (décision de Claude, option recommandée, 19/12/2026, QM178).

## cabinets.md · 1 lignes · 28156 → 28384 caractères

cabinets 1 · Place : après la l. 92 · source : décision de Claude, option recommandée, 19/12/2026, QM156 · remplace : l. 92 « - L'abonnement d'un cabinet compte ses établissements… »

    - Le lien avec un cabinet et la déclaration d'un expert-comptable ne valent que dans la Complète du client (voir « Abonnements ») ; un client invité qui choisit une autre formule laisse l'invitation « En attente », sans la raison ; un client qui quitte la Complète voit le lien finir le jour où la baisse prend effet ; l'abonnement d'un cabinet suit sa formule, ses membres comptant comme ses comptes (décision de Claude, option recommandée, 19/12/2026, QM156, QM164, QM165).

## Nouveau fichier abonnements-formules.md : en-tête et ligne du tableau de CLAUDE.md

Son en-tête `paths` est celui de abonnements.md (l. 1 à l. 12), copié tel quel ; son titre et son introduction sont les lignes 13 à 17 de la copie simul-regles/abonnements-formules.md. Ligne à ajouter au tableau de CLAUDE.md, juste après celle d'« Abonnements » :

    | Abonnements, suite : les quatre formules et leurs fonctions, options (établissements, comptes, factures en plus), forfait, factures comptées et alertes, changement de formule, ce que cache une baisse, prix gardés, paiement à l'année | `abonnements-formules.md` |

## Tailles

- abonnements.md : 28475 → 30117 caractères
- abonnements-formules.md : 928 → 11786 caractères
- comptabilite.md : 35104 → 35506 caractères
- devis.md : 16397 → 16940 caractères
- charges-et-tva.md : 33951 → 34308 caractères
- facture-electronique.md : 34483 → 34719 caractères
- activites-et-limites.md : 10452 → 10549 caractères
- administration-de-l-editeur.md : 23974 → 24382 caractères
- cabinets.md : 28156 → 28384 caractères

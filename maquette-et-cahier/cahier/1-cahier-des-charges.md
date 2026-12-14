# Cahier des charges · Espace cabinet comptable dans Piliqi

Dec 2, 2026

## 1. Contexte, objectifs et périmètre

Objectif : un espace cabinet, dans Piliqi, où un cabinet d'expertise comptable produit les comptes de ses clients, de la pièce justificative à la liasse fiscale, déposée par le cabinet puis notée dans Piliqi (C17.2 de l'étude de la partie 17, 13/12/2026), conforme aux règles applicables à partir du 1er janvier 2027, année de sa mise en production. Le même espace sert aux autres missions du cabinet : paie, juridique, conseil, revenus du dirigeant, missions particulières. Chaque dossier peut être lié à l'espace Piliqi de la société cliente : les documents sont alors synchronisés entre les deux espaces, sans logiciel séparé.

### Objectifs

- Couvrir toute la production d'un dossier de TPE ou de PME : collecte, saisie, banque, TVA, inventaire, révision, clôture, FEC, liasse et plaquette.
- Couvrir dans le même dossier les autres missions du cabinet : paie et DSN, juridique, conseil et prévisionnel, déclaration de revenus du dirigeant, missions particulières, secteurs particuliers et déclarations complémentaires (M19 à M25).
- Relier le cabinet et ses clients dans Piliqi : un document créé ou déposé dans l'espace de la société apparaît dans l'espace du cabinet, et inversement, sans double saisie ni envoi.
- Être conforme dès la mise en service, en 2027 : PCG en vigueur, format FEC, TVA sans régime simplifié (CA3 pour tous), facture électronique (réception par toutes les entreprises, émission et e-reporting des PME au 1er septembre 2027).
- Automatiser la saisie : cible de 80 % des pièces d'achat et des lignes bancaires comptabilisées sans frappe, toujours après validation humaine.
- Clôturer un dossier type (5 000 écritures par an) sans quitter Piliqi ni retaper une donnée.

### Utilisateurs et dossiers visés

- Cabinets de 1 à 200 collaborateurs, en France métropolitaine.
- Dossiers : sociétés à l'IS et entreprises au BIC (réel normal et simplifié), BNC en déclaration contrôlée ; après le premier Piliqi, avec M24, SCI à l'impôt sur le revenu, location meublée, associations, exploitations agricoles et groupes à consolider (Q18.6 de l'étude de la partie 18, option recommandée, 13/12/2026) ; avec M22, le foyer fiscal du dirigeant.
- Utilisateurs : collaborateurs, chefs de mission, experts-comptables, gestionnaires de paie, juristes, assistants, et les utilisateurs des sociétés clientes, dans leur propre espace Piliqi (section 2).

### Modules

| Module | Ce qu'il couvre | En clair |
| --- | --- | --- |
| M01 Dossiers et paramétrage | Fiche client, régimes fiscaux, exercices, équipe | La fiche d'identité du client et ses réglages. |
| M02 Plan comptable, tiers, journaux | PCG en vigueur, comptes auxiliaires, validation, clôture de période | Les comptes, les clients et fournisseurs, et les registres de base. |
| M03 Collecte et pré-comptabilisation | Pièces, OCR, factures électroniques, propositions d'écritures | Recevoir les factures et les transformer en écritures. |
| M04 Saisie | Saisie au kilomètre et guidée, modèles, import | Enregistrer les opérations dans la comptabilité. |
| M05 Banque | Relevés, règles d'affectation, compte d'attente, rapprochement | Récupérer les relevés et classer chaque opération bancaire. |
| M06 Lettrage | Comptes de tiers, balance âgée, relances | Relier factures et paiements pour savoir qui doit quoi. |
| M07 Éditions | Journal, grand livre, balance | Consulter et imprimer les registres comptables. |
| M08 TVA et déclarations courantes | CA3, dernière CA12 (celle de 2026), IS, CVAE, CFE, DAS2, EDI | Les déclarations d'impôts qui reviennent chaque mois ou chaque année. |
| M09 Immobilisations | Plans d'amortissement, dotations, cessions | Le suivi des biens durables et de leur usure. |
| M10 Inventaire | Cut-off, stocks, provisions, extournes | Les travaux de fin d'année, pour que tout tombe dans la bonne année. |
| M11 Révision | Cycles, feuilles maîtresses, contrôles, visas | La vérification des comptes par le cabinet. |
| M12 Clôture | Contrôles bloquants, à-nouveaux, affectation du résultat | La fermeture de l'année comptable. |
| M13 FEC | Génération, contrôle, import | Le fichier de toute la comptabilité, remis au fisc en cas de contrôle. |
| M14 Liasse fiscale | Formulaires, correspondances, dépôt noté | La déclaration annuelle de résultat aux impôts. |
| M15 Plaquette | États financiers, SIG, attestation | Les comptes annuels présentés et signés. |
| M16 Approbation et dépôt | Actes annuels simples, délais, dépôt au greffe | L'assemblée des associés et le dépôt des comptes au greffe. |
| M17 Gestion interne | Lettres de mission, échéancier, temps, honoraires | L'organisation et la facturation du cabinet. |
| M18 Liaison avec l'espace société | Invitation, synchronisation des documents, questions, signature | Le lien entre le cabinet et son client dans Piliqi. |
| M19 Social et paie | Pièces de paie déposées, DSN suivies et notées, variables du mois, écritures de paie ; la paie se calcule hors de Piliqi (Q18.1 de l'étude de la partie 18, option recommandée, 13/12/2026) | Les fiches de paie et les déclarations sociales. |
| M20 Juridique des sociétés | Création, approbation des comptes, modifications, cessions, décisions des associés déposées, dividendes, formalités faites sur le guichet unique et notées, sans registre (C18.8 de l'étude de la partie 18, 13/12/2026) | Les actes et formalités de la vie de la société. |
| M21 Conseil, prévisionnel et pilotage | Prévisionnel, budget, simulations, évaluation, prévention des difficultés | Les prévisions et les conseils pour piloter l'entreprise. |
| M22 Fiscalité personnelle du dirigeant | Déclaration de revenus, revenus fonciers, location meublée, IFI | La déclaration de revenus personnelle du dirigeant. |
| M23 Missions particulières | Attestations, examen limité, ECF, assistance aux contrôles | Les attestations et vérifications ponctuelles. |
| M24 Secteurs particuliers | BNC, SCI, location meublée, associations, agricole, consolidation | Les règles propres à certaines activités. |
| M25 Déclarations complémentaires | IFU, 2777, échanges intra-UE, taxes sur les véhicules, taxe sur les salaires, crédits d'impôt | Les déclarations rares, faites seulement si besoin. |

### Hors périmètre

- Un logiciel ou une application à part : tout se fait dans Piliqi, dans l'espace cabinet et l'espace société.
- La conception de la base de données : elle revient à l'équipe technique de Piliqi. Ce document fixe le plan fonctionnel, les règles de gestion et les directives des maquettes.
- L'audit légal des comptes : il relève du commissaire aux comptes, pas de la mission de l'expert-comptable.
- Les normes IFRS : la consolidation suit le règlement ANC 2020-01 (M24).
- La comptabilité publique (collectivités, établissements publics).
- La plateforme agréée de facturation électronique elle-même : Piliqi se connecte à une ou plusieurs plateformes agréées.

### Hypothèses

- Module intégré à Piliqi, partagé par plusieurs cabinets et leurs sociétés clientes, hébergé en France ou dans l'Union européenne.
- Le cabinet travaille dans son espace cabinet, la société dans son espace société ; les deux passent par le web ou l'application mobile de Piliqi. Langue française, euro.
- Priorités : P1 = premier lot, indispensable ; P2 = deuxième lot ; P3 = plus tard. Le découpage figure en section 34.

## 2. Utilisateurs, rôles et droits

Neuf rôles couvrent les besoins : un droit se donne par rôle et par dossier, et les actions irréversibles sont réservées aux rôles qui en répondent.

### Rôles

| Rôle | Qui | Usage principal |
| --- | --- | --- |
| Administrateur cabinet | Associé ou responsable informatique | Paramètres, plans standards, utilisateurs et droits |
| Expert-comptable signataire | Professionnel inscrit à l'Ordre | Supervision finale, clôture définitive, attestations et rapports de mission, télétransmissions |
| Chef de mission | Superviseur d'un portefeuille | Revue, visas, clôtures de période, déclarations |
| Collaborateur comptable | Équipe de production | Saisie, banque, lettrage, inventaire, révision |
| Gestionnaire de paie | Équipe sociale du cabinet | Pièces de paie, DSN notées, variables du mois, contrôles URSSAF ; la paie, les embauches et les départs se font hors de Piliqi (Q18.1 de l'étude de la partie 18, option recommandée, 13/12/2026) |
| Juriste | Équipe juridique du cabinet | Actes, formalités notées, décisions des associés, approbation des comptes ; registres tenus hors de Piliqi (C18.8 de l'étude de la partie 18, 13/12/2026) |
| Assistant | Pré-comptabilisation | Collecte, tri des pièces, saisie simple |
| Utilisateur de la société | Dirigeant ou salarié de la société cliente, dans son espace Piliqi | Dépôt de pièces, réponses, consultation, signature, accord sur la liaison |
| Lecteur externe | Commissaire aux comptes, banquier, vérificateur, sur invitation | Lecture seule, durée limitée |

### Matrice des droits

| Action | Collaborateur | Chef de mission | Expert-comptable | Administrateur | Société liée | En clair |
| --- | --- | --- | --- | --- | --- | --- |
| Saisir ou modifier une écriture en brouillard | Oui | Oui | Oui | Non | Voir | Écrire une opération encore modifiable. |
| Valider des écritures | Oui | Oui | Oui | Non | Voir | Rendre les écritures définitives. |
| Clôturer une période | Non | Oui | Oui | Non | Voir | Fermer un mois : plus rien ne peut y entrer. |
| Clôturer définitivement un exercice | Non | Non | Oui | Non | Voir | Fermer l'année pour toujours. |
| Viser un cycle de révision | Niveau 1 | Niveau 2 | Niveau 3 | Non | Voir | Signer qu'une partie de la vérification est faite. |
| Télétransmettre une déclaration | Préparer | Oui | Oui | Non | Voir | Envoyer une déclaration aux impôts en ligne. |
| Signer une attestation ou un rapport de mission (M15, M23) | Non | Non | Oui | Non | Voir | Engager la signature de l'expert-comptable. |
| Exporter le FEC | Non | Oui | Oui | Non | Oui | Sortir le fichier de toute la comptabilité pour le fisc. |
| Déposer les pièces de paie et noter la DSN (M19) | Avec le rôle paie | Avec le rôle paie | Oui | Non | Propriétaire : envoyer les variables (facultatif), déposer les pièces de paie, noter les DSN ; comptes « Paie » : voir les pièces et les DSN des établissements de leur portée | Ranger les fiches de paie faites hors de Piliqi et noter la déclaration sociale du mois (Q18.1 de l'étude de la partie 18, option recommandée, 13/12/2026 ; le chef de mission ne lit la paie qu'avec le rôle paie, `equipe-du-cabinet.md`). |
| Préparer un acte, noter une formalité (M20) | Avec le rôle juridique | Avec le rôle juridique | Oui | Non | Propriétaire : tenir les associés, déposer la décision signée hors de Piliqi, noter la formalité | Rédiger les documents juridiques ; la signature et la formalité se font hors de Piliqi, puis se notent (C18.8 de l'étude de la partie 18, 13/12/2026). |
| Voir le foyer fiscal du dirigeant (M22) | S'il est dans l'équipe du dossier du foyer | S'il est dans l'équipe du dossier du foyer | S'il est dans l'équipe du dossier du foyer ou propriétaire du cabinet | Non | Le dirigeant concerné seul | Accéder au dossier du foyer fiscal du dirigeant, chaque consultation tracée (D7 de l'étude de la partie 18, 13/12/2026). |
| Paramétrer plans, modèles et règles du cabinet | Non | Non | Oui | Oui | Non | Régler les modèles communs à tous les dossiers du cabinet. |
| Gérer les utilisateurs et les droits | Non | Non | Non | Oui | Non | Créer les accès et dire qui peut faire quoi. |
| Voir honoraires et rentabilité | Non | Son portefeuille | Oui | Oui | Ses honoraires et le temps passé | Voir ce que le dossier rapporte au cabinet. |
| Déposer des pièces, y compris à l'endroit où le cabinet les demande ; répondre aux questions | Oui | Oui | Oui | Non | Oui | Envoyer factures et réponses au cabinet. |
| Proposer une liaison cabinet–société | Non | Oui | Oui | Oui | Oui | Inviter l'autre partie à se relier dans Piliqi. |
| Accepter une liaison et choisir ce qui est partagé | Non | Non | Non | Non | Oui (administrateur de la société) | Accepter le lien et choisir ce qui est partagé. |
| Mettre fin à une liaison | Non | Non | Oui | Oui | Oui (administrateur de la société) | Couper le lien entre le cabinet et le client. |
| Voir tout le travail fait sur un dossier | Oui | Oui | Oui | Non | Oui, son dossier, en lecture | Suivre en direct ce que le cabinet fait sur le dossier. |

« Voir » veut dire lecture seule, sur les mêmes écrans que le cabinet : la société suit en direct tout ce qu'il fait sur son dossier, sans pouvoir le modifier, et dépose chaque document demandé à l'endroit même de la demande. Seules exceptions (RG-M18-05) : la vigilance anti-blanchiment, la rentabilité et les notes internes du cabinet.

### Règles de gestion

- RG-DR-01 : un droit = un rôle appliqué à une liste de dossiers (portefeuille). Un utilisateur peut cumuler plusieurs rôles.
- RG-DR-02 : la double authentification est obligatoire pour tous les rôles du cabinet.
- RG-DR-03 : les actions sensibles (validation, clôture, télétransmission, export du FEC, changement de droits, liaison) sont tracées : qui, quand, quoi, depuis quelle adresse.
- RG-DR-04 : un lecteur externe reçoit un accès nominatif, en lecture seule, qui expire à la date fixée.
- RG-DR-05 : l'administrateur peut déléguer la clôture définitive à un autre rôle, par un paramètre tracé.
- RG-DR-06 : la société décide de la liaison : elle l'accepte, choisit ce qui est partagé et peut y mettre fin (section 4).
- RG-DR-07 : un utilisateur du cabinet ne voit que les sociétés liées à son cabinet et affectées à son portefeuille ; un utilisateur de la société voit en lecture tout le travail fait sur son dossier, mais ni les autres dossiers ni l'organisation interne du cabinet.
- RG-DR-08 : les rôles Gestionnaire de paie et Juriste s'ajoutent au profil d'un collaborateur ; ils ouvrent la paie (M19) ou le juridique (M20), sans droit de valider des écritures comptables.
- RG-DR-09 : les données des salariés (M19) et le foyer fiscal du dirigeant (M22) sont réservés aux rôles habilités du cabinet et, côté société, au propriétaire et aux comptes à qui il coche l'autorisation « Paie », chacun pour les seuls établissements de sa portée, ou au dirigeant concerné (C18.7 de l'étude de la partie 18, 13/12/2026).

## 3. Exigences réglementaires

L'espace cabinet de Piliqi doit appliquer dès sa mise en service les règles de tenue du PCG en vigueur en 2027, le format FEC, les durées de conservation et le calendrier des réformes de TVA et de facture électronique. Les paramètres qui changent chaque 1er janvier (taux de paie, plafond de la sécurité sociale, barèmes, calendrier fiscal) sont ceux de 2027 dès la mise en service, puis sont mis à jour chaque année.

| Règle | En clair | Texte | Ce que Piliqi doit faire |
| --- | --- | --- | --- |
| Livre-journal et grand livre obligatoires | Deux registres : le journal liste chaque opération par date ; le grand livre range les mêmes opérations compte par compte. | PCG art. 1021-1 ; C. com. art. R123-173 | Produire les deux livres, identifiés, numérotés et datés |
| Centralisation au moins mensuelle | Au moins chaque mois, les journaux détaillés (achats, ventes, banque…) sont totalisés et reportés dans le livre-journal et le grand livre. | PCG art. 1021-2 | Journal centralisateur mensuel |
| Inventaire au moins tous les 12 mois | Une fois par an, l'entreprise vérifie ce qu'elle possède et ce qu'elle doit (stocks, créances, dettes) et en fixe la valeur. | PCG art. 1021-3 | Module d'inventaire (M10) |
| Partie double | Chaque opération touche au moins deux comptes ; le total au débit est toujours égal au total au crédit. | PCG art. 1031-1 | Refuser toute écriture déséquilibrée à la validation |
| Enregistrement au jour le jour ou récapitulation mensuelle | On enregistre chaque opération une à une, ou un total par mois, à condition de garder le détail de chacune. | PCG art. 1031-2 | Garder le détail des opérations sous une écriture récapitulative |
| Validation irréversible | Une écriture validée ne se modifie plus et ne s'efface plus ; une erreur se corrige par une nouvelle écriture. | PCG art. 1031-3 | Interdire modification et suppression après validation |
| Clôture de période | Chaque mois est fermé au plus tard à la fin du mois suivant ; plus rien ne peut y entrer. | PCG art. 1031-4 | Figer chaque période au plus tard avant la fin de la suivante ; écriture tardive au premier jour de la période ouverte, avec sa date réelle |
| Pièce justificative sur chaque écriture | Chaque écriture repose sur un document (facture, relevé, contrat) qu'on doit pouvoir retrouver et montrer. | PCG art. 1032-1 et 1032-2 | Référence de pièce obligatoire, pièce consultable depuis l'écriture |
| Plan de comptes conforme | L'entreprise utilise la liste officielle des comptes numérotés : 401 fournisseurs, 512 banque, 706 ventes… | PCG art. 1011-5 | Plan conforme au PCG en vigueur, mis à jour par Piliqi |
| Nouvelle nomenclature, résultat exceptionnel restreint | Le PCG a été modernisé : certains comptes disparaissent et les ventes d'immobilisations changent de comptes. | Règlement ANC 2022-06 ; PCG art. 513-5 | Plus de comptes 79, 675, 775 ; cessions en 657 et 757 |
| Fichier des écritures comptables (FEC) | En cas de contrôle fiscal, l'entreprise remet toute sa comptabilité dans un fichier au format imposé ; à défaut, une amende d'au moins 5 000 €. | LPF art. L47 A-I et A47 A-1 ; CGI art. 1729 D | Générer et contrôler le FEC (M13) ; un défaut coûte 5 000 € d'amende |
| Conservation | Livres et pièces se gardent 10 ans ; l'administration fiscale peut les demander pendant 6 ans. | C. com. art. L123-22 (10 ans) ; LPF art. L102 B (6 ans) | Archiver écritures et pièces au moins 10 ans |
| Numérisation des factures papier | Une facture papier peut être scannée puis détruite, si la copie est fidèle et protégée contre toute modification. | LPF art. L102 B | Respecter les conditions de la copie fiable si le client détruit ses originaux |
| Fin du régime simplifié de TVA | Dès 2027, fin de la déclaration annuelle de TVA (CA12) : les petites entreprises déclarent chaque trimestre ou chaque mois. | Loi de finances pour 2025, art. 38 | CA3 pour tous les dossiers dès janvier 2027, trimestrielle par défaut ; dernière CA12, celle de 2026, déposée en 2027 |
| TVA recodifiée dans le CIBS | Depuis le 1er janvier 2027, les articles de loi sur la TVA sont dans le code des impositions sur les biens et services (CIBS) et non plus dans le CGI, à droit constant sauf quelques exceptions. | Ordonnances n° 2025-1247 du 17/12/2025 et n° 2026-671 du 27/07/2026 ; BOI-RES-TVA-000253 | Aides, règles et contrôles citent l'article du CIBS avec l'ancien article du CGI (L. 252-12 pour la marge, L. 213-151 pour les taux des DOM, L. 213-98 pour les soins médicaux) ; les annexes II à IV du CGI (déductions, mentions des factures, cadeaux) et le format des factures restent cités dans le CGI ; une facture peut renvoyer au CGI jusqu'au 30/06/2028. |
| Facture électronique | Les factures entre entreprises passent par des plateformes agréées : toutes doivent pouvoir les recevoir depuis septembre 2026 ; les PME les émettront en septembre 2027. | Réforme de la facturation électronique | Recevoir par plateforme agréée depuis le 01/09/2026 ; émission et e-reporting des PME au 01/09/2027 |
| Télédéclarations | Les déclarations de TVA et leur paiement partent en ligne vers l'administration par le partenaire EDI de PILIQI ; la liasse, les déclarations de résultats, l'impôt sur les sociétés et les comptes annuels n'y passent jamais : ils se déposent hors de PILIQI, qui en note le dépôt. | Procédures EDI de la DGFiP | EDI-TVA, EDI-Paiement et EDI-Requête par le partenaire EDI ; jamais EDI-TDFC |
| Anti-blanchiment (LCB-FT) | Le cabinet vérifie qui est vraiment son client, surveille les opérations inhabituelles et garde la trace de ses vérifications. | Code monétaire et financier | Identifier client et bénéficiaires effectifs, tracer la vigilance |
| Données personnelles | Piliqi traite des données personnelles pour le cabinet et les sociétés ; un contrat fixe ce qu'il a le droit d'en faire. | RGPD, art. 28 | Piliqi agit comme sous-traitant du cabinet et de chaque société ; le partage repose sur l'accord de la société |
| Mission de présentation | La mission habituelle de l'expert-comptable sur les comptes annuels ; elle se termine par une attestation signée. | Norme professionnelle NP 2300 | Produire l'attestation de présentation (M15) |
| Déclaration sociale nominative (DSN) | Chaque mois, l'employeur déclare en un seul fichier les salaires et les cotisations de chaque salarié. | Code de la sécurité sociale, art. L133-5-3 | Déposer la DSN au plus tard le 5 ou le 15 du mois suivant, selon l'effectif et le jour de paie, reporté au jour ouvrable suivant (M19 ; D2 de l'étude de la partie 18, 13/12/2026) |
| Double des bulletins de paie | L'employeur garde une copie de chaque bulletin de paie pendant 5 ans. | C. trav. art. L3243-4 | Conserver un double des bulletins pendant 5 ans (M19) |
| Formalités des entreprises | Créer une société, changer son siège ou son dirigeant, la fermer : tout se déclare en ligne sur un seul site. | Guichet unique des formalités, opéré par l'INPI ; obligatoire depuis le 01/01/2023 | Créations, modifications et cessations déposées sur le guichet unique hors de Piliqi, puis notées avec leur récépissé (M20 ; C18.8 de l'étude de la partie 18, 13/12/2026) |
| Comptes des associations | Les associations ont leur propre modèle de comptes : dons reçus pour un projet précis, bénévolat… | Règlement ANC 2018-06 | Fonds reportés et dédiés, contributions volontaires en nature, états au modèle associatif (M24) |
| Comptes consolidés | Un groupe additionne les comptes de la société mère et de ses filiales, comme s'il n'y avait qu'une seule entreprise. | Règlement ANC 2020-01 | Consolider selon les méthodes du règlement (M24) |
| Revenus de capitaux mobiliers versés | Quand une société verse des dividendes ou des intérêts, elle les déclare aux impôts et retient un prélèvement pour les associés personnes physiques. | CGI art. 242 ter (IFU) ; déclaration 2777 | IFU au plus tard le 15 février ; 2777 au plus tard le 15 du mois qui suit le paiement (M25 ; CGI, art. 1671 C ; CGI, ann. III, art. 49 D ; D4 de l'étude de la partie 18, 13/12/2026) |
| Échanges de biens dans l'UE | Une entreprise qui vend des marchandises dans d'autres pays de l'UE le déclare chaque mois à la douane ; une enquête statistique peut s'y ajouter. | CGI art. 289 B (état récapitulatif) ; enquête statistique EMEBI | Préparer l'état récapitulatif et l'EMEBI depuis les factures intra-UE (M25) |
| Examen limité | Une vérification des comptes plus poussée que la présentation, mais moins qu'un audit ; souvent demandée par une banque ou un investisseur. | Norme professionnelle NP 2400 | Programme, dossier et rapport d'examen limité (M23) |
| Livre de police des objets rachetés | Un établissement qui rachète un objet d'occasion à un particulier inscrit le vendeur, sa pièce d'identité, l'objet et le prix, le jour même, dans un livre par établissement. | Code pénal, art. 321-7, 321-8 et R. 321-1 à R. 321-12 ; C. mon. fin. art. L. 112-6 et D. 112-3 (espèces) | Livre par établissement, lignes qui ne se modifient plus, corrections en mentions datées, données gardées dix ans, contrôle sans écriture par le cabinet (section 4.7) |

Ces règles changent chaque année. L'équipe Piliqi assure une veille et livre les mises à jour avant leur date d'effet (section 31).

## 4. Intégration dans Piliqi : espaces, liaison, plan et maquettes

Le module cabinet vit dans Piliqi : le cabinet travaille dans son espace, chaque dossier peut être lié à l'espace de la société cliente, et un document n'existe qu'une fois, visible des deux côtés. Ce chapitre fixe le plan fonctionnel et les directives d'écrans ; la base de données reste à concevoir par l'équipe technique de Piliqi.

&#91;embedded content: Architecture fonctionnelle · 25 modules autour de l'écriture\]

Les modules de gauche créent des écritures, dont la paie (M19), ceux de droite les lisent ; les dossiers, la gestion interne et la liaison avec l'espace société encadrent l'ensemble ; les autres missions (M20 à M25) s'appuient sur les mêmes données. Les échanges avec l'extérieur sont décrits en section 30.

### 4.1 Deux espaces liés

Le cabinet et ses clients travaillent dans le même Piliqi, chacun dans son espace ; la liaison entre les deux est décidée par la société.

| Espace | Qui l'utilise | Ce qu'on y fait |
| --- | --- | --- |
| Espace cabinet | Les équipes du cabinet | Production comptable et fiscale (M01 à M16), gestion interne (M17), liaisons avec les sociétés (M18), autres missions du cabinet (M19 à M25) |
| Espace société | Les utilisateurs de la société cliente | Son activité et ses documents dans Piliqi, plus le menu « Mon cabinet », où elle voit sa comptabilité, sa paie, son juridique et ses missions sur les mêmes écrans que le cabinet, en lecture (M18) |

Deux sortes de dossiers dans l'espace cabinet :

- **Dossier lié** : la société a un espace Piliqi et a accepté la liaison. Ses documents remontent seuls au cabinet ; les livrables du cabinet apparaissent dans son espace.
- **Dossier autonome** : la société n'utilise pas Piliqi. Le cabinet travaille seul dans son espace et dépose lui-même les pièces. Il peut inviter la société plus tard : à l'acceptation, le dossier rejoint l'espace société, sans doublon.

Étapes de la liaison :

1. Le cabinet invite la société (SIREN et e-mail du dirigeant), ou la société invite son cabinet depuis « Mon cabinet ».
2. L'administrateur de la société accepte et choisit ce qui est partagé (4.2).
3. Piliqi rattache le dossier du cabinet à l'espace société ; l'historique déjà présent devient visible selon ce choix.
4. La synchronisation fonctionne ensuite en continu, dans les deux sens.
5. L'un ou l'autre peut mettre fin à la liaison, selon les règles de 4.3.

### 4.2 Ce qui se synchronise

Une pièce ou un livrable n'est enregistré qu'une fois dans Piliqi ; la liaison décide seulement qui le voit.

&#91;embedded content: Liaison cabinet–société · 4 flux montants, 4 flux descendants\]

La colonne « Partagé si » dépend du choix fait par la société quand elle accepte la liaison.

| Élément | Créé dans | Visible dans | Partagé si | Règle |
| --- | --- | --- | --- | --- |
| Factures de vente émises dans Piliqi | Espace société | Espace cabinet, file de pré-comptabilisation | La société partage ses factures | Données structurées, sans OCR |
| Factures d'achat reçues, dont les factures électroniques | Espace société | Espace cabinet, file de pré-comptabilisation | La société partage ses factures | Totaux non modifiables (RG-M03-02) |
| Justificatifs (photos, PDF) | L'un ou l'autre espace | Les deux | La société partage ses justificatifs | Un seul fichier, jamais dupliqué |
| Relevés bancaires | Connexion bancaire de la société | Espace cabinet, banque | La société partage sa banque | Une seule connexion bancaire |
| Questions et réponses | Espace cabinet, espace société | Les deux | Toujours | Rattachées à la pièce ou à l'opération |
| Documents demandés par le cabinet | Demande : espace cabinet ; dépôt : espace société | Les deux | Toujours | Déposés à l'endroit de la demande, rattachés automatiquement (RG-M18-06) |
| Écritures comptables | Espace cabinet | Les deux | Toujours | Lecture seule côté société ; brouillards marqués « en cours » |
| Déclarations, accusés, liasse, plaquette | Espace cabinet | Les deux, après publication | Toujours | Versions figées |
| Lettre de mission ; procès-verbaux et décisions des associés, signés hors de Piliqi puis déposés (C18.8 de l'étude de la partie 18, 13/12/2026) | Espace cabinet | Les deux | Toujours | Signature électronique pour la lettre de mission seule |
| Dossier de révision et temps passé sur le dossier | Espace cabinet | Les deux | Toujours | Lecture seule côté société |
| Tableau de bord comptable | Calculé par Piliqi | Espace société | Toujours | Mis à jour à chaque période validée |
| Vigilance anti-blanchiment, rentabilité, notes internes | Espace cabinet | Espace cabinet seulement | Jamais | Privés au cabinet (RG-M18-05) |

### 4.3 Règles de la liaison et de la synchronisation

- RG-LI-01 : la liaison n'existe qu'après acceptation par un administrateur de la société.
- RG-LI-02 : une société n'est liée qu'à un seul cabinet à la fois pour sa comptabilité.
- RG-LI-03 : un document est enregistré une seule fois ; il apparaît dans les deux espaces selon ce que la société partage.
- RG-LI-04 : une action faite dans un espace apparaît dans l'autre en moins d'une minute.
- RG-LI-05 : la société ne peut pas supprimer un document déjà comptabilisé ; sa demande devient une question au cabinet.
- RG-LI-06 : le cabinet ne voit rien en dehors de ce que la société partage ; la société voit en lecture tout le travail fait sur son dossier, brouillards et révision compris (exceptions en RG-M18-05).
- RG-LI-07 : les livrables publiés par le cabinet (déclarations, liasse, plaquette, attestation) apparaissent dans l'espace société en version figée ; le travail en cours y est visible en lecture, marqué « en cours ».
- RG-LI-08 : dossier autonome devenu lié : les pièces et écritures déjà saisies par le cabinet sont rattachées à l'espace société, sans doublon avec ce que la société a déjà (rapprochement par numéro de facture, montant et date).
- RG-LI-09 : quand une société change de cabinet, le nouveau cabinet accède à l'historique partagé par la société, sans import ; le dossier de révision de l'ancien cabinet ne lui est pas transmis.
- RG-LI-10 : à la fin d'une liaison, la société garde toutes ses données ; le cabinet garde en lecture seule son dossier de révision et les livrables qu'il a produits, pour ses obligations de conservation.
- RG-LI-11 : chaque événement de liaison (invitation, acceptation, changement de partage, fin) est tracé et visible des deux côtés.

### 4.4 Plan de navigation

L'espace cabinet ajoute six entrées au menu de Piliqi ; l'espace société n'en reçoit qu'une, « Mon cabinet ».

Espace cabinet :

1. Tableau de bord : portefeuille, échéances proches, alertes (E-M17-01).
2. Dossiers : liste des dossiers (E-M01-01), puis, dans un dossier, ces onglets :
   1. Paramètres, dont le référentiel du dossier (M24) et l'onglet Liaison (E-M01-02)
   2. Pièces (E-M03-01 à E-M03-03)
   3. Ventes et achats : les pièces comptables des établissements du client, en trois vues (EF-M18-18)
   4. Saisie (E-M04-01 à E-M04-04)
   5. Banque (E-M05-01 à E-M05-03)
   6. Tiers (E-M06-01 à E-M06-03)
   7. Éditions (E-M07-01 à E-M07-03)
   8. Déclarations, y compris les déclarations complémentaires (E-M08-01 à E-M08-03, M25)
   9. Immobilisations (E-M09-01 à E-M09-03)
   10. Inventaire, révision et clôture (E-M10-01, E-M11-01 à E-M11-04, E-M12-01)
   11. FEC et liasse (E-M13-01, E-M14-01)
   12. Plaquette et approbation des comptes (E-M15-01, E-M15-02, E-M16-01)
   13. Paie (E-M19-01 à E-M19-04)
   14. Juridique (E-M20-01 à E-M20-03)
   15. Conseil et pilotage (E-M21-01 à E-M21-04)
   16. Missions particulières (E-M23-01 à E-M23-03)
3. Foyers fiscaux des dirigeants : un dossier par foyer, à part de la société (E-M22-01 à E-M22-03).
4. Échéancier du portefeuille (E-M17-02).
5. Temps et honoraires (E-M17-03).
6. Liaisons : invitations envoyées et reçues, sociétés liées (E-M18-03).
7. Paramètres du cabinet : plans standards, modèles, règles d'affectation, cycles de révision, utilisateurs et droits.

Espace société, menu « Mon cabinet » :

1. Accueil : questions du cabinet, documents demandés, signatures en attente (E-M18-01).
2. Comptabilité : les mêmes onglets que le dossier du cabinet (Pièces, Saisie, Banque, Tiers, Éditions, Déclarations, Immobilisations, Inventaire et révision, Clôture, FEC et liasse, Plaquette), en lecture seule, avec le dépôt des documents demandés à l'endroit de chaque demande (E-M18-05).
3. Paie : pièces de paie et DSN en lecture pour le propriétaire et les comptes qui ont l'autorisation « Paie », pour les établissements de leur portée, le propriétaire et l'expert-comptable déclaré pouvant aussi déposer les pièces et noter les DSN ; variables du mois saisies ici par le propriétaire, ou envoyées en document par un échange « Paie », où il écrit seul (E-M19-01, EF-M19-04 ; D1 de l'étude de la partie 18, 13/12/2026).
4. Juridique : associés, décisions des associés signées hors de Piliqi et déposées, distributions et leurs 2777, opérations en cours, formalités notées ; ni signature ni registre dans Piliqi (E-M20-01 à E-M20-03 ; C18.8 de l'étude de la partie 18, 13/12/2026).
5. Pilotage : prévisionnel, budget et indicateurs publiés par le cabinet (E-M21-01, E-M21-03).
6. Ma déclaration de revenus : visible du seul dirigeant concerné (E-M22-01 à E-M22-03).
7. Documents publiés : déclarations et accusés, liasse, plaquette, lettres de mission, procès-verbaux, attestations et rapports de mission.
8. Tableau de bord comptable : trésorerie, créances, chiffre d'affaires (E-M18-04).
9. Liaison : cabinet lié, ce qui est partagé, historique, fin de la liaison (E-M18-02).

### 4.5 Directives des maquettes

Chaque écran suit la maquette du même numéro dans la [page illustrée](https://claude.ai/artifact/MNWcFhweESPMRQy9QXPdHX) : la maquette fixe le contenu et la disposition, la charte graphique de Piliqi fixe le style.

Le comportement de ces écrans (rôles, liaison avec la société, calculs, circuits) se voit dans la [maquette unique interactive](https://claude.ai/artifact/9a4vitQER6WXboWcqbcGD3), décrite en 4.6.

Directives communes à tous les écrans :

- Bandeau de dossier en tête : nom de la société, exercice, statut de liaison (lié ou autonome), utilisateur.
- Production entièrement utilisable au clavier ; tableaux denses ; montants alignés à droite, en chiffres de largeur fixe.
- Chaque état est dit par une couleur et par un mot : rapproché, proposé, en attente ; révisé, en cours, anomalie.
- Badge d'origine sur chaque pièce : espace société, e-mail, plateforme agréée, cabinet.
- Actions irréversibles (validation, clôture, télétransmission) toujours confirmées.
- Côté société, chaque écran du dossier reprend la maquette du cabinet, en lecture seule. La seule action est « Déposer le document demandé », placée sur l'élément que le cabinet a marqué.
- Sur mobile : l'espace société et la consultation ; la production se fait sur ordinateur.
- Les écrans de paie et du foyer fiscal portent un bandeau « Accès réservé » qui nomme le rôle ou l'autorisation qui les ouvre (« Réservé au propriétaire et aux comptes qui ont l'autorisation « Paie » »), jamais des personnes (RG-DR-09 ; C18.7 de l'étude de la partie 18, 13/12/2026).

| Écran | Maquette | Ce que l'écran montre et permet |
| --- | --- | --- |
| E-M01-02 Fiche dossier | 1 | Onglets Identité, Fiscal, Comptable, Mission, Banques, Accès, Liaison. Bandeau d'état : lettre de mission, LCB-FT, mandat EDI, liaison. Paramètres fiscaux avec date d'effet. |
| E-M02-03 Journaux et périodes | 2 | Grille journaux × 12 mois : C (clôturée), V (validée), B (brouillard) ou vide. Actions Valider, Clôturer, Journal centralisateur. |
| E-M03-02 Traitement d'une pièce | 3 | Trois zones : file des pièces, pièce avec zones lues, proposition d'écriture avec score et explication. Actions Valider, Modifier, Question à la société. |
| E-M04-01 Saisie au kilomètre | 4 | Colonnes jour, pièce, compte, tiers, libellé, débit, crédit, TVA, échéance. Comptes proposés pendant la frappe. Pied : totaux, écart, état. |
| E-M05-01 et E-M05-03 Banque | 5 | Relevé avec affectation et statut par ligne ; compteurs rapprochées, proposées, en attente ; état de rapprochement avec l'écart en vert quand il est nul. |
| E-M06-01 Compte de tiers | 6 | Lettre par ligne, lettrage partiel en minuscule pointillée ; au survol d'une ligne, ses partenaires de lettrage se surlignent. |
| E-M06-03 Balance âgée | 6 bis | Cinq tranches d'ancienneté, total par tranche, ligne en alerte au-delà de 90 jours. |
| E-M07-02 Grand livre | 7 | Solde progressif, colonne de pointage, totaux de la période. |
| E-M07-02 Balance | 8 | Six colonnes de montants, ligne de totaux, mention « balance équilibrée », résultat des classes 6 et 7. |
| E-M08-01 Déclaration de TVA | 9 | Cases au format du formulaire, comptes d'origine de chaque case, écriture de liquidation, statut EDI. |
| E-M09-01 et E-M09-02 Immobilisations | 10 | Liste avec dotation et VNC ; plan du bien sélectionné ; aperçu de l'écriture de dotation. |
| E-M10-01 Assistant d'inventaire | 11 | Type, objet, débit, crédit, montant, extourne, origine, statut ; validation ligne par ligne. |
| E-M11-01 Révision | 12 | Cycles avec barre d'avancement et statut ; contrôles automatiques ; revue analytique ; feuille maîtresse du cycle choisi. |
| E-M12-01 Assistant de clôture | 13 | Étapes numérotées avec statut ; étape irréversible signalée en rouge ; aperçu de l'écriture de clôture et de l'affectation. |
| E-M13-01 FEC | 14 | Séparateur et encodage ; aperçu des lignes avec séparateurs visibles ; rapport de contrôle. |
| E-M14-01 Liasse | 15 | Arbre des formulaires avec statut ; comptes d'origine poste par poste ; contrôles ; dépôt noté avec son accusé (C17.2 de l'étude de la partie 17, 13/12/2026). |
| E-M15-01 Plaquette | 16 | Vignettes des pages, SIG, extrait d'attestation, bouton « Remettre au client » (C17.6 de l'étude de la partie 17, 13/12/2026). |
| E-M16-01 Juridique annuel | 23 | Échéances d'assemblée et de dépôt, modèles d'actes, déclaration de confidentialité. |
| E-M17-01 Portefeuille | 17 | Indicateurs en tête ; une ligne par dossier avec avancement, prochaine échéance, alerte et statut de liaison. |
| E-M18-01 Mon cabinet, côté société | 18 | Dans l'application Piliqi de la société : solde, question du cabinet avec réponse directe, pièce demandée, bouton photo. |
| E-M18-02 et E-M18-03 Liaison | 19 | Côté société : cabinet lié, choix de ce qui est partagé, historique, fin de liaison. Côté cabinet : invitations et statuts. |
| E-M18-05 Comptabilité, côté société | 20 | Les écrans du dossier du cabinet, à l'identique et en lecture seule. Sur chaque demande du cabinet (ligne de banque, pièce manquante, question de révision), un bouton « Déposer le document demandé ». Aucune autre action. |
| E-M19-01 Paie du mois | 21 | Un salarié par ligne, repris du journal de paie déposé : brut, cotisations salariales, prélèvement à la source, net. Bandeau DSN avec échéance et état. Écriture du journal PA saisie au brouillard depuis le journal de paie, et contrôle avec le virement des salaires. Actions Déposer les pièces du mois, Noter le dépôt de la DSN (Q18.1 et D2 de l'étude de la partie 18, 13/12/2026). |
| EF-M19-04 Variables du mois, côté société | 22 | Dans l'espace société : absences par nature et dates, heures supplémentaires, primes, entrées et sorties par salarié, sans motif médical ni certificat, un justificatif seulement pour une prime, une entrée ou une sortie, bouton « Envoyer au cabinet ». Pièces de paie et DSN des mois passés en lecture. La saisie reste facultative : un document ou un message suffit, et le cabinet saisit (D1 de l'étude de la partie 18, 13/12/2026). |
| E-M20-01 et E-M20-02 Juridique | 23 | À gauche, le dossier juridique : capital, associés, dirigeant, bénéficiaire effectif, dernière approbation des comptes. À droite, l'opération en cours par étapes : projet de décision, décision signée hors de Piliqi et déposée, annonce légale, formalité faite sur le guichet unique et notée, Kbis noté (C18.8 de l'étude de la partie 18, 13/12/2026). |
| E-M21-01 Prévisionnel | 24 | Hypothèses à gauche, plan de trésorerie mensuel à droite ; un mois sous zéro est en rouge ; la date des barèmes est affichée. |
| E-M22-02 Foyer fiscal du dirigeant | 25 | Pièces du foyer (bulletins, IFU, relevés de dividendes que la société remet au dirigeant), notes et échéances ; rien n'est repris de la société ni calculé, aucune déclaration envoyée. Bandeau d'accès réservé (D7 et Q18.5 de l'étude de la partie 18, option recommandée, 13/12/2026). |
| E-M23-01 et E-M23-02 Missions et attestation | 26 | Missions du dossier avec statut ; attestation en cours : montants repris des écritures validées, date d'extraction, contrôles, signature de l'expert-comptable. |
| EF-M24-01 Référentiel du dossier | 27 | À la création d'un dossier : sept référentiels au choix et, pour celui retenu, ce qui change (plan de comptes, états, déclarations). |
| EF-M25-01 Déclarations complémentaires | 28 | Une ligne par déclaration possible : à faire, faite hors de Piliqi et notée avec sa pièce, ou « sans objet » avec sa raison ; échéance, accusé de réception (Q18.6 de l'étude de la partie 18, option recommandée, 13/12/2026). |

### 4.6 Maquette unique interactive

La [maquette unique](https://claude.ai/artifact/9a4vitQER6WXboWcqbcGD3) fait fonctionner l'espace cabinet et l'espace société dans Piliqi, le 3 décembre 2027, avec le Cabinet Exemple et sept clients. Elle fixe ce que les maquettes écran par écran ne montrent pas : qui voit quoi, ce qui passe d'un espace à l'autre, et les calculs.

Le sélecteur « Qui regarde » change de personne : cinq membres du cabinet et douze personnes des sociétés, chacune avec ses droits. Le parcours guidé rejoue douze scénarios en 36 étapes, du dépôt d'une facture à la création d'un client. Les données sont fictives.

| Partie de la maquette | Ce qu'elle fixe | Exigences |
| --- | --- | --- |
| Coque Piliqi | Menus de Piliqi, société en vert et cabinet en bleu, police Inter, mode sombre, téléphone, recherche au clavier (Ctrl K) | 4.4, 4.5 |
| « Mon cabinet » côté société | Tout le travail du cabinet sur les mêmes écrans, en lecture : comptabilité, banque, TVA, paie, juridique, mission. La société n'agit que là où on lui demande quelque chose : répondre, déposer, signer, donner son accord, partager sa banque | EF-M18-12, EF-M18-13 |
| Charges de Piliqi | Une dépense saisie par la société arrive au cabinet ; quatre états visibles des deux côtés ; correction par extourne ; règles de TVA non récupérable | EF-M18-14, EF-M08-21 |
| TVA de Piliqi | Le même chiffre des deux côtés : estimé à date, préparé, accord de la société, déposé. Crédit de TVA de départ vérifié, puis reporté en ligne 22 | EF-M08-19, EF-M08-20, EF-M18-15 |
| Commerces | Établissements et caisses, registre des téléphones, livre de police, dépôt-vente, TVA sur la marge, taux des DOM, ventes à distance (OSS), rôles par établissement | EF-M08-15 à EF-M08-18, EF-M18-16, EF-M18-17 |
| Ventes et achats, côté cabinet | Le cabinet n'entre pas dans les établissements : il lit leurs pièces comptables dans le dossier, en Journaux, Mois par mois ou Suivi des pièces, les exporte en CSV et pose ses questions sur la pièce | EF-M18-18, RG-M18-07 |
| Nouveau client | Assistant pour sept types de clients, mise en place en étapes, échéancier, honoraires proposés, fiche du dossier | EF-M01-14 à EF-M01-18 |
| Règles à jour | Version des règles affichée en permanence (2027.4, du 1er décembre 2027) et appliquée sans action du cabinet | Section 3 |

| Client | Activité | Ce qu'il montre |
| --- | --- | --- |
| SAS Atelier Morel | Menuiserie, 7 salariés | Dossier lié complet : TVA mensuelle sur option, paie et DSN, juridique, lettre de mission 2028 à signer |
| SARL Hôtel des Tilleuls | Hôtel-restaurant, 14 salariés | Z de caisse, TVA à 10 % et 20 %, paie d'un prestataire, partage de la banque |
| Dr A. K. | Médecin, BNC | Dossier autonome qui se relie ; TVA exonérée ; déclaration 2035 |
| SAS Lebrun Mobile | Téléphonie à Lyon | Neuf, occasion à la TVA sur la marge, pièces, réparations ; CA3 trimestrielle |
| SAS Mobile Express | Trois boutiques de téléphonie | Rôles par établissement, recharges vendues au nom de l'opérateur, CA3 mensuelle |
| SARL Troc Multimédia | Occasion et dépôt-vente à Nantes | Livre de police, registre des dépôts, crédit de TVA de départ à corriger |
| SAS Maison Ferrand | Épicerie fine à Lyon et en Martinique | Taux de 2,1 % à 20 %, dont ceux des DOM ; ventes à distance déclarées à l'OSS ; crédit de départ vérifié |

La maquette est vérifiée automatiquement : les 966 écrans des dix-sept personnes ouverts sans erreur, les 36 étapes du parcours, la création des sept types de clients, en thème clair et sombre, sur ordinateur et sur téléphone.

### 4.7 Livre de police (registre des objets mobiliers)

Un établissement qui rachète un objet d'occasion à un particulier (téléphone, console, ordinateur) l'inscrit le jour même dans un livre de police : qui a vendu, avec quelle pièce d'identité, quel objet, à quel prix. Dans Piliqi, la société ouvre un livre par établissement, l'établissement y inscrit ses rachats, et le cabinet le contrôle sans jamais y écrire.

**Qui est concerné.** Toute entreprise dont l'activité comporte la vente d'objets usagés ou achetés à d'autres que leur fabricant ou un commerçant (code pénal, art. 321-7). Le livre vaut aussi pour les objets reçus en dépôt-vente. Dans la maquette : Lebrun Mobile, Mobile Express (trois établissements) et Troc Multimédia.

**Qui fait quoi**

| Qui | Ce qu'il fait | Ce qu'il ne fait pas | Dans Piliqi |
| --- | --- | --- | --- |
| La société (son propriétaire) | Déclare l'activité à la préfecture avant le premier rachat et garde le récépissé. Ouvre un livre par établissement ouvert au public, le clôt quand l'établissement ferme. Choisit les vendeurs qui peuvent inscrire un rachat. | Rien ne lui est interdit, mais une ligne inscrite ne se modifie plus, même pour elle. | Espace société, Stock, Livre de police : récépissé, Ouvrir, Clore, cases des vendeurs autorisés, Présenter le livre |
| Le responsable de l'établissement | Inscrit chaque rachat de son établissement, au moment où il a lieu. Complète une pièce oubliée par une mention datée. | Ne voit pas le livre des autres établissements. N'ouvre ni ne clôt un livre. | Espace établissement, Occasions, Livre de police, dans le menu seulement (pas sur le tableau de bord) ; ses filtres « Pièce manquante » et « Bon manquant » montrent les rachats à compléter |
| Le vendeur | Inscrit un rachat, seulement si la société l'a autorisé. | Ne voit ni le registre des objets ni les marges. Sans autorisation, il n'a ni le menu ni la page. | Même page que le responsable, réduite au livre de son établissement |
| Le cabinet comptable | Contrôle le livre chaque mois : pièces manquantes, IMEI, espèces, accord avec le registre des objets et la TVA sur la marge. Pose ses questions à la société. Peut présenter le livre. | N'écrit jamais dans le livre : il n'a vu ni le vendeur ni sa pièce. | Espace cabinet, dossier, Stock, Livre de police, en lecture ; aucun bouton d'écriture |
| Les autorités (police, gendarmerie) | Demandent le livre à tout moment. | Refuser de le leur présenter est un délit. | Présenter le livre produit un PDF daté, noté au journal d'audit |

**Avant d'ouvrir le premier livre : la déclaration préalable.** La société déclare son activité à la préfecture ou sous-préfecture de son établissement principal, à Paris à la préfecture de police (code pénal, art. R. 321-1). Elle remplit le formulaire cerfa n° 11733\*02, qui vaut demande d'inscription au registre des revendeurs d'objets mobiliers, et reçoit un récépissé. Piliqi demande le numéro et la date de ce récépissé avant d'ouvrir un livre.

**Saisir la déclaration et l'ancien livre papier.** L'en-tête de chaque livre montre trois faits : depuis quand il est tenu dans Piliqi et par qui, le récépissé (numéro, date, préfecture), et l'ancien livre papier s'il y en a eu un (date de clôture, conservation jusqu'à cinq ans après, lieu de rangement). Le récépissé se saisit à l'ouverture du livre. Ensuite, « Changer » enregistre un nouveau récépissé, après une nouvelle déclaration ou pour corriger une erreur : l'ancien reste dans l'historique, avec la date et l'auteur du changement.

L'ancien livre papier se saisit à l'ouverture ou par « Modifier ». Sa date de clôture ne peut pas dépasser le jour où le livre de Piliqi s'ouvre, et son lieu de rangement est obligatoire. Seuls le propriétaire et les administrateurs de toute la société saisissent ces informations ; le responsable de l'établissement et le cabinet les lisent sans pouvoir les changer. Chaque saisie va au journal d'audit, et l'en-tête explique d'où viennent ces informations.

**Ce qu'on inscrit à chaque rachat**

| Mention | Exemple |
| --- | --- |
| Nom, prénoms, qualité et domicile du vendeur | MARTIN Camille, particulier, 3 rue des Lilas, 93100 Montreuil |
| Nature, numéro et date de délivrance de sa pièce d'identité, avec l'autorité qui l'a établie | Carte d'identité X4RT55Z12 du 10/05/2022, préfecture de la Seine-Saint-Denis |
| Description de l'objet, qui permet de le reconnaître | Samsung Galaxy S21, 128 Go, noir, IMEI 356938035643809 |
| Prix d'achat et mode de règlement | 140 €, virement |
| Date du rachat et numéro d'ordre | 5 mars 2027, MTR-078 |

Ces mentions sont fixées par les articles R. 321-3 à R. 321-5 du code pénal. Le numéro d'ordre figure aussi, de façon visible, sur l'objet ou le lot. Il suit l'ordre des rachats, sans trou, et chaque établissement a sa propre suite.

**Un livre tenu dans un logiciel.** La loi admet un livre tenu par traitement automatisé, avec les mêmes mentions. Le logiciel doit garantir l'intégrité, l'intangibilité et la sécurité des données. Seul un livre papier se fait coter et parapher par le commissaire de police ou le maire. Dans Piliqi :

- une ligne inscrite ne se modifie plus et ne s'efface pas ;
- un oubli ou une erreur se corrige par une mention datée ajoutée sous la ligne, qui reste visible, comme un avoir corrige une facture ;
- chaque inscription, mention, ouverture, clôture et présentation du livre est notée au journal d'audit, avec la personne et l'heure.

**Combien de temps le garder.** Les données d'un livre tenu dans un logiciel se conservent dix ans à compter de leur inscription. Un livre papier se conserve cinq ans à compter de sa clôture. Un livre clos dans Piliqi reste donc consultable dix ans après sa dernière ligne ; l'ancien livre papier de l'établissement, lui, est gardé cinq ans en boutique.

**Les règles qui s'ajoutent au rachat**

- Espèces : un professionnel ne paie pas en espèces une somme de plus de 1 000 € (code monétaire et financier, art. L. 112-6 et D. 112-3). Au-delà de 1 000 €, aucune partie du prix ne se paie en espèces : on ne fractionne pas. L'amende peut atteindre 5 % des sommes payées en espèces, due par l'établissement et le vendeur ensemble (art. L. 112-7). Piliqi refuse un rachat de plus de 1 000 € réglé en espèces ; 1 000 € tout rond reste permis.
- IMEI : Piliqi vérifie qu'il compte 15 chiffres et que sa clé de contrôle est juste. Un même IMEI ne s'inscrit pas deux fois. Ce contrôle est propre à Piliqi, la loi demande seulement une description qui permette de reconnaître l'objet.
- TVA sur la marge : l'objet racheté entre au registre des objets avec son prix d'achat. À la revente, la marge se calcule depuis ce prix (EF-M08-15).
- Données personnelles : l'identité du vendeur et les références de sa pièce d'identité (nature, numéro, date, autorité), jamais une copie de la pièce, sont des données personnelles, recueillies parce que la loi l'impose (RGPD, art. 6, 1, c). Seuls ceux qui tiennent ou contrôlent le livre les voient. Elles s'effacent dix ans après l'inscription, le jour anniversaire (D7 de l'étude de la partie 21 ; `caisse-et-clotures.md`, « Seules s'effacent »).
- Bijoux et objets en or, argent ou platine : la douane impose ses propres règles, hors de cette section.

**Rachat en lot.** Un même vendeur cède plusieurs objets pour un seul prix : Piliqi enregistre un seul vendeur et une seule pièce d'identité, puis une ligne par objet, chacune avec son numéro d'ordre, à la suite, vingt objets au plus. Chaque objet garde sa description et, pour un téléphone, son IMEI. Le prix total se répartit entre les objets : la somme des parts doit égaler le prix, et la marge de chaque objet se calcule sur sa part. Le plafond des espèces porte sur le prix total du lot : un lot de 1 050 € ne se paie pas en espèces, même si chaque objet vaut moins de 1 000 €.

**Sanctions**

| Manquement | Peine | Texte |
| --- | --- | --- |
| Ne pas tenir le livre, le tenir de façon inexacte ou refuser de le présenter | 6 mois d'emprisonnement et 30 000 € d'amende | Code pénal, art. 321-7 |
| Racheter sans déclaration préalable | Amende de 1 500 €, 3 000 € en cas de récidive | Code pénal, art. R. 321-1 et suivants |

La maquette unique (section 4.6) montre chacun de ces écrans et les refus : pièce manquante, IMEI faux ou déjà inscrit, espèces de plus de 1 000 €, vendeur non autorisé, cabinet qui tente d'écrire. Les sources sont en section 36.

## 5. M01 · Dossiers clients et paramétrage

Un dossier se crée en moins de cinq minutes à partir du SIREN, et ses paramètres datés pilotent les journaux, les déclarations, la liasse et les échéances.

### Écrans

- E-M01-01 Portefeuille : liste des dossiers, filtres par collaborateur, date de clôture, régime et statut.
- E-M01-02 Fiche dossier en sept onglets : Identité, Fiscal, Comptable, Mission, Banques, Accès, Liaison.
- E-M01-03 Assistant de création : SIREN, modèle de dossier, exercices, équipe, mission.

### Exigences

| ID | Exigence | Priorité | En clair |
| --- | --- | --- | --- |
| EF-M01-01 | Créer un dossier depuis le SIREN : raison sociale, adresse, forme juridique, code APE et date de création récupérés par l'API Sirene de l'INSEE. Si la société a déjà un espace Piliqi, proposer la liaison plutôt que de recréer ses données. | P1 | On tape le numéro SIREN : Piliqi remplit seul le nom, l'adresse et l'activité de l'entreprise. |
| EF-M01-02 | Paramétrer le régime des bénéfices : IS ou IR ; BIC, BNC ou BA ; réel normal ou simplifié. | P1 | On indique comment l'entreprise est imposée sur ses bénéfices ; cela choisit les déclarations à faire. |
| EF-M01-03 | Paramétrer le régime de TVA : réel normal mensuel ou trimestriel, franchise en base, régime simplifié agricole. Seule exception : un exercice décalé ouvert en 2026 reste au régime simplifié jusqu'à sa clôture en 2027. | P1 | On indique comment et à quel rythme l'entreprise déclare sa TVA. |
| EF-M01-04 | Paramétrer l'exigibilité de la TVA (débits ou encaissements) et les options du dossier. | P1 | On précise quand la TVA est due : à la facture ou au paiement du client. |
| EF-M01-05 | Proposer la catégorie comptable (micro, petite, moyenne, grande) à partir du bilan, du chiffre d'affaires et de l'effectif ; modification motivée. | P2 | Piliqi dit si l'entreprise est micro, petite, moyenne ou grande ; cela change les comptes à publier. |
| EF-M01-06 | Créer les exercices : 12 mois par défaut, premier exercice de durée libre avec alerte au-delà de 12 mois. | P1 | On crée les années comptables, en général de 12 mois ; la première peut être plus longue. |
| EF-M01-07 | Appliquer un modèle de dossier du cabinet : plan comptable, journaux, règles d'affectation, modèles d'écritures, cycles de révision. | P1 | Le cabinet applique ses réglages habituels en un clic, au lieu de tout refaire. |
| EF-M01-08 | Affecter l'équipe : collaborateur, chef de mission, expert-comptable signataire. | P1 | On désigne qui travaille sur le dossier et qui signe. |
| EF-M01-09 | Décrire la mission (tenue, présentation, examen limité, social, juridique) et la relier à la lettre de mission (M17). | P1 | On note ce que le cabinet s'est engagé à faire pour ce client. |
| EF-M01-10 | Enregistrer les bénéficiaires effectifs, le niveau de vigilance LCB-FT et la date de la prochaine revue. | P2 | Obligation anti-blanchiment : savoir qui contrôle vraiment l'entreprise et à quel point la surveiller. |
| EF-M01-11 | Déclarer les comptes bancaires : IBAN, journal, compte 512, mode de récupération des relevés. | P1 | On déclare les comptes bancaires de l'entreprise pour recevoir ses relevés. |
| EF-M01-12 | Historiser chaque paramètre fiscal avec sa date d'effet, pour appliquer le bon régime à chaque période. | P1 | Si un régime change en cours de route, Piliqi applique le bon à chaque date. |
| EF-M01-13 | Archiver un dossier en fin de mission, après export complet (section 32). | P2 | Quand la mission s'arrête, le dossier est exporté puis rangé. |
| EF-M01-14 | Assistant « Nouveau client » : type (société à l'IS, commerce avec caisse, entreprise individuelle au réel BIC, profession libérale BNC, SCI à l'impôt sur le revenu, location meublée non professionnelle, association, ces trois derniers après le premier Piliqi, Q18.6 de l'étude de la partie 18, option recommandée, 13/12/2026), origine (création, reprise d'un autre cabinet, société déjà dans Piliqi) et missions. Piliqi en déduit le plan comptable, les journaux, la catégorie fiscale, la déclaration annuelle et le régime de TVA (RG-M01-03), montrés dans un aperçu avant la création. | P1 | On choisit le type de client : Piliqi prépare tout le dossier et montre ce qu'il va créer. |
| EF-M01-15 | Mise en place en étapes avant la première saisie : vigilance LCB-FT, lettre de mission signée des deux côtés, lettre au confrère en cas de reprise, reprise de la comptabilité (import du FEC de l'ancien logiciel, comptabilité déjà dans Piliqi, ou bilan d'ouverture), mandats (EDI, espace professionnel, prélèvement SEPA, net-entreprises), invitation dans Piliqi, banque. Le dossier reste « en mise en place » tant qu'une étape manque, et chaque étape restante devient une tâche de l'équipe. | P1 | Une liste d'étapes guide l'arrivée du client ; rien n'est oublié. |
| EF-M01-16 | Échéancier de la première année créé avec le dossier, selon le type, la date de création et le régime : CA3, DSN, acomptes et solde d'IS, CFE (déclaration 1447-C-SD l'année de la création), liasse, 2042-C-PRO, approbation des comptes. Premier exercice long proposé pour une création en cours d'année (EF-M01-06). | P1 | Dès la création, le cabinet voit toutes les dates à tenir pour ce client. |
| EF-M01-17 | Honoraires proposés selon le type de client, les missions, le nombre de bulletins de paie et le rythme de la TVA ; repris dans la lettre de mission (M17), modifiables avant l'envoi. | P2 | Piliqi propose un prix ; le cabinet l'ajuste avant de l'envoyer. |
| EF-M01-18 | Fiche du dossier sur une page : identité, fiscalité, mission et équipe, social, espace Piliqi, dossier permanent, prochaines obligations. La même fiche côté société, sans le budget du cabinet. | P1 | Tout le client sur une seule page, que la société voit aussi. |

### Règles de gestion

- RG-M01-01 : SIREN de 9 chiffres avec clé de Luhn valide, unique dans le cabinet.
- RG-M01-02 : au plus deux exercices ouverts en même temps (N et N+1).
- RG-M01-03 : rythme de la CA3 à partir de 2027 : trimestrielle si le chiffre d'affaires (acquisitions taxables comprises) ne dépasse pas 1 000 000 € l'année précédente et 1 100 000 € l'année en cours ; mensuelle sinon, ou sur option.
- RG-M01-04 : dossier repris du régime simplifié. Exercice civil : première CA3 en janvier ou au 1er trimestre 2027. Exercice décalé : CA3 à partir du mois ou du trimestre qui suit la clôture de l'exercice 2026/2027.
- RG-M01-05 : dépassement des seuils en cours d'année : passage d'office à la CA3 mensuelle.
- RG-M01-06 : un changement de régime crée un paramètre daté ; il ne réécrit jamais les périodes passées.

Recette : scénario R21 (section 33).

## 6. M02 · Plan comptable, tiers et journaux

Le plan de comptes suit le PCG en vigueur au 1er janvier 2027, mis à jour à chaque version publiée par l'ANC, et une écriture passe par trois états : brouillard, validée, période clôturée. Une fois validée, elle ne change plus.

&#91;embedded content: Cycle de vie d'une écriture · 4 états, 1 correction\]

Une erreur sur une écriture validée se corrige toujours par une contre-passation suivie d'une nouvelle saisie, jamais par une modification.

### Écrans

- E-M02-01 Plan comptable : arborescence par classe, recherche, comptes inactifs.
- E-M02-02 Fiche tiers : identité, coordonnées bancaires, conditions de règlement, comptes par défaut, historique.
- E-M02-03 Journaux et périodes : grille journaux × mois avec le statut de chaque case, actions de validation et de clôture.

### Exigences

| ID | Exigence | Priorité | En clair |
| --- | --- | --- | --- |
| EF-M02-01 | Livrer le plan de comptes du PCG en vigueur (intitulés officiels), un plan standard par cabinet et un plan par dossier. | P1 | Piliqi fournit la liste officielle des comptes, que le cabinet peut compléter. |
| EF-M02-02 | Pour les exercices ouverts depuis le 01/01/2025, refuser les comptes supprimés par le règlement ANC 2022-06 (79, 675, 775) et proposer le compte de remplacement (657, 757, 649, 708, 7587). | P1 | Les comptes supprimés par la réforme du PCG sont refusés ; Piliqi propose le bon compte. |
| EF-M02-03 | Créer les tiers sous un collectif (401, 404, 411…) avec SIREN, numéro de TVA, IBAN, conditions de règlement, compte et TVA par défaut, identifiant de facturation électronique. | P1 | On crée les clients et fournisseurs avec leurs informations utiles (SIREN, TVA, IBAN…). |
| EF-M02-04 | Paramétrer les journaux (code, libellé, type, contrepartie). Jeu par défaut : AN, HA, VT, BQ1, CA, OD, PA, EXT, SIT. | P1 | On crée les journaux, c'est-à-dire un registre par type d'opération : achats, ventes, banque… |
| EF-M02-05 | Valider à l'unité ou par lot (journal, période). La validation attribue le numéro définitif et la date de validation. | P1 | Valider une écriture la rend définitive et lui donne son numéro. |
| EF-M02-06 | Numéroter sans trou ni doublon, par journal et par exercice. | P1 | Les écritures sont numérotées à la suite, sans trou ni doublon, comme l'exige la loi. |
| EF-M02-07 | Contre-passer une écriture validée : écriture inverse en brouillard, liée à l'originale, datée dans une période ouverte. | P1 | Pour corriger une écriture validée, on passe l'écriture inverse, liée à l'originale. |
| EF-M02-08 | Clôturer une période (le mois par défaut), par journal ou pour tous ; rappel si elle n'est pas clôturée avant la fin de la période suivante. | P1 | On ferme chaque mois ; Piliqi rappelle si on oublie. |
| EF-M02-09 | Enregistrer une opération datée d'une période clôturée au premier jour de la période ouverte, avec sa date de survenance. | P1 | Une pièce arrivée en retard s'enregistre dans le mois encore ouvert, avec sa vraie date. |
| EF-M02-10 | Mois figé au plus tard le dernier jour du mois suivant, jamais rouvert ; un verrou de travail, que le cabinet pose et lève avant ce jour, n'est jamais une clôture (C16.7 de l'étude de la partie 16, 13/12/2026 ; PCG, art. 1031-4). | P2 | Aucune clôture provisoire qui se rouvre : un mois figé ne se rouvre jamais ; une opération tardive s'enregistre au premier jour du premier mois ouvert, avec sa date de survenance. |
| EF-M02-11 | Éditer le journal centralisateur mensuel. | P1 | Récapitulatif mensuel des totaux de chaque journal. |

### Règles de gestion

- RG-M02-01 : aucune modification ni suppression d'une écriture validée, par aucun rôle, ni par l'équipe Piliqi.
- RG-M02-02 : une période ne se clôture que si toutes ses écritures sont validées.
- RG-M02-03 : clôturer une période d'un journal clôture aussi ses périodes antérieures.
- RG-M02-04 : la date de validation alimente le champ ValidDate du FEC.

Recette : scénarios R22 et R23.

## 7. M03 · Collecte et pré-comptabilisation

Chaque pièce entre par une file unique, reçoit une proposition d'écriture et n'entre en comptabilité qu'après validation par un membre du cabinet.

### Écrans

- E-M03-01 Pièces à traiter : file par dossier avec source, montant, score de confiance et statut.
- E-M03-02 Traitement d'une pièce : la pièce à gauche avec les zones lues, la proposition d'écriture à droite.
- E-M03-03 Pièces manquantes : paiements sans justificatif et relances envoyées.

### Exigences

| ID | Exigence | Priorité | En clair |
| --- | --- | --- | --- |
| EF-M03-01 | Recevoir les pièces depuis l'espace société lié (synchronisation automatique), l'application mobile de Piliqi (photo), le glisser-déposer, une adresse e-mail propre à chaque dossier et des connecteurs. | P1 | Le client envoie ses factures comme il veut : photo, glisser-déposer, e-mail ou connexion. |
| EF-M03-02 | Recevoir les factures électroniques d'une ou plusieurs plateformes agréées, aux formats UBL, CII et Factur-X, sans OCR. | P1 | Les factures électroniques arrivent déjà lues : pas besoin de les scanner. |
| EF-M03-03 | Lire par OCR les PDF et les photos : fournisseur, numéro, dates, HT, TVA par taux, TTC, échéance, IBAN, avec un score de confiance par champ. | P1 | Piliqi lit seul les factures papier ou PDF et dit à quel point il est sûr de chaque montant. |
| EF-M03-04 | Proposer l'écriture : journal, tiers, compte, TVA, échéance, et dire pourquoi (« utilisé sur les 14 dernières factures de ce fournisseur »). | P1 | Piliqi propose l'écriture comptable et explique pourquoi. |
| EF-M03-05 | Apprendre par tiers et par dossier ; partage optionnel des règles entre dossiers du cabinet. | P2 | Piliqi apprend des corrections : la fois suivante, sa proposition est meilleure. |
| EF-M03-06 | Détecter les doublons : même tiers et même numéro de facture, ou même montant à trois jours près. | P1 | Piliqi repère une facture envoyée deux fois. |
| EF-M03-07 | Repérer les paiements bancaires sans pièce et relancer le client selon une fréquence paramétrable. | P2 | Piliqi repère un paiement sans facture et la réclame au client. |
| EF-M03-08 | Valider par lot les propositions au-dessus d'un seuil de confiance paramétrable (exemple : 95 %). | P2 | Les propositions très sûres se valident d'un coup, pour gagner du temps. |
| EF-M03-09 | Poser une question à la société depuis une pièce ; elle la reçoit dans son espace Piliqi (M18). | P1 | Le collaborateur pose une question au client directement sur la pièce. |
| EF-M03-10 | Classer en GED les documents sans écriture : contrats, statuts, procès-verbaux. | P2 | Les documents qui ne sont pas des factures (contrats, statuts) sont rangés au bon endroit. |
| EF-M03-11 | Recevoir automatiquement les factures de vente et d'achat créées ou reçues dans l'espace société lié. | P1 | Les factures de vente du client arrivent seules depuis son outil de facturation. |

### Règles de gestion

- RG-M03-01 : le fichier d'origine est conservé sans modification, avec son empreinte SHA-256 et sa date de réception.
- RG-M03-02 : les totaux HT, TVA et TTC d'une facture électronique ne se modifient pas ; seule la ventilation par compte peut changer.
- RG-M03-03 : sous le seuil de confiance, la validation se fait pièce par pièce.
- RG-M03-04 : une pièce comptabilisée reste liée à ses écritures et s'ouvre depuis chacune d'elles.

## 8. M04 · Saisie des écritures

Un collaborateur entraîné doit saisir une facture de trois lignes au clavier seul en moins de 20 secondes, sans jamais pouvoir valider une écriture déséquilibrée.

### Écrans

- E-M04-01 Saisie au kilomètre : grille par journal et par mois (jour, pièce, compte, tiers, libellé, débit, crédit, TVA, échéance), totaux et écart en pied.
- E-M04-02 Saisie guidée : formulaire par pièce (tiers, date, TTC, taux) avec ventilation calculée.
- E-M04-03 Modèles et abonnements : liste, échéancier, écritures générées.
- E-M04-04 Import : choix du fichier, correspondance des colonnes, rapport d'anomalies.

### Exigences

| ID | Exigence | Priorité | En clair |
| --- | --- | --- | --- |
| EF-M04-01 | Saisie au kilomètre par journal et par mois, entièrement au clavier. | P1 | Saisie rapide ligne après ligne, sans toucher la souris. |
| EF-M04-02 | Saisie guidée par pièce : tiers, TTC et taux suffisent ; ventilation HT, TVA et TTC automatique, plusieurs taux possibles. | P1 | On tape le fournisseur, le total et le taux : Piliqi calcule le reste. |
| EF-M04-03 | Contrepartie automatique selon le journal et ligne d'équilibre proposée. | P1 | Piliqi ajoute la ligne qui équilibre l'écriture. |
| EF-M04-04 | Recherche de compte par numéro partiel ou par libellé ; création de compte à la volée selon les droits. | P1 | On trouve un compte en tapant une partie de son numéro ou de son nom. |
| EF-M04-05 | Calcul de la TVA depuis le code TVA du compte ou du tiers ; taux de métropole livrés (20 %, 10 %, 5,5 %, 2,1 %), autres taux paramétrables. | P1 | Piliqi calcule la TVA selon le compte ou le fournisseur. |
| EF-M04-06 | Autoliquidation (acquisitions intracommunautaires, sous-traitance du bâtiment) : TVA due et déductible générées ensemble. | P2 | Cas où c'est l'acheteur qui déclare la TVA : Piliqi crée les deux lignes ensemble. |
| EF-M04-07 | Modèles d'écritures et abonnements (loyer, échéancier d'emprunt importé, crédit-bail) générés en brouillard chaque mois. | P2 | Les écritures qui reviennent chaque mois (loyer, emprunt) se préparent seules. |
| EF-M04-08 | Pièce affichée à côté de la grille ; pièce obligatoire sur les journaux d'achats et de ventes (paramétrable). | P1 | La facture s'affiche à côté de la saisie ; elle est obligatoire pour les achats et les ventes. |
| EF-M04-09 | Écritures de situation dans un journal dédié, extournées automatiquement à la date choisie. | P2 | Écritures provisoires pour un point en cours d'année, annulées seules ensuite. |
| EF-M04-10 | Import d'écritures : CSV paramétrable, FEC, formats d'échange courants ; contrôles avant intégration ; rapport d'import. | P1 | On importe des écritures venant d'un autre logiciel, contrôlées avant d'entrer. |
| EF-M04-11 | Devises : montant en devise, code ISO 4217, cours, conversion en euros. | P2 | Opérations en monnaie étrangère converties en euros. |
| EF-M04-12 | Analytique : axes, sections, ventilation par ligne, obligatoire sur certains comptes. | P3 | Répartition par activité ou par chantier, pour voir ce que chacun rapporte. |
| EF-M04-13 | Panneau latéral : solde et dernières écritures du compte en cours de saisie. | P2 | Pendant la saisie, on voit le solde et les dernières écritures du compte. |

### Règles de gestion

- RG-M04-01 : une écriture déséquilibrée peut rester en brouillard, signalée en rouge, mais ne peut pas être validée.
- RG-M04-02 : sur une ligne, débit et crédit sont exclusifs, positifs, et jamais tous deux à zéro.
- RG-M04-03 : la date doit appartenir à l'exercice et à une période ouverte ; sinon, application de EF-M02-09.
- RG-M04-04 : un compte collectif (401, 411…) exige un compte auxiliaire.
- RG-M04-05 : alerte si la TVA d'une ligne s'écarte de base × taux de plus d'un centime.
- RG-M04-06 : un journal de banque exige une ligne sur le compte 512 qui lui est associé.
- RG-M04-07 : alerte doublon sur même tiers et même référence de pièce.

Recette : scénario R08.

## 9. M05 · Banque : flux, affectation, rapprochement

Chaque opération bancaire finit dans l'un de trois états : comptabilisée, rapprochée d'une écriture existante, ou en attente au compte 471 avec une question au client. Aucune ne reste sans statut.

### Écrans

- E-M05-01 Flux bancaire : opérations du relevé avec affectation proposée et statut (rapprochée, proposée, en attente).
- E-M05-02 Règles d'affectation : liste, conditions, actions, test sur l'historique.
- E-M05-03 État de rapprochement à date, éditable en PDF.

### Exigences

| ID | Exigence | Priorité | En clair |
| --- | --- | --- | --- |
| EF-M05-01 | Les relevés entrent par l'import d'un fichier (EF-M05-02 ; `comptabilite.md`, « Banque ») ; un canal automatique (EBICS, API bancaire DSP2 par un agrégateur agréé, ou plateforme d'échanges bancaires de la profession) attend l'accord de l'éditeur (Q23.6 de l'étude de la partie 23, ouverte ; C23.7, 13/12/2026). Pour un dossier lié, Piliqi lit la banque de l'espace société, sous le partage « banque en lecture seule ». | P1 | Les relevés bancaires s'importent en un fichier ; leur arrivée automatique attend l'accord de l'éditeur. |
| EF-M05-02 | Importer des relevés : CFONB 120, CAMT.053, OFX, CSV paramétrable ; contrôler les soldes et les doublons. | P1 | On peut aussi importer un fichier de relevé fourni par la banque. |
| EF-M05-03 | Règles d'affectation par dossier et par cabinet : conditions (libellé, montant, tiers, récurrence) et actions (compte, tiers, TVA, libellé), avec priorités. | P1 | Des règles du type « libellé URSSAF → compte 431 » classent les opérations toutes seules. |
| EF-M05-04 | Tester une règle sur l'historique avant de l'activer. | P2 | On essaie une règle sur le passé avant de l'activer. |
| EF-M05-05 | Proposer une règle après trois affectations identiques d'un même libellé. | P2 | Piliqi propose une règle quand il voit trois fois le même classement. |
| EF-M05-06 | Rapprocher une opération d'une facture ouverte (montant, référence, tiers) et lettrer en même temps. | P1 | Un paiement reçu est relié à la bonne facture du client. |
| EF-M05-07 | Opération inconnue : compte 471, question préremplie envoyée dans l'espace société, relance, affectation à la réponse. | P1 | Opération inconnue : elle attend dans un compte d'attente et le client reçoit une question. |
| EF-M05-08 | Ventiler une opération sur plusieurs comptes, par exemple capital et intérêts d'une échéance d'emprunt. | P2 | Une opération se répartit sur plusieurs comptes, par exemple capital et intérêts d'un prêt. |
| EF-M05-09 | Pointer les écritures du 512 avec le relevé et produire l'état de rapprochement. | P1 | On vérifie que la banque dans la comptabilité correspond au relevé réel. |
| EF-M05-10 | Contrôle de fin de mois : écart de rapprochement nul ou justifié. | P1 | Chaque fin de mois, tout écart avec la banque doit être nul ou expliqué. |
| EF-M05-11 | Plusieurs comptes et banques par dossier, cartes à débit différé. | P2 | Une entreprise peut avoir plusieurs banques, comptes et cartes. |

### Règles de gestion

- RG-M05-01 : état de rapprochement = solde du relevé ± opérations comptabilisées pas encore passées en banque, comparé au solde du 512 ± opérations bancaires pas encore comptabilisées ; l'écart s'affiche.
- RG-M05-02 : une opération bancaire se rattache à une seule écriture.
- RG-M05-03 : le compte 471 doit être soldé avant la clôture d'exercice (contrôle bloquant de M12).
- RG-M05-04 : Piliqi ne stocke jamais les identifiants bancaires de la société ; si un agrégateur est accepté (Q23.6 de l'étude de la partie 23, ouverte), le consentement DSP2 reste chez lui.

Recette : scénarios R10 et R11.

## 10. M06 · Lettrage, comptes de tiers, balance âgée

Piliqi lettre seul les cas sûrs (même montant, même référence) et laisse le collaborateur trancher les autres ; le lettrage est exporté dans le FEC.

### Écrans

- E-M06-01 Compte de tiers : lignes, lettres, échéances, solde ; sélection pour lettrer ou délettrer.
- E-M06-02 Lettrage automatique : propositions par lot, à accepter ou refuser.
- E-M06-03 Balance âgée clients et fournisseurs.

### Exigences

| ID | Exigence | Priorité | En clair |
| --- | --- | --- | --- |
| EF-M06-01 | Lettrage manuel par sélection de lignes, avec un code alphabétique par compte (A, B… puis AA). | P1 | On relie à la main une facture et son paiement par une même lettre. |
| EF-M06-02 | Lettrage automatique : montant et référence, montant et tiers, ou plusieurs factures pour un règlement, dans une limite paramétrable. | P1 | Piliqi relie seul factures et paiements quand ils correspondent. |
| EF-M06-03 | Lettrage partiel (acompte, règlement partiel), affiché en minuscule, avec le reste dû. | P1 | Paiement partiel : la facture reste ouverte pour ce qui reste dû. |
| EF-M06-04 | Lettrage approché : un écart sous un seuil paramétrable (exemple : 1 €) est soldé sur un compte d'écart paramétrable. | P2 | Un petit écart de quelques centimes est soldé automatiquement. |
| EF-M06-05 | Délettrage par code ou par ligne, tracé. | P1 | On peut défaire un lettrage ; c'est tracé. |
| EF-M06-06 | Lettrage sur des comptes généraux lettrables (471, 467…). | P2 | Même principe sur certains comptes internes, comme le compte d'attente. |
| EF-M06-07 | Balance âgée par tranches paramétrables : non échu, 0 à 30, 31 à 60, 61 à 90, plus de 90 jours. | P1 | Liste des sommes dues par les clients, classées par retard. |
| EF-M06-08 | Signaler les tiers à solde anormal : fournisseur débiteur, client créditeur. | P1 | Alerte sur les situations anormales, par exemple un fournisseur qui doit de l'argent. |
| EF-M06-09 | Relances clients depuis des modèles, envoyées par e-mail ou dans l'espace société. | P3 | Lettres de relance des clients en retard, envoyées depuis Piliqi. |
| EF-M06-10 | Exporter le code et la date de lettrage dans les champs EcritureLet et DateLet du FEC. | P1 | Le lettrage figure aussi dans le fichier remis au fisc (FEC). |

### Règles de gestion

- RG-M06-01 : un lettrage total exige des débits égaux aux crédits sur les lignes lettrées.
- RG-M06-02 : lettrer ne modifie pas le contenu comptable d'une écriture validée ; c'est une donnée de suivi, historisée.
- RG-M06-03 : on peut lettrer des lignes d'un exercice clos avec des lignes de l'exercice suivant.

Recette : scénarios R12 et R13.

## 11. M07 · Consultations et éditions

Toutes les éditions partent des mêmes données et se recoupent au centime : les totaux de la balance égalent ceux du grand livre et des journaux.

### Écrans

- E-M07-01 Consultation de compte : filtres, solde progressif, zoom de la ligne vers l'écriture puis vers la pièce.
- E-M07-02 Éditions : journal, journal centralisateur, grand livre, balance, avec choix de période et de format.
- E-M07-03 Recherche d'écritures dans le dossier : montant, libellé, pièce, tiers.

### Exigences

| ID | Exigence | Priorité | En clair |
| --- | --- | --- | --- |
| EF-M07-01 | Consultation interactive d'un compte : filtres (période, montant, libellé, lettrage), solde progressif. | P1 | On consulte un compte avec des filtres et son solde au fil des opérations. |
| EF-M07-02 | Journal par journal, journal centralisateur (totaux par journal et par mois), journal général. | P1 | Impression des journaux et de leur récapitulatif mensuel. |
| EF-M07-03 | Grand livre général et grands livres auxiliaires, avec solde progressif. | P1 | Le grand livre : toutes les opérations rangées compte par compte. |
| EF-M07-04 | Balance générale à six colonnes (soldes d'ouverture, mouvements et soldes de clôture, au débit et au crédit), balance auxiliaire, balance comparative N/N-1, balance à une date. | P1 | La balance : la liste de tous les comptes avec leurs totaux et leurs soldes. |
| EF-M07-05 | Navigation de la balance au grand livre, à l'écriture, puis à la pièce. | P1 | D'un clic, on descend du total au détail, jusqu'à la facture. |
| EF-M07-06 | Exports PDF identifiés (dossier, exercice, date d'édition), paginés ; exports Excel et CSV. | P1 | Les impressions portent le nom du dossier, la date et des numéros de page. |
| EF-M07-07 | Éditions limitées aux écritures validées, ou brouillard compris avec la mention « provisoire » sur chaque page. | P1 | Une impression qui contient des écritures non définitives est marquée « provisoire ». |
| EF-M07-08 | Recherche globale d'écritures dans le dossier. | P1 | Recherche d'une écriture dans tout le dossier. |

### Règles de gestion

- RG-M07-01 : la somme des soldes débiteurs égale celle des soldes créditeurs. Sinon, incident bloquant et alerte à l'éditeur.
- RG-M07-02 : le livre-journal et le grand livre légaux ne contiennent que des écritures validées, avec une numérotation et une pagination continues.
- RG-M07-03 : sur chaque ligne de balance, solde d'ouverture + mouvements = solde de clôture.

Recette : scénarios R01, R02 et R10.

## 12. M08 · TVA et déclarations courantes

Chaque déclaration se calcule depuis les comptes, garde le lien entre chaque case et ses comptes, génère son écriture et part par EDI avec suivi des accusés, hors les relevés d'acompte et de solde de l'impôt sur les sociétés, déposés et payés hors de Piliqi, puis notés (C17.2 de l'étude de la partie 17, 13/12/2026).

### Écrans

- E-M08-01 Déclaration de TVA : formulaire, origine de chaque case, contrôles, écriture de liquidation, statut EDI.
- E-M08-02 Acomptes et solde d'IS : calcul, échéancier, paiement fait hors de Piliqi et noté.
- E-M08-03 Échéancier fiscal du dossier.

### Exigences

| ID | Exigence | Priorité | En clair |
| --- | --- | --- | --- |
| EF-M08-01 | CA3 (3310-CA3) mensuelle ou trimestrielle : calcul des cases depuis les comptes et codes TVA (A1, 08, 09, 9B, 16, 19, 20, 22, 23, 25 à 28, 32), annexe 3310-A. | P1 | Déclaration de TVA du mois ou du trimestre, remplie depuis la comptabilité. |
| EF-M08-02 | TVA sur les encaissements : base calculée depuis les règlements lettrés des prestations, ventilée par taux. | P1 | Pour les prestations, la TVA est due quand le client paie : Piliqi la calcule ainsi. |
| EF-M08-03 | Transition en 2027 : dernière CA12 (3517-S), celle de l'exercice 2026, à déposer avant le 04/05/2027 ; elle solde les acomptes versés en 2026. Exercice décalé : dernière CA12 dans les trois mois qui suivent la clôture de l'exercice 2026/2027. Régime simplifié agricole maintenu. Acomptes de 2027 : aucun en décembre ; en juillet, seulement pour un exercice clos de juillet à novembre 2027, si la TVA de l'exercice précédent dépasse 1 000 €. | P1 | La dernière déclaration annuelle de TVA, celle de 2026, se dépose en 2027 ; ensuite elle disparaît, sauf pour les agriculteurs. |
| EF-M08-04 | Dès janvier 2027, CA3 pour tous les dossiers soumis à la TVA, hors régime agricole, trimestrielle ou mensuelle selon RG-M01-03 à RG-M01-05. | P1 | Depuis 2027, tous ces dossiers déclarent leur TVA chaque trimestre ou chaque mois. |
| EF-M08-05 | Écriture de liquidation : 44571 au débit, 44566 au crédit, solde en 44551 (à décaisser) ou en 44567 (crédit à reporter). | P1 | Écriture qui solde la TVA du mois et fait apparaître le montant à payer. |
| EF-M08-06 | Contrôles avant envoi : TVA collectée et chiffre d'affaires, TVA déductible et achats, variation anormale, crédit reporté égal à la ligne 27 précédente. | P1 | Contrôles de cohérence avant d'envoyer la déclaration. |
| EF-M08-07 | Télétransmission EDI-TVA de la CA3 et de son télérèglement par le partenaire EDI de Piliqi, après l'accord du propriétaire du client ; accusés déposé, accepté, rejeté ; un à trois comptes de paiement des impôts de la société, choisis dans l'accord, dont le cabinet ne lit que les quatre derniers chiffres (D2 de l'étude de la partie 17, 13/12/2026 ; CGI, art. 1695 quater). | P1 | Envoi en ligne de la déclaration et du paiement, avec suivi des accusés. |
| EF-M08-08 | Acomptes d'IS (2571) au 15 mars, 15 juin, 15 septembre, 15 décembre ; solde (2572) le 15 du 4e mois après la clôture, date lue au calendrier fiscal publié ; relevés calculés par le cabinet, déposés et payés hors de Piliqi, puis notés, la note marquant l'échéance « faite » (C17.2 de l'étude de la partie 17, 13/12/2026 ; CGI, art. 1668). | P1 | Acomptes et solde de l'impôt sur les sociétés, aux dates fixées, payés hors de Piliqi puis notés. |
| EF-M08-09 | Échéancier fiscal par dossier, repris dans le portefeuille (M17). | P1 | Calendrier des déclarations du dossier. |
| EF-M08-10 | CVAE : 1330-CVAE avec la liasse, acomptes et liquidation (1329), selon le taux de l'année. | P2 | Cotisation sur la valeur ajoutée des entreprises (CVAE), pour celles qui y sont soumises. |
| EF-M08-11 | DAS2 : honoraires par bénéficiaire depuis les comptes concernés, export au format de dépôt. | P2 | Déclaration des honoraires versés à des tiers (avocats, consultants…). |
| EF-M08-12 | E-reporting : suivi des données transmises par la plateforme agréée et rapprochement avec la CA3, dès le 01/09/2027 pour les PME. | P2 | À partir de 2027, suivi des données que la plateforme transmet au fisc. |
| EF-M08-13 | CFE : saisie de l'avis, acompte au 15 juin si la CFE de l'année précédente atteint 3 000 €, solde au 15 décembre, écriture. | P3 | Cotisation foncière des entreprises (CFE), un impôt local : acompte, solde et écriture. |
| EF-M08-14 | Demande de remboursement de crédit de TVA (3519). | P3 | Demande de remboursement quand l'État doit de la TVA à l'entreprise. |
| EF-M08-15 | Régime de la marge des biens d'occasion (CIBS, art. L. 252-2 à L. 252-14 depuis le 01/01/2027, ancien art. 297 A du CGI), pour les biens achetés à des particuliers ou à des vendeurs qui ne facturent pas la TVA : par défaut, marge calculée objet par objet depuis le registre tenu dans Piliqi (prix de vente moins prix d'achat facturé) ; TVA = marge TTC × 20/120 ; une marge négative ne se compense pas. Globalisation facultative par période de déclaration (art. L. 252-14) : un excédent d'achats se reporte, sans remboursement. Option pour le régime général, opération par opération (art. L. 252-8). TVA d'achat non déductible ; factures sans TVA apparente, avec la mention « Régime particulier – Biens d'occasion » (art. 242 nonies A de l'annexe II du CGI). Sur la CA3, la marge hors taxe va en ligne A1 et dans la base de la ligne 08, le reste du prix en ligne E2. | P1 | Sur un téléphone d'occasion, la TVA porte sur ce que gagne l'établissement, pas sur tout le prix de vente. |
| EF-M08-16 | Ventes pour le compte d'un tiers. Recharges vendues au nom et pour le compte de l'opérateur : hors chiffre d'affaires et hors base de TVA de l'établissement (débours) si un mandat écrit préalable le prévoit, si l'établissement vend au nom de l'opérateur, passe les sommes en compte de tiers (467) et lui rend un compte exact ; seule la commission est taxée. Revendues au nom de l'établissement, elles sont taxées sur leur prix de vente et la TVA d'achat se déduit. Dépôt-vente au nom du déposant : TVA sur la seule commission, la somme due au déposant étant suivie dépôt par dépôt dans un registre. Dépôt-vente au nom de l'établissement : régime de la marge, la marge étant le prix facturé moins la somme nette reversée au déposant. | P1 | Quand l'établissement vend pour un autre, il ne paie la TVA que sur ce qu'il gagne. |
| EF-M08-17 | Départements d'outre-mer : en Guadeloupe, en Martinique et à La Réunion, taux normal de 8,5 % et taux réduit de 2,1 % (CIBS, art. L. 213-151, ancien art. 296 du CGI ; lignes 10 et 11 de la CA3), taux particuliers de 1,75 % et 1,05 % (lignes T1 et T2) ; pas de TVA en Guyane ni à Mayotte. Pour la TVA, les DOM sont traités comme des pays tiers : un envoi de métropole vers un DOM est une exportation exonérée (ligne E1), avec preuve de sortie conservée, et son arrivée dans le DOM une importation (ligne A4). Un même dossier peut réunir des établissements de métropole et d'outre-mer sur une seule CA3, déposée en un lieu unique (choix irrévocable). | P2 | Un établissement en Martinique applique ses propres taux de TVA, plus bas. |
| EF-M08-18 | Ventes à distance à des particuliers d'autres pays de l'Union : TVA française tant que ces ventes, avec les services électroniques, ne dépassent pas 10 000 € HT par an pour l'ensemble des pays ; au-delà, ou sur option, TVA du pays de l'acheteur, et montant porté en ligne E3 de la CA3. Le guichet unique (OSS) est facultatif et évite de s'immatriculer dans chaque pays : déclaration et paiement chaque trimestre, avant le 30 avril, le 31 juillet, le 31 octobre et le 31 janvier, même sans vente (déclaration « néant »). Le seuil est suivi en continu, avec une alerte avant son dépassement. | P2 | Qui vend en ligne à des particuliers d'autres pays de l'Union leur facture la TVA de leur pays. |
| EF-M08-19 | Crédit de TVA de départ, pour un dossier repris ou déjà tenu dans Piliqi : le montant saisi par la société est comparé à la ligne 27 de la dernière déclaration déposée ; le cabinet le confirme, ou le corrige avec un motif visible par la société ; le montant retenu est reporté en ligne 22 de la déclaration suivante. | P1 | Le crédit de TVA que la société avait en arrivant est vérifié une fois, puis déduit. |
| EF-M08-20 | TVA estimée à date : pendant la période, la TVA due est estimée depuis les ventes et les charges déjà saisies ; une fois la déclaration déposée, le montant déclaré la remplace ; le même chiffre dans l'espace société et dans l'espace cabinet. | P2 | La société voit au fil du mois ce qu'elle devra payer de TVA. |
| EF-M08-21 | Droits à déduction appliqués dès la saisie d'une charge et expliqués à la société : TVA non récupérable sur le logement fourni gratuitement aux dirigeants ou au personnel, nuits d'hôtel comprises (sauf personnel de gardiennage ou de sécurité logé sur place) ; sur les véhicules conçus pour transporter des personnes ou à usage mixte, leurs pièces, leur location et leur entretien ; sur les cadeaux de plus de 73 € TTC par objet, par an et par bénéficiaire (art. 206, IV de l'annexe II et art. 28-00 A de l'annexe IV du CGI). Gazole, essence et superéthanol E85 de ces véhicules : récupérables à 80 % ; GPL : 50 %. Une page d'aide d'impots.gouv.fr indique encore 65 € pour les cadeaux : Piliqi suit le texte en vigueur. | P1 | Piliqi sait quelle TVA se déduit sur chaque dépense, et le dit à la société. |

### Règles de gestion

- RG-M08-01 : montants déclarés arrondis à l'euro ; l'écart d'arrondi va sur un compte paramétrable.
- RG-M08-02 : une déclaration transmise est figée ; une correction crée une déclaration rectificative tracée.
- RG-M08-03 : la date limite de la CA3 est un paramètre du dossier, entre le 15 et le 24 du mois suivant selon l'entreprise.
- RG-M08-04 : une écriture postérieure à la déclaration sur la période déclarée déclenche une alerte.

Recette : scénarios R09 et R21.

## 13. M09 · Immobilisations et amortissements

Le fichier des immobilisations calcule les plans d'amortissement, génère les dotations et les sorties, et remplit les tableaux 2054, 2055 et 2033-C de la liasse.

### Écrans

- E-M09-01 Fichier des immobilisations : liste par compte avec valeur, mode, dotation de l'exercice et valeur nette comptable (VNC).
- E-M09-02 Fiche immobilisation : données d'acquisition, plan d'amortissement année par année, sortie.
- E-M09-03 Génération des dotations : aperçu de l'écriture avant passage.

### Exigences

| ID | Exigence | Priorité | En clair |
| --- | --- | --- | --- |
| EF-M09-01 | Fiche : compte, libellé, fournisseur, pièce, dates d'acquisition et de mise en service, valeur HT, quantité, localisation. | P1 | Fiche de chaque bien durable : machine, véhicule, ordinateur… |
| EF-M09-02 | Modes linéaire et dégressif (coefficients fiscaux en vigueur), prorata temporis au jour, durée en années et en mois. | P1 | Calcul de l'usure annuelle du bien (amortissement), au jour près. |
| EF-M09-03 | Créer une fiche depuis une écriture d'achat en classe 2 ; alerte pour un bien de moins de 500 € HT, qui peut aller en charges. | P1 | La fiche se crée depuis l'achat ; un petit achat peut aller directement en charge. |
| EF-M09-04 | Générer les dotations de l'exercice en une écriture d'OD (6811 au débit, 28 au crédit) ; recalcul si une fiche change avant la clôture. | P1 | L'usure de l'année est passée en une seule écriture. |
| EF-M09-05 | Cession ou mise au rebut : sortie en 657 (valeur comptable) et 757 (prix de cession) pour les exercices ouverts depuis le 01/01/2025 ; plus ou moins-value fiscale à court ou long terme. | P1 | Vente ou mise au rebut d'un bien : Piliqi calcule le gain ou la perte. |
| EF-M09-06 | Éditions : tableau des immobilisations, des amortissements, plan par bien, prévisions sur cinq ans. | P1 | Tableaux des biens et de leur usure, avec des prévisions. |
| EF-M09-07 | Alimenter les tableaux 2054, 2055 et 2033-C de la liasse (M14). | P1 | Ces chiffres remplissent seuls la déclaration fiscale annuelle. |
| EF-M09-08 | Importer un fichier d'immobilisations lors d'une reprise de dossier. | P1 | Import de la liste des biens quand on reprend un dossier. |
| EF-M09-09 | Amortissement dérogatoire (145, 6872, 7872) quand le plan fiscal diffère du plan comptable. | P2 | Cas où le fisc permet d'amortir plus vite que la comptabilité. |
| EF-M09-10 | Décomposition par composants. | P2 | Un bien peut être découpé en éléments qui s'usent à des rythmes différents. |
| EF-M09-11 | Véhicules de tourisme : part d'amortissement non déductible selon les plafonds en vigueur, reportée en réintégration (2058-A). | P2 | Voitures de tourisme : une partie de l'usure n'est pas déductible ; Piliqi la calcule. |
| EF-M09-12 | Dépréciations d'immobilisations et suivi des contrats de crédit-bail pour l'annexe. | P3 | Perte de valeur d'un bien et suivi des locations avec option d'achat (crédit-bail). |

### Règles de gestion

- RG-M09-01 : la somme des annuités égale la base amortissable ; la dernière annuité absorbe l'arrondi.
- RG-M09-02 : VNC = valeur brute − amortissements cumulés − dépréciations.
- RG-M09-03 : un bien totalement amorti reste à l'actif tant qu'il n'est pas sorti.
- RG-M09-04 : une fiche dont la dotation est passée en exercice clos ne se modifie plus pour cet exercice.

Recette : scénarios R14 et R15.

## 14. M10 · Travaux d'inventaire et extournes

L'assistant d'inventaire propose les écritures de fin d'exercice, les fait valider une à une et génère seul les extournes du premier jour de l'exercice suivant, pour qu'aucune ne soit oubliée.

### Écritures prises en charge

| Situation au 31/12 | Écriture | Comptes | Extourne au 01/01 |
| --- | --- | --- | --- |
| Charge de l'année, facture reçue après la clôture | Facture non parvenue (FNP), TTC | 6x + 44586 / 408 | Oui |
| Travail livré, facturé l'année suivante | Facture à établir (FAE), TTC | 418 / 70x + 44587 | Oui |
| Charge payée d'avance | Charge constatée d'avance (CCA), HT | 486 / 6x | Oui |
| Produit facturé d'avance | Produit constaté d'avance (PCA), HT | 70x / 487 | Oui |
| Congés payés acquis non pris | Dette et charges sociales | 6412 / 4282 ; 645 / 4382 | Oui, ou ajustement |
| Charges à payer et produits à recevoir divers | Personnel, organismes sociaux, État, divers | 4286, 4386, 4486, 4687 | Oui |
| Stocks | Annulation du stock initial, constatation du stock final | 603 / 31 ; 31 / 603 | Non |
| Créance douteuse | Reclassement puis dépréciation sur le HT | 416 / 411 ; 6817 / 491 | Non, reprise plus tard |
| Litige ou risque probable | Provision pour risque | 6815 / 151 | Non |
| Amortissements | Dotation de l'exercice (M09) | 6811 / 28 | Non |
| Impôt sur les sociétés | IS de l'exercice, calculé en dernier | 695 / 444 | Non |

### Exigences

| ID | Exigence | Priorité | En clair |
| --- | --- | --- | --- |
| EF-M10-01 | Détecter les FNP probables : contrats récurrents sans facture sur le dernier mois ; saisir une FNP depuis une pièce reçue après la clôture. | P1 | Repérer les factures de l'année pas encore reçues, pour les compter dans la bonne année. |
| EF-M10-02 | Calculer CCA et PCA au prorata des jours ou des mois (paramètre du dossier), depuis une pièce dont la période couvre deux exercices. | P1 | Une dépense qui couvre deux années est partagée entre les deux. |
| EF-M10-03 | Stocks : saisir ou importer l'inventaire et générer les deux écritures de variation. | P1 | Les stocks comptés en fin d'année sont enregistrés. |
| EF-M10-04 | Créances douteuses : proposer depuis la balance âgée, calculer la dépréciation sur le HT, reprendre l'année suivante (7817). | P1 | Un client qui risque de ne pas payer : on prévoit la perte. |
| EF-M10-05 | Calculer l'IS en dernier, depuis le résultat fiscal (M14). | P1 | L'impôt sur les sociétés est calculé à la toute fin, sur le résultat définitif. |
| EF-M10-06 | Générer les extournes au 01/01 de N+1 dans le journal EXT, liées à leur écriture d'origine. | P1 | Les écritures de fin d'année s'annulent seules au 1er janvier suivant. |
| EF-M10-07 | Tableau de suivi : type, objet, montant, pièce, statut (proposé, validé, à décider). | P1 | Tableau de suivi de tous les travaux de fin d'année. |
| EF-M10-08 | Congés payés et charges sociales depuis l'export du logiciel de paie. | P2 | Les congés payés dus aux salariés sont comptés en dette en fin d'année. |
| EF-M10-09 | Provisions pour risques avec justificatif joint. | P2 | Risque probable (un litige par exemple) : on met une somme de côté, avec justificatif. |

### Règles de gestion

- RG-M10-01 : FNP et FAE incluent la TVA ; CCA et PCA sont hors taxes.
- RG-M10-02 : dépréciations, provisions, amortissements et stocks ne s'extournent pas ; ils se reprennent ou varient.
- RG-M10-03 : une extourne reprend les mêmes montants, sens inversés, datée du premier jour de N+1.

Recette : scénarios R16 et R17.

## 15. M11 · Révision et supervision

La révision s'organise par cycles, avec une feuille maîtresse par cycle. Un cycle n'est terminé que lorsque chaque solde significatif est justifié et visé.

### Écrans

- E-M11-01 Tableau de bord du dossier : cycles avec avancement et statut, contrôles en anomalie, questions ouvertes.
- E-M11-02 Feuille maîtresse d'un cycle : comptes, soldes N et N-1, variation, justification, renvoi vers la feuille de travail.
- E-M11-03 Revue analytique : variations et ratios au-delà des seuils, commentaires.
- E-M11-04 Supervision : visas par niveau, notes au superviseur, points d'attention.

### Exigences

| ID | Exigence | Priorité | En clair |
| --- | --- | --- | --- |
| EF-M11-01 | Cycles paramétrables par le cabinet ; par défaut : trésorerie, achats et fournisseurs, ventes et clients, stocks, immobilisations, personnel, État, capitaux propres, provisions, autres débiteurs et créditeurs. | P1 | La vérification des comptes se découpe en grands thèmes : banque, achats, ventes, salaires… |
| EF-M11-02 | Feuille maîtresse par cycle : soldes N et N-1, variation en euros et en %, justification, référence de feuille de travail, statut par compte. | P1 | Pour chaque thème, une fiche résume les soldes, leur évolution et leur justification. |
| EF-M11-03 | Contrôles automatiques livrés et extensibles : tiers à solde inverse, 471 non soldé, caisse créditrice, 512 non rapproché, TVA déclarée et chiffre d'affaires, cotisations sur salaires, biens de moins de 500 € immobilisés, doublons, brouillard restant. | P1 | Piliqi lance seul des contrôles qui repèrent les anomalies courantes. |
| EF-M11-04 | Revue analytique : variations N/N-1 au-delà d'un seuil (en % et en euros), ratios (valeur ajoutée, charges de personnel, délais clients et fournisseurs), commentaire obligatoire au-delà du seuil. | P1 | Comparaison avec l'année précédente : toute grosse variation doit être expliquée. |
| EF-M11-05 | Feuilles de travail : pièces jointes, tableurs, notes, liens vers les écritures. | P1 | Les justificatifs des contrôles sont joints au dossier. |
| EF-M11-06 | Questions à la société et points en suspens, envoyés dans son espace Piliqi et reportés sur l'exercice suivant s'ils restent ouverts. | P1 | Questions au client et points en attente, suivis jusqu'à leur réponse. |
| EF-M11-07 | Visas à trois niveaux (collaborateur, chef de mission, expert-comptable), datés et commentés. | P1 | Chaque niveau (collaborateur, chef de mission, expert-comptable) valide le travail. |
| EF-M11-08 | Tableau de bord de révision par dossier et par portefeuille. | P1 | Avancement de la vérification, par dossier et pour toute l'équipe. |
| EF-M11-09 | Seuil de signification par dossier ; comptes sous le seuil en revue limitée. | P2 | On fixe un montant en dessous duquel les écarts sont négligeables. |
| EF-M11-10 | Contrôles complémentaires : compte courant d'associé débiteur, dividendes et procès-verbal, capital et Kbis, IS calculé et relevé de solde. | P2 | Contrôles en plus sur des points sensibles : compte de l'associé, dividendes, capital. |
| EF-M11-11 | Note de synthèse et lettre d'affirmation depuis des modèles du cabinet. | P2 | Note de synthèse, et lettre où le dirigeant confirme les informations données. |
| EF-M11-12 | Dossier permanent : statuts, Kbis, contrats, tableaux d'emprunt, conservés d'un exercice à l'autre. | P2 | Les documents permanents de l'entreprise (statuts, contrats…) sont gardés d'une année à l'autre. |
| EF-M11-13 | Révision périodique (mensuelle ou trimestrielle) sur les mêmes cycles, pour les situations. | P3 | La même vérification en cours d'année, chaque mois ou chaque trimestre. |

### Règles de gestion

- RG-M11-01 : un cycle passe « révisé » quand toutes ses lignes sont justifiées ou sous le seuil, et visées au niveau requis.
- RG-M11-02 : une écriture passée après un visa remet le cycle concerné « à revoir ».
- RG-M11-03 : la clôture définitive (M12) exige tous les cycles révisés et le visa de l'expert-comptable.

Recette : scénarios R19 et R20.

## 16. M12 · Clôture de l'exercice, à-nouveaux, affectation du résultat

La clôture définitive est irréversible : elle n'est possible qu'après une liste de contrôles bloquants, et elle génère seule le résultat et les à-nouveaux.

### Étapes de l'assistant de clôture

1. Valider toutes les écritures et clôturer toutes les périodes.
2. Passer les contrôles bloquants (liste ci-dessous).
3. Passer les écritures d'inventaire et l'IS, puis figer le résultat.
4. Terminer la révision et obtenir les visas.
5. Générer et contrôler le FEC.
6. Clôturer définitivement : solde des classes 6 et 7 vers le 120 (bénéfice) ou le 129 (perte).
7. Générer les à-nouveaux de N+1 dans le journal AN.
8. Après l'assemblée, passer l'écriture d'affectation du résultat.

### Exigences

| ID | Exigence | Priorité | En clair |
| --- | --- | --- | --- |
| EF-M12-01 | Assistant de clôture : étapes, statut de chacune, reprise là où l'utilisateur s'est arrêté. | P1 | Un assistant guide la fermeture de l'année, étape par étape. |
| EF-M12-02 | Contrôles bloquants : aucun brouillard, toutes les périodes clôturées, journaux équilibrés, numérotation sans trou, 471 soldé, révision visée, FEC contrôlé ; un compte bancaire sans état de rapprochement justifié au dernier jour de l'exercice demande une confirmation écrite, gardée au journal d'audit, sans bloquer (C17.4 de l'étude de la partie 17, 13/12/2026). | P1 | Piliqi bloque la fermeture tant qu'un point n'est pas réglé ; un rapprochement bancaire non justifié demande seulement une confirmation écrite. |
| EF-M12-03 | Report du résultat en 120 ou 129. Les écritures qui soldent les comptes de gestion sont exclues du FEC. | P1 | Le bénéfice ou la perte de l'année est reporté dans le bilan. |
| EF-M12-04 | À-nouveaux : soldes des classes 1 à 5 au premier jour de N+1 ; pour les comptes de tiers, détail des lignes non lettrées, pour poursuivre le lettrage. | P1 | Les soldes de fin d'année deviennent les soldes de départ de l'année suivante. |
| EF-M12-05 | À-nouveaux provisoires tant que N n'est pas clos, recalculés à chaque modification de N, marqués « provisoires » dans les éditions de N+1. | P1 | On peut commencer l'année suivante avant d'avoir fermé la précédente. |
| EF-M12-06 | Affectation du résultat : écriture d'OD (120 vers 1061, 1068, 110 ou 119, 457), avec contrôle de la réserve légale. | P1 | Après l'assemblée, le bénéfice est mis en réserve ou distribué aux associés. |
| EF-M12-07 | Aucune réouverture d'un exercice clos ; une erreur se corrige par une écriture sur l'exercice ouvert. | P1 | Une année fermée ne se rouvre jamais ; une erreur se corrige l'année suivante. |
| EF-M12-08 | Archivage de l'exercice clos : FEC, livres légaux, plaquette, liasse et pièces, avec empreintes et horodatage. | P2 | Tout ce qui concerne l'année fermée est archivé sans possibilité de le falsifier. |

### Règles de gestion

- RG-M12-01 : la clôture définitive demande une confirmation explicite (nom du dossier retapé) et une double authentification.
- RG-M12-02 : seul l'expert-comptable signataire, ou le rôle délégué (RG-DR-05), peut clôturer définitivement.
- RG-M12-03 : le total des à-nouveaux au débit égale le total au crédit et reprend les soldes du bilan de N.
- RG-M12-04 : réserve légale = 5 % du bénéfice, diminué des pertes antérieures, jusqu'à ce qu'elle atteigne 10 % du capital.

Recette : scénarios R04, R05 et R24.

## 17. M13 · FEC : génération, contrôle, import

Piliqi génère pour tout exercice un FEC conforme à l'article A47 A-1 du LPF, le contrôle avant remise et sait importer le FEC d'un autre logiciel. Un défaut de présentation coûte 5 000 € d'amende (CGI art. 1729 D).

### Format à produire

- Nom : SIREN + « FEC » + date de clôture au format AAAAMMJJ, par exemple 001234566FEC20261231.txt.
- Fichier texte ; première ligne = noms des champs ; séparateur tabulation ou barre verticale, jamais le point-virgule.
- Dates au format AAAAMMJJ ; montants avec une virgule décimale, sans séparateur de milliers.
- Contenu : à-nouveaux en tête, puis toutes les écritures validées de l'exercice après inventaire, sans les écritures de centralisation ni celles qui soldent les comptes de charges et de produits.

### Les 18 champs à produire

| N° | Champ | Information reprise |
| --- | --- | --- |
| 1 | JournalCode | Journal : code |
| 2 | JournalLib | Journal : libellé |
| 3 | EcritureNum | Écriture : numéro de validation |
| 4 | EcritureDate | Écriture : date comptable |
| 5 | CompteNum | Ligne : compte général |
| 6 | CompteLib | Compte général : libellé |
| 7 | CompAuxNum | Ligne : code du tiers (vide sinon) |
| 8 | CompAuxLib | Tiers : nom (vide sinon) |
| 9 | PieceRef | Écriture : référence de pièce |
| 10 | PieceDate | Écriture : date de pièce |
| 11 | EcritureLib | Ligne : libellé |
| 12 | Debit | Ligne : débit |
| 13 | Credit | Ligne : crédit |
| 14 | EcritureLet | Lettrage : code (vide sinon) |
| 15 | DateLet | Lettrage : date (vide sinon) |
| 16 | ValidDate | Écriture : date de validation |
| 17 | Montantdevise | Ligne : montant en devise (vide sinon) |
| 18 | Idevise | Ligne : code devise (vide sinon) |

### Exigences

| ID | Exigence | Priorité | En clair |
| --- | --- | --- | --- |
| EF-M13-01 | Générer le FEC d'un exercice clos ou en cours, à partir des seules écritures validées, au format ci-dessus. | P1 | Piliqi produit le fichier de toute la comptabilité que demande le fisc. |
| EF-M13-02 | Contrôler avant remise : structure, équilibre de chaque écriture, numérotation continue, ValidDate renseignée, comptes conformes, totaux égaux à la balance ; rapport PDF. | P1 | Le fichier est vérifié avant d'être remis, pour éviter l'amende. |
| EF-M13-03 | Importer un FEC pour reprendre un historique : création des comptes, tiers, journaux et écritures, contrôle d'équilibre, rapport d'anomalies. | P1 | On peut importer ce fichier depuis un autre logiciel pour reprendre l'historique. |
| EF-M13-04 | Produire le FEC à la demande pour un examen de comptabilité (remise sous 15 jours) ou une vérification (remise dès son début). | P1 | En cas de contrôle fiscal, le fichier est prêt dans les délais. |
| EF-M13-05 | Conserver chaque FEC généré avec sa date, son auteur et son empreinte. | P2 | Chaque fichier produit est gardé avec sa date et son auteur. |
| EF-M13-06 | Option Montant et Sens à la place des champs Debit et Credit. | P3 | Autre présentation des montants, admise par le fisc. |
| EF-M13-07 | Variante pour les BNC et BA en comptabilité de trésorerie, avec les informations de règlement. | P3 | Version pour les professions libérales et les agriculteurs qui suivent leurs encaissements. |

### Règles de gestion

- RG-M13-01 : à données identiques, le fichier généré est identique octet pour octet.
- RG-M13-02 : le fichier doit passer l'outil Test Compta Demat de la DGFiP sans anomalie.

Recette : scénario R18.

## 18. M14 · Liasse fiscale, déclarations annuelles et dépôt noté

La liasse se remplit depuis la balance grâce à une table de correspondance livrée pour chaque millésime, se contrôle, puis le cabinet la dépose par sa propre voie et en note le dépôt : Piliqi ne la transmet pas (C17.2 de l'étude de la partie 17, 13/12/2026). Pour un exercice clos au 31/12/2026, la limite est le 2e jour ouvré après le 1er mai, soit le 4 mai 2027, et le 19 mai 2027 en télétransmission (15 jours de plus) ; Piliqi lit ces dates dans le calendrier fiscal publié chaque année.

### Formulaires

| Situation | Déclaration | Tableaux | Priorité | En clair |
| --- | --- | --- | --- | --- |
| Société à l'IS, réel normal | 2065 | 2050 à 2059-G | P1 | Déclaration de résultat d'une société, avec bilan et compte de résultat complets. |
| Société à l'IS, réel simplifié | 2065 | 2033-A à 2033-G | P1 | La même déclaration en version courte, pour les petites sociétés. |
| BIC à l'impôt sur le revenu | 2031 | 2050 à 2059 ou 2033 | P1 | Commerçant ou artisan en nom propre : le bénéfice s'ajoute à l'impôt du dirigeant. |
| BNC, déclaration contrôlée | 2035 | 2035-A et 2035-B | P2 | Profession libérale : déclaration des recettes et des dépenses. |
| SCI à l'impôt sur le revenu | 2072 | Annexes de la 2072 | P2, hors du premier Piliqi (Q18.6 de l'étude de la partie 18, option recommandée, 13/12/2026) | SCI : loyers et charges déclarés, puis répartis entre les associés. |
| Crédits d'impôt, CVAE | 2069-RCI, 1330-CVAE | Selon le cas | P2 | Formulaires des crédits d'impôt et de la CVAE, si l'entreprise est concernée. |
| Bénéfices agricoles | 2139 ou 2143 | Régime simplifié ou réel normal | P3 | Déclaration des exploitations agricoles. |

### Exigences

| ID | Exigence | Priorité | En clair |
| --- | --- | --- | --- |
| EF-M14-01 | Table de correspondance compte vers case, livrée par Piliqi pour chaque millésime, adaptable par le cabinet avec traçabilité. | P1 | Lien entre chaque compte et chaque case de la déclaration fiscale, mis à jour chaque année. |
| EF-M14-02 | Saisir les cases non comptables (effectif, capital, filiales, déficits) avec reprise de N-1. | P1 | On saisit les informations qui ne viennent pas de la comptabilité (effectif, capital…). |
| EF-M14-03 | Passer du résultat comptable au résultat fiscal (2058-A ou 2033-B) : réintégrations (IS, amendes, amortissements excédentaires des véhicules), déductions, déficits reportables. | P1 | Passage du bénéfice comptable au bénéfice imposable, en ajoutant ou retirant certains montants. |
| EF-M14-04 | Calculer l'IS : 15 % jusqu'à 42 500 € de bénéfice pour les PME éligibles, 25 % au-delà ; imputer les crédits d'impôt. | P1 | Calcul de l'impôt sur les sociétés : 15 % sur une première tranche pour les PME, 25 % au-delà. |
| EF-M14-05 | Contrôles : bilan équilibré, même résultat au bilan et au compte de résultat, cohérence avec N-1, contrôles bloquants du cahier des charges EDI-TDFC. | P1 | Contrôles avant l'envoi, pour éviter un rejet. |
| EF-M14-06 | Piliqi ne transmet pas la liasse : le cabinet la dépose par sa propre voie, puis note le dépôt dans le dossier (date, accusé en pièce jointe), qui marque l'échéance « faite » et se remet au client avec la liasse ; une liasse rectificative se prépare, se dépose et se note de même (C17.2 de l'étude de la partie 17, 13/12/2026). | P1 | Le cabinet envoie la déclaration annuelle par sa propre voie et en note le dépôt dans Piliqi. |
| EF-M14-07 | Calculer l'échéance par dossier : 2e jour ouvré après le 1er mai (plus 15 jours en EDI) pour une clôture au 31/12 ; 3 mois après la clôture sinon. | P1 | Calcul de la date limite de dépôt pour chaque dossier. |
| EF-M14-08 | Imprimer les formulaires au format officiel (PDF) et les archiver. | P1 | Impression des formulaires officiels et archivage. |
| EF-M14-09 | Livrer chaque millésime (formulaires, tables, cahier des charges EDI) avant l'ouverture de la campagne, en avril. | P1 | Les formulaires de l'année sont livrés avant le début de la saison des déclarations. |
| EF-M14-10 | Examen de conformité fiscale (ECF) : liste des 10 points et compte rendu de mission. | P3 | Mission facultative où le cabinet vérifie 10 points fiscaux et rend compte. |

### Règles de gestion

- RG-M14-01 : une liasse est liée à un état figé de la balance ; toute écriture postérieure la marque « à recalculer ».
- RG-M14-02 : une liasse dont le dépôt est noté est figée ; une modification crée une liasse rectificative (C17.2 de l'étude de la partie 17, 13/12/2026).

Recette : scénarios R03 et R06.

## 19. M15 · Plaquette, états financiers et attestation

La plaquette se génère depuis les données de la clôture, aux modèles du PCG en vigueur et à la présentation du cabinet ; l'expert-comptable signe l'attestation électroniquement.

### Écrans

- E-M15-01 Composition de la plaquette : pages incluses, ordre, modèle du cabinet, commentaires.
- E-M15-02 Aperçu paginé et remise au client (« Remettre au client », C17.6 de l'étude de la partie 17, 13/12/2026).

### Exigences

| ID | Exigence | Priorité | En clair |
| --- | --- | --- | --- |
| EF-M15-01 | Bilan et compte de résultat aux modèles du PCG en vigueur (système de base et système abrégé), avec colonne N-1 retraitée. | P1 | Bilan et compte de résultat présentés selon les modèles officiels. |
| EF-M15-02 | Soldes intermédiaires de gestion, capacité d'autofinancement, ratios, comparatif N/N-1, graphiques. | P1 | Indicateurs de gestion (marge, résultat, capacité à se financer), comparés à l'an passé. |
| EF-M15-03 | Détail des comptes par poste. | P1 | Le détail de chaque poste des comptes. |
| EF-M15-04 | Attestation de présentation (NP 2300) et rapport d'examen limité (NP 2400) depuis des modèles ; signature électronique de l'expert-comptable. | P1 | Attestation signée par l'expert-comptable sur les comptes. |
| EF-M15-05 | Mise en page du cabinet : logo, couleurs, page de garde, sommaire ; PDF paginé. | P1 | Présentation aux couleurs du cabinet. |
| EF-M15-06 | Annexe aux tableaux normés du PCG en vigueur ; dispense pour les micro-entreprises, annexe simplifiée pour les petites. | P2 | Notes qui expliquent les comptes ; les petites entreprises en sont dispensées ou en ont moins. |
| EF-M15-07 | « Remettre au client » : chaque livrable choisi se copie dans la société liée, avec son PDF, son empreinte, le nom de qui le remet et la date ; le cabinet lit la date de sa première ouverture par un compte de la société ; un livrable remis ne change plus, une correction en remet un nouveau qui le remplace (C17.6 de l'étude de la partie 17, 13/12/2026). | P2 | Les comptes sont remis dans l'espace du client, et le cabinet voit quand il les a ouverts. |
| EF-M15-08 | Situations intermédiaires mensuelles ou trimestrielles au même format. | P2 | Comptes intermédiaires en cours d'année, avec la même présentation. |
| EF-M15-09 | Prévisionnel et budget, comparés au réel. | P3 | Budget et prévisions comparés au réel. |

### Règles de gestion

- RG-M15-01 : les états d'un exercice clos sont figés dans un PDF archivé ; une nouvelle édition porte sa date.
- RG-M15-02 : l'attestation ne se signe qu'après le visa de l'expert-comptable sur la révision (RG-M11-03).

Recette : scénario R07.

## 20. M16 · Approbation des comptes et dépôt au greffe

Piliqi prépare les actes annuels simples et surveille les délais : assemblée dans les 6 mois de la clôture, puis dépôt au greffe dans le mois (papier) ou les deux mois (en ligne) qui suivent.

### Exigences

| ID | Exigence | Priorité | En clair |
| --- | --- | --- | --- |
| EF-M16-01 | Calculer et suivre les échéances : date limite d'assemblée (clôture + 6 mois), date limite de dépôt (assemblée + 1 ou 2 mois) ; alertes. | P1 | Piliqi calcule les dates limites de l'assemblée et du dépôt des comptes, et prévient. |
| EF-M16-02 | Générer l'écriture d'affectation depuis la décision d'assemblée (M12). | P1 | La décision de l'assemblée sur le bénéfice crée l'écriture. |
| EF-M16-03 | Modèles d'actes : rapport de gestion simplifié, texte des résolutions, procès-verbal d'assemblée ou décision de l'associé unique. | P2 | Modèles des documents juridiques de l'assemblée. |
| EF-M16-04 | Préparer la déclaration de confidentialité selon la catégorie : comptes annuels pour une micro-entreprise, compte de résultat pour une petite entreprise. | P2 | Demande pour que les comptes ne soient pas publics, quand la taille de l'entreprise le permet. |
| EF-M16-05 | Préparer le paquet de dépôt (comptes, procès-verbal, déclaration) pour le guichet unique ; Piliqi ne dépose pas les comptes : le cabinet ou la société les dépose hors de Piliqi, puis note le dépôt avec le récépissé (D6 de l'étude de la partie 17, 13/12/2026). | P3 | Dossier prêt à déposer au greffe par le guichet unique, puis dépôt noté. |

### Règles de gestion

- RG-M16-01 : une date d'assemblée au-delà de clôture + 6 mois exige la référence d'une prorogation accordée par le tribunal.
- RG-M16-02 : une micro ou petite entreprise dépose ses comptes même quand elle demande la confidentialité.

Exemple : clôture au 31/12/2026, assemblée au plus tard le 30/06/2027, dépôt en ligne avant le 31/08/2027.

## 21. M17 · Gestion interne du cabinet

La gestion interne suit, pour chaque dossier et sur tout le portefeuille, la lettre de mission, l'avancement de la production, les échéances, le temps passé et les honoraires.

### Écrans

- E-M17-01 Portefeuille de production : un dossier par ligne avec saisie à jour au, banque rapprochée au, TVA déposée, avancement de la révision, liasse, plaquette, alertes.
- E-M17-02 Échéancier du portefeuille : vues jour, semaine, mois ; filtres par collaborateur et par type.
- E-M17-03 Temps et facturation : saisie des temps, budget et réalisé, factures d'honoraires.

### Exigences

| ID | Exigence | Priorité | En clair |
| --- | --- | --- | --- |
| EF-M17-01 | Lettres de mission : modèles par type de mission, variables du dossier, honoraires, signature électronique, renouvellement. | P1 | Contrat entre le cabinet et son client : ce qui est fait, à quel prix, signé en ligne. |
| EF-M17-02 | Tableau de production du portefeuille, filtrable par collaborateur et par échéance. | P1 | Vue de tous les dossiers du cabinet et de leur avancement. |
| EF-M17-03 | Échéancier fiscal et juridique calculé par dossier (CA3, IS, CFE, CVAE, liasse, DAS2, assemblée, dépôt), avec alertes. | P1 | Calendrier de toutes les déclarations à faire, avec des alertes. |
| EF-M17-04 | Saisie des temps par dossier et par mission (chronomètre, saisie, import) ; budget et réalisé ; boni et mali. | P2 | Temps passé sur chaque dossier, comparé au temps prévu. |
| EF-M17-05 | Honoraires : forfait, abonnement mensuel, temps passé, proposés depuis la lettre de mission signée dans « Honoraires à facturer » ; chaque facture d'honoraires est une facture ordinaire de l'établissement de facturation du cabinet, facture électronique émise par une plateforme agréée, car le cabinet est lui-même soumis à la réforme ; un cabinet qui prélève ses honoraires le fait hors de Piliqi, qui note le paiement reçu au mode « prélèvement » (C17.7 de l'étude de la partie 17, 13/12/2026). | P2 | Facturation des honoraires du cabinet à ses clients ; Piliqi ne prélève rien. |
| EF-M17-06 | Rentabilité par dossier, par mission et par collaborateur. | P2 | Ce que chaque dossier rapporte au cabinet. |
| EF-M17-07 | LCB-FT : questionnaire, niveau de risque, revue périodique, registre, alertes. | P2 | Suivi des obligations anti-blanchiment du cabinet. |
| EF-M17-08 | Répartition des dossiers et des tâches ; flux « à faire, en cours, à superviser ». | P2 | Répartition du travail dans l'équipe. |
| EF-M17-09 | Tableau de bord des associés : chiffre d'affaires du cabinet, encours, retards. | P3 | Chiffres clés du cabinet pour les associés. |

### Règles de gestion

- RG-M17-01 : un dossier sans lettre de mission signée est signalé en rouge dans le portefeuille.
- RG-M17-02 : une échéance dépassée sans déclaration acceptée, copiée ou notée, ni dépôt noté, entre dans l'« À faire » du chef de mission, et sans lui du signataire (D3 de l'étude de la partie 17, 13/12/2026).

## 22. M18 · Liaison avec l'espace société du client

La société cliente n'a pas d'outil à part : elle retrouve le travail du cabinet dans son propre espace Piliqi, au menu « Mon cabinet », et ses documents remontent seuls au cabinet.

### Écrans

- E-M18-01 Mon cabinet, côté société : questions du cabinet, pièces demandées, signatures en attente, documents publiés.
- E-M18-02 Liaison, côté société : cabinet lié, choix de ce qui est partagé, historique, fin de la liaison.
- E-M18-03 Liaisons, côté cabinet : invitations envoyées et reçues, statut, ce que chaque société partage.
- E-M18-04 Tableau de bord comptable, côté société : trésorerie, créances par ancienneté, dettes fournisseurs, chiffre d'affaires du mois et de N-1.
- E-M18-05 Comptabilité, côté société : les écrans du dossier du cabinet, à l'identique et en lecture seule, avec le dépôt des documents demandés à l'endroit de chaque demande.

### Exigences

| ID | Exigence | Priorité | En clair |
| --- | --- | --- | --- |
| EF-M18-01 | Inviter une société depuis l'espace cabinet (SIREN et e-mail), ou un cabinet depuis l'espace société ; relancer une invitation sans réponse. | P1 | Le cabinet invite son client à se relier à lui dans Piliqi, ou l'inverse. |
| EF-M18-02 | Accepter une liaison et choisir ce qui est partagé : factures, justificatifs, banque, documents juridiques. | P1 | Le client accepte et choisit ce qu'il partage. |
| EF-M18-03 | Synchroniser dans les deux sens, en moins d'une minute, tout ce que la liaison couvre (tableau de 4.2). | P1 | Ce qui est ajouté d'un côté apparaît de l'autre en moins d'une minute. |
| EF-M18-04 | Recevoir les questions du cabinet dans « Mon cabinet » et y répondre par texte ou pièce jointe ; notification et relance. | P1 | Le client reçoit les questions du cabinet et y répond. |
| EF-M18-05 | Déposer une pièce depuis l'application Piliqi (photo recadrée, PDF, plusieurs pages) ; elle arrive dans la file du cabinet. | P1 | Le client envoie une pièce depuis son téléphone. |
| EF-M18-06 | Consulter les documents publiés par le cabinet : déclarations et accusés, liasse, plaquette, lettres de mission, procès-verbaux, attestations et rapports de mission. | P1 | Le client retrouve ses déclarations, sa liasse et ses comptes. |
| EF-M18-07 | Mettre fin à la liaison, avec les effets décrits en 4.3 (RG-LI-10). | P1 | Le client peut arrêter le lien avec le cabinet. |
| EF-M18-08 | Tableau de bord comptable alimenté par la comptabilité du cabinet. | P2 | Tableau de bord des chiffres de l'entreprise, tenu à jour par le cabinet. |
| EF-M18-09 | Signer électroniquement la lettre de mission, les procès-verbaux et la lettre d'affirmation. | P2 | Le client signe les documents en ligne. |
| EF-M18-10 | Messagerie avec le cabinet, un fil par sujet, rattaché au dossier. | P2 | Messagerie entre client et cabinet, classée par sujet. |
| EF-M18-11 | Droits côté société : qui voit « Mon cabinet », qui répond, qui signe, qui gère la liaison. | P2 | Dans l'entreprise, on choisit qui peut voir, répondre ou signer. |
| EF-M18-12 | Voir son dossier sur les mêmes écrans que le cabinet (mêmes onglets, colonnes et statuts), en lecture seule : écritures (brouillards compris), banque, lettrage, déclarations en préparation, révision, clôture, temps passé. | P1 | Le client voit tout le travail du cabinet sur son dossier, sans pouvoir le modifier. |
| EF-M18-13 | Déposer un document demandé à l'endroit même de la demande (ligne de banque en attente, pièce manquante, question de révision, écriture) ; il s'y rattache seul et la demande passe à « reçu ». | P1 | Le client dépose le document demandé à l'endroit exact de la demande. |
| EF-M18-14 | Charges saisies dans Piliqi par la société (achats, tickets, notes de frais) : elles arrivent au cabinet avec un état visible des deux côtés (pièce sans chiffres, à valider, validée, renvoyée avec un motif). Une charge validée ne se modifie plus : elle se corrige par une extourne, visible par la société. | P1 | Ce que la société saisit dans ses charges part chez le comptable, qui le valide ou le lui renvoie. |
| EF-M18-15 | Accord de la société sur chaque déclaration de TVA préparée par le cabinet : seul le rôle qui a ce droit le donne (le propriétaire), ou pose une question à la place ; le cabinet télétransmet dès l'accord ; l'accusé de la DGFiP revient dans les deux espaces. | P1 | Le comptable n'envoie la TVA qu'après l'accord du dirigeant. |
| EF-M18-16 | Rôles par établissement côté société, les mêmes que dans Piliqi : propriétaire, administrateur de tous les établissements, administrateur d'une partie des établissements, responsable d'établissement, vendeur. Chacun ne voit que les ventes, caisses et charges de ses établissements (le vendeur : ses propres charges). TVA et « Mon cabinet » sont réservés au propriétaire et à l'administrateur de tous les établissements. Complète EF-M18-11. | P1 | Dans une chaîne de boutiques, chacun ne voit que son établissement ; la TVA et le lien avec le comptable restent au dirigeant. |
| EF-M18-17 | Registres tenus dans Piliqi par la société, consultables par le cabinet et contrôlés chaque mois : livre de police (art. 321-7 du Code pénal, section 4.7), registre des téléphones avec IMEI, registre des dépôts, Z de caisse certifiés. Un écart devient une question à la société (EF-M18-04). | P2 | Le comptable vérifie chaque mois les registres obligatoires des établissements, comme celui des objets d'occasion. |
| EF-M18-18 | Onglet « Ventes et achats » du dossier, côté cabinet : les seules pièces comptables des établissements (factures et tickets de vente, avoirs, encaissements, clôtures Z, achats validés, avoirs fournisseurs) ; un achat et un avoir fournisseur s'y lisent avec chacun des fichiers de leur pièce et leurs documents joints, une fois acceptés par leurs contrôles, jamais le contact, le compte bancaire ni les documents de la fiche du fournisseur (étude de la partie 20, IL20.2, 13/12/2026). Trois vues : Journaux, Mois par mois, Suivi des pièces. Chaque journal suit ce que la société partage ; export CSV par journal ; une pièce se marque traitée ou reçoit une question (EF-M18-04). Le cabinet n'ouvre aucun écran des établissements (RG-M18-07). | P1 | Le comptable voit les ventes et les achats des boutiques pour tenir la comptabilité, sans entrer dans les boutiques ni voir les clients de son client. |

### Règles de gestion

- RG-M18-01 : la société voit en lecture tout son dossier, écritures en brouillard (marquées « en cours ») et révision comprises, sur les mêmes écrans que le cabinet ; elle ne peut rien y modifier.
- RG-M18-02 : une réponse de la société remonte sur la pièce ou l'opération concernée, dans l'espace cabinet.
- RG-M18-03 : la double authentification est proposée aux utilisateurs de la société, et obligatoire pour signer ou gérer la liaison.
- RG-M18-04 : un dossier autonome n'affiche aucun menu « Mon cabinet » tant que la société n'a pas accepté la liaison.
- RG-M18-05 : restent privés au cabinet la vigilance anti-blanchiment (le Code monétaire et financier interdit d'informer le client d'une déclaration de soupçon), la rentabilité du dossier et les notes marquées « internes ».
- RG-M18-06 : une demande de document apparaît sur l'élément qu'elle concerne, dans l'écran où il se trouve. Le document déposé à cet endroit s'y rattache seul ; la demande passe à « reçu », puis à « traité » quand le cabinet l'a utilisé.
- RG-M18-07 : le cabinet ne voit des établissements que leurs pièces comptables, dans l'onglet « Ventes et achats » du dossier. Il n'ouvre ni leurs écrans, ni la liste de leurs clients, ni celle de leurs fournisseurs ; un nom n'apparaît que tel qu'il est écrit sur la pièce. Il ne saisit rien dans un établissement : la société saisit ses factures d'achat, le cabinet les lit. Sur sa page « Cabinet comptable », la société ne coche que des pièces : factures, paiements, avoirs, clôtures de caisse, factures d'achat, avoirs fournisseurs, charges, et le téléchargement par période. Aucun bouton « Voir comme le client ».

Recette : scénarios R25 à R29 (section 33).

## 23. M19 · Social et paie

La paie se calcule hors de Piliqi, dans le logiciel du cabinet, de l'expert-comptable ou du prestataire de la société. Piliqi range, pour chaque mois et chaque établissement employeur, les pièces de paie, les montants de chaque salarié repris du journal de paie et les totaux du dépôt, suit la DSN, recueille les variables par un échange « Paie » et aide à saisir l'écriture de paie depuis le journal de paie ; la société garde tout (Q18.1 de l'étude de la partie 18, option recommandée, 13/12/2026).

### Écrans

- E-M19-01 Paie du mois : un salarié par ligne, repris du journal de paie déposé, avec brut, cotisations salariales, prélèvement à la source et net ; pièces du mois et leur remplacement (Q18.1 de l'étude de la partie 18, option recommandée, 13/12/2026).
- E-M19-02 Fiche salarié : hors de Piliqi, qui ne garde des salariés que les montants repris du journal de paie (Q18.1 de l'étude de la partie 18, option recommandée, 13/12/2026).
- E-M19-03 Déclarations sociales : DSN de chaque mois et de chaque établissement employeur, à déposer, déposée ou rejetée, dépôt noté avec son compte rendu ; les cotisations sont prélevées par les organismes, jamais payées par Piliqi (D2 de l'étude de la partie 18, 13/12/2026).
- E-M19-04 Entrées et sorties : notées comme variables du mois ; DPAE, contrat et documents de sortie faits hors de Piliqi (Q18.1 de l'étude de la partie 18, option recommandée, 13/12/2026).

### Exigences

| ID | Exigence | Priorité | En clair |
| --- | --- | --- | --- |
| EF-M19-01 | Fiche salarié : tenue dans le logiciel de paie, hors de Piliqi, qui ne garde que les montants de chaque salarié repris du journal de paie (nom, poste, brut, cotisations salariales, prélèvement à la source, net) (Q18.1 de l'étude de la partie 18, option recommandée, 13/12/2026). | P2 | Les fiches des salariés restent dans le logiciel de paie. |
| EF-M19-02 | Déposer, pour chaque mois et chaque établissement employeur, les pièces de paie établies hors de Piliqi (bulletins en PDF, journal de paie, fichier de la DSN et son compte rendu) et les montants de chaque salarié repris du journal de paie ; un nouveau dépôt du mois remplace le précédent, qui reste lisible ; Piliqi ne calcule aucun bulletin (Q18.1 de l'étude de la partie 18, option recommandée, 13/12/2026 ; C18.1). | P2 | Les fiches de paie faites ailleurs sont rangées dans Piliqi. |
| EF-M19-03 | Piliqi ne tient ni paramètres de paie ni conventions collectives : le logiciel de paie du cabinet, de l'expert-comptable ou du prestataire les tient (Q18.1 de l'étude de la partie 18, option recommandée, 13/12/2026 ; C18.1). | P2 | Les taux et les règles de la paie restent dans le logiciel de paie. |
| EF-M19-04 | Recueillir les variables du mois par un échange « Paie » (primes, heures supplémentaires, absences par nature et dates, entrées et sorties), saisies dans l'espace de la société ou envoyées en document ou en message que le cabinet saisit à sa place ; une absence ne porte jamais de motif médical ni de certificat. Le cabinet contrôle avant d'établir la paie hors de Piliqi (D1 de l'étude de la partie 18, 13/12/2026 ; RGPD, art. 9). | P2 | La société transmet absences, heures et primes du mois, comme elle préfère. |
| EF-M19-05 | Piliqi ne remet aucun bulletin aux salariés et ne tient aucun coffre-fort : la remise, papier ou électronique, reste à l'employeur et à son prestataire (C18.8 de l'étude de la partie 18, 13/12/2026 ; C. trav., L. 3243-2). | P2 | Les fiches de paie sont remises aux salariés hors de Piliqi. |
| EF-M19-06 | Suivre la DSN de chaque mois et de chaque établissement employeur : due au plus tard le 5 du mois suivant pour un employeur d'au moins 50 salariés qui paie dans le mois, le 15 sinon, reportée au jour ouvrable suivant, même sans salaire versé ; à déposer, déposée ou rejetée ; dépôt fait hors de Piliqi noté avec son compte rendu. Le canal par lequel une DSN partirait de Piliqi attend l'éditeur : rien ne part tant qu'il n'est pas choisi (D2 et Q18.2 de l'étude de la partie 18, 13/12/2026 ; code de la sécurité sociale, R. 133-14 et R. 243-6). | P2 | Déclaration mensuelle des salaires et cotisations, suivie jusqu'à son dépôt. |
| EF-M19-07 | DSN événementielles (arrêt de travail, reprise, fin de contrat) : faites hors de Piliqi, dans le logiciel de paie (Q18.1 de l'étude de la partie 18, option recommandée, 13/12/2026). | P2 | Signalements ponctuels : arrêt maladie, reprise du travail, fin de contrat. |
| EF-M19-08 | Embauche : DPAE, contrat et registre unique du personnel faits hors de Piliqi ; l'entrée se note comme variable du mois (Q18.1 de l'étude de la partie 18, option recommandée, 13/12/2026). | P2 | Les formalités d'embauche se font hors de Piliqi. |
| EF-M19-09 | Fin de contrat : solde de tout compte, certificat de travail et attestation France Travail faits hors de Piliqi ; la sortie se note comme variable du mois (Q18.1 de l'étude de la partie 18, option recommandée, 13/12/2026). | P2 | Les documents de sortie se font hors de Piliqi. |
| EF-M19-10 | L'écriture de paie se saisit au brouillard dans le journal PA du dossier (641, 645, 421, 431, 437…) depuis le journal de paie déposé, sa pièce, jamais passée seule (D1 de l'étude de la partie 18, 13/12/2026). | P2 | Les salaires sont saisis dans la comptabilité depuis le journal de paie. |
| EF-M19-11 | Transmettre la dette de congés payés à l'inventaire (M10). | P2 | Les congés payés dus sont repris dans le bilan de fin d'année. |
| EF-M19-12 | Contrôler la cohérence entre bulletins, DSN, comptabilité et virements de salaires en banque. | P2 | On vérifie que paie, déclarations, comptabilité et virements concordent. |
| EF-M19-13 | Aides à l'embauche et réductions de cotisations : calculées hors de Piliqi, dans le logiciel de paie (Q18.1 de l'étude de la partie 18, option recommandée, 13/12/2026). | P3 | Les aides et réductions se calculent hors de Piliqi. |
| EF-M19-14 | Contrôle URSSAF : extraire les bulletins, DSN et justificatifs de la période contrôlée. | P3 | En cas de contrôle de l'URSSAF, les documents sortent en un clic. |

### Règles de gestion

- RG-M19-01 : un dépôt de pièces de paie ne se modifie plus ; un nouveau dépôt du même mois et du même établissement le remplace, le précédent restant lisible, marqué « Remplacé le JJ/MM/AAAA par [nom] » (D1 de l'étude de la partie 18, 13/12/2026).
- RG-M19-02 : les pièces de paie se gardent dix ans, jamais moins de 5 ans pour le double des bulletins (Code du travail, art. L3243-4) ni de six ans pour la DSN (code de la sécurité sociale, L. 243-16) ; un bulletin remis sous forme électronique reste accessible au salarié pendant la durée fixée par le Code du travail, par l'employeur et son prestataire, hors de Piliqi (D1 de l'étude de la partie 18, 13/12/2026).
- RG-M19-03 : les données personnelles des salariés ne sont visibles que du gestionnaire de paie et du signataire du dossier dans le cabinet et, dans la société, du propriétaire et des comptes qui ont l'autorisation « Paie », pour les établissements de leur portée (C18.7 de l'étude de la partie 18, 13/12/2026).
- RG-M19-04 : le total des nets à payer du mois doit égaler le virement des salaires constaté en banque ; sinon, alerte.
- RG-M19-05 : chaque mois, Piliqi demande à la société ses variables avant une date convenue avec le cabinet ; « Rien à signaler » se répond en un clic ; sans réponse à la date, le cabinet est alerté et relance.

Recette : scénarios R30 et R31 (section 33).

## 24. M20 · Juridique des sociétés

Piliqi aide le cabinet à préparer les actes de la vie de la société, de la création à la dissolution ; la décision signée hors de Piliqi s'y dépose, et les formalités, faites sur le guichet unique, obligatoire depuis le 1er janvier 2023, s'y notent avec leur récépissé ; Piliqi ne tient pas les registres légaux et ne fait rien signer (C18.8 et D3 de l'étude de la partie 18, 13/12/2026).

### Écrans

- E-M20-01 Dossier juridique : forme, capital, associés et répartition, dirigeants, bénéficiaires effectifs, statuts en vigueur, historique des décisions.
- E-M20-02 Opération juridique : assistant par étapes (projet d'acte, décision signée hors de Piliqi et déposée, annonce légale, formalité notée, Kbis noté) (C18.8 de l'étude de la partie 18, 13/12/2026).
- E-M20-03 Décisions des associés : décisions signées déposées en PDF, avec leur date, leur forme et l'affectation du résultat ; Piliqi ne tient pas les registres légaux (D3 de l'étude de la partie 18, 13/12/2026).

### Exigences

| ID | Exigence | Priorité | En clair |
| --- | --- | --- | --- |
| EF-M20-01 | Création de société : forme (EURL, SARL, SASU, SAS…), statuts types, capital et apports, nomination des dirigeants, dépôt du capital, formalité de création. | P2 | Créer une société de A à Z : statuts, capital, dirigeant, formalités. |
| EF-M20-02 | Approbation annuelle des comptes (reprise de M16) : convocation, rapport de gestion, résolutions, procès-verbal, affectation du résultat. | P2 | Chaque année, les associés approuvent les comptes et décident du sort du bénéfice. |
| EF-M20-03 | Modifications : transfert de siège, changement de dirigeant, d'objet ou de dénomination, augmentation ou réduction de capital, transformation de forme. | P2 | Changer l'adresse, le dirigeant, l'activité ou le capital de la société. |
| EF-M20-04 | Cessions de parts ou d'actions : acte de cession, ordre de mouvement, mise à jour des associés ; le registre des mouvements de titres est tenu hors de Piliqi (D3 de l'étude de la partie 18, 13/12/2026). | P2 | Vente de parts ou d'actions, entre associés ou à quelqu'un d'autre. |
| EF-M20-05 | Bénéficiaires effectifs : liste tenue à jour ; chaque changement se déclare sur le guichet unique, hors de Piliqi, et se note avec son récépissé (D3 de l'étude de la partie 18, 13/12/2026). | P2 | Déclarer qui contrôle vraiment la société. |
| EF-M20-06 | Annonce légale préparée à partir de l'acte, à publier dans un support habilité. | P2 | Publication obligatoire dans un journal d'annonces légales. |
| EF-M20-07 | Formalités sur le guichet unique : dossier préparé, déposé hors de Piliqi, puis noté avec son récépissé, jusqu'au Kbis à jour (C18.8 de l'étude de la partie 18, 13/12/2026). | P2 | La formalité se fait en ligne hors de Piliqi et se note, jusqu'au nouveau Kbis. |
| EF-M20-08 | Piliqi ne tient pas les registres légaux (décisions, mouvements de titres) : la décision signée se dépose en PDF sous « Juridique » de la société (C18.8 et D3 de l'étude de la partie 18, 13/12/2026 ; C. com., R. 221-3). | P2 | Les registres officiels restent tenus hors de Piliqi ; les décisions signées y sont rangées. |
| EF-M20-09 | Piliqi ne fait signer aucun acte ni procès-verbal : la signature se fait hors de Piliqi, et l'acte signé se dépose (C18.8 de l'étude de la partie 18, 13/12/2026). | P2 | Les associés signent hors de Piliqi. |
| EF-M20-10 | Après chaque opération, mise à jour de la fiche dossier (M01) et écriture comptable proposée (capital, apports, comptes courants). | P2 | Après chaque opération, le dossier et la comptabilité se mettent à jour. |
| EF-M20-11 | Dissolution et liquidation amiable : décisions, comptes de liquidation, radiation. | P3 | Fermer la société : décisions, comptes de fin, radiation. |

### Règles de gestion

- RG-M20-01 : une opération ne passe « terminée » qu'au retour du justificatif d'inscription (Kbis ou équivalent).
- RG-M20-02 : chaque acte signé est archivé dans le dossier permanent (M11) et visible de la société.
- RG-M20-03 : une écriture proposée par une opération juridique reste en brouillard jusqu'à sa validation par le collaborateur.

Recette : scénario R32 (section 33).

## 25. M21 · Conseil, prévisionnel et pilotage

Les outils de conseil réutilisent la comptabilité du dossier : prévisionnel, simulations, tableaux de bord, dossiers de financement et d'évaluation, publiés dans l'espace société. Le premier Piliqi n'en garde que l'estimation de l'impôt sur les sociétés (D5 de l'étude de la partie 18, 13/12/2026) et les notes de conseil du cabinet, remises en PDF avec elle ; le reste vient après (Q18.6 de l'étude de la partie 18, option recommandée, 13/12/2026).

### Écrans

- E-M21-01 Prévisionnel : hypothèses (chiffre d'affaires, charges, embauches, investissements, financements), compte de résultat, plan de trésorerie mois par mois, bilan prévisionnel.
- E-M21-02 Simulations : choix du statut, rémunération du dirigeant, scénarios comparés côte à côte.
- E-M21-03 Pilotage : indicateurs mensuels comparés au budget et à N-1.
- E-M21-04 Dossiers : financement, évaluation, transmission, prévention des difficultés.

### Exigences

| ID | Exigence | Priorité | En clair |
| --- | --- | --- | --- |
| EF-M21-01 | Prévisionnel sur 1 à 3 ans : compte de résultat, plan de financement, plan de trésorerie mensuel et bilan, à partir d'hypothèses ou de la comptabilité existante. | P3 | Prévoir les chiffres et la trésorerie des 1 à 3 prochaines années. |
| EF-M21-02 | Budget annuel et suivi mensuel du réel contre le budget, écarts commentés. | P3 | Fixer un budget et le comparer chaque mois au réel. |
| EF-M21-03 | Simulation du choix du statut (entreprise individuelle, EURL, SARL, SASU, SAS) : cotisations sociales, impôts et revenu disponible, selon les barèmes en vigueur. | P3 | Comparer les formes de société pour choisir la plus intéressante. |
| EF-M21-04 | Simulation de la rémunération du dirigeant : salaire, dividendes ou les deux, coût pour la société et revenu net du dirigeant. | P3 | Salaire ou dividendes : ce que coûte et rapporte chaque choix au dirigeant. |
| EF-M21-05 | Indicateurs de pilotage mensuels (chiffre d'affaires, marge, charges, trésorerie, délais clients et fournisseurs), en complément du tableau de bord de M18. | P3 | Les chiffres clés de l'entreprise, mois par mois. |
| EF-M21-06 | Dossier de financement : prévisionnel, historique, ratios et plaquette réunis en un PDF pour la banque. | P3 | Dossier complet pour demander un prêt à la banque. |
| EF-M21-07 | Évaluation d'entreprise : méthodes patrimoniale, de rentabilité et par comparaison, avec la fourchette obtenue et ses hypothèses. | P3 | Estimer ce que vaut l'entreprise. |
| EF-M21-08 | Transmission ou cession : calendrier, évaluation, estimation de l'imposition de la plus-value du cédant selon les règles en vigueur. | P3 | Préparer la vente ou la transmission de l'entreprise. |
| EF-M21-09 | Prévention des difficultés : alertes (capitaux propres devenus inférieurs à la moitié du capital, trésorerie prévue négative, retards de cotisations) et dossier d'aide à la décision. | P3 | Alertes quand l'entreprise risque d'avoir des difficultés. |
| EF-M21-10 | Rapport de conseil rédigé par le cabinet, publié dans l'espace société et rattaché à la lettre de mission. | P3 | Le conseil du cabinet, écrit et publié pour le client. |

### Règles de gestion

- RG-M21-01 : un prévisionnel ou une simulation affiche ses hypothèses et la date des barèmes utilisés.
- RG-M21-02 : une simulation ne crée jamais d'écriture comptable.
- RG-M21-03 : une mission de conseil facturée est rattachée à la lettre de mission (M17).

Recette : scénario R33 (section 33).

## 26. M22 · Fiscalité personnelle du dirigeant

Le cabinet tient, à part de la société, le dossier du foyer fiscal du dirigeant : ses pièces, dont les bulletins, l'IFU et les relevés de dividendes que la société lui remet, ses notes et ses échéances ; Piliqi n'y calcule aucun impôt, n'y fait aucun inventaire du patrimoine, ne télétransmet aucune déclaration de revenus, et rien de la société ne s'y lit (D7 et Q18.5 de l'étude de la partie 18, option recommandée, 13/12/2026).

### Écrans

- E-M22-01 Foyer fiscal : membres, situation, pièces, notes, échéances (D7 et Q18.5 de l'étude de la partie 18, option recommandée, 13/12/2026).
- E-M22-02 Pièces du foyer : documents que la société remet au dirigeant (bulletins, IFU, relevés de dividendes), déposés comme pièces ; rien n'est repris de la société (D7 et Q18.5 de l'étude de la partie 18, option recommandée, 13/12/2026).
- E-M22-03 Échéances : déclaration de revenus et impôt sur la fortune immobilière, datées par le calendrier fiscal et notées faites (D7 et Q18.5 de l'étude de la partie 18, option recommandée, 13/12/2026).

### Exigences

| ID | Exigence | Priorité | En clair |
| --- | --- | --- | --- |
| EF-M22-01 | Créer un dossier « foyer fiscal » propre au dirigeant, distinct de la société, avec sa lettre de mission et son accord explicite. | P2 | Un dossier à part pour l'impôt sur le revenu du dirigeant, avec son accord. |
| EF-M22-02 | Ranger comme pièces du foyer la rémunération, les dividendes et l'IFU (formulaire 2561) que la société remet au dirigeant ; rien n'est repris de la société (D7 et Q18.5 de l'étude de la partie 18, option recommandée, 13/12/2026). | P2 | Les documents remis par la société au dirigeant sont rangés dans son dossier. |
| EF-M22-03 | Aucun résultat d'un autre dossier n'est repris : Piliqi ne remplit aucune case de la déclaration de revenus (D7 et Q18.5 de l'étude de la partie 18, option recommandée, 13/12/2026). | P2 | Piliqi ne remplit pas la déclaration de revenus. |
| EF-M22-04 | Revenus fonciers : calcul et déclaration 2044 hors de Piliqi ; leurs pièces se rangent dans le dossier du foyer (D7 et Q18.5 de l'étude de la partie 18, option recommandée, 13/12/2026). | P2 | Revenus des locations non meublées : traités hors de Piliqi. |
| EF-M22-05 | Location meublée non professionnelle (LMNP) : hors du premier Piliqi (Q18.6 de l'étude de la partie 18, option recommandée, 13/12/2026). | P2 | Location meublée : pas dans le premier Piliqi. |
| EF-M22-06 | Contrôle de la déclaration : hors de Piliqi, qui ne la prépare pas (D7 et Q18.5 de l'étude de la partie 18, option recommandée, 13/12/2026). | P2 | La déclaration se contrôle hors de Piliqi. |
| EF-M22-07 | Piliqi ne télétransmet aucune déclaration de revenus, ce que demanderait une lettre de mission propre (D7 et Q18.5 de l'étude de la partie 18, option recommandée, 13/12/2026 ; décret n° 2012-432, art. 151-2). | P2 | Aucune déclaration de revenus ne part de Piliqi. |
| EF-M22-08 | Plus-values mobilières et immobilières : calcul et report hors de Piliqi (D7 et Q18.5 de l'étude de la partie 18, option recommandée, 13/12/2026). | P3 | Gain réalisé en vendant des actions ou un bien immobilier. |
| EF-M22-09 | IFI : échéance du dossier du foyer, notée faite ; ni inventaire du patrimoine ni calcul dans Piliqi (D7 et Q18.5 de l'étude de la partie 18, option recommandée, 13/12/2026). | P3 | Impôt sur la fortune immobilière, pour les patrimoines concernés. |
| EF-M22-10 | Prélèvement à la source : taux, acomptes et modulation traités hors de Piliqi (D7 et Q18.5 de l'étude de la partie 18, option recommandée, 13/12/2026). | P3 | Taux et acomptes du prélèvement à la source. |

### Règles de gestion

- RG-M22-01 : le dossier du foyer n'est visible que du dirigeant concerné et, dans le cabinet, de l'équipe de son dossier selon ses rôles et du propriétaire du cabinet, chaque consultation tracée (D7 de l'étude de la partie 18, 13/12/2026) ; les autres associés de la société n'y ont pas accès.
- RG-M22-02 : aucun montant n'est repris d'un autre dossier ni de la société ; une pièce rangée garde sa date et son auteur (D7 de l'étude de la partie 18, 13/12/2026).
- RG-M22-03 : Piliqi n'envoie aucune déclaration de revenus (D7 de l'étude de la partie 18, 13/12/2026).

Recette : scénario R34 (section 33).

## 27. M23 · Missions particulières

Au-delà des comptes annuels, le cabinet signe des attestations, conduit des missions d'assurance et assiste ses clients pendant un contrôle. Chaque mission a sa lettre de mission, son dossier de travail et son rapport. Le premier Piliqi n'en garde que l'attestation particulière, remise comme un livrable ; le reste vient après (Q18.6 de l'étude de la partie 18, option recommandée, 13/12/2026).

### Écrans

- E-M23-01 Missions du dossier : type, période, statut, rapport émis.
- E-M23-02 Attestation : modèle, données reprises de la comptabilité, contrôles, signature de l'expert-comptable.
- E-M23-03 Contrôle fiscal : chronologie (avis, remise du FEC, demandes, réponses, proposition de rectification) et pièces échangées.

### Exigences

| ID | Exigence | Priorité | En clair |
| --- | --- | --- | --- |
| EF-M23-01 | Attestations particulières (chiffre d'affaires, effectif, fonds propres, montants pour une subvention ou une banque) : données reprises de la comptabilité validée, modèle, signature électronique de l'expert-comptable. | P2 | Attestation signée par l'expert-comptable, pour une banque ou une aide. |
| EF-M23-02 | Assistance au contrôle fiscal : chronologie, remise du FEC dans les délais (dès le début d'une vérification, sous 15 jours pour un examen de comptabilité), suivi des demandes et des réponses. | P2 | Le cabinet accompagne le client pendant un contrôle fiscal. |
| EF-M23-03 | Pour chaque mission particulière : lettre de mission propre, temps et honoraires suivis (M17), rapport archivé et publié dans l'espace société. | P2 | Chaque mission a son contrat, son temps passé et son rapport. |
| EF-M23-04 | Examen limité des comptes (norme NP 2400) : programme de travail, dossier, rapport. | P3 | Vérification des comptes plus poussée que d'habitude, avec un rapport. |
| EF-M23-05 | Audit contractuel et procédures convenues : programme, constats, rapport. | P3 | Contrôle sur des points précis convenus avec le client. |
| EF-M23-06 | Examen de conformité fiscale (ECF) : les 10 points, une conclusion par point, compte rendu de mission. | P3 | Vérification de 10 points fiscaux, qui protège l'entreprise sur ces points en cas de contrôle. |
| EF-M23-07 | Assistance au contrôle URSSAF : même chronologie, extraction des données sociales (M19). | P3 | Accompagnement pendant un contrôle de l'URSSAF. |

### Règles de gestion

- RG-M23-01 : une attestation ne reprend que des écritures validées et indique leur date d'extraction.
- RG-M23-02 : un rapport signé est figé ; une nouvelle version porte une nouvelle date et garde la précédente.
- RG-M23-03 : chaque remise de FEC à l'administration est tracée : date, version, empreinte du fichier.

Recette : scénario R35 (section 33).

## 28. M24 · Secteurs particuliers

Chaque dossier choisit son référentiel comptable ; Piliqi adapte alors le plan de comptes, les écrans, les états et les déclarations. Le premier Piliqi n'ajoute au PCG que le référentiel BNC (déclaration 2035) ; les autres secteurs de ce tableau n'y entrent pas (Q18.6 de l'étude de la partie 18, option recommandée, 13/12/2026).

| Secteur | Référentiel | Ce qui change dans Piliqi | Priorité |
| --- | --- | --- | --- |
| Professions libérales | BNC, déclaration contrôlée 2035 | Comptabilité de recettes et de dépenses, registre des immobilisations, 2035-A et 2035-B, FEC adapté | P2 |
| SCI à l'impôt sur le revenu | Déclaration 2072 | Revenus et charges par immeuble, quote-part par associé, report vers le foyer fiscal (M22) | P2 |
| Location meublée (LMNP) | BIC au réel | Amortissement des biens, liasse 2031, report vers le foyer fiscal (M22) | P2 |
| Associations et fondations | Règlement ANC 2018-06, applicable depuis le 1er janvier 2020 | Fonds reportés et dédiés, contributions volontaires en nature en classe 8 (comptes 86 et 87), états au modèle associatif | P3 |
| Exploitations agricoles | Bénéfices agricoles (2139 ou 2143) ; régime simplifié agricole de TVA, maintenu en 2027 | Stocks et cheptel, déclaration annuelle de TVA agricole, liasse BA | P3 |
| Groupes de sociétés | Règlement ANC 2020-01, pour les exercices ouverts depuis le 1er janvier 2021 | Périmètre, pourcentages, méthodes (intégration globale, intégration proportionnelle, mise en équivalence), éliminations, comptes consolidés | P3 |

### Exigences

| ID | Exigence | Priorité | En clair |
| --- | --- | --- | --- |
| EF-M24-01 | Choisir le référentiel à la création du dossier (PCG ou BNC dans le premier Piliqi ; SCI, LMNP, associations et agricole ensuite, Q18.6 de l'étude de la partie 18, option recommandée, 13/12/2026) ; Piliqi charge le plan de comptes, les modèles d'états et les déclarations correspondants. | P2 | À la création, on choisit le type de comptabilité du dossier. |
| EF-M24-02 | BNC : saisie en recettes et dépenses, 2035, FEC de comptabilité de trésorerie (M13). | P2 | Professions libérales : comptabilité des encaissements et des dépenses. |
| EF-M24-03 | SCI et LMNP : suivi par immeuble ou par bien, quote-parts, report vers le foyer fiscal. Hors du premier Piliqi (Q18.6 de l'étude de la partie 18, option recommandée, 13/12/2026). | P2 | SCI et location meublée : suivi bien par bien et part de chaque associé. |
| EF-M24-04 | Associations : fonds dédiés (report et utilisation), contributions volontaires en nature, états financiers au modèle du règlement ANC 2018-06. Hors du premier Piliqi (Q18.6 de l'étude de la partie 18, option recommandée, 13/12/2026). | P3 | Associations : modèle de comptes propre, dons affectés à un projet et bénévolat. |
| EF-M24-05 | Agricole : stocks et cheptel, déclaration de TVA du régime simplifié agricole, liasse BA. Hors du premier Piliqi (Q18.6 de l'étude de la partie 18, option recommandée, 13/12/2026). | P3 | Exploitations agricoles : stocks, animaux et déclarations propres. |
| EF-M24-06 | Consolidation : périmètre et pourcentages, données remontées par les filiales suivies dans Piliqi, éliminations, comptes consolidés et annexe. Hors du premier Piliqi (Q18.6 de l'étude de la partie 18, option recommandée, 13/12/2026). | P3 | Groupes : additionner les comptes de toutes les sociétés du groupe. |

### Règles de gestion

- RG-M24-01 : le référentiel d'un dossier ne change qu'au début d'un exercice, avec une table de passage des comptes.
- RG-M24-02 : en consolidation, une filiale suivie dans Piliqi remonte ses données sans ressaisie ; une filiale extérieure passe par un import (FEC ou balance).

Recette : scénario R36 (section 33).

## 29. M25 · Déclarations complémentaires

Piliqi détecte, dossier par dossier, les déclarations moins courantes qui le concernent et les place dans l'échéancier ; il ne les prépare ni ne les transmet : chacune se note faite avec sa pièce, ou « sans objet » avec sa raison (Q18.6 de l'étude de la partie 18, option recommandée, 13/12/2026).

| Déclaration | Quand elle s'applique | Source dans Piliqi | Échéance | Priorité |
| --- | --- | --- | --- | --- |
| IFU (2561) | Dividendes ou intérêts versés | Écritures de dividendes et de comptes courants | Au plus tard le 15 février de l'année suivante (CGI, ann. III, art. 49 D ; D4 de l'étude de la partie 18, 13/12/2026) | P2 |
| Déclaration 2777 | Dividendes versés à des personnes physiques | Paiement des dividendes | Au plus tard le 15 du mois qui suit le versement (CGI, art. 1671 C ; D4 de l'étude de la partie 18, 13/12/2026) | P2 |
| État récapitulatif TVA et enquête statistique EMEBI | Échanges de biens avec d'autres pays de l'UE, selon les seuils | Factures de vente et d'achat intra-UE | Mensuelle, auprès de la douane | P2 |
| Taxes sur l'affectation des véhicules de tourisme | Véhicules de tourisme utilisés par la société | Fichier des immobilisations et des véhicules | Annuelle, avec la déclaration de TVA, selon le régime | P2 |
| Taxe sur les salaires (2502) | Employeurs non soumis à la TVA sur au moins 90 % de leur chiffre d'affaires | Paie (M19) | Versements périodiques et déclaration annuelle | P3 |
| Crédit d'impôt recherche ou innovation (2069-A) | Dépenses de recherche ou d'innovation | Dépenses et temps identifiés en comptabilité | Avec la liasse | P3 |

La DAS2, la CFE et la CVAE restent dans M08 ; la taxe d'apprentissage et la contribution à la formation passent par la DSN (M19).

### Exigences

| ID | Exigence | Priorité | En clair |
| --- | --- | --- | --- |
| EF-M25-01 | Détecter les déclarations dues par dossier à partir des données de Piliqi (ventes intra-UE, dividendes, véhicules, régime de TVA, paie) et les ajouter à l'échéancier (M17). | P2 | Piliqi repère les déclarations rares que ce dossier doit faire. |
| EF-M25-02 | Piliqi ne prépare aucune de ces déclarations : chacune se fait hors de Piliqi et se note faite avec sa pièce, la 2777 avec ses montants (base, prélèvement, prélèvements sociaux), jamais calculés (Q18.6 de l'étude de la partie 18, option recommandée, 13/12/2026 ; D4). | P2 | Elles se remplissent hors de Piliqi, qui en garde la trace. |
| EF-M25-03 | Piliqi ne transmet aucune de ces déclarations ; l'accusé de réception du dépôt fait hors de Piliqi se range avec la note (Q18.6 de l'étude de la partie 18, option recommandée, 13/12/2026). | P2 | Le cabinet les envoie hors de Piliqi et y range l'accusé. |
| EF-M25-04 | Publier les déclarations déposées dans l'espace société. | P2 | Le client les retrouve dans son espace. |

### Règles de gestion

- RG-M25-01 : une déclaration non due pour l'année est marquée « sans objet » avec sa raison, et jamais supprimée.
- RG-M25-02 : taux et seuils sont mis à jour par Piliqi avant leur date d'effet.

Recette : scénario R37 (section 33).

## 30. Interfaces et intégrations externes

La liaison avec l'espace société est interne à Piliqi (section 4). Quatre interfaces externes sont indispensables au premier lot : le partenaire EDI, les plateformes agréées de facture électronique, les banques et l'API Sirene.

| Système | Usage | Protocole ou format | Sens | Priorité | En clair |
| --- | --- | --- | --- | --- | --- |
| Partenaire EDI (par exemple Jedeclare.com) | TVA et son télérèglement, interrogations de l'administration ; jamais la liasse, les déclarations de résultats ni l'impôt sur les sociétés, déposés et payés hors de Piliqi (C17.2 de l'étude de la partie 17, 13/12/2026) | EDI-TVA, EDI-TDFC, EDI-Paiement, EDI-Requête, selon les cahiers des charges de la DGFiP | Sortant, accusés en retour | P1 | Intermédiaire agréé qui transmet les déclarations aux impôts. |
| Plateformes agréées | Réception et émission de factures, e-reporting, statuts | API de chaque plateforme ; UBL, CII, Factur-X | Entrant et sortant | P1 | Services officiels qui font circuler les factures électroniques. |
| Banques | Relevés de la société, importés en un fichier (`comptabilite.md`, « Banque ») ; EBICS ou un agrégateur agréé attend l'accord de l'éditeur (Q23.6 de l'étude de la partie 23, ouverte ; C23.7, 13/12/2026) | Fichiers CFONB 120, CAMT.053, OFX, CSV ; EBICS ou API DSP2 selon la réponse à Q23.6 | Entrant | P1 | Import des relevés bancaires. |
| INSEE | Identité des entreprises | API Sirene | Entrant | P1 | Base publique d'où viennent le nom et l'adresse des entreprises. |
| Logiciels de paie | Écritures de paie et congés payés, la paie se faisant hors de Piliqi pour tous les dossiers ; l'écriture entre au brouillard, le journal de paie pour pièce (Q18.1 de l'étude de la partie 18, option recommandée, 13/12/2026) | Fichier d'écritures (CSV ou format éditeur) | Entrant | P1 | La paie est faite dans un autre logiciel. |
| Messagerie | Notifications ; l'adresse de collecte par dossier attend l'accord de l'éditeur (`emails-audit-fichiers.md` ; Q23.9 de l'étude de la partie 23, ouverte) | Envoi transactionnel ; adresse e-mail dédiée selon la réponse à Q23.9 | Sortant ; entrant selon Q23.9 | P1 | Les alertes par e-mail ; une adresse pour envoyer des factures, si l'éditeur l'accepte. |
| Tableurs | Exports d'éditions et de listes | XLSX, CSV | Sortant | P1 | Exports vers Excel. |
| Outils du client | Factures de vente, notes de frais ; tout connecteur ou OAuth 2.0 attend l'accord de l'éditeur (Q23.12 de l'étude de la partie 23, ouverte) : d'ici là, fichiers CSV, et l'API v1 si Q22.1 est acceptée | API ou CSV | Entrant | P2 | Récupérer les factures du logiciel de facturation du client. |
| Signature électronique | Lettres de mission, attestations ; ni procès-verbaux ni actes juridiques, signés hors de Piliqi (C18.8 de l'étude de la partie 18, 13/12/2026) ; le prestataire attend l'accord de l'éditeur (Q23.7 de l'étude de la partie 23, ouverte), et d'ici là la signature se fait sous double authentification (`equipe-du-cabinet.md`) | Prestataire conforme au règlement eIDAS | Sortant | P2 | Signer les documents en ligne, avec la même valeur qu'une signature à la main. |
| API publique de Piliqi | Intégrations de partenaires : jetons d'un compte, ressources de la v1 et webhooks signés (`api-et-webhooks.md`) ; attend l'accord de l'éditeur, qui dit aussi si OAuth 2.0 entre dans la v1 (Q22.1 de l'étude de la partie 22, ouverte) ; jamais une écriture de caisse (D2 de l'étude de la partie 22, 13/12/2026) | REST, webhooks signés ; OAuth 2.0 selon la réponse à Q22.1 | Entrant et sortant | P2 | Une porte ouverte pour que d'autres logiciels se branchent sur Piliqi. |
| Prestataire de paiement en ligne | Paiement des factures émises par un lien, sur le compte de l'établissement chez son prestataire, jamais sur un compte de l'éditeur (`integrations-et-paiement-en-ligne.md` ; D1 de l'étude de la partie 23, 13/12/2026) ; attend l'accord de l'éditeur, avec le nom du prestataire (Q23.1 de l'étude de la partie 23, ouverte ; F23.4) | Page de paiement hébergée par le prestataire, notifications signées | Entrant | P2 | Le service où le client paie, choisi par l'éditeur. |
| Prestataire d'encaissement et plateforme agréée de l'éditeur | Paiement de l'abonnement de chaque société à l'éditeur, par prélèvement SEPA ou carte enregistrés chez le prestataire, jamais un IBAN entier ni un numéro de carte dans Piliqi ; dépôt des factures et avoirs de l'éditeur sur sa plateforme agréée (`abonnements.md` ; D3 et D4 de l'étude de la partie 24, 13/12/2026) ; attend l'accord de l'éditeur, avec le nom du prestataire et de la plateforme (Q24.4 et Q24.5 de l'étude de la partie 24, ouvertes) | Page hébergée par le prestataire, notifications signées ; API de la plateforme | Entrant et sortant | P2 | Le service où chaque société paie son abonnement, et la plateforme qui lui porte la facture. |
| Guichet unique | Formalités de création, de modification et de cessation (M20), faites hors de Piliqi et notées avec leur récépissé (C18.8 de l'étude de la partie 18, 13/12/2026) ; le dépôt des comptes se fait hors de Piliqi et se note (D6 de l'étude de la partie 17, 13/12/2026) | Aucune transmission : récépissé déposé dans Piliqi | Entrant (récépissé) | P2 | Le site officiel des formalités et du dépôt des comptes. |
| net-entreprises.fr | DSN mensuelles (M19) : le canal par lequel une DSN partirait de Piliqi attend l'éditeur, et rien ne part tant qu'il n'est pas choisi (Q18.2 de l'étude de la partie 18) ; DSN événementielles et DPAE faites hors de Piliqi (Q18.1 de l'étude de la partie 18, option recommandée, 13/12/2026) | Fichier DSN selon le cahier technique en vigueur | Sortant, accusés en retour | P2 | Le site officiel où l'on dépose les déclarations sociales. |
| Douane | État récapitulatif TVA et enquête EMEBI (M25) : déposés sur le portail de la douane hors de Piliqi, puis notés avec leur pièce (Q18.6 de l'étude de la partie 18, option recommandée, 13/12/2026) | Aucune transmission | — | P2 | Déclarations des échanges de marchandises avec les pays de l'UE. |
| Supports d'annonces légales | Annonces des opérations juridiques (M20) | Commande en ligne ou API du support habilité | Sortant, attestation de parution en retour | P2 | Les journaux qui publient les annonces obligatoires des sociétés. |
| Coffre-fort électronique du salarié | Aucun usage : Piliqi ne remet aucun bulletin ; la remise, papier ou électronique, reste à l'employeur et à son prestataire (C18.8 de l'étude de la partie 18, 13/12/2026) | — | — | — | L'espace en ligne où le salarié reçoit ses fiches de paie, hors de Piliqi. |
| Déclaration de revenus des particuliers | Déclaration du dirigeant (M22) : Piliqi ne télétransmet aucune déclaration de revenus (D7 et Q18.5 de l'étude de la partie 18, option recommandée, 13/12/2026) | Aucune transmission | — | P2 | La déclaration de revenus du dirigeant part hors de Piliqi. |

Chaque interface journalise ses échanges (date, contenu envoyé, réponse) et se rejoue sans doublon en cas d'échec ; l'API publique et ses webhooks ont leurs propres journaux, sans la réponse reçue, les appels gardés un an et les envois trente jours (C22.3 de l'étude de la partie 22, 13/12/2026) ; une notification du prestataire de paiement en ligne s'y garde réduite (type, références, montant, état, dates), jamais son corps (C23.9 de l'étude de la partie 23, 13/12/2026), comme celle du prestataire d'encaissement de l'éditeur (D4 de l'étude de la partie 24, 13/12/2026).

## 31. Exigences non fonctionnelles

Le service doit être disponible à 99,9 % par mois, garder une trace inaltérable de chaque modification pendant 10 ans et ne jamais perdre plus d'une heure de données.

| ID | Domaine | Exigence | Cible | En clair |
| --- | --- | --- | --- | --- |
| ENF-01 | Disponibilité | Disponibilité mensuelle hors maintenance planifiée | 99,9 % | Piliqi ne doit presque jamais être en panne : moins de 45 minutes par mois. |
| ENF-02 | Disponibilité | Aucune maintenance planifiée en journée ouvrée, ni du 1er avril au 20 mai (campagne de liasse) | Maintenance la nuit ou le week-end | Pas de coupure pendant les heures de travail ni pendant la saison des déclarations. |
| ENF-03 | Performance | Passage d'une ligne à la suivante en saisie | Moins de 100 ms | La saisie doit réagir instantanément. |
| ENF-04 | Performance | Balance d'un dossier de 200 000 lignes | Moins de 3 s | Même un très gros dossier s'affiche en quelques secondes. |
| ENF-05 | Performance | FEC d'un million de lignes | Moins de 60 s | Le fichier pour le fisc se fabrique en moins d'une minute. |
| ENF-06 | Performance | Proposition d'écriture après réception d'une pièce | Moins de 10 s | Une facture reçue est lue et proposée en moins de 10 secondes. |
| ENF-07 | Volumétrie | Taille maximale prise en charge | 1 000 dossiers par cabinet, 1 million de lignes par exercice et par dossier | Piliqi doit tenir avec de très gros cabinets et de très gros dossiers. |
| ENF-08 | Sécurité | Authentification | Double authentification pour le cabinet ; aucun SSO tant que l'éditeur ne le demande pas (`connexion-et-securite.md` ; Q23.10 de l'étude de la partie 23, ouverte ; C23.6, 13/12/2026) | Connexion sécurisée par un code en plus du mot de passe. |
| ENF-09 | Sécurité | Chiffrement | TLS 1.2 minimum en transit, AES-256 au repos | Les données sont illisibles pour un pirate, pendant leur transfert comme sur les serveurs. |
| ENF-10 | Sécurité | Cloisonnement | Aucun accès d'un cabinet aux données d'un autre cabinet ni d'une société non liée, vérifié par tests automatisés | Un cabinet ne voit jamais les données d'un autre. |
| ENF-11 | Sécurité | Tests d'intrusion | Un par an par un tiers indépendant, failles critiques corrigées sous 7 jours | Chaque année, des experts essaient de pirater Piliqi pour trouver ses failles. |
| ENF-12 | Hébergement | Localisation des données et des sauvegardes | France ou Union européenne | Les données restent en France ou en Europe. |
| ENF-13 | Sauvegardes | Perte de données et reprise maximales | RPO 1 h, RTO 4 h ; sauvegardes chiffrées sur un second site ; test de restauration chaque trimestre | En cas de panne, au plus une heure de travail perdue et retour en 4 heures. |
| ENF-14 | Traçabilité | Piste d'audit sur toutes les données comptables et les paramètres (auteur, date, avant, après) | Inaltérable, conservée 10 ans | On sait toujours qui a changé quoi, et quand. |
| ENF-15 | Archivage | Écritures, pièces et archives de clôture | 10 ans, empreintes SHA-256, horodatage des archives | Les archives sont gardées 10 ans et ne peuvent pas être falsifiées. |
| ENF-16 | RGPD | Contrat de sous-traitance, registre, liste des sous-traitants, export et effacement des données personnelles hors obligations légales | Conforme à l'article 28 | Respect de la loi européenne sur les données personnelles. |
| ENF-17 | Exactitude | Calculs monétaires | Décimal exact, règles d'arrondi documentées | Les montants sont calculés au centime exact, sans erreur d'arrondi. |
| ENF-18 | Ergonomie | Saisie et écrans de production | Utilisables entièrement au clavier | Tout se fait au clavier, pour aller vite. |
| ENF-19 | Accessibilité | Tous les écrans de PILIQI, sur ordinateur comme sur téléphone : les trois espaces, l'espace de l'éditeur, les pages publiques, la démonstration, les pages ouvertes par un lien reçu par e-mail et les e-mails (`ecrans.md`) | WCAG 2.1 niveau AA, contrôlé dans les tests en navigateur ; jamais « conforme » sans audit | PILIQI est utilisable aussi par les personnes handicapées. |
| ENF-20 | Compatibilité | Navigateurs et mobiles | Chrome, Edge, Firefox, Safari (deux dernières versions) ; iOS et Android | Fonctionne sur les navigateurs courants et sur téléphone. |
| ENF-21 | Maintenance réglementaire | PCG, TVA, liasse, FEC, facture électronique, échéances de la DSN et des déclarations complémentaires ; la paie se calcule hors de Piliqi (Q18.1 de l'étude de la partie 18, option recommandée, 13/12/2026) | Mise à jour livrée avant la date d'effet du texte | Piliqi suit les changements de loi avant leur date d'entrée en vigueur. |
| ENF-22 | Synchronisation | Délai entre une action dans un espace et son affichage dans l'autre | Moins d'une minute | Ce qui est fait d'un côté apparaît de l'autre en moins d'une minute. |
| ENF-23 | Confidentialité | Données des salariés (M19) et foyers fiscaux (M22) | Accès limité aux rôles habilités et, pour un foyer fiscal, au propriétaire du cabinet (D7 de l'étude de la partie 18, 13/12/2026) ; chaque consultation tracée | Salaires et impôts du dirigeant ne sont visibles que des personnes autorisées. |
| ENF-24 | Performance | Calcul des bulletins : sans objet, la paie se calcule hors de Piliqi (Q18.1 de l'étude de la partie 18, option recommandée, 13/12/2026) | — | Piliqi ne calcule pas la paie. |

## 32. Reprise de données et réversibilité

Un cabinet doit pouvoir entrer avec l'historique de ses dossiers et repartir avec toutes ses données, dans des formats ouverts, sans dépendre de l'équipe Piliqi. Une société qui a déjà un espace Piliqi n'a rien à reprendre : la liaison donne accès à son historique.

### Reprise à l'arrivée

| Donnée reprise | Format attendu | Contrôle de réussite | En clair |
| --- | --- | --- | --- |
| Écritures des exercices antérieurs | FEC (au moins N-1) | Totaux égaux à la balance source, au centime | On récupère l'historique comptable venant de l'ancien logiciel. |
| Balance d'ouverture | CSV ou FEC | Équilibre, comptes reconnus | Les soldes de départ du dossier. |
| Lignes non lettrées des tiers | FEC ou CSV | Soldes des tiers égaux à la source | Les factures encore impayées au moment du changement. |
| Immobilisations | CSV | Valeurs brutes et amortissements cumulés égaux à la balance | La liste des biens durables et de leur usure. |
| Tiers | CSV | Aucun doublon de SIREN ni de code | Les clients et fournisseurs, sans doublon. |
| Pièces et dossiers de révision | ZIP de fichiers, PDF | Fichiers lisibles, rattachés à l'exercice | Les documents des années passées. |
| Pièces de paie de l'année | PDF des bulletins et du journal de paie du logiciel de paie précédent | Déposées par mois et par établissement employeur, montants de chaque salarié repris du journal de paie ; aucun cumul calculé par Piliqi (Q18.1 de l'étude de la partie 18, option recommandée, 13/12/2026) | Les fiches de paie déjà faites depuis le début de l'année. |
| DSN déjà déposées | Fichiers DSN et accusés | Un accusé par mois repris pour l'année en cours | Les déclarations sociales déjà faites cette année. |
| Associés, dirigeants et registres | CSV, PDF des registres et des statuts | Répartition du capital égale aux statuts en vigueur | Les informations juridiques de la société. |
| Déclarations de revenus N-1 des dirigeants | PDF | Rangées comme pièces du dossier du foyer, sans montant repris ni comparaison (M22 ; D7 et Q18.5 de l'étude de la partie 18, option recommandée, 13/12/2026) | La déclaration de l'an passé, gardée dans le dossier du foyer. |

L'assistant de reprise propose la correspondance des comptes et des journaux, contrôle chaque fichier, produit un rapport d'anomalies et se rejoue sans doublon.

### Réversibilité au départ

- Export complet par dossier : FEC de chaque exercice, balances, grands livres, plan comptable, tiers, immobilisations en CSV, déclarations et accusés, liasses, plaquettes.
- Pièces : fichiers d'origine, avec un index CSV des liens entre pièces et écritures.
- Révision : feuilles de travail et pièces en PDF.
- Export de tout le cabinet en une fois, livré dans les 30 jours de la demande ; ensuite, au choix du cabinet, ses données s'effacent aussitôt sur son instruction écrite (« Effacer maintenant »), sinon chacune au terme de son délai légal, gardée jusque-là en lecture seule ; une attestation de départ dit, pour chaque catégorie, ce qui est effacé, ce qui est gardé, pourquoi et jusqu'à quand (`caisse-et-clotures.md`, « Seules s'effacent » ; `donnees-personnelles.md`, « Départ » ; D9 de l'étude de la partie 21).
- Formats documentés et publiés, sans frais de sortie.

## 33. Recette : jeu d'essai SAS Atelier Morel

La recette s'appuie sur un dossier fictif dont tous les résultats sont connus au centime : SAS Atelier Morel, menuiserie, SIREN fictif 001 234 566, exercice 2026 clos le 31/12/2026, et novembre 2027 pour la production courante. Le module est accepté quand les 37 scénarios donnent exactement ces résultats.

| N° | Scénario | Données d'entrée | Résultat attendu | En clair |
| --- | --- | --- | --- | --- |
| R01 | Balance 2026 à six colonnes | 25 comptes de la balance au 31/12/2026 | Totaux : ouverture 244 600,00 ; mouvements 3 423 330,00 ; clôture 1 095 920,00 ; débit égal au crédit dans chaque paire | Vérifie que la balance du dossier d'essai tombe juste au centime. |
| R02 | Résultat 2026 | Classes 6 et 7 | Bénéfice de 98 150,00 | Vérifie le calcul du bénéfice de l'année. |
| R03 | IS 2026 | Résultat fiscal 125 200 (98 150 + IS réintégré) | 6 375 (15 % de 42 500) + 20 675 (25 % de 82 700) = 27 050 | Vérifie le calcul de l'impôt sur les sociétés. |
| R04 | Clôture 2026 | Assistant de clôture | 120 crédité de 98 150,00 ; à-nouveaux 2027 équilibrés à 347 770,00 | Vérifie la fermeture de l'année et les soldes de départ de la suivante. |
| R05 | Affectation du résultat | Assemblée du 25/06/2027, dividendes de 40 000 | 120 débit 98 150 ; 457 crédit 40 000 ; 110 crédit 58 150 ; 1061 inchangé (déjà 10 % du capital de 20 000) | Vérifie l'écriture des dividendes après l'assemblée. |
| R06 | Bilan 2026 | Balance après clôture | Total de l'actif = total du passif = 287 920 ; capitaux propres 197 150 | Vérifie que le bilan est équilibré. |
| R07 | Soldes intermédiaires de gestion 2026 | Compte de résultat | Valeur ajoutée 498 500 (59,2 %) ; EBE 148 800 (17,7 %) ; résultat d'exploitation 127 350 ; résultat net 98 150 (11,7 %) ; CAF 119 600 | Vérifie les indicateurs de gestion. |
| R08 | Saisie du journal d'achats, novembre 2027 | 3 factures : 3 120 HT, 186,50 HT et 3 000 HT, TVA 20 % | Débit = crédit = 7 567,80 | Vérifie la saisie de trois factures d'achat. |
| R09 | CA3 d'octobre 2027 | Encaissements de 71 500 HT ; TVA déductible de 6 982 | Ligne 08 : 14 300 ; ligne 28 : 7 318 ; écriture 44571 débit 14 300, 44566 crédit 6 982, 44551 crédit 7 318 | Vérifie la déclaration de TVA d'octobre. |
| R10 | Grand livre du 512, novembre 2027 | Solde d'ouverture de 41 380,20 au débit | Débits 16 530,00 ; crédits 41 869,40 ; solde 16 040,80 au débit | Vérifie le compte banque du mois de novembre. |
| R11 | Rapprochement au 30/11/2027 | Relevé de 11 900,30 ; remise de 3 480,00 pas encore créditée ; prélèvements de 642,50 et 18,00 pas encore comptabilisés | 15 380,30 des deux côtés ; écart 0,00 | Vérifie que la banque et la comptabilité concordent. |
| R12 | Lettrage du client C0108 | 3 factures, 3 règlements dont un acompte | Lettres A et B soldées ; c partiel ; solde 3 280,00 au débit | Vérifie le rapprochement des factures et paiements d'un client. |
| R13 | Balance âgée au 30/11/2027 | 5 clients | Total 21 962,00 ; plus de 90 jours : 2 980,00 | Vérifie la liste des retards de paiement des clients. |
| R14 | Plan d'amortissement | 18 500 HT, mise en service le 01/04/2026, linéaire sur 7 ans | 2026 : 1 982,14 ; 2027 : 2 642,86 ; VNC au 31/12/2027 : 13 875,00 ; dernière annuité (2033) : 660,70 | Vérifie le calcul de l'usure d'une machine. |
| R15 | Dotations 2027 | Scie 18 500 (01/04/2026, 7 ans) ; raboteuse 12 000 (01/06/2022, 5 ans) ; fourgon 32 000 (01/09/2024, 5 ans) ; poste de CAO 2 400 (01/02/2027, 3 ans) | 2 642,86 + 1 000,00 + 6 400,00 + 733,33 = 10 776,19 | Vérifie l'usure de l'année pour tous les biens. |
| R16 | Cut-off au 31/12/2027, prorata en mois | FAE de 5 400 HT ; assurance de 4 800 payée le 01/10 pour 12 mois ; contrat de 2 400 HT facturé le 01/11 pour 12 mois | 418 débit 6 480 ; 486 débit 3 600 ; 487 crédit 2 000 ; extournes au 01/01/2028 | Vérifie que charges et produits tombent dans la bonne année. |
| R17 | Dépréciation d'une créance | 2 980 TTC, risque estimé à 50 % | Reclassement en 416 : 2 980,00 ; base HT 2 483,33 ; dotation 1 241,67 | Vérifie la provision pour un client qui risque de ne pas payer. |
| R18 | FEC 2026 | Exercice clos | Fichier 001234566FEC20261231.txt ; 18 champs ; totaux égaux à la balance ; aucune anomalie avec Test Compta Demat | Vérifie le fichier pour le fisc avec l'outil officiel. |
| R19 | Revue analytique | 601000 : 286 000 en 2026 contre 251 000 en 2025 | +13,9 %, au-dessus du seuil de 10 % : commentaire obligatoire | Vérifie qu'une forte hausse oblige à donner une explication. |
| R20 | Contrôle chiffre d'affaires et TVA | 842 000 HT comptabilisés, 838 500 HT déclarés | Écart de 3 500 = hausse des créances de 4 200 TTC divisée par 1,2 : explication acceptée | Vérifie que l'écart entre ventes et TVA déclarée est expliqué. |
| R21 | Dossier repris du régime simplifié | Dossier au régime simplifié jusqu'au 31/12/2026, exercice civil, chiffre d'affaires 2026 de 640 000 | CA3 trimestrielle dès le 1er trimestre 2027 ; dernière CA12 avant le 04/05/2027 ; aucun acompte en 2027 | Vérifie qu'un ancien dossier au régime simplifié déclare sa TVA chaque trimestre dès 2027 et dépose à temps sa dernière déclaration annuelle. |
| R22 | Écriture sur période figée | Facture du 15/09/2027 saisie le 01/12/2027 ; septembre clôturé, octobre validé mais ouvert | Écriture au 01/10/2027, date de survenance 15/09/2027 | Vérifie qu'une facture arrivée en retard va dans le mois ouvert. |
| R23 | Correction d'une écriture validée | Tentative de modification | Refus ; contre-passation proposée et liée à l'originale | Vérifie qu'on ne peut pas modifier une écriture définitive. |
| R24 | Clôture bloquée | Compte 471 à 450,00 | Clôture refusée, motif affiché, lien vers l'opération en attente | Vérifie que la fermeture est bloquée s'il reste une anomalie. |
| R25 | Liaison acceptée | Le cabinet invite SAS Atelier Morel ; son administrateur accepte et partage factures, justificatifs et banque | Dossier lié ; historique partagé visible au cabinet ; invitation et acceptation tracées des deux côtés | Vérifie la création du lien entre le cabinet et le client. |
| R26 | Synchronisation d'une facture | Facture d'achat de 223,80 TTC reçue dans l'espace société | Dans la file du cabinet en moins d'une minute, badge « espace société », une seule pièce dans Piliqi | Vérifie qu'une facture du client arrive vite chez le cabinet. |
| R27 | Dépôt à l'endroit de la demande | Le cabinet demande la pièce du virement de 450,00 du 15/11/2027 ; la société la dépose directement sur cette ligne, dans son écran Banque | Pièce rattachée à l'opération, demande passée à « reçu » ; le compte 471 peut être soldé | Vérifie que le client dépose une pièce là où le cabinet la demande. |
| R28 | Fin de liaison | La société met fin à la liaison | La société garde ses données ; le cabinet garde en lecture son dossier de révision et ses livrables ; plus aucune synchronisation | Vérifie ce que chacun garde quand le lien s'arrête. |
| R29 | Transparence pour la société | La société ouvre son dossier pendant la saisie de novembre 2027 | Elle voit les mêmes écrans que le cabinet : écritures en brouillard marquées « en cours », la révision et le temps passé, sans rien pouvoir modifier ; elle ne voit ni la vigilance anti-blanchiment ni la rentabilité | Vérifie que le client voit tout, sauf ce qui reste privé au cabinet. |
| R30 | Paie de novembre 2027 | Journal de paie et 8 bulletins (7 salariés et le président) établis hors de Piliqi et déposés pour l'établissement employeur ; brut total 28 050,00 ; cotisations patronales 7 293,00 | Totaux du dépôt égaux à ses 8 lignes ; nets à payer 21 460,00, égaux au virement du 26/11/2027 rapproché en banque ; écriture du journal PA saisie au brouillard depuis le journal de paie, équilibrée à 35 343,00 ; DSN « à déposer », échéance 15/12/2027 (Q18.1 et D2 de l'étude de la partie 18, 13/12/2026) | Vérifie le dépôt de la paie du mois et son accord avec la banque. |
| R31 | Variables et sortie d'un salarié | Variables envoyées par la société le 25/11 par un échange « Paie » : absence « maladie » de K. Diallo du 18 au 20/11, sans motif ni certificat ; prime de chantier de 150,00 pour T. Bernard ; 6 heures supplémentaires de E. Masson ; sortie de E. Masson le 30/11, fin de son CDD | Variables lues dans le cabinet par le gestionnaire de paie et le signataire seuls ; un certificat joint à l'absence est refusé ; bulletins, documents de sortie et DSN de fin de contrat faits hors de Piliqi, puis déposés et notés (D1 de l'étude de la partie 18, 13/12/2026) | Vérifie l'envoi des absences et des primes sans donnée de santé, et le départ d'un salarié. |
| R32 | Transfert du siège | Décision signée par les deux associés le 29/10/2027, hors de Piliqi, puis déposée ; annonce publiée le 05/11 ; formalité faite sur le guichet unique le 08/11, hors de Piliqi, puis notée avec son récépissé (C18.8 de l'étude de la partie 18, 13/12/2026) | Opération « en cours » tant que le Kbis n'est pas noté ; à son retour, nouvelle adresse dans la fiche dossier et sur les factures | Vérifie le suivi d'une formalité jusqu'au Kbis. |
| R33 | Prévisionnel 2028, après le premier Piliqi (Q18.6 de l'étude de la partie 18, option recommandée, 13/12/2026) | Hypothèses de la maquette 24 ; trésorerie de 18 400 au 01/01/2028 | Fin avril : −11 000, mois en rouge et alerte ; fin juin : 23 045 ; aucune écriture comptable créée | Vérifie l'alerte de trésorerie du prévisionnel. |
| R34 | Foyer fiscal du dirigeant | IFU 2027 de J. Morel remis par la société (dividendes 32 000 ; prélèvement déjà versé 4 096) | IFU déposé comme pièce du dossier du foyer ; échéance de la déclaration de revenus rappelée ; aucune case remplie et rien d'envoyé par Piliqi ; l'associée A. Perrin n'y a pas accès ; chaque consultation tracée (D7 et Q18.5 de l'étude de la partie 18, option recommandée, 13/12/2026) | Vérifie le rangement des pièces du dirigeant et que l'accès reste privé. |
| R35 | Attestation de chiffre d'affaires | Exercice 2026 clôturé définitivement | 842 000,00 repris des écritures validées avec la date d'extraction ; une fois signée, l'attestation est figée et publiée dans l'espace société | Vérifie une attestation tirée des comptes validés. |
| R36 | Référentiel BNC | Dr A. K. (2035) | Plan de comptes et formulaires chargés selon le référentiel ; FEC de trésorerie pour le BNC ; le référentiel SCI (SCI Les Marronniers, 2072) n'est pas dans le premier Piliqi (Q18.6 de l'étude de la partie 18, option recommandée, 13/12/2026) | Vérifie la comptabilité propre aux professions libérales. |
| R37 | Déclarations complémentaires 2027 | Dividendes de 40 000 versés le 09/07/2027 ; un fourgon utilitaire ; aucune vente de biens dans l'UE ; assujettie à la TVA | IFU rappelé, à déposer au plus tard le 15/02/2028 ; 2777 rappelée au plus tard le 15 du mois qui suit le paiement, puis déposée le 05/08/2027 hors de Piliqi et notée avec ses montants (base 40 000, prélèvement 5 120, prélèvements sociaux 7 440) et sa pièce, aucun montant calculé par Piliqi ; véhicules, EMEBI et taxe sur les salaires « sans objet » avec leur raison (C18.5 de l'étude de la partie 18, 13/12/2026) | Vérifie que Piliqi repère les déclarations dues et écarte les autres avec leur raison. |

## 34. Lotissement, priorités et planning indicatif

Le premier lot couvre toutes les exigences P1 en deux étapes de six mois, pour être prêt avant la campagne de liasse d'avril-mai 2028. Les autres missions (M19 à M25) arrivent aux lots 2 et 3. Les dates sont indicatives et se calent sur l'équipe retenue.

&#91;embedded content: Planning indicatif · 4 périodes de six mois, 3 jalons\]

Un jalon n'est franchi que si les scénarios de recette de son périmètre passent (section 33).

| Lot | Période | Contenu | Jalon de sortie |
| --- | --- | --- | --- |
| 1a · Production courante | Janvier à juin 2027 | Exigences P1 de M01 à M08, M13 et M18, dont la réception des factures électroniques | G1 : pilote dans 3 cabinets sur 30 dossiers ; scénarios R01, R02, R08 à R13, R18, R21 à R23, R25 à R29 |
| 1b · Clôture et liasse | Juillet à décembre 2027 | Exigences P1 de M09 à M17 | G2 : scénarios R01 à R29 passés, millésime 2028 livré |
| 2 · Autres missions et automatisation | Janvier à juin 2028 | Exigences P2, dont paie (M19), juridique (M20), déclaration du dirigeant (M22), missions particulières (M23), BNC (M24 ; SCI et location meublée après le premier Piliqi, Q18.6 de l'étude de la partie 18, option recommandée, 13/12/2026), déclarations complémentaires (M25) | G3 : ouverture à tous les cabinets ; scénarios R30 à R32 et R34 à R37 passés |
| 3 · Extensions | Juillet à décembre 2028 | Exigences P3, dont conseil et prévisionnel (M21), associations, agricole et consolidation (M24) | Scénario R33 passé ; le reste selon la demande des cabinets |

## 35. Glossaire

| Terme | Définition |
| --- | --- |
| À-nouveaux (AN) | Report des soldes des comptes de bilan au premier jour de l'exercice suivant |
| Balance âgée | Créances ou dettes non lettrées classées par ancienneté |
| Bénéficiaire effectif | Personne physique qui détient plus de 25 % du capital ou des droits de vote d'une société, ou qui la contrôle |
| Brouillard | Écriture enregistrée mais pas encore validée, donc modifiable |
| CA3 / CA12 | CA3 : déclaration de TVA mensuelle ou trimestrielle, la seule à partir de 2027. CA12 : déclaration annuelle de l'ancien régime simplifié ; la dernière, celle de 2026, se dépose en 2027. |
| CAF | Capacité d'autofinancement : résultat net plus dotations, moins reprises |
| CCA / PCA | Charge / produit constaté d'avance, rattaché à l'exercice suivant |
| Clôture de période | Procédure qui fige une période : plus aucune écriture n'y entre |
| Contre-passation | Écriture inverse qui annule une écriture validée erronée |
| Contributions volontaires en nature | Bénévolat, mises à disposition et dons en nature reçus par une association, suivis en comptes 86 et 87 |
| Dossier autonome | Dossier d'une société qui n'utilise pas Piliqi : le cabinet y travaille seul |
| Dossier lié | Dossier rattaché à l'espace Piliqi de la société, avec synchronisation des documents |
| DPAE | Déclaration préalable à l'embauche, faite avant l'arrivée du salarié |
| DSN | Déclaration sociale nominative : salaires et cotisations du mois, déposée sur net-entreprises |
| ECF | Examen de conformité fiscale : mission facultative portant sur 10 points |
| EDI | Échange de données informatisé avec la DGFiP par un partenaire EDI (EDI-TVA, EDI-TDFC, EDI-Paiement, EDI-Requête) |
| EMEBI | Enquête statistique mensuelle sur les échanges de biens avec les autres pays de l'UE, déposée auprès de la douane |
| E-reporting | Transmission à l'administration des données de transactions et de paiements non couvertes par la facture électronique |
| Espace cabinet | Partie de Piliqi où le cabinet produit les comptes de ses clients |
| Espace société | Partie de Piliqi où la société gère son activité et retrouve le travail de son cabinet |
| Extourne | Annulation automatique d'une écriture d'inventaire au premier jour de l'exercice suivant |
| FAE / FNP | Facture à établir / facture non parvenue, constatée à la clôture |
| FEC | Fichier des écritures comptables, export normalisé remis à l'administration |
| Feuille maîtresse | Synthèse d'un cycle de révision : soldes, variations, justifications |
| Foyer fiscal | Personnes imposées ensemble à l'impôt sur le revenu ; dans Piliqi, un dossier à part de la société (M22) |
| GED | Gestion électronique des documents |
| Guichet unique | Site de l'INPI où se déposent, depuis le 1er janvier 2023, les formalités des entreprises |
| IFU | Imprimé fiscal unique (2561) : déclaration des dividendes et intérêts versés, au plus tard le 15 février (CGI, ann. III, art. 49 D) |
| IMEI | Numéro de 15 chiffres propre à chaque téléphone, dont le dernier est une clé de contrôle ; il identifie l'appareil au livre de police et au registre des objets |
| Kbis | Extrait d'immatriculation d'une société au registre du commerce et des sociétés |
| LCB-FT | Lutte contre le blanchiment des capitaux et le financement du terrorisme |
| Lettrage | Rapprochement d'une facture et de son règlement par un code commun |
| Liaison | Accord, donné par la société, qui relie son espace à celui de son cabinet |
| Livre de police | Registre des objets mobiliers : un établissement y inscrit chaque objet racheté à un particulier, avec l'identité du vendeur et sa pièce d'identité (section 4.7) |
| LMNP | Location meublée non professionnelle, imposée dans la catégorie des BIC |
| Millésime | Version annuelle des formulaires fiscaux et de leurs règles |
| NP 2300 | Norme professionnelle de la mission de présentation des comptes |
| NP 2400 | Norme professionnelle de l'examen limité des comptes |
| OD | Opérations diverses : écritures qui ne relèvent ni des achats, ni des ventes, ni de la trésorerie |
| Plateforme agréée | Opérateur immatriculé par la DGFiP pour échanger les factures électroniques |
| Pointage | Marque d'une écriture de banque retrouvée sur le relevé |
| Prévisionnel | Comptes et plan de trésorerie estimés sur 1 à 3 ans à partir d'hypothèses |
| Référentiel comptable | Règles qui fixent le plan de comptes, les états et les déclarations d'un dossier (PCG, BNC, association…) |
| SIG | Soldes intermédiaires de gestion : de la production au résultat net |
| Validation | Opération qui rend une écriture définitive et lui donne son numéro |
| Variables de paie | Absences, heures, primes, entrées et sorties du mois, envoyées par la société au cabinet par un échange « Paie », sans motif médical ; la paie s'établit ensuite hors de Piliqi (D1 de l'étude de la partie 18, 13/12/2026) |

## 36. Sources

Textes lus en entier pour ce cahier des charges :

- [Plan comptable général, version au 1er janvier 2026 (ANC)](https://www.anc.gouv.fr/files/anc/files/1_Normes_fran%C3%A7aises/Plans%20comptables/2026/PCG--1er-janvier-2026.pdf) : articles 513-5, 1011-5, 1021-1 à 1032-2, plan de comptes ; Piliqi charge la version au 1er janvier 2027 dès sa publication.
- [Suppression du régime simplifié de TVA au 1er janvier 2027 (impots.gouv.fr)](https://www.impots.gouv.fr/actualite/le-regime-simplifie-dimposition-la-tva-est-supprime-compter-du-1er-janvier-2027)
- [Table de concordance CGI → CIBS de la partie législative, JO du 28/07/2026 (Légifrance)](https://www.legifrance.gouv.fr/contenu/Media/files/autour-de-la-loi/codification/tables-de-concordance/code-des-impositions-sur-les-biens-et-services/table-de-concordance_-cibs_avant-apres-ancienne-nouvelle.xlsx) : art. 297 A → L. 252-12, art. 296 → L. 213-151, art. 261, 4, 1° → L. 213-98.
- [Transfert de la TVA dans le CIBS au 1er janvier 2027, BOI-RES-TVA-000253 du 07/10/2026 (BOFiP)](https://bofip.impots.gouv.fr/bofip/14901-PGP.html/identifiant%3DBOI-RES-TVA-000253-20261007) : renvois au CGI admis sur les factures jusqu'au 30/06/2028.
- CIBS, régime de la marge (Légifrance) : [art. L. 252-2](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000054524023), [L. 252-5](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000054524005), [L. 252-8](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000054523921), [L. 252-9](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000054523898), [L. 252-12](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000054523886), [L. 252-14](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000054523882) ; [art. L. 213-151, taux des DOM](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000054526012).
- Annexes du CGI (Légifrance) : [art. 206 de l'annexe II, exclusions du droit à déduction](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000049904359) ; [art. 242 nonies A de l'annexe II, mentions des factures](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000050811276) ; [art. 28-00 A de l'annexe IV, cadeaux de 73 € TTC](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000043644622).
- BOFiP : [BOI-TVA-SECT-90-20-20, calcul de la marge et globalisation](https://bofip.impots.gouv.fr/bofip/13268-PGP.html/identifiant=BOI-TVA-SECT-90-20-20-20250514) ; [BOI-TVA-SECT-90-50, factures sans TVA apparente](https://bofip.impots.gouv.fr/bofip/1290-PGP.html/identifiant=BOI-TVA-SECT-90-50-20250514) ; [BOI-TVA-GEO-20-10, taux de Guadeloupe, Martinique et La Réunion](https://bofip.impots.gouv.fr/bofip/343-PGP.html/identifiant%3DBOI-TVA-GEO-20-10-20190605) ; [BOI-TVA-BASE-10-10-30, débours](https://bofip.impots.gouv.fr/bofip/488-PGP.html/identifiant=BOI-TVA-BASE-10-10-30-20220511) ; [BOI-TVA-CHAMP-10-10-40-50, bons et recharges](https://bofip.impots.gouv.fr/bofip/11738-PGP.html/identifiant%3DBOI-TVA-CHAMP-10-10-40-50-20240214) ; [BOI-TVA-DED-30-30-10, logement](https://bofip.impots.gouv.fr/bofip/1190-PGP.html/identifiant=BOI-TVA-DED-30-30-10-20130304) ; [BOI-TVA-DED-30-30-40, carburants](https://bofip.impots.gouv.fr/bofip/1194-PGP.html/identifiant=BOI-TVA-DED-30-30-40-20210224).
- impots.gouv.fr : [notice de la déclaration 3310-CA3](https://www.impots.gouv.fr/sites/default/files/formulaires/3310-ca3-sd/2024/3310-ca3-sd_4722.pdf) et [formulaire 3310-CA3 de 2026](https://www.impots.gouv.fr/sites/default/files/formulaires/3310-ca3-sd/2026/3310-ca3-sd_5377.pdf) ; [guichet unique OSS, qui est concerné](https://www.impots.gouv.fr/professionnel/suis-je-concerne-0) ; [OSS, déclarer et payer](https://www.impots.gouv.fr/professionnel/je-declare-et-je-paie-0) ; [comment déduire la TVA sur ses achats](https://www.impots.gouv.fr/professionnel/questions/comment-deduire-la-tva-sur-mes-achats), qui indique encore 65 € pour les cadeaux.
- [Déduction de la TVA sur les achats professionnels (Service-public)](https://entreprendre.service-public.gouv.fr/vosdroits/F23569).
- [Structure du fichier des écritures comptables (Microsoft)](https://learn.microsoft.com/en-us/dynamics365/finance/localizations/france/emea-fra-fec-audit-file-structure)

Références complémentaires, consultées par recherche :

- [Facturation électronique et plateformes agréées (impots.gouv.fr)](https://www.impots.gouv.fr/facturation-electronique-et-plateformes-agreees)
- [Calendrier de la facturation électronique (Service-public)](https://entreprendre.service-public.gouv.fr/actualites/A17450)
- [Outil Test Compta Demat (DGFiP)](https://www.economie.gouv.fr/dgfip/outil-test-des-fichiers-des-ecritures-comptables-fec)
- [Doctrine sur le FEC, BOI-CF-IOR-60-40-20 (BOFiP)](https://bofip.impots.gouv.fr/doctrine/BOI-CF-IOR-60-40-20)
- [Générer un FEC conforme (Sovos)](https://sovos.com/fr/blog/tva/creer-et-generer-un-fec-conforme-les-fondamentaux/)
- [Transmettre en EDI ou EFI (Service-public)](https://entreprendre.service-public.gouv.fr/vosdroits/R44573)
- [Examen de conformité fiscale (impots.gouv.fr)](https://www.impots.gouv.fr/professionnel/lexamen-de-conformite-fiscale-une-securite-juridique-renforcee-pour-les-entreprises)
- [Liasse fiscale : échéance du 20 mai 2026 (Legifiscal)](https://www.legifiscal.fr/actualites-fiscales/4503-declaration-resultats-liasse-fiscale-echeance-20-mai-2026.html)
- [CVAE en 2026 (Service-public)](https://entreprendre.service-public.gouv.fr/actualites/A18078)
- [Dépôt des comptes et confidentialité (Infogreffe)](https://www.infogreffe.fr/actualites/depot-des-comptes-annuels-et-confidentialite--pour-qui--)
- [Obligations comptables et seuils (Service-public)](https://entreprendre.service-public.gouv.fr/vosdroits/F37169)
- [Sorties d'immobilisations dans le nouveau PCG (Legifiscal)](https://www.legifiscal.fr/actualites-fiscales/3986-reforme-pcg-modification-enregistrement-sortie-immobilisations-subventions-investissement.html)
- [Mission de présentation et attestation (Hayot Expertise)](https://hayot-expertise.fr/blog/mission-presentation-comptes-attestation-portee)
- [La clôture annuelle (EBP)](https://support.ebp.com/hc/fr/articles/360009811138)
- [Logiciels de production pour cabinets en 2026 (Hackceleration)](https://hackceleration.com/fr/labs/meilleur/logiciel-expert-comptable)
- [Déclaration sociale nominative (Service-public)](https://entreprendre.service-public.gouv.fr/vosdroits/F34059)
- [Code du travail, article L3243-4 (Code du travail numérique)](https://code.travail.gouv.fr/code-du-travail/l3243-4)
- [Le guichet des formalités des entreprises (Service-public)](https://entreprendre.service-public.gouv.fr/actualites/A16388)
- [Guichet unique, opéré par l'INPI (Direction générale des Entreprises)](https://www.entreprises.gouv.fr/la-dge/actualites/guichet-unique-toutes-les-formalites-disponibles-et-une-gouvernance-reformee)
- [Règlement ANC 2018-06, comptes des associations (Associathèque)](https://www.associatheque.fr/fr/fichiers/actualite/reglement-2018-06.pdf)
- [Recueil des normes du secteur non lucratif 2026 (ANC)](https://www.anc.gouv.fr/files/anc/files/1_Normes_fran%C3%A7aises/Plans%20comptables/2026/Recueil-non-lucratif-2026.pdf)
- [Règlement ANC 2020-01, comptes consolidés, version 2026 (ANC)](https://www.anc.gouv.fr/files/anc/files/1_Normes_fran%C3%A7aises/recueil/REGLT-2020_01-VERSION-RECUEIL2026.pdf)
- [Règlement ANC 2020-01 : date d'application (Eurex)](https://www.eurex.fr/wp-content/uploads/2022/01/Eurex_Point_sur_Reglement_ANC_comptes_consolides.27.01.2022.pdf)
- [Notice de l'IFU, formulaire 2561 (impots.gouv.fr)](https://impots.gouv.fr/sites/default/files/formulaires/2561/2024/2561_4880.pdf)
- [IFU et article 242 ter du CGI (Éditions Tissot)](https://www.editions-tissot.fr/actualite/droit-du-travail/pensez-a-l-imprime-fiscal-unique-ifu)
- [Formulaire 2777, revenus de capitaux mobiliers (impots.gouv.fr)](https://impots.gouv.fr/sites/default/files/formulaires/2777-sd/2025/2777-sd_5080.pdf)
- [L'état récapitulatif TVA (Douane)](https://www.douane.gouv.fr/fiche/letat-recapitulatif-tva)
- [Enquête EMEBI (Douane)](https://www.douane.gouv.fr/fiche/reglementation-sur-la-reponse-lenquete-mensuelle-statistique-sur-les-echanges-de-biens-intra)
- [Page illustrée « Cabinet comptable, écran par écran », maquettes et dossier d'essai](https://claude.ai/artifact/MNWcFhweESPMRQy9QXPdHX)
- [Maquette unique interactive](https://claude.ai/artifact/9a4vitQER6WXboWcqbcGD3) « Piliqi · maquette unique » : le Cabinet Exemple et sept clients, les deux espaces reliés (section 4.6)
- [Code pénal, articles R. 321-1 à R. 321-8 : revendeurs d'objets mobiliers (Légifrance)](https://www.legifrance.gouv.fr/codes/section_lc/LEGITEXT000006070719/LEGISCTA000006181789/)
- [Vente de biens d'occasion par des professionnels (Service-public)](https://entreprendre.service-public.gouv.fr/vosdroits/F39552)
- [Devenir brocanteur, antiquaire ou ouvrir un dépôt-vente (Service-public)](https://entreprendre.service-public.gouv.fr/vosdroits/F23207)
- [Modèle de registre d'objets mobiliers (Service-public)](https://entreprendre.service-public.gouv.fr/vosdroits/R76263)
- [Formulaire cerfa n° 11733\*02, déclaration préalable (Service-public)](https://www.formulaires.service-public.gouv.fr/gf/cerfa_11733_02.do)
- [Déclaration des revendeurs d'objets mobiliers en ligne (Démarches simplifiées)](https://demarche.numerique.gouv.fr/commencer/revendeurs-objets-mobiliers)
- [Démarrer la vente de biens d'occasion, foire aux questions de décembre 2025 (Direction générale des Entreprises)](https://www.entreprises.gouv.fr/files/files/Publications/2025/autres-publications/2025%2012%20-%20Foire%20aux%20Questions%20-%20D%C3%A9marrer%20la%20vente%20de%20biens%20d%27occasion%20%28VF%29.pdf)
- [Question écrite n° 8646 sur le registre tenu par logiciel (Assemblée nationale)](https://www.assemblee-nationale.fr/dyn/13/questions/QANR5L13QE8646)
- [Plafond des paiements en espèces, art. D. 112-3 du code monétaire et financier (BOFiP)](https://bofip.impots.gouv.fr/doctrine/BOI-CF-CPF-30-30)
- [Tenir un livre de police pour les métaux précieux (Douane)](https://www.douane.gouv.fr/demarche/tenir-un-livre-de-police)

# Base de données de PILIQI

Une fiche par table : 297 tables. Une fiche dit le niveau de la table, sa partie dans le plan, son rôle, les règles qu'elle suit, ses droits, ses colonnes, ses unicités, ses contrôles, ses index, ce qui s'y fige et ses déclencheurs. Une règle de `.claude/rules/` prime toujours sur une fiche (`commun/tables-de-la-base`).

- `0-lire-une-fiche.md` : la forme d'une fiche, et ce que le programme ajoute de lui-même à chaque table.
- `0-ordre-de-creation.tsv` : l'ordre de création des tables, le lot de chacune (`cahier/5`, 3.2) et les clés qui se posent après.
- `0-fonctions-de-la-base.md` et `0-declencheurs.tsv` : les fonctions de la base et ce que refuse chaque déclencheur, à écrire et à essayer dans le lot de leur table.
- `outils/tables_sql.py` : contrôle les fiches, écrit `base.sql` et l'essaie sur PostgreSQL 18 ; `outils/tables_ordre.py` : écrit l'ordre de création.

Colonne « Rang » : place dans l'ordre de création. Colonne « Lot » : lot du plan de construction qui crée la table.

## Société, établissements et vérification

| Table | Niveau | Partie | Lot | Rang | Rôle |
| --- | --- | --- | --- | --- | --- |
| [`affectations`](affectations.md) | Société et établissement | `etablissement/equipe-de-l-etablissement` | L04 | 71 | l'accès d'un compte à un établissement, ou à tous (établissement vide), avec le rôle d'un compte de membre ; ses cases sont dans autorisations_affectations. |
| [`autorisations_affectations`](autorisations_affectations.md) | Société et établissement | `etablissement/equipe-de-l-etablissement` | L04 | 77 | une ligne par case d'établissement cochée à une affectation ; décocher supprime la ligne. |
| [`autorisations_societe`](autorisations_societe.md) | Société | `societe/comptes` | L04 | 79 | une ligne par autorisation de société cochée à un administrateur ; décocher supprime la ligne. |
| [`codes_du_site`](codes_du_site.md) | Site (globale) | `commun/veille-et-mises-a-jour` | L09 | 5 | les codes publics que PILIQI lit : codes d'activité des deux nomenclatures, codes de la facture électronique et de l'e-reporting. |
| [`etablissements`](etablissements.md) | Société | `societe/etablissements` | L03 | 33 | un établissement d'une société (un SIRET), avec son adresse, ses activités et ses paramètres locaux ; la ligne naît par `creer_une_societe` ou `creer_un_etablissement`, qui la rendent : son identifiant ne peut figurer d'avance parmi les établissements où écrire du contexte. |
| [`periodes_activite`](periodes_activite.md) | Établissement | `societe/etablissements` | L11 | 157 | chaque période où un établissement est ouvert, de sa création ou d'une réouverture à sa fermeture ; elle compte les établissements de l'abonnement et suit une cession. |
| [`postes_reconnus`](postes_reconnus.md) | Établissement | `etablissement/postes-reconnus` | L07 | 163 | un navigateur reconnu d'un établissement, seul endroit où un compte s'ouvre avec son identifiant pour mot de passe. |
| [`referentiel_autorisations_etablissement`](referentiel_autorisations_etablissement.md) | Site (globale) | `etablissement/equipe-de-l-etablissement` | L49 | 21 | la liste fermée des cases qui se cochent : à un compte dans un établissement, à un administrateur pour la société, à un comptable pour son client, et les partages d'un dossier. |
| [`regimes_tva_societe`](regimes_tva_societe.md) | Société | `societe/parametres-fiscaux` | L10 | 170 | les réglages fiscaux datés de la société, une ligne par réglage et par date d'effet ; une saisie fausse s'annule par une ligne d'annulation. |
| [`sirets_etablissements`](sirets_etablissements.md) | Société et établissement | `societe/etablissements` | L11 | 51 | chaque SIRET réservé par un établissement d'une société validée, l'actuel et ceux d'avant un déménagement. |
| [`societes`](societes.md) | Racine | `societe/identite` | L03 | 32 | une ligne par inscription d'un SIREN, entreprise ou cabinet d'expertise comptable ; toutes les données d'une société s'y rattachent. |
| [`taux_tva_territoires`](taux_tva_territoires.md) | Site (globale) | `societe/parametres-fiscaux` | L16 | 26 | les taux de TVA de chaque territoire et de chaque pays de l'Union, et les taux de la TGCA de Saint-Martin, avec leurs dates. |
| [`transmissions_propriete`](transmissions_propriete.md) | Société | `societe/comptes` | L12 | 208 | une demande de transmission de la propriété, du propriétaire ou d'un transfert forcé de l'éditeur, et son issue. |
| [`users`](users.md) | Société | `societe/comptes` | L04 | 66 | un compte d'une société, avec son identifiant de connexion, son mot de passe, sa double authentification et ses préférences. |
| [`verifications_documents`](verifications_documents.md) | Société | `societe/parametres-fiscaux` | L10 | 217 | « C'est vérifié » sur les documents émis depuis la date d'effet passée d'un réglage fiscal ou d'une version des règles, que l'« À faire » listait. |
| [`versions_des_regles`](versions_des_regles.md) | Site (globale) | `commun/veille-et-mises-a-jour` | L06 | 30 | les versions des règles fiscales de PILIQI, leurs changements datés (taux, seuils, motifs, mentions), et les versions des conditions générales. |

## Comptes, connexion et tables communes

| Table | Niveau | Partie | Lot | Rang | Rôle |
| --- | --- | --- | --- | --- | --- |
| [`actions_traitees`](actions_traitees.md) | Établissement | `commun/demandes-repetees` | L08 | 69 | le jeton de chaque demande déjà enregistrée dans un établissement, pour rendre le même résultat quand elle se répète. |
| [`actions_traitees_editeur`](actions_traitees_editeur.md) | Éditeur | `commun/demandes-repetees` | L84 | 16 | le jeton de chaque geste d'un opérateur de l'éditeur déjà enregistré, pour rendre le même résultat quand il se répète. |
| [`actions_traitees_societe`](actions_traitees_societe.md) | Société | `commun/demandes-repetees` | L08 | 70 | le jeton de chaque demande déjà enregistrée dans l'espace de la société, dans celui du cabinet ou par son comptable, pour rendre le même résultat quand elle se répète. |
| [`appareils_de_confiance`](appareils_de_confiance.md) | Société | `acces/connexion` | L07 | 72 | un appareil personnel où un compte ne redonne pas le code de sa double authentification pendant trente jours. |
| [`codes_confirmation`](codes_confirmation.md) | Société | `societe/verification` | L09 | 169 | un courrier recommandé et son code à usage unique, pour vérifier la société, qui le demande en s'abonnant, ou pour une procédure de l'éditeur. |
| [`codes_de_secours`](codes_de_secours.md) | Société | `acces/connexion` | L07 | 86 | un des dix codes à usage unique qui remplacent l'application d'authentification d'un compte. |
| [`demandes_inscription`](demandes_inscription.md) | Site (globale) | `acces/inscription` | L09 | 6 | une demande d'inscription d'une société qui attend que son lien soit suivi, avant toute société. |
| [`ecarts_sirene`](ecarts_sirene.md) | Société et établissement | `societe/verification` | L09 | 101 | un écart relevé au répertoire Sirene après la validation, montré une seule fois jusqu'à « C'est vérifié ». |
| [`echanges_interfaces`](echanges_interfaces.md) | Société et établissement | `societe/verification` | L09 | 38 | un échange avec un service extérieur, appel de PILIQI ou notification reçue, avec sa réponse. |
| [`journal_audit`](journal_audit.md) | Société et établissement | `commun/emails-audit-et-fichiers` | L05 | 133 | une entrée du journal d'audit d'une société ou d'un cabinet, chaînée par établissement ou par société et par catégorie. |
| [`notifications`](notifications.md) | Société et établissement | `commun/cloche` | L08 | 151 | une notification d'un compte, montrée par sa cloche et en carte dans l'espace où elle se lit. |
| [`pieces_verification`](pieces_verification.md) | Société | `societe/verification` | L09 | 161 | un fichier déposé pour qu'un opérateur de l'éditeur examine une inscription qui n'a pas reçu son courrier. |
| [`tetes_journal_audit`](tetes_journal_audit.md) | Société et établissement | `commun/emails-audit-et-fichiers` | L05 | 53 | la dernière entrée de chaque chaîne du journal d'audit, ligne que verrouille le geste qui en ajoute une. |
| [`traces_audit`](traces_audit.md) | Société et établissement | `commun/emails-audit-et-fichiers` | L05 | 206 | l'adresse IP et le navigateur d'une entrée du journal d'audit, rangés à part de son contenu signé. |
| [`verifications_societe`](verifications_societe.md) | Société et établissement | `societe/verification` | L09 | 65 | un contrôle de la société ou d'un de ses établissements dans un registre public, ou l'examen de ses pièces par l'éditeur, avec son résultat. |

## Clients, produits, services, fournisseurs

| Table | Niveau | Partie | Lot | Rang | Rôle |
| --- | --- | --- | --- | --- | --- |
| [`categories_produits`](categories_produits.md) | Établissement | `etablissement/produits` | L78 | 35 | catégorie des produits, des articles fabriqués et des services de l'établissement, ou modèle qui regroupe les tailles et les couleurs d'un même produit. |
| [`clients`](clients.md) | Établissement | `etablissement/clients` | L13 | 122 | fiche d'un client de l'établissement, particulier ou professionnel, ou son client comptoir ; dans un cabinet, fiche née du dossier d'un client lié. |
| [`consultations_vies`](consultations_vies.md) | Établissement | `etablissement/clients` | L13 | 123 | chaque interrogation de VIES sur le n° de TVA d'un client, preuve d'une facture exonérée émise le même jour. |
| [`engagements_clients`](engagements_clients.md) | Établissement | `etablissement/clients` | L13 | 126 | engagement qu'un client professionnel remet à l'établissement (comptabiliser en stock les biens achetés à Saint-Martin, ou attestation annuelle d'opérateur de travaux), et l'annulation d'un engagement noté par erreur. |
| [`fiches_stock`](fiches_stock.md) | Établissement | `etablissement/produits` | L78 | 113 | fiche de comptage ou de casse de l'établissement, seul document par lequel son stock s'ajuste à la main. |
| [`fournisseurs`](fournisseurs.md) | Société | `societe/fournisseurs` | L14 | 117 | fiche d'un fournisseur de la société, proposée dans chacun de ses établissements, avec son contact. |
| [`imports_fournisseurs`](imports_fournisseurs.md) | Société | `societe/fournisseurs` | L78 | 129 | import d'un fichier de fournisseurs dans l'espace de la société, avec son état, ses comptes de lignes et son fichier. |
| [`lignes_fiche_stock`](lignes_fiche_stock.md) | Établissement | `etablissement/produits` | L78 | 267 | produit compté ou sorti par une fiche de stock, avec sa quantité, puis l'écart, le coût et la TVA que fige la validation. |
| [`lignes_import_fournisseurs`](lignes_import_fournisseurs.md) | Société | `societe/fournisseurs` | L78 | 139 | ligne lue dans un fichier de fournisseurs, avec son contrôle et son choix dans l'aperçu. |
| [`mouvements_stock`](mouvements_stock.md) | Établissement | `etablissement/produits` | L17 | 277 | grand livre du stock : chaque entrée, sortie ou correction de coût d'un produit, le document qui la justifie, et la quantité, la valeur et le coût moyen du produit après elle. |
| [`pieces_fiche_stock`](pieces_fiche_stock.md) | Établissement | `etablissement/produits` | L78 | 227 | fichier reçu d'un établissement hors des achats et du livre de police : pièce d'une fiche de stock, d'une preuve d'opération, d'un bordereau de détaxe, d'un chantier, d'un engagement d'un client ou d'une certification, et logo de l'établissement. |
| [`pieces_jointes_fournisseurs`](pieces_jointes_fournisseurs.md) | Société | `societe/fournisseurs` | L79 | 160 | document de la fiche d'un fournisseur, lu et écrit dans le seul espace de la société : RIB reçu, attestation, conditions générales, catalogue. |
| [`prix_de_vente`](prix_de_vente.md) | Établissement | `etablissement/produits` | L19 | 271 | chaque prix de vente qu'un produit, un article fabriqué ou un objet d'occasion a eu, avec sa date, son auteur et son origine. |
| [`produits`](produits.md) | Établissement | `etablissement/produits` | L17 | 264 | fiche d'un produit acheté pour la revente, d'un article fabriqué ou préparé par l'entreprise, ou d'un objet d'occasion, avec son prix, son stock et son coût moyen. |
| [`rib_fournisseurs`](rib_fournisseurs.md) | Société | `societe/fournisseurs` | L79 | 189 | comptes bancaires d'un fournisseur, celui en cours, celui à confirmer et ceux remplacés ou refusés, lus et écrits dans le seul espace de la société. |
| [`services`](services.md) | Établissement | `etablissement/services` | L15 | 50 | fiche d'un service vendu par l'établissement, avec son prix de référence, son taux et ce qui décide de sa TVA et de ses mentions. |
| [`totaux_ajustements_stock_jour`](totaux_ajustements_stock_jour.md) | Établissement | `etablissement/produits` | L78 | 56 | quantités, valeur HT et TVA à reverser des fiches de stock validées d'un jour, par nature et par motif, tenues dans la transaction de chaque validation et recomptées chaque nuit. |
| [`totaux_stock_jour`](totaux_stock_jour.md) | Établissement | `etablissement/produits` | L17 | 61 | valeur du stock de l'établissement à la fin de chaque jour qui a un mouvement, et ses objets d'occasion, tenus dans la transaction de chaque mouvement et recomptés chaque nuit. |
| [`unites_produits`](unites_produits.md) | Établissement | `etablissement/produits` | L78 | 64 | unité de vente des produits et des articles fabriqués de l'établissement, avec son code de la facture électronique. |

## Achats, stock et livre de police

| Table | Niveau | Partie | Lot | Rang | Rôle |
| --- | --- | --- | --- | --- | --- |
| [`avoirs_fournisseur`](avoirs_fournisseur.md) | Établissement | `etablissement/avoirs-fournisseur` | L18 | 238 | avoir d'un fournisseur sur une facture d'achat validée : il sort du stock ce qui est retourné, ou rend un montant sans retour, et baisse la TVA déductible au mois de la note d'avoir. |
| [`commandes_fournisseur`](commandes_fournisseur.md) | Établissement | `etablissement/commandes-aux-fournisseurs` | L93 | 118 | commande préparée pour un fournisseur puis envoyée par e-mail, suivie jusqu'à sa réception par les achats validés ; elle ne fait ni stock, ni TVA, ni écriture, ni total. |
| [`consultations_livre`](consultations_livre.md) | Établissement | `etablissement/livre-de-police` | L42 | 240 | journal des consultations du livre de police : qui a lu quoi, à l'instant où la ligne se crée, et sur quel poste ; écrit par une fonction de la base à chaque lecture, même en lecture seule. |
| [`contrats_depot`](contrats_depot.md) | Établissement | `etablissement/livre-de-police` | L44 | 241 | contrat d'un dépôt inscrit au livre de police : ses conditions, figées et chaînées, puis l'état courant du dépôt, que tiennent la vente, l'avoir, le règlement, la restitution, la casse, le retour à l'établissement et la prolongation. |
| [`declarations_prealables`](declarations_prealables.md) | Société | `societe/stock-et-occasions` | L42 | 97 | déclaration préalable de la société à la préfecture, avec son récépissé, exigée avant d'ouvrir un premier livre de police ; un nouveau récépissé remplace l'ancien, qui reste dans l'historique. |
| [`factures_achat`](factures_achat.md) | Établissement | `etablissement/factures-d-achat` | L17 | 242 | facture d'achat de marchandises de l'établissement, saisie, importée d'une facture reçue, ou née du livre de police ou d'un dépôt vendu ; sa validation entre le stock ; la facture d'un transporteur ou d'un transitaire s'y rattache à celle des marchandises. |
| [`fichiers_en_controle`](fichiers_en_controle.md) | Établissement | `etablissement/factures-d-achat` | L79 | 273 | fichier envoyé dans un établissement, tenu hors de toute pièce, lisible par personne, jusqu'à la fin de ses contrôles, puis jusqu'à ce qu'il rejoigne sa pièce. |
| [`imports_fichiers`](imports_fichiers.md) | Établissement | `etablissement/inventaire-d-ouverture` | L78 | 121 | import d'un fichier de clients, de services, d'articles fabriqués ou d'un inventaire d'ouverture dans un établissement, avec son état, ses comptes de lignes et son fichier. |
| [`inventaires_ouverture`](inventaires_ouverture.md) | Établissement | `etablissement/inventaire-d-ouverture` | L19 | 131 | stock existant au démarrage d'un établissement, avec son coût, sans TVA ni fournisseur ; sa validation crée ses produits et entre leur stock. |
| [`lignes_achat`](lignes_achat.md) | Établissement | `etablissement/factures-d-achat` | L17 | 260 | ligne d'une facture d'achat : produit suivi en stock, connu ou à créer à la validation, objet d'occasion du livre de police, lot d'occasion d'un professionnel, ou frais d'approche. |
| [`lignes_avoir_fournisseur`](lignes_avoir_fournisseur.md) | Établissement | `etablissement/avoirs-fournisseur` | L18 | 263 | ce qu'un avoir fournisseur rend d'une ligne d'achat : une quantité, un montant HT sans retour, la part d'un lot pas encore inscrite au livre, ou un objet de ce lot ; la désignation, l'unité et le taux se lisent sur la ligne d'achat. |
| [`lignes_commande`](lignes_commande.md) | Établissement | `etablissement/commandes-aux-fournisseurs` | L93 | 259 | ligne d'une commande à un fournisseur : un produit suivi en stock ou un texte libre, sa quantité, son prix indicatif et ce que les achats validés en ont reçu. |
| [`lignes_import_fichier`](lignes_import_fichier.md) | Établissement | `etablissement/inventaire-d-ouverture` | L78 | 138 | ligne lue dans un fichier importé dans un établissement, avec son contrôle et son choix dans l'aperçu. |
| [`lignes_inventaire_ouverture`](lignes_inventaire_ouverture.md) | Établissement | `etablissement/inventaire-d-ouverture` | L19 | 268 | produit suivi en stock à créer par un inventaire d'ouverture, avec sa quantité et son coût ; dans un établissement « Objets d'occasion », objet déjà en stock avec son numéro dans l'ancien livre de police. |
| [`livres_police`](livres_police.md) | Établissement | `etablissement/livre-de-police` | L42 | 140 | livre de police d'un établissement « Objets d'occasion », ouvert à la création de la ligne, avec la tête de sa chaîne d'empreintes ; clos, il ne reçoit plus de rachat, mais encore les mentions et les règlements de ses lignes. |
| [`mentions_rachat`](mentions_rachat.md) | Établissement | `etablissement/livre-de-police` | L42 | 276 | mention datée sous une ligne du livre de police : complément, pièce de correction, ou geste qui touche l'objet ou le dépôt ; elle est la seule façon de compléter ou de corriger une ligne. |
| [`objets_rachetes`](objets_rachetes.md) | Établissement | `etablissement/livre-de-police` | L42 | 262 | objet d'une inscription au livre de police, avec son numéro d'ordre, sa description, sa part du prix et, pour un dépôt, ses conditions de vente ; il ne change jamais et devient un produit d'occasion. |
| [`pieces_fournisseur`](pieces_fournisseur.md) | Établissement | `etablissement/factures-d-achat` | L17 | 243 | fichier de la pièce d'une facture d'achat ou d'un avoir fournisseur, ou document joint à côté d'elle. |
| [`pieces_rachat`](pieces_rachat.md) | Établissement | `etablissement/livre-de-police` | L42 | 278 | fichier joint à une ligne du livre de police (photo d'un objet, bon de rachat, contrat de dépôt ou restitution signés) ou au livre (récépissé de la déclaration d'un déménagement) ; jamais une copie de pièce d'identité. |
| [`presentations_livre`](presentations_livre.md) | Établissement | `etablissement/livre-de-police` | L42 | 165 | présentation du livre de police à l'autorité, avec le PDF remis et le résultat du contrôle de sa chaîne ; écrite par une fonction de la base, même dans une société suspendue, un établissement fermé ou cédé et un livre clos. |
| [`rachats`](rachats.md) | Établissement | `etablissement/livre-de-police` | L42 | 261 | inscription au livre de police, au moment où la ligne se crée : achat, reprise, échange, don ou dépôt d'un à vingt objets, avec l'identité de la personne qui vend ou qui dépose ; elle ne change jamais, hors l'effacement de cette identité. |
| [`taux_factures_achat`](taux_factures_achat.md) | Établissement | `etablissement/factures-d-achat` | L17 | 244 | base et TVA de chaque taux d'une facture d'achat ou d'un avoir fournisseur, telles que les écrit la pièce. |
| [`totaux_a_payer`](totaux_a_payer.md) | Établissement | `etablissement/factures-d-achat` | L17 | 55 | total des achats à payer d'un établissement par jour d'échéance, tenu dans la transaction de chaque validation, avoir, affectation d'une opération de banque, paiement noté et son retrait, espèces ou reprise qui règlent le lot d'un professionnel et leur contre-passation, et recompté chaque nuit ; un achat payé n'y compte plus. |
| [`totaux_achats_jour`](totaux_achats_jour.md) | Établissement | `etablissement/factures-d-achat` | L17 | 197 | achats validés et avoirs fournisseur émis d'un jour par fournisseur, leur TVA déductible par taux, et le prix d'achat des objets entrés sur la marge, ou retirés d'elle, par taux du bien neuf ; tenus dans la transaction qui les change et recomptés chaque nuit. |
| [`totaux_depots_jour`](totaux_depots_jour.md) | Établissement | `etablissement/livre-de-police` | L44 | 57 | mouvements et état du dépôt-vente d'un établissement pour un jour, tenus dans la transaction de chaque réception, vente, avoir, règlement, restitution, casse et retour d'un objet à l'établissement, et recomptés chaque nuit ; un jour sans ligne garde l'état du jour précédent. |
| [`totaux_pieces_jour`](totaux_pieces_jour.md) | Établissement | `etablissement/factures-d-achat` | L17 | 60 | nombre de pièces comptables d'un jour par nature, et de celles sans leur fichier, pour l'indicateur « À vérifier » du comptable ; tenus dans la transaction qui fait la pièce ou joint son fichier, et recomptés chaque nuit. |

## Devis, avoirs et totaux des ventes

| Table | Niveau | Partie | Lot | Rang | Rôle |
| --- | --- | --- | --- | --- | --- |
| [`avoirs`](avoirs.md) | Établissement | `etablissement/avoirs` | L23 | 229 | avoir émis, qui corrige des lignes de factures ou de tickets et donne un crédit au client ; celui du client comptoir est un bon d'avoir. |
| [`devis`](devis.md) | Établissement | `etablissement/devis` | L25 | 223 | devis de l'établissement, version par version, du brouillon à sa transformation, avec l'identité, les cases et les totaux que l'émission fige. |
| [`envois_documents`](envois_documents.md) | Établissement | `etablissement/relances` | L27 | 230 | envoi par e-mail d'un document de l'établissement, d'une relance ou d'un rappel, avec son PDF joint et son état de remise. |
| [`liens_des_devis`](liens_des_devis.md) | Établissement | `etablissement/lien-du-devis` | L25 | 232 | lien de réponse d'un envoi de devis ou de contrat de location, réponse du client en ligne ou notée par l'établissement, et rétractation, chacune écrite une seule fois. |
| [`lignes_avoir`](lignes_avoir.md) | Établissement | `etablissement/avoirs` | L23 | 258 | ligne d'un avoir : ce qu'il rend d'une ligne de facture ou de ticket, ou d'un reçu d'acompte. |
| [`lignes_devis`](lignes_devis.md) | Établissement | `etablissement/devis` | L25 | 265 | ligne d'un devis, calculée une seule fois comme une ligne de facture, sans débours, taxe de séjour ni acompte. |
| [`paniers_caisse`](paniers_caisse.md) | Établissement | `etablissement/caisse` | L24 | 156 | panier en cours d'un vendeur, ou panier et table mis en attente, qui ne réserve aucun stock et ne fige aucun prix. |
| [`totaux_avoirs_ouverts`](totaux_avoirs_ouverts.md) | Établissement | `etablissement/avoirs` | L23 | 237 | crédit d'avoir qui reste à utiliser, par bon d'avoir et par client, écrit dans la transaction de chaque avoir, utilisation et remboursement. |

## Factures

| Table | Niveau | Partie | Lot | Rang | Rôle |
| --- | --- | --- | --- | --- | --- |
| [`bordereaux_detaxe`](bordereaux_detaxe.md) | Établissement | `etablissement/factures` | L21 | 80 | bordereau de détaxe d'un ou de plusieurs tickets, avec son visa et la régularisation de TVA, ou son annulation, chacun écrit une seule fois. |
| [`etats_preuve_facture`](etats_preuve_facture.md) | Établissement | `etablissement/factures` | L23 | 231 | état des preuves d'une facture exonérée, à part de la facture, qui ne change plus. |
| [`factures`](factures.md) | Établissement | `etablissement/factures` | L21 | 224 | ticket ou facture de l'établissement, du brouillon à l'émission, avec l'identité, les mentions et les totaux que l'émission fige. |
| [`lignes_facture`](lignes_facture.md) | Établissement | `etablissement/factures` | L21 | 266 | ligne d'un ticket ou d'une facture, calculée une seule fois, en centimes, et reprise telle quelle par les avoirs, les totaux, les clôtures et la TVA. |
| [`lignes_modele_repete`](lignes_modele_repete.md) | Établissement | `etablissement/factures` | L98 | 269 | ligne d'un modèle répété, au prix de la fiche ou au prix fixé. |
| [`modeles_repetes`](modeles_repetes.md) | Établissement | `etablissement/factures` | L98 | 149 | modèle d'une facture qui revient, qui prépare un brouillon à chaque date prévue. |
| [`preparations_modele_repete`](preparations_modele_repete.md) | Établissement | `etablissement/factures` | L98 | 164 | préparation du brouillon d'un modèle répété pour une date prévue ; la facture la désigne, et un brouillon supprimé ne se prépare plus. |
| [`preuves_operation`](preuves_operation.md) | Établissement | `etablissement/factures` | L21 | 226 | preuve d'export ou de livraison d'une facture exonérée, ou annulation d'une preuve notée par erreur. |
| [`reprises_totaux`](reprises_totaux.md) | Établissement | `etablissement/tableau-de-bord` | L91 | 46 | écart trouvé par le contrôle de la nuit dans un total de l'établissement, et sa reprise, que dit pendant 30 jours la page qui montre ce total. |
| [`reprises_totaux_societe`](reprises_totaux_societe.md) | Société | `etablissement/tableau-de-bord` | L91 | 47 | écart trouvé par le contrôle de la nuit dans un total de la société, et sa reprise, que dit pendant 30 jours la page qui montre ce total. |
| [`sequences_documents`](sequences_documents.md) | Établissement | `etablissement/factures` | L21 | 48 | dernier numéro donné de chaque série de numérotation de l'établissement, année par année, sans trou. |
| [`tickets_bordereau_detaxe`](tickets_bordereau_detaxe.md) | Établissement | `etablissement/factures` | L21 | 236 | ticket que désigne un bordereau de détaxe, dans un seul bordereau non annulé. |
| [`totaux_clients_jour`](totaux_clients_jour.md) | Établissement | `etablissement/factures` | L21 | 198 | ventes à un client en un jour, avoirs déduits, écrites à l'émission. |
| [`totaux_produits_jour`](totaux_produits_jour.md) | Établissement | `etablissement/factures` | L21 | 272 | ventes d'un produit en un jour, avoirs déduits, écrites à l'émission. |
| [`totaux_ventes_jour`](totaux_ventes_jour.md) | Établissement | `etablissement/factures` | L91 | 205 | ventes d'un vendeur en un jour, avoirs déduits, écrites dans la transaction qui émet chaque ticket, facture et avoir. |
| [`totaux_ventes_taux_jour`](totaux_ventes_taux_jour.md) | Établissement | `etablissement/factures` | L91 | 62 | bases et TVA des ventes d'un jour par territoire, taux et nature, avoirs déduits, avec les encaissements des services ; le prorata de déduction s'y lit. |

## Paiements et paiement en ligne

| Table | Niveau | Partie | Lot | Rang | Rôle |
| --- | --- | --- | --- | --- | --- |
| [`clotures_caisse_personnelles`](clotures_caisse_personnelles.md) | Établissement | `etablissement/les-caisses` | L24 | 83 | caisse d'un compte qui vend, de son ouverture à sa fermeture ; ses montants se calculent une seule fois, à la fermeture, depuis ses pièces, et font son relevé. |
| [`clotures_caisse_personnelles_paiements`](clotures_caisse_personnelles_paiements.md) | Établissement | `etablissement/les-caisses` | L42 | 239 | pièce d'une caisse personnelle, écrite dans la transaction de cette pièce : une vente ou un paiement de toute sorte ; chaque pièce n'est que dans une caisse. |
| [`commissions_paiement_en_ligne`](commissions_paiement_en_ligne.md) | Établissement | `etablissement/lien-de-paiement` | L83 | 252 | commission de PILIQI sur un paiement réussi par un lien, retenue par Stripe et facturée le mois suivant ; elle reste due quoi que devienne le paiement. |
| [`comptes_paiement_en_ligne`](comptes_paiement_en_ligne.md) | Société et établissement | `societe/integrations` | L82 | 37 | compte Stripe que la société connecte à PILIQI ; celui de la société, dont se servent ses établissements, ou celui d'un seul établissement quand la ligne en porte un. |
| [`connexions_stripe_en_cours`](connexions_stripe_en_cours.md) | Société et établissement | `societe/integrations` | L82 | 92 | connexion d'un compte Stripe commencée par le propriétaire et attendue au retour de Stripe, pour la société ou, quand la ligne en porte un, pour un seul établissement ; elle sert une seule fois. |
| [`liens_paiement`](liens_paiement.md) | Établissement | `etablissement/lien-de-paiement` | L82 | 225 | lien public par lequel le client paie une facture en ligne, de sa création à sa fermeture ; une facture n'a qu'un lien ouvert. |
| [`lignes_recu_paiement`](lignes_recu_paiement.md) | Établissement | `etablissement/paiements` | L22 | 233 | ligne imprimée d'un reçu : une facture réglée, avec ce qui en restait dû ce jour-là, ou, sur un reçu d'acompte, une part par nature, taux et régime avec sa TVA. |
| [`paiement_allocations`](paiement_allocations.md) | Établissement | `etablissement/paiements` | L22 | 279 | part d'un paiement ou d'un crédit d'avoir imputée sur une facture ou un ticket ; ce qui s'annule s'écrit par une ligne opposée. |
| [`paiements`](paiements.md) | Établissement | `etablissement/paiements` | L22 | 282 | chaque somme reçue ou rendue par l'établissement, signée et chaînée : encaissement, remboursement noté, remboursement d'une détaxe, dépôt de garantie reçu, rendu ou gardé en indemnité, paiement d'un rachat, règlement d'un déposant ; une erreur se corrige par une contre-passation, ligne opposée liée à la première. |
| [`paiements_en_ligne`](paiements_en_ligne.md) | Établissement | `etablissement/paiement-en-ligne` | L82 | 288 | passage d'un client sur la page de paiement de Stripe depuis un lien, avec ce qui s'y est payé, sa contestation et le versement qui le porte. |
| [`recus_paiement`](recus_paiement.md) | Établissement | `etablissement/paiements` | L22 | 228 | reçu numéroté remis au client pour un paiement, une contre-passation, un remboursement, un acompte ou une indemnité gardée sur un dépôt ; un reçu d'acompte suit aussi ce qui reste à imputer sur la facture finale, et ce qui y redevient dû après un impayé. |
| [`reglages_dates`](reglages_dates.md) | Établissement | `etablissement/reglages-de-la-caisse` | L22 | 173 | valeur datée d'un réglage de l'établissement (fond de caisse, remise de fidélité, barème du prix de vente, ses paliers et leurs mots-clés) ; la valeur en vigueur un jour est la dernière ajoutée parmi celles dont la date d'effet ne dépasse pas ce jour, un barème valant avec ses seuls paliers, enregistrés dans l'ordre de la liste, que donne leur id. |
| [`remboursements_signales`](remboursements_signales.md) | Établissement | `etablissement/paiement-en-ligne` | L82 | 289 | remboursement que la société a fait chez Stripe d'un paiement en ligne, signalé à PILIQI, qui prépare sa note sans rien enregistrer d'autre. |
| [`totaux_a_encaisser`](totaux_a_encaisser.md) | Établissement | `etablissement/paiements` | L22 | 196 | total des factures, et des acomptes redevenus dus sur leur reçu, à encaisser d'un établissement, par vendeur, jour d'échéance et nature, tenu dans la transaction de chaque émission, paiement, contre-passation et imputation, et recompté chaque nuit ; le retard se calcule à la lecture. |
| [`totaux_encaissements_jour`](totaux_encaissements_jour.md) | Établissement | `etablissement/paiements` | L22 | 199 | encaissements d'un établissement par jour, vendeur et mode, chaque sorte à part, tenus dans la transaction de chaque paiement, contre-passation, imputation d'un crédit, remboursement noté et geste d'un dépôt, et recomptés chaque nuit. |
| [`versements_prestataire`](versements_prestataire.md) | Société et établissement | `etablissement/paiement-en-ligne` | L82 | 296 | versement de Stripe à la banque de la société, avec ce qu'il porte, jusqu'à son rapprochement d'une opération de banque ; la ligne porte l'établissement quand le compte Stripe est le sien. |

## Caisse et registre sécurisé

| Table | Niveau | Partie | Lot | Rang | Rôle |
| --- | --- | --- | --- | --- | --- |
| [`adresses_reception_pdp`](adresses_reception_pdp.md) | Établissement | `societe/facture-electronique` | L38 | 91 | une adresse de l'annuaire de la facture électronique qui mène à un établissement : son adresse SIREN_SIRET ou un de ses codes de routage. |
| [`archives_fiscales`](archives_fiscales.md) | Établissement | `etablissement/caisse-securisee` | L26 | 85 | l'archive signée d'un exercice clos de la caisse. |
| [`clotures_caisse`](clotures_caisse.md) | Établissement | `etablissement/clotures-de-caisse` | L21 | 82 | la clôture d'une journée, le ticket Z, avec ses totaux calculés une seule fois ; leur détail par rubrique, par taux et par mode est dans `lignes_cloture`. |
| [`clotures_periodes`](clotures_periodes.md) | Établissement | `etablissement/clotures-de-caisse` | L26 | 84 | la clôture d'un mois ou d'un exercice de l'établissement, somme de ses clôtures du jour ; son détail par rubrique, par taux et par mode est dans `lignes_cloture`. |
| [`connexions_pdp`](connexions_pdp.md) | Société | `societe/facture-electronique` | L38 | 90 | une connexion de la société à la plateforme agréée SUPER PDP, avec l'accord formel que celle-ci rend ; une reconnexion est une autre ligne. |
| [`enregistrements_fiscaux`](enregistrements_fiscaux.md) | Établissement | `etablissement/caisse-securisee` | L20 | 280 | une ligne du registre signé de l'établissement, numérotée et chaînée dans sa suite. |
| [`evenements_transmission_pdp`](evenements_transmission_pdp.md) | Société et établissement | `societe/facture-electronique` | L39 | 247 | un statut reçu de la plateforme agréée ou envoyé par PILIQI, un rapport de validation, un accusé ou un incident d'une transmission. |
| [`lignes_cloture`](lignes_cloture.md) | Établissement | `etablissement/clotures-de-caisse` | L24 | 136 | un montant d'une clôture du jour, du mois ou de l'exercice, par rubrique et par taux ou par mode, avec son grand total perpétuel. |
| [`telechargements_documents`](telechargements_documents.md) | Société | `etablissement/telecharger-les-documents` | L28 | 191 | un fichier préparé en arrière-plan pour qui le demande : documents d'une période, ZIP du mois de « Ventes et achats » ou export du journal d'audit. |
| [`tetes_registre_fiscal`](tetes_registre_fiscal.md) | Établissement | `etablissement/caisse-securisee` | L20 | 54 | la dernière ligne de chaque suite du registre signé d'un établissement, ligne que verrouille le geste qui en ajoute une. |
| [`traces_evenements`](traces_evenements.md) | Établissement | `etablissement/caisse-securisee` | L20 | 281 | l'adresse IP et le navigateur d'un événement du registre signé, rangés à part de son contenu signé. |
| [`transmissions_pdp`](transmissions_pdp.md) | Société et établissement | `societe/facture-electronique` | L39 | 245 | un dépôt à la plateforme agréée (document, opération internationale, journée ou période d'e-reporting), dont l'uuid est la référence, ou une facture reçue d'elle. |

## Hébergement, chantiers et location

| Table | Niveau | Partie | Lot | Rang | Rôle |
| --- | --- | --- | --- | --- | --- |
| [`attestations_assurance`](attestations_assurance.md) | Société | `etablissement/attestations-d-assurance` | L32 | 74 | attestation d'assurance décennale déposée par la société, jointe aux devis et aux factures de travaux des établissements qu'elle couvre. |
| [`attestations_assurance_etablissements`](attestations_assurance_etablissements.md) | Établissement | `etablissement/attestations-d-assurance` | L32 | 75 | attestation de la société désignée comme couvrant cet établissement. |
| [`chantiers`](chantiers.md) | Établissement | `etablissement/chantiers` | L32 | 222 | chantier d'un client, né d'un devis accepté, avec sa retenue de garantie, sa réception et l'opposition sur la retenue. |
| [`contrats_location`](contrats_location.md) | Établissement | `etablissement/contrats-de-location` | L33 | 124 | contrat de location d'un bien à un client, de son brouillon à sa clôture, avec le dépôt de garantie encore détenu. |
| [`hebergements`](hebergements.md) | Établissement | `etablissement/taxe-de-sejour` | L31 | 41 | hébergement que loue l'établissement ; sa nature, sa catégorie et sa commune donnent son tarif de taxe de séjour, ses prestations la TVA de sa nuitée. |
| [`lignes_sejour`](lignes_sejour.md) | Établissement | `etablissement/sejours-en-cours` | L31 | 270 | ligne de la note d'un séjour : des nuitées, une consommation, ou l'annulation d'une ligne ; celles du séjour d'une facture au brouillon s'écrivent à son émission. |
| [`modeles_de_mentions`](modeles_de_mentions.md) | Site (globale) | `etablissement/chantiers` | L32 | 14 | texte, mot pour mot, des mentions du taux réduit des travaux dans un logement ; le document copie le texte et sa référence. |
| [`periodes_taxe_sejour`](periodes_taxe_sejour.md) | Établissement | `etablissement/taxe-de-sejour` | L31 | 43 | période de perception de la taxe de séjour au profit d'une commune, avec ses totaux par taxe, son état et son reversement. |
| [`sejours`](sejours.md) | Établissement | `etablissement/sejours-en-cours` | L31 | 235 | séjour d'un client dans un hébergement, de son arrivée au document qui le facture, sans valeur fiscale tant qu'il est en cours ; celui d'une facture faite sans séjour ouvert naît et change avec son brouillon, et se ferme à l'émission. |
| [`tarifs_taxe_sejour`](tarifs_taxe_sejour.md) | Établissement | `etablissement/taxe-de-sejour` | L31 | 52 | tarif de la taxe de séjour au réel que l'établissement a confirmé pour une commune, une nature, une catégorie et une période, avec ses taxes additionnelles. |
| [`taxe_de_sejour_du_site`](taxe_de_sejour_du_site.md) | Site (globale) | `etablissement/taxe-de-sejour` | L31 | 27 | données publiques de la taxe de séjour : barème de chaque année, taxes additionnelles de chaque département et catalogue des tarifs de la DGFiP. |

## Charges

| Table | Niveau | Partie | Lot | Rang | Rôle |
| --- | --- | --- | --- | --- | --- |
| [`baremes_kilometriques`](baremes_kilometriques.md) | Site (globale) | `societe/charges` | L100 | 1 | le barème kilométrique publié, une ligne par type de véhicule, puissance et tranche de distance. |
| [`charges`](charges.md) | Société et établissement | `societe/charges` | L34 | 211 | une charge de toute la société ou d'un établissement, note de frais et trajet compris, avec son avoir et son extourne ; ceux-ci portent leurs montants en négatif. |
| [`fichiers_en_controle_societe`](fichiers_en_controle_societe.md) | Société et établissement | `societe/charges` | L79 | 294 | fichier envoyé pour une charge, un échange avec le comptable, une fiche, la banque ou la comptabilité de la société, tenu hors de toute pièce, lisible par personne, jusqu'à la fin de ses contrôles, puis jusqu'à ce qu'il rejoigne sa pièce. |
| [`lignes_de_charge`](lignes_de_charge.md) | Société et établissement | `societe/charges` | L34 | 212 | une ligne d'une charge, d'un taux et d'une nature, avec sa TVA déductible ; celles d'un avoir et d'une extourne portent le signe de leur charge. |
| [`pieces_de_charge`](pieces_de_charge.md) | Société et établissement | `societe/charges` | L34 | 246 | un fichier de la pièce d'une charge, reçu, fait par PILIQI ou lu dans la facture électronique reçue. |
| [`trajets`](trajets.md) | Société et établissement | `societe/charges` | L100 | 216 | un trajet indemnisé d'un compte, avec son calcul fait une seule fois à la validation, ou ses kilomètres d'une année déjà indemnisés hors de PILIQI. |
| [`tva_collectee_des_cadeaux`](tva_collectee_des_cadeaux.md) | Société | `societe/charges` | L34 | 213 | la TVA qu'une charge validée ajoute à la déclaration en cours : TVA collectée d'un cadeau déjà déduit, régularisation d'une ligne mixte au prorata définitif, ou annulation de l'une d'elles quand sa charge se corrige ; écrite par les fonctions de la base qui valident un cadeau, confirment un prorata et corrigent une charge, dans toute la société. |
| [`types_de_charge_de_la_societe`](types_de_charge_de_la_societe.md) | Société | `societe/charges` | L34 | 210 | un type de charge que la société ajoute, sous un type de PILIQI dont il reprend le compte, la nature proposée et la règle du mois. |
| [`types_de_charge_piliqi`](types_de_charge_piliqi.md) | Site (globale) | `societe/charges` | L34 | 29 | la liste datée des types de charge de PILIQI, chacun avec son compte, sa nature proposée et sa règle du mois de TVA. |
| [`vehicules_personnels`](vehicules_personnels.md) | Société | `societe/charges` | L100 | 215 | un véhicule personnel d'un compte de la société, avec sa carte grise, pour ses indemnités kilométriques. |

## Exercices, TVA et impôts

| Table | Niveau | Partie | Lot | Rang | Rôle |
| --- | --- | --- | --- | --- | --- |
| [`annuites_amortissement`](annuites_amortissement.md) | Société | `societe/immobilisations` | L104 | 256 | la dotation aux amortissements d'une immobilisation pour un exercice, proposée par PILIQI, puis validée ou corrigée. |
| [`bilans_ouverture`](bilans_ouverture.md) | Société | `societe/tenue-de-l-exercice` | L104 | 221 | le bilan d'ouverture d'un exercice tenu dans PILIQI qu'aucune clôture de PILIQI n'ouvre, dont la validation donne l'écriture d'à-nouveaux. |
| [`calendrier_fiscal`](calendrier_fiscal.md) | Site (globale) | `societe/impots-et-taxes` | L35 | 4 | les dates limites de chaque déclaration, par millésime : la règle légale, la date publiée, sa source et sa date de lecture. |
| [`comptes_annuels`](comptes_annuels.md) | Société | `societe/cloture-de-l-exercice` | L104 | 106 | les comptes annuels d'un exercice et sa liasse fiscale, leur catégorie, leur arrêté et leur PDF ; leurs cases sont dans `valeurs_declaration`. |
| [`comptes_paiement_impots`](comptes_paiement_impots.md) | Société | `societe/tva` | L35 | 89 | les comptes bancaires de la société que la DGFiP prélève pour la TVA d'une déclaration télétransmise, trois au plus en service ; un changement crée un autre compte et retire l'ancien. |
| [`credits_de_tva`](credits_de_tva.md) | Société | `societe/credit-de-tva-et-prorata` | L35 | 93 | le crédit de TVA de départ, lu sur une déclaration que la société a déposée, d'où part la chaîne du report. |
| [`declarations_fiscales`](declarations_fiscales.md) | Société | `societe/declaration-ca3` | L35 | 96 | les déclarations de TVA de la société, une ligne par version d'une période, préparée puis télétransmise, ou déposée hors de PILIQI et notée ; la CA3, la déclaration annuelle du régime simplifié agricole et celle du guichet unique. |
| [`echeances`](echeances.md) | Société | `societe/impots-et-taxes` | L36 | 110 | les échéances fiscales et juridiques de la société, à faire, faites ou sans objet, avec le dépôt noté et son accusé. |
| [`estimations_is`](estimations_is.md) | Société | `societe/impots-et-taxes` | L104 | 111 | l'estimation de l'impôt sur les sociétés et de ses acomptes préparée et enregistrée pour un exercice par le comptable de la société ou par le propriétaire qui tient sa comptabilité. |
| [`exercices`](exercices.md) | Société | `societe/tenue-de-l-exercice` | L102 | 104 | un exercice de la société, ses dates, qui le tient et sa clôture. |
| [`immobilisations`](immobilisations.md) | Société | `societe/immobilisations` | L104 | 255 | la fiche de chaque immobilisation de la société, née d'une ligne de charge validée, du bilan d'ouverture ou d'une saisie à la main, et sa sortie. |
| [`inscriptions_oss`](inscriptions_oss.md) | Société | `societe/guichet-unique-oss` | L45 | 130 | les inscriptions de la société au guichet unique (OSS) qu'elle a notées, avec leur date d'effet et leur fin. |
| [`paiements_oss`](paiements_oss.md) | Société | `societe/guichet-unique-oss` | L45 | 155 | chaque paiement noté d'une déclaration du guichet unique (OSS) ; une correction est une nouvelle note, qui remplace celle qu'elle désigne. |
| [`prorata_deduction`](prorata_deduction.md) | Société | `societe/credit-de-tva-et-prorata` | L35 | 166 | le prorata de déduction d'une société mixte pour une année civile, prévisionnel puis définitif. |
| [`releves_marge_globale`](releves_marge_globale.md) | Société | `societe/tva` | L44 | 45 | le relevé de la marge globale d'une période, une ligne par taux du bien neuf sous un même numéro, calculé une seule fois à la clôture de la période. |
| [`remboursements_credit_tva`](remboursements_credit_tva.md) | Société | `societe/credit-de-tva-et-prorata` | L35 | 180 | la demande de remboursement d'un crédit de TVA que porte la ligne 26 d'une déclaration, et la décision du service des impôts. |
| [`repartitions_encaissements`](repartitions_encaissements.md) | Établissement | `societe/tva` | L35 | 283 | ce que chaque événement encaisse ou déplace d'une facture, d'un ticket ou d'un acompte, par part et par taux, calculé une fois et gardé. |
| [`totaux_micro_jour`](totaux_micro_jour.md) | Établissement | `societe/tenue-de-l-exercice` | L105 | 59 | cumuls d'un jour des ventes et des recettes d'une entreprise individuelle, au régime micro comme au réel, que l'année civile additionne et compare aux plafonds du régime micro. |
| [`totaux_ventes_union_mois`](totaux_ventes_union_mois.md) | Établissement | `societe/tva` | L45 | 63 | totaux d'un mois des ventes dans l'Union, par liste et par numéro de TVA du client, tenus à chaque émission, pour la page « Ventes dans l'Union » de la société. |
| [`travaux_inventaire`](travaux_inventaire.md) | Société | `societe/cloture-de-l-exercice` | L104 | 295 | les travaux d'inventaire d'un exercice, proposés par PILIQI ou saisis, puis validés par leur écriture, ou dits « Sans objet ». |
| [`valeurs_declaration`](valeurs_declaration.md) | Société | `societe/declaration-ca3` | L35 | 214 | les lignes d'une déclaration de TVA, ou les cases des comptes annuels et de la liasse d'un exercice. |

## Comptabilité et banque de la société

| Table | Niveau | Partie | Lot | Rang | Rôle |
| --- | --- | --- | --- | --- | --- |
| [`comptes`](comptes.md) | Société | `societe/tenue-de-l-exercice` | L102 | 87 | les comptes que visent les écritures de la société : ses subdivisions, et chaque compte de PILIQI dès qu'une écriture, une subdivision ou une désignation l'emploie. |
| [`comptes_bancaires_societe`](comptes_bancaires_societe.md) | Société | `societe/banque` | L103 | 88 | un compte bancaire de la société, dont elle importe les relevés, avec son compte du plan dès qu'une opération s'y affecte. |
| [`controles_societe`](controles_societe.md) | Société | `societe/controles` | L104 | 107 | le résultat de chaque contrôle de PILIQI sur la comptabilité d'un exercice de la société, avec la date de son calcul. |
| [`designations_comptes`](designations_comptes.md) | Société | `societe/tenue-de-l-exercice` | L102 | 98 | le compte que prennent, à partir d'une date, les écritures générées d'un compte de PILIQI. |
| [`documentation_comptable`](documentation_comptable.md) | Société | `societe/tenue-de-l-exercice` | L102 | 108 | la description de la comptabilité tenue par PILIQI, dans chaque version qui vaut pour un exercice de la société. |
| [`ecritures`](ecritures.md) | Société | `societe/ecritures` | L102 | 291 | une écriture de la société, au brouillard ou validée, avec son journal, sa pièce et ses auteurs ; ses lignes sont dans `lignes_ecriture`. |
| [`fec_generes`](fec_generes.md) | Société | `societe/fichier-des-ecritures` | L102 | 112 | un FEC produit pour un exercice clos, avec son fichier, sa description et le résultat de son contrôle. |
| [`imports_ecritures`](imports_ecritures.md) | Société | `societe/ecritures` | L102 | 120 | le fichier d'un bilan d'ouverture importé, FEC de l'exercice précédent ou balance. |
| [`journaux`](journaux.md) | Société | `societe/tenue-de-l-exercice` | L102 | 134 | un journal de la société, d'un établissement ou d'un compte bancaire ; son verrou garde la suite des numéros de ses écritures. |
| [`lettrages`](lettrages.md) | Société | `societe/lettrage` | L102 | 194 | un lettrage de lignes d'un même compte et d'un même compte auxiliaire, ou le délettrage qui l'annule. |
| [`lignes_a_lettrer`](lignes_a_lettrer.md) | Société | `societe/lettrage` | L102 | 257 | chaque ligne validée d'un compte lettrable qu'aucun lettrage total ne solde, avec ce qu'il en reste. |
| [`lignes_ecriture`](lignes_ecriture.md) | Société | `societe/ecritures` | L102 | 274 | une ligne d'une écriture : son compte, son compte auxiliaire, son débit ou son crédit. |
| [`lignes_lettrage`](lignes_lettrage.md) | Société | `societe/lettrage` | L102 | 275 | une ligne d'écriture réunie par un lettrage, avec le montant qu'il en solde. |
| [`operations_bancaires`](operations_bancaires.md) | Société | `societe/banque` | L103 | 292 | une opération d'un relevé importé, son affectation ou sa mise en attente, et son classement dans « Recettes et dépenses ». |
| [`pcg_comptes`](pcg_comptes.md) | Site (globale) | `societe/grand-livre-et-balance` | L54 | 19 | la liste datée des comptes de PILIQI : le plan comptable général et ses subdivisions de PILIQI. |
| [`periodes_comptables`](periodes_comptables.md) | Société | `societe/ecritures` | L102 | 158 | un mois d'un exercice verrouillé pour travail ou figé ; un mois sans ligne est ouvert. |
| [`pieces_internes`](pieces_internes.md) | Société | `societe/ecritures` | L102 | 159 | la pièce interne qui justifie une écriture saisie, avec son libellé et son calcul. |
| [`rapprochements_bancaires`](rapprochements_bancaires.md) | Société | `societe/banque` | L103 | 179 | un état de rapprochement arrêté d'un compte bancaire, à la date de fin d'un relevé. |
| [`releves_bancaires`](releves_bancaires.md) | Société | `societe/banque` | L103 | 178 | un relevé importé d'un compte bancaire, avec son fichier ; un relevé importé pour « Recettes et dépenses » ne nourrit ni la banque ni le rapprochement. |
| [`soldes_comptes_jour`](soldes_comptes_jour.md) | Établissement | `societe/ecritures` | L102 | 195 | débit et crédit des lignes validées d'un jour, par compte, compte auxiliaire et journal ; écrits par une fonction de la base dans la transaction de chaque validation, et lus par le comptable par une fonction de la base. |
| [`tiers`](tiers.md) | Société | `societe/tenue-de-l-exercice` | L102 | 193 | un compte auxiliaire de la société : un client d'un établissement, un fournisseur, avec ou sans fiche, les rachats et dépôts de particuliers d'un établissement, ou un tiers repris ou ouvert par qui tient la comptabilité. |

## Paie, associés et données personnelles

| Table | Niveau | Partie | Lot | Rang | Rôle |
| --- | --- | --- | --- | --- | --- |
| [`associes`](associes.md) | Société | `societe/associes-et-dividendes` | L72 | 73 | un associé de la société, avec ses titres. |
| [`decisions_associes`](decisions_associes.md) | Société | `societe/associes-et-dividendes` | L72 | 95 | une décision signée, déposée en PDF, avec l'affectation du résultat qu'elle prend. |
| [`demandes_personnes`](demandes_personnes.md) | Société et établissement | `societe/donnees-personnelles` | L80 | 125 | la demande d'une personne sur ses données, son échéance et sa réponse. |
| [`distributions`](distributions.md) | Société | `societe/associes-et-dividendes` | L72 | 99 | la distribution de dividendes ou l'acompte que prend une décision, avec sa date de mise en paiement. |
| [`dsn_societe`](dsn_societe.md) | Société et établissement | `societe/remunerations` | L71 | 203 | la DSN d'un mois et d'un établissement employeur, son échéance et la note de son dépôt. |
| [`exports_personnes`](exports_personnes.md) | Société | `societe/donnees-personnelles` | L80 | 128 | l'export des données d'une personne, pour sa demande, ou des pièces de paie d'un salarié nommé, préparé en arrière-plan. |
| [`formalites`](formalites.md) | Société | `societe/associes-et-dividendes` | L72 | 116 | une formalité faite sur le guichet unique, hors de PILIQI, notée avec son récépissé. |
| [`lignes_distribution`](lignes_distribution.md) | Société | `societe/associes-et-dividendes` | L72 | 137 | la part d'un associé dans une distribution, son paiement et la déclaration 2777 déposée pour lui. |
| [`lignes_paie_mois`](lignes_paie_mois.md) | Société et établissement | `societe/remunerations` | L71 | 201 | les montants d'un salarié dans un dépôt de paie, repris du journal de paie. |
| [`pieces_paie`](pieces_paie.md) | Société et établissement | `societe/remunerations` | L71 | 202 | un fichier de paie d'un mois et d'un établissement employeur : bulletin, journal de paie, fichier de la DSN ou son compte rendu. |
| [`reglages_missions_societe`](reglages_missions_societe.md) | Société | `societe/associes-et-dividendes` | L72 | 174 | les réglages de la paie ou les réglages juridiques de la société ; la dernière ligne d'un domaine vaut. |
| [`sous_traitants_ulterieurs`](sous_traitants_ulterieurs.md) | Site (globale) | `site-public/sous-traitance` | L80 | 24 | un sous-traitant ultérieur de PILIQI, avec la date de son annonce et celles de son service ; la liste publique se lit d'ici. |
| [`totaux_paie_mois`](totaux_paie_mois.md) | Société et établissement | `societe/remunerations` | L71 | 200 | un dépôt des pièces de paie d'un mois pour un établissement employeur, avec ses totaux établis au dépôt et jamais recalculés. |
| [`violations_signalees`](violations_signalees.md) | Société | `societe/donnees-personnelles` | L80 | 219 | une étape de l'avis d'une violation de données donné à la société, écrite par la fonction de la base des procédures de l'éditeur. |

## Cabinet, dossiers et liens

| Table | Niveau | Partie | Lot | Rang | Rôle |
| --- | --- | --- | --- | --- | --- |
| [`autorisations_cabinet`](autorisations_cabinet.md) | Lien | `societe/cabinet-comptable` | L49 | 78 | une ligne par case ou par partage que la société accorde à son comptable, cabinet lié ou expert-comptable déclaré ; décocher supprime la ligne. |
| [`beneficiaires_effectifs`](beneficiaires_effectifs.md) | Cabinet | `cabinet/identification-du-client` | L48 | 177 | un bénéficiaire effectif du client d'un dossier, saisi par le cabinet. |
| [`cabinets`](cabinets.md) | Cabinet | `cabinet/verification` | L46 | 81 | ce qu'une société de type cabinet a de plus qu'une autre : sa vérification à l'Ordre et son responsable du dispositif anti-blanchiment ; la ligne naît avec la société, par la fonction de la base qui la crée. |
| [`dossiers_cabinet`](dossiers_cabinet.md) | Cabinet | `cabinet/dossiers` | L48 | 100 | le dossier d'un client dans son cabinet, un par SIREN, né dans la transaction du lien et gardé après sa fin. |
| [`equipes_dossier`](equipes_dossier.md) | Cabinet | `cabinet/membres-et-equipes` | L48 | 102 | les rôles d'un compte du cabinet dans un dossier, une ligne par période ; un changement clôt la ligne et en ouvre une autre. Le comptable déclaré et ses membres n'y sont pas : ce sont des comptes de la société. |
| [`etablissements_cabinet`](etablissements_cabinet.md) | Lien et établissement | `societe/cabinet-comptable` | L49 | 103 | une ligne par établissement que la société ouvre à son comptable, quand elle n'ouvre pas tous les établissements, présents et futurs. |
| [`invitations_cabinet`](invitations_cabinet.md) | Cabinet | `cabinet/inviter-le-client` | L48 | 132 | une invitation d'un cabinet à une entreprise, ou une demande de lien entre un cabinet et une société, dans un sens ou dans l'autre ; la société y lit, y envoie, y retire et y répond par les seules fonctions de la base faites pour cela, filtrées par `client_societe_id`. |
| [`liens_cabinet`](liens_cabinet.md) | Racine | `societe/cabinet-comptable` | L48 | 67 | le lien d'une société avec son cabinet, ou sa déclaration d'un expert-comptable sans cabinet dans PILIQI ; au rattachement, la même ligne passe de la déclaration au lien. |
| [`qualites_membres_cabinet`](qualites_membres_cabinet.md) | Cabinet | `cabinet/membres-et-equipes` | L47 | 167 | la qualité professionnelle d'un membre ou du propriétaire du cabinet, déclarée puis vérifiée ; chaque changement est une ligne nouvelle. |
| [`relations_dossier`](relations_dossier.md) | Cabinet | `cabinet/identification-du-client` | L48 | 176 | une relation d'affaires du cabinet avec le client d'un dossier, une par lien, née avec lui ; sa fin date la conservation de la vigilance. |
| [`repartitions_provisions`](repartitions_provisions.md) | Établissement | `cabinet/honoraires-a-facturer` | L69 | 234 | la répartition d'une provision sur honoraires non imputée, notée une fois à la fin du lien entre ce que le cabinet rend et ce qu'il garde. |
| [`vigilances_lcbft`](vigilances_lcbft.md) | Cabinet | `cabinet/identification-du-client` | L48 | 218 | la vigilance anti-blanchiment d'un dossier : à l'entrée en relation puis à chaque revue, l'identité du client, son niveau de risque, les diligences et la décision ; aucune colonne ne dit qu'une déclaration de soupçon a été faite. |

## Échanges entre le comptable et la société

| Table | Niveau | Partie | Lot | Rang | Rôle |
| --- | --- | --- | --- | --- | --- |
| [`demandes_documents`](demandes_documents.md) | Lien | `cabinet/echanges` | L52 | 286 | un document que le comptable demande à la société, pour une pièce, une opération de banque ou une période ; les fichiers reçus sont dans `pieces_deposees`. |
| [`documents_remis`](documents_remis.md) | Lien | `cabinet/echanges` | L67 | 109 | la copie, dans la société, d'une plaquette, d'une attestation ou d'une lettre de mission signée que son cabinet lié lui remet ; une tâche de PILIQI l'écrit dans la société. |
| [`fils_messages`](fils_messages.md) | Lien | `cabinet/echanges` | L52 | 114 | un fil de messages entre la société et son comptable, cabinet lié ou expert-comptable déclaré, un par sujet. |
| [`lectures_fils`](lectures_fils.md) | Lien | `cabinet/echanges` | L52 | 135 | jusqu'où un compte a lu un fil, une ligne par compte et par fil, écrite à l'ouverture du fil ; les fils non lus s'y comparent. |
| [`messages`](messages.md) | Lien | `cabinet/echanges` | L52 | 142 | un message d'un fil, écrit par la société, par son comptable ou par PILIQI ; ses pièces jointes sont dans `pieces_deposees`. |
| [`pieces_deposees`](pieces_deposees.md) | Lien | `cabinet/echanges` | L56 | 290 | un fichier d'un échange entre la société et son comptable : joint à un message, à une réponse ou à une question, ou déposé hors d'une demande. |
| [`questions_dossier`](questions_dossier.md) | Lien | `cabinet/echanges` | L52 | 293 | une question du comptable à la société sur son dossier, hors des pièces de « Ventes et achats », et sa réponse. |
| [`variables_paie`](variables_paie.md) | Lien | `cabinet/echanges` | L71 | 287 | une variable de paie du mois d'un salarié, envoyée au comptable par un échange « Paie ». |

## Méthodes et saisie du cabinet

| Table | Niveau | Partie | Lot | Rang | Rôle |
| --- | --- | --- | --- | --- | --- |
| [`cycles_revision`](cycles_revision.md) | Cabinet | `cabinet/methodes-du-cabinet` | L63 | 94 | le réglage des cycles de révision du cabinet, une ligne par cycle et par version ; chaque changement réécrit tous les cycles dans une version de plus, que suit la révision d'un exercice. |
| [`modeles_ecriture`](modeles_ecriture.md) | Cabinet | `cabinet/methodes-du-cabinet` | L55 | 143 | les modèles d'écritures du cabinet, une ligne par version ; un modèle appliqué dans un dossier crée un brouillard de la société, qui garde l'uuid de la version suivie. |
| [`modeles_lettre_mission`](modeles_lettre_mission.md) | Cabinet | `cabinet/methodes-du-cabinet` | L69 | 144 | les modèles de lettres de mission du cabinet, une ligne par version ; « Préparer la lettre » en copie les textes dans la lettre, qui garde la version suivie. |
| [`pieces_dossier`](pieces_dossier.md) | Cabinet | `cabinet/pieces` | L56 | 184 | un fichier du cabinet dans un dossier ou dans le foyer fiscal qui lui est rattaché : élément de vigilance, ancienne lettre de mission papier, pièce jointe d'une feuille maîtresse, accord d'honoraires, paiement sous mandat, document d'un foyer ; les pièces du client restent des lignes de la société. |
| [`questions_pieces`](questions_pieces.md) | Lien | `cabinet/ventes-et-achats` | L49 | 285 | une question du comptable à la société sur une pièce d'un établissement, et sa réponse ; les fichiers de la réponse sont dans `pieces_deposees`. |
| [`reglages_cabinet`](reglages_cabinet.md) | Cabinet | `cabinet/methodes-du-cabinet` | L55 | 172 | les réglages datés du cabinet, une ligne par changement, la dernière valant : pourcentage de la revue analytique, bases du seuil de signification, délais de la revue de vigilance, modèle de la plaquette et plan standard. |
| [`regles_affectation`](regles_affectation.md) | Cabinet | `cabinet/methodes-du-cabinet` | L55 | 175 | les règles qui proposent le compte d'une opération de banque, celles du cabinet et celles d'un dossier, une ligne par version ; la proposition se calcule à la lecture, sans être gardée. |
| [`suivis_pieces_cabinet`](suivis_pieces_cabinet.md) | Lien et établissement | `cabinet/ventes-et-achats` | L49 | 284 | l'état d'une pièce d'un établissement pour le comptable de la société, « À traiter », « Question » ou « Traitée », une ligne par pièce quel que soit le comptable ; une pièce sans ligne est « À traiter ». |

## Révision du cabinet

| Table | Niveau | Partie | Lot | Rang | Rôle |
| --- | --- | --- | --- | --- | --- |
| [`controles_revision`](controles_revision.md) | Cabinet | `cabinet/controles` | L63 | 182 | le résultat de chaque contrôle de PILIQI sur la feuille maîtresse de son cycle, avec la date de son calcul et l'explication d'une anomalie. |
| [`echeances_foyer`](echeances_foyer.md) | Cabinet | `cabinet/foyer-fiscal` | L60 | 185 | une échéance ou une note du foyer fiscal d'un dirigeant ; les échéances de la société cliente sont dans `echeances`. |
| [`feuilles_travail`](feuilles_travail.md) | Cabinet | `cabinet/controles` | L63 | 183 | ce que l'équipe écrit dans la révision d'un exercice, une ligne par geste, la dernière valant : seuil de signification de l'exercice, justification d'un compte, marque d'une diligence. |
| [`points_en_suspens`](points_en_suspens.md) | Cabinet | `cabinet/controles` | L63 | 188 | une question du dossier posée au client depuis une ligne d'une feuille maîtresse ; la ligne est « Point en suspens » tant que cette question est ouverte, ce qui se lit sur elle. |
| [`revisions_cycle`](revisions_cycle.md) | Cabinet | `cabinet/controles` | L63 | 181 | la feuille maîtresse d'un cycle dans la révision d'un exercice d'un dossier : la version du réglage qu'elle suit et sa conclusion ; ses soldes se lisent chez le client, son état se calcule à la lecture. |
| [`transmissions_edi`](transmissions_edi.md) | Cabinet | `cabinet/echeancier` | L60 | 207 | chaque télétransmission d'une déclaration de TVA d'un client par le partenaire EDI, au titre du mandat du signataire, et son compte rendu, accusé ou rejet ; la déclaration est une ligne de la société. |
| [`visas_revision`](visas_revision.md) | Cabinet | `cabinet/controles` | L63 | 220 | les visas de la révision d'un exercice, chacun avec la version figée de ce qu'il vise : une feuille maîtresse aux niveaux 1 et 2, toute la révision au niveau 3. |

## Missions et honoraires du cabinet

| Table | Niveau | Partie | Lot | Rang | Rôle |
| --- | --- | --- | --- | --- | --- |
| [`attestations`](attestations.md) | Cabinet | `cabinet/conseil-et-is` | L67 | 146 | l'attestation de présentation des comptes d'un exercice, ou une attestation particulière, que le signataire signe seul et que le cabinet remet au client, qui en reçoit la copie dans `documents_remis`. |
| [`cases_formulaires`](cases_formulaires.md) | Site (globale) | `cabinet/conseil-et-is` | L60 | 10 | la table datée des cases de chaque formulaire : son libellé, et ce qui la remplit, dont les comptes qu'elle range. |
| [`etablissements_facturation_dossier`](etablissements_facturation_dossier.md) | Cabinet | `cabinet/mission` | L69 | 127 | l'historique des établissements de facturation d'un dossier et de sa fiche client dans chacun, par lequel l'onglet « Mission » trouve toutes ses factures d'honoraires ; une ligne naît avec la fiche, ou avec sa reprise à un changement d'établissement. |
| [`formulaires_fiscaux`](formulaires_fiscaux.md) | Site (globale) | `cabinet/conseil-et-is` | L60 | 9 | la liste des formulaires et des modèles de chaque millésime dont PILIQI remplit les cases : CA3, CA12A, comptes annuels et liasse fiscale. |
| [`foyers_fiscaux`](foyers_fiscaux.md) | Cabinet | `cabinet/foyer-fiscal` | L48 | 119 | le dossier du foyer fiscal d'un dirigeant, rattaché au dossier d'un client lié ; ses pièces sont dans `pieces_dossier`, ses notes et ses échéances dans `echeances_foyer`, son équipe dans `membres_foyer`. |
| [`honoraires_a_facturer`](honoraires_a_facturer.md) | Cabinet | `cabinet/honoraires-a-facturer` | L69 | 186 | une ligne d'« Honoraires à facturer » : ce qu'une lettre signée des deux côtés permet de facturer pour une période, ou ce qu'« Ajouter des honoraires » y met ; la facture ou le reçu d'acompte qui la reprend la vise. |
| [`honoraires_dossier`](honoraires_dossier.md) | Cabinet | `cabinet/mission` | L69 | 148 | un honoraire que fixe une lettre de mission, hors taxe : forfait de chaque période, provision, temps passé, travail en plus ou honoraire lié à un résultat. |
| [`lettres_mission`](lettres_mission.md) | Cabinet | `cabinet/mission` | L48 | 145 | une lettre de mission d'un dossier, une ligne par version, que le signataire signe d'abord, puis le propriétaire du client ; la société la lit et la signe par les seules fonctions de la base faites pour cela, filtrées par `client_societe_id` et son lien actif. |
| [`membres_foyer`](membres_foyer.md) | Cabinet | `cabinet/foyer-fiscal` | L48 | 141 | l'équipe du dossier d'un foyer fiscal : le rôle d'un compte du cabinet, une ligne par période ; un changement clôt la ligne et en ouvre une autre, et l'équipe du dossier de rattachement n'y entre pas. |
| [`missions_dossier`](missions_dossier.md) | Cabinet | `cabinet/mission` | L48 | 147 | une mission d'une lettre de mission, une ligne par type, avec ses textes copiés du modèle. |
| [`operations_juridiques`](operations_juridiques.md) | Cabinet | `cabinet/juridique` | L72 | 152 | une décision des associés d'un client que le cabinet programme, avec sa date et sa forme prévues ; la décision signée est une ligne de la société. |
| [`paiements_sous_mandat`](paiements_sous_mandat.md) | Cabinet | `cabinet/mission` | L69 | 187 | la note d'un paiement de cotisations ou d'impôt que le cabinet a fait hors de PILIQI au nom du client, sous le mandat spécial de sa lettre de mission. |
| [`plaquettes`](plaquettes.md) | Cabinet | `cabinet/conseil-et-is` | L67 | 162 | la plaquette d'un exercice, composée par l'équipe du dossier depuis les comptes arrêtés et l'attestation, « Projet » tant que celle-ci n'est pas signée, puis remise au client, qui en reçoit la copie dans `documents_remis`. |
| [`temps_passes`](temps_passes.md) | Cabinet | `cabinet/mon-temps` | L69 | 192 | un temps passé qu'un membre saisit sur un dossier ; une correction est une nouvelle ligne, un retrait marque la sienne. |
| [`totaux_temps_jour`](totaux_temps_jour.md) | Cabinet | `cabinet/mon-temps` | L69 | 204 | minutes saisies par un membre sur une mission d'un dossier un jour, tenues dans la transaction de chaque saisie, correction ou retrait d'un temps passé, et recomptées chaque nuit. |
| [`travaux_conseil`](travaux_conseil.md) | Cabinet | `cabinet/conseil-et-is` | L73 | 209 | une note de conseil du cabinet dans un dossier ; elle se remet au client comme pièce jointe d'un échange. |

## Abonnements et factures de PILIQI

| Table | Niveau | Partie | Lot | Rang | Rôle |
| --- | --- | --- | --- | --- | --- |
| [`abonnements`](abonnements.md) | Société | `societe/abonnement` | L90 | 68 | abonnement d'une société, de sa validation à sa fin ; une réactivation en ouvre un autre ; celui d'un cabinet n'a ni prix ni moyen de paiement et porte ses factures des commissions. |
| [`commissions_mois`](commissions_mois.md) | Société | `editeur/abonnements` | L83 | 36 | nombre et somme des commissions d'une société en un mois, écrits dans la transaction de chaque commission et recomptés chaque nuit. |
| [`factures_editeur`](factures_editeur.md) | Société | `editeur/abonnements` | L83 | 248 | chaque facture et chaque avoir que PILIQI émet à une société : premier mois ou année payés en s'abonnant, abonnement du mois ou de l'année, hausse en cours d'année, factures au-delà, commissions des paiements en ligne ; une pièce émise ne change plus et se corrige par un avoir. |
| [`fonctions_societe`](fonctions_societe.md) | Société | `societe/fonctions-et-options` | L90 | 115 | chaque fonction prise par une société, en périodes datées, que lit la garde commune de chaque page, geste et tâche ; une ligne sans début est un choix fait avant la validation de la société. |
| [`lignes_facture_editeur`](lignes_facture_editeur.md) | Société et établissement | `editeur/abonnements` | L83 | 253 | lignes d'une facture ou d'un avoir de PILIQI, calculées une seule fois ; la TVA d'un taux est la somme de celles de ses lignes. |
| [`moyens_paiement_abonnement`](moyens_paiement_abonnement.md) | Société | `societe/abonnement` | L83 | 150 | mandat de prélèvement ou carte que le propriétaire enregistre sur la page du prestataire pour payer les factures de PILIQI ; ni IBAN ni numéro de carte ne se garde. |
| [`paiements_factures_editeur`](paiements_factures_editeur.md) | Société | `editeur/abonnements` | L83 | 249 | chaque mouvement d'une facture ou d'un avoir de PILIQI : paiement, retour d'un paiement, crédit d'un avoir, ou excédent d'une facture payée en trop, imputé ou remboursé ; un avoir s'impute d'abord, dans la transaction qui l'émet, sur ce qui reste dû de la facture qu'il corrige ; un retour ne retire jamais le paiement. |
| [`place_documents`](place_documents.md) | Société | `societe/abonnement` | L83 | 44 | place utilisée par les documents déposés d'une société, et état de ses deux alertes ; la ligne naît avec la société et ne se change que par trois fonctions de la base, qui ajoutent un envoi, retirent un fichier effacé ou réévaluent les seuils. |
| [`reglages_abonnement`](reglages_abonnement.md) | Société | `societe/fonctions-et-options` | L90 | 171 | paiement de l'abonnement, chaque mois ou à l'année, et nombre de factures en plus, en périodes datées ; un changement à venir est une ligne qui commence plus tard, et une ligne sans début est le choix fait avant la validation de la société. |
| [`relances_factures_editeur`](relances_factures_editeur.md) | Société | `editeur/abonnements` | L83 | 250 | chaque avis envoyé pour une facture de PILIQI en retard, de la première relance à la résolution du contrat, une seule fois chacun. |
| [`remboursements_commissions`](remboursements_commissions.md) | Société | `editeur/abonnements` | L83 | 254 | remboursement d'une commission que l'éditeur a fait à la main chez Stripe, vu par une notification ou par le rapprochement de la nuit, puis constaté par un avoir de PILIQI. |
| [`series_factures_editeur`](series_factures_editeur.md) | Société | `editeur/abonnements` | L83 | 49 | série de numéros des factures et avoirs de PILIQI d'une société : son code tiré au hasard et son dernier numéro. |
| [`suspensions_societe`](suspensions_societe.md) | Société et établissement | `editeur/societes` | L84 | 251 | suspension d'une société, pour impayé ou par l'éditeur, ou d'un seul de ses établissements par l'éditeur, avec la mise en demeure qui la précède ; un jour suspendu ne se facture pas. |
| [`tarifs_abonnement`](tarifs_abonnement.md) | Site (globale) | `editeur/abonnements` | L90 | 25 | chaque prix public de PILIQI, daté : le forfait avec ce qu'il comprend, son plafond et sa remise à l'année, chaque option, chaque fonction et la commission d'un paiement en ligne ; une ligne vaut de sa date jusqu'à la suivante du même article. |
| [`tarifs_propres`](tarifs_propres.md) | Société | `editeur/societes` | L83 | 190 | forfait propre d'une société, que l'éditeur lui accorde par un accord écrit : ses prix datés, à la place des prix publics ; ses fonctions restent au prix public, sous ce plafond. |
| [`totaux_factures_jour`](totaux_factures_jour.md) | Établissement (ou Société pour une facture reçue « À attribuer ») | `societe/fonctions-et-options` | L83 | 58 | factures qui comptent dans le nombre de factures de l'abonnement, jour par jour, écrites dans la transaction qui émet ou enregistre chacune ; une facture reçue sans établissement compte à la société, et le reste une fois attribuée. |

## Espace de l'éditeur

| Table | Niveau | Partie | Lot | Rang | Rôle |
| --- | --- | --- | --- | --- | --- |
| [`adresses_ip_editeur`](adresses_ip_editeur.md) | Éditeur | `editeur/connexion` | L84 | 40 | une adresse IP, ou une plage, d'où l'espace de l'éditeur s'ouvre ; toute autre adresse reçoit « Page introuvable. » ; avant toute session, la liste en vigueur se lit par sa fonction de la base, à chaque demande. |
| [`alertes_editeur`](alertes_editeur.md) | Éditeur | `editeur/a-traiter` | L84 | 34 | une alerte de l'éditeur, une par cas, ouverte jusqu'à « Marquer traitée » ; née hors de son espace, seule la fonction de la base faite pour elle l'écrit, et elle rend l'uuid de l'alerte de même nature et de même référence qui existe déjà, ouverte ou traitée. |
| [`attestations_editeur`](attestations_editeur.md) | Établissement | `editeur/attestations` | L84 | 76 | l'attestation individuelle de l'éditeur délivrée d'elle-même à un établissement pour une version majeure, et son volet 2 signé par la société ; la liste de l'éditeur, toutes sociétés réunies, se lit par sa fonction de la base. |
| [`changements_fin_exercice`](changements_fin_exercice.md) | Société | `editeur/a-traiter` | L26 | 105 | un changement légal de la fin de l'exercice en cours d'une société, sur procès-verbal, par la procédure à deux opérateurs de l'éditeur, dans la transaction qui change `exercices` et `societes`. |
| [`cles_securite_editeur`](cles_securite_editeur.md) | Éditeur | `editeur/connexion` | L84 | 17 | une clé de sécurité FIDO2 d'un opérateur, second facteur de sa connexion ; à la connexion, avant tout opérateur de session, elle se lit et avance son compteur par la fonction de la base de la connexion. |
| [`demandes_recuperation`](demandes_recuperation.md) | Éditeur | `editeur/recuperations` | L84 | 7 | une demande de récupération de l'accès du propriétaire ou de transfert forcé, reçue de la page publique ; la fonction de la base qui la range ne lit aucune société et ne rend que son uuid. |
| [`gestes_a_deux`](gestes_a_deux.md) | Éditeur | `editeur/a-traiter` | L84 | 39 | un geste grave qu'un opérateur prépare et qu'un autre approuve ou refuse dans les 24 heures ; la tâche qui le fait échoir, sans opérateur, passe par sa fonction de la base. |
| [`journal_editeur`](journal_editeur.md) | Éditeur | `editeur/journal-de-l-editeur` | L84 | 42 | une ligne du journal de l'éditeur, chaînée par durée de conservation ; hors de l'espace de l'éditeur (essai de connexion, code saisi, opposition, tâche de la nuit, commande du serveur), la fonction de la base faite pour lui l'écrit. |
| [`journaux_systeme`](journaux_systeme.md) | Éditeur | `editeur/journaux-du-systeme` | L91 | 18 | une ligne des journaux du système (vérification de la nuit, courriers, chaînes, tâches), écrite de partout par la seule fonction de la base faite pour elle, et lue par les administrateurs de l'éditeur. |
| [`lectures_ouverture`](lectures_ouverture.md) | Société | `editeur/ouvertures` | L84 | 154 | une page lue par l'éditeur pendant une ouverture ; la société où écrire étant vide pendant l'ouverture, seule la fonction de la base faite pour elle l'écrit, avant de montrer la page. |
| [`maintenances`](maintenances.md) | Éditeur | `editeur/maintenances` | L107 | 12 | une maintenance annoncée par un administrateur de l'éditeur, ou une intervention urgente ; les trois espaces, les pages de connexion et les liens reçus par e-mail lisent le début et la fin de la prochaine, ou de celle en cours, par une fonction de la base ouverte sans contexte. |
| [`modeles_attestation_editeur`](modeles_attestation_editeur.md) | Éditeur | `editeur/attestations` | L84 | 13 | le modèle de l'attestation individuelle d'une version majeure de PILIQI, signé par le représentant légal de l'éditeur ; une version sans ligne attend sa signature, et la tâche qui délivre les attestations le lit par sa fonction de la base. |
| [`operateurs_editeur`](operateurs_editeur.md) | Éditeur | `editeur/operateurs` | L84 | 15 | le compte d'une personne qui agit pour l'éditeur, à part des comptes des sociétés ; avant tout opérateur de session (connexion, lien d'une invitation, commande du serveur, tâches de la revue et des 90 jours), il se lit et s'écrit par les fonctions de la base faites pour cela. |
| [`ouvertures_editeur`](ouvertures_editeur.md) | Société et établissement | `editeur/ouvertures` | L84 | 153 | un accès de l'éditeur, en lecture seule et pour 24 heures au plus, à l'espace d'une société (établissement vide) ou à un de ses établissements ; la fonction de la base qui le crée vérifie le propriétaire qui le demande, ou le geste à deux qui le décide ; la prise, la fermeture par l'opérateur, l'interdiction et les exports s'écrivent dans le contexte d'un geste de l'éditeur sur la société, jamais dans celui de l'ouverture, où rien ne s'écrit ; la fermeture à son terme, l'échéance d'une demande et la fin de l'interdiction, sans opérateur, passent par leur fonction de la base. |
| [`pieces_demande_recuperation`](pieces_demande_recuperation.md) | Éditeur | `editeur/recuperations` | L84 | 20 | une pièce chiffrée jointe à une demande de récupération ou de transfert forcé, écrite par la fonction de la base qui range la demande et ouverte dans la page par un opérateur, jamais téléchargée. |
| [`recuperations_propriete`](recuperations_propriete.md) | Société | `editeur/recuperations` | L84 | 168 | la procédure de l'éditeur, de la demande rapprochée d'une société à l'accès rendu ou à la propriété transférée ; la saisie du code du courrier, sans compte, l'opposition, la confirmation de l'adresse par son lien, l'acceptation de la propriété, l'abandon à son terme et la clôture par une transmission du propriétaire s'écrivent chacun par sa fonction de la base, et la liste de l'éditeur se lit par la sienne. |
| [`sessions_editeur`](sessions_editeur.md) | Technique | `editeur/connexion` | L84 | 23 | les sessions ouvertes de l'espace de l'éditeur, à part de celles des sociétés. |
| [`tetes_journal_editeur`](tetes_journal_editeur.md) | Éditeur | `editeur/journal-de-l-editeur` | L84 | 28 | la dernière ligne de chacune des deux chaînes du journal de l'éditeur, que verrouille le geste qui en ajoute une ; ses deux lignes naissent dans la migration qui crée la table. |
| [`violations_editeur`](violations_editeur.md) | Éditeur | `editeur/violations-et-demandes` | L84 | 31 | une violation de données au registre de l'éditeur ; chaque société touchée a sa ligne de `violations_signalees`, avec l'avis qu'elle a reçu et sa date, seule lue par elle. |

## Tables techniques

| Table | Niveau | Partie | Lot | Rang | Rôle |
| --- | --- | --- | --- | --- | --- |
| [`cache`](cache.md) | Technique | `commun/outillage` | L01 | 2 | le cache de Laravel : une valeur gardée jusqu'à son échéance, limites de tentatives comprises. |
| [`cache_locks`](cache_locks.md) | Technique | `commun/outillage` | L01 | 3 | les verrous de Laravel : une tâche ou un geste qui ne court qu'une fois à la fois. |
| [`failed_jobs`](failed_jobs.md) | Technique | `commun/outillage` | L01 | 8 | les tâches de fond en échec, à relancer ou à comprendre. |
| [`jobs`](jobs.md) | Technique | `commun/outillage` | L01 | 11 | les tâches de fond en attente ou en cours. |
| [`migrations`](migrations.md) | Technique | `commun/outillage` | Laravel | — | les migrations déjà passées sur la base ; Laravel crée la table lui-même. |
| [`sessions`](sessions.md) | Technique | `acces/connexion` | L01 | 22 | les sessions ouvertes : le compte, son appareil, le poste reconnu d'où il s'est connecté. |

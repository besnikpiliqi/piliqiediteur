# À faire vérifier par un professionnel

Chaque point porte une décision de Claude, que PILIQI applique sans attendre. Quand un professionnel (expert-comptable, avocat) répond, sa réponse s'écrit ici, prime sur la décision et se reporte dans la maquette et dans le code.

## LP1 · Le cabinet et le livre de police

**Question.** Quand un établissement rachète un objet à un particulier, seul ou en lot, et l'inscrit au livre de police, faut-il alerter le cabinet comptable pour qu'il contrôle ou confirme l'inscription ?

**Décision de Claude : non.** Pas d'alerte à chaque rachat, et pas de confirmation par le cabinet.

**Pourquoi**

- Le livre de police est une obligation du commerçant envers les autorités (art. 321-7 du code pénal). À notre connaissance, aucun texte ne donne de rôle à l'expert-comptable dans sa tenue.
- Le cabinet n'a vu ni le vendeur ni sa pièce d'identité. S'il confirmait une inscription, il semblerait garantir ce qu'il ne peut pas vérifier.
- Une boutique fait souvent plusieurs rachats par jour : une alerte à chaque fois noierait le cabinet, qui finirait par ne plus les lire.

**Ce que PILIQI fait à la place**

1. Chaque rachat devient une pièce du journal des achats, dans « Ventes et achats », sous le nom « Rachat à un particulier » : numéro d'ordre du livre, objets, prix de chaque objet, mode de règlement et bon de rachat signé joint. Le cabinet le traite dans le mois avec les autres pièces, dans « Suivi des pièces ».
2. Le cabinet n'est alerté que quand il doit agir : le bon de rachat signé manque, ou une mention de correction est ajoutée sur une ligne qu'il a déjà traitée (prix ou objet).
3. Le bouton « Marquer contrôlé » du livre devient l'état « Traitée » dans « Suivi des pièces » : un seul endroit, et un mot qui ne laisse pas croire que le cabinet garantit le livre.
4. Le ZIP des factures d'achat du mois contient aussi les bons de rachat signés.

**Ce sur quoi repose la décision (à confirmer)**

- Le bon de rachat signé est la pièce justificative d'un achat à un particulier, qui ne fait pas de facture.
- Cet achat n'ouvre droit à aucune TVA déductible.
- Sous le régime de la marge, le prix d'achat de chaque objet sert à calculer sa marge à la revente : d'où la répartition du prix d'un lot entre ses objets, déjà demandée à l'inscription.
- Un professionnel ne paie pas en espèces au-delà de 1 000 € (code monétaire et financier, art. L. 112-6 et D. 112-3) : PILIQI le refuse déjà à l'inscription.

**Questions au professionnel**

- La décision convient-elle, ou le cabinet doit-il au contraire confirmer chaque rachat ?
- Comment répartir le prix d'un lot entre ses objets : au prorata des prix de revente prévus, à parts égales, ou librement par l'établissement comme aujourd'hui ?
- Le cabinet doit-il voir l'identité du vendeur, ou seulement le bon de rachat signé, qui la porte ?

**État.** Décision prise. Maquette à mettre à jour (points 1 à 4). Réponse d'un professionnel : en attente.

## LP2 · Le produit né du livre de police

**Question.** Un objet racheté doit pouvoir se vendre comme un produit. Peut-on, pour cela, créer sa facture d'achat à partir du livre de police, et inscrire un lot acheté à un professionnel sans le nombre d'objets sur sa facture ?

**Décision de Claude : oui, avec les règles ci-dessous.** Un produit d'occasion naît toujours d'une facture d'achat, et son stock se compte une seule fois.

**Ce que PILIQI fait**

1. Particulier : l'inscription au livre crée une facture d'achat validée, « Créée par le livre de police ». Son n° de facture est le n° de police (« premier à dernier » pour un lot). Le vendeur est « Particulier · NOM Prénom », sans fiche fournisseur. Chaque ligne est un objet : référence = n° de l'objet, description = l'objet, prix payé, sans TVA. Le bon de rachat signé est sa pièce.
2. Professionnel : sa facture d'achat est saisie d'abord, avec une ligne « Lot d'occasion » : une description (« Lot de téléphones ») et un total, sans nombre d'objets. Le livre propose ensuite cette facture ; chaque inscription prend une part du total, en une ou plusieurs fois, jusqu'à ce que « Reste à inscrire » soit à zéro. Une inscription au-delà du reste est refusée.
3. Chaque objet inscrit devient un produit en stock 1 : référence = n° de l'objet, code-barres = IMEI ou n° de série, prix de vente à fixer avant la vente. La ligne du lot n'entre pas en stock. Un objet vendu quitte la liste des produits à vendre ; un avoir le remet en stock.
4. Revente sur la marge : la facture et le ticket n'indiquent pas de TVA, la colonne TVA dit « Marge », et la facture porte la mention « Régime particulier – Biens d'occasion ». La TVA due se calcule sur la marge : (prix de vente − prix d'achat de l'objet) × taux ÷ (100 + taux). Un lot facturé avec TVA se revend en TVA normale, au coût hors taxe.
5. Pour le cabinet : la facture créée par le livre est une pièce du journal des achats ; le ZIP du mois contient le bon de rachat, sans le numéro de la pièce d'identité du vendeur.

**Ce sur quoi repose la décision (à confirmer)**

- Le bon de rachat signé justifie l'achat à un particulier, qui ne fait pas de facture. La « facture d'achat » créée par PILIQI est un document interne qui le range avec les autres achats ; ce n'est pas une facture du vendeur.
- La facture d'un professionnel reste valable quand elle décrit un lot par un total, sans détailler les objets ; le livre de police donne ce détail.
- Sous le régime de la marge, la TVA ne figure pas sur la facture de revente, et la mention ci-dessus est obligatoire (textes à confirmer : CGI, art. 297 E, et annexe II, art. 242 nonies A).
- Un lot acheté avec la TVA facturée par un professionnel au régime normal sort du régime de la marge : sa TVA d'achat se déduit et l'objet se revend en TVA normale.

**Questions au professionnel**

- La facture interne créée pour un particulier, avec le bon signé en pièce, convient-elle comme pièce comptable ?
- La mention et le calcul de la TVA sur la marge, objet par objet, conviennent-ils ?
- Comment répartir le total d'un lot entre ses objets (voir LP1) : librement, au prorata des prix de revente prévus, ou à parts égales ?
- Le ZIP du cabinet doit-il contenir le bon signé, qui porte l'identité du vendeur, ou seulement la facture interne ?
- Un lot acheté avec TVA : la règle du point 4 est-elle juste ?

**État.** Décision prise et appliquée dans la maquette (version 30). Réponse d'un professionnel : en attente.

## LP3 · La copie de la pièce d'identité du vendeur

**Question.** L'établissement peut-il garder une copie (photo ou PDF) de la pièce d'identité du vendeur particulier, ou compléter la pièce après le rachat ?

**Décision de Claude : non.** PILIQI ne garde aucune copie ni photo de la pièce, et un rachat sans pièce présentée sur le moment est refusé. Le point est traité avec S21, qui en donne les raisons, ce que PILIQI fait et les questions au professionnel.

**État.** Décision prise (voir S21). Maquette à mettre à jour : retirer le bouton « Copie de la pièce » et le geste « Compléter la pièce d'identité » (version 31). Réponse d'un professionnel : en attente.

## S10 · TVA sur la marge des biens d'occasion

**Question.** Comment PILIQI calcule-t-il, enregistre-t-il et montre-t-il la TVA d'un objet d'occasion revendu sur la marge ?

**Décision de Claude : objet par objet, sur la marge, avec le taux que le bien aurait neuf.** La TVA se calcule une seule fois, à l'enregistrement de la vente, et aucune TVA ne figure sur le document du client.

**Pourquoi**

- La loi taxe la différence entre le prix de vente et le prix d'achat, pas le prix total.
- Un bien d'occasion garde le taux réduit de sa catégorie : un livre reste à 5,5 %.
- Une marge négative ne diminue pas la marge d'une autre vente : la loi ne permet pas de compenser.
- Une division exacte donne le même résultat pour tous. Les coefficients arrondis du BOFiP (0,833 ; 0,909 ; 0,948) s'écartent de quelques centimes.

**Ce que PILIQI fait**

1. Le régime de la marge s'applique de plein droit à la revente d'un objet acheté à un particulier, à un assujetti non redevable ou à un revendeur qui a lui-même appliqué la marge. Il s'applique aussi à un objet vendu en dépôt-vente au nom de l'établissement (S23).
2. Le taux est celui que le bien aurait neuf dans le territoire de l'établissement (S13). Seul le taux de 5,5 % des objets d'art ne s'applique jamais sur la marge.
3. La marge d'une ligne est son prix TTC, remise déduite, moins le prix d'achat de l'objet : le prix facturé ou inscrit au livre de police, transport compris s'il est stipulé « franco ». Les frais de remise en état n'y entrent pas, car ils portent leur propre TVA déductible. Les commissions et frais financiers de l'achat n'en sortent pas.
4. Une marge négative donne une base nulle. Un objet sans pièce justifiant son prix d'achat se vend avec la TVA sur le prix total.
5. La TVA de la ligne est sa marge × taux ÷ (1 + taux), arrondie une fois au centime le plus proche (un demi-centime exact au centime supérieur). Son HT est sa marge moins cette TVA. La part hors marge est le reste du prix.
6. La ligne garde sa marge, son taux, sa TVA, son HT et sa part hors marge. Un avoir les rend à l'identique. La clôture, la TVA à payer, la CA3 et l'e-reporting additionnent ces montants enregistrés.
7. Sur la CA3, le HT de la marge va en ligne A1 et dans la base de la ligne de son taux ; la part hors marge va en ligne E2. En e-reporting, la marge va dans la catégorie « TVA sur la marge », par jour et par taux.
8. Aucun ticket, facture, avoir ni devis ne montre la TVA ni le HT d'une ligne sur la marge, même pour un client professionnel : la colonne du taux dit « Marge », et le pied du document porte « Régime particulier – Biens d'occasion ». Dans le modèle M6-b, la ligne porte « — » dans la colonne du PU HT, « Marge » dans celle du taux et son prix dans celle du total ; le total HT et la TVA du pied ne la comptent pas. Un acompte sur une ligne sur la marge porte sa part de la TVA de la marge, jamais imprimée (S20).
9. Le vendeur peut sortir une ligne de la marge par la case « TVA sur le prix total » : la ligne suit alors le calcul ordinaire. La globalisation de la marge est un réglage daté de la société, avec un relevé numéroté par période ; elle se code avec la partie 7 de la base. D'ici là, PILIQI calcule objet par objet.
10. Règles : `prix-et-tva.md` (« TVA sur la marge »), `achats-et-stock.md` (« Livre de police et objets d'occasion »), `documents-de-vente.md`, `charges-et-tva.md` (« Déclaration de TVA (CA3) »), `facture-electronique.md`.

**Ce sur quoi repose la décision (à confirmer)**

- CIBS L. 252-12 (ancien CGI 297 A, I) : la base est la contrevaleur « minorée des contreparties versées à son fournisseur » ; un résultat négatif donne une base nulle.
- CIBS L. 252-8 (ancien CGI 297 C) : l'option pour le régime général, opération par opération. CIBS L. 252-14 (ancien CGI 297 A, II) : la globalisation, facultative. CIBS L. 252-15 : pas de taux dérogatoire des objets d'art (L. 213-223) sur la marge. CIBS L. 252-5 : l'assujetti-revendeur, intermédiaire opaque compris.
- CGI 297 E et 297 F (restés au CGI), lus dans le BOI-TVA-SECT-90-80 : pas de TVA sur la facture ; suivi distinct de chaque régime.
- Mention : annexe II au CGI, art. 242 nonies A, I, 16°, et directive 2006/112/CE, art. 226, 14).
- BOI-TVA-SECT-90-20-20 : taux du livre (§ 30), pas de compensation (§ 110), transport « franco » (§ 120), frais financiers (§ 130), pièce du prix d'achat (§ 140), globalisation (§ 240 et suivants).
- Notice de la CA3 de 2026 : lignes A1 et E2.
- Aucun article du CIBS qui reprend l'ancien art. 297 E n'a été trouvé dans l'annexe de l'ordonnance n° 2026-671 (relecture de la TVA du 08/12/2026).
- Exemple : acheté 120,00 €, revendu 180,00 € à 20 % : marge 60,00 €, TVA 10,00 €, HT 50,00 €, hors marge 120,00 €. Acheté 100,00 €, revendu 127,03 € : TVA 4,51 €. Acheté 50,00 €, revendu 40,00 € : TVA 0.

**Questions au professionnel**

- Le calcul par division exacte convient-il, plutôt que les coefficients du BOFiP ?
- Les frais de remise en état restent-ils bien hors de la base de la marge ?
- L'article 297 E, lu seulement à travers le BOFiP, dit-il bien que la TVA ne figure pas sur la facture ?
- Le code de la catégorie « TVA sur la marge » de l'e-reporting est-il confirmé par les spécifications externes ?
- Quel article du CIBS reprend l'interdiction de faire apparaître la TVA d'une vente sur la marge ?

**État.** Décision prise, complétée le 08/12/2026 (relecture de la TVA : colonnes du modèle M6-b). Maquette à mettre à jour (elle compte aujourd'hui les frais de remise en état dans la marge ; colonnes de M6-b). Réponse d'un professionnel : en attente.

## S11 · Départ d'un cabinet ou d'une société : restitution et conservation

**Question.** Quand une société ou un cabinet quitte PILIQI, que doit rendre PILIQI, que garde-t-il, et qu'efface-t-il ?

**Décision de Claude : export complet sous 30 jours, puis au choix du client, avec une conservation en lecture seule par défaut.** PILIQI ne garde que ses propres pièces.

**Pourquoi**

- Pour les données de sa comptabilité, de ses ventes, de ses clients et de son livre de police, la société (ou le cabinet pour son propre dossier) est responsable du traitement. PILIQI est son sous-traitant.
- Le RGPD laisse le choix au client : supprimer les données ou les renvoyer, « selon le choix du responsable du traitement ».
- L'obligation de garder les pièces pendant 10 ans pèse sur la société, qui les reçoit dans l'export. Elle ne pèse pas sur PILIQI.

**Ce que PILIQI fait**

1. À la demande de départ, PILIQI livre l'export complet dans les 30 jours. Il contient les archives signées de la caisse de chaque établissement, avec leurs clôtures, leur journal des événements techniques et de quoi vérifier les signatures. La société les garde et peut les présenter lors d'un contrôle.
2. Après l'export, le responsable du traitement choisit. Par défaut, si rien n'est choisi : conservation en lecture seule jusqu'au terme du délai légal de chaque pièce, puis effacement. Sur instruction écrite : effacement immédiat.
3. PILIQI garde dans tous les cas ses seules pièces : ses factures d'abonnement, sa comptabilité, l'attestation de l'éditeur délivrée et l'attestation de départ.
4. L'attestation de départ dit, pour chaque catégorie, ce qui est effacé, ce qui est gardé, pourquoi et jusqu'à quand.
5. Règles : `outillage.md` (« Réversibilité »), `caisse-et-clotures.md` (liste fermée des effacements).

**Ce sur quoi repose la décision (à confirmer)**

- RGPD (règlement 2016/679), art. 28.3.g (choix du responsable de traitement), art. 5.1.e (durée limitée), art. 17.3.b (pas d'effacement quand une loi impose de conserver).
- Durées de 10 ans : livre des procédures fiscales (LPF) L. 102 B, portée à 10 ans par la loi n° 2026-534 du 25/06/2026, art. 36, pour les pièces dont le délai expire après le 01/01/2027 (texte lu par service-public.gouv.fr, pas sur Légifrance) ; code de commerce L. 123-22 ; code pénal R. 321-6-1 pour le registre du livre de police.
- CIBS L. 216-38 (ancien CGI 289, I, 4 et V) : conservation de l'original et du double des factures. CIBS L. 216-40 : l'assujetti conserve et archive les données de la caisse.
- BOI-TVA-DECLA-30-10-30, § 250 : l'archive peut être gardée sur un support externe ou un stockage distant.

**Questions au professionnel**

- PILIQI est-il bien sous-traitant au sens du RGPD pour ces données, et le contrat doit-il l'écrire ainsi ?
- Le code de commerce L. 123-22 ne dit pas d'où part le délai de 10 ans : faut-il prendre la clôture de l'exercice ?
- L'obligation de conserver pèse-t-elle bien sur la société, et non sur PILIQI, une fois l'export livré ?
- Le décret n° 2012-432 (conservation des dossiers du cabinet) change-t-il quelque chose pour un cabinet qui part ?

**État.** Décision prise. Réponse d'un professionnel : en attente.

## S12 · Le journal des événements techniques (JET) d'un établissement et le cabinet

**Question.** Le journal des événements techniques de l'établissement doit-il inscrire le moment où un cabinet lié, ou l'expert-comptable déclaré, obtient ou perd l'accès aux pièces de l'établissement ?

**Décision de Claude : oui, par l'événement 130, à l'ouverture et au retrait des pièces d'un établissement.** C'est un choix de PILIQI, que la loi permet sans l'imposer.

**Pourquoi**

- Le BOFiP admet « toute technique » qui détecte et trace les accès aux données de la caisse. L'ouverture des pièces à un tiers en est un.
- Aucun compte d'un cabinet n'entre dans un établissement. Le cabinet lit les pièces du client dans le dossier du client. L'événement dit donc quand cette lecture devient possible ou cesse de l'être.
- Le journal s'écrit en ajout seul et se garde 10 ans.

**Ce que PILIQI fait**

1. Quand un lien avec un cabinet, ou la déclaration d'un expert-comptable, ouvre ou retire les pièces d'un établissement, l'événement 130 s'inscrit au journal des événements de cet établissement : le lien, et les identifiants des établissements ouverts ou retirés.
2. Il s'inscrit aussi quand le client ajoute ou retire un établissement de la sélection, à l'acceptation d'une demande, à la fin d'un lien et à la révocation. Le geste peut venir du cabinet : l'écriture se fait depuis le contexte de la société cliente.
3. Le journal d'audit du client, et celui du cabinet pour un cabinet lié, inscrivent le même geste.
4. Règles : `cabinets.md` (les huit cases et les établissements ouverts), `isolation-et-lectures.md` (lecture permise pour l'événement 130).

**Ce sur quoi repose la décision (à confirmer)**

- CIBS L. 216-40 (ancien CGI 286, I, 3° bis) : les procédés de caisse « satisfont à des conditions d'inaltérabilité et de sécurisation, ainsi qu'aux conditions de conservation et d'archivage des données ».
- BOI-TVA-DECLA-30-10-30 : § 120 (« toute technique » qui détecte tout accès ou modification et trace toute modification), § 240 (traçabilité de la génération des archives).

**Questions au professionnel**

- Une inscription à l'ouverture et au retrait suffit-elle, ou faut-il aussi inscrire chaque lecture d'une pièce ?
- La décision convient-elle ?

**État.** Décision prise. Réponse d'un professionnel : en attente.

## S13 · Taux de TVA par territoire

**Question.** Quels taux de TVA PILIQI propose-t-il, et comment suit-il leurs changements ?

**Décision de Claude : une liste datée par territoire, mise à jour d'elle-même à la date d'effet de chaque loi publiée.** Le taux d'une ligne se choisit dans la liste en vigueur à la date de l'opération, dans le territoire où elle est située.

**Pourquoi**

- La TVA diffère entre la métropole continentale, la Corse et les trois départements d'outre-mer qui forment des territoires de taxation distincts.
- Tous les biens à 5,5 % ne passent pas à 2,1 % en Corse : le froid fourni par réseau, par exemple, reste au taux réduit.
- Un bien qui relève de plusieurs taux dérogatoires prend le plus bas : la loi le dit.

**Ce que PILIQI fait**

1. Le territoire est celui de l'établissement pour une vente au comptoir. Pour un bien transporté de la métropole continentale vers la Corse, et pour des travaux sur un immeuble situé en Corse, c'est la Corse ; pour des travaux d'un établissement de Corse sur un immeuble hors de Corse, la métropole continentale ; pour un service de la règle générale à un professionnel établi dans un autre des trois territoires de taxation (la métropole ; la Guadeloupe et la Martinique ; La Réunion), celui du professionnel (L. 211-92), la TVA restant due par l'établissement qui vend (L. 215-4 : l'opération n'est pas fournie depuis l'étranger). La vente porte la case « Livraison ou exécution en Corse », cochée d'office d'après l'établissement et l'adresse de livraison ou du chantier (code postal qui commence par 20), que l'établissement peut changer ; pour un bien expédié, l'établissement garde la preuve du transport.
2. Métropole continentale : 20 %, 10 %, 5,5 %, 2,1 %, 0 %. Corse : 20 %, 13 % (produits pétroliers), 10 %, 5,5 %, 2,1 %, 0,9 %, 0 %. Guadeloupe, Martinique et La Réunion : 8,5 %, 2,1 %, 1,75 %, 1,05 %, 0 %.
3. Le taux de 0 % ne se choisit qu'avec son fondement : le taux nul de la liste, ou une exonération avec son article (D7).
4. Quand un bien relève de plusieurs taux dérogatoires, PILIQI propose le plus bas et l'établissement le confirme.
5. La Guyane, Mayotte, Saint-Martin, Saint-Barthélemy et Saint-Pierre-et-Miquelon, où la TVA n'existe pas, entrent dans PILIQI (D11) ; Saint-Martin a sa TGCA, à 4 % ou 2 %.
6. Exemple, pour 100,00 € TTC : 13 % en Corse, TVA 11,50 € ; 0,9 % en Corse, TVA 0,89 € ; 1,75 % dans les départements d'outre-mer, TVA 1,72 €.
7. Les taux de la restauration, de l'hébergement et des travaux en Corse et dans les trois départements d'outre-mer suivent D4, D5 et D6.
8. Règles : `prix-et-tva.md` (« Taux de TVA »).

**Ce sur quoi repose la décision (à confirmer)**

- CIBS L. 213-150 et L. 213-151 (anciens CGI 278, 279, 296 et 297) : les taux. L. 213-152 : les règles de la Corse s'appliquent aux livraisons avec transport vers la Corse. L. 213-153 : le taux le plus bas est retenu.
- Taux particuliers : L. 213-194 (13 % en Corse) ; L. 213-169 et L. 213-231 (0,9 % en Corse, 1,75 % dans les trois départements) ; L. 213-213 et L. 213-231 (1,05 %) ; L. 213-172 et L. 213-191 (taux intermédiaire en Corse).
- Notice de la CA3 de 2026 : lignes 08, 09, 9B, T6, 10, 11, T1 à T5, TC.
- BOI-TVA-GEO-10-10, § 10 et § 20 : livraisons avec transport vers la Corse et travaux immobiliers ; CIBS L. 231-35 : immeubles et travaux immobiliers au taux intermédiaire en Corse (relecture de la TVA du 08/12/2026).
- CIBS L. 211-92 (lieu d'un service rendu à un assujetti : son établissement), L. 215-4 et L. 215-5 (seule l'opération fournie depuis l'étranger, par un fournisseur établi hors des trois territoires de taxation, est autoliquidée par le client) (second contrôle de la TVA du 08/12/2026).

**Questions au professionnel**

- La liste des taux de la Corse est-elle complète ?
- La règle du taux le plus bas s'applique-t-elle bien à tous les cumuls de taux dérogatoires ?
- Un bien expédié depuis un établissement de Corse vers le continent prend-il bien les taux du continent, comme la case décochée le fait ?

**État.** Décision prise, complétée le 08/12/2026 (relecture de la TVA : case « Livraison ou exécution en Corse » ; second contrôle : taux du territoire du professionnel pour un service de la règle générale). Maquette à mettre à jour (case sur la vente ; taux proposés d'après le territoire du client professionnel). Réponse d'un professionnel : en attente.

## S14 · Les articles du CIBS dans les mentions et les aides

**Question.** Quel article de loi PILIQI cite-t-il sur les factures et dans ses aides, depuis le passage de la TVA au code des impositions sur les biens et services (CIBS) ?

**Décision de Claude : le CIBS sur toute facture émise à partir du 01/01/2027, jamais l'ancien article du CGI.** Une facture émise avant 2027 garde le CGI et ne change jamais.

**Pourquoi**

- La TVA passe au CIBS le 01/01/2027 (ordonnance n° 2025-1247, annexe remplacée par l'ordonnance n° 2026-671). Seule la numérotation de 2026 se cite : celle de 2025 n'est jamais entrée en vigueur.
- Les anciennes références au CGI restent tolérées sur les factures jusqu'au 30/06/2028 (date reportée du 31/12/2027). PILIQI ne s'en sert pas.
- Les règles de forme et de mentions des factures restent au CGI et à son annexe II, tant que la partie réglementaire du CIBS n'est pas publiée.

**Ce que PILIQI fait**

1. Dès le 01/01/2027, date d'émission dans le calendrier de l'établissement, les mentions citent le CIBS : franchise « TVA non applicable, article L. 233-3 du CIBS » ; remboursement forfaitaire agricole « TVA non applicable, franchise agricole, article L. 255-10 du CIBS » ; export vers un territoire tiers « Exonération de TVA, art. L. 213-12, 2° et L. 213-14 du CIBS » ; livraison intracommunautaire « Exonération de TVA, art. L. 213-12, 1° et L. 213-13 du CIBS » ; livraison vers un autre territoire français « Exonération de TVA, art. L. 112-5, L. 213-12, 2° et L. 213-14 du CIBS » ; prestation à un professionnel établi dans un territoire tiers « TVA non applicable, art. L. 211-92 du CIBS » ; établissement de Guyane, de Mayotte, de Saint-Martin, de Saint-Barthélemy ou de Saint-Pierre-et-Miquelon « TVA non applicable, article L. 211-7 du CIBS », seul.
2. Un assujetti unique relève de L. 234-2.
3. Les aides et messages citent l'article du CIBS suivi de l'ancien article du CGI entre parenthèses jusqu'au 30/06/2028, puis le CIBS seul. Les aides qui parlent des règles de forme des factures citent encore l'annexe II.
4. La table des mentions est datée du 01/01/2027. Elle se relit à la parution du décret des mentions (CIBS L. 216-33).
5. Règles : `documents-de-vente.md` (mentions), `outillage.md` (mentions des factures), `facture-electronique.md`.

**Ce sur quoi repose la décision (à confirmer)**

- Ordonnance n° 2025-1247, art. 46, modifié par l'ordonnance n° 2026-671, art. 17 : les références au CGI s'entendent comme des références au CIBS, jusqu'au 30/06/2028 pour les factures. Ordonnance n° 2026-671, art. 19 : entrée en vigueur au 01/01/2027.
- Rescrit BOI-RES-TVA-000253 (07/10/2026), § 3.1, et BOI-ACTU-2026-00126 : report au 30/06/2028.
- Correspondances (table de 2026) : 293 B → L. 233-3 ; 262 et 262 ter → L. 213-12 et L. 213-13 ; 294 → L. 211-7 ; 259, 1° → L. 211-92 ; 256 C → L. 234-2 ; CGI 293 E, II : déclassé, reste au CGI.
- CIBS L. 213-12 (1° livraison intra-européenne, 2° exportation), L. 213-13 et L. 213-14 (conditions). L. 213-14 vise un transport « à destination d'un territoire tiers » ; L. 112-5, 1°, assimile à un territoire tiers chacun des cinq territoires de L. 112-4 vis-à-vis des autres (la Guadeloupe et la Martinique n'en formant qu'un), et L. 112-5, 2°, les autres pays de l'Union vis-à-vis de l'outre-mer : la livraison vers un autre territoire français cite L. 112-5 et L. 213-14, comme l'ancien art. 294, 2 du CGI la regardait comme une exportation (second contrôle de la TVA du 08/12/2026). L. 255-10 : agriculteur franchisé ; L. 255-22 : l'opération du secteur de la franchise agricole relève d'une exonération dérogatoire ; le libellé de la mention vient de la FAQ de la caisse, pas d'un texte qui l'impose (relecture de la TVA du 08/12/2026).
- Article douteux : la franchise a deux candidats, L. 233-3 (définition de l'entreprise franchisée, retenu comme la table de concordance) et L. 233-21 (la « dispense »). Aucun texte officiel ne donne encore le libellé de la mention au CIBS.
- CIBS L. 112-2, 2°, dans sa rédaction de l'ordonnance n° 2026-671 (art. 1er, en vigueur le 01/01/2027) : une liste fermée de territoires exclus du champ de la TVA (Saint-Martin, mont Athos, Canaries, îles Åland, Campione d'Italia), qui ne nomme aucun département d'outre-mer ; L. 112-4 : cinq territoires, la Guadeloupe et la Martinique n'en formant qu'un ; L. 112-5 : chacun est un territoire tiers vis-à-vis des autres, et les autres pays de l'Union le sont vis-à-vis de l'outre-mer (Légifrance, LEGIARTI000044604219, lu le 08/12/2026).
- Mention des cinq territoires sans TVA : L. 211-7, premier alinéa, limite la TVA aux opérations situées sur les trois territoires de taxation ; aucun texte n'impose de mention sur une vente hors du champ de la TVA française ; L. 112-2 ne sert qu'aux échanges avec les territoires de taxation (export, prestation de L. 211-92) : la mention cite L. 211-7 seul (point de droit tranché par Claude le 08/12/2026).

**Questions au professionnel**

- La mention de franchise doit-elle citer L. 233-3 ou L. 233-21 ?
- Faut-il préférer la référence à l'article 284 de la directive 2006/112/CE, que l'art. 293 E, II admet aussi ?
- Quel est le libellé officiel des mentions, à la parution du décret de L. 216-33 ?
- La mention du remboursement forfaitaire agricole doit-elle citer L. 255-10 (l'agriculteur franchisé) ou L. 255-22 (l'exonération) ?

**État.** Décision prise, complétée le 08/12/2026 (relecture de la TVA : alinéas des mentions d'exonération, mention du remboursement forfaitaire agricole ; second contrôle : mention des trois collectivités, L. 211-7 seul, point de droit tranché par Claude ; livraison vers un autre territoire français, L. 112-5 et L. 213-14). Maquette à mettre à jour (`maquette/demo/app-vente.js`, nature `livraison_dom` : nom, mention, sens des flux). Réponse d'un professionnel : en attente.

## S15 · Fin du régime simplifié et exercice décalé

**Question.** Que fait PILIQI pour les sociétés qui étaient au régime simplifié de TVA, supprimé le 01/01/2027, en particulier celles dont l'exercice n'est pas l'année civile ?

**Décision de Claude : aucun régime simplifié, aucune CA12 dans PILIQI ; un message qui donne les dates à la société dont l'exercice se clôt en 2027.** Le régime simplifié agricole, lui, demeure (D3).

**Pourquoi**

- La loi n° 2025-127 (art. 38) supprime le régime simplifié d'imposition en matière de TVA à compter du 01/01/2027.
- Une société à exercice décalé reste au régime simplifié jusqu'à la clôture de son exercice 2026/2027.
- PILIQI ne voit ni la clôture ni la dernière déclaration annuelle : il informe, il ne déclare pas.

**Ce que PILIQI fait**

1. PILIQI ne calcule jamais de CA12. La dernière se traite dans la comptabilité de la société ou du cabinet.
2. Exercice civil : la dernière CA12, celle de 2026, se dépose au plus tard le 04/05/2027. Les CA3 commencent en janvier 2027 (mensuel) ou au premier trimestre 2027 (trimestriel).
3. Exercice ouvert en 2026 et clos entre janvier et novembre 2027 : la société reste au régime simplifié jusqu'à la clôture. Un message donne quatre dates : la dernière CA12E, dans les 3 mois de la clôture ; la première CA3, au premier mois ou trimestre qui suit la clôture ; l'acompte de juillet 2027, dû seulement pour une clôture entre juillet et novembre 2027 et si la TVA exigible de l'exercice précédent dépasse 1 000 € ; aucun acompte en décembre 2027.
4. Jusqu'à la clôture, la page TVA montre les montants du mois à titre d'information, sans déclaration à remplir. Le crédit de départ est alors le crédit à reporter de la dernière CA12E, et la chaîne du crédit part de la première CA3.
5. PILIQI demande la date de clôture à toute société dont l'exercice ouvert en 2026 n'est pas clos.
6. Règles : `tva-exigible-et-regimes.md` (« Fin du régime simplifié »), `charges-et-tva.md` (« Crédit de TVA de départ »), `societe-et-etablissements.md` (« Identité et réglages communs »).

**Ce sur quoi repose la décision (à confirmer)**

- Actualité d'impots.gouv.fr du 22/09/2026 (modifiée le 23/09/2026) : suppression, dates de dépôt, acomptes.
- Loi n° 2025-127 du 14/02/2025, art. 38, connue par l'actualité et par le rescrit, pas lue sur Légifrance.
- BOI-RES-TVA-000253, § 2.4 : CGI 302 septies A abrogé avec le régime simplifié ; CGI 287 déclassé et maintenu.

**Questions au professionnel**

- Le message des quatre dates est-il complet et exact pour un exercice décalé ?
- La société qui ne trouve pas son cas dans le message doit-elle être renvoyée à son comptable ?
- Le crédit de départ d'un exercice décalé est-il bien celui de la dernière CA12E ?

**État.** Décision prise, complétée le 08/12/2026 (relecture de la TVA : crédit de départ de l'exercice décalé). Réponse d'un professionnel : en attente.

## S16 · Rythme de la CA3 : seuils, passage d'office, arrondi à l'euro

**Question.** Qui choisit le rythme de la CA3, que fait PILIQI quand un seuil est dépassé, et comment la CA3 s'arrondit-elle ?

**Décision de Claude : le rythme se choisit sans valeur par défaut, le passage au mensuel est d'office dès le mois du dépassement et se valide d'un geste, et seule la CA3 s'arrondit à l'euro.**

**Pourquoi**

- La loi fixe le rythme : trimestriel quand le chiffre d'affaires (acquisitions taxables comprises) n'excède ni 1 000 000 € l'année précédente ni 1 100 000 € l'année en cours ; mensuel au-delà, ou sur option.
- Le passage au mensuel est une obligation de l'entreprise, qui joue sans attendre l'administration.
- PILIQI ne voit ni les acquisitions taxables ni les ventes faites ailleurs : il alerte, il ne change rien seul et ne bloque rien.

**Ce que PILIQI fait**

1. Le rythme se choisit dans les réglages fiscaux de la société, sans valeur par défaut. PILIQI compte les seuils en HT, sur les ventes de tous les établissements.
2. Quand les ventes que PILIQI voit franchissent un seuil, l'« À faire » le dit aussitôt au propriétaire et à l'administrateur qui peut modifier les réglages fiscaux, avec le mois du dépassement et ce que la déclaration doit reprendre : toutes les opérations depuis le premier jour du trimestre civil en cours. Le changement se valide d'un geste, avec effet au mois du dépassement.
3. L'option pour le mensuel prend effet le premier jour du trimestre civil qui suit la demande, ou d'un trimestre plus tardif choisi. PILIQI enregistre la date d'effet.
4. Le rythme règle aussi l'e-reporting : données de transaction une fois par mois au trimestriel, par décade au mensuel ; données de paiement une fois par mois dans les deux cas.
5. Tout se calcule en centimes. Seule la CA3 s'arrondit à l'euro le plus proche (moins de 0,50 € négligé, 0,50 € et plus compté pour 1 €), une fois, ligne par ligne, au moment où elle se prépare. La TVA déduite s'arrondit catégorie par catégorie. Les totaux sont les sommes des lignes arrondies. La ligne 22 de la déclaration suivante reprend la ligne 27 déposée, en euros. La taxe de chaque ligne de taux est la plus haute de la somme des TVA enregistrées, arrondie à l'euro, et de la base arrondie × le taux, arrondie de même, comme l'état de la TGCA ; quand le formulaire calcule lui-même la base × le taux et que la TVA enregistrée est plus haute, l'excédent va sur la ligne « Sommes à ajouter ». Exemple : 10 000 tickets de 10,04 € TTC à 20 % : TVA enregistrée 16 700,00 €, base 83 700,00 € ; taxe déclarée 16 740 €.
6. L'écart entre la TVA nette en centimes et celle déclarée en euros va, en comptabilité, sur un compte d'écart d'arrondi paramétrable. Exemple : 462,48 € calculés, 462 € déclarés, 0,48 € à l'écart. Les débours n'entrent dans aucune ligne ; une vente à distance d'un petit vendeur à distance se déclare comme une vente en France, sur la ligne de son taux.
7. Règles : `tva-exigible-et-regimes.md` (« Rythme de la CA3 »), `charges-et-tva.md` (« Déclaration de TVA (CA3) »), `societe-et-etablissements.md` (« Rythme de la CA3 »), `facture-electronique.md`.

**Ce sur quoi repose la décision (à confirmer)**

- Actualité d'impots.gouv.fr du 22/09/2026 : seuils, option, relèvement d'office au réel normal mensuel, première déclaration mensuelle au titre du mois du dépassement, fréquences de l'e-reporting.
- CGI 287 (déclassé, resté au CGI), dans sa rédaction de 2027 : non lue sur Légifrance.
- Notice de la CA3 de 2026 : arrondi à l'euro, TVA déduite arrondie par catégorie, crédit reporté ligne 22.
- CIBS L. 212-9, 2° et L. 215-11 : la taxe mentionnée sur une facture est due, et la taxe d'une opération est sa base × son taux ; L. 213-73 et L. 213-74 : débours hors base ; L. 232-16 : petit vendeur à distance. Non vérifiés : le formulaire en ligne calcule-t-il seul la taxe de chaque ligne ; la ligne « Sommes à ajouter » de la notice de 2027 (relecture de la TVA du 08/12/2026).
- Lecture de PILIQI : le chiffre d'affaires des seuils s'entend hors taxe, comme le formulaire, ce que le texte de l'actualité ne dit pas.

**Questions au professionnel**

- Le chiffre d'affaires des seuils s'entend-il bien hors taxe ?
- L'écart d'arrondi, écrit sur un compte paramétrable, convient-il ?
- La notice de la CA3 de 2027 change-t-elle des numéros de lignes ?
- La taxe de chaque ligne prise au plus haut de la TVA enregistrée et de la base × le taux convient-elle, et où va l'excédent ?

**État.** Décision prise, complétée le 08/12/2026 (relecture de la TVA : taxe de chaque ligne au plus haut, débours, ventes à distance). Réponse d'un professionnel : en attente.

## S17 · Caisse sécurisée et attestation de l'éditeur

**Question.** Comment PILIQI prouve-t-il que sa caisse est conforme, et comment en parle-t-il ?

**Décision de Claude : une attestation individuelle de l'éditeur par établissement, et le mot « caisse sécurisée », jamais « certifiée ».**

**Pourquoi**

- La loi n° 2026-103 (art. 125) rétablit l'attestation individuelle de l'éditeur, conforme à un modèle de l'administration, à côté du certificat d'un organisme accrédité.
- PILIQI n'a pas de certificat d'un organisme accrédité : il ne peut pas dire « certifiée ».
- Le BOFiP permet une seule attestation pour des caisses absolument identiques d'une même entité. Une par établissement est permise et suit le SIRET.

**Ce que PILIQI fait**

1. Il délivre une attestation de l'éditeur par établissement, même pour plusieurs établissements d'une même société, conforme au modèle de l'administration.
2. Il dit partout « caisse sécurisée ».
3. L'attestation et les aides citent l'art. L. 216-40 du CIBS (ancien CGI 286, I, 3° bis) pour l'obligation de la caisse, et les art. 286, I, 3° bis et 1770 duodecies du CGI, dans leur rédaction issue de la loi n° 2026-103, pour la preuve par l'attestation.
4. Le volet 2 est signé par le représentant légal de la société ou son mandataire.
5. Règles : `caisse-et-clotures.md` (« Attestation »).

**Ce sur quoi repose la décision (à confirmer)**

- Loi n° 2026-103 du 19/02/2026, art. 125 : complète le 3° bis du I de l'art. 286 du CGI par « ou par une attestation individuelle de l'éditeur, conforme à un modèle fixé par l'administration », et l'art. 1770 duodecies.
- BOI-ACTU-2026-00073 : attestation rétablie à compter du 21/02/2026. BOI-TVA-DECLA-30-10-30, § 270 et § 280.
- BOI-RES-TVA-000253, § 2.7 : une modification apportée au seul CGI avant 2027 reste applicable après le 01/01/2027.
- Point à surveiller : l'ordonnance n° 2025-1247 (art. 9, 9°) réécrit l'art. 1770 duodecies sans le mot « attestation » ; la loi n° 2026-103, postérieure, le rétablit. Les versions consolidées de 286 et de 1770 duodecies au 01/01/2027 n'ont pas été lues. Le décret prévu par L. 216-40 n'est pas paru.

**Questions au professionnel**

- L'attestation individuelle reste-t-elle valable après le 01/01/2027, malgré la réécriture de l'art. 1770 duodecies par l'ordonnance ?
- Une attestation par établissement convient-elle, ou une seule par société suffit-elle ?
- Le décret de L. 216-40, à sa parution, garde-t-il l'attestation ?

**État.** Décision prise. Maquette à mettre à jour (EF-M18-17 et les écrans disent encore « certifiée »). Réponse d'un professionnel : en attente.

## S18 · TVA non récupérable sur les charges

**Question.** Quelle part de la TVA d'une charge PILIQI propose-t-il comme déductible, selon la nature de la charge ?

**Décision de Claude : un tableau de pourcentages par nature de ligne, que le comptable corrige toujours, jamais au-delà de la TVA écrite sur la facture du fournisseur.**

**Pourquoi**

- La loi exclut de la déduction certains biens et services : véhicules de tourisme, logement fourni sans contrepartie, transport de personnes, cadeaux de plus de faible valeur, une fraction du carburant.
- Les exceptions de la loi changent le résultat (véhicule revendu neuf, gardien logé, transport du personnel). La ligne les choisit.
- Le dépassement du seuil des cadeaux a un effet sur les cadeaux déjà déduits : la loi les assimile à une livraison à titre onéreux.

**Ce que PILIQI fait**

1. La nature de chaque ligne se choisit à la saisie. Elle donne la TVA déductible proposée, avec une phrase grise qui dit pourquoi : véhicule de tourisme ou mixte (achat, location, réparation, entretien, pièces, accessoires, lubrifiants) 0 €, sauf revente neuve, location, transport de personnes pour autrui ou auto-école, dix places ou plus pour le personnel, aménagement pour chevaux : 100 % ; véhicule utilitaire et son carburant 100 % ; carburant d'un véhicule exclu : gazole et essence (E85 compris) 80 %, GPL et gaz naturel 50 %, carburéacteurs 0 €, électricité de recharge 100 % ; logement fourni sans contrepartie 0 €, sauf gardien ou concierge 100 % ; transport de personnes 0 €, sauf transport du personnel par un contrat permanent 100 % ; toute autre nature : toute la TVA. Deux lignes d'une même pièce peuvent avoir deux natures.
2. La TVA déductible d'une ligne est la TVA écrite sur la pièce du fournisseur × le pourcentage, arrondie une fois au centime le plus proche. Exemple : gazole, TVA de 10,01 € : 8,01 € déductibles ; GPL, TVA de 7,35 € : 3,68 € déductibles.
3. Cadeaux : la ligne demande le bénéficiaire. PILIQI cumule la valeur TTC par bénéficiaire, par année civile et par nature d'article. Tant que le cumul reste sous le seuil, toute la TVA se déduit. La ligne qui le dépasse, et chaque suivante du même cumul, n'a pas de TVA déductible.
4. Chaque cadeau du même cumul dont la TVA était déjà déduite reçoit alors une TVA collectée sur la déclaration en cours, au taux du bien, sur sa valeur d'achat HT, par une écriture qui désigne sa charge. Rien ne se reverse. Exemple : trois cadeaux de 30,00 € TTC au même client : le troisième porte le cumul à 90,00 € (au-delà de 73 €) et n'a pas de TVA déductible ; les deux premiers donnent 2 × (25,00 € × 20 %) = 10,00 € de TVA collectée.
5. Le seuil est un paramètre daté, pris à sa date d'effet de l'arrêté (73 € TTC aujourd'hui), jamais au-delà de la limite légale de 100 €, limite indexée.
6. Règles : `charges-et-tva.md` (« Propositions, que le comptable corrige toujours »), `tva-exigible-et-regimes.md` (« TVA d'une période »).

**Ce sur quoi repose la décision (à confirmer)**

- CIBS (annexe A de l'ordonnance n° 2026-671) : L. 221-36 (ancien CGI, annexe II, art. 206, IV, 2, 6° : véhicules exclus et exceptions) ; L. 221-31 (réparation) ; L. 221-37 (pièces, accessoires, lubrifiants) ; L. 221-38 (carburant : fraction non déductible de 20 % pour gazole et essence, 50 % pour GPL et gaz naturel, 100 % pour les carburéacteurs) ; L. 221-33 (logement) ; L. 221-35 (transport de personnes) ; L. 221-24 à L. 221-27 (cadeaux) ; L. 213-59 (base de la livraison assimilée : valeur d'achat).
- CGI, annexe IV, art. 28-00 A : 73 € TTC par objet et par an pour un même bénéficiaire. BOI-TVA-DED-30-30-10 et BOI-TVA-DED-30-30-40 (logement de gardiennage, carburant).
- Articles douteux : L. 221-37 renvoie à la lettre aux véhicules « mentionnés aux 1° à 5° de l'article L. 221-36 », qui sont ceux que l'article excepte. PILIQI l'applique aux véhicules exclus, comme l'ancien texte. Les articles L. 312-2 et L. 312-22 (catégories fiscales des carburants) n'ont pas été lus.
- Les exclusions et limites du droit à déduction portent sur chaque bien ou service (L. 221-27 pour les cadeaux, par exemple), donc sur chaque ligne d'une pièce (relecture de la TVA du 08/12/2026).
- Lectures de PILIQI : le cumul de L. 221-27 s'applique au seuil de 73 € ; l'électricité est déductible à 100 % car le tableau de L. 221-38 ne la vise pas. La ligne de la CA3 de la TVA collectée d'une livraison assimilée n'a pas été vérifiée.

**Questions au professionnel**

- L. 221-37 vise-t-il bien les véhicules exclus (et non ceux qu'il excepte) ?
- Le cumul des cadeaux s'apprécie-t-il bien par bénéficiaire, par année civile et par nature d'article, au seuil de 73 € ?
- La TVA collectée sur les cadeaux déjà déduits va-t-elle sur la ligne de la CA3 que PILIQI retient ?
- L'électricité de recharge est-elle bien déductible à 100 % ?

**État.** Décision prise, complétée le 08/12/2026 (relecture de la TVA : nature par ligne). Maquette à mettre à jour (nature choisie ligne par ligne). Réponse d'un professionnel : en attente.

## S19 · TVA des prestations de services : exigible à l'encaissement

**Question.** À quel moment la TVA d'une prestation de services devient-elle exigible, et comment PILIQI la répartit-il sur chaque encaissement ?

**Décision de Claude : exigible à chaque encaissement, sauf option pour les débits, calculée une seule fois à l'enregistrement de l'encaissement.**

**Pourquoi**

- Pour un service, la loi rend la TVA exigible à chaque perception d'une contrepartie. Pour une livraison de biens, elle l'est à la livraison, ou plus tôt à l'acompte.
- La TVA à payer, la CA3 et l'e-reporting suivent cette exigibilité : un service compte dans le mois de son encaissement, pas dans celui de sa facture.
- La société peut opter pour les débits : la TVA est alors exigible à l'émission de la facture.

**Ce que PILIQI fait**

1. Une seule répartition des encaissements, gardée à chaque événement (paiement, contre-passation, avoir, utilisation d'un crédit), sert à la TVA exigible, à sa base HT, à la CA3, à la TGCA de Saint-Martin, aux acomptes et à l'e-reporting des paiements. Les parts d'un document, dans l'ordre (services par taux croissant, lignes sur la marge, biens par taux croissant, lignes sans TVA, débours, taxe de séjour), se répartissent en cumul : C(k) = arrondi(E' × (P(1) + … + P(k)) ÷ T), où E' est l'encaissé, au plus le TTC T du document ; la TVA cumulée de chaque part est arrondi(V(k) × E' ÷ T), calculée depuis l'encaissé, jamais depuis la part arrondie ; chaque événement garde la différence avec le cumul précédent. Quand tout est encaissé, le cumul égale la TVA du document : aucun « reste » n'est à prendre.
2. Un avoir sur un document de services diminue la TVA déjà exigible quand la contrepartie est rendue : pour sa part imputée sur ce qui restait dû, le jour de son émission ; pour le crédit qui reste au client, le jour où il règle une autre vente, à proportion de ce qu'il en règle ; sous l'option pour les débits, le jour de l'avoir. Ce crédit garde sa répartition tant qu'il n'est pas utilisé.
3. L'option pour les débits est un réglage daté de la société, global pour tous ses services, de tous ses établissements. Elle prend effet par défaut le premier jour du mois qui suit le choix, ou à la date que l'administration a fixée à la société. Chaque facture, ticket ou avoir qui contient un service, émis sous l'option, porte la mention « Option pour le paiement de la taxe d'après les débits ».
4. Les encaissements de services de particuliers se transmettent en données de paiement, ventilés par taux.
5. Exemple : facture de services de 1 200,00 € TTC à 20 % (TVA 200,00 €). Encaissement de 500,00 € en mars : TVA exigible 83,33 €, en CA3 de mars. Solde de 700,00 € en avril : 116,67 €, en CA3 d'avril. Sous l'option pour les débits, facture émise en février : 200,00 € en CA3 de février.
6. Une livraison de biens compte au mois de sa date de livraison, celle du document quand il n'en porte pas d'autre. Exemple : facture du 05/02 pour une livraison du 28/01, 1 200,00 € TTC à 20 % : 200,00 € en CA3 de janvier. La restauration sur place et les repas d'un hébergement sont des services (D4). Un achat compte au mois de la date de sa facture.
7. Un paiement a une date de réception, au plus tard le jour de sa saisie, qui fixe le mois de sa TVA : un virement reçu le 31/01 et saisi le 02/02 rend la TVA exigible en janvier. Un paiement reçu avant tout document de sa vente suit S20, point 6.
8. Retard (décision de Claude) : un montant dont le mois est dans une période déjà déclarée (livraison, encaissement, acompte, régularisation d'acomptes, minoration d'un avoir ou d'un crédit utilisé, achat, charge validée) compte sur la déclaration en cours, jamais dans la période déclarée, qui garde le montant de sa CA3 ; la CA3 en cours le reprend sur la ligne que sa notice donne aux régularisations. Un message, sur la page TVA, pour qui voit la TVA de la société, dit le retard et le mois d'origine, et, pour une TVA due, que des intérêts de retard peuvent être dus ; pour une TVA à déduire ou une minoration, qu'elle se reporte sur la déclaration en cours. Exemple : un virement de 1 200,00 € TTC pour un service à 20 %, reçu le 28/02, saisi le 20/03, après le dépôt de la CA3 de février le 19/03 : février garde sa CA3, et les 200,00 € comptent sur la CA3 de mars, avec le message.
9. Exemples de la répartition : main-d'œuvre de 120,00 € TTC à 20 % et débours de 29,76 €, 100,00 € reçus : TVA 13,35 €, part 80,13 €, base 66,78 €, débours 19,87 € ; réparation de 60,00 € (TVA 10,00 €) et article de 40,00 € payés 100,00 €, puis la réparation annulée : le crédit de 60,00 € garde sa TVA de 10,00 €, puis rend − 3,33 € le jour où il règle 20,00 € d'une autre vente et − 6,67 € le jour où il règle les 40,00 € restants.
10. Règles : `tva-exigible-et-regimes.md` (« TVA d'une période », « Répartition des encaissements », « Régime de TVA daté »), `facture-electronique.md` (« Encaissement des services »), `documents-de-vente.md` (mentions), `prix-et-tva.md` (« Biens et services »), `paiements-et-avoirs.md`.

**Ce sur quoi repose la décision (à confirmer)**

- CIBS L. 214-6 (ancien CGI 269, 2, c) : exigibilité à chaque perception, option pour les débits. L. 214-9 : l'option porte sur l'ensemble des opérations de la catégorie. L. 214-10 : modalités fixées par arrêté, non lu. L. 214-2 (ancien CGI 269, 2, a) : exigibilité d'une livraison.
- CGI, annexe II, art. 242 nonies A, I, 11° bis : mention de l'option pour les débits.
- CIBS L. 214-6, deuxième alinéa : minoration à la restitution de la contrepartie ; L. 214-2, 2° : exigibilité à la livraison. Relecture de la TVA du 08/12/2026 : une seule répartition, la TVA calculée depuis l'encaissé (depuis la part arrondie, l'exemple de la main-d'œuvre donnerait 13,36 € au lieu de 13,35 €).
- impots.gouv.fr, fiche « Données de transaction (e-reporting) », août 2026.
- Non vérifié : la date d'effet par défaut au mois suivant vient de la pratique doctrinale ; la date à partir de laquelle le 11° bis s'impose à une PME n'a pas été vérifiée (PILIQI écrit la mention dès l'option).
- Retard (point 8) : L. 214-2 et L. 214-6 fixent le mois où la TVA devient exigible, donc celui où elle aurait dû être déclarée. Reporter le montant oublié sur la déclaration en cours est une décision de Claude, la même que pour la correction d'une charge ; aucune source lue ne la fonde. Les intérêts de retard ne valent que pour une taxe due payée en retard, jamais pour une déduction ou une minoration reportée. Non relus : la ligne de régularisation de la notice de la CA3 de 2027 et le délai d'une déduction omise, relus au lot qui les code (second contrôle de la TVA du 08/12/2026).

**Questions au professionnel**

- La date d'effet de l'option, le premier jour du mois qui suit, convient-elle ?
- La répartition cumulée des encaissements, la TVA calculée depuis l'encaissé, convient-elle ?
- Une part de − 0,01 € sur un paiement positif est-elle acceptée par l'e-reporting des paiements ?
- Quelle date de réception retenir pour un chèque ?
- La mention est-elle exigée dès l'option, ou seulement à une date liée au calendrier de la facture électronique ?
- Un montant d'une période déjà déclarée se reporte-t-il bien sur la déclaration en cours, et sur quelle ligne de la CA3 ?

**État.** Décision prise, complétée le 08/12/2026 (relecture de la TVA : répartition cumulée, minoration à la restitution, livraison au mois de sa livraison, date de réception ; second contrôle : tout montant d'une période déjà déclarée sur la déclaration en cours, décision de Claude, achat au mois de sa facture). Maquette à mettre à jour (répartition des encaissements, date de réception, montant d'une période déclarée reporté avec son message sur la page TVA). Réponse d'un professionnel : en attente.

## S20 · Acomptes reçus avant la facture

**Question.** Comment PILIQI enregistre-t-il un acompte, et comment sa TVA se retrouve-t-elle sur la facture finale ?

**Décision de Claude : tout acompte s'enregistre dans la caisse sécurisée, avec sa TVA exigible à l'encaissement, qu'il s'agisse d'un bien ou d'un service.**

**Pourquoi**

- La loi rend la TVA exigible à la perception d'une contrepartie avant le fait générateur : un acompte d'un bien comme d'un service.
- Une facture est obligatoire pour un acompte reçu d'un assujetti ou d'une personne morale.
- La facture finale ne doit pas compter deux fois la TVA déjà déclarée.

**Ce que PILIQI fait**

1. L'acompte désigne toujours le devis qu'il paie. Il donne une facture d'acompte à un professionnel (assujetti ou personne morale), dans la série des factures, un reçu d'acompte numéroté à un particulier, dans sa série « RAC », par établissement et par année.
2. Sa TVA se calcule une fois et se garde : les acomptes d'un devis se répartissent sur ses parts comme les encaissements d'un document (S19), en cumul ; TVA cumulée de chaque taux = arrondi(TVA de ce taux au devis × acomptes cumulés ÷ TTC du devis). Une ligne sur la marge porte sa part de la TVA de sa marge, jamais imprimée ; les débours, la taxe de séjour et les lignes sans TVA, aucune.
3. La facture finale porte toutes ses lignes et leur TVA, puis déduit ses acomptes ; ils s'y répartissent de nouveau, et la différence par taux avec la TVA déjà comptée est une régularisation au mois de la facture. La TVA qui reste à chaque taux n'est jamais négative. Le TTC de la facture n'est jamais inférieur à ses acomptes : un acompte en trop se constate par un avoir d'acompte, qui donne un crédit au client, et dont la TVA se minore au mois où ce crédit est utilisé, par la répartition du crédit resté au client (L. 214-2, dernier alinéa, pour des biens ; L. 214-6, deuxième alinéa, pour des services).
4. Exemple : devis de 1 000,00 € TTC à 20 %, acompte de 300,00 € : TVA de l'acompte 50,00 € ; TVA de la facture 166,67 € ; exigible à la livraison 116,67 € pour 583,33 € HT ; reste à payer 700,00 €. Devis de 1 100,00 € (1 000,00 € à 20 %, 100,00 € à 10 %), acompte de 550,00 € : TVA 83,34 € et 4,55 € ; facture finale sans la ligne à 10 % : 91,67 € pour l'acompte, régularisation de + 8,33 € à 20 % et − 4,55 € à 10 %, 75,00 € exigibles à la livraison.
5. L'acompte d'un bien vendu à un particulier entre dans les données de transaction du jour de son encaissement. Celui d'un service entre dans les données de paiement.
6. Paiement reçu avant tout document de sa vente (ni devis, ni facture, ni ticket ; décision de Claude) : il règle un document fait après sa réception, jamais antidaté, sa date de réception précédant alors celle de ce document. Reçu avant la livraison ou la prestation, c'est un acompte, sur la facture d'acompte ou le reçu d'acompte d'un devis, fait au besoin le jour de sa saisie, qui imprime « Date de versement de l'acompte : … » ; sa TVA, de biens comme de services, compte au mois de sa réception. Reçu après, il règle la facture, ou le ticket fait hors de la caisse, qui porte la date de la livraison ou de la prestation : la TVA des biens compte au mois de leur livraison, celle des services au mois de sa réception. Si ce mois est déjà déclaré, la TVA compte sur la déclaration en cours (S19, point 8). Le paiement compte dans la clôture du jour de sa saisie. Exemples : un virement de 1 200,00 € TTC reçu le 28/02 sans aucun document, pour une prestation à 20 % à faire en mars, saisi le 02/03 : devis et facture d'acompte du 02/03, « Date de versement de l'acompte : 28/02 », TVA de 200,00 € exigible en février ; une réparation de 120,00 € TTC à 20 % faite le 25/02, payée le 28/02 et facturée le 02/03 : TVA de 20,00 € exigible en février.
7. Règles : `tva-exigible-et-regimes.md` (« Répartition des encaissements »), `documents-de-vente.md` (« Acomptes »), `prix-et-tva.md` (« Acomptes »), `paiements-et-avoirs.md` (« Acompte »), `facture-electronique.md` (« Acomptes »), `caisse-et-clotures.md`.

**Ce sur quoi repose la décision (à confirmer)**

- CIBS L. 214-2, 1° et L. 214-6 (voir S19). L. 216-32 (ancien CGI 289, I, 1, c) : facture pour toute contrepartie perçue avant le fait générateur. L. 216-30 (ancien CGI 289, I, 1, a et b) : facture obligatoire pour un assujetti ou une personne morale.
- L. 214-2, dernier alinéa, et L. 214-6 : minoration à la restitution. Ancien art. 242 nonies A de l'annexe II au CGI : numéro unique, séquence chronologique et continue, séries distinctes possibles ; le reçu d'acompte n'est pas une facture (relecture de la TVA du 08/12/2026).
- BOI-TVA-DECLA-30-10-30, § 1 et § 50 ; impots.gouv.fr, fiche e-reporting : « Date de l'acompte versé ».
- Non lus : les spécifications externes de l'e-reporting (champ exact de l'acompte d'un bien vendu à un particulier) ; BOI-TVA-BASE-20-10. Les arrhes gardées après l'annulation d'une commande ne sont pas traitées.
- Point 6 : CIBS L. 214-2, 1° et 2°, et L. 214-6 (exigibilité à la perception avant le fait générateur, à la livraison, à chaque encaissement d'un service) ; impots.gouv.fr, « Données de facture » (mise à jour d'août 2026, art. 41 septies D de l'annexe IV au CGI) : la date de versement de l'acompte, quand elle diffère de la date d'émission de la facture, est une donnée de la facture. Ne jamais antidater le document garde les séries continues et chronologiques (ancien art. 242 nonies A de l'annexe II au CGI). La forme est une décision de Claude (second contrôle de la TVA du 08/12/2026).

**Questions au professionnel**

- La répartition des acomptes sur la facture finale, avec une régularisation par taux, convient-elle ?
- La série propre du reçu d'acompte convient-elle ?
- Comment traiter les arrhes gardées après l'annulation d'une commande ?
- Où va l'acompte d'un bien vendu à un particulier dans l'e-reporting ?
- Le paiement reçu avant tout document, enregistré sur un document fait après lui et jamais antidaté, convient-il ?

**État.** Décision prise, complétée le 08/12/2026 (relecture de la TVA : répartition des acomptes, régularisation, avoir d'acompte, séries ; second contrôle : paiement reçu avant tout document, décision de Claude ; minoration de l'avoir d'acompte). Maquette à mettre à jour (son message « ne s'enregistre pas encore » se retire ; régularisation, avoir d'acompte, série « RAC » ; paiement reçu avant tout document et « Date de versement de l'acompte »). Réponse d'un professionnel : en attente.

## S21 · Rachat sans pièce d'identité

**Question.** Un établissement peut-il enregistrer un rachat à un particulier sans pièce d'identité, la compléter après, ou garder une copie de la pièce ?

**Décision de Claude : non. Un rachat ne s'enregistre qu'avec la pièce présentée sur le moment, et PILIQI ne garde aucune copie ni photo de la pièce.** Cette décision remplace celle de LP3.

**Pourquoi**

- Le code pénal veut que le registre permette d'identifier les personnes qui ont vendu : leur identité et les références de la pièce qu'elles produisent. Il ne demande pas la copie de la pièce.
- Une copie de pièce d'identité est une donnée sensible. Le RGPD limite les données à ce qui est nécessaire (art. 5.1.c).
- Un registre électronique doit être intangible : une erreur se corrige par une mention datée, jamais en changeant la ligne.

**Ce que PILIQI fait**

1. Un rachat à un particulier, ou un dépôt, ne s'enregistre qu'avec, au moment même : le nom, les prénoms, la qualité et le domicile du vendeur ; la nature, le numéro et la date de délivrance de la pièce d'identité qu'il produit, avec l'autorité qui l'a établie ; la description de chaque objet (numéro de série s'il en a un) ; le prix de chaque objet ou du lot et le mode de règlement.
2. Sans pièce produite, le rachat est refusé. La « pièce oubliée complétée après » disparaît.
3. PILIQI ne demande ni ne garde aucune copie ni photo de la pièce. Le bouton « Copie de la pièce » n'existe pas.
4. Une erreur de saisie se corrige par une mention datée ajoutée à la ligne ; la ligne d'origine ne change pas.
5. Règles : `achats-et-stock.md` (« Livre de police et objets d'occasion », « Le rachat »), `cabinets.md` (le cabinet ne voit ni le numéro ni la copie de la pièce).

**Ce sur quoi repose la décision (à confirmer)**

- Code pénal, art. R. 321-3 : nom, prénoms, qualité et domicile, et « la nature, le numéro et la date de délivrance de la pièce d'identité produite », avec l'autorité.
- Code pénal, art. 321-7 : l'omission de tenir le registre jour par jour est punie de six mois d'emprisonnement et de 30 000 € d'amende. Art. R. 321-4 (numéro d'ordre), R. 321-5 (prix et mode de règlement), R. 321-6-1 (intégrité et intangibilité).
- RGPD, art. 5.1.c. L'avis de la CNIL sur la copie d'une pièce d'identité n'a pas été lu : la décision n'en dépend pas, puisqu'aucune copie n'est prise.

**Questions au professionnel**

- Un rachat peut-il vraiment se refuser faute de pièce, ou la loi admet-elle un autre justificatif du vendeur ?
- Ne garder aucune copie de la pièce suffit-il à prouver que la pièce a été vue ?

**État.** Décision prise. Maquette à mettre à jour (retirer la copie de la pièce, le bouton « Copie de la pièce » appliqué à la version 31, et le geste « Compléter la pièce d'identité » après le rachat). Réponse d'un professionnel : en attente.

## S22 · Effacer l'identité du vendeur au bout de dix ans

**Question.** Quand l'identité du vendeur s'efface-t-elle de la ligne du livre de police, et que reste-t-il ?

**Décision de Claude : le lendemain du dixième anniversaire de la clôture de l'exercice de l'inscription.** La ligne reste, sans l'identité.

**Pourquoi**

- Le registre se garde 10 ans à compter de l'enregistrement. Le point de départ choisi, la clôture de l'exercice, est le plus tardif des départs possibles : la date tombe toujours après les 10 ans du registre.
- La ligne sert aussi de pièce justificative du prix d'achat, base de la marge.
- Le RGPD veut une durée de conservation limitée, sauf obligation légale (art. 5.1.e et 17.3.b).

**Ce que PILIQI fait**

1. L'identité du vendeur (nom, prénoms, domicile, nature, numéro, date et autorité de la pièce) s'efface de la ligne le lendemain du dixième anniversaire de la clôture de l'exercice de son inscription.
2. La ligne reste, avec son numéro d'ordre, sa date, la qualité du vendeur (particulier ou professionnel), ses objets, ses prix et son mode de règlement.
3. Cet effacement entre dans la liste fermée des effacements. La base ne permet sur la ligne que lui, par une seule fonction, inscrite au journal d'audit.
4. Exemple : rachat inscrit le 15/03/2027, exercice clos le 31/12/2027. Le registre se garde au moins jusqu'au 15/03/2037. L'identité s'efface le 01/01/2038.
5. Il n'y a plus de copie de la pièce à effacer (S21).
6. Règles : `achats-et-stock.md` (« Livre de police et objets d'occasion »), `caisse-et-clotures.md` (liste fermée des effacements).

**Ce sur quoi repose la décision (à confirmer)**

- Code pénal, art. R. 321-6-1 : les données sont conservées 10 ans à compter de leur enregistrement. Art. R. 321-6 : le registre papier se garde 5 ans à compter de sa clôture.
- LPF L. 102 B, porté à 10 ans par la loi n° 2026-534, art. 36 (lu par service-public.gouv.fr) ; code de commerce L. 123-22, qui ne donne pas le point de départ de son délai.
- BOI-TVA-SECT-90-20-20, § 140 : le prix d'achat justifié est la condition de la marge.
- Non lus : art. R. 321-8 à R. 321-12 du code pénal. Si l'administration tenait le livre de police pour un « registre » du LPF L. 102 B, son délai partirait de « la dernière opération mentionnée » : PILIQI ne retient pas cette lecture.

**Questions au professionnel**

- Le point de départ à la clôture de l'exercice convient-il ?
- Le livre de police relève-t-il du délai de son propre texte (code pénal) ou aussi de celui du LPF L. 102 B ?
- Les art. R. 321-8 à R. 321-12 du code pénal changent-ils quelque chose ?

**État.** Décision prise. Réponse d'un professionnel : en attente.

## S23 · Dépôt-vente

**Question.** Comment PILIQI traite-t-il un objet reçu en dépôt-vente, à l'entrée, à la vente et quand il est invendu ?

**Décision de Claude : l'établissement vend en son propre nom, sur la marge, avec l'objet inscrit au livre de police ; PILIQI ne gère jamais la vente au nom du déposant.**

**Pourquoi**

- L'établissement qui vend en son nom propre agit comme un intermédiaire opaque : la loi y voit un achat au déposant suivi d'une revente.
- Il est alors assujetti-revendeur : la vente suit le régime de la marge (S10).
- Le registre doit identifier les objets et les personnes qui les ont apportés, y compris en dépôt.

**Ce que PILIQI fait**

1. À l'entrée, l'objet s'inscrit au livre comme un rachat (S21), avec l'identité du déposant et une estimation de sa valeur vénale. Le contrat de dépôt est le document qui justifie son entrée au grand livre du stock.
2. L'objet est marqué « en dépôt ». Il reste la propriété du déposant jusqu'à la vente : il ne compte pas dans la valeur du stock de l'établissement ni dans la régularisation annuelle du stock en globalisation.
3. À la vente, l'établissement vend en son propre nom, avec un ticket ou une facture à son nom. La marge est le prix de vente moins la somme nette due au déposant, connue à la vente même si elle se verse plus tard.
4. Exemple : objet vendu 100,00 €, 70,00 € dus au déposant, à 20 % : marge 30,00 €, TVA 5,00 €, HT 25,00 €, hors marge 70,00 €.
5. Un invendu rendu au déposant sort du stock par un document de restitution, inscrit au livre.
6. Le règlement au déposant suit le plafond des espèces (S25).
7. La vente au nom du déposant, où l'établissement ne serait taxé que sur sa commission, n'existe pas dans PILIQI.
8. Règles : `achats-et-stock.md` (« Le dépôt-vente »), `prix-et-tva.md` (« TVA sur la marge »). Le dépôt-vente se construit avec la partie 7 de la base de données.

**Ce sur quoi repose la décision (à confirmer)**

- CIBS L. 211-99 (intermédiaire opaque) ; L. 211-101 (ancien CGI 256, V, 1°) : les deux opérations sont réputées effectuées successivement ; L. 252-5 : l'assujetti-revendeur, y compris intermédiaire opaque ; L. 252-12 : la base de la marge.
- BOI-TVA-SECT-90-20-20, § 160 : la marge est le montant facturé moins le montant net reversé au commettant.
- Code pénal : art. 321-7, R. 321-3 (« remis en dépôt »), R. 321-5 (estimation de la valeur vénale pour un dépôt).

**Questions au professionnel**

- L'exclusion de la vente au nom du déposant convient-elle ?
- L'objet en dépôt doit-il rester hors de la valeur du stock de l'établissement ?

**État.** Décision prise. Réponse d'un professionnel : en attente.

## S24 · Partage du prix d'un lot entre ses objets

**Question.** Comment partager entre ses objets le prix d'un lot acheté en une fois, puisque la marge se calcule objet par objet ?

**Décision de Claude : PILIQI propose un partage objectif, que l'établissement peut changer avant de valider ; à la validation, il se fige.** Cette décision répond à la question de répartition posée dans LP1 et LP2.

**Pourquoi**

- Aucun texte officiel ne dit comment partager le prix d'un lot d'objets identifiés. Le prorata des prix de revente prévus est un partage objectif.
- Une fois figé, le partage ne peut plus être déplacé vers des objets déjà vendus.
- Pour un lot dont la nature était inconnue à l'achat, le BOFiP tolère de fixer la base à la moitié du prix de vente.

**Ce que PILIQI fait**

1. PILIQI propose un partage au prorata des prix de revente prévus, saisis à l'inscription, ou à parts égales s'il n'y en a pas. Il arrondit au centime par la méthode du plus fort reste : la somme des parts égale toujours le prix du lot.
2. Exemple : 10 000 centimes partagés selon 9 000, 6 000 et 3 000 : 5 000, 3 333 et 1 667.
3. L'établissement peut changer les parts avant de valider l'inscription. Ensuite, le partage se fige.
4. Lot hétérogène dont la nature des objets était inconnue à l'achat (une cave, un local vidé) : l'objet trié et revendu peut prendre, à la place d'une part du prix, un prix d'achat réputé égal à son prix de vente TTC ÷ (2 + taux), arrondi au centime le plus proche. Exemple : vendu 150,00 € TTC à 20 % : prix d'achat réputé 68,18 €, marge 81,82 €, TVA 13,64 €, HT 68,18 €.
5. Un objet sans prix d'achat justifié se vend avec la TVA sur le prix total (S10).
6. Règles : `achats-et-stock.md` (« Le partage du prix d'un lot »), `prix-et-tva.md` (« TVA sur la marge »).

**Ce sur quoi repose la décision (à confirmer)**

- Code pénal, art. R. 321-5 : prix d'achat et mode de règlement « de chaque objet ou lot d'objets ». CIBS L. 252-12 : la base de chaque livraison.
- BOI-TVA-SECT-90-20-20 : § 50 (lots hétérogènes : base fixée à la moitié du prix de cession) ; § 170 (coefficient particulier, exemple 150 € → 68,18 €).
- Le choix du prorata, du plus fort reste et du gel à la validation est celui de PILIQI.

**Questions au professionnel**

- Le prorata des prix de revente prévus convient-il, ou faut-il préférer des parts égales ?
- Le partage peut-il rester libre jusqu'à la validation de l'inscription ?
- La tolérance du lot hétérogène s'applique-t-elle à tout lot dont la nature est inconnue ?

**État.** Décision prise. Réponse d'un professionnel : en attente.

## S25 · Plafond des espèces d'un lot inscrit en plusieurs fois

**Question.** Comment le plafond de 1 000 € pour les paiements en espèces s'applique-t-il à un lot racheté en plusieurs inscriptions ou payé en plusieurs fois ?

**Décision de Claude : le plafond s'apprécie sur le montant global du lot.** L'achat de métaux ne se paie jamais en espèces.

**Pourquoi**

- L'établissement qui paie un vendeur ou un déposant agit pour son activité professionnelle : le plafond de 1 000 € s'applique.
- Le BOFiP veut que tous les règlements partiels d'une dette de plus de 1 000 € se fassent par chèque barré, virement ou carte.
- L'achat de métaux obéit à une règle plus stricte, quel que soit le montant.

**Ce que PILIQI fait**

1. Un rachat ou un lot dont le prix total dépasse 1 000,00 € ne se paie pas en espèces, même en partie, quel que soit le nombre de ses inscriptions ou de ses règlements, qui s'additionnent. 1 000,00 € tout rond reste permis. Pour un professionnel, le prix du lot est le TTC de sa facture d'achat.
2. Un achat de métaux, au poids ou pour sa matière, ne se paie jamais en espèces, seulement par chèque barré ou par virement à un compte au nom du vendeur. Tout ce qui s'achète au poids ou pour sa matière est traité comme du métal ; le reste comme un objet d'occasion.
3. Le règlement d'un déposant suit le même plafond.
4. Exemple : lot de 1 500,00 € inscrit en deux fois (900,00 € puis 600,00 €) : aucune espèce sur les deux inscriptions.
5. Règles : `achats-et-stock.md` (« Les espèces »).

**Ce sur quoi repose la décision (à confirmer)**

- Code monétaire et financier, art. L. 112-6 et D. 112-3, lus seulement dans le BOI-CF-CPF-30-30 (« 1 000 euros lorsque le débiteur ... agit pour les besoins d'une activité professionnelle » ; « montant global de la transaction » ; § 60 : achat de métaux par chèque barré ou virement).
- Lecture de PILIQI : le BOFiP ne dit pas si le rachat d'un bijou en métal précieux, revendu comme objet, est un « achat de métaux ».

**Questions au professionnel**

- Le rachat d'un bijou d'occasion en métal précieux, revendu comme objet, est-il un « achat de métaux » ?
- Le plafond s'applique-t-il bien à un lot inscrit en plusieurs fois ?

**État.** Décision prise. Réponse d'un professionnel : en attente.

## S26 · Garder l'original d'une pièce reçue

**Question.** PILIQI doit-il garder le fichier reçu tel quel, et comment permet-il de le présenter à l'administration ?

**Décision de Claude : l'original est gardé octet pour octet pendant 10 ans, et reste accessible à la société, qui peut le présenter lors d'un contrôle.** Une copie nettoyée sert à l'affichage de tous les jours.

**Pourquoi**

- La loi veut que la société conserve l'original d'une facture, avec l'authenticité de son origine, l'intégrité de son contenu et sa lisibilité, pendant 10 ans.
- Une pièce reçue doit pouvoir se présenter à l'administration : ne garder que l'empreinte ne suffit pas.
- Les métadonnées d'une photo, position GPS comprise, sont sensibles : elles ne s'affichent pas.

**Ce que PILIQI fait**

1. Le fichier reçu se garde tel quel, octet pour octet, avec son empreinte SHA-256 et l'instant de sa réception (UTC), pendant 10 ans. Il ne change jamais ; ses métadonnées se gardent avec lui sans s'afficher.
2. Le propriétaire peut le télécharger, et l'original entre dans le téléchargement des documents par période, pour qu'il puisse le présenter lors d'un contrôle fiscal.
3. Une photo est décodée et réenregistrée sans ses métadonnées dans une copie nettoyée, qui sert à l'affichage et au téléchargement de tous les jours.
4. Une photo de facture papier est aussi rangée dans un PDF, sans aucun traitement de l'image, avec une compression sans perte seulement si elle est nécessaire, son empreinte et son horodatage. L'aide rappelle à la société les conditions qui dépendent d'elle (copie complète, lisible, aux couleurs fidèles) avant de jeter le papier.
5. Règles : `emails-audit-fichiers.md` (« Fichiers reçus », « Téléchargement des documents par période »).

**Ce sur quoi repose la décision (à confirmer)**

- CIBS L. 216-38 (ancien CGI 289, I, 4 et V) : le destinataire conserve l'original de la facture, dans les conditions du LPF L. 102 B, L. 102 B bis et L. 102 C. LPF L. 102 B bis : conservation qui assure l'authenticité de l'origine, l'intégrité du contenu et la lisibilité. LPF L. 102 B : 10 ans (loi n° 2026-534, art. 36, lue par service-public.gouv.fr).
- CIBS L. 216-36 : formats des factures (anciens CGI 289, VI et VII).
- LPF, art. A. 102 B-2 : copie conforme à l'original en image et en contenu, aucun traitement sur l'image, compression sans perte, format PDF ou PDF/A-3, empreinte numérique, horodatage.
- RGPD, art. 17.3.b : les métadonnées de l'original se gardent avec lui, au titre de l'obligation légale.
- Non lu : BOI-CF-COM-10-10-30 sur la numérisation.

**Questions au professionnel**

- Une photo prise au téléphone satisfait-elle « la copie conforme à l'original en image et en contenu » ?
- Garder les métadonnées d'une photo avec l'original, sans les afficher, est-il admis au regard du RGPD ?
- Le PDF de numérisation de PILIQI suffit-il pour jeter le papier ?

**État.** Décision prise. Réponse d'un professionnel : en attente.

## D1 · Caisse sécurisée : qui y est tenu

**Question.** Quelles entreprises la loi oblige-t-elle à utiliser une caisse sécurisée, et lesquelles PILIQI y soumet-il ?

**Décision de Claude : tout établissement a la caisse sécurisée, ses clôtures et son ticket Z, même quand la loi l'en dispense.**

**Pourquoi**

- La loi impose un logiciel ou système de caisse sécurisé à tout assujetti qui enregistre des ventes sans obligation de facture, c'est-à-dire des ventes aux particuliers, même s'il vend aussi aux professionnels.
- Elle en dispense l'entreprise en franchise en base, l'exploitant agricole au remboursement forfaitaire, l'assujetti qui ne fait que des opérations exonérées, et celui dont tous les clients paient par un établissement de crédit.
- Une règle unique est plus simple et sans risque. Elle sert le jour où la dispense tombe (passage de la franchise au réel, première vente taxée).

**Ce que PILIQI fait**

1. Tout établissement, cabinet d'expertise comptable compris, a la caisse sécurisée, ses clôtures et son ticket Z.
2. Les factures payées par des particuliers passent par la caisse sécurisée comme les tickets, car tout logiciel qui enregistre des encaissements de particuliers est concerné, même un logiciel de facturation.
3. Les règles propres aux discothèques et à la billetterie ne sont pas décrites par la loi : ces établissements utilisent la caisse commune. Leurs particularités sont une limite connue.
4. Règles : `caisse-et-clotures.md` (« Caisse et clôtures : une seule caisse par établissement »).

**Ce sur quoi repose la décision (à confirmer)**

- CIBS L. 216-40 (ancien CGI 286, I, 3° bis) : conditions d'inaltérabilité, de sécurisation, de conservation et d'archivage ; obligations adaptées pour les discothèques et les spectacles.
- BOI-TVA-DECLA-30-10-30 (25/03/2026) : § 10 (assujettis qui enregistrent des opérations avec des non-assujettis), § 25 (exclus), § 35 et 37 (paiements par un établissement de crédit), § 40 (logiciel de facturation).
- Attestation de l'éditeur : voir S17.

**Questions au professionnel**

- Faut-il vraiment imposer la caisse à un établissement que la loi dispense ?
- Comment la loi adapte-t-elle les obligations pour une discothèque ou une billetterie ?

**État.** Décision prise. Réponse d'un professionnel : en attente.

## D2 · Facture électronique et e-reporting : qui, quand, quelles opérations

**Question.** Qui doit recevoir, émettre et transmettre en facture électronique et en e-reporting, à quelle date, et pour quelles opérations ?

**Décision de Claude : PILIQI reçoit les factures électroniques pour toutes les sociétés, et n'émet ni ne transmet que les opérations imposables non exonérées par les articles 261 à 261 E du CGI.**

**Pourquoi**

- Toute entreprise doit pouvoir recevoir des factures électroniques depuis le 01/09/2026, même celle qui ne fait que des opérations exonérées (un médecin, un ostéopathe).
- Les grandes entreprises et les ETI émettent depuis le 01/09/2026 ; les PME, TPE et micro-entreprises au plus tard le 01/09/2027.
- Une opération exonérée par les articles 261 à 261 E du CGI sort de la facture électronique et de l'e-reporting.

**Ce que PILIQI fait**

1. PILIQI reçoit pour toutes les sociétés, quelle que soit leur activité.
2. Une ligne exonérée par un motif de ces articles ne part ni en facture électronique ni en e-reporting, et reste dans la caisse, les clôtures et les relevés. L'export et la livraison intracommunautaire, exonérés par d'autres articles, partent comme aujourd'hui.
3. Les quatre mentions nouvelles du 01/09/2026 valent pour tous : SIREN du client professionnel, adresse de livraison si elle diffère, nature des opérations (biens, services ou les deux), option pour les débits.
4. Un franchisé transmet son e-reporting tous les deux mois. Les données de paiement ne se transmettent que pour la TVA exigible à l'encaissement (services), jamais pour les débits ni l'autoliquidation.
5. Exemple : un kinésithérapeute vend 40 séances exonérées de 50,00 € et 3 paires de semelles taxées à 20 % de 60,00 € TTC. Les séances ne partent pas ; les semelles vendues à des particuliers (180,00 € TTC, TVA 30,00 €) partent dans l'e-reporting.
6. Règles : `facture-electronique.md`, `prix-et-tva.md` (« Ventes exonérées et franchise »), `caisse-et-clotures.md`.

**Ce sur quoi repose la décision (à confirmer)**

- FAQ « Je découvre la facturation électronique » (version du 01/09/2026), questions 1.2 et 2.2 : seules les opérations non exonérées par les articles 261 à 261 E du CGI relèvent du dispositif ; la réception est généralisée pour toutes les entreprises.
- Fiche F31808 de service-public.fr (vérifiée le 11/08/2026) : les quatre mentions.
- Le numéro du CIBS qui reprend chaque exonération des articles 261 à 261 E se relit un par un quand la liste des motifs se code (D7).

**Questions au professionnel**

- Les opérations exonérées par les articles 261 à 261 E sont-elles bien hors du dispositif ?
- Faut-il, pour chaque motif d'exonération, vérifier le numéro du CIBS qui reprend l'article ?

**État.** Décision prise. Réponse d'un professionnel : en attente.

## D3 · Régimes de TVA : ce que PILIQI propose

**Question.** Quels régimes de TVA la société choisit-elle dans ses réglages fiscaux, et comment PILIQI traite-t-il une société qui fait à la fois des ventes taxées et des ventes exonérées ?

**Décision de Claude : quatre régimes, avec le rythme de la CA3 réglé à part, et un prorata de déduction annuel calculé par PILIQI pour la société qui fait les deux.**

**Pourquoi**

- Le régime simplifié d'imposition n'existe plus depuis le 01/01/2027, mais le régime simplifié agricole demeure.
- Une société qui ne fait que des opérations exonérées n'a aucune TVA à déclarer.
- Le CIBS prévoit pour la société mixte un « prorata forfaitaire annuel unique » : la part, dans toutes ses ventes de l'année civile, de celles qui ne sont pas exonérées.

**Ce que PILIQI fait**

1. Régimes : réel normal (CA3, mensuelle ou trimestrielle selon S16) ; franchise en base, avec la mention de S14, sous ses plafonds (point 5) ; régime simplifié agricole (exploitant au-delà de 46 000 € de recettes, ou sur option : une déclaration annuelle et des acomptes, la TVA se calculant comme au réel) ; activité exonérée de TVA (toutes les opérations sont exonérées : aucune TVA sur aucune ligne, chaque ligne avec son motif, D7, aucune déclaration).
2. Le remboursement forfaitaire agricole (exploitant sous 46 000 € de recettes, qui ne facture pas de TVA) se traite comme la franchise : aucune TVA sur ses ventes. PILIQI liste les encaissements de l'année de ses livraisons de biens à des assujettis, restitutions déduites, base de la compensation forfaitaire que l'exploitant demande lui-même (D15).
3. Société mixte : PILIQI calcule lui-même le prorata de l'année civile sur les bases hors TVA des opérations de tous les établissements dont la TVA est devenue exigible dans l'année (ventes non exonérées ÷ toutes les ventes, en centimes), arrondi par excès au centième ; il l'applique en cours d'année, avec celui de l'année précédente ou, sans lui, un prorata prévisionnel saisi par qui valide les charges, à la TVA déductible proposée de chaque ligne marquée « mixte », et montre à la fin de l'année le prorata définitif, que le cabinet lié ou l'expert-comptable déclaré confirme ou corrige avant la régularisation. L'option de L. 223-15 et les secteurs distincts ne sont pas gérés : la société qui y est tenue corrige le prorata définitif avec un motif. Exemples : 60 000 € de ventes taxées, 40 000 € exonérées : 60 % ; 6 012 000 € et 3 988 000 € : 61 %. Une facture mixte de 240,00 € TTC à 20 % porte 40,00 € de TVA, dont 24,00 € déductibles à 60 %, 24,40 € à 61 %. Un service facturé le 15/12/2027 et payé le 10/01/2028 compte dans le prorata de 2028. Un prévisionnel de 60 % fait déduire 120,00 € d'une TVA mixte de 200,00 €.
4. Une société qui ne fait que des opérations exonérées mais achète des services à l'étranger doit déclarer la TVA de ces achats (autoliquidation) : ses paramètres fiscaux le lui disent, PILIQI ne fait pas cette déclaration.
5. Plafonds de la franchise en base : PILIQI cumule, par année civile, en centimes HT, les ventes des établissements des territoires de la TVA (toutes les opérations ; les services autres que la restauration sur place et l'hébergement), sur les seules opérations situées en métropole, en Guadeloupe, en Martinique ou à La Réunion, exports et livraisons intracommunautaires compris, jamais une prestation à un professionnel de l'UE ou établi dans un territoire tiers, située chez lui ; hors débours, taxe de séjour, dépôts, indemnités, exonérations sans droit à déduction et cessions de biens d'investissement (case de la ligne), sauf la location d'immeuble, l'assurance, les opérations financières, la vente de terrains et la cession de biens d'investissement quand elles sont l'activité habituelle. Exemple : un consultant en franchise facture 30 000 € de conseil à des clients de métropole et 20 000 € à des entreprises belges et suisses : son cumul des services est de 30 000 €, sous le plafond de 41 250 €. Plafonds de 85 000 € et 93 500 €, 37 500 € et 41 250 € ; pour un avocat, un auteur ou un artiste-interprète, ceux de L. 233-10, chaque fiche de service et d'article fabriqué portant la case « Opération métier », cochée d'office, que la société décoche pour une opération hors de sa profession ou de ses droits, recopiée sur chaque ligne, un produit acheté pour la revente n'en étant jamais une ; proratisés en jours l'année du début (début le 01/07/2027 : 47 134,25 € et 42 849,32 €). Avertissement sans montant au plafond de l'année précédente ; refus de toute vente en franchise au 1er janvier qui suit une année au-delà ; refus en franchise de la vente qui ferait dépasser un plafond de l'année en cours, qui se refait avec sa TVA après le choix du régime avec effet ce jour-là (société de services à 41 200,00 € : la vente de 100,00 € qui la porterait à 41 300,00 € porte la TVA). Au choix de la franchise, le propriétaire certifie ses ventes faites ailleurs, et une case datée note un dépassement que PILIQI ne voit pas.
6. Règles : `societe-et-etablissements.md` (« Identité et réglages communs », « Plafonds de la franchise en base »), `charges-et-tva.md` (« Société mixte »), `tva-exigible-et-regimes.md` (« Régime de TVA daté », « Rythme de la CA3 »), `isolation-et-lectures.md` (lecture du prorata), `caisse-et-clotures.md`.

**Ce sur quoi repose la décision (à confirmer)**

- Actualité d'impots.gouv.fr du 23/09/2026 (loi n° 2025-127, art. 38) ; CGI 298 bis (régime simplifié agricole, remboursement forfaitaire).
- CIBS L. 233-3 (entreprise franchisée) ; L. 233-9 (plafonds de 85 000 € et 93 500 € ; 37 500 € et 41 250 € pour les services) ; L. 233-10 (plafonds propres aux avocats, auteurs et artistes).
- Franchise : CIBS L. 233-3, dernier alinéa (fin au 1er janvier pour un plafond de l'année précédente, à la date du dépassement pour un plafond de l'année en cours) ; L. 233-11 (opérations métier, dont la livraison par l'auteur de son œuvre) ; L. 233-13 (plafond ajusté l'année du début) ; L. 233-14 (seules les opérations situées sur les trois territoires de taxation), L. 233-15 (exonérations dérogatoires et cessions de biens d'investissement exclues) et L. 233-16 (reprises quand elles sont l'activité habituelle) ; L. 213-3 et L. 213-4 : l'export et la livraison intracommunautaire relèvent d'une exonération fonctionnelle et restent comptés ; L. 211-92 : un service rendu à un assujetti est situé chez lui (second contrôle de la TVA du 08/12/2026).
- Prorata : CIBS L. 223-11, L. 223-12 (ancien CGI, annexe II, art. 206, III ; dernier alinéa : opérations dont la taxe est devenue exigible dans l'année), L. 223-13 et L. 223-14 (activité habituelle, opérations exclues), L. 223-15 (option) et L. 223-16 (secteurs distincts) ; L. 226-7 : prorata prévisionnel ; directive 2006/112/CE, art. 175, CGI, annexe II, art. 206, V, 2 et BOI-TVA-DED-20-10-40 : arrondi par excès ; BOI-RES-TVA-000253, § 2.7 : l'annexe reste applicable. Le délai de la régularisation (avant le 25 avril) se relit au lot qui le code, avec la partie réglementaire du CIBS.
- BOI-TVA-DECLA-30-10-30, § 25.
- Le formulaire et le calendrier exacts du régime simplifié agricole se relisent sur impots.gouv.fr.

**Questions au professionnel**

- Le calcul du prorata sur les ventes de toute la société, avec confirmation par le comptable, convient-il ?
- Les charges « mixtes » se marquent-elles bien ligne par ligne ?
- Le calendrier et les formulaires du régime simplifié agricole sont-ils bien ceux que PILIQI présentera ?
- Le prorata prévisionnel saisi par qui valide les charges convient-il ?
- La perte de la franchise à la date du dépassement, la vente qui dépasse portant la TVA, est-elle bien lue ?

**État.** Décision prise, complétée le 08/12/2026 (relecture de la TVA : plafonds de la franchise, prorata sur la TVA exigible, prévisionnel, arrondi par excès, liste du remboursement forfaitaire ; second contrôle : plafonds sur les seules opérations situées sur les trois territoires de taxation, case « Opération métier », cession de biens d'investissement). Maquette à mettre à jour (écrans « Paramètres fiscaux » 100 et 106 : régimes, motifs d'exonération, prorata de déduction ; plafonds et cases datées de la franchise ; prorata prévisionnel ; case « Opération métier » des fiches et des lignes ; case « Cession d'un bien d'investissement de la société » de la ligne). Règles écrites : `charges-et-tva.md` (« Société mixte »), `societe-et-etablissements.md` (« Plafonds de la franchise en base »). Réponse d'un professionnel : en attente.

## D4 · Restauration : sur place, à emporter, boissons alcoolisées

**Question.** Comment PILIQI gère-t-il les deux taux de TVA d'un restaurant, selon que l'on mange sur place ou à emporter ?

**Décision de Claude : une case « Restauration » de l'établissement fait choisir « Sur place » ou « À emporter » sur chaque ticket ou facture, et chaque article a deux taux.**

**Pourquoi**

- La restauration sur place et la vente de denrées préparées pour une consommation immédiate sont au taux intermédiaire (10 %), sauf les boissons alcooliques, au taux normal.
- Les produits alimentaires qui se conservent sont au taux réduit (5,5 %).
- La frontière entre « consommation immédiate » et « se conserve » dépend du produit : PILIQI propose, la société décide.
- La Corse et les trois départements d'outre-mer ont leurs propres taux, que la loi impose : la décision de l'éditeur du 08/12/2026, écrite pour la métropole, change sur ce point.
- La restauration sur place est une prestation de services : sa TVA est exigible à l'encaissement.

**Ce que PILIQI fait**

1. Chaque ticket ou facture d'un établissement « Restauration » choisit « Sur place » ou « À emporter », et chaque ligne garde ce mode et le taux qu'il lui donne.
2. Chaque article y a deux taux, proposés dans la liste du territoire et confirmés par la fiche. Métropole continentale, sur place : 10 % pour tout plat et toute boisson sans alcool, 20 % pour toute boisson alcoolisée ; à emporter : 10 % pour un plat ou une boisson à consommer tout de suite, 5,5 % pour un produit alimentaire qui se conserve, 20 % pour l'alcool. Corse : sur place, 10 % pour tout, alcool compris, sauf dans une cantine d'entreprise ou administrative aux conditions de L. 213-263 (case de l'établissement) : 2,1 % pour ses convives, alcool à 10 % ; à emporter, 10 % pour ce qui se consomme tout de suite, 2,1 % pour ce qui se conserve, 20 % pour l'alcool. Guadeloupe, Martinique et La Réunion : 2,1 % pour tout plat, toute boisson sans alcool et tout produit alimentaire, sur place comme à emporter, sauf la phrase suivante, 0 % pour le pain et le riz à emporter, 8,5 % pour l'alcool. À emporter, les confiseries, certains chocolats, la margarine et le caviar qui se conservent restent au taux normal du territoire : 20 %, ou 8,5 % en Guadeloupe, en Martinique et à La Réunion. Exemples : en Corse, un verre de vin de 6,00 € sur place : TVA 0,55 € ; en Martinique, un plat de 11,00 € sur place : TVA 0,23 €.
3. Les titres-restaurant et les chèques-vacances sont des modes de paiement de tout établissement, sans règle de TVA propre ; au-delà du plafond journalier d'utilisation des titres-restaurant, paramètre daté, la caisse avertit sans bloquer.
4. Le ticket vaut la note du restaurant, obligatoire à partir de 25 € TTC ou sur demande.
5. Exemples : un menu de 25,00 € sur place : TVA 2,27 €, HT 22,73 € ; un pichet de vin de 12,00 € : TVA 2,00 € ; un paquet de biscuits de 3,00 € à emporter : TVA 0,16 €.
6. Une ligne « Sur place » est une prestation de services de restauration : sa TVA est exigible à l'encaissement, et elle compte en services dans la catégorie de l'opération et dans l'e-reporting, données de paiement comprises ; « À emporter » reste une livraison de biens. Exemple : un banquet de 2 200,00 € TTC à 10 %, facturé le 20/01 et payé le 05/03 : 200,00 € de TVA en mars.
7. Un menu à prix unique qui mêle plusieurs taux garde sur sa fiche ses composants et leur prix TTC à la carte, sans lesquels il ne se vend pas ; son TTC se partage au prorata de ces prix, en cumul par taux croissant, chaque part étant une ligne de son taux. Exemple : menu de 25,00 € sur place, plat à 20,00 € (10 %) et vin à 6,00 € (20 %) : 19,23 € à 10 % (TVA 1,75 €) et 5,77 € à 20 % (TVA 0,96 €).
8. Règles : `prix-et-tva.md` (« Taux de TVA », « Biens et services »), `tva-exigible-et-regimes.md`, `facture-electronique.md`, `catalogue.md`, `societe-et-etablissements.md` (« Activités de l'établissement »), `caisse-et-clotures.md` (modes de paiement).

**Ce sur quoi repose la décision (à confirmer)**

- CIBS L. 213-262 (ancien CGI 279, a bis, m et n) : taux intermédiaire de la restauration et des denrées préparées pour consommation immédiate, boissons alcooliques au taux normal.
- CIBS L. 213-159 (ancien CGI 278-0 bis, A, 1°) et L. 213-156 : taux réduit des produits alimentaires.
- CIBS L. 213-264 (alcool sur place en Corse au taux intermédiaire), L. 213-158 (produits alimentaires en Corse au taux très réduit ; confiseries, chocolats, margarine, caviar au taux normal), L. 213-151 (une seule cellule de 2,1 % dans les départements d'outre-mer, taux normal de 8,5 %), L. 213-165 (pain et riz à taux nul).
- CIBS L. 213-263 et tableau de L. 213-259 : restauration des cantines d'entreprise et administratives de Corse au taux très réduit, à des prix sensiblement inférieurs à ceux des restaurants ouverts au public, dans les conditions d'un décret, leurs boissons alcooliques suivant L. 213-264 ; BOI-TVA-GEO-10-10, § 71 à 85 (repas servis à des tiers à 10 %, § 78) (second contrôle de la TVA du 08/12/2026 ; décret non relu).
- CIBS L. 211-85 et L. 213-262 ; règlement d'exécution (UE) n° 282/2011, art. 6 ; BOI-TVA-CHAMP-10-10-50-70 : la restauration est un service ; L. 233-9 la nomme parmi les prestations.
- BOI-TVA-LIQ-30-20-10-20 : un prix unique se ventile par une méthode économiquement rationnelle ; le prorata des prix à la carte des composants est celle que PILIQI retient (méthode du § 80, qui donne le même partage en TTC qu'en HT).
- Code du travail, R. 3262-10 : plafond journalier des titres-restaurant, montant de 2027 non relu.
- Fiche F18960 de service-public.fr (arrêté n° 83-50/A du 03/10/1983) : note obligatoire à partir de 25 € TTC ou sur demande.

**Questions au professionnel**

- Les propositions de taux à emporter conviennent-elles ?
- Où passe la frontière entre « consommation immédiate » et « se conserve » pour un produit emballé ou réfrigéré ?
- Le partage d'un menu au prorata des prix à la carte de ses composants convient-il ?
- Les taux de la Corse et des départements d'outre-mer pour la restauration sont-ils complets ?

**État.** Décision prise, complétée le 08/12/2026 (relecture de la TVA : taux de la Corse et des départements d'outre-mer, restauration sur place en services, menu, titres-restaurant ; la loi change sur ces points la décision de l'éditeur du 08/12/2026 ; second contrôle : cantines de Corse, confiseries au taux normal du territoire, source du menu). Maquette à mettre à jour (« Nouveau produit » 070 : deux taux en restauration, composants d'un menu ; écran de la caisse : choix « Sur place / À emporter » ; case « Cantine d'entreprise ou administrative » d'un établissement de Corse). Réponse d'un professionnel : en attente.

## D5 · Hébergement : taux, taxe de séjour, note, fiche de police

**Question.** Comment PILIQI gère-t-il une nuitée, la taxe de séjour, la note de l'hôtel et la fiche de police ?

**Décision de Claude : une case « Hébergement » ouvre les nuitées et la taxe de séjour ; la fiche de police reste hors de PILIQI.**

**Pourquoi**

- L'hébergement touristique est au taux intermédiaire en métropole continentale (10 %), au taux minoré en Corse (2,1 %) et à 2,1 % dans les trois départements d'outre-mer. Le petit-déjeuner et les repas suivent la restauration (D4).
- La taxe de séjour est collectée pour la commune : elle n'est ni du chiffre d'affaires ni de la TVA.
- La fiche de police se garde six mois et ne se remet qu'à la police ou à la gendarmerie : ce n'est ni une vente ni une pièce comptable, et l'ajouter créerait un nouvel effacement dans la liste fermée.

**Ce que PILIQI fait**

1. La nuitée est au taux de l'hébergement du territoire : 10 % en métropole continentale, 2,1 % en Corse et dans les trois départements d'outre-mer (en Corse, une nuitée de 110,00 € : TVA 2,26 €). Le petit-déjeuner et les repas se vendent « Sur place », l'établissement cochant aussi « Restauration ». En Corse, une pension ou une demi-pension à prix unique se partage, la restauration valant le quart du prix hors taxe : part à 10 % = arrondi(TTC × 1 100 ÷ 4 163) ; 120,00 € : 31,71 € à 10 % (TVA 2,88 €) et 88,29 € à 2,1 % (TVA 1,82 €).
2. Taxe de séjour au réel : l'établissement saisit, pour chaque catégorie et chaque période, le tarif voté par sa commune ou son intercommunalité, par personne et par nuit, ou, pour un hébergement non classé, le taux voté (1 % à 5 %) et son plafond, le tarif le plus élevé adopté par la délibération, puis chaque taxe additionnelle avec son pourcentage. Décision de Claude, nuit par nuit : pour chaque nuit, le tarif proportionnel par personne est arrondi(taux × HT de cette nuitée ÷ ses occupants, exonérés compris), au plus le plafond, le HT d'une nuitée étant le HT enregistré de sa ligne ÷ ses nuits, division exacte ; chaque taxe additionnelle de cette nuit, arrondi(part communale, plafond appliqué, × son pourcentage). Chaque ticket ou facture porte une ligne « Taxe de séjour » à part, hors TVA et hors chiffre d'affaires : la somme, nuit par nuit, de (part communale + taxes additionnelles) × les personnes non exonérées de cette nuit, en centimes entiers. Sont exonérés les mineurs, les saisonniers employés dans la commune, les personnes en hébergement d'urgence ou en relogement temporaire, et celles dont le loyer est sous le montant fixé par la commune. La clôture du jour la montre à part. PILIQI établit l'état de chaque période et suit son reversement au comptable public.
3. Taxe de séjour au forfait : rien sur la facture ; c'est une charge de l'établissement.
4. Exemple : deux adultes et un enfant, trois nuits à 80,00 € TTC : chambre 240,00 € TTC, TVA 21,82 €, HT 218,18 € ; tarif voté de 0,90 € et 10 % départemental : 0,99 € ; taxe de séjour 2 × 3 × 0,99 € = 5,94 € ; total à payer 245,94 €. Hébergement non classé à 5 %, mêmes personnes, trois nuits à 110,00 € TTC à 10 % (HT 300,00 €) : chaque nuit 5 % × 100,00 € ÷ 3 = 1,67 € et 10 % départemental, 0,17 € : 1,84 € ; taxe de séjour 2 × 3 × 1,84 € = 11,04 €. Même hébergement, plafond de 4,00 €, deux adultes, une nuit à 110,00 € TTC (HT 100,00 €) puis une à 220,00 € TTC (HT 200,00 €) : 5 % × 100,00 € ÷ 2 = 2,50 € et 0,25 €, soit 2 × 2,75 € = 5,50 € ; 5 % × 200,00 € ÷ 2 = 5,00 €, ramenés à 4,00 €, et 0,40 €, soit 2 × 4,40 € = 8,80 € ; taxe de séjour 14,30 €, quand la moyenne du séjour (5 % × 300,00 € ÷ 4 = 3,75 € et 0,38 €) donnerait à tort 16,52 €.
5. Fiche de police : hors de PILIQI, dite à l'inscription d'un établissement « Hébergement ».
6. Règles : `prix-et-tva.md` (« Taux de TVA », « Sommes hors vente »), `documents-de-vente.md`, `caisse-et-clotures.md`, `emails-audit-fichiers.md` (état de la taxe de séjour), `societe-et-etablissements.md` (« Limites connues »).

**Ce sur quoi repose la décision (à confirmer)**

- CIBS L. 213-260 (ancien CGI 279, a) : taux de l'hébergement ; L. 231-23 : hébergement touristique ; L. 231-21 : location d'un logement exonérée, sauf hébergement (D7).
- Fiche F743 de service-public.fr (vérifiée le 01/01/2026) ; code général des collectivités territoriales, art. L. 2333-26 à L. 2333-47 et L. 3333-1 ; guide pratique de la taxe de séjour, édition 2026.
- Fiche R41514 de service-public.fr (CESEDA R. 814-1 à R. 814-3 ; arrêté du 01/10/2015) : fiche de police. Fiche F18960 : note d'hôtel.
- CGCT L. 2333-30, septième alinéa, cité mot pour mot par la fiche 5 du guide de la DGCL (juin 2026) : « Pour tous les hébergements en attente de classement ou sans classement […], le tarif applicable par personne et par nuitée est compris entre 1 % et 5 % du coût par personne de la nuitée dans la limite du tarif le plus élevé adopté par la collectivité » ; le plafond des hôtels 4 étoiles a disparu le 01/01/2021 (loi n° 2020-1721 du 29/12/2020 de finances pour 2021, art. 124, d'après une note de la Ville de Paris). Fiche 6 du même guide (juin 2026) : le coût de la nuitée est le prix hors taxe de l'hébergement ; il se ramène au coût par personne en comptant toutes les personnes, assujetties ou exonérées ; le tarif s'arrondit au centime (5 % de 37,50 € : 1,88 €) ; la taxe additionnelle départementale se calcule sur la part communale plafonnée (fiche 5 : 4,00 € et 0,40 €). Légifrance n'a pas servi l'article pendant ce contrôle. Décisions de Claude : le calcul nuit par nuit, le HT d'une nuitée tiré du HT enregistré de sa ligne, le plafond saisi par l'établissement d'après la délibération. Non relu : le contenu de l'état du logeur (R. 2333-51) (second contrôle de la TVA du 08/12/2026).
- CIBS L. 213-260, dernier alinéa (hébergement minoré en Corse) et L. 213-151. BOI-TVA-GEO-10-10, § 70 : hébergement à 2,10 % en Corse ; aucun texte en vigueur ne ventile une pension : la clé du quart est une décision de Claude (méthode économiquement rationnelle, par analogie avec BOI-TVA-LIQ-30-20-10-20, § 80).

**Questions au professionnel**

- Le calcul de la taxe de séjour proportionnelle (nuit par nuit, occupants exonérés compris, arrondi par personne et par nuit, plafond nuit par nuit, taxes additionnelles sur la part communale plafonnée et arrondie) est-il juste ?
- La clé du quart pour une pension en Corse est-elle juste ?
- Le contenu de l'état du logeur est-il bien celui que PILIQI établit ?
- Laisser la fiche de police hors de PILIQI est-il acceptable ?

**État.** Décision prise, complétée le 08/12/2026 (relecture de la TVA : taux de la Corse et des départements d'outre-mer, pension en Corse, taxe de séjour proportionnelle et taxes additionnelles ; second contrôle : taxe de séjour proportionnelle nuit par nuit, plafond de L. 2333-30, source de la pension). Maquette à mettre à jour (« Taxe de séjour » : tarifs et taux, taxes additionnelles, collecte par jour, calcul nuit par nuit, états et reversements ; la nuitée dans « Créer Facture »). Réponse d'un professionnel : en attente.

## D6 · Bâtiment : situations, retenue de garantie, autoliquidation, taux des travaux, assurance

**Question.** Que demande un établissement de bâtiment, au-delà de ce qu'ont tous les établissements ?

**Décision de Claude : une case « Chantiers » ouvre le chantier, les factures de situation, la retenue de garantie, l'autoliquidation, la certification du client pour les taux réduits et l'assurance obligatoire.**

**Pourquoi**

- Les travaux se facturent à l'avancement ; la loi plafonne la retenue de garantie à 5 % et la libère un an après la réception.
- L'autoliquidation de la sous-traitance déplace la TVA vers l'entrepreneur principal.
- Depuis le 01/03/2025, le client certifie lui-même, par une mention sur le devis ou la facture, les conditions des taux de 10 % et 5,5 % : l'attestation 1301-SD est supprimée.

**Ce que PILIQI fait**

1. Chantier : un client, une adresse, un devis accepté ; ses factures s'y rattachent.
2. Facture de situation : elle facture l'avancement depuis la précédente, ligne par ligne, numérotée comme toute facture et calculée comme toute vente. La dernière est la facture de solde. Un avoir sur une situation dit, pour chaque ligne qu'il corrige, l'avancement cumulé auquel il la ramène ; une situation ne descend jamais sous l'avancement du dernier document. Exemple : ligne de 20 000,00 € à 10 %, situation n° 1 à 80 % (16 000,00 €) au lieu de 60 % ; l'avoir de 4 000,00 € la ramène à 60 % ; la situation n° 2 à 70 % facture 2 000,00 €.
3. Retenue de garantie : au plus 5 % du TTC de chaque situation, déduite du net à payer sans toucher au TTC ni à la TVA. Elle s'encaisse un an après la réception, sauf caution bancaire ou consignation, que la facture indique, et ne se relance jamais avant. Sa TVA devient exigible avec cet encaissement, ou dès la facture sous l'option pour les débits. Les acomptes d'un chantier s'imputent sur ses situations dans leur ordre, jusqu'au TTC moins la retenue, calculée avant eux (acompte de 3 000,00 €, TVA 272,73 €, sur la situation de 12 000,00 € : net à payer 8 400,00 €).
4. Autoliquidation : quand le client est l'entrepreneur principal assujetti, la facture est émise sans TVA, avec la mention « Autoliquidation ». Chez l'entrepreneur principal, la charge autoliquidée se déclare en ligne A2, sa taxe sur la ligne de son taux, déductible en ligne 20 ; chez le sous-traitant, la vente en ligne E2, transmise en AE.
5. La fiche d'un service porte la case « Travaux dans un logement », recopiée sur la ligne ; elle seule ouvre le taux intermédiaire ou réduit du territoire (10 % ou 5,5 % en métropole continentale, 2,1 % dans les départements d'outre-mer), seulement si le devis ou la facture porte la mention par laquelle le client certifie les conditions, acceptée avec le devis ou portée sur la facture, copiée mot pour mot du modèle publié au BOFiP à la date du devis, avec sa référence. En Corse, tout travail immobilier est à 10 % sans mention ; la mention ne sert qu'au taux de 5,5 %. L'établissement en garde la copie, archivée avec le document.
6. Assurance professionnelle (assureur, contrat, couverture géographique) : obligatoire pour émettre un devis ou une facture dans un établissement « Chantiers », facultative ailleurs.
7. Exemple : devis de 20 000,00 € TTC à 10 % ; situation à 60 % : 12 000,00 € TTC, TVA 1 090,91 €, HT 10 909,09 € ; retenue de 5 % : 600,00 € ; net à payer 11 400,00 €.
8. Règles : `prix-et-tva.md` (« Chantiers », « Taux de TVA »), `documents-de-vente.md` (« Chantiers », « Identité imprimée »), `paiements-et-avoirs.md`, `emails-audit-fichiers.md` (copie de la mention de certification).

**Ce sur quoi repose la décision (à confirmer)**

- CIBS L. 231-38 (ancien CGI 283, 2 nonies) : autoliquidation des travaux de construction par un sous-traitant (loi n° 75-1334) ; mention « Autoliquidation » : annexe II au CGI, art. 242 nonies A.
- CIBS L. 213-248 (ancien CGI 279-0 bis), L. 213-247 et L. 213-244 : taux de 10 % et 5,5 % et leurs conditions ; L. 216-14 : le preneur atteste.
- Loi n° 2025-127 du 14/02/2025, art. 41 ; loi n° 71-584 du 16/07/1971, art. 1 et 2 : retenue de garantie.
- Fiche F31808 de service-public.fr : mentions d'assurance de l'artisan. CIBS L. 216-32, L. 214-6 et L. 214-9 : acompte et exigibilité.
- CIBS L. 231-35 : immeubles et travaux immobiliers au taux intermédiaire en Corse ; L. 213-153 : taux le plus bas. Notice de la CA3 : lignes A2, 20 et E2 de l'autoliquidation du bâtiment, à relire dans celle de 2027 (relecture de la TVA du 08/12/2026).
- À recopier au lot : le texte exact de la mention de certification, mot pour mot d'après le modèle publié au BOFiP à la date du devis, avec sa référence. La retenue se calcule sur le TTC dans l'usage ; un contrat qui dit autrement se saisit à la main (5 % est un plafond).

**Questions au professionnel**

- Le calcul de la retenue sur le TTC convient-il ?
- Les mentions d'assurance doivent-elles être obligatoires pour tout le bâtiment ?
- La TVA de la retenue est-elle bien exigible à son seul encaissement, un an après la réception ?
- L'avancement ramené par l'avoir d'une situation, et l'imputation des acomptes dans l'ordre des situations, conviennent-ils ?
- Les lignes A2, 20 et E2 sont-elles bien celles de la notice de 2027 ?

**État.** Décision prise, complétée le 08/12/2026 (relecture de la TVA : taux de la Corse et des départements d'outre-mer, case « Travaux dans un logement », avoir d'une situation, acomptes d'un chantier, lignes de la CA3, texte de la certification). Maquette à mettre à jour (« Chantiers » : liste, fiche, situations, retenues à encaisser, avoir d'une situation ; « Nouvelle situation » ; « Créer Facture » 067 et « Créer Devis » 066 : autoliquidation, retenue de garantie, mention de certification, assurance obligatoire ; fiche du service : case « Travaux dans un logement »). Réponse d'un professionnel : en attente.

## D7 · Ventes exonérées : santé, enseignement, location de logement, organismes sans but lucratif

**Question.** Comment une ligne exonérée de TVA se saisit-elle, et que devient-elle dans les documents ?

**Décision de Claude : une ligne peut être exonérée avec son motif, choisi dans une liste datée qui cite l'article du CIBS ; la liste ne s'ouvre qu'aux motifs que la société a déclarés.**

**Pourquoi**

- Une exonération se justifie par un article de loi : le motif s'imprime sur le document.
- Une société qui ne déclare aucun motif ne doit jamais voir la case.
- Une ligne exonérée n'entre pas dans la facture électronique ni dans l'e-reporting (D2), mais reste dans la caisse, les clôtures et les relevés.

**Ce que PILIQI fait**

1. Le motif s'imprime sur le ticket ou la facture, par exemple « Exonération de TVA, article L. 213-98 du CIBS ». Une ligne exonérée n'a pas de TVA : son HT est son TTC.
2. Premiers motifs : soins à finalité thérapeutique des professions de santé, ostéopathes, chiropracteurs, psychologues, psychothérapeutes et psychanalystes (L. 213-98) ; prothèses dentaires (L. 213-100) ; enseignement scolaire, supérieur et organismes listés (L. 213-87 à L. 213-89) ; location d'un logement, hors hébergement (L. 231-21). Les autres (formation professionnelle continue, organismes sans but lucratif, assurance, opérations bancaires) s'ajoutent, chacun relu dans le CIBS.
3. Les professionnels de santé gardent leur logiciel agréé SESAM-Vitale pour les feuilles de soins électroniques et le tiers payant. PILIQI rapproche à la banque les recettes de l'Assurance maladie et leur sert pour le reste : réception des factures électroniques, charges, ventes au patient hors tiers payant, ventes taxées, cabinet.
4. Règles : `prix-et-tva.md` (« Ventes exonérées et franchise »), `societe-et-etablissements.md` (« Limites connues »), `facture-electronique.md`.

**Ce sur quoi repose la décision (à confirmer)**

- CIBS L. 213-98 (ancien CGI 261, 4, 1°, sauf biologie et prothèses) ; L. 213-100 (prothèses dentaires) ; L. 213-87 à L. 213-89 (ancien CGI 261, 4, 4°) ; L. 231-21 (ancien CGI 261 D, 4°).
- FAQ de la facturation électronique, question 1.2 (voir D2).
- À relire : la note ou la facture qu'un professionnel de santé doit remettre au patient (seuil, contenu) relève du code de la santé publique ; PILIQI la produit comme une facture exonérée.

**Questions au professionnel**

- Quels motifs d'exonération faut-il ajouter, et avec quel article du CIBS ?
- La note remise au patient par un professionnel de santé a-t-elle un contenu imposé ?

**État.** Décision prise. Maquette à mettre à jour (« Créer Facture » 067 et « Créer Devis » 066 : lignes exonérées avec motif ; « Paramètres fiscaux » 100 et 106 : motifs d'exonération). Réponse d'un professionnel : en attente.

## D8 · Débours

**Question.** Comment facturer des frais payés au nom et pour le compte du client ?

**Décision de Claude : toute facture, dans tout établissement, peut porter une ligne « Débours », hors base de la TVA et hors chiffre d'affaires.**

**Pourquoi**

- Les sommes remboursées à un intermédiaire pour des dépenses engagées au nom et pour le compte du client ne sont pas une contrepartie de son service.
- La loi demande une justification : la pièce du fournisseur du client, refacturée à l'euro près.

**Ce que PILIQI fait**

1. Une ligne « Débours » est une somme payée au nom et pour le compte du client, refacturée au centime près sur justificatif, avec la référence de sa pièce.
2. Elle n'a ni TVA ni remise ; elle s'ajoute au total à payer, sans entrer dans le TTC des ventes ni dans aucun calcul de TVA. Elle n'entre dans aucune ligne de la CA3, ni dans le prorata, les plafonds de la franchise ou le rythme de la CA3 ; un encaissement lui donne sa part, sans TVA (S19).
3. Exemple : un garage refacture 29,76 € de carte grise et 120,00 € TTC de main-d'œuvre à 20 % : TVA 20,00 € seulement sur la main-d'œuvre ; total 149,76 €.
4. Règles : `prix-et-tva.md` (« Sommes hors vente »), `documents-de-vente.md`.

**Ce sur quoi repose la décision (à confirmer)**

- CIBS L. 213-73 : les sommes remboursées à un intermédiaire pour les dépenses engagées au nom et pour le compte du client ne sont pas une contrepartie. L. 213-74 : conditions (compte de passage, justification).

**Questions au professionnel**

- La décision convient-elle, et faut-il un compte de passage dans PILIQI ?
- Les débours restent-ils bien hors de toute ligne de la CA3 ?

**État.** Décision prise, complétée le 08/12/2026 (relecture de la TVA : hors de la CA3). Maquette à mettre à jour (« Créer Facture » 067 et « Créer Devis » 066 : lignes de débours). Réponse d'un professionnel : en attente.

## D9 · Objets d'occasion

**Question.** Comment le livre de police, les rachats, le dépôt-vente et la TVA sur la marge s'ouvrent-ils à un établissement ?

**Décision de Claude : par la case « Objets d'occasion » de l'établissement, qui suppose « Revente d'articles ».**

**Pourquoi**

- Rien de nouveau en droit : les règles sont celles de S10 et de S21 à S25.
- Un établissement qui ne tient pas d'objets d'occasion n'a pas à porter un livre de police.

**Ce que PILIQI fait**

1. Un établissement qui ne coche pas « Objets d'occasion » n'a ni livre de police, ni rachat, ni dépôt-vente, ni vente sur la marge.
2. La base refuse la case « Objets d'occasion » sans « Revente d'articles ».
3. Règles : `societe-et-etablissements.md` (« Activités de l'établissement »), `achats-et-stock.md` (« Livre de police et objets d'occasion »).

**Ce sur quoi repose la décision (à confirmer)**

- CIBS L. 252-12 (ancien CGI 297 A) ; voir S10 et S21 à S25.

**Questions au professionnel**

- La décision convient-elle ? Les points ouverts sont ceux de S10 et de S21 à S25.

**État.** Décision prise. Réponse d'un professionnel : en attente.

## D10 · Vente à distance aux particuliers des autres pays de l'Union

**Question.** Que fait PILIQI quand un établissement expédie des biens à des particuliers d'un autre pays de l'Union ?

**Décision de Claude : la TVA reste française tant que le seuil de 10 000 € HT n'est dépassé ni l'année civile précédente ni l'année en cours ; PILIQI prévient à 8 000 € et refuse la vente qui ferait dépasser 10 000 €, et toute vente à distance de l'année qui suit une année au-delà.**

**Pourquoi**

- La loi fixe le lieu de la vente à distance au lieu d'arrivée, avec un seuil de petit vendeur à distance de 10 000 €.
- Au-delà, la TVA est celle du pays de destination, déclarée par le guichet unique (OSS), que PILIQI ne sait pas encore faire.
- Le refus est un choix de PILIQI, qui ne sait pas encore appliquer les taux des autres pays.
- La loi apprécie le seuil sur l'année précédente et sur l'année en cours, services électroniques compris : la décision de l'éditeur du 08/12/2026, qui ne comptait que l'année en cours, change sur ce point.

**Ce que PILIQI fait**

1. La nature d'opération « vente à distance à un particulier d'un autre pays de l'Union » existe, pour un bien expédié par l'établissement.
2. PILIQI compte, en centimes HT, ces ventes pour toute la société, sur tous ses établissements ; les services électroniques, de télécommunication ou de radiodiffusion à des particuliers d'autres pays de l'Union comptent aussi. Il prévient à 8 000 € et refuse la vente qui ferait dépasser 10 000 €, avec un message clair. Le propriétaire coche la case datée « Le seuil de 10 000 € HT des ventes à distance est dépassé », en ajout seul, à l'arrivée de la société, chaque 1er janvier pour l'année précédente, ou dès un dépassement que PILIQI ne voit pas ; cochée, ou l'année précédente dépassée selon PILIQI, elle fait refuser toute vente à distance jusqu'à la fin de l'année qui suit celle du dépassement (L. 232-16 : ni l'année précédente ni l'année en cours). Un établissement de la Guadeloupe, de la Martinique ou de La Réunion ne fait pas de vente à distance dans l'Union : les autres pays de l'Union sont pour lui des territoires tiers (L. 112-5, 2°), et un bien qu'il y expédie est un export. Un lot ajouté après l'étape 14 codera l'OSS.
3. Dans un établissement, l'avertissement et le refus ne donnent aucun montant ni aucun autre établissement ; le cumul ne se lit que dans l'espace de la société, par qui voit la TVA de la société.
4. La vente en ligne en France ne demande rien de plus : facture ou ticket de l'établissement qui expédie, e-reporting des ventes aux particuliers.
5. Exemple : 9 500 € déjà vendus en Belgique et en Allemagne ; une commande de 800 € vers Liège est refusée (10 300 €) ; une commande de 400 € passe (9 900 €). 14 000 € de ventes à distance en 2026 : toute vente à distance de 2027 est refusée dès janvier.
6. Règles : `territoires-et-ventes-hors-de-france.md` (« Vente à distance dans l'Union »), `isolation-et-lectures.md` (lecture permise du cumul).

**Ce sur quoi repose la décision (à confirmer)**

- CIBS L. 211-142 (ancien CGI 258 A) : lieu de la vente à distance intracommunautaire. L. 232-16 : petit vendeur à distance jusqu'à 10 000 € l'année précédente et l'année en cours, la qualité se perdant à compter de la date du dépassement. L. 232-15 : les services électroniques, de télécommunication et de radiodiffusion comptent dans le seuil.

**Questions au professionnel**

- Le seuil de 10 000 € doit-il se compter hors taxe ?
- Refuser la vente qui ferait dépasser le seuil, plutôt que d'appliquer le taux du pays de destination, est-il acceptable en attendant l'OSS ?
- La case datée suffit-elle à suivre les ventes faites hors de PILIQI ?

**État.** Décision prise, complétée le 08/12/2026 (relecture de la TVA : seuil sur deux années, services électroniques, case datée ; la loi change sur ce point la décision de l'éditeur du 08/12/2026 ; second contrôle : un dépassement coché bloque aussi l'année qui suit, aucune vente à distance depuis un département d'outre-mer). Maquette à mettre à jour (case datée, refus jusqu'à la fin de l'année qui suit un dépassement ; natures d'un établissement d'un département d'outre-mer). Réponse d'un professionnel : en attente.

## D11 · Guyane, Mayotte et collectivités d'outre-mer

**Question.** Que fait PILIQI pour une entreprise de Guyane, de Mayotte, de Saint-Martin, de Saint-Barthélemy ou de Saint-Pierre-et-Miquelon, où la TVA n'existe pas ? Et pour les ventes d'une entreprise de métropole ou d'un département d'outre-mer vers ces trois collectivités ?

**Décision de Claude : les cinq territoires entrent dans PILIQI, sans TVA.** Saint-Martin a sa taxe générale sur le chiffre d'affaires (TGCA), calculée exactement comme la TVA. Saint-Barthélemy et Saint-Pierre-et-Miquelon n'ont qu'une taxe de séjour de 5 %. Le régime de TVA n'est exigé que pour les établissements d'un territoire de la TVA. Les entreprises de Nouvelle-Calédonie, de Polynésie française et de Wallis-et-Futuna, qui n'ont pas de SIREN, ne s'inscrivent pas.

**Pourquoi**

- Les entreprises de ces cinq territoires ont un SIREN et leurs établissements un SIRET au répertoire Sirene. Ce sont des entreprises de France, que PILIQI sert toutes.
- La TVA ne s'applique qu'en métropole, Corse comprise, en Guadeloupe, en Martinique et à La Réunion (CIBS L. 211-7). Ce sont les territoires de la TVA.
  - La Guyane et Mayotte sont des territoires du CIBS où la TVA ne s'applique pas.
  - Saint-Martin, Saint-Barthélemy et Saint-Pierre-et-Miquelon sont des territoires tiers (L. 112-2), avec chacun son propre code des impôts.
- La loi de Saint-Martin ne dit pas comment calculer la TGCA ligne par ligne. La calculer exactement comme la TVA garde un seul moteur de calcul, et la TGCA d'une ligne s'écarte de base × taux d'un demi-centime au plus.
- Une déclaration de la TGCA sur la base arrondie × le taux (art. 258) pourrait être inférieure à la TGCA écrite sur les tickets, qui est due du seul fait de sa facturation (art. 260, 2). L'état prend donc la plus haute des deux.
- Exiger un régime de TVA d'une société qui n'a aucune opération soumise à la TVA n'aurait pas de sens. Cela vaut aussi pour une société de Cayenne ou de Mamoudzou.
- À Saint-Martin, une facture transmise par voie électronique ne tient lieu d'original qu'avec l'accord du client et une signature électronique (art. 264, IV). PILIQI ne signe pas encore ses PDF.
- « Hors UE » est faux pour Saint-Martin, qui est dans l'Union. « Territoire tiers » est le mot du CIBS.

**Ce que PILIQI fait**

1. Le territoire d'un établissement se fixe au premier contrôle concluant. Il se lit au code de la commune au répertoire Sirene, comparé en entier : 97801 pour Saint-Martin, 97701 pour Saint-Barthélemy, 97501 et 97502 pour Saint-Pierre-et-Miquelon.
   - À défaut, il se lit au code postal entier : 97150, 97133 et 97500.
   - Jamais à ses trois premiers chiffres : 97150 et 97133 commencent comme les codes de la Guadeloupe, qui a la TVA à 8,5 %.
2. Dans les cinq territoires :
   - aucune ligne de TVA, et la mention « TVA non applicable, article L. 211-7 du CIBS » ;
   - ni CA3, ni `TvaDeLaPeriode`, ni carte de la TVA ;
   - ni facture électronique ni e-reporting de leurs ventes ; une société sans aucun établissement dans un territoire de la TVA reçoit ses factures électroniques par SUPER PDP sans s'inscrire à l'annuaire comme destinataire obligé ; ces deux lectures se revérifient auprès de la DGFiP et de SUPER PDP avant le premier établissement concerné ;
   - caisse sécurisée et clôtures comme partout (D1) ;
   - des charges seulement « sans TVA », la taxe de leur pièce entrant dans leur coût.
   - En Guyane et à Mayotte, l'octroi de mer n'est pas calculé, ce que dit la création de l'établissement.
3. Régime de TVA : il n'est exigé qu'avant la première vente d'un établissement d'un territoire de la TVA. Une société dont aucun établissement n'y est (à Cayenne ou à Gustavia, par exemple) n'en choisit pas, et ses réglages fiscaux le disent. Un établissement hors des territoires de la TVA ne parle jamais du régime, ce qui révélerait un autre établissement.
4. Saint-Martin, TGCA :
   - 4 %, ou 2 % pour les travaux de logements abordables, calculée depuis le TTC, ligne par ligne, une fois, comme la TVA ;
   - une ligne sans TGCA a son motif et sa mention (art. 251 à 254) ;
   - tout document, ticket compris, suit le modèle M6-b avec une colonne « TGCA » ;
   - chaque document porte le numéro d'identification TGCA de la société, exigé avant la première vente ;
   - la TGCA est due à l'encaissement, biens compris, sauf option datée pour les débits.
5. État de la TGCA, sur la page « TVA et TGCA » :
   - mensuel, ou trimestriel quand la TGCA de l'année est inférieure à 2 000 € ;
   - il reprend les lignes du formulaire 46460 ;
   - chaque base et chaque taxe s'arrondit à l'euro ;
   - la taxe due d'une ligne est la plus haute de deux montants : la TGCA enregistrée arrondie, ou la base arrondie × le taux.
   - C'est, avec le relevé de la marge globale et l'arrondi de la CA3, une exception écrite à la règle qui interdit de recalculer la taxe d'un total.
   - C'est un document de travail en PDF et en Excel, jamais transmis.
6. Facture de Saint-Martin : la facture papier est l'original, imprimée et remise, ou envoyée par courrier. Son PDF envoyé par e-mail porte « Copie », tant que PILIQI ne signe pas ses PDF.
7. Saint-Barthélemy et Saint-Pierre-et-Miquelon : aucune taxe sur les ventes.
   - Un établissement « Hébergement » ajoute à la facture du séjour, jamais à une facture d'acompte, une ligne « Taxe de séjour (5 %) » hors chiffre d'affaires.
   - Il établit l'état du mois et suit le reversement, sans rien transmettre.
8. Depuis un territoire de la TVA vers les trois collectivités :
   - un bien expédié est un « Export vers un territoire tiers » (« Exonération de TVA, art. L. 213-12, 2° et L. 213-14 du CIBS ») ;
   - une prestation à un professionnel qui y est établi est une « Prestation à un professionnel établi dans un territoire tiers » (« TVA non applicable, art. L. 211-92 du CIBS ») ;
   - ces ventes entrent dans l'e-reporting de l'établissement qui vend.
   - « Export hors UE » et « Prestation à un professionnel hors UE » sont renommées ainsi.
9. Depuis les trois collectivités, seul un service de la règle générale à un professionnel établi dans un territoire de la TVA prend la nature « Prestation à un professionnel établi dans un territoire de la TVA ».
   - Elle porte « Autoliquidation » quand le siège de la société est hors des territoires de la TVA.
   - Elle est refusée quand il y est.
   - Le siège est imprimé sur chaque document : il ne révèle aucun autre établissement.
10. La lettre recommandée de vérification vers Saint-Pierre-et-Miquelon passe par la procédure de l'éditeur, au guichet, si l'interface la refuse.
11. Exemples :
    - un article de 104,00 € TTC à Marigot : TGCA 4,00 €, HT 100,00 € ;
    - trois articles différents à 0,39 € TTC : TGCA 0,01 €, 0,02 € et 0,02 € ;
    - une facture de 1 040,00 € TTC (TGCA 40,00 €) payée par un acompte de 300,00 € puis un solde : TGCA 11,54 € puis 28,46 € ;
    - 1 000 tickets de 0,39 € TTC dans le mois : TGCA enregistrée 20,00 €, base × 4 % = 14,80 €, taxe due 20 € ;
    - un hôtel de Gustavia, trois nuits à 450,00 € : taxe de séjour 67,50 € ;
    - une boutique de Lyon expédie un article de 120,00 € TTC à Gustavia : le client paie 100,00 €, sans TVA ;
    - une quincaillerie de Cayenne vend 100,00 € : aucune TVA, total 100,00 €.
12. Règles :
    - `prix-et-tva.md` : « Taux de TVA », « Sommes enregistrées » ; `territoires-et-ventes-hors-de-france.md` : « Territoires », « Natures d'opération », « Preuves d'export et de livraison » ;
    - `societe-et-etablissements.md` : « Territoires », « Régime de TVA obligatoire », « Numéro d'identification TGCA », « Contrôle de chaque établissement », « Limites connues » ;
    - `documents-de-vente.md`, `caisse-et-clotures.md`, `emails-audit-fichiers.md`, `charges-et-tva.md`, `facture-electronique.md`, `outillage.md`, `tableau-de-bord.md`.

**Ce sur quoi repose la décision (à confirmer)**

- CIBS, dans la numérotation de l'ordonnance n° 2026-671 :
  - L. 112-2 : territoires tiers ;
  - L. 112-4 : les cinq territoires ;
  - L. 211-7 : la TVA sur trois d'entre eux ;
  - L. 213-12 et L. 213-14 : l'export vers un territoire tiers ;
  - L. 211-92 : le lieu des services rendus à un assujetti.
- BOFiP BOI-TVA-DECLA-20-30-50-10 du 30/09/2026, § 180 et 190.
- FAQ DROM-COM de la DGFiP (21/01/2026) : les entreprises des collectivités sont hors de la facturation électronique, et les ventes vers elles relèvent du e-reporting.
- FAQ de la facturation électronique, question 1.2 : seules les opérations imposables en France relèvent du dispositif (Guyane et Mayotte).
- CGI de Saint-Martin à jour au 05/06/2026, art. 250 à 264 (opérations, exonérations, exigibilité, arrondi à l'euro, taux, déclaration, factures) ; formulaire 46460 ; communiqué de la collectivité du 16/12/2025.
- Code des contributions de Saint-Barthélemy, art. 123 à 125 (délibération n° 2024-038 CT) ; délibération n° 317/2022 de Saint-Pierre-et-Miquelon.
- Répertoire Sirene et code officiel géographique de l'INSEE ; destinations de la lettre recommandée en ligne de La Poste.
- Études : `ETUDE-TYPES-D-ACTIVITE.md` (D11) et `LOIS-COLLECTIVITES-D-OUTRE-MER.md`.

**Questions au professionnel**

- Guyane et Mayotte :
  - leurs ventes sortent-elles bien de la facture électronique et du e-reporting ? C'est une lecture de la FAQ, qu'aucun texte ne dit en toutes lettres ;
  - le seuil de l'octroi de mer interne est-il bien de 300 000 € ?
- La mention « TVA non applicable, article L. 211-7 du CIBS », qu'aucun texte n'impose, convient-elle dans les cinq territoires ?
- Un établissement d'une collectivité dont la société a son siège en métropole fait-il le e-reporting de ses ventes ?
- Une société sans établissement dans un territoire de la TVA peut-elle recevoir ses factures électroniques sans s'inscrire à l'annuaire ?
- Prestation d'un établissement d'une collectivité à un professionnel de France :
  - le critère du siège, tiré du droit de l'Union, est-il le bon ?
  - refuser la vente quand le siège est en France, plutôt qu'imprimer une autoliquidation, est-il acceptable ?
- Seuils du rythme de la CA3 : faut-il bien n'y compter que les ventes des établissements d'un territoire de la TVA ?
- État de la TGCA :
  - la taxe due d'une ligne est-elle bien la plus haute des deux montants, ou le formulaire attend-il base × taux ?
  - où se reporte la ligne de 2 %, absente du formulaire de 2024 ?
  - la ligne 07 couvre-t-elle bien le stock et le producteur ?
  - quel nom de fichier pour un état trimestriel ?
- La première livraison après importation (art. 251, I, 1°) se lit-elle bien ainsi ?
- Preuves, sans déclaration d'export : quelles preuves la douane attend-elle d'une expédition hors de Saint-Martin, et d'un bien expédié vers Saint-Martin ?
- Facture de Saint-Martin :
  - l'original papier et la copie PDF suffisent-ils, et le double numérique gardé par PILIQI suffit-il ?
  - l'avoir suit-il la même règle ?
- Hors de PILIQI à Saint-Martin : la créance irrécouvrable sous l'option pour les débits, et la TGCA d'une conciergerie qui déclare pour ses loueurs. Est-ce acceptable ?
- Taxe de séjour de Saint-Barthélemy et de Saint-Pierre-et-Miquelon :
  - le taux de 5 % est-il toujours en vigueur ?
  - comment l'arrondir (PILIQI arrondit une fois par document) ?
  - un séjour à cheval sur deux mois compte-t-il bien au mois de l'arrivée ?
  - quel est le contenu du formulaire de déclaration ?
- L'envoi de la lettre recommandée vers Saint-Pierre-et-Miquelon par l'interface marche-t-il ?

**État.** Décision prise, complétée le 08/12/2026 (relecture de la TVA : réception sans annuaire, revérification auprès de la DGFiP et de SUPER PDP). Maquette à mettre à jour (un établissement de Marigot, un hôtel de Gustavia et un gîte de Saint-Pierre ; la page « TVA et TGCA » et leurs états ; les cas chiffrés dans le fichier des cas de référence). Base de données et plan de construction à mettre à jour. Réponse d'un professionnel : en attente.

## D12 · Micro-entrepreneurs : livre des recettes et registre des achats

**Question.** Comment PILIQI aide-t-il un micro-entrepreneur à tenir ses livres obligatoires ?

**Décision de Claude : PILIQI produit de lui-même le livre des recettes et le registre des achats, à partir des ventes et des achats enregistrés.**

**Pourquoi**

- Un micro-entrepreneur tient un livre des recettes chronologique et, s'il vend des marchandises ou de l'hébergement, un registre des achats. Ils se gardent 10 ans, la forme électronique étant admise.
- Rien d'autre ne change pour lui : franchise (D3), mention « EI » (D13), règles communes.

**Ce que PILIQI fait**

1. Il produit le livre des recettes (chronologique, ventes de moins de 76 € regroupées par jour) et, s'il vend des marchandises ou de l'hébergement, le registre des achats, par période, en PDF et en tableur.
2. Ils se téléchargent dans « Télécharger les documents », comme les autres documents par période.
3. Règles : `emails-audit-fichiers.md` (« Téléchargement des documents par période »).

**Ce sur quoi repose la décision (à confirmer)**

- Fiche F23266 de service-public.fr : livre des recettes (ventes de moins de 76 € regroupées par jour), registre des achats, conservation 10 ans, forme électronique admise.

**Questions au professionnel**

- Le regroupement par jour des ventes de moins de 76 € est-il bien celui que la loi admet ?
- Le registre des achats doit-il contenir d'autres informations ?

**État.** Décision prise. Maquette à mettre à jour (« Télécharger les documents » : livre des recettes et registre des achats du micro-entrepreneur). Réponse d'un professionnel : en attente.

## D13 · Formes juridiques et tailles : ce qui change

**Question.** La forme juridique ou la taille d'une entreprise change-t-elle ce que PILIQI lui permet ?

**Décision de Claude : presque rien ; la forme ne change que les mentions d'identité des documents, et seuls deux types d'entités sont refusés.**

**Pourquoi**

- La loi demande « Entrepreneur individuel » ou « EI » pour un entrepreneur individuel (micro-entrepreneur compris), et le capital social pour les EURL, SARL, SA, SNC et SAS.
- Les recettes d'une personne publique administrative passent par un comptable public et la comptabilité publique, que PILIQI ne tient pas.
- Un assujetti unique TVA déclare pour tout son groupe : PILIQI refuse déjà toute opération commerciale à une société qui en est membre.

**Ce que PILIQI fait**

1. SARL, EURL, SAS, SASU, SA, SCA, SE, SNC, SCS, SEL, SCP, SCM, SCI, GIE, coopératives, associations, indivisions et entrepreneurs individuels s'inscrivent de la même façon. La forme ne change que les mentions d'identité des documents.
2. La société a toujours un seul propriétaire dans PILIQI, même avec plusieurs associés ou cogérants : les autres sont administrateurs.
3. Une association assujettie est acceptée comme toute entreprise. Ses ventes exonérées passent par les motifs (D7). Le courrier recommandé part au nom de son représentant, à l'adresse du répertoire Sirene, quand le registre national des entreprises ne la connaît pas.
4. Refusées à l'inscription, avec la raison : une personne morale de droit public soumise au droit administratif (catégorie de niveau I « 7 », par exemple une commune ou un établissement public administratif) ; un assujetti unique à la TVA (catégorie « 2800 »). Une personne morale de droit public soumise au droit commercial (niveau I « 4 », par exemple un établissement public industriel et commercial, une régie) est acceptée.
5. La taille ne change que la date d'entrée dans la facture électronique (D2) et le rythme de la CA3 (S16).
6. Règles : `societe-et-etablissements.md` (« Vérification de la société », « Identité et réglages communs »), `documents-de-vente.md`.

**Ce sur quoi repose la décision (à confirmer)**

- Fiche F31808 de service-public.fr : mention de l'entrepreneur individuel, capital social.
- Nomenclature des catégories juridiques de l'INSEE (mise à jour du 01/09/2022) : niveaux I « 4 » et « 7 », catégorie « 2800 ». Elle se relit à chaque mise à jour.

**Questions au professionnel**

- Refuser une personne morale de droit public administratif convient-il ?
- Les EPIC et les régies peuvent-ils tenir leur comptabilité dans PILIQI ?

**État.** Décision prise. Réponse d'un professionnel : en attente.

## D14 · Codes d'activité : la NAF 2025 au 01/01/2027

**Question.** Comment PILIQI gère-t-il le changement de nomenclature des codes d'activité au 01/01/2027, notamment pour reconnaître un cabinet d'expertise comptable ?

**Décision de Claude : PILIQI lit et garde le code tel que le répertoire Sirene le donne, avec sa nomenclature, et accepte 69.20Y (NAF 2025) et 69.20Z (NAF rév. 2) pour les cabinets.**

**Pourquoi**

- Dès le 01/01/2027, le répertoire Sirene donne les codes de la NAF 2025. L'ancien code 69.20Z « Activités comptables » devient 69.20Y.
- Tant qu'une unité active porte encore un code de la NAF rév. 2, il faut accepter les deux.

**Ce que PILIQI fait**

1. Le contrôle d'un cabinet à l'inscription accepte 69.20Y ou 69.20Z. Il en va de même du SIREN de l'expert-comptable que déclare une société. Un code absent ou d'une autre nomenclature est contrôlé par l'éditeur.
2. Les avertissements du code d'activité et les cases proposées pour chaque établissement se fondent sur une table versionnée des codes des deux nomenclatures.
3. Le code d'activité ne bloque que le cabinet (69.20Y ou 69.20Z exigé) et la personne morale de droit public administratif (D13). Ailleurs, il propose les activités de l'établissement et affiche des avertissements.
4. Règles : `societe-et-etablissements.md` (« Code d'activité »), `cabinets.md` (« Cabinets d'expertise comptable »), `isolation-et-lectures.md`.

**Ce sur quoi repose la décision (à confirmer)**

- INSEE, « La NAF 2025 » (mise à jour du 02/12/2026) : la NAF 2025 devient la référence du code APE dans Sirene au 01/01/2027 (décret n° 2025-736 du 31/07/2025). Tables de correspondance NAF rév. 2 → NAF 2025 : 69.20Z → 69.20Y, correspondance unique.
- À surveiller : la date à laquelle plus aucune unité active ne porte de code de la NAF rév. 2.

**Questions au professionnel**

- Un cabinet d'expertise comptable porte-t-il toujours le code 69.20Y, ou d'autres codes sont-ils possibles ?
- À quelle date faut-il cesser d'accepter 69.20Z ?

**État.** Décision prise. Maquette à mettre à jour (« Identité du cabinet » 212 : code 69.20Y). Réponse d'un professionnel : en attente.

## D15 · Agriculture

**Question.** Un exploitant agricole peut-il utiliser PILIQI, et avec quels taux et quel régime ?

**Décision de Claude : il s'inscrit comme toute entreprise et vend sa production comme des articles fabriqués ou préparés, sans stock suivi.**

**Pourquoi**

- Une production agricole ne s'achète pas : elle ne peut pas naître d'une facture d'achat.
- Son régime de TVA est l'un de ceux de D3, régime simplifié agricole ou remboursement forfaitaire compris.

**Ce que PILIQI fait**

1. L'exploitant crée sa production au catalogue comme des articles fabriqués ou préparés, vendus comme des biens, sans stock suivi. S'il revend des articles achetés, il coche « Revente d'articles ».
2. Ses taux sont ceux de ses produits, dans la liste des taux (5,5 % pour la plupart des produits alimentaires, 20 % pour le vin). PILIQI les propose ; la classification d'un produit reste celle de la société.
3. Exemple : un panier de légumes de 15,00 € au réel : TVA 0,78 €, HT 14,22 €.
4. Remboursement forfaitaire agricole : ses documents portent « TVA non applicable, franchise agricole, article L. 255-10 du CIBS ». La page TVA liste les encaissements de l'année de ses livraisons de biens à des assujettis, restitutions déduites ; l'exploitant en retire les ventes à un agriculteur franchisé, ajoute ses livraisons intra-européennes à une personne morale non assujettie et applique la règle des animaux de boucherie et de charcuterie.
5. Le choix du remboursement forfaitaire et son aide préviennent que la vente sur un marché à place fixe avec du personnel dédié, dans un établissement agencé pour la vente au détail, sous une marque avec de la publicité, ou de biens transformés par des méthodes industrielles, sort de la franchise agricole et est taxable, sauf usage habituel et normal de l'agriculture : une société qui en fait choisit un régime qui les taxe.
6. Régime simplifié agricole : formulaire 3517-AGR-SD (CA12A), calendrier et acomptes relus sur impots.gouv.fr au lot qui les code.
7. Règles : `catalogue.md` (« Article fabriqué ou préparé par l'entreprise »), `societe-et-etablissements.md` (« Identité et réglages communs »), `prix-et-tva.md` (« Taux de TVA »), `tva-exigible-et-regimes.md` (« Régime de TVA daté »), `documents-de-vente.md` (mentions).

**Ce sur quoi repose la décision (à confirmer)**

- Actualité d'impots.gouv.fr du 23/09/2026 (voir D3) ; CGI 298 bis ; BOI-TVA-DECLA-30-10-30, § 25.
- CIBS L. 255-10 (agriculteur franchisé), L. 255-16 (opérations hors du secteur de la franchise agricole), L. 255-19 à L. 255-21 (opérations qui donnent lieu à compensation, fait générateur à la perception ou à la restitution), L. 255-22 (exonération dérogatoire). Formulaire 3517-AGR-SD de 2026. Le texte de la mention vient de la FAQ de la caisse, pas d'un texte qui l'impose (relecture de la TVA du 08/12/2026).

**Questions au professionnel**

- Les taux proposés pour les produits agricoles sont-ils justes ?
- La mention du remboursement forfaitaire doit-elle citer L. 255-10 ou L. 255-22 ?
- La liste des encaissements suffit-elle à l'exploitant pour sa demande ?

**État.** Décision prise, complétée le 08/12/2026 (relecture de la TVA : mention, liste des encaissements, avertissement de L. 255-16, formulaire du régime simplifié agricole). Maquette à mettre à jour (mention, liste des encaissements, avertissement). Réponse d'un professionnel : en attente.

## EQ1 · Un seul signataire par dossier

**Question.** Un dossier de cabinet peut-il avoir plusieurs signataires, ou un seul ?

**Décision de Claude : un seul signataire par dossier, le responsable de la mission.** Une cosignature se fait hors de PILIQI.

**Pourquoi**

- La loi permet plusieurs signataires (la norme professionnelle NP 2300 parle de « signataire(s) »). Un seul est un choix de PILIQI.
- Un seul garant donne un seul mandat pour la télétransmission, un seul destinataire des alertes, une seule personne qui tient la vigilance anti-blanchiment.
- Le glossaire de l'Ordre parle, au singulier, du « responsable de la mission », garant de sa réalisation et du rapport émis au nom de la structure.

**Ce que PILIQI fait**

1. Chaque dossier a au plus un signataire en production. C'est un membre du cabinet ou le propriétaire dont la qualité est vérifiée et en cours (EQ9).
2. Le propriétaire du cabinet le désigne seul, dossier par dossier, en composant l'équipe.
3. Le signataire signe seul pour le cabinet la lettre de mission, l'attestation de présentation, les rapports et les attestations. Il fait seul la clôture définitive de l'exercice, vise la révision au niveau 3 et tient la vigilance du dossier. Chaque télétransmission et chaque dépôt de DSN se fait au titre de son mandat.
4. Dans un petit cabinet, l'expert-comptable seul est signataire et fait tout le travail : supervision et revue par la même personne sont permises.
5. Règles : `cabinets.md` (« Équipe du cabinet », « Signataire »).

**Ce sur quoi repose la décision (à confirmer)**

- Ordonnance n° 45-2138 du 19/09/1945, art. 12 : les travaux sont assortis de la signature personnelle de l'expert-comptable et du visa ou de la signature sociale.
- NP 2300, § 22 et A9 : le rapport identifie le ou les signataires. Glossaire de l'Ordre (arrêté du 30/05/2024), « Responsable de la mission ». Norme de management de la qualité, A33 : supervision et revue par la même personne dans une petite structure.

**Questions au professionnel**

- Un seul signataire par dossier suffit-il, ou faut-il admettre la cosignature dans PILIQI ?
- Qui signe si le signataire quitte le cabinet en cours d'exercice ?

**État.** Décision prise. Maquette à mettre à jour (écran « Membres et équipes » ; fenêtre « Équipe du dossier » ; le propriétaire n'est plus signataire d'office). Réponse d'un professionnel : en attente.

## EQ2 · Professionnel à accès partiel (art. 26-0)

**Question.** Un professionnel autorisé à exercer seulement une partie de l'expertise comptable peut-il être signataire d'un dossier dans PILIQI ?

**Décision de Claude : jamais signataire dans PILIQI.** Il signe hors de PILIQI ce que son autorisation couvre.

**Pourquoi**

- PILIQI ne peut pas lire l'étendue de l'autorisation d'un professionnel à accès partiel : il ne peut pas vérifier que le dossier entre dans son champ.
- La loi lui donne la responsabilité de ses travaux, mais l'autorisation varie d'un professionnel à l'autre.

**Ce que PILIQI fait**

1. Le propriétaire peut déclarer la qualité « professionnel autorisé à exercer partiellement » avec le n° d'inscription et le conseil régional. L'éditeur la vérifie.
2. La base refuse cette qualité comme signataire d'un dossier. Il prend tout autre rôle.
3. Règles : `cabinets.md` (« Équipe du cabinet », qualité d'un membre).

**Ce sur quoi repose la décision (à confirmer)**

- Ordonnance n° 45-2138, art. 12 (responsabilité) et art. 26-0 (professionnels à accès partiel, liste à part au tableau).
- Section du tableau de l'Ordre : listes distinctes pour les professionnels à accès partiel.

**Questions au professionnel**

- Un professionnel à accès partiel peut-il signer, au sens de l'art. 12, un document qui entre dans son champ ?
- Comment PILIQI pourrait-il lire l'étendue de son autorisation ?

**État.** Décision prise. Maquette à mettre à jour (fiche d'un membre avec sa qualité). Réponse d'un professionnel : en attente.

## EQ3 · Dossier sans signataire

**Question.** Que peut faire un dossier de cabinet qui n'a pas de signataire valable ?

**Décision de Claude : il ne valide rien.** Il n'accepte que la collecte des pièces, la saisie en brouillard et les questions au client.

**Pourquoi**

- Une production sans expert-comptable qui en réponde serait un exercice illégal (ordonnance du 19/09/1945, art. 20).
- Seul un expert-comptable inscrit, ou un salarié autorisé, répond d'un dossier (art. 3 et 12).
- Un membre peut préparer, mais personne ne peut valider ni signer sans garant.

**Ce que PILIQI fait**

1. Sans signataire valable (aucun signataire, ou signataire radié ou suspendu), le dossier refuse : toute validation, toute CA3 envoyée ou télétransmise, tout visa, toute clôture, toute publication et toute signature.
2. Le propriétaire en est prévenu dans son « À faire ». La liste d'étapes du propriétaire montre « Déclarer les experts-comptables du cabinet » tant qu'aucun membre inscrit n'est vérifié.
3. Un propriétaire non inscrit peut créer le cabinet et ses dossiers ; le cabinet ne produit qu'avec un signataire inscrit et vérifié (EQ7).
4. Règles : `cabinets.md` (« Équipe du cabinet », « Sans signataire valable »).

**Ce sur quoi repose la décision (à confirmer)**

- Ordonnance n° 45-2138, art. 2, 3, 12 et 20. Décret n° 2012-432, art. 148 (compétence des membres de l'équipe). Norme de management de la qualité (arrêté du 30/05/2024), § 27 et § 30 : le responsable de la mission garantit la réalisation de la mission.

**Questions au professionnel**

- Faut-il autoriser un autre geste (par exemple une proposition de CA3) sans signataire ?
- Un dossier sans signataire depuis longtemps doit-il avertir aussi le client ?

**État.** Décision prise. Maquette à mettre à jour (bannière « Ce dossier n'a pas de signataire » ; boutons de validation absents ; étape « Déclarer les experts-comptables du cabinet »). Réponse d'un professionnel : en attente.

## EQ4 · Ratio de quinze comptables par professionnel

**Question.** PILIQI doit-il bloquer un cabinet qui dépasse quinze comptables salariés par expert-comptable ?

**Décision de Claude : un avis au propriétaire, jamais un refus.**

**Pourquoi**

- La loi fixe un ratio de quinze comptables salariés au plus par membre de l'ordre, en équivalent temps plein, stagiaires exclus.
- PILIQI ignore le temps de travail, le personnel hors de PILIQI et qui compte comme « comptable salarié » : il ne peut pas appliquer le ratio avec certitude.

**Ce que PILIQI fait**

1. Sur la page de l'équipe, un avis prévient le propriétaire quand ses membres actifs non inscrits qui ont un rôle comptable, stagiaires exclus, dépassent quinze fois ses membres inscrits et vérifiés.
2. L'avis ne bloque aucun geste.
3. Règles : `cabinets.md` (« Équipe du cabinet »).

**Ce sur quoi repose la décision (à confirmer)**

- Ordonnance n° 45-2138, art. 19 ; décret n° 2012-432, art. 132 et 133 : quinze fois le nombre de membres de l'ordre ; équivalent temps plein ; le nombre de salariés à temps partiel ne dépasse pas le double ; les stagiaires n'entrent pas dans le calcul.

**Questions au professionnel**

- L'avis suffit-il, ou le ratio doit-il être contrôlé autrement ?
- Quels membres comptent comme « comptables salariés » ?

**État.** Décision prise. Maquette à mettre à jour (avis sur la page « Membres et équipes »). Réponse d'un professionnel : en attente.

## EQ5 · Conservation des éléments anti-blanchiment

**Question.** Combien de temps PILIQI garde-t-il le dossier de vigilance anti-blanchiment d'un client du cabinet ?

**Décision de Claude : dix ans, comme tout le dossier de travail du cabinet.**

**Pourquoi**

- La loi dit cinq ans « sous réserve de dispositions plus contraignantes » : à compter de la fin de la relation pour l'identification, à compter de l'exécution pour les opérations.
- Les livres et pièces du cabinet se gardent 10 ans. PILIQI garde 10 ans, sans purge, tout le dossier du cabinet, ce qui couvre largement les cinq ans.
- La responsabilité du cabinet peut demander de prouver sa vigilance au-delà de cinq ans.

**Ce que PILIQI fait**

1. Dossiers, équipes, rôles et leur historique se gardent 10 ans, sans purge, même après la fin du lien ou le retrait d'un membre, hors les effacements listés.
2. Le cabinet est responsable du traitement des données de ses dossiers.
3. À confirmer au regard du RGPD (minimisation des données).
4. Règles : `cabinets.md` (« Dossiers du cabinet »), `caisse-et-clotures.md`.

**Ce sur quoi repose la décision (à confirmer)**

- Code monétaire et financier, art. L. 561-12 : cinq ans, sous réserve de dispositions plus contraignantes. Norme de management de la qualité, § 28 : durée appropriée. Code de commerce L. 123-22 : 10 ans.
- NPLAB, § 16.

**Questions au professionnel**

- Garder les éléments de vigilance dix ans plutôt que cinq est-il compatible avec la minimisation du RGPD ?

**État.** Décision prise. Réponse d'un professionnel : en attente.

## EQ6 · Lecteur externe

**Question.** Un cabinet peut-il ouvrir le dossier d'un client à un tiers en lecture (commissaire aux comptes, banquier) ?

**Décision de Claude : non, aucun lecteur externe.** Le client transmet lui-même ses documents publiés.

**Pourquoi**

- Le cabinet est tenu au secret professionnel (ordonnance, art. 21 ; code pénal, art. 226-13) : il ne peut pas ouvrir le dossier d'un client à un tiers.
- Un compte n'appartient qu'à une seule société : un lecteur sans société casserait l'isolation.
- Le commissaire aux comptes tient son droit de communication du client, pas du cabinet. Le banquier reçoit du client la plaquette ou l'attestation publiée, que le client télécharge dans son espace.

**Ce que PILIQI fait**

1. Il n'existe aucun rôle de lecteur externe.
2. Si un tel accès est un jour voulu, c'est le client qui le donne, par un compte de sa société.
3. Règles : `cabinets.md` (un compte d'un cabinet appartient au cabinet ; les comptes d'une société, par `comptes-et-equipe.md`).

**Ce sur quoi repose la décision (à confirmer)**

- Ordonnance n° 45-2138, art. 21 : secret professionnel des experts-comptables, des salariés autorisés, des stagiaires et des professionnels à accès partiel. Code pénal, art. 226-13. Décret n° 2012-432, art. 147 : devoir de discrétion.

**Questions au professionnel**

- Un commissaire aux comptes peut-il recevoir, sur ordre du client, un accès à la production du cabinet ?
- La décision convient-elle ?

**État.** Décision prise. Maquette à mettre à jour (retirer le lecteur externe du tableau des rôles et de `COMPTES.md`). Réponse d'un professionnel : en attente.

## EQ7 · Propriétaire non inscrit

**Question.** Le propriétaire d'un cabinet dans PILIQI doit-il être expert-comptable inscrit ?

**Décision de Claude : non.** Il gère la structure et les liens, ne signe jamais, et le cabinet ne produit qu'avec un signataire inscrit.

**Pourquoi**

- La loi permet à une association de gestion et de comptabilité d'être dirigée par des personnes qui ne sont pas experts-comptables. Les représentants légaux d'une société d'expertise comptable sont des experts-comptables, mais le propriétaire dans PILIQI n'est pas forcément le représentant légal : un cabinet peut confier ses outils à un directeur administratif.
- Le cas courant est celui de l'expert-comptable qui exerce seul : le propriétaire est lui-même inscrit.
- Le lien de PILIQI est un accord d'accès aux données entre deux sociétés, pas l'acceptation de la mission, qui est l'acte du signataire.

**Ce que PILIQI fait**

1. Le propriétaire non inscrit garde tous les gestes qui lui sont réservés : membres, qualités, rôles, dossiers, liens avec les clients, méthodes, journal d'audit, transmission de la propriété.
2. Il n'est jamais signataire et ne signe rien.
3. PILIQI lui propose de déclarer sa qualité avec le numéro d'inscription déjà vérifié du cabinet quand il est inscrit.
4. La liste d'étapes du propriétaire montre « Créer vos membres et déclarer vos experts-comptables » tant qu'aucun membre inscrit n'est vérifié.
5. Règles : `cabinets.md` (« Équipe du cabinet »), `comptes-et-equipe.md` (transmission de la propriété).

**Ce sur quoi repose la décision (à confirmer)**

- Ordonnance n° 45-2138, art. 7 (société d'expertise comptable : deux tiers des droits de vote, représentants légaux experts-comptables) et art. 7 ter (association de gestion et de comptabilité, au moins 300 adhérents, dirigeants non tenus d'être experts-comptables).
- Norme de lutte anti-blanchiment, § 11 et § 25 : l'acceptation de la mission est l'acte du responsable de la mission.

**Questions au professionnel**

- Une personne non inscrite peut-elle gérer les comptes d'un cabinet dans un logiciel sans enfreindre la loi ?
- Doit-on exiger que le propriétaire soit le représentant légal du cabinet ?

**État.** Décision prise. Maquette à mettre à jour (liste d'étapes « Créer vos membres et déclarer vos experts-comptables » ; « Composer l'équipe de chaque dossier »). Réponse d'un professionnel : en attente.

## EQ8 · Télétransmission et DSN

**Question.** Au nom de qui un cabinet télétransmet-il une CA3 ou dépose-t-il une DSN ?

**Décision de Claude : toujours au titre du mandat du signataire du dossier.** Le chef de mission ou le signataire télétransmet la CA3 après l'accord du client ; le gestionnaire de paie dépose la DSN.

**Pourquoi**

- Le mandat implicite couvre les démarches fiscales et sociales du « professionnel de l'expertise comptable, personne physique, inscrit au tableau de l'ordre ».
- Rien ne doit partir sans un professionnel inscrit qui en réponde.
- Une CA3 ne part qu'avec l'accord du client.

**Ce que PILIQI fait**

1. Chaque envoi enregistre le nom du signataire du dossier dont il exerce le mandat.
2. Sans signataire valable, rien ne part (EQ3). Une CA3 ne part qu'après l'accord du client, donné par le propriétaire du client avec la double authentification.
3. Le chef de mission valide la CA3 et l'envoie au client pour accord ; il la télétransmet après cet accord. Le collaborateur comptable la prépare sans la valider ni l'envoyer.
4. Le gestionnaire de paie établit la paie et dépose la DSN, au titre du mandat du signataire.
5. Règles : `cabinets.md` (« Signataire », rôles d'un dossier), `charges-et-tva.md` (« Déclaration de TVA (CA3) »).

**Ce sur quoi repose la décision (à confirmer)**

- Décret n° 2012-432, art. 151, al. 4 : mandat implicite du professionnel inscrit, démarches auprès de la sécurité sociale et de l'administration fiscale, adhésion aux téléprocédures et choix d'un partenaire EDI.

**Questions au professionnel**

- Le mandat implicite couvre-t-il la télétransmission faite par un chef de mission non signataire ?
- La DSN déposée par un gestionnaire de paie est-elle bien couverte par le mandat du signataire ?

**État.** Décision prise. Maquette à mettre à jour (la télétransmission de la TVA enregistre le mandat du signataire). Réponse d'un professionnel : en attente.

## EQ9 · Qualités admises comme signataire

**Question.** Quelles qualités professionnelles permettent d'être signataire d'un dossier ?

**Décision de Claude : l'expert-comptable inscrit, quel que soit son mode d'exercice, et le salarié autorisé d'une association de gestion et de comptabilité, vérifiés et en cours.** La radiation ou la suspension constatée retire le rôle.

**Pourquoi**

- Seul un expert-comptable inscrit au tableau peut exercer. L'exercice à titre individuel, comme salarié ou comme mandataire social sont compatibles : un salarié inscrit est un expert-comptable.
- Les salariés autorisés des articles 83 ter et 83 quater signent aussi, sous leur propre responsabilité.
- Le professionnel à accès partiel (EQ2) et le stagiaire (EQ11) ne signent pas dans PILIQI.

**Ce que PILIQI fait**

1. Le propriétaire déclare la qualité de chaque membre, avec le n° d'inscription et le conseil régional. PILIQI la vérifie comme l'inscription du cabinet : annuaire de l'Ordre quand il offre un accès automatique utilisable, sinon procédure de l'éditeur, inscrite au journal d'audit.
2. La base refuse comme signataire toute ligne sans une qualité d'expert-comptable inscrit ou de salarié autorisé, vérifiée et non retirée.
3. Le n° d'inscription est unique dans le cabinet, jamais dans tout le logiciel : un même expert-comptable peut exercer dans plusieurs structures.
4. La radiation ou la suspension, constatée par l'annuaire ou par l'éditeur, retire la qualité vérifiée et, dans la même transaction, chaque rôle de signataire. Le propriétaire et l'équipe de chaque dossier touché en sont prévenus.
5. Le client ne voit que la qualité vérifiée du signataire de son dossier. Un titre déclaré et non vérifié ne sort jamais du cabinet.
6. Règles : `cabinets.md` (« Équipe du cabinet », qualité d'un membre), `isolation-et-lectures.md`.

**Ce sur quoi repose la décision (à confirmer)**

- Ordonnance n° 45-2138 : art. 3 (inscription), art. 12 (modes d'exercice compatibles, responsabilité, signature), art. 83 ter et 83 quater (salariés d'une association de gestion et de comptabilité autorisés par la commission d'inscription, lus par un extrait de recherche pour l'art. 83 ter).
- Section du tableau de l'Ordre (conseil régional des Pays de la Loire) ; annuaire officiel de l'Ordre, dont l'usage automatique pour vérifier un membre reste à établir.

**Questions au professionnel**

- Les salariés autorisés des articles 83 ter et 83 quater doivent-ils être admis comme signataires ?
- L'annuaire de l'Ordre donne-t-il un accès automatique au n° d'inscription ?

**État.** Décision prise. Maquette à mettre à jour (fiche d'un membre : qualité, n° d'inscription et état de la vérification ; le signataire se choisit parmi les seuls membres inscrits et vérifiés). Réponse d'un professionnel : en attente.

## EQ10 · Forme de la signature

**Question.** Comment un document du cabinet est-il signé dans PILIQI ?

**Décision de Claude : signature électronique du signataire, sous double authentification, avec ses références et celles du cabinet.** Le document signé est figé.

**Pourquoi**

- Les travaux doivent être assortis de la signature personnelle de l'expert-comptable et du visa ou de la signature sociale.
- La norme de l'attestation de présentation admet la signature électronique du rapport.
- Un document signé ne change plus : il engage la responsabilité du signataire.

**Ce que PILIQI fait**

1. Chaque document signé porte le nom du signataire, sa qualité, son n° d'inscription et son conseil régional, puis la dénomination et le n° d'inscription du cabinet, qui tiennent lieu de signature sociale.
2. La signature demande la double authentification, redemandée à chaque signature.
3. Le signataire signe seul la lettre de mission pour le cabinet, l'attestation de présentation, les rapports et les attestations.
4. Le document signé est figé, avec l'empreinte de son PDF.
5. Règles : `cabinets.md` (« Signataire »), `comptes-et-equipe.md` (double authentification).

**Ce sur quoi repose la décision (à confirmer)**

- Ordonnance n° 45-2138, art. 12 (version du 16/02/2022). NP 2300, § 22 et A9 : le rapport identifie les signataires, la signature peut être électronique.

**Questions au professionnel**

- La signature électronique avec le nom, le n° d'inscription et le conseil régional suffit-elle ?
- La dénomination et le n° d'inscription du cabinet valent-ils signature sociale ?

**État.** Décision prise. Maquette à mettre à jour (bloc de signature des documents). Réponse d'un professionnel : en attente.

## EQ11 · Stagiaire

**Question.** Un expert-comptable stagiaire peut-il être signataire ?

**Décision de Claude : jamais.** Il prend tout autre rôle, sous le signataire du dossier, qui supervise.

**Pourquoi**

- L'article 12 de l'ordonnance ne cite pas le stagiaire parmi ceux qui signent.
- Les stagiaires ne sont pas membres de l'ordre. Le stage dure trois ans, sous la responsabilité d'un maître de stage agréé.
- Ils n'entrent pas dans le calcul du ratio de quinze (EQ4).

**Ce que PILIQI fait**

1. La qualité de stagiaire n'est jamais admise pour le signataire : la base refuse.
2. La qualité de stagiaire ne se vérifie pas et n'ouvre aucun droit.
3. Le stagiaire prend tout autre rôle (collaborateur comptable, assistant, consultation, gestionnaire de paie, juriste).
4. Règles : `cabinets.md` (« Équipe du cabinet », qualité d'un membre).

**Ce sur quoi repose la décision (à confirmer)**

- Ordonnance n° 45-2138, art. 12 ; décret n° 2012-432, art. 67, 69 et 76 (stagiaires non membres de l'ordre ; stage de trois ans).

**Questions au professionnel**

- Un stagiaire peut-il être chef de mission ?

**État.** Décision prise. Maquette à mettre à jour (fiche d'un membre : qualité stagiaire). Réponse d'un professionnel : en attente.

## EQ12 · Identification avant la lettre de mission

**Question.** Quand l'identification du client doit-elle être faite par rapport à la lettre de mission ?

**Décision de Claude : la lettre de mission ne se signe qu'après l'identification du client et du bénéficiaire effectif et le niveau de risque, enregistrés par le signataire.**

**Pourquoi**

- La loi impose d'identifier le client et le bénéficiaire effectif avant d'entrer en relation.
- Le responsable de la mission décide d'accepter la mission, fixe le niveau de risque et le réexamine.
- Il peut confier à son équipe la collecte des éléments, mais il en assure personnellement la responsabilité.

**Ce que PILIQI fait**

1. Le signataire tient la vigilance du dossier : identification du client et de son bénéficiaire effectif, niveau de risque, décision d'accepter ou de garder la mission.
2. Le chef de mission et le collaborateur comptable y déposent les éléments qu'ils recueillent, sans la lire.
3. La lettre de mission ne se signe qu'une fois l'identification et le niveau de risque enregistrés. Avec la vigilance (M17, deuxième lot), cette règle s'applique ; avant ce lot, le dossier sans lettre signée reste signalé en rouge.
4. Règles : `cabinets.md` (« Signataire »).

**Ce sur quoi repose la décision (à confirmer)**

- Code monétaire et financier, art. L. 561-5 (identification avant la relation d'affaires). Décret n° 2012-432, art. 151 (contrat écrit). NPLAB (arrêté du 07/12/2020), § 11, § 25 et A11.

**Questions au professionnel**

- L'identification doit-elle toujours précéder la signature de la lettre de mission ?
- Qui peut recueillir les éléments d'identification ?

**État.** Décision prise. Maquette à mettre à jour (vigilance du dossier, avec le deuxième lot de M17). Réponse d'un professionnel : en attente.

## EQ13 · Personne politiquement exposée ou pays listé

**Question.** Qui accepte ou garde une mission pour un client qui est une personne politiquement exposée ou situé dans un pays listé ?

**Décision de Claude : l'accord du responsable du dispositif anti-blanchiment ou du propriétaire, inscrit au journal du dossier.**

**Pourquoi**

- Pour ces clients, la norme demande une décision de l'organe exécutif ou d'une personne qu'il habilite.
- Le responsable du dispositif est une personne de position hiérarchique élevée désignée par la structure ; à défaut, c'est le représentant légal.

**Ce que PILIQI fait**

1. Pour un client PPE ou d'un pays listé, accepter ou garder la mission demande, en plus de la décision du signataire, l'accord du responsable du dispositif ou du propriétaire, inscrit au journal du dossier.
2. Le responsable du dispositif est désigné par le propriétaire parmi les membres actifs, un à la fois. Tant que personne n'est désigné, c'est le propriétaire.
3. Il lit la fiche et la vigilance de tous les dossiers, et rien d'autre de ces dossiers.
4. Règles : `cabinets.md` (« Équipe du cabinet », responsable du dispositif anti-blanchiment).

**Ce sur quoi repose la décision (à confirmer)**

- Code monétaire et financier, art. L. 561-32 : le dispositif et la personne responsable (version du 30/12/2024). NPLAB, § 11, § 14 et § 15.

**Questions au professionnel**

- L'accord du propriétaire non inscrit vaut-il accord de la personne habilitée ?

**État.** Décision prise. Maquette à mettre à jour (vigilance du dossier ; désignation du responsable du dispositif sur « Membres et équipes »). Réponse d'un professionnel : en attente.

## EQ14 · Déclaration de soupçon

**Question.** PILIQI doit-il garder trace d'une déclaration de soupçon faite à TRACFIN ?

**Décision de Claude : non. PILIQI n'a aucun champ, aucune case ni aucun statut qui dirait qu'une déclaration a été faite.** L'expert-comptable la fait lui-même, hors de PILIQI.

**Pourquoi**

- La déclaration est confidentielle. Il est interdit d'en révéler l'existence au client ou à des tiers.
- Les experts-comptables s'acquittent personnellement de l'obligation de déclaration, sur la plateforme Ermes de TRACFIN.
- Sa copie n'est pas gardée dans le dossier permanent. Une trace dans PILIQI pourrait la révéler.

**Ce que PILIQI fait**

1. La vigilance d'un dossier ne se lit que par le signataire, le responsable du dispositif et le propriétaire. Le client ne la voit jamais.
2. PILIQI n'a aucun champ, case ni statut de déclaration de soupçon, et n'envoie rien à TRACFIN.
3. Règles : `cabinets.md` (« Équipe du cabinet »), `isolation-et-lectures.md` (la vigilance n'est jamais lue depuis la société du client).

**Ce sur quoi repose la décision (à confirmer)**

- Code monétaire et financier, art. L. 561-18 (confidentialité) et R. 561-23, IV (déclaration faite personnellement par l'expert-comptable), lus par extraits de recherche. NPLAB, § 47, § 48 et A48.

**Questions au professionnel**

- La décision convient-elle, ou faut-il un autre moyen de rappeler à l'expert-comptable qu'une déclaration est à faire, sans en révéler l'existence ?

**État.** Décision prise. Réponse d'un professionnel : en attente.

## EQ15 · Secret entre les membres

**Question.** Ce que voit un membre du cabinet : tous les dossiers, ou seulement les siens ?

**Décision de Claude : un membre ne voit que les dossiers où il a un rôle, et dans chacun ce que ses rôles ouvrent.** Les données personnelles des salariés ne se lisent que par le gestionnaire de paie et le signataire, chaque consultation tracée.

**Pourquoi**

- Le secret professionnel et le devoir de discrétion s'imposent aux membres du cabinet.
- Le professionnel doit s'assurer que les membres de l'équipe qui reçoivent des travaux ont une compétence appropriée et respectent la discrétion.
- Les données des salariés d'un client sont particulièrement sensibles.

**Ce que PILIQI fait**

1. Un membre ne voit que les dossiers où il a un rôle. Le propriétaire voit tous les dossiers en lecture, hors les données personnelles des salariés. Les honoraires et la rentabilité de tout le cabinet se lisent par le propriétaire, ceux d'un dossier par son signataire et son chef de mission.
2. Les rôles partagent entre les membres ce que le client accorde au cabinet (les huit cases) ; ils ne l'étendent jamais. Le gestionnaire de paie et le juriste ne lisent pas les pièces des établissements.
3. Le client ne lit de l'équipe que les noms et les rôles sur son dossier, et la qualité vérifiée du signataire.
4. Règles : `cabinets.md` (« Équipe du cabinet », « Un membre du cabinet ne voit que les dossiers où il a un rôle »), `isolation-et-lectures.md`.

**Ce sur quoi repose la décision (à confirmer)**

- Ordonnance n° 45-2138, art. 21 (secret professionnel). Décret n° 2012-432, art. 147 et 148 (discrétion, compétence des membres de l'équipe). Code pénal, art. 226-13.

**Questions au professionnel**

- Le propriétaire doit-il pouvoir lire les données personnelles des salariés d'un dossier où il n'a pas de rôle de paie ?
- Un membre en consultation peut-il lire la paie d'un dossier ?

**État.** Décision prise. Maquette à mettre à jour (visibilité des dossiers selon l'équipe ; l'équipe du dossier côté client). Réponse d'un professionnel : en attente.

## R1 · Dépôt de garantie gardé

**Question.** Quand un établissement « Location » garde tout ou partie d'un dépôt de garantie, cette somme porte-t-elle de la TVA ?

**Décision de Claude : selon son motif.** La part gardée pour un dommage au bien loué est une indemnité, hors du champ de la TVA ; la part gardée pour régler une facture restée due du même client (loyer, frais) est un paiement de cette facture, dont la TVA est exigible ce jour-là ; le reste se rend.

**Pourquoi**

- Une indemnité qui répare un préjudice, sans service rendu en échange, est hors du champ de la TVA.
- Une somme gardée pour payer un loyer ou des frais facturés est la contrepartie de cette prestation : c'est un encaissement, qui rend sa TVA exigible.
- La décision de l'éditeur du 08/12/2026 mettait toute part gardée hors de la TVA : la loi la change pour la part qui règle une facture.

**Ce que PILIQI fait**

1. La part gardée l'est avec son motif, par un compte autorisé à encaisser, jamais au-delà de ce qui reste du dépôt.
2. Pour un dommage : un reçu d'indemnité numéroté, dans sa propre série par établissement et par année, sans TVA, hors chiffre d'affaires, hors de la CA3 et des plafonds de la franchise.
3. Pour une facture restée due : un paiement de cette facture, du mode « Dépôt de garantie », imputé sur elle, jamais en espèces ; sa TVA suit la répartition des encaissements (S19).
4. Le reste se rend. Chaque geste porte son jeton de demande répétée et s'inscrit au journal d'audit ; la caisse et les grands totaux comptent à part les dépôts reçus, rendus et gardés et les indemnités (R3).
5. Exemple : dépôt de 500,00 €, loyer impayé de 120,00 € TTC à 20 %, rayure réparée pour 80,00 € : 120,00 € réglés par le dépôt (TVA 20,00 € exigible ce jour-là), 80,00 € d'indemnité sans TVA, 300,00 € rendus.
6. Règles : `prix-et-tva.md` (« Sommes hors vente »), `paiements-et-avoirs.md` (« Dépôts de garantie »), `documents-de-vente.md` (reçu d'indemnité), `caisse-et-clotures.md`.

**Ce sur quoi repose la décision (à confirmer)**

- BOI-TVA-BASE-10-10-10 : les sommes qui réparent un préjudice ne sont pas la contrepartie d'une opération et n'entrent pas dans la base de la TVA (cité par la relecture de la TVA, paragraphe non relu).
- CIBS L. 214-6 : la TVA d'une prestation de services est exigible à l'encaissement.
- Le reçu numéroté de l'indemnité est une décision de Claude : aucun texte relu ne l'impose.

**Questions au professionnel**

- Le reçu d'indemnité numéroté convient-il, ou faut-il un autre document ?
- Des frais de remise en état chiffrés sur devis et retenus sur le dépôt sont-ils une indemnité ou une prestation taxable ?

**État.** Décision prise le 08/12/2026 (relecture de la TVA ; la loi change sur ce point la décision de l'éditeur du 08/12/2026). Maquette à mettre à jour (« Location » : dépôt gardé avec son motif, reçu d'indemnité, paiement du mode « Dépôt de garantie »). Réponse d'un professionnel : en attente.

## R2 · Détaxe : régularisation au visa

**Question.** Quand le bordereau de détaxe d'un voyageur établi hors de l'Union est visé, comment PILIQI régularise-t-il la TVA du ticket ?

**Décision de Claude : au visa noté, la vente devient une exportation exonérée, par une régularisation sur la déclaration de la période où le visa est noté.**

**Pourquoi**

- Le ticket se fait à la TVA française : l'exonération n'est acquise qu'au visa du bordereau.
- Une CA3 déjà déposée ne se reprend pas : la régularisation va sur la déclaration en cours.

**Ce que PILIQI fait**

1. Le n° du bordereau se note sur le ticket, qui attend son visa dans l'« À faire ».
2. La date du visa se note par qui note les bordereaux, une fois par bordereau, inscrite au journal d'audit.
3. Une régularisation qui désigne le ticket et le bordereau retire sa base HT et sa TVA de la ligne de leur taux et porte la base à la ligne des exportations hors de l'Union, sur la déclaration de la période du visa, où `TvaDeLaPeriode` la compte.
4. Le visa et le remboursement au voyageur portent chacun leur jeton de demande répétée ; les remboursements de détaxe se comptent à part dans les grands totaux (R3).
5. Exemple : un ticket de 1 200,00 € TTC à 20 % du 10/03 (TVA 200,00 €, HT 1 000,00 €), visa noté le 20/04 : la CA3 d'avril retire 1 000,00 € de base et 200,00 € de taxe de la ligne de 20 % et porte 1 000,00 € aux exportations.
6. Règles : `territoires-et-ventes-hors-de-france.md` (« Détaxe »), `tva-exigible-et-regimes.md` (« TVA d'une période »), `paiements-et-avoirs.md`, `caisse-et-clotures.md`.

**Ce sur quoi repose la décision (à confirmer)**

- CIBS L. 213-12, 2° et L. 213-15 : exonération des biens emportés dans ses bagages par un voyageur établi hors de l'Union.
- Non relus : l'effet de la régularisation dans l'e-reporting, à lire dans les spécifications externes ; la ligne des exportations dans la notice de la CA3 de 2027.

**Questions au professionnel**

- La régularisation sur la déclaration du mois du visa, plutôt que sur celle de la vente, convient-elle ?
- Comment la régularisation se transmet-elle dans l'e-reporting ?

**État.** Décision prise le 08/12/2026 (relecture de la TVA). Maquette à mettre à jour (date du visa, régularisation sur la page TVA). Réponse d'un professionnel : en attente.

## R3 · Clôtures du mois et de l'exercice, grands totaux

**Question.** Que garde la caisse sécurisée au-delà de la clôture du jour ?

**Décision de Claude : une clôture de chaque mois et de chaque exercice, et des grands totaux perpétuels, chacun à part.**

**Pourquoi**

- La condition de clôture d'un système de caisse demande une clôture au moins annuelle, avec le cumul de la période et un grand total perpétuel.
- Une somme que la caisse ne compte pas à part (débours, taxe de séjour, dépôts de garantie) se mêlerait au chiffre d'affaires.

**Ce que PILIQI fait**

1. Chaque mois et chaque exercice de l'établissement ont une clôture signée, écrite une seule fois, numérotée, qui ne se modifie ni ne se supprime, produite au lendemain de leur dernière clôture du jour ; elle additionne leurs clôtures du jour sans rien recalculer et garde les grands totaux à sa fin ; l'exercice clos donne une archive signée, conservée dix ans.
2. Grands totaux perpétuels de l'établissement, en centimes, depuis sa première vente, jamais remis à zéro, chacun à part : ventes TTC, avoirs en moins ; ventes en valeur absolue, avoirs comptés en plus ; TTC et TVA par taux (à Saint-Martin, par taux de TGCA) ; TTC et TVA de la marge, par taux ; acomptes ; débours ; taxe de séjour ; dépôts de garantie reçus, rendus et gardés ; indemnités ; encaissements par mode, contre-passations déduites ; crédits d'avoir utilisés ; remboursements de détaxe.
3. Règles : `caisse-et-clotures.md` (« Clôtures du mois et de l'exercice »).

**Ce sur quoi repose la décision (à confirmer)**

- BOI-TVA-DECLA-30-10-30 : condition de clôture (cité par la relecture de la TVA, paragraphes non relus) ; BOI-LETTRE-000242 : modèle d'attestation de l'éditeur, page non ouverte.
- La liste des grands totaux est une décision de Claude.

**Questions au professionnel**

- La liste des grands totaux est-elle complète ?
- Faut-il garder à part les totaux des débours, de la taxe de séjour et des dépôts de garantie, ou suffit-il qu'ils n'entrent pas dans le chiffre d'affaires ?

**État.** Décision prise le 08/12/2026 (relecture de la TVA). Maquette à mettre à jour (clôtures du mois et de l'exercice, grands totaux). Réponse d'un professionnel : en attente.

## R4 · CA3 déposées hors de PILIQI

**Question.** Une société sans cabinet lié déclare sa TVA hors de PILIQI : comment PILIQI sait-il qu'une période est déclarée, et d'où part le crédit à reporter ?

**Décision de Claude : la société note chaque CA3 qu'elle a déposée.** Un cabinet d'expertise comptable note de même ses propres CA3.

**Pourquoi**

- Sans CA3 déposée, une période ne serait jamais déclarée, et le crédit reporté (ligne 22 de la CA3, qui reprend la ligne 27 de la déclaration précédente) n'aurait pas d'ancre.
- Le circuit de la CA3 dans PILIQI passe par le cabinet lié ; une société sans cabinet lié, et un cabinet pour sa propre TVA, n'en ont pas.

**Ce que PILIQI fait**

1. La société note chaque CA3 déposée : sa période, sa ligne 27 (crédit à reporter), sa TVA nette due, sa date de dépôt et l'accusé de la DGFiP en pièce jointe.
2. Seuls le propriétaire et l'expert-comptable déclaré qui voit la TVA de la société la notent, avec la double authentification ; la note porte son jeton de demande répétée, s'inscrit au journal d'audit et ne s'efface jamais ; une erreur se corrige par une nouvelle note de la même période, avec un motif, la dernière valant.
3. La période est alors déclarée : la page TVA montre le montant noté et son écart avec l'estimation, et sa ligne 27 ancre la chaîne du crédit.
4. Règles : `charges-et-tva.md` (« CA3 notée »), `tva-exigible-et-regimes.md` (« TVA d'une période »).

**Ce sur quoi repose la décision (à confirmer)**

- Notice de la CA3 (3310-CA3-SD) : la ligne 22 reporte le crédit de la ligne 27 de la déclaration précédente, à relire dans la notice de 2027.
- La note n'est qu'un relevé de ce que la société a déposé : PILIQI ne la transmet pas (décision de Claude).

**Questions au professionnel**

- Les montants notés suffisent-ils à tenir la chaîne du crédit ?
- (Choix de produit, pour plus tard : un cabinet pourrait préparer sa propre CA3 par un dossier interne ; aucun texte ne l'impose, la CA3 notée suffit.)

**État.** Décision prise le 08/12/2026 (relecture de la TVA). La CA3 propre d'un cabinet reste notée ; un dossier interne serait un choix de produit, que l'éditeur peut demander plus tard. Maquette à mettre à jour (page TVA sans cabinet lié : CA3 notées de l'année et bouton qui en note une). Réponse d'un professionnel : en attente.

## R5 · Adresse d'un établissement en diffusion partielle

**Question.** Le répertoire Sirene ne diffuse, d'un établissement en diffusion partielle, que sa commune et son code d'activité. Faut-il exiger sa voie et son code postal à sa création dans PILIQI ?

**Décision de Claude : oui.** La voie et le code postal sont obligatoires, le complément facultatif ; le code postal doit être dans le territoire de la commune lue au répertoire.

**Pourquoi**

- Toute facture porte le nom complet et l'adresse du vendeur (CGI, annexe II, art. 242 nonies A, I, 1° ; BOI-TVA-DECLA-30-20-20-10) : sans voie ni code postal, ses documents de vente n'auraient pas d'adresse.
- La diffusion partielle cache l'adresse au public, pas à l'entreprise elle-même, qui la connaît et la saisit.

**Ce que PILIQI fait**

1. À la création d'un établissement en diffusion partielle, sa voie et son code postal se tapent et sont obligatoires ; la création est refusée sans eux, avec un message qui le dit.
2. Ils se modifient ensuite sur sa fiche, toujours obligatoires ; sa commune et sa ville ne changent qu'avec son SIRET.
3. Le courrier recommandé de la vérification part toujours à l'adresse lue au registre national des entreprises, jamais à l'adresse tapée.
4. Règle : `societe-et-etablissements.md` (« À la création, PILIQI propose la liste des établissements actifs… »).

**Ce sur quoi repose la décision (à confirmer)**

- L'adresse de l'établissement qui vend suffit-elle, ou faut-il aussi celle du siège ? Le BOFiP admet l'adresse ou le lieu du siège ; PILIQI imprime l'adresse de l'établissement, et le siège dans les mentions de la société.

**Questions au professionnel**

- L'adresse tapée d'un établissement en diffusion partielle convient-elle pour ses factures, sans autre justificatif ?

**État.** Décision prise le 09/12/2026 (second contrôle de la correction 3 du module 1). Maquette à mettre à jour (création et fiche d'un établissement en diffusion partielle) ; réponse en attente.

## R6 · Inscription en ligne : conditions générales, récapitulatif, accusé de réception, informations

**Question.** Que doit montrer et garder l'inscription d'une société, contrat conclu en ligne entre professionnels ?

**Décision de Claude.** Deux cases non cochées et obligatoires (conditions générales acceptées ; « Je déclare agir pour cette entreprise »), un récapitulatif corrigeable avant le bouton qui crée la société, un e-mail d'accusé de réception aussitôt après, une information courte sur les données personnelles, et les mentions légales en pied de chaque page publique.

**Pourquoi**

- Un contrat conclu par voie électronique demande l'information avant la commande, la vérification et la correction avant la confirmation, et un accusé de réception sans délai injustifié (Code civil, art. 1127-1 à 1127-3). Entre professionnels, l'art. 1127-3 permet d'y déroger ; PILIQI le respecte quand même, à coût nul.
- Les données collectées auprès de la personne demandent l'information de l'art. 13 du RGPD ; celles lues au répertoire Sirene, celle de l'art. 14.
- L'éditeur d'un service en ligne s'identifie sur le site (loi n° 2004-575 du 21 juin 2004, art. 6, modifiée par la loi n° 2024-449 du 21 mai 2024).
- « Je déclare agir pour cette entreprise » n'est qu'une déclaration : la preuve de la qualité reste le courrier recommandé adressé au siège.

**Ce que PILIQI fait**

1. La demande du lien d'inscription porte les deux cases, non cochées ; sans elles, rien n'est créé. PILIQI garde la version des conditions acceptée, l'instant (UTC), la société et la personne.
2. Au-dessus du bouton, une information courte (responsable du traitement, finalités, base légale, durées, droits, contact) renvoie à la politique de confidentialité.
3. Avant le bouton qui crée la société, un récapitulatif permet de revoir et de corriger chaque donnée ; aussitôt après, un e-mail accuse réception (société créée, courrier parti, lien de la page « Vérification »).
4. Chaque page publique porte en pied : Mentions légales, Politique de confidentialité, Conditions générales d'utilisation, Aide.
5. Règles : `comptes-et-equipe.md` (« Inscription d'une société »), `ecrans.md` (« Chaque page publique… »).

**Ce sur quoi repose la décision (à confirmer)**

- Le texte des art. 1127-1 et 1127-3 du Code civil est à relire sur Légifrance (refus de lecture le 09/12/2026) ; l'art. 1127-2 est confirmé.
- La liste exacte des mentions de l'art. 6 de la loi de 2004, dans sa version modifiée par la loi SREN, est à relire sur Légifrance.

**Questions au professionnel**

- L'accusé de réception par e-mail après la création de la société suffit-il ?
- Les mentions légales prévues (identité de l'éditeur, hébergeur, contact) sont-elles complètes ?

**État.** Décision prise le 09/12/2026 (écrans du module 2 acceptés) ; maquette à mettre à jour (module 2) ; réponse en attente.

## R7 · Mot de passe et essais manqués

**Question.** Les règles du mot de passe de PILIQI (8 caractères, ni l'identifiant, ni un caractère répété, ni une suite de chiffres) et l'attente après des essais manqués suffisent-elles à la recommandation de la CNIL ?

**Décision de Claude.** Non : PILIQI applique le cas n° 2 de la recommandation (restriction d'accès), en ajoutant « trois des quatre sortes de caractères » et une attente exponentielle chiffrée.

**Pourquoi**

- Avec une restriction d'accès, la CNIL demande l'équivalent de 50 bits d'entropie, dont le premier exemple est 8 caractères au moins de trois des quatre sortes (majuscules, minuscules, chiffres, caractères spéciaux) ; sans restriction, 80 bits (délibération n° 2022-100 du 21 juillet 2022, § 41 à 44).
- La restriction peut être une temporisation exponentielle de plus d'une minute après cinq échecs, avec 25 essais au plus par 24 heures (§ 43 et 44) ; un blocage définitif permettrait à un tiers d'empêcher le propriétaire de se connecter.

**Ce que PILIQI fait**

1. Un mot de passe choisi compte 8 caractères au moins, dont trois au moins des quatre sortes, en plus des règles existantes ; un message du catalogue refuse les autres.
2. Le premier mot de passe d'un membre (son identifiant) ne sert que depuis un poste reconnu de l'établissement (règle existante) : la restriction d'accès y est plus forte.
3. Après cinq essais manqués, deux minutes d'attente, qui doublent à chaque nouvelle série de cinq ; au plus 25 essais par 24 heures ; jamais de blocage définitif, jamais sur un poste où le compte s'est déjà connecté. Le code de l'application d'authentification suit le même régime ; le code du courrier garde son plafond.
4. Règle : `comptes-et-equipe.md` (« Mot de passe choisi… », « Les essais de connexion manqués… »).

**Ce sur quoi repose la décision (à confirmer)**

- La recommandation n'est pas une obligation ; PILIQI la suit parce qu'elle sert de référence en cas de contrôle.

**Questions au professionnel**

- Le cas n° 2, avec cette attente, convient-il à un logiciel de facturation et de caisse ?

**État.** Décision prise le 09/12/2026 ; maquette à mettre à jour (module 2) ; réponse en attente.

## R8 · Double authentification et appareil retenu

**Question.** Comment mettre en œuvre la double authentification, et le témoin qui retient un appareil pendant 30 jours demande-t-il un consentement ?

**Décision de Claude.** Codes TOTP, codes de secours hachés ; le témoin de l'appareil retenu est un témoin d'authentification, exempté de consentement, posé seulement à la demande de la personne.

**Pourquoi**

- La norme TOTP (RFC 6238) donne des codes à six chiffres valables 30 secondes ; la CNIL recommande l'authentification multifacteur (délibération n° 2025-019 du 20 mars 2025) ; ANSSI, recommandations relatives à l'authentification multifacteur et aux mots de passe (2021).
- Un traceur strictement nécessaire au service demandé, dont l'authentification et la sécurité, est exempté de consentement (loi n° 78-17 du 6 janvier 1978, art. 82 ; CNIL, lignes directrices « cookies et autres traceurs », délibération n° 2020-091 modifiée).

**Ce que PILIQI fait**

1. Codes à six chiffres valables 30 secondes ; dix codes de secours à usage unique, montrés une seule fois et enregistrés hachés ; mise en service confirmée par un premier code ; désactivation avec le mot de passe, là où elle n'est pas obligatoire.
2. « Ne plus demander le code sur cet appareil pendant 30 jours » : case non cochée, appareil personnel seulement, retrait depuis le profil ; la page dit que le témoin ne sert qu'à cela ; aucun bandeau de consentement.
3. Règle : `comptes-et-equipe.md` (« Double authentification », « Ne plus demander le code… »).

**Ce sur quoi repose la décision (à confirmer)**

- Les numéros des délibérations de la CNIL de 2025 sont à confirmer sur Légifrance.

**Questions au professionnel**

- Aucune.

**État.** Décision prise le 09/12/2026 ; maquette à mettre à jour (module 2) ; réponse en attente.

## R9 · Réponse unique, durée des liens et pièces déposées

**Question.** Que doivent répondre les refus de connexion, de code et de lien, combien de temps vivent les liens envoyés par e-mail, et que garder des pièces déposées quand le courrier n'a pas abouti ?

**Décision de Claude.** Une seule réponse, qui ne révèle rien ; des liens à usage unique et de courte durée ; des pièces limitées, chiffrées et effacées vite.

**Pourquoi**

- Des messages distincts laisseraient deviner qu'un compte, une adresse ou un SIREN existe (OWASP, Authentication Cheat Sheet et Forgot Password Cheat Sheet ; `isolation-et-lectures.md`).
- Un jeton envoyé par e-mail doit être aléatoire, à usage unique et de courte durée (OWASP, Forgot Password Cheat Sheet).
- Les données collectées sont limitées au nécessaire et gardées le temps de leur finalité (RGPD, art. 5-1-c et 5-1-e ; CNIL, fiche « Les durées de conservation » et recommandations sur la copie de pièce d'identité).

**Ce que PILIQI fait**

1. Une seule réponse pour toute erreur de connexion, pour tout code du courrier refusé et pour tout lien refusé ; « Mot de passe oublié » et la demande d'inscription répondent de même que l'adresse ou le SIREN existe ou non, hors le refus du SIREN déjà pris.
2. Liens à usage unique : inscription, nouvelle adresse et transmission, 24 heures ; premier mot de passe d'un expert-comptable de la société, 7 jours ; « Mot de passe oublié », 60 minutes, une demande par minute au plus.
3. Pièces déposées quand le courrier n'a pas abouti : un extrait Kbis ou du registre national des entreprises de moins de trois mois et une pièce d'identité du représentant légal, chiffrés, effacés dès la décision de l'éditeur et au plus tard 30 jours après leur dépôt ; la page dit à quoi ils servent et quand ils s'effacent.
4. Règles : `comptes-et-equipe.md` (« Une seule réponse… », « Liens envoyés par e-mail »), `societe-et-etablissements.md` (« Un seul nouveau courrier peut être demandé… »).

**Ce sur quoi repose la décision (à confirmer)**

- Les trois mois de l'extrait sont l'usage de PILIQI existant, non un texte.

**Questions au professionnel**

- Une durée plus courte que 30 jours pour les pièces déposées est-elle attendue ?

**État.** Décision prise le 09/12/2026 ; maquette à mettre à jour (module 2) ; réponse en attente.

## ST1 · Casse, perte, vol et manquants d'inventaire

**Question.** Quand le stock d'un établissement diminue sans vente (casse, perte, vol, manquant constaté à l'inventaire), que devient la TVA déduite à l'achat, sur quelle base se reverse-t-elle, et que fait PILIQI pour l'inventaire de l'entreprise ?

**Décision de Claude : la TVA réellement déduite sur un bien disparu se reverse, sauf destruction justifiée, vol prouvé par une plainte et démarque inconnue d'un commerce de détail.** Chaque écart passe par une fiche de comptage ou de casse, numérotée, avec son motif, et PILIQI rappelle l'inventaire de fin d'exercice. Corrigée le 09/12/2026 après la revue (démarque inconnue ; base de la TVA réellement déduite).

**Pourquoi**

- La disparition d'un bien exclut qu'il serve à une opération ouvrant droit à déduction : elle rend exigible le reversement de la taxe initialement déduite, quelle que soit son origine, sauf les dispenses ci-dessous (BOI-TVA-DED-60-30, § 20). La base est donc la TVA déduite à l'achat, et non un taux du produit : un article de restauration a deux taux de vente, et un bien acheté à un fournisseur en franchise n'a porté aucune TVA déductible.
- Destruction justifiée, accidentelle et prouvée ou volontaire et traduite en comptabilité : aucune régularisation (§ 30).
- Vol ou détournement prouvé par la plainte pour vol ou pour abus de confiance déposée auprès du procureur de la République : aucune régularisation (§ 40).
- « Pour les vols de faible importance dans les magasins, désignés sous le terme de « démarque inconnue », il est admis que la régularisation ne soit pas effectuée » ; la dispense vaut pour tous les commerçants détaillants qui en sont victimes en raison de leur méthode de vente et de la nature des marchandises vendues, « sous réserve que les dispositions se maintiennent dans les proportions habituellement constatées » (on lit « disparitions ») ; aucune plainte n'est exigée (§ 50).
- Tout commerçant fait au moins une fois tous les douze mois l'inventaire de ses biens ; le stock du grand livre doit pouvoir se comparer à ce qui est compté.

**Ce que PILIQI fait**

1. Un manquant d'une fiche de comptage non marquée « Démarque inconnue », une casse « perte », ou un vol sans référence de plainte donne, ligne par ligne, une TVA à reverser : quantité manquante × TVA réellement déduite par unité, arrondie une fois au centime ; la fiche en garde la somme.
2. La TVA réellement déduite par unité (`tva_deduite_unitaire`, en dix-millièmes d'euro) est une moyenne pondérée, calculée sur les mêmes mouvements du produit, dans le même ordre et avec le même arrondi au dix-millième que le coût moyen pondéré (S149) : une entrée d'achat ajoute la TVA déductible de sa ligne d'achat ; une entrée d'inventaire d'ouverture ajoute l'arrondi de son coût unitaire × le taux de la TVA déduite à l'achat que la saisie donne (0 quand l'achat n'a porté aucune TVA déductible) ; une entrée du livre de police n'ajoute rien ; une sortie la laisse inchangée. Elle vaut 0 quand aucun achat n'a porté de TVA déductible : achat à un fournisseur en franchise, société en franchise ou sans droit à déduction.
3. C'est la TVA entière, même dans une société mixte : PILIQI déduit en entier la TVA d'une facture d'achat de marchandises, que le prorata ne touche pas (il ne vise que les lignes de charges, `charges-et-tva.md`, « Société mixte »), et reverse ce qu'il a déduit.
4. Une casse « destruction », avec son motif écrit qui dit la preuve que l'entreprise garde, un vol avec la référence de sa plainte, et un manquant de comptage marqué « Démarque inconnue » ne donnent aucune TVA à reverser. La case « Démarque inconnue » s'offre à la validation d'un comptage qui a un manquant, dans un établissement qui a coché « Revente d'articles » ; l'écran avertit que la dispense ne vaut que tant que les disparitions restent dans les proportions habituellement constatées dans l'établissement ; aucune plainte n'est demandée.
5. La TVA de la période additionne la TVA à reverser des fiches validées dans la période, à la ligne « TVA antérieurement déduite à reverser » de la CA3 ; l'écriture de la fiche est `607` débit, `44574` crédit (CS1) ; rien dans une société en franchise ou en activité exonérée, ni pour un établissement hors des territoires de la TVA.
6. Toute correction du stock à la main passe par une fiche numérotée de l'établissement, validée par le propriétaire, un responsable ou un compte qui a la case « ajuster le stock », jamais par un compte d'un cabinet ni par l'expert-comptable déclaré (décision de l'éditeur du 09/12/2026) ; le grand livre reste en ajout seul.
7. L'« À faire » d'un établissement suivi en stock qui n'a validé aucune fiche de comptage depuis douze mois rappelle l'inventaire de fin d'exercice ; rien ne se bloque.
8. Cas de référence (module 19 de la maquette, famille `stock_avance`) : 10 articles achetés 25,00 € HT à 20 % (TVA déduite 5,00 €, 0,5000 € par unité) ; un manquant de 2 : 1,00 € ; le même manquant en « Démarque inconnue » : 0 ; les mêmes articles achetés en franchise : 0 ; 10 de plus à 25,00 € HT à 5,5 % (TVA de la ligne 1,38 €) : (10 × 0,5000 + 1,38) ÷ 20 = 0,3190 €, un manquant de 2 : 0,64 € ; si 4 des 10 premiers étaient vendus avant : (6 × 0,5000 + 1,38) ÷ 16 = 0,27375, arrondi à 0,2738 €, un manquant de 2 : 0,55 €.
9. Règles : `achats-et-stock.md` (fiches de comptage et de casse, à écrire avec le module 19 de la maquette), `charges-et-tva.md`.

**Ce sur quoi repose la décision**

- BOI-TVA-DED-60-30 (version du 26/08/2020, en vigueur), lu dans le texte le 09/12/2026 sur bofip.impots.gouv.fr (https://bofip.impots.gouv.fr/bofip/1660-PGP.html/identifiant=BOI-TVA-DED-60-30-20200826) : § 20 (reversement de la taxe initialement déduite, quelle que soit l'origine de la disparition), § 30 (destruction justifiée), § 40 (vol prouvé par une plainte), § 50 (démarque inconnue, cité ci-dessus).
- Ancien CGI, annexe II, art. 207, repris au CIBS par la recodification de la TVA : article à confirmer.
- Notice de la CA3 (3310-CA3-SD) : ligne 15 « TVA antérieurement déduite à reverser », numérotation à relire dans la notice de 2027.
- C. com. L. 123-12, alinéa 2 : inventaire au moins une fois tous les douze mois.

**Questions au professionnel**

- Le motif écrit d'une destruction suffit-il dans PILIQI, ou faut-il y joindre une pièce (procès-verbal, attestation d'un prestataire de destruction) ?
- La moyenne pondérée de la TVA réellement déduite, calculée comme le coût moyen pondéré, est-elle la bonne base, plutôt que la TVA du dernier lot acheté ?
- Quelle proportion de démarque inconnue l'administration admet-elle comme « habituellement constatée » ? PILIQI n'en fixe aucune et avertit seulement.
- Une société mixte qui revend des marchandises dans des ventes exonérées sans droit à déduction devrait-elle passer ses achats de marchandises, et donc ses manquants, par le prorata ? PILIQI ne le fait pas : il déduit et reverse la TVA entière d'une facture d'achat.
- La démarque inconnue ne vise que « les vols de faible importance dans les magasins » des « commerçants détaillants » (§ 50). PILIQI offre la case à tout établissement qui a coché « Revente d'articles », activité qui couvre aussi la vente entre professionnels : faut-il la réserver à l'établissement qui vend au comptoir (caisse ouverte, tickets émis dans l'exercice), ou demander au propriétaire de déclarer qu'il vend au détail ?
- Un bien fabriqué ou préparé par l'entreprise (un plat, un objet d'artisan) : le reversement « doit porter sur la TVA afférente à l'ensemble des services et des biens […] qui ont concouru à l'achat ou la fabrication du bien disparu », des méthodes forfaitaires étant admises (BOI-TVA-DED-60-30, § 110 et § 120, même version, lus le 09/12/2026). PILIQI ne reverse que la TVA déduite à l'achat du produit suivi en stock (0 pour un bien fabriqué sans achat suivi) : quelle méthode forfaitaire retenir pour les biens fabriqués, et faut-il la proposer dans la fiche de casse ?

**État.** Décision prise le 09/12/2026, corrigée le même jour (module 19 de la maquette). Maquette à mettre à jour. Réponse d'un professionnel : en attente.

## DP1 · Export et anonymisation des données d'un client

**Question.** Quand un client d'un établissement demande l'accès à ses données, leur portabilité ou leur effacement, qui répond, dans quel délai, et que peut-on effacer alors que les factures se gardent 10 ans ?

**Décision de Claude : la société répond, comme responsable du traitement ; PILIQI, son sous-traitant, lui donne l'export et l'anonymisation de la fiche, sans jamais toucher aux documents émis.** La demande se fait dans le mois.

**Pourquoi**

- La société choisit pourquoi et comment elle traite les données de ses clients ; PILIQI les traite pour elle, sur ses instructions, et l'aide à répondre aux demandes des personnes.
- La personne a droit d'accès à ses données, à la portabilité de ce qu'elle a fourni, et à leur effacement, sauf quand la loi oblige à les garder ou qu'elles servent à exercer ou à défendre un droit en justice.
- Les factures et les autres pièces comptables se gardent 10 ans : leurs mentions ne s'effacent pas.
- Une facture due ou un devis en cours justifient de garder la fiche jusqu'à leur fin.

**Ce que PILIQI fait**

1. La demande se note dans l'établissement du client, par le propriétaire ou un responsable, avec sa réception et son échéance un mois plus tard, de date à date (le dernier jour du mois quand la date n'existe pas : une demande reçue le 2027-01-31 a son échéance le 2027-02-28) ; l'« À faire » la montre à moins de huit jours de son échéance ; la société la fait, ou la refuse avec un motif.
2. Export : un ZIP (JSON et CSV) qui contient la fiche, ses contacts, les pièces jointes de la fiche et la liste des documents émis avec leurs PDF, de ce seul établissement ; gardé 7 jours, puis effacé.
3. Anonymisation, avec le mot de passe redemandé : refusée tant que le client a une facture due, un devis en cours ou un document en brouillon ; la fiche devient « Client anonymisé », ne se modifie plus et ne se choisit plus ; ses contacts et les fichiers des pièces jointes de sa fiche s'effacent ; les documents émis gardent leurs mentions, conservés comme documents légaux.
4. Un outil que la société branche par l'API ou les webhooks reçoit ses données sur son instruction, dans la portée qu'elle lui ouvre.
5. Une demande qui vise toute la société se répète dans chaque établissement où la personne est cliente ; une recherche dans toute la société, pour le propriétaire seul, est proposée à `isolation-et-lectures.md`.
6. Règles : `catalogue.md` (fiche anonymisée, à écrire avec le module 21 de la maquette), `caisse-et-clotures.md` (« Conservation et effacements »).

**Ce sur quoi repose la décision (à confirmer)**

- RGPD, art. 4.7 et 4.8 (responsable du traitement, sous-traitant), 28.3.a (instructions documentées) et 28.3.e (aide au responsable pour répondre aux demandes), 12.3 (un mois, prolongeable de deux mois), 15 (accès), 17 (effacement), 17.3.b (obligation légale) et 17.3.e (droits en justice), 20 (portabilité).
- C. com. L. 123-22 : documents comptables et pièces justificatives gardés 10 ans ; LPF L. 102 B.

**Questions au professionnel**

- L'anonymisation de la fiche, les documents émis restant intacts, répond-elle à une demande d'effacement ?
- Refuser l'anonymisation tant qu'une facture est due est-il justifié ?
- Le délai d'un mois se compte-t-il ainsi, de date à date ?

**État.** Décision prise le 09/12/2026 (module 21 de la maquette). Maquette à mettre à jour. Réponse d'un professionnel : en attente.

## DP2 · Durée de conservation des fiches clients

**Question.** Combien de temps une fiche client sans document se garde-t-elle, et PILIQI doit-il l'effacer lui-même ?

**Décision de Claude : PILIQI n'efface aucune fiche de lui-même ; une fiche sans aucun document depuis trois ans s'annonce dans l'« À faire », avec l'anonymisation proposée.** La société décide.

**Pourquoi**

- Les données ne se gardent pas plus longtemps que nécessaire.
- La CNIL retient, pour la gestion commerciale, trois ans à compter de la collecte ou du dernier contact pour un prospect, et trois ans après la fin de la relation pour un client, à des fins de prospection ; c'est un repère que la société adapte à son activité.
- Une fiche liée à un document émis se garde avec lui ; seule la société sait si la relation continue.
- Une purge automatique effacerait une fiche dont la société a encore besoin.

**Ce que PILIQI fait**

1. Une fiche client qui n'a aucun document (devis, facture, avoir, ticket à son nom) depuis trois ans, ou aucun depuis sa création il y a trois ans, s'affiche dans l'« À faire » du propriétaire et du responsable de son établissement, avec l'anonymisation proposée (DP1).
2. Rien ne s'efface sans le geste de la société.
3. La page « Conservation » de l'espace de la société montre les durées : opérations 10 ans, journal des accès 5 ans, données de vérification 5 ans après la fin de la relation (S161).
4. Règles : `catalogue.md`, `caisse-et-clotures.md`.

**Ce sur quoi repose la décision (à confirmer)**

- RGPD, art. 5.1.e (limitation de la conservation).
- CNIL, délibération n° 2021-131 du 23 septembre 2021, référentiel relatif aux traitements de données mis en œuvre aux fins de gestion des activités commerciales : repère non contraignant, lu par des résumés.

**Questions au professionnel**

- Une alerte, sans effacement, suffit-elle, la société restant responsable de ses durées ?
- Trois ans est-il le bon seuil pour un client sans document ?

**État.** Décision prise le 09/12/2026 (module 21 de la maquette). Maquette à mettre à jour. Réponse d'un professionnel : en attente.

## DP3 · Inscriptions jamais validées

**Question.** Une société qui s'inscrit sans jamais être validée (courrier jamais reçu, refus, abandon, inscription close par l'éditeur) : que garde PILIQI, et combien de temps ?

**Décision de Claude : à la clôture de l'inscription, PILIQI garde la ligne de la société close (SIREN, dates, motif de la clôture), sans aucune donnée de personne ; les données personnelles de ses comptes se gardent 5 ans après la clôture, puis s'effacent.**

**Pourquoi**

- Une inscription refusée ou abandonnée peut cacher une tentative de prendre le SIREN d'un autre : l'éditeur doit pouvoir répondre à une contestation ou à une plainte.
- Le délai de droit commun pour agir est de cinq ans.
- Au-delà, rien ne justifie de garder les données de personnes avec qui aucune relation n'a commencé.
- Le SIREN seul garde la preuve de la clôture ; pour un entrepreneur individuel, il se garde au titre de la défense des droits de l'éditeur, sans nom ni adresse.

**Ce que PILIQI fait**

1. Les pièces de la vérification s'effacent dès la décision et les demandes d'inscription non confirmées à leur terme, comme la liste fermée le dit déjà.
2. Cinq ans après la clôture de l'inscription, au calendrier du siège, jamais la veille, le planificateur efface les données personnelles de ses comptes (nom, e-mail, téléphone, identifiant) : une inscription close le 2027-03-01 les perd le 2032-03-01.
3. La ligne de la société close reste, avec son SIREN, ses dates et le motif de la clôture.
4. Règles : `societe-et-etablissements.md` (à écrire avec le module 21 de la maquette), `caisse-et-clotures.md` (liste fermée des effacements, à compléter).

**Ce sur quoi repose la décision (à confirmer)**

- C. civ. art. 2224 (prescription de cinq ans).
- RGPD, art. 5.1.e, 6.1.f (intérêt légitime) et 17.3.e (droits en justice).

**Questions au professionnel**

- Cinq ans sont-ils proportionnés pour une inscription abandonnée sans aucun soupçon ?
- Garder le SIREN d'un entrepreneur individuel, sans son nom, est-il admis ?

**État.** Décision prise le 09/12/2026 (module 21 de la maquette). Maquette à mettre à jour. Réponse d'un professionnel : en attente.

## PE1 · Paiement en ligne d'une facture

**Question.** Quand un client paie une facture en ligne, qui reçoit l'argent, au nom de qui PILIQI inscrit-il l'encaissement, quand la TVA devient-elle exigible, et que faire d'une contestation par la banque du client ?

**Décision de Claude, d'après les réponses de l'éditeur du 09/12/2026 : PILIQI est un prestataire technique qui n'entre jamais en possession des fonds ; il inscrit l'encaissement au nom de l'établissement, sans vendeur, dès que le prestataire le confirme ; la TVA exigible d'une prestation naît à cette confirmation ; une contestation se contre-passe.**

**Pourquoi**

- Recevoir des fonds pour le compte d'un tiers est un service de paiement réservé aux établissements agréés ; un prestataire technique qui n'entre jamais en possession des fonds en est exclu. L'argent va donc du client au compte de l'entreprise chez un prestataire agréé, jamais à l'éditeur (décision de l'éditeur du 02/11/2026).
- Un paiement par carte confirmé par le prestataire est un encaissement acquis, comme un paiement par carte au comptoir.
- Pour une prestation de services, la TVA est exigible à l'encaissement (S19).
- Une facture émise ne change jamais et rien n'est remboursé : une contestation annule l'encaissement, et la facture redevient due.

**Ce que PILIQI fait**

1. Le propriétaire ouvre le compte de l'établissement chez le prestataire, au nom de l'entreprise ; l'argent y arrive directement ; les frais du prestataire sont facturés par lui à l'entreprise, qui les enregistre comme une charge ; PILIQI ne retient rien sur l'encaissement.
2. Un lien de paiement se crée sur une facture émise, pour son reste dû, un seul ouvert à la fois ; un devis se transforme d'abord en facture.
3. À la notification signée du prestataire, PILIQI inscrit l'encaissement du mode « Paiement en ligne », au nom de l'établissement, sans vendeur, dans la caisse sécurisée, avec sa TVA exigible répartie comme tout encaissement (S19, S20), au jour de la confirmation au calendrier de l'établissement ; la clôture du jour le montre à part ; aucune caisse personnelle ne le compte.
4. Une notification rejouée ne fait rien de plus ; une notification dont la signature est fausse ne fait rien.
5. Une contestation : la contre-passation de l'encaissement et de sa TVA exigible, au jour de la contestation, sur la déclaration en cours ; la facture redevient due ; rien n'est remboursé.
6. Un client qui paie en ligne un reste dû déjà payé au comptoir : le surplus devient son crédit.
7. Règles : `paiements-et-avoirs.md`, `caisse-et-clotures.md`, `documents-de-vente.md`, `comptes-et-equipe.md` (à écrire avec le module 23 de la maquette), `tva-exigible-et-regimes.md`.

**Ce sur quoi repose la décision (à confirmer)**

- Directive (UE) 2015/2366 (DSP2), art. 3, j) : exclusion des prestataires de services techniques qui n'entrent à aucun moment en possession des fonds ; CMF L. 314-1 (services de paiement) et L. 521-1 et suivants (établissements de paiement) : transposition à confirmer.
- Ancien CGI art. 269, 2, c (exigibilité des prestations de services à l'encaissement), repris au CIBS ; BOI-TVA-BASE-20-20 (encaissement : espèces, virement à l'inscription au compte du fournisseur, chèque à sa remise) ; le paiement par carte n'y est pas traité dans ce qui a été lu.

**Questions au professionnel**

- La date de l'encaissement d'un paiement par carte en ligne est-elle celle de la confirmation du prestataire, ou celle où les fonds arrivent sur le compte de l'entreprise chez lui ?
- La contre-passation d'une contestation minore-t-elle la TVA de la période de la contestation ?
- PILIQI reste-t-il hors des services de paiement quand il crée les liens et reçoit les notifications ?

**État.** Décision prise le 09/12/2026 (module 23 de la maquette), sur les réponses de l'éditeur du même jour. Maquette à mettre à jour. Réponse d'un professionnel : en attente.

## AB1 · Les factures de l'éditeur

**Question.** Comment l'éditeur facture-t-il l'abonnement des sociétés : numérotation, mentions, TVA selon le territoire du client, retard de paiement, facture électronique, conservation ?

**Décision de Claude : l'éditeur émet chaque mois une facture par société, dans une série propre à la société, figée à l'émission et corrigée par un avoir, avec les mentions d'une facture entre professionnels ; la TVA suit le territoire du siège du client, selon la règle des territoires de l'éditeur ; la facture passe par la plateforme agréée de l'éditeur et se garde 10 ans.** Corrigée le 09/12/2026 après la revue : la TVA d'un client de Guadeloupe, de Martinique ou de La Réunion était fausse.

**Pourquoi**

- Une numérotation chronologique et continue peut se tenir en plusieurs séries distinctes « lorsque les conditions d'exercice de l'activité de l'assujetti le justifient », chacune chronologique et continue, sans que deux factures de la même année portent le même numéro, avec un préfixe distinct conseillé (BOI-TVA-DECLA-30-20-20-10, § 70 à § 90). La justification de PILIQI : une série unique dirait à chaque client, par l'écart de ses numéros d'un mois à l'autre, le nombre des autres clients de l'éditeur, que l'isolation des sociétés interdit de révéler. Le § 110 dit que des clients établis dans plusieurs États ne justifient pas, à eux seuls, une série par client : la justification de PILIQI est autre, mais elle n'est pas dans les exemples du § 100 ; d'où la question ci-dessous.
- Une facture entre professionnels porte les mentions du droit commercial et du droit fiscal, dont l'échéance, les pénalités de retard et l'indemnité forfaitaire de 40 € pour frais de recouvrement.
- TVA d'un service rendu à un professionnel, selon la règle de l'éditeur (`territoires-et-ventes-hors-de-france.md`, « Pour la TVA, les cinq territoires… ») : un service de la règle générale à un professionnel établi dans un autre des trois territoires de taxation (de la métropole vers la Guadeloupe, la Martinique ou La Réunion) est situé chez lui (CIBS, L. 211-92) et reste à la TVA française, au taux de son territoire (8,5 % : BOI-TVA-GEO-20-10, § 5 et § 10), due par l'établissement qui le vend (L. 215-4, L. 215-5), sans autoliquidation ; un professionnel établi en Guyane, à Mayotte, à Saint-Martin, à Saint-Barthélemy, à Saint-Pierre-et-Miquelon ou hors de l'Union reçoit un service situé hors du champ de la TVA française (L. 211-92), avec la mention « TVA non applicable, art. L. 211-92 du CIBS » ; un assujetti d'un autre pays de l'Union autoliquide la taxe de son pays, et la facture porte « Autoliquidation » et son numéro de TVA.
- L'éditeur, comme toute entreprise, émet ses factures entre assujettis établis en France par une plateforme agréée au plus tard le 1er septembre 2027.

**Ce que PILIQI fait**

1. Chaque société facturée a sa série, au préfixe tiré au hasard, qui ne dit rien de l'ordre ni du nombre des inscriptions ; les numéros s'y suivent sans trou, jamais redonnés.
2. Le premier jour du mois, au calendrier de Paris, pour le mois écoulé : une ligne par établissement, HT = prix mensuel HT × jours ouverts ÷ jours du mois, arrondi une fois au centime ; TVA de la ligne = HT × taux, arrondie une fois au centime ; TTC = HT + TVA. Le taux est celui du territoire du siège du client, figé sur la facture (`territoire_tva`), lu dans la liste datée des taux par territoire (S13) à la fin de la période : 20 % en métropole et en Corse ; 8,5 % en Guadeloupe, en Martinique et à La Réunion, sans mention ; aucune TVA, avec « TVA non applicable, art. L. 211-92 du CIBS », en Guyane, à Mayotte, à Saint-Martin, à Saint-Barthélemy, à Saint-Pierre-et-Miquelon et hors de l'Union ; aucune, avec « Autoliquidation », pour un assujetti d'un autre pays de l'Union. La base refuse une facture dont la mention ne suit pas son territoire.
3. Cas de référence (module 24 de la maquette) : 30,00 € HT pour un mois entier : métropole, TVA 6,00 €, TTC 36,00 € ; La Réunion, TVA 2,55 €, TTC 32,55 € ; Guyane, TTC 30,00 € et sa mention ; 17 jours d'un mois de 31 : 30,00 × 17 ÷ 31 = 16,451…, 16,45 € HT, TVA 3,29 € à 20 % et 1,40 € à 8,5 %.
4. Destinataire figé à l'émission (dénomination, SIREN, numéro de TVA, adresse du siège) ; mentions d'une facture entre professionnels, catégorie de l'opération (prestation de services), échéance au jour du prélèvement, taux des pénalités de retard (taux de la Banque centrale européenne majoré de 10 points), indemnité forfaitaire de 40 €, aucun escompte.
5. La facture émise ne change plus ; un avoir la corrige.
6. Dépôt sur la plateforme agréée de l'éditeur ; lisible par le propriétaire et l'administrateur de tous les établissements de la société ; gardée 10 ans, même après le départ de la société (S11), y compris d'une société résiliée ou révoquée, qui la lit en lecture seule.
7. Règles : `territoires-et-ventes-hors-de-france.md` (TVA selon le territoire du client), `societe-et-etablissements.md` (abonnement, à écrire avec le module 24 de la maquette), `facture-electronique.md`.

**Ce sur quoi repose la décision (à confirmer)**

- BOI-TVA-DECLA-30-20-20-10 (version du 18/10/2013, en vigueur), lu dans le texte le 09/12/2026 sur bofip.impots.gouv.fr (https://bofip.impots.gouv.fr/bofip/140-PGP.html/identifiant=BOI-TVA-DECLA-30-20-20-10-20131018) : § 70 (numéro unique, séquence chronologique et continue), § 80 (séries distinctes quand les conditions d'exercice de l'activité le justifient), § 90 (conditions), § 100 (exemples), § 110 (des clients dans plusieurs États ne justifient pas, en principe, une série par client).
- BOI-TVA-GEO-20-10 (version du 05/06/2019), lu dans le texte le 09/12/2026 (https://bofip.impots.gouv.fr/bofip/343-PGP.html/identifiant=BOI-TVA-GEO-20-10-20190605) : § 5 et § 10, taux normal de 8,5 % et taux réduit de 2,1 % en Guadeloupe, en Martinique et à La Réunion.
- CIBS, L. 211-92 (lieu d'un service rendu à un assujetti), L. 215-4 et L. 215-5 (redevable), L. 112-4 et L. 112-5 (territoires) : cités d'après la règle de l'éditeur (`territoires-et-ventes-hors-de-france.md`) ; le texte n'a pas pu être relu sur Légifrance ce jour.
- C. com. L. 441-9 (mentions), L. 441-10 (délais, pénalités de retard), D. 441-5 (indemnité de 40 €).
- Ordonnance n° 2021-1190 et loi de finances pour 2024 (calendrier de la facture électronique : réception par toutes les entreprises au 1er septembre 2026, émission par les petites et moyennes entreprises au 1er septembre 2027).
- C. com. L. 123-22 (10 ans).

**Questions au professionnel**

- Une série par société, justifiée par la confidentialité du nombre des clients de l'éditeur, est-elle admise au regard du § 80 et du § 110 de BOI-TVA-DECLA-30-20-20-10 ? Sinon, une série unique, au risque de révéler ce nombre ?
- L'éditeur établi en métropole qui facture un client de Guadeloupe, de Martinique ou de La Réunion à 8,5 % : la facture doit-elle porter une mention du territoire du preneur ?
- La facture d'un client de Saint-Martin, de Saint-Barthélemy ou de Saint-Pierre-et-Miquelon porte-t-elle exactement « TVA non applicable, art. L. 211-92 du CIBS » ?
- Un client dont le siège est hors de la métropole mais qui a un établissement en métropole qui seul utilise PILIQI : faut-il retenir l'établissement stable qui reçoit le service (règlement d'exécution (UE) n° 282/2011, art. 21 et 22) plutôt que le siège ? PILIQI retient le siège.

**État.** Décision prise le 09/12/2026, corrigée le même jour (module 24 de la maquette). Maquette à mettre à jour. Réponse d'un professionnel : en attente.

## AD1 · Accès de l'éditeur aux données d'un établissement

**Question.** Quand et comment l'éditeur peut-il lire les données d'un établissement, et combien de temps garde-t-il ses journaux techniques ?

**Décision de Claude : l'éditeur, sous-traitant de chaque société, ne lit les données d'un établissement que par une ouverture explicite, motivée, bornée à 24 heures, en lecture seule, inscrite à son journal et visible du propriétaire.** Ses journaux système, sans donnée personnelle, se gardent un an.

**Pourquoi**

- Le sous-traitant ne traite les données que sur instruction documentée du responsable du traitement, sauf obligation légale ; les personnes autorisées sont tenues à la confidentialité.
- La sécurité du traitement demande de limiter et de tracer les accès.
- Le propriétaire doit pouvoir vérifier qui a lu les données de son établissement.
- La CNIL recommande de garder les journaux techniques de six mois à un an.

**Ce que PILIQI fait**

1. Une ouverture naît de la demande du propriétaire (« Assistance de PILIQI »), d'un incident de sécurité ou d'une réquisition de l'autorité ; elle a son motif écrit, son opérateur, et se ferme au plus tard 24 heures après son ouverture.
2. Pendant l'ouverture, l'opérateur qui l'a ouverte lit l'établissement en lecture seule ; chaque page lue s'inscrit à `journal_editeur` ; hors d'une ouverture en cours, rien ne se lit.
3. Le propriétaire voit chaque ouverture, en cours ou passée, et la ferme lui-même.
4. Les lectures de l'éditeur hors d'un établissement (sociétés, établissements, comptes, abonnements, statistiques agrégées sans nom) sont limitées aux champs nécessaires, jamais un secret.
5. Les journaux système (vérification de la nuit, caisse, planificateur, files) ne contiennent aucune donnée personnelle et s'effacent un an après leur écriture.
6. Règles : `isolation-et-lectures.md` (lectures de l'éditeur, à écrire avec le module 25 de la maquette), `comptes-et-equipe.md`, `caisse-et-clotures.md`.

**Ce sur quoi repose la décision (à confirmer)**

- RGPD, art. 28.3.a (instructions documentées, sauf obligation légale), 28.3.b (confidentialité), 29 et 32 (sécurité, traçabilité).
- CNIL, recommandation relative à la journalisation (délibération n° 2021-122 du 14 octobre 2021) : numéro et date à confirmer.
- CPP art. 60-1 et 77-1-1 (réquisitions).

**Questions au professionnel**

- Une réquisition qui interdit d'informer la société oblige-t-elle à cacher l'ouverture au propriétaire ? PILIQI la montre toujours aujourd'hui.
- Un an est-il la bonne durée pour les journaux système ?

**État.** Décision prise le 09/12/2026 (module 25 de la maquette). Maquette à mettre à jour. Réponse d'un professionnel : en attente.

## CS1 · La comptabilité de la société, ses écritures et son FEC

**Question.** Que tient PILIQI de la comptabilité de la société, qui produit le fichier des écritures comptables (FEC) que la société remet à l'administration, quelles écritures il contient, à quelles dates et sous quels numéros, avec quels comptes, et quels comptes portent la TVA d'une prestation encore impayée ?

**Décisions de l'éditeur du 09/12/2026 (`comptabilite.md`)** : PILIQI tient toute la comptabilité générale de chaque société, y compris d'une société sans cabinet lié : plan de comptes, journaux, écritures générées et saisies, pièces, lettrage, rapprochement bancaire, grand livre, balance, immobilisations et amortissements, charges et produits constatés d'avance, provisions, stocks de clôture, TVA, clôture et réouverture, comptes annuels et liasse, FEC conforme et son contrôle, piste d'audit, conservation. Le propriétaire choisit, depuis l'espace de sa société, la tenue de chaque exercice : « Tenue dans PILIQI », par défaut ; « Tenue par mon cabinet », seulement quand le lien ouvre au cabinet tous les établissements, présents et futurs, les cases des factures, des paiements, des avoirs, des clôtures de caisse, des factures d'achat, des avoirs fournisseur et des charges, et la banque en lecture seule : le dossier bâtit ses écritures à partir des seules pièces que le lien lui ouvre, la société ne saisit ni ne clôture rien de cet exercice, et son FEC est celui que le cabinet lui remet, copié dans la société à la remise ; si le lien prend fin avant la clôture, ou si le propriétaire retire l'un de ces accès après une confirmation qui le dit, la société reprend tout l'exercice dans PILIQI ; « Tenue hors de PILIQI par mon expert-comptable » : PILIQI ne produit aucun FEC de cet exercice et exporte ses écritures de gestion au format du FEC, sans le nom légal. Au rattachement d'un expert-comptable déclaré à son cabinet, son travail dans la société se copie dans le dossier du client (`cabinets.md`, `isolation-et-lectures.md`).

**Décision de Claude, qui en découle : un exercice a un seul producteur de FEC, et chaque écriture un seul endroit.** Tenue « PILIQI » : l'export de l'exercice est le FEC de la société, avec son nom légal, ses à-nouveaux, ses écritures générées, saisies et d'inventaire. Tenue par le cabinet : le FEC est celui du dossier, bâti depuis les pièces, remis à la société à la dernière étape de la clôture du dossier. Exercice repris : la société tient l'exercice entier, et son FEC le couvre en un seul fichier. Tenue hors de PILIQI : l'export des écritures de gestion, qui ne prend pas le nom légal. Écrite le 09/12/2026, réécrite le même jour après les décisions de l'éditeur et le second contrôle.

**Pourquoi**

- Le FEC contient toutes les écritures de l'exercice, y compris les à-nouveaux et les écritures d'inventaire (BOI-CF-IOR-60-40-20, § 50) : quand PILIQI tient toute la comptabilité, son export de l'exercice est ce fichier ; quand il n'en tient qu'une part, il ne l'est pas, et il ne prend pas son nom (§ 30, § 370).
- Une écriture n'existe qu'à un endroit : si le dossier du cabinet et la société tenaient chacun les écritures d'un même exercice, deux FEC différents existeraient pour la même société.
- L'administration admet des écritures venues d'une application métier dont le détail reste dans cette application (§ 65) ; aucune écriture de centralisation (§ 60).
- La date de l'écriture est celle de l'événement, et quand la saisie est en retard sur lui, la date de comptabilisation reste celle de l'événement (§ 120) ; la date de validation est celle où l'écriture devient intangible (§ 250). Le PCG impose la clôture des périodes : une opération qui se rattache à une période close s'inscrit au premier jour de la première période non close, avec la mention de sa date de survenance (règlement ANC n° 2014-03, art. 1031-4) ; une écriture validée ne se modifie plus (art. 1031-3).
- La numérotation est chronologique, sans rupture ni inversion, l'exemple du § 40 rangeant les numéros dans l'ordre des dates (« les écritures n° 1 à 18 correspondent au 1er janvier, les écritures n° 19 à 35 au 2 janvier »), par fichier ou par journal ; le choix se dit dans le descriptif (§ 40, § 100).
- Le fichier s'accompagne obligatoirement d'une description conforme au XI de l'article A. 47 A-1 (§ 30, § 390).
- Une entreprise qui regroupe plusieurs établissements ajoute une 19e colonne, le code de l'établissement ; l'exemple du BOFiP la nomme « Code Etbt » (§ 410).
- Le PCG permet de subdiviser tout compte de deux chiffres et plus en tant que de besoin (art. 1131-1) et d'ouvrir un compte de même intitulé suivi d'un zéro (art. 1131-2) ; dans la classe 4, la terminaison 8 est réservée aux produits à recevoir et charges à payer (art. 1131-3, II), et la terminaison 9 marque un compte de sens contraire (art. 1131-4, II) : la TVA d'une prestation en attente d'encaissement va donc dans `44585`, et non dans `44588`.
- Une reprise laisse PILIQI logiciel de la société pour tout l'exercice : les écritures générées de l'exercice se calculent depuis ses documents, du premier au dernier jour ; le § 400 (deux fichiers au changement de logiciel en cours d'exercice) ne s'applique donc pas, et aucun à-nouveau de reprise ne naît.
- Les écritures d'inventaire sont celles du PCG 2026 : factures non parvenues (`408`, `44586`) et à établir (`418`, `44587`), avoirs à recevoir (`4098`) et à établir (`4198`) (PCG 2026, page 139), charges et produits constatés d'avance (`486`, `487`), charges à payer (`4282`, `4284`, `4286`, `4382`, `4386`, `44811`, `44812`, `1688`, et `4681`, subdivision de PILIQI de `468`) et produits à recevoir (`2768`, `439`, `4482`, et `4672`, subdivision de PILIQI de `467`) (pages 134 à 141), provisions (`15…`, `6815`, `7815`), dépréciations (`39…`, `491…`, `6817`, `7817`), variation des stocks par compte (`31`/`6031`, `32`/`6032`, `33`/`7133`, `34`/`7134`, `35`/`7135`, `37`/`6037`, pages 137, 138, 143 et 147), impôt sur les bénéfices (`695`, `444`) ; `4287`, `4387`, `4486`, `4487` et `4687`, absents du PCG 2026, ne servent pas ; celles de rattachement s'extournent au premier jour de l'exercice suivant, les provisions, dépréciations et stocks se reprennent ou varient.

**Ce que PILIQI fait**

1. Tenue de l'exercice (`exercices_comptables`) : choisie par le propriétaire seul. « Tenue par mon cabinet » refusée par la base sans tous les accès exigés (`exercices_comptables_cabinet_lie_avec_les_acces_exiges`) ; tant qu'un exercice ouvert est tenu par le cabinet, trois déclencheurs refusent le retrait d'un de ces accès sans la reprise dans la même transaction. Le dossier ne lit jamais les écritures de la société ; à la sixième étape de sa clôture, il remet son FEC, copié dans la société (`documents_remis`, nature `fec`, un par exercice), que le propriétaire ou l'expert-comptable déclaré télécharge. Reprise (fin du lien avant la remise, ou retrait confirmé d'un accès) : l'exercice repasse en tenue « PILIQI » (`reprise_le`, `reprise_motif`) ; ses écritures générées sont celles d'une société toujours tenue dans PILIQI, numéros compris ; la société saisit ce que le cabinet avait fait d'autre (opérations diverses, immobilisations, inventaire) ; ses à-nouveaux viennent de la clôture précédente, ou du FEC remis de l'exercice précédent. « Tenue hors de PILIQI » : PILIQI exporte les écritures de gestion.
2. Écritures générées : une par document émis ou validé et par événement (encaissement, contre-passation, utilisation d'un crédit, affectation bancaire, visa de détaxe, déclaration de TVA notée ou déposée), calculées depuis les montants enregistrés, sans recalcul ni centralisation, jamais gardées (D20 de la maquette). Écritures enregistrées : saisies, d'inventaire (chacune née d'un travail validé de `travaux_inventaire_societe`, ou saisie au journal `IN`), à-nouveaux (`ecritures_societe`), en brouillard puis validées, jamais modifiées ensuite. Le propriétaire et l'expert-comptable déclaré saisissent, valident et clôturent (proposition soumise à l'éditeur, QE15 du plan de la maquette) et produisent le FEC (`comptabilite.md`). Aucune écriture saisie ou d'inventaire ne mouvemente un compte de TVA de `4452` à `4458`, sauf `44586` et `44587` dans une écriture d'inventaire, extournée à l'ouverture : la TVA déclarée ne naît que des documents, des charges et des déclarations de TVA, et une erreur de TVA se corrige par eux (un avoir, la correction d'une charge, la CA3 suivante).
3. Journaux : par établissement, `VT`, `AC` et la caisse de chaque mode (`CA-ESP`, `CA-CB`, `CA-CHQ`, `CA-VIR`, `CA-TR`, `CA-DG`, `CA-EL`), suffixés du code de l'établissement ; pour la société, `CH` (charges), `BQ01`… (un par compte bancaire, PCG art. 1215-51), `TV` (TVA), `OD`, `IN`, `AN`.
4. Dates : `EcritureDate` est la date de l'événement ; `ValidDate` la date de son inscription (document émis ou validé, événement enregistré), ou de la validation d'une écriture enregistrée. Chaque mois est figé d'office à la fin du mois suivant, au calendrier du siège. Un événement inscrit après le figement de son mois est daté du premier jour de la première période non figée, et son libellé dit « survenu le … » (sa `PieceDate` garde la date de l'événement). Une écriture saisie n'est jamais datée d'une période figée. Une écriture d'inventaire est datée du dernier jour de l'exercice tant qu'il n'est pas clos, même si ce mois est figé ; son extourne, au journal `IN` de l'exercice suivant, et les à-nouveaux sont datés du premier jour de celui-ci ; un reclassement de l'exercice après le figement de son mois passe par une écriture d'inventaire.
5. Numéros : par journal et par exercice, dans l'ordre de `EcritureDate`, puis de `ValidDate`, puis de l'id. Les écritures générées d'un mois reçoivent leurs numéros définitifs quand il se fige ; avant, ils sont provisoires, et l'export le dit. Une écriture enregistrée prend le suivant de son journal à sa validation, qui refuse une date antérieure à la dernière écriture validée de ce journal. Aucun numéro d'un mois figé ne change, puisqu'aucune écriture n'y entre plus : un achat daté du 02/03 et inscrit le 10/03 prend sa place avant un achat du 05/03 inscrit le 06/03, sans inversion. Les à-nouveaux portent les premiers numéros de l'exercice. Un exercice dont toutes les périodes sont figées s'exporte identique octet pour octet, à toute date.
6. Comptes (règlement ANC n° 2014-03, version consolidée au 1er janvier 2026 publiée par l'ANC) : la TVA collectée par territoire et par taux, dans des subdivisions de `44571` (`445711` métropole, `4457111` 20 %…, `445712` Corse, `445713` Guadeloupe, Martinique et La Réunion) ; la TVA d'une prestation dont l'exigibilité suit l'encaissement dans `44585` « TVA collectée en attente d'encaissement », mêmes territoires et taux : la facture, la facture ou le reçu d'acompte et l'avoir y portent leur TVA, et chaque événement de la répartition des encaissements (`tva-exigible-et-regimes.md`) en vire vers `44571…`, ou en ramène, exactement la TVA exigible qu'il garde ; la facture finale d'une prestation déduit l'acompte en `4191` débit et `44585…` débit ; `44585…` se solde quand les encaissements soldent la facture, et après l'avoir d'une prestation impayée ; la TVA déductible en `44566` et `44562` ; la TVA due autoliquidée en `4452` (acquisitions intracommunautaires) ou `44573` (autres, dont l'importation, à la date de sa déclaration en douane) ; les droits de douane d'une importation en `607` contre `447`, les frais d'approche rattachés à un achat de marchandises en `608`, la TVA d'un autre État membre facturée à tort en `4673` jusqu'à sa régularisation, l'écart de change au règlement d'un achat en devise en `656` ou `756` (PCG 2026, pages 140, 142, 145 et 148) ; l'avoir d'un fournisseur sur une charge : `401` débit, la charge et `44566` crédit, la TVA déductible réduite dans la proportion de la charge ; le ticket transformé en facture : avoir d'annulation, facture et imputation `411` du client comptoir contre `411` du client ; la TVA antérieurement déduite à reverser en `44574` ; la TGCA de Saint-Martin en `44582` puis `44572`, l'état arrondi à l'euro payé avec son écart d'au plus 0,50 € en `658` ou `758` ; le visa de détaxe noté : `44571…` débit, `411` du client comptoir crédit, la base restant en `707`, et le remboursement au voyageur : `411` débit, compte du mode crédit ; la liquidation de chaque CA3 lit ses montants de la TVA de la période, jamais les soldes : chaque `44571…`, `44574`, `4452` et `44573` débit, `44562` et `44566` crédit, `44567` crédit du crédit reporté, `44551` crédit ou `44567` débit, écart d'arrondi en `658` ou `758` borné à 0,50 € par ligne arrondie de la CA3 plus l'excédent de la taxe portée à la base × le taux ; une CA3 notée au-delà de la borne ne génère aucune écriture et bloque la clôture ; le régime simplifié agricole : acomptes en `44581`, déclaration annuelle (CA12A) notée comme la CA3 sur l'année, `44581` crédit des acomptes imputés ; la dernière CA12 (2026) ou CA12E notée : la même écriture, générée depuis sa note, au journal `TV` de l'exercice de son dépôt ; le relevé de la marge globale : `707` débit, `44571…` crédit ; le prix d'une immobilisation cédée, sur sa ligne de facture marquée « Cession d'un bien d'investissement de la société » (`lignes_facture.cession_immobilisation`), en `757`, sa valeur nette comptable en `657` (art. 1214-46), comme celle d'une immobilisation mise au rebut, sa créance en `411`, où se lettrent ses encaissements, puis reclassée en `462` à la clôture pour ce qui reste dû ; une créance douteuse reclassée en `416` à la clôture, extournée à l'ouverture, les encaissements générés créditant toujours `411` ; caisse en `530` ; remises en `5112`, `5115` à `5118` ; un compte auxiliaire par client, par fournisseur, par vendeur ou déposant du livre de police, avec `CompAuxLib`, le nom figé sur le document, jamais celui de la fiche. Chaque compte qui n'est pas du PCG est une subdivision écrite de PILIQI, avec son parent ; aucune subdivision de la classe 4 ne finit par 8 ni par 9.
7. L'export : les 18 colonnes de l'article A. 47 A-1, et une 19e, `CodeEtbt`, pour une société de plusieurs établissements ; noms des champs en première ligne ; séparateur tabulation ; dates `AAAAMMJJ` ; montants à la virgule, `Debit` et `Credit` toujours remplis, `0,00` du côté non mouvementé (§ 210) ; tout autre champ sans valeur reste vide, jamais `0` (§ 70). Tenue « PILIQI » : nom `<SIREN>FEC<AAAAMMJJ>.txt`, la date étant celle de la clôture (§ 30, § 370) ; à-nouveaux en tête, puis écritures générées, saisies et d'inventaire ; sans écriture de centralisation ni écriture de solde des comptes de gestion. Autres tenues : `<SIREN>-ecritures-PILIQI-<AAAAMMJJ>-<AAAAMMJJ>.txt`, les écritures de gestion seules, ni à-nouveaux ni inventaire. Dans les deux cas, un descriptif en PDF dans le même ZIP : journaux, numérotation par journal dans l'ordre des dates (définitive au figement du mois pour les écritures générées, à la validation pour les écritures enregistrées), sens de `EcritureDate` et de `ValidDate` et règle de la période figée, liste des subdivisions de PILIQI, forme des comptes auxiliaires, codes d'établissement, et, pour une autre tenue, l'absence d'à-nouveaux et d'inventaire.
8. Contrôle avant tout téléchargement, par le même code que le FEC du dossier du cabinet : colonnes, dates, équilibre de chaque écriture, suite des numéros de chaque journal, à-nouveaux en tête, totaux égaux à la balance ; un fichier qui échoue ne se télécharge pas ; chaque export au journal d'audit de la société ; le FEC définitif s'archive à la clôture avec son empreinte (`fec_societe`).
9. Clôture : les six étapes du dossier du cabinet (AM-7), bloquées par un brouillard, une période non figée, un journal déséquilibré, un numéro sauté, `4711` non soldé, une opération bancaire non affectée, une CA3 notée au-delà de sa borne, une ligne de cession émise sans sortie d'immobilisation, un exercice sans à-nouveaux validés dont l'exercice précédent n'a pas été clos dans PILIQI (sauf le premier exercice d'une société déclarée sans comptabilité antérieure), un compte de stock qui a un solde sans ligne de stock validée, un établissement qui a suivi un stock sans ligne `37` validée ; l'inventaire par `travaux_inventaire_societe` (le montant d'une facture non parvenue ou d'une charge constatée d'avance au compte de charge étant le hors-taxe plus la TVA non déductible, `44586` ne portant que la TVA déductible) ; l'exercice clos ne se rouvre jamais ; les à-nouveaux du suivant s'écrivent dans `AN`, puis les extournes au journal `IN`, tant que l'exercice suivant est tenu dans PILIQI ; les comptes annuels et la liasse se produisent et se figent (`etats_annuels_societe`).
10. Les écritures générées se recalculent depuis des documents gardés dix ans, sans purge.
11. Règles : `comptabilite.md` (tenues, reprise, FEC remis, export réservé au propriétaire et à l'expert-comptable déclaré), `cabinets.md` (le cabinet lié produit ses écritures et son FEC dans son dossier ; copie au rattachement), `tva-exigible-et-regimes.md`, `charges-et-tva.md`.

**Ce sur quoi repose la décision (à confirmer)**

- BOI-CF-IOR-60-40-20 (version du 07/06/2017, en vigueur), lu dans le texte le 09/12/2026 sur bofip.impots.gouv.fr (https://bofip.impots.gouv.fr/bofip/9028-PGP.html/identifiant=BOI-CF-IOR-60-40-20-20170607) : § 30 (fichier nommé selon le IX de l'article A. 47 A-1, accompagné obligatoirement de sa description), § 40 (numérotation chronologique sans rupture ni inversion), § 50 (à-nouveaux et écritures d'inventaire), § 60 (pas d'écriture de centralisation), § 65 (écritures agrégées d'une application métier), § 70 (champ vide plutôt que zéro), § 100 (numérotation par fichier ou par journal, dite dans le descriptif), § 120 (date de l'événement quand la saisie est en retard), § 210 (`Debit` et `Credit` toujours numériques), § 250 (« La date de validation de l'écriture comptable correspond à la date à laquelle l'enregistrement de l'écriture comptable en mode brouillard est transformé en écriture définitive par l'attribution d'un identifiant unique »), § 370 (exemple de nom), § 390 (descriptif), § 400 (deux fichiers au changement de logiciel), § 410 (19e colonne, « Code Etbt »).
- Plan comptable général : règlement ANC n° 2014-03, version consolidée au 1er janvier 2026 publiée par l'ANC, lu dans le texte le 09/12/2026 (https://www.anc.gouv.fr/files/anc/files/1_Normes_fran%C3%A7aises/Plans%20comptables/2026/PCG--1er-janvier-2026.pdf) : art. 1031-3, 1031-4, 1032-1, 1131-1 à 1131-4, 1214-46, 1215-51, 1215-53, 1215-58, et la liste des comptes (15, 37, 39, 408, 416, 418, 444, 4452, 4455, 4456, 4457, 4458, 462, 467, 471, 486, 487, 491, 511, 512, 53, 58, 6037, 607, 609, 657, 6811, 6815, 6817, 695, 757, 7815, 7817, 28).
- LPF, art. L. 47 A, I, et art. A. 47 A-1 (structure, nom du fichier, séparateurs) : le texte en vigueur n'a pas pu être lu sur Légifrance ce jour ; `cahier/1` § 17 en reprend le format, et le BOFiP ci-dessus le commente.
- C. com. L. 123-22 (dix ans), R. 123-173 (livre-journal, grand livre), relus par le BOFiP et des résumés.

**Questions au professionnel**

- Un expert-comptable qui reçoit l'export des écritures de gestion de PILIQI l'importe-t-il tel quel, avec la 19e colonne et les codes des journaux par établissement ?
- La date de l'écriture d'un événement inscrit après le figement de son mois (premier jour de la première période non figée, avec « survenu le … ») convient-elle au contrôle du FEC, ou l'administration préfère-t-elle la date de l'événement dans une période déjà close ?
- Des numéros provisoires pour les écritures générées d'un mois encore ouvert, définitifs dans l'ordre des dates quand ce mois se fige, conviennent-ils au § 40, ou faut-il un numéro définitif dès l'inscription, au risque d'une inversion des dates (un achat inscrit après un autre plus récent) ?
- `ValidDate` d'une écriture générée : le jour de l'inscription de son document ou de son événement, qui ne change plus dès ce jour, ou le jour du figement du mois, qui lui donne son numéro définitif (§ 250 : la validation est l'attribution d'un identifiant unique) ? PILIQI retient le jour de l'inscription.
- Le figement d'office d'un mois à la fin du mois suivant est-il assez long pour une petite entreprise, ou faut-il le laisser au choix de la société ?
- Interdire aux écritures saisies et d'inventaire les comptes de TVA de `4452` à `4458` (sauf `44586` et `44587` en inventaire) est-il admissible, une erreur de TVA ne se corrigeant alors que par un document, la correction d'une charge ou la CA3 ?
- La créance d'une cession d'immobilisation suivie en `411`, au compte du client, pendant l'exercice, puis reclassée en `462` à la clôture pour ce qui reste dû, est-elle admise, plutôt que `462` dès la facture (PCG, art. 1214-46) ?
- La valeur nette comptable d'une immobilisation mise au rebut, sans cession, en `657` « Valeurs comptables des immobilisations incorporelles et corporelles cédées » (usage courant), ou dans un autre compte du PCG du 1er janvier 2026, et lequel ?
- Le visa de détaxe : la TVA du ticket retirée de `44571…` au visa et portée en dette envers le voyageur au `411` du client comptoir, jusqu'à son remboursement, convient-elle, ou faut-il un compte de tiers propre (`4671`) ?
- La dernière CA12 (2026) ou CA12E, déposée dans l'exercice suivant : une écriture générée depuis sa note, au journal `TV` de l'exercice de son dépôt, plutôt qu'une écriture saisie permise par une exception au contrôle des comptes de TVA ; PILIQI retient l'écriture générée.
- Une CA3 notée dont l'écart avec la TVA de la période dépasse la borne d'arrondi : aucune écriture, une alerte et la clôture bloquée jusqu'à une CA3 rectificative notée, ou une écriture de l'écart en `658` ou `758` ?
- Une créance douteuse reclassée en `416` à la clôture et extournée à l'ouverture, chaque exercice, parce que les encaissements de PILIQI créditent toujours `411` : est-ce admis, plutôt qu'un `416` tenu toute l'année ?
- Le stock de clôture : la valeur de « Stock à une date » au coût moyen pondéré au dernier jour de l'exercice, figée par établissement, suffit-elle, avec le comptage annuel (ST1), à justifier l'inventaire (C. com. L. 123-12) ?
- P1 (troisième contrôle) : la question de la créance douteuse ci-dessus vaut aussi pour `cahier/1` (EF-M10), aligné sur le plan (« Oui » pour l'extourne du reclassement) jusqu'à la réponse. Proposition : l'extourne, pour que les encaissements générés créditent toujours `411`.
- P2 : les charges à payer de congés payés (`4282`, `4382`, `44811`) s'extournent-elles au premier jour de l'exercice suivant, puis se dotent à nouveau à la clôture, ou s'ajustent-elles de la seule différence (`cahier/1` : « Oui, ou ajustement ») ? Proposition : l'extourne, comme toute charge à payer, la nouvelle dotation se faisant à la clôture suivante.
- P3 : la cession d'un bien mobilier d'investissement qui n'a pas ouvert droit à déduction est exonérée de TVA (BOI-TVA-SECT-90-20-10 ; référence du CIBS à relire avant le lot) ; la contrainte `lignes_facture_cession_d_une_immobilisation` (`regime_tva` normal) doit-elle admettre une ligne exonérée avec son motif, par exemple la cession d'un véhicule de tourisme ? Proposition : oui, une ligne « Cession d'un bien d'investissement de la société » exonérée avec le motif de son exonération, son hors-taxe toujours en `757`.
- P4 : un premier exercice de 18 mois : le PCG (art. 1021-3, page 129) exige un contrôle des données d'inventaire au moins une fois tous les douze mois ; PILIQI doit-il demander un état du stock à douze mois ? Proposition : oui, un rappel dans l'« À faire » au douzième mois, avec « Stock à une date » à ce jour, sans écriture.
- P5 : la TVA d'une facture non parvenue d'une société au prorata : `44586` ne porte-t-il que la part déductible, le reste allant au compte de charge ? Proposition : oui (appliqué : `travaux_inventaire_societe.montant_tva`, cas 20 bis du module 11 de la maquette).
- P6 : la question de la CA3 notée au-delà de la borne, ci-dessus, est maintenue.
- Une facture non parvenue d'une immobilisation reçue avant la clôture (`2…` débit, `4084` « Fournisseurs d'immobilisations », PCG 2026, page 138) : faut-il l'écrire, alors que le registre des immobilisations de PILIQI n'aurait pas sa dotation de l'exercice ? Proposition : aujourd'hui hors de PILIQI (la liste fermée la refuse) ; ensuite, l'immobilisation inscrite au registre dès sa mise en service, sur le bon de livraison, et sa facture rattachée à son arrivée.
- Une dette d'un achat en devise encore due à la clôture : faut-il la convertir au cours de clôture, l'écart en `476` « Différence de conversion - Actif » ou `477` « Différences de conversion - Passif » (pages 140 et 141), et une perte latente en provision `1515` « Provisions pour pertes de change » (page 134) ? Proposition : PILIQI liste ces dettes dans l'« À faire » de la clôture et le compte qui tient la comptabilité saisit l'écriture d'inventaire ; d'ici la réponse, aucun écart de conversion n'est écrit d'office.
- Les droits de douane d'une importation, recopiés de la déclaration, en `607` débit et `447` crédit à la date de la déclaration (coût d'acquisition, PCG 2026, page 21), quand le transitaire les paie pour la société et les refacture en débours : faut-il solder `447` par sa facture, plutôt que de compter ces droits comme frais d'approche ? Proposition : oui, la facture du transitaire porte les droits en débours, imputés sur `447`, et seuls ses frais propres vont en `608`.
- La TVA d'un autre État membre facturée à tort sur une acquisition, en `4673` « TVA étrangère à régulariser » (subdivision de PILIQI de `467`) jusqu'à sa régularisation, et, régularisée « autrement » sans remboursement, en `658` : est-ce admis ? Proposition : oui.
- Les subdivisions de PILIQI `4672` « Produits à recevoir divers », `4673` « TVA étrangère à régulariser » et `4681` « Charges à payer diverses », écrites avec leur parent, conviennent-elles ?
- Une facture à établir pour une livraison de biens faite avant la clôture : sa TVA, en `44587`, n'entre pas dans la CA3, qui ne lit que les documents ; la TVA d'une livraison étant exigible à la livraison, faut-il l'y porter, ou l'obligation d'émettre la facture dès la livraison suffit-elle à l'éviter ?

**État.** Décisions de l'éditeur du 09/12/2026 ; décision de Claude prise le 09/12/2026 et réécrite le même jour (module 11 de la maquette, seconde partie), puis complétée après le troisième contrôle du plan comptable (comptes du PCG 2026, avoirs à recevoir et à établir, stocks par compte, TVA non déductible des travaux d'inventaire, achats hors de France, points P1 à P6). Maquette à mettre à jour. Réponse d'un professionnel : en attente.

## Tableau récapitulatif

Chaque ligne est une entrée de ce fichier. « Réponse en attente » veut dire qu'aucun professionnel n'a encore répondu ; la décision s'applique déjà.

| Code | Sujet | Décision | Règles | État |
|---|---|---|---|---|
| LP1 | Le cabinet et le livre de police | Pas d'alerte à chaque rachat ni de confirmation par le cabinet : le rachat est une pièce du journal des achats, traitée dans « Suivi des pièces » | `achats-et-stock.md`, `cabinets.md` | Décision prise ; maquette à mettre à jour ; réponse en attente |
| LP2 | Le produit né du livre de police | Chaque objet racheté devient un produit en stock 1, né d'une facture d'achat créée par le livre ; lot d'un professionnel inscrit en une ou plusieurs fois | `achats-et-stock.md`, `prix-et-tva.md` | Décision prise et appliquée dans la maquette (version 30) ; réponse en attente |
| LP3 | La copie de la pièce d'identité du vendeur | Aucune copie ni photo de la pièce, aucun complément après coup (voir S21) | `achats-et-stock.md` | Décision prise ; maquette à mettre à jour ; réponse en attente |
| S10 | TVA sur la marge des biens d'occasion | Marge objet par objet, taux du bien neuf, TVA arrondie une fois et enregistrée, aucune TVA sur le document du client ; colonnes de la ligne sur la marge dans le PDF | `prix-et-tva.md`, `achats-et-stock.md`, `documents-de-vente.md` | Décision prise, complétée le 08/12/2026 ; maquette à mettre à jour ; réponse en attente |
| S11 | Départ d'un cabinet ou d'une société | Export complet sous 30 jours, puis conservation en lecture seule ou effacement au choix du client ; PILIQI ne garde que ses pièces | `outillage.md`, `caisse-et-clotures.md` | Décision prise ; réponse en attente |
| S12 | Le JET d'un établissement et le cabinet | L'événement 130 s'inscrit au journal des événements à l'ouverture et au retrait des pièces d'un établissement à un cabinet ou à un expert-comptable déclaré | `cabinets.md`, `isolation-et-lectures.md` | Décision prise ; réponse en attente |
| S13 | Taux de TVA par territoire | Liste datée par territoire, mise à jour à la date d'effet de chaque loi ; taux le plus bas en cas de cumul ; 0 % avec son fondement ; case « Livraison ou exécution en Corse » | `prix-et-tva.md` | Décision prise, complétée le 08/12/2026 ; maquette à mettre à jour ; réponse en attente |
| S14 | Les articles du CIBS dans les mentions | Le CIBS dans les mentions de toute facture émise dès le 01/01/2027, avec l'alinéa de chaque exonération ; le CGI n'est qu'une tolérance jusqu'au 30/06/2028 ; L. 211-7 seul dans les cinq territoires sans TVA ; livraison vers un autre territoire français : L. 112-5 et L. 213-14 | `documents-de-vente.md`, `outillage.md`, `societe-et-etablissements.md`, `territoires-et-ventes-hors-de-france.md` | Décision prise, complétée le 08/12/2026 ; maquette à mettre à jour ; réponse en attente |
| S15 | Fin du régime simplifié et exercice décalé | Aucune CA12 dans PILIQI ; un message de quatre dates pour l'exercice décalé de 2027 ; crédit de départ de la dernière CA12E | `tva-exigible-et-regimes.md`, `charges-et-tva.md`, `societe-et-etablissements.md` | Décision prise, complétée le 08/12/2026 ; réponse en attente |
| S16 | Rythme de la CA3, seuils, arrondi | Rythme choisi sans valeur par défaut, passage d'office au mensuel signalé sans blocage, arrondi à l'euro sur la CA3 seulement, taxe de chaque ligne au plus haut de la taxe enregistrée et de la base × le taux ; débours hors de la CA3 | `tva-exigible-et-regimes.md`, `charges-et-tva.md`, `societe-et-etablissements.md` | Décision prise, complétée le 08/12/2026 ; réponse en attente |
| S17 | Caisse sécurisée et attestation | Une attestation de l'éditeur par établissement ; « caisse sécurisée », jamais « certifiée » | `caisse-et-clotures.md` | Décision prise ; maquette à mettre à jour ; réponse en attente |
| S18 | TVA non récupérable sur les charges | Pourcentages de TVA déductible par nature de ligne, deux lignes d'une même pièce pouvant avoir deux natures, corrigés par le comptable ; cadeaux cumulés par bénéficiaire, avec TVA collectée au dépassement | `charges-et-tva.md` | Décision prise, complétée le 08/12/2026 ; maquette à mettre à jour ; réponse en attente |
| S19 | TVA des prestations de services | Exigible à chaque encaissement, répartie en cumul sur les parts du document et gardée à chaque événement, restauration sur place comprise, sauf option pour les débits (réglage daté avec sa mention) ; minorée quand la contrepartie est rendue ; un montant d'une période déjà déclarée compte sur la déclaration en cours | `tva-exigible-et-regimes.md`, `charges-et-tva.md`, `facture-electronique.md`, `prix-et-tva.md`, `paiements-et-avoirs.md` | Décision prise, complétée le 08/12/2026 ; maquette à mettre à jour ; réponse en attente |
| S20 | Acomptes reçus avant la facture | Tout acompte s'enregistre dans la caisse, avec sa TVA exigible à l'encaissement, répartie sur les parts du devis ; régularisation au mois de la facture finale ; avoir d'acompte ; paiement reçu avant tout document : un document fait après, jamais antidaté | `tva-exigible-et-regimes.md`, `documents-de-vente.md`, `prix-et-tva.md`, `paiements-et-avoirs.md` | Décision prise, complétée le 08/12/2026 ; maquette à mettre à jour ; réponse en attente |
| S21 | Rachat sans pièce d'identité | Pas de rachat sans pièce présentée, aucune copie ni photo de la pièce (remplace LP3) | `achats-et-stock.md` | Décision prise ; maquette à mettre à jour ; réponse en attente |
| S22 | Effacer l'identité du vendeur au bout de dix ans | L'identité s'efface le lendemain du dixième anniversaire de la clôture de l'exercice de l'inscription ; la ligne reste | `achats-et-stock.md`, `caisse-et-clotures.md` | Décision prise ; réponse en attente |
| S23 | Dépôt-vente | Objet inscrit au livre, vendu au nom de l'établissement sur la marge, marge = prix − somme due au déposant | `achats-et-stock.md`, `prix-et-tva.md` | Décision prise ; réponse en attente |
| S24 | Partage du prix d'un lot | Partage proposé au prorata des prix prévus, modifiable, figé à la validation ; lot hétérogène à la moitié du prix | `achats-et-stock.md`, `prix-et-tva.md` | Décision prise ; réponse en attente |
| S25 | Plafond des espèces d'un lot | Aucune espèce pour un lot de plus de 1 000 € ; jamais d'espèces pour un achat de métaux | `achats-et-stock.md` | Décision prise ; réponse en attente |
| S26 | Garder l'original d'une pièce reçue | Original gardé octet pour octet 10 ans et accessible ; copie nettoyée pour l'affichage ; PDF de numérisation conforme | `emails-audit-fichiers.md` | Décision prise ; réponse en attente |
| D1 | Caisse sécurisée : qui y est tenu | Tout établissement a la caisse sécurisée, même quand la loi l'en dispense | `caisse-et-clotures.md` | Décision prise ; réponse en attente |
| D2 | Facture électronique et e-reporting | Réception pour toutes les sociétés ; seules les opérations non exonérées par les articles 261 à 261 E sont transmises | `facture-electronique.md`, `prix-et-tva.md` | Décision prise ; réponse en attente |
| D3 | Régimes de TVA | Réel normal, franchise sous ses plafonds, régime simplifié agricole, activité exonérée ; prorata de déduction calculé par PILIQI pour la société mixte, sur la TVA devenue exigible, arrondi par excès, prévisionnel la première année ; plafonds de la franchise comptés sur les seuls trois territoires de taxation | `societe-et-etablissements.md`, `charges-et-tva.md`, `tva-exigible-et-regimes.md` | Décision prise, complétée le 08/12/2026 ; maquette à mettre à jour ; réponse en attente |
| D4 | Restauration | « Sur place » ou « À emporter » sur chaque vente, deux taux par article, taux de la Corse et des départements d'outre-mer ; sur place, une prestation de services ; menu partagé au prorata de ses composants | `prix-et-tva.md`, `catalogue.md`, `tva-exigible-et-regimes.md` | Décision prise, complétée le 08/12/2026 ; la loi change la décision de l'éditeur ; maquette à mettre à jour ; réponse en attente |
| D5 | Hébergement | Nuitée au taux de l'hébergement du territoire, pension partagée en Corse, taxe de séjour à part hors TVA, proportionnelle nuit par nuit, avec son plafond, pour un hébergement non classé, fiche de police hors de PILIQI | `prix-et-tva.md`, `emails-audit-fichiers.md` | Décision prise, complétée le 08/12/2026 ; maquette à mettre à jour ; réponse en attente |
| D6 | Bâtiment | Chantiers, situations, avoir qui ramène l'avancement, acomptes imputés dans l'ordre des situations, retenue de garantie de 5 % au plus, autoliquidation, case « Travaux dans un logement » et certification du client, assurance obligatoire | `prix-et-tva.md`, `documents-de-vente.md`, `charges-et-tva.md` | Décision prise, complétée le 08/12/2026 ; maquette à mettre à jour ; réponse en attente |
| D7 | Ventes exonérées | Ligne exonérée avec son motif, listé par l'article du CIBS et déclaré par la société ; hors facture électronique | `prix-et-tva.md` | Décision prise ; maquette à mettre à jour ; réponse en attente |
| D8 | Débours | Ligne « Débours » hors base de la TVA, hors chiffre d'affaires et hors de la CA3, avec sa pièce | `prix-et-tva.md`, `documents-de-vente.md`, `charges-et-tva.md` | Décision prise, complétée le 08/12/2026 ; maquette à mettre à jour ; réponse en attente |
| D9 | Objets d'occasion | Livre de police, rachats, dépôt-vente et marge s'ouvrent par la case « Objets d'occasion » | `societe-et-etablissements.md`, `achats-et-stock.md` | Décision prise ; réponse en attente |
| D10 | Vente à distance dans l'Union | TVA française tant que 10 000 € HT ne sont dépassés ni l'année précédente ni l'année en cours, services électroniques compris, avertissement à 8 000 €, refus jusqu'à la fin de l'année qui suit un dépassement, case datée | `territoires-et-ventes-hors-de-france.md` | Décision prise, complétée le 08/12/2026 ; la loi change la décision de l'éditeur ; maquette à mettre à jour ; réponse en attente |
| D11 | Guyane, Mayotte et collectivités d'outre-mer | Les cinq territoires entrent sans TVA ; TGCA de Saint-Martin calculée comme la TVA, état arrondi à l'euro ; taxe de séjour de 5 % à Saint-Barthélemy et à Saint-Pierre-et-Miquelon ; régime de TVA exigé seulement dans un territoire de la TVA ; livraison vers un autre territoire français exonérée | `prix-et-tva.md`, `territoires-et-ventes-hors-de-france.md`, `societe-et-etablissements.md`, `documents-de-vente.md`, `caisse-et-clotures.md`, `emails-audit-fichiers.md`, `charges-et-tva.md`, `facture-electronique.md`, `outillage.md`, `tableau-de-bord.md` | Décision prise, complétée le 08/12/2026 ; maquette à mettre à jour ; réponse en attente |
| D12 | Micro-entrepreneurs | PILIQI produit le livre des recettes et le registre des achats | `emails-audit-fichiers.md` | Décision prise ; maquette à mettre à jour ; réponse en attente |
| D13 | Formes juridiques et tailles | La forme ne change que les mentions d'identité ; personnes publiques administratives et assujetti unique refusés | `societe-et-etablissements.md` | Décision prise ; réponse en attente |
| D14 | Codes d'activité : la NAF 2025 | PILIQI lit le code avec sa nomenclature ; les cabinets sont 69.20Y ou 69.20Z | `societe-et-etablissements.md`, `cabinets.md` | Décision prise ; maquette à mettre à jour ; réponse en attente |
| D15 | Agriculture | S'inscrit comme toute entreprise ; vend sa production en articles fabriqués ou préparés ; remboursement forfaitaire avec sa mention et la liste de ses encaissements | `catalogue.md`, `societe-et-etablissements.md`, `tva-exigible-et-regimes.md`, `documents-de-vente.md` | Décision prise, complétée le 08/12/2026 ; maquette à mettre à jour ; réponse en attente |
| EQ1 | Un seul signataire par dossier | Un seul signataire par dossier, responsable de la mission | `cabinets.md` | Décision prise ; maquette à mettre à jour ; réponse en attente |
| EQ2 | Professionnel à accès partiel | Jamais signataire dans PILIQI | `cabinets.md` | Décision prise ; maquette à mettre à jour ; réponse en attente |
| EQ3 | Dossier sans signataire | Il ne valide rien, ne signe rien et ne transmet rien | `cabinets.md` | Décision prise ; maquette à mettre à jour ; réponse en attente |
| EQ4 | Ratio de quinze comptables | Un avis au propriétaire, jamais un refus | `cabinets.md` | Décision prise ; maquette à mettre à jour ; réponse en attente |
| EQ5 | Conservation anti-blanchiment | Dix ans, comme le dossier de travail | `cabinets.md`, `caisse-et-clotures.md` | Décision prise ; réponse en attente |
| EQ6 | Lecteur externe | Aucun ; le client transmet lui-même ses documents | `cabinets.md`, `comptes-et-equipe.md` | Décision prise ; maquette à mettre à jour ; réponse en attente |
| EQ7 | Propriétaire non inscrit | Admis ; il gère la structure et les liens, ne signe jamais | `cabinets.md`, `comptes-et-equipe.md` | Décision prise ; maquette à mettre à jour ; réponse en attente |
| EQ8 | Télétransmission et DSN | Toujours au titre du mandat du signataire ; rien ne part sans signataire valable | `cabinets.md`, `charges-et-tva.md` | Décision prise ; maquette à mettre à jour ; réponse en attente |
| EQ9 | Qualités admises comme signataire | Expert-comptable inscrit et salarié autorisé d'une AGC, vérifiés et en cours | `cabinets.md` | Décision prise ; maquette à mettre à jour ; réponse en attente |
| EQ10 | Forme de la signature | Signature électronique du signataire, double authentification, références du signataire et du cabinet, document figé | `cabinets.md`, `comptes-et-equipe.md` | Décision prise ; maquette à mettre à jour ; réponse en attente |
| EQ11 | Stagiaire | Jamais signataire ; tout autre rôle, sous le signataire | `cabinets.md` | Décision prise ; maquette à mettre à jour ; réponse en attente |
| EQ12 | Identification avant la lettre de mission | La lettre de mission ne se signe qu'après l'identification et le niveau de risque | `cabinets.md` | Décision prise ; maquette à mettre à jour ; réponse en attente |
| EQ13 | Personne politiquement exposée ou pays listé | Accord du responsable du dispositif ou du propriétaire, au journal du dossier | `cabinets.md` | Décision prise ; maquette à mettre à jour ; réponse en attente |
| EQ14 | Déclaration de soupçon | Aucun champ, case ni statut dans PILIQI ; l'expert-comptable la fait lui-même | `cabinets.md`, `isolation-et-lectures.md` | Décision prise ; réponse en attente |
| EQ15 | Secret entre les membres | Un membre ne voit que les dossiers où il a un rôle ; données des salariés réservées à la paie et au signataire | `cabinets.md`, `isolation-et-lectures.md` | Décision prise ; maquette à mettre à jour ; réponse en attente |
| R1 | Dépôt de garantie gardé | Indemnité pour un dommage, hors TVA, avec son reçu ; paiement taxable du mode « Dépôt de garantie » pour une facture due ; le reste rendu | `prix-et-tva.md`, `paiements-et-avoirs.md`, `documents-de-vente.md` | Décision prise le 08/12/2026 ; la loi change la décision de l'éditeur ; maquette à mettre à jour ; réponse en attente |
| R2 | Détaxe : régularisation au visa | Au visa noté, la vente devient une exportation exonérée, régularisée sur la déclaration de la période du visa | `territoires-et-ventes-hors-de-france.md`, `tva-exigible-et-regimes.md` | Décision prise le 08/12/2026 ; maquette à mettre à jour ; réponse en attente |
| R3 | Clôtures du mois et de l'exercice, grands totaux | Clôture signée de chaque mois et de chaque exercice ; grands totaux perpétuels, chacun à part | `caisse-et-clotures.md` | Décision prise le 08/12/2026 ; maquette à mettre à jour ; réponse en attente |
| R4 | CA3 déposées hors de PILIQI | Une société sans cabinet lié, un cabinet pour sa propre TVA compris, note chaque CA3 déposée, qui ancre la chaîne du crédit | `charges-et-tva.md`, `tva-exigible-et-regimes.md` | Décision prise le 08/12/2026 ; maquette à mettre à jour ; réponse en attente |
| R5 | Adresse d'un établissement en diffusion partielle | Voie et code postal obligatoires à la création et sur la fiche, le complément facultatif ; le recommandé part à l'adresse du registre national des entreprises | `societe-et-etablissements.md` | Décision prise le 09/12/2026 ; maquette à mettre à jour ; réponse en attente |
| R6 | Inscription en ligne | Conditions générales et « Je déclare agir pour cette entreprise » non cochées et obligatoires, récapitulatif corrigeable, accusé de réception par e-mail, information sur les données, mentions légales en pied des pages publiques | `comptes-et-equipe.md`, `ecrans.md` | Décision prise le 09/12/2026 ; maquette à mettre à jour ; réponse en attente |
| R7 | Mot de passe et essais manqués | 8 caractères dont trois des quatre sortes ; deux minutes après cinq essais manqués, doublées à chaque série, 25 essais par 24 heures au plus, jamais de blocage définitif | `comptes-et-equipe.md` | Décision prise le 09/12/2026 ; maquette à mettre à jour ; réponse en attente |
| R8 | Double authentification et appareil retenu | TOTP, dix codes de secours hachés ; témoin de l'appareil retenu exempté de consentement, posé à la demande | `comptes-et-equipe.md` | Décision prise le 09/12/2026 ; maquette à mettre à jour ; réponse en attente |
| R9 | Réponse unique, liens et pièces déposées | Une seule réponse pour tout refus de connexion, de code ou de lien ; liens à usage unique (24 heures, 7 jours, 60 minutes) ; pièces limitées, chiffrées, effacées au plus tard 30 jours après leur dépôt | `comptes-et-equipe.md`, `societe-et-etablissements.md` | Décision prise le 09/12/2026 ; maquette à mettre à jour ; réponse en attente |
| ST1 | Casse, perte, vol et manquants d'inventaire | TVA réellement déduite reversée (moyenne pondérée comme le coût moyen), sauf destruction justifiée, vol avec plainte et démarque inconnue d'un commerce de détail ; fiche numérotée avec son motif ; rappel de l'inventaire annuel | `achats-et-stock.md`, `charges-et-tva.md` | Décision prise le 09/12/2026, corrigée le même jour ; maquette à mettre à jour ; réponse en attente |
| DP1 | Export et anonymisation d'un client | La société répond dans le mois ; export du seul établissement ; anonymisation de la fiche, refusée tant qu'une facture est due, documents émis intacts | `catalogue.md`, `caisse-et-clotures.md` | Décision prise le 09/12/2026 ; maquette à mettre à jour ; réponse en attente |
| DP2 | Durée de conservation des fiches clients | Aucune purge automatique ; alerte d'une fiche sans document depuis trois ans | `catalogue.md`, `caisse-et-clotures.md` | Décision prise le 09/12/2026 ; maquette à mettre à jour ; réponse en attente |
| DP3 | Inscriptions jamais validées | Données des comptes effacées 5 ans après la clôture ; la société close gardée sans donnée de personne | `societe-et-etablissements.md`, `caisse-et-clotures.md` | Décision prise le 09/12/2026 ; maquette à mettre à jour ; réponse en attente |
| PE1 | Paiement en ligne d'une facture | PILIQI prestataire technique ; encaissement au nom de l'établissement, sans vendeur, à la confirmation ; contestation contre-passée | `paiements-et-avoirs.md`, `caisse-et-clotures.md`, `documents-de-vente.md`, `comptes-et-equipe.md`, `tva-exigible-et-regimes.md` | Décision prise le 09/12/2026, sur les réponses de l'éditeur ; maquette à mettre à jour ; réponse en attente |
| AB1 | Les factures de l'éditeur | Série par société, facture figée et avoir, mentions entre professionnels, TVA selon le territoire du siège du client (20 % en métropole et en Corse, 8,5 % due par l'éditeur en Guadeloupe, en Martinique et à La Réunion, hors champ avec la mention de L. 211-92 ailleurs, autoliquidation dans l'Union), calculée sur le HT, plateforme agréée, 10 ans | `territoires-et-ventes-hors-de-france.md`, `societe-et-etablissements.md`, `facture-electronique.md` | Décision prise le 09/12/2026, corrigée le même jour ; maquette à mettre à jour ; réponse en attente |
| AD1 | Accès de l'éditeur aux données d'un établissement | Ouverture motivée, 24 heures au plus, en lecture seule, journalisée, visible du propriétaire ; journaux système un an | `isolation-et-lectures.md`, `comptes-et-equipe.md`, `caisse-et-clotures.md` | Décision prise le 09/12/2026 ; maquette à mettre à jour ; réponse en attente |
| CS1 | La comptabilité de la société, ses écritures et son FEC | Toute la comptabilité dans PILIQI, tenue de chaque exercice choisie par le propriétaire (décisions de l'éditeur du 09/12/2026) ; un seul producteur du FEC, un seul fichier pour un exercice repris ; écritures générées depuis les documents et écritures enregistrées, inventaire par travaux ; date de l'événement, période figée, numéros dans l'ordre des dates, définitifs au figement du mois ; liquidation de la CA3 depuis la TVA de la période, écart borné ; FEC avec son nom légal et son descriptif en tenue « PILIQI », écritures de gestion hors de PILIQI ; TVA d'une prestation impayée en 44585 | `comptabilite.md`, `cabinets.md`, `tva-exigible-et-regimes.md`, `charges-et-tva.md` | Décisions de l'éditeur et décision de Claude du 09/12/2026, réécrite le même jour ; maquette à mettre à jour ; réponse en attente |

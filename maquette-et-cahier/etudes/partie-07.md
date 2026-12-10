# Étude de complétude · partie 7 : devis, envois, preuves d'opération, ventes hors de France

Faite le 10/12/2026 sur la maquette de la branche `claude/sauvegarde-maquette-cahier` (lue sans rien modifier) :
- les écrans de la partie 7 selon `PARTIES-ET-ECRANS.md` : 006, 032, 045 (Devis), 025, 063 (Factures et devis), 027, 065 (Relances), 066 (Créer Devis), et les points discutés D4, D6 et D7 de `PARTIES-ET-ECRANS.md` ;
- les images 006, 025, 027, 066 et 067, vues ; 032, 045, 063 et 065, lues par leur code, qui est celui des écrans de MTR ;
- les écrans d'autres parties qui montrent un devis, un envoi ou une preuve : 067 (Créer Facture), fiches d'une facture, d'un ticket et d'un avoir, 001, 028, 040 (tableau de bord), tableau de bord de l'espace de la société, fiche du client, 014, 053, 108 (téléchargements), lus par leur code pour cette seule donnée ;
- le code : `maquette/demo/app-vente.js` (`NATURES_OP`, `naturesProposees`, `pgVenteForm`, `pgDevisForm`, `INFORMATION_ACOMPTE`), `app-etab.js` (`pgDevisForm` remplacé, `pgDevisFiche`, `A.dvenv`, `A.dvacc`, `A.dvconv`, `A.dvlien`, `pgFacture`, `A.fenv`, `A.frel`, `pgAvoir`, `droitsEtab`), `app-etab2.js` (`pgParamFact`, `pgParamRel`), `app-listes.js` (`pgDevisListe`, `LX_PROP`), `app-auts.js` (autorisations des devis, des envois et des preuves), `app-real3.js` (`GROUPES_AF`), `app-fin.js` (question de démonstration sur une preuve de sortie), `build.py` (ordre des scripts) ;
- le cahier : `cahier/2-base-de-donnees` (`devis`, `liens_des_devis`, `reponses_des_devis`, `envois_documents`, `preuves_operation`, `annulations_preuve_operation`, `bordereaux_detaxe`, `annulations_bordereau_detaxe`, `visas_detaxe`, `consultations_vies`), `cahier/4` (entrées S14, S20, D10, D11, R2, R9, R11, R12, R13, R15, R18, R43, R44, R45, R48, Q2, textes que personne n'a pu relire, tableau récapitulatif), `cahier/5-plan-de-construction.md` (lots L21, L24, L25, L27) ;
- les règles `documents-de-vente.md`, `paiements-et-avoirs.md`, `territoires-et-ventes-hors-de-france.md`, `emails-audit-fichiers.md`, `facture-electronique.md`, `societe-et-etablissements.md`, `inscription-et-verification.md`, `comptes-et-equipe.md`, `cabinets.md`, `isolation-et-lectures.md`, `tableau-de-bord.md` ;
- le modèle de l'étude : `etudes/partie-06.md`, dont les décisions, les questions et les défauts ne se refont pas ici.

Numéros des écrans : l'étude suit la numérotation de la galerie, celle de la première table de `PARTIES-ET-ECRANS.md`. `ECRANS.md` en a une autre (006, 025 et 027 y sont 004, 023 et 025) ; l'étude la donne entre parenthèses la première fois. Les points discutés D4, D6 et D7 de `PARTIES-ET-ECRANS.md` se citent toujours avec ce fichier, jamais « D4 » seul.

Repères utilisés dans tout le texte :
- M7.1 à M7.54 pour les manques ;
- D1 à D11 pour les nouvelles décisions de droit, à numéroter par le coordinateur dans `cahier/4` ; une entrée qui existe déjà dans `cahier/4` se cite toujours avec son fichier : « cahier/4 · R11 », « cahier/4 · D10 », jamais un « D10 » seul ; une décision de l'étude de la partie 6 se cite avec elle : « D6 de l'étude de la partie 6 » ;
- Q7.1 à Q7.9 pour les questions à l'éditeur ;
- N7.1 à N7.11 pour les écrans nouveaux à dessiner (N7.10 et N7.11 seulement selon une question) ;
- E7.1 à E7.9 pour l'analyse des écrans existants, qui ne se redessinent pas (décision de l'éditeur du 09/12/2026) : chaque entrée ne liste que ce qui leur manque ;
- F7.1 à F7.10 pour les défauts à proposer à l'éditeur : ce qui est faux, et non manquant, sur un écran existant ;
- C1 à C6 pour les contradictions entre deux textes ;
- [S1] à [S16] pour les sources.

Les parties 8 (activités des établissements), 9 (facture électronique et e-reporting), 11 (tableaux de bord, téléchargements), 21 (données personnelles et effacements) et 23 (paiement en ligne) restent à part : l'étude dit seulement ce que la partie 7 doit leur préparer (fin de la section 3.4).

## 1. En bref

- **Les devis, la détaxe et les preuves sont bien décidés sur le fond ; le droit des contrats conclus en ligne ou chez le client, le numéro d'un devis, la preuve d'un envoi, la liste des preuves et presque tous les écrans de la fin de la chaîne ne le sont pas.** Les règles fixent les états d'un devis, sa réponse par un lien secret, sa transformation, le dépannage à domicile, l'ordre des relances, les natures d'opération, VIES, le seuil des ventes à distance, la règle des deux preuves et la régularisation de la détaxe. Il manque ce que le code de la consommation impose depuis le 19/06/2026 ou depuis longtemps (bouton « avec obligation de paiement », fonctionnalité de rétractation, aucun paiement pendant sept jours après une signature chez le client), le moment où un devis prend son numéro, l'acceptation notée sur papier, la preuve de ce qui a été envoyé, l'état récapitulatif des ventes dans l'Union, et les écrans de la page du lien, des preuves, de la détaxe et des ventes dans l'Union.
- **54 manques** : droit 15 (M7.1 à M7.15), besoins des professionnels 13 (M7.16 à M7.28), écrans et états 11 (M7.29 à M7.39), code 15 (M7.40 à M7.54).
- **Les plus lourds :**
  - un acompte ou un paiement reçu le jour de la signature d'un devis chez un particulier est un délit (deux ans, 150 000 €), et PILIQI le permet (M7.6, D5) ;
  - la fonctionnalité « Renoncer au contrat ici », due depuis le 19/06/2026, n'existe pas, ni l'état « Rétracté », et le lien du devis meurt avant la fin du délai (M7.4, D4, C3) ;
  - le bouton d'acceptation d'un particulier ne dit pas « avec obligation de paiement », et la page ne donne pas le devis à conserver (M7.3, D3, C2) ;
  - un devis accepté se modifie seul et perd son acceptation (M7.9, C1, Q7.1) ;
  - l'état récapitulatif, sans lequel la livraison intracommunautaire perd son exonération, n'est pas préparé (M7.14, D11) ;
  - 066 a perdu les champs du dépannage et garde les mentions de l'ancien CGI (F7.1, F7.3) ;
  - la page du lien, les preuves, la détaxe et les ventes dans l'Union ne sont pas dessinées (N7.1, N7.4 à N7.9) ;
  - `envois_documents` désigne son document sans clé composée (M7.44).
- **11 décisions de droit** (D1 à D11) et 5 compléments (cahier/4 · R11, cahier/4 · R2, cahier/4 · S20, cahier/4 · D10, cahier/4 · D11) :
  - D1 : un devis prend son numéro et sa date à sa première émission, par e-mail ou par « Émettre » pour un devis remis en main propre ; il le garde ; un brouillon imprime « sans valeur d'offre » ;
  - D2 : un devis à un particulier porte la date ou le délai d'exécution, sa validité et le médiateur de la consommation ; les métiers à devis réglementé deviennent des limites connues ;
  - D3 : acceptation en ligne en deux temps, bouton « Accepter le devis avec obligation de paiement » pour un particulier, PDF dès la première visite ;
  - D4 : « Renoncer au contrat ici » pendant tout le délai, accusé de réception, état « Rétracté », sommes rendues dans les quatorze jours, exclusions de L. 221-28 ;
  - D5 : case « Signé hors de l'établissement » sur tout devis à un particulier ; aucun paiement avant la fin du septième jour, sauf intervention urgente demandée ;
  - D6 : acceptation notée avec sa forme, sa date, son signataire et le document signé ; refus après la validité ; avertissement au-delà de 1 500 € ;
  - D7 : retirer ou changer une offre avant sa validité reste permis, avec un avertissement, une trace et un message au client ;
  - D8 : accord tacite du client aux factures par e-mail, case « Préfère le papier » ; PDF, empreinte et avis de remise gardés ; aucun pixel ni lien de pistage ;
  - D9 : liste fermée des preuves par nature (Saint-Barthélemy, Saint-Pierre-et-Miquelon, Guyane, Mayotte et Royaume-Uni comme tout territoire tiers), déclaration de l'acquéreur avant le 10 du mois qui suit avec un modèle prérempli, statut gardé à côté de la facture ; le document des produits soumis à accise (DAE) reste une limite connue ;
  - D10 : bordereau de détaxe de plusieurs tickets, avertissement sous 100,01 € TTC, visa avant la fin du troisième mois qui suit l'achat ;
  - D11 : liste mensuelle des ventes dans l'Union par client et numéro de TVA, avoirs compris, téléchargeable, jamais déposée.
- **9 questions** (Q7.1 à Q7.9), chacune avec mon choix par défaut :
  - Q7.1 : une nouvelle version numérotée, qui remplace l'ancienne, plutôt qu'une modification en place ;
  - Q7.2 : « Rappeler au client » à la main, même lien, une fois par jour au plus ;
  - Q7.3 : « Dupliquer » un devis, aux prix d'aujourd'hui ;
  - Q7.4 : l'état de remise seulement, aucune mesure d'ouverture ;
  - Q7.5 : « M'envoyer une copie », jamais au cabinet ;
  - Q7.6 : pas d'envoi groupé ;
  - Q7.7 : l'euro seul ;
  - Q7.8 : le français seul, hors le modèle de déclaration de l'acquéreur ;
  - Q7.9 : une pièce facultative jointe à chaque preuve.
- **Écrans nouveaux à dessiner :** 9 (N7.1 à N7.9), plus 2 selon les questions (N7.10, N7.11).
- **Écrans existants :** 9 entrées analysées (images 006, 025, 027, 066 et 067 vues ; les autres lus par leur code, dont 3 fiches en code seul) : 9 incomplètes, aucune complète. Aucun ne se redessine ; on n'y ajoute que ce qui manque.
- **Défauts à proposer à l'éditeur :** 10 (F7.1 à F7.10) : natures et mentions de l'ancien CGI, pays tapé en deux lettres, champs du dépannage perdus sur 066, signataire faux d'une acceptation notée, boutons du devis sans autorisation, avoir qui ne s'envoie pas, nature « Vente en France » sur toute facture, « à relancer » sans geste, délai sans « fin de mois », natures proposées sans regarder le territoire ; F6.2, F6.7, F6.11 et F6.12 de l'étude de la partie 6 valent aussi pour 006 et 066 : reprises, non comptées ici.
- **6 contradictions** (C1 à C6) : un devis accepté modifié seul (C1), la page « sans PDF » (C2), le lien qui meurt avant la fin du délai de rétractation (C3), « rien pour un professionnel » face au petit professionnel (C4), la colonne `devise` (C5), « plus aucun e-mail aux clients » d'une société en lecture seule face à l'accusé de réception d'une rétractation (C6).
- **Ce qui reste incertain :** la circulaire de détaxe du 24/04/2026 n'a pas pu être lue (seuil sur un jour ou trois, départ du délai du visa) ; les numéros du CIBS qui reprennent au 01/01/2027 l'article 289, IV et VI (L. 216-30 et suivants selon cahier/4 · S20, alinéa non relu), l'article 289 B et l'article 266, 1 bis du CGI (262 et 262 ter deviennent L. 213-12 et L. 213-13 selon cahier/4 · S14) ; l'acceptation tacite d'une facture par e-mail (BOFiP lu en résumé) ; la date de dépôt de l'état récapitulatif et de la déclaration européenne de services ; le montant de 1 500 € du décret ; la date d'application du 19/06/2026, lue en résumé ; le traitement, par la CNIL, de l'ouverture d'un lien unique (Q7.4).

## 2. Ce qui est complet

La partie 7 est bien décidée sur les états d'un devis, sa réponse en ligne par un lien secret, sa transformation en facture, le devis de dépannage à domicile, les plafonds et la reprise des e-mails, l'ordre des relances, les natures d'opération hors de France, VIES, le seuil des ventes à distance, les preuves d'une livraison intracommunautaire et la détaxe. Ce qui manque touche surtout le droit de la consommation en ligne et hors établissement, entré en vigueur ou rappelé depuis (bouton d'acceptation, fonctionnalité de rétractation, aucun paiement pendant sept jours), la numérotation d'un devis, l'acceptation notée par l'établissement, la preuve d'un envoi, la liste fermée des preuves, l'état récapitulatif des ventes dans l'Union, et presque tous les écrans de la fin de la chaîne (page du lien, preuves, détaxe, ventes dans l'Union).

| Point | Où c'est décidé | Où c'est dessiné | Conformité |
|---|---|---|---|
| États d'un devis (brouillon, envoyé, accepté, refusé, expiré, transformé) ; seul un brouillon jamais numéroté se supprime ; expiration à la fin de la validité ; aucune date antérieure au jour de la saisie | `documents-de-vente.md` (« Devis, états ») | 006, 032, 045 ; fiche en code seul (E7.2) | Code civil, 1116 et 1117 [S2] ; modifier un devis accepté contredit 1193 (C1) |
| Réponse du client par un lien secret propre à l'envoi : lecture, acceptation (nom tapé, « Bon pour accord »), refus, réponse unique, référence ACC-, empreinte du devis accepté, e-mail de confirmation avec le PDF signé | `documents-de-vente.md` (« Réponse du client à un devis envoyé ») ; `isolation-et-lectures.md` (lecture du lien) | Non (N7.1) ; section « Réponse en ligne du client » de la fiche | Code civil, 1127-1 et 1127-2 en partie (C2, D3) ; bouton de L. 221-14 absent (D3) [S1] |
| Droit de rétractation de quatorze jours donné à tout particulier par la page du lien et l'e-mail de confirmation ; demande de commencer avant la fin du délai, gardée | `documents-de-vente.md` | Non (N7.1) | L. 221-5, L. 221-13, L. 221-25 [S1] ; la fonctionnalité de L. 221-21 et D. 221-5, due depuis le 19/06/2026, manque (D4, C3) |
| Devis de dépannage, réparation ou entretien à domicile : lieu de l'intervention, « Devis gratuit » ou « Devis payant », pièces remplacées, frais de déplacement à part, « signé chez le client » avec le formulaire de rétractation | `documents-de-vente.md` ; `cahier/2` (`devis`) | 025, 063 (réglage) ; 066 ne le montre plus (F7.3) | Arrêté du 24/01/2017 [S8] |
| Transformation d'un devis accepté en facture, une seule fois, par un compte autorisé à vendre ; « Établie d'après le devis n° … accepté le … » ; aucun stock réservé | `documents-de-vente.md` | Fiche du devis (code seul) | — |
| Acompte : désigne toujours un devis ; facture d'acompte au professionnel, reçu d'acompte au particulier ; clause « Les sommes versées d'avance sont des acomptes » | `documents-de-vente.md`, `paiements-et-avoirs.md` ; cahier/4 · S20 et son complément (étude de la partie 6) | Non (N6.8 de l'étude de la partie 6) | L. 214-1 [S1] ; aucun paiement avant sept jours hors établissement (L. 221-10) manque (D5) |
| Un devis ne se paie pas en ligne : l'établissement le transforme, puis le client reçoit le lien qui paie la facture | `paiements-et-avoirs.md`, `documents-de-vente.md` | — | — |
| E-mails : 60 par heure et par membre, 200 par heure et par établissement ; envoi raté repris aussitôt, à 30 secondes puis à 2 minutes, cause dite ; un e-mail ne part que si l'expéditeur a encore son accès et son droit ; PDF « Copie » à Saint-Martin | `emails-audit-fichiers.md`, `comptes-et-equipe.md`, `documents-de-vente.md` | Fenêtres « Envoyer par e-mail » de la fiche d'un devis et d'une facture (code seul) | Acceptation du destinataire de CGI, art. 289, VI, non dite (D8) [S3] ; suivi des ouvertures non décidé (D8) [S9] |
| Relances : une par jour et par facture, dans l'ordre, chacune après son délai ; automatiques aux seuls professionnels, sauf « Relancer aussi les particuliers » ; jamais de pénalités ni de 40 € à un particulier | `emails-audit-fichiers.md` | 027, 065 ; « Relancer » sur la fiche d'une facture | Code de commerce, L. 441-10 (cahier/4 · R44) |
| Autorisations : voir, créer, modifier et envoyer un devis ; envoyer et relancer une facture ; noter les preuves d'exonération et les bordereaux de détaxe ; régler les relances ; envoyer un avoir | `comptes-et-equipe.md`, `territoires-et-ventes-hors-de-france.md` | Écran des autorisations (partie 3) | — |
| Natures d'opération hors de France et leurs mentions ; natures sur des biens seulement dans un établissement qui vend des articles | `territoires-et-ventes-hors-de-france.md` ; cahier/4 · D11, cahier/4 · R45 | 066, 067 : liste et mentions anciennes (F7.1) | CGI, 262 et 262 ter [S3] ; mentions du CIBS (cahier/4 · S14) |
| VIES : qui vérifie, quand, ce qui se garde | `territoires-et-ventes-hors-de-france.md` ; cahier/4 · R43 | Fiche du client (partie 4) | — |
| Royaume-Uni et Irlande du Nord : un bien vers la Grande-Bretagne est un export vers un territoire tiers ; un bien vers l'Irlande du Nord, à un client au n° XI valide sur VIES, une livraison intracommunautaire ; un n° XI ne vaut que pour des biens, et un service à ce client est une « Prestation à un professionnel établi dans un territoire tiers » | `territoires-et-ventes-hors-de-france.md` (VIES, n° XI) | 066, 067 (natures, F7.1) | Preuves de l'export et de l'intracommunautaire (D9) ; le n° XI entre dans la liste des livraisons de D11, jamais dans celle des services |
| Monaco : une vente vers Monaco est une « Vente en France », à la TVA française, sans preuve d'exonération | `territoires-et-ventes-hors-de-france.md` ; cahier/4 · R13, cahier/4 · R48 | 066, 067 (aide de « Vente en France ») | Circuit de la facture électronique : partie 9 |
| Guyane, Mayotte, Saint-Barthélemy, Saint-Pierre-et-Miquelon, et Saint-Martin pour la TVA : territoires tiers ; un bien qui y part depuis un territoire de la TVA est un « Export vers un territoire tiers », avec ses preuves | `territoires-et-ventes-hors-de-france.md` ; cahier/4 · D11 | 066, 067 (libellé « Livraison vers un DOM », F7.1) | Liste des preuves de l'export (D9) ; Saint-Martin, dans le territoire douanier de l'Union, garde aussi la référence du document de transport (règle existante) |
| Vente à distance dans l'Union : seuil de 10 000 € HT sur deux années, avertissement à 8 000 €, refus au-delà, case datée du propriétaire ; aucun montant dans un établissement | `territoires-et-ventes-hors-de-france.md` ; cahier/4 · D10 | Non (N7.8) | CIBS L. 232-15 et L. 232-16, cités par la règle |
| Preuves d'export et de livraison : références sur la facture, « Établie par » obligatoire, annulation tracée, deux éléments indépendants pour l'intracommunautaire, rappel orange puis rouge, régularisation à 150 jours | `territoires-et-ventes-hors-de-france.md` ; cahier/4 · R11 ; `cahier/2` (`preuves_operation`, `annulations_preuve_operation`) | Non (N7.4, N7.5, N7.7) | Règlement d'exécution (UE) n° 282/2011, art. 45 bis [S4] ; BOI-TVA-CHAMP-30-30-10-10 [S5] ; liste des preuves non fermée (D9) |
| Expédition hors de Saint-Martin : document de transport, puis de débarquement ou d'importation ; TGCA de 4 % à 150 jours | `territoires-et-ventes-hors-de-france.md` ; cahier/4 · D11 | Non (N7.4) | CGI de Saint-Martin, art. 254 (cahier/4 · D11) |
| Détaxe : ticket à la TVA française, n° du bordereau, visa noté une fois, régularisation au mois du visa, avoir et annulation du bordereau, visa noté pendant une suspension | `territoires-et-ventes-hors-de-france.md` ; cahier/4 · R2, cahier/4 · R15, cahier/4 · R18 ; `cahier/2` (`bordereaux_detaxe`, `visas_detaxe`, `annulations_bordereau_detaxe`) | Non (N7.6) | CGI, 262, I, 2° [S3] ; seuil, bordereau de plusieurs achats et délai du visa non tranchés (D10) ; circulaire du 24/04/2026 non lue [S12] |
| Société en lecture seule : plus aucun e-mail aux clients ; preuves d'exonération et visas continuent | `societe-et-etablissements.md` | — | Rétractation d'un client pendant une suspension non dite (D4) |
| Avant la validation : aucun devis numéroté, aucun PDF, aucun e-mail à un client | `inscription-et-verification.md` | — | — |
| « À faire » : devis envoyé 7 jours avant la fin de sa validité, devis accepté aussitôt ; groupe des preuves d'exonération et visas de détaxe | `tableau-de-bord.md`, `isolation-et-lectures.md` | 001 (pas de groupe des preuves dans l'établissement, E7.9) ; espace de la société (compte tiré au hasard, E7.9) | — |
| Cabinet : ne voit aucun devis ; lit les pièces dans son espace ; n'envoie aucun e-mail aux clients de la société | `cabinets.md` | — | — |

## 3. Ce qui manque

Chaque manque dit ce qui manque, puis où l'étude le traite : décision de droit (D), question à l'éditeur (Q), écran nouveau (N), fonctionnalité à ajouter à un écran existant (E), défaut (F), contradiction (C), tables et gestes (section 3.4).

### 3.1 Droit

- **M7.1 · Le moment où un devis prend son numéro n'est pas décidé.** La série DEV a été laissée à la partie 7 (D6 de l'étude de la partie 6). La maquette numérote un devis à son premier envoi par e-mail ; un devis imprimé et remis en main propre n'a aucun chemin pour être numéroté, ni pour être accepté (« Accepter » ne se montre qu'après un envoi). Une offre se prouve par le document daté et identifiable que le client a reçu. → D1.
- **M7.2 · Les mentions d'un devis à un particulier ne sont pas listées.** Avant tout contrat, le professionnel donne les caractéristiques, le prix, et, sans exécution immédiate, la date ou le délai de livraison ou d'exécution (L. 111-1, 3°) ; sans date convenue, il livre au plus tard trente jours après la conclusion (L. 216-1). Les coordonnées du médiateur de la consommation et l'adresse de son site figurent notamment sur les bons de commande (L. 616-1, R. 616-1) : un devis accepté en est un [S1]. Un devis se remet à la demande pour toute prestation de services (R. 111-3) [S1, S8]. Des arrêtés imposent un devis et ses mentions dans certains métiers (déménagement, services à la personne, location de voiture, obsèques, perte d'autonomie, audioprothèse, optique, soins dentaires) [S8, S14] : PILIQI n'en couvre que le dépannage à domicile. → D2.
- **M7.3 · L'acceptation en ligne d'un particulier ne suit pas les règles du contrat électronique.** La fonction qui valide la commande d'un consommateur porte « commande avec obligation de paiement » ou une formule analogue sans ambiguïté (L. 221-14) [S1]. L'offre faite par voie électronique met ses stipulations à disposition d'une manière qui permet leur conservation et leur reproduction, dit les étapes, le moyen de corriger les erreurs, les langues et l'archivage (code civil, 1127-1) ; le client vérifie le détail et le prix total avant de confirmer, et l'auteur de l'offre accuse réception sans délai (1127-2) [S2]. La règle montre le devis « sans PDF » avant l'acceptation. → D3, C2.
- **M7.4 · La fonctionnalité de rétractation en ligne manque.** Pour un contrat conclu à distance au moyen d'une interface en ligne, le professionnel offre une fonctionnalité gratuite de rétractation pendant tout le délai, nommée « renoncer au contrat ici », qui recueille les nom et prénom, l'identification du contrat et le moyen de recevoir l'accusé de réception, se confirme par « confirmer la rétractation », et donne un accusé de réception sur support durable avec le contenu, la date et l'heure (L. 221-21, troisième alinéa, et D. 221-5, issus de l'ordonnance n° 2026-2 et du décret n° 2026-3, applicables depuis le 19/06/2026) [S1, S13]. La page du lien ne donne que le formulaire type ; aucun état « Rétracté » n'existe, ni dans la maquette ni dans `reponses_des_devis`. → D4, C3.
- **M7.5 · Les suites d'une rétractation ne sont pas dites.** Le professionnel rembourse tout ce qu'il a reçu dans les quatorze jours, par le même moyen de paiement (L. 221-24) ; un service commencé à la demande expresse du client se paie au prorata (L. 221-25) ; aucune somme n'est due sans cette demande ; il n'y a pas de rétractation pour des biens faits selon les spécifications du client, une réparation urgente demandée à domicile, ni une prestation de loisirs, de restauration ou d'hébergement à date fixe (L. 221-28, 3°, 8° et 12°) [S1]. Un acompte rendu après une rétractation contredit « Rien n'est jamais remboursé » (C1 et Q6.1 de l'étude de la partie 6 : l'option b y est contraire à la loi). → D4.
- **M7.6 · Le contrat hors établissement n'existe que pour le dépannage.** Un contrat signé chez le client (cuisiniste, menuisier, photographe, cours à domicile) est un contrat hors établissement (L. 221-1, 2°) : exemplaire daté et signé sur papier, ou sur support durable avec l'accord du client, avec le formulaire de rétractation (L. 221-9) ; demande expresse de commencer avant la fin du délai sur papier ou support durable (L. 221-25) ; surtout, aucun paiement ni aucune contrepartie avant sept jours, sauf une réparation urgente à domicile demandée par le client, dans la limite du strict nécessaire (L. 221-10) ; la sanction est de deux ans d'emprisonnement et 150 000 € d'amende (L. 242-7) [S1]. La case « signé chez le client » n'existe qu'avec le réglage de dépannage, et N6.8 (« Encaisser un acompte ») comme « Émettre et encaisser » permettent un paiement le jour même. → D5, complément de cahier/4 · S20.
- **M7.7 · Un petit professionnel peut avoir les droits d'un consommateur.** Les règles d'information, de rétractation et d'absence de paiement pendant sept jours s'étendent au professionnel de cinq salariés au plus qui signe hors établissement un contrat qui n'entre pas dans son activité principale (L. 221-3) [S1]. La règle dit « Rien de tout cela pour un professionnel ». → C4, D5.
- **M7.8 · L'acceptation notée par l'établissement ne garde ni date, ni signataire, ni pièce.** La maquette note « accepté autrement qu'en ligne » avec le nom du membre et la référence « — ». Le contrat est conclu quand l'acceptation parvient à l'offrant (1121) ; un acte au-delà du montant fixé par décret (1 500 €) se prouve par écrit contre un particulier (1359) [S2, S15] ; un contrat hors établissement exige l'exemplaire signé (L. 221-9). La table `reponses_des_devis` exige un lien : une acceptation sans lien ne s'y écrit pas. → D6.
- **M7.9 · Un devis envoyé ou accepté se modifie seul.** Une offre assortie d'un délai ne se retire pas avant lui (1116) ; un contrat ne se modifie que du consentement mutuel (1193) [S2]. La règle repasse en brouillon un devis accepté et efface son acceptation. → D7, C1, Q7.1.
- **M7.10 · Rien ne dit qu'un client accepte de recevoir ses factures par e-mail.** La transmission d'une facture électronique est soumise à l'acceptation du destinataire (CGI, 289, VI) [S3] ; l'acceptation peut être tacite [S7]. Le PDF émis puis envoyé doit garder son origine, son intégrité et sa lisibilité jusqu'à la fin de la conservation (289, V et VII, 1°) [S3]. Seul Saint-Martin a sa règle (« Copie »). → D8.
- **M7.11 · Le suivi des ouvertures n'est pas décidé.** Un pixel de suivi dans un e-mail demande le consentement ; l'exemption pour mesurer la délivrabilité ne vaut que pour un e-mail demandé ou lié à un service demandé, et seulement pour la date de la dernière ouverture, jamais l'heure, l'adresse IP ou le navigateur (délibération n° 2026-042 et questions-réponses du 22/07/2026) [S9]. → D8, Q7.4.
- **M7.12 · Les preuves d'exonération n'ont pas de liste.** `preuves_operation.type` est un texte libre. Le BOFiP liste les preuves d'export (certification électronique de sortie, exemplaire 3 du DAU visé, CN23 et preuve de dépôt postal, document de transport, déclaration d'importation à destination) [S5] ; le règlement liste les deux familles de preuves du transport intracommunautaire, et fixe le contenu et le délai de la déclaration écrite de l'acquéreur : au plus tard le dixième jour du mois qui suit la livraison [S4] ; cahier/4 · R11 le posait comme une question. → D9, complément de cahier/4 · R11.
- **M7.13 · La détaxe n'a ni seuil, ni bordereau de plusieurs tickets, ni limite au visa.** La livraison au voyageur n'est exonérée que si sa valeur globale TTC dépasse le montant fixé par arrêté et si les biens quittent l'Union avant la fin du troisième mois qui suit celui de la livraison ; tabac manufacturé et approvisionnement commercial exclus (CGI, 262, I, 2°) [S3]. Le seuil de 100 € s'apprécie selon les sources le même jour ou sur trois jours dans le même commerce [S12]. Un bordereau peut regrouper plusieurs achats ; `bordereaux_detaxe` n'en désigne qu'un. → D10, complément de cahier/4 · R2.
- **M7.14 · L'état récapitulatif des ventes dans l'Union n'existe pas.** Toute société identifiée à la TVA dépose un état récapitulatif de ses livraisons intracommunautaires et de ses services autoliquidés par des clients d'un autre État membre, par client et par mois (CGI, 289 B) ; sans lui, la livraison intracommunautaire perd son exonération (262 ter, I, 1°, deuxième alinéa) [S3]. Les douanes reçoivent ces états chaque mois [S11]. Rien n'en parle. → D11.
- **M7.15 · Monnaie et langue des documents.** Une facture peut s'exprimer dans toute monnaie si la TVA est en euros, au dernier taux de la Banque centrale européenne (CGI, 289, IV, et 266, 1 bis) [S3, S6] ; rédigée dans une langue étrangère, l'administration peut en exiger une traduction (289, IV) [S3] ; le français est obligatoire dans l'offre et les factures à un consommateur (loi n° 94-665, art. 2) [S10]. La règle dit seulement « l'euro y est la monnaie, comme partout dans PILIQI », et `devis.devise` existe. → Q7.7, Q7.8, C5.

### 3.2 Besoins des professionnels

- **M7.16 · Modèles de devis.** Un artisan refait souvent le même devis. Rien ne permet de partir d'un devis existant. → Q7.3.
- **M7.17 · Versions d'un devis.** Le client demande un changement ; l'établissement veut garder ce qu'il a envoyé et ce que le client a accepté. La règle modifie le devis en place. → Q7.1.
- **M7.18 · Rappeler un devis sans réponse.** La liste 006 montre « X € à relancer » sous « Expirent sous 7 jours », sans aucun geste qui relance un devis. → Q7.2, F7.8.
- **M7.19 · Devis signé en ligne.** Décidé, jamais dessiné : la page du client n'existe pas dans la maquette. → N7.1.
- **M7.20 · Envoi groupé.** Envoyer d'un coup les factures du mois. Rien ne le permet ; les plafonds d'e-mails le bornent. → Q7.6.
- **M7.21 · Suivi des envois.** Savoir qu'un e-mail est parti, à qui, quand, avec quel PDF, s'il a été remis ou refusé, et pourquoi. Aucune liste ni section ne le montre ; seule une notification dit l'échec. → N7.2, D8, Q7.4.
- **M7.22 · Copie d'un envoi.** Recevoir une copie de ce qu'on a envoyé ; mettre le comptable en copie. Le cabinet ne voit aucun devis et lit les pièces dans son espace (`cabinets.md`). → Q7.5.
- **M7.23 · Factures en devise.** Un client suisse ou américain demande un prix en francs suisses ou en dollars. → Q7.7.
- **M7.24 · Dossier de preuves par vente.** Tout ce qui prouve une vente exonérée, au même endroit, avec la pièce. La règle ne garde que des références. → N7.4, Q7.9.
- **M7.25 · Rappel des preuves manquantes.** L'« À faire » de l'établissement n'a pas de groupe des preuves ni des visas ; celui de l'espace de la société a un compte tiré au hasard dans la maquette. → N7.5, E7.9.
- **M7.26 · Liste des ventes dans l'Union pour les déclarations.** Le comptable remplit l'état récapitulatif et la déclaration européenne de services à la main. → N7.9, D11.
- **M7.27 · Textes des e-mails.** Ni l'envoi, ni le rappel d'un devis, ni la relance n'ont un texte qu'on lit avant l'envoi ; 027 ne montre ni le texte des relances ni leur historique. → N7.3, E7.5.
- **M7.28 · Réglages par défaut des devis.** Validité par défaut, conditions de paiement par défaut, médiateur : 025 n'a que le délai de paiement et le dépannage. → E7.4, D2.

| Besoin | Partie qui le porte | Ce que la partie 7 lui prépare |
|---|---|---|
| Paiement en ligne de la facture née d'un devis | 23 | Le lien de paiement part avec l'e-mail de la facture (N7.3) ; un devis ne se paie jamais en ligne. |
| Devis de chantier, situations, retenue de garantie, attestation de TVA des travaux | 8 | Le devis porte l'assurance et la mention certifiée ; la transformation d'un devis de chantier passe par les situations. |
| Facture électronique, réception, circuit international, Monaco | 9 | L'envoi par e-mail ne remplace jamais la transmission par SUPER PDP quand elle est due (D8). |
| Guichet unique OSS et IOSS | Lot après l'étape 14 | Le cumul des ventes à distance (N7.8) et la nature « vente à distance » ; aucune vente au-delà du seuil. |
| Déclaration statistique des échanges de biens (EMEBI) | Limite connue | La liste des livraisons intracommunautaires (N7.9) sans les codes de nomenclature ni la masse (D11). |
| Document administratif électronique (DAE) des produits soumis à accise | Limite connue | Les preuves de l'export et de l'intracommunautaire, sans le DAE (D9). |
| Signature électronique qualifiée d'un devis | Limite connue | Signature simple de la page du lien, prouvée par ses traces (D3). |
| Taux de transformation des devis, chiffre en attente | 11 | `totaux_devis_jour` (M7.50). |
| Téléchargement des devis, des preuves et des envois par période | 11 (014, 053, 108) | Les preuves et les envois ont leur uuid et leur date (M7.40). |
| Données des destinataires d'e-mails et des signataires | 21 | Liste des données de la page du lien, de la rétractation et des envois (section 9). |

### 3.3 Écrans et états

- **M7.29 · La page du lien du devis n'est pas dessinée.** Lecture, acceptation, refus, rétractation, accusé de réception, lien remplacé, retiré, devis expiré, société en lecture seule. → N7.1.
- **M7.30 · La fiche d'un devis (code seul) est incomplète.** Ni « Modifier », ni « Supprimer le brouillon », ni « Émettre » pour un devis remis en main propre, ni historique des envois, ni acompte, ni « Dupliquer », ni état « Rétracté », ni la date et le signataire d'une acceptation notée. → E7.2, N7.2.
- **M7.31 · Les fenêtres « Envoyer par e-mail » (devis, facture, avoir) n'ont ni aperçu, ni copie, ni état, et celle de l'avoir n'envoie rien.** → E7.2, E7.6, E7.7, F7.6.
- **M7.32 · Aucune liste des envois et des relances.** → N7.2.
- **M7.33 · Les preuves d'une facture ne se voient nulle part.** Ni section, ni « Noter une preuve », ni « Annuler », ni statut. → N7.4.
- **M7.34 · Aucune liste des preuves et visas à suivre.** → N7.5.
- **M7.35 · La détaxe n'a aucun écran.** Ni bordereau, ni visa, ni annulation, ni remboursement sur la fiche du ticket (marque G10 du plan L24). → N7.6.
- **M7.36 · La régularisation à 150 jours n'a pas d'écran.** → N7.7.
- **M7.37 · Le cumul des ventes à distance et la liste des ventes dans l'Union n'ont pas d'écran dans l'espace de la société.** → N7.8, N7.9.
- **M7.38 · 066 a perdu les champs du dépannage, et ses natures ne suivent pas les règles.** Le formulaire actif (`pgVenteForm('devis')`, app-vente.js) remplace celui d'app-etab.js : plus de lieu de l'intervention, de « signé chez le client » ni de « Devis gratuit » ou « payant ». → F7.1, F7.3, E7.3.
- **M7.39 · Les états de la société ne sont pas dits pour le client.** Société suspendue, résiliée ou révoquée, établissement fermé : le client peut-il encore accepter ou se rétracter ? L'accusé de réception d'une rétractation est-il un « e-mail au client » interdit ? → D4, C6, N7.1.

### 3.4 Pour le lot du code

Ce que le code de PILIQI devra créer, en plus du plan (lots L21, L24, L25 et L27). Rien ne s'ajoute à la base JavaScript de la maquette, qui est arrêtée. Chaque table d'un établissement utilise `BelongsToEtablissement` ; chaque référence vers une table d'un établissement est une clé composée vers l'unicité (`etablissement_id`, `id`) ; chaque table nouvelle ou changée entre dans `php artisan app:verifier-isolation`.

**Principe commun des devis, des envois et des preuves.** Chaque devis, réponse, rétractation, envoi, preuve, bordereau et visa :
- a un `uuid` tiré au hasard, seule désignation qui sort de la base (`isolation-et-lectures.md`, C3 de l'étude de la partie 6) ;
- se relit dans l'établissement actif, par son uuid, avant toute écriture, avec son client et le document qu'il désigne (protocole, point 2) ;
- s'écrit en ajout seul quand il prouve quelque chose (réponse, rétractation, envoi, preuve, annulation, visa) : rien ne s'efface, une erreur s'annule par une ligne tracée ;
- garde `cree_par` et `cree_par_nom` figés, ou, pour un geste du client sur la page du lien, le nom tapé et l'instant ;
- inscrit chaque geste au journal des événements de l'établissement et, pour les réglages et les preuves, au journal d'audit.

| Repère | Table ou colonne | Ce qui manque | Isolation | Unicités | Jeton |
|---|---|---|---|---|---|
| M7.40 | `liens_des_devis`, `reponses_des_devis`, `envois_documents`, `preuves_operation`, `annulations_preuve_operation`, `visas_detaxe`, `annulations_bordereau_detaxe` | Colonne `uuid` (extension de C3 de l'étude de la partie 6, qui l'a déjà pour `devis` et `bordereaux_detaxe`). | Existante | `uuid` unique dans toute la base | — |
| M7.41 | `devis` | `numerote_le` (instant de la première émission, D1) ; `emis_le` remis à vide au retour en brouillon, le numéro gardé ; `client_fige` (nom, adresse, statut, pays, au jour de l'émission) ; `delai_execution` ou `date_execution` (D2) ; `signe_hors_etablissement`, `signe_le` (jour), `intervention_urgente` (D5) ; `sans_retractation_motif` (liste fermée : `biens_personnalises`, `reparation_urgente`, `service_date_fixe`, D4) ; `client_petit_professionnel` (C4) ; `statut` augmenté de `retracte` (D4) et, selon Q7.1, `remplace` avec `remplace_devis_id` (clé composée) ; `devise` retirée ou contrainte à `EUR` (C5). | Existante ; (`etablissement_id`, `remplace_devis_id`) → `devis` | (`etablissement_id`, `numero`) existante ; (`etablissement_id`, `remplace_devis_id`) unique | Celui de l'émission |
| M7.42 | `reponses_des_devis` | `lien_du_devis_id` nullable ; `mode` (`en_ligne`, `notee`) avec contrainte : lien exigé si et seulement si `en_ligne` ; `forme` pour une réponse notée (`signe_dans_l_etablissement`, `signe_hors_etablissement`, `courrier`, `e_mail`, `oral`) ; `repondu_le` (jour, pour une réponse notée) ; `signataire` (nom du client, jamais le membre) ; `piece_id` (fichier reçu, clé composée) ; `note_par`, `note_par_nom` (D6). | Existante ; (`etablissement_id`, `piece_id`) → fichiers reçus | Une réponse en vigueur par devis : unique partielle (`etablissement_id`, `devis_id`) tant qu'aucune version ne la remplace | Celui de la réponse (M7.51) |
| M7.43 | `retractations_devis` (nouvelle, D4) | id, uuid, `etablissement_id`, `devis_id`, `lien_du_devis_id` (nul si notée par l'établissement), `mode` (`en_ligne`, `notee`), `nom_prenom`, `identification_contrat` (texte figé), `moyen_accuse` (adresse e-mail), `contenu` (texte figé), `recue_le` (instant UTC), `accuse_envoi_id` (clé composée vers `envois_documents`), `note_par`, `note_par_nom`. Ajout seul. | `BelongsToEtablissement` ; clés composées vers `devis`, `liens_des_devis`, `envois_documents` | (`etablissement_id`, `devis_id`) | Celui du formulaire de la page (M7.51) |
| M7.44 | `envois_documents` | La référence polymorphe (`document_type`, `document_id`) ne peut pas être une clé composée (protocole, point 2) : une colonne nullable par document (`devis_id`, `facture_id`, `avoir_id`, `recu_paiement_id`, `retractation_id`), chacune clé composée, et une contrainte « exactement une » ; `uuid` ; `jeton` ; `empreinte_pdf` (SHA-256 du PDF joint ou de la version du devis vue par le lien) et `pdf_envoye_id` (copie gardée dix ans) ; `identifiant_fournisseur` (message-id) ; `etat_remise` (`en_attente`, `accepte_par_le_fournisseur`, `remis`, `refuse`, `en_echec`) et `remise_le` ; `copie_a` (selon Q7.5) ; `lot_id` (selon Q7.6) ; `envoye_par_nom` ; `nature` augmentée de `rappel_devis`, `confirmation_acceptation`, `accuse_retractation`. | Clés composées vers chaque document | (`etablissement_id`, `jeton`) ; l'unicité existante par niveau de relance garde son rôle sur `facture_id` | Celui de l'envoi |
| M7.45 | `preuves_operation` | `type` en liste fermée par nature (D9), contrainte de base ; `famille` (`transport`, `autre_element`, `declaration_acquereur`, `sortie_douane`, `debarquement`) ; `fichier_id` (selon Q7.9) ; `date_document` jamais après le jour de la saisie ; unicité contre le doublon. | Existante ; (`etablissement_id`, `fichier_id`) → fichiers reçus | (`etablissement_id`, `facture_id`, `type`, `reference`) parmi les preuves non annulées | Celui de la preuve (M7.51) |
| M7.46 | `etats_preuves_factures` (nouvelle) | Une ligne par facture qui attend des preuves, jamais dans `factures`, qui ne change plus après l'émission : id, `etablissement_id`, `facture_id`, `statut` (`a_fournir`, `incomplete`, `prouvee`, `regularisee`), `raison` (ce qui manque, en clair), `rappel_le` et `limite_le` (31e et 150e jours, calendrier de l'établissement), `declaration_acquereur_avant` (le 10 du mois qui suit, D9) ; créée dans la transaction de l'émission, mise à jour dans celle de chaque preuve, de chaque annulation et de la régularisation : l'« À faire » la lit sans parcourir les documents (`developpement.md`, vitesse). | `BelongsToEtablissement` ; (`etablissement_id`, `facture_id`) → `factures` | (`etablissement_id`, `facture_id`) | Ceux de la preuve, de l'annulation et de l'émission |
| M7.47 | `bordereaux_detaxe` et `bordereaux_detaxe_tickets` (nouvelle) | Le bordereau désigne un ou plusieurs tickets du même établissement (D10) : table de liaison (`etablissement_id`, `bordereau_id`, `facture_id`), clés composées ; `montant_ttc` figé (somme des tickets) ; `visa_limite_le` (fin du troisième mois qui suit le mois du premier achat) ; `uuid` (M6.31). | `BelongsToEtablissement` ; clés composées vers `bordereaux_detaxe` et `factures` | (`etablissement_id`, `numero`) ; un ticket dans un seul bordereau non annulé (unique partielle) | Celui du bordereau (M7.51) |
| M7.48 | `visas_detaxe` | Contrainte : date du visa au plus tôt celle du dernier ticket, au plus tard `visa_limite_le` et le jour de la saisie (D10) ; déclencheur existant gardé. | Existante | Existante (un visa par bordereau) | Existant (« visa ») |
| M7.49 | `totaux_ventes_ue_mois` (nouvelle, D11) | id, `etablissement_id`, `mois`, `client_id`, `numero_tva_client` (figé), `nature` (`livraison_intracommunautaire`, `prestation_autoliquidee`, `vente_a_distance`), `montant_ht` en centimes, `regularisations_ht` ; tenue dans la transaction de chaque émission et de chaque avoir. N7.8 et N7.9 la lisent. | `BelongsToEtablissement` ; (`etablissement_id`, `client_id`) → `clients` | (`etablissement_id`, `mois`, `client_id`, `nature`, `numero_tva_client`) | Ceux de l'émission et de l'avoir |
| M7.50 | `totaux_devis_jour` (nouvelle) | id, `etablissement_id`, `jour`, nombre et TTC des devis émis, acceptés, refusés, expirés, rétractés, transformés ; tenue à chaque changement d'état. 006 et la partie 11 la lisent. | `BelongsToEtablissement` | (`etablissement_id`, `jour`) | — |
| M7.51 | Jetons | La liste fermée de `paiements-et-avoirs.md` porte l'émission de devis, l'envoi, le visa et le remboursement de la détaxe ; elle ne porte ni la réponse notée par l'établissement, ni le retrait d'un lien, ni la rétractation, ni le rappel d'un devis, ni la note d'une preuve, son annulation, la note d'un bordereau et son annulation. Les ajouter est un complément de la règle, à soumettre à l'éditeur avec les questions. La réponse et la rétractation du client sur la page du lien portent le jeton à usage unique de leur formulaire. | — | — | Voir le tableau des gestes |
| M7.52 | Tâches planifiées | Voir la liste ci-dessous. | Chaque tâche filtre par établissement | — | — |
| M7.53 | `app:verifier-isolation` | Voir la liste ci-dessous. | — | — | — |
| M7.54 | Concurrence | Voir la liste ci-dessous. | — | — | — |

`consultations_vies` est déjà traitée par M4.41 et M4.45 de l'étude de la partie 4 : rien de plus ici.

**Gestes de la partie 7 : ceux que le plan a déjà et ceux à y ajouter.** Chacun a sa garde, son jeton quand il écrit, et son entrée au journal des événements ou au journal d'audit ; la note dit « déjà au plan » quand un lot de L21 à L27 l'a :

| Geste | Écran | Jeton | Note |
|---|---|---|---|
| `devis.creer`, `devis.modifier` | 066, E7.2 | non (brouillon) ; l'émission en a un | Déjà au plan L25. Modifier un devis envoyé avant sa validité avertit (D7) ; un devis accepté ne se modifie pas (C1, Q7.1). |
| `devis.supprimer_brouillon` | E7.2 | non | Seul un brouillon jamais numéroté (règle existante) ; garde `devis.update`. |
| `devis.emettre` (remis en main propre ou imprimé) | E7.2 | oui (« émission de devis ») | D1 : numéro, date d'émission, PDF ; refus avant la validation de la société et sans régime de TVA. |
| `devis.envoyer` | E7.2, N7.3 | oui (« émission de devis » au premier envoi, « envoi ») | Déjà au plan L25 et L27. Garde `devis.envoyer` au moment du départ (`comptes-et-equipe.md`). |
| `devis.rappeler` | E7.2 | oui (M7.51) | Selon Q7.2 ; même lien, une fois par jour au plus. |
| `devis.reponse.noter` (acceptation ou refus) | E7.2 | oui (M7.51) | D6 ; garde `devis.envoyer`. |
| `devis.lien.retirer` | E7.2 | oui (M7.51) | Avertit avant la fin de la validité (D7). |
| `devis.retractation.noter` | E7.2 | oui (M7.51) | D4 : une rétractation reçue par courrier ou par e-mail. |
| `devis.dupliquer`, `devis.nouvelle_version` | E7.2 | non (brouillon) | Selon Q7.3 et Q7.1. |
| `devis.transformer` | E7.2 | oui (« émission ») | Déjà au plan L25 ; refusé pour un devis rétracté ou remplacé. |
| `lien.lire`, `lien.telecharger_pdf` | N7.1 | non (lecture) | Seul devis du lien (`isolation-et-lectures.md`) ; PDF selon C2. |
| `lien.accepter`, `lien.refuser` | N7.1 | jeton du formulaire | Déjà au plan L25 ; bouton de D3. |
| `lien.retracter` | N7.1 | jeton du formulaire | D4 ; accusé de réception envoyé, même société en lecture seule. |
| `document.envoyer` (facture, avoir, reçu) | E7.6, E7.7, N7.3 | oui (« envoi ») | Déjà au plan L27 ; refus « Préfère le papier » (D8). |
| `facture.relancer` | E7.6 | oui (« envoi ») | Déjà au plan L27 ; une par jour et par facture. |
| `relances.regler`, `devis.reglages` | E7.4, E7.5 | oui (réglages, M7.51) | Journal d'audit. |
| `preuve.noter`, `preuve.annuler` | N7.4 | oui (M7.51) | Déjà au plan L21 (G4) ; liste de D9. |
| `preuve.declaration.telecharger` | N7.4 | non | Modèle de la déclaration écrite de l'acquéreur, prérempli (D9). |
| `detaxe.bordereau.noter`, `detaxe.annulation` | N7.6 | oui (M7.51) | Déjà au plan L24 (G10) ; plusieurs tickets (D10). |
| `detaxe.visa.noter` | N7.6 | oui (« visa ») | Déjà au plan L24 ; bornes de D10. |
| `detaxe.rembourser` | N7.6 | oui (« remboursement de la détaxe ») | Déjà au plan L24. |
| `vente.regulariser_sans_preuve` | N7.7 | oui (« avoir » et « émission ») | Déjà au plan L21 (marque S147). |
| `ventes_ue.exporter`, `ventes_distance.consulter` | N7.8, N7.9 | non | Lecture permise de la page TVA de la société ; export inscrit au journal d'audit. |
| Onglets, filtres, aperçu d'un e-mail, aperçu du PDF déjà chargé, bulles « i » | Toutes | non | Affichage seul, sans appel au serveur ; la recherche et la page suivante appellent le serveur. |

**M7.52 · Tâches planifiées** (chacune filtre explicitement par établissement, protocole, point 2) :
- chaque nuit, au calendrier de l'établissement : un devis envoyé dont la validité est passée devient expiré (règle existante) ; son lien ne vaut plus ;
- chaque nuit : la fonctionnalité de rétractation d'un devis accepté en ligne se ferme à la fin de son délai (D4) ;
- relances automatiques (règle existante) et, selon Q7.2, rappel automatique des devis ; aucun ne part d'une société en lecture seule ni d'un établissement fermé, ni avant la validation de la société ;
- chaque nuit : `etats_preuves_factures` passe en rouge au 31e jour et propose la régularisation au 150e (dates déjà écrites, M7.46) ; une déclaration de l'acquéreur attendue après le 10 du mois passe en rouge ; un bordereau sans visa après `visa_limite_le` sort de l'« À faire » (D10) ;
- reprise des envois en échec (règle existante) ; lecture des avis de remise et de refus du fournisseur d'e-mails, rattachés par `identifiant_fournisseur` dans l'établissement de l'envoi ;
- chaque nuit : `totaux_ventes_ue_mois` et `totaux_devis_jour` comparées aux documents du jour, un écart alertant l'éditeur.

**M7.53 · `app:verifier-isolation`** : ajouter `retractations_devis`, `bordereaux_detaxe_tickets`, `etats_preuves_factures`, `totaux_ventes_ue_mois`, `totaux_devis_jour` ; vérifier les colonnes `uuid` ; vérifier qu'aucun envoi, preuve, réponse, rétractation, bordereau ou visa ne désigne un document, un client, un lien ou un fichier d'un autre établissement ; qu'aucun devis ne remplace un devis d'un autre établissement ; qu'aucun total ne compte un client d'un autre établissement.

**M7.54 · Concurrence** (groupe `concurrence`) :
- deux émissions du même devis ne prennent qu'un numéro (jeton, verrou de `sequences_documents`) ;
- l'acceptation sur la page du lien pendant que l'établissement modifie le devis : l'une passe, l'autre est refusée avec sa vraie cause ; jamais un devis modifié accepté ;
- l'acceptation en ligne et l'acceptation notée par l'établissement au même instant : une seule réponse ;
- la rétractation pendant la transformation en facture : la transformation passe et la rétractation la signale, ou la rétractation passe et la transformation est refusée ;
- deux envois du même devis : un seul lien vaut, l'autre envoi dit « remplacé par un envoi plus récent » ;
- deux relances de la même facture le même jour : une seule part ;
- deux notes de la même preuve : une seule ligne (unicité M7.45) ;
- deux visas du même bordereau : un seul (unicité existante) ; un visa pendant l'annulation du bordereau : le verrou existant les ordonne ;
- deux régularisations à 150 jours de la même facture : un seul avoir et une seule facture.

**Tests à ajouter à ceux du plan** (le plan en liste déjà pour L21, L24, L25 et L27) :
- numérotation : brouillon imprimé : « Brouillon, sans valeur d'offre », sans numéro ; premier envoi le 31/12/2027 à 23 h 30 à La Réunion : année 2028 au calendrier de La Réunion ; devis repassé en brouillon puis réémis : même numéro ; brouillon jamais numéroté supprimé : aucun trou (D1) ;
- page du lien d'un particulier : le bouton dit « Accepter le devis avec obligation de paiement » ; le PDF se télécharge avant l'acceptation (C2) ; un professionnel voit « Accepter le devis » ; la page ne montre jamais l'adresse IP ;
- rétractation : devis de services accepté en ligne le mercredi 03/03/2027 : « Renoncer au contrat ici » jusqu'au mercredi 17/03 inclus (le jour de l'acceptation ne compte pas, L. 221-19), plus le 18/03 ; délai qui finit un dimanche : prorogé au lundi ; confirmation : accusé de réception avec le contenu, la date et l'heure ; devis « Réparation urgente demandée » : aucune rétractation ; société suspendue le 10/03 : la rétractation du 12/03 passe et son accusé part (D4) ;
- hors établissement : devis signé chez le client le 03/03 : acompte refusé jusqu'au 10/03 inclus (sept jours, le jour de la signature non compté), permis le 11/03 ; case « Intervention urgente » : acompte permis le jour même ; petit professionnel coché : même règle (D5, C4) ;
- acceptation notée : date avant l'émission : refusée ; après la validité : refusée ; particulier, 1 600,00 € TTC, forme « oral » : avertissement de 1359 (D6) ;
- envoi : client « Préfère le papier » : la facture ne part pas par e-mail, le devis part ; refus du serveur du destinataire : « Refusé : adresse inconnue » sur la fiche et dans N7.2 ; aucun pixel dans le HTML de l'e-mail (D8) ;
- preuves : intracommunautaire transporté par le client le 20/03 : déclaration attendue avant le 10/04, en rouge le 11/04 ; deux CMR du même transporteur : incomplète ; « Établie par » égal au client : refusé comme second élément ; export du 01/03 sans preuve : orange jusqu'au 31/03, rouge le 01/04 (31e jour), régularisation proposée le 29/07 (150e jour) (D9) ;
- détaxe : bordereau de deux tickets de 60,00 € TTC du même jour : 120,00 € figés ; ticket de 80,00 € seul : avertissement du seuil ; achat du 15/01 : visa du 30/04 permis, du 01/05 refusé ; même bordereau sur un ticket d'un autre établissement : « Page introuvable. » (D10) ;
- ventes dans l'Union : avoir de mars sur une livraison de février : régularisation de mars, montant négatif ; client sans numéro de TVA : jamais dans l'état des livraisons (D11) ;
- isolation : un devis, un lien, une réponse, un envoi, une preuve, un bordereau, un visa d'un autre établissement n'existent pas (« Page introuvable. ») ; un lien d'un autre devis ne lit que son devis ; le cumul des ventes à distance ne se lit jamais dans un établissement ; une fiche désignée par un `id` : introuvable ;
- concurrence : M7.54 ;
- navigateur : chaque geste de N7.1 à N7.9 (et N7.10, N7.11 selon les questions), chaque fonctionnalité ajoutée aux écrans existants (E7.1 à E7.9), chaque défaut corrigé (F7.1 à F7.10).

**Ce que la partie 7 prépare pour les autres parties.** Rien de ces parties ne se code ici ; la partie 7 seulement ne leur ferme rien :
- partie 8 : un établissement « Hébergement » ou « Restauration » qui prend une réservation à date fixe n'ouvre pas de rétractation (D4, L. 221-28, 12°) ; les arrhes restent la question du complément de cahier/4 · S20 ; le devis d'un chantier garde son assurance et la mention certifiée ;
- partie 9 : la nature d'opération et le client figé du devis passent à la facture, qui décide du circuit (e-reporting « out », Monaco, Saint-Martin) ; un envoi par e-mail ne remplace jamais la transmission par SUPER PDP (D8) ;
- partie 11 : `totaux_devis_jour`, `totaux_ventes_ue_mois`, les envois et les preuves servent au tableau de bord, aux téléchargements par période et au journal des ventes ;
- partie 21 : la page du lien, la rétractation et les envois entrent dans la liste des données (nom tapé, adresse e-mail, instant, aucun pixel), avec leur durée ;
- partie 23 : le lien de paiement d'une facture née d'un devis part avec l'e-mail de la facture ; une rétractation après un paiement en ligne passe par le remboursement de Q6.1.

## 4. Décisions de droit

Chaque texte est prêt à copier dans `cahier/4-a-faire-verifier-par-un-professionnel.md`, au format de ses entrées ; le coordinateur leur donne leur numéro. Les compléments d'entrées existantes suivent, puis les lignes du tableau récapitulatif.

### Texte de D1

```markdown
## D1 · Numéroter et émettre un devis

**Question.** Quand un devis prend-il son numéro et sa date d'émission, et comment un devis remis en main propre s'émet-il ?

**Décision de Claude : un devis prend son numéro et sa date d'émission à sa première émission, par e-mail ou par le geste « Émettre » pour un devis remis en main propre ; il garde ce numéro pour toujours ; un brouillon n'a pas de numéro et son PDF le dit.**

**Pourquoi**

- Le contrat se forme par la rencontre d'une offre et d'une acceptation (code civil, 1113), et l'offre faite avec un délai ne se retire pas avant lui (1116) : le client et l'établissement doivent désigner le même document, daté.
- Aucun texte n'impose de numéroter un devis ; le numéro sert la preuve et le suivi. La série DEV, une par établissement et par année, sans trou, suit D6 de l'étude de la partie 6, qui a laissé à la partie 7 le moment de la numérotation.
- La règle « Seul un devis brouillon jamais numéroté se supprime » suppose qu'un devis repassé en brouillon garde son numéro.
- La maquette ne numérote qu'au premier envoi par e-mail : un devis imprimé et signé dans l'établissement ne se numérote jamais, et ne s'accepte pas.

**Ce que PILIQI fait**

1. « Émettre » (devis remis en main propre, imprimé ou envoyé hors de PILIQI) et « Envoyer par e-mail » numérotent un brouillon, dans la transaction qui l'émet, sous le verrou de la suite des documents de l'établissement : « DEV-MTR-2027-000123 ».
2. L'année est celle du jour de la première émission au calendrier de l'établissement ; la date d'émission est ce jour-là.
3. Le PDF d'un brouillon porte « Brouillon, sans valeur d'offre », sans numéro ni cadre « Bon pour accord ».
4. Un devis repassé en brouillon garde son numéro, perd sa date d'émission (règle existante) et prend celle de sa nouvelle émission.
5. Refus, chacun avec le message de sa règle : société non validée, régime de TVA à choisir, numéro TGCA à saisir à Saint-Martin, société en lecture seule, établissement fermé, validité déjà passée.
6. Un devis émis s'accepte ou se refuse par la page du lien ou par une réponse notée (D6), qu'il ait été envoyé par e-mail ou non.
7. Règles : à écrire dans `documents-de-vente.md` (« Devis, états » et la rubrique « Numérotation » de D6 de l'étude de la partie 6).

**Sources**

- Code civil, 1113, 1116 et 1117, lus le 10/12/2026 (codes.droit.org, édition du 29/07/2026).
- D6 de l'étude de la partie 6 ; code existant : `TypeDocument` (DEV), `DocumentNumberingService`.

**État.** Décision prise le 10/12/2026 (étude de complétude de la partie 7). Règles à compléter. Maquette à mettre à jour (« Émettre » sur la fiche d'un devis, PDF d'un brouillon). À faire confirmer : qu'un devis repassé en brouillon garde son numéro. Réponse d'un professionnel : en attente.
```

### Texte de D2

```markdown
## D2 · Ce qu'un devis à un particulier porte toujours

**Question.** Que doit porter un devis à un particulier, hors du dépannage à domicile déjà décidé, et que fait PILIQI des métiers qui ont leur propre devis réglementé ?

**Décision de Claude : un devis à un particulier porte toujours la date ou le délai d'exécution, sa durée de validité et le médiateur de la consommation de la société ; les métiers à devis réglementé deviennent des limites connues.**

**Pourquoi**

- Avant tout contrat, le professionnel donne, en l'absence d'exécution immédiate, la date ou le délai auquel il s'engage à livrer ou à exécuter (code de la consommation, L. 111-1, 3°) ; sans date convenue, il livre au plus tard trente jours après la conclusion (L. 216-1).
- Il communique les coordonnées du ou des médiateurs dont il relève, et l'adresse de leur site, notamment sur ses bons de commande (L. 616-1, R. 616-1) : un devis accepté vaut bon de commande.
- Toute prestation de services donne lieu à un devis si le client le demande (R. 111-3).
- Des arrêtés imposent un devis et ses mentions dans certains métiers : déménagement (arrêté du 27/04/2010), services à la personne (arrêté du 17/03/2015, au-delà de 100 € TTC par mois ou sur demande), location de voiture, obsèques (devis type), perte d'autonomie, audioprothèse, optique, soins dentaires, chirurgie esthétique, dépannage à domicile (arrêté du 24/01/2017, déjà dans les règles).

**Ce que PILIQI fait**

1. Un devis à un particulier exige « Date prévue de la livraison ou de la prestation » ou « Délai après l'acceptation » (en jours), l'un des deux ; le PDF imprime « Exécution prévue le … » ou « Exécution dans les … jours qui suivent votre acceptation ».
2. La validité reste exigée (règle existante) ; « Factures et devis » (025, 063) ajoute « Validité par défaut des devis », 30 jours proposés, que chaque devis peut changer.
3. L'identité de la société ajoute « Médiateur de la consommation » (nom, adresse du site) ; il s'imprime au pied de chaque devis à un particulier et sur la page du lien. Vide, l'émission d'un devis à un particulier avertit, sans refuser : « Indiquez le médiateur de la consommation de la société dans son identité : la loi impose de le donner au client (code de la consommation, L. 616-1). » ; l'« À faire » de l'espace de la société le demande au propriétaire.
4. Les devis réglementés de déménagement, des services à la personne, de location de voiture, des obsèques, de la perte d'autonomie et de la santé s'ajoutent aux limites connues, dites à la création de l'établissement d'après son code d'activité : « PILIQI n'imprime pas les mentions propres au devis de votre métier : vérifiez-les avant d'envoyer un devis. »
5. La clause « Les sommes versées d'avance sont des acomptes (code de la consommation, L. 214-1). » s'imprime sur tout devis à un particulier (complément de cahier/4 · S20 de l'étude de la partie 6).
6. Règles : à écrire dans `documents-de-vente.md` (« Devis »), `societe-et-etablissements.md` (identité, limites connues), `tableau-de-bord.md` (« À faire »).

**Sources**

- Code de la consommation, L. 111-1, L. 216-1, L. 616-1, R. 111-3, R. 616-1, lus le 10/12/2026 (codes.droit.org, édition du 20/11/2026).
- INC, « Les devis obligatoires » (tableau de 05/2019), lu ; arrêtés sectoriels lus seulement à travers lui.

**État.** Décision prise le 10/12/2026 (étude de complétude de la partie 7). Règles à compléter. Maquette à mettre à jour (066, 025, 063, identité de la société). À faire confirmer : la liste des métiers à devis réglementé, et si le médiateur doit aussi figurer sur les factures d'un particulier. Réponse d'un professionnel : en attente.
```

### Texte de D3

```markdown
## D3 · Accepter un devis en ligne : bouton, vérification et copie du devis

**Question.** Comment la page du lien d'un devis doit-elle recueillir l'acceptation d'un particulier pour que le contrat conclu en ligne soit valable ?

**Décision de Claude : l'acceptation se fait en deux temps, devis puis récapitulatif ; le bouton d'un particulier dit « Accepter le devis avec obligation de paiement » ; la page offre le PDF du devis dès la première visite et dit les étapes, la langue et la conservation.**

**Pourquoi**

- Pour un contrat conclu par voie électronique, la fonction qui valide la commande d'un consommateur porte la mention « commande avec obligation de paiement » ou une formule analogue, dénuée d'ambiguïté (code de la consommation, L. 221-14).
- L'offre faite par voie électronique met ses stipulations à disposition d'une manière qui permet leur conservation et leur reproduction, et dit les étapes, les moyens de corriger les erreurs, les langues proposées, l'archivage et l'accès au contrat archivé (code civil, 1127-1).
- Le contrat n'est valablement conclu que si le destinataire a pu vérifier le détail et le prix total, et corriger ses erreurs, avant de confirmer ; l'auteur de l'offre accuse réception sans délai par voie électronique (1127-2). Ces règles ne cèdent qu'entre professionnels qui l'ont convenu, ou pour un contrat conclu seulement par e-mail (1127-3).
- La confirmation du contrat sur support durable, avec le formulaire de rétractation, est déjà décidée (L. 221-13 ; e-mail de confirmation avec le PDF du devis accepté).
- Le nom tapé et la case « Bon pour accord » forment une signature électronique simple : elle vaut si le procédé identifie le signataire et garantit son lien avec l'acte, mais sans la présomption de fiabilité réservée à la signature qualifiée (code civil, 1366 et 1367) ; la preuve repose donc sur les traces gardées (instant, empreinte du devis, référence ACC-, journal d'audit). PILIQI n'offre pas de signature qualifiée : limite connue.

**Ce que PILIQI fait**

1. Premier temps : le devis en entier, son total TTC, « Télécharger le devis (PDF) », « Nom et prénom », la case « Bon pour accord » et, pour un particulier, la demande de commencer avant la fin du délai de rétractation (règle existante) ; bouton « Vérifier ma réponse ».
2. Second temps : le récapitulatif (devis n°, établissement, total TTC, nom tapé, choix du début) ; « Modifier ma réponse » ramène au premier temps sans rien enregistrer ; le bouton final dit « Accepter le devis avec obligation de paiement » pour un particulier, « Accepter le devis » pour un professionnel.
3. Le PDF téléchargeable est le PDF du devis tel qu'il a été envoyé, celui dont l'empreinte est gardée (voir la contradiction sur « sans PDF »).
4. Un bloc « Comment ça marche » dit les deux étapes, que la page est en français, que le devis et la réponse sont conservés dix ans par l'établissement et que le client en reçoit la copie par e-mail.
5. L'e-mail de confirmation part sans délai (règle existante) ; s'il échoue, la page le dit et donne le PDF.
6. Règles : à écrire dans `documents-de-vente.md` (« Réponse du client à un devis envoyé »).

**Sources**

- Code de la consommation, L. 221-13 et L. 221-14 ; code civil, 1127-1 à 1127-3, 1366 et 1367, lus le 10/12/2026 (codes.droit.org).

**État.** Décision prise le 10/12/2026 (étude de complétude de la partie 7). Règles à compléter. Maquette à dessiner (N7.1). À faire confirmer : que « Accepter le devis avec obligation de paiement » est la formule attendue pour un devis de prestation. Réponse d'un professionnel : en attente.
```

### Texte de D4

```markdown
## D4 · Se rétracter en ligne d'un devis accepté

**Question.** Comment un particulier qui a accepté un devis par la page du lien exerce-t-il sa rétractation, et que fait l'établissement ensuite ?

**Décision de Claude : la page du lien offre « Renoncer au contrat ici » pendant tout le délai de rétractation ; la rétractation confirmée reçoit aussitôt un accusé de réception ; le devis devient « Rétracté » ; ce que l'établissement a reçu se rend dans les quatorze jours.**

**Pourquoi**

- Pour un contrat conclu à distance au moyen d'une interface en ligne, le professionnel offre une fonctionnalité gratuite de rétractation (code de la consommation, L. 221-21, troisième alinéa, ordonnance n° 2026-2 du 05/01/2026). Elle s'appelle « renoncer au contrat ici » ou une formule analogue, se voit, reste accessible pendant tout le délai, recueille le nom et le prénom, l'identification du contrat et le moyen de recevoir l'accusé de réception, se confirme par « confirmer la rétractation », puis donne un accusé de réception sur support durable avec son contenu, sa date et son heure (D. 221-5, décret n° 2026-3 du 05/01/2026). Ces textes s'appliquent depuis le 19/06/2026.
- Le délai est de quatorze jours à compter de la conclusion pour un service, de la réception pour un bien ; le jour de départ ne compte pas, et un délai qui finit un samedi, un dimanche ou un jour férié va au premier jour ouvrable (L. 221-18, L. 221-19).
- Le professionnel rembourse tout ce qu'il a reçu dans les quatorze jours, par le même moyen de paiement, sauf accord exprès (L. 221-24) ; un service commencé à la demande expresse du client se paie au prorata, et rien n'est dû sans cette demande (L. 221-25).
- Il n'y a pas de rétractation pour des biens faits selon les spécifications du client ou nettement personnalisés, une réparation urgente à domicile demandée par le client, ni une prestation d'hébergement, de restauration ou de loisirs à date fixe (L. 221-28, 3°, 8° et 12°) ; le client en est informé (L. 221-5, 10°).
- PILIQI ne sait pas si le devis a été négocié à distance ou dans l'établissement : la règle donne déjà le droit de rétractation à tout particulier qui répond par le lien ; la fonctionnalité suit le même choix.

**Ce que PILIQI fait**

1. Après l'acceptation en ligne d'un particulier, la page du lien montre « Renoncer au contrat ici » jusqu'à la fin du délai : quatorze jours après le jour de l'acceptation pour un devis sans bien ; pour un devis qui porte un bien, quatorze jours après la date de la livraison de la facture née du devis, la fonctionnalité restant ouverte tant que cette facture n'existe pas ; un délai qui finit un samedi, un dimanche ou un jour férié du territoire de l'établissement va au jour ouvrable suivant.
2. Le formulaire recueille « Nom et prénom » (prérempli du nom tapé à l'acceptation), le devis (numéro et date, figés), « Adresse e-mail où recevoir l'accusé de réception » ; il dit ce qui est dû si le client a demandé de commencer avant la fin du délai ; bouton « Confirmer la rétractation ».
3. Aussitôt : la rétractation s'enregistre une seule fois (jeton du formulaire) ; l'accusé de réception part à l'adresse donnée, avec le contenu de la déclaration, la date et l'heure de son envoi à l'heure du territoire de l'établissement ; la page montre « Rétractation reçue le … à … » et l'accusé.
4. Le devis devient « Rétracté » ; il ne se transforme plus ; l'établissement en est prévenu ; l'« À faire » dit : « Émettez l'avoir de la rétractation » si une facture est née du devis ; « Rendez au client les … € reçus, avant le JJ/MM (code de la consommation, L. 221-24). » s'il a payé, par le remboursement de Q6.1 de l'étude de la partie 6, dont l'option b est contraire à la loi dans ce cas.
5. Une rétractation reçue par courrier ou par e-mail se note sur la fiche du devis (« Noter une rétractation » : date de réception, pièce), avec les mêmes suites.
6. Un devis marqué « Pas de droit de rétractation » (« Biens faits selon vos spécifications ou personnalisés », « Réparation urgente à votre domicile, demandée par vous », « Prestation à une date fixée : hébergement, restauration ou loisirs ») imprime, sur la page et le PDF, « Vous n'avez pas de droit de rétractation pour ce devis (code de la consommation, L. 221-28, 3°) » ou son point, et n'offre pas la fonctionnalité.
7. Société suspendue, résiliée ou révoquée, établissement fermé : la page n'accepte plus de réponse (« Ce devis ne peut plus être accepté en ligne. Contactez l'établissement. ») ; la rétractation reste ouverte et son accusé part, obligation qui survit, comme les preuves d'exonération ; la règle « plus aucun e-mail aux clients » doit le permettre (C6).
8. Règles : à écrire dans `documents-de-vente.md` (« Réponse du client à un devis envoyé »), `paiements-et-avoirs.md`, `societe-et-etablissements.md` (ce qui continue en lecture seule), `emails-audit-fichiers.md`.

**Sources**

- Code de la consommation, L. 221-5, L. 221-18, L. 221-19, L. 221-21, L. 221-24, L. 221-25, L. 221-28, D. 221-5, lus le 10/12/2026 (codes.droit.org, édition du 20/11/2026).
- Date d'application du 19/06/2026 : résumée (fiches de la DGCCRF et articles de cabinets d'avocats, directive (UE) 2023/2673).

**État.** Décision prise le 10/12/2026 (étude de complétude de la partie 7). Règles à compléter. Maquette à dessiner (N7.1, fiche du devis). À faire confirmer : que la fonctionnalité doit rester ouverte jusqu'à la livraison d'un bien que PILIQI ne voit pas ; que les jours fériés sont ceux du territoire de l'établissement ; que l'accusé de réception part pendant une suspension. Réponse d'un professionnel : en attente.
```

### Texte de D5

```markdown
## D5 · Devis signé hors de l'établissement : aucun paiement pendant sept jours

**Question.** Que fait PILIQI d'un devis qu'un particulier signe chez lui, hors du seul dépannage à domicile ?

**Décision de Claude : tout devis à un particulier peut être marqué « Signé hors de l'établissement », avec la date de la signature ; il imprime le droit de rétractation et la demande de commencer avant la fin du délai ; PILIQI refuse tout encaissement lié à ce devis avant la fin du septième jour qui suit la signature, sauf une intervention urgente demandée par le client.**

**Pourquoi**

- Un contrat conclu dans un lieu qui n'est pas celui où le professionnel exerce habituellement, en présence des deux parties, est un contrat hors établissement (code de la consommation, L. 221-1, 2°) : un artisan chez son client, un vendeur à domicile.
- Le professionnel remet un exemplaire daté du contrat, signé sur papier, ou sur support durable avec l'accord du client, avec le formulaire de rétractation (L. 221-9) ; il recueille sur papier ou sur support durable la demande de commencer avant la fin du délai (L. 221-25).
- Il ne peut recevoir aucun paiement ni aucune contrepartie, sous quelque forme que ce soit, avant sept jours à compter de la conclusion (L. 221-10), sauf, entre autres, des travaux d'entretien ou de réparation urgents à domicile, expressément demandés par le client, dans la limite des pièces et travaux strictement nécessaires (4°). La sanction est de deux ans d'emprisonnement et 150 000 € d'amende (L. 242-7).
- Une réparation urgente ainsi demandée n'ouvre pas de rétractation (L. 221-28, 8°).
- Les mêmes règles valent pour un professionnel de cinq salariés au plus, pour un contrat hors de son activité principale (L. 221-3).

**Ce que PILIQI fait**

1. La case « Signé hors de l'établissement (chez le client) » s'offre sur tout devis à un particulier, et à un client professionnel marqué « Cinq salariés au plus, achat hors de son activité principale » ; elle remplace la case « signé chez le client » du seul dépannage.
2. Cochée, le PDF imprime, sur une page à part, le droit de rétractation de quatorze jours, son formulaire type et la demande de commencer avant la fin du délai, avec un cadre pour la signature du client.
3. La date de la signature se note avec l'acceptation (D6) ; elle est au plus tôt celle de l'émission, au plus tard le jour de la saisie.
4. Jusqu'à la fin du septième jour qui suit la signature, au calendrier de l'établissement, PILIQI refuse tout paiement lié au devis : acompte, part encaissée de « Émettre et encaisser » de la facture née du devis, paiement de cette facture ; la facture s'émet sans paiement. Message : « Ce devis a été signé hors de l'établissement le JJ/MM : la loi interdit de recevoir un paiement avant le JJ/MM (code de la consommation, L. 221-10). »
5. La case « Intervention urgente demandée par le client (pièces et travaux strictement nécessaires) » lève ce refus et la rétractation ; le PDF imprime « Réparation urgente demandée par le client : pas de droit de rétractation (code de la consommation, L. 221-28, 8°). »
6. Exemple : devis de cuisine signé chez le client le mercredi 03/03/2027 : acompte refusé jusqu'au 10/03 inclus, permis le 11/03 ; fuite d'eau réparée en urgence le 03/03 avec la case cochée : facture émise et encaissée le jour même.
7. Les autres exceptions de L. 221-10 (abonnement à un quotidien, services à la personne agréés à exécution successive, réunions à domicile) ne s'offrent pas : limite connue.
8. Règles : à écrire dans `documents-de-vente.md` (« Devis »), `paiements-et-avoirs.md` (« Acompte », « Paiements et avoirs ») ; complément de cahier/4 · S20.

**Sources**

- Code de la consommation, L. 221-1, L. 221-3, L. 221-9, L. 221-10, L. 221-25, L. 221-28, L. 242-7, lus le 10/12/2026 (codes.droit.org, édition du 20/11/2026).

**État.** Décision prise le 10/12/2026 (étude de complétude de la partie 7). Règles à compléter. Maquette à mettre à jour (066, fiche du devis, N6.8 de l'étude de la partie 6). À faire confirmer : le décompte des sept jours (le jour de la signature non compté, comme L. 221-19 le fait pour la rétractation) ; qu'un chèque remis à la signature et encaissé au huitième jour reste interdit. Réponse d'un professionnel : en attente.
```

### Texte de D6

```markdown
## D6 · Noter la réponse du client hors de la page du lien

**Question.** Comment l'établissement enregistre-t-il un devis accepté ou refusé sur papier, par courrier, par e-mail ou de vive voix ?

**Décision de Claude : « Noter l'acceptation » demande la forme, la date, le nom du signataire et, au choix, le document signé ; PILIQI refuse une acceptation après la validité et avertit qu'un accord de plus de 1 500 € avec un particulier se prouve par écrit.**

**Pourquoi**

- Le contrat est conclu dès que l'acceptation parvient à l'offrant (code civil, 1121) ; l'offre devient caduque à la fin de son délai (1117).
- L'acte qui porte sur une somme au-delà du montant fixé par décret (1 500 €) se prouve par écrit contre un particulier (1359), sauf impossibilité ou usage (1360) ; entre commerçants, la preuve est libre.
- Un contrat hors établissement exige l'exemplaire signé (code de la consommation, L. 221-9, D5).
- La maquette note le nom du membre comme signataire et « — » comme référence : la preuve de l'accord du client manque.

**Ce que PILIQI fait**

1. « Noter l'acceptation » s'offre sur tout devis émis, ni refusé, ni expiré, ni transformé, ni rétracté, à qui peut envoyer un devis.
2. Champs : « Forme » (signé dans l'établissement, signé hors de l'établissement, reçu par courrier, reçu par e-mail, accord oral) ; « Date de l'acceptation », au plus tôt la date d'émission, au plus tard le jour de la saisie et la fin de la validité ; « Nom du signataire », obligatoire ; « Document signé » (fichier, facultatif, contrôlé comme tout fichier reçu).
3. Après la validité : « La validité de ce devis est passée : l'offre est caduque. Émettez un nouveau devis. »
4. Particulier, devis de plus de 1 500,00 € TTC, forme « accord oral » ou sans document : avertissement, sans refus : « Au-delà de 1 500 €, un accord avec un particulier se prouve par écrit (code civil, art. 1359). Gardez le devis signé. »
5. La fiche montre « Accepté le … par [signataire] — noté par [membre] le … » ; le lien du devis devient caduc ; la réponse s'écrit une seule fois, en ajout seul, avec le jeton du geste.
6. « Noter le refus » demande la date et un motif facultatif.
7. Règles : à écrire dans `documents-de-vente.md` (« Devis, états »).

**Sources**

- Code civil, 1117, 1121, 1359 et 1360, lus le 10/12/2026 (codes.droit.org, édition du 29/07/2026) ; montant de 1 500 € (décret n° 80-533 modifié) résumé.

**État.** Décision prise le 10/12/2026 (étude de complétude de la partie 7). Règles à compléter. Maquette à mettre à jour (fenêtre « Accepter » de la fiche du devis, F7.4). À faire confirmer : le montant du décret, et qu'un document signé doit rester facultatif. Réponse d'un professionnel : en attente.
```

### Texte de D7

```markdown
## D7 · Retirer ou changer une offre avant la fin de sa validité

**Question.** L'établissement peut-il retirer le lien d'un devis ou le modifier avant la date de validité qu'il a lui-même fixée ?

**Décision de Claude : PILIQI le laisse faire, mais l'avertit, garde la trace et dit au client que l'offre est retirée ; un devis accepté ne se change plus seul.**

**Pourquoi**

- L'offre ne peut être rétractée avant l'expiration du délai fixé par son auteur ; la rétractation empêche la conclusion du contrat, mais engage la responsabilité extracontractuelle de son auteur (code civil, 1116).
- Un contrat formé ne se modifie que du consentement mutuel des parties (1193) et tient lieu de loi (1103).
- Bloquer serait plus dur que la loi, qui laisse retirer l'offre en assumant sa responsabilité.

**Ce que PILIQI fait**

1. « Retirer le lien » ou « Modifier » sur un devis envoyé dont la validité court demandent une confirmation : « Le client avait jusqu'au JJ/MM pour accepter ce devis. Le retirer avant engage la responsabilité de l'établissement (code civil, art. 1116). » ; motif facultatif ; journal des événements.
2. Le client qui ouvre l'ancien lien lit « Ce devis a été retiré par l'établissement le JJ/MM. » ou « Ce devis a été remplacé par un envoi plus récent. », jamais un refus sans cause.
3. Un devis accepté ne se modifie pas : un changement passe par une nouvelle version que le client accepte (Q7.1) ; la contradiction avec la règle actuelle est C1.
4. Règles : à écrire dans `documents-de-vente.md` (« Devis, états », « Réponse du client à un devis envoyé »).

**Sources**

- Code civil, 1103, 1116 et 1193, lus le 10/12/2026 (codes.droit.org, édition du 29/07/2026).

**État.** Décision prise le 10/12/2026 (étude de complétude de la partie 7). Règles à compléter. Maquette à mettre à jour (fiche du devis, N7.1). À faire confirmer : qu'un avertissement suffit. Réponse d'un professionnel : en attente.
```

### Texte de D8

```markdown
## D8 · Envoyer un document par e-mail : accord du client, preuve de l'envoi, aucun pistage

**Question.** Un client doit-il accepter de recevoir ses factures par e-mail, que garde PILIQI pour prouver un envoi, et peut-il savoir si l'e-mail a été ouvert ?

**Décision de Claude : l'accord du client est tacite et se retire par une case de sa fiche ; chaque envoi garde le PDF envoyé, son empreinte et l'avis de remise du fournisseur d'e-mails ; aucun pixel ni lien de pistage.**

**Pourquoi**

- La transmission et la mise à disposition d'une facture électronique sont soumises à l'acceptation du destinataire (CGI, art. 289, VI, jusqu'au 31/12/2026, puis l'article du CIBS qui le reprend) ; l'administration admet une acceptation tacite.
- L'origine, l'intégrité et la lisibilité de la facture sont assurées de son émission à la fin de sa conservation (289, V) ; une facture sur papier ou en PDF s'appuie sur une piste d'audit fiable (289, VII, 1°) : la caisse sécurisée et le registre signé de l'établissement la tiennent.
- Un pixel de suivi dans un e-mail demande le consentement du destinataire ; la seule exemption mesure la délivrabilité d'un e-mail demandé, par la date de la dernière ouverture, jamais l'heure, l'adresse IP ni le navigateur (CNIL, délibération n° 2026-042 du 12/03/2026 et questions-réponses du 22/07/2026). Montrer à l'établissement qu'un client a ouvert sa facture n'est pas mesurer la délivrabilité.
- À Saint-Martin, le PDF envoyé porte « Copie » (règle existante).

**Ce que PILIQI fait**

1. Le premier e-mail d'une facture à un client dit : « Vous recevez vos factures par e-mail. Si vous préférez les recevoir sur papier, dites-le à [établissement]. »
2. La fiche du client a la case « Préfère recevoir ses factures sur papier », datée, inscrite au journal des événements ; cochée, « Envoyer par e-mail » d'une facture ou d'un avoir est refusé (« Ce client a demandé ses factures sur papier. Imprimez-la et remettez-la-lui. »), et la relance part sans le PDF ; un devis et un reçu partent toujours.
3. Chaque envoi garde le destinataire, l'objet, le message, l'instant, le membre, le PDF joint (copie gardée dix ans, comme le document) et son empreinte, l'identifiant du message chez le fournisseur et l'état de remise : « Envoyé », « Remis au serveur du destinataire », « Refusé : adresse inconnue » ou « En échec » avec sa cause.
4. Aucun pixel, aucun lien de pistage, aucune mesure d'ouverture ; l'état vient des seuls avis du fournisseur d'e-mails.
5. Un envoi ne part pas avant la validation de la société, dans une société en lecture seule, depuis un établissement fermé, ni d'un membre qui a perdu son accès ou son droit (règles existantes), hors l'accusé de réception d'une rétractation (D4, C6).
6. Un envoi par e-mail ne remplace jamais la transmission par la plateforme agréée quand elle est due (partie 9).
7. Règles : à écrire dans `emails-audit-fichiers.md` (« E-mails »), `catalogue.md` (fiche du client), `documents-de-vente.md`.

**Sources**

- CGI, art. 289, V à VII, lu le 10/12/2026 (codes.droit.org, édition du 21/11/2026).
- BOI-TVA-DECLA-30-20-30-10 (acceptation tacite) : résumé, à travers des extraits de recherche.
- CNIL, questions-réponses du 22/07/2026 sur les pixels dans les courriers électroniques, lues ; délibération n° 2026-042 résumée.

**État.** Décision prise le 10/12/2026 (étude de complétude de la partie 7). Règles à compléter. Maquette à mettre à jour (fiche du client, fenêtres « Envoyer par e-mail », N7.2). À faire confirmer : qu'un accord tacite suffit pour un particulier ; l'article du CIBS qui reprend 289, VI au 01/01/2027. Réponse d'un professionnel : en attente.
```

### Texte de D9

```markdown
## D9 · Preuves d'exonération : liste fermée, déclaration de l'acquéreur, statut gardé à côté de la facture

**Question.** Quelles preuves PILIQI propose-t-il pour chaque vente exonérée, quand la déclaration de l'acquéreur est-elle due, et comment l'« À faire » sait-il ce qui manque ?

**Décision de Claude : une liste fermée de preuves par nature d'opération, la déclaration de l'acquéreur attendue avant le 10 du mois qui suit la livraison, avec un modèle prérempli, et un statut de preuve gardé à côté de la facture, qui ne change pas.**

**Pourquoi**

- La livraison intracommunautaire est présumée prouvée par deux éléments non contradictoires de deux parties indépendantes : deux du premier groupe (lettre de voiture CMR signée, connaissement, lettre de transport aérien, facture du transporteur), ou un du premier et un du second (assurance ou paiement bancaire du transport, document officiel d'une autorité publique, récépissé d'entreposage dans l'État d'arrivée) ; quand l'acquéreur transporte, il remet en plus une déclaration écrite au plus tard le dixième jour du mois qui suit la livraison, avec sa date, ses nom et adresse, la quantité et la nature des biens, la date et le lieu d'arrivée, l'immatriculation du moyen de transport et l'identification de qui reçoit les biens (règlement d'exécution (UE) n° 282/2011, art. 45 bis).
- L'export se prouve par la certification électronique de sortie, l'exemplaire 3 du DAU visé, le CN23 et la preuve de dépôt pour un envoi postal, ou, à défaut, le document de transport jusqu'à destination ou la déclaration d'importation à destination (BOI-TVA-CHAMP-30-30-10-10, § 140 à § 330).
- La facture d'une livraison intracommunautaire ou d'un service autoliquidé se fait au plus tard le 15 du mois qui suit (CGI, art. 289, I, 3).
- L'« À faire » ne doit lire que des totaux et des états gardés, jamais tous les documents (`developpement.md`).

**Ce que PILIQI fait**

1. « Noter une preuve » propose la liste de la nature de la facture :
   - export vers un territoire tiers (Royaume-Uni hors de l'Irlande du Nord, Suisse, Guyane, Mayotte, Saint-Barthélemy, Saint-Pierre-et-Miquelon compris) et livraison vers un autre territoire français : « Certification de sortie (MRN) », « Exemplaire 3 du DAU visé par la douane », « Déclaration CN23 et preuve de dépôt postal », « Document de transport jusqu'à destination », « Déclaration d'importation à destination » ;
   - livraison intracommunautaire : transport (« Lettre de voiture CMR signée », « Connaissement », « Lettre de transport aérien », « Facture du transporteur ») ; autre élément (« Assurance du transport », « Paiement bancaire du transport », « Document officiel d'une autorité publique », « Récépissé d'entreposage dans l'État d'arrivée ») ; « Déclaration écrite de l'acquéreur » ;
   - expédition hors de Saint-Martin : « Document de transport », « Document de débarquement ou d'importation à destination ».
2. Statut gardé dans une ligne à part pour chaque facture (la facture émise ne change jamais), changé dans la transaction de chaque preuve et de chaque annulation : « Prouvée » (export : une preuve de sortie, ou un document de transport et une déclaration d'importation ; intracommunautaire : la règle des deux éléments et, quand l'acquéreur transporte, sa déclaration ; Saint-Martin : les deux documents), sinon « Incomplète » ou « À fournir », puis « Régularisée » après la régularisation à 150 jours.
3. Livraison intracommunautaire transportée par l'acquéreur : l'« À faire » attend sa déclaration avant le 10 du mois qui suit la date de la livraison, en rouge le 11 ; « Télécharger le modèle de déclaration », prérempli (facture, client, biens et quantités, adresse de livraison), en français et en anglais, laisse au client la date d'arrivée, l'immatriculation et la signature.
4. Une preuve porte son type, sa référence, sa date (au plus tard le jour de la saisie), « Établie par » et, selon Q7.9, sa pièce.
5. Les produits soumis à accise (alcools, tabacs, produits énergétiques) expédiés hors de France circulent sous un document administratif électronique (DAE), que PILIQI ne fait pas : limite connue, dite à la création de l'établissement d'après son code d'activité.
6. Règles : à écrire dans `territoires-et-ventes-hors-de-france.md` (« Preuves d'export et de livraison »), `societe-et-etablissements.md` (limites connues) ; complément de cahier/4 · R11 et de cahier/4 · D11.

**Sources**

- Règlement d'exécution (UE) n° 282/2011, art. 45 bis (règlement (UE) 2018/1912), lu le 10/12/2026 (EUR-Lex).
- BOI-TVA-CHAMP-30-30-10-10, § 140 à § 380, lu le 10/12/2026.
- CGI, art. 289, I, 3, lu le 10/12/2026 (codes.droit.org).

**État.** Décision prise le 10/12/2026 (étude de complétude de la partie 7). Règles à compléter. Maquette à dessiner (N7.4, N7.5). À faire confirmer : la règle de complétude d'un export sans certification de sortie ; qu'un modèle bilingue convient. Réponse d'un professionnel : en attente.
```

### Texte de D10

```markdown
## D10 · Détaxe : bordereau de plusieurs tickets, seuil, limite du visa

**Question.** Un bordereau de détaxe peut-il couvrir plusieurs tickets, que fait PILIQI sous le seuil, et jusqu'à quand un visa se note-t-il ?

**Décision de Claude : un bordereau désigne un ou plusieurs tickets du même établissement ; PILIQI avertit sous 100,01 € TTC sans refuser ; le visa se note au plus tard à la fin du troisième mois qui suit le mois de l'achat ; passé ce jour sans visa, la vente reste à la TVA française et sort de l'« À faire ».**

**Pourquoi**

- La livraison à un voyageur qui n'a ni domicile ni résidence habituelle dans l'Union est exonérée si les biens quittent l'Union avant la fin du troisième mois qui suit celui de la livraison, si leur valeur globale TTC dépasse le montant fixé par arrêté, et hors tabac manufacturé et approvisionnement commercial (CGI, art. 262, I, 2°).
- Le seuil est de 100 € TTC ; la douane l'apprécie sur les achats du même jour dans le même commerce, Bercy Infos sur trois jours consécutifs : les sources se contredisent, et la circulaire du 24/04/2026 n'a pas pu être lue.
- Un bordereau se crée dans PABLO, hors de PILIQI, et peut regrouper plusieurs achats du voyageur.

**Ce que PILIQI fait**

1. « Noter le bordereau » sur la fiche d'un ticket propose d'y ajouter d'autres tickets du même établissement, des trois derniers jours, entièrement payés, sans bordereau ; le bordereau garde le TTC total, figé.
2. Total de 100,00 € TTC ou moins : « Le seuil de la détaxe est de plus de 100 € TTC. Vérifiez que le bordereau est accepté. », sans refus.
3. Le visa se note une fois par bordereau (règle existante), à une date au plus tôt celle du dernier ticket, au plus tard le jour de la saisie et la fin du troisième mois qui suit le mois du premier ticket ; au-delà : « Le visa devait être obtenu avant le JJ/MM : la vente reste à la TVA française. »
4. Le lendemain de cette date, sans visa, le bordereau sort de l'« À faire » ; la fiche du ticket dit « Sans visa dans le délai : la vente reste à la TVA française ».
5. Un numéro de bordereau est unique dans l'établissement ; un ticket n'est que dans un bordereau non annulé.
6. Règles : à écrire dans `territoires-et-ventes-hors-de-france.md` (« Détaxe ») ; complément de cahier/4 · R2.

**Sources**

- CGI, art. 262, I, 2°, lu le 10/12/2026 (codes.droit.org, édition du 21/11/2026).
- Douane, « La détaxe en France pour les touristes » ; Bercy Infos, « Achats en détaxe » : résumés à travers des extraits de recherche ; circulaire du 24/04/2026 non lue (portail de secours de la douane, deux essais le 10/12/2026).

**État.** Décision prise le 10/12/2026 (étude de complétude de la partie 7). Règles à compléter. Maquette à dessiner (N7.6). À faire confirmer : le seuil sur un jour ou sur trois jours, et le mois de départ du délai pour un bordereau de plusieurs jours. Réponse d'un professionnel : en attente.
```

### Texte de D11

```markdown
## D11 · Ventes dans l'Union : état récapitulatif et déclaration européenne de services

**Question.** PILIQI aide-t-il la société à déposer l'état récapitulatif de ses livraisons intracommunautaires et de ses services autoliquidés ?

**Décision de Claude : PILIQI prépare chaque mois, dans l'espace de la société, la liste par client et par numéro de TVA de ces opérations, avoirs compris, téléchargeable ; il ne la dépose jamais ; la déclaration statistique reste une limite connue.**

**Pourquoi**

- Toute société identifiée à la TVA dépose un état récapitulatif des clients à qui elle a livré des biens exonérés vers un autre État membre, et un état des clients à qui elle a fourni des services dont ils sont redevables de la taxe dans leur État ; chacun donne le numéro de TVA de la société, celui du client, le montant total par client du mois et les régularisations du mois où elles sont notifiées (CGI, art. 289 B).
- Sans état récapitulatif complet, la livraison intracommunautaire perd son exonération, sauf justification (art. 262 ter, I, 1°, deuxième alinéa).
- Les douanes reçoivent ces états chaque mois, en ligne ; la déclaration statistique des échanges de biens demande des codes de nomenclature et des masses que PILIQI n'a pas.

**Ce que PILIQI fait**

1. La page « Ventes dans l'Union » de l'espace de la société (N7.9), pour un mois : deux listes, « Livraisons intracommunautaires » et « Services autoliquidés par le client », une ligne par numéro de TVA du client, avec le montant HT du mois et les avoirs du mois en régularisation négative. Un client au n° XI (Irlande du Nord) n'entre que dans la liste des livraisons ; une vente à distance à un particulier n'entre dans aucune.
2. Une facture compte au mois de sa date ; un avoir au mois de son émission.
3. Téléchargement en CSV et XLSX (règles des exports, `emails-audit-fichiers.md`) ; chaque téléchargement s'inscrit au journal d'audit.
4. Le 1er de chaque mois, l'« À faire » de l'espace de la société dit, à qui y voit la TVA de la société, sans montant : « Ventes dans l'Union de [mois] : déposez l'état récapitulatif sur le site des douanes. » quand le mois en compte.
5. Elle lit `totaux_ventes_ue_mois`, jamais les documents ; elle ne s'ouvre qu'à qui voit la TVA de la société (le propriétaire, l'administrateur de tous les établissements et le comptable, `charges-et-tva.md`) ; c'est une lecture nouvelle hors de l'établissement, à ajouter à la liste de `isolation-et-lectures.md` : la liste, par client et par mois, des ventes dans l'Union de tous les établissements de la société, sur la page « Ventes dans l'Union », jamais dans un établissement.
6. Limites connues : PILIQI ne dépose rien ; la déclaration statistique (EMEBI) et les ventes faites hors de PILIQI restent à la société.
7. Règles : à écrire dans `territoires-et-ventes-hors-de-france.md`, `charges-et-tva.md` (page TVA), `isolation-et-lectures.md` (lecture permise), `societe-et-etablissements.md` (limites connues).

**Sources**

- CGI, art. 262 ter et 289 B, lus le 10/12/2026 (codes.droit.org, édition du 21/11/2026).
- Douane, état récapitulatif TVA, EMEBI et déclaration européenne de services : résumés (date de dépôt du dixième jour ouvrable du mois qui suit, non confirmée).

**État.** Décision prise le 10/12/2026 (étude de complétude de la partie 7). Règles à compléter. Maquette à dessiner (N7.9). À faire confirmer : le mois de rattachement d'une livraison facturée après le 15 du mois qui suit ; le format attendu par le site des douanes. Réponse d'un professionnel : en attente.
```

### Complément de cahier/4 · R11 (à ajouter à l'entrée existante)

- **Ce que PILIQI fait, nouveau point :** « Quand l'acquéreur transporte, sa déclaration écrite est attendue au plus tard le dixième jour du mois qui suit la livraison ; elle porte sa date, les nom et adresse de l'acquéreur, la quantité et la nature des biens, la date et le lieu de leur arrivée, l'immatriculation du moyen de transport et l'identification de qui a reçu les biens ; PILIQI en donne un modèle prérempli et l'attend dans l'« À faire » (D9 de l'étude de la partie 7). »
- **Ce sur quoi repose la décision, à compléter par :** « Règlement d'exécution (UE) n° 282/2011, art. 45 bis, relu le 10/12/2026 (EUR-Lex, version du règlement (UE) 2018/1912) ; CGI, art. 262 ter, I, 1°, lu mot pour mot le 10/12/2026 (codes.droit.org). »
- **Questions au professionnel, à compléter par :** « Réponse lue à la première question : le délai est bien le dixième jour du mois qui suit la livraison. Le modèle de déclaration, prérempli en français et en anglais, convient-il ? »
- **État, à compléter par :** « Complétée le 10/12/2026 (étude de complétude de la partie 7). »

### Complément de cahier/4 · R2 (à ajouter à l'entrée existante)

- **Ce que PILIQI fait, nouveaux points :** « Un bordereau désigne un ou plusieurs tickets du même établissement, des trois derniers jours ; PILIQI avertit sans refuser sous 100,01 € TTC ; le visa se note au plus tard à la fin du troisième mois qui suit celui du premier ticket ; ensuite, sans visa, la vente reste à la TVA française et sort de l'« À faire » (D10 de l'étude de la partie 7). »
- **Ce sur quoi repose la décision, à compléter par :** « CGI, art. 262, I, 2°, c et d, lu le 10/12/2026 ; circulaire de la douane du 24/04/2026 non lue (portail de secours). »
- **Questions au professionnel, à compléter par :** « Le seuil de 100 € s'apprécie-t-il sur un jour ou sur trois jours dans le même commerce ? Pour un bordereau de plusieurs jours, le délai du visa part-il du premier ou du dernier achat ? »
- **État, à compléter par :** « Complétée le 10/12/2026 (étude de complétude de la partie 7). »

### Complément de cahier/4 · S20 (à ajouter à l'entrée existante)

- **Ce que PILIQI fait, nouveau point :** « Pour un devis signé hors de l'établissement, aucun acompte ni aucun paiement n'est reçu avant la fin du septième jour qui suit la signature, sauf une intervention urgente demandée par le client (code de la consommation, L. 221-10 et L. 242-7 ; D5 de l'étude de la partie 7). »
- **Questions au professionnel, à compléter par :** « Un chèque remis à la signature et encaissé après sept jours est-il une contrepartie interdite ? »
- **État, à compléter par :** « Complétée le 10/12/2026 (étude de complétude de la partie 7). »

### Complément de cahier/4 · D10 (à ajouter à l'entrée existante)

- **Ce que PILIQI fait, nouveau point :** « La page « Ventes à distance dans l'Union » de l'espace de la société (N7.8 de l'étude de la partie 7) montre, à qui y voit la TVA de la société, le cumul de l'année précédente et de l'année en cours, la case datée du propriétaire et son historique, dans la lecture déjà permise par `isolation-et-lectures.md` ; elle lit `totaux_ventes_ue_mois`. »
- **Questions au professionnel, à compléter par :** « Une vente à distance compte-t-elle au seuil à la date de sa facture, ou à celle de la livraison ? »
- **État, à compléter par :** « Complétée le 10/12/2026 (étude de complétude de la partie 7). »

### Complément de cahier/4 · D11 (à ajouter à l'entrée existante)

- **Ce que PILIQI fait, nouveau point :** « Une expédition hors de Saint-Martin se prouve par deux documents de la liste fermée : « Document de transport », puis « Document de débarquement ou d'importation à destination » ; une livraison vers un autre territoire français, par les preuves de l'export (D9 de l'étude de la partie 7). »
- **État, à compléter par :** « Complétée le 10/12/2026 (étude de complétude de la partie 7). »

### Lignes du tableau récapitulatif

```markdown
| D1 | Numéroter et émettre un devis | Numéro et date à la première émission, par e-mail ou « Émettre » ; numéro gardé ; brouillon « sans valeur d'offre » | `documents-de-vente.md` | Décision prise le 10/12/2026 ; règles et maquette à mettre à jour ; réponse en attente |
| D2 | Mentions d'un devis à un particulier | Date ou délai d'exécution, validité, médiateur ; métiers à devis réglementé en limites connues | `documents-de-vente.md`, `societe-et-etablissements.md`, `tableau-de-bord.md` | Décision prise le 10/12/2026 ; liste des métiers à confirmer ; réponse en attente |
| D3 | Accepter un devis en ligne | Deux temps ; « Accepter le devis avec obligation de paiement » ; PDF dès la première visite ; étapes, langue, conservation | `documents-de-vente.md` | Décision prise le 10/12/2026 ; maquette à dessiner ; réponse en attente |
| D4 | Se rétracter en ligne | « Renoncer au contrat ici » pendant le délai ; accusé de réception ; « Rétracté » ; rendre dans les quatorze jours ; exclusions de L. 221-28 | `documents-de-vente.md`, `paiements-et-avoirs.md`, `societe-et-etablissements.md`, `emails-audit-fichiers.md` | Décision prise le 10/12/2026 ; maquette à dessiner ; réponse en attente |
| D5 | Devis signé hors de l'établissement | Case sur tout devis à un particulier ; aucun paiement avant la fin du septième jour, sauf urgence demandée | `documents-de-vente.md`, `paiements-et-avoirs.md` | Décision prise le 10/12/2026 ; décompte à confirmer ; réponse en attente |
| D6 | Réponse notée par l'établissement | Forme, date, signataire, document signé ; caduque après la validité ; avertissement au-delà de 1 500 € | `documents-de-vente.md` | Décision prise le 10/12/2026 ; maquette à mettre à jour ; réponse en attente |
| D7 | Retirer ou changer une offre | Permis avec avertissement et trace ; client informé ; devis accepté jamais changé seul | `documents-de-vente.md` | Décision prise le 10/12/2026 ; règles à mettre à jour (C1) ; réponse en attente |
| D8 | Envoi par e-mail | Accord tacite, case « Préfère le papier » ; PDF, empreinte et avis de remise gardés ; aucun pistage | `emails-audit-fichiers.md`, `catalogue.md`, `documents-de-vente.md` | Décision prise le 10/12/2026 ; article du CIBS à relire ; réponse en attente |
| D9 | Preuves d'exonération | Liste fermée par nature ; déclaration de l'acquéreur avant le 10 du mois qui suit, modèle prérempli ; statut gardé à côté de la facture ; DAE en limite connue | `territoires-et-ventes-hors-de-france.md`, `societe-et-etablissements.md` | Décision prise le 10/12/2026 ; maquette à dessiner ; réponse en attente |
| D10 | Détaxe | Bordereau de plusieurs tickets ; avertissement sous le seuil ; visa avant la fin du troisième mois | `territoires-et-ventes-hors-de-france.md` | Décision prise le 10/12/2026 ; circulaire non lue ; réponse en attente |
| D11 | Ventes dans l'Union | Liste mensuelle par client et numéro de TVA, avoirs compris, téléchargeable, jamais déposée ; lecture permise à qui voit la TVA de la société ; EMEBI en limite connue | `territoires-et-ventes-hors-de-france.md`, `charges-et-tva.md`, `isolation-et-lectures.md`, `societe-et-etablissements.md` | Décision prise le 10/12/2026 ; date de dépôt à confirmer ; réponse en attente |
```

## 5. Questions pour l'éditeur

Neuf choix de produit. Le droit est tranché en section 4. Chaque question nomme l'écran qu'elle change ; l'option a est mon choix par défaut, qui s'applique si l'éditeur ne répond pas autrement.

### Q7.1 · Changer un devis déjà envoyé ou accepté : le modifier, ou en faire une nouvelle version ?

**Écran changé.** La fiche d'un devis (E7.2), 006 (filtre « Remplacé »), la page du lien (N7.1).

**Le contexte.**
- La règle : « Modifier un devis envoyé ou accepté le repasse en brouillon et efface son acceptation. »
- Un devis accepté est un contrat ; il ne se change que d'un commun accord (code civil, 1193 ; C1). Retirer une offre avant sa validité engage l'établissement (1116 ; D7).
- Aujourd'hui, rien ne garde le PDF de ce qui a été envoyé : après une modification, l'établissement ne peut plus montrer ce que le client a reçu ni ce qu'il a accepté.

**Les options.**
- **a. Recommandée : une nouvelle version.** Un devis émis ne se modifie plus. « Nouvelle version » en fait un brouillon, qui prend à son émission un nouveau numéro de la série et imprime « Remplace le devis n° … du … ». L'ancien, envoyé, devient « Remplacé » et son lien le dit ; l'ancien, accepté, reste accepté jusqu'à ce que le client accepte la nouvelle version, qui le fait passer à « Remplacé ». Un acompte garde toujours le devis qu'il a payé, imprimé sur sa facture ou son reçu ; la facture née de la version acceptée déduit aussi les acomptes des versions qu'elle remplace, par la chaîne `remplace_devis_id`.
  - Conséquences : deux phrases de la règle changent ; `remplace_devis_id` ; la transformation ne vise que la version acceptée en vigueur ; chaque version garde son PDF ; rien d'enregistré ne se réécrit.
- **b. Garder la modification en place, mais garder chaque envoi.** Le devis repasse en brouillon comme aujourd'hui ; chaque envoi garde son PDF et son empreinte ; l'acceptation reste dans l'historique, jamais effacée, et le devis modifié doit être accepté de nouveau.
  - Conséquences : moins de numéros ; la fiche montre plusieurs PDF pour un même numéro ; le client peut recevoir deux devis différents sous le même numéro.
- **c. Un indice de version sous le même numéro** (« DEV-MTR-2027-000123-2 »).
  - Conséquences : la forme des numéros de D6 de l'étude de la partie 6 change pour les seuls devis.

### Q7.2 · Rappeler au client un devis sans réponse ?

**Écran changé.** La fiche d'un devis (E7.2), 006 (tuile « Expirent sous 7 jours »), 025 et 063 selon l'option.

**Le contexte.**
- 006 montre « X € à relancer » sans aucun geste qui relance un devis (F7.8).
- Le lien vaut jusqu'à la fin de la validité ; un nouvel envoi rend le précédent caduc.
- Un devis demandé par le client n'est pas de la prospection : le rappeler reste dans la relation demandée.

**Les options.**
- **a. Recommandée : « Rappeler au client », à la main.** Sur un devis envoyé sans réponse, à partir du troisième jour qui suit l'envoi et jusqu'à la fin de la validité, une fois par jour au plus ; même lien, qui reste valable ; message modifiable ; compté dans les plafonds d'e-mails.
  - Conséquences : nature d'envoi `rappel_devis` ; jeton ; la tuile garde « à relancer » et mène aux devis concernés.
- **b. Comme a, plus un rappel automatique sept jours avant la fin de la validité**, réglé dans « Factures et devis », décoché par défaut.
  - Conséquences : une tâche planifiée de plus ; le rappel automatique ne part pas à un devis déjà rappelé ce jour-là.
- **c. Aucun rappel.**
  - Conséquences : la tuile devient « X € expirent sous 7 jours ».

### Q7.3 · Partir d'un devis existant ?

**Écran changé.** La fiche d'un devis (E7.2) ; N7.10 selon l'option b.

**Le contexte.**
- Un artisan refait souvent les mêmes devis (une salle de bain, un entretien de chaudière).
- Les prix d'une ligne suivent la fiche du produit ou du service, et seuls certains membres peuvent les changer.

**Les options.**
- **a. Recommandée : « Dupliquer ».** Sur tout devis, même refusé ou expiré, un nouveau brouillon reprend les lignes et les quantités, au prix d'aujourd'hui de chaque fiche ; un prix changé à la main ne se reprend que pour qui peut fixer le prix d'un service ; le client se choisit de nouveau.
  - Conséquences : aucun nouvel écran ; aucun prix ancien ne revient en douce.
- **b. Des modèles nommés** (« Entretien chaudière »), gérés dans l'établissement (N7.10).
  - Conséquences : une table de modèles, un écran, des droits pour les gérer.
- **c. Rien.**

### Q7.4 · Que montrer du suivi d'un envoi ?

**Écran changé.** La section « Envois » des fiches et N7.2.

**Le contexte.**
- D8 : aucun pixel ni lien de pistage, faute de consentement ; seul l'avis du fournisseur d'e-mails dit si le message a été remis ou refusé.
- La page du lien d'un devis est demandée par le client ; noter qu'il l'a ouverte servirait à l'établissement, pas à la délivrabilité ; la CNIL n'a pas traité ce cas.

**Les options.**
- **a. Recommandée : l'état de remise seulement.** « Envoyé », « Remis au serveur du destinataire », « Refusé » ou « En échec », avec la cause.
  - Conséquences : rien de plus à dire dans la politique de confidentialité ; l'établissement ne sait pas si le client a lu.
- **b. Plus « Lien ouvert le JJ/MM »** pour un devis : la date de la première ouverture de la page du lien, jamais l'heure, dite sur la page et dans la politique de confidentialité.
  - Conséquences : une colonne ; une phrase de plus dans les pages légales ; un risque d'interprétation de la CNIL.

### Q7.5 · Une copie de l'envoi ?

**Écran changé.** Les fenêtres « Envoyer par e-mail » (N7.3, E7.2, E7.6, E7.7).

**Le contexte.**
- Le cabinet ne voit aucun devis et lit les pièces de la société dans son espace (`cabinets.md`) : une copie au comptable par e-mail ferait sortir un document de PILIQI pour rien.
- Les plafonds d'e-mails comptent chaque destinataire.

**Les options.**
- **a. Recommandée : « M'envoyer une copie ».** Une case, qui met en copie cachée l'adresse de connexion du membre qui envoie ; jamais le cabinet.
  - Conséquences : une colonne ; la copie compte dans les plafonds.
- **b. Comme a, plus « Copie à »**, une adresse libre de plus.
  - Conséquences : une donnée personnelle de plus à garder ; un document qui peut partir à n'importe qui.
- **c. Aucune copie.**

### Q7.6 · Envoyer plusieurs factures d'un coup ?

**Écran changé.** 007 (liste des factures, partie 6) ; N7.11 selon l'option b.

**Le contexte.**
- Plafonds : 60 e-mails par heure et par membre, 200 par établissement.
- Les relances automatiques existent déjà pour les factures dues.

**Les options.**
- **a. Recommandée : non.** Chaque document s'envoie de sa fiche.
- **b. « Envoyer la sélection »** : jusqu'à 20 factures émises jamais envoyées, chacune à l'adresse de son client, chacune son envoi et son jeton ; ceux qui ne partent pas (client sans adresse, « Préfère le papier », plafond atteint) sont listés (N7.11).
  - Conséquences : un geste de liste, un écran, un lot d'envois.

### Q7.7 · Des devis et des factures dans une autre monnaie que l'euro ?

**Écran changé.** Avec l'option b : 066, 067, les fiches et les PDF.

**Le contexte.**
- La loi permet une facture dans toute monnaie, la TVA étant donnée en euros au dernier taux de la Banque centrale européenne du jour de son exigibilité (CGI, art. 289, IV, et 266, 1 bis ; BOI-TVA-DECLA-30-20-20-10, § 380 à § 400).
- La règle de l'éditeur : « l'euro y est la monnaie, comme partout dans PILIQI » ; la colonne `devis.devise` existe pourtant (C5).

**Les options.**
- **a. Recommandée : l'euro seul.** La colonne `devise` disparaît ; un client étranger reçoit un devis en euros.
- **b. Montants dans une autre monnaie, TVA en euros.** Choix de la monnaie sur le devis et la facture ; taux de la BCE gardé et figé ; total de la TVA en euros.
  - Conséquences : une table des taux, la monnaie dans la facture électronique, l'encaissement en devise et l'écart de change : une partie entière.

### Q7.8 · Des documents dans une autre langue ?

**Écran changé.** Avec l'option b : les PDF, la page du lien, les e-mails.

**Le contexte.**
- Le français est obligatoire dans l'offre et les factures à un consommateur (loi n° 94-665, art. 2) ; entre professionnels, une autre langue est admise, l'administration pouvant exiger une traduction (CGI, art. 289, IV ; BOI-TVA-DECLA-30-20-20-10, § 420 et § 430).
- Un client allemand ou américain lit mal un devis en français.

**Les options.**
- **a. Recommandée : le français seul.** Seul le modèle de déclaration de l'acquéreur (D9) est en français et en anglais.
- **b. Français et anglais** pour un client établi hors de France : chaque libellé du PDF, de la page du lien et des e-mails, en anglais sous le français ; les lignes restent comme saisies.
  - Conséquences : un catalogue de libellés en deux langues, des tests de mise en page.

### Q7.9 · Joindre la pièce à une preuve d'exonération ?

**Écran changé.** N7.4 et N7.6.

**Le contexte.**
- La règle garde les références des preuves, pas les pièces.
- Un contrôle demande les documents eux-mêmes ; les fichiers reçus ont déjà leurs contrôles, leur antivirus et leur conservation de dix ans (`emails-audit-fichiers.md`).

**Les options.**
- **a. Recommandée : une pièce facultative par preuve**, PDF ou image, contrôlée comme tout fichier reçu, gardée dix ans, ouverte par qui voit la facture.
  - Conséquences : `fichier_id` sur `preuves_operation` ; le dossier d'une vente se télécharge d'un geste.
- **b. Les références seules** (règle actuelle).
  - Conséquences : rien à coder ; les pièces restent hors de PILIQI.

## 6. Écrans nouveaux à dessiner, analyse des écrans existants et défauts à proposer

Les écrans nouveaux suivent le style des images acceptées des modules 1 et 2 : cartes à icône, chiffres mis en avant, puces d'état (« Envoyé », « Accepté », « Rétracté », « Remis », « Refusé », « Prouvée », « Incomplète », « À fournir », « En attente du visa », « Visé »), filtres en pastilles, menu « ⋯ », peu de texte, explications dans les bulles « i », indigo dans le panneau d'un établissement, vert dans l'espace de la société. La page du lien d'un devis, publique, porte l'identité de l'établissement qui envoie, jamais les couleurs du panneau. Les messages entre guillemets entrent au catalogue. Un geste qui ne change que l'affichage n'appelle jamais le serveur.

Accès commun : aucun compte d'un cabinet, aucun expert-comptable déclaré n'ouvre un écran de cette partie dans un établissement d'un client (`cabinets.md`) ; ils lisent les pièces depuis le dossier du client (partie 14). Une société non validée, un régime de TVA à choisir, un numéro TGCA à saisir à Saint-Martin refusent toute émission et tout envoi avec le message de leur règle. Une société suspendue, résiliée ou révoquée, un établissement fermé ou cédé lisent tout, ne vendent plus, n'envoient plus d'e-mail aux clients, mais notent encore les preuves d'exonération et les visas, et la page du lien garde la rétractation (D4). Aucun écran ne désigne une ligne par son `id`, seulement par son uuid.

### N7.1 · « Votre devis » (partie 7, page publique du lien d'un devis)

- **Accès.** Le lien secret de l'envoi, sans connexion ; la page ne lit que le devis de ce lien (`isolation-et-lectures.md`) ; ses formulaires portent un jeton à usage unique.
- **Contenu.**
  - En-tête : nom, adresse et identité de l'établissement et de la société, comme sur le PDF ; « Devis n° … du … », « Valable jusqu'au … ».
  - Le devis en entier, comme son PDF (règle existante), avec la date ou le délai d'exécution et le médiateur (D2).
  - « Télécharger le devis (PDF) », le PDF tel qu'envoyé (D3, C2).
  - Pour un particulier : le droit de rétractation de quatorze jours et le lien du formulaire type, ou « Vous n'avez pas de droit de rétractation pour ce devis (code de la consommation, L. 221-28, 3°) » (D4).
  - Bloc « Comment ça marche » : deux étapes, page en français, conservation dix ans, copie par e-mail (D3).
  - Premier temps : « Nom et prénom », case « Bon pour accord », pour un particulier la case « Je demande que la prestation commence avant la fin du délai de rétractation » ; boutons « Vérifier ma réponse » et « Refuser le devis » (motif facultatif).
  - Second temps : récapitulatif ; « Modifier ma réponse » ; « Accepter le devis avec obligation de paiement » (particulier) ou « Accepter le devis » (professionnel).
  - Après l'acceptation : « Devis accepté le … à … par … », le PDF signé ; pour un particulier, « Renoncer au contrat ici » jusqu'à la fin du délai, avec sa date.
  - Rétractation : « Nom et prénom », le devis (figé), « Adresse e-mail où recevoir l'accusé de réception », ce qui est dû si la prestation a commencé à sa demande ; bouton « Confirmer la rétractation » ; puis « Rétractation reçue le … à … » et l'accusé.
- **Boutons.** « Télécharger le devis (PDF) » ; « Vérifier ma réponse » ; « Modifier ma réponse » ; « Accepter le devis avec obligation de paiement » ; « Refuser le devis » ; « Renoncer au contrat ici » ; « Confirmer la rétractation ».
- **États.** Refusé : « Votre refus est enregistré. » ; expiré : « La validité de ce devis a pris fin le … : contactez l'établissement. » ; lien retiré ou remplacé : la cause de D7 ; société en lecture seule ou établissement fermé : « Ce devis ne peut plus être accepté en ligne. Contactez l'établissement. », la rétractation restant ouverte ; délai passé : « Le délai de rétractation a pris fin le … » ; lien inconnu : « Ce lien n'est pas valable. », sans rien d'autre ; double envoi du formulaire : la confirmation déjà enregistrée (règle existante) ; e-mail de confirmation en échec : « L'e-mail de confirmation n'a pas pu partir : téléchargez votre devis signé ci-dessous. » ; écran de téléphone : une colonne.

### N7.2 · « Envois » (partie 7, section des fiches d'un devis, d'une facture et d'un avoir, et page de l'établissement depuis 027 et 065)

- **Accès.** La section : qui voit le document. La page : le propriétaire, les responsables et qui a l'autorisation d'envoyer un devis ou une facture dans l'établissement.
- **Contenu.** Une ligne par envoi : date et heure, document (numéro), nature (« Envoi », « Rappel », « Relance 1 », « Confirmation d'acceptation », « Accusé de rétractation »), destinataire, état (« Envoyé », « Remis », « Refusé », « En échec »), cause, membre ; « Voir le PDF envoyé » (copie gardée, D8). Filtres : « En échec », « Refusés », « Relances », période.
- **Boutons.** « Renvoyer » sur un envoi refusé ou en échec (nouvel envoi, jeton) ; « Voir le PDF envoyé ».
- **États.** Aucun envoi : « Aucun e-mail n'est encore parti de cet établissement. » ; refusé : « Adresse inconnue : corrigez l'adresse sur la fiche du client, puis renvoyez. » ; plafond atteint : « Plafond d'e-mails de l'heure atteint : l'envoi partira à … ».

### N7.3 · Modèles des e-mails au client (partie 7, e-mails, avec leur aperçu dans les fenêtres d'envoi)

- **Accès.** Aperçu dans chaque fenêtre « Envoyer par e-mail » et dans 027 et 065 pour les relances.
- **Contenu.** Un modèle par nature : envoi d'un devis (le lien, la validité, sans PDF) ; rappel d'un devis (selon Q7.2) ; confirmation d'acceptation (PDF signé, rétractation, formulaire, lien « Renoncer au contrat ici ») ; accusé de rétractation (contenu, date et heure) ; envoi d'une facture, d'un avoir, d'un reçu (PDF joint, phrase « sur papier » de D8 au premier envoi, « Copie » à Saint-Martin) ; relances de chaque palier (restant dû, échéance, pénalités et 40 € pour un professionnel seulement ; après un chèque contre-passé pour le motif « Chèque impayé » de D4 de l'étude de la partie 6, « Votre chèque n° … a été rejeté le … : le montant reste dû »). Chacun porte l'identité de l'établissement, jamais un pixel ni un lien de pistage (D8), et la phrase de la politique de confidentialité (PC7.2).
- **Boutons.** Dans les fenêtres : « Aperçu » (affichage seul, sans appel au serveur, à partir du texte déjà chargé).
- **États.** Message vide : le texte du modèle ; message trop long (1 000 caractères) : refus avec le nombre de caractères.

### N7.4 · « Preuves de l'opération » (partie 7, section de la fiche d'une facture, avec les fenêtres « Noter une preuve » et « Annuler la preuve »)

- **Accès.** Facture d'export, de livraison vers un autre territoire français, de livraison intracommunautaire ou d'expédition hors de Saint-Martin, dans un établissement qui vend des articles ; lecture par qui voit la facture ; gestes par qui a l'autorisation « noter les preuves d'exonération et les bordereaux de détaxe ».
- **Contenu.**
  - Puce du statut (« Prouvée », « Incomplète », « À fournir », « Régularisée ») et, en clair, ce qui manque : « Il manque un élément d'une autre partie que le transporteur. », « Déclaration de l'acquéreur attendue avant le 10/04. » (D9).
  - Les jalons : rappel au 31e jour, régularisation au 150e (règle existante).
  - Les preuves : type, référence, date, « Établie par », notée par, pièce (Q7.9) ; une preuve annulée reste barrée, avec son motif.
  - Pour une livraison intracommunautaire transportée par l'acquéreur : « Télécharger le modèle de déclaration » (D9).
  - Fenêtre « Noter une preuve » : « Type » (liste de la nature, D9), « Référence », « Date du document », « Établie par », « Pièce » (selon Q7.9).
  - Fenêtre « Annuler la preuve » : « Motif », obligatoire.
- **Boutons.** « Noter une preuve » (jeton) ; « Annuler » (jeton) ; « Télécharger le modèle de déclaration » ; « Régulariser la vente » au 150e jour (N7.7).
- **États.** « Établie par » égal au client ou à la société pour un élément qui doit venir d'un tiers : la preuve s'enregistre, le statut reste « Incomplète » avec la raison ; même type et même référence déjà notés : « Cette preuve est déjà notée. » ; date future : « La date du document ne peut pas être après aujourd'hui. » ; société en lecture seule : les gestes restent permis.

### N7.5 · « Preuves et visas à suivre » (partie 7, page de l'établissement depuis l'« À faire »)

- **Accès.** Qui a l'autorisation de noter les preuves dans l'établissement, et qui voit ses factures.
- **Contenu.** Quatre groupes, chacun avec son compteur : « Preuves à fournir » (orange jusqu'au 30e jour, rouge ensuite), « Déclarations de l'acquéreur attendues », « Bordereaux en attente du visa » (avec la date limite, D10), « Ventes à régulariser » (150e jour). Une ligne : document, client, date, nature, ce qui manque ; elle ouvre la fiche.
- **Boutons.** Filtres en pastilles (affichage seul) ; chaque ligne ouvre sa fiche.
- **États.** Rien à suivre : « Toutes les ventes exonérées de l'établissement ont leurs preuves. » ; l'écran lit les statuts gardés (M7.46), jamais tous les documents.

### N7.6 · « Détaxe » (partie 7, section de la fiche d'un ticket, avec ses fenêtres)

- **Accès.** Ticket entièrement payé d'un établissement d'un territoire de la TVA qui vend des articles ; gestes par qui note les bordereaux ; « Rembourser la détaxe » par qui encaisse dans la caisse.
- **Contenu.**
  - Le bordereau : numéro, tickets couverts, TTC total figé, date limite du visa (D10).
  - Fenêtre « Noter le bordereau » : « N° du bordereau », « Autres tickets du bordereau » (tickets du même établissement des trois derniers jours, payés, sans bordereau) ; avertissement sous 100,01 € TTC.
  - Fenêtre « Noter le visa » : « Date du visa » ; bulle « i » sur la régularisation au mois du visa (règle existante, exemple de 1 200,00 €).
  - Fenêtre « Noter l'annulation du bordereau » : date, n° du nouveau bordereau s'il y en a un (règle existante, marque G10 du plan L24).
  - « Rembourser la détaxe » : montant, mode (règle existante).
- **Boutons.** « Noter le bordereau », « Noter le visa », « Noter l'annulation », « Rembourser la détaxe » (chacun son jeton).
- **États.** Avoir émis sur le ticket : bandeau « Annulez ce bordereau dans PABLO, puis notez l'annulation. » (règle existante) ; visa hors des bornes : message de D10 ; délai passé : « Sans visa dans le délai : la vente reste à la TVA française. » ; société suspendue : le visa se note, avec la phrase de cahier/4 · R18 ; numéro déjà noté dans l'établissement : « Ce numéro de bordereau est déjà noté. »

### N7.7 · « Régulariser la vente » (partie 7, fenêtre depuis N7.4 et N7.5 au 150e jour)

- **Accès.** Facture « À fournir » ou « Incomplète » au 150e jour ; pour un compte qui peut créer un avoir et émettre une facture.
- **Contenu.** Ce qui va se faire : un avoir sans retour en stock et une facture à la TVA française (ou à la TGCA de 4 % à Saint-Martin) au même prix TTC, ou, si le client accepte de payer la taxe en plus, au prix HT d'origine (règle existante) ; le choix entre les deux ; l'aperçu des deux montants.
- **Boutons.** « Émettre l'avoir et la facture » (jetons de l'avoir et de l'émission) ; « Annuler ».
- **États.** Une preuve notée entre-temps : « Une preuve a été notée : vérifiez le statut avant de régulariser. » ; déjà régularisée : « Cette vente est déjà régularisée par l'avoir n° … et la facture n° …. »

### N7.8 · « Ventes à distance dans l'Union » (partie 7, page de l'espace de la société)

- **Accès.** Qui voit la TVA de la société, dans l'espace de la société (lecture permise de `isolation-et-lectures.md`) ; la case datée au seul propriétaire.
- **Contenu.** Deux tuiles : cumul HT de l'année précédente et de l'année en cours, face au seuil de 10 000 € (lecture déjà permise, sans détail par établissement ni par pays) ; la case « Le seuil de 10 000 € HT des ventes à distance est dépassé » et son historique daté ; la phrase des limites (ventes hors de PILIQI, services électroniques, OSS).
- **Boutons.** « Cocher la case » (propriétaire, jeton, journal d'audit).
- **États.** Sous 8 000 € : vert ; de 8 000 € à 10 000 € : orange ; seuil dépassé : rouge, « Toute vente à distance est refusée jusqu'au 31/12/AAAA. ».

### N7.9 · « Ventes dans l'Union » (partie 7, page de l'espace de la société)

- **Accès.** Qui voit la TVA de la société : le propriétaire, l'administrateur de tous les établissements et le comptable ; lecture nouvelle hors de l'établissement, à ajouter à `isolation-et-lectures.md` (D11).
- **Contenu.** Choix du mois ; deux listes, « Livraisons intracommunautaires » et « Services autoliquidés par le client » : numéro de TVA du client, nom, montant HT du mois, régularisations ; totaux ; la phrase « PILIQI prépare cette liste ; il ne dépose ni l'état récapitulatif ni la déclaration statistique. » (D11).
- **Boutons.** « Télécharger (CSV) », « Télécharger (XLSX) » (journal d'audit).
- **États.** Mois sans opération : « Aucune vente dans l'Union ce mois-ci. » ; une facture dont le client n'a pas de numéro de TVA de l'Union n'y figure jamais.

### N7.10 · « Modèles de devis » (partie 7, page de l'établissement, seulement si Q7.3 reçoit la réponse b)

- **Accès.** Qui peut créer un devis ; la gestion des modèles, à qui peut modifier les prix des services.
- **Contenu.** Liste des modèles (nom, nombre de lignes, dernière utilisation) ; un modèle porte des lignes sans client ni date.
- **Boutons.** « Nouveau modèle », « Créer un devis depuis ce modèle », « Archiver ».
- **États.** Aucun modèle : « Enregistrez un devis comme modèle depuis sa fiche. »

### N7.11 · « Envoyer la sélection » (partie 7, fenêtre de 007, seulement si Q7.6 reçoit la réponse b)

- **Accès.** Qui peut envoyer une facture.
- **Contenu.** Les factures choisies (20 au plus), chacune avec son destinataire ; celles qui ne partiront pas, avec la raison.
- **Boutons.** « Envoyer » (un jeton par envoi) ; « Annuler ».
- **États.** Plafond atteint en cours : les envois restants attendent l'heure suivante, dit dans N7.2.

### Analyse des écrans existants (9 entrées : images 006, 025, 027, 066 et 067 vues ; 032, 045, 063 et 065 lues par leur code, qui est celui des écrans de MTR ; 3 fiches en code seul ; les écrans d'autres parties lus pour leur seule donnée)

Chaque entrée ne liste que ce qui manque à l'écran ; il ne se redessine pas (décision de l'éditeur du 09/12/2026).

**E7.1 · 006 (ECRANS 004), 032, 045 « Devis »**

- **Route et partie.** `{"v":"m","g":"MTR","t":"devis"}` (032 VIN, 045 LYO) ; partie 7.
- **Verdict.** Incomplet.
- **Ce qui manque.**
  - Les états « Rétracté » (D4) et, selon Q7.1, « Remplacé ».
  - Une colonne « Envoi » (état de remise, D8) ; le filtre « Signé hors de l'établissement » (D5).
  - Les tuiles lues dans `totaux_devis_jour` (M7.50), jamais dans tous les devis.
- **Défauts.** F7.8 ; F6.2 et F6.12 de l'étude de la partie 6 (« Magasin », encadré « Proposé »).

**E7.2 · Fiche d'un devis (code seul, `pgDevisFiche`), avec ses fenêtres « Envoyer par e-mail », « Accepter », « Transformer », « Retirer le lien »**

- **Route et partie.** `{"v":"m","g":"MTR","t":"devis","x":"<id>"}` ; partie 7 ; aucune image.
- **Verdict.** Incomplet.
- **Ce qui manque.**
  - « Modifier » avec l'avertissement de D7, « Supprimer le brouillon », « Émettre » (D1), « Dupliquer » (Q7.3), « Nouvelle version » (Q7.1), « Rappeler au client » (Q7.2).
  - « Noter l'acceptation » complète (D6), « Noter le refus », « Noter une rétractation » (D4) ; l'état « Rétracté ».
  - La case et la date « Signé hors de l'établissement », la case « Intervention urgente » (D5) ; « Encaisser un acompte » (N6.8 de l'étude de la partie 6) avec le refus des sept jours.
  - La section « Envois » (N7.2) ; dans « Envoyer par e-mail » : l'objet, l'aperçu (N7.3), « M'envoyer une copie » (Q7.5), l'état après l'envoi.
  - Le PDF d'un brouillon, marqué « Brouillon, sans valeur d'offre » (D1).
- **Défauts.** F7.4, F7.5.

**E7.3 · 066 « Créer Devis »**

- **Route et partie.** `{"v":"m","g":"MTR","t":"devis","x":"new"}` ; partie 7 (point discuté D7 de `PARTIES-ET-ECRANS.md`).
- **Verdict.** Incomplet.
- **Ce qui manque.**
  - Pour un particulier : « Date prévue » ou « Délai après l'acceptation », l'un exigé (D2) ; la validité préremplie du réglage (D2).
  - « Signé hors de l'établissement » et « Intervention urgente demandée par le client » (D5) ; « Pas de droit de rétractation » et son motif (D4).
  - Les champs du dépannage (F7.3).
- **Défauts.** F7.1, F7.2, F7.3, F7.10 ; F6.7 (phrase sur l'acompte, la même constante `INFORMATION_ACOMPTE` sous « Conditions de paiement ») et F6.11 (« mm/dd/yyyy ») de l'étude de la partie 6.

**E7.4 · 025 (ECRANS 023), 063 « Factures et devis »**

- **Route et partie.** `{"v":"m","g":"MTR","t":"pfact"}` (063 LYO) ; partie 7 (point discuté D4 de `PARTIES-ET-ECRANS.md`).
- **Verdict.** Incomplet.
- **Ce qui manque.**
  - « Validité par défaut des devis » (D2) ; « Conditions de paiement par défaut » (M7.28).
  - La case « Fin de mois » du délai (ligne « Échéance et délais » de l'étude de la partie 6).
  - Selon Q7.2, option b : « Rappeler les devis sans réponse sept jours avant la fin de leur validité ».
- **Défauts.** F7.9.

**E7.5 · 027 (ECRANS 025), 065 « Relances »**

- **Route et partie.** `{"v":"m","g":"MTR","t":"prel"}` (065 LYO) ; partie 7 (point discuté D6 de `PARTIES-ET-ECRANS.md`).
- **Verdict.** Incomplet.
- **Ce qui manque.**
  - Le texte de chaque palier, avec son aperçu (N7.3).
  - Le lien vers les relances parties (N7.2).
  - Le texte d'une relance après un chèque impayé, qui lit le restant dû et le motif de la contre-passation (D4 de l'étude de la partie 6).
  - Pour un client entité publique, le texte de ses intérêts moratoires et de l'indemnité forfaitaire, qui ne sont pas ceux de L. 441-10 (cahier/4 · R44 ; texte du code de la commande publique à relire au lot).
- **Défauts.** Aucun nouveau.

**E7.6 · Fiche d'une facture ou d'un ticket (code seul, `pgFacture`), pour ce qui relève de la partie 7**

- **Route et partie.** `{"v":"m","g":"MTR","t":"factures","x":"<id>"}` ; partie 6 (E6.3 de son étude), sections de la partie 7.
- **Verdict.** Incomplet.
- **Ce qui manque.**
  - La section « Preuves de l'opération » (N7.4) et la section « Détaxe » d'un ticket (N7.6).
  - La section « Envois » (N7.2) ; dans « Envoyer par e-mail » : le refus « Préfère le papier » (D8), l'aperçu, la copie (Q7.5).
  - Le refus d'encaisser pendant sept jours une facture née d'un devis signé hors de l'établissement (D5).
- **Défauts.** F7.7.

**E7.7 · Fiche d'un avoir (code seul, `pgAvoir`)**

- **Route et partie.** `{"v":"m","g":"MTR","t":"avoirs","x":"<id>"}` ; partie 6 (E6.4 de son étude), envoi de la partie 7.
- **Verdict.** Incomplet.
- **Ce qui manque.** La fenêtre « Envoyer par e-mail » ; la section « Envois » ; le motif « Rétractation » d'un avoir né d'une rétractation (D4).
- **Défauts.** F7.6.

**E7.8 · 067 « Créer Facture », pour ce qui relève de la partie 7**

- **Route et partie.** `{"v":"m","g":"MTR","t":"factures","x":"new"}` ; partie 6 (E6.9 de son étude, point discuté D8 de `PARTIES-ET-ECRANS.md`).
- **Verdict.** Incomplet.
- **Ce qui manque.** Pour une livraison intracommunautaire « Enlevé par le client » : la bulle qui annonce la déclaration attendue avant le 10 du mois qui suit (D9).
- **Défauts.** F7.1, F7.2, F7.10.

**E7.9 · Écrans d'autres parties qui montrent un devis, un envoi ou une preuve : 001, 028, 040 (tableau de bord), tableau de bord de l'espace de la société, fiche du client (partie 4), identité de la société, 014, 053, 108 (téléchargements)**

- **Route et partie.** Parties 4, 5 et 11 ; lus par leur code pour cette seule donnée.
- **Verdict.** Incomplet.
- **Ce qui manque.**
  - « À faire » de l'établissement (`chosesDuEtablissement`) : le groupe « Preuves et visas » (N7.5), la rétractation à traiter et le remboursement dû (D4).
  - « À faire » de l'espace de la société (`GROUPES_AF`, app-real3.js) : le compte des preuves à fournir est tiré au hasard ; il doit lire les statuts gardés (M7.46) ; l'état récapitulatif du mois (D11) ; le médiateur à indiquer (D2).
  - Fiche du client : « Préfère recevoir ses factures sur papier » (D8) ; « Cinq salariés au plus, achat hors de son activité principale » pour un professionnel (C4).
  - Identité de la société : « Médiateur de la consommation » (D2).
  - Téléchargements : les preuves et les envois d'une période (partie 11).

### Défauts à proposer à l'éditeur

Ce qui est faux sur un écran existant, et non manquant. Chaque correction garde l'aspect de l'écran : seuls le texte, la liste ou le comportement en cause changent. Chacune attend l'accord de l'éditeur.

| Repère | Écrans | Ce qui est faux | Source | Proposition |
|---|---|---|---|---|
| F7.1 | 066, 067 (`NATURES_OP`, app-vente.js) | Mentions de l'ancien CGI : « article 262 I du CGI », « article 294 du Code général des impôts », « article 262 ter I du CGI », « article 259-1° du CGI » ; libellés « Export hors UE expédié par l'établissement », « Livraison vers un DOM » (Guyane et Mayotte comprises, dans un seul sens), « Prestation à un professionnel hors UE » ; natures absentes : vente à distance dans l'Union, sous-traitance d'un établissement « Chantiers ». | `territoires-et-ventes-hors-de-france.md` (natures d'opération, « Livraison vers un autre territoire français ») ; cahier/4 · S14 ; cahier/4 · D11, point 8 | Libellés, mentions et liste des règles : « Export vers un territoire tiers », « Livraison vers un autre territoire français », « Prestation à un professionnel établi dans un territoire tiers », et les natures manquantes. |
| F7.2 | 066, 067 (section « Livraison ») | « Pays » tapé en deux lettres (« DE, US, GP... ») : la Guadeloupe y est un pays. | cahier/4 · R48 | La liste « Pays ou territoire » de R48. |
| F7.3 | 066 (`pgVenteForm('devis')` d'app-vente.js remplace `pgDevisForm` d'app-etab.js) | Avec le réglage « Dépannage, réparation ou entretien à domicile » coché, le formulaire n'a ni lieu de l'intervention, ni « signé chez le client », ni « Devis gratuit » ou « payant » : la bulle de 025 promet ce que 066 ne fait pas. | `documents-de-vente.md` (« Devis de dépannage ») | Rendre ces champs à 066, la case devenant celle de D5. |
| F7.4 | Fiche d'un devis, fenêtre « Accepter » (`dvacc`, app-etab.js) | L'acceptation garde « Noté par [membre] » comme nom du signataire et « — » comme référence, sans date. | `documents-de-vente.md` ; D6 | La fenêtre de D6 : forme, date, signataire, document signé. |
| F7.5 | Fiche d'un devis (`pgDevisFiche`) | « Envoyer par e-mail », « Accepter », « Refuser » et « Retirer le lien » se montrent à tout compte qui ouvre la fiche, sans l'autorisation d'envoyer un devis. | `comptes-et-equipe.md` ; autorisation `devis.envoyer` (app-auts.js) | Ne les montrer qu'avec l'autorisation. |
| F7.6 | Fiche d'un avoir | « Envoyer par e-mail » appelle l'action du PDF : aucun e-mail ne part. | `comptes-et-equipe.md` (autorisation « envoyer un avoir ») ; `emails-audit-fichiers.md` | La fenêtre d'envoi des factures. |
| F7.7 | Fiche d'une facture (`pgFacture`) | « Nature de l'opération : Vente en France » pour toute facture, même un export. | `territoires-et-ventes-hors-de-france.md` (nature d'opération de la facture) | La nature de la facture. |
| F7.8 | 006 (`pgDevisListe`, app-listes.js) | Tuile « Expirent sous 7 jours » : « X € à relancer », alors qu'aucun geste ne relance un devis. | `tableau-de-bord.md` (devis envoyé, 7 jours avant la fin) | Selon Q7.2 : garder « à relancer » vers « Rappeler au client » (a, b), sinon « X € expirent sous 7 jours » (c). |
| F7.9 | 025, 063 (`pgParamFact`, app-etab2.js) | Bulle « Entre professionnels, la loi plafonne le délai à 60 jours », sans les 45 jours fin de mois ni la case. | Code de commerce, L. 441-10 (cahier/4 · R44 ; étude de la partie 6, ligne « Échéance et délais ») | « 60 jours après la date de la facture, ou 45 jours fin de mois » et la case « Fin de mois ». |
| F7.10 | 066, 067 (`naturesProposees`, app-vente.js) | Les natures se proposent sans regarder le territoire de l'établissement : la livraison intracommunautaire et l'autoliquidation de l'Union s'offriraient à La Réunion ou à Saint-Martin. Aucun établissement de la démonstration n'est outre-mer : visible dans le code seul. | `territoires-et-ventes-hors-de-france.md` (natures d'un établissement d'outre-mer et des collectivités) | Filtrer les natures par territoire. |

### Messages et « À faire » du module

| Texte | Qui le voit | Où | Jamais | Vient de |
|---|---|---|---|---|
| « Brouillon, sans valeur d'offre » | Qui imprime un brouillon | PDF d'un brouillon | Devis émis | D1 |
| « Indiquez le médiateur de la consommation de la société dans son identité : la loi impose de le donner au client (code de la consommation, L. 616-1). » | Qui émet un devis à un particulier ; le propriétaire dans l'« À faire » de la société | 066, E7.2 ; « À faire » de la société | Devis à un professionnel | D2 |
| « Accepter le devis avec obligation de paiement » (bouton) | Le client particulier | N7.1 | Client professionnel | D3 |
| « Renoncer au contrat ici » ; « Confirmer la rétractation » | Le client particulier | N7.1 | Devis sans droit de rétractation, délai passé | D4 |
| « Rétractation reçue le … à … » | Le client ; l'établissement | N7.1, E7.2 | — | D4 |
| « Rendez au client les … € reçus, avant le JJ/MM (code de la consommation, L. 221-24). » | Qui encaisse dans l'établissement | « À faire » de l'établissement | Autre établissement | D4 |
| « Ce devis ne peut plus être accepté en ligne. Contactez l'établissement. » | Le client | N7.1 | Société active | D4 |
| « Ce devis a été signé hors de l'établissement le JJ/MM : la loi interdit de recevoir un paiement avant le JJ/MM (code de la consommation, L. 221-10). » | Qui encaisse | N6.8, 069, fiche d'une facture | Case « Intervention urgente » | D5 |
| « La validité de ce devis est passée : l'offre est caduque. Émettez un nouveau devis. » | Qui note une acceptation | E7.2 | — | D6 |
| « Au-delà de 1 500 €, un accord avec un particulier se prouve par écrit (code civil, art. 1359). Gardez le devis signé. » | Qui note une acceptation | E7.2 | Client professionnel | D6 |
| « Le client avait jusqu'au JJ/MM pour accepter ce devis. Le retirer avant engage la responsabilité de l'établissement (code civil, art. 1116). » | Qui modifie ou retire le lien | E7.2 | Validité passée | D7 |
| « Ce devis a été retiré par l'établissement le JJ/MM. » | Le client | N7.1 | — | D7 |
| « Vous recevez vos factures par e-mail. Si vous préférez les recevoir sur papier, dites-le à [établissement]. » | Le client | Premier e-mail d'une facture | Envois suivants | D8 |
| « Ce client a demandé ses factures sur papier. Imprimez-la et remettez-la-lui. » | Qui envoie | E7.6, E7.7 | Devis, reçu | D8 |
| « Déclaration de l'acquéreur attendue avant le 10/MM. » | Qui note les preuves | N7.4, N7.5 | Transport par l'établissement | D9 |
| « Le seuil de la détaxe est de plus de 100 € TTC. Vérifiez que le bordereau est accepté. » | Qui note les bordereaux | N7.6 | Au-delà de 100,00 € | D10 |
| « Le visa devait être obtenu avant le JJ/MM : la vente reste à la TVA française. » | Qui note les bordereaux | N7.6 | Visa dans le délai | D10 |
| « Ventes dans l'Union de [mois] : déposez l'état récapitulatif sur le site des douanes. » | Qui voit la TVA de la société | « À faire » de la société | Mois sans opération ; établissement | D11 |
| « Ce lien n'est pas valable. » | Toute personne | N7.1 | — | `isolation-et-lectures.md` (aucune autre précision) |

## 7. Contradictions

Seules les contradictions entre deux textes sont ici ; un écran qui contredit une règle est un défaut (F7.3, F7.7). Le protocole veut qu'une contradiction se soumette à l'éditeur : chaque proposition attend son accord. Les tables sans uuid de la partie 7 prolongent C3 de l'étude de la partie 6 (M7.40), et le remboursement dû après une rétractation prolonge son C1 (D4) : elles ne s'ouvrent pas ici une seconde fois.

**C1 · Un devis accepté se modifie seul**

- `documents-de-vente.md` : « Modifier un devis envoyé ou accepté le repasse en brouillon et efface son acceptation. »
- Code civil, 1103 et 1193 : un contrat formé tient lieu de loi et ne se modifie que du consentement mutuel des parties ; 1116 : l'offre ne se retire pas avant son délai sans engager son auteur [S2].
- Effacer l'acceptation efface la preuve du contrat que le client a conclu.
- Proposition : Q7.1, option a : un devis émis ne se modifie plus ; un changement passe par une nouvelle version que le client accepte ; l'acceptation ne s'efface jamais ; D7 pour un devis envoyé.

**C2 · La page du lien montre le devis « sans PDF »**

- `documents-de-vente.md` : le client « y lit le devis en entier […] sans PDF, que l'e-mail d'envoi ne porte pas non plus ».
- Code civil, 1127-1 : l'offre faite par voie électronique met ses stipulations à disposition « d'une manière qui permette leur conservation et leur reproduction » [S2].
- Proposition : la page offre, dès la première visite, « Télécharger le devis (PDF) », le PDF tel qu'il a été envoyé ; l'e-mail d'envoi reste sans PDF (D3).

**C3 · Le lien meurt avant la fin du délai de rétractation**

- `documents-de-vente.md` : le lien est « valable jusqu'à la fin de la validité du devis et caduc dès sa réponse, sa modification ou un nouvel envoi ».
- Code de la consommation, D. 221-5 : la fonctionnalité de rétractation « est disponible pendant toute la durée du délai de rétractation » [S1].
- Un devis accepté le dernier jour de sa validité, ou modifié puis renvoyé, ferait perdre au client la fonctionnalité que la loi lui donne.
- Proposition : après une acceptation en ligne d'un particulier, le lien reste ouvert pour la rétractation jusqu'à la fin de son délai (D4), quels que soient la validité, la transformation en facture ou un nouvel envoi ; il ne reçoit plus d'autre réponse.

**C4 · « Rien de tout cela pour un professionnel »**

- `documents-de-vente.md` : le droit de rétractation, son formulaire et la demande de commencer avant la fin du délai : « Rien de tout cela pour un professionnel » ; pour le dépannage : « Rien de tout cela ne vaut pour un professionnel ».
- Code de la consommation, L. 221-3 : ces règles valent pour un contrat conclu hors établissement avec un professionnel de cinq salariés au plus, quand son objet n'entre pas dans son activité principale [S1] : une boulangerie qui fait poser une alarme par un artisan venu la voir.
- Proposition : la fiche d'un client professionnel porte la case « Cinq salariés au plus, achat hors de son activité principale », cochée par l'établissement sur la déclaration du client ; un devis signé hors de l'établissement avec ce client suit D5 comme pour un particulier. L. 221-3 ne vise pas le contrat conclu à distance : la page du lien ne change pas pour lui.

**C5 · La colonne `devis.devise`**

- `cahier/2` : `devis.devise` (`varchar(3)`, `EUR` par défaut).
- `societe-et-etablissements.md` : « l'euro y est la monnaie, comme partout dans PILIQI ».
- Proposition : Q7.7, option a : retirer la colonne, ou la contraindre à `EUR` si la partie 9 en a besoin pour la facture électronique.

**C6 · Plus aucun e-mail aux clients d'une société en lecture seule, face à la rétractation**

- `societe-et-etablissements.md` : une société suspendue, résiliée ou révoquée, un établissement fermé : « plus aucune vente ni aucun e-mail aux clients » ; seules les clôtures, les statuts, l'e-reporting et les preuves d'exonération continuent.
- Code de la consommation, L. 221-21 et D. 221-5 : la fonctionnalité de rétractation reste disponible pendant tout le délai, et le professionnel envoie un accusé de réception sur support durable ; L. 221-24 : il rend les sommes reçues dans les quatorze jours [S1]. La suspension d'une société par l'éditeur n'éteint pas ces droits du client.
- Proposition : ajouter à ce qui continue en lecture seule la rétractation par la page du lien et son accusé de réception (D4, point 7), et l'« À faire » du remboursement dû ; la page n'accepte plus aucune autre réponse ; aucun autre e-mail ne part.

## 8. Sources lues

Toutes lues ou cherchées le 10/12/2026. Les codes se lisent dans les éditions XML de codes.droit.org (Légifrance n'a pas été interrogé, sa lecture automatique étant refusée depuis le 08/12/2026) ; les articles de TVA s'y lisent dans le CGI, en vigueur jusqu'au 31/12/2026, l'édition du CIBS du 10/10/2026 n'ayant pas encore son livre de la TVA.

- **[S1] Code de la consommation**, édition du 20/11/2026 (codes.droit.org) — lue : L. 111-1, L. 214-1, L. 214-2, L. 216-1, L. 221-1, L. 221-3, L. 221-5, L. 221-9, L. 221-10, L. 221-13, L. 221-14, L. 221-18, L. 221-19, L. 221-20, L. 221-21 (ordonnance n° 2026-2), L. 221-24, L. 221-25, L. 221-28, L. 242-7, L. 242-13, L. 616-1, R. 111-3, R. 221-1 à R. 221-3, R. 616-1, D. 221-5 (décret n° 2026-3).
- **[S2] Code civil**, édition du 29/07/2026 (codes.droit.org) — lue : 1103, 1113, 1116, 1117, 1118, 1120, 1121, 1127-1, 1127-2, 1127-3, 1193, 1231-6, 1359, 1360, 1361, 1366, 1367, 1375.
- **[S3] Code général des impôts**, édition du 21/11/2026 (codes.droit.org) — lue : 262, 262 ter, 266 (1 bis), 289 (I, IV, V, VI, VII), 289-0, 289 A, 289 B.
- **[S4] Règlement d'exécution (UE) n° 282/2011, art. 45 bis** (règlement (UE) 2018/1912), EUR-Lex — lue : présomption de transport ; deux familles de preuves ; déclaration écrite de l'acquéreur, son contenu et son délai du dixième jour du mois qui suit la livraison.
- **[S5] BOI-TVA-CHAMP-30-30-10-10** (preuves de l'exportation) — lue : § 140 à § 380 (certification de sortie électronique, DAU visé, preuves alternatives, envois postaux, CN22 et CN23, conservation).
- **[S6] BOI-TVA-DECLA-30-20-20-10** (mentions de la facture) — lue : § 160 (date de la livraison), § 380 à § 430 (monnaie, taux de la BCE, langue, traduction sur demande).
- **[S7] BOI-TVA-DECLA-30-20-30-10** (facture électronique, acceptation du destinataire) — résumé, à travers des extraits de recherche de la version de 2018 : acceptation dans le contrat ou tacite.
- **[S8] INC, « Les devis obligatoires »** (tableau de 05/2019) et **fiche du dépannage à domicile** — lues (PDF lu par extraction du texte) : R. 111-3 ; devis obligatoires du déménagement, du dépannage (arrêté du 24/01/2017), de la location de voiture, de la perte d'autonomie, des obsèques, des services à la personne, de la santé ; mentions du devis de dépannage.
- **[S9] CNIL, pixels de suivi dans les courriers électroniques** — questions-réponses du 22/07/2026 lues : consentement par défaut ; exemption de la mesure de délivrabilité limitée à un e-mail demandé et à la date de la dernière ouverture ; ni heure, ni adresse IP, ni navigateur ; information même sans consentement ; délibération n° 2026-042 du 12/03/2026 (publiée le 14/04/2026) résumée.
- **[S10] Loi n° 94-665 du 04/08/1994, art. 2** — résumé (français obligatoire dans l'offre et les factures ; documents entre professionnels hors de son champ selon la DGCCRF).
- **[S11] Douane, état récapitulatif TVA, EMEBI et déclaration européenne de services** — résumés (guides et extraits de recherche) : dépôt mensuel en ligne ; date de dépôt du dixième jour ouvrable non confirmée ; amende par déclaration manquante non relue.
- **[S12] Douane et Bercy Infos, détaxe** — résumés : seuil de 100 € TTC ; même jour et même commerce (douane) ou trois jours (Bercy Infos) ; visa avant la fin du troisième mois qui suit l'achat ; procédure de secours de PABLO (fiche de 03/2026, titre seul).
- **[S13] Ordonnance n° 2026-2 et décret n° 2026-3 du 05/01/2026** (transposition de la directive (UE) 2023/2673) — textes lus dans [S1] ; date d'application du 19/06/2026 résumée (DGCCRF, cabinets d'avocats).
- **[S14] Arrêtés sectoriels des devis** (27/04/2010, 24/01/2017, 17/03/2015, 04/07/2014, 23/08/2010) — résumés, à travers [S8].
- **[S15] Décret n° 80-533 du 15/07/1980 modifié** (montant de 1 500 € de l'article 1359 du code civil) — résumé.
- **[S16] Refus** : circulaire de la douane du 24/04/2026 sur la vente en détaxe — portail de secours (maintenance), deux essais le 10/12/2026 ; Légifrance — non interrogé (refus de la lecture automatique connu) ; CIBS, édition du 10/10/2026 — sans le livre de la TVA : les numéros du CIBS cités par les règles ne se relisent pas ici ; texte intégral de la délibération n° 2026-042 de la CNIL — non ouvert.

## 9. Pour les pages légales du site public

À copier dans `cahier/9-site-public/pages-legales.md`, sous un titre « Partie 7 · Devis, envois, preuves d'opération, ventes hors de France ». Mêmes conventions que les parties 2 à 6 : **Page**, **Phrase**, **Source**, **Vient de** ; crochets pour ce que l'éditeur remplit ; « Conditionnel » pour ce qui dépend d'une option.

### 9.1 Mentions légales

Rien de propre à la partie.

### 9.2 Politique de confidentialité

**PC7.1 · La réponse à un devis par son lien**
- Page : politique de confidentialité, partie « Les données des clients de nos clients ».
- Phrase : « Quand vous répondez à un devis par son lien, l'établissement qui vous l'a envoyé garde votre nom, votre réponse, son instant et ses traces techniques (adresse IP, navigateur), pour prouver votre accord, aussi longtemps que le devis, dix ans. Ces traces ne s'impriment jamais sur le devis. L'établissement en est responsable ; PILIQI les traite pour lui. »
- Source : RGPD, art. 13, § 1, c et § 2, a, et art. 28 ; code civil, 1127-1 (archivage du contrat).
- Vient de : `documents-de-vente.md` (« Réponse du client à un devis envoyé ») ; D3.

**PC7.2 · Les e-mails envoyés aux clients**
- Page : politique de confidentialité, partie « Les données des clients de nos clients ».
- Phrase : « Les e-mails qu'un établissement vous envoie par PILIQI ne contiennent aucun pixel ni lien de suivi. PILIQI garde la date de l'envoi, l'adresse du destinataire, le document envoyé et l'avis de remise de son fournisseur d'e-mails, [nom du fournisseur], dix ans, pour prouver l'envoi. »
- [Conditionnel Q7.4, option b : « Pour un devis, l'établissement voit la date à laquelle son lien a été ouvert pour la première fois, jamais l'heure. »]
- Source : RGPD, art. 13 ; CNIL, délibération n° 2026-042 ; loi n° 78-17, art. 82.
- Vient de : D8 ; `emails-audit-fichiers.md`.

**PC7.3 · La rétractation en ligne**
- Page : politique de confidentialité, partie « Les données des clients de nos clients ».
- Phrase : « Si vous renoncez à un contrat par la page du lien, l'établissement garde votre nom, l'adresse e-mail où vous recevez l'accusé de réception, et la date et l'heure de votre rétractation, pour vous en accuser réception et prouver qu'elle a été faite dans le délai, [durée fixée par la partie 21]. »
- Source : RGPD, art. 13 ; code de la consommation, L. 221-21 et D. 221-5.
- Vient de : D4.

**PC7.4 · Les preuves d'une vente exonérée**
- Page : politique de confidentialité, partie « Les données des clients de nos clients ».
- Phrase : « Les preuves d'une vente exonérée (documents de transport, déclaration de l'acquéreur, avec le nom de qui a reçu les biens et l'immatriculation du véhicule) se gardent avec la facture, dix ans. »
- [Conditionnel Q7.9, option a : « Leurs pièces, quand l'établissement les joint, se gardent de même et ne s'ouvrent qu'à qui voit la facture. »]
- Source : RGPD, art. 13 et 14 ; règlement d'exécution (UE) n° 282/2011, art. 45 bis ; CGI, art. 289 B, IV, B.
- Vient de : D9 ; `territoires-et-ventes-hors-de-france.md`.

### 9.3 Conditions générales d'utilisation

**CG7.1 · Les devis**
- Page : conditions générales d'utilisation, partie « Devis et documents de vente ».
- Phrase : « PILIQI fournit la page où votre client accepte, refuse ou renonce à un devis, avec les mentions et les boutons que la loi impose aux contrats conclus en ligne. Vous restez le vendeur : les mentions propres au devis de votre métier (déménagement, services à la personne, obsèques, santé…), que PILIQI n'imprime pas, restent les vôtres. »
- Source : code de la consommation, L. 221-14, L. 221-21 ; code civil, 1127-1.
- Vient de : D2, D3, D4.

**CG7.2 · Les paiements après un devis signé hors de l'établissement**
- Page : conditions générales d'utilisation, partie « Devis et documents de vente ».
- Phrase : « Pour un devis signé hors de votre établissement, PILIQI refuse tout paiement pendant sept jours, sauf l'intervention urgente que vous déclarez, déclaration qui engage votre responsabilité. Les remboursements que la loi vous impose après une rétractation restent les vôtres. »
- Source : code de la consommation, L. 221-10, L. 221-24, L. 242-7.
- Vient de : D4, D5 ; Q6.1 de l'étude de la partie 6.

**CG7.3 · Les e-mails**
- Page : conditions générales d'utilisation, partie « E-mails ».
- Phrase : « Les e-mails partent au nom de votre établissement, sous les plafonds de PILIQI ; PILIQI ne mesure pas leur ouverture. Un client qui demande ses factures sur papier ne les reçoit plus par e-mail. »
- Source : CGI, art. 289, VI ; CNIL, délibération n° 2026-042.
- Vient de : D8 ; `emails-audit-fichiers.md`.

**CG7.4 · Les ventes hors de France**
- Page : conditions générales d'utilisation, partie « Ventes hors de France ».
- Phrase : « PILIQI garde les preuves de vos ventes exonérées, vous rappelle celles qui manquent et prépare la liste de vos ventes dans l'Union. Il ne crée pas les bordereaux de détaxe et ne dépose ni l'état récapitulatif, ni la déclaration statistique, ni la déclaration du guichet unique : vous les faites vous-même. »
- Source : CGI, art. 262, 262 ter et 289 B.
- Vient de : D9, D10, D11 ; `societe-et-etablissements.md` (limites connues).

### 9.4 Cookies et traceurs

Une seule phrase, à ajouter à la politique des cookies et traceurs : « Les e-mails envoyés par PILIQI ne contiennent aucun pixel ni lien de suivi, et la page du lien d'un devis ne dépose aucun témoin de mesure d'audience. » (Source : loi n° 78-17, art. 82 ; CNIL, délibération n° 2026-042. Vient de : D8 ; Q7.4, option a.)

## 10. Pour les pages de présentation du site public

Chaque phrase est prête pour la page. Elle ne dit que ce que les règles tiennent, et chacune porte sa règle d'origine. Les phrases conditionnelles ne s'écrivent que si l'éditeur retient l'option dite.

**Vos devis**

- « Envoyez un devis par e-mail : votre client le lit, le télécharge et l'accepte en ligne, avec les boutons que la loi impose. »
  - Règle : `documents-de-vente.md` (« Réponse du client à un devis envoyé ») ; D3.
- « Le droit de rétractation de vos clients particuliers est prêt : formulaire, bouton « Renoncer au contrat ici », accusé de réception. »
  - Règle : D4.
- « Signé chez le client ? PILIQI imprime le formulaire de rétractation et vous évite d'encaisser trop tôt. »
  - Règle : D5.
- « Un devis accepté devient une facture d'un geste, avec ses lignes et ses prix. »
  - Règle : `documents-de-vente.md` (« Transformation d'un devis accepté »).
- [Conditionnel Q7.1, option a] « Chaque version de vos devis est gardée : vous savez toujours ce que votre client a accepté. »
  - Règle : Q7.1.
- [Conditionnel Q7.2, option a ou b] « Un devis sans réponse se rappelle au client d'un clic. »
  - Règle : Q7.2.

**Vos envois et vos relances**

- « Chaque e-mail parti est gardé avec son PDF : vous prouvez ce que vous avez envoyé, et quand. »
  - Règle : D8.
- « Aucun mouchard dans vos e-mails : vos clients ne sont pas pistés. »
  - Règle : D8.
- « Les relances partent seules, dans l'ordre, et ne parlent jamais de pénalités à un particulier. »
  - Règle : `emails-audit-fichiers.md`.

**Vos ventes hors de France**

- « Pour chaque vente exonérée, PILIQI vous dit quelles preuves garder et vous rappelle celles qui manquent. »
  - Règle : `territoires-et-ventes-hors-de-france.md` (« Preuves d'export et de livraison ») ; D9.
- « Détaxe : notez le bordereau et son visa, PILIQI régularise la TVA au bon mois. »
  - Règle : `territoires-et-ventes-hors-de-france.md` (« Détaxe ») ; cahier/4 · R2.
- « Vos ventes dans l'Union, client par client et mois par mois, prêtes pour l'état récapitulatif. »
  - Règle : D11.
- « Vos ventes à distance dans l'Union suivies face au seuil de 10 000 €. »
  - Règle : `territoires-et-ventes-hors-de-france.md` (« Vente à distance dans l'Union ») ; cahier/4 · D10.

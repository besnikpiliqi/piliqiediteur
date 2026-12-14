# Partie 25 · administration de l'éditeur · images

Images seulement : aucun code de PILIQI n'est écrit. Ouvrir `index.html` : quatre groupes (ajouts aux écrans existants, corrections proposées, écrans modernisés, écrans nouveaux), chaque page en clair et sombre, à 1 280 et 390 px, au facteur 2, en WebP sans perte (`<page>-<clair|sombre>-<1280|390>.webp`) ; chaque écran existant a aussi son image « Tel qu'il est » (`depart-<page>-clair-<1280|390>.webp`).

## Ce qu'il y a

- 208 pages, soit 832 images, plus 40 images « Tel qu'il est » : 15 ajouts (E25), 3 corrections (F25), 2 écrans modernisés (R25), 188 écrans nouveaux (N25 et e-mails EM25, dont 2 courriers recommandés).
- Écrans nouveaux : connexion de l'opérateur (N25.1, 9 états), tableau de bord (N25.2), sociétés (N25.3), fiche société dans chaque état (N25.4), fiche compte (N25.5), modèle de procédure (N25.6), approbation à deux (N25.7), 16 procédures avec leur refus (N25.8), récupérations et transferts (N25.9), suspension et levée (N25.10), ouvertures et cadre rouge (N25.11), journal de l'éditeur (N25.12), journaux du système (N25.13), opérateurs (N25.14), attestations (N25.15), abonnements vus par l'éditeur (N25.16), violations et demandes (N25.17), statistiques (N25.18), « Assistance de PILIQI » (N25.19), opposition (N25.20), e-mails EM25.1 à EM25.12 et courrier recommandé.
- Les notes qui valent pour toutes les pages (bande d'annotation : première ligne = la marque, puis « Changé », « Ajout », « Retiré », « Données fixes », « Écran touché », puis les points de fond « D1 » à « D9 », « F25.n », « Q25.n ») sont dites ici une fois ; la procédure de relecture est celle du cahier 4, R420 à R428.
- Données fictives : Opérateur A (`ed-admin`, administrateur de l'éditeur) et Opérateur B (`ed-ops`) ; éditeur écrit « [Dénomination de l'éditeur] » ; sociétés de la maquette (SAS Mobile Express, Atelier Morel, Maison Ferrand…) ; domaine `.example`, adresses IP de documentation ; dates ancrées au vendredi 03/12/2027, heure de Paris. Une procédure qui touche deux sociétés ne nomme jamais la seconde à la première.

## Ce qui change dans chaque écran existant

- E25.1 journal d'audit de la société : Ajout : catégorie « Accès de l'éditeur », lignes d'auteur « L'éditeur » (accès ouvert, page lue, récupération, suspension levée, territoire corrigé, mise en demeure, attestation) ; Ajout : bloc « Intervention de l'éditeur » dans la vue d'une ligne. Rien retiré.
- E25.2 société suspendue par l'éditeur : Ajout : le motif sous le bandeau (propriétaire et administrateurs de tous les établissements ; les autres comptes lisent le bandeau seul, déjà dessiné en E24.2), bandeau de mise en demeure avec « Répondre à l'éditeur », bandeau vert de la levée. Rien retiré.
- E25.3 société résiliée : Ajout : la variante « Révoquée » ; Changé : pastille et bandeau de cette variante ; Retiré : « Réactiver l'abonnement » (une société révoquée ne se réactive pas, `abonnements.md` l. 73).
- E25.4 « Plus de code » (D6) : Ajout : les cinq étapes de la récupération ; le bouton « Écrire à l'éditeur » garde son libellé et ouvre le formulaire de la demande (E25.5). La phrase fausse est sur la page F25.1.
- E25.5 « Aide et contact » : Ajout : carte « Le dirigeant a changé », lien « Faire la demande » sur deux cartes ; le formulaire est sur une page à part (la phrase « Cette page n'a pas de formulaire » de la page d'aide reste vraie).
- E25.6 page du code : Changé : le message après un code juste pour une récupération ou un transfert (l'opposition de sept jours est annoncée). Rien retiré.
- E25.7 établissements : Ajout : « Suspendu par l'éditeur » (liste et bandeau dans l'établissement) ; Retiré : « Changer de SIRET » et « Indiquer comme principal » sur l'établissement suspendu ; « Fermer l'établissement » reste visible (règle installée), l'étude disait de le cacher.
- E25.8 « À faire » du tableau de bord : Ajout : opposition, accès de l'éditeur (propriétaire seul), mise en demeure, attestation prête ; dessiné pour le propriétaire et pour l'administrateur.
- E25.9 attestation : Ajout : version majeure, date d'acquisition, « Établie par… », liste des attestations ; la ligne devenue fausse est corrigée en F25.10.
- R25.1 journal du cabinet : Ajout : actes de l'éditeur sur le cabinet. Le journal d'un dossier n'a aucune ligne de l'éditeur à ajouter : il n'est pas redessiné.
- R25.2 accueil du cabinet : Ajout : « Assistance de PILIQI » au menu (propriétaire du cabinet), opposition et accès de l'éditeur dans l'« À faire ». La page d'opposition du cabinet est N25.20.

## Écrans déjà dessinés par Claude que je corrige, et pourquoi

- F25.1 (D6, partie 2, de Claude) : « Le code de ce courrier vous rendra l'accès… » promettait l'accès au code ; un code juste ne connecte personne et sept jours d'opposition précèdent la remise à zéro.
- F25.10 (N6.7, partie 6, de Claude) : « Version de PILIQI 1.4.0 » devient « Version majeure 1 (versions 1.x), mise en service : 1.4.0 » : l'attestation est par version majeure.
- F25.7 (journal d'audit de la maquette unique, repris en E24.11) : le filtre « Origine : L'éditeur » existait sans rien à lister ; la page montre le filtre réglé, avec les actes de l'éditeur. Relecture du coordinateur : l'écran de départ n'est pas faux, il est vide ; la page est marquée « Ajout », pas « Correction proposée ».

## Ce qui n'est pas dessiné, et pourquoi

- F25.2 (messages de refus qui nomment des commandes ou disent « magasin ») : aucun écran déjà dessiné ne les montre ; il n'y a donc rien à corriger sur une image. Les messages réécrits sont sur les pages « refus » de N25.8. Les défauts qui ne sont pas des écrans (F25.3, F25.4, F25.5, F25.6, F25.8, F25.9, F25.11) vont au cahier et au code, pas aux images.
- Le message « Une procédure de l'éditeur est en cours sur le compte du propriétaire. » : les règles ne l'adoptent pas.
- Le journal d'un dossier du cabinet (R16.7) : il ne montre jamais un acte de l'éditeur sur le client.
- La fiche d'une société ne montre aucun montant ni aucune donnée d'activité ; les montants des factures de PILIQI ne sont que dans N25.16 (ceux de la partie 24).
- Q25.7 (outils extérieurs) : aucun outil extérieur n'est dessiné ni nommé ; la phrase est dans la bande des pages concernées. Q25.10 (annuler une cession) : la ligne « Annuler une cession » de N25.8 est marquée « Question ouverte ». Q25.1 à Q25.6, Q25.8, Q25.9 : option a.

## Textes écrits par Claude, à relire

« Aucun acte ne répond à ces filtres. » ; l'alerte de rupture de chaîne ; « Trop de gestes graves en une heure : réessayez plus tard. » ; « Page introuvable. » pour un opérateur sans le rôle d'administrateur (journaux, statistiques, opérateurs) ; les textes de la carte « Le dirigeant a changé » et du formulaire (E25.5) ; les e-mails EM25.1 à EM25.12 et le courrier recommandé (leur forme suit la règle, la rédaction est de moi) ; les alertes de EM25.11 ; la fiche d'une violation (N25.17) ; la ligne de survol d'un établissement suspendu (E25.7), montrée en clair sous la carte.

## Alertes de capture

Les seules alertes restantes (contraste, texte coupé, élément hors de l'écran) viennent des écrans de départ eux-mêmes (étiquette « proposé » du menu, boutons « Corriger » et « Garder » de l'« À faire », rôle « Administrateur de tous les établissements » trop long dans l'en-tête, filtres qui défilent à 390 px) ; je n'y ai pas touché.

## À regarder en premier

1. N25.4 (la fiche d'une société, tous ses états) et N25.9 (récupération, opposition, transfert) : c'est là que se jouent l'isolation et la règle qu'aucune société n'apprend l'autre.
2. N25.8 : les refus réécrits sans commande.
3. N25.11 : le cadre rouge et les pages jamais ouvertes.
4. F25.1 et F25.10 : les deux corrections ; F25.7 est un ajout.
5. EM25.5 et le courrier recommandé : l'opposition de sept jours dite au représentant légal.

## Relecture du coordinateur

- E25.3 : le retrait de « Réactiver l'abonnement » cite `abonnements.md` l. 73 (la l. 22 de `societe-et-etablissements.md` parle des établissements).
- E25.4 : le bouton « Écrire à l'éditeur » garde son libellé (aucune règle ne dit « Faire la demande ») ; il ouvre le formulaire de la demande, qui part de « Aide et contact » (`administration-de-l-editeur.md` l. 46).
- E25.5 : la carte « Le dirigeant a changé » reprend la forme des autres cartes (icône, titre, texte ; elle s'affichait de travers) ; le lien « Faire la demande » ajouté sur « Je n'ai plus accès au compte du propriétaire » se place sous le texte de la carte, dans son cadre « Ajout ».
- F25.7 : marquée « Ajout » (le filtre existait ; seules les lignes de l'éditeur s'ajoutent).
- La harmonisation « Déconnexion » / « Se déconnecter » de l'étude 26 (C26.6) ne se dessine pas ici : elle attend sa décision.

## Balayage des données du 14/12/2026

- Données fixes · SIREN 002 905 661 → 002 905 669 (1 page).
- Données fixes · SIREN 003 440 118 → 003 440 112 (1 page).
- Données fixes · SIREN 004 118 227 → 004 118 220 (12 pages).
- Données fixes · SIREN 008 250 774 → 008 250 771 (15 pages).
- Données fixes · SIREN 402 … 33 (numéro réel, masqué) → 004 021 184 (2 pages, dont 1 « tel qu’il est »).
- Données fixes · SIREN 498 … 53 (numéro réel, masqué) → 004 981 270 (4 pages, dont 2 « tel qu’il est »).
- Données fixes · SIREN 527 340 913 → 005 273 404 (1 page).
- Données fixes · SIRET 004 118 227 00014 → 004 118 220 00013, clé de Luhn recalculée (2 pages).
- Données fixes · SIRET 004 118 227 00022 → 004 118 220 00021, clé de Luhn recalculée (2 pages).
- Données fixes · SIRET 004 118 227 00030 → 004 118 220 00039, clé de Luhn recalculée (2 pages).
- Données fixes · SIRET 005 569 900 00010 → 005 569 900 00029, clé de Luhn recalculée (1 page).
- Données fixes · SIRET 005 569 900 00017 → 005 569 900 00037, clé de Luhn recalculée (1 page).
- Données fixes · SIRET 005 569 900 00024 → 005 569 900 00011, clé de Luhn recalculée (1 page).
- Données fixes · SIRET 005 569 900 00031 → 005 569 900 00052, clé de Luhn recalculée (1 page).
- Données fixes · SIRET 005 569 900 00038 → 005 569 900 00060, clé de Luhn recalculée (1 page).
- Données fixes · code d’activité 47.19B (NAF rév. 2) → 47.78H (NAF 2025) (1 page).
- Données fixes · code d’activité 47.29Z (NAF rév. 2) → 47.27H (NAF 2025) (1 page).
- Données fixes · code d’activité 55.10Z (NAF rév. 2) → 55.10Y (NAF 2025) (1 page).
- Données fixes · code d’activité 55.20Z (NAF rév. 2) → 55.20Y (NAF 2025) (1 page).
- Données fixes · code d’activité 69.20Z → 69.20Y (3 pages).
- Données fixes · libellé « Se déconnecter » → « Déconnexion » dans l’écran dessiné (134 pages) ; les phrases de bande qui parlent de ce libellé ne changent pas.
- Gardé volontairement · le code 69.20Z (NAF rév. 2) reste dans 2 pages, parce qu’elle montre exprès un code NAF rév. 2 (le répertoire en donne encore un, ou la règle cite « 69.20Y ou 69.20Z ») : N25.8-controler-le-code-d-activite, N25.8-controler-le-code-d-activite-refus.
- Bande · une ligne « Données fixes » ajoutée dans la liste des changements de 2 pages dont les numéros ou les codes diffèrent maintenant de ceux de leur page « tel qu’il est » : E25.7-etablissements-suspendu-par-l-editeur, R25.1-journal-du-cabinet-actes-de-l-editeur.
- Images · 139 pages recapturées sur 139 modifiées (552 images, mêmes variantes qu’avant : clair et sombre à 1 280 et à 390 px, clair seul pour les pages « tel qu’il est », WebP sans perte, mêmes noms) : E25.7-etablissements-suspendu-par-l-editeur, N25.10-etat-levee, N25.10-etat-mise-en-demeure-envoyee, N25.10-etat-prete-a-suspendre, N25.10-etat-suspendue, N25.10-suspension-etablissement, N25.10-suspension-levee, N25.10-suspension-refus-procedure-en-cours, N25.10-suspension-sans-preavis, N25.10-suspension-societe, N25.11-etat-demandee, N25.11-etat-expiree, N25.11-etat-ouverte, N25.11-etat-pages-lues, N25.11-etat-refermee, N25.11-ouvertures-liste, N25.11-ouvrir-un-acces-incident, N25.11-ouvrir-un-acces-requisition, N25.11-prendre-la-demande, N25.11-requisition-cachee, N25.12-journal-aucun-resultat, N25.12-journal-chaine-rompue, N25.12-journal-ligne, N25.12-journal-ligne-connexion, N25.12-journal-liste, N25.13-journaux-liste, N25.13-journaux-operateur-simple, N25.13-journaux-tout-lu, N25.14-adresses-ip, N25.14-changer-le-role, N25.14-desactiver, N25.14-desactiver-dernier-administrateur, N25.14-inviter, N25.14-operateurs-liste, N25.14-revue, N25.14-second-facteur-perdu, N25.14-trop-de-gestes-graves, N25.15-attestations-liste, N25.15-redonner-une-copie, N25.15-signer-le-modele, N25.16-avoir-de-piliqi, N25.16-facture-de-piliqi, N25.16-virement-recu, N25.16-vue-du-mois, N25.17-demande-refus, N25.17-demande-transmettre, N25.17-demandes-liste, N25.17-violation-fiche, N25.17-violation-noter, N25.17-violations-registre, N25.18-statistiques-jour, N25.18-statistiques-refus-operateur, N25.18-statistiques-territoires, N25.2-tableau-de-bord-administrateur, N25.2-tableau-de-bord-operateur, N25.2-tableau-de-bord-rien-a-traiter, N25.3-societes-aucun-resultat, N25.3-societes-liste, N25.3-societes-trop-court, N25.3-societes-vide, N25.4-fiche-societe-attente, N25.4-fiche-societe-close, N25.4-fiche-societe-mise-en-demeure, N25.4-fiche-societe-resiliee, N25.4-fiche-societe-revoquee, N25.4-fiche-societe-suspendue-editeur, N25.4-fiche-societe-suspendue-impaye, N25.4-fiche-societe-validee, N25.4-fiche-societe-validee-abonnement, N25.4-fiche-societe-validee-comptes, N25.4-fiche-societe-validee-etablissements, N25.4-fiche-societe-validee-ouvertures, N25.4-fiche-societe-validee-procedures, N25.4-fiche-societe-validee-verification, N25.5-fiche-compte-administrateur, N25.5-fiche-compte-proprietaire, N25.6-modele-brouillon, N25.6-modele-en-attente, N25.6-modele-fait, N25.6-modele-refuse-par-un-controle, N25.7-a-traiter-gestes-a-approuver, N25.7-geste-approuve, N25.7-geste-en-attente, N25.7-geste-expire, N25.7-geste-premier-operateur, N25.7-geste-refus-premier, N25.7-geste-refuse, N25.7-geste-situation-changee, N25.7-geste-un-seul-operateur, N25.8-annuler-une-cession, N25.8-annuler-une-cession-refus, N25.8-changer-la-fin-d-exercice, N25.8-changer-la-fin-d-exercice-refus, N25.8-charger-un-referentiel, N25.8-charger-un-referentiel-refus, N25.8-clore-une-inscription, N25.8-clore-une-inscription-refus, N25.8-controler-le-code-d-activite, N25.8-controler-le-code-d-activite-refus, N25.8-corriger-le-territoire, N25.8-corriger-le-territoire-refus, N25.8-corriger-un-siren, N25.8-corriger-un-siren-refus, N25.8-envoyer-un-courrier, N25.8-envoyer-un-courrier-refus, N25.8-examiner-les-pieces, N25.8-examiner-les-pieces-refus, N25.8-examiner-un-siren, N25.8-examiner-un-siren-refus, N25.8-liberer-le-siret-d-un-etablissement, N25.8-liberer-le-siret-d-un-etablissement-refus, N25.8-liberer-un-siret-saisi-par-erreur, N25.8-liberer-un-siret-saisi-par-erreur-refus, N25.8-liste-des-procedures, N25.8-ordre-des-experts-comptables, N25.8-ordre-des-experts-comptables-refus, N25.8-retirer-un-ticket-z-non-signe, N25.8-retirer-un-ticket-z-non-signe-refus, N25.8-revoquer-une-societe, N25.8-revoquer-une-societe-refus, N25.8-transmettre-une-demande, N25.8-transmettre-une-demande-refus, N25.9-recuperation-a-decider, N25.9-recuperation-abandonnee, N25.9-recuperation-arretee-par-une-opposition, N25.9-recuperation-close-propriete-transmise, N25.9-recuperation-courrier-envoye, N25.9-recuperation-decidee, N25.9-recuperation-decision-refusee-proprietaire-change, N25.9-recuperation-opposition-en-cours, N25.9-recuperation-recue, N25.9-recuperation-refusee, N25.9-recuperation-transfert-compte-existant, N25.9-recuperation-transfert-compte-nouveau, N25.9-recuperations-liste, R25.1-journal-du-cabinet-actes-de-l-editeur, R25.2-menu-du-cabinet-assistance-de-piliqi, depart-R25.1-journal-du-cabinet-actes-de-l-editeur, depart-R25.2-menu-du-cabinet-assistance-de-piliqi.

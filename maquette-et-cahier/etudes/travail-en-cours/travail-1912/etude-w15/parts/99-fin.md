
## Ton compte rendu

Court, en français :
- le résultat de la porte (problèmes et avertissements) ;
- les pages nouvelles faites et la galerie changée ;
- les alertes de contraste corrigées (page, élément, couleurs et contrastes avant et après) et les autres alertes nouvelles des captures ;
- un texte « avant » introuvable à l'écran, s'il y en a (ne l'invente pas) ;
- chaque contradiction trouvée entre ces consignes et une règle : ne la tranche pas, fais le reste et dis-la.

## Résumé

**Classement des 42 candidats** (45 entrées, `classement.json`, avec T25b, T29b et T41b, qui séparent un état d'un autre) :
- à dessiner : 30 entrées (T01, T02, T03, T06, T07, T08, T09, T12, T13, T15, T16, T18 à T26, T28, T29, T29b, T32 à T35, T38, T41), en 30 pages nouvelles ;
- déjà dessiné : 7 (T04, T05, T14, T17, T36, T37, T39) ;
- ne se dessine pas, aucune règle : 2 (T11, T41b) ;
- ne se dessine pas, la règle l'exclut : 2 (T10, demonstration.md l. 18 ; T27, QW15-11, equipe-du-cabinet.md l. 52) ;
- question ouverte de l'éditeur, à ne pas trancher : 2 (T30, Q17.7 ; T31, Q18.2) ;
- la règle manque, question à l'éditeur : 1 (T40) ;
- note seule, désaccord des données d'exemple : 1 (T42).

**Lots** : 30 pages nouvelles et 9 galeries, en sept lots indépendants, sans page ni galerie partagée, aucun ne partant d'une page d'un autre lot.
- W15a : 3 pages (N1.1 « Indiquer comme principal », N1.2 « Changer de SIRET », N1.3 « Redonner l'accès ») et la galerie 1b.
- W15b : 4 pages (N16.1 « Justificatifs » de l'expert-comptable déclaré, et les fenêtres « Joindre à une écriture », « Joindre à une opération bancaire », « Classer sans écriture ») et la galerie 16.
- W15c : 4 pages (N13.6 « Portefeuille », la fiche d'un dossier après « Valider cette équipe » et la fenêtre « Inviter votre expert-comptable », toutes deux à part, et l'e-mail EM13.1) et la galerie 13.
- W15d : 4 pages (N11.7 « Affecter » un remboursement, N11.9 « Sans objet » avec son motif et la validation des dotations, N20.4 la carte après « Vérifié après appel ») et les galeries 11 et 20.
- W15e : 5 pages (R17.1 la relance envoyée, N17.4 « Mon temps » corrigé, retiré et facturé, N17.8 la fenêtre « Retirer » d'un compte de paiement et la liste qui le garde retiré, R15.1 la question close et le fil clos) et les galeries 17 et 15.
- W15f : 4 pages (N6.5 la signature intacte et la rupture trouvée, et, à part, la fiche d'une ligne du registre et l'export du journal en XLSX) et la galerie 06.
- W15g : 6 pages (à part : le refus d'une nomination déjà décidée, l'ajout et la suppression d'un type de charge, le message envoyé d'un reçu de paiement, le PDF de l'état du stock ; N21.4 la lettre de prolongation) et la galerie 21.
- La porte existe : `etude-w15/verif/porte-lot-w15.py`, avec son plan `etude-w15/plan.json`, tiré de ces consignes ; l'appelant lance d'abord `controles/tout.py --date base-W15` (section « Porte »).

**Questions QW15** : l'option a de QW15-1 à QW15-15 est écrite dans les règles (décision de Claude, option recommandée, 20/12/2026, question posée à l'éditeur) : societe-et-etablissements.md l. 96 (QW15-1), caisse-et-clotures.md l. 64 (QW15-2) et l. 120 (QW15-3), charges-et-tva.md l. 31 (QW15-4), cabinet-hors-des-etablissements.md l. 38 (QW15-5), ecrans.md l. 100 (QW15-6), comptabilite-cloture-banque-et-tresorerie.md l. 38 (QW15-7), l. 30 (QW15-8) et l. 36 (QW15-15), cabinets.md l. 73 (QW15-9), declaration-de-tva.md l. 36 (QW15-10), equipe-du-cabinet.md l. 52 (QW15-11) et l. 43 (QW15-12), echanges-cabinet-client.md l. 19 (QW15-13), donnees-personnelles.md l. 21 (QW15-14). Les dessins suivent ces règles telles qu'elles sont écrites ; une réponse de l'éditeur, quand elle vient, change la règle et l'image qui la suit.

**Question nouvelle à l'éditeur** :
- **T40, page d'aide « En savoir plus » des titres-restaurant.** Une page d'aide attend ses idées en points numérotés, puis son image, acceptées par l'éditeur (ecrans.md l. 43) ; aucune n'est écrite. Le modèle d'une page d'aide existe (`site-public/SP15-aide-emettre-les-factures-repetees.html`), mais aucune règle ne dit le contenu de celle-ci. a) Claude écrit d'abord ses idées en points numérotés, puis la dessine, dans l'aspect de SP15, une fois acceptées (recommandé). b) La dessiner tout de suite, dans l'aspect de SP15, d'après les seules règles des titres-restaurant. Rien ne se dessine en W15.

**Trouvé en passant** (rien n'y est touché, sauf ce que reprend un lot, comme dit à la fin de chaque point) :
- echanges-cabinet-client.md l. 28 fait quitter au dépôt retiré « les listes et les nombres du comptable », alors que cabinet-hors-des-etablissements.md l. 38 (QW15-5) fait lister à l'expert-comptable déclaré ses dépôts « avec leur état (nouveau, utilisé, retiré) » : à soumettre à l'éditeur. W15b-1 suit la règle la plus récente, l. 38.
- `images-module-11/N11.9-valider-le-stock.html` dit de la charge constatée d'avance qu'elle « s’extourne d’elle-même au premier jour de l’exercice suivant » : aucune règle ne le dit. Elle propose aussi « Sans objet » sur le stock et les dotations, contre comptabilite-cloture-banque-et-tresorerie.md l. 30, et une charge constatée d'avance calculée par PILIQI, contre l. 33. Repris par W15d-2 et W15d-3, sur leurs seules pages.
- `images-module-11/N11.7-remboursements-a-rapprocher.html` et `images-module-16/F16.12-affecter-mettre-en-attente.html` disent « 4674 » où comptabilite.md l. 62 dit `4684` « Remboursements aux clients à rapprocher ». Repris par W15d-1, sur sa seule page.
- Le registre signé (`images-module-1d/images-module-06-E6.8-registre-attestation-et-archives.html`) n'exporte son journal qu'en CSV, alors que emails-audit-fichiers.md l. 77 veut le CSV et le XLSX. Repris par W15f-4.
- La fenêtre de l'état du stock (`images-module-1d/images-module-05-E5.12-telecharger-etat-du-stock.html`) propose le CSV au lieu de l'Excel et la date du jour au lieu de la fin du dernier exercice (achats-et-stock.md l. 83), dans une section où la règle dit « fenêtre ». Repris par W15g-5 pour le format et l'aide ; la section reste, la page étant de la maquette unique. La fin du dernier exercice, le 31/12/2026, précède l'ouverture des ventes de Montreuil · Croix-de-Chavaux (20/03/2027) : l'état à cette date serait vide ; W15g-5 montre l'état au 30/11/2027, une date saisie.
- Le numéro « REC-MTR-00665 » du reçu de paiement, sur 58 pages (parties 06 à 09, 1d et 23, dont la page à part E23.1), ne suit pas la numérotation RP de caisse-et-clotures.md l. 120, que propose déjà `images-module-06/F6.16-fiche-facture-numero-du-recu.html`. Repris par W15g-4, sur sa seule page.
- « Ma démonstration » et « Créer ma démonstration » sont encore sur les pages à part E9.8 et N20.4, alors que demonstration.md l. 18 ne garde plus de démonstration propre à une société. Repris par W15g-1 et W15d-4.
- « (siège) » est écrit sur 111 pages (parties 13, 1c, 1d, 24, 26b), alors que societe-et-etablissements.md l. 96 dit « établissement principal », jamais « siège ».
- L'aide « Sans double authentification, PILIQI demande votre mot de passe. » de la fenêtre « Ajouter un compte de paiement » (N17.8) contredit connexion-et-securite.md l. 34 et l. 45. W15e-3 la remplace, sur sa seule fenêtre.
- `images-module-17/N17.8-reglages-fiscaux-comptes-de-paiement-des-impots.html` et `images-module-17/N17.8-ajouter-un-compte-de-paiement-des-impots.html` montrent « Modifier » sur chaque compte de paiement, alors que isolation-cabinets.md l. 75 dit qu'un compte ne se modifie jamais, un changement créant un nouveau compte. La règle l'emporte : W15e-3 et W15e-4 retirent « Modifier » de leurs pages ; les pages de départ le gardent.
- La bande de `images-module-17/R17.1-tva-envoyee-pour-accord.html` fait envoyer par la relance un message du dossier, contre declaration-de-tva.md l. 36 (QW15-10 : le même avis par la cloche et par un e-mail sans contenu). Ses dates ne s'accordent pas : « dans 18 jours » avant le 21/12/2027, avec des gestes du 13/12/2027. W15e-1 ne recopie pas cette bande.
- `images-module-17/N17.4-mon-temps-saisie-et-semaine.html` cite à l'écran et dans sa bande la ligne 41 du fichier des règles de l'équipe du cabinet, où la règle est aujourd'hui à equipe-du-cabinet.md l. 43. W15e-2 garde cette phrase de l'écran ; sa bande cite l. 43.
- La bande de `images-module-13/R13.3-dossiers-proprietaire.html` cite des lignes qui ont changé de place. W15c ne recopie pas cette bande.
- La fenêtre de démonstration d'« Ajouter un type » de charge (nom et nature biens ou services) précède QW15-4 : W15g-2 dessine les champs de charges-et-tva.md l. 31. La table des types de PILIQI (compte, nature proposée) n'est dans aucune règle : ses valeurs sur W15g-2 sont des données à relire.
- E23.1 envoie le reçu de paiement à l'adresse du client : c'est l'envoi d'un document (emails-audit-fichiers.md l. 25), pas un des e-mails de integrations-et-paiement-en-ligne.md l. 50 ; pas de contradiction.
- Le choix du type d'une charge importée depuis une pièce (T17) n'est dit par aucune règle.
- T42 : `images-module-1/C3-refus-activite-utilisee.html` verrouille « Revente d'articles » à Lyon · Les Halles, que `images-module-1/A-modification-decocher-revente.html` décoche : désaccord des données d'exemple ; le code lit la base (activites-et-limites.md l. 19).

# Étude du lot QM73 : onglets « Paie et DSN », « Juridique » et « Conseil et IS » d’un dossier

État lu : maquette au commit 30d87739 (après le plan R).

Règle : missions-du-cabinet.md l. 15 (décision de Claude du 13/12/2026) : ces onglets ne s’ouvrent qu’aux rôles qui les lisent. Question QM73 (page « Restes R (1) ») : option a, décision de Claude (option recommandée), appliquée sans attendre de réponse : la barre d’un dossier ne montre à chaque compte que les onglets qu’il lit. Une autre réponse de l’éditeur changerait ces mêmes pages.

Rôles : équipes des dossiers de R13.4-equipes-des-dossiers. P = Paie et DSN (gestionnaire de paie, signataire ; le propriétaire du cabinet sans rôle y lit les totaux du mois et l’état des DSN), J = Juridique (juriste, signataire), C = Conseil et IS (rôles qui tiennent la comptabilité : signataire, chef de mission, collaborateur comptable, assistant).

Méthode : relevé des 251 pages de dossier dont le compte a un rôle (61 conformes, 190 écarts) ; contrôle du rôle affiché par chaque page (« Votre rôle dans ce dossier ») contre R13.4 ; changement par script (etude-qm73/appliquer.py) de la seule barre d’onglets (deux formes : boutons « filtre » et onglets « tab »), sans toucher l’onglet actif ; une ligne « Changé » ajoutée à la fin de chaque bande, les lignes d’avant intactes ; copies recopiées de leur source ; vérification (etude-qm73/verif-qm73.py) : rien d’autre ne change.

## Pages changées : 175 (165 à leur place, 10 copies)

| Pages | Dossier | Compte | Barre d’avant | Barre d’après |
|---|---|---|---|---|
| 11 | 0427 | Claire D. | JC | PJC |
| 24 | 0427 | Inès B. | PJC | C |
| 2 | 0427 | Paul R. | JC | C |
| 30 | 0427 | Paul R. | PJC | C |
| 1 | 0427 | Sarah V. | JC | PC |
| 7 | 0427 | Sarah V. | P | PC |
| 8 | 0512 | Claire D. | JC | PJC |
| 2 | 0512 | Inès B. | JC | C |
| 2 | 0512 | Paul R. | JC | C |
| 3 | 0633 | Claire D. | JC | PJC |
| 1 | 0633 | Claire D. | P | PJC |
| 23 | 0633 | Inès B. | JC | C |
| 1 | 0633 | Marc L. | JC | J |
| 12 | 0633 | Paul R. | JC | C |
| 1 | 0641 | Claire D. | JC | PC |
| 1 | 0641 | Claire D. | PJC | PC |
| 4 | 0641 | Paul R. | JC | PJC |
| 3 | 0655 | Claire D. | JC | PJC |
| 9 | 0655 | Inès B. | JC | C |
| 6 | 0702 | Claire D. | JC | P |
| 13 | 0702 | Paul R. | JC | C |
| 1 | 0719 | Claire D. | C | PJC |
| 2 | 0719 | Claire D. | JC | PJC |
| 1 | 0731 | Claire D. | J | PJC |
| 5 | 0731 | Claire D. | JC | PJC |
| 2 | 0731 | Paul R. | JC | C |

## Pages laissées hors du lot : 15

- images-module-14/R14.1-case-close.html (0655, CD Claire D., barre JC, lecture a PJC) : le rôle affiché est « Collaborateur comptable », alors que R13.4 fait de Claire D. la signataire de 0655.
- images-module-14/R14.1-journal-clotures.html (0641, CD Claire D., barre JC, lecture a PC) : le rôle affiché est « Signataire », alors que R13.4 fait de Paul R. le signataire de 0641 et de Claire D. sa cheffe de mission.
- images-module-14/R14.1-role-assistante.html (0427, SV Sarah V., barre JC, lecture a PC) : le rôle affiché sur la page est « Assistante » seul, alors que R13.4 donne à Sarah V. « assistante et gestionnaire de paie » dans 0427.
- images-module-14/R14.1-ticket-ouvert.html (0641, CD Claire D., barre JC, lecture a PC) : le rôle affiché est « Signataire », alors que R13.4 fait de Paul R. le signataire de 0641 et de Claire D. sa cheffe de mission.
- images-module-14/R14.2-charges-assistante.html (0427, SV Sarah V., barre JC, lecture a PC) : le rôle affiché sur la page est « Assistante » seul, alors que R13.4 donne à Sarah V. « assistante et gestionnaire de paie » dans 0427.
- images-module-15/R15.1-echanges-consultation.html (0512, ML Marc L., barre JC, lecture a J) : le rôle affiché est « Consultation », alors que R13.4 fait de Marc L. le juriste de 0512.
- images-module-16/R16.3-pieces-assistante.html (0427, SV Sarah V., barre PJC, lecture a PC) : le rôle affiché sur la page est « Assistante » seul, alors que R13.4 donne à Sarah V. « assistante et gestionnaire de paie » dans 0427.
- images-module-17/R17.2-controles-assistante-lecture.html (0427, SV Sarah V., barre PJC, lecture a PC) : le rôle affiché sur la page est « Assistante » seul, alors que R13.4 donne à Sarah V. « assistante et gestionnaire de paie » dans 0427.
- images-module-17/R17.4-mission-lettre-non-signee.html (0641, CD Claire D., barre JC, lecture a PC) : le rôle affiché est « Signataire », alors que R13.4 fait de Paul R. le signataire de 0641 et de Claire D. sa cheffe de mission.
- images-module-18/F18.2-R16.2-fiche-chef-de-mission.html (0427, PR Paul R., barre PJC, lecture a C) : la barre montre déjà, onglets barrés mis à part, les onglets de la lecture a (C) ; les onglets barrés restent.
- images-module-23/R23.1-ventes-et-achats-clotures-paiement-en-ligne.html (0641, CD Claire D., barre JC, lecture a PC) : le rôle affiché est « Signataire », alors que R13.4 fait de Paul R. le signataire de 0641 et de Claire D. sa cheffe de mission.
- images-module-26/F26.2-fiche-chef-de-mission-atelier-morel.html (0427, PR Paul R., barre PJC, lecture a C) : la barre montre déjà, onglets barrés mis à part, les onglets de la lecture a (C) ; les onglets barrés restent.
- images-module-26/F26.2-fiche-collaboratrice-troc-multimedia.html (0655, IB Inès B., barre JC, lecture a C) : la barre montre déjà, onglets barrés mis à part, les onglets de la lecture a (C) ; les onglets barrés restent.
- images-module-26b/F14.11a-F26.2-fiche-chef-de-mission-atelier-morel.html (0427, PR Paul R., barre PJC, lecture a C) : la barre montre déjà, onglets barrés mis à part, les onglets de la lecture a (C) ; les onglets barrés restent.
- images-module-26b/F26.22-F26.2-fiche-collaboratrice-troc-multimedia.html (0655, IB Inès B., barre JC, lecture a C) : la barre montre déjà, onglets barrés mis à part, les onglets de la lecture a (C) ; les onglets barrés restent.

Les libellés « Paie et DSN » ou « Juridique » hors de la barre (pastilles des partages sur E3.11, F3.15 et F26.2-dossier-fiche-*, lignes « Par mission » de R17.4) ne sont pas des onglets et restent.

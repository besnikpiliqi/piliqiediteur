---
paths:
  - "app/Filament/Editeur/Resources/Violation*/**"
  - "app/Domain/Rgpd/**"
  - "tests/Feature/Editeur/Violations/**"
  - "tests/Browser/Editeur/Violations/**"
  - "**/*{ViolationEditeur,DemandePersonne,Violation}*"
  - "**/*{ViolationEditeur,DemandePersonne,Violation}*/**"
  - "database/migrations/*_create_violations_editeur_table.php"
---

# Violations et demandes transmises

Registre des violations de l’éditeur, fiche d’une violation, demandes des personnes transmises à une société, avec le formulaire de la procédure « Transmettre une demande d’une personne » (N25.8 et N25.17, même geste). Table : violations_editeur. La demande transmise s’écrit dans demandes_personnes, table de societe/donnees-personnelles, par l’action de cette partie-là. Les règles du registre et de la transmission (administration-de-l-editeur.md:65-66) sont dans commun/espace-de-l-editeur, avec leur ligne mère « Procédures à l’écran » ; la partie tient la l. 98.

## Boutons qui l’ouvrent

- « Violations et demandes » (entrée de menu) : administrateur de l’éditeur, opérateur

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Noter l’avis à la CNIL | N25.17 | La fenêtre note la date de l’avis à la CNIL et, s’il est tardif, le motif du retard. | `violations_editeur` | administration-de-l-editeur.md:65 |
| Prévenir les sociétés touchées | N25.17 | La fenêtre écrit l’avis dans chaque société touchée, une à la fois, et envoie l’e-mail à son propriétaire. | `violations_signalees`, `violations_editeur` | donnees-personnelles.md:41, donnees-personnelles.md:62 |
| Clore la violation | N25.17 | Prépare la clôture de la violation ; à l’approbation d’un second opérateur, elle est close. | `gestes_a_deux`, `violations_editeur` | administration-de-l-editeur.md:30, administration-de-l-editeur.md:65 |
| Transmettre | N25.17 | Crée la demande « transmise » dans la société désignée et prévient son propriétaire. | `demandes_personnes` | administration-de-l-editeur.md:66, donnees-personnelles.md:36 |
| Faire | N25.8 | La procédure « Transmettre une demande d’une personne » : le même geste que « Transmettre ». | `demandes_personnes` | administration-de-l-editeur.md:62, administration-de-l-editeur.md:66, donnees-personnelles.md:36 |
| Noter la violation | N25.17 | Inscrit la violation au registre : faits, données et personnes touchées, conséquences, mesures et date de la connaissance. | `violations_editeur` | administration-de-l-editeur.md:65 |

### Sans effet

- Transmettre une demande
- Noter une violation
- Violations
- Demandes transmises
- Ouvrir

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| N25.17 | `images-module-25/N25.17-demande-refus`, `images-module-25/N25.17-demande-transmettre`, `images-module-25/N25.17-demandes-liste`, `images-module-25/N25.17-violation-fiche`, `images-module-25/N25.17-violation-noter`, `images-module-25/N25.17-violations-registre` | Transmettre une demande : refus ; Transmettre une demande d’une personne ; Transmettre une demande ; Violations et demandes transmises ; Demandes d’une personne transmises à une société ; Violation V… |
| N25.8 | `images-module-25/N25.8-transmettre-une-demande`, `images-module-25/N25.8-transmettre-une-demande-refus` | Transmettre une demande d’une personne ; Société visée ; Ce que vous saisissez ; Ce qui va changer ; Avant ; Après ; Ce que verra la société |

## Boutons qui ouvrent

- « Violations » (N25.17) : N25.17 · Violations et demandes transmises
- « Demandes transmises » (N25.17)

## Mène à

- `editeur/a-traiter` : « Annuler »
- `editeur/connexion` : « Déconnexion »

## Tables

- `violations_editeur` : une violation de données au registre de l'éditeur ; chaque société touchée a sa ligne de `violations_signalees`, avec l'avis qu'elle a reçu et sa date, seule lue par elle.

## Lot

- L80, L84, L82

## Fichiers communs

- `commun/isolation`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/vitesse-et-tables-de-totaux`, `commun/emails-audit-et-fichiers`, `commun/outillage`, `commun/organisation`, `commun/espace-de-l-editeur`, `commun/conservation`, `commun/demandes-repetees`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`

## Règles

<!-- RÈGLES -->
administration-de-l-editeur.md:98
developpement.md:56
developpement.md:57
donnees-personnelles.md:36
donnees-personnelles.md:63
integrations-et-paiement-en-ligne.md:65

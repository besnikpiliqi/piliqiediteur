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

Registre des violations de l’éditeur, fiche d’une violation, demandes des personnes transmises à une société, avec le formulaire de la procédure « Transmettre une demande d’une personne » (N25.8 et N25.17, même geste). Table : violations_editeur. La demande transmise s’écrit dans demandes_personnes, table de societe/donnees-personnelles, par l’action de cette partie-là. Les règles du registre et de la transmission (ADM65-66) sont dans commun/espace-de-l-editeur, avec leur ligne mère « Procédures à l’écran » ; la partie tient ADM98.

## Boutons qui l’ouvrent

- « Violations et demandes » (entrée de menu) : administrateur de l’éditeur, opérateur

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Noter l’avis à la CNIL | N25.17 | La fenêtre note la date de l’avis à la CNIL et, s’il est tardif, le motif du retard. | `violations_editeur` | ADM65 |
| Prévenir les sociétés touchées | N25.17 | La fenêtre écrit l’avis dans chaque société touchée, une à la fois, et envoie l’e-mail à son propriétaire. | `violations_signalees`, `violations_editeur` | DPE41, DPE62 |
| Clore la violation | N25.17 | Prépare la clôture de la violation ; à l’approbation d’un second opérateur, elle est close. | `gestes_a_deux`, `violations_editeur` | ADM30, ADM65 |
| Transmettre | N25.17 | Crée la demande « transmise » dans la société désignée et prévient son propriétaire. | `demandes_personnes` | ADM66, DPE36 |
| Faire | N25.8 | La procédure « Transmettre une demande d’une personne » : le même geste que « Transmettre ». | `demandes_personnes` | ADM62, ADM66, DPE36 |
| Noter la violation | N25.17 | Inscrit la violation au registre : faits, données et personnes touchées, conséquences, mesures et date de la connaissance. | `violations_editeur` | ADM65 |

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

### Développement · Sécurité

- [DEV56] Violation de données (décision de Claude ; RGPD, art. 33 et 34) : une procédure de l'éditeur, écrite et testée avant la mise en production, tient le registre de chaque violation, prévient la CNIL en 72 heures pour les données dont l'éditeur est responsable, chaque société touchée par un e-mail à son propriétaire et dans son « À faire » pour les données qu'il traite pour elle, dans les 24 heures (voir « Données personnelles », « Violation, du côté de la société » ; décision de Claude), et les personnes en cas de risque élevé ; elle impose un nouveau mot de passe aux comptes qu'elle désigne (« Connexion et sécurité des comptes »), et chacun de ses gestes s'inscrit au journal d'audit.
  - [DEV57] Quand elle touche une clé de la plateforme Stripe ou le secret de ses notifications, l'éditeur suit « Administration de l'éditeur », « Compte Stripe de la plateforme » (décision de Claude, option recommandée).

### Données personnelles

- [DPE36] Demande reçue par l'éditeur (décision de Claude) : pour les données dont il est responsable (comptes, connexion, vérification), il répond dans le mois (voir « Comptes et équipe ») ; pour les données d'une société, il transmet la demande, par sa procédure « Transmettre une demande », à la seule société que la personne désigne par son SIREN ou sa dénomination exacte, dans son « À faire », un e-mail prévenant son propriétaire, sans jamais chercher la personne dans une société ni dans plusieurs, et lui répond seulement : « Si cette entreprise utilise PILIQI, nous lui avons transmis votre demande : c'est elle qui vous répond. » ; chaque transmission s'inscrit au journal de l'éditeur (RGPD, art. 28, § 3, a et e).

### Données personnelles · Lectures permises hors portée

- [DPE63] Pour l'éditeur, la seule société que désigne le SIREN ou la dénomination exacte donnés par une personne (dénomination, état, propriétaire à prévenir), pour lui transmettre une demande dans son « À faire » ; aucune donnée de l'activité de cette société (décision de Claude).

### Administration de l'éditeur · Lectures permises hors portée

- [ADM98] Dans la procédure d'une violation qui touche une clé de la plateforme Stripe ou le secret de ses notifications, la liste des sociétés qui ont un compte Stripe connecté (uuid, SIREN), pour l'avis, une société à la fois (voir « Intégrations et paiement en ligne ») (décision de Claude, option recommandée).

### Intégrations et paiement en ligne · Lectures permises hors portée

- [IPL65] Pour l'éditeur, dans sa procédure d'une violation de données qui touche une clé de la plateforme Stripe ou le secret de ses notifications : la liste des sociétés qui ont un compte connecté (uuid, SIREN), pour envoyer l'avis à chacune, une société à la fois, sans aucune autre donnée de leurs comptes (décision de Claude, option recommandée).

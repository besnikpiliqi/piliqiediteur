---
paths:
  - "app/Domain/Comptabilite/**/LivreDesRecettes*"
  - "app/Domain/Comptabilite/**/RegistreDesAchats*"
  - "app/Domain/Comptabilite/**/RegimeMicro*"
  - "app/Filament/Societe/**/LivreDesRecettes*"
  - "app/Filament/Societe/**/RegistreDesAchats*"
  - "tests/**/LivreDesRecettes*"
  - "tests/**/RegistreDesAchats*"
  - "tests/**/RegimeMicro*"
---

# Livres du micro-entrepreneur

Régime micro d'une entreprise individuelle : livre des recettes et registre des achats édités depuis les documents, cumuls et plafonds, alertes, passage au régime réel et retour au micro. Les deux boutons lisent les mêmes règles et les mêmes tables de cumuls : une seule partie.

## Boutons qui l’ouvrent

- « Livre des recettes » (entrée de menu) : Propriétaire d’une entreprise individuelle au régime micro
- « Registre des achats » (entrée de menu) : Propriétaire d’une entreprise individuelle au régime micro qui vend des marchandises ou de l’hébergement, ou qui est en franchise en base

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |

### Sans effet

- Télécharger (PDF)
- Télécharger (tableur)

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| C11.6 | `images-module-11/C11.6-micro-entrepreneur-livres-seulement` | Livre des recettes ; Période ; Ce que la loi ne demande pas au régime micro |
| N11.13 | `images-module-11/N11.13-apercu-pdf-livre-recettes-micro-entrepreneur`, `images-module-11/N11.13-apercu-pdf-registre-achats-micro-entrepreneur`, `images-module-11/N11.13-livre-des-recettes`, `images-module-11/N11.13-livre-sans-recette`, `images-module-11/N11.13-registre-des-achats`, `images-module-11/N11.13-registre-non-demande` | Livre des recettes ; Période ; Registre des achats ; Récapitulatif par année |
| N11.15 | `images-module-1d/images-module-11-N11.15-fenetre-rester-au-regime-micro` | ATELIER LEMOINE ; Bonjour R. Lemoine ; À faire |

## Boutons qui ouvrent

- « i » (N11.13)
- « Rester au régime micro » (N11.15)

## Mène à

- `acces/connexion` : « Déconnexion »
- `societe/parametres-fiscaux` : « Voir les réglages fiscaux »
- `societe/tableau-de-bord` : « Annuler », « Fermer », « Rester au régime micro »

## Tables

- Aucune à elle.

## Lot

- L105

## Fichiers communs

- `commun/isolation`, `commun/isolation-espace-de-la-societe`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/vitesse-et-tables-de-totaux`, `commun/outillage`, `commun/versions-des-regles-fiscales`, `commun/organisation`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

### Régime micro et régime réel

- [RMR12] Régime micro et régime réel d'une entreprise individuelle : tant qu'une entreprise individuelle est au régime micro (micro-BIC, CGI, art. 50-0 ; micro-BNC, art. 102 ter ; voir « Société et établissements », « Régime d'imposition des bénéfices »), PILIQI ne lui tient, dans le forfait, que ses livres obligatoires, son livre des recettes et, s'il le doit, son registre des achats (C. com., L. 123-28 et D. 123-205-1 ; voir « E-mails, journal d'audit, téléchargements, fichiers reçus »), qu'il montre par période dans sa comptabilité, ni clôture, ni inventaire, ni comptes annuels, ni liasse, ni FEC, dont la loi le dispense ; dès le jour où un régime réel s'applique, PILIQI tient ce que la loi demande à ce régime avec « Comptabilité », grisée tant qu'aucun régime réel n'est enregistré (voir « Abonnements, forfait et fonctions », « Ce qui ne sert pas à une société ») ; le détail suit (ci-dessous, « Régime micro, exercice » et les lignes qui la suivent) (décision de Claude).
- [RMR13] Régime micro, exercice : l'exercice d'une entreprise individuelle au régime micro ou à la déclaration contrôlée est l'année civile, son mois de fin d'exercice décembre, montré sans choix (BOI-BIC-DECLA-10-30, § 80 ; BOI-BNC-DECLA-20-10, § 10) (décision de Claude, option recommandée).
- [RMR14] Régime micro, cumuls du plafond (décision de Claude, option recommandée) : au régime micro, PILIQI tient pour la société, en centimes HT, par année civile, sur les ventes de tous ses établissements, dans une table de totaux par établissement et par jour, écrite dans la transaction du document ou de l'encaissement :
  - [RMR15] au micro-BIC, sur chaque document émis, à sa date, avoirs déduits (créances acquises, BOI-BIC-DECLA-10-10-20, § 10), trois cumuls : toutes les ventes ; les services, hors la restauration sur place et la nuitée d'un hôtel de tourisme ; les nuitées d'un meublé de tourisme « non classé » ou « en attente de classement », d'après la nature et la catégorie de l'hébergement (voir « Hébergement, chantiers et location », « Un établissement « Hébergement » a au moins un hébergement ») ; une ligne sur la marge compte pour son chiffre d'affaires ; n'y entrent ni les débours, ni la taxe de séjour, ni les dépôts de garantie, ni une ligne « Cession d'un bien d'investissement de la société » (§ 1) ;
  - [RMR16] au micro-BNC, un cumul : la base HT, dans la répartition des encaissements, de chaque encaissement reçu dans l'année, remboursements notés déduits, sans les débours ni la taxe de séjour (BOI-BNC-DECLA-20-10, § 40 et 80).
- [RMR17] Régime micro, plafonds, dans la liste datée des seuils (voir « Développement », « Seuils datés ») : pour 2026 à 2028, micro-BIC 203 100 € pour toutes les ventes, 83 600 € pour les services, 15 000 € pour les meublés de tourisme non classés ; micro-BNC 83 600 € (BOI-BAREME-000044, publié le 19/08/2026) ; l'année N se juge par le chiffre d'affaires de N-1 et de N-2 comparé aux plafonds de N (BOI-BIC-DECLA-10-10-10, § 1 et 40) (décision de Claude, option recommandée) :
  - [RMR18] une année dépasse quand un de ses cumuls excède son plafond, un cumul égal restant dessous, chaque cumul du micro-BIC ayant son plafond (BOI-BIC-DECLA-10-10-20, § 70) ;
  - [RMR19] l'année du début d'activité se ramène à l'année : elle dépasse quand cumul × 365 > plafond × jours d'activité de cette année, en entiers, sans arrondi, sur 365 même une année bissextile ; elle et l'année qui suit restent toujours au micro (BOI-BIC-DECLA-10-10-20, § 30 et 35 ; BOI-BNC-DECLA-20-10, § 132 à 135).
- [RMR20] Régime micro, alertes : PILIQI ne change jamais le régime de lui-même et ne bloque rien, aucune vente ni aucun document ; il prévient, dans l'« À faire » de l'espace de la société, le propriétaire et l'administrateur qui peut modifier les réglages fiscaux, sans montant ; la première alerte reste jusqu'au 31/12 de [année + 1], la deuxième jusqu'au 31/12 de [année], si la suivante ne l'a pas remplacée avant, et toutes s'arrêtent dès qu'un régime réel est enregistré, même pour une date à venir (durée des alertes : décision de Claude, option recommandée) :
  - [RMR21] au premier dépassement d'une année, l'année d'avant restée dessous : « Le plafond du régime micro est dépassé en [année]. Si [année + 1] le dépasse aussi, le régime réel s'appliquera au 01/01/[année + 2]. » ;
  - [RMR22] au premier dépassement d'une année, l'année d'avant l'ayant dépassé : « [année − 1] et [année] dépassent le plafond du régime micro : si l'année finit au-delà, le régime réel s'appliquera au 01/01/[année + 1]. » ;
  - [RMR23] le 1er janvier de N, N-2 et N-1 ayant dépassé : « [N-2] et [N-1] ont dépassé le plafond du régime micro : le régime réel s'applique depuis le 01/01/[N]. Enregistrez-le dans les réglages fiscaux. », jusqu'à ce que le régime réel soit enregistré ou que le propriétaire écrive pourquoi l'entreprise reste au micro, ce motif gardé au journal d'audit de la société ;
  - [RMR24] l'aide dit que PILIQI ne voit pas les ventes faites hors de PILIQI, ni, au micro-BNC, les recettes qui reviennent à l'exploitant d'une société ou d'un groupement (BOI-BNC-DECLA-10-10, § 170), que l'année de début d'activité se ramène à l'année, sauf pour une entreprise saisonnière, et que la franchise en base de TVA a ses propres plafonds.
- [RMR25] Régime réel, date d'effet (décision de Claude, option recommandée) : le régime réel prend effet un 1er janvier (BOI-BIC-DECLA-10-30, § 80), celui qui suit deux années de suite au-delà du plafond, ou celui de l'année que vise l'option, ou le jour du début d'activité pour une option prise dès la création (§ 50 et 100) ; il s'enregistre même passé, au 1er janvier de l'année en cours ou de la précédente, ou au jour du début d'activité s'il tombe dans l'une d'elles, l'option pouvant se prendre après ce jour (§ 10 ; BOI-BNC-DECLA-10-10, § 130 et 140) ; rien d'émis ne change, et ni la règle des documents déjà émis ni celle des périodes déclarées de « TVA exigible et régimes de TVA » ne s'y appliquent.
- [RMR26] Régime réel, avant la date d'effet (décision de Claude, option recommandée) : PILIQI montre les livres du micro-entrepreneur et les cumuls ; un régime réel enregistré pour une date à venir se montre « À venir » ; dès son enregistrement, avec « Comptabilité », la tenue du premier exercice se choisit et son bilan d'ouverture se prépare en brouillon, qui ne se valide qu'une fois la date d'effet venue, et sans elle le message de la ligne suivante s'affiche.
- [RMR27] Régime réel, ce qui se tient dès cette date (décision de Claude, option recommandée) :
  - [RMR28] avec « Comptabilité », la comptabilité générale de la société, la tenue de chaque exercice au choix du propriétaire (voir « Comptabilité de la société », « Tenue de chaque exercice »), le premier exercice s'ouvrant à la date d'effet par un bilan d'ouverture (voir « Comptabilité de la société : clôture, banque et trésorerie », « Bilan d'ouverture ») ;
  - [RMR29] sans « Comptabilité », chaque exercice est « Tenue hors de PILIQI » (voir « Comptabilité de la société », « Tenue sans la fonction ») ; la page de la comptabilité dit au propriétaire « Votre entreprise n'est plus au régime micro : la loi lui demande une comptabilité, que PILIQI tient avec « Comptabilité ». », avec « Ajouter cette fonction » (C. com., L. 123-12, allégé au régime réel simplifié par L. 123-25 à L. 123-27 ; à la déclaration contrôlée, CGI, art. 99) ; dès qu'un régime réel est enregistré, même pour une date à venir, un message marqué « Important », en tête de l'« À faire » de l'espace de la société, comme les alertes du régime micro, rappelle au propriétaire les fonctions : « Votre entreprise passe au régime réel : la loi lui demande une comptabilité. Dans PILIQI, « Comptabilité » la tient, et « Votre comptable » la partage avec votre comptable. Ajoutez les fonctions qui vous conviennent. », avec « Changer vos fonctions et vos options » ; il reste jusqu'à l'ajout de « Comptabilité », ou jusqu'à ce que le propriétaire choisisse « J'ai compris », ce choix gardé au journal d'audit de la société ; avec « Comptabilité », il ne s'affiche pas (message : décision de l'éditeur ; place, texte et « J'ai compris » : décision de Claude, option recommandée) ;
  - [RMR30] les livres du micro-entrepreneur s'arrêtent la veille ; une date d'effet passée fait lister, à qui tient la comptabilité, ou au propriétaire sans « Comptabilité », les livres déjà téléchargés pour des jours passés au réel.
- [RMR32] Retour au micro (décision de Claude, option recommandée) : le régime micro revient le 1er janvier qui suit une année au réel de plein droit restée sous le plafond, sauf option pour le réel, ou, après une option, à sa renonciation (BOI-BIC-DECLA-10-10-10, § 50 ; BOI-BIC-DECLA-10-30, § 80 et 130 ; BOI-BNC-DECLA-20-10, § 120 ; BOI-BNC-DECLA-10-10, § 150) :
  - [RMR33] au 1er janvier, quand les ventes que PILIQI voit de l'année finie restent sous le plafond d'une entreprise au réel « Plafond du micro dépassé », l'« À faire » le dit, pour information : « D'après les ventes que PILIQI voit, [année] reste sous le plafond du régime micro : le régime micro s'applique au 01/01/[année + 1], sauf option pour le régime réel. » ;
  - [RMR34] le retour s'enregistre au 1er janvier, même passé ; le dernier exercice au réel finit le 31 décembre qui précède, raccourci s'il le faut (exercice de liaison, BOI-BIC-DECLA-10-30, § 130), et se clôture comme tout exercice, sans à-nouveaux dans l'année au micro ;
  - [RMR35] un exercice déjà ouvert pour l'année du retour garde ses écritures validées, lisible, sans clôture ni FEC, marqué « Exercice sans objet : régime micro depuis le 01/01/[année]. ».

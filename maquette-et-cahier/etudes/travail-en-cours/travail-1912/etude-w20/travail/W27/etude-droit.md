# Étude de droit W27 : ce qu'un établissement sans caisse garde dans PILIQI

Droit pris : celui en vigueur le 22/12/2026, plus les textes déjà publiés qui s'appliqueront ensuite (TVA dans le CIBS au 01/01/2027). Toutes les sources ont été lues le 22/12/2026. Leurs liens et leurs versions sont au point 11.

Légifrance et economie.gouv.fr ont refusé la lecture automatique (erreur 403 ou défi anti-robot). Les deux ordonnances ont donc été lues dans leur copie du Journal officiel, en PDF, reprise par AIDA (INERIS). La loi n° 2026-534 a été lue dans une copie PDF du JO du 26/06/2026 (texte 1), rangée dans le dossier des sources. Les articles du code monétaire et financier et du code pénal ont été lus dans leur résumé officiel sur service-public.fr. Il faut relire ces articles sur Légifrance avant le lot qui les code.

## 0. En bref

1. Le mot « caisse » a deux sens, à ne pas mélanger.
   - **La fonction de caisse au sens de la loi.** C'est le fait de noter dans un logiciel le paiement d'un client particulier, en dehors de la comptabilité (BOFiP, BOI-TVA-DECLA-30-10-30, § 30). Un établissement qui n'a que des factures l'a aussi : il suffit qu'il note sur une facture le paiement d'un particulier, dans n'importe quel mode, même par virement ou en ligne (§ 10, 30 et 40).
   - **Le module « Caisse » de PILIQI.** C'est la vente au comptoir : tickets, caisses personnelles, fond de caisse, comptage, tables. C'est ce module qui devient une option.
2. Pour cette raison, ce qui suit reste dans **tout établissement**, avec ou sans l'option, cabinet compris :
   - le registre signé ;
   - les clôtures du jour, du mois et de l'exercice, avec leurs grands totaux ;
   - la conservation, l'archivage et la restitution au format de l'administration ;
   - l'attestation de l'éditeur ;
   - la version de PILIQI visible.

   La loi l'exige dès qu'un particulier paie et que le paiement se note dans PILIQI. PILIQI le garde aussi dans les autres cas, parce qu'il ne peut pas savoir d'avance qui sera le client. La règle actuelle va déjà dans ce sens (`caisse-et-clotures.md`, l. 17).
3. Sans l'option, les clôtures se font seules, à minuit du calendrier de l'établissement. Il n'y a ni bouton « Clôturer la journée », ni ticket Z imprimé, ni caisse personnelle, ni fond de caisse, ni comptage.
4. **Espèces sans caisse.** Elles restent permises. Elles se notent depuis la facture et se rangent « Hors des caisses », avec les mêmes plafonds, et entrent signées dans le registre et dans la clôture du jour. Refuser des billets ayant cours légal est une contravention (code pénal, R. 642-3).
5. **E-reporting.** Les ventes aux particuliers se déclarent en données additionnées par jour, et les paiements des services par jour d'encaissement. Rien ne lie ces données à une clôture de caisse.
6. **Le cabinet d'expertise comptable** n'a jamais le module Caisse. Il garde le registre, les clôtures automatiques, l'archive et l'attestation, sur une page dont le nom ne contient pas le mot « caisse ». Il est dans le champ de la loi dès qu'un seul client particulier lui paie des honoraires notés dans PILIQI (missions du foyer fiscal, par exemple).
7. **Numéro de l'article.** Au 01/01/2027, l'article de la loi sur les logiciels de caisse est bien l'**art. L. 216-40 du CIBS**. L'ordonnance n° 2025-1247 l'avait numéroté L. 216-48. L'ordonnance n° 2026-671 l'a renuméroté L. 216-40 (son art. 3 remplace l'annexe de 2025-1247 par son annexe A ; tableau du 15° de son art. 2). Les règles citent donc le bon numéro.
   - L'art. 286 du CGI ne disparaît pas le 01/01/2027. L'ordonnance n° 2025-1247 (art. 15) reporte l'abrogation des « Articles 286 et 286 bis » jusqu'à l'entrée en vigueur des textes réglementaires qui les reprendront, et l'ordonnance n° 2026-671 n'a pas changé cette ligne. Le 3° bis de l'art. 286 reste donc en vigueur après le 01/01/2027, avec l'attestation (loi n° 2026-103) et la restitution au format de l'administration (loi n° 2026-534). Le rescrit BOI-RES-TVA-000253 (§ 2.3) dit de même que les dispositions déclassées restent applicables.
   - Une réserve demeure. La loi n° 2026-534 avait ajouté « et de restitution » à L. 216-48 dans son texte de 2025. Le nouveau L. 216-40, publié le 28/07/2026, ne contient pas ce mot. Et le nouveau texte de 1770 duodecies ne nomme que le « certificat » (point 2.7).

## 1. Tableau de synthèse

« Sans le module » veut dire un établissement qui n'a pas l'option « Caisses » : seulement des factures, des devis, des avoirs et des paiements notés.

| Élément | Exigé par la loi sans le module ? | Source | Gardé par PILIQI sans le module ? | Comment |
|---|---|---|---|---|
| Registre signé : inaltérabilité, empreinte, chaînage, traces des corrections | Oui, dès qu'un particulier paie et que le paiement se note | BOFiP § 10, 30, 40, 80 à 120 ; CGI 286, I, 3° bis ; CIBS L. 216-40 au 01/01/2027 | Oui, pour tout établissement | Automatique, lisible sur la page du registre |
| Données ligne par ligne : numéro, date et heure, TTC, lignes, paiement et mode, corrections | Oui | BOFiP § 50 | Oui | Automatique |
| Numéro de caisse sur chaque ligne | Non pour un logiciel de facturation | BOFiP § 50, remarque | Non : un paiement noté hors du module porte la rubrique « Hors des caisses », dans la suite « paiements » du registre | Automatique |
| Clôtures du jour, du mois et de l'exercice, avec grand total et total perpétuel | Oui en principe. Une tolérance permet à un logiciel de facturation de s'en passer s'il donne le chiffre d'affaires d'une période sur demande | BOFiP § 170 et sa remarque | Oui (choix de PILIQI : la tolérance ne vise que les logiciels de facturation, et PILIQI est un logiciel à plusieurs fonctions) | Automatique à minuit, sans geste |
| Bouton « Clôturer la journée » | Non | Aucune exigence de geste | Non, seulement avec le module | Absent |
| Ticket Z imprimé | Non : la loi exige la clôture, pas une impression | BOFiP § 170 et 180 | Non, seulement avec le module | La clôture se lit et se télécharge sur sa page |
| Conservation | Oui, 6 ans | LPF L. 102 B ; BOFiP § 155 ; § 200 pour la conservation dans le module | Oui, 10 ans (`conservation-et-effacements.md`) | Automatique |
| Archivage : au moins par an ou par exercice, format ouvert, notice en français, traçabilité | Oui, sans tolérance | BOFiP § 220 à 260 | Oui | Automatique, archives téléchargeables |
| Restitution au format des normes de l'administration | Oui, dès que la norme est publiée | CGI 286, I, 3° bis, dernier alinéa (loi 2026-534, art. 87, II) | Oui | Automatique |
| Attestation de l'éditeur | Oui comme preuve : certificat ou attestation | BOFiP § 1, 270 à 390 ; ACTU-2026-00073 ; BOI-LETTRE-000242 | Oui, par établissement et par version majeure | Téléchargeable |
| Version de PILIQI visible | Oui : l'assujetti doit montrer la version qu'il utilise | BOI-CF-COM-20-60, § 90 | Oui | Visible sur la page du registre |
| Journal des événements | Oui : traces des corrections et des événements | BOFiP § 50 et 80 à 120 | Oui | Automatique |
| E-reporting des ventes aux particuliers | Oui, à leur date (01/09/2026 ou 01/09/2027) | CGI 290 ; DGFiP, fiche des données de transaction | Oui | Par jour, depuis les données de la journée |
| E-reporting des paiements des services | Oui | CGI 290 A ; DGFiP, fiche des données de paiement | Oui | Par jour d'encaissement |
| Paiement en espèces noté sur une facture | Permis dans les plafonds | C. mon. fin. L. 112-6, D. 112-3 ; code pénal R. 642-3 | Oui | Rangé « Hors des caisses » |
| Tickets | Non | Aucune obligation de ticket pour vendre | Non, seulement avec le module | Absent |
| Caisses personnelles, fond de caisse, comptage, écarts | Non | Aucune | Non, seulement avec le module | Absent |
| Ventes en attente, tables, addition, choix de remise du ticket | Non | Aucune | Non, seulement avec le module | Absent |
| Relevés « Ma caisse » et « Les caisses » | Non | Aucune | Non. Les relevés « Hors des caisses » restent lisibles dans la clôture | Absent |
| Terminal de paiement à montrer lors d'un contrôle | Oui pour la société, en dehors de PILIQI | LPF L. 80 O ; CGI 1770 quaterdecies (7 500 € par terminal) | Rien à coder. L'aide peut le rappeler | Information seulement |

## 2. Ce que dit la loi

### 2.1 Qui est dans le champ

- **L'obligation.** Elle vise l'assujetti à la TVA qui vend à des clients non assujettis, c'est-à-dire des particuliers, et qui enregistre leurs paiements dans un logiciel ou un système de caisse (BOFiP § 1).
  - Personne n'est obligé de s'équiper d'un logiciel.
  - Un facturier papier, ou un tableur qui ne garde rien en mémoire, n'entre pas dans le champ.
- **Les opérations visées.** Ce sont celles qui ne donnent pas lieu à une facture obligatoire (§ 10).
  - Au 01/01/2027, ce sont les opérations « qui ne sont pas soumises à l'obligation de facturation prévue à l'article L. 216-30 » (CIBS L. 216-40).
  - L. 216-30 rend la facture obligatoire quand le client est un assujetti ou une personne morale non assujettie. Une vente à un particulier reste donc dans le champ, même si une facture lui est remise.
  - Le BOFiP le dit aussi : remettre volontairement une facture à un particulier ne fait pas sortir du champ (§ 10).
- **La fonction de caisse** (§ 30). Est visé tout logiciel qui mémorise et enregistre, en dehors de la comptabilité, les paiements reçus en échange d'une vente.
  - Tous les modes de paiement sont visés, paiement en ligne compris.
  - Les terminaux de paiement utilisés seuls ne sont pas visés.
  - Un brouillard de comptabilité reste dans le champ.
  - Une seule exception : l'enregistrement du paiement fait d'office une écriture définitive en comptabilité, sur-le-champ et sans geste.
- **L'exception de l'écriture comptable ne s'applique pas à PILIQI.** Dans PILIQI, l'écriture d'un paiement naît validée dans la même transaction (`comptabilite.md`, l. 26). Mais le paiement s'enregistre aussi en dehors de la comptabilité : documents, relevés, clôtures, e-reporting. Et dans les formules sans la tenue de la comptabilité, ces écritures ne sont que des « écritures de gestion », pas le livre-journal (l. 13 et 38). PILIQI ne peut donc pas s'appuyer sur cette exception.
- **Tout logiciel ayant une fonction de caisse est visé** (§ 40) : caisse, comptabilité, gestion ou facturation.
  - Un logiciel de gestion qui suit les encaissements des particuliers doit être sécurisé.
  - Dans un logiciel à plusieurs fonctions, seule la fonction de caisse doit l'être.
- **La FAQ d'impots.gouv** (modifiée le 14/10/2026) le dit en clair : dès que l'on utilise un logiciel qui a une fonction de caisse, on entre dans le champ.

**Conclusion.** Un établissement sans le module Caisse qui note sur ses factures les paiements de clients particuliers est dans le champ, comme un établissement qui vend au comptoir.

### 2.2 Les tolérances du logiciel de facturation, et pourquoi PILIQI ne s'appuie pas sur toutes

Le BOFiP définit le logiciel de facturation comme un logiciel qui émet des factures entre assujettis (§ 40). S'il a une fonction de caisse, il suit le droit commun, avec trois tolérances.

- **§ 50 : pas de numéro de caisse.** PILIQI peut s'en servir. Un paiement noté hors du module porte la rubrique « Hors des caisses », dans la suite « paiements » du registre : ce n'est pas une septième suite.
- **§ 170, remarque : pas de clôtures.** Elle est admise « sous réserve qu'en cas de contrôle [le logiciel puisse] fournir, à la demande de l'administration, le total du chiffre d'affaires enregistré pour une période déterminée ». PILIQI ne s'en sert pas, pour quatre raisons.
  1. PILIQI est un logiciel à plusieurs fonctions, et l'option peut être activée à tout moment. La tolérance a été écrite pour un logiciel de facturation pur. Rien n'assure qu'elle couvre un logiciel qui est aussi une caisse.
  2. Les clôtures portent le grand total et le total perpétuel. Le BOFiP précise que les compteurs ne repartent à zéro qu'au changement de logiciel, pas à un changement de version. Activer l'option plus tard n'est pas un changement de logiciel. Si les clôtures commencent dès le premier jour, le total perpétuel reste continu.
  3. La clôture du jour sert à recouper l'e-reporting des ventes aux particuliers, qui se fait par jour. Elle n'en est pas la source (point 5).
  4. Un seul moteur de clôtures pour tous les établissements évite deux façons de faire et deux séries de tests.
- **§ 200 : conservation dans le module où les données sont créées.** PILIQI peut s'en servir. L'archivage (§ 220 à 260) reste exigé, sans tolérance.

### 2.3 Tolérance quand tous les paiements passent par une banque (§ 35 et 37)

- Le BOFiP met hors du champ l'assujetti dont **tous** les paiements passent directement par un établissement de crédit (ou une banque de l'Union).
- La tolérance tombe dès qu'un seul paiement est reçu autrement, quelle qu'en soit l'importance : espèces, chèques cadeaux, etc. (exemple 3).
- Un prestataire de paiement ne suffit que s'il a lui-même ce statut (exemple 2).
- Pour le paiement en ligne de PILIQI (Stripe Connect), le statut d'établissement de crédit de l'intermédiaire n'a pas été vérifié. L'étude n'affirme rien à ce sujet.

**Conclusion.** PILIQI ne bâtit rien sur cette tolérance. Le socle reste le même, comme le dit déjà `caisse-et-clotures.md` (l. 17).

### 2.4 Ventes toutes faites à des professionnels

- Un assujetti dont **toutes** les ventes vont à des professionnels est hors du champ (§ 10).
- Avec une clientèle mixte, il est dans le champ.
- PILIQI ne peut pas garantir d'avance qu'aucun particulier ne paiera jamais. Une seule facture d'un particulier, payée et notée, fait entrer dans le champ. La loi n'exige le registre qu'à partir de ce jour. PILIQI choisit pourtant de le tenir depuis le début, pour que la preuve existe déjà ce jour-là, sans bascule à faire.

**Conclusion.** Même socle pour tous, sans case « je ne vends qu'à des professionnels ».

### 2.5 Franchise, forfait agricole, opérations exonérées, territoires sans TVA

- Le BOFiP (§ 25) et la FAQ excluent :
  - la franchise en base (CIBS L. 233-1) ;
  - le remboursement forfaitaire agricole (CIBS L. 255-10) ;
  - les opérations toutes exonérées.
- Les non-établis sont aussi exclus (§ 20).
- En Guyane, à Mayotte, à Saint-Martin, à Saint-Barthélemy et à Saint-Pierre-et-Miquelon, la TVA ne s'applique pas, et l'obligation, qui suit la TVA, non plus.
- PILIQI garde quand même le socle (`caisse-et-clotures.md`, l. 17). Ce n'est pas exigé : c'est un choix de PILIQI pour garder un seul moteur. Les aides ne disent jamais que la loi l'impose (l. 117).

### 2.6 La preuve, les contrôles et les amendes

- **La preuve.** C'est un certificat d'un organisme accrédité ou une attestation individuelle de l'éditeur (BOFiP § 1 et 270).
  - La loi de finances pour 2026 (n° 2026-103 du 19/02/2026, art. 125) a rétabli l'attestation à compter du 21/02/2026 (ACTU-2026-00073).
  - La loi de finances pour 2025 avait prévu de la supprimer au 01/03/2026, puis au 31/08/2026. Cette suppression est annulée.
  - Le modèle est BOI-LETTRE-000242. Il parle de « logiciel / système de caisse » et de « fonctionnalités de caisse de ce logiciel ». Le document lui-même garde donc ces mots, même pour un cabinet.
- **L'amende de l'art. 1770 duodecies du CGI.** Elle est de 7 500 € par logiciel non justifié (BOI-CF-INF-20-10-20, § 550 à 580).
  - Elle s'applique aussi au refus du contrôle.
  - Elle ne demande aucune preuve de fraude.
  - Le contribuable a 60 jours pour se mettre en règle, faute de quoi l'amende peut s'appliquer de nouveau.
- **Le contrôle sur place, à l'improviste** (LPF L. 80 O, réécrit par la loi n° 2026-534, art. 87, I).
  - L'agent vérifie le « certificat » « pour chacun des logiciels ou systèmes de caisse » détenus, et se fait présenter les terminaux de paiement.
  - Un procès-verbal est dressé. L'assujetti a 30 jours pour fournir le certificat, faute de quoi l'amende de 1770 duodecies s'applique.
  - L'administration vérifie la preuve, certificat ou attestation individuelle, pour chaque logiciel détenu, « quelle qu'en soit l'utilisation faite par l'assujetti » (BOI-CF-COM-20-60, § 10, 20 et 80). L'assujetti doit pouvoir montrer la version qu'il utilise, et les agents vérifient que la preuve correspond à cette version (§ 90). Le BOFiP actuel lit donc encore L. 80 O comme admettant l'attestation.
- **Le terminal de paiement non présenté.** L'amende est de 7 500 € par appareil (CGI 1770 quaterdecies, créé par la loi n° 2026-534). Elle vise la société, pas PILIQI.
- **L'éditeur.** Fournir sciemment des fonctions de fraude est puni par le code pénal, art. 323-3 et 323-3-1 (BOI-CF-INF-20-10-20, section XVII). Établir une fausse attestation est puni par l'art. 441-1 (BOFiP § 400 à 420).

### 2.7 Calendrier 2027 et numéros des articles

- La TVA passe dans le CIBS le 01/01/2027 (ordonnance n° 2025-1247, art. 49). Cette date avait d'abord été fixée au 01/09/2026 ; l'ordonnance n° 2026-671, art. 17, l'a reportée au 01/01/2027.
- Le texte d'arrivée est l'annexe A de l'ordonnance n° 2026-671. Elle remplace l'annexe de 2025-1247 (art. 3) ; le 15° de l'art. 2 corrige les renvois. Elle renumérote la sous-section des factures :
  - la facture obligatoire passe de L. 216-38 à **L. 216-30** ;
  - les exceptions passent de L. 216-39 à **L. 216-31** ;
  - les logiciels de caisse passent de L. 216-48 à **L. 216-40**.
- Le texte de L. 216-40, publié au JO du 28/07/2026, lu le 22/12/2026 : « Un décret détermine les caractéristiques auxquelles répondent les systèmes informatisés, logiciels ou systèmes de caisse que l'assujetti doit utiliser pour comptabiliser les opérations qu'il effectue à titre onéreux et qui ne sont pas soumises à l'obligation de facturation prévue à l'article L. 216-30. Ces procédés satisfont à des conditions d'inaltérabilité et de sécurisation, ainsi qu'aux conditions de conservation et d'archivage des données prévues à l'article L. 102 B du livre des procédures fiscales, qui permettent le contrôle de celles-ci par l'administration. »
- **L'art. 1770 duodecies du CGI réécrit.** Ordonnance n° 2025-1247, art. 11, I, 9° ; renvois corrigés par 2026-671, art. 2, 15°.
  - Il vise qui « effectue des livraisons de biens et des prestations de services non soumises à l'obligation de facturation résultant des articles L. 216-30 et L. 216-31 du [CIBS] et enregistre ces opérations au moyen d'un logiciel ou d'un système de caisse ».
  - L'amende tombe faute de produire « le certificat » attestant que ces logiciels respectent L. 216-40.
  - L. 80 O, dans la rédaction de la loi n° 2026-534 et dans celle de l'ordonnance (29° de son art. 12), ne parle aussi que du « certificat ».
- **Est-ce que l'attestation vaut encore après le 31/12/2026 ?** Oui, selon la lecture de cette étude, avec une réserve. Aucun texte lu ne le dit en toutes lettres : le rescrit BOI-RES-TVA-000253 ne nomme ni la caisse ni l'attestation. C'est une déduction, fondée sur trois textes.
  - Ordonnance n° 2025-1247, art. 15 : l'abrogation des « Articles 286 et 286 bis » du CGI ne prend effet qu'à l'entrée en vigueur des textes réglementaires qui les reprendront (sur le fondement de L. 215-26 du CIBS). L'ordonnance n° 2026-671 n'a pas changé cette ligne. L'art. 286, I, 3° bis, avec l'attestation rétablie par la loi n° 2026-103 et la restitution ajoutée par la loi n° 2026-534, reste donc en vigueur après le 01/01/2027.
  - BOI-RES-TVA-000253 (07/10/2026), § 2.3 : les dispositions déclassées dont l'abrogation est reportée restent applicables. § 2.1 : toute la doctrine reste opposable, donc le BOFiP qui admet l'attestation (§ 270 et suivants) et son modèle (BOI-LETTRE-000242).
  - BOI-CF-COM-20-60 (§ 20, 80 et 90) lit déjà L. 80 O, dans sa rédaction de 2026, comme admettant le certificat ou l'attestation.
  - La réserve : le texte de 1770 duodecies réécrit (ordonnance n° 2025-1247, art. 11, I, 9°) et celui de L. 80 O ne citent que le « certificat ». De plus, l'ordonnance réécrit 1770 duodecies en remplaçant des mots (« par la production du certificat prévus au 3° bis… ») que la loi n° 2026-103 a changés depuis (le BOFiP actuel cite « la production de l'attestation ou du certificat », BOI-CF-INF-20-10-20). Le texte exact de 1770 duodecies au 01/01/2027 est donc à relire sur Légifrance. La règle S073 de `lois-a-relire.md` reste ouverte, à relire au premier BOFiP publié après le 01/01/2027.
- **La restitution au format de l'administration.** La loi n° 2026-534 (art. 87, III) a ajouté « et de restitution » à L. 216-48 dans le texte de 2025-1247. Le L. 216-40 de 2026-671, publié un mois plus tard, ne contient pas ce mot. L'obligation reste écrite à l'art. 286, I, 3° bis, dernier alinéa, du CGI, dont l'abrogation est reportée (art. 15 ci-dessus). Elle reste donc applicable après le 01/01/2027. Le § 2.7 du rescrit, qui vise les changements faits dans le seul CGI, ne couvre pas ce cas à la lettre, puisque la loi n° 2026-534 a aussi touché le CIBS.
- **Les références au CGI** sont admises dans les documents jusqu'au 30/06/2028 (BOI-RES-TVA-000253, § 3.1 ; ordonnance 2026-671, art. 17, qui reporte la date du 31/12/2027 au 30/06/2028).

### 2.8 La loi de finances pour 2027

- Le texte adopté par le Sénat le 09/12/2026 n'est pas encore promulgué. Il a été cherché en entier.
- Il ne contient rien sur la caisse, ni sur L. 216-40 ou L. 216-48, ni sur 1770 duodecies, ni sur L. 80 O, ni sur la facture électronique.
- À relire une fois la loi publiée au JO.

## 3. Cas par cas

| Cas | Dans le champ de la loi ? | Ce que fait PILIQI |
|---|---|---|
| Établissement sans le module, qui vend à des particuliers sur facture et note leurs paiements | Oui (§ 10, 30, 40) | Socle complet : registre, clôtures automatiques, archive, attestation |
| Établissement sans le module, dont tous les clients sont des professionnels | Non (§ 10) | Même socle, par choix (point 2.4) |
| Le même établissement, le jour où un particulier paie une facture | Oui, dès ce jour | Rien ne change : le registre est déjà tenu depuis le début |
| Tous les paiements passent par une banque | Non, tant que cela dure (§ 35 et 37) | Même socle (point 2.3) |
| Franchise en base, forfait agricole, opérations toutes exonérées | Non (§ 25) | Même socle, par choix ; les aides ne disent pas que la loi l'impose |
| Territoires sans TVA | Non | Même socle, par choix (l. 17 et 117 actuelles) |
| Établissement avec le module | Oui dès qu'il vend à des particuliers | Socle, plus ce que porte le module (point 7) |
| Cabinet d'expertise comptable | Oui dès qu'un client particulier paie et que le paiement se note | Socle sans le module, jamais proposé (point 6) |

## 4. Espèces sans caisse

### 4.1 Ce que dit la loi

- **Plafonds** (code monétaire et financier, L. 112-6 et D. 112-3 ; service-public.fr F10999, vérifié le 26/06/2026) :
  - un paiement en espèces d'un particulier à un professionnel, ou entre professionnels, ne peut pas dépasser 1 000 € ;
  - pour un client dont le domicile fiscal est à l'étranger et qui paie une dépense personnelle, le plafond est de 15 000 € si le professionnel est soumis à la lutte contre le blanchiment, et de 10 000 € sinon ;
  - au-delà de 1 000 €, le professionnel demande une pièce d'identité ;
  - l'amende peut aller jusqu'à 5 % de la somme, payée moitié par chacun (L. 112-7) ;
  - la location d'un véhicule ne se paie jamais en espèces.
- **Refuser des billets ou des pièces ayant cours légal** est une contravention de 2e classe (code pénal, R. 642-3), dans les limites des plafonds.

Un établissement sans le module doit donc pouvoir noter un paiement en espèces reçu sur une facture. Le refuser parce que « la caisse n'est pas ouverte » ne repose sur aucun texte.

### 4.2 Ce que PILIQI fait (proposition)

- **Entrées.** Un paiement en espèces sur une facture se note depuis la fiche de la facture ou depuis « Nouveau paiement ».
  - Il se range dans « Hors des caisses », sous le mode « Espèces ».
  - Il est signé et chaîné dans la suite « paiements » du registre et compté dans la clôture du jour par mode.
  - Il suit les mêmes plafonds : 1 000 €, ou 10 000 € pour le client déclaré sans domicile fiscal en France (règle actuelle de `paiements-et-avoirs.md`). La règle de 10 000 € est plus stricte que les 15 000 € possibles pour un professionnel soumis à la lutte contre le blanchiment ; elle est donc sûre et ne change pas.
- **Sorties.** Elles suivent la même règle et sortent « Hors des caisses » quand l'établissement n'a pas le module :
  - remboursement d'un avoir en espèces ;
  - dépôt de garantie rendu ;
  - paiement d'un rachat ;
  - règlement d'un déposant.
- **Avec le module**, la règle actuelle ne change pas : l'espèce passe par la caisse personnelle ouverte de qui la note.
- **Comptabilité.** Rien ne change. Le compte `530` et le journal `CA-ESP-[code]` de l'établissement existent sans le module : ce sont des noms de la comptabilité, pas du module (`comptabilite.md`, l. 53, 60 et 62).
- **Pas de comptage sans le module.** Il n'y a ni fond de caisse ni écart. La clôture du jour montre le total des espèces « Hors des caisses ».

## 5. E-reporting sans clôture de caisse

- **Ventes aux particuliers.** Fiche de la DGFiP « données de transaction », mise à jour en août 2026 : « Données de transaction avec une personne non assujettie, à transmettre de façon agrégée par jour ».
  - Il faut la date du jour, puis, par catégorie (biens, services, opérations situées hors de France, marge), la base hors taxe et la TVA de la journée, taux par taux.
  - Fondement : CGI 290 ; annexe II, 242 nonies M. Au 01/01/2027 : CIBS L. 216-55 de 2025-1247, renuméroté L. 216-47 par 2026-671.
- **Paiements.** Fiche de la DGFiP « données de paiement », août 2026.
  - Ils se déclarent seulement quand la TVA est due à l'encaissement (les services), sauf autoliquidation et option pour les débits.
  - Pour les ventes déjà déclarées en données additionnées par jour : « Les données de paiement sont elles aussi agrégées par jour d'encaissement ». Il faut la date du jour et le total encaissé par taux, au rythme mensuel ou bimestriel.
- **Aucun de ces textes ne parle d'une clôture de caisse.** Ils demandent des données par jour. La règle actuelle (`facture-electronique.md`, l. 100 : « déclarées par clôture journalière ») marche seulement si chaque établissement a une clôture du jour.
  - Avec les clôtures automatiques proposées, c'est le cas.
  - Le texte doit quand même dire « par journée » et lire les données à leur date propre : la date de la vente pour les transactions, la date de l'encaissement pour les paiements.
  - Avec le module, un paiement noté après la clôture manuelle du jour compte dans la clôture suivante (`caisse-et-clotures.md`, l. 46). Il doit rester déclaré à son propre jour d'encaissement.

## 6. Le cabinet d'expertise comptable

- **Les honoraires.** Un cabinet facture ses honoraires dans son établissement avec le moteur de vente de PILIQI (`cabinets.md`, l. 24).
  - La plupart de ses clients sont des sociétés. Ces ventes demandent une facture obligatoire (L. 216-30) et ne sont pas dans le champ.
  - Certaines missions visent des particuliers : foyer fiscal, déclarations personnelles (`missions-du-cabinet.md`). Dès qu'un client particulier paie et que le paiement se note dans PILIQI, le cabinet est dans le champ (§ 10).
- **Ce que le cabinet garde.** Comme pour tout établissement : registre signé, clôtures automatiques, archive, restitution, attestation et version visible.
- **Ce que le cabinet n'a jamais.** Le module Caisse, qui ne lui est jamais proposé : ni à la validation de son établissement, ni dans ses formules, ni dans ses menus. C'est la demande de l'utilisateur : ne pas lui proposer les écrans qui ne lui vont pas.
- **Les mots à l'écran.** Pour le cabinet, la page du socle ne porte pas le mot « caisse ». Le document d'attestation garde le texte du modèle de l'administration (« fonctionnalités de caisse »), qui est un texte de loi et non un écran de PILIQI.
- **Les espèces** suivent le point 4. Un expert-comptable est soumis à la lutte contre le blanchiment (C. mon. fin. L. 561-2, 12°, non relu sur Légifrance). PILIQI garde le plafond de 10 000 €, plus strict, pour le client sans domicile fiscal en France.
- **La déontologie** (décret n° 2012-432, art. 141 à 169, dont l'art. 151 sur la lettre de mission) ne dit rien de connu sur la caisse. Elle n'a pas pu être relue sur Légifrance (refus automatique). Rien ne se bâtit dessus.
- **Les cases du lien avec un client** (`cabinets.md`, l. 64, « Clôtures de caisse : voir toutes celles de l'établissement ») visent les clôtures **du client**. Comme tout établissement du client aura des clôtures, même sans le module, la case doit s'appeler « Clôtures : voir toutes celles de l'établissement ».

## 7. Ce que seule l'option porte, et ce qui se passe quand on l'ajoute ou la retire

### 7.1 Ce que seule l'option porte

Aucun de ces éléments n'est exigé par la loi. Ce sont des outils de vente au comptoir.

- les tickets et leur numérotation ;
- les caisses personnelles : ouverture, fermeture, fermeture d'office à la clôture du jour et à minuit ;
- le fond de caisse, le comptage, les écarts et les relevés « Ma caisse » et « Les caisses » ;
- les ventes en attente, les tables et l'addition ;
- le choix de remise du ticket (imprimé, par e-mail, aucun) ;
- le ticket Z imprimé ;
- le bouton « Clôturer la journée » et le blocage jusqu'à minuit qui suit une clôture manuelle (`caisse-et-clotures.md`, l. 38 et 46).

### 7.2 Ajouter l'option plus tard

- Aucune remise à zéro n'a lieu. Ce n'est pas un changement de logiciel (BOFiP § 170).
- Le registre, la série des clôtures, le grand total et le total perpétuel continuent.
- La suite « tickets » du registre démarre à son premier ticket.

### 7.3 Retirer l'option

- Il faut d'abord fermer toutes les caisses personnelles et compter le fond de caisse (sortie notée).
- Le retrait prend effet à la clôture du jour suivant.
- Rien ne s'efface :
  - tickets, relevés et clôtures restent lisibles et archivés 10 ans ;
  - la série des clôtures et les totaux continuent, de façon automatique ;
  - un ancien ticket peut encore être transformé en facture (`documents-de-vente.md`), puisque c'est un geste de facturation.

### 7.4 Un point à voir dans un autre lot

Le bordereau de détaxe désigne des tickets (`territoires-et-ventes-hors-de-france.md`, l. 103). Sans le module, la détaxe devra désigner des factures. Ce point de droit douanier n'a pas été relu dans cette étude.

## 8. Règles proposées

- **R1.** La « caisse sécurisée » de la loi (registre signé, clôtures du jour, du mois et de l'exercice, grands totaux, archives, restitution au format de l'administration, attestation, version visible) existe dans tout établissement, avec ou sans l'option « Caisses », cabinet compris. (décision de l'éditeur, précisée par Claude, option recommandée)
- **R2.** L'option « Caisses » porte seulement la vente au comptoir : tickets, caisses personnelles, fond de caisse, comptage et relevés de caisse, ventes en attente, tables, addition, choix de remise du ticket, ticket Z imprimé et bouton « Clôturer la journée ». (décision de l'éditeur, précisée par Claude, option recommandée)
- **R3.** Sans l'option, les clôtures du jour, du mois et de l'exercice se font seules, à minuit du calendrier de l'établissement, signées, avec la même numérotation et les mêmes totaux, sans geste, sans blocage et sans ticket imprimé ; elles se lisent et se téléchargent sur leur page. (décision de Claude, option recommandée)
- **R4.** PILIQI ne s'appuie ni sur la tolérance des clôtures des logiciels de facturation (BOFiP § 170, remarque), ni sur celle des paiements passés par une banque (§ 35 et 37), ni sur des ventes faites toutes à des professionnels : le socle de R1 vaut partout. (décision de Claude, option recommandée)
- **R5.** Sans l'option, un paiement en espèces se note depuis la facture ou « Nouveau paiement », rangé « Hors des caisses », signé dans le registre, compté dans la clôture du jour par mode, avec les plafonds de « Espèces » ; les sorties en espèces (remboursement, dépôt rendu, rachat, règlement d'un déposant) suivent la même règle. (décision de Claude, option recommandée)
- **R6.** Avec l'option, un paiement ou une sortie en espèces passent par la caisse personnelle ouverte de qui les note, comme aujourd'hui. (décision de Claude, option recommandée)
- **R7.** L'e-reporting des ventes aux particuliers se fait par journée, à la date de chaque vente, et celui des paiements par jour d'encaissement, jamais par le contenu d'une clôture. (décision de Claude, option recommandée)
- **R8.** Un cabinet d'expertise comptable n'a jamais l'option « Caisses », qui ne lui est jamais proposée ; sa page du socle (registre, clôtures, archives, attestation, version) ne porte pas le mot « caisse », hors le texte du modèle d'attestation de l'administration. (décision de l'éditeur, précisée par Claude, option recommandée)
- **R9.** Ajouter l'option ne remet rien à zéro ; la retirer demande les caisses personnelles fermées et le fond de caisse sorti, prend effet à la clôture du jour suivant et n'efface rien : tickets, relevés et clôtures restent lisibles, archivés et transformables en facture. (décision de Claude, option recommandée)
- **R10.** L'attestation et les aides citent l'art. L. 216-40 du CIBS (numérotation de l'ordonnance n° 2026-671) et, pour la preuve par l'attestation et la restitution au format de l'administration, l'art. 286, I, 3° bis du CGI (lois n° 2026-103 et n° 2026-534), dont l'abrogation est reportée par l'art. 15 de l'ordonnance n° 2025-1247. (décision de Claude, option recommandée)
- **R11.** Partout dans les règles et les écrans, « clôture de caisse » devient « clôture du jour », et la case du lien avec un cabinet ou un expert-comptable déclaré s'appelle « Clôtures : voir toutes celles de l'établissement », puisque tout établissement a ses clôtures, avec ou sans l'option. (décision de Claude, option recommandée)
- **R12.** Sans l'option, aucun compte n'a de caisse personnelle ; « Je vends moi-même ici » se coche et se décoche sans condition de caisse. (décision de Claude, option recommandée)

## 9. Règles à changer (fichier, ligne, ce qui change)

Toutes les règles sont dans `/home/user/piliqiediteur/.claude/rules/`. Cette étude ne les modifie pas.

| Fichier | Ligne | Texte actuel (début) | Changement proposé |
|---|---|---|---|
| `caisse-et-clotures.md` | 16 | « Caisse et clôtures : une seule caisse par établissement. » | « une seule caisse par établissement qui a l'option « Caisses » » |
| `caisse-et-clotures.md` | 17 | « Tout établissement, cabinet d'expertise comptable compris, a la caisse sécurisée, ses clôtures et son ticket Z… » | Écrire R1 et R4 : tout établissement a le socle ; « ticket Z » devient « clôture du jour », imprimée seulement avec l'option |
| `caisse-et-clotures.md` | 38 | « L'établissement clôture sa journée par un bouton… » | Ajouter : seulement avec l'option ; sans elle, R3 |
| `caisse-et-clotures.md` | 46 | « Après la clôture manuelle du jour… » | Ajouter : seulement avec l'option |
| `caisse-et-clotures.md` | 48 | « Un ticket Z est produit chaque jour du calendrier… » | « Une clôture du jour est produite chaque jour… ; avec l'option, elle s'imprime en ticket Z » |
| `caisse-et-clotures.md` | 67 | « …(art. 286, I, 3° bis du CGI, rédaction issue de la loi n° 2026-534… ; art. L. 216-40 du CIBS) » | Garder, et préciser que la restitution est fondée sur l'art. 286 du CGI, dont l'abrogation est reportée (ordonnance n° 2025-1247, art. 15 ; BOI-RES-TVA-000253, § 2.3), le texte de L. 216-40 publié le 28/07/2026 ne la nommant pas |
| `caisse-et-clotures.md` | 114 et 115 | « Une attestation de l'éditeur par établissement… » ; « PILIQI dit partout « caisse sécurisée »… » | Garder pour tout établissement ; pour un cabinet, le nom de la page suit R8 |
| `caisse-et-clotures.md` | 117 | « …l'art. L. 216-40 du CIBS (ancien art. 286, I, 3° bis du CGI)… » | Le numéro est juste ; ajouter « dans la numérotation de l'ordonnance n° 2026-671 » |
| `caisse-et-clotures.md` | 119 | « Un paiement en espèces, d'où qu'il se note…, exige la caisse personnelle ouverte… » | Avec l'option : inchangé ; sans elle : R5 |
| `caisse-et-clotures.md` | 120 | Registre signé, six suites | Garder pour tout établissement ; la suite « tickets » reste vide sans l'option |
| `cabinets.md` | 24 | « …caisse sécurisée et clôtures… » | « registre signé et clôtures automatiques, jamais l'option « Caisses » » (R8) |
| `cabinets.md` | 64 | « Clôtures de caisse : voir toutes celles de l'établissement » | R11 |
| `cabinet-hors-des-etablissements.md` | 16, 23 et 26 | « Clôtures de caisse » (case, journaux, pièces) | R11 |
| `comptabilite.md` | 17 et 20 | « …des clôtures de caisse… » | R11 |
| `isolation-cabinets.md` | 23 | « …clôtures de caisse… » | R11 |
| `vitesse-et-tables-de-totaux.md` | 37 et 52 | « clôture de caisse », « clôtures de caisse » | R11 (nom seulement, même table) |
| `declaration-de-tva.md` | 55 | « les clôtures de caisse et l'e-reporting… » | R11 |
| `abonnements.md` | 74 | « la clôture de caisse et le ticket Z… » | « la clôture du jour (et le ticket Z avec l'option)… » |
| `comptes-et-equipe.md` | 33 | « …et une caisse personnelle… » ; « …la décoche quand sa caisse y est fermée… » | R12 |
| `inscription-et-verification.md` | 71 et 72 | « caisse sécurisée et clôtures » ; « Factures et mentions, caisse sécurisée, clôtures, e-reporting et archivage valent pour tout établissement, cabinet compris. » | Garder le principe, et ajouter que l'option « Caisses » se propose à la validation de l'établissement, jamais pour un cabinet |
| `paiements-et-avoirs.md` | 63 | « …en espèces, elle sort de la caisse ouverte de qui la note… » | « …avec l'option ; sans elle, « Hors des caisses » » (R5) |
| `paiements-et-avoirs.md` | 83 | Dépôt de garantie « dans sa caisse ouverte » | Même ajout (R5) |
| `achats-et-stock.md` | 20 | « …sans caisse ouverte, le rachat ne se paie pas en espèces. » | Avec l'option : inchangé ; sans elle : R5 |
| `livre-de-police-et-occasion.md` | 86 | « …en espèces, il sort de la caisse ouverte de qui le note… » | Même ajout (R5) |
| `facture-electronique.md` | 100 | « Les ventes aux particuliers sont déclarées par clôture journalière ayant des opérations… » | « …par journée ayant des opérations, à la date de chaque vente ; les paiements par jour d'encaissement » (R7) |
| `lois-a-relire.md` | 64 (S073) | « CIBS, L. 216-40, et CGI, art. 1770 duodecies… » | Ajouter que L. 216-40 est le numéro de l'ordonnance n° 2026-671 ; que l'art. 286 reste en vigueur (ordonnance n° 2025-1247, art. 15 ; BOI-RES-TVA-000253, § 2.1 et 2.3) ; que 1770 duodecies réécrit et L. 80 O ne nomment que le « certificat » ; que le texte de 1770 duodecies au 01/01/2027 est à relire sur Légifrance |

## 10. Questions à l'éditeur

1. **Clôtures sans l'option.** Clôtures automatiques chaque jour, chaque mois et à chaque exercice pour tout établissement, sans geste ni ticket imprimé (recommandé) ? Ou pas de clôtures du tout, en s'appuyant sur la tolérance du BOFiP pour les logiciels de facturation (§ 170, remarque), qui n'est pas sûre pour un logiciel qui est aussi une caisse ?
2. **Nom et place de la page du socle sans l'option** (registre, clôtures, archives, attestation, version). Recommandé : « Registre et clôtures », dans le menu « Ventes » de l'établissement, pour tout établissement, avec ou sans l'option, cabinet compris. Pour un cabinet, jamais le mot « caisse ».
3. **Espèces sans l'option.** Les noter depuis la facture, rangées « Hors des caisses », avec les mêmes plafonds (recommandé : oui, puisque refuser des espèces est une contravention) ? Ou refuser tout paiement en espèces sans l'option ?
4. **Preuve après le 01/01/2027.** Garder l'attestation de l'éditeur seule (recommandé tant que le BOFiP l'admet) ? Ou prévoir dès maintenant un certificat d'un organisme accrédité (NF 525 ou équivalent), puisque 1770 duodecies réécrit et L. 80 O ne nomment que le « certificat » ?
5. **Retrait de l'option.** Accepter la règle R9 (caisses fermées, fond de caisse sorti, effet à la clôture du jour suivant, rien d'effacé) ?

## 11. Sources

Toutes lues le 22/12/2026. Chaque copie téléchargée est rangée sous `/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W27/sources/`.

- **BOI-TVA-DECLA-30-10-30**, logiciels et systèmes de caisse, version du 25/03/2026 : https://bofip.impots.gouv.fr/bofip/10691-PGP.html (permalien : https://bofip.impots.gouv.fr/doctrine/BOI-TVA-DECLA-30-10-30). § 1, 10, 20, 25, 30, 35, 37, 40, 50, 80 à 120, 155, 170, 180, 200, 220 à 260, 270 à 390, 400 à 420.
- **BOI-LETTRE-000242**, modèle d'attestation individuelle, version du 25/03/2026 : https://bofip.impots.gouv.fr/doctrine/BOI-LETTRE-000242
- **ACTU-2026-00073**, rétablissement de l'attestation, 25/03/2026 : https://bofip.impots.gouv.fr/doctrine/ACTU-2026-00073
- **BOI-CF-INF-20-10-20**, amendes, version du 25/03/2026, § 550 à 580 et section XVII : https://bofip.impots.gouv.fr/doctrine/BOI-CF-INF-20-10-20
- **BOI-CF-COM-20-60**, contrôle sur place (L. 80 O), version du 25/03/2026, § 10, 20, 80, 90, 100, 130, 180 : https://bofip.impots.gouv.fr/doctrine/BOI-CF-COM-20-60
- **BOI-RES-TVA-000253**, recodification de la TVA dans le CIBS, 07/10/2026, § 2.1, 2.2, 2.3, 2.7, 3.1 : https://bofip.impots.gouv.fr/bofip/14901-PGP.html/identifiant=BOI-RES-TVA-000253-20261007
- **BOI-TVA-DECLA-30-20-30-20**, piste d'audit fiable, 07/02/2018 : https://bofip.impots.gouv.fr/bofip/8865-PGP.html/identifiant=BOI-TVA-DECLA-30-20-30-20-20180207
- **FAQ impots.gouv**, champ de l'obligation, modifiée le 14/10/2026 : https://www.impots.gouv.fr/professionnel/questions/quel-est-le-champ-dapplication-de-lobligation-de-detenir-un-logiciel-de
- **Fiche DGFiP « e-reporting, données de transaction »**, mise à jour en août 2026 : https://www.impots.gouv.fr/e-reporting-donnees-de-transaction
- **Fiche DGFiP « e-reporting, données de paiement »**, mise à jour en août 2026 : https://www.impots.gouv.fr/e-reporting-donnees-de-paiement
- **Loi n° 2026-534 du 25/06/2026**, art. 87 (L. 80 O, 286, I, 3° bis, 1770 quaterdecies, L. 216-48), JO du 26/06/2026, texte 1 : https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000053091516 (lecture automatique refusée ; copie PDF du JO lue, rangée dans `sources/loi-2026-534.pdf`).
- **Loi n° 2026-103 du 19/02/2026** (loi de finances pour 2026), art. 125, lue par ACTU-2026-00073 (lien ci-dessus) et BOFiP § 270.
- **Ordonnance n° 2025-1247 du 17/12/2025**, recodification de la TVA, JO du 20/12/2025, texte 19 (art. 11, I, 9° ; art. 15 ; art. 49 ; annexe). Copie du JO lue sur AIDA (INERIS) : https://aida.ineris.fr/sites/default/files/2026-04/ordonnance%20n%C2%B0%202025-1247%20du%2017%20d%C3%A9cembre%202025%20portant%20recodification%20de%20la%20taxe%20sur%20la%20valeur%20ajout%C3%A9e%20et%20diverses%20modifications%20du%20code%20des%20impositions%20sur%20les%20biens%20et%20services_0.pdf
- **Ordonnance n° 2026-671 du 27/07/2026**, ajustements du CIBS, JO du 28/07/2026, texte 7 (art. 2, 15° : table des renvois ; art. 3 et annexe A : L. 216-30, L. 216-31, L. 216-40 ; art. 17 : dates du 01/01/2027 et du 30/06/2028 ; art. 19 : entrée en vigueur). Légifrance : https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000054497160 (lecture automatique refusée). Copie du JO lue sur AIDA (INERIS) : https://aida.ineris.fr/sites/default/files/2026-08/Ordonnance%20n%C2%B0%202026-671%20du%2027%20juillet%202026%20portant%20divers%20ajustements%20du%20code%20des%20impositions%20sur%20les%20biens%20et%20services.pdf
- **Projet de loi de finances pour 2027**, texte adopté par le Sénat le 09/12/2026, n° 40 (2026-2027) : https://www.senat.fr/leg/tas26-040.html ; rien sur la caisse. Non promulgué.
- **Projet de loi de ratification de l'ordonnance n° 2026-671** (Sénat, n° 71, 2026-2027) : https://www.senat.fr/leg/pjl26-071.pdf ; rien sur la caisse.
- **service-public.fr, F10999**, paiement en espèces, vérifié le 26/06/2026 : https://www.service-public.gouv.fr/particuliers/vosdroits/F10999 (C. mon. fin. L. 112-6 à L. 112-8, D. 112-3, R. 112-5 ; code pénal R. 642-3).
- **Non relus sur Légifrance** (refus automatique) : CGI 286, 1770 duodecies ; LPF L. 80 O, L. 102 B ; C. mon. fin. L. 112-6, D. 112-3, L. 561-2 ; code pénal R. 642-3 ; décret n° 2012-432 (déontologie des experts-comptables). À relire avant le lot qui les code.

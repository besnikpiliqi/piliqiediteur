# Types de charge de la liste de PILIQI (QW15-17)

Préparé le 20/12/2026. Comptes vérifiés sur le plan de comptes officiel de l'ANC, « Plan de comptes prévu à l'article 1121-1 du règlement ANC n° 2014-03 relatif au plan comptable général, version au 1er janvier 2026 » :
https://www.anc.gouv.fr/files/anc/files/1_Normes_fran%C3%A7aises/Plans%20comptables/2026/Plan-de-comptes-2026.pdf (lu le 20/12/2026, pages 10 à 13 pour la classe 6).

La classe 6 de ce plan est identique, numéros et intitulés, à celle du plan de comptes 2025 (règlement ANC n° 2014-03 modifié par le règlement n° 2022-06, exercices ouverts depuis le 01/01/2025) :
https://www.anc.gouv.fr/files/anc/files/1_Normes_fran%C3%A7aises/Plans%20comptables/Plan-de-comptes-PCG-2025.pdf (lu le 20/12/2026 ; comparaison ligne à ligne de la classe 6 : seules la mise en page et les coupures de ligne diffèrent).

## Principe suivi pour chaque compte

- Un sous-compte à quatre chiffres seulement quand tout le type tombe dedans ; sinon le compte à trois chiffres qui le contient. Aucun numéro inventé (pas de `606110`, `613200` ni `635110` comme dans les données fictives de la maquette du cabinet, `app-fin.js`, `CHG_ACC`).
- Les comptes en italique du plan (par exemple `6132`, `6135`, `6155`, `6226`, `6234`, `6251`, `6256`, `6511`) sont officiels mais facultatifs : « Le plan de comptes minimal comprend l'ensemble des comptes imprimés en caractères normaux. Les comptes imprimés en caractères italiques sont d'utilisation facultative. » (PCG, art. 1121-1). Les employer est permis.
- Un même compte parent peut porter un type (`606`, `615`, `625`) pendant qu'un autre type porte un de ses sous-comptes (`6061`, `6155`, `6251`, `6256`) : le PCG ne l'interdit pas.
- Nature proposée : celles de `charges-et-tva.md` l. 61 à 69 ; « toute autre nature » sauf mention.
- Mois de TVA : « biens » = mois de la pièce ; « services » = mois du paiement s'il est saisi, sinon de la pièce, « à confirmer au paiement » (`charges-et-tva.md` l. 75, dans sa rédaction modifiée proposée par `texte-qw15-17.txt`).
- Marque « achat » : les types dont le compte commence par `601`, `602` ou `606` (achats de matières, d'approvisionnements et de fournitures au sens du PCG, art. 1221-60 : « Le compte 606 « Achats non stockés de matière et fournitures » regroupe tous les achats non stockables, par exemple l'eau et l'énergie, ou non stockés »). Conséquence voulue et écrite : l'électricité, le gaz, l'eau et le carburant (`6061`) entrent au registre des achats ; « Sous-traitance » (`604`, une prestation) et « Cadeaux » (`6234`) n'y entrent pas. **À vérifier par un professionnel** (voir la remarque 3).
- Habituel par défaut : « Loyer » et « Électricité » seulement (`charges-et-tva.md` l. 26).

## Table

| # | Type, nom à l'écran | Compte | Intitulé officiel du compte (plan 2026) | Nature proposée | Mois de TVA | « achat » | Habituel |
|---|---|---|---|---|---|---|---|
| 1 | Matières premières et fournitures | `601` | Achats stockés - Matières premières et fournitures | toute autre nature | biens | oui | non |
| 2 | Autres approvisionnements | `602` | Achats stockés - Autres approvisionnements | toute autre nature | biens | oui | non |
| 3 | Sous-traitance | `604` | Achats d'études et prestations de services | toute autre nature (l'autoliquidation se coche à part, l. 34-35) | services | non | non |
| 4 | Fournitures | `606` | Achats non stockés de matière et fournitures | toute autre nature | biens | oui | non |
| 5 | Électricité | `6061` | Fournitures non stockables (eau, énergie, etc.) | toute autre nature | règle des services (bien fourni par abonnement, voir remarque 1) | oui | **oui** |
| 6 | Gaz | `6061` | Fournitures non stockables (eau, énergie, etc.) | toute autre nature | règle des services (remarque 1) | oui | non |
| 7 | Eau | `6061` | Fournitures non stockables (eau, énergie, etc.) | toute autre nature | règle des services (remarque 1 ; était « biens » à l. 75) | oui | non |
| 8 | Carburant | `6061` | Fournitures non stockables (eau, énergie, etc.) | carburant, selon le véhicule (utilitaire ou exclu) et le carburant (l. 63-64) | biens | oui | non |
| 9 | Loyer | `6132` | Locations immobilières | toute autre nature | services | non | **oui** |
| 10 | Location de matériel | `6135` | Locations mobilières | toute autre nature | services | non | non |
| 11 | Location d'un véhicule de tourisme | `6135` | Locations mobilières | véhicule de tourisme ou mixte (l. 62) | services | non | non |
| 12 | Entretien et réparations | `615` | Entretien et réparation | toute autre nature | services | non | non |
| 13 | Entretien d'un véhicule de tourisme | `6155` | Entretien et réparation sur biens mobiliers | véhicule de tourisme ou mixte (l. 62) | services | non | non |
| 14 | Assurances | `616` | Primes d'assurances | toute autre nature, ligne proposée « sans TVA » (l. 132) | services | non | non |
| 15 | Formation | `6185` | Frais de colloques, séminaires, conférences | toute autre nature | services | non | non |
| 16 | Honoraires | `6226` | Honoraires | toute autre nature | services | non | non |
| 17 | Publicité | `623` | Publicité, publications, relations publiques | toute autre nature | services | non | non |
| 18 | Cadeaux | `6234` | Cadeaux à la clientèle | cadeau (l. 68, 71-74) | biens | non | non |
| 19 | Transport de marchandises | `624` | Transports de biens et transports collectifs du personnel | toute autre nature | services | non | non |
| 20 | Repas et réceptions | `625` | Déplacements, missions et réceptions | toute autre nature | services | non | non |
| 21 | Transport de personnes | `6251` | Voyages et déplacements | transport de personnes (l. 67) | services | non | non |
| 22 | Indemnités kilométriques | `6251` | Voyages et déplacements | sans TVA (l. 50) ; ne se choisit qu'au dépôt d'un trajet | sans objet (sans TVA) | non | non |
| 23 | Hébergement | `6256` | Missions | logement (l. 65-66) | services | non | non |
| 24 | Téléphone et internet | `626` | Frais postaux et de télécommunications | toute autre nature | services | non | non |
| 25 | Frais bancaires | `627` | Services bancaires et assimilés | toute autre nature | services | non | non |
| 26 | Autres | `628` | Divers | toute autre nature | services | non | non |
| 27 | Impôts et taxes | `635` | Autres impôts, taxes et versements assimilés (administrations des impôts) | sans TVA | sans objet (sans TVA) | non | non |
| 28 | Abonnements et logiciels | `6511` | Redevances pour concessions, brevets, licences, marques, procédés, solutions informatiques | toute autre nature | services | non | non |

Ordre de la table : par compte. L'ordre d'affichage à l'écran (celui de l'ancien code, « Loyer » d'abord) est un choix d'écran, hors de cette règle.

## Source et vérification de chaque compte

Tous les comptes : plan de comptes ANC 2026 (URL ci-dessus), lu le 20/12/2026 ; numéro et intitulé recopiés de la page indiquée ; italique (facultatif) lu sur l'image de la page.

| Compte | Page du plan 2026 | Normal ou italique | Pourquoi ce compte |
|---|---|---|---|
| `601` | 10 | normal | Nommé par `charges-et-tva.md` l. 32 ; PCG, art. 1221-60. |
| `602` | 10 | normal | Idem. |
| `604` | 10 | normal | PCG, art. 1221-60 : « Les biens et services sous-traités qui s'intègrent directement dans le cycle de production de l'entité sont inscrits dans ses achats au débit des comptes 604 […] 605 » ; art. 1221-61/62 : `611` pour la sous-traitance « autre que celle inscrite » en `604` et `605`. Les règles visent d'abord la sous-traitance de travaux d'un établissement « Chantiers », intégrée au chantier : `604`. **À vérifier par un professionnel** (`611` pour une sous-traitance qui ne s'intègre pas à la production). |
| `606` | 10 | normal | « Fournitures » couvre `6063` (entretien et petit équipement), `6064` (administratives) et `6068` (autres) : le compte parent. Les fournitures stockées vont en « Autres approvisionnements » (`602`). |
| `6061` | 10 | italique | Intitulé « Fournitures non stockables (eau, énergie, etc.) » ; PCG, art. 1221-60 (« l'eau et l'énergie »). Le carburant est une énergie non stockée. |
| `6132` | 11 | italique | Intitulé exact du loyer d'un local. |
| `6135` | 11 | italique | Location de matériel et de véhicule. La location avec option d'achat ou le crédit-bail vont en `612` (PCG, art. 1221-61/62), qui n'a pas de type (voir remarque 5). |
| `615` | 11 | normal | « Entretien et réparations » couvre `6152` (immobilier), `6155` (mobilier) et `6156` (maintenance) : le parent. |
| `6155` | 11 | italique | Un véhicule est un bien mobilier : tout le type y tombe. |
| `616` | 11 | normal | Les sous-comptes `6161` à `6165` sont par risque ; le type est général. |
| `6185` | 11 | italique | Aucun compte du PCG ne nomme la formation ; « Frais de colloques, séminaires, conférences » est l'intitulé le plus proche. **À vérifier par un professionnel** (`6228` « Divers » ou `618` « Divers » sont d'usage aussi). |
| `6226` | 11 | italique | Intitulé exact. |
| `623` | 11 | normal | « Publicité » couvre `6231`, `6233`, `6236`, `6237`… : le parent. |
| `6234` | 11 | italique | Intitulé exact (« Cadeaux à la clientèle »). |
| `624` | 11-12 | normal | Transport de biens, sur ventes ou sans achat de marchandises (le transport d'un achat de marchandises entre au coût du stock, `achats-et-stock.md` l. 100) : couvre `6241` à `6244`, le parent. |
| `625` | 12 | normal | « Repas et réceptions » couvre les repas d'un déplacement (`6256` Missions) et les repas d'affaires (`6257` Réceptions) : le parent. |
| `6251` | 12 | italique | « Voyages et déplacements » : billets, taxi ; déjà le compte des indemnités kilométriques (`comptabilite.md` l. 50). |
| `6256` | 12 | italique | « Missions » : frais de séjour d'un déplacement, l'hôtel. Le PCG ne détaille pas `6251` et `6256`. **À vérifier par un professionnel** (`6251` est d'usage aussi). |
| `626` | 12 | normal | Pas de sous-compte officiel. |
| `627` | 12 | normal | Frais de tenue de compte, commissions de carte… couvrent `6278` et d'autres : le parent. |
| `628` | 12 | normal | « Divers » des autres services extérieurs, compte d'attente naturel d'un type « Autres ». **À vérifier par un professionnel** (`618` « Divers » des services extérieurs est l'autre résiduel). |
| `635` | 12 | normal | PCG, art. 1221-63 : les impôts et taxes vont en `63`, ligne à part du compte de résultat, jamais en `628`. Couvre `63511` (CET), `63512` (taxes foncières), `63513` (autres impôts locaux)… : le parent à trois chiffres. **À vérifier par un professionnel** pour la taxe de séjour au forfait (`635` ou `637`, selon l'organisme qui la perçoit). |
| `6511` | 13 | italique | PCG, art. 1221-61/62 (rédaction du règlement n° 2022-06) : « les redevances dues pour concessions, brevets, licences, marques, procédés, solutions informatiques, droits et valeurs similaires sont inscrites au débit du compte 65 » ; art. 611-5 : « Les coûts d'accès aux services nécessaires à l'utilisation de manière continue de la solution informatique sont comptabilisés en charges ». Un abonnement de presse irait en `6181` (Documentation générale) : le type vise d'abord l'abonnement à un logiciel, dont la facture de PILIQI (`facture-electronique.md` l. 50). |

## Remarques

1. **Électricité, gaz et eau.** Le BOFiP les traite en biens fournis par abonnement (BOI-TVA-BASE-20-40, version du 18/01/2023, § 40) : la TVA devient exigible le dernier jour de la période de consommation que couvre la facture (§ 50), à la facture quand le fournisseur a opté pour les débits (§ 60), et dès la réception d'un acompte, à concurrence de son montant (§ 70) ; le client déduit quand la taxe devient exigible chez le fournisseur (§ 80) (ancien CGI, art. 269, 1, a bis, et 2, a ; art. 271, I, 2). Le « mois du paiement, sinon de la pièce » ne déduit donc jamais trop tôt dès que le paiement est saisi (une mensualité payée est un acompte ; une facture de relevé vient après la fin de sa période), au pire un peu tard, ce que la loi permet (déduction sur une déclaration ultérieure) ; le « mois de la pièce » déduirait trop tôt la TVA d'une facture d'acompte payée le mois suivant. D'où : électricité et gaz gardent ce que dit l. 75, avec la bonne raison légale, et l'eau, au même régime, les rejoint. `texte-qw15-17.txt` donne la nouvelle rédaction de l. 75, à faire avec l'ajout à l. 32 (sinon l. 75 contredirait la table pour l'eau).
2. **Carburant** : biens (livraison de biens, TVA exigible à la livraison, date du ticket ou de la facture), nature « carburant » qui dépend du véhicule (utilitaire : 100 % ; exclu : 80 % gazole et essence, 50 % GPL et gaz naturel, 0 € carburéacteurs, 100 % électricité de recharge, l. 63-64) ; l'ancien schéma l'imposait (`charges_vehicule_du_carburant`).
3. **Marque « achat » et registre des achats.** `emails-audit-fichiers.md` l. 65 vise « un achat de marchandises, de denrées ou de fournitures ». Le code de commerce (L. 123-28) dit « le détail de leurs achats », sans limiter aux marchandises (texte vu par extrait de recherche, non lu sur Légifrance). Le critère « compte en `601`, `602` ou `606` » suit le PCG, qui appelle « achats » l'eau et l'énergie (`6061`). **À vérifier par un professionnel.** En outre, pour une entreprise en franchise en base de TVA, le BOFiP demande un registre « présentant le détail de leurs achats de biens et de services » (BOI-TVA-DECLA-40-10-20, version du 01/07/2026, § 290 ; CGI, art. 286, II, 1) : toutes ses charges, pas seulement les types marqués « achat ». C'est plus large que l. 65 : à soumettre à part.
4. **Véhicule de tourisme.** L'ancien type « Véhicule de tourisme (achat, location, entretien) » mêlait une immobilisation et deux comptes de charges. L'achat d'un véhicule utilisé au-delà de l'exercice est une immobilisation corporelle (PCG, art. 211-6), jamais une charge : il se saisit, comme aujourd'hui, sur une ligne cochée « Immobilisation » (`charges-et-tva.md` l. 38), qui crée la fiche d'immobilisation, avec son compte, dans un exercice « Tenue dans PILIQI » (`comptabilite-cloture-banque-et-tresorerie.md` l. 33). La location (`613`) et l'entretien (`615`) sont deux comptes du plan minimal (caractères normaux, PCG, art. 1121-1) : un type ne portant qu'un compte, l'ancien type se coupe en deux, chacun avec la nature « véhicule de tourisme ou mixte ». Le même raisonnement vaut pour un logiciel acquis et utilisé au-delà de l'exercice (PCG, art. 611-2) : immobilisation, non « Abonnements et logiciels ».
5. **Points ouverts, non tranchés ici** :
   - `comptabilite.md` l. 49 dit « charge validée : le compte de son type », sans exception pour une ligne cochée « Immobilisation », qui devrait aller au compte de sa fiche (classe 2), et rien ne dit où va cette ligne dans un exercice qui n'est pas « Tenue dans PILIQI » (aucune fiche n'y naît).
   - Après le partage du type véhicule, aucun type ne donne à l'achat d'une voiture la règle des biens pour son mois de TVA ni la nature « véhicule de tourisme ou mixte » d'office : la ligne cochée « Immobilisation » se règle à la main (la nature d'une ligne se change, l. 61).
   - Aucun type pour le crédit-bail ou la location avec option d'achat (`612`) : ils tombent en location (`6135`).
   - « Indemnités kilométriques » : la table la réserve au dépôt d'un trajet (une charge saisie à la main sous ce type sauterait le barème) et ne laisse créer aucun type de la société sous elle.
   - « Impôts et taxes » est ajouté parce que `charges-et-tva.md` l. 80 fait de la taxe de séjour au forfait une charge : sans ce type, elle tomberait dans « Autres » (`628`), hors de la classe `63` que le PCG lui donne (art. 1221-63). La maquette du cabinet a aussi ce type (`app-fin.js`), mais la page des charges de la maquette (`app-real2.js`, `TYPES_PILIQI`) n'a que les 23 types de l'ancien code.

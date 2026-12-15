# Étude des formules d'abonnement de PILIQI

Étude de Claude du 14/12/2026. Elle suit la décision de l'éditeur du 14/12/2026 (`abonnements.md` l. 25) : plusieurs formules, de la formule de base, bon marché et limitée (exemple de l'éditeur : 15 € par mois et 50 factures), à la formule complète, qui a toutes les fonctions de PILIQI. Les prix et les limites restent soumis à l'accord écrit de l'éditeur (Q24.1). Sans réponse, les images suivent l'option a des questions ; le code de l'abonnement attend l'accord.

Rien de ce fichier ne change une règle ni une page. Les lignes de règle à écrire si l'éditeur retient les options a sont dans `regles-proposees.md` ; les questions dans `questions.txt` ; les idées du site dans `idees-site.md` ; les pages à redessiner dans `pages-a-redessiner.json`.

## Méthode

- Pages publiques des prix lues le 14/12/2026, une fois chacune. Quand une page manquait (404) ou refusait la lecture (403), seuls les résultats d'une recherche générale ont servi : la fiche le dit (« lu par recherche »). Aucune lecture n'a été refaite après un échec.
- Fiches des études du 09 et du 10/12/2026 (`cahier/9-site-public/etude-des-sites-gestion.md`, `etude-des-sites-caisse-et-metiers.md`) reprises quand elles suffisaient, avec leur date.
- Aucune donnée sur PILIQI, son éditeur ou ce projet n'a été envoyée à un site. Aucun compte, aucun formulaire, aucune demande de devis.
- Ce qu'un site dit de lui-même (« Populaire », nombre de cabinets) est noté tel qu'il le dit.
- Onze fonctions nouvelles, proposées par l'étude des logiciels comparables (`comparaison/logiciels/propositions.md`, QL1 à QL10 et QL16), sont rangées à part, hors des 185 de l'inventaire (§ 10). Chacune ne prend sa place que si l'éditeur retient son option a.
- Lois : Légifrance refuse la lecture automatique (403). Les articles du CGI et du LPF marqués « lu » dans le tableau des lois (fin du § 5) ont été lus dans l'édition consolidée du 21/11/2026 (CGI) et du 27/11/2026 (LPF), tirée de Légifrance par droit.org, déjà téléchargée pour le projet ; l'article 289 aussi dans le BOFiP (BOI-TVA-DECLA-30-20-10, bofip.impots.gouv.fr/node/2137, § 20, 30, 40 et 120), et l'article 1737 a pour adresse Légifrance LEGIARTI000006313721. Les autres textes (code de commerce, code civil, code pénal, CGCT, CIBS, annexe II du CGI, RGPD) sont cités d'après la ligne de règle qui les cite, sans relecture : le tableau le dit pour chacun.
- Scripts, tous lancés avec `python3 -I` : `outils/tableau_logiciels.py` (tableaux depuis `outils/logiciels.json`), `outils/classer_fonctions.py` (les 185 fonctions), `outils/classer_propositions.py` (les onze fonctions proposées par l'étude des logiciels), `outils/exemples.py` (montants en centimes entiers), `outils/verifier_noms.py` (noms des formules), `outils/relever_49.py` (pages qui montrent 49 €).

## 1. Logiciels lus

{{TABLEAU_LOGICIELS}}

## 2. Ce qui revient chez tous

- **L'unité payée dépend du métier.**
  - Caisse : par point de vente, par caisse ou par licence. Square fait payer 59 € HT par point de vente (restaurants). Lightspeed fait payer par licence de caisse, puis 49 € par caisse en plus. Tactill fait payer par caisse. La grille d'Innovorder suit le nombre de points de vente. Cashpad nomme ses formules d'après le nombre d'établissements.
  - Facturation : par utilisateur (Axonaut, Sellsy, Odoo, EBP) ou par société (Evoliz, Henrri, Abby, Pennylane).
  - Comptabilité et banque : par société, selon le nombre de salariés (Tiime, Kolecto) ou la forme juridique (Indy).
  - Cabinets : par dossier (Pennylane, Tiime Expert, Dext).
  - Payer par établissement, comme le veut la règle de PILIQI (`abonnements.md` l. 24), rapproche donc PILIQI des logiciels de caisse. Cela corrige l'étude du 09/12/2026, qui disait qu'aucun logiciel lu ne comptait par établissement.
- **Trois ou quatre formules**, dont une mise en avant, presque toujours celle du milieu (« Populaire », « Le + populaire », « La plus populaire »).
- **Les factures sont presque toujours illimitées.** Seuls quelques logiciels limitent le nombre :
  - Sellsy : 100 ou 300 par mois ;
  - Pennylane : 1 200 par an ;
  - SumUp Factures gratuit : 4 par mois ;
  - Facilia Essentiel : 5 factures d'achat et 5 de vente ;
  - Kash.click gratuit : 500 commandes par mois.
- **Les autres limites portent sur ce qui se consomme** : signatures, virements, chèques, crédits, pages de relevés (Evoliz, Qonto, Shine, Sellsy, Dext). Chaque unité au-delà se paie à part. Chez les logiciels de caisse, la limite porte sur le nombre de caisses ou de produits (Tactill : 300 produits).
- **Sans engagement le plus souvent.** Sellsy, Sage et le prix affiché de Tactill demandent un an.
- **Remise à l'année** : souvent « 2 mois offerts » (Sellsy, Evoliz, Hiboutik), soit environ 17 %, ou de 20 à 25 % (Abby, SumUp, Indy). Tiime et Qonto n'en font aucune.
- **Essai** : de 14 à 60 jours, ou une formule gratuite.
- **Ce qui se passe à la limite est presque jamais dit.** Sellsy, Pennylane et SumUp fixent une limite sans dire la suite. Les seuls qui la disent :
  - font payer chaque unité au-delà : Facilia (« 1€ HT / facture électronique supplémentaire »), Qonto et Shine (chaque virement, chaque chèque), Dext, Lightspeed (chaque caisse) ;
  - ou font passer d'office à la formule du dessus : Odoo, quand on ajoute une deuxième application, Studio ou une deuxième société.
  - Aucun site lu ne dit bloquer.

## 3. Ce qui plaît, ce qui fâche

Ce qui plaît :

- un prix affiché, HT, avec ce qu'il comprend juste dessous (Evoliz, Henrri, Abby, Pennylane, Dougs) ;
- « Sans engagement », la résiliation en ligne, et « on ne paie que le mois commencé » (Dougs) ;
- des limites écrites en chiffres (Sellsy, Pennylane) ;
- le prix de chaque unité en plus, écrit à côté (Facilia, Qonto, Shine, Dext) ;
- l'accès du comptable compris (Axonaut, Evoliz) ;
- un prix qui ne grandit pas avec l'équipe (Facilia : « Le nombre d'utilisateurs dans Facilia est illimité » ; Dext : « quel que soit le nombre d'utilisateurs »).

Ce qui fâche :

- aucun prix (EBP, Zelty, L'Addition, Cashpad, Inqom, ACD, MyUnisoft ; Dext n'affiche pas le montant) ;
- « dès », « à partir de » et prix barrés (Dougs, Sage, Sellsy, Axonaut « Dès 58.2€/mois ») ;
- un prix qui change d'une page à l'autre (SumUp 39 ou 49 €, Sage, Tactill, Hiboutik, EBP) ;
- un engagement contradictoire (SumUp), un minimum de deux utilisateurs (Sellsy), un an d'engagement pour avoir le prix affiché (Tactill) ;
- une limite sans la suite (Sellsy, Pennylane, SumUp) ;
- un prix dans une autre monnaie (Odoo, en dollars canadiens ; Kash.click, en dollars) ;
- payer chaque personne de l'équipe (Axonaut : 97 € par utilisateur et par mois) ;
- une page de prix restée à l'état de modèle (Cashpad : « Some plan feature text »).

## 4. Formules proposées

### Ce que PILIQI peut limiter

Chaque limite lue chez un autre logiciel passe deux contrôles. Elle ne doit bloquer rien de la liste « Ni un impayé, ni une suspension, ni une limite de formule ne bloque jamais » (`abonnements.md` l. 67). Elle ne doit rien retirer de « Ce qu'a tout établissement, sans case » (`societe-et-etablissements.md` l. 117). Résultat :

| Limite lue ailleurs | Possible dans PILIQI ? | Pourquoi |
|---|---|---|
| Nombre de comptes ou d'utilisateurs (Sellsy, Henrri, Zoho) | Non | Ajouter une personne à l'équipe est « la gestion de l'équipe », que rien ne bloque (l. 67) ; l. 117 donne l'équipe à tout établissement. |
| Nombre de caisses (Tactill, Lightspeed) | Non | Les caisses personnelles sont « sans case » (l. 117) ; une caisse refusée empêcherait une vente. |
| Nombre de produits (Tactill : 300) | Non | Un produit suivi en stock naît de la validation d'une facture d'achat (`achats-et-stock.md` l. 22) : la limite bloquerait le traitement d'une facture reçue (l. 67). |
| Stockage (Sellsy, Evoliz, Dext) | Non | Les pièces se gardent dix ans (l. 117 ; `caisse-et-clotures.md` l. 110 ; C. com., L. 123-22). |
| Nombre de clients (FreshBooks) | Non | La facture d'un nouveau client professionnel ne se refuse pas (CGI, art. 289, I, 1, a). |
| Nombre de devis | Non | Les devis sont « sans case » (l. 117). |
| Nombre d'établissements | Sans objet | C'est l'unité payée. |
| Nombre de factures émises par mois | Oui | C'est le seul volume qui se compte sans rien bloquer, à condition qu'au-delà rien ne s'arrête : un supplément, jamais un refus (voir § 6). |

Les formules diffèrent donc par leur limite de factures, plus quatre fonctions de confort, et trois de plus si l'éditeur retient les propositions QL3, QL4 et QL8 de l'étude des logiciels (§ 10). Les 185 fonctions de l'inventaire ont chacune leur classe (tableau en fin d'étude) :

- 38 sont exigées par une loi : dans chaque formule ;
- 122 sont protégées par une règle de PILIQI : dans chaque formule ;
- 20 pourraient se réserver sans changer de règle ; Claude en réserve 4 et laisse les 16 autres partout ;
- 5 ne se réservent qu'en changeant une règle (le devis par lien, les relances, l'import de la banque, la comptabilité générale, la clôture de l'exercice). Claude ne propose pas de les changer : la comptabilité naît de chaque document dans sa transaction (`comptabilite.md` l. 25), le cabinet lié la lit, et la société a besoin de son FEC (LPF, L. 47 A).

### Les trois formules

| Formule | Prix HT par établissement compté et par mois | TTC à 20 % | TTC à 8,5 % | Limite de factures par établissement et par mois | En plus des fonctions communes | Pour qui |
|---|---|---|---|---|---|---|
| Légère | 15,00 € | 18,00 € | 16,28 € | 50 | — | artisans et indépendants qui facturent peu ; boutiques et restaurants, dont les tickets ne comptent pas |
| Étendue | 29,00 € | 34,80 € | 31,47 € | 300 | chiffres clés et graphiques (P11-02) ; page « Trésorerie » (P10-10) ; si l'éditeur les retient : ses semaines à venir (QL3), les quantités proposées depuis le stock bas (QL4) et la remise de fidélité (QL8) | commerces qui facturent des professionnels chaque jour ; sociétés de plusieurs établissements qui suivent leurs chiffres |
| Complète | 49,00 € | 58,80 € | 53,17 € | aucune | tout, et en plus l'API (P22-01) et le paiement en ligne (P23-01), si l'éditeur les accepte | grossistes, chantiers, ateliers qui facturent beaucoup ; sociétés qui relient PILIQI à d'autres outils |

- **Au-delà de la limite** : 0,20 € HT par facture, sans que le mois de l'établissement coûte jamais plus que ses mêmes jours et ses mêmes factures dans une formule plus haute (voir § 6).
- **Fonctions communes aux trois formules** : les 181 autres fonctions de l'inventaire, P01-01 à P26-04, hors P10-10, P11-02, P22-01 et P23-01. Elles comprennent la caisse sécurisée et ses clôtures, les factures, devis, acomptes et avoirs, le stock et les achats, la facture électronique et l'e-reporting, les charges et la TVA, toute la comptabilité et le FEC, les activités (restauration, hébergement, chantiers, location, livre de police), le lien avec le comptable et les échanges, les comptes et les caisses sans limite, l'export complet et le départ. Des onze fonctions proposées par l'étude des logiciels, huit iraient dans chaque formule si l'éditeur les retient : factures récurrentes, variantes, bon de commande, logo, indemnités kilométriques, bon de livraison, « Lien ouvert le … », « Écrire à l'éditeur » ; l'aide publique est pour tous, même sans compte (§ 10).
- **Si l'éditeur refuse l'API et le paiement en ligne**, la Complète a les fonctions de l'Étendue, sans limite de factures. Elle reste utile à qui facture plus de 400 fois par mois (voir les exemples du § 6).
- **Noms** : trois mots simples, qui disent la taille. Le script `outils/verifier_noms.py` les compare, sans accents ni majuscules, aux noms des formules lues : aucun n'est repris (`outils/verification-des-noms.txt`). Le mot « Base » est écarté, parce que SumUp et Hiboutik l'emploient pour leur formule gratuite.
- **Les prix** : la Légère suit l'exemple de l'éditeur (15 €, 50 factures). La Complète garde les 49 € des images déjà dessinées : les 50 pages qui montrent ce prix n'ont qu'à nommer la formule. L'Étendue tombe entre les deux. Ces prix se placent face aux logiciels lus :
  - Légère 15 € : Abby Plus 15 €, Pennylane Basique 14 €, sous Evoliz Essentielle 29 € ;
  - Étendue 29 € : Tactill Découverte 29 €, Evoliz Essentielle 29 € ;
  - Complète 49 € : Evoliz Avancée, Henrri VIP, Tactill Professionnel, SumUp Caisse Plus, tous à 49 € ; sous Lightspeed Basic 89 € et Innovorder Starter 79 € ;
  - aucun de ces logiciels n'a, au même prix, la caisse sécurisée, la facturation, le stock, la comptabilité et la facture électronique ensemble.
- **Aucune formule mise en avant** : le site aide à choisir par le nombre de factures du mois (idée 404), sans badge « populaire ».

### Ce que comptent les « 50 factures »

- Chaque facture de vente émise par l'établissement, de la série « FAC », compte une fois, le jour de son émission, au calendrier de l'établissement. Les factures aux particuliers comptent aussi, et chaque facture de situation compte : chacune facture le travail fait.
- Ne comptent jamais :
  - les tickets ;
  - les avoirs ;
  - les devis, les reçus d'acompte et les reçus de remboursement ;
  - la facture d'acompte, que la loi exige à chaque acompte reçu (CGI, art. 289, I, 1, c), puisque la facture finale de la même vente compte ;
  - la facture qui remplace une facture de la série « FAC » annulée par un avoir (facture rectificative). La transformation d'un ticket en facture n'en fait pas une : le ticket annulé n'est pas de la série « FAC ».
- La règle derrière ces exceptions : corriger une facture ou suivre la loi ne coûte jamais rien. Ce qui naît en plus d'une vente déjà comptée ne compte pas (CGI, art. 289, I, 5 : l'avoir vaut facture).
- La facture faite d'un ticket payé compte une fois. Le ticket ne comptait pas, et l'avoir d'annulation que la transformation émet ne compte pas (`documents-de-vente.md` l. 115). Sans cela, vendre en ticket puis transformer chaque ticket en facture ferait échapper toute la vente à la limite.
- Le compte est par établissement et par mois civil : chaque établissement a ses 50 factures. Un avoir ne fait pas baisser le compte, qui ne change jamais une fois écrit.

### L'unité payée

L'option a garde la règle : un prix par établissement compté (`abonnements.md` l. 24, l. 40), comme les logiciels de caisse. Les autres unités lues ne vont pas à PILIQI :

- par utilisateur : chaque vendeur coûterait, et la limite bloquerait la gestion de l'équipe (l. 67) ;
- par salarié ou par forme juridique : PILIQI ne lit pas la paie, et une société à dix établissements et une à un seul paieraient pareil ;
- par société : possible, en changeant l. 24 et l. 40 (option b de QA5).

## 5. Ce qu'aucune formule ne retire

Ces fonctions sont dans chacune des trois formules. Une limite ne les touche jamais.

| Ce qui reste | Loi | Ligne de règle |
|---|---|---|
| La caisse sécurisée, ses clôtures, le ticket Z, l'attestation | CGI, art. 286, I, 3° bis (CIBS, L. 216-40) ; art. 1770 duodecies : 7 500 € par logiciel ou système de caisse sans attestation | `caisse-et-clotures.md` l. 17 (tout établissement, même quand la loi ne l'exige pas) ; `societe-et-etablissements.md` l. 117 ; `abonnements.md` l. 67 |
| La réception des factures électroniques | CGI, art. 289 bis, I (réception par une plateforme agréée) ; art. 1737, IV bis (mise en demeure de trois mois, puis 500 €, puis 1 000 €) | `facture-electronique.md` l. 15 ; `abonnements.md` l. 67 |
| L'e-reporting | CGI, art. 290 et 290 A ; art. 1788 D : 500 € par transmission manquée, 15 000 € au plus par année civile | `facture-electronique.md` l. 101 ; `abonnements.md` l. 67 |
| L'émission électronique à la date d'obligation | CGI, art. 289 bis, I ; art. 1737, III : 50 € par facture, 15 000 € au plus par année civile | `facture-electronique.md` l. 17 (01/09/2026 pour les grandes entreprises et les ETI, 01/09/2027 pour les PME et les microentreprises) et l. 19 |
| L'émission de toute facture due, dès la réalisation | CGI, art. 289, I, 1, a et c, I, 3 (« La facture est, en principe, émise dès la réalisation de la livraison ou de la prestation de services », ou périodique au plus tard à la fin du mois) et I, 5 ; art. 1737, I, 3 : amende de 50 % du montant de la transaction, 5 % si elle est comptabilisée, le client professionnel solidaire ; BOI-TVA-DECLA-30-20-10, § 20, 30 et 120 | `documents-de-vente.md` ; `societe-et-etablissements.md` l. 117 |
| Les mentions obligatoires | CGI, art. 289, II ; annexe II, art. 242 nonies A ; art. 1737, II : 15 € par omission, au plus le quart du montant | `documents-de-vente.md` (mentions) |
| La conservation dix ans | C. com., L. 123-22 ; LPF, L. 102 B ; CGI, art. 289, I, 4 (« L'assujetti doit conserver un double de toutes les factures émises ») | `caisse-et-clotures.md` l. 110 ; `societe-et-etablissements.md` l. 117 (« archivage dix ans ») |
| Les droits des personnes | RGPD, art. 12, § 3 (réponse dans le mois) et art. 15 (accès) | `donnees-personnelles.md` l. 18, l. 21 et l. 28 ; `abonnements.md` l. 67 |
| Le contrat de sous-traitance | RGPD, art. 28 | `donnees-personnelles.md` l. 37 |
| L'export complet et le départ | — | `abonnements.md` l. 67 et l. 76 ; `donnees-personnelles.md` l. 28 (accès et portabilité) et l. 50 |
| Le FEC | LPF, L. 47 A | `comptabilite.md` l. 13 |
| Le livre de police | C. pén., art. 321-7 | `livre-de-police-et-occasion.md` l. 16 et l. 29 |
| La TVA sur la marge, l'état récapitulatif, les preuves d'exonération | CGI, art. 297 A, 289 B, 262 ter et 262, I | `prix-et-tva.md` l. 140 ; `territoires-et-ventes-hors-de-france.md` l. 51, l. 81 et l. 115 |
| La taxe de séjour | CGCT, L. 2333-29 et suivants | `hebergement-chantiers-location.md` l. 42 |
| Le livre des recettes du micro-entrepreneur | CGI, art. 50-0 et 102 ter ; C. com., L. 123-28 | `emails-audit-fichiers.md` l. 61 |
| Tout ce que la liste « Ni un impayé… » protège : la clôture de caisse et le ticket Z, l'e-reporting, la réception des factures, l'accusé de réception d'une rétractation, la consultation et le téléchargement de tout document, registre et journal, l'export complet, le départ et son attestation, la réponse à une demande d'une personne, les effacements à leur terme, la gestion de l'équipe et le paiement du reste dû | — | `abonnements.md` l. 67 |
| Tout « Ce qu'a tout établissement, sans case » : services, articles fabriqués, devis, acomptes, factures, avoirs, paiements, relances, caisse sécurisée, caisses personnelles, clôtures, débours, lignes exonérées, ventes hors de France, facture électronique et e-reporting, charges, équipe, postes reconnus, téléchargements, archivage dix ans | — | `societe-et-etablissements.md` l. 117 |
| Ce que lisent et font le cabinet lié et l'expert-comptable déclaré pour les obligations du client (pièces, TVA, FEC, échanges) | — | nouvelle ligne proposée (`regles-proposees.md`) |

### Lois citées et comment elles ont été lues

| Texte | Lecture |
|---|---|
| CGI, art. 289 (I, 1, a et c ; I, 3 ; I, 4 ; I, 5 ; II) | lu (CGI consolidé du 21/11/2026) ; et lu (BOFiP) : BOI-TVA-DECLA-30-20-10, § 20, 30, 40 et 120 |
| CGI, art. 289 bis, 290 et 290 A | lu (CGI consolidé du 21/11/2026) |
| CGI, art. 1737 (I, 3 ; II ; III ; IV bis), 1770 duodecies et 1788 D | lu (CGI consolidé du 21/11/2026) |
| CGI, art. 286, I, 3° bis | lu (CGI consolidé du 21/11/2026) |
| CGI, art. 297 A, 289 B, 262 ter et 262 | lu (CGI consolidé du 21/11/2026) |
| CGI, art. 50-0 et 102 ter | lu (CGI consolidé du 21/11/2026) |
| LPF, L. 47 A et L. 102 B | lu (LPF consolidé du 27/11/2026) |
| BOI-TVA-DECLA-30-20-10 | lu (BOFiP, bofip.impots.gouv.fr/node/2137, version du 25/09/2019) |
| CGI, annexe II, art. 242 nonies A | cité d'après `abonnements.md` l. 42 |
| CIBS, L. 216-40 | cité d'après `caisse-et-clotures.md` l. 152 |
| C. com., L. 123-22 | cité d'après `caisse-et-clotures.md` l. 112 et `abonnements.md` l. 49 |
| C. com., L. 123-28 | cité d'après `comptabilite.md` l. 88 |
| C. com., L. 442-1, I, 2° ; C. civ., art. 1171 | cité d'après `abonnements.md` l. 75 |
| C. pén., art. 321-7 | cité d'après `societe-et-etablissements.md` l. 136 |
| CGCT, L. 2333-29 | cité d'après `hebergement-chantiers-location.md` l. 33 |
| RGPD, art. 12, § 3 et art. 15 | cité d'après `donnees-personnelles.md` l. 21 et l. 28 |
| RGPD, art. 28 | cité d'après `donnees-personnelles.md` l. 36, l. 37 et l. 50 |

## 6. Ce qui se passe à la limite

**Rien ne s'arrête.**

- La facture au-delà de la limite s'émet comme les autres, sans question ni attente. Une facture due à un professionnel ne se refuse jamais (CGI, art. 289, I, 1, a). Elle ne se repousse pas au mois suivant non plus : elle s'émet dès la réalisation, ou au plus tard à la fin du mois pour une facture périodique (art. 289, I, 3). Ne pas la délivrer coûte 50 % du montant, 5 % si la transaction est comptabilisée (art. 1737, I, 3). Cette amende ne vise pas les ventes au détail aux particuliers (art. 1737, I, dernier alinéa), mais un particulier qui demande sa facture l'obtient aussi.
- Une vente à la caisse ne se bloque jamais : les tickets ne comptent pas.
- Le vendeur ne voit rien de la limite. Aucun écran d'un établissement ne montre l'abonnement (`abonnements.md` l. 34).

**Option a : un supplément plafonné.**

- Chaque facture au-delà de la limite ajoute 0,20 € HT au mois de son établissement.
- Le mois de cet établissement ne coûte jamais plus que ses mêmes jours comptés et ses mêmes factures dans une seule formule plus haute que la plus basse qu'il a eue ce mois-là.
- Le supplément s'imprime sous la ligne de l'établissement, sur la facture de PILIQI, avec le nombre de factures au-delà et le plafond appliqué. Il prend la TVA du territoire de l'établissement (l. 45).

Exemples, calculés en centimes entiers par `outils/exemples.py` :

{{EXEMPLES}}

Pourquoi ce choix :

- Le prix suit l'usage, sans saut. La 51e facture coûte 0,20 €, pas 14 €.
- Le plafond garantit qu'on ne paie jamais plus qu'en choisissant soi-même la formule du dessus. Un supplément sans plafond ressemblerait à une pénalité, et une clause qui crée un déséquilibre significatif est fautive (C. com., L. 442-1, I, 2° ; C. civ., art. 1171). Le seul tarif lu qui fait payer chaque facture au-delà d'un quota, Facilia, demande 1 € HT par facture, sans plafond.
- La règle du jour reste vraie : « l'abonnement suit la formule en vigueur chaque jour » (l. 24). Faire passer la seule ligne d'un établissement à la formule du dessus mettrait deux formules dans la même société le même jour, ce que l. 24 ne permet pas. Faire passer toute la société ferait payer aux autres établissements l'activité d'un seul (option c de QA3).
- Le supplément est une ligne de prix de la formule datée. Il se dit avant le choix : page publique, écran du choix, conditions générales. Il « ne naît qu'avec la formule acceptée » (l. 24). Ce n'est pas une hausse de prix (l. 75). Un nouveau montant du supplément, ou une nouvelle limite, est une nouvelle formule datée, annoncée trois mois avant, jamais dans les douze mois qui suivent la validation.

**La société est prévenue avant.**

- Qui est prévenu : le propriétaire et l'administrateur qui a accès à tous les établissements, et eux seuls (l. 33 à 36, l. 68).
- Où : l'« À faire » de l'espace de la société, un bandeau sur la page « Abonnement », un e-mail.
- Quand, pour chaque établissement : à 80 % de la limite (40 sur 50, 240 sur 300), à la limite, puis à la première facture au-delà. Un seul e-mail par seuil et par mois.
- Texte, par exemple : « Boutique du port a émis 40 des 50 factures de la formule Légère ce mois-ci. Au-delà, chaque facture coûte 0,20 € HT, sans que le mois dépasse le prix de la formule Étendue. »
- Le nom de l'établissement ne s'écrit que pour qui voit toute la société (l. 68).
- Aucun écran d'un établissement, aucun vendeur, aucun responsable n'est prévenu. Le comptable ne voit rien non plus (l. 35).

**Rien ne se recalcule.**

- Le compte s'écrit à l'émission, dans la transaction qui prend le numéro, sous le verrou de la série (`documents-de-vente.md` l. 35).
- Il est tenu par établissement et par jour, dans une table de totaux de l'établissement. Il ne change jamais ensuite.
- La facture de PILIQI se fait une seule fois, le 1er du mois suivant, depuis ce compte et les jours comptés, sans lire aucun document (l. 84, à compléter).

## 7. Le cabinet

Ce qu'on lit ailleurs :

- Les logiciels des cabinets font payer par dossier :
  - Pennylane : 8 € HT par dossier et par mois, 2 € pour une SCI ou une LMNP, remise de 0 à 20 % selon le volume du cabinet ;
  - Tiime Expert : 6,99 € par dossier (article de 2024, non confirmé en 2026) ;
  - Dext : prix dégressif par dossier, montant non affiché ;
  - MyUnisoft : 15 à 25 € selon un comparateur, non selon l'éditeur ;
  - Inqom et ACD : aucun prix.
- Chez Pennylane, le cabinet paie les plans « collaboratifs » de ses clients.

Ce que disent les règles de PILIQI :

- un cabinet est une société et paie ses établissements (l. 29) ;
- chaque client paie le sien (l. 29) ;
- sans établissement ouvert mais avec au moins un lien actif, le cabinet paie une ligne « Espace du cabinet » au prix d'un établissement de sa formule (l. 28).

**Option a : aucune formule à part.**

- Le cabinet choisit la Légère, l'Étendue ou la Complète, comme toute société.
- Chaque formule a toutes les fonctions du cabinet : son espace, ses dossiers liés et non liés, la production, les échanges, la paie, les livrables, les honoraires à facturer (P13 à P18, côté comptable). Elles portent des obligations du cabinet : la lettre de mission, la vigilance et sa conservation (`equipe-du-cabinet.md`), la conservation des échanges (`echanges-cabinet-client.md` l. 25).
- Sa limite est celle de tous : les factures de ses établissements. Un cabinet qui facture chaque mois ses honoraires à 50 clients ou plus dépasse la limite de la Légère, et le plafond le ramène au prix de l'Étendue ou de la Complète.
- La ligne « Espace du cabinet » coûte le prix d'un établissement de sa formule, sans supplément (la ligne n'a pas d'établissement, donc aucune facture) :
  - 15 € en Légère ;
  - 29 € en Étendue ;
  - 49 € en Complète.
- Aucun prix par dossier : chaque client paie son propre abonnement.
- **Nouvelle ligne** : la formule d'une société ne change jamais ce que lisent ou font son cabinet lié et son expert-comptable déclaré. Une société en Légère a le même cabinet qu'une société en Complète. Les chiffres clés et les graphiques ne se montrent jamais au comptable (`tableau-de-bord.md` l. 84), et aucune fonction réservée ne sert une obligation du client. Le cabinet lit donc tout ce qu'il faut pour les obligations de son client : pièces, TVA, FEC, échanges.

**Le risque, et l'option b.**

- Les dossiers non liés ne paient rien, mais coûtent à l'éditeur : comptabilité gardée dix ans, factures reçues d'autres plateformes (`facture-electronique.md` l. 28), FEC.
- L'option b de QA6 ajoute une ligne de prix à la formule du cabinet : 2 € HT par dossier non lié et par mois, au-delà de dix. C'est sous Pennylane (8 €) et Tiime (6,99 €). Cette ligne naît avec la formule acceptée (l. 24).

## 8. Le passage d'une formule à l'autre

**Qui.** Le propriétaire seul, la double authentification redemandée, jamais depuis un poste reconnu, comme pour résilier (l. 58). Le geste porte son jeton et s'inscrit au journal d'audit. L'administrateur de tous les établissements lit la formule, sans bouton.

**À la validation.**

- Le propriétaire choisit sa formule pendant les premières étapes. Il peut en changer jusqu'à la validation. Sans choix, c'est la Légère.
- L'écran « Votre abonnement commence » montre la formule, sa limite, le supplément, le prix HT et TTC par établissement, les établissements comptés et la date de la première facture (l. 30).

**Monter.**

- Le changement prend effet aujourd'hui. Ce jour compte déjà à la nouvelle formule.
- Les fonctions s'ouvrent aussitôt.

**Descendre.**

- Le changement prend effet à la fin du jour choisi, aujourd'hui ou plus tard, comme une résiliation (l. 71). Il s'annule jusqu'à cette date.
- Les fonctions restent jusqu'à la fin du jour choisi.
- Ensuite, rien ne s'efface :
  - les graphiques, les chiffres clés et la « Trésorerie » se cachent, et leurs tables de totaux continuent ;
  - les jetons de l'API se suspendent, et chaque appel reçoit un refus clair ;
  - aucun nouveau lien de paiement ne part, mais un lien déjà envoyé reste payable par le client ;
  - si l'éditeur les retient : les semaines à venir se cachent avec la « Trésorerie » ; « Proposer depuis le stock bas » se cache, mais une commande déjà faite reste lisible et se reprend dans une facture d'achat ; la caisse ne propose plus la remise de fidélité, et les remises faites restent sur leurs documents.
- Avant la confirmation, l'écran dit ce que le mois en cours coûtera. Par exemple : « Ce mois-ci, Boutique du port a déjà émis 120 factures : chaque nouvelle facture y coûtera 0,20 € HT, sans que le mois dépasse le prix de l'Étendue. »

**Les quatre règles respectées.**

- « Une nouvelle formule datée » (l. 24) : les formules ne changent jamais. La société change de formule, c'est-à-dire qu'une nouvelle période datée de son abonnement commence (du …, au …). Un nouveau prix, une nouvelle limite ou un nouveau supplément fait une nouvelle formule datée.
- « L'abonnement suit la formule en vigueur chaque jour » (l. 24) : chaque jour a une seule formule pour toute la société. Le jour du changement compte à la plus haute des deux.
- La facture se fait une seule fois, ligne par ligne (l. 40). La ligne de chaque établissement additionne ses jours de chaque formule et s'arrondit une fois. Par exemple :
  - Légère jusqu'au 19, Étendue dès le 20, dans un mois de 31 jours : (15,00 × 19 + 29,00 × 12) ÷ 31 = 20,42 € ;
  - Étendue jusqu'au 20, Légère dès le 21 : (29,00 × 20 + 15,00 × 11) ÷ 31 = 24,03 €.
  - Chaque facture du mois se juge à la limite de la formule du jour de son émission. Le plafond compare avec les formules plus hautes que la plus basse du mois. Monter le dernier jour du mois n'efface donc pas le supplément des jours d'avant.
- Aucune hausse dans les douze mois (l. 75). Pendant les douze mois qui suivent sa validation, la société garde, pour chaque formule, le prix, la limite et le supplément en vigueur à sa validation, même si elle change de formule. Une limite plus basse vaut une hausse : une nouvelle limite, comme un nouveau supplément, est une nouvelle formule datée, annoncée trois mois avant. Monter est son choix, pas une hausse ; la règle des douze mois vise les prix que fixe l'éditeur.

**Réactiver.** Une société résiliée qui se réactive (l. 74) reprend sa dernière formule ; elle peut en choisir une autre sur la même fenêtre.

## 9. Les écrans

Le détail, page par page, est dans `pages-a-redessiner.json`.

**Pages qui montrent le prix de 49 €.** `outils/relever_49.py` lit le texte visible de chaque page de `en-cours/`, hors `depart-*`. Il garde « 49 € » quand un mot de l'abonnement est tout près. Résultat :

- 50 pages au sens strict ;
- 48 où le prix est dans la page, 2 où il n'est que dans l'annotation (E24.3 et sa copie 1d) ;
- 3 pages écartées, parce que leur 49 € est un autre montant (N4.7, R14.1, R23.1) ;
- un relevé large, qui cherche « 49 € » partout, trouve 184 pages, parce qu'il prend aussi 126,49 € ou 1 249,00 € : ce chiffre ne compte pas.

**Pages qui changent sans montrer 49 €.** `outils/relever_pages.py` cherche aussi le prix unique (« Un seul prix », « tout compris »), son TTC (58,80 €, 53,17 €), les exemples chiffrés, « par établissement et par mois » et « le prix de l'abonnement ». Il écarte les relevés de banque (« CB EMBALLAGES EXPRESS », − 58,80 €). Il trouve 12 pages de plus.

**Hypothèse qui garde les montants.** La société des exemples déjà dessinés passe en Complète, à 49 € HT. Ses factures, ses TTC et ses restes dus restent alors justes. Seuls changent le nom de la formule et l'en-tête du prix unique.

**Comptes.**

- 62 pages existantes touchées, en 22 écrans :
  - 56 à redessiner, dont les 50 qui montrent 49 € ;
  - 6 à relire seulement (EM24.2, EM24.3, EM24.4, EM24.6, E25.3 et sa copie), dont les montants restent justes en Complète.
- Le relevé large de 102 pages, une fois retirées les fausses alertes (banque, CA3, DSN, « qui paie » de C8.1, dépôt-vente), revient à ces 62.

**Fonctions proposées par l'étude des logiciels.** Leurs écrans se dessinent avec elles, hors de ce compte. Trois ont un état de plus, en Légère : l'onglet « Semaines à venir » (QL3), le bouton « Proposer depuis le stock bas » (QL4) et la remise de fidélité proposée à la caisse et à la facture (QL8) n'y paraissent pas.

**14 nouvelles pages.**

- les premières étapes avec « Choisir votre formule » ;
- la fenêtre du choix avant la validation ;
- la fenêtre « Changer de formule », pour monter et pour descendre ;
- le refus depuis un poste reconnu ;
- la page « Abonnement » avec une descente à venir ;
- la page « Abonnement » avec la limite proche ;
- la page « Abonnement » au-delà de la limite ;
- les deux lignes de l'« À faire » ;
- la facture de PILIQI avec un supplément ;
- la facture de PILIQI avec deux formules dans le mois ;
- les trois e-mails : limite proche, limite dépassée, formule changée.

Par écran :

| Écran | Ce qui change |
|---|---|
| SP8 « Abonnements » (page publique) | La phrase « 49 € HT par établissement ouvert et par mois, tout compris » devient le tableau des trois formules : prix HT et TTC (20 %, 8,5 %, sans TVA), limite, supplément et plafond, fonctions en plus. Le calculateur demande les établissements et les factures du mois. Il donne le prix de chaque formule, sans appeler le serveur. « Tout est dans le prix » devient « Dans chaque formule » : la liste du § 5. « Comptes et caisses sans limite » reste. L'exemple chiffré passe aux trois formules. |
| SP1 « Accueil » | Le prix de 49 € devient « Trois formules : 15 €, 29 € ou 49 € HT par établissement et par mois », sans « dès ». |
| E24.1 « Votre abonnement commence » (propriétaire, administrateur, copies 1c et 1d) | Le nom de la formule, sa limite, le supplément et son plafond ; le lien « Changer de formule » jusqu'à la validation. |
| E24.8 « Premières étapes » | Une étape « Choisir votre formule ». |
| N24.1 « Abonnement », 15 états et 4 copies (1c, 1d) ; l'état « compte sans accès » ne change pas | L'en-tête « Un seul prix, sans limite… » devient la carte de la formule. Elle montre le nom, le prix, la limite, puis le compte du mois de chaque établissement (« 32 factures sur 50 »). Elle a le bouton « Changer de formule » pour le propriétaire seul. |
| N24.1 limite proche, limite dépassée (nouveaux états) | Le bandeau et le compte de chaque établissement. |
| Fenêtre « Changer de formule » (nouvelle) | Les trois formules, ce que coûtera le mois en cours, la date d'effet, la double authentification. |
| E24.5 « Établissements comptés ce mois » | Le montant prévu dit la formule et le supplément prévu à ce jour. |
| E24.6 « À faire » | Les lignes « limite proche » et « limite dépassée ». |
| N24.2 et N24.6 « Factures de PILIQI », facture et avoir | La ligne nomme la formule ; une ligne « Factures au-delà de la limite » ; une ligne à deux formules quand la société en a changé. |
| N25.16 (éditeur) | L'avoir et la vue du mois avec la formule et le supplément. |
| E24.9 « Conditions générales » | La partie « Abonnement » nomme les trois formules, leurs limites, le supplément, son plafond, et la règle du changement de formule. |
| EM24.1, EM24.11, nouveaux e-mails de la limite | Le prix de la formule ; la limite proche et la limite dépassée. |
| N24.3, N24.4, N24.5 | L'en-tête de la page « Abonnement » derrière la fenêtre, et le prix de la formule à la réactivation. |
| E25.3, R24.1, R24.2 | Le TTC de 58,80 € devient celui de la formule. Les pages du cabinet nomment la formule de son « Espace du cabinet ». |

## Ce qui reste douteux

- **Les montants sont des propositions de Claude.** 15, 29, 49 €, 50 et 300 factures, 0,20 € par facture : seul l'exemple de l'éditeur (15 €, 50 factures) vient de lui. Tout attend son accord écrit (Q24.1).
- **Les tickets ne comptent pas.** Une boutique ou un restaurant qui vend surtout au ticket reste en Légère, à 15 €, même avec une grosse activité. C'est l'exemple de l'éditeur (« 50 factures »), mais c'est un manque à gagner possible. Si l'éditeur les retient, la remise de fidélité (QL8) et les quantités proposées depuis le stock bas (QL4), réservées à l'Étendue, donnent aux boutiques une raison de monter, sans rien bloquer ; réserver aussi les variantes (QL2, option d de QA10) en donnerait une de plus au commerce de mode.
- **Les fonctions de l'étude des logiciels** ne prennent leur place que si l'éditeur retient chacune (QL1 à QL10 et QL16). Leur rang dans les formules est une proposition de Claude, comme les montants.
- **Le plafond est juste, mais long à expliquer.** « Jamais plus que la formule du dessus » se dit en une phrase. Le calcul, lui, compare plusieurs formules à la fin du mois. Les conditions générales et la facture doivent le montrer simplement (une ligne « plafond appliqué »).
- **Certains prix sont lus par recherche** : Tactill, Hiboutik, Zelty, Tiller, EBP, Sage, MyUnisoft, Tiime Expert (prix de 2024). Odoo est lu en dollars canadiens. Deux pages se contredisent : SumUp (39 ou 49 €) et Sage.
- **Les lois** du CGI et du LPF ont été lues dans l'édition consolidée du 21/11/2026 (CGI) et du 27/11/2026 (LPF), Légifrance refusant la lecture automatique ; les autres textes sont cités d'après les règles (tableau de la fin du § 5). La page du BOFiP sur l'article 289 est la version du 25/09/2019, que le texte actuel de l'article confirme.
- **Hors des formules : la suspension pour impayé.** Elle a les effets de toute suspension (`abonnements.md` l. 64) : lecture seule, « plus aucune vente » (`societe-et-etablissements.md` l. 18, décision de l'éditeur du 10/12/2026). Pendant ce temps, une facture due à un professionnel ne s'émet pas dans PILIQI. Cette décision de l'éditeur ne change pas ici ; elle mérite seulement son regard au vu de l'article 289, I, 3 du CGI.

## 10. Les 185 fonctions et leur formule

Produit par `outils/classer_fonctions.py` depuis l'inventaire du 14/12/2026 (`site-public/tout/inventaire.md`). Le script s'arrête si une fonction n'a pas de classe.

{{CLASSEMENT}}

### Fonctions proposées par l'étude des logiciels

Produit par `outils/classer_propositions.py` depuis `comparaison/logiciels/propositions.json`. Ces onze fonctions ne sont pas dans l'inventaire ; chacune passe les mêmes contrôles que les 185 (une loi, une règle, `abonnements.md` l. 67, `societe-et-etablissements.md` l. 117), plus un : une descente de formule ne doit rien perdre ni laisser en plan. Chaque place ne vaut que si l'éditeur retient l'option a de la proposition.

{{PROPOSITIONS}}

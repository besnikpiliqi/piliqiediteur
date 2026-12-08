# Suite de l'audit des décisions : vérification contre la maquette et décisions prêtes à écrire

Rapport du 08/12/2026, en réponse à `consigne-suite.md`. Aucun fichier n'a été modifié hors du dossier `audit-decisions/` ; ni commit ni push.

Chemins abrégés dans ce rapport :
- `maquette/…` et `cahier/…` : `/tmp/claude-0/s/776445562285/scratchpad/integration/maquette-et-cahier/maquette/…` et `…/cahier/…` ;
- `PLAN-BASE` : `…/maquette-et-cahier/PLAN-BASE-DANS-LE-NAVIGATEUR.md` (les 19 modules de la maquette, partie 2) ;
- `rules/…` : `/home/user/piliqiediteur/.claude/rules/…` ;
- `app/…` et `tests/…` : le code existant, sous `/home/user/piliqiediteur/` ;
- `notes/…` : `/tmp/claude-0/s/776445562285/scratchpad/notes/notes/…`.

Le module cité pour chaque point est le module de la maquette (`PLAN-BASE`, partie 2, et `cahier/7-tests-de-piliqi/0-lire-ce-cahier.md`), avec ses lots de `cahier/5`.

Une source de droit marquée « lu » a été lue en ligne pendant ce travail. Une source marquée « non relu » est citée de mémoire et doit être relue avant d'être écrite dans le cahier. Les articles du CGI cités valent jusqu'au 31/12/2026 ; le CIBS les reprend au 01/01/2027, et ses numéros restent à relire avant d'être écrits.

## Résumé

- **Points G1 à G10.**
  - Aucun des dix n'est appliqué dans la maquette.
  - G5 n'est pas absent : il est déjà dans les règles (`rules/caisse-et-clotures.md:56`), dans le code existant et dans le plan (L26, L84). Il reste deux retouches du cahier.
  - G3 est contredit par la maquette, qui vend une « Carte cadeau jeux 25 € » (`maquette/demo/app-etab.js:25`).
  - G8 n'est que partiellement dans la maquette. Le contrôle de la saisie est dans un formulaire qui ne sert plus (`app-etab.js:439`) ; le formulaire en service (`app-vente.js:86`) n'en a pas.
  - Les autres points ne sont nulle part, ni dans la maquette ni dans le code existant.
- **Tous les points restent valables**, avec ces ajustements imposés par la loi ou par les règles d'aujourd'hui :
  - G1 : la facture née d'un ticket est émise le jour du geste ; la date du ticket est sa date de livraison, comme le dit déjà `documents-de-vente.md:24` (T49). Elle se fait aussi pour un client professionnel, que la loi oblige à facturer. Il faut une exception à la règle du bon d'avoir et une autre au grand livre du stock.
  - G4 : la loi demande davantage que « deux parties différentes » : les deux parties doivent être indépendantes l'une de l'autre, du vendeur et du client.
  - G6 : la source du taux de change n'est pas libre (taux BCE ou taux de la douane). Les frais d'approche entrent dans le coût du stock, et la déclaration en douane comme la facture de frais doivent entrer dans la liste fermée des documents du stock. Il manque la règle qui porte la TVA autoliquidée des acquisitions et des importations dans les achats de l'établissement.
  - G7 : l'e-reporting « in » ne couvre que les acquisitions intracommunautaires et les achats autoliquidés, jamais une importation.
  - G9 : la note d'avoir du fournisseur prime, et elle peut être « nette de taxe ».
  - G10 : un bordereau PABLO ne se rectifie pas : il s'annule puis se refait. Après le visa, l'avoir ne porte pas de TVA.
- **Les trois contradictions.**
  - Q187 et Q191 ne contredisent rien : elles portent sur une TVA que la facture n'écrit pas (TVA autoliquidée) ou qui n'est pas déductible (TVA étrangère). Une phrase les accorde, avec une retouche du rappel de `CLAUDE.md`.
  - Q202 est accordée pour sa première moitié : un établissement fermé reçoit encore ses charges, qui sont des données de la société.
  - Sa seconde moitié (rien dans une société suspendue ou résiliée) contredit réellement `rules/charges-et-tva.md:40`, mais cette règle est une décision de Claude (D76, 14/11). La parole de l'éditeur sur une société est Q202 seule. Q22 parlait d'un magasin, et l'extension à la société et à la résiliation n'a pas été retrouvée chez l'éditeur.
  - C'est un choix de produit, avec une seule borne de droit : une CA3 que PILIQI prépare comprend les charges validées de sa période. Question en 3.2.
- **Questions de produit pour l'éditeur** : deux (section 3).
  - Le paiement en ligne, en trois sous-questions.
  - Ce que PILIQI fait encore pour une société suspendue ou résiliée (CA3 et charges arrêtées ensemble, ou continuées ensemble ; en attendant, Q202 s'applique).

## 1. Les dix points absents (G1 à G10)

### 1.0 Tableau

| Point | Où on la trouve | Encore valable ? | Phrase de règle (texte exact en 1.x) | Fichier de règles | Module de la maquette (lots) | Sources de droit |
|---|---|---|---|---|---|---|
| G1 Ticket transformé en facture | **Nulle part.** Maquette : « Transformer en facture » n'existe que pour un devis (`app-etab.js:450`, `:469`) ; la fiche de la facture (`app-etab.js:496-515`) et la caisse (`app-etab.js:385`) n'en ont pas. Code existant : rien (`tests/Unit/matrice-des-decisions.php:6491-6493` le dit). Règles : seule trace, `documents-de-vente.md:24` (date du ticket comme date de la livraison, décision de Claude T49). | Oui, ajusté : facture émise le jour du geste, la date du ticket étant sa date de livraison (déjà T49) ; exception au bon d'avoir (`paiements-et-avoirs.md:40-41`) ; aucun mouvement de stock ; aussi pour un professionnel (obligation de facturer). Respecte « une facture émise ne change plus » et « rien n'est remboursé ». | Geste unique « Transformer en facture » d'un ticket payé : avoir d'annulation interne + facture identique soldée par lui, ni argent ni stock | `documents-de-vente.md`, `paiements-et-avoirs.md`, `achats-et-stock.md`, `caisse-et-clotures.md` | Module 6 (L21, L23, L24) ; module 9 (L39, L41) pour le client professionnel | CGI ann. II art. 242 nonies A, I-6° et I-10° (BOI-TVA-DECLA-30-20-20-10 § 140 et § 160, lu) ; CGI art. 289, I-1-a (non relu) ; BOI-TVA-DECLA-30-20-20-20 § 260 (lu) |
| G2 Paiement en ligne | **Nulle part** (seules traces : feuille de route, étape 11 ; `cahier/5` L82, `:2398-2410`). | Oui. L'argent va directement à l'établissement, ce qui évite à l'éditeur le statut de prestataire de paiement. À dire pour ne pas contredire la carte bancaire au comptoir : PILIQI ne pilote aucun terminal. Les règles du paiement (qui l'enregistre, devis, frais) doivent être tranchées avant le lot (CLAUDE.md ; L82 « Entrée »). | Pas de terminal piloté sur place ; à distance, carte (Apple Pay, Google Pay), banque ou PayPal, sur le compte du prestataire de l'établissement | `paiements-et-avoirs.md` | Module 19 (L82, étape 11) ; module 7 (L25) et module 6 (L22) pour le devis payé | Code monétaire et financier, art. L. 314-1 et L. 521-1 (non relus) |
| G3 Cartes cadeaux | **Nulle part comme règle ; contredit par la maquette** : `app-etab.js:25`, `['CRT-PSN', 'Carte cadeau jeux 25 €', 2500]`, vendu comme un produit ordinaire. Code existant : deux tests nomment un produit « Carte cadeau » (`tests/Feature/Stock/VenteSansStockTest.php:168`, `tests/Feature/Filament/SelecteurDeProduitsTest.php:146`). | Oui (choix de produit Q185 = c). C'est aussi le choix sûr : un bon a son propre régime de TVA, et le vendre comme un produit à 20 % serait faux pour un bon à usage multiple. | PILIQI ne vend ni carte cadeau ni bon d'achat, pas même comme un produit ordinaire | `catalogue.md` (+ `paiements-et-avoirs.md` : aucun mode de paiement « carte cadeau ») | Module 5 (L17) ; données fictives de la maquette à corriger tout de suite | CGI art. 256 ter, bons à usage unique ou multiple (non relu) |
| G4 Preuves d'exonération | **Nulle part.** Maquette : `base/schema.js` (`preuves_operation`, vers la ligne 4713) sans annulation ; `cahier/2-base-de-donnees/preuves_operation.md` : `emetteur` facultatif, pas d'annulation. Code existant : table en ajout seul, `emetteur` facultatif (migration `2026_10_03_100007`), `PreuvesRequises` compte les types sans comparer les émetteurs. | Oui, et la loi va plus loin : deux parties **indépendantes** l'une de l'autre, du vendeur et du client, ou un document de transport + un autre élément. C'est une présomption : la preuve incomplète reste rappelée, sans jamais bloquer la vente. | Annulation tracée en ajout seul ; « Établie par » obligatoire ; deux documents de deux parties indépendantes | `territoires-et-ventes-hors-de-france.md` (« Preuves d'export et de livraison ») | Module 7 (`preuve.noter`, + `preuve.annuler`) ; table en L21 | Règl. d'exécution (UE) 282/2011, art. 45 bis (ajouté par le règl. 2018/1912, lu sur EUR-Lex) ; BOI-TVA-CHAMP-30-20-10 § 50 et § 90 (lu) ; CGI art. 262 ter, I-1° (non relu) |
| G5 Faux ticket Z | **Dans les règles** (`caisse-et-clotures.md:56`), **dans le code existant** (`app/Domain/Facturation/Actions/RetirerUnTicketZNonSigneAction.php`, commande `editeur:retirer-ticket-z`, `app/Domain/Facturation/Support/GardesDesClotures.php`) et **dans le plan** (`cahier/5:1216`, L26 ; `:2434`, L84) ; pas dans la maquette. | Oui. Il reste deux retouches : `cahier/2-base-de-donnees/clotures_caisse.md` ne dit pas la seule suppression permise, `cahier/6` n'a pas sa ligne, et la liste fermée des effacements ne la nomme pas. | Aucune phrase nouvelle ; une ligne ajoutée à la liste des effacements (1.5) | `caisse-et-clotures.md` (liste « Conservation et effacements ») | Module 6 (L26) ; module 19 (L84, procédure de l'éditeur) | Inaltérabilité de la caisse, CGI art. 286, I-3° bis (non relu) |
| G6 Achats hors de France | **Nulle part dans les achats de l'établissement.** Maquette : aucune monnaie, douane ni importation dans les achats ; seule la CA3 du dossier du cabinet porte les lignes d'acquisitions et d'importations (`app-fin3.js:319`, `:477-501`, `app-fin.js:147`). `cahier/2` : `factures_achat.devise` seul (`factures_achat.md:45`). Code existant : colonnes `devise` à « EUR », rien d'autre. | Oui, ajusté : la source du taux de change est fermée (BCE au jour d'exigibilité, taux de la douane pour une importation) ; les frais d'approche dans le coût du stock sont exigés par les règles comptables ; il faut écrire la TVA autoliquidée des acquisitions et des importations, absente aujourd'hui (`tva-exigible-et-regimes.md:69`). Franchise (Q186) : le refus tient ; la part « services étrangers calculés » est remplacée par `charges-et-tva.md:62` (08/12/2026). | Cinq phrases (1.6) : acquisition, importation et dédouanement, frais d'approche, monnaie, franchise | `achats-et-stock.md` (nouvelle puce « Achats hors de France ») et `prix-et-tva.md` (« Achats ») | Module 5 (L17, L18) ; module 10 (L35, CA3) ; module 9 (L41, sens « in ») | CGI art. 1695, II et art. 292 (douane.gouv.fr, lu) ; CGI art. 266, 1 bis (BOI-TVA-DECLA-30-20-20-10 § 380 à § 400, lu) ; code des douanes de l'Union, art. 53 (lu) ; BOI-BIC-PDSTK-20-20-10-10 § 30 (lu) ; PCG art. 213-31 (non relu) ; CGI art. 256 bis et 269, 2-d (non relus) |
| G7 SUPER PDP : Factur-X et circuit international | **En partie dans les règles** (`facture-electronique.md:45`, `:56` nomment l'« e-reporting international », sans dire le circuit) ; feuille de route, étape 2 (« Factur-X ») ; `cahier/5` L39 (`:1597-1620`, « en Factur-X »). Rien dans la maquette ni dans le module 9 de `PLAN-BASE` ; L41 (`:1642-1670`) n'a pas `b2bint`. Code existant : `Facture::relevantDeLeInvoicing()` envoie tout professionnel en facture électronique (« simplification provisoire »). | Oui : la facture électronique ne vise que les opérations entre assujettis établis en France ; le reste passe par l'e-reporting. | Conversion en Factur-X par SUPER PDP, sans signature ni PPF ; client professionnel non établi en France et fournisseur étranger en `b2bint_invoices` | `facture-electronique.md` | Module 9 (L39, L41) | CGI art. 290, version du 21/02/2026 (lu par l'éditeur, `notes/decisions/reponses-complements-14-20.md`, point 10) ; CGI art. 289 bis (non relu) |
| G8 Pas de date passée | **Dans la maquette, en partie** : refus d'envoyer un devis dont la validité est dépassée (`app-etab.js:462`) ; le contrôle de la saisie (`app-etab.js:439`) est dans un `pgDevisForm` que `app-vente.js:491` remplace, et le formulaire en service (`app-vente.js:86`, `:90`, validation `:456-470`) n'en a pas. Code existant : refus à l'émission et à l'acceptation (`EmettreDevisAction.php:108`, `AccepterDevisAction.php:68`), aucun à la saisie (`DevisResource.php:107`). | Oui, restreint : l'échéance n'est pas saisie (elle se calcule, `app-vente.js:87`) ; la date de réception d'un paiement suit `paiements-et-avoirs.md:20` (28/11/2026) ; reste le devis. | Validité et date prévue d'un devis jamais avant le jour de la saisie | `documents-de-vente.md` (« Devis ») | Module 7 (L25) | Aucune (choix de produit V77) |
| G9 Avoir fournisseur sur une charge | **Nulle part** (ni maquette, ni `cahier/2` : `charges_montants_positifs` interdit un montant négatif, et `nature_correction IN ('extourne','remplacement')` ne sert qu'à « Corriger »). | Oui : la charge validée ne change pas ; la loi oblige le client à réduire sa déduction de la TVA de la note d'avoir ; une note « nette de taxe » n'a pas de TVA. | Avoir rattaché à la charge, montants de la note, TVA proposée par différence de cumul, en négatif au mois de la note | `charges-et-tva.md` (« Circuit d'une charge ») | Module 10 (L34, L35) | BOI-TVA-DECLA-30-20-20-20 § 260 et § 270 (lu) ; directive 2006/112/CE, art. 185, 1 (non relu) |
| G10 Détaxe et PABLO | **Nulle part** (aucun « PABLO » dans la maquette, le cahier, les règles ni le code ; `NoterBordereauDetaxeAction` et `NoterLeVisaDuBordereauAction` existent, sans avertissement à l'avoir). | Oui, précisé : un bordereau ne se modifie pas, il s'annule puis se refait ; après le visa noté, l'avoir rend le prix sans TVA et retire sa base des exportations. | Avertissement à l'avoir, annulation notée en ajout seul, avoir sans TVA après le visa | `territoires-et-ventes-hors-de-france.md` (« Détaxe ») | Module 7 (`detaxe.bordereau`, `detaxe.visa`, + `detaxe.annulation`) ; module 6 (L23, avertissement à l'avoir) | FAQ PABLO-I de la douane, décembre 2021 (lu) ; CGI art. 262, I-2° (non relu), CIBS L. 213-12, 2° et L. 213-15 (cités par les règles) |

### 1.1 G1 : transformer un ticket en facture

**Où.**
- Nulle part dans la maquette ni dans le code existant.
- Dans les règles, seule trace : `documents-de-vente.md:24` (« Une facture qui remplace un ticket prendra la date du ticket »).
- Le point 13 (case « Le client demande une facture » à la caisse) n'est pas dans la maquette non plus. Une facture à un particulier ne s'y fait que par le formulaire de vente (`app-vente.js`, client « Particulier », `:192`).

**Valable, avec quatre ajustements.**
1. **Date.**
   - La date d'une facture est celle de sa délivrance (CGI ann. II art. 242 nonies A, I-6°, BOI-TVA-DECLA-30-20-20-10 § 140).
   - La date de l'opération s'imprime quand elle en diffère (I-10°, § 160).
   - La facture est donc émise le jour du geste, et la date du ticket devient « date de la livraison ou de la prestation ».
   - `documents-de-vente.md:24` le dit déjà : il est rangé sous « Date de la livraison ou de la prestation » (décision de Claude T49, commit `ad18faca` du 16/11/2026).
   - La phrase proposée par l'audit (« à la date du ticket ») pouvait se lire comme la date de la facture elle-même, ce qui serait antidater. La phrase ci-dessous lève le doute.
2. **Bon d'avoir.**
   - `paiements-et-avoirs.md:40-41` dit que l'avoir du client comptoir est un bon d'avoir, dont le crédit ne s'impute jamais sur une autre facture.
   - L'avoir d'annulation d'un ticket transformé n'est pas un bon d'avoir : son crédit ne s'impute que sur la facture née du geste, en entier, et le client comptoir n'a jamais de solde (V211).
3. **Stock.**
   - `achats-et-stock.md` (« Le grand livre du stock ») fait rentrer le stock à tout avoir émis et sortir à toute vente.
   - Ici, ni l'avoir d'annulation ni la facture ne bougent le stock : la marchandise n'est pas revenue.
   - Il faut donc une exception écrite, sinon le stock serait compté deux fois.
4. **Client professionnel.**
   - Le point 13 réservait la facture à un particulier.
   - Or un assujetti doit facturer ses ventes à un autre assujetti (CGI art. 289, I-1-a, non relu).
   - Décision de droit (Claude) : un ticket se transforme aussi pour un professionnel. Sa facture suit alors le circuit de tout client professionnel : facture électronique pour un assujetti établi en France, e-reporting international sinon (G7).
   - L'avoir d'annulation entre dans les ventes aux particuliers de la journée, où il annule le ticket.

Le geste respecte « une facture émise ne change plus jamais » (le ticket reste intact et signé) et « rien n'est jamais remboursé » (aucun argent ne bouge).

La TVA et l'e-reporting restent justes. L'avoir et la facture tombent le même jour, et la journée du ticket reste telle quelle. La compensation n'est pas un encaissement : elle n'apparaît ni dans les paiements de la clôture ni dans l'e-reporting des paiements (choix de Claude du 11/10, point 14).

**Phrases à écrire.**

`documents-de-vente.md`, après « Transformation d'un devis accepté » :
> Transformer un ticket en facture : un ticket entièrement payé, retrouvé par son numéro, se transforme en facture en un seul geste, où l'on ne saisit que les coordonnées du client, sans rien changer à ses lignes. Dans la même transaction signée, PILIQI crée un avoir d'annulation total lié au ticket, jamais remis au client, puis une facture aux mêmes lignes, prix, taux et totaux. La facture est émise le jour du geste, avec la date du ticket comme date de la livraison ou de la prestation, et elle est payée en totalité par cet avoir (« Payé par l'avoir n° AV-… (annulation du ticket n° TK-…) »). Le geste est refusé pour un ticket qui reste dû, déjà transformé, déjà repris en partie par un avoir ou qui porte un bordereau de détaxe. Il demande les autorisations de créer un avoir et d'émettre une facture, et porte son jeton. Pour un client professionnel, la facture suit le circuit de tout client professionnel (voir « Facture électronique »).

Le refus pour un ticket qui porte un bordereau de détaxe est un choix de Claude, sans source de l'éditeur. Le bordereau désigne le ticket ; l'annuler par un avoir défairait la détaxe (voir G10).

`documents-de-vente.md:24` : facultatif, pour la clarté, remplacer « prendra la date du ticket » par :
> Une facture née d'un ticket est émise le jour de la transformation et porte la date du ticket comme date de la livraison ou de la prestation.

`paiements-et-avoirs.md`, « Bon d'avoir » :
> L'avoir d'annulation d'un ticket transformé en facture n'est pas un bon d'avoir : son crédit ne s'impute que sur la facture née de la transformation, en entier ; le client comptoir n'a jamais de solde d'avoir.

`achats-et-stock.md`, « Le grand livre du stock » :
> L'avoir d'annulation et la facture d'un ticket transformé ne font aucun mouvement de stock.

`caisse-et-clotures.md` :
> L'avoir d'annulation et la facture d'un ticket transformé entrent dans la journée du geste ; leur compensation n'est pas un encaissement.

**Module.**
- Module 6 : L21 (facture), L23 (avoir d'annulation), L24 (recherche du ticket à la caisse).
- Module 9 pour le client professionnel.
- `cahier/2` : un lien de l'avoir vers le ticket et vers la facture, par exemple `avoirs.facture_issue_id`, avec une nature « annulation d'un ticket ». Une unicité garantit une seule transformation par ticket, et une contrainte interdit tout mouvement de stock pour cette nature.
- `cahier/6` et `cahier/7`, module 6 : les refus et la concurrence (deux transformations du même ticket en même temps).

### 1.2 G2 : paiement en ligne

**Où.** Nulle part, hors la feuille de route (étape 11) et `cahier/5` L82.

**Valable.**
- V219 et V220 tiennent.
- « L'argent va directement à l'établissement, jamais à l'éditeur » est aussi le choix prudent en droit. Encaisser pour le compte d'un tiers est un service de paiement réservé aux prestataires agréés (CMF L. 314-1 et L. 521-1, non relus). L'établissement relie donc son propre compte chez le prestataire.
- `paiements-et-avoirs.md:16` garde la carte bancaire au comptoir comme mode noté, encaissé par le terminal de l'établissement. La phrase doit dire que PILIQI ne pilote aucun terminal, et non qu'aucun paiement par carte n'existe sur place.
- « Rien n'est jamais remboursé » reste vrai : une facture payée en ligne puis corrigée donne un crédit d'avoir, jamais un remboursement par le prestataire.
- Décision de Claude : une contestation du paiement par le porteur de la carte s'enregistre comme une contre-passation du paiement, et la facture redevient due.
- V220 renvoyait les règles du paiement « au moment de construire ». `CLAUDE.md` et l'« Entrée » de L82 exigent au contraire qu'elles soient tranchées dans la maquette avant le code : elles sont posées en 3.1.

**Phrase à écrire** (`paiements-et-avoirs.md`) :
> Paiement en ligne (étape 11) : PILIQI ne pilote aucun terminal de paiement sur place. À distance, le client paie une facture, ou le devis qu'il accepte, par carte bancaire (Apple Pay et Google Pay compris), depuis sa banque ou par PayPal, sur le compte du prestataire de paiement de l'établissement : l'argent va directement à l'établissement, jamais à l'éditeur. La contestation d'un paiement par carte s'enregistre comme une contre-passation de ce paiement.

**Module.**
- Module 19 (L82).
- Le devis payé touche aussi le module 7 (L25) et le module 6 (L22).

### 1.3 G3 : cartes cadeaux

**Où.**
- Aucune règle.
- La maquette contredit la décision : `app-etab.js:25` vend `CRT-PSN` « Carte cadeau jeux 25 € » comme un produit ordinaire.
- Deux tests du code existant nomment un produit « Carte cadeau ». Ce n'est qu'un nom ; il gagne à changer dans le lot qui reprend ces tests, pour ne pas laisser croire que PILIQI en vend.

**Valable.**
- C'est le choix c de Q185 (TVA9), contre la recommandation.
- En droit, la vente d'un bon a son propre régime. Le bon à usage unique est taxé à sa vente ; le bon à usage multiple ne l'est qu'à son utilisation (CGI art. 256 ter, non relu).
- Une carte de jeux vendue comme un produit à 20 % est donc fausse : la retirer de la maquette s'impose de toute façon.

**Phrase à écrire** (`catalogue.md`) :
> PILIQI ne vend ni carte cadeau ni bon d'achat, pas même comme un produit ordinaire : aucun produit, aucun mode de paiement ni aucun écran ne sert à en vendre ou à en encaisser ; le seul bon est le bon d'avoir d'un retour.

**Module.**
- Module 5 (produits, L17).
- Correction immédiate des données fictives de la maquette (`CAT_MULTIMEDIA`, `app-etab.js:25`), puis reconstruction, tests et republication.

### 1.4 G4 : preuve d'exonération et documents de transport

**Où.** Nulle part pour les trois points (détail dans le tableau).

**Valable, et la loi est plus exigeante.**
- L'art. 45 bis du règlement d'exécution 282/2011 (lu sur EUR-Lex) présume le transport vers un autre État membre dans deux cas :
  - deux éléments de preuve non contradictoires de la liste a), par exemple deux documents de transport ;
  - un élément de la liste a) et un élément de la liste b) : assurance du transport, paiement du transport, document officiel, récépissé d'entreposage.
- Dans les deux cas, les éléments sont délivrés par deux parties indépendantes l'une de l'autre, du vendeur et de l'acquéreur.
- Quand c'est le client qui transporte, il faut en plus sa déclaration écrite.
- Ce n'est qu'une présomption : le vendeur peut prouver autrement (BOI-TVA-CHAMP-30-20-10 § 50 et § 90, lu).
- Donc une preuve incomplète reste rappelée dans l'« À faire », sans jamais bloquer la vente ni le fait de noter une seule preuve.
- PILIQI ne peut vérifier que ce qui se voit :
  - les deux « Établie par » diffèrent l'un de l'autre ;
  - aucun des deux n'est la société ni le client.
- L'indépendance réelle reste déclarée par la personne qui note la preuve.

**Phrases à écrire** (`territoires-et-ventes-hors-de-france.md`, « Preuves d'export et de livraison ») :
> Chaque preuve porte « Établie par », obligatoire.
>
> Une preuve notée par erreur s'annule par une annulation tracée (auteur, instant, motif obligatoire), en ajout seul, par qui a l'autorisation de noter les preuves : rien ne s'efface, et la preuve annulée ne compte plus.
>
> Une livraison intracommunautaire n'est prouvée qu'avec deux éléments non contradictoires de deux parties différentes, indépendantes l'une de l'autre, de la société et du client (deux documents de transport, ou un document de transport et un autre élément : assurance ou paiement du transport, document officiel, récépissé d'entreposage), et la déclaration écrite du client quand c'est lui qui transporte. PILIQI vérifie que les deux « Établie par » diffèrent entre eux et ne sont ni la société ni le client. Sinon, la preuve reste incomplète et rappelée dans l'« À faire », sans bloquer la vente.

**Module.**
- Module 7 : geste `preuve.noter` existant, plus un geste `preuve.annuler`.
- La table entre en L21.
- `cahier/2` :
  - `preuves_operation.emetteur` devient obligatoire ;
  - une table nouvelle en ajout seul, `annulations_preuve_operation` : `etablissement_id`, clé composée vers la preuve, auteur, instant, motif ;
  - une unicité `(etablissement_id, preuve_operation_id)`.
- `cahier/6` : une ligne par contrainte.

### 1.5 G5 : faux ticket Z

**Où.**
- Dans les règles : `caisse-et-clotures.md:56`.
- Dans le code existant (tableau).
- Dans le plan : `cahier/5:1216` (L26) et `:2434` (L84).
- Pas dans la maquette.
- L'audit l'a dit absent parce qu'il cherchait « faux ticket Z ».

**Valable.** Rien à changer sur le fond.

**Retouches.**
- `cahier/2-base-de-donnees/clotures_caisse.md` nomme le déclencheur `clotures_caisse_ajout_seul_delete` sans dire sa seule exception : la fonction de l'éditeur efface une ligne dont la signature manque ou ne se vérifie pas, et l'inscrit au journal d'audit et au journal des événements.
- `cahier/6` n'a pas la ligne de cette règle.
- La liste fermée des effacements (`caisse-et-clotures.md:81-91`) ne la nomme pas. Ligne à ajouter :
  > un ticket Z qui n'a pas été produit par la clôture de sa journée, retiré par la procédure de l'éditeur (voir plus haut).

**Module.**
- Module 6 (L26) pour la base.
- Module 19 (L84) pour l'écran de la procédure de l'éditeur.

### 1.6 G6 : achats de l'Union, importations, franchise, dédouanement, frais, change

**Où.** Voir le tableau. Les lignes de la CA3 du dossier du cabinet existent dans la maquette, mais aucune donnée ne vient des achats de l'établissement.

**Valable, avec cinq points de droit.**
1. **TVA à l'importation.**
   - Elle est autoliquidée sur la déclaration de TVA, obligatoirement depuis le 01/01/2022 pour tout assujetti identifié en France (CGI art. 1695, II, douane.gouv.fr, lu).
   - Sa base est la valeur en douane, plus les droits et taxes autres que la TVA, plus les frais accessoires jusqu'au premier lieu de destination (CGI art. 292, lu).
   - La douane calcule cette TVA et l'écrit sur la déclaration : PILIQI la recopie et la garde, il ne la recalcule pas.
2. **Acquisition intracommunautaire.**
   - La TVA française est due par l'acheteur et se déduit sur la même déclaration (CGI art. 256 bis, non relu).
   - Elle devient exigible le 15 du mois qui suit la livraison, ou à la date de la facture si celle-ci est antérieure (CGI art. 269, 2-d, non relu).
   - Elle n'a aucun effet sur le coût du stock.
   - `tva-exigible-et-regimes.md:28` ne compte aujourd'hui que l'autoliquidation des charges, et `:69` dit que PILIQI « ne voit [pas] les acquisitions taxables ». Les deux sont à compléter.
3. **Frais d'approche.**
   - Le coût d'acquisition d'un stock comprend le prix d'achat, les droits de douane, le transport et les frais directement attribuables (BOI-BIC-PDSTK-20-20-10-10 § 30, lu ; PCG art. 213-31, non relu).
   - Q190 est donc exigé par le droit comptable.
   - Cela ne contredit pas `achats-et-stock.md:23` (« les frais de la société … ne touchent jamais le stock ») : les frais d'approche ne sont pas des frais de la société. La phrase le dira.
   - En revanche, la correction du coût par la déclaration en douane et l'ajout des frais d'approche sont des écritures du stock. `CLAUDE.md` et `achats-et-stock.md:44` refusent toute écriture sans un document de la liste fermée : les deux documents doivent y entrer (phrase ci-dessous).
   - La façon d'enregistrer la facture du transporteur est déjà tranchée par Q190 (« rattachés à la facture des marchandises »). L'arrondi de la répartition, au centime par cumul, est un choix technique de Claude.
4. **Taux de change.**
   - Pour la TVA, le taux est le dernier publié par la BCE au jour où la taxe devient exigible (CGI art. 266, 1 bis ; BOI-TVA-DECLA-30-20-20-10 § 390, lu).
   - Pour une importation, c'est le taux de la douane, fixé chaque mois (code des douanes de l'Union, art. 53, lu).
   - La « source » de Q192 et TVA16 ne peut donc pas être libre. Le relevé bancaire et « autre », que proposait le plan d'octobre, sont écartés pour la TVA. L'écart avec le cours du jour du paiement est un gain ou une perte de change, hors du stock.
5. **Franchise en base (Q186).**
   - Refuser pour l'instant les achats de marchandises dans l'Union et les importations reste un choix de produit valable. La société les traite alors hors de PILIQI, et le message doit le dire.
   - La part « services étrangers calculés, TVA non déductible » est remplacée par `charges-et-tva.md:62` (décision du 08/12/2026, que la maquette fait primer) : PILIQI ne calcule ni ne déclare cette TVA, et une phrase grise dit à la société de la déclarer.

**Phrases à écrire** (`achats-et-stock.md`, nouvelle puce « Achats hors de France » ; la TVA aussi dans `prix-et-tva.md`, « Achats ») :
> Une facture d'un fournisseur établi dans un autre pays de l'Union, qui vend à la société sous son n° de TVA, est une acquisition intracommunautaire : elle se saisit hors taxe, et PILIQI calcule la TVA française de chaque taux (total HT du taux × taux, arrondi une fois), due et déductible au mois où elle devient exigible (le 15 du mois qui suit la livraison, ou la date de la facture si elle est antérieure), sans effet sur le coût du stock.
>
> Une importation porte la TVA et les droits de sa déclaration en douane, recopiés de la déclaration et gardés : la TVA est autoliquidée, due et déductible au mois de la déclaration ; les droits entrent dans le coût du stock. L'achat se valide avant la déclaration, avec un coût provisoire, et entre dans la liste « Dédouanement à compléter ». La saisie de la déclaration corrige le coût, sauf après un avoir fournisseur sur cet achat ; la déclaration en douane est la pièce qui justifie cette correction.
>
> Les frais de transport et de douane d'un achat de marchandises ne sont pas des frais de la société : ils entrent dans le coût du stock, répartis entre ses lignes selon leur valeur (par cumul, au centime), y compris la facture d'un transporteur ou d'un transitaire rattachée à la facture des marchandises. Cette facture rattachée est un achat de l'établissement : sa TVA se déduit comme celle d'un achat, son HT va au coût du stock, et elle ne se saisit jamais aussi en charge ; une facture de transport qui n'est rattachée à aucun achat de marchandises est une charge.
>
> La déclaration en douane d'une importation et la facture de frais rattachée entrent dans la liste fermée des documents qui justifient une écriture du grand livre du stock : la correction du coût qu'elles portent, dans la limite des lignes de l'achat.
>
> Une facture en monnaie étrangère se saisit dans sa monnaie, avec un taux de change à huit décimales et sa source : le dernier taux de la Banque centrale européenne au jour où la TVA devient exigible, ou le taux de la déclaration en douane pour une importation. Ses montants se convertissent une fois en centimes d'euro à la validation et se gardent ; une monnaie sans taux bloque la validation.
>
> Dans une société en franchise en base, un achat de marchandises à un fournisseur d'un autre pays de l'Union et une importation sont refusés, avec un message qui dit de les traiter hors de PILIQI.

**Module.**
- Module 5 : L17 (facture d'achat, monnaie, nature de l'achat, dédouanement, frais d'approche) et L18 (avoir fournisseur, gel de la correction du coût).
- Module 10 (L35) : les lignes de la CA3 d'après ces achats.
- Module 9 (L41) : l'e-reporting du sens « in » (1.7).
- `cahier/2-base-de-donnees/factures_achat.md`, colonnes à ajouter :
  - `nature_achat` (France, acquisition intracommunautaire, importation, fournisseur non établi) ;
  - `taux_change numeric(18,8)` et `source_taux_change` (liste fermée) ;
  - pour l'importation : n°, date, droits et TVA de la déclaration, et `cout_provisoire`.
- `cahier/2` : une table des frais d'approche, avec une clé composée vers la facture d'achat de l'établissement.
- `cahier/6` et `cahier/4` (4.1 à 4.3).

### 1.7 G7 : Factur-X par SUPER PDP et circuit international

**Où.** En partie dans les règles et le plan (tableau). Rien dans la maquette ni dans le module 9 de `PLAN-BASE`.

**Valable.**
- La facture électronique vise les opérations entre assujettis établis en France.
- Les opérations avec un professionnel non établi en France, et les acquisitions auprès d'un fournisseur non établi, relèvent de l'e-reporting (CGI art. 290, I-1° et 3°, version du 21/02/2026, lu par l'éditeur).
- Q432 est un fait technique de l'API de SUPER PDP, que le bac à sable vérifiera.
- Le test de L39 « le PDF porte le XML » reste vrai : le fichier converti porte le XML.

**Phrases à écrire** (`facture-electronique.md`) :
> Émission : PILIQI envoie la facture en données (en_invoice) à SUPER PDP, la fait convertir en Factur-X, envoie ce fichier, puis lit le rapport de validation ; il ne signe rien et ne dépose rien au PPF : la facture va à la plateforme du client.
>
> Un client professionnel non établi en France (export, livraison intracommunautaire, prestation à un professionnel établi hors de France) ne reçoit pas de facture électronique : sa facture se remet en PDF et ses données entrent, facture par facture, dans l'e-reporting des opérations internationales entre professionnels (`b2bint_invoices`, sens « out »). Dans le sens « in », y entrent seulement une acquisition intracommunautaire et un achat autoliquidé auprès d'un fournisseur non établi en France, en facture d'achat ou en charge ; une importation, dédouanée, n'y entre jamais (voir « Achats et stock »).

Cette limite suit l'art. 290, I-3° et le point 12 des notes du 11/10/2026 (« importations hors UE … pas d'e-reporting »). L'achat auprès d'un fournisseur de Monaco garde sa règle (`achats-et-stock.md:53`).

`Facture::relevantDeLeInvoicing()` suivra ce circuit (L39).

**Module.** Module 9 : L39, et L41 pour `b2bint_invoices` dans les deux sens. Le module 9 de `PLAN-BASE` et L41 doivent l'ajouter.

### 1.8 G8 : aucune date passée

**Où.** Dans la maquette en partie (tableau) : le contrôle de la saisie manque dans le formulaire en service.

**Valable, restreint.**
- V77 visait « échéance, date de paiement… ».
- L'échéance ne se saisit pas : elle vaut « date d'émission + délai » (`app-vente.js:87`).
- La date de réception d'un paiement a sa règle, du 28/11/2026 (`paiements-et-avoirs.md:20` : jamais après le jour de saisie).
- La date de la livraison d'une facture est souvent passée par nature.
- Il reste les dates d'un devis, qui annoncent l'avenir.
- La règle va dans `documents-de-vente.md` plutôt que dans `ecrans.md`, l'audit le proposait « à confirmer ». Elle complète `:86` (devis brouillon dont la validité est dépassée).

**Phrase à écrire** (`documents-de-vente.md`, « Devis ») :
> Un devis n'accepte ni une date de validité ni une date prévue de la livraison ou de la prestation antérieure au jour de sa saisie, au calendrier de l'établissement, avec un message clair.

**Module.**
- Module 7 (L25).
- Correction de la maquette : le contrôle se met dans `validerLaVente` (`app-vente.js:456-470`) pour un devis. Le code mort de `app-etab.js:439` se retire quand le module 7 rebranche `pgDevisForm`.
- Code de PILIQI :
  - `minDate` du `DatePicker` (`DevisResource.php:107`) ;
  - la même règle côté serveur ;
  - un test en navigateur.

### 1.9 G9 : avoir d'un fournisseur sur une charge

**Où.** Nulle part.

**Valable, précisé.**
- Le client qui a déjà déduit la TVA de la facture doit « atténuer le montant de cette déduction à concurrence de la taxe figurant sur la note d'avoir » (BOI-TVA-DECLA-30-20-20-20 § 260, lu).
- Si le fournisseur renonce à régulariser sa TVA, sa note est « nette de taxe », et le client n'a rien à réduire (§ 270, lu).
- La note du fournisseur prime donc sur le calcul de PILIQI, comme pour un avoir fournisseur d'achat (`prix-et-tva.md:169`).
- Le texte ne fixe pas la période de la réduction. Décision de Claude : le mois de TVA de la note, ou le mois en cours quand celui-ci est déjà déclaré, comme pour « Corriger » (`charges-et-tva.md:38`).
- L'avoir est distinct de « Corriger » (extourne et charge nouvelle, pour une erreur de saisie) : c'est un document nouveau du fournisseur.
- `cahier/2` (`charges_montants_positifs`) interdit un montant négatif. L'avoir se range donc en nature à part, avec des montants positifs et un signe donné par sa nature, ou dans une table à part. C'est un choix du module 10.

**Phrase à écrire** (`charges-et-tva.md`, « Circuit d'une charge ») :
> Un avoir d'un fournisseur sur une charge validée se dépose comme une charge, rattaché à elle, sans jamais la modifier. Il garde les montants de sa note d'avoir, qui prime : PILIQI propose pour chaque taux la TVA du HT cumulé des avoirs de la charge, moins ce que ses avoirs précédents ont déjà rendu, avec les tolérances des charges ; une note « nette de taxe » n'a pas de TVA. Sa TVA déductible se réduit dans la même proportion que celle de la charge (nature, prorata). Il compte en négatif au mois de TVA de sa note, ou au mois en cours quand celui-ci est déjà déclaré, et ne rend jamais plus que ce qui reste de la charge.

**Module.**
- Module 10 (L34, L35).
- `cahier/2-base-de-donnees/charges.md` : le lien et la nature de l'avoir.
- `cahier/6`, `cahier/7` (module 10) et `cahier/4` (4.4).

### 1.10 G10 : détaxe, avoir et PABLO

**Où.** Nulle part.

**Valable, précisé par la FAQ PABLO-I de la douane** (décembre 2021, lu) :
- « Vous pouvez annuler un bordereau émis au sein de l'application. »
- « Les montants par marchandise ne sont pas modifiables. »

« Rectifier » veut donc dire : annuler, puis émettre un nouveau bordereau pour les articles gardés.

Après le visa noté :
- la règle R2 a déjà retiré la TVA du ticket et porté sa base aux exportations (`territoires-et-ventes-hors-de-france.md:74`) ;
- un avoir qui rendrait cette TVA la déduirait deux fois ;
- décision de Claude : il rend le prix sans TVA et retire sa base des exportations.

Un bordereau que l'établissement a annulé ne reçoit plus de visa. Une annulation faite par la douane, elle, n'empêche pas de noter un visa manuel reçu sur le formulaire papier, qui « fait foi » (FAQ).

**Phrase à écrire** (`territoires-et-ventes-hors-de-france.md`, « Détaxe ») :
> Un avoir sur un ticket dont un bordereau de détaxe est noté avertit, à son émission, d'annuler ce bordereau dans PABLO, puis d'en émettre un nouveau s'il reste des articles. Le ticket l'indique jusqu'à ce que l'annulation soit notée sur sa fiche (date, auteur, n° du nouveau bordereau s'il y en a un), en ajout seul, par qui note les bordereaux. Un bordereau que l'établissement a annulé ne reçoit plus de visa ; un visa manuel de la douane sur le formulaire papier se note même quand PABLO montre le bordereau annulé par la douane. Après le visa noté, l'avoir rend le prix sans TVA et retire sa base de la ligne des exportations.

**Module.**
- Module 7 : gestes `detaxe.bordereau` et `detaxe.visa`, plus un geste `detaxe.annulation`.
- Module 6 (L23) : l'avertissement à l'émission de l'avoir.
- `cahier/2` : une annulation en ajout seul, liée à `bordereaux_detaxe` par une clé composée.
- `cahier/4` : la règle R2 complétée (4.5).

## 2. Les trois décisions contredites

### 2.1 Q187 : saisir à la main la TVA d'un achat

**Origine.**
- Q187, 12/10/2026 (TVA11) : « saisie de la TVA à la main, avec une autorisation dédiée (d'office pour le propriétaire et les responsables), un motif obligatoire et une trace au journal d'audit ».
- La question visait les « achats que le logiciel ne sait pas calculer seul ».
- Le plan d'octobre (`notes/tva/plan-execution.md:122`) en fait l'autorisation `facture_achat.saisie_manuelle_tva` : précochée pour personne d'autre, jamais à un expert-comptable, inscrite au journal d'audit.

**Règle opposée.**
- Rappel de `CLAUDE.md` : « un achat garde les montants qu'écrit la facture du fournisseur, seule TVA déductible ».
- `prix-et-tva.md:163-169` vient de la décision du 02-03/11/2026 (T1, V223).

**Contradiction réelle ? Non.**
- La TVA que la facture écrit se recopie déjà à la main : PILIQI propose ses montants, la personne les remplace par ceux de la facture (`prix-et-tva.md:164`), au-delà des tolérances avec une confirmation au journal d'audit (`:167`). Pour cette TVA, Q187 est remplacée par T1, plus récente.
- Q187 garde son domaine : la TVA que la facture n'écrit pas, c'est-à-dire la TVA autoliquidée (G6). PILIQI la calcule seul, sauf dans les cas qu'il ne sait pas calculer, par exemple un service d'un prestataire non établi soumis à une règle de lieu particulière.
- V223 (« ne déduire que la TVA payée écrite sur les factures ») ne s'y oppose pas : une TVA autoliquidée est due et déductible à la fois, elle ne fait déduire aucune TVA payée en trop.

**Phrase qui les accorde** (`prix-et-tva.md`, « Achats ») :
> La TVA d'un achat est celle qu'écrit sa pièce (facture ou note d'avoir du fournisseur, déclaration en douane), recopiée avec les tolérances ci-dessus. Une TVA autoliquidée, que la pièce n'écrit pas, PILIQI la calcule ; dans un cas qu'il ne sait pas calculer, elle se saisit à la main avec l'autorisation « Achats : saisir la TVA à la main », qu'ont le propriétaire et les responsables de l'établissement, précochée pour personne d'autre et jamais donnée à un compte d'un cabinet ni à l'expert-comptable déclaré, avec un motif obligatoire et une inscription au journal d'audit.

**Retouche du rappel de `CLAUDE.md`** : « un achat garde les montants qu'écrit la facture du fournisseur, seule TVA facturée déductible ; la TVA autoliquidée se calcule et se déduit selon la loi (`prix-et-tva.md`) ».

### 2.2 Q191 : un fournisseur de l'Union a facturé la TVA de son pays

**Origine.** Q191, 12/10/2026 (TVA15), avec les précisions du plan (`notes/tva/plan-execution.md:126`) :
- la facture se valide ;
- la TVA étrangère est notée à part, « à faire rectifier ou rembourser », ni déductible ni dans le coût ;
- la TVA française de l'acquisition est calculée quand même ;
- la facture entre dans une liste « TVA étrangère à régulariser », dont elle sort quand la régularisation est notée.

**Règle opposée.** Le même rappel de `CLAUDE.md`.

**Contradiction réelle ? Non.**
- La TVA étrangère est écrite sur la facture, mais ce n'est pas une TVA française : elle ne se déduit pas sur une déclaration française.
- Facturée à tort, elle se réclame au fournisseur. Le client à qui une TVA a été facturée à tort ne peut pas la déduire (BOI-TVA-DECLA-30-20-20-30 § 370, lu, pour la TVA française ; CJCE, 15/03/2007, Reemtsma, C-35/05, non relu, pour la TVA d'un autre État).
- La TVA française de l'acquisition est due quoi qu'ait fait le fournisseur. Elle est autoliquidée, due et déductible, donc sans effet sur la TVA payée.
- Q191 respecte donc V223. Elle dépend seulement de la règle de l'acquisition intracommunautaire (G6, 1.6), sans laquelle « la TVA française est calculée » n'a pas de place.

**Phrase qui les accorde** (`prix-et-tva.md`, « Achats », après la phrase de 2.1) :
> Une facture d'un fournisseur de l'Union qui porte la TVA de son pays se valide : cette TVA, recopiée de la facture, n'est ni déductible ni dans le coût du stock, et la facture entre dans la liste « TVA étrangère à régulariser », dont elle sort quand la régularisation est notée (facture rectificative reçue, remboursement obtenu, ou autre avec un motif) ; la TVA française de l'acquisition est due et déductible comme pour toute acquisition intracommunautaire.

### 2.3 Q202 : charges d'un établissement fermé ; société suspendue ou résiliée

**Origine.** Q202, 12/10/2026 (`notes/tva/plan-execution-decisions.md:6`). Question : « Un magasin fermé ou cédé peut-il encore enregistrer ses charges ? » Réponse « Oui, charges seulement », dont le texte dit :
- « Un magasin fermé par la société enregistre et valide encore ses charges, salaires et parts de charges communes ; aucune vente » ;
- « jamais dans un magasin suspendu par l'éditeur ni dans une société suspendue, résiliée ou révoquée ».

**Règles qui disent autre chose.**
- `societe-et-etablissements.md:18` : un établissement fermé ou suspendu est en lecture seule.
- `societe-et-etablissements.md:19` : « Clôtures, statuts, déclarations et preuves d'exonération … continuent jusqu'au bout : ces obligations survivent à la suspension, à la fermeture et à la résiliation ».
  - Son origine chez l'éditeur est Q22 (09/10/2026) : « Que peut faire un **magasin** suspendu ou fermé ? … Les clôtures et les déclarations continuent jusqu'au bout ».
  - Q22 parle d'un établissement, pas d'une société, et ne dit rien de la résiliation.
  - À cette date, PILIQI n'avait ni charges ni CA3 (lot CHARGES du 14/11). Les « déclarations » d'un magasin étaient son e-reporting et ses clôtures.
  - L'extension à la société et à la résiliation vient des inscriptions de Claude. Le commit `b6f63aaf` du 11/10 écrit « Société ou magasin … résilié » sous S8 et V1-5, qui portent sur la fermeture d'un magasin. Le lot ER-PRO (`175df0fd`, 13/11) ajoute « ces obligations survivent … à la résiliation ».
  - Q309 (01/11) ne confirme que les preuves d'exonération, dans un magasin fermé, cédé ou suspendu.
- `charges-et-tva.md:40` : « Une société révoquée ou close ne fait plus que les consulter ; une société suspendue ou résiliée les dépose et les fait valider encore ». Décision de Claude D76, lot CHARGES du 14/11/2026, commit `68531b28`, prise sans l'éditeur.

**Première moitié (établissement fermé) : pas de contradiction.**
- Les charges sont des données de la société, de « Toute la société » ou d'un établissement (`charges-et-tva.md`, « Données et droits »). Elles se déposent et se valident dans l'espace de la société, pas dans le panneau de l'établissement, que la lecture seule de `:18` vise.
- En droit, une dépense qui découle encore de l'activité arrêtée garde son droit à déduction : loyer jusqu'à la fin du bail, ou pièce datée d'avant la fermeture (CJCE, 03/03/2005, Fini H, C-32/03, point retenu non relu).
- Phrase qui les accorde, à ajouter à `charges-et-tva.md` (« Données et droits ») :
  > Une charge peut désigner un établissement fermé ou cédé pour ce qui se rapporte encore à lui (pièce d'avant sa fermeture ou sa cession, ou dépense qui en découle encore, comme le loyer jusqu'à la fin du bail) : elle se dépose et se valide dans l'espace de la société, l'établissement restant en lecture seule.

**Seconde moitié (société suspendue ou résiliée, établissement suspendu par l'éditeur) : contradiction réelle**, entre Q202 (l'éditeur, 12/10) et `charges-et-tva.md:40` (Claude, D76, 14/11).

**Nature : un choix de produit.**
- Aucune loi n'oblige PILIQI à préparer encore la CA3 d'une société suspendue ou résiliée. La société doit toujours sa déclaration, mais elle peut la faire hors de PILIQI.
- Les clôtures de caisse et l'e-reporting de ses établissements, eux, continuent (Q22, `:19`).
- La seule borne de droit écarte une combinaison : une CA3 que PILIQI prépare doit comprendre la TVA déductible des charges de sa période (CGI art. 271, non relu). PILIQI ne peut donc pas préparer la CA3 d'une période et refuser les charges de cette même période.
- Seules deux combinaisons tiennent :
  - a) CA3 et charges s'arrêtent ensemble à la suspension ou à la résiliation ; c'est ce que dit Q202 ;
  - b) CA3 et charges continuent ensemble ; c'est ce que dit D76.

**En attendant la réponse de l'éditeur** (question en 3.2) :
- La décision de l'éditeur prime sur celle de Claude : Q202 s'applique, donc la combinaison a).
- `charges-et-tva.md:40` est à réécrire avec elle, et `:96` (crédit de départ) suit la même règle :
  > Une société suspendue, résiliée, révoquée ou close ne fait plus que consulter ses charges et ses déclarations de TVA ; PILIQI ne prépare plus sa CA3, et une phrase lui dit de déclarer elle-même.
- `societe-et-etablissements.md:19` est à préciser : les « déclarations » qui survivent sont l'e-reporting et les clôtures des établissements, pas la CA3 de la société.
- Une société révoquée ne fait que consulter dans les deux combinaisons.

**Entrée pour l'onglet « À faire vérifier par un professionnel ».** Il n'y en a pas : le point est un choix de produit. La seule borne de droit (une CA3 préparée comprend les charges de sa période) n'appelle pas de vérification.


## 3. Questions de produit pour l'éditeur, prêtes à poser

### 3.1 Paiement en ligne (étape 11) : trois questions à trancher avant le code

Contexte : le 02/11, vous avez choisi le paiement en ligne à distance (carte bancaire avec Apple Pay et Google Pay, banque, PayPal ; l'argent va directement à l'établissement). Vous aviez dit que les règles vous seraient soumises au moment de construire. Les règles du projet demandent maintenant de les trancher avant, dans la maquette.

**Question A : qui enregistre le paiement reçu en ligne dans PILIQI ?**
- a) PILIQI l'enregistre tout seul, dès que le prestataire de paiement le confirme, au nom de l'établissement, sans vendeur. Le client voit sa facture payée aussitôt ; la clôture du jour le montre en mode « Paiement en ligne ».
- b) Il attend qu'une personne de l'établissement le confirme d'un clic. C'est plus lent pour le client, mais chaque paiement a une personne qui l'a vu.
- Ma proposition : a.

**Question B : le client accepte un devis et veut payer tout de suite. Que se passe-t-il ?**
- a) PILIQI transforme aussitôt le devis accepté en facture, au nom de l'établissement, et le client la paie en entier. C'est le plus simple pour le client ; la facture part sans qu'une personne l'ait relue.
- b) Le client paie seulement un acompte. PILIQI émet une facture d'acompte, et l'établissement fait la facture finale plus tard, comme aujourd'hui. L'établissement garde la main ; le client paie en deux fois.
- c) Le client accepte ; l'établissement transforme le devis en facture lui-même, et le client reçoit ensuite un lien pour la payer. Rien ne part sans l'établissement ; le client attend.
- Ma proposition : a, avec l'option b quand le devis prévoit un acompte.

**Question C : qui paie les frais du prestataire de paiement ?**
- a) L'établissement, sur son propre compte chez le prestataire. PILIQI ne prend rien sur les paiements.
- b) Le paiement en ligne devient une option payante de l'abonnement (étape 12), sans rien prendre sur chaque paiement.
- Ma proposition : a.
- Une commission de PILIQI prélevée sur chaque paiement n'est pas proposée. Elle ferait passer de l'argent par l'éditeur, contre votre décision du 02/11 (« jamais à vous »), et pourrait exiger un statut de prestataire de paiement.

Ce qui ne change pas, quelle que soit la réponse :
- rien n'est jamais remboursé : une facture payée en ligne puis corrigée donne un crédit d'avoir ;
- une contestation du paiement par la banque du client s'enregistre comme une contre-passation, et la facture redevient due.

### 3.2 Société suspendue ou résiliée : PILIQI continue-t-il à préparer sa déclaration de TVA et à recevoir ses charges ?

Contexte.
- Le 09/10, vous avez décidé qu'un **établissement** suspendu ou fermé passe en lecture seule, ses clôtures et ses déclarations continuant jusqu'au bout.
- Le 12/10, vous avez dit qu'une **société** suspendue, résiliée ou révoquée n'enregistre plus ses charges.
- Le 14/11, j'ai écrit le contraire pour la société suspendue ou résiliée (ses charges continuent), sans vous le demander. C'est à vous de trancher.
- Une seule chose est imposée par le droit : si PILIQI prépare la déclaration de TVA d'un mois, il doit y mettre les charges de ce mois. Sinon, la société paierait une TVA qu'elle ne doit pas.

Réponses possibles :
- a) Non. À la suspension ou à la résiliation, PILIQI arrête la déclaration de TVA de la société, et ses charges ne se déposent plus.
  - La société déclare alors sa TVA elle-même, hors de PILIQI.
  - Les clôtures de caisse et l'e-reporting de ses établissements continuent, comme vous l'avez décidé.
  - Si la suspension est levée, PILIQI reprend au mois en cours.
  - C'est votre décision du 12/10, appliquée en attendant votre réponse.
- b) Oui. PILIQI continue la déclaration de TVA, et la société dépose encore ses charges jusqu'au bout.
  - La société garde une déclaration juste.
  - PILIQI continue à travailler pour un client suspendu ou résilié.
- Ma proposition : a, qui suit vos deux décisions.

## 4. Entrées proposées pour l'onglet « À faire vérifier par un professionnel »

Décisions de droit de Claude prises dans ce rapport, au format de `cahier/4` (question, décision, sources). Les sources sont celles des sections 1 et 2.
1. **Ticket transformé en facture (G1).**
   - La facture est datée du jour de la transformation, avec la date du ticket comme date de l'opération (confirme T49, `documents-de-vente.md:24`).
   - Elle se fait aussi pour un client professionnel.
   - Sources : CGI ann. II art. 242 nonies A, I-6° et I-10° ; CGI art. 289, I-1-a.
   - Question au professionnel : faut-il une mention qui rattache la facture au ticket annulé ?
2. **Livraison intracommunautaire (G4).**
   - Il faut deux éléments de deux parties indépendantes l'une de l'autre, de la société et du client, et la déclaration du client quand il transporte.
   - PILIQI ne contrôle que la différence des « Établie par ».
   - Sources : règl. 282/2011 art. 45 bis ; BOI-TVA-CHAMP-30-20-10 § 50 et § 90.
3. **Acquisition, importation et change (G6).**
   - Exigibilité de l'acquisition : le 15 du mois suivant, ou la date de la facture.
   - TVA d'importation recopiée de la déclaration en douane.
   - Taux de change : BCE au jour d'exigibilité, ou taux de la douane.
   - Sources : CGI art. 266, 1 bis, 269, 1695, II, 292 ; code des douanes de l'Union, art. 53.
4. **Avoir sur une charge (G9).**
   - Réduction de la déduction au mois de TVA de la note, ou au mois en cours si celui-ci est déjà déclaré.
   - Note « nette de taxe » sans TVA.
   - Sources : BOI-TVA-DECLA-30-20-20-20 § 260 et § 270.
5. **Avoir après le visa de détaxe (G10).**
   - L'avoir rend le prix sans TVA et retire sa base des exportations.
   - Sources : CIBS L. 213-12, 2° et L. 213-15 ; FAQ PABLO-I.
6. **TVA étrangère facturée à tort (Q191).**
   - Elle n'est ni déductible ni dans le coût ; la TVA française de l'acquisition est due et déductible.
   - Sources : BOI-TVA-DECLA-30-20-20-30 § 370 ; CJCE, Reemtsma, C-35/05.

## 5. Autres constats

1. **Corrections de la maquette à faire dans son prochain envoi.**
   - Retirer `CRT-PSN` (G3).
   - Ajouter le contrôle des dates du devis dans `validerLaVente` (G8).
2. **Catégorie O ou E pour une prestation à un professionnel établi hors de l'Union.**
   - Le 12/11/2026, l'éditeur a choisi E (Q427 : « la catégorie E est gardée »).
   - Le lendemain, `facture-electronique.md:45` a écrit O (VATEX-EU-O, règle G2.33), dans le lot ER-PRO (commit `175df0fd`, décisions de Claude).
   - En droit, O (opération hors du champ de la TVA française) décrit mieux une prestation dont le lieu est hors de France qu'E (exonération). Mais la règle remplace une décision de l'éditeur sans le lui dire.
   - À trancher par le coordinateur. Soit la règle revient à E. Soit l'onglet « À faire vérifier » consigne que O remplace Q427 pour une raison de norme, l'éditeur est prévenu, et l'essai au bac à sable de SUPER PDP le confirme.
3. **`tva-exigible-et-regimes.md:28` et `:69`** sont à mettre à jour avec G6 (autoliquidation des achats de marchandises ; « PILIQI ne voit pas les acquisitions taxables qui n'entrent pas par ses achats »).
4. **`PLAN-BASE`, module 9, et `cahier/5`, L41**, n'ont ni `b2bint_invoices` ni la conversion en Factur-X par SUPER PDP (G7). Le module 7 doit ajouter les gestes `preuve.annuler` et `detaxe.annulation` (G4, G10).
5. **Tests du code existant** qui nomment un produit « Carte cadeau » : le nom est à changer dans le lot qui les reprend (G3). Ce n'est pas un test affaibli, seulement une donnée de départ renommée.

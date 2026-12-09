# Consigne : textes des règles G1 à G10, des trois contradictions et des réponses de l'éditeur du 09/12

## But

Ces décisions ne sont encore écrites dans aucune règle. Tu prépares le texte exact de chaque règle à écrire. Le coordinateur les relit, puis les écrit lui-même dans `.claude/rules/`. Toi, tu n'écris jamais dans `.claude/`, ni dans `CLAUDE.md`, ni dans aucun fichier du dépôt ou de la maquette. Tu ne fais aucun commit. Tu écris seulement dans `/tmp/claude-0/s/776445562285/scratchpad/regles-g/`.

## Ce que tu lis d'abord

1. `/home/user/piliqiediteur/CLAUDE.md`, puis, en entier :
   - `documents-de-vente.md` ;
   - `prix-et-tva.md` ;
   - `territoires-et-ventes-hors-de-france.md` ;
   - `paiements-et-avoirs.md` ;
   - `achats-et-stock.md` ;
   - `charges-et-tva.md` ;
   - `tva-exigible-et-regimes.md` ;
   - `caisse-et-clotures.md` ;
   - `facture-electronique.md` ;
   - `societe-et-etablissements.md` ;
   - `comptabilite.md`.

   Tous sont dans `/home/user/piliqiediteur/.claude/rules/`.
2. `/tmp/claude-0/s/776445562285/scratchpad/notes/notes/nouveau-piliqi/audit-decisions-suite-rapport.md`, en entier : points G1 à G10, contradictions Q187, Q191 et Q202, questions, entrées pour « À faire vérifier ».
3. `/tmp/claude-0/s/776445562285/scratchpad/notes/notes/decisions/reponses-09-12-paiement-en-ligne-et-suspension.md` : les réponses de l'éditeur. Elles tranchent les questions 3.1 et 3.2 du rapport :
   - le paiement en ligne est enregistré par PILIQI seul ;
   - pour un devis, l'établissement fait d'abord la facture, puis le client reçoit le lien ;
   - les frais du prestataire sont payés par l'établissement ;
   - pour une société suspendue ou résiliée, la CA3 et les charges s'arrêtent ensemble, ce qui oblige à réécrire `charges-et-tva.md:40`.
4. `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/cahier/4-a-faire-verifier-par-un-professionnel.md`.

## Le droit

Le rapport marque certaines sources « non relu ». Relis chacune en ligne avant d'écrire la règle qui s'appuie sur elle :
- Légifrance : CGI jusqu'au 31/12/2026, CIBS à partir du 01/01/2027, Code des douanes, Code de commerce ;
- BOFiP ;
- impots.gouv.fr ;
- douane.gouv.fr.

Donne l'article exact en vigueur à la date d'application. Quand une règle change au 01/01/2027 (CGI vers CIBS) ou à une autre date déjà publiée, la règle s'applique d'elle-même à cette date (CLAUDE.md, point 9 du protocole).

Ce que tu n'as pas pu relire reste marqué « à vérifier ». Tu ne le devines jamais.

## Ce que tu écris

### `textes.md`

Une partie par point : G1 à G10, puis Q187, Q191, Q202, puis les réponses du 09/12. Chaque partie donne :
1. Le fichier de règles où écrire, et l'endroit exact : après quelle puce, avec la ligne et le début de cette puce, ou bien la puce existante à réécrire, citée mot pour mot.
2. Le texte exact de la règle, à la manière des règles du fichier :
   - court et clair, la décision seule ;
   - sans discussion ;
   - « (décision du JJ/MM/AAAA) » quand la décision est de l'éditeur. Pour G1 à G10, ce sont des décisions de Claude écrites sur le droit : marque-les comme les autres décisions de Claude du même fichier.
3. Les sources du droit relues, avec la date de lecture.
4. Les règles existantes qu'elle touche. Si une règle existante la contredit, cite-la mot pour mot, propose sa nouvelle rédaction, et dis si la contradiction est une question de droit (tranchée par Claude, à noter dans cahier/4) ou un choix de produit (à soumettre à l'éditeur, sans le trancher).
5. Le rappel de `CLAUDE.md` à retoucher, s'il y en a un (par exemple pour Q187 et Q191).

Chaque fichier de règles doit rester sous 40 000 caractères (`wc -m`). Donne la taille de chaque fichier après tes ajouts. S'il dépasse, propose où le partager.

### `cahier4.md`

Les entrées à ajouter à « À faire vérifier par un professionnel » (cahier/4), dans son format : section 4 du rapport, plus ce que tu ajoutes.

### `corrections.md`

La liste des corrections de la maquette et du cahier qui suivent ces règles. Pour chacune : le fichier, la ligne et ce qui change. Elle part du rapport :
- retirer `CRT-PSN` ;
- le contrôle des dates du devis ;
- `b2bint_invoices` au module 9 et en L41 ;
- `preuve.annuler` et `detaxe.annulation` au module 7 ;
- `tva-exigible-et-regimes.md:28` et `:69` ;
- la catégorie O ;
- la carte cadeau de `app-etab.js:25` ;
- le contrôle de saisie de G8 dans `app-vente.js:86`.

Ne corrige rien : liste seulement.

### `rapport.md`

Au plus 40 lignes :
- ce que tu as fait ;
- les points « à vérifier » ;
- les contradictions qui demandent l'éditeur, en questions prêtes à poser, chacune avec ta proposition.

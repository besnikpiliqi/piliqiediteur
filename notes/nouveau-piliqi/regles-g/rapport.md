# Rapport : règles G1 à G10, Q187, Q191, Q202 et réponses du 09/12/2026

## Ce que j'ai fait
- Lu `CLAUDE.md`, les onze fichiers de règles, le rapport du 08/12, les réponses du 09/12 et `cahier/4`. Rien écrit hors de `regles-g/`, aucun commit.
- Relu le droit : le CIBS dans l'annexe de l'ordonnance n° 2026-671 (numérotation finale au 01/01/2027 ; L. 233-3 et L. 216-40 des règles confirmés), le BOFiP (dont BOI-TVA-CHAMP-30-20-10, BOI-TVA-DECLA-20-30-50-10, BOI-TVA-BASE-20-30, BOI-RES-TVA-000253), la directive 2006/112. Légifrance a refusé toute lecture automatique (403), douane.gouv.fr était en maintenance, EUR-Lex n'a rien rendu.
- `textes.md` : 36 blocs dans 11 fichiers, chacun cité mot pour mot et appliqué à une copie (`simulation/`, `diff.txt`) ; tailles après ajouts toutes sous 40 000 (`prix-et-tva.md` le plus haut : 37 602 octets, 36 267 caractères).
- `cahier4.md` : R10 à R18 au format de R1, l'état de R2 et les lignes du tableau. `corrections.md` : les huit points de départ, puis les autres point par point, relus sur la copie du jour (commit `9151436b`).
- Écarts au rapport : G2 suit le 09/12 (le lien ne paie qu'une facture) ; G1 n'a pas besoin d'exception d'encaissement (le crédit s'annule le même jour) mais met l'avoir et la facture dans la même période de TVA ; le sens « in » de G7 se limite à ce que dit le BOFiP (acquisitions, services) ; la CA3 s'arrête avec les charges (`charges-et-tva.md:40`, `:96`, `societe-et-etablissements.md:19`).
- Marques : G1 à G10 portent « (décision de Claude) » comme le veut la consigne ; G2, G3 et G8 ne font que reprendre un choix de l'éditeur (V219, Q185, V77) : leur date serait plus juste, au choix du coordinateur.

## À vérifier
- CGI art. 289, 262, 262 ter, 256 ter, 266, 269, 271, 286, 1695 et 292 : lus à travers le BOFiP ou le rapport, jamais mot pour mot (Légifrance).
- Code monétaire et financier, art. L. 314-1 et L. 521-1 (paiement en ligne).
- L'arrêté prévu par CIBS L. 213-77 (taux de change dès 2027) ; l'article du CIBS qui fixe l'exigibilité à l'importation ; le décret des catégories de L. 216-47.
- PCG art. 213-31 (le BOFiP cite 321-20) ; CJCE Reemtsma (C-35/05) et Fini H (C-32/03).
- La circulaire détaxe de la douane du 24/04/2026 ; le délai de la déclaration écrite du client (règl. 282/2011, art. 45 bis) ; la version en vigueur du BOI sur les bons (256 ter) ; le moment de l'encaissement d'un paiement par carte en ligne.

## Questions à l'éditeur (chacune avec ma proposition)
1. Un client veut une facture pour un ticket dont le bordereau de détaxe est déjà noté : PILIQI refuse-t-il la transformation ?
   Proposition : oui, l'avoir d'annulation défairait la détaxe ; l'établissement remet un duplicata du ticket.
2. Prestation à un professionnel établi hors de l'Union : catégorie E (votre choix du 12/11, Q427) ou O (écrite le 13/11 dans `facture-electronique.md:45`) ?
   Proposition : O, qui dit « hors du champ de la TVA française » et que la norme exige (règle G2.33), confirmée au bac à sable de SUPER PDP.
3. Un client paie en ligne une facture que l'établissement vient d'encaisser au comptoir : que devient la somme en trop ?
   Proposition : l'établissement la rend par son prestataire, notée sur la facture, seule exception à « rien n'est remboursé ».
4. Après la levée d'une suspension, PILIQI reprend au mois en cours sans connaître le crédit des déclarations faites hors de PILIQI : comment repart la chaîne du crédit ?
   Proposition : la société indique, comme un crédit de départ, la ligne 27 de sa dernière CA3 déposée hors de PILIQI.
5. Les liens de paiement d'une société suspendue ou résiliée, ou d'un établissement fermé, restent-ils valables ?
   Proposition : ils cessent à la suspension, à la résiliation ou à la fermeture ; un paiement déjà confirmé par le prestataire s'enregistre quand même.
6. Un établissement suspendu par l'éditeur, dans une société active : Q202 refuse ses charges, mais la CA3 de la société doit les compter.
   Proposition : ses charges se déposent et se valident encore dans l'espace de la société.
7. Achat dans l'Union ou importation d'une société au forfait agricole ou en activité exonérée : refus, comme en franchise, ou TVA ni calculée ni déclarée, avec une phrase grise ?
   Proposition : la phrase grise, comme pour ses charges (votre décision du 08/12) ; c'est ce que `textes.md` écrit en attendant.
8. Une CA3 préparée avant la suspension de la société et pas encore télétransmise part-elle encore de PILIQI ? (`textes.md` écrit « même pour une période antérieure » : elle ne part plus.)
   Proposition : une CA3 déjà préparée, aux montants figés, avant la suspension va jusqu'à sa télétransmission ; aucune autre.

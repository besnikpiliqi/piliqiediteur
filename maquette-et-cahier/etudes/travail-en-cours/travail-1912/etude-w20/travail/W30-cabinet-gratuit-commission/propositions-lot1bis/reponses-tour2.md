# W30 · lot 1 bis · réponses à la vérification du tour 2

Réponse à chacun des huit défauts de `verification-tour2.md`. Les fichiers changés ont d'abord été copiés dans `avant-correction-tour2/` (`proposition.json`, `proposition.md`, `questions-lot1bis.md`, `questions-lot1-mises-a-jour.md`, `recherche-droit.md`, `releve-lignes.md`, `releve-lignes.tsv`, `releve-complement.tsv`, `calculs.py`, `calculs.txt`, `outils/`, `sortie/`, `sortie-avec-lot2/`). Les scripts de ce tour sont dans `travail/tour2/` ; la proposition se refait par `outils/fabriquer_proposition.py`.

Sept défauts sont corrigés comme demandé. Le défaut 7 l'est aussi, mais avec d'autres mots que ceux proposés : la raison est donnée plus bas, avec sa preuve.

## Défaut 1 (bloquant) · Lignes : écart au prix unitaire

**Corrigé.**

- **Le fait est établi et chiffré** (`calculs.py`, `calculs.txt`, section « Écart d'une ligne à quantité x prix unitaire ») :
  - borne prouvée : ligne(k) − retenue(k) ÷ (1 + t) = δ × retenue(k) ÷ R + e(k) − e(k−1), avec |δ| ≤ 0,5 centime et e dans ]−0,5 ; 0,5] centime ; l'écart est donc d'au plus 1,5 centime sur une facture, et d'au plus 2 centimes sur un avoir, où le HT vient de deux arrondis du cumul ;
  - essais : au prix de 0,22 €, au plus 0,67 c à 20 % et 0,72 c à 8,5 % ; un prix de 0,01 € à 0,99 €, au plus 0,9954 c ; 300 000 mois à deux prix mêlés, au plus 1,2810 c ; le cas de la vérification (0,05 €, 0,22 €, 0,05 € à 9 %) redonne 1,1835 c ; 1 077 757 avoirs de plusieurs lignes, au plus 1,7273 c. La borne n'est jamais dépassée.
- **Les sources, relues :**
  - R120 : l'annexe A V1.4 de XP Z12-012 la cite pour BT-131 dans sa seule colonne « CIUS », au flux 2 (EXT-CTC-FR, ligne 476 ; EN16931 FR, ligne 279) et au flux 1 (ligne 115). Ses colonnes de règles de la même ligne ne la citent pas : BR-FR-DEC-01, BR-FR-MV-10 et BR-24. La feuille « A LIRE » ne dit pas quelle force a cette colonne. La vérification la disait « informative » : le mot n'a pas été repris, faute de texte qui le dise.
  - Peppol (`sources/peppol/PEPPOL-EN16931-UBL.sch`, schematron 3.1.0 de novembre 2026) : R120 est bloquante (`flag="fatal"`), avec une tolérance de 0,02 €, bornes comprises (`u:slack`). L'écart, au plus 1,5 centime sur une facture et 2 sur un avoir, la tient toujours.
  - Aucun schematron de la FNFE ne lie BT-131 à BT-129 × BT-146.
  - Motifs : CALCUL_ERR (« pour les lignes, ou arrondi non accepté ») vaut pour un rejet à l'émission ou en réception, un refus et un litige. PU_ERR ne vaut que pour un litige ou une approbation partielle (annexe A V1.4, « Tableau des motifs de STATUTS » ; annexe 7, l. 324 et 335). Le refus ne sert pas à un désaccord sur le contenu (XP Z12-014, § 2.5).
- **W30-3** (`lois-a-relire-suite.md` l. 18). Avant le code, établir ce qu'acceptent :
  - le portail public au flux 1 ;
  - SUPER PDP ;
  - la plateforme de réception de la société, SUPER PDP ou une autre (rejet 213) ;
  - et si l'acheteur peut refuser la facture (statut 210, CALCUL_ERR).

  W30-3 couvre le montant d'une ligne face à quantité × prix unitaire et ce que vaut R120 (colonne CIUS de l'annexe A, bloquante chez Peppol avec 0,02 €).
- **Ligne 24** : un seul court renvoi, « le montant d'une ligne pouvant s'écarter d'au plus 1,5 centime de quantité × prix unitaire (W30-3) ». Pour le placer, la ligne perd :
  - le § 330 (défaut 5) ;
  - le détail des tables du flux 1, gardé dans W30-3 ;
  - la phrase sur la hausse ou la baisse légale du taux, déjà dite à la l. 22 ;
  - un second rappel du montant payé égal au TTC.

  Le fichier passe de 39 793 (tour 1) à 39 727 caractères.
- **QW30-6 bis** se scinde en deux parties, « 1. La TVA du total » et « 2. Le montant de chaque ligne, partout, même à 20 % » :
  - « tout tombe toujours juste » ne se dit plus que de la TVA du total, avec 0,22 € et au taux d'aujourd'hui ;
  - l'écart des lignes est décrit avec l'exemple 0,19 € pour 1 × 0,183333 € ;
  - arrondir chaque ligne est écarté (100 × 0,18 € = 18,00 € pour 18,33 €).
- **Option d** : le prix unitaire de chaque ligne prend son montant.
  - Vérifié pour des prix de 0,01 € à 0,99 €, 1 à 300 paiements, six taux : R120 est exacte, la somme des lignes reste le HT, aucun prix n'est négatif, il y a au plus deux prix unitaires dans un mois à un seul prix, et chacun est à moins d'un centime du prix exact.
  - Reste non vérifié et dit comme tel : deux prix unitaires HT pour un même service face à l'article 242 nonies A, I, 8° et au BOFiP, § 210 et 220.
  - PU_ERR ne permet ni rejet ni refus.
  - Une ligne par paiement reste. À un prix d'un ou deux centimes, possible seulement par un forfait propre, une ligne peut valoir 0,00 €, comme avec l'option a (dit dans l'option).
- **`recherche-droit.md`** :
  - « Aucune règle … ne lie BT-131 à BT-129 × BT-146 » est remplacé par ces faits (section « BT-131 = BT-129 × BT-146 ? » et nouveau « Complément du tour 2 ») ;
  - le seuil « sous 0,87 centime » est remplacé par les chiffres ci-dessus.

## Défaut 2 (bloquant) · Avoirs : TVA hors BR-CO-17 strict

**Corrigé.**

- **Chiffré** (`calculs.txt`, « Avoirs tirés du cumul face à BR-CO-17 strict »). Avoirs d'une commission chacun :

  | Taux | Avoirs qui s'écartent de BR-CO-17 strict |
  |---|---|
  | 20 % | 33,3 % |
  | 8,5 % | 27,7 % |
  | 21 % | 18,2 % |
  | 9 % | 18,3 % |
  | sans TVA et 10 % | 0 |

  Aucun n'est hors de la tolérance BR-FREXT-S-09, contrôlée comme l'écrit le schematron de la FNFE : |BT-117 − arrondi(BT-116 × taux)| ≤ 0,01 × lignes.
- **Exemple** : 0,18 € + 0,04 €, puis 0,19 € + 0,03 €. Des avoirs stricts un à un rendraient 0,08 € de TVA pour 0,07 € facturés : la règle stricte avoir par avoir et une facture rendue exactement ne peuvent pas aller ensemble. Aucun autre calcul ne tient les deux à la fois : d'où le contrôle d'avant le code, et, si un avoir est refusé, l'option d nouvelle de QW30-7 bis (lignes au prix unitaire égal à leur montant ; un avoir dont la TVA serait refusée n'est pas émis et suit l'option c ; des avoirs stricts écartés, car ils rendraient plus de TVA que la facture n'en porte).
- **W30-3** : le même contrôle vaut pour la TVA d'un avoir tirée du cumul, à tout taux. En cas de refus, l'avoir suit la réponse de l'éditeur à QW30-7 bis, dont la nouvelle option d dit ce cas.
- **QW30-7 bis** : nouveau paragraphe « La TVA de chaque avoir et la règle stricte », avec l'exemple, les parts, l'incompatibilité et l'écart des lignes d'un avoir (au plus 2 centimes).
- **Ligne 30** : renvoi de quelques mots seulement, « la TVA et les lignes de l'avoir se contrôlent avant le code (W30-3) ».
- **Ligne 37 (tests)** : la TVA de chaque avoir à un centime au plus par ligne de son HT × taux ; la ligne d'un avoir à au plus 2 centimes de quantité × prix unitaire.

## Défaut 3 (bloquant) · `comptabilite-cloture-banque-et-tresorerie.md` l. 40 et l. 37

**Corrigé.** Deux entrées nouvelles (52 au lieu de 50). Le fichier passe de 24 995 à 25 359 caractères et garde ses 61 lignes.

- **L. 40** :
  - hors « Mettre en attente », les parts d'un versement de Stripe qui attendent leur pièce entrent en `4711` à l'affectation, avec leur motif ;
  - frais du prestataire et commission de PILIQI en sortent par le paiement de leur facture ;
  - la commission que l'éditeur rembourse en sort par son avoir de PILIQI ;
  - la clôture reste refusée tant que `4711` n'est pas soldé, « parts qui attendent leur facture ou leur avoir comprises » ;
  - marque : « commission remboursée : QW30-7 bis ».
- **L. 37** : la part d'un versement qui rend une commission y attend son avoir, motif « Commission de PILIQI remboursée, avoir attendu », que solde cet avoir.
- **W30-5** : l'expert-comptable vérifie aussi « son attente en `4711`, qui retient la clôture ».
- **QW30-7 bis**, nouveau paragraphe « Les comptes de la société et sa clôture » :
  - option a : la clôture attend l'avoir des deux opérateurs ;
  - option b : l'avoir arrive dans la nuit ;
  - option c : aucun avoir ne solde `4711`, et qui tient la comptabilité classe la somme à la main.
- **`releve-lignes.md`** : le verdict des l. 37 et 40 devient « à changer » (« Tour 2 »), dans le texte, dans le tableau du complément, dans `releve-complement.tsv` et dans `releve-lignes.tsv`.
- Les autres lignes qui parlent de `4711` (`grep -rn "4711"` sur `sortie/`) ont été relues et aucune ne contredit l'écriture nouvelle :
  - `integrations-et-paiement-en-ligne.md` l. 12 (renvoi) et l. 48, qui met déjà la commission remboursée au crédit de `4711`, motif « Commission de PILIQI remboursée, avoir attendu », jusqu'à son avoir ;
  - `commission-paiement-en-ligne.md` l. 35 et 37 ;
  - `comptabilite-cloture-banque-et-tresorerie.md` l. 47 et 59 ;
  - `comptabilite.md` l. 18 et 68 ;
  - `tableau-de-bord.md` l. 47, dont l'alerte peut compter aussi une commission remboursée restée en attente de son avoir, ce qui est voulu ;
  - W30-5.

## Défaut 4 · Contrôle d'avant le code trop étroit pour la réception

**Corrigé.** W30-3 nomme désormais :

- la plateforme de réception de la société, SUPER PDP ou une autre plateforme agréée après une déconnexion (`facture-electronique.md` l. 26), et son rejet 213 (XP Z12-014, § 2.4) ;
- le refus de l'acheteur, statut 210, motif CALCUL_ERR (§ 2.5) ;
- l'obligation faite à toute plateforme agréée de traiter EXTENDED-CTC-FR (XP Z12-014 : « Socle Minimal que les assujettis et les Plateformes Agréées DOIVENT être en capacité de traiter »).

La l. 24 nomme aussi « la plateforme de réception de la société ». QW30-6 bis la nomme dans « Le risque », et QW30-7 bis pour les avoirs.

## Défaut 5 · § 330 cité au-delà de son texte

**Corrigé.**

- **Ligne 24** : le § 330 n'y est plus cité. La méthode s'y appuie sur BOI-TVA-BASE-10-20-20, § 30 (prix convenu TTC, base égale au prix moins la taxe qu'il contient), et sur la tolérance du profil.
- **W30-3** : « le taux légal appliqué au prix hors taxe (§ 330) s'entendant, selon la lecture de Claude, du prix R ÷ (1 + taux) avant son arrondi, le § 330 ne disant rien de l'arrondi ».
- **QW30-6 bis** : « comme le veut l'administration » s'efface. La TVA y est justifiée par le § 30, et le § 330 est donné comme une lecture de Claude.
- **`recherche-droit.md`** : la puce « Cette TVA est celle que veut l'administration » devient « Cette TVA tient par le prix convenu TTC ». La réponse courte (point 3) et les références suivent.
- **`calculs.py`** : son en-tête et ses messages disent « TVA contenue dans le prix TTC ».
- **`proposition.md`** suit.

## Défaut 6 · BR-CO-16 gardée par le schematron FNFE

**Corrigé.** Relu : `EXTENDED-CTC-FR-UBL.sch` l. 124 et `EXTENDED-CTC-FR-CII.sch` l. 94, `flag="fatal"`. Désormais :

- **W30-3** dit : « BR-CO-16, que l'annexe 7 et l'annexe A ne cochent pas pour ce profil ni pour le flux 1 mais que son schematron FNFE garde, bloquante, tenue (BT-115 = BT-112 − BT-113 = 0) ».
- **QW30-6 bis** le dit de même, en fin de question, et ajoute que l'option a la respecte de toute façon.
- **`recherche-droit.md`** (§ 1, piste BT-114, références) et **`calculs.py`** suivent. Dans `recherche-droit.md`, une précision s'ajoute : BR-CO-16 ne départage pas, car la piste du montant de l'arrondi peut la tenir aussi, mais elle tombe alors sous BR-FR-CO-09.

## Défaut 7 · « Aucun [total sans HT exact] à 20 % » faux avec un forfait propre

**Corrigé sur le fond, avec d'autres mots que ceux proposés.**

Le fait est juste et vérifié. À 20 %, un total sans HT exact vaut 3 modulo 6 centimes. Avec un forfait propre de 0,15 €, 15 × n vaut 3 modulo 6 pour tout n impair : chaque mois d'un nombre impair de paiements est sans HT exact (`calculs.txt` ; `recherche-droit.md`, « Totaux sans HT exact à 20 % : forfait propre »).

La l. 24 dit désormais : « au prix public d'aujourd'hui, aucun à 20 % … ; un forfait propre ou un nouveau taux peut en faire naître à 20 % ».

La correction proposée, « avec 0,22 €, aucun à 20 % », n'est pas reprise mot pour mot, pour une raison de règle et non de goût. Preuve :

- **La décision de l'éditeur.** Le point 10 de la tâche dit que le montant de 0,22 € TTC ne s'écrit que dans `commission-paiement-en-ligne.md`, et que partout ailleurs les règles disent seulement la commission, « de sorte qu'un changement de prix ne touche qu'une ligne ».
- **Ce que la proposition fait déjà.** La l. 22 de ce fichier l'écrit : « ce montant ne s'écrit que dans ce fichier, toute autre règle disant seulement la commission et renvoyant ici ».
- **Ce qu'on vérifie dans `sortie/`.** « 0,22 » ne figure que sur une ligne de toutes les règles appliquées et de `CLAUDE.md` : `commission-paiement-en-ligne.md` l. 22 (`grep -rno "0,22"`). Les seuls autres « 0,20 » sont les « factures en plus, 0,20 € HT chacune » d'`abonnements-formules.md` l. 33, autre prix gardé, et des intérêts de retard de 0,20 % par mois.
- **Ce que la correction proposée changerait.** Écrire « avec 0,22 € » à la l. 24 mettrait le montant sur une seconde ligne. Un changement de prix devrait alors aussi corriger la l. 24, ce que la décision veut éviter.
- **Pourquoi la formule retenue convient.** « Au prix public d'aujourd'hui » dit la même chose sans le montant, et suit d'elle-même un changement de prix.

## Défaut 8 · Documents de travail périmés

**Corrigé.**

- **`releve-lignes.md`** :
  - un paragraphe « État au tour 2 » s'ajoute en tête ;
  - la décision de l'éditeur et celle de Claude y sont mises à jour (0,22 € TTC partout ; QW30-14 devenue QW30-7 bis) ;
  - la phrase « dépend » le dit aussi ;
  - le premier tableau des tailles est dit « avant la proposition » ;
  - le tableau de la fin est refait avec les tailles mesurées après application, sur `sortie/` et `sortie-avec-lot2/`, pour les 17 fichiers (la commission y fait 39 727) ;
  - « Lignes à changer : 51 au lieu de 42 ».
- **`recherche-droit.md`** :
  - un paragraphe « À lire d'abord » s'ajoute en tête ;
  - les titres des sections 1 à 4 et des anciennes références portent « écrit avant « 0,22 € TTC partout » : les compléments priment » ;
  - le § 4 dit que ses montants sont ceux de l'ancien prix ;
  - les lignes du tableau à 24,00 € et 20,00 € sont marquées « ancien prix », avec la valeur à 0,22 € ;
  - la réponse courte est mise à jour : son point 1 suit désormais le calcul de la règle (TVA arrondie, HT = TTC − TVA), et ses points 7 et 8 sont nouveaux ;
  - un « Complément du tour 2 » s'ajoute à la fin.
- **`questions-lot1-mises-a-jour.md`** : la phrase qui renvoie à QW30-6 bis nomme aussi le montant des lignes.

## Contrôle et application refaits

- **`outils/fabriquer_proposition.py`** (dépôt lu : la copie `regles-w30`) : 52 entrées.
- **`outils/controle.py --depot …/regles-w30 proposition.json`** : « AUCUNE ERREUR ».
- **Contrôle du lot 1, laissé tel quel** : 41 erreurs, toutes de ses deux contrôles propres au lot 1. Il y en a 21 « questions doit être une liste de QW30-n », pour les numéros « bis », et 20 « sans sa question dans questions-lot1.md ». La sortie est dans `travail/tour2/controle-lot1-original.txt`.
- **`outils/appliquer.py`** : 52 entrées sur 17 fichiers dans `sortie/`. Chaque fichier garde son nombre de lignes et reste sous 40 000 caractères ; les plus grands des fichiers touchés (`vitesse-et-tables-de-totaux.md`, que le lot 1 bis ne touche pas, reste à 39 817) :

  | Fichier | Caractères |
  |---|---|
  | `commission-paiement-en-ligne.md` | 39 727 |
  | `tables-de-la-base.md` | 38 816 |
  | `administration-de-l-editeur.md` | 38 790 |

- **Avec le lot 2, dans sa proposition du moment** (lue le 24/12 à 13 h 29 UTC ; elle change encore) : 140 entrées sur 38 fichiers dans `sortie-avec-lot2/`, tous sous 40 000 ; le plus grand est `cabinets.md`, à 39 989, que le lot 1 bis ne touche pas.
- **`calculs.py`** : « ERREURS : 0 ».

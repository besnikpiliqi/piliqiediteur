"""Corrige fabriquer_proposition.py pour le tour 2 (défauts 1 à 7 de verification-tour2.md)."""
import sys

p = sys.argv[1]
s = open(p, encoding='utf-8').read()


def un(vieux, neuf):
    global s
    assert s.count(vieux) == 1, (vieux[:90], s.count(vieux))
    s = s.replace(vieux, neuf)


# ------------------------------------------------------------------ C 24 : remplacée en entier
debut = "entree(C, 24,\n"
fin = "entree(C, 25,\n"
i, j = s.index(debut), s.index(fin)
C24 = '''entree(C, 24,
       "Points 2, 3 et 7, refaits par la recherche (recherche-droit.md, compléments « 0,22 € TTC partout » et « Tour 2 ») : la ligne "
       "« Arrondi et trop retenu » perd tout son objet (trop retenu, remboursements partiels, essais, trente jours, virement, clés, "
       "métadonnées, phrase « vous seront rendus ») et se remplace en place par le calcul de la facture. TVA = TVA contenue dans la somme "
       "retenue, HT = somme moins TVA : HT + TVA = retenu, toujours ; c'est le HT exact quand il existe (vérifié de 1 à 100 000 paiements, "
       "calculs.txt). La méthode tient par BOI-TVA-BASE-10-20-20, § 30 (prix convenu TTC, base égale au prix moins la taxe qu'il "
       "contient) ; le § 330 de BOI-TVA-DECLA-30-20-20-10, qui dit d'appliquer le taux légal au prix hors taxe sans rien dire de "
       "l'arrondi, n'est plus cité dans la règle (W30-3 le donne comme lecture de Claude). La TVA s'écarte de moins d'un centime du HT "
       "arrondi × taux et, mentionnée, elle est due (CGI, art. 283, 3). Le montant de l'arrondi (BT-114) de −0,01 € est écarté : en "
       "cadre S2 « déjà payée », le montant payé égale le TTC et le montant à payer est nul (BR-FR-CO-09 de XP Z12-012, annexe A ; "
       "XP Z12-014, cas n° 2), de sorte qu'un TTC d'un centime au-dessus dirait payé ce qui ne l'a pas été ; il laisserait aussi un "
       "centime en 4711 et dans « Encaissée ». Totaux sans HT exact : au prix public d'aujourd'hui, 7,8 % à 8,5 % et aucun à 20 % ; un "
       "forfait propre en fait naître à 20 % (0,15 € ou tout multiple impair de 0,03 €, avec un nombre impair de paiements), d'où « au "
       "prix public d'aujourd'hui » plutôt que « avec 0,22 € », le montant ne s'écrivant qu'à la l. 22 (décision de l'éditeur). Au "
       "flux 2, dans le profil EXTENDED-CTC-FR, BR-CO-17 ne s'applique pas (annexe A) et la TVA suit la tolérance d'un centime par "
       "ligne, qui étend BR-S-9 (BR-FREXT-S-09 ; EXTCTCFR-BR-S-9 de l'annexe 7) ; ce profil sert aussi aux factures qui mêlent lignes "
       "avec et sans TVA (BR-O-11). Le montant de chaque ligne, différence de cumuls, s'écarte de quantité × prix unitaire d'au plus "
       "1,5 centime, même à 20 % (0,19 € pour 1 × 0,183333 €) : borne prouvée et essais dans calculs.txt ; R120, que l'annexe A cite "
       "dans sa seule colonne CIUS, informative, est bloquante chez Peppol avec 0,02 € de tolérance, et aucun schematron FNFE ne la "
       "contrôle : la règle le dit en quelques mots et renvoie à W30-3. Ce qu'acceptent le portail public au flux 1 (tables "
       "contradictoires, citées dans W30-3), SUPER PDP et la plateforme de réception de la société s'établit avant le code (W30-3) ; "
       "un refus suit la réponse de l'éditeur à QW30-6 bis, dont l'option d (prix unitaire égal au montant de la ligne) est vérifiée "
       "par le calcul. Pour tenir sous 40 000 caractères, la ligne perd le § 330, le détail des tables du flux 1 (gardé dans W30-3), la "
       "phrase sur la hausse ou la baisse légale du taux (dite à la l. 22) et un second rappel du montant payé égal au TTC. QW30-1 "
       "(tranchée) et QW30-5 (sans objet) s'enlèvent.",
       questions=['QW30-6 bis'],
       entier="- HT et TVA tirés de la retenue (TVA comprise dans la somme retenue, rien à rendre : décision de l'éditeur ; calcul, lignes, "
              "profil et cadre : décision de Claude, option recommandée, QW30-6 bis) : pour chaque taux de la facture, R est ce que Stripe "
              "a retenu sur les lignes de ce taux ; sa TVA est celle que contient R, R × taux ÷ (1 + taux), arrondie une fois au centime "
              "le plus proche, un demi-centime exact au centime supérieur, et son HT est R moins cette TVA : HT + TVA = R, sans remise ni "
              "montant de l'arrondi (BOI-TVA-BASE-10-20-20, § 30 : prix convenu TTC, base égale au prix moins la taxe qu'il contient ; "
              "CGI, ann. II, art. 242 nonies A, I, 8° et 11°, relu avec le CIBS au lot qui le code : prix unitaire HT, total HT et taxe "
              "par taux) ; mentionnée sur la facture, cette TVA est due (CGI, art. 283, 3) ; ce HT est le HT exact B, celui pour lequel "
              "B + arrondi(B × taux) = R, quand il existe ; pour un total qui n'en a aucun (au prix public d'aujourd'hui, aucun à 20 % "
              "et environ huit totaux sur cent à 8,5 %, comme 1,98 € : 1,82 € HT et 0,16 € de TVA, quand 1,82 € × 8,5 % arrondi donne "
              "0,15 € ; un forfait propre ou un nouveau taux peut en faire naître à 20 %), la TVA reste celle que contient R, à moins "
              "d'un centime du HT arrondi × taux ; chaque ligne porte quantité 1, son prix unitaire HT, la somme retenue sur son "
              "paiement ÷ (1 + taux), à six décimales, et son montant HT, à deux décimales, différence de deux cumuls, le cumul des k "
              "premières lignes du taux valant arrondi(HT du taux × retenues de ces k lignes ÷ R), de sorte que la somme des lignes de "
              "chaque taux est son HT (BR-CO-10), le montant d'une ligne pouvant s'écarter d'au plus 1,5 centime de quantité × prix "
              "unitaire (W30-3) ; au flux 2, la facture s'émet dans le profil EXTENDED-CTC-FR, que toute plateforme agréée doit savoir "
              "traiter, où BR-CO-17 ne s'applique pas (XP Z12-012, annexe A) et où la TVA de chaque taux suit la tolérance d'un centime "
              "par ligne (BR-FREXT-S-09 ; EXTCTCFR-BR-S-9 de l'annexe 7), et qui admet sur une même facture des lignes avec TVA et des "
              "lignes sans TVA, que le profil EN 16931 refuse (BR-O-11), cadre S2, « déjà payée », montant payé égal au TTC, montant à "
              "payer nul et date d'échéance celle de la dernière retenue (BR-FR-CO-09 de XP Z12-012, annexe A ; XP Z12-014, cas n° 2) ; "
              "elle dit « Retenu par Stripe : [x] € », égal à son TTC, le prix convenu de ses lignes, TTC par paiement, et qu'elle est "
              "payée ; jamais un montant de l'arrondi, que ce cadre exclut, ni une remise, ni un remboursement ; que le portail public "
              "au flux 1, SUPER PDP et la plateforme de réception de la société acceptent l'écart de la TVA d'un total sans HT exact et "
              "celui d'une ligne à quantité × prix unitaire, et que SUPER PDP émette ce profil, s'établit avant le code "
              "(`lois-a-relire-suite.md`, W30-3) ; si l'un d'eux en refuse un, la facture se fait comme le dit la réponse de l'éditeur "
              "à QW30-6 bis, jamais par un remboursement de PILIQI ni par un montant de l'arrondi, et son code attend cette réponse.")

'''
s = s[:i] + C24 + s[j:]

# ------------------------------------------------------------------ C 30 : renvoi de quelques mots à W30-3
un('"l\'avoir se dit déjà remboursé par Stripe, son montant payé égal à son TTC, sans rien à payer ni crédit laissé (XP Z12-014, "',
   '"cette TVA et ces lignes se contrôlant avant le code (W30-3) ; "\n'
   '              "l\'avoir se dit déjà remboursé par Stripe, son montant payé égal à son TTC, sans rien à payer ni crédit laissé (XP Z12-014, "')
un('"ligne n\'en reçoit deux. L\'avoir verrouille d\'abord la facture qu\'il cite, sa TVA se tirant du cumul des avoirs de cette facture. "\n'
   '       "QW30-1 (tranchée) s\'enlève.",',
   '"ligne n\'en reçoit deux. L\'avoir verrouille d\'abord la facture qu\'il cite, sa TVA se tirant du cumul des avoirs de cette facture. "\n'
   '       "Cette TVA s\'écarte d\'un centime de HT × taux dans environ un avoir d\'une commission sur trois à 20 % (0,19 € HT + 0,03 €) et "\n'
   '       "ses lignes de quantité × prix unitaire d\'au plus 2 centimes (calculs.txt), dans la tolérance du profil : un renvoi de quelques "\n'
   '       "mots à W30-3, qui les soumet au contrôle d\'avant le code. QW30-1 (tranchée) s\'enlève.",')

# ------------------------------------------------------------------ C 37 : tests des lignes et des avoirs
un('"sur la même facture, prix unitaire à six décimales et somme des lignes égale au HT de chaque taux, profil "',
   '"sur la même facture, prix unitaire à six décimales et somme des lignes égale au HT de chaque taux, chaque ligne à au plus "\n'
   '                "1,5 centime de quantité × prix unitaire, celle d\'un avoir à au plus 2 centimes, profil "')
un('"8,5 % et sans TVA, jamais la TVA de chaque `fr_` additionnée ;")],',
   '"8,5 % et sans TVA, jamais la TVA de chaque `fr_` additionnée, la TVA de chaque avoir à un centime au plus par ligne de "\n'
   '                  "son HT × taux ;")],')
un('"s\'ajoutent. Aucun montant de prix écrit : les exemples sont des totaux (1,98 €) ou des prix de test.",',
   '"s\'ajoutent, avec l\'écart d\'une ligne à quantité × prix unitaire (au plus 1,5 centime, 2 sur un avoir) et la TVA de chaque "\n'
   '       "avoir dans la tolérance d\'un centime par ligne (W30-3). Aucun montant de prix écrit : les exemples sont des totaux (1,98 €) "\n'
   '       "ou des prix de test.",')

# ------------------------------------------------------------------ S 18 : W30-3 réécrite
debut = "entree(S, 18,\n"
fin = "entree(S, 20,\n"
i, j = s.index(debut), s.index(fin)
S18 = '''entree(S, 18,
       "Points 2, 3, 4 et 7, et tour 2 (défauts 1, 2, 4, 5 et 6) : la remise d'une hausse du taux disparaît ; s'ajoutent les textes du "
       "calcul retenu (prix convenu TTC, BOI-TVA-BASE-10-20-20, § 30, le § 330 donné comme lecture de Claude, lequel ne dit rien de "
       "l'arrondi, TVA mentionnée due, prix unitaire HT à six décimales, lignes par cumul, BR-CO-10, profil EXTENDED-CTC-FR au flux 2, "
       "que XP Z12-014 oblige toute plateforme agréée à traiter, où BR-CO-17 ne s'applique pas et où la tolérance d'un centime par ligne "
       "étend BR-S-9, BR-O-11, cadre S2 et BR-FR-CO-09 de XP Z12-012, annexe A, avec XP Z12-014, cas n° 2, qui excluent le montant de "
       "l'arrondi, BR-CO-16 que les annexes ne cochent pas pour ce profil mais que son schematron FNFE garde, bloquante, et que le "
       "calcul tient : BT-115 = BT-112 − BT-113 = 0) et la vérification, avant le code, de ce qu'acceptent le portail public au flux 1, "
       "dont les tables publiées se contredisent, SUPER PDP et la plateforme de réception de la société (SUPER PDP ou une autre après "
       "une déconnexion : facture-electronique.md), avec le refus de l'acheteur (statut 210, motif CALCUL_ERR), pour trois écarts : la "
       "TVA d'un total sans HT exact, le montant d'une ligne face à quantité × prix unitaire (R120, colonne CIUS de l'annexe A, "
       "bloquante chez Peppol avec 0,02 € de tolérance) et la TVA d'un avoir tirée du cumul, à tout taux ; un refus suit la réponse de "
       "l'éditeur à QW30-6 bis pour la facture, à QW30-7 bis pour l'avoir. G1.33, que l'annexe A donne pour équivalent de "
       "BR-FR-CO-09, n'est plus dans l'annexe 7 V2.0 : elle n'est pas citée. Changée en place : le lot 2 ajoute ses entrées en fin de "
       "fichier.",
       questions=['QW30-6 bis', 'QW30-7 bis'],
       entier="- **W30-3** · CGI, ann. II, art. 242 nonies A, I, 8° et 11°, CGI, art. 283, 3, BOI-TVA-DECLA-30-20-20-10, § 210, 220 et "
              "300 à 330, BOI-TVA-BASE-10-20-20, § 30, spécifications externes de la facturation électronique, paquet v3.3 publié sur "
              "impots.gouv.fr, annexe 7 « Règles de gestion » V2.0, normes XP Z12-012 (annexe A, dont son tableau des motifs de "
              "statuts) et XP Z12-014 (§ 2.4 et 2.5, cas n° 2, facture déjà payée), schematrons de la FNFE du profil EXTENDED-CTC-FR, "
              "règle PEPPOL-EN16931-R120 (Peppol BIS Billing 3.0), ou les textes qui les reprennent : HT et TVA de chaque taux de la "
              "facture des commissions tirés de la somme TTC retenue, TVA contenue dans le prix convenu TTC (BOI-TVA-BASE-10-20-20, "
              "§ 30), à moins d'un centime du HT arrondi × taux, et due une fois mentionnée, le taux légal appliqué au prix hors taxe "
              "(§ 330) s'entendant, selon la lecture de Claude, du prix R ÷ (1 + taux) avant son arrondi, le § 330 ne disant rien de "
              "l'arrondi, prix unitaire HT à six décimales, montant de chaque ligne par cumul, somme des lignes (BR-CO-10), profil "
              "EXTENDED-CTC-FR au flux 2, que toute plateforme agréée doit savoir traiter (XP Z12-014), où BR-CO-17 ne s'applique pas et "
              "où la TVA de chaque taux suit la tolérance d'un centime par ligne (BR-FREXT-S-09 ; EXTCTCFR-BR-S-9 de l'annexe 7), lignes "
              "avec et sans TVA sur une même facture (BR-O-11 et EXTCTCFR-BR-O-11), cadre S2, montant payé égal au TTC et montant à "
              "payer nul (BR-FR-CO-09 de XP Z12-012, annexe A ; XP Z12-014, cas n° 2), qui excluent un montant de l'arrondi, BR-CO-16, "
              "que l'annexe 7 et l'annexe A ne cochent pas pour ce profil ni pour le flux 1 mais que son schematron FNFE garde, "
              "bloquante, tenue (BT-115 = BT-112 − BT-113 = 0), avoir déjà remboursé, sa TVA tirée du cumul ; avant le code, établir ce "
              "qu'acceptent le portail public au flux 1, où ses tables publiées se contredisent (annexe 7 V2.0 : BR-CO-17 et "
              "EXTCTCFR-BR-S-9 toutes deux cochées au F1 ; XP Z12-012, annexe A : BR-CO-17 cochée au flux 1 base et full, "
              "BR-FREXT-S-09 au flux 1 full seulement), SUPER PDP et la plateforme de réception de la société, SUPER PDP ou une autre "
              "plateforme agréée après une déconnexion, qui rejette une facture en erreur (statut 213), et si l'acheteur peut la refuser "
              "(statut 210, motif CALCUL_ERR, « pour les lignes, ou arrondi non accepté » ; PU_ERR ne servant qu'à une facture en "
              "litige ou approuvée en partie), pour trois écarts : la TVA d'un total sans HT exact, à moins d'un centime de HT × taux ; "
              "le montant d'une ligne face à quantité × prix unitaire, au plus 1,5 centime sur une facture et 2 centimes sur un avoir, "
              "même à 20 %, que R120 (montant égal à quantité × prix net, arrondi au centime) vise, citée par l'annexe A dans sa seule "
              "colonne CIUS, informative, pour BT-131 au flux 2 EXTENDED-CTC-FR et au flux 1, bloquante chez Peppol avec 0,02 € de "
              "tolérance, aucun schematron FNFE ne la contrôlant ; la TVA d'un avoir tirée du cumul, à tout taux, à un centime de son "
              "HT × taux dans environ un avoir d'une commission sur trois à 20 % ; et que SUPER PDP émet ce profil ; si l'un d'eux "
              "refuse un écart, la facture suit la réponse de l'éditeur à QW30-6 bis, l'avoir celle à QW30-7 bis. Règles : "
              "`commission-paiement-en-ligne.md`, « Facture du mois », « HT et TVA tirés de la retenue » et « Remboursement fait hors "
              "de PILIQI ».")

'''
s = s[:i] + S18 + s[j:]

# ------------------------------------------------------------------ S 20 : attente en 4711
un('"Point 8 et QW30-7 bis : l\'expert-comptable vérifie aussi le HT et la TVA tirés de la somme retenue et la commission remboursée par "\n'
   '       "l\'éditeur, en `4711` jusqu\'à son avoir.",',
   '"Point 8 et QW30-7 bis : l\'expert-comptable vérifie aussi le HT et la TVA tirés de la somme retenue et la commission remboursée par "\n'
   '       "l\'éditeur, en `4711` jusqu\'à son avoir, attente comptée dans le refus de la clôture (tour 2, défaut 3).",')
un('"cas sans TVA déductible, commission remboursée par l\'éditeur et son avoir, à vérifier")])',
   '"cas sans TVA déductible, commission remboursée par l\'éditeur, son attente en `4711`, qui retient la clôture, et son "\n'
   '                "avoir, à vérifier")])')

# ------------------------------------------------------------------ comptabilite-cloture-banque-et-tresorerie.md l. 37 et 40
K = '''K = '.claude/rules/comptabilite-cloture-banque-et-tresorerie.md'
entree(K, 37,
       "Tour 2, défaut 3 : la commission que l'éditeur rembourse revient dans un versement de Stripe et attend son avoir de PILIQI en "
       "`4711` (`commission-paiement-en-ligne.md`, « Comptes de la société » ; `integrations-et-paiement-en-ligne.md` l. 48) ; la part "
       "du versement qui la porte se propose donc avec ce motif, que solde l'avoir, et non le paiement d'une facture.",
       questions=['QW30-7 bis'],
       paires=[("la commission de PILIQI attendant sa facture du mois en `4711`, motif « Commission de PILIQI, facture attendue », que "
                "solde le paiement de cette facture (voir « Commission du paiement en ligne », « Comptes de la société ») (décision de "
                "Claude, option recommandée).",
                "la commission de PILIQI attendant sa facture du mois en `4711`, motif « Commission de PILIQI, facture attendue », que "
                "solde le paiement de cette facture, et une commission que l'éditeur rembourse y attendant son avoir de PILIQI, motif "
                "« Commission de PILIQI remboursée, avoir attendu », que solde cet avoir (voir « Commission du paiement en ligne », "
                "« Comptes de la société ») (décision de Claude, option recommandée ; commission remboursée : QW30-7 bis).")])

entree(K, 40,
       "Tour 2, défaut 3 : la l. 40 ne laissait entrer en `4711`, hors « Mettre en attente », que les parts d'un versement de Stripe qui "
       "attendent leur facture et en sortent par son paiement ; la commission remboursée par l'éditeur y entre à l'affectation du "
       "versement, avec son motif, et en sort par son avoir de PILIQI. Tant qu'elle y attend, elle compte dans le refus de la clôture, "
       "comme toute somme en `4711` : la clôture de la société attend donc l'avoir des deux opérateurs (option a de QW30-7 bis) ; avec "
       "l'option c, aucun avoir ne la solderait et qui tient la comptabilité la classerait à la main (dit dans QW30-7 bis).",
       questions=['QW30-7 bis'],
       paires=[("hors les parts d'un versement de Stripe qui attendent leur facture (frais du prestataire, commission de PILIQI), qui y "
                "vont à l'affectation du versement avec leur motif et en sortent par le paiement de leur facture (voir « Intégrations et "
                "paiement en ligne » et « Commission du paiement en ligne ») (décision de Claude, option recommandée) ;",
                "hors les parts d'un versement de Stripe qui attendent leur pièce, qui y vont à l'affectation du versement avec leur "
                "motif : frais du prestataire et commission de PILIQI, qui en sortent par le paiement de leur facture, et commission "
                "que l'éditeur rembourse, qui en sort par son avoir de PILIQI (voir « Intégrations et paiement en ligne » et « Commission "
                "du paiement en ligne ») (décision de Claude, option recommandée ; commission remboursée : QW30-7 bis) ;"),
               ("la clôture de l'exercice est refusée tant que `4711` n'est pas soldé :",
                "la clôture de l'exercice est refusée tant que `4711` n'est pas soldé, parts qui attendent leur facture ou leur avoir "
                "comprises :")])

'''
un("entree('.claude/rules/conservation-et-effacements.md', 48,", K + "entree('.claude/rules/conservation-et-effacements.md', 48,")

open(p, 'w', encoding='utf-8').write(s)
print('ok')

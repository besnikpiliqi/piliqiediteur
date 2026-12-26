"""Met proposition.md à jour pour le tour 2."""
import sys

p = sys.argv[1]
s = open(p, encoding='utf-8').read()


def un(vieux, neuf):
    global s
    assert s.count(vieux) == 1, (vieux[:90], s.count(vieux))
    s = s.replace(vieux, neuf)


un("Les huit défauts relevés au premier tour de vérification sont corrigés ; la réponse à chacun, avec ses preuves, est dans `reponses-tour1.md`.",
   "Les huit défauts relevés au premier tour de vérification sont corrigés ; la réponse à chacun, avec ses preuves, est dans `reponses-tour1.md`. Les huit défauts du second tour (`verification-tour2.md`) le sont aussi ; la réponse à chacun est dans `reponses-tour2.md`, avec une seule réserve de forme sur le défaut 7, expliquée là.")

un("| `proposition.json` | 50 entrées, chacune remplaçant une ligne en place, sans ligne ajoutée ni enlevée |",
   "| `proposition.json` | 52 entrées, chacune remplaçant une ligne en place, sans ligne ajoutée ni enlevée |")
un("| `sortie/` | les règles avec la proposition appliquée |",
   "| `sortie/` | les règles avec la proposition appliquée |\n| `sortie-avec-lot2/` | les règles avec la proposition et celle du lot 2 appliquées |")
un("| `recherche-droit.md` | la recherche de droit, section « Complément : 0,22 € TTC partout » |",
   "| `recherche-droit.md` | la recherche de droit, compléments « 0,22 € TTC partout » et « Complément du tour 2 » |\n| `sources/` | les sources lues, dont le schematron Peppol de R120 (`sources/peppol/`) |")
un("| `avant-correction-tour1/` | la copie de chaque fichier avant ces corrections |",
   "| `avant-correction-tour1/` | la copie de chaque fichier avant ces corrections |\n| `reponses-tour2.md` | la réponse à chaque défaut du second tour de vérification |\n| `avant-correction-tour2/` | la copie de chaque fichier avant les corrections du second tour |")

un("- **Sans TVA, et à 20 % au taux d'aujourd'hui.** Le HT tombe toujours juste : vérifié de 1 à 100 000 paiements. Une hausse du taux changerait cela : à 21 %, 18 % des totaux n'auraient aucun HT exact.",
   "- **Sans TVA, et à 20 % au prix public et au taux d'aujourd'hui.** La TVA du total tombe toujours juste : vérifié de 1 à 100 000 paiements. Une hausse du taux changerait cela : à 21 %, 18 % des totaux n'auraient aucun HT exact. Un forfait propre aussi : à 20 %, 0,15 € ou tout multiple impair de 0,03 € laisse sans HT exact chaque total d'un nombre impair de paiements.")
un("  - 0,16 € est le taux légal appliqué au prix hors taxe avant son arrondi (BOI-TVA-DECLA-30-20-20-10, § 330), à moins d'un centime de 1,82 € × 8,5 % ; mentionnée, cette TVA est due (CGI, art. 283, 3).",
   "  - 0,16 € est la TVA que contient le prix convenu TTC (BOI-TVA-BASE-10-20-20, § 30), à moins d'un centime de 1,82 € × 8,5 % ; mentionnée, cette TVA est due (CGI, art. 283, 3). Y voir le taux légal appliqué au prix hors taxe avant son arrondi (BOI-TVA-DECLA-30-20-20-10, § 330, qui ne dit rien de l'arrondi) est une lecture de Claude, dite comme telle.")
un("  - Au flux 1, les tables publiées se contredisent : le portail public peut refuser cet écart. C'est la question QW30-6 bis, dont la réponse dit aussi ce que fait PILIQI s'il le refuse.\n",
   "  - Au flux 1, les tables publiées se contredisent : le portail public peut refuser cet écart. C'est la question QW30-6 bis, dont la réponse dit aussi ce que fait PILIQI s'il le refuse.\n"
   "- **Les lignes, même à 20 %.** Le montant d'une ligne, tiré du HT par cumul, s'écarte de quantité × prix unitaire : 2 paiements à 20 % font 0,37 € HT, en lignes de 0,19 € et 0,18 €, toutes deux au prix de 0,183333 €. L'écart est prouvé sous 1,5 centime (2 sur un avoir) ; au prix de 0,22 €, il ne dépasse pas 0,67 centime à 20 % et 0,72 centime à 8,5 %. Arrondir chaque ligne seule ne marche pas (100 × 0,18 € = 18,00 € pour 18,33 € de HT). La règle R120 de Peppol, que l'annexe A de XP Z12-012 cite dans sa seule colonne CIUS, l'admet avec 0,02 € de tolérance ; aucun schematron FNFE ne la contrôle ; le motif de refus CALCUL_ERR vise « les lignes ». Ce qu'acceptent le portail public, SUPER PDP et la plateforme de réception de la société s'établit avant le code (W30-3). Si l'écart est refusé, l'option d de QW30-6 bis, vérifiée par le calcul, donne à chaque ligne son montant pour prix unitaire.\n"
   "- **Les avoirs.** Leur TVA, tirée du cumul, rend exactement la facture, mais environ un avoir d'une commission sur trois à 20 % s'écarte d'un centime de BR-CO-17 strict (0,19 € HT + 0,03 €), dans la tolérance du profil. Des avoirs stricts un à un rendraient 0,08 € de TVA pour 0,07 € facturés. Le même contrôle d'avant le code les couvre (W30-3, QW30-7 bis).\n")

un("Le fichier passe de 39 981 à 39 793 caractères et garde ses 38 lignes.",
   "Le fichier passe de 39 981 à 39 727 caractères et garde ses 38 lignes.")

debut = "- **l. 24.** L'ancienne ligne « Arrondi et trop retenu » devient « HT et TVA tirés de la retenue ». Elle porte :\n"
fin = "- **l. 25, TVA et territoire.**"
i, j = s.index(debut), s.index(fin)
s = s[:i] + (
    "- **l. 24.** L'ancienne ligne « Arrondi et trop retenu » devient « HT et TVA tirés de la retenue ». Elle porte :\n"
    "  - le calcul, appuyé sur BOI-TVA-BASE-10-20-20, § 30 (prix convenu TTC) ; le § 330 n'y est plus cité ;\n"
    "  - la TVA due une fois mentionnée (CGI, art. 283, 3) ;\n"
    "  - au prix public d'aujourd'hui, aucun total sans HT exact à 20 % ; un forfait propre ou un nouveau taux peut en faire naître à 20 % ;\n"
    "  - la forme des lignes : quantité 1, prix unitaire HT à six décimales, montants par différence de cumuls, le montant d'une ligne pouvant s'écarter d'au plus 1,5 centime de quantité × prix unitaire (renvoi à W30-3) ;\n"
    "  - le profil EXTENDED-CTC-FR et le cadre S2 « déjà payée » ;\n"
    "  - la note « prix convenu TTC » ;\n"
    "  - au flux 2, BR-CO-17 sans objet dans ce profil (XP Z12-012, annexe A) et la tolérance d'un centime par ligne (BR-FREXT-S-09 ; EXTCTCFR-BR-S-9 de l'annexe 7) ;\n"
    "  - le refus du montant de l'arrondi, que le cadre S2 exclut (BR-FR-CO-09 de XP Z12-012, annexe A ; XP Z12-014, cas n° 2) ;\n"
    "  - ce qui reste à établir avant le code : ce qu'acceptent le portail public au flux 1, SUPER PDP et la plateforme de réception de la société, pour l'écart de la TVA d'un total sans HT exact et celui d'une ligne, et que SUPER PDP émette ce profil (les tables contradictoires du flux 1, citées exactement, sont dans W30-3) ;\n"
    "  - le repli si l'un d'eux refuse un écart : la réponse de l'éditeur à QW30-6 bis, jamais un remboursement ni un montant de l'arrondi, le code attendant cette réponse.\n"
    "  - Pour tenir sous 40 000 caractères, la ligne perd le § 330, le détail des tables du flux 1 (gardé dans W30-3), la phrase sur la hausse ou la baisse légale du taux (dite à la l. 22) et un second rappel du montant payé égal au TTC.\n"
) + s[j:]

un("  - Le montant de l'avoir vient de la ligne de chaque `fr_`, lu chez Stripe.",
   "  - La TVA et les lignes de l'avoir se contrôlent avant le code (renvoi de quelques mots à W30-3).\n"
   "  - Le montant de l'avoir vient de la ligne de chaque `fr_`, lu chez Stripe.")

un("- **l. 35, Comptes de la société.** Le HT et la TVA font ensemble la somme retenue. Une commission remboursée revient en `4711` jusqu'à son avoir.",
   "- **l. 35, Comptes de la société.** Le HT et la TVA font ensemble la somme retenue. Une commission remboursée revient en `4711` jusqu'à son avoir (et `comptabilite-cloture-banque-et-tresorerie.md` l. 37 et 40 le disent aussi, ci-dessous).")
un("deux avoirs de la même facture en même temps, et ses avoirs tirés du cumul. Aucun prix public n'y est écrit.",
   "deux avoirs de la même facture en même temps, et ses avoirs tirés du cumul. S'ajoutent au second tour : chaque ligne à au plus 1,5 centime de quantité × prix unitaire, celle d'un avoir à au plus 2 centimes, et la TVA de chaque avoir à un centime au plus par ligne de son HT × taux. Aucun prix public n'y est écrit.")

un("### Le montant ôté des autres fichiers (décision de l'éditeur)\n",
   "### `comptabilite-cloture-banque-et-tresorerie.md` l. 37 et 40 (second tour)\n\n"
   "- **l. 37, Paiement en ligne.** Une commission que l'éditeur rembourse revient dans un versement de Stripe et attend son avoir de PILIQI en `4711`, motif « Commission de PILIQI remboursée, avoir attendu », que solde cet avoir.\n"
   "- **l. 40, Compte d'attente.** La ligne ne laissait entrer en `4711`, hors « Mettre en attente », que les parts qui attendent leur facture et en sortent par son paiement : un code qui la suivrait refuserait l'écriture de `commission-paiement-en-ligne.md` l. 35. La commission remboursée y entre à l'affectation du versement, avec son motif, et en sort par son avoir ; la clôture reste refusée tant que `4711` n'est pas soldé, « parts qui attendent leur facture ou leur avoir comprises ». Avec l'option a de QW30-7 bis, la clôture de la société attend donc l'avoir des deux opérateurs ; avec l'option c, qui tient la comptabilité classerait la somme à la main (dit dans QW30-7 bis).\n"
   "- Le fichier passe de 24 995 à 25 359 caractères et garde ses 61 lignes.\n\n"
   "### Le montant ôté des autres fichiers (décision de l'éditeur)\n")

debut = "- **W30-3** reçoit les textes du calcul :\n"
fin = "- **W30-5.** L'expert-comptable vérifie aussi le HT et la TVA tirés de la retenue, et l'avoir d'une commission remboursée."
i, j = s.index(debut), s.index(fin) + len(fin)
s = s[:i] + (
    "- **W30-3** reçoit les textes du calcul :\n"
    "  - le prix convenu TTC (BOI-TVA-BASE-10-20-20, § 30) et la TVA mentionnée due (CGI, art. 283, 3) ; le § 330 de BOI-TVA-DECLA-30-20-20-10 y est donné comme lecture de Claude, ce paragraphe ne disant rien de l'arrondi ;\n"
    "  - BR-CO-10 et les lignes par cumul ; au flux 2, BR-CO-17 sans objet dans le profil EXTENDED-CTC-FR, que toute plateforme agréée doit savoir traiter (XP Z12-014), et la tolérance d'un centime par ligne (BR-FREXT-S-09 ; EXTCTCFR-BR-S-9) ;\n"
    "  - BR-O-11 ;\n"
    "  - BR-FR-CO-09 de XP Z12-012, annexe A, et XP Z12-014, cas n° 2, qui excluent le montant de l'arrondi ; BR-CO-16, que les annexes ne cochent pas pour ce profil mais que son schematron FNFE garde, bloquante, et que le calcul tient (BT-115 = BT-112 − BT-113 = 0) ;\n"
    "  - la vérification, avant le code, de ce qu'acceptent le portail public au flux 1 (ses tables se contredisant, références exactes), SUPER PDP et la plateforme de réception de la société, SUPER PDP ou une autre après une déconnexion (rejet 213), et le refus de l'acheteur (statut 210, motif CALCUL_ERR ; PU_ERR ne servant qu'à un litige ou à une approbation partielle), pour trois écarts : la TVA d'un total sans HT exact, le montant d'une ligne face à quantité × prix unitaire (R120, citée par l'annexe A dans sa seule colonne CIUS, bloquante chez Peppol avec 0,02 € de tolérance, au plus 1,5 centime sur une facture et 2 sur un avoir) et la TVA d'un avoir tirée du cumul, à tout taux ;\n"
    "  - en cas de refus, la facture suit la réponse à QW30-6 bis, l'avoir celle à QW30-7 bis.\n"
    "- **W30-5.** L'expert-comptable vérifie aussi le HT et la TVA tirés de la retenue, et la commission remboursée, son attente en `4711`, qui retient la clôture, et son avoir."
) + s[j:]

un("**Le contrôle du lot 1** (`propositions-lot1/outils/controle.py`, laissé tel quel) donne 36 erreurs (19 « questions doit être une liste de QW30-n » et 17 « cité, sans sa question dans questions-lot1.md »).",
   "**Le contrôle du lot 1** (`propositions-lot1/outils/controle.py`, laissé tel quel) donne 41 erreurs (21 « questions doit être une liste de QW30-n » et 20 « cité, sans sa question dans questions-lot1.md » ; sortie dans `travail/tour2/controle-lot1-original.txt`).")

un("- 16 fichiers touchés, chacun avec le même nombre de lignes, chacun sous 40 000 caractères (`LC_ALL=C.UTF-8 wc -m`) ; les plus grands : `commission-paiement-en-ligne.md` 39 793, `tables-de-la-base.md` 38 816,",
   "- 52 entrées, 17 fichiers touchés, chacun avec le même nombre de lignes, chacun sous 40 000 caractères (`LC_ALL=C.UTF-8 wc -m`) ; les plus grands : `commission-paiement-en-ligne.md` 39 727, `tables-de-la-base.md` 38 816,")
un("- appliquée avec le lot 2 (`sortie-avec-lot2/`, refaite avec sa proposition du moment), aucune ligne commune aux deux lots et tous les fichiers sous 40 000 (le plus grand : `cabinets.md`, 39 989, que le lot 1 bis ne touche pas).",
   "- appliquée avec le lot 2 (`sortie-avec-lot2/`, refaite avec sa proposition du moment : 139 entrées sur 38 fichiers), aucune ligne commune aux deux lots et tous les fichiers sous 40 000 (le plus grand : `cabinets.md`, 39 989, que le lot 1 bis ne touche pas) ; tailles de chaque fichier, avant et après : fin de `releve-lignes.md`.")

un("**Calculs** (`calculs.py`, sortie dans `calculs.txt`) : « ERREURS : 0 ». S'y ajoutent, pour ce tour, l'écart de la TVA à « HT arrondi × taux », toujours sous un centime (§ 330),",
   "**Calculs** (`calculs.py`, sortie dans `calculs.txt`) : « ERREURS : 0 ». Le second tour y ajoute : l'écart d'une ligne à quantité × prix unitaire, sa borne prouvée (1,5 centime ; 2 sur un avoir) et ses essais (un prix, deux prix en blocs, 300 000 mois à deux prix mêlés, 1 077 757 avoirs de plusieurs lignes) ; l'option d (prix unitaire égal au montant de la ligne) ; les avoirs tirés du cumul face à BR-CO-17 strict ; la tolérance BR-FREXT-S-09 contrôlée telle que l'écrit le schematron de la FNFE. Le premier tour y avait ajouté l'écart de la TVA à « HT arrondi × taux », toujours sous un centime (TVA contenue dans le prix TTC),")
open(p, 'w', encoding='utf-8').write(s)
print('ok')

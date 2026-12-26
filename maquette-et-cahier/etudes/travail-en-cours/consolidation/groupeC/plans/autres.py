import sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/consolidation/groupeC')
from moteur import Plan, M

# ---------- isolation-espace-de-la-societe.md ----------
p = Plan('isolation-espace-de-la-societe.md')
p.sub(28, [
    ("le seul fait que le chiffre d'affaires HT de tous les établissements de la société, ventes nettes des avoirs,",
     "le seul fait que le chiffre d'affaires HT des établissements de la société situés dans un territoire de la TVA (voir « TVA exigible et régimes de TVA », « Rythme de la CA3 »), ventes nettes des avoirs,"),
    ("avec le mois du dépassement, sans aucun montant ;", "avec le mois du dépassement, sans aucun montant " + M('S048') + " ;"),
], ['S048'], "« de tous les établissements de la société » (les établissements hors des territoires de la TVA ne comptent plus)")
p.construire()

# ---------- missions-du-cabinet.md ----------
p = Plan('missions-du-cabinet.md')
p.sub(15, [
    ("Le propriétaire du cabinet sans ces rôles ne lit de la paie que les totaux du mois et l'état des DSN, jamais une pièce ni une ligne d'un salarié.",
     "Le propriétaire du cabinet sans ces rôles lit, aux mêmes conditions (mission prévue et, pour un client lié, partage accordé), les onglets « Juridique » et « Conseil et IS » de tout dossier, sans aucun geste, et de « Paie et DSN » seulement les totaux du mois et l'état des DSN, jamais une pièce ni une ligne d'un salarié " + M('S187') + "."),
], ['S187'])
p.sub(43, [
    ("chiffre d'affaires de l'exercice, ramené à douze mois, d'au plus 10 millions d'euros, capital entièrement libéré,",
     "chiffre d'affaires de l'exercice, ramené à douze mois, d'au plus 10 millions d'euros, apprécié, pour une société détenue par une société, sur le chiffre d'affaires de son groupe (Conseil d'État, 13/03/2025, n° 481538), capital entièrement libéré,"),
    ("(CGI, art. 219, I, b).", "(CGI, art. 219, I, b) " + M('S222') + "."),
], ['S222'])
p.sub(44, [
    ("; jamais pour une entreprise dont le chiffre d'affaires atteint 250 millions d'euros (art. 1668, 1).",
     "; pour une entreprise dont le chiffre d'affaires atteint 250 millions d'euros, le dernier acompte suit BOI-IS-DECLA-20-10, § 280 et § 310, et la feuille ne propose ni de ne pas verser un acompte ni de le limiter (art. 1668, 1)."),
    ("supporte l'intérêt de retard et la majoration (CGI, art. 1727 et 1731).",
     "supporte l'intérêt de retard et la majoration (CGI, art. 1727, 1731 et 1731 A) " + M('S231') + "."),
], ['S231'], "« jamais pour une entreprise dont le chiffre d'affaires atteint 250 millions d'euros » (dit autrement : le dernier acompte suit § 280 et § 310, sans proposition)")
p.full(50, "- Le menu de l'espace du cabinet a, après « Portefeuille », une entrée « Juridique », la même pour chaque membre : sa page réunit l'onglet « Juridique » des seuls dossiers où le membre est juriste ou signataire et, pour le propriétaire, de tous les dossiers qui ont la mission juridique, en lecture, pour un client lié sous le partage « juridique » ; elle ne dit que « Aucun dossier » à qui n'en a pas (décision de Claude, option recommandée, 14/12/2026) " + M('S187') + ".",
       ['S187'])
p.construire()

# ---------- production-comptable-du-cabinet.md ----------
p = Plan('production-comptable-du-cabinet.md')
p.ajouter(18, "    - Le plan standard d'un cabinet part de la liste datée des comptes de PILIQI, qu'il garde entière et complète de ses subdivisions ; pour chaque compte de PILIQI, le propriétaire peut désigner l'une de ses subdivisions comme compte des propositions, dans une table datée du cabinet, en ajout seul ; une proposition prend ce compte, sinon celui de PILIQI ; un compte de PILIQI ne se retire jamais d'un plan standard, ce que la base garantit ; dans un dossier, « la liste en vigueur » est le plan du dossier " + M('S188') + ".", ['S188'])
p.sub(28, [
    ("le titre du cabinet y est suivi de la mention du tableau de l'Ordre de sa circonscription et de son n° d'inscription, dès que son inscription est vérifiée, comme sur ses lettres de mission et ses livrables (ordonnance n° 45-2138, art. 18) ;",
     "le titre du cabinet y est suivi de la mention du tableau de l'Ordre de sa circonscription (ordonnance n° 45-2138, art. 18) et de son n° d'inscription, dès que son inscription est vérifiée, comme sur ses lettres de mission et ses livrables ;"),
    ("(décret n° 2012-432, art. 154, 4°) (décision de Claude du 13/12/2026).",
     "(décret n° 2012-432, art. 154, 4°) (décision de Claude du 13/12/2026) " + M('S226') + "."),
], ['S226'], "l'art. 18 cité aussi pour le n° d'inscription")
p.full(33, "  - Règles légales : liasse et déclaration de résultat de l'impôt sur les sociétés dans les trois mois de la clôture, le deuxième jour ouvré qui suit le 1er mai pour une clôture au 31 décembre (CGI, art. 223) ; déclarations de résultats des bénéfices industriels et commerciaux et des bénéfices non commerciaux, le deuxième jour ouvré qui suit le 1er mai, la date retenue étant celle du calendrier publié (art. 175) ; acomptes de l'impôt sur les sociétés les 15 mars, 15 juin, 15 septembre et 15 décembre, relevé de solde le 15 du quatrième mois qui suit la clôture, le 15 mai pour une clôture au 31 décembre ou sans clôture dans l'année (art. 1668) ; approbation et dépôt des comptes (voir « Comptabilité de la société », « Comptes annuels ») ; le délai de plus que l'administration accorde aux téléprocédures et le report d'une date qui tombe un samedi, un dimanche ou un jour férié se lisent au calendrier publié (mai 2027 : liasse au 04/05/2027, 19/05/2027 en téléprocédure ; relevé de solde au 18/05/2027) (source relue le 19/12/2026 : impots.gouv.fr, « Résultat imposable (IR ou IS) », dates de dépôt des BIC, des BNC et de l'IS, relevé de solde 2572, page modifiée le 23/04/2025).",
       ['S218'], "« le deuxième jour ouvré qui suit le 1er avril » (faux, devient le 1er mai) ; « délai prorogé chaque année par l'administration, jamais au-delà du 1er juillet » (non relu sur une source officielle)")
p.construire()

# ---------- echanges-cabinet-client.md ----------
p = Plan('echanges-cabinet-client.md')
p.full(20, "    - Les demandes ouvertes d'un membre retiré de l'équipe restent ouvertes et reviennent au chef de mission, ou au signataire quand le dossier n'en a pas ou que la demande est marquée « Paie » (décision de Claude du 13/12/2026). Les questions ouvertes d'un membre retiré sur les pièces suivent ses demandes " + M('S212') + ".",
       ['S212'])
p.ajouter(21, "  - L'expert-comptable déclaré lit et écrit les échanges « Paie » seulement sous le partage « paie » ; sans ce partage, il n'en crée pas et ne lit plus ceux qui existent " + M('S217') + ".", ['S217'])
p.ajouter(22, "    - Au rattachement, chaque fil, demande et question du dossier ouverts de la déclaration se ferment du côté de la société, marqués « Repris par [cabinet] le JJ/MM/AAAA », et continuent seulement dans leur copie du dossier, à laquelle la société répond dans « Mon cabinet » ; les copies portent le nom et la qualité de leurs auteurs, écrits, sans clé vers les comptes retirés " + M('S208') + ".", ['S208'])
p.construire()

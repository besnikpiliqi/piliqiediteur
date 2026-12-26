# Construit les nouveaux abonnements.md et abonnements-formules.md et leurs journaux.
import json
import os

BASE = "/tmp/claude-0/s/776445562285/scratchpad/consolidation"
SRC = BASE + "/travail-A"
OUT = BASE + "/nouveau"
JOUR = BASE + "/journal"

FA = "abonnements.md"
FF = "abonnements-formules.md"


def lire(nom):
    with open(os.path.join(SRC, nom), encoding="utf-8") as f:
        t = f.read()
    assert t.endswith("\n")
    lignes = t[:-1].split("\n")
    return {i + 1: l for i, l in enumerate(lignes)}


A = lire(FA)
F = lire(FF)
OLD = {FA: A, FF: F}

CL = "décision de Claude, option recommandée, 19/12/2026, "


def mention(texte, ajout):
    """Ajoute « ; ajout » dans la dernière parenthèse de mentions, qui finit la ligne par « ). »."""
    assert texte.endswith(")."), texte[-40:]
    return texte[:-2] + " ; " + ajout + ")."


def sans(texte, fin):
    assert texte.endswith(fin), (texte[-80:], fin)
    return texte[: -len(fin)]


# ---------------------------------------------------------------------------
# Textes réécrits ou nouveaux
# ---------------------------------------------------------------------------

T = {}

# abonnements.md -------------------------------------------------------------

ancien15 = A[15]
debut15 = "Décisions de l'éditeur : elles s'appliquent à tout le code ; une nouvelle décision de ce thème s'ajoute ici, courte et claire, sans la discussion qui l'a amenée. "
phrase15 = "Le code de l'abonnement attend l'accord écrit de l'éditeur sur la formule et son prix (Q24.1), sur le prestataire d'encaissement (Q24.4) et sur la plateforme agréée de ses factures (Q24.5), toutes trois ouvertes (voir « Outillage ») : d'ici là, ses écrans se dessinent seulement dans la maquette, avec un prix et un prestataire fictifs, et ses options recommandées (Q24.2, Q24.3, Q24.6 à Q24.13) ne valent qu'avec cet accord. "
assert ancien15.startswith(debut15 + phrase15)
reste15 = ancien15[len(debut15 + phrase15):]
assert reste15.startswith("Ce que d'autres thèmes tiennent ne se répète pas ici")
T["A15"] = (
    debut15
    + "Les formules, leurs prix et leurs options sont décidés par l'éditeur (page des quatre formules, décisions des 16, 17 et 18/12/2026, acceptée le 19/12/2026 ; voir « Abonnements · formules », abonnements-formules.md) : Q24.1 est close. "
    + "Le code de l'abonnement attend l'accord écrit de l'éditeur sur le prestataire d'encaissement (Q24.4) et sur la plateforme agréée de ses factures (Q24.5), toutes deux ouvertes (voir « Outillage ») : d'ici là, ses écrans se dessinent seulement dans la maquette, avec un prestataire fictif, et ses options recommandées (Q24.2, Q24.3, Q24.6 à Q24.13) ne valent qu'avec cet accord (décision de l'éditeur du 19/12/2026 ; "
    + CL + "S104). "
    + reste15
)

T["A19"] = "- Accord de l'éditeur : le prestataire d'encaissement et la plateforme agréée des factures de l'éditeur se soumettent à lui avant le début du code, comme chaque service extérieur : rien de ce qui en dépend ne se code avant son accord écrit, qui les nomme (décision de l'éditeur, voir « Outillage » ; " + CL + "S104)."

T["A20"] = "- Étape 12 de la feuille de route (décision de l'éditeur) : une société non validée n'est jamais facturée ; chaque mois, un établissement en plus se paie d'après ses périodes d'activité, s'arrêtant à sa fermeture et reprenant à sa réouverture ; à l'année, un établissement fermé reste payé jusqu'à la fin de l'année payée, sans remboursement, et reprend sans nouveau prix s'il rouvre avant ; une société, hors un cabinet d'expertise comptable qui a au moins un lien actif avec un client, ne paie rien un jour où aucun de ses établissements n'est ouvert ; suspension, résiliation et réactivation se font au niveau de la société (à l'année : décision de l'éditeur du 17/12/2026 ; décision de Claude, option recommandée, 19/12/2026, QM159 ; " + CL + "S096)."

T["A24"] = "  - Formule (décision de Claude du 13/12/2026) : chaque formule, parmi celles que l'éditeur a acceptées (voir « Abonnements · formules »), a, datés, son prix mensuel HT pour la société, son établissement compris, ses comptes compris, ses factures comprises par mois, ses fonctions et les prix de ses options ; un nouveau prix, une nouvelle option, une nouvelle fonction ou moins de comptes ou de factures compris font une nouvelle formule datée, jamais une formule modifiée ; l'abonnement suit chaque jour la formule en vigueur (options : décision de l'éditeur du 16/12/2026 ; " + CL + "S105, S253)."

T["A37"] = "    - Un nouveau prix de formule ou d'option, ou moins de comptes ou de factures compris, est une nouvelle formule datée, annoncée comme un changement de prix (voir « Changement de prix ») ; un prix plus haut ou moins de comptes ou de factures compris est une hausse (décision de Claude, option recommandée, 14/12/2026 ; options : décision de Claude, option recommandée, 19/12/2026, QM171 ; " + CL + "S115)."

T["A39"] = "  - Jour compté (décision de Claude, option recommandée, 13/12/2026 ; suspension et révocation : décision de Claude du 13/12/2026 ; " + CL + "S096) :"
T["A39a"] = "    - pour un établissement en plus, un jour compte quand il a été dans une période d'activité à un moment quelconque de ce jour, au calendrier de son territoire, et que ni la société ni lui ne sont suspendus ce jour-là, hors une suspension par l'éditeur pour faute ;"
T["A39b"] = "    - pour la formule, les comptes et les factures en plus, un jour compte quand la société est validée, ni résiliée ni suspendue, hors une suspension par l'éditeur pour faute, et qu'au moins un de ses établissements a été dans une période d'activité à un moment de ce jour, au calendrier de son territoire ; pour un cabinet d'expertise comptable, compte aussi un jour où il a au moins un lien actif avec un client ; hors ce cas, un jour sans établissement ouvert ne coûte rien chaque mois, et à l'année l'année payée reste payée, sans remboursement ;"
T["A39c"] = "    - le mois facturé est celui du calendrier du siège pour la formule, les comptes et les factures, et celui de l'établissement pour sa ligne ; aucun jour ne compte après la révocation ;"
T["A39d"] = "    - chaque mois, chaque ligne du forfait d'un mois incomplet (validation, établissement ou compte ajouté ou arrêté, formule montée, suspension, résiliation) se paie prix × jours comptés ÷ jours du mois, arrondi une fois ; les factures en plus se paient pour le mois entier dès qu'un jour du mois compte, au plus haut nombre choisi du mois (décision de Claude, option recommandée, 19/12/2026, QM161) ;"
T["A40"] = "    - suspension par l'éditeur, de la société ou d'un seul établissement (voir « Administration de l'éditeur ») : le motif « Fraude ou usage contraire aux conditions » est une faute de la société, les autres motifs de la liste (sécurité, décision d'une autorité ou de justice, demande du représentant légal) ne le sont pas ; chaque mois, un jour de suspension par l'éditeur pour faute compte, et un jour de suspension pour un autre motif ne compte pas, pour la société ou pour le seul établissement suspendu, les autres établissements de la société restant comptés ; à l'année, l'éditeur rembourse par un avoir, à la levée, les jours entiers payés et non servis d'une suspension sans faute, pour la société ou pour le seul établissement suspendu (ligne de cet établissement en plus, ou part de la formule s'il était l'établissement compris) (décision de Claude du 13/12/2026 ; remboursement à l'année d'une suspension sans faute : décision de l'éditeur du 17/12/2026 ; " + CL + "S103, question posée à l'éditeur)."

T["A44"] = "  " + mention(sans(F[52], " Elle remplace abonnements.md l. 44."), CL + "S118")
assert F[52].startswith("- L'abonnement commence à la validation")

T["A45"] = "  - Avant la validation, la page « Vérification » dit : « Rien n'est facturé avant la validation de votre société. » ; la création d'un établissement dit ce qu'il coûtera dès son ouverture : « Compris dans votre formule » s'il devient l'établissement compris ; sinon le prix d'un établissement en plus dans la formule en vigueur (« 20 € HT par mois » dans les quatre formules d'aujourd'hui), ou, à l'année, le prix des jours qui restent, moins 15 %, ou rien à payer s'il ne dépasse pas le nombre d'établissements en plus déjà payé pour l'année (voir « Abonnements · formules », « À l'année, l'abonnement paie ») (décision de Claude du 13/12/2026 ; " + CL + "S119)."

T["A53"] = "  - L'éditeur émet les factures de PILIQI en son nom (" + CL + "S120) :"
T["A53a"] = "    - payée chaque mois, une société reçoit une facture par mois civil, le 1er du mois suivant à 7 h, heure de Paris, quand le mois est fini dans chaque territoire, pour son forfait et ses factures au-delà ; aucune facture sans jour compté ; cette prestation à décomptes successifs est réalisée à l'expiration de chaque mois et se facture dès lors, sans être une facture périodique (CGI, art. 289, I, 1, a et 3, et 269, 1, a bis ; BOI-TVA-DECLA-30-20-10-40, § 10 et 70) (décision de Claude du 13/12/2026 ; forfait : décision de l'éditeur du 16/12/2026) ;"
T["A53b"] = "    - payée à l'année, la facture de l'année part le premier jour de l'année payée, à 7 h, heure de Paris, ou, pour une année qui commence à la validation, le jour de la validation, après l'écran « Votre abonnement commence », pour ses 12 mois (du … au …) ; payée d'avance, elle est la facture d'un acompte et porte déjà toutes ses mentions, sans autre facture à la fin de l'année (CGI, art. 289, I, 1, c ; BOI-TVA-DECLA-30-20-10-10, § 120) ; une hausse en cours d'année a sa facture le jour même ; le 1er du mois, une facture part pour les factures au-delà du mois écoulé, seulement s'il y en a (décision de l'éditeur du 17/12/2026 ; décision de Claude, option recommandée, 19/12/2026, QM166, QM168, QM169 ; heure et première année : " + CL + "S139)."
# Les morceaux gardés mot pour mot de l'ancienne ligne de l'année (relecture de la loi S158 en attente)
assert "payée d'avance, elle est la facture d'un acompte et porte déjà toutes ses mentions, sans autre facture à la fin de l'année (CGI, art. 289, I, 1, c ; BOI-TVA-DECLA-30-20-10-10, § 120)" in F[54]
assert "cette prestation à décomptes successifs est réalisée à l'expiration de chaque mois et se facture dès lors, sans être une facture périodique (CGI, art. 289, I, 1, a et 3, et 269, 1, a bis ; BOI-TVA-DECLA-30-20-10-40, § 10 et 70)" in F[53]

ancien55f = sans(F[55], " Elle remplace abonnements.md l. 54.")
assert "la formule, avec l'établissement compris nommé ;" in ancien55f
T["A54"] = "  " + mention(ancien55f.replace("la formule, avec l'établissement compris nommé ;", "la formule, avec chaque établissement compris du mois nommé, avec ses jours ;"), CL + "S121, S136")

T["A55"] = "  " + mention(sans(F[56], " Elle remplace abonnements.md l. 55."), CL + "S122")

T["A58"] = "  - Échéance de toute facture de PILIQI : le 15 du mois de son émission, ou le quatorzième jour après son envoi s'il tombe plus tard ; jamais plus de soixante jours après l'émission ; le prélèvement ne part jamais moins de quatorze jours calendaires après l'envoi de la facture, qui le notifie (C. com., L. 441-10, I) (décision de Claude du 13/12/2026 ; facture de l'année, d'une hausse en cours d'année et des factures au-delà : décision de Claude, option recommandée, 19/12/2026, QM176 ; " + CL + "S123)."

T["A60"] = "  " + mention(sans(F[58], " Elle remplace abonnements.md l. 60."), CL + "S124")

T["A63"] = "  - Réception par la société : sa facture de PILIQI arrive dans « À attribuer », où seuls le propriétaire et l'administrateur qui a accès à tous les établissements la voient ; dans l'Étendue et la Complète, ils l'importent en charge de « Toute la société », le type « Abonnements et logiciels » proposé (voir « Facture électronique (SUPER PDP) ») ; dans la Simple et l'Essentielle, sans charges, elle se lit et se télécharge dans les factures reçues, « À attribuer » la montrant « Facture de PILIQI · sans charges dans votre formule », sans bouton d'import ; la société lit aussi chaque facture et chaque avoir dans « Factures de PILIQI », qu'elle les ait importés ou non (décision de Claude du 13/12/2026 ; Simple et Essentielle : décision de Claude, option recommandée, 19/12/2026, QM174 ; " + CL + "S125)."

assert "au paiement confirmé du reste dû ;" in A[79]
T["A79"] = mention(A[79].replace("au paiement confirmé du reste dû ;", "au paiement confirmé du reste dû des factures échues ;"), CL + "S182")

debut83 = "  - Ni un impayé, ni une suspension, ni une limite de formule ne bloque jamais : la clôture de caisse et le ticket Z, l'e-reporting, la réception des factures, l'accusé de réception d'une rétractation, la consultation et le téléchargement de tout document, registre et journal, l'export complet,"
assert A[83].startswith(debut83)
T["A83"] = mention(
    A[83].replace(debut83, "  - Ni un impayé, ni une suspension, ni le nombre de factures choisi, ni une baisse de formule ne bloque jamais : la clôture de caisse et le ticket Z, l'e-reporting, la réception des factures, l'accusé de réception d'une rétractation, la consultation et le téléchargement de tout document, registre et journal, et de ce qu'une baisse laisse lisible (voir « Abonnements · formules », « Baisser n'efface rien »), l'export complet,"),
    CL + "S126",
)

T["A87"] = "  - La société résilie à tout moment, en ligne, sans frais ni préavis : le propriétaire seul, la double authentification redemandée, le nom de la société retapé ; payée chaque mois, la résiliation prend effet à la fin du jour qu'il choisit, aujourd'hui ou plus tard, les jours comptés s'arrêtant ce jour-là, et la dernière facture part le 1er du mois suivant ; payée à l'année, elle prend effet à la fin de l'année payée, tout restant ouvert jusque-là, ou plus tôt, au jour qu'il choisit, sans remboursement des jours qui restent ; une résiliation à venir s'annule jusqu'à sa date ; un e-mail la confirme, avec la date de fin et ses effets ; l'export complet se demande à tout moment ; le départ (« Effacer maintenant » ou « Garder jusqu'aux délais légaux », voir « Données personnelles », « Départ ») ne s'ouvre qu'une fois la résiliation prise effet (décision de Claude du 13/12/2026 ; date d'effet : décision de Claude, option recommandée, 13/12/2026 ; à l'année : décision de l'éditeur du 17/12/2026 ; décision de Claude, option recommandée, 19/12/2026, QM179 ; " + CL + "S100, question posée à l'éditeur)."

T["A90"] = "  - Réactivation : une société résiliée et non effacée, ou suspendue pour impayé une fois le reste dû des factures échues payé, reprend son abonnement le jour même, dans la formule, avec les comptes et le nombre de factures qu'elle avait le dernier jour compté, payés chaque mois, au prix de la formule datée en vigueur ce jour-là, ses établissements ouverts comptés dès ce jour ; une société suspendue pour impayé à l'année reprend son année payée, sans la prolonger ; une société révoquée ou effacée, jamais (« Une société révoquée ne se réactive pas. », « Une société effacée ne se réactive pas : inscrivez-la de nouveau. ») : une nouvelle inscription du même SIREN crée une autre société (voir « Inscription et vérification de la société », « Vérification de la société ») (décision de Claude du 13/12/2026 ; décision de Claude, option recommandée, 19/12/2026, QM180 ; " + CL + "S094, question posée à l'éditeur ; reste dû des factures échues : " + CL + "S182)."

T["A101"] = "- La tâche de facturation du mois lit aussi, une société à la fois, le compte des factures de chacun de ses établissements et de la société, par jour, le nombre de ses comptes comptés par jour, les jours où la société ou chacun de ses établissements est suspendu par l'éditeur, avec le motif, et, pour un cabinet d'expertise comptable, les dates de début et de fin de ses liens avec des clients, sans rien lire d'un client, jamais une facture ni un compte (décision de Claude, option recommandée, 14/12/2026 ; comptes et factures reçues : décision de Claude, option recommandée, 19/12/2026, QM155, QM160 ; " + CL + "S127)."

T["A104"] = "- La page publique des abonnements ne lit que les formules publiques, en vigueur et à venir, jamais une formule propre à une société ni aucune donnée d'une société (décision de Claude du 13/12/2026 ; " + CL + "S128)."

fin106 = " Les lignes de « Abonnements · formules » qui disent remplacer une ligne d'ici la remplacent : la ligne remplacée reste écrite, mais ne vaut plus."
T["A106"] = mention(sans(A[106], fin106).replace("(abonnements-formules.md) (décision", "(abonnements-formules.md), chaque règle se lisant dans un seul des deux fichiers (décision"), CL + "S173")
assert "chaque règle se lisant" in T["A106"]

# abonnements-formules.md ----------------------------------------------------

T["F15"] = "Décisions de l'éditeur sur les quatre formules, leurs fonctions, leurs options, le forfait, le compte des factures, le changement de formule et le paiement à l'année ; elles s'appliquent à tout le code et se lisent avec « Abonnements » (abonnements.md), qui garde l'abonnement et sa formule, les jours comptés, les factures de PILIQI et leur TVA, le paiement, l'impayé et la suspension, la résiliation, la réactivation, le changement de prix et les lectures permises ; chaque règle des abonnements se lit dans un seul des deux fichiers ; une nouvelle décision de ce thème s'ajoute ici, courte et claire (" + CL + "S173)."

T["F21"] = mention(sans(F[21], " Elle remplace abonnements.md l. 25 et l. 26."), "plusieurs formules, de la formule de base à la formule complète : décision de l'éditeur du 14/12/2026 ; " + CL + "S106")

debut22fin = "; une fonction qu'aucune ligne ci-dessous ne range est dans chaque formule (décision de l'éditeur du 16/12/2026 et décision de l'éditeur du 17/12/2026 ; relances : décision de Claude, option recommandée, 19/12/2026, QM157)."
assert F[22].endswith(debut22fin)
T["F22"] = F[22][: -len(debut22fin)] + "; une fonction qu'aucune ligne ci-dessous ne range est dans chaque formule ; les cumuls de la franchise en base, leurs alertes, la certification et les déclarations de dépassement, la liste des documents émis en franchise après la date de fin, le rythme de la CA3 et son alerte font partie des réglages fiscaux et sont dans chaque formule : ils se lisent dans l'espace de la société par le propriétaire et l'administrateur qui peut modifier les réglages fiscaux, même sans la page « TVA » (décision de l'éditeur du 16/12/2026 et décision de l'éditeur du 17/12/2026 ; relances : décision de Claude, option recommandée, 19/12/2026, QM157 ; réglages fiscaux : " + CL + "S141)."

assert "CA3 préparée et déposée par la société)" in F[24]
T["F24"] = mention(F[24].replace("CA3 préparée et déposée par la société)", "CA3 déposée par la société hors de PILIQI, puis notée (voir « Déclaration de TVA », « CA3 notée »))"), CL + "S046")

T["F26"] = "- Sur l'écran de choix, la formule active est la formule proposée : la moins chère, parmi celle choisie et celles du dessus, qui a tout ce qui est coché dans « Ce qu'il vous faut » ; à prix égal, la plus haute ; une case que contient la formule active se colore en vert sans se cocher (décision de l'éditeur du 16/12/2026 et décision de l'éditeur du 17/12/2026 ; " + CL + "S174)."
assert F[26].startswith("- Formule active : la moins chère, parmi celle choisie et celles du dessus, qui a tout ce qui est coché dans « Ce qu'il vous faut » ; à prix égal, la plus haute ; une case que contient la formule active se colore en vert sans se cocher (décision de l'éditeur du 16/12/2026 et décision de l'éditeur du 17/12/2026)")

T["F27"] = "- Options, au même prix dans chaque formule : chaque établissement ouvert en plus de celui compris, 20 € HT par mois ; chaque compte en plus des comptes compris, 5 € HT par mois ; les factures en plus, par 10, de 30 à 490 par mois, 0,20 € HT chacune, un nombre tapé entre deux dizaines montant à la dizaine du dessus : 30 à 490 est le nombre de factures choisi par mois, les 20 comprises dedans, et chaque facture au-dessus des 20 comprises coûte 0,20 € HT par mois (30 factures font 10 en plus, soit 2,00 € HT ; 490 factures font 470 en plus, soit 94,00 € HT) ; chaque facture au-delà du nombre choisi, 20 sans l'option, 0,30 € HT, comptée à la fin du mois ; 500 factures ou plus par mois : sur devis, un nombre tapé au-dessus de 490 ouvrant « Demander un devis » (décision de l'éditeur du 16/12/2026 et décision de l'éditeur du 17/12/2026 ; nombre choisi : " + CL + "S097, question posée à l'éditeur ; " + CL + "S108)."
assert F[27].startswith("- Options, au même prix dans chaque formule : chaque établissement ouvert en plus de celui compris, 20 € HT par mois ; chaque compte en plus des comptes compris, 5 € HT par mois ; les factures en plus, par 10, de 30 à 490 par mois, 0,20 € HT chacune, un nombre tapé entre deux dizaines montant à la dizaine du dessus ; chaque facture au-delà du nombre choisi, 20 sans l'option, 0,30 € HT, comptée à la fin du mois ; 500 factures ou plus par mois : sur devis")

T["F29"] = "- Établissements du forfait : les établissements ouverts ; en ouvrir ou en rouvrir un l'ajoute le jour même, sans rien bloquer ; l'établissement compris se fixe chaque jour : c'est le siège s'il a été dans une période d'activité ce jour-là et n'était pas suspendu par l'éditeur, sinon l'établissement ouvert et non suspendu le plus ancien par sa date de création dans PILIQI ; un établissement en plus ne se paie que les jours où il n'est pas l'établissement compris (décision de Claude, option recommandée, 19/12/2026, QM159, QM158 ; " + CL + "S136)."
assert F[29] == "- Établissements du forfait : les établissements ouverts ; en ouvrir ou en rouvrir un l'ajoute le jour même, sans rien bloquer ; l'établissement compris est celui du siège s'il est ouvert, sinon le plus ancien établissement ouvert (décision de Claude, option recommandée, 19/12/2026, QM159, QM158)."

debut30 = "- Comptes du forfait : le propriétaire et chaque membre non retiré, actif ou suspendu, avec ou sans e-mail, une fois pour toute la société ;"
assert F[30].startswith(debut30)
T["F30"] = mention(F[30].replace(debut30, "- Comptes du forfait : le propriétaire et chaque compte de la société non retiré, actif ou suspendu (administrateur, responsable, vendeur, observateur, et membre du cabinet pour un cabinet), avec ou sans e-mail ; chaque compte compte une fois pour toute la société, même s'il a accès à plusieurs établissements, et une personne qui a deux comptes compte deux fois ;"), CL + "S138, question posée à l'éditeur")
T["F30b"] = "- Les comptes de membre d'un établissement cédé ou fermé pour cessation ne comptent plus dès le lendemain de sa fermeture ; ceux d'un établissement fermé temporairement comptent ; la création d'un compte ne montre aucun prix et ne se bloque jamais ; quand elle dépasse les comptes compris, le propriétaire en est prévenu dans sa cloche et dans l'« À faire » de l'espace de la société : « Un compte de plus : [n] comptes, dont [m] en plus de ceux compris. » (" + CL + "S138, question posée à l'éditeur)."

ancien31 = sans(F[31], " Elle remplace abonnements.md l. 27.")
assert "ni les factures de PILIQI ; le compte ne baisse jamais (" in ancien31
T["F31"] = mention(ancien31.replace("ni les factures de PILIQI ; le compte ne baisse jamais (", "ni les factures de PILIQI, ni une facture émise ou reçue un jour où la société est suspendue ou résiliée, ou un jour qui ne compte pas pour la formule (voir « Abonnements », « Jour compté ») ; le compte ne baisse jamais ("), CL + "S107, S137")

T["F32"] = mention(sans(F[32], " Elle remplace abonnements.md l. 29."), CL + "S109")

ancien33 = sans(F[33], " Elle remplace abonnements.md l. 30.")
vieux33 = "le disent au propriétaire et à l'administrateur qui a accès à tous les établissements, et à eux seuls, avec « Prendre plus de factures » ; rien n'attend de confirmation"
assert vieux33 in ancien33
T["F33"] = mention(ancien33.replace(vieux33, "le disent au propriétaire, avec « Prendre plus de factures », et à l'administrateur qui a accès à tous les établissements, sans bouton, avec « Seul le propriétaire change la formule et les options. », et à eux seuls ; rien n'attend de confirmation"), CL + "S110, S098")

ancien34 = sans(F[34], " Elle remplace abonnements.md l. 31.")
assert "« Changer votre formule et vos options », comme il résilie (voir « Paiement ») :" in ancien34
T["F34"] = mention(ancien34.replace("« Changer votre formule et vos options », comme il résilie (voir « Paiement ») :", "« Changer votre formule et vos options », avec les gardes dites ci-dessous (« Changer la formule, les options, le nombre de factures ») :"), CL + "S111, S131")
T["F34b"] = "- Changer la formule, les options, le nombre de factures ou le paiement (chaque mois ou à l'année), et annuler une baisse à venir : le propriétaire seul, la double authentification redemandée même sur un appareil de confiance, jamais depuis un poste reconnu, sans nom retapé ; chaque geste porte son jeton, s'inscrit au journal d'audit de la société avec l'avant et l'après, et un e-mail le confirme au propriétaire (" + CL + "S131)."

ancien35 = sans(F[35], " Elle remplace abonnements.md l. 32.")
vieux35 = "la comptabilité passe en lecture seule, l'exercice devenant « Tenue hors de PILIQI par mon expert-comptable » ; le lien du cabinet finit le jour de la baisse, avec la copie des échanges"
assert vieux35 in ancien35
T["F35"] = mention(ancien35.replace(vieux35, "la comptabilité générale passe en lecture seule : les écritures générées depuis les documents continuent et s'exportent au format du FEC, double authentification redemandée ; sont refusés l'écriture saisie, le lettrage, le rapprochement, les immobilisations, la clôture, les comptes annuels, la liasse et le FEC conforme ; les exercices et les mois tenus avant la baisse se lisent et se téléchargent ; l'exercice en cours devient « Tenue hors de PILIQI par mon expert-comptable » le jour où la baisse prend effet ; le lien du cabinet finit le jour où la baisse prend effet, avec la copie des échanges"), CL + "S112, S066, S140")
T["F35b"] = "- La fin du lien ou de la déclaration par une baisse se fait dans la transaction de la tâche qui applique la baisse, à 00:00 du jour où elle prend effet, au calendrier du siège de la société, avec tous les effets d'une fin décidée du côté du client (copie des échanges, téléchargements « Expiré », comptes de la déclaration retirés, événement du journal des établissements, journaux d'audit, message au cabinet) ; la confirmation de la baisse le dit : « Le lien avec [cabinet] prendra fin le JJ/MM/AAAA. » ; annuler la baisse avant ce jour garde le lien (" + CL + "S140)."
T["F35c"] = "- Revenir à la Complète ne fait revivre ni lien, ni déclaration, ni tenue : un nouveau lien naît d'une invitation, d'une demande ou d'une déclaration, relie le dossier existant du cabinet et part de pièces « À traiter », hors celles des exercices clos ; un exercice passé « Tenue hors de PILIQI » par la baisse le reste jusqu'à sa clôture (" + CL + "S207)."

T["F36"] = mention(sans(F[36], " Elle remplace abonnements.md l. 33."), CL + "S113")

# Lignes d'abonnements.md rangées ici, texte gardé, retrait seul changé
assert A[34].startswith("    - « Lien ouvert le … »")
assert A[35].startswith("    - L'API n'est dans aucune formule")
T["F_lien"] = A[34][4:]
T["F_api"] = A[35][4:]

T["F37"] = mention(sans(F[37], " Elle remplace abonnements.md l. 36."), CL + "S114")

ancien39 = sans(F[39], " Elle remplace abonnements.md l. 38.")
vieux39 = "baisser ou résilier prend effet à la fin de l'année payée, tout restant ouvert jusque-là ;"
assert vieux39 in ancien39
T["F39"] = mention(ancien39.replace(vieux39, "baisser ou résilier prend effet à la fin de l'année payée, tout restant ouvert jusque-là, la résiliation pouvant prendre effet plus tôt, au jour que choisit le propriétaire, sans remboursement (voir « Abonnements », « La société résilie à tout moment ») ;"), CL + "S116 ; résiliation plus tôt : " + CL + "S100, question posée à l'éditeur")

assert "annoncée trente jours avant au propriétaire" in F[40]
T["F40"] = mention(F[40].replace("annoncée trente jours avant au propriétaire", "annoncée un mois au moins avant, au même quantième, au propriétaire"), CL + "S160")

T["F41b"] = "- À l'année, l'abonnement paie pour l'année le plus grand nombre de comptes en plus et d'établissements en plus atteint : un compte créé ou un établissement ouvert qui ne dépasse pas ce nombre ne fait aucune facture, seul un dépassement faisant la facture d'une hausse ; choisi avant la validation, le paiement à l'année commence le jour de la validation (sa facture : voir « Abonnements », « L'éditeur émet les factures de PILIQI ») ; toute autre année commence un 1er du mois ; l'année payée finit la veille du même quantième douze mois plus tard, et ses jours (365 ou 366) sont ceux du calcul d'une hausse (" + CL + "S139)."

assert "fonctions de la formule active, comme" in F[42]
T["F42"] = mention(F[42].replace("fonctions de la formule active, comme", "fonctions de la formule de l'abonnement en vigueur ce jour-là, comme"), CL + "S174")
T["F42b"] = "- Chaque route, chaque action et chaque tâche d'une fonction lit la formule de la société en vigueur ce jour-là, dans la transaction de son écriture : hors formule, une page rend « Cette fonction est dans la formule [nom]. », le propriétaire y voyant aussi « Changer votre formule et vos options » ; un geste hors formule est refusé avec le même message, sans rien écrire ; une tâche en file s'arrête sans rien envoyer ; ce qu'une baisse laisse lisible reste ouvert en lecture ; les autorisations d'une fonction hors formule restent enregistrées, sans effet, la fenêtre des autorisations les montrant grisées, « Hors de votre formule », et elles reprennent effet à la hausse (" + CL + "S132)."

T["F50"] = mention(sans(F[50], " Elle remplace abonnements.md l. 41."), CL + "S117")

ancien51 = sans(F[51], " Elle remplace abonnements.md l. 42.")
vieux51 = "une société invitée par son cabinet qui choisit moins garde l'invitation « En attente » chez lui, sans la raison, jusqu'à ce qu'elle prenne la Complète ("
assert vieux51 in ancien51
T["F51"] = mention(ancien51.replace(vieux51, "une société invitée par son cabinet qui choisit une autre formule sur la page de son invitation est validée sans lien, son invitation « En attente », sans expiration, le cabinet la voyant « En attente », sans la raison, jusqu'à ce qu'elle prenne la Complète, qui fait naître le lien, ou que l'invitation prenne fin (voir « Cabinets d'expertise comptable », « Sur la page de son invitation ») ("), CL + "S117, S095")
T["F51b"] = "- La suspension et la résiliation ne sont pas une baisse : le lien ou la déclaration qui dure continue en lecture (voir « Le cabinet hors des établissements ») ; une société résiliée ne déclare plus, ne désigne plus et n'accepte plus de demande ; une société hors de la Complète qui reçoit une demande de rattachement ou veut désigner un cabinet voit « Le lien avec un cabinet est dans la Complète. » et « Passer à la Complète » ; la demande reste ouverte pendant son délai (" + CL + "S184)."

ancien60 = F[60]
vieux60 = "quand l'arrêt ou la suspension vient de l'éditeur sans faute de la société, il rembourse par un avoir les jours entiers payés et non servis ;"
assert vieux60 in ancien60
T["F60"] = mention(ancien60.replace(vieux60, "quand l'arrêt vient de l'éditeur sans faute de la société, il rembourse par un avoir les jours entiers payés et non servis, et une suspension par l'éditeur se rembourse comme le dit « Abonnements » (« suspension par l'éditeur, de la société ») ;"), CL + "S103, question posée à l'éditeur")

assert "d'ici là, la société garde sa formule, au plus 490 factures en plus, et chaque" in F[64]
T["F64"] = mention(F[64].replace("au plus 490 factures en plus, et chaque", "au plus 490 factures choisies par mois, et chaque"), CL + "S097, question posée à l'éditeur")

# ---------------------------------------------------------------------------
# Plan des nouveaux fichiers
#   ("k", fichier, n)                     ligne gardée telle quelle
#   ("r", cle, (fichier, n) ou None, S, disparait)   ligne réécrite (à la place de l'ancienne)
#   ("n", cle, S)                         ligne nouvelle sans ancienne
# ---------------------------------------------------------------------------

def k(f, a, b=None):
    b = a if b is None else b
    return [("k", f, n) for n in range(a, b + 1)]


PLAN_A = []
PLAN_A += k(FA, 1, 14)
PLAN_A += [("r", "A15", (FA, 15), ["S104"], "Q24.1 ouverte, le « prix fictif »")]
PLAN_A += k(FA, 16, 18)
PLAN_A += [("r", "A19", (FA, 19), ["S104"], "« et la formule et son prix sont sa décision » (les formules sont décidées, Q24.1 close)")]
PLAN_A += [("r", "A20", (FA, 20), ["S096"], "« l'abonnement d'un établissement » (le premier établissement ouvert est compris dans la formule) ; « une société sans établissement […] ne sont jamais facturées » devient « ne paie rien un jour où aucun de ses établissements n'est ouvert »")]
PLAN_A += k(FA, 21, 23)
PLAN_A += [("r", "A24", (FA, 24), ["S105", "S253"], "le prix « par établissement compté », les « limites », « Q24.1, ouverte », « une autre ligne de prix (part de la société, option) ne naît qu'avec la formule acceptée »")]
PLAN_A += [("r", "A37", (FA, 37), ["S115"], "« une nouvelle limite ou un nouveau supplément », « une limite plus basse ou un supplément plus haut est une hausse »")]
PLAN_A += [("r", "A39", (FA, 39), ["S096"], "« un jour compte pour un établissement » : le jour compté se dit pour un établissement en plus et pour la formule, les comptes et les factures en plus ; « un jour où la société est suspendue ne compte pas » souffre l'exception de la suspension par l'éditeur pour faute (S103)")]
PLAN_A += [("n", "A39a", ["S096"]), ("n", "A39b", ["S096"]), ("n", "A39c", ["S096"]), ("n", "A39d", ["S096"])]
PLAN_A += [("r", "A40", (FA, 40), ["S103"], "« Un jour où un seul établissement est suspendu par l'éditeur ne compte pas pour lui » ne vaut plus que pour un motif qui n'est pas une faute")]
PLAN_A += k(FA, 43, 43)
PLAN_A += [("r", "A44", (FA, 44), ["S118"], "le prix « HT et TTC par établissement et par mois »")]
PLAN_A += [("r", "A45", (FA, 45), ["S119"], "le prix unique d'un établissement")]
PLAN_A += k(FA, 46, 52)
PLAN_A += [("r", "A53", (FA, 53), ["S120"], "« pour les jours comptés du mois écoulé » seuls, et la facture unique par mois")]
PLAN_A += [("n", "A53a", ["S120"]), ("n", "A53b", ["S120", "S139"])]
PLAN_A += [("r", "A54", (FA, 54), ["S121", "S136"], "« une ligne par établissement compté » au prix de la formule ; « un jour sous deux formules compte à la formule de ce jour, sur sa ligne » (voir « Un mois où la formule a changé »)")]
PLAN_A += [("r", "A55", (FA, 55), ["S122"], "« le supplément s'imprime sous elle, avec le nombre de factures au-delà et le plafond appliqué, à la TVA de son territoire »")]
PLAN_A += k(FA, 56, 57)
PLAN_A += [("r", "A58", (FA, 58), ["S123"], "« une facture émise en retard reporte son échéance d'autant », dit désormais par « le quatorzième jour après son envoi s'il tombe plus tard »")]
PLAN_A += k(FA, 59, 59)
PLAN_A += [("r", "A60", (FA, 60), ["S124"], "la TVA de chaque ligne au territoire de l'établissement compté")]
PLAN_A += k(FA, 61, 62)
PLAN_A += [("r", "A63", (FA, 63), ["S125"], "l'import en charge dans toute formule")]
PLAN_A += k(FA, 64, 78)
PLAN_A += [("r", "A79", (FA, 79), ["S182"], "")]
PLAN_A += k(FA, 80, 82)
PLAN_A += [("r", "A83", (FA, 83), ["S126"], "« ni une limite de formule »")]
PLAN_A += k(FA, 84, 86)
PLAN_A += [("r", "A87", (FA, 87), ["S100"], "« puis le départ » sans date : le départ ne s'ouvre qu'une fois la résiliation prise effet")]
PLAN_A += k(FA, 88, 89)
PLAN_A += [("r", "A90", (FA, 90), ["S094", "S182"], "la reprise sans formule précisée")]
PLAN_A += k(FA, 91, 100)
PLAN_A += [("r", "A101", (FA, 101), ["S127"], "le seul compte par établissement")]
PLAN_A += k(FA, 102, 103)
PLAN_A += [("r", "A104", (FA, 104), ["S128"], "")]
PLAN_A += k(FA, 105, 105)
PLAN_A += [("r", "A106", (FA, 106), ["S173"], "« Les lignes de « Abonnements · formules » qui disent remplacer une ligne d'ici la remplacent : la ligne remplacée reste écrite, mais ne vaut plus. »")]

PLAN_F = []
PLAN_F += k(FF, 1, 14)
PLAN_F += [("r", "F15", (FF, 15), ["S173"], "« abonnements.md garde l'abonnement, les factures de PILIQI, le paiement, l'impayé, la résiliation et les lectures permises », complété par ce qu'il garde après le partage")]
PLAN_F += k(FF, 16, 16)
PLAN_F += k(FF, 19, 20)
PLAN_F += [("r", "F21", (FF, 21), ["S106"], "« Elle remplace abonnements.md l. 25 et l. 26. »")]
PLAN_F += [("r", "F22", (FF, 22), ["S141"], "")]
PLAN_F += k(FF, 23, 23)
PLAN_F += [("r", "F24", (FF, 24), ["S046"], "« CA3 préparée et déposée par la société »")]
PLAN_F += k(FF, 25, 25)
PLAN_F += [("r", "F36", (FF, 36), ["S113"], "« Elle remplace abonnements.md l. 33. »")]
PLAN_F += [("r", "F_lien", (FA, 34), ["S173"], "")]
PLAN_F += [("r", "F_api", (FA, 35), ["S173"], "")]
PLAN_F += [("r", "F50", (FF, 50), ["S117"], "« Elle remplace abonnements.md l. 41. »")]
PLAN_F += [("r", "F51", (FF, 51), ["S117", "S095"], "« garde l'invitation « En attente » chez lui […] jusqu'à ce qu'elle prenne la Complète » sans expiration ni parcours (le parcours est dans « Cabinets d'expertise comptable ») ; « Elle remplace abonnements.md l. 42. »")]
PLAN_F += [("n", "F51b", ["S184"])]
PLAN_F += [("r", "F42", (FF, 42), ["S174"], "« formule active »")]
PLAN_F += [("n", "F42b", ["S132"])]
PLAN_F += [("r", "F26", (FF, 26), ["S174"], "")]
PLAN_F += [("r", "F27", (FF, 27), ["S097", "S108"], "« Elle remplace abonnements.md l. 28. »")]
PLAN_F += [("r", "F64", (FF, 64), ["S097"], "« au plus 490 factures en plus »")]
PLAN_F += k(FF, 28, 28)
PLAN_F += [("r", "F29", (FF, 29), ["S136"], "« l'établissement compris est celui du siège s'il est ouvert, sinon le plus ancien établissement ouvert », précisé jour par jour")]
PLAN_F += [("r", "F30", (FF, 30), ["S138"], "« chaque membre non retiré » (les administrateurs comptent aussi) ; « une fois pour toute la société » précisé : une personne qui a deux comptes compte deux fois")]
PLAN_F += [("n", "F30b", ["S138"])]
PLAN_F += [("r", "F31", (FF, 31), ["S107", "S137"], "« Elle remplace abonnements.md l. 27. »")]
PLAN_F += [("r", "F32", (FF, 32), ["S109"], "« Elle remplace abonnements.md l. 29. »")]
PLAN_F += [("r", "F33", (FF, 33), ["S110", "S098"], "« Prendre plus de factures » montré à l'administrateur ; « Elle remplace abonnements.md l. 30. »")]
PLAN_F += [("r", "F34", (FF, 34), ["S111", "S131"], "« comme il résilie (voir « Paiement ») » (le nom de la société retapé ne se demande pas) ; « Elle remplace abonnements.md l. 31. »")]
PLAN_F += [("n", "F34b", ["S131"])]
PLAN_F += [("r", "F35", (FF, 35), ["S112", "S066", "S140"], "« le lien du cabinet finit le jour de la baisse » (il finit le jour où la baisse prend effet) ; « Elle remplace abonnements.md l. 32. »")]
PLAN_F += [("n", "F35b", ["S140"]), ("n", "F35c", ["S207"])]
PLAN_F += [("r", "F37", (FF, 37), ["S114"], "« Elle remplace abonnements.md l. 36. »")]
PLAN_F += [("r", "F39", (FF, 39), ["S116", "S100"], "« Elle remplace abonnements.md l. 38. »")]
PLAN_F += [("r", "F40", (FF, 40), ["S160"], "« trente jours avant »")]
PLAN_F += k(FF, 41, 41)
PLAN_F += [("n", "F41b", ["S139"])]
PLAN_F += [("r", "F60", (FF, 60), ["S103"], "« ou la suspension » dans le remboursement sans faute, dit désormais dans « Abonnements » avec le motif de faute")]
PLAN_F += k(FF, 62, 62)

# Lignes supprimées : (fichier, n) -> (S, clé de la ligne qui reprend leur texte ou None, disparait)
SUPP = {
    (FA, 25): (["S106"], "F21", "les formules à construire par Claude d'après les logiciels comparables, la base « avec des limites (exemple de l'éditeur : 15 € par mois et 50 factures) », soumises à Q24.1 ; sa mention (décision de l'éditeur du 14/12/2026) passe sur la ligne des quatre formules"),
    (FA, 26): (["S106"], "F21", "la Légère (15 €, 50 factures), l'Étendue à 29 € et 300 factures, la Complète à 49 € sans limite, le prix par établissement compté, « l'API et le paiement en ligne compris si l'éditeur les accepte »"),
    (FA, 27): (["S107"], "F31", "le compte par établissement ; l'exclusion des factures d'acompte"),
    (FA, 28): (["S108"], "F27", "le supplément de 0,20 € HT par facture au-delà de la limite (désormais 0,30 € HT) ; le plafond « sans que ce mois coûte jamais plus que ses jours comptés et ses factures dans une seule formule plus haute que la plus basse du mois » (décision de Claude du 14/12/2026), remplacé par la décision de l'éditeur des 16 et 17/12/2026"),
    (FA, 29): (["S109"], "F32", "le seul compte par établissement"),
    (FA, 30): (["S110"], "F33", "« par établissement » dans l'e-mail par seuil"),
    (FA, 31): (["S111"], "F34", "« la Légère sans choix » ; « descendre à la fin du jour qu'il choisit »"),
    (FA, 32): (["S112"], "F35", "« les jetons de l'API se suspendent »"),
    (FA, 33): (["S113"], "F36", "« Lien ouvert le … » et les indemnités kilométriques dans chaque formule"),
    (FA, 36): (["S114"], "F37", "« la limite et le supplément »"),
    (FA, 38): (["S116"], "F39", "« Aucune remise à l'année : PILIQI facture chaque mois les jours comptés »"),
    (FA, 41): (["S117"], "F50", "« une ligne « Espace du cabinet » au prix d'un établissement de sa formule »"),
    (FA, 42): (["S117"], "F51", "« chacune a toutes ses fonctions » pour un cabinet lié ou un expert-comptable déclaré, qui ne sont que dans la Complète ; « la formule d'une société ne change jamais ce que lisent ou font son cabinet lié et son expert-comptable déclaré » ne vaut plus que dans la Complète"),
    (FF, 17): (["S173"], None, "le mécanisme « la ligne remplacée reste écrite, pour que ses renvois ne bougent pas, mais elle ne vaut plus » (décision de Claude du 19/12/2026) : chaque ligne remplacée est réécrite à sa place"),
    (FF, 18): (["S173"], None, ""),
    (FF, 38): (["S115"], "A37", ""),
    (FF, 43): (["S173"], None, ""),
    (FF, 44): (["S173"], None, "le titre « Ce qui change dans « Abonnements », « Cabinets » et « Activités et limites » » : ses lignes sont rangées à leur place, dans l'un des deux fichiers"),
    (FF, 45): (["S173"], None, ""),
    (FF, 46): (["S104"], "A15", ""),
    (FF, 47): (["S096"], "A20", "« chaque mois, abonnements.md l. 20 s'applique telle quelle »"),
    (FF, 48): (["S105"], "A24", ""),
    (FF, 49): (["S096"], "A39d", "« pour la formule, les comptes et les factures, un jour compte quand la société n'est ni suspendue ni résiliée » : il faut aussi un établissement ouvert ce jour-là (ou, pour un cabinet, un lien actif)"),
    (FF, 52): (["S118"], "A44", ""),
    (FF, 53): (["S120"], "A53a", ""),
    (FF, 54): (["S120"], "A53b", ""),
    (FF, 55): (["S121"], "A54", ""),
    (FF, 56): (["S122"], "A55", ""),
    (FF, 57): (["S123"], "A58", ""),
    (FF, 58): (["S124"], "A60", ""),
    (FF, 59): (["S125"], "A63", ""),
    (FF, 61): (["S100"], "A87", "« d'ici là, l'export et le départ se font quand le propriétaire veut » : l'export se demande à tout moment, le départ ne s'ouvre qu'une fois la résiliation prise effet ; à l'année, la résiliation peut prendre effet plus tôt, au jour choisi"),
    (FF, 63): (["S094"], "A90", ""),
    (FF, 65): (["S127"], "A101", ""),
    (FF, 66): (["S129", "S095"], "F51", "rien : la ligne redisait la ligne du cabinet lié dans la Complète et celle de la formule d'un cabinet ; l'abonnement d'un cabinet s'écrit dans cabinets.md, « L'abonnement d'un cabinet » (S129, autre groupe)"),
    (FF, 67): (["S130"], None, "rien : la règle passe dans activites-et-limites.md, « Ce qu'a tout établissement, sans case », réécrite par S130 (autre groupe), avec sa mention (décision de l'éditeur du 16/12/2026)"),
}


def construire(plan, dest):
    lignes = []
    pos = {}
    sources = {}
    for item in plan:
        if item[0] == "k":
            _, f, n = item
            lignes.append(OLD[f][n])
            sources[(f, n)] = ("inchangée" if f == dest else "déplacée", len(lignes), [], "")
        elif item[0] == "r":
            _, cle, src, S, disp = item
            lignes.append(T[cle])
            pos[cle] = (dest, len(lignes))
            if src is not None:
                sources[src] = ("réécrite", len(lignes), S, disp)
        else:
            _, cle, S = item
            lignes.append(T[cle])
            pos[cle] = (dest, len(lignes))
            sources[("nouvelle", cle)] = ("nouvelle", len(lignes), S, "")
    return lignes, pos, sources


LA, POS_A, SRC_A = construire(PLAN_A, FA)
LF, POS_F, SRC_F = construire(PLAN_F, FF)
POS = {}
POS.update(POS_A)
POS.update(POS_F)

for nom, lignes in ((FA, LA), (FF, LF)):
    with open(os.path.join(OUT, nom), "w", encoding="utf-8") as f:
        f.write("\n".join(lignes) + "\n")

# Journaux
TOUT_SRC = {}
for dest, srcs in ((FA, SRC_A), (FF, SRC_F)):
    for key, val in srcs.items():
        if key[0] == "nouvelle":
            continue
        assert key not in TOUT_SRC, key
        TOUT_SRC[key] = (dest,) + val

for nom, old in ((FA, A), (FF, F)):
    anciennes = []
    for n in sorted(old):
        key = (nom, n)
        if key in TOUT_SRC:
            dest, etat, ligne, S, disp = TOUT_SRC[key]
            assert key not in SUPP, key
            if etat == "inchangée":
                assert dest == nom
            anciennes.append({"ligne": n, "etat": etat, "nouvelle": f"{dest}:{ligne}", "S": S, "disparait": disp})
        else:
            assert key in SUPP, ("ligne sans sort", key)
            S, cle, disp = SUPP[key]
            nouvelle = None
            if cle is not None:
                d, l = POS[cle]
                nouvelle = f"{d}:{l}"
            anciennes.append({"ligne": n, "etat": "supprimée", "nouvelle": nouvelle, "S": S, "disparait": disp})
    srcs = SRC_A if nom == FA else SRC_F
    nouvelles = [{"nouvelle": f"{nom}:{v[1]}", "S": v[2]} for key, v in sorted(srcs.items(), key=lambda kv: kv[1][1]) if key[0] == "nouvelle"]
    with open(os.path.join(JOUR, nom + ".json"), "w", encoding="utf-8") as f:
        json.dump({"fichier": nom, "anciennes": anciennes, "nouvelles_sans_ancienne": nouvelles}, f, ensure_ascii=False, indent=1)
        f.write("\n")

# Contrôles
for (f, n) in SUPP:
    assert n in OLD[f], (f, n)
for nom, lignes in ((FA, LA), (FF, LF)):
    for i, l in enumerate(lignes, 1):
        assert " l. " not in l.replace("C. civ.", "").replace("ann. II", ""), (nom, i, l[:80])
        assert "Elle remplace" not in l and "Elle précise" not in l, (nom, i)
print("ok", len(LA), len(LF))

import sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/consolidation/groupeC')
from moteur import Plan, M

p = Plan('equipe-du-cabinet.md')

# l. 24 : « la fiche » définie (S235)
p.sub(24, [
    ("Il lit la fiche et la vigilance de tous les dossiers (registre, niveaux de risque, revues échues), et rien d'autre de ces dossiers.",
     "Il lit, de tous les dossiers, la fiche (dénomination, SIREN, état du lien, signataire) et la vigilance (registre, niveaux de risque, revues échues), et rien d'autre de ces dossiers " + M('S235') + "."),
], ['S235'])

# l. 25 : rôles en plus (S234)
p.sub(25, [
    ("gestionnaire de paie et juriste, qui s'y ajoutent, l'un, l'autre ou les deux.",
     "gestionnaire de paie et juriste, rôles en plus qu'un membre peut avoir, l'un, l'autre ou les deux, seuls ou avec l'un des cinq rôles ; seuls, ils n'ouvrent que la paie ou le juridique du dossier."),
    ("se cumule avec tout rôle de dossier.", "se cumule avec tout rôle de dossier " + M('S234') + "."),
], ['S234'], "« qui s'y ajoutent »")

# Signataire valable (S205, avec G4-64)
p.ajouter(26, "    - Un signataire est valable quand sa qualité est vérifiée et en cours et que son compte n'est ni suspendu ni retiré : pendant la suspension de son compte, rien ne part ni ne se note en son nom, et l'« À faire » du propriétaire du cabinet dit « [Dossier] n'a pas de signataire valable : désignez-en un. » " + M('S205') + ".", ['S205'])

# l. 30 : DSN notée, plus télétransmise (S195)
p.full(30, "    - Chaque télétransmission d'une CA3 et chaque note d'une DSN déposée hors de PILIQI se fait au titre de son mandat et enregistre son nom ; sans signataire valable, rien ne part ni ne se note, et une CA3 ne part qu'après l'accord du client " + M('S195') + ".",
       ['S195'], "« chaque dépôt de DSN » (la DSN ne part pas de PILIQI : elle se note)")

# l. 32 : « publication » devient la remise (S196)
p.sub(32, [
    ("ni visa, ni clôture, ni publication, ni signature ; le propriétaire en est prévenu dans son « À faire ».",
     "ni visa, ni clôture, ni remise des livrables, ni signature ; le propriétaire en est prévenu dans son « À faire » " + M('S196') + "."),
], ['S196'], "le mot « publication »")

# Dossier sans signataire : à qui va son « À faire » (S206)
p.ajouter(32, "    - Tant qu'un dossier n'a pas de signataire, chaque entrée de son « À faire » va au propriétaire du cabinet, en tête « Composez l'équipe de [dossier]. », jamais ce qu'il ne lit pas à son seul titre (un échange « Paie ») ; un rôle sans titulaire renvoie ses entrées au rôle au-dessus de lui (assistant, collaborateur comptable, chef de mission, signataire, puis propriétaire) " + M('S206') + ".", ['S206'])

# l. 34 et l. 35 : un seul geste, « Remettre au client » (S196)
p.full(34, "    - chef de mission (un au plus) : supervise, valide, vise au niveau 2, clôture les périodes, valide la CA3 et l'envoie au client pour accord, la télétransmet après cet accord, remet les livrables au client (« Remettre au client », un seul geste, qui copie chaque livrable dans la société et garde la date de sa première ouverture, voir « Production comptable du cabinet », « Livrables de fin d'exercice ») (décision de Claude du 13/12/2026) " + M('S196') + " ;",
       ['S196'], "« publie les livrables »")
p.supprimer(35, ['S196'], "la ligne qui renommait « Publier les livrables » en « Remettre au client » (son contenu et sa mention passent dans la ligne du chef de mission)", par=34)

# Groupes de rôles (S233)
p.ajouter(40, "  - Dans toutes les règles : « rôles qui lisent les pièces » et « rôles comptables » sont le signataire, le chef de mission, le collaborateur comptable, l'assistant et la consultation ; « rôles qui tiennent la comptabilité » sont les mêmes sans la consultation, chacun pour ses gestes ; « qui préparent la TVA » sont le signataire, le chef de mission et le collaborateur comptable ; le gestionnaire de paie et le juriste n'en sont pas " + M('S233') + ".", ['S233'])

# Rentabilité d'un dossier (S213)
p.ajouter(43, "    - La rentabilité d'un dossier, par mission et par exercice, est le rapport des honoraires HT facturés au dossier (factures moins avoirs de sa fiche client, dans ses établissements de facturation) aux heures saisies : « [n] € HT par heure », calculé à la lecture, sans aucun taux horaire ni salaire " + M('S213') + ".", ['S213'])

# Revues échues de la vigilance (S214)
p.ajouter(47, "    - Le propriétaire ou le responsable du dispositif fixe, dans les réglages du cabinet, le délai de revue de chaque niveau de risque, en mois, daté, en ajout seul ; chaque revue date la suivante ; une revue passée sa date est « échue » et entre à l'« À faire » du signataire et du responsable du dispositif ; PILIQI ne propose aucun délai par défaut " + M('S214') + ".", ['S214'])

# Établissement de facturation : historique (S209) et fiche client (S210)
p.ajouter(59, "    - Le dossier garde l'historique de ses établissements de facturation, en ajout seul (établissement, fiche client visée par (etablissement_id, client_id), date) ; changer d'établissement crée, dans la même transaction, la fiche client dans le nouvel établissement ou reprend celle qui y existe ; l'onglet « Mission » lit les factures de chaque ligne de l'historique, chacune filtrée par son établissement et sa fiche " + M('S209') + ".", ['S209'])
p.ajouter(59, "    - La fiche client d'un dossier se crée par le propriétaire du cabinet ou par un membre de l'équipe du dossier qui a, dans l'établissement de facturation, l'autorisation de créer un client ; la facture d'honoraires s'émet par un compte autorisé à vendre dans cet établissement, comme toute facture " + M('S210') + ".", ['S210'])

# l. 61 : art. 18 pour la seule mention du tableau (S226)
p.sub(61, [
    ("son titre suivi de la mention du tableau de l'Ordre de sa circonscription, le client,",
     "son titre suivi de la mention du tableau de l'Ordre de sa circonscription (ordonnance n° 45-2138, art. 18), le client,"),
    ("un champ vide se signale avant la signature (ordonnance n° 45-2138, art. 18 ; décret n° 2012-432, art. 151 ; norme professionnelle NP 2300, § 8 et A4).",
     "un champ vide se signale avant la signature (décret n° 2012-432, art. 151 ; norme professionnelle NP 2300, § 8 et A4) " + M('S226') + "."),
], ['S226'], "l'art. 18 de l'ordonnance cité pour tout le contenu de la lettre")

p.construire()

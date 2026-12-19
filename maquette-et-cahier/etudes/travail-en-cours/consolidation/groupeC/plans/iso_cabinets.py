import sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/consolidation/groupeC')
from moteur import Plan, M

p = Plan('isolation-cabinets.md')

# l. 19 : seuls les établissements que le lien ouvre (S189)
p.full(19, "    - la liste de ses clients liés (dénomination, SIREN, ville du siège, date du lien) et des seuls établissements que le lien de chacun ouvre (nom, code, ville, statut), jamais un établissement non choisi ni le nombre des établissements du client " + M('S189') + " ;",
       ['S189'], "la liste de tous les établissements d'un client lié")

# l. 23, 26, 27, 35 : « établissements que le lien ouvre » (S236)
p.sub(23, [
    ("la case et les établissements ouverts (tous, ou la sélection du lien)", "la case et les établissements que le lien ouvre (tous, ou la sélection du lien)"),
    ("ni la pièce d'identité d'un vendeur ;", "ni la pièce d'identité d'un vendeur " + M('S236') + " ;"),
], ['S236'])
p.sub(26, [
    ("l'état du stock à une date de chaque établissement ouvert (", "l'état du stock à une date de chaque établissement que le lien ouvre ("),
    ("jamais un brouillon (décision de Claude du 13/12/2026) ;", "jamais un brouillon (décision de Claude du 13/12/2026) " + M('S236') + " ;"),
], ['S236'])
p.sub(27, [
    ("des établissements ouverts situés dans un territoire de la TVA", "des établissements que le lien ouvre situés dans un territoire de la TVA"),
    ("lues dans les mêmes totaux par le lien actif (décision de Claude du 13/12/2026) ;", "lues dans les mêmes totaux par le lien actif (décision de Claude du 13/12/2026) " + M('S236') + " ;"),
], ['S236'])

# l. 28 : banque et sélection d'établissements (S190)
p.sub(28, [
    ("ses justificatifs déposés et ses factures électroniques reçues, pour les rôles comptables du dossier ;",
     "ses justificatifs déposés et ses factures électroniques reçues, pour les rôles comptables du dossier, la banque seulement quand le lien ouvre tous les établissements et, avec une sélection, un justificatif ou une facture électronique reçue seulement s'il vise un établissement qu'elle ouvre (voir « Cabinets d'expertise comptable ») ;"),
    ("hors les données personnelles des salariés ;", "hors les données personnelles des salariés " + M('S190') + " ;"),
], ['S190'])

# l. 29 et l. 30 : le lien visé par la clé à trois colonnes (S198)
p.sub(29, [
    ("chaque ligne visant le lien par (societe_id, lien_id),", "chaque ligne visant le lien par (societe_id, lien_id, cabinet_id),"),
    ("(décision de Claude, option recommandée, 13/12/2026) ;", "(décision de Claude, option recommandée, 13/12/2026) " + M('S198') + " ;"),
], ['S198'], "la clé (societe_id, lien_id) seule")
p.sub(30, [
    ("chaque écriture d'un compte du cabinet visant le lien par (societe_id, lien_id)", "chaque écriture d'un compte du cabinet visant le lien par (societe_id, lien_id, cabinet_id)"),
    ("(décision de l'éditeur du 12/12/2026) ;", "(décision de l'éditeur du 12/12/2026) " + M('S198') + " ;"),
], ['S198'], "la clé (societe_id, lien_id) seule")

p.sub(35, [
    ("par établissement ouvert et pour « Toute la société »", "par établissement que le lien ouvre et pour « Toute la société »"),
    ("par le lien actif (décision de Claude du 13/12/2026) ;", "par le lien actif (décision de Claude du 13/12/2026) " + M('S236') + " ;"),
], ['S236'])

# Table des invitations et des demandes de lien (S202)
p.ajouter(48, "  - Les invitations et demandes de lien sont une table du cabinet (`BelongsToSociete` sur le cabinet) : SIREN invité, `client_societe_id` quand ce SIREN est inscrit (nul sinon), sens, état, dates ; la société lit et répond aux siennes par une requête filtrée explicitement par `client_societe_id` égal à la société active, limitée aux colonnes de « Pour le propriétaire d'une société » ; au plus une demande ouverte par (cabinet, SIREN), par un index unique partiel " + M('S202') + ".", ['S202'])

# l. 53 : foyer fiscal jamais lu depuis la société (S185, cible corrigée)
p.full(53, "    - les données de paie, pour les seuls comptes que désigne « Comptes et équipe » ; jamais le foyer fiscal d'un dirigeant, dossier du cabinet sans lien avec la société (voir « Autres missions du cabinet ») " + M('S185') + " ;",
       ['S185'], "la lecture du foyer fiscal du dirigeant dans « Mon cabinet »")

# l. 54 : pièces de paie (S186)
p.full(54, "      - les pièces de paie ne se remettent pas comme un livrable : ce sont les lignes de la société que le cabinet dépose sous le partage « paie » (voir « Autres missions du cabinet »), lues dans « Rémunérations » par les comptes que désigne « Comptes et équipe », un administrateur d'une sélection pour les seuls établissements employeurs de sa portée ; un échange « Paie » et ses pièces jointes, qui peuvent viser tout établissement, ne se lisent que par le propriétaire et les comptes qui ont « Paie » et l'accès à tous les établissements (décision de Claude du 13/12/2026) " + M('S186') + " ;",
       ['S186'], "la pièce de paie « remise comme un livrable »")

# l. 57 : écritures du propriétaire dans le dossier (S238, S198, S192)
p.full(57, "    - le propriétaire y écrit dans le dossier de son cabinet lié, par le lien actif, ses messages et ses réponses aux demandes et aux questions du dossier, les comptes qui lisent la paie y lisant un échange « Paie » sans y écrire (voir « Échanges entre le comptable et la société ») : chaque ligne, table du cabinet, vise le dossier par (societe_id, dossier_id), le lien par (societe_id, lien_id, client_societe_id) et son auteur par (client_societe_id, user_id) de la société cliente (voir « Isolation des sociétés et des établissements, lectures permises hors portée », « Une ligne qui cite deux sociétés »), la base exigeant exactement un auteur, compte du cabinet ou compte de la société du lien ; ses dépôts, même à l'endroit d'une demande, sont des lignes de sa société sur le lien ; il n'y écrit rien d'autre du cabinet hors l'accord et la signature des deux lignes qui suivent, et n'en lit que ce que nomment les lignes de « Mon cabinet » (décision de Claude du 13/12/2026) " + M('S192', 'S198', 'S238') + " ;",
       ['S192', 'S198', 'S238'], "les clés (cabinet_id, dossier_id), (cabinet_id, lien_id) et (societe_id, user_id) de la société cliente ; les dépôts comme lignes du dossier du cabinet ; « il n'y lit […] rien d'autre du cabinet »")

# l. 58 et l. 59 : auteur visé par (client_societe_id, user_id) (S198)
p.sub(58, [
    ("l'auteur visé par (societe_id, user_id) (décision de Claude du 13/12/2026) ;", "l'auteur visé par (client_societe_id, user_id) (décision de Claude du 13/12/2026) " + M('S198') + " ;"),
], ['S198'], "la clé (societe_id, user_id)")
p.sub(59, [
    ("l'auteur visé par (societe_id, user_id),", "l'auteur visé par (client_societe_id, user_id),"),
    ("copiés dans la société comme un livrable remis (décision de Claude du 13/12/2026).", "copiés dans la société comme un livrable remis (décision de Claude du 13/12/2026) " + M('S198') + "."),
], ['S198'], "la clé (societe_id, user_id)")

# l. 74 : compte de paiement des impôts jamais modifié (S204)
p.sub(74, [
    ("comme la note d'un réglage fiscal commun (décision de Claude du 13/12/2026) ;",
     "comme la note d'un réglage fiscal commun (décision de Claude du 13/12/2026) ; un compte de paiement des impôts ne se modifie jamais : un changement crée un nouveau compte, avec un nouvel uuid, l'ancien restant, marqué « Retiré le JJ/MM/AAAA », en ajout seul ; la tâche du partenaire EDI refuse de télétransmettre si le compte de l'accord est retiré, l'accord tombant, avec « Le compte choisi pour le paiement a changé : donnez de nouveau votre accord. » dans l'« À faire » du propriétaire et du chef de mission " + M('S204') + " ;"),
], ['S204'])

p.construire()

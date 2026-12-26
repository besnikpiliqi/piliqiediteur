p = "faire_releve_C.py"
s = open(p, encoding="utf-8").read()
ajout = r'''
# ---------------- corrections apres relecture
def remplacer(fichier_fin, n, sorte=None, changement=None, raison=None, debut=None, fin="-", contient=None):
    trouves = [i for i, r in enumerate(lignes) if r[0].endswith(fichier_fin) and r[1] == n and (contient is None or contient in r[2])]
    assert len(trouves) == 1, (fichier_fin, n, contient, len(trouves))
    i = trouves[0]
    f_, n_, d_, so_, ch_, ra_, fi_ = lignes[i]
    lignes[i] = (f_, n_, d_ if debut is None else debut, sorte or so_, changement or ch_, raison or ra_, fi_ if fin == "-" else fin)

def retirer(fichier_fin, n):
    avant = len(lignes)
    lignes[:] = [r for r in lignes if not (r[0].endswith(fichier_fin) and r[1] == n)]
    assert len(lignes) == avant - 1, (fichier_fin, n)

IC, IE, IL = "isolation-cabinets.md", "isolation-espace-de-la-societe.md", "isolation-et-lectures.md"
remplacer(IC, 27, changement="Rien.", raison="Le déclaré note aussi le dépôt et le paiement du guichet unique (guichet-unique-oss.md l.69) et lit la même chose.")
remplacer(IC, 28, changement="Rien.", raison="Les partages valent aussi pour la déclaration ; la clé du dépôt vers sa demande est relevée à isolation-et-lectures l.46.")
remplacer(IC, 76, sorte=E, changement="Écrire ce message dans le fil et l'« À faire » par la table commune, pour le lien comme pour la déclaration.", raison="Le fil de PILIQI n'est prévu que dans le dossier du cabinet ; le déclaré n'a qu'une entrée « À faire » (cabinets.md l.67).")
remplacer(IC, 66, debut="le travail que l'expert-comptable déclaré", contient="rattachement d'une déclaration")
remplacer(IC, 58, debut="et sa ligne d'envoi", fin="se garde dix ans après son écriture", contient="chaque pièce jointe")
remplacer(IC, 69, debut="son PDF, son empreinte, sa nature", fin=None, changement="À trancher : attestation et lettre de mission restent propres au cabinet vérifié ; comptes annuels, plaquette, liasse et dépôt noté d'un exercice « Tenue dans PILIQI » se rangeraient une fois dans la société, comme ceux du déclaré.")
remplacer(IC, 70, debut="et pour une estimation ses montants", fin=None, changement="À trancher : ranger l'estimation, la note et le projet dans la société (comme la note du déclaré), la remise ne faisant qu'ouvrir leur lecture.")
remplacer(IC, 60, sorte=E, changement="À trancher : lettre de mission propre au cabinet (proche des honoraires, différence admise 2) ou offerte aussi au déclaré.", raison="La signature d'une lettre n'est pas nommée dans la liste fermée des différences admises.")
remplacer(IE, 51, changement="Rien.", raison="La condition « tous les établissements » porte sur le partage (cabinets.md l.63), valable pour le lien et la déclaration.")
remplacer(IL, 48, changement="Rien.", raison="Gestionnaire de paie et signataire sont des rôles internes ; la règle se relit sur la table commune.")
remplacer(IL, 51, sorte=E, changement="Écrire « le lien est actif ou la déclaration est en cours » (état « declare »).", raison="Lue à la lettre, la règle refuserait les gestes de l'expert-comptable déclaré.")
remplacer("tables-de-la-base-suite.md", 27, changement="Rien.", raison="Instant propre au départ d'un cabinet ; ne pas le reprendre pour les règles de travail (voir vitesse l.38).")
remplacer("vitesse-et-tables-de-totaux.md", 46, changement="Rien.", raison="La lecture des dépôts reste la même ; la clé de la demande est relevée à la ligne suivante.", contient="dépôts nouveaux")
remplacer("emails-audit-fichiers.md", 53, changement="Rien.", raison="L'adresse IP de toutes les entrées des journaux d'audit est rangée à part (même fichier, lignes précédentes), donc aussi les actions du déclaré.")
remplacer("emails-audit-fichiers.md", 99, changement="Rien.", raison="Mêmes limites de pièces jointes.")
remplacer("declaration-de-tva.md", 52, changement="Rien.", raison="La note n'existe que sans cabinet lié ; avec un cabinet, la CA3 est télétransmise (différence admise 1). La lecture des notes par le cabinet rattaché est relevée à isolation-cabinets l.21.")
remplacer("declaration-de-tva.md", 27, changement="À trancher : l'expert-comptable déclaré préparerait la CA3 dans PILIQI comme le cabinet, seule la télétransmission sous mandat restant au cabinet vérifié.")
remplacer("ca3_societe.md", 41, sorte=J, changement="Rien.", raison="Le cabinet lié télétransmet (différence admise 1) ; la note n'existe que sans cabinet lié. La lecture des notes après rattachement est relevée à isolation-cabinets l.21.")
remplacer("ca3_societe.md", 77, sorte=J, changement="Rien.", raison="Conforme à declaration-de-tva.md l.52.")
remplacer("etablissements_cabinet.md", 32, sorte=J, changement="Rien.", raison="Le déclencheur du code (app/Domain/Cabinets/Support/GardesDesCabinets.php l.60-61) accepte un lien actif ou une déclaration en attente.")
for fin_nom in ("emails-audit-fichiers.md",):
    for n in (15, 32, 33):
        i = [k for k, r in enumerate(lignes) if r[0].endswith(fin_nom) and r[1] == n][0]
        r = lignes[i]
        lignes[i] = r[:4] + ("À trancher : " + r[4][0].lower() + r[4][1:],) + r[5:]
retirer("donnees-personnelles.md", 45)
retirer("isolation-cabinets.md", 23) if False else None

f = R + IC
for n, debut, sorte, raison in [
    (18, "Espace d'un cabinet", J, "Cadre de la lecture du cabinet."),
    (19, "la liste de ses clients liés", A2, "Portefeuille : outil interne du cabinet."),
    (20, "l'identité légale, le type d'activité", J, "Le déclaré lit les mêmes dans l'espace de la société."),
    (35, "le nombre de charges à valider", J, "Même compteur que sur « Bonjour » du déclaré."),
    (36, "les entrées de l'« À faire » de la comptabilité", J, "Même « À faire » que celui de qui tient la comptabilité."),
    (37, "le nombre d'opérations non affectées", J, "Même partage de banque."),
    (46, "la recherche des cabinets vérifiés", J, "Attacher un cabinet."),
    (48, "quand il déclare son expert-comptable", J, "Déclaration puis désignation du cabinet."),
    (50, "« Mon cabinet » d'une société liée", A2, "Vue miroir « Mon cabinet »."),
    (51, "du cabinet lié, son identité", A2, "Équipe et rôles du dossier."),
    (52, "la production que le cabinet tient", A2, "Vue miroir."),
    (53, "les échéances fiscales et juridiques", J, "Le déclaré lit et note les échéances sous « Impôts et taxes »."),
    (54, "les données de paie", J, "Mêmes lecteurs de la paie."),
    (63, "pour inscrire l'événement 130", J, "Lien ou déclaration traités pareil."),
]:
    L(f, n, debut, sorte, "Rien.", raison)
f = R + IE
for n, debut, raison in [
    (26, "les écritures et les documents de tous ses établissements", "Lecture par qui tient la comptabilité, déclaré ou cabinet."),
    (54, "la comptabilité de la société, dans son espace seulement", "La comptabilité de la société est la même pour les deux."),
    (59, "dans l'espace d'un cabinet vérifié et actif", "Téléchargement par la case, comme pour le déclaré (l.58)."),
    (64, "dans l'espace d'un cabinet vérifié et actif", "Mêmes charges que pour le déclaré (l.65)."),
    (69, "dans l'espace d'un cabinet vérifié et actif", "Même crédit de TVA que pour le déclaré (l.70)."),
]:
    L(f, n, debut, J, "Rien.", raison)
f = R + IL
for n, debut, raison in [
    (49, "Les tables de la comptabilité d'un dossier", "Tables du dossier (client non lié ou « Tenue par mon cabinet ») ; en « Tenue dans PILIQI » ce sont les tables de la société."),
    (71, "à la connexion et pour son nom figé", "Compte du déclaré."),
    (73, "la demande de rattachement que désigne son lien", "Attacher le client à son cabinet."),
    (83, "l'existence d'une autre inscription", "Invitation d'un SIREN déjà inscrit."),
    (97, "Aucune règle d'unicité ne porte", "Déclaration du SIREN."),
    (98, "Un lien secret, un témoin ou un jeton", "Même forme de lien secret."),
]:
    L(f, n, debut, J, "Rien.", raison)
f = R + "vitesse-et-tables-de-totaux.md"
for n, debut in [(49, "« Ventes et achats » du comptable"), (50, "« Mois par mois »"), (51, "à la naissance d'une pièce datée"), (52, "un journal se lit par établissement"), (53, "l'état du stock à une date"), (54, "le nombre de documents d'une période"), (76, "les pièces de paie d'un mois")]:
    L(f, n, debut, J, "Rien.", "Même lecture pour les deux comptables.")
L(R + "tables-de-la-base-suite.md", 18, "Verrous d'un dossier", J, "Rien.", "Les verrous valent pour le lien ou la déclaration.")

fiche("suivis_pieces_cabinet", 81, "select t.id from suivis_pieces_cabinet t join liens_cabinet r", E, "Accepter une ligne à cabinet_id vide dont le lien est devenu actif (ligne née sous la déclaration).", "Au rattachement le lien reçoit son cabinet_id et les anciennes lignes gardent le leur vide : le contrôle de la nuit les signalerait toutes (voir l.64 et l.68).")
fiche("suivis_pieces_cabinet", 97, "select t.id from suivis_pieces_cabinet t join users r", E, "Contrôler l'auteur d'après sa société (celle du client ou du cabinet du lien), sans dépendre de cabinet_id.", "Une ligne née sous la déclaration puis traitée par le cabinet rattaché serait signalée.")
fiche("suivis_pieces_cabinet", 99, "select t.id from suivis_pieces_cabinet t join users r", E, "Même contrôle d'auteur, sans dépendre de cabinet_id.", "Une ligne du déclaré dont le cabinet_id serait rempli au rattachement serait signalée.")
fiche("questions_pieces", 79, "select t.id from questions_pieces t join liens_cabinet r", E, "Accepter un cabinet_id vide pour une question posée sous la déclaration, une fois le lien actif.", "Toutes les anciennes questions deviendraient des fautes d'isolation au rattachement (voir l.63).")
fiche("questions_pieces", 83, "select t.id from questions_pieces t join users r", E, "Contrôler l'auteur sans dépendre de cabinet_id.", "Même défaut que les suivis.")
fiche("questions_pieces", 85, "select t.id from questions_pieces t join users r", E, "Contrôler l'auteur sans dépendre de cabinet_id.", "Même défaut que les suivis.")

fiche("charges", 70, "- (societe_id, deposee_par) → users", E, "Permettre au cabinet lié d'ajouter une charge comme le déclaré (clé simple gardée par déclencheur).", "La clé composée refuse un compte du cabinet et accepte celui du déclaré (fichiers_en_controle_societe l.72).")
fiche("pieces_de_charge", 73, "Écart repris du code", E, "Même décision que pour charges.deposee_par.", "Le cabinet lié ne peut pas joindre de pièce, le déclaré le peut.")
fiche("pieces_de_charge", 40, "`ajoutee_par`", J, "Rien.", "Les deux comptables y sont prévus.")
fiche("partie-13-production-comptable-du-cabinet", 5, "en « Tenue dans PILIQI », les écritures que le cabinet passe", E, "Décrire les tables de comptabilité de la société (écritures, lignes, lettrages, journaux, exercices, immobilisations), utilisées par le propriétaire, le déclaré et le cabinet lié ; aucune n'a de fiche.", "Sans ces tables, le travail du déclaré n'a pas de place où rester au rattachement : il serait copié dans les tables du dossier.")
L(tsv, 274, "soldes_comptes_jour", E, "Ajouter au plan les tables de comptabilité de la société (écritures, lignes, lettrages, journaux, exercices, immobilisations), niveau société.", "Seule table de comptabilité côté société du plan ; les lignes 86, 122, 152 et 199 sont au niveau du cabinet.", fin="soldes_comptes_jour")
for n, t in [(86, "ecritures"), (152, "lignes_ecriture"), (122, "immobilisations"), (199, "periodes_comptables")]:
    L(tsv, n, t, J, "Rien.", "Table du dossier (client non lié ou « Tenue par mon cabinet ») ; la table côté société manque, relevée à la ligne soldes_comptes_jour.", fin=t)
fiche("declarations_fiscales", 38, "`publiee_le`", E, "CA3 : copie de télétransmission (différence 1). Autres déclarations : à trancher avec les livrables (isolation-cabinets l.69).", "Copie vers documents_remis que le déclaré n'a pas.")
fiche("plaquettes", 27, "`statut`", E, "À trancher avec les livrables (isolation-cabinets l.69).", "Remise par copie, que le déclaré n'a pas.")
fiche("partie-10-charges-et-tva", 3, "Le cabinet lié et l'expert-comptable déclaré", J, "Rien.", "Mêmes droits sur les charges.")
fiche("partie-10-charges-et-tva", 13, "| [`ca3_societe`]", A1, "Rien.", "Copie d'une CA3 télétransmise ou note sans cabinet.")
fiche("partie-15-autres-missions-du-cabinet", 28, "| [`estimations_is_societe`]", E, "Suivre la décision sur les estimations (isolation-cabinets l.70).", "Copie pour l'un, note pour l'autre.")
for nom in ("associes", "distributions", "dsn_societe", "totaux_paie_mois", "reglages_missions_societe", "decisions_associes"):
    import re as _re
    contenu = open(RACINE + S + nom + ".md", encoding="utf-8").read().split("\n")
    n = [k for k, t in enumerate(contenu, 1) if t.startswith("| `saisi_par`")][0]
    fiche(nom, n, "`saisi_par`", J, "Rien.", "Le déclaré écrit dans la société comme le cabinet lié.")
fiche("remboursements_credit_tva", 32, "`saisi_comme`", J, "Rien.", "Les deux comptables saisissent.")
fiche("enregistrements_fiscaux", 52, "- S12 :", J, "Rien.", "Même événement pour les deux.")
fiche("pieces_fournisseur", 89, "Le cabinet lié et l'expert-comptable déclaré lisent", J, "Rien.", "Même lecture.")
fiche("rib_fournisseurs", 73, "`rib_fournisseurs_jamais_ecrits_par_un_comptable`", J, "Rien.", "Refus identique.")
fiche("pieces_jointes_fournisseurs", 63, "`pieces_jointes_fournisseurs_jamais_ecrites_par_un_comptable`", J, "Rien.", "Refus identique.")

# une ligne juste ne demande aucun changement
for r in lignes:
    if r[3] == J:
        assert r[4] == "Rien." or r[4].startswith("Rien"), r[:5]
lignes[:] = [r if not (r[3] == J and r[4] != "Rien.") else (r[0], r[1], r[2], r[3], "Rien.", (r[4][4:].strip(" :().") + ". " if r[4][4:].strip(" :().") else "") + r[5], r[6]) for r in lignes]
'''
s = s.replace("\n# ---------------- écriture\n", ajout + "\n# ---------------- écriture\n", 1)
s = s.replace("        assert sorte in SORTES\n", "        assert sorte in SORTES\n        assert sorte != C or 'copi' in ex.lower() or 'passent' in ex or 'en-cours/' in ex, ('copie sans le mot', ex)\n        assert sorte != J or changement == 'Rien.', 'juste avec changement'\n")
s = s.replace('fiche("partie-14-echanges-cabinet-client", 3, "Ce que le client dépose"', 'fiche("partie-14-echanges-cabinet-client", 3, "L\'expert-comptable déclaré a les mêmes échanges"')
open(p, "w", encoding="utf-8").write(s)

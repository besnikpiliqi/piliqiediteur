import sys

RACINE = "/tmp/claude-0/s/776445562285/scratchpad/"
R = "verif7/etat-complet/.claude/rules/"
S = "maquette/maquette-et-cahier/cahier/2-base-de-donnees/"
P = "plan-parties/"
M = "maquette/maquette-et-cahier/en-cours/images-module-15/"

lignes = []

def L(fichier, n, debut, sorte, changement, raison, fin=None):
    lignes.append((fichier, n, debut, sorte, changement, raison, fin))

C, T, A1, A2, E, J = "copie", "table à part", "différence admise 1", "différence admise 2", "écart", "juste"

COMMUNE = "une seule table d'échanges de niveau Lien (société cliente), pour le lien et la déclaration"

# ---------------- isolation-cabinets.md
f = R + "isolation-cabinets.md"
L(f, 21, "pour préparer la CA3", E, "Le cabinet doit lire par le lien les CA3 notées (périodes, montants, accusé), pas « le seul fait » : sans la copie, ce qu'un expert-comptable déclaré a noté doit rester visible et utilisable après le rattachement.", "Après rattachement, le cabinet ne verrait que le fait qu'une CA3 a été notée, pas son contenu.")
L(f, 23, "dans « Ventes et achats » du dossier", J, "Rien (la page de l'expert-comptable déclaré lit les mêmes pièces, isolation-espace l.41).", "Mêmes huit cases.")
L(f, 24, "l'expert-comptable déclaré les lit de même", J, "Rien.", "Même lecture des deux côtés.", fin="les lit de même")
L(f, 27, "dans l'onglet « TVA »", J, "Vérifier que l'expert-comptable déclaré note aussi le dépôt et le paiement du guichet unique comme le chef de mission.", "La lecture est la même (isolation-espace l.38) ; le geste de note relève de la règle OSS.")
L(f, 28, "selon les partages que le client accorde au lien", J, "Rien sur les partages ; la demande visée par un dépôt devient la ligne d'une table commune (clé (societe_id, lien_id, demande_id)).", "Les partages valent aussi pour la déclaration ; seule la clé dépend des tables d'échanges.")
L(f, 29, "sous les partages « paie » et « juridique »", J, "Rien (lignes de la société, sans copie).", "Modèle à suivre : stocké une fois dans la société.")
L(f, 30, "dans le dossier d'un client lié, sa comptabilité", J, "Rien : la comptabilité est lue dans la société par le lien ; c'est la raison de supprimer la copie de rattachement (l.66).", "Stockée une fois.")
L(f, 30, "dans la révision d'un exercice", A2, "Rien.", "Feuille maîtresse : outil interne du cabinet.", fin="copiés dans la feuille maîtresse à chaque visa")
L(f, 31, "en « Tenue par mon cabinet »", A1, "Rien.", "La « Tenue par mon cabinet » demande un cabinet vérifié et reste dans son espace.")
L(f, 32, "le nom d'un compte auxiliaire", J, "Rien.", "Même règle pour les deux.")
L(f, 33, "le dépôt de l'expert-comptable déclaré, fait dans l'espace", J, "Rien.", "Dépôt compté chez le client, jamais refusé, des deux côtés.")
L(f, 34, "à l'accueil et dans la liste des dossiers", J, "Rien (« Bonjour » de l'expert-comptable déclaré, isolation-espace l.42).", "Mêmes compteurs.")
L(f, 55, "les pièces de paie ne se remettent pas", E, "Dire que les échanges « Paie » se lisent de même sous la déclaration, dans la même table.", "Les lecteurs « Paie » sont décrits pour le seul cabinet lié.", fin="les comptes qui ont « Paie » et l'accès à tous les établissements")
L(f, 56, "les fils de messages du dossier", T, "Les fils sont des lignes de la société sur le lien (" + COMMUNE + "), lues de même sous la déclaration.", "Aujourd'hui table du cabinet pour le lien, table de la société pour la déclaration.")
L(f, 57, "un fil, une demande ou une question", J, "Rien ; la marque « Paie » vaut de même sur la table commune.", "Règle identique sous la déclaration.")
L(f, 58, "le propriétaire y écrit dans le dossier", T, "Écrire dans les tables communes de la société (auteur_id), sans dossier_id ni client_societe_id : même geste sous le lien et la déclaration.", "Le propriétaire écrit dans une table du cabinet pour le lien et dans une table de sa société pour la déclaration.")
L(f, 58, "chaque pièce jointe qu'il met", E, "Avec une table commune de la société, la pièce jointe se compte comme tout fichier de la société : plus de ligne d'envoi gardée à part (QW30-2).", "Mécanisme qui n'existe que parce que l'échange est une table du cabinet.", fin="se garde dix ans après son écriture")
L(f, 62, "quand un cabinet devient vérifié", J, "Rien : rattacher la même ligne de lien et créer le dossier.", "C'est le rattachement voulu par l'éditeur.")
L(f, 66, "au rattachement d'une déclaration à son cabinet", C, "Supprimer la copie de la comptabilité, des charges et des déclarations de TVA : le cabinet les lit et les tient dans la société par le lien, comme un cabinet lié dès le premier jour.", "Le travail est stocké une seule fois ; le lien ne fait qu'ouvrir l'accès.", fin="sans aucune autre lecture de la société")
L(f, 66, "le suivi des pièces et les questions de la déclaration restent", J, "Modèle à appliquer à tout le reste : même ligne de lien, sans copie.", "Déjà conforme.")
L(f, 67, "au même rattachement, les fils", C, "Supprimer la copie : les échanges restent sur la même ligne de lien, lus par le cabinet rattaché.", "Copie qui n'existe que pour le rattachement et les quatre tables en double.", fin="la société gardant les siens")
L(f, 67, "les questions sur les pièces et les dépôts", J, "Rien.", "Déjà sans copie.")
L(f, 68, "à la remise du FEC d'un exercice", A1, "Rien.", "Production de la « Tenue par mon cabinet ».")
L(f, 69, "à la remise d'un livrable", E, "Trancher : attestation et lettre de mission signée restent au cabinet vérifié ; comptes annuels, plaquette, liasse et dépôt noté d'un exercice « Tenue dans PILIQI » devraient être rangés une fois dans la société, comme ceux de l'expert-comptable déclaré.", "Copie cabinet vers société que la déclaration n'a pas ; aucune des deux différences admises ne la couvre en entier.")
L(f, 70, "à la remise d'une estimation", E, "Trancher : ranger l'estimation, la note et le projet dans la société (comme la note de l'expert-comptable déclaré), la remise ne faisant qu'ouvrir leur lecture.", "Ni CA3 ou Tenue par mon cabinet, ni outil interne : absent des différences admises.")
L(f, 71, "à la naissance d'une pièce dans un mois", J, "Rien.", "Lien actif ou déclaration traités pareil.")
L(f, 72, "à la fin d'un lien ou d'une déclaration", J, "Rien.", "Même effet pour les deux.")
L(f, 73, "à l'accusé", A1, "Rien.", "Télétransmission sous mandat d'un cabinet vérifié.")
L(f, 74, "de même, à l'accusé d'une CA3", A1, "Rien.", "Télétransmission sous mandat.")
L(f, 76, "à l'enregistrement d'un réglage fiscal", J, "Écrire le message dans le fil de la table commune, pour le lien comme pour la déclaration (l'expert-comptable déclaré a l'entrée « À faire », cabinets.md l.67).", "Aujourd'hui le fil de PILIQI n'est prévu que dans le dossier du cabinet.")
L(f, 78, "à la fin d'un lien, la copie figée", C, "Avec les tables communes, la société détient déjà ses échanges : supprimer cette copie, ou la faire de même à la fin d'une déclaration ; dire comment le cabinet garde la lecture après la fin.", "La fin d'une déclaration ne fait aucune copie : la différence vient des deux emplacements d'échanges.", fin="les échanges « Paie » dans une copie à part")
L(f, 79, "à la fin d'un lien, rien de ce que le cabinet", J, "Rien (modèle à suivre).", "La société garde tout, sans copie.")
L(f, 83, "la question du comptable qui la vise", J, "Rien (avec les tables communes, une seule lecture).", "Même affichage sous le lien ou la déclaration.")

# ---------------- isolation-espace-de-la-societe.md
f = R + "isolation-espace-de-la-societe.md"
def esp(n, marque, sorte, changement, raison):
    L(f, n, marque, sorte, changement, raison)
for n, sorte, changement, raison in [
    (34, A1, "Rien pour la copie d'une CA3 télétransmise ; la CA3 notée est la voie sans cabinet vérifié.", "Télétransmission sous mandat."),
    (38, J, "Rien.", "Même condition pour le cabinet lié et l'expert-comptable déclaré."),
    (41, J, "Rien.", "Mêmes champs sur « Ventes et achats »."),
    (42, J, "Rien.", "« Bonjour » avec les mêmes compteurs que le cabinet."),
    (44, J, "Rien.", "Parité de la TVA sur la marge."),
    (46, J, "Rien.", "Livre de police fermé aux deux."),
    (47, J, "Rien.", "Parité de l'e-reporting."),
    (51, J, "Vérifier que, comme pour le cabinet (cabinets.md l.63), l'expert-comptable déclaré ne lit la banque que si la déclaration ouvre tous les établissements.", "Condition écrite pour le partage du « lien »."),
    (58, J, "Rien.", "Téléchargement par la case de la déclaration."),
    (62, J, "Rien.", "Aucun graphique pour les deux."),
    (65, J, "Rien.", "Charges : mêmes droits, les rôles sont des outils internes."),
    (70, J, "Rien.", "Parité du crédit de TVA."),
    (73, J, "Rien.", "Propositions de banque pour les deux."),
]:
    import re
    texte = open(RACINE + f, encoding="utf-8").read().split("\n")[n-1]
    m = re.search(r"(?i)expert.comptable déclaré|déclaration de l'expert|copi|rattach", texte)
    assert m, (n, texte[:80])
    i = max(0, m.start() - 150)
    if i:
        i = texte.index(" ", i) + 1
    L(f, n, texte[i:i+40], sorte, changement, raison)

# ---------------- isolation-et-lectures.md
f = R + "isolation-et-lectures.md"
L(f, 33, "ses charges et leurs pièces", J, "Rien.", "CA3 notées ou copiées : données de la société.", fin="ses CA3 notées ou copiées")
L(f, 35, "et les tables de son lien ou de sa déclaration", T, "Les fils, messages, demandes et questions du dossier sont des tables du lien comme les autres, pour la déclaration et le cabinet lié.", "La ligne réserve ces tables à la déclaration.")
L(f, 36, "et toute sa production", T, "Retirer « questions, demandes de documents, messages » de la production du cabinet : ce sont des lignes de la société sur le lien.", "Les échanges du cabinet lié sont rangés chez le cabinet, ceux du déclaré chez la société.")
L(f, 44, "Font exception les tables du dossier", T, "Sortir fils, messages, demandes et questions de l'exception : tables de la société pour le lien et la déclaration (lettres de mission et livrables avant remise restent au cabinet).", "C'est la ligne qui crée les deux emplacements.")
L(f, 45, "", J, "Rien.", "La déclaration est une ligne des mêmes tables de lien.")
L(f, 46, "Un dépôt de la société qui répond", E, "Le dépôt vise la demande commune par (societe_id, lien_id, demande_id), la même sous le lien et la déclaration.", "La clé (cabinet_id, ...) ne peut pas servir à une demande de l'expert-comptable déclaré.")
L(f, 48, "Un échange marqué « Paie »", J, "La règle « Paie » se relit sur la table commune (côté cabinet : gestionnaire de paie et signataire).", "Rôles internes du cabinet.")
L(f, 50, "", J, "Rien.", "Comptes de la société, aucun établissement ouvert.")
L(f, 51, "Tout geste d'un compte du cabinet ou de l'expert", J, "Préciser que « il est actif » vaut aussi pour la ligne à l'état « declare ».", "Une déclaration n'est pas à l'état « actif » mais ouvre les mêmes gestes.", fin="vérifie qu'il est actif")

# ---------------- tables-de-la-base.md
f = R + "tables-de-la-base.md"
L(f, 37, "Lien : table de la société cliente", J, "Rien : y ranger les échanges (cabinet_id seulement quand un cabinet écrit).", "Forme de clé des tables communes.")
L(f, 38, "Lien et établissement", J, "Rien.", "Lien ou déclaration traités pareil.")
L(f, 52, "elle vise une ligne du cabinet par", E, "Un dépôt ne vise plus une demande du cabinet : cette forme ne reste que pour l'accord CA3 et la lettre de mission.", "Conséquence des échanges rangés chez le cabinet.")
L(f, 53, "aucune table du cabinet", E, "Les échanges ne sont plus des tables du cabinet : deux colonnes d'auteur auteur_id (société, dont le déclaré) et auteur_cabinet_id sur la table de la société.", "Forme différente pour les échanges du lien et de la déclaration.")
L(f, 58, "Pas de lien polymorphe", E, "Sur les tables communes, une colonne par sorte de ligne visée (opération bancaire, charge, pièce, écriture, révision), chacune avec sa clé.", "Les fiches d'échanges ont cible_type et cible_id, avec des listes différentes pour le lien et la déclaration.", fin="une contrainte qui en exige une seule")
L(f, 125, "au début de chaque page", E, "Prévoir dans la politique de la base la lecture, par le cabinet, des lignes d'échanges d'un lien terminé (dossier « au lien terminé »), pas seulement des liens actifs.", "Le cabinet doit garder ce qu'il lisait après la fin du lien, maintenant rangé chez le client.")
L(f, 127, "un compte du cabinet ou de l'expert", J, "Rien.", "Même règle pour les deux.")
L(f, 203, "un compte du cabinet ou de l'expert", J, "Rien.", "Même test pour les deux.")

# ---------------- tables-de-la-base-suite.md
f = R + "tables-de-la-base-suite.md"
L(f, 16, "Dossier au lien terminé", E, "Le même déclencheur doit refuser l'écriture du cabinet (auteur_cabinet_id) sur les tables d'échanges de la société d'un lien fini, et ne plus compter « questions » parmi les tables du dossier.", "Les échanges changent de niveau.", fin="lettres de mission), hors la note")
L(f, 19, "Relations d'un dossier", J, "Rien : le cabinet y retrouve les lignes de lien, donc les échanges, sans dossier_id.", "Sert d'accès aux tables communes.", fin="unique par (societe_id, lien_id)")
L(f, 27, "celui de son rattachement quand il vient", J, "Ne pas réutiliser cet instant pour les règles de travail (voir vitesse l.38) : elles partent de la déclaration.", "Instant propre au départ d'un cabinet, hors du champ.")

# ---------------- vitesse-et-tables-de-totaux.md
f = R + "vitesse-et-tables-de-totaux.md"
L(f, 38, "un mois d'un exercice clos à la naissance", E, "Dire que, après rattachement, la date prise est celle de la déclaration (la première), pas celle du rattachement.", "Sinon des mois deviennent « Traitée » et diffèrent de ce qu'aurait donné un cabinet lié dès le premier jour.")
L(f, 44, "demandes de documents et questions du dossier ouvertes", T, "Un seul index (societe_id, lien_id, statut, echeance) sur les tables communes, et un index côté cabinet par cabinet_id.", "Deux index pour deux jeux de tables.")
L(f, 46, "dépôts nouveaux", J, "La demande visée devient celle de la table commune : (societe_id, lien_id, demande_id).", "La lecture des dépôts reste la même.", fin="(societe_id, lien_id, created_at)")
L(f, 46, "un dépôt vise sa demande par (cabinet_id", E, "Clé (societe_id, lien_id, demande_id), identique pour le lien et la déclaration.", "Une demande du déclaré n'a pas de cabinet_id.")
L(f, 47, "fils non lus", T, "Une seule référence du fil, par (societe_id, fil_id), dans lectures_fils ; le cabinet la joint par le lien.", "Trois formes de clé selon qui lit et selon la déclaration.")
L(f, 97, "hors celle d'une pièce jointe", E, "Supprimer l'exception : la pièce jointe d'un échange est un fichier de la société, compté par sa pièce.", "Exception née des échanges rangés chez le cabinet.", fin="seule à la compter")

# ---------------- donnees-personnelles.md
f = R + "donnees-personnelles.md"
L(f, 20, "ni le cabinet lié, ni l'expert", J, "Rien.", "Parité.")
L(f, 24, "son cabinet lié ou son expert", J, "Rien.", "Parité.")
L(f, 45, "PILIQI ne garde aucune copie", J, "Rien (hors sujet).", "Copie d'une pièce d'identité.")
L(f, 48, "Au bout des dix ans", E, "Décider que les lignes d'échanges d'un lien avec cabinet ne sont pas effacées tant que le cabinet doit les lire, puisqu'elles seront chez le client.", "Contrainte à poser avec les tables communes : chacun garde ce qu'il doit lire.", fin="les documents, pièces, échanges et journaux de cet exercice")
L(f, 50, "« Effacer maintenant » attend", E, "Exclure de l'effacement immédiat les échanges qu'un cabinet doit garder, ou le dire à la société.", "Même contrainte : l'effacement du client détruirait ce que le cabinet lisait.")
i_40 = open(RACINE + f, encoding="utf-8").read().split("\n")
for n, marque in [(40, "les partages de son lien ou de sa déclaration"), (60, "pour l'expert-comptable déclaré sous le partage"), (64, "les partages de son lien ou de sa déclaration"), (66, "Clients d'un cabinet")]:
    texte = i_40[n-1]
    if marque is None:
        import re
        m = re.search(r"(?i)expert.comptable|cabinet", texte)
        assert m, n
        i = max(0, m.start() - 100)
        if i:
            i = texte.index(" ", i) + 1
        marque = texte[i:i+40]
    L(f, n, marque, J, "Rien.", "Lien et déclaration traités pareil, ou donnée propre au cabinet sans effet sur le travail.")

# ---------------- emails-audit-fichiers.md
f = R + "emails-audit-fichiers.md"
L(f, 15, "les e-mails de PILIQI aux comptes ne comptent", E, "Trancher un seul décompte pour l'e-mail d'un échange, qu'il vienne du cabinet lié ou du déclaré.", "Celui du déclaré compte dans les plafonds de la société, celui du cabinet dans les siens.")
L(f, 29, "« M'envoyer une copie »", J, "Rien.", "Copie au seul compte de l'envoyeur.")
L(f, 32, "Les e-mails du cabinet suivent", E, "Même règle de plafond pour le déclaré (60 par heure et par compte).", "Plafonds différents selon le comptable.")
L(f, 33, "celui de l'expert-comptable déclaré est un avis", E, "Donner à l'e-mail d'échange la même nature et le même décompte des deux côtés.", "Différence non comprise dans les deux sortes admises.")
L(f, 44, "Chaque événement de liaison", A2, "Rien.", "Journal propre du cabinet en plus de celui de la société.")
L(f, 53, "L'adresse IP des actions sensibles", J, "Vérifier que l'IP des mêmes actions du déclaré (validation, clôture, FEC) se note de même au journal de la société.", "Les actions du déclaré sont au journal de la société.")
L(f, 68, "l'expert-comptable déclaré compris", J, "Rien.", "Parité des téléchargements de charges.")
L(f, 72, "et, pour le cabinet lié et l'expert", J, "Rien.", "Parité.")
L(f, 74, "son propriétaire retrouve ceux de son comptable", J, "Rien.", "Parité.")
L(f, 79, "Chaque export s'inscrit au journal", J, "Rien.", "Export du cabinet écrit au journal du client, comme le déclaré.")
L(f, 80, "au journal d'audit dit le lien ou la déclaration", J, "Rien.", "Parité.")
L(f, 99, "", J, "Les pièces jointes d'un échange suivent les mêmes limites dans la table commune.", "Aucune différence.")

# ---------------- demandes-repetees.md
f = R + "demandes-repetees.md"
L(f, 23, "la déclaration de l'expert-comptable d'une société", J, "Rien.", "Gestes de déclaration protégés.", fin="chaque geste sur les comptes de ses personnes")
L(f, 23, "le rattachement d'une déclaration (un lien actif par société)", J, "Rien.", "Protégé par unicité.", fin="la naissance d'un dossier")
L(f, 25, "les gestes des échanges entre le comptable", J, "Rien : mêmes gestes, mêmes jetons ; « la société qui tient l'échange » devient toujours la société cliente.", "Déjà pareil des deux côtés.", fin="et « Passer en Paie »")
L(f, 25, "la copie figée des échanges à la fin d'un lien et la copie", C, "Retirer « la copie des échanges d'une déclaration à son rattachement ».", "La copie disparaît avec les tables communes.", fin="(une de chacune par lien)")
L(f, 26, "une copie dans la société par livrable remis", E, "Suivre la décision sur les livrables (isolation-cabinets l.69) ; la copie d'une CA3 acceptée reste.", "Copies cabinet vers société.", fin="et par CA3 acceptée")
L(f, 27, "la préparation, l'enregistrement et la remise d'une estimation", E, "Un seul geste de note ou de dépôt d'estimation, rangée dans la société, pour les deux comptables.", "Geste et jeton différents selon le comptable.", fin="la note d'un paiement fait sous mandat")
L(f, 27, "la copie dans la société d'une estimation", E, "Supprimer la copie si l'estimation, la note et le projet sont rangés dans la société.", "Voir isolation-cabinets l.70.", fin="protégée par l'unicité de sa source")
L(f, 30, "celui des pièces de paie d'un salarié par le cabinet lié", J, "Rien.", "Même geste.")

# ---------------- conservation-et-effacements.md
f = R + "conservation-et-effacements.md"
L(f, 17, "ni le cabinet lié, ni l'expert", J, "Rien.", "Parité.")
L(f, 41, "hors la ligne d'envoi d'une pièce jointe", E, "Supprimer l'exception : la pièce jointe est un fichier de la société, gardé avec l'échange.", "Exception née des échanges rangés chez le cabinet (QW30-2).", fin="sans rien lire chez le cabinet")
L(f, 44, "les documents, pièces, échanges et journaux d'un exercice clos", E, "Prévoir ce que le cabinet doit encore lire avant d'effacer les échanges rangés chez le client.", "Contrainte des tables communes.")

# ---------------- nouveau-piliqi.md, CLAUDE.md
L(R + "nouveau-piliqi.md", 39, "l'expert-comptable dans l'espace de la société", J, "Rien.", "Phrase du site juste pour les deux cas.")
L("verif7/etat-complet/CLAUDE.md", 55, "| Échanges entre le comptable et la société", J, "Ajuster le sommaire si la copie à la fin du lien change.", "Ligne de renvoi.")

# ---------------- declaration-de-tva.md (lié à ca3_societe)
f = R + "declaration-de-tva.md"
L(f, 27, "une société sans cabinet lié ne la prépare pas", E, "Trancher : l'expert-comptable déclaré devrait préparer la CA3 dans PILIQI comme le cabinet ; seule la télétransmission sous mandat reste réservée au cabinet vérifié.", "La préparation n'est pas dans les différences admises (hors domaine C, lié à ca3_societe).")
L(f, 52, "CA3 notée : une société sans cabinet lié", J, "Après rattachement, les CA3 notées restent lisibles et comptées pour le cabinet.", "La note remplace la télétransmission, qui demande un cabinet vérifié.", fin="qu'elle a déposée hors de PILIQI")

# ---------------- fiches de tables : échanges
def fiche(nom, n, marque, sorte, changement, raison, fin=None):
    L(S + nom + ".md", n, marque, sorte, changement, raison, fin)

supp = "Retirer la table : ses lignes vont dans "
fiche("fils_declaration", 8, "Ce qui change", C, supp + "fils_messages (niveau Lien), sans copie.", "Table et copie qui n'existent que pour le déclaré.")
fiche("fils_declaration", 33, "`copie_le`", C, "Retirer la colonne.", "Sert à la seule copie au rattachement.")
fiche("fils_declaration", 52, "fils_declaration_d_une_declaration : refuse", T, "Retirer le déclencheur ; accepter les états « actif » et « declare » sur la table commune.", "Refus propre à la table en double.")
fiche("messages_declaration", 8, "Ce qui change", C, supp + "messages (niveau Lien).", "Doublon de messages.")
fiche("messages_declaration", 38, "(societe_id, fil_id) → fils_declaration", T, "Clé vers la table commune des fils.", "Conséquence du doublon.")
fiche("demandes_declaration", 8, "Ce qui change", C, supp + "demandes_documents (niveau Lien).", "Doublon.")
fiche("demandes_declaration", 25, "`cible_type`", E, "Mêmes cibles que la table commune (opération bancaire, charge, pièce, écriture, révision), une colonne par sorte.", "Le déclaré ne peut pas demander sur les mêmes cibles que le cabinet.")
fiche("demandes_declaration", 44, "`copie_le`", C, "Retirer la colonne.", "Sert à la seule copie.")
fiche("demandes_declaration", 70, "demandes_declaration_d_une_declaration : refuse", T, "Retirer le déclencheur.", "Propre à la table en double.")
fiche("questions_dossier_declaration", 8, "Ce qui change", C, supp + "questions_dossier (niveau Lien).", "Doublon.")
fiche("questions_dossier_declaration", 25, "`cible_type`", E, "Mêmes cibles que le cabinet (pièce, écriture, révision, opération bancaire, charge).", "Cibles différentes.")
fiche("questions_dossier_declaration", 43, "`copie_le`", C, "Retirer la colonne.", "Sert à la seule copie.")
fiche("questions_dossier_declaration", 68, "questions_dossier_declaration_d_une_declaration : refuse", T, "Retirer le déclencheur.", "Propre à la table en double.")

fiche("fils_messages", 4, "- Niveau : Cabinet", T, "Passer au niveau Lien (société cliente) : societe_id = client, (societe_id, lien_id) non nul, cabinet_id rempli seulement quand un cabinet écrit ; remplace aussi fils_declaration.", "Le travail est stocké une fois ; le lien ou la déclaration ouvre l'accès.")
fiche("fils_messages", 24, "`dossier_id`", T, "Retirer dossier_id ; le cabinet retrouve ses liens par relations_dossier.", "Colonne propre à la table du cabinet.")
fiche("fils_messages", 30, "`ouvert_par`", T, "Auteurs : ouvert_par (compte de la société, dont le déclaré) ou compte du cabinet avec cabinet_id, exactement un, hors message de PILIQI.", "Les auteurs du déclaré sont des comptes de la société.")
fiche("messages", 4, "- Niveau : Cabinet", T, "Passer au niveau Lien ; remplace aussi messages_declaration.", "Doublon.")
fiche("messages", 33, "`piece_deposee_id`", J, "Rien.", "Premier fichier joint par le client, commun aux deux.")
fiche("messages", 57, "Les fichiers joints par le cabinet", E, "Les pièces jointes du comptable vont dans un seul endroit, quel que soit le comptable.", "Cabinet : pieces_jointes_cabinet ; déclaré : pieces_deposees.")
fiche("demandes_documents", 4, "- Niveau : Cabinet", T, "Passer au niveau Lien ; remplace aussi demandes_declaration ; unicité (societe_id, lien_id, id) gardée pour les dépôts.", "Doublon.")
fiche("demandes_documents", 25, "`cible_type`", E, "Une colonne par sorte de ligne visée, la même liste pour les deux comptables.", "Cibles différentes du déclaré et lien polymorphe interdit.")
fiche("questions_dossier", 4, "- Niveau : Cabinet", T, "Passer au niveau Lien ; remplace aussi questions_dossier_declaration.", "Doublon.")
fiche("questions_dossier", 25, "`cible_type`", E, "Une colonne par sorte de ligne visée, la même liste pour les deux comptables (charge comprise).", "La liste du cabinet n'a pas « charge ».")
fiche("lectures_fils", 26, "`fil_declaration_id`", T, "Retirer la colonne : un seul fil_id.", "Conséquence des tables en double.")
fiche("lectures_fils", 41, "`lectures_fils_un_seul_fil`", T, "Retirer la contrainte.", "Elle choisit entre fil du cabinet et fil de déclaration.")
fiche("pieces_jointes_cabinet", 17, "Un fichier que le cabinet joint", E, "Ranger la pièce jointe du comptable comme fichier de la société, sur le lien, pour le cabinet et le déclaré ; plus besoin de la copie de fin de lien.", "Elle n'entre chez le client que par une copie.")
fiche("pieces_deposees", 18, "Un justificatif déposé par le client", J, "Rien.", "Même dépôt pour les deux, chez le client.")
fiche("pieces_deposees", 25, "`lien_id`", J, "Rien.", "Lien ou déclaration.")
fiche("documents_remis", 8, "Ce qui change", C, "Si les échanges sont chez le client, retirer les natures « echanges » et « echanges_paie » (ou les faire aussi à la fin d'une déclaration).", "Copie née des deux emplacements d'échanges.")
fiche("documents_remis", 17, "La copie d'un livrable remis", E, "Selon la décision sur les livrables (isolation-cabinets l.69).", "Copie cabinet vers société.")
fiche("suivis_pieces_cabinet", 24, "`cabinet_id`", E, "Après rattachement, lire les lignes par lien_id : cabinet_id vide des lignes d'avant ne doit ni bloquer ni les rendre différentes.", "La ligne du déclaré a cabinet_id vide et ne devient pas celle d'un cabinet.")
fiche("suivis_pieces_cabinet", 64, "`suivis_pieces_cabinet_auteur_de_son_cote`", E, "Exiger seulement un auteur (compte de société ou de cabinet), l'accès venant du lien ; ne pas lier l'auteur à cabinet_id.", "Une ligne du déclaré ne peut pas être reprise ni traitée par le cabinet rattaché sans changer de forme.")
fiche("suivis_pieces_cabinet", 68, "suivis_pieces_cabinet_lien_actif_et_case_cochee refuse", E, "Comparer cabinet_id au lien sans exiger qu'il suive le changement de la déclaration en lien actif (anciennes lignes vides).", "Après rattachement, le cabinet_id du lien change, pas celui des anciennes lignes.")
fiche("questions_pieces", 30, "`posee_par_expert`", J, "Rien : colonne d'auteur nécessaire, le compte étant dans la société.", "Le lieu du compte diffère, pas le travail.")
fiche("questions_pieces", 63, "`questions_pieces_un_auteur_de_son_cote`", E, "Exiger un auteur exactement, sans lien avec cabinet_id.", "Les questions posées sous la déclaration doivent rester normales après rattachement.")
fiche("variables_paie", 24, "`cabinet_id`", E, "Rendre cabinet_id facultatif.", "L'expert-comptable déclaré avec le partage « paie » ne peut pas recevoir les variables du mois.")
fiche("variables_paie", 62, "`variables_paie_d_un_lien_actif` : refuse", E, "Accepter aussi la déclaration (état « declare ») avec le partage « paie ».", "Le déclencheur exige un lien actif.")
fiche("ca3_societe", 8, "Ce qui change", A1, "Rien pour l'origine « copiee ».", "Télétransmission sous mandat.")
fiche("ca3_societe", 41, "`saisi_comme`", E, "Après rattachement, le cabinet doit lire les CA3 notées (lien) et pouvoir en noter une dans les mêmes cas que le déclaré.", "La note est réservée au propriétaire et au déclaré.")
fiche("ca3_societe", 77, "Une note s'écrit par le propriétaire", E, "Dire ce que le cabinet lié fait d'une déclaration déposée hors de PILIQI (note ou non) et le donner aux deux.", "Voir declaration-de-tva.md l.52.")
fiche("estimations_is_societe", 8, "Ce qui change", E, "Une seule voie : estimation rangée dans la société, notée par le déclaré ou remise par le cabinet, sans copie d'une table du cabinet.", "Cabinet : copie ; déclaré : note.")
fiche("estimations_is_societe", 58, "`estimations_is_societe_note_entiere`", E, "Permettre aussi à l'estimation notée de porter le lien, pour qu'un cabinet rattaché la lise.", "La note a cabinet_id et lien_id vides : le cabinet rattaché ne la lit pas.")
fiche("exports_personnes", 56, "`exports_personnes_un_seul_auteur`", J, "Rien.", "Colonnes d'auteur selon le lieu du compte.")
fiche("telechargements_documents", 61, "telechargements_documents_par_la_case_du_lien", J, "Rien.", "Même condition.")
fiche("journal_audit", 59, "auteur_id peut être un compte du cabinet lié", J, "Rien.", "Même journal.")
fiche("fichiers_en_controle_societe", 26, "`lien_id`", E, "Citer la déclaration pour un envoi de l'expert-comptable déclaré aussi.", "lien_id est vide pour lui, rempli pour le cabinet.")
fiche("fichiers_en_controle_societe", 72, "Écart repris de", E, "Trancher pour que le cabinet lié puisse ajouter une charge et sa pièce comme le déclaré (clé simple gardée par déclencheur).", "La clé composée refuse le compte du cabinet, pas celui du déclaré.")
fiche("liens_cabinet", 48, "- liens_cabinet_un_cabinet_par_client", J, "Rien : la même ligne passe de « declare » à « actif » au rattachement.", "Clé de la continuité.")
fiche("liens_cabinet", 66, "Un lien actif ou une déclaration n'ouvre", J, "Rien.", "Parité.")
fiche("comptes_expert_comptable", 42, "- L'expert-comptable déclaré a les mêmes droits", J, "Rien.", "Énonce la règle de l'éditeur.")
fiche("partages_dossier", 35, "partages_dossier_d_un_lien_actif accepte", J, "Rien.", "Accepte la déclaration.")
fiche("etablissements_cabinet", 32, "`etablissements_cabinet_d_un_lien_actif`", E, "Vérifier que ce déclencheur accepte aussi la déclaration (état « declare ») ; la fiche ne le dit pas.", "La déclaration ouvre des établissements (isolation-et-lectures l.35).")
fiche("autorisations_cabinet", 28, "autorisation → referentiel_autorisations_cabinet", J, "Rien.", "Mêmes huit cases.")
fiche("referentiel_autorisations_cabinet", 17, "Les huit cases que le client coche", J, "Rien.", "Parité.")
fiche("users", 23, "`role_societe`", J, "Rien.", "Compte du déclaré dans la société, retiré au rattachement, les noms restant sur les lignes.")
fiche("users", 72, "`users_expert_comptable_de_sa_declaration`", J, "Rien.", "Garde du compte du déclaré.")
fiche("decisions_associes", 39, "`auteur_qualite`", J, "Rien.", "Le déclaré écrit comme le cabinet.")
fiche("charges", 81, "`charges_validation_connue`", J, "Rien.", "Les deux comptables valident.")
fiche("credits_de_tva", 50, "`credits_de_tva_auteur_connu`", J, "Rien.", "Les deux comptables saisissent.")
fiche("fournisseurs", 8, "Ce qui change", J, "Rien.", "Refus identique pour les deux.")
fiche("suspensions_societe", 69, "Le cabinet lié et l'expert-comptable déclaré voient", J, "Rien.", "Parité.")
fiche("ouvertures_editeur", 72, "le cabinet lié et l'expert-comptable déclaré n'en voient", J, "Rien.", "Parité.")
fiche("jetons_api", 65, "`jetons_api_compte_qui_ouvre_sa_portee`", J, "Rien.", "Refus pour les deux.")
fiche("moyens_paiement_abonnement", 63, "`moyens_paiement_abonnement_par_le_proprietaire`", J, "Rien.", "Refus pour les deux.")
fiche("referentiel_autorisations_etablissement", 95, "- charges.valider", J, "Rien.", "Reçue par les deux.")
fiche("partie-03-cabinet-et-dossiers", 33, "| `comptes_expert_comptable`", J, "Rien.", "Droits du cabinet lié.")
fiche("partie-14-echanges-cabinet-client", 3, "L'expert-comptable déclaré a les mêmes échanges", C, "Retirer « dans des tables de sa déclaration ... copiées dans le dossier du cabinet au rattachement » ; une seule table par échange, chez le client.", "Fiche de partie à réécrire.")
for n, t in [(15, "fils_declaration"), (16, "messages_declaration"), (17, "demandes_declaration"), (18, "questions_dossier_declaration")]:
    fiche("partie-14-echanges-cabinet-client", n, "| [`" + t + "`]", T, "Retirer la ligne du tableau.", "Table en double.")
fiche("partie-15-autres-missions-du-cabinet", 3, "La paie (dépôts et leurs totaux", J, "Rien : lignes de la société, sans copie.", "Modèle à suivre.")
for n, t in [(312, "fils_declaration"), (313, "messages_declaration"), (314, "demandes_declaration"), (315, "questions_dossier_declaration")]:
    fiche("0-index", n, "| [`" + t + "`]", T, "Retirer de l'index.", "Table en double.")
for n, t in [(221, "fils_declaration"), (222, "messages_declaration"), (223, "demandes_declaration"), (224, "questions_dossier_declaration")]:
    fiche("0-controle-verifier-isolation", n, "| `" + t + "`", T, "Retirer la ligne ; contrôler la table commune.", "Table en double.")
for n, marque in [(314, "| demande_declaration"), (322, "| fil_declaration"), (331, "| message_declaration"), (339, "| question_dossier_declaration")]:
    fiche("0-controle-verifier-isolation", n, marque, T, "Retirer le nom polymorphe.", "Nom d'une table en double.")
fiche("0-controle-verifier-isolation", 358, "Les contrôles de cette section", T, "Retirer les deux tables de la déclaration de cette liste.", "Table en double.")

# ---------------- plan des tables
tsv = P + "donnees/tables-par-partie.tsv"
for n, t in [(69, "demandes_declaration"), (108, "fils_declaration"), (168, "messages_declaration"), (225, "questions_dossier_declaration")]:
    L(tsv, n, t, T, "Retirer la ligne du plan.", "Table en double (4 tables).", fin=t)
for n, t in [(70, "demandes_documents"), (109, "fils_messages"), (167, "messages"), (224, "questions_dossier"), (208, "pieces_jointes_cabinet")]:
    L(tsv, n, t, E, "Changer le niveau « Cabinet (société du cabinet) » en « Lien (société cliente) ».", "Stocké chez le client, une fois.", fin=t)
for n, t, sorte, ch, ra in [
    (137, "lectures_fils", T, "Une seule référence de fil.", "Conséquence."),
    (204, "pieces_deposees", J, "Rien.", "Niveau Lien déjà."),
    (79, "documents_remis", J, "Rien sur le niveau.", "Niveau Lien déjà ; natures « echanges » à revoir."),
    (322, "variables_paie", E, "cabinet_id facultatif et déclaration acceptée.", "Voir la fiche variables_paie."),
    (276, "suivis_pieces_cabinet", E, "Voir la fiche (auteur et cabinet_id).", "Rattachement sans changement de forme."),
    (226, "questions_pieces", E, "Voir la fiche (auteur et cabinet_id).", "Idem."),
    (141, "liens_cabinet", J, "Rien.", "Ligne commune lien et déclaration."),
    (52, "comptes_expert_comptable", J, "Rien.", "Comptes du déclaré."),
    (94, "etablissements_cabinet", J, "Rien (voir le déclencheur).", "Lien ou déclaration."),
    (194, "partages_dossier", J, "Rien.", "Lien ou déclaration."),
    (18, "autorisations_cabinet", J, "Rien.", "Lien ou déclaration."),
    (29, "ca3_societe", E, "Voir la fiche (note et copie).", "Lecture par le cabinet rattaché."),
    (92, "estimations_is_societe", E, "Voir la fiche (note et copie).", "Une seule voie."),
    (321, "valeurs_declaration", J, "Rien : table du cabinet pour ses échéances, pas un double de la déclaration d'expert-comptable.", "Faux ami du nom « _declaration ».")]:
    L(tsv, n, t, sorte, ch, ra, fin=t)

cab = P + "decoupage/cabinet.json"
L(cab, 283, "« À faire » de « Mon cabinet »", J, "Rien : un seul « À faire » nourri par la table commune.", "Deux entrées de menu, mêmes données.")
L(cab, 288, "Échanges (menu de l", J, "Rien.", "Menu du déclaré sur la même table.")
L(cab, 311, "Échanges entre le cabinet et son client", J, "Ajouter que les deux comptables partagent la même table.", "Décrit les deux vues.")
for n, t in [(325, "demandes_declaration"), (328, "fils_declaration"), (332, "messages_declaration"), (336, "questions_dossier_declaration")]:
    L(cab, n, "database/migrations/*_create_" + t, T, "Retirer la migration.", "Table en double.", fin="_table.php")
for n, t in [(367, "demandes_declaration"), (370, "fils_declaration"), (374, "messages_declaration"), (378, "questions_dossier_declaration")]:
    L(cab, n, '"' + t + '"', T, "Retirer de la liste des tables de la partie.", "Table en double.", fin=t + '"')
L(cab, 3145, "en-cours/images-module-16/R16.5", C, "Retirer l'écran : après rattachement, le cabinet voit les écritures de la société elles-mêmes, sans marque « Copie du ... ».", "Écran qui n'existe que pour la copie.", fin=".html")

soc = P + "decoupage/societe.json"
L(soc, 271, "rattachement quand le cabinet arrive dans PILIQI", J, "Rien.", "Rattachement = attacher, sans copie.")
L(soc, 2585, "Échanges de l", J, "Rien.", "Annonce « mêmes fils et mêmes demandes » : la table commune le rend vrai.")
L(soc, 3726, "en-cours/images-module-15/N15.4-rattachement", E, "Redessiner : le bandeau dit que les échanges « passent » dans le dossier avec la comptabilité et que la société « garde » le sien ; dire seulement que le cabinet y a accès.", "L'écran annonce une copie.", fin=".html")
L(soc, 5377, "demandes_declaration, fils_declaration", T, "Retirer les quatre tables de la note.", "Table en double.", fin="questions_dossier_declaration")
L(M + "N15.4-rattachement-au-cabinet.html", 4534, "au rattachement, les échanges passent", C, "Dire que le cabinet rattaché voit les échanges et la comptabilité, sans rien copier.", "Annotation d'écran à refaire avec les règles.", fin="la société garde les siens")

f = R + "isolation-cabinets.md"
L(f, 47, "de la demande de rattachement ou de l'invitation", J, "Rien.", "Attacher le client à son cabinet.")
L(f, 59, "", A1, "Rien.", "Accord sur la CA3 que seul un cabinet vérifié télétransmet.")
L(f, 60, "", A2, "Rien.", "Lettre de mission du cabinet, outil de la relation cabinet.")
L(f, 64, "pour adresser la demande de rattachement", J, "Rien.", "Demande de rattachement.")
f = R + "isolation-espace-de-la-societe.md"
L(f, 35, "origine (notée ou copiée)", J, "Rien : les deux origines se lisent dans les mêmes colonnes.", "Même affichage.")
L(f, 36, "chaque version d'une période copiée à l'accusé", A1, "Rien.", "Télétransmission sous mandat.")
f = R + "isolation-et-lectures.md"
L(f, 74, "la dénomination du cabinet déclaré", J, "Rien.", "Compte du déclaré.")
L(f, 93, "demande de rattachement", J, "Rien.", "Invitation d'un SIREN déjà inscrit.")
L(f, 95, "À la déclaration de l'expert-comptable d'une société", J, "Rien.", "Unicité du SIREN déclaré.")
f = R + "vitesse-et-tables-de-totaux.md"
L(f, 45, "questions sur les pièces ouvertes", J, "Rien.", "Même index pour les deux.")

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

remplacer("cabinet.json", 311, sorte=E, changement="Ajouter à la description que les deux comptables partagent la même table d'échanges.", raison="La description sépare les deux vues sans dire que les données sont les mêmes.")
remplacer("CLAUDE.md", 55, changement="Rien.", raison="Ligne de renvoi du sommaire ; elle suit le thème si la copie à la fin du lien change.")
# une ligne juste ne demande aucun changement
for i, r in enumerate(lignes):
    if r[3] == J and r[4] != "Rien.":
        note = r[4]
        if note.startswith("Rien"):
            note = note[4:].lstrip(" :;.")
            if note.startswith("("):
                note = note[1:].rstrip(" .").removesuffix(")")
        if note:
            print("juste, note déplacée :", r[0].split("/")[-1], r[1], "|", note)
            note = note.rstrip(".") + ". "
        lignes[i] = (r[0], r[1], r[2], r[3], "Rien.", note + r[5], r[6])

# ---------------- écriture
def extrait(texte, debut, fin):
    assert "\t" not in debut
    i = texte.index(debut) if debut else len(texte) - len(texte.lstrip())
    if fin:
        j = texte.index(fin, i) + len(fin)
    else:
        j = len(texte)
    bout = texte[i:j]
    if "\t" in bout:
        bout = bout.split("\t")[0]
    if len(bout) > 300:
        bout = bout[:300]
        bout = bout[:bout.rfind(" ")]
    bout = bout.rstrip()
    assert bout and bout in texte and len(bout) <= 300, (debut, bout)
    return bout

SORTES = {C, T, A1, A2, E, J}
cache, sortie, erreurs = {}, [], []
for fichier, n, debut, sorte, changement, raison, fin in lignes:
    try:
        if fichier not in cache:
            cache[fichier] = open(RACINE + fichier, encoding="utf-8").read().split("\n")
        texte = cache[fichier][n-1]
        ex = extrait(texte, debut, fin)
        assert sorte in SORTES
        assert sorte != C or 'copi' in ex.lower() or 'passent' in ex or 'en-cours/' in ex, ('copie sans le mot', ex)
        assert sorte != J or changement == 'Rien.', 'juste avec changement'
        rang = (fichier, str(n), ex, sorte, changement, raison)
        assert all("\t" not in c and "\n" not in c for c in rang), rang
        sortie.append(rang)
    except Exception as err:
        erreurs.append((fichier, n, debut, repr(err)[:120], cache.get(fichier, [""]*n)[n-1][:160]))

if erreurs:
    for x in erreurs:
        print(x)
    sys.exit("%d erreurs" % len(erreurs))

dest = RACINE + "etude-w20/travail/W31-meme-travail/releve-C.tsv"
with open(dest, "w", encoding="utf-8") as h:
    h.write("fichier\tligne\textrait\tsorte\tce qui doit changer pour que tout soit pareil\traison\n")
    for rang in sortie:
        h.write("\t".join(rang) + "\n")
from collections import Counter
print(len(sortie), Counter(r[3] for r in sortie))

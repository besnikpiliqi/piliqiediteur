"""Ajouts à verif/porte-vague-b.py demandés par la vérification de la vague B, tour 1 (défauts 5, 6, 12 et 13)."""
import sys

P = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/verif/porte-vague-b.py'
s = open(P, encoding='utf-8').read()


def rep(a, b):
    global s
    assert s.count(a) == 1, (a[:90], s.count(a))
    s = s.replace(a, b)


# 1. options d'essai --lots et --calculs
rep("""LOT_AFFICHE = None
REGLES_DES_PRIX""", """LOT_AFFICHE = None
LOTS_DIR = W + 'lots/'
REGLES_DES_PRIX""")
rep("""    if a in ('--superpose', '--avant', '--rapports', '--sortie', '--empreintes', '--absentes', '--lot') and args:
        v_ = args.pop(0)
        if a == '--lot':""", """    if a in ('--superpose', '--avant', '--rapports', '--sortie', '--empreintes', '--absentes', '--lot', '--lots', '--calculs') and args:
        v_ = args.pop(0)
        if a == '--lots':
            LOTS_DIR = v_.rstrip('/') + '/'
        elif a == '--calculs':
            CALCULS = v_
        elif a == '--lot':""")
rep("""        donnees[lot] = json.load(open(W + 'lots/%s.json' % lot, encoding='utf-8'))""",
    """        donnees[lot] = json.load(open(LOTS_DIR + '%s.json' % lot, encoding='utf-8'))""")
rep("""--absentes FICHIER (chemins de la maquette, un par ligne, lus comme absents : essai de l'état après les retraits).""",
    """--absentes FICHIER (chemins de la maquette, un par ligne, lus comme absents : essai de l'état après les retraits),
--lots DIR (lots WBa.json à WBj.json lus dans DIR) et --calculs FICHIER (calculs-vague-b.json lu ailleurs : essai d'une consigne ou
d'un cas faux).""")

# 2. citations : nombres nus compris (« comptabilite.md l. 103, 90 »)
rep("""CITATION = re.compile(r'([\\w-]+\\.md),? ((?:l\\. \\d+(?:,| et)? ?)+)')""",
    """# « fichier.md l. 12 », « l. 12 et l. 14 », « l. 12, l. 14 » et les nombres nus d'une suite (« l. 103, 90 ») ; un nombre nu se lit
# seulement suivi d'une fin de citation (parenthèse, virgule, point-virgule, point final, « et », tiret, point médian, fin du texte).
CITATION = re.compile(r'([\\w-]+\\.md),? (l\\. \\d+(?:(?:,| et) (?:l\\. \\d+|\\d+(?=\\)|,|;|\\.(?!\\d)|$| et\\b| ;| —| ·)))*)')""")

# 3. textes de règle : place (l. 18, l. 21, l. 22, l. 23) et fin du lien par le retrait de « Votre comptable » (l. 45)
rep("""    ("Plafond de 79 € HT par mois", 'abonnements-formules.md', 54, "Plafond de 79 € HT par mois"),
]""", """    ("Plafond de 79 € HT par mois", 'abonnements-formules.md', 54, "Plafond de 79 € HT par mois"),
    ("2,3 Go utilisés · sans limite avec « Stockage »", 'place-des-documents.md', 22, "[1,4 Go] utilisés · sans limite avec « Stockage »"),
    ("860,5 Mo utilisés · sans limite avec « Stockage »", 'place-des-documents.md', 22, "[1,4 Go] utilisés · sans limite avec « Stockage »"),
    ("Ces fichiers n'ont pas été enregistrés : la place des documents déposés de la société est pleine. Rien ne s'efface.",
     'place-des-documents.md', 18,
     "Ces fichiers n'ont pas été enregistrés : la place des documents déposés de la société est pleine. Rien ne s'efface."),
    ("Ce fichier n'a pas été enregistré : la place des documents déposés de la société est pleine. Rien ne s'efface.",
     'place-des-documents.md', 18, "Ce fichier n'a pas été enregistré : …"),
    ("Ajoutez « Stockage » dans l'espace de la société, page « Abonnement ».", 'place-des-documents.md', 18,
     "Ajoutez « Stockage » dans l'espace de la société, page « Abonnement »."),
    ("Ces fichiers n'ont pas été enregistrés pour le moment. Rien ne s'efface. Demandez au propriétaire.", 'place-des-documents.md', 18,
     "Ces fichiers n'ont pas été enregistrés pour le moment. Rien ne s'efface. Demandez au propriétaire."),
    ("Il reste 0 Mo ; cet envoi pèse 4,2 Mo.", 'place-des-documents.md', 18, "Il reste [x] Mo ; cet envoi pèse [y] Mo."),
    ("La place de vos documents déposés est pleine : vos prochains dépôts seront refusés ; ceux de votre comptable continuent. Rien ne "
     "s'efface ; les documents faits par PILIQI et les factures électroniques reçues continuent sans limite.", 'place-des-documents.md', 21,
     "La place de vos documents déposés est pleine : vos prochains dépôts seront refusés ; ceux de votre comptable continuent. Rien ne "
     "s'efface ; les documents faits par PILIQI et les factures électroniques reçues continuent sans limite."),
    ("Vos documents déposés occupent 1,4 Go pour 1 Go compris. Sans « Stockage », rien ne s'efface, mais vos nouveaux dépôts seront "
     "refusés à partir du 01/01/2028 : vos documents se gardent dix ans, et la place utilisée ne redescendra presque jamais sous 1 Go.",
     'place-des-documents.md', 23,
     "Vos documents déposés occupent [1,4 Go] pour [1 Go] compris. Sans « Stockage », rien ne s'efface, mais vos nouveaux dépôts seront "
     "refusés à partir du JJ/MM/AAAA : vos documents se gardent dix ans, et la place utilisée ne redescendra presque jamais sous [1 Go]."),
    ("Vos documents déposés occupent 900 Mo sur le 1 Go compris. Sans « Stockage », vos nouveaux dépôts seront refusés dès que la place "
     "sera pleine ; rien ne s'efface.", 'place-des-documents.md', 23,
     "Vos documents déposés occupent [900 Mo] sur le [1 Go] compris. Sans « Stockage », vos nouveaux dépôts seront refusés dès que la "
     "place sera pleine ; rien ne s'efface."),
    ("« Stockage » a pris fin : vos documents déposés occupent 1,4 Go pour 1 Go compris ; vos nouveaux dépôts sont refusés. Rien ne "
     "s'efface.", 'place-des-documents.md', 23,
     "« Stockage » a pris fin : vos documents déposés occupent [1,4 Go] pour [1 Go] compris ; vos nouveaux dépôts sont refusés. Rien ne "
     "s'efface."),
    ("Le lien avec Cabinet Exemple prendra fin le 01/01/2028.", 'abonnements-formules.md', 45,
     "Le lien avec [cabinet] prendra fin le JJ/MM/AAAA."),
]
# Début des textes de la place et de la fin du lien : un texte d'une consigne qui commence ainsi est un texte de TEXTES_REGLE (ou son
# début), jamais une autre phrase.
DEBUT_PLACE = re.compile(r"Vos documents déposés occupent|« Stockage » a pris fin :|Ces fichiers n'ont pas été enregistrés"
                         r"|Ce fichier n'a pas été enregistré|La place de vos documents déposés est pleine|Il reste [\\d,]+ [MG]o ; cet envoi"
                         r"|Le lien avec .{1,60}? prendra fin le|[\\d,]+ [MG]o utilisés · sans limite")""")

# 4. contrôle du texte contre son gabarit (les crochets, « JJ/MM/AAAA » et « … » sont les seules parties qui changent)
rep("""for texte, fic, ligne, gabarit in TEXTES_REGLE:
    lignes = regle(fic)
    if len(lignes) < ligne or n(gabarit) not in n(lignes[ligne - 1]):
        probs['B'].append('texte de règle : « %s » n’est pas mot pour mot dans %s l. %d (commit %s)' % (texte[:70], fic, ligne, COMMIT))""",
    """def suit_le_gabarit(texte, gabarit):
    motif = re.escape(n(gabarit))
    motif = re.sub(r'\\\\\\[[^\\]]*?\\\\\\]', '(.+?)', motif)
    motif = motif.replace(re.escape('JJ/MM/AAAA'), r'\\d\\d/\\d\\d/\\d{4}').replace(re.escape('…'), '.+')
    return re.fullmatch(motif, n(texte)) is not None


for texte, fic, ligne, gabarit in TEXTES_REGLE:
    lignes = regle(fic)
    if len(lignes) < ligne or n(gabarit) not in n(lignes[ligne - 1]):
        probs['B'].append('texte de règle : « %s » n’est pas mot pour mot dans %s l. %d (commit %s)' % (texte[:70], fic, ligne, COMMIT))
    elif not suit_le_gabarit(texte, gabarit):
        probs['B'].append('texte de règle : « %s » ne suit pas le texte de %s l. %d (« %s »)' % (texte[:70], fic, ligne, gabarit[:70]))""")

open(P, 'w', encoding='utf-8').write(s)
print('ok')

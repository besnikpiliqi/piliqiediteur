"""Tour 2 de la vague B : cas de l'essai de la porte pour les contrôles ajoutés par patch_porte_3.py (copie d'avant :
copies-avant/tour2-vague-b/essai-porte-b/essai.py)."""
P = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/ecrans-vagues/essai-porte-b/essai.py'
s = open(P, encoding='utf-8').read()
if 'TOUR 2 DE LA VAGUE B' in s:
    raise SystemExit('déjà appliqué')


def rep(a, b):
    global s
    assert s.count(a) == 1, (a[:80], s.count(a))
    s = s.replace(a, b)


rep('''def visible_ajout(s, texte):''', '''# TOUR 2 DE LA VAGUE B : écran C23, refus d'un dépôt dans le panneau d'un établissement (place-des-documents.md l. 18)
C23 = 'images-module-1d/images-module-24-C23-depot-refuse-place-pleine.html'
C23_MODELE = 'images-module-1d/images-module-05-E5.6-joindre-la-facture.html'
REFUS_UN = "Ce fichier n'a pas été enregistré : la place des documents déposés de la société est pleine. Rien ne s'efface."
REFUS_AJOUTEZ = "Ajoutez « Stockage » dans l'espace de la société, page « Abonnement »."


def c23(avec_chiffres):
    s = lire(C23_MODELE)
    corps = re.search(r'<body\\b[^>]*>', s)
    bloc = '<section role="alert"><p>%s</p><p>%s</p>%s</section>' % (
        REFUS_UN, REFUS_AJOUTEZ, '<p>Il reste 2,1 Mo ; cet envoi pèse 4,2 Mo.</p>' if avec_chiffres else '')
    s = s[:corps.end()] + bloc + s[corps.end():]
    m = re.search(r'(<aside\\b[^>]*class="annotation"[^>]*>.*?<(ul|ol)\\b[^>]*>)(.*?)(</(?:ul|ol)>)', s, re.S)
    lignes = ('<li><b class="marque marque--nouveau">Nouvel écran</b> · Dépôt d\\'une pièce refusé, place pleine, dans le panneau '
              'd\\'un établissement : le refus, sans chiffre ni bouton (place-des-documents.md l. 18).</li>')
    return s[:m.start(3)] + lignes + s[m.end(3):]


def visible_ajout(s, texte):''')

rep('''    consignes_fausses = [''', '''    def retire_app(lot_nom, ident, texte):
        def f(d):
            x = ecran_de(d, lot_nom, ident)
            x['doit_apparaitre'] = [t for t in x['doit_apparaitre'] if t != texte]
        return f

    def place_ecran(indice, texte):
        def f(d):
            ecran_de(d, 'WBa', 'W30-PLACE-PLEINE')['doit_apparaitre'][indice] = texte
        return f

    def glissee_oubliee(d):
        e = entree_de(d, 'WBi-C11')
        e['bande_doit_disparaitre'] = [b for b in e['bande_doit_disparaitre']
                                       if b['texte'] != 'abonnements-formules.md l. 36 (le bon de commande est dans chaque formule)']

    def html_lr(d):
        entree_de(d, 'WBb-C8')['html_doit_contenir'] = [{'texte': 'Chaque paiement réussi par un lien : 0,20 € HT pour PILIQI, en plus '
                                                                  'des frais de Stripe.'}]

    def sans_manquer(d):
        ecran_de(d, 'WBi', 'C23')['doit_manquer'] = []

    def raison_titre(d):
        entree_de(d, 'WBi-C3')['raison'] += ' ; guichet-unique-oss.md l. 12'

    def donnees_ht(c):
        cas_de(c, 'HT-FACTURES-ANNEE')['donnees']['nombre_de_l_annee_apres'] = 300

    tour2 = [
        ('b-place-panneau', ajoute_app('WBi-C11', 'Il reste 0 Mo ; cet envoi pèse 4,2 Mo.'), None,
         [r'WBi-C11 : la place dans le panneau d.un établissement \\(« Il reste 0 Mo »\\)']),
        ('b-place-inclus', place_ecran(0, '1,2 Go utilisés sur 1 Go inclus'), None,
         [r'WBa W30-PLACE-PLEINE : texte de la place ou de la fin du lien qui n.est pas celui de sa règle : « 1,2 Go utilisés sur 1 Go '
          r'inclus »']),
        ('b-place-negative', place_ecran(1, '-0,2 Go restant'), None, [r'WBa W30-PLACE-PLEINE : place négative « -0,2 Go »']),
        ('b-lr-bulle', html_lr, None, [r'WBb-C8 : commission montrée à Logistique Rivage']),
        ('b-fiche-montant', ajoute_app('WBh-C11', '255,00 €'), None,
         [r'WBh-C11 : montant ou place utilisée sur la fiche d.une société vue par l.éditeur']),
        ('b-plafond-faux', ajoute_app('WBa-C9', 'Plafond de 78 € HT par mois'), None,
         [r'WBa-C9 : « Plafond de 78 € HT par mois » : le plafond de la règle est 79 € HT']),
        ('b-490', ajoute_app('WBh-C8', 'au plus 490 factures en plus par mois'), None,
         [r'WBh-C8 : nombre de factures d.avant la carte « 490 »']),
        ('b-ht-mois', ajoute_app('WBa-C13', 'Vos factures ce mois-ci : 16 sur 20 au 24/11/2027'), None,
         [r'WBa-C13 : société payée à l.année, factures comptées au mois']),
        ('b-ht-annee-faux', ajoute_app('WBa-C13', "Vos factures de l'année : 192 sur 250 au 21/09/2027"), None,
         [r'WBa-C13 : nombre de l.année 250']),
        ('b-glissee', glissee_oubliee, None,
         [r'WBi-C11 : bande, « .*abonnements-formules\\.md l\\. 36 \\(le bon de commande.* » : abonnements-formules\\.md l\\. 36 ne dit pas '
          r'le bon de commande']),
        ('b-l91-oublie', retire_app('WBh', 'W30-A-TRAITER', "Vérifiez-les à l'onglet « Commissions » avant tout remboursement."), None,
         [r'WBh W30-A-TRAITER : cite administration-de-l-editeur\\.md l\\. 91 sans faire montrer « Vérifiez-les']),
        ('b-remise-oubliee', retire_app('WBc', 'W30-PDF-HAUSSE-TAUX', "Remise d'une hausse du taux"), None,
         [r"WBc W30-PDF-HAUSSE-TAUX : cas ME-COM-HAUSSE, remise d.une hausse du taux, sans « Remise d'une hausse du taux »"]),
        ('b-panneau-sans-manquer', sans_manquer, None,
         [r'WBi C23 : écran du panneau d.un établissement sans « doit_manquer »']),
        ('b-citation-titre', raison_titre, None, [r'WBi-C3 : cite guichet-unique-oss\\.md l\\. 12, un titre']),
        ('a-recalcul-ht-annee', None, donnees_ht,
         [r'recalcul : HT-FACTURES-ANNEE, « nombre_de_l_annee_apres » 300, 305 au recalcul']),
        ('a-recalcul-remise', None, lambda c: cas_de(c, 'ME-COM-HAUSSE').update({'remise_d_une_hausse_du_taux': '0,02 €'}),
         [r'recalcul : ME-COM-HAUSSE, remise 0,02 €, 0,01 € au recalcul']),
    ]

    consignes_fausses = [''')
rep('''         [r'recalcul : VERS-7Q2F-1202, versement « frais_de_stripe » 28,60 €, 27,16 € au recalcul']),
    ]''', '''         [r'recalcul : VERS-7Q2F-1202, versement « frais_de_stripe » 28,60 €, 27,16 € au recalcul']),
    ] + tour2''')
rep('''    # 3. Retrait simulé : la page retirée absente, les documents qui la nomment inchangés.''',
    '''    # 2 ter. Écran C23 dessiné : le refus dans le panneau, sans chiffre de la place (juste), puis avec (faux).
    base = preparer('c23-juste')
    avec_empreintes(base)
    ecrire(base, C23, c23(False))
    code, sortie = lancer(base)
    lignes_c23 = [p_ for p_ in problemes(sortie) if 'C23 ' in p_ + ' ' and ('panneau' in p_ or 'ne doit pas le montrer' in p_)]
    noter('c23-juste', not lignes_c23, 'aucune ligne de la place du panneau pour C23 sans chiffre' if not lignes_c23 else
          ' | '.join(lignes_c23)[:600])
    base = preparer('c23-chiffres')
    avec_empreintes(base)
    ecrire(base, C23, c23(True))
    code, sortie = lancer(base)
    tout = '\\n'.join(problemes(sortie))
    attendus = [r'WBi C23 : la place dans le panneau d.un établissement \\(« Il reste 2,1 Mo »\\)',
                r'WBi C23 : « Il reste » est sur l.écran, qui ne doit pas le montrer']
    manquent = [a for a in attendus if not re.search(a, tout)]
    noter('c23-chiffres', not manquent and code == 1, ('attendu trouvé : %s' % '; '.join(attendus)) if not manquent else
          'manque %s ; lignes : %s' % (manquent, tout[:700]))

    # 3. Retrait simulé : la page retirée absente, les documents qui la nomment inchangés.''')
open(P, 'w', encoding='utf-8').write(s)
print('essai : tour 2 ajouté')

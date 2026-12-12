"""Écrit donnees.json et questions.json de la page de revue des exemples de factures de frais."""
import json

M = json.load(open('/tmp/claude-0/s/776445562285/scratchpad/dessin-p9-exemples/manifeste.json', encoding='utf-8'))
PAR = {p['nom']: p for p in M}

QUESTIONS = [
    {
        'id': 'QF.1',
        'titre': 'Une facture de frais reçue s’importe-t-elle en charge d’un geste ?',
        'contexte': (
            '- La règle écrite dit qu’une facture de frais « reste une facture reçue, à consulter, refuser ou contester, puis à comptabiliser à l’étape 5 ».\n'
            '- Les frais de la société entrent par la page « Charges » (règle « Achats et stock »).\n'
            '- Sans geste, la personne retape dans « Charges » ce que la facture électronique porte déjà.'
        ),
        'options': [
            {'lettre': 'a', 'recommandee': True,
             'tete': '« Importer en charge » sur la facture reçue crée une charge « À valider » dans « Charges » : ses lignes, la TVA déductible proposée selon la nature de chaque ligne, le mois de TVA proposé et la facture reçue jointe comme pièce.',
             'detail': '  - Le comptable confirme ou corrige la charge, comme toute charge.\n  - La facture reçue passe à l’état « Importée en charge ».'},
            {'lettre': 'b', 'recommandee': False,
             'tete': 'Pas de geste : la facture de frais reste à consulter, refuser ou contester ; la charge se saisit à la main dans « Charges ».',
             'detail': '  - C’est la règle écrite aujourd’hui.\n  - Les écrans « charge » des exemples seraient retirés.'},
        ],
    },
    {
        'id': 'QF.2',
        'titre': 'Une facture de frais contestée (« En litige ») s’importe-t-elle en charge ?',
        'contexte': (
            '- Une facture de marchandises contestée ne se valide pas tant que dure le litige (règle « Facture électronique »).\n'
            '- Aucune règle ne le dit pour une facture de frais.'
        ),
        'options': [
            {'lettre': 'a', 'recommandee': True,
             'tete': 'Non : « Importer en charge » n’est pas offert tant que la facture est en litige ; il revient quand le litige est levé.',
             'detail': '  - Aucune TVA d’une facture contestée n’entre dans une déclaration.'},
            {'lettre': 'b', 'recommandee': False,
             'tete': 'Oui : la charge naît, marquée « Facture en litige », et ne se valide pas avant la levée du litige.',
             'detail': ''},
        ],
    },
    {
        'id': 'QF.3',
        'titre': 'Une facture déjà importée en charge peut-elle encore se refuser ou se contester ?',
        'contexte': (
            '- Le brouillon d’achat né d’une facture de marchandises garde « Refuser » et « Contester » (écran N9.4).\n'
            '- Une erreur vue par le comptable en validant la charge se règle alors avec le fournisseur.'
        ),
        'options': [
            {'lettre': 'a', 'recommandee': True,
             'tete': 'Oui, tant que la charge est « À valider » : refusée, sa charge ne se valide jamais ; contestée, elle attend la levée du litige. Une charge validée ferme ces deux gestes.',
             'detail': '  - Comme le brouillon d’achat d’une facture de marchandises.'},
            {'lettre': 'b', 'recommandee': False,
             'tete': 'Non : une fois importée, la facture ne se refuse ni ne se conteste plus dans PILIQI ; une erreur se corrige par un avoir du fournisseur.',
             'detail': ''},
        ],
    },
    {
        'id': 'QF.4',
        'titre': 'La facture d’un transporteur se rattache-t-elle à l’achat des marchandises qu’il a livrées ?',
        'contexte': (
            '- La règle « Achats et stock » : la facture d’un transporteur rattachée à la facture des marchandises est un achat ; son HT va au coût du stock, réparti selon la valeur des lignes ; sa TVA se déduit comme celle d’un achat.\n'
            '- Le grand livre du stock admet déjà « une facture de frais rattachée à un achat, pour la seule correction du coût de cet achat ».\n'
            '- L’essai « Factures d’achat » ne permet le rattachement qu’à un brouillon ; l’écran X9.9 le montre sur un achat validé.'
        ),
        'options': [
            {'lettre': 'a', 'recommandee': True,
             'tete': '« Rattacher à une facture d’achat » sur la facture reçue, vers un achat brouillon ou validé de l’établissement ; validé, son coût se corrige comme pour une déclaration en douane ; la fiche de l’achat montre « Frais d’approche rattachés » et le coût unitaire avant et après (X9.9).',
             'detail': '  - L’essai sera corrigé pour suivre ce choix.\n  - Une facture de transport rattachée à aucun achat reste une charge.'},
            {'lettre': 'b', 'recommandee': False,
             'tete': 'Seulement vers un brouillon d’achat, comme dans l’essai : un achat validé ne change plus de coût.',
             'detail': ''},
        ],
    },
    {
        'id': 'QF.5',
        'titre': 'Cadeaux : quand un bénéficiaire dépasse 73,00 € TTC dans l’année, que devient la charge en cours ?',
        'contexte': (
            '- La règle « Charges et TVA » : la ligne qui fait dépasser le seuil, et chaque suivante, n’a pas de TVA déductible ; chaque cadeau dont la TVA était déjà déduite reçoit une TVA collectée sur la déclaration en cours.\n'
            '- Une charge « À valider » n’a encore rien déduit : ses cadeaux ne sont pas « déjà déduits ».\n'
            '- Les exemples restent sous le seuil (35,00 € par client) ; l’essai montre le dépassement.'
        ),
        'options': [
            {'lettre': 'a', 'recommandee': True,
             'tete': 'Aucun cadeau de la charge en cours pour ce bénéficiaire n’a de TVA déductible ; seuls ses cadeaux de charges déjà validées reçoivent la TVA collectée.',
             'detail': '  - Le résultat sur la TVA est le même qu’en b, avec moins d’écritures.'},
            {'lettre': 'b', 'recommandee': False,
             'tete': 'Ligne par ligne dans la charge : les lignes avant le dépassement déduisent leur TVA, puis reçoivent la TVA collectée.',
             'detail': ''},
        ],
    },
    {
        'id': 'QF.6',
        'titre': 'La charge des honoraires du cabinet lié : qui la valide ?',
        'contexte': (
            '- Le cabinet lié valide par défaut les charges de la société (règle « Charges et TVA »).\n'
            '- Ici le fournisseur est le cabinet lui-même.'
        ),
        'options': [
            {'lettre': 'a', 'recommandee': True,
             'tete': 'Comme toute charge : elle est « À valider » et le cabinet la valide ; le propriétaire la lit et peut la renvoyer.',
             'detail': '  - Un cabinet enregistre d’ordinaire ses propres honoraires dans la comptabilité de son client.'},
            {'lettre': 'b', 'recommandee': False,
             'tete': 'Seul le propriétaire ou un administrateur de la société la valide ; le cabinet la voit sans la valider.',
             'detail': ''},
        ],
    },
]

QPOUR = {
    'Le geste « Importer en charge » n’est écrit dans aucune règle': 'QF.1',
    'La charge née d’une facture reçue, avec son lien': 'QF.1',
    'Le geste « Importer en charge » n’est pas offert tant que la facture est en litige': 'QF.2',
    'Une facture déjà importée en charge garde « Refuser » et « Contester »': 'QF.3',
    'Le geste « Rattacher à une facture d’achat » depuis une facture reçue': 'QF.4',
    'Le dessin de la section « Frais d’approche rattachés »': 'QF.4',
    'Aucune règle ne dit qui valide la charge des honoraires': 'QF.6',
}
ICI = {
    'QF.1': 'QF.1, choix par défaut a : « Importer en charge » est offert, et la charge « À valider » naît de la facture reçue.',
    'QF.2': 'QF.2, choix par défaut a : la facture en litige ne s’importe pas en charge.',
    'QF.3': 'QF.3, choix par défaut a : la facture importée garde « Refuser » et « Contester » tant que sa charge est à valider.',
    'QF.4': 'QF.4, choix par défaut a : le rattachement à un achat validé, dont le coût se corrige.',
    'QF.6': 'QF.6, choix par défaut a : la charge des honoraires du cabinet est « À valider », comme toute autre.',
}

DECISION_LIEN = ('Décision de Claude · Le lien « Facture reçue d’origine » ne paraît qu’à qui ouvre l’établissement ; '
                 'le cabinet, qui n’ouvre jamais un établissement, lit la facture reçue comme pièce jointe à la charge.')

GROUPES = [
    ('g-liste', 'La liste', ['X9.0-factures-recues-exemples']),
    ('g-courants', 'Frais courants (1 à 4)', ['X9.1-facture-recue-loyer', 'X9.1-charge-loyer',
                                              'X9.2-facture-recue-electricite', 'X9.2-facture-recue-electricite-en-litige', 'X9.2-charge-electricite',
                                              'X9.3-facture-recue-telephone', 'X9.3-charge-telephone',
                                              'X9.4-facture-recue-honoraires', 'X9.4-charge-honoraires']),
    ('g-deduction', 'TVA déduite en partie ou pas (5, 6, 10)', ['X9.5-facture-recue-gazole', 'X9.5-charge-gazole',
                                                                'X9.6-facture-recue-hotel', 'X9.6-charge-hotel',
                                                                'X9.10-facture-recue-cadeaux', 'X9.10-charge-cadeaux']),
    ('g-particuliers', 'Cas particuliers (7, 8, 9)', ['X9.7-facture-recue-fournitures', 'X9.7-charge-fournitures',
                                                      'X9.7-facture-recue-fournitures-doublon', 'X9.7-refuser-doublon',
                                                      'X9.8-facture-recue-sous-traitance', 'X9.8-charge-sous-traitance',
                                                      'X9.9-facture-recue-transport', 'X9.9-achat-rattache-transport']),
]

vus = set()
donnees = []
for gid, titre, noms in GROUPES:
    ecrans = []
    for nom in noms:
        p = PAR[nom]
        vus.add(nom)
        points = [f'Nouveau · {nom.split("-")[0]} · {p["resume"]}']
        qs = []
        for genre, texte in p['lignes']:
            if genre == 'E':
                points.append('Exemple · ' + texte)
                continue
            q = next((v for k, v in QPOUR.items() if texte.startswith(k)), None)
            if q:
                if q not in qs:
                    qs.append(q)
            else:
                points.append('Proposition de Claude · ' + texte)
        if nom == 'X9.1-charge-loyer':
            points.append(DECISION_LIEN)
        ecrans.append({
            'id': nom, 'titre': p['titre'], 'marque': 'Nouvel écran', 'q': qs,
            'phrase': p['resume'], 'orig': None, 'points': points,
            'qpoints': [ICI[q] for q in qs if q in ICI],
        })
    donnees.append({'id': gid, 'titre': titre, 'ecrans': ecrans})

assert vus == set(PAR), set(PAR) - vus
json.dump(donnees, open('donnees.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump(QUESTIONS, open('questions.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('écrans', sum(len(g['ecrans']) for g in donnees), 'points', sum(len(e['points']) for g in donnees for e in g['ecrans']))
for g in donnees:
    for e in g['ecrans']:
        print(e['id'], len(e['points']), e['q'])
